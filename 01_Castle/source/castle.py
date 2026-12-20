"""Aincrad exterior. Each register follows its own profile and curb ornament."""
import bpy, sys, os, math, random
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi,sqrt,hypot,atan2,radians
src=Path(__file__).resolve().parent
root=src.parent
sys.path.insert(0,str(src))
from geom import Mesh
from graph import Graph,rgba,setin
tau=2*pi
rng=random.Random(19561)
rr=rng.uniform
pick=rng.choice
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
sc.name='艾恩葛朗特  ·  浮游城'
def collection(name):
 c=bpy.data.collections.new(name)
 sc.collection.children.link(c)
 return c
rig=collection('01  天穹与机位')
shell=collection('02  百层环壁')
ribs=collection('03  铠板与浮雕')
pier=collection('04  云海栈桥')
abyss=collection('05  倒悬基岩')
keep=collection('06  红玉宫')
isles=collection('07  空岛与云瀑')
mist=collection('08  云海')
colors={'metal':'585e64','gun':'2d394b','shade':'192738','steel':'7d8181','silver':'b2b4ac','edge':'c9c8b0','light':'e4e2ca','warm':'b99861','brass':'816e55','gold':'dabe7f','bronze':'55443a','verd':'3b5858','oxide':'42535b','stone':'908b86','pale':'bfbab1','roof':'863235','red':'bf4537','wine':'552833','jade':'75f3ec','lit':'ffd78c','slit':'101a28','a':'272f46','b':'3d5065','c':'647c88','d':'96a6a8','soil':'514941','moss':'6a853e','lime':'9eac4c','trees':'2c5f50','snow':'f3f7e8','teal':'50b4ae'}
def make_mat(k,he):
 ma=bpy.data.materials.new(k)
 val=rgba(he)
 ma.diffuse_color=val;ma.use_nodes=True
 g=Graph(ma.node_tree)
 metal=k in list(colors)[:16]
 p=g.node('ShaderNodeBsdfPrincipled',7)
 p.inputs['Base Color'].default_value=val
 p.inputs['Metallic'].default_value=.57 if metal else .12
 p.inputs['Roughness'].default_value=.33 if metal else .65
 if k in ['jade','lit','teal']:
  p.inputs['Emission Color'].default_value=val
  p.inputs['Emission Strength'].default_value={'jade':3.5,'lit':3.,'teal':.65}[k]
 else:
  v=g.node('ShaderNodeNewGeometry',0).outputs['Position']
  q=g.vec('MULTIPLY',1,v,(.38,.38,.072) if metal else (.52,.52,.32))
  noise=g.noise(2,q,1.25,4.3,.65,.18)[0]
  grain=g.noise(2,v,4.3,3.,.52,.24)[0]
  shade=g.ramp(3,noise,[(.23,.46),(.5,.99),(.67,1.3),(.81,1.5)])
  mix=g.mix(4,.85,val,shade,'MULTIPLY')
  setin(g.t,p.inputs['Base Color'],mix)
  setin(g.t,p.inputs['Normal'],g.node('ShaderNodeBump',5,.22,.066 if metal else .24,None,grain).outputs[0])
  if metal:setin(g.t,p.inputs['Roughness'],g.tint(5,noise,.33,.165))
 g.node('ShaderNodeOutputMaterial',8,p.outputs[0])
 return ma
mats={k:make_mat(k,h) for k,h in colors.items()}
def link(col,dat,name,loc=(0,0,0)):
 ob=bpy.data.objects.new(name,dat);col.objects.link(ob);ob.location=loc
 return ob
def mesh(col,m,name,loc=(0,0,0),rot=0):
 d=bpy.data.meshes.new(name)
 d.from_pydata(m.v,[],m.f)
 lookup={}
 for key in dict.fromkeys(m.m):
  lookup[key]=len(lookup);d.materials.append(mats[key])
 d.polygons.foreach_set('material_index',[lookup[k] for k in m.m])
 d.update()
 if d.validate():print('Validated',name)
 ob=link(col,d,name,loc);ob.rotation_euler.z=rot
 return ob
def radial(r,a,z,t=0):return (r*cos(a)-t*sin(a),r*sin(a)+t*cos(a),z)
def surface(m,profile,n=192,center=(0,0),base=0,phase=0):
 # Profile is bottom to top. Last field paints the strip below a node.
 off=len(m.v)
 for r,z,*_ in profile:
  for i in range(n):
   a=phase+tau*i/n
   m.v.append((center[0]+r*cos(a),center[1]+r*sin(a),z+base))
 for j,(_,_,k) in enumerate(profile[1:]):
  for i in range(n):
   l=off+j*n+i;t=off+j*n+(i+1)%n
   m.f.append((l,t,t+n,l+n));m.m.append(pick(k) if type(k)==list else k)
def band(m,r,z,h,k,w=.4,n=192):
 surface(m,[(r-w,z),(r,z,k),(r,z+h,k),(r-w,z+h,k)],n)
def tile(m,a,span,r1,z1,r2,z2,depth,k,bevel=0):
 # Stepped voussoir with the radial outside facing away from the axis.
 m.block([radial(r+s,a+d*span/2,z) for r,z in [(r1,z1),(r2,z2)] for s,d in [(-depth,-1),(0,-1),(0,1),(-depth,1)]],k)
def gem(m,r,a,z,w,h,k):
 p=[radial(r,a,z-h),radial(r,a,z,w),radial(r,a,z+h),radial(r,a,z,-w)]
 for i,q in enumerate(p):m.face((q,p[(i+1)%4],radial(r+.42*w,a,z)),k)
def finial(m,x,y,z,r,h,k='edge',cap='gold',n=10):
 surface(m,[(r*.82,0),(r,.035*h,k),(r,.105*h,'warm'),(.74*r,.135*h,k),(.58*r,h*.76,k),(.4*r,h*.80,cap),(.04*r,h,cap)],n,(x,y),z)
def spandrel(m,r,z,h,n,phase=0):
 # Interlocked lancets and chased diamonds
 for i in range(n):
  a=i*tau/n+phase; d=pi/n
  for side in [-1,1]:
   p=radial(r,a+side*d,z+.18*h)
   q=radial(r+.04,a+side*.42*d,z+.37*h)
   t=radial(r+.07,a,z+.85*h)
   m.beam(p,q,.17*h,.09*h,'steel')
   m.beam(q,t,.18*h,.085*h,'silver')
   m.beam(radial(r,a+side*d,z+.97*h),radial(r,a+side*.08*d,z+.16*h),.076*h,.062*h,'brass')
  gem(m,r+.1,a,z+.37*h,h*.13,h*.22,'warm' if i%3 else 'verd')
# Eight armoured sleeves covering the hundred external horizontal registers.
stages=[(24,44,111,107,9),(44,70,107,102,12),(70,94,102,99,12),(94,122,99,93,12),(122,148,93,83,12),(148,173,83,72,11),(173,196,72,53,10),(196,226,53,44,10),(226,244,44,32,7),(244,259,32,23,5)]
assert sum(s[-1] for s in stages)==100
floor=1
for j,(z0,z1,r0,r1,count) in enumerate(stages):
 m=Mesh();f=Mesh(); ht=z1-z0
 def radius(t):return r0+(r1-r0)*t+.8*sin(t*pi)
 surface(m,[(r0-1,z0),(r1-1,z1,'shade')])
 for i in range(count):
  z=z0+i*ht/count;h=ht/count;rb=radius(i/count);rt=radius((i+1)/count)
  col=pick(['gun','metal','metal','oxide','steel','metal'])
  surface(m,[(rb-.95,z),(rb+.23,z+.10*h,'shade'),(rb+.25,z+.23*h,'steel'),(rb-.15,z+.31*h,'gun'),(rt-.12,z+.84*h,col),(rt-.72,z+.96*h,col),(rt-.98,z+h,'slit')])
  if i%3==1:
   for u in range(round(rb*1.7)):
    a=u*tau/round(rb*1.7)
    tile(f,a,1.38/rb,rb+.02,z+.38*h,rt+.06,z+.62*h,.24,pick(['slit','shade','shade','slit','slit','lit' if j>6 else 'verd']))
  if i%4==0:band(m,rb+.41,z+.14*h,.17,'brass',.82)
 # Armor and cornices vary by tier, including fan-shaped engraved fasciae.
 w=[8,9,5,8,7,8,8,6,4,3][j]
 Z=z0+.47;R=r0+1.6
 surface(m,[(r0-.9,Z-1.6),(R-.1,Z-1.05,'shade'),(R+.75,Z-.58,'steel'),(R+.75,Z,'silver'),(R,Z+.56,'gun'),(R-.36,Z+w-.66,['metal','gun','oxide']),(R+.15,Z+w,'silver'),(R-.1,Z+w+.61,'steel'),(radius(w/ht)-1.3,Z+w+1.23,'gun')])
 band(m,R+.33,Z+w-.71,.32,'warm',1.26)
 if j in [0,1,3,6,8]:
  spandrel(f,R+.03,Z+.6,w-1.16,round(r0*.51),.2*j)
 else:
  n=round(r0*.74)
  for i in range(n):
   a=i*tau/n
   tile(f,a,tau/n*.92,R+.27,Z+.65,R-.20,Z+w-.66,.85,pick(['metal','steel','metal','oxide']))
   if i%2==0:gem(f,R+.43,a,Z+w*.52,.89,w*.32,'silver')
 if j in [0,3,4,5,7]:
  z=z1-4.6;r=radius(1-4.6/ht)
  surface(m,[(r-.35,z-.76),(r+1.32,z,'gun'),(r+1.45,z+1.15,'steel'),(r+1.3,z+1.51,'silver'),(r-1.8,z+3.22,'metal')])
  for i in range(36):
   a=i*tau/36+j*.25;tile(f,a,.044,r+1.7,z-.2,r+1.72,z+1.52,1.1,'brass')
 if j in [3,4,6]:
  for i in range(24):
   a=tau*i/24+j*.28
   tile(f,a,.045,r0+.9,z0+w,r1+1.2,z1-1.,2.9,'gun')
   tile(f,a,.019,r0+1.26,z0+w,r1+1.68,z1-1.,1.8,'steel')
 mesh(shell,m,'%03d – %03d  |  环壁'%(floor,floor+count-1))
 mesh(ribs,f,'%03d – %03d  |  窗列与浮雕'%(floor,floor+count-1))
 floor+=count
print('Hundred registers',flush=True)
# Double flared skirt with a ring of overlapping armoured blades.
m=Mesh()
surface(m,[(54,-59),(85,-42,'shade'),(105,-30,'gun'),(124,-27,'shade'),(106,-1,'metal'),(137,-4,'shade'),(144,-1,'gun'),(111,24,'metal'),(104,26,'shade')])
for k in range(48):
 a=(k+.02)*tau/48
 tile(m,a,tau/48*.976,145,-1,112.1,23.75,3,pick(['steel','metal','metal','oxide','steel']))
 tile(m,a,tau/48*.987,145.6,-1.5,145.6,-.35,3.4,'silver')
 tile(m,a,tau/48*.93,128,-28,110,-3,4.2,pick(['metal','gun','steel']))
 tile(m,a,.013,129,-28,113,-1,4.,'edge' if k%3==0 else 'gun')
 for offset in [-.052,.052]:
  m.beam(radial(144,a+offset,.2),radial(114,a+offset,22.48),.35,.35,'silver')
 if k%3==0:
  tile(m,a,.09,155,-8,122,17,8.,'gun')
  tile(m,a,.076,155,-7.3,122,17.8,3.,'metal')
  tile(m,a,.017,155,-6.9,122,18.,2.,'warm')
  m.beam(radial(129,a,-39),radial(118,a,-6),1.7,2.6,'steel')
  m.beam(radial(129,a,-39),radial(91,a,-40),1.54,1.75,'shade')
  gem(m,129.2,a,-30,1.15,5.5,'gold')
for z,r,w,color in [(23.5,112,1.3,'brass'),(-4.5,126,1.4,'gun'),(-27,127.2,1.3,'gun'),(-29,118,1.2,'steel'),(-33,101,1,'brass'),(-37,96,3.4,'metal'),(-46,85,1.3,'silver')]:
 band(m,r,z,w,color,5)
mesh(shell,m,'第一层  |  翼状外装与叠甲')
def bridge(idx,end,width):
 m=Mesh()
 for x1,x2,w,z,h,k in [(102,end,width,2,3,'metal'),(130,end+6,width*.61,3.8,1,'silver'),(135,end-10,width*.98,.25,1,'gun'),(120,185,width*.64,-1,4,'shade')]:
  m.box(((x1+x2)*.5,0,z),(x2-x1,w,h),k)
 for side in [-1,1]:
  y=side*width*.46
  m.beam((119,y,-23),(197,y,2),3.5,4.2,'gun')
  m.beam((151,y,1),(190,y,-1),1.7,1.7,'warm')
  m.beam((125,y,4),(end-2,y,4),1.,1.05,'edge')
  m.beam((139,y,5.4),(end-12,y,5.4),.24,.22,'silver')
  for i in range(26):
   x=140+(end-151)*i/26
   m.box((x,y,4.92),(.45,.45,1.46),'gun')
 for x in range(144,end-12,7):
  m.box((x,0,4.37),(.55,width*.58,.18),'brass')
  m.box((x,0,.32),(1.55,width*1.03,2.4),'steel')
 for x,s in [(end-11,1.),(end-35,.63)]:
  for side in [-1,1]:
   y=side*width*.44
   m.beam((x-23,y,.2),(x,y,-9*s),1.9,2.5,'gun')
   m.beam((x+10,y,.2),(x,y,-8*s),1.6,1.3,'gun')
   surface(m,[(.07,-53*s),(.53,-27*s,'steel'),(1.9,-24*s,'brass'),(1.2,-21*s,'silver'),(1.65,-10*s,'gun'),(3.3,-5*s,'steel'),(4.3,-3*s,'gun'),(4.3,5,'silver'),(2.87,7,'brass'),(2.53,8,'edge'),(1.68,47*s,'silver'),(.86,50*s,'gold'),(.08,55*s,'edge')],12,(x,y))
   for t in [-11.,6.,10.,39.]:
    m.cyl((x,y,t*s),(x,y,t*s+1.1),2.5 if t>0 else 1.84,'warm',10)
   for f in [-1,1]:
    m.beam((x+f*2.21,y,7),(x+f*1.52,y,46*s),.37,.33,'gold')
  m.box((x,0,2),(10,width+6,1.8),'edge')
  m.box((x,0,3.4),(9,width+2,1.7),'metal')
 a=idx*tau/8
 mesh(pier,m,'云桥 %02d  |  端塔与悬梁'%(idx+1),rot=a)
for k in range(8):bridge(k,286 if k%2==0 else 228,21 if k%2==0 else 13)
m=Mesh()
for i in range(16):
 a=tau*(i+.5)/16;r=142
 x,y,_=radial(r,a,0)
 if i%2==0:finial(m,x,y,-3,2.35,31,'steel')
 m.cyl((x,y,-27),(x,y,-3),.08,'gun',8,1.56)
mesh(pier,m,'裙座尖塔')
# Suspended foundation. Offset strata, splintered prisms and exposed bands.
def rock(m,x,y,z,rx,ry,h,n,mix,green=False):
 j=len(m.v)
 angles=[tau*(i+rr(-.26,.26))/n for i in range(n)]
 scales=[rr(.82,1.18) for _ in angles]
 for rad,depth in [(.14,1),(.64,.73),(.97,.23),(1,0),(.65,-.09)]:
  for a,s in zip(angles,scales):
   m.v.append((x+rx*(s*rad*cos(a)+depth*.125),y+ry*s*rad*sin(a),z-h*(depth+rr(-.059,.059))))
 for k in range(4):
  for i in range(n):
   l=j+k*n+i;t=j+k*n+(i+1)%n
   col=pick(['moss','lime','trees']) if k==3 and green else pick(mix)
   m.f.extend([(l,t,l+n),(t,t+n,l+n)])
   m.m.extend([col,col if rng.random()<.7 else pick(mix)])
 m.f.append(tuple(range(j+n-1,j-1,-1)));m.m.append(mix[0])
 m.f.append(tuple(range(j+4*n,j+5*n)));m.m.append('moss' if green else mix[-1])
m=Mesh()
for level,(cx,cy,z,r,h) in enumerate([(-8,0,-42,92,62),(-4,7,-72,74,57),(-1,4,-107,42,43),(2,5,-132,27,21)]):
 rock(m,cx,cy,z,r,r,h,54,['a','a','b','a'])
 for i in range(int(r*1.38)):
  a=tau*i/int(r*1.38)
  dx,dy,_=radial(r*rr(.73,.99),a,0)
  rock(m,cx+dx,cy+dy,z+rr(-4,4),rr(2,8),rr(3,8),rr(.24,.93)*h,6,['a','b','a','c','gun','b'])
 if level<3:
  surface(m,[(r*.91,z-6),(r*1.05,z-1,'shade'),(r*1.04,z+2,'steel'),(r*.71,z+4,'gun')],112,(cx,cy))
  for i in range(40):
   x,y,_=radial(r*.965,i*tau/40,0);x+=cx;y+=cy
   m.cyl((x,y,z-rr(11,45)),(x,y,z+1),.095,'steel',6,rr(1.,2.))
for i in range(6):
 a=-2.35+i*.077
 for q in range(5):
  pt=lambda j:radial(124-8*j-13*(j/5)**4,a,-25-17*j)
  m.beam(pt(q),pt(q+1),6.,6.,'metal' if i%2 else 'gun')
  m.beam(pt(q),pt(q+1),1.1,6.8,'silver')
mesh(abyss,m,'悬空地层  |  断岩与肋柱')

# Ruby Palace, set back from the final galleries.
def tower(m,x,y,z,r,h,cap,bright):
 n=12
 surface(m,[(r,0),(r,h*.07,'gun'),(r*1.12,h*.12,'silver'),(r*.92,h*.17,'brass'),(r*.94,h*.83,bright),(r*1.08,h*.865,'edge'),(r*1.1,h*.92,'warm'),(r*.85,h,'stone'),(r*1.23,h*1.02,'wine'),(r*1.23,h*1.06,'red'),(r*.55,h+1.35*r,cap),(.08,h+2.85*r,cap)],n,(x,y),z)
 for i in range(n):
  a=tau*(i+.5)/n
  def pt(rad,ht):
   return (x+cos(a)*rad,y+sin(a)*rad,z+ht)
  m.beam(pt(r*.93,h*.24),pt(r*.93,h*.8),r*.18,.11,'lit' if i%4==0 else 'slit')
  m.beam(pt(r*1.21,h*1.06),pt(r*.54,h+1.35*r),.11,.12,'warm')
 finial(m,x,y,z+h+2.38*r,.11*r,.96*r,'warm')
m=Mesh()
surface(m,[(29,251),(29,257,'metal'),(28,260,'silver'),(23,262,'gun'),(23,265,'brass'),(.03,266,'pale')],72)
for i in range(19):
 a=tau*i/19
 x,y,_=radial(22.6,a,0)
 tower(m,x,y,252,rr(2.,3.1),rr(8,15),'wine' if i%3 else 'red','pale')
for i in range(9):
 a=tau*i/9
 x,y,_=radial(13.72,a,0)
 tower(m,x,y,258,rr(3.7,5.4),rr(14,25),'red' if i%2 else 'roof','stone')
tower(m,-4.7,0,262,8.3,37,'red','red')
tower(m,5.5,-1.,263,5.6,25,'red','red')
tower(m,-10,4.2,263,3.8,34,'wine','roof')
for i in range(3):
 z=300+i*7;x=-4.7
 m.cyl((x,0,z),(x,0,z+12),1.62-i*.45,'edge',8,.25)
 m.cyl((x,0,z),(x,0,z+.51),2.-i*.65,'gold',8)
mesh(keep,m,'红玉宫  |  主堡与卫塔')
for i,(x,y,z,r) in enumerate([(-409,194,54,46),(328,271,116,37),(572,426,45,16),(-290,382,86,12),(-465,-144,185,14),(96,490,-134,32),(515,-328,63,18),(-710,-482,-33,18),(-521,322,-92,35),(532,48,-91,45)]):
 m=Mesh()
 rock(m,0,0,0,r,r*.69,r*.59,21,['a','b','b','c','c'],True)
 for u in range(11):
  xx=rr(-.89,.89)*r;yy=rr(-.25,.25)*r
  rock(m,xx,yy,rr(-.061,.12)*r,r*rr(.18,.36),r*.22,r*rr(.22,.48),7,['b','c','soil'],True)
 for t in range(66):
  xx=rr(-.71,.71)*r;yy=rr(-.32,.32)*r
  h=rr(.06,.21)*r*(1-abs(xx)/r)
  m.cyl((xx,yy,r*.11),(xx,yy,r*.11+h),h*.31,pick(['trees','moss','trees']),6,.01)
 for j in range(4):
  tower(m,rr(-.2,.19)*r,rr(-.1,.1)*r,.11*r,rr(.03,.08)*r,rr(.12,.26)*r,'verd','edge')
 mesh(isles,m,'远方空岛  %02d'%(i+1),(x,y,z))
def cam(name,p,focus,lens):
 d=bpy.data.cameras.new(name);d.lens=lens;d.clip_start=.2;d.clip_end=7200;d.passepartout_alpha=1
 ob=link(rig,d,name,p);ob.rotation_euler=(Vector(focus)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 return ob
cams=[cam('01  |  浮游城全景',(94,-1660,-32),(0,0,82),63),cam('02  |  红玉宫',(123,-253,300),(0,0,276),46),cam('03  |  外环与悬桥',(-110,-423,-66),(32,0,44),43),cam('04  |  苍穹俯视',(365,-534,522),(0,0,64),29)]
sc.camera=cams[0]
def sun(name,di,power,tint,angle):
 l=bpy.data.lights.new(name,'SUN');l.energy=power;l.angle=radians(angle);l.color=tint
 ob=link(rig,l,name,(-di[0]*400,-di[1]*400,475))
 ob.rotation_euler=Vector(di).to_track_quat('-Z','Y').to_euler()
sun('日照',(-1.,.39,-.82),7.7,(1.,.837,.636),3.25)
env=bpy.data.worlds.new('光穹与远云');env.use_nodes=True;sc.world=env
g=Graph(env.node_tree)
v=g.node('ShaderNodeTexCoord',0).outputs['Normal']
v=g.vec('MULTIPLY',1,v,(-1.,-1.,-1.))
xyz=g.node('ShaderNodeSeparateXYZ',2,v).outputs
a=g.math('ARCTAN2',3,xyz[0],xyz[1])
b=g.math('ARCSINE',3,xyz[2])
u=g.tint(4,a,1.01,.54)
yy=g.tint(4,b,2.25,.214)
tt=g.math('ABSOLUTE',5,yy)
t=g.math('PINGPONG',6,tt,.98)
uv=g.node('ShaderNodeCombineXYZ',7,u,t,0.).outputs[0]
im=bpy.data.images.load(str(src/'sky.png'));im.pack()
tex=g.node('ShaderNodeTexImage',8,uv,image=im,extension='MIRROR').outputs[0]
cool=g.mix(9,.58,tex,(.38,.85,1.41,1.),'MULTIPLY')
h=g.math('MULTIPLY_ADD',7,b,1.7,-.035,clip=True)
blue=g.ramp(8,h,[(0.,'84d1fe'),(.22,'1978c9'),(.58,'113e8a'),(1.,'123068')])
skycol=g.mix(10,.44,cool,blue)
sky=g.node('ShaderNodeBackground',11,skycol,1.36)
fill=g.node('ShaderNodeBackground',11,(.465,.62,1.,1.),.62)
ray=g.node('ShaderNodeLightPath',8)
logic=g.math('MAXIMUM',10,ray.outputs['Is Camera Ray'],ray.outputs['Is Glossy Ray'])
g.node('ShaderNodeOutputWorld',13,g.node('ShaderNodeMixShader',12,logic,fill.outputs[0],sky.outputs[0]).outputs[0])
# Streaks of mist sit at different depths across the silhouette.
def cloud(k,strong):
 mat=bpy.data.materials.new(k);mat.use_nodes=True
 g=Graph(mat.node_tree);pos=g.node('ShaderNodeTexCoord',0).outputs['Generated']
 pp=g.vec('SUBTRACT',1,pos,(.5,.5,.5));p=g.vec('MULTIPLY',2,pp,(2.,0.,2.))
 rad=g.node('ShaderNodeVectorMath',3,p,operation='LENGTH').outputs[1]
 w=g.node('ShaderNodeNewGeometry',1).outputs['Position']
 p=g.vec('MULTIPLY',2,w,(.028,.031,.061))
 n=g.noise(3,p,1.,6.4,.62,.34)[0]
 mask=g.math('MULTIPLY_ADD',4,n,2.15,-.44)
 height=g.math('SUBTRACT',5,mask,rad)
 f=g.math('MULTIPLY',6,height,2.9*strong,clip=True)
 col=g.ramp(5,n,[(.28,'6994c2'),(.48,'afdbfb'),(.64,'f7ffff')])
 em=g.node('ShaderNodeEmission',6,col,1.86)
 clear=g.node('ShaderNodeBsdfTransparent',6)
 g.node('ShaderNodeOutputMaterial',8,g.node('ShaderNodeMixShader',7,f,clear.outputs[0],em.outputs[0]).outputs[0])
 mats[k]=mat
cloud('mist',.45);cloud('cloud',1.)
def wisp(i,x,y,z,w,h,mat):
 m=Mesh()
 m.face([(-w,0,-h),(w,0,-h),(w,0,h),(-w,0,h)],mat)
 ob=mesh(mist,m,'云缕 %02d'%i,(x,y,z));ob.visible_shadow=False;ob.visible_diffuse=False;ob.visible_glossy=False
 ob['ue_skip']=True
for i,(x,y,z,w,h) in enumerate([(-158,-146,65,104,14),(109,-143,155,115,13),(159,-151,168,84,7),(74,-146,-67,142,19),(-124,-145,-102,119,9),(-232,-93,53,85,10),(261,-142,184,115,15),(325,100,192,136,16),(-263,-136,-90,128,26)]):
 wisp(i,x,y,z,w,h,'mist' if i%2==0 else 'cloud')
for i in range(23):
 x=rr(-878,878);y=rr(188,589);z=rr(-245,-76)
 wisp(i+10,x,y,z,rr(112,320),rr(48,108),'cloud')
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.12
sc.view_layers[0].use_pass_z=True
comp=bpy.data.node_groups.new('远景空气透视与高光','CompositorNodeTree')
sc.compositing_node_group=comp
comp.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
g=Graph(comp);rl=g.node('CompositorNodeRLayers',0)
z=rl.outputs['Depth'];image=rl.outputs['Image']
dist=g.math('MINIMUM',1,z,2300)
fog=g.math('MULTIPLY_ADD',2,dist,.000078,-.009,clip=True)
fog=g.math('MULTIPLY',3,fog,g.math('LESS_THAN',2,z,4200))
col=g.composite(4,fog,image,(.19,.36,.65,1.))
col=g.node('CompositorNodeHueSat',5,col,.5,1.19,1.).outputs[0]
gl=g.node('CompositorNodeGlare',6,col,'Fog Glow','High',1.25)
gl.inputs['Strength'].default_value=.18;gl.inputs['Size'].default_value=.44
g.node('NodeGroupOutput',7,gl.outputs[0])
sc.render.engine='CYCLES'
sc.cycles.samples=18;sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=2;sc.cycles.transparent_max_bounces=36
sc.cycles.use_denoising=True;sc.cycles.adaptive_threshold=.04;sc.cycles.sample_clamp_indirect=3
try:
 p=bpy.context.preferences.addons['cycles'].preferences
 p.compute_device_type='OPTIX';p.refresh_devices()
 for dev in p.devices:dev.use=dev.type=='OPTIX'
 sc.cycles.device='GPU' if any(dev.use for dev in p.devices) else 'CPU'
except Exception:sc.cycles.device='CPU'
sc.render.resolution_x=2560;sc.render.resolution_y=1440;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.filepath='//preview/01.png'
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   a=area.spaces.active;a.clip_end=7500;a.clip_start=.22
   a.overlay.show_overlays=False;a.shading.color_type='MATERIAL'
   a.region_3d.view_distance=646;a.region_3d.view_location=(0,0,80);a.region_3d.view_perspective='CAMERA'
for ob in mist.objects:ob.hide_set(True)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'01_Castle.blend'),compress=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'test' in args or 'render' in args:
 test='test' in args;out=root/('work' if test else 'preview')
 out.mkdir(exist_ok=True)
 if test:sc.render.resolution_percentage=40;sc.cycles.samples=5
 for i,c in enumerate(cams):
  sc.camera=c;sc.render.filepath=str(out/('%02d.png'%(i+1)))
  bpy.ops.render.render(write_still=True)



