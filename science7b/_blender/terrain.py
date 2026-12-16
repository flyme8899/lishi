# -*- coding: utf-8 -*-
"""第 4 章：地表形态 / 等高线地形模型（真实感解析地形，非台阶式）。

地形构成（一座岛状山地，专为五种地形部位判读而设计）：
  西峰 ~920 m、东峰 ~820 m，两峰间山脊 + 鞍部 ~540 m；
  鞍部以南山谷（等高线向高处凸）发育河流注入海中；
  东峰东南坡陡崖（等高线密集近重合），崖下为低平原；
  西北坡缓（等高线稀疏），东北丘陵、西南丘陵，海岸线围合。

尺度约定：平面 1 单位 = 2 km（模型 5.4 km × 5.4 km），
高程 1 单位 = 1000 m（垂直夸张 2 倍，教学模型惯例）；
等高距 100 m，计曲线（加粗）每 300 m 一条，海平面 z=0。

本地 DEM 评估后未采用：lishi-geo 的 _dem.js 为西北大范围粗格网、
sculta-dujiangyan 为山前平原，均无清晰的鞍部/陡崖/山谷五部位；
故用解析高度场（借等高线岛范式重写参数），保证判读特征成立。
颜色为分层设色顶点色烘焙（hypsometric + 坡度岩壁色），
等高线用 marching squares 从同一高度场提取、贴合地表成带。
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import lib
from mathutils import Vector

lib.reset()

# ---------------------------------------------------------------- 高度场
def _sig(t):
    return 0.5 + 0.5 * t / math.sqrt(1 + t * t)


def _bump(x, y, cx, cy, height, w):
    d = ((x - cx) ** 2 + (y - cy) ** 2) / (w * w)
    return height / ((1 + d) ** 2)


def valley_x(y):
    """山谷中心线（鞍部以南向南弯曲入海），河流与刻谷共用。"""
    return 0.02 - 0.16 * y + 0.05 * math.sin(2.2 * y)


def _noise(x, y):
    return (math.sin(5.1 * x + 2.3 * math.sin(3.7 * y)) * math.cos(4.3 * y + 1.9 * math.sin(2.9 * x))
            + 0.5 * math.sin(11.3 * x + 1.7) * math.cos(9.7 * y - 0.6)) / 1.5


def _ridged(x, y):
    """脊状噪声：形成山脊棱线与冲沟，避免光滑土包感。幅度 < 等高距，不造假闭合圈。"""
    total, amp, fx, fy = 0.0, 1.0, 4.6, 4.1
    for k in range(4):
        n = math.sin(fx * x + 1.8 * math.sin(fy * 0.7 * y + k)) * math.cos(fy * y + 1.6 * math.sin(fx * 0.6 * x - k))
        total += amp * (0.62 - abs(n))
        amp *= 0.52
        fx *= 2.03
        fy *= 1.97
    return total


def hfield(x, y):
    """高程（单位 = km 高程数值，即 0.92 ≈ 920 m），海平面为 0。"""
    r = math.hypot(x, y)
    th = math.atan2(y, x)
    coast_r = 1.30 + 0.14 * math.cos(3 * th + 0.7) + 0.08 * math.sin(5 * th - 1.2)
    q = (r / coast_r) ** 2
    mask = 1 / (1 + q ** 5)                       # 海岸线衰减
    land = _bump(x, y, -0.62, 0.28, 0.62, 0.52)  # 西峰
    land += _bump(x, y, 0.62, -0.12, 0.50, 0.46)  # 东峰
    # 两峰间山脊（鞍部在中点附近自然形成）
    mx, my, dx, dy = 0.0, 0.08, 1.24, -0.40
    length = math.hypot(dx, dy)
    u = ((x - mx) * dx + (y - my) * dy) / length
    v = (-(x - mx) * dy + (y - my) * dx) / length
    s = (v / 0.30) ** 2 + (u / 0.85) ** 2
    land += 0.26 / ((1 + s) * math.sqrt(1 + s))
    land += 0.17 / (1 + (r / 1.15) ** 4)          # 基座高原面
    land += _bump(x, y, 0.45, 0.72, 0.20, 0.36)   # 东北丘陵
    land += _bump(x, y, -0.85, -0.62, 0.16, 0.38)  # 西南丘陵
    land += _bump(x, y, -0.15, -0.95, 0.10, 0.50)  # 南部缓丘
    land += _bump(x, y, 0.72, -0.88, 0.09, 0.55)   # 东南崖下平原
    # 山谷：鞍部以南刻切，谷底向南降低入海
    dist = abs(x - valley_x(y))
    land -= 0.15 * _sig((0.15 - y) / 0.30) / ((1 + (dist / 0.15) ** 2) * math.sqrt(1 + (dist / 0.15) ** 2))
    # 陡崖：东峰东南坡一条近直立的错落面，等高线在此密集近重合
    sd = (x - 0.78) * 0.83 - (y + 0.42) * 0.55
    cenv = 1 / (1 + ((x - 0.85) ** 2 + (y + 0.50) ** 2) / 0.22)
    land -= 0.22 * cenv * (0.5 + 0.5 * sd / math.sqrt(sd * sd + 0.00035))
    # 微地貌：脊状噪声随高程增强（山地棱线明显、低地平缓），不破坏鞍部/谷地判读
    land += 0.034 * _ridged(x, y) * min(1.0, max(0.0, land) * 1.9)
    land += 0.010 * _noise(x, y) * min(1.0, max(0.0, land) * 2.2)
    return land * mask - 0.12 * (1 - mask)


def gradient(x, y, e=0.008):
    return ((hfield(x + e, y) - hfield(x - e, y)) / (2 * e),
            (hfield(x, y + e) - hfield(x, y - e)) / (2 * e))


# ---------------------------------------------------------------- 分层设色
# (高程 m, sRGB 色) —— 海底沙滩 → 绿 → 黄绿 →  tan → 褐 → 灰岩 → 峰顶浅灰
RAMP = [(-120, (0.42, 0.55, 0.50)), (-25, (0.62, 0.68, 0.55)),
        (0, (0.85, 0.80, 0.60)), (45, (0.45, 0.66, 0.32)),
        (200, (0.36, 0.60, 0.27)), (380, (0.55, 0.62, 0.28)),
        (540, (0.74, 0.63, 0.30)), (680, (0.72, 0.50, 0.28)),
        (800, (0.58, 0.42, 0.32)), (900, (0.72, 0.68, 0.64)),
        (1000, (0.88, 0.87, 0.84))]
ROCK = (0.48, 0.40, 0.34)


def _srgb_to_linear(c):
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)


def hypso_color(h_m, slope, x, y):
    if h_m <= RAMP[0][0]:
        col = RAMP[0][1]
    elif h_m >= RAMP[-1][0]:
        col = RAMP[-1][1]
    else:
        for (h0, c0), (h1, c1) in zip(RAMP, RAMP[1:]):
            if h0 <= h_m <= h1:
                t = (h_m - h0) / (h1 - h0)
                col = tuple(c0[i] + (c1[i] - c0[i]) * t for i in range(3))
                break
    # 陡坡露岩：坡度越大越接近岩壁色（陡崖面由此显形）
    rock_t = max(0.0, min(1.0, (slope - 0.85) / 0.9)) * 0.75 if h_m > 5 else 0.0
    col = tuple(col[i] + (ROCK[i] - col[i]) * rock_t for i in range(3))
    var = 1.0 + 0.035 * _noise(x * 2.7 + 9.0, y * 2.7 - 4.0)   # 轻微斑驳，避免塑料感
    return _srgb_to_linear(tuple(max(0.0, min(1.0, v * var)) for v in col))


def vcolor_material(name, rough=0.92):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nodes, links = m.node_tree.nodes, m.node_tree.links
    bsdf = nodes['Principled BSDF']
    vc = nodes.new('ShaderNodeVertexColor')
    vc.layer_name = 'Col'
    links.new(vc.outputs['Color'], bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value = rough
    return m


def make_mesh(name, verts, faces, material, colors=None, smooth=True):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    if colors is not None:
        attr = me.color_attributes.new(name='Col', type='FLOAT_COLOR', domain='POINT')
        for i, c in enumerate(colors):
            attr.data[i].color = (*c, 1.0)
        me.color_attributes.active_color = attr
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    lib.shade(ob, material)
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return ob


# ---------------------------------------------------------------- 地形主体
HALF = 1.35          # 平面半宽（模型 2.7 单位 = 5.4 km）
N = 168              # 网格分辨率（步长 ≈ 64 m）
BASE_Z = -0.16       # 底座顶面以下裙边落点
step = 2 * HALF / N
xs = [-HALF + i * step for i in range(N + 1)]
hs = [[hfield(xs[i], xs[j]) for j in range(N + 1)] for i in range(N + 1)]

verts, colors = [], []
for j in range(N + 1):
    for i in range(N + 1):
        x, y, h = xs[i], xs[j], hs[i][j]
        gx, gy = gradient(x, y)
        verts.append((x, y, h))
        colors.append(hypso_color(h * 1000, math.hypot(gx, gy), x, y))
faces = []
for j in range(N):
    for i in range(N):
        a = j * (N + 1) + i
        faces.append((a, a + 1, a + N + 2, a + N + 1))
# 裙边：边界下垂到底座，形成实体模型侧面（岩层色）
skirt_col = _srgb_to_linear((0.45, 0.36, 0.28))
boundary = ([(i, 0) for i in range(N + 1)] + [(N, j) for j in range(1, N + 1)]
            + [(i, N) for i in range(N - 1, -1, -1)] + [(0, j) for j in range(N - 1, 0, -1)])
skirt_start = len(verts)
for i, j in boundary:
    verts.append((xs[i], xs[j], BASE_Z))
    colors.append(skirt_col)
for k in range(len(boundary)):
    i, j = boundary[k]
    i2, j2 = boundary[(k + 1) % len(boundary)]
    faces.append((j * (N + 1) + i, skirt_start + k,
                  skirt_start + (k + 1) % len(boundary), j2 * (N + 1) + i2))
terrain = make_mesh('terrain_surface', verts, faces, vcolor_material('terrain_hypsometric'), colors)
terrain['description'] = '分层设色地表：西峰/东峰/鞍部/山谷/陡崖/平原/丘陵'
terrain['vertical_exaggeration'] = 2.0

# ---------------------------------------------------------------- 等高线带
# marching squares 提取等高线段，沿地表法线抬升成窄带（普通线/计曲线分开成节点）
def contour_segments(level):
    segs = []
    for j in range(N):
        for i in range(N):
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            vals = [hs[a][b] - level for a, b in corners]
            pts = []
            for k in range(4):
                a, b = corners[k], corners[(k + 1) % 4]
                va, vb = vals[k], vals[(k + 1) % 4]
                if (va < 0) != (vb < 0):
                    t = va / (va - vb)
                    pts.append((xs[a[0]] + (xs[b[0]] - xs[a[0]]) * t,
                                xs[a[1]] + (xs[b[1]] - xs[a[1]]) * t))
            if len(pts) == 2:
                segs.append((pts[0], pts[1]))
            elif len(pts) == 4:   # 鞍点格：按中心值配对
                c = hfield(xs[i] + step / 2, xs[j] + step / 2) - level
                pairs = [(0, 1), (2, 3)] if (vals[0] < 0) == (c < 0) else [(1, 2), (3, 0)]
                for p, q in pairs:
                    segs.append((pts[p], pts[q]))
    return segs


def ribbon_mesh(name, level_list, width, material):
    verts, faces = [], []
    for level in level_list:
        for (x0, y0), (x1, y1) in contour_segments(level):
            quad = []
            for x, y in ((x0, y0), (x1, y1)):
                gx, gy = gradient(x, y)
                nrm = Vector((-gx, -gy, 1.0)).normalized()
                centre = Vector((x, y, level)) + nrm * 0.005
                direction = Vector((x1 - x0, y1 - y0, 0.0))
                if direction.length < 1e-9:
                    direction = Vector((1, 0, 0))
                side = nrm.cross(direction.normalized()).normalized() * (width / 2)
                quad.append((centre - side, centre + side))
            base = len(verts)
            verts.extend([tuple(quad[0][0]), tuple(quad[0][1]),
                          tuple(quad[1][1]), tuple(quad[1][0])])
            faces.append((base, base + 1, base + 2, base + 3))
    ob = make_mesh(name, verts, faces, material, smooth=False)
    return ob


M_CONTOUR = lib.mat('contour_line', _srgb_to_linear((0.36, 0.27, 0.18)), 0.85)
M_INDEX = lib.mat('contour_index_line', _srgb_to_linear((0.24, 0.16, 0.10)), 0.85)
for m in (M_CONTOUR, M_INDEX):
    m.use_backface_culling = False
levels = [k / 10 for k in range(1, 10)]                    # 100..900 m
minor = [lv for lv in levels if round(lv * 10) % 3 != 0]
index = [lv for lv in levels if round(lv * 10) % 3 == 0]
contours = ribbon_mesh('contour_lines', minor, 0.0075, M_CONTOUR)
contours['contour_interval_m'] = 100
index_lines = ribbon_mesh('contour_index_lines', index, 0.013, M_INDEX)
index_lines['contour_interval_m'] = 300

# ---------------------------------------------------------------- 河流（沿山谷）
river_verts, river_faces = [], []
river_pts = []
y = 0.02
while y > -1.28:
    x = valley_x(y)
    h = hfield(x, y)
    river_pts.append((x, y, max(h, -0.004)))
    if h < -0.01:
        break
    y -= 0.045
for k, (x, y, z) in enumerate(river_pts):
    w = 0.011 + 0.016 * k / max(1, len(river_pts) - 1)     # 向下游变宽
    river_verts.extend([(x - w, y, z + 0.007), (x + w, y, z + 0.007)])
    if k:
        b = 2 * (k - 1)
        river_faces.append((b, b + 1, b + 3, b + 2))
M_RIVER = lib.mat('river', _srgb_to_linear((0.16, 0.42, 0.66)), 0.25, alpha=0.92)
river = make_mesh('river', river_verts, river_faces, M_RIVER, smooth=False)
river['description'] = '山谷河流：自鞍部以南谷地流向海洋'

# ---------------------------------------------------------------- 海平面与底座
bpy.ops.mesh.primitive_plane_add(size=2 * HALF, location=(0, 0, 0.0))
sea = bpy.context.active_object
sea.name = 'water_sea'
lib.shade(sea, lib.mat('sea_water', _srgb_to_linear((0.20, 0.46, 0.68)), 0.18, alpha=0.55))
sea['description'] = '海平面（海拔 0 m 基准）'

bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, BASE_Z - 0.045))
plinth = bpy.context.active_object
plinth.name = 'base_plinth'
plinth.scale = (2 * HALF + 0.10, 2 * HALF + 0.10, 0.09)
lib.shade(plinth, lib.mat('plinth', _srgb_to_linear((0.55, 0.47, 0.38)), 0.8))

# ---------------------------------------------------------------- 部位标记（供判读/未来 2D 同步定位）
def marker(name, x, y, color, label, elev_m):
    z = hfield(x, y)
    ob = lib.sphere(name, 0.020, loc=(x, y, z + 0.016), scale=(1, 1, 0.72),
                    m=lib.mat(name + '_mat', _srgb_to_linear(color), 0.45), seg=20, ring=12)
    ob['label'] = label
    ob['elevation_m'] = int(round(z * 1000))
    return ob


marker('marker_peak_west', -0.57, 0.26, (0.78, 0.22, 0.16), '西峰（山峰）', 920)
marker('marker_peak_east', 0.60, -0.10, (0.78, 0.22, 0.16), '东峰（山峰）', 820)
marker('marker_saddle', 0.0, 0.08, (0.90, 0.58, 0.10), '鞍部', 540)

# ---------------------------------------------------------------- 归一化与导出
lib.normalize(2.6, z_center=False)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'models', 'terrain.glb'))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.export_scene.gltf(
    filepath=OUT, export_format='GLB', export_apply=True, export_yup=True,
    export_cameras=False, export_lights=False, export_extras=True)
print('EXPORT', OUT, os.path.getsize(OUT))
for name, x, y in [('west_peak', -0.57, 0.26), ('east_peak', 0.60, -0.10),
                   ('saddle', 0.0, 0.08), ('valley', valley_x(-0.5), -0.5),
                   ('cliff_face', 0.83, -0.47), ('se_plain', 0.72, -0.88)]:
    print('FEATURE', name, round(hfield(x, y) * 1000), 'm')
import ctypes.util
if ctypes.util.find_library('EGL'):   # 无 EGL 的无头环境 Eevee 会硬崩溃，导出已完成则跳过预览
    lib.render(os.path.normpath(os.path.join(os.path.dirname(__file__), '..', 'shots', 'terrain.png')),
               cam_loc=(2.3, -3.3, 2.2), target=(0, 0, 0.05), lens=52)
else:
    print('RENDER skipped: libEGL not found')
