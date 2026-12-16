# -*- coding: utf-8 -*-
"""第 2 章分子模型（重新建模）：水分子（左）+ 氯化钠晶体（右），双表示模式。

同一 GLB 内含两组节点，课件查看器可切换：
  mode_ballstick  球棍模型：水分子键角 104.5°、双色键、键角弧线；
                  NaCl 3×3×3 交替排列，中心 Na⁺ 与 6 个 Cl⁻ 的配位键
                  高亮（八面体配位），晶胞框线。
  mode_spacefill  比例（堆积）模型：水分子按范德华半径比例相切；
                  NaCl 4×4×4 离子相切堆积，Na⁺/Cl⁻ 个数相等（1∶1），
                  离子半径比取真实值 Na⁺ 102 pm ∶ Cl⁻ 181 pm ≈ 0.56。

颜色与课件图例一致：O #D9332E / H #EDEDE6 / Na #7461B8 / Cl #4CA96B。
节点按部位命名（水分子-氧原子、氯化钠-钠离子…），供图例联动。
"""
import bpy
import math
import os
import sys

from mathutils import Vector

sys.path.insert(0, os.path.dirname(__file__))
import lib

lib.reset()


def srgb(c):
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92
                 for x in c)


def hexcol(h):
    return srgb(tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)))


# 光泽塑料/玻璃球质感：低粗糙度，查看器只读 baseColor/roughness/metallic
M_O = lib.mat('氧原子', hexcol('D9332E'), 0.24)
M_H = lib.mat('氢原子', hexcol('EDEDE6'), 0.30)
M_NA = lib.mat('钠离子', hexcol('7461B8'), 0.26)
M_CL = lib.mat('氯离子', hexcol('4CA96B'), 0.26)
M_BOND_O = lib.mat('键-氧端', hexcol('B02A24'), 0.35)
M_BOND_H = lib.mat('键-氢端', hexcol('C9C9BE'), 0.35)
M_LINK = lib.mat('离子间作用', hexcol('9AA7B4'), 0.45, metal=0.15)
M_COORD = lib.mat('配位高亮', hexcol('E8A33D'), 0.30, emit=hexcol('E8A33D'))
M_CELL = lib.mat('晶胞框', hexcol('7C8DA0'), 0.5, metal=0.2)
M_ARC = lib.mat('键角弧', hexcol('5B7A8C'), 0.45)
M_HALO = lib.mat('中心离子光晕', hexcol('F2C063'), 0.4, alpha=0.22)


def group(name, parent=None):
    e = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(e)
    if parent:
        e.parent = parent
    return e


def adopt(obj, parent):
    bpy.context.view_layer.update()
    obj.parent = parent
    obj.matrix_parent_inverse = parent.matrix_world.inverted()
    return obj


def ball(name, r, loc, m, parent, seg=36, ring=22):
    o = lib.sphere(name, r, loc=loc, m=m, seg=seg, ring=ring)
    for p in o.data.polygons:
        p.use_smooth = True
    return adopt(o, parent)


def rod(name, a, b, r, m, parent, verts=18):
    a, b = Vector(a), Vector(b)
    d = b - a
    o = lib.cyl(name, r, d.length, m=m, verts=verts)
    o.location = (a + b) / 2
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    for p in o.data.polygons:
        p.use_smooth = True
    return adopt(o, parent)


BS = group('mode_ballstick')
SF = group('mode_spacefill')

WATER_X = -1.02
SALT_X = 1.02
ANG = math.radians(104.5 / 2)          # H–O–H 键角 104.5°

# ================= 球棍模式 =================
g = group('水分子', BS)
O = Vector((WATER_X, 0, -0.06))
L = 0.64                               # O–H 键长（示意比例）
H1 = O + Vector((math.sin(ANG) * L, 0, math.cos(ANG) * L))
H2 = O + Vector((-math.sin(ANG) * L, 0, math.cos(ANG) * L))
for h, nm in ((H1, '水分子-氢原子1'), (H2, '水分子-氢原子2')):
    mid = O.lerp(h, 0.52)              # 双色键：氧端红、氢端浅灰
    rod('水分子-化学键', O, mid, 0.072, M_BOND_O, g)
    rod('水分子-化学键', mid, h, 0.072, M_BOND_H, g)
ball('水分子-氧原子', 0.345, O, M_O, g, seg=40, ring=26)
ball('水分子-氢原子1', 0.205, H1, M_H, g, seg=36, ring=22)
ball('水分子-氢原子2', 0.205, H2, M_H, g, seg=36, ring=22)
# 键角弧线（104.5°，位于分子平面内、氧原子上方）
arc_r = 0.50
prev = None
for k in range(25):
    a = -ANG + 2 * ANG * k / 24
    p = O + Vector((math.sin(a) * arc_r, 0, math.cos(a) * arc_r))
    if prev is not None:
        rod('水分子-键角弧', prev, p, 0.011, M_ARC, g, verts=8)
    prev = p

g = group('氯化钠晶体', BS)
STEP = 0.42
pos = {}
for i in range(3):
    for j in range(3):
        for k in range(3):
            p = Vector((SALT_X + (i - 1) * STEP, (j - 1) * STEP, (k - 1) * STEP))
            na = (i + j + k) % 2 == 1          # 中心为 Na⁺
            pos[(i, j, k)] = (p, na)
# 离子间连线（最近邻），中心 Na⁺ 的 6 条配位键高亮
for (i, j, k), (p, na) in pos.items():
    for di, dj, dk in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        q = (i + di, j + dj, k + dk)
        if q in pos:
            centre = (1, 1, 1) in ((i, j, k), q)
            rod('氯化钠-配位键' if centre else '氯化钠-离子连线',
                p, pos[q][0], 0.030 if centre else 0.016,
                M_COORD if centre else M_LINK, g, verts=12)
for (i, j, k), (p, na) in pos.items():
    ball(f'氯化钠-{"钠离子" if na else "氯离子"}{i}{j}{k}',
         0.128 if na else 0.192, p, M_NA if na else M_CL, g, seg=24, ring=16)
ball('氯化钠-中心钠离子光晕', 0.205, pos[(1, 1, 1)][0], M_HALO, g, seg=28, ring=18)
# 晶胞框线（穿过外层离子中心）
c = STEP
corners = [Vector((SALT_X + sx * c, sy * c, sz * c))
           for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
for a in corners:
    for b in corners:
        if a < b and sum(abs(a[t] - b[t]) > 1e-6 for t in range(3)) == 1:
            rod('氯化钠-晶胞框', a, b, 0.009, M_CELL, g, verts=8)

# ================= 比例（堆积）模式 =================
g = group('水分子-比例', SF)
# 范德华半径 O 152 pm / H 120 pm；O–H 96 pm，键长略放大以便辨认氢帽
O2 = Vector((WATER_X, 0, -0.10))
L2 = 0.40
ball('水分子-氧原子', 0.47, O2, M_O, g, seg=40, ring=26)
for s, nm in ((1, '水分子-氢原子1'), (-1, '水分子-氢原子2')):
    h = O2 + Vector((s * math.sin(ANG) * L2, 0, math.cos(ANG) * L2))
    ball(nm, 0.37, h, M_H, g, seg=34, ring=22)

g = group('氯化钠晶体-堆积', SF)
R_CL, R_NA = 0.212, 0.212 * 102 / 181     # 真实离子半径比 0.56
STEP2 = R_CL + R_NA                        # 相邻离子相切
for i in range(4):
    for j in range(4):
        for k in range(4):
            p = (SALT_X + (i - 1.5) * STEP2, (j - 1.5) * STEP2, (k - 1.5) * STEP2)
            na = (i + j + k) % 2 == 0      # 32 Na⁺ + 32 Cl⁻，个数比 1∶1
            ball(f'氯化钠-{"钠离子" if na else "氯离子"}{i}{j}{k}',
                 R_NA if na else R_CL, p, M_NA if na else M_CL, g, seg=24, ring=16)

lib.normalize(2.7)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'molecule_salt.glb'))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_apply=True,
                          export_yup=True, export_cameras=False, export_lights=False,
                          export_texcoords=False)
print('EXPORT', OUT, os.path.getsize(OUT))

# 预览渲染两张：球棍 / 比例（隐藏另一组）
shots = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots'))
os.makedirs(shots, exist_ok=True)
for grp, other, fn in ((BS, SF, 'molecule_salt.png'), (SF, BS, 'molecule_salt_spacefill.png')):
    for o in grp.children_recursive: o.hide_render = False
    for o in other.children_recursive: o.hide_render = True
    lib.camera((0.7, -4.6, 1.15), (0, 0, 0.0), 54)
    lib.lights()
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.samples = 48
    sc.cycles.device = 'CPU'
    sc.view_settings.view_transform = 'Standard'
    sc.render.filepath = os.path.join(shots, fn)
    bpy.ops.render.render(write_still=True)
    print('RENDER', fn)
for o in BS.children_recursive + SF.children_recursive: o.hide_render = False
