# Codex Task: Redesign Choco Haven, Create a Cinematic Cake-Making Hero, and Rebuild the 3D Asset Pipeline

You are working inside the existing **Choco Haven** website project. Act as a senior digital art director, product/UI designer, food-commercial creative director, Blender 3D artist, and senior Next.js / React Three Fiber engineer.

This is an implementation task, not a request for a design explanation. Inspect the project, use the relevant skills, make the improvements, run the site, inspect the actual browser output, iterate, and report honestly what is complete and what is blocked.

The current site has a usable functional foundation, but its visual quality is not acceptable. The most important problems to solve are:

1. The interface looks too much like a quickly generated AI website and lacks a distinctive, carefully art-directed visual identity.
2. The current 3D catalogue models look crude and procedural rather than like believable, appetizing food products.
3. The homepage hero is not a memorable commercial-quality first impression. It needs a real, professionally produced cake-making video, not just generic heading copy and a couple of buttons.

Do not solve these problems by adding more decorative effects. The result must feel like a premium real bakery brand with excellent food visuals, deliberate typography, purposeful motion, and a genuinely useful product catalogue.

---

## 0. Instagram-first brand and product research — do this before design or implementation

**Instagram is the primary visual reference and source of brand identity for this project.** The owner will provide the business Instagram profile URL/handle and, where possible, an authorised export or downloaded archive of the account's media. Do not begin redesigning the UI, generating cake images, or creating 3D models until this research stage is complete.

### Owner-provided Instagram reference

- Instagram profile URL: `[OWNER: INSERT THE BUSINESS INSTAGRAM PROFILE URL]`
- Account owner/permission: The owner confirms they are authorised to use the business's own brand assets for this website.
- Local media archive, if supplied: inspect the folder/archive the owner provides. Treat the supplied original files as the highest-quality source where available.

### Research workflow and access boundaries

1. Open the supplied profile URL and inspect the profile, bio, highlights where accessible, post grid, individual posts, carousels, Reels, captions, pinned posts, and visible brand details. Review the available content systematically, not just the first few posts. Record the date or post URL for each useful reference.
2. Inspect every owner-supplied Instagram media file. Match it to its post/caption where possible. Preserve original files and metadata; never overwrite them.
3. Build `docs/instagram-brand-research.md` with: brand personality; visual motifs; dominant/accent/neutral colours (include sampled hex values only when reliably sampled); typography clues; logo/packaging; shop/interior context; product categories; product names/flavours/size/weight/price claims that are explicitly visible; decoration details; seasonal products; promotions; and links/IDs to the source posts.
4. Build `docs/instagram-asset-inventory.csv` with one row per image/video: local filename, source post URL, post date if known, media type, product/category, what it visibly shows, quality/resolution, intended use (hero reference, product photo, 3D reference, brand/packaging, atmosphere, or do-not-use), and confidence/notes.
5. Build a product-reference matrix mapping each existing `src/data/menu.json` item to the strongest matching Instagram photo(s). Mark each as `direct match`, `partial match`, or `no reference`. Do not infer that a visually similar cake is the exact menu item without evidence.
6. Select a small set of strongest, high-resolution, clean product images as reference candidates for 3D reconstruction. For a multi-view 3D generation workflow, use multiple views of the **same cake** only; never combine unrelated cakes into one generation request. If the account has only one angle, do not pretend the hidden sides are known.
7. Use Instagram content to inform the art direction and the cake-making hero concept, but do not use a random Instagram Reel as the hero video merely because it exists. Evaluate its visual quality, rights/permission, framing, resolution, and whether it actually shows a coherent cake-making process. If it does not meet the hero brief, produce a purpose-shot/generated commercial using the Instagram content as visual reference.
8. Use actual business imagery in the site wherever suitable. Prefer the owner's original photos over generic AI-generated cake imagery. AI-generated imagery may fill genuine gaps, but it must be clearly treated as illustrative and must not misrepresent a specific product as an exact photograph.

### Instagram access, rights, and safety rules

- Do not ask for, store, or use the owner's Instagram password, session cookies, or access tokens in project files or prompts.
- Do not use unofficial scraping scripts, private undocumented endpoints, proxy rotation, login automation, or tools that bypass Instagram access controls. Instagram's Terms prohibit unauthorised automated collection; public visibility alone is not permission to scrape. See https://help.instagram.com/581066165581870/ and https://help.instagram.com/740480200552298/.
- Prefer the media archive the account owner exports/provides, manually supplied original media, or an authorised Meta/Instagram API integration when the account owner has granted the required permissions. If the agent can only view a public profile, use it for visual research and links, but do not claim to have downloaded every image.
- If the profile is private, blocked, rate-limited, or incomplete, stop and report the limitation. Ask the owner to provide the missing media archive or selected original files. Do not attempt to bypass the restriction.
- Do not hotlink Instagram CDN URLs in the production website. Store approved media locally in the project's asset structure, optimise responsive copies, and keep a source/rights record. Do not publish customer faces, private messages, or unrelated user-generated content without explicit permission.
- Do not copy another bakery's content if the supplied profile is not actually controlled by or licensed to this business. If ownership/permission is unclear, ask before using images publicly.
- Never invent product names, ingredients, prices, sizes, availability, or claims from a photograph. Captions can provide clues, but the existing menu/audit files and owner confirmation remain authoritative for commercial facts.

### Mandatory order of work after Instagram research

1. Complete the Instagram review and asset inventory.
2. Reconcile the Instagram references against the existing menu and project assets; identify gaps and contradictions for the owner rather than silently guessing.
3. Establish the visual direction from the actual brand evidence.
4. Install and use Unslop for the UI redesign.
5. Install/use the Blender agent skills and the selected image-to-3D workflow; build and review three representative 3D proof models before bulk work.
6. Produce the hero video using the real brand/product references.
7. Implement, optimise, test, and visually review the complete website.

Do not reverse this order. Do not let Unslop or a generic design reference override the actual business identity established from Instagram.

---

## 1. Inspect the actual project before changing anything

The project root is the folder containing `package.json`.

First inspect these files and areas:

- `README.md`
- `public/assets/originals/Cake_Shop_Website_Codex_Master_Brief.md`
- `public/assets/originals/` — visually inspect every original supplied image
- `docs/business-and-menu-research.md`
- `docs/menu-source-audit.csv`
- `docs/asset-inventory.csv`
- `docs/image-generation-plan.csv`
- `docs/model-review.md`
- `docs/model-review.csv`
- `docs/release-status.md`
- `src/data/menu.json`
- `src/components/hero.tsx`
- `src/components/three/hero-scene.tsx`
- `src/components/three/model-viewer.tsx`
- `src/components/three/three-d-catalogue.tsx`
- `src/app/globals.css`
- all other homepage, menu, dialog, navigation, contact and footer components
- all current screenshots in `.inspection/`
- the existing scripts that generate, render, review and validate assets

Use the screenshots as the visual baseline, especially:

- `.inspection/site-desktop-hero.png`
- `.inspection/site-mobile-hero.png`
- `.inspection/site-desktop-3d.png`
- `.inspection/site-mobile-3d.png`
- the existing model contact sheets in `docs/contact-sheets/`

Do not assume the existing generated images or 3D models are accurate product references. Read the provenance and review status in the documentation.

### Existing technical baseline

The project already uses:

- Next.js 16 and React 19
- TypeScript
- Three.js
- `@react-three/fiber`
- `@react-three/drei`
- GSAP
- 81 menu items in 11 categories
- a dedicated `/3d-menu` experience
- GLB assets in `public/models/`

Keep the current stack unless a specific technical limitation justifies a change. Do not replace the project with a new template or rewrite working functionality merely to make the code look different.

### Important asset facts

The current review documents say that all 81 existing GLB files are procedural representative models, and the owner has not approved them as exact depictions of the shop's products. The existing working image catalogue also contains a mixture of representative AI-generated imagery and procedural renders. The source set is limited: it does not contain 81 clean, individual, multi-angle product photographs.

That means you must not pretend the reference data supports 81 exact product reconstructions. Create beautiful, clearly labelled representative models where the evidence is incomplete, and record which models still need proper owner photos or approval.

### Preserve the working business data and features

Do not silently change or invent:

- menu item names or category assignments
- current menu prices, size/weight variants or currency
- the WhatsApp number and order URL
- the shop name or supplied logo
- facts about ingredients, fillings, allergens, opening hours, address, delivery, pickup, custom orders or policies

The menu and its source/audit files are the source of truth. Keep existing menu search, filters, product details, size selection, WhatsApp ordering, mobile navigation, scroll restoration, 3D controls, keyboard/touch support, accessibility behavior, and no-WebGL fallbacks working.

Never overwrite files under `public/assets/originals/`.

---

## 2. Install and use the right agent skills

Do not merely mention these tools in the final report. Inspect their current installation instructions, install them where possible, read their skill instructions, and actually apply them. If an installation command is unsupported in this Codex environment, use the documented manual method and report that accurately.

### A. UI design: Unslop

Repository: https://github.com/heydamir/unslop

Install for Codex:

```text
$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop
```

Then reload the agent/session as required and invoke `$unslop` on this existing website.

Use Unslop to:

1. Audit the whole site, not just the homepage.
2. Identify specific generic-AI design patterns and exactly where they occur.
3. Establish one coherent visual direction for Choco Haven.
4. Refine the interface in deliberate passes: layout, typography, spacing, colour, imagery, copy, detail and motion.
5. Re-check the finished screens and make another refinement pass where the audit reveals problems.

Do not stop after producing an audit or a design proposal. Continue into implementation using your best professional judgment. Do not wait for me to approve ordinary visual decisions. Only stop for explicit permission when a paid service, paid credits, or an irreversible action is required.

### B. 3D modelling and production: Blender Agent Skills

Repository: https://github.com/EL4CTEO/blender-skills

This is the primary Blender skill pack to use for creating and refining the actual 3D assets. It includes workflows for sculpting, retopology/UVs, PBR materials, texture baking, lighting/look-development, rendering, GLB export, optimization and asset QA.

The repository currently documents these Codex installation commands:

```bash
codex plugin marketplace add EL4CTEO/blender-skills
codex plugin add blender-agent-skills@blender-agent-skills
```

Follow the repository's current installation guide if the commands or package names have changed. Start a new Codex session if required for skill discovery.

Before using the skill pack:

- Check whether Blender is installed and identify its version.
- Check the Python version and whether the required headless runner works.
- Read the skill pack's relevant entry points and modules.
- Prefer the skills for `blender-core`, `blender-sculpting`, `blender-retopology-uv`, `blender-pbr-materials`, `blender-texture-baking`, `blender-lighting-lookdev`, `blender-rendering`, `blender-game-optimization`, `blender-export-pipelines`, `blender-asset-qa`, and `blender-pipeline-automation` when relevant.
- Use Blender to inspect and refine models, produce real render previews, and validate exported GLBs. Do not rely on code inspection alone to judge whether a cake looks good.

If Blender is not installed, do not silently install a large application or change the user's machine configuration. Complete the work possible in the current environment and clearly list the Blender setup needed for the remaining asset work.

### C. React 3D runtime: OpenAI React Three Fiber skill

Repository path:
https://github.com/openai/plugins/tree/main/plugins/game-studio/skills/react-three-fiber-game

Install using the available Codex skill installer if supported:

```text
$skill-installer install https://github.com/openai/plugins/tree/main/plugins/game-studio/skills/react-three-fiber-game
```

Use this as guidance for the React-hosted 3D scene, state boundaries, loaders, controls and UI integration. It is a runtime/React Three Fiber skill; **it does not generate cake meshes**. The actual model creation and refinement must be handled by Blender and/or an image-to-3D generator.

### D. Image-to-3D generation: use a real model-generation service when available

Primary candidate: **Meshy Image-to-3D**, using the currently supported high-quality model (the current v2 documentation identifies Meshy 7.5 as the current standard model at the time this brief was written).

Official documentation:

- Image to 3D: https://docs.meshy.ai/en/api/v2/image-to-3d
- Multi-Image to 3D: https://docs.meshy.ai/en/api/v2/multi-image-to-3d
- Pricing/export limitations: https://docs.meshy.ai/en/webapp/pricing

Use multi-image-to-3D when there are multiple photographs of the **same cake** from different angles. A single front photograph cannot establish the cake's hidden back, underside, or internal construction. Never invent a factual claim about those unseen areas.

A useful pipeline is:

1. Select the clearest suitable item-specific source image.
2. If it is not sufficiently clear, prepare a clean representative reference image using an available image-generation or image-editing tool. Do not pass off invented details as verified shop details.
3. Generate a textured GLB from the reference using the best currently available image-to-3D model.
4. Import it into Blender using the Blender skills.
5. Fix silhouette, topology, normals, UVs, roughness, texture quality, floating geometry and scale. Add hand-authored details only when supported by the reference or clearly marked as representative.
6. Export a clean optimized GLB and re-open it in the actual website viewer.
7. Review it at the same size and camera distance at which customers will see it.

**Important cost and licensing safeguards:**

- Do not start a paid subscription, purchase credits, call a paid generation API, or consume paid credits without explicit user approval.
- Do not assume a free plan allows downloading high-quality textured GLBs. Check current download/export and commercial-use terms before relying on any generated model. Meshy's published Free-plan rules have restricted downloads of current high-quality/textured outputs; verify the live terms rather than assuming otherwise.
- Do not put API keys in frontend code, source control, screenshots or logs. Use environment variables and keep all keys out of Git.
- Do not use a generated model until it has been reviewed visually and its export rights are understood.
- Do not use random downloaded Sketchfab models or stock assets without checking the exact licence and attribution requirements.

If Meshy is not available or is not affordable, use the Blender skills for carefully modelled and sculpted assets from the supplied references. Do not replace one bad procedural model with a different crude procedural model and call it professional.

---

## 3. Establish a distinct visual identity using Unslop

Art direction: **a premium, contemporary cake boutique / editorial food campaign**. The site should feel like a real brand with a deliberate visual system, not an AI landing-page template.

Use the existing Choco Haven identity as the starting point: deep espresso, dark chocolate, warm cream and restrained caramel/champagne accents. Keep the supplied logo recognisable. Refine the palette and type hierarchy where the audit calls for it; do not blindly preserve every existing design decision.

### Quality requirements

- Strong editorial typography with a purposeful display face and a highly legible supporting typeface.
- Confident composition and whitespace. Avoid squeezing every section into a grid of equal-sized cards.
- Consistent spacing, typography scale, image crops, borders, radii and interaction states.
- Product imagery should be the visual focus. Use clean, believable food photography and a coherent studio treatment.
- Use colour intentionally. Prefer rich solid tones, subtle material depth and lighting over generic gradients.
- Motion should communicate hierarchy, reveal content, support navigation or make the product feel tangible.
- Distinct visual moments should feel designed for this bakery rather than borrowed from a generic SaaS landing page.
- Keep the interface useful and easy to scan, especially on mobile.

### Remove these patterns unless there is a very strong design reason to retain one

- Purple/blue AI gradients, neon glows and glowing blobs.
- Excessive glassmorphism, frosted panels and random blur layers.
- Emoji used as icons or decoration.
- Large meaningless headlines, generic marketing paragraphs and empty labels.
- Random counters, badges, fake testimonials or invented claims.
- Repetitive rounded-card layouts where every block has the same visual weight.
- Too many buttons competing for attention.
- Decorative animation that does not communicate anything.
- Fake 3D, placeholder geometry or stock food images presented as actual shop products.

Do not replace everything with a generic minimalist template either. The aim is a distinctive bakery identity with craft and personality.

Audit and improve all relevant screens: homepage, menu sections, product card, product detail dialog, mobile navigation, contact/order section, footer, and the dedicated 3D catalogue on both desktop and mobile.

---

## 4. Rebuild the homepage hero around a real cake-making commercial

This is the highest-priority visual section. Give it substantially more design and implementation effort than an ordinary hero banner.

The hero must be led by a **real video file** showing a cake being made or professionally finished. It must not be a static cake image with a CSS zoom effect, a fake video placeholder, or an unrelated stock clip.

### Desired creative direction

Create an 8–10 second, premium commercial food-film shot for a high-end cake boutique.

The subject is one beautifully presented cake. The action should show an elegant cake-making/finishing sequence, for example:

- cake layers aligning into a clean, believable stack;
- smooth frosting or cream being applied with controlled, precise movement;
- a glossy chocolate or caramel finish flowing naturally over the cake, but only use a flavour/topping that suits the selected menu item;
- the final decoration settling into place;
- a final appetising close-up or slight product orbit.

Choose the featured cake by inspecting the supplied source photographs and menu. Do not invent a signature product or describe a generated appearance as an exact shop product when the source does not support that claim. If the chosen visual is only representative, keep that status in the asset records and avoid unsupported product claims in the hero copy.

### Strict visual constraints for the video

- No visible hands, arms, people or faces.
- No visible kitchen staff.
- No kitchen counter, workbench, dining table or cluttered tabletop.
- No random plates, cups, utensils, ingredients scattered around, napkins or unrelated props.
- No bizarre room, fantasy scenery, strange kitchen, inconsistent background or changing environment.
- No text, subtitles, logos, watermarks or generated lettering inside the video.
- No melting cake, flickering details, morphing decorations, duplicated toppings or changing cake shape between frames.
- No plastic-looking frosting, excessive gloss or obviously synthetic CGI appearance.

Use a controlled seamless dark cocoa/espresso studio environment with premium soft food-commercial lighting, warm highlights, a gentle rim light, realistic cake texture and restrained depth of field. Keep the background simple and stable. The cake should dominate the frame. It may appear suspended or supported by a nearly invisible low-profile display support, but there must not be a distracting table or scene competing with the product.

The movement should be physically coherent and elegant, not chaotic. Keep the cake's shape, decoration and proportions consistent throughout the entire shot. Prefer a single stable continuous camera move or a few visually matched macro shots over a disjointed montage.

### Video-generation workflow

1. Check which video-generation tools, MCP servers, plugins or model services are actually available to this agent.
2. Prefer a high-quality video-generation model already available in the environment. Use a reference image if it improves product consistency.
3. If no video-generation tool is available, check whether Blender plus the Blender skills can create a genuinely rendered cake-making animation using a good-quality model. Do not assume the existing procedural model is good enough.
4. Do not subscribe to or pay for a video service without explicit permission.
5. If neither a video generator nor a capable Blender pipeline is available, do not pretend a video has been created. Finish the rest of the redesign, create `docs/hero-video-production-brief.md` containing the production prompt/specification, and report that the real clip is still required.

### Suggested video-generation prompt

Use this as the starting prompt, adapting the cake and decoration to the strongest supported product reference:

> A premium, photorealistic commercial food film for an upscale artisan cake boutique. One single round cake is the only subject, centred in a seamless, deep cocoa-brown studio environment. In one continuous, elegant macro shot, the cake is assembled and finished with precise, controlled movements: its layers align cleanly, smooth rich frosting is applied evenly, and a glossy matching glaze forms natural delicate drips around the edge. Fine final decoration settles into place with realistic gravity. The camera performs a very slow, refined 10–15 degree product orbit, maintaining the cake's exact shape and decoration throughout. Beautiful real-world food cinematography, true cake crumb and frosting texture, soft warm key light, subtle rim light, restrained reflections, natural shadows, premium editorial colour grading, shallow but usable depth of field, appetising and believable. Seamless stable cocoa studio backdrop, no room, no visible surface, no table, no workbench, no kitchen, no props. Absolutely no people, hands, arms or faces. No text, logos or watermarks. No morphing, flicker, melting, duplicate toppings, changing geometry or surreal motion. The first and last frames should compose similarly for a clean loop.

### Hero implementation requirements

- Make the video the main visual event, not a tiny decorative thumbnail.
- Use a strong, intentional layout: full-bleed cinematic composition or an asymmetric editorial composition where the film occupies the dominant visual area.
- Place the headline in deliberate negative space so it remains readable without covering the cake.
- Keep copy concise and meaningful. The existing line “A little celebration, in every slice.” may be retained if it fits the final art direction; do not replace it with generic AI marketing copy just for the sake of changing it.
- Include one clear primary action to explore the menu and one quieter route to the 3D catalogue. Do not add a cluster of meaningless buttons.
- Use a considered reveal and restrained scroll interaction. Avoid scroll-jacking and excessive parallax.
- Remove any empty black/blank media area or broken visual currently visible in the hero.
- The video must have a carefully selected poster image so the hero never displays an empty frame while loading.
- Store local assets under a clear path such as `public/assets/hero/`. Do not hotlink remote video files.
- Deliver a web-optimised 1920×1080 (16:9) H.264 MP4. Also create a WebM/AV1 alternative only if the encoding workflow supports it reliably. Aim for a small, fast-loading asset (target approximately 5–8 MB for an 8–10 second 1080p clip; prioritise visible quality over hitting an arbitrary number).
- Use `autoplay`, `muted`, `playsInline` and `loop` where appropriate. Never autoplay sound.
- Respect `prefers-reduced-motion`: show the poster instead of autoplaying the video for users who request reduced motion.
- Add a proper fallback poster for browsers or devices where autoplay/video playback fails.
- Do not load the full video eagerly on every route. Prioritise it on the homepage, and avoid unnecessary video downloads on the 3D catalogue route.
- Ensure video playback and layout are stable on mobile as well as desktop. Test cropping and focal position rather than simply scaling the desktop frame down.

---

## 5. Replace the weak 3D models with a real asset-production workflow

The existing 3D catalogue is an important product feature. Do not remove it or reduce it to a few decorative objects.

### Required result

The long-term requirement remains a distinct 3D representation for every menu item in the 81-item catalogue. The current 81 procedural models are not an acceptable final visual-quality standard.

Every finished 3D product should have:

- a recognisable silhouette and correct proportions for its product type;
- item-specific geometry and decoration rather than a generic cylinder with a different material;
- believable cake sponge, crumb, cream, frosting, chocolate, glaze, biscuit, pastry or fruit materials as supported by its actual reference;
- clean topology, smooth normals and no visible intersections or floating pieces;
- convincing roughness/specular response and restrained texture detail;
- a carefully composed product-camera angle and soft studio lighting;
- a clean GLB export that loads correctly in the existing React Three Fiber viewer.

A cake, brownie, cupcake, donut, muffin, cookie, sundae, tart, eclair and biscuit are different forms. Model their actual shapes. Do not make the whole menu look like recoloured copies of one cake.

### Phase 1: prove quality before bulk production

Before replacing all 81 models, select a small pilot set with visibly different forms:

1. one round decorated cake, preferably the current hero item if its visual reference is the strongest;
2. one cupcake or muffin;
3. one brownie, donut, tart or other clearly different dessert.

Build and render these models to a genuinely higher visual standard. Inspect each in Blender and in the actual website viewer. Compare the result against the current contact sheets and screenshots.

This is a quality gate, not permission to stop after three models. Once the workflow is working and the required generation resources are available, apply it consistently across the full catalogue. If paid model-generation credits or an export subscription would be required for full coverage, do not buy them without approval. In that case complete the no-cost redesign and the best permitted model improvements, document which items are pending, and ask for permission before paid bulk generation.

### Phase 2: create and refine the full model set

For each menu item:

1. Read its data record and visual provenance.
2. Locate its strongest legitimate reference image(s).
3. Decide whether the reference is item-specific, a broad display-case image, a composite image, an AI-generated representative image, or name/category text only.
4. Choose the image-to-3D, Blender sculpting/modelling or hybrid approach based on the available evidence.
5. Build an individual model that looks plausible and distinct at the actual viewer scale.
6. Use Blender to fix geometry, UVs, PBR materials, textures, lighting and export problems.
7. Export GLB and re-import it in the web viewer.
8. Render at least a consistent front/three-quarter view and inspect it alongside the rest of its category.
9. Record the source, method, generation tool/model, asset size, review result and approval state.

### Do not confuse an AI-generated image with a real reference

AI-generated menu photographs can be useful as concept art or an appearance guide, but they are not proof of the actual shop's decoration, filling, ingredients or proportions. Do not present details invented by a previous AI step as verified facts.

Where the references do not establish a product's exact appearance, use restrained, category-appropriate representative modelling. Record `representative — owner approval required`. Do not claim exact product fidelity. Add or retain a discreet representative-image/model note where it is necessary to avoid misleading customers.

### Model quality and technical requirements

- Prefer high-quality textured GLB assets from a real image-to-3D generator where adequate references and export rights exist.
- Use multi-view reconstruction when multiple photos of the same item are available; never combine unrelated cakes or multiple products into one model reference.
- Do not use low-detail/free preview models as finished production assets if the export is untextured or visually inadequate.
- Use Blender for retopology/decimation, UV review, normal repair, PBR material adjustment, texture baking, lighting and quality checks.
- Keep materials realistic: avoid uniform plastic gloss, flat brown surfaces, obvious faceting, harsh over-dark lighting and noisy procedural bump maps.
- Add fine detail only where it improves the actual silhouette or surface at the customer's camera distance. High polygon count alone is not quality.
- Keep GLBs web-friendly. Prefer 1K–2K texture maps for ordinary catalogue models unless the camera proves a higher resolution is necessary. Use mesh/texture compression such as Meshopt/Draco and KTX2/Basis only where the actual loader supports it and the imported model is verified.
- Aim for a reasonable per-model size (ideally a few MB) and verify real load time on mobile hardware.
- Do not load all 81 models into memory at once. Keep lazy loading and load only the active/visible product; prefetch only where it is demonstrably useful.
- Preserve a reliable static image fallback while a model loads or when WebGL is unavailable.
- Do not break the current rotate, zoom, pan, reset, next/previous, category navigation, keyboard/touch controls or return-to-menu scroll behavior.

### 3D catalogue visual redesign

Use the Blender renders and the Unslop audit to redesign the catalogue around the actual product, not a generic 3D editor UI.

- The selected dessert should be large, sharp, correctly framed and well lit.
- Give the product enough negative space; do not crop it, bury it in darkness or let the controls overlap it.
- Use one coherent studio environment across the full catalogue.
- Keep the product name, price and order action legible without competing with the model.
- Use subtle controls with clear affordances. Do not surround the canvas with piles of glass cards or excessive interface chrome.
- Make category/item selection usable on mobile. The model must fit narrow portrait screens and respond properly to touch.
- Use a useful static fallback if WebGL is unavailable or if a model fails to load.

---

## 6. Make the rest of the website feel finished

After the hero, focus on the entire customer journey:

- Navigation should feel designed and work cleanly on touch devices.
- Menu categories should be easy to browse, scan and filter.
- Product cards should give the product photography room to work. Use consistent image framing and readable item/price hierarchy.
- Product details should show the correct item, selected size/variant and price.
- WhatsApp ordering must continue to build the correct prefilled enquiry.
- The contact/order section should be useful and factual, not padded with invented shop claims.
- Footer should be deliberate and compact.
- Add interaction feedback where it clarifies actions, not everywhere.
- Use meaningful transitions between major sections, not animation for its own sake.

Do not add fake reviews, fake customer ratings, fictitious opening hours, a made-up location, invented ingredients, fake payment/checkout flow, or fake order confirmation.

---

## 7. Performance, accessibility and responsive quality

A beautiful desktop screenshot is not sufficient. Check the actual site at desktop, tablet and phone widths.

### Performance

- Video must be compressed and locally served with a poster fallback.
- Avoid blocking the first paint with a 3D canvas or a large video file.
- Lazy-load 3D code and model assets.
- Keep the existing selected-model-only loading strategy.
- Avoid continuous WebGL rendering when the viewer is off-screen, the page is hidden, or motion is reduced.
- Use an efficient device pixel ratio and appropriate shadows/texture quality for mobile.
- Ensure no page downloads dozens of GLBs just because the catalogue contains 81 items.
- Do not add heavyweight libraries when the current stack can do the job.

### Accessibility

- Respect `prefers-reduced-motion` for video and all motion.
- Give controls accessible names and visible focus states.
- Preserve semantic headings and button/link behavior.
- Ensure contrast and text sizes remain readable.
- Ensure the menu and 3D catalogue remain usable with keyboard navigation and touch.

### Browser verification

Run the website and inspect real screenshots. At minimum review:

- desktop home page at approximately 1440×900;
- mobile home page at approximately 390×844;
- desktop menu/catalogue;
- mobile menu/catalogue;
- desktop 3D viewer;
- mobile 3D viewer;
- a product dialog/detail state;
- reduced-motion mode;
- no-WebGL fallback;
- video poster/playback behavior and failed-video fallback.

Do not judge the 3D assets or page only from source code. Open and inspect the real renders and browser screenshots. Fix visible layout problems before calling the work finished.

---

## 8. Required validation and documentation

Use the existing project scripts rather than inventing a parallel test process.

At minimum run:

```bash
npm run typecheck
npm run validate
npm run build
```

If the browser environment is available, also run:

```bash
npm run test:browser
```

Run `npm audit` if dependencies changed. Do not update unrelated dependencies just to chase version numbers.

Update the asset and model documentation so it accurately records:

- which items have genuinely new high-quality GLB models;
- which existing models remain;
- each model's source and generation/refinement method;
- which models are representative rather than exact;
- any paid service/export dependency;
- remaining owner-photo or owner-approval requirements;
- the hero video's source, codec, resolution, duration, file size and fallback poster.

Save final screenshots and useful render/contact sheets under `.inspection/` or the project's existing review location. Do not overwrite the original reference screenshots before preserving the before-state.

Create or update a concise implementation report, for example `docs/redesign-completion-report.md`, containing:

1. What changed visually.
2. Which skills were successfully installed and used.
3. How the hero video was produced, or exactly why it remains pending.
4. Number of 3D models genuinely upgraded and number still pending.
5. Any paid service or credits that would be needed next.
6. Desktop/mobile performance and validation results.
7. Known issues and required owner approvals.

### Completion standard

Do not say “done”, “professional”, “realistic”, “production-ready” or “all 81 models replaced” unless the actual browser output and model renders support that statement.

A successful result means the website is visibly and materially better, the hero is a real cinematic video or has a documented production blocker, the 3D pipeline is significantly improved with honest model provenance, all existing customer-facing functionality still works, and the project passes the available validation suite.

**Prioritise visual quality over merely changing many files. Inspect, build, render, compare, refine, and only then report completion.**


---

## 9. Owner handoff: inputs and files expected before implementation

The owner should provide the following to the Codex agent. Do not ask for passwords or credentials.

### Required

1. **The complete Choco Haven project folder/ZIP** — including source code, `public/`, `docs/`, existing screenshots, original assets, model files, package manifests, and lockfile. Work in this existing project; do not start from a blank template.
2. **This complete Markdown task file** (`choco-haven-redesign-codex-prompt.md`) placed in the project root.
3. **The exact Instagram profile URL** (not just a display name). Example format: `https://www.instagram.com/ACCOUNT_HANDLE/`. Confirm that the owner has permission to use the business's posted photos/videos on its website.

### Strongly recommended for a complete visual audit

4. **Instagram media archive from the account owner.** The account owner should use Instagram/Meta's official Accounts Center “Download your information” flow and include photos and videos, ideally at the highest available quality and for the full date range. Supply the downloaded ZIP or an extracted folder of the media. If the export is large, split it into several ZIPs by year. Include captions/metadata if the export offers them. The agent must inspect all supplied media, not just a hand-picked few.
5. **Original logo and brand files**, if available: transparent PNG/SVG logo, alternate logo, packaging artwork, menu PDF, brand guide, and any original product photography/video not posted to Instagram.
6. **A short owner-confirmed correction sheet** for any facts that must be accurate: current menu/prices, sizes, flavours, ingredients/allergens, contact/WhatsApp number, address, opening hours, delivery/pickup, custom-order rules, and products currently unavailable. Existing project data remains the baseline until confirmed.

### Optional but useful

7. A list of the Instagram posts/Reels the owner considers the best representation of the brand or signature products. This is a prioritisation aid only; still inspect the full supplied archive.
8. Any approved cake-making footage, behind-the-scenes clips, or permission to create a new branded commercial video. If no usable real footage exists, use an AI video-generation service only after confirming cost/credits and keeping the result honest; do not present generated footage as documentary footage of the actual shop.

### Before starting

- Put the project folder and this `.md` file in the same workspace, preferably with the `.md` file at the project root.
- Provide the Instagram profile URL in the placeholder near the top of this prompt, or give it to the agent in the kickoff message.
- Put the Instagram export and any extra original assets in a clearly named folder such as `owner-provided/instagram-export/` (or attach the ZIP to the Codex workspace). Do not mix them into generated assets.
- Tell Codex which files are owner-provided originals. It must preserve them and create optimised working copies elsewhere.
- If no Instagram archive is provided, Codex must report that its review is limited to what it can legitimately view on the profile; it must not claim to have used every post/image.

