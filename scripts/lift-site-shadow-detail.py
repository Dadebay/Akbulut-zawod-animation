import bpy
from pathlib import Path

root=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor/output/blender-exterior')
scene=bpy.context.scene
background=next(n for n in scene.world.node_tree.nodes if n.type=='BACKGROUND')
background.inputs['Strength'].default_value=.34
scene.view_settings.exposure=-2.16
foliage=bpy.data.materials['surface-262']
for node in foliage.node_tree.nodes:
    if node.type=='MIX_RGB' and node.blend_type=='MULTIPLY':
        node.inputs[2].default_value=(.68,.75,.60,1)
scene.render.filepath=str(root/'akbulut-exterior-blender-for-review.png')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'akbulut-exterior-for-review.blend'))
bpy.ops.render.render(write_still=True)
print(f'@@RENDER@@ {scene.render.filepath}',flush=True)
