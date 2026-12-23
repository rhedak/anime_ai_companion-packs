// The social media trailer of Malfoid: Years Three and Four (1080 x 1920), to the plan beside this file. It records the
// real browser demo and the app with the app's trailer tools; year-two-save.json and year-three-save.json (made by
// saves.mjs) are the finished games it carries over, and music/ holds its two Google Flow Music tracks.
//
//   node ../anime_ai_companion-dev/.claude/skills/make-story/scripts/try-story.mjs stories-src/malfoid-year{1,2,3,4} --out <try>
//   python3 -m http.server 8769 --directory <try>                       # the demo, in another shell
//   node stories-art/malfoid-year4/trailer/make.mjs                     # all scenes, then the cut with sound
//   ONLY=06-brain node stories-art/malfoid-year4/trailer/make.mjs       # take one scene again, then cut again
//   ONLY=none node stories-art/malfoid-year4/trailer/make.mjs           # only cut
//
// It spends a few turns of the signed-in Claude Code plan (both with Sonnet). The words on screen in the app scenes are
// the model's own. The result is <app>/trailer/out/year-three-four-trailer.mp4.
import { execFileSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";

const packs = resolve(import.meta.dirname, "../../..");
const APP = process.env.APP_ROOT ?? resolve(packs, "../anime_ai_companion-dev");
const DEMO = process.env.DEMO_URL ?? "http://127.0.0.1:8769/";
const { startApp, openBrowser, watchApp, recorder, person, sleep, join_, outDir, stageDir } = await import(join(APP, "trailer/lib.mjs"));
const { openBranches } = await import(join(APP, "public/story-rules.js"));

const storyDir = (n) => join(packs, `stories-src/malfoid-year${n}`);
const beatsOf = (n) => new Map(JSON.parse(readFileSync(join(storyDir(n), "story.json"), "utf8")).beats.map((b) => [b.id, b]));
const saveOf = (name) => readFileSync(join(import.meta.dirname, name), "utf8").trim();
const YEAR_TWO = saveOf("year-two-save.json");
const YEAR_THREE = saveOf("year-three-save.json");
const slotOf = (year, save) => `demoStory:malfoid-year${year}:finished-${JSON.parse(save).ending.id}`;
const work = "/tmp/my-sequel"; // a plain path, so no home folder shows on the approval card
const only = process.env.ONLY ? process.env.ONLY.split(",") : null;
const wanted = (name) => !only || only.includes(name);
const P = "y34-";
const clipOf = (name) => join(outDir, `${P}${name}.mp4`);
mkdirSync(outDir, { recursive: true });

/** The scenes in order, each with the speed it plays at in the cut. */
const PLAN = { "01-hook": 1, "02-save": 1, "03-turner": 1, "04-question": 1, "05-own": 1, "06-demo": 1, "06-brain": 1, "06-work": 1.6, "07-end": 1 };
const WALTZ = ["04-question", "05-own"]; // the scenes the waltz plays under

const url = (file) => "data:image/webp;base64," + readFileSync(file).toString("base64");
const art = (year, path) => url(join(storyDir(year), `${path}.webp`));

// ---- the pages made for the video ---------------------------------------------------------------------------------
const PAGE_CSS = `
  html, body { margin: 0; width: 360px; height: 640px; background: #120c26; overflow: hidden; font-family: system-ui, -apple-system, "Segoe UI", sans-serif; color: #fff; text-align: center; }
  .slide { position: absolute; inset: 0; overflow: hidden; opacity: 0; transition: opacity .28s; }
  .slide.on { opacity: 1; }
  .back { position: absolute; inset: -30px; background-size: cover; background-position: center; filter: blur(18px) brightness(.42); }
  .front { position: absolute; left: 0; right: 0; top: 172px; height: 270px; background-size: cover; background-position: center; box-shadow: 0 10px 40px rgba(0,0,0,.7); }
  .slide.on .front { animation: zoom 2.6s linear forwards; }
  @keyframes zoom { from { transform: scale(1); } to { transform: scale(1.07); } }
  .head { position: absolute; left: 18px; right: 18px; top: 52px; font: 800 27px/1.18 system-ui, sans-serif; text-shadow: 0 2px 10px #000; }
  .foot { position: absolute; left: 18px; right: 18px; top: 468px; font: 600 17px/1.4 system-ui, sans-serif; text-shadow: 0 2px 8px #000; opacity: 0; transition: opacity .4s; }
  .on.foot { opacity: 1; }
  .foot b { display: block; font-size: 25px; margin-bottom: 4px; color: #ffd7a8; }
`;

function page(file, body) {
  const path = join(stageDir, file);
  mkdirSync(stageDir, { recursive: true });
  writeFileSync(path, `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=360"><style>${PAGE_CSS}</style>${body}`);
  return "file://" + path;
}

const slide = (src) => `<div class="slide"><div class="back" style="background-image:url(${src})"></div><div class="front" style="background-image:url(${src})"></div></div>`;

const hookBody = () =>
  [art(3, "scenes/bow-to-buckbeak"), art(3, "scenes/golden-hourglass"), art(4, "scenes/the-goblet"), art(4, "scenes/the-dragon")].map(slide).join("") +
  `<div class="head">What if Draco Malfoy<br>had been a girl?</div><div class="foot"><b>Malfoid</b>Years Three and Four</div>`;

function saveBody() {
  const years = [["One", art(1, "endings/together"), 1], ["Two", art(2, "endings/together"), 2], ["Three", art(3, "endings/together"), 3], ["Four", art(4, "scenes/the-goblet"), 4]];
  const cell = ([name, src], i) => `<div class="y" style="left:${i % 2 ? 188 : 18}px; top:${i < 2 ? 150 : 385}px"><img src="${src}"><b>Year ${name}</b></div>`;
  return `<style>
    .y { position: absolute; width: 154px; opacity: 0; transform: translateY(14px); transition: .35s; }
    .y.on { opacity: 1; transform: none; }
    .y img { width: 154px; height: 190px; object-fit: cover; border-radius: 14px; box-shadow: 0 8px 26px rgba(0,0,0,.6); }
    .y b { display: block; font: 800 16px system-ui, sans-serif; margin-top: 4px; color: #ffd7a8; }
    .arrow { position: absolute; font: 800 26px system-ui; color: #ffd7a8; }
  </style>
  <div class="head">Bring your save from<br>Year One to Year Four</div>${years.map(cell).join("")}
  <div class="arrow" style="left:167px; top:228px">›</div><div class="arrow" style="left:167px; top:463px">›</div>`;
}

function questionBody() {
  const who = (dir, emotion, name, left) =>
    `<div class="who" style="left:${left}px"><img src="${url(join(storyDir(4), "sprites", dir, emotion + ".webp"))}"><b>${name}</b></div>`;
  return `<style>
    .back { filter: blur(6px) brightness(.55); }
    .head { font-size: 30px; top: 46px; }
    .who { position: absolute; bottom: 46px; width: 180px; opacity: 0; transform: translateY(20px); transition: .45s; }
    .who.on { opacity: 1; transform: none; }
    .who img { width: 180px; height: 309px; object-fit: contain; filter: drop-shadow(0 8px 18px rgba(0,0,0,.6)); }
    .who b { display: block; position: relative; margin: 6px 36px 0; padding: 7px 0; border-radius: 12px; background: #241b45; font: 800 15px system-ui, sans-serif; color: #ffd7a8; }
  </style>
  <div class="back" style="background-image:url(${art(4, "backgrounds/great-hall-ball")})"></div>
  <div class="head">Who will you take<br>to the Yule Ball?</div>
  ${who("hermione-gown", "happy", "Hermione", -28)}${who("cho-gown", "neutral", "Cho", 208)}${who("draconia-gown", "neutral", "Draconia", 90)}`;
}

function endBody() {
  const way = (n, title, text) => `<div class="way"><i>${n}</i><div><b>${title}</b><span>${text}</span></div></div>`;
  return `<style>
    .back { filter: blur(16px) brightness(.3); }
    .card { position: absolute; inset: 0; padding: 40px 22px 0; }
    h1 { margin: 0; font: 800 29px/1.14 system-ui, sans-serif; text-shadow: 0 2px 10px #000; }
    .sub { margin: 8px 0 18px; font: 600 14px/1.35 system-ui, sans-serif; color: #e8e2ff; }
    .way { display: flex; gap: 12px; align-items: center; text-align: left; margin: 0 0 9px; padding: 10px 12px; border-radius: 14px; background: rgba(40,28,76,.82); }
    .way i { flex: none; width: 28px; height: 28px; border-radius: 50%; background: #ffd7a8; color: #2a1c4c; font: 800 15px/28px system-ui, sans-serif; text-align: center; }
    .way b { display: block; font-size: 15px; } .way span { display: block; font-size: 12px; color: #d9d2f5; line-height: 1.3; }
    .url { margin: 16px 0 0; font: 700 12px/1.5 ui-monospace, Menlo, monospace; color: #ffd7a8; }
    .credits { position: absolute; left: 20px; right: 20px; bottom: 20px; font-size: 9.5px; line-height: 1.45; color: rgba(255,255,255,.7); }
  </style>
  <div class="back" style="background-image:url(${art(4, "scenes/ball-with-her")})"></div>
  <div class="card">
    <h1>Malfoid:<br>Years Three and Four</h1>
    <div class="sub">A free, unofficial fan visual novel.<br>Continue your save, or start fresh.</div>
    ${way(1, "In your browser", "Every choice gets an answer. Nothing to install.")}
    ${way(2, "With your own AI agent", "Type your own answers and improvise.")}
    ${way(3, "In Work mode", "Add scenes, or write your own story.")}
    <div class="url">rhedak.github.io/anime_ai_companion<br>github.com/rhedak/anime_ai_companion</div>
    <div class="credits">An unofficial, non-commercial fan story. Not affiliated with or endorsed by J.K. Rowling, Warner Bros. or Wizarding World.<br>Pictures made with AI and from the webcomic Malfoid: The Girl who Yearned. Music made with AI (Google Flow Music).<br>The app is free and open source.</div>
  </div>`;
}

// ---- recording ----------------------------------------------------------------------------------------------------
// A Claude Code session sets variables that would change how the `claude` the app starts behaves.
for (const key of Object.keys(process.env)) if (/^(CLAUDE|ANTHROPIC)/.test(key)) delete process.env[key];

if (Object.keys(PLAN).some(wanted)) await record();
cut();

async function record() {
  rmSync(work, { recursive: true, force: true });
  const app = await startApp({
    port: 3801,
    lan: false,
    // Work mode shows the companion herself: the Draconia pack, which brings her voice with it.
    settings: { provider: "claude", projectDir: work, framePack: "draconia-uniform", name: "Draconia", nameSet: true },
    env: { COMPANION_MODEL: "sonnet", COMPANION_WORK_MODEL: "sonnet", COMPANION_PACK_INDEX: "off", COMPANION_STORY_INDEX: "off", COMPANION_NO_NUDGE: "1" },
    before: async (dir) => {
      cpSync(join(packs, "packs-src", "draconia-uniform"), join(dir, "data", "frames", "draconia-uniform"), { recursive: true });
      for (const n of [1, 2, 3, 4]) cpSync(storyDir(n), join(dir, "data", "stories", `malfoid-year${n}`), { recursive: true });
      mkdirSync(join(dir, "data", "story-saves", "malfoid-year3"), { recursive: true });
      writeFileSync(join(dir, "data", "story-saves", "malfoid-year3", `finished-${JSON.parse(YEAR_THREE).ending.id}.json`), YEAR_THREE);
      cpSync(storyDir(4), work, { recursive: true });
    },
  });
  const browser = await openBrowser();
  const watch = await watchApp(app.url);
  const rec = recorder(browser);
  const me = person(browser, app, watch, rec);
  const run = (js) => browser.evaluate(js);
  watch.subscribe((m) => {
    if (m.type === "permission") rec.cue("card");
    else if (m.type === "permission-resolved") rec.cue("approve");
    else if (m.type === "done") rec.cue("done");
  });

  const TOP = 546; // a bubble just under the top bar
  /** A caption: a band over the story's bottom bar, or with `bottom` a bubble that far up. */
  async function caption(text, bottom = null) {
    await me.caption(text);
    const style = bottom === null
      ? { bottom: "0px", width: "360px", maxWidth: "360px", height: "106px", boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "center", borderRadius: "0", background: "#241b45", fontSize: "20px" }
      : { bottom: bottom + "px", fontSize: "19px", width: "346px", maxWidth: "346px", boxSizing: "border-box", padding: "11px 6px", background: "#241b45" };
    await run(`Object.assign(document.getElementById('__cap').style, ${JSON.stringify(style)})`);
  }
  const visible = (sel) => run(`(() => { const e = document.querySelector(${JSON.stringify(sel)}); return Boolean(e && !e.hidden && e.offsetParent); })()`);
  async function until(expression, ms = 30000) {
    for (const end = Date.now() + ms; Date.now() < end; await sleep(150)) if (await run(expression)) return;
    throw new Error("waited in vain for " + expression);
  }
  const CHOICES = `document.querySelectorAll('#story-choices button').length > 0 && !document.getElementById('story-choices').hidden && document.getElementById('story-next').hidden`;
  async function skipToEnd() {
    for (let i = 0; i < 40; i++) {
      if (!(await visible("#story-next"))) return;
      await run(`document.getElementById('story-next').click()`);
      await sleep(120);
    }
  }
  const setAuto = (on) => run(`(() => { const b = document.getElementById('story-auto'); if ((b.getAttribute('aria-pressed') === 'true') !== ${on}) b.click(); })()`);
  const CARRY = `document.querySelector('.story-carry-option') !== null`;
  const stateOf = async (year) => JSON.parse((await run(`localStorage.getItem('demoStory:malfoid-year${year}:auto')`)) ?? "null");

  /** A new game of a year in the demo, up to the question of how to start. With no save it starts at once. */
  async function open(year, save = null) {
    await browser.call("Page.navigate", { url: "about:blank" });
    await sleep(300);
    await browser.call("Page.navigate", { url: DEMO });
    await sleep(1200);
    await run(`localStorage.clear(); localStorage.setItem('storyReadingSpeed', '520'); localStorage.setItem('storyAuto', '0')`);
    if (save) await run(`localStorage.setItem(${JSON.stringify(slotOf(year - 1, save))}, ${JSON.stringify(save)})`);
    await browser.call("Page.navigate", { url: `${DEMO}?story=malfoid-year${year}` });
    await until(save ? CARRY : `document.querySelector('#story-text')?.textContent.length > 20 || document.querySelector('.story-carry-option') !== null`);
  }
  const carry = async () => {
    await run(`document.querySelector('.story-carry-option.primary').click()`);
    await until(`document.querySelector('#story-text')?.textContent.length > 20`);
    await sleep(700);
  };
  const fresh = async () => {
    if (await run(CARRY)) await run(`[...document.querySelectorAll('.story-carry-option')].find((b) => !b.classList.contains('primary')).click()`);
    await until(`document.querySelector('#story-text')?.textContent.length > 20`);
    await sleep(700);
  };
  /** Click the open choice that pleases Draconia most, until the story is at `beat` with its choices up. */
  async function toBeat(year, beat) {
    const beats = beatsOf(year);
    const worth = (b) => (b.affection?.draconia ?? 0) * 10 + Object.values(b.affection ?? {}).reduce((a, n) => a + n, 0);
    for (let step = 0; step < 60; step++) {
      await skipToEnd();
      await until(CHOICES);
      const state = await stateOf(year);
      if (state.beatId === beat) return state;
      const choices = openBranches(beats.get(state.beatId), state);
      let best = 0;
      choices.forEach((c, i) => { if (worth(c) > worth(choices[best])) best = i; });
      await sleep(600);
      await run(`document.querySelectorAll('#story-choices button')[${best}].click()`);
      await sleep(600);
    }
    throw new Error("never came to " + beat);
  }
  /** Tap the choice whose button reads `label`. */
  async function tapChoice(label) {
    await run(`[...document.querySelectorAll('#story-choices button')].forEach((b) => { if (b.textContent.includes(${JSON.stringify(label)})) b.id = 'tap-me'; })`);
    await me.tap("#tap-me");
    await sleep(500);
  }
  async function still(name, body, play) {
    await browser.call("Page.navigate", { url: page(name + ".html", body) });
    await sleep(900);
    await play();
  }

  async function scene(name, play, { takes = 2 } = {}) {
    if (!wanted(name)) return;
    for (let take = 1; ; take++) {
      try {
        await play();
        const r = await rec.stop();
        console.log(name, r.seconds.toFixed(1), "s");
        return;
      } catch (err) {
        console.log(name, "take", take, "thrown away:", err.message);
        await rec.stop().catch(() => {});
        if (take >= takes) throw err;
        watch.send({ type: "story-stop" });
        await sleep(3000);
      }
    }
  }
  const showOnly = (i) => run(`document.querySelectorAll('.slide').forEach((s, n) => s.classList.toggle('on', n === ${i}))`);

  try {
    await scene("01-hook", () => still("hook", hookBody(), async () => {
      await showOnly(0);
      await sleep(400);
      await rec.start(P + "01-hook");
      for (let i = 0; i < 4; i++) {
        await showOnly(i);
        if (i > 0) rec.cue("step");
        if (i === 2) await run(`document.querySelector('.foot').classList.add('on')`);
        await sleep(i === 3 ? 2400 : 1700);
      }
    }));

    await scene("02-save", async () => {
      await still("save", saveBody(), async () => {
        await rec.start(P + "02-save");
        for (let i = 0; i < 4; i++) {
          await run(`document.querySelectorAll('.y')[${i}].classList.add('on')`);
          rec.cue("step");
          await sleep(900);
        }
        await sleep(2600);
        rec.pause();
      });
      await open(4, YEAR_THREE);
      await run(`document.querySelector('.story-carry-option.primary').scrollIntoView({ block: 'center' })`);
      await sleep(600);
      rec.resume();
      rec.cue("step");
      await caption("Continue your save…");
      await sleep(2800);
      await caption("…or start fresh at any year");
      await run(`[...document.querySelectorAll('.story-carry-option')].find((b) => !b.classList.contains('primary')).scrollIntoView({ block: 'center' })`);
      await sleep(3400);
    });

    await scene("03-turner", async () => {
      await open(3, YEAR_TWO);
      await carry();
      await toBeat(3, "schedule");
      await sleep(700);
      await rec.start(P + "03-turner");
      await caption("Year Three: you found her out");
      await sleep(2600);
      await caption("Keep your friend's secret. Or don't.");
      await sleep(2600);
      await tapChoice("Tell her the truth");
      rec.cue("reply");
      await setAuto(true);
      await sleep(4500);
      await setAuto(false);
    });

    await scene("04-question", async () => {
      await still("question", questionBody(), async () => {
        await rec.start(P + "04-question");
        await sleep(900);
        for (const i of [2, 0, 1]) {
          await run(`document.querySelectorAll('.who')[${i}].classList.add('on')`);
          rec.cue("step");
          await sleep(800);
        }
        await sleep(2400);
        rec.pause();
      });
      await open(4, YEAR_THREE);
      await carry();
      await toBeat(4, "ball_ask");
      await sleep(700);
      rec.resume();
      rec.cue("step");
      await caption("Year Four: your choice");
      await sleep(3200);
    });

    await scene("05-own", async () => {
      // first the same question on a fresh start
      await open(4, YEAR_THREE);
      await fresh();
      await toBeat(4, "ball_ask");
      await sleep(700);
      await rec.start(P + "05-own");
      await caption("Ask her on a fresh start…");
      await sleep(1600);
      await tapChoice("Ask Draconia");
      rec.cue("reply");
      await setAuto(true);
      await sleep(3800);
      await setAuto(false);
      rec.pause();
      // then with her remembering the years before
      await open(4, YEAR_THREE);
      await carry();
      const at = await toBeat(4, "standin");
      if (at.beatId !== "standin") throw new Error("the flask did not come");
      await sleep(700);
      rec.resume();
      rec.cue("step");
      await caption("Some scenes you only see if you continue your own save from a previous year");
      await sleep(3600);
      rec.pause();
      await toBeat(4, "ball_ask");
      await sleep(700);
      rec.resume();
      rec.cue("step");
      await caption("…and ask her again");
      await sleep(1400);
      await tapChoice("Ask Draconia");
      rec.cue("reply");
      await setAuto(true);
      await sleep(5200);
      await setAuto(false);
      rec.pause();
      // on to the dance, to the paragraph that shows its picture
      const DANCE = `(() => { const c = document.getElementById('story-cg'); return !c.classList.contains('off') && c.innerHTML.includes('/ball-with-her.'); })()`;
      for (let i = 0; i < 20 && !(await run(DANCE)); i++) {
        await run(`document.getElementById('story-next').click()`);
        await sleep(350);
      }
      await until(DANCE, 8000);
      await sleep(900);
      rec.resume();
      rec.cue("step");
      await caption("…and she opens the ball with you");
      await sleep(3400);
    });

    await scene("06-demo", async () => {
      await open(4);
      await fresh();
      await toBeat(4, "cup");
      await sleep(700);
      await rec.start(P + "06-demo");
      await caption("Play free in your browser");
      await sleep(1600);
      await tapChoice("Say hello to her");
      rec.cue("reply");
      await setAuto(true);
      await sleep(3400);
      await setAuto(false);
    });

    await scene("06-brain", async () => {
      await me.load(app.url, { storyReadingSpeed: "520", storyAuto: "0" });
      await run(`document.getElementById('mode-story').click()`);
      await until(`document.querySelector('.story-card') !== null`);
      await run(`[...document.querySelectorAll('.story-card')].find((c) => c.textContent.includes("Malfoid: Year Four")).querySelector('.story-card-actions button:last-child').click()`);
      await until(CARRY);
      const first = watch.mark();
      await run(`document.querySelector('.story-carry-option.primary').click()`);
      if (!(await watch.waitFor((m) => m.type === "story-delta", 90000, first))) throw new Error("no scene began");
      const opened = watch.mark();
      if (!(await watch.waitFor((m) => m.type === "story-state", 150000, opened))) throw new Error("no scene ended");
      await sleep(1500);
      await skipToEnd();
      await sleep(900);
      await rec.start(P + "06-brain");
      await caption("Or connect your own AI agent", TOP);
      await run(`document.getElementById('story-input').focus()`);
      for (const ch of "Five Galleons says Ireland wins and you pretend you weren't cheering.") {
        rec.cue("key");
        await browser.call("Input.insertText", { text: ch });
        await sleep(34);
      }
      await sleep(600);
      const since = watch.mark();
      rec.cue("send");
      await me.tap("#story-send");
      await sleep(400);
      rec.pause();
      if (!(await watch.waitFor((m) => m.type === "story-delta", 90000, since))) throw new Error("no answer began");
      const delta = watch.mark();
      if (!(await watch.waitFor((m) => m.type === "story-state", 150000, delta))) throw new Error("no answer ended");
      await sleep(600);
      await setAuto(true);
      rec.resume();
      rec.cue("reply");
      await sleep(6000);
      await setAuto(false);
      writeFileSync(join(outDir, P + "reply.txt"), await run(`document.getElementById('story-text').innerText`));
    });

    await scene("06-work", async () => {
      await me.load(app.url, { stageView: "behind" });
      await run(`document.getElementById('mode-work').click()`);
      await sleep(1500);
      // the pack's notice pops up over the top bar, cut off at this width; the end card carries the disclaimer
      await run(`[...document.querySelectorAll('body *')].filter((e) => !e.children.length && /fan character/.test(e.textContent) && !e.closest('#log')).forEach((e) => { e.style.display = 'none'; })`);
      await rec.start(P + "06-work");
      await caption("Add your own scenes in Work mode", 270);
      await sleep(900);
      await me.type("Add a new first scene to story.json: before the match Draconia asks Harry whom he is cheering for. Same outfit and background as the top box, two choices that lead on to it. Use the Edit tool.", 60);
      const since = watch.mark();
      await me.send();
      rec.pause();
      // only the first card is shown; the others are answered while nothing is recorded
      const events = () => watch.state.events.slice(since);
      const waiting = () => events().filter((e) => e.type === "permission" && !events().some((r) => r.type === "permission-resolved" && r.id === e.request.id));
      let ended = null;
      let cards = 0;
      for (const end = Date.now() + 480000; Date.now() < end && !ended; ) {
        if (waiting().length) {
          const edit = /^(Edit|Write|MultiEdit)$/.test(waiting()[0].request.tool);
          if (edit) cards++;
          const shown = edit && cards === 1;
          await sleep(500);
          if (shown) {
            rec.resume();
            await run(`document.querySelector('.perm .allow').scrollIntoView({ block: 'center' })`);
            await caption("It asks before it changes anything");
            await sleep(3000);
            const at = await me.center(".perm .allow");
            await run(`window.__ripple(${at.x}, ${at.y})`);
            rec.cue("tap");
            await sleep(200);
          }
          const answered = watch.mark();
          await run(`document.querySelector('.perm .allow').click()`);
          if (!(await watch.waitFor((e) => e.type === "permission-resolved", 10000, answered))) throw new Error("an Allow was not taken");
          if (shown) {
            await sleep(500);
            rec.pause();
          }
          await run(`document.getElementById('__cap').classList.remove('on')`);
          continue;
        }
        ended = events().find((e) => e.type === "done" || e.type === "error")?.type ?? null;
        if (!ended) await sleep(300);
      }
      if (ended !== "done" || !cards) throw new Error(`work ended ${ended} after ${cards} cards`);
      JSON.parse(readFileSync(join(work, "story.json"), "utf8")); // a broken file throws, and the take is made again
      await run(`document.getElementById('log').scrollTop = 1e9`);
      await sleep(600);
      rec.resume();
      await caption("Your story, your scenes");
      await sleep(2600);
    }, { takes: 1 });

    await scene("07-end", () => still("end", endBody(), async () => {
      await sleep(300);
      await rec.start(P + "07-end");
      rec.cue("end");
      await run(`document.body.style.opacity = '0.999'`); // a repaint, so the screencast has a frame
      await sleep(3800); // a still page gives one frame, which plays about twice this long
    }));
  } finally {
    writeFileSync(join(outDir, P + "server.log"), app.output());
    watch.close();
    browser.close();
    app.stop();
  }
}

/** The scenes joined; the app's generated effects at the noted moments, over the theme, the waltz and the theme again. */
function cut() {
  const names = Object.keys(PLAN).filter((n) => existsSync(clipOf(n)));
  if (names.length !== Object.keys(PLAN).length) return console.log("not cut: scenes missing:", Object.keys(PLAN).filter((n) => !names.includes(n)).join(" "));
  const silent = join(outDir, P + "silent.mp4");
  const total = join_(names.map(clipOf), silent, { speeds: names.map((n) => PLAN[n]) });
  const duration = (file) => Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", file]).toString());
  const cues = [];
  const starts = {};
  let offset = 0;
  names.forEach((name, i) => {
    starts[name] = offset;
    if (i > 0) cues.push({ t: offset, kind: "whoosh" });
    const file = join(outDir, `${P}${name}.cues.json`);
    if (existsSync(file)) for (const c of JSON.parse(readFileSync(file, "utf8"))) cues.push({ ...c, t: offset + c.t / PLAN[name] });
    offset += duration(clipOf(name)) / PLAN[name];
  });
  const cueFile = join(outDir, P + "cues.json");
  const wav = join(outDir, P + "effects.wav");
  writeFileSync(cueFile, JSON.stringify({ duration: total, cues }));
  execFileSync("uv", ["run", "--with", "numpy", "python", join(APP, "trailer/audio.py"), cueFile, wav, "--no-music"], { stdio: "inherit" });

  const theme = join(import.meta.dirname, "music/secret_spells.m4a");
  const waltz = join(import.meta.dirname, "music/winter_waltz.m4a");
  const ballFrom = starts[WALTZ[0]];
  const ballTo = starts["06-demo"];
  const rest = total - ballTo;
  const F = 1.2; // the cross-fade between tracks
  const ms = (t) => Math.round(t * 1000);
  // The theme's end is laid on the video's end, so its last chord closes the trailer.
  const tail = Math.max(0, duration(theme) - rest - F);
  const filter = [
    `[1:a]atrim=0:${ballFrom + F},afade=t=out:st=${ballFrom}:d=${F}[a]`,
    `[2:a]aloop=loop=2:size=2e9,atrim=0:${ballTo - ballFrom + F},afade=t=in:d=${F},afade=t=out:st=${ballTo - ballFrom}:d=${F},adelay=${ms(ballFrom)}:all=1[b]`,
    `[3:a]atrim=${tail},asetpts=PTS-STARTPTS,afade=t=in:d=${F},adelay=${ms(ballTo - F)}:all=1[c]`,
    `[a][b][c]amix=inputs=3:normalize=0:duration=longest[music]`,
    `[music]volume=0.9[m];[4:a]volume=0.8[fx];[m][fx]amix=inputs=2:normalize=0:duration=longest,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[out]`,
  ].join(";");
  const final = join(outDir, "year-three-four-trailer.mp4");
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", silent, "-i", theme, "-i", waltz, "-i", theme, "-i", wav, "-filter_complex", filter, "-map", "0:v", "-map", "[out]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", String(total), "-movflags", "+faststart", final]);
  console.log("cut:", final, total.toFixed(1), "s; waltz", ballFrom.toFixed(1), "to", ballTo.toFixed(1));
}
process.exit(0);
