# -*- coding: utf-8 -*-
"""赵州桥真 3D 模型生成器：纯 Python 程序化几何 -> assets/models/zhaozhou.glb

可复现：python3 tools/make_zhaozhou.py（无第三方依赖）
坐标：glTF Y-up，单位米。X 沿桥长，Z 沿桥宽，水面 y=0。
史实尺寸：隋李春约 605 年；净跨 37.02m、矢高 7.23m、全长 64.40m、桥宽约 9m、
敞肩小拱 4 个（每肩 2 个）、主拱 28 道拱券并列。
近似示意（页面须注明）：拱券厚度 1.0m、小拱跨径/位置、栏板望柱形制、桥台轮廓。
节点：main_arch / small_arches（含拱肩墙）/ abutments / deck_railing / river_banks
"""
import json, math, os, random, struct, zlib

# ---------------- 史实与近似参数 ----------------
SPAN = 37.02            # 主拱净跨
RISE = 7.23             # 主拱矢高
TOTAL_LEN = 64.40       # 桥全长
WIDTH = 9.0             # 桥宽（约）
ARCH_T = 1.0            # 拱券厚度（近似）
RIBS = 28               # 28 道拱券并列
SPRING_Y = 2.2          # 拱脚（起拱线）高出水面（近似）
DECK_W = 9.3
SPANDREL_W = 8.8
DECK_CROWN_Y = 11.3     # 桥面顶拱顶高
DECK_END_Y = 7.4        # 桥面顶端部高
DECK_T = 0.4            # 桥面 slab 厚

R_IN = ((SPAN / 2) ** 2 + RISE ** 2) / (2 * RISE)   # 主拱内弧半径 ≈27.30
CY = SPRING_Y + RISE - R_IN                          # 主拱圆心 y
THETA_S = math.asin((SPAN / 2) / R_IN)               # 半中心角

def deck_top(x):
    k = (DECK_CROWN_Y - DECK_END_Y) / (TOTAL_LEN / 2) ** 2
    return DECK_CROWN_Y - k * x * x

def deck_under(x):
    return deck_top(x) - DECK_T

def extrados_y(x):
    """主拱外弧 y（|x| 小于外弧半跨时有效）"""
    r = R_IN + ARCH_T
    return CY + math.sqrt(max(r * r - x * x, 0.0))

# 小拱：(中心 x, 跨径, 起拱 y, 券厚) —— 跨径/位置近似，内侧大、外侧小
SMALL = [(11.8, 3.8, 7.88, 0.45), (16.6, 2.9, 7.86, 0.40)]

def small_ring_top(x):
    """x 落在某小拱跨内时返回其外弧 y，否则 None"""
    for cx0, sp, sy, t in SMALL:
        for cx in (cx0, -cx0):
            dx = x - cx
            if abs(dx) <= sp / 2:
                r = sp / 2 + t
                return sy + math.sqrt(max(r * r - dx * dx, 0.0))
    return None

# ---------------- 几何累积器 ----------------
class Mesh:
    def __init__(self, name, material):
        self.name, self.material = name, material
        self.pos, self.nor, self.uv, self.col, self.idx = [], [], [], [], []

    def _vert(self, p, n, color):
        self.pos += p
        self.nor += n
        # UV 按法线主轴取世界坐标投影，贴图块 4m x 2m（丁顺砌石纹）
        ax = max(range(3), key=lambda i: abs(n[i]))
        if ax == 2:
            self.uv += [p[0] / 4.0, p[1] / 2.0]
        elif ax == 0:
            self.uv += [p[2] / 4.0, p[1] / 2.0]
        else:
            self.uv += [p[0] / 4.0, p[2] / 2.0]
        self.col += [max(0, min(255, round(c * 255))) for c in color] + [255]
        return len(self.pos) // 3 - 1

    def quad(self, a, b, c, d, color):
        """四边形 a-b-c-d（逆时针看向外侧），平面着色"""
        u = [b[i] - a[i] for i in range(3)]
        v = [d[i] - a[i] for i in range(3)]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2],
             u[0] * v[1] - u[1] * v[0]]
        ln = math.sqrt(sum(t * t for t in n)) or 1.0
        n = [t / ln for t in n]
        ia, ib, ic, idd = (self._vert(p, n, color) for p in (a, b, c, d))
        self.idx += [ia, ib, ic, ia, ic, idd]

    def tri(self, a, b, c, color):
        u = [b[i] - a[i] for i in range(3)]
        v = [c[i] - a[i] for i in range(3)]
        n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2],
             u[0] * v[1] - u[1] * v[0]]
        ln = math.sqrt(sum(t * t for t in n)) or 1.0
        n = [t / ln for t in n]
        self.idx += [self._vert(p, n, color) for p in (a, b, c)]

    def hexa(self, c, color):
        """8 角六面体。角序：0..3 为 z- 面 (x0y0,x1y0,x1y1,x0y1)，4..7 为 z+ 面同序。
        要求 (x,y,z) 局部坐标右手系。color 可为单色或 6 面色列表
        [z-, z+, y-, y+, x-, x+]。"""
        cols = color if isinstance(color, list) else [color] * 6
        f = [((0, 3, 2, 1), cols[0]), ((4, 5, 6, 7), cols[1]),
             ((0, 1, 5, 4), cols[2]), ((3, 7, 6, 2), cols[3]),
             ((0, 4, 7, 3), cols[4]), ((1, 2, 6, 5), cols[5])]
        for (i, j, k, l), col in f:
            self.quad(c[i], c[j], c[k], c[l], col)

    def box(self, x0, x1, y0, y1, z0, z1, color):
        self.hexa([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
                   (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], color)

def signed_area(poly):
    return 0.5 * sum(poly[i][0] * poly[(i + 1) % len(poly)][1]
                     - poly[(i + 1) % len(poly)][0] * poly[i][1]
                     for i in range(len(poly)))

def ear_clip(poly):
    """简单多边形（CCW）耳切三角化，返回下标三元组"""
    idx = list(range(len(poly)))
    tris = []
    def cross(a, b, c):
        return ((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))
    def inside(p, a, b, c):
        return cross(a, b, p) > 1e-9 and cross(b, c, p) > 1e-9 and cross(c, a, p) > 1e-9
    guard = 0
    while len(idx) > 3:
        guard += 1
        assert guard < 100000, "ear_clip stuck"
        done = False
        for k in range(len(idx)):
            i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
            a, b, c = poly[i0], poly[i1], poly[i2]
            if cross(a, b, c) <= 1e-9:
                continue
            if any(inside(poly[j], a, b, c) for j in idx if j not in (i0, i1, i2)):
                continue
            tris.append((i0, i1, i2))
            del idx[k]
            done = True
            break
        if not done:  # 共线点兜底：删一个凸点
            for k in range(len(idx)):
                i0, i1, i2 = idx[k - 1], idx[k], idx[(k + 1) % len(idx)]
                if cross(poly[i0], poly[i1], poly[i2]) > -1e-9:
                    tris.append((i0, i1, i2)); del idx[k]; break
    tris.append(tuple(idx))
    return tris

def extrude_profile(mesh, poly, z0, z1, color_cap, color_side):
    """XY 剖面沿 Z 拉伸。color_side 可为 callable(edge_i, p0, p1)->color"""
    if signed_area(poly) < 0:
        poly = poly[::-1]
    for i, j, k in ear_clip(poly):
        mesh.tri((poly[i][0], poly[i][1], z1), (poly[j][0], poly[j][1], z1),
                 (poly[k][0], poly[k][1], z1), color_cap)
        mesh.tri((poly[i][0], poly[i][1], z0), (poly[k][0], poly[k][1], z0),
                 (poly[j][0], poly[j][1], z0), color_cap)
    n = len(poly)
    for i in range(n):
        p, q = poly[i], poly[(i + 1) % n]
        col = color_side(i, p, q) if callable(color_side) else color_side
        mesh.quad((p[0], p[1], z0), (q[0], q[1], z0),
                  (q[0], q[1], z1), (p[0], p[1], z1), col)

# ---------------- 石材贴图（程序化丁顺砌） ----------------
def stone_png(w=2048, h=1024):
    """贴图块代表 4m x 2m：5 层石、层高 0.4m、石长 1.0m 错缝"""
    rng = random.Random(605)
    rows, row_h = 5, h // 5
    block_w = w // 4
    tints = {}
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        r = min(y // row_h, rows - 1)
        off = (block_w // 2) if r % 2 else 0
        for x in range(w):
            bx = ((x + off) % w) // block_w
            key = (r, bx)
            if key not in tints:
                tints[key] = 0.88 + rng.random() * 0.20
            joint = (y % row_h < 10) or ((x + off) % block_w < 10)
            t = tints[key] * (0.94 + ((x//6)*7+(y//6)*13) % 10 * 0.012)
            if joint:
                rgb = (96, 88, 74)
            else:
                rgb = (int(186 * t), int(172 * t), int(146 * t))
            raw += bytes(min(255, c) for c in rgb)
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))

# ---------------- 各部件 ----------------
rng = random.Random(37)
def stone_tint(base=1.0):
    t = base * (0.92 + rng.random() * 0.14)
    return (t, t * (0.98 + rng.random() * 0.03), t * (0.94 + rng.random() * 0.04))

def build_main_arch():
    m = Mesh("main_arch", 0)
    gap = (WIDTH - RIBS * 0.30) / (RIBS - 1)
    segs = 40
    for rib in range(RIBS):
        z0 = -WIDTH / 2 + rib * (0.30 + gap)
        z1 = z0 + 0.30
        for s in range(segs):
            a0 = -THETA_S + 2 * THETA_S * s / segs
            a1 = -THETA_S + 2 * THETA_S * (s + 1) / segs
            da = (a1 - a0) * 0.012          # 券石间灰缝
            a0, a1 = a0 + da, a1 - da
            def P(a, r, z):
                return (r * math.sin(a), CY + r * math.cos(a), z)
            c = [P(a0, R_IN, z0), P(a1, R_IN, z0), P(a1, R_IN + ARCH_T, z0),
                 P(a0, R_IN + ARCH_T, z0),
                 P(a0, R_IN, z1), P(a1, R_IN, z1), P(a1, R_IN + ARCH_T, z1),
                 P(a0, R_IN + ARCH_T, z1)]
            m.hexa(c, stone_tint(0.99))
    return m

def build_small_arches():
    """拱肩墙（竖向条带拼合，小拱处墙底抬升至小拱外弧 -> 真开孔）+ 4 道小拱券"""
    m = Mesh("small_arches", 0)
    x_lo, x_hi, dx = -19.6, 19.6, 0.2
    def bottom(x):
        b = extrados_y(x) + 0.01
        top = small_ring_top(x)
        if top is not None:
            b = max(b, top)
        return b
    x = x_lo
    while x < x_hi - 1e-6:
        x1 = min(x + dx, x_hi)
        c = [(x, bottom(x), -SPANDREL_W / 2), (x1, bottom(x1), -SPANDREL_W / 2),
             (x1, deck_under(x1), -SPANDREL_W / 2), (x, deck_under(x), -SPANDREL_W / 2),
             (x, bottom(x), SPANDREL_W / 2), (x1, bottom(x1), SPANDREL_W / 2),
             (x1, deck_under(x1), SPANDREL_W / 2), (x, deck_under(x), SPANDREL_W / 2)]
        m.hexa(c, stone_tint(0.97))
        x = x1
    # 小拱券环（券石分段，内弧即洞口顶）
    for cx0, sp, sy, t in SMALL:
        for cx in (cx0, -cx0):
            r_in = sp / 2
            segs = 22
            for s in range(segs):
                a0 = -math.pi / 2 + math.pi * s / segs
                a1 = -math.pi / 2 + math.pi * (s + 1) / segs
                da = (a1 - a0) * 0.015
                a0, a1 = a0 + da, a1 - da
                def P(a, r, z, cx=cx, sy=sy):
                    return (cx + r * math.sin(a), sy + r * math.cos(a), z)
                z0, z1 = -SPANDREL_W / 2 - 0.06, SPANDREL_W / 2 + 0.06  # 券环微凸出墙面，避免共面
                c = [P(a0, r_in, z0), P(a1, r_in, z0), P(a1, r_in + t, z0),
                     P(a0, r_in + t, z0), P(a0, r_in, z1), P(a1, r_in, z1),
                     P(a1, r_in + t, z1), P(a0, r_in + t, z1)]
                m.hexa(c, stone_tint(1.02))
    return m

def build_abutments():
    m = Mesh("abutments", 0)
    for sgn in (1, -1):
        poly = [(sgn * 20.5, -1.0), (sgn * 18.6, 3.5), (sgn * 18.45, 6.0),
                (sgn * 18.4, deck_under(18.4))]
        xs = [18.4 + (TOTAL_LEN / 2 - 18.4) * i / 14 for i in range(1, 15)]
        poly += [(sgn * x, deck_under(x)) for x in xs]
        poly += [(sgn * TOTAL_LEN / 2, -1.0)]
        extrude_profile(m, poly, -4.53, 4.53, stone_tint(0.95), stone_tint(0.93))
        # 引道坡（桥端接岸）
        x0, x1 = TOTAL_LEN / 2, TOTAL_LEN / 2 + 2.6
        c = [(sgn * x0, -0.5, -DECK_W / 2), (sgn * x1, -0.5, -DECK_W / 2),
             (sgn * x1, DECK_END_Y - 0.45, -DECK_W / 2), (sgn * x0, DECK_END_Y, -DECK_W / 2),
             (sgn * x0, -0.5, DECK_W / 2), (sgn * x1, -0.5, DECK_W / 2),
             (sgn * x1, DECK_END_Y - 0.45, DECK_W / 2), (sgn * x0, DECK_END_Y, DECK_W / 2)]
        if sgn < 0:
            c = [c[1], c[0], c[3], c[2], c[5], c[4], c[7], c[6]]
        m.hexa(c, stone_tint(0.9))
        # 翼墙（平面斜展，示意）
        for zs in (1, -1):
            ax, az = sgn * 23.0, zs * 4.5
            bx, bz = sgn * 33.5, zs * 9.5
            dx, dz = bx - ax, bz - az
            ln = math.hypot(dx, dz)
            nx, nz = -dz / ln * 0.4, dx / ln * 0.4
            def W(px, pz, y, s):
                return (px + s * nx, y, pz + s * nz)
            c = [W(ax, az, -0.6, -1), W(bx, bz, -0.6, -1), W(bx, bz, 6.1, -1),
                 W(ax, az, 7.6, -1), W(ax, az, -0.6, 1), W(bx, bz, -0.6, 1),
                 W(bx, bz, 6.1, 1), W(ax, az, 7.6, 1)]
            # 局部 x 沿墙长、z 沿墙厚：保证右手系
            if (dx * nz - dz * nx) * 1 < 0:
                pass
            m.hexa(c, stone_tint(0.92))
    return m

def build_deck_railing():
    m = Mesh("deck_railing", 0)
    n = 48
    xs = [-TOTAL_LEN / 2 + TOTAL_LEN * i / n for i in range(n + 1)]
    poly = [(x, deck_top(x)) for x in xs] + [(x, deck_under(x)) for x in xs[::-1]]
    road = (0.82, 0.78, 0.70)
    def side_col(i, p, q):
        return road if i < n else stone_tint(0.9)   # 前 n 条边为桥面顶
    extrude_profile(m, poly, -DECK_W / 2, DECK_W / 2, stone_tint(0.96), side_col)
    # 栏板望柱（形制示意）：望柱 + 柱头 + 栏板
    posts = []
    x = -TOTAL_LEN / 2 + 0.6
    while x <= TOTAL_LEN / 2 - 0.5:
        posts.append(x)
        x += 2.24
    for zs in (1, -1):
        zc = zs * (DECK_W / 2 - 0.38)
        for px in posts:
            y = deck_top(px)
            m.box(px - 0.14, px + 0.14, y, y + 1.02, zc - 0.14, zc + 0.14,
                  stone_tint(1.03))
            m.box(px - 0.21, px + 0.21, y + 1.02, y + 1.16, zc - 0.21, zc + 0.21,
                  stone_tint(1.05))
        for a, b in zip(posts, posts[1:]):
            ya, yb = deck_top(a), deck_top(b)
            c = [(a + 0.14, ya + 0.16, zc - 0.07), (b - 0.14, yb + 0.16, zc - 0.07),
                 (b - 0.14, yb + 0.74, zc - 0.07), (a + 0.14, ya + 0.74, zc - 0.07),
                 (a + 0.14, ya + 0.16, zc + 0.07), (b - 0.14, yb + 0.16, zc + 0.07),
                 (b - 0.14, yb + 0.74, zc + 0.07), (a + 0.14, ya + 0.74, zc + 0.07)]
            m.hexa(c, stone_tint(1.0))
            # 扶手压顶
            c2 = [(a, ya + 0.74, zc - 0.13), (b, yb + 0.74, zc - 0.13),
                  (b, yb + 0.86, zc - 0.13), (a, ya + 0.86, zc - 0.13),
                  (a, ya + 0.74, zc + 0.13), (b, yb + 0.74, zc + 0.13),
                  (b, yb + 0.86, zc + 0.13), (a, ya + 0.86, zc + 0.13)]
            m.hexa(c2, stone_tint(1.04))
    return m

def build_river_banks():
    meshes = []
    water = Mesh("river_banks", 1)
    water.box(-20.5, 20.5, -0.08, 0.0, -60, 60, (0.90, 0.97, 1.0))
    meshes.append(water)
    ground = Mesh("river_banks", 2)
    for sgn in (1, -1):
        poly = [(sgn * 19.5, -1.2), (sgn * 20.5, 0.15), (sgn * 26, 3.4),
                (sgn * 30, 6.1), (sgn * 34, 6.85), (sgn * 72, 7.15),
                (sgn * 72, -1.2)]
        extrude_profile(ground, poly, -60, 60, (0.38, 0.46, 0.28),
                        (0.42, 0.52, 0.30))
    meshes.append(ground)
    return meshes

# ---------------- GLB 写出 ----------------
def write_glb(meshes, png, path):
    """meshes: [(node_name, label_zh, [Mesh,...]), ...]"""
    bin_parts, views, accessors = [], [], []
    offset = [0]
    def add_view(data, target=None):
        pad = (4 - len(data) % 4) % 4
        views.append({"buffer": 0, "byteOffset": offset[0],
                      "byteLength": len(data), **({"target": target} if target else {})})
        bin_parts.append(data + b"\x00" * pad)
        offset[0] += len(data) + pad
        return len(views) - 1
    def add_accessor(view, ctype, count, typ, minmax=None):
        a = {"bufferView": view, "componentType": ctype, "count": count, "type": typ}
        if minmax:
            a["min"], a["max"] = minmax
        accessors.append(a)
        return len(accessors) - 1

    gltf_meshes, nodes = [], []
    for name, label, prims in meshes:
        prim_defs = []
        for m in prims:
            nv = len(m.pos) // 3
            assert nv < 65536, (name, nv)
            pos_b = struct.pack("<%df" % len(m.pos), *m.pos)
            mins = [min(m.pos[i::3]) for i in range(3)]
            maxs = [max(m.pos[i::3]) for i in range(3)]
            attrs = {
                "POSITION": add_accessor(add_view(pos_b, 34962), 5126, nv, "VEC3",
                                         (mins, maxs)),
                "NORMAL": add_accessor(add_view(
                    struct.pack("<%df" % len(m.nor), *m.nor), 34962), 5126, nv, "VEC3"),
                "TEXCOORD_0": add_accessor(add_view(
                    struct.pack("<%df" % len(m.uv), *m.uv), 34962), 5126, nv, "VEC2"),
                "COLOR_0": add_accessor(add_view(bytes(m.col), 34962), 5121, nv, "VEC4"),
            }
            attrs["COLOR_0"] and accessors[attrs["COLOR_0"]].update(normalized=True)
            idx_acc = add_accessor(add_view(
                struct.pack("<%dH" % len(m.idx), *m.idx), 34963),
                5123, len(m.idx), "SCALAR")
            prim_defs.append({"attributes": attrs, "indices": idx_acc,
                              "material": m.material})
        gltf_meshes.append({"name": name, "primitives": prim_defs})
        nodes.append({"name": name, "mesh": len(gltf_meshes) - 1,
                      "extras": {"label_zh": label}})

    img_view = add_view(png)
    gltf = {
        "asset": {"version": "2.0",
                  "generator": "make_zhaozhou.py (procedural, meters)",
                  "extras": {"title": "赵州桥（隋·李春，约605年）",
                             "span_m": SPAN, "rise_m": RISE,
                             "total_len_m": TOTAL_LEN, "width_m": WIDTH,
                             "ribs": RIBS, "small_arches": 4}},
        "scene": 0,
        "scenes": [{"name": "zhaozhou", "nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": gltf_meshes,
        "materials": [
            {"name": "stone", "pbrMetallicRoughness": {
                "baseColorFactor": [1, 1, 1, 1], "baseColorTexture": {"index": 0},
                "metallicFactor": 0.0, "roughnessFactor": 0.92}},
            {"name": "water", "alphaMode": "BLEND", "pbrMetallicRoughness": {
                "baseColorFactor": [0.42, 0.66, 0.71, 0.90],
                "metallicFactor": 0.0, "roughnessFactor": 0.25}},
            {"name": "ground", "pbrMetallicRoughness": {
                "baseColorFactor": [1, 1, 1, 1],
                "metallicFactor": 0.0, "roughnessFactor": 1.0}},
        ],
        "textures": [{"source": 0, "sampler": 0}],
        "images": [{"bufferView": img_view, "mimeType": "image/png",
                    "name": "ashlar_stone"}],
        "samplers": [{"wrapS": 10497, "wrapT": 10497,
                      "magFilter": 9729, "minFilter": 9987}],
        "bufferViews": views,
        "accessors": accessors,
        "buffers": [{"byteLength": offset[0]}],
    }
    js = json.dumps(gltf, ensure_ascii=False, separators=(",", ":")).encode()
    js += b" " * ((4 - len(js) % 4) % 4)
    bin_data = b"".join(bin_parts)
    total = 12 + 8 + len(js) + 8 + len(bin_data)
    with open(path, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, total))
        f.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
        f.write(struct.pack("<II", len(bin_data), 0x004E4942) + bin_data)
    return total

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.normpath(os.path.join(here, "..", "assets", "models",
                                        "zhaozhou.glb"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    parts = [("main_arch", "主拱", [build_main_arch()]),
             ("small_arches", "敞肩小拱", [build_small_arches()]),
             ("abutments", "桥台", [build_abutments()]),
             ("deck_railing", "桥面栏板望柱", [build_deck_railing()]),
             ("river_banks", "河道与两岸", build_river_banks())]
    size = write_glb(parts, stone_png(), out)
    for name, label, prims in parts:
        tris = sum(len(m.idx) // 3 for m in prims)
        verts = sum(len(m.pos) // 3 for m in prims)
        print(f"{name:14s} {label}  tris={tris} verts={verts}")
    print(f"R_in={R_IN:.3f} center_y={CY:.3f} crown_intrados={CY + R_IN:.2f} "
          f"spring_y={SPRING_Y}")
    print(f"{out}  {size} bytes ({size / 1048576:.2f} MiB)")

if __name__ == "__main__":
    main()
