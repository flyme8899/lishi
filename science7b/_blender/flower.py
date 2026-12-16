# -*- coding: utf-8 -*-
"""桃花结构模型（Prunus persica，依据真实桃花结构）。

结构：短花柄 + 杯状花筒（花托/萼筒）+ 5 枚萼片 + 5 枚粉红花瓣
（先端微凹、放射状脉纹）+ 约 30 枚雄蕊（三轮，花丝+两裂花药）
+ 1 枚雌蕊（半透明子房内含 2 枚胚珠、花柱、单柱头）。

节点按教材图例命名（花瓣/萼片/雄蕊/雌蕊/花托 为分组空节点，
子节点如 花瓣1、雄蕊-花药、雌蕊-子房），材质同名，
供查看器图例 chip / 点击拾取按名称前缀联动高亮。
"""
import bpy
import bmesh
import math
import os
import sys

from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(__file__))
import lib

lib.reset()


# ---------------------------------------------------------------- 颜色/材质
def srgb(c):
    """sRGB 0..1 三元组 -> 线性（Blender Principled 输入为线性）。"""
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92
                 for x in c)


def mat(name, color, rough=0.55, alpha=1.0, emit=None, emit_strength=0.05):
    m = lib.mat(name, srgb(color), rough, alpha=alpha)
    if emit:
        bsdf = m.node_tree.nodes['Principled BSDF']
        bsdf.inputs['Emission Color'].default_value = (*srgb(emit), 1)
        bsdf.inputs['Emission Strength'].default_value = emit_strength
    return m


def make_texture(name, w, h, fn):
    """fn(u, v) -> (r, g, b) sRGB 数组（v=0 为贴图底部）。

    写成真实 PNG 文件再载入：本机 Blender 对 GENERATED 图像的 glTF
    导出会得到黑图，FILE 图像则正常（已实测）。
    """
    import struct
    import tempfile
    import zlib

    import numpy as np
    uu, vv = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    rgb = np.stack([np.clip(c, 0, 1) for c in fn(uu, vv)], axis=-1)
    px = (rgb[::-1] * 255 + 0.5).astype(np.uint8)   # PNG 首行为贴图顶部
    raw = b''.join(b'\x00' + row.tobytes() for row in px)

    def chunk(tag, data):
        return (struct.pack('>I', len(data)) + tag + data
                + struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF))

    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 9))
           + chunk(b'IEND', b''))
    path = os.path.join(tempfile.mkdtemp(prefix='flower_tex_'), name + '.png')
    with open(path, 'wb') as f:
        f.write(png)
    img = bpy.data.images.load(path)
    img.name = name
    img.colorspace_settings.name = 'sRGB'
    return img


def tex_mat(name, img, rough=0.5, emit=None, emit_strength=0.04):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Roughness'].default_value = rough
    tex = m.node_tree.nodes.new('ShaderNodeTexImage')
    tex.image = img
    m.node_tree.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    if emit:
        bsdf.inputs['Emission Color'].default_value = (*srgb(emit), 1)
        bsdf.inputs['Emission Strength'].default_value = emit_strength
    return m


def _mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def petal_texture(u, v):
    """u 沿瓣长（0 基部爪 -> 1 先端），v 横向。基部深玫红 -> 先端浅粉，
    放射脉纹深一号。"""
    import numpy as np
    deep = (0.76, 0.28, 0.42)
    mid = (0.94, 0.52, 0.62)
    pale = (0.98, 0.70, 0.76)
    t1 = np.clip(u / 0.45, 0, 1) ** 0.8
    t2 = np.clip((u - 0.45) / 0.55, 0, 1)
    rgb = [deep[i] + (mid[i] - deep[i]) * t1 for i in range(3)]
    rgb = [rgb[i] + (pale[i] - rgb[i]) * t2 for i in range(3)]
    # 瓣缘略浅、中肋带略深
    edge = np.abs(v - 0.5) * 2
    rgb = [c + (0.05 * edge ** 2) * (1 - u * 0.5) for c in rgb]
    # 脉纹：自基部中心扇形放射
    vein = np.zeros_like(u)
    for s, amp in ((-0.44, 0.55), (-0.32, 0.75), (-0.21, 0.9), (-0.10, 1.0),
                   (0.0, 1.15), (0.10, 1.0), (0.21, 0.9), (0.32, 0.75),
                   (0.44, 0.55)):
        vc = 0.5 + s * (u ** 1.3)
        wdt = 0.004 + 0.009 * (1 - u) + (0.004 if s == 0 else 0)
        vein += amp * np.exp(-((v - vc) / wdt) ** 2)
    vein *= np.clip(u / 0.08, 0, 1) * np.clip((1 - u) / 0.10, 0, 1)
    vein = np.clip(vein, 0, 1.2)
    vein_col = (0.52, 0.10, 0.30)
    rgb = [rgb[i] + (vein_col[i] - rgb[i]) * vein * 0.42 for i in range(3)]
    # 细腻色斑，避免塑料感
    blotch = 0.018 * np.sin(u * 37 + np.sin(v * 23) * 3) \
        + 0.012 * np.sin(v * 61 + u * 17)
    return tuple(np.clip(c + blotch, 0, 1) for c in rgb)


def sepal_texture(u, v):
    import numpy as np
    base = (0.24, 0.38, 0.16)
    tip = (0.42, 0.40, 0.20)
    t = u ** 1.2
    rgb = [base[i] + (tip[i] - base[i]) * t for i in range(3)]
    edge = np.abs(v - 0.5) * 2
    red = (0.48, 0.26, 0.18)                      # 萼缘带红褐
    rgb = [rgb[i] + (red[i] - rgb[i]) * (edge ** 3) * 0.55 for i in range(3)]
    vein = np.exp(-((v - 0.5) / 0.02) ** 2) * (1 - u * 0.6)
    rgb = [c + 0.07 * vein for c in rgb]
    return tuple(np.clip(c, 0, 1) for c in rgb)


def hypanthium_texture(u, v):
    """u 环绕一周，v 沿剖面（0 外侧基部 -> ~0.55 筒口 -> 1 内侧筒底）。"""
    import numpy as np
    stops = [(0.0, (0.34, 0.40, 0.20)), (0.35, (0.46, 0.36, 0.20)),
             (0.55, (0.58, 0.34, 0.26)), (0.68, (0.62, 0.46, 0.34)),
             (1.0, (0.55, 0.52, 0.30))]
    rgb = [np.zeros_like(u) for _ in range(3)]
    for (v0, c0), (v1, c1) in zip(stops, stops[1:]):
        t = np.clip((v - v0) / (v1 - v0), 0, 1)
        seg = ((v >= v0) & (v <= v1)).astype(float)
        for i in range(3):
            rgb[i] += seg * (c0[i] + (c1[i] - c0[i]) * t)
    streak = 0.035 * np.sin(u * math.pi * 2 * 30 + 2.5 * np.sin(v * 9)) \
        + 0.02 * np.sin(u * math.pi * 2 * 7)
    return tuple(np.clip(c + streak, 0, 1) for c in rgb)


M_PET = tex_mat('花瓣', make_texture('petal_tex', 512, 256, petal_texture),
                rough=0.46, emit=(0.85, 0.35, 0.45), emit_strength=0.035)
M_SEP = tex_mat('萼片', make_texture('sepal_tex', 256, 128, sepal_texture),
                rough=0.62)
M_HYP = tex_mat('花托', make_texture('hypanthium_tex', 256, 128,
                                     hypanthium_texture), rough=0.58)
M_PED = mat('花柄', (0.32, 0.38, 0.20), 0.72)
M_NEC = mat('花托-蜜腺', (0.72, 0.58, 0.28), 0.45)
M_FIL = mat('雄蕊-花丝', (0.96, 0.80, 0.82), 0.52)
M_ANT = mat('雄蕊-花药', (0.86, 0.38, 0.13), 0.62)
M_OVA = mat('雌蕊-子房', (0.55, 0.68, 0.34), 0.34, alpha=0.58)
M_OVU = mat('雌蕊-胚珠', (0.95, 0.90, 0.72), 0.42)
M_STY = mat('雌蕊-花柱', (0.58, 0.70, 0.38), 0.50)
M_STG = mat('雌蕊-柱头', (0.78, 0.78, 0.50), 0.78)


# ---------------------------------------------------------------- 分组节点
def group(name):
    e = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(e)
    return e


G_PET, G_SEP, G_STA, G_PIS, G_REC = (group('花瓣'), group('萼片'),
                                     group('雄蕊'), group('雌蕊'), group('花托'))


def adopt(obj, parent):
    obj.parent = parent
    if obj.type == 'MESH':
        obj.data.name = obj.name      # 拾取返回的 Mesh 名与节点名一致
    return obj


def smoothstep(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- 几何工具
def blade(name, length, half_width, material, notch=0.0, cup=0.35,
          arch=0.16, pointed=False, ruffle=0.0):
    """参数化瓣片：沿 +X 生长，Y 横向，Z 上。倒卵形、基部收成爪，
    先端圆钝（notch>0 时中央微凹，桃花瓣特征），横向内凹成瓢状。"""
    NU, NV = 30, 20
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new('UVMap')
    grid, uvs = [], {}
    for i in range(NU + 1):
        u = i / NU
        shape = math.sin(math.pi * (0.05 + 0.78 * u ** 0.9)) ** 0.7
        if pointed:
            shape *= 1 - 0.88 * smoothstep(0.68, 1.0, u)
        w = half_width * shape
        row = []
        for j in range(NV + 1):
            v = j / NV * 2 - 1
            x = u * length
            x -= length * (0.30 if not pointed else 0.10) \
                * (v ** 2) * smoothstep(0.5, 1.0, u)          # 先端圆钝
            x -= notch * length * math.exp(-(v / 0.16) ** 2) \
                * smoothstep(0.72, 1.0, u)                     # 先端微凹
            y = v * w
            z = arch * length * math.sin(u * math.pi * 0.78)
            z += cup * half_width * (v ** 2) * (0.25 + 0.75 * u)
            z -= 0.018 * math.exp(-(v / 0.13) ** 2) * u        # 中肋沟
            z += ruffle * math.sin(v * 8.0 + u * 5.0) * u ** 3 * abs(v)
            vert = bm.verts.new((x, y, z))
            uvs[vert] = (u, (v + 1) / 2)
            row.append(vert)
        grid.append(row)
    for i in range(NU):
        for j in range(NV):
            face = bm.faces.new((grid[i][j], grid[i + 1][j],
                                 grid[i + 1][j + 1], grid[i][j + 1]))
            for loop in face.loops:
                loop[uv_layer].uv = uvs[loop.vert]
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    lib.shade(ob, material)
    sol = ob.modifiers.new('sol', 'SOLIDIFY')
    sol.thickness = 0.009
    sol.offset = 0.0
    for p in me.polygons:
        p.use_smooth = True
    return ob


def place(obj, base, azimuth_deg, tilt_deg, roll_deg=0.0):
    """把 +X 生长方向摆到方位角/仰角（tilt 自水平面起算）。"""
    a, t = math.radians(azimuth_deg), math.radians(tilt_deg)
    length_dir = Vector((math.cos(a) * math.cos(t),
                         math.sin(a) * math.cos(t), math.sin(t)))
    width_dir = Vector((-math.sin(a), math.cos(a), 0))
    normal = length_dir.cross(width_dir)
    if roll_deg:
        q = Matrix.Rotation(math.radians(roll_deg), 3, length_dir)
        width_dir, normal = q @ width_dir, q @ normal
    obj.matrix_world = Matrix((
        (length_dir.x, width_dir.x, normal.x, base[0]),
        (length_dir.y, width_dir.y, normal.y, base[1]),
        (length_dir.z, width_dir.z, normal.z, base[2]),
        (0, 0, 0, 1)))
    return obj


def lathe(name, profile, material, seg=56, radius_mod=None):
    """绕 Z 轴旋转剖面 [(r, z), ...]；UV: u 环绕，v 沿剖面。"""
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new('UVMap')
    rings, uvs = [], {}
    for j, (r, z) in enumerate(profile):
        ring = []
        for i in range(seg + 1):
            th = i / seg * math.pi * 2
            rr = r * (radius_mod(th, j) if radius_mod else 1.0)
            vert = bm.verts.new((rr * math.cos(th), rr * math.sin(th), z))
            uvs[vert] = (i / seg, j / (len(profile) - 1))
            ring.append(vert)
        rings.append(ring)
    for j in range(len(profile) - 1):
        for i in range(seg):
            face = bm.faces.new((rings[j][i], rings[j][i + 1],
                                 rings[j + 1][i + 1], rings[j + 1][i]))
            for loop in face.loops:
                loop[uv_layer].uv = uvs[loop.vert]
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    lib.shade(ob, material)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def tube_mesh(name, curves, material, sides=6):
    """多条弯曲细管合并为一个网格（花丝）。curves: [(采样点列, r0, r1)]"""
    verts, faces = [], []
    for pts, r0, r1 in curves:
        base_idx = len(verts)
        for k, p in enumerate(pts):
            t = k / (len(pts) - 1)
            tangent = (pts[min(k + 1, len(pts) - 1)]
                       - pts[max(k - 1, 0)]).normalized()
            ref = Vector((0, 0, 1)) if abs(tangent.z) < 0.9 \
                else Vector((1, 0, 0))
            n1 = tangent.cross(ref).normalized()
            n2 = tangent.cross(n1)
            r = r0 + (r1 - r0) * t
            for s in range(sides):
                ang = s / sides * math.pi * 2
                verts.append(tuple(p + r * (math.cos(ang) * n1
                                            + math.sin(ang) * n2)))
        for k in range(len(pts) - 1):
            for s in range(sides):
                a = base_idx + k * sides + s
                b = base_idx + k * sides + (s + 1) % sides
                faces.append((a, b, b + sides, a + sides))
        tip_idx = len(verts)                       # 末端封口
        verts.append(tuple(pts[-1]))
        last = base_idx + (len(pts) - 1) * sides
        for s in range(sides):
            faces.append((last + s, last + (s + 1) % sides, tip_idx))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    lib.shade(ob, material)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def ellipsoid_mesh(name, items, material, seg=12, rings=8):
    """多个椭球合并为一个网格（花药两裂片）。items: [(中心, 半径三元组,
    (轴1, 轴2, 轴3))]"""
    verts, faces = [], []
    for center, radii, axes in items:
        base_idx = len(verts)
        for j in range(rings + 1):
            phi = j / rings * math.pi
            for i in range(seg + 1):
                th = i / seg * math.pi * 2
                d = Vector((math.sin(phi) * math.cos(th),
                            math.sin(phi) * math.sin(th), math.cos(phi)))
                p = center + sum((d[k] * radii[k] * axes[k] for k in range(3)),
                                 Vector())
                verts.append(tuple(p))
        for j in range(rings):
            for i in range(seg):
                a = base_idx + j * (seg + 1) + i
                faces.append((a, a + 1, a + seg + 2, a + seg + 1))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    lib.shade(ob, material)
    for p in me.polygons:
        p.use_smooth = True
    return ob


# ---------------------------------------------------------------- 花柄/花托
# 短花柄（桃花近无柄，花柄很短），微弯
ped_pts = [Vector((0.012 * math.sin(z * 2.2), 0, z))
           for z in (0.12, 0.26, 0.40, 0.54)]
adopt(tube_mesh('花柄', [(ped_pts, 0.052, 0.044)], M_PED, sides=14), G_REC)

# 杯状花筒：外壁上行 -> 筒口微卷 -> 内壁下行至筒底
hyp_profile = [
    (0.001, 0.50), (0.055, 0.52), (0.105, 0.56), (0.160, 0.64),
    (0.212, 0.75), (0.250, 0.87), (0.272, 0.96), (0.284, 1.005),
    (0.268, 1.012), (0.244, 0.96), (0.205, 0.875), (0.150, 0.805),
    (0.080, 0.762), (0.001, 0.748),
]
adopt(lathe('花托-花筒', hyp_profile, M_HYP, seg=64,
            radius_mod=lambda th, j: 1 + 0.018 * math.cos(5 * th + 0.6)
            * smoothstep(3, 7, j) * (1 - smoothstep(8, 12, j))), G_REC)

# 筒底蜜腺环
adopt(lathe('花托-蜜腺环',
            [(0.085, 0.752), (0.130, 0.762), (0.148, 0.788),
             (0.132, 0.806), (0.092, 0.800), (0.085, 0.752)],
            M_NEC, seg=48), G_REC)

# ---------------------------------------------------------------- 萼片 5 枚
for k in range(5):
    az = 90 + 36 + 72 * k                       # 与花瓣互生（错开 36°）
    a = math.radians(az)
    sep = blade(f'萼片{k + 1}', 0.42, 0.125, M_SEP, cup=0.55, arch=0.05,
                pointed=True)
    place(sep, (0.255 * math.cos(a), 0.255 * math.sin(a), 0.975),
          az, -34 + 4 * math.sin(k * 2.1), roll_deg=3 * math.sin(k * 1.7))
    adopt(sep, G_SEP)

# ---------------------------------------------------------------- 花瓣 5 枚
for k in range(5):
    az = 90 + 72 * k
    a = math.radians(az)
    pet = blade(f'花瓣{k + 1}', 0.96 + 0.03 * math.sin(k * 2.4), 0.41, M_PET,
                notch=0.045, cup=0.32, arch=0.10, ruffle=0.016)
    place(pet, (0.225 * math.cos(a), 0.225 * math.sin(a), 0.985),
          az, 19 + 4 * math.sin(k * 1.9 + 1.0), roll_deg=4 * math.sin(k * 2.7))
    adopt(pet, G_PET)

# ---------------------------------------------------------------- 雄蕊约 30 枚
fil_curves, anther_items = [], []
rings = [(10, 0.228, 0.935, 0.63, 41), (10, 0.192, 0.905, 0.58, 30),
         (10, 0.152, 0.875, 0.52, 19)]
idx = 0
for ring_no, (count, r_base, z_base, length, tilt) in enumerate(rings):
    for k in range(count):
        az = math.radians(k * 360 / count + ring_no * 18
                          + 5 * math.sin(idx * 2.39))
        radial = Vector((math.cos(az), math.sin(az), 0))
        tangent = Vector((-math.sin(az), math.cos(az), 0))
        jitter = math.sin(idx * 1.71)
        L = length * (1 + 0.07 * jitter)
        tlt = math.radians(tilt + 5 * math.sin(idx * 2.13))
        base = radial * r_base + Vector((0, 0, z_base))
        ctrl = base + Vector((0, 0, L * 0.78)) + radial * (L * 0.04)
        tip = base + radial * (math.sin(tlt) * L) \
            + Vector((0, 0, math.cos(tlt) * L))
        pts = []
        for s in range(10):                     # 二次贝塞尔：花丝上弯外倾
            t = s / 9
            pts.append((1 - t) ** 2 * base + 2 * (1 - t) * t * ctrl
                       + t ** 2 * tip)
        fil_curves.append((pts, 0.0085, 0.0052))
        # 花药：两裂片并列，长轴沿花丝末端方向
        axis1 = (tip - ctrl).normalized()
        axis2 = tangent
        axis3 = axis1.cross(axis2).normalized()
        axis2 = axis3.cross(axis1).normalized()
        for side in (-1, 1):
            center = tip + axis1 * 0.030 + axis2 * (side * 0.0165)
            anther_items.append((center, (0.040, 0.0165, 0.0155),
                                 (axis1, axis2, axis3)))
        idx += 1
adopt(tube_mesh('雄蕊-花丝', fil_curves, M_FIL, sides=6), G_STA)
adopt(ellipsoid_mesh('雄蕊-花药', anther_items, M_ANT), G_STA)
print('STAMENS', idx)

# ---------------------------------------------------------------- 雌蕊 1 枚
ovary_profile = [
    (0.001, 0.745), (0.058, 0.785), (0.098, 0.855), (0.117, 0.955),
    (0.110, 1.045), (0.086, 1.115), (0.052, 1.165), (0.028, 1.195),
]
adopt(lathe('雌蕊-子房', ovary_profile, M_OVA, seg=48), G_PIS)
for k, dx in enumerate((-0.046, 0.046)):        # 桃花子房 1 室 2 胚珠
    ovu = lib.sphere(f'雌蕊-胚珠{k + 1}', 0.047, loc=(dx, 0, 0.95),
                     scale=(0.82, 0.82, 1.28), m=M_OVU, seg=20, ring=14)
    ovu.rotation_euler = (0, math.radians(-10 if dx < 0 else 10), 0)
    adopt(ovu, G_PIS)
style = lib.cyl('雌蕊-花柱', 0.0165, 0.38, loc=(0, 0, 1.37), m=M_STY,
                verts=16, r2=0.0135)
adopt(style, G_PIS)
stigma = lib.sphere('雌蕊-柱头', 0.034, loc=(0, 0, 1.575),
                    scale=(1.25, 1.25, 0.72), m=M_STG, seg=20, ring=12)
adopt(stigma, G_PIS)

# ---------------------------------------------------------------- 导出/预览
bpy.context.view_layer.update()
lib.normalize(2.0)
OUT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..',
                                    'models', 'peach_flower.glb'))
lib.export(OUT)
shot = os.environ.get('FLOWER_SHOT') or os.path.normpath(
    os.path.join(os.path.dirname(__file__), '..', 'shots', 'peach_flower.png'))
os.makedirs(os.path.dirname(shot), exist_ok=True)
if os.environ.get('FLOWER_RENDER') == '1' or os.environ.get('DISPLAY'):
    lib.render(shot, cam_loc=(0.55, -3.35, 2.05), target=(0, 0, 0.02), lens=70)
else:  # 无显示/EGL 的 headless 环境 Eevee 会原生 abort，GLB 导出不受影响
    print('RENDER SKIPPED (no DISPLAY; set FLOWER_RENDER=1 to force)')
print('NODES', [o.name for o in bpy.context.scene.objects])
