#!/usr/bin/env python3
"""Create labeled review sheets from the current final render files."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/contact-sheets"
OUT.mkdir(parents=True, exist_ok=True)
menu = json.loads((ROOT / "src/data/menu.json").read_text(encoding="utf-8"))
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
except OSError:
    font = small = ImageFont.load_default()

CELL_W, IMAGE_SIZE, LABEL_H = 320, 300, 64
COLS, ROWS = 4, 3
PER_SHEET = COLS * ROWS
for old in OUT.glob("contact-sheet-*.jpg"):
    old.unlink()
for sheet_index, start in enumerate(range(0, len(menu["items"]), PER_SHEET), 1):
    group = menu["items"][start:start + PER_SHEET]
    sheet = Image.new("RGB", (COLS * CELL_W, ROWS * (IMAGE_SIZE + LABEL_H)), "#17110e")
    draw = ImageDraw.Draw(sheet)
    for index, item in enumerate(group):
        x = (index % COLS) * CELL_W
        y = (index // COLS) * (IMAGE_SIZE + LABEL_H)
        path = ROOT / "public/assets/renders" / f"{item['id']}.jpg"
        with Image.open(path) as source:
            image = source.convert("RGB")
            image.thumbnail((IMAGE_SIZE, IMAGE_SIZE), Image.Resampling.LANCZOS)
            sheet.paste(image, (x + (CELL_W - image.width) // 2, y + (IMAGE_SIZE - image.height) // 2))
        draw.text((x + 10, y + IMAGE_SIZE + 7), item["name"], fill="#f3eadc", font=font)
        draw.text((x + 10, y + IMAGE_SIZE + 34), f"{start + index + 1:02d} · {item['id']}", fill="#c9ab7c", font=small)
    destination = OUT / f"contact-sheet-{sheet_index:02d}.jpg"
    sheet.save(destination, quality=92)
    print(destination.relative_to(ROOT))
