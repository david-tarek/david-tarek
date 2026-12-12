# Brand assets

This folder contains the visual system used by the profile README and the three featured repositories. The assets are hand-authored SVG or exact-size exports from the same source. They are not a template and do not depend on external fonts, scripts, or images.

## Palette

| Token | Hex | Role |
| --- | --- | --- |
| Ink | `#0B1020` | Page, banner, and card background |
| Surface | `#151B2B` | Cards, panels, inset areas |
| Cyan | `#22D3EE` | Primary accent, links, active markers |
| Violet | `#8B5CF6` | Secondary accent, gradients, cohort markers |
| Paper | `#F8FAFC` | Primary text on dark surfaces |
| Slate | `#94A3B8` | Secondary text, metadata, captions |

Additional tints are derived only through opacity. The cyan-to-violet gradient is used sparingly: a thin top rule, a small label, or one highlight per asset.

## Typography

- Sans stack: `Segoe UI`, `Inter`, `-apple-system`, `BlinkMacSystemFont`, `Arial`, sans-serif.
- Mono stack: `ui-monospace`, `SFMono-Regular`, `Consolas`, `Liberation Mono`, monospace.
- No external font files and no CSS `@import`. Text is placed with explicit SVG coordinates.
- Sentence-case headings in Markdown. Small uppercase mono labels appear only inside SVG assets.

## Asset inventory

| Asset | Dimensions | Intended use |
| --- | ---: | --- |
| `banner.gif` | 1200 × 315 | Animated rollback banner; 18 frames at 600 ms each (10.8 s loop); not referenced by the README |
| `banner.svg` | 1200 × 315 | Active README banner; CSS-only motion, complete static base, and reduced-motion path |
| `banner-static.png` | 1200 × 315 | Reduced-motion README source and linked static alternative; regenerated from the final SVG base |
| `card-college.svg` | 1200 × 340 | Featured work card for `college-programming-sheets` |
| `card-problem-solving.svg` | 1200 × 340 | Featured work card for `cpp-problem-solving` |
| `card-mini-projects.svg` | 1200 × 340 | Featured work card for `cpp-mini-projects` |
| `learning-path.svg` | 1200 × 320 | Static learning-path diagram |
| `icons/github.svg` | 64 × 64 | GitHub link icon |
| `icons/linkedin.svg` | 64 × 64 | LinkedIn link icon |
| `social/profile.png` | 1280 × 640 | Profile social preview (manual upload) |
| `social/college-programming-sheets.png` | 1280 × 640 | Repository social preview (manual upload) |
| `social/cpp-problem-solving.png` | 1280 × 640 | Repository social preview (manual upload) |
| `social/cpp-mini-projects.png` | 1280 × 640 | Repository social preview (manual upload) |

The repository headers live next to the repositories they belong to:

- `college-programming-sheets/assets/header.svg` — 1200 × 280
- `cpp-problem-solving/assets/header.svg` — 1200 × 280
- `cpp-mini-projects/assets/header.svg` — 1200 × 280

## Motion

- The profile banner is the only animated asset. Its 10.8-second loop is deliberately slow and seamless.
- The README uses a `<picture>` block: `banner.svg` for normal motion and `banner-static.png` when `(prefers-reduced-motion: reduce)` matches. The visible static-PNG link below the banner remains.
- `banner.gif` is retained untouched as the rollback banner and motion reference. It is not loaded by the README, so reduced-motion users do not download a GIF that ignores the preference.
- The SVG keeps the same 1200 × 315 composition and 10.8-second loop. It renders seven CSS animations: one background shimmer, four low-opacity symbol drifts, one top-rule sweep, and one rule-glow fade. No JavaScript, SMIL, `foreignObject`, or external resources are used. Its static base is complete before animation starts.
- Reduced motion is handled by the `<picture>` source because SVG-as-image documents do not consistently inherit the page preference. The SVG also gates all motion behind `@media (prefers-reduced-motion: no-preference)`, so a direct open is static under reduced motion.
- Mobile legibility: the three learning-path labels were raised from 18 px to 28 px on the 1200 px artboard, and the numeric `01`/`02`/`03` labels and `NOW`/`NEXT` badges were removed. The main title (64 px) and subtitle (20 px) are unchanged. A local 343 px content-width check renders the labels at about 8 px instead of 5.1 px; GitHub's 375 px viewport produced a 309 px banner, where the labels are about 7.2 px. The right column remains uncrowded on desktop.
- Branch README verification: Chromium 159, Firefox 162, and WebKit 27.2 each selected `banner.svg` in normal mode and `banner-static.png` under reduced motion. Normal captures differed after 1.4 s; reduced captures were byte-identical. Direct SVG pages reported seven animations normally and zero under reduced motion. No clipping, horizontal overflow, or layout shift was measured. Firefox and WebKit were Playwright-driven; Playwright WebKit is not a real-iPhone test.
- Project cards, repository headers, icons, and the learning path are static SVG.

### Banner facts

| Asset | Bytes | Dimensions | Motion |
| --- | ---: | ---: | --- |
| `banner.gif` | 1,192,266 | 1200 × 315 | 18 frames, 600 ms each, 10.8 s loop (rollback) |
| `banner.svg` | 7,491 | 1200 × 315 | 7 CSS animations, 10.8 s loop |
| `banner-static.png` | 227,394 | 1200 × 315 | Static |

The SVG is about 159× smaller than the GIF. The PNG is regenerated from the final SVG base, so the static and reduced-motion renderings match the vector base. The only intentional composition difference from the GIF is the learning-path label treatment described above.

## Social previews

GitHub has no API for uploading social preview images. The four PNGs in `social/` are exact 1280 × 640 exports intended for manual upload in each repository's settings.

## Regeneration rules

1. Reuse the tokens above. Do not introduce new hues.
2. Keep SVGs self-contained: no scripts, no `foreignObject`, no external images, no external fonts, and no `href` to remote resources.
3. Keep every SVG under 100 KB. Size text for the 1200 px artboard so it stays at least 13 px effective at GitHub's roughly 861 px desktop content width. Mobile scales the whole banner; keep primary labels legible at 343 px.
4. Export raster assets at the exact dimensions in the inventory. Do not upscale a smaller export.
5. Gate non-essential motion behind `@media (prefers-reduced-motion: no-preference)` and provide a static `<picture>` fallback when an animated SVG is used as an image.
6. Check the rendered result in GitHub's dark and light themes before committing.
7. Give every image descriptive alt text that repeats the essential information.

`banner.svg` is the active README banner. `banner.gif` is the untouched rollback, and `banner-static.png` is regenerated from the final SVG base and serves both the reduced-motion source and the visible static link. The cards, headers, icons, and learning path remain static SVG.
