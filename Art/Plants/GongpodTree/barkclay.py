"""
GONGPOD TREE: fine relief for the clay (bark on the wood, fibre on the pods)
----------------------------------------------------------------------------
The mesh holds the big shapes. The small stuff (plates, cracks, flakes, grain)
is a height recipe worked out while rendering. Later it gets baked into a normal
map for Unreal. It adds no triangles and there is no colour in it, only relief.

The recipe runs in "bark space": round the limb, and along the limb, counted in
plates. So plates follow every bend, shrink on thin wood, and never smear.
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

def finish(g,height_m,strength=1.0):
    b=g.n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=1.0; g.t.links.new(height_m,b.inputs['Height'])
    p=next(n for n in g.n if n.type=='BSDF_PRINCIPLED'); g.t.links.new(b.outputs[0],p.inputs['Normal'])

def bark(mat):
    g=Net(mat); wr=g.split(g.attr('wr').outputs['Vector']); w,r=wr[0],wr[1]; H=[]
    for n in ('qa','qb'):
        q=g.attr(n).outputs['Vector']; old=g.step(.035,.115,r); deep=g.mul(g.m('POWER',g.m('MAXIMUM',r,.004),.80),.0350)       # metres of relief per unit: 22 mm on the trunk
        H.append(g.add(g.mul(bark_height(g,q,r),old,deep),g.mul(young_height(g,q),g.m('SUBTRACT',1.0,old),g.mul(r,.030))))
    finish(g,g.add(g.mul(H[0],g.m('SUBTRACT',1.0,w)),g.mul(H[1],w)))
    return mat

def pod(mat):
    """Hard dry pod wall. qa = (across the pod, which face, down the pod), in centimetres."""
    g=Net(mat); q=g.attr('qa').outputs['Vector']; q=g.warp(q,(.10,.3,.035),(.55,0,2.0))
    h=0
    for x,z,d,k,sh in ((.42,.020,1,.34,.17),(1.05,.035,1,.17,.18),(2.8,.07,2,.075,.2)):       # broad cords, ribs, fibres: rounded crests, sharp valleys
        a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(q,x,1,z,(k*50,0,k*9)),d,.5),-.5)); h=g.add(h,g.mul(g.m('POWER',g.step(0,sh,a),.55),k))
    a=g.m('ABSOLUTE',g.add(g.noise(g.stretch(q,.62,1,.040,(7,3,1)),2,.6),-.5)); h=g.add(h,g.mul(g.m('SUBTRACT',1.0,g.step(.002,.012,a)),-.34))        # drying cracks along the grain
    f=g.noise(g.stretch(q,.5,1,.14,(2,5,8)),4,.65); h=g.add(h,g.mul(g.step(.60,.612,f),.11),g.mul(g.step(.68,.69,f),.09),g.mul(g.noise(g.stretch(q,5,1,3.5),2,.6),.07))     # flaking skin, grit
    finish(g,g.mul(h,.0105)); return mat
