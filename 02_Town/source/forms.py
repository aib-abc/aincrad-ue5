"""Common architectural profiles in metres. Local façades face negative Y."""
from geom import Mesh
from random import Random
from math import *
tau=2*pi
def polar(a,r,z=0): return (r*cos(a),r*sin(a),z)
def box(m,x,y,z,w,d,h,c): m.box((x,y,z),(w,d,h),c)
def post(m,x,y,z,h,r,c,n=12,r2=None):m.cyl((x,y,z),(x,y,z+h),r,c,n,r2)
def front(m,x,y,z,d,r,c,n=24):m.cyl((x,y,z),(x,y-d,z),r,c,n)
def lathe(m,x,y,points,n,c):
    """Continuous surfaces of revolution, profile points (height, radius)."""
    j=len(m.v)
    for z,r in points:
        for i in range(n):
            a=tau*i/n
            m.v.append((x+r*cos(a),y+r*sin(a),z))
    for level in range(len(points)-1):
        for i in range(n):
            a=j+level*n+i;b=j+level*n+(i+1)%n
            m.f.append((a,b,b+n,a+n));m.m.append(c)
def orb(m,x,y,z,r,c,n=12,k=7,s=1):
    lathe(m,x,y,[(z+s*r*sin(pi*(i/k-.5)),max(.001,r*cos(pi*(i/k-.5)))) for i in range(k+1)],n,c)
def plate(m,y,d,pts,c):
    # Counterclockwise XZ outlines, rear at y and front at y-d.
    j=len(m.v); n=len(pts)
    if sum(pts[i-1][0]*p[1]-p[0]*pts[i-1][1] for i,p in enumerate(pts))<0:pts=pts[::-1]
    for v in (y,y-d):m.v.extend((x,v,z) for x,z in pts)
    m.f.extend((tuple(range(j+n-1,j-1,-1)),tuple(range(j+n,j+2*n))));m.m.extend([c]*2)
    for i in range(n):
        a=j+i;b=j+(i+1)%n
        m.f.append((a,b,b+n,a+n));m.m.append(c)
def arc(m,x,y,z,r1,r2,c,d=.09,n=16,start=0,end=pi,gap=0):
    for i in range(n):
        a=start+(end-start)*i/n+gap; b=start+(end-start)*(i+1)/n-gap
        plate(m,y,d,[(x+r*cos(t),z+r*sin(t)) for t,r in ((a,r1),(a,r2),(b,r2),(b,r1))],c)
def hoop(m,x,y,z,r,w,c,d=.075,n=48):
    arc(m,x,y,z,r-w,r,c,d,n,0,tau)
def band(m,r1,r2,z,c,n=128,gap=0):
    for i in range(n):
        a=tau*i/n+gap;b=tau*(i+1)/n-gap
        m.face([polar(a,r1,z),polar(a,r2,z),polar(b,r2,z),polar(b,r1,z)],c)
def lancet(m,x,y,z,r,h,c,div=8):
    plate(m,y,.05,[(x-r,z),(x+r,z)]+[(x+r*cos(pi*i/div),z+h-r+r*sin(pi*i/div)) for i in range(div+1)],c)
def trim(m,x,y,z,w,h,c,beam=.1):
    for s in (-1,1):
        box(m,x,y,z+s*h/2,w+beam,beam,beam,c)
        box(m,x+s*w/2,y,z,beam,beam,h,c)
def rail(m,x,y,z,length,h,c='bronze',n=12):
    box(m,x,y,z+h,length,.075,.09,c)
    box(m,x,y,z+.13,length,.05,.05,c)
    for i in range(n+1):
        u=x+length*(i/n-.5); r=.047 if i%3==0 else .026
        post(m,u,y,z,h,r,c,6)
        if i%3==0:orb(m,u,y,z+h+.085,.086,'gold',8,4)
def rotadd(m,part,a,r,z=0):m.add(part,polar(a,r,z),a-pi/2)
def wallprofile(m,profile):
    for l,h,w,c in profile:box(m,0,0,l+h*.5,min(w,3.61) if 1.4<=l<3.2 else w,min(w,3.61) if 1.4<=l<3.2 else w,h,c)

def clock():
    m=Mesh()
    # circular step plinth, alternating golden and silver-grey stepped reveals
    for i in range(5):
        z=.19*i;r=6.45-i*.47
        post(m,0,0,z,.17,r,'stone',104)
        post(m,0,0,z+.16,.043,r+.045,'white',104)
        band(m,r-.32,r-.25,z+.205,'pale',104)
    wallprofile(m,[(.93,.16,6.8,'darkstone'),(1.08,.24,6.5,'white'),(1.32,.08,6.6,'gold'),(1.4,.42,5.8,'white'),(1.82,.15,5.4,'stone'),(1.97,.24,4.8,'white'),(2.2,.2,4.35,'bronze'),(2.4,.1,4.43,'gold'),(2.5,.45,4.0,'white'),(2.95,.15,4.12,'pale'),(3.1,.12,4,'gold'),(3.22,12.43,3.41,'white'),(15.64,.18,3.96,'gold'),(15.81,.35,4.27,'white'),(16.15,.28,4.53,'pale'),(16.43,.12,4.7,'bronze'),(16.55,.12,4.9,'gold'),(16.66,.38,5.20,'white'),(17.04,.22,5.5,'gold'),(17.26,.2,5.36,'bronze')])
    for i in range(4):
        p=Mesh()
        for sign in (-1,1): rail(p,sign*2.26,-3.09,1.36,1.66,.96,'gold',6)
        post(p,3.08,-3.08,1.36,1.11,.104,'bronze')
        orb(p,3.08,-3.08,2.52,.165,'gold')
        for s in (-1,1):
            x=s*1.48
            post(p,x,-1.62,3.18,12.55,.225,'chalk',16)
            for u in [3.23,3.54,15.17,15.47]:
                post(p,x,-1.62,u,.16,.266,'gold',16)
            box(p,s*.88,-1.716,9.39,.075,.074,12.24,'pale')
        # engraved long shaft panel
        plate(p,-1.702,.025,[(0,3.52),(.65,4.55),(.65,14.25),(0,15.38),(-.65,14.25),(-.65,4.55)],'stone')
        plate(p,-1.728,.01,[(0,3.74),(.52,4.58),(.52,14.22),(0,15.14),(-.52,14.22),(-.52,4.58)],'pale')
        for s in (-1,1):
            box(p,.47*s,-1.749,9.4,.038,.032,9.5,'gold')
            for z in [4.65,14.15]:p.beam((.47*s,-1.749,z),(0,-1.749,z+(1 if z>10 else -1)*.67),.036,.036,'gold')
        for z in [4.5,14.22]:
            plate(p,-1.758,.06,[(0,z+.40),(.20,z),(0,z-.4),(-.2,z)],'gold')
        m.add(p,angle=i*pi/2)
    yield '01_Plinth_and_ivory_shaft',m
    m=Mesh()
    wallprofile(m,[(17.45,5,4.96,'white'),(22.45,.12,5.27,'bronze'),(22.57,.18,5.5,'gold'),(22.75,.21,5.76,'white'),(22.96,.08,5.88,'gold')])
    for i in range(4):
        p=Mesh(); z0=19.94
        box(p,0,-2.49,z0,4.88,.044,4.8,'enamel')
        trim(p,0,-2.54,z0,4.82,4.75,'gold',.105)
        for s in (-1,1):
            post(p,2.4*s,-2.44,17.43,5.04,.145,'bronze')
            for j in [-1,1]:
                x=s*1.98;z=z0+j*1.97
                plate(p,-2.53,.06,[(x-.36,z),(x,z+.32),(x+.36,z),(x,z-.32)],'gold')
                front(p,x,-2.58,z,.04,.126,'bronze')
                front(p,x,-2.61,z,.04,.078,'light')
        front(p,0,-2.5,z0,.12,2.345,'bronze',72)
        front(p,0,-2.615,z0,.043,2.19,'clock',72)
        for r,w,c in [(2.345,.097,'gold'),(2.2,.044,'gold'),(1.97,.026,'ink'),(1.45,.042,'bronze'),(1.29,.043,'gold'),(.61,.029,'gold')]:
            hoop(p,0,-2.65,z0,r,w,c,.036,80)
        for j in range(60):
            a=-tau*j/60
            length=.192 if j%5==0 else .093
            p.beam((2.13*sin(a),-2.679,z0+2.13*cos(a)),((2.13-length)*sin(a),-2.679,z0+(2.13-length)*cos(a)),.042,.069 if j%5==0 else .033,'ink')
        for j,text in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
            a=-tau*j/12
            def tick(u,r):return (u*cos(a)-r*sin(a),-2.677,z0+u*sin(a)+r*cos(a))
            dx={'I':.109,'V':.279,'X':.278};u=-sum(dx[k] for k in text)/2
            for k in text:
                w=dx[k];u+=w/2
                if k=='I':lines=[(u,u)]
                elif k=='V':lines=[(u,u-.11),(u,u+.11)]
                else:lines=[(u+.11,u-.11),(u-.11,u+.11)]
                for v,b in lines:p.beam(tick(v,1.536),tick(b,1.881),.042,.057,'ink')
                for r in (1.54,1.88):p.beam(tick(u-w*.46,r),tick(u+w*.46,r),.042,.032,'ink')
                u+=w/2
            plate(p,-2.662,.012,[(tick(v,r)[0],tick(v,r)[2]) for v,r in [(-.085,.92),(0,1.23),(.085,.92),(0,.65)]],'gold')
        for a,L,w in [(pi,1.95,.124),(tau*5.5/12,1.39,.17)]:
            plate(p,-2.73,.06,[(u*cos(a)+v*sin(a),z0-u*sin(a)+v*cos(a)) for u,v in [(0,-.57),(-w,-.42),(-w*.44,0),(-w*.59,L*.57),(-w,L*.71),(0,L),(w,L*.71),(w*.59,L*.57),(w*.44,0),(w,-.42)]],'ink')
        front(p,0,-2.76,z0,.13,.18,'gold')
        front(p,0,-2.88,z0,.035,.11,'enamel')
        m.add(p,angle=i*pi/2)
    yield '02_Clock_faces_1730',m
    m=Mesh()
    for i in range(4):
        p=Mesh()
        for x in [-1.69,1.69]:
            post(p,x,-1.88,23,4.42,.125,'bronze',12)
            for z,r,h,c in [(23.03,.245,.23,'gold'),(23.26,.189,.22,'gold'),(26.8,.2,.28,'gold'),(27.08,.247,.32,'bronze')]:post(p,x,-1.88,z,h,r,c)
        arc(p,0,-1.82,25.46,1.6,1.75,'gold',.14,24)
        for s in [-1,1]:
            p.beam((s*1.6,-1.89,25.76),(s*.3,-1.89,27.4),.108,.123,'bronze')
        m.add(p,angle=i*pi/2)
    post(m,0,0,26.28,1.14,.155,'bronze')
    lathe(m,0,0,[(24.05,.98),(23.89,1.24),(23.96,1.35),(24.08,1.34),(24.21,1.17),(24.44,1.04),(24.87,.88),(25.93,.76),(26.19,.66),(26.32,.43),(26.34,.07)],40,'gold')
    for z,r in [(24.09,1.33),(24.45,1.046),(25.71,.797),(26.03,.75)]:post(m,0,0,z,.064,r,'bronze',40)
    orb(m,0,0,23.78,.226,'bronze',16)
    post(m,0,0,23.72,.62,.082,'bronze')
    post(m,0,0,27.27,.17,2.89,'bronze',64)
    post(m,0,0,27.44,.14,3.05,'gold',64)
    post(m,0,0,27.58,.21,2.91,'enamel',64)
    def dome(t,da):return (2.82*cos(t)*cos(da),2.82*cos(t)*sin(da),27.78+2.23*sin(t))
    lathe(m,0,0,[(27.78+2.23*sin(pi*j/32),max(.005,2.82*cos(pi*j/32))) for j in range(17)],64,'brass')
    for i in range(16):
        for j in range(10):m.cyl(dome(pi*j/20,tau*i/16),dome(pi*(j+1)/20,tau*i/16),.042,'gold',6)
    post(m,0,0,29.96,.17,.41,'bronze')
    post(m,0,0,30.13,.47,.28,'gold',16,.085)
    orb(m,0,0,30.8,.28,'light',24,12)
    post(m,0,0,31.04,1.05,.145,'gold',12,.012)
    yield '03_Bell_and_cupola',m

