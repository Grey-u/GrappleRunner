# lays each cheek design on its photographed face, following the real shape of the cheek
import numpy as np,json,sys
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates,zoom
from cheek_marks import SET
lin=lambda c: np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
SIZE={'Edojin':(-4,74,-.4,-11.0),'Kalarian':(-10,80,2.6,-13.5),'Aelorian':(-6,80,.9,-11.4),'Liraxian':(-6,76,.1,-11.0),'Songlani':(-6,78,.2,-11.2),'Manai':(-7,76,1.3,-11.2)}                  # where the design sits: degrees round the head (0 = ear), then cm under the eye
def go(n,out=(1600,2000),k=.98):
    J=json.load(open(f'shots/{n}.json')); W,H=out; P=lin(np.asarray(Image.open(f'shots/{n}_photo.png').convert('RGB')).astype(float)/255)
    d=np.fromfile(f'shots/{n}_depth.raw','f4').reshape(1000,800); on=d<130; dd=np.where(on,d,0); w=gaussian_filter(on.astype(float),3); d=np.where(on,gaussian_filter(dd,3)/np.maximum(w,1e-3),999); d=zoom(d,2,order=1)
    _,p,y=np.radians(J['rot']); f=np.array((np.cos(p)*np.cos(y),np.cos(p)*np.sin(y),np.sin(p))); r=np.array((-np.sin(y),np.cos(y),0)); u=np.array((-np.sin(p)*np.cos(y),-np.sin(p)*np.sin(y),np.cos(p)))
    t=np.tan(np.radians(J['fov']/2)); xx,yy=np.meshgrid((2*(np.arange(W)+.5)/W-1)*t,(1-2*(np.arange(H)+.5)/H)*t*H/W); pos=np.array(J['cam'])+d[...,None]*(f+xx[...,None]*r+yy[...,None]*u)
    eye=J['spots']['FACIAL_R_Eye'][2]; phi=np.degrees(np.arctan2(pos[...,1]-3,-pos[...,0])); a0,a1,z0,z1=SIZE.get(n,(-7,76,1.6,-11.2))
    U=(phi-a0)/(a1-a0); V=(pos[...,2]-eye-z0)/(z1-z0); ins=(U>0)&(U<1)&(V>0)&(V<1)&(d<130)
    T=np.asarray(Image.open(f'T_Mark_{n}.png')).astype(float)/255; c=[V*1023,U*1023]; M=np.stack([map_coordinates(T[...,i],c,order=1,mode='constant') for i in range(4)],-1); a=(M[...,3]*ins)
    a=a*np.clip((eye-1.0-pos[...,2])/.9+np.clip((30-phi)/12,0,1),0,1)                 # keep clear of the eye socket, but let it climb towards the temple
    R=np.hypot(pos[...,0],pos[...,1]-3); a=a*np.clip((R-4.6)/.8,0,1) if n!='Manai' else a      # the neck is thinner than the face, so this keeps the design off it
    a=a*(V<.74) if n=='Kalarian' else a      # the hoof trail is left off: it would land on the neck
    lum=P@[.2126,.7152,.0722]; sk=ins&(a>.02); base=np.median(lum[sk]); sh=(lum/base)**.72; sh=np.minimum(sh,2.6)
    col=lin(M[...,:3]); lit=col*k*sh[...,None]; out_=P*(1-a[...,None])+lit*a[...,None]
    g=SET[n][4]
    if g: q=np.clip((a-.5)/.4,0,1)[...,None]*lin(np.array(SET[n][1])/255.); out_=out_+g*(.30*q+.9*gaussian_filter(q,(9,9,0))*.35+.5*gaussian_filter(q,(34,34,0))*.45)
    im=Image.fromarray((np.clip(srgb(np.clip(out_,0,1)),0,1)*255).astype(np.uint8)); im.save(f'on_{n}.png'); return im
if __name__=='__main__':
    N=list(SET) if len(sys.argv)<2 else sys.argv[1:]; o=Image.new('RGB',(500*min(len(N),4),625*((len(N)+3)//4)))
    for i,n in enumerate(N): o.paste(go(n).resize((500,625),Image.LANCZOS),((i%4)*500,(i//4)*625))
    o.save('faces.png')
