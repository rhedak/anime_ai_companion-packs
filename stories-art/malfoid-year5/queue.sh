#!/bin/sh
# Everything that can be drawn before the owner has approved the new sheets: the six sheets, then every background,
# scene and ending that uses none of them. Pictures already in originals/ are skipped, so it is safe to run again.
# It stops with draw.py's exit code: 2 the usage limit, 3 the bot check, 1 another failure.
set -e
cd "$(dirname "$0")"
python3 draw.py sheets.json
# shellcheck disable=SC2046
python3 draw.py scenes.json $(python3 -c "import json; print(*[j['name'] for j in json.load(open('scenes.json')) if not any('/sheet-' in r or r.startswith('sheet-') for r in j['refs'])])")
