import bpy,sys,os,math
from pathlib import Path
src=Path(__file__).resolve().parent
root=src.parent
sys.path.insert(0,str(src))
from ornament import *
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene;sc.name='74  ·  迷宫区 / 青焰之厅'
def collection(name):
    c=bpy.data.collections.new(name);sc.collection.children.link(c);return c
rig=collection('01  取景')
lights=collection('02  青焰与天光')
hall=collection('03  战斗场')
shell=collection('04  柱廊与肋拱')
alloy=collection('05  门与后殿')
front=collection('06  门外回廊')
fire=collection('07  篝火')
p=palette()
def add(col,n,dat,loc=(0,0,0),a=0):
    if isinstance(dat,Mesh):
        d=bpy.data.meshes.new(n);d.from_pydata(dat.v,[],dat.f)
        lut={}
        for k in dict.fromkeys(dat.m):
            lut[k]=len(lut);d.materials.append(p[k])
        d.polygons.foreach_set('material_index',[lut[j] for j in dat.m])
        d.update()
        if d.validate():print('Validate',n)
    else:d=dat
    ob=bpy.data.objects.new(n,d);col.objects.link(ob);ob.location=loc;ob.rotation_euler.z=a;return ob
def light(name,pos,energy,col,sz,target=None):
    d=bpy.data.lights.new(name,'AREA' if target else 'POINT')
    d.energy=energy;d.color=col;ob=add(lights,name,d,pos)
    if target:
        d.shape='DISK';d.size=sz;ob.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    else:d.shadow_soft_size=sz
    return ob
def cam(name,eye,at,mm):
    d=bpy.data.cameras.new(name);d.lens=mm;d.clip_start=.07;d.clip_end=320;d.passepartout_alpha=1
    o=add(rig,name,d,eye);o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler();return o
for n,m in zip(['墙边石砖','场心石盘','黄铜嵌线'],floor()):add(hall,n,m)
for i in range(-4,5):
    for s in [-1,1]:
        add(shell,'兽首壁龛',sidewall(),(s*13.17,i*5,0),-s*pi/2)
for i in range(-4,4):
    y=i*5+2.5
    for s in [-1,1]:add(shell,'凹面束柱',vast_pier(),(s*12.21,y,0),-s*pi/2)
    add(shell,'肋拱',vault(),(0,y,0))
add(shell,'穹窿',nave())
add(alloy,'后殿兽徽',backwall(),(0,22.43,0))
add(alloy,'登阶',stair(11,.461,.177,8),(0,16.77,0))
m=Mesh();polybox(m,(0,21.47,.68),(11.,2.38,1.42),'aged',.069)
add(alloy,'后殿台基',m)
add(alloy,'迷宫门',gate(),(0,-22.44,0))
add(front,'水廊',gallery(),(0,-22.44,0))
def brazier(x,y,z,s,blue=True):
    m=Mesh();cresset(m,blue,rnd(0,6))
    ob=add(fire,'青焰台' if blue else '前室灯台',m,(x,y,z));ob.scale=(s,s,s)
    light('苍蓝火光' if blue else '铜盏火光',(x,y,z+2.16*s), (990 if blue else 890)*s*s,(.037,.388,1.) if blue else (1.,.312,.055),.56*s)
for s in [-1,1]:
    for i in range(-4,5):brazier(s*9.16,i*5,0,.98)
    for i in range(5):brazier(s*4.3,-24.46-i*5.,0,.81 if i else 1.17,False)
    brazier(s*4.72,19.84,1.405,1.16)
    light('侧廊冷辉',(s*10.11,3,13),3520,(.084,.34,1),5.7,(s*12.,3,6))
    light('殿顶反射',(s*4.1,15.24,7),1100,(.29,.62,1),3.52,(s*2.1,22.35,8))
light('月光',(2.,-3.,17.4),10100,(.338,.57,1.),7.9,(0,0,0))
light('天井蓝光',(-3.85,13.,16.),7400,(.09,.348,1.),5.9,(0,9,0))
light('兽徽侧光',(-4.,15.7,11.35),1430,(1.,.58,.29),3.,(0,21.3,9))
light('冠顶蓝光',(0,19.83,14.55),780,(.045,.331,1.),1.2)
light('门前反光',(2.75,-29.7,9.5),5220,(.284,.614,1.),5.,(-1.2,-22.3,7.6))
light('门前金光',(-4.1,-28.26,4),880,(1.,.664,.418),4.0,(0,-22.9,5))
light('水面反光',(-1.1,-33.2,10.4),2390,(.311,.57,.98),4.55,(0,-28.4,0))
light('门后余晖',(3.,-15.92,7.84),1480,(.39,.61,1.),3.8,(0,-22.44,5.8))
light('场心反射',(-1.7,5.7,10.3),3100,(.24,.56,1.),5.3,(0,-3,0))
cams=[cam('01  |  青焰之厅',(0,-21.1,2.45),(0,19.2,4.77),20.15),cam('02  |  守门兽纹',(-1.02,-38.12,2.75),(.0,-22.6,6.11),17.65),cam('03  |  黄铜星盘',(-8.4,-15.7,9.28),(.46,3.43,1.80),19.82),cam('04  |  后殿印记',(3.3,6.74,1.48),(-.73,20.,6.35),23.)]
sc.camera=cams[0]
sc.world=bpy.data.worlds.new('夜');sc.world.color=(.002,.008,.018)
sc.render.engine='CYCLES';sc.cycles.samples=30;sc.cycles.use_denoising=True;sc.cycles.adaptive_threshold=.042
sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2
sc.cycles.sample_clamp_indirect=4.9;sc.render.threads_mode='FIXED';sc.render.threads=5
try:
    pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
    for dev in pref.devices:dev.use=dev.type=='OPTIX'
    sc.cycles.device='GPU' if any(d.use for d in pref.devices) else 'CPU'
except:sc.cycles.device='CPU'
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=-.47
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.filepath='//preview/01.png'
sc.view_layers[0].use_pass_z=True
comp=bpy.data.node_groups.new('火焰高光与青雾','CompositorNodeTree')
sc.compositing_node_group=comp
comp.interface.new_socket(name='终画',in_out='OUTPUT',socket_type='NodeSocketColor')
g=Graph(comp);rl=g.node('CompositorNodeRLayers',0)
a=g.math('MULTIPLY',1,rl.outputs['Depth'],.011,clip=True)
col=g.composite(2,a,rl.outputs['Image'],(.017,.066,.126,1.))
col=g.node('CompositorNodeHueSat',3,col,.5,1.12,1.).outputs[0]
gl=g.node('CompositorNodeGlare',4,col,'Fog Glow','High',.87)
gl.inputs['Strength'].default_value=.30;gl.inputs['Size'].default_value=.49
g.node('NodeGroupOutput',5,gl.outputs[0])
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            a=area.spaces.active;a.clip_end=950;a.clip_start=.049
            a.overlay.show_overlays=False;a.shading.color_type='MATERIAL'
            a.region_3d.view_distance=19;a.region_3d.view_location=(0,0,5);a.region_3d.view_perspective='CAMERA'
print('geometry',len(sc.objects),sum(len(o.data.polygons) for o in sc.objects if o.type=='MESH'),flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(root/'04_Labyrinth.blend'),compress=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'test' in args or 'render' in args:
    test='test' in args;out=root/('work' if test else 'preview');out.mkdir(exist_ok=True)
    if test:sc.render.resolution_percentage=45;sc.cycles.samples=4
    for i,c in enumerate(cams):
        sc.camera=c;sc.render.filepath=str(out/('%02d.png'%(i+1)))
        bpy.ops.render.render(write_still=True)


