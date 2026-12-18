# Release status — 2026-12-18

## Verified in the final local production build

| Check | Result |
|---|---|
| Next.js 16.5.3 production build and TypeScript | Passed |
| Static project/source/asset/GLB validation | **25/25 passed** |
| Final HTTP/metadata/MIME checks | **12/12 passed** |
| Main production browser suite | **29/29 passed** |
| Navigation/model-switching suite | **15/15 passed** |
| Total browser checks | **44/44 passed** |
| Axe WCAG A/AA scans | **0 violations** on desktop home, desktop 3D, mobile home, mobile 3D, and no-WebGL |
| Browser console errors / page errors / failed responses | **0 / 0 / 0** |
| npm dependency audit | **0 vulnerabilities** |
| Home and 3D HTTP routes | 200 |
| GLB / WebP MIME types | `model/gltf-binary` / `image/webp` |
| Unknown route | 404 with the custom not-found page |
| Structured data | Bakery with 11 menu sections and 81 menu items |
| Unconfigured-origin safeguard | noindex; robots disallow; empty sitemap; no localhost canonical/social URLs |

The final production server is running on `0.0.0.0:3000` for the workspace live preview. Detailed evidence is in `docs/validation-report.json`, `.inspection/browser-report.json`, `.inspection/navigation-report.json`, `.inspection/http-report.json`, and `.inspection/site-*.png`.

## Implemented coverage

- 81 items in 11 categories; 125 source-audit rows; 179 asset-provenance rows.
- Five supplied originals preserved byte-for-byte.
- 81 distinct valid procedural GLBs, 81 final 1024×1024 renders, 81 posters, and 81 optimized menu images.
- Eight working representative AI images plus 73 procedural renders in the working catalogue; two rejected AI outputs preserved outside the published menu path.
- Responsive search/filtering, dialogs, size-aware WhatsApp links, lazy 3D loading, rotation/zoom/reset, keyboard/touch controls, exact scroll restoration, reduced motion, and no-WebGL fallback.

## Release decisions and remaining dependencies

**Selected in project conversation on 2026-12-18:** **preview only** and **“Number and menu facts confirmed.”** The existing audited number, `Rs` currency, prices, variants, and conflict observations are retained. This is a conversation confirmation, not an independent live-order test or visual approval.

1. **Public deployment:** preview only was selected; nothing has been deployed publicly and indexing remains off.
2. **Production-domain SEO:** deferred until a real deployment is requested; the configured-origin branch must then be verified after `NEXT_PUBLIC_SITE_URL` is set.
3. **Visual acceptance:** owner approval is not granted. All 81 entries in `docs/model-review.csv` remain pending; 62 have only menu name/category as visual reference and 25 have additional render-specific refinement notes.
4. **AI photography:** 73 items still use procedural renders in the working catalogue; new AI generation is not automatically reproducible and requires fresh review.
5. **Unsupported facts and order-time availability:** address, hours, delivery/pickup, policies, ingredients, allergens, serving counts, and social links remain unpublished. Current availability, actual design, ingredients, and total are still confirmed by the shop at order time. The Lotus tag’s missing size/weight is not inferred.
6. **Live ordering:** the number and link format are source-verified and browser-checked, and the number was confirmed in conversation, but no message was sent and no delivery or shop confirmation was independently tested.

Technical implementation and test passage are not represented as visual approval, public deployment, exact product depiction, or live order completion.
