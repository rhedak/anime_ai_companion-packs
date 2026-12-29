# Year Two pictures (gflow-cli, 2026-12-14)

All drawn with gflow-cli 0.117.0 (Google Flow, Nano Banana 3, `--model nano3`), one at a time, two minutes apart,
by `draw.py`. The exact prompts and references are in `sheets.json` (character sheets, 9:16) and `scenes.json`
(scenes 4:3, endings 3:4); `python3 draw.py scenes.json` draws whatever is not in `originals/` yet. No names from the
books are used in a prompt. References are the webcomic's sheets and place paintings, and the new sheets.

## Sheets

Six from the webcomic's eleven-year-old sheets, "one year older": Harry, Draconia (uniform and plain robes), Ron,
Hermione; Ginny at eleven from her home sheet plus Hermione's uniform; Riddle at sixteen as a new character in the
Slytherin uniform. All first try. `fit_sheets.py` fits them to 448 x 768 for `story_art.py`.

Lucius's webcomic sheet stops at the knees, so `sheet-lucius-full` was drawn from his turnaround on 2026-12-15
(first try, full length with the cane). His "happy" face edit is a wide friendly smile, not a cold one.

## Scenes and endings

Drawn on the first try: cabinet-crack, cauldron-book, brick-wall, under-the-bench, new-brooms, wall-message,
rogue-bludger, duelling-stage, green-common-room, diary-at-her-feet, the-memory, hagrid-taken.

For review: brick-wall has a red train on the Muggle platform (the story's train is behind the wall);
wall-message's red paint runs down onto the floor like blood.

The daily image allowance then ran out after about 20 draws on the account that day (the webcomic drew
too). Flow's page said "You've reached your usage limit. Please try again later or upgrade for higher limits. You
have not been charged for this generation."; gflow 0.117 reported it as `TransportTimeoutError`, exit 9, "no ogiZ0b or
iFxMud image result within 180s of clicking submit", and 0.118 as `ModelQuotaReachedError`, exit 47, with an estimated
reset time (24 hours after the first generation of that limit).

Drawn on 2026-12-15 with gflow 0.118 (the checkout of PR #2080, so Chrome stayed hidden), all on the first try:
the-hollow, torn-page, chamber-ginny, chamber-draconia, chamber-joined, the-sock, and the eight endings (rivals,
truce, together, saved, expelled, closed, spiders, riddle). That night Flow's projects page had changed and gflow
could no longer create a project (`UiSelectorDriftError`, exit 23, "new-project button ... did not become visible");
`GFLOW_PROJECT=<id>` makes `draw.py` draw into an existing project instead.

Small things in them: Fang looks more like a labrador than a boarhound in the-hollow; Draconia looks a little young in
end-rivals and end-saved; end-expelled has brick inside the room around the window. None worth a redraw.

Another gflow run on the same profile gives `ProfileLockedError` (exit 11, not charged); `draw.py` waits for it.

## Missing backgrounds and Lockhart (2026-12-29)

Drawn with gflow-cli 0.122.0 (`--model nano3`), 30 s apart, by `draw.py`:
- `bg-chamber` (`16:9`, in `scenes.json`, ref `originals/scene-chamber-ginny.jpg`): empty Chamber of Secrets background matching `chamber-ginny`, first try.
- `sheet-lockhart` (`9:16`, in `sheets.json`, refs `originals/scene-duelling-stage.jpg` and `originals/sheet-lucius-full.jpg`): full-body front sheet of Lockhart matching his plum-and-gold stage outfit, first try; `happy` expression drawn locally with FLUX.2 klein 4B and cleaned with `scripts/clean-edges.py`.
- `dumbledore-office` and `castle-gates` backgrounds reused from Year Four (`office.webp`) and Year Three (`castle-gates.webp`) for cross-year continuity.
