# pines.py - gnarled mountain pines and junipers for the cliffs, made from nothing: a bent trunk, flat layers of branches,
# and cards painted with real-looking needles. Two copies of each: one for close up, a light one for far away.
import bpy, math, sys, random, numpy as np
from mathutils import Vector as V
from PIL import Image, ImageDraw, ImageFilter
OUT='/home/claude/web/site/a/'; SUN=V((-.50,.55,.67)).normalized()
def needles():
    S=2; N=1024*S; im=Image.new('RGBA',(N,N),(0,0,0,0)); h=N//2; rnd=random.Random(7)
    for c,(ox,oy) in enumerate([(0,0),(h,0),(0,h)]):
        cell=Image.new('RGBA',(h,h),(0,0,0,0)); d=ImageDraw.Draw(cell); base=(h*.5,h*.98); twigs=[]
        for k in range(15+c*2):                     # twigs fan out from the bottom middle
            a=math.radians(rnd.uniform(-80,80)); L=h*rnd.uniform(.52,.80)*(1-.30*abs(a)/1.4); p=[base]; aa=a*.72; n=12
            for i in range(n): aa+=(a*1.12-aa)*.22+rnd.uniform(-.06,.06); p.append((p[-1][0]+math.sin(aa)*L/n,p[-1][1]-math.cos(aa)*L/n))
            twigs.append(p)
        for layer in range(3):                      # far needles dark, near needles light
            for p in twigs:
                for i in range(2,len(p)):
                    x0,y0=p[i-1]; x1,y1=p[i]; t=i/(len(p)-1); dr=math.atan2(x1-x0,-(y1-y0))
                    if layer==1: d.line([p[i-1],p[i]],fill=(64,48,36,255),width=int(7*S*(1.15-t)))
                    for m in range(int(11+9*t)):
                        q=rnd.random(); x=x0+(x1-x0)*q; y=y0+(y1-y0)*q; an=dr+rnd.choice((-1,1))*math.radians(rnd.uniform(12,72)); ln=S*rnd.uniform(24,46)*(1.05-.25*t); xe,ye=x+math.sin(an)*ln,y-math.cos(an)*ln; lum=(.34,.62,.95)[layer]*rnd.uniform(.72,1.2)*(.70+.45*t); col=(int(min(255,108*lum+14*layer)),int(min(255,150*lum+10*layer)),int(min(255,92*lum+4*layer)),255); d.line([(x,y),(xe,ye)],fill=col,width=int(S*rnd.choice((2,2.5,3))))
        im.paste(cell,(ox,oy))
    a=np.array(im.resize((1024,1024),Image.LANCZOS)).astype(np.float32)
    # bark, bottom right: long plates with dark cracks
    n=512; r=np.random.default_rng(4); f=np.fft.fftfreq(n)*n; KX,KY=np.meshgrid(f,f); k=np.hypot(KX,KY*3.2); k[0,0]=1
    def nz(p,lo,hi): x=np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*k**-p*((k>lo)&(k<hi)))); return x/x.std()
    b=nz(1.25,5,70); cr=np.exp(-(np.abs(b)/.28)**2); g=.62+.13*nz(.9,10,200)-.42*cr; g=np.clip(g,.12,1); bark=np.stack([g*178,g*146,g*120],-1); a[512:,512:,:3]=bark; a[512:,512:,3]=255
    m=a[...,3]>8; bl=np.array(Image.fromarray(np.where(m[...,None],a[...,:3],0).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32); w=np.array(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32)/255; fill=bl/np.maximum(w,.02)[...,None]; a[...,:3]=np.where(m[...,None],a[...,:3],np.where(w[...,None]>.02,fill,(50,72,44)))       # colour behind the gaps, so edges never go white
    Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA').save(OUT+'pine.webp',quality=92,exact=True)
class Mesh:
    def __init__(s): s.v=[]; s.f=[]; s.uv=[]; s.c=[]
    def tube(s,path,rad,sides,shade):               # bark wrapped round a bent line
        rings=[]; L=0
        for i,p in enumerate(path):
            t=(path[min(i+1,len(path)-1)]-path[max(i-1,0)]).normalized(); u=t.cross(V((.31,.9,.2))).normalized(); w=t.cross(u); rings.append([p+(u*math.cos(a)+w*math.sin(a))*rad[i]*(1+.13*math.sin(a*3+i*1.7)) for a in [2*math.pi*k/sides for k in range(sides)]]+[t])
        for i in range(len(path)-1):
            for k in range(sides):
                a,b,c,d=rings[i][k],rings[i][(k+1)%sides],rings[i+1][(k+1)%sides],rings[i+1][k]; n=(b-a).cross(d-a).normalized(); li=max(0,n.dot(SUN)); l=(.34+.70*li)*shade+.06*max(0,n.z); j=len(s.v); s.v+=[a,b,c,d]; s.f.append((j,j+1,j+2,j+3)); u0,u1=.505+.49*(k/sides),.505+.49*((k+1)/sides); y0,y1=(.01,.49) if i%2 else (.49,.01); s.uv+=[(u0,y0),(u1,y0),(u1,y1),(u0,y1)]; s.c+=[(min(1,l*1.0),min(1,l*.98),min(1,l*1.02))]*4
    def card(s,base,along,wide,size,cell,lo,hi):
        ox,oy=[(0,.5),(.5,.5),(0,0)][cell]; j=len(s.v); s.v+=[base-wide*size*.5,base+wide*size*.5,base+wide*size*.5+along*size,base-wide*size*.5+along*size]; s.f.append((j,j+1,j+2,j+3)); e=.004; s.uv+=[(ox+e,oy+e),(ox+.5-e,oy+e),(ox+.5-e,oy+.5-e),(ox+e,oy+.5-e)]; s.c+=[lo,lo,hi,hi]
    def done(s,name):
        me=bpy.data.meshes.new(name); me.from_pydata([x[:] for x in s.v],[],s.f); u=me.uv_layers.new(name='UVMap'); a=me.color_attributes.new('Color','FLOAT_COLOR','CORNER')
        for p in me.polygons:
            for li in p.loop_indices: vi=me.loops[li].vertex_index; u.data[li].uv=s.uv[vi]; a.data[li].color=(*s.c[vi],1)
        me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); m=o.modifiers.new('t','TRIANGULATE'); bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='t'); return o
def pad(M,r,c,R,n,size,tree_c,tree_r,far):          # one flat cloud of needles
    for i in range(n):
        a=r.uniform(0,6.283); rr=R*math.sqrt(r.random())*.75; b=c+V((math.cos(a)*rr,math.sin(a)*rr,r.uniform(-.10,.16)*R)); out=V((math.cos(a),math.sin(a),0)); up=r.uniform(.25,1.15); al=(out*(1.0 if i%3 else .45)+V((0,0,up))+V((r.uniform(-.3,.3),r.uniform(-.3,.3),0))).normalized(); w=al.cross(V((r.uniform(-.4,.4),r.uniform(-.4,.4),1))).normalized()
        n_=(out*(rr/R)*.9+V((0,0,.9))).normalized(); sun=max(0,n_.dot(SUN)*.8+.2); dep=min(1,(b-tree_c).length/tree_r); h=.5+.5*max(-1,min(1,(b.z-c.z)/(R*.2))); li=(.20+.95*sun)*(.42+.58*dep); hi=(min(1,li*1.06),min(1,li*1.0),min(1,li*.80)); lo=tuple(x*(.34+.22*h) for x in hi); M.card(b-al*size*.18,al,w,size*r.uniform(.85,1.2),r.randrange(3),lo,hi)
def pine(seed,H,lean,pads,far,r0,bare=.34,spread=1.,sizec=.95):
    r=random.Random(seed); M=Mesh(); n=6 if far else 13; p=V((0,0,-.35)); path=[p.copy()]; d=V((lean*.55,0,1)).normalized(); w=r.uniform(0,6)
    for i in range(1,n): t=i/(n-1); d=(d+V((lean*(.55-t*.9)+.62*math.sin(t*7+w)*.5,.66*math.sin(t*6+w*2)*.5,.42))*(.55 if not far else 1.1)*(13/n)*.45).normalized(); p=p+d*(H+.35)/(n-1); path.append(p.copy())
    rad=[r0*(1-.86*(i/(n-1))**.8)*(1.45 if i==0 else 1) for i in range(n)]; M.tube(path,rad,5 if far else 8,.95)
    at=lambda t: path[int(t*(n-1))].lerp(path[min(n-1,int(t*(n-1))+1)],t*(n-1)%1); tc=at(.62); tr=H*.48*spread
    for k in range(pads):
        t=bare+(1-bare)*(k+.5)/pads; a=k*2.39996+w+r.uniform(-.35,.35); L=H*spread*(.46-.30*(t-bare)/(1-bare))*r.uniform(.72,1.18); q=at(t); dr=V((math.cos(a),math.sin(a),r.uniform(-.02,.26))).normalized(); bp=[q.copy()]; m=3 if far else 6
        for i in range(1,m): dr=(dr+V((r.uniform(-.16,.16),r.uniform(-.16,.16),.05))).normalized(); bp.append(bp[-1]+dr*L/(m-1))
        M.tube(bp,[r0*.34*(1-t*.55)*(1-.82*i/(m-1)) for i in range(m)],3 if far else 5,.62)
        for u,sc in ((1,1.),(.62,.78)) if not far else ((.86,1.12),): x=bp[int(u*(m-1))]; pad(M,r,x+V((0,0,.08)),L*.44*sc,(6 if far else 15),sizec*(1.5 if far else 1.)*sc*(H/8)**.4,tc,tr,far)
    pad(M,r,path[-1],H*.13*spread,5 if far else 16,sizec*(1.5 if far else .95)*(H/8)**.4,tc,tr,far); return M
def shrub(seed,far=False):
    r=random.Random(seed); M=Mesh()
    for k in range(5): a=k*1.26+r.random(); c=V((math.cos(a)*.42,math.sin(a)*.42,.20+r.random()*.18)); pad(M,r,c,.46,7,.62,V((0,0,.1)),.9,False)
    pad(M,r,V((0,0,.42)),.42,8,.62,V((0,0,.1)),.9,False); return M
bpy.ops.wm.read_factory_settings(use_empty=True); needles(); objs=[]
for name,far in (('treeB_near',0),('treeB_far',1)): objs.append(pine(3,9.,.25,11,far,.27).done(name))
for name,far in (('treeC_near',0),('treeC_far',1)): objs.append(pine(8,5.6,1.15,8,far,.19,bare=.42,spread=1.25,sizec=1.0).done(name))
objs.append(shrub(5).done('bush'))
for o in objs: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT+'pines.glb',use_selection=True,export_yup=True,export_normals=False,export_vertex_color='ACTIVE',export_all_vertex_colors=False); print('OK',[(o.name,len(o.data.polygons)) for o in objs])
# a quick photo of them, drawn just as the headset draws them
if 'look' in sys.argv:
    S=bpy.context.scene; m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(OUT+'pine.webp'); vc=t.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Color'; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; i.image.colorspace_settings.name='Non-Color'; t.links.new(i.outputs[0],mx.inputs[6]); t.links.new(vc.outputs[0],mx.inputs[7]); g=t.nodes.new('ShaderNodeGamma'); g.inputs[1].default_value=2.2; t.links.new(mx.outputs[2],g.inputs[0]); e=t.nodes.new('ShaderNodeEmission'); t.links.new(g.outputs[0],e.inputs[0]); tr=t.nodes.new('ShaderNodeBsdfTransparent'); mm=t.nodes.new('ShaderNodeMixShader'); mt=t.nodes.new('ShaderNodeMath'); mt.operation='GREATER_THAN'; mt.inputs[1].default_value=.4; t.links.new(i.outputs[1],mt.inputs[0]); t.links.new(mt.outputs[0],mm.inputs[0]); t.links.new(tr.outputs[0],mm.inputs[1]); t.links.new(e.outputs[0],mm.inputs[2]); o_=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(mm.outputs[0],o_.inputs[0])
    for k,o in enumerate(objs): o.data.materials.append(m); o.location=(0,-k*8.5,0)
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.55,.75,1); ca=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',ca); S.collection.objects.link(co); S.camera=co; co.location=(-34,-16.5,5.5); co.rotation_euler=(V((0,-16.5,4))-co.location).to_track_quat('-Z','Y').to_euler(); ca.lens=34
    S.render.engine='CYCLES'; S.cycles.samples=10; S.cycles.transparent_max_bounces=40; S.view_settings.view_transform='Standard'; S.render.resolution_x=1700; S.render.resolution_y=560; S.render.filepath='/tmp/pines.png'; bpy.ops.render.render(write_still=True)
