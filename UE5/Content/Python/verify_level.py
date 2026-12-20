"""Read back saved level actors and renderer controls for delivery."""
import json,unreal as u
import scene_build as sb
def inspect(name,offline=False):
 d=json.loads((sb.SRC/name/'scene.json').read_text('utf8'))
 data=dict(scene=name,engine=u.SystemLibrary.get_engine_version(),meshes=[],cameras=[],lights=[],controls={})
 if not offline:
  for k in ('r.RayTracing','r.RayTracing.Shadows','r.Lumen.HardwareRayTracing','r.Lumen.HardwareRayTracing.LightingMode','r.Lumen.Reflections.HardwareRayTracing','r.ReflectionMethod','r.DynamicGlobalIlluminationMethod','r.RayTracing.Culling'):
   data['controls'][k]=u.SystemLibrary.get_console_variable_int_value(k)
 for a in sb.actor.get_all_level_actors():
  label=a.get_actor_label()
  if label.startswith('CAM_'):
   c=a.get_component_by_class(u.CameraComponent)
   data['cameras'].append(dict(name=label,fov=c.get_editor_property('field_of_view'),location=str(a.get_actor_location()),rotation=str(a.get_actor_rotation())))
  if isinstance(a,u.StaticMeshActor):
   comp=a.static_mesh_component
   m=comp.get_editor_property('static_mesh')
   if not m:raise RuntimeError(label+' has no geometry')
   tags=[comp.get_material(i).get_path_name() if comp.get_material(i) else None for i in range(comp.get_num_materials())]
   if not tags or not all(t and t.startswith('/Game/Aincrad/') for t in tags):raise RuntimeError(str(tags))
   data['meshes'].append(dict(name=m.get_name(),slots=len(tags),materials=tags))
  if label.startswith('L') and label[1:3].isdigit():data['lights'].append(label)
 if len(data['cameras'])!=4:raise ValueError(str(data['cameras']))
 required={c['tag'] for c in d['chunks']}
 present={c['name'] for c in data['meshes']}
 if required-present:raise ValueError(str(required-present))
 if len(data['lights'])!=len(d['lights']):raise ValueError('Light count mismatch')
 if offline:
  sb.log('REOPENED '+name+' '+str(len(data['meshes']))+' bound mesh actors, '+str(len(data['lights']))+' authored lights and four cameras')
  return data
 folder=sb.ROOT.parent/'work'/'checks'
 folder.mkdir(exist_ok=True,parents=True)
 (folder/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf8')
 sb.log('VERIFIED '+name+' with '+str(len(present))+' meshes and '+str(len(data['lights']))+' authored lights')
