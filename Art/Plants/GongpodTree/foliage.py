"""
GONGPOD TREE, part 4 of 4: THE LEAVES
-------------------------------------
Each leaf is "twice divided" like the African oil bean's: one main stalk, 8 to 12
pairs of side feathers, each feather carrying little leaflets.
Leaves sit in a spiral round the twig ends (137.5 degrees apart, the golden
angle), hold their faces to the light, and sag under their own weight.

Two kinds, to stay inside the triangle budget:
  near leaves: every single leaflet is modelled, folded and tilted on its own
  far leaves:  each side feather is one folded, bent blade
Real leaves are 20-45 cm; ours are 45-85 cm so fewer can fill the crown.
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

def leaf(p,d,L,rng,near):
    """p = where it grows, d = which way it sets off, L = length."""
    m=7 if near else 3; t=np.linspace(0,1,m); side=unit(np.cross(d,[0,0,1.0])+1e-6)
    sag=rng.uniform(0.18,0.62)*(1+0.5*(d[2]<0)); bow=rng.normal(0,0.10)
    C=p+L*(t[:,None]*d+(bow*t**2)[:,None]*side)+L*np.stack([0*t,0*t,-sag*t**2.1],1)
    V,F=stalk(C,0.0062 if near else 0.0058,0.0022); VV=[V];FF=[F];off=len(V)
    T=unit(np.gradient(C,axis=0)); roll=rng.normal(0,0.30); n=int(rng.integers(8,12)) if near else int(rng.integers(8,12))
    s=0.13+0.87*((np.arange(n)+0.5)/n)**0.96
    P=np.stack([np.interp(s,t,C[:,k]) for k in range(3)],1); Q=unit(np.stack([np.interp(s,t,T[:,k]) for k in range(3)],1))
    S=unit(np.cross(Q,[0,0,1.0])+1e-6); N=np.cross(S,Q); S,N=S*np.cos(roll)+N*np.sin(roll),-S*np.sin(roll)+N*np.cos(roll)
    plen=L*0.38*np.clip(np.sin(np.pi*(0.20+0.68*s**0.9)),0.35,1)**0.8
    sick=rng.random()<0.12                                       # a few leaves are half stripped
    for sg in (-1,1):
        ang=np.radians(rng.normal(64,6,n)-16*s); lift=rng.normal(0.10,0.16,n)+0.22; dn=rng.uniform(0.25,0.75,n)*(1.3 if sick else 1)
        keep=rng.random(n)>(0.55 if sick else 0.055); l=plen*rng.uniform(0.82,1.10,n)*(1-0.45*(rng.random(n)<0.06))
        D=unit(Q*np.cos(ang)[:,None]+(sg*S)*np.sin(ang)[:,None]+N*lift[:,None])
        for i in np.nonzero(keep)[0]:
            X=unit(np.cross(D[i],N[i]))*sg; up=np.cross(X,D[i])*sg; up=up if up@N[i]>0 else -up
            g=np.array([0,0,-1.0])
            if near:
                k=int(rng.integers(8,12)); u=(np.arange(k)+0.45)/k; mid=P[i]+l[i]*(u[:,None]*D[i]+(dn[i]*0.45*u**2)[:,None]*g)
                sp=l[i]/k; w=l[i]*0.20*np.sin(np.pi*(0.24+0.62*u))**0.7*rng.uniform(0.85,1.1,k); q=np.array([[-0.38,0.02],[0.24,0.02],[0.62,1.0],[0.02,0.96]])
                for e in (-1,1):
                    fold=rng.normal(0.30,0.22,k); gone=rng.random(k)<0.03; al=q[:,0][None]*sp*1.12; ac=q[:,1][None]*w[:,None]
                    v=mid[:,None]+al[...,None]*D[i]+(ac*np.cos(fold)[:,None])[...,None]*(e*X)+(ac*np.sin(fold)[:,None])[...,None]*up+(ac**2/np.maximum(w,1e-6)[:,None]*rng.uniform(0.1,0.7,k)[:,None])[...,None]*g
                    v=v[~gone]; b=np.arange(len(v))[:,None]*4+off; VV.append(v.reshape(-1,3)); FF.append(np.vstack([b+[[0,1,2]],b+[[0,2,3]]]) if e*sg>0 else np.vstack([b+[[0,2,1]],b+[[0,3,2]]])); off+=len(v)*4
            else:
                w=l[i]*0.200*rng.uniform(0.85,1.15); c=0.36+rng.uniform(-.06,.06); fold=rng.uniform(0.15,0.55)
                v=np.array([P[i],P[i]+l[i]*(c*D[i]+dn[i]*0.10*g)+w*(X*np.cos(fold)+up*np.sin(fold)),P[i]+l[i]*(D[i]+dn[i]*0.45*g),P[i]+l[i]*((c+.05)*D[i]+dn[i]*0.10*g)+w*(-X*np.cos(fold)+up*np.sin(fold))])
                VV.append(v); FF.append(np.array([[0,1,2],[0,2,3]])+off if sg>0 else np.array([[0,2,1],[0,3,2]])+off); off+=4
    return np.vstack(VV),np.vstack(FF)

def sites(branches,rng,avoid,want):
    """Where leaves grow: the last stretch of every twig, more in good light."""
    out=[]
    for b in branches:
        P,R=b['P'],b['R']
        if len(P)<3: continue
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; end=s[-1]; ph=rng.uniform(0,6.28)
        reach=min(end*0.92,rng.uniform(0.35,1.05)); k=0; x=end-0.01
        while x>end-reach:
            q=np.array([np.interp(x,s,P[:,c]) for c in range(3)]); r=np.interp(x,s,R)
            if r<0.022: out.append((q,unit(q-np.array([np.interp(x-0.12,s,P[:,c]) for c in range(3)])),ph+k*GOLD,k,r))
            k+=1; x-=rng.uniform(0.07,0.15)*(1+0.10*k)
    P=np.array([o[0] for o in out]); ok=np.ones(len(P),bool)
    for a,b,rad in avoid:                                         # keep the hanging gongpods clear
        ab=b-a; t=np.clip(((P-a)@ab)/(ab@ab),0,1); ok&=np.linalg.norm(P-a-t[:,None]*ab,axis=1)>rad
    # light: outer and upper leaves live, shaded inner ones mostly fell off
    light=np.hypot(P[:,0]-1,P[:,1])/9+np.clip((P[:,2]-5)/11,0,1)*0.9; k=np.array([o[3] for o in out])
    score=light*0.55-0.07*k+rng.normal(0,0.30,len(P)); score[~ok]=-99
    idx=np.argsort(-score)[:min(want,int(ok.sum()))]; return [out[i] for i in idx]

def grow_leaves(branches,rng,avoid,want,n_near,near_score):
    S=sites(branches,rng,avoid,want); P=np.array([s[0] for s in S]); rank=np.argsort(near_score(P)); near=np.zeros(len(S),bool); near[rank[:n_near]]=True
    VV=[];FF=[];off=0;nt=[0,0]
    for i,(p,ax,ph,k,r) in enumerate(S):
        u=unit(np.cross(ax,[0.2,0.1,1.0])); w=np.cross(ax,u); out=np.array([p[0],p[1],0]); out=out/(np.linalg.norm(out)+1e-6)
        d=np.cos(ph)*u+np.sin(ph)*w+ax*rng.uniform(0.35,0.9)+np.array([0,0,rng.uniform(0.1,0.6)])+0.25*out; d=unit(d)
        L=rng.uniform(0.48,0.84)*(0.72 if k==0 and rng.random()<0.5 else 1.0)          # the newest leaf is often still small
        v,f=leaf(p-d*r*0.3,d,L,rng,near[i]); VV.append(v); FF.append(f+off); off+=len(v); nt[int(near[i])]+=len(f)
    return np.vstack(VV),np.vstack(FF),len(S),nt,P[near]
