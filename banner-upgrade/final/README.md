# Stage C evidence — final banner switch

This folder is evidence only. It is not part of PR #3's diff.

- Branch: `motion/banner-upgrade`
- Tested head: `83d6c8b`
- PR: https://github.com/david-tarek/david-tarek/pull/3 (open, not merged)
- `main` at test time: `8b7be9b`
- Contact sheet: `STAGE_C_REVIEW_CONTACT_SHEET.png`

## What was tested

- Actual GitHub branch README at `https://github.com/david-tarek/david-tarek/blob/motion/banner-upgrade/README.md`
- Chromium 159.0.4402.55 (Microsoft Edge), Firefox 162.0, and WebKit 27.2 (Playwright builds)
- 24 page states: 3 engines × 2 viewports (1280 px desktop, 375 px mobile) × 2 themes (dark, light) × 2 motion modes (normal, reduced)
- Desktop: 861 px README column, banner 861 × 226
- Mobile: 309 px README column, banner 309 × 81.1 (81.12 in Firefox)

## Results

- Normal motion, dark and light: `currentSrc` = `banner.svg`; 7 running animations; captures 1.4 s apart differ in every engine and viewport.
- Reduced motion, dark and light: `currentSrc` = `banner-static.png`; 0 animations; captures 1.4 s apart are byte-identical in every engine and viewport.
- Layout shift measured 0 in all 24 page states; `scrollWidth` equalled the viewport; no horizontal overflow or clipping.
- Page background changed from `rgb(13, 17, 23)` in dark mode to `rgb(255, 255, 255)` in light mode; GitHub reported `data-color-mode="auto"`.
- Direct SVG pages reported 7 animations normally and 0 under reduced motion in all three engines.
- Firefox and WebKit were Playwright-driven. Playwright WebKit is not a real-iPhone test.

## Evidence files

- `STAGE_C_REVIEW_CONTACT_SHEET.png` — single-page review sheet
- `github/chromium/desktop-{dark,light}-page.png` — GitHub page context, desktop
- `github/chromium/mobile-{dark,light}-page.png` — GitHub page context, 375 px
- `github/{chromium,firefox,webkit}/desktop-{dark,light}{,-reduced}-{a,b}.png` — desktop A/B captures
- `github/{chromium,firefox,webkit}/mobile-{dark,light}{,-reduced}-{a,b}.png` — mobile A/B captures
- `text-detail-2x.png` — 2× crop of Foundations / OOP / Backend
- `cross-browser-results.json` — machine-readable results for all 24 states
- `pixel-results.json` — fidelity and sharpness metrics
- `final-qa.json` — final QA snapshot
- `account-verification.json` — account close-out
- `pr-render-results.json` — PR page rendering check
- `stats-audit.md` — stats-card decision

Raw evidence is on the evidence-only branch `qa/stagec-evidence` under
`banner-upgrade/final/`.
