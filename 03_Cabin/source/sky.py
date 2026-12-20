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

def lighting(sc,coll,folder):
    env=bpy.data.worlds.new('苍空 · 天光与手绘云层');sc.world=env;env.use_nodes=True
    g=Graph(env.node_tree)
    # Coordinate system for an infinite cylindrical panorama, centered on +Y.
    v=g.node('ShaderNodeTexCoord',0).outputs['Normal']
    v=g.vec('MULTIPLY',.5,v,(-1.,-1.,-1.))
    xyz=g.node('ShaderNodeSeparateXYZ',1,v).outputs
    a=g.math('ARCTAN2',2,xyz[0],xyz[1])
    u=g.tint(3,a,1.0/(math.pi*.55),.59)
    b=g.math('ARCSINE',2,xyz[2])
    y=g.math('MULTIPLY_ADD',3,b,1.01,.032,clip=True)
    uv=g.node('ShaderNodeCombineXYZ',4,u,y,0.).outputs[0]
    img=bpy.data.images.load(os.path.join(folder,'sky.png'));img.pack()
    image=g.node('ShaderNodeTexImage',5,uv,image=img,extension='MIRROR')
    sky=g.node('ShaderNodeBackground',6,image.outputs[0],1.52)
    fill=g.node('ShaderNodeBackground',6,(.518,.722,1.,1.),.92)
    rays=g.node('ShaderNodeLightPath',5)
    logic=g.math('MAXIMUM',6,rays.outputs['Is Camera Ray'],rays.outputs['Is Glossy Ray'])
    mix=g.node('ShaderNodeMixShader',7,logic,fill.outputs[0],sky.outputs[0])
    g.node('ShaderNodeOutputWorld',8,mix.outputs[0])
    sun=bpy.data.lights.new('湖畔 · 主光','SUN'); sun.energy=7.2
    sun.color=(1.,.785,.564); sun.angle=math.radians(1.6)
    key=bpy.data.objects.new(sun.name,sun);coll.objects.link(key)
    key.location=(45,-65,75)
    key.rotation_euler=Vector((-.52,.82,-.94)).to_track_quat('-Z','Y').to_euler()
    sc.view_settings.view_transform='AgX'
    sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=0.02


def compose(sc):
    sc.view_layers[0].use_pass_z=True;sc.view_layers[0].use_pass_normal=True
    comp=bpy.data.node_groups.new('轮廓与空气透视','CompositorNodeTree')
    sc.compositing_node_group=comp
    comp.interface.new_socket(name='画面',in_out='OUTPUT',socket_type='NodeSocketColor')
    g=Graph(comp)
    layers=g.node('CompositorNodeRLayers',0)
    z=layers.outputs['Depth'];im=layers.outputs['Image']
    # Scale-invariant Z discontinuities and changes of facing create fine sepia contours.
    log=g.math('LOGARITHM',1,z,2.71828)
    contour=g.node('CompositorNodeFilter',2,log,1.,'Sobel',tag='距离轮廓').outputs[0]
    linez=g.math('MULTIPLY',3,contour,2.4,clip=True)
    normal=g.node('CompositorNodeFilter',2,layers.outputs['Normal'],1.,'Sobel',tag='折角').outputs[0]
    linen=g.math('MULTIPLY',3,normal,.19,clip=True)
    line=g.math('MAXIMUM',4,linez,linen)
    line=g.node('CompositorNodeAntiAliasing',5,line).outputs[0]
    line=g.math('MULTIPLY',6,line,.33)
    col=g.composite(7,line,im,(.08,.066,.133,1.),'MULTIPLY','褐墨线')
    dist=g.math('MINIMUM',2,z,1580.)
    fog=g.math('MULTIPLY',3,dist,-.0029)
    transmission=g.math('POWER',4,math.e,fog)
    fog=g.math('SUBTRACT',5,1.,transmission)
    objectmask=g.math('LESS_THAN',4,z,2390.)
    fog=g.math('MULTIPLY',6,fog,objectmask)
    col=g.composite(8,fog,col,(.50,.698,.92,1.),tag='远景薄雾')
    col=g.node('CompositorNodeHueSat',9,col,.5,1.109,1.).outputs[0]
    glow=g.node('CompositorNodeGlare',10,col,'Fog Glow','High',1.42,tag='晨光')
    glow.inputs['Strength'].default_value=.14
    glow.inputs['Size'].default_value=.48
    g.node('NodeGroupOutput',11,glow.outputs[0])
    sc.render.use_compositing=True
    sc.render.compositor_device='CPU'


    # The compositor output stays editable as a node group in the .blend file.


