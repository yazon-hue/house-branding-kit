# House branding kit

The house style every website, app and X post starts from: typefaces and their jobs, free and paid font pairings with each free pairing shown in its own type, number setting for trading screens, five colour sets and their gradients, logo rules and mark types, components, motion limits, banned patterns, copy rules, landing page rules, X post formats and social sizes. 26 slides.

## What's here

- `index.html` is every slide on one page. Open it in a browser, or turn on GitHub Pages for this repo (Settings, Pages, deploy from the `main` branch) to get a link.
- `project/` holds the deck's source: `deck.json` (slide order and fonts), `deck.css` (shared styles) and one HTML file per slide in `project/slides/`.
- `build.py` rebuilds `index.html` from `project/`. Run `python3 build.py` after changing a slide.

## Editing

The live, editable deck is the Claude Slides version. Edit there, then ask Claude to push the latest version here, and the source files and `index.html` get refreshed together.

Fonts load from Google Fonts: Instrument Serif, Inter Tight, IBM Plex Mono and Shippori Mincho. Offline, the page falls back to system fonts.
