# Malfoid: Year Six — outline (2026-12-29)

Story id `malfoid-year6`. Ships from the packs repo, never bundled. Unofficial, non-commercial fan work; summaries and scripts in our own
words, nothing quoted from the books or films. Player: Harry, sixteen. Counted Trust: `draconia`, `ron`, `hermione`, `ginny`, `cho`.

## Decided by the owner (29 December 2026)

- **Forced Dark Mark & estrangement either way:** After Lucius's arrest at the end of Year Five, Voldemort moves into Malfoy Manor, holds
  Narcissa (and Lucius in Azkaban) as leverage, and forces Draconia to take the Dark Mark and the task of killing Dumbledore. She pulls away
  from Harry on every path—bitterly on low trust, desperately to protect him on high trust.
- **The Half-Blood Prince's book:** With high enough trust Harry can share his annotated Potions book with Draconia (`shared_book`). If he
  does not share it, she tries to steal it; if she succeeds → **`bad_stolen_book`** (without the book Harry loses the bezoar note and Liquid
  Luck edge, Ron is not saved in time, Slughorn's Horcrux memory stays locked, and dark curses in Snape's hand blow the year apart).
- **Tracking obsession:** Harry gets obsessed with tracking Draconia on the Marauder's Map and uncovering the Room of Requirement on every
  path (out of suspicion on low trust, or terrified concern on high trust).
- **D.A. leadership & Exhaustion:** Harry can lead Dumbledore's Army himself (`lead_da`, unlocking extra scenes with Ginny, Cho, Hermione,
  Neville, Luna) or hand it over to Neville (`neville_da`). Stacking D.A. leadership + Snape's Occlumency + sleepless Map/Quidditch vigils
  triggers a winter warning from Hermione; refusing to cut back causes Harry to collapse from exhaustion → **`bad_collapse`**.
- **Occlumency with Snape:** Keeping up Occlumency lessons steadies Harry's mind and raises affection with Hermione, Cho, or Ginny (and
  helps Harry keep his composure later).
- **Two-step Dumbledore arc & Three-way Bathroom pivot:**
  1. Telling Dumbledore about Draconia's plot early earns a hard truth: let her proceed, or Voldemort kills her parents as hostages.
  2. In Moaning Myrtle's bathroom, Harry can cast *Sectumsempra* (`cut_her`, permanently closing the Horcrux Hunt path), disarm her without
     getting her secret, or—with high trust and `shared_book` or `occlumency`—pocket his wand so she breaks down and confesses the Vanishing
     Cabinet and her parents' danger (`shared_secret`).
  3. Taking her confession back to Dumbledore opens a secret Order extraction: **Narcissa** is pulled from Malfoy Manor under Fidelius and
     Order/Ministry allies (Kingsley, and **Cedric** if `y5_y4_cedric_lived`) quietly move **Lucius** out of Azkaban into the same safehouse
     before the night of the attack (`parents_safe`).
- **Snape kills Dumbledore on every path.**
- **Astronomy Tower divergence:** Only with a carried Year Five bond, `shared_secret`, `parents_safe`, and high trust can Draconia stay
  after the attack and join Harry, Ron, and Hermione on the Year Seven Horcrux Hunt (`end_hunt`). Otherwise she stays hidden with her
  parents (`end_hidden`) or flees with Snape (`end_fled` / `end_rivals`).
- **Romance & Trust:** Tracked for `draconia`, `ron`, `hermione`, `ginny`, `cho`. Harry can stay loyal waiting for Draconia (remembering
  `y5_first_kiss`), or grow close to Ginny, Cho, or Hermione—with sharp emotional reactions from Draconia watching under the Mark.

## Carry-over from Year Five

`carryOver.from: malfoid-year5`, prefix `y5_`, endings `rivals`, `truce`, `army`, `mask`, `forgiven`, `blame`, cap `4`,
affection `["draconia", "ron", "hermione", "ginny", "cho"]`.
Flags carried: `da`, `spy`, `squad`, `at_ministry`, `forgiven`, `blamed`, `first_kiss`, `cover_intact`, `hurt_her`, `kissed_cho`,
`sided_hermione`, `sided_cho`, `y4_cedric_lived`.
Fresh start: ending `rivals` (*"Her Father's Daughter"*), flags `["squad"]`, Trust `0`.
**Year Five bond** (required for `end_hunt`): any of `y5_forgiven`, `y5_army`, `y5_mask`, `y5_first_kiss`, `y5_da`, `y5_spy`.

## Beats (37 beats: 29 playable + 4 main endings + 4 bad endings)

| # | Beat | When | Location | What happens | Key branches / flags |
|---|---|---|---|---|---|
| 1 | `pickup` | July 1996 | `privet-drive` | Dumbledore collects Harry (blackened hand) and recruits Slughorn. | Ask about his hand · Ask about Draconia (+1 draconia if warm) · Just go |
| 2 | `burrow` | August 1996 | `burrow` | The Burrow with Ron, Hermione, Ginny (and Cedric Order cameo if `y5_y4_cedric_lived`). News of visitors at Malfoy Manor. | Talk with Ginny (+1 ginny) · Plan with Hermione (+1 hermione) · Ask what they know about Malfoy Manor (+1 draconia) |
| 3 | `malkins` | August 1996 | `malkins` | Callback to Year 1 Beat 1. Draconia and Narcissa at Madam Malkin's; Draconia flinches when her left sleeve is touched, and pushes Harry away (silently mouthing *"Go"* on high trust). | Meet her eye in the mirror (+1 draconia) · Challenge her about her arm (-1 draconia) · Step back and watch |
| 4 | `borgin` | August 1996 | `knockturn` | Under the Cloak in Knockturn Alley: Draconia threatens Borgin about mending "the other one" and warns him off her left arm. | Tell Ron and Hermione she's marked · Keep quiet until you have proof (+1 hermione) |
| 5 | `train` | 1 September 1996 | `train` | Slughorn's Slug Club, then Harry slips into the Slytherin compartment under the Cloak. Draconia catches him: coldly Petrifies/warns him (high trust) or breaks his nose (low trust). Luna finds him. | Tell Luna nothing happened (+1 draconia) · Swear you'll expose her (-1 draconia) |
| 6 | `potions` | September 1996 | `potions-dungeon` | Snape takes DADA. In Slughorn's Potions, Harry inherits the **Half-Blood Prince's** annotated book and wins **Felix Felicis**. Hermione distrusts the book. | Keep the book close · Let Hermione inspect it (+1 hermione) |
| 7 | `da_choice` | October 1996 | `requirement` | The old D.A. gathers: war is real and Snape teaches Defence. Who leads the Army? | **Lead the D.A. yourself** (`lead_da`, +1 ginny, +1 cho) · **Hand it over to Neville** (`neville_da`, +1 hermione) |
| 8 | `occlumency` | October 1996 | `defence-classroom` | Dumbledore asks Harry to resume Occlumency with Snape. Brutal lessons, but a quieter mind. | Keep up Occlumency & study with Hermione (`occlumency`, +1 hermione) · Keep up & unwind with Ginny (`occlumency`, +1 ginny) · Keep up & walk back with Cho (`occlumency`, +1 cho) · Quit Snape's office (`quit_occlumency`) |
| 9 | `prince_book` | October 1996 | `library` | Draconia notices Harry's sudden mastery in Potions and corners him over the battered textbook. | **Share the book with her** (req `draconia >= 3` → `shared_book`, +1 draconia) · Refuse and snap it shut (`kept_book`, -1 draconia) · Tell Hermione she's watching you (`kept_book`, +1 hermione) |
| 10 | `necklace` | October 1996 | `hogsmeade` | Hogsmeade: Katie Bell touches a cursed opal necklace meant for Dumbledore. Harry suspects Draconia immediately; routes to `shared_margin` (`shared_book`) or `theft` (`kept_book`). | Confront Snape/McGonagall · Check the castle quietly (+1 hermione) |
| 11a | `shared_margin` | November 1996 | `library` | (`shared_book`) Late evening in the library: Draconia hands the Prince's book back, points to *Sectumsempra* ("For enemies") and warns Harry not to cast spells whose maker he doesn't know—then pulls back sharply when footsteps pass. | Ask what she is hiding (+1 draconia) · Thank her and let her go (+1 draconia) |
| 11b | `theft` | November 1996 | `corridor` | (`kept_book`) Draconia stages a commotion in the dungeon corridor to steal the Prince's book from Harry's bag. | Grab her wrist and wrench the bag back (`stopped_theft`, -1 draconia) · Let her run and try to follow her to the seventh floor → **`bad_stolen_book`** |
| 12 | `da_session` | November 1996 | `requirement` | (`lead_da` only; `neville_da` skips to `map_watch`) Leading a late D.A. session: extra bonding with Ginny, Cho, or Hermione. | Spar with Ginny (`close_ginny`, +1 ginny) · Walk Cho back (`close_cho`, +1 cho) · Plan defences with Hermione (`close_hermione`, +1 hermione) · Keep it strictly drills |
| 13 | `map_watch` | December 1996 | `common-room` | Harry is obsessed with the Marauder's Map on every path: Draconia keeps vanishing into the seventh-floor wall (Room of Requirement). | Keep vigil every night (`night_vigil`, +1 draconia if warm) · Share the watch with Ron and Hermione (+1 ron, +1 hermione) |
| 13b | `invitation` | December 1996 | `corridor` | Who Harry asks to Slughorn's party. | Ginny · Hermione · Luna · Cho (not when Cedric lived) → `party_*` |
| 14 | `party` | December 1996 | `corridor` | Slughorn's Christmas party. Harry brings Ginny, Cho, Hermione, or Luna, then overhears Snape catch Draconia outside and mention the **Unbreakable Vow**. | Listen to every word · Step out and show yourself (-1 draconia) |
| 15 | `burnout` | January 1997 | `library` | Winter exhaustion check. If `lead_da` + `occlumency` (or `lead_da` + `night_vigil`), Hermione warns Harry he's about to drop. | Drop one load / hand DA to Neville / cut Map vigils (safe) · **Refuse to drop anything and push through** → **`bad_collapse`** |
| 16 | `tell_dumbledore` | January 1997 | `office` | Harry tells Dumbledore about Borgin and Burkes, the Room of Requirement, and Snape's Vow. Dumbledore shows Slughorn's tampered Horcrux memory and tells Harry the terrible truth: **let Draconia proceed, or Voldemort kills her parents as hostages.** | Promise to let her proceed and get Slughorn's memory (`heard_hostages`, +1 draconia) · Argue that someone will get killed (`argued_dumbledore`) |
| 17 | `mead` | March 1997 | `hospital-wing` | Ron drinks poisoned oak-matured mead in Slughorn's office; Harry saves him with a **bezoar** from the Prince's book. On `shared_book`, a quiet hint from Draconia shows her attempts are deliberately sloppy. | Stay by Ron's bed (+1 ron, +1 hermione) · Go straight to the seventh floor to look for Draconia |
| 18 | `felix` | March 1997 | `woods` | Harry takes **Felix Felicis** to Aragog's funeral with Hagrid and Slughorn and wins the true memory: Voldemort made **seven Horcruxes**. | Plan to leave the remaining drops with Ron, Hermione & Ginny (`felix_trio`, +1 ron, +1 ginny) · Plan to leave them with Neville's D.A. (`felix_da`, +1 hermione) · Save a drop for the night Draconia needs out (`felix_draconia`, +1 draconia) |
| 19 | `bathroom` | April 1997 | `girls-bathroom` | Moaning Myrtle's bathroom: Draconia weeping alone at the sinks. **Three-way pivot.** | **Pocket your wand and step in unarmed** (req `draconia >= 5` + `anyFlags: ["shared_book", "occlumency"]` → `shared_secret`, +2 draconia → `conspire`) · **Disarm her cleanly** (`disarmed_her` → `spring_moment`) · **Cast *Sectumsempra*** (`cut_her`, -3 draconia → `spring_moment`) |
| 20 | `conspire` | May 1997 | `office` | (`shared_secret` only) Harry and Draconia meet Dumbledore at night. Dumbledore activates the secret Order extraction: **Narcissa** pulled from Malfoy Manor under Fidelius, and **Lucius** quietly relocated out of Azkaban by Kingsley & Order allies (plus **Cedric** if `y5_y4_cedric_lived`) before the Cabinet opens. | Agree to the extraction plan (`parents_safe`, +1 draconia) · Insist on seeing the extraction signal before you leave with Dumbledore (`parents_safe`, +1 draconia, +1 hermione) |
| 21 | `spring_moment` | May 1997 | `common-room` | A last quiet evening after the Quidditch Cup (or detention if `cut_her`): romance / loyalty choice. | Kiss Ginny (`dating_ginny`, +1 ginny) · Hold Cho's hand (`dating_cho`, +1 cho) · Stay late with Hermione (`close_to_hermione`, +1 hermione) · Wait for Draconia (`waited_draconia`, +1 draconia) |
| 22 | `cave` | June 1997 | `cave` | Dumbledore finds the sea cave Horcrux. The emerald potion of despair and the Inferi rising from the black lake. | Force Dumbledore to drink and raise a ring of fire (survive → `tower`) · Stop and try to carry him out without emptying the basin → **`bad_cave`** |
| 23 | `tower` | June 1997 | `astronomy-tower` | The Dark Mark over the Astronomy Tower. Draconia disarms Dumbledore and cannot kill him (`parents_safe` confirms both parents are safe). Death Eaters burst in; **Snape kills Dumbledore** on every path. | Break free and chase Snape (`chase`) |
| 24 | `chase` | June 1997 | `woods` | Across the burning lawn: **Snape reveals he is the Half-Blood Prince**. If `parents_safe`, Draconia breaks away from the Death Eaters and stays inside the castle; otherwise she flees with Snape. | Watch the gates close → `funeral` |
| 25 | `funeral` | June 1997 | `lake` | Dumbledore's white tomb by the lake. The fake locket signed **R.A.B.** Harry commits to the Year Seven Horcrux Hunt. | Branches to `end_hunt`, `end_hidden`, `end_fled`, or `end_rivals` |

## Endings

| Beat | Id | Title | Gate |
|---|---|---|---|
| `end_hunt` | `hunt` | "Four for the Road" | `parents_safe`, carried Y5 bond, `draconia >= 7`, Harry asks her to come |
| `end_hidden` | `hidden` | "Under Fidelius" | `parents_safe` (fresh start, lower trust, or Harry asks her to stay safe with her parents) |
| `end_fled` | `fled` | "Down the Stairs with Snape" | `!parents_safe`, `!cut_her`, `draconia >= 3` |
| `end_rivals` | `rivals` | "The Mark on Her Arm" | `!parents_safe` and (`cut_her` or `draconia <= 2`) |
| `bad_stolen_book` | `stolen-book` | "The Missing Margin" | Draconia steals the Half-Blood Prince's book |
| `bad_collapse` | `collapse` | "Too Many Nights" | Harry overdoes D.A. + Occlumency/Map vigils and ignores Hermione's warning |
| `bad_cave` | `cave` | "The Emerald Basin" | Harry loses his nerve in the sea cave |
| `bad_expelled` | `expelled` | "Back to Privet Drive" | Anytime ending |

## Art Plan (Draft #1 vs To Draw)

- **Reused for Draft #1 (so every scene plays cleanly now):**
  - Sprites from Year Five (`draconia`, `ron`, `hermione`, `ginny`, `neville`, `cho`, `luna`, `dumbledore`, `snape`, `mcgonagall`, `hagrid`, `lucius`, `bellatrix`, `cedric`, `kreacher`) + `protagonist.webp`.
  - Backgrounds from Years 1–5 (`privet-drive`, `malkins`, `knockturn`, `train`, `great-hall`, `defence-classroom`, `office`, `corridor`, `common-room`, `requirement`, `hogsmeade`, `pitch`, `library`, `girls-bathroom`, `hospital-wing`, `woods`, `lake`, `astronomy-tower`).
  - `burrow`, `potions-dungeon`, and `cave` use placeholder gradients until painted.
- **New art to draw later:**
  - Sprites: `slughorn`, `narcissa`, `greyback`, older 16-year-old student updates (`draconia` with sleeve/tired look, `harry`, `ron`, `hermione`, `ginny`).
  - Backgrounds: `burrow`, `potions-dungeon`, `cave`.
  - Scene illustrations & 8 ending illustrations.
