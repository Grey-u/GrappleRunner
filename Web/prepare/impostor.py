# impostor.py - photographs each tree once, so that trees far away can be a flat picture (4 triangles instead of 1,500). Run after bible.py
import bpy, numpy as np, math, json
from PIL import Image
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; bpy.ops.import_scene.gltf(filepath='/home/claude/web/models/bible.glb'); at=np.load('/home/claude/web/out3/bible_c.npy'); A=at.astype(np.float32)/255
im=bpy.data.images.new('a',A.shape[1],A.shape[0],alpha=True); im.pixels.foreach_set(A[::-1].ravel()); im.update(); m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=1; i=t.nodes.new('ShaderNodeTexImage'); i.image=im; vc=t.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Color'; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; t.links.new(i.outputs[0],mx.inputs[6]); t.links.new(vc.outputs[0],mx.inputs[7]); t.links.new(mx.outputs[2],b.inputs[0]); t.links.new(i.outputs[1],b.inputs['Alpha'])
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=1.3; l=bpy.data.lights.new('s','SUN'); l.energy=3; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.6,-.4,0); S.collection.objects.link(lo); ca=bpy.data.cameras.new('c'); ca.type='ORTHO'; c=bpy.data.objects.new('c',ca); S.collection.objects.link(c); S.camera=c
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.transparent_max_bounces=48; S.render.film_transparent=True; S.view_settings.view_transform='Standard'; S.render.resolution_x=S.render.resolution_y=256; S.render.image_settings.color_mode='RGBA'
for o in bpy.data.objects:
    if o.type=='MESH': o.data.materials.clear(); o.data.materials.append(m); o.hide_render=True
out={}; bx,by=2*1024+512,3*1024+512          # the free corner of square 14
for k,n in enumerate(('bark','rubber','honey','ahue')):
    obs=[o for o in bpy.data.objects if o.name in(n,n+'_L')]; lo_=np.min([np.min(np.array([o.matrix_world@__import__('mathutils').Vector(q) for q in o.bound_box]),0) for o in obs],0); hi=np.max([np.max(np.array([o.matrix_world@__import__('mathutils').Vector(q) for q in o.bound_box]),0) for o in obs],0); size=max(hi[2]-max(lo_[2],-1),hi[0]-lo_[0])*1.03
    for o in obs: o.hide_render=False
    z0=max(lo_[2],-1); ca.ortho_scale=size; c.location=((lo_[0]+hi[0])/2,-80,z0+size/2); c.rotation_euler=(math.pi/2,0,0); S.render.filepath=f'/tmp/im_{n}.png'; bpy.ops.render.render(write_still=True)
    for o in obs: o.hide_render=True
    p=np.array(Image.open(S.render.filepath).convert('RGBA')).astype(np.float32); al=p[...,3:]/255; rgb=p[...,:3]; import cv2; fillc=cv2.blur(rgb*al,(31,31))/np.maximum(cv2.blur(al[...,0],(31,31))[...,None],.01); rgb=np.where(al>.5,rgb,fillc); q=np.dstack([rgb,p[...,3]]).clip(0,255).astype(np.uint8); x,y=bx+(k%2)*256,by+(k//2)*256; at[y:y+256,x:x+256]=q; out[n]=dict(size=round(float(size),2),y=round(float(z0),2),uv=[x/4096,1-(y+256)/4096,256/4096]); print(n,out[n])
np.save('/home/claude/web/out3/bible_c.npy',at); j=json.load(open('/home/claude/web/site/a/bible.json')); j['cards']=out; json.dump(j,open('/home/claude/web/site/a/bible.json','w'))
