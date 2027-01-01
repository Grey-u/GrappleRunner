# clouds.py - paints the sky: big sunlit clouds standing in a sea of mist, in the same blues as the Unreal sky
import numpy as np, sys, cv2
from numba import njit, prange
W,H=int(sys.argv[1]),int(sys.argv[2])
SUN=np.array([-.5,.67,-.55]); SUN/=np.linalg.norm(SUN)
r=np.random.default_rng(11); P=r.permutation(256).astype(np.int32); P=np.concatenate([P,P,P]); R=r.random(256)
@njit(fastmath=True)
def vn(x,y,z):                                  # smooth random lumps
    i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z)); u,v,w=x-i,y-j,z-k; u=u*u*u*(u*(u*6-15)+10); v=v*v*v*(v*(v*6-15)+10); w=w*w*w*(w*(w*6-15)+10); i&=255;j&=255;k&=255
    def h(a,b,c): return R[P[P[P[a&255]+(b&255)]+(c&255)]]
    a=h(i,j,k)*(1-u)+h(i+1,j,k)*u; b=h(i,j+1,k)*(1-u)+h(i+1,j+1,k)*u; c=h(i,j,k+1)*(1-u)+h(i+1,j,k+1)*u; d=h(i,j+1,k+1)*(1-u)+h(i+1,j+1,k+1)*u
    return (a*(1-v)+b*v)*(1-w)+(c*(1-v)+d*v)*w
@njit(fastmath=True)
def worley(x,y,z):                              # round billows, like a cauliflower
    i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z)); m=9.
    for a in range(-1,2):
        for b in range(-1,2):
            for c in range(-1,2):
                h=P[P[P[(i+a)&255]+((j+b)&255)]+((k+c)&255)]; dx=i+a+R[h]-x; dy=j+b+R[P[h]]-y; dz=k+c+R[P[h+7]]-z; d=dx*dx+dy*dy+dz*dz
                if d<m: m=d
    return 1-min(1.,np.sqrt(m))
# clouds live in a slab from 0.35 km to 5 km up (units: km)
LO,HI=.35,5.2
@njit(fastmath=True)
def dens(x,y,z,fine):
    if y<LO or y>HI: return 0.
    h=(y-LO)/(HI-LO); c=.62*vn(x*.13+3.1,1.7,z*.13+9.2)+.38*vn(x*.31+1,4.2,z*.31+5)           # where the cloud towers stand
    tall=max(0.,min(1.,(c-.47)*5.2)); 
    if tall<=0: return 0.
    top=.10+.90*tall; 
    if h>top: return 0.
    shape=min(1.,h*14)*min(1.,(top-h)*3.2+.05)
    b=.55*worley(x*.62,y*.70,z*.62)+.30*worley(x*1.35+4,y*1.5,z*1.35)+.15*vn(x*2.1,y*2.1,z*2.1)
    d=b*shape*1.25+tall*.34-.60
    if d<=0: return 0.
    if fine: d-=(.16*(1-worley(x*3.3,y*3.3,z*3.3))+.10*(1-worley(x*7.1+2,y*7.1,z*7.1))+.05*(1-vn(x*17,y*17,z*17)))*(1-min(1.,d*2.0))
    return max(0.,d)*5.5
@njit(parallel=True,fastmath=True)
def draw(W,H,sun):
    out=np.zeros((H,W,4),np.float32)
    for py in prange(H):
        el=(1-(py+.5)/H)*np.pi/2; sy=np.sin(el); cy=np.cos(el)
        for px in range(W):
            az=((px+.5)/W-.5)*2*np.pi; dx=np.cos(az)*cy; dz=np.sin(az)*cy; dy=sy; mu=dx*sun[0]+dy*sun[1]+dz*sun[2]
            s2=max(dy,.012); t0=LO/s2; t1=min(HI/s2,46.)
            if t0>46: continue
            n=110; st=(t1-t0)/n; st=min(st,.34); n=int((t1-t0)/st); T=1.; L=0.; A=0.; D=0.; t=t0+st*R[(px*7+py*13)&255]
            g1,g2=.72,-.18; ph=.62*(1-g1*g1)/(1+g1*g1-2*g1*mu)**1.5*.32+.38*(1-g2*g2)/(1+g2*g2-2*g2*mu)**1.5*.8+.34
            for i in range(n):
                x,y,z=dx*t+20,dy*t,dz*t+20; d=dens(x,y,z,True)
                if d>0:
                    od=0.; q=.07
                    for k in range(6):
                        od+=dens(x+sun[0]*q,y+sun[1]*q,z+sun[2]*q,k<2)*q*.9; q*=1.75
                    li=(np.exp(-od*1.9)+.34*np.exp(-od*.42)+.10*np.exp(-od*.12)); pw=1-np.exp(-d*2.4); li*=.30+.70*pw            # light eaten on the way in, soft glow inside
                    hh=(y-LO)/(HI-LO); am=.42+.58*min(1.,hh*1.6); a=1-np.exp(-d*st*4.2); L+=T*a*li*ph; A+=T*a*am; D+=T*a*t; T*=1-a
                    if T<.012: break
                t+=st
            out[py,px,0]=L; out[py,px,1]=A; out[py,px,2]=1-T; out[py,px,3]=D/max(1e-4,1-T)
    return out
if __name__=='__main__':
    c=draw(W,H,SUN); np.save('clouds.npy',c.astype(np.float16))
