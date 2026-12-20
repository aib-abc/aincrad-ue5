"""Open the four maps from disk without invoking the asset importer or saving."""
import scene_build as sb, verify_level, unreal as u
for name in sb.names():
 if not sb.level.load_level(sb.map_name(name)):raise RuntimeError(name)
 data=verify_level.inspect(name,True)
 actors=sb.actor.get_all_level_actors()
 if name[:2]=='01':
  names=[m['name'] for m in data['meshes']]
  assert 'SM_Cloudscape' in names
  assert names.count('SM_Veil')==20
 if name[:2]=='03':assert sum(m['name'].startswith('SM_Spruce') for m in data['meshes'])==3
 volumes=[a for a in actors if isinstance(a,u.PostProcessVolume)]
 assert len(volumes)==1
 ev=sb.get(sb.get(volumes[0],'settings'),'auto_exposure_bias')
 assert abs(ev-{'01':.20,'02':-.06,'03':.01,'04':-1.36}[name[:2]])<.001
 assert any('AC_COMPLETE' in [str(tag) for tag in actor.tags] for actor in actors)
 assert sum(isinstance(a,u.ExponentialHeightFog) for a in actors)==int(name[:2]!='04')
sb.log('REOPEN COMPLETE')
