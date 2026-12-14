# Malfoid: Year Two — outline (draft)

`stories-src/malfoid-year2/story.json` is a **placeholder** for now: two scenes (the Diagon Alley bookshop, August 1992, then
"To Be Continued") that exist to try the carry-over from Year One. The real outline of the year comes next.

## Carry-over from Year One (decided 2026-12-14)

Starting Year Two asks: **start fresh**, or **continue from** a finished Year One game (the app keeps a copy of every ending
reached, `finished-<ending>`, and also offers the auto-save and slots that are at an ending).

- Only the three school-year endings carry: `end_rivals`, `end_spark`, `end_together`. The bad endings (`bad_expelled`,
  `bad_forest`, `bad_stone_lost`, `bad_dark_lord`) do not.
- Year One's flags come over with the prefix `y1_`, and so does the ending (`y1_end_spark`). Test them in `requires`,
  `variants` and `also` like Year Two's own flags.
- Trust for Draconia, Ron and Hermione comes over as it was; every other character starts at 0.
- **Fresh** is the book's path: ending `end_rivals` ("Rivals"), flags `train_refused`, `seeker`, `duel_trap`,
  `troll_saved`, `neville_helped`, `draconia_reported`, `draconia_refused`, and all trust at 0.
- `recap` gives the brain one sentence per thing that matters from Year One (ending, train, Seeker, Christmas note,
  the dragon, the forest, the troll). Add to it as Year Two starts to depend on more.

## Still the same as Year One

No romance (they are twelve), nothing quoted from the books, Trust as the value, no Work-mode hand-off.
