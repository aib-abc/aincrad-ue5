from forms import *
from plaza import radial
def lamp(m):
    for z,h,r,R,c in [(0,.125,.42,.42,'darkstone'),(.125,.21,.321,.228,'bronze'),(.335,.11,.242,.242,'brass'),(.445,.56,.18,.14,'bronze'),(1,.162,.174,.132,'gold'),(1.16,2.91,.104,.067,'bronze'),(3.22,.146,.144,.138,'gold'),(3.33,.276,.116,.405,'bronze'),(3.61,.106,.44,.43,'gold'),(3.72,.856,.348,.457,'light'),(4.58,.122,.5,.488,'bronze'),(4.692,.358,.56,.08,'bronze'),(5.05,.096,.116,.116,'gold'),(5.13,.29,.082,.005,'brass')]:
        post(m,0,0,z,h,r,c,8,R)
    for i in range(8):
        a=tau*i/8
        m.beam(polar(a,.347,3.69),polar(a,.465,4.59),.048,.043,'bronze')
        m.beam(polar(a,.547,4.7),polar(a,.075,5.05),.024,.024,'gold')

def bench(m,x,y):
    for s in [-1,1]:
        box(m,x+1.17*s,y,.235,.136,.573,.473,'bronze')
        box(m,x+1.17*s,y+.31,.503,.118,.116,.971,'bronze')
    for v in [-.24,-.086,.077,.24]:box(m,x,y+v,.483,2.99,.146,.085,'oak')
    for z in [.742,.918]:box(m,x,y+.23,z,2.997,.103,.158,'oak')

def tuft(m,rng,x,y,z,size,col):
    a=rng.random()*6.28
    pts=[(x+size*cos(a+i*tau/5)*rng.uniform(.6,1.1),y+size*sin(a+i*tau/5)*rng.uniform(.6,1.1),z+size*rng.uniform(-.23,.47)) for i in range(5)]
    j=len(m.v)
    m.v.extend(pts+[(x,y,z+.847*size),(x+size*.12,y,z-.731*size)])
    for i in range(5):
        m.f.extend(((j+i,j+(i+1)%5,j+5),(j+(i+1)%5,j+i,j+6)))
        m.m.extend([col,'trees' if col in ['crown','trees','leaf'] else col])

def tree(m,rng,x,y,z,h):
    post(m,x,y,z,h*.79,.266,'timber',8,.095)
    for j in range(8):
        a=tau*j/8
        rad=h*rng.uniform(.134,.249)
        u=x+cos(a)*rad;v=y+sin(a)*rad;w=z+rng.uniform(.58,.88)*h
        m.cyl((x,y,z+h*rng.uniform(.3,.48)),(u,v,w),.122,'timber',6,.043)
        tuft(m,rng,u,v,w,.192*h,rng.choice(['leaf','trees','leaf','crown']))
        for k in range(6):
            dx,dy,dz=[rng.uniform(-.11,.11)*h for _ in range(3)]
            tuft(m,rng,u+dx,v+dy,w+dz,.125*h,rng.choice(['leaf','crown','leaf','trees']))
    tuft(m,rng,x,y,z+h*.88,.231*h,'leaf')
    for j in range(8):
        tuft(m,rng,x+h*rng.uniform(-.14,.14),y+h*rng.uniform(-.14,.14),z+h*.988,.097*h,'crown')

def market(m,rng,c):
    for i in [-1,1]:
        for j in [-1,1]:
            box(m,i*1.84,j*.967,1.456,.109,.123,2.99,'oak')
        m.beam((i*1.84,-1.14,2.687),(i*1.84,1.14,3.251),.111,.119,'timber')
    for i in range(13):
        x0=-2.19+i*.336;x1=x0+.338
        t='cream' if i%2 else c
        m.face([(x0,-1.37,2.711),(x1,-1.37,2.711),(x1,1.33,3.36),(x0,1.33,3.36)],t)
        plate(m,-1.35,.04,[(x0,2.71),(x0,2.427),((x0+x1)*.5,2.337),(x1,2.427),(x1,2.71)],t)
    for z in [.11,.287,.463,.64,.818]:box(m,0,-.585,z,3.672,1.037,.164,'oak')
    for i in [-1,1]:box(m,i*1.673,-1.12,.435,.172,.09,.869,'timber')
    for i in range(4):
        x=.845*(i-1.5)
        box(m,x,-.569,1.,.83,.96,.181,'timber')
        shade=rng.choice(['sun','vermilion','leaf','wine'])
        for u in range(5):
            for v in range(4):
                tuft(m,rng,x+.152*(u-2),-.57+.174*(v-1.5),1.126+rng.random()*.043,.112,shade)

def garden():
    rng=Random(69894)
    for i in range(8):
        m=Mesh();q=Mesh()
        for j in range(2):
            a=tau*(i*2+j+.5)/16
            p=Mesh()
            for z,w,d,h,c in [(.189,5.68,2.372,.378,'stone'),(.381,5.79,2.476,.151,'white'),(.486,5.519,2.164,.137,'earth')]:
                box(p,0,0,z,w,d,h,c)
            tree(p,rng,0,0,.52,rng.uniform(5.29,7.71))
            for _ in range(54):
                x=rng.uniform(-2.55,2.55);y=rng.uniform(-.86,.86)
                tuft(p,rng,x,y,.666,rng.uniform(.219,.413),rng.choice(['leaf','trees']))
                tuft(p,rng,x,y,.894,rng.uniform(.077,.151),rng.choice(['cream','wine','salmon','vermilion','sun']))
            for s in [-1,1]:
                b=Mesh();lamp(b)
                p.add(b,(s*3.61,-.43,0))
            bench(p,0,-1.69)
            rotadd(m,p,a,36.364)
            if j==0:
                for s in [-1,1]:
                    b=Mesh();market(b,rng,rng.choice(['wine','royal','teal','salmon']))
                    rotadd(q,b,a+s*.219,38.322)
            t=Mesh();tree(t,rng,0,0,.02,rng.uniform(9.,12.63));rotadd(m,t,a+.07,46.37)
        yield 'Planters_%02d'%i,m
        yield 'Stalls_%02d'%i,q

