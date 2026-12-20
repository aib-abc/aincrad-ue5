"""Package only audited, committed files. Read bytes from Git, never from the editor cache."""
from pathlib import Path
import subprocess, zipfile, json, os, posixpath, re, hashlib, sys
root=Path(__file__).resolve().parents[1]
out=root/'dist'
out.mkdir(exist_ok=True)
tag=sys.argv[1] if len(sys.argv)>1 else 'v1.0.0'
if not re.fullmatch(r'v\d+\.\d+\.\d+',tag):raise ValueError('Use a tag such as v1.0.0')
base='Aincrad-UE5.6.1-'+tag
gallery='Aincrad-Gallery-'+tag
raw=out/('snapshot-'+tag+'.zip')
subprocess.run(['git','-c','safe.directory='+root.as_posix(),'archive','--format=zip','--output='+str(raw),'HEAD'],cwd=root,check=True)
checks=[]
with zipfile.ZipFile(raw) as src:
 keys=set(src.namelist())
 assert sum(k.endswith('.umap') for k in keys)==4
 assert sum(k.endswith('.blend') for k in keys)==4
 assert sum(k.endswith('.uproject') for k in keys)==1
 assert not any(k.startswith(('work/','UE5/Saved/','UE5/Intermediate/','UE5/DerivedDataCache/')) for k in keys)
 assert b'SecurityToken=' not in src.read('UE5/Config/DefaultEngine.ini')
 for k in keys:
  if k.endswith('.md'):
   for url in re.findall(r'\]\(([^)]+)\)',src.read(k).decode('utf-8-sig')):
    if not url.startswith(('https://','http://','#')):
     assert posixpath.normpath(posixpath.join(posixpath.dirname(k),url)) in keys,(k,url)
 shots=[im for s in json.loads(src.read('Renders/manifest.json')) for im in s['images']]
 assert len(shots)==16
 for im in shots:
  assert hashlib.sha256(src.read(im['filename'])).hexdigest()==im['sha256']
 for group in (base,gallery):
  dest=out/(group+'.zip')
  with zipfile.ZipFile(str(dest)+'.partial','w',zipfile.ZIP_DEFLATED,compresslevel=3,allowZip64=True) as z:
   for k in sorted(keys):
    if k.endswith('/'):continue
    if group==gallery and not (k.startswith('Renders/') or k in ['场景画册.html','LICENSE','NOTICE.md']):continue
    z.writestr(group+'/'+k,src.read(k))
  with zipfile.ZipFile(str(dest)+'.partial') as z:
   assert z.testzip() is None
   assert all(group+'/'+s['filename'] in z.namelist() for s in shots)
   print(group,len(z.namelist()),'files validated',flush=True)
  os.replace(str(dest)+'.partial',dest)
  h=hashlib.sha256()
  with dest.open('rb') as b:
   for block in iter(lambda:b.read(1048576),b''):h.update(block)
  checks.append(h.hexdigest()+'  '+dest.name)
(out/'SHA256SUMS.txt').write_text('\n'.join(checks)+'\n',encoding='ascii')

