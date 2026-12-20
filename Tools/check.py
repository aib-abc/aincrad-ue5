"""Validate geometry, camera correspondence and final UE deliverables with Python 3."""
from pathlib import Path
import struct, json, sys, hashlib, re
root=Path(__file__).resolve().parents[1]
ue=root/'UE5'
src=ue/'SourceArt'
content=ue/'Content'/'Aincrad'
onlysource='--source' in sys.argv
def check(path,magic):
 assert path.is_file(),path
 with open(path,'rb') as fp:
  assert fp.read(len(magic))==magic,path
 return path.stat().st_size
scenes=[]
for folder in sorted(src.glob('0*_*')):
 d=json.loads((folder/'scene.json').read_text(encoding='utf8'))
 assert d['name']==folder.name
 assert len(d['cameras'])==4
 assert (root/folder.name/(folder.name+'.blend')).stat().st_size>100000
 assert sorted(cam['name'][:2] for cam in d['cameras'])==['01','02','03','04']
 tags=[x['tag'] for x in d['chunks']]
 assert len(tags)==len(set(tags))
 for c in d['chunks']:
  assert set(c['slots'])<=set(d['materials']),c
  assert c['triangles']>10
  assert all(a<=b for a,b in zip(c['lo'],c['hi']))
  assert check(folder/(c['tag']+'.fbx'),b'Kaydara FBX Binary')>1000
 scene=dict(name=folder.name,meshes=len(tags),triangles=sum(c['triangles'] for c in d['chunks']),lights=len(d['lights']),cameras=len(d['cameras']))
 print(scene)
 scenes.append(scene)
 if onlysource:continue
 assert check(content/'Maps'/('L_'+folder.name+'.umap'),bytes.fromhex('c1832a9e'))>12000
 for tag in tags:
  assert check(content/folder.name/'Mesh'/(tag+'.uasset'),bytes.fromhex('c1832a9e'))>1000
 review=root/'work'/'checks'/(folder.name+'.json')
 manifest=root/'Renders'/'manifest.json'
 if review.exists():
  meta=json.loads(review.read_text('utf8'))
  assert meta['scene']==folder.name
  assert len(meta['lights'])==len(d['lights'])
  actual={cam['name']:cam['fov'] for cam in meta['cameras']}
  assert len(actual)==4
  for cam in d['cameras']:
   assert abs(actual['CAM_'+cam['name']]-cam['fov'])<.001
  assert set(tags)<={m['name'] for m in meta['meshes']}
  for mesh in meta['meshes']:
   for mat in mesh['materials']:
    assert (ue/'Content'/(mat.split('.')[0][6:]+'.uasset')).exists(),mat
  scene['engine']=meta['engine']
  scene['settings']=meta['controls']
  for key in ['r.RayTracing','r.RayTracing.Shadows','r.Lumen.HardwareRayTracing','r.Lumen.Reflections.HardwareRayTracing','r.DynamicGlobalIlluminationMethod','r.ReflectionMethod']:
   assert meta['controls'][key]==1,key
 elif manifest.is_file():
  old=next(r for r in json.loads(manifest.read_text('utf8')) if r['name']==folder.name)
  for field in ['engine','settings']:
   if field in old:scene[field]=old[field]
 from PIL import Image,ImageStat
 paths=root/'Renders'/folder.name
 scene['images']=[]
 for cam in d['cameras']:
  p=paths/(cam['name'][:2]+'.png')
  im=Image.open(p)
  assert im.width>=1920 and im.width*9==im.height*16
  im.load()
  stat=ImageStat.Stat(im.convert('L'))
  assert 3<stat.mean[0]<251 and stat.stddev[0]>9,(p,stat.mean)
  scene['images'].append(dict(camera='CAM_'+cam['name'],filename=p.relative_to(root).as_posix(),size=im.size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
assert len(scenes)==4
print('Total triangles:',sum(s['triangles'] for s in scenes))
if not onlysource:
 assert len(set(i['sha256'] for s in scenes for i in s['images']))==16
 assert all(s['name'] in (root/'场景画册.html').read_text('utf8') for s in scenes)
 (root/'Renders'/'manifest.json').write_text(json.dumps(scenes,ensure_ascii=False,indent=2),'utf8')
 print('Verified four levels and 16 distinct render files.')
