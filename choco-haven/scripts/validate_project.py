#!/usr/bin/env python3
"""Validate menu/source agreement, preserved originals, assets, and procedural GLB structure."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import csv
import hashlib
import json
import struct
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
UPLOADS = ROOT.parent / "uploads"
menu = json.loads((ROOT / "src/data/menu.json").read_text(encoding="utf-8"))
items = menu["items"]
by_id = {item["id"]: item for item in items}
manifest_rows = json.loads((ROOT / "public/models/manifest.json").read_text(encoding="utf-8"))
manifest = {row["id"]: row for row in manifest_rows}
render_rows = json.loads((ROOT / "docs/render-inventory.json").read_text(encoding="utf-8"))
renders = {row["id"]: row for row in render_rows}

def csv_rows(name: str):
    with (ROOT / "docs" / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))

audit = csv_rows("menu-source-audit.csv")
model_inventory = csv_rows("model-inventory.csv")
asset_inventory = csv_rows("asset-inventory.csv")
image_plan = csv_rows("image-generation-plan.csv")
model_review = csv_rows("model-review.csv")
checks = []

def check(name: str, passed: bool, details=""):
    checks.append({"name": name, "pass": bool(passed), "details": str(details)})
    print(f"{'PASS' if passed else 'FAIL'} {name}" + (f" — {details}" if details else ""))

def public_file(url: str):
    return ROOT / "public" / url.lstrip("/")

def digest(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

expected_counts = {"cakes": 25, "cup-cakes": 8, "sundae": 7, "muffins": 4, "donuts-mini": 8, "desserts": 8, "cookies": 5, "biscuits": 3, "mini-cheese-cakes": 3, "brownies": 5, "dry-cakes": 5}
actual_counts = Counter(item["category"] for item in items)
check("81 items in 11 categories with expected counts", len(items) == 81 and len(menu["categories"]) == 11 and dict(actual_counts) == expected_counts, dict(actual_counts))
check("Item IDs and asset paths are unique", len(by_id) == 81 and len({item["image"] for item in items}) == 81 and len({item["model"] for item in items}) == 81)
cake_serials = [item["sourceSerial"] for item in items if item["category"] == "cakes"]
check("Source wording and anomalous cake serials preserved", cake_serials == [str(i) for i in range(1, 23)] + ["26", "24", "25"] and any(item["name"] == "Nutell" for item in items), cake_serials)
check("Every published variant has a positive integer price", all(isinstance(v["amount"], int) and v["amount"] > 0 for item in items for v in item["variants"]))
check("Source-verified ordering number normalized correctly", menu["business"]["phoneDisplay"] == "+92 309 125 1133" and menu["business"]["phoneHref"] == "+923091251133" and menu["business"]["whatsapp"] == "923091251133")
_allowed_business_keys = {"name", "shortName", "phoneDisplay", "phoneHref", "whatsapp", "currency", "currencyNote", "imageNotice", "assetCoverage"}
check("No unsupported business-fact fields added", set(menu["business"]) <= _allowed_business_keys, sorted(set(menu["business"]) - _allowed_business_keys))

check("Source audit has 125 rows", len(audit) == 125, len(audit))
variant_mismatches = []
for item in items:
    for variant in item["variants"]:
        label = variant["label"] or "Not stated"
        matches = [row for row in audit if row["category"] == item["category"] and row["item_name"] == item["name"] and row["variant"] == label and row["observed_price"] != "—"]
        if len(matches) != 1 or matches[0]["selected_price"] != str(variant["amount"]):
            variant_mismatches.append(f"{item['id']} / {label}")
check("Every JSON variant agrees with its selected audit price", not variant_mismatches, variant_mismatches)
display_rows = [row for row in audit if row["variant"] == "Size/weight not stated on tag"]
lotus_display = [row for row in display_rows if row["item_name"] == "Lotus Cake"]
lotus = by_id["cake-lotus-cake"]
check("Lotus conflicting observations preserved without silent repricing", len(display_rows) == 19 and len(lotus_display) == 1 and lotus_display[0]["observed_price"] == "1000; 2000" and [v["amount"] for v in lotus["variants"]] == [1000, 2200])
fallbacks = [row for row in audit if row["selection_rule"] == "higher-price fallback — conflicting sources"]
check("Higher-price fallback label not fabricated for non-like-for-like tags", not fallbacks, f"{len(fallbacks)} fallback rows; display tags omit size/weight")

original_files = {path.name: path for path in (ROOT / "public/assets/originals").iterdir() if path.is_file()}
# The extracted repository may not have the sibling uploads/ folder the
# original workspace used; fall back to the preserved originals themselves.
upload_source = UPLOADS if UPLOADS.exists() else (ROOT / "public/assets/originals")
upload_files = {path.name: path for path in upload_source.iterdir() if path.is_file()}
original_mismatches = [name for name, path in upload_files.items() if name not in original_files or digest(path) != digest(original_files[name])]
check("All supplied originals preserved byte-for-byte", len(upload_files) == 5 and set(upload_files) == set(original_files) and not original_mismatches, original_mismatches or f"{len(upload_files)} files")

missing_paths = []
for item in items:
    for key in ("image", "poster", "model", "imageSource", "posterSource"):
        if not public_file(item[key]).is_file(): missing_paths.append(f"{item['id']} / {key} / {item[key]}")
check("Every menu image, poster, model, and source path resolves", not missing_paths, missing_paths)
check("Complete working asset file counts", len(list((ROOT / "public/models").glob("*.glb"))) == 81 and len(list((ROOT / "public/assets/renders").glob("*.jpg"))) == 81 and len(list((ROOT / "public/assets/optimized/menu").glob("*.webp"))) == 81 and len(list((ROOT / "public/assets/optimized/posters").glob("*.webp"))) == 81 and len(list((ROOT / "public/assets/generated/menu").glob("*.jpg"))) == 8)
render_dimensions = []
for path in (ROOT / "public/assets/renders").glob("*.jpg"):
    with Image.open(path) as image:
        if image.size != (1024, 1024): render_dimensions.append(f"{path.name}: {image.size}")
check("All final renders are 1024×1024", not render_dimensions, render_dimensions)
check("Asset provenance inventory has 179 rows and resolving local outputs", len(asset_inventory) == 179 and all(not row["final_website_path"].startswith("/") or public_file(row["final_website_path"]).is_file() for row in asset_inventory), len(asset_inventory))
check("Image plan has actual method/review status for all 81 items", len(image_plan) == 81 and all(row["actual_method"] and row["review_status"] and row["approval_status"] == "Pending owner approval" and row["output_path"] == by_id[row["id"]]["image"] for row in image_plan))

check("Manifest, render inventory, model inventory, and review cover the same 81 IDs", set(manifest) == set(renders) == {row["id"] for row in model_inventory} == {row["id"] for row in model_review} == set(by_id) and len(manifest_rows) == len(render_rows) == len(model_inventory) == len(model_review) == 81)
check("All visual reviews remain explicitly pending with itemized blockers", all(row["approval_status"].startswith("PENDING") and row["explicit_blocker"] for row in model_review))
check("Seven final contact sheets exist", all((ROOT / f"docs/contact-sheets/contact-sheet-{i:02d}.jpg").is_file() for i in range(1, 8)))

def parse_glb(path: Path):
    data = path.read_bytes()
    magic, version, declared_length = struct.unpack_from("<4sII", data, 0)
    json_length, chunk_type = struct.unpack_from("<I4s", data, 12)
    document = json.loads(data[20:20 + json_length].decode("utf-8").rstrip("\x00 "))
    triangles = 0
    primitives = 0
    for mesh in document.get("meshes", []):
        for primitive in mesh.get("primitives", []):
            primitives += 1
            if primitive.get("mode", 4) != 4: raise ValueError("Non-triangle primitive")
            accessor_index = primitive.get("indices", primitive["attributes"]["POSITION"])
            count = document["accessors"][accessor_index]["count"]
            triangles += count // 3
    return data, document, triangles, primitives

structural_errors = []
hashes = set()
for item in items:
    item_id = item["id"]
    path = public_file(item["model"])
    try:
        data, document, triangles, primitives = parse_glb(path)
        stats = manifest[item_id]
        if data[:4] != b"glTF" or struct.unpack_from("<I", data, 4)[0] != 2 or struct.unpack_from("<I", data, 8)[0] != len(data): raise ValueError("Invalid GLB header")
        if not document.get("meshes") or triangles <= 0 or primitives <= 0: raise ValueError("Empty mesh")
        if document.get("images") or document.get("textures"): raise ValueError("Unexpected image texture/photo plane")
        if triangles != stats["triangles"] or len(data) != stats["bytes"] or primitives != stats["meshParts"]: raise ValueError(f"Inventory mismatch: GLB {triangles}/{primitives}/{len(data)} vs manifest {stats['triangles']}/{stats['meshParts']}/{stats['bytes']}")
        if any("material" not in primitive or "pbrMetallicRoughness" not in document["materials"][primitive["material"]] for mesh in document["meshes"] for primitive in mesh["primitives"]): raise ValueError("Missing PBR material")
        if renders[item_id]["meshes"] != stats["meshParts"]: raise ValueError("Render inventory mesh mismatch")
        hashes.add(digest(path))
    except Exception as error:
        structural_errors.append(f"{item_id}: {error}")
check("All 81 GLBs are valid non-empty triangular PBR meshes and match inventories", not structural_errors, structural_errors[:12])
check("Every item has a distinct GLB binary", len(hashes) == 81, f"{len(hashes)} unique hashes")

inventory_errors = []
for row in model_inventory:
    stats = manifest[row["id"]]
    if int(row["triangles"]) != stats["triangles"] or int(row["bytes"]) != stats["bytes"]: inventory_errors.append(row["id"])
check("Model CSV triangle/byte counts match final GLBs", not inventory_errors, inventory_errors)
check("Final model totals match manifest", sum(row["triangles"] for row in manifest_rows) == sum(int(row["triangles"]) for row in model_inventory) and sum(row["bytes"] for row in manifest_rows) == sum(path.stat().st_size for path in (ROOT / "public/models").glob("*.glb")), f"{sum(row['triangles'] for row in manifest_rows):,} triangles")

layout_source = (ROOT / "src/app/layout.tsx").read_text(encoding="utf-8")
robots_source = (ROOT / "src/app/robots.ts").read_text(encoding="utf-8")
structured_source = (ROOT / "src/app/page.tsx").read_text(encoding="utf-8")
check("Unconfigured previews cannot emit localhost canonical/social URLs", '?? "http://localhost:3000"' not in layout_source and "socialImage = siteUrl" in layout_source and "disallow" in robots_source)
check("Structured data omits unsupported address, hours, reviews, and currency offers", all(term not in structured_source for term in ("aggregateRating", "openingHours", "postalAddress", "priceCurrency", "review:")))

passed = sum(row["pass"] for row in checks)
report = {
    "date": "2026-12-18",
    "scope": "Static project, source, asset, inventory, and GLB structural validation; not owner visual approval or live ordering verification",
    "passed": passed,
    "failed": len(checks) - passed,
    "total": len(checks),
    "checks": checks,
}
(ROOT / "docs/validation-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"\n{passed}/{len(checks)} checks passed; report: docs/validation-report.json")
if passed != len(checks): sys.exit(1)
