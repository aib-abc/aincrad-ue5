import bpy
from pathlib import Path
bpy.ops.wm.read_factory_settings(use_empty=True)
m=bpy.data.meshes.new('SM_Veil')
m.from_pydata([(-.5,0,-.5),(.5,0,-.5),(.5,0,.5),(-.5,0,.5)],[],[(0,1,2,3)])
m.update()
uv=m.uv_layers.new(name='UVMap')
for i,k in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=k
o=bpy.data.objects.new('SM_Veil',m)
bpy.context.scene.collection.objects.link(o)
bpy.ops.export_scene.fbx(filepath=str(Path(__file__).resolve().parents[1]/'UE5'/'SourceArt'/'SM_Veil.fbx'),axis_forward='-Y',axis_up='Z',object_types={'MESH'},apply_unit_scale=True,bake_anim=False,use_triangles=True,mesh_smooth_type='FACE')
