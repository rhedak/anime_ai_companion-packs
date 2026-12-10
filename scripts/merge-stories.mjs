import { readFile, writeFile } from "node:fs/promises";

// Puts one story's entry (the document `story-archive-cli.ts index` prints) into site/stories.json, replacing an older entry of the same id.
const [indexPath, entryPath] = process.argv.slice(2);
if (!indexPath || !entryPath) {
  console.error("usage: node scripts/merge-stories.mjs <site/stories.json> <entry-document.json>");
  process.exit(1);
}
let index = { format: 1, stories: [] };
try {
  index = JSON.parse(await readFile(indexPath, "utf8"));
} catch (err) {
  if (err.code !== "ENOENT") throw err;
}
const incoming = JSON.parse(await readFile(entryPath, "utf8"));
if (index?.format !== 1 || !Array.isArray(index.stories)) {
  console.error("site/stories.json must be an object with format 1 and a stories array.");
  process.exit(1);
}
if (incoming?.format !== 1 || !Array.isArray(incoming.stories) || incoming.stories.length !== 1 || typeof incoming.stories[0]?.id !== "string") {
  console.error("The entry document must be { format: 1, stories: [ one story ] }.");
  process.exit(1);
}
const entry = incoming.stories[0];
const stories = index.stories.filter((s) => s && s.id !== entry.id);
stories.push(entry);
stories.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
await writeFile(indexPath, `${JSON.stringify({ format: 1, stories }, null, 2)}\n`);
console.log(`story list has ${stories.length} stor${stories.length === 1 ? "y" : "ies"} (${entry.id} version ${entry.version}).`);
