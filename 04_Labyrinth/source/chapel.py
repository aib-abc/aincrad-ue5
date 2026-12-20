from stone import *

def floor():
    # Removable inlaid combat floor, an unbroken passage into the apse.
    p=Mesh();m=Mesh();f=Mesh()
    p.box((0,0,-.29),(30,47,.28),'grout')
    step=1.42
    for j in range(-16,16):
        y=(j+.5)*step
        for i in range(-10,10):
            x=(i+.5)*step
            if hypot(x,y)<9.3:continue
            polybox(p,(x,y,-.095+rnd(-.004,.004)),(step-.015,step-.015,.19),pick(slabs),.018)
    m.cyl((0,0,-.174),(0,0,.008),10.51,'grout',128)
    for i in range(9):
        n=[8,16,24,32,40,48,48,56,64][i]
        # Curved stone tiles align across band breaks.
        for j in range(n):
            a=tau*(j+.25*(i%2))/n;b=a+tau/n-.013/((i+1)*1.16);mat=pick(slabs)
            r0=max(.17,1.166*i+.006);r1=1.166*(i+1)-.007
            h=rnd(.042,.045)
            for v in range(4):
                start=a+(b-a)*v/4;end=a+(b-a)*(v+1)/4
                m.block([(r*cos(q),r*sin(q),z) for z in (-.08,h) for r,q in [(r0,start),(r1,start),(r1,end),(r0,end)]],mat)
    m.cyl((0,0,.009),(0,0,.052),.188,'brass',16)
    for ri,w,k in [(1.13,.077,'gold'),(2.2,.048,'brass'),(3.46,.12,'copper'),(4.57,.088,'copper'),(6.67,.074,'brass'),(6.88,.152,'copper'),(7.14,.038,'brass'),(8.12,.093,'brass'),(9.21,.039,'brass'),(9.34,.091,'brass'),(10.23,.111,'brass'),(10.39,.16,'gold')]:
        circle(f,ri,ri+w,.037,.032,k,128)
    for i in range(32):
        a=i*tau/32
        for d in (-1,1):
            rmax=6.57 if i%4==0 else 5.35 if i%2==0 else 3.35
            for ra,rb,da,db,w,k in [(1.2,rmax,.079,0,.053,'brass'),(6.71,7.64,.089,0,.045,'brass'),(7.64,8.11,0,.071,.039,'brass'),(9.48,10.16,.075,.024,.034,'copper')]:
                f.beam(point(0,0,.063,ra,a+d*da),point(0,0,.063,rb,a+d*db),w,.025,k)
        p0=point(0,0,.073,7.61,a)
        f.cyl(p0,(p0[0],p0[1],.102),.104,'line' if i%4 else 'mark',4)
    for i in range(128):
        a=tau*i/128
        f.beam(point(0,0,.061,9.86 if i%4 else 9.61,a),point(0,0,.061,10.22,a),.044,.032,'brass')
    for s in (-1,1):
        for i in [-1,1]:
            for x,w,k in [(3.3,.16,'brass'),(3.47,.036,'gold'),(3.64,.088,'copper')]:
                f.box((s*x,i*16.44,.011),(w,13.06,.023),k)
            for j in range(10):
                y=10.1+j*1.28
                for t in [-1,1]:f.beam((s*3.71,i*(y+.34*t),.019),(s*4.14,i*y,.019),.068,.02,'brass')
    return p,m,f
def stair(w,depth,h,n):
    m=Mesh()
    for i in range(n):
        y=(i+.5)*depth; z=(i+1)*h
        polybox(m,(0,y,z/2),(w,depth+.004,z),pick(['grey','aged','rock']),.037)
        m.box((0,y-depth/2-.009,z-.048),(w-.06,.039,.054),'brass')
        for s in [-1,1]:polybox(m,(s*(w*.5+.25),y,z*.5+.06),(.5,depth+.008,z+.18),'trim')
    return m

def portico(span=5,height=7,corridor=False):
    # Local front is -Y.
    m=Mesh();r=span/2-.61
    for s in [-1,1]:
        x=s*(span*.5-.28)
        for z,w,d,h,k in [(.32,1.31,1.5,.67,'rock'),(.745,1.12,1.35,.23,'trim'),(.96,.89,1.16,.26,'brass'),((height+1)/2,.84,1.06,height-1,'grey'),(height-.36,.99,1.14,.15,'copper'),(height-.19,1.31,1.27,.26,'aged')]:
            polybox(m,(x,0,z),(w,d,h),k)
        for t in (-1,1):
            m.box((x+t*.31,-.552,height*.5+.48),(.065,.092,height-1.7),'brass')
        m.box((x,-.55,height*.5+.48),(.34,.076,height-1.7),'jade' if corridor else 'rock')
        for z in (1.4,height-.82):
            diamond(m,x,-.61,z,.195,.36,.057,'brass')
        diamond(m,x,-.61,.5*(height+1),.146,.23*height,.055,'gun')
        diamond(m,x,-.693,.5*(height+1),.083,.36,.016,'vein' if corridor else 'line')
    n=16
    for i in range(n):
        a=pi*i/n;b=pi*(i+1)/n
        arc(m,0,-.045,height,r,r+.68,1.06,a+.003,b-.003,pick(['rock','grey','grey','aged']),3)
    for dr,y,d,w,k in [(-.065,-.433,.4,.112,'brass'),(.075,-.544,.17,.065,'gun'),(.59,-.59,.16,.076,'brass'),(.73,-.35,.6,.215,'grey')]:
        arc(m,0,y,height,r+dr,r+dr+w,d,0,pi,k,48)
    diamond(m,0,-.64,height+r+.31,.29,.59,.17,'copper')
    return m
def sidewall():
    # One vaulted bay, with a recess framed by columns.
    m=Mesh()
    for i in range(17):
        for j in range(3):
            x=(j-1)*1.66
            polybox(m,(x,.98+rnd(-.044,.044),(i+.5)*.98),(1.642,.883,.96),pick(blocks),.022)
    m.add(portico(),(0,0,0))
    for z,h,d,k in [(.25,.5,1.07,'grey'),(.63,.19,.93,'trim'),(.83,.17,.80,'brass'),(3.6,.17,.74,'aged'),(6.21,.21,.78,'trim'),(7.01,.24,.82,'copper'),(9.62,.19,1.,'brass'),(9.94,.50,1.27,'grey'),(10.26,.11,1.38,'brass'),(14.9,.29,1.33,'trim')]:
        m.box((0,.52,z),(4.998,d,h),k)
    # Deep arched niche and relief.
    m.box((0,.41,4.62),(2.46,.18,5.98),'rock')
    for s in [-1,1]:
        x=s*1.14
        m.box((x,.226,4.55),(.12,.14,5.83),'copper')
        m.box((x*.7,.245,4.55),(.28,.14,5.65),'grey')
        m.beam((x,.22,7.39),(0,.22,8.29),.138,.17,'copper')
        m.beam((0,.19,2),(s*.62,.19,3.42),.121,.087,'brass')
        m.beam((s*.62,.19,3.42),(s*.43,.19,5.04),.13,.087,'brass')
    head(m,0,.08,5.55,.74)
    diamond(m,0,.19,3.98,.18,1.02,.117,'brass')
    diamond(m,0,.032,4.08,.088,.442,.029,'line')
    for i in range(-2,3):
        x=i*.83
        m.box((x,.25,12.53),(.68,.32,4.1),'black')
        for t in [-1,1]:
            m.box((x+t*.321,.027,12.55),(.099,.27,4.15),'aged')
            m.box((x+t*.181,.075,12.6),(.045,.09,3.96),'brass')
        diamond(m,x,.08,12.83,.21,1.49,.04,'copper')
    return m
def vast_pier():
    m=Mesh()
    for wz,wd,z,h,k in [(1.85,2.17,.36,.72,'rock'),(1.74,2.03,.82,.2,'aged'),(1.59,1.88,1.02,.198,'copper'),(1.37,1.67,1.41,.58,'grey'),(1.29,1.49,6.39,9.42,'rock'),(1.46,1.68,10.76,.29,'brass'),(1.72,1.86,11.16,.49,'aged'),(1.93,2.17,11.54,.27,'copper'),(2.16,2.58,11.88,.48,'grey')]:
        polybox(m,(0,0,z),(wz,wd,h),k)
    for j in range(-2,3):
        x=j*.244
        m.cyl((x,-.75,1.69),(x,-.75,10.61),.123,'grey' if j%2 else 'aged',10)
    for i in [1.86,3.2,7.92,10.37]:
        m.box((0,0,i),(1.34,1.83,.087),'copper')
    for s in [-1,1]:
        m.beam((s*.38,-.91,8.41),(0,-.91,5.21),.108,.086,'brass')
        m.beam((s*.38,-.91,8.41),(0,-.91,10.11),.108,.086,'brass')
    diamond(m,0,-.95,8.1,.28,.99,.115,'gun')
    diamond(m,0,-1.11,8.1,.136,.67,.036,'line')
    return m
def vault():
    m=Mesh()
    for r,d,w,k in [(12.45,.78,1.08,'rock'),(12.33,.97,.23,'aged'),(12.17,.7,.2,'copper'),(12.09,.22,.13,'brass')]:
        arc(m,0,0,11.87,r,r+w,d,0,pi,k,48)
    for i in range(1,24):
        a=i*pi/24
        arc(m,0,0,11.87,12.,12.64,1.,a-.007,a+.007,'brass',1)
    return m
def backwall():
    m=Mesh()
    m.box((0,.603,10),(30,1.08,21),'rock')
    for i in range(18):
        for j in range(-7,8):
            polybox(m,(j*1.89,-.06+rnd(-.05,.04),i*1.05+.48),(1.865,.36,1.033),pick(blocks),.035)
    for i in [-1,1]:
        for j in range(3):
            x=i*(5.77+j*2.45)
            m.add(vast_pier(),(x,-1,0))
    for r,k,d,w in [(5.21,'dusk',.56,1.16),(5.10,'brass',.71,.23),(5.59,'copper',.83,.31),(5.96,'aged',.92,.62),(6.57,'gold',.70,.12)]:
        arc(m,0,-.69,7.47,r,r+w,d,0,pi,k,48)
        for s in [-1,1]:m.box((s*(r+w*.5),-.69,3.76),(w,d,7.52),k)
    # Central apse, raked spear relief and gilt rings.
    m.box((0,-.465,5.29),(9.86,.24,9.68),'dusk')
    arc(m,0,-.465,9.94,.02,4.43,.24,0,pi,'dusk',48)
    for i in range(-6,7):
        h=10.93-abs(i)*.91
        x=i*.69
        m.box((x,-.71,h*.5+.12),(.39,.15,h),'gun')
        diamond(m,x,-.788,h,.196,1.44,.088,'brass')
    for r,w,k,depth in [(4.23,.23,'copper',.31),(4.07,.10,'brass',.28),(3.36,.32,'aged',.39),(3.79,.045,'gold',.28),(3.07,.083,'brass',.39),(2.75,.046,'vein',.19)]:
        arc(m,0,-1.035,8.26,r,r+w,depth,0,tau,k,96)
    for i in range(64):
        a=tau*i/64
        arc(m,0,-1.154,8.26,3.68,4.12,.31,a-.008,a+.008,'gold',1)
        if i%4==0:arc(m,0,-1.039,8.26,4.45,4.88,.19,a-.018,a+.018,'brass',1)
    head(m,0,-1.36,8.16,1.96)
    diamond(m,0,-1.39,4.28,.33,1.7,.23,'brass')
    diamond(m,0,-1.68,4.28,.096,.97,.074,'mark')
    return m

