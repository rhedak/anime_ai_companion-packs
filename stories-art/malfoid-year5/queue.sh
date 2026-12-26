#!/bin/sh
# Everything that can be drawn while some of the new sheets still wait for the owner's approval: the six sheets, then every background,
# scene and ending that uses no sheet still waiting. Pictures already in originals/ are skipped, so it is safe to run again.
# It stops with draw.py's exit code: 2 the usage limit, 3 the bot check, 1 another failure.
set -e
cd "$(dirname "$0")"
python3 draw.py sheets.json
# Sheets the owner has approved, space separated: pictures that use only these are drawn too.
APPROVED="sheet-umbridge sheet-luna sheet-kreacher sheet-ginny-14 sheet-neville-15 sheet-sirius-home"
# shellcheck disable=SC2046
python3 draw.py scenes.json $(APPROVED="$APPROVED" python3 -c "
import json, os
ok = set(os.environ['APPROVED'].split())
print(*[j['name'] for j in json.load(open('scenes.json'))
        if all(os.path.splitext(os.path.basename(r))[0] in ok for r in j['refs'] if os.path.basename(r).startswith('sheet-'))])")
