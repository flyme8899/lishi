# -*- coding: utf-8 -*-
"""第 2 章：水分子球棍模型（左）+ 氯化钠晶体（右）。"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib
from mathutils import Vector

lib.reset()

M_O = lib.mat('O', (0.85, 0.20, 0.18), 0.35)
M_H = lib.mat('H', (0.93, 0.93, 0.90), 0.35)
M_BOND = lib.mat('bond', (0.72, 0.74, 0.78), 0.4, metal=0.2)
M_NA = lib.mat('Na', (0.45, 0.38, 0.72), 0.45)
M_CL = lib.mat('Cl', (0.30, 0.66, 0.42), 0.45)
M_CELL = lib.mat('cell', (0.55, 0.62, 0.70), 0.6)


def bond(a, b, r, m):
    d = Vector(b) - Vector(a)
    o = lib.cyl('bond', r, d.length, m=m, verts=16)
    o.location = (Vector(a) + Vector(b)) / 2
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()


# ---------- 水分子（键角 104.5°）----------
cx = -0.95
ang = math.radians(104.5 / 2)
L = 0.60
O = Vector((cx, 0, 0))
H1 = O + Vector((math.sin(ang) * L, 0, math.cos(ang) * L))
H2 = O + Vector((-math.sin(ang) * L, 0, math.cos(ang) * L))
lib.sphere('O', 0.34, loc=O, m=M_O, seg=40, ring=24)
lib.sphere('H1', 0.20, loc=H1, m=M_H, seg=32, ring=18)
lib.sphere('H2', 0.20, loc=H2, m=M_H, seg=32, ring=18)
bond(O, H1, 0.075, M_BOND)
bond(O, H2, 0.075, M_BOND)

# ---------- 氯化钠晶体 3×3×3 ----------
ox, oy, oz = 0.95, 0, 0
step = 0.40
for i in range(3):
    for j in range(3):
        for k in range(3):
            p = (ox + (i - 1) * step, oy + (j - 1) * step, oz + (k - 1) * step)
            na = (i + j + k) % 2 == 0
            lib.sphere(f'ion{i}{j}{k}', 0.135, loc=p, m=M_NA if na else M_CL, seg=24, ring=14)

# 晶胞框线（用细圆柱拼）
c = step
corners = [(ox + sx * c, oy + sy * c, oz + sz * c) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
edges = []
for a in corners:
    for b in corners:
        if a < b and sum(abs(a[i] - b[i]) > 1e-6 for i in range(3)) == 1:
            edges.append((a, b))
for a, b in edges:
    d = Vector(b) - Vector(a)
    o = lib.cyl('edge', 0.008, d.length, m=M_CELL, verts=8)
    o.location = (Vector(a) + Vector(b)) / 2
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()

lib.normalize(2.6)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'molecule_salt.glb'))
lib.export(OUT)
lib.render(os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots', 'molecule_salt.png')),
           cam_loc=(0.0, -4.7, 1.0), target=(0, 0, 0.02), lens=52)