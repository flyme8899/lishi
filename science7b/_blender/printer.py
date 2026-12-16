# -*- coding: utf-8 -*-
"""第 5 章：桌面级 FDM 3D 打印机（床身移动式，参照 Ender 类龙门结构）。

结构：铝型材机架/底座、X 龙门横梁、直驱喷头（风扇/加热块/黄铜喷嘴）、
带网格线的热床、顶部料盘 + 耗材路径、逐层成型的打印件、控制屏。

命名节点（供课件查看器联动）：机架 / 龙门 / 喷头（龙门子级）/ 热床 /
料盘 / 打印件，打印件逐层命名 层01..层26（自下而上）。
GLB 内嵌一段场景动画「逐层打印」：层逐个出现、喷头左右扫动、料盘转动；
不支持动画的查看器（decks 的 b3d.js）只读静止姿态，即打印完成状态。
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib
from mathutils import Matrix, Vector

lib.reset()

# ---------- 材质 ----------
M_FRAME = lib.mat('frame_anodized', (0.10, 0.105, 0.115), 0.42, metal=0.65)   # 黑色阳极氧化铝型材
M_GROOVE = lib.mat('extrusion_groove', (0.028, 0.030, 0.034), 0.55, metal=0.4)
M_PLASTIC = lib.mat('black_plastic', (0.07, 0.07, 0.08), 0.62)
M_RUBBER = lib.mat('rubber', (0.04, 0.04, 0.045), 0.92)
M_ALU = lib.mat('aluminium', (0.62, 0.65, 0.68), 0.35, metal=0.9)
M_STEEL = lib.mat('steel', (0.75, 0.77, 0.80), 0.25, metal=1.0)
M_BRASS = lib.mat('brass_nozzle', (0.72, 0.50, 0.18), 0.30, metal=1.0)
M_ORANGE = lib.mat('accent_orange', (0.85, 0.32, 0.08), 0.45)
M_SOCK = lib.mat('silicone_sock', (0.45, 0.10, 0.08), 0.8)
M_PEI = lib.mat('pei_sheet', (0.16, 0.18, 0.17), 0.5, metal=0.2)
M_GRID = lib.mat('bed_grid', (0.55, 0.62, 0.60), 0.6)
M_PLA = lib.mat('pla_teal', (0.05, 0.55, 0.62), 0.38)
M_PLA_D = lib.mat('pla_teal_dark', (0.03, 0.40, 0.47), 0.42)
M_SPOOL = lib.mat('spool_flange', (0.82, 0.83, 0.84), 0.55)
M_LABEL = lib.mat('spool_label', (0.92, 0.92, 0.90), 0.6)
M_SCREEN = lib.mat('screen', (0.02, 0.10, 0.14), 0.25, emit=(0.10, 0.55, 0.70))
M_UI = lib.mat('screen_ui', (0.6, 0.95, 1.0), 0.4, emit=(0.45, 0.90, 1.0))
M_UI_OR = lib.mat('screen_ui_orange', (1.0, 0.55, 0.15), 0.4, emit=(1.0, 0.45, 0.08))
M_TAN = lib.mat('bed_insulation', (0.55, 0.45, 0.30), 0.85)

# ---------- 分组（命名节点） ----------
def group(name, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    e = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(e)
    e.location = loc
    e.rotation_euler = rot
    if parent:
        e.parent = parent
        e.matrix_parent_inverse = Matrix.Identity(4)
    return e

G_FRAME = group('机架')
G_GANTRY = group('龙门')
G_HEAD = group('喷头', parent=G_GANTRY)
G_BED = group('热床')
G_SPOOL = group('料盘')
G_PART = group('打印件')

# ---------- 基础体助手（坐标为世界坐标，父级为原点组） ----------
def _finish(o, name, m, parent, bevel=0.0):
    o.name = name
    if m:
        lib.shade(o, m)
    if bevel:
        mod = o.modifiers.new('bev', 'BEVEL')
        mod.width = bevel
        mod.segments = 2
    if parent:
        o.parent = parent
        o.matrix_parent_inverse = Matrix.Identity(4)
    return o

def box(name, size, loc, m, parent, rot=(0, 0, 0), bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.scale = size
    return _finish(o, name, m, parent, bevel)

def cyl(name, r, depth, loc, m, parent, rot=(0, 0, 0), verts=20, r2=None):
    o = lib.cyl(name, r, depth, loc=loc, rot=rot, verts=verts, m=m, r2=r2)
    if parent:
        o.parent = parent
        o.matrix_parent_inverse = Matrix.Identity(4)
    return o

def torus(name, major, minor, loc, m, parent, rot=(0, 0, 0), scale=(1, 1, 1), maj_seg=36, min_seg=8):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, location=loc,
                                     rotation=rot, major_segments=maj_seg, minor_segments=min_seg)
    o = bpy.context.active_object
    o.scale = scale
    return _finish(o, name, m, parent)

def tube(name, pts, radius, m, parent):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = radius
    cu.bevel_resolution = 3
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(pts) - 1)
    for bp, p in zip(sp.bezier_points, pts):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    o.select_set(True)
    bpy.ops.object.convert(target='MESH')
    o = bpy.context.active_object
    o.select_set(False)
    return _finish(o, name, m, parent)

def join(objs, name, parent):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    o = bpy.context.active_object
    o.name = name
    o.parent = parent
    o.matrix_parent_inverse = Matrix.Identity(4)
    o.select_set(False)
    return o

RX, RY = math.radians(90), math.radians(90)  # 圆柱轴向：绕 X 转=轴沿 Y，绕 Y 转=轴沿 X

# 型材：在可见面加一道凹槽条，读作 2020/4040 铝型材的槽
def extrusion(name, size, loc, parent, grooves=('front',)):
    box(name, size, loc, M_FRAME, parent)
    sx, sy, sz = size
    x, y, z = loc
    for g in grooves:
        if g == 'front':   # -Y 面竖/横槽
            box(name + '_槽', (min(sx, 0.014) if sx > sz else 0.014, 0.004,
                              sz if sx <= sz else 0.014), (x, y - sy / 2 - 0.001, z), M_GROOVE, parent)
        elif g == 'top':
            box(name + '_槽', (0.014 if sx < sy else sx, sy if sx < sy else 0.014, 0.004),
                (x, y, z + sz / 2 + 0.001), M_GROOVE, parent)
        elif g in ('left', 'right'):
            s = -1 if g == 'left' else 1
            box(name + '_槽', (0.004, 0.014, sz), (x + s * (sx / 2 + 0.001), y, z), M_GROOVE, parent)

# ================= 机架 =================
UX, UY = 0.34, 0.04          # 立柱 x / y
for sx in (-1, 1):
    for sy in (-1, 1):
        cyl('橡胶脚垫', 0.028, 0.026, (sx * UX, sy * 0.33, 0.013), M_RUBBER, G_FRAME, verts=20)
    extrusion('底座纵梁', (0.05, 0.80, 0.05), (sx * UX, 0, 0.051), G_FRAME, grooves=('top',))
    extrusion('立柱', (0.05, 0.05, 0.98), (sx * UX, UY, 0.57), G_FRAME,
              grooves=('front', 'left' if sx > 0 else 'right'))
extrusion('底座前梁', (0.73, 0.05, 0.05), (0, -0.375, 0.051), G_FRAME, grooves=('front',))
extrusion('底座后梁', (0.73, 0.05, 0.05), (0, 0.375, 0.051), G_FRAME, grooves=('top',))
extrusion('顶部横梁', (0.73, 0.05, 0.05), (0, UY, 1.085), G_FRAME, grooves=('front',))
for sx in (-1, 1):  # 型材端盖
    box('型材端盖', (0.012, 0.052, 0.052), (sx * 0.371, UY, 1.085), M_PLASTIC, G_FRAME)

# 前部电子仓 + 散热孔 + 电源开关
box('电子仓', (0.58, 0.17, 0.075), (-0.03, -0.27, 0.064), M_PLASTIC, G_FRAME, bevel=0.006)
for i in range(6):
    box('散热孔', (0.05, 0.006, 0.004), (-0.24 + i * 0.085, -0.27, 0.103), M_GROOVE, G_FRAME)
box('电源开关', (0.035, 0.008, 0.022), (0.20, -0.358, 0.064), M_ORANGE, G_FRAME)
box('卡槽', (0.045, 0.008, 0.006), (0.11, -0.358, 0.064), M_GROOVE, G_FRAME)

# Z 轴：电机 + 联轴器 + 丝杆（右立柱内侧）
box('Z轴电机', (0.085, 0.085, 0.085), (0.278, UY, 0.12), M_PLASTIC, G_FRAME, bevel=0.005)
cyl('联轴器', 0.016, 0.035, (0.278, UY, 0.18), M_ALU, G_FRAME, verts=20)
cyl('Z轴丝杆', 0.0085, 0.86, (0.278, UY, 0.63), M_STEEL, G_FRAME, verts=16)
# Y 轴：后部电机 + 同步带
box('Y轴电机', (0.085, 0.07, 0.085), (0, 0.415, 0.10), M_PLASTIC, G_FRAME, bevel=0.005)
box('Y轴同步带', (0.014, 0.72, 0.004), (0, 0.02, 0.118), M_RUBBER, G_FRAME)
# 电源盒（右立柱背面）
box('电源盒', (0.075, 0.045, 0.30), (UX, 0.095, 0.72), M_PLASTIC, G_FRAME, bevel=0.005)
for i in range(5):
    box('电源散热孔', (0.05, 0.004, 0.008), (UX, 0.119, 0.62 + i * 0.05), M_GROOVE, G_FRAME)

# 控制屏（前右，倾斜；子级局部坐标）
scr = group('控制屏', parent=G_FRAME, loc=(0.285, -0.415, 0.155), rot=(math.radians(-18), 0, 0))
def sbox(name, size, loc, m, bevel=0.0):
    o = box(name, size, (0, 0, 0), m, None, bevel=bevel)
    o.parent = scr
    o.matrix_parent_inverse = Matrix.Identity(4)
    o.location = loc
    return o
sbox('屏外壳', (0.23, 0.028, 0.155), (0, 0, 0), M_PLASTIC, bevel=0.006)
sbox('显示屏', (0.155, 0.006, 0.115), (-0.028, -0.015, 0.008), M_SCREEN)
sbox('屏进度条', (0.125, 0.004, 0.014), (-0.028, -0.019, -0.032), M_UI_OR)
for i in range(3):  # 温度/状态色块
    sbox('屏状态块', (0.036, 0.004, 0.030), (-0.072 + i * 0.044, -0.019, 0.028), M_UI)
sbox('屏标题条', (0.125, 0.004, 0.012), (-0.028, -0.019, 0.056), M_UI)
knob = cyl('旋钮', 0.021, 0.022, (0, 0, 0), M_FRAME, None, rot=(RX, 0, 0), verts=24)
knob.parent = scr
knob.matrix_parent_inverse = Matrix.Identity(4)
knob.location = (0.088, -0.018, -0.032)
box('屏支架', (0.03, 0.05, 0.10), (0.285, -0.39, 0.09), M_FRAME, G_FRAME)

# ================= 龙门（X 横梁） =================
GZ = 0.72
extrusion('X轴横梁', (0.76, 0.045, 0.045), (0, UY, GZ), G_GANTRY, grooves=('front',))
box('X轴同步带', (0.80, 0.004, 0.009), (0, UY - 0.026, GZ + 0.013), M_RUBBER, G_GANTRY)
box('X轴同步带', (0.80, 0.004, 0.009), (0, UY - 0.026, GZ - 0.013), M_RUBBER, G_GANTRY)
for sx in (-1, 1):
    box('龙门端板', (0.018, 0.11, 0.17), (sx * UX, UY, GZ), M_FRAME, G_GANTRY, bevel=0.004)
    for dz in (-0.055, 0.055):  # V 型轮骑在立柱前后槽面
        for dy in (-0.038, 0.038):
            cyl('V型轮', 0.023, 0.014, (sx * UX, UY + dy, GZ + dz), M_RUBBER, G_GANTRY,
                rot=(RX, 0, 0), verts=24)
            cyl('轮毂', 0.008, 0.017, (sx * UX, UY + dy, GZ + dz), M_STEEL, G_GANTRY,
                rot=(RX, 0, 0), verts=12)
box('X轴电机', (0.085, 0.085, 0.085), (-0.425, UY, GZ), M_PLASTIC, G_GANTRY, bevel=0.005)
cyl('X轴电机端盖', 0.028, 0.02, (-0.425, UY - 0.05, GZ), M_ALU, G_GANTRY, rot=(RX, 0, 0), verts=20)
cyl('X轴惰轮', 0.020, 0.016, (0.405, UY - 0.026, GZ), M_ALU, G_GANTRY, rot=(RX, 0, 0), verts=20)
cyl('Z轴螺母', 0.017, 0.032, (0.278, UY, GZ), M_BRASS, G_GANTRY, verts=16)
tube('喷头线束', [(-0.38, 0.075, GZ + 0.03), (-0.20, 0.085, GZ + 0.055),
                  (-0.05, 0.06, GZ + 0.09), (0.0, 0.02, GZ + 0.10)], 0.009, M_RUBBER, G_GANTRY)

# ================= 喷头（直驱） =================
NY = -0.02  # 喷嘴 y（对准打印件中心）
box('小车背板', (0.11, 0.014, 0.15), (0, 0.010, 0.705), M_FRAME, G_HEAD, bevel=0.003)
for dx, dz in ((-0.04, 0.055), (0.04, 0.055), (0, -0.055)):
    cyl('小车轮', 0.020, 0.013, (dx, 0.024, GZ + dz), M_RUBBER, G_HEAD, rot=(RX, 0, 0), verts=24)
box('喷头罩壳', (0.118, 0.078, 0.132), (0, -0.032, 0.688), M_ORANGE, G_HEAD, bevel=0.010)
# 散热风扇（正面）：壳环 + 轮毂 + 叶片 + 防护格栅
FC = (-0.016, -0.074, 0.702)
cyl('风扇壳', 0.044, 0.016, FC, M_PLASTIC, G_HEAD, rot=(RX, 0, 0), verts=28)
torus('风扇环', 0.040, 0.004, (FC[0], FC[1] - 0.009, FC[2]), M_FRAME, G_HEAD, rot=(RX, 0, 0))
cyl('风扇轮毂', 0.013, 0.012, (FC[0], FC[1] - 0.008, FC[2]), M_FRAME, G_HEAD, rot=(RX, 0, 0), verts=20)
for i in range(7):
    a = i * 2 * math.pi / 7
    box('风扇叶片', (0.026, 0.003, 0.015),
        (FC[0] + math.cos(a) * 0.025, FC[1] - 0.007, FC[2] + math.sin(a) * 0.025),
        M_PLASTIC, G_HEAD, rot=(0.55, -a, 0))
for rr in (0.030, 0.019):
    torus('风扇格栅', rr, 0.0016, (FC[0], FC[1] - 0.013, FC[2]), M_STEEL, G_HEAD,
          rot=(RX, 0, 0), maj_seg=36, min_seg=6)
# 零件冷却风道（罩壳右侧下探至喷嘴旁）
box('冷却风道', (0.030, 0.045, 0.085), (0.052, -0.038, 0.640), M_ORANGE, G_HEAD,
    rot=(math.radians(14), 0, math.radians(-10)), bevel=0.006)
# 散热片 + 加热块 + 硅胶套 + 黄铜喷嘴
for i in range(5):
    box('散热片', (0.052, 0.040, 0.004), (0, NY, 0.618 + i * 0.009), M_ALU, G_HEAD)
box('加热块', (0.046, 0.032, 0.026), (0, NY, 0.590), M_ALU, G_HEAD, bevel=0.003)
box('硅胶套', (0.050, 0.036, 0.018), (0, NY, 0.584), M_SOCK, G_HEAD, bevel=0.004)
cyl('喷嘴', 0.0045, 0.030, (0, NY, 0.562), M_BRASS, G_HEAD, verts=20, r2=0.012)
cyl('挤出丝', 0.0035, 0.012, (0, NY, 0.543), M_PLA, G_HEAD, verts=10)
cyl('调平探针', 0.009, 0.055, (-0.052, NY, 0.600), M_PLASTIC, G_HEAD, verts=16)
cyl('探针针尖', 0.0025, 0.020, (-0.052, NY, 0.565), M_STEEL, G_HEAD, verts=8)
# 直驱挤出机（罩壳上方）：电机体 + 挤出齿轮 + 压杆 + 进料口
box('挤出机', (0.092, 0.062, 0.092), (0, -0.018, 0.800), M_PLASTIC, G_HEAD, bevel=0.008)
cyl('挤出齿轮', 0.019, 0.014, (0.026, -0.052, 0.812), M_STEEL, G_HEAD, rot=(RX, 0, 0), verts=18)
box('挤出压杆', (0.016, 0.020, 0.075), (-0.052, -0.030, 0.828), M_ORANGE, G_HEAD,
    rot=(0, 0, math.radians(16)), bevel=0.004)
cyl('进料口', 0.028, 0.030, (0, -0.018, 0.856), M_FRAME, G_HEAD, verts=20, r2=0.013)

# ================= 热床 =================
BY = -0.02
box('Y轴导轨', (0.032, 0.72, 0.018), (0, 0, 0.122), M_STEEL, G_BED)
box('Y轴滑块', (0.075, 0.11, 0.026), (0, BY, 0.140), M_FRAME, G_BED)
box('热床托板', (0.40, 0.40, 0.014), (0, BY, 0.163), M_FRAME, G_BED, bevel=0.004)
for sx in (-1, 1):
    for sy in (-1, 1):
        cyl('调平弹簧', 0.011, 0.075, (sx * 0.19, BY + sy * 0.19, 0.210), M_STEEL, G_BED, verts=12)
        cyl('调平旋钮', 0.027, 0.018, (sx * 0.19, BY + sy * 0.19, 0.192), M_PLASTIC, G_BED, verts=12)
box('热床保温层', (0.44, 0.44, 0.012), (0, BY, 0.252), M_TAN, G_BED)
box('加热板', (0.47, 0.47, 0.018), (0, BY, 0.266), M_ALU, G_BED, bevel=0.004)
box('PEI钢板', (0.46, 0.46, 0.006), (0, BY, 0.278), M_PEI, G_BED, bevel=0.003)
BED_TOP = 0.281
grid = []
for i in range(-5, 6):  # 打印面网格线（约 46mm 间距）+ 中心十字
    w = 0.0028 if i == 0 else 0.0016
    grid.append(box('网格线', (0.45, w, 0.0014), (0, BY + i * 0.045, BED_TOP + 0.0007), M_GRID, G_BED))
    grid.append(box('网格线', (w, 0.45, 0.0014), (i * 0.045, BY, BED_TOP + 0.0007), M_GRID, G_BED))
join(grid, '热床网格', G_BED)
for sx in (-1, 1):
    box('钢板夹', (0.05, 0.02, 0.012), (sx * 0.15, BY - 0.232, 0.280), M_STEEL, G_BED)
tube('热床线缆', [(0.10, BY + 0.23, 0.262), (0.16, 0.32, 0.20), (0.14, 0.38, 0.10)],
     0.010, M_RUBBER, G_BED)

# ================= 料盘 + 耗材路径 =================
SP = (-0.20, UY, 1.245)  # 料盘中心，轴沿 X
box('料盘支架', (0.032, 0.032, 0.20), (SP[0], UY, 1.16), M_FRAME, G_SPOOL)
cyl('料盘轴', 0.014, 0.17, SP, M_STEEL, G_SPOOL, rot=(0, RY, 0), verts=16)
spin = group('料盘转动', parent=G_SPOOL, loc=SP)
def spool_part(o):  # 世界坐标建模，挂到转动组（保留世界变换）
    o.parent = spin
    bpy.context.view_layer.update()
    o.matrix_parent_inverse = spin.matrix_world.inverted()
    return o
spool_part(cyl('料盘芯', 0.046, 0.105, SP, M_SPOOL, None, rot=(0, RY, 0), verts=28))
spool_part(cyl('缠绕耗材', 0.136, 0.090, SP, M_PLA, None, rot=(0, RY, 0), verts=36))
for i in range(9):  # 缠绕纹
    spool_part(torus('耗材缠绕纹', 0.1365, 0.0022, (SP[0] - 0.040 + i * 0.010, SP[1], SP[2]),
                     M_PLA_D, None, rot=(0, RY, 0), maj_seg=36, min_seg=6))
for sx in (-1, 1):
    fx = SP[0] + sx * 0.052
    spool_part(cyl('料盘挡板', 0.150, 0.008, (fx, SP[1], SP[2]), M_SPOOL, None,
                   rot=(0, RY, 0), verts=36))
    spool_part(torus('料盘挡板边', 0.150, 0.004, (fx, SP[1], SP[2]), M_SPOOL, None,
                     rot=(0, RY, 0), maj_seg=36, min_seg=6))
    for i in range(5):  # 挡板减重孔（深色圆片示意）
        a = i * 2 * math.pi / 5 + 0.4
        spool_part(cyl('挡板孔', 0.026, 0.010,
                       (fx, SP[1] + math.cos(a) * 0.098, SP[2] + math.sin(a) * 0.098),
                       M_GROOVE, None, rot=(0, RY, 0), verts=20))
spool_part(cyl('料盘标签', 0.042, 0.010, (SP[0] - 0.054, SP[1], SP[2]), M_LABEL, None,
               rot=(0, RY, 0), verts=28))
spool_part(box('标签色条', (0.012, 0.060, 0.016), (SP[0] - 0.056, SP[1], SP[2] - 0.018), M_PLA, None))
# 耗材：料盘前下切点 → 进料口（末端深入挤出机，喷头扫动时不脱开）
tube('耗材路径', [(-0.20, -0.085, 1.175), (-0.155, -0.115, 1.045),
                  (-0.06, -0.085, 0.945), (0.0, -0.018, 0.825)], 0.0036, M_PLA, G_SPOOL)

# ================= 打印件（逐层花瓶） =================
LAYERS, LH = 26, 0.0102
def profile(t):  # t: 0 底 → 1 顶
    return 0.086 + 0.030 * math.sin(math.pi * min(t * 1.15, 1.0)) - 0.026 * t * t
torus('裙边', 0.138, 0.0045, (0, BY, BED_TOP + 0.002), M_PLA_D, G_PART,
      scale=(1, 1, 0.45), maj_seg=36, min_seg=6)
box('试挤线', (0.20, 0.008, 0.0025), (-0.10, BY - 0.195, BED_TOP + 0.0012), M_PLA, G_PART)
layer_objs = []
for k in range(LAYERS):
    t = k / (LAYERS - 1)
    r = profile(t)
    z = BED_TOP + LH * (k + 0.5)
    bead = torus('层珠', r - 0.004, 0.0062, (0, BY, z), M_PLA, G_PART, maj_seg=36, min_seg=6)
    core = cyl('层芯', r - 0.003, LH * 0.96, (0, BY, z), M_PLA, G_PART, verts=36)
    layer_objs.append(join([bead, core], '层%02d' % (k + 1), G_PART))
top_z = BED_TOP + LH * LAYERS
cyl('瓶口内腔', profile(1.0) - 0.016, 0.004, (0, BY, top_z - 0.006), M_PLA_D, G_PART, verts=36)

# ---------- 归一化 + 逐层打印动画 ----------
lib.normalize(2.6)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, 121
sc.render.fps = 24
# 所有关键帧写进同一个 Action，导出为一条「逐层打印」动画；
# 用 ACTIONS 模式导出，节点静止姿态取当前帧（完成状态），b3d.js 才能看到打印件。
ACT = bpy.data.actions.new('逐层打印')
for o in layer_objs + [G_HEAD, spin]:
    o.animation_data_create()
    o.animation_data.action = ACT
for k, o in enumerate(layer_objs):
    s = 1 + k * 4
    o.scale = (0.001, 0.001, 0.001)
    o.keyframe_insert('scale', frame=1)
    if s > 1:
        o.keyframe_insert('scale', frame=s)
    o.scale = (1, 1, 1)
    o.keyframe_insert('scale', frame=s + 4)
for f in range(1, 122, 10):  # 喷头左右扫动，首尾回中
    G_HEAD.location.x = 0.0 if f in (1, 121) else (0.025 if (f // 10) % 2 else -0.025)
    G_HEAD.keyframe_insert('location', frame=f)
spin.rotation_euler.x = 0.0
spin.keyframe_insert('rotation_euler', frame=1)
spin.rotation_euler.x = -2.4
spin.keyframe_insert('rotation_euler', frame=121)
def _all_fcurves(act):  # 兼容分槽 Action（4.4+）与旧版
    if getattr(act, 'fcurves', None):
        yield from act.fcurves
    for layer in getattr(act, 'layers', []):
        for strip in layer.strips:
            for bag in getattr(strip, 'channelbags', []) or []:
                yield from bag.fcurves
            bag = getattr(strip, 'channelbag', None)
            if bag and not callable(bag):
                yield from bag.fcurves
for fc in _all_fcurves(ACT):  # 线性插值，避免层缩放过冲
    for kp in fc.keyframe_points:
        kp.interpolation = 'LINEAR'
sc.frame_set(121)  # 静止姿态 = 打印完成（b3d.js 只读此姿态）
G_HEAD.location.x = 0.0

OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'printer.glb'))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_apply=True,
                          export_yup=True, export_cameras=False, export_lights=False,
                          export_animations=True, export_animation_mode='ACTIONS',
                          export_bake_animation=False, export_current_frame=True,
                          export_texcoords=False)
print('EXPORT', OUT, os.path.getsize(OUT))
# 预览渲染：本机无 EGL，Eevee 会崩溃，改用 Cycles CPU（仅预览，不影响 GLB）
lib.camera((3.1, -4.3, 2.1), (0.05, 0, 0.02), lens=50)
lib.lights()
sc.render.engine = 'CYCLES'
sc.cycles.samples = 24
sc.cycles.use_denoising = True
sc.view_settings.view_transform = 'Standard'
sc.render.filepath = os.path.normpath(
    os.path.join(os.path.dirname(__file__), '..', 'shots', 'printer.png'))
os.makedirs(os.path.dirname(sc.render.filepath), exist_ok=True)
bpy.ops.render.render(write_still=True)
print('RENDER', sc.render.filepath)
