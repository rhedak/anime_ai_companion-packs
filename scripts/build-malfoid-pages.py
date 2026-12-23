#!/usr/bin/env python3
"""Writes the Malfoid story pages into site/malfoid/ from stories-art/malfoid-pages/pages.json and the story folders.

    python3 scripts/build-malfoid-pages.py

The pages are committed. Their pictures are the loose story files every deploy puts into site/stories/ (scripts/stage-demo-stories.sh),
so nothing is copied; run that script first to look at the pages on this computer. A year gets its own page when it has "page".
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = SITE / "malfoid"
BASE = "https://rhedak.github.io/anime_ai_companion-packs"
APP = "https://rhedak.github.io/anime_ai_companion"
COMIC = "https://rhedak.github.io/malfoid-the-girl-who-yearned/"
INDEX = "https://malfoid-index.com/"
TITLE = "Malfoid: Interactive Visual Novel"
PITCH = "What if Malfoy were a girl? An unofficial fan story told over four school years. You are Harry, and you decide how it goes."


def play(story):
    return f"{APP}/demo/?story={story}"


def shell(*, depth, title, description, path, image, image_alt, body):
    up = "../" * depth
    e = escape
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{e(TITLE)}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{BASE}/{path}">
  <meta property="og:image" content="{BASE}/{image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{e(image_alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="{up}style.css">
  <script data-goatcounter="https://rhedak.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body>
<main>
{body}
<footer>
  <p>An unofficial, non-commercial fan story based on Harry Potter. Not affiliated with or endorsed by J.K. Rowling, Warner Bros.
  or Wizarding World. Taken down on request: <a href="mailto:rhedak00@yahoo.de">contact</a>.</p>
  <p>The pictures were made with image models. Draconia is the heroine of the fan webcomic <a href="{COMIC}"><i>Malfoid: The Girl who Yearned</i></a>.</p>
</footer>
</main>
<script src="{up}video.js" defer></script>
</body>
</html>
"""


def trailer(t, up):
    vid, name = t["youtube"], f"Trailer for {t['name']}"
    return (f'<figure class="video"><a href="https://youtube.com/watch?v={vid}" data-youtube="{vid}" data-title="{escape(name)}">'
            f'<img src="{up}media/{t["image"]}" width="540" height="960" alt="{escape(name)}">'
            f'<span class="go" aria-hidden="true">▶</span></a><figcaption>{escape(t["name"])}</figcaption></figure>')


def trailers(shown, up):
    if not shown:
        return ""
    frames = "".join(trailer(t, up) for t in shown)
    return (f'<h2>{"Trailers" if len(shown) > 1 else "Trailer"}</h2><div class="videos">{frames}</div>'
            '<p class="note">A video plays from YouTube, and nothing is loaded from there until you press it.</p>')


def landing(years, videos):
    cards = []
    for y in years:
        more = f'<a class="button quiet" href="{y["id"].removeprefix("malfoid-")}/">About and pictures</a>' if "page" in y else ""
        cards.append(f"""<article class="card">
  <img src="../play/{y['id']}/preview.jpg" width="1200" height="630" loading="lazy" alt="">
  <div>
    <h3>{escape(y['short'])}</h3>
    <p>{escape(y['card'])}</p>
    <p class="actions"><a class="button" href="{play(y['id'])}">Play {escape(y['short'])}</a>{more}</p>
  </div>
</article>""")
    body = f"""<header class="hero">
  <img src="media/banner.jpg" width="1200" height="630" alt="Harry and Draconia dancing at the Yule Ball">
  <h1>{escape(TITLE)}</h1>
  <p class="lead">{escape(PITCH)}</p>
  <p class="actions"><a class="button" href="{play(years[0]['id'])}">Start with Year One</a></p>
  <p class="note">Free, in your browser, by picking choices. Nothing to install.</p>
</header>
<h2>The four years</h2>
<div class="cards">{"".join(cards)}</div>
<h2>One story, carried forward</h2>
<p>Reach an ending and your save can go into the next year, in the same browser: what she remembers, how much she trusts you, and what
you did. Some scenes only appear that way. You can also start fresh at the start of any year.</p>
<h2>Three ways to play</h2>
<ul>
  <li><b>In the browser</b>: pick your choices. This is what the Play buttons open.</li>
  <li><b>With your own AI agent</b>: run the <a href="{APP}/getting-started.html">Anime AI Companion</a> app and answer in your own words.</li>
  <li><b>Add your own scenes</b>: in the app's Work mode an agent can extend a copy of a story.
  See <a href="{APP}/story-mode.html">Story mode</a>.</li>
</ul>
{trailers(videos, "")}
<h2>More Malfoid</h2>
<ul>
  <li><a href="{COMIC}">Malfoid: The Girl who Yearned</a>, the free webcomic Draconia comes from.</li>
  <li><a href="{INDEX}">The Malfoid Index</a>, a list of fanfics, comics, art and other works about her by many creators.</li>
</ul>"""
    return shell(depth=0, title=TITLE, description=PITCH, path="malfoid/", image="malfoid/media/banner.jpg",
                 image_alt="Harry and Draconia dancing at the Yule Ball", body=body)


def figure(story, folder, name, label, carried=False):
    src = f"../../stories/{story}/{folder}/{name}.webp"
    w, h = (1600, 1200) if folder == "scenes" else (1050, 1400)
    link = f'<a href="{src}"><img src="{src}" width="{w}" height="{h}" loading="lazy" alt="{escape(label)}">'
    return link + ('<span class="tag">Carried save only</span></a>' if carried else "</a>")


def year_page(y, videos):
    sid, page = y["id"], y["page"]
    folder = ROOT / "stories-src" / sid
    scenes = sorted(p.stem for p in (folder / "scenes").glob("*.webp"))
    endings = sorted(p.stem for p in (folder / "endings").glob("*.webp"))
    missing = [n for n in page["open"] if n not in scenes]
    if missing:
        raise SystemExit(f"{sid}: no such scene: {', '.join(missing)}")
    hidden = [n for n in scenes if n not in page["open"]]
    carried = set(page.get("carried", []))
    wrong = [c for c in carried if not (folder / f"{c}.webp").is_file()]
    if wrong:
        raise SystemExit(f"{sid}: no such picture: {', '.join(wrong)}")
    label = lambda n: n.replace("-", " ").capitalize()
    shown = "".join(figure(sid, "scenes", n, label(n)) for n in page["open"])
    spoiled = "".join(figure(sid, "scenes", n, label(n), f"scenes/{n}" in carried) for n in hidden)
    ends = "".join(figure(sid, "endings", n, "Ending: " + label(n), f"endings/{n}" in carried) for n in endings)
    body = f"""<p class="crumb"><a href="../">← {escape(TITLE)}</a></p>
<header class="hero">
  <img src="../../play/{sid}/preview.jpg" width="1200" height="630" alt="">
  <h1>Malfoid: {escape(y['short'])}</h1>
  <p class="note">Follows <i>{escape(y['book'])}</i> · {len(endings)} endings</p>
  <p class="actions"><a class="button" href="{play(sid)}">Play {escape(y['short'])}</a></p>
</header>
{"".join(f"<p>{escape(t)}</p>" for t in page['description'])}
<h2>Choices that matter</h2>
<ul>{"".join(f"<li>{escape(t)}</li>" for t in page['choices'])}</ul>
{trailers([t for t in videos if sid in t["years"]], "../")}
<h2>Scenes</h2>
<div class="gallery">{shown}</div>
<details>
  <summary>Show spoilers: {len(hidden)} more scenes</summary>
  <div class="gallery">{spoiled}</div>
</details>
<details>
  <summary>Show spoilers: the {len(endings)} endings</summary>
  <div class="gallery endings">{ends}</div>
</details>
<p class="actions"><a class="button" href="{play(sid)}">Play {escape(y['short'])}</a></p>"""
    short = sid.removeprefix("malfoid-")
    return shell(depth=1, title=f"Malfoid: {y['short']}", description=y["card"], path=f"malfoid/{short}/",
                 image=f"play/{sid}/preview.jpg", image_alt=f"A scene from Malfoid: {y['short']}", body=body)


def main():
    data = json.loads((ROOT / "stories-art/malfoid-pages/pages.json").read_text())
    years, videos = data["years"], data["trailers"]
    (OUT / "index.html").write_text(landing(years, videos))
    for y in years:
        if "page" in y:
            d = OUT / y["id"].removeprefix("malfoid-")
            d.mkdir(exist_ok=True)
            (d / "index.html").write_text(year_page(y, videos))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
