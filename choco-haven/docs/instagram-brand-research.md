# Instagram brand research — Choco Haven Bake Shop

_Compiled 2026-12-18 from the 19 owner-supplied screenshots of
`@choco_haven_bakeshop` (https://www.instagram.com/choco_haven_bakeshop/).
No login, scraping, proxy bypass or unofficial endpoints were used, and no
Instagram CDN URL is hotlinked anywhere in the site. Post years are not
visible in the captures; month/day labels below are quoted exactly as shown._

## 1. Evidence base and its limits

- 19 full-screen phone screenshots supplied by the owner (1220×2712 each),
  covering feed posts and two reels, dated (month/day as displayed)
  September 18 – December 9.
- Screenshots are **reference photography, not clean production originals**:
  creatives were cropped free of Instagram UI chrome with
  `scripts/prepare-instagram-assets.py` (row-luminance segmentation plus
  small manual trims) and optimised to WebP in `public/assets/instagram/`
  (see `docs/instagram-asset-inventory.csv`). They should be replaced with
  owner-supplied original files when available; nothing on the site claims
  a screenshot derivative is an original product photograph.
- Reel overlays (likes/comments rail, audio handle) were cropped out; the
  two reel creatives (KitKat cake, Oreo drip cake) are 4:5 centre crops.
- Conflicting phone numbers are visible on printed cups in some creatives
  (`+923331251133`, `+923351251133`). These disagree with the menu's
  verified ordering number (`+92 309 125 1133` / `923091251133`) and were
  **not** adopted; the menu data is unchanged.

## 2. Brand identity observed

- **Mood:** premium, warm, editorial. Deep espresso/cocoa browns, warm
  cream, caramel and champagne-gold accents; cakes photographed as hero
  objects on stands or in styled trays against soft studio/counter light.
- **Campaign typography (the strongest brand signal):** large
  high-contrast serif headlines paired with a copperplate-script second
  line in caramel/gold — e.g. "RED VELVET *Cookie*", "Lotus *Heaven*",
  "Cupcakes *made to crave*", dotted callout lines annotating textures
  ("Rich and decadent", "Soft Baked"). The redesign adopts exactly this
  device (Cormorant Garamond + Great Vibes script accent) so the website
  and the feed read as the same brand.
- **Voice:** indulgent but friendly, second-person, short craving-led
  lines ("Donut worry, be happy", "Your problems, our solutions",
  "A little sweetness, a lot of happiness"). No discount shouting, no
  fake urgency.
- **Logo:** gold-bordered circular drip-cake mark — already present in
  the site header/footer; unchanged by the redesign.

## 3. Product evidence (what the feed proves exists)

Recurring, clearly photographed products: Lotus/Biscoff drip cakes,
red velvet cookies and cupcakes, pistachio-covered cake, chocolate drip
cakes (Oreo, KitKat wafer), glazed mini donuts (trays and stands),
layered sundae cups, molten chocolate cup, coffee-and-croissant moments.
The menu-to-reference reconciliation is in
`docs/instagram-product-reference-matrix.csv`: 8 direct matches
(red velvet cookie/cupcake/sundae, Lotus cake ×2 posts, pistachio cake,
KitKat cake, Oreo drip cake, molten lava cup), 6 partial (assortments or
unverified decorations), 5 with no menu counterpart (croissants ×2, the
illustration, the generic brand cake, one sundae pairing). **No menu
name, price, variant or the WhatsApp number was changed on the basis of
the feed** — the feed informed visuals and the four pilot 3D rebuilds
only.

## 4. How the research was used in the redesign

1. **Signature edits section** — six campaign tiles (Lotus Heaven,
   Pistachio Cake, Red Velvet Cookie, Cupcakes made to crave, Donuts
   you'll crave, Dose of Sundae) rebuilt in the feed's serif+script
   style, each linking to its nearest menu item and 3D view.
2. **Instagram gallery** — a dark rail of 12 post creatives linking to
   the live profile, replacing the old counter-photo section; the
   supplied counter photograph is kept as a wide banner beneath it.
3. **Hero film still** — the Lotus studio photograph was directed to
   match the feed's Lotus Heaven presentation (ivory frosting, caramel
   drip, biscuit) and labelled a representative working visual.
4. **Pilot 3D models** — Lotus cake, red velvet cupcake, special fudge
   brownie and Oreo donut were rebuilt against these posts first
   (see `docs/redesign-completion-report.md`), then the patterns were
   scaled catalogue-wide.

## 5. What was deliberately not taken from Instagram

- No follower counts, likes, reviews or engagement claims appear on the
  site (reel like counts visible in captures were not used as proof).
- No prices were read from captions; the menu's audited prices stand.
- No third-party directory data (address, hours) was imported; conflicting
  Dera Ghazi Khan listings remain non-authoritative and unused.
- Croissant photography is shown in the gallery as brand content only;
  the site does not imply croissants are a menu item.
