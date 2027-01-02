# zip.py - shrinks the models for download: rounds numbers nobody could see (1 mm), then zips them. The page unzips them itself. Also makes a tiny test picture (probe)
import struct, json, gzip, glob, os, numpy as np
from PIL import Image
A='/home/claude/web/site/a/'; M='/home/claude/web/models/'; os.makedirs(M,exist_ok=True); tot=0
for f in glob.glob(A+'*.glb'): os.replace(f,M+os.path.basename(f))
for f in sorted(glob.glob(M+'*.glb')):
    b=bytearray(open(f,'rb').read()); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); base=20+n+8
    for m in j['meshes']:
        for p in m['primitives']:
            for k,i in p['attributes'].items():
                a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]
                if a['componentType']!=5126: continue
                s=base+v.get('byteOffset',0)+a.get('byteOffset',0); c=a['count']*{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; x=np.frombuffer(b,np.float32,c,s); q={'POSITION':1024.,'NORMAL':64.,'TEXCOORD_0':8192.}.get(k,255.); b[s:s+c*4]=(np.round(x*q)/q).astype(np.float32).tobytes()
    o=A+os.path.basename(f)+'.gz'; open(o,'wb').write(gzip.compress(bytes(b),9)); tot+=os.path.getsize(o)
print('models %.1f MB zipped'%(tot/1e6))
i=Image.open(A+'rock.webp').convert('RGBA')
if i.width>512: i.save('/home/claude/web/raw/rock_big.webp',quality=92,exact=True); i.resize((512,512),Image.LANCZOS).save(A+'rock.webp',quality=82,exact=True)
from squash import squash; squash(np.tile(np.array([200,90,40,160],np.uint8),(64,64,1)),'probe',8,small=1)
