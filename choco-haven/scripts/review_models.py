#!/usr/bin/env python3
"""Write the final itemized visual-review and owner-blocker register for all 81 GLBs."""
from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parents[1]
menu = json.loads((ROOT / "src/data/menu.json").read_text(encoding="utf-8"))
manifest = {row["id"]: row for row in json.loads((ROOT / "public/models/manifest.json").read_text(encoding="utf-8"))}

# These are visual refinements observed in the final contact sheets, not product facts.
specific = {
    "cake-dry-fruit-cake": "The rejected AI image is not used; the procedural fruit distribution is sparse and still needs an actual product reference.",
    "cake-red-velvet-cake": "The rejected AI image is not used; the ivory side/red-border interpretation needs owner comparison with the actual cake.",
    "cake-double-fudge-cake": "Chocolate curls are simplified loops; refine against the actual topping if exact depiction is required.",
    "cake-kitkat-cake": "Wafer-finger quantity and arrangement are presentational, not verified product details.",
    "cake-lotus-three-milk-cake": "The pale glaze is subtle in the final render; confirm color, coverage and decoration against the actual cake.",
    "cake-dream-cake": "The source gives no flavor or decoration detail; the restrained generic cake is deliberately not an exact design.",
    "sundae-galaxy": "Dark sauce is visible, but its coverage and the actual product presentation remain unverified.",
    "sundae-nutell": "Its dark-sauce presentation is similar to Galaxy; a product reference is needed to distinguish the actual items.",
    "sundae-red-velvet": "The pale sauce has low contrast and the red cake pieces are sparse; refine with an actual product reference.",
    "donut-glazed": "Sugar-glaze color/opacity is simplified and needs comparison with the actual donut.",
    "dessert-molten-lava-cup": "The molten center is represented only from the top; no cutaway or actual serving presentation is verified.",
    "dessert-apple-pie": "The vent pattern is presentational and is not a verified depiction of the shop's pie.",
    "dessert-golden-honey-slice": "The layered pastry structure is simplified; actual layer count and texture are unverified.",
    "dessert-eclair-cream-puff": "Cream is now visible, but the pastry/filling geometry remains simplified.",
    "dessert-macaroons": "Shells and filling are simplified; the three-piece arrangement is presentational, not serving-count information.",
    "cookie-lotus-filled": "Cookie and caramel-filling colors are close; confirm filling color and layer thickness against the actual cookie.",
    "biscuit-mix-1-kg": "The assortment and piece count are presentational only; actual 1 Kg contents are not supplied.",
    "biscuit-special-biscuit-1-kg": "The stacked tea-biscuits are distinct from Mix, but actual recipe, shape and 1 Kg contents are unverified.",
    "cheesecake-strawberry-cheese": "Strawberry geometry is simplified; actual topping and portion presentation require reference.",
    "brownie-special-fudge-brownie": "Crackle/crumb texture is concentrated and simplified; refine against the actual brownie if required.",
    "dry-cake-vanilla": "Crumb texture is subtle and the actual crumb structure is unavailable.",
    "dry-cake-chocolate": "Crumb texture is subtle and the actual crumb structure is unavailable.",
    "dry-cake-fruit-cake": "Fruit type and distribution are not verified by an item-specific reference.",
    "dry-cake-banana-cake": "Crumb color/texture is representative; actual crumb structure is unavailable.",
    "dry-cake-date-cake": "Date pieces and their distribution are representative, not verified product details.",
}

rows = []
for index, item in enumerate(menu["items"]):
    stats = manifest[item["id"]]
    reference = item["visual"]["reference"]
    if reference == "menu name and category only":
        general = "No item-specific product photograph or model was supplied; actual geometry, colors, decoration and portion presentation need an owner reference."
        coverage = "Menu name/category only"
    else:
        general = "The supplied display/composite photograph is not a verified one-to-one product reference; the owner must confirm the exact design."
        coverage = "Broad display/composite reference; not one-to-one verified"
    note = specific.get(item["id"])
    blocker = general + (" " + note if note else "")
    rows.append({
        "id": item["id"], "menu_item": item["name"], "category": item["category"],
        "model_path": item["model"], "mesh_parts": stats["meshParts"], "triangles": stats["triangles"],
        "technical_file_check": "PASS — non-empty procedural GLB with PBR materials; no image-plane substitute",
        "visual_review_status": "Refinement + owner reference required" if note else "Owner reference/approval required",
        "reference_coverage": coverage, "explicit_blocker": blocker,
        "approval_status": "PENDING — not owner-approved and not verified as the exact product",
        "final_render_path": f"/assets/renders/{item['id']}.jpg",
        "contact_sheet": f"contact-sheets/contact-sheet-{index // 12 + 1:02d}.jpg",
    })

with (ROOT / "docs/model-review.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)

lines = [
    "# Final 3D visual review and explicit blockers",
    "",
    "**Review date:** 2026-12-18  ",
    "**Technical coverage:** 81/81 non-empty item-specific procedural GLBs; 81/81 final renders.  ",
    "**Quality/owner acceptance:** **NOT GRANTED.** These are stylized representative meshes, not verified reproductions of the shop's products.",
    "",
    "The final contact sheets were inspected after the last full regeneration. Earlier geometry issues were corrected, including hidden filled-cookie layers, donut glaze coverage, sundae sauce caps/drips, distinct biscuit assortments, visible eclair filling, and dry-cake crumb detailing. This does not establish exact product accuracy or owner approval.",
    "",
    "Sixty-two items have only a menu name/category as visual reference. The other nineteen have broad display/composite references, not verified one-to-one product models. Every item therefore retains an explicit blocker below. `Refinement + owner reference required` also records a specific issue seen in the final render.",
    "",
    "Final review sheets: " + ", ".join(f"[sheet {i}](contact-sheets/contact-sheet-{i:02d}.jpg)" for i in range(1, 8)) + ".",
    "",
    "The machine-readable register is [`model-review.csv`](model-review.csv). Technical mesh/inventory validation is separate from this visual acceptance review.",
    "",
    "| # | Item | Category | Visual status | Explicit remaining blocker |",
    "|---:|---|---|---|---|",
]
for index, row in enumerate(rows, 1):
    lines.append(f"| {index} | {row['menu_item']} | {row['category']} | {row['visual_review_status']} | {row['explicit_blocker']} |")
lines += [
    "",
    "## Viewer architecture delivered independently of acceptance",
    "",
    "The `/3d-menu` route lazy-loads each GLB only when selected, clones the cached scene, frames the camera, supports drag/keyboard rotation, zoom, reset, previous/next navigation, size-aware WhatsApp enquiries, exact scroll restoration, and a static-poster/no-WebGL fallback. Off-screen rendering is paused and model resources are reference-counted for disposal during switches and StrictMode remounts. These technical capabilities are tested; they do not resolve the product-reference and owner-approval blockers above.",
    "",
]
(ROOT / "docs/model-review.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {len(rows)} itemized reviews; {len(specific)} have additional render-specific refinements")
