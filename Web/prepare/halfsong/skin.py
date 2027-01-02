# skin.py - paints the picture for Halfsong's new wings and back legs (veins, folds, fur, horn), then squashes all his pictures for the Quest.
# Run after build.py:  python3 beast/skin.py
import sys; sys.path[:0]=['/home/claude/web']; import numpy as np,cv2; from squash import squash
R=np.random.default_rng(8); S=2048; k=2; pic=np.zeros((S,S,3),np.float32)
def fuzz(h,w,sx,sy,seed,o=4):
    r=np.random.default_rng(seed); a=np.zeros((h,w),np.float32); t=0
    for i in range(o): n=r.standard_normal((max(2,int(h/sy*2**i))+1,max(2,int(w/sx*2**i))+1)).astype(np.float32); a+=cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)*.55**i; t+=.55**i
    return a/t
ivory,warm,vein,edge=[np.array(c,np.float32) for c in((226,214,196),(200,176,166),(112,90,86),(92,76,68))]
def membrane(x0,y0,x1,y1,seed,sides=(1,1)):
    w,h=(x1-x0)*k,(y1-y0)*k; U,V=np.meshgrid((np.arange(w)+.5)/w,(np.arange(h)+.5)/h); mid=np.sin(np.pi*np.clip(U,0,1)); c=ivory+(warm-ivory)*(np.clip(mid*.75+fuzz(h,w,180,260,seed)*.25,0,1)*(.35+.65*V))[...,None]
    fold=fuzz(h,w,26,900,seed+1,3); c*=1+(.075*fold*(.3+mid))[...,None]; c*=1+(.05*fuzz(h,w,9,9,seed+2,3))[...,None]          # long folds, and fine leathery grain
    L=np.zeros((h,w),np.float32); r=np.random.default_rng(seed+3)
    def grow(x,y,a,t,n):
        for _ in range(n):
            a+=r.normal()*.16; a+=(np.pi/2-a)*.03; x2=x+np.cos(a)*15*k/2; y2=y+np.sin(a)*15*k/2; cv2.line(L,(int(x*8),int(y*8)),(int(x2*8),int(y2*8)),float(min(1,.35+t/6)),max(1,int(round(t))),cv2.LINE_AA,3); x,y=x2,y2; t*=.965
            if not(0<x<w and 0<y<h): return
            if r.random()<.15 and t>1.1: grow(x,y,a+r.choice([-1,1])*r.uniform(.4,.9),t*.66,int(n*.62))
    for side in (0,1):
        for v in np.linspace(.02,.86,9): grow(0 if side==0 else w-1,(v+r.normal()*.02)*h,(.72 if side==0 else np.pi-.72)+r.normal()*.12,5.2*(1-.45*v)*k/2,34)
    soft=cv2.GaussianBlur(L,(0,0),3.2*k); c=c*(1-.30*np.clip(soft*1.7,0,1))[...,None]; c=c+(vein-c)*(np.clip(L,0,1)*.62)[...,None]; c*=1+(.10*np.clip(np.roll(L,(-2*k,-2*k),(0,1))-L,0,1))[...,None]
    near=np.minimum(U if sides[0] else 1,(1-U) if sides[1] else 1); c*=(.74+.26*np.clip(near/.07,0,1))[...,None]; e=np.clip((V-.955)/.045,0,1)+.25*(np.clip((V-.86)/.14,0,1)*np.clip(.5+fuzz(h,w,60,60,seed+5),0,1)); c=c+(edge-c)*(np.clip(e,0,1)*.8)[...,None]; pic[y0*k:y1*k,x0*k:x1*k]=c
membrane(0,0,256,640,11); membrane(256,0,512,640,12); membrane(512,0,768,640,13,(1,0)); membrane(768,0,896,640,14); membrane(896,0,1024,640,15)
def strip(y0,y1,f): h=(y1-y0)*k; U,V=np.meshgrid((np.arange(S)+.5)/S,(np.arange(h)+.5)/h); pic[y0*k:y1*k]=f(U,V,h)
fur=lambda h,seed: .55*fuzz(h,S,110,7,seed,3)+.45*fuzz(h,S,50,5,seed+1,3)
def arm(U,V,h): c=np.array([224,222,219],np.float32)*(1+.13*fur(h,31))[...,None]; t=np.clip((U-.80)/.2,0,1)[...,None]; return (c*(1-t)+ivory*.92*t)*(.86+.14*V)[...,None]
def fing(U,V,h): c=ivory+(np.array([92,66,48],np.float32)-ivory)*np.clip((U-.28)/.72,0,1)[...,None]**1.2; ring=.5+.5*np.sin(U*260+fuzz(h,S,40,30,33)*2); return c*(1-.12*ring*(U>.1))[...,None]*(1+.06*fuzz(h,S,80,4,34))[...,None]
def claw(U,V,h): return np.array([66,50,42],np.float32)*(1.25-.5*U+.35*np.clip(1-np.abs(V-.35)/.12,0,1)+.10*fuzz(h,S,160,4,35))[...,None]
def leg(U,V,h): c=np.array([222,219,215],np.float32)*(1+.17*fur(h,36))[...,None]*(1-.10*np.clip(fuzz(h,S,260,60,37),0,1))[...,None]; t=np.clip((U-.76+.05*fuzz(h,S,30,10,38))/.22,0,1)[...,None]; return (c*(1-t)+np.array([92,82,76],np.float32)*(1+.2*fur(h,39))[...,None]*t)
strip(640,704,arm); strip(704,768,fing); strip(768,800,claw); strip(800,1024,leg)
out=cv2.resize(np.clip(pic,0,255),(1024,1024),interpolation=cv2.INTER_AREA).astype(np.uint8); cv2.imwrite('/tmp/wing.jpg',out[...,::-1]); q='/home/claude/web/out3/'
squash(np.dstack([out,np.full((1024,1024),255,np.uint8)]),'halfsong_w',block=6,q=88,small=1); squash(np.load(q+'halfsong_c.npy'),'halfsong_c',block=6,q=88); squash(np.load(q+'halfsong_n.npy'),'halfsong_n',block=6,q=90,normal=True,small=1); squash(np.load(q+'halfsong_h.npy'),'halfsong_h',block=6,q=88,small=1)
