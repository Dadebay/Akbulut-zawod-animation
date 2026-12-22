import bpy
from collections import Counter

path='/Users/dadebay/Developer/apps/projects/akbulut-monitor/output/blender-exterior/akbulut-site-exact.glb'
bpy.ops.import_scene.gltf(filepath=path)
meshes=[o for o in bpy.data.objects if o.type=='MESH']
counts=Counter(m.name for m in bpy.data.materials for _ in [0])
total_tris=sum(len(o.data.polygons) for o in meshes)
print('@@SITE@@',len(meshes),'meshes',total_tris,'polygons',len(bpy.data.materials),'materials')
print('@@BOUND@@',min(o.location.x for o in meshes),max(o.location.x for o in meshes),min(o.location.y for o in meshes),max(o.location.y for o in meshes))
print('@@MATERIALS@@',[(m.name,tuple(round(c,3) for c in m.diffuse_color[:3])) for m in list(bpy.data.materials)[:60]])
