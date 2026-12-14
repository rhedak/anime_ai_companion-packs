# Year Two pictures (gflow-cli, 2026-12-14)

All drawn with gflow-cli 0.117.0 (Google Flow, Nano Banana 3, `--model nano3`), one at a time, two minutes apart,
by `draw.py`. The exact prompts and references are in `sheets.json` (character sheets, 9:16) and `scenes.json`
(scenes 4:3, endings 3:4); `python3 draw.py scenes.json` draws whatever is not in `originals/` yet. No names from the
books are used in a prompt. References are the webcomic's sheets and place paintings, and the new sheets.

## Sheets

Six from the webcomic's eleven-year-old sheets, "one year older": Harry, Draconia (uniform and plain robes), Ron,
Hermione; Ginny at eleven from her home sheet plus Hermione's uniform; Riddle at sixteen as a new character in the
Slytherin uniform. All first try. `fit_sheets.py` fits them to 448 x 768 for `story_art.py`.

Lucius's webcomic sheet stops at the knees, so `sheet-lucius-full` (from his turnaround) is queued in `sheets.json`.

## Scenes and endings

Drawn on the first try: cabinet-crack, cauldron-book, brick-wall, under-the-bench, new-brooms, wall-message,
rogue-bludger, duelling-stage, green-common-room, diary-at-her-feet, the-memory, hagrid-taken.

For review: brick-wall has a red train on the Muggle platform (the story's train is behind the wall);
wall-message's red paint runs down onto the floor like blood.

Not drawn yet: the daily image allowance ran out after about 20 draws on the account that day (the webcomic drew
too). Flow's page said "You've reached your usage limit. Please try again later or upgrade for higher limits. You
have not been charged for this generation."; gflow reported it as `TransportTimeoutError`, exit 9, "no ogiZ0b or
iFxMud image result within 180s of clicking submit". Waiting: the-hollow, torn-page, chamber-ginny,
chamber-draconia, chamber-joined, the-sock, and the eight endings.

Another gflow run on the same profile gives `ProfileLockedError` (exit 11, not charged); `draw.py` waits for it.
