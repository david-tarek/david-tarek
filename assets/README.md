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
| `banner.gif` | 1200 × 315 | Live animated profile banner; 18 frames at 600 ms each (10.8 s loop) |
| `banner.svg` | 1200 × 315 | CSS-only animated banner candidate; static-complete base and reduced-motion fallback |
| `banner-static.png` | 1200 × 315 | Static alternative linked directly below the banner; reduced-motion source for the SVG switch |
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
- The live README uses `banner.gif`. The candidate `banner.svg` keeps the same 1200 × 315 composition and the same 10.8-second loop, but renders as vector artwork with CSS-only motion.
- GitHub serves the committed SVG as `image/svg+xml` and runs its CSS animations. Branch verification found seven running animations, and the README image resolved to the SVG source.
- The SVG uses no JavaScript, SMIL, `foreignObject`, or external resources. Its static base is complete before any animation runs.
- Reduced motion is handled twice: the SVG's CSS is gated by `@media (prefers-reduced-motion: no-preference)`, and the proposed README block uses a `<picture>` source that selects `banner-static.png` when `(prefers-reduced-motion: reduce)` matches. The `<picture>` source is the reliable GitHub path because SVG-as-image documents do not consistently inherit the page preference.
- Browser verification on the candidate: normal mode loaded `banner.svg` and frames differed after 2.2 s; reduced mode loaded `banner-static.png` and frames were byte-identical.
- The GIF cannot respond to `prefers-reduced-motion`. The static PNG is linked visibly below the banner, so the README never relies on motion to convey information.
- Project cards, repository headers, icons, and the learning path are static SVG.

### Banner facts

| Asset | Bytes | Dimensions | Motion |
| --- | ---: | ---: | --- |
| `banner.gif` | 1,192,266 | 1200 × 315 | 18 frames, 600 ms each, 10.8 s loop |
| `banner.svg` | 8,728 | 1200 × 315 | 7 CSS animations, 10.8 s loop |
| `banner-static.png` | 334,548 | 1200 × 315 | Static |

The SVG is about 137× smaller than the GIF. The static PNG is served only when the reduced-motion source is selected; the SVG remains the moving source.

## Social previews

GitHub has no API for uploading social preview images. The four PNGs in `social/` are exact 1280 × 640 exports intended for manual upload in each repository's settings.

## Regeneration rules

1. Reuse the tokens above. Do not introduce new hues.
2. Keep SVGs self-contained: no scripts, no `foreignObject`, no external images, no external fonts, and no `href` to remote resources.
3. Keep every SVG under 100 KB and every text element at an effective size of at least 13 px at GitHub's content width.
4. Export raster assets at the exact dimensions in the inventory. Do not upscale a smaller export.
5. Gate non-essential motion behind `@media (prefers-reduced-motion: no-preference)` and provide a static `<picture>` fallback when an animated SVG is used as an image.
6. Check the rendered result in GitHub's dark and light themes before committing.
7. Give every image descriptive alt text that repeats the essential information.

`banner.gif`, `banner.svg`, and `banner-static.png` share the same banner layout. The GIF and static PNG are raster exports; the SVG is the editable vector source. The cards, headers, icons, and learning path remain static SVG.
