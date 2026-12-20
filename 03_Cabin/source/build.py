"""blender -b --factory-startup -P source/build.py -- test"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
import sky,cabin,alp
def camera(name,eye,at,lens):
 d=bpy.data.cameras.new(name);d.lens=lens;d.clip_start=.1;d.clip_end=1050;d.passepartout_alpha=1
 o=obj(rig,name,d,eye);o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler()
 return o
cams=[
 camera('01  木屋与林间石径',(12.8,-25.8,6.84),(1.05,-1.34,4.28),36),
 camera('02  湖上归来',(29.84,-11.861,3.138),(2.23,-1.96,3.95),33),
 camera('03  双人露台',(.38,-4.231,2.49),(4.44,-4.28,1.86),24),
 camera('04  湖心远望',(25.98,-32.2,14.75),(4.07,-1.69,2.63),36)]
sc.camera=cams[0]
sky.lighting(sc,rig,str(SRC));sky.compose(sc)
p=bpy.data.lights.new('檐下灯光','POINT');p.color=(1.,.59,.26);p.energy=39.;p.shadow_soft_size=.29
obj(rig,p.name,p,(-.461,-5.17,3.19))
cabin.build();alp.build()
import cedars
cedars.populate()
for screen in bpy.data.screens:
 for ar in screen.areas:
  if ar.type=='VIEW_3D':
   a=ar.spaces.active;a.clip_end=1600;a.clip_start=.1;a.shading.color_type='MATERIAL'
   a.overlay.show_overlays=False;a.region_3d.view_distance=27;a.region_3d.view_location=(0,0,4)
   a.region_3d.view_perspective='CAMERA'
sc.render.engine='CYCLES';sc.cycles.samples=24
sc.cycles.max_bounces=4;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=2;sc.cycles.use_denoising=True
sc.cycles.adaptive_threshold=.05;sc.cycles.sample_clamp_indirect=3.
sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGB'
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.render.resolution_percentage=100
sc.render.filepath='//preview/01.png'
try:
 p=bpy.context.preferences.addons['cycles'].preferences
 p.compute_device_type='OPTIX';p.refresh_devices()
 for d in p.devices:d.use=d.type=='OPTIX'
 sc.cycles.device='GPU' if any(d.use for d in p.devices) else 'CPU'
except Exception:sc.cycles.device='CPU'
print('Tris',sum(sum(len(p.vertices)-2 for p in m.polygons) for m in bpy.data.meshes),flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'03_Cabin.blend'),compress=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
if 'test' in args or 'render' in args:
 test='test' in args
 if test:sc.render.resolution_percentage=47;sc.cycles.samples=4
 sel=[i for i in args if i.isdigit()]
 for i,c in enumerate(cams):
  if sel and str(i+1) not in sel:continue
  sc.camera=c;sc.render.filepath=str(ROOT/('work' if test else 'preview')/('%02d.png'%(i+1)))
  bpy.ops.render.render(write_still=True)

