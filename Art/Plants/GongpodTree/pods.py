"""
GONGPOD TREE, part 3 of 4: THE GONGPODS (the one idea)
------------------------------------------------------
Two dry seed pods share one arched woody stem, just as a Cameroon double gong
is two flattened iron bells sharing one curved handle.

From the real African oil bean pod: flat and woody, narrow at the stem and
broad at the free end, slanting seed chambers you can see as soft swellings
outside and as cups inside, lengthwise fibres, a thick double seam.
From the real gong: the open mouth, the seam standing out as a flange, two
bells of slightly different size (so two notes), and legs that bend outwards.
Inside each pod one bean still hangs on its seed stalk. That is the clapper.

Every pair is made from its own numbers (length, width, bend, twist, how far
the mouth has split, chips in the lip), so no two are copies.
All sizes in metres. The arch top is at z = 0 and the pods hang down.
"""
import numpy as np, numba as nb
from skimage import measure
from wood import noise, smooth, largest, vol, smin

VOX=0.0038

@nb.njit(cache=True)
def ss(a,b,x):
    t=min(1.0,max(0.0,(x-a)/(b-a))); return t*t*(3-2*t)

@nb.njit(cache=True)
def pod(t,a,b,p,sd):
    """Distance to one pod. t = down the pod, a = seam to seam, b = through it."""
    L,W,Hf,Hb,bend,twist,split,side,wall,curl,cham,slant,skew,beant,beana,beanr,dent,fl=p
    x=t/L
    if x<-0.10 or x>1.35: return max(abs(t-L*0.5)-L*0.5,0.02)
    th=twist*x; c=np.cos(th);s=np.sin(th); a,b=a*c-b*s,a*s+b*c
    a-=bend*x*x*L; xc=min(max(x,0.0),1.1)
    grow=ss(-0.04,0.50,x)**0.85
    w=0.0235*ss(-0.13,0.03,x)+(W-0.0235)*grow*(0.90+0.10*xc)*(1+0.035*noise(x*5,sd,1.0,3)); k=a/w
    f=1.0 if b>0 else -1.0
    h=0.0225*ss(-0.13,0.03,x)+0.001+((Hf if b>0 else Hb)-0.0235)*ss(-0.02,0.55,x)
    # the dry valves start to curl open at the lip
    h+=curl*ss(0.72,1.05,x)**2
    mid=max(0.0,1-k*k)
    # --- outside relief: seed swellings, fibres, dents ---
    ph=(t+slant*a*f*0.0+slant*a)/cham; on=ss(0.14,0.30,x)*(1-ss(0.80,0.93,x))
    sw=(0.5+0.5*np.cos(2*np.pi*ph+0.8*noise(t*9,a*9,f+sd,5)))
    out=0.0112*sw*on*mid**1.3
    cord=abs(noise(t*1.3+sd,a*24+0.35*noise(t*4,a*5,sd,9),f*3.0,11)); out+=0.0080*(min(1.0,cord*3.2)**0.6-0.5)*grow*(0.5+0.5*mid)     # hard cords run from stem to lip
    crk=abs(noise(t*1.6+sd*2,a*9,f*4.0,16)); out-=0.0050*max(0.0,1-crk*8)*ss(0.55,1.0,x)      # drying cracks run up from the lip
    out-=0.007*dent*max(0.0,noise(t*6+sd*3,a*8,f*2.0,13)-0.25)
    out*=ss(-0.02,0.16,x)
    # --- outer lens made of two arcs meeting at the seam ---
    R=(w*w+h*h)/(2*h); do=np.sqrt(a*a+(abs(b)+R-h)**2)-R-out
    # --- seam flange with its split line, a bit wavy, chipped ---
    edge=w+fl*ss(0.02,0.35,x)*(1+0.20*noise(t*9,f*0.0,sd+(5.0 if a>0 else 0.0),14))
    thick=0.0150+0.0022*noise(t*18,(3.0 if a>0 else 0.0),sd,15)
    df=max(abs(b)-thick,abs(a)-edge); groove=max(edge-0.0095-abs(a),abs(b)-0.0040); df=max(df,-groove)
    d=smin(do,df,0.011)
    # --- hollow inside, with a cup for every seed and a ridge between them ---
    wi=w-wall*1.35; hi=h-wall
    if x>0.10 and wi>0.01 and hi>0.006:
        Ri=(wi*wi+hi*hi)/(2*hi); di=np.sqrt(a*a+(abs(b)+Ri-hi)**2)-Ri
        cup=0.5+0.5*np.cos(2*np.pi*ph); di+=0.0095*(1-cup)**2*(1-ss(0.86,0.99,x))*mid**0.5
        di=max(di,(0.13*L-t)); d=-smin(-d,di,0.006)
    # --- the mouth: two lips of different length, worn and nicked ---
    lip=L*(1+f*0.045*(1-k*k)+skew*k)+0.010*noise(a*13,f*2.0,sd,17)
    lip-=0.065*max(0.0,noise(a*17+4,f*5.0,sd,19)-0.45)
    d=-smin(-d,-(t-lip),0.007)
    # --- one seam has begun to split up from the mouth ---
    gap=0.040*ss(L*(1-split),L*1.02,t)**1.2
    if gap>0 and a*side>w*0.30: d=max(d,(gap-abs(b-0.004*noise(t*30,1.0,sd,20)))*0.9)
    # --- the bean on its stalk = the clapper ---
    bt=t-beant*L; ba=a-beana; q=0.35*side; bt,ba=bt*np.cos(q)-ba*np.sin(q),bt*np.sin(q)+ba*np.cos(q)
    e=np.sqrt((bt/(beanr*1.42))**2+(ba/(beanr*(1.0-0.12*bt/beanr)))**2+(b/(beanr*0.50))**2); db=(e-1)*beanr*0.50
    top=0.24*L; u=min(1.0,max(0.0,(t-top)/(beant*L-beanr-top))); ca=beana*u+0.016*np.sin(u*5.2+sd); cb=0.007*np.sin(u*7)
    dt=max(max(top-t,t-(beant*L-beanr*0.75)),0.0); ds=np.sqrt((a-ca)**2+(b-cb)**2+dt*dt)-(0.0066+0.010*(1-u)**6+0.004*u**8)
    return min(d,smin(db,ds,0.014))

@nb.njit(cache=True)
def fill(ox,oy,oz,nx,ny,nz,h,A,AR,pp,base,ax,lat,sd):
    F=np.empty((nx,ny,nz),np.float32); m=len(A)
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                x=ox+i*h;y=oy+j*h;z=oz+k*h; d=9.0
                for q in range(2):
                    X=x-base[q,0];Y=y-base[q,1];Z=z-base[q,2]
                    t=X*ax[q,0]+Y*ax[q,1]+Z*ax[q,2]; a=X*lat[q,0]+Y*lat[q,1]+Z*lat[q,2]
                    nx_=ax[q,1]*lat[q,2]-ax[q,2]*lat[q,1]; ny_=ax[q,2]*lat[q,0]-ax[q,0]*lat[q,2]; nz_=ax[q,0]*lat[q,1]-ax[q,1]*lat[q,0]
                    b=X*nx_+Y*ny_+Z*nz_
                    e=pod(t,a,b,pp[q],sd+q*17.3)
                    if e<d: d=e
                da=9.0
                for q in range(m-1):
                    if q==ARCH_END: continue
                    bx,by,bz=A[q+1,0]-A[q,0],A[q+1,1]-A[q,1],A[q+1,2]-A[q,2]; px,py,pz=x-A[q,0],y-A[q,1],z-A[q,2]
                    t=min(1.0,max(0.0,(px*bx+py*by+pz*bz)/(bx*bx+by*by+bz*bz))); r=AR[q]+(AR[q+1]-AR[q])*t
                    e=np.sqrt((px-t*bx)**2+(py-t*by)**2+(pz-t*bz)**2)-r
                    if e<da: da=e
                # stringy, knotted wood on the arch
                da-=0.0045*noise(x*34+sd,y*34,z*11,31)+0.0036*(0.4-abs(noise(x*62,y*62,z*9+sd,32)))+0.007*max(0.0,noise(x*20,y*20,z*20+sd,33)-0.3)
                F[i,j,k]=smin(d,da,0.034)
    return F
ARCH_END=40     # the arch line has 41 points, after that comes the hanging stem

def make_pair(seed):
    rng=np.random.default_rng(seed); U=rng.uniform
    n=41; s=np.linspace(-1,1,n)
    # arch centre line traced from the Bruecke-Museum gong photo (pixels), then varied
    G=np.array([(560,345),(590,268),(601,205),(601,146),(620,106),(657,90),(694,106),(709,146),(709,205),(722,268),(755,335)],float)
    G=(G-[657,90])*0.00140*np.array([1,-1]); G*=np.array([U(0.92,1.30),U(0.88,1.06)]); G+=rng.normal(0,0.0045,G.shape); G[5]=0
    q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G,axis=0),axis=1))]; q/=q[-1]; from scipy.interpolate import CubicSpline
    XZ=CubicSpline(q,G)((s+1)/2); Y=0.010*np.sin(3*s+U(0,6))+0.020*s*U(-1,1)
    A=np.c_[XZ[:,0],Y,XZ[:,1]]; A-=A[n//2]; lean=U(-0.04,0.04); A[:,2]+=lean*s
    R=0.0215+0.009*np.exp(-(s/0.16)**2)+0.004*np.abs(s)**6+0.0035*np.exp(-((np.abs(s)-U(0.5,0.7))/0.07)**2)
    # knob where the vine meets the arch, like the swollen receptacle on locust bean stalks
    st=np.array([[0,0,-0.004],[0.002,0.001,0.035],[U(-.006,.006),U(-.006,.006),0.075],[0,0,0.16]]); sr=np.array([0.036,0.036,0.022,0.012])      # tapers so that the vine closes over it
    A2=np.vstack([A,st]); R2=np.r_[R,sr]
    base=[];ax=[];lat=[];pp=[]
    small=rng.integers(0,2)
    for q,sg in enumerate((-1,1)):
        k=0 if q==0 else n-1; tan=A[0]-A[2] if q==0 else A[-1]-A[-3]; tan/=np.linalg.norm(tan)
        sp=np.radians(U(9,24)); want=np.array([sg*np.sin(sp),U(-0.13,0.13),-np.cos(sp)]); d=want+0.15*tan; d/=np.linalg.norm(d)
        yaw=U(-0.55,0.55); l=np.array([np.cos(yaw)*sg,np.sin(yaw),0.0]); l-=d*np.dot(l,d); l/=np.linalg.norm(l)
        sc=U(0.84,0.92) if q==small else U(0.97,1.05); L=0.655*sc*U(0.97,1.04)
        base.append(A[k]-d*0.012); ax.append(d); lat.append(l)
        pp.append([L,0.134*sc*U(0.90,1.10),0.050*sc*U(0.88,1.15),0.050*sc*U(0.88,1.15),U(-0.10,0.13),U(-0.45,0.45),U(0.26,0.50),rng.choice([-1.0,1.0]),
                   0.0125,U(0.012,0.030),0.088*sc*U(0.95,1.12),U(0.35,0.75),U(-0.055,0.055),U(0.95,1.00),U(-0.02,0.02),0.040*U(0.92,1.1),U(0.4,1.3),0.0230*U(0.85,1.20)])
    base=np.array(base);ax=np.array(ax);lat=np.array(lat);pp=np.array(pp)
    lo=np.array([-0.64,-0.31,-1.17]); hi=np.array([0.64,0.31,0.13]); N=np.ceil((hi-lo)/VOX).astype(int)
    F=fill(lo[0],lo[1],lo[2],N[0],N[1],N[2],VOX,A2,R2,pp,base,ax,lat,float(seed%97)+0.37)
    assert min(F[0].min(),F[-1].min(),F[:,0].min(),F[:,-1].min(),F[:,:,0].min())>0,'pod touches its box'
    F[:,:,-1]=np.maximum(F[:,:,-1],0.001)
    V,T,_,_=measure.marching_cubes(F,0.0,allow_degenerate=False); V=V*VOX+lo; T=T[:,::-1]
    V,T=largest(V,T)
    if vol(V,T)<0: T=T[:,::-1]
    return smooth(V,T,3),T,(pp,base,ax,lat,A2,float(seed%97)+0.37)

def grain_coords(V,T,info):
    """For the fibre recipe: (across, which face, down) in centimetres for every
    triangle corner, following each pod's own bend and twist, or the arch."""
    pp,base,ax,lat,A2,sd=info; C=V[T].mean(1); out=np.zeros((len(T),3,3),np.float32); X=V[T]
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A2[:41],axis=0),axis=1))]
    d=np.linalg.norm(C[:,None]-A2[None,:41],axis=2); near=d.min(1); best=np.full(len(T),9.0); 
    k=np.linalg.norm(X[:,:,None]-A2[None,None,:41],axis=3).argmin(2)
    out[...,0]=100*(X[...,1]-A2[k,1])+3; out[...,1]=40+2.5*np.sign((C-A2[d.argmin(1)])@[1,0,.5])[:,None]; out[...,2]=100*s[k]+0*X[...,2]
    dz=X-A2[k]; tan=np.gradient(A2[:41],axis=0); tan/=np.linalg.norm(tan,axis=1)[:,None]; out[...,2]+=100*np.einsum('ijk,ijk->ij',dz,tan[k])
    for q in range(2):
        n=np.cross(ax[q],lat[q]); L,_,_,_,bend,twist=pp[q][:6]
        def loc(P):
            D=P-base[q]; t=D@ax[q]; a=D@lat[q]; b=D@n; th=twist*t/L; a,b=a*np.cos(th)-b*np.sin(th),a*np.sin(th)+b*np.cos(th); return t,a-bend*(t/L)**2*L,b
        t,a,b=loc(C); mine=(t>0.03)&(np.sign(C[:,0]-0.0)==np.sign(base[q][0])); tt,aa,_=loc(X[mine]); out[mine,:,0]=aa*100+30*q; out[mine,:,1]=(np.sign(b[mine])*3+10*q+sd)[:,None]; out[mine,:,2]=tt*100+50*q
    return out
