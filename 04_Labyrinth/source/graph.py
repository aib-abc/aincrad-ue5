"""Pigment, weathering and an atmospheric perspective pass. Blender 5.2."""
import bpy, os, math, functools
from math import pi,sin,cos
from mathutils import Vector

def rgba(t):
    if type(t)==str:
        t=t.split('#')[-1]
        return tuple((c/12.92 if c<.04045 else ((c+.055)/1.055)**2.4) for c in [int(t[k:k+2],16)/255 for k in (0,2,4)])+(1.,)
    return (t,t,t,1.) if type(t) in (float,int) else t
def setin(tree,port,val):
    if isinstance(val,bpy.types.NodeSocket): tree.links.new(val,port)
    elif val is not None: port.default_value=val
class Graph:
    def __init__(self,t):
        self.t=t
        self.t.nodes.clear()
        self.rows={}
    def node(self,kind,x,*inputs,tag='',**props):
        m=self.t.nodes.new(kind)
        for k,t in props.items():setattr(m,k,t)
        y=self.rows.get(x,350)
        m.location=(x*245,y); self.rows[x]=y-min(710,165+len(m.inputs)*26)
        if tag:m.label=tag
        for i,v in enumerate(inputs):setin(self.t,m.inputs[i],v)
        return m
    def math(self,op,x,a,b=None,c=None,clip=False):
        return self.node('ShaderNodeMath',x,a,b,c,operation=op,use_clamp=clip).outputs[0]
    def vec(self,op,x,a,b=None):
        return self.node('ShaderNodeVectorMath',x,a,b,operation=op).outputs[0]
    def noise(self,x,v,scale,detail,rough=.59,dist=0):
        return self.node('ShaderNodeTexNoise',x,v,None,scale,detail,rough,2.,None,None,dist).outputs
    def mix(self,x,f,a,b,op='MIX'):
        return self.node('ShaderNodeMixRGB',x,f,a,b,blend_type=op).outputs[0]
    def tint(self,x,v,a,b):
        return self.math('MULTIPLY_ADD',x,v,a,b)
    def composite(self,x,f,a,b,op='MIX',tag=''):
        m=self.node('ShaderNodeMix',x,f,None,None,None,None,None,a,b,data_type='RGBA',blend_type=op,tag=tag)
        return m.outputs[2]
    def ramp(self,x,v,pts):
        m=self.node('ShaderNodeValToRGB',x,v)
        ramp=m.color_ramp
        for i,(pos,t) in enumerate(pts):
            e=ramp.elements[i] if i<2 else ramp.elements.new(pos)
            e.position=pos; e.color=rgba(t)
        return m.outputs[0]
