# -*- coding: utf-8 -*-
"""第 4 章：分层设色地形模型（等高线台阶式，含海平面与等高线）。"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib
from mathutils import Vector

lib.reset()

COLS = [(0.10, 0.42, 0.62), (0.13, 0.44, 0.22), (0.30, 0.54, 0.18),
        (0.56, 0.62, 0.16), (0.82, 0.66, 0.16), (0.72, 0.42, 0.14),
        (0.55, 0.30, 0.19), (0.86, 0.84, 0.80)]
MATS = [lib.mat(f'band{i}', c, 0.75) for i, c in enumerate(COLS)]
M_WATER = lib.mat('water', (0.28, 0.55, 0.78), 0.15, alpha=0.55)
M_LINE = lib.mat('cli', (0.20, 0.22, 0.24), 0.8)

W = 2.5
N = 74
BANDS = 7
hmax = 0.95


def hfield(x, y):
    """两个山包 + 一条河谷，范围 0..1。"""
    def gauss(cx, cy, s):
        return math.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s)))
    h = 0.92 * gauss(-0.35, 0.25, 0.62) + 0.70 * gauss(0.55, -0.30, 0.52)
    h -= 0.30 * math.exp(-((x - 0.05) ** 2) / (2 * 0.09 ** 2))
    return max(0.0, min(1.0, h))


# 台阶式地形：每个高度带一块平板，逐层缩小，形成等高线地貌
step = W / N
for b in range(BANDS):
    lo = b / BANDS
    hi = (b + 1) / BANDS
    verts, faces = [], []
    idx = {}
    for i in range(N + 1):
        for j in range(N + 1):
            x = -W / 2 + i * step
            y = -W / 2 + j * step
            if hfield(x, y) >= lo:
                idx[(i, j)] = len(verts)
                verts.append((x, y, lo * hmax))
    for i in range(N):
        for j in range(N):
            if all((i + a, j + c) in idx for a, c in ((0, 0), (1, 0), (1, 1), (0, 1))):
                faces.append((idx[(i, j)], idx[(i + 1, j)], idx[(i + 1, j + 1)], idx[(i, j + 1)]))
    me = bpy.data.meshes.new(f'band{b}')
    me.from_pydata(verts, [], faces)
    ob = bpy.data.objects.new(f'band{b}', me)
    bpy.context.collection.objects.link(ob)
    lib.shade(ob, MATS[b])
    sol = ob.modifiers.new('sol', 'SOLIDIFY')
    sol.thickness = hi * hmax - lo * hmax + 0.001

# 海平面（半透明）
bpy.ops.mesh.primitive_plane_add(size=W + 0.05, location=(0, 0, 0.002))
sea = bpy.context.active_object
lib.shade(sea, M_WATER)

lib.normalize(2.6, z_center=False)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'terrain.glb'))
lib.export(OUT)
lib.render(os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots', 'terrain.png')),
           cam_loc=(2.3, -3.3, 2.2), target=(0, 0, 0.05), lens=52)