"""Photographic look pass for the exact imported Ak Bulut site."""

import bpy
import math
import random
from pathlib import Path
from mathutils import Vector

root=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor/output/blender-exterior')
scene=bpy.context.scene

# Keep the exact scene geometry and camera direction; reframe it like the
# supplied reference photograph through lens shift and a small dolly.
camera=scene.camera
target=Vector((22,56,0))
camera.location=target+(camera.location-target)*.90
camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
camera.data.shift_x=-.085

sun=bpy.data.objects['AKB midday sun'].data
sun.energy=2.2
sun.angle=math.radians(1.2)
background=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
background.inputs['Strength'].default_value=.105
scene.view_settings.exposure=-1.8

# The imported tree canopy carries original per-vertex colours. Darken the
# foliage without changing a single tree position or silhouette.
canopy=bpy.data.materials.get('surface-262')
if canopy:
    nodes=canopy.node_tree.nodes;links=canopy.node_tree.links
    bsdf=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
    original=bsdf.inputs['Base Color'].links[0]
    tint=nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1
    tint.inputs[2].default_value=(.48,.58,.44,1)
    links.new(original.from_socket,tint.inputs[1]);links.new(tint.outputs['Color'],bsdf.inputs['Base Color'])
    bsdf.inputs['Roughness'].default_value=.88

for material in bpy.data.materials:
    if not material.name.lower().startswith('asphalt'):continue
    nodes=material.node_tree.nodes;links=material.node_tree.links
    bsdf=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
    source=bsdf.inputs['Base Color'].links[0]
    grade=nodes.new('ShaderNodeHueSaturation')
    grade.inputs['Saturation'].default_value=.22
    grade.inputs['Value'].default_value=.87
    links.new(source.from_socket,grade.inputs['Color'])
    links.new(grade.outputs['Color'],bsdf.inputs['Base Color'])

desert=bpy.data.materials['AKB_REALISTIC_DESERT_SAND']
ramp=next(n for n in desert.node_tree.nodes if n.type=='VALTORGB')
ramp.color_ramp.elements[0].color=(.30,.21,.13,1)
ramp.color_ramp.elements[1].color=(.60,.45,.29,1)

def shrub_material(name,color):
    mat=bpy.data.materials.new(name);mat.diffuse_color=(*color,1);mat.use_nodes=True
    bsdf=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    bsdf.inputs['Base Color'].default_value=(*color,1)
    bsdf.inputs['Roughness'].default_value=1
    return mat

materials=[
    shrub_material('Desert sage clumps',(.17,.18,.09)),
    shrub_material('Dry brush clumps',(.27,.25,.13)),
    shrub_material('Sandstone pebbles',(.36,.29,.19)),
]

# Sparse real geometry gives the surrounding sand the irregular silhouettes
# seen in the reference. No scatter enters the factory perimeter or rail bed.
rng=random.Random(31720)
vertices=[];faces=[];material_ids=[]
for index in range(8400):
    x=rng.uniform(-640,650);y=rng.uniform(-405,520)
    if -225<x<180 and -85<y<235:continue
    if abs(y-53)<6 or abs(y+49)<7:continue
    kind=rng.choices((0,1,2),weights=(3,4,3))[0]
    radius=rng.uniform(.24,.95) if kind<2 else rng.uniform(.18,.55)
    height=rng.uniform(.18,.68) if kind<2 else rng.uniform(.08,.30)
    phase=rng.random()*math.tau
    base=len(vertices)
    for corner in range(5):
        angle=phase+corner*math.tau/5
        stretch=rng.uniform(.75,1.25)
        vertices.append((x+math.cos(angle)*radius*stretch,y+math.sin(angle)*radius*stretch,-.66))
    vertices.append((x+rng.uniform(-.14,.14),y+rng.uniform(-.14,.14),-.66+height))
    for corner in range(5):
        faces.append((base+corner,base+(corner+1)%5,base+5))
        material_ids.append(kind)

mesh=bpy.data.meshes.new('Sparse desert vegetation and stones')
mesh.from_pydata(vertices,[],faces);mesh.update()
object=bpy.data.objects.new('Sparse desert vegetation and stones',mesh)
scene.collection.objects.link(object)
for material in materials:mesh.materials.append(material)
for polygon,kind in zip(mesh.polygons,material_ids):polygon.material_index=kind
print(f'@@SCATTER@@ clumps={len(vertices)//6} faces={len(faces)}',flush=True)

scene.cycles.samples=64
scene.cycles.adaptive_threshold=.018
scene.render.filepath=str(root/'akbulut-exterior-blender-approval.png')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'akbulut-exterior-approval.blend'))
bpy.ops.render.render(write_still=True)
print(f'@@RENDER@@ {scene.render.filepath}',flush=True)
