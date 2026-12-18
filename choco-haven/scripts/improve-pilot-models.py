#!/usr/bin/env python3
"""Pilot Phase-1 model upgrades (master brief Section 5).

Rebuilds four representative GLBs to a higher standard than the original
bulk procedural set, using the same Builder/PBR export conventions so the
existing viewer, manifest and validation inventories stay consistent:

1. cake-lotus-cake            round decorated cake (hero item; IG reference:
                              "A Slice of Lotus Heaven" / "Lotus Love")
2. cupcake-red-velvet         cupcake (IG reference: "Why Every Bite Feels
                              Special" red velvet cupcake)
3. brownie-special-fudge-brownie  brownie (the crude baseline defect in
                              .inspection/site-desktop-3d.png)
4. donut-oreo                 donut (bonus form; IG "Donuts Crave" /
                              "Glaze of Donut Heaven")

Key fixes vs. the originals: cosmetic oversized boards/parchment removed,
flatter crackle detail instead of raised "worm" drizzle tubes, teardrop
caramel drips hugging the cake side, a fluted red wrapper matching the
Instagram cupcake, and matte fudge materials. All four remain
*representative* models pending owner approval (see docs/model-review.csv);
the other 77 models are unchanged and still pending the same workflow.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import numpy as np
import trimesh

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generate_models import ROOT, Builder, jitter, lathe, mix_color, superellipsoid, torus, torus_half  # noqa: E402

PILOTS = ["cake-lotus-cake", "cupcake-red-velvet", "brownie-special-fudge-brownie", "donut-oreo"]


def thin_board(b: Builder, radius: float, color: str = "#e6d7bd") -> None:
    b.cylinder(radius, 0.045, color, 0.023, sections=72, roughness=0.7, name="slim-board")
    b.ring(radius * 0.97, 0.012, mix_color(color, "#b98a55", 0.35), 0.048, roughness=0.5, name="board-edge")


def lotus_cake(b: Builder) -> None:
    thin_board(b, 1.05)
    # Caramel sponge base, ivory cream upper side (matches the IG Lotus cakes).
    sponge = jitter(trimesh.creation.cylinder(radius=0.92, height=0.34, sections=96), 0.0012, 41)
    b.add(sponge, "#c98a4b", 0.045 + 0.17, roughness=0.88, name="lotus-sponge")
    cream = jitter(trimesh.creation.cylinder(radius=0.935, height=0.46, sections=96), 0.0012, 42)
    b.add(cream, "#f6ecd9", 0.045 + 0.34 + 0.23, roughness=0.52, name="lotus-cream-side")
    top_z = 0.045 + 0.34 + 0.46  # 0.845
    # Glossy caramel glaze cap.
    b.cylinder(0.945, 0.07, "#c47a2c", top_z + 0.02, sections=96, roughness=0.26, name="lotus-glaze-top")
    # Teardrop drips hugging the cream side.
    for i in range(22):
        angle = 2 * math.pi * i / 22 + b.rng.uniform(-0.05, 0.05)
        length = b.rng.uniform(0.16, 0.40)
        x, y = 0.945 * math.cos(angle), 0.945 * math.sin(angle)
        b.sphere(0.038, "#c47a2c", top_z - length / 2 + 0.06, (x, y),
                 scale=(1.0, 1.0, length / 0.076), roughness=0.26, name="lotus-drip")
        b.sphere(0.042, "#c47a2c", top_z - length + 0.06, (x, y), scale=(1, 1, 1.25),
                 roughness=0.26, name="lotus-drip-tip")
    # Biscuit crumb sprinkled on the glaze.
    b.crumbs("#b5793a", top_z + 0.065, 0.78, 30, 0.030)
    # One caramelised biscuit, angled, with an incised grid.
    angle = 0.5
    cx, cy = 0.10, 0.05
    biscuit = superellipsoid((0.62, 0.44, 0.075), exponent=0.30, u_segments=40, v_segments=14)
    rotation = trimesh.transformations.rotation_matrix(angle, [0, 0, 1])
    b.add(biscuit, "#9a5f2e", top_z + 0.105, (cx, cy), rotate=rotation, roughness=0.82, name="lotus-biscuit")

    def bp(x: float, y: float) -> tuple[float, float, float]:
        return (cx + x * math.cos(angle) - y * math.sin(angle),
                cy + x * math.sin(angle) + y * math.cos(angle), top_z + 0.142)

    for k in range(-2, 3):
        b.between(bp(-0.22, k * 0.075), bp(0.22, k * 0.075), 0.007, "#6f421f", 0.85, "biscuit-groove")
        b.between(bp(k * 0.095, -0.14), bp(k * 0.095, 0.14), 0.007, "#6f421f", 0.85, "biscuit-groove")


def red_velvet_cupcake(b: Builder) -> None:
    # Fluted red wrapper (IG "SPECIAL" cupcake), slim gold disc underneath.
    b.cylinder(0.60, 0.035, "#e6d7bd", 0.018, sections=64, roughness=0.65, name="cupcake-disc")
    wrapper = lathe([(0.34, 0.035), (0.37, 0.07), (0.50, 0.56), (0.535, 0.62)], segments=72, ridge=0.075)
    b.add(wrapper, "#a31621", roughness=0.62, name="red-wrapper")
    # Thin red sponge rim visible above the wrapper.
    b.cylinder(0.505, 0.07, "#9e1b26", 0.645, sections=72, roughness=0.85, name="red-sponge-rim")
    # Tall smooth ivory swirl.
    b.swirl("#fbf6ee", 0.70, 0.47, 0.60, 0.125, 2.3)
    b.sphere(0.15, "#fbf6ee", 1.34, (0.04, 0.0), scale=(1.0, 1.0, 1.35), roughness=0.5, name="frosting-tip")
    # Red velvet crumbs on the peak and a few on the swirl shoulders.
    b.crumbs("#b01a24", 1.42, 0.20, 14, 0.032)
    for i in range(6):
        a = i * 2 * math.pi / 6 + 0.4
        b.sphere(0.032, "#b01a24", 1.02, (0.34 * math.cos(a), 0.34 * math.sin(a)),
                 scale=(1.2, 0.8, 0.5), roughness=0.9, name="velvet-crumb")


def fudge_brownie(b: Builder) -> None:
    # Slim cream base that follows the brownie footprint (no floating slab).
    b.box((1.48, 1.34, 0.03), "#e8dcc6", 0.015, roughness=0.85, name="brownie-base")
    body = superellipsoid((1.32, 1.20, 0.62), exponent=0.24, u_segments=56, v_segments=28)
    body = jitter(body, 0.004, 77)
    b.add(body, "#452a24", 0.03 + 0.31, roughness=0.95, name="brownie-body")
    top = superellipsoid((1.28, 1.16, 0.07), exponent=0.32, u_segments=56, v_segments=14)
    top = jitter(top, 0.003, 78)
    b.add(top, "#56362c", 0.66, roughness=0.85, name="brownie-crackle-top")
    # Short, flat, sparse crackle lines sunk into the top (not raised tubes).
    for _ in range(9):
        x, y = b.rng.uniform(-0.38, 0.30), b.rng.uniform(-0.32, 0.32)
        angle = b.rng.uniform(0, math.pi)
        dx, dy = 0.09 * math.cos(angle), 0.09 * math.sin(angle)
        b.between((x, y, 0.697), (x + dx, y + dy, 0.697), 0.006, "#7a523f", 0.9, "brownie-crackle")
    b.crumbs("#2a1712", 0.695, 0.48, 20, 0.016)


def oreo_donut(b: Builder) -> None:
    b.add(torus(0.52, 0.255, 72, 20), "#d29a55", 0.27, roughness=0.82, name="donut-dough")
    glaze = torus_half(0.52, 0.262, 72, 14)
    b.add(glaze, "#f5efe4", 0.275, scale=(1.02, 1.02, 1.03), roughness=0.34, name="donut-white-glaze")
    # Short glaze drips on the outer edge.
    for i in range(12):
        a = 2 * math.pi * i / 12 + 0.2
        b.sphere(0.045, "#f5efe4", 0.34, (0.755 * math.cos(a), 0.755 * math.sin(a)),
                 scale=(1, 1, 1.9), roughness=0.34, name="glaze-drip")
    # Cookie crumbs seated on the torus surface.
    for _ in range(30):
        a = b.rng.uniform(0, 2 * math.pi)
        dr = b.rng.uniform(-0.13, 0.13)
        r = 0.52 + dr
        z = 0.275 + math.sqrt(max(0.255 ** 2 - dr ** 2, 0.001)) + 0.012
        b.box((0.085, 0.055, 0.032), "#241d1b", z, (r * math.cos(a), r * math.sin(a)),
              angle=a, roughness=0.85, name="oreo-crumb")
    # Two mini sandwich cookies resting on top, tilted toward the viewer.
    for (x, y, tilt) in [(0.30, -0.28, 0.9), (-0.34, 0.22, 1.15)]:
        cookie = trimesh.creation.cylinder(radius=0.115, height=0.045, sections=40)
        rotation = trimesh.transformations.rotation_matrix(tilt, [1, 0, 0])
        cream = trimesh.creation.cylinder(radius=0.105, height=0.014, sections=40)
        b.add(cookie, "#241d1b", 0.56, (x, y), rotate=rotation, roughness=0.85, name="mini-oreo")
        b.add(cream, "#f1ead9", 0.575, (x, y), rotate=rotation, roughness=0.7, name="mini-oreo-cream")


BUILDERS = {
    "cake-lotus-cake": lotus_cake,
    "cupcake-red-velvet": red_velvet_cupcake,
    "brownie-special-fudge-brownie": fudge_brownie,
    "donut-oreo": oreo_donut,
}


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
                f"{s['meshParts']} mesh parts; {s['triangles']} triangles; pilot rebuild — "
                "scripts/improve-pilot-models.py (Instagram-referenced, representative)"
            )
            row["generation_refinement_status"] = (
                "Pilot rebuild 2026-12-18: hand-authored procedural geometry with PBR materials "
                "from Instagram references; representative, owner approval required"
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


def main() -> None:
    menu = json.loads((ROOT / "src/data/menu.json").read_text(encoding="utf-8"))
    by_id = {item["id"]: item for item in menu["items"]}
    stats_by_id: dict[str, dict] = {}
    for index, pilot_id in enumerate(PILOTS):
        item = by_id[pilot_id]
        builder = Builder(5000 + index * 17)
        BUILDERS[pilot_id](builder)
        path = ROOT / "public" / item["model"].lstrip("/")
        stats = builder.normalize_and_export(path)
        scene = trimesh.load(str(path))
        bounds = scene.bounds
        size = (bounds[1] - bounds[0]).round(4).tolist()
        center = ((bounds[0] + bounds[1]) / 2).round(4).tolist()
        stats_by_id[pilot_id] = {
            **stats,
            "size": size,
            "center": center,
            "manifest": {
                "triangles": stats["triangles"],
                "vertices": stats["vertices"],
                "bytes": stats["bytes"],
                "meshParts": stats["meshParts"],
                "status": "pilot rebuild — Instagram-referenced representative model; owner approval required",
            },
        }
        print(f"{pilot_id}: {stats['triangles']} triangles, {stats['bytes']} bytes, {stats['meshParts']} parts, size={size}")
    update_inventories(stats_by_id)
    print("inventories updated for", ", ".join(PILOTS))


if __name__ == "__main__":
    main()
