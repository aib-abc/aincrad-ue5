"""Run on the cabin source scene to create the grouped spruce grove and matching FBXs."""
import bpy,sys,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'03_Cabin'/'source'))
import cedars
src=root/'UE5'/'SourceArt'/'03_Cabin'
scene=src/'scene.json'
data=json.loads(scene.read_text('utf8'))
slots={m['label']:tag for tag,m in data['materials'].items()}
if not bpy.data.collections.get('09  对岸杉林与岸石'):
 obs=cedars.populate()
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(root/'03_Cabin'/'03_Cabin.blend'),compress=True)
else:obs=list(bpy.data.collections['09  对岸杉林与岸石'].objects)
data['chunks']=[r for r in data['chunks'] if not r['tag'].startswith('SM_Spruce')]
for m in list(bpy.data.materials):
 if m.name in slots:m.name=slots[m.name]
bpy.context.view_layer.update()
for i,ob in enumerate(obs):
 tag='SM_Spruce_%02d'%i
 lo=[min(v[k] for v in ob.bound_box) for k in range(3)]
 hi=[max(v[k] for v in ob.bound_box) for k in range(3)]
 data['chunks'].append(dict(tag=tag,group='09  对岸杉林与岸石',label=ob.name,lo=lo,hi=hi,triangles=len(ob.data.polygons),slots=[m.name for m in ob.data.materials]))
 bpy.ops.object.select_all(action='DESELECT')
 ob.select_set(True);bpy.context.view_layer.objects.active=ob
 uv=ob.data.uv_layers.new(name='UVMap')
 for loop in ob.data.loops:
  v=ob.data.vertices[loop.vertex_index].co
  uv.data[loop.index].uv=(v.x*.21+v.z*.14,v.y*.21+v.z*.09)
 bpy.ops.export_scene.fbx(filepath=str(src/(tag+'.fbx')),use_selection=True,axis_forward='-Y',axis_up='Z',object_types={'MESH'},apply_unit_scale=True,bake_anim=False,use_triangles=True,mesh_smooth_type='FACE',path_mode='STRIP')
scene.write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
print(sum(s['triangles'] for s in data['chunks'][-3:]),'additional triangles')

