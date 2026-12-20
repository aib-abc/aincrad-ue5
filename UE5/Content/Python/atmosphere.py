"""UE atmospheric setup. All placements use 3D world space."""
from scene_build import *
def veil(index):
 tag='T_Veil%d'%index
 cm='M_Veil%d'%index
 mat=load(COMMON+'/'+cm)
 if mat:return mat
 tex=imported(SRC/(tag+'.tga'),COMMON,tag)
 mat=A.create_asset(cm,COMMON,u.Material,u.MaterialFactoryNew())
 put(mat,two_sided=True,blend_mode=u.BlendMode.BLEND_TRANSLUCENT,shading_model=u.MaterialShadingModel.MSM_UNLIT)
 texnode=put(M.create_material_expression(mat,u.MaterialExpressionTextureSample,-880,-220),texture=tex)
 for i,(pin,strength,out) in enumerate([('RGB',1.57 if index else 1.85,u.MaterialProperty.MP_EMISSIVE_COLOR),('A',.93 if index else .71,u.MaterialProperty.MP_OPACITY)]):
  mul=put(M.create_material_expression(mat,u.MaterialExpressionMultiply,-380,-175+230*i),const_b=strength)
  assert M.connect_material_expressions(texnode,pin,mul,'A')
  assert M.connect_material_property(mul,'',out)
 M.recompile_material(mat);save(mat)
 return mat
def wisps():
 mesh=static(SRC/'SM_Veil.fbx',BASE+'/01_Castle/Mesh','SM_Veil')
 materials=[veil(0),veil(1)]
 shots=[
 (-172,-134,65,229,21,0),(-253,-104,61,219,37,0),(-74,-118,66,73,9,0),
 (168,-119,162,188,17,0),(96,-123,151,115,11,0),(222,-110,172,114,19,0),
 (120,-115,-50,181,28,0),(29,-122,-62,134,12,0),(-80,-97,-115,203,14,0),
 (-484,505,-312,1480,485,1),(473,490,-305,1280,450,1),
 (0,970,-425,1930,555,1),(-340,140,-288,981,404,1),(360,173,-280,1000,408,1),
 (-462,-241,-267,623,420,1),(494,-281,-236,590,392,1)]
 for i,(x,y,z,w,h,k) in enumerate(shots):
  ob=spawn(u.StaticMeshActor,'Cloud %02d'%i,'Lighting/Clouds',(x,y,z))
  comp=ob.static_mesh_component;comp.set_static_mesh(mesh)
  comp.set_material(0,materials[k]);comp.set_cast_shadow(False)
  maybe(comp,visible_in_ray_tracing=False,affect_distance_field_lighting=False,affect_dynamic_indirect_lighting=False,translucency_sort_priority=int(-y/10))
  ob.set_actor_scale3d(V(w,1,h))
def undercast():
 mesh=load(BASE+'/01_Castle/Mesh/SM_Veil')
 mat=veil(1)
 planes=[
  ((-435,-110,-390),1840,1550,-86,  4),
  ((-721,-295,-457),1660,1350, 75, 15),
  ((-764,-255,-630),1970,1350, 14, 85),
  ((-166,  92,-523),1620,1240, 86,-26),
 ]
 for i,(p,w,h,r,yaw) in enumerate(planes):
  ob=spawn(u.StaticMeshActor,'Undercloud %02d'%i,'Lighting/Clouds',p)
  ob.set_actor_rotation(u.Rotator(roll=r,pitch=0.,yaw=yaw),True)
  ob.set_actor_scale3d(V(w,1,h))
  comp=ob.static_mesh_component;comp.set_static_mesh(mesh)
  comp.set_material(0,mat);comp.set_cast_shadow(False)
  maybe(comp,visible_in_ray_tracing=False,affect_distance_field_lighting=False,affect_dynamic_indirect_lighting=False,translucency_sort_priority=-80-i)
def refine(name,actors):
 key=name[:2]
 def findlabel(s):return next((a for a in actors if a.get_actor_label().startswith(s)),None)
 if key=='01' and not findlabel('Cloud 00'):wisps()
 if key=='01':
  import cloudscape
  cloudscape.replace_sky(actors)
  if not findlabel('Undercloud 00'):undercast()
  # Orient the western bank towards both survey angles to keep its soft edge visible.
  slopes={'Cloud 09':(-26,-26),'Cloud 12':(-36,-32),'Cloud 14':(-34,-49),
          'Undercloud 00':(-59,-51),'Undercloud 01':(-37,-64),
          'Undercloud 02':(-42,-76),'Undercloud 03':(-54,-28)}
  for ob in actor.get_all_level_actors():
   label=ob.get_actor_label()
   if label not in slopes:continue
   roll,yaw=slopes[label]
   ob.set_actor_rotation(u.Rotator(roll=roll,pitch=0.,yaw=yaw),True)
   if label=='Undercloud 00':ob.set_actor_scale3d(V(1840,1,851))
   if label=='Undercloud 01':ob.set_actor_scale3d(V(1660,1,692))
   if label=='Undercloud 03':ob.set_actor_scale3d(V(1620,1,1028))
   if label=='Undercloud 02':
    ob.set_actor_scale3d(V(1820,1,780))
    ob.set_actor_location(vec((-640,-359,-410)),False,True)
 if key=='03':
  data=json.loads((SRC/name/'scene.json').read_text('utf8'))
  data['chunks']=[ch for ch in data['chunks'] if ch['tag'].startswith('SM_Spruce') and not findlabel(ch['tag'])]
  if data['chunks']:geometry(data,SRC/name,BASE+'/'+name)
 if key in ('01','02','03'):
  fog=findlabel('Aerial') or spawn(u.ExponentialHeightFog,'Aerial  |  空气透视','Lighting')
  fc=fog.get_component_by_class(u.ExponentialHeightFogComponent)
  values={'01':(.00118,.008,.16,3600.,345000.,(.19,.34,.63)),'02':(.017,.08,.25,1320.,82000.,(.47,.60,.90)),'03':(.090,.025,.64,2240.,103000.,(.29,.49,.71))}
  density,falloff,opacity,dist,cutoff,tint=values[key]
  fc.set_fog_density(density);fc.set_fog_height_falloff(falloff);fc.set_fog_max_opacity(opacity)
  fc.set_fog_inscattering_color(C(*tint,1.));fc.set_start_distance(dist);fc.set_fog_cutoff_distance(cutoff)
  skyactor=next(a for a in actors if isinstance(a,u.SkyLight))
  comp=skyactor.get_component_by_class(u.SkyLightComponent)
  comp.set_intensity({'01':1.18,'02':1.18,'03':1.07}[key])
 pp=next(a for a in actors if isinstance(a,u.PostProcessVolume))
 settings=get(pp,'settings')
 ev={'01':.20,'02':-.06,'03':.01,'04':-1.36}[key]
 put(settings,override_auto_exposure_bias=True,auto_exposure_bias=ev,override_bloom_intensity=True,bloom_intensity=.43)
 if key!='04':
  put(settings,override_color_contrast=True,color_contrast=u.Vector4(1.,1.,1.,.925),override_color_saturation=True,color_saturation=u.Vector4(1.,1.,1.,1.055))
 put(pp,settings=settings)
 sb_l=level.save_current_level()
 log('Atmosphere '+name+' saved='+str(sb_l))

