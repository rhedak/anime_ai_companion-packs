# Year Four pictures (gflow-cli, from 2026-12-22)

`sheets.json` has the exact prompts and references; `python3 draw.py sheets.json` draws what is not in `originals/` yet.
The plan is `art-plan.md`.

## 22 December 2026
`sheet-draconia-14`, `sheet-harry-14`, `sheet-ron-14` drawn first try. `sheet-hermione-14` hit Flow's bot check (exit 10, not
charged). `draw.py` took that for a refused prompt and went on to Ron about 30 s later, against the one-hour rule; `draw.py` now stops
the run on a bot check.

The first three looked nearly as young as the age 11 and 12 sheets (the prompt kept the face shape), so they are kept as
`sheet-*-14-first.jpg` and all four are drawn with a prompt that asks for a smaller head, longer legs and face, and smaller eyes.

Second set (about 09:10, all first try): Harry and Hermione read clearly older, Ron a little, Draconia hardly at all.

`sheet-draconia-14.jpg` is the owner's own draw with Grok Imagine (chosen 23 December 2026 from several; prompt not recorded).
The gflow sheet of the second set was renamed by the owner to `sheet-draconia-21.jpg`; it is not used.

## Ball clothes (23 December 2026)
The first gflow draw hit the bot check (not charged), so all three were drawn on Gemini's website (Nano Banana 3, 9:16, 1512x2688),
one chat each, first try, with the prompts and references of `sheets.json` (`sheet-draconia-gown`, `sheet-hermione-gown`,
`sheet-parvati-gown`). Gemini's weekly limit was 94% used before the first.

## New people (23 December 2026, Gemini website)
Cedric, Cho, Moody and the risen Voldemort, 9:16, one chat each, first try; prompts and style references in `sheets.json`.

The five backgrounds of `scenes.json` (stadium, arena, office, maze, graveyard; 16:9) were drawn the same day on Gemini's website,
each with one of the webcomic's place paintings as style reference.

Sprites (step 4) and seven backgrounds were made locally with `fit_sheets.py`, `art.json`, `story_art.py` and, after `cut`,
`pockets.py`; the face edits are FLUX.2 klein. `thinking` is skipped for Draconia, Ron and Hermione.
