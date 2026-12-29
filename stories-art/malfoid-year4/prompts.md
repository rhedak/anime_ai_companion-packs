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

## Scenes, first batch (23 December 2026, Gemini website)
The ten scenes of `scenes.json` (4:3, 2304x1728), one chat each with Nano Banana 3; references and prompts are in that file. No refusals.
Eight were kept from the first try. Two were drawn twice:
- `scene-potion-wears-off`: the first draw left her in her own skirt. The second prompt ("Scene, potion wears off" below) spells out the
  borrowed uniform.
- `scene-her-father`: the same fault and the same fix.

Scene, potion wears off (the prompt that was used): "Wide 4:3 illustration for a children's school adventure story. Character sheets: reference 1 is the platinum-haired girl of fourteen with two thin braids, reference 2 is the black-haired boy of fourteen with round glasses. Copy their faces and hair; do not copy her uniform. Reference 3 is the place: copy its style and setting. At night in an old misty graveyard with crooked headstones, the girl has just changed back from a magic disguise: she is still wearing a much bigger older boy's school uniform, which swamps her: a huge black robe with yellow trim pooling on the grass around her, its sleeves hanging far past her hands, a loose yellow and black tie, a baggy grey jumper and long baggy grey trousers bunched up. No skirt, no socks showing. She kneels on the grass, looking up in shock, her long pale hair loose. The boy stands beside her holding his wand, looking at her in disbelief. Cold moonlight. Eerie but nobody is hurt. Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering."

Scene, her father (the prompt that was used): "Wide 4:3 illustration for a children's school adventure story. Character sheets: reference 1 is the girl's father, a tall man with long white-blond hair, reference 2 is the platinum-haired girl of fourteen with two thin braids. Copy their faces and hair only; do not copy her uniform. Reference 3 is the place: copy its style and setting. At night in an old misty graveyard, the tall man in a black hooded cloak has pushed back his hood and holds a smooth silver mask lowered in his hand, staring in shock at his daughter. She is in the foreground seen from the side, wearing a much bigger older boy's school uniform that swamps her: a huge black robe with yellow trim trailing on the ground, sleeves hanging far past her hands, a loose yellow and black tie and long baggy grey trousers bunched at her feet. No skirt, no socks showing. She looks back at him, stricken. Other hooded masked figures stand dimly behind. Cold moonlight, nobody is hurt. Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering."

## Endings (23 December 2026, Gemini website)
`end-rivals`, `end-truce`, `end-together`, `end-secret`, `end-standin` (3:4, 1728x2304), one chat each with Nano Banana 3; references and
prompts are in `scenes.json`. No refusals. `expelled` reuses Year Two's picture, as Year Three does.
`end-together` was drawn twice. The first (`end-together-first.jpg`) had her asleep on his shoulder, which the story only does at very
high affection, and gave him brown eyes. It was drawn again with the shape asked for in the prompt only (the shape buttons were not on
screen), and still came out 3:4.

## Second-batch scenes (23 December 2026, Gemini website)
`green-skull`, `her-in-the-woods`, `the-goblet`, `the-dragon`, `ball-with-hermione`, `the-single-hair`, `the-basin`, `the-cup`
(4:3, 2304x1728), one chat each with Nano Banana 3; references and prompts are in `scenes.json`. No refusals. `the-goblet` answered
"I seem to be encountering an error" once and was made by Try again, unchanged. None were redrawn.
Small things seen: in `the-goblet` every table wears the same colours; in `the-single-hair` the hair is too small to see; the runes
round the basin are letter-like shapes.

`the-cup` was drawn again: the first (`the-cup-first`) had both in sports clothes, which my prompt asked for. The book has them in robes,
in the maze and in the graveyard, so the second prompt asks for school robes, matching `potion-wears-off`.

## Review fixes, 23 December 2026 (Gemini, model Auto)

New and redrawn pictures; every prompt and its references are in `scenes.json`.
- New: the Cho gown sheet, the lake background, and the scenes badge-cedric, the-half-lift, the-ferret, the-top-box, the-pens,
  after-the-lake, under-the-lake-hermione, under-the-lake-ron, graveyard-cedric, the-gold-thread, back-with-cedric,
  back-with-her, cedric-asks and ball-with-cho.
- Redrawn: under-the-lake, ball-with-her, potion-wears-off (third draw), her-in-the-woods and badge-potter, because they
  did not match their text.
- Drawn twice: the-top-box (the first had school robes in the summer holidays), both lake variants (the first showed three
  hostages where the text has four).
- under-the-lake-guest: an edit of under-the-lake for the path where Hermione went to the ball with Harry, so Krum's
  hostage is a girl from his own school. The first request ran long and the chat was lost; the second was kept.

## 30 December 2026: Ginny (gflow, `nano3`)

### `sheet-ginny-gown` (9:16)

References: `../malfoid-year5/sheets/ginny-14-front.png`

> Reference 1 is a character sheet of a red-haired schoolgirl. Draw the same girl, with the same face, freckles, eyes and hair, a year younger: thirteen, small and slight. She is no longer in school uniform but dressed for a winter ball: a modest warm cream-and-gold gown with elbow-length sleeves, a high neckline and a full floor-length skirt, simple low shoes, her long hair partly pinned back. Same art style as reference 1. Plain pure white background, one full-body figure, standing facing the viewer, arms relaxed, both hands visible, no text, no other people.

### `scene-by-the-fire` (4:3)

References: `sheets/ginny-14-front.png`, `originals/sheet-harry-14.jpg`, `../../../malfoid-webcomic/bible/refs/places/ch15_gryffindor_common_master.png`

> Wide 4:3 illustration for a children's school adventure story. Reference 1 is a red-haired girl, here a year younger, thirteen, small and slight; reference 2 is a boy of fourteen with black hair and round glasses; copy their faces, eye colours, hair and uniform. Reference 3 is the place: copy its style and setting. A red-and-gold common room late in the evening, lit by the fire. The boy sits alone in an armchair, gloomy; the girl sits on the rug beside the chair doing homework, not looking up, keeping him company. Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering.

The owner approved `sheet-ginny-gown` on 30 December 2026.

### `scene-ball-with-ginny` (4:3)

References: `sheets/ginny-gown-front.png`, `originals/sheet-harry-14.jpg`, `../../../malfoid-webcomic/bible/refs/places/great_hall_christmas_master.png`

> Wide 4:3 illustration for a children's school adventure story. Reference 1 is a red-haired girl of thirteen, small and slight, in a cream-and-gold gown; reference 2 is a boy of fourteen with black hair, round glasses and green eyes. Copy their faces, eye colours, hair and her gown; the boy wears plain black formal dress robes. Reference 3 is the place: copy its style and setting. A winter ball in a great hall hung with silver frost. The two children dance at arm's length, his hand politely on her back; she frowns with concentration, counting steps, and he looks down trying not to tread on her feet. Other young dancers around them. Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering.
