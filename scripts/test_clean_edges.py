"""python3 -m unittest scripts/test_clean_edges.py   (drawn figures, except RealSprites, which reads pictures in the repository)"""
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

SCRIPT = Path(__file__).with_name("clean-edges.py")
spec = importlib.util.spec_from_file_location("clean_edges", SCRIPT)
ce = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ce)


def draw(paint, paper, size=(280, 480), scale=4):
    """A figure drawn large and scaled down onto `paper`: the colours, and how much of each pixel the figure really covers."""
    big = Image.new("RGBA", (size[0] * scale, size[1] * scale), (0, 0, 0, 0))
    paint(ImageDraw.Draw(big), scale)
    a = np.asarray(big).astype(np.float32)
    cover = a[..., 3:] / 255
    flat = a[..., :3] * cover + np.array(paper, np.float32) * (1 - cover)
    small = lambda p: p.reshape(size[1], scale, size[0], scale, -1).mean(axis=(1, 3))
    return small(flat), small(cover)[..., 0]


def badly_cut(flat, cover, keep=0.0):
    """What a trimmed mask gives: paper colour still in edge pixels that count as solid."""
    alpha = np.clip((cover - keep) * 4 + (cover > 0) * .3, 0, 1)
    return np.dstack([flat * (alpha > 0)[..., None], alpha * 255]).round().astype(np.uint8)


def on(rgba, back):
    a = rgba[..., 3:] / 255
    return rgba[..., :3] * a + np.array(back, float) * (1 - a)


def person(d, s):
    line, coat = (12, 12, 14, 255), (60, 40, 110, 255)
    box = lambda x0, y0, x1, y1, fill, w=2: d.rectangle([v * s for v in (x0, y0, x1, y1)], fill=fill, outline=line, width=w * s)
    box(80, 100, 200, 330, coat)
    box(100, 330, 128, 440, (250, 250, 249, 255))  # white socks
    box(152, 330, 180, 440, (250, 250, 249, 255))
    d.ellipse([v * s for v in (90, 20, 190, 120)], fill=(250, 214, 180, 255), outline=line, width=2 * s)


class White(unittest.TestCase):
    def setUp(self):
        self.flat, self.cover = draw(person, ce.WHITE)
        self.before = badly_cut(self.flat, self.cover)
        self.after = ce.clean_white(self.before)

    def test_fringe_goes(self):
        truth = np.dstack([self.flat, self.cover * 255])
        edge = (self.cover > 0) & (self.cover < .95)
        ideal = np.array([12, 12, 14]) * self.cover[..., None]  # the outline is what lies at every edge
        error = lambda p: np.abs(on(p, (0, 0, 0)) - ideal)[edge].mean()
        self.assertEqual(truth.shape, self.after.shape)
        self.assertGreater(error(self.before), 25)
        self.assertLess(error(self.after), 6)

    def test_looks_the_same_on_paper(self):
        self.assertLess(np.abs(on(self.after, ce.WHITE) - on(self.before, ce.WHITE)).max(), 40)

    def test_nothing_solid_is_cut(self):
        inside = ce.shrink(self.cover > .99, 2)
        self.assertTrue((self.after[inside] == self.before[inside]).all())
        self.assertTrue((self.after[350:430, 106:122, 3] == 255).all())  # a white sock

    def test_second_run_changes_little(self):
        again = ce.clean_white(self.after)
        first, second = ((ce.changed(a, b) > 24).sum() for a, b in ((self.before, self.after), (self.after, again)))
        self.assertLess(second, .15 * first)

    def test_paper_between_strands_goes_and_white_cloth_stays(self):
        p = self.before.copy()
        p[332:438, 102:126, :3] = p[332:438, 154:178, :3] = (40, 40, 45)  # dark trousers
        p[200:210, 83:86] = (255, 255, 255, 255)    # near the outline, in dark cloth: paper
        p[200:230, 125:150] = (250, 250, 249, 255)  # a white apron
        q = ce.clean_white(p)
        self.assertLess(q[201:209, 83:86, 3].max(), 30)
        self.assertTrue((q[200:230, 125:150] == p[200:230, 125:150]).all())

    def test_white_haired_figure_keeps_every_doubtful_patch(self):
        p = self.before.copy()  # with white socks, so much of her is white
        p[200:210, 83:86] = (255, 255, 255, 255)
        self.assertTrue((ce.clean_white(p)[201:209, 84:86, 3] == 255).all())

    def test_gap_in_an_outline_lets_nothing_through(self):
        p = self.before.copy()
        for y in range(350, 420, 9):  # the outline of a shaded sock, broken every few pixels
            p[y:y + 3, 98:103] = (225, 225, 222, 255)
            p[y:y + 3, 98:100, 3] = 90
        q = ce.clean_white(p)
        self.assertTrue((q[345:425, 102:126, 3] == 255).all())

    def test_further_passes_touch_only_bare_paper(self):
        done = ce.repeat(ce.clean_white, self.before, ce.bare_paper)
        kept = ~ce.bare_paper(self.after)
        self.assertTrue((done[kept] == self.after[kept]).all())
        again = np.where(ce.bare_paper(done)[..., None], ce.clean_white(done), done)
        self.assertFalse((ce.changed(done, again) > 24).any())

    def test_hole_in_pale_skin_is_closed(self):
        p = self.before.copy()
        p[60:62, 130:132] = 0
        q = ce.clean_white(p)
        self.assertTrue((q[60:62, 130:132, 3] == 255).all())
        self.assertLess(np.abs(q[60:62, 130:132, :3].astype(int) - (250, 214, 180)).max(), 12)


class RealSprites(unittest.TestCase):
    """Light parts right at the outline that earlier versions of the script cut into. (x, y, half the side of the square)."""
    SPOTS = {"malfoid-year4/sprites/voldemort/neutral": (258, 42, 30), "malfoid-year3/sprites/ron/neutral": (257, 291, 8),
             "malfoid-year4/sprites/hermione/happy": (329, 807, 30), "malfoid-year4/sprites/cho/neutral": (249, 776, 30),
             "malfoid-year4/sprites/lucius/neutral": (150, 480, 30), "malfoid-year2/sprites/riddle/neutral": (376, 582, 30),
             "malfoid-year4/sprites/mcgonagall/neutral": (146, 553, 30)}

    def test_light_parts_at_the_outline_stay(self):
        for name, (x, y, r) in self.SPOTS.items():
            path = ce.ROOT / "stories-src" / f"{name}.webp"
            if not path.exists():
                continue
            with self.subTest(name):
                p = ce.load(path)
                here = slice(y - r, y + r), slice(x - r, x + r)
                was, now = p[here], ce.repeat(ce.clean_white, p, ce.bare_paper)[here]
                light = (was[..., 3] >= ce.SOLID) & (was[..., :3].min(axis=2) > 120) & (was[..., :3].min(axis=2) < 250)
                inner = light & (ce.ndi.distance_transform_edt(p[..., 3] > ce.CLEAR)[here] > 2.5)
                self.assertLessEqual(int((inner & (now[..., 3] < 128)).sum()), 3)


class Magenta(unittest.TestCase):
    HAIR = np.array([150, 32, 42])

    def setUp(self):
        p = np.zeros((480, 280, 4), np.uint8)
        p[40:440, 60:220] = (*self.HAIR, 255)
        p[150:300, 110:170] = (250, 214, 180, 255)
        self.clean = p.copy()
        for i, share in enumerate((.4, .3, .22, .15, .1, .05)):
            for x in (60 + i, 219 - i):
                p[40:440, x, :3] = self.HAIR * (1 - share) + np.array(ce.MAGENTA) * share
        self.before, self.after = p, ce.clean_magenta(p)

    def test_stain_goes_and_shape_stays(self):
        off = lambda p: np.abs(p[60:420, 61:66, :3].astype(int) - self.HAIR).mean()
        self.assertGreater(off(self.before), 15)
        self.assertLess(off(self.after), 5)
        self.assertTrue((self.after[60:420, 62:218, 3] == 255).all())

    def test_the_rest_is_untouched(self):
        self.assertTrue((self.after[155:295, 115:165] == self.before[155:295, 115:165]).all())
        self.assertTrue((ce.clean_magenta(self.clean) == self.clean).all())


class Files(unittest.TestCase):
    def test_keys(self):
        for path, key in {"stories-src/malfoid-year1/sprites/ron/happy.webp": "white", "stories-src/malfoid-year1/scenes/troll.webp": None,
                          "packs-src/risa-tennis/neutral.webp": "magenta", "packs-src/miku/neutral.webp": None,
                          "packs-src/risa-casual/activity-reading-3.webp": "magenta", "packs-src/franzi-casual/activity-cooking-3.webp": None}.items():
            self.assertEqual(ce.key_for(ce.ROOT / path), key, path)

    def test_looks_only_unless_told_and_blink_matches_its_base(self):
        flat, cover = draw(person, ce.WHITE)
        base = badly_cut(flat, cover)
        blink = base.copy()
        blink[60:64, 120:150] = (30, 20, 20, 255)
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            for name, p in (("neutral", base), ("neutral-blink", blink)):
                ce.save(p, t / f"{name}.webp", True, 95)
            run = lambda *a: subprocess.run([sys.executable, SCRIPT, t, "--key", "white", *a], check=True, capture_output=True)
            run()
            self.assertTrue((ce.load(t / "neutral.webp") == base).all())
            run("--write")
            a, b = ce.load(t / "neutral.webp"), ce.load(t / "neutral-blink.webp")
            self.assertTrue(ce.is_lossless(t / "neutral.webp"))
            self.assertFalse((a == base).all())
            differ = (a != b).any(axis=2)
            differ[60:64, 120:150] = False
            self.assertFalse(differ.any())

    def test_write_needs_a_path(self):
        r = subprocess.run([sys.executable, SCRIPT, "--write"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn("--write needs", r.stderr)

    def test_out_keeps_the_folders_and_never_overwrites(self):
        base = badly_cut(*draw(person, ce.WHITE))
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            for folder in ("in/x", "in/y"):
                (t / folder).mkdir(parents=True)
                ce.save(base, t / folder / "neutral.webp", True, 95)
            run = lambda *a: subprocess.run([sys.executable, SCRIPT, *a, "--key", "white"], capture_output=True)
            self.assertEqual(run(t / "in", "--out", t / "out").returncode, 0)
            self.assertEqual(sorted(p.relative_to(t / "out").as_posix() for p in (t / "out").rglob("*.webp")),
                             ["x/neutral.webp", "y/neutral.webp"])
            self.assertEqual(run(t / "in/x", t / "in/y", "--out", t / "clash").returncode, 1)
            self.assertFalse((t / "clash").exists())


if __name__ == "__main__":
    unittest.main()
