"""
Dusk, ground, a 1.75 m person for scale, the hook line and the ring of sound.
   python3 scene.py <shot> [quick]     shots: hero awake asleep hit1 hit2 hit3 throat gong
"""
import sys,os,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np, cv2, pose as Q, meshtools as M, skinpaint as K, wood as W
from mathutils import Vector
from build import POSES,OUT
D='/tmp/plants/GongpodTree2/'; shot=sys.argv[1]; quick='quick' in sys.argv
#        pose     camera from          looking at         lens  size
SHOTS=dict(hero=('awake',(-4.5,-31,1.75),(2.3,0,9.7),35,(1200,800)), awake=('awake',(1.8,-35,2.6),(1.9,0,9.55),44.5,(900,700)), asleep=('asleep',(1.8,-35,2.6),(1.9,0,9.55),44.5,(900,700)),
  hit1=('hit1',(12.4,-20.5,9.0),(11.9,-3.0,11.0),46,(600,600)), hit2=('hit2',(13.8,-20.5,9.8),(14.0,-3.0,12.9),56,(600,600)), hit3=('hit3',(14.4,-20.5,9.8),(14.9,-3.0,12.9),45,(600,600)),
  throat=('awake',(-1.2,-10.5,5.2),(-.35,0,9.0),40,(900,700)), gong=('awake',(11.0,-13.0,6.3),(10.6,-1.4,12.3),42,(900,700)))
pn,eye,look,lens,res=SHOTS[shot]; p=POSES[pn]; rng=np.random.default_rng(2)
M.wipe(); sc=bpy.context.scene
clay=lambda n,c=(.3,.3,.3),r=.8: M.clay(n,c,r)
# ---- the organism -----------------------------------------------------------
b=np.load(OUT+pn+'_body.npz'); M.add('body',b['V'],b['F'],K.body(clay('body'),p['glow']),b['N'],dict(qa=b['qa'],qb=b['qb'],wr=b['wr']),dict(inner=b['inner'],skin=b['skin']))
for i in range(5):
    g=np.load(OUT+pn+'_pair%d.npz'%i); M.add('pair%d'%i,g['V'],g['F'],K.gong(clay('g%d'%i),p['glow'],float(g['L'])),g['N'],dict(qa=g['qa']),dict(inner=g['inner'],tongue=g['tongue'],deep=g['deep']))
m=np.load(OUT+pn+'_mane.npz'); M.add('mane',m['V'],m['F'],K.leaf(clay('leaf')),None,None,dict(tint=m['tint']))
# ---- ground and grass -------------------------------------------------------
n=420; q=np.linspace(-1,1,n); q=np.sign(q)*np.abs(q)**2.4*160; X,Y=np.meshgrid(q,q,indexing='ij'); hill=lambda X,Y: .10*np.sin(X*.45+1)*np.sin(Y*.38)+.05*np.sin(X*1.3)*np.sin(Y*1.1+2)-.10+np.clip(np.hypot(X,Y)-45,0,None)**1.15*.035*(1+.6*np.sin(np.arctan2(Y,X)*7+1)+.4*np.sin(np.arctan2(Y,X)*17))
foot=[l['foot'] for l in Q.leg_bones(p) if 'foot' in l]; Z=hill(X,Y)
for f in foot: Z+=.10*np.exp(-(((X-f[0])**2+(Y-f[1])**2)/1.7**2))
i=np.arange((n-1)*n).reshape(n-1,n)[:,:-1].ravel(); M.add('ground',np.stack([X,Y,Z],-1).reshape(-1,3),np.r_[np.c_[i,i+n,i+n+1],np.c_[i,i+n+1,i+1]],K.ground(clay('soil')))
def tuft(seed):
    r=np.random.default_rng(seed); V=[];F=[]
    for k in range(80):
        a=r.uniform(0,6.28); l=r.uniform(.15,.62)*(1.5 if k%17==0 else 1); o=r.normal(0,.36,2); w=.008; d=np.array([np.cos(a),np.sin(a)])*r.uniform(.1,.5)*l; e=np.array([-np.sin(a),np.cos(a)])*w; j=len(V)
        V+=[(*(o-e),0),(*(o+e),0),(*(o+d*.35+e*.8),l*.6),(*(o+d*.35-e*.8),l*.6),(*(o+d),l*.92)]; F+=[(j,j+1,j+2),(j,j+2,j+3),(j+3,j+2,j+4)]
    return np.array(V),np.array(F)
gm=[clay('grass%d'%k,c,.7) for k,c in enumerate(((.085,.092,.034),(.150,.125,.062),(.050,.070,.026)))]; tf=[M.to_mesh('tuft%d'%k,*tuft(k)) for k in range(6)]
for k,t in enumerate(tf): t.materials.append(gm[k%3])
for k in range(2200 if quick else 9000):
    a=rng.uniform(0,6.283); rr=42*rng.random()**.55; x,y=rr*np.cos(a)+1,rr*np.sin(a)-5
    if min(np.hypot(x-f[0],y-f[1]) for f in foot)<1.5 or np.hypot(x-eye[0],y-eye[1])<3.0 or rng.random()<.6*(np.sin(x*.5)*np.sin(y*.4)>.3): continue
    o=bpy.data.objects.new('t',tf[rng.integers(6)]); s=rng.uniform(.7,1.9); o.location=(x,y,float(hill(x,y))-.02); o.scale=(s,s,s*rng.uniform(.7,1.2)); o.rotation_euler[2]=rng.uniform(0,6.28); sc.collection.objects.link(o)
for k in range(420):                                          # low bushes on the far rises
    a=rng.uniform(.1,3.04); rr=rng.uniform(48,130); x,y=rr*np.cos(a),rr*np.sin(a); o=bpy.data.objects.new('b',tf[rng.integers(6)]); s_=rng.uniform(3,7); o.location=(x,y,float(hill(x,y))-.2); o.scale=(s_*1.6,s_*1.6,s_*.8); sc.collection.objects.link(o)
# ---- a plain grey person, 1.75 m --------------------------------------------
def person(pose,at,R=np.eye(3)):
    J=dict(stand=dict(hd=(0,0,1.62),nk=(0,0,1.45),ch=(0,.02,1.28),pv=(0,0,.95),sL=(-.19,0,1.40),sR=(.19,0,1.40),eL=(-.25,.02,1.12),eR=(.25,.02,1.12),hL=(-.27,-.05,.86),hR=(.27,-.05,.86),kL=(-.10,-.02,.50),kR=(.11,-.02,.50),fL=(-.11,.02,.07),fR=(.13,.02,.07),tL=(-.13,-.15,.04),tR=(.16,-.15,.04)),
           swing=dict(hd=(0,0,1.60),nk=(0,0,1.45),ch=(0,.02,1.28),pv=(.05,0,.95),sL=(-.17,.05,1.42),sR=(.17,-.05,1.42),eL=(-.05,.08,1.70),eR=(.08,-.02,1.72),hL=(.0,.02,1.98),hR=(.02,-.02,1.92),kL=(.32,.08,.72),kR=(.18,-.10,.58),fL=(.12,.10,.34),fR=(-.05,-.12,.22),tL=(.20,.10,.22),tR=(.06,-.12,.10)),
           fly=dict(hd=(.05,0,1.60),nk=(.02,0,1.45),ch=(0,.0,1.28),pv=(-.03,0,.95),sL=(-.06,.20,1.42),sR=(-.06,-.20,1.42),eL=(-.02,.42,1.56),eR=(.0,-.42,1.58),hL=(.10,.58,1.76),hR=(.12,-.58,1.78),kL=(-.02,.14,.52),kR=(.16,-.14,.56),fL=(-.18,.20,.12),fR=(-.10,-.18,.20),tL=(-.24,.22,-.02),tR=(-.18,-.2,.06)))[pose]
    c=[('hd','hd',.105,.105),('hd','nk',.075,.062),('nk','ch',.075,.150),('ch','pv',.150,.135),('nk','sL',.07,.068),('nk','sR',.07,.068),('sL','eL',.062,.045),('sR','eR',.062,.045),('eL','hL',.043,.036),('eR','hR',.043,.036),('pv','kL',.105,.066),('pv','kR',.105,.066),('kL','fL',.064,.045),('kR','fR',.064,.045),('fL','tL',.050,.038),('fR','tR',.050,.038)]
    h=.02; lo=np.array([-.75,-.75,-.15]); g=np.stack(np.meshgrid(*[np.arange(lo[k],[.75,.75,2.15][k],h) for k in range(3)],indexing='ij'),-1); F=np.full(g.shape[:3],9.)
    for a,b_,r0,r1 in c:
        A=np.array(J[a]);B=np.array(J[b_])+1e-6; t=np.clip(((g-A)@(B-A))/((B-A)@(B-A)),0,1); d=np.linalg.norm(g-A-t[...,None]*(B-A),axis=-1)-(r0+(r1-r0)*t); k=np.maximum(.06-abs(F-d),0)/.06; F=np.minimum(F,d)-k**3*.01
    from skimage import measure; v,f,_,_=measure.marching_cubes(F.astype(np.float32),0.0); v=v*h+lo; C=np.array([0,0,1.1]); return ((v-C)@np.asarray(R).T)+C+np.asarray(at),f[:,::-1],(np.array(J['hR'])-C)@np.asarray(R).T+C+np.asarray(at)
grey=clay('person',(.25,.255,.27),.7)
def tube(P,r,mat,name='line'):
    v,f=W.twig(np.asarray(P,float),np.full(len(P),r),np.random.default_rng(1),6); M.add(name,v,f,mat)
# ---- pollen: tiny pale grains -----------------------------------------------
oc=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float); of=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]])
pm=clay('pollen',(.80,.80,.62),.9); e=next(x for x in pm.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); e.inputs['Emission Color'].default_value=(.92,.92,.74,1); e.inputs['Emission Strength'].default_value=.8
def grains(P,s,name='pollen'):
    s=np.broadcast_to(s,len(P)); M.add(name,(P[:,None]+oc[None]*s[:,None,None]*rng.uniform(.6,1.4,(len(P),6,1))).reshape(-1,3),(of[None]+6*np.arange(len(P))[:,None,None]).reshape(-1,3),pm)
if p['open']>.5:
    for i in range(5):
        o,sd,fr,dn,_=Q.pair_frame(p,i); L=Q.ARCHES[i]['pod']; k=int(130*L**.7); t=rng.uniform(.9,1.9,k); c=o+(dn*t[:,None]+sd*rng.normal(0,.30,(k,1))*t[:,None]+fr*rng.normal(0,.17,(k,1))*t[:,None])*L; c[:,2]-=rng.random(k)*1.2; grains(c,rng.uniform(.006,.014,k),'drift%d'%i)
    k=260; a=rng.uniform(-2.2,-.9,k); rr=rng.uniform(1.6,5.5,k); z=rng.uniform(7,13,k); grains(np.c_[rr*np.cos(a),rr*np.sin(a),z],rng.uniform(.005,.011,k),'throatdust')
# ---- the ring of sound ------------------------------------------------------
def ring(C,d,R,thick,power,wake):
    """A smoke-ring of dust and squeezed air: C centre, d the way it flies, R radius."""
    d=d/np.linalg.norm(d); u=np.cross(d,[0,0,1.]); u/=np.linalg.norm(u); v=np.cross(u,d); th=np.linspace(0,2*np.pi,181)
    wob=1+.030*np.sin(3*th+1)+.02*np.sin(7*th); wob[-1]=wob[0]
    # one clean wave front, three fainter ripples behind it, and a thin horn of pressed air back to the bell
    def shell(name,rr,zz,al,T,S):
        P=C+rr[...,None]*(np.cos(T)[...,None]*u+np.sin(T)[...,None]*v)+zz[...,None]*d; a_,b_=T.shape; idx=np.arange(a_*b_).reshape(a_,b_); q=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4); F=np.r_[q[:,[0,1,2]],q[:,[0,2,3]]]
        uv=np.stack([np.cos(T)*1.2+.2*S,np.sin(T)*1.2+.2*S,al*np.ones_like(T)],-1).reshape(-1,3); M.add('air'+name,P.reshape(-1,3),F,K.air(clay('air'+name),power),None,dict(ringuv=uv[F]))
    T,Ph=np.meshgrid(th,np.linspace(0,2*np.pi,25),indexing='ij')
    for j,(f_,tk,al) in enumerate(((0,1.0,1.0),(.20,.50,.60),(.42,.38,.42),(.66,.28,.28))): shell('%d'%j,R*(1-.62*f_)*wob[:,None]+thick*tk*np.cos(Ph),thick*tk*.8*np.sin(Ph)-f_*wake,al,T,Ph)
    T,S=np.meshgrid(th,np.linspace(0,1,40),indexing='ij'); shell('horn',R*(1-.62*S)*wob[:,None],-S*wake,.20*(1-S)**.7,T,S)
    k=4200; a=rng.uniform(0,6.283,k); s=thick*(.9+np.abs(rng.normal(0,.55,k))); b_=rng.uniform(-1.9,1.0,k); rr=R*(1+.03*np.sin(3*a+1))+s*np.cos(b_*.9); P=C+rr[:,None]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v)+(s*np.sin(b_)*1.2)[:,None]*d; grains(P,rng.uniform(.004,.012,k),'dust')
def aim(x,z):
    """turn a person so that head points along z and chest along x"""
    z=z/np.linalg.norm(z); x=x-z*(x@z); x/=np.linalg.norm(x); return np.stack([x,np.cross(z,x),z],1)
if shot in('hero','awake','asleep'):
    x,y={'hero':(1.7,-9.5),'awake':(9.6,-9.5),'asleep':(9.6,-9.5)}[shot]; v,f,_=person('stand',(x,y,float(hill(x,y)))); M.add('person',v,f,grey)
if shot.startswith('hit'):
    o,sd,fr,dn,_=Q.pair_frame(POSES['hit2'],0); L=5.0; mouth=o+dn*1.28*L; rope=clay('rope',(.05,.05,.055),.5); d=dn/np.linalg.norm(dn); go=d*.93+np.array([.35,-.10,.12]); go/=np.linalg.norm(go)
    o1,sd1,fr1,dn1,_=Q.pair_frame(p,0); lipL=o1+dn1*1.27*L-sd1*.66*L
    if shot=='hit1':
        at=lipL+np.array([1.0,-3.0,-4.2]); v,f,h=person('swing',at); M.add('person',v,f,grey); t=np.linspace(0,1,14)[:,None]; tube(h*(1-t)+lipL*t+[0,0,-.35]*np.sin(np.pi*t),.030,rope)
        k=260; P=lipL+rng.normal(0,.30,(k,3))+(sd1*-.35+[0,-.3,-.3]); grains(P,rng.uniform(.012,.035,k),'puff')
    if shot=='hit2':
        ring(mouth+go*.9,go,2.0,.20,1.0,2.0); at=mouth+go*2.1+np.array([-.3,-2.2,-1.2]); v,f,h=person('fly',at,aim(np.array([.2,-.4,1.]),go+[0,0,.45])); M.add('person',v,f,grey)
    if shot=='hit3':
        ring(mouth+go*2.9,go,3.1,.24,.95,3.9); at=mouth+go*4.6+np.array([-.9,-2.6,-1.1]); v,f,h=person('fly',at,aim(np.array([.1,-.4,1.]),go+[0,0,.30])); M.add('person',v,f,grey)
        for j in range(5): w0=at+[0,0,1.1]+rng.normal(0,.28,3); t=np.linspace(.8,2.2+j*.25,8)[:,None]; tube(w0-go*t,.007,pm,'streak')
# ---- light: the sun has just gone, behind and to the left --------------------
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']; g=K.Net.__new__(K.Net); g.t=t; g.n=t.nodes; tc=g.n.new('ShaderNodeTexCoord'); N=g.split(tc.outputs['Generated']); r=g.n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.0; r.color_ramp.elements[0].color=(.30,.215,.225,1); r.color_ramp.elements[1].position=1; r.color_ramp.elements[1].color=(.035,.052,.110,1)
for ps,cl in ((.07,(.52,.37,.35,1)),(.20,(.34,.29,.35,1)),(.45,(.115,.140,.225,1))): x=r.color_ramp.elements.new(ps); x.color=cl
cloud=g.noise(g.stretch(tc.outputs['Generated'],2.2,2.2,9.0),5,.6); g.t.links.new(g.add(N[2],g.mul(g.add(cloud,-.5),.16)),r.inputs[0]); t.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.50
def sun(e,col,rot,ang): s=bpy.data.lights.new('s','SUN'); s.energy=e; s.color=col; s.angle=ang; o=bpy.data.objects.new('s',s); o.rotation_euler=[math.radians(a) for a in rot]; sc.collection.objects.link(o)
sun(2.6,(1,.74,.66),(74,0,-152),.05); sun(1.75,(.76,.82,1.0),(48,0,-34),.35)       # low rose rim from behind, cool sky fill from the front
def lamp(at,e,rad): s=bpy.data.lights.new('l','POINT'); s.energy=e; s.color=(.38,.20,1.0); s.shadow_soft_size=rad; o=bpy.data.objects.new('l',s); o.location=[float(c) for c in at]; sc.collection.objects.link(o)
if p['glow']>0:
    for tt,k in ((.22,1.0),(.45,.8),(.68,.45)):
        c=Q.barrel_axis(p,tt); 
        for a in (-1.2,1.0,2.9): lamp(c+[1.15*np.cos(a),1.15*np.sin(a),0],34*p['glow']*k*(1+1.6*p['flare']),.28)
    for i in range(5):
        o,sd,fr,dn,_=Q.pair_frame(p,i); L=Q.ARCHES[i]['pod']; v=np.load(OUT+pn+'_pair%d.npz'%i); 
        for sg in (-1,1): lamp(o+(dn*.74+sd*sg*.325)*L,3.6*L**2*p['glow'],.03*L)
# ---- camera, picture, then a distance picture for the evening haze -----------
c=bpy.data.cameras.new('c'); c.lens=lens; c.clip_end=600; o=bpy.data.objects.new('c',c); o.location=eye; o.rotation_euler=(Vector(look)-Vector(eye)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; cy.samples=10 if quick else 30; cy.use_denoising=True; cy.max_bounces=5; cy.transparent_max_bounces=24; cy.sample_clamp_indirect=4; cy.use_adaptive_sampling=True; sc.render.threads_mode='FIXED'; sc.render.threads=1; k=.5 if quick else 1
sc.render.resolution_x,sc.render.resolution_y=int(res[0]*k),int(res[1]*k); sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.62; sc.render.filepath=D+'raw_%s.png'%shot; bpy.ops.render.render(write_still=True)
zm=bpy.data.materials.new('z'); zm.use_nodes=True; zt=zm.node_tree; zt.nodes.clear(); cd=zt.nodes.new('ShaderNodeCameraData'); mu=zt.nodes.new('ShaderNodeMath'); mu.operation='DIVIDE'; mu.inputs[1].default_value=200; em=zt.nodes.new('ShaderNodeEmission'); ou=zt.nodes.new('ShaderNodeOutputMaterial'); zt.links.new(cd.outputs['View Distance'],mu.inputs[0]); zt.links.new(mu.outputs[0],em.inputs[0]); zt.links.new(em.outputs[0],ou.inputs[0])
for ob in sc.objects:
    if ob.name.startswith('air'): ob.hide_render=True
bpy.context.view_layer.material_override=zm; bg.inputs[1].default_value=0; t.links.remove(bg.inputs[0].links[0]); bg.inputs[0].default_value=(1,1,1,1); bg.inputs[1].default_value=1
cy.samples=4; cy.use_denoising=False; sc.view_settings.view_transform='Raw'; sc.view_settings.look='None'; sc.view_settings.exposure=0; sc.render.image_settings.color_depth='16'; sc.render.filepath=D+'z_%s.png'%shot; bpy.ops.render.render(write_still=True)
import finish; finish.finish(shot)
import resource; print('MB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024)
