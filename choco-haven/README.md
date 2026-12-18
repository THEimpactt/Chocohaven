# Choco Haven Bake Shop

A responsive Next.js storefront and full-catalogue interactive 3D experience built from the supplied Codex Master Brief and four WhatsApp screenshots.

## Current status

- **81 items across 11 categories**, with source wording, variants, legible prices, and the anomalous cake serial **26** preserved.
- Dark espresso/cream/gold storefront, search, category filters, product dialogs, size-aware WhatsApp enquiries, supplied-counter gallery, responsive navigation, and reduced-motion support.
- `/3d-menu` provides lazy-loaded procedural GLBs, rotation, zoom, reset, keyboard/touch controls, previous/next navigation, static posters, and a no-WebGL fallback.
- Static validation, TypeScript, production build, and browser test commands are included. See `docs/validation-report.json` and `.inspection/` for the latest results.
- **Final local production verification (2026-12-18):** build/TypeScript passed; **25/25 static checks**, **44/44 browser checks**, **0 violations across five axe scans**, and **0 npm vulnerabilities**. See `docs/release-status.md`.
- **Preview only was selected; nothing is publicly deployed and no live WhatsApp order has been sent.** The number and menu facts were confirmed in project conversation on 2026-12-18; actual delivery was not independently tested.
- **Visual owner acceptance is not granted.** All 81 models and all representative images remain pending. See `docs/model-review.md` and `docs/model-review.csv` for the itemized blockers.
- Previews without `NEXT_PUBLIC_SITE_URL` are intentionally **noindex** and have no production canonical/social URLs or sitemap entries.

## Run locally

Requirements: a Node.js version supported by Next.js 16, npm, and Python 3 for the asset/validation scripts. Python asset regeneration additionally uses NumPy, Trimesh, Pillow, and OpenCV.

```bash
npm ci
npm run dev
```

The development server listens on `0.0.0.0:3000`.

For a production-style local run:

```bash
npm run typecheck
npm run validate
npm run build
npm start
```

## Project map

- `src/data/menu.json` — centralized working menu and final asset mappings.
- `src/lib/menu.ts` — typed menu helpers, price formatting, WhatsApp links, and scroll restoration.
- `src/components/` — storefront, dialogs, gallery, ordering, and navigation.
- `src/components/three/` — WebGL detection, error boundary, disposable lazy GLTF viewer, and full 3D catalogue.
- `src/app/` — home, `/3d-menu`, metadata, structured data, robots, sitemap, not-found page, and global styling.
- `public/assets/originals/` — byte-for-byte supplied brief and screenshots.
- `public/models/` — 81 procedural GLBs and their manifest.
- `public/assets/renders/` — 81 final 1024×1024 model renders.
- `public/assets/optimized/` — 81 menu WebPs and 81 poster WebPs.
- `docs/` — source research, audits, provenance, model review, contact sheets, SEO/deployment notes, and validation.
- `scripts/` — reproducible menu, model, render, asset, review, validation, and browser-test tooling.

## Source and price rules

The three menu screenshots are the primary source for names, categories, variants, and prices. Display-case tags are secondary observations; they omit size/weight and are not silently treated as like-for-like matches.

For an exact item/size/weight/variant conflict, the required selection is the **highest clearly readable price**, recorded as `higher-price fallback — conflicting sources`. No exact same-size conflict has been established, so that label has not been fabricated. Lotus Cake remains Rs 1,000 / Rs 2,200 from the menu while the display observation reads Rs 1,000 / Rs 2,000; the conflict remains flagged for the owner.

`Rs` was confirmed in project conversation on 2026-12-18; display tags show `Rs.` while menu pages show bare numerals. Address, hours, pickup/delivery, lead times, custom-order policies, ingredients, allergens, serving counts, and social links are not invented. Current availability is still confirmed with the shop at order time.

See:

- `docs/business-and-menu-research.md`
- `docs/menu-source-audit.csv` — 125 rows
- `docs/asset-inventory.csv` — 179 rows
- `docs/image-generation-plan.csv`

## Rebuild data and assets

Run the full sequence after changing source menu data or model geometry:

```bash
python scripts/create_menu.py
python scripts/generate_models.py
node scripts/render-models.mjs
python scripts/finalize_assets.py
python scripts/review_models.py
python scripts/create_contact_sheets.py
python scripts/validate_project.py
```

`create_menu.py` writes the base menu and source audits. `finalize_assets.py` then restores the production image/poster mappings, optimized derivatives, coverage fields, and provenance inventory. **Do not run only `create_menu.py` and treat the result as deployment-ready**, because base generation intentionally precedes asset enrichment.

The model renderer uses Playwright/Chromium and Three.js. `RENDER_ONLY=id1,id2` can render a subset without overwriting the full render inventory; run the full renderer before finalization.

### AI-image reproducibility limitation

The finalization script does **not** call an AI image generator. Eight working representative AI JPEGs and two rejected outputs are preserved as inputs, with prompts, processing, mappings, and approval states logged. New AI photography requires the image tool and a fresh visual/owner review. Seventy-three items currently use procedural renders in the working catalogue; this is disclosed in the data and interface.

## Validation and browser tests

```bash
npm run typecheck
npm run validate
npm audit
npm run build
```

With the production server running in another terminal:

```bash
BASE_URL=http://127.0.0.1:3000 npm run test:browser
```

If Chromium is not installed for Playwright:

```bash
npx playwright install chromium
```

The browser suites cover desktop/mobile layouts, overflow, search/filtering, dialogs, Escape and keyboard controls, size-aware WhatsApp URLs, normal and reduced motion, lazy model loading, rapid model switching, all four scroll-return entry points, no-WebGL fallback, failed responses, console/page errors, and axe WCAG A/AA scans. Reports and screenshots are written to:

- `.inspection/browser-report.json`
- `.inspection/navigation-report.json`
- `.inspection/site-*.png`

These tests do not send a WhatsApp message and do not prove that the shop receives or confirms orders.

## Deployment and ordering

Set the real origin at build time only after the owner is ready for public indexing:

```bash
NEXT_PUBLIC_SITE_URL=https://your-actual-domain.tld npm run build
```

Then verify canonical links, Open Graph/Twitter images, `/robots.txt`, and `/sitemap.xml` on the deployed origin. Without that variable, the site remains noindex, robots disallow crawling, the sitemap is empty, and absolute production social/canonical URLs are omitted rather than pointing to localhost.

Ordering uses `https://wa.me/923091251133` with a prefilled enquiry. There is no fake checkout, payment, confirmation, or tracking. The number, currency, and menu facts were confirmed in project conversation on 2026-12-18; the owner should still test actual WhatsApp delivery and confirm order-time availability, actual designs, ingredients, totals, and ordering terms.

See `docs/seo-and-deployment.md` for the release checklist and `docs/model-review.md` for visual acceptance blockers.
