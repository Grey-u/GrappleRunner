"""
============================================================================
 GONGPOD TREE  -  stage 2, clay form
============================================================================
WHAT IT IS
  A grasslands tree for the Bamum stretch of Grapple Runner, about 17 m tall.
  It carries 10 pairs of dry, hollow seed pods. Each pair hangs from one arched
  woody stem, and that arch is what the player's grapple hooks on to.

REAL THINGS IT COPIES
  - African oil bean tree (Pentaclethra macrophylla): low spreading crown,
    flaking bark, low thick buttress roots, twice-divided leaves, woody pods.
  - Bottle gourd: a dry fruit with a hollow, ringing inside.
  - Cameroon double gong: two flattened iron bells on one curved handle.

THE ONE IDEA
  The pods ARE a double gong. The raised seam of the pod is the flange of the
  bell, the open end is the mouth, and a loose bean on its stalk is the
  clapper. Wind clangs the pairs together and shakes the seeds out.

HOW TO RUN IT   (needs Python with bpy, numpy, scipy, scikit-image, numba)
      python3 sculpt.py            build everything, save it, print the numbers
      python3 sculpt.py wood       rebuild only the wood   (also: pods, leaves)
  Results go to /tmp/plants/GongpodTree/build/*.npz. Pictures: render.py.

FILES     skeleton.py -> wood.py -> pods.py -> foliage.py -> (this file joins them)
          barkclay.py = fine bark and pod fibre, render.py = pictures, board.py = photo board
UNITS     metres, z is up, ground is z = 0
============================================================================
"""
import sys, os, time, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import skeleton, wood as W
OUT='/tmp/plants/GongpodTree/build/'; os.makedirs(OUT,exist_ok=True)

# ---- the triangle budget (whole tree must stay under about 350,000) --------
TRI_WOOD=84000; TRI_PAIR=6200; N_PAIRS=10; N_LEAVES=2760; N_NEAR=32; N_MID=130
SEED=11; WEIGHT=4.0

def hang_points(S,rng):
    """Choose where the gongpods hang: under strong limbs, well spread out,
    with free air below so a player can swing through."""
    P=S['P']; r=S['r']; trunk=set(S['chains']['trunk']); C=[]
    for i in range(len(P)):
        if i in trunk or not 0.038<r[i]<0.19: continue
        h=np.hypot(P[i,0],P[i,1])
        if not 2.6<h<9.8 or not 4.5<P[i,2]<9.2: continue
        near=np.hypot(P[:,0]-P[i,0],P[:,1]-P[i,1])<0.62; low=(P[:,2]<P[i,2]-0.35)&near
        if low.any(): continue                                   # another branch is in the way below
        C.append(i)
    C=np.array(C); rng.shuffle(C); C=sorted(C,key=lambda i:P[i,2]+rng.normal(0,1.2)); got=[]
    for gap in (3.0,2.6,2.2,1.8,1.4,1.1):
        for i in C:
            if len(got)==N_PAIRS: break
            if all(np.linalg.norm(P[i,:2]-P[j,:2])>gap for j in got): got.append(i)
    return got

def layout():
    S=skeleton.build(SEED); rng=np.random.default_rng(SEED+5); L=[]; twigs=[]
    for b in S['branches']:
        P,R=b['P'],b['R']; m=int((R>=W.THIN).sum()) if b['parent']>=0 else len(R)
        if m>=3:
            Q,q=P[:m].copy(),R[:m].copy()
            if b['parent']>=0:                                   # the collar: thicker where it leaves its parent
                pr=S['branches'][b['parent']]; j=np.argmin(np.linalg.norm(pr['P']-Q[0],axis=1)); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
                q*=1+0.42*np.exp(-np.maximum(0,s-0.8*pr['R'][j])/(1.6*q[0]+0.02))
            L.append(dict(P=Q,R=q,kind='branch',k=min(0.34,0.75*q.max()+0.03)))
        a=max(0,m-2) if m>=3 else 0
        if len(P)-a>=2:
            Q=P[a:].copy(); q=np.minimum(R[a:],W.THIN*1.05).copy()
            if m<3: q=np.maximum(q*0.95,0.006); q[0]*=1.7; q[1:2]*=1.12
            twigs.append((Q,q))
    # broken limb stubs: old dead wood snapped off short
    for b in S['branches']:
        P,R=b['P'],b['R']
        if R[0]<0.10 or b['parent']<0 and False: continue
        for _ in range(2):
            i=rng.integers(int(len(P)*0.25),int(len(P)*0.85)+1); i=min(i,len(P)-2)
            if P[i,2]<2.2 or R[i]<0.06: continue
            T=P[i+1]-P[i-1]; T/=np.linalg.norm(T); d=rng.normal(0,1,3)+[0,0,0.5]; d-=T*(d@T); d=d/np.linalg.norm(d)+0.5*T; d/=np.linalg.norm(d); ln=R[i]+rng.uniform(0.10,0.42); rr=R[i]*rng.uniform(0.30,0.48)+0.012
            t=np.linspace(0,1,7)[:,None]; Q=P[i]+d*ln*t+rng.normal(0,0.012,(7,3))*t; L.append(dict(P=Q,R=rr*np.linspace(1.25,0.72,7),kind='branch',k=rr*0.9+0.02))
    for q in S['roots']: L.append(dict(P=q['P'],R=q['R'],kind='root',k=0.30 if not q.get('sub') else 0.09))
    # hanging vines
    hang=[]
    for n,i in enumerate(hang_points(S,rng)):
        p=S['P'][i]; q=S['P'][S['par'][i]]; T=(p-q)/np.linalg.norm(p-q); drop=np.clip(rng.uniform(1.0,2.3),0.8,p[2]-3.7); r0=S['r'][i]
        m=int(drop/0.09)+6; t=np.linspace(0,1,m); a,b,c=rng.uniform(0,6.28,3); sway=0.05+0.05*drop
        X=p[0]+T[0]*0.12*np.exp(-t*7)*-1+sway*(np.sin(2.4*t*drop+a)-np.sin(a))*t**0.7*0.6; Y=p[1]+T[1]*0.12*np.exp(-t*7)*-1+sway*(np.sin(2.1*t*drop+b)-np.sin(b))*t**0.7*0.6; Z=p[2]-r0*0.4-(drop)*t
        Q=np.c_[X,Y,Z]; tail=np.linspace(0,1,m)[:,None]; Q[-5:,0]=Q[-5,0]+(Q[-4,0]-Q[-5,0])*np.array([0,.8,1.2,1.3,1.3]); Q[-5:,1]=Q[-5,1]+(Q[-4,1]-Q[-5,1])*np.array([0,.8,1.2,1.3,1.3])
        R=0.0335+0.028*np.exp(-t*drop/0.10)+0.003*np.sin(9*t*drop+c)+0.0095*np.exp(-((1-t)*drop/0.085)**2); L.append(dict(P=Q,R=R,kind='vine',k=0.075))
        hang.append(np.r_[Q[-1]-[0,0,0.030],rng.uniform(0,2*np.pi),p])
    return S,L,twigs,np.array(hang)

def shape_wood(S,L):
    """The hungry half of the job. It runs in a helper process that gives its memory back."""
    t=time.time(); V,F,(Sg,B,Mt)=W.mesh_wood(L,False); V=W.smooth(V,F,3); print('mesh',time.time()-t,'holes',W.holes(F),flush=True)
    cid,st,ca=W.candidates(V,Sg)
    d,rad=W.bark(V,cid,st,ca,Sg,B,Mt); N=W.normals(V,F)
    tr=S['branches'][0]['P']; at=lambda z:np.array([np.interp(z,tr[:14*2,2],tr[:14*2,k]) for k in range(3)])
    spots=[(at(1.75)+0.55*np.array([-.45,-.89,0.0]),np.array([-.45,-.89,0.05]),0.20,0.72,1.0),(at(2.55)+0.52*np.array([.80,-.60,0]),np.array([.80,-.60,.1]),0.15,0.80,2.2),(at(1.2)+0.6*np.array([.2,.98,0]),np.array([.2,.98,0]),0.24,0.65,4.0)]
    d+=W.scars(V,N,spots)
    d*=np.clip((V[:,2]+0.055)/0.05,0,1)                          # no bark under the soil, nobody sees it
    V=V+N*d[:,None]; print('bark',len(V),len(F),time.time()-t,flush=True)
    V=W.smooth(V,F,1,0.35,-0.36); return V,F,W.normals(V,F).astype(np.float32),rad,Sg,B,Mt

def build_wood():
    t=time.time(); S,L,twigs,hang=layout()
    import multiprocessing as mp
    with mp.get_context('spawn').Pool(1) as pool: V,F,hN,rad,Sg,B,Mt=pool.apply(shape_wood,(S,L))
    import meshtools as M
    twV=[];twF=[];o=0; rng=np.random.default_rng(3)
    for Q,q in twigs:
        n=len(Q); k=max(2,int(np.ceil(np.linalg.norm(np.diff(Q,axis=0),axis=1).sum()/0.60))+1); s=np.linspace(0,n-1,k) if n>2 else np.arange(n); P2=np.stack([np.interp(s,np.arange(n),Q[:,c]) for c in range(3)],1); r2=np.interp(s,np.arange(n),q)
        v,f=W.twig(P2,r2,rng,5 if q[0]>0.016 else 3); twV.append(v);twF.append(f+o);o+=len(v)
    twV=np.vstack(twV);twF=np.vstack(twF); print('twigs',len(twF),flush=True)
    limb=np.clip(np.maximum(np.clip((V[:,2]-3.0)/1.2,0,1)*np.interp(rad,[0.05,0.12,0.25],[1,0.7,0.5]),0.55*np.clip((0.16-V[:,2])/0.12,0,1)+0.45*(V[:,2]<-0.015)),0.1,1)                          # 1 = limbs may be thinned hard, 0 = keep the trunk bark
    hV=V
    V,F=M.decimate(V,F,TRI_WOOD-len(twF),weight=limb,factor=WEIGHT); V,F=M.close_holes(V,F); print('thin',len(F),'by height',np.histogram(V[F[:,0],2],[-.3,-.02,.2,1,2,3.6,5,20])[0],M.open_edges(F),time.time()-t,flush=True)
    cid,st,ca=W.candidates(V[F].mean(1),Sg,pad=0.38); qa,qb,wr=W.bark_coords(V,F,cid,st,ca,Sg,B,Mt)
    np.savez(OUT+'wood.npz',qa=qa,qb=qb,wr=wr,V=V,F=F,N=M.borrow_normals(V,F,hV,hN),tV=twV,tF=twF,hang=hang)

def build_pods(which=None):
    import meshtools as M, pods
    for i in which or range(N_PAIRS):
        t=time.time(); hV,hF,info=pods.make_pair(200+i*7); V,F=M.decimate(hV,hF,TRI_PAIR); V,F=M.close_holes(V,F); np.savez(OUT+'pair%02d.npz'%i,qa=pods.grain_coords(V,F,info),V=V,F=F,N=M.borrow_normals(V,F,hV,W.normals(hV,hF))); print('pair',i,len(F),M.open_edges(F),round(time.time()-t),flush=True)

def build_leaves():
    import foliage
    S,L,twigs,hang=layout(); rng=np.random.default_rng(SEED+9)
    avoid=[(h[:3]+[0,0,0.55],h[:3]-[0,0,0.75],1.02) for h in hang]+[(h[4:7]-[0,0,0.5],h[:3],0.55) for h in hang]
    front=lambda P: np.linalg.norm((P-np.array([3.9,-3.0,4.6]))*[0.8,1,1.1],axis=1)     # full-detail leaves go round the low limb with the most hook points
    V,F,n,nt,near=foliage.grow_leaves(S['branches'],rng,avoid,N_LEAVES,N_NEAR,N_MID,front); np.savez(OUT+'leaves.npz',V=V,F=F,near=near); print('leaves',n,'tris far/middle/near',nt,len(F))

def load():
    """Everything placed in the tree: {name: (points, triangles, and sometimes surface directions)}"""
    w=np.load(OUT+'wood.npz'); o={'wood':(w['V'],w['F'],w['N'],dict(qa=w['qa'],qb=w['qb'],wr=w['wr'])),'twigs':(w['tV'],w['tF'])}
    for i,h in enumerate(w['hang']):
        p=np.load(OUT+'pair%02d.npz'%i); a=h[3]; c,s=np.cos(a),np.sin(a); R=np.array([[c,s,0],[-s,c,0],[0,0,1]]); o['pair%02d'%i]=(p['V']@R+h[:3],p['F'],p['N']@R,dict(qa=p['qa']))
    l=np.load(OUT+'leaves.npz'); o['leaves']=(l['V'],l['F']); return o

if __name__=='__main__':
    what=sys.argv[1:] or ['wood','pods','leaves']
    if 'wood' in what: build_wood()
    if 'pods' in what: build_pods([int(a) for a in what if a.isdigit()])        # e.g. 'pods 3 7' redoes only those two
    if 'leaves' in what: build_leaves()
    import meshtools as M; o=load(); tot=0; hard=0
    for k,(V,F,*_) in o.items():
        tot+=len(F); e=M.open_edges(F); hard+=0 if k=='leaves' else e[0]; print('%-8s %7d verts %7d tris  open edges %d'%(k,len(V),len(F),e[0]))
    A=np.vstack([v[0] for v in o.values()]); print('TOTAL tris',tot,'verts',len(A),'open edges on wood+pods',hard,'height %.2f'%A[:,2].max(),'width %.1f x %.1f'%tuple(np.ptp(A[:,:2],axis=0)))
