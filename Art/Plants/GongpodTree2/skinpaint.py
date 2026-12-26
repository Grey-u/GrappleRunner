"""
GONGPOD (fantasy version), part 5: SKIN, BARK, FLESH AND LIGHT
--------------------------------------------------------------
Colour recipes, worked out while rendering. No photos are used.
  body   : elephant skin on the legs and arches, flaking bark on the ribbed throat,
           mud on the feet, moss on top, violet-blue flesh light inside
  pods   : hard dark pod wood with pale worn edges, light deep in the mouth
  leaves : thin, so dusk light comes through
Colours kept free for the game: saturated orange (gas) and warm gold (hooks).
"""
import bpy

class Net:
    """Short names for Blender's shader maths, so the recipe below reads easily."""
    def __init__(s,mat): s.t=mat.node_tree; s.n=s.t.nodes
    def put(s,sock,v):
        if isinstance(v,(int,float)): sock.default_value=v
        elif isinstance(v,tuple): sock.default_value=v
        else: s.t.links.new(v,sock)
    def m(s,op,a,b=0.0,c=0.0):
        x=s.n.new('ShaderNodeMath'); x.operation=op; s.put(x.inputs[0],a); s.put(x.inputs[1],b)
        if op=='MULTIPLY_ADD': s.put(x.inputs[2],c)
        return x.outputs[0]
    def add(s,*v):
        r=v[0]
        for q in v[1:]: r=s.m('ADD',r,q)
        return r
    def mul(s,*v):
        r=v[0]
        for q in v[1:]: r=s.m('MULTIPLY',r,q)
        return r
    def step(s,a,b,x):                       # 0 below a, 1 above b, straight sharp ramp
        r=s.n.new('ShaderNodeMapRange'); r.clamp=True; s.put(r.inputs['Value'],x); r.inputs['From Min'].default_value=a; r.inputs['From Max'].default_value=b; return r.outputs['Result']
    def attr(s,name):
        r=s.n.new('ShaderNodeAttribute'); r.attribute_name=name; return r
    def stretch(s,v,x,y,z,o=(0,0,0)):
        r=s.n.new('ShaderNodeVectorMath'); r.operation='MULTIPLY_ADD'; s.put(r.inputs[0],v); r.inputs[1].default_value=(x,y,z); r.inputs[2].default_value=o; return r.outputs[0]
    def noise(s,v,detail=2.0,rough=0.5,color=False):
        r=s.n.new('ShaderNodeTexNoise'); s.put(r.inputs['Vector'],v); r.inputs['Scale'].default_value=1; r.inputs['Detail'].default_value=detail; r.inputs['Roughness'].default_value=rough; return r.outputs['Color' if color else 'Fac']
    def cell(s,v,feature='F1'):
        r=s.n.new('ShaderNodeTexVoronoi'); r.feature=feature; s.put(r.inputs['Vector'],v); r.inputs['Scale'].default_value=1; return r
    def split(s,v):
        r=s.n.new('ShaderNodeSeparateXYZ'); s.put(r.inputs[0],v); return r.outputs
    def warp(s,v,scale,amount):              # push the pattern about so nothing is ruler-straight
        n=s.noise(s.stretch(v,*scale),2,color=True); c=s.n.new('ShaderNodeVectorMath'); c.operation='SUBTRACT'; s.put(c.inputs[0],n); c.inputs[1].default_value=(.5,.5,.5)
        r=s.n.new('ShaderNodeVectorMath'); r.operation='MULTIPLY_ADD'; s.put(r.inputs[0],c.outputs[0]); r.inputs[1].default_value=amount; s.put(r.inputs[2],v); return r.outputs[0]

def bark_height(g,q,rad):
    """Height of old flaking bark, about -1..1. q = bark space, z runs along the limb."""
    p=g.warp(q,(.9,.9,.45),(.55,.55,.9)); p=g.warp(p,(4,4,2.2),(.12,.12,.2))
    # 1. long plates: each has its own thickness and leans to one side
    v=g.stretch(p,1,1,.40); e=g.cell(v,'DISTANCE_TO_EDGE').outputs['Distance']; c=g.cell(v); rc=g.split(c.outputs['Color'])
    gap=g.step(.018,.060,e)
    plate=g.add(g.mul(rc[0],.55),g.mul(gap,.70))
    # 2. thin lifted rim, only on some plates
    rim=g.mul(g.step(.05,.075,e),g.m('SUBTRACT',1.0,g.step(.085,.20,e)),g.step(.35,.75,rc[1]),.34)
    # 3. flakes: torn sheets, one over another, with sharp broken edges
    f=g.add(g.noise(g.stretch(p,1.5,1.5,.62,(3,1,7)),4,.62),g.mul(rc[2],.30)); fl=0
    for i,(t,h) in enumerate(((.47,.26),(.58,.24),(.69,.24),(.80,.22))):
        fl=g.add(fl,g.mul(g.step(t,t+.010,f),h),g.mul(g.step(t,t+.012,f),g.m('SUBTRACT',1.0,g.step(t+.012,t+.05,f)),.10))
    # 4. narrow fissures that run along the limb
    a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(p,.85,.85,.085,(9,2,0)),2,.5),-.5)); fis=g.mul(g.m('SUBTRACT',1.0,g.step(.004,.020,a)),-1.15)
    a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(p,2.6,2.6,.30,(1,8,4)),2,.5),-.5)); fi2=g.mul(g.m('SUBTRACT',1.0,g.step(.003,.020,a)),-.40)
    # 5. fine grain and grit
    gr=g.add(g.mul(g.noise(g.stretch(p,13,13,1.6),3,.6),.30),g.mul(g.noise(g.stretch(p,16,16,14),2,.6),.16))
    return g.add(plate,rim,fl,fis,fi2,gr,-1.0)

def young_height(g,q):
    """Smooth young bark: faint stretch lines and rows of lenticels (breathing pores)."""
    c=g.cell(g.stretch(q,.8,.8,1.9)).outputs['Distance']; l=g.m('SUBTRACT',1.0,g.step(.13,.21,c)); s=g.m('SUBTRACT',1.0,g.step(.03,.07,c))
    a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(q,2.2,2.2,.22),2,.5),-.5))
    return g.add(g.mul(l,.45),g.mul(s,-.5),g.mul(g.step(0,.03,a),.22),g.mul(g.noise(g.stretch(q,6,6,1.2),3,.6),.45))


def finish(g,height_m,strength=1.0,name='Normal'):
    b=g.n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=1.0; g.t.links.new(height_m,b.inputs['Height'])
    p=next(n for n in g.n if n.type=='BSDF_PRINCIPLED'); g.t.links.new(b.outputs[0],p.inputs[name])

def skin_height(g,q):
    """Elephant skin, from the photos: deep creases that run round the limb, a net of
    diamonds between them, and pebbles too small to count."""
    p=g.warp(q,(.35,.35,.45),(1.1,1.1,1.0)); p=g.warp(p,(1.6,1.6,1.6),(.28,.28,.28))
    e1=g.cell(g.stretch(p,.42,.42,1.05),'DISTANCE_TO_EDGE').outputs['Distance']; e2=g.cell(g.stretch(p,1.35,1.35,2.3,(4,1,7)),'DISTANCE_TO_EDGE').outputs['Distance']; e3=g.cell(g.stretch(p,6.5,6.5,7.5)).outputs['Distance']
    a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(p,.13,.13,1.15,(2,9,4)),2,.55),-.5))
    c1=g.m('POWER',g.step(0,.16,e1),.55); c2=g.m('POWER',g.step(0,.20,e2),.6); ring=g.m('POWER',g.step(0,.10,a),.5)
    return g.add(g.mul(c1,.42),g.mul(c2,.26),g.mul(ring,.62),g.mul(e3,-.16),g.mul(g.noise(g.stretch(p,.8,.8,.8),2,.5),.35),-1.0)

def mixc(g,f,a,b):
    m=g.n.new('ShaderNodeMix'); m.data_type='RGBA'; g.put(m.inputs[0],f); 
    for s,v in ((6,a),(7,b)):
        if isinstance(v,tuple): m.inputs[s].default_value=(*v,1)
        else: g.t.links.new(v,m.inputs[s])
    return m.outputs[2]
def val(g,n): return g.attr(n).outputs['Fac']
def inv(g,x): return g.m('SUBTRACT',1.0,x)
def pr(g): return next(n for n in g.n if n.type=='BSDF_PRINCIPLED')

def body(mat,glow):
    g=Net(mat); wr=g.split(g.attr('wr').outputs['Vector']); w,r=wr[0],wr[1]; sk=val(g,'skin'); inn=val(g,'inner'); H=[];B=[];S=[]
    depth=g.mul(g.m('POWER',g.m('MAXIMUM',r,.05),.70),.050)
    for n in ('qa','qb'):
        q=g.attr(n).outputs['Vector']; bh=bark_height(g,q,r); sh=skin_height(g,q); B.append(bh); S.append(sh)
    bark=g.add(g.mul(B[0],inv(g,w)),g.mul(B[1],w)); skin=g.add(g.mul(S[0],inv(g,w)),g.mul(S[1],w))
    h=g.add(g.mul(bark,inv(g,sk),.75),g.mul(skin,sk)); fold=g.mul(g.noise(g.stretch(g.attr('qa').outputs['Vector'],1.6,1.6,.35),3,.6),.5)
    finish(g,g.mul(g.add(g.mul(h,inv(g,inn)),g.mul(fold,inn)),depth))
    geo=g.n.new('ShaderNodeNewGeometry'); pos=geo.outputs['Position']; P=g.split(pos); N=g.split(geo.outputs['Normal']); n1=g.noise(g.stretch(pos,.55,.55,.35),4,.6); n2=g.noise(g.stretch(pos,2.6,2.6,1.2,(5,2,1)),4,.65)
    cs=mixc(g,g.step(.38,.64,n1),(.140,.114,.097),(.270,.226,.190)); cs=mixc(g,g.mul(g.step(.52,.72,n2),.6),cs,(.370,.318,.268)); cs=mixc(g,inv(g,g.step(-.62,-.05,skin)),cs,(.030,.023,.020))
    cb=mixc(g,g.step(.36,.66,n2),(.165,.118,.086),(.340,.290,.238)); cb=mixc(g,inv(g,g.step(-.75,.05,bark)),cb,(.026,.018,.014)); c=mixc(g,sk,cb,cs)
    c=mixc(g,g.mul(inv(g,g.step(.15,2.3,g.add(P[2],g.mul(g.add(n1,-.5),2.6)))),.72),c,(.150,.070,.042))                       # dull red earth on the feet
    c=mixc(g,g.mul(g.step(.35,.85,N[2]),g.step(3.0,6.5,P[2]),g.step(.42,.60,n2),.85),c,(.050,.066,.026))                       # moss where rain lands
    flesh=mixc(g,g.step(.40,.62,n2),(.120,.040,.080),(.330,.150,.230)); c=mixc(g,inn,c,flesh); p=pr(g); g.t.links.new(c,p.inputs['Base Color']); g.put(p.inputs['Roughness'],g.add(.86,g.mul(inn,-.45)))
    # smouldering light in the flesh of the throat: brightest low and deep, broken up by darker veins
    vein=g.noise(g.stretch(pos,1.5,1.5,.45,(3,3,3)),4,.6); e=g.mul(inn,g.step(.40,.66,vein),glow*.26); e=g.add(e,g.mul(inn,glow*.02))
    p.inputs['Emission Color'].default_value=(.215,.075,1.0,1); g.t.links.new(e,p.inputs['Emission Strength']); return mat

def gong(mat,glow,L):
    g=Net(mat); q=g.attr('qa').outputs['Vector']; u=34*(L/1.5)**.45; q=g.warp(g.stretch(q,u,u,u),(.10,.3,.035),(.55,0,1.6)); h=0; inn=val(g,'inner'); tg=val(g,'tongue'); deep=val(g,'deep')
    for x,z,d,k,sh in ((.42,.020,1,.34,.17),(1.05,.035,1,.17,.18),(2.8,.07,2,.075,.2)):
        a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(q,x,1,z,(k*50,0,k*9)),d,.5),-.5)); h=g.add(h,g.mul(g.m('POWER',g.step(0,sh,a),.55),k))
    a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(q,.62,1,.040,(7,3,1)),2,.6),-.5)); crk=inv(g,g.step(.002,.014,a)); h=g.add(h,g.mul(crk,-.34)); f=g.noise(g.stretch(q,.5,1,.14,(2,5,8)),4,.65); fl=g.step(.60,.612,f); h=g.add(h,g.mul(fl,.12),g.mul(g.noise(g.stretch(q,5,1,3.5),2,.6),.07))
    finish(g,g.mul(h,.017*L**.8,inv(g,g.mul(tg,.8)))); n2=g.noise(g.stretch(q,.09,1,.05),4,.6)
    c=mixc(g,g.step(.05,.62,h),(.040,.020,.017),(.205,.120,.085)); c=mixc(g,g.mul(g.step(.45,.72,n2),.65),c,(.300,.225,.175)); c=mixc(g,g.mul(fl,.35),c,(.070,.036,.032)); geo=g.n.new('ShaderNodeNewGeometry')
    c=mixc(g,g.mul(g.step(.505,.56,geo.outputs['Pointiness']),.55),c,(.40,.32,.25)); c=mixc(g,inn,c,mixc(g,g.step(.30,.70,n2),(.130,.048,.085),(.340,.165,.230))); c=mixc(g,tg,c,mixc(g,g.step(.80,.95,deep),(.190,.085,.110),(.060,.030,.024))); p=pr(g); g.t.links.new(c,p.inputs['Base Color'])
    g.put(p.inputs['Roughness'],g.add(.62,g.mul(tg,-.36),g.mul(inn,-.15))); e=g.mul(inn,inv(g,g.step(.50,1.30,deep)),g.step(.30,.62,g.noise(g.stretch(q,.16,1,.05,(1,4,2)),3,.6)),glow*1.0)
    p.inputs['Emission Color'].default_value=(.215,.075,1.0,1); g.t.links.new(e,p.inputs['Emission Strength']); return mat

def leaf(mat):
    g=Net(mat); t=val(g,'tint'); c=mixc(g,g.step(0,1,t),(.026,.052,.020),(.088,.112,.038)); c=mixc(g,g.step(1.0,1.02,t),c,(.150,.062,.038)); p=pr(g); g.t.links.new(c,p.inputs['Base Color']); p.inputs['Roughness'].default_value=.5
    tr=g.n.new('ShaderNodeBsdfTranslucent'); g.t.links.new(mixc(g,.5,c,(.20,.24,.07)),tr.inputs['Color']); m=g.n.new('ShaderNodeMixShader'); m.inputs[0].default_value=.36; out=next(n for n in g.n if n.type=='OUTPUT_MATERIAL'); g.t.links.new(p.outputs[0],m.inputs[1]); g.t.links.new(tr.outputs[0],m.inputs[2]); g.t.links.new(m.outputs[0],out.inputs[0]); return mat

def ground(mat):
    g=Net(mat); pos=g.n.new('ShaderNodeNewGeometry').outputs['Position']; n=g.noise(g.stretch(pos,.35,.35,.35),5,.65); k=g.noise(g.stretch(pos,4,4,4),4,.7); c=mixc(g,g.step(.38,.62,n),(.050,.044,.024),(.048,.066,.024)); c=mixc(g,g.mul(k,.6),c,(.055,.038,.028)); g.t.links.new(c,pr(g).inputs['Base Color']); pr(g).inputs['Roughness'].default_value=.95; finish(g,g.mul(g.add(g.mul(n,.35),g.mul(k,.09)),1.0)); return mat

def air(mat,alpha):
    """Rippling air and pollen dust in the sound ring: mostly clear, pale where you look along it."""
    g=Net(mat); u=g.attr('ringuv').outputs['Vector']; q=g.split(u); soft=g.noise(g.stretch(u,2.2,2.2,0),3,.55); lw=g.n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.45; edge=g.m('POWER',lw.outputs['Facing'],1.6)
    a=g.mul(q[2],alpha,g.add(.55,g.mul(soft,.9)),g.add(.10,g.mul(edge,.95))); em=g.n.new('ShaderNodeEmission'); em.inputs[0].default_value=(.86,.88,.80,1); em.inputs[1].default_value=.95
    t=g.n.new('ShaderNodeBsdfTransparent'); m=g.n.new('ShaderNodeMixShader'); g.put(m.inputs[0],a); out=next(n for n in g.n if n.type=='OUTPUT_MATERIAL'); g.t.links.new(t.outputs[0],m.inputs[1]); g.t.links.new(em.outputs[0],m.inputs[2]); g.t.links.new(m.outputs[0],out.inputs[0]); return mat
