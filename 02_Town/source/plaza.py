"""Stone inlay, clock transfer apertures, colonnade, and street furniture."""
from forms import *

def plaza():
    m=Mesh()
    post(m,0,0,-.46,.43,159,'grout',128)
    bands=[(6.45,7.51,'earth'),(7.51,7.71,'white'),(7.71,8.14,'verde'),(8.14,8.29,'gold'),(8.29,9.9,'buff'),(9.9,10.32,'pale'),(10.32,10.44,'verde'),(10.44,10.87,'earth'),(10.87,11.03,'darkstone'),(11.03,11.29,'white'),(15.98,16.18,'earth'),(16.18,16.64,'pale'),(16.64,16.71,'earth'),(23.4,23.63,'pale'),(23.63,23.83,'verde'),(23.83,25.14,'earth'),(25.14,25.34,'verde'),(25.34,25.57,'pale'),(31.47,31.77,'white'),(31.77,32.02,'earth'),(32.02,32.16,'white'),(32.16,33.69,'verde'),(33.69,34.08,'earth'),(34.08,34.37,'white'),(38.53,39.18,'pale'),(39.18,39.62,'darkstone'),(39.62,40.2,'white'),(40.2,40.74,'earth')]
    for a,b,c in bands:
        n=96 if b<=12 else 192
        band(m,a,b,.008,c,n,.004/b)
    def inlay(a,v,c,h=.023):m.face([polar(a+t,r,h) for t,r in v],c)
    for i in range(32):
        a=tau*i/32
        inlay(a,[(0,8.3),(.089,9.1),(0,9.89),(-.089,9.1)],'earth')
        inlay(a,[(0,8.52),(.062,9.1),(0,9.67),(-.062,9.1)],'pale',.032)
        for s in [-1,1]:
            A=[(0,10.80),(s*.094,11.25),(0,16.)]
            inlay(a,A[::s],'earth' if s==1 else 'pale')
    for i in range(96):
        a=tau*i/96
        for s in [-1,1]:
            inlay(a,[(0,23.91),(s*.0325,24.51),(0,25.06)][::s],'buff' if s==1 else 'white')
    for i in range(144):
        a=tau*i/144
        inlay(a,[(0,32.23),(.021,32.95),(0,33.61),(-.021,32.95)],'pale')
        inlay(a,[(0,32.51),(.011,32.95),(0,33.33),(-.011,32.95)],'earth',.036)
    for i in range(16):
        a=tau*i/16
        for s in [-1,1]:
            for x,w,c in [(0,.63,'pale'),(.63,.14,'earth'),(.77,.097,'gold'),(.867,.18,'earth')]:
                for r,R in [(11.27,15.99),(16.73,23.4),(25.56,31.44),(34.37,38.54)]:
                    m.face([radial(a,d,b,.041) for d,b in [(r,x*s),(R,x*s),(R,(x+w)*s),(r,(x+w)*s)]][::s],c)
        for r in [16.35,24.49,32.91]:
            x,y,_=polar(a,r)
            for z,R,c in [(.047,1.12,'earth'),(.054,.95,'pale'),(.061,.83,'verde')]:
                post(m,x,y,z-.015,.015,R,c,36)
            for k in range(8):
                b=k*tau/8+a
                m.face([radial(b,r1,t,.072,(x,y)) for r1,t in [(0,0),(.195,-.18),(.81 if k%2==0 else .53,0),(.195,.18)]],'gold' if k%2 else 'white')
    yield '01_Windrose_inlay',m
    m=Mesh()
    rng=Random(5567)
    for r,R,rows in [(11.28,15.99,7),(16.71,23.41,11),(25.57,31.46,9),(34.37,38.53,7),(40.74,47.6,11)]:
        for row in range(rows):
            lo=r+(R-r)*row/rows;hi=lo+(R-r)/rows
            n=16*round(lo*.41)
            for j in range(n):
                a=tau*(j+.5*(row%2))/n
                b=a+tau/n
                gap=.007/lo
                m.face([polar(u,t,0) for t,u in [(lo+.007,a+gap),(hi-.007,a+gap),(hi-.007,b-gap),(lo+.007,b-gap)]],rng.choice(['buff','buff','ochre','ivory','pearl','pearl','honey']))
    band(m,47.53,152,.0,'buff',128)
    yield '02_Travertine_courses',m

def radial(a,r,t,z,offset=(0,0)):return (offset[0]+r*cos(a)-t*sin(a),offset[1]+r*sin(a)+t*cos(a),z)

def gate():
    m=Mesh()
    for i in range(4):
        p=Mesh()
        # glowing arched transfer gate, inserted into the four cardinal faces
        for r,y,c in [(1.69,-1.825,'bronze'),(1.61,-1.935,'gold'),(1.46,-1.995,'enamel'),(1.405,-2.044,'glow'),(1.325,-2.103,'portal')]:
            lancet(p,0,y,1.24,r,3.79+r,c,32)
        for s in [-1,1]:
            post(p,s*1.65,-2.015,1.33,3.7,.194,'white',12)
            for z,r,h,c in [(1.35,.31,.26,'pale'),(1.61,.24,.18,'gold'),(4.71,.23,.18,'gold'),(4.89,.31,.143,'white')]:
                post(p,s*1.65,-2.015,z,h,r,c,12)
            box(p,1.28*s,-2.164,3.14,.026,.05,3.77,'glow')
        arc(p,0,-2.063,5.03,1.55,1.875,'white',.173,19,gap=.008)
        arc(p,0,-2.146,5.03,1.26,1.3,'glow',.038,28)
        for off,r,c in [(0,.33,'gold'),(-.041,.205,'enamel'),(-.08,.145,'glow')]:
            plate(p,-2.25+off,.044,[(0,6.82+r*1.6),(-r,6.82),(0,6.82-r*1.6),(r,6.82)],c)
        for r,w,c in [(1.15,.027,'glow'),(1.046,.011,'glow'),(.6,.03,'azure')]:
            hoop(p,0,-2.16,4.08,r,w,c,.019,56)
        for k in range(12):
            a=tau*k/12
            for s in [-1,1]:
                p.beam((cos(a)*.95,-2.181,4.08+sin(a)*.95),(cos(a+s*.105)*.73,-2.181,4.08+sin(a+s*.105)*.73),.025,.03,'glow')
        for k in range(16):
            a=tau*k/16
            front(p,.53*cos(a),-2.17,4.08+.53*sin(a),.02,.034,'glow',4)
        plate(p,-2.18,.034,[(0,3.5),(.22,4.08),(0,4.66),(-.22,4.08)],'glow')
        # gate lintel, path and steps over the center of each side
        for j in range(4):
            box(p,0,-4.2+.47*j,.731+.057*j,2.652,.51,.523+.114*j,'stone')
            box(p,0,-4.2+.47*j,.99+.114*j,2.73,.53,.154,'white')
            box(p,0,-4.45+.47*j,.963+.114*j,2.757,.045,.045,'gold')
        b=Random(213+i)
        for _ in range(49):
            x=b.uniform(-1.18,1.18);y=b.uniform(-3.2,-2.35);z=b.uniform(1.65,5.36)
            orb(p,x,y,z,b.uniform(.01,.036),'glow',5,3,b.uniform(1.,1.94))
        m.add(p,angle=i*pi/2)
    return m

# A repeating open arcade with spandrels and sculpted keystones
def loggia(n=48,R=42):
    a=tau/n;half=R*tan(pi/n);r=half-.485;spring=5.07
    for sector in range(8):
        m=Mesh()
        for i in range(sector*6,(sector+1)*6):
            p=Mesh()
            # column, square capital and footing
            for x in [-half]:
                box(p,x,0,.43,1.395,2.36,.87,'stone')
                box(p,x,0,.91,1.5,2.46,.22,'pale')
                box(p,x,0,1.23,1.16,2.16,.42,'white')
                box(p,x,0,1.49,1.234,2.259,.12,'chalk')
                box(p,x,0,3.05,1.05,2.,3.03,'white')
                for s in [-1,1]:
                    post(p,x,s*1.055,1.56,3.15,.382,'ivory',12,.313)
                    for r0,h,z,c in [(.448,.156,1.56,'pale'),(.394,.116,1.716,'stone'),(.344,.1,4.319,'pale'),(.42,.247,4.419,'buff')]:
                        post(p,x,s*1.055,z,h,r0,c)
                box(p,x,0,4.767,1.248,2.74,.25,'stone')
                box(p,x,0,4.98,1.43,3.06,.18,'pale')
            # spanning stone and voussoirs
            steps=14
            for j in range(steps):
                t1=pi*j/steps;t2=pi*(j+1)/steps
                x1,z1=r*cos(t1),spring+r*sin(t1)
                x2,z2=r*cos(t2),spring+r*sin(t2)
                plate(p,.97,1.94,[(x1,8.27),(x2,8.27),(x2,z2),(x1,z1)],'buff')
            for s in [-1,1]:box(p,s*(r+half)*.5,0,6.669,half-r,1.92,3.2,'buff')
            arc(p,0,-.965,spring,r-.053,r+.429,'white',.288,17,gap=.004)
            arc(p,0,-1.237,spring,r+.32,r+.455,'chalk',.13,18)
            arc(p,0,-1.242,spring,r-.093,r-.005,'pale',.1,18)
            plate(p,-1.255,.199,[(-.167,spring+r-.179),(.167,spring+r-.179),(.338,spring+r+.57),(-.338,spring+r+.57)],'pale')
            front(p,-half,-1.034,7.03,.175,.57,'pale',16)
            front(p,-half,-1.201,7.03,.073,.413,'earth',16)
            front(p,-half,-1.264,7.03,.093,.216,'gold',8)
            for z,d,h,c in [(8.19,2.31,.157,'stone'),(8.4,2.657,.26,'white'),(8.56,2.92,.078,'pale'),(8.68,3.24,.172,'earth'),(8.898,3.44,.273,'pale'),(9.71,3.36,1.359,'white'),(10.43,3.58,.1,'earth'),(10.545,3.766,.15,'white')]:
                box(p,0,0,z,half*2+.22,d,h,c)
            box(p,0,-1.717,9.72,half*1.666,.113,.819,'buff')
            trim(p,0,-1.789,9.72,half*1.596,.80,'pale',.115)
            for s in [-1,1]:box(p,s*half,-1.726,9.722,.574,.27,1.49,'pale')
            post(p,-half,-1.481,10.62,.39,.325,'stone',8)
            orb(p,-half,-1.481,11.229,.308,'pale',8,5)
            if i%3==1:
                flag(p,-half,-1.732,9.37,1.73,5.08,'royal' if i%2 else 'wine')
            rotadd(m,p,i*a,R)
        yield 'Gallery_%02d'%(1+sector),m

def flag(m,x,y,z,w,h,c):
    m.cyl((x-w*.67,y,z),(x+w*.67,y,z),.048,'bronze',8)
    for s in [-1,1]:orb(m,x+s*w*.67,y,z,.085,'gold',8,4)
    def pt(u,v,q=0):
        return (x+(u-.5)*w+.097*v*v,y-.139*v-.24*v*v-.046*sin(u*pi*6+v*3)-q,z-v*h-.16*v**8*(1.-abs(u-.5)*2))
    for i in range(12):
        for j in range(9):
            m.face([pt(a/12,b/9) for a,b in [(i,j),(i,j+1),(i+1,j+1),(i+1,j)]],c)
    for u in [.067,.93]:
        for i in range(8):m.beam(pt(u,.024+.116*i,.014),pt(u,.024+.116*(i+1),.014),.022,.029,'gold')
    for side in [-1,1]:
        for u,v in [(.105,.09),(.275,.19),(.346,.38)]:
            m.beam(pt(u if side==-1 else 1-u,v,.066),pt(.5,v+.13,.066),.025,.065,'gold')
    for r,C,d in [(.21,'gold',.085),(.13,c,.095),(.06,'chalk',.104)]:
        m.face([pt(u,v,d) for u,v in [(.5,.31-r*.68),(.5-r,.31),(.5,.31+r*.68),(.5+r,.31)]],C)
    m.face([pt(u,v,.088) for u,v in [(.5,.523),(.46,.56),(.5,.791),(.54,.56)]],'gold')
    for i in range(8):m.beam(pt(i/8,.93,.024),pt((i+1)/8,.93,.024),.024,.045,'gold')

