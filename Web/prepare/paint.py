# paint.py - turns the baked light and colour into the finished pictures the headset loads
import numpy as np, sys, cv2, glob, os
def film(x):                                   # a soft film curve, like the camera in the game
    x=np.clip(x,0,None); return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)
def paint(n,out='site/a/',q=88,expo=1.0):
    a=np.load(f'out/{n}.npy').astype(np.float32); col,lit=a[0],a[1]
    full=(lit.sum(2)>1e-5); full=cv2.erode(full.astype(np.uint8),np.ones((3,3),np.uint8),iterations=1)>0; lit8=np.clip(lit,0,8)
    lit=cv2.fastNlMeansDenoisingColored((np.clip(lit8/3.2,0,1)**.5*255).astype(np.uint8),None,5,5,5,13)                       # clean the speckles out of the light only
    lit=(lit.astype(np.float32)/255)**2*3.2; l=lit.mean(2,keepdims=True); cave=n in('arch0','twist0'); lit=(lit+np.array([.055,.075,.075],np.float32)*cave)*np.clip(l/1.15,.18,2.2)**(.18 if cave else .45); c=film(col*lit*expo*.66); c=np.clip(c,0,1)**(1/2.2)
    img=(c*255).astype(np.uint8); m=(~full).astype(np.uint8)
    if m.any():                                # fill the gaps with nearby colour so no dark seams show from far away
        small=img.copy(); w=full.astype(np.float32)[...,None]; acc=small*w
        for k in (9,33,129): 
            b=cv2.blur(acc,(k,k)); bw=cv2.blur(w,(k,k))[...,None] if w.ndim==3 else 0; f=b/np.maximum(bw,1e-4); miss=(w[...,0]==0)&(bw[...,0]>.0005); acc[miss]=f[miss]; w[miss]=1
        img=np.where(w>0,acc,np.array([120,100,80],np.float32)).astype(np.uint8)
    cv2.imwrite(out+n+'.jpg',img[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q]); print(n,img.mean((0,1)),os.path.getsize(out+n+'.jpg')//1024,'KB')
if __name__=='__main__':
    for n in sys.argv[1:] or [os.path.basename(f)[:-4] for f in sorted(glob.glob('out/*.npy'))]: paint(n)
