"""
GONGPOD (fantasy version), part 3: THE GONG PODS
------------------------------------------------
A pair = one yoke (the bent handle of a double gong) that splits into two pods.
Each pod is a dry bean pod and a flattened bell at once: thick raised seams down
both edges, seed swellings, lengthwise cords, a mouth with flared lips. Inside
hangs the clapper: a bean as big as a pumpkin on a ringed, muscular stalk.
The pod is worked out at length 1 and scaled afterwards.
"""
import numpy as np, numba as nb
from skimage import measure
import wood as W, pose as Q
from wood import noise, smin
VOX=0.0098

@nb.njit(cache=True)
def ss(a,b,x):
    t=min(1.0,max(0.0,(x-a)/(b-a))); return t*t*(3-2*t)

@nb.njit(cache=True)
def pod(t,a,b,op,sw,sd,wm,hm):
    """returns distance to shell, distance to tongue, and how deep inside the mouth we are"""
    x=min(max(t,0.0),1.12); f=1.0 if b>0 else -1.0
    bend=.02*np.sin(sd); a0=a; a=a-bend*x*x
    w=.046+(.205*wm-.046)*ss(.02,.30,x)**.75+.060*ss(.25,1.0,x)+.045*op*ss(.84,1.04,x)**1.5      # narrow neck, square shoulders, then wider: the gong outline
    h=.046+(.088*hm-.046)*ss(-.02,.38,x); shut=.022+.0*x; mouth=.115+.085*ss(.84,1.04,x)**1.4
    h=h*(1-ss(.50,1.0,x))+(shut*(1-op)+mouth*op)*ss(.50,1.0,x)
    k=a/w; mid=max(0.0,1-k*k)
    cham=.150; ph=(t+.42*a*f)/cham+sd; on=ss(.16,.32,x)*(1-ss(.74,.90,x)); out=.0105*(.5+.5*np.cos(2*np.pi*ph+.8*noise(t*7,a*7,f+sd,5)))*on*mid**1.2
    cord=abs(noise(t*1.4+sd,a*15+.4*noise(t*4,a*5,sd,9),f*3.0,11)); out+=.0085*(min(1.0,cord*3.2)**.6-.5)*ss(.02,.3,x)*(.4+.6*mid)
    out-=.010*max(0.0,noise(t*5+sd*3,a*6,f*2.0,13)-.35)
    R=(w*w+h*h)/(2*h); do=np.sqrt(a*a+(abs(b)+R-h)**2)-R-out
    edge=w+.027*ss(.0,.25,x)*(1+.25*noise(t*9,0.0,sd+(5.0 if a>0 else 0.0),14)); thick=.0205+.003*noise(t*14,(3.0 if a>0 else 0.0),sd,15)
    df=max(abs(b)-thick,abs(a)-edge); df=max(df,-max(edge-.011-abs(a),abs(b)-.0055)); d=smin(do,df,.016)
    wall=.0235; wi=w-wall*1.3; hi=h-wall; dep=9.0
    if hi>.004:
        Ri=(wi*wi+hi*hi)/(2*hi); di=np.sqrt(a*a+(abs(b)+Ri-hi)**2)-Ri; cup=.5+.5*np.cos(2*np.pi*ph); di+=.012*(1-cup)**2*(1-ss(.72,.88,x))*mid**.5+.0060*(.5+.5*np.cos(a*105+2*np.sin(t*4)+sd))*ss(.35,.7,x)*(1-ss(.93,1.02,x))      # soft pleats run up the inside, like the roof of a mouth
        di=max(di,.16-t); dep=di; d=-smin(-d,di,.008)
    lip=1.0+f*.03*(1-k*k)*op+.022*noise(a*7,f*2.0,sd,17)+.008*noise(a*24,f*2.0,sd,18)-.05*max(0.0,noise(a*9+4,f*5.0,sd,19)-.42)
    d=-smin(-d,-(t-lip),.012)
    # clapper: stalk of ringed muscle, swinging, with the bean at its end
    tl=.58+.44*op; u=(t-.10)/(tl-.10); uc=min(1.0,max(0.0,u)); ang=sw*uc**1.4; ca=np.sin(ang)*(uc*(tl-.1))*.95; ct=.10+uc*(tl-.10)*np.cos(ang*.6)
    # sample the curve to find the nearest point
    best=9.0; bu=0.0
    for q in range(17):
        v=q/16.0; an=sw*v**1.4; pa=np.sin(an)*v*(tl-.1); pt=.10+v*(tl-.10)*np.cos(an*.55); e=(a0-pa)**2+(t-pt)**2+(b-.012*np.sin(5*v+sd))**2
        if e<best: best=e;bu=v
    ds=np.sqrt(best)-(.036*(1-bu)**1.5+.029+.0055*np.sin(bu*62)*(bu>.12)+.010*np.exp(-((bu-.8)/.1)**2)); 
    an=sw; ea=np.sin(an)*(tl-.1); et=.10+(tl-.10)*np.cos(an*.55); dt=t-et; da=a0-ea; c=np.cos(an*1.2); s=np.sin(an*1.2); dt,da=dt*c+da*s,-dt*s+da*c
    nm=np.sqrt(((dt+.22*da*da/.1)/.088)**2+(da/.112)**2+(b/.050)**2); db=(nm-1)*.050      # a flat kidney-shaped oil bean, wider than long
    return d,smin(ds,db,.03),dep

@nb.njit(cache=True)
def fill(lo,n,h,Y,YR,base,ax,lat,op,sw,sd,wm,hm,F,G,I):
    for i in range(n[0]):
        for j in range(n[1]):
            for k in range(n[2]):
                x=lo[0]+i*h;y=lo[1]+j*h;z=lo[2]+k*h; d=9.0;g=9.0;dep=9.0
                for q in range(2):
                    X=x-base[q,0];Yy=y-base[q,1];Z=z-base[q,2]; t=X*ax[q,0]+Yy*ax[q,1]+Z*ax[q,2]
                    if t<-.12 or t>1.35: continue
                    a=X*lat[q,0]+Yy*lat[q,1]+Z*lat[q,2]; bx=ax[q,1]*lat[q,2]-ax[q,2]*lat[q,1];by=ax[q,2]*lat[q,0]-ax[q,0]*lat[q,2];bz=ax[q,0]*lat[q,1]-ax[q,1]*lat[q,0]
                    e,tg,dp=pod(t,a,X*bx+Yy*by+Z*bz,op,sw*(1.0 if q==0 else .55),sd+q*3.1,wm[q],hm[q])
                    if t<0: e=max(e,-t-.02)
                    if e<d: d=e
                    if tg<g: g=tg
                    if dp<dep: dep=dp
                dy=9.0
                for q in range(len(Y)-1):
                    if q==20: continue
                    ex,ey,ez=Y[q+1,0]-Y[q,0],Y[q+1,1]-Y[q,1],Y[q+1,2]-Y[q,2]; t=min(1.0,max(0.0,((x-Y[q,0])*ex+(y-Y[q,1])*ey+(z-Y[q,2])*ez)/(ex*ex+ey*ey+ez*ez)))
                    e=np.sqrt((x-Y[q,0]-t*ex)**2+(y-Y[q,1]-t*ey)**2+(z-Y[q,2]-t*ez)**2)-(YR[q]+(YR[q+1]-YR[q])*t)
                    if e<dy: dy=e
                dy+=.005*noise(x*16,y*16,z*16,31)-.004*abs(np.sin(z*95+2*noise(x*9,y*9,z*9,32)))
                sh=smin(d,dy,.045); F[i,j,k]=smin(sh,g,.018); G[i,j,k]=sh-g; I[i,j,k]=dep

def make_pair(p,i):
    A=Q.ARCHES[i]; L=A['pod']; rng=np.random.default_rng(40+i); U=rng.uniform; o,side,front,down,wt=Q.pair_frame(p,i); op=float(p['open']); r0=wt/L
    g=.125; s=np.linspace(-1,1,21); splay=np.radians(5+10*op+8*p['hit']*(i==0)); x=np.sign(s)*(g*np.minimum(1,(1-(1-np.clip(abs(s)*2.0,0,1))**2)**.5)+.085*np.clip((abs(s)-.5)/.5,0,1)**1.6)
    z=.045+.275*abs(s)**1.5+U(-.012,.012)*s; Y=np.c_[x,.010*np.sin(4*s+i),z]; YR=.044+.024*np.exp(-(s/.3)**2)+.004*abs(s)
    st=np.array([[0,0,-.05*1],[0,0,.0],[0,0,.055]]); Yr=np.r_[YR,[r0*.93,r0*.96,.080]]; Y=np.vstack([Y,st])
    base=[];ax=[];lat=[]
    for q,sg in enumerate((-1,1)):
        a=splay*U(.85,1.2); d=np.array([sg*np.sin(a),U(-.05,.05)+.10*sg*0,np.cos(a)]); d/=np.linalg.norm(d); yw=U(-.22,.22)+sg*.10; l=np.array([np.cos(yw),np.sin(yw),0]); l-=d*(d@l); l/=np.linalg.norm(l)
        base.append(Y[0 if q==0 else 20]-d*.02); ax.append(d); lat.append(l)
    lo=np.array([-1.06,-.40,-.075]); hi=np.array([1.06,.40,1.60]); n=np.ceil((hi-lo)/VOX).astype(int); F=np.empty(n,np.float32);G=np.empty(n,np.float32);I=np.empty(n,np.float32)
    fill(lo,n,VOX,Y,Yr,np.array(base),np.array(ax),np.array(lat),op,float(.62*p['hit']*(i==0)+.07*np.sin(i*2)*op),1.7*i+.4,np.array([1.0,U(.86,.94)]),np.array([U(.92,1.1),U(.9,1.08)]),F,G,I)
    F[:,:,0]=1; assert min(F[0].min(),F[-1].min(),F[:,0].min(),F[:,-1].min(),F[:,:,-1].min())>0,'pod touches its box'
    V,T,_,_=measure.marching_cubes(F,0.0); from scipy.ndimage import map_coordinates as mc
    tongue=(mc(G,V.T,order=1)>.0).astype(float); dep=mc(I,V.T,order=1); V=V*VOX+lo; V0=V.copy()
    keep=W.largest(np.c_[V,tongue,dep],T); V=keep[0][:,:3]; tongue=keep[0][:,3]; dep=keep[0][:,4]; T=keep[1]; T=T[:,::-1] if W.vol(V,T)<0 else T
    V=W.smooth(V,T,2); qa=np.zeros((len(T),3,3),np.float32); X=V[T]; C=X.mean(1)
    for q in range(2):
        D=X-base[q]; m=np.sign(C[:,0])==(-1 if q==0 else 1); nn=np.cross(ax[q],lat[q]); qa[m,:,0]=(D[m]@lat[q])*1+q*3.; qa[m,:,2]=(D[m]@ax[q])*1+q*5.; qa[m,:,1]=np.sign((C[m]-base[q])@nn)[:,None]*.05
    down_t=np.clip(V[:,2],0,1.4); inner=np.clip((.010-dep)/.008,0,1)*(1-tongue)
    B=np.stack([side,front,down]); Vw=o+(V*L)@B; T=T if np.linalg.det(B)>0 else T[:,::-1]
    return Vw,T,dict(inner=inner,tongue=tongue,deep=down_t),qa,L

if __name__=='__main__':
    for i in range(5):
        V,T,a,q,L=make_pair(Q.AWAKE,i); print(i,L,len(V),len(T),W.holes(T),V.min(0).round(1),V.max(0).round(1))
