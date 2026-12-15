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

## Not drawn yet: Flow's daily allowance ran out

After the third scene Flow answered "usage limit" (`ModelQuotaReachedError`, exit 47, nothing charged; the webcomic drew earlier the same day).
Still to draw: scenes `head-in-the-snow`, `dark-shapes-on-the-pitch`, `silver-stag`, `the-dog-at-the-willow`, `the-ruined-room`,
`the-silver-light-on-the-lake`, `two-of-them`, `flight-to-the-window`; endings `rivals`, `truce`, `together`, `turner`, `kiss`,
`buckbeak` (`expelled` is Year Two's); backgrounds above. Then `story_art.py art.json places`, and put `art` and `[picture …]` into
the beats (`head-in-the-snow` → hogsmeade, `dark-shapes-on-the-pitch` → fall, `silver-stag` → patronus, `the-dog-at-the-willow` → willow,
`the-ruined-room` → shack, `the-silver-light-on-the-lake` → lake, `two-of-them` → rescue, `flight-to-the-window` → tower).
