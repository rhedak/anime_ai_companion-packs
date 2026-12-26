# Malfoid: Year Five — outline (draft, 2026-12-25)

Story id `malfoid-year5`. Ships from the packs repo, never bundled. Unofficial, non-commercial fan work; summaries in our own words,
nothing quoted. Player: Harry, fifteen. Counted: `draconia`, `ron`, `hermione`. `[ours?]` = a proposal waiting for the owner's word.

## Decided by the owner (25 December 2026)

- Draconia comes to Harry's hearing with Lucius. Low or high trust: she goes in and speaks against him or for him (the second shocks
  her father). Middle: she waits outside and meets Harry afterwards.
- She joins Dumbledore's Army or Umbridge's side. Trust opens the DA; Harry's actions decide. Too little trust, a hurt or a wrong
  choice closes it for good.
- A third path: the Squad badge, secretly protecting the DA.
- With high trust and the right choices she comes to the Department of Mysteries, freezes when she faces her father, and later blames
  herself for Sirius.
- Sirius dies on every path. The big canon points hold. Lucius's arrest lands on her on every path.
- If she stood against her father in the graveyard, he covers for her: she was bewitched.
- On the cover-story path, a secret letter in summer asks what she should do at the hearing: keep the act or break it.
- Highest path: one shy first kiss.

## Carry-over from Year Four

`carryOver.from: malfoid-year4`, prefix `y4_`, endings `rivals`, `truce`, `together`, `secret`, cap 4.
**History** = any of `y4_together`, `y4_stood_open`, `y4_cover_story`, `y4_ball_draconia`, `y4_refused_standin`, `y4_helped_plot`,
`y4_defended_draconia`. Fresh: ending `rivals`, `y4_cedric_died`, trust 0.

| Summer at home | When | What Lucius believes |
|---|---|---|
| **Bewitched** | `y4_stood_open`, `y4_lucius_saw` without cover, or `y4_together` | Potter did something to her. She is watched, and must not undo his story |
| **Proud** | `y4_cover_story` | She delivered Potter. He shows her off |
| **Ordinary** | everything else | His daughter, as ever |

## Trust

| Gate | Needs |
|---|---|
| Hearing: against him | trust ≤ 1 |
| Hearing: outside | 2 to 4 |
| Hearing: for him | ≥ 5 (a carried 4 and a good answer to her letter) |
| Dumbledore's Army | ≥ 4 and not `hurt_her` |
| Secret Squad path | ≥ 5 with history and not `hurt_her` |
| Department of Mysteries | ≥ 7, DA or secret path, `knows_sirius`, and Harry lets her come |

`hurt_her` `[ours?]`, set only by three plainly cruel choices: throwing her father at her after the hearing, sneering at her prefect
badge as bought, sending her away at the Hog's Head. Permanent.

## Beats

| # | Beat | When | What happens | Choices and effects |
|---|---|---|---|---|
| 1 | `dementors` | 2 Aug | Little Whinging; the Patronus; the summons. | Free reply |
| 2 | `tapestry` | Aug, Grimmauld Place | Sirius shows the family tree: her name is on it, beside his cousin Narcissa. | Ask about her · Call them all the same · Say nothing |
| 3 | `letter` | 11 Aug | Her letter, by Hedwig, after midnight (Year Four's promise). Its words follow the summer. Proud path: "keep the act, or stand with you?" | Answer kindly (+1) · Curtly · Burn it. Proud: `keep_act` / `break_act` |
| 4a | `hearing_in` | 12 Aug | Courtroom Ten, Lucius beside her. High: she stands up for Harry and her father has no face ready. Low: she says he shows off with magic. With `keep_act`: she opposes him, with a sign only he knows. Harry is cleared either way. | Meet her eye (+1) · Look away · Answer her |
| 4b | `hearing_out` | 12 Aug | Middle: the corridor, Lucius with Fudge, a minute alone with her. | Ask how home is (+1) · Say nothing · Throw her father at her (`hurt_her`) |
| 5 | `prefect` | 1 Sep, train | Draconia, Ron and Hermione are prefects; Harry is not. King's Cross: her father recognised a certain black dog. High trust: a warning. Low: a taunt. | Thank her (+1) · Congratulate · Sneer at the badge (`hurt_her`) |
| 6 | `thestrals` | Same night | If Cedric died, Harry sees the thestrals and she cannot. If he lived, neither does. Luna. | Free reply |
| 7 | `umbridge` | Sep | The first Defence lesson; Harry's detentions and the quill. She sees his hand. | Show her (+1) · Hide it. High trust: she argues in class and earns the quill too |
| 8 | `fire` | Sep | Sirius's head in the common room fire. She finds Harry there, or Harry brings her. She meets her mother's cousin. `[ours?]` | Let them talk → `knows_sirius`, +1 · Send her away |
| 9 | `hogs_head` | Oct | The DA is founded. She comes, or waits in the street. | **Ask her in** → `da` · **Ask her to keep the badge** → `spy` · **Turn her away** → `squad`, `hurt_her` · Closed to her: `squad` |
| 10 | `lessons` | Nov | The Room of Requirement. DA: the Patronus, hers is shy to come `[ours?]`. Spy: she steers Umbridge wrong. Squad: she is hunting; a near miss on the seventh floor. | By path |
| 11 | `quidditch` | Nov | The match and the lifelong ban. On her side of the DA, Crabbe says the words that in the book are Draco's. | Hold back · Hit him (the ban, as in the book) |
| 12 | `snake` | Dec | Arthur Weasley attacked; Grimmauld for Christmas. At the Manor, she sees an old house-elf calling her mother "Miss Cissy". | (Seen by her; told in 14) |
| 13 | `mistletoe` | Dec | The last lesson before Christmas. If Cedric died, Cho is there too. | Kiss Cho → Draconia −1 · Walk out. No kiss with Draconia yet |
| 14 | `breakout` | Jan | Bellatrix, her aunt, is out of Azkaban. Draconia mentions the elf. | **Ask more** → `kreacher_noted`, +1 · Think nothing of it |
| 15 | `interview` | Feb | The Quibbler names Lucius. Her test of the year. | Warn her before it prints (+1) · Let her read it · Ask what she thinks |
| 16 | `kiss` | Apr | Trust ≥ 7, DA or spy: after a lesson, alone. | **Kiss her** → `first_kiss` · Not yet |
| 17 | `raid` | Apr | The DA is betrayed; Dumbledore goes; the Inquisitorial Squad. Squad: she catches someone. Spy: she "misses" Harry. DA: she is caught with them. | By path |
| 18 | `vision` | June, exams | Harry sees Sirius tortured. | Free reply |
| 19 | `office` | June | Caught at Umbridge's fire. Squad: she holds Ginny. Spy: she breaks cover or stays in it to let them slip. DA: she is held too. | By path |
| 20 | `ride` | June | Ron, Hermione, Ginny, Neville, Luna. Does she come? | **Let her come** → `at_ministry` · **Leave her to guard the school** (she is angry, and safe) |
| 21 | `prophecy` | That night | The shelves. Lucius: "Draconia. Bring it to me." She freezes. | Step between them (+1) · Shout at her · Pull her along |
| 22 | `veil` | Same | Bellatrix and Sirius. She has the clear line and cannot lift her wand. He falls. No choice changes this. | Free reply |
| 22b | `veil_without` | Same | Without her: the book. | Free reply |
| 23 | `after` | Same night | Dumbledore's office, the prophecy. Then her. | With her: **"It wasn't your fault"** → `forgiven` · **Say it was** → `blamed` · Say nothing. Without her: she has read the Prophet: your father, her father |
| 24 | `train` | Home | Lucius is in Azkaban. The ending by condition. | |

## Endings

| Id | Title proposal | When |
|---|---|---|
| `rivals` | "Her Father's Daughter" | Squad, trust ≤ 2: she promises to make Harry pay for Azkaban |
| `truce` | "Visiting Day" | Squad, trust ≥ 3: no threat, no friendship |
| `army` | "Dumbledore's Army" | DA, stayed behind |
| `mask` | "Under the Badge" | Spy, stayed behind, cover intact |
| `forgiven` | "Not Your Wand" | Went, and Harry told her it was not her fault |
| `blame` | "What She Didn't Do" | Went, and he blamed her or said nothing |
| `bad_prophecy` | "He Hears It" | Harry hands Lucius the prophecy and walks away |
| `bad_expelled` | "Back to Privet Drive" | Anytime, as before |

## For Year Six

`y5_da`, `y5_spy`, `y5_squad`, `y5_at_ministry`, `y5_forgiven`, `y5_blamed`, `y5_first_kiss`, `y5_cover_intact`, `y5_hurt_her`.
Lucius is in Azkaban on every path, so Year Six can give her the task the book gives Draco.

## Year Four fix to go with it

`dark_mark`: she tells Harry about the warning before the choice, but only "Ask her what exactly she heard" sets `warned`. "Say her
father is one of the masks" and "Get her away from the crowd" should set it too.

## Size and pictures

About 28 beats, the largest year so far. New sprites: Umbridge, Luna, Ginny (older), Neville (older), Bellatrix, Kreacher, Cho,
Draconia with the prefect and Squad badges. Backgrounds: Grimmauld Place, the courtroom and its corridor, Room of Requirement,
Umbridge's office, the Hall of Prophecy, the veil room, the atrium. Eight ending pictures. Several days of image allowance.

## Changes while writing (2026-12-25)

- The story is written: `stories-src/malfoid-year5/` (38 beats, eight endings). No new pictures: sprites and
  backgrounds are those of earlier years. Umbridge, Luna, Bellatrix, Kreacher and the older Ginny and Neville have
  no sprite yet and are never put in a scene's cast; the sprites and backgrounds listed above are still to draw.
- Scenes split in two where one could not carry both routes: the hearing has a `summons` beat at the door, the night
  in the Ministry has `prophecy_without`, `veil_without` and `after_without` for a game in which she stayed behind, and
  the first kiss has its own `evening` beat before the raid.
- With the cover story, the summer letter asks its question whatever the trust is. The left-ear sign (`sign`) exists only
  if Harry asks her to keep the act and names it; after a burnt letter she plays her part without it.
- A fresh game can reach the Ministry, but only by taking the kind choice almost every time.

## Hermione and Cho (25 December 2026, asked for after playing)

They had too little to do. Added, for 41 beats:
- `the_idea` (after `fire`): Hermione proposes the army and jinxes the list; with trust 4 she asks why Draconia should be
  trusted, and Harry can vouch for her (`vouched`).
- `valentine` (after `breakout`, only with `kissed_cho`): a tea-shop date that he has to leave for Hermione. `interview` now
  happens at the Three Broomsticks at noon that day.
- `the_sneak` (after `raid`): Cho's friend Marietta told, Hermione's jinx shows it, and Harry takes a side (`sided_hermione`,
  `sided_cho`).
- Lines for them at the lessons, on the train and in the army ending.
