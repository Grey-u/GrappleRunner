# grow.py - gets Grey's own trees, grass, flowers, bush and blade ready for the headset:
# sunlight is painted into their colours, and far-away rocks get a very light copy
import bpy, math, sys, random
from mathutils import Vector, Matrix
import numpy as np
R='/home/claude/GrappleRunner/Art/'; OUT='/home/claude/web/site/a/'; SUN=Vector((-.50,.55,.67)).normalized()
WHITE=(.25,.24)                                  # a solid, bright spot in the leaf picture: used by anything that is not a leaf
def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True)
def load(f): bpy.ops.import_scene.fbx(filepath=R+f+'.fbx'); return [o for o in bpy.context.selected_objects if o.type=='MESH'][0]
def settle(o): o.data.transform(o.matrix_world); o.matrix_world=Matrix.Identity(4); o.parent=None
def tri(o):
    m=o.modifiers.new('t','TRIANGULATE'); bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='t')
def lit(o,leafy,hue=(1,1,1),keep=1.0,flat=.0):
    me=o.data; col=me.color_attributes['Col']; uv=me.uv_layers.active or me.uv_layers.new(name='UVMap'); mats=[m.name if m else '' for m in me.materials]
    leaf=[p for p in me.polygons if leafy and mats and 'Leaves' in mats[p.material_index]]; pts=np.array([me.vertices[v].co[:] for p in leaf for v in p.vertices]) if leaf else np.array([v.co[:] for v in me.vertices])
    lo,hi=pts.min(0),pts.max(0); c=Vector((lo+hi)/2); c.z=lo[2]+(hi[2]-lo[2])*.42; rad=Vector((hi-lo)/2); zs=[v.co.z for v in me.vertices]; z0,z1=min(zs),max(zs); isleaf={p.index for p in leaf}; out=[]
    for p in me.polygons:
        L=p.index in isleaf
        for li in p.loop_indices:
            q=me.vertices[me.loops[li].vertex_index].co; k=Vector(col.data[li].color[:3])
            if L: t=max(0,min(1,(k[0]-.36)/.5)); k=Vector((.075,.125,.022)).lerp(Vector((.235,.285,.050)),t)          # deep green to sunlit yellow-green
            elif leafy: k=Vector((.150,.105,.070))*(k[0]/.6)
            elif k[1]>=k[0]: k=Vector((.20*k[0]**1.1,.24*k[1]**1.5,.10*k[2]**1.3))*1.15                                # blades of grass, in the same greens as the moss
            if L:
                d=Vector(((q.x-c.x)/rad.x,(q.y-c.y)/rad.y,(q.z-c.z)/max(rad.z,.1))); n=d.normalized(); r=min(1,d.length); s=max(0,n.dot(SUN)*.75+.25); occ=.34+.66*min(1,r/.8)**1.6; lt=Vector((1.55,1.42,1.10))*s*occ+Vector((.34,.42,.50))*(.55+.45*n.z)*occ
            elif leafy: lt=Vector((1.5,1.35,1.08))*max(0,p.normal.dot(SUN))*.8+Vector((.36,.40,.46)); uv.data[li].uv=WHITE
            else: h=(q.z-z0)/(z1-z0); lt=Vector((1.25,1.18,.95))*(.30+.95*h); uv.data[li].uv=WHITE
            x=[max(0,min(1,(k[i]*lt[i]*hue[i])))**(1/2.2) for i in range(3)]; out.append((*x,1))      # the headset page works in finished screen colours
    for a in list(me.color_attributes): me.color_attributes.remove(a)
    a=me.color_attributes.new('Color','FLOAT_COLOR','CORNER')
    for i,x in enumerate(out): a.data[i].color=x
    me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0
def save(objs,name,**k):
    for q in bpy.data.objects: q.select_set(q in objs)
    bpy.ops.export_scene.gltf(filepath=OUT+name+'.glb',use_selection=True,export_yup=True,export_normals=k.pop('normals',False),export_vertex_color='ACTIVE',export_all_vertex_colors=False,**k); print('OK',name,[(o.name,len(o.data.polygons)) for o in objs],flush=True)
if 'plants' in sys.argv:
    fresh(); keep=[]
    for n,f,leafy,hue in [('treeB','Stylized/SM_GR_Tree_B',1,(1,1,1)),('treeC','Stylized/SM_GR_Tree_C',1,(1,1,1)),('bush','Stylized/SM_GR_LeafBush_A',1,(1,1,1)),('grass','Stylized/SM_GR_Grass',0,(1,1,1)),('tall','Stylized/SM_GR_GrassTall',0,(1,1,1)),('pink','Stylized/SM_GR_Flowers_Pink',0,(1,1,1)),('white','Stylized/SM_GR_Flowers_White',0,(1,1,1)),('blue','Stylized/SM_GR_Flowers_Blue',0,(1,1,1))]:
        o=load(f); settle(o)
        if n.startswith('tree'):                 # trees: a light copy for far away, with fewer but bigger leaf clumps
            import bmesh
            for copy,share,grow,bark in (('_near',.62,1.22,.8),('_far',.20,2.0,.28)):
                q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q); rr=random.Random(5); bm=bmesh.new(); bm.from_mesh(q.data); dead=[]
                for fc in bm.faces:
                    if 'Leaves' not in q.data.materials[fc.material_index].name: continue
                    if rr.random()>share: dead.append(fc); continue
                    m_=fc.calc_center_median(); 
                    for v_ in fc.verts: v_.co=m_+(v_.co-m_)*grow
                bmesh.ops.delete(bm,geom=dead,context='FACES'); bm.to_mesh(q.data); bm.free(); g_=q.vertex_groups.new(name='bark'); ids=sorted({v for p_ in q.data.polygons if 'Bark' in q.data.materials[p_.material_index].name for v in p_.vertices}); g_.add(ids,1,'REPLACE')
                dm=q.modifiers.new('d','DECIMATE'); dm.ratio=bark; dm.vertex_group='bark'; tri(q); bpy.context.view_layer.objects.active=q; bpy.ops.object.modifier_apply(modifier='d'); lit(q,leafy,hue); q.name=n+copy; q.data.name=n+copy; q.data.materials.clear(); keep.append(q)
            bpy.data.objects.remove(o); continue
        tri(o); lit(o,leafy,hue); o.name=n; o.data.name=n; o.data.materials.clear(); keep.append(o)
    # hanging vines: a few strands with small leaves, 6 m long, hanging from 0 downwards
    rnd=random.Random(4); V=[];F=[];C=[]
    def quad(a,b,c,d,col): i=len(V); V.extend([a,b,c,d]); F.append((i,i+1,i+2,i+3)); C.append(col)
    for s in range(6):
        x0,y0=rnd.uniform(-.9,.9),rnd.uniform(-.25,.25); L=rnd.uniform(2.2,6); ph=rnd.random()*6; n=int(L/.5)
        at=lambda t: Vector((x0+math.sin(t*1.3+ph)*.10,y0+math.cos(t*1.1+ph)*.10,-t))
        for i in range(n):
            a,b=at(i*.5),at((i+1)*.5); g=.35+.4*(1-i/n); quad(a+Vector((-.014,0,0)),a+Vector((.014,0,0)),b+Vector((.012,0,0)),b+Vector((-.012,0,0)),(.10*g+.04,.11*g+.03,.03))
            for k in range(3):
                p=a.lerp(b,(k+rnd.random())/3); an=rnd.random()*6.28; out=Vector((math.cos(an),math.sin(an),-.55)).normalized(); w=rnd.uniform(.07,.14)*(1.15-.5*i/n); sd=out.cross(Vector((0,0,1))).normalized()*w*.55; sh=rnd.uniform(.55,1.25)*(.75+.5*max(0,out.dot(SUN)+.3)); c=(.115*sh,.205*sh,.035*sh) if rnd.random()<.85 else (.25*sh,.27*sh,.06*sh); quad(p,p+out*w*.8+sd,p+out*w*2,p+out*w*.8-sd,c)
    me=bpy.data.meshes.new('vine'); me.from_pydata([v[:] for v in V],[],F); u=me.uv_layers.new(name='UVMap'); a=me.color_attributes.new('Color','FLOAT_COLOR','CORNER')
    for p,c in zip(me.polygons,C):
        for li in p.loop_indices: u.data[li].uv=WHITE; a.data[li].color=(*[x**(1/2.2) for x in c],1)
    me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; o=bpy.data.objects.new('vine',me); bpy.context.scene.collection.objects.link(o); tri(o); keep.append(o)
    save(keep,'plants')
    from PIL import Image
    i=Image.open(R+'Stylized/Textures/T_GR_LeafBrush.png').convert('RGBA'); a=np.array(i).astype(np.float32); m=a[...,3]>20; bright=a[...,:3].mean(2); a[...,:3]=np.where(m[...,None],np.clip((a[...,:3]/255)**.75*255,0,255),205); a[...,3]=np.clip(a[...,3]*1.15,0,255); Image.fromarray(a.astype(np.uint8)).resize((1024,1024),Image.LANCZOS).save(OUT+'leaf.webp',quality=90,exact=True)
if 'far' in sys.argv:
    fresh(); keep=[]
    for n in ['cragA0','cragB0','cragA1','cragB1','hangA0','hangB0','hangB1','hangC0']:
        bpy.ops.import_scene.gltf(filepath=f'/home/claude/web/out2/{n}.glb')
        for o in list(bpy.context.selected_objects):
            if o.type!='MESH' or '_col' in o.name: bpy.data.objects.remove(o); continue
            settle(o); bpy.context.view_layer.objects.active=o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.object.mode_set(mode='OBJECT'); d=o.modifiers.new('d','DECIMATE'); d.ratio=.2; d.delimit={'UV'}; bpy.ops.object.modifier_apply(modifier='d'); o.name=n+'_far'; o.data.materials.clear(); keep.append(o)
    save(keep,'far',normals=True)
if 'blade' in sys.argv:
    fresh(); o=load('Weapons/v3/SM_ODMSword'); settle(o)
    for q in list(bpy.data.objects):
        if q is not o: bpy.data.objects.remove(q)
    bpy.context.view_layer.objects.active=o; d=o.modifiers.new('d','DECIMATE'); d.ratio=.36; bpy.ops.object.modifier_apply(modifier='d'); o.name='blade'; o.data.materials.clear(); save([o],'blade',normals=True)
    from PIL import Image
    for a,b in [('Colour','c'),('Normal','n'),('ORM','r')]: Image.open(R+f'Weapons/v3/T_ODMSword_{a}.png').convert('RGB').resize((1024,1024),Image.LANCZOS).save(OUT+f'blade_{b}.jpg',quality=90)
