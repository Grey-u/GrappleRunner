# arms.py - gloved fists that really hold the sword handles, forearms with leather bracers, and sleeves.
# Uses the workshop tools Grey's hip gear was made with (gearkit, gearskin). The hand shape under the glove is from
# the WebXR input profiles (MIT licence, credit in THIRD_PARTY_NOTICE); it is closed into a fist, gloved and baked here.
import sys, os, math, json, struct; import numpy as np; import bpy, bmesh
sys.path.insert(0,'/home/claude/GrappleRunner/Art/HipGear')
bpy.ops.wm.read_factory_settings(use_empty=True)
import gearkit as G, gearskin; from mathutils import Vector as V, Matrix as M
def glb(p):
    b=open(p,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bn=b[28+n:]
    def acc(i):
        a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; dt={5126:np.float32,5123:np.uint16,5121:np.uint8,5125:np.uint32}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); return np.frombuffer(bn,dt,a['count']*k,o).reshape(a['count'],k)
    return j,acc
# ---- the handle, in the space of the controller grip (blade along -Z, sharp side along -Y)
j,acc=glb('site/a/blade.glb'); p=j['meshes'][0]['primitives'][0]; bv=acc(p['attributes']['POSITION']).astype(np.float64); nd=[n for n in j['nodes'] if 'mesh' in n][0]
if 'rotation' in nd:
    x,y,z,w=nd['rotation']; R=np.array(M.Identity(3)) if False else np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]); bv=bv@R.T
bv=bv*np.array(nd.get('scale',[1,1,1]))+np.array(nd.get('translation',[0,0,0])); bf=acc(p['indices']).reshape(-1,3).astype(int); print('blade box',bv.min(0).round(3),bv.max(0).round(3))
sw=np.stack([bv[:,1],-bv[:,0],bv[:,2]-.03],1); h=sw[(sw[:,2]>-.01)&(sw[:,2]<.085)&(sw[:,1]>-.035)]                  # the wrapped grip, without the knuckle bow

# ---- close the hand round it
j,acc=glb('hands/package/dist/profiles/generic-hand/left.glb'); p=j['meshes'][0]['primitives'][0]; P=acc(p['attributes']['POSITION']).astype(np.float64); F=acc(p['indices']).reshape(-1,3).astype(int); J=acc(p['attributes']['JOINTS_0']).astype(int); W=acc(p['attributes']['WEIGHTS_0']).astype(np.float64)
if W.max()>2: W=W/W.sum(1,keepdims=True)
sk=j['skins'][0]; names=[j['nodes'][n]['name'] for n in sk['joints']]; B={n:np.linalg.inv(acc(sk['inverseBindMatrices'])[k].reshape(4,4).T.astype(np.float64)) for k,n in enumerate(names)}
print('wrist',B['wrist'][:3,3].round(3),'mid knuckle',B['middle-finger-phalanx-proximal'][:3,3].round(3)); E=lambda n:B[n]
def rx(a): c,s_=math.cos(a),math.sin(a); return np.array([[1,0,0,0],[0,c,-s_,0],[0,s_,c,0],[0,0,0,1.]])
def ry(a): c,s_=math.cos(a),math.sin(a); return np.array([[c,0,s_,0],[0,1,0,0],[-s_,0,c,0],[0,0,0,1.]])
def rz(a): c,s_=math.cos(a),math.sin(a); return np.array([[c,-s_,0,0],[s_,c,0,0],[0,0,1,0],[0,0,0,1.]])
D=math.radians; pose={}
for f,(a,b,c,sp) in {'index-finger':(58,88,48,3),'middle-finger':(64,90,50,0),'ring-finger':(68,90,50,-2),'pinky-finger':(70,86,50,-6)}.items():
    pose[f+'-phalanx-proximal']=ry(D(sp))@rx(-D(a)); pose[f+'-phalanx-intermediate']=rx(-D(b)); pose[f+'-phalanx-distal']=rx(-D(c))
pose['thumb-metacarpal']=ry(D(TH[0]) if (TH:=json.loads(os.environ.get('THUMB','[-18,-28,8,-22,-38]'))) else 0)@rx(D(TH[1]))@rz(D(TH[2])); pose['thumb-phalanx-proximal']=rx(D(TH[3])); pose['thumb-phalanx-distal']=rx(D(TH[4]))
W_={'wrist':B['wrist']}
for f in ['index-finger','middle-finger','ring-finger','pinky-finger','thumb']:
    chain=[f+'-metacarpal',f+'-phalanx-proximal']+([f+'-phalanx-intermediate'] if f!='thumb' else [])+[f+'-phalanx-distal',f+'-tip']; par='wrist'
    for n in chain: W_[n]=W_[par]@np.linalg.inv(B[par])@B[n]@pose.get(n,np.eye(4)); par=n
T_=np.stack([W_[n]@np.linalg.inv(B[n]) for n in names]); Ph=np.c_[P,np.ones(len(P))]; Q=np.einsum('vk,vkij,vj->vi',W,T_[J],Ph)[:,:3]
pos=lambda n:W_[n][:3,3]
# hand frame: which way the fingers start (f), the back of the hand (b), the thumb side (t); then turn it on to the handle
f_=pos('middle-finger-phalanx-proximal')-pos('wrist'); f_/=np.linalg.norm(f_); t_=pos('index-finger-phalanx-proximal')-pos('pinky-finger-phalanx-proximal'); t_-=f_*(t_@f_); t_/=np.linalg.norm(t_); b_=np.cross(t_,f_); b_/=np.linalg.norm(b_)
if b_@B['wrist'][:3,1]<0: b_=-b_
# the hole through the fist: between the finger bones and the palm
hole=lambda f:(pos(f+'-phalanx-proximal')+pos(f+'-phalanx-intermediate')+pos(f+'-phalanx-distal')+pos(f+'-tip'))/4
hi,hp=hole('index-finger'),hole('pinky-finger'); ax=hi-hp; ax/=np.linalg.norm(ax); mid=(hole('middle-finger')+hole('ring-finger'))/2
side=-1                                          # the left hand: its back faces -X
A0=np.stack([ax,f_-ax*(f_@ax),],1); A0[:,1]/=np.linalg.norm(A0[:,1]); A=np.c_[A0,np.cross(A0[:,0],A0[:,1])]
gx=np.array([0,.17,-.985]); gx/=np.linalg.norm(gx); gy=np.array([0,-1.,0]); gy-=gx*(gy@gx); gy/=np.linalg.norm(gy); Gm=np.c_[gx,gy,np.cross(gx,gy)]
Rm=Gm@A.T; print('det',np.linalg.det(Rm).round(3)); C0=np.array([0,.003,-.012]); ROLL=D(float(os.environ.get('ROLL','-12'))); c,s_=math.cos(ROLL),math.sin(ROLL); K=np.array([[0,-gx[2],gx[1]],[gx[2],0,-gx[0]],[-gx[1],gx[0],0]]); Rr=np.eye(3)+s_*K+(1-c)*K@K; Rm=Rr@Rm
SH=np.array(json.loads(os.environ.get('SHIFT','[0,0,0]')))
place=lambda X:(X-mid)@Rm.T+C0+SH; Q=place(Q); wr=place(pos('wrist')[None])[0]; back=Rm@b_; fore=-(Rm@f_); print('wrist at',wr.round(3),'back of hand',back.round(2),'arm goes',fore.round(2))
json.dump(dict(wrist=wr.tolist(),back=back.tolist(),fore=fore.tolist()),open('/tmp/hand.json','w'))
def mesh(name,v,f,mat=None):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(x) for x in v],[],[tuple(x) for x in f]); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.shade_smooth()
    if mat: me.materials.append(mat)
    return o
def look(out,views,objs=None,spp=24):
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=spp; S.cycles.use_denoising=True; S.render.resolution_x=700; S.render.resolution_y=560
    if 'w' not in bpy.data.worlds: w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.45,.5,.6,1); l=bpy.data.lights.new('s','SUN'); l.energy=4; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.9,.5,.3); S.collection.objects.link(lo); ca=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',ca); S.collection.objects.link(co); S.camera=co; ca.lens=60
    from PIL import Image; ims=[]
    for k,(at,frm) in enumerate(views): S.camera.location=frm; S.camera.rotation_euler=(V(at)-V(frm)).to_track_quat('-Z','Y').to_euler(); S.render.filepath='/tmp/h%d.png'%k; bpy.ops.render.render(write_still=True); ims.append(Image.open('/tmp/h%d.png'%k).convert('RGB'))
    n=len(ims); W2=Image.new('RGB',(700*min(n,3),560*((n+2)//3))); [W2.paste(im,(700*(i%3),560*(i//3))) for i,im in enumerate(ims)]; W2.save(out)

Ms=gearskin.make(); Ms['cloth']=gearskin.surface('cloth',(.050,.060,.085),0,.86,grime_amt=.5,scratch=0,grain=900,bump=.9,bump_mm=.5,mottling=.30); Ms['glove']=gearskin.surface('glove',(.085,.043,.024),0,.52,crease=1,wear=(.23,.14,.08),wear_r=.004,wear_rough=.42,spread=.12,grain=420,bump=.8,bump_mm=.45,mottling=.35)
rng=np.random.default_rng(3)
def smooth_noise(u,v,seed,k):                     # folds in cloth: a few waves added together
    r=np.random.default_rng(seed); return sum(r.normal()*math.sin(r.uniform(.6,1.6)*k*u+r.uniform(-1.5,1.5)*v*3+r.uniform(0,6.28)) for _ in range(7))/2.4
# ---- the glove
hand=mesh('glove',Q,F,Ms['glove']); bm=bmesh.new(); bm.from_mesh(hand.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bm.to_mesh(hand.data); bm.free(); hand.data.shade_smooth()
q=hand.modifiers.new('s','SUBSURF'); q.levels=1; q=hand.modifiers.new('d','DISPLACE'); q.strength=.0016; q.mid_level=0; bpy.context.view_layer.objects.active=hand
for k in ('s','d'): bpy.ops.object.modifier_apply(modifier=k)
HF=M(np.c_[np.r_[np.c_[np.cross(back,fore),back,fore],[[0,0,0]]],np.r_[wr,1]].tolist())                # at the wrist: Z goes up the arm, Y is the back of the hand
def ell(F_,z,rx_,ry_,n=40,fn=None): return [F_@V(((rx_+(fn(z,t) if fn else 0))*math.cos(t),(ry_+(fn(z,t) if fn else 0))*math.sin(t),z)) for t in [2*math.pi*k/n for k in range(n)]]
G.PARTS.clear()
G.loft('cuff',[ell(HF,z,a,b) for z,a,b in [(-.012,.0300,.0225),(-.002,.0315,.0240),(.014,.0350,.0285),(.032,.0410,.0345),(.046,.0450,.0385),(.049,.0458,.0393),(.050,.0448,.0383),(.046,.0430,.0365),(.030,.0385,.0320)]],Ms['glove'],caps=False)
for z,a,b in [(.041,.0442,.0377)]: [G.stitches([HF@V((a*math.cos(t),b*math.sin(t),z)) for t in np.linspace(0,2*math.pi,60)],(0,1,0),Ms['thread'],out=.0006)]
ST=G.frame(HF@V((0,0,.004)),HF.to_3x3()@V((0,0,1)),HF.to_3x3()@V((0,1,0)))
G.loft('wriststrap',[ell(HF,z,a,b) for z,a,b in [(-.004,.0322,.0248),(-.004,.0340,.0266),(.010,.0362,.0296),(.010,.0344,.0278)]],Ms['black'],closed=True)
# a steel guard over the back of the hand, in three overlapping plates
mk=lambda n:place(pos(n)[None])[0]
k1,k2=mk('index-finger-phalanx-proximal'),mk('pinky-finger-phalanx-proximal'); kn=(k1+k2)/2; ac=(k1-k2); wid=np.linalg.norm(ac)/2+.006; ac/=np.linalg.norm(ac)
def guard(c,half,length,lift,bow,mat,name):
    n=14; rows=[]
    for s_ in np.linspace(0,1,7):
        row=[]
        for t in np.linspace(-1,1,n): w=half*(1-.10*s_**2); row.append(c+ac*t*w+fore*(s_*length)+back*(lift+bow*(1-t*t)+.0025*math.sin(s_*math.pi)))
        rows.append(row)
    bm=bmesh.new(); A_=[[bm.verts.new(tuple(x)) for x in r] for r in rows]; B_=[[bm.verts.new(tuple(x-back*.0022)) for x in r] for r in rows]; m_=len(rows)
    for a in range(m_-1):
        for b in range(n-1): bm.faces.new((A_[a][b],A_[a][b+1],A_[a+1][b+1],A_[a+1][b])); bm.faces.new((B_[a][b+1],B_[a][b],B_[a+1][b],B_[a+1][b+1]))
        bm.faces.new((A_[a][0],A_[a+1][0],B_[a+1][0],B_[a][0])); bm.faces.new((A_[a+1][-1],A_[a][-1],B_[a][-1],B_[a+1][-1]))
    for b in range(n-1): bm.faces.new((A_[0][b+1],A_[0][b],B_[0][b],B_[0][b+1])); bm.faces.new((A_[-1][b],A_[-1][b+1],B_[-1][b+1],B_[-1][b]))
    G.add(name,bm,mat,bevel=.0007,seg=2)
guard(kn+fore*.004,wid*.92,.026,.0150,.0055,Ms['steel'],'g1'); guard(kn+fore*.025,wid*.86,.026,.0165,.0055,Ms['steel'],'g2'); guard(kn+fore*.046,wid*.74,.024,.0160,.0055,Ms['steel'],'g3')
for t in (-.72,.72): G.bolt(G.frame(kn+fore*.020+ac*t*wid*.9+back*.0205,back,fore),.0026,Ms['brass'])
fist_parts=[hand]+list(G.PARTS); G.PARTS.clear()
# ---- the forearm: from the wrist (0) towards the elbow (+Z), back of the hand = +Y
I=M.Identity(4); prof=[(-.005,.0285,.0225),(.03,.0320,.0262),(.07,.0375,.0325),(.11,.0430,.0395),(.15,.0470,.0440),(.19,.0485,.0460),(.23,.0475,.0455),(.262,.0450,.0440)]
def R_(z): zs=[p_[0] for p_ in prof]; return np.interp(z,zs,[p_[1] for p_ in prof]),np.interp(z,zs,[p_[2] for p_ in prof])
fold=lambda z,t:(.0030*smooth_noise(z*95,t,5,1.)+.0016*smooth_noise(z*210,t,6,1.))*min(1,max(0,(z-.12)/.05))
G.loft('sleeve',[ell(I,z,R_(z)[0]+.003,R_(z)[1]+.003,44,fold) for z in np.linspace(-.005,.262,60)],Ms['cloth'],caps=False)
sh=lambda z,o:(R_(z)[0]+o,R_(z)[1]+o)
zs=np.linspace(.030,.178,22); out=[ell(I,z,*sh(z,.0072+.0016*math.exp(-((z-.030)/.004)**2)+.0016*math.exp(-((z-.178)/.004)**2)),48) for z in zs]; inn=[ell(I,z,*sh(z,.0035),48) for z in zs[::-1]]
G.loft('bracer',out+inn,Ms['leather'],closed=True)
for z in (.037,.171): G.stitches([V((sh(z,.0078)[0]*math.cos(t),sh(z,.0078)[1]*math.sin(t),z)) for t in np.linspace(0,2*math.pi,80)],(0,0,1),Ms['thread'],out=.0004)
def lame(z0,z1,half,lift,mat,name):               # a curved plate that follows the arm
    n=18; L_=8; bm=bmesh.new(); rows=[]; rows2=[]
    for s_ in np.linspace(0,1,L_):
        z=z0+(z1-z0)*s_; h_=half*(1-.22*abs(2*s_-1)**3); a,b=sh(z,lift+.0022*math.sin(s_*math.pi)); a2,b2=a-.0022,b-.0022; rows.append([bm.verts.new((a*math.sin(t),b*math.cos(t)+.0035*max(0,1-abs(t)/.16),z)) for t in np.linspace(-h_,h_,n)]); rows2.append([bm.verts.new((a2*math.sin(t),b2*math.cos(t),z)) for t in np.linspace(-h_,h_,n)])
    for a in range(L_-1):
        for b in range(n-1): bm.faces.new((rows[a][b],rows[a][b+1],rows[a+1][b+1],rows[a+1][b])); bm.faces.new((rows2[a][b+1],rows2[a][b],rows2[a+1][b],rows2[a+1][b+1]))
        bm.faces.new((rows[a][0],rows[a+1][0],rows2[a+1][0],rows2[a][0])); bm.faces.new((rows[a+1][-1],rows[a][-1],rows2[a][-1],rows2[a+1][-1]))
    for b in range(n-1): bm.faces.new((rows[0][b+1],rows[0][b],rows2[0][b],rows2[0][b+1])); bm.faces.new((rows[-1][b],rows[-1][b+1],rows2[-1][b+1],rows2[-1][b]))
    G.add(name,bm,mat,bevel=.0008,seg=2)
lame(.040,.088,.95,.0115,Ms['steel'],'p1'); lame(.080,.128,1.0,.0130,Ms['steel'],'p2'); lame(.120,.168,1.02,.0118,Ms['steel'],'p3')
over=lambda z,t:.0046*min(1,max(0,(1.22-abs(t-math.pi/2))/.22))
for z in (.052,.104,.156):
    w=.0062; G.loft('strap%d'%int(z*1e3),[ell(I,zz,*sh(zz,o),64,over) for zz,o in [(z-w,.0082),(z-w,.0122),(z+w,.0122),(z+w,.0082)]],Ms['black'],closed=True)
    a,b=sh(z,.0128); Fb=G.frame((a*math.sin(2.1),b*math.cos(2.1),z),(math.sin(2.1),math.cos(2.1),0),(0,0,1)); G.plate('buckle%d'%int(z*1e3),Fb,G.superbox(.0105,.0095,6,24),.0026,Ms['brass'],holes=[G.superbox(.0066,.0058,6,20)])
    a,b=sh(z,.0168)
    for an in (.86,-.86): G.bolt(G.frame((a*math.sin(an),b*math.cos(an),z),(math.sin(an),math.cos(an),0),(0,0,1)),.0026,Ms['brass'])
fore_parts=list(G.PARTS); G.PARTS.clear()
# ---- the upper arm: from the elbow (0) to the shoulder (+Z)
fold2=lambda z,t:.0038*smooth_noise(z*80,t,9,1.)+.0018*smooth_noise(z*190,t,10,1.)
G.loft('upper',[ell(I,z,.0465+.045*z,.0455+.055*z,44,fold2) for z in np.linspace(-.02,.27,60)],Ms['cloth'],caps=True); up_parts=list(G.PARTS)
def join(parts,name,tris):
    for o in parts:
        bpy.context.view_layer.objects.active=o
        for m_ in list(o.modifiers): bpy.ops.object.modifier_apply(modifier=m_.name)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parts]; bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.join(); o=bpy.context.active_object; o.name=o.data.name=name
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); n=sum(len(p_.vertices)-2 for p_ in o.data.polygons)
    if n>tris: m_=o.modifiers.new('d','DECIMATE'); m_.ratio=tris/n; bpy.ops.object.modifier_apply(modifier='d')
    print(name,n,'->',sum(len(p_.vertices)-2 for p_ in o.data.polygons)); return o
fist=join(fist_parts,'fist',9000); arm=join(fore_parts,'forearm',9000); upper=join(up_parts,'upper',1800)
if 'try' in sys.argv:
    m2=bpy.data.materials.new('b'); m2.use_nodes=True; m2.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.3,.32,.35,1); m2.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1; mesh('blade',sw,bf,m2); arm.matrix_world=HF; upper.location=(0,0,3); look('/tmp/hand.jpg',[((-.03,.12,.05),(-.62,.10,-.05)),((0,.10,.05),(.55,.02,-.10)),((0,.10,.05),(-.18,.52,-.42))],spp=20); sys.exit()

import gearbake; gearbake.SIZE=2048; gearbake.S=bpy.context.scene; objs=[fist,arm,upper]; gearbake.unwrap(objs); got=gearbake.bake(objs)
from PIL import Image
for k,nm in (('Colour','c'),('ORM','r'),('Normal','n')):
    a=np.clip(got[k][::-1,:,:3],0,1); im=Image.fromarray((a*255).astype(np.uint8)); im.resize((1024,1024),Image.LANCZOS).save(f'site/a/arms_{nm}.jpg',quality=92)
for o in objs: o.data.materials.clear()
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]; bpy.ops.export_scene.gltf(filepath='site/a/arms.glb',use_selection=True,export_yup=False,export_normals=True); json.dump(dict(wrist=wr.round(4).tolist(),back=back.round(4).tolist(),fore=fore.round(4).tolist()),open('src/hand.json','w')); print('DONE')
