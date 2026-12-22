"""Use only the empty desert portion of the supplied photo as ground texture."""

import bpy
import math
import random
from pathlib import Path

root=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor')
scene=bpy.context.scene
material=bpy.data.materials['AKB_REALISTIC_DESERT_SAND']
nodes=material.node_tree.nodes;links=material.node_tree.links
bsdf=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
base=bsdf.inputs['Base Color'].links[0]

# UVs are generated from world-space ground coordinates, then clamped to the
# upper 24% of the user-supplied reference. That band contains desert only.
geometry=nodes.new('ShaderNodeNewGeometry')
separate=nodes.new('ShaderNodeSeparateXYZ')
links.new(geometry.outputs['Position'],separate.inputs['Vector'])
ux=nodes.new('ShaderNodeMath');ux.operation='MULTIPLY';ux.inputs[1].default_value=.005
links.new(separate.outputs['X'],ux.inputs[0])
uf=nodes.new('ShaderNodeMath');uf.operation='PINGPONG';uf.inputs[1].default_value=1
links.new(ux.outputs[0],uf.inputs[0])
vy=nodes.new('ShaderNodeMath');vy.operation='MULTIPLY';vy.inputs[1].default_value=.006
links.new(separate.outputs['Y'],vy.inputs[0])
vf=nodes.new('ShaderNodeMath');vf.operation='PINGPONG';vf.inputs[1].default_value=1
links.new(vy.outputs[0],vf.inputs[0])
vscale=nodes.new('ShaderNodeMath');vscale.operation='MULTIPLY';vscale.inputs[1].default_value=.22
links.new(vf.outputs[0],vscale.inputs[0])
voffset=nodes.new('ShaderNodeMath');voffset.operation='ADD';voffset.inputs[1].default_value=.75
links.new(vscale.outputs[0],voffset.inputs[0])
combine=nodes.new('ShaderNodeCombineXYZ')
links.new(uf.outputs[0],combine.inputs['X'])
links.new(voffset.outputs[0],combine.inputs['Y'])
reference=nodes.new('ShaderNodeTexImage')
reference.image=bpy.data.images.load('/Users/dadebay/Desktop/ChatGPT Image Nov 9, 2026, 05_08_14 AM.png',check_existing=True)
reference.extension='CLIP';reference.interpolation='Linear'
links.new(combine.outputs['Vector'],reference.inputs['Vector'])
mix=nodes.new('ShaderNodeMixRGB');mix.blend_type='MIX';mix.inputs[0].default_value=.72
links.new(base.from_socket,mix.inputs[1]);links.new(reference.outputs['Color'],mix.inputs[2])
links.new(mix.outputs['Color'],bsdf.inputs['Base Color'])

# The original model's tree positions stay fixed. Small deterministic height
# variation removes their repeated procedural silhouette.
foliage_names={'surface-261','surface-262'}
changed=0
for obj in bpy.data.objects:
    if obj.type!='MESH' or not any(m and m.name in foliage_names for m in obj.data.materials):continue
    x,y=obj.location.x,obj.location.y
    seed=int(round(x*73)+round(y*137))&0xffffffff
    rng=random.Random(seed)
    height=.82+rng.random()*.24
    width=.87+rng.random()*.16
    obj.scale.x*=width;obj.scale.y*=width;obj.scale.z*=height
    changed+=1
print(f'@@TREES@@ adjusted_objects={changed}',flush=True)

# Photo texture on the wide raw-material receiving slab, the one beside the
# transfer equipment. Its 58.7 x 93.9 m footprint is left untouched.
pad=bpy.data.objects['Mesh_116']
pad_mat=bpy.data.materials.new('AKB_RAW_YARD_PHOTO_CONCRETE');pad_mat.use_nodes=True
pn=pad_mat.node_tree.nodes;pl=pad_mat.node_tree.links
pbr=next(n for n in pn if n.type=='BSDF_PRINCIPLED')
tc=pn.new('ShaderNodeTexCoord')
scale=pn.new('ShaderNodeVectorMath');scale.operation='SCALE';scale.inputs['Scale'].default_value=.12
pl.new(tc.outputs['Object'],scale.inputs['Vector'])
texture=pn.new('ShaderNodeTexImage')
texture.image=bpy.data.images.load(str(root/'public/textures/pbr/rough_concrete_diff.jpg'),check_existing=True)
texture.extension='REPEAT';pl.new(scale.outputs['Vector'],texture.inputs['Vector'])
pl.new(texture.outputs['Color'],pbr.inputs['Base Color'])
pbr.inputs['Roughness'].default_value=.86
pad.data.materials.clear();pad.data.materials.append(pad_mat)

scene.cycles.samples=96
scene.render.filepath=str(root/'output/blender-exterior/akbulut-exterior-blender-approval-v3.png')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'output/blender-exterior/akbulut-exterior-approval-v3.blend'))
bpy.ops.render.render(write_still=True)
print(f'@@RENDER@@ {scene.render.filepath}',flush=True)
