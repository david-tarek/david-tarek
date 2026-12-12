# Stage C evidence — final banner switch

This folder is evidence only. It is not part of PR #3's diff.

- Branch: `motion/banner-upgrade`
- Tested head: `83d6c8b`
- PR: https://github.com/david-tarek/david-tarek/pull/3 (open, not merged)
- `main` at test time: `8b7be9b`
- Contact sheet: `STAGE_C_REVIEW_CONTACT_SHEET.png`

## What was tested

- Actual GitHub branch README at `https://github.com/david-tarek/david-tarek/blob/motion/banner-upgrade/README.md`
- Chromium 159.0.4402.55 (Microsoft Edge), Firefox 162.0, WebKit 27.2 (Playwright builds)
- Desktop 1280 px viewport: 861 px README column, banner 861 × 226
- Mobile 375 px viewport: 309 px README column, banner 309 × 81.1
- Dark and light page themes, normal and reduced motion

## Results

- Normal motion: `currentSrc` = `banner.svg`; 7 running animations; captures 1.4 s apart differ in all three engines.
- Reduced motion: `currentSrc` = `banner-static.png`; 0 animations; captures 1.4 s apart are byte-identical.
- Layout shift measured 0 at every tested page; no horizontal overflow; no clipping.
- Firefox and WebKit were Playwright-driven. Playwright WebKit is not a real-iPhone test.
- Full machine-readable results: `cross-browser-results.json`.
- Final pixel/fidelity metrics: `pixel-results.json`.
- Account close-out: `account-verification.json`.
- Stats-card decision: `stats-audit.md`.

## Evidence images

- `github/chromium/desktop-{dark,light}-page.png` — GitHub page context, dark/light
- `github/chromium/mobile-{dark,light}-page.png` — GitHub page context, 375 px dark/light
- `github/chromium/desktop-dark-a.png`, `...-b.png` — normal-motion pair
- `github/chromium/desktop-dark-reduced-a.png`, `...-b.png` — reduced-motion pair
- `github/chromium/mobile-dark-a.png`, `...-b.png` — normal mobile pair
- `github/chromium/mobile-dark-reduced-a.png`, `...-b.png` — reduced mobile pair
- `github/firefox/` and `github/webkit/` — equivalent captures
- `text-detail-2x.png` — 2× crop of Foundations / OOP / Backend
