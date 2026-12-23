// Plays Year Two and Year Three in the browser demo (no brain), each carrying the save before it, always taking the
// open choice that pleases Draconia most, and keeps the finished games beside this file. The trailer carries them over.
// Serve the demo with all four years on DEMO_URL first (see make.mjs), then:
//   node stories-art/malfoid-year4/trailer/saves.mjs
import { readFileSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";

const packs = resolve(import.meta.dirname, "../../..");
const APP = process.env.APP_ROOT ?? resolve(packs, "../anime_ai_companion-dev");
const DEMO = process.env.DEMO_URL ?? "http://127.0.0.1:8769/";
const { openBrowser, sleep } = await import(join(APP, "trailer/lib.mjs"));
const { openBranches } = await import(join(APP, "public/story-rules.js"));

const browser = await openBrowser();
const run = (js) => browser.evaluate(js);
let save = readFileSync(join(packs, "stories-art/malfoid-year2/trailer/year-one-save.json"), "utf8");
let previous = "malfoid-year1";
let ending = "together";

try {
  for (const [id, out] of [["malfoid-year2", "year-two-save.json"], ["malfoid-year3", "year-three-save.json"]]) {
    const story = JSON.parse(readFileSync(join(packs, "stories-src", id, "story.json"), "utf8"));
    const beats = new Map(story.beats.map((b) => [b.id, b]));
    await browser.call("Page.navigate", { url: DEMO });
    await sleep(1200);
    await run(`localStorage.clear(); localStorage.setItem(${JSON.stringify(`demoStory:${previous}:finished-${ending}`)}, ${JSON.stringify(save)})`);
    await browser.call("Page.navigate", { url: `${DEMO}?story=${id}` });
    for (let i = 0; i < 60 && !(await run(`Boolean(document.querySelector('.story-carry-option.primary'))`)); i++) await sleep(250);
    await run(`document.querySelector('.story-carry-option.primary').click()`);
    await sleep(1500);
    let state;
    for (let step = 0; step < 400; step++) {
      state = JSON.parse((await run(`localStorage.getItem('demoStory:${id}:auto')`)) ?? "null");
      if (state?.ending) break;
      const moved = await run(`(() => { const n = document.getElementById('story-next'); if (n && !n.hidden && n.offsetParent) { n.click(); return true; } return false; })()`);
      if (moved) { await sleep(60); continue; }
      const count = await run(`document.querySelectorAll('#story-choices button').length`);
      if (!count || !state) { await sleep(300); continue; }
      const open = openBranches(beats.get(state.beatId), state);
      const worth = (b) => (b.affection?.draconia ?? 0) * 10 + Object.values(b.affection ?? {}).reduce((a, n) => a + n, 0);
      let best = 0;
      open.forEach((b, i) => { if (worth(b) > worth(open[best])) best = i; });
      await sleep(500); // a click while the buttons fade in is not taken
      await run(`document.querySelectorAll('#story-choices button')[${best}].click()`);
      await sleep(500);
    }
    if (!state?.ending) throw new Error(`${id} did not end (at ${state?.beatId})`);
    ending = state.ending.id;
    previous = id;
    save = JSON.stringify({ ...state, turns: [] });
    writeFileSync(join(import.meta.dirname, out), save + "\n");
    console.log(id, "ending", ending, "draconia", state.affection.draconia, "hermione", state.affection.hermione);
  }
} finally {
  browser.close();
}
process.exit(0);
