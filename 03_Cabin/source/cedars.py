"""A sinuous near shore and two ranks of spruce. Reuses the scene palette."""
import bpy,random
from math import pi,cos,sin
def populate():
 coll=bpy.data.collections.new('09  对岸杉林与岸石')
 bpy.context.scene.collection.children.link(coll)
 rng=random.Random(2288)
 u=rng.uniform;c=rng.choice
 tau=pi*2
 swatches=['Haze_1a5552','Haze_2b605c','Haze_306a5c','Haze_315663','Haze_498060',
 'Needle_163c37','Needle_2c6553','Needle_4b8255','Trunk_604534','Stone_635f51','Stone_786f61']
 # The lake terminates at a low rocky bank.
 obs=[]
 def point(x,y,a,r,z):return x+r*cos(a),y+r*sin(a),z
 def radius(a):return 36.4+1.45*sin(7*a)+1.69*cos(4*a)+.47*cos(17*a)
 for sect in range(3):
  verts=[];faces=[];pal=[]
  def vertex(p):
   verts.append(p);return len(verts)-1
  def tri(a,b,d,i):faces.append((a,b,d));pal.append(i)
  def fan(x,y,z,h,r,ns,shade,lean=0.):
   phase=u(0,tau)
   peak=vertex((x+lean,y+lean*.35,z+h))
   skirt=[]
   for j in range(ns):
    a=phase+tau*j/ns
    tip=j%2
    d=r*u(.9,1.17)*(1. if tip else .64)
    skirt.append(vertex(point(x,y,a,d,z+h*(u(-.07,.07) if tip else u(.125,.325)))))
   for j in range(ns):tri(skirt[j-1],skirt[j],peak,c(shade))
  def tree(a,z,r,h):
   x=r*cos(a);y=r*sin(a)
   shade=c([(0,1,2),(1,2,4),(3,0,1),(5,6,7),(0,2,4),(3,1,2)])
   n=rng.randint(6,9)
   lean=u(-.025,.025)*h
   width=h*u(.114,.179)
   fan(x,y,z,.75*h,.024*h,6,[8],lean)
   for j in range(n):
    t=j/n
    dx=lean*t
    k=shade[0] if j<2 else shade[1]
    fan(x+dx,y+dx*.35,z+h*(.095+.808*t),h*(.297-.15*t),width*(1-.88*t)**.76*u(.88,1.19),16 if j<5 else 12,[k,shade[1],shade[1],shade[2]],lean*.22)
  for j in range(194):
   a=tau*(sect+j/194)/3
   d=radius(a)
   x=d*cos(a);y=d*sin(a)
   fan(x,y,-1.94,u(1.61,2.12),u(1.36,2.49),12,[0,1,8,9,10])
   for off in [0,1]:
    a2=a+u(-.004,.005)
    r=radius(a2)+u(-.1,1.4)+off*3.2
    h=(u(2.6,6.51)+.97*cos(a2*21)+.37*sin(a2*37))*(1. if off else .78)
    if j%9==0:h*=1.45
    tree(a2,-1.06,r,max(h,1.8))
  label='湖岸针叶林 %02d'%(sect+1)
  mesh=bpy.data.meshes.new(label)
  mesh.from_pydata(verts,[],faces);mesh.update()
  for key in swatches:mesh.materials.append(bpy.data.materials[key])
  mesh.polygons.foreach_set('material_index',pal)
  ob=bpy.data.objects.new(label,mesh);coll.objects.link(ob);obs.append(ob)
 return obs

