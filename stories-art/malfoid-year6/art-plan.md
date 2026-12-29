# Malfoid: Year Six — Art Plan

## Completed (offline / reused)
- **Sprites reused from Year Five:** `draconia`, `ron`, `hermione`, `ginny`, `neville`, `cho`, `luna`, `dumbledore`, `snape`, `mcgonagall`, `hagrid`, `lucius`, `bellatrix`, `cedric`, `kreacher`, plus `protagonist.webp`.
- **New sprite built from webcomic:** `narcissa` (`neutral.webp`, `sad.webp` via local FLUX.2 klein 4B; wired into `malkins`).
- **Backgrounds built from webcomic:** `potions-dungeon.webp` (`ch17_potions_master.png`), nighttime `privet-drive.webp` (`privet_drive_night_front_of_4.png`).
- **Backgrounds reused from Years 1–5:** `malkins`, `knockturn`, `train`, `great-hall`, `defence-classroom`, `office`, `corridor`, `common-room`, `requirement`, `hogsmeade`, `pitch`, `library`, `girls-bathroom`, `hospital-wing`, `woods`, `lake`, `astronomy-tower`.
- **Ending reused from Year Two:** `endings/expelled.webp`.

## Queued for `gflow-cli` (`--model nano3`, 30 s apart)
Run in order once the Nano Banana 3 quota resets (`gflow data usage`):

1. **Character sheet (`sheets.json`, 1 draw):**
   ```bash
   python3 draw.py sheets.json sheet-slughorn
   ```
   Then fit, mask, cut, run local FLUX.2 klein expressions (`happy`, `sad`), compose, clean edges, and add `slughorn` to `potions`/`party`/`felix` casts.

2. **Remaining backgrounds (`backgrounds.json`, 3 draws):**
   ```bash
   python3 draw.py backgrounds.json
   ```
   Draws `bg-burrow`, `bg-cave`, and `bg-grounds-night` (`16:9`), then build with `story_art.py art.json places burrow cave grounds-night` and wire `bg` keys (`burrow`, `cave`, and `grounds-night` for `chase`/`chase_alone`) in `story.json`.

3. **Scene & ending illustrations (`scenes.json`, 31 draws: 24 scenes `4:3` + 7 endings `3:4`):**
   ```bash
   python3 draw.py scenes.json
   ```
   Inspect every generated image at full size, fix any local defects with `fix_region.py`, register them in `art.json`, run `story_art.py art.json places`, and wire `art` + `[picture ...]` tags into `story.json`.
