#!/usr/bin/env python3
"""Generate distinct, lazy-loadable procedural GLB models for every menu item.

These are genuine 3D meshes with PBR materials, not image planes. They are representative
assets and require owner review against the actual products before production launch.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
import trimesh
from trimesh.visual.material import PBRMaterial

ROOT = Path(__file__).resolve().parents[1]
MENU = json.loads((ROOT / "src/data/menu.json").read_text(encoding="utf-8"))
OUT = ROOT / "public/models"
OUT.mkdir(parents=True, exist_ok=True)
RNG = np.random.default_rng(12551133)


def srgb(value: str) -> list[float]:
    value = value.lstrip("#")
    return [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def rgb(value: str) -> list[float]:
    # glTF baseColorFactor is linear; CSS-style hex inputs are sRGB.
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb(value)]


def mix_color(value: str, target: str, amount: float) -> str:
    a, b = srgb(value), srgb(target)
    vals = [round((a[i] * (1 - amount) + b[i] * amount) * 255) for i in range(3)]
    return "#" + "".join(f"{max(0, min(255, v)):02x}" for v in vals)


def material(color: str, roughness: float = 0.72, metallic: float = 0.0, alpha: float = 1.0) -> PBRMaterial:
    return PBRMaterial(
        baseColorFactor=rgb(color) + [alpha], roughnessFactor=roughness,
        metallicFactor=metallic, alphaMode="BLEND" if alpha < 1 else "OPAQUE",
        doubleSided=True,
    )


def mesh_data(vertices, faces) -> trimesh.Trimesh:
    mesh = trimesh.Trimesh(vertices=np.asarray(vertices, dtype=float), faces=np.asarray(faces, dtype=int), process=True)
    trimesh.graph.smooth_shade(mesh)
    return mesh


def torus(major: float, minor: float, major_segments: int = 48, minor_segments: int = 10) -> trimesh.Trimesh:
    vertices, faces = [], []
    for i in range(major_segments):
        u = 2 * math.pi * i / major_segments
        for j in range(minor_segments):
            v = 2 * math.pi * j / minor_segments
            vertices.append(((major + minor * math.cos(v)) * math.cos(u),
                             (major + minor * math.cos(v)) * math.sin(u), minor * math.sin(v)))
    for i in range(major_segments):
        for j in range(minor_segments):
            a = i * minor_segments + j
            b = ((i + 1) % major_segments) * minor_segments + j
            c = ((i + 1) % major_segments) * minor_segments + (j + 1) % minor_segments
            d = i * minor_segments + (j + 1) % minor_segments
            faces.extend([(a, b, c), (a, c, d)])
    return mesh_data(vertices, faces)


def torus_half(major: float, minor: float, major_segments: int = 64, minor_segments: int = 10) -> trimesh.Trimesh:
    """Upper half of a torus, used for a glaze that does not form a second equator."""
    vertices, faces = [], []
    for i in range(major_segments):
        u = 2 * math.pi * i / major_segments
        for j in range(minor_segments + 1):
            v = math.pi * j / minor_segments
            vertices.append(((major + minor * math.cos(v)) * math.cos(u),
                             (major + minor * math.cos(v)) * math.sin(u), minor * math.sin(v)))
    stride = minor_segments + 1
    for i in range(major_segments):
        for j in range(minor_segments):
            a = i * stride + j; b = ((i + 1) % major_segments) * stride + j
            c = ((i + 1) % major_segments) * stride + j + 1; d = i * stride + j + 1
            faces.extend([(a, b, c), (a, c, d)])
    return mesh_data(vertices, faces)


def superellipsoid(extents, exponent: float = 0.35, u_segments: int = 40, v_segments: int = 20) -> trimesh.Trimesh:
    """Rounded box-like solid with continuous normals and controllable edge softness."""
    def spow(value, power):
        return math.copysign(abs(value) ** power, value)
    vertices, faces = [], []
    a, b, c = [float(v) / 2 for v in extents]
    for j in range(v_segments + 1):
        v = -math.pi / 2 + math.pi * j / v_segments
        for i in range(u_segments):
            u = 2 * math.pi * i / u_segments
            cv, sv = spow(math.cos(v), exponent), spow(math.sin(v), exponent)
            cu, su = spow(math.cos(u), exponent), spow(math.sin(u), exponent)
            vertices.append((a * cv * cu, b * cv * su, c * sv))
    for j in range(v_segments):
        for i in range(u_segments):
            a0 = j * u_segments + i; b0 = j * u_segments + (i + 1) % u_segments
            c0 = (j + 1) * u_segments + (i + 1) % u_segments; d0 = (j + 1) * u_segments + i
            faces.extend([(a0, b0, c0), (a0, c0, d0)])
    return mesh_data(vertices, faces)


def tube(points, radius: float, sides: int = 8, caps: bool = True) -> trimesh.Trimesh:
    pts = np.asarray(points, dtype=float)
    vertices, faces = [], []
    for i, point in enumerate(pts):
        tangent = pts[min(i + 1, len(pts) - 1)] - pts[max(0, i - 1)]
        tangent = tangent / max(np.linalg.norm(tangent), 1e-8)
        ref = np.array([0.0, 0.0, 1.0])
        if abs(np.dot(tangent, ref)) > 0.92:
            ref = np.array([0.0, 1.0, 0.0])
        normal = np.cross(tangent, ref); normal /= max(np.linalg.norm(normal), 1e-8)
        binormal = np.cross(tangent, normal)
        for j in range(sides):
            angle = 2 * math.pi * j / sides
            vertices.append(point + radius * (math.cos(angle) * normal + math.sin(angle) * binormal))
    for i in range(len(pts) - 1):
        for j in range(sides):
            a = i * sides + j; b = i * sides + (j + 1) % sides
            c = (i + 1) * sides + (j + 1) % sides; d = (i + 1) * sides + j
            faces.extend([(a, b, c), (a, c, d)])
    if caps:
        for j in range(1, sides - 1):
            faces.append((0, j + 1, j))
        offset = (len(pts) - 1) * sides
        for j in range(1, sides - 1):
            faces.append((offset, offset + j, offset + j + 1))
    return mesh_data(vertices, faces)


def lathe(profile, segments: int = 48, cap_start: bool = True, cap_end: bool = True,
          ridge: float = 0.0) -> trimesh.Trimesh:
    """Revolve (radius, z) profile around Z; optional vertical wrapper ridges."""
    vertices, faces = [], []
    for k, (radius, z) in enumerate(profile):
        for i in range(segments):
            angle = 2 * math.pi * i / segments
            r = radius * (1 + ridge * math.cos(angle * 16))
            vertices.append((r * math.cos(angle), r * math.sin(angle), z))
    for k in range(len(profile) - 1):
        for i in range(segments):
            a = k * segments + i; b = k * segments + (i + 1) % segments
            c = (k + 1) * segments + (i + 1) % segments; d = (k + 1) * segments + i
            faces.extend([(a, b, c), (a, c, d)])
    if cap_start:
        for i in range(1, segments - 1):
            faces.append((0, i + 1, i))
    if cap_end:
        offset = (len(profile) - 1) * segments
        for i in range(1, segments - 1):
            faces.append((offset, offset + i, offset + i + 1))
    return mesh_data(vertices, faces)


def jitter(mesh: trimesh.Trimesh, amount: float, seed: int) -> trimesh.Trimesh:
    rng = np.random.default_rng(seed)
    mesh.merge_vertices()
    mesh.vertices += rng.normal(0, amount, mesh.vertices.shape)
    trimesh.graph.smooth_shade(mesh)
    return mesh


class Builder:
    def __init__(self, seed: int):
        self.scene = trimesh.Scene()
        self.count = 0
        self.rng = np.random.default_rng(seed)

    def add(self, mesh: trimesh.Trimesh, color: str, z: float = 0, xy=(0, 0),
            scale=None, rotate=None, roughness: float = 0.72, metallic: float = 0.0,
            alpha: float = 1.0, name: str = "detail") -> trimesh.Trimesh:
        mesh = mesh.copy()
        if scale is not None:
            mesh.apply_scale(scale)
        if rotate is not None:
            mesh.apply_transform(rotate)
        mesh.apply_translation([xy[0], xy[1], z])
        mesh.visual = trimesh.visual.TextureVisuals(material=material(color, roughness, metallic, alpha))
        self.count += 1
        self.scene.add_geometry(mesh, geom_name=f"{name}-{self.count}", node_name=f"{name}-{self.count}")
        return mesh

    def cylinder(self, radius: float, height: float, color: str, z: float, xy=(0, 0),
                 roughness: float = 0.72, sections: int = 48, name: str = "cylinder", alpha: float = 1.0):
        return self.add(trimesh.creation.cylinder(radius=radius, height=height, sections=sections),
                        color, z, xy, roughness=roughness, name=name, alpha=alpha)

    def sphere(self, radius: float, color: str, z: float, xy=(0, 0), scale=None,
               roughness: float = 0.72, name: str = "sphere"):
        return self.add(trimesh.creation.uv_sphere(radius=radius, count=[24, 12]), color, z, xy,
                        scale=scale, roughness=roughness, name=name)

    def box(self, extents, color: str, z: float, xy=(0, 0), angle: float = 0,
            roughness: float = 0.72, name: str = "box"):
        rotation = trimesh.transformations.rotation_matrix(angle, [0, 0, 1]) if angle else None
        return self.add(trimesh.creation.box(extents=extents), color, z, xy, rotate=rotation,
                        roughness=roughness, name=name)

    def ring(self, major: float, minor: float, color: str, z: float, xy=(0, 0),
             roughness: float = 0.72, name: str = "piping"):
        return self.add(torus(major, minor), color, z, xy, roughness=roughness, name=name)

    def between(self, p1, p2, radius: float, color: str, roughness: float = 0.72, name: str = "tube"):
        a, b = np.asarray(p1, dtype=float), np.asarray(p2, dtype=float)
        direction = b - a
        length = np.linalg.norm(direction)
        mesh = trimesh.creation.cylinder(radius=radius, height=length, sections=10)
        rotation = trimesh.geometry.align_vectors([0, 0, 1], direction / max(length, 1e-8))
        mesh.apply_transform(rotation)
        mesh.apply_translation((a + b) / 2)
        return self.add(mesh, color, roughness=roughness, name=name)

    def path(self, points, radius: float, color: str, roughness: float = 0.72, name: str = "path"):
        return self.add(tube(points, radius), color, roughness=roughness, name=name)

    def crumbs(self, color: str, z: float, radius: float = 0.75, count: int = 24, size: float = 0.025):
        for _ in range(count):
            angle = self.rng.uniform(0, 2 * math.pi); r = radius * math.sqrt(self.rng.uniform())
            s = size * self.rng.uniform(0.55, 1.35)
            self.sphere(s, color, z + s * 0.4, (r * math.cos(angle), r * math.sin(angle)),
                        scale=(1.2, 0.8, 0.55), name="crumb")

    def swirl(self, color: str, z: float, radius: float = 0.55, height: float = 0.5,
              tube_radius: float = 0.075, turns: float = 2.4):
        points = []
        for i in range(90):
            t = i / 89; angle = turns * 2 * math.pi * t
            r = radius * (1 - 0.88 * t)
            points.append((r * math.cos(angle), r * math.sin(angle), z + height * t))
        self.path(points, tube_radius, color, name="frosting-swirl")

    def normalize_and_export(self, path: Path) -> dict:
        # Remove empty geometry, normalize scale, centre horizontally and place base at Z=0.
        bounds = self.scene.bounds
        if bounds is None:
            raise ValueError(f"Empty model: {path}")
        extents = bounds[1] - bounds[0]
        factor = 2.45 / max(float(max(extents)), 1e-6)
        center = (bounds[0] + bounds[1]) / 2
        transform = trimesh.transformations.scale_and_translate(scale=factor, translate=[-center[0] * factor, -center[1] * factor, -bounds[0][2] * factor])
        self.scene.apply_transform(transform)
        # glTF uses Y-up; trimesh authors in Z-up. Bake the conversion into every node.
        self.scene.apply_transform(trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0]))
        data = self.scene.export(file_type="glb", include_normals=True)
        path.write_bytes(data)
        triangles = sum(len(g.faces) for g in self.scene.geometry.values() if hasattr(g, "faces"))
        vertices = sum(len(g.vertices) for g in self.scene.geometry.values() if hasattr(g, "vertices"))
        return {"triangles": int(triangles), "vertices": int(vertices), "bytes": len(data), "meshParts": self.count}


def board(b: Builder, color: str = "#d8c7ae", radius: float = 1.18):
    b.cylinder(radius, 0.07, color, 0.035, roughness=0.82, name="cake-board")
    b.ring(radius * 0.96, 0.018, mix_color(color, "#ffffff", 0.25), 0.075, name="board-rim")


def round_cake(b: Builder, item: dict, dry: bool = False):
    v = item["visual"]; base, accent, topping = v["baseColor"], v["accentColor"], v["topping"]
    board(b, radius=1.17 if not dry else 1.12)
    height = 0.72 if dry else 0.88
    body = jitter(trimesh.creation.cylinder(radius=0.94, height=height, sections=64), 0.002 if dry else 0.0015, len(item["id"]))
    b.add(body, base, 0.07 + height / 2, roughness=0.88 if dry else 0.66, name="cake-body")
    top_z = 0.07 + height
    top_color = base if dry else mix_color(base, "#ffffff", 0.12)
    if topping in {"caramel glaze", "honey glaze", "toffee and cream", "smooth ganache", "chocolate drip and cookie pieces"}:
        top_color = accent if topping != "chocolate drip and cookie pieces" else base
    if topping == "caramel drip and biscuit": top_color = accent
    b.cylinder(0.955, 0.09 if not dry else 0.035, top_color, top_z + (0.025 if not dry else 0.005), roughness=0.9 if dry else (0.42 if "glaze" in topping or "ganache" in topping else 0.7), name="cake-top")

    if dry:
        if "fruit" in topping or "date" in topping:
            b.crumbs(mix_color(base, "#2b1712", 0.18), top_z + 0.04, 0.82, 24, 0.014)
            b.crumbs(accent, top_z + 0.06, 0.78, 24, 0.045)
        else:
            # Plain crumb texture, not contrasting sprinkles unsupported by the menu.
            b.crumbs(mix_color(base, "#2b1712", 0.10), top_z + 0.04, 0.82, 32, 0.012)
        return
    if topping == "vertical chocolate wafers":
        for i in range(30):
            a = 2 * math.pi * i / 30
            b.box((0.075, 0.055, height * 0.94), accent, 0.07 + height / 2,
                  (0.96 * math.cos(a), 0.96 * math.sin(a)), angle=a, name="wafer-strip")
    elif topping == "fine piped lines":
        for k in range(8):
            b.ring(0.955, 0.012, mix_color(base, accent, 0.35), 0.18 + k * 0.09, name="side-piping")
    elif topping in {"chocolate drip and cookie pieces", "caramel drip and biscuit"}:
        drip_color = accent if topping.startswith("chocolate") else mix_color(base, "#5b2d16", 0.25)
        b.ring(0.93, 0.035, drip_color, top_z + 0.07, roughness=0.35, name="drip-ring")
        for i in range(20):
            a = 2 * math.pi * i / 20; length = b.rng.uniform(0.18, 0.52)
            x, y = 0.955 * math.cos(a), 0.955 * math.sin(a)
            b.between((x, y, top_z + 0.06), (x, y, top_z - length), 0.025, drip_color, 0.35, "drip")
        if topping.startswith("chocolate"):
            for i in range(4):
                a = i * 2 * math.pi / 4; x, y = 0.32 * math.cos(a), 0.32 * math.sin(a)
                b.cylinder(0.18, 0.045, "#2d2524", top_z + 0.11, (x, y), name="cookie-bottom")
                b.cylinder(0.15, 0.035, "#e8ddca", top_z + 0.15, (x, y), name="cookie-cream")
                b.cylinder(0.18, 0.045, "#2d2524", top_z + 0.19, (x, y), name="cookie-top")
        else:
            angle = 0.35; cx, cy = 0.12, 0.02
            rotation = trimesh.transformations.rotation_matrix(angle, [0, 0, 1])
            biscuit = superellipsoid((0.55, 0.40, 0.07), exponent=0.28, u_segments=32, v_segments=12)
            b.add(biscuit, "#b77b45", top_z + 0.17, (cx, cy), rotate=rotation, name="caramel-biscuit")
            def biscuit_point(x, y):
                return (cx + x * math.cos(angle) - y * math.sin(angle),
                        cy + x * math.sin(angle) + y * math.cos(angle), top_z + 0.211)
            for k in range(-2, 3):
                offset = k * 0.052
                b.between(biscuit_point(-0.20, offset), biscuit_point(0.20, offset), 0.006, "#7a4a2c", name="biscuit-pattern")
                offset = k * 0.070
                b.between(biscuit_point(offset, -0.13), biscuit_point(offset, 0.13), 0.006, "#7a4a2c", name="biscuit-pattern")
            b.crumbs("#a86b35", top_z + 0.11, 0.65, 24, 0.025)
    elif topping == "red top border":
        b.ring(0.91, 0.035, accent, top_z + 0.08, name="red-border")
    elif topping in {"chocolate buttons", "malted milk balls", "hazelnut chocolates"}:
        for i in range(7):
            a = i * 2 * math.pi / 7; r = 0.38 if i else 0
            b.sphere(0.11 if topping != "chocolate buttons" else 0.085, accent, top_z + 0.14,
                     (r * math.cos(a), r * math.sin(a)), scale=(1, 1, 0.75), name=topping)
    elif topping == "chocolate curls":
        for i in range(5):
            a = i * 2 * math.pi / 5
            curl = torus(0.12, 0.025, 24, 8)
            rotation = trimesh.transformations.rotation_matrix(math.pi / 2, [1, 0, 0])
            b.add(curl, accent, top_z + 0.17, (0.32 * math.cos(a), 0.32 * math.sin(a)), rotate=rotation, name="chocolate-curl")
    elif topping == "wafer fingers":
        for i in range(3):
            b.box((0.78, 0.16, 0.07), accent, top_z + 0.13 + i * 0.065, (0, (i - 1) * 0.13), angle=-0.35, name="wafer-finger")
            for k in range(4):
                b.box((0.74, 0.012, 0.012), mix_color(accent, "#3a2118", 0.35), top_z + 0.17 + i * 0.065,
                      (0, (i - 1) * 0.13 + (k - 1.5) * 0.035), angle=-0.35, name="wafer-layer")
    elif topping in {"toffee and cream", "cream swirl and coconut", "plain cream", "minimal cream"}:
        b.swirl(accent, top_z + 0.08, 0.48, 0.26, 0.055, 2.1)
        if topping == "cream swirl and coconut": b.crumbs("#f4ede1", top_z + 0.12, 0.75, 25, 0.018)
    elif topping in {"coconut and chocolate", "pistachio crumb", "chopped dry fruit"}:
        b.crumbs(accent if topping != "coconut and chocolate" else "#f2e8d8", top_z + 0.11, 0.76, 38, 0.026)
        if topping == "coconut and chocolate":
            for i in range(3): b.box((0.25, 0.18, 0.09), "#3b2724", top_z + 0.16, ((i - 1) * 0.28, 0.1), angle=i * 0.4, name="chocolate-piece")
    elif topping in {"hazelnut swirl", "subtle swirled top"}:
        b.swirl(accent, top_z + 0.07, 0.72, 0.05, 0.035, 2.8)
    elif topping == "toasted pastry strands":
        for i in range(22):
            x, y = b.rng.uniform(-0.55, 0.55, 2)
            if x * x + y * y > 0.65: continue
            b.between((x - 0.12, y, top_z + 0.11), (x + 0.12, y + b.rng.uniform(-0.08, 0.08), top_z + 0.13), 0.012, accent, name="pastry-strand")
    elif topping == "chocolate lattice":
        for k in range(-3, 4):
            p = k * 0.22; half = math.sqrt(max(0, 0.78 ** 2 - p ** 2))
            b.between((-half, p, top_z + 0.11), (half, p, top_z + 0.11), 0.018, accent, name="lattice")
            b.between((p, -half, top_z + 0.12), (p, half, top_z + 0.12), 0.018, accent, name="lattice")
    else:
        b.ring(0.88, 0.025, mix_color(top_color, accent, 0.35), top_z + 0.08, name="top-piping")
        if topping in {"caramel glaze", "honey glaze"}: b.crumbs(mix_color(accent, "#ffffff", 0.2), top_z + 0.1, 0.7, 10, 0.012)


def cupcake(b: Builder, item: dict, muffin: bool = False):
    v = item["visual"]; base, accent, topping = v["baseColor"], v["accentColor"], v["topping"]
    board(b, "#e2d5c2", 0.80)
    wrapper = mix_color(base, "#33241c", 0.42) if not muffin else "#b98a58"
    b.add(lathe([(0.38, 0.07), (0.52, 0.62)], ridge=0.075), wrapper, roughness=0.8, name="wrapper")
    if muffin:
        dome = lathe([(0.50, 0.54), (0.61, 0.64), (0.60, 0.79), (0.49, 0.96), (0.28, 1.07), (0.0, 1.10)], segments=64, cap_start=True, cap_end=False, ridge=0.008)
        b.add(dome, base, roughness=0.88, name="muffin-dome")
        if topping == "chocolate chips" or topping == "blueberries":
            for i in range(12):
                a = b.rng.uniform(0, 2 * math.pi); r = b.rng.uniform(0.05, 0.45)
                surface_z = float(np.interp(r, [0.0, 0.28, 0.49, 0.60], [1.10, 1.07, 0.96, 0.79]))
                b.sphere(0.045 if topping == "chocolate chips" else 0.065, accent, surface_z + 0.025,
                         (r * math.cos(a), r * math.sin(a)), scale=(1.2, 0.8, 0.55), name=topping)
        elif topping == "hazelnut swirl": b.swirl(accent, 1.04, 0.38, 0.12, 0.045, 1.8)
    else:
        b.sphere(0.54, base, 0.62, scale=(1, 1, 0.42), name="cupcake-crumb")
        b.swirl(accent, 0.77, 0.43, 0.58, 0.105, 2.75)
        if topping in {"hazelnut chocolate", "red crumb and cream", "biscuit crumb", "cookie pieces"}:
            if topping == "hazelnut chocolate":
                b.sphere(0.14, "#4a2d27", 1.39, scale=(1, 1, 0.9), name="hazelnut-chocolate")
                b.ring(0.13, 0.025, "#c7a26d", 1.29, name="foil-cup")
            else:
                crumb_color = "#2d2524" if topping == "cookie pieces" else base
                b.crumbs(crumb_color, 1.30, 0.28, 14, 0.035)


def donut(b: Builder, item: dict):
    v = item["visual"]; base, accent, topping = v["baseColor"], v["accentColor"], v["topping"]
    board(b, "#e2d5c2", 0.98)
    b.add(torus(0.52, 0.25, 64, 16), "#c98b45", 0.38, roughness=0.86, name="donut-dough")
    glaze = torus_half(0.52, 0.258, 64, 12)
    # The visual base color describes the named glaze; accent is used for crumbs
    # or for the plain sugar glaze. This keeps flavors visibly distinct.
    glaze_color = accent if topping == "sugar glaze" else base
    b.add(glaze, glaze_color, 0.385, scale=(1.025, 1.025, 1.05), roughness=0.32, name="donut-glaze")
    # Short glaze drips run down the outer wall from the glaze shoulder.
    for i in range(10):
        a = 2 * math.pi * i / 10 + b.rng.uniform(-0.15, 0.15)
        ca, sa = math.cos(a), math.sin(a)
        b.between((0.70 * ca, 0.70 * sa, 0.615), (0.762 * ca, 0.762 * sa, 0.45), 0.02, glaze_color, 0.32, "glaze-drip")
        b.sphere(0.027, glaze_color, 0.44, (0.762 * ca, 0.762 * sa), scale=(1, 1, 1.2), roughness=0.32, name="glaze-drip-tip")
    if topping not in {"chocolate glaze", "sugar glaze", "red glaze", "plain golden top"}:
        for i in range(22):
            a = b.rng.uniform(0, 2 * math.pi); r = 0.52 + b.rng.uniform(-0.13, 0.13)
            if topping == "cookie pieces": crumb_color = "#2d2524"
            elif topping == "hazelnut chocolate": crumb_color = accent if i % 3 else base
            else: crumb_color = accent
            x, y = r * math.cos(a), r * math.sin(a)
            if topping == "hazelnut chocolate" and i % 5 == 0:
                b.sphere(0.055, base, 0.69, (x, y), scale=(1.2, 0.9, 0.65), name="chocolate-chunk")
            elif topping in {"hazelnut chocolate", "cookie pieces", "caramel biscuit", "wafer pieces"}:
                extents = (0.09, 0.055, 0.035) if topping != "wafer pieces" else (0.13, 0.045, 0.035)
                b.box(extents, crumb_color, 0.675, (x, y), angle=a, roughness=0.72, name="donut-piece")
            else:
                b.sphere(0.025, crumb_color, 0.67, (x, y), scale=(1.4, 0.8, 0.45), name="donut-topping")


def sundae(b: Builder, item: dict):
    v = item["visual"]; base, accent, topping = v["baseColor"], v["accentColor"], v["topping"]
    board(b, "#e2d5c2", 0.9)
    glass = "#e8e2d8"
    b.add(lathe([(0.42, 0.08), (0.48, 0.15), (0.36, 0.28), (0.26, 0.55), (0.48, 1.12), (0.52, 1.18)], cap_start=True, cap_end=False), glass, roughness=0.12, alpha=0.28, name="sundae-glass")
    b.cylinder(0.12, 0.42, glass, 0.32, roughness=0.12, alpha=0.28, name="glass-stem")
    b.cylinder(0.42, 0.06, glass, 0.1, roughness=0.12, alpha=0.28, name="glass-base")
    cream = "#f0e4d5"
    b.sphere(0.43, cream, 1.05, scale=(1, 1, 0.75), name="ice-cream")
    b.sphere(0.36, mix_color(cream, base, 0.18), 1.34, (-0.17, 0.03), scale=(1, 1, 0.8), name="ice-cream")
    b.sphere(0.32, cream, 1.43, (0.22, 0.02), scale=(1, 1, 0.8), name="ice-cream")
    def sauce_layer(cx, cy, cz, radius, vertical_radius):
        # A thin spherical cap follows the scoop instead of reading as a flat disk.
        cap = trimesh.creation.uv_sphere(radius=1.0, count=[48, 24])
        cap.apply_scale([radius * 1.018, radius * 1.018, vertical_radius * 1.025])
        face_centers = cap.vertices[cap.faces].mean(axis=1)
        cap.update_faces(face_centers[:, 2] > vertical_radius * 0.45)
        cap.remove_unreferenced_vertices()
        cap = mesh_data(cap.vertices, cap.faces)
        b.add(cap, accent, cz, (cx, cy), roughness=0.30, name="sauce-cap")
        for index, angle in enumerate((-2.25, -1.50, -0.72)):
            drip = []
            length = 0.82 + 0.16 * index
            for i in range(24):
                t = i / 23; z = cz + vertical_radius * (0.72 - length * t)
                r = radius * math.sqrt(max(0.0, 1 - ((z - cz) / vertical_radius) ** 2)) + 0.012
                wobble = 0.025 * math.sin(t * math.pi * 2 + index)
                drip.append((cx + r * math.cos(angle + wobble), cy + r * math.sin(angle + wobble), z))
            b.path(drip, 0.018, accent, 0.32, "sauce-drip")
    sauce_layer(-0.17, 0.03, 1.34, 0.36, 0.288)
    sauce_layer(0.22, 0.02, 1.43, 0.32, 0.256)
    if "cake" in topping:
        for i in range(4): b.box((0.15, 0.13, 0.12), base, 1.55 + i * 0.025, ((i - 1.5) * 0.11, 0), angle=i * 0.5, name="cake-piece")
    elif "biscuit" in topping:
        b.crumbs(accent, 1.58, 0.28, 16, 0.035)


def tart(b: Builder, item: dict, pie: bool = False):
    v = item["visual"]; base, accent = v["baseColor"], v["accentColor"]
    board(b, "#e2d5c2", 0.98)
    if pie:
        b.cylinder(0.72, 0.28, "#c98b45", 0.21, roughness=0.86, name="pie-crust")
        b.cylinder(0.68, 0.08, base, 0.39, roughness=0.75, name="pie-top")
        b.ring(0.68, 0.055, "#d8a45f", 0.39, name="crimped-edge")
        for i in range(5):
            angle = i * 2 * math.pi / 5
            b.between((0.15 * math.cos(angle), 0.15 * math.sin(angle), 0.432),
                      (0.46 * math.cos(angle), 0.46 * math.sin(angle), 0.432),
                      0.012, "#7a4a2c", name="pie-vent")
        return
    b.add(lathe([(0.0, 0.08), (0.62, 0.08), (0.72, 0.34), (0.66, 0.39), (0.56, 0.18), (0.0, 0.18)], cap_start=False, cap_end=False), "#c98b45", roughness=0.86, name="tart-shell")
    for i in range(28):
        a = 2 * math.pi * i / 28
        b.sphere(0.042, "#c98b45", 0.365, (0.685 * math.cos(a), 0.685 * math.sin(a)), scale=(1, 1, 0.8), roughness=0.86, name="tart-crimp")
    b.cylinder(0.59, 0.13, base, 0.31, roughness=0.48, name="tart-filling")
    if "walnut" in item["name"].lower():
        for i in range(12):
            a = i * 2 * math.pi / 12; r = 0.34 if i % 2 else 0.15
            b.sphere(0.11, accent, 0.43, (r * math.cos(a), r * math.sin(a)), scale=(1.2, 0.75, 0.45), roughness=0.9, name="walnut")


def brownie(b: Builder, item: dict):
    v = item["visual"]; base, accent, topping = v["baseColor"], v["accentColor"], v["topping"]
    special = item["name"].startswith("Special")
    b.box((1.75, 1.55, 0.035), "#e7dcc8", 0.06, roughness=0.9, name="parchment")
    body_height = 0.60 if special else 0.52
    body_z = 0.08 + body_height / 2; body_top = 0.08 + body_height
    body = superellipsoid((1.35, 1.25, body_height), exponent=0.30, u_segments=48, v_segments=24)
    if topping == "dense fudge crumb": body = jitter(body, 0.005, len(item["id"]))
    b.add(body, base, body_z, roughness=0.92, name="brownie-crumb")
    top = superellipsoid((1.30, 1.20, 0.055), exponent=0.32, u_segments=48, v_segments=12)
    if topping == "dense fudge crumb": top = jitter(top, 0.004, len(item["id"]) + 1)
    b.add(top, mix_color(base, "#ffffff", 0.08), body_top + 0.005, roughness=0.88, name="brownie-top")
    detail_z = body_top + 0.045
    if "drizzle" in topping:
        lines = 5 if item["name"] == "Cadbury" else 3
        for k in range(lines):
            spacing = 0.22 if lines == 5 else 0.35
            points = [(-0.55 + i * 0.22, -0.45 + k * spacing + 0.05 * math.sin(i * 2 + k), detail_z) for i in range(6)]
            b.path(points, 0.022 if lines == 5 else 0.032, accent, 0.35, "chocolate-drizzle")
    elif "swirl" in topping:
        b.swirl(accent, detail_z - 0.02, 0.55 if special else 0.44, 0.06,
                0.055 if special else 0.040, 2.5 if special else 2.2)
    else:
        b.crumbs(mix_color(base, "#ffffff", 0.13), detail_z, 0.52, 38, 0.018)
        for _ in range(7):
            x, y = b.rng.uniform(-0.42, 0.42, 2)
            points = [(x + i * 0.07, y + b.rng.uniform(-0.05, 0.05), detail_z - 0.008) for i in range(4)]
            b.path(points, 0.005, mix_color(base, "#ffffff", 0.30), name="crackle")


def cookie(b: Builder, item: dict):
    v = item["visual"]; base, accent, topping = v["baseColor"], v["accentColor"], v["topping"]
    board(b, "#e2d5c2", 0.82)
    if item["visual"]["shape"] == "smile-cookie":
        body = jitter(trimesh.creation.cylinder(radius=0.58, height=0.14, sections=64), 0.003, len(item["id"]))
        b.add(body, base, 0.18, roughness=0.88, name="smile-cookie")
        for x in (-0.18, 0.18): b.sphere(0.035, "#6b4530", 0.27, (x, 0.12), scale=(1, 1, 0.35), name="eye")
        points = [(0.25 * math.cos(a), 0.25 * math.sin(a) - 0.03, 0.27) for a in np.linspace(math.pi * 1.12, math.pi * 1.88, 24)]
        b.path(points, 0.018, "#6b4530", name="smile")
        return
    filled = "filling" in topping or "filled" in item["name"].lower()
    if filled:
        b.cylinder(0.55, 0.10, base, 0.15, roughness=0.88, name="cookie-bottom")
        b.cylinder(0.54, 0.09, accent, 0.235, roughness=0.45, name="cookie-filling")
        top = jitter(trimesh.creation.cylinder(radius=0.50, height=0.10, sections=64), 0.002, len(item["id"]))
        b.add(top, base, 0.33, roughness=0.88, name="cookie-top")
    else:
        body = jitter(trimesh.creation.cylinder(radius=0.56, height=0.16, sections=64), 0.003, len(item["id"]))
        b.add(body, base, 0.19, roughness=0.88, name="cookie")
    if topping == "chocolate chips":
        for i in range(12):
            a = b.rng.uniform(0, 2 * math.pi); r = b.rng.uniform(0.05, 0.43)
            b.sphere(0.045, accent, 0.29, (r * math.cos(a), r * math.sin(a)), scale=(1.2, 1, 0.5), name="choc-chip")
    elif topping == "red crackled crumb":
        for i in range(8):
            a = i * 2 * math.pi / 8
            b.between((0.1 * math.cos(a), 0.1 * math.sin(a), 0.28), (0.45 * math.cos(a + 0.2), 0.45 * math.sin(a + 0.2), 0.28), 0.008, accent, name="crackle")


def biscuits(b: Builder, item: dict):
    v = item["visual"]; base, accent, shape = v["baseColor"], v["accentColor"], v["shape"]
    board(b, "#e2d5c2", 1.0)
    if shape == "rusk":
        for i in range(5):
            x = (i - 2) * 0.29; y = 0.08 * (i % 2); z = 0.53 + 0.025 * (i % 2)
            b.sphere(1.0, base, z, (x, y), scale=(0.17, 0.28, 0.46), roughness=0.92, name="rusk-crust")
            b.sphere(1.0, mix_color(base, "#f4dfb4", 0.35), z, (x, y - 0.15), scale=(0.135, 0.16, 0.37), roughness=0.95, name="rusk-crumb")
            for k in range(5):
                b.sphere(0.012, mix_color(base, "#6b4530", 0.25), z + (k - 2) * 0.11, (x, y - 0.29), scale=(1.8, 0.45, 0.65), name="oat-fleck")
        return
    if "special" in item["name"].lower():
        # A neat pair of round tea-biscuit stacks, distinct from the assorted Mix.
        for i, (x, y, z) in enumerate([(-0.28, -0.18, 0.17), (-0.28, -0.18, 0.29),
                                       (0.28, -0.12, 0.17), (0.28, -0.12, 0.29), (0, 0.38, 0.17)]):
            color = mix_color(base, accent, (i % 3) * 0.08)
            b.cylinder(0.30, 0.11, color, z, (x, y), roughness=0.88, name="special-tea-biscuit")
            b.ring(0.27, 0.012, mix_color(color, accent, 0.28), z + 0.058, (x, y), name="biscuit-rim")
            for k in range(3):
                angle = k * 2 * math.pi / 3
                b.sphere(0.018, "#8a5a35", z + 0.064,
                         (x + 0.10 * math.cos(angle), y + 0.10 * math.sin(angle)),
                         scale=(1, 1, 0.35), name="biscuit-hole")
        return
    for i in range(7):
        a = i * 2 * math.pi / 7; r = 0.42 if i else 0
        z = 0.17 + (i % 3) * 0.08
        if i % 3 == 0:
            b.box((0.48, 0.34, 0.12), mix_color(base, accent, i / 10), z, (r * math.cos(a), r * math.sin(a)), angle=a, name="biscuit")
        else:
            b.cylinder(0.25, 0.12, mix_color(base, accent, (i % 4) / 12), z, (r * math.cos(a), r * math.sin(a)), roughness=0.88, name="biscuit")
            for k in range(4):
                aa = k * math.pi / 2
                b.sphere(0.018, "#8a5a35", z + 0.07, (r * math.cos(a) + 0.1 * math.cos(aa), r * math.sin(a) + 0.1 * math.sin(aa)), name="biscuit-hole")


def cheesecake(b: Builder, item: dict):
    v = item["visual"]; base, accent, topping = v["baseColor"], v["accentColor"], v["topping"]
    board(b, "#e2d5c2", 0.95)
    b.cylinder(0.72, 0.14, "#a87345", 0.14, roughness=0.92, name="biscuit-base")
    body = jitter(trimesh.creation.cylinder(radius=0.68, height=0.48, sections=64), 0.003, len(item["id"]))
    b.add(body, base, 0.44, roughness=0.62, name="cheesecake-body")
    b.cylinder(0.69, 0.07, mix_color(base, "#ffffff", 0.2), 0.71, roughness=0.55, name="cheesecake-top")
    if topping == "strawberry":
        for i in range(5):
            a = i * 2 * math.pi / 5
            b.sphere(0.15, accent, 0.82, (0.3 * math.cos(a), 0.3 * math.sin(a)), scale=(0.8, 0.8, 1.25), roughness=0.48, name="strawberry")
    elif topping == "blueberries":
        for i in range(9):
            a = i * 2 * math.pi / 9; r = 0.32 if i % 2 else 0.12
            b.sphere(0.085, accent, 0.8, (r * math.cos(a), r * math.sin(a)), roughness=0.42, name="blueberry")
    else:
        b.cylinder(0.55, 0.035, accent, 0.77, roughness=0.32, name="caramel-topping")
        b.crumbs("#a86b35", 0.81, 0.48, 22, 0.028)


def dessert(b: Builder, item: dict):
    shape = item["visual"]["shape"]; v = item["visual"]; base, accent = v["baseColor"], v["accentColor"]
    if shape == "tart" or shape == "pie": tart(b, item, shape == "pie"); return
    if shape == "lava-cup":
        board(b, "#e2d5c2", 0.9)
        b.add(lathe([(0.48, 0.07), (0.62, 0.65), (0.58, 0.7), (0.52, 0.64), (0.40, 0.15)], cap_start=True, cap_end=False), "#eee5d7", roughness=0.35, name="ramekin")
        b.cylinder(0.47, 0.35, base, 0.48, roughness=0.86, name="lava-cake")
        b.cylinder(0.32, 0.035, accent, 0.68, roughness=0.2, name="molten-center")
        b.sphere(0.12, accent, 0.7, scale=(1.4, 1, 0.25), roughness=0.2, name="lava-pool")
        return
    if shape == "slice":
        board(b, "#e2d5c2", 1.0)
        for i in range(5): b.box((1.35, 0.82, 0.12), base if i % 2 == 0 else accent, 0.14 + i * 0.12, roughness=0.78, name="slice-layer")
        b.box((1.38, 0.85, 0.045), accent, 0.705, roughness=0.25, name="honey-glaze")
        return
    if shape == "eclair":
        board(b, "#e2d5c2", 0.98)
        b.sphere(0.5, "#d5a45f", 0.25, scale=(1.65, 0.65, 0.35), roughness=0.82, name="eclair-pastry")
        cream = superellipsoid((1.45, 0.60, 0.14), exponent=0.45, u_segments=40, v_segments=16)
        b.add(cream, "#f0e4d5", 0.43, roughness=0.65, name="cream-filling")
        b.sphere(0.5, base, 0.55, scale=(1.62, 0.64, 0.25), roughness=0.35, name="chocolate-icing")
        return
    if shape == "roll":
        board(b, "#e2d5c2", 1.0)
        rotation = trimesh.transformations.rotation_matrix(math.pi / 2, [0, 1, 0])
        b.add(trimesh.creation.cylinder(radius=0.36, height=1.25, sections=48), base, 0.43, rotate=rotation, roughness=0.84, name="cream-roll")
        points = []
        for i in range(70):
            t = i / 69; a = t * 5 * math.pi; r = 0.29 * (1 - t)
            points.append((0.64, r * math.cos(a), 0.43 + r * math.sin(a)))
        b.path(points, 0.045, accent, name="cream-spiral")
        return
    if shape == "macaroons":
        board(b, "#e2d5c2", 1.0)
        for i, (x, y) in enumerate([(-0.42, -0.2), (0.38, -0.18), (0, 0.38)]):
            color = mix_color(base, accent, i * 0.18); z = i * 0.03
            b.sphere(0.36, color, 0.19 + z, (x, y), scale=(1, 1, 0.25), roughness=0.86, name="macaroon-shell")
            b.ring(0.31, 0.022, mix_color(color, "#6b4530", 0.12), 0.275 + z, (x, y), name="macaroon-foot")
            b.cylinder(0.35, 0.10, "#f0e4d5", 0.31 + z, (x, y), roughness=0.72, name="macaroon-filling")
            b.ring(0.31, 0.022, mix_color(color, "#6b4530", 0.12), 0.345 + z, (x, y), name="macaroon-foot")
            b.sphere(0.36, color, 0.43 + z, (x, y), scale=(1, 1, 0.25), roughness=0.86, name="macaroon-shell")
        return


def build_item(item: dict, index: int) -> dict:
    b = Builder(1000 + index)
    shape = item["visual"]["shape"]
    if shape == "round-cake": round_cake(b, item)
    elif shape == "dry-cake": round_cake(b, item, dry=True)
    elif shape == "cupcake": cupcake(b, item)
    elif shape == "muffin": cupcake(b, item, muffin=True)
    elif shape == "donut": donut(b, item)
    elif shape == "sundae": sundae(b, item)
    elif shape in {"tart", "pie", "lava-cup", "slice", "eclair", "roll", "macaroons"}: dessert(b, item)
    elif shape == "brownie": brownie(b, item)
    elif shape in {"cookie", "smile-cookie"}: cookie(b, item)
    elif shape in {"biscuit-mix", "rusk"}: biscuits(b, item)
    elif shape == "cheesecake": cheesecake(b, item)
    else: raise ValueError(f"Unsupported shape {shape} for {item['id']}")
    stats = b.normalize_and_export(ROOT / "public" / item["model"].lstrip("/"))
    return stats


def main():
    manifest, inventory = [], []
    for index, item in enumerate(MENU["items"]):
        stats = build_item(item, index)
        row = {
            "id": item["id"], "name": item["name"], "category": item["category"],
            "path": item["model"], **stats,
            "status": "generated procedural mesh — representative; owner approval required",
        }
        manifest.append(row)
        inventory.append({
            "id": item["id"], "menu_item": item["name"], "category": item["category"],
            "model_filename": item["model"], "source_references": item["sourceFile"] + "; " + item["visual"]["reference"],
            "detail_level": f"{stats['meshParts']} mesh parts; {stats['triangles']} triangles; category-specific geometry and topping variants",
            "generation_refinement_status": "Generated procedurally with deterministic geometry and PBR materials; not photogrammetry; further product-specific refinement may be required",
            "texture_status": "No image textures; procedural PBR color/roughness/metallic materials and geometric surface variation",
            "approval_status": "Pending owner approval — representative model, not a verified depiction of the actual product",
            "triangles": stats["triangles"], "vertices": stats["vertices"], "bytes": stats["bytes"],
        })
        print(f"[{index + 1:02d}/81] {item['id']}: {stats['triangles']} triangles, {stats['bytes']} bytes")
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    with (ROOT / "docs/model-inventory.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(inventory[0].keys())); writer.writeheader(); writer.writerows(inventory)
    print(f"Generated {len(manifest)} GLB models; total {(OUT / 'manifest.json').stat().st_size} byte manifest")


if __name__ == "__main__":
    main()
