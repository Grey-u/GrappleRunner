"""Small helpers that talk to Blender: thin a mesh, count holes, draw pictures."""
import bpy, numpy as np, math
from mathutils import Vector

def to_mesh(name,V,F):
    me=bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,np.float32).ravel())
    me.loops.add(len(F)*3); me.loops.foreach_set('vertex_index',np.asarray(F,np.int32).ravel()); me.polygons.add(len(F))
    me.polygons.foreach_set('loop_start',np.arange(0,len(F)*3,3,dtype=np.int32)); me.update(calc_edges=True); return me

def from_mesh(me):
    me.calc_loop_triangles(); V=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',V); F=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',F)
    return V.reshape(-1,3).astype(float),F.reshape(-1,3).astype(np.int64)

def decimate(V,F,target,weight=None,factor=1.0):
    """Thin a mesh down to about `target` triangles, keeping the shape."""
    me=to_mesh('tmp',V,F); ob=bpy.data.objects.new('tmp',me); bpy.context.scene.collection.objects.link(ob)
    m=ob.modifiers.new('d','DECIMATE'); m.ratio=min(1.0,target/len(F)); m.use_collapse_triangulate=True
    if weight is not None:
        g=ob.vertex_groups.new(name='w')
        for lv in np.unique(np.round(weight,1)): g.add(np.nonzero(np.round(weight,1)==lv)[0].tolist(),float(lv),'REPLACE')
        m.vertex_group='w'; m.vertex_group_factor=factor
    dg=bpy.context.evaluated_depsgraph_get(); e=ob.evaluated_get(dg); out=from_mesh(e.to_mesh()); e.to_mesh_clear()
    bpy.data.objects.remove(ob); bpy.data.meshes.remove(me); return out

def borrow_normals(V,F,hV,hN):
    """Copy the surface direction from the full sculpt onto the thinned mesh, so
    light still catches the small cracks (a normal game-art step)."""
    from scipy.spatial import cKDTree
    import wood; n=wood.normals(V,F); h=hN[cKDTree(hV).query(V)[1]]; bad=(n*h).sum(1)<0.6; h[bad]=n[bad]; h=0.65*h+0.35*n; h/=np.linalg.norm(h,axis=1)[:,None]; return h.astype(np.float32)

def close_holes(V,F):
    """If thinning left a pinhole anywhere, stitch it shut."""
    if open_edges(F)[0]==0: return V,F
    import bmesh
    b=bmesh.new(); me=to_mesh('h',V,F); b.from_mesh(me); e=[x for x in b.edges if len(x.link_faces)==1]; bmesh.ops.holes_fill(b,edges=e,sides=0)
    bmesh.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>3]); b.to_mesh(me); b.free(); return from_mesh(me)

def open_edges(F):
    e=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); _,c=np.unique(e,axis=0,return_counts=True); return int((c==1).sum()),int((c>2).sum())

def clay(name,col,rough=0.75):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; return m

def stage(ground=True,mound=None,sun=3.2,sky=0.55,bg=(0.42,0.43,0.45),sun_rot=(52,8,-38)):
    sc=bpy.context.scene; w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*bg,1); w.node_tree.nodes['Background'].inputs[1].default_value=sky
    s=bpy.data.lights.new('sun','SUN'); s.energy=sun; s.angle=0.06; o=bpy.data.objects.new('sun',s); o.rotation_euler=[math.radians(a) for a in sun_rot]; sc.collection.objects.link(o)
    if ground:
        n=260; g=np.linspace(-1,1,n); g=np.sign(g)*np.abs(g)**2.6*70; X,Y=np.meshgrid(g,g,indexing='ij')
        Z=0.02*np.sin(X*1.7+1)*np.sin(Y*1.3)+0.012*np.sin(X*4.1)*np.sin(Y*3.7+2)-0.015
        if mound is not None:                                   # soil heaps up a little against the roots (picture only, not part of the tree)
            from scipy.spatial import cKDTree
            d=cKDTree(mound[:,:2]).query(np.c_[X.ravel(),Y.ravel()])[0].reshape(X.shape); Z+=0.055*np.exp(-(d/0.16)**1.3)
        i=np.arange((n-1)*n).reshape(n-1,n)[:,:-1].ravel(); F=np.r_[np.c_[i,i+n,i+n+1],np.c_[i,i+n+1,i+1]]
        ob=bpy.data.objects.new('ground',to_mesh('ground',np.stack([X,Y,Z],-1).reshape(-1,3),F)); ob.data.materials.append(clay('floor',(0.30,0.30,0.31))); sc.collection.objects.link(ob); ob.data.polygons.foreach_set('use_smooth',np.ones(len(F),bool))

def add(name,V,F,mat,N=None,extra=None,point=None):
    me=to_mesh(name,V,F); me.materials.append(mat); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); ob=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(ob)
    if extra:                                                   # bark-space coordinates, stored per triangle corner
        for k,v in extra.items():
            v=np.asarray(v,np.float32).reshape(-1,v.shape[-1]); v=np.c_[v,np.zeros((len(v),3-v.shape[1]),np.float32)] if v.shape[1]<3 else v
            me.attributes.new(k,'FLOAT_VECTOR','CORNER').data.foreach_set('vector',v.astype(np.float32).ravel())
    for k,v in (point or {}).items(): me.attributes.new(k,'FLOAT','POINT').data.foreach_set('value',np.asarray(v,np.float32))
    if N is not None: me.normals_split_custom_set_from_vertices(np.asarray(N).tolist())
    return ob

def shoot(path,eye,look,lens=50,res=(900,600),samples=20,shift=(0,0)):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=500; c.shift_x,c.shift_y=shift; o=bpy.data.objects.new('c',c); o.location=eye; o.rotation_euler=(Vector(look)-Vector(eye)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o
    sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.cycles.max_bounces=4; sc.render.threads_mode='FIXED'; sc.render.threads=1
    sc.render.resolution_x,sc.render.resolution_y=res; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.filepath=path; bpy.ops.render.render(write_still=True)

def wipe(): bpy.ops.wm.read_factory_settings(use_empty=True)
