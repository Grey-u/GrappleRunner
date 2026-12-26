"""Evening haze by distance, soft bloom round the glow, a light grade."""
import cv2,numpy as np,sys
D='/tmp/plants/GongpodTree2/'
def finish(shot):
    a=cv2.imread(D+'raw_%s.png'%shot).astype(np.float32)/255; z=cv2.imread(D+'z_%s.png'%shot,cv2.IMREAD_UNCHANGED)[...,0].astype(np.float32)/65535*200; z=cv2.medianBlur(z,5); h=a.shape[0]
    f=1-np.exp(-np.clip(z-44,0,None)/85); y=np.linspace(0,1,h)[:,None,None]; ridge=(z>190)&(cv2.GaussianBlur(a.max(2),(0,0),1.5)<.36)&(y[...,0]>.6)      # hills past 190 m are dark, sky is not
    f=np.where(z>190,np.where(ridge,.84,.0),f)[...,None]*.85; col=np.array([.50,.47,.52])*(1-y)+np.array([.52,.49,.55])*y; a=a*(1-f)+col*f
    b=np.clip(a[...,0]-.55*(a[...,1]+a[...,2])*.8-.10,0,1)[...,None]*a; s=h/800; a=a+1.1*cv2.GaussianBlur(b,(0,0),7*s)+1.3*cv2.GaussianBlur(b,(0,0),26*s); l=np.clip(a-.80,0,1); a+=.5*cv2.GaussianBlur(l,(0,0),9*s)
    cv2.imwrite(D+'r_%s.png'%shot,(np.clip(a,0,1)*255).astype(np.uint8))
if __name__=='__main__': [finish(s) for s in sys.argv[1:]]
