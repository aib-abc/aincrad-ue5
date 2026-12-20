"""Tileable procedural RGB surface modulation for UV-mapped materials."""
import numpy as np
from pathlib import Path
import struct
N=512
rng=np.random.default_rng(1304)
def noise(n):
 q=np.arange(N)*n/N
 i=q.astype('i');j=(i+1)%n
 t=q-i;t=t*t*(3-2*t)
 a=rng.standard_normal((n,n))
 b=a[i,:]*(1-t[:,None])+a[j,:]*t[:,None]
 return b[:,i]*(1-t[None,:])+b[:,j]*t[None,:]
a=sum(noise(2**n)*.81**n for n in range(2,10))
a=np.clip(231+a*14,170,255).astype(np.uint8)
p=Path(__file__).resolve().parents[1]/'UE5'/'SourceArt'/'T_Mottle.tga'
p.write_bytes(struct.pack('<BBB5x4xHHBB',0,0,2,N,N,24,32)+np.repeat(a[:,:,None],3,axis=2).tobytes())
