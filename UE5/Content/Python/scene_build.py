"""UE5.6 - static editorial levels. Run from an editor with the Python plugin."""
from pathlib import Path
from math import cos,sin,atan2,degrees,hypot
import os, re, json, unreal as u
ROOT=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()
SRC=ROOT/'SourceArt'
E=u.EditorAssetLibrary
M=u.MaterialEditingLibrary
A=u.AssetToolsHelpers.get_asset_tools()
actor=u.get_editor_subsystem(u.EditorActorSubsystem)
level=u.get_editor_subsystem(u.LevelEditorSubsystem)
us=u.get_editor_subsystem(u.UnrealEditorSubsystem)
V=u.Vector
C=u.LinearColor
BASE='/Game/Aincrad'
COMMON=BASE+'/Materials'
def log(m):u.log('AINCRAD '+str(m))
def put(obj,**props):
 for k,v in props.items():obj.set_editor_property(k,v)
 return obj
def maybe(obj,**props):
 for k,v in props.items():
  try:obj.set_editor_property(k,v)
  except Exception as ex:log('optional '+k+' '+str(ex)[:160])
 return obj
def get(obj,k):return obj.get_editor_property(k)
def load(path):return E.load_asset(path) if E.does_asset_exist(path) else None
def save(asset):return E.save_loaded_asset(asset,False)
def imported(path,folder,tag,opts=None):
 addr=folder+'/'+tag
 old=load(addr)
 if old:return old
 task=put(u.AssetImportTask(),filename=str(path),destination_path=folder,destination_name=tag,automated=True,replace_existing=False,save=True)
 if opts:put(task,options=opts,factory=u.FbxFactory())
 A.import_asset_tasks([task])
 obj=load(addr)
 if not obj:
  names=list(get(task,'imported_object_paths'))
  if not names:raise RuntimeError('Failed to import '+str(path))
  obj=E.load_asset(str(names[0]))
 return obj
def static(path,folder,tag):
 o=u.FbxImportUI()
 put(o,automated_import_should_detect_type=False,mesh_type_to_import=u.FBXImportType.FBXIT_STATIC_MESH,import_mesh=True,import_as_skeletal=False,import_materials=False,import_textures=False,import_animations=False)
 d=get(o,'static_mesh_import_data')
 put(d,combine_meshes=True,auto_generate_collision=False,generate_lightmap_u_vs=False,build_nanite=False)
 maybe(d,convert_scene=True,force_front_x_axis=False,convert_scene_unit=True,remove_degenerates=True,transform_vertex_to_absolute=True)
 return imported(path,folder,tag,o)
def master(sky=False):
 name='M_Firmament' if sky else 'M_Architecture'
 mat=load(COMMON+'/'+name)
 if mat:return mat
 tex=imported(SRC/('T_Sky.png' if sky else 'T_Mottle.tga'),COMMON,'T_Sky' if sky else 'T_Mottle')
 if sky:
  put(tex,address_x=u.TextureAddress.TA_MIRROR,address_y=u.TextureAddress.TA_CLAMP)
  save(tex)
 mat=A.create_asset(name,COMMON,u.Material,u.MaterialFactoryNew())
 put(mat,two_sided=True)
 def node(c,x,y,**opts):return put(M.create_material_expression(mat,c,x,y),**opts)
 def link(a,b,slot='',pin=''):
  if not M.connect_material_expressions(a,pin,b,slot):raise RuntimeError('Cannot link '+str(slot))
 def plug(a,slot):
  if not M.connect_material_property(a,'',getattr(u.MaterialProperty,'MP_'+slot)):raise RuntimeError('Cannot bind '+str(slot))
 src=node(u.MaterialExpressionTextureSample,-920,-170,texture=tex)
 mul=node(u.MaterialExpressionMultiply,-390,-190)
 link(src,mul,'A','RGB')
 tint=node(u.MaterialExpressionVectorParameter,-880,-475,parameter_name='Pigment',default_value=C(1,1,1,1))
 link(tint,mul,'B')
 if sky:
  put(mat,shading_model=u.MaterialShadingModel.MSM_UNLIT)
  maybe(mat,is_sky=True)
  plug(mul,'EMISSIVE_COLOR')
 else:
  plug(mul,'BASE_COLOR')
  for i,k in enumerate(['Roughness','Metallic']):
   scalar=node(u.MaterialExpressionScalarParameter,-540,100+i*180,parameter_name=k,default_value=.6 if i==0 else 0.)
   plug(scalar,k.upper())
  em=node(u.MaterialExpressionVectorParameter,-540,500,parameter_name='Glow',default_value=C(0,0,0,1))
  plug(em,'EMISSIVE_COLOR')
 M.recompile_material(mat);save(mat);return mat
def instance(parent,folder,name,properties):
 obj=load(folder+'/'+name)
 if obj:return obj
 obj=A.create_asset(name,folder,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew())
 M.set_material_instance_parent(obj,parent)
 for k,value in properties.items():
  if isinstance(value,(float,int)):M.set_material_instance_scalar_parameter_value(obj,k,value)
  else:M.set_material_instance_vector_parameter_value(obj,k,C(*value,1.))
 M.update_material_instance(obj);save(obj);return obj
def materials(data,dest):
 common=master()
 lookup={}
 for tag,s in data['materials'].items():
  name='MI_'+tag+'_'+re.sub('[^a-zA-Z0-9_]','_',s['label'])[:25]
  boost=1.1 if data['name'].startswith('04') else 1.17
  values=dict(Pigment=[x*boost for x in s['base']],Metallic=s['metal'],Roughness=max(.10,s['rough']),Glow=s['emission'])
  lookup[tag]=instance(common,dest+'/Materials',name,values)
 return lookup
def vec(pt,scale=100):
 x,y,z=pt
 return V(x*scale,-y*scale,z*scale)
def rot(f):
 x,y,z=f
 return u.Rotator(roll=0.,pitch=degrees(atan2(z,hypot(x,y))),yaw=degrees(atan2(-y,x)))
def spawn(t,label,folder,p=(0,0,0),forward=(1,0,0)):
 a=actor.spawn_actor_from_class(t,vec(p),rot(forward))
 if not a:raise RuntimeError('spawn '+str(label))
 a.set_actor_location_and_rotation(vec(p),rot(forward),False,True)
 a.set_actor_label(label);a.set_folder_path(folder)
 return a
def geometry(data,folder,dest):
 mi=materials(data,dest)
 for chunk in data['chunks']:
  tag=chunk['tag']
  sm=static(folder/(tag+'.fbx'),dest+'/Mesh',tag)
  box=sm.get_bounding_box()
  log(str(tag)+' bounds '+str(box)+' expected '+str(chunk['lo'])+' .. '+str(chunk['hi']))
  slots=list(get(sm,'static_materials'))
  for i,s in enumerate(slots):
   n=str(get(s,'material_slot_name'))
   m=re.search(r'ACM\d+',n)
   if not m:
    log('fallback material '+n+' '+str(i))
    key=chunk['slots'][i]
   else:key=m.group(0)
   put(s,material_interface=mi[key])
  put(sm,static_materials=slots)
  save(sm)
  a=spawn(u.StaticMeshActor,tag+'  '+chunk['label'],'Architecture/'+chunk['group'])
  a.static_mesh_component.set_static_mesh(sm)
  maybe(a.static_mesh_component,visible_in_ray_tracing=True)
  if len(slots)==0:raise ValueError('No material slots: '+tag)
 return len(data['chunks'])
def sky(name,folder,dest):
 parent=master(True)
 tint={'01':[.69,.94,1.36],'02':[1.,1.12,1.37],'03':[1.12,1.18,1.34]}[name[:2]]
 mi=instance(parent,dest+'/Materials','MI_Sky',dict(Pigment=tint))
 sm=static(folder/'SM_Sky.fbx',dest+'/Mesh','SM_Sky')
 sm.set_material(0,mi);save(sm)
 a=spawn(u.StaticMeshActor,'Sky  |  云天','Lighting')
 comp=a.static_mesh_component
 comp.set_static_mesh(sm);comp.set_cast_shadow(False)
 maybe(comp,visible_in_ray_tracing=False,affect_distance_field_lighting=False,affect_dynamic_indirect_lighting=False)
 factor=2400 if name.startswith('01') else 300
 a.set_actor_scale3d(V(factor,factor,factor))
 sk=spawn(u.SkyLight,'Skylight  |  天光','Lighting')
 lc=sk.get_component_by_class(u.SkyLightComponent)
 lc.set_mobility(u.ComponentMobility.MOVABLE)
 lc.set_intensity(.77 if name.startswith('01') else .65)
 maybe(lc,lower_hemisphere_is_black=False,sky_distance_threshold=1000000. if name.startswith('01') else 140000.)
 lc.recapture_sky()
def lights(data):
 for i,s in enumerate(data['lights']):
  typ=s['kind'];sun=typ=='SUN';rect=typ=='AREA'
  cls=u.DirectionalLight if sun else u.RectLight if rect else u.PointLight
  a=spawn(cls,'L%02d  '%i+s['name'],'Lighting',s['p'],s['f'])
  lc=a.get_component_by_class(u.LightComponent)
  lc.set_mobility(u.ComponentMobility.MOVABLE)
  lc.set_light_color(C(*s['tint'],1.))
  if sun:
   put(lc,light_source_angle=degrees(s['angle']),atmosphere_sun_light=True)
   lc.set_intensity(s['energy'])
  else:
   power=s['energy']
   put(lc,intensity_units=u.LightUnits.LUMENS)
   lc.set_intensity(power)
   put(lc,attenuation_radius=max(600,min(4800,90*power**.5)))
   if rect:put(lc,source_width=100*s['size'],source_height=100*s['size'])
   else:put(lc,source_radius=max(1,min(40,s['size']*70)))
   if power<250:put(lc,cast_shadows=False)
def grade(key):
 pp=spawn(u.PostProcessVolume,'Colour  |  影调与曝光','Lighting')
 put(pp,unbound=True,priority=2.)
 settings=get(pp,'settings')
 exp={'01':.05,'02':-.16,'03':-.08,'04':.15}[key]
 for k,v in [('auto_exposure_min_brightness',0.),('auto_exposure_max_brightness',0.),('auto_exposure_bias',exp),('bloom_intensity',.34),('vignette_intensity',.23),('motion_blur_amount',0.),('color_saturation',u.Vector4(1.,1.,1.,1.12)),('lumen_scene_lighting_quality',2.),('lumen_final_gather_quality',2.),('lumen_reflection_quality',2.)]:
  try:put(settings,**{'override_'+k:True,k:v})
  except Exception as exc:log('post '+str(exc))
 put(pp,settings=settings)
def camera(s):
 a=spawn(u.CameraActor,'CAM_'+s['name'],'Cameras',s['p'],s['f'])
 cc=a.get_component_by_class(u.CameraComponent)
 put(cc,field_of_view=s['fov'],aspect_ratio=16/9,constrain_aspect_ratio=True)
 return a
def map_name(name):return BASE+'/Maps/L_'+name
def build(name):
 folder=SRC/name
 data=json.loads((folder/'scene.json').read_text('utf8'))
 path=map_name(name);dest=BASE+'/'+name
 if E.does_asset_exist(path):
  log('Loading saved level '+path)
  if not level.load_level(path):raise RuntimeError(path)
  if any('AC_COMPLETE' in [str(t) for t in a.tags] for a in actor.get_all_level_actors()):return
  for obj in actor.get_all_level_actors():
   if str(obj.get_folder_path()).startswith(('Architecture','Cameras','Lighting')):actor.destroy_actor(obj)
 else:
  if not level.new_level(path):raise RuntimeError('Cannot create '+path)
 geometry(data,folder,dest)
 if name[:2]!='04':sky(name,folder,dest)
 lights(data);grade(name[:2])
 cams=[camera(s) for s in data['cameras']]
 us.set_level_viewport_camera_info(cams[0].get_actor_location(),cams[0].get_actor_rotation())
 actor.set_selected_level_actors([])
 # Store build status on the main camera.
 cams[0].set_editor_property('tags',['AC_COMPLETE'])
 if not level.save_current_level():raise RuntimeError('Saving '+path)
 log('Saved '+path+' with '+str(len(cams))+' cameras')
def names():
 selected=os.environ.get('AINCRAD_LEVEL','all')
 return [p.name for p in sorted(SRC.glob('0*_*')) if p.is_dir() and (selected=='all' or p.name[:2] in selected.split(','))]
if __name__=='__main__':
 for n in names():build(n)
 log('done')



