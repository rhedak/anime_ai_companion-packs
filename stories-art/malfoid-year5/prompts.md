# Year Five pictures: what was drawn

gflow 0.122.0, Nano Banana 3 (`nano3`), with `draw.py`; the prompts and references are the JSON entries below. `sheet-umbridge` was drawn earlier (25 December).

## Run of 26 December 2026

13 pictures drawn from about 07:21 JST. No prompt was refused and there was no bot check. Flow's usage limit (exit 47, not charged) stopped the run at `bg-veil-room`, and refused it again after an hour with no draw (08:46 JST). Estimated reset: about 20:48 JST. No Gemini, no redraws.

| Picture | JSON file | Aspect | References | Seen at review |
|---|---|---|---|---|
| `sheet-luna` | `sheets.json` | 9:16 | `../malfoid-year4/sheets/hermione-14-front.png` | Came with her wand behind her ear. The owner had it removed later (another session, local FLUX; original: sheet-luna-wand.jpg). |
| `sheet-kreacher` | `sheets.json` | 9:16 | `../../../malfoid-webcomic/bible/refs/dobby-front.png` | Eyes came out green; made grey later by another session (original: sheet-kreacher-green.jpg). Line work is more hatched than the other sheets. |
| `sheet-ginny-14` | `sheets.json` | 9:16 | `../../../malfoid-webcomic/bible/refs/ginny-weasley-front.png` | Nothing wrong seen. |
| `sheet-neville-15` | `sheets.json` | 9:16 | `../../../malfoid-webcomic/bible/refs/neville-longbottom-gryffindor-front.png` | Faint shadow under his feet; watch for it when cutting the sprite. |
| `sheet-sirius-home` | `sheets.json` | 9:16 | `../malfoid-year3/sheets/sirius-adult-front.png` | Face is drawn a little more realistically than the pupils' sheets. |
| `bg-grimmauld` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/drawing_room.png` | Nothing wrong seen. |
| `bg-courtroom` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/first_year_chamber_master.png` | Nothing wrong seen. |
| `bg-ministry-corridor` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/gringotts_hall_master.png` | Nothing wrong seen. |
| `bg-hogsmeade` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/hogsmeade_station_master.png` | Nothing wrong seen. |
| `bg-requirement` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/ch22_library_master.png` | Nothing wrong seen. |
| `bg-tea-shop` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/leaky_cauldron_master.png` | Nothing wrong seen. |
| `bg-umbridge-office` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/ch21_snape_office_master.png` | Nothing wrong seen. |
| `bg-prophecy-hall` | `scenes.json` | 16:9 | `../../../malfoid-webcomic/bible/refs/places/ch28_restricted_inside_night.png` | Nothing wrong seen. |

## Gemini, the same day

gflow had reached its limit and Flow in Chrome shares that allowance, so the rest went to the signed-in Gemini website (model picker on Auto, one request at a time), the webcomic's fallback order. Gemini stayed under 90% of its limits: 53% of the 5-hour window and 36% of the week at the end.

Every send is in `gemini.json` in order, with its prompt, references and result, the redraws included. References are the ones in `scenes.json`, uploaded as JPEG copies. 4:3 came out 2304x1728 and 3:4 came out 1728x2304. 40 pictures kept from 51 draws, four of them replaced after the second playtest. The 16:9 veil room came out 2688x1512.

Anything other than a plain keep:

| Picture | Result |
|---|---|
| `scene-against-the-wall` | Kept: the boys hold her in the middle of the corridor, not against the wall. |
| `scene-sides` | Redrawn: two of them held hands. |
| `end-truce` | Redrawn: the boy's hood was lined in green. |
| `scene-the-silver-stag` | Redrawn: school robes on a summer evening. |
| `scene-the-tapestry` | Kept: the lettering on the family tree ribbons is nonsense. |
| `scene-the-empty-shafts` | Redrawn: the girl's eyes were blue and the boy wore an ear stud. |
| `scene-the-empty-shafts` | Kept; eyes greyed afterwards (grey_eyes.py). |
| `scene-the-black-horses` | Redrawn: the horse was harnessed to a railway car on rails. |
| `scene-the-black-horses` | Redrawn: the boy looked about eleven and his eyes were dark blue. |
| `scene-the-black-horses` | Kept; eyes greyed afterwards (grey_eyes.py). |
| `scene-under-the-mistletoe` | Kept: she stands a little to one side of the mistletoe and her eyes are not visibly wet. |
| `scene-turning-the-badge` | Not kept: the pose showed too much bare leg for a pupil. Deleted. |
| `scene-at-the-forest-edge` | Kept; eyes greyed afterwards (grey_eyes.py). |
| `bg-veil-room` | Declined: "I'm having a hard time fulfilling your request". Not reworded. |
| `bg-veil-room` | Kept: the same prompt and reference again, a few hours later. |
| `scene-through-the-veil` | Kept; her eyes came out bright blue and were muted afterwards (grey_eyes.py). |
| `scene-through-the-veil-without-her` | Kept, drawn at about 16:41 after gflow refused it once more (exit 47, not charged): he reads more as stumbling back through the arch than falling, and she looks startled. |

`grey_eyes.py` made Luna's irises grey in `scene-the-empty-shafts`, `scene-the-black-horses` and `scene-at-the-forest-edge` (the downloads are in git, commit b486b0a or earlier), and took Draconia's most of the way to grey in `scene-through-the-veil`, whose download is not in git.

Nothing is left to draw.

## Four redraws after the second playtest, the same evening

gflow refused one try at about 19:05 JST (exit 47, not charged), so these went to the Gemini website. Gemini's limits read 67% of the 5-hour window and 42% of the week afterwards. The earlier versions are in git (commit 22e7f3d).

| Picture | What was wrong | Result |
|---|---|---|
| `scene-the-silver-mist` | A fox head already came from her wand, and the boy stood by her before the choice to stand with her. | Kept: a shapeless wisp, she stands alone. |
| `scene-she-stands` | Pupils in uniform at a summer hearing. | Kept: adults only. |
| `scene-she-accuses` | Pupils in uniform, and an empty chained chair where the accused should be. | Kept: adults only, no chair, she points at the viewer. |
| `scene-across-the-street` | Two figures with their heads cut off inside the pub. | Kept: nobody inside. |

## 30 December 2026: Ginny (gflow, `nano3`)

### `scene-did-you-forget` (4:3)

References: `sheets/ginny-14-front.png`, `../malfoid-year4/sheets/harry-14-front.png`, `originals/bg-grimmauld.jpg`

> Wide 4:3 illustration for a children's school adventure story. Reference 1 is a red-haired girl of fourteen, reference 2 a boy of fifteen with black hair, round glasses and bright green eyes; copy their faces, eye colours and hair, but dress them in warm winter home clothes, knitted jumpers. Reference 3 shows the style and mood of the house: copy its style, not its layout. A dim, dusty bedroom in an old town house at Christmas. The boy sits hunched on the edge of a bed; the girl stands in the doorway with her arms folded, angry and hurt, looking at him. Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering.

### `scene-at-the-forest-edge` (4:3)

References: `../malfoid-year4/sheets/harry-14-front.png`, `../malfoid-year4/sheets/ron-14-front.png`, `../malfoid-year4/sheets/hermione-14-front.png`, `sheets/luna-front.png`, `../../../malfoid-webcomic/bible/refs/places/forest_clearing.jpg`, `sheets/ginny-14-front.png`, `sheets/neville-15-front.png`

> Wide 4:3 illustration for a children’s school adventure story. Character sheets: reference 1 is the black-haired boy of fifteen with round glasses and bright green eyes, reference 2 is the tall ginger-haired boy, reference 3 is the girl with curly brown hair, reference 4 is the girl with long dirty-blonde hair. Copy their faces, eye colours, hair and clothes unless said otherwise. Reference 5 is the place: copy its style and setting. Reference 6 is the red-haired girl of fourteen, reference 7 the round-faced boy of fifteen; dress them in the same school uniform as the others. At dusk at the edge of a dark forest six teenagers stand with tall black skeletal winged horses; the dreamy girl strokes one, while the ginger boy and the curly-haired girl feel about in the air for something they cannot see. All six are fully in view and each appears exactly once: the black-haired boy, the ginger boy, the curly-haired girl, the dreamy girl, the red-haired girl and the round-faced boy. Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering.

The forest edge was drawn again with all six; the four-person picture is `originals/scene-at-the-forest-edge-four.jpg`. Accepted on the first draw.
