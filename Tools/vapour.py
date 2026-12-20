"""Generate tile-free cloud density maps for unlit translucent UE materials."""
import math,numpy as np,struct
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'UE5'/'SourceArt'
W,H=1536,384
Y,X=np.mgrid[-1:1:H*1j,-1:1:W*1j]
def fbm(k):
 a=rng.standard_normal((k+1,4*k+1))
 x=np.arange(W)*(k*4)/W;y=np.arange(H)*k/H
 i=x.astype('i');j=y.astype('i')
 fx=x-i;fy=y-j;fx=3*fx**2-2*fx**3;fy=3*fy**2-2*fy**3
 b=a[j,:]*(1-fy[:,None])+a[j+1,:]*fy[:,None]
 return b[:,i]*(1-fx[None,:])+b[:,i+1]*fx[None,:]
for idx in range(2):
 rng=np.random.default_rng(451+idx*249)
 n=sum(fbm(2**i)*.74**(i-1) for i in range(1,9))
 edge=np.clip((1.-np.maximum(abs(X),abs(Y)))*6.,0.,1.)
 if not idx:
  base=.82-abs(X)**1.32-abs(Y-.11*np.sin(3*X))**1.29
  alpha=np.clip((base+n*.163)*2.5,0,1)*edge
 else:
  base=.52+Y*.89-.13*np.sin(6*X)
  alpha=np.clip((base+n*.153)*3.,0,1)*edge
 shade=np.clip(.63+n*.14-Y*.32,0,1)
 img=np.stack([207+48*shade,161+91*shade,113+142*shade,alpha*255],axis=-1)
 (root/('T_Veil%d.tga'%idx)).write_bytes(struct.pack('<BBB5x4xHHBB',0,0,2,W,H,32,40)+img.astype('uint8').tobytes())
