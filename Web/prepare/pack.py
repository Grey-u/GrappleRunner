# pack.py - paints and packs every picture the page needs. python3 pack.py gear plants <rock names...>
import sys, os, numpy as np, cv2
from PIL import Image
from squash import squash
A='site/a/'
def small(a,name,s): Image.fromarray(cv2.resize(a,(s,s),interpolation=cv2.INTER_AREA)).save(A+name+'s.webp',quality=72,exact=True,alpha_quality=70)
def img(f): return np.array(Image.open(f).convert('RGB'))
for w in sys.argv[1:]:
    if w=='gear':
        for n in('arms','blade'):
            c,m,r=[img(f'raw/{n}_{k}.jpg') for k in'cnr']; a,b=np.dstack([c,r[...,1]]),np.dstack([m[...,0],m[...,1],r[...,2],r[...,0]]); squash(a,n+'_a',6,small=1); squash(b,n+'_b',6,small=1); small(a,n+'_a',256); small(b,n+'_b',256)
    elif w=='plants':
        b=np.load('out3/bible_c.npy'); o=np.array(Image.open('raw/ohia.webp').convert('RGBA')); squash(b,'bible_c',8,small=2,q=84); squash(o,'ohia_c',6,small=1); small(b,'bible_c',1024); small(o,'ohia_c',512)
    else:
        from paint3 import paint
        c,n=paint(w); cave=w in('arch0','twist0'); squash(c,w+'_c',8,small=2,q=80); small(c,w+'_c',512); n2=cv2.resize(n,(n.shape[1]//2,)*2,interpolation=cv2.INTER_AREA); squash(n2,w+'_n',8,normal=True,small=2 if cave else 1,q=82); small(n,w+'_n',256); os.system(f'cp out3/{w}.glb models/{w}.glb')
