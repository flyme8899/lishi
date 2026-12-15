# -*- coding: utf-8 -*-
"""第 5 章：桌面级 FDM 3D 打印机（龙门架 + 打印头 + 热床 + 料盘 + 打印件）。"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib
from mathutils import Vector

lib.reset()

M_ALU = lib.mat('alu', (0.56, 0.58, 0.61), 0.42, metal=0.45)
M_BLACK = lib.mat('black', (0.13, 0.14, 0.16), 0.5, metal=0.3)
M_BED = lib.mat('bed', (0.28, 0.30, 0.33), 0.55, metal=0.4)
M_HEAD = lib.mat('head', (0.85, 0.35, 0.12), 0.35)
M_NOZ = lib.mat('nozzle', (0.78, 0.62, 0.22), 0.28, metal=0.9)
M_PLA = lib.mat('pla', (0.20, 0.62, 0.72), 0.45)
M_SPOOL = lib.mat('spool', (0.90, 0.90, 0.88), 0.6)
M_GLASS = lib.mat('glass', (0.55, 0.72, 0.80), 0.1, alpha=0.35)


def bar(name, a, b, w, h, m):
    d = Vector(b) - Vector(a)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(Vector(a) + Vector(b)) / 2)
    o = bpy.context.active_object
    o.name = name
    o.scale = (w, h, d.length) if abs(d.z) > max(abs(d.x), abs(d.y)) else (d.length, h, w)
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    o.scale = (w, h, d.length)
    lib.shade(o, m)
    return o


# 机架 40×40 铝型材
X, Y = 0.80, 0.80
H = 1.15
for sx in (-1, 1):
    for sy in (-1, 1):
        bar('post', (sx * X, sy * Y, 0), (sx * X, sy * Y, H), 0.06, 0.06, M_ALU)
for sz in (0.0, H):
    bar('rail_x1', (-X, -Y, sz), (X, -Y, sz), 0.05, 0.05, M_ALU)
    bar('rail_x2', (-X, Y, sz), (X, Y, sz), 0.05, 0.05, M_ALU)
    bar('rail_y1', (-X, -Y, sz), (-X, Y, sz), 0.05, 0.05, M_ALU)
    bar('rail_y2', (X, -Y, sz), (X, Y, sz), 0.05, 0.05, M_ALU)

# 底座
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.03))
b = bpy.context.active_object
b.scale = (X * 2 + 0.08, Y * 2 + 0.08, 0.05)
lib.shade(b, M_BLACK)

# 热床
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.22))
bed = bpy.context.active_object
bed.scale = (0.52, 0.52, 0.035)
lib.shade(bed, M_BED)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.245))
glass = bpy.context.active_object
glass.scale = (0.50, 0.50, 0.008)
lib.shade(glass, M_GLASS)

# 龙门横梁 + 打印头
bar('gantry', (-X, 0.05, 0.60), (X, 0.05, 0.60), 0.055, 0.055, M_ALU)
head = bar('head_carriage', (0.12, 0.05, 0.54), (0.12, 0.05, 0.67), 0.13, 0.11, M_HEAD)
lib.cyl('nozzle', 0.022, 0.09, loc=(0.12, 0.05, 0.49), m=M_NOZ, verts=20, r2=0.008)
lib.cyl('heater', 0.035, 0.05, loc=(0.12, 0.05, 0.53), m=M_BLACK, verts=20)
bar('fan', (0.02, -0.02, 0.60), (0.02, 0.12, 0.60), 0.07, 0.07, M_BLACK)

# 料盘
bpy.ops.mesh.primitive_torus_add(major_radius=0.26, minor_radius=0.075, location=(-0.30, 0.62, 0.92),
                                 rotation=(math.radians(90), 0, 0), major_segments=48, minor_segments=18)
sp = bpy.context.active_object
lib.shade(sp, M_PLA)
bpy.ops.mesh.primitive_cylinder_add(vertices=42, radius=0.245, depth=0.13, location=(-0.30, 0.62, 0.92),
                                    rotation=(math.radians(90), 0, 0))
hub = bpy.context.active_object
lib.shade(hub, M_SPOOL)
bar('spool_arm', (-0.30, Y - 0.02, 0.92), (-0.30, 0.60, 0.92), 0.035, 0.035, M_ALU)

# 正在打印的模型：螺旋阶梯塔
for k in range(26):
    z = 0.25 + k * 0.0075
    r = 0.085 + 0.035 * math.sin(math.pi * k / 25.0) - 0.02 * (k / 25.0)
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.009, location=(0.12, 0.05, z),
                                     major_segments=40, minor_segments=8)
    ring = bpy.context.active_object
    lib.shade(ring, M_PLA)

lib.normalize(2.6)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'printer.glb'))
lib.export(OUT)
lib.render(os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots', 'printer.png')),
           cam_loc=(3.1, -4.3, 2.1), target=(0.05, 0, 0.02), lens=50)