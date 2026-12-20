"""Lake, grassy point, cedar groves and the mountain rim."""
from common import *
from cabin import fence,deck,bluestone,med,edge,iron,dark,frame,cut,pale
lake_z=-.92
def bank(y):
 return 12.55-.16*y-.83*max(0.,y-1.5)-.33*max(0.,y-5.)+.52*sin(.57*y)+.245*cos(1.2*y)
def height(x,y):
 d=bank(y)-x
 hill=max(0.,min(1.,max(-8-x,y-6,-y-21)/15))
 patch=.044*sin(x*.62+.38*y)+.024*sin(x*2.13)*cos(y*1.4)
 return -.03+patch+hill*(3.5+1.18*cos(x*.24)+.74*sin(y*.68)+.21*cos(.8*x)) - max(0.,2.75-d)*.432
def wx(y):return -.46+1.13*sin((y+8)*.37)
def pathpt(x,y):return abs(x-wx(y))<.99 and y<-7.5
def terrain():
 m=Mesh()
 n=152;k=145
 for j in range(k+1):
  y=-52+j*.64;edge=bank(y)
  for i in range(n+1):
   dx=(n-i)*.61-5.21
   x=edge-dx
   m.v.append((x,y,height(x,y)))
   if j and i:
    p=j*(n+1)+i
    m.f.append((p-n-2,p-n-1,p,p-1))
    m.m.append('Grass_93b345' if dx>4.1 else ('Grass_ada64c' if dx>2.5 else 'Granite_938267'))
 o=obj(yard,'缓坡与林地',m)
 for p in o.data.polygons:p.use_smooth=True
 m=Mesh()
 for i in range(40):
  y=-8.041-i*.675
  for j in [-1,0,1]:
   x=wx(y)+j*.628+U(-.118,.118)
   ids=[];z=height(x,y)
   for t in range(7):
    a=t*T/7+U(-.086,.086)
    ids.append((x+.49*cos(a)*U(.75,1),y+.47*sin(a)*U(.75,1),z+.086+U(-.011,.014)))
   poly(m,ids,.134,C(['Path_bea684','Path_d6bd93','Path_e2c69b','Path_a09873']))
 obj(yard,'弯曲石板路',m)
 m=Mesh()
 for i in range(695):
  y=U(-29,27);x=bank(y)-U(-.49,2.39)
  r=U(.084,.48)
  ell(m,(x,y,height(x,y)),(r,r*U(.73,1.56),r*U(.46,1.27)),C(bluestone+['Stone_635f51','Stone_b2ad93','Stone_786f61']),6,.19)
 for i in range(131):
  y=U(-19,14);x=U(-22,7.5)
  if pathpt(x,y) or x>bank(y)-2.9 or (x>-8.55 and y>-7.63):continue
  r=U(.095,1.13)
  ell(m,(x,y,height(x,y)),(r,r*.8,r*.68),C(bluestone),7,.21)
 obj(shore,'岸边砾石与覆苔石',m)
 m=Mesh()
 # Very slight swell on the water grid, mostly flat for long reflections.
 for i in range(142):
  x=-68+i*1.84
  for j in range(131):
   y=-52+j*1.38
   m.v.append((x,y,lake_z+sin(.45*x+2.7*y)*.019+.023*sin(.21*x+1.7*y)))
   if i and j:
    p=len(m.v)-1;m.f.append((p-132,p-1,p,p-131));m.m.append('Lake_1b969b')
 o=obj(shore,'澄碧湖面',m)
 for p in o.data.polygons:p.use_smooth=True
 m=Mesh()
 for i in range(830):
  y=U(-22,46);x=U(bank(y)-.55,70)
  w=U(.038,.493);h=w*.096;z=lake_z+.045
  m.face([(x-w,y,z),(x,y-h,z),(x+w,y,z),(x,y+h,z)],C(['Light_8ef1df','Light_76cad2','Light_cbf8ff','Light_5baabb']))
 obj(shore,'水纹碎光',m)
def ridge():
 for j,(r,h) in enumerate([(230,51),(153,35),(97,17),(62,8)]):
  m=Mesh();n=143
  pal=[['Haze_94afd4','Haze_96b9d4','Haze_a8bed8'],['Haze_6891b5','Haze_6c9db7','Haze_6999bc'],['Haze_426f90','Haze_447794','Haze_468485'],['Haze_40726d','Haze_49795c','Haze_41816d']][j]
  for i in range(n):
   a=T*i/n
   R=r*(1.+.073*sin(9*a+2*j)+.033*sin(19*a))
   H=h*(1+.23*sin(a*6+j*5)+.17*sin(13*a+j*1.45)+.12*cos(21*a+j)+U(-.092,.092))
   for s,u in [(.75,-2.1/H),(.795,.14),(.874,.52),(.94,.76),(1.,1.)]:
    d=R*s*U(.972,1.028);m.v.append((d*cos(a),d*sin(a),u*H))
  for i in range(n):
   for b in range(4):
    p=i*5+b;q=((i+1)%n)*5+b
    m.f.extend([(p,p+1,q),(p+1,q+1,q)])
    m.m.extend([C(pal),C(pal) if j or b<3 or m.v[q+1][2]<60 else 'Haze_e4f5ff'])
  mountain=obj(far,'山峦 %02d'%(j+1),m)
  for facet in mountain.data.polygons:facet.use_smooth=True
 m=Mesh()
 for i in range(950):
  a=i*T/950;d=U(41.28,52.83);x,y=d*cos(a),d*sin(a)
  h=U(1.66,5.39)+sin(a*35)*.91
  k=C(['Haze_1a5552','Haze_306a5c','Haze_2b605c','Haze_315663','Haze_498060'])
  m.cyl((x,y,-1.7),(x,y,h*.71),U(.71,1.66),k,6,.056)
  m.cyl((x,y,h*.17),(x,y,h),U(.54,1.1),k,6,.086)
  m.cyl((x,y,h*.479),(x,y,h+.89),U(.47,.79),k,6,.012)
 obj(far,'对岸林梢',m)
def fir_tree(detail):
 m=Mesh()
 m.cyl((0,0,-.61),(0,0,10.21),.214,'Trunk_604534',9,.026)
 k1,k2,k3=C([('163c37','276341','498149'),('234837','416438','639342'),('1f433e','2c6553','4b8255'),('163b35','2f6a44','87a844')])
 k1,k2,k3=['Needle_'+x for x in (k1,k2,k3)]
 for j in range(11):
  z=1.36+j*.782+U(-.108,.108)
  r=(10.21-z)**.691*.465*U(.89,1.16)
  m.cyl((0,0,z+.08),(0,0,min(10.57,z+1.81)),r*.74,C([k1,k2]),8,.005)
  n=10 if detail else 8
  phase=U(0,T)
  for i in range(n):
   a=T*i/n+phase+U(-.1,.1)
   p=(0,0,z+.889)
   q=pt(p,a,r*U(.76,1.19),U(-1.31,-.63))
   c=pt(p,a,r*.54,-.22)
   l=pt(c,a-pi*.5,.28*r,-.45);rr=pt(c,a+pi*.5,.28*r,-.452)
   m.face([p,l,c],k1);m.face([p,c,rr],k2)
   m.face([l,q,c],C([k1,k2]));m.face([rr,c,q],C([k3,k2,k2]))
   if detail:
    for s in [-1,1]:
     for t in [.34,.63,.80]:
      tip=pt(p,a,r*t,-.91*t)
      mid=pt(tip,a+s*.99,r*(.345-.2*t),U(-.23,-.06))
      t2=pt(mid,a-s*.31,r*.29,U(-.262,.015))
      m.face([tip,mid,t2,pt(tip,a,.20*r,-.062)][::s],C([k2,k3,k2]))
 return m
def woods():
 trees=[fir_tree(i<4) for i in range(8)]
 positions=[]
 for n in range(1800):
  x=U(-37,12);y=U(-25,29);d=hypot(x,y)
  if x>bank(y)-2.83 or (-9.5<x and -10.52<y<5.65) or (-6<x and y<=-9) or (x<-6 and y<-10 and x>-12.4):continue
  if any(hypot(x-X,y-Y)<2.71 for X,Y in positions):continue
  positions.append((x,y))
  if len(positions)>125:break
 for j in [0,1,2]:
  m=Mesh()
  for i,(x,y) in enumerate(positions):
   if i%3!=j:continue
   d=hypot(x,y)
   h=U(.69,1.71)*(1.21 if d>20 else .98)
   key=rng.randrange(4) if d<20 else rng.randrange(4,8)
   tree=trees[key];b=len(m.v)
   s=U(.8,1.21)*h
   m.add(tree,(x,y,height(x,y)),U(0,T))
   for q in range(b,len(m.v)):
    u,v,w=m.v[q];m.v[q]=(x+(u-x)*s,y+(v-y)*s,height(x,y)+(w-height(x,y))*h)
  obj(fir,'杉林 %02d'%(j+1),m)
def meadow():
 # Clusters of blades follow the stream bank, leaving openings for the path.
 grasses=swatches('Leaf','57822e 769831 608d2a 9ab343 c8d854 b4c64a 779331')
 for j in range(3):
  m=Mesh()
  for i in range(1130):
   x=U(-14,13);y=U(-18,9)
   if pathpt(x,y) or x>bank(y)-1.47 or (-7.1<x<7.16 and -5.93<y<4.03) or (-1.39<x<.47 and -8.23<y<-5.51):continue
   z=height(x,y)-.035
   scale=U(.46,1.31)
   if x>bank(y)-3.2:scale*=2.12
   elif -8.45<y<-5.93 or -9.1<x<-7.1:scale*=1.63
   for t in range(14):
    a=U(0,T)
    p=pt((x,y,z),a,U(0,.175),0)
    q=pt(p,a,scale*U(.066,.241),scale*U(.09,.351))
    r=pt(p,a,.054*scale,(q[2]-z)*.66)
    w=U(.016,.041)
    m.face((p,pt(r,a-pi/2,w,0),q,pt(r,a+pi/2,w,0)),C(grasses))
   if rng.random()<.19:
    k=C(['Flower_ffffde','Flower_ffefae','Flower_f7f6dc','Flower_ffe878','Flower_a69aff','Flower_bc9def'])
    for b in range(3):
     p=pt((x,y,z),U(0,T),U(.028,.134),0);q=pt(p,U(0,T),.069,scale*U(.241,.43))
     m.cyl(p,q,.008,'Leaf_397a39',3)
     floret(m,q,U(.03,.07),k)
  obj(yard,'林间草花 %d'%(j+1),m)
 m=Mesh()
 for i in range(83):
  x=U(-13,9);y=U(-8.41,-5.82) if i<32 else U(-17,11)
  if pathpt(x,y) or x>bank(y)-3.88 or (-7.4<x<7 and -6<y<4.88) or (-1.53<x<.56 and y<-5.32):continue
  if x>-7.45 and y<-8.3:continue
  size=U(.53,1.06);p=(x,y,height(x,y)+size*.226)
  ell(m,p,(.61*size,.58*size,.53*size),C(green),7,.19)
  for j in range(80):
   a=U(0,T);h=U(-.18,.576)
   cent=pt(p,a,sqrt(.595**2-h*h)*size,h*size)
   for l in range(3):sprig(m,cent,a+U(-1.83,1.83),size*U(.079,.31),size*U(.043,.241),.086*size,C(green))
   if U(0,1)<.164:
    floret(m,pt(cent,a,.183*size,.126*size),.084*size,C(berry))
 obj(yard,'杜鹃花丛',m)
def jetty():
 m=Mesh()
 for i in range(35):
  x=10.46+i*.28
  m.box((x,-1.484,.044),(.267,1.98,.12),C(deck))
  for y in (-2.331,-.618):m.cyl((x,y,.106),(x,y,.122),.019,iron,5)
 for s in [-1,1]:
  y=-1.484+s*.92
  m.box((15.12,y,-.134),(9.71,.154,.211),med)
  for i in range(5):
   x=11.138+i*2.12
   m.cyl((x,y,-2.61),(x,y,.496),.119,med,9,.095)
   m.cyl((x,y,.496),(x,y,.532),.093,pale,9)
   for k in range(3):m.cyl((x,y,.338+.042*k),(x,y,.374+.042*k),.104,'Wood_caa468',9)
 obj(shore,'短木栈桥',m)
 m=Mesh()
 for j in range(13):
  y=(j/12-.5)*4.381;w=.73*(1-(2*y/4.381)**2)**.62+.035;h=.453+abs(y)**3*.022
  m.box((0,y,.146),(1.4*w,.342,.081),C(deck))
  for s in [-1,1]:
   m.v.extend([])
   if j:
    for k in range(4):
     def v(z,r,x,t):return (s*r*(.642+.358*t),x,.052+t*z)
     a=k/4;b=(k+1)/4
     p,q,v1,w1=v(h,w,y,a),v(oldh,oldw,oldy,a),v(oldh,oldw,oldy,b),v(h,w,y,b)
     m.face([q,p,w1,v1][::s],C([frame,med,cut]))
     if k==3:m.beam(v1,w1,.065,.071,pale)
  if j in (3,6,9):m.box((0,y,.386),(w*1.81,.322,.076),C(deck))
  oldw=w;oldh=h;oldy=y
 for s in [-1,1]:
  m.cyl((s*.17,-1.2,.471),(s*.475,1.08,.641),.023,edge,8)
  m.beam((s*.475,1.08,.641),(s*.543,1.65,.711),.135,.048,edge)
 obj(shore,'停泊木舟与桨',m,(17.241,-3.987,lake_z),pi/2)
 m=Mesh()
 for x0,x1 in [(-12.12,-2.16),(1.02,8.56)]:
  fence(m,(x0,-7.36,.015),(x1,-7.36,.015),round((x1-x0)/1.51),.788)
 fence(m,(8.56,-7.36,.015),(8.56,-2.45,.015),4,.788)
 obj(yard,'小径木栅',m)
def build():
 terrain();ridge();woods();meadow();jetty()

