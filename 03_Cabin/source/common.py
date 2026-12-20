"""The Forest House | asset setup. Lengths in m, vertical Z."""
import bpy,sys,math,functools,random
from math import *
from mathutils import Vector
from sky import Graph,rgba,setin
from geom import Mesh
from pathlib import Path
SRC=Path(__file__).resolve().parent
ROOT=SRC.parent
rng=random.Random(2222)
U=rng.uniform
C=rng.choice
T=2*pi
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
sc.name='22F  湖畔木屋 ｜ Forest House K4'
sc.unit_settings.system='METRIC'
def col(name):
 c=bpy.data.collections.new(name)
 sc.collection.children.link(c)
 return c
rig=col('01  光影与取景')
house=col('02  原木屋与吊脚平台')
roof=col('03  山墙、天窗与屋瓦')
porch=col('04  露台与花箱')
yard=col('05  石径与林间空地')
shore=col('06  湖面与石滩')
fir=col('07  云杉林')
far=col('08  远山与对岸')
def swatches(kind,cs):
 return [kind+'_'+c for c in cs.split()]
@functools.lru_cache(None)
def material(k):
 kind,h=k.split('_')
 m=bpy.data.materials.new(k)
 m.diffuse_color=base=rgba(h)
 m.use_nodes=True
 g=Graph(m.node_tree)
 rough={'Lake':.124,'Glass':.188,'Brass':.29,'Lamp':.3,'Iron':.4,'Roof':.55}.get(kind,.786)
 metal={'Lake':.55,'Glass':.3,'Brass':.69,'Iron':.77}.get(kind,0.)
 m.roughness=rough;m.metallic=metal
 bs=g.node('ShaderNodeBsdfPrincipled',7,base)
 bs.inputs['Metallic'].default_value=metal
 bs.inputs['Roughness'].default_value=rough
 g.node('ShaderNodeOutputMaterial',8,bs.outputs[0])
 emiss={'Lamp':3.5,'Glass':.28,'Flower':.20,'Haze':.42,'Light':.52,'Lake':.08}.get(kind,0)
 if emiss:
  bs.inputs['Emission Color'].default_value=base
  bs.inputs['Emission Strength'].default_value=emiss
 if kind in ['Trunk','Log','Wood','Plank','Roof','Granite','Grass','Lake','Stone','Path','Slate','Glass','Brick']:
  pos=g.node('ShaderNodeTexCoord',0).outputs['Object']
  freq={'Trunk':(10,10,.5),'Log':(.58,1.,19.),'Wood':(1.4,2.,25.),'Plank':(1.05,14.,13.),'Grass':(1.,1.,1.),'Lake':(.6,3.4,.91),'Glass':(2.1,2.,.51),'Roof':(4,5,5)}.get(kind,(3.,3.,3.))
  v=g.vec('MULTIPLY',1,pos,freq)
  a=g.noise(2,v,1.1,4.6,.635,.42)[0]
  b=g.noise(2.15,pos,.39,4.2,.61,.25)[0]
  c=g.math('ADD',3,g.tint(2.55,a,.7,0),g.tint(2.72,b,.3,0))
  low,hi=(.53,1.42) if kind!='Grass' else (.44,1.38)
  rgb=g.ramp(4,c,[(.316,tuple(i*low for i in base[:3])+(1.,)),(.69,tuple(i*hi for i in base[:3])+(1.,))])
  setin(g.t,bs.inputs['Base Color'],rgb)
  if kind!='Glass':
   strength,dep=(.23,.062) if kind=='Lake' else ((.32,.061) if kind in ('Granite','Grass','Stone','Path') else (.266,.023))
   normal=g.node('ShaderNodeBump',5,strength,dep,None,a).outputs[0]
   setin(g.t,bs.inputs['Normal'],normal)
 return m
def data(name,m):
 me=bpy.data.meshes.new(name)
 me.from_pydata(m.v,[],m.f)
 keys={k:i for i,k in enumerate(dict.fromkeys(m.m))}
 for k in keys:me.materials.append(material(k))
 if len(keys)>1:me.polygons.foreach_set('material_index',[keys[x] for x in m.m])
 me.update()
 if me.validate():print('adjust',name,flush=True)
 return me
def obj(coll,name,m,loc=(0,0,0),a=0,s=(1,1,1)):
 d=data(name,m) if isinstance(m,Mesh) else m
 o=bpy.data.objects.new(name,d);coll.objects.link(o)
 o.location=loc;o.rotation_euler.z=a;o.scale=s
 return o
def section(m,p,q,r,n,mat,r2=None):
 m.cyl(p,q,r,mat,n,r2)
def poly(m,pts,d,mat):
 n=len(pts);j=len(m.v)
 m.v.extend(pts);m.v.extend((x,y,z-d) for x,y,z in pts)
 m.f.extend([tuple(range(j,j+n)),tuple(reversed(range(j+n,j+2*n)))])
 for i in range(n):
  k=(i+1)%n
  m.f.append((j+i,j+i+n,j+k+n,j+k))
 m.m.extend([mat]*(n+2))
def ell(m,center,r,mat,n=8,jitter=.12):
 x,y,z=center;rx,ry,rz=r
 a=U(0,6)
 idx=len(m.v)
 for i,(rad,h) in enumerate([(.75,-.83),(1.,0),(.734,.72)]):
  for j in range(n):
   t=a+T*j/n+.148*i
   rr=rad*U(1-jitter,1+jitter)
   m.v.append((x+rr*rx*cos(t),y+rr*ry*sin(t),z+(h+U(-jitter,jitter))*rz))
 m.f.append(tuple(reversed(range(idx,idx+n))));m.m.append(mat)
 for i in range(2):
  for j in range(n):
   p=idx+i*n+j;q=idx+i*n+(j+1)%n
   m.f.append((p,q,q+n,p+n));m.m.append(mat)
 m.f.append(tuple(range(idx+2*n,idx+3*n)));m.m.append(mat)
def pt(p,a,dist,z):
 return (p[0]+dist*cos(a),p[1]+dist*sin(a),p[2]+z)
def sprig(m,p,a,size,up,width,mat):
 q=pt(p,a,size,up)
 center=pt(p,a,size*.5,up*.6+.17*size)
 left=pt(center,a+pi/2,width,.0)
 right=pt(center,a-pi/2,width,.0)
 m.face((p,right,q,left),mat)
green=swatches('Leaf','425c27 618a2e 92ac38 3c7024 91b247 59852e')
berry=swatches('Flower','fff8da f6545a ffb03a f48372 e63850')
def floret(m,p,size,mat):
 x,y,z=p
 for n in range(5):
  a=n*T*.2
  mid=pt(p,a,size*.64,size*.3)
  m.face([p,pt(mid,a-pi/2,.37*size,0),pt(p,a,size,.48*size),pt(mid,a+pi/2,.37*size,0)],mat)
 m.cyl(p,(x,y,z+size*.3),size*.245,'Flower_ffbf1c',5)

