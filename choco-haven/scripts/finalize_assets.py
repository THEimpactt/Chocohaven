#!/usr/bin/env python3
"""Select reviewed assets, create enhanced derivatives/WebP files, and write honest inventories."""
from __future__ import annotations

import csv
import json
import math
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
MENU_PATH = ROOT / "src/data/menu.json"
menu = json.loads(MENU_PATH.read_text(encoding="utf-8"))
ORIGINALS = ROOT / "public/assets/originals"
ENHANCED = ROOT / "public/assets/enhanced"
GENERATED = ROOT / "public/assets/generated/menu"
REJECTED = ROOT / "public/assets/generated/rejected"
RENDERS = ROOT / "public/assets/renders"
OPTIMIZED = ROOT / "public/assets/optimized"
for directory in (ENHANCED, REJECTED, OPTIMIZED / "menu", OPTIMIZED / "posters"):
    directory.mkdir(parents=True, exist_ok=True)

# These passed the first visual review. Dry Fruit and Red Velvet were rejected for
# unsupported green pieces and an exposed red side that conflicted with the reference.
AI_APPROVED_FOR_WORKING_CATALOGUE = {
    "cake-chocolate-heaven", "cake-chocolate-mousse-cake", "cake-coffee-cake",
    "cake-dairy-milk-cake", "cake-double-fudge-cake", "cake-kitkat-cake",
    "cake-lotus-cake", "cake-oreo-cake",
}
AI_REJECTED = {"cake-dry-fruit-cake", "cake-red-velvet-cake"}


def webp(source: Path, destination: Path, max_size: int = 1024, quality: int = 84):
    image = Image.open(source).convert("RGB")
    image.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
    image.save(destination, "WEBP", quality=quality, method=6)


def enhance_display():
    source = ORIGINALS / "Screenshot_2026-12-18-15-22-30-517_com.whatsapp.jpg"
    image = cv2.imread(str(source))
    rotated = cv2.rotate(image, cv2.ROTATE_90_COUNTERCLOCKWISE)
    # Remove rotated phone chrome while preserving the complete display counter.
    crop = rotated[0:1220, 280:2450]
    lab = cv2.cvtColor(crop, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    clahe = cv2.createCLAHE(clipLimit=1.35, tileGridSize=(8, 8))
    l2 = clahe.apply(l)
    enhanced = cv2.cvtColor(cv2.merge((l2, a, b)), cv2.COLOR_LAB2BGR)
    enhanced = cv2.addWeighted(crop, 0.42, enhanced, 0.58, 0)
    # Conservative gray-world correction, blended with the original color.
    means = enhanced.reshape(-1, 3).mean(axis=0)
    gains = means.mean() / np.maximum(means, 1)
    balanced = np.clip(enhanced.astype(np.float32) * gains.reshape(1, 1, 3), 0, 255).astype(np.uint8)
    enhanced = cv2.addWeighted(enhanced, 0.55, balanced, 0.45, 0)
    enhanced = cv2.fastNlMeansDenoisingColored(enhanced, None, 2.5, 2.5, 7, 21)
    blur = cv2.GaussianBlur(enhanced, (0, 0), 1.1)
    enhanced = cv2.addWeighted(enhanced, 1.22, blur, -0.22, 0)
    destination = ENHANCED / "display-case.jpg"
    cv2.imwrite(str(destination), enhanced, [cv2.IMWRITE_JPEG_QUALITY, 92])
    webp(destination, OPTIMIZED / "display-case.webp", 1800, 86)


def enhance_logo_and_composite():
    cakes = Image.open(ORIGINALS / "Screenshot_2026-12-18-15-22-17-428_com.whatsapp.jpg").convert("RGB")
    logo = cakes.crop((440, 540, 780, 900)).resize((720, 720), Image.Resampling.LANCZOS)
    logo = ImageEnhance.Contrast(logo).enhance(1.06)
    logo = ImageEnhance.Sharpness(logo).enhance(1.35)
    # Circular crop matches the supplied circular brand mark; no wording is redrawn.
    mask = Image.new("L", logo.size, 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).ellipse((12, 12, 708, 708), fill=255)
    logo.putalpha(mask)
    logo.save(ENHANCED / "choco-haven-logo.png")

    third = Image.open(ORIGINALS / "Screenshot_2026-12-18-15-22-20-009_com.whatsapp.jpg").convert("RGB")
    composite = third.crop((60, 1080, 1160, 1690))
    composite = ImageEnhance.Contrast(composite).enhance(1.06)
    composite = ImageEnhance.Color(composite).enhance(0.96)
    composite = ImageEnhance.Sharpness(composite).enhance(1.25)
    composite.save(ENHANCED / "menu-composite.jpg", quality=93)
    webp(ENHANCED / "menu-composite.jpg", OPTIMIZED / "menu-composite.webp", 1400, 86)


enhance_display()
enhance_logo_and_composite()

# Move rejected AI outputs out of the working menu path.
for item_id in AI_REJECTED:
    source = GENERATED / f"{item_id}.jpg"
    if source.exists():
        shutil.move(str(source), str(REJECTED / source.name))

rows = []


def image_row(original_name: str, original_path: str, width: int, height: int, size: int,
              identity: str, source_type: str, quality: str, mapping: str,
              processing: str, rights: str, final_path: str):
    rows.append({
        "original_filename": original_name, "original_relative_path": original_path,
        "width": width, "height": height, "file_size_bytes": size,
        "product_identity": identity, "source_type": source_type,
        "quality_issues": quality, "menu_item_mapping": mapping,
        "processing_generation_steps": processing, "rights_approval_status": rights,
        "final_website_path": final_path,
    })


for source in sorted(ORIGINALS.iterdir()):
    if source.suffix.lower() not in {".jpg", ".jpeg", ".png"}:
        continue
    with Image.open(source) as image:
        width, height = image.size
    identity = "Menu / brand reference" if "30-517" not in source.name else "Display counter with multiple cakes; individual mappings uncertain"
    image_row(source.name, f"public/assets/originals/{source.name}", width, height, source.stat().st_size,
              identity, "user-supplied original",
              "Phone screenshot; menu chrome visible" if "30-517" not in source.name else "Sideways; glare; warm cast; phone chrome; small labels",
              "See menu-source-audit.csv" if "30-517" not in source.name else "Visual reference only; uncertain individual items not confidently mapped",
              "Preserved unchanged; SHA-256 recorded in implementation notes",
              "User supplied; rights not independently verified; owner approval required", "Not published directly")

for name, identity, processing in [
    ("choco-haven-logo.png", "Choco Haven Bake Shop logo", "Cropped from supplied menu; upscaled; contrast/sharpening; circular alpha mask; wording not redrawn"),
    ("display-case.jpg", "Supplied display counter", "Rotated 90°; phone chrome cropped; conservative CLAHE, blended gray-world balance, denoise and unsharp mask"),
    ("menu-composite.jpg", "Supplied composite menu artwork", "Cropped from supplied menu; conservative contrast, color and sharpening"),
]:
    path = ENHANCED / name
    with Image.open(path) as image:
        width, height = image.size
    image_row(name, f"public/assets/enhanced/{name}", width, height, path.stat().st_size,
              identity, "AI-enhanced derivative" if False else "conventional enhanced derivative",
              "Source limitations remain; not a new product photograph", identity,
              processing, "Derivative of user-supplied image; rights and product depiction approval required",
              f"/assets/enhanced/{name}")

# Record every AI output, including rejected work.
for path in sorted(list(GENERATED.glob("*.jpg")) + list(REJECTED.glob("*.jpg"))):
    item_id = path.stem
    item = next(i for i in menu["items"] if i["id"] == item_id)
    rejected = path.parent == REJECTED
    with Image.open(path) as image:
        width, height = image.size
    image_row(path.name, str(path.relative_to(ROOT)), width, height, path.stat().st_size,
              item["name"], "AI-generated menu photo",
              "Representative only; product-specific owner review required" if not rejected else "Rejected: visual did not sufficiently match the conservative reference direction",
              item["name"], "Arena generate_image text-to-image; contact-sheet visual review" + ("; full-resolution hero review" if item_id == "cake-lotus-cake" else ""),
              "Generated for this project; rights and exact product depiction require owner approval",
              "Rejected — not published" if rejected else f"/assets/optimized/menu/{item_id}.webp")

# Select final image and poster for every item, and create optimized WebP derivatives.
for item in menu["items"]:
    item_id = item["id"]
    render_source = RENDERS / f"{item_id}.jpg"
    if not render_source.exists():
        raise FileNotFoundError(render_source)
    poster_path = OPTIMIZED / "posters" / f"{item_id}.webp"
    webp(render_source, poster_path, 1024, 84)
    item["poster"] = f"/assets/optimized/posters/{item_id}.webp"
    item["posterSource"] = f"/assets/renders/{item_id}.jpg"
    if item_id in AI_APPROVED_FOR_WORKING_CATALOGUE:
        ai_source = GENERATED / f"{item_id}.jpg"
        final_path = OPTIMIZED / "menu" / f"{item_id}.webp"
        webp(ai_source, final_path, 1024, 86)
        item["image"] = f"/assets/optimized/menu/{item_id}.webp"
        item["imageSource"] = f"/assets/generated/menu/{item_id}.jpg"
        item["imageStatus"] = "AI-generated representative image — visually reviewed; owner approval required"
        method = "AI text-to-image; reviewed and accepted for working catalogue"
    else:
        final_path = OPTIMIZED / "menu" / f"{item_id}.webp"
        webp(render_source, final_path, 1024, 84)
        item["image"] = f"/assets/optimized/menu/{item_id}.webp"
        item["imageSource"] = f"/assets/renders/{item_id}.jpg"
        item["imageStatus"] = "Procedural 3D render — representative; AI menu photography pending; owner approval required"
        method = "Procedural GLB rendered in Chromium; AI photography pending"
    with Image.open(render_source) as image:
        width, height = image.size
    image_row(render_source.name, f"public/assets/renders/{render_source.name}", width, height,
              render_source.stat().st_size, item["name"], "3D render",
              "Stylized procedural visualization; not photoreal or an actual product photograph",
              item["name"], "Category-specific procedural GLB; Three.js PBR lighting; Chromium/SwiftShader render; contact-sheet review",
              "Generated for this project; exact product depiction and rights require owner approval",
              f"/assets/optimized/posters/{item_id}.webp")
    with Image.open(final_path) as image:
        width, height = image.size
    image_row(final_path.name, str(final_path.relative_to(ROOT)), width, height, final_path.stat().st_size,
              item["name"], "WebP derivative of " + ("AI-generated menu photo" if item_id in AI_APPROVED_FOR_WORKING_CATALOGUE else "3D render"),
              "Representative visual; see source asset row", item["name"],
              "Pillow LANCZOS resize and WebP encoding", "Same approval status as source asset", item["image"])
    item["visualReview"] = method

menu["business"]["imageNotice"] = ("Some menu images are AI-generated and others are procedural 3D renders. "
    "All visuals are representative, not guaranteed depictions of the actual product. Confirm design, ingredients, availability and price on WhatsApp.")
menu["business"]["assetCoverage"] = {
    "menuItems": len(menu["items"]), "aiPhotosInWorkingCatalogue": len(AI_APPROVED_FOR_WORKING_CATALOGUE),
    "proceduralRendersInWorkingCatalogue": len(menu["items"]) - len(AI_APPROVED_FOR_WORKING_CATALOGUE),
    "renderPosters": len(menu["items"]), "glbModels": len(menu["items"]),
    "aiPhotographyPending": len(menu["items"]) - len(AI_APPROVED_FOR_WORKING_CATALOGUE),
}
MENU_PATH.write_text(json.dumps(menu, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

with (ROOT / "docs/asset-inventory.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys())); writer.writeheader(); writer.writerows(rows)

# Update the image plan with actual—not intended—production status.
plan_path = ROOT / "docs/image-generation-plan.csv"
with plan_path.open(encoding="utf-8") as handle:
    plan = list(csv.DictReader(handle))
for row in plan:
    item = next(i for i in menu["items"] if i["id"] == row["id"])
    row["output_path"] = item["image"]
    row["actual_method"] = item["visualReview"]
    row["approval_status"] = "Pending owner approval"
    if item["id"] in AI_REJECTED:
        row["review_status"] = "AI output rejected after visual review; procedural render used; new AI photography pending"
    elif item["id"] in AI_APPROVED_FOR_WORKING_CATALOGUE:
        row["review_status"] = "AI output generated and visually reviewed for working catalogue; exact product depiction still pending owner approval"
    else:
        row["review_status"] = "AI output not generated because the 10-image tool limit was reached this turn; procedural render used"
fields = list(plan[0].keys()) + ["actual_method", "review_status"]
# DictReader already includes newly assigned keys in row dicts; preserve order without duplicates.
fields = list(dict.fromkeys(fields))
with plan_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields); writer.writeheader(); writer.writerows(plan)

print(json.dumps(menu["business"]["assetCoverage"], indent=2))
print(f"Asset inventory rows: {len(rows)}")
