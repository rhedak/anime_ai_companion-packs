# Year Five art: step by step (25 December 2026, nothing drawn yet)

Maker: **gflow** (`nano3`), with **Gemini web** as the fallback. 54 draws (6 sheets, 9 backgrounds, 32 scenes, 7 endings),
about 65 with redraws. The daily allowance is unknown and shared with the webcomic (it came after 75 pictures on 22 December),
and it was used up on 25 December, so start on the 26th.

## Standing rules
- One draw at a time, 30 s apart. No names from the books in any prompt. Never video. Look at every picture at full size.
- **gflow limit** (`draw.py` prints LIMIT, or two timeouts): after an hour try one picture; if refused, gflow is done until the reset.
- **gflow bot check** (exit 10): no gflow draw for an hour.
- **Fallback to Gemini** in either case, only for what it takes well: places, objects, adults, single figures.
- Gemini: check gemini.google.com/usage first; the signed-in website only, never a paid API; model Auto; one tab, one request at a time.
  A refusal is reported, not reworded around. **Downloading needs the owner's yes** (ask once per batch).

## Step 1. Sheets: the new people (6 draws)
**All six sheets are approved** (`umbridge` on 25 December 2026, the other five on 26 December 2026), so `queue.sh` draws
every background, scene and ending. This goes before any older note of pictures held back for a sheet.

`python3 draw.py sheets.json`: `umbridge`, `luna`, `kreacher`, `ginny-14`, `neville-15`, `sirius-home` (washed and in a house
coat; Year Three's sheet is the man just out of prison). The owner approved all six.

Luna's sheet was drawn with her wand behind her ear; the owner had it taken out on 2026-12-26 (`fixes/sheet-luna-wand.json`, local FLUX, the drawing as it came is `originals/sheet-luna-wand.jpg`). Drawing the sheet again from `sheets.json` brings the wand back.
Kreacher's eyes came out green and were made grey (`fixes/sheet-kreacher-eyes.py`; the drawing as it came is
`originals/sheet-kreacher-green.jpg`). For the sprites: Neville's sheet has a faint shadow under his feet.

## Step 2. What is reused without drawing
| Who or what | From |
|---|---|
| Draconia, Harry, Ron, Hermione, Cho sheets | `../malfoid-year4/sheets/` (a year older does not need a new sheet) |
| Lucius sheet | `../malfoid-year2/sheets/lucius-full-front.png` |
| Bellatrix, Fudge | the webcomic's `bellatrix-front.png`, `fudge-front.png` |
| Sprites of Dumbledore, McGonagall, Snape, Hagrid, Cedric, Cho | already in the story |
| `common-room` background | the webcomic's `ch15_gryffindor_common_master.png` |
| `classroom`, `pitch` and seven other backgrounds | already in the story |
| `expelled` ending | Year Two's `end-expelled.jpg` |

## Step 3. Backgrounds, scenes and endings (48 draws)
`python3 draw.py scenes.json` draws them in this order: the 9 backgrounds, 19 scenes (what she does, then Hermione and Cho), the 7 endings, then 13
more scenes if the allowance allows. Kreacher, Neville and the second batch can wait for another day.

## Step 4. Cut the sprites (no draws, local)
**Done on 26 December 2026** (`art.json`, `fit_sheets.py`, `pockets.py`, `badge.py`). Cho's face box had to grow to
`[21, 30, 79, 86]` so no ghost of the old eyebrows stays. Stage casts are in `story.json` for Luna (`thestrals`, `ride`),
Umbridge (`umbridge`, `office`) and Bellatrix (`veil`, `veil_without`). Ginny, Neville and Kreacher have sprites but no
scripted cast: the stage has three places and theirs were taken. Still to do in step 5: the backgrounds and pictures.

Copy Year Four's `fit_sheets.py` and `art.json`; `story_art.py`: `mask`, `cut`, `check`, `heads`, face boxes, `faces` (local
FLUX), `paste`, `compose`. New sprites: `umbridge`, `bellatrix`, `luna`, `ginny`, `neville`, `kreacher`, `sirius` (replaces the
copied Year Three one). `neutral` only, except Umbridge (`happy`, `angry`), Sirius (`happy`, `sad`, `angry`) and Cho (below).

**Cho's expressions:** she is already in the story, but with `neutral` only, which is a smile, so she smiles through the
quarrel in `the_sneak`. Draw `happy`, `sad`, `angry`, `shy` and `surprised` (no `thinking`: it tends to read as sad). In the
copied `art.json`, give `cho` those five in `expressions`; her sheet and face box (`[25, 40, 75, 80]`, head 0.34) are Year
Four's and stay. Local FLUX, no gflow draws; look at all five in `expressions.png`.

| Expression | For |
|---|---|
| `happy` | `valentine` (cast so already) |
| `sad` | `the_sneak` (cast so already); what the brain picks when she talks about Cedric |
| `angry` | the quarrel, when the brain has her answer back; her walking out on Valentine's Day |
| `shy`, `surprised` | what the brain picks in its own scenes |

`mistletoe` gets no cast: she is only there if Cedric died, and a cast shows on every route. Year Four casts her `happy`
too and has only `neutral`; her `happy.webp` could go there the next time Year Four is published.

**Draconia's prefect badge:** no new sheet. A small local script pastes the same little silver badge onto each of her copied
sprites, so her face and figure stay exactly Year Four's. The Squad's badge is too small to tell apart at that size.

## Step 5. Into the story
**Done on 26 December 2026** (items 1 to 5), except that `scene-through-the-veil-without-her` is named in `story.json`
and `art.json` and not yet drawn. When it is: `story_art.py art.json places through-the-veil-without-her`. Both walkers
gave the same result before and after the wiring; seen in the demo at desktop and phone size. `at-the-forest-edge` shows
four of the six (Ginny and Neville are missing from the picture).

1. `art` on each beat, with `art.variants` as below, and `[picture …]` marks on the script paragraphs.
2. `bg` for `grimmauld`, `courtroom`, `ministry-corridor`, `common-room`, `hogsmeade`, `requirement`, `umbridge-office`,
   `prophecy-hall`, `veil-room` and `tea-shop`.
3. Casts, now that the sprites exist: Umbridge (`umbridge`, `office`), Luna (`thestrals`, `ride`), Ginny (`office`), Neville
   (`ride`), Bellatrix (`veil`, `veil_without`).
4. NOTICE and credit updated; `prompts.md` with every prompt, reference and refusal.
5. Both walkers, then every picture seen in the demo at phone and desktop size.

| Beat | Picture | When |
|---|---|---|
| dementors | `the-silver-stag` | always |
| tapestry | `the-tapestry` | always |
| letter | `the-letter` | always |
| hearing_for | `she-stands` | always |
| hearing_against | `she-accuses-sign` | `sign` and trust 5 or more |
| hearing_against | `she-accuses` | otherwise |
| hearing_out | `by-the-wall` | always |
| thestrals | `the-black-horses` | `y4_cedric_died` |
| thestrals | `the-empty-shafts` | otherwise |
| umbridge | `across-the-library-table` | always |
| fire | `face-in-the-fire` | always |
| the_idea | `the-plan` | always |
| hogs_head | `across-the-street` | always |
| lessons | `the-silver-mist` | `da` |
| lessons | `on-the-stairs` | `spy` |
| lessons | `wand-in-your-face` | otherwise |
| mistletoe | `under-the-mistletoe` | `y4_cedric_died`, else none |
| breakout | `the-newspaper` | always |
| valentine | `in-the-tea-shop` | always |
| evening | `turning-the-badge` | always |
| raid | `against-the-wall` | `da` |
| raid | `foot-of-the-stairs` | otherwise |
| the_sneak | `sides` | always |
| office | `held-in-the-office` | `da` |
| office | `holding-ginny` | otherwise |
| ride | `she-comes-down-the-lawn` | trust 7 or more, `knows_sirius`, `da` or `spy` |
| ride | `at-the-forest-edge` | otherwise |
| prophecy | `her-father-holds-out-his-hand` | always |
| prophecy_without | `the-glass-ball` | always |
| veil | `through-the-veil` | always |
| veil_without | `through-the-veil-without-her` | always |
| after | `on-the-office-stairs` | always |

Endings: `forgiven`, `blame`, `army`, `mask`, `rivals`, `truce`, `prophecy` (and the reused `expelled`).

Commit after each step, pictures included. Publishing is a separate yes.
