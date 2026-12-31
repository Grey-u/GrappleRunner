# cave_grid.py - turns each cave model into a 3D grid that says "how far is the nearest rock from here?" (31 Dec 2026)
# Tools/cave_model.py flies through these grids. Plus = open air, minus = inside rock.
# It needs /tmp/mesh_<cave>.npz first: the corner points (v) and triangles (f) read out of Art/Caves/v3/SM_GR_Cave_<cave>.fbx with Blender.
import numpy as np
from scipy import ndimage
for n in ["SBend","Fork","Cavern","Arch","Twist"]:
    z=np.load("/tmp/mesh_%s.npz"%n); v=z["v"]; f=z["f"]; P=np.vstack([v,v[f].mean(1)]); lo=v.min(0)-25; hi=v.max(0)+25; st=.4
    sh=np.ceil((hi-lo)/st).astype(int); S=np.zeros(sh,bool); i=((P-lo)/st).astype(int); S[i[:,0],i[:,1],i[:,2]]=True
    lab,_=ndimage.label(~S); air=lab==lab[0,0,0]; D=np.where(air,ndimage.distance_transform_edt(air)*st-.2,-ndimage.distance_transform_edt(~air)*st+.2).astype(np.float32)
    np.savez("/tmp/cave_grid_%s.npz"%n,D=D,lo=lo+st/2,st=st); print(n,D.shape,"air",air.mean().round(3),flush=True)
