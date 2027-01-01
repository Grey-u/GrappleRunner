# deck.py - the lower half of the sky: a sunlit sea of clouds far below you
import numpy as np, sys, cv2
from numba import njit, prange
sys.argv=[sys.argv[0]]+(sys.argv[1:] or ['800','200'])
from clouds import vn, worley, R, P, SUN
W,H=int(sys.argv[1]),int(sys.argv[2]); LO,HI=-3.3,-1.45
@njit(fastmath=True)
def dens(x,y,z,fine):
    if y<LO or y>HI: return 0.
    h=(y-LO)/(HI-LO); c=.55*vn(x*.30+7.1,2.2,z*.30+1.2)+.30*vn(x*.75+3,7.1,z*.75)+.15*worley(x*.55,3.3,z*.55); top=.20+.95*max(0.,min(1.,(c-.33)*2.1))
    if h>top: return 0.
    b=.60*worley(x*1.05,y*1.2,z*1.05)+.28*worley(x*2.3+4,y*2.4,z*2.3)+.12*vn(x*4,y*4,z*4); d=b*min(1.,(top-h)*3.4+.04)*1.35-.30
    if d<=0: return 0.
    if fine: d-=(.15*(1-worley(x*5.1,y*5.1,z*5.1))+.08*(1-worley(x*10.3+2,y*10.3,z*10.3)))*(1-min(1.,d*1.8))
    return max(0.,d)*7.
@njit(parallel=True,fastmath=True)
def draw(W,H,sun):
    out=np.zeros((H,W,4),np.float32)
    for py in prange(H):
        el=-((py+.5)/H)*np.pi/2; sy=np.sin(el); cy=np.cos(el)
        for px in range(W):
            az=((px+.5)/W-.5)*2*np.pi; dx=np.cos(az)*cy; dz=np.sin(az)*cy; dy=sy; mu=dx*sun[0]+dy*sun[1]+dz*sun[2]; s2=min(dy,-.012); t0=HI/s2; t1=min(LO/s2,46.)
            if t0>46: continue
            n=90; st=min((t1-t0)/n,.20); n=int((t1-t0)/st)+1; T=1.;L=0.;A=0.;D=0.; t=t0+st*R[(px*7+py*13)&255]; ph=.38*(1-.0324)/(1+.0324+.36*mu)**1.5+.62
            for i in range(n):
                x,y,z=dx*t+40,dy*t,dz*t+13; d=dens(x,y,z,t<16)
                if d>0:
                    od=0.; q=.05
                    for k in range(6): od+=dens(x+sun[0]*q,y+sun[1]*q,z+sun[2]*q,False)*q*.9; q*=1.7
                    li=(np.exp(-od*1.9)+.34*np.exp(-od*.42)+.10*np.exp(-od*.12))*(.34+.66*(1-np.exp(-d*2.4))); hh=(y-LO)/(HI-LO); am=.38+.62*hh; a=1-np.exp(-d*st*5.); L+=T*a*li*ph; A+=T*a*am; D+=T*a*t; T*=1-a
                    if T<.012: break
                t+=st
            out[py,px,0]=L; out[py,px,1]=A; out[py,px,2]=1-T; out[py,px,3]=D/max(1e-4,1-T)
    return out
np.save('deck.npy',draw(W,H,SUN).astype(np.float16))
