# Source art for the stories in `stories-src/`

What each story's pictures are made from, so they can be made again. Nothing here is part of a story download or
the site: only `stories-src/<id>/` is.

`<id>/art.json` says which sheets, paintings and pictures give which story files. The scripts that read it are the
`make-story-art` skill in the `anime_ai_companion` repository (`.claude/skills/make-story-art/`). They expect the
webcomic repository beside this one.

- `masks/` the cut-out masks (Apple's segmentation; redrawn masks can differ with the macOS version)
- `face-edits/` the expression edits (FLUX.2 klein 4B), after any alignment
- `originals/` pictures from Gemini at full size
- `prompts.md`, `outline.md` what was asked for, and the story's plan

The terms of each story's `NOTICE.md` apply to these files too.
