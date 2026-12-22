import bpy
from pathlib import Path

root=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor/output/blender-exterior')
scene=bpy.context.scene
sun=bpy.data.objects['AKB midday sun'].data
sun.energy=1.6
background=next(node for node in scene.world.node_tree.nodes if node.type=='BACKGROUND')
background.inputs['Strength'].default_value=.16
scene.view_settings.exposure=-1.8
scene.cycles.samples=48
scene.render.filepath=str(root/'akbulut-exterior-blender-preview-v2.png')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'akbulut-exterior-still-v2.blend'))
bpy.ops.render.render(write_still=True)
print('@@RENDER@@',scene.render.filepath,flush=True)
