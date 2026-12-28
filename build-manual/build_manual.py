# /// script
# requires-python = ">=3.10,<3.14"
# dependencies = ["pyvista>=0.44", "numpy", "pyyaml", "pillow"]
# ///
"""Builds the cyberdeck build manual (PDF) from the SolidCraft design and manual.yaml.

    uv run build_manual.py                 everything
    uv run build_manual.py --only 1.5 3.2  render only these steps again (the PDF is still complete)
    uv run build_manual.py --text          text changed only: keep all pictures
    uv run build_manual.py --export        force a fresh export from the design

Parts come straight out of the design file. Screws and inserts find their holes in the
design by themselves (hardware: in manual.yaml), so they follow when the design changes.
"""
import argparse, html, json, math, os, re, shutil, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pyvista as pv
import yaml

HERE = Path(__file__).resolve().parent
BUILD = HERE / "build"
PARTS = BUILD / "parts"
IMG = BUILD / "img"
CFG = yaml.safe_load((HERE / "manual.yaml").read_text(encoding="utf-8"))
W, H = 1500, 1310  # step picture, pixels


# ---------------------------------------------------------------- design export
def find_cli():
    for c in (os.environ.get("SOLIDCRAFT_CLI"), shutil.which("solidcraft-cli"), CFG["solidcraft_cli"]):
        if c and Path(os.path.expandvars(c)).exists():
            return os.path.expandvars(c)
    sys.exit("solidcraft-cli not found: set SOLIDCRAFT_CLI or solidcraft_cli in manual.yaml")


def export(force):
    sc = (HERE / CFG["design"]).resolve()
    bodies = list(CFG["parts"])
    done = BUILD / "faces.json"
    if not force and done.exists() and done.stat().st_mtime > sc.stat().st_mtime \
            and all((PARTS / f"{b}.stl").exists() for b in bodies):
        return
    print("exporting parts from", sc.name)
    PARTS.mkdir(parents=True, exist_ok=True)
    cli = find_cli()
    job = [{"command": "file.export", "params": {"path": (PARTS / f"{b}.stl").as_posix(), "bodies": [b],
                                                 "quality": "standard"}} for b in bodies]
    job += [{"command": "model.faces", "params": {"body": b}} for b in bodies]
    (BUILD / "job.json").write_text(json.dumps(job))
    raw = BUILD / "raw.json"
    subprocess.run([cli, "run", str(BUILD / "job.json"), "--in", str(sc), "--results", "--json-out", str(raw)], check=True)
    r = json.loads(raw.read_text(encoding="utf-8"))
    r = r["results"] if isinstance(r, dict) else r
    done.write_text(json.dumps({x["body"]: x["faces"] for x in r if "faces" in x}))


# ---------------------------------------------------------------- meshes
_cache = {}


def body(name):
    if name not in _cache:
        _cache[name] = pv.read(PARTS / f"{name}.stl").clean()
    return _cache[name]


def faces(name):
    if "_faces" not in _cache:
        _cache["_faces"] = json.loads((BUILD / "faces.json").read_text())
    return _cache["_faces"][name]


def frame(d):
    d = np.array(d, float) / np.linalg.norm(d)
    a = np.cross(d, [0, 0, 1] if abs(d[2]) < 0.9 else [0, 1, 0])
    a /= np.linalg.norm(a)
    return d, a, np.cross(d, a)


def lathe(profile, n=40, phase=0.0):
    """Closed solid of revolution about +Z from (r, z) points."""
    p = np.array(profile, float)
    ang = np.linspace(0, 2 * math.pi, n, endpoint=False) + phase
    pts = np.array([[r * math.cos(a), r * math.sin(a), z] for r, z in p for a in ang])
    f = []
    m = len(p)
    for i in range(m):
        j = (i + 1) % m
        for k in range(n):
            q = (k + 1) % n
            f += [4, i * n + k, i * n + q, j * n + q, j * n + k]
    return pv.PolyData(pts, f).triangulate()


def place(mesh, origin, d):
    """Z axis of the mesh along d, its origin at `origin`."""
    d, a, b = frame(d)
    m = np.eye(4)
    m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = a, np.cross(d, a), d, origin
    return mesh.transform(m, inplace=False)


def box(x0, x1, y0, y1, z0, z1):
    return pv.Box((x0, x1, y0, y1, z0, z1)).triangulate()


def prism_x(poly_yz, x0, x1):
    n = len(poly_yz)
    pts = [[x0, y, z] for y, z in poly_yz] + [[x1, y, z] for y, z in poly_yz]
    f = [n, *range(n)] + [n, *range(2 * n - 1, n - 1, -1)]
    for i in range(n):
        j = (i + 1) % n
        f += [4, i, j, n + j, n + i]
    return pv.PolyData(np.array(pts, float), f).triangulate()


def rbox(cx, cz, w, h, r, y0, y1):
    """Box with rounded corners in XZ, from y0 to y1."""
    a = []
    for sx, sz, t in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for k in range(0, 91, 10):
            t2 = math.radians(t + k)
            a.append((cx + sx * (w / 2 - r) + r * math.cos(t2), cz + sz * (h / 2 - r) + r * math.sin(t2)))
    n = len(a)
    pts = [[x, y0, z] for x, z in a] + [[x, y1, z] for x, z in a]
    f = [n, *range(n)] + [n, *range(2 * n - 1, n - 1, -1)]
    for i in range(n):
        j = (i + 1) % n
        f += [4, i, j, n + j, n + i]
    return pv.PolyData(np.array(pts, float), f).triangulate()


def tube(points, r):
    return pv.Spline(np.array(points, float), 90).tube(radius=r, n_sides=18).triangulate()


STEEL, DARK, BRASS = "#a9b2bb", "#4a525c", "#d29a3a"


def screw(length):
    """Socket cap screw: head seat at 0, tip at -length along Z, head up to +3."""
    thread = []
    z = 0.0
    while z > -length + 0.6:
        thread += [(1.5, z - 0.12), (1.27, z - 0.37)]
        z -= 0.5
    prof = [(0.01, 1.4), (1.45, 1.4), (1.45, 3.0), (2.6, 3.0), (2.75, 2.8), (2.75, 0), (1.5, 0)] + thread + [(1.2, -length), (0.01, -length)]
    return [(lathe(prof, 30), STEEL)]


def insert(L, od):
    """Heat-set insert: mouth at 0, going to -L along Z."""
    k = od / 2
    prof = [(1.35, 0), (k - .15, 0), (k, -.2), (k, -L * .38), (k - .35, -L * .42), (k - .35, -L * .56), (k, -L * .6),
            (k, -L * .85), (k - .3, -L), (1.35, -L)]
    return [(lathe(prof, 30), BRASS)]


def nut():
    m = lathe([(1.35, 0), (3.1, 0), (3.1, -2.4), (1.35, -2.4)], 6, math.pi / 6)
    return [(m, STEEL)]


# ---------------------------------------------------------------- finding holes in the design
AX = {"+x": (1, 0, 0), "-x": (-1, 0, 0), "+y": (0, 1, 0), "-y": (0, -1, 0), "+z": (0, 0, 1), "-z": (0, 0, -1)}


def holes(b, r, d, within=None):
    """Axis points of all holes of radius r in body b, open toward d: [(mouth, floor)]."""
    d = np.array(AX[d], float)
    ax = int(np.argmax(abs(d)))
    seen = {}
    for f in faces(b):
        c = f.get("cylinder")
        if f["surface_type"] != "cylinder" or not c or abs(c["radius"] - r) > 0.03 or abs(abs(c["axis"][ax]) - 1) > 1e-3:
            continue
        o = np.array(c["origin"], float)
        o[ax] = f["centroid"][ax]
        key = (*np.round(np.delete(o, ax), 1), round(o[ax]))
        half = f["area"] / (2 * math.pi * r) / 2
        if key not in seen or half > seen[key][1]:
            seen[key] = (o, half)
    out = []
    pts = body(b).points
    for o, half in seen.values():
        rel = pts - o
        ra = np.linalg.norm(np.delete(rel, ax, 1), axis=1)
        # the face's two ends lie at the same distance from its centroid; a teardrop hole's arc is longer than its area says
        z = np.unique(np.round(pts[abs(ra - r) < 0.03][:, ax] - o[ax], 2))
        ends = [h for h in z if half - 0.05 <= h <= half * 1.6 and (abs(z + h) < 0.06).any()]
        h = max(ends) if ends else half
        lo, hi = o[ax] - h, o[ax] + h
        mouth, floor = o.copy(), o.copy()
        mouth[ax], floor[ax] = (hi, lo) if d[ax] > 0 else (lo, hi)
        if within and not all(within[k][0] <= (mouth if k.isupper() else floor)["xyz".index(k.lower())] <= within[k][1]
                              for k in within):
            continue
        out.append((mouth, floor))
    return sorted(out, key=lambda t: tuple(np.round(t[0], 1)))


def hardware(name):
    """[(mesh, colour)], count, [(tip, mouth)] of one hardware item."""
    s = CFG["hardware"][name]
    kind = s["kind"]
    found = holes(s["body"], s["hole"], s["open"], s.get("within"))
    if len(found) != s["count"]:
        sys.exit(f"{name}: expected {s['count']} holes in {s['body']}, the design has {len(found)}")
    d = np.array(AX[s["open"]], float)
    parts, lines = [], []
    for mouth, floor in found:
        if kind == "screw":
            seat = floor if s.get("seat", "floor") == "floor" else mouth
            L = s["length"]
            for m, c in screw(L):
                parts.append((place(m, seat, d), c))
            lines.append((seat - d * L, seat))
        elif kind == "insert":
            for m, c in insert(*CFG["insert_size"]):
                parts.append((place(m, mouth, d), c))
            lines.append((mouth - d * CFG["insert_size"][0], mouth))
    return parts, len(found), lines


# ---------------------------------------------------------------- bought parts, simplified
def pi400():
    out = [(prism_x([(-60, 4.7), (60.4, 4.7), (60.4, 23.5), (56, 25.2), (-57, 10.9), (-60, 9)], -142.8, 142.8), "#d9dde2")]
    sl = (25.2 - 10.9) / 113
    top = lambda y: 10.9 + (y + 57) * sl
    rows = [(-45.5, 11, [1, 1, 1, 1, 5, 1, 1, 1, 1, 1, 1]), (-26, 15.5, [1.8] + [1] * 10 + [2.2]), (-7, 15.5, [1.4] + [1] * 11 + [1.6]),
            (11, 15.5, [1.2] + [1] * 12 + [1.2]), (29, 15.5, [1] * 14), (45, 9, [1] * 14)]
    for y, h, ws in rows:
        x, u = -136, (272 - 2.5 * (len(ws) - 1)) / sum(ws)
        for w in ws:
            z = top(y)
            k = box(x, x + w * u, y - h / 2, y + h / 2, z - 1, z + 3)
            p = k.points.copy()
            p[:, 2] += (p[:, 1] - y) * sl
            k.points = p
            out.append((k, "#fbfcfd"))
            x += w * u + 2.5
    for x, w in ((-85, 15), (-66, 14), (-46, 14), (-26, 14), (-6, 9), (9, 7), (24, 7), (40, 13), (72, 34)):
        out.append((box(x - w / 2, x + w / 2, 60.2, 60.8, 9, 16), "#4a525c"))
    return out


def panel():
    cx, cz, y = -2.8, 179, 11.3
    out = [(box(cx - 82.5, cx + 82.5, y, y + 5.5, cz - 50, cz + 50), "#30363e"),
           (box(cx - 77, cx + 77, y - .05, y, cz - 43, cz + 43), "#5a7fa3"),
           (box(cx - 82.5, cx + 82.5, y + 5.5, y + 7, cz - 50, cz + 50), "#2f7d5b"),
           (box(cx - 82.8, cx - 68, y + 7, y + 13 - 2, cz - 17, cz - 2), STEEL),
           (box(cx - 82.8, cx - 73, y + 7, y + 10.5, cz - 35, cz - 26), STEEL),
           (box(cx - 30, cx + 25, y + 7, y + 8.5, cz - 20, cz + 15), DARK)]
    for sx in (-77.5, 77.5):
        for sz in (-45, 45):
            out.append((place(lathe([(1.3, 0), (3, 0), (3, 4), (1.3, 4)], 24), (cx + sx, y + 7, cz + sz), (0, 1, 0)), BRASS))
    for b in (31.2, 41.5, 51.0):
        out.append((box(cx - b - 1.8, cx - b + 1.8, 19, 21.6, cz - 51, cz - 50), STEEL))
    return out


def amoled():
    x, z, y = -123.25, 209.3, 9.8
    out = [(rbox(x, z, 46, 46, 5.8, y, y + 22.3), "#eef0f2"), (rbox(x, z, 41, 41, 4, y - .05, y + .1), "#5a7fa3")]
    for k in (-10, 0, 10):
        out.append((place(lathe([(.01, 0), (2.6, 0), (2.6, .5), (.01, .5)], 24), (x + k, 19.3, 232.3), (0, 0, 1)), STEEL))
    return out


def bearings(at=(-172.2, -189.2)):
    out = []
    for x0 in at:
        out.append((place(lathe([(9.3, 0), (11, 0), (11, 7), (9.3, 7)], 48), (x0, 21.7, 60), (1, 0, 0)), STEEL))
        out.append((place(lathe([(6.3, .6), (9.3, .6), (9.3, 6.4), (6.3, 6.4)], 48), (x0, 21.7, 60), (1, 0, 0)), DARK))
        out.append((place(lathe([(4, 0), (6.3, 0), (6.3, 7), (4, 7)], 48), (x0, 21.7, 60), (1, 0, 0)), STEEL))
    return out


def pockets(b, z):
    return [f["centroid"] for f in faces(b) if f["plane_normal"] and f["plane_normal"][2] < -.99
            and abs(f["centroid"][2] - z) < .05 and abs(f["area"] - 200) < 1]


def bumper(b):
    out = []
    for c in pockets(b, 3.0):
        dx, dy = (5, 10) if b == "PodShell" else (10, 5)
        out.append((box(c[0] - dx + .4, c[0] + dx - .4, c[1] - dy + .4, c[1] + dy - .4, -1, 3), "#5d6670"))
    return out


def led():
    """Strip in the groove: the groove's roof from the design, 2.4 mm thick."""
    m = body("Base")
    n = m.compute_normals(cell_normals=True, point_normals=False, auto_orient_normals=False)
    c = n.cell_centers().points
    roof = n.extract_cells((abs(c[:, 2] - 5.5) < .02) & (n["Normals"][:, 2] < -.9)).extract_surface().triangulate()
    return [(roof.extrude((0, 0, -2.2), capping=True).triangulate(), "#38c6e8")]


def cables():
    """All three cables in the bay (inside y 11.7 to 28.2), out through the notch (x -140 to -116, y 22.2 to 28.2)."""
    hd = [(-112, 22, 169.5), (-116.5, 23.6, 169.3), (-123, 25.4, 167), (-130, 25.9, 158), (-134, 25.6, 142), (-135, 25.2, 122), (-135, 25.2, 100)]
    us = [(-107, 22.5, 148.5), (-113, 23.3, 148), (-121, 25, 142.5), (-126, 25.4, 132), (-127.5, 25.2, 119), (-127.5, 25.2, 100)]
    return [(box(-112, -86, 16.5, 27.5, 159, 180), DARK), (tube(hd, 1.9), DARK),
            (box(-107, -86, 18.5, 26.5, 142.5, 154.5), "#7b8794"), (tube(us, 1.85), "#7b8794"), *usbc()]


def usbc():
    """Second screen's cable: a straight plug, pointing down; the HDMI and the panel's USB cable pass behind it."""
    x, y = -123.25, 18.4  # middle of the module's lower edge
    es = [(x, y, 164), (x, y, 152), (-122.8, 18.8, 140), (-120.7, 22, 129), (-119.6, 25, 119), (-119.6, 25.2, 100)]
    return [(box(x - 4.2, x + 4.2, y - 1.2, y + 1.2, 186.2, 192), STEEL), (box(x - 6, x + 6, y - 3.2, y + 3.2, 166, 186.2), "#dfe4e8"),
            (place(lathe([(.01, 0), (2.1, 0), (2.7, 3.5), (.01, 3.5)], 24), (x, y, 162.6), (0, 0, 1)), "#dfe4e8"), (tube(es, 1.6), "#c9d0d6")]


def nut_part():
    d = (1, 0, 0)
    return [(place(nut()[0][0], (-152.9, 21.7, 135), d), STEEL)]


def bolt():
    d = (-1, 0, 0)
    return [(place(screw(CFG["elbow_bolt_length"])[0][0], (-186.9, 21.7, 135), d), STEEL)]


BOUGHT = {"Pi400": pi400, "Panel": panel, "Amoled": amoled, "Bearings": bearings, "BearingRight": lambda: bearings([-172.2]), "BearingLeft": lambda: bearings([-189.2]), "BumpersCase": lambda: bumper("Base"),
          "BumperPod": lambda: bumper("PodShell"), "Led": led, "Cables": cables, "CableUsbC": usbc, "Nut": nut_part, "Bolt": bolt}


def item(name):
    """[(mesh, colour)] of a printed body, bought part or hardware item."""
    if name in CFG["parts"]:
        return [(body(name), CFG["colors"][CFG["parts"][name]["color"]])]
    if name in BOUGHT:
        return BOUGHT[name]()
    return hardware(name)[0]


# ---------------------------------------------------------------- drawing
def mix(c, t, to="#ffffff"):
    a, b = (np.array([int(x[i:i + 2], 16) for i in (1, 3, 5)]) for x in (c, to))
    return "#%02x%02x%02x" % tuple(int(v) for v in a * (1 - t) + b * t)


def lum(c):
    return sum(w * int(c[i:i + 2], 16) for w, i in ((.3, 1), (.59, 3), (.11, 5)))


def rot_x(deg, origin):
    a = math.radians(deg)
    m = np.eye(4)
    m[1:3, 1:3] = [[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]
    o = np.array(origin, float)
    m[:3, 3] = o - m[:3, :3] @ o
    return m


def pose_of(name, pose):
    """Screen tilts about the elbow, screen and arm lean about the shoulder."""
    if not pose:
        return None
    g = CFG["pose_groups"]
    m = np.eye(4)
    if name in g["screen"]:
        m = rot_x(pose["tilt"], (0, 21.7, 135)) @ m
    if name in g["screen"] or name in g["arm"]:
        m = rot_x(pose["lean"], (0, 21.7, 60)) @ m
    return m


def draw(out, show, new, view, focus=None, zoom=1.0, ghost=(), pose=None, size=(W, H), fade=True):
    """Renders one picture; returns the 2D overlay (arrows, badges) for it."""
    pl = pv.Plotter(off_screen=True, window_size=size, lighting="none")
    pl.set_background("white")
    d = np.array(view["from"], float)
    d /= np.linalg.norm(d)
    up = np.array(view.get("up", (0, 0, 1)), float)
    right = np.cross(up, d)
    right /= np.linalg.norm(right)
    up = np.cross(d, right)
    boxes = {}

    def add(name, off=(0, 0, 0), is_new=False):
        op = CFG["ghost_opacity"] if name in ghost else 1.0
        m4 = pose_of(name, pose)
        lo, hi = [], []
        for m, c in item(name):
            if m4 is not None:
                m = m.transform(m4, inplace=False)
            pts = m.points
            lo.append(pts.min(0)), hi.append(pts.max(0))
            if any(off):
                m = m.translate(off, inplace=False)
            dark = lum(c) < 90
            col = c if is_new or not fade else mix(c, .30 if dark else .38)
            sm = m.compute_normals(split_vertices=True, feature_angle=28, auto_orient_normals=False)
            pl.add_mesh(sm, color=col, smooth_shading=True, opacity=op, ambient=.38, diffuse=.68, specular=.10, specular_power=18)
            e = m.extract_feature_edges(feature_angle=28, manifold_edges=False, non_manifold_edges=False, boundary_edges=False)
            if e.n_cells:
                ec = mix(col, .42) if dark else mix(col, .62, "#20262c")
                pl.add_mesh(e, color=ec, line_width=2.0 if is_new else 1.6, opacity=min(1, op * 2), lighting=False)
        boxes[name] = (np.min(lo, 0), np.max(hi, 0))

    for n in show:
        add(n)
    for s in new:
        for n in [s["item"], *s.get("with", [])]:
            add(n, s.get("move", (0, 0, 0)), True)

    for v, i in ((d + .55 * up - .35 * right, .82), (d * .6 - .2 * up + .8 * right, .34), (up * 1.0 + .2 * d, .22)):
        pl.add_light(pv.Light(position=tuple(v * 1000), focal_point=(0, 0, 0), intensity=i, light_type="scene light"))

    # frame the picture on the focus items, new parts at both ends of their move
    names = list(focus) if focus else list(show)
    C = []
    corners = lambda b, o=(0, 0, 0): [np.array([b[i][0], b[j][1], b[k][2]]) + o for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    for n in names:
        C += corners(CFG["areas"][n] if n in CFG["areas"] else boxes[n])
    for s in new:
        if not focus or s["item"] in focus or s.get("frame", True):
            C += corners(boxes[s["item"]]) + corners(boxes[s["item"]], np.array(s.get("move", (0, 0, 0)), float))
    C = np.array(C)
    u, v = C @ right, C @ up
    cu, cv = (u.min() + u.max()) / 2, (v.min() + v.max()) / 2
    half = max((v.max() - v.min()) / 2, (u.max() - u.min()) / 2 * size[1] / size[0]) * 1.10 / zoom
    mid = right * cu + up * cv + d * float((C @ d).mean())
    pl.camera.parallel_projection = True
    pl.camera.position = tuple(mid + d * 1500)
    pl.camera.focal_point = tuple(mid)
    pl.camera.up = tuple(up)
    pl.camera.parallel_scale = half
    pl.camera.clipping_range = (100, 3200)
    pl.enable_anti_aliasing("ssaa")
    pl.screenshot(str(out))
    pl.close()

    px = lambda p: (size[0] / 2 + (p @ right - cu) / half * size[1] / 2, size[1] / 2 - (p @ up - cv) / half * size[1] / 2)
    ov = []
    for i, s in numbered(new):
        n, mv = s["item"], np.array(s.get("move", (0, 0, 0)), float)
        lo, hi = boxes[n]
        c = (lo + hi) / 2
        badge = c + mv
        if n in CFG["hardware"]:
            L = hardware(n)[2]
            m4 = pose_of(n, pose)
            for tip, mouth in L:
                a = tip + mv if CFG["hardware"][n]["kind"] == "screw" else tip + mv
                ov.append({"t": "line", "a": px(a), "b": px(mouth)})
            badge = min((m for _, m in L), key=lambda p: (px(p + mv)[0] - (0 if s.get("badge") == "left" else size[0])) ** 2 + px(p + mv)[1] ** 2 * .3) + mv
            s = {**s, "dx": s.get("dx", 46), "dy": s.get("dy", -46)}  # beside the part, not on it
        elif any(mv) and s.get("arrow", True):
            k = mv / np.linalg.norm(mv)
            ext = float(abs(k) @ (hi - lo)) / 2
            a = c + mv - k * ext
            gap = max(np.linalg.norm(mv) - 0, 0)
            b = c - k * (ext - gap) * 0 + k * min(ext, gap * .25)
            if (a - b) @ k < gap * .3:
                a, b = c + mv, c + mv * .25
            ov.append({"t": "arrow", "a": px(a), "b": px(b)})
        if "at" in s:
            badge = np.array(s["at"], float)
        x, y = px(badge)
        ov.append({"t": "badge", "n": i, "p": (min(max(x + s.get("dx", 0), 45), size[0] - 45), min(max(y + s.get("dy", 0), 45), size[1] - 45))})
    return ov


# ---------------------------------------------------------------- steps
def numbered(new):
    """(number, item): items marked `same` share the number of the item before them."""
    out, i = [], 0
    for s in new:
        i += not s.get("same")
        out.append((i, s))
    return out


def all_steps():
    """Every step with its number and the parts already in place before it."""
    out = []
    for ci, ch in enumerate(CFG["chapters"], 1):
        have = []
        for si, st in enumerate(ch["steps"], 1):
            st = dict(st)
            st["id"], st["chapter"] = f"{ci}.{si}", ch["title"]
            st["have"] = list(have)
            out.append(st)
            have = [h for h in st.get("show", have) if h not in st.get("hide", [])]
            for n in st.get("new", []):
                have += [x for x in [n["item"], *n.get("with", [])] if x not in have]
    return out


def job(a):
    kind, x = a
    if kind == "step":
        new = x.get("new", [])
        show = x["show"] if "show" in x else [h for h in x["have"] if h not in x.get("hide", [])]
        moving = {m for n in new for m in [n["item"], *n.get("with", [])]}
        show = [s for s in show if s not in moving]
        ov = draw(IMG / f"step-{x['id']}.png", show, new, CFG["views"][x["view"]] if isinstance(x["view"], str) else x["view"],
                  x.get("focus"), x.get("zoom", 1.0), x.get("ghost", ()), x.get("pose"), fade=bool(new))
        (IMG / f"step-{x['id']}.json").write_text(json.dumps(ov))
    elif kind == "thumb":
        name, v = x
        draw(IMG / f"part-{name}.png", [name], [], {"from": v}, size=(560, 400), fade=False)
    elif kind == "hw":
        name, m = x
        CFG["_hw"] = m
        BOUGHT["_hw"] = lambda: {"screw": lambda: screw(m[1]), "insert": lambda: insert(*CFG["insert_size"]), "nut": nut}[m[0]]()
        draw(IMG / f"hw-{name}.png", ["_hw"], [], {"from": (1, -1.2, .75)}, size=(420, 300), fade=False,
             zoom=m[2] if len(m) > 2 else 1)
    elif kind == "cover":
        draw(IMG / f"{x['id']}.png", CFG["cover"]["show"], [], x["view"], None, x.get("zoom", 1), (), x["pose"],
             size=tuple(x.get("size", (1700, 1500))), fade=False)
    return a[0], (x if isinstance(x, str) else x.get("id") if isinstance(x, dict) else x[0])


# ---------------------------------------------------------------- PDF
E = html.escape


def rich(t):
    t = E(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    t = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', t)
    return re.sub(r"\((\d)\)", r'<span class="dot">\1</span>', t)


def buy_link():
    return f'<a class="buy" href="{E(CFG["buy_url"])}">Where to buy</a>'


def buy_line(t):
    """One line that also shows the address, for people who print the manual."""
    url = E(CFG["buy_url"])
    return f'<p class="buyline">{E(t)} <a href="{url}">{url.split("//")[-1]}</a></p>'


def label(n):
    """(key, quantity, text) of an item for the 'you need' box and the totals."""
    if n in CFG["hardware"]:
        h = CFG["hardware"][n]
        t = "M3 heat-set insert" if h["kind"] == "insert" else f"M3 x {h['length']} screw"
        return t, h["count"], t
    if n in CFG["parts"]:
        return n, 1, CFG["parts"][n]["name"]
    b = CFG["bought"][n]
    return n, b.get("count", 1), b["name"]


def need_list(new):
    rows = {}
    for i, n in numbered(new):
        _, q, t = label(n["item"])
        q0 = rows[i][0] if i in rows else 0
        rows[i] = (q0 + q, n.get("as", t))
    li = "".join(f'<li><span class="dot">{i}</span><span><b>{q}x</b> {E(t)}</span></li>' for i, (q, t) in rows.items())
    return f'<ul class="need">{li}</ul>' if li else ""


def overlay(ov, w=W, h=H):
    s = [f'<svg viewBox="0 0 {w} {h}"><defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.2" markerHeight="4.2" '
         'orient="auto"><path d="M0,0L10,5L0,10z" fill="#e8590c"/></marker></defs>']
    for o in ov:
        if o["t"] == "badge":
            continue
        (x1, y1), (x2, y2) = o["a"], o["b"]
        if math.hypot(x2 - x1, y2 - y1) < 14:
            continue
        if o["t"] == "line":
            s.append(f'<path d="M{x1:.0f},{y1:.0f}L{x2:.0f},{y2:.0f}" stroke="#e8590c" stroke-width="4" stroke-dasharray="11 8" fill="none"/>'
                     f'<circle cx="{x2:.0f}" cy="{y2:.0f}" r="6" fill="#e8590c"/>')
        else:
            s.append(f'<path d="M{x1:.0f},{y1:.0f}L{x2:.0f},{y2:.0f}" stroke="#fff" stroke-width="17" fill="none" opacity=".8"/>'
                     f'<path d="M{x1:.0f},{y1:.0f}L{x2:.0f},{y2:.0f}" stroke="#e8590c" stroke-width="9" fill="none" marker-end="url(#ah)"/>')
    for o in ov:
        if o["t"] == "badge":
            x, y = o["p"]
            s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="29" fill="#e8590c" stroke="#fff" stroke-width="5"/>'
                     f'<text x="{x:.0f}" y="{y + 13:.0f}" text-anchor="middle" font-size="37" font-weight="700" fill="#fff">{o["n"]}</text>')
    return "".join(s) + "</svg>"


def make_html(steps):
    used, parts_used = {}, {}
    for st in steps:
        for n in st.get("new", []):
            if n.get("again"):
                continue
            k, q, t = label(n["item"])
            tgt = parts_used if n["item"] in CFG["parts"] else used
            tgt[k] = tgt.get(k, 0) + q
    seen = {p for st in steps for p in st.get("show", [])} | set(parts_used)
    missing = [p for p in CFG["parts"] if p not in seen]
    if missing:
        sys.exit(f"parts never used in a step: {missing}")

    pages = []
    footer = lambda: f'<div class="foot"><span>{E(CFG["title"])}</span><span>{len(pages) + 1}</span></div>'
    page = lambda body_, cls="": pages.append(f'<section class="page {cls}">{body_}{footer() if cls != "cover" else ""}</section>')
    rows = lambda items: "".join(f"<li>{rich(i)}</li>" for i in items)

    page(f'<div class="ctitle"><h1>{E(CFG["title"])}</h1><h2>{E(CFG["subtitle"])}</h2></div><img src="img/cover.png">'
         f'<div class="cfoot">{E(CFG["version"])}</div>', "cover")

    toc = "".join(f'<li><a href="#c{i}"><b>{i}</b> {E(c["title"])}</a><span>{len(c["steps"])} steps</span></li>'
                  for i, c in enumerate(CFG["chapters"], 1))
    intro = CFG["intro"]
    page(f'<h1>Before you start</h1><p>{rich(intro["text"])}</p><h3>Contents</h3><ul class="toc">{toc}</ul>'
         f'<h3>How to read the pictures</h3><ul>{rows(intro["reading"])}</ul><h3>Tools {buy_link()}</h3><ul>{rows(intro["tools"])}</ul>'
         f'<h3>Safety</h3><ul>{rows(intro["safety"])}</ul>')

    # hardware
    hw = []
    order = ["M3 heat-set insert"] + sorted((k for k in used if re.match(r"M3 x \d", k)), key=lambda k: int(re.search(r"x (\d+)", k)[1]))
    where = {}
    for st in steps:
        for n in st.get("new", []):
            if n["item"] in CFG["hardware"]:
                w = where.setdefault(label(n["item"])[0], {})
                w[st["id"]] = w.get(st["id"], 0) + label(n["item"])[1]
    for k in order:
        L = re.search(r"x (\d+)", k)
        img = "insert" if not L else f"m3x{L[1]}"
        note = CFG["hardware_notes"].get(k, "")
        hw.append((img, used[k], k, note, ", ".join(f"{q} in step {i}" for i, q in where[k].items())))
    for n in ("Bolt", "Nut"):
        b = CFG["bought"][n]
        st = next(s["id"] for s in steps if any(x["item"] == n for x in s.get("new", [])))
        hw.append(("bolt" if n == "Bolt" else "nut", b.get("count", 1), b["name"], b.get("note", ""), f"1 in step {st}"))
    tr = "".join(f'<tr><td><img src="img/hw-{i}.png"></td><td class="q">{q}x</td><td><b>{E(n)}</b><br>{rich(t)}</td><td>{E(w)}</td><td>{buy_link()}</td></tr>'
                 for i, q, n, t, w in hw)
    nscrews = sum(v for k, v in used.items() if re.match(r"M3 x \d", k)) + 1
    page(f'<h1>Screws, inserts and nut</h1><p>In total <b>{nscrews} screws</b>, <b>{used["M3 heat-set insert"]} heat-set inserts</b> and '
         f'<b>1 nut</b>. All screws are M3 socket cap screws (2.5 mm hex key).</p><table class="hw">'
         f'<tr><th></th><th></th><th>What</th><th>Where</th><th></th></tr>{tr}</table>')

    buy = "".join(f'<tr><td class="q">{b.get("total", b.get("count", 1))}x</td><td><b>{E(b["name"])}</b><br>{rich(b.get("note", ""))}</td><td>{buy_link()}</td></tr>'
                  for k, b in CFG["bought"].items() if k not in ("Bolt", "Nut") and not b.get("hidden"))
    page(f'<h1>Other parts to buy</h1>{buy_line("Shop links for all parts, screws and tools are in the README:")}<table class="hw">{buy}</table><h3>Printing</h3><ul>{rows(CFG["printing"])}</ul>')

    # printed parts
    groups = {}
    for n, p in CFG["parts"].items():
        g = groups.setdefault((p.get("file"), p["name"]), {"n": n, "p": p, "q": 0})
        g["q"] += 1
    cards = []
    for g in groups.values():
        p, n = g["p"], g["n"]
        q = p.get("print_qty", g["q"])
        f = (HERE / p["file"]).resolve()
        if not f.exists():
            sys.exit(f"missing print file {f}")
        qt = p.get("print_note") or f"{q}x"
        cards.append(f'<div class="card"><img src="img/part-{n}.png"><div><b>{E(p["name"])}</b><span class="qty">{E(qt)}</span><br>'
                     f'<i class="sw" style="background:{CFG["colors"][p["color"]]}"></i>{E(p.get("material", "") + " " + p["color"])}<br>'
                     f'<code>{E(Path(p["file"]).parent.name)}/<wbr>{E(f.name)}</code></div></div>')
    for i in range(0, len(cards), 10):
        note = f'<div class="note">{rich(CFG["printed_note"])}</div>' if i + 10 >= len(cards) else ""
        page(f'<h1>Printed parts{"" if i == 0 else " (continued)"}</h1><div class="cards">{"".join(cards[i:i + 10])}</div>{note}')

    # inserts how-to
    h = CFG["insert_howto"]
    page(f'<h1 id="inserts">{E(h["title"])}</h1><div class="howto"><img src="img/hw-insert.png"><div><p>{rich(h["text"])}</p></div></div><ol>{rows(h["steps"])}</ol>'
         + "".join(f'<div class="note">{rich(n)}</div>' for n in h["notes"]))

    # steps, two on a page
    def block(st):
        ov = json.loads((IMG / f"step-{st['id']}.json").read_text())
        need = need_list(st.get("new", []))
        tip = "".join(f'<div class="note">{rich(t)}</div>' for t in st.get("tips", []))
        warn = "".join(f'<div class="warn">{rich(t)}</div>' for t in st.get("warn", []))
        return (f'<div class="step"><h2><span>{st["id"]}</span>{E(st["title"])}</h2><div class="cols"><div class="pic">'
                f'<img src="img/step-{st["id"]}.png">{overlay(ov)}</div><div class="txt">{need}<ul class="do">{rows(st["text"])}</ul>{warn}{tip}</div></div></div>')

    for ci, ch in enumerate(CFG["chapters"], 1):
        ss = [s for s in steps if s["id"].split(".")[0] == str(ci)]
        for i in range(0, len(ss), 2):
            head = f'<div class="chap" id="c{ci}"><b>{ci}</b> {E(ch["title"])}<span>{E(ch.get("intro", ""))}</span></div>' if i == 0 else \
                f'<div class="chap small"><b>{ci}</b> {E(ch["title"])}</div>'
            page(head + "".join(block(s) for s in ss[i:i + 2]), "steps")

    end = CFG["finish"]
    pics = "".join(f'<figure><img src="img/{p["id"]}.png"><figcaption>{E(p["caption"])}</figcaption></figure>' for p in end["pictures"])
    page(f'<h1>{E(end["title"])}</h1><div class="figs">{pics}</div>' + "".join(f'<h3>{E(s["title"])}</h3><ul>{rows(s["items"])}</ul>' for s in end["sections"]))

    css = (HERE / "manual.css").read_text(encoding="utf-8")
    (BUILD / "manual.html").write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{E(CFG["title"])} - build manual</title>'
                                       f'<style>{css}</style>{"".join(pages)}</html>', encoding="utf-8")
    print(f"{len(steps)} steps, {len(pages)} pages; {nscrews} screws, {used['M3 heat-set insert']} inserts, {len(groups)} different printed parts")


def make_pdf():
    out = HERE / CFG["output"]
    cands = [shutil.which(x) for x in ("msedge", "chrome", "chromium", "google-chrome")] + [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    br = next((c for c in cands if c and Path(c).exists()), None) or sys.exit("needs Edge or Chrome to write the PDF")
    tmp = BUILD / "out.pdf"
    tmp.unlink(missing_ok=True)
    subprocess.run([br, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={BUILD / 'browser'}",
                    f"--print-to-pdf={tmp}", (BUILD / "manual.html").as_uri()], check=True, capture_output=True, timeout=120)
    shutil.copyfile(tmp, out)
    print("wrote", out, f"{out.stat().st_size / 1e6:.1f} MB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--text", action="store_true")
    ap.add_argument("--export", action="store_true")
    a = ap.parse_args()
    IMG.mkdir(parents=True, exist_ok=True)
    export(a.export)
    for n in CFG["hardware"]:
        hardware(n)  # stops here if the design's holes don't match
    steps = all_steps()
    jobs = []
    if not a.text:
        jobs = [("step", s) for s in steps if not a.only or s["id"] in a.only]
        if not a.only:
            jobs += [("cover", x) for x in (CFG["cover"], *CFG["finish"]["pictures"])]
            seen = set()
            for n, p in CFG["parts"].items():
                if (p["file"], p["name"]) not in seen:
                    seen.add((p["file"], p["name"]))
                    jobs.append(("thumb", (n, p.get("look", (1, -1.3, .8)))))
            Ls = sorted({h["length"] for h in CFG["hardware"].values() if h["kind"] == "screw"})
            jobs += [("hw", (f"m3x{L}", ("screw", L, .55 + L / 27))) for L in Ls]
            jobs += [("hw", ("bolt", ("screw", CFG["elbow_bolt_length"]))), ("hw", ("insert", ("insert", 0, .7))), ("hw", ("nut", ("nut", 0, .7)))]
    if jobs:
        with ProcessPoolExecutor(min(6, max(1, (os.cpu_count() or 2) // 2))) as ex:
            for r in ex.map(job, jobs):
                print("drew", *r, flush=True)
    make_html(steps)
    make_pdf()


if __name__ == "__main__":
    main()
