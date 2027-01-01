# bake.py - makes light copies of Grey's own rocks and caves for the headset, with sunlight, shade and moss painted into their pictures
import bpy,sys,math,os,json,time
from mathutils import Vector,Matrix
R='/home/claude/GrappleRunner/Art/'; OUT='/home/claude/web/out/'
SUN=Vector((-.50,.55,.67)).normalized()          # where the sun is (the game runs along +X)
JOBS={ # name: file, triangles, collision triangles, picture size, turn (degrees)
 'cragA0':('Caves/SM_GR_Crag_A',3600,700,1024,0),'cragB0':('Caves/SM_GR_Crag_B',3600,700,1024,0),'hangA0':('Caves/SM_GR_HangRock_A',3000,600,1024,0),'hangB0':('Caves/SM_GR_HangRock_B',3600,600,1024,0),
 'arch0':('Caves/SM_GR_Cave_Arch',15000,5000,2048,0),'twist0':('Caves/SM_GR_Cave_Twist',18000,6000,2048,0),
 'cragA1':('Caves/SM_GR_Crag_A',3600,700,1024,145),'cragB1':('Caves/SM_GR_Crag_B',3600,700,1024,215),'hangC0':('Caves/SM_GR_HangRock_C',2400,500,1024,0),'hangB1':('Caves/SM_GR_HangRock_B',3600,600,1024,130)}
def rock_material(cave):
    m=bpy.data.materials.new('rock'); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    def N(t,**k):
        x=n.new(t)
        for a,b in k.items(): setattr(x,a,b)
        return x
    out=N('ShaderNodeOutputMaterial'); b=N('ShaderNodeBsdfPrincipled'); b.inputs['Roughness'].default_value=.92; l.new(b.outputs[0],out.inputs[0])
    g=N('ShaderNodeNewGeometry'); P=g.outputs['Position']
    def noise(s,d=6,dist=0,r=.55):
        x=N('ShaderNodeTexNoise'); x.inputs['Scale'].default_value=s; x.inputs['Detail'].default_value=d; x.inputs['Distortion'].default_value=dist; x.inputs['Roughness'].default_value=r; l.new(P,x.inputs['Vector']); return x.outputs[0]
    def ramp(f,stops):
        x=N('ShaderNodeValToRGB'); e=x.color_ramp.elements
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1) if len(c)==3 else c
        l.new(f,x.inputs[0]); return x.outputs[0]
    def mix(a,bb,f,mode='MIX'):
        x=N('ShaderNodeMix',data_type='RGBA',blend_type=mode); 
        if hasattr(f,'default_value') or hasattr(f,'links'): l.new(f,x.inputs[0])
        else: x.inputs[0].default_value=f
        l.new(a,x.inputs[6]); l.new(bb,x.inputs[7]); return x.outputs[2]
    def math_(op,a,bb=None,c=False):
        x=N('ShaderNodeMath',operation=op,use_clamp=c)
        for i,v in enumerate((a,bb)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: l.new(v,x.inputs[i])
        return x.outputs[0]
    sep=N('ShaderNodeSeparateXYZ'); l.new(P,sep.inputs[0]); nz=N('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'],nz.inputs[0])
    # stone: warm brown sandstone. Big soft patches, tilted layers, fine grain, worn pale edges and dark creases (taken from the real shape)
    base=ramp(noise(.42,9,.6,.6),[(.30,(.120,.088,.062)),(.44,(.205,.158,.114)),(.58,(.300,.240,.180)),(.74,(.400,.335,.262))])
    warp=math_('ADD',math_('MULTIPLY',sep.outputs[2],1.1),math_('ADD',math_('MULTIPLY',sep.outputs[0],.22),math_('MULTIPLY',noise(.30,5),4.0))); w=N('ShaderNodeTexNoise'); w.noise_dimensions='1D'; w.inputs['Scale'].default_value=1.9; w.inputs['Detail'].default_value=7; w.inputs['Roughness'].default_value=.62; l.new(warp,w.inputs['W'])
    base=mix(base,ramp(w.outputs[0],[(.30,(.46,.42,.38)),(.46,(.92,.90,.88)),(.62,(1.18,1.13,1.06)),(.74,(1.42,1.36,1.26))]),.85,'MULTIPLY')
    base=mix(base,ramp(noise(5.5,9,0,.68),[(.30,(.50,.48,.46)),(.5,(1,1,1)),(.70,(1.45,1.42,1.38))]),.8,'MULTIPLY')
    base=mix(base,ramp(noise(1.5,7,1.2),[(.36,(.62,.66,.72)),(.52,(1,1,1)),(.68,(1.16,1.02,.86))]),.7,'MULTIPLY')        # cooler and rustier patches
    pt=g.outputs['Pointiness']; base=mix(base,ramp(pt,[(.455,(.34,.31,.29)),(.497,(.95,.95,.95)),(.515,(1.05,1.04,1.02)),(.56,(1.65,1.58,1.46))]),.9,'MULTIPLY')
    up=math_('ADD',math_('MULTIPLY',nz.outputs[2],1.0),math_('MULTIPLY',math_('SUBTRACT',noise(.9,9,.5,.62),.5),2.3)); up=math_('SUBTRACT',up,math_('MULTIPLY',math_('SUBTRACT',pt,.5),5.0))
    moss=ramp(noise(3.6,9,0,.66),[(.28,(.022,.034,.008)),(.48,(.060,.085,.016)),(.66,(.125,.150,.030)),(.8,(.200,.205,.055))]); base=mix(base,moss,ramp(up,[(.60,(0,0,0)),(.74,(1,1,1))]))
    stain=ramp(math_('ADD',noise(.33,7,.8),math_('MULTIPLY',nz.outputs[2],.14)),[(.55,(0,0,0)),(.74,(.5,.5,.5))]); base=mix(base,ramp(noise(3,6),[(.3,(.050,.060,.028)),(.7,(.125,.135,.060))]),stain)
    em=N('ShaderNodeEmission'); l.new(base,em.inputs[0]); b.inputs['Base Color'].default_value=(.32,.28,.23,1)
    bump=N('ShaderNodeBump'); bump.inputs['Strength'].default_value=.8; bump.inputs['Distance'].default_value=.10; h=math_('ADD',math_('MULTIPLY',noise(2.6,9,.3,.64),1.1),math_('MULTIPLY',w.outputs[0],.55)); l.new(h,bump.inputs['Height']); l.new(bump.outputs[0],b.inputs['Normal'])
    m['x']=1; PASS['light']=lambda: l.new(b.outputs[0],out.inputs[0]); PASS['colour']=lambda: l.new(em.outputs[0],out.inputs[0]); return m
PASS={}
# GAPS (Grey, 1 Jan 2027: "the floor should always be islands or have gaps, otherwise it takes away the point of almost constant grappling").
# So cave floors are cut right through: what is left are short islands, some joined to one wall only, with the drop showing in between.
# gaps = where the floor is missing (from x to x) | ledge = islands that lose one side (x, which side) | sky = holes in the roof (x, size) | under = hollow below the floor (from x to x, how far down). In the cave's own metres
CARVE={'arch0':dict(line=[(-9,0,0),(9,0,0)],wide=9.5,gaps=[(-20,-12.5),(-8.5,-.8),(3.4,11.6),(15.5,22)],ledge=[(1.3,1)],sky=[],under=[(-16,17,-8.3)]),
 'twist0':dict(line=[(-26,0,-3),(-14,-4,-1),(-3,3,2),(8,-3,4),(18,3,5),(26,0,6)],wide=7.2,gaps=[(-38,-30),(-25.5,-15.5),(-11.5,-1.5),(2.2,12.8),(16.6,26),(30,38)],ledge=[(-13.5,-1),(.4,1),(14.7,-1)],sky=[(-20,2.1),(7.5,2.3)],under=[(-34,-12,-7.4),(7,34,-8.2)])}
def carve(hi,name):
    from mathutils import noise; C=CARVE[name]; L=[Vector(p) for p in C['line']]; cuts=[]
    def mid(x):
        if x<=L[0].x: return Vector((x,L[0].y,L[0].z))
        for a,b in zip(L,L[1:]):
            if x<=b.x: return a.lerp(b,(x-a.x)/(b.x-a.x))
        return Vector((x,L[-1].y,L[-1].z))
    def lump(c,h,seed,box=.42,rough=.75):            # a rough block of nothing: rounded box, bent by noise so the broken edge looks like torn rock
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1); o=bpy.context.object
        for v in o.data.vertices:
            n=v.co.normalized(); q=Vector([math.copysign(abs(k)**box,k)*w for k,w in zip(n,h)]); w=q+c
            d=noise.fractal(w*.22+Vector((seed,0,0)),1.,2.1,4)*rough*1.5+noise.fractal(w*.85+Vector((0,seed,0)),.9,2.1,3)*rough*.45; q+=Vector((n.x,n.y,n.z*.3))*d; v.co=q
        o.location=c; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.transform_apply(location=True); cuts.append(o)
    for i,(a,b) in enumerate(C['gaps']): m=mid((a+b)/2); top=m.z-1.6; lump(Vector(((a+b)/2,m.y,top-16)),((b-a)/2+.5,C['wide'],16),i*7.3+2,box=.62,rough=1.25)
    for i,(x,side) in enumerate(C['ledge']): m=mid(x); lump(Vector((x,m.y+side*(C['wide']*.5+1.2),m.z-2-16)),(4.4,C['wide']*.55,16),40+i*5.1,box=.75,rough=1.1)
    for i,(a,b,t) in enumerate(C['under']): m=mid((a+b)/2); lump(Vector(((a+b)/2,m.y,m.z+t-14)),((b-a)/2,C['wide']*.92,14),90+i*6.1,box=.5)          # hollow out below, so islands are thin bridges and you see the drop
    for i,(x,r) in enumerate(C['sky']): m=mid(x); lump(Vector((x,m.y+1.,m.z+4+16)),(r,r,16),70+i*3.7,box=.8,rough=.55)
    bpy.context.view_layer.objects.active=hi
    for o in cuts:
        b=hi.modifiers.new('b','BOOLEAN'); b.object=o; b.operation='DIFFERENCE'; b.solver='EXACT'
        for q in bpy.data.objects: q.select_set(q==hi)
        bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(o)
    t=hi.modifiers.new('t','TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
    # drop crumbs that are no longer joined to anything
    import bmesh; bm=bmesh.new(); bm.from_mesh(hi.data); left=set(bm.verts); parts=[]
    while left:
        st=[left.pop()]; part=[st[0]]
        while st:
            for e in st.pop().link_edges:
                for v in e.verts:
                    if v in left: left.discard(v); st.append(v); part.append(v)
        parts.append(part)
    parts.sort(key=len,reverse=True); print(name,'pieces',[len(p) for p in parts[:8]])
    for part in parts[1:]: bmesh.ops.delete(bm,geom=part,context='VERTS')
    bm.to_mesh(hi.data); bm.free(); hi.data.polygons.foreach_set('material_index',[0]*len(hi.data.polygons)); hi.data.polygons.foreach_set('use_smooth',[True]*len(hi.data.polygons)); hi.data.update()
def go(name,only_mesh):
    f,tris,ctris,size,turn=JOBS[name]; t0=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'
    bpy.ops.import_scene.fbx(filepath=R+f+'.fbx'); hi=[o for o in bpy.data.objects if o.type=='MESH'][0]; socks={o.name:[round(x,3) for x in o.matrix_world.translation] for o in bpy.data.objects if o.type=='EMPTY'}
    for o in list(bpy.data.objects):
        if o.type=='EMPTY': bpy.data.objects.remove(o)
    hi.data.transform(hi.matrix_world); hi.matrix_world=Matrix.Identity(4); hi.data.transform(Matrix.Rotation(math.radians(turn),4,'Z')); hi.data.materials.clear(); hi.data.materials.append(rock_material('Cave' in f))
    if name in CARVE: carve(hi,name)
    def copy(n,t):
        o=hi.copy(); o.data=hi.data.copy(); o.name=n; sc.collection.objects.link(o); bpy.context.view_layer.objects.active=o; d=o.modifiers.new('d','DECIMATE'); d.ratio=t/len(hi.data.polygons)
        for q in bpy.data.objects: q.select_set(q==o)
        bpy.ops.object.modifier_apply(modifier='d')
        for ca in list(o.data.color_attributes): o.data.color_attributes.remove(ca)
        return o
    lo=copy(name,tris); co=copy(name+'_col',ctris)
    for q in bpy.data.objects: q.select_set(q==lo)
    bpy.context.view_layer.objects.active=lo; bpy.ops.object.shade_smooth()
    while lo.data.uv_layers: lo.data.uv_layers.remove(lo.data.uv_layers[0])
    lo.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.004,area_weight=.3); bpy.ops.object.mode_set(mode='OBJECT')
    img=bpy.data.images.new(name,size,size,float_buffer=True); m=bpy.data.materials.new('bake'); m.use_nodes=True; tn=m.node_tree.nodes.new('ShaderNodeTexImage'); tn.image=img; m.node_tree.nodes.active=tn; lo.data.materials.clear(); lo.data.materials.append(m); co.data.materials.clear()
    json.dump(dict(sockets=socks,turn=turn,dims=[round(x,2) for x in lo.dimensions]),open(OUT+name+'.json','w'))
    if only_mesh:
        for q in bpy.data.objects: q.select_set(q in (lo,co))
        mm=bpy.data.materials.new('plain'); lo.data.materials.clear(); lo.data.materials.append(mm); bpy.ops.export_scene.gltf(filepath=OUT+name+'.glb',use_selection=True,export_normals=True,export_yup=True); print(name,len(lo.data.polygons),len(co.data.polygons),flush=True); return
    # light: warm sun, blue sky above, bright mist below
    co.hide_render=True; lo.hide_render=False
    s=bpy.data.lights.new('sun','SUN'); s.energy=4.4; s.color=(1,.90,.76); s.angle=math.radians(1.6); so=bpy.data.objects.new('sun',s); so.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); sc.collection.objects.link(so)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; n=w.node_tree.nodes; l=w.node_tree.links; tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Generated'],sp.inputs[0]); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1; l.new(sp.outputs[2],mr.inputs[0]); cr=n.new('ShaderNodeValToRGB'); e=cr.color_ramp.elements; e[0].color=(.62,.62,.64,1); e[1].position=1; e[1].color=(.42,.52,.78,1); q=e.new(.52); q.color=(.86,.87,.92,1); l.new(mr.outputs[0],cr.inputs[0]); bg=n['Background'] if 'Background' in n else n.new('ShaderNodeBackground'); l.new(cr.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.95
    if 'World Output' not in n: wo=n.new('ShaderNodeOutputWorld'); l.new(bg.outputs[0],wo.inputs[0])
    if 'Twist' in f or 'Arch' in f:
        pts=[(-16,-5,2),(-5,4,5),(6,-4,7),(16,4,10),(-10,5,-3),(11,5,2)] if 'Twist' in f else [(0,7,-5),(3,-7,4)]
        for i,p in enumerate(pts): L=bpy.data.lights.new('g%d'%i,'POINT'); L.energy=420; L.color=(.15,.75,1) if i%2 else (.35,1,.65); L.shadow_soft_size=.8; o=bpy.data.objects.new('g%d'%i,L); o.location=p; sc.collection.objects.link(o)
    if os.environ.get('SIZE'): size=int(os.environ['SIZE'])
    sc.cycles.max_bounces=2; sc.cycles.diffuse_bounces=2; sc.cycles.use_adaptive_sampling=False
    for q in bpy.data.objects: q.select_set(q in (hi,lo))
    bpy.context.view_layer.objects.active=lo; import numpy as np; import cv2
    def take(kind,samples,flt):
        PASS['colour' if kind=='EMIT' else 'light'](); sc.cycles.samples=samples
        bpy.ops.object.bake(type=kind,pass_filter={'DIRECT','INDIRECT'} if kind=='DIFFUSE' else set(),use_selected_to_active=True,cage_extrusion=.35 if 'Cave' in f and ('Arch' in f or 'Twist' in f) else .22,max_ray_distance=1.2,margin=12)
        return np.array(img.pixels[:],dtype=np.float32).reshape(img.size[0],img.size[1],4)[::-1,:,:3].copy()
    col=take('EMIT',6,0); lit=take('DIFFUSE',36,0)
    np.save(OUT+name+'.npy',np.stack([col,lit]).astype(np.float16)); print(name,'baked in %.0f s, colour %.3f light %.3f'%(time.time()-t0,col.mean(),lit.mean()),flush=True)
mode=sys.argv[1]
for n in (sys.argv[2:] or JOBS): go(n,mode=='mesh')
