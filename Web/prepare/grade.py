import numpy as np, cv2, sys
c=np.load('clouds.npy').astype(np.float32); H,W=c.shape[:2]; SUN=np.array([-.5,.67,-.55]); SUN/=np.linalg.norm(SUN)
el=(1-(np.arange(H)+.5)/H)*np.pi/2; az=((np.arange(W)+.5)/W-.5)*2*np.pi; E,A=np.meshgrid(el,az,indexing='ij'); d=np.stack([np.cos(A)*np.cos(E),np.sin(E),np.sin(A)*np.cos(E)],-1); mu=(d*SUN).sum(-1)
def lin(a): return (np.array(a)/255.)**2.2
K=[(0,(226,228,232)),(.05,(214,221,232)),(.14,(168,187,214)),(.32,(104,134,180)),(.60,(62,92,142)),(1,(40,64,108))]   # horizon to straight up
s=np.sin(E); sky=np.stack([np.interp(s,[k for k,_ in K],[lin(v)[i] for _,v in K]) for i in range(3)],-1)
glow=np.clip(mu,0,1); sky+=np.array([1,.90,.74])*((glow**7)*.16+(glow**40)*.35+(glow**420)*1.5)[...,None]; disc=np.clip((mu-np.cos(np.radians(1.5)))/2e-4,0,1)[...,None]; sky+=disc*np.array([9,8.2,6.8])
# far-away small lumps of cloud melt into the air
L,Am,a,D=[c[...,i:i+1] for i in range(4)]; col=L*np.array([1.,.915,.79])*1.55+Am*np.array([.40,.49,.66])*.62
far=1-np.exp(-(D/21.)**1.35); hz=lin((222,225,231))[None,None]; col=col*(1-far)+hz*a*far; img=sky*(1-a)+col
img=np.clip(img,0,None); img=img/(1+np.maximum(img-.72,0)*.62); out=np.clip(img,0,1)**(1/2.2); full=(out*255).astype(np.uint8)
import os
big=np.full((H*2,W,3),np.array([213,216,223],np.uint8),np.uint8); big[:H]=full
if os.path.exists('deck.npy') and np.load('deck.npy',mmap_mode='r').shape[1]==W:                 # the cloud sea, melting into the same pale air at the horizon
    c=np.load('deck.npy').astype(np.float32); L,Am,a,D=[c[...,i:i+1] for i in range(4)]; col=L*np.array([1.,.935,.83])*.98+Am*np.array([.40,.50,.69])*.50; far=1-np.exp(-(D/15.)**1.35); hz=lin((222,225,231))[None,None]; gap=lin((112,140,180))[None,None]; img=(gap*(1-a)+col)*(1-far*a)+hz*a*far; e=np.sin(((np.arange(H)+.5)/H)*np.pi/2)[:,None,None]; k=np.clip((e-.072)/.11,0,1); k=k*k*(3-2*k); img=img*k+hz*(1-k)
    img=np.clip(img,0,None); img=img/(1+np.maximum(img-.72,0)*.62); low=(np.clip(img,0,1)**(1/2.2)*255).astype(np.uint8); big[H:]=low; print('sea',low.mean((0,1)))
cv2.imwrite(sys.argv[1],big[...,::-1],[1,90]); cv2.imwrite('g.jpg',cv2.resize(big,(1600,800),interpolation=cv2.INTER_AREA)[...,::-1])
