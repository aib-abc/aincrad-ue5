"""Build a three-UV sky sphere for views from above and below the castle."""
import bpy
from pathlib import Path
from math import pi,cos,sin
bpy.ops.wm.read_factory_settings(use_empty=True)
v=[];f=[];uv=[[],[],[]]
nx,ny=192,144
for i in range(ny+1):
 a=(i/ny-.5)*(pi-.0001)
 for j in range(nx+1):
  b=(j/nx-.5)*2*pi
  v.append((sin(b)*cos(a)*10,cos(b)*cos(a)*10,sin(a)*10))
  u=b*1.08+.55
  y=max(.012,min(.997,.26+2.15*a))
  uv[0].append((u,y))
  # An independent projection into the cloud banks, with the same azimuth around the seam.
  x=.25+.53*sin(b+.22)*cos(a)+.048*sin(a*4.7)
  y=.18-.61*sin(2.12*(a+.10))+.093*sin(2*b+.5)*cos(a)
  uv[1].append((x,min(.999,max(.005,y))))
  t=max(0.,min(1.,(-a-.035+.015*sin(4*b))/.088))
  uv[2].append((t*t*(3-2*t),.5))
  if i and j:
   k=len(v)-1;f.append((k-nx-2,k-nx-1,k,k-1))
tag='SM_Cloudscape'
m=bpy.data.meshes.new(tag)
m.from_pydata(v,[],f);m.update()
for k in range(3):
 layer=m.uv_layers.new(name='UVChannel%d'%k)
 for l in m.loops:layer.data[l.index].uv=uv[k][l.vertex_index]
o=bpy.data.objects.new(tag,m);bpy.context.scene.collection.objects.link(o)
bpy.ops.export_scene.fbx(filepath=str(Path(__file__).resolve().parents[1]/'UE5'/'SourceArt'/(tag+'.fbx')),axis_forward='-Y',axis_up='Z',object_types={'MESH'},apply_unit_scale=True,bake_anim=False,use_triangles=True,mesh_smooth_type='FACE')

