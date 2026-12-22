import bpy
from pathlib import Path
from mathutils import Vector

root=Path('/Users/dadebay/Developer/apps/projects/akbulut-monitor/output/blender-exterior')
scene=bpy.context.scene
lamp=bpy.data.lights.new('Soft camera-side daylight','SUN')
obj=bpy.data.objects.new('Soft camera-side daylight',lamp)
scene.collection.objects.link(obj)
obj.location=(-450,-500,450)
obj.rotation_euler=(Vector((0,0,0))-obj.location).to_track_quat('-Z','Y').to_euler()
lamp.energy=.65
lamp.angle=.3
lamp.use_shadow=False
scene.render.filepath=str(root/'akbulut-exterior-blender-approval-final.png')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'akbulut-exterior-approval-final.blend'))
bpy.ops.render.render(write_still=True)
print(f'@@RENDER@@ {scene.render.filepath}',flush=True)
