# slim.py - lighter copies of the hands, sleeves and blades (they are on screen in every single frame, twice), and far-away copies of every rock
import bpy,sys,os
W='/home/claude/web/'; A=W+'site/a/'
def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True)
def less(o,tris):
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); bm.to_mesh(o.data); bm.free(); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))          # weld the seams first, or the surface tears
    if o.data.has_custom_normals: o.data.free_normals_split() if hasattr(o.data,'free_normals_split') else None
    bpy.context.view_layer.objects.active=o; n=len(o.data.polygons)
    if n>tris: d=o.modifiers.new('d','DECIMATE'); d.ratio=tris/n; bpy.ops.object.modifier_apply(modifier='d')
    print(o.name,n,'->',len(o.data.polygons))
def save(f,**k): bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=f,use_selection=True,export_yup=True,export_normals=True,**k)
if 'hands' in sys.argv:
    for f,T in(('arms',dict(fist=2600,forearm=1700,upper=500)),('blade',dict(SM_ODMSword=3000))):
        src=W+'old/'+f+'.glb'; os.path.exists(src) or os.system(f'cp {A}{f}.glb {src}'); fresh(); bpy.ops.import_scene.gltf(filepath=src)
        for o in list(bpy.data.objects):
            if o.type=='MESH': less(o,next((v for k,v in T.items() if o.name.startswith(k) or o.data.name.startswith(k)),2000)); o.data.materials.clear()
        save(W+'models/'+f+'.glb')
if 'far' in sys.argv:
    fresh(); import glob
    for g in sorted(glob.glob(W+'out3/*.glb')):
        n=os.path.basename(g)[:-4]; old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g)
        for o in [o for o in bpy.data.objects if o not in old]:
            if o.type!='MESH' or '_col' in o.name: bpy.data.objects.remove(o); continue
            less(o,3000 if n in('arch0','twist0') else 1000); o.name=n+'_far'; o.data.materials.clear()
    save(W+'models/far.glb')
