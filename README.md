# RoboCodex — Robotics Encyclopedia Cards

An installable PWA that presents real robots and robotics tech as collectible holographic cards.
Vite + React + TypeScript, plain CSS, `vite-plugin-pwa` (offline after first load). No runtime network calls; every image and font is bundled.

```bash
npm install
npm run dev        # local dev
npm run build      # type-check + production build into dist/ (also generates the service worker)
npm run preview    # serve dist/ on :4173
```

## Adding a card

All content lives in **`src/data/robots.json`** (an array). Add an object:

```jsonc
{
  "id": "my-robot",                // unique, used in the URL hash (#my-robot)
  "name": "My Robot",
  "shortName": "Robot",            // optional, shorter name for the compact grid card
  "maker": "Maker Inc.",
  "country": "United States", "flag": "🇺🇸",
  // "region": "England",         // optional sub-national tag (England / Scotland); shows up in the Country filter
 
  "year": 2024,
  "categories": ["humanoid"],      // humanoid | quadruped | industrial | space | surgical | drone | research | consumer | agricultural | mobility | polar | marine | medical | service | dimensions
  "tier": "Epic",                  // Common | Rare | Epic | Legendary | Mythic (flair / holo level)
  "tagline": "One-line hook",
  "description": "Two sentences.",
  "stats": [{ "label": "Height", "value": "1.5 m", "note": "optional qualifier" }],   // only verified specs; leave out what you can't source
  "facts": ["Notable fact."],
  "image": { "type": "photo", "src": "art/my-robot.webp", "position": "50% 40%", "studio": false,
             "credit": { "title": "File.jpg", "author": "…", "license": "CC BY 4.0", "licenseUrl": "…", "source": "https://commons.wikimedia.org/wiki/File:…" } },
  // or a stylized fallback with no photo:  "image": { "type": "art", "kind": "humanoid" | "arm" | "implement" | "pod" | "rover" | "sub" | "hand", "hue": 200 },
  "sources": [{ "label": "Wikipedia", "url": "https://…" }]
}
```

Put the image in `public/art/` (WebP, ≤1000px). Set `"studio": true` for photos with a white background (they get a light studio backdrop).
Category names/icons are in `src/types.ts`. The grid/filters adapt automatically to whatever is in the JSON.

## v5 (v1.4.0) — what's new

- **117 cards**: 111 real + 6 clearly-labelled **Fiction / Legends** (Transformers: Optimus Prime, Bumblebee, Starscream, Soundwave, Megatron, Ratchet). Fiction cards use tier `Legend`, `fictional: true`, a "FICTIONAL" status stat, and original stylized art (no official artwork, logos or insignia).
- New categories: **Internet & software bots**, **Nano robots** (each nano card states lab / experimental / clinical status), **Fiction / Legends**; many more humanoids (historic + modern) and drones & defense systems.
- **High roller / Priciest**: cards with `costUsd >= 1,000,000` get a ribbon, a Cost stat and the "High roller" chip; the sort menu has "Priciest first".
- **3D spin** in card detail: drag/flick to spin with momentum (real front/back faces, settles face-forward), "Side by side" toggle, Flip button kept. Built for iOS Safari / WebKit (independent faces, `-webkit-` prefixes, opacity fallback). Honors `prefers-reduced-motion`; animation pauses when the tab is hidden. Code: `src/useSpin.ts`.
- New data fields: `costUsd` (number), `costNote`, `fictional` (bool). Art kinds for generated silhouettes live in `src/components/RobotArt.tsx`.
- Data for the new cards lives in `research/more_hum_def.py`, `research/more_soft_nano.py`, `research/more_fiction.py` and is merged by `research/build_data.py`.
- Verified-facts policy: unknown values are left blank rather than guessed; no hotlinked images; projections and estimates are labelled as such.
- PWA cache id: `robocodex-v5`.

## Dimensions card (live 4D tesseract)

`id: "tesseract"` has `special: "dimensions"`, so its detail view renders a WebGL canvas (`src/tesseract/`) instead of a photo. Real 4D math (float64 4×4 rotation matrix, six rotation planes, 4D→3D→2D perspective) is in `math4d.ts`, the shapes (tesseract, 16-cell, 24-cell) in `polytopes.ts`, and raw-WebGL rendering in `TesseractCanvas.tsx`. Cards may also carry optional `sections: [{title, body}]` (plain-language blocks shown before Facts).

## Content pipeline (optional)

`research/build_data.py` is the authoring script that generated `robots.json` (stats were checked against NASA, manufacturer pages and Wikipedia); `research/imgs.py` and `research/imgs2.py` (appends; used with `research/batch3-images.json`) download the Wikimedia Commons / NASA images and record their licenses.
`scripts/make-icons.mjs` regenerates the PWA icons.

## Image & data credits

Photo credits, authors and licenses are shown on each card's detail view and stored in `robots.json`.

## Bundled images

Card photos, PWA icons and UI screenshots live in `scripts/bundled-binaries.json` and `scripts/bundled-binaries-2.json` (base64, split to keep each file small) so they can be committed as text. `npm run dev`, `npm run build`, or `npm run restore-art` writes them into `public/art/`, `public/icons/`, `public/apple-touch-icon.png`, and `docs/screenshots/`.
