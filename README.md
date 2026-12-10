# House branding kit

The house style every website, app and X post starts from: one typeface per brand with the five free choices shown in their own type, paid typefaces, number setting for trading screens, five colour sets and their gradients, logo rules and mark types, free graphics sources and the one treatment every image gets, components, motion limits, banned patterns, copy rules, landing page rules, X post formats and social sizes. 27 slides.

## What's here

- `index.html` is every slide on one page. Open it in a browser, or turn on GitHub Pages for this repo (Settings, Pages, deploy from the `main` branch) to get a link.
- `project/` holds the deck's source: `deck.json` (slide order and fonts), `deck.css` (shared styles) and one HTML file per slide in `project/slides/`.
- `build.py` rebuilds `index.html` from `project/`. Run `python3 build.py` after changing a slide.

## Editing

The live, editable deck is the Claude Slides version. Edit there, then ask Claude to push the latest version here, and the source files and `index.html` get refreshed together.

The deck is set in Schibsted Grotesk, loaded from Google Fonts; the type specimen slide shows the other free typefaces as images in `assets/`. Offline, the page falls back to system fonts.
