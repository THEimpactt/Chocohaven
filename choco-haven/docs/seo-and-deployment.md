# SEO, deployment, and ordering release notes

## Production-origin behavior

`NEXT_PUBLIC_SITE_URL` is deliberately required for indexable production metadata. No business domain was supplied, so none is invented.

| Output | Origin not configured | Real origin configured at build time |
|---|---|---|
| Robots meta | `noindex, nofollow` | `index, follow` |
| Canonical home / 3D URL | Omitted | `/` and `/3d-menu` on the configured origin |
| Open Graph/Twitter absolute image | Omitted | Representative Lotus Cake JPEG on the configured origin |
| `/robots.txt` | Disallow `/`; no sitemap directive | Allow `/`; references `/sitemap.xml` |
| `/sitemap.xml` | Empty | Home and `/3d-menu` with build modification time |

This prevents a preview or accidental deployment from publishing localhost canonicals or being indexed before owner approval. Setting the variable is an intentional release action, not a substitute for visual, price, and ordering approval.

## Structured data

The home page emits Schema.org `Bakery` with the source-verified name and telephone, plus a `Menu` containing all 11 `MenuSection` groups and 81 `MenuItem` names.

It deliberately omits unsupported address, opening hours, delivery/pickup terms, aggregate ratings, reviews, social profiles, serving counts, and currency-denominated offers. Menu wording and the source serial anomaly are not “corrected” for SEO.

The social image is labeled as a representative Lotus Cake. It remains subject to the same owner-approval requirement as the other AI imagery.

## Release checklist

1. **Owner facts:** the user selected “Number and menu facts confirmed” on 2026-12-18. Existing audited selections are retained; do not infer the Lotus tag’s missing size/weight. Reconfirm current availability at order time.
2. **Owner visuals:** review `docs/contact-sheets/` and `docs/model-review.csv`; approve, refine, or replace every representative image/model. Sixty-two items have no item-specific visual reference, and 25 have additional final-render refinement notes.
3. **Business policies:** supply address, hours, pickup/delivery, lead times, customization, ingredients/allergen guidance, and social links only if verified and intended for publication.
4. **Static checks:** run `npm run typecheck`, `npm run validate`, `npm audit`, and `npm run build`.
5. **Browser checks:** run `BASE_URL=http://127.0.0.1:3000 npm run test:browser` against a fresh production build; inspect `.inspection/browser-report.json` and `.inspection/navigation-report.json`.
6. **Deployment:** choose the hosting provider, supply its credentials through the approved secret mechanism, set the real `NEXT_PUBLIC_SITE_URL`, deploy, and verify HTTPS, GLB MIME loading, compression/caching, and all routes on the public origin.
7. **Public metadata:** fetch the deployed home and 3D HTML, `/robots.txt`, and `/sitemap.xml`; confirm there are no localhost URLs and that canonical/social URLs use the real origin. Test social-card rendering with the platform debugger.
8. **Ordering:** have the owner open the WhatsApp enquiry themselves and confirm that the prefilled item, variant, and price are understandable. Do not send an unsolicited test order. No order delivery, payment, confirmation, or tracking is claimed by this project.

## Current release boundary

The user selected **preview only** on 2026-12-18, so the workspace contains a tested implementation and local production preview, not a public deployment. The number and menu facts were confirmed in conversation; visual approvals, any future hosting/domain setup, order-time policies, and an owner-run WhatsApp delivery check remain separate release dependencies.
