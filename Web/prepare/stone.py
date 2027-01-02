# stone.py - makes ONE close-up picture of broken rock, 6.4 metres wide, whose edges join up. The game lays it over the rocks when you are close,
# shuffled so that no two places show the same bit.
# How it is made: throw points on a square, give each one a tilted flat plane, and at every spot keep the LOWEST plane. That gives flat chips that meet
# in sharp edges, which is how stone breaks. Do it at four sizes, big chips first, then add a few cracks and fine grain.
# What is in it: red and green = which way the surface leans, blue = lighter and darker stone, alpha = height (cracks are low).   Run: python3 stone.py
import numpy as np,cv2
from scipy.spatial import cKDTree
S=1024; M=6.4; R=np.random.default_rng(11); g=(np.arange(S)+.5)/S*M; X,Z=np.meshgrid(g,g)
def wrap(c): return np.concatenate([c+np.array([i,j])*M for i in(-1,0,1) for j in(-1,0,1)])          # copies all around, so the edges join up
def soft(n,seed,amp=1.):          # soft lumps that join up at the edges
    L=np.random.default_rng(seed).standard_normal((n,n)).astype(np.float32); L=np.tile(L,(3,3)); return cv2.resize(L,(3*S,3*S),interpolation=cv2.INTER_CUBIC)[S:2*S,S:2*S]*amp
def fuzz(n,o,seed,h=.5): return sum(soft(min(n*2**k,S),seed+k)*h**k for k in range(o))/sum(h**k for k in range(o))
def chips(size,tilt,bump,seed,stretch=1.,bend=.0,near=10):
    r=np.random.default_rng(seed); n=int(round(M/size)); nz=int(round(M/size*stretch)); gx,gz=np.meshgrid(np.arange(n),np.arange(nz)); c=(np.stack([gx.ravel()/n,gz.ravel()/nz],1)+r.random((n*nz,2))*np.array([1/n,1/nz]))*M; T=r.normal(size=(len(c),2))*tilt; b=r.random(len(c))*bump*size; C=wrap(c); T=np.tile(T,(9,1)); b=np.tile(b,9); tone=np.tile(r.random(len(c)),9)
    P=np.stack([X+fuzz(6,4,seed+50)*bend*size,Z+fuzz(6,4,seed+60)*bend*size],-1).reshape(-1,2); best=np.full(len(P),1e9,np.float32); who=np.zeros(len(P),int); d,i=cKDTree(C*np.array([1,stretch])).query(P*np.array([1,stretch]),k=near,workers=-1)
    for k in range(near):
        j=i[:,k]; h=b[j]+((P-C[j])*T[j]).sum(1)+.42*tilt*d[:,k]; m=h<best; best[m]=h[m]; who[m]=j[m]
    return best.reshape(S,S).astype(np.float32),tone[who].reshape(S,S).astype(np.float32)
a,ta=chips(1.30,.34,.30,1,1.35,.10); b,tb=chips(.46,.30,.34,2,1.25,.12); c,tc=chips(.17,.26,.34,3,1.1,.12); e,te=chips(.065,.20,.3,4)
mix=np.clip(.5+fuzz(4,3,70)*1.1,0,1); d=a*.6+b*(.45+.75*mix)+c*(.25+.9*(1-mix))+e*.22*(.3+mix)+fuzz(64,4,90,.7)*.0035
def cracks(size,wide,seed):          # thin lines between two sets of points, only here and there
    r=np.random.default_rng(seed); C=wrap(r.random((int((M/size)**2),2))*M); P=np.stack([X+fuzz(5,6,seed+5,.62)*.16,Z+fuzz(5,6,seed+15,.62)*.16],-1).reshape(-1,2); q,_=cKDTree(C).query(P,k=2,workers=-1); w=(q[:,1]-q[:,0]).reshape(S,S); keep=np.clip(fuzz(4,3,seed+30)*2.2-.1,0,1); return np.clip(1-w/(wide*(.35+keep)),0,1)*np.clip(keep*3,0,1)
ck=np.maximum(cracks(1.9,.050,21),cracks(.8,.020,24)*.7); d=d-ck*.07
blur=lambda s: cv2.GaussianBlur(np.tile(d,(3,3)),(0,0),s)[S:2*S,S:2*S]
d=d-blur(190); ao=np.clip(.56+(d-blur(5))*8+(d-blur(20))*3.2+(d-blur(60))*1.5,0,1); h=np.clip(ao*(1-.8*ck),0,1)
gx=(np.roll(d,-1,1)-np.roll(d,1,1))/(2*M/S); gz=(np.roll(d,-1,0)-np.roll(d,1,0))/(2*M/S); k=.8; L=np.sqrt(1+(gx*k)**2+(gz*k)**2); nx=-gx*k/L; nz=-gz*k/L
edge=np.clip((d-blur(2.2))*55,-1,1); alb=np.clip(.5+(ta-.5)*.20+(tb-.5)*.26+(tc-.5)*.16+fuzz(9,6,120,.72)*.16+np.clip(edge,0,1)*.16,0,1)          # fresh edges are lighter
out=np.stack([nx*.5+.5,nz*.5+.5,alb,h],-1); out=(np.clip(out,0,1)*255).astype(np.uint8); np.save('/home/claude/web/out3/stone.npy',out); print(out.reshape(-1,4).mean(0),out.reshape(-1,4).std(0))
n=np.stack([nx,nz,np.sqrt(np.clip(1-nx*nx-nz*nz,0,1))],-1); s=np.clip(n@np.array([-.5,.55,.67]),0,1); v=(.30+.85*s)*(.35+.9*h)*(.6+.8*alb); cv2.imwrite('/tmp/stone.jpg',cv2.resize(np.tile(np.clip(v*190,0,255).astype(np.uint8)[::-1],(2,2)),(1400,1400),interpolation=cv2.INTER_AREA))

import sys; sys.path.insert(0,'/home/claude/web'); from squash import squash; squash(out,'stone',block=4,normal=False,small=1,q=88)
