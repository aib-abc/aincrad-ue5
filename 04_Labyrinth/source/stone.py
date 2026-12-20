from math import sin,cos,pi,tau,sqrt,hypot,radians,atan2,ceil
from random import Random
from geom import Mesh
from graph import Graph,rgba,setin
from mathutils import Vector
import bpy
rng=Random(7409)
rnd=rng.uniform
pick=rng.choice
def palette():
    p={}
    def mat(key,color,r=.62,m=.0,g=0,kind='granite'):
        a=bpy.data.materials.new(key)
        p[key]=a
        a.use_nodes=True
        a.diffuse_color=val=rgba(color)
        a.roughness=r; a.metallic=m
        graph=Graph(a.node_tree)
        sh=graph.node("ShaderNodeBsdfPrincipled",8)
        sh.inputs["Base Color"].default_value=val
        sh.inputs["Metallic"].default_value=m
        sh.inputs["Roughness"].default_value=r
        if g:
            sh.inputs["Emission Color"].default_value=val
            sh.inputs["Emission Strength"].default_value=g
        else:
            pos=graph.node("ShaderNodeNewGeometry",0).outputs['Position']
            wp=graph.vec('MULTIPLY',1,pos,{'floor':(2.1,1.5,1),'water':(2.7,6,1),'granite':(1.6,1.6,.77),'alloy':(2.5,2.5,2.5)}[kind])
            broad=graph.noise(2,wp,1.2,5.,.62,.33)[0]
            grain=graph.noise(2,wp,14.5 if kind!='water' else 1.,3.1,.61,.14)[0]
            vein=graph.ramp(3,broad,[(.18,.21),(.4,.59),(.53,.96),(.71,1.41),(.93,1.9)])
            tint=graph.mix(4,.90,val,vein,'MULTIPLY')
            blend=graph.mix(5,.16,tint,grain,'MULTIPLY')
            setin(graph.t,sh.inputs['Base Color'],blend)
            rough=graph.tint(4,broad,.12 if kind=='water' else .33,max(.01,r-.16))
            setin(graph.t,sh.inputs['Roughness'],rough)
            height=graph.mix(4,.5,broad,grain,'MIX')
            bump=graph.node('ShaderNodeBump',6,.37,{'alloy':.008,'floor':.022,'granite':.066,'water':.037}[kind],None,height)
            setin(graph.t,sh.inputs['Normal'],bump.outputs[0])
        graph.node("ShaderNodeOutputMaterial",9,sh.outputs[0])
    for i,c in enumerate(['645f54','746953','78705c','7b7264','696157','857961']):
        mat('block%d'%i,c,.7)
    for i,c in enumerate(['555557','545962','61646b','696764','615f5b','605e61','535664','656364']):
        mat('slab%d'%i,c,.368+rnd(-.033,.041),.065,kind='floor')
    for key,c in [('rock','3e424a'),('dusk','303339'),('grey','545758'),('trim','8a8677'),('dark','28272b'),('aged','837463'),('lintel','a0947c'),('jade','475450'),('grout','26232a'),('slate','40515b'),('black','151722')]:
        mat(key,c,.54,.08)
    for key,c,r,m in [('gun','505766',.38,.74),('edge','85909b',.39,.65),('copper','8b643c',.55,.56),('brass','b28d5c',.38,.63),('gold','e5b974',.33,.68),('iron','272c39',.45,.54),('door','3b515d',.49,.42)]:
        mat(key,c,r,m,kind='alloy')
    mat('water','154655',.16,.31,kind='water')
    for key,c,g in [('flux','038bff',4.5),('flare','22d6ff',9),('white','a2f5ff',15),('spirit','4470ff',3.1),('mark','25d2f0',1.65),('ember','f35923',5.2),('flame','ffb257',8.),('hot','ffe5b3',13),('spark','fcca82',3.8),('line','c17d3b',.35),('vein','14689a',.83)]:
        mat(key,c,.38,.2,g)
    return p
blocks=['block%d'%i for i in range(6)]
slabs=['slab%d'%i for i in range(8)]
def arc(m,cx,y,cz,r0,r1,depth,a,b,k,n=24):
    for i in range(n):
        start=a+(b-a)*i/n;end=a+(b-a)*(i+1)/n
        q=pick(k) if type(k)==list else k
        m.block([(cx+r*cos(t),y+d,cz+r*sin(t)) for t in (start,end) for r,d in [(r0,-.5*depth),(r1,-.5*depth),(r1,.5*depth),(r0,.5*depth)]],q)
def circle(m,ri,ro,z,h,k,n=96,phase=0,frac=1,cx=0,cy=0):
    for i in range(n):
        s=phase+tau*i/n
        t=s+tau*frac/n
        m.block([(cx+r*cos(a),cy+r*sin(a),z+u) for u in (0,h) for r,a in [(ri,s),(ro,s),(ro,t),(ri,t)]],pick(k) if type(k)==list else k)
def relief(m,pts,y,t,k):
    # Relief carved in the local XZ plane, with raised central ridge.
    signed=sum(pts[i-1][0]*v[1]-pts[i-1][1]*v[0] for i,v in enumerate(pts))
    if signed<0:pts=list(reversed(pts))
    far=[(x,y,z) for x,z in pts]
    center=tuple(sum(v[j] for v in far)/len(far) for j in range(3))
    top=[(x*.80+center[0]*.20,y-t,z*.8+center[2]*.2) for x,_,z in far]
    m.face(far[::-1],k)
    for i in range(len(top)):
        m.face([far[i-1],far[i],top[i],top[i-1]],k)
        m.face([top[i-1],top[i],(center[0],y-1.25*t,center[2])],k)
def diamond(m,x,y,z,w,h,t,k):
    relief(m,[(x,z-h),(x+w,z),(x,z+h),(x-w,z)],y,t,k)
def string(m,pts,r,k,n=6):
    for p,q in zip(pts,pts[1:]):m.cyl(p,q,r,k,n)
def bowl(m,xy,p,n=24):
    x,y=xy
    for (z0,r0,_),(z1,r1,k) in zip(p,p[1:]):
        m.cyl((x,y,z0),(x,y,z1),r0,k,n,r1)
def polybox(m,c,dim,k,b=.02):
    x,y,z=c; w,d,h=[v/2 for v in dim];b=min(b,h*.45,w*.4,d*.4)
    pts=[(x+p*(w-s),y+q*(d-s),z+v) for s,v in [(0,-h),(0,h-b),(b,h)] for p,q in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    off=len(m.v);m.v.extend(pts)
    m.f.extend([(off+3,off+2,off+1,off),tuple(range(off+8,off+12))])
    for i in range(8):
        a=off+i;nx=a+1 if i%4<3 else a-3
        m.f.append((a,nx,nx+4,a+4))
    m.m.extend([k]*10)
def point(x,y,z,r,a):return (x+r*cos(a),y+r*sin(a),z)
def head(m,x,y,z,s=1):
    # Heraldic ram carved from hammered metal, paired fluted horns.
    def path(p,yy,t,k):
        relief(m,[(x+a*s,z+b*s) for a,b in p],y+yy*s,t*s,k)
    path([(-.49,.56),(.49,.56),(.59,.12),(.29,-.37),(.21,-.85),(0,-.95),(-.21,-.85),(-.29,-.37),(-.59,.12)],0,.18,'copper')
    for d in [-1,1]:
        def wing(pts,yy,t,k):path([(d*u,v) for u,v in pts],yy,t,k)
        wing([(.01,.13),(.14,.53),(.61,.55),(.72,.3),(.24,-.02)],-.18,.18,'brass')
        wing([(.33,-.21),(.65,.06),(.41,-.57),(.23,-.70)],-.16,.1,'gold')
        wing([(.13,-.02),(.50,.103),(.31,-.11),(.18,-.13)],-.25,.035,'mark')
        coords=[(.41,.31,.02,.235),(.66,.55,.05,.26),(.98,.72,.10,.23),(1.23,.79,.22,.19),(1.38,.59,.34,.155),(1.40,.25,.42,.125),(1.32,-.09,.43,.090),(1.11,-.30,.36,.075),(.98,-.19,.34,.051),(.94,.05,.38,.003)]
        v=[(x+d*s*a,y-s*c,z+s*b) for a,b,c,r in coords]
        for i,(a,b) in enumerate(zip(v,v[1:])):
            r0=coords[i][3]*s;r1=coords[i+1][3]*s
            m.cyl(a,b,r0*1.04,'brass' if i<6 else 'gold',10,r1)
            if i<6:
                m.cyl(a,tuple((u*.81+w*.19) for u,w in zip(a,b)),r0*1.1,'gold',10,r0*1.07)
    path([(0,.44),(.14,-.46),(.20,-.78),(0,-.84),(-.20,-.78),(-.14,-.46)],-.27,.18,'brass')
    diamond(m,x,y-.4*s,z+.49*s,.095*s,.24*s,.045*s,'gold')

