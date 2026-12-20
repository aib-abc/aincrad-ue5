"""Export scene geometry in world coordinates, with a sidecar for Unreal 5.6."""
import bpy, sys, os, json, math
from mathutils import Vector
import numpy as np
from pathlib import Path
from math import pi,sin,cos
proj=Path(__file__).resolve().parents[1]
src=Path(bpy.data.filepath)
name=src.stem
folder=proj/'UE5'/'SourceArt'/name
folder.mkdir(parents=True,exist_ok=True)
sc=bpy.context.scene
bpy.context.view_layer.update()
matdict={};material_names={}
def color(c):
 return [round(float(t),6) for t in c[:3]]
def pt(c):
 return [round(float(t),6) for t in c[:]]
for i,mat in enumerate(list(bpy.data.materials)):
 if not mat.users:continue
 original=mat.name
 shader=next((n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if mat.node_tree else None
 def socket(k,d):
  return shader.inputs[k].default_value if shader else d
 s='ACM%03d'%i
 mat.name=s
 material_names[mat]=s
 e=socket('Emission Strength',0.)
 matdict[s]=dict(label=original,base=color(mat.diffuse_color),metal=socket('Metallic',mat.metallic),rough=socket('Roughness',mat.roughness),emission=[v*e for v in color(socket('Emission Color',(0.,0.,0.)))])
def orientation(ob):
 q=ob.matrix_world.to_quaternion()
 return dict(name=ob.name,p=pt(ob.matrix_world.translation),f=pt(q@Vector((0.,0.,-1.))),up=pt(q@Vector((0.,1.,0.))))
data=dict(name=name,cameras=[],lights=[],materials=matdict,chunks=[])
groups={}
for ob in sorted(sc.objects,key=lambda o:o.name):
 if ob.hide_render or ob.get('ue_skip') or not ob.visible_camera and ob.type=='MESH': continue
 if ob.type=='CAMERA':
  data['cameras'].append(dict(**orientation(ob),fov=math.degrees(ob.data.angle_x),shift=ob.data.shift_y))
 if ob.type=='LIGHT':
  l=ob.data
  data['lights'].append(dict(**orientation(ob),kind=l.type,tint=color(l.color),energy=l.energy,size=getattr(l,'size',getattr(l,'shadow_soft_size',.1)),angle=getattr(l,'angle',.02)))
 if ob.type not in ('MESH','CURVE','SURFACE','FONT'):continue
 if any(k in ob.name for k in ['仅投影','云影平面','仅阴影']):continue
 cl=ob.users_collection[0].name if ob.users_collection else 'Detail'
 if ob.type=='MESH' and not len(ob.data.polygons):continue
 groups.setdefault(cl,[]).append(ob)
def uvs(m):
 # Dimensionally consistent box-projection coordinates for stone and painted surfaces.
 n=len(m.loops)
 if not n:return
 xyz=np.empty(len(m.vertices)*3,np.float32)
 indices=np.empty(n,np.int32);normals=np.empty(3*len(m.polygons),np.float32)
 count=np.empty(len(m.polygons),np.int32)
 m.vertices.foreach_get('co',xyz);m.loops.foreach_get('vertex_index',indices)
 m.polygons.foreach_get('normal',normals);m.polygons.foreach_get('loop_total',count)
 v=xyz.reshape(-1,3)[indices]
 side=np.repeat(abs(normals.reshape(-1,3)).argmax(1),count)
 uv=np.stack([np.where(side==0,v[:,1],v[:,0]),np.where(side==2,v[:,1],v[:,2])],1)/ (4 if name[0:2]!='01' else 15)
 lay=m.uv_layers.new(name='UVMap');lay.data.foreach_set('uv',uv.astype('f').ravel())
def fbx(ob,tag):
 bpy.ops.object.select_all(action='DESELECT')
 ob.select_set(True);bpy.context.view_layer.objects.active=ob
 bpy.ops.export_scene.fbx(filepath=str(folder/(tag+'.fbx')),use_selection=True,axis_forward='-Y',axis_up='Z',object_types={'MESH'},use_mesh_modifiers=False,apply_unit_scale=True,bake_anim=False,use_tspace=False,use_triangles=True,mesh_smooth_type='FACE',add_leaf_bones=False,path_mode='STRIP')
def savechunk(members,group):
 tag='SM_'+name[3:]+'_%03d'%len(data['chunks'])
 obs=[];depg=bpy.context.evaluated_depsgraph_get()
 for obj in members:
  if obj.modifiers or obj.type!='MESH':
   d=bpy.data.meshes.new_from_object(obj.evaluated_get(depg))
  else:d=obj.data.copy()
  d.transform(obj.matrix_world)
  if obj.matrix_world.determinant()<0:d.flip_normals()
  d.uv_layers.clear() if hasattr(d.uv_layers,'clear') else None
  while d.uv_layers:d.uv_layers.remove(d.uv_layers[0])
  o=bpy.data.objects.new('Transfer',d);sc.collection.objects.link(o);obs.append(o)
 bpy.ops.object.select_all(action='DESELECT')
 for o in obs:o.select_set(True)
 bpy.context.view_layer.objects.active=obs[0]
 if len(obs)>1:bpy.ops.object.join()
 ob=obs[0];ob.name=tag;ob.data.name=tag;ob.data.update();uvs(ob.data)
 ob.data.calc_loop_triangles()
 coords=np.array(ob.bound_box)
 data['chunks'].append(dict(tag=tag,label=members[0].name,group=group,lo=pt(coords.min(0)),hi=pt(coords.max(0)),triangles=len(ob.data.loop_triangles),slots=[m.name for m in ob.data.materials if m]))
 fbx(ob,tag)
 d=ob.data;bpy.data.objects.remove(ob,do_unlink=True);bpy.data.meshes.remove(d)
 for me in list(bpy.data.meshes):
  if not me.users:bpy.data.meshes.remove(me)
for key,objs in sorted(groups.items()):
 batch=[];total=0
 for ob in objs:
  number=len(ob.data.polygons) if ob.type=='MESH' else 1000
  if batch and (len(batch)>=75 or total+number>46000):
   savechunk(batch,key);batch=[];total=0
  batch.append(ob);total+=number
 if batch:savechunk(batch,key)
if name[:2]!='04':
 # Inward-facing UV sky sphere. Compress the hand-painted cloud banks around the horizon.
 m=bpy.data.meshes.new('Sky');v=[];f=[];uv=[];nx=144;ny=100
 for i in range(ny+1):
  a=(i/ny-.5)*(pi-.0001)
  for j in range(nx+1):
   b=(j/nx-.5)*2*pi
   v.append((sin(b)*cos(a)*10,cos(b)*cos(a)*10,sin(a)*10))
   if name.startswith('01'):
    u=b*1.08+.55;y=.26+2.15*a if a>=-.08 else .088-(a+.08)*.26
   else:u=b*.53+.53;y=.065+a*.96 if a>=0 else .065-.18*a
   y=min(.997,y)
   uv.append((u,y))
   if i and j:
    k=len(v)-1;f.append((k-nx-2,k-nx-1,k,k-1))
 m.from_pydata(v,[],f);m.update()
 layer=m.uv_layers.new(name='UVMap')
 for l in m.loops:layer.data[l.index].uv=uv[l.vertex_index]
 o=bpy.data.objects.new('Sky',m);sc.collection.objects.link(o);fbx(o,'SM_Sky')
p=folder/'scene.json'
p.write_text(json.dumps(data,ensure_ascii=False,indent=1),encoding='utf8')
print(name,len(data['chunks']),sum(x['triangles'] for x in data['chunks']),'triangles',flush=True)
