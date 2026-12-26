"""
GONGPOD TREE, part 1 of 4: THE SKELETON
---------------------------------------
This file decides where every limb, twig, root and hanging vine goes.
It makes no solid shape yet, only centre lines ("bones") with a thickness.

How it copies a real tree:
  * the big limbs were traced from a side photo of a real tree of the same
    family (African locust bean, Benin), so they kink and droop like real ones
  * the small branches then GROW: we scatter points of "light" in the crown and
    every branch end reaches for the light nearest to it, a method called
    "space colonisation". Crowded twigs starve, so gaps appear by themselves.
  * thickness follows Leonardo da Vinci's rule: the wood below a fork has as
    much cross-section as all the branches above the fork put together.
"""
import numpy as np
from scipy.spatial import cKDTree

SEED = 11

def smooth_path(P, n=3):
    """Round the corners of a line a little, keeping both ends where they are."""
    P = np.asarray(P, float)
    for _ in range(n):
        Q = P.copy()
        Q[1:-1] = 0.25*P[:-2] + 0.5*P[1:-1] + 0.25*P[2:]
        P = Q
    return P

def resample(P, step):
    """Put points along a line at an even spacing."""
    P = np.asarray(P, float)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    n = max(2, int(np.ceil(s[-1]/step))+1)
    t = np.linspace(0, s[-1], n)
    return np.stack([np.interp(t, s, P[:, k]) for k in range(P.shape[1])], 1)

# ---- limbs traced from the photo ------------------------------------------
# x = right, y = away from the viewer, z = up, in metres.
TRUNK = [(0,0,-0.5),(0.0,0,0.0),(-0.13,0.03,0.8),(-0.17,0.06,1.6),(-0.03,0.07,2.4),(0.04,0.02,3.1),(0.0,0.0,3.6)]
# each limb: (which limb it grows from, how far along that limb 0..1, its points)
LIMBS = {
 'leader': ('trunk',1.0,[(-0.35,0.12,4.5),(-0.62,0.35,5.6),(-1.25,0.55,6.9),(-1.45,0.45,8.3),(-1.85,0.75,9.7),(-2.35,0.7,11.2),(-2.25,0.95,12.6),(-2.6,1.0,14.0),(-2.45,1.1,15.4)]),
 'right':  ('trunk',0.86,[(0.85,-0.35,3.75),(1.75,-0.8,4.35),(3.0,-1.05,4.75),(4.3,-1.6,5.25),(5.7,-1.85,5.3),(7.1,-2.3,5.65),(8.6,-2.3,5.6),(9.8,-2.6,5.95)]),
 'rightup':('trunk',0.97,[(0.65,0.35,4.5),(1.0,0.8,5.6),(1.9,1.2,6.9),(2.4,1.25,8.2),(3.4,1.7,9.3),(4.1,1.6,10.6),(4.9,2.0,11.9)]),
 'left':   ('leader',0.05,[(-1.0,-0.35,4.9),(-1.9,-0.7,5.6),(-2.7,-1.25,6.5),(-3.9,-1.4,7.2),(-4.7,-2.0,8.2),(-6.0,-2.2,8.8),(-7.2,-2.7,9.1)]),
 'droop':  ('left',0.10,[(-1.9,0.0,5.35),(-2.9,0.5,5.75),(-4.0,0.7,5.65),(-5.1,1.3,5.0),(-6.2,1.5,4.7),(-7.3,2.0,3.9)]),
 'front':  ('trunk',0.93,[(0.35,-0.95,4.2),(0.35,-1.9,5.0),(0.9,-3.0,5.7),(0.7,-4.2,6.6),(1.2,-5.4,7.0),(1.0,-6.6,7.7)]),
 'back':   ('rightup',0.12,[(0.55,1.4,5.2),(0.15,2.6,6.1),(-0.35,3.8,6.6),(-0.3,5.1,7.5),(-0.9,6.4,7.9)]),
 'mid':    ('rightup',0.42,[(3.1,0.7,8.1),(4.3,0.35,8.6),(5.5,0.5,9.4),(6.8,-0.2,9.7),(7.9,-0.1,10.4)]),
 'fork2':  ('leader',0.42,[(-0.6,-0.2,8.9),(0.1,-0.9,10.0),(0.2,-1.1,11.3),(1.0,-1.6,12.5),(1.1,-1.5,13.7)]),
 'lback':  ('leader',0.30,[(-2.3,1.4,7.6),(-3.3,2.3,8.2),(-4.0,3.4,9.2),(-5.1,3.9,9.7)]),
 'rfront': ('right',0.40,[(3.9,-2.6,5.6),(4.6,-3.7,6.4),(5.6,-4.4,6.7),(6.3,-5.4,7.4)]),
 'rback':  ('mid',0.35,[(4.7,1.7,9.0),(5.6,2.9,9.3),(6.1,4.0,10.0)]),
}

def scaffold(rng):
    pos=[]; par=[]
    def add(p,q): pos.append(np.array(p,float)); par.append(q); return len(pos)-1
    chains={}
    tr=resample(smooth_path(resample(TRUNK,0.2),3),0.16)
    ids=[]; prev=-1
    for p in tr: prev=add(p,prev); ids.append(prev)
    chains['trunk']=ids
    for name,(src,frac,pts) in LIMBS.items():
        sid=chains[src]; k=sid[min(len(sid)-1,int(round(frac*(len(sid)-1))))]
        P=resample(np.vstack([pos[k],pts]),0.45)
        # a real limb changes direction each time it once lost its tip: small kinks
        kink=rng.normal(0,1,P.shape)*np.linspace(0.0,1,len(P))[:,None]*0.10
        P=resample(smooth_path(resample(P+kink,0.16),2),0.18)
        ids=[]; prev=k
        for p in P[1:]: prev=add(p,prev); ids.append(prev)
        chains[name]=ids
    return pos,par,chains

def light_points(rng,limb_pts):
    """Light arrives in clumps in the outer shell of a lopsided dome."""
    C=[]
    while len(C)<150:
        a=rng.uniform(0,2*np.pi); u=rng.uniform(-0.30,1.0)      # u: height in dome
        rr=np.sqrt(max(0,1-max(u,0)**2.2))
        shell=rng.uniform(0.55,1.0)**0.6
        # the crown reaches further to the right (east), like the photographed tree
        rx=9.7+1.0*np.cos(a); ry=7.6+0.7*np.sin(a*2+1)
        lump=1+0.13*np.sin(3*a+1.0)+0.09*np.sin(5*a+4)
        x=0.3+rx*lump*rr*shell*np.cos(a); y=0.1+ry*lump*rr*shell*np.sin(a)
        z=6.3+u*9.9*(1+0.08*np.sin(2*a+2.3)) if u>0 else 6.3+u*6.5*(rr*shell)**2
        if z<3.6: continue
        p=np.array([x,y,z])
        if C and np.min(np.linalg.norm(np.array(C)-p,axis=1))<1.15: continue
        C.append(p)
    pts=[]
    for c in C:
        n=rng.integers(10,26)
        pts.append(c+rng.normal(0,1,(n,3))*np.array([0.72,0.72,0.42]))
    return np.vstack(pts)

def grow(pos,par,chains,rng):
    """Space colonisation: each light point pulls the nearest branch end."""
    light=light_points(rng,None)
    step=0.17; reach=3.6; kill=0.42
    trunk=set(chains['trunk'])
    grown_from=len(pos); nchild=np.bincount([p for p in par if p>=0],minlength=len(pos)).tolist()
    buds=[]                                  # places where a side branch already started
    for it in range(170):
        P=np.array(pos); tree=cKDTree(P)
        d,i=tree.query(light)
        keep=d>kill; light=light[keep]; d=d[keep]; i=i[keep]
        if len(light)==0: break
        ok=(d<reach+0.02*it); pull={}
        for L,n in zip(light[ok],i[ok]):
            if n in trunk: continue
            v=L-pos[n]; pull.setdefault(n,[]).append(v/np.linalg.norm(v))
        if not pull: break
        new=0
        for n,vs in pull.items():
            if nchild[n]>=3: continue
            v=np.mean(vs,0); q=par[n]; fwd=pos[n]-pos[q]; fwd/=np.linalg.norm(fwd)+1e-9
            # keep some of the old heading (wood is stiff), add wander, and lean up to the light
            tip=nchild[n]==0
            v=v/(np.linalg.norm(v)+1e-9)
            if tip: v=v*0.55+fwd*0.70
            else:
                # one side branch shades the next: keep them apart along the limb
                gap=0.62 if n<grown_from else 0.40
                if buds and np.min(np.linalg.norm(np.array(buds)-pos[n],axis=1))<gap*rng.uniform(0.8,1.5): continue
                # and they leave at 45-65 degrees, never square like a comb
                v=v-fwd*np.dot(v,fwd); v/=np.linalg.norm(v)+1e-9
                ang=np.radians(rng.uniform(42,68)); v=v*np.sin(ang)+fwd*np.cos(ang); buds.append(pos[n].copy())
            out=np.array([pos[n][0],pos[n][1],0.0]); out/=np.linalg.norm(out)+1e-6   # away from the shade in the middle
            v=v+rng.normal(0,0.24,3)+np.array([0,0,0.10])+0.22*out; v/=np.linalg.norm(v)
            p=pos[n]+v*step
            if np.min(np.linalg.norm(P[tree.query_ball_point(p,0.16)]-p,axis=1),initial=9)<0.075: continue
            pos.append(p); par.append(n); nchild[n]+=1; nchild.append(0); new+=1
        if new==0: break
    return pos,par

def thickness(pos,par,trunk_r=0.56,tip=0.0085):
    """Da Vinci's rule, from the tips down. 'shed' stands for twigs the tree
    dropped years ago: their wood is still there in the thickness."""
    n=len(pos); kids=[[] for _ in range(n)]
    for i,p in enumerate(par):
        if p>=0: kids[p].append(i)
    lo,hi=0.0,60.0
    k_t=6; e=1.80        # 2.0 is the textbook rule; 1.8 gives the slimmer outer limbs seen in the photos
    for _ in range(30):
        shed=(lo+hi)/2; A=np.zeros(n)
        order=np.arange(n)[::-1]          # children always come after parents
        for i in order:
            A[i]=max(A[i],0)+tip**e*(1.0 if not kids[i] else shed)
            if par[i]>=0: A[par[i]]+=A[i]
        if A[k_t]**(1/e)>trunk_r: hi=shed
        else: lo=shed
    return A**(1/e),kids

def to_branches(pos,par,r,kids):
    """Cut the net into separate branches: at each fork the thickest child is
    'the same branch carrying on', the others are new branches."""
    P=np.array(pos); out=[]; stack=[(0,-1,-1)]
    while stack:
        start,parent_branch,parent_node=stack.pop()
        chain=[start]; i=start
        bid=len(out); out.append(None)
        while kids[i]:
            ks=sorted(kids[i],key=lambda k:-r[k])
            for k in ks[1:]: stack.append((k,bid,i))
            i=ks[0]; chain.append(i)
        if parent_node>=0: chain=[parent_node]+chain
        out[bid]=dict(nodes=chain,parent=parent_branch)
    return P,out

def polish(P,r,branches,rng):
    """Give every branch its final smooth, slightly wandering line + thickness."""
    res=[]
    for b in branches:
        idx=b['nodes']; Q=P[idx].copy(); R=r[idx].copy()
        if b['parent']>=0 and len(R)>1: R[0]=R[1]
        if len(Q)>4:
            for _ in range(2): Q[1:-1]=0.25*Q[:-2]+0.5*Q[1:-1]+0.25*Q[2:]
            for _ in range(6): R[1:-1]=0.25*R[:-2]+0.5*R[1:-1]+0.25*R[2:]
        res.append(dict(P=Q,R=R,parent=b['parent'],kind='branch',nodes=idx))
    return res

def straighten(P,r,branches,limit=0.045,much=0.62):
    """Young wood reaches straight for the light. Take the curl out of the thin
    ends; whatever grows on them moves along with them."""
    P=P.copy(); shift=np.zeros_like(P)
    for b in branches:
        idx=np.array(b['nodes']); own=idx[1:] if b['parent']>=0 else idx
        P[own]+=shift[idx[0]] if b['parent']>=0 else 0; before=P.copy()[idx]
        thin=np.nonzero(r[idx]<limit)[0]
        if len(thin)>3:
            a=max(thin[0],0); Q=P[idx[a:]]; n=len(Q); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
            far=Q[-1]-Q[0]; go=Q[min(n-1,3)]-Q[0]; d=far/(np.linalg.norm(far)+1e-9)*0.75+go/(np.linalg.norm(go)+1e-9)*0.45; d/=np.linalg.norm(d); reach=max(np.linalg.norm(far),0.72*s[-1])
            line=Q[0]+d*(s/s[-1]*reach)[:,None]; w=much*np.clip(np.arange(n)/4,0,1)[:,None]; P[idx[a:]]=Q*(1-w)+line*w
        shift[own]=P[own]-before[1:] if b['parent']>=0 else P[own]-before
        if b['parent']>=0: shift[own]+=shift[idx[0]]
    return P

def droop(pos,par,r,rng):
    """Gravity: thin outer wood sags. Work from the trunk out so a sag carries on."""
    P=np.array(pos); off=np.zeros(len(P))
    for i,p in enumerate(par):
        if p<0: continue
        d=P[i]-P[p]; h=np.hypot(d[0],d[1])
        off[i]=off[p]+h*0.055*np.clip(0.035/max(r[i],0.012),0,1.7)
    P[:,2]-=off
    return P

def zigzag(P,par,kids,r,rng):
    """Wherever a side branch leaves, the main one bends the other way. This is
    what gives old savanna trees their crooked, elbowed limbs."""
    Q=P.copy()
    for i,k in enumerate(kids):
        if par[i]<0 or r[i]>0.30: continue
        Q[i]+=rng.normal(0,0.010,3)
        if len(k)>1:
            k=sorted(k,key=lambda j:-r[j]); f=P[i]-P[par[i]]; f/=np.linalg.norm(f)+1e-9; v=P[k[1]]-P[i]; v=v-f*(v@f); v/=np.linalg.norm(v)+1e-9
            Q[i]-=v*min(0.085,0.055+0.35*r[i])
    return Q

def roots(rng):
    """Low rounded buttress roots. They are uneven on purpose: a few big ones on
    the windy side do the holding, small ones fill in between. Each leaves the
    trunk as a ridge, wanders, forks, dives under the soil and may surface again."""
    out=[]
    #        angle, size, length, height on trunk
    plan=[(0.25,0.80,2.3,0.75),(0.95,0.52,1.5,0.45),(1.75,0.95,2.9,1.00),(2.45,0.60,1.7,0.55),(3.05,1.22,3.5,1.30),(3.95,0.95,2.6,0.80),(4.42,0.60,1.8,0.50),(4.98,1.12,2.9,1.05),(5.62,0.72,2.2,0.62)]
    for k,(a,big,L,z0) in enumerate(plan):
        L*=1.30; m=40; s=np.linspace(0,1,m); rr=0.24+L*s**1.10
        turn=np.cumsum(rng.normal(0,0.20,m)); turn=smooth_path(np.c_[turn,turn],4)[:,0]*np.clip(s*3,0,1)
        p=np.array([0.24*np.cos(a),0.24*np.sin(a)]); prev=rr[0]; Q=[]
        r0=0.150*big+0.045; R=r0*(1-s)**0.55*(1-0.35*s)+0.022; R*=1+0.13*np.sin(11*s+k*2.1)*s+0.08*np.sin(23*s+k)
        wave=0.045*np.sin(8.5*s+k*1.9)+0.028*np.sin(17*s+k*3.1)                 # up and down through the soil
        for t,q,w,rh,wv in zip(s,rr,turn,R,wave):
            p=p+(q-prev)*np.array([np.cos(a+w),np.sin(a+w)]); prev=q
            Q.append([p[0],p[1],z0*np.exp(-(max(q-0.34,0)/(0.30+0.16*big))**1.05)-0.48*rh+wv*np.clip((t-0.12)*4,0,1)-0.11*t**3-0.02])
        Q=np.array(Q); out.append(dict(P=Q,R=R,parent=0,kind='root')); me=len(out)-1
        for _ in range(1+(big>0.7)+(big>1.0)):                                  # side roots
            j=int(rng.integers(8,24)); side=rng.choice([-1,1]); m2=18; d=Q[j+1,:2]-Q[j-1,:2]; h=np.arctan2(d[1],d[0])+side*rng.uniform(0.35,0.85)
            t=np.linspace(0,1,m2); LL=rng.uniform(0.7,1.7)*(0.6+0.5*big); w=np.cumsum(rng.normal(0,0.17,m2))-side*0.4*t
            xy=Q[j,:2]+np.cumsum(np.stack([np.cos(h+w),np.sin(h+w)],1)*LL/m2,0)-np.array([np.cos(h),np.sin(h)])*LL/m2
            r2=R[j]*rng.uniform(0.5,0.75)*(1-t)**0.6+0.014
            out.append(dict(P=np.c_[xy,np.linspace(Q[j,2],-0.02,m2)-0.10*t**2.5-0.25*r2+0.025*np.sin(9*t+k)*t],R=r2,parent=me,kind='root',sub=True))
    return out

def build(seed=SEED):
    rng=np.random.default_rng(seed)
    pos,par,chains=scaffold(rng)
    pos,par=grow(pos,par,chains,rng)
    r,kids=thickness(pos,par)
    P=zigzag(droop(pos,par,r,rng),par,kids,r,rng)
    P2,br=to_branches(P,par,r,kids); P=P2=straighten(P2,r,br)
    B=polish(P2,r,br,rng)
    z=B[0]['P'][:,2]; B[0]['R']=B[0]['R']*(1+0.30*np.exp(-np.maximum(z+0.05,0)/0.38)*(z<3))     # the trunk spreads where it meets the ground
    tips=sum(1 for b in B)
    return dict(P=P,par=np.array(par),r=r,kids=kids,branches=B,roots=roots(rng),chains=chains)

if __name__=='__main__':
    import cv2,sys
    S=build(); P=S['P']; r=S['r']
    print('nodes',len(P),'branches',len(S['branches']),'top',P[:,2].max(),'x',P[:,0].min(),P[:,0].max(),'y',P[:,1].min(),P[:,1].max(),'r@1.3',np.interp(1.3,P[S['chains']['trunk'],2],r[S['chains']['trunk']]))
    ims=[]
    for ax in (0,1):
        im=np.full((900,1050,3),235,np.uint8); f=lambda p:(int(525+p[ax]*46),int(860-p[2]*46))
        for i,p in enumerate(S['par']):
            if p>=0: cv2.line(im,f(P[i]),f(P[p]),(60,60,60),max(1,int(r[i]*92)),cv2.LINE_AA)
        for q in S['roots']:
            for a,b,rr in zip(q['P'][:-1],q['P'][1:],q['R']): cv2.line(im,f(a),f(b),(40,60,120),max(1,int(rr*92)),cv2.LINE_AA)
        ims.append(im)
    cv2.imwrite('/tmp/plants/GongpodTree/skel.png',np.hstack(ims))
