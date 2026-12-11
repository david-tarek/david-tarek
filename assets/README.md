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
| `banner.gif` | 1200 × 315 | Animated profile banner; 18 frames at 600 ms each (10.8 s loop) |
| `banner-static.png` | 1200 × 315 | Static alternative linked directly below the banner |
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
- GitHub does not support animation inside SVG, so the banner is a GIF.
- The static PNG is linked visibly below the animated banner. The README never relies on motion to convey information.
- No claim is made that the GIF respects `prefers-reduced-motion`.
- Project cards, repository headers, icons, and the learning path are static SVG.

## Social previews

GitHub has no API for uploading social preview images. The four PNGs in `social/` are exact 1280 × 640 exports intended for manual upload in each repository's settings.

## Regeneration rules

1. Reuse the tokens above. Do not introduce new hues.
2. Keep SVGs self-contained: no scripts, no `foreignObject`, no external images, no external fonts, and no `href` to remote resources.
3. Keep every SVG under 100 KB and every text element at an effective size of at least 13 px at GitHub's content width.
4. Export raster assets at the exact dimensions in the inventory. Do not upscale a smaller export.
5. Check the rendered result in GitHub's dark and light themes before committing.
6. Give every image descriptive alt text that repeats the essential information.

`banner.gif` and `banner-static.png` are exported from the same banner layout. The SVG cards and headers remain the editable sources for the static artwork.
