"""
GONGPOD (fantasy version), part 2: THE BODY
-------------------------------------------
One grown solid: five root legs, a hollow ribbed throat, five trunk-like arches.

We never glue shapes together. For every point in space we ask "how far to the
nearest flesh?" and blend the answers softly, so a leg swells out of the barrel
like a shoulder and a toe swells out of a foot. Then we hollow the throat and
cut the long slits through its wall, and push skin folds in where joints bend.
"""
import numpy as np, numba as nb
from skimage import measure
import wood as W, pose as Q
from wood import noise, seg_d, smin

H=0.055; BLOCK=32; WALL=0.34
# slits in the throat wall: (direction in degrees, width, lowest and highest point along the body)
SLITS=np.array([(250,.62,.36,.74),(266,1.10,.20,.80),(282,1.30,.30,.92),(297,1.02,.16,.84),(311,.66,.40,.90),(345,.55,.40,.72),(8,.5,.42,.70),(48,.7,.36,.78),
                (80,.7,.34,.80),(122,.7,.36,.78),(150,.75,.33,.82),(197,.75,.35,.80),(219,.72,.40,.86)])

def barrel_line(p):
    t=np.linspace(0,1,15); r=np.interp(t,[0,.10,.28,.50,.72,.88,1],[1.35,1.75,2.18,2.42,2.28,1.85,1.30])
    r=r*(1+.10*(1-p['stand'])*np.sin(np.pi*t)); return dict(P=Q.barrel_axis(p,t),R=r,kind=3,k=.5)

def lines(p):
    L=[barrel_line(p)]+Q.leg_bones(p)+Q.arch_bones(p)
    # vocal cord: a fluted column of flesh standing in the middle of the throat
    t=np.linspace(.03,.97,9); c=Q.barrel_axis(p,t)+np.stack([.16*np.sin(7*t),.14*np.cos(6*t),0*t],1); L.append(dict(P=c,R=.30+.16*np.cos(np.pi*(t-.5)*2)**2*0+.22*np.abs(2*t-1)**2,kind=4,k=.35))
    return L

@nb.njit(cache=True)
def slit_gap(x,y,z,ax,SL,op,fl):
    """Signed distance to the nearest slit (minus = inside the opening)."""
    z0=ax[0,2]; z1=ax[-1,2]; t=(z-z0)/(z1-z0)
    if t<.1 or t>1: return 9.0
    q=t*(len(ax)-1); i=min(int(q),len(ax)-2); f=q-i; cx=ax[i,0]*(1-f)+ax[i+1,0]*f; cy=ax[i,1]*(1-f)+ax[i+1,1]*f
    dx=x-cx;dy=y-cy;r=np.sqrt(dx*dx+dy*dy); th=np.arctan2(dy,dx); best=9.0
    for k in range(len(SL)):
        a=SL[k,0]*np.pi/180+.05*np.sin(5*t+k*1.7); u=(t-SL[k,2])/(SL[k,3]-SL[k,2])
        if u<-.15 or u>1.15: continue
        d=th-a; d=d-2*np.pi*np.round(d/(2*np.pi)); env=np.sin(np.pi*min(1.0,max(0.0,u)))**.55
        half=(SL[k,1]*(.030+.225*op)+.17*fl*SL[k,1])*env*(1+.16*np.sin(9*u+k*2.3)) - .05*(1-env)
        best=min(best,abs(d)*r-half)
    return best

@nb.njit(cache=True)
def field(gx,gy,gz,n,h,S,B,M,cand,ax,SL,op,fl,z0):
    F=np.empty((n,n,n),np.float32); nc=len(cand)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                x=(gx+i)*h;y=(gy+j)*h;z=(gz+k)*h; tot=9.0; bar=9.0; core=9.0; q=0
                while q<nc:
                    b=B[cand[q]]; best=9.0
                    while q<nc and B[cand[q]]==b:
                        d,_=seg_d(x,y,z,S[cand[q]])
                        if d<best: best=d
                        q+=1
                    if M[b,1]==3:
                        # ribs: the wall is made of swollen upright staves
                        t=(z-ax[0,2])/(ax[-1,2]-ax[0,2]); th=np.arctan2(y-ax[7,1],x-ax[7,0]); env=max(0.0,np.sin(np.pi*min(1.0,max(0.0,t))))
                        best-=.42*fl*env*env                                    # the note pushes the ribs out
                        bar=best; sg=slit_gap(x,y,z,ax,SL,op,fl)
                        best-=env*(.075*np.cos(17*th+1.5*np.sin(3*t)+.6*np.sin(2*th))+.05*np.cos(9*th+2))
                        if sg<1: best-=.17*np.exp(-((sg-.17)/.15)**2)*env*(sg<.95)                # rolled lips beside each slit
                        tot=best
                    elif M[b,1]==4: core=best
                    elif best<1.3*M[b,0]: tot=best if tot>8.9 else smin(tot,best,M[b,0])
                    elif best<tot: tot=best
                if bar<3:
                    cav=bar+WALL
                    # inside wall: soft upright folds
                    if cav<.5 and cav>-.8:
                        th=np.arctan2(y-ax[7,1],x-ax[7,0]); cav+=.07*np.cos(23*th+2*np.sin(z*1.3))+.05*np.sin(z*3.1+2*np.sin(3*th))
                    tot=-smin(-tot,cav,.16)
                    sg=slit_gap(x,y,z,ax,SL,op,fl)
                    if sg<1:
                        cut=max(sg,bar-.75); cut=max(cut,-bar-1.1); tot=-smin(-tot,cut,.11)
                    if core<2: tot=smin(tot,core+.05*np.cos(5*np.arctan2(y-ax[7,1],x-ax[7,0])+z*1.7),.35) if bar+WALL<.1 else tot
                F[i,j,k]=max(tot,-(z+z0))
    return F

@nb.njit(cache=True)
def folds(V,N,cid,st,ca,S,B,M,J,jr,stand):
    """Big skin folds: rings down the trunk-like arches, stacked creases at knees and ankles."""
    out=np.zeros(len(V)); skin=np.zeros(len(V)); ring=np.zeros(len(V))
    for i in range(len(V)):
        x,y,z=V[i]; d1=9.0; b1=-1;i1=0;t1=0.0; db=9.0
        for q in range(st[cid[i]],st[cid[i]+1]):
            d,t=seg_d(x,y,z,S[ca[q]]); b=B[ca[q]]
            if M[b,1]==3: db=min(db,d)
            elif d<d1 and M[b,1]!=4: d1=d;b1=b;i1=ca[q];t1=t
        w=1/(1+np.exp((d1-db)/.10)) if db<8 else 1.0; skin[i]=w
        if b1<0: continue
        L=S[i1]; r=L[6]+(L[7]-L[6])*t1; s=L[8]+(L[9]-L[8])*t1; kind=M[b1,1]; o=0.0
        nz=noise(x*1.1,y*1.1,z*1.1,5)
        if kind==2:
            ln=M[b1,2]; u=s/ln; on=min(1.0,max(0.0,(u-.12)/.25)); ph=s/(.30*r+.10)+.9*noise(x*1.6,y*1.6,z*1.6,7); v=abs(np.sin(np.pi*ph)); o=on*r*.105*(min(1.0,v*1.7)-.75)*(.75+.5*nz)
            o+=r*.10*noise(x*.7,y*.7,z*.7,9)+(1-on)*r*.09*np.cos(7*np.arctan2(y,x)+s)
        elif kind==0:
            near=0.0
            for q in range(len(J)): near=max(near,np.exp(-((x-J[q,0])**2+(y-J[q,1])**2+(z-J[q,2])**2)/(jr[q]**2)))
            ph=s/(.23)+1.6*noise(x*.9,y*.9,z*.5,11)+.5*noise(x*2.5,y*2.5,z*2.5,12); v=abs(np.sin(np.pi*ph)); amp=.085*near*(1.35-.35*stand)+.016
            o=amp*(min(1.0,v*1.6)-.7)
            # hanging pleats of loose skin on the thigh
            o+=.055*(1-near)*noise(x*.8,y*.8,z*.35,13)+.03*noise(x*2.2,y*2.2,z*.8,14)
        else:
            v=abs(np.sin(np.pi*(s/(.26)+.6*noise(x*2,y*2,z*2,15)))); o=r*.12*(min(1.0,v*1.5)-.7)
        out[i]=o*w+(1-w)*(.05*noise(x*1.3,y*1.3,z*.35,16)+.03*noise(x*4,y*4,z*.7,17)); ring[i]=kind
    return out,skin,ring

def sculpt(p,verbose=True):
    L=lines(p); kinds=[l['kind'] for l in L]; S,B,M=W.pack([{**l,'kind':'branch'} for l in L]); M=np.array(M,float); M[:,1]=kinds
    M[:,2]=[np.linalg.norm(np.diff(l['P'],axis=0),axis=1).sum() for l in L]
    ax=L[0]['P'].astype(float); SL=SLITS.copy(); z0=.30; size=BLOCK*H; act={}
    K=M[B,0]; K=np.where(M[B,1]==3,1.9,1.35*K+.35); lo=np.minimum(S[:,:3],S[:,3:6])-(S[:,6:8].max(1)+K)[:,None]; hi=np.maximum(S[:,:3],S[:,3:6])+(S[:,6:8].max(1)+K)[:,None]
    a=np.floor(lo/size).astype(int); b=np.floor(hi/size).astype(int)
    for i in range(len(S)):
        for x in range(a[i,0],b[i,0]+1):
            for y in range(a[i,1],b[i,1]+1):
                for z in range(max(a[i,2],-1),b[i,2]+1): act.setdefault((x,y,z),[]).append(i)
    VV=[];FF=[];off=0
    for (x,y,z),c in act.items():
        o=np.array([x,y,z])*BLOCK; F=field(o[0],o[1],o[2],BLOCK+1,H,S,B,M,np.array(sorted(c)),ax,SL,float(p['slit']),float(p['flare']),z0)
        if F.min()>=0 or F.max()<=0: continue
        v,f,_,_=measure.marching_cubes(F,0.0); VV.append((v.astype(float)+o)*H); FF.append(f+off); off+=len(v)
    V=np.vstack(VV);F=np.vstack(FF); key=np.round(V/(H*1e-4)).astype(np.int64); _,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel()
    V=V[first];F=inv[F];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]; F=F[:,::-1] if W.vol(V,F)<0 else F
    V,F=W.largest(V,F); V=W.smooth(V,F,3); N=W.normals(V,F)
    J=np.array([j for l in L if 'joint' in l for j in l['joint']]); jr=np.array([1.25,.95]*(len(J)//2))
    cid,st,ca=W.candidates(V,S,pad=.9); d,skin,ring=folds(V,N,cid,st,ca,S,B,M,J,jr,float(p['stand']))
    # inside or outside? inside the hollow the wall is flesh
    bar=np.full(len(V),9.); s0=S[B==0]
    for q in s0:
        e=q[3:6]-q[:3]; t=np.clip((V-q[:3])@e/(e@e),0,1); bar=np.minimum(bar,np.linalg.norm(V-q[:3]-t[:,None]*e,axis=1)-(q[6]+(q[7]-q[6])*t))
    c=np.stack([np.interp(V[:,2],ax[:,2],ax[:,k]) for k in range(2)],1)-V[:,:2]; face=(c*N[:,:2]).sum(1)/(np.linalg.norm(c,axis=1)+1e-6)
    inner=np.clip((-bar-.42*p['flare']*0-.13)/.14,0,1)*(V[:,2]>ax[0,2]-1.2)
    V=V+N*(d*(1-inner))[:,None]; V[:,2]=np.maximum(V[:,2],-z0)
    if verbose: print('body',len(V),len(F),'holes',W.holes(F),'z',V[:,2].min().round(2),V[:,2].max().round(2),flush=True)
    return V,F,dict(inner=inner,skin=skin,ring=ring),(S,B,M)
