# Year Four art: step by step (draft, 22 December 2026)

Maker: **gflow** (`nano3`), with **Gemini web** as the fallback. About 39 pictures, about 50 draws with redraws. Year Three's draws took
about 2 minutes each plus the 30 s pause. The daily allowance is unknown and shared with the webcomic (about 30 was the limit once), so
plan on two to three days.

## Standing rules
- One draw at a time, 30 s apart. No names from the books in any prompt. Never video. Look at every picture at full size.
- **gflow limit** (`draw.py` prints LIMIT, or two timeouts): after an hour try one picture; if refused, gflow is done until the reset.
- **gflow bot check** (exit 10): no gflow draw for an hour.
- **Fallback to Gemini** in either case, only for what it takes well: places, objects, adults, single figures. Scenes with several
  children have mostly been refused or dropped there, so those wait for gflow.
- Gemini: check gemini.google.com/usage first; the signed-in website only, never a paid API; model Auto; one tab, one request at a time.
  A refusal is reported, not reworded around. **Downloading needs the owner's yes** (ask once per batch).

## Step 0. Prepare (no draws)
1. Copy Year Three's `draw.py` and `make_prompts.py`; write `sheets.json`, `scenes.json` and `art.json`.
2. Reuse without drawing: sprites of Hagrid, Snape, Dumbledore, McGonagall (already in the story); Lucius from
   `../malfoid-year2/sheets/lucius-full-front.png`; Pettigrew from the webcomic's `pettigrew-front.png` (front view cropped);
   backgrounds `woods` (`forest_clearing.jpg`), `bathroom` (`ch23_bathroom_whole_master.png`), ball hall
   (`great_hall_christmas_master.png`); Year Two's `end-expelled.jpg`.

## Step 1. Sheets: the children at fourteen (4 draws, gflow)
`draconia-14`, `harry-14`, `hermione-14`, `ron-14`, each in school uniform, from the age-12 sheets in `../malfoid-year2/sheets/`,
same face and hair, a head taller. **Stop: the owner approves these four before anything is drawn from them.**

## Step 2. Sheets: ball clothes (3 draws, gflow)
`draconia-gown` (pale green), `hermione-gown` (blue), `parvati-gown` (from the webcomic's Parvati sheet, aged up).

## Step 3. Sheets: new people (4 draws; Gemini may take the adults)
`cedric`, `cho` (uniforms), `moody` (scarred, magical eye, wooden leg), `voldemort-risen` (the webcomic's Voldemort sheet is the
earlier form: use it for style only).

## Step 4. Cut the sprites (no draws, local)
`story_art.py`: `mask`, `cut`, `check`, `heads`, set face boxes, `faces` (local FLUX, free), `paste`, `check`, `compose`,
`protagonist` (Harry at 14). Expressions for Draconia first, then Ron and Hermione; everyone else `neutral` only.

## Step 5. Backgrounds (5 draws, 16:9; good Gemini work)
`stadium`, `arena`, `office`, `maze`, `graveyard`.

## Step 6. Scenes, first batch: what the year turns on (10 draws, 4:3)
| Picture | Beat | Shows |
|---|---|---|
| `badge-potter` | badges | her badge, in a corridor of yellow ones |
| `badge-stinks` | badges | the box of badges |
| `the-flask` | standin | she holds out a flask on the stairs |
| `ball-with-her` | ball_draconia | the two dancing, the hall staring |
| `under-the-lake` | hostage_draconia | pale hair adrift by a statue |
| `the-potion` | plan | the flask on the basin, her chin up |
| `potion-wears-off` | graveyard_draconia | on her knees in robes too big |
| `her-father` | graveyard_draconia | a man with his mask in his hand |
| `on-her-feet` | feast | standing among a seated table |
| `the-raised-glass` | feast | her glass held a moment too long |

## Step 7. Endings (5 draws, 3:4)
`rivals`, `truce`, `together`, `secret`, `standin`.

## Step 8. Scenes, second batch: if the allowance allows (8 draws)
`green-skull` (dark_mark), `her-in-the-woods` (dark_mark), `the-goblet`, `the-dragon` (task_one), `ball-with-hermione`,
`the-single-hair` (missing), `the-basin` (pensieve), `the-cup` (maze).

## Step 9. Into the story
1. `art` on each beat with `art.variants` by flag, and `[picture …]` marks on the script paragraphs.
2. `look` on the ball casts, a `great-hall-ball` location, the new sprite folders.
3. NOTICE and credit updated; `prompts.md` with every prompt, reference and refusal.
4. Both walkers, then every picture seen in the demo at phone and desktop size.

Commit after each step, pictures included. Publishing (with Year Three version 3) is a separate yes.
