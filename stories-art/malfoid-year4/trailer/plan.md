# Trailer plan: Malfoid, Years Three and Four

1080 x 1920, about 105 s (the Year Two trailer is 81 s; X allows 140 s). Recorded from the real demo and app with
`trailer/lib.mjs`, like `../../malfoid-year2/trailer/make.mjs`. No ending is shown, nothing of the graveyard, and
not that Cedric lives.

| # | Time | On screen | Words |
| --- | --- | --- | --- |
| 1 Hook | 0-9 s | Quick pictures: the bow to the hippogriff, the hourglass, the goblet, the dragon | "What if Draco Malfoy had been a girl?" then "Years Three and Four" |
| 2 One save | 9-27 s | A short card, Year 1 > 2 > 3 > 4, a picture per year; then the demo's start screen: carry a save over, or start fresh | "Bring your save from Year One to Year Four" / "Or start fresh at any year" |
| 3 Year Three | 27-40 s | Demo: the Time-Turner choice (keep her secret or give it away), one click, a line of the answer | "Keep your friend's secret. Or don't." |
| 4 The question | 40-54 s | Three figures in ball clothes, then the real choice buttons: Ask Draconia, Ask Hermione, Ask Cho | "Who will you take to the Yule Ball?" |
| 5 Your own save | 54-72 s | Ask Draconia on a fresh start: "Is this a joke?" Same tap with a carried save: she says yes, the dance picture. A short look at the flask | "Some scenes you only see if you continue your own save from a previous year" |
| 6 Three ways | 72-91 s | About 6 s each: a click in the demo; a typed line answered by Claude; Work mode adding a scene, one Allow | "In your browser" / "With your own AI agent" / "Add scenes in Work mode" |
| 7 End card | 91-105 s | The two titles, the three ways, the links, the disclaimer, "pictures and music made with AI" | |

Scenes a fresh start cannot reach (`walk-story.ts`): `ball_draconia`, `standin` (the flask), `bad_standin`.

## Music (Google Flow Music)
Two instrumental tracks with original melodies, one session, so they sound like one score. No names in the prompts.

1. Main theme, about 110 s: a mysterious, bright school-adventure orchestra (celesta, strings, woodwinds, light
   drums), a hook from the first second, a soft middle, a big finish.
2. A waltz in the same score, about 25 s, for the Yule Ball (scenes 4 and 5): strings and celesta, 3/4.

The app's `trailer/audio.py --no-music` gives the clicks and chimes alone; they are mixed over the tracks.

## How it is made
- `stories-art/malfoid-year4/trailer/make.mjs`, one take per scene, `ONLY=` to redo one.
- Finished Year Two and Year Three games to carry over: played in the demo (no brain), saved beside the script.
  Before recording, check that a carried chain really gets the yes to the ball.
- Scene 6 spends a few Sonnet turns of the signed-in Claude plan.
- A cover picture and thumbnail as for Year Two.
