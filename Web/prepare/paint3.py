# paint3.py - turns the baked light, colour, directions and masks (bake3.py) into the two pictures each rock uses:
#   <name>_c = the finished colour with sun and shade in it, and in the 4th channel where the deep cracks are (lava glows there)
#   <name>_n = which way every little bit faces, and in the 4th channel how high it stands (sand and snow gather in the hollows)
import numpy as np, sys, cv2, glob, os
def film(x): x=np.clip(x,0,None); return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)          # a soft film curve, like the camera in the game
def fill(a,full):                                                                                         # spread colours into the empty parts, so no dark seams show from far away
    w=full.astype(np.float32)[...,None]; acc=a.astype(np.float32)*w
    for k in (5,17,65,257):
        b=cv2.blur(acc,(k,k)); bw=cv2.blur(w,(k,k)); bw=bw[...,None] if bw.ndim==2 else bw; f=b/np.maximum(bw,1e-4); miss=(w[...,0]==0)&(bw[...,0]>.0004); acc[miss]=f[miss]; w[miss]=1
    return np.where(w>0,acc,a.reshape(-1,a.shape[2]).mean(0))
def paint(n,out='site/a/'):
    z=np.load(f'out3/{n}.npz'); col,lit,nrm,msk=[z[k].astype(np.float32) for k in('col','lit','nrm','msk')]; cave=n in('arch0','twist0')
    full=cv2.erode((nrm.sum(2)>1e-3).astype(np.uint8),np.ones((3,3),np.uint8))>0; lit=np.clip(lit,0,8); l8=(np.clip(lit/3.2,0,1)**.5*255).astype(np.uint8)
    l8=cv2.bilateralFilter(l8,7,26,5); l8=cv2.bilateralFilter(l8,5,18,3); lit=(l8.astype(np.float32)/255)**2*3.2
    if lit.shape[0]!=col.shape[0]:            # the light was baked at half size: make it big again, then put the fine shading back with the direction map
        ok=(lit.sum(2)>1e-5); lit=fill(lit,ok); lit=cv2.resize(lit,(col.shape[1],col.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0)
        N=nrm*2-1; N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-6; B=fill(N,full); B=cv2.blur(B,(5,5)); B/=np.linalg.norm(B,axis=2,keepdims=True)+1e-6; S=np.array([-.50,.55,.67],np.float32); S/=np.linalg.norm(S); day=np.clip((lit.mean(2)-.35)/.9,0,1)
        sh=lambda n: day*(np.clip(n@S,0,1)+.25)+(1-day)*(.75+.35*n[...,2]); lit*=np.clip(sh(N)/np.maximum(sh(B),.12),.55,1.6)[...,None]
    l=lit.mean(2,keepdims=True)
    lit=(lit+np.array([.13,.155,.15],np.float32)*cave)*np.clip(l/1.15,.16,2.2)**(.18 if cave else .38); c=np.clip(film(col*lit*.70),0,1)**(1/2.2)
    c=fill(c,full); m=fill(msk,full); nn=nrm*2-1; nn=np.stack([nn[...,0],nn[...,2],-nn[...,1]],-1); nn/=np.linalg.norm(nn,axis=2,keepdims=True)+1e-6; nn=fill(nn,full)*.5+.5
    A=np.dstack([c,m[...,:1]]); B=np.dstack([nn,1-m[...,1:2]]); A,B=[(np.clip(x,0,1)*255+.5).astype(np.uint8) for x in(A,B)]; np.save(f'out3/{n}_c.npy',A); np.save(f'out3/{n}_n.npy',B); print(n,A.shape,A.mean((0,1)).round(),flush=True); return A,B
if __name__=='__main__':
    for n in sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob('out3/*.npz'))]: paint(n)
