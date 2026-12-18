# Choco Haven Bake Shop — business and menu research

## Scope and source hierarchy

This working catalogue uses only the five files supplied by the user and the visual/motion reference URL named in the master brief. No official social page, address, opening hours, delivery policy, ingredient list, allergen information, or custom-order policy was supplied or independently verified.

The three menu screenshots are the primary source for item names, categories, variants, and working prices. The display-case photograph is a secondary visual reference and a source of additional price observations. Its yellow tags do **not** state cake size/weight, so a tag is not automatically treated as a like-for-like match to a 1 Pound or 2 Pound menu column.

No menu effective date is visible. In the release question on 2026-12-18, the user selected **preview only** and **“Number and menu facts confirmed.”** The existing audited number, currency, prices, variants, and conflict observations are retained. This is recorded as a conversation confirmation, not an independent live-order test. Current availability still needs confirmation at order time, and all representative visuals remain pending owner review.

## Business facts

| Fact | Working value | Source | Visible date | Status |
|---|---|---|---|---|
| Business name | **Choco Haven Bake Shop** | `Screenshot_2026-12-18-15-22-17-428_com.whatsapp.jpg`, circular logo | No business date; screenshot filename 2026-12-18 | verified from supplied source |
| Logo | Circular gold/cream logo with a dark cake stand icon and “CHOCO HAVEN / BAKE SHOP” wording | Same cakes screenshot | Same as above | verified from supplied source; enhanced crop pending owner approval |
| Order channel | WhatsApp icon beside “For Order:” | `Screenshot_2026-12-18-15-22-20-009_com.whatsapp.jpg` | Screenshot filename 2026-12-18; status bar 3:22 | verified from supplied source |
| Phone / WhatsApp number | **+92 309 125 1133** (`+923091251133`; WhatsApp `923091251133`) | Same order strip, inspected at enlarged scale | Same as above | verified from supplied source; number confirmed in project conversation 2026-12-18; live delivery not independently tested |
| Currency | `Rs` / `Rs.` | `Rs.` is visible on yellow tags in `Screenshot_2026-12-18-15-22-30-517_com.whatsapp.jpg`; menu pages show bare numbers | Same as above | confirmed in project conversation 2026-12-18 |
| Address / map directions | Not published | Not supplied | — | needs owner confirmation |
| Opening hours | Not published | Not supplied | — | needs owner confirmation |
| Pickup / delivery coverage and charges | Not published | Not supplied | — | needs owner confirmation |
| Lead times / order deadlines | Not published | Not supplied | — | needs owner confirmation |
| Custom cakes / customization rules | Not published as a confirmed service | Not supplied | — | needs owner confirmation |
| Ingredients / allergens / serving counts | Not published | Not supplied | — | needs owner confirmation |
| Social links / official ordering provider | Not published | Not supplied or verified | — | needs owner confirmation |

## Complete working menu

The centralized, owner-editable data is `src/data/menu.json`. Every row and variant is audited in `docs/menu-source-audit.csv`.

| Category | Items | Source |
|---|---:|---|
| Cakes | 25 | Cakes screenshot |
| Cup Cakes | 8 | Second menu screenshot |
| Sundae | 7 | Second menu screenshot |
| Muffins | 4 | Second menu screenshot |
| Donuts Mini | 8 | Second menu screenshot |
| Desserts | 8 | Second menu screenshot |
| Cookies | 5 | Second menu screenshot |
| Biscuits | 3 | Second menu screenshot |
| Mini Cheese Cakes | 3 | Second menu screenshot |
| Brownies | 5 | Third menu screenshot |
| Dry Cakes | 5 | Third menu screenshot |
| **Total** | **81 unique items** | Three menu screenshots |

### Cakes and variants

The working data preserves every legible 1 Pound and 2 Pound price. A dash in the source means that no price is published for that variant; it is not converted to zero or inferred from the other size. Examples:

- Chocolate Heaven: 1 Pound Rs 750; 2 Pound Rs 1,500.
- Coffee cake: only 2 Pound Rs 1,600 is stated.
- Lotus Cake: 1 Pound Rs 1,000; 2 Pound Rs 2,200.
- Ferrero Rocher Cake: only 2 Pound Rs 3,000 is stated.

### Other size/weight statements

- Biscuits: `Mix (1 Kg)` — Rs 1,500; `Sugar Free oats rusk (1 Kg)` — Rs 1,700; `Special Biscuit (1 Kg)` — Rs 1,700.
- No other serving count, unit weight, or package quantity is inferred. In particular, the unit basis for macaroons, cookies, cupcakes, mini donuts, and mini cheesecakes is not stated.

### Source wording and numbering anomalies

- Source spellings are preserved, including `Nutell` under Sundae, `Lite coffee`, `Pista`, `Malteser Cake`, and `Kitkat Cake`.
- The Cakes source runs through serial 22, then shows serial **26** for Creamy Marble cake, followed by **24** and **25**. Serial 23 is not visible. This does not remove any legible item, but the owner should confirm the intended numbering.
- The website uses stable item IDs rather than displaying the inconsistent source serials as a new numbered sequence.

## Conflicting-price review and higher-price rule

The master brief requires the highest clearly readable price for the **same item, size, weight, and variant**. The display-case tags omit size/weight, so this audit does not guess that a tag represents 1 Pound or 2 Pound.

Notable observations:

| Item | Clear menu price(s) | Display-tag observation | Working decision |
|---|---|---|---|
| Lotus Cake | 1 Pound Rs 1,000; 2 Pound Rs 2,200 | Rs 1,000 and Rs 2,000; sizes absent | Retain Rs 1,000 / Rs 2,200 after the 2026-12-18 menu-facts confirmation. Rs 2,200 is also the higher observed figure; the tag’s missing size/weight is not inferred. |
| Three milk cake | 1 Pound Rs 1,100; 2 Pound Rs 2,300 | Rs 1,100 and Rs 2,300; sizes absent | Keep menu prices; no numerical conflict. |
| Red Velvet cake | 1 Pound Rs 900; 2 Pound Rs 1,900 | Rs 900 and Rs 1,900; sizes absent | Keep menu prices; no numerical conflict. |
| Oreo cake | 1 Pound Rs 800; 2 Pound Rs 1,700 | Rs 800 and Rs 1,700; sizes absent | Keep menu prices; no numerical conflict. |
| Chocolate Mousse Cake | 1 Pound Rs 800; 2 Pound Rs 1,600 | Rs 800 and Rs 1,600; sizes absent | Keep menu prices; no numerical conflict. |
| Chocolate Heaven | 1 Pound Rs 750; 2 Pound Rs 1,500 | Rs 750 and Rs 1,500; sizes absent | Keep menu prices; no numerical conflict. |

Additional display-tag readings and their status are recorded in `docs/menu-source-audit.csv`. No display-tag value is silently substituted for a menu value. If the owner confirms a like-for-like conflict, the centralized JSON should be updated to the highest clearly readable value and the selection recorded as `higher-price fallback — conflicting sources`.

## Photography and visual-reference findings

### Supplied display-case photograph

- The original is sideways, warm/yellow in white balance, partially reflective, and includes phone status/navigation chrome.
- A rotated, cropped, conservatively enhanced derivative is used only as a shop-counter reference/gallery image.
- Visible references include caramel-drip Lotus cakes, ivory/red Red Velvet cakes, dark Oreo drip cakes, fine-lined Coffee cake, pistachio-green Pistachio three milk cake, and a dark lattice Creamy Marble cake.
- Reflections, glare, and small labels make some identifications uncertain. Uncertain mappings are not presented as verified product facts.

### Supplied composite image on the third menu page

- It shows several cakes/cupcakes, including a caramel-toned cake with a caramelized biscuit, red-accented cake, cupcakes, cookies, and a dark lattice-topped cake.
- It is useful for broad palette/decoration reference but is not a reliable one-to-one photograph for every menu item.

### Generated menu imagery and models

- Every generated image is a **representative visual**, not a photograph of the actual item a customer will receive.
- Where the menu gives only a vague name (for example Dream Cake or Special Biscuit), the visual direction is deliberately restrained and category-level rather than inventing fillings, fruit, tiers, or decorations.
- All generated images and procedural 3D models require owner approval. The public catalogue carries a concise representative-image notice and directs customers to confirm the actual design, ingredients, availability, and price on WhatsApp.
- Original files are preserved unchanged in `public/assets/originals/`.

## Reference URL

`https://jellico.vercel.app/` was inspected for motion and interaction ambition only. Its branding, copy, mascots, and proprietary assets are not used. The fetched page describes React, TypeScript, GSAP, and WebGL 2; no business facts were taken from it.

## Release confirmations and remaining approvals

1. **Confirmed in project conversation on 2026-12-18:** the WhatsApp/call number and menu facts, using the existing audited selections. No message was sent and live delivery was not independently tested.
2. **Preview only:** the user chose not to deploy publicly or enable indexing at this stage.
3. **Visual approval remains pending:** approve, refine, or replace every representative generated image and procedural model; see `docs/model-review.csv`.
4. **Unsupported policies remain unpublished:** supply address, hours, pickup/delivery rules, lead times, ingredients/allergen guidance, and custom-order policy only if verified and intended for publication.
5. **Rights/approval remains pending** for the supplied logo and photographs and for all generated derivatives.
6. **Ongoing order-time checks:** current availability, actual design, ingredients, and total still belong in the shop’s WhatsApp response; an enquiry is not a confirmed order.
