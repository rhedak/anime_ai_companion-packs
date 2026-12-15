// The social media trailer of Malfoid: Year Two (1080 x 1920). It records the real thing with the app's trailer tools:
// the browser demo carrying a Year One save over and answering its choices, the app with a real brain doing the same,
// and Work mode adding a scene to a copy of the story. year-one-save.json beside this file is the finished Year One game
// it carries over (played in the app, its turns left out).
//
//   node ../anime_ai_companion-dev/.claude/skills/make-story/scripts/try-story.mjs stories-src/malfoid-year1 stories-src/malfoid-year2 --out <try>
//   python3 -m http.server 8769 --directory <try>                       # the demo, in another shell
//   node stories-art/malfoid-year2/trailer/make.mjs                     # all scenes, then the cut with sound
//   ONLY=04-brain node stories-art/malfoid-year2/trailer/make.mjs       # take one scene again, then cut again
//   ONLY=none node stories-art/malfoid-year2/trailer/make.mjs           # only cut
//
// It spends a few turns of the signed-in Claude Code plan (both with Sonnet).
// The words on screen are the model's own. The result is <app>/trailer/out/year-two-trailer.mp4.
import { execFileSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";

const packs = resolve(import.meta.dirname, "../../..");
const APP = process.env.APP_ROOT ?? resolve(packs, "../anime_ai_companion-dev");
const DEMO = process.env.DEMO_URL ?? "http://127.0.0.1:8769/";
const { startApp, openBrowser, watchApp, recorder, person, sleep, join_, outDir, stageDir } = await import(join(APP, "trailer/lib.mjs"));

const storyDir = join(packs, "stories-src/malfoid-year2");
const yearOneDir = join(packs, "stories-src/malfoid-year1");
const yearOneSave = readFileSync(join(import.meta.dirname, "year-one-save.json"), "utf8");
const work = "/tmp/my-sequel"; // a plain path, so no home folder shows on the approval card
const kept = join(outDir, "year-two-my-story.json"); // what Work mode wrote, for taking the last scene again
const only = process.env.ONLY ? process.env.ONLY.split(",") : null;
const wanted = (name) => !only || only.includes(name);
const clipOf = (name) => join(outDir, `year-two-${name}.mp4`);
mkdirSync(outDir, { recursive: true });

/** The scenes in order, each with the speed it plays at in the cut. */
const PLAN = { "01-hook": 1, "02-carry": 1, "03-choices": 1, "04-brain": 1, "05-work": 1.25, "06-yours": 1, "07-end": 1 };

const picture = (name) => "data:image/webp;base64," + readFileSync(join(storyDir, "scenes", `${name}.webp`)).toString("base64");

// ---- the two pages made for the video (the hook and the end card) ------------------------------------------------
const PAGE_CSS = `
  html, body { margin: 0; height: 100%; background: #120c26; overflow: hidden; font-family: system-ui, -apple-system, "Segoe UI", sans-serif; color: #fff; text-align: center; }
  .slide { position: absolute; inset: 0; overflow: hidden; opacity: 0; transition: opacity .28s; }
  .slide.on { opacity: 1; }
  .slide .back { position: absolute; inset: -30px; background-size: cover; background-position: center; filter: blur(18px) brightness(.42); }
  .slide .front { position: absolute; left: 0; right: 0; top: 172px; height: 270px; background-size: cover; background-position: center; box-shadow: 0 10px 40px rgba(0,0,0,.7); }
  .slide.on .front { animation: zoom 2.6s linear forwards; }
  @keyframes zoom { from { transform: scale(1); } to { transform: scale(1.07); } }
  .head { position: absolute; left: 18px; right: 18px; top: 52px; font: 800 27px/1.18 system-ui, sans-serif; text-shadow: 0 2px 10px #000; }
  .foot { position: absolute; left: 18px; right: 18px; top: 468px; font: 600 17px/1.4 system-ui, sans-serif; text-shadow: 0 2px 8px #000; opacity: 0; transition: opacity .4s; }
  .foot.on { opacity: 1; }
  .foot b { display: block; font-size: 25px; margin-bottom: 4px; color: #ffd7a8; }
`;

function page(file, body) {
  const path = join(stageDir, file);
  writeFileSync(path, `<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=360"><style>${PAGE_CSS}</style>${body}`);
  return "file://" + path;
}

const slide = (name) => `<div class="slide"><div class="back" style="background-image:url(${picture(name)})"></div><div class="front" style="background-image:url(${picture(name)})"></div></div>`;

const HOOK = ["brick-wall", "rogue-bludger", "duelling-stage", "wall-message", "green-common-room"];
const hookSlides = () => HOOK.map(slide).join("");

function endBody() {
  const way = (n, title, text) => `<div class="way"><i>${n}</i><div><b>${title}</b><span>${text}</span></div></div>`;
  return `<style>
    .bg { position: absolute; inset: -30px; background-size: cover; background-position: center; filter: blur(16px) brightness(.3); }
    .card { position: absolute; inset: 0; padding: 40px 22px 0; }
    h1 { margin: 0; font: 800 31px/1.12 system-ui, sans-serif; text-shadow: 0 2px 10px #000; }
    .sub { margin: 6px 0 18px; font: 600 14px/1.35 system-ui, sans-serif; color: #e8e2ff; }
    .way { display: flex; gap: 12px; align-items: center; text-align: left; margin: 0 0 9px; padding: 10px 12px; border-radius: 14px; background: rgba(40,28,76,.82); }
    .way i { flex: none; width: 28px; height: 28px; border-radius: 50%; background: #ffd7a8; color: #2a1c4c; font: 800 15px/28px system-ui, sans-serif; text-align: center; }
    .way b { display: block; font-size: 15px; } .way span { display: block; font-size: 12px; color: #d9d2f5; line-height: 1.3; }
    .url { margin: 16px 0 0; font: 700 12px/1.5 ui-monospace, Menlo, monospace; color: #ffd7a8; }
    .credits { position: absolute; left: 20px; right: 20px; bottom: 20px; font-size: 9.5px; line-height: 1.45; color: rgba(255,255,255,.7); }
  </style>
  <div class="bg" style="background-image:url(${picture("chamber-joined")})"></div>
  <div class="card">
    <h1>Malfoid:<br>Year Two</h1>
    <div class="sub">A free, unofficial fan visual novel.<br>Your Year One save carries over.</div>
    ${way(1, "In your browser", "Every choice gets an answer. Nothing to install.")}
    ${way(2, "With your own AI agent", "Type your own answers and improvise.")}
    ${way(3, "In Work mode", "Add scenes, or write your own story.")}
    <div class="url">rhedak.github.io/anime_ai_companion<br>github.com/rhedak/anime_ai_companion</div>
    <div class="credits">An unofficial, non-commercial fan story. Not affiliated with or endorsed by J.K. Rowling, Warner Bros. or Wizarding World.<br>Pictures made with AI (Google Flow) and from the webcomic Malfoid: The Girl who Yearned.<br>The app is free and open source.</div>
  </div>`;
}

// ---- setting up: the app on its own throwaway data, with a real brain ---------------------------------------------
// A Claude Code session sets variables that would change how the `claude` the app starts behaves.
for (const key of Object.keys(process.env)) if (/^(CLAUDE|ANTHROPIC)/.test(key)) delete process.env[key];

const recording = Object.keys(PLAN).some(wanted);
if (recording) await record();
cut();

async function record() {
  rmSync(work, { recursive: true, force: true });
  const app = await startApp({
    port: 3801,
    lan: false,
    // Work mode shows the companion herself: the Draconia pack (the webcomic's grown-up one), which brings her voice with it.
    settings: { provider: "claude", projectDir: work, framePack: "draconia-uniform", name: "Draconia", nameSet: true },
    env: { COMPANION_MODEL: "sonnet", COMPANION_WORK_MODEL: "sonnet", COMPANION_PACK_INDEX: "off", COMPANION_STORY_INDEX: "off", COMPANION_NO_NUDGE: "1" },
    before: async (dir) => {
      cpSync(join(packs, "packs-src", "draconia-uniform"), join(dir, "data", "frames", "draconia-uniform"), { recursive: true });
      cpSync(storyDir, join(dir, "data", "stories", "malfoid-year2"), { recursive: true });
      cpSync(yearOneDir, join(dir, "data", "stories", "malfoid-year1"), { recursive: true });
      mkdirSync(join(dir, "data", "story-saves", "malfoid-year1"), { recursive: true });
      writeFileSync(join(dir, "data", "story-saves", "malfoid-year1", "finished-together.json"), yearOneSave);
      cpSync(storyDir, work, { recursive: true });
      const story = JSON.parse(readFileSync(join(work, "story.json"), "utf8"));
      Object.assign(story, { id: "my-year-two", title: "My Year Two", subtitle: "Your own version" });
      writeFileSync(join(work, "story.json"), JSON.stringify(story, null, 2) + "\n");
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

  /**
   * A caption. By default it is a band over the story's bottom bar, where it hides neither the picture nor the text;
   * with `bottom` it is a bubble that far up.
   */
  async function caption(text, bottom = null) {
    await me.caption(text);
    const style = bottom === null
      ? { bottom: "0px", width: "360px", maxWidth: "360px", height: "106px", boxSizing: "border-box", display: "flex", alignItems: "center", justifyContent: "center", borderRadius: "0", background: "#241b45", fontSize: "20px" }
      : { bottom: bottom + "px", fontSize: "19px", width: "346px", maxWidth: "346px", boxSizing: "border-box", padding: "11px 6px", background: "#241b45" };
    await run(`Object.assign(document.getElementById('__cap').style, ${JSON.stringify(style)})`);
  }
  const visible = (sel) => run(`(() => { const e = document.querySelector(${JSON.stringify(sel)}); return Boolean(e && !e.hidden && e.offsetParent); })()`);
  /** Wait until the test (a page expression) holds. */
  async function until(expression, ms = 30000) {
    for (const end = Date.now() + ms; Date.now() < end; await sleep(150)) if (await run(expression)) return;
    throw new Error("waited in vain for " + expression);
  }
  const CHOICES = `document.querySelectorAll('#story-choices button').length > 0 && !document.getElementById('story-choices').hidden && document.getElementById('story-next').hidden`;
  /** Page on without being seen, to where the choices (or the text box) come. */
  async function skipToEnd() {
    for (let i = 0; i < 40; i++) {
      if (!(await visible("#story-next"))) return;
      await run(`document.getElementById('story-next').click()`);
      await sleep(120);
    }
  }
  /** Read on, unseen, until the scene's text holds `words`. */
  async function readTo(words) {
    for (let i = 0; i < 30; i++) {
      if (await run(`document.getElementById('story-text').innerText.includes(${JSON.stringify(words)})`)) return;
      await run(`document.getElementById('story-next').click()`);
      await sleep(350);
    }
    throw new Error("the text never said: " + words);
  }
  const CARRY = `document.querySelector('.story-carry-option') !== null`;
  /** The button on the story's card in the picker; a story that continues another then asks how to start. */
  const pressStart = (title) => run(`[...document.querySelectorAll('.story-card')].find((c) => c.textContent.includes(${JSON.stringify(title)})).querySelector('.story-card-actions button:last-child').click()`);
  async function choose(n) {
    await skipToEnd();
    await until(CHOICES);
    await sleep(700); // a click while the buttons fade in is not taken
    await run(`document.querySelectorAll('#story-choices button')[${n}].click()`);
    await sleep(700);
  }
  const TOP = 546; // a bubble just under the top bar
  const setAuto = (on) => run(`(() => { const b = document.getElementById('story-auto'); if ((b.getAttribute('aria-pressed') === 'true') !== ${on}) b.click(); })()`);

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

  try {
    // 1. the hook
    await scene("01-hook", async () => {
      const url = page("hook.html", `${hookSlides()}<div class="head">What if Draco Malfoy<br>had been a girl?</div><div class="foot"><b>Malfoid: Year Two</b>the year the Chamber opens</div>`);
      await browser.call("Page.navigate", { url });
      await sleep(900);
      await run(`document.querySelectorAll('.slide')[0].classList.add('on')`);
      await sleep(400);
      await rec.start("year-two-01-hook");
      for (let i = 0; i < HOOK.length; i++) {
        await run(`document.querySelectorAll('.slide').forEach((s, n) => s.classList.toggle('on', n === ${i}))`);
        if (i > 0) rec.cue("step");
        if (i === 2) await run(`document.querySelector('.foot').classList.add('on')`);
        await sleep(i === HOOK.length - 1 ? 1900 : 1100);
      }
    });

    // 2. the browser demo: the Year One save comes over
    await scene("02-carry", async () => {
      await browser.call("Page.navigate", { url: "about:blank" });
      await sleep(300);
      await browser.call("Page.navigate", { url: DEMO });
      await sleep(1500);
      await run(`localStorage.clear(); localStorage.setItem('storyReadingSpeed', '520'); localStorage.setItem('storyAuto', '0'); localStorage.setItem('demoStory:malfoid-year1:finished-together', ${JSON.stringify(yearOneSave)})`);
      await browser.call("Page.navigate", { url: DEMO + "?story=malfoid-year2" });
      await until(CARRY);
      await sleep(900);
      await rec.start("year-two-02-carry");
      await caption("1 · Play it free in your browser");
      await sleep(1800);
      await caption("Carry your Year One save over");
      await run(`document.querySelector('.story-carry-option.primary').scrollIntoView({ block: 'center' })`);
      await sleep(2200);
      await me.tap(".story-carry-option.primary");
      await until(`document.querySelector('#story-text')?.textContent.length > 20`);
      await sleep(900);
      rec.pause();
      await readTo("company she kept");
      await sleep(900);
      rec.resume();
      rec.cue("step");
      await caption("Year One follows you in");
      await sleep(3600);
    });

    // 3. the same game: choices, and what each one leads to
    await scene("03-choices", async () => {
      await choose(0); // out of Knockturn Alley, into the bookshop
      await readTo("since June");
      await sleep(900);
      await rec.start("year-two-03-choices");
      await caption("It remembers where you left her");
      await sleep(2600);
      rec.pause();
      await skipToEnd();
      await until(CHOICES);
      await sleep(700);
      rec.resume();
      await caption("Pick what Harry does");
      await sleep(2200);
      // the second choice: the demo shows its answer under the next speaker's name, and here that is Ron, who is in it
      await me.tap("#story-choices button:nth-of-type(2)");
      await sleep(600);
      rec.cue("reply");
      await caption("Every choice gets an answer");
      await setAuto(true);
      await sleep(4200);
      await setAuto(false);
      rec.pause();
      // on, unseen, to the duelling club: the first choice each time, until its picture is up
      const DUEL = `(() => { const c = document.getElementById('story-cg'); return !c.classList.contains('off') && c.innerHTML.includes('/duelling-stage.'); })()`;
      let found = false;
      for (let beat = 0; beat < 20 && !found; beat++) {
        await choose(0);
        for (let i = 0; i < 14; i++) {
          if ((found = await run(DUEL)) || !(await visible("#story-next"))) break;
          await run(`document.getElementById('story-next').click()`);
          await sleep(300);
        }
      }
      if (!found) throw new Error("the duelling picture did not come: " + (await run(`document.getElementById('story-hud').textContent`)));
      await sleep(900);
      rec.resume();
      rec.cue("step");
      await caption("Your choices shape the year");
      await sleep(2600); // ends on the picture: Lockhart has no sprite, only a name plate
    });

    // 4. the app with a brain: the save comes over there too, and you can say anything
    await scene("04-brain", async () => {
      await me.load(app.url, { storyReadingSpeed: "520", storyAuto: "0" });
      await run(`document.getElementById('mode-story').click()`);
      await until(`document.querySelector('.story-card') !== null`);
      await pressStart("Malfoid: Year Two");
      await until(CARRY);
      const first = watch.mark();
      await run(`document.querySelector('.story-carry-option.primary').click()`);
      if (!(await watch.waitFor((m) => m.type === "story-delta", 90000, first))) throw new Error("no scene began");
      const opened = watch.mark();
      if (!(await watch.waitFor((m) => m.type === "story-state", 150000, opened))) throw new Error("no scene ended");
      await sleep(1500);
      await skipToEnd();
      await sleep(900);
      await rec.start("year-two-04-brain");
      await caption("2 · Or connect your own AI agent", TOP);
      await sleep(1900);
      await caption("Type anything. It improvises.", TOP);
      await run(`document.getElementById('story-input').focus()`);
      for (const ch of "I whisper from the cabinet: \"Psst. Did you miss our compartment, or just the food trolley?\"") {
        rec.cue("key");
        await browser.call("Input.insertText", { text: ch });
        await sleep(42);
      }
      await sleep(700);
      const since = watch.mark();
      rec.cue("send");
      await me.tap("#story-send");
      await sleep(500);
      rec.pause();
      if (!(await watch.waitFor((m) => m.type === "story-delta", 90000, since))) throw new Error("no answer began");
      const delta = watch.mark();
      if (!(await watch.waitFor((m) => m.type === "story-state", 150000, delta))) throw new Error("no answer ended");
      await sleep(600);
      await setAuto(true);
      rec.resume();
      rec.cue("reply");
      await sleep(10000);
      await setAuto(false);
      writeFileSync(join(outDir, "year-two-reply.txt"), await run(`document.getElementById('story-text').innerText`));
    });

    // 5. Work mode adds a scene to a copy of the story
    await scene("05-work", async () => {
      await me.load(app.url, { stageView: "behind" });
      await run(`document.getElementById('mode-work').click()`);
      await sleep(1500);
      await rec.start("year-two-05-work");
      await caption("3 · Work mode: add your own scenes", 270); // above the message box, which grows while typing
      await sleep(1200);
      await me.type("Add a new first scene to story.json: at the owl shop Draconia tells Harry that Hedwig looks underfed. Same outfit and background as the bookshop. Two choices lead on to Knockturn Alley. Use the Edit tool.", 48);
      const since = watch.mark();
      await me.send();
      rec.pause();
      // Several cards can wait at once, and the log scrolls as each arrives, so the button is pressed on the element
      // (a tap at a place on screen could land on another card's Deny). The first two edits are shown; the other
      // cards are answered while nothing is recorded.
      const events = () => watch.state.events.slice(since);
      const open = () => events().filter((e) => e.type === "permission" && !events().some((r) => r.type === "permission-resolved" && r.id === e.request.id));
      let ended = null;
      let cards = 0;
      for (const end = Date.now() + 480000; Date.now() < end && !ended; ) {
        if (open().length) {
          const edit = /^(Edit|Write|MultiEdit)$/.test(open()[0].request.tool);
          if (edit) cards++;
          const shown = edit && cards <= 2;
          await sleep(500);
          if (shown) {
            rec.resume();
            await run(`document.querySelector('.perm .allow').scrollIntoView({ block: 'center' })`);
            if (cards === 1) await caption("It asks before it changes anything");
            await sleep(cards === 1 ? 3200 : 1500);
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
      const denied = events().filter((e) => e.type === "permission-resolved" && e.decision === "deny").length;
      if (denied) throw new Error(`${denied} cards were denied`);
      if (ended !== "done" || !cards) throw new Error(`work ended ${ended} after ${cards} cards`);
      const story = JSON.parse(readFileSync(join(work, "story.json"), "utf8")); // a broken file throws, and the take is made again
      if (story.startBeat === "knockturn") throw new Error("the new scene is not the first one");
      const first = story.beats.find((b) => b.id === story.startBeat);
      if (!first?.cast?.some((c) => c.look === "draconia-robes")) throw new Error("the new scene does not have her in the bookshop's outfit");
      cpSync(join(work, "story.json"), kept);
      await run(`document.getElementById('log').scrollTop = 1e9`);
      await sleep(600);
      rec.resume();
      await caption("Your story, your scenes");
      await sleep(2600);
    }, { takes: 1 });

    // 6. the new scene, played
    await scene("06-yours", async () => {
      if (!existsSync(kept)) throw new Error("take 05-work first");
      const mine = join(stageDir, "app", "data", "stories", "my-year-two");
      cpSync(storyDir, mine, { recursive: true });
      cpSync(kept, join(mine, "story.json"));
      await me.load(app.url, { storyReadingSpeed: "520", storyAuto: "0" });
      await run(`document.getElementById('mode-story').click()`);
      await sleep(1000);
      await run(`document.getElementById('story-open-picker')?.click()`);
      await until(`[...document.querySelectorAll('.story-card')].some((c) => /My Year Two/.test(c.textContent))`);
      await pressStart("My Year Two");
      await until(CARRY);
      const since = watch.mark();
      await run(`document.querySelector('.story-carry-option.primary').click()`);
      if (!(await watch.waitFor((m) => m.type === "story-delta", 90000, since))) throw new Error("no scene began");
      const delta = watch.mark();
      const done = await watch.waitFor((m) => m.type === "story-state", 150000, delta);
      if (!done) throw new Error("no scene ended");
      // start just before the paragraph with the line the user asked for
      const paragraphs = done.state.turns.at(-1).text.split(/\n\s*\n/);
      const line = paragraphs.findIndex((p) => /underfed/i.test(p));
      if (line < 0) throw new Error("the scene does not have her line");
      await sleep(900);
      for (let i = 0; i < line - 1; i++) {
        await run(`document.getElementById('story-next').click()`);
        await sleep(400);
      }
      await sleep(500);
      await rec.start("year-two-06-yours");
      await caption("…and play what you just added");
      await setAuto(true);
      // until that line is typed out (its end, without the marks the page turns into bold and italics), then a moment to read it
      const end = paragraphs[line].replace(/[*"]/g, "").trim().slice(-14);
      await until(`document.getElementById('story-text').innerText.replace(/[*"]/g, '').includes(${JSON.stringify(end)})`, 20000);
      await sleep(1600);
      await setAuto(false);
    });

    // 7. the end card
    await scene("07-end", async () => {
      await browser.call("Page.navigate", { url: page("end.html", endBody()) });
      await sleep(1200);
      await rec.start("year-two-07-end");
      rec.cue("end");
      await run(`document.body.style.opacity = '0.999'`); // a repaint, so the screencast has a frame
      await sleep(2800); // a still page gives one frame, which plays about twice this long
    });
  } finally {
    writeFileSync(join(outDir, "year-two-server.log"), app.output());
    watch.close();
    browser.close();
    app.stop();
  }
}

/** The scenes joined, with the app's own generated backing track and effects at the noted moments. */
function cut() {
  const names = Object.keys(PLAN).filter((n) => existsSync(clipOf(n)));
  if (names.length !== Object.keys(PLAN).length) return console.log("not cut: scenes missing:", Object.keys(PLAN).filter((n) => !names.includes(n)).join(" "));
  const silent = join(outDir, "year-two-silent.mp4");
  const total = join_(names.map(clipOf), silent, { speeds: names.map((n) => PLAN[n]) });
  const duration = (file) => Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", file]).toString());
  const cues = [];
  let offset = 0;
  names.forEach((name, i) => {
    if (i > 0) cues.push({ t: offset, kind: "whoosh" });
    const file = join(outDir, `year-two-${name}.cues.json`);
    if (existsSync(file)) for (const c of JSON.parse(readFileSync(file, "utf8"))) cues.push({ ...c, t: offset + c.t / PLAN[name] });
    offset += duration(clipOf(name)) / PLAN[name];
  });
  const cueFile = join(outDir, "year-two-cues.json");
  const wav = join(outDir, "year-two-sound.wav");
  writeFileSync(cueFile, JSON.stringify({ duration: total, cues }));
  execFileSync("uv", ["run", "--with", "numpy", "python", join(APP, "trailer/audio.py"), cueFile, wav], { stdio: "inherit" });
  const final = join(outDir, "year-two-trailer.mp4");
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", silent, "-i", wav, "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final]);
  console.log("cut:", final, total.toFixed(1), "s");
}
process.exit(0);
