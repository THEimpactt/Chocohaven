#!/usr/bin/env python3
"""Create the centralized menu dataset and its source audit from the supplied screenshots.

The generated src/data/menu.json is the working source of truth for the website.
Visual fields describe representative asset direction only; they are not product claims.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAKES = "Screenshot_2026-12-18-15-22-17-428_com.whatsapp.jpg"
MISC = "Screenshot_2026-12-18-15-22-18-855_com.whatsapp.jpg"
BROWNIES = "Screenshot_2026-12-18-15-22-20-009_com.whatsapp.jpg"
DISPLAY = "Screenshot_2026-12-18-15-22-30-517_com.whatsapp.jpg"
VISIBLE_DATE = "No menu date visible; screenshot filename dated 2026-12-18; status bar shows 3:22"

categories = [
    ("cakes", "Cakes", CAKES),
    ("cup-cakes", "Cup Cakes", MISC),
    ("sundae", "Sundae", MISC),
    ("muffins", "Muffins", MISC),
    ("donuts-mini", "Donuts Mini", MISC),
    ("desserts", "Desserts", MISC),
    ("cookies", "Cookies", MISC),
    ("biscuits", "Biscuits", MISC),
    ("mini-cheese-cakes", "Mini Cheese Cakes", MISC),
    ("brownies", "Brownies", BROWNIES),
    ("dry-cakes", "Dry Cakes", BROWNIES),
]

items: list[dict] = []


def slug(value: str) -> str:
    value = value.lower().replace("&", "and")
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    return value


def add(category: str, serial: str, name: str, variants: list[tuple[str, int]],
        shape: str, base: str, accent: str, topping: str, prompt: str,
        reference: str = "menu name and category only") -> None:
    category_prefix = {
        "cakes": "cake", "cup-cakes": "cupcake", "sundae": "sundae",
        "muffins": "muffin", "donuts-mini": "donut", "desserts": "dessert",
        "cookies": "cookie", "biscuits": "biscuit", "mini-cheese-cakes": "cheesecake",
        "brownies": "brownie", "dry-cakes": "dry-cake",
    }[category]
    item_id = f"{category_prefix}-{slug(name)}"
    source_file = dict((key, value) for key, _, value in categories)[category]
    items.append({
        "id": item_id,
        "category": category,
        "name": name,
        "sourceSerial": serial,
        "variants": [{"label": label, "amount": amount} for label, amount in variants],
        "image": f"/assets/generated/menu/{item_id}.jpg",
        "model": f"/models/{item_id}.glb",
        "imageStatus": "AI-generated representative image — owner approval required",
        "modelStatus": "Procedural 3D representative model — owner approval required",
        "sourceFile": source_file,
        "visual": {
            "shape": shape,
            "baseColor": base,
            "accentColor": accent,
            "topping": topping,
            "prompt": prompt,
            "reference": reference,
        },
    })


def cake(serial: str, name: str, one: int | None, two: int, shape: str = "round-cake",
         base: str = "#6b3e2e", accent: str = "#f4e7d3", topping: str = "minimal",
         prompt: str = "", reference: str = "menu name and category only") -> None:
    variants = ([( "1 Pound", one)] if one is not None else []) + [("2 Pound", two)]
    if not prompt:
        prompt = f"A simple round {name} with smooth frosting and restrained decoration"
    add("cakes", serial, name, variants, shape, base, accent, topping, prompt, reference)


# Cakes — spelling, serials and prices preserved from the clear menu screenshot.
cake("1", "Chocolate Heaven", 750, 1500, base="#b98578", accent="#4a2518", topping="vertical chocolate wafers",
     prompt="A round cake with muted pink-brown frosting and vertical dark chocolate wafer strips around the sides, simple top, no lettering", reference="menu plus display-case photograph")
cake("2", "Dry Fruit Cake", 800, 1600, base="#8a5a35", accent="#d8b47a", topping="chopped dry fruit",
     prompt="A simple round golden-brown dry fruit cake with a sparse chopped dry-fruit topping, no icing letters, no extra decorations")
cake("3", "Chocolate Mousse Cake", 800, 1600, base="#3b2523", accent="#6b4640", topping="smooth ganache",
     prompt="A round dark chocolate mousse cake with smooth matte ganache and a clean minimal top, no shards, no lettering", reference="menu plus display-case photograph")
cake("4", "Coffee cake", None, 1600, base="#eee4d2", accent="#b89a7a", topping="fine piped lines",
     prompt="A round coffee cake with ivory frosting and very fine horizontal piped lines around the sides, minimal top, no lettering", reference="menu plus display-case photograph")
cake("5", "Oreo cake", 800, 1700, base="#f1eadc", accent="#2d2524", topping="chocolate drip and cookie pieces",
     prompt="A round white frosted Oreo cake with a restrained dark chocolate drip and a few sandwich cookie pieces on top, no lettering", reference="menu plus display-case photograph")
cake("6", "Red Velvet cake", 900, 1900, base="#f0e7da", accent="#9e3434", topping="red top border",
     prompt="A round red velvet cake with smooth ivory frosting and a thin deep-red border around the top edge, no other decorations", reference="menu plus display-case photograph")
cake("7", "Dairy milk cake", 900, 2000, base="#9a6a5b", accent="#4b2d26", topping="chocolate buttons",
     prompt="A round milk chocolate cake with smooth brown frosting and a few small chocolate buttons on top, no lettering", reference="menu plus display-case photograph")
cake("8", "Double fudge cake", None, 1900, base="#2f2222", accent="#e5d5bd", topping="chocolate curls",
     prompt="A round double fudge cake with dark ganache and a few pale chocolate curls on top, restrained decoration, no lettering", reference="menu plus display-case photograph")
cake("9", "Kitkat Cake", None, 2000, base="#4a2d25", accent="#b68a55", topping="wafer fingers",
     prompt="A round Kitkat cake with smooth dark chocolate frosting and a few chocolate wafer fingers on top, simple presentation, no logo lettering")
cake("10", "Lotus Cake", 1000, 2200, base="#c58b4d", accent="#f2e5ce", topping="caramel drip and biscuit",
     prompt="A round Lotus cake with caramel-colored sides, a creamy top, subtle caramel drip, one caramelized biscuit and a small amount of biscuit crumb, no other decorations", reference="menu plus composite and display-case photographs")
cake("11", "Malteser Cake", None, 2100, base="#a87955", accent="#e0c39d", topping="malted milk balls",
     prompt="A round Malteser cake with light chocolate frosting and a few malted milk balls on top, minimal decoration, no brand lettering")
cake("12", "Toffee Cake", None, 2100, base="#5a362b", accent="#f0dfc8", topping="toffee and cream",
     prompt="A round toffee cake with dark caramel frosting and a small neat cream topping, simple elegant finish, no lettering", reference="menu plus display-case photograph")
cake("13", "Bounty cake", None, 2300, base="#e8e0d2", accent="#4a3028", topping="coconut and chocolate",
     prompt="A round Bounty cake with white frosting, a little shredded coconut and dark chocolate on top, restrained decoration, no lettering", reference="menu plus display-case photograph")
cake("14", "Nutella cake", None, 2300, base="#5a3429", accent="#8a5a3c", topping="hazelnut swirl",
     prompt="A round Nutella cake with smooth chocolate-hazelnut frosting and a subtle swirled top, no extra decorations, no lettering", reference="menu plus display-case photograph")
cake("15", "Salted Caramel", None, 2300, base="#eee2cd", accent="#b8733f", topping="caramel glaze",
     prompt="A round salted caramel cake with ivory frosting and a smooth caramel glazed top, minimal decoration, no salt crystals, no lettering", reference="menu plus display-case photograph")
cake("16", "Three milk cake", 1100, 2300, base="#e7d7bd", accent="#f5eddf", topping="plain cream",
     prompt="A simple round three milk cake with pale cream frosting and a clean untreated top, no fruit, no nuts, no lettering", reference="menu plus display-case photograph")
cake("17", "Lotus three milk cake", 1100, 2400, base="#b97b45", accent="#ead7b8", topping="caramel glaze",
     prompt="A round Lotus three milk cake with a smooth caramel glaze and pale cream sides, very restrained decoration, no lettering", reference="menu plus display-case photograph")
cake("18", "Dream Cake", 1200, 2500, base="#e8d9c7", accent="#b58b6c", topping="minimal cream",
     prompt="A restrained round cake with neutral cream frosting and a simple smooth top, category-level representative image because the menu gives no flavour or decoration details")
cake("19", "Ferrero Classic", None, 2500, base="#b98a70", accent="#5a3528", topping="hazelnut chocolates",
     prompt="A round Ferrero Classic cake with light milk-chocolate frosting and a few wrapped hazelnut chocolates on top, no brand lettering, minimal decoration")
cake("20", "Kunafa Cake", None, 2500, base="#3d2925", accent="#c58b4d", topping="toasted pastry strands",
     prompt="A round Kunafa cake with dark chocolate frosting and a small neat portion of crisp golden pastry strands on top, no lettering", reference="menu plus display-case photograph")
cake("21", "Pistachio three milk cake", None, 2700, base="#a8ad7a", accent="#e5ddc4", topping="pistachio crumb",
     prompt="A round pistachio three milk cake with muted pistachio-green frosting and a little fine pistachio crumb on top, no other decorations", reference="menu plus display-case photograph")
cake("22", "Raffaello cake", None, 2600, base="#8a624d", accent="#f1e7d7", topping="cream swirl and coconut",
     prompt="A round Raffaello cake with light brown frosting, a neat white cream swirl and a subtle coconut finish, no extra decorations, no lettering", reference="menu plus display-case photograph")
cake("26", "Creamy Marble cake", None, 2550, base="#eee5d7", accent="#3b2a27", topping="chocolate lattice",
     prompt="A round creamy marble cake with ivory frosting and a thin dark-chocolate lattice across the top, simple sides, no lettering", reference="menu plus display-case photograph")
cake("24", "Golden Honey Cake", None, 2800, base="#f0e5d2", accent="#c8923e", topping="honey glaze",
     prompt="A round Golden Honey cake with ivory frosting and a subtle golden honey glaze on top, minimal decoration, no lettering", reference="menu plus display-case photograph")
cake("25", "Ferrero Rocher Cake", None, 3000, base="#5a382c", accent="#c7a26d", topping="hazelnut chocolates",
     prompt="A round Ferrero Rocher cake with dark milk-chocolate frosting and a few hazelnut chocolates on top, restrained decoration, no brand lettering")

# Cup Cakes
cupcakes = [
    ("1", "Ferrero Rocher", "#5a382c", "#d4b28a", "hazelnut chocolate", "A chocolate cupcake with a neat cream swirl and one hazelnut chocolate on top"),
    ("2", "Nutella", "#6a4132", "#3e2722", "hazelnut swirl", "A chocolate cupcake with a smooth chocolate-hazelnut frosting swirl, no extra toppings"),
    ("3", "Red Velvet", "#8f3538", "#f0e4d5", "red crumb and cream", "A red velvet cupcake with pale frosting and a small amount of red cake crumb on top"),
    ("4", "Caramel", "#c18a52", "#eee0c8", "caramel swirl", "A golden cupcake with a smooth caramel frosting swirl, no extra toppings"),
    ("5", "Lotus Biscoff", "#b77b45", "#ead9bd", "biscuit crumb", "A caramel cupcake with pale frosting and a small caramelized biscuit crumb topping"),
    ("6", "Oreo cookie", "#3b2d2a", "#eee5d7", "cookie pieces", "A cookies-and-cream cupcake with pale frosting and a few dark sandwich cookie pieces"),
    ("7", "Cadbury", "#5a3429", "#7a4a38", "chocolate swirl", "A chocolate cupcake with a simple milk-chocolate frosting swirl, no brand lettering"),
    ("8", "Lite coffee", "#b89a7d", "#e9dcc8", "coffee cream", "A light coffee cupcake with a pale coffee-cream frosting swirl, no extra toppings"),
]
for serial, name, base, accent, topping, prompt in cupcakes:
    add("cup-cakes", serial, name, [("", 200)], "cupcake", base, accent, topping, prompt + ", single cupcake, clean warm-white background")

# Sundae — preserve source spelling, including 'Nutell'.
sundaes = [
    ("1", "Galaxy", "#4a2d27", "#2e2020", "chocolate sauce", "A glass sundae with vanilla ice cream and dark chocolate sauce, simple spoon"),
    ("2", "Nutell", "#5a382c", "#5a382c", "hazelnut chocolate", "A glass sundae with ice cream and chocolate-hazelnut sauce, minimal topping"),
    ("3", "Three milk", "#eee2cd", "#c69a6b", "cream and caramel", "A glass sundae with pale cream and a light caramel drizzle, no fruit"),
    ("4", "Lotus three milk", "#c18a52", "#b77b45", "caramel and biscuit", "A glass sundae with cream, caramel drizzle and a small biscuit crumb topping"),
    ("5", "Red velvet", "#8f3538", "#f0e4d5", "red cake and cream", "A glass sundae with cream and small red velvet cake pieces"),
    ("6", "Lotus Biscoff", "#b77b45", "#b77b45", "caramel and biscuit", "A glass sundae with caramel sauce and caramelized biscuit pieces"),
    ("7", "Salted caramel", "#c18a52", "#b8733f", "caramel sauce", "A glass sundae with vanilla ice cream and smooth salted caramel sauce, no salt crystals"),
]
for serial, name, base, accent, topping, prompt in sundaes:
    add("sundae", serial, name, [("", 350)], "sundae", base, accent, topping, prompt + ", clean warm-white background")

# Muffins
muffins = [
    ("1", "Chocolate chip", "#8a5a35", "#3b2724", "chocolate chips", "A golden chocolate-chip muffin with visible chocolate chips"),
    ("2", "Nutella", "#a87345", "#5a382c", "hazelnut swirl", "A golden muffin with a subtle chocolate-hazelnut swirl on top"),
    ("3", "Banana", "#c79a58", "#e0bc7a", "plain golden top", "A simple golden banana muffin with a lightly cracked top, no nuts"),
    ("4", "Blueberry", "#b98a58", "#4c5068", "blueberries", "A golden blueberry muffin with visible blueberries in the crumb and on top"),
]
for serial, name, base, accent, topping, prompt in muffins:
    add("muffins", serial, name, [("", 170)], "muffin", base, accent, topping, prompt + ", single muffin, clean warm-white background")

# Mini donuts
mini_donuts = [
    ("1", "Ferrero Rocher", "#5a382c", "#c7a26d", "hazelnut chocolate", "A mini ring donut with milk-chocolate glaze and a little chopped hazelnut chocolate"),
    ("2", "Lotus", "#b77b45", "#e7d3b3", "caramel biscuit", "A mini ring donut with caramel glaze and a little caramelized biscuit crumb"),
    ("3", "Oreo", "#eee5d7", "#332927", "cookie pieces", "A mini ring donut with white icing and dark sandwich cookie crumbs"),
    ("4", "Plain chocolate", "#4a2d27", "#2f2220", "chocolate glaze", "A mini ring donut with a plain smooth chocolate glaze, no toppings"),
    ("5", "Kitkat", "#5a382c", "#b68a55", "wafer pieces", "A mini ring donut with chocolate glaze and a few small wafer pieces, no logo lettering"),
    ("6", "Pista", "#a8ad7a", "#e5ddc4", "pistachio crumb", "A mini ring donut with pale pistachio icing and fine pistachio crumbs"),
    ("7", "Glazed", "#d7a45f", "#f2e5cf", "sugar glaze", "A classic mini ring donut with a thin translucent sugar glaze"),
    ("8", "Red velvet", "#8f3538", "#e8d7c7", "red glaze", "A mini ring donut with muted red velvet icing and a plain finish"),
]
for serial, name, base, accent, topping, prompt in mini_donuts:
    add("donuts-mini", serial, name, [("", 180)], "donut", base, accent, topping, prompt + ", clean warm-white background")

# Desserts
desserts = [
    ("1", "Molten Lava Cup", "#3b2724", "#6b3e2e", "molten chocolate", "lava-cup", "A small chocolate molten lava cake in a simple ramekin with a soft molten center, no ice cream"),
    ("2", "Truffle chocolate Tart", "#4a2d27", "#b98a58", "chocolate truffle", "tart", "A small round chocolate truffle tart with a crisp pastry shell and smooth dark filling"),
    ("3", "Walnut Tart", "#b98a58", "#6b4a2e", "walnuts", "tart", "A small round walnut tart with a golden pastry shell and whole and chopped walnuts"),
    ("4", "Apple Pie", "#c7934f", "#e0bc7a", "apple filling", "pie", "A small classic apple pie with a golden vented pastry top, no lattice"),
    ("5", "Golden Honey Slice", "#d5a34f", "#f0d58a", "honey layers", "slice", "A neat rectangular golden honey slice with thin layered pastry and a glossy honey top"),
    ("6", "Eclair (cream puff)", "#6b4530", "#f0e4d5", "cream filling", "eclair", "A chocolate-topped eclair with a visible cream filling, simple oblong pastry"),
    ("7", "Cream Roll", "#d5a45f", "#f2e7d7", "cream filling", "roll", "A golden cream roll pastry with a visible spiral of pale cream at one end"),
    ("8", "Macaroons", "#d8b9a5", "#f0e4d5", "neutral filling", "macaroons", "Three plain almond-colored macaroons with neutral filling, no artificial bright colors, no flavor claims"),
]
for serial, name, base, accent, topping, shape, prompt in desserts:
    add("desserts", serial, name, [("", {"1":300,"2":180,"3":180,"4":350,"5":380,"6":250,"7":150,"8":200}[serial])], shape, base, accent, topping, prompt + ", clean warm-white background")

# Cookies
cookies = [
    ("1", "Nutella filled", 280, "#b98552", "#4a2d27", "hazelnut filling", "A round golden cookie with a visible chocolate-hazelnut filling center"),
    ("2", "Lotus filled", 280, "#b98552", "#b77b45", "caramel biscuit filling", "A round golden cookie with a visible caramel biscuit filling center"),
    ("3", "Red velvet", 280, "#8f3538", "#b85b5b", "red crackled crumb", "A plain red velvet cookie with a softly crackled top, no chips or icing"),
    ("4", "Choco Chip", 280, "#c7934f", "#3b2724", "chocolate chips", "A golden chocolate-chip cookie with visible dark chocolate chips"),
    ("5", "Smile shape cookie", 150, "#d5a45f", "#b77b45", "smile shape", "A plain golden shortbread cookie shaped like a simple smiling face, no icing and no text"),
]
for serial, name, price, base, accent, topping, prompt in cookies:
    add("cookies", serial, name, [("", price)], "smile-cookie" if serial == "5" else "cookie", base, accent, topping, prompt + ", clean warm-white background")

# Biscuits
biscuits = [
    ("1", "Mix (1 Kg)", 1500, "#c7934f", "#6b4530", "assorted plain biscuits", "biscuit-mix", "A neat assortment of plain golden tea biscuits and simple cookies, no packaging and no text"),
    ("2", "Sugar Free oats rusk (1 Kg)", 1700, "#c49a62", "#e0bc7a", "oat rusk slices", "rusk", "A small pile of golden sliced oat rusk with a coarse crisp crumb, no packaging and no text"),
    ("3", "Special Biscuit (1 Kg)", 1700, "#d0a05c", "#b77b45", "simple tea biscuits", "biscuit-mix", "A neat pile of simple round golden tea biscuits, category-level representative image, no packaging and no text"),
]
for serial, name, price, base, accent, topping, shape, prompt in biscuits:
    add("biscuits", serial, name, [("1 Kg", price)], shape, base, accent, topping, prompt + ", clean warm-white background")

# Mini cheesecakes
cheesecakes = [
    ("1", "Lotus cheese", "#e7d4b5", "#b77b45", "caramel biscuit", "A mini round cheesecake with caramel topping and caramelized biscuit crumbs"),
    ("2", "Strawberry cheese", "#eee0cf", "#a83f45", "strawberry", "A mini round cheesecake with a simple strawberry topping"),
    ("3", "Blueberry cheese cake", "#eee0cf", "#4c5068", "blueberries", "A mini round cheesecake with a simple blueberry topping"),
]
for serial, name, base, accent, topping, prompt in cheesecakes:
    add("mini-cheese-cakes", serial, name, [("", 400)], "cheesecake", base, accent, topping, prompt + ", clean warm-white background")

# Brownies
brownies = [
    ("1", "Cadbury", 180, "#3b2724", "#6b3e2e", "chocolate drizzle", "A square fudgy chocolate brownie with a simple chocolate drizzle, no brand lettering"),
    ("2", "Nutella Belgian", 180, "#4a2d27", "#8a5a3c", "hazelnut swirl", "A square Belgian-style brownie with a chocolate-hazelnut swirl on top"),
    ("3", "Hershey's Fudge", 180, "#352321", "#5a382c", "fudge drizzle", "A square fudgy brownie with a smooth dark chocolate drizzle, no brand lettering"),
    ("4", "Special Fudge Brownie", 250, "#352321", "#6b3e2e", "dense fudge crumb", "A thick square special fudge brownie with a dense crumb and crackled top, no extra toppings"),
    ("5", "Special Nutella Brownie", 250, "#3b2724", "#8a5a3c", "hazelnut swirl", "A thick square brownie with a generous chocolate-hazelnut swirl, no other toppings"),
]
for serial, name, price, base, accent, topping, prompt in brownies:
    add("brownies", serial, name, [("", price)], "brownie", base, accent, topping, prompt + ", clean warm-white background")

# Dry cakes
dry_cakes = [
    ("1", "Vanilla", "#d8b77a", "#f0d58a", "plain crumb", "A simple round vanilla dry cake with a plain golden crumb, no icing"),
    ("2", "Chocolate", "#5a382c", "#3b2724", "chocolate crumb", "A simple round chocolate dry cake with a plain dark crumb, no icing"),
    ("3", "Fruit Cake", "#8a5a35", "#d8b47a", "mixed dry fruit", "A simple round fruit dry cake with visible mixed dry fruit in the crumb, no icing"),
    ("4", "Banana Cake", "#c79a58", "#e0bc7a", "golden crumb", "A simple round banana dry cake with a golden crumb, no icing and no nuts"),
    ("5", "Date cake", "#6b4530", "#3b2724", "date pieces", "A simple round date dry cake with a dark moist-looking crumb and visible date pieces, no icing"),
]
for serial, name, base, accent, topping, prompt in dry_cakes:
    add("dry-cakes", serial, name, [("", 300)], "dry-cake", base, accent, topping, prompt + ", clean warm-white background")

# Validate source coverage and unique IDs/paths.
assert len(items) == 81, len(items)
assert len({item["id"] for item in items}) == len(items)
expected_counts = {"cakes":25,"cup-cakes":8,"sundae":7,"muffins":4,"donuts-mini":8,"desserts":8,"cookies":5,"biscuits":3,"mini-cheese-cakes":3,"brownies":5,"dry-cakes":5}
actual_counts = {key: sum(item["category"] == key for item in items) for key, _, _ in categories}
assert actual_counts == expected_counts, actual_counts

menu = {
    "business": {
        "name": "Choco Haven Bake Shop",
        "shortName": "Choco Haven",
        "phoneDisplay": "+92 309 125 1133",
        "phoneHref": "+923091251133",
        "whatsapp": "923091251133",
        "currency": "Rs",
        "currencyNote": "Rs confirmed in project conversation on 2026-12-18; display tags show Rs. and menu pages show bare numerals.",
        "imageNotice": "Menu images and 3D models are representative visuals. Confirm the actual design, ingredients, availability and price when ordering.",
    },
    "categories": [{"id": key, "name": name, "sourceFile": source} for key, name, source in categories],
    "items": items,
}
(ROOT / "src/data").mkdir(parents=True, exist_ok=True)
(ROOT / "src/data/menu.json").write_text(json.dumps(menu, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# Source audit: one row per item/variant, plus display-case observations.
audit_rows = []
for item in items:
    for variant in item["variants"]:
        audit_rows.append({
            "category": item["category"], "source_serial": item["sourceSerial"],
            "item_name": item["name"], "variant": variant["label"] or "Not stated",
            "observed_price": variant["amount"], "selected_price": variant["amount"],
            "currency": "Rs (confirmed in project conversation 2026-12-18)", "source_file": item["sourceFile"],
            "visible_date": VISIBLE_DATE, "status": "verified from supplied source",
            "selection_rule": "Clear menu price; no like-for-like conflict applied",
            "notes": "Menu facts confirmed in project conversation 2026-12-18; current availability must be confirmed at order time",
        })
    # Preserve unavailable cake sizes as audited dashes without publishing them as products.
    if item["category"] == "cakes" and len(item["variants"]) == 1 and item["variants"][0]["label"] == "2 Pound":
        audit_rows.append({
            "category": item["category"], "source_serial": item["sourceSerial"],
            "item_name": item["name"], "variant": "1 Pound", "observed_price": "—",
            "selected_price": "Not offered in working menu", "currency": "Rs (confirmed in project conversation 2026-12-18)",
            "source_file": item["sourceFile"], "visible_date": VISIBLE_DATE,
            "status": "verified from supplied source", "selection_rule": "Dash preserved; no price inferred",
            "notes": "No 1 Pound price is stated",
        })

# Clear display-tag readings. Size/weight is absent, so these are not silently treated as like-for-like.
display_observations = [
    ("Chocolate Heaven", "750; 1500"), ("Chocolate Mousse Cake", "800; 1600"),
    ("Three milk cake", "1100; 2300"), ("Lotus Cake", "1000; 2000"),
    ("Red Velvet cake", "900; 1900"), ("Dairy milk cake", "900"),
    ("Oreo cake", "800; 1700"), ("Coffee cake", "1600"),
    ("Kunafa Cake", "2500"), ("Kitkat Cake", "2000"), ("Nutella cake", "2300"),
    ("Salted Caramel", "2300"), ("Double fudge cake", "1900"), ("Bounty cake", "2300"),
    ("Lotus three milk cake", "2400"), ("Pistachio three milk cake", "2700"),
    ("Ferrero Classic", "2500"), ("Toffee Cake", "2100"), ("Creamy Marble cake", "2550"),
]
working_by_name = {item["name"]: item for item in items}
for name, prices in display_observations:
    item = working_by_name.get(name)
    audit_rows.append({
        "category": "cakes", "source_serial": item["sourceSerial"] if item else "",
        "item_name": name, "variant": "Size/weight not stated on tag",
        "observed_price": prices, "selected_price": "See working menu; no automatic replacement",
        "currency": "Rs", "source_file": DISPLAY, "visible_date": VISIBLE_DATE,
        "status": "partially legible" if name in {"Salted Caramel", "Dairy milk cake", "Red Velvet cake"} else "verified from supplied source",
        "selection_rule": "Not compared like-for-like because display tag omits size/weight",
        "notes": ("Clearly readable after conservative enhancement. " if name == "Ferrero Classic" else "") +
                 "Menu facts confirmed in project conversation 2026-12-18; display-tag size/weight remains unstated and no like-for-like mapping is inferred",
    })

with (ROOT / "docs/menu-source-audit.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(audit_rows[0].keys()))
    writer.writeheader(); writer.writerows(audit_rows)

with (ROOT / "docs/image-generation-plan.csv").open("w", newline="", encoding="utf-8") as handle:
    fields = ["id", "category", "name", "source_file", "reference", "prompt", "output_path", "approval_status"]
    writer = csv.DictWriter(handle, fieldnames=fields); writer.writeheader()
    for item in items:
        writer.writerow({
            "id": item["id"], "category": item["category"], "name": item["name"],
            "source_file": item["sourceFile"], "reference": item["visual"]["reference"],
            "prompt": item["visual"]["prompt"] + ". Professional natural commercial food photography, three-quarter view, clean warm off-white seamless background, soft natural contact shadow, realistic texture, consistent scale and framing, square composition, no text, no logos, no watermark, no props except those named. Representative image only.",
            "output_path": item["image"], "approval_status": "Pending owner approval",
        })

print(f"Wrote {len(items)} items in {len(categories)} categories")
print(actual_counts)
print(f"Audit rows: {len(audit_rows)}")
