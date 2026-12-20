"""Forest House K4. Modeling axes: south is -Y. Camera sees the terrace from southeast."""
from common import *
honey=swatches('Log','b97844 b27037 b6753a c58246 ae6938 aa6835 bd7741')
deck=swatches('Plank','ad703d b17a42 ba814a b77645 b57b47 995f36')
end=swatches('Wood','d69451 e8b372 e0a45a cf8d47')
dark='Wood_53311f'; med='Wood_7a4628'; pale='Wood_e9b973'; edge='Wood_d59753'; frame='Wood_99572b'
cut='Wood_be7937'
umber='Wood_6c3d28'
iron='Iron_343747';glass='Glass_70aca9'
brass='Brass_eaa950'
glaze=swatches('Glass','639899 649fa0 669597 709e9d')
bluestone=swatches('Slate','6b6961 998774 8f7d70 9e9288')
slate=swatches('Roof','566276 55637a 4f6177 465871 556981 485f77 5a6c85')
bluecap='Roof_627791'
floor=1.05
eave=4.40
pitch=.89
ridge=eave+4.08*pitch
def planter(x,z,w):
 m=Mesh()
 m.box((x,-.24,z),(w,.32,.236),dark)
 for i in (-1,1):
  m.box((x,-.42,z+.066*i),(w+.064,.049,.121),C(deck))
  m.box((x+i*w*.5,-.247,z),(.069,.35,.266),med)
  m.box((x+i*w*.382,-.47,z),(.044,.04,.259),iron)
  m.beam((x+i*w*.38,-.43,z-.08),(x+i*w*.38,-.115,z-.326),.062,.06,med)
 m.box((x,-.43,z+.133),(w+.115,.078,.042),edge)
 for j in range(int(w*35)):
  p=(x+U(-.49,.49)*w,U(-.38,-.131),z+.125)
  for i in range(6):
   a=U(0,T);sprig(m,p,a,U(.084,.202),U(.07,.27),.055,C(green))
  q=pt(p,U(0,T),.094,U(.18,.33))
  m.cyl(p,q,.006,'Leaf_567b20',4)
  floret(m,q,U(.048,.085),C(berry))
 for j in range(int(w*4)):
  p=(x+U(-.45,.45)*w,-.455,z+.137)
  for i in range(rng.randint(5,12)):
   q=pt(p,U(0,T),.03,-.043)
   m.cyl(p,q,.005,'Leaf_587843',4)
   sprig(m,p,U(0,T),.083,-.057,.047,C(green))
   p=q
 return m
def pane(width,z0,z1,opening,box):
 m=Mesh()
 n=(3 if width>1 else 2);rows=4 if z1-z0>1.8 else 3
 if not opening:
  m.box((0,.078,(z0+z1)/2),(width+.05,.075,z1-z0+.06),dark)
 for i in range(n):
  for j in range(rows):
   x=-width*.5+(i+.5)*width/n
   z=z0+(j+.5)*(z1-z0)/rows
   m.box((x,-.015,z),(width/n+.001,.039,(z1-z0)/rows+.001),C(glaze))
 for i in range(n+1):
  x=-width*.5+i*width/n;w=.094 if i in (0,n) else .036
  m.box((x,-.081,(z1+z0)/2),(w,.125,z1-z0+.047),med if w>.05 else frame)
  m.box((x,-.146,(z1+z0)/2),(w*.35,.018,z1-z0),edge)
 for j in range(rows+1):
  z=z0+j*(z1-z0)/rows;w=.081 if j in (0,rows) else .039
  m.box((0,-.074,z),(width+.042,.118,w),frame)
  m.box((0,-.138,z),(width,.022,w*.31),edge)
 for s in [-1,1]:
  m.box((s*(width*.5+.076),-.129,(z1+z0)/2),(.096,.133,z1-z0+.25),med)
  m.box((s*(width*.5+.107),-.208,(z1+z0)/2),(.04,.032,z1-z0+.176),cut)
 m.box((0,-.138,z0-.068),(width+.35,.286,.127),med)
 m.box((0,-.145,z0-.007),(width+.41,.3,.046),edge)
 m.box((0,-.122,z1+.08),(width+.296,.169,.145),med)
 m.box((0,-.172,z1+.168),(width+.424,.298,.054),edge)
 if box:m.add(planter(0,z0-.196,width+.196))
 return m
def door(w,z0,z1):
 m=Mesh()
 for i in range(8):
  m.box((w*((i+.5)/8-.5),-.056,(z1+z0)/2),(w/8-.007,.117,z1-z0),C([med,umber,frame]))
 for s in (-1,1):
  m.box((s*(w/2+.029),-.094,(z1+z0)/2),(.164,.28,z1-z0+.094),dark)
  m.box((s*(w/2+.021),-.247,(z1+z0)/2),(.079,.053,z1-z0+.072),edge)
  m.box((s*(w/2-.136),-.133,(z1+z0)/2),(.149,.076,z1-z0-.055),frame)
 m.box((0,-.139,z1+.07),(w+.301,.26,.164),med)
 m.box((0,-.169,z1+.172),(w+.418,.318,.075),edge)
 for z in (z0+.229,z0+1.13,z1-.142):
  m.box((0,-.16,z),(w-.18,.068,.126),med)
 for z in (z0+.26,z1-.16):
  m.box((-.39,-.191,z),(.332,.05,.078),iron)
  for x in [-.51,-.275]:m.cyl((x,-.218,z),(x,-.233,z),.018,brass,8)
 z=z1-.602
 a0=.367
 m.face([(0,-.184,z+a0),(-a0,-.184,z),(0,-.184,z-a0),(a0,-.184,z)],'Lamp_ffe69b')
 for s in (-1,1):
  for t in (-1,1):m.beam((0,-.19,z+s*a0),(t*a0,-.19,z),.048,.047,pale)
  m.beam((0,-.203,z),(s*a0,-.203,z),.027,.029,dark)
 m.box((0,-.203,z),(.027,.035,a0*2),dark)
 m.box((.365,-.182,z0+1.087),(.087,.058,.241),iron)
 ell(m,(.365,-.251,z0+1.087),(.062,.066,.065),brass,12,.021)
 return m
def logs(m,x0,x1,z,k,g=0):
 if x1<=x0:return
 m.cyl((x0,0,z),(x1,0,z),.158,k,16)
 for s,x in [(-1,x0),(1,x1)]:
  m.cyl((x,0,z),(x+s*.004,0,z),.151,C(end),16)
  if g==0:
   for j in [1,2]:
    r=.117 if j==1 else .069
    dx=.004+j*.0025
    m.cyl((x+s*dx,0,z),(x+s*(dx+.001),0,z),r,cut,16)
    m.cyl((x+s*(dx+.001),0,z),(x+s*(dx+.002),0,z),r-.009,C(end),16)
def wall(name,A,B,windows,gable=False,offset=0):
 x,y=A;dx=B[0]-x;dy=B[1]-y
 a=atan2(dy,dx);w=hypot(dx,dy)
 m=Mesh();wds=Mesh();entry=Mesh()
 for i in range(26 if gable else 13):
  z=floor+.128+.265*i+offset
  e=max(0,z-(ridge-3.5*pitch))/pitch + (.522 if gable and z>eave+.07 else 0.)
  start=-.229+e
  right=w+.229-e
  if right<=start:break
  k=C(honey)
  for x0,w0,z0,z1,box in sorted(windows):
   if z>z0-.081 and z<z1+.081:
    logs(m,start,x0-w0*.5-.059,z,k,1)
    start=x0+w0*.5+.059
  logs(m,start,right,z,k)
 for x0,w0,z0,z1,box in windows:
  if box==-1:entry.add(door(w0,z0,z1),(x0,0,0))
  else:wds.add(pane(w0,z0,z1,False,box),(x0,0,0))
 obj(house,name+' · 交错原木',m,(x,y,0),a)
 if wds.v:obj(house,name+' · 分格窗与花槽',wds,(x,y,0),a)
 if entry.v:obj(house,name+' · 菱窗门',entry,(x,y,0),a)
def house_walls():
 wall('南廊',(-2,-3),(7,-3),[(1.54,1.21,1.05,3.53,-1),(4.55,1.58,2.24,3.53,1),(7.26,1.58,2.24,3.53,1)])
 wall('湖面东墙',(7,-3),(7,4),[(2.09,1.07,1.26,3.82,0),(4.97,1.07,1.26,3.82,0)],True,.132)
 wall('北墙',(7,4),(-7,4),[(2.81,1.59,2.14,3.5,1),(7.14,1.59,2.14,3.5,1),(11.54,1.56,2.14,3.5,1)])
 wall('西侧壁',(-7,4),(-7,-6),[(1.51,1.03,2.19,3.42,0),(4.73,1.21,1.05,3.53,-1),(7.95,1.15,2.11,3.48,0)],False,.132)
 wall('侧厅',(-7,-6),(-2,-6),[(1.52,.94,2.18,3.49,1),(3.54,.94,2.18,3.49,1)])
 wall('檐角',(-2,-6),(-2,-3),[(1.49,1.41,2.16,3.55,1)],False,.132)
 m=Mesh()
 for t in (-1,1):
  y=.5+t*1.44
  m.box((7.18,y,3.44),(.248,.183,4.76),dark)
  m.box((7.31,y,3.48),(.028,.089,4.66),edge)
  m.beam((7.18,y,5.22),(7.18,y+t*1.29,5.55),.186,.196,med)
 m.beam((7.17,.5,5.55),(7.17,.5,7.88),.182,.179,dark)
 m.box((7.15,.5,5.66),(.202,3.98,.197),med)
 obj(house,'东山墙 · 榫接柱',m)
def floorboards():
 for prefix,left,right,back,front in [('正厅',-2.09,7.17,4.13,-5.58),('侧厅',-7.16,-2.095,4.13,-6.32)]:
  m=Mesh();n=ceil((back-front)/.248);step=(back-front)/n
  for i in range(n):m.box(((left+right)*.5,front+(i+.5)*step,floor-.041),(right-left,step-.006,.081),C(deck))
  for y in [front,back]:
   m.box(((left+right)/2,y,floor-.108),(right-left+.12,.133,.24),frame)
   m.box(((left+right)/2,y-.016,floor-.139),(right-left+.16,.14,.059),med)
  for x in [left,right]:m.box((x,(front+back)/2,floor-.109),(.134,back-front,.24),frame)
  for i in range(round((right-left)/1.55)+1):
   x=left+.12+i*(right-left-.24)/round((right-left)/1.55)
   m.box((x,(front+back)/2,floor-.22),(.169,back-front,.18),med)
   for j in range(6):
    y=front+.143+j*(back-front-.286)/5
    m.cyl((x,y,-.81),(x,y,floor-.08),.107,med,10)
    m.cyl((x,y,.021),(x,y,.109),.119,iron,10)
    m.cyl((x,y,-.51),(x,y,.053),.204,C(bluestone),7,.153)
    if j==0:
     for s in (-1,1):
      if left<x+s*.446<right:m.beam((x,y,.322),(x+s*.487,y,.806),.1,.116,med)
  obj(house,prefix+' · 架空地板',m)
def stairs(name,x,y,a=0):
 m=Mesh();n=7
 for i in range(n):
  h=floor*(n-i)/n
  m.box((0,-.26-i*.331,h-.047),(1.855,.37,.092),C(deck))
  m.box((0,-.428-i*.331,h-.04),(1.86,.043,.078),edge)
  for s in (-1,1):m.cyl((s*.698,-.278-i*.331,h),(s*.698,-.278-i*.331,h+.009),.017,iron,8)
 for s in (-1,1):m.beam((s*.65,-.14,floor-.145),(s*.65,-2.318,-.072),.105,.164,dark)
 obj(porch,name,m,(x,y,0),a)
def fence(m,p,q,n,Z=.714):
 x,y,z=p;u,v,w=q;dx=(u-x)/n;dy=(v-y)/n
 for i in range(n+1):
  X=x+i*dx;Y=y+i*dy
  m.box((X,Y,z+Z*.511),(.099,.099,Z*1.073),med)
  m.box((X,Y,z+Z+.063),(.124,.124,.068),edge)
  m.cyl((X,Y,z+Z+.094),(X,Y,z+Z+.142),.092,med,4,.009)
  if i<n:
   m.beam((X,Y,z+.069),(X+dx,Y+dy,z+Z-.079),.05,.055,frame)
   m.beam((X,Y,z+Z-.079),(X+dx,Y+dy,z+.069),.05,.055,frame)
 m.beam((x,y,z+Z),(u,v,w+Z),.132,.102,cut)
 m.beam((x,y,z+.074),(u,v,w+.074),.087,.091,med)

def chair():
 m=Mesh()
 for s in [-1,1]:
  m.beam((s*.343,.365,.035),(s*.343,-.379,.47),.051,.063,frame)
  m.beam((s*.343,-.345,.035),(s*.343,.541,1.162),.055,.061,med)
  m.beam((s*.343,-.17,.28),(s*.343,-.17,.584),.043,.052,frame)
  m.beam((s*.343,-.259,.58),(s*.343,.167,.58),.104,.053,edge)
  m.cyl((s*.36,0,.276),(s*.39,0,.276),.033,brass,9)
 for j in range(5):
  x=(j-2)*.117
  m.beam((x,.029,.391),(x,.548,1.17),.109,.074,'Fabric_fcefce')
  m.beam((x,.062,.405),(x,-.362,.482),.11,.07,'Fabric_f6e6bd')
 m.beam((-.33,.506,1.103),(.33,.506,1.103),.09,.079,med)
 m.beam((-.326,-.356,.465),(.326,-.356,.465),.065,.085,med)
 return m
def terrace():
 m=Mesh()
 fence(m,(.531,-5.511,floor),(7.118,-5.511,floor),7)
 fence(m,(7.118,-5.511,floor),(7.118,-3.087,floor),3)
 for x in [-1.621,.702]:
  y=-5.262
  m.box((x,y,2.824),(.177,.184,3.523),frame)
  m.box((x,y,1.227),(.228,.232,.34),med)
  m.box((x,y,4.214),(.224,.232,.132),edge)
  m.beam((x,y,3.578),(x,y+.62,4.41),.138,.147,med)
  m.beam((x,y,3.751),(x+(-.49 if x>0 else .49),y,4.392),.129,.118,med)
  m.box((x,-4.247,4.31),(.176,2.697,.156),med)
 obj(porch,'露台 · 井栏与撑柱',m)
 obj(porch,'藤椅 01',chair(),(2.382,-4.166,floor),.45)
 obj(porch,'藤椅 02',chair(),(5.157,-4.202,floor),-.48)
 m=Mesh();m.cyl((0,0,0),(0,0,.49),.075,med,10)
 for i in range(4):
  a=i*T/4+.53
  m.beam((0,0,.162),(.302*cos(a),.302*sin(a),.049),.07,.078,frame)
 for z,r,k in [(.452,.316,med),(.493,.421,cut),(.538,.407,edge)]:m.cyl((0,0,z),(0,0,z+.047),r,k,24)
 for i in (-1,1):
  x=i*.21;y=i*.066
  m.cyl((x,y,.587),(x,y,.602),.105,'Fabric_fff2d3',18,.112)
  m.cyl((x,y,.602),(x,y,.725),.051,'Fabric_fff5db',18,.079)
  m.cyl((x,y,.725),(x,y,.728),.067,'Wood_662812',16)
  for j in range(9):
   def v(u):return x+i*(.065+sin(u)*.054),y,.667+.045*cos(u)
   m.cyl(v(j*pi/9),v((j+1)*pi/9),.009,'Fabric_fff4ca',5)
 obj(porch,'木圆桌与茶具',m,(3.808,-4.37,floor))
 m=Mesh()
 for z,r in [(3.79,.122),(3.394,.135),(3.463,.142),(3.022,.134),(2.963,.067)]:
  m.cyl((0,0,z),(0,0,z+.049),r,iron,8,r*1.21)
 m.cyl((0,0,3.42),(0,0,3.659),.223,iron,8,.044)
 m.cyl((0,0,3.068),(0,0,3.43),.129,'Lamp_ffc361',8)
 m.cyl((0,0,3.62),(0,0,4.43),.023,iron)
 for i in range(4):
  a=i*T/4+.75;m.cyl((.131*cos(a),.131*sin(a),3.048),(.131*cos(a),.131*sin(a),3.442),.013,iron,6)
 obj(porch,'铁艺吊灯',m,(-.461,-4.917,0))
def panel(m,bl,br,tr,tl,rows,sz=.795):
 def lerp(p,q,s):return tuple(l+(r-l)*s for l,r in zip(p,q))
 def point(x,y,d):
  t=lerp(lerp(bl,tl,y),lerp(br,tr,y),x)
  return t[0],t[1],t[2]+d
 poly(m,[bl,br,tr,tl],.146,dark)
 for i in range(rows):
  y=i/rows;Y=(i+1)/rows
  n=ceil(math.dist(point(0,y,0),point(1,y,0))/sz)
  if n<1:continue
  for j in range(n):
   x=j/n;X=(j+1)/n
   top=.032
   a=point(x,y,.065);b=point(X,y,.065);c=point(X,Y,top);d=point(x,Y,top)
   if c==d:
    poly(m,[a,b,c],.071,C(slate))
   else:poly(m,[a,b,c,d],.071,C(slate))
def gable(m,x,y,z,h,w,d,n,k,win=True):
 # Front-facing dormer. y is at the eave.
 l=(x-w,y,z);r=(x+w,y,z);t=(x,y,z+h)
 L=(x-w,y+d,z);R=(x+w,y+d,z);T0=(x,y+d,z+h)
 panel(m,l,t,T0,L,n,.664)
 panel(m,t,r,R,T0,n,.664)
 m.face((l,r,t),k);m.face((l,L,T0,t),k);m.face((r,t,T0,R),k)
 m.beam(t,T0,.145,.161,bluecap)
 for a in (l,r):
  m.beam(a,t,.156,.206,med)
  m.beam(tuple(u+v for u,v in zip(a,(0,-.052,.095))),(x,y-.052,z+h+.095),.079,.107,bluecap)
 m.beam(l,r,.167,.144,med)
 if win:
  w0=w*.689;h0=h*.70
  y-=.015
  p1=(x-w0,y,z+.122);p2=(x+w0,y,z+.122);p3=(x,y,z+.122+h0)
  m.face([p1,p2,p3],glass);m.beam(p1,p2,.102,.084,edge)
  for p in [p1,p2]:m.beam(p,p3,.076,.071,frame)
  m.beam((x,y-.015,z+.122),p3,.064,.07,med)
  m.beam((x-w0*.613,y-.013,z+.122+h0*.387),(x+w0*.613,y-.013,z+.122+h0*.387),.067,.067,frame)
 else:
  for i in range(8):
   v=h*(i+.5)/8;r=w*(1-v/h)
   m.cyl((x-r,y-.005,z+v),(x+r,y-.005,z+v),h*.067,C(honey),10)
  a=(x-.335,y-.16,z+.226);b=(x+.335,y-.16,z+.226);c=(x,y-.16,z+.772)
  m.face((a,b,c),dark)
  for r,t0 in [(a,b),(a,c),(b,c),((x,y-.16,z+.226),c)]:m.beam(r,t0,.033,.037,pale)
def hip(m,x,y,z,w,r,h,rows,d=0):
 corners=[(x-w,y-r,z),(x+w,y-r,z),(x+w,y+r,z),(x-w,y+r,z)]
 p=(x,y-d,z+h);q=(x,y+d,z+h)
 for i,t in enumerate(corners):
  b=corners[(i+1)%4]
  l=p if i in (0,1) else q;k=p if i in (0,3) else q
  panel(m,t,b,k,l,rows,.64)
  m.beam(t,l,.116,.196,bluecap)
  m.beam(t,b,.183,.189,med)
 if d:m.beam(p,q,.139,.171,bluecap)
def rooftops():
 m=Mesh();l=-4.38;r=7.624
 for s in [-1,1]:
  y=.5+s*4.08
  bl=(l,y,eave);br=(r,y,eave);tl=(l,.5,ridge);tr=(r,.5,ridge)
  if s==1:panel(m,br,bl,tl,tr,22)
  else:panel(m,bl,br,tr,tl,22)
  m.beam(bl,br,.146,.232,dark)
  m.beam((l,y+s*.083,eave-.027),(r,y+s*.083,eave-.027),.074,.107,edge)
  for x in [l,r]:
   m.beam((x,y,eave),(x,.5,ridge),.204,.243,med)
   m.beam((x+.1,y,eave),(x+.1,.5,ridge),.042,.097,pale)
  for i in range(23):
   x=l+(r-l)*(i+.5)/23
   m.beam((x,y-s*.066,eave-.16),(x,y-s*.87,eave+.531),.116,.147,med)
   m.beam((x,y-s*.066,eave-.16),(x,y-s*.113,eave-.125),.109,.143,cut)
 for i in range(27):
  a=l+i*(r-l)/27;b=a+(r-l)/27-.007
  m.cyl((a,.5,ridge+.056),(b,.5,ridge+.056),.154,bluecap,8)
 # Close the clipped gable at the valley between the roofs.
 m.face([(l,4.58,eave-.028),(l,.5,ridge-.012),(l,-3.58,eave-.028)],med)
 obj(roof,'主屋 · 双坡青瓦',m)
 m=Mesh()
 hip(m,-4.5,-1,eave,3.06,5.55,2.693,16,2.49)
 obj(roof,'西翼 · 四坡青瓦',m)
 m=Mesh()
 gable(m,-.46,-5.673,4.397,1.702,1.475,4.207,9,med,False)
 obj(roof,'前门 · 出挑雨檐',m)
 for j,(x,y) in enumerate([(-4.487,-5.886),(3.33,-2.086)]):
  m=Mesh();z=eave+(.664*.88 if j==0 else 1.495*pitch)
  gable(m,x,y,z-.058,1.524,.91,1.897,7,med)
  obj(roof,'三角天窗 '+str(j+1),m)
 m=Mesh()
 for i in range(9):
  z=5.625+i*.255
  for s in [-1,1]:
   m.cyl((-1.34,s*1.132,z),(1.34,s*1.132,z),.14,C(honey),14)
   m.cyl((s*1.132,-1.34,z+.116),(s*1.132,1.34,z+.116),.143,C(honey),14)
 m.add(pane(.914,6.838,7.743,False,False),(0,-1.27,0))
 m.add(pane(.895,6.908,7.743,False,False),(-1.27,0,0),-pi*.5)
 hip(m,0,0,7.98,1.599,1.599,1.213,8)
 obj(roof,'塔楼 · 四角攒尖顶',m,(-3.618,-1.92,0))
 m=Mesh()
 for i in range(16):
  z=6.728+i*.182
  m.box((0,0,z),(.713,.757,.18),'Granite_5f626b')
  for j in range(2):
   y=(j-.5)*.383
   pts=(0,y,z) if i%2==0 else (y,0,z)
   m.box(pts,(.768,.381,.172) if i%2==0 else (.382,.807,.172),C(bluestone))
 m.box((0,0,9.579),(.91,.94,.146),dark)
 m.box((0,0,9.669),(1.01,1.039,.106),'Slate_999ca0')
 m.cyl((0,0,9.718),(0,0,9.936),.32,iron,12);m.cyl((0,0,9.936),(0,0,9.944),.28,dark,12)
 obj(roof,'石砌烟囱',m,(5.706,1.694,0))
def build():
 house_walls();floorboards();stairs('门前木阶',-.46,-5.58)
 stairs('西侧木阶',-7.167,-.73,-pi/2)
 rooftops();terrace()

