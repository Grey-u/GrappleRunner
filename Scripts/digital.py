# digital.py - turns a photographed face into a stylised, digital-skinned one: face shape, mesh skin, colour flood, panels, hair, eyes, light
import numpy as np,json,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as G,map_coordinates,zoom,label,binary_dilation,binary_erosion
from scipy.spatial import ConvexHull
from PIL import ImageDraw
import os
W,H=1600,2000
lin=lambda c: np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
C=lambda *c: lin(np.array(c)/255.)
# people: flood colour, second colour, accent panel, line colour, hair near the roots/ends, eyes, panel shape
LOOK={'Aelorian':dict(a=C(34,120,196),b=C(96,214,232),c=C(236,214,170),l=C(214,244,255),h=(C(216,232,240),C(40,120,210)),e=C(70,220,255),shape='wing',skin=C(168,178,190)),
 'Edojin':dict(a=C(196,62,12),b=C(255,140,40),c=C(70,22,60),l=C(255,206,140),h=(C(40,24,24),C(255,110,20)),e=C(255,150,30),shape='rings',skin=C(120,84,72)),
 'Ifaorin':dict(a=C(176,112,10),b=C(255,206,70),c=C(20,96,92),l=C(255,238,180),h=(C(250,232,180),C(226,150,20)),e=C(255,204,40),shape='branch',skin=C(120,92,80)),
 'Liraxian':dict(a=C(104,40,190),b=C(196,120,255),c=C(226,228,240),l=C(240,224,255),h=(C(60,30,110),C(186,110,255)),e=C(190,110,255),shape='strings',skin=C(186,170,186)),
 'Manai':dict(a=C(4,110,130),b=C(40,236,220),c=C(12,40,110),l=C(190,255,246),h=(C(14,60,80),C(40,220,210)),e=C(60,255,230),shape='scales',skin=C(130,136,140)),
 'Kalarian':dict(a=C(150,26,14),b=C(240,84,36),c=C(240,190,110),l=C(255,196,150),h=(C(50,16,12),C(220,50,20)),e=C(255,120,40),shape='horns',skin=C(110,78,68)),
 'Dawnian':dict(a=C(190,60,70),b=C(255,160,70),c=C(70,40,120),l=C(255,226,170),h=(C(80,24,40),C(255,140,60)),e=C(255,180,70),shape='sun',skin=C(150,110,96)),
 'Songlani':dict(a=C(8,120,84),b=C(90,230,160),c=C(20,50,90),l=C(214,255,232),h=(C(20,50,50),C(70,220,150)),e=C(90,255,170),shape='rivers',skin=C(178,170,156))}
def load(n,view='head'):                          # new sculpted photos live in look/, the first test photos in shots/
    p=f'look/{n}_{view}' if os.path.exists(f'look/{n}_{view}.json') else f'shots/{n}'; J=json.load(open(p+'.json')); rd=lambda t: np.asarray(Image.open(f'{p}_{t}.png').convert('RGB')).astype(float)/255
    P=lin(rd('photo')); B=rd('skin'); bald=lin(rd('bald')) if os.path.exists(p+'_bald.png') else None
    d=np.fromfile(p+'_depth.raw','f4').reshape(1000,800); far=220 if view=='body' else 130; on=(d>1)&(d<far+40*(view=='body')); w=G(on.astype(float),2.5); d=np.where(on,G(np.where(on,d,0),2.5)/np.maximum(w,1e-3),999); return J,P,B,bald,zoom(d,2,order=1),zoom(on.astype(float),2,order=1)
def eyeballs(B,J,ppc):                            # finds the open part of each eye from the white of the eye, then the coloured ring inside it
    E=np.zeros((H,W)); I=np.zeros((H,W)); PU=np.zeros((H,W)); wht=(B.min(2)>.12)&(B.max(2)-B.min(2)<.18)
    for k in ('FACIAL_R_Eye','FACIAL_L_Eye'):
        q=J['spots'][k]; x,y=px(J,(q[0],q[1]+1.3,q[2])); yy,xx=np.mgrid[0:H,0:W]; m=wht&(np.hypot((xx-x)/(1.9*ppc),(yy-y)/(1.1*ppc))<1); lab,n=label(m)
        if not n: continue
        sz=np.bincount(lab.ravel()); sz[0]=0; keep=np.isin(lab,np.where(sz>max(12,.06*sz.max()))[0]); pts=np.argwhere(keep)[:,::-1]
        if len(pts)<20: continue
        h=pts[ConvexHull(pts).vertices]; im=Image.new('L',(W,H)); ImageDraw.Draw(im).polygon([tuple(map(float,p)) for p in h],fill=255); e=np.asarray(im)>0; e=binary_dilation(e,iterations=max(1,int(ppc*.03))); iris=e&~binary_dilation(keep,iterations=max(1,int(ppc*.02)))
        lab,n=label(binary_erosion(iris,iterations=max(1,int(ppc*.04))))
        if n: sz=np.bincount(lab.ravel()); sz[0]=0; iris=binary_dilation(lab==sz.argmax(),iterations=max(1,int(ppc*.05)))&e
        c=np.argwhere(iris).mean(0); rad=np.sqrt(iris.sum()/np.pi); E+=e; I+=iris; PU+=np.hypot(yy-c[0],xx-c[1])<rad*.36
    return np.clip(E,0,1),np.clip(I,0,1),np.clip(PU,0,1)
def unwrap(pos,J):                                # one continuous skin map: round the head and neck, then along each arm
    S=J['spots']; eye=S['FACIAL_R_Eye'][2]; X,Y,Z=pos[...,0],pos[...,1],pos[...,2]; phi=np.degrees(np.arctan2(Y-3,-X)); s=np.radians(phi)*7.6; zz=Z-eye; arm=np.zeros(X.shape)
    for k in 'lr':
        if 'upperarm_'+k not in S: continue
        ch=[np.array(S[b+k]) for b in ('upperarm_','lowerarm_','hand_','middle_01_')]; best=np.full(X.shape,1e9); run=0
        for a,b in zip(ch[:-1],ch[1:]):
            ax=b-a; L=np.linalg.norm(ax); ax/=L; v=pos-a; t=v@ax; tc=np.clip(t,-2 if run==0 else 0,L+(14 if b is ch[-1] else 0)); q=v-tc[...,None]*ax; dist=np.linalg.norm(q,axis=-1)
            e1=np.cross(ax,(0,1,0)); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1); use=(dist<best)&(dist<9)&(np.abs(X)>13); best=np.where(use,dist,best); ang=np.arctan2(q@e2,q@e1)
            s=np.where(use,ang*4.2,s); zz=np.where(use,-30-run-t,zz); phi=np.where(use,20,phi); arm=np.where(use,1,arm); run+=L
    return s,zz,phi,arm
def basis(J):
    _,p,y=np.radians(J['rot']); f=np.array((np.cos(p)*np.cos(y),np.cos(p)*np.sin(y),np.sin(p))); r=np.array((-np.sin(y),np.cos(y),0)); u=np.array((-np.sin(p)*np.cos(y),-np.sin(p)*np.sin(y),np.cos(p))); return f,r,u,np.tan(np.radians(J['fov']/2))
def px(J,q):
    f,r,u,t=basis(J); v=np.array(q)-np.array(J['cam']); z=v@f; return (v@r/z/t+1)/2*W,(1-v@u/z/t*W/H)/2*H
def reshape(J,chans):                            # bigger eyes, slimmer nose, sharper jaw. Every picture is bent the same way
    yy,xx=np.mgrid[0:H,0:W].astype(float); dx=np.zeros((H,W)); dy=np.zeros((H,W)); S=J['spots']; eR=S['FACIAL_R_Eye']; eL=S['FACIAL_L_Eye']; z=eR[2]; nt=S['FACIAL_C_NoseTip']
    def scale(c,rx,ry,kx,ky):
        g=np.exp(-(((xx-c[0])/rx)**2+((yy-c[1])/ry)**2)**1.5); dx[:]+=(xx-c[0])*(1/kx-1)*g; dy[:]+=(yy-c[1])*(1/ky-1)*g
    def push(c,rx,ry,mx,my):
        g=np.exp(-(((xx-c[0])/rx)**2+((yy-c[1])/ry)**2)); dx[:]-=mx*g; dy[:]-=my*g
    a=px(J,(eR[0]-.2,eR[1]+1.6,z)); b=px(J,(eL[0],eL[1]+1.6,z)); scale(a,165,120,1.30,1.42); scale(b,95,115,1.22,1.40)
    n=px(J,(nt[0]-.6,nt[1]-1.2,nt[2])); scale(n,120,110,.80,.90)
    m=px(J,(-1.5,nt[1]-1.6,nt[2]-3.6)); scale(m,150,80,.88,1.0)
    push(px(J,(-6.3,2,z-9.5)),190,190,34,-26); push(px(J,(-4.5,8,z-11.3)),220,120,14,-34); push(px(J,(0,11.5,z-11.4)),120,110,-4,10)     # jaw corner in and up, a small pointed chin
    push(px(J,(-5.6,8.5,z-5.6)),110,120,20,0)                                                                                          # hollow under the cheekbone
    c=[yy+dy,xx+dx]; out=[]
    for A in chans: out.append(np.stack([map_coordinates(A[...,i],c,order=1,mode='nearest') for i in range(A.shape[-1])],-1) if A.ndim==3 else map_coordinates(A,c,order=1,mode='nearest'))
    return out,(lambda q:None)
def panels(shape,s,z,phi,eye,ppc=59.):                   # big shapes that run over the whole skin. Returns distance to the nearest line (cm) and a number per panel
    zz=z-eye; L=[]
    def fam(v,step,off=0):                       # a family of evenly spaced lines through a field
        q=v/step+off; gy,gx=np.gradient(q); g=np.hypot(gx,gy)*ppc; fr=np.abs(q-np.round(q)); ok=np.abs(g)<4; L.append((np.where(ok,fr/np.maximum(g,.02),9),np.floor(q+.5*0)))
    if shape=='wing': fam(np.degrees(np.arctan2(zz+3.5,s+3.2)),15); fam(np.hypot(s+3.2,zz+3.5)+.10*zz,3.1)
    elif shape=='rings':
        for cx,cz in ((3.6,-5.5),(4.0,-15.5)): r=np.hypot(s-cx,zz-cz); fam(np.where(r<4.9,r,4.9+.001*s),1.05)
        fam(s*.5+zz*.86,5.2,.3); fam(s*.5-zz*.86,5.2,.1)
    elif shape=='strings': fam(s+.10*zz+.16*np.sin(zz*1.1),1.35); fam(zz+.45*s,7.0,.35)
    elif shape=='scales': k=np.round(zz/1.9); fam(np.hypot(((s+(k%2)*1.1+1.1)%2.2)-1.1,(zz-k*1.9)+.9),1.28); fam(zz+.1*s*s*.3,6.5)
    elif shape=='horns': fam(zz-.22*(s-3.2)**2,2.3); fam(s-.12*zz,4.4,.2)
    elif shape=='sun': fam(np.degrees(np.arctan2(zz+8,s-3.4)),18); r=np.hypot(s-3.4,zz+8); fam(r,2.6)
    elif shape=='branch': fam(s-.30*zz*np.sign(np.sin(zz*.35))+.3*np.sin(zz),2.2); fam(zz+.55*s,3.4)
    elif shape=='rivers': fam(s+.5*np.sin(zz*.55)+.22*np.sin(zz*1.3),1.7); fam(np.hypot((s-4)*.9,zz+7),2.8)
    D=np.minimum.reduce([a for a,_ in L]); idn=sum(b*(7.13+5.7*i) for i,(_,b) in enumerate(L)); return D,(np.sin(idn*12.9898)*43758.5453)%1
def go(n,who=None,bend=None,view='head'):
    K=LOOK[who or n]; J,P,B,bald,d,on=load(n,view); bend=(bald is None) if bend is None else bend; ppc=W/2/(np.tan(np.radians(J['fov']/2))*np.median(d[d<500])); f,r,u,t=basis(J); xx,yy=np.meshgrid((2*(np.arange(W)+.5)/W-1)*t,(1-2*(np.arange(H)+.5)/H)*t*H/W)
    pos=np.array(J['cam'])+d[...,None]*(f+xx[...,None]*r+yy[...,None]*u); S=J['spots']; eye=S['FACIAL_R_Eye'][2]; er=np.array(S['FACIAL_R_Eye']); el=np.array(S['FACIAL_L_Eye'])
    shirt=((B.min(2)>.30)&(pos[...,2]<eye-9)).astype(float); eyes,iris,pup=eyeballs(B,J,ppc); white=np.clip((B.min(2)-.10)/.12,0,1)*eyes
    if bend: (P,pos,d,on,shirt,eyes,white,B,iris,pup),_=reshape(J,[P,pos,d,on,shirt,eyes,white,B,iris,pup])
    lum=P@[.2126,.7152,.0722]; X,Y,Z=pos[...,0],pos[...,1],pos[...,2]; s,zz,phi,arm=unwrap(pos,J)
    sd=np.sqrt(np.maximum(G(lum**2,5)-G(lum,5)**2,0))/(G(lum,5)+.01); scalp=np.clip(ss(3.2,5.0,zz-.035*phi+1.0)+ss(18,4,phi)*ss(-.5,2.,zz)*(X>-7.4),0,1)
    hair=np.clip(ss(.10,.24,G(sd,4))*scalp,0,1); outside=(1-np.clip(on*1.2,0,1)); hair=np.maximum(hair,outside*(lum>.004)); hair=hair if bald is None else np.maximum(np.clip(G(np.abs(P-bald).sum(2),1.2)/np.maximum(.10*G(lum+(bald@[.2126,.7152,.0722]),3),.006),0,1),outside*(lum>.006)); hair=hair*(1-arm); skin=np.clip(on,0,1)*(1-G(shirt,1.5))*(1-hair)*(1-G(eyes,2))
    # 1. smoother, cooler, more sculpted skin
    soft=np.stack([G(P[...,i]*(skin>.5),7)/np.maximum(G((skin>.5)*1.,7),.05) for i in range(3)],-1); Q=P*(1-.72*skin[...,None])+soft*.72*skin[...,None]
    base=np.median(lum[skin>.9]); sl=soft@[.2126,.7152,.0722]; shade=np.clip(sl/base,0,4)**1.42*.66+.012
    tone0=np.median(soft[skin>.9],0); tone0=tone0/tone0.mean(); own=(.55*tone0+.45*K['skin']/K['skin'].mean())*base*.95; toon=own*shade[...,None]*1.25; Q=Q*(1-.80*skin[...,None])+toon*.80*skin[...,None]
    det=np.clip(lum/np.maximum(sl,.004),.5,1.7); Q*=1+(det[...,None]-1)*.35*skin[...,None]
    # 2. the mesh: rows of tiny raised cells over every bit of skin
    cell=max(.112,4.4/ppc); k=np.round(zz/(cell*.87)); sx=s/cell+.5*(k%2); cx=np.round(sx); mx,mz=sx-cx,zz/(cell*.87)-k; rad=np.hypot(mx,mz*.9); cellv=(np.sin(cx*127.1+k*311.7)*43758.5453)%1
    dome=ss(.56,.20,rad); glint=np.clip(.55*mz-.45*mx,-.5,.5)*ss(.6,.3,rad)
    # 3. colour floods in from the hair, ear and neck and breaks up cell by cell towards the middle of the face
    flow=np.clip(ss(62,14,phi+1.1*np.clip(zz+1,-9,0)*-1*.0)+ss(-9.2,-12.0,zz)*.9*ss(95,40,phi)+ss(-11.5,-13.5,zz)+ss(2.6,5.2,zz)*.55,0,1); flow=np.clip(flow+.10*np.sin(zz*.9+s),0,1)*(1-.0*skin)
    inn=ss(-.16,.16,flow-.16-.62*cellv*(1-flow)-.0); inn=np.clip(inn*flow**.55,0,1)
    D,pid=panels(K['shape'],s,zz+eye,phi,eye,ppc); flow=np.maximum(flow,arm*(.95-.35*ss(-70,-88,zz))); inn=np.maximum(inn,arm*ss(-.2,.2,flow-.9*cellv*(1-flow)-.2)); ear=ss(-6.5,-7.1,X)*ss(-7.5,-6,zz)*ss(3.0,1.8,zz); pid=pid*(1-(ear>.3)); tone=np.where(pid>.88,2,np.where(pid>.55,1,0)); pb=(.66+.62*((pid*7.77)%1)); pc=pb[...,None]*np.where((tone==2)[...,None],K['c'],np.where((tone==1)[...,None],K['b'],K['a'])); cellb=.66+.68*cellv
    col=pc*cellb[...,None]*(.30+.85*dome[...,None]+.9*glint[...,None]); w=(inn*skin*np.where(tone==2,.58,np.where(tone==1,.74,.84)))[...,None]
    Q=Q*(1-w)+col*(shade[...,None]*1.25+.03)*w
    Q*=1+skin[...,None]*(1-.6*w)*(.42*(dome[...,None]-.62)+.62*glint[...,None])                    # the mesh shows on bare skin as well
    near=np.clip(flow*1.15+.10,0,1); ln=(ss(max(.036,1.3/ppc),max(.010,.35/ppc),D)*near*skin*(1-ear))[...,None]; gl=(G(ln[...,0],7))[...,None]; Q=Q*(1-.62*ln)+K['l']*(.10+.85*shade[...,None])*.62*ln+K['b']*gl*.10
    # 4. hair in two colours, 5. coloured eyes that catch light
    hl=np.clip(lum/np.maximum(np.percentile(lum[hair>.6],80) if (hair>.6).any() else .1,.02),0,2.4)**.8; mixh=ss(20,70,phi)[...,None]*ss(1,8,zz)[...,None]; mixh=np.where((outside>.5)[...,None],ss(0,9,(px(J,J['spots']['FACIAL_R_Eye'])[1]-np.mgrid[0:H,0:W][0])/ppc)[...,None],mixh)
    hc=K['h'][1]*(1-mixh)+K['h'][0]*mixh; Q=Q*(1-hair[...,None])+hc*hl[...,None]*.72*hair[...,None]
    ir=np.clip(iris,0,1)*(1-.92*np.clip(pup,0,1)); bright=.55+.45*ss(.004,.05,lum)
    Q=Q*(1-ir[...,None])+(Q*.35+K['e']*(.26+1.7*lum[...,None])*bright[...,None])*ir[...,None]; Q=Q*(1-.25*(white*eyes)[...,None])
    # 6. light: dark clothes, coloured rim, misty background
    sm=G(shirt,1.5)[...,None]; Q=Q*(1-sm)+(sm*np.array((.030,.034,.042))*(.25+1.5*lum[...,None])); edge=np.clip(1-G(on,26),0,1)*np.clip(on,0,1)*ss(.5,0,xx/t); Q+=K['b']*edge[...,None]*.80
    yyn,xxn=np.mgrid[0:H,0:W]/H; bg=K['a']*.030+K['b']*(.085*np.exp(-(((xxn-.16)/.33)**2+((yyn-.34)/.40)**2)))[...,None]+np.array((.010,.016,.026)); rng=np.random.default_rng(4); fog=zoom(rng.random((9,8)),(H/9,W/8),order=3)[:H,:W]; bg=bg*(.55+.8*fog[...,None]); bm=np.clip(1-on*1.05,0,1)*np.exp(-lum*26); Q+=bg*bm[...,None]
    Q=Q*np.array((.96,1.0,1.06)); hi=np.clip(Q-.55,0,None); Q+=np.stack([G(hi[...,i],26) for i in range(3)],-1)*.5; Q=Q/(1+.18*Q); return Image.fromarray((np.clip(srgb(np.clip(Q,0,1)),0,1)*255).astype(np.uint8))
if __name__=='__main__':
    for n in sys.argv[1:]:
        n,_,v=n.partition(':'); v=v or 'head'; go(n,view=v).save(f'dig_{n}_{v}.png')
