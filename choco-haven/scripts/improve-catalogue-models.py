#!/usr/bin/env python3
"""Catalogue-wide model improvement pass (2026-12-18).

Regenerates the 77 non-pilot GLBs with the improved shape builders in
generate_models.py (soft-shouldered cake bodies, teardrop drips with bulb
tips, deeper-fluted flavour-toned cupcake wrappers with a sponge rim,
donut glaze drips and chunkier crumbs, crimped tart rims, lattice pies,
slim brownie parchment bases with sunken crackle, cream-bordered
cheesecakes, slimmer boards throughout). The four hand-authored pilots
from improve-pilot-models.py are left untouched.

Inventories (manifest.json, model-inventory.csv, render-inventory.json,
model-review.csv counts) are patched for the rebuilt ids so
scripts/validate_project.py keeps passing. All models remain
representative procedural meshes — owner approval required.
"""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import trimesh  # noqa: E402
from generate_models import ROOT, build_item  # noqa: E402

PILOTS = {"cake-lotus-cake", "cupcake-red-velvet", "brownie-special-fudge-brownie", "donut-oreo"}


def update_inventories(stats_by_id: dict[str, dict]) -> None:
    manifest_path = ROOT / "public/models/manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for row in manifest:
        if row["id"] in stats_by_id:
            row.update(stats_by_id[row["id"]]["manifest"])
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    inv_path = ROOT / "docs/model-inventory.csv"
    with inv_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = reader.fieldnames
    for row in rows:
        if row["id"] in stats_by_id:
            s = stats_by_id[row["id"]]
            row["triangles"], row["bytes"], row["vertices"] = str(s["triangles"]), str(s["bytes"]), str(s["vertices"])
            row["detail_level"] = (
                f"{s['meshParts']} mesh parts; {s['triangles']} triangles; catalogue rebuild — "
                "scripts/improve-catalogue-models.py (shape-level improvements; representative)"
            )
            row["generation_refinement_status"] = (
                "Catalogue rebuild 2026-12-18: shape-level geometry improvements with PBR materials; "
                "representative, owner approval required"
            )
    with inv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    render_path = ROOT / "docs/render-inventory.json"
    renders = json.loads(render_path.read_text(encoding="utf-8"))
    for row in renders:
        if row["id"] in stats_by_id:
            s = stats_by_id[row["id"]]
            row["meshes"] = s["meshParts"]
            row["size"] = s["size"]
            row["center"] = s["center"]
    render_path.write_text(json.dumps(renders, indent=2) + "\n", encoding="utf-8")

    # model-review.csv counts (also repairs the four pilot rows).
    review_path = ROOT / "docs/model-review.csv"
    with review_path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        fields = reader.fieldnames
    manifest_by_id = {row["id"]: row for row in manifest}
    for row in rows:
        if row["id"] in stats_by_id:
            s = stats_by_id[row["id"]]
            row["mesh_parts"], row["triangles"] = str(s["meshParts"]), str(s["triangles"])
        elif row["id"] in PILOTS and row["id"] in manifest_by_id:
            m = manifest_by_id[row["id"]]
            row["mesh_parts"], row["triangles"] = str(m["meshParts"]), str(m["triangles"])
    with review_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    menu = json.loads((ROOT / "src/data/menu.json").read_text(encoding="utf-8"))
    stats_by_id: dict[str, dict] = {}
    for index, item in enumerate(menu["items"]):
        if item["id"] in PILOTS:
            continue
        stats = build_item(item, index)
        path = ROOT / "public" / item["model"].lstrip("/")
        scene = trimesh.load(str(path))
        bounds = scene.bounds
        size = (bounds[1] - bounds[0]).round(4).tolist()
        center = ((bounds[0] + bounds[1]) / 2).round(4).tolist()
        stats_by_id[item["id"]] = {
            **stats,
            "size": size,
            "center": center,
            "manifest": {
                "triangles": stats["triangles"],
                "vertices": stats["vertices"],
                "bytes": stats["bytes"],
                "meshParts": stats["meshParts"],
                "status": "catalogue rebuild — improved representative model; owner approval required",
            },
        }
        print(f"[{index + 1:02d}/81] {item['id']}: {stats['triangles']} triangles, {stats['bytes']} bytes, {stats['meshParts']} parts")
    update_inventories(stats_by_id)
    print(f"inventories updated for {len(stats_by_id)} rebuilt models (+ pilot review counts)")


if __name__ == "__main__":
    main()
