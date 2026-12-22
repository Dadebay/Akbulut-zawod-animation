"""Render the exact Three.js site geometry as an approval still in Blender."""

import bpy
import math
from pathlib import Path
from mathutils import Vector

ROOT=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor')
SOURCE=ROOT/'output/blender-exterior/akbulut-site-exact.glb'
DEST=ROOT/'output/blender-exterior/akbulut-exterior-blender-preview.png'
BLEND=ROOT/'output/blender-exterior/akbulut-exterior-still.blend'

for obj in list(bpy.data.objects):
    bpy.data.objects.remove(obj,do_unlink=True)
bpy.ops.import_scene.gltf(filepath=str(SOURCE))
scene=bpy.context.scene
meshes=[obj for obj in bpy.data.objects if obj.type=='MESH']
print(f'@@GEOMETRY@@ objects={len(meshes)} triangles={sum(len(obj.data.polygons) for obj in meshes)} materials={len(bpy.data.materials)}',flush=True)

# The site footprint and both rail systems are imported as meshes. Only shader
# inputs are changed below; positions and geometry remain untouched.
def principled(material):
    material.use_nodes=True
    return next((node for node in material.node_tree.nodes if node.type=='BSDF_PRINCIPLED'),None)

def make_image_surface(material,stem,scale,roughness=.85):
    bsdf=principled(material)
    if bsdf is None:return
    nodes=material.node_tree.nodes
    links=material.node_tree.links
    texcoord=nodes.new('ShaderNodeTexCoord')
    mapping=nodes.new('ShaderNodeVectorMath');mapping.operation='SCALE';mapping.inputs['Scale'].default_value=scale
    links.new(texcoord.outputs['Object'],mapping.inputs[0])
    image=nodes.new('ShaderNodeTexImage');image.image=bpy.data.images.load(str(ROOT/f'public/textures/pbr/{stem}_diff.jpg'),check_existing=True)
    image.extension='REPEAT';links.new(mapping.outputs['Vector'],image.inputs['Vector'])
    links.new(image.outputs['Color'],bsdf.inputs['Base Color'])
    rough=bpy.data.images.load(str(ROOT/f'public/textures/pbr/{stem}_rough.jpg'),check_existing=True)
    rough.colorspace_settings.name='Non-Color'
    rnode=nodes.new('ShaderNodeTexImage');rnode.image=rough;rnode.extension='REPEAT'
    links.new(mapping.outputs['Vector'],rnode.inputs['Vector']);links.new(rnode.outputs['Color'],bsdf.inputs['Roughness'])
    bsdf.inputs['Metallic'].default_value=0

for material in bpy.data.materials:
    name=material.name.lower()
    if name.startswith('asphalt'):
        make_image_surface(material,'asphalt_pit_lane',.13)
    elif name.startswith(('concrete','brushedconcrete','paving')):
        make_image_surface(material,'rough_concrete',.17)
    elif name.startswith('sandwichpanel'):
        bsdf=principled(material)
        if bsdf:bsdf.inputs['Roughness'].default_value=.62
    elif name.startswith('roofsheet'):
        bsdf=principled(material)
        if bsdf:bsdf.inputs['Roughness'].default_value=.43

def make_desert_material():
    material=bpy.data.materials.new('AKB_REALISTIC_DESERT_SAND')
    material.use_nodes=True
    nodes=material.node_tree.nodes;links=material.node_tree.links
    bsdf=principled(material)
    geometry=nodes.new('ShaderNodeNewGeometry')
    broad=nodes.new('ShaderNodeTexNoise');broad.inputs['Scale'].default_value=.045;broad.inputs['Detail'].default_value=5
    links.new(geometry.outputs['Position'],broad.inputs['Vector'])
    ramp=nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position=.2;ramp.color_ramp.elements[0].color=(.37,.28,.18,1)
    ramp.color_ramp.elements[1].position=.78;ramp.color_ramp.elements[1].color=(.71,.57,.39,1)
    links.new(broad.outputs['Fac'],ramp.inputs['Fac']);links.new(ramp.outputs['Color'],bsdf.inputs['Base Color'])
    fine=nodes.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=3.5;fine.inputs['Detail'].default_value=2
    links.new(geometry.outputs['Position'],fine.inputs['Vector'])
    bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.12;bump.inputs['Distance'].default_value=.025
    links.new(fine.outputs['Fac'],bump.inputs['Height']);links.new(bump.outputs['Normal'],bsdf.inputs['Normal'])
    bsdf.inputs['Roughness'].default_value=.96
    return material

desert=make_desert_material()
ground_count=0
for obj in meshes:
    if obj.dimensions.x>1800 and obj.dimensions.y>1500:
        obj.data.materials.clear();obj.data.materials.append(desert);ground_count+=1
print(f'@@DESERT@@ reassigned={ground_count}',flush=True)

# Match the actual Three.js site camera. glTF Y-up becomes Blender Z-up:
# (x, y, z) -> (x, -z, y).
camera_data=bpy.data.cameras.new('ExactSiteAerialCamera')
camera=bpy.data.objects.new('ExactSiteAerialCamera',camera_data)
scene.collection.objects.link(camera)
camera.location=(-290,-250,235)
target=Vector((22,56,0))
camera.rotation_euler=(target-camera.location).to_track_quat('-Z','Y').to_euler()
camera_data.type='PERSP'
camera_data.angle=2*math.atan(math.tan(math.radians(36)/2)*16/9)
camera_data.clip_end=5000
scene.camera=camera

world=bpy.data.worlds.new('AKB clear daytime sky')
world.use_nodes=True
scene.world=world
wn=world.node_tree.nodes;wl=world.node_tree.links
background=next(node for node in wn if node.type=='BACKGROUND')
sky=wn.new('ShaderNodeTexSky')
sky.sky_type='MULTIPLE_SCATTERING'
sky.sun_elevation=math.radians(46)
sky.sun_rotation=math.radians(220)
sky.air_density=1.15
background.inputs['Strength'].default_value=.55
wl.new(sky.outputs['Color'],background.inputs['Color'])

sun_data=bpy.data.lights.new('AKB midday sun','SUN')
sun=bpy.data.objects.new('AKB midday sun',sun_data)
scene.collection.objects.link(sun)
sun.location=(-300,-200,600)
sun.rotation_euler=(Vector((0,0,0))-sun.location).to_track_quat('-Z','Y').to_euler()
sun_data.energy=3.2
sun_data.angle=math.radians(2)

scene.render.engine='CYCLES'
scene.cycles.samples=32
scene.cycles.use_denoising=True
scene.cycles.use_adaptive_sampling=True
scene.cycles.adaptive_threshold=.025
scene.cycles.max_bounces=6
try:
    prefs=bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type='METAL'
    prefs.get_devices()
    for device in prefs.devices:device.use=device.type=='METAL'
    scene.cycles.device='GPU'
    print('@@DEVICE@@ METAL',flush=True)
except Exception as error:
    scene.cycles.device='CPU'
    print(f'@@DEVICE@@ CPU fallback: {error}',flush=True)

scene.render.resolution_x=1600
scene.render.resolution_y=900
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.image_settings.color_mode='RGB'
scene.render.filepath=str(DEST)
scene.view_settings.view_transform='AgX'
try:scene.view_settings.look='AgX - Medium High Contrast'
except TypeError:pass
scene.view_settings.exposure=0
scene.view_settings.gamma=1
scene.render.film_transparent=False
scene.render.use_file_extension=True

bpy.ops.wm.save_as_mainfile(filepath=str(BLEND))
print(f'@@SAVED@@ {BLEND}',flush=True)
bpy.ops.render.render(write_still=True)
print(f'@@RENDER@@ {DEST}',flush=True)
