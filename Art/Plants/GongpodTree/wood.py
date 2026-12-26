"""
GONGPOD TREE, part 2 of 4: THE WOOD
-----------------------------------
Turns the centre lines from skeleton.py into ONE grown piece of wood.

Idea: for every point in space we can ask "how far is the nearest wood?". That
number is called a signed distance. When two branches meet we blend their two
distances softly, and the wood swells into a collar at the fork like the real
thing, with no pipe poked into another pipe. We only do the sum in small boxes
close to the wood, otherwise it would need far too much memory.

After that the bark is pushed in and out for real (plates, cracks, flakes,
stretch wrinkles at the forks, healed-over scars), and finally the mesh is
thinned so triangles are spent only where there is shape to show.
"""
import numpy as np, numba as nb
from skimage import measure

H=0.0235            # size of one little cube, metres
BLOCK=32           # cubes per box side
BASE=0.1037         # how far the solid goes below the ground
THIN=0.026         # wood thinner than this radius is drawn by twigs() instead

# ------------------------------------------------------------------ noise ---
@nb.njit(cache=True)
def _h(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    n=((n^(n>>16))*2246822519)&0xffffffff
    return ((n^(n>>15))&0xffffff)/16777216.0

@nb.njit(cache=True)
def noise(x,y,z,s):
    """Smooth random hills between -1 and 1."""
    i=int(np.floor(x)); j=int(np.floor(y)); k=int(np.floor(z)); u=x-i; v=y-j; w=z-k
    u=u*u*u*(u*(u*6-15)+10); v=v*v*v*(v*(v*6-15)+10); w=w*w*w*(w*(w*6-15)+10); r=0.0
    for a in range(2):
        for b in range(2):
            for c in range(2):
                r+=(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)*_h(i+a,j+b,k+c,s)
    return r*2-1

@nb.njit(cache=True)
def cells(x,y,z,s):
    """Cracked-mud pattern: distance to the nearest crack, which plate we are on
    (as a random number), and where we are on that plate."""
    i=int(np.floor(x)); j=int(np.floor(y)); k=int(np.floor(z)); f1=9.0;f2=9.0;idn=0.0;ox=0.0;oy=0.0;oz=0.0
    for a in range(-1,2):
        for b in range(-1,2):
            for c in range(-1,2):
                px=i+a+_h(i+a,j+b,k+c,s); py=j+b+_h(i+a,j+b,k+c,s+1); pz=k+c+_h(i+a,j+b,k+c,s+2)
                d=np.sqrt((px-x)**2+(py-y)**2+(pz-z)**2)
                if d<f1: f2=f1;f1=d;idn=_h(i+a,j+b,k+c,s+3);ox=x-px;oy=y-py;oz=z-pz
                elif d<f2: f2=d
    return f2-f1,idn,ox,oy,oz

# ---------------------------------------------------------- packing lines ---
def frames(P):
    """A pair of side directions that slides along the line without twisting."""
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12
    U=np.zeros_like(P); a=np.array([1.0,0.1,0]) if abs(T[0,2])>0.8 else np.array([0,0,1.0])
    u=a-T[0]*np.dot(a,T[0]); U[0]=u/np.linalg.norm(u)
    for i in range(1,len(P)):
        u=U[i-1]-T[i]*np.dot(U[i-1],T[i]); U[i]=u/np.linalg.norm(u)
    return T,U,np.cross(T,U)

def plate(r):
    """How wide one bark plate is on wood of this radius: 8 cm on the old trunk, a few mm on twigs."""
    return 0.080*(np.maximum(r,0.01)/0.56)**0.72

def pack(lines):
    """Put all lines in flat arrays that the fast code can read."""
    seg=[];bid=[];meta=[]
    for b,L in enumerate(lines):
        P,R=L['P'],L['R']; T,U,V=frames(P); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        m=plate(R); g=np.r_[0,np.cumsum(np.diff(s)*0.5*(1/m[1:]+1/m[:-1]))]          # length counted in bark plates
        for i in range(len(P)-1):
            seg.append(np.r_[P[i],P[i+1],R[i],R[i+1],s[i],s[i+1],U[i],U[i+1],g[i],g[i+1]]); bid.append(b)
        meta.append([L['k'],{'branch':0,'root':1,'vine':2}[L['kind']],R.max()])
    return np.array(seg),np.array(bid,np.int64),np.array(meta)

@nb.njit(cache=True)
def seg_d(px,py,pz,S):
    ax,ay,az=S[0],S[1],S[2]; bx,by,bz=S[3]-ax,S[4]-ay,S[5]-az
    t=((px-ax)*bx+(py-ay)*by+(pz-az)*bz)/(bx*bx+by*by+bz*bz+1e-12); t=min(1.0,max(0.0,t))
    dx=px-ax-t*bx; dy=py-ay-t*by; dz=pz-az-t*bz
    return np.sqrt(dx*dx+dy*dy+dz*dz)-(S[6]+(S[7]-S[6])*t),t

@nb.njit(cache=True)
def smin(a,b,k):
    h=max(k-abs(a-b),0.0)/k
    return min(a,b)-h*h*h*k/6.0

@nb.njit(cache=True)
def field(gx,gy,gz,n,h,S,B,M,cand):
    """Distance to the wood for every corner of one box."""
    F=np.empty((n,n,n),np.float32); nc=len(cand)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                x=(gx+i)*h;y=(gy+j)*h;z=(gz+k)*h; tot=9.0; q=0      # whole-number grid, so neighbouring boxes agree exactly
                while q<nc:
                    b=B[cand[q]]; best=9.0
                    while q<nc and B[cand[q]]==b:
                        d,_=seg_d(x,y,z,S[cand[q]])
                        if d<best: best=d
                        q+=1
                    if best<0.36: tot=best if tot>8.9 else smin(tot,best,M[b,0])     # far-off wood has no say
                F[i,j,k]=max(tot,-(z+BASE))          # sawn off flat just under the soil
    return F

def mesh_wood(lines,verbose=True):
    S,B,M=pack(lines); size=BLOCK*H; act={}
    lo=np.minimum(S[:,:3],S[:,3:6])-S[:,6:8].max(1)[:,None]-0.40; hi=np.maximum(S[:,:3],S[:,3:6])+S[:,6:8].max(1)[:,None]+0.40
    a=np.floor(lo/size).astype(int); b=np.floor(hi/size).astype(int)
    for i in range(len(S)):
        for x in range(a[i,0],b[i,0]+1):
            for y in range(a[i,1],b[i,1]+1):
                for z in range(a[i,2],b[i,2]+1): act.setdefault((x,y,z),[]).append(i)
    VV=[];FF=[];off=0
    for (x,y,z),c in act.items():
        o=np.array([x,y,z])*BLOCK; F=field(o[0],o[1],o[2],BLOCK+1,H,S,B,M,np.array(sorted(c)))
        if F.min()>=0 or F.max()<=0: continue
        v,f,_,_=measure.marching_cubes(F,0.0,allow_degenerate=True); VV.append((v.astype(float)+o)*H); FF.append(f+off); off+=len(v)
    V=np.vstack(VV);F=np.vstack(FF)
    # sew the boxes together: points on shared walls are the same point
    key=np.round(V/(H*1e-4)).astype(np.int64); _,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel()
    V=V[first];F=inv[F]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]
    F=F[:,::-1]
    if vol(V,F)<0: F=F[:,::-1]
    V,F=largest(V,F)
    if verbose:
        from meshtools import open_edges; print('wood raw',len(V),len(F),'holes',open_edges(F),flush=True)
    return V,F,(S,B,M)

def holes(F):
    e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); k=np.sort(e[:,0].astype(np.int64)*(F.max()+1)+e[:,1]); _,c=np.unique(k,return_counts=True); return int((c==1).sum())

def vol(V,F): a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; return np.einsum('ij,ij->',a,np.cross(b,c))/6

def largest(V,F):
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    n=len(V); g=coo_matrix((np.ones(len(F)*2),(np.r_[F[:,0],F[:,1]],np.r_[F[:,1],F[:,2]])),shape=(n,n)); c,l=connected_components(g,False)
    k=np.argmax(np.bincount(l)); keep=l==k; m=np.cumsum(keep)-1
    return V[keep],m[F[keep[F[:,0]]]]

def smooth(V,F,n=4,lam=0.5,mu=-0.53):
    """Taubin smoothing: takes off the stair-steps without shrinking the wood."""
    from scipy.sparse import coo_matrix
    e=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]; N=len(V); A=coo_matrix((np.ones(len(e)*2,np.float32),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(N,N)).tocsr()
    del e; A.data[:]=1; d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for i in range(n):
        for l in (lam,mu): V=V+l*(A@V/d[:,None]-V)
    return V

def normals(V,F):
    n=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.stack([np.bincount(F.ravel(),np.repeat(n[:,k],3),len(V)) for k in range(3)],1)
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-20)

def split_edges(V,F,mask):
    """Cut the triangles smaller where mask says so, without leaving gaps."""
    e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); u,inv=np.unique(e,axis=0,return_inverse=True); inv=inv.ravel()
    mk=mask[u[:,0]]&mask[u[:,1]]; idx=np.full(len(u),-1); idx[mk]=len(V)+np.arange(mk.sum()); V2=np.vstack([V,0.5*(V[u[mk,0]]+V[u[mk,1]])])
    m=idx[inv].reshape(3,-1).T; out=[F[(m<0).all(1)]]
    for r in range(3):
        a,b,c=F[:,r],F[:,(r+1)%3],F[:,(r+2)%3]; ab,bc,ca=m[:,r],m[:,(r+1)%3],m[:,(r+2)%3]
        q=(ab>=0)&(bc<0)&(ca<0); out+= [np.c_[a,ab,c][q],np.c_[ab,b,c][q]]
        q=(ab>=0)&(bc>=0)&(ca<0); out+=[np.c_[ab,b,bc][q],np.c_[a,ab,bc][q],np.c_[a,bc,c][q]]
    q=(m>=0).all(1); a,b,c=F[q].T; x,y,z=m[q].T; out+=[np.c_[a,x,z],np.c_[x,b,y],np.c_[z,y,c],np.c_[x,y,z]]
    return V2,np.vstack(out)

# ------------------------------------------------------------------- bark ---
@nb.njit(cache=True)
def bark_one(kind,s,u,v,r,seed):
    """How far the bark sticks out here. s = along the branch, u,v = across it."""
    th=0.22*s; c=np.cos(th); q=np.sin(th); u,v=u*c-v*q,u*q+v*c                  # the grain spirals slowly
    # long muscles of wood running along the limb
    g=1.0/max(r,0.03)
    mus=0.075+0.075*min(1.0,max(0.0,(r-0.25)/0.2))                               # an old trunk is lumpier than a limb
    d=r*mus*noise(s*g*0.16+seed,u*g*1.05,v*g*1.05,7)+r*(0.12 if r>0.3 else 0.36)*max(0.0,noise(s*g*0.42+3,u*g*0.8+seed,v*g*0.8,9)-0.12)+r*0.035*noise(s*g*0.5,u*g*2.1,v*g*2.1+seed,8)
    # small limbs: rings and wrinkles where the bark stretches
    if r<0.24 and kind!=2:
        a=min(1.0,(0.24-r)/0.12); x=noise(s*g*1.3,u*g*0.6,v*g*0.6,61); d+=a*r*0.055*(1-abs(x)*2.2)*noise(s*g*0.4,u*g,v*g,62)
    if kind==1: d+=r*0.10*(0.5-abs(noise(s*1.6,u*9,v*9,71)))                       # stringy roots
    if kind==2: d+=r*0.17*np.cos(2*np.arctan2(v,u)+s*9.0)+r*0.10*noise(s*22,u*40,v*40,81)   # vines are two twisted strands
    return d

@nb.njit(cache=True)
def bark(V,cid,start,cand,S,B,M):
    out=np.zeros(len(V)); rad=np.zeros(len(V))
    for i in range(len(V)):
        x,y,z=V[i]; b1=-1;b2=-1;d1=9.0;d2=9.0;i1=0;i2=0;t1=0.0;t2=0.0
        for q in range(start[cid[i]],start[cid[i]+1]):
            c=cand[q]; d,t=seg_d(x,y,z,S[c]); b=B[c]
            if b==b1:
                if d<d1: d1=d;i1=c;t1=t
            elif d<d1:
                d2=d1;b2=b1;i2=i1;t2=t1; d1=d;b1=b;i1=c;t1=t
            elif b==b2:
                if d<d2: d2=d;i2=c;t2=t
            elif d<d2: d2=d;b2=b;i2=c;t2=t
        tot=0.0;wt=0.0
        for m in range(2):
            b=b1 if m==0 else b2; c=i1 if m==0 else i2; t=t1 if m==0 else t2
            if b<0: continue
            L=S[c]; r=L[6]+(L[7]-L[6])*t; s=L[8]+(L[9]-L[8])*t
            w=1.0 if m==0 else max(0.0,1-(d2-d1)/(0.10*M[b,2]+0.015))
            if w<=0: continue
            ax=L[3]-L[0];ay=L[4]-L[1];az=L[5]-L[2];n=np.sqrt(ax*ax+ay*ay+az*az);ax/=n;ay/=n;az/=n
            ux=L[10]+(L[13]-L[10])*t;uy=L[11]+(L[14]-L[11])*t;uz=L[12]+(L[15]-L[12])*t; k=ux*ax+uy*ay+uz*az; ux-=k*ax;uy-=k*ay;uz-=k*az; n=np.sqrt(ux*ux+uy*uy+uz*uz)+1e-12; ux/=n;uy/=n;uz/=n
            vx=ay*uz-az*uy;vy=az*ux-ax*uz;vz=ax*uy-ay*ux
            px=x-(L[0]+(L[3]-L[0])*t);py=y-(L[1]+(L[4]-L[1])*t);pz=z-(L[2]+(L[5]-L[2])*t)
            tot+=w*bark_one(int(M[b,1]),s,px*ux+py*uy+pz*uz,px*vx+py*vy+pz*vz,r,float(b*13%101)); wt+=w
            if m==0: rad[i]=r
        out[i]=tot/max(wt,1e-9)
        # the "branch bark ridge": where two limbs press together the bark is
        # squeezed into a raised seam with folds either side of it
        if b2>=0 and M[b1,1]==0 and M[b2,1]==0:
            q=min(M[b1,2],M[b2,2]); g=(d2-d1)/(q+0.01); near=max(0.0,1-abs(d1)/(0.5*q+0.01))
            if g<1.1: out[i]+=q*near*(0.115*np.exp(-(g/0.10)**2)+0.050*np.cos(g*23)*np.exp(-(g/0.42)**2)*(0.6+0.4*noise(x*9,y*9,z*9,91)))
    return out,rad

@nb.njit(cache=True)
def _along(x,y,z,S,B,cand,a,e,b):
    best=9.0;ic=-1;tc=0.0
    for q in range(a,e):
        c=cand[q]
        if B[c]!=b: continue
        d,t=seg_d(x,y,z,S[c])
        if d<best: best=d;ic=c;tc=t
    L=S[ic];t=tc;r=L[6]+(L[7]-L[6])*t;s=L[8]+(L[9]-L[8])*t
    ax=L[3]-L[0];ay=L[4]-L[1];az=L[5]-L[2];n=np.sqrt(ax*ax+ay*ay+az*az);ax/=n;ay/=n;az/=n
    ux=L[10]+(L[13]-L[10])*t;uy=L[11]+(L[14]-L[11])*t;uz=L[12]+(L[15]-L[12])*t; k=ux*ax+uy*ay+uz*az; ux-=k*ax;uy-=k*ay;uz-=k*az; n=np.sqrt(ux*ux+uy*uy+uz*uz)+1e-12; ux/=n;uy/=n;uz/=n
    vx=ay*uz-az*uy;vy=az*ux-ax*uz;vz=ax*uy-ay*ux
    px=x-(L[0]+(L[3]-L[0])*t);py=y-(L[1]+(L[4]-L[1])*t);pz=z-(L[2]+(L[5]-L[2])*t)
    past=(px*ax+py*ay+pz*az)/(0.080*(max(r,0.01)/0.56)**0.72)          # beyond the end of the bone the pattern must carry on
    th=np.arctan2(px*vx+py*vy+pz*vz,px*ux+py*uy+pz*uz)+0.16*s
    return best,r,th,L[16]+(L[17]-L[16])*t+past

@nb.njit(cache=True)
def bark_coords(V,F,cid,start,cand,S,B,M):
    """For every triangle corner: where it sits on its limb (round it and along
    it, counted in bark plates), the same for the neighbouring limb, and how much
    of each to use. The bark recipe in the clay shader reads these."""
    n=len(F); qa=np.zeros((n,3,3),np.float32); qb=np.zeros((n,3,3),np.float32); wr=np.zeros((n,3,2),np.float32)
    for f in range(n):
        x=V[F[f]].copy(); c0=(x[0]+x[1]+x[2])/3; b1=-1;b2=-1;d1=9.0;d2=9.0;a=start[cid[f]];e=start[cid[f]+1]
        for q in range(a,e):
            d,_=seg_d(c0[0],c0[1],c0[2],S[cand[q]]); b=B[cand[q]]
            if b==b1: d1=min(d,d1)
            elif d<d1: d2=d1;b2=b1;d1=d;b1=b
            elif b==b2: d2=min(d,d2)
            elif d<d2: d2=d;b2=b
        if b2<0: b2=b1
        for k in range(3):
            da,ra,ta,ga=_along(x[k,0],x[k,1],x[k,2],S,B,cand,a,e,b1); db,rb,tb,gb=_along(x[k,0],x[k,1],x[k,2],S,B,cand,a,e,b2)
            m=0.080*(max(ra,0.01)/0.56)**0.72; qa[f,k,0]=ra/m*np.cos(ta)+b1*13.7; qa[f,k,1]=ra/m*np.sin(ta); qa[f,k,2]=ga
            m=0.080*(max(rb,0.01)/0.56)**0.72; qb[f,k,0]=rb/m*np.cos(tb)+b2*13.7; qb[f,k,1]=rb/m*np.sin(tb); qb[f,k,2]=gb
            wd=0.10*min(ra,rb)+0.004; w=0.5-0.5*(db-da)/wd; w=min(1.0,max(0.0,w)); wr[f,k,0]=w; wr[f,k,1]=(max(ra,0.085) if M[b1,1]==2 else ra)*(1-w)+(max(rb,0.085) if M[b2,1]==2 else rb)*w      # vines have rough old bark though they are thin
    return qa,qb,wr

def candidates(V,S,cell=0.5,pad=0.35):
    """For each small cube of space: which bones are close enough to matter."""
    k=np.floor(V/cell).astype(int); u,cid=np.unique(k,axis=0,return_inverse=True); cid=cid.ravel(); st=[0]; ca=[]
    lo=np.minimum(S[:,:3],S[:,3:6])-S[:,6:8].max(1)[:,None]-pad; hi=np.maximum(S[:,:3],S[:,3:6])+S[:,6:8].max(1)[:,None]+pad
    for c in u:
        q=np.nonzero((lo<(c+1)*cell).all(1)&(hi>c*cell).all(1))[0]; ca.append(q); st.append(st[-1]+len(q))
    return cid,np.array(st),np.concatenate(ca)

def scars(V,N,spots):
    """Healed wounds where a limb was lost: a thick rolled lip round a hollow."""
    d=np.zeros(len(V))
    for c,ax,r,squash,rng_s in spots:
        q=V-c; ax=ax/np.linalg.norm(ax); up=np.array([0,0,1.0])-ax*ax[2]; up/=np.linalg.norm(up); sd=np.cross(up,ax)
        a=q@sd; b=(q@up)*squash; near=np.abs(q@ax)<r*2.2
        th=np.arctan2(b,a); rr=np.sqrt(a*a+b*b)/r*(1+0.10*np.sin(2*th+rng_s)+0.07*np.sin(3*th+2*rng_s)+0.04*np.sin(7*th+rng_s))
        lip=np.exp(-((rr-0.88)/0.23)**2)*0.20*r*(1+0.35*np.sin(th*1+rng_s)); dip=-np.clip(1-rr/0.80,0,1)**0.6*0.34*r
        rings=0.018*r*np.sin(rr*26)*(rr<0.8); swell=0.12*r*np.exp(-(rr/1.7)**2)
        d+=(lip+dip+rings+swell)*near*(np.einsum('ij,j->i',N,ax)>0.15)
    return d

# ------------------------------------------------------------------ twigs ---
def twig(P,R,rng,sides):
    """A thin twig: uneven cross-section, swollen at each leaf node, closed ends."""
    T,U,W=frames(P); n=len(P); a=np.linspace(0,2*np.pi,sides,endpoint=False); ph=rng.uniform(0,6.28,3)
    s=np.arange(n); r=R*(1+0.13*np.sin(2.2*s+ph[0])*np.sin(0.9*s+ph[1]))
    prof=1+0.16*np.cos(2*a[None]+ph[2]+0.35*s[:,None])+rng.normal(0,0.05,(n,sides))
    V=(P[:,None]+(r[:,None]*prof)[...,None]*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*W[:,None])).reshape(-1,3)
    F=[]
    i=np.arange(n-1)[:,None]*sides; j=np.arange(sides)[None]; k=(j+1)%sides
    q=np.stack([i+j,i+k,i+sides+k,i+sides+j],-1).reshape(-1,4); F=[q[:,[0,1,2]],q[:,[0,2,3]]]
    c0=len(V); V=np.vstack([V,P[0]-T[0]*r[0]*0.3,P[-1]+T[-1]*r[-1]*1.6]); e=(n-1)*sides
    F.append(np.stack([np.full(sides,c0),k[0],j[0]],1)); F.append(np.stack([np.full(sides,c0+1),e+j[0],e+k[0]],1))
    return V,np.vstack(F)
