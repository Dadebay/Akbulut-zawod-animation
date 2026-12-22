"""Finalize sunlight and surface response for the Blender approval frame."""

import bpy
import math
from pathlib import Path
from mathutils import Vector

root=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor/output/blender-exterior')
scene=bpy.context.scene

sun=bpy.data.objects['AKB midday sun']
sun.location=(370,260,520)
sun.rotation_euler=(Vector((0,0,0))-sun.location).to_track_quat('-Z','Y').to_euler()
sun.data.energy=2.7
sun.data.angle=math.radians(1.1)
sky=next(n for n in scene.world.node_tree.nodes if n.type=='TEX_SKY')
sky.sun_elevation=math.radians(40)
sky.sun_rotation=math.radians(45)
background=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
background.inputs['Strength'].default_value=.15
scene.view_settings.exposure=-1.95

# The pool is original geometry (52 x 42 m), with a water shader in place of
# the perfectly flat display material. Its outline is unchanged.
water=bpy.data.materials['surface-157']
water.use_nodes=True
nodes=water.node_tree.nodes;links=water.node_tree.links
bsdf=next(n for n in nodes if n.type=='BSDF_PRINCIPLED')
for link in list(bsdf.inputs['Base Color'].links):links.remove(link)
bsdf.inputs['Base Color'].default_value=(.015,.17,.26,1)
bsdf.inputs['Roughness'].default_value=.12
bsdf.inputs['Metallic'].default_value=.06
geometry=nodes.new('ShaderNodeNewGeometry')
waves=nodes.new('ShaderNodeTexNoise')
waves.inputs['Scale'].default_value=1.5
waves.inputs['Detail'].default_value=4
waves.inputs['Roughness'].default_value=.7
links.new(geometry.outputs['Position'],waves.inputs['Vector'])
bump=nodes.new('ShaderNodeBump')
bump.inputs['Strength'].default_value=.22
bump.inputs['Distance'].default_value=.035
links.new(waves.outputs['Fac'],bump.inputs['Height'])
links.new(bump.outputs['Normal'],bsdf.inputs['Normal'])

# Subtle material micro-variation and tiny normal relief on white cladding.
for material in bpy.data.materials:
    if not material.name.lower().startswith('sandwichpanel'):continue
    material.use_nodes=True
    n=material.node_tree.nodes;l=material.node_tree.links
    p=next(x for x in n if x.type=='BSDF_PRINCIPLED')
    tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=4
    tex.inputs['Detail'].default_value=2
    bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.08;bump.inputs['Distance'].default_value=.015
    l.new(tex.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs['Normal'],p.inputs['Normal'])
    p.inputs['Roughness'].default_value=.58

scene.cycles.samples=128
scene.cycles.adaptive_threshold=.01
scene.render.filepath=str(root/'akbulut-exterior-blender-final-still.png')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'akbulut-exterior-final-still.blend'))
bpy.ops.render.render(write_still=True)
print(f'@@RENDER@@ {scene.render.filepath}',flush=True)
