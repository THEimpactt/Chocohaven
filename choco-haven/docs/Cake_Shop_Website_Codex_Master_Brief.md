# Codex Master Brief — Premium Cake Shop Website

## Project objective

Build a complete, production-ready website for a **cake shop / bakery** using the menu, small set of cake photographs and business details that the user will provide.

The main visual references are:

1. **Jellico:** https://jellico.vercel.app/ — use its visual ambition, fluid animation language, scroll-driven storytelling, 3D presentation, parallax, transitions and interaction quality as inspiration.
2. **The supplied mobile screenshot:** a dark, premium catalogue interface with rounded category tabs, warm cream/gold typography, centered collection headings, and a clean two-column product grid. Each product image sits on a bright, uncluttered background with a soft natural shadow; its name sits in a dark footer strip. Adapt this layout language for cakes and desserts. Do not copy the coffee products or the exact website branding.

The user will provide **a limited number of cake photographs and the menu**. The photographs may be basic, imperfect, low-resolution or taken from unflattering angles. The agent is expected to use AI image editing to improve supplied photographs, and AI image generation to create a consistent professional-looking image for **every menu item** that lacks a suitable photograph. The user also wants a **View in 3D** experience: clicking it must open a dedicated 3D catalogue containing every menu item, represented by a realistic, detailed, interactive 3D model.

This must be a genuinely usable website for a real cake shop — not a static concept, a presentation, a generic AI-generated template or a page full of decorative animation. It must make the cake menu easy to browse and ordering/contact actions genuinely useful.

**Central creative direction:** a premium cake boutique catalogue + natural commercial cake photography + fluid Jellico-inspired motion + detailed 3D cake models + a complete, practical menu and ordering experience.

Avoid unnecessary explanations about the business, generic marketing paragraphs, fake claims, generic testimonials, filler sections, emoji decoration, generic gradients, and anything that makes the result feel like obvious AI slop.

---

# 1. First inspect the supplied files and establish the business facts

The user will provide a menu and a small selection of cake photographs. Inspect all supplied files before making design decisions.

Identify and document:

- Cake shop's exact name and any supplied logo/brand identity.
- Menu categories and every listed item.
- Exact item names, spellings and descriptions.
- Prices, currency, sizes, weights, serving counts and variants when stated.
- Flavours, fillings, frostings, toppings and decorations only when stated or clearly established by supplied references.
- Custom cake options, lead times, order deadlines, delivery/pickup options and customization rules if provided.
- Phone number, WhatsApp number, address, opening hours and social/order links only if supplied or independently verified from an official source.

Create:

- `docs/business-and-menu-research.md`
- `docs/menu-source-audit.csv`

For each business fact and menu detail, record the source filename or URL, any visible date, and status (`verified from supplied source`, `partially legible`, `unverified`, or `needs owner confirmation`).

Do not invent the shop's name, address, contact details, opening hours, product descriptions, ingredients, allergens, custom-order policies, delivery coverage or claims. If something is missing, keep it out of the published interface or clearly flag it as requiring the owner's confirmation. Do not silently fill gaps with generic bakery copy.

If several supplied menu photographs conflict, apply the explicit higher-price rule in Section 3. Do not assume the more recently photographed menu is always the one to use when it conflicts with the user's stated rule.

---

# 2. Supplied photography — inspect, preserve and enhance

## 2.1 Treat the supplied photos as visual references, not a limitation

The user will provide only a few cake photos. They may not cover every menu item and may not be professionally photographed. This is intentional: use them to learn the shop's real cake style, colour palette, decoration style, portion scale, presentation and product identity. Then create a consistent full menu image set using carefully controlled AI image generation.

Inspect every supplied image visually. Do not rely only on filenames. Identify which actual cake or product it shows and whether it can be matched confidently to a menu item.

Preserve all original files unchanged in:

`public/assets/originals/`

Create enhanced derivatives in:

`public/assets/enhanced/`

Create AI-generated menu imagery in:

`public/assets/generated/menu/`

Create 3D models separately in:

`public/models/`

Never overwrite the originals.

## 2.2 AI image editing is explicitly allowed and expected

Use suitable AI image-editing tools (image-to-image editing, generative fill/inpainting, restoration and upscaling), along with conventional image processing, to make imperfect source photos look like professional cake-shop photography.

Improve:

- Lighting, exposure, white balance and colour cast.
- Composition, crop, perspective and camera angle where a faithful reconstruction is possible.
- Sharpness, resolution, noise, compression artefacts and minor blur.
- Background distractions, stains, clutter and messy surroundings.
- Plate, cake-board or surface presentation when changes do not misrepresent what the customer receives.
- Consistency of light direction, background tone, shadows and image framing across the menu.
- Natural commercial food-photography depth of field and subtle highlights.

AI may extend or replace a background with a clean, believable studio setting. It may subtly improve the presentation and camera composition, but the product must remain recognizably the same cake.

## 2.3 Preserve the real cake — do not invent a different product

When enhancing a supplied photograph, preserve the identity and visible defining characteristics of the cake:

- Overall cake type, shape and structure.
- Number of tiers and relative proportions.
- Frosting type and colour when visible.
- Decorations, piping, fruit, chocolate, sprinkles and toppings when visible.
- Filling and layers when visible.
- Portion size and number of pieces.
- Custom lettering, toppers or distinctive design elements.

Do not add luxury decorations, fresh berries, gold leaf, macarons, extra chocolate, additional tiers, elaborate piping or fillings unless supported by the actual menu or reference photo. Do not make a simple cake look like a different premium cake. Do not make a small cake look larger. Do not create hidden cross-sections or fillings as factual details when the references do not establish them.

Avoid common AI-image defects: waxy frosting, plastic-looking cake crumb, melted geometry, impossible piping, duplicated berries, inconsistent sprinkles, unreadable lettering, distorted cake boards, impossible shadows, excessive gloss, oversaturation and a fake CGI appearance.

The target is **natural, appetizing, believable professional cake photography**, not an obviously AI-generated picture.

## 2.4 Generate a professional menu photo for every menu item

The user explicitly wants the agent to create the entire visual menu, not just use the few supplied images.

For each menu item:

1. Use the exact menu name, supplied description and relevant source photos.
2. Identify the item's known style, shape, flavour, frosting, filling, topping and decoration. Use only facts supported by the supplied menu or visual references.
3. Generate one consistent, high-quality menu photograph in a clean studio/product-photography style inspired by the supplied screenshot: the cake is the clear subject, professionally composed against a clean light neutral background, with a soft natural contact shadow and realistic detail.
4. Keep camera angle, scale, background, lighting and crop consistent across menu cards so the catalogue looks art-directed.
5. Inspect the result at full resolution. Regenerate or edit it if it looks synthetic, inconsistent or inaccurate.
6. Save the final image under a stable descriptive filename and connect it to the correct menu item in the data file.
7. Record the source references, generation/editing method and approval status in `docs/asset-inventory.csv`.

Do not create a different cake merely to make each card look unique. Distinct menu products should look distinct only where their real menu descriptions or references support that distinction.

If an item description is too vague to determine its appearance, use a restrained category-level visual (or request clarification) rather than inventing specific layers, fillings, fruit, toppings or decorations. Do not use one image for multiple unrelated products just to fill gaps.

Generated menu visuals must be treated as **representative generated imagery**, not actual customer-order photographs. Keep that distinction in the asset inventory and obtain the shop owner's approval before publishing generated images as depictions of specific products. Where an image could materially mislead a customer, add a discreet “serving suggestion / representative image” note or choose a less specific visual approach.

If an image-generation tool is unavailable, do not pretend images were generated. Report the limitation and continue with the supplied photos, layout and models that can actually be created.

## 2.5 Asset audit

Create `docs/asset-inventory.csv` with at least:

- Original filename and relative path.
- Width, height and file size.
- Cake/product identity or `unidentified`.
- Source type (`user-supplied original`, `AI-enhanced derivative`, `AI-generated menu photo`, `3D render`, `3D model`).
- Quality issues.
- Menu item mapping.
- Processing/generation steps.
- Rights/approval status.
- Final website path.

Never claim that image rights have been independently verified merely because the user supplied a file. Flag assets requiring approval before production launch.

---

# 3. Conflicting menu prices — explicit higher-price rule

The user may supply old and new menu photographs with conflicting prices.

**For the same exact menu item and the same size/weight/variant, always select the highest clearly readable price. Do not choose a lower price merely because its source appears newer.**

Apply this only to like-for-like comparisons. Do not compare different cake sizes, weights, flavours, tiers, custom designs, add-ons, delivery charges, combo offers or promotional prices as though they are the same product.

For every conflict:

1. Record all observed prices, source filenames, visible dates, item names and size/variant.
2. Select the highest clearly readable like-for-like price for the working menu, as the user explicitly requested.
3. Record the selection as `higher-price fallback — conflicting sources`.
4. Do not claim that this price is independently verified as the current official price. The higher figure is the user's chosen fallback, not proof of recency.
5. If a price is blurred, cropped, ambiguous or could be a reading/OCR error, do not guess. Flag it for confirmation.
6. Keep prices in a centralized menu data file so the shop owner can correct them easily.

Show the selected higher price on the working website by default, but clearly document unresolved conflicts in `docs/business-and-menu-research.md`. Do not display a public warning on every product card; keep the customer-facing menu clean unless owner confirmation is essential before launch.

---

# 4. Visual direction — combine the supplied catalogue reference with Jellico's motion language

## 4.1 Catalogue reference from the supplied screenshot

Use the screenshot as a layout and art-direction reference, adapted for cakes:

- Deep espresso / near-black / dark chocolate page background.
- Warm cream, muted champagne or subtle gold typography and fine accents.
- Rounded horizontal category tabs near the top, with an obvious active state.
- A centered collection heading with an elegant serif display typeface.
- A clean two-column grid on mobile where it fits comfortably.
- Product photography shown on bright, uncluttered warm-white or neutral backgrounds.
- Soft, believable contact shadows beneath cakes, cake stands or plates.
- Product names inside a dark footer area with elegant, readable serif typography.
- Subtle thin borders and restrained highlights.

Do not copy the screenshot's coffee menu, brand name or exact interface. Adapt the composition to a cake shop and make the design responsive and accessible. On very small screens, preserve readable product photography and tap targets; do not force two columns if it makes the cards too cramped.

## 4.2 Jellico visual and motion reference

Use https://jellico.vercel.app/ as inspiration for:

- Large expressive typography.
- Large visual objects with dimensional depth.
- Scroll-driven scenes and transitions.
- Parallax between text and 3D layers.
- Fluid, spring-like motion.
- Pinned storytelling scenes where justified.
- Smooth background and content transitions.
- Highly polished micro-interactions.

Translate these techniques into a premium cake-shop identity. Do not copy Jellico's logo, mascots, text, illustrations or proprietary assets.

The page must not feel like an AI-product landing page. Keep copy short, specific and natural. Avoid unnecessary claims and explainers.

## 4.3 Overall look

Aim for a premium cake boutique / patisserie digital catalogue. Use the actual supplied cake photos to guide the palette and the products' visual identity. The dark espresso background and warm cream/gold accents from the screenshot are a strong starting direction, but adjust them if the supplied business branding clearly requires it.

The cakes should provide the colour and visual richness. Use negative space, disciplined typography, tasteful transitions and high-quality product imagery. Avoid random gradients, generic blob graphics, emoji decoration, excessive glassmorphism, identical card styling everywhere, and overly rounded UI components without purpose.

---

# 5. Page architecture and customer journey

Build a complete responsive cake-shop website. It can be a long-form landing page with dedicated menu/3D routes or overlays if this provides a better customer experience.

## A. Navigation

Include:

- Cake shop name/logo.
- Menu.
- View in 3D.
- Custom cakes / custom orders only if this service is confirmed.
- About or gallery only if useful and supported by supplied information.
- Contact / location.
- A prominent real `Order` action.

Use a compact sticky navigation or refined pill navigation if it suits the visual direction. Ensure mobile navigation is simple and usable. Do not hide essential actions inside elaborate animation.

## B. Hero

Create a memorable first screen:

- Exact cake shop name, if supplied.
- A concise, natural headline.
- At most one short supporting line.
- Functional `Explore Menu` and `View in 3D` actions.
- One exceptional hero cake based on a real menu item.
- Fluid 3D movement, gentle camera movement, subtle parallax and premium lighting.
- A static image/poster visible immediately while the 3D model loads.

Do not invent a signature cake or product. Choose a visually strong item actually present in the supplied menu and references.

## C. Complete cake menu — essential functionality

Build the **entire menu** from all supplied menu sources. Do not select only a few featured products and omit the rest.

Organize all products into the categories present in the menu, such as whole cakes, slices, cupcakes, cheesecakes, brownies, pastries, cookies, desserts or seasonal items only when those categories actually exist in the supplied menu.

Every menu item should have:

- Exact name.
- Exact selected price using Section 3's higher-price rule.
- Size/weight/serving information if supplied.
- Description only if supported.
- Available flavour/variant options if supplied.
- Correct representative/generated product image.
- A link or action to view its 3D model.
- Actual order action, where an order channel is available.

Implement:

- Category tabs with clear active state.
- Search/filtering if the menu is large enough to justify it.
- Clear product names and readable prices.
- Item detail modal/drawer/page where size, flavour or customisation options need explanation.
- Responsive product cards.
- Loading and empty states.
- Keyboard and touch accessibility.

Use the screenshot's clean product-photo treatment: cake isolated clearly against a light neutral background, soft realistic shadows, consistent framing, and item name in the card footer. Use the dark/warm page palette around those cards.

Do not invent ingredients, allergens, sizes, weights, serving counts, flavours or prices. When the menu source is unclear, preserve the exact available wording and flag the gap.

## D. View in 3D — mandatory full catalogue experience

A visible **View in 3D** button must open a dedicated, polished 3D catalogue experience containing **all menu items**, not just the hero cake and not a single sample model.

This is a core feature, not an optional enhancement.

### Required user experience

- Clicking `View in 3D` opens a dedicated immersive viewer, full-screen overlay or dedicated route.
- Every unique menu product is represented by its own appropriately modelled 3D cake/dessert object.
- Products are organized by the same menu categories as the normal menu.
- Visitors can browse every item, select an item, rotate it freely, zoom in/out, pan where appropriate, and reset the camera.
- Provide product name and price in a clear UI panel without covering the model.
- Provide next/previous navigation or a 3D product carousel, plus category filtering.
- Provide an obvious close/back control returning to the normal menu at the previous scroll position.
- A selected 3D product should link to its normal menu item/order action.
- Support mouse, touch and keyboard where practical.
- The user must be able to tell which product is currently selected.

### 3D asset requirements

The models must be genuinely 3D and highly detailed, not flat images placed on planes and not a sequence of fake 2D rotations.

Aim for exceptional, realistic product visualization:

- Accurate cake silhouettes, proportions and layers.
- Physically plausible sponge/crumb, cream, ganache, glaze, fondant, frosting and fruit materials where those ingredients are actually part of that product.
- Detailed piping, edges, crumbs, textures, cake boards and decorations.
- Realistic PBR materials, roughness, subtle subsurface scattering where suitable, believable reflections and studio lighting.
- High-quality mesh detail and texture resolution appropriate to the camera distance.
- Correct colour and decoration based on menu facts and supplied references.
- Carefully composed camera, ground plane and soft shadow.
- Natural imperfections: real cakes should not look like flawless plastic toys.

Use the supplied photos and the menu as the factual references for each model. Do not add unsupported decorations, ingredients, fillings, tiers, berries, chocolate shards, macarons or other enhancements just to make a model visually impressive.

### Model generation workflow

First inspect what actual tools are available in the coding environment. If available, use suitable image-to-3D or text-to-3D generation tools/services, Blender workflows, procedural geometry, and hand-authored refinement. Do not assume that an image generator automatically creates a usable 3D mesh.

Use Blender to refine generated or procedural models, create details, UVs, textures and animations, then export optimized GLB/glTF assets. Use Three.js / React Three Fiber and Drei for viewing and interaction.

Create a distinct model for every unique menu item. Closely related size variants may share the same model with scaled proportions where accurate; flavour/decoration variants that look different must have appropriately differentiated models or material/geometry variants.

Do not create all products as the same generic cylinder with a different colour. Do not label a placeholder primitive as a finished realistic model. Do not fake a 3D experience with 2D photos.

### Performance approach

All items must exist in the 3D catalogue, but do not load every high-resolution model into GPU memory at once. Use a model manifest and lazy-loading:

- Load only visible/selected models or the models needed in the current viewport.
- Use compressed GLB assets and optimized textures.
- Use instancing/reuse only when models are genuinely identical in geometry.
- Use lower-detail LOD models for distant items when useful.
- On mobile, show a focused product viewer with fast switching between every catalogue item instead of rendering dozens of high-poly models simultaneously.
- On desktop, a multi-product 3D gallery may show several models at once if performance permits.

The `View in 3D` experience must still include every menu product and provide a route to every model. Lazy-loading is a performance technique, not permission to omit products.

### Honest capability handling

If the agent's environment has no capable 3D asset-generation service and the models cannot be produced to the requested quality within the available tools, do not silently replace them with primitive placeholders or fake 3D cards. Build the viewer architecture, create the best real models possible, and produce a clearly itemized list of models that still require proper asset generation. Do not claim the complete 3D catalogue is finished until every menu item has a genuine model.

## E. Product photo gallery

Use consistent generated/edited cake photographs for the full menu. Add a larger editorial gallery only if it contributes something useful, such as cake close-ups, custom designs or shop atmosphere. Do not add a gallery simply to lengthen the page.

## F. Custom cake orders (only if supported)

If the menu or supplied business information confirms that custom cakes are available, create a practical enquiry flow. Collect only relevant information such as cake size, flavour, date, design reference and contact details. Make it clear whether the form sends an actual request or simply opens a WhatsApp message. Do not pretend that an order is confirmed automatically.

If custom cakes are not confirmed, do not invent this service.

## G. Shop information and contact

Use only verified information supplied by the user or found on the shop's official channels:

- Address and map directions.
- Phone and WhatsApp.
- Opening hours.
- Pickup/delivery information.
- Social media links.
- Ordering instructions.

Do not invent these details. If missing, keep them out of the public page and list them in the handoff as information needed before launch.

## H. Footer

Keep the footer compact and useful: shop name, verified contact links, address/location if known, opening hours if known, social links if verified and copyright.

---

# 6. Real functionality — no fake controls

Every visible control must work as labelled.

Implement, where supported by verified information:

- Full menu browsing and category selection.
- Search/filtering if useful.
- Product details and available variants.
- View in 3D open/close, selection, rotation, zoom and camera reset.
- Working order actions.
- Click-to-call.
- WhatsApp ordering with a verified number and properly encoded prefilled message, if available.
- Google Maps directions if an address is supplied.
- Responsive navigation and accessible dialogs.

First establish how this cake shop accepts orders. If an official ordering provider exists, link to it. If the shop accepts orders by WhatsApp, use the verified number. If by phone, use a `tel:` link. Do not invent a checkout, payment gateway, order confirmation, delivery tracking or booking flow.

Do not leave dead buttons, placeholder `#` links or controls that only look functional.

---

# 7. Animation and 3D implementation

Preferred tools:

- Next.js App Router and TypeScript.
- Three.js.
- React Three Fiber.
- Drei.
- GSAP and ScrollTrigger.
- Blender for authoring/refining models and baked animations.
- Tailwind CSS plus custom CSS for detailed art direction.

Use GSAP for:

- Hero entrance.
- Headline and category transitions.
- Scroll-linked cake scenes.
- Parallax between 3D objects and typography.
- Pinned sections only when they improve the story.
- Subtle background transitions.
- Product card and navigation interactions.

Use React Three Fiber for:

- Detailed model rendering.
- Lighting, camera and materials.
- Model loading and disposal.
- Interactive rotation/zoom.
- Model switching and 3D catalogue navigation.

Motion should feel fluid, premium and intentional — not excessive. Do not hijack scrolling or trap users in long pinned sections. The menu and order actions must remain accessible immediately. Scroll interactions must work in both directions and with browser back/forward navigation.

Start with native scrolling. Add Lenis only if device testing demonstrates a real improvement without hurting touch behavior or accessibility. Do not combine several animation libraries without a concrete need.

Optional audio must be muted by default, have a clear on/off control, and never be required to understand the interface.

---

# 8. Suggested project architecture

Preferred stack:

- Next.js App Router.
- TypeScript.
- Tailwind CSS plus custom CSS.
- Three.js, React Three Fiber and Drei.
- GSAP and ScrollTrigger.
- Blender-authored GLB models.
- Next/Image or an equivalent image optimization pipeline.
- Vercel deployment.

Suggested project structure:

```text
src/
  app/
    page.tsx
    menu/
    3d-menu/
  components/
  sections/
  menu/
  three/
    viewer/
    models/
    controls/
  animations/
  data/
  styles/
public/
  assets/
    originals/
    enhanced/
    generated/
      menu/
  models/
  audio/
docs/
  business-and-menu-research.md
  menu-source-audit.csv
  asset-inventory.csv
  model-inventory.csv
  implementation-notes.md
```

Keep menu data separate from JSX and animation logic. Use a structured data model for categories, items, prices, descriptions, sizes, variants, image paths and model paths. Omit unsupported attributes instead of inventing them.

Create `docs/model-inventory.csv` with every menu item, its model filename, source references, detail level, generation/refinement status, texture status and approval status.

Use React state/context for simple interactions. Add Zustand only if the actual state complexity justifies it. Keep all credentials and API keys out of client-side code.

---

# 9. Performance, accessibility and responsive behavior

Mobile is a first-class target. Test on real Android and iOS devices where possible, not only a desktop emulator.

Implement:

- Lazy loading and dynamic imports for 3D code.
- Optimized GLB files using Draco or Meshopt where appropriate.
- Texture compression and sensible texture dimensions.
- LODs where useful.
- WebP/AVIF image derivatives.
- Responsive image sizes.
- Static image poster before 3D loads.
- Reduced renderer pixel ratio on mobile/weaker devices.
- Pause rendering when off-screen or when the document is hidden.
- Proper disposal of unused geometries, materials and textures.
- Reuse of materials/geometry only when correct.
- Avoid unnecessary React state updates in render loops.
- Avoid loading every model at once.
- Respect `prefers-reduced-motion`.
- Provide a static/fallback interface when WebGL is unavailable.
- Preserve native touch scrolling.
- Support safe areas on notched devices.
- Avoid layout shifts as images and models load.
- Ensure readable contrast, semantic HTML, visible focus indicators and keyboard support.
- Use large enough touch targets.

Aim for good Core Web Vitals: LCP <= 2.5s, INP <= 200ms and CLS <= 0.1 on representative devices. Do not claim these targets are met unless they have been measured.

The normal menu must work without WebGL. The 3D menu may degrade to high-quality product images and an explicit 3D-unavailable message if the browser cannot run WebGL, but do not claim the 3D view is functioning in that state.

---

# 10. SEO and local discovery

Implement:

- Accurate title and meta description.
- Open Graph metadata and share image.
- Canonical URL once the deployment domain is known.
- Sitemap and robots configuration.
- Appropriate bakery/cake-shop structured data using only verified facts.
- Correct address, opening hours and phone only if supplied/verified.
- Crawlable menu names and prices.
- Descriptive image alt text.
- Semantic headings and clean URLs.

Do not invent business information or keyword-stuff the copy.

---

# 11. Development milestones

Do not attempt to build everything in one unstructured pass. Work in milestones, keep the project runnable and document decisions.

## Milestone 1 — Menu audit, assets and design foundation

- Inspect the entire supplied menu and all cake photos.
- Extract every menu item, category, price, size and available description.
- Resolve like-for-like price conflicts using the higher-price rule.
- Produce business/menu research and source audit documents.
- Build asset inventory and inspect the visual reference screenshot.
- Establish typography, colours, card composition and responsive layout.
- Set up Next.js/TypeScript and build the static responsive shell.
- Do not invent missing products or prices.

## Milestone 2 — AI menu photography

- Create an image plan for every menu item.
- Enhance supplied photographs conservatively.
- Generate missing menu photographs in a coherent commercial food-photography style.
- Inspect all generated images at full size.
- Reject synthetic-looking or factually inaccurate images.
- Map every image to the correct menu item and log it in the asset inventory.

## Milestone 3 — 3D pipeline proof of concept

- Assess available 3D generation capabilities and tools.
- Select one representative cake.
- Create/refine one genuinely detailed model in Blender or a suitable 3D workflow.
- Export optimized GLB.
- Integrate it into the 3D viewer with rotation, zoom and reset controls.
- Verify rendering, texture quality and mobile performance.

## Milestone 4 — Complete 3D catalogue

- Create a 3D model for every unique menu item.
- Create material/geometry variants for visually distinct flavour/decor variants.
- Optimize the model set and build a manifest.
- Implement the complete category-aware 3D catalogue.
- Verify that every menu item can be selected and viewed in 3D.
- Do not mark this milestone complete while models are missing or placeholders remain.

## Milestone 5 — Functional menu and ordering

- Build the full menu from the audited data.
- Add category navigation, item details, sizes/variants and accurate prices.
- Connect every product to its image and 3D model.
- Implement actual ordering/contact links using verified shop details.
- Test the normal menu without WebGL.

## Milestone 6 — Motion and production polish

- Add Jellico-inspired scroll storytelling and fluid transitions.
- Test all interactions in both scroll directions.
- Optimize 3D assets and images.
- Test mobile, desktop, accessibility and reduced motion.
- Verify links, prices, model coverage, metadata and build output.
- Deploy and test the production website.

At every milestone, run the site and resolve visual/functional issues before moving forward. A successful TypeScript build alone does not constitute completion.

---

# 12. Acceptance criteria

Do not declare the project complete merely because the homepage looks attractive.

Verify all of the following:

1. The website represents the correct cake shop using supplied facts.
2. Every item in the supplied menu is included.
3. All menu categories, item names and legible details are preserved accurately.
4. Like-for-like conflicting prices use the highest clearly readable value, and every conflict is documented.
5. Unreadable prices and unsupported details are not guessed.
6. Every menu item has an appropriate professional-looking menu image, generated or enhanced according to this brief.
7. The supplied originals remain unchanged.
8. All AI-generated/enhanced assets are mapped in the asset inventory and are clearly distinguished from original photos.
9. AI imagery is natural-looking, product-consistent and not obvious AI slop.
10. A visible `View in 3D` button opens the complete 3D catalogue.
11. Every unique menu item has a genuine 3D model — not a flat image or generic placeholder.
12. Models are detailed, realistic, correctly proportioned and based on the menu/reference photos.
13. Every model can be rotated and zoomed, with camera reset and clear product selection.
14. 3D catalogue navigation includes all categories/items and works on touch and desktop.
15. Model loading is lazy and performance-conscious.
16. Normal menu browsing works without WebGL.
17. Menu, contact and ordering functions are usable on mobile.
18. Every visible button performs its advertised action.
19. No fake checkout, order confirmation, reviews, testimonials, contact details or business claims.
20. Reduced-motion and WebGL fallback behavior work.
21. No serious console errors, broken assets, dead links or major layout shifts.
22. Production build succeeds and the deployed site is tested on real mobile viewports/devices.

At completion, provide:

- Deployed website URL.
- Project structure and technology summary.
- Complete menu data summary and unresolved information.
- AI photo generation/enhancement inventory.
- 3D model inventory with exact menu coverage count.
- List of any model-generation blockers or models that need further refinement.
- Performance and accessibility test results.
- Known limitations and any owner approvals still required.

---

# Final creative direction

The website should make the cakes look irresistible, but it must not mislead customers.

The normal catalogue should feel like the premium reference screenshot: dark, warm, elegant, product-focused and easy to browse, with clean bright product images and refined category navigation.

The 3D experience should feel like entering a carefully art-directed cake showroom: every menu item has a detailed, realistic 3D model that the visitor can inspect from different angles.

The scroll experience should bring the strongest cakes to life using fluid, deliberate Jellico-inspired motion.

The menu must be complete, accurate and practical. Ordering must be real. Every visual must be either an accurate enhancement, a faithful generated representation or a clearly identified illustrative asset.

**Prioritize realism, detail, product accuracy, fluid motion, usability, mobile performance and consistency. Do not trade those qualities for flashy effects or generic AI decoration.**
