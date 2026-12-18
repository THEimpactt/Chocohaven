# Choco Haven redesign — completion report

_Date: 2026-12-18 · Branch: `arena/afdc6359-chocohaven` · Status: implemented
and validated locally; visual owner-approval still pending (see §7)._

## 1. What was done

Full redesign of the existing Next.js 16 / React 19 / TypeScript /
Three.js catalogue (81 items, 11 categories — data, prices, variants and
the WhatsApp number `+92 309 125 1133` untouched). The three headline
defects from the baseline were addressed directly:

1. **Generic AI-looking UI** → re-directed into the shop's real brand
   (see §2–§3): quiet cream/cocoa chrome, the feed's serif + copperplate
   script signature, and the shop's own Instagram photography carrying
   the richness.
2. **Crude procedural 3D models** (plain cylinders, slab brownies,
   token crumbs) → four hand-authored pilot rebuilds against Instagram
   references, then shape-level improvements scaled to all 77 remaining
   models (see §5).
3. **Weak static hero with a dead black region** → full-bleed cinematic
   film hero with the headline set into the film's dark negative space;
   no blank media void remains (see §4).

## 2. Instagram-first research (step 2–3 of the brief)

All 19 owner-supplied screenshots of `@choco_haven_bakeshop` were
analysed; creatives were cropped free of UI chrome into optimised WebPs
(`scripts/prepare-instagram-assets.py` → `public/assets/instagram/`,
1.5 MB total). Deliverables:

- `docs/instagram-brand-research.md` — identity evidence (palette,
  serif+script campaign typography, voice), limits, and what was
  deliberately not adopted (conflicting cup phone numbers, like counts,
  caption prices).
- `docs/instagram-asset-inventory.csv` — per-asset provenance, size and
  placement.
- `docs/instagram-product-reference-matrix.csv` — 19 references
  reconciled to the menu: 8 direct, 6 partial, 5 none. No menu data was
  changed on feed evidence.

The feed now drives the site: a six-tile **Signature edits** section
(Lotus Heaven, Pistachio Cake, Red Velvet Cookie, Cupcakes made to
crave, Donuts you'll crave, Dose of Sundae — each linking to its menu
item and 3D view) and a 12-post **Instagram gallery** rail linking to
the live profile, with the supplied counter photograph retained as a
wide banner. Header, footer and the order panel all carry the profile.

## 3. Unslop audit and direction (applied manually)

Arena cannot install Claude/Codex plugins, so the Unslop skill was read
in full from its repository and applied manually (status **(b) read /
applied manually**, not natively installed; same for the Blender Agent
Skills below — no Blender binary exists in the sandbox).

**Audit findings on the old UI:** purple-adjacent dark theme unrelated
to the brand; uniform card grid with competing badges ("AI image"/
"3D render" on every card); colder, generic grotesque hierarchy; hero
wasting half the viewport on empty black; glassy chips and emoji-free
but soulless iconography.

**Direction (5 lines):** Product — a working bakery catalogue whose job
is choosing a cake and messaging the shop. Character — indulgent,
warm, a little theatrical, never corporate. World — espresso browns,
warm cream, caramel/gold, straight from the feed. Moments — the hero
film, the Lotus drip, the counter rail. Signature — serif headline with
a script second line in gold, exactly as the Instagram campaign sets it.

**Passes applied (in Unslop order):** spacing re-based on a 4 px rhythm
with equal sizes for equal things; colour flattened to the brand
palette (no hue gradients, glows or glass); hand-drawn SVG icon set
kept and extended (Instagram glyph) with no emoji; copy rewritten in
the shop's voice; type system rebuilt (Cormorant Garamond display,
Great Vibes script accent, DM Sans body, weights 400–600, no tracked
uppercase labels in headlines); layout de-templated (asymmetric
signature grid, horizontal gallery rail, alternating cream/dark
bands); details added only where the brand has them (dotted-note
captions, drip-like rules); real photography replaces placeholder
geometry as the visual richness; motion limited to named, explanatory
transitions (one GSAP hero entrance, hover lifts, reduced-motion
respected everywhere).

## 4. Hero film

`public/assets/hero/lotus-hero-film.mp4` (1920×1080 H.264, ~1.6 MB,
10 s seamless loop) + 720×1280 mobile cut (~0.53 MB) + poster WebPs,
rendered by `scripts/render-hero-video.py` from an AI studio still of a
representative Lotus Cake. Headline retained: *"A little celebration,
in every slice."* One primary gold CTA (Explore menu) and one quieter
3D route. **Provenance honesty:** this is a studio product loop, not
photographed cake-making — no video-gen/Blender was available and no
paid service was started. `docs/hero-video-production-brief.md` records
the delivered spec and the pending hands-on BTS shoot that would
replace it (same filenames, zero code change).

## 5. 3D catalogue rebuild

**Pilots first** (`scripts/improve-pilot-models.py`, Blender-Agent-Skills
QA principles applied via trimesh re-import checks: triangle/material/
bounds verification and multi-angle previews):

| Model | Before | After |
| --- | --- | --- |
| Lotus Cake | 29,872 tris, oversized board, grid biscuit, straight drips | 82,064 tris, slim board, 22 teardrop drips, crumb scatter, angled grooved biscuit |
| Red Velvet cupcake | 18,616 tris, near-black wrapper, crumb ball | 24,728 tris, deep-fluted red wrapper, sponge rim, tall ivory swirl |
| Special fudge brownie | 44,016 tris on 1.75×1.55 slab, raised crackle tubes | 26,196 tris on slim base, sunken crackle, lighter crumb top |
| Oreo donut | 4,952 tris, flat black box crumbs | 18,568 tris, glaze drips, 30 surface crumbs, mini sandwich cookies |

**Then scaled** (`scripts/improve-catalogue-models.py` + builder upgrades
in `scripts/generate_models.py`): soft-shouldered lathe cake bodies
(replacing hard cylinders), teardrop drips with bulb tips and board
crumbs, deeper-fluted flavour-toned cupcake wrappers with sponge rims,
donut glaze drips with chunkier seated crumbs, crimped tart rims,
lattice pies, sunken brownie crackle, cream-bordered cheesecakes, and
slimmer boards everywhere. All 81 GLBs regenerated/verified distinct;
catalogue total 1,103,488 → 1,244,756 triangles. Every model remains
**representative — owner approval required**; the site never claims 81
exact reconstructions (source evidence covers only a handful of
products one-to-one).

Viewer polish: warmer three-point lighting, gentler framing (1.25→1.18),
cream studio backdrop gradient instead of the black void, brown-tinted
contact shadow. Menu-card posters still show the previous model
generation — re-render with `npm run render:models` when a browser is
available (see §7).

## 6. Site changes (summary)

- `src/app/globals.css` — full design-system rewrite (palette, type,
  hero film, signature tiles, gallery rail, catalogue, dialog, 3D
  studio, responsive + reduced-motion rules).
- `src/components/hero.tsx` — video hero (poster/mobile source selection,
  reduced-motion still).
- `src/components/signature-edits.tsx` (new), `counter-gallery.tsx`
  (now the Instagram gallery + counter banner), `order-contact.tsx`,
  `site-header.tsx`, `site-footer.tsx` (Instagram links throughout).
- `src/components/menu-catalogue.tsx` — script-accent heading, badge
  noise removed; search/filters/dialog/WhatsApp flows unchanged.
- `src/lib/menu.ts` — `instagramUrl`/`instagramHandle` constants.
- `src/app/layout.tsx` — Great Vibes font; social image now the hero
  poster. `src/app/page.tsx` — Signature edits section.
- Scripts: `prepare-instagram-assets.py`, `render-hero-video.py`,
  `improve-pilot-models.py`, `improve-catalogue-models.py` (new);
  `generate_models.py` builders upgraded; `validate_project.py`
  originals check made repo-relative.

## 7. Verification

| Check | Result |
| --- | --- |
| `npm run typecheck` | **PASS** (0 errors) |
| `npm run validate` | **PASS 25/25** (incl. all GLB/inventory consistency after rebuild) |
| `npm run build` | **PASS** (Next 16.5.3, static prerender) |
| HTTP smoke (dev server) | `/`, `/3d-menu`, pilot GLB, hero MP4, Instagram WebP → all 200 |
| Playwright browser tests | **BLOCKED in sandbox** — Chromium download from `cdn.playwright.dev` reset twice (`ECONNRESET`); no browser binary available. The live preview above is the verification path; run `npm run test:browser` + `npm run test` (`scripts/inspect-site.mjs`, `inspect-navigation.mjs`) on a networked machine for the full 44-check journey + axe scans. |

**Still pending owner decisions/approvals:** visual acceptance of all
81 representative models and renders (`docs/model-review.csv` remains
PENDING by design); replacement of screenshot derivatives with original
Instagram files when supplied; the real cake-making hero shoot (§4);
poster re-render after the model rebuild; the pre-existing Lotus price
conflict (menu Rs 1,000/2,200 vs display tag Rs 1,000/2,000 — menu
wins, flagged, unchanged). Nothing was deployed, no live WhatsApp
message was sent, and no paid service was used at any point.
