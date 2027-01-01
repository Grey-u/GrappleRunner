# detail.py - a close-up picture of rock: fine layers, cracks, pits and grain, that repeats without a seam.
# Red and green hold which way each tiny bump leans, blue its colour change, and alpha how deep it is. The headset lights it live.
import numpy as np, cv2
N=1024; r=np.random.default_rng(21); f=np.fft.fftfreq(N)*N; KX,KY=np.meshgrid(f,f); K=np.hypot(KX,KY); K[0,0]=1
def noise(p,lo,hi,sx=1.,sy=1.):                  # clouds of noise, made from waves that fit the square exactly
    k=np.hypot(KX*sx,KY*sy); k[0,0]=1; x=np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((N,N)))*k**-p*((k>=lo)&(k<hi)))); return (x-x.mean())/x.std()
def warp(a,dx,dy): X,Y=np.meshgrid(np.arange(N),np.arange(N)); return cv2.remap(np.tile(a,(3,3)).astype(np.float32),(X+dx+N).astype(np.float32),(Y+dy+N).astype(np.float32),cv2.INTER_LINEAR)
def cells(n,seed):                               # how far to the nearest gap between blocks of stone
    q=np.random.default_rng(seed); P=q.random((n,2))*N; P=np.concatenate([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]); from scipy.spatial import cKDTree; X,Y=np.meshgrid(np.arange(N),np.arange(N)); d,_=cKDTree(P).query(np.c_[X.ravel(),Y.ravel()],k=2); return (d[:,1]-d[:,0]).reshape(N,N)
w1,w2=noise(1.8,2,40),noise(1.8,2,40)
lay=warp(noise(1.05,3,140,6.5,1.),w1*10,w2*16)   # layers: long sideways, thin upwards
blk=cells(46,3); blk=warp(blk,w1*16,w2*16); crack=1-np.exp(-(blk/9.)**1.2); fine=cells(420,5); fine=warp(fine,w2*6,w1*6); chip=1-np.exp(-(fine/5.)**1.1)
pits=np.clip(noise(1.0,20,160)-1.35,0,2); big=noise(1.9,1.5,18); g=noise(.55,60,420)
h=.60*big+.15*lay+1.0*crack+.30*chip-.55*pits+.085*g+.34*noise(1.35,6,110)
gx=(np.roll(h,-1,1)-np.roll(h,1,1)); gy=(np.roll(h,-1,0)-np.roll(h,1,0)); s=3.6; n=np.stack([-gx*s,gy*s,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)       # picture rows go down, heights go up
bl=lambda a,k:cv2.GaussianBlur(np.tile(a,(3,3)).astype(np.float32),(0,0),k)[N:2*N,N:2*N]
cav=np.clip(.62+.42*(h-bl(h,9))+.16*(h-bl(h,40)),0,1)*np.clip(.35+.65*crack,0,1); alb=np.clip(.5+.10*noise(1.2,3,60)+.07*lay+.05*g,0,1)
out=np.stack([n[...,0]*.5+.5,n[...,1]*.5+.5,alb,.35+.65*cav],-1); print(out.mean((0,1)),out.std((0,1)))
from PIL import Image; Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8),'RGBA').save('site/a/rock.webp',quality=92,exact=True,method=5)
sh=np.clip(.25+.9*(n@np.array([-.55,.5,.67])),0,1.3)*(.6+.8*(alb-.0))*(.5+.7*cav); v=(np.clip(sh*.62,0,1)*255).astype(np.uint8); cv2.imwrite('/tmp/detail.jpg',cv2.resize(np.tile(v,(1,2)),(1400,700)))
