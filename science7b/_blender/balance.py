# -*- coding: utf-8 -*-
"""第 3 章：托盘天平（真实结构重建）。

结构：搪瓷底座 + 调平螺丝、中央立柱（叉架 + 中刀）、锥形横梁、
横梁正面 0–5 g 标尺（51 条刻线）与游码（停在 2.4 g，与课件
“砝码 50 g + 游码 2.4 g = 52.4 g”读数题对应）、指针 + 分度盘、
两端平衡螺母、三链吊盘（左盘被测物、右盘 50 g 砝码，指针居中）、
右侧砝码盒（分级砝码 + 镊子）。

节点按部件分组命名：底座 / 立柱 / 横梁 / 指针 / 标尺 / 分度盘 /
平衡螺母 / 吊盘（左吊盘、右吊盘）/ 游码 / 砝码 / 被测物，
供查看器图例与后续点选标注按名查找（父链向上匹配）。
坐标：X=横梁方向，-Y=正面，Z=向上。
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib
from mathutils import Vector

lib.reset()

# ---------- 材质 ----------
M_ENAMEL = lib.mat('enamel_base', (0.055, 0.10, 0.10), 0.32, metal=0.15)   # 黑绿搪瓷铸铁底座
M_ENAMEL2 = lib.mat('enamel_top', (0.09, 0.15, 0.145), 0.38, metal=0.15)
M_STEEL = lib.mat('steel_beam', (0.62, 0.65, 0.68), 0.30, metal=0.90)      # 镀镍钢横梁
M_STEEL_D = lib.mat('steel_dark', (0.30, 0.32, 0.35), 0.38, metal=0.85)    # 链条/刀口
M_PAN = lib.mat('steel_pan', (0.79, 0.80, 0.81), 0.26, metal=0.90)         # 不锈钢吊盘
M_BRASS = lib.mat('brass', (0.79, 0.60, 0.24), 0.28, metal=0.92)           # 砝码/平衡螺母
M_BRASS_D = lib.mat('brass_dark', (0.58, 0.43, 0.18), 0.36, metal=0.90)    # 游码
M_DIAL = lib.mat('dial_plate', (0.96, 0.95, 0.91), 0.55)                   # 分度盘/标尺面
M_INK = lib.mat('ink', (0.08, 0.09, 0.10), 0.60)                           # 刻线
M_RED = lib.mat('red_index', (0.78, 0.14, 0.11), 0.45)                     # 指针尖/游码指标线
M_WOOD = lib.mat('box_wood', (0.15, 0.085, 0.045), 0.55)                     # 砝码盒
M_VELVET = lib.mat('box_velvet', (0.32, 0.07, 0.10), 0.95)                 # 盒内衬
M_OBJ = lib.mat('measured_object', (0.42, 0.44, 0.47), 0.42, metal=0.80)   # 被测金属块

# ---------- 部件分组（命名节点） ----------
GROUPS = {}
def group(name, parent=None):
    e = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(e)
    if parent:
        e.parent = GROUPS[parent]
    GROUPS[name] = e
    return e

for _n in ('底座', '立柱', '横梁', '指针', '标尺', '分度盘', '平衡螺母',
           '吊盘', '游码', '砝码', '被测物'):
    group(_n)
group('左吊盘', '吊盘')
group('右吊盘', '吊盘')
group('砝码盒', '砝码')

def put(obj, grp):
    obj.parent = GROUPS[grp]
    return obj

# ---------- 几何工具 ----------
def slab(name, x, y, z, sx, sy, sz, m, grp, bevel=0.008, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=rot)
    o = bpy.context.active_object
    o.name = name
    o.scale = (sx, sy, sz)
    lib.shade(o, m)
    if bevel:
        md = o.modifiers.new('bv', 'BEVEL')
        md.width = bevel
        md.segments = 2
    return put(o, grp)

def cyl(name, r, depth, loc, m, grp, verts=32, r2=None, rot=(0, 0, 0)):
    o = lib.cyl(name, r, depth, loc=loc, rot=rot, m=m, verts=verts, r2=r2)
    return put(o, grp)

def rod(a, b, r, m, grp, verts=12, name='rod'):
    d = Vector(b) - Vector(a)
    o = lib.cyl(name, r, d.length, m=m, verts=verts)
    o.location = (Vector(a) + Vector(b)) / 2
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return put(o, grp)

def torus(name, loc, major, minor, m, grp, rot=(0, 0, 0), seg=28, mseg=10):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
                                     major_segments=seg, minor_segments=mseg,
                                     location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    lib.shade(o, m)
    lib.smooth(o)
    return put(o, grp)

def mesh_obj(name, verts, faces, m, grp, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    lib.shade(o, m)
    if smooth:
        lib.smooth(o)
    return put(o, grp)

def lathe(name, profile, loc, m, grp, seg=48):
    """profile: [(r, z), ...] 自下而上（可回折成盘腔），绕 Z 旋转。"""
    verts, faces = [], []
    for r, z in profile:
        for i in range(seg):
            a = 2 * math.pi * i / seg
            verts.append((r * math.cos(a), r * math.sin(a), z))
    for k in range(len(profile) - 1):
        for i in range(seg):
            j = (i + 1) % seg
            faces.append((k * seg + i, k * seg + j, (k + 1) * seg + j, (k + 1) * seg + i))
    o = mesh_obj(name, verts, faces, m, grp, smooth=True)
    o.location = loc
    return o

def prism_xz(name, profile, y0, y1, m, grp):
    """profile: [(x, z), ...] 多边形，沿 Y 拉伸。"""
    n = len(profile)
    verts = [(x, y0, z) for x, z in profile] + [(x, y1, z) for x, z in profile]
    faces = [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    return mesh_obj(name, verts, faces, m, grp)

def knurled(name, loc, r, h, m, grp, rot=(0, 0, 0), teeth=24):
    """滚花轮/螺母：交替半径的齿形棱柱（轴向 Z，再按 rot 摆放）。"""
    verts, faces = [], []
    for zz in (-h / 2, h / 2):
        for i in range(teeth * 2):
            a = math.pi * i / teeth
            rr = r if i % 2 == 0 else r * 0.90
            verts.append((rr * math.cos(a), rr * math.sin(a), zz))
    n = teeth * 2
    faces.append(tuple(range(n - 1, -1, -1)))
    faces.append(tuple(range(n, 2 * n)))
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    o = mesh_obj(name, verts, faces, m, grp)
    o.location = loc
    o.rotation_euler = rot
    return o

# ---------- 底座：搪瓷座体 + 调平螺丝 ----------
slab('底座主体', 0, 0, 0.095, 1.95, 0.80, 0.11, M_ENAMEL, '底座', bevel=0.028)
slab('底座台面', 0, 0, 0.158, 1.78, 0.66, 0.028, M_ENAMEL2, '底座', bevel=0.012)
slab('底座铭牌', 0, -0.402, 0.095, 0.36, 0.012, 0.055, M_BRASS, '底座', bevel=0.004)
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = 0.86 * sx, 0.32 * sy
        cyl('调平螺丝脚垫', 0.070, 0.018, (x, y, 0.010), M_STEEL_D, '底座', verts=28)
        cyl('调平螺丝杆', 0.020, 0.055, (x, y, 0.038), M_STEEL, '底座', verts=16)
        knurled('调平螺丝轮', (x, y, 0.052), 0.070, 0.036, M_STEEL_D, '底座')
        cyl('台面螺钉', 0.016, 0.008, (0.80 * sx, 0.26 * sy, 0.174), M_BRASS, '底座', verts=16)

# ---------- 立柱：法兰 + 锥柱 + 叉架中刀 ----------
lathe('立柱法兰', [(0.001, 0), (0.175, 0), (0.175, 0.025), (0.125, 0.07),
                   (0.095, 0.11), (0.001, 0.11)], (0, 0, 0.170), M_ENAMEL, '立柱')
cyl('立柱柱身', 0.062, 0.98, (0, 0, 0.74), M_ENAMEL, '立柱', verts=36, r2=0.047)
torus('立柱下箍', (0, 0, 0.34), 0.060, 0.011, M_BRASS, '立柱')
torus('立柱上箍', (0, 0, 1.14), 0.050, 0.010, M_BRASS, '立柱')
for sy in (-1, 1):  # 叉架两颊，夹住横梁中刀
    slab('立柱叉架', 0, 0.058 * sy, 1.285, 0.17, 0.026, 0.23, M_ENAMEL, '立柱', bevel=0.012)
cyl('中刀轴', 0.026, 0.20, (0, 0, 1.32), M_STEEL_D, '立柱', verts=20,
    rot=(math.radians(90), 0, 0))
for sy in (-1, 1):
    cyl('中刀轴帽', 0.042, 0.022, (0, 0.104 * sy, 1.32), M_BRASS, '立柱', verts=24,
        rot=(math.radians(90), 0, 0))

# ---------- 横梁：锥形梁体 + 端刀 ----------
beam_profile = [(-0.82, 1.295), (-0.20, 1.276), (0, 1.266), (0.20, 1.276),
                (0.82, 1.295), (0.82, 1.345), (0.26, 1.366), (0, 1.392),
                (-0.26, 1.366), (-0.82, 1.345)]
prism_xz('横梁主体', beam_profile, -0.028, 0.028, M_STEEL, '横梁')
slab('横梁中座', 0, 0, 1.318, 0.13, 0.072, 0.105, M_STEEL_D, '横梁', bevel=0.010)
for sx in (-1, 1):
    prism_xz('横梁端刀', [(0.72 * sx - 0.035, 1.300), (0.72 * sx + 0.035, 1.300),
                          (0.72 * sx, 1.258)], -0.020, 0.020, M_STEEL_D, '横梁')
    cyl('端刀销', 0.016, 0.15, (0.72 * sx, 0, 1.272), M_STEEL_D, '横梁', verts=16,
        rot=(math.radians(90), 0, 0))

# ---------- 标尺：横梁正面 0–5 g（每小格 0.1 g） ----------
SCALE_X0, SCALE_X1 = 0.07, 0.67          # 0 g / 5 g 刻线位置
slab('标尺面', (SCALE_X0 + SCALE_X1) / 2, -0.0315, 1.321,
     SCALE_X1 - SCALE_X0 + 0.05, 0.007, 0.040, M_DIAL, '标尺', bevel=0.002)
for k in range(51):
    x = SCALE_X0 + (SCALE_X1 - SCALE_X0) * k / 50
    h = 0.030 if k % 10 == 0 else (0.022 if k % 5 == 0 else 0.014)
    slab('标尺刻线', x, -0.0365, 1.321 - 0.020 + h / 2, 0.0028, 0.003, h,
         M_INK, '标尺', bevel=0)

# ---------- 游码：骑跨横梁，指标线对准 2.4 g ----------
RIDER_G = 2.4
rx = SCALE_X0 + (SCALE_X1 - SCALE_X0) * RIDER_G / 5.0
slab('游码前板', rx, -0.047, 1.318, 0.052, 0.010, 0.075, M_BRASS_D, '游码', bevel=0.004)
slab('游码后板', rx, 0.040, 1.322, 0.052, 0.010, 0.065, M_BRASS_D, '游码', bevel=0.004)
slab('游码桥', rx, -0.004, 1.372, 0.052, 0.096, 0.016, M_BRASS_D, '游码', bevel=0.004)
slab('游码指标线', rx, -0.0535, 1.318, 0.004, 0.003, 0.058, M_RED, '游码', bevel=0)
knurled('游码拨轮', (rx, -0.062, 1.272), 0.026, 0.020, M_BRASS, '游码',
        rot=(math.radians(90), 0, 0), teeth=18)

# ---------- 平衡螺母：梁端螺杆 + 滚花螺母 ----------
for sx in (-1, 1):
    cyl('平衡螺母螺杆', 0.014, 0.16, (0.885 * sx, 0, 1.320), M_STEEL_D, '平衡螺母',
        verts=14, rot=(0, math.radians(90), 0))
    knurled('平衡螺母轮', (0.905 * sx, 0, 1.320), 0.046, 0.052, M_BRASS, '平衡螺母',
            rot=(0, math.radians(90), 0))
    cyl('平衡螺母端帽', 0.020, 0.018, (0.968 * sx, 0, 1.320), M_BRASS_D, '平衡螺母',
        verts=16, rot=(0, math.radians(90), 0))

# ---------- 指针 + 分度盘（指针居中 = 平衡） ----------
rod((0, -0.02, 1.300), (0, -0.105, 1.300), 0.013, M_STEEL_D, '指针', name='指针臂')
prism_xz('指针针体', [(-0.016, 1.310), (0.016, 1.310), (0.005, 0.470),
                      (0, 0.438), (-0.005, 0.470)], -0.112, -0.098, M_STEEL, '指针')
prism_xz('指针红尖', [(-0.0065, 0.575), (0.0065, 0.575), (0, 0.438)],
         -0.111, -0.099, M_RED, '指针')
cyl('指针配重', 0.030, 0.020, (0, -0.105, 1.345), M_BRASS, '指针', verts=20,
    rot=(math.radians(90), 0, 0))

rod((0, -0.045, 0.425), (0, -0.088, 0.425), 0.014, M_ENAMEL, '分度盘', name='分度盘支臂')
slab('分度盘面', 0, -0.092, 0.425, 0.36, 0.014, 0.17, M_DIAL, '分度盘', bevel=0.006)
slab('分度盘框', 0, -0.086, 0.425, 0.385, 0.008, 0.195, M_BRASS_D, '分度盘', bevel=0.006)
for k in range(-4, 5):
    h = 0.085 if k == 0 else (0.062 if abs(k) == 4 else 0.045)
    slab('分度盘刻线', k * 0.036, -0.1005, 0.385 + h / 2, 0.0035, 0.003, h,
         M_RED if k == 0 else M_INK, '分度盘', bevel=0)

# ---------- 吊盘：三链悬挂的浅盘 ----------
PAN_X, PAN_Z = 0.72, 0.560               # 盘底 / 盘心
pan_profile = [(0.001, 0.004), (0.150, 0.004), (0.215, 0.018), (0.252, 0.048),
               (0.264, 0.072), (0.252, 0.070), (0.218, 0.042), (0.155, 0.024),
               (0.001, 0.020)]
def chain(a, b, grp):
    """链条：沿 a→b 排小环，环面交替转 90°。"""
    a, b = Vector(a), Vector(b)
    d = b - a
    n = max(6, int(d.length / 0.020))
    quat = d.to_track_quat('Z', 'Y')
    for i in range(n):
        p = a + d * (i + 0.5) / n
        o = torus('吊链环', tuple(p), 0.0135, 0.0036, M_STEEL_D, grp, seg=8, mseg=5)
        spin = math.radians(90) if i % 2 else 0
        from mathutils import Quaternion
        # 环面包含链向（先绕 X 立起圆环），相邻环绕链向交替转 90°，并沿链向拉长
        o.rotation_euler = (quat @ Quaternion((0, 0, 1), spin)
                            @ Quaternion((1, 0, 0), math.radians(90))).to_euler()
        o.scale = (0.82, 1.30, 1.0)

for sx, grp in ((-1, '左吊盘'), (1, '右吊盘')):
    x = PAN_X * sx
    lathe('吊盘盘体', pan_profile, (x, 0, PAN_Z), M_PAN, grp, seg=48)
    torus('吊盘盘沿', (x, 0, PAN_Z + 0.072), 0.260, 0.0075, M_PAN, grp, seg=48, mseg=8)
    top = (x, 0, 1.115)
    torus('吊盘吊环', (x, 0, 1.150), 0.030, 0.007, M_STEEL_D, grp,
          rot=(0, math.radians(90), 0), seg=20, mseg=8)
    for sy in (-1, 1):  # 吊架两腿挂在端刀销上
        rod((x, 0.062 * sy, 1.272), (x, 0.012 * sy, 1.165), 0.0085,
            M_STEEL_D, grp, name='吊盘吊架')
    for deg in (-90, 30, 150):  # 三链至盘沿
        a = math.radians(deg)
        rim = (x + 0.252 * math.cos(a), 0.252 * math.sin(a), PAN_Z + 0.068)
        chain(top, rim, grp)
        cyl('吊链耳', 0.011, 0.030, rim, M_STEEL_D, grp, verts=10)

# ---------- 被测物（左盘）与 50 g 砝码（右盘） ----------
slab('被测金属块', -PAN_X, 0, PAN_Z + 0.068, 0.25, 0.17, 0.095, M_OBJ, '被测物', bevel=0.016)

def weight(name, x, y, zbase, r, h, grp='砝码'):
    """带提钮的砝码（车削轮廓）。"""
    prof = [(0.001, 0), (r, 0), (r, h * 0.10), (r * 0.88, h * 0.62),
            (r * 0.62, h * 0.74), (r * 0.30, h * 0.78), (r * 0.30, h * 0.88),
            (r * 0.42, h * 0.94), (r * 0.30, h), (0.001, h)]
    return lathe(name, prof, (x, y, zbase), M_BRASS, grp, seg=40)

weight('砝码50g', PAN_X, 0, PAN_Z + 0.021, 0.108, 0.185)

# ---------- 砝码盒（右侧）+ 分级砝码 + 镊子 ----------
BX, BY = 1.27, -0.06
slab('砝码盒底', BX, BY, 0.022, 0.58, 0.44, 0.044, M_WOOD, '砝码盒', bevel=0.010)
slab('砝码盒衬', BX, BY, 0.048, 0.52, 0.38, 0.012, M_VELVET, '砝码盒', bevel=0.004)
for dy in (-1, 1):
    slab('砝码盒壁', BX, BY + 0.205 * dy, 0.088, 0.58, 0.030, 0.132, M_WOOD, '砝码盒', bevel=0.008)
for dx in (-1, 1):
    slab('砝码盒壁', BX + 0.275 * dx, BY, 0.088, 0.030, 0.44, 0.132, M_WOOD, '砝码盒', bevel=0.008)
lid = slab('砝码盒盖', BX, BY + 0.315, 0.360, 0.58, 0.44, 0.028, M_WOOD, '砝码盒',
           bevel=0.008, rot=(math.radians(-68), 0, 0))
slab('砝码盒盖衬', BX, BY + 0.298, 0.362, 0.52, 0.38, 0.010, M_VELVET, '砝码盒',
     bevel=0.004, rot=(math.radians(-68), 0, 0))
for i, (r, h) in enumerate([(0.082, 0.175), (0.068, 0.150), (0.056, 0.128),
                            (0.045, 0.106), (0.036, 0.088)]):
    weight(f'盒内砝码{i + 1}', BX - 0.19 + i * 0.098, BY + 0.02, 0.054, r, h, grp='砝码盒')
# 镊子：平放在底座台面右前方（夹砝码用），两臂沿 X 向、尖端朝左
for s in (-1, 1):
    slab('镊子臂', 0.52, -0.23 + 0.030 * s, 0.178, 0.36, 0.018, 0.007,
         M_STEEL, '砝码盒', bevel=0.003, rot=(0, 0, math.radians(-4 * s)))
slab('镊子柄', 0.715, -0.23, 0.180, 0.045, 0.075, 0.011, M_STEEL_D, '砝码盒', bevel=0.004)

# ---------- 互动称量：盘上分级砝码 + 枢轴分组（课件 JS 驱动） ----------
# 50 g 已在盘心；补 20/20/10/5 g 围放盘内，课件初始隐藏、点选上盘。
pan_weights = [weight('砝码20g甲', PAN_X - 0.135, 0.105, PAN_Z + 0.021, 0.082, 0.150),
               weight('砝码20g乙', PAN_X + 0.135, 0.105, PAN_Z + 0.021, 0.082, 0.150),
               weight('砝码10g', PAN_X - 0.125, -0.115, PAN_Z + 0.021, 0.068, 0.128),
               weight('砝码5g', PAN_X + 0.125, -0.115, PAN_Z + 0.021, 0.056, 0.106)]

def pivot(name, loc):
    e = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(e)
    e.location = loc
    return e

def adopt(obj, parent):
    bpy.context.view_layer.update()
    obj.parent = parent
    obj.matrix_parent_inverse = parent.matrix_world.inverted()

beam_pivot = pivot('横梁组', (0, 0, 1.300))          # 中刀支点
left_pivot = pivot('左盘组', (-PAN_X, 0, 1.272))     # 左端刀
right_pivot = pivot('右盘组', (PAN_X, 0, 1.272))     # 右端刀
for _n in ('横梁', '标尺', '游码', '平衡螺母', '指针'):
    adopt(GROUPS[_n], beam_pivot)
for _n in ('左吊盘', '被测物'):
    adopt(GROUPS[_n], left_pivot)
adopt(GROUPS['右吊盘'], right_pivot)
for _o in bpy.context.scene.objects:
    if _o.name.startswith('砝码') and _o.name[2:3].isdigit():
        adopt(_o, right_pivot)

bpy.context.view_layer.update()
lib.normalize(2.7)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'balance.glb'))
# 无贴图材质：导出时去掉 UV，减小内嵌到课件 HTML 的体积
os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_apply=True,
                          export_yup=True, export_cameras=False, export_lights=False,
                          export_texcoords=False)
print('EXPORT', OUT, os.path.getsize(OUT))
_shot = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots', 'balance.png'))
os.makedirs(os.path.dirname(_shot), exist_ok=True)
try:
    lib.render(_shot, cam_loc=(1.35, -4.8, 1.30), target=(0.05, 0, 0.0), lens=50)
except Exception as _e:
    print('RENDER skipped', _e)
