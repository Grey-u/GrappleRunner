"""
GONGPOD TREE, part 4 of 4: THE LEAVES
-------------------------------------
Each leaf is "twice divided" like the African oil bean's: one main stalk, about
ten pairs of side feathers, each feather carrying little leaflets.
They sit in rosettes at the twig ends, turned 137.5 degrees from one to the next
(the golden angle), lie flat towards the light like stacked umbrellas, and arch
over under their own weight. That layering is what makes the shade.

Three kinds, to stay inside the triangle budget:
  near  : every leaflet is modelled, folded and tilted on its own
  middle: each side feather is a folded, bent strip with a cut, toothed edge
  far   : each side feather is one folded blade
Real leaves are 20-45 cm; ours are 65-115 cm so that fewer can fill the crown.
"""
import numpy as np
GOLD=np.radians(137.5)

def unit(v): return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)

def stalk(P,r0,r1):
    n=len(P); T=unit(np.gradient(P,axis=0)); U=unit(np.cross(T,[0.13,0.21,1.0])); W=np.cross(T,U); r=np.linspace(r0,r1,n); r[0]*=1.7   # swollen joint (pulvinus)
    a=np.array([0.3,2.4,4.5]); V=(P[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*U[:,None]+np.sin(a)[None,:,None]*W[:,None])).reshape(-1,3); F=[]
    for i in range(n-1):
        for j in range(3):
            k=(j+1)%3; F+=[(3*i+j,3*i+k,3*i+3+k),(3*i+j,3*i+3+k,3*i+3+j)]
    e=3*(n-1); F+=[(0,2,1),(e,e+1,e+2)]; return V,np.array(F)

def leaf(p,d,L,rng,kind):
    """p = where it grows, d = which way it sets off, L = length, kind = 0 far, 1 middle, 2 near."""
    m=(3,4,8)[kind]; t=np.linspace(0,1,m); side=unit(np.cross(d,[0,0,1.0])+1e-6)
    sag=rng.uniform(0.22,0.60)*(1+0.4*(d[2]<0)); bow=rng.normal(0,0.10)
    C=p+L*(t[:,None]*d+(bow*t**2)[:,None]*side)+L*np.stack([0*t,0*t,-sag*t**2.0],1)
    V,F=stalk(C,0.0085,0.0028); VV=[V];FF=[F];off=len(V)
    T=unit(np.gradient(C,axis=0)); roll=rng.normal(0,0.22); n=int(rng.integers(9,13))
    s=0.12+0.88*((np.arange(n)+0.6)/n)**0.96
    P=np.stack([np.interp(s,t,C[:,k]) for k in range(3)],1); Q=unit(np.stack([np.interp(s,t,T[:,k]) for k in range(3)],1))
    S=unit(np.cross(Q,[0,0,1.0])+1e-6); N=np.cross(S,Q); S,N=S*np.cos(roll)+N*np.sin(roll),-S*np.sin(roll)+N*np.cos(roll)
    plen=L*0.37*np.clip(np.sin(np.pi*(0.24+0.62*s**0.9)),0.35,1)**0.8; g=np.array([0,0,-1.0])
    sick=rng.random()<0.07                                       # a few leaves are half stripped
    for sg in (-1,1):
        ang=np.radians(rng.normal(66,5,n)-20*s); lift=rng.normal(0.10,0.12,n)+0.16; dn=rng.uniform(0.25,0.80,n)*(1.3 if sick else 1)
        keep=rng.random(n)>(0.5 if sick else 0.04); l=plen*rng.uniform(0.84,1.10,n)*(1-0.45*(rng.random(n)<0.05))
        D=unit(Q*np.cos(ang)[:,None]+(sg*S)*np.sin(ang)[:,None]+N*lift[:,None])
        for i in np.nonzero(keep)[0]:
            X=unit(np.cross(D[i],N[i]))*sg; up=np.cross(X,D[i]); up=up if up@N[i]>0 else -up; f=(lambda T3:T3) if sg>0 else (lambda T3:T3[:,::-1])
            if kind==2:
                k=int(rng.integers(9,13)); u=(np.arange(k)+0.45)/k; mid=P[i]+l[i]*(u[:,None]*D[i]+(dn[i]*0.45*u**2)[:,None]*g)
                sp=l[i]/k; w=l[i]*0.17*np.sin(np.pi*(0.24+0.62*u))**0.6*rng.uniform(0.85,1.1,k); q=np.array([[-0.40,0.02],[0.26,0.02],[0.62,0.98],[0.0,1.0]])
                for e in (-1,1):
                    fold=rng.normal(0.25,0.18,k); gone=rng.random(k)<0.03; al=q[:,0][None]*sp*1.12; ac=q[:,1][None]*w[:,None]
                    v=mid[:,None]+al[...,None]*D[i]+(ac*np.cos(fold)[:,None])[...,None]*(e*X)+(ac*np.sin(fold)[:,None])[...,None]*up+(ac**2/np.maximum(w,1e-6)[:,None]*rng.uniform(0.1,0.6,k)[:,None])[...,None]*g
                    v=v[~gone]; b=np.arange(len(v))[:,None]*4+off; VV.append(v.reshape(-1,3)); FF.append(np.vstack([b+[[0,1,2]],b+[[0,2,3]]]) if e*sg>0 else np.vstack([b+[[0,2,1]],b+[[0,3,2]]])); off+=len(v)*4
                continue
            fold=rng.uniform(0.10,0.42); w=l[i]*rng.uniform(0.165,0.205); sx=X*np.cos(fold)+up*np.sin(fold); dx=-X*np.cos(fold)+up*np.sin(fold)
            mid=lambda u,_i=i: P[_i]+l[_i]*(u*D[_i]+dn[_i]*0.45*u*u*g)
            if kind==1:
                k=4; ce=[mid(j/k) for j in range(k+1)]; tip=[]                    # toothed strip: midline points, then teeth
                for q in (sx,dx): tip+=[mid((j+0.92+rng.uniform(-.08,.08))/k)+q*w*(0.80,1.05,1.0,0.62)[j]*rng.uniform(0.85,1.12) for j in range(k)]+[mid((j+0.30)/k)+q*w*(0.62,0.92,0.92,0.60)[j] for j in range(k)]
                v=np.array(ce+tip); tri=[]
                for j in range(k):
                    a,b=j,j+1; t1,h1=k+1+j,2*k+1+j; t2,h2=3*k+1+j,4*k+1+j; tri+=[(a,h1,b),(h1,t1,b),(a,b,h2),(h2,b,t2)]
                VV.append(v); FF.append(f(np.array(tri))+off); off+=len(v)
            else:
                c=0.34+rng.uniform(-.06,.06); v=np.array([P[i],mid(c)+w*sx,mid(1.0),mid(c+.06)+w*dx]); VV.append(v); FF.append(f(np.array([[0,1,2],[0,2,3]]))+off); off+=4
    return np.vstack(VV),np.vstack(FF)

def sites(branches,rng,avoid,want):
    """Where leaves grow: a rosette at each twig end, thinning out behind it."""
    out=[]
    for b in branches:
        P,R=b['P'],b['R']
        if len(P)<3: continue
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; end=s[-1]; ph=rng.uniform(0,6.28); k=0; x=end-0.01
        while x>max(end-3.2,end*0.06) and k<18:
            q=np.array([np.interp(x,s,P[:,c]) for c in range(3)]); r=np.interp(x,s,R)
            if r<0.03: out.append((q,unit(q-np.array([np.interp(x-0.12,s,P[:,c]) for c in range(3)])),ph+k*GOLD,k,r))
            k+=1; x-=rng.uniform(0.03,0.06) if k<3 else rng.uniform(0.13,0.28)
    P=np.array([o[0] for o in out]); ok=np.ones(len(P),bool)
    for a,b,rad in avoid:                                         # keep the hanging gongpods clear
        ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); ok&=np.linalg.norm(P-a-t[:,None]*ab,axis=1)>rad
    light=np.hypot(P[:,0]-1,P[:,1])/9+np.clip((P[:,2]-5)/11,0,1)*0.9; k=np.array([o[3] for o in out])
    # a spot that is already crowded is shaded, so it keeps fewer leaves
    from scipy.spatial import cKDTree
    crowd=cKDTree(P).query_ball_point(P,0.55,return_length=True); score=light*0.42-0.026*k-0.022*crowd+rng.normal(0,0.16,len(P)); score[~ok]=-99
    idx=np.argsort(-score)[:min(want,int(ok.sum()))]; return [out[i] for i in idx]

def grow_leaves(branches,rng,avoid,want,n_near,n_mid,near_score):
    S=sites(branches,rng,avoid,want); P=np.array([s[0] for s in S]); rank=np.argsort(near_score(P)); kind=np.zeros(len(S),int); kind[rank[:n_near+n_mid]]=1; kind[rank[:n_near]]=2
    VV=[];FF=[];off=0;nt=[0,0,0];cut=0
    for i,(p,ax,ph,k,r) in enumerate(S):
        u=unit(np.cross(ax,[0.2,0.1,1.0])); w=np.cross(ax,u); out=np.array([p[0]-0.5,p[1],0]); out=out/(np.linalg.norm(out)+1e-6)
        d=np.cos(ph)*u+np.sin(ph)*w+ax*rng.uniform(0.35,0.8)+0.35*out; d[2]=0.35*d[2]+rng.uniform(0.12,0.52); d=unit(d)      # spread level, so the crown builds in layers
        L=rng.uniform(0.68,1.15)*(0.70 if k==0 and rng.random()<0.5 else 1.0)          # the newest leaf is often still small
        v,f=leaf(p-d*r*0.3,d,L,rng,kind[i])
        if any(np.min(np.linalg.norm(v-a-np.clip(((v-a)@(b-a))/((b-a)@(b-a)),0,1)[:,None]*(b-a),axis=1))<c for a,b,_,c in [(*q,q[2]*0.62) for q in avoid] if np.linalg.norm(p-a)<4): cut+=1; continue
        VV.append(v); FF.append(f+off); off+=len(v); nt[kind[i]]+=len(f)
    V=np.vstack(VV);F=np.vstack(FF); area=np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1).sum()/2; print('leaf area m2 %.0f, dropped near pods %d'%(area,cut))
    return V,F,len(VV),nt,P[kind==2]
