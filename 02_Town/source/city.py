from forms import *
from plaza import flag
def tiledroof(m,w,d,h,k,c,tiles=True):
    g=w*.5+.31
    for s in [-1,1]:
        for j in range(8 if tiles else 1):
            rows=8 if tiles else 1
            t0=j/rows;t1=(j+1)/rows
            m.block([(x*s,y,z+u) for u in [-.18,.074] for x,y,z in [(g*t0,-d*.5-.44,h+k*(1-t0)),(g*t1,-d*.5-.44,h+k*(1-t1)),(g*t1,d*.5+.44,h+k*(1-t1)),(g*t0,d*.5+.44,h+k*(1-t0))]][:4][::s]+[(x*s,y,z+.074) for x,y,z in [(g*t0,-d*.5-.44,h+k*(1-t0)),(g*t1,-d*.5-.44,h+k*(1-t1)),(g*t1,d*.5+.44,h+k*(1-t1)),(g*t0,d*.5+.44,h+k*(1-t0))]][::s],c)
            if tiles:box(m,g*t1*s,0,h+k*(1-t1)+.056,.081,d+1.0,.126,'rust')
        if tiles:
            for y in [-d*.5-.428,d*.5+.428]:m.beam((g*s,y,h),(0,y,h+k),.201,.236,'cream')
        box(m,(g-.062)*s,0,h-.115,.183,d+.97,.255,'timber')
    box(m,0,0,h+k,.254,d+1.19,.305,'rust')

def house(w,d,f,k,rng,detail=True):
    m=Mesh()
    c=rng.choice(['cream','cream','cream','buff','rose','salmon','ivory','ochre','pearl'])
    tile=rng.choice(['tile','tile','tile','roof','roof','rust','roof','roof','clay','clay','slate'])
    h=f*3.37+.86
    box(m,0,0,h/2,w,d,h,c)
    plate(m,d/2,d, [(-w/2,h-.16),(w/2,h-.16),(0,h+k)],c)
    tiledroof(m,w,d,h,k,tile,detail)
    x=w*rng.uniform(-.26,.26)
    box(m,x,.2*d,h+k-.55,.763,.82,3.37,'pearl')
    box(m,x,.2*d,h+k+1.06,.927,.93,.27,'rust')
    box(m,x,.2*d,h+k+1.32,.646,.677,.24,'stone')
    if not detail:
        for i in range(2):
            for j in range(3):
                x=w*(j-1)*.282;y=-d*.5-.034;z=h-1.88-i*3.17
                box(m,x,y,z,1.23,.16,1.88,'glass')
                box(m,x,y-.064,z,.084,.089,1.886,'pale')
                box(m,x,y-.082,z+.286,1.255,.091,.093,'pale')
                box(m,x,y-.093,z-.965,1.41,.257,.135,'pale')
                box(m,x,y-.068,z+.947,1.374,.184,.138,'stone')
        box(m,0,0,h-.296,w+.186,d+.184,.243,'timber')
        box(m,0,0,h-3.382,w+.132,d+.117,.126,'stone')
        for s in [-1,1]:
            m.beam(((w*.5+.31)*s,-d*.5-.423,h),(0,-d*.5-.423,h+k),.144,.16,'cream')
            for i in range(4):
                box(m,(w*.5+.31)*s*(i+1)*.2,0,h+k*(1-(i+1)*.2)+.061,.065,d+.917,.126,'rust')
        front(m,0,-d*.5-.06,h+.628,.1,.406,'timber',8)
        front(m,0,-d*.5-.18,h+.628,.08,.33,'glass',8)
        return m
    timber=rng.choice(['timber','stone','chalk','stone','pale'])
    for j in range(f+1):
        z=.51+j*3.37
        box(m,0,0,z,w+.17,d+.17,.196,timber)
        if j==0 or j==f:box(m,0,0,z+.17,w+.29,d+.29,.18,'ivory')
    for i in (-1,1):
        for j in (-1,1):
            box(m,i*(w*.5-.124),j*(d*.5-.124),h*.5,.362,.362,h,timber)
        for level in range(2):
            for j in (-1,1):
                box(m,i*(w*.5+.014),j*(d*.256),h-1.99-level*3.37,.11,1.324,1.93,'glass')
    b=Mesh()
    n=3 if w>7 else 2
    for j in range(n):
        x=w*(j-(n-1)*.5)/n
        if j==n//2:
            lancet(b,x,-.07,.02,.957,3.616,'stone')
            lancet(b,x,-.135,.02,.799,3.421,'timber')
            for s in [-1,1]:
                box(b,x+.369*s,-.197,1.33,.706,.047,2.648,'oak')
                front(b,x+.155*s,-.224,1.18,.075,.069,'gold',10)
            continue
        lancet(b,x,-.045,.764,.841,2.58,'glass')
        box(b,x,-.086,1.908,.095,.101,2.28,'timber')
        box(b,x,-.082,2.32,1.68,.114,.095,'timber')
        box(b,x,-.165,.777,1.825,.398,.217,'chalk')
    shutter=rng.choice(['verde','oak','peacock','timber','wine'])
    for j in range(1,f):
        for i in range(n):
            u=w*(i-(n-1)*.5)/n;v=2.1+3.37*j
            box(b,u,-.02,v,1.137,.127,1.854,'glass')
            trim(b,u,-.087,v,1.13,1.85,'timber',.107)
            box(b,u,-.116,v,.077,.098,1.83,'white')
            box(b,u,-.114,v+.256,1.136,.087,.081,'white')
            box(b,u,-.143,v-.965,1.486,.358,.158,'pale')
            if w/n>2.31:
                for s in [-1,1]:
                    box(b,u+.861*s,-.102,v,.465,.081,1.958,shutter)
                    for vv in [-.748,.748]:box(b,u+.861*s,-.156,v+vv,.47,.042,.098,'timber')
        if j>1 and rng.random()<.36:
            box(b,0,-.478,j*3.37+.796,w*.79,1.143,.236,'pale')
            rail(b,0,-.989,j*3.37+.916,w*.765,.873,'bronze',round(w*2))
    if k>1.37:
        front(b,0,-.05,h+.664,.11,.564,'stone')
        front(b,0,-.156,h+.664,.039,.415,'glass')
        box(b,0,-.192,h+.664,.051,.084,.834,'white')
        box(b,0,-.192,h+.664,.847,.084,.064,'white')
    if rng.random()<.7:
        c=rng.choice(['wine','royal','teal','sun','vermilion'])
        for i in range(11):
            a=w*(i/11-.5);b1=a+w/11
            col=c if i%2==0 else 'ivory'
            b.face([(a,-1.83,2.93),(b1,-1.83,2.93),(b1,-.14,3.74),(a,-.14,3.74)],col)
            box(b,(a+b1)*.5,-1.83,2.746,w/11,.04,.366,col)
        for s in [-1,1]:
            post(b,w*.47*s,-1.82,0,2.937,.078,'timber',8)
    m.add(b,(0,-d/2,0))
    return m

def streets():
    rng=Random(4719)
    for layer,(n,r) in enumerate([(40,54),(50,68),(59,84),(67,103)]):
        for sector in range(8):
            m=Mesh()
            for i in range(round(sector*n/8),round((sector+1)*n/8)):
                a=tau*i/n+tau/(2*n)+.05*layer
                if abs(sin(a*2))<.105:continue
                w=(r-5.3)*2*tan(pi/n)-rng.uniform(.12,.61)
                d=rng.uniform(7.6,10.4)
                levels=rng.choice([3,4,4,4,5]) if layer==0 else rng.choice([3,4,5,5,6,6,7])
                rotadd(m,house(w,d,levels,rng.uniform(1.75,3.84),rng,layer==0),a,r+rng.uniform(-.45,.5))
            yield 'Houses_%02d_%02d'%(layer+1,sector+1),m

def spire(m,x,y,z,r,h,dark=False,roundtop=False):
    wall='gun' if dark else 'white';trim='iron' if dark else 'pale';accent='brass' if dark else 'earth';roof='slate' if dark else 'teal'
    post(m,x,y,z,h,r,wall,24)
    for v,l,R,c in [(h*.57,.317,1.07,trim),(h*.61,.229,1.059,accent),(h-3.03,.287,1.1,trim),(h-.95,.557,1.116,trim),(h-.31,.22,1.17,accent),(h-.09,.473,1.25,trim)]:
        post(m,x,y,v+z,l,R*r,c,24)
    for i in range(10):
        a=tau*i/10;u=r*.231
        p=Mesh()
        lancet(p,0,-r*.982,z+h-2.897,u,1.851,'glass')
        box(p,r*.301,-r*.967,z+h*.5,r*.092,r*.18,h-.4,trim)
        m.add(p,(x,y,0),a)
    if roundtop:
        lathe(m,x,y,[(z+h+.365+r*1.65*sin(a*pi/20),max(.001,1.258*r*cos(a*pi/20))) for a in range(11)],32,roof)
        H=z+h+.365+r*1.65
    else:
        lathe(m,x,y,[(z+h+.382,r*1.236),(z+h+.48,r*1.27),(z+h+1.87,r*.917),(z+h+r*4.02,.126)],20,roof)
        H=z+h+4.02*r
        for j in range(3):post(m,x,y,z+h+2.+j*.72*r,.113,r*(.99-.198*j),accent,20)
    post(m,x,y,H,.881,.143,'bronze',8)
    orb(m,x,y,H+.941,.261,'gold',8,4)
    post(m,x,y,H+1.17,1.186,.107,'gold',8,.008)

def palace():
    m=Mesh()
    w,d,h=43.,37.,25.
    box(m,0,0,h*.5,w,d,h,'gun')
    for j in range(4):
        box(m,0,0,4.+j*6.78,w+1.28,d+1.28,.656,'iron')
        box(m,0,0,4.45+j*6.78,w+1.57,d+1.57,.245,'brass')
    for k in range(4):
        p=Mesh()
        for i in range(-4,5):
            x=i*3.69
            box(p,x-1.76,-.44,13.1,.571,1.46,26.2,'iron')
            for j in [0,1,2]:
                z=5.41+j*6.48
                lancet(p,x,-.152,z,1.41,5.12,'iron')
                lancet(p,x,-.221,z+.245,1.12,4.73,'glass')
                for s in [-.57,0,.57]:
                    box(p,x+s,-.313,z+2.369,.114,.105,4.2,'brass')
            post(p,x-1.76,-.397,26.,3.67,.55,'iron',8,.07)
            orb(p,x-1.76,-.397,29.84,.174,'gold')
        a=k*pi/2;m.add(p,(w*.5*sin(a),-d*.5*cos(a),0),a)
    for s in [-1,1]:
        for t in [-1,1]:spire(m,20*s,17*t,0,3.626,34.79,True)
        spire(m,s*7.72,-19.047,0,2.126,30.29,True)
    post(m,0,0,h,10.31,13.06,'gun',48)
    for z in [25.2,26.3,33.95,34.63,35.62]:post(m,0,0,z,.44,13.7,'iron',48)
    for i in range(24):
        b=Mesh();lancet(b,0,-12.975,27.01,1.23,6.394,'glass')
        box(b,1.54,-12.97,30.2,.22,.58,7.934,'iron')
        box(b,0,-13.062,30.251,.14,.12,6.371,'brass')
        m.add(b,angle=tau*i/24)
    lathe(m,0,0,[(36.06+15.8*sin(a*pi/36),max(.01,13.91*cos(a*pi/36))) for a in range(19)],72,'slate')
    for i in range(24):
        a=tau*i/24
        for j in range(15):
            m.cyl(*[polar(a,14.*cos(t*pi/30),36.08+15.8*sin(t*pi/30)) for t in [j,j+1]],.129,'brass',7)
    spire(m,0,0,50.,2.145,7.438,True)
    return m

def skyline():
    rng=Random(109)
    m=Mesh()
    for i in range(22):
        a=(i+.45)*tau/22
        if abs(a-pi/2)<.3:continue
        x,y,_=polar(a,rng.uniform(61,83))
        spire(m,x,y,0,rng.uniform(1.43,3.06),rng.uniform(18,32),False,i%3==1)
    yield 'Belfries',m
    # Elevated radial bridges lead to the next ring. Open arches preserve the sky.
    for j in range(3):
        m=Mesh()
        for i in range(19*j,19*(j+1)):
            a=i*tau/57
            b=Mesh();w=290*tan(pi/57)
            H=38.9+2.13*sin(a*2);r=w-3.1
            box(b,w,0,H*.5,6.28,8.9,H,'darkstone')
            box(b,w,0,H*.5,4.93,9.54,H,'stone')
            for z,t,r0 in [(H-3.2,1.73,7.12),(H-1.4,1.03,8.1),(H-.25,.79,9.44)]:
                box(b,w,0,z,r0,10.1,t,'pale')
            for k in range(12):
                t1=pi*k/12;t2=pi*(k+1)/12
                x1,z1=r*cos(t1),H+r*sin(t1)
                x2,z2=r*cos(t2),H+r*sin(t2)
                plate(b,3.6,7.2,[(x1,53.73),(x2,53.73),(x2,z2),(x1,z1)],'stone')
            for s in [-1,1]:box(b,s*(r+w)/2,0,(H+53.73)/2,w-r,7.19,53.73-H,'stone')
            arc(b,0,-3.54,H,r-.1,r+1.47,'pale',.84,16,gap=.002)
            for z,h,d0,c in [(53.73,1.78,9.05,'pale'),(55.46,2.13,8.4,'stone'),(57.,1.07,9.43,'pale')]:
                box(b,0,0,z,2*w+.31,d0,h,c)
            rotadd(m,b,a,290.)
        yield 'Outer_bridge_%02d'%j,m
