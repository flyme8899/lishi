# -*- coding: utf-8 -*-
"""第 3 章：托盘天平（含砝码盒与指针刻度盘）。"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib
from mathutils import Vector

lib.reset()

M_METAL = lib.mat('metal', (0.62, 0.65, 0.68), 0.35, metal=0.75)
M_DARK = lib.mat('dark', (0.22, 0.24, 0.27), 0.45, metal=0.5)
M_BRASS = lib.mat('brass', (0.80, 0.62, 0.26), 0.30, metal=0.85)
M_PAN = lib.mat('pan', (0.78, 0.79, 0.80), 0.30, metal=0.65)
M_DIAL = lib.mat('dial', (0.95, 0.94, 0.90), 0.7)
M_RED = lib.mat('red', (0.78, 0.16, 0.14), 0.45)


def slab(name, x, y, z, sx, sy, sz, m, bevel=0.01):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z))
    o = bpy.context.active_object
    o.name = name
    o.scale = (sx, sy, sz)
    lib.shade(o, m)
    md = o.modifiers.new('bv', 'BEVEL')
    md.width = bevel
    md.segments = 2
    return o


def rod(a, b, r, m, verts=20, name='rod'):
    d = Vector(b) - Vector(a)
    o = lib.cyl(name, r, d.length, m=m, verts=verts)
    o.location = (Vector(a) + Vector(b)) / 2
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return o


# 底座与立柱
slab('base', 0, 0, 0.045, 1.60, 0.72, 0.09, M_DARK, 0.02)
slab('base_top', 0, 0, 0.095, 1.44, 0.60, 0.03, M_METAL, 0.01)
lib.cyl('column', 0.075, 1.05, loc=(0, 0, 0.62), m=M_METAL, verts=32, r2=0.055)
lib.cyl('column_cap', 0.10, 0.07, loc=(0, 0, 1.16), m=M_METAL, verts=32)

# 横梁（左右等臂）与指针
slab('beam', 0, 0, 1.20, 1.42, 0.10, 0.045, M_METAL, 0.012)
lib.cyl('pivot', 0.055, 0.16, loc=(0, 0, 1.20), rot=(math.radians(90), 0, 0), m=M_DARK, verts=24)
rod((0, 0, 1.20), (0, 0, 0.86), 0.014, M_DARK, verts=12, name='pointer')
lib.sphere('pointer_tip', 0.028, loc=(0, 0, 0.855), m=M_RED, seg=16, ring=10)



# 指针与刻度牌（立柱前方）
slab('plate', 0, -0.088, 0.95, 0.34, 0.012, 0.14, M_DIAL, 0.006)
for k in range(-3, 4):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(k * 0.042, -0.098, 0.905))
    tk = bpy.context.active_object
    tk.scale = (0.004, 0.004, 0.055 if k == 0 else 0.032)
    lib.shade(tk, M_DARK)
rod((0, -0.11, 1.19), (0, -0.098, 0.93), 0.010, M_RED, verts=8, name='pointer2')

# 托盘（左右）
for sx in (-1, 1):
    x = 0.66 * sx
    rod((0.66 * sx, 0, 1.18), (x, 0, 0.72), 0.012, M_METAL, verts=10, name='hanger')
    for dy in (-0.16, 0.16):
        rod((x, dy * 0.35, 0.735), (x, dy, 0.625), 0.013, M_METAL, verts=10, name='wire')
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.245, depth=0.022, location=(x, 0, 0.62))
    pan = bpy.context.active_object
    lib.shade(pan, M_PAN)

# 砝码盒（右侧，打开）
slab('box', 1.02, -0.02, 0.20, 0.52, 0.40, 0.18, M_DARK, 0.015)
for i, r in enumerate([0.075, 0.062, 0.05]):
    lib.cyl(f'w{i}', r, 0.10 + 0.02 * i, loc=(0.86 + i * 0.15, -0.02, 0.31), m=M_BRASS, verts=24, r2=r * 0.72)
    lib.cyl(f'w{i}k', r * 0.32, 0.03, loc=(0.86 + i * 0.15, -0.02, 0.38 + 0.01 * i), m=M_BRASS, verts=16)

lib.normalize(2.7)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'balance.glb'))
lib.export(OUT)
lib.render(os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots', 'balance.png')),
           cam_loc=(0.10, -4.7, 1.45), target=(0.02, 0, 0.0), lens=50)