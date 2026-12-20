"""Run with Blender 5.2 --background --factory-startup --python source/build.py -- test"""
import sys,bpy,os,math
from pathlib import Path
from mathutils import Vector
src=Path(__file__).resolve().parent
root=src.parent
sys.path.insert(0,str(src))
from atmosphere import rgba,lighting,compose
import forms,plaza,city,garden
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
test='test' in args
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version=0
sc=bpy.context.scene
sc.name='起始之镇 · 转移门广场'
sc.unit_settings.system='METRIC'
colors=dict(azure='49b1e4',brass='ad7533',bronze='503d36',buff='dcc4a3',chalk='f3dfbf',clay='aa6248',clock='f8edd0',cream='ecc699',darkstone='8b7466',earth='9d634b',enamel='223047',glass='324656',glow='84f2ff',gold='e7b454',grout='776257',gun='4d4c57',honey='ddb991',ink='211d29',iron='65646b',ivory='ecd5af',light='ffca77',oak='995b36',ochre='c79e79',pale='ebd5b1',peacock='3e6262',pearl='dfc6a8',portal='1766c6',roof='b0452d',rose='e8aa89',royal='2c4b7a',rust='843d29',salmon='cb7752',slate='3e4a56',stone='b3997f',sun='e9a737',teal='387878',tile='c65830',timber='57362a',verde='607573',vermilion='c3412d',white='f4e7cc',wine='922037',crown='98b44a',leaf='679337',trees='306044')
mats={}
for k,hexcol in colors.items():
    d=rgba(hexcol)
    mat=bpy.data.materials.new(k)
    mat.diffuse_color=d;mat.use_nodes=True
    t=mat.node_tree;p=t.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=d
    met=k in ('brass','gold','bronze','iron','gun')
    p.inputs['Roughness'].default_value=.25 if k=='glass' else .34 if met else .76
    p.inputs['Metallic'].default_value=.69 if met else .05
    if k in ('portal','light','glow','azure','glass'):
        p.inputs['Emission Color'].default_value=d
        p.inputs['Emission Strength'].default_value=dict(portal=1.4,light=2.,glow=6.,azure=2.5,glass=.087)[k]
    elif not met and k not in ('leaf','crown','trees','ink','clock','enamel'):
        v=t.nodes.new('ShaderNodeNewGeometry');v.location=(-1180,-23)
        n=t.nodes.new('ShaderNodeTexNoise');n.location=(-941,56)
        t.links.new(v.outputs['Position'],n.inputs['Vector'])
        n.inputs['Scale'].default_value=1.7
        n.inputs['Detail'].default_value=5.
        n.inputs['Roughness'].default_value=.69
        col=t.nodes.new('ShaderNodeValToRGB');col.location=(-615,137)
        col.color_ramp.elements[0].color=tuple(c*.65 for c in d[:3])+(1.,)
        col.color_ramp.elements[1].color=tuple(c*1.17 for c in d[:3])+(1.,)
        col.color_ramp.elements[0].position=.19;col.color_ramp.elements[1].position=.812
        t.links.new(n.outputs[0],col.inputs[0]);t.links.new(col.outputs[0],p.inputs['Base Color'])
        b=t.nodes.new('ShaderNodeBump');b.location=(-562,-154)
        b.inputs['Strength'].default_value=.20;b.inputs['Distance'].default_value=.025
        t.links.new(n.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal'])
    mats[k]=mat

def col(n):
    c=bpy.data.collections.new(n);sc.collection.children.link(c)
    return c
def place(c,n,m,loc=(0,0,0)):
    if isinstance(m,forms.Mesh):
        d=bpy.data.meshes.new(n)
        d.from_pydata(m.v,[],m.f)
        table=dict.fromkeys(m.m)
        for i,k in enumerate(table):
            table[k]=i
            d.materials.append(mats[k])
        d.polygons.foreach_set('material_index',[table[k] for k in m.m])
        d.update()
        if d.validate():print('repaired',n,flush=True)
    else:d=m
    ob=bpy.data.objects.new(n,d);c.objects.link(ob);ob.location=loc
    return ob
rig=col('01  日光与机位')
def cam(n,eye,at,lens):
    d=bpy.data.cameras.new(n);d.lens=lens;d.clip_start=.08;d.clip_end=1600;d.passepartout_alpha=1.
    ob=place(rig,n,d,eye)
    ob.rotation_euler=(Vector(at)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
    return ob
cams=[cam('01  转移门广场',(-14.55,-32.75,5.78),(1.66,0,13.94),20.2),
      cam('02  中庭俯瞰',(22.53,-58.,58.4),(-1.56,0,3.5),24),
      cam('03  四面钟',(-12.12,-24.48,22.5),(0,0,23.86),31.2),
      cam('04  星盘',(-3.41,-12.1,1.55),(0,0,3.34),24.9)]
sc.camera=cams[0]
lighting(sc,rig,str(src));compose(sc)
for title,group in [('02  塔钟与蓝光转移门',forms.clock()),('03  黄洞石铺装与罗盘',plaza.plaza()),('04  广场列廊',plaza.loggia()),('05  花池与商摊',garden.garden()),('06  环市街巷',city.streets()),('07  远桥与塔群',city.skyline())]:
    c=col(title)
    for n,m in group:place(c,n,m)
    if '塔钟' in title:place(c,'04_Transfer_Gates',plaza.gate())
    if '远桥' in title:place(c,'Iron_Palace',city.palace(),(0,133,0))
    print(title,'built',flush=True)
for j in range(4):
    a=math.pi*j/2
    d=bpy.data.lights.new('门扉微光','POINT');d.color=(.09,.671,1.);d.energy=138.;d.shadow_soft_size=.77
    place(rig,'门扉微光 %d'%(j+1),d,forms.polar(a,2.81,3.55))
sc.render.engine='CYCLES'
sc.cycles.samples=24;sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=1;sc.cycles.glossy_bounces=2
sc.cycles.use_denoising=True;sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.045;sc.cycles.sample_clamp_indirect=3.
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB';sc.render.filepath='//preview/01.png'
sc.render.threads_mode='FIXED';sc.render.threads=5
try:
    p=bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type='OPTIX';p.refresh_devices()
    for d in p.devices:d.use=d.type=='OPTIX'
    sc.cycles.device='GPU' if any(d.use for d in p.devices) else 'CPU'
except Exception:sc.cycles.device='CPU'
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            v=area.spaces.active;v.shading.color_type='MATERIAL';v.overlay.show_overlays=False
            v.clip_start=.1;v.clip_end=2000;v.region_3d.view_distance=69
            v.region_3d.view_location=(0,0,11.5);v.region_3d.view_perspective='CAMERA'
print('scene',len(sc.objects),'tris',sum(sum(len(f.vertices)-2 for f in m.polygons) for m in bpy.data.meshes),flush=True)
if not test:bpy.ops.wm.save_as_mainfile(filepath=str(root/'02_Town.blend'),compress=True)
out=root/('work' if test else 'preview')
out.mkdir(exist_ok=True)
if test:
    sc.cycles.samples=4;sc.render.resolution_percentage=46
if test or 'render' in args:
    for i,ob in enumerate(cams):
        if i>=4 and not test:break
        sc.camera=ob
        sc.render.filepath=str(out/('%02d.png'%(i+1)))
        bpy.ops.render.render(write_still=True)

