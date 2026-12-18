# Hero video — production record and pending shoot brief

## What ships today (delivered 2026-12-18)

A real local video file plays in the homepage hero:

| Asset | Spec | Size |
| --- | --- | --- |
| `public/assets/hero/lotus-hero-film.mp4` | 1920×1080, H.264, 24 fps, 10 s seamless loop | ~1.6 MB |
| `public/assets/hero/lotus-hero-film-mobile.mp4` | 720×1280 portrait, H.264, 10 s loop | ~0.53 MB |
| `public/assets/hero/lotus-hero-poster.webp` | 1920×1080 poster / reduced-motion still | ~109 KB |
| `public/assets/hero/lotus-hero-poster-mobile.webp` | 720×1280 poster | ~27 KB |

Render: `scripts/render-hero-video.py` (slow push-in with a travelling
warm light sweep, first/last frames matched for a clean loop; mobile
version composites the same still over a feather-blended cocoa-gradient
canvas so the portrait crop never shows a seam).

**Honest provenance:** the source is an AI-generated studio still of a
representative Lotus Cake (`lotus-cake-studio.jpg`), animated
programmatically — no hands, piping, pouring or other cake-making action
is photographically depicted, and no video-generation or Blender render
was used (neither was available in the sandbox; no paid service was
started). The film honours the visual constraints — single cake,
seamless dark cocoa studio, no people/props/text/logos, no morphing or
flicker — but it is a **product loop, not cake-making footage**. The
shoot below remains the way to replace it with genuine behind-the-scenes
film. Until then the label "cinematic cake-making hero" should not be
claimed for this asset.

Playback behaviour (implemented): `autoplay muted playsInline loop`,
poster shown until first frame, **never autoplays under
`prefers-reduced-motion`** (poster still replaces the video), sources
selected by viewport width, and the video exists only on the homepage.

## Pending: real cake-making shoot (owner / videographer)

**Goal:** 8–10 s of genuine hands-on craft that loops cleanly.

- **Subject:** one Lotus Cake (or the day's signature cake) being
  finished — ganache/caramel drip poured over the top edge, palette-knife
  smoothing, a Biscoff biscuit placed on top. Hands only; no faces.
- **Setting:** seamless dark cocoa/espresso studio backdrop (paper sweep
  or curved board), single cake centred right-of-frame with dark
  negative space left for the headline, warm key light from camera-left,
  gentle rim light. No kitchen, table edges, props, packaging, text,
  logos or other products in frame.
- **Camera:** locked-off or gimbal with a slow 10–15° orbit across the
  clip; 24 fps, 1920×1080 (also capture a vertical 9:16 pass or shoot
  with crop-safe headroom). Start and end on the same composed frame
  (finished drip, biscuit placed) so the loop point is invisible.
- **Avoid:** morphing/flicker (real footage avoids this naturally),
  steam, splashes toward lens, other people walking through, phone
  notifications, branded tools facing camera.
- **Deliverables:** 1920×1080 H.264 MP4 (target ≤ 8 MB for 10 s at
  crf 20–24, `+faststart`), 720×1280 mobile crop, and a clean
  first-frame still (≥1920 px) for the poster.
- **Swap-in:** drop files over `public/assets/hero/lotus-hero-film*.mp4`
  (keep the same filenames) and re-export posters — no code change
  needed. Update this brief's provenance note when the real footage
  lands.

## Acceptance check before swap-in

Play the loop three times end-to-end (desktop + mobile widths): no jump
at the seam, no text/watermark, headline area stays dark and empty,
file sizes within budget, and reduced-motion still shows the poster
instantly with no autoplay.
