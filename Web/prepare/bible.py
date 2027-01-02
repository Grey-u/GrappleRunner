# bible.py - Quest-size copies of the finished plants from the species bible (Art/Models/Game on the PC, made by the species chat).
#
# HOW TO READ IT (beginner notes)
# - The finished models have 6,000 to 60,000 triangles each. A Quest 2 can show about 300,000 in total, so each plant gets a near copy and a far copy.
# - Trunks and stems are simplified. Leaves are not (that would ruin them): instead some leaves are taken away and the rest grow a little.
# - All their paint goes into ONE big picture (the atlas), so the headset never has to swap pictures.
# - shade: how much sky each corner can see. Without it a tree looks like flat paper.
# Run: python3 bible.py      Makes site/a/bible.glb, out3/bible_c.npy (the atlas) and site/a/bible.json (where the trunks are, for bumping into them)
import bpy, sys, json, math, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
G='/mnt/user-data/uploads/GrappleRunner/Art/Models/Game/'; OUT='/home/claude/web/site/a/'; A=4096; atlas=np.zeros((A,A,4),np.uint8); atlas[...,:3]=(70,80,50)
def box(i,q=None): x,y=(i%4)*1024,(i//4)*1024; return (x,y,1024) if q is None else (x+(q%2)*512,y+(q//2)*512,512)
# name: [(file, object, picture, place in the atlas, 'body' or 'leaf', near triangles, far triangles, share of leaves kept near, far, glow)]
S={
 'bark':[('Books_of_bark/SK_Books_of_bark','Books_of_bark','Books_of_bark/T_Books_of_bark_Color',box(0),'body',2600,420),('Books_of_bark/SK_Books_of_bark','Leaves','Books_of_bark/T_Books_of_bark_Leaves',box(10,0),'leaf',.44,.10)],
 'rubber':[('Rubberheart/SK_Rubberheart','Rubberheart','Rubberheart/T_Rubberheart_Color',box(1),'body',2800,450),('Rubberheart/SK_Rubberheart','Leaves','Rubberheart/T_Rubberheart_Leaves',box(10,1),'leaf',.44,.10)],
 'honey':[('Honeyguard_fig/SM_Honeyguard_fig','Honeyguard_fig','Honeyguard_fig/T_Honeyguard_fig_Color',box(2),'body',3000,800),('Honeyguard_fig/SM_Honeyguard_fig','Leaves','Honeyguard_fig/T_Honeyguard_fig_Leaves',box(10,2),'leaf',.44,.10)],
 'vanilla':[('Strangling_vanilla/SK_Strangling_vanilla','Strangling_vanilla','Strangling_vanilla/T_Strangling_vanilla_Color',box(3),'body',3000,420)],
 'ahue':[('Drowned_ahuehuete/SM_Ahuehuete','Ahuehuete_low','Drowned_ahuehuete/T_Ahuehuete_low_Color',box(4),'body',2600,500),('Drowned_ahuehuete/SM_Ahuehuete','Ahuehuete_top','Drowned_ahuehuete/T_Ahuehuete_top_Color',box(5),'body',3000,420),('Drowned_ahuehuete/SM_Ahuehuete','Ahuehuete_raft','Drowned_ahuehuete/T_Ahuehuete_raft_Color',box(6),'body',2000,260),('Drowned_ahuehuete/SM_Ahuehuete','LeafCards','Drowned_ahuehuete/T_Ahuehuete_Leaves',box(10,3),'leaf',.62,.14)],
 'mangrove':[('Breath_mangrove/SK_Breath_mangrove','Breath_mangrove','Breath_mangrove/T_Breath_mangrove_Color',box(7),'body',2200,320),('Breath_mangrove/SM_Mangrove_crown','Mangrove_limbs','Breath_mangrove/T_Mangrove_limbs_Color',box(11,2),'body',500,90),('Breath_mangrove/SM_Mangrove_crown','Leaves','Breath_mangrove/T_Mangrove_leaf_Color',box(11,1),'leaf',.13,.03)],
 'loom':[('Loomstalk/SM_Loomstalk_clump','Loomstalk_clump','Loomstalk/T_Loomstalk_clump_Color',box(8),'body',2200,420)],
 'cacao':[('Cacao_of_the_deep/SK_Cacao_ropes','Cacao_ropes','Cacao_of_the_deep/T_Cacao_ropes_Color',box(9),'body',1300,260),('Cacao_of_the_deep/SK_Cacao_ropes','Leaves','Cacao_of_the_deep/T_Cacao_leaves_Color',box(11,0),'leaf',.17,.03)],
 'tea':[('Teacliff_camellia/SM_Teacliff_bush','Teacliff_limbs','Teacliff_camellia/T_Teacliff_limbs_Color',box(11,3),'body',420,60),('Teacliff_camellia/SM_Teacliff_bush','TeaLeaves','Teacliff_camellia/T_Tea_leaves_Color',box(12,0),'leaf',.05,.006),('Teacliff_camellia/SM_Teacliff_bush','TeaFlowers0','Teacliff_camellia/T_Tea_flower_0_Color',box(12,1),'leaf',.08,.010),('Teacliff_camellia/SM_Teacliff_bush','TeaFlowers1','Teacliff_camellia/T_Tea_flower_1_Color',box(12,2),'leaf',.08,.010)],
 'kava':[('Kava_dreamer/SM_Kava_shrub','Kava_stems','Kava_dreamer/T_Kava_stems_Color',box(12,3),'body',700,70),('Kava_dreamer/SM_Kava_shrub','KavaLeaves','Kava_dreamer/T_Kava_leaf_Color',box(13,0),'leaf',.24,.035)],
 'moon':[('Kava_dreamer/SK_Moon_pad','Moon_pad','Kava_dreamer/T_Moon_pad_Color',box(13,1),'body',420,90,1.)],
 'cactus':[('Night_milk_cactus/SM_Night_milk_cactus_Day','Night_milk_cactus_Day','Night_milk_cactus/T_Night_milk_cactus_Day_Color',box(13,2),'body',1700,260)],
 'cactusN':[('Night_milk_cactus/SM_Night_milk_cactus_Night','Night_milk_cactus_Night','Night_milk_cactus/T_Night_milk_cactus_Night_Color',box(13,3),'body',2100,300)],
 'agaveA':[('Obsidian_agave/SM_Obsidian_agave_A','Obsidian_agave_A','Obsidian_agave/T_Obsidian_agave_A_Color',box(14,0),'body',900,130)],
 'agaveB':[('Obsidian_agave/SM_Obsidian_agave_B','Obsidian_agave_B','Obsidian_agave/T_Obsidian_agave_B_Color',box(14,1),'body',900,130)],
 'marigold':[('Marigold_road/SM_Marigold_A','SM_Marigold_A',None,box(14,2),'body',460,70)],
}
cache={}
def load(f):
    if f in cache: return cache[f]
    old=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=G+f+'.fbx'); new=[o for o in bpy.data.objects if o not in old]; r={}
    for o in new:
        if o.type!='MESH': continue
        o.data.calc_loop_triangles(); me=o.data; M=np.array(o.matrix_world); n=len(me.vertices); v=np.empty(n*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); tl=np.empty(len(t),np.int32); me.loop_triangles.foreach_get('loops',tl); u=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',u); u=u.reshape(-1,2)[tl].reshape(-1,3,2); col=None
        a=me.color_attributes.get('Col')
        if a: c=np.empty(len(a.data)*4,np.float32); a.data.foreach_get('color',c); c=c.reshape(-1,4)[:,:3]; col=(c[tl] if a.domain=='CORNER' else c[t]).reshape(-1,3,3)
        if 'Cacao' in f: v=v-np.array([0,0,9.1],np.float32)          # it hangs down from a rim
        r[o.name.split('.')[0]]=(v.astype(np.float64),t.reshape(-1,3),u.astype(np.float64),col)
    for o in new: bpy.data.objects.remove(o)
    cache[f]=r; return r
def mesh(name,v,t,u,col=None):
    me=bpy.data.meshes.new(name); me.from_pydata(v.tolist(),[],t.tolist()); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',u.reshape(-1).astype(np.float32))
    if col is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','CORNER'); a.data.foreach_set('color',np.c_[col.reshape(-1,3),np.ones(len(t)*3)].astype(np.float32).ravel())
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); return o
def read(o):
    me=o.data; me.calc_loop_triangles(); v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); tl=np.empty(len(t),np.int32); me.loop_triangles.foreach_get('loops',tl); u=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',u); col=None
    a=me.color_attributes.get('Col')
    if a: c=np.empty(len(a.data)*4,np.float32); a.data.foreach_get('color',c); col=c.reshape(-1,4)[tl][:,:3].reshape(-1,3,3)
    return v.reshape(-1,3).astype(np.float64),t.reshape(-1,3),u.reshape(-1,2)[tl].reshape(-1,3,2).astype(np.float64),col
def parts_of(v,t):
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    n=len(v); return connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(n,n)),directed=False)
def simpler(p,tris,many=14,weld=.004):
    if weld:
        v,t,u,c=p; k_=np.round(v/weld).astype(np.int64); _,first,inv=np.unique(k_,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); v=v[first]; t=inv[t]; ok=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]); t=t[ok]; u=u[ok]; c=None if c is None else c[ok]          # weld the seams
        k,lab=parts_of(v,t); ar=np.linalg.norm(np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]),axis=1); pa=np.bincount(lab[t[:,0]],ar,k); order=np.argsort(-pa); room=max(1,tris//many); keep=np.zeros(k,bool); keep[order[:room]]=True          # crumbs that could not be made any simpler are left out
        f=keep[lab[t[:,0]]]; t=t[f]; u=u[f]; c=None if c is None else c[f]; use,inv=np.unique(t,return_inverse=True); p=(v[use],inv.reshape(-1,3),u,c)
    o=mesh('t',*p); o.data.validate(); bpy.context.view_layer.objects.active=o; o.select_set(True)
    if len(p[1])>tris: d=o.modifiers.new('d','DECIMATE'); d.ratio=tris/len(p[1]); d.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d')
    r=read(o); bpy.data.objects.remove(o); return r
def fewer(p,share,rng):                                   # keep some whole leaves, and let those grow to fill the crown
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    v,t,u,c=p; n=len(v); k,lab=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(n,n)),directed=False); keep=rng.random(k)<share; cen=np.stack([np.bincount(lab,v[:,i],k) for i in range(3)],1)/np.bincount(lab,minlength=k)[:,None]; g=min(2.6,share**-.42); v=cen[lab]+(v-cen[lab])*g
    f=keep[lab[t[:,0]]]; t=t[f]; u=u[f]; use,inv=np.unique(t,return_inverse=True); return v[use],inv.reshape(-1,3),u,None if c is None else c[f]
def normals(v,t): n=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); o=np.zeros_like(v); [np.add.at(o,t[:,i],n) for i in range(3)]; return o/(np.linalg.norm(o,axis=1,keepdims=True)+1e-9)
def sky(v,n,tree,far,rays=26):                             # how much open sky does each corner see?
    r=np.random.default_rng(1); D=r.normal(size=(rays,3)); D/=np.linalg.norm(D,axis=1,keepdims=True); D[:,2]=np.abs(D[:,2])*.9+.1*D[:,2]; D/=np.linalg.norm(D,axis=1,keepdims=True); o=np.empty(len(v))
    for i,(p,q) in enumerate(zip(v,n)):
        s=w=0
        for d in D:
            k=max(0.,float(d@q))*.8+.2; w+=k; h=tree.ray_cast(Vector(p+d*.03*far),Vector(d),far); s+=k*(1. if h[0] is None else .25*h[3]/far)
        o[i]=s/w
    return o
done=set(); info={}; objs=[]; rng=np.random.default_rng(5); bpy.ops.wm.read_factory_settings(use_empty=True)
only=sys.argv[1:] if len(sys.argv)>1 else S
for name in S:
    if name not in only: continue
    for lod in('near','far'):
        P={'body':[],'leaf':[]}
        for part in S[name]:
            f,ob,pic,(bx,by,bs),role=part[:5]; q=part[5] if lod=='near' else part[6]; p=load(f)[ob]; p=simpler(p,q,{'honey':60,'cacao':40,'loom':5}.get(name,14) if lod=='far' else 14,0 if name=='marigold' else .004) if role=='body' else fewer(p,q,rng)
            if pic and pic not in done: done.add(pic); im=Image.open(G+pic+'.png').convert('RGBA').resize((bs,bs),Image.LANCZOS); atlas[by:by+bs,bx:bx+bs]=np.array(im)
            if pic is None: atlas[by:by+bs,bx:bx+bs]=255
            v,t,u,c=p; u=np.clip(u,.004,.996); u=np.stack([(bx+u[...,0]*bs)/A,1-(by+(1-u[...,1])*bs)/A],-1); P[role].append((v,t,u,c,part[7] if len(part)>7 else 0.))
        allv=np.concatenate([x[0] for r in P.values() for x in r]); at=0; allt=[]
        for r in P.values():
            for x in r: allt.append(x[1]+at); at+=len(x[0])
        tree=BVHTree.FromPolygons(allv.tolist(),np.concatenate(allt).tolist()); H=np.ptp(allv[:,2]); lv=[x[0] for x in P['leaf']]; cen=np.concatenate(lv).mean(0) if lv else None
        for role,parts in P.items():
            if not parts: continue
            vs,ts,us,cs,ns,at=[],[],[],[],[],0
            for v,t,u,c,glow in parts:
                n=normals(v,t)
                if role=='leaf': d=v-cen; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-6; n=d*.75+np.array([0,0,.35])+n*.25*np.sign((n*d).sum(1,keepdims=True)+1e-9); n/=np.linalg.norm(n,axis=1,keepdims=True)
                a=sky(v,n,tree,H*.35); a=np.clip(a*1.25,0,1)**1.15
                if role=='leaf': a=np.clip(a*(.55+.75*np.clip(np.linalg.norm(v-cen,axis=1)/np.percentile(np.linalg.norm(v-cen,axis=1),85),0,1)),0,1)          # darker inside the crown
                k=np.repeat(a[t][...,None],3,2); 
                gl=np.full(k.shape[:2],glow)
                if c is not None: gl=np.clip((c[...,0]-c[...,2]-.25)*3,0,1); k=k*np.clip(c,0,1)**(1/2.2)          # marigold petals glow blue at night
                vs.append(v); ts.append(t+at); at+=len(v); us.append(u); cs.append(np.dstack([k,gl])); ns.append(n)
            v,t,u,c,n=map(np.concatenate,(vs,ts,us,cs,ns)); key=name+('' if lod=='near' else '_far')+('_L' if role=='leaf' else ''); bad=(t[:,0]==t[:,1])|(t[:,1]==t[:,2])|(t[:,0]==t[:,2]); srt=np.sort(t,1); _,fi=np.unique(srt,axis=0,return_index=True); good=np.zeros(len(t),bool); good[fi]=True; good&=~bad; t=t[good]; u=u[good]; c=c[good]; o=mesh(key,v,t,u); a=o.data.color_attributes.new('C','BYTE_COLOR' if False else 'FLOAT_COLOR','CORNER'); a.data.foreach_set('color',c.reshape(-1).astype(np.float32)); o.data.polygons.foreach_set('use_smooth',[True]*len(t)); o.data.normals_split_custom_set_from_vertices(n.tolist()); objs.append(o); print(key,len(t),flush=True)
        if lod=='near':                                     # the trunk: a pile of balls, one per slice, up to where it forks
            b=np.concatenate([x[0] for x in P['body']]) if P['body'] else allv; balls=[]; r0=None; st=max(.25,H*.05)
            for z in np.arange(.0,H*.62,st):
                s=b[(b[:,2]>=z-st*.5)&(b[:,2]<z+st*.5)]
                if len(s)<4: continue
                m=np.median(s[:,:2],0); r=float(np.percentile(np.linalg.norm(s[:,:2]-m,axis=1),55)); r0=r0 or r
                if z>H*.12 and r>r0*1.5: break
                balls.append([round(float(m[0]),2),round(float(z),2),round(-float(m[1]),2),round(r,2)])
            info[name]=dict(h=round(float(H),2),wide=round(float(np.ptp(allv[:,:2],0).max()),2),trunk=balls)
# what falls when you fly through a crown: a twig with a few leaves, and single leaves
if 'bark' in only:
    v,t,u,c=load('Books_of_bark/SK_Books_of_bark')['Leaves']; k,lab=parts_of(v,t); cen=np.stack([np.bincount(lab,v[:,i],k) for i in range(3)],1)/np.bincount(lab,minlength=k)[:,None]; o0=cen[np.argmin(np.linalg.norm(cen-np.percentile(cen,70,axis=0),axis=1))]; ids=np.argsort(np.linalg.norm(cen-o0,axis=1)); bx,by,bs=box(10,0)
    def cut(name,ids,stick):
        f=np.isin(lab[t[:,0]],ids); tt=t[f]; uu=np.clip(u[f],.004,.996); use,inv=np.unique(tt,return_inverse=True); vv=(v[use]-o0); vv*=(1.0 if stick else 1.); tt=inv.reshape(-1,3); uu=np.stack([(bx+uu[...,0]*bs)/A,1-(by+(1-uu[...,1])*bs)/A],-1)
        if not stick: vv-=vv.mean(0)
        else:
            a=np.arange(5)*2*np.pi/5; ring=lambda x,r,y: np.c_[np.full(5,x),np.cos(a)*r+y,np.sin(a)*r]; sv=np.r_[ring(-1.1,.055,0),ring(-.2,.04,.06),ring(.7,.012,0)]; st=[]; n0=len(vv)
            for q in range(2):
                for i in range(5): j=(i+1)%5; st+= [[q*5+i,q*5+j,q*5+5+j],[q*5+i,q*5+5+j,q*5+5+i]]
            st=np.array(st); su=np.stack([(.06+.03*(sv[st][...,0]+1.1)),1-(.04+.02*(sv[st][...,1]+.1))],-1)*np.array([.25,1])*1.; su[...,1]=1-(.02+.01*(sv[st][...,1]+.1)); vv=np.r_[vv,sv]; tt=np.r_[tt,st+n0]; uu=np.r_[uu,su]
        nn=normals(vv,tt); o=mesh(name,vv,tt,uu); q=o.data.color_attributes.new('C','FLOAT_COLOR','CORNER'); q.data.foreach_set('color',np.tile([.85,.85,.85,0.],len(tt)*3).astype(np.float32)); o.data.normals_split_custom_set_from_vertices(nn.tolist()); objs.append(o); print(name,len(tt))
    cut('twig_L',ids[:7],True); cut('leaflet_L',ids[:1],False)
for o in objs: o.data.color_attributes.active_color_name='C'; o.data.color_attributes.render_color_index=0
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.ops.export_scene.gltf(filepath='/home/claude/web/models/bible.glb',use_selection=True,export_yup=True,export_normals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False)
oh=Image.open('/home/claude/web/raw/ohia.webp').convert('RGBA'); bx,by,bs=box(15); atlas[by:by+bs,bx:bx+bs]=np.array(oh.resize((bs,bs))); np.save('/home/claude/web/out3/bible_c.npy',atlas); json.dump(info,open(OUT+'bible.json','w')); print(json.dumps(info)[:1500])
