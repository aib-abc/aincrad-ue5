from chapel import *
def gate():
    # Portal centred at local zero, negative y faces the approach.
    m=Mesh()
    for s in (-1,1):
        m.box((s*9.47,.1,11),(10.2,.85,22.8),'grey')
        for i in range(16):
            for j in range(5):
                x=s*(5.29+j*1.93)
                polybox(m,(x,-.53+rnd(-.07,.04),i*.93+.42),(1.89,.47,.91),pick(blocks),.025)
        m.add(vast_pier(),(s*6.3,-1.07,0))
        m.add(vast_pier(),(s*10.8,-1.07,0))
    m.box((0,0,17.2),(9.,.89,10.46),'grey')
    for r,w,y,d,k in [(4.17,1.8,0,1.6,'rock'),(4.13,.19,-.68,.57,'brass'),(4.32,.15,-.71,.67,'iron'),(4.49,.32,-.79,.64,'edge'),(4.85,.60,-.7,.74,'grey'),(5.48,.13,-.9,.48,'gold'),(5.60,.27,-.88,.37,'copper')]:
        arc(m,0,y,8,r,r+w,d,0,pi,k,72)
        for s in [-1,1]:m.box((s*(r+w/2),y,4),(w,d,8),k)
    for i in range(28):
        a=pi*i/28;b=pi*(i+1)/28
        arc(m,0,-1.12,8,4.86,5.41,.4,a+.005,b-.005,pick(['grey','aged','trim']),2)
        c=.5*(a+b)
        x=5.13*cos(c);z=8+5.13*sin(c)
        m.cyl((x,-1.29,z),(x,-1.41,z),.092,'brass',8)
    for s in (-1,1):
        for i in range(12):
            polybox(m,(s*5.14,-1.12,(i+.5)*.665),(.53,.4,.641),pick(['grey','aged','trim']),.03)
        for face in [0,1]:
            leaf=Mesh()
            leaf.box((s*2.12,0,4),(4.19,.48,8),'door')
            a0=0 if s==1 else pi*.5
            arc(leaf,0,0,8,.01,4.21,.48,a0,a0+pi*.5,'door',32)
            for j in range(7):
                x=(j+.5)*.57
                z=7.75+sqrt(4.17**2-x*x)
                leaf.box((s*x,-.268,z/2),(.55,.074,z),'door' if j%2 else 'slate')
            for x,w,y,d,k in [(.12,.14,-.29,.17,'brass'),(.25,.13,-.39,.13,'copper'),(.39,.08,-.37,.12,'gold'),(3.95,.22,-.28,.16,'copper'),(3.76,.094,-.37,.12,'gold')]:
                z=7.99+sqrt(max(0,3.83**2-x**2)) if x<1 else 8
                leaf.box((s*x,y,z/2),(w,d,z),k)
            for r,w,k in [(3.7,.084,'gold'),(3.81,.23,'copper'),(4.02,.085,'brass')]:
                arc(leaf,0,-.351,8,r,r+w,.14,a0,a0+pi*.5,k,36)
            for z in [.49,2.35,7.84]:
                polybox(leaf,(s*2.13,-.366,z),(3.85,.16,.35),'iron')
                for t in [-1,1]:leaf.box((s*2.13,-.467,z+t*.122),(3.85,.049,.047),'brass')
                for j in range(10):
                    x=s*(.52+j*.365)
                    leaf.cyl((x,-.48,z),(x,-.539,z),.067,'gold',8,.052)
            for z in [1.32,5.21,8.68]:
                polybox(leaf,(s*3.68,-.486,z),(1.05,.21,.53),'gun')
                leaf.cyl((s*4.14,-.47,z-.43),(s*4.14,-.47,z+.43),.18,'gold',8)
                diamond(leaf,s*3.16,-.566,z,.51,.26,.104,'brass')
            for i in range(5):
                x=3.57-.34*i
                z=9.28+.38*i
                pts=[(s*x,z),(s*(x-.07),z-.43),(s*(x-1.42),6.85-.20*i),(s*(x-1.37),7.48)]
                relief(leaf,pts,-.391,.115,'brass')
            for j in range(4):
                x=3.37-.67*j
                diamond(leaf,s*x,-.345,1.42,.27,.66,.114,'brass')
                diamond(leaf,s*x,-.485,1.42,.11,.34,.039,'gun')
            for r,w,k in [(2.64,.19,'copper'),(2.45,.078,'gold'),(2.03,.27,'gun'),(1.88,.066,'brass'),(1.63,.053,'vein')]:
                a=-pi/2+.012 if s>0 else pi/2+.012
                arc(leaf,0,-.557,5.16,r,r+w,.25,a,a+pi-.024,k,56)
            for j in range(21):
                a=pi/2-.1-j*.146
                diamond(leaf,s*2.191*cos(a),-.683,5.16+2.191*sin(a),.087,.119,.055,'gold')
            for j in range(10):
                a=pi*(.02+j*.10)
                x=1.02+.285*cos(2*a);z=3.7+.285*sin(2*a)
                leaf.cyl((s*x,-.67,z),(s*x,-.746,z),.046,'copper',6)
            arc(leaf,s*1.02,-.781,3.62,.205,.276,.085,0,tau,'gold',28)
            diamond(leaf,s*1.02,-.686,3.92,.19,.17,.159,'copper')
            if face: 
                m.add(leaf,(0,.23,0),pi)
            else:m.add(leaf,(0,-.26,0))
    for angle,d in [(0,-.26),(pi,.23)]:
        seal=Mesh()
        head(seal,0,-.85,5.36,1.49)
        diamond(seal,0,-.52,9.57,.51,1.83,.15,'brass')
        diamond(seal,0,-.792,9.57,.199,1.14,.041,'mark')
        m.add(seal,(0,d,0),angle)
    return m

def cresset(m,blue,phase=0):
    bowl(m,(0,0),[(0,.65,None),(.15,.65,'rock'),(.22,.58,'trim'),(.34,.53,'brass'),(.54,.37,'rock'),(.62,.29,'gold'),(.91,.24,'iron'),(1.23,.33,'gun'),(1.29,.38,'copper'),(1.53,.76,'iron'),(1.62,.82,'gold'),(1.68,.81,'gun'),(1.74,.69,'brass'),(1.78,.58,'iron')],12)
    for i in range(8):
        a=tau*i/8
        m.cyl(point(0,0,.14,.52,a),point(0,0,1.42,.36,a),.052,'brass',6,.038)
        m.cyl(point(0,0,1.39,.44,a),point(0,0,2.12,.86,a),.091,'gold',6,.01)
    def plume(x,y,r,h,a,k):
        off=len(m.v)
        for i,(v,u,b) in enumerate([(0,.74,0),(.27,1.,.24),(.48,.77,-.13),(.70,.35,-.71),(.89,.21,-.24),(1,.004,.36)]):
            for j in range(7):
                theta=tau*j/7+.31*i
                vx=x+b*r*cos(a)+cos(theta)*u*r
                vy=y+b*r*sin(a)+sin(theta)*u*r
                m.v.append((vx,vy,1.76+h*v))
            if i:
                for j in range(7):
                    l=off+(i-1)*7+j;t=off+(i-1)*7+(j+1)%7
                    m.f.append((l,t,t+7,l+7));m.m.append(k)
    plume(0,0,.33,rnd(1.14,1.98),phase,'flux' if blue else 'flame')
    for j in range(12):
        a=tau*j/12+phase
        r=.33 if j%2 else .41
        plume(r*cos(a),r*sin(a),rnd(.09,.21),rnd(.38,1.21),a,pick(['white','flux','flare','flare'] if blue else ['ember','hot','flame']))
    for i in range(25):
        z=rnd(2.12,4.41);x=rnd(-.61,.61);y=rnd(-.57,.57)
        m.cyl((x,y,z),(x+.013,y,z+rnd(.02,.084)),rnd(.005,.019),'flare' if blue else 'flame',4,.002)
def nave():
    m=Mesh()
    for i in range(9):
        arc(m,0,(i-4)*5.,11.78,13.15,13.55,5.013,0,pi,'dusk',40)
    for x in range(-7,8):
        a=(x+8)*pi/16
        arc(m,0,0,11.78,12.97,13.24,45.62,a-.008,a+.008,'copper',1)
    for s in (-1,1):
        m.box((s*13.74,0,11),(1.2,46,22.66),'rock')
        m.box((0,s*22.77,22.68),(30,.45,5.5),'dusk')
    return m
def gallery():
    m=Mesh()
    for i in range(25):
        for j in range(-4,5):
            x=j*1.04
            polybox(m,(x,-.595-i*1.07,-.165),(1.022,1.056,.31),pick(slabs),.034)
    for s in [-1,1]:
        m.box((s*5.71,-12.5,-.43),(2.5,26,.58),'water')
        for x,w,z,h,k in [(3.87,.172,.009,.05,'brass'),(4.1,.051,.011,.052,'gold'),(4.56,.32,.02,.102,'trim'),(6.55,.67,.23,.56,'grey'),(7.22,.71,6.07,12.82,'rock')]:
            m.box((x*s,-12.5,z),(w,26,h),k)
        for j in range(1,24):
            for t in [-1,1]:m.beam((3.91*s,-j-.37*t,.039),(3.58*s,-j,.039),.046,.02,'brass')
        for j in range(5):m.add(sidewall(),(s*7.12,-2.8-5*j,0),-s*pi/2)
    m.box((0,-12.5,15.7),(16,26,1),'dusk')
    for i in range(5):m.add(portico(12,8,True),(0,-3.5-i*5.,0))
    return m

