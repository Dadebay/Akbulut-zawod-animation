"""Final texture and framing pass for the user approval image."""

import bpy
import math
import random
from pathlib import Path
from mathutils import Vector

root=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor')
output=root/'output/blender-exterior'
scene=bpy.context.scene

camera=scene.camera
target=Vector((22,56,0))
camera.location=target+(camera.location-target)*.93
camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
camera.data.shift_x-=.095

sun=bpy.data.objects['AKB midday sun'].data
sun.energy=2.45
background=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
background.inputs['Strength'].default_value=.17
scene.view_settings.exposure=-1.95

# Aerial rock/soil photography is sampled as a repeating ground texture only.
# Geometry and railway coordinates remain those of the imported glTF model.
desert=bpy.data.materials['AKB_REALISTIC_DESERT_SAND']
nodes=desert.node_tree.nodes;links=desert.node_tree.links
bsdf=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
original=bsdf.inputs['Base Color'].links[0]
coordinates=nodes.new('ShaderNodeTexCoord')
mapping=nodes.new('ShaderNodeVectorMath');mapping.operation='SCALE';mapping.inputs['Scale'].default_value=.026
links.new(coordinates.outputs['Object'],mapping.inputs['Vector'])
image=nodes.new('ShaderNodeTexImage')
image.image=bpy.data.images.load(str(root/'public/textures/pbr/aerial_grass_rock_diff.jpg'),check_existing=True)
image.extension='REPEAT'
links.new(mapping.outputs['Vector'],image.inputs['Vector'])
desaturate=nodes.new('ShaderNodeHueSaturation')
desaturate.inputs['Saturation'].default_value=.18
desaturate.inputs['Value'].default_value=.93
links.new(image.outputs['Color'],desaturate.inputs['Color'])
tint=nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1
tint.inputs[2].default_value=(.95,.72,.52,1)
links.new(desaturate.outputs['Color'],tint.inputs[1])
blend=nodes.new('ShaderNodeMixRGB');blend.blend_type='MIX';blend.inputs[0].default_value=.66
links.new(original.from_socket,blend.inputs[1]);links.new(tint.outputs['Color'],blend.inputs[2])
links.new(blend.outputs['Color'],bsdf.inputs['Base Color'])

# Larger scattered shrubs and stones break up the otherwise perfectly flat
# empty land. Keep a large exclusion around the factory and all rail lines.
rng=random.Random(77091)
verts=[];faces=[];indices=[]
for i in range(3600):
    x=rng.uniform(-640,650);y=rng.uniform(-400,520)
    if -225<x<180 and -85<y<235:continue
    if abs(y-53)<8 or abs(y+49)<9:continue
    kind=rng.choices((0,1,2),weights=(4,4,2))[0]
    radius=rng.uniform(.65,2.2) if kind<2 else rng.uniform(.4,1.25)
    height=rng.uniform(.18,.8) if kind<2 else rng.uniform(.15,.55)
    base=len(verts);phase=rng.random()*math.tau
    for corner in range(6):
        a=phase+corner*math.tau/6;stretch=rng.uniform(.65,1.35)
        verts.append((x+math.cos(a)*radius*stretch,y+math.sin(a)*radius*stretch,-.66))
    verts.append((x+rng.uniform(-.2,.2),y+rng.uniform(-.2,.2),-.66+height))
    for corner in range(6):faces.append((base+corner,base+(corner+1)%6,base+6));indices.append(kind)
mesh=bpy.data.meshes.new('Desert broad vegetation and rubble')
mesh.from_pydata(verts,[],faces);mesh.update()
obj=bpy.data.objects.new('Desert broad vegetation and rubble',mesh);scene.collection.objects.link(obj)
for name in ['Desert sage clumps','Dry brush clumps','Sandstone pebbles']:
    mesh.materials.append(bpy.data.materials[name])
for face,index in zip(mesh.polygons,indices):face.material_index=index
print(f'@@SCATTER@@ broad_clumps={len(verts)//7}',flush=True)

scene.cycles.samples=96
scene.cycles.adaptive_threshold=.012
scene.render.filepath=str(output/'akbulut-exterior-blender-approval-v2.png')
bpy.ops.wm.save_as_mainfile(filepath=str(output/'akbulut-exterior-approval-v2.blend'))
bpy.ops.render.render(write_still=True)
print(f'@@RENDER@@ {scene.render.filepath}',flush=True)
