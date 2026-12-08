#!/usr/bin/env python3
"""Build index.html: every slide from project/ on one static page.

Run after pulling new slide files:  python3 build.py
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
deck = json.loads((ROOT / "project/deck.json").read_text(encoding="utf-8"))
css = (ROOT / "project/deck.css").read_text(encoding="utf-8")

fonts = "\n".join(
    f'<link rel="stylesheet" href="{html.escape(face["href"])}">'
    for face in deck.get("faces", {}).values()
    if face.get("href", "").startswith("https://fonts.googleapis.com/")
)

slides = []
for n, sid in enumerate(deck["order"], 1):
    src = (ROOT / f"project/slides/{sid}.html").read_text(encoding="utf-8")
    src = re.sub(r"<aside>.*?</aside>", "", src, flags=re.S)  # speaker notes stay out
    src = re.sub(r'src="/_blob/([0-9a-f]+)"', r'src="assets/\1.png"', src)  # deck images saved in assets/
    slides.append(f'<div class="frame" id="s{n}"><div class="stage">{src}</div></div>')

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(deck.get("title", "Deck"))}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
{fonts}
<style>
html, body {{ margin: 0; background: #0d0f1a; }}
.frame {{ width: 100%; max-width: 1600px; margin: 0 auto 24px; aspect-ratio: 16 / 9; overflow: hidden; position: relative; container-type: inline-size; }}
.stage {{ width: 1920px; height: 1080px; transform-origin: 0 0; transform: scale(calc(100cqw / 1920px)); position: absolute; top: 0; left: 0; }}
.stage > section {{ width: 1920px; height: 1080px; box-sizing: border-box; position: relative; }}
h1, h2, h3, p {{ margin-top: 0; }}
{css}
</style>
<script>
// Fallback scaling for browsers without container-query units in transforms
function fit() {{
  document.querySelectorAll('.frame').forEach(f => {{
    f.querySelector('.stage').style.transform = 'scale(' + (f.clientWidth / 1920) + ')';
  }});
}}
addEventListener('resize', fit); addEventListener('DOMContentLoaded', fit);
</script>
</head>
<body>
{chr(10).join(slides)}
</body>
</html>
"""
(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"index.html built with {len(slides)} slides")
