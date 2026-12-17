#!/usr/bin/env python3
"""Generate assets/models/huozi.glb -- movable-type (活字印刷) printing table.

True 3D scene for history7b lesson14: iron-frame tray with a grid of clay
type blocks (mirrored glyphs via a procedural texture atlas), loose type
blocks, ink slab + wide ink brush, a curled printed sheet, a finished
printed page on a book stack, and a bookshop sign / lantern for the 市井 step.

Pure Python + PIL + numpy; no trimesh / Blender needed.  Textures are drawn
procedurally (glyphs from the system Noto Serif CJK font, mirrored as real
printing type is) and embedded in the GLB.

Named nodes (viewer highlights / animates these):
    tray_frame, type_blocks (child: loose_type), ink (child: ink_brush),
    paper, printed_page, market_props, table, ground

Usage:  python3 tools/make_huozi.py [output.glb]
"""
import io
import json
import math
import os
import struct
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = os.path.join(HERE, "..", "assets", "models", "huozi.glb")
FONT_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
FONT_SERIF_R = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
rng = np.random.default_rng(1040)  # 毕昇活字 ~1040

# 8 cols x 6 rows of type in the tray
GRID_CHARS = [
    "天地人和山水风月",
    "日星春夏秋冬文书",
    "活字印刷文明传播",
    "宋元科技市井繁华",
    "毕昇胶泥火烧坚硬",
    "排版刷墨覆纸揭印",
]
COLS, ROWS = 8, 6


def font(size, bold=True):
    return ImageFont.truetype(FONT_SERIF if bold else FONT_SERIF_R, size)


def jpeg(img, q=86):
    buf = io.BytesIO()
    img.convert("RGB").save(buf, "JPEG", quality=q)
    return buf.getvalue()


def noise_over(img, amount=10):
    a = np.asarray(img).astype(np.int16)
    a += rng.integers(-amount, amount + 1, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- textures
def tex_atlas():
    """Type-block tops: baked-clay cell + raised, MIRRORED, inked glyph."""
    cell = 128
    img = Image.new("RGB", (COLS * cell, ROWS * cell), (146, 92, 58))
    d = ImageDraw.Draw(img)
    f = font(84)
    for r in range(ROWS):
        for c in range(COLS):
            x, y = c * cell, r * cell
            tone = int(rng.integers(-14, 15))
            base = (150 + tone, 94 + tone // 2, 58 + tone // 3)
            d.rectangle([x, y, x + cell - 1, y + cell - 1], fill=base)
            # bevel shading: light top/left, dark bottom/right, inner face
            d.rectangle([x, y, x + cell - 1, y + 9], fill=(base[0] + 34, base[1] + 26, base[2] + 16))
            d.rectangle([x, y, x + 9, y + cell - 1], fill=(base[0] + 22, base[1] + 16, base[2] + 10))
            d.rectangle([x, y + cell - 10, x + cell - 1, y + cell - 1], fill=(base[0] - 38, base[1] - 28, base[2] - 18))
            d.rectangle([x + cell - 10, y, x + cell - 1, y + cell - 1], fill=(base[0] - 26, base[1] - 20, base[2] - 12))
            d.rectangle([x + 10, y + 10, x + cell - 11, y + cell - 11],
                        fill=(base[0] + 8, base[1] + 6, base[2] + 4))
            # glyph drawn on its own tile, flipped horizontally (mirror type),
            # with a pale offset underneath to fake the raised relief edge
            tile = Image.new("RGBA", (cell, cell), (0, 0, 0, 0))
            td = ImageDraw.Draw(tile)
            ch = GRID_CHARS[r][c]
            td.text((cell / 2 + 2, cell / 2 + 3), ch, font=f, anchor="mm",
                    fill=(232, 196, 150, 160))
            td.text((cell / 2, cell / 2), ch, font=f, anchor="mm",
                    fill=(26, 20, 16, 255))
            img.paste(Image.alpha_composite(
                Image.new("RGBA", (cell, cell), (0, 0, 0, 0)),
                tile.transpose(Image.FLIP_LEFT_RIGHT)), (x, y),
                tile.transpose(Image.FLIP_LEFT_RIGHT))
    return jpeg(noise_over(img, 7), 88)


def tex_clay():
    img = Image.new("RGB", (256, 256), (140, 86, 54))
    a = np.asarray(img).astype(np.int16)
    a[..., 0] += rng.integers(-22, 23, (256, 256))
    a[..., 1] += rng.integers(-14, 15, (256, 256))
    a[..., 2] += rng.integers(-9, 10, (256, 256))
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for _ in range(500):  # kiln speckles / pores
        x, y = rng.integers(0, 256, 2)
        r = rng.integers(1, 4)
        d.ellipse([x, y, x + r, y + r], fill=(104, 60, 38) if rng.random() < .6 else (176, 118, 76))
    return jpeg(img, 84)


def tex_wood(dark=False):
    w = h = 512
    base = np.zeros((h, w, 3), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    grain = np.sin((yy * 0.55) + 6 * np.sin(xx * 0.012) + rng.normal(0, 1.2, (h, w)))
    plank = (yy // 128) % 2
    tone = 0.86 + 0.14 * grain + plank * 0.05
    rgb = np.array([122, 82, 48] if dark else [156, 110, 66], np.float32)
    for i in range(3):
        base[..., i] = rgb[i] * tone
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    for y in (0, 128, 256, 384):
        d.line([(0, y), (w, y)], fill=(70, 44, 24), width=3)
    for _ in range(14):  # knots
        x, y = rng.integers(0, w), rng.integers(0, h)
        d.ellipse([x - 9, y - 4, x + 9, y + 4], outline=(84, 54, 30), width=2)
    return jpeg(noise_over(img, 5), 84)


def tex_iron():
    img = Image.new("RGB", (256, 256), (62, 58, 56))
    img = noise_over(img, 16)
    d = ImageDraw.Draw(img)
    for _ in range(260):
        x, y = rng.integers(0, 256, 2)
        d.point((x, y), fill=(96, 88, 80) if rng.random() < .5 else (36, 34, 33))
    return jpeg(img, 82)


def tex_mat():
    w = h = 512
    a = np.zeros((h, w, 3), np.uint8)
    yy, xx = np.mgrid[0:h, 0:w]
    weave = ((xx // 16) + (yy // 16)) % 2
    a[..., 0] = np.where(weave, 168, 146)
    a[..., 1] = np.where(weave, 138, 116)
    a[..., 2] = np.where(weave, 92, 74)
    return jpeg(noise_over(Image.fromarray(a), 8), 82)


def _printed_sheet(title_cols, body_cols, seal="宋"):
    """Cream sheet, vertical columns right-to-left, red seal. 640x448."""
    w, h = 640, 448
    img = Image.new("RGB", (w, h), (246, 238, 218))
    img = noise_over(img, 4)
    d = ImageDraw.Draw(img)
    d.rectangle([18, 18, w - 19, h - 19], outline=(90, 70, 48), width=3)
    d.rectangle([28, 28, w - 29, h - 29], outline=(150, 124, 88), width=1)
    # title column (rightmost, larger)
    x = w - 78
    for i, ch in enumerate(title_cols):
        d.text((x, 66 + i * 62), ch, font=font(52), anchor="mm", fill=(34, 28, 24))
    d.line([(x - 42, 40), (x - 42, h - 40)], fill=(150, 124, 88), width=2)
    for ci, col in enumerate(body_cols):
        cx = x - 96 - ci * 56
        for i, ch in enumerate(col):
            d.text((cx, 62 + i * 46), ch, font=font(36, bold=False),
                   anchor="mm", fill=(44, 38, 32))
    # red seal, lower-left
    sx, sy = 52, h - 104
    d.rounded_rectangle([sx, sy, sx + 56, sy + 56], 6, fill=(176, 48, 38))
    d.text((sx + 28, sy + 29), seal, font=font(38), anchor="mm", fill=(248, 240, 224))
    return jpeg(img, 88)


def tex_paper():
    return _printed_sheet("活字印刷", [
        "毕昇胶泥刻字", "火烧坚硬成印", "排版刷墨覆纸",
        "揭印字迹清晰", "拆版可以再用", "一版多印传文",
    ])


def tex_page():
    return _printed_sheet("梦溪笔谈", [
        "沈括记录活字", "板印书籍唐人", "未盛之时毕昇",
        "又为活板其法", "用胶泥刻字薄", "如钱唇烧令坚",
    ], seal="沈")


def tex_sign():
    w, h = 256, 512
    img = Image.new("RGB", (w, h), (58, 40, 26))
    img = noise_over(img, 6)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, w - 15, h - 15], outline=(198, 158, 96), width=5)
    for i, ch in enumerate("书肆"):
        d.text((w / 2, 128 + i * 150), ch, font=font(118), anchor="mm",
               fill=(240, 222, 182))
    d.text((w / 2, h - 52), "活字印书", font=font(34), anchor="mm",
           fill=(198, 158, 96))
    return jpeg(img, 88)


def tex_book_cover():
    w, h = 256, 384
    img = Image.new("RGB", (w, h), (44, 72, 96))
    img = noise_over(img, 5)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 26, h], fill=(30, 50, 68))          # stitched spine
    for y in range(30, h, 56):
        d.line([(4, y), (22, y)], fill=(226, 214, 190), width=3)
    d.rectangle([86, 46, 196, 250], fill=(240, 232, 210))
    for i, ch in enumerate("宋史"):
        d.text((141, 104 + i * 92), ch, font=font(72), anchor="mm",
               fill=(40, 34, 28))
    return jpeg(img, 86)


# ---------------------------------------------------------------- geometry
def rot(v, rx=0.0, ry=0.0, rz=0.0):
    x, y, z = v
    if rz:
        c, s = math.cos(rz), math.sin(rz); x, y = c * x - s * y, s * x + c * y
    if rx:
        c, s = math.cos(rx), math.sin(rx); y, z = c * y - s * z, s * y + c * z
    if ry:
        c, s = math.cos(ry), math.sin(ry); x, z = c * x + s * z, -s * x + c * z
    return (x, y, z)


class Mesh:
    """Collects polygons per material name -> glTF primitives."""

    def __init__(self, name):
        self.name = name
        self.prims = {}   # material -> dict(pos=[], nrm=[], uv=[], idx=[])

    def _p(self, mat):
        return self.prims.setdefault(mat, dict(pos=[], nrm=[], uv=[], idx=[]))

    def poly(self, mat, pts, uvs=None, normals=None):
        p = self._p(mat)
        base = len(p["pos"]) // 3
        if normals is None:
            a = np.array(pts[1]) - np.array(pts[0])
            b = np.array(pts[2]) - np.array(pts[0])
            n = np.cross(a, b)
            ln = np.linalg.norm(n) or 1.0
            normals = [tuple(n / ln)] * len(pts)
        if uvs is None:
            uvs = [(0, 0)] * len(pts)
        for pt, uv, n in zip(pts, uvs, normals):
            p["pos"] += list(pt); p["uv"] += list(uv); p["nrm"] += list(n)
        for i in range(1, len(pts) - 1):
            p["idx"] += [base, base + i, base + i + 1]

    def box(self, mat, c, s, uv_rect=(0, 0, 1, 1), r=(0, 0, 0), top_mat=None,
            top_uv=None):
        """Axis box centred c, size s, optional Euler r=(rx,ry,rz)."""
        hx, hy, hz = s[0] / 2, s[1] / 2, s[2] / 2
        u0, v0, u1, v1 = uv_rect

        def T(x, y, z):
            q = rot((x, y, z), *r)
            return (c[0] + q[0], c[1] + q[1], c[2] + q[2])

        faces = [
            # top, bottom, front(+z), back(-z), right(+x), left(-x)
            ([(-hx, hy, -hz), (-hx, hy, hz), (hx, hy, hz), (hx, hy, -hz)],
             [(u0, v0), (u0, v1), (u1, v1), (u1, v0)]),
            ([(-hx, -hy, hz), (-hx, -hy, -hz), (hx, -hy, -hz), (hx, -hy, hz)],
             [(u0, v1), (u0, v0), (u1, v0), (u1, v1)]),
            ([(-hx, -hy, hz), (hx, -hy, hz), (hx, hy, hz), (-hx, hy, hz)],
             [(u0, v1), (u1, v1), (u1, v0), (u0, v0)]),
            ([(hx, -hy, -hz), (-hx, -hy, -hz), (-hx, hy, -hz), (hx, hy, -hz)],
             [(u0, v1), (u1, v1), (u1, v0), (u0, v0)]),
            ([(hx, -hy, hz), (hx, -hy, -hz), (hx, hy, -hz), (hx, hy, hz)],
             [(u0, v1), (u1, v1), (u1, v0), (u0, v0)]),
            ([(-hx, -hy, -hz), (-hx, -hy, hz), (-hx, hy, hz), (-hx, hy, -hz)],
             [(u0, v1), (u1, v1), (u1, v0), (u0, v0)]),
        ]
        for i, (pts, uvs) in enumerate(faces):
            m, uu = mat, uvs
            if i == 0 and top_mat:
                m = top_mat
                if top_uv:
                    a, b, cc, dd = top_uv
                    uu = [(a, b), (a, dd), (cc, dd), (cc, b)]
            self.poly(m, [T(*p) for p in pts], uu)

    def cylinder(self, mat, c, r_bot, r_top, h, seg=20, r=(0, 0, 0),
                 scale_xz=(1.0, 1.0), caps=True):
        def T(x, y, z):
            q = rot((x * scale_xz[0], y, z * scale_xz[1]), *r)
            return (c[0] + q[0], c[1] + q[1], c[2] + q[2])

        ring_b, ring_t = [], []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            ring_b.append((r_bot * math.cos(a), -h / 2, r_bot * math.sin(a)))
            ring_t.append((r_top * math.cos(a), h / 2, r_top * math.sin(a)))
        for i in range(seg):
            j = (i + 1) % seg
            pts = [ring_b[j], ring_b[i], ring_t[i], ring_t[j]]
            nrms = []
            for p in pts:
                n = rot((p[0], 0, p[2]), *r)
                ln = math.hypot(n[0], n[2]) or 1.0
                nrms.append((n[0] / ln, 0, n[2] / ln))
            u0, u1 = i / seg, (i + 1) / seg
            self.poly(mat, [T(*p) for p in pts],
                      [(u1, 1), (u0, 1), (u0, 0), (u1, 0)], nrms)
        if caps:
            for ring, y, flip in ((ring_t, h / 2, False), (ring_b, -h / 2, True)):
                cen = T(0, y, 0)
                for i in range(seg):
                    j = (i + 1) % seg
                    tri = [cen, T(*ring[i]), T(*ring[j])] if flip else \
                          [cen, T(*ring[j]), T(*ring[i])]
                    self.poly(mat, tri, [(0.5, 0.5), (0, 0), (1, 0)])

    def sphere(self, mat, c, rad, seg=18, rings=12, scale=(1, 1, 1)):
        def P(i, j):
            th = math.pi * i / rings
            ph = 2 * math.pi * j / seg
            v = (rad * math.sin(th) * math.cos(ph) * scale[0],
                 rad * math.cos(th) * scale[1],
                 rad * math.sin(th) * math.sin(ph) * scale[2])
            return (c[0] + v[0], c[1] + v[1], c[2] + v[2]), \
                   tuple(np.array(v) / (np.linalg.norm(v) or 1))
        for i in range(rings):
            for j in range(seg):
                pts, nrms = [], []
                for a, b in ((i + 1, j + 1), (i + 1, j), (i, j), (i, j + 1)):
                    p, n = P(a, b); pts.append(p); nrms.append(n)
                self.poly(mat, pts, [(0, 1), (1, 1), (1, 0), (0, 0)], nrms)

    def type_block(self, cx, cz, y0, size, height, cell_idx, ry=0.0):
        """Bevelled clay block; top face samples its atlas cell."""
        hb, ht = size / 2, size / 2 - 0.022
        y1, y2 = y0 + height - 0.045, y0 + height
        corners = [(-1, -1), (1, -1), (1, 1), (-1, 1)]

        def T(x, y, z):
            q = rot((x, y, z), ry=ry)
            return (cx + q[0], y, cz + q[2])

        for i in range(4):
            j = (i + 1) % 4
            (ax, az), (bx, bz) = corners[i], corners[j]
            # vertical wall
            self.poly("clay", [T(bx * hb, y0, bz * hb), T(ax * hb, y0, az * hb),
                               T(ax * hb, y1, az * hb), T(bx * hb, y1, bz * hb)],
                      [(1, 1), (0, 1), (0, 0.25), (1, 0.25)])
            # bevel shoulder
            self.poly("clay", [T(bx * hb, y1, bz * hb), T(ax * hb, y1, az * hb),
                               T(ax * ht, y2, az * ht), T(bx * ht, y2, bz * ht)],
                      [(1, 0.25), (0, 0.25), (0, 0), (1, 0)])
        c, r = cell_idx % COLS, cell_idx // COLS
        u0, u1 = c / COLS, (c + 1) / COLS
        v0, v1 = r / ROWS, (r + 1) / ROWS
        pad_u, pad_v = 0.012 / COLS, 0.012 / ROWS
        self.poly("atlas",
                  [T(-ht, y2, -ht), T(-ht, y2, ht), T(ht, y2, ht), T(ht, y2, -ht)],
                  [(u0 + pad_u, v0 + pad_v), (u0 + pad_u, v1 - pad_v),
                   (u1 - pad_u, v1 - pad_v), (u1 - pad_u, v0 + pad_v)])
        self.poly("clay",
                  [T(-hb, y0, hb), T(-hb, y0, -hb), T(hb, y0, -hb), T(hb, y0, hb)],
                  [(0, 1), (0, 0), (1, 0), (1, 1)])

    def curved_sheet(self, mat, w, d, curl=0.34, nx=18, nz=12, lift_edge=1):
        """Paper in local coords (centre origin), one long edge curling up."""
        def Y(x, z):
            t = (x / w + 0.5) if lift_edge > 0 else (0.5 - x / w)
            t = max(0.0, (t - 0.45) / 0.55)
            return curl * t * t + 0.02 * math.sin(z / d * math.pi) \
                + 0.015 * math.sin(x * 3.1)
        for i in range(nx):
            for j in range(nz):
                x0 = -w / 2 + w * i / nx; x1 = -w / 2 + w * (i + 1) / nx
                z0 = -d / 2 + d * j / nz; z1 = -d / 2 + d * (j + 1) / nz
                pts = [(x0, Y(x0, z0), z0), (x0, Y(x0, z1), z1),
                       (x1, Y(x1, z1), z1), (x1, Y(x1, z0), z0)]
                nrms = []
                for (x, y, z) in pts:
                    e = 0.02
                    dydx = (Y(x + e, z) - Y(x - e, z)) / (2 * e)
                    dydz = (Y(x, z + e) - Y(x, z - e)) / (2 * e)
                    n = np.array([-dydx, 1.0, -dydz])
                    nrms.append(tuple(n / np.linalg.norm(n)))
                u0, u1 = i / nx, (i + 1) / nx
                v0, v1 = j / nz, (j + 1) / nz
                self.poly(mat, pts, [(u0, v0), (u0, v1), (u1, v1), (u1, v0)], nrms)


# ---------------------------------------------------------------- scene
MATERIALS = {
    # name: (texture or None, baseColor RGBA, metallic, roughness, double, emissive)
    "atlas":  ("atlas", (1, 1, 1, 1), 0.0, 0.82, False, None),
    "clay":   ("clay", (1, 1, 1, 1), 0.0, 0.9, False, None),
    "wood":   ("wood", (1, 1, 1, 1), 0.0, 0.8, False, None),
    "wood_d": ("wood_d", (1, 1, 1, 1), 0.0, 0.82, False, None),
    "iron":   ("iron", (1, 1, 1, 1), 0.55, 0.5, False, None),
    "mat":    ("mat", (1, 1, 1, 1), 0.0, 0.95, False, None),
    "paper":  ("paper", (1, 1, 1, 1), 0.0, 0.92, True, None),
    "page":   ("page", (1, 1, 1, 1), 0.0, 0.92, True, None),
    "sign":   ("sign", (1, 1, 1, 1), 0.0, 0.8, False, None),
    "cover":  ("cover", (1, 1, 1, 1), 0.0, 0.85, False, None),
    "ink_pool": (None, (0.03, 0.03, 0.035, 1), 0.1, 0.18, False, None),
    "stone":  (None, (0.16, 0.155, 0.15, 1), 0.05, 0.55, False, None),
    "bristle": (None, (0.09, 0.07, 0.055, 1), 0.0, 0.95, False, None),
    "bamboo": (None, (0.72, 0.58, 0.34, 1), 0.0, 0.85, False, None),
    "cream":  (None, (0.94, 0.89, 0.78, 1), 0.0, 0.92, False, None),
    "red":    (None, (0.68, 0.16, 0.12, 1), 0.0, 0.7, False, (0.30, 0.05, 0.03)),
    "gold":   (None, (0.78, 0.60, 0.30, 1), 0.65, 0.35, False, None),
    "book_a": (None, (0.20, 0.32, 0.42, 1), 0.0, 0.85, False, None),
    "book_b": (None, (0.45, 0.22, 0.16, 1), 0.0, 0.85, False, None),
    "book_c": (None, (0.30, 0.38, 0.24, 1), 0.0, 0.85, False, None),
    "book_d": (None, (0.55, 0.42, 0.24, 1), 0.0, 0.85, False, None),
}

TRAY_C = (-1.25, -0.35)          # tray centre (x, z)
TRAY_W, TRAY_D = 2.72, 2.06
BLOCK_TOP = 0.38


def build_scene():
    nodes = []   # dict(name, mesh or None, translation, rotation_euler, children)

    # --- ground mat + table ---------------------------------------------
    g = Mesh("ground")
    g.box("mat", (0, -1.62, 0), (15, 0.08, 10.5), uv_rect=(0, 0, 6, 4))
    nodes.append(dict(name="ground", mesh=g))

    t = Mesh("table")
    t.box("wood", (0, -0.11, 0), (6.7, 0.22, 4.3), uv_rect=(0, 0, 2.4, 1.6))
    t.box("wood_d", (0, -0.34, 1.86), (6.1, 0.26, 0.14))
    t.box("wood_d", (0, -0.34, -1.86), (6.1, 0.26, 0.14))
    for sx in (-1, 1):
        for sz in (-1, 1):
            t.box("wood_d", (sx * 3.0, -0.92, sz * 1.82), (0.26, 1.44, 0.26))
            t.box("wood_d", (sx * 3.0, -1.52, sz * 1.82), (0.4, 0.12, 0.4))
    nodes.append(dict(name="table", mesh=t))

    # --- tray frame: wooden base board + iron rails + bamboo dividers ---
    f = Mesh("tray_frame")
    cx, cz = TRAY_C
    f.box("wood_d", (cx, 0.06, cz), (TRAY_W + 0.16, 0.12, TRAY_D + 0.16),
          uv_rect=(0, 0, 1.6, 1.2))
    rail_h, rail_w, ry_ = 0.30, 0.13, 0.12 + 0.15
    f.box("iron", (cx, ry_, cz - TRAY_D / 2 + rail_w / 2), (TRAY_W, rail_h, rail_w))
    f.box("iron", (cx, ry_, cz + TRAY_D / 2 - rail_w / 2), (TRAY_W, rail_h, rail_w))
    f.box("iron", (cx - TRAY_W / 2 + rail_w / 2, ry_, cz), (rail_w, rail_h, TRAY_D))
    f.box("iron", (cx + TRAY_W / 2 - rail_w / 2, ry_, cz), (rail_w, rail_h, TRAY_D))
    for sx in (-1, 1):                       # corner brackets + rivets
        for sz in (-1, 1):
            f.box("iron", (cx + sx * (TRAY_W / 2 - 0.02), 0.30,
                           cz + sz * (TRAY_D / 2 - 0.02)), (0.2, 0.36, 0.2))
    for i in range(9):
        x = cx - TRAY_W / 2 + 0.18 + i * (TRAY_W - 0.36) / 8
        for sz in (-1, 1):
            f.cylinder("gold", (x, 0.43, cz + sz * (TRAY_D / 2 - rail_w / 2)),
                       0.028, 0.028, 0.03, seg=10)
    pitch = 0.29
    for r in range(ROWS + 1):                # bamboo row dividers
        z = cz + (r - ROWS / 2) * pitch
        f.box("bamboo", (cx, 0.20, z), (COLS * pitch + 0.04, 0.16, 0.028))
    nodes.append(dict(name="tray_frame", mesh=f))

    # --- type blocks in the tray + loose blocks beside it ----------------
    tb = Mesh("type_blocks")
    for r in range(ROWS):
        for c in range(COLS):
            x = cx + (c - (COLS - 1) / 2) * pitch
            z = cz + (r - (ROWS - 1) / 2) * pitch
            jitter = float(rng.uniform(-0.012, 0.012))
            tb.type_block(x, z, 0.12, 0.262, BLOCK_TOP - 0.12 + jitter,
                          r * COLS + c, ry=float(rng.uniform(-0.02, 0.02)))

    loose = Mesh("loose_type")
    loose_defs = [  # local coords around the loose_type origin
        (-1.05, 0.0, 0.10, 0.4, 16), (-0.68, 0.0, -0.16, -0.3, 17),
        (-0.34, 0.0, 0.18, 0.15, 18), (0.02, 0.0, -0.10, 0.9, 19),
        (0.38, 0.0, 0.16, -0.5, 40), (0.74, 0.0, -0.14, 0.25, 41),
        (-0.52, 0.27, 0.02, 0.7, 42), (1.08, 0.0, 0.12, -0.15, 2),
    ]
    for (x, y, z, yaw, cell) in loose_defs:
        loose.type_block(x, z, y, 0.27, 0.27, cell, ry=yaw)
    loose_node = dict(name="loose_type", mesh=loose,
                      translation=(-1.55, 0.0, 1.42))
    nodes.append(dict(name="type_blocks", mesh=tb, children=[loose_node]))

    # --- ink slab, ink pool, small brush; wide ink brush (animated) -----
    ink = Mesh("ink")
    ink.cylinder("stone", (1.95, 0.075, -1.18), 0.62, 0.55, 0.15, seg=28,
                 scale_xz=(1.25, 0.82))
    ink.cylinder("ink_pool", (1.86, 0.155, -1.18), 0.42, 0.42, 0.02, seg=28,
                 scale_xz=(1.25, 0.8))
    ink.cylinder("stone", (2.52, 0.10, -0.78), 0.17, 0.14, 0.20, seg=18)  # water pot
    ink.cylinder("ink_pool", (2.52, 0.205, -0.78), 0.125, 0.125, 0.015, seg=18)
    # small writing brush resting diagonally on the slab
    ink.cylinder("bamboo", (2.18, 0.24, -1.34), 0.035, 0.03, 0.78, seg=12,
                 r=(0.5, 0.0, 1.15))
    ink.cylinder("bristle", (1.90, 0.19, -1.16), 0.012, 0.045, 0.22, seg=12,
                 r=(0.5, 0.0, 1.15))
    ink.cylinder("gold", (1.99, 0.205, -1.22), 0.047, 0.047, 0.06, seg=12,
                 r=(0.5, 0.0, 1.15))

    brush = Mesh("ink_brush")   # local: bristle bar along x, handle up
    brush.box("bristle", (0, -0.13, 0), (1.92, 0.16, 0.20))
    brush.box("wood_d", (0, -0.015, 0), (2.02, 0.09, 0.27),
              uv_rect=(0, 0, 1.4, 0.3))
    for sx in (-0.88, 0.88):
        brush.cylinder("gold", (sx, 0.05, 0), 0.045, 0.045, 0.05, seg=12)
    brush.cylinder("bamboo", (0, 0.34, 0), 0.055, 0.045, 0.62, seg=14,
                   r=(0.28, 0, 0))
    brush.sphere("wood_d", (0, 0.68, -0.09), 0.085, seg=14, rings=10)
    brush_node = dict(name="ink_brush", mesh=brush,
                      translation=(1.95, 0.37, -1.18), rotation=(0, 0.55, 0))
    nodes.append(dict(name="ink", mesh=ink, children=[brush_node]))

    # --- curled printed sheet (paper) ------------------------------------
    paper = Mesh("paper")
    paper.curved_sheet("paper", 2.05, 1.44, curl=0.42)
    nodes.append(dict(name="paper", mesh=paper,
                      translation=(1.72, 0.045, 0.62), rotation=(0, -0.20, 0)))

    # --- finished printed page on a book stack ---------------------------
    page = Mesh("printed_page")
    page.curved_sheet("page", 1.46, 1.02, curl=0.10, lift_edge=-1)
    nodes.append(dict(name="printed_page", mesh=page,
                      translation=(0.52, 0.335, 1.28), rotation=(0, 0.14, 0)))

    # --- market props: book stack, upright books, sign, lantern ----------
    mp = Mesh("market_props")
    # stack under the printed page
    for i, (mat, dy, yaw) in enumerate([("book_b", 0.055, 0.05),
                                        ("book_a", 0.165, -0.04),
                                        ("book_c", 0.27, 0.10)]):
        mp.box("cream", (0.52, dy, 1.28), (1.52, 0.10, 1.06), r=(0, yaw, 0))
        mp.box(mat, (0.52, dy + 0.045, 1.28), (1.56, 0.025, 1.10), r=(0, yaw, 0))
        mp.box(mat, (0.52, dy - 0.045, 1.28), (1.56, 0.025, 1.10), r=(0, yaw, 0))
    # upright thread-bound books, back centre
    bx = 0.02
    for i, (mat, hgt, th) in enumerate([("book_a", 0.92, 0.13), ("book_d", 0.98, 0.11),
                                        ("cover", 1.02, 0.14), ("book_b", 0.90, 0.12),
                                        ("book_c", 0.96, 0.11), ("book_a", 0.88, 0.13)]):
        top = "cover" if mat == "cover" else mat
        mp.box(mat, (bx, hgt / 2, -1.62), (th, hgt, 0.68),
               top_mat=top, top_uv=(0, 0, 1, 1))
        bx += th + 0.025
    mp.box("wood_d", (0.42, 0.03, -1.62), (1.15, 0.06, 0.8))   # book stand
    # bookshop sign post, back-right corner
    mp.cylinder("wood_d", (3.02, 1.05, -1.72), 0.055, 0.045, 2.1, seg=12)
    mp.cylinder("wood_d", (2.72, 2.02, -1.72), 0.04, 0.04, 0.72, seg=10,
                r=(0, 0, math.pi / 2))
    mp.box("wood_d", (2.52, 1.42, -1.72), (0.46, 0.96, 0.06))
    mp.box("sign", (2.52, 1.42, -1.685), (0.42, 0.92, 0.015))
    mp.box("sign", (2.52, 1.42, -1.755), (0.42, 0.92, 0.015), r=(0, math.pi, 0))
    # red lantern hanging from the arm end
    mp.cylinder("bristle", (3.02, 1.92, -1.72), 0.012, 0.012, 0.2, seg=8)
    mp.sphere("red", (3.02, 1.62, -1.72), 0.21, seg=20, rings=14,
              scale=(1, 0.82, 1))
    mp.cylinder("gold", (3.02, 1.81, -1.72), 0.09, 0.09, 0.045, seg=14)
    mp.cylinder("gold", (3.02, 1.43, -1.72), 0.09, 0.09, 0.045, seg=14)
    mp.cylinder("red", (3.02, 1.30, -1.72), 0.02, 0.045, 0.22, seg=10)
    nodes.append(dict(name="market_props", mesh=mp))
    return nodes


# ---------------------------------------------------------------- GLB write
TEXTURES = {
    "atlas": tex_atlas, "clay": tex_clay, "wood": lambda: tex_wood(False),
    "wood_d": lambda: tex_wood(True), "iron": tex_iron, "mat": tex_mat,
    "paper": tex_paper, "page": tex_page, "sign": tex_sign,
    "cover": tex_book_cover,
}


def euler_to_quat(rx, ry, rz):
    qx = (math.sin(rx / 2), 0, 0, math.cos(rx / 2))
    qy = (0, math.sin(ry / 2), 0, math.cos(ry / 2))
    qz = (0, 0, math.sin(rz / 2), math.cos(rz / 2))

    def mul(a, b):
        ax, ay, az, aw = a; bx, by, bz, bw = b
        return (aw * bx + ax * bw + ay * bz - az * by,
                aw * by - ax * bz + ay * bw + az * bx,
                aw * bz + ax * by - ay * bx + az * bw,
                aw * bw - ax * bx - ay * by - az * bz)
    return list(mul(qy, mul(qx, qz)))


def write_glb(nodes, out_path):
    bin_parts, buffer_views, accessors = [], [], []
    bin_len = [0]

    def add_view(data, target=None):
        pad = (-bin_len[0]) % 4
        if pad:
            bin_parts.append(b"\x00" * pad); bin_len[0] += pad
        off = bin_len[0]
        bin_parts.append(data); bin_len[0] += len(data)
        bv = dict(buffer=0, byteOffset=off, byteLength=len(data))
        if target:
            bv["target"] = target
        buffer_views.append(bv)
        return len(buffer_views) - 1

    def add_accessor(data, comp_type, acc_type, count, minmax=None):
        bv = add_view(data, 34962 if acc_type != "SCALAR" else 34963)
        acc = dict(bufferView=bv, componentType=comp_type, count=count,
                   type=acc_type)
        if minmax:
            acc["min"], acc["max"] = minmax
        accessors.append(acc)
        return len(accessors) - 1

    # images / textures / materials
    images, textures, tex_index = [], [], {}
    for name, fn in TEXTURES.items():
        bv = add_view(fn())
        images.append(dict(bufferView=bv, mimeType="image/jpeg", name=name))
        textures.append(dict(source=len(images) - 1, sampler=0, name=name))
        tex_index[name] = len(textures) - 1

    materials, mat_index = [], {}
    for name, (tex, color, metal, rough, double, emissive) in MATERIALS.items():
        pbr = dict(baseColorFactor=list(color), metallicFactor=metal,
                   roughnessFactor=rough)
        if tex:
            pbr["baseColorTexture"] = dict(index=tex_index[tex])
        m = dict(name=name, pbrMetallicRoughness=pbr)
        if double:
            m["doubleSided"] = True
        if emissive:
            m["emissiveFactor"] = list(emissive)
        mat_index[name] = len(materials)
        materials.append(m)

    meshes = []

    def add_mesh(mesh):
        prims = []
        for mat_name, p in mesh.prims.items():
            pos = np.array(p["pos"], np.float32)
            nrm = np.array(p["nrm"], np.float32)
            uv = np.array(p["uv"], np.float32)
            # uint16 indices where possible: no OES_element_index_uint needed
            idx32 = np.array(p["idx"], np.uint32)
            idx = idx32.astype(np.uint16) if idx32.max(initial=0) < 65536 \
                else idx32
            pa = pos.reshape(-1, 3)
            prims.append(dict(
                attributes=dict(
                    POSITION=add_accessor(pos.tobytes(), 5126, "VEC3", len(pa),
                                          (pa.min(0).tolist(), pa.max(0).tolist())),
                    NORMAL=add_accessor(nrm.tobytes(), 5126, "VEC3", len(pa)),
                    TEXCOORD_0=add_accessor(uv.tobytes(), 5126, "VEC2", len(pa))),
                indices=add_accessor(idx.tobytes(),
                                     5123 if idx.dtype == np.uint16 else 5125,
                                     "SCALAR", len(idx)),
                material=mat_index[mat_name]))
        meshes.append(dict(name=mesh.name, primitives=prims))
        return len(meshes) - 1

    gltf_nodes = []

    def add_node(node):
        idx = len(gltf_nodes)
        gltf_nodes.append(None)          # reserve for child indices
        gn = dict(name=node["name"])
        if node.get("mesh") is not None:
            gn["mesh"] = add_mesh(node["mesh"])
        if node.get("translation"):
            gn["translation"] = list(node["translation"])
        if node.get("rotation"):
            gn["rotation"] = euler_to_quat(*node["rotation"])
        if node.get("children"):
            gn["children"] = [add_node(c) for c in node["children"]]
        gltf_nodes[idx] = gn
        return idx

    roots = [add_node(n) for n in nodes]
    gltf = dict(
        asset=dict(version="2.0",
                   generator="make_huozi.py (procedural, lesson14 活字印刷)"),
        scene=0,
        scenes=[dict(name="huozi", nodes=roots)],
        nodes=gltf_nodes, meshes=meshes, materials=materials,
        textures=textures, images=images,
        samplers=[dict(magFilter=9729, minFilter=9987, wrapS=10497,
                       wrapT=10497)],
        bufferViews=buffer_views, accessors=accessors,
        buffers=[dict(byteLength=bin_len[0])],
    )
    json_bytes = json.dumps(gltf, ensure_ascii=False).encode("utf-8")
    json_bytes += b" " * ((-len(json_bytes)) % 4)
    bin_bytes = b"".join(bin_parts)
    bin_bytes += b"\x00" * ((-len(bin_bytes)) % 4)
    total = 12 + 8 + len(json_bytes) + 8 + len(bin_bytes)
    with open(out_path, "wb") as fh:
        fh.write(struct.pack("<III", 0x46546C67, 2, total))
        fh.write(struct.pack("<II", len(json_bytes), 0x4E4F534A))
        fh.write(json_bytes)
        fh.write(struct.pack("<II", len(bin_bytes), 0x004E4942))
        fh.write(bin_bytes)
    return total, gltf


def main():
    out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    size, gltf = write_glb(build_scene(), out)
    tris = sum(gltf["accessors"][p["indices"]]["count"] // 3
               for m in gltf["meshes"] for p in m["primitives"])
    print(f"{out}\n  {size} bytes ({size/1024:.0f} KiB), "
          f"{len(gltf['nodes'])} nodes, {len(gltf['meshes'])} meshes, "
          f"{tris} triangles, {len(gltf['images'])} embedded textures")
    print("  nodes:", ", ".join(n["name"] for n in gltf["nodes"]))


if __name__ == "__main__":
    main()
