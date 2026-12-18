#!/usr/bin/env python3
"""Crop owner-supplied Instagram screenshots to their post creatives.

The screenshots in /tmp/arena-coding-uploads are phone captures with
Instagram UI chrome. This script removes the status bar, profile header
and engagement strip, keeping only the full-width post image (detected by
row-luminance segmentation, with small manual bottom trims where the
engagement icons bleed into the detected segment on the phone UI).

Outputs optimised WebP derivatives under public/assets/instagram/.
Originals are never modified. Run with Pillow available:
    python scripts/prepare-instagram-assets.py [uploads_dir]
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
UPLOADS = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/arena-coding-uploads")
OUT = ROOT / "public/assets/instagram"
OUT.mkdir(parents=True, exist_ok=True)

# (slug, title, top_trim, bottom_trim, centre_crop_to_4x5_offset or None)
PLAN = [
    ("red-velvet-cookie", "Freshly Baked Red Velvet Cookie", 0, 20, None),
    ("chocolate-web-cake", "A Web of Chocolate Delight", 0, 50, None),
    ("chocolate-filled-bliss", "Chocolate-Filled Bliss croissant", 0, 60, None),
    ("donuts-crave", "Donuts Crave tray", 0, 30, None),
    ("daily-dose-sundae", "Your Daily Dose of Sundae", 0, 85, None),
    ("red-velvet-cupcake-special", "Why Every Bite Feels Special cupcake", 0, 85, None),
    ("lotus-heaven", "A Slice of Lotus Heaven", 0, 85, None),
    ("glaze-of-donut-heaven", "A Little Glaze of Donut Heaven", 0, 85, None),
    ("pistachio-cake", "Pistachio Cake", 0, 85, None),
    ("coffee-and-croissant", "Freshly Brewed Coffee & Buttery Croissant", 0, 85, None),
    ("sweetest-craving-sundaes", "Find Your Sweetest Craving sundaes", 0, 85, None),
    ("unlimited-happiness-cake", "Secret to Unlimited Happiness chocolate cake", 25, 85, None),
    ("cupcakes-made-to-crave", "Cupcakes Made to Crave", 0, 85, None),
    ("kitkat-cake", "KitKat chocolate cake (reel frame)", 0, 140, 220),
    ("problems-and-solutions", "Your Problems, Our Solutions", 0, 85, None),
    ("oreo-drip-cake", "Oreo chocolate drip cake (reel frame)", 0, 160, 200),
    ("lotus-love-slice", "Lotus Love in Every Bite slice", 0, 85, None),
    ("molten-chocolate-heaven", "Break Into Chocolate Heaven molten cupcake", 0, 40, None),
    ("art-of-perfect-baking", "Art of Perfect Baking", 0, 85, None),
]


def detect_post_box(image: Image.Image) -> tuple[int, int]:
    """Longest non-UI band below the phone status bar (dark-row segmentation)."""
    import numpy as np

    small = np.asarray(image.resize((305, 678))).astype(float)
    row_mean = small.mean(axis=2).mean(axis=1)
    dark = row_mean < 38
    segments: list[list[int]] = []
    current = bool(dark[0])
    start = 0
    for i, value in enumerate(dark):
        if bool(value) != current:
            segments.append([int(current), start * 4, i * 4])
            current = bool(value)
            start = i
    segments.append([int(current), start * 4, 2712])
    merged: list[list[int]] = []
    for is_dark, y0, y1 in segments:
        if not is_dark and y0 >= 200:
            if merged and y0 - merged[-1][1] < 60:
                merged[-1][1] = y1
            else:
                merged.append([y0, y1])
    best = max(merged, key=lambda m: m[1] - m[0])
    y0, y1 = best
    if y0 < 400:  # full-screen reel: drop the account/audio overlay strip
        y0 += 105
    return y0, y1


def main() -> None:
    files = sorted(UPLOADS.glob("Screenshot*.jpg"))
    if len(files) != len(PLAN):
        raise SystemExit(f"Expected {len(PLAN)} screenshots in {UPLOADS}, found {len(files)}")
    for source, (slug, _title, top_trim, bottom_trim, centre_offset) in zip(files, PLAN):
        image = Image.open(source).convert("RGB")
        y0, y1 = detect_post_box(image)
        y0 += top_trim
        y1 -= bottom_trim
        crop = image.crop((0, y0, image.width, y1))
        if centre_offset is not None:
            height = int(image.width * 5 / 4)
            crop = crop.crop((0, centre_offset, image.width, centre_offset + height))
        crop = crop.resize((900, int(crop.height * 900 / crop.width)), Image.LANCZOS)
        dest = OUT / f"{slug}.webp"
        crop.save(dest, "WEBP", quality=82, method=6)
        print(f"{source.name} -> {dest.name}  box=({y0},{y1}) size={crop.size}")


if __name__ == "__main__":
    main()
