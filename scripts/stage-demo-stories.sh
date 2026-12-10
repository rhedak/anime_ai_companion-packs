#!/usr/bin/env bash
# Puts the loose files of every story site/stories.json lists into site/stories/<id>/, with a files.json that names them, for the browser demo of
# anime_ai_companion (a page cannot fetch a Release asset: no CORS headers). Needs nothing but this repository. Nothing here is committed: it goes
# into the Pages artifact, and every deploy needs all of it, because a deploy replaces the whole site (the pack workflows run it too).
set -euo pipefail
[ -f site/stories.json ] || { echo "No site/stories.json yet: no stories on the site."; exit 0; }
for id in $(node -p "JSON.parse(require('fs').readFileSync('site/stories.json','utf8')).stories.map((s) => s.id).join(' ')"); do
  if [ ! -d "stories-src/$id" ]; then
    echo "No stories-src/$id on this commit: $id has no files on the site." >&2
    continue
  fi
  rm -rf "site/stories/$id"
  mkdir -p "site/stories/$id"
  (cd "stories-src/$id" && find . -type f ! -name '.*' | sed 's|^\./||' | LC_ALL=C sort) > "/tmp/story-files-$id.txt"
  while IFS= read -r f; do
    mkdir -p "site/stories/$id/$(dirname "$f")"
    cp "stories-src/$id/$f" "site/stories/$id/$f"
  done < "/tmp/story-files-$id.txt"
  node -e 'const fs=require("fs"); const names=fs.readFileSync(process.argv[1],"utf8").split("\n").filter(Boolean); fs.writeFileSync(process.argv[2], JSON.stringify(names)+"\n");' "/tmp/story-files-$id.txt" "site/stories/$id/files.json"
done
du -sh site/stories 2>/dev/null || true
