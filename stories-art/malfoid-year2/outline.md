# Malfoid: Year Two — outline (draft)

Story id `malfoid-year2`. Ships from the packs repo, never bundled, like Year One. Unofficial, non-commercial fan work; every
summary and direction below is in our own words (the book was used to check order and facts only, nothing is quoted).

Player: Harry (fixed name), twelve. Romance may develop, very slowly and as fits their age (see the rules in story.json); the counted value is still Trust. Counted: `draconia`, `ron`, `hermione` (as in Year One,
and those three carry over). `[ours?]` = my proposal, waiting for your decision.

`stories-src/malfoid-year2/story.json` is the first full draft (2026-12-14), written from this outline; the story file wins where
they differ (see "Changes while writing" at the end). It has no pictures yet.

## Carry-over from Year One (decided 2026-12-14)

Starting Year Two asks: **start fresh**, or **continue from** a finished Year One game (the app keeps a copy of every ending
reached, `finished-<ending>`, and also offers the auto-save and slots that are at an ending).

- Only the three school-year endings carry: `rivals`, `spark`, `together` (the ids in Year One's `ending`, not the beat ids
  `end_rivals` and so on; the placeholder had the beat ids, so no real save would have been offered). The bad endings do not.
- Year One's flags come over with the prefix `y1_`, and so does the ending (`y1_spark`).
- Trust for Draconia, Ron and Hermione comes over as it was; every other character starts at 0.
- **Fresh** is the book's path: ending `rivals` ("Rivals"), flags `train_refused`, `seeker`, `duel_trap`,
  `troll_saved`, `neville_helped`, `draconia_reported`, `draconia_refused`, and all trust at 0.
- `recap` gives the brain one sentence per thing that matters from Year One.

## The spine (the owner's, 2026-12-14)

1. In Flourish and Blotts Lucius slips the diary into Ginny's cauldron. **What Harry does decides whether Draconia sees it.**
2. If she saw it, she later **tries to steal it back** from Ginny. **What Harry does decides whether she gets it.**
3. If she gets it, **she takes Ginny's role**: the diary works on her, she opens the Chamber without knowing it, and in the
   end she is the one taken into it.
4. If not, Ginny is taken as in the book, and **with enough trust Draconia goes into the Chamber with Harry and Ron**.
5. Everything else follows the book, in our words, bent where these change it.

That makes two routes through the year, picked by one flag:

- **Ginny's route** (`draconia_took_diary` not set): the book's year, with Draconia as a rival or an uneasy ally.
- **Draconia's route** (`draconia_took_diary`): the same events, but the player can read the signs in her (lost hours,
  feathers on her robes, red paint on her sleeve, a diary she will not let anyone see), and everyone, Harry too, suspects
  the wrong Slytherin.

## Beats

Trust thresholds are meant to be reachable from a fresh start (0) with most of the kind choices, and quicker from a carried
`end_spark` or `end_together`. `also` lines (as in Year One) make the carried flags show: `y1_christmas_owl` (they wrote at
Christmas), `y1_draconia_stood` (the forest), `y1_draconia_joined` / `y1_end_together` (the trapdoor), `y1_train_shook_hand`.

| # | Beat | When / where | What happens | Choices (→ next) |
|---|---|---|---|---|
| 1 | `knockturn` | Late July 1992, Knockturn Alley, a dark shop | Harry comes out of the wrong fireplace and hides in a cabinet. Lucius sells things he does not want found by the Ministry and is short with Draconia, who is bored and sharp, and is told a Muggle-born girl beat her in every exam. Harry overhears; she never knows he was there. | Free reply → 2 (a scene to set up Lucius and the pressure on her) |
| 2 | `bookshop` | Next day, Flourish and Blotts | Lockhart's signing; he pulls Harry into a photograph. Draconia sneers at the fame; Ginny snaps back at her. Lucius arrives, needles Mr Weasley, takes Ginny's old Transfiguration book out of her cauldron and puts it back. Mr Weasley goes for him and the shop erupts. | **Stand back next to Draconia** (ask whether her father is always like this) → she watches her father's hands, not the fight, and sees a thin black book go into the cauldron: draconia +1, `draconia_saw_diary` · **Pull Mr Weasley back / help Ron** (book) → ron +1 · **Laugh at her father in front of her** → draconia −1. All → 3 |
| 3 | `barrier` | 1 Sep, King's Cross, then the sky | The barrier will not open (Dobby). The flying car; the Whomping Willow. *With `draconia_saw_diary`:* the narration says she spent the train ride looking for Ginny's compartment and was turned away by the twins. | **Fly the car** (book) → ron +1, `flying_car` · **Wait for the Weasleys** → no car, no Willow, Snape has nothing on them (`no_car`). → 4 |
| 4 | `steal` | Early Sep, the Great Hall at lunch | *Only with `draconia_saw_diary`* (otherwise → 5). Harry is the only one who sees Draconia crouched by Ginny's bag under the Gryffindor bench, the black book half out. | **Stop her** (call Ron and Percy over) → she drops it and walks off white-faced: draconia −1, ron +1, `theft_failed` · **Look away, keep watch for her** → she takes it without a word: draconia +1, `draconia_took_diary` · *Needs draconia ≥ 2:* **Ask her what she's doing** → "It's my father's, and I want to know why it was in her cauldron." He says give it to a teacher; she won't, and takes it: draconia +1, `draconia_took_diary`, `harry_saw_diary`. All → 5 |
| 5 | `pitch` | A Saturday in Sep, the pitch | The Slytherin team turns up with seven new brooms, a gift from Lucius, and Draconia as their Seeker. Hermione says she bought her place. *draconia < 3:* Draconia throws the ugly word for Muggle-borns at her; Ron's backfiring slug curse. *draconia ≥ 3:* she starts it, looks at Harry, and bites it off; Ron's curse goes off anyway `[ours?]`. *Draconia's route:* she is oddly blank afterwards, as if she lost the thread. | **Defend Hermione, hard** → hermione +1, draconia −1 · *Needs draconia ≥ 2:* **Tell Draconia she's better than that** → draconia +1, hermione +1 · **Get Ron to Hagrid's** (book) → ron +1. All → 6 |
| 6 | `halloween` | 31 Oct, a corridor | The voice in the walls, Mrs Norris hanging stiff, the writing on the wall; Harry, Ron and Hermione found at the scene. *Ginny's route:* Draconia in the crowd says the Muggle-borns are next (low trust) or says nothing and looks at Hermione (trust ≥ 3). *Draconia's route:* she is not in the crowd; later she turns up from the wrong direction with red on her cuff and cannot say where she was. | **Tell Dumbledore about the voice** → hermione +1, nobody believes it · **Keep it to yourselves** (book). → 7 |
| 7 | `quidditch` | Nov, the pitch | Harry against Draconia. The rogue Bludger (Dobby), the broken arm, the Snitch; Lockhart takes the bones out of his arm. That night Dobby in the hospital wing, and Colin brought in petrified. | After the Snitch: **Shake her hand** → draconia +1 · **Rub it in** → draconia −1, ron +1 · Say nothing. *Draconia's route, trust ≥ 3:* she comes to the hospital wing door and asks if he saw who brought Colin in, as if afraid of the answer (`also`). → 8 |
| 8 | `duelling` | Dec, the Great Hall | Lockhart's duelling club. Snape pairs Harry with Draconia; she conjures a snake; Harry speaks to it. The school decides Harry is the heir. *Draconia's route:* the snake is the first thing that makes her truly afraid of herself. | **Duel her fairly** → no change · **Hex her while she bows** → draconia −1 (a second attack on a student this year is `bad_expelled`, as in Year One) · *Needs draconia ≥ 3:* **Bow back, and mean it** → draconia +1. Then the snake, free reply → 9 |
| 9 | `polyjuice` | Christmas, the Slytherin common room | Harry and Ron as Crabbe and Goyle (Hermione's cat hair, offstage). *Ginny's route:* Draconia says she does not know who the heir is and wishes she did; her father told her only that a girl died last time. *Draconia's route:* she is frightened, not gloating: she has lost hours, there were feathers in her bed, she writes in something at night that answers. | **Keep the disguise** (book) → 10 · *Needs draconia ≥ 3:* **Tell her it's you** → she is furious, then shaken, and keeps their secret: draconia +1, `draconia_ally`; *with `theft_failed`* she adds that her father's black book is with the Weasley girl. → 10 |
| 10 | `diary` | Jan, the girls' bathroom on the second floor | Moaning Myrtle; a diary thrown into her cistern; the name T. M. Riddle. *Draconia's route:* Harry knows that book: it is the one she took (with `harry_saw_diary` he knows it was her father's). | **Keep it and write in it** (book) → 11 · **Give it to a teacher** → it is lost from the staff room in a week; the story goes on (`gave_diary`). → 11 |
| 11 | `valentine` | 14 Feb, a corridor | Lockhart's singing cards. The diary falls from Harry's bag. *Ginny's route:* Draconia snatches it to read it out (book), Percy makes her give it back; Ginny watches, pale. *Draconia's route:* she sees it, goes white, and is gone before anyone stops her; that week Harry's dormitory is turned over and the diary is gone, though no Slytherin could get in `[ours?]`. | *Ginny's route:* **Grab it back** → draconia −1 · **Let her look, then ask for it** → draconia +1. *Draconia's route:* **Go after her** → she says leave her alone, she is fine: draconia +1 · **Report her** → draconia −1, she is watched (it changes nothing). → 12 |
| 12 | `riddle` | Feb, the dormitory | Riddle's memory: Hagrid and the creature fifty years ago (only if Harry still has the diary; with `gave_diary` this is told as a rumour instead). | Free reply → 13 |
| 13 | `hermione` | Spring, before the match | Hermione and a Ravenclaw prefect petrified, a mirror by them. Hagrid taken to Azkaban; Lucius brings the governors' order and Dumbledore steps down. *Ginny's route:* Draconia gloats (trust < 3), or catches Harry alone and says her father did not tell her this would happen (trust ≥ 3, +1). *Draconia's route:* she is barely at meals. | **Go to Hagrid's hut under the Cloak** (book) → 14 · **Stay put** → the spiders are a rumour; Harry finds Myrtle's clue in Hermione's hand later and the path goes on (`no_spiders`) |
| 14 | `spiders` | That night, the Forbidden Forest | Follow the spiders: Aragog. Hagrid did not do it; the girl died in a bathroom. The car comes back. | **Run when he says to** (book) → 15 · **Stay and ask one more question** → `bad_spiders` |
| 15 | `taken` | June, after the exams | The page in Hermione's hand: the serpent, the pipes. Then the new writing on the wall. *Ginny's route:* Ginny is taken (book). *Draconia's route:* **Draconia** is taken; the Slytherins blame Harry, the Parselmouth. Lockhart is sent, and packs. | *Ginny's route:* **Go with Ron to Lockhart** (book) → 16 · *Ginny's route, needs draconia ≥ 4:* **Fetch Draconia too** → `draconia_joined` → 16; she comes because she knows the book was her father's (`[ours?]`: with `theft_failed` or `draconia_ally` she already says so). *Draconia's route:* **Go with Ron to Lockhart** → 16. **Leave it to the teachers** → `bad_closed` |
| 16 | `chamber` | Myrtle's bathroom, the pipes, the Chamber | Myrtle's sink; the slide down; Lockhart's stolen wand backfires and the roof comes down. *With `draconia_joined`:* she is on Harry's side of the fall and goes on with him; Ron stays with Lockhart. Riddle, the girl on the floor, the serpent, Fawkes, the Hat, the sword. *Draconia's route:* Riddle tells Harry she wrote about him every night, the rival she could not make out, and that a Malfoy opening the Chamber pleases him. *With `draconia_joined`:* Riddle offers her the place her father would want; she says no. | **Fight on** (book) → 17 · *With `draconia_joined`:* **Hold off the serpent, she stabs the diary with the fang** `[ours?]` → draconia +1, `draconia_stabbed_diary` → 17 · **Give Riddle the wand** or **look up into its eyes** → `bad_riddle` |
| 17 | `office` | Dumbledore's office | McGonagall, the Weasleys, Dumbledore back. Lucius arrives with Dobby. *Draconia's route:* Dumbledore tells him whose hands the diary was in, and the father understands what his plan did to his own daughter `[ours?]`. Harry's sock. | **Free Dobby** (book) → `dobby_free` → 18 · **Keep the sock** → 18 |
| 18 | `feast` | The end-of-year feast, then the train | The Mandrakes, everyone wakes; Hagrid back; Lockhart remembers nothing. The ending is picked by condition, as in Year One. | `end_saved` if `draconia_took_diary` · `end_together` if `draconia_joined` · `end_spark` if draconia ≥ 3 · `end_rivals` otherwise |

## Endings

| Ending | Title proposal | Picture |
|---|---|---|
| `end_rivals` | "Rivals Still" (the book's ending) | King's Cross, Draconia walking off beside her father |
| `end_spark` | "A Truce Before Summer" | The train corridor; she stops at their compartment door and says something stiff but kind |
| `end_together` | "Down the Pipes Together" | The four of them (and Ginny) in one compartment |
| `end_saved` | "The Girl in the Chamber" | Draconia on the platform, not with her father, looking back for Harry; with low trust, she looks away |
| `bad_expelled` | "Back to Privet Drive" | Privet Drive, a snapped wand (anytime ending, as in Year One) |
| `bad_closed` | "Hogwarts Closes" | The castle gates chained (anytime: Harry gives up on finding the Chamber) |
| `bad_spiders` | "Follow the Spiders" | The spider hollow, no people shown |
| `bad_riddle` | "The Memory Walks Free" | The Chamber, Riddle holding Harry's wand, no one else shown |

The bad endings stay as gentle as Year One's: nothing shows a hurt child.

## Flags for Year Three

`draconia_saw_diary`, `draconia_took_diary`, `theft_failed`, `draconia_ally`, `draconia_joined`, `draconia_stabbed_diary`,
`flying_car`, `dobby_free`. Year Three's carry-over will take them with a `y2_` prefix.

## Pictures needed

**Sprites (story-only, they are children):** Year One's Draconia, Ron, Hermione, Hagrid, McGonagall, Snape and Dumbledore can be
reused (a year older hardly shows). New: **Ginny** (`ginny_weasley.yaml` is her at ten; she is eleven now, so a sheet in Gryffindor robes), **Lucius** (`lucius.yaml`),
**Dobby** (`dobby.yaml`), **Lockhart** (no sheet yet), **Tom Riddle at sixteen** (no sheet; `tom.yaml` is the Leaky Cauldron's landlord),
**Moaning Myrtle** (no sheet).

**Backgrounds:** in the webcomic already: Knockturn Alley, Flourish and Blotts, King's Cross, the Great Hall, the pitch, Slytherin
and Gryffindor common rooms, the Defence classroom, Hagrid's hut, the forest clearing, a corridor. New: the Whomping Willow,
Myrtle's bathroom, the hospital wing, the spider hollow, the Chamber, Dumbledore's office.

**Ending pictures:** eight.

## Engine

Nothing new is needed: routes are `requires` on choices and `variants` / `also` on scripts, as in Year One. The two-route beats
(5–17) are one beat each with variants on `draconia_took_diary`, not two copies, unless a script grows too far apart.

## Still the same as Year One

Romance only very slowly (they are twelve: shyness and noticing, at most holding hands), nothing quoted from the books, Trust as the value, no Work-mode hand-off.

## Changes while writing (2026-12-14)

- **Ending ids**: Year Two's endings are `rivals`, `truce`, `together`, `saved`, `expelled`, `closed`, `spiders`, `riddle` (beats
  `end_…` and `bad_…`). Year Three's carry-over will test `y2_rivals` and so on.
- **The theft** has four choices: shout for Ron and Percy (fails, Draconia −1, Ron +1), tell her quietly to put it back (fails,
  no change), keep watch for her (she gets it, +1), and, at trust 2, ask her (she gets it, +1, and Harry knows it was her father's).
- **Thresholds** were lowered so that a fresh start can reach Draconia joining (trust 4 at `taken`): "she's better than that" on the
  pitch and the handshake after the match have no gate, bowing back needs 2, telling her at Christmas needs 3. Fetching her costs Ron
  nothing (his sister is in there).
- **The diary and Valentine's Day are one scene** (`valentine`), and "give it to a teacher" was dropped: Harry keeps it in both routes,
  so the Riddle memory always happens.
- **Stealing it back from Harry** in Draconia's route: from his bag in the Quidditch changing room (the Slytherins had the pitch
  next), not from the Gryffindor dormitory, which she could not enter. This replaces the `[ours?]` dormitory idea.
- **Hermione's petrification** (`hermione`) has no trust choice: Draconia's line on the stairs (trust 3, Ginny's route) is text only.
- **Riddle**: in Ginny's route Harry can ask Hagrid straight out; in Draconia's route he can ask her whether she took it.
- **Expulsion**: hexing her at the duelling club is a warning (`hexed_duel`); hexing her again on Valentine's Day is `bad_expelled`.
- **The four `[ours?]` items above are in the draft as written** (she bites the slur back, she goes in because it was her father's book,
  she stabs the diary, Lucius learns it nearly killed her); say if any should go.

## Revision, 22 December 2026
- With trust 3 the pitch choices fit the slur she bit back. In her diary route Harry can tell McGonagall or stay close to her, and the ending answers it. Earlier choices that nothing read now show up as a line. Without the car they outrun the spiders.
