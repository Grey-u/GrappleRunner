# build.py - Halfsong for the browser game: takes the light model, takes OFF the wings and back legs that came from a downloaded dragon,
# puts on new ones made here from nothing, and gives him a NEW SKELETON of 131 joints: 71 down his back (one every 60 to 74 cm), 17 in each wing,
# 5 in each whisker. There are no saved movements any more: src/body.js moves every joint live, like a puppet with muscles.
# HOW TO READ IT
#   loft()    = a tube that follows a line and changes thickness on the way: arms, fingers, legs, toes, claws
#   web()     = a sheet of skin stretched between two fingers, with a scooped back edge
#   weights   = how much each joint pulls each point. A point between two joints is pulled by both, so nothing breaks when he bends.
# Axes here: x = his left and right, y = up, z = towards his tail (his nose points along -z). Metres.     Run: python3 beast/build.py
import sys,io,json,struct; sys.path[:0]=['/home/claude/web/beast','/home/claude/web']; from glb import Glb,N; import numpy as np,cv2
from PIL import Image; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.interpolate import PchipInterpolator,CubicSpline
SRC='/home/claude/web/beast/src/halfsong_from_pc_chat.glb'; g=Glb(SRC); R=np.random.default_rng(5)
sk=g.j['skins'][0]; names=[g.j['nodes'][k]['name'] for k in sk['joints']]; ID={n:i for i,n in enumerate(names)}; IB=g.get(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1); AT={n:np.linalg.inv(M)[:3,3] for n,M in zip(names,IB)}
# ------------------------------------------------ the new skeleton: name -> where it is when he stands still. Every joint starts unturned, which keeps the sums simple
Z0,ZS,ZB=-6.88,5.12,41.90; NECK,BACK=20,50; zs=np.concatenate([np.linspace(Z0,ZS,NECK+1),np.linspace(ZS,ZB,BACK+1)[1:]]); SP=len(zs); JN=['s%d'%k for k in range(SP)]; JP=[(0,3.5,z) for z in zs]
def joint(n,p): JN.append(n); JP.append(tuple(float(x) for x in p))
joint('head',(0,3.52,Z0)); joint('jaw',AT['jaw'])
WHISK=[[None]*5,[None]*5]; [joint('wh%s%d'%(S_,k),(0,0,0)) for S_ in 'LR' for k in range(5)]          # filled in below, from the whiskers themselves
for L,g_ in(('L',-1),('R',1)): joint('ua'+L,(g_*1.10,3.80,5.07)); joint('fa'+L,(g_*1.84,2.25,5.57)); joint('ha'+L,(g_*1.68,.95,4.77))
for L,g_ in(('L',-1),('R',1)): joint('th'+L,(g_*.94,3.30,21.45)); joint('sh'+L,(g_*.98,1.38,21.40)); joint('ft'+L,(g_*.97,1.55,23.38)); joint('to'+L,(g_*1.02,.32,22.62))
WING=dict(up=(.64,4.57,5.36),lo=(4.50,4.60,6.30),WH=(7.60,4.60,4.00),m0=(7.62,4.60,4.00),m1=(11.4,4.60,3.90),m2=(15.5,4.58,4.35),m3=(20.2,4.50,5.70),r0=(7.62,4.60,4.02),r1=(10.9,4.60,5.10),r2=(14.6,4.57,7.25),r3=(17.9,4.48,10.1),p0=(7.60,4.60,4.05),p1=(8.90,4.60,6.50),p2=(9.05,4.55,9.20),p3=(8.65,4.48,11.9),q0=(7.64,4.60,3.96),q1=(12.0,4.60,3.15))
for L,g_ in(('L',-1),('R',1)): [joint(k+L,(g_*v[0],v[1],v[2])) for k,v in WING.items()]
NI={n:i for i,n in enumerate(JN)}; print(len(JN),'joints')
def spine(z):          # which two back joints share a point this far along, and how much each
    t=np.clip(np.interp(z,zs,np.arange(SP)),0,SP-1); a=np.minimum(t.astype(int),SP-2); f=t-a; return a,f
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
# hand every point of his own body over to the new joints
def rehang(P,J,W,comp,big_z):          # comp = which loose piece a point is in. Small stiff pieces (chimes, spikes, strands) hang on ONE place, the long body bends smoothly
    M=np.zeros((len(P),len(JN)),np.float32); z=P[:,2].copy(); cnt=np.bincount(comp,minlength=comp.max()+1)
    for k in np.flatnonzero(cnt): 
        m=comp==k
        if not big_z(k,m): z[m]=z[m].mean()
    a,f=spine(z); R_=np.arange(len(P))
    for c_ in range(4):
        w=W[:,c_]; nm=np.array(names,object)[J[:,c_]]
        for n_ in set(nm):
            m=(nm==n_)&(w>0)
            if not m.any(): continue
            if n_ in('head','jaw'): M[m,NI[n_]]+=w[m]
            elif n_=='bell': M[m,SP-1]+=w[m]
            elif n_[:-2] in('upperArm','forearm','hand') : M[m,NI[dict(upperArm='ua',forearm='fa',hand='ha')[n_[:-2]]+n_[-1]]]+=w[m]
            elif n_.startswith('whisker'): M[m,NI['wh'+n_[-1]+'0']]+=w[m]
            else: M[R_[m],a[m]]+=w[m]*(1-f[m]); M[R_[m],a[m]+1]+=w[m]*f[m]
    return M
Cv=cv[used]; M0=rehang(V0['P'],V0['J'],V0['W'],Cv,lambda k,m:(ct==k).sum()>300)
# whiskers: walk along each one from the lip, and put five joints on the way
from scipy.sparse.csgraph import dijkstra
for S_,g_ in(('L',-1),('R',1)):
    k=[q for q in range(n) if (ct==q).sum()>300 and P[part(q)][:,1].min()<-1 and np.sign(P[part(q)][:,0].mean())==g_][0]; m=np.flatnonzero(Cv==k); Q=V0['P'][m]; _,uq=np.unique(np.round(Q,4),axis=0,return_inverse=True); uq=uq.ravel(); U_=np.zeros((uq.max()+1,3)); U_[uq]=Q; loc=np.full(len(V0['P']),-1); loc[m]=uq; T_=loc[I0[np.isin(I0[:,0],m)]]; e=np.concatenate([T_[:,[0,1]],T_[:,[1,2]],T_[:,[2,0]]]); d_=np.linalg.norm(U_[e[:,0]]-U_[e[:,1]],axis=1); lip=AT['whisker1.'+S_]; st=np.argmin(np.linalg.norm(U_-lip,axis=1)); D_=dijkstra(coo_matrix((d_,(e[:,0],e[:,1])),shape=(len(U_),)*2).tocsr(),directed=False,indices=st); far=D_[np.isfinite(D_)].max(); D_=np.where(np.isfinite(D_),D_,far); marks=np.linspace(0,far,6)[:5]
    for q,t in enumerate(marks): JP[NI['wh'+S_+str(q)]]=tuple(U_[np.argsort(np.abs(D_-t))[:10]].mean(0).tolist())
    t=D_[uq]/far*5; a_=np.clip(t.astype(int),0,4); b_=np.minimum(a_+1,4); f_=np.clip(t-a_,0,1); M0[m]=0; M0[m,[NI['wh'+S_+str(x)] for x in a_]]+=1-f_; M0[m,[NI['wh'+S_+str(x)] for x in b_]]+=f_; print('whisker',S_,'%.1f m long'%far)
# ------------------------------------------------ 2. the new parts
mesh=dict(P=[],U=[],M=[],F=[])          # points, picture place, joint weights (one number for every joint), triangles
def put(Pn,Un,Mn,F): k=sum(len(x) for x in mesh['P']); mesh['P'].append(Pn); mesh['U'].append(Un); mesh['M'].append(Mn); mesh['F'].append(np.asarray(F)+k)
def one(*js):
    w=np.zeros(len(JN)); [w.__setitem__(NI[a],b) for a,b in zip(js[::2],js[1::2])]; return w
def sat(z): a,f=spine(np.array(float(z))); w=np.zeros(len(JN)); w[a]+=1-f; w[a+1]+=f; return w          # a place on his back
class Line:          # a smooth line through points; each point says which joint carries the stretch that FOLLOWS it
    def __init__(s,pts,js,soft=.16):
        s.p=np.array(pts,float); d=np.linalg.norm(np.diff(s.p,axis=0),axis=1); s.k=np.concatenate([[0],np.cumsum(d)]); s.k/=s.k[-1]; s.f=PchipInterpolator(s.k,s.p) if len(pts)>2 else (lambda t:s.p[0]+np.asarray(t)[...,None]*(s.p[1]-s.p[0])); s.js=js; s.soft=soft
    def at(s,t): return s.f(np.clip(t,0,1))
    def w(s,t):
        t=np.clip(np.asarray(t,float),0,1); M=np.zeros(t.shape+(len(JN),)); n=len(s.js)
        for i,j in enumerate(s.js):
            a,b=s.k[i],s.k[i+1]; la=s.soft*min(b-a,a-s.k[i-1]) if i else 0; lb=s.soft*min(b-a,s.k[i+2]-b) if i+1<n else 0
            up=np.clip((t-a+la)/(2*la),0,1) if i else np.ones_like(t); dn=np.clip((t-b+lb)/(2*lb),0,1) if i+1<n else np.zeros_like(t); up=up*up*(3-2*up); dn=dn*dn*(3-2*dn); M[...,NI[j]]+=up*(1-dn)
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
    F=np.array(F); put(Pg.reshape(-1,3),np.stack([box[0]+U*(box[2]-box[0]),box[1]+V_*(box[3]-box[1])],-1).reshape(-1,2),Mg.reshape(-1,len(JN)),F[:,::-1] if flip else F)
px=lambda x0,y0,x1,y1:((x0+2)/1024,(y0+2)/1024,(x1-2)/1024,(y1-2)/1024)
BOX=dict(A=px(0,0,256,640),B=px(256,0,512,640),C=px(512,0,768,640),D=px(768,0,896,640),E=px(896,0,1024,640),arm=px(0,640,1024,704),finger=px(0,704,1024,768),claw=px(0,768,1024,800),leg=px(0,800,1024,1024))
for sgn,L in((-1,'L'),(1,'R')):
    X=lambda x,y,z:np.array([sgn*x,y,z]); at=lambda n_:np.array(JP[NI[n_+L]]); fl=sgn>0; H,EL,SH=X(*WING['WH']),X(*WING['lo']),X(*WING['up'])
    # ---- wing: the arm, four fingers with four joints each, a thumb
    arm=Line([X(.15,3.95,5.75),SH,EL,H],['s21','up'+L,'lo'+L],.22); ts=[0,.05,.10,.17,.26,.36,.46,.54,.58,.63,.72,.82,.92,1]; r=[.62,.60,.55,.50,.47,.42,.33,.29,.33,.30,.29,.25,.21,.24]; loft(arm,ts,np.array(r)*.86,np.array(r)*1.12,8,BOX['arm'],(0,1,0),fl)
    def finger(pts,js,r0):
        ln=Line(pts,js,.30); ts=np.linspace(0,1,15)**1.05; rr=r0*(1-.80*ts**1.3); rr=rr*(1+.35*sum(np.exp(-((ts-k)/.035)**2) for k in ln.k[1:-1])); rr[-1]=.012; loft(ln,ts,rr,rr*.9,5,BOX['finger'],(0,1,0),fl); return ln
    W3=lambda c_:[X(*WING[c_+str(k)]) for k in range(4)]; J3=lambda c_:[c_+str(k)+L for k in range(4)]
    mid=finger(W3('m')+[X(24.9,4.35,8.5)],J3('m'),.20); ring=finger(W3('r')+[X(19.9,4.30,14.1)],J3('r'),.18); pink=finger(W3('p')+[X(8.9,4.35,14.3)],J3('p'),.17); poin=finger([X(*WING['q0']),X(*WING['q1']),X(17.6,4.35,3.5)],['q0'+L,'q1'+L],.15)
    th=Line([H+X(.0,.0,.05),H+X(.25,.16,-.55),H+X(.10,.10,-1.15),H+X(-.35,-.25,-1.45)],['WH'+L]*3); loft(th,np.linspace(0,1,7),[.17,.18,.16,.13,.09,.05,.005],[.15,.16,.14,.12,.08,.04,.005],6,BOX['claw'],(0,1,0),fl)
    # ---- wing: the skin between them
    def web(a,b,box,nu,nv,scoop,puff,va=1.,vb=1.,out=1):
        U=np.linspace(0,1,nu)[:,None]; V_=np.linspace(.0,1,nv)[None]; e=V_*(1-scoop*np.sin(np.pi*U)**.8); pa,pb=a.at(e*va),b.at(e*vb); Pg=pa*(1-U[...,None])+pb*U[...,None]; Pg[...,1]+=puff*np.sin(np.pi*U)*np.sin(np.pi*np.clip(V_*.85+.12,0,1))+.05*np.sin(U*9.4)*V_; Mg=a.w(e*va)*(1-U[...,None])+b.w(e*vb)*U[...,None]; sheet(Pg,Mg,box,out)
    web(mid,ring,BOX['A'],8,14,.24,.75,.985,.985,fl); web(ring,pink,BOX['B'],8,14,.26,.65,.985,.985,fl); web(poin,mid,BOX['D'],4,10,.30,.25,.9,.56,fl)
    za,zb=5.9,11.2; fw=lambda t:np.stack([sat(za+(zb-za)*x) for x in np.ravel(t)]).reshape(np.shape(t)+(-1,)); fp=lambda t:X(.50,4.25,za)+np.asarray(t)[...,None]*(X(.52,4.05,zb)-X(.50,4.25,za))          # where the skin meets his side
    nu,nv=10,13; U=np.linspace(0,1,nu)[:,None]; V_=np.linspace(0,1,nv)[None]; tarm=lambda u:1-u*.80; s=np.sin(np.pi*U)**.85; Le,Ri,To=pink.at(V_*.985),fp(V_),arm.at(tarm(U)); tip,fla=pink.at(.985),fp(1.); Bo=(1-U)[...,None]*tip+U[...,None]*fla; Bo=Bo+(EL+X(0,0,.6)-Bo)*(.40*s)[...,None]; uu,vv=U[...,None],V_[...,None]
    Pg=(1-uu)*Le+uu*Ri+(1-vv)*To+vv*Bo-((1-uu)*(1-vv)*pink.at(0.)+uu*(1-vv)*fp(0.)+(1-uu)*vv*tip+uu*vv*fla); Pg[...,1]+=.55*np.sin(np.pi*U)*np.sin(np.pi*V_)
    Mg=(1-uu)*pink.w(V_*.985)+uu*fw(V_)+(1-vv)*arm.w(tarm(U))+vv*((1-uu)*pink.w(.985)+uu*fw(1.))-((1-uu)*(1-vv)*pink.w(0.)+uu*(1-vv)*fw(0.)+(1-uu)*vv*pink.w(.985)+uu*vv*fw(1.)); Mg=np.clip(Mg,0,1); sheet(Pg,Mg/Mg.sum(-1,keepdims=True),BOX['C'],fl)
    V2=np.linspace(0,1,10); U2=np.linspace(0,1,4)[:,None]; a=arm.at(1-V2*.86); b=(1-V2)[:,None]*(H+X(0,0,-.1))+V2[:,None]*X(.75,4.35,4.35); b=b+(EL-b)*(.16*np.sin(np.pi*V2))[:,None]; wb=(1-V2)[:,None]*one('WH'+L,1)+V2[:,None]*(one('up'+L,.6)+.4*sat(4.4)); u3=U2[...,None]; sheet(b[None]*(1-u3)+a[None]*u3,wb[None]*(1-u3)+arm.w(1-V2*.86)[None]*u3,BOX['E'],fl)
    # ---- back leg: a haunch, a low knee pointing forwards, a hock pointing back, a wide paw
    th_,lo,an,to_=at('th'),at('sh'),at('ft'),at('to'); leg=Line([X(.30,3.75,21.75),th_,lo,an,X(1.0,.62,23.22),to_,X(1.02,.17,22.15)],['s42','th'+L,'sh'+L,'ft'+L,'ft'+L,'to'+L],.28)
    ts=[0,.06,.13,.20,.27,.34,.40,.455,.50,.56,.63,.70,.755,.81,.86,.91,.955,1.]; lat=[.50,.60,.64,.60,.52,.43,.36,.33,.31,.30,.27,.22,.21,.20,.22,.31,.40,.36]; dep=[.85,1.02,1.08,.98,.82,.64,.50,.43,.40,.40,.33,.26,.27,.23,.23,.25,.24,.17]
    loft(leg,ts,np.array(lat)*1.04,dep,10,BOX['leg'],(1,0,0),fl,shift=[(0,0)]*18)
    for k,(dx,dz,l) in enumerate(((-.27,.05,.50),(-.09,-.06,.60),(.10,-.06,.60),(.27,.04,.52))):
        q=X(1.02+dx,.20,22.30+dz); toe=Line([q+X(0,.03,.25),q+X(dx*.18,.07,-.12),q+X(dx*.34,-.02,-l*.75)],['to'+L]*2); loft(toe,[0,.3,.6,.85,1],[.12,.145,.13,.11,.05],[.12,.15,.14,.11,.05],6,(.80,.80,.985,.99),(1,0,0),fl)
        q2=q+X(dx*.34,.02,-l*.72); cl=Line([q2+X(0,0,.10),q2+X(dx*.06,.04,-.14),q2+X(dx*.12,-.16,-.36)],['to'+L]*2); loft(cl,[0,.4,.75,1],[.066,.060,.036,.004],[.075,.065,.04,.004],5,BOX['claw'],(1,0,0),fl)
Pn=np.concatenate(mesh['P']); Un=np.concatenate(mesh['U']); Mn=np.concatenate(mesh['M']); Fn=np.concatenate(mesh['F']); top=np.argsort(-Mn,1)[:,:4]; Wn=np.take_along_axis(Mn,top,1); Wn/=Wn.sum(1,keepdims=True)
fn=np.cross(Pn[Fn[:,1]]-Pn[Fn[:,0]],Pn[Fn[:,2]]-Pn[Fn[:,0]]); ok=np.linalg.norm(fn,axis=1)>1e-7; Fn=Fn[ok]; fn=fn[ok]; _,w=np.unique(np.round(Pn,4),axis=0,return_inverse=True); w=w.ravel(); acc=np.zeros((w.max()+1,3)); [np.add.at(acc,w[Fn[:,k]],fn) for k in range(3)]; Nw=acc[w]; Nw/=np.linalg.norm(Nw,axis=1,keepdims=True)+1e-9
print('new wings and legs:',len(Fn),'triangles,',len(Pn),'points')
top0=np.argsort(-M0,1)[:,:4]; W0=np.take_along_axis(M0,top0,1); W0/=W0.sum(1,keepdims=True); V0['J'],V0['W']=top0,W0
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
h=g.j['meshes'][1]['primitives'][0]; ha=h['attributes']; hP,hN,hU,hJ,hW,hI=[g.get(ha[k]) for k in('POSITION','NORMAL','TEXCOORD_0','JOINTS_0','WEIGHTS_0')]+[g.get(h['indices']).reshape(-1,3).astype(int)]
_,hc=connected_components(coo_matrix((np.ones(len(hI)*2),(np.r_[hI[:,0],hI[:,1]],np.r_[hI[:,1],hI[:,2]])),shape=(len(hP),)*2)); print(hc.max()+1,'strands')
hM=rehang(hP,hJ.astype(int),hW,hc,lambda k,m:False); ht=np.argsort(-hM,1)[:,:4]; hw=np.take_along_axis(hM,ht,1); hw/=hw.sum(1,keepdims=True); m2=prim(hP,hN,hU,ht,hw,hI); m1=prim(V['P'],V['N'],V['U'],V['J'],V['W'],F,V['K'])
out=dict(asset=dict(version='2.0',generator='beast/build.py'),scene=0,scenes=[dict(nodes=[0,1])],nodes=[dict(mesh=0,name='Halfsong'),dict(mesh=1,name='hair')],meshes=[dict(name='Halfsong',primitives=[m1]),dict(name='hair',primitives=[m2])],materials=[dict(name='skin')],accessors=acc_,bufferViews=views,buffers=[dict(byteLength=len(B))],extras=dict(joints=JN,at=[[round(float(x),3) for x in q] for q in JP]))
out['scenes'][0]['extras']=out.pop('extras'); js=json.dumps(out,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
while len(B)%4: B.append(0)
open('/home/claude/web/models/halfsong.glb','wb').write(b'glTF'+struct.pack('<II',2,28+len(js)+len(B))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(B))+b'BIN\0'+bytes(B)); print('halfsong.glb %.1f MB, %d triangles, %d joints'%((28+len(js)+len(B))/1e6,len(F)+len(hI),len(JN)))
np.save('/home/claude/web/out3/halfsong_c.npy',np.dstack([col,np.full(col.shape[:2],255,np.uint8)])); np.save('/home/claude/web/out3/halfsong_n.npy',np.dstack([nrm,np.full(nrm.shape[:2],255,np.uint8)])); hp=np.asarray(Image.open(io.BytesIO(g.image(2))).convert('RGBA')); np.save('/home/claude/web/out3/halfsong_h.npy',hp); print('hair',hp.shape)
