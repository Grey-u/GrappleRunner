"""
stage3_photos.py  -  photographs the pangolin with its scales and skin on
================================================================================
Also holds the two surface recipes that later get baked into pictures for Unreal:
  grooves()  the fine fan lines on each scale, worn smooth in patches
  leather()  the bare skin: pebbly leather, creases round the eye, folds at the throat
Run stage2_clay.py first, then:  python3 stage3_photos.py side,f34,r34,head,close 1 24
(the 1 is picture size, the 24 is quality). Pictures land in /tmp/lp/.
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from look import *; import sculpt, pickle, scales as K, time
t=time.time(); V_,F_,H=pickle.load(open('/tmp/lp/clay.pkl','rb')); D=K.spots(); V,F,A,old=K.plates(D); print('scales',len(old),'verts',len(V),round(time.time()-t))
def fast(name,v,f,mat,at=None):
    m=bpy.data.meshes.new(name); m.vertices.add(len(v)); w=np.c_[-v[:,0],v[:,1],v[:,2]].astype(np.float32); m.vertices.foreach_set('co',w.ravel()); m.loops.add(len(f)*4); m.loops.foreach_set('vertex_index',f.ravel().astype(np.int32)); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start',np.arange(len(f),dtype=np.int32)*4); m.update(calc_edges=True); m.polygons.foreach_set('use_smooth',[True]*len(f))
    if at is not None:
        for i,k in enumerate('ABROS'): m.attributes.new(k,'FLOAT','POINT').data.foreach_set('value',at[:,i].astype(np.float32))
    o=bpy.data.objects.new(name,m); bpy.context.scene.collection.objects.link(o); m.materials.append(mat); return o
def grooves(mat):
    """Fine lines that fan out from the root, and faint growth lines that follow the free edge. Worn smooth in patches."""
    t=mat.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']
    at=lambda k:(lambda n:(setattr(n,'attribute_name',k),n.outputs['Fac'])[1])(N.new('ShaderNodeAttribute'))
    a,b,r,o,s=[at(k) for k in 'ABROS']
    def M(op,x,y=0.,z=0.):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((x,y,z)):
            if hasattr(v,'links'): L.new(v,q.inputs[i])
            else: q.inputs[i].default_value=v
        return q.outputs[0]
    c=N.new('ShaderNodeCombineXYZ'); L.new(a,c.inputs[0]); L.new(b,c.inputs[1]); L.new(M('MULTIPLY',r,97.),c.inputs[2])
    n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=5; L.new(c.outputs[0],n.inputs['Vector'])
    fan=M('SINE',M('ADD',M('MULTIPLY',a,150.),M('MULTIPLY',n.outputs['Fac'],26.)))
    ring=M('SINE',M('ADD',M('MULTIPLY',M('ADD',b,M('MULTIPLY',M('MULTIPLY',a,a),-.18)),95.),M('MULTIPLY',n.outputs['Fac'],12.)))
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.6; n2.inputs['Detail'].default_value=6; L.new(c.outputs[0],n2.inputs['Vector'])
    wear=N.new('ShaderNodeMapRange'); wear.inputs[1].default_value=.42; wear.inputs[2].default_value=.72; L.new(n2.outputs['Fac'],wear.inputs[0])
    h=M('MULTIPLY',M('ADD',M('MULTIPLY',fan,.0024),M('MULTIPLY',ring,.0020)),wear.outputs[0]); h=M('ADD',h,M('MULTIPLY',n2.outputs['Fac'],.10)); h=M('MULTIPLY',h,s)
    q=N.new('ShaderNodeBump'); q.inputs['Distance'].default_value=1.; L.new(h,q.inputs['Height']); L.new(q.outputs[0],p.inputs['Normal'])
def leather(ob, mat, P):
    """Bare skin: pebbly leather, creases that ring the eye, folds across the throat, fine lines along the muzzle."""
    x=P.copy(); x[:,1]=np.abs(x[:,1]); ed=np.linalg.norm(x-sculpt.EYE,axis=1); i,a,n,b=sculpt.torso.local(x); s=sculpt.torso.t[i]*sculpt.torso.L; ang=np.arctan2(b,n); under=np.clip(-np.cos(ang)*1.2+.35,0,1)
    ear=np.linalg.norm(x-np.array([.150,.056,.400]),axis=1); head=np.clip(1-(x[:,0]-.10)/.10,0,1); nose=np.clip(1-np.linalg.norm(x-np.array([.004,.012,.288]),axis=1)/.030,0,1)
    for k,v in dict(Ed=ed,Sa=s,An=ang,Un=under,Er=ear,Hd=head,No=nose).items(): ob.data.attributes.new(k,'FLOAT','POINT').data.foreach_set('value',v.astype(np.float32))
    t=mat.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; co=N.new('ShaderNodeTexCoord').outputs['Object']
    at=lambda k:(lambda n:(setattr(n,'attribute_name',k),n.outputs['Fac'])[1])(N.new('ShaderNodeAttribute'))
    def M(op,x,y=0.,z=0.):
        q=N.new('ShaderNodeMath'); q.operation=op
        for i,v in enumerate((x,y,z)):
            if hasattr(v,'links'): L.new(v,q.inputs[i])
            else: q.inputs[i].default_value=v
        return q.outputs[0]
    def noise(sc,det=6,r=.6): q=N.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=r; L.new(co,q.inputs['Vector']); return q.outputs['Fac']
    def cells(sc,feat='SMOOTH_F1'): q=N.new('ShaderNodeTexVoronoi'); q.feature=feat; q.inputs['Scale'].default_value=sc; w=N.new('ShaderNodeVectorMath'); w.operation='ADD'; nn=N.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=sc*.7; L.new(co,nn.inputs['Vector']); k=N.new('ShaderNodeVectorMath'); k.operation='SCALE'; L.new(nn.outputs['Color'],k.inputs[0]); k.inputs[3].default_value=.7/sc; L.new(co,w.inputs[0]); L.new(k.outputs[0],w.inputs[1]); L.new(w.outputs[0],q.inputs['Vector']); return q.outputs['Distance']
    n1,n2,n3=noise(26),noise(90),noise(300,8,.7); Ed,Sa,Un,Er,Hd,No,An=[at(k) for k in ('Ed','Sa','Un','Er','Hd','No','An')]
    crease=lambda v:M('POWER',M('ABSOLUTE',M('SINE',v)),.45)                       # narrow valleys, broad ridges
    fall=lambda d,r:M('EXPONENT',M('MULTIPLY',M('POWER',M('DIVIDE',d,r),2.),-1.))
    eye=M('MULTIPLY',crease(M('ADD',M('MULTIPLY',Ed,900.),M('MULTIPLY',n2,9.))),M('MULTIPLY',fall(Ed,.021),.00060))
    ear=M('MULTIPLY',crease(M('ADD',M('MULTIPLY',Er,520.),M('MULTIPLY',n2,9.))),M('MULTIPLY',fall(Er,.024),.00060))
    neck=M('MULTIPLY',crease(M('ADD',M('MULTIPLY',Sa,170.),M('MULTIPLY',n1,14.))),M('MULTIPLY',Un,.0012))
    muz=M('MULTIPLY',crease(M('ADD',M('MULTIPLY',Sa,330.),M('MULTIPLY',n2,16.))),M('MULTIPLY',Hd,.00030))
    calm=M('SUBTRACT',1.,M('MULTIPLY',No,.75))
    h=M('ADD',M('ADD',eye,ear),M('ADD',neck,muz)); h=M('ADD',h,M('MULTIPLY',M('SUBTRACT',1.,cells(420)),M('MULTIPLY',calm,.00034))); h=M('ADD',h,M('MULTIPLY',cells(170,'DISTANCE_TO_EDGE'),M('MULTIPLY',calm,.00055))); h=M('ADD',h,M('MULTIPLY',n3,.00040)); h=M('ADD',h,M('MULTIPLY',n2,.0010))
    q=N.new('ShaderNodeBump'); q.inputs['Distance'].default_value=1.; L.new(h,q.inputs['Height']); L.new(q.outputs[0],p.inputs['Normal'])
empty(); stage(); km=clay('clay',(.30,.235,.20),.62); body=add('Clay',V_,F_,km); leather(body,km,V_)
m=clay('horn',(.20,.165,.14),.45); grooves(m); fast('Scales',V,F,m,A)
for v,f in H['Claws']: add('Claw',v,f,clay('claw',(.20,.115,.055),.4))
for v,f in H['Eyes']: add('Eye',v,f,clay('eye',(.01,.008,.007),.08))
S=float(sys.argv[2]) if len(sys.argv)>2 else 1; R=(int(1200*S),int(800*S)); spp=int(sys.argv[3]) if len(sys.argv)>3 else 20
q=sys.argv[1].split(',')
if 'side' in q: shot('/tmp/lp/s_side.png',(-.69,-6,.26),(-.69,0,.26),res=(R[0],int(R[0]*.46)),ortho=1.6,spp=spp)
if 'f34' in q: shot('/tmp/lp/s_front34.png',(.80,-1.15,.74),(-.45,-.04,.25),62,R,spp)
if 'r34' in q: shot('/tmp/lp/s_rear34.png',(-2.55,-1.25,.62),(-.72,-.02,.20),66,R,spp)
if 'head' in q: shot('/tmp/lp/s_head.png',(.12,-1.30,.40),(-.155,-.03,.315),98,R,spp)
if 'close' in q: shot('/tmp/lp/s_close.png',(-.05,-1.1,.85),(-.38,-.10,.38),110,R,spp)
print(round(time.time()-t))
