# build.py - Halfsong for the browser game: takes the light model, takes OFF the wings and back legs that came from a downloaded dragon,
# and puts on new ones made here from nothing. Same skeleton, so every movement still fits.
# HOW TO READ IT
#   loft()    = a tube that follows a line and changes thickness on the way: arms, fingers, legs, toes, claws
#   web()     = a sheet of skin stretched between two fingers, with a scooped back edge
#   weights   = how much each joint pulls each point. A point between two joints is pulled by both, so nothing breaks when he bends.
# Axes here: x = his left and right, y = up, z = towards his tail (his nose points along -z). Metres.     Run: python3 beast/build.py
import sys,io,json,struct; sys.path[:0]=['/home/claude/web/beast','/home/claude/web']; from glb import Glb,N; import numpy as np,cv2
from PIL import Image; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.interpolate import PchipInterpolator,CubicSpline
SRC='/home/claude/web/beast/src/halfsong_from_pc_chat.glb'; g=Glb(SRC); R=np.random.default_rng(5)
sk=g.j['skins'][0]; names=[g.j['nodes'][k]['name'] for k in sk['joints']]; ID={n:i for i,n in enumerate(names)}; IB=g.get(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); AT={n:np.linalg.inv(M)[:3,3] for n,M in zip(names,IB)}
# ------------------------------------------------ 1. take him apart
p=g.j['meshes'][0]['primitives'][0]; A=p['attributes']; P,Nn,UV,J,W=[g.get(A[k]) for k in('POSITION','NORMAL','TEXCOORD_0','JOINTS_0','WEIGHTS_0')]; I=g.get(p['indices']).reshape(-1,3).astype(int)
_,u=np.unique(np.round(P,4),axis=0,return_inverse=True); u=u.ravel(); E=np.concatenate([I[:,[0,1]],I[:,[1,2]]]); n,c=connected_components(coo_matrix((np.ones(len(E)),(u[E[:,0]],u[E[:,1]])),shape=(u.max()+1,)*2)); cv=c[u]; ct=cv[I[:,0]]
part=lambda q:(cv==q); span=lambda q:np.ptp(P[part(q)],0); big=[q for q in range(n) if (ct==q).sum()>500]
wings=[q for q in big if span(q)[0]>40]; legs=[q for q in big if 3<span(q)[0]<5 and P[part(q)][:,2].min()>15]; assert len(wings)==1 and len(legs)==1; gone=np.isin(ct,wings+legs); print('taken off:',gone.sum(),'borrowed triangles')
# wipe their places out of the skin picture too
col=np.asarray(Image.open(io.BytesIO(g.image(1))).convert('RGB')).copy(); nrm=np.asarray(Image.open(io.BytesIO(g.image(0))).convert('RGB').resize((1024,1024),Image.LANCZOS)).copy()
def area(t,S,grow): m=np.zeros((S,S),np.uint8); [cv2.fillConvexPoly(m,(UV[q]*S*16).astype(np.int32),255,shift=4) for q in t]; return cv2.dilate(m,np.ones((grow,grow),np.uint8))>0
for pic,S,flat in((col,2048,(216,214,211)),(nrm,1024,(128,128,255))): k=area(I[gone],S,13)&~area(I[~gone],S,5); pic[k]=flat; print('wiped %.1f%% of the picture'%(100*k.mean()))
I=I[~gone]; used=np.unique(I); new=np.full(len(P),-1); new[used]=np.arange(len(used)); V0=dict(P=P[used],N=Nn[used],U=UV[used],J=J[used].astype(int),W=W[used],K=np.zeros(len(used))); I0=new[I]
# ------------------------------------------------ 2. the new parts
mesh=dict(P=[],U=[],M=[],F=[])          # points, picture place, joint weights (one number for every joint), triangles
def put(Pn,Un,Mn,F): k=sum(len(x) for x in mesh['P']); mesh['P'].append(Pn); mesh['U'].append(Un); mesh['M'].append(Mn); mesh['F'].append(np.asarray(F)+k)
def one(*js):          # one('back25',.5,'thigh.L',.5)
    w=np.zeros(len(names)); [w.__setitem__(ID[a],b) for a,b in zip(js[::2],js[1::2])]; return w
class Line:          # a smooth line through points; each point says which joint carries the stretch that FOLLOWS it
    def __init__(s,pts,js,soft=.16):
        s.p=np.array(pts,float); d=np.linalg.norm(np.diff(s.p,axis=0),axis=1); s.k=np.concatenate([[0],np.cumsum(d)]); s.k/=s.k[-1]; s.f=PchipInterpolator(s.k,s.p) if len(pts)>2 else (lambda t:s.p[0]+np.asarray(t)[...,None]*(s.p[1]-s.p[0])); s.js=js; s.soft=soft
    def at(s,t): return s.f(np.clip(t,0,1))
    def w(s,t):
        t=np.clip(np.asarray(t,float),0,1); M=np.zeros(t.shape+(len(names),)); n=len(s.js)
        for i,j in enumerate(s.js):
            a,b=s.k[i],s.k[i+1]; la=s.soft*min(b-a,a-s.k[i-1]) if i else 0; lb=s.soft*min(b-a,s.k[i+2]-b) if i+1<n else 0
            up=np.clip((t-a+la)/(2*la),0,1) if i else np.ones_like(t); dn=np.clip((t-b+lb)/(2*lb),0,1) if i+1<n else np.zeros_like(t); up=up*up*(3-2*up); dn=dn*dn*(3-2*dn); M[...,ID[j]]+=up*(1-dn)
        return M/M.sum(-1,keepdims=True)
def loft(line,ts,ra,rb,sides,box,ref,flip,twist=0.,shift=None,cap=True):          # ra = thickness along ref, rb = across it. box = place in the picture (u0,v0,u1,v1)
    ts=np.asarray(ts,float); C=line.at(ts); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); ref=np.array(ref,float); s2=np.cross(T,ref); s2/=np.linalg.norm(s2,axis=1,keepdims=True); s1=np.cross(s2,T); a=np.linspace(0,2*np.pi,sides+1)+twist
    if shift is not None: C=C+s1*np.array([x[0] for x in shift])[:,None]+s2*np.array([x[1] for x in shift])[:,None]
    Pn=C[:,None]+np.cos(a)[None,:,None]*s1[:,None]*np.array(ra)[:,None,None]+np.sin(a)[None,:,None]*s2[:,None]*np.array(rb)[:,None,None]; n=len(ts); u=np.linspace(box[0],box[2],n)[:,None]+np.zeros((1,sides+1)); v=box[1]+(box[3]-box[1])*np.abs(np.linspace(-1,1,sides+1))[None]+np.zeros((n,1))          # the picture is mirrored half way round, so there is no seam
    F=[]
    for i in range(n-1):
        for k in range(sides): x=i*(sides+1)+k; y=x+sides+1; F+=[[x,x+1,y],[x+1,y+1,y]]
    F=np.array(F); put(Pn.reshape(-1,3),np.stack([u,v],-1).reshape(-1,2),np.repeat(line.w(ts),sides+1,0),F[:,::-1] if flip else F)
def sheet(Pg,Mg,box,flip):
    a,b=Pg.shape[:2]; U,V_=np.meshgrid(np.linspace(0,1,a),np.linspace(0,1,b),indexing='ij'); F=[]
    for i in range(a-1):
        for k in range(b-1): x=i*b+k; F+=[[x,x+1,x+b],[x+1,x+b+1,x+b]]
    F=np.array(F); put(Pg.reshape(-1,3),np.stack([box[0]+U*(box[2]-box[0]),box[1]+V_*(box[3]-box[1])],-1).reshape(-1,2),Mg.reshape(-1,len(names)),F[:,::-1] if flip else F)
px=lambda x0,y0,x1,y1:((x0+2)/1024,(y0+2)/1024,(x1-2)/1024,(y1-2)/1024)
BOX=dict(A=px(0,0,256,640),B=px(256,0,512,640),C=px(512,0,768,640),D=px(768,0,896,640),E=px(896,0,1024,640),arm=px(0,640,1024,704),finger=px(0,704,1024,768),claw=px(0,768,1024,800),leg=px(0,800,1024,1024))
for sgn,L in((-1,'.L'),(1,'.R')):
    X=lambda x,y,z:np.array([sgn*x,y,z]); at=lambda n:AT[n+L]; fl=sgn>0; H=at('wingHand'); EL=at('lowerWing'); SH=at('upperWing')
    # ---- wing: the arm, four fingers, a thumb
    arm=Line([X(.15,3.95,5.75),SH,EL,H],['root','upperWing'+L,'lowerWing'+L],.22); ts=[0,.05,.10,.17,.26,.36,.46,.54,.58,.63,.72,.82,.92,1]; r=[.62,.60,.55,.50,.47,.42,.33,.29,.33,.30,.29,.25,.21,.24]; loft(arm,ts,np.array(r)*.86,np.array(r)*1.12,8,BOX['arm'],(0,1,0),fl)
    def finger(pts,js,r0,nodes):
        ln=Line(pts,js,.12); ts=np.linspace(0,1,13)**1.05; rr=r0*(1-.80*ts**1.3); rr=rr*(1+.35*sum(np.exp(-((ts-k)/.035)**2) for k in nodes)); rr[-1]=.012; loft(ln,ts,rr,rr*.9,5,BOX['finger'],(0,1,0),fl); return ln
    M4,M7,R2,R5,K2,K5,T3=[at(n) for n in('wingMiddle4','wingMiddle7','wingRing2','wingRing5','wingPinky2','wingPinky5','wingPointer3')]
    mid=finger([H,at('wingMiddle1'),M4,M7,X(24.9,4.35,8.5)],['wingHand'+L,'wingMiddle1'+L,'wingMiddle4'+L,'wingMiddle7'+L],.20,(.03,.43))
    ring=finger([H,R2,R5,X(19.0,4.45,11.3),X(19.9,4.30,14.1)],['wingHand'+L,'wingRing2'+L,'wingRing5'+L,'wingRing5'+L],.18,(.2,.55))
    pink=finger([H,K2,K5,X(8.9,4.35,14.3)],['wingHand'+L,'wingPinky2'+L,'wingPinky5'+L],.17,(.2,.7))
    poin=finger([H,T3,X(15.6,4.55,2.75),X(17.6,4.35,3.5)],['wingHand'+L,'wingPointer3'+L,'wingPointer3'+L],.15,(.5,))
    th=Line([H+X(.0,.0,.05),H+X(.25,.16,-.55),H+X(.10,.10,-1.15),H+X(-.35,-.25,-1.45)],['wingHand'+L]*3); loft(th,np.linspace(0,1,7),[.17,.18,.16,.13,.09,.05,.005],[.15,.16,.14,.12,.08,.04,.005],6,BOX['claw'],(0,1,0),fl)
    # ---- wing: the skin between them
    def web(a,b,box,nu,nv,scoop,puff,va=1.,vb=1.,out=1):
        U=np.linspace(0,1,nu)[:,None]; V_=np.linspace(.0,1,nv)[None]; e=V_*(1-scoop*np.sin(np.pi*U)**.8); pa,pb=a.at(e*va),b.at(e*vb); Pg=pa*(1-U[...,None])+pb*U[...,None]; Pg[...,1]+=puff*np.sin(np.pi*U)*np.sin(np.pi*np.clip(V_*.85+.12,0,1))+.05*np.sin(U*9.4)*V_; Mg=a.w(e*va)*(1-U[...,None])+b.w(e*vb)*U[...,None]; sheet(Pg,Mg,box,out)
    web(mid,ring,BOX['A'],8,12,.24,.75,.985,.985,fl); web(ring,pink,BOX['B'],8,12,.26,.65,.985,.985,fl); web(poin,mid,BOX['D'],4,10,.30,.25,.9,.56,fl)
    fw=lambda t:np.stack([(1-x)*one('root',1)+x*one('back08',1) for x in np.ravel(t)]).reshape(np.shape(t)+(-1,)); fp=lambda t:X(.50,4.25,5.9)+np.asarray(t)[...,None]*(X(.52,4.05,11.2)-X(.50,4.25,5.9))          # where the skin meets his side
    nu,nv=10,12; U=np.linspace(0,1,nu)[:,None]; V_=np.linspace(0,1,nv)[None]; T=lambda f,t:f(np.asarray(t)); tarm=lambda u:1-u*.80; s=np.sin(np.pi*U)**.85; Le,Ri,To=pink.at(V_*.985),fp(V_),arm.at(tarm(U)); tip,fla=pink.at(.985),fp(1.); Bo=(1-U)[...,None]*tip+U[...,None]*fla; Bo=Bo+(EL+X(0,0,.6)-Bo)*(.40*s)[...,None]; uu,vv=U[...,None],V_[...,None]
    Pg=(1-uu)*Le+uu*Ri+(1-vv)*To+vv*Bo-((1-uu)*(1-vv)*pink.at(0.)+uu*(1-vv)*fp(0.)+(1-uu)*vv*tip+uu*vv*fla); Pg[...,1]+=.55*np.sin(np.pi*U)*np.sin(np.pi*V_)
    Mg=(1-uu)*pink.w(V_*.985)+uu*fw(V_)+(1-vv)*arm.w(tarm(U))+vv*((1-uu)*pink.w(.985)+uu*fw(1.))-((1-uu)*(1-vv)*pink.w(0.)+uu*(1-vv)*fw(0.)+(1-uu)*vv*pink.w(.985)+uu*vv*fw(1.)); Mg=np.clip(Mg,0,1); sheet(Pg,Mg/Mg.sum(-1,keepdims=True),BOX['C'],fl)
    V2=np.linspace(0,1,10); U2=np.linspace(0,1,4)[:,None]; a=arm.at(1-V2*.86); b=(1-V2)[:,None]*(H+X(0,0,-.1))+V2[:,None]*X(.75,4.35,4.35); b=b+(EL-b)*(.16*np.sin(np.pi*V2))[:,None]; wb=(1-V2)[:,None]*one('wingHand'+L,1)+V2[:,None]*one('upperWing'+L,.6,'root',.4); u3=U2[...,None]; sheet(b[None]*(1-u3)+a[None]*u3,wb[None]*(1-u3)+arm.w(1-V2*.86)[None]*u3,BOX['E'],fl)
    # ---- back leg: a haunch, a low knee pointing forwards, a hock pointing back, a wide paw
    th_,lo,an=at('thigh'),at('lowerLeg'),at('ankle'); leg=Line([X(.30,3.75,21.75),th_+X(-.05,0,-.05),lo+X(.06,.10,-.28),an+X(0,.02,.0),X(1.0,.62,23.22),X(1.02,.30,22.70),X(1.02,.17,22.15)],['back25','thigh'+L,'lowerLeg'+L,'ankle'+L,'ankle'+L,'ankle'+L],.28)
    ts=[0,.06,.13,.20,.27,.34,.40,.455,.50,.56,.63,.70,.755,.81,.86,.91,.955,1.]; lat=[.50,.60,.64,.60,.52,.43,.36,.33,.31,.30,.27,.22,.21,.20,.22,.31,.40,.36]; dep=[.85,1.02,1.08,.98,.82,.64,.50,.43,.40,.40,.33,.26,.27,.23,.23,.25,.24,.17]
    loft(leg,ts,np.array(lat)*1.04,dep,10,BOX['leg'],(1,0,0),fl,shift=[(0,0)]*18)
    for k,(dx,dz,l) in enumerate(((-.27,.05,.50),(-.09,-.06,.60),(.10,-.06,.60),(.27,.04,.52))):
        q=X(1.02+dx,.20,22.30+dz); toe=Line([q+X(0,.03,.25),q+X(dx*.18,.07,-.12),q+X(dx*.34,-.02,-l*.75)],['ankle'+L]*2); loft(toe,[0,.3,.6,.85,1],[.12,.145,.13,.11,.05],[.12,.15,.14,.11,.05],6,(.80,.80,.985,.99),(1,0,0),fl)
        q2=q+X(dx*.34,.02,-l*.72); cl=Line([q2+X(0,0,.10),q2+X(dx*.06,.04,-.14),q2+X(dx*.12,-.16,-.36)],['ankle'+L]*2); loft(cl,[0,.4,.75,1],[.066,.060,.036,.004],[.075,.065,.04,.004],5,BOX['claw'],(1,0,0),fl)
Pn=np.concatenate(mesh['P']); Un=np.concatenate(mesh['U']); Mn=np.concatenate(mesh['M']); Fn=np.concatenate(mesh['F']); top=np.argsort(-Mn,1)[:,:4]; Wn=np.take_along_axis(Mn,top,1); Wn/=Wn.sum(1,keepdims=True)
fn=np.cross(Pn[Fn[:,1]]-Pn[Fn[:,0]],Pn[Fn[:,2]]-Pn[Fn[:,0]]); ok=np.linalg.norm(fn,axis=1)>1e-7; Fn=Fn[ok]; fn=fn[ok]; _,w=np.unique(np.round(Pn,4),axis=0,return_inverse=True); w=w.ravel(); acc=np.zeros((w.max()+1,3)); [np.add.at(acc,w[Fn[:,k]],fn) for k in range(3)]; Nw=acc[w]; Nw/=np.linalg.norm(Nw,axis=1,keepdims=True)+1e-9
print('new wings and legs:',len(Fn),'triangles,',len(Pn),'points')
V=dict(P=np.concatenate([V0['P'],Pn]),N=np.concatenate([V0['N'],Nw]),U=np.concatenate([V0['U'],Un]),J=np.concatenate([V0['J'],top]),W=np.concatenate([V0['W'],Wn]),K=np.concatenate([V0['K'],np.ones(len(Pn))])); F=np.concatenate([I0,Fn+len(V0['P'])])
# ------------------------------------------------ 3. save
B=bytearray(); acc_=[]; views=[]
def add(x,kind,ct,norm=False,mm=False):
    x=np.ascontiguousarray(x); 
    while len(B)%4: B.append(0)
    views.append(dict(buffer=0,byteOffset=len(B),byteLength=x.nbytes)); B.extend(x.tobytes()); a=dict(bufferView=len(views)-1,componentType=ct,count=int(x.size//N[kind]),type=kind); 
    if norm: a['normalized']=True
    if mm: q=x.reshape(-1,N[kind]); a['min']=[float(v) for v in q.min(0)]; a['max']=[float(v) for v in q.max(0)]
    acc_.append(a); return len(acc_)-1
def w8(W): q=np.floor(W*255+.5).astype(int); q[np.arange(len(q)),q.argmax(1)]+=255-q.sum(1); return q.astype(np.uint8)
def prim(P,Nn,U,J,W,F,K=None):
    n8=np.concatenate([np.round(Nn*127).astype(np.int8),np.zeros((len(Nn),1),np.int8)],1); at=dict(POSITION=add(P.astype(np.float32),'VEC3',5126,mm=True),NORMAL=None,TEXCOORD_0=add(np.round(np.clip(U,0,1)*65535).astype(np.uint16),'VEC2',5123,True),JOINTS_0=add(J.astype(np.uint8),'VEC4',5121),WEIGHTS_0=add(w8(W),'VEC4',5121,True)); at['NORMAL']=add(Nn.astype(np.float32),'VEC3',5126)
    if K is not None: at['_PART']=add(np.stack([K,K*0,K*0,K*0],1).astype(np.uint8),'VEC4',5121)
    return dict(attributes=at,indices=add(F.astype(np.uint16).ravel(),'SCALAR',5123),material=0)
h=g.j['meshes'][1]['primitives'][0]; ha=h['attributes']; m2=prim(g.get(ha['POSITION']),g.get(ha['NORMAL']),g.get(ha['TEXCOORD_0']),g.get(ha['JOINTS_0']),g.get(ha['WEIGHTS_0']),g.get(h['indices']).reshape(-1,3)); m1=prim(V['P'],V['N'],V['U'],V['J'],V['W'],F,V['K'])
j=g.j; seen={}
def keep(i,kind): 
    if i not in seen: a=j['accessors'][i]; x=g.get(i); seen[i]=add(x.astype(np.float32),a['type'],5126,mm=kind=='t')
    return seen[i]
anims=[]
for a in j['animations']:
    S=[]; C=[]
    for ch in a['channels']:
        s=a['samplers'][ch['sampler']]; x=g.get(s['output']); path=ch['target']['path']
        if path=='scale': continue
        if path=='translation' and np.ptp(x,0).max()<.004: continue          # this joint never slides: leave the track out
        S.append(dict(input=keep(s['input'],'t'),output=keep(s['output'],'v'),interpolation='LINEAR')); C.append(dict(sampler=len(S)-1,target=ch['target']))
    anims.append(dict(name=a['name'],channels=C,samplers=S))
out=dict(asset=dict(version='2.0',generator='beast/build.py'),scene=0,scenes=j['scenes'],nodes=j['nodes'],meshes=[dict(name='Halfsong',primitives=[m1]),dict(name='hair',primitives=[m2])],materials=[dict(name='skin')],skins=[dict(joints=sk['joints'],inverseBindMatrices=add(g.get(sk['inverseBindMatrices']).astype(np.float32),'MAT4',5126))],animations=anims,accessors=acc_,bufferViews=views,buffers=[dict(byteLength=len(B))])
for nd in out['nodes']:
    if 'mesh' in nd: nd['skin']=0
js=json.dumps(out,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
while len(B)%4: B.append(0)
open('/home/claude/web/models/halfsong.glb','wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(B))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(B))+b'BIN\0'+bytes(B)); print('halfsong.glb %.1f MB, %d triangles'%((28+len(js)+len(B))/1e6,len(F)))
np.save('/home/claude/web/out3/halfsong_c.npy',np.dstack([col,np.full(col.shape[:2],255,np.uint8)])); np.save('/home/claude/web/out3/halfsong_n.npy',np.dstack([nrm,np.full(nrm.shape[:2],255,np.uint8)])); hp=np.asarray(Image.open(io.BytesIO(g.image(2))).convert('RGBA')); np.save('/home/claude/web/out3/halfsong_h.npy',hp); print('hair',hp.shape)
