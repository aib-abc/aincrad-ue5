"""Run with UnrealEditor-Cmd and -ExecutePythonScript. No UI input or browser sessions."""
import unreal as u,os,time,json,traceback
from pathlib import Path
import scene_build as sb
p=sb.ROOT
dest=p.parent/'Renders'
width=int(os.environ.get('AINCRAD_SIZE','2560'))
height=width*9//16
shots=os.environ.get('AINCRAD_SHOTS','all')
levels=sb.names()
if width<1600:dest=p.parent/'work'/('test%d'%width)
def execute(c):
 u.SystemLibrary.execute_console_command(sb.us.get_editor_world(),c)
def capture():
 if not levels:raise ValueError('No scenes matched')
 for k in ('r.RayTracing','r.RayTracing.Shadows','r.Lumen.HardwareRayTracing','r.DynamicGlobalIlluminationMethod','r.ReflectionMethod'):
  v=u.SystemLibrary.get_console_variable_int_value(k)
  sb.log(k+' = '+str(v))
  if v!=1:raise RuntimeError(k+' disabled')
 for c in ['t.MaxFPS 35','r.HighResScreenshotDelay 12','r.ScreenPercentage 100','r.MotionBlurQuality 0','r.Tonemapper.Sharpen 0.15','r.RayTracing.Shadows 1','r.Lumen.HardwareRayTracing 1','r.Lumen.Reflections.HardwareRayTracing 1','r.Lumen.HardwareRayTracing.LightingMode 2','r.RayTracing.Culling 0','r.LumenScene.SurfaceCache.CardCaptureRefreshFraction 0.25','r.TextureStreaming 1','r.BloomQuality 5','r.SSR.Quality 4','r.ShadowQuality 5','r.SkyLight.RealTimeReflectionCapture 1','r.Editor.Viewport.OverridePIEScreenPercentage 0','r.AntiAliasingMethod 1','r.FXAA.Quality 5','r.PostProcessAAQuality 6','r.TemporalAASamples 8']:
  execute(c)
 sb.log('Hit Lighting Mode '+str(u.SystemLibrary.get_console_variable_int_value('r.Lumen.HardwareRayTracing.LightingMode')))
 for name in levels:
  execute('r.RayTracing.Shadows.SamplesPerPixel '+('3' if name.startswith('04') else '12'))
  sb.log('OPEN '+name)
  sb.build(name)
  for i in range(5):yield
  import atmosphere
  atmosphere.refine(name,sb.actor.get_all_level_actors())
  import verify_level
  verify_level.inspect(name)
  actors=sb.actor.get_all_level_actors()
  cameras=sorted([a for a in actors if a.get_actor_label().startswith('CAM_')],key=lambda a:a.get_actor_label())
  if not cameras:raise ValueError('No cameras '+name)
  for a in actors:
   if isinstance(a,u.SkyLight):a.get_component_by_class(u.SkyLightComponent).recapture_sky()
  chosen=[c for c in cameras if shots=='all' or c.get_actor_label()[4:6] in shots.split(',')]
  if not chosen:raise ValueError('No selection '+name)
  for idx,cam in enumerate(chosen):
   num=cam.get_actor_label()[4:6]
   path=dest/name/(num+'.png')
   path.parent.mkdir(exist_ok=True,parents=True)
   prev=path.stat().st_mtime_ns if path.exists() else -1
   sb.log('CAPTURE '+name+' '+num+' at '+str(cam.get_actor_location())+' '+str(cam.get_actor_rotation())+' '+str(width))
   sb.us.set_level_viewport_camera_info(cam.get_actor_location(),cam.get_actor_rotation())
   for _ in range(25 if idx==0 else 10):yield
   task=u.AutomationLibrary.take_high_res_screenshot(width,height,path.as_posix(),cam,delay=.6)
   limit=time.monotonic()+160
   while not (path.exists() and path.stat().st_size>128 and path.stat().st_mtime_ns>prev):
    if time.monotonic()>limit:raise RuntimeError('timed out '+str(path))
    yield
   sb.log('WRITTEN '+str(path))
   for _ in range(8):yield
  sb.us.set_level_viewport_camera_info(cameras[0].get_actor_location(),cameras[0].get_actor_rotation())
  sb.actor.set_selected_level_actors([])
  sb.level.save_current_level()
  yield
 sb.log('CAPTURE COMPLETE')
_job=capture()
_busy=False
def pump(dt):
 global _busy
 if _busy:return
 _busy=True
 try:
  next(_job)
 except (Exception,StopIteration) as exc:
  if not isinstance(exc,StopIteration):u.log_error('AINCRAD '+traceback.format_exc())
  u.unregister_slate_post_tick_callback(_handle)
  u.EditorPythonScripting.set_keep_python_script_alive(False)
 finally:_busy=False
u.EditorPythonScripting.set_keep_python_script_alive(True)
_handle=u.register_slate_post_tick_callback(pump)
sb.log('Editor ready for capture')




