# bake.py - makes light copies of Grey's own rocks and caves for the headset, with sunlight, shade and moss painted into their pictures
import bpy,sys,math,os,json,time
from mathutils import Vector,Matrix
R='/home/claude/GrappleRunner/Art/'; OUT='/home/claude/web/out2/'
SUN=Vector((-.50,.55,.67)).normalized()          # where the sun is (the game runs along +X)
JOBS={ # name: file, triangles, collision triangles, picture size, turn (degrees)
 'cragA0':('Caves/SM_GR_Crag_A',10500,700,1024,0),'cragB0':('Caves/SM_GR_Crag_B',10500,700,1024,0),'hangA0':('Caves/SM_GR_HangRock_A',9000,600,1024,0),'hangB0':('Caves/SM_GR_HangRock_B',10500,600,1024,0),
 'arch0':('Caves/SM_GR_Cave_Arch',15000,5000,2048,0),'twist0':('Caves/SM_GR_Cave_Twist',18000,6000,2048,0),
 'cragA1':('Caves/SM_GR_Crag_A',10500,700,1024,145),'cragB1':('Caves/SM_GR_Crag_B',10500,700,1024,215),'hangC0':('Caves/SM_GR_HangRock_C',7500,500,1024,0),'hangB1':('Caves/SM_GR_HangRock_B',10500,600,1024,130)}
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
def go(name,only_mesh):
    f,tris,ctris,size,turn=JOBS[name]; t0=time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'
    bpy.ops.import_scene.fbx(filepath=R+f+'.fbx'); hi=[o for o in bpy.data.objects if o.type=='MESH'][0]; socks={o.name:[round(x,3) for x in o.matrix_world.translation] for o in bpy.data.objects if o.type=='EMPTY'}
    for o in list(bpy.data.objects):
        if o.type=='EMPTY': bpy.data.objects.remove(o)
    hi.data.transform(hi.matrix_world); hi.matrix_world=Matrix.Identity(4); hi.data.transform(Matrix.Rotation(math.radians(turn),4,'Z')); hi.data.materials.clear(); hi.data.materials.append(rock_material('Cave' in f))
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
