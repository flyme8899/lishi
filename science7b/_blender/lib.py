# -*- coding: utf-8 -*-
"""七下科学课件 3D 资产通用工具：清场、材质、基础体、导出与预览渲染。"""
import bpy
import math
import os
from mathutils import Vector


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x = 900
    sc.render.resolution_y = 900
    sc.render.film_transparent = True
    w = bpy.data.worlds.new('W')
    w.use_nodes = True
    bg = w.node_tree.nodes['Background']
    bg.inputs[0].default_value = (0.88, 0.90, 0.91, 1)
    bg.inputs[1].default_value = 0.55
    sc.world = w


def mat(name, color, rough=0.55, metal=0.0, alpha=1.0, emit=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (*color, alpha)
    bsdf.inputs['Roughness'].default_value = rough
    bsdf.inputs['Metallic'].default_value = metal
    if 'Alpha' in bsdf.inputs:
        bsdf.inputs['Alpha'].default_value = alpha
    if alpha < 1.0:
        m.blend_method = 'BLEND'
        m.use_backface_culling = False
    if emit:
        bsdf.inputs['Emission Color'].default_value = (*emit, 1)
        bsdf.inputs['Emission Strength'].default_value = 0.6
    return m


def shade(obj, m):
    obj.data.materials.clear()
    obj.data.materials.append(m)
    return obj


def smooth(obj, angle=math.radians(50)):
    for p in obj.data.polygons:
        p.use_smooth = True
    mod = obj.modifiers.new('wn', 'WEIGHTED_NORMAL') if False else None
    return obj


def cyl(name, r, depth, loc=(0, 0, 0), rot=(0, 0, 0), verts=40, m=None, r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    if m:
        shade(o, m)
    return o


def sphere(name, r, loc=(0, 0, 0), scale=(1, 1, 1), m=None, seg=32, ring=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=ring, radius=r, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    if m:
        shade(o, m)
    return o


def cube(name, size, loc=(0, 0, 0), m=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=size, location=loc, rotation=rot)
    o = bpy.context.active_object
    o.name = name
    if m:
        shade(o, m)
    return o


def look_at(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def camera(loc, target=(0, 0, 0), lens=60):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.active_object
    look_at(c, target)
    c.data.lens = lens
    bpy.context.scene.camera = c
    return c


def lights():
    bpy.ops.object.light_add(type='AREA', location=(3.2, -3.4, 4.2))
    k = bpy.context.active_object
    k.data.energy = 120
    k.data.size = 4
    look_at(k, (0, 0, 0.6))
    bpy.ops.object.light_add(type='AREA', location=(-3.6, -1.6, 2.2))
    f = bpy.context.active_object
    f.data.energy = 55
    f.data.size = 5
    look_at(f, (0, 0, 0.6))
    bpy.ops.object.light_add(type='AREA', location=(0.4, 3.6, 2.8))
    r = bpy.context.active_object
    r.data.energy = 60
    r.data.size = 4
    look_at(r, (0, 0, 0.6))


def normalize(target_size=2.0, z_center=True):
    """把场景内所有网格按最大边归一化到 target_size，并落到底部对齐原点。"""
    objs = [o for o in bpy.context.scene.objects if o.type == 'MESH']
    if not objs:
        return
    mins = Vector((1e9, 1e9, 1e9))
    maxs = Vector((-1e9, -1e9, -1e9))
    for o in objs:
        for c in o.bound_box:
            p = o.matrix_world @ Vector(c)
            for i in range(3):
                mins[i] = min(mins[i], p[i])
                maxs[i] = max(maxs[i], p[i])
    size = max(maxs - mins)
    s = target_size / size if size else 1
    center = (mins + maxs) / 2
    for o in bpy.context.scene.objects:
        if o.parent is None:
            o.location = (o.location - center) * s
            o.scale = o.scale * s
    if z_center:
        bpy.context.view_layer.update()
        zs = []
        for o in objs:
            for c in o.bound_box:
                zs.append((o.matrix_world @ Vector(c)).z)
        dz = -(min(zs) + max(zs)) / 2
        for o in bpy.context.scene.objects:
            if o.parent is None:
                o.location.z += dz


def export(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    bpy.ops.export_scene.gltf(
        filepath=path,
        export_format='GLB',
        export_apply=True,
        export_yup=True,
        export_cameras=False,
        export_lights=False,
    )
    print('EXPORT', path, os.path.getsize(path))


def render(path, cam_loc=(2.6, -3.6, 2.2), target=(0, 0, 0), lens=62, samples=32):
    camera(cam_loc, target, lens)
    lights()
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.eevee.taa_render_samples = samples
    sc.view_settings.view_transform = 'Standard'
    sc.view_settings.look = 'None'
    sc.render.filepath = path
    sc.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)
    print('RENDER', path)