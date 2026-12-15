# -*- coding: utf-8 -*-
"""桃花纵剖模型（依据教材桃花结构实物照片）：保留后半，剖开子房示胚珠。"""
import bpy
import bmesh
import math
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
import lib

lib.reset()

M_PED = lib.mat('pedicel', (0.30, 0.36, 0.17), 0.72)
M_REC = lib.mat('receptacle', (0.40, 0.47, 0.22), 0.62)
M_SEP = lib.mat('sepal', (0.24, 0.38, 0.18), 0.62)
M_PET = lib.mat('petal', (0.85, 0.40, 0.53), 0.45)
M_PET_IN = lib.mat('petal_inner', (0.93, 0.62, 0.70), 0.45)
M_FIL = lib.mat('filament', (0.93, 0.89, 0.78), 0.5)
M_ANT = lib.mat('anther', (0.86, 0.40, 0.16), 0.5)
M_OVA = lib.mat('ovary_wall', (0.52, 0.64, 0.30), 0.5)
M_OVU = lib.mat('ovule', (0.95, 0.90, 0.72), 0.42)
M_STY = lib.mat('style', (0.62, 0.72, 0.38), 0.5)


def petal(name, length, width, curl, m, cup=0.55):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    NU, NV = 16, 12
    grid = []
    for i in range(NU + 1):
        u = i / NU
        w = width * (math.sin(math.pi * (0.04 + 0.92 * u)) ** 0.62)
        row = []
        for j in range(NV + 1):
            v = j / NV * 2 - 1
            x = u * length
            y = v * w * (0.86 + 0.14 * math.cos(u * 3.0))
            z = curl * (u ** 1.8) + cup * (v ** 2) * (0.18 + 0.9 * u) * 0.42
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
    sol = ob.modifiers.new('sol', 'SOLIDIFY')
    sol.thickness = 0.016
    for p in me.polygons:
        p.use_smooth = True
    return ob


def cut_half(ob, keep_positive_y=True):
    bpy.ops.mesh.primitive_cube_add(size=6, location=(0, -3 if keep_positive_y else 3, 0))
    cutter = bpy.context.active_object
    cutter.display_type = 'WIRE'
    mod = ob.modifiers.new('cut', 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter
    mod.solver = 'EXACT'
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    return ob


# 花柄 / 花托
lib.cyl('pedicel', 0.052, 1.05, loc=(0, 0.05, 0.52), m=M_PED, verts=24)
lib.cyl('receptacle', 0.17, 0.22, loc=(0, 0, 1.14), m=M_REC, verts=32, r2=0.13)
rec_top = lib.sphere('receptacle_top', 0.13, loc=(0, 0, 1.25), scale=(1, 1, 0.55), m=M_REC)

# 花萼 5（后侧保留 4 枚可见）
for k, ang in enumerate([25, 95, 165, 235, 305]):
    a = math.radians(ang)
    sep = petal(f'sepal{k}', 0.50, 0.12, 0.12, M_SEP, cup=0.45)
    sep.rotation_euler = (math.radians(62), 0, a)
    sep.location = (0.09 * math.cos(a), 0.09 * math.sin(a), 1.27)
    cut_half(sep)

# 花瓣 5
for k, ang in enumerate([0, 72, 144, 216, 288]):
    a = math.radians(ang)
    p1 = petal(f'petal{k}', 1.02, 0.40, 0.34, M_PET, cup=1.15)
    p1.rotation_euler = (math.radians(42), 0, a)
    p1.location = (0.10 * math.cos(a), 0.10 * math.sin(a), 1.29)
    cut_half(p1)
    a2 = a + math.radians(36)
    p2 = petal(f'petal_in{k}', 0.80, 0.30, 0.30, M_PET_IN, cup=1.25)
    p2.rotation_euler = (math.radians(58), 0, a2)
    p2.location = (0.06 * math.cos(a2), 0.06 * math.sin(a2), 1.30)
    cut_half(p2)

# 雄蕊：只保留后半圈，花丝略向外弯
for k in range(11):
    ang = 15 + k * 14.5
    a = math.radians(ang)
    r0 = 0.085
    tilt = math.radians(26 + 4 * math.sin(k))
    L = 0.60 + 0.05 * math.sin(k * 1.7)
    x0, y0 = r0 * math.cos(a), r0 * math.sin(a)
    tip = (x0 + math.cos(a) * math.sin(tilt) * L, y0 + math.sin(a) * math.sin(tilt) * L, 1.27 + math.cos(tilt) * L)
    mid = ((x0 + tip[0]) / 2, (y0 + tip[1]) / 2, (1.27 + tip[2]) / 2)
    fil = lib.cyl(f'fil{k}', 0.0085, L, loc=mid, m=M_FIL, verts=10)
    fil.rotation_euler = (math.radians(90) - tilt, 0, -a + math.pi / 2)
    ant = lib.sphere(f'anther{k}', 0.055, loc=tip, scale=(1.45, 0.75, 0.75), m=M_ANT, seg=18, ring=10)
    ant.rotation_euler = (0, 0, a + math.pi / 2)

# 雌蕊：子房壁（空心）+ 剖半；胚珠 3 枚
ov = lib.sphere('ovary', 0.135, loc=(0, 0, 1.33), scale=(1.0, 1.0, 1.35), m=M_OVA, seg=36, ring=20)
bpy.ops.mesh.primitive_uv_sphere_add(segments=36, ring_count=20, radius=0.112, location=(0, 0, 1.33))
inner = bpy.context.active_object
inner.scale = (1.0, 0.98, 1.36)
mod = ov.modifiers.new('hollow', 'BOOLEAN')
mod.operation = 'DIFFERENCE'
mod.object = inner
mod.solver = 'EXACT'
bpy.context.view_layer.objects.active = ov
bpy.ops.object.modifier_apply(modifier=mod.name)
bpy.data.objects.remove(inner, do_unlink=True)
cut_half(ov)

for k in range(3):
    a = math.radians(90 + 120 * k)
    lib.sphere(f'ovule{k}', 0.042, loc=(0.045 * math.cos(a), abs(0.045 * math.sin(a)) + 0.008, 1.30), m=M_OVU, seg=18, ring=12)

lib.cyl('style', 0.032, 0.66, loc=(0, 0, 1.90), m=M_STY, verts=18, r2=0.026)
for k in range(3):
    a = math.radians(120 * k)
    lib.sphere(f'stigma{k}', 0.05, loc=(0.045 * math.cos(a), 0.045 * math.sin(a), 2.24), scale=(1, 0.7, 1.3), m=M_STY, seg=16, ring=10)

lib.normalize(2.0)
OUT = os.path.join(os.path.dirname(__file__), '..', 'models', 'peach_flower.glb')
lib.export(os.path.normpath(OUT))
lib.render(os.path.join(os.path.dirname(__file__), '..', 'shots', 'peach_flower.png'),
           cam_loc=(0.15, -3.3, 1.95), target=(0, 0, 0.02), lens=68)