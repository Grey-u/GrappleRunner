# biomes.py - the plants, stones and ground of the new biomes. Plant names come from Grey's art bible.
#   Burning Sands: saxaul bones (bare bleached trees), salt roses, broken columns      Ember Reach: lava ohia, obsidian agave, basalt pillars
#   Frost: icicles and ice crystals      Glowing Night: giant mushrooms
# HOW TO READ IT: each function builds one thing out of simple shapes. "Solid" things carry their colour on every corner, and in the
# spare picture slot (uv) they carry two numbers: how much that corner glows, and how icy it is.
import bpy, math, random, sys, numpy as np
from mathutils import Vector as V, Matrix as M
from PIL import Image, ImageDraw, ImageFilter
import pines; OUT=pines.OUT
def ground():                                       # one picture, three grounds: red = hot lava, green = lava crust, blue = sand dunes
    from scipy.spatial import cKDTree; N=1024; r=np.random.default_rng(5); f=np.fft.fftfreq(N)*N; KX,KY=np.meshgrid(f,f); k0=np.hypot(KX,KY); k0[0,0]=1; X,Y=np.meshgrid(np.arange(N),np.arange(N))
    def nz(p,lo,hi,sx=1,sy=1): k=np.hypot(KX*sx,KY*sy); k[0,0]=1; x=np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((N,N)))*k**-p*((k>=lo)&(k<hi)))); return x/x.std()
    import cv2; W=lambda a,dx,dy: cv2.remap(np.tile(a,(3,3)).astype(np.float32),(X+dx+N).astype(np.float32),(Y+dy+N).astype(np.float32),cv2.INTER_LINEAR)
    def cells(n): P=r.random((n,2))*N; P=np.concatenate([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]); d,_=cKDTree(P).query(np.c_[X.ravel(),Y.ravel()],k=2); return (d[:,1]-d[:,0]).reshape(N,N)
    a,b=nz(1.7,2,30),nz(1.7,2,30); big=W(cells(34),a*22,b*22); small=W(cells(210),b*9,a*9); pool=np.clip(nz(1.9,1.5,9)-.55,0,2)
    heat=np.exp(-(big/11.)**1.1)*1.0+np.exp(-(small/4.)**1.1)*.42+pool*.75; heat=np.clip(heat-.10*np.clip(nz(1.,8,120),-1,2),0,1.25)/1.25
    h=.5*nz(1.2,6,200)+.35*nz(1.3,3,90,5,1)+np.clip(big/40,0,1)+.5*np.clip(small/16,0,1); gx,gy=np.roll(h,-1,1)-np.roll(h,1,1),np.roll(h,-1,0)-np.roll(h,1,0); crust=np.clip(.42-.55*gx-.55*gy,0,1)*(.5+.5*np.clip(small/12,0,1))
    # dunes: long curved ridges, gentle on the windward side and steep on the other, with small ripples on top
    sa,sb=nz(2.4,1.2,7),nz(2.4,1.2,9); u=(Y/N*5+.42*sa+.16*sb+.30*np.sin(2*np.pi*X/N))%1; d=np.where(u<.74,(u/.74)**1.25,1-(u-.74)/.26); amp=.55+.45*np.clip(sb*.4+.5,0,1); dh=cv2.GaussianBlur(np.tile((d*amp),(3,3)).astype(np.float32),(0,0),5)[N:2*N,N:2*N]; rip=.018*np.sin((Y*1.0+sa*30+X*.25)*2*np.pi/ (N/96.)); dg=(np.roll(dh,-2,0)-np.roll(dh,2,0))*17+(np.roll(dh,-2,1)-np.roll(dh,2,1))*7+(np.roll(rip,-1,0)-np.roll(rip,1,0))*9
    dune=np.clip(.60+dg*.55+.03*nz(.6,60,400),.06,1); Image.fromarray((np.clip(np.stack([heat,crust,dune],-1),0,1)*255).astype(np.uint8)).save(OUT+'ground.webp',quality=92,method=5)
def leaves():                                       # lava ohia: silver leaves that throw the heat back, and crimson brush flowers
    S=2; N=1024*S; im=Image.new('RGBA',(N,N),(0,0,0,0)); h=N//2; rnd=random.Random(3)
    for c,(ox,oy,fl) in enumerate([(0,0,9),(h,0,0),(0,h,4)]):
        cell=Image.new('RGBA',(h,h),(0,0,0,0)); d=ImageDraw.Draw(cell); tw=[]
        for k in range(12):
            a=math.radians(rnd.uniform(-78,78)); L=h*rnd.uniform(.50,.80)*(1-.28*abs(a)/1.4); p=[(h*.5,h*.98)]; aa=a*.7
            for i in range(10): aa+=(a*1.1-aa)*.25+rnd.uniform(-.07,.07); p.append((p[-1][0]+math.sin(aa)*L/10,p[-1][1]-math.cos(aa)*L/10))
            tw.append(p); d.line(p,fill=(70,56,48,255),width=9)
        for layer in range(3):
            for p in tw:
                for i in range(1,len(p)):
                    for m in range(4):
                        x,y=p[i]; an=rnd.uniform(0,6.28); ln=S*rnd.uniform(17,27); w=ln*.36; l=(.42,.70,1.0)[layer]*rnd.uniform(.75,1.15); col=(int(min(255,158*l)),int(min(255,178*l)),int(min(255,156*l)),255); ax,ay=math.sin(an),-math.cos(an); q=[(x+ax*ln*t+ay*w*s*math.sin(math.pi*t),y+ay*ln*t-ax*w*s*math.sin(math.pi*t)) for s,ts in((1,[0,.25,.5,.75,1]),(-1,[.75,.5,.25])) for t in ts]; d.polygon(q,fill=col); d.line([(x,y),(x+ax*ln,y+ay*ln)],fill=tuple(int(v*.72) for v in col[:3])+(255,),width=2)
        for m in range(fl):
            p=rnd.choice(tw); x,y=p[rnd.randrange(5,len(p))]; R=S*rnd.uniform(26,38)
            for k in range(130): an=rnd.uniform(0,6.28); ln=R*rnd.uniform(.55,1); l=rnd.uniform(.6,1.1); d.line([(x,y),(x+math.cos(an)*ln,y+math.sin(an)*ln)],fill=(int(min(255,205*l)),int(30*l),int(38*l),255),width=3)
        im.paste(cell,(ox,oy))
    a=np.array(im.resize((1024,1024),Image.LANCZOS)).astype(np.float32); n=512; r=np.random.default_rng(9); f=np.fft.fftfreq(n)*n; KX,KY=np.meshgrid(f,f); k=np.hypot(KX,KY*6); k[0,0]=1; g=np.real(np.fft.ifft2(np.fft.fft2(r.standard_normal((n,n)))*k**-1.15*((k>4)&(k<240)))); g/=g.std(); g=np.clip(.70+.16*g-.30*np.exp(-(np.abs(g)/.16)**2),.15,1)
    a[512:,512:,:3]=np.stack([g*232,g*222,g*208],-1); a[512:,512:,3]=255; m=a[...,3]>8; B=lambda z: np.array(Image.fromarray(z.astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32); bl=B(np.where(m[...,None],a[...,:3],0)); w=B(m*255.)/255; a[...,:3]=np.where(m[...,None],a[...,:3],np.where(w[...,None]>.02,bl/np.maximum(w,.02)[...,None],(110,124,108))); Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA').save(OUT+'ohia.webp',quality=92,exact=True)
class Solid:                                        # things made of stone, ice or flesh
    def __init__(s): s.v=[]; s.f=[]; s.c=[]; s.g=[]
    def add(s,vs,fs,col,glow=0.,ice=0.):
        j=len(s.v); s.v+=[V(x) for x in vs]; s.f+=[tuple(i+j for i in f) for f in fs]; n=len(vs); col=col if isinstance(col,list) else [col]*n; s.c+=col; s.g+=[(g if isinstance(glow,list) else glow,ice) for g in (glow if isinstance(glow,list) else [glow]*n)]
    def lathe(s,prof,n,at=V((0,0,0)),rot=M.Identity(3),col=(1,1,1),glow=0.,ice=0.,wob=lambda a,i:1.,cap=True):
        vs=[]; cs=[]; gs=[]
        for i,(r,z) in enumerate(prof):
            for k in range(n): a=2*math.pi*k/n; q=r*wob(a,i); vs.append(at+rot@V((math.cos(a)*q,math.sin(a)*q,z))); cs.append(col(i/(len(prof)-1)) if callable(col) else col); gs.append(glow(i/(len(prof)-1)) if callable(glow) else glow)
        fs=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(prof)-1) for k in range(n)]
        if cap: fs.append(tuple((len(prof)-1)*n+k for k in range(n)))
        s.add(vs,fs,cs,gs,ice)
    def done(s,name,smooth=True,angle=.7):
        me=bpy.data.meshes.new(name); me.from_pydata([x[:] for x in s.v],[],s.f); u=me.uv_layers.new(name='UVMap'); a=me.color_attributes.new('Color','FLOAT_COLOR','CORNER')
        for p in me.polygons:
            p.use_smooth=smooth
            for li in p.loop_indices: i=me.loops[li].vertex_index; u.data[li].uv=(s.g[i][0],1-s.g[i][1]); a.data[li].color=(*s.c[i],1)
        me.color_attributes.active_color_index=0; me.color_attributes.render_color_index=0; o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.select_set(True)
        if smooth: me.set_sharp_from_angle(angle=angle)
        m=o.modifiers.new('t','TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t'); o.select_set(False); return o
E3=lambda x,y,z: (M.Rotation(z,3,'Z')@M.Rotation(y,3,'Y')@M.Rotation(x,3,'X'))
def basalt(seed):                                   # six-sided pillars, the way lava cracks when it cools slowly
    r=random.Random(seed); S=Solid(); R=.40
    for q in range(-3,4):
        for w in range(-3,4):
            x=R*1.74*(q+w*.5); y=R*1.5*w; d=math.hypot(x,y)
            if d>1.75+r.uniform(-.3,.3): continue
            h=max(.35,(3.4-1.45*d)*r.uniform(.72,1.18)); l=r.uniform(.8,1.15); base=(.30*l,.285*l,.30*l); S.lathe([(R*.985,-.5),(R*.985,h-.04),(R*.90,h)],6,V((x,y,0)),E3(r.uniform(-.03,.03),r.uniform(-.03,.03),math.pi/6),lambda t,b=base: tuple(v*(.30+.95*t) for v in b))
    return S
def column(seed,kind):                              # a broken stone column, standing or lying, with grooves down its sides
    r=random.Random(seed); S=Solid(); st=(.62,.52,.40); wob=lambda a,i: 1-.055*(.5+.5*math.cos(a*12)); sh=lambda t: tuple(v*(.55+.5*min(1,t*3)) for v in st)
    def one(at,rot,H,cap,brk):
        n=36; prof=[(.60,0),(.62,.10),(.54,.18),(.50,.30)]+[(.50-.06*i/8,.30+(H-.30)*i/8) for i in range(1,9)]; S.lathe(prof,n,at,rot,sh,0,0,wob)
        if brk:                                     # the broken top: uneven, higher on one side
            j=len(S.v)-n
            for k in range(n): a=2*math.pi*k/n; S.v[j+k]=at+rot@V((math.cos(a)*.44,math.sin(a)*.44,H-.35+.42*math.cos(a+1.1)+r.uniform(-.14,.14)))
        if cap: S.lathe([(.44,H),(.52,H+.10),(.66,H+.26)],n,at,rot,st); b=.70; S.add([at+rot@V((x*b,y*b,H+z)) for z in(.26,.50) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],st)
        b=.74; S.add([at+rot@V((x*b,y*b,z)) for z in(-.45,.02) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],tuple(v*.8 for v in st))
    I=M.Identity(3)
    if kind=='one': one(V((0,0,0)),E3(.05,-.07,0),4.6,False,True)
    else:                                           # a gateway: two whole columns, a cracked beam, and a fallen drum in front
        one(V((0,-1.7,0)),E3(.02,0,0),4.8,True,False); one(V((0,1.7,0)),E3(-.03,.02,.3),4.8,True,False); z=5.30; y0,y1=-2.7,1.1; S.add([(x*.62,y,z+k) for k in(0,.72) for x,y in((-1,y0),(1,y0),(1,y1+.3),(-1,y1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],tuple(v*.95 for v in st)); S.lathe([(.50,-.7),(.49,.7)],36,V((1.7,.5,.40)),E3(math.pi/2,.2,.7),tuple(v*.9 for v in st),0,0,wob); S.add([V((1.7,.5,.40))+E3(math.pi/2,.2,.7)@V((math.cos(a)*.5,math.sin(a)*.5,-.7)) for a in [2*math.pi*k/12 for k in range(12)]],[tuple(range(12))[::-1]],tuple(v*.9 for v in st))
    return S
def icicles(seed):
    r=random.Random(seed); S=Solid()
    for k in range(9): a=r.uniform(0,6.28); d=r.uniform(0,.75); L=r.uniform(.7,2.9)*(1.1-d*.7); w=L*.075+.05; S.lathe([(w*1.5,.25),(w*1.05,0),(w*.86,-L*.28),(w*.60,-L*.55),(w*.30,-L*.82),(.004,-L)],7,V((math.cos(a)*d,math.sin(a)*d,0)),E3(r.uniform(-.05,.05),r.uniform(-.05,.05),r.random()),lambda t: (.58+.25*t,.76+.16*t,.90+.08*t),.10,1.,lambda a,i: 1+.10*math.sin(a*3+i*2),False)
    S.f=[f[::-1] for f in S.f]; return S
def crystals(seed):
    r=random.Random(seed); S=Solid()
    for k in range(9): a=k*.7+r.random()*.5; d=r.uniform(.05,.55); L=r.uniform(.6,2.2)*(1.2-d); w=.10+L*.085; S.lathe([(w*.8,-.3),(w,L*.72),(.01,L)],6,V((math.cos(a)*d,math.sin(a)*d,0)),E3(-math.sin(a)*d*.9,math.cos(a)*d*.9,r.random()),lambda t: (.30+.45*t,.56+.34*t,.80+.18*t),lambda t: .18+.40*t,1.,cap=False)
    return S
def shroom(seed):                                   # giant mushrooms, lit from underneath by their own gills
    r=random.Random(seed); S=Solid()
    for x,y,H,R in((0,0,2.7,1.25),(.95,.5,1.55,.72),(-.7,.75,1.05,.50),(.25,-.95,.75,.38)):
        t=E3(r.uniform(-.12,.12),r.uniform(-.12,.12),0); at=V((x,y,0)); S.lathe([(.17*R+.06,-.25),(.13*R+.04,H*.25),(.10*R+.03,H*.65),(.13*R+.03,H*.97)],9,at,t,lambda t: (.34+.14*t,.37+.15*t,.38+.14*t),lambda t: .10+.35*t*t,cap=False)
        S.lathe([(.14*R,H*.97),(.60*R,H*.93),(.96*R,H*.90)],22,at,t,(.30,.78,.76),lambda t: 1.-.25*t,cap=False,wob=lambda a,i: 1+(.05 if i==2 else 0)*math.sin(a*5)); S.lathe([(.96*R,H*.90),(1.0*R,H*.96),(.86*R,H*1.10),(.58*R,H*1.20+.06*R),(.26*R,H*1.24+.10*R),(.01,H*1.25+.11*R)],22,at,t,lambda t: (.13+.16*(1-t),.17+.20*(1-t),.24+.19*(1-t)),lambda t: .30*(1-t)**2,cap=False,wob=lambda a,i: 1+(.05 if i<2 else .02)*math.sin(a*5))
    return S
def agave(seed,salt=False):                         # obsidian agave: every leaf edge is real glass. Salt rose: hard white petals
    r=random.Random(seed); S=Solid(); n=15 if salt else 27
    for k in range(n):
        a=k*2.39996; t=k/n; L=(.55 if salt else 1.15)*(1.05-.55*t)*r.uniform(.85,1.12); w=(.26 if salt else .085)*(1-.3*t); el=(.25+.95*t); d=V((math.cos(a),math.sin(a),0)); sd=V((-d.y,d.x,0)); p=d*.05; vs=[]; cs=[]; gs=[]; e=el
        for i in range(5):
            u=i/4; ww=w*((math.sin(math.pi*min(1,.18+u*.62)) if salt else (1-u**2.2)*(.55+.45*min(1,u*5)))+.02); up=V((-d.x*math.sin(e),-d.y*math.sin(e),math.cos(e))); vs+=[p-sd*ww+up*ww*.35,p-up*ww*.15,p+sd*ww+up*ww*.35]; c=(.80,.76,.72) if salt else (.030+.02*u,.030+.02*u,.042+.03*u); ed=(.95,.93,.90) if salt else (.28,.34,.46); cs+=[ed,tuple(v*(.55+.45*u) for v in c),ed]; gs+=[0.,0.,0.]; p=p+(d*math.cos(e)+V((0,0,1))*math.sin(e))*L/4; e+=(-.10 if salt else .07)
        S.add(vs,[q for i in range(4) for q in((i*3,i*3+1,i*3+4,i*3+3),(i*3+1,i*3+2,i*3+5,i*3+4))],cs,gs,0. if salt else .9)
    return S
def bone(seed,far):                                 # saxaul bones: a dead tree, twisted and bleached by a century of sun
    r=random.Random(seed); T=pines.Mesh()
    def grow(p,d,L,w,depth):
        n=3 if far else 5; path=[p.copy()]; q=d.copy()
        for i in range(n): q=(q+V((r.uniform(-.42,.42),r.uniform(-.42,.42),r.uniform(-.10,.26)))).normalized(); path.append(path[-1]+q*L/n)
        T.tube(path,[w*(1-.55*i/n) for i in range(n+1)],3 if far else (7 if depth==0 else 4 if depth<3 else 3),1.15-.1*depth)
        if depth<(2 if far else 3):
            for k in range(3 if depth else 4): j=r.randrange(max(1,n//2),n+1); a=r.uniform(0,6.28); grow(path[j],(q*.6+V((math.cos(a),math.sin(a),r.uniform(.05,.6)))).normalized(),L*r.uniform(.48,.72),w*.46*(1-.2*k/3),depth+1)
    grow(V((0,0,-.3)),V((.25,.1,1)).normalized(),2.3,.21,0); return T
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); ground(); leaves(); leaf=[]; solid=[]
    for name,far in(('ohia_near',0),('ohia_far',1)):
        T=pines.pine(21,5.4,.55,9,far,.20,bare=.40,spread=1.15,sizec=.95); T.c=[tuple(v*.42 for v in c) if u[0]>.5 and u[1]<.5 else c for c,u in zip(T.c,T.uv)]; leaf.append(T.done(name))            # a trunk blackened by heat
    for name,far in(('bone_near',0),('bone_far',1)): leaf.append(bone(4,far).done(name))
    solid=[basalt(2).done('basalt',False),column(3,'one').done('column'),column(5,'gate').done('gate'),icicles(6).done('icicle'),crystals(7).done('crystal',False),shroom(8).done('shroom'),agave(9).done('agave'),agave(10,True).done('salt')]
    for objs,f,n in((leaf,'hotplants',False),(solid,'props',True)):
        bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.ops.export_scene.gltf(filepath='/home/claude/web/models/'+f+'.glb',use_selection=True,export_yup=True,export_normals=n,export_vertex_color='ACTIVE',export_all_vertex_colors=False); print('OK',f,[(o.name,len(o.data.polygons)) for o in objs])
    # a quick photo, to check the shapes
    S=bpy.context.scene; x=0
    def mat(tex):
        m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; vc=t.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Color'; b.inputs['Roughness'].default_value=.5
        if tex: i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(OUT+tex); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; t.links.new(i.outputs[0],mx.inputs[6]); t.links.new(vc.outputs[0],mx.inputs[7]); t.links.new(mx.outputs[2],b.inputs[0]); t.links.new(i.outputs[1],b.inputs['Alpha'])
        else: t.links.new(vc.outputs[0],b.inputs[0]); uv=t.nodes.new('ShaderNodeUVMap'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(uv.outputs[0],sp.inputs[0]); t.links.new(vc.outputs[0],b.inputs['Emission Color']); t.links.new(sp.outputs[0],b.inputs['Emission Strength'])
        return m
    A,B=mat('ohia.webp'),mat(None); wd={'ohia_near':3.2,'ohia_far':3.2,'bone_near':2.6,'bone_far':2.6,'basalt':2.2,'column':1.3,'gate':3.,'icicle':1.1,'crystal':1.1,'shroom':1.9,'agave':1.2,'salt':.8}
    for o in leaf+solid: w=wd[o.name]; x+=w; o.location=(0,-x,3 if o.name=='icicle' else 0); x+=w; o.data.materials.append(A if o in leaf else B)
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.5,.62,1); l=bpy.data.lights.new('s','SUN'); l.energy=3.5; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.5,-.7,0); S.collection.objects.link(lo); ca=bpy.data.cameras.new('c'); ca.type='ORTHO'; ca.ortho_scale=x+1; co=bpy.data.objects.new('c',ca); S.collection.objects.link(co); S.camera=co; co.location=(-40,-x/2,9); co.rotation_euler=(V((0,-x/2,2.6))-co.location).to_track_quat('-Z','Y').to_euler()
    S.render.engine='CYCLES'; S.cycles.samples=16; S.cycles.transparent_max_bounces=32; S.view_settings.view_transform='Standard'; S.render.resolution_x=1900; S.render.resolution_y=420; S.render.filepath='/tmp/bio.png'; bpy.ops.render.render(write_still=True)
