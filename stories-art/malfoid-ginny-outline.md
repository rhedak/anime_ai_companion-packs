# Ginny in Years Three to Five: outline (30 December 2026)

Status (30 December 2026): **story written** for Years Three to Six, not published. **Pictures:** all drawn but the gown (sheet waiting for the owner), `ball-with-ginny` and the two gown faces (30 December 2026).
Year Six is published after this work.

## The problem

| Year | Ginny now |
|---|---|
| 2 | In 7 scenes. No affection points. |
| 3 | Not in the script or cast. |
| 4 | Not in the script or cast. Cannot be asked to the Yule Ball. |
| 5 | Named in 2 scenes (`office`, `ride`), never on screen. |
| 6 | 6 scenes, 5 affection choices, a romance from nowhere. Kissing her has no condition. |

## Rules for the new material

- Events follow the book; all words are our own.
- Ginny is 12, 13 and 14 in Years Three to Five. Years Three and Five are friendship (a crush she is growing out of,
  then one that returns quietly). The Yule Ball is shy: dancing at arm's length, no kiss. Romance starts in Year Six.
- Draconia stays the centre. No new scene is longer than it needs; each year gets at most two new scenes.
- Nothing already in a published story is removed. Beat ids stay, so games in progress carry on.

## Affection

| Year | Carried in | Fresh start | Can earn | Gate |
|---|---|---|---|---|
| 3 | none (Year Two gives no points) | 0 | 2 (`compartment`, `get_well`) | none |
| 4 | add `ginny` to `carryOver.affection` | 1 | 1 (`only_weasley`) before the ball | Yule Ball: `ginny` 2 or more |
| 5 | add `ginny` to `carryOver.affection` | 0 | 2 (`possessed`, `office`) | warmer lines at 3 or more |
| 6 | already carried (cap 4) | 0 | 5, as now | Kiss Ginny: `ginny` 2 or more |

So a Year Four player takes Ginny to the ball after one kind choice in each year, or two in Year Three.
A fresh Year Four start reaches it with the one choice in `only_weasley`.

Flags to carry: `ball_ginny` from Year Four into Year Five (`y4_ball_ginny`), and on into Year Six
(`y5_y4_ball_ginny`, the same way `cedric_lived` travels).

## Year Three

| Beat | When | What happens | Choices |
|---|---|---|---|
| `express` (change) | 1 Sep | After the chocolate, Ginny is at the compartment door, looking for a seat, grey-faced. Added after the existing picture, which shows four people and no Ginny. | unchanged |
| **`compartment`** (new, after `express`) | 1 Sep | She knows what it is to hear a voice nobody else hears. She does not say "diary". | Share your chocolate with her (+1) · Ask whether she is sleeping (+1) · Say you would rather not talk about it |
| **`get_well`** (new, after `fall`) | Nov | In the hospital wing she brings a card she made herself. It sings, shrilly, unless it is shut under a fruit bowl. | Thank her and let it sing (+1) · Shut it in a drawer before Ron hears (none) · Pretend to be asleep (none) |
| `lady` (line) | 31 Oct | Her sleeping bag is between Percy and the Gryffindor girls; she is still awake. | |
| `end_together` / `end_truce` (lines) | June | At `ginny` 1 or more she looks in, sees who else is there, and raises her eyebrows. | |

## Year Four

| Beat | When | What happens | Choices |
|---|---|---|---|
| `cup`, `dark_mark` (lines, cast) | Aug | She is in the top box; in the riot Mr Weasley sends her off with the twins. | unchanged |
| **`only_weasley`** (new, between `goblet` and `badges`) | Nov | Ron is not speaking to you. Ginny sits down anyway, with her homework, and says nothing about the Goblet for a whole quarter of an hour. | Talk about anything else with her (`ginny` +1) · Ask her what Ron is saying (`ron` +1) · Say you would rather be alone |
| `ball_ask` (change) | Dec | Ginny is a fourth possible partner. A third-year can go only if an older student asks. | Ask Ginny: at 2 or more she says yes (`ball_ginny`, +1). Below that, she has just said yes to Neville, so you end with Parvati (`she_said_neville`) |
| **`ball_ginny`** (new) | 25 Dec | She counts the steps under her breath and is furious when you notice. Ron does not know where to look. Draconia does, and then makes a point of not looking. | Dance until the music stops (+1) · Get her a drink and sit out (+1) · Look for Draconia across the hall (`draconia` +1) |
| `skeeter` (line, choice) | Jan | The paper has something about "a little girl of thirteen". | Sit with Ginny while they stare (`ginny` +1) |
| `egg`, `hostage_*` | Feb | No new hostage: with `ball_ginny` it is Draconia or Ron by the existing rules. The `under-the-lake-guest` picture must also apply to `ball_ginny`. | |
| `ball_parvati` (line) | Dec | On `she_said_neville`: she goes by with Neville, who is treading on her feet. | |
| `end_truce` / `end_together` (lines) | June | A short line, different with `ball_ginny`. | |

## Year Five

| Beat | When | What happens | Choices |
|---|---|---|---|
| `tapestry` (line) | Aug | Ginny is de-doxying the curtains and hears more than she lets on. | unchanged |
| `prefect` (line) | 1 Sep | With both friends off to the prefects' carriage, she finds you a compartment. | unchanged |
| `the_idea`, `hogs_head` (lines) | Oct | She is the one who names the Army. | unchanged |
| `lessons` (line) | Nov | Her Reductor curse leaves a training dummy in pieces. | unchanged |
| `quidditch` (line) | Nov | With `banned`: she takes your place as Seeker, and is good. | unchanged |
| **`possessed`** (new, after `snake`, both choices lead here) | Dec | You have decided you are the weapon. She reminds you, sharply, that there is one person in the house who has really been possessed, and you never asked her. | Say you are sorry, and ask what it was like (+1) · Tell her she is right (none) · Say it is not the same (−1) |
| `valentine` / `the_sneak` (lines) | Feb–Apr | She is going out with someone from another house and says so, watching your face, only at `ginny` 3 or more. | |
| `office` (change) | Jun | "Wait for Ginny to make her move" gives +1. | |
| `ride`, `prophecy_without`, `veil_without` (cast, lines) | Jun | She is on screen in the fight, and hurts her ankle. | unchanged |
| `train` (line) | Jun | She teases you gently across the compartment. | unchanged: its choices lead to the endings |

## Year Six (before it is published)

- `spring_moment`: "Kiss Ginny" needs `ginny` 2 or more. The text on a lower value: she runs past you to Dean.
- `invitation`: a different reply with `y5_y4_ball_ginny` ("Not so much counting this time?").
- `burrow`: one line that remembers the ball.
- `carryOver.flags`: add `y4_ball_ginny`, and a recap line for it.

## Story to-do

1. [x] **Walker first** (app repository): `walk-story.ts` and `walk-demo.mjs` should remember a state only by the flags
   that a later condition reads. Without this the new affection value multiplies the states, and Year Six is already
   close to the limit of a JavaScript set (16.7 million).
2. [x] Year Three: cast entry, two new beats, lines; `script`, `label`, `reply`, `direction` for each.
3. [x] Year Four: carry-over, fresh value, `only_weasley`, ball choice, `ball_ginny`, lines, picture variants.
4. [x] Year Five: carry-over and flag, `possessed`, lines, casts.
5. [x] Year Six: the four changes above.
6. [x] NOTICE and blurbs: nothing to change, check anyway.
7. [x] Both walkers on Years Three to Six, each from the year before.
8. [ ] Demo: one route per year that takes every new scene, at phone and desktop size.
9. [ ] A blind read of Years Three to Six for contradictions about Ginny, if the owner wants one.
10. [ ] Publish, each with the owner's yes: Year Three version 7, Four 5, Five 3, then Six 1. Update the story pages.

## As written (where it differs from the tables above)

- The Year Four hostage follows the existing rules, so a Ginny partner can also get Hermione.
- Year Five already carries every Year Four flag, so `ball_ginny` needed no list entry.
- `the_sneak` got no line; the Michael Corner and Dean tease is on the `train`.
- The ball has no picture variant yet: add `art` and `[picture …]` marks to `ball_ginny` when `ball-with-ginny` exists.
- Year Four happy came with her Year Five face edits; `surprised` and `shy` are still to do.
- **Do not publish Year Four before the gown sheet:** at the ball she is in school uniform.

## Drawing to-do

No names from the books in any prompt. One draw at a time, 30 s apart. Look at every picture at full size.

### No new drawing needed

- [x] Year Three sprite: copy Year Two's `sprites/ginny/` (12 is close to 11, and she is small beside the
  thirteen-year-olds).
- [x] Year Four school sprite: build from Year Five's `ginny-14` sheet at height 750 (14 is 775).
- [x] Year Five `happy`, `sad`: copy Year Six's (same sheet).

### Character sheet (gflow, owner approves before anything uses it)

- [ ] `sheet-ginny-gown`, 9:16, Year Four. Ref: `malfoid-year5/sheets/ginny-14-front.png`.
  > Reference 1 is a character sheet of a red-haired schoolgirl. Draw the same girl, with the same face, freckles, eyes
  > and hair, a year younger: thirteen, small and slight. She is no longer in school uniform but dressed for a winter
  > ball: a modest warm cream-and-gold gown with elbow-length sleeves, a high neckline and a full floor-length skirt,
  > simple low shoes, her long hair partly pinned back. Same art style as reference 1. Plain pure white background, one
  > full-body figure, standing facing the viewer, arms relaxed, both hands visible, no text, no other people.

### Faces (local FLUX.2 klein, free)

- [x] Year Four school: `happy`, `surprised`, `shy`.
- [ ] Year Four gown (look `ginny-gown`): `happy`, `shy`.
- [x] Year Five: `angry` (for `possessed`).

### Scene pictures (gflow, 4:3)

Each prompt ends: "Anime style with bold clean ink and cel shading, no panel borders, no text, no lettering."

- [x] `singing-card` (Year Three, `get_well`). Refs: `ginny-eleven` sheet, Year Three Harry sheet, hospital wing.
  > A school hospital wing in grey November light. A small red-haired girl of twelve, blushing, holds out a home-made
  > card from which little musical notes rise; the boy with round glasses sits up in bed wincing and smiling.
- [x] `by-the-fire` (Year Four, `only_weasley`). Refs: `ginny-14`, `harry-14`, common room.
  > A red-and-gold common room late in the evening. A boy with round glasses sits alone in an armchair; a small
  > red-haired girl of thirteen sits on the rug beside it doing homework, not looking up, keeping him company.
- [ ] `ball-with-ginny` (Year Four, `ball_ginny`). Refs: `sheet-ginny-gown`, `harry-14`, the Christmas hall.
  > A winter ball in a great hall hung with silver frost. The red-haired girl of thirteen in her cream-and-gold gown
  > and the boy of fourteen in black dress robes dance at arm's length; she is frowning with concentration, he is trying
  > not to tread on her feet. Other dancers around them.
- [x] `did-you-forget` (Year Five, `possessed`). Refs: `ginny-14`, Year Five Harry sheet, a dim upstairs room.
  > A dim, dusty bedroom in an old town house at Christmas. A boy of fifteen with round glasses sits hunched on the
  > edge of the bed; a red-haired girl of fourteen stands in the doorway with her arms folded, angry and hurt.
- [x] `at-the-forest-edge`, **drawn again** (Year Five, `ride`): it shows four people, the text says six. Refs: the
  existing five plus `ginny-14` and `neville-15`.
  > The earlier prompt, with: six teenagers in all; reference 6 is the red-haired girl, reference 7 the round-faced boy.
  > Keep the old picture in `originals/` until the new one is accepted (six figures may take more than one draw).
- [ ] Optional: `chocolate-on-the-train` (Year Three, `compartment`). The scene reads well with sprites alone.

Total: 1 sheet, 5 scene pictures (6 with the optional one), about 6 local face edits.
