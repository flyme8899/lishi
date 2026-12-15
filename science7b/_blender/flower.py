# -*- coding: utf-8 -*-
"""桃花结构模型（依据教材实物照片）：整朵花 + 剖开子房示胚珠。"""
import bpy
import bmesh
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import lib

lib.reset()

M_PED = lib.mat('pedicel', (0.33, 0.40, 0.19), 0.70)
M_REC = lib.mat('receptacle', (0.42, 0.50, 0.24), 0.62)
M_SEP = lib.mat('sepal', (0.26, 0.40, 0.19), 0.60)
M_PET = lib.mat('petal', (0.87, 0.44, 0.56), 0.40)
M_PET_IN = lib.mat('petal_inner', (0.94, 0.64, 0.72), 0.42)
M_FIL = lib.mat('filament', (0.94, 0.90, 0.80), 0.55)
M_ANT = lib.mat('anther', (0.88, 0.42, 0.15), 0.55)
M_OVA = lib.mat('ovary_wall', (0.55, 0.67, 0.31), 0.50)
M_OVU = lib.mat('ovule', (0.95, 0.91, 0.74), 0.40)
M_STY = lib.mat('style', (0.64, 0.75, 0.40), 0.50)


def petal(name, length, width, cup, m, tip=0.55):
    """参数化花瓣：沿长度方向弯曲上翘，横向内凹成瓢状，先端圆钝。"""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    NU, NV = 18, 14
    grid = []
    for i in range(NU + 1):
        u = i / NU
        w = width * (math.sin(math.pi * (0.06 + 0.88 * u)) ** 0.5)
        w *= (1.0 - tip * max(0.0, (u - 0.86) / 0.14) ** 2)
        row = []
        for j in range(NV + 1):
            v = j / NV * 2 - 1
            x = u * length
            y = v * w
            z = 0.30 * (u ** 2.0) + cup * (v ** 2) * (0.25 + 0.75 * u)
            row.append(bm.verts.new((x, y, z)))
        grid.append(row)
    for i in range(NU):
        for j in range(NV):
            bm.faces.new((grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]))
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    lib.shade(ob, m)
    tex = bpy.data.textures.new(name + '_tx', type='CLOUDS')
    tex.noise_scale = 0.16
    tex.noise_depth = 2
    dsp = ob.modifiers.new('sculpt', 'DISPLACE')
    dsp.texture = tex
    dsp.strength = 0.012
    dsp.mid_level = 0.5
    sol = ob.modifiers.new('sol', 'SOLIDIFY')
    sol.thickness = 0.012
    sol.offset = 0.0
    for p in me.polygons:
        p.use_smooth = True
    return ob


def aim(obj, base, tip):
    from mathutils import Vector
    d = Vector(tip) - Vector(base)
    obj.location = (Vector(base) + Vector(tip)) / 2
    obj.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()


# 花柄与花托
lib.cyl('pedicel', 0.042, 1.10, loc=(0, 0, 0.55), m=M_PED, verts=24)
lib.cyl('receptacle', 0.155, 0.17, loc=(0, 0, 1.16), m=M_REC, verts=36, r2=0.135)
lib.sphere('receptacle_top', 0.135, loc=(0, 0, 1.245), scale=(1, 1, 0.5), m=M_REC)

# 花萼 5 枚，向下反折
for k, ang in enumerate([18, 90, 162, 234, 306]):
    a = math.radians(ang)
    sep = petal(f'sepal{k}', 0.30, 0.075, 0.35, M_SEP, tip=0.9)
    sep.rotation_euler = (math.radians(126), 0, a)
    sep.location = (0.10 * math.cos(a), 0.10 * math.sin(a), 1.245)

# 花瓣两轮：外轮 5 枚大瓣，内轮 5 枚小瓣交错
SKIP_OUT = {3, 4}  # 去掉前半圈花瓣，露出雌蕊（纵剖示意）
SKIP_IN = {3, 4}
for k in range(5):
    a = math.radians(72 * k)
    if k not in SKIP_OUT:
        p1 = petal(f'petal{k}', 0.96, 0.46, 0.55, M_PET, tip=0.35)
        p1.rotation_euler = (math.radians(36), 0, a)
        p1.location = (0.085 * math.cos(a), 0.085 * math.sin(a), 1.255)
    a2 = a + math.radians(36)
    if k not in SKIP_IN:
        p2 = petal(f'petal_in{k}', 0.72, 0.34, 0.60, M_PET_IN, tip=0.35)
        p2.rotation_euler = (math.radians(54), 0, a2)
        p2.location = (0.055 * math.cos(a2), 0.055 * math.sin(a2), 1.27)

# 雄蕊 14 枚，花丝由花托边缘向上外弯
for k in range(14):
    ang = 10 + k * 25.7
    a = math.radians(ang)
    r0 = 0.075
    tilt = math.radians(30 + 6 * math.sin(k * 1.9))
    L = 0.50 + 0.06 * math.sin(k * 2.3)
    base = (r0 * math.cos(a), r0 * math.sin(a), 1.26)
    tip = (base[0] + math.cos(a) * math.sin(tilt) * L,
           base[1] + math.sin(a) * math.sin(tilt) * L,
           base[2] + math.cos(tilt) * L)
    fil = lib.cyl(f'fil{k}', 0.0065, L, m=M_FIL, verts=8)
    aim(fil, base, tip)
    ant = lib.sphere(f'anther{k}', 0.042, loc=tip, scale=(1.6, 0.85, 0.8), m=M_ANT, seg=18, ring=10)
    ant.rotation_euler = (0, 0, a + math.pi / 2)

# 雌蕊：半透明子房（内含 3 枚胚珠）+ 花柱 + 3 裂柱头
M_OVA = lib.mat('ovary_wall', (0.50, 0.66, 0.30), 0.35, alpha=0.55)
ov = lib.sphere('ovary', 0.155, loc=(0, 0, 1.40), scale=(1.0, 1.0, 1.30), m=M_OVA, seg=40, ring=24)

for k in range(3):
    a = math.radians(90 + 120 * k)
    lib.sphere(f'ovule{k}', 0.050, loc=(0.060 * math.cos(a), abs(0.060 * math.sin(a)) + 0.004, 1.375),
               m=M_OVU, seg=18, ring=12)

lib.cyl('style', 0.024, 0.62, loc=(0, 0, 1.95), m=M_STY, verts=18, r2=0.020)
for k in range(3):
    a = math.radians(120 * k)
    lib.sphere(f'stigma{k}', 0.038, loc=(0.036 * math.cos(a), 0.036 * math.sin(a), 2.27),
               scale=(1, 0.75, 1.25), m=M_STY, seg=16, ring=10)

lib.normalize(2.0)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'peach_flower.glb'))
lib.export(OUT)
lib.render(os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots', 'peach_flower.png')),
           cam_loc=(0.10, -3.30, 2.10), target=(0, 0, 0.03), lens=72)