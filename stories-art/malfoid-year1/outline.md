# Malfoid: Year One (Story mode), outline draft

Story id proposal: `malfoid-year1`. Ships from the packs repo, never bundled. Unofficial, non-commercial fan work; every summary and
direction below is in our own words (the books were used to check order and facts only, nothing is quoted).

Player: Harry (fixed name). Draconia follows the book Draco's Year 1 arc unless the player's choices bend it.
Year 1 has no romance: the bond values are trust and friendship (or rivalry). Romance only starts in later years.

Bond values tracked in Year 1: `draconia`, `hermione`, `ron`. Flags carry over to Year 2 later.

`[ours?]` = my proposal, waiting for your decision.

## Changes of 2026-12-10 (first batch from `review-2026-12-10.md`)

`story.json` wins over the table below, which is the first draft. Decided by the owner: Draconia's trust can go down; the
coldest opening (say nothing, then refuse sharply) stays shut out of the friendly endings; she may refuse to come in June,
and what Harry says decides it; one earlier bad end; only Draconia, Ron and Hermione are counted in Year 1; the handshake,
Draconia calming Neville and Dumbledore naming her all stay.
After the owner's play test: if she came along, Dumbledore gives her ten points, as many as Neville, and Gryffindor and
Slytherin share the House Cup.

- New `legs` (January, after `christmas`): Neville's legs. Help him · ask if that was a fair fight (draconia +1) · jinx her back (-1).
- New `forest_walk` (May, before `forest`): talk about flying (+1) · say nothing · mock her (-1).
- New `ask` (June, from `exams`, needs trust 2): the truth (yes at trust 3) · praise her flying (yes at trust 4) · a dare (always no, -1).
  A yes also needs one shared secret (the duel, the dragon or the forest), costs Ron 1 and sets `draconia_joined`.
- Earlier bad end: hexing her at either duel beat earns McGonagall's warning (`hexed_early`); attacking her again, in
  November or in January, is `bad_expelled`.
- Later scenes react to earlier choices through `script.also`.

## Main path (book Harry) and the branches

| # | Beat | When / where | What happens | Choices (→ next) |
|---|---|---|---|---|
| 1 | `malkins` | 31 Jul 1991, Madam Malkin's | Same beats as the sister short: she talks brooms and houses, sneers at Hagrid, never gets his name. | Talk openly, ask about flying → draconia +1, `malkin_kind` · Shut her down (book) → no change. Both → 2 |
| 2 | `train` | 1 Sep, Hogwarts Express | Ron, then Draconia with Crabbe and Goyle. She offers her hand. | Refuse sharply (book) → ron +1 · Refuse, but kindly → ron +1, draconia +1, `train_door_open` · Shake it and still defend Ron `[ours?]` → draconia +2, ron −1, `train_shook_hand`. All → 3 |
| 3 | `sorting` | Great Hall | The Hat; Gryffindor; Draconia to Slytherin at once. First weeks and Snape compressed into the narration. | Free reply → 4 (a Slytherin-Harry route is a later extension) |
| 4 | `flying` | Late Sep, the lawn | Neville falls, Draconia takes the Remembrall and takes off. Hermione says to stay on the ground. | Go after her (book) → 5a, `seeker` · Stay on the ground (Hermione) → 5b, hermione +1 · *Needs draconia ≥ 2:* call up to her and make it a race instead of a fight → 5a, `seeker`, `flying_race`, draconia +1 |
| 5a | `seeker` | That evening | McGonagall, Wood, Seeker. Draconia, stung, challenges him to a wizard's duel at midnight. | Accept (book) → 6 · Decline → 7, `skipped_duel` |
| 5b | `grounded` | That evening | No Seeker. She lands, throws the Remembrall into a tree, mocks him for staying down, challenges him to the duel. | Accept → 6 · Decline → 7, `skipped_duel` |
| 6 | `duel` | Midnight, trophy room | *draconia < 2:* she never comes, Filch does (she tipped him off, `duel_trap`). *draconia ≥ 2:* she comes with Crabbe as her second, Filch comes anyway, she runs with them and sees Fluffy (`draconia_saw_fluffy`). The flight ends at the third-floor door and Fluffy. | Free reply → 7 (the condition picks the version, not the player) |
| 7 | `halloween` | 31 Oct | The troll; Hermione in the girls' bathroom. | Go after her (book) → 8, hermione +2, `troll_saved` · Tell a teacher → 8, `troll_teacher` (Hermione's friendship comes later and slower) |
| 8 | `quidditch` | Nov, the pitch | *Only with `seeker`:* first match, the jinxed broom, the Snitch. Draconia in the Slytherin stands (with draconia ≥ 3 she is seen not cheering against him). Without `seeker`, Harry watches from the stands and the beat is a short scene. | → 9 |
| 9 | `christmas` | Dec, Hogwarts | The Cloak, the Mirror of Erised. Draconia went home. | Heed Dumbledore (book) → 10 · *draconia ≥ 2:* also send her a Christmas note with Hedwig → 10, `christmas_owl`, draconia +1 (a stiff reply comes back) · Keep going back to the Mirror → `bad_expelled` |
| 10 | `norbert` | Apr, Hagrid's hut | The dragon egg; Draconia sees through the window. | Ignore her, smuggle Norbert at midnight (book) → 11, `draconia_reported` · *draconia ≥ 3:* talk to her and ask her to keep the secret → 11, `draconia_warned`, draconia +1 (that night she comes to warn them about Filch and is caught with them instead of catching them) |
| 11 | `forest` | Late May, the Forbidden Forest | Detention; the groups change and Harry ends up with Draconia and Fang. The dead unicorn, the hooded figure. | Stand your ground: *draconia < 3:* she screams and runs (book); *draconia ≥ 3:* she grabs his sleeve, stays, then runs for Hagrid (`draconia_stood`) → 12 · Go deeper into the forest alone → `bad_forest` |
| 12 | `exams` | June | Exams, Hagrid's slip about the music, McGonagall dismisses them, Dumbledore is away. | Go tonight with Ron and Hermione (book) → 13 · *Needs (`draconia_saw_fluffy` or `draconia_warned` or `draconia_stood`) and draconia ≥ 4:* ask Draconia too → 13, `draconia_joined` · Leave it to the teachers → `bad_stone_lost` |
| 13 | `trapdoor` | That night | Neville in the common room, Fluffy, the Devil's Snare, the flying keys. With `draconia_joined`, she and Harry chase the key together and she talks Neville down instead of Hermione's curse `[ours?]`. | → 14 (panicking in the Snare and fighting it → `bad_stone_lost`) |
| 14 | `chess` | The chessboard | Ron's sacrifice. Then Snape's potion riddle; Hermione goes back (with `draconia_joined`, Draconia goes back with her to fetch Ron and owl Dumbledore). | → 15 |
| 15 | `quirrell` | The Mirror chamber | Quirrell, the face on the back of his head, the offer to bring Harry's parents back. | Refuse (book) → 16 · Give him the Stone → `bad_dark_lord` |
| 16 | `feast` | Hospital wing, then the Great Hall | Dumbledore's talk, the last-minute points, Gryffindor win the House Cup. With `draconia_joined`, Dumbledore also names her `[ours?]`: ten points for her too, so Gryffindor and Slytherin share the Cup. | Ending picked by condition: `end_together` if `draconia_joined` · `end_spark` if draconia ≥ 3 · `end_rivals` otherwise |

## Endings

Year 1 endings close the school year and keep their flags for Year 2. They are not who Harry marries; that comes at the end of Year 7.

| Ending | Title proposal | Picture |
|---|---|---|
| `end_rivals` | "Rivals" (the book's ending: King's Cross, back to the Dursleys) | King's Cross, Harry alone with his trunk, Draconia walking away with her parents |
| `end_spark` | "Not Quite Enemies" (she says something stiff but kind at the platform) | King's Cross, she looks back at him |
| `end_together` | "Four Through the Trapdoor" (she shares the compartment on the way home) | The train, the four of them |
| `bad_expelled` | "Back to the Cupboard" | Privet Drive, a snapped wand |
| `bad_forest` | "Lost in the Forest" | Dark forest, the hooded figure |
| `bad_stone_lost` | "The Stone Was Taken" | The empty Mirror chamber |
| `bad_dark_lord` | "He Returns" | Quirrell's turban unwound, red eyes |

Bad endings can also be reached from any beat when the player does something reckless enough (the brain is told the rule; the
server only accepts these ending ids from anywhere).

## Pictures needed

**Sprites (story-only, never companion packs, because they are children):** Draconia (Slytherin uniform), Ron, Hermione, Neville,
Hagrid, McGonagall, Snape, Dumbledore, Quirrell; Harry as the protagonist bust. All have approved webcomic sheets
(`bible/characters/*_gryffindor.yaml`, `draconia_eleven_slytherin.yaml`, ...). One neutral picture each is enough to start (Story mode falls
back to neutral); more expressions later. Pansy, Crabbe, Goyle, Filch, Hooch, Wood and Firenze stay in the text for now.

**Backgrounds (16:9):** Madam Malkin's, train compartment, Great Hall, the lawn, trophy room, third-floor door / Fluffy, girls' bathroom,
Quidditch pitch, Mirror classroom, Hagrid's hut, Forbidden Forest, Gryffindor common room, trapdoor chambers (Snare, keys, chessboard,
Mirror chamber), hospital wing, King's Cross. About half exist in the webcomic (`bible/places/`, `video-animated/art16x9/`); the rest via
Gemini, matching the comic style.

**Ending pictures:** seven (three year ends, four bad ends).

## Engine changes needed (app repo, `dev`)

Needed for Year 1:
1. **Branch conditions** (`requires`: flags, minimum bond). The server only shows the brain the branches whose conditions hold.
2. **The server applies a branch's flags and bond** when the beat advances, and only accepts the current beat's visible next beats (plus
   the anytime bad endings). Today the brain can jump to any beat and invent flags, which would make conditions meaningless.
3. **Story-only sprites** (`<story>/sprites/<character>/<emotion>.webp`, and the protagonist bust), so the children never show up as
   picture packs in the companion's Looks menu.
4. **Prompt and labels from the story file:** no hard-coded "Japanese visual novel" or university; a genre line, director rules (ages,
   no romance in Year 1, never quote the books, canon facts), a time label instead of "Day N" ("September 1991"), a fixed protagonist
   name, and a per-story label for the bond value.
5. **Anytime endings** (bad ends reachable from every beat, with a rule in words).
6. **No Work mode suggestion** for this story (a per-story switch).

Needed to ship it:
7. **Stories in the packs index**: a `story` kind, download only after the same question as a pack (size, host), checksum, installed into
   `data/stories/<id>/`.

Later (Year 2):
8. **Carry-over**: start Year 2 from a Year 1 ending save (flags and bond).

## Revision, 22 December 2026
- Pictures no longer give things away (Dumbledore, Draconia at the window). Looking for the Mirror again has its own expulsion text; with trust 4 the dragon plan gets her warning them, not reporting them. Small Ron and Hermione lines at the feast.
