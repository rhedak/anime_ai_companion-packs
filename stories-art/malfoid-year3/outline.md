# Malfoid: Year Three — outline (draft, 2026-12-15)

Story id `malfoid-year3`. Ships from the packs repo, never bundled, like Years One and Two. Unofficial, non-commercial fan work;
every summary and direction is in our own words (the book is used only to check order and facts, nothing is quoted).

Player: Harry (fixed name), thirteen. Romance may develop, very slowly and as fits their age (see the rules in story.json); the counted value is still Trust. Counted: `draconia`, `ron`, `hermione` (they carry over
from Year Two). `[ours?]` = my proposal, waiting for your decision.

## The rule for the whole year (the owner's, 2026-12-15)

How Harry treats Draconia decides **four things**, and every one of them can go well, go badly, or never come up. **Whatever she does,
the year still ends the way the book's does**: Sirius escapes on the hippogriff, Pettigrew gets away, Lupin leaves, Harry has a
godfather he cannot yet live with. The only exceptions are the **bad endings**, which are allowed to leave that path.

| Thread | Good for Harry | Middle | Bad for Harry |
|---|---|---|---|
| **Hogsmeade** (Halloween) | she helps him in and out unseen | she keeps quiet, sees nothing | she catches him and tells Snape (as in the book) |
| **The Time-Turner** (autumn) | she notices and **covers it up** | she notices and says nothing yet | she **tells a teacher**; it is taken away. **Bad ending** at the climax (`bad_turner`) |
| **The hippogriff** (September, then the hearing) | she is **not hurt at all** (Harry warned her, she bowed) | she is scratched and **admits it was nothing** | she is scratched and **plays it up**; her father makes it a case (as in the book) |
| **Sirius's rescue** (June) | she **helps** (delays Snape and the Ministry) | she stays out of it | she **helps Snape**: the Ministry and the dementors come sooner; too slow a rescue is `bad_kiss` |

## Carry-over from Year Two

Same system as Year Two (`carryOver`): **start fresh** or **continue from** a finished Year Two.

- Endings that carry: `rivals`, `truce`, `together`, `saved` (ids as in Year Two's `ending`). The bad ones do not.
- Flags come over with `y2_` (and the ending, `y2_saved`). Trust for Draconia, Ron and Hermione comes over as it was; everyone else starts at 0.
- **Fresh** is the book's path: ending `rivals`, flags `flying_car`, `dobby_free`, none of the diary ones, all trust 0. `[ours?]` The book's Draconia
  also has no Chamber behind her, so fresh is simply a rival who has never needed Harry.
- Year Two flags that show up again (the `also` lines): `y2_draconia_took_diary` and `y2_saved` (she was inside the Chamber:
  she is quieter, jumpier near the dementors, and Lucius is not quite the same with her `[ours?]`), `y2_draconia_joined` /
  `y2_together` (they have been down the pipes together; she calls Ron by his name once), `y2_draconia_stabbed_diary` (she
  still has the fang's scar on her sleeve and will not say), `y2_dobby_free` (Dobby sends a note at Christmas), `y2_draconia_ally`.
- `recap` lines for the brain: one sentence per ending and per flag above.

## Beats

Trust is reachable from a fresh start (0) with most of the kind choices; a carried `truce`, `together` or `saved` starts higher.
Thresholds below are proposals.

| # | Beat | When / where | What happens | Choices (→ next) |
|---|---|---|---|---|
| 1 | `leaky` | Aug, Diagon Alley | Harry has run from the Dursleys, been put up at the Leaky Cauldron, and is told by Fudge to stay put (a murderer is loose: Black). Draconia is in the bookshop with her mother, buying the new creatures book, and sees him. `also` lines for the carried year. | **Speak to her** (ask after the summer, a carried line if there is one) → draconia +1 · **Stay out of sight** (book) → 2 · free reply |
| 2 | `express` | 1 Sep, the train | The train stops dead in the dark; a dementor boards; Harry faints. A new professor (Lupin) drives it off with a piece of chocolate. Draconia in the corridor with Crabbe and Goyle, white as paper: she saw her first dementor too. | **Say nothing** (she does not mock him) → 3 · **Ask if she is all right** (`also` if she was inside the Chamber: she is not) → draconia +1 · Jeer at her → draconia −1 |
| 3 | `creatures` | Sep, Hagrid's first lesson | **Thread: the hippogriff.** Hagrid brings out Buckbeak. The lesson is to bow and wait. Draconia sneers, comes too close, and does not bow. | **Warn her** (trust ≥ 2): "bow first, wait" → she does, nothing happens: `buckbeak_unhurt` · **Say nothing** → she is scratched on the arm (a shallow cut): `buckbeak_hurt` · **Mock her** → scratched, draconia −1: `buckbeak_hurt`. All → 4 |
| 4 | `sling` | The same week | If hurt: she shows up the next morning with a sling and Madam Pomfrey's cream and tells the hall she nearly died; her father writes a letter. If `buckbeak_unhurt`: she says nothing, and in Potions she is almost civil. | If hurt: **Tell her it is only a scratch** (trust ≥ 2) → draconia ±0, she goes quiet: `injury_admitted` · **Back her up in front of the class** → draconia +1, hermione −1, ron −1: `injury_played_up` · **Say nothing**: `injury_played_up`. → 5 |
| 5 | `schedule` | Oct, corridors and library | **Thread: the Time-Turner.** Hermione is taking every subject at once; Draconia, who shares two of them, sees her leave one door and come out of the next at the same minute, and sees the golden thing on her chain. She says nothing in the corridor; she finds Harry and Hermione together in the library. | **Admit it and ask her to keep it quiet** (trust ≥ 3) → draconia +1, she says Hermione is cleverer than she thought: `turner_covered`. · **Bluff** (low trust fails) → she is not fooled, says "I know what it is" and holds it: `turner_known` · **Threaten her** → draconia −2: `turner_told` · **Let Hermione answer** (book) → hermione +1: she can decide; Hermione makes the cover story herself: `turner_covered` if trust ≥ 2 else `turner_known`. → 6 |
| 6 | `boggart` | Oct, the Defence classroom | Lupin's boggart lesson. Each child's fear takes its own shape; Harry's is a dementor `[ours?]`. **Draconia's biggest fear is being alone** (the owner's, 2026-12-15): her boggart becomes a member of her family turning away and saying they want nothing to do with her. *Trust < 4:* her **father** (Lucius), or her **mother** `[ours?]` (Lucius first; Narcissa if `y2_saved`, because the Chamber is when her mother mattered most). *Trust ≥ 4:* it becomes **Harry**, turning away and telling her he wants nothing to do with her. She freezes; the class goes quiet; Lupin steps between and the shape collapses. She never says what she saw. | **Step in front of her (Harry)** → draconia +1, she is stiff and never thanks him · **Do the spell for her** (Riddikulus, Harry's own funny picture) → draconia +1 if trust ≥ 4, else she is angry (−1) · **Say nothing** → no change. If it was Harry: Harry himself is shaken (a line for the brain). Free reply → 7 |
| 7 | `hogsmeade` | 31 Oct, the school and the village | **Thread: Hogsmeade.** Harry has no signed slip; the twins give him a map of the school that shows everyone on it. Draconia (her father signed hers) is at the gate with the others. | **Ask her to look away at the gate** (trust ≥ 4) → she turns Filch the wrong way and says Harry was with her all afternoon if anyone asks: `hogsmeade_helped` · **Slip out through the witch's passage alone** → 8 · **Sneak past, then be civil in the village** (she sees a head in the snow) → draconia +1 (she keeps quiet): `hogsmeade_unseen` (trust ≥ 2) · **Fling mud at her in the village** (book) → draconia −1: `hogsmeade_seen`. All → 8 |
| 8 | `broomsticks` | The Three Broomsticks | Under the cloak Harry hears the teachers and Fudge: Black was his father's best friend, then his betrayer, and has come for Harry. Everyone in the village is wary. | Free reply → 9 |
| 9 | `caught` | Back at the school | **If `hogsmeade_seen`:** Draconia has already told Snape, who takes the map; Lupin steps in, tells Snape it is a joke-shop trick, and keeps the map `[ours?]` (the book's way). **If `hogsmeade_unseen` or `hogsmeade_helped`:** nobody catches him; the map stays Harry's `map_kept`, and Lupin finds the map only much later. | If caught: **Lie to Snape** → no change · **Tell the truth** → Lupin helps · Free reply. If not: a quiet scene with Ron and Hermione → 10 |
| 10 | `lady` | That night | Black is in the tower (the Fat Lady's portrait slashed). The castle on edge; Slytherins stay in; Draconia is afraid for her family's name, not for herself. | Free reply → 11 |
| 11 | `fall` | Nov, the pitch | The first match. Dementors drift onto the pitch; Harry falls; his broom is wrecked on the Willow. `also` if Draconia has a place in the stand: she does not cheer. | **Thank the people who caught him** → ron +1, hermione +1 · Free reply → 12 |
| 12 | `firebolt` | Christmas | A broom with no card arrives; Hermione reports it; McGonagall takes it to be checked. Draconia's owl (trust ≥ 3), Dobby's note (`y2_dobby_free`). | **Trust Hermione's report** → hermione +1, ron −1 · **Side with Ron** → ron +1, hermione −1 → 13 |
| 13 | `hearing` | Spring, the Committee | **Thread: the hippogriff, payoff.** Lucius sits on the Committee and wants Buckbeak executed. With `buckbeak_hurt` + `injury_played_up`: the Committee sentences it (the book). With `injury_admitted`: Draconia's own written statement says it was nothing, the sentence is delayed, and Hagrid keeps him in the pumpkin patch. With `buckbeak_unhurt`: no complaint; **Lucius invents one anyway** `[ours?]`: a Malfoy does not forget an insult, but the Committee has nothing to hold. With `y2_saved` he is quieter than the book's Lucius `[ours?]`. | **Go to Hagrid** (book) → ron +1 · **Ask Draconia to help Hagrid** (trust ≥ 4, with `injury_admitted`) → hagrid +1, draconia +1. → 14 |
| 14 | `patronus` | Winter–spring | Lupin teaches Harry the shield against dementors. Draconia does not appear. The Slytherin match: **her team come dressed as dementors, Crabbe and Goyle under one robe** (book) unless trust ≥ 3 (she stops them: `draconia_stopped_prank`). Harry's Patronus is the first one he has made. | **Cast it at the real thing** (book) → 15 · **Cast it at the costumed ones** → draconia −1, her team is shamed |
| 15 | `exams` | June | Hermione falls apart under the schedule; Snape marks Harry down; Black is seen near the castle again. If `turner_known`: **Draconia has had a month to decide**. | If `turner_known`: **Go to her first** (trust ≥ 3) → she is silent: `turner_covered`; **Say nothing** → she tells McGonagall and the Turner is taken: `turner_told`. |
| 16 | `willow` | The evening Buckbeak's sentence is due | Harry, Ron, Hermione and Hagrid; the execution is coming; a big black dog drags Ron under the Whomping Willow. **Draconia's thread, Sirius:** Snape, who is watching them, asks her whether she has seen Harry (`[ours?]`: she is his favourite). | **Lie to Snape** (trust ≥ 3, or `draconia_ally`) → she says she saw them in the hospital wing: `draconia_covered` · **Tell Snape the truth** → she is brought along: `draconia_informed` (`bad_snape` route) · **Say nothing** → 17 |
| 17 | `shack` | The Shrieking Shack | The truth: Sirius was set up; Pettigrew is Scabbers; Lupin, then the moon, then the fight. Snape is thrown aside by Harry. Pettigrew escapes. | **Let the men talk** (book) · **Stand between Snape and Sirius** → ron +1. → 18 |
| 18 | `lake` | The lake, near midnight | **If `draconia_informed`**: Fudge, the Ministry man and the dementors arrive sooner (a shorter window: `time_short`). The dementors close in; Harry is saved by a Patronus from across the lake. Sirius is taken into the castle. | Free reply → 19 |
| 19 | `hospital` | The hospital wing | Dumbledore tells Hermione and Harry what the hourglass is for: save more than one life, three turns back. **If `turner_told`: the Turner is gone and there is nothing to turn** → **`bad_turner`**. | **Ask Hermione to try** → 20 · If gone: the story ends at `bad_turner`. |
| 20 | `rescue` | The same evening, two hours back | Harry and Hermione, twice in one night, free the hippogriff and wait in the trees. On the second pass Harry knows who the Patronus was. If Draconia `draconia_covered`, she is in the doorway of the corridor and sees the two of them where there should be one, and says nothing (`[ours?]`). | **Free Buckbeak** (book) → 21 · **Wait for Hagrid** → Buckbeak is lost: `bad_buckbeak` (a soft ending: he is saved a different way `[ours?]`) |
| 21 | `tower` | The Astronomy tower window | Fly up on the hippogriff; Sirius at the window; the clock. With `time_short` (Draconia told Snape) a second Ministry group is already in the corridor and **Harry must be quicker**: slow choices = **`bad_kiss`**. With `draconia_covered` or `draconia_stopped_prank` there is a minute more. | **Fly straight to the window** → 22 · **Stop to look for Pettigrew** → `bad_kiss` if `time_short`, else a lost minute |
| 22 | `feast` | The end-of-year feast, then the train | Lupin leaves; Sirius is far away, a fugitive still; Harry holds a note that Sirius would be his guardian one day; the Firebolt comes back. The ending is picked by condition, as in the earlier years. | `end_rivals` / `end_truce` / `end_together` as below |

## Endings

| Ending | Title proposal | Picture |
|---|---|---|
| `end_rivals` | "The Same Platform" (the book's ending) | King's Cross, Draconia beside her father, not looking |
| `end_truce` | "Not Quite Friends" | The train corridor; she stops at their compartment and says something stiff but kind |
| `end_together` | "Four on the Train" | The four of them in one compartment (requires `draconia_covered` or `hogsmeade_helped` AND `turner_covered`) |
| `bad_turner` | "The Hourglass" | The hospital wing at night; the empty chain; no one shown |
| `bad_kiss` | "Too Late by a Minute" | The tower window, dark; the dementors a long way off (nothing shown that harms anyone) |
| `bad_expelled` | "Back to Privet Drive" | A snapped wand, as in the earlier years (anytime) |
| `bad_buckbeak` `[ours?]` | "The Pumpkin Patch" | An empty field (a soft ending: the execution goes ahead; the story ends there) |

The bad endings stay as gentle as Years One and Two: nothing shows a hurt child, and Sirius is never shown being hurt.

## Flags for Year Four

`buckbeak_unhurt`, `injury_admitted`, `injury_played_up`, `turner_covered`, `turner_told`, `hogsmeade_helped`, `hogsmeade_seen`,
`draconia_covered`, `draconia_informed`, `draconia_stopped_prank`, `map_kept`, `time_short`. Year Four's carry-over takes them with `y3_`.

## Pictures needed (nothing drawn yet)

**Sprites (children, story-only):** Year Two's Draconia, Ron, Hermione, Hagrid, McGonagall, Snape, Dumbledore and Lucius reuse. New: **Lupin**
(no sheet), **Buckbeak** (an animal, maybe a scene picture only), **Sirius** (as a dog and as himself), **Pettigrew** (as Scabbers), the **dementors**
(shapes only). **Backgrounds:** the village, the Three Broomsticks, the hippogriff paddock, the Shrieking Shack, the lake, the hospital wing, the
tower. **Ending pictures:** seven.

## Engine

Nothing new is needed. The threads are `requires` on choices and `variants` / `also` on scripts, as in Years One and Two. The one
new idea is `time_short`, a plain flag the last two beats test.

## Still the same as Years One and Two

Romance only very slowly (they are thirteen: shyness and noticing, at most holding hands), nothing quoted from the books, Trust as the value, no Work-mode hand-off.

## Decided (2026-12-15)

1. **Time-Turner:** she tells by trust (at once if trust is low, or after a threat, or after a month of being ignored). The story goes on with Hermione's schedule cut and ends in the hospital wing, `bad_turner`.
2. **`buckbeak_unhurt`:** Lucius invents a complaint anyway; the Committee has nothing to hold and Buckbeak stays safe.
3. **`bad_buckbeak`:** kept, soft (the execution goes ahead off-screen; an empty pumpkin patch).
4. **`y2_saved`:** Lucius is quieter with her and less pushy about Buckbeak; still himself to everyone else.
5. **Dementor-costume prank:** she stops it at trust 3 or higher (`draconia_stopped_prank`); below that it happens as in the book.
6. **Boggart:** loneliness; family (father, or mother with `y2_saved`) turning away; **Harry at trust 4 or higher**; flag `boggart_harry` colours her ending depending on how Harry reacted.
7. **The `[ours?]` ideas all stay:** Lupin keeps the map, Snape asks her to watch Harry, she sees the loop on the second pass, Harry's own boggart is a dementor.

Written (2026-12-15): `stories-src/malfoid-year3/story.json`, 22 beats and 7 endings, no pictures. The story file wins where it differs.

## Changes while writing

- **A fifth Time-Turner outcome, `turner_hidden`:** with low trust the player can tell Hermione to stop using it for a while (she drops three subjects, hermione −1). Draconia sees nothing more and the hourglass is still there for the rescue. Without it a low-trust game could never reach `end_rivals`, because every other low-trust Turner route ends in `bad_turner`.
- **Ending ids:** `rivals`, `truce`, `together`, `turner`, `kiss`, `buckbeak`, `expelled` (Year Four's carry-over would test `y3_rivals` and so on).
- **`end_together`** needs `turner_covered`, trust 4 or more, and `draconia_covered` or `hogsmeade_helped`; `end_truce` is trust 3 or more otherwise; `end_rivals` is trust 2 or less.
- **Boggart:** six choices, three for trust 4 or more (sets `boggart_harry` plus `boggart_stood` or `boggart_silent`) and three below.
- The `[ours?]` ideas are all in: Lupin keeps the map (`map_lost`), Snape asks her to watch Harry, she sees the loop, Harry's own boggart is a dementor.
- Walkers: both end with no problems; every ending is reached except the anytime `bad_expelled`.

## After the play-throughs (16 December 2026)

- The owner's rule: no romance is for Year One only. From Year Two it may grow slowly, as in the books.
- `caught` is now two beats: `caught` (Snape, only if Harry was seen) and `caught_clear`, so no sprite stands where nobody is.
- `patronus`, `fall` and `lake` have no `art`: the app shows a picture on a scene's last paragraph, and these show an earlier moment.
  The demo still shows them (the `[picture ...]` marks).
- Carried numbers are capped at 2 (`carryOver.cap`), so a good Year Two does not open every trust choice at once. The cap needs an
  app release with that setting; older versions ignore it and carry the full numbers.

## Revision, 22 December 2026 (after a review of all three years)
- The Shrieking Shack now tells the whole story on the page (the four friends, the Secret-Keeper, the rat with a toe missing), set up by the pub and by Scabbers in December and February.
- New beat `stag` between `rescue` and `tower`: Harry goes to see who cast the Patronus and finds it was him. The lessons only give silver mist, so the stag appears for the first time at the lake.
- Time-Turner: with trust 2 asking her works; with trust 3 leaving it works too; `turner_hidden` Hermione takes it out again for exam week.
- Black breaks into the tower in February, not at Halloween.
- The boggart has a picture for each shape (father, mother, Harry); ten more scenes have pictures.
- With `turner_told` nobody goes back in time, so the lake has no silver stag: Dumbledore drives the dementors off, the choice asks what happens to Sirius, and `hospital` stops before midnight so the ending is told only in `bad_turner`.
