#!/usr/bin/env python3
"""Render the homepage hero film from the seamless Lotus studio still.

No photoreal cake-making footage was supplied and no video-generation or
Blender tool is available in this environment (see
docs/hero-video-production-brief.md). This script therefore renders a real
local MP4 product film: a slow, seamless cinematic push-in / drift over the
studio photograph with a soft moving warm light-play pass. The cake's shape
and decoration never change between frames (no morphing), there are no
hands, props, text or logos in frame, and the loop returns to its first
frame. A behind-the-scenes making-process clip remains a documented
production task for an owner shoot or an approved generation service.

Outputs (web-optimised, H.264):
  public/assets/hero/lotus-hero-film.mp4          1920x1080, 10s, 24fps
  public/assets/hero/lotus-hero-film-mobile.mp4    720x1280, 10s, 24fps
  public/assets/hero/lotus-hero-poster.webp        landscape poster
  public/assets/hero/lotus-hero-poster-mobile.webp portrait poster
Requires Pillow + imageio[ffmpeg] (pip install pillow imageio imageio-ffmpeg).
"""
from __future__ import annotations

import math
from pathlib import Path

import imageio.v2 as imageio
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "public/assets/hero/lotus-cake-studio.jpg"
OUT = ROOT / "public/assets/hero"
FPS = 24
SECONDS = 10
FRAMES = FPS * SECONDS


def ease_loop(t: float) -> float:
    """0 at both ends, 1 mid-way: a seamless push-in/pull-back loop."""
    return 0.5 - 0.5 * math.cos(2 * math.pi * t)


def light_sweep(size: tuple[int, int], x_ratio: float, strength: float) -> Image.Image:
    """Soft warm radial glow sprite centred at x_ratio across the frame."""
    w, h = size
    yy, xx = np.mgrid[0:h, 0:w]
    cx = x_ratio * w
    dist2 = ((xx - cx) / (w * 0.55)) ** 2 + ((yy - h * 0.38) / (h * 0.8)) ** 2
    glow = np.exp(-dist2 * 2.2) * strength
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[..., 0] = 255
    arr[..., 1] = 214
    arr[..., 2] = 160
    arr[..., 3] = np.clip(glow * 255, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def composite(frame: Image.Image, t: float) -> Image.Image:
    # Light travels left->right over the first 70% of the loop, then rests.
    sweep_t = min(t / 0.7, 1.0)
    x_ratio = 0.15 + 0.75 * sweep_t
    strength = 0.16 * math.sin(math.pi * min(sweep_t, 1.0)) if sweep_t < 1 else 0.0
    if strength > 0.004:
        frame = Image.alpha_composite(frame.convert("RGBA"), light_sweep(frame.size, x_ratio, strength))
    return frame.convert("RGB")


def landscape_frame(src: Image.Image, t: float) -> Image.Image:
    w, h = src.size
    zoom = 1.0 + 0.06 * ease_loop(t)
    crop_w = w / zoom
    crop_h = h / zoom
    cx = w * (0.5 + 0.012 * math.sin(2 * math.pi * t))
    cy = h * (0.5 + 0.008 * math.cos(2 * math.pi * t))
    left = min(max(cx - crop_w / 2, 0), w - crop_w)
    upper = min(max(cy - crop_h / 2, 0), h - crop_h)
    box = (left, upper, left + crop_w, upper + crop_h)
    frame = src.crop(box).resize((1920, 1080), Image.LANCZOS)
    return composite(frame, t)


_PORTRAIT_CANVAS: Image.Image | None = None


def portrait_canvas(src: Image.Image) -> Image.Image:
    """Cocoa-gradient extension (feather-blended) so the whole cake survives
    a portrait crop without a visible seam."""
    global _PORTRAIT_CANVAS
    if _PORTRAIT_CANVAS is not None:
        return _PORTRAIT_CANVAS
    w, h = 720, 1280
    yy, xx = np.mgrid[0:h, 0:w]
    top = np.array([24, 13, 8], dtype=float)
    mid = np.array([48, 27, 15], dtype=float)
    bot = np.array([20, 11, 6], dtype=float)
    t = yy / h
    base = np.where(t[..., None] < 0.62,
                    top + (mid - top) * (t[..., None] / 0.62),
                    mid + (bot - mid) * ((t[..., None] - 0.62) / 0.38))
    glow = np.exp(-(((xx - w * 0.72) / (w * 0.62)) ** 2 + ((yy - h * 0.64) / (h * 0.34)) ** 2) * 2.0)
    base += glow[..., None] * np.array([74, 42, 14])
    canvas = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    fg_w = 720
    fg_h = int(fg_w * src.height / src.width)
    fg = src.resize((fg_w, fg_h), Image.LANCZOS).convert("RGBA")
    alpha = np.full((fg_h, fg_w), 255, dtype=float)
    fade_top = np.linspace(0, 255, 150)
    alpha[:150] = fade_top[:, None]
    alpha[-90:] = np.linspace(255, 0, 90)[:, None]
    fg.putalpha(Image.fromarray(alpha.astype(np.uint8)))
    canvas.alpha_composite(fg, (0, h - fg_h - 70))
    _PORTRAIT_CANVAS = canvas.convert("RGB")
    return _PORTRAIT_CANVAS


def portrait_frame(src: Image.Image, t: float) -> Image.Image:
    canvas = portrait_canvas(src)
    zoom = 1.0 + 0.045 * ease_loop(t)
    w, h = canvas.size
    crop_w, crop_h = w / zoom, h / zoom
    left = (w - crop_w) / 2
    upper = (h - crop_h) / 2 + 40 * math.sin(2 * math.pi * t)
    upper = min(max(upper, 0), h - crop_h)
    frame = canvas.crop((left, upper, left + crop_w, upper + crop_h)).resize((720, 1280), Image.LANCZOS)
    return composite(frame, t)


def write_video(path: Path, frame_fn, src: Image.Image) -> None:
    writer = imageio.get_writer(
        str(path), fps=FPS, codec="libx264", quality=7,
        macro_block_size=8, ffmpeg_params=["-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart"],
    )
    for i in range(FRAMES):
        writer.append_data(np.asarray(frame_fn(src, i / FRAMES)))
        if i % 48 == 0:
            print(f"{path.name}: frame {i}/{FRAMES}")
    writer.close()
    print(f"{path.name}: {path.stat().st_size / 1e6:.2f} MB")


def main() -> None:
    import sys

    src = Image.open(SRC).convert("RGB")
    if "--mobile-only" not in sys.argv:
        write_video(OUT / "lotus-hero-film.mp4", landscape_frame, src)
    write_video(OUT / "lotus-hero-film-mobile.mp4", portrait_frame, src)
    if "--mobile-only" not in sys.argv:
        landscape_frame(src, 0.0).save(OUT / "lotus-hero-poster.webp", "WEBP", quality=84, method=6)
    portrait_frame(src, 0.0).save(OUT / "lotus-hero-poster-mobile.webp", "WEBP", quality=84, method=6)
    print("posters written")


if __name__ == "__main__":
    main()
