#!/usr/bin/env bash
# Draw all queued Year Six pictures via gflow-cli (--model nano3, 30 s apart).
# Safe to re-run: draw.py skips any original already present and stops cleanly on exit 47 (daily limit) or exit 10 (bot check).
set -euo pipefail
cd "$(dirname "$0")"
python3 draw.py sheets.json
python3 draw.py backgrounds.json
python3 draw.py scenes.json
