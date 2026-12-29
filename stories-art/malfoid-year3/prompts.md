# Year Three pictures (gflow-cli, 2026-12-15)

`make_prompts.py` writes `sheets.json` (the three new sheets) and `scenes.json` (11 scenes, 6 endings, 3 backgrounds): the exact prompts
and references. `python3 draw.py sheets.json` and `python3 draw.py scenes.json` draw whatever is not in `originals/` yet, one at a time,
30 s apart (run as `GFLOW=gflow`, the installed build; see the gflow-cli skill). No names from the books are in a prompt.

## Drawn on 2026-12-15 (all first try)

- `sheet-lupin-adult` (a tired, kind man in a patched coat; looks older than thirty-five, which suits him), `sheet-sirius-adult`
  (gaunt, long dark hair, ragged grey robe, bare feet), `sheet-buckbeak` (the hippogriff, 4:3). Neither man has a webcomic sheet:
  both were drawn from the webcomic's Snape sheet as a style reference only.
- Scenes: `bow-to-buckbeak`, `golden-hourglass`, `boggart` (the figure turning away is a black cloak: right for her father; the
  Harry version has no picture, `art.variants` with an empty id).
- Sprites: Lupin and Sirius have `neutral` only (cut with `story_art.py`; no face edits yet, `expressions` is empty in `art.json`).
  Draconia, Ron, Hermione, Hagrid, McGonagall, Snape, Dumbledore and the protagonist portrait are Year Two's, a year younger than the story
  says. Fudge and Lucius have no sprite (they never appear in a cast).
- Backgrounds: 14 from the webcomic's places. Missing (drawn with the scenes): `three-broomsticks`, `shrieking-shack`, `hospital-wing`.

## Drawn on 2026-12-16 (the rest; nothing left to draw)

After the allowance reset: the 8 remaining scenes, the endings `rivals`, `truce`, `together`, `turner`, `kiss`, `buckbeak`, and the
backgrounds `three-broomsticks`, `shrieking-shack`, `hospital-wing`. No limit and no bot check.

- The first run stopped before drawing anything: gflow could not find Flow's "new project" button (exit 23, twice). It was drawn
  into an existing project instead (`GFLOW_PROJECT=10bfcea9-f198-4ef9-9cc5-a6cf319da039`, "gflow install check 2").
- `the-ruined-room` was drawn twice: the first had a blood stain on the red-haired boy's trouser leg. The prompt now says nobody
  is hurt (`make_prompts.py`, `scenes.json`).

Small flaws seen, kept:

- `head-in-the-snow`: the floating head has a bit of shirt collar fading into the wall.
- `dark-shapes-on-the-pitch`: the pitch has a wooden rim and short goal hoops.
- `the-dog-at-the-willow`: the tree reads as an old oak more than a willow.
- `the-silver-light-on-the-lake`: the man lies unconscious (no wounds), the boy has faint scratches, and the man's legs behind the
  boy are confused (one wears a shoe, though his sheet is barefoot).
- `end-rivals`: the owl she carries is snowy white.
- `end-turner`: the outline says nobody is shown; the prompt, and so the picture, has Hermione and Harry, and a chain is still visible.
- `end-kiss`: the distant "black cloud" looks like an ink blot near the top.

## 22 December 2026 (review fixes)
Prompts and references are in `fixes.json` next to this file (and in Year One's and Year Two's). Drawn and looked at:
the-stag-is-mine, boggart-father, boggart-mother, boggart-harry, and Year One's mirror-alone. The other 15 stopped at
Flow's daily limit and were drawn after it reset the same day; all are built and in the stories.

- `the-lawn` was drawn twice. The first had her hands at her sides (the text has them behind her back) and looked
  pasted on; the prompt now says how she stands.
- Small things kept: in `the-gate` Harry under the Cloak reads a little like a ghost, and in `offered-hand-flat` (Year
  One) Draconia looks a bit older than eleven.

## 30 December 2026: Ginny (gflow, `nano3`)

### `scene-singing-card` (4:3)

References: `sheets/ginny-eleven-gryffindor-front.png`, `../malfoid-year2/originals/sheet-harry-twelve.jpg`, `originals/bg-hospital-wing.jpg`

> Wide 4:3 illustration for a children's school adventure story. Reference 1 is a small red-haired girl of twelve, reference 2 a boy of thirteen with black hair and round glasses; copy their faces, eye colours and hair. Reference 3 is the place: copy its style and setting. A school hospital wing in grey November light. The girl, blushing, holds out a home-made card from which little musical notes rise; the boy, in pyjamas, sits up in a hospital bed wincing and smiling. Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering.
