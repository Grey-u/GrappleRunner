"""
============================================================================
 GONGPOD TREE (fantasy version)
============================================================================
WHAT IT IS   A 20 m organism that is half tree, half forest elephant. It stands on
             five root legs. Its hollow ribbed trunk is a throat. Five arched limbs
             carry pairs of gong pods, from 1.5 m to 5 m long.
WHAT IT DOES Hit a pod with a grapple hook: its bean tongue swings, the throat ribs
             flare, and a ring of sound blows out of the pods and throws you on.
COPIES       African oil bean tree (pods, fronds, flaking bark, buttress roots),
             African forest elephant (legs, kneeling, skin folds, trunk rings),
             Cameroon double gong (two flat bells on one bent handle).
HOW TO RUN   python3 build.py awake        sculpts one pose and saves it
             poses: awake asleep hit1 hit2 hit3 (see POSES below)
             python3 scene.py hero         takes a picture (see scene.py)
FILES        pose.py (numbers -> bones), body.py, gongs.py, mane.py (shapes),
             skinpaint.py (colour), scene.py (light, camera, ring), board.py
             wood.py, foliage.py, meshtools.py = my own helpers from version 1
============================================================================
"""
import sys,os,time,resource; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pose as Q
OUT='/tmp/plants/GongpodTree2/build/'
POSES=dict(awake=Q.AWAKE,asleep=Q.ASLEEP,
           hit1={**Q.AWAKE,'hit':.55,'flare':.45,'gust':.12},
           hit2={**Q.AWAKE,'hit':1.0,'flare':1.0,'gust':.55},
           hit3={**Q.AWAKE,'hit':.80,'flare':.55,'gust':1.0})
TRI_BODY=150000; TRI_PAIR=15000
def build(name,only=False):
    import body,gongs,mane,wood as W,meshtools as M
    from scipy.spatial import cKDTree
    p=POSES[name]; t=time.time(); tot=0
    if not only:                                               # 'pods' on the command line redoes just the gong pods
     hV,hF,a,(S,B,Mt)=body.sculpt(p); hN=W.normals(hV,hF); V,F=M.decimate(hV,hF,TRI_BODY); V,F=M.close_holes(V,F); near=cKDTree(hV).query(V)[1]; N=M.borrow_normals(V,F,hV,hN)
     cid,st,ca=W.candidates(V[F].mean(1),S,pad=.95); qa,qb,wr=W.bark_coords(V,F,cid,st,ca,S,B,Mt); o={'body':[V,F,N,qa,qb,wr]+[a[k][near] for k in('inner','skin','ring')]}; print('body',len(F),M.open_edges(F),round(time.time()-t),flush=True)
     d=dict(V=V.astype(np.float32),F=F.astype(np.int32),N=N,qa=qa,qb=qb,wr=wr,**{k:a[k][near].astype(np.float32) for k in('inner','skin','ring')}); np.savez(OUT+name+'_body.npz',**d); del hV,hF,hN
     tot=len(F)
    for i in range(5):
        v,f,a,q,L=gongs.make_pair(p,i); n=W.normals(v,f); v2,f2=M.decimate(v,f,TRI_PAIR); v2,f2=M.close_holes(v2,f2); T=cKDTree(v); near=T.query(v2)[1]; c=cKDTree(v[f].mean(1)).query(v2[f2].mean(1))[1]
        # carry the grain coordinates over: move each corner by how far it sits from the original corner
        o_,sd,fr,dn,_=Q.pair_frame(p,i); B3=np.stack([sd,fr,dn]); off=(v2[f2]-v[f[c]])@B3.T/L; q2=q[c]+off*[1,0,1]
        np.savez(OUT+name+'_pair%d.npz'%i,V=v2.astype(np.float32),F=f2.astype(np.int32),N=M.borrow_normals(v2,f2,v,n),qa=q2.astype(np.float32),L=L,**{k:a[k][near].astype(np.float32) for k in a}); tot+=len(f2); print('pair',i,len(f2),M.open_edges(f2),flush=True)
    if only: return print(name,'pods redone',round(time.time()-t))
    v,f,t_=mane.grow(p); np.savez(OUT+name+'_mane.npz',V=v.astype(np.float32),F=f.astype(np.int32),tint=t_.astype(np.float32)); tot+=len(f)
    print(name,'TOTAL',tot,'mane',len(f),'height',round(float(max(V[:,2].max(),v[:,2].max())),2),'width',np.ptp(v[:,0]).round(1),'s',round(time.time()-t),'MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)
if __name__=='__main__':
    for n in [a for a in sys.argv[1:] if a!='pods'] or POSES: build(n,'pods' in sys.argv)
