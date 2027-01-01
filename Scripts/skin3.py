# skin3.py - real skin kept real, a very fine digital grain in it, one soft wash of colour from the hair and ear, and a few hair-thin lines
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as G,zoom,minimum_filter
import digital as D,os
from digital import W,H,lin,srgb,ss,C,px,basis
L=D.LOOK
def field(shape,s,zz,ppc,arm=None):                       # the pattern: few big shapes, centred on the cheek in front of the ear, again on the neck and down the arms
    out=[]
    def fam(v,step,off=0):
        q=v/step+off; gy,gx=np.gradient(q); g=np.hypot(gx,gy)*ppc; fr=np.abs(q-np.round(q)); out.append((np.where(g<5,fr/np.maximum(g,.02),9),np.floor(q)))
    a,b=s-2.6,zz+5.2; R=np.hypot(a,b); th=np.degrees(np.arctan2(b,a))
    if shape=='wing': fam(np.degrees(np.arctan2(zz+2.0,s+2.5)),13); fam(np.hypot(s+2.5,zz+2.0),3.4,.2)
    elif shape=='rings': fam(np.minimum(R,4.2+.0005*s),1.4); fam(s*.55+zz*.83,5.5,.3)
    elif shape=='strings': fam(s+.35*np.sin(zz*.55),1.5); fam(zz+.55*s,5.2,.35)
    elif shape=='scales': k=np.round(zz/2.3); fam(np.hypot(((s+(k%2)*1.3+1.3)%2.6)-1.3,(zz-k*2.3)+1.1),1.55)
    else: fam(zz-.22*(s-3.2)**2,2.6); fam(s-.12*zz,3.4,.2)
    if arm is not None and arm.max()>0:                # arms: long slanting shapes that run with the limb, never rings round it
        keep=len(out); fam(s+.17*zz,2.9); fam(s-.11*zz,3.7,.4); A=out[keep:]; out=[(np.where(arm>.5,A[i%2][0],out[i][0]),np.where(arm>.5,A[i%2][1],out[i][1])) for i in range(keep)]
    idn=sum(v*(7.13+5.7*i) for i,(_,v) in enumerate(out)); return np.minimum.reduce([d for d,_ in out]),(np.sin(idn*12.9898)*43758.5453)%1
def go(n,who=None,view='head',relight=None,dbg=False):
    K=L[who or n]; J,P,B,bald,d,on=D.load(n,view); hdp=f'look/{n}_{view}_hairdepth.raw'; HD=np.fromfile(hdp,'f4').reshape(H,W) if os.path.exists(hdp) else None; relight=(bald is None and HD is None) if relight is None else relight
    f,r,u,t=basis(J); xx,yy=np.meshgrid((2*(np.arange(W)+.5)/W-1)*t,(1-2*(np.arange(H)+.5)/H)*t*H/W); pos=np.array(J['cam'])+d[...,None]*(f+xx[...,None]*r+yy[...,None]*u); ppc=W/2/(t*np.median(d[d<500])); eye=J['spots']['FACIAL_R_Eye'][2]
    shirt=((B.min(2)>.30)&(pos[...,2]<eye-9)).astype(float); eyes,iris,pup=D.eyeballs(B,J,ppc); white=np.clip((B.min(2)-.10)/.12,0,1)*eyes
    if relight: (P,pos,d,on,shirt,eyes,white,B,iris,pup),_=D.reshape(J,[P,pos,d,on,shirt,eyes,white,B,iris,pup])
    lum=P@[.2126,.7152,.0722]; s,zz,phi,arm=D.unwrap(pos,J); outside=1-np.clip(on*1.2,0,1)
    if HD is not None:
        far=150 if view=='head' else 260; hv=(HD>1)&(HD<far); dn=minimum_filter(d,9); hm=hv&((HD<dn-.20)|(d>far)); hair=np.clip(G(hm.astype(float),.9)*1.25,0,1)*(1-arm*(1-hm)); hair=np.maximum(hair,np.clip(G(hm.astype(float),2.2)*1.3-.25,0,1)*ss(.02,.10,np.abs(lum-G(lum,4))/(G(lum,4)+.01)))
    elif bald is None: sd=np.sqrt(np.maximum(G(lum**2,5)-G(lum,5)**2,0))/(G(lum,5)+.01); hair=np.clip(ss(.10,.24,G(sd,4))*ss(3.2,5.,zz-.035*phi+1),0,1)
    else: hair=np.clip(G(np.abs(P-bald).sum(2),1.)/np.maximum(.12*G(lum+bald@[.2126,.7152,.0722],3),.005)-.15,0,1)*(1-arm)
    hair=np.maximum(hair,outside*(lum>.008)); skin=np.clip(on,0,1)*(1-G(shirt,1.5))*(1-hair)*(1-G(eyes,1.5))
    # light: key from behind the ear, the front of the face falls away into cool shadow
    ps=np.stack([G(pos[...,i],4) for i in range(3)],-1); gx=np.gradient(ps,axis=1); gy=np.gradient(ps,axis=0); nn=np.cross(gx,gy); nn/=np.linalg.norm(nn,axis=-1,keepdims=True)+1e-6; nn*=np.sign((nn@(-f)))[...,None]
    key=np.array((-.93,-.05,.36)); key/=np.linalg.norm(key); kd=np.clip(nn@key*.85+.15,0,1)
    if relight: m=.13+1.75*kd**1.8; P=P*np.where(on>.5,m,1)[...,None]; lum=P@[.2126,.7152,.0722]
    base=np.median((lum/np.maximum(.13+1.75*kd**1.8 if relight else 1,.05))[skin>.9]) if relight else np.percentile(lum[skin>.9],60)
    shade=np.clip(lum/base,0,5)
    cool=np.array((.80,.98,1.16)); warm=np.array((1.04,1.,.97)); q=ss(1.1,.25,G(shade,10))[...,None]; gray=lum[...,None]*np.array((.90,1.0,1.10)); Q=P*(1-.34)+gray*.34; Q=Q*(warm*(1-q)+cool*q)
    # grain: rows of dots that follow the face, uneven like leather, over ALL skin
    c=max(.105,3.2/ppc); wob=.22*np.sin(zz*2.1+s*.9)*c; k=np.round((zz+wob)/(c*.9)); sx=s/c+.5*(k%2); cx=np.round(sx); rad=np.hypot(sx-cx,(zz+wob)/(c*.9)-k); cv=(np.sin(cx*127.1+k*311.7)*43758.5453)%1; dot=ss(.52,.16,rad)*(.45+.55*cv)
    rng=np.random.default_rng(7); leather=G(rng.standard_normal((H,W)),1.1); leather=np.clip(.5+.9*leather/leather.std()*.35,0,1)
    vis=np.clip(.35+.55*G(shade,6),.3,1.1); Q*=1+(skin*vis*(.34*(dot-.33)))[...,None]
    # the wash of colour: strongest by hair and ear, along the jaw and down the neck; soft edge, slightly broken by the grain
    side=ss(70,20,phi); jaw=ss(-7.5,-10.5,zz+.045*np.clip(phi-20,0,60))*ss(88,45,phi)*.85; neck=ss(-11,-13.5,zz); fh=ss(2.8,5.8,zz)*.75*ss(100,40,phi); flow=np.clip(1-(1-side*ss(4.5,1.5,zz)*.95)*(1-jaw)*(1-neck*.95)*(1-fh),0,1); flow=np.maximum(flow,arm*(.95-.45*ss(-74,-92,zz)))
    edge=np.clip(flow+(cv-.5)*.55*flow*(1-flow)*2+(leather-.5)*.25*(1-flow)*flow*2,0,1); Dl,pid=field(K['shape'],s,zz,ppc,arm)
    ear=ss(-6.5,-7.1,pos[...,0])*ss(-7.5,-6,zz)*ss(3.0,1.8,zz)*(1-arm); zone=np.clip(np.exp(-(((s-2.4)/3.0)**2+((zz+5.0)/4.2)**2)**1.6)*1.5,0,1)*(1-ear); zone=np.maximum(zone,neck*.8*(1-arm)); zone=np.maximum(zone,arm*.95); zone=G(zone,3)
    bare=(pid>.66)*zone; deep=((pid>.33)&(pid<=.66))*zone; bare=G(bare.astype(float),1.0); deep=G(deep.astype(float),1.0)
    sat=(K['a']*(1-.45*leather[...,None])+K['b']*.45*leather[...,None]); pale=.55*K['b']+.42*np.array((.86,.90,.95)); mix=np.clip(dot*.50+.34*(leather-.42)+.10*np.clip(shade-1,0,1.2)-.16*deep,0,1)[...,None]
    ink=(sat*(1.0-.25*deep[...,None])*(1-mix)+pale*mix)*(np.minimum(shade,2.3)**1.05*.52+.006)[...,None]
    al=(edge*(.90-(.30-.16*arm)*bare+.08*deep)*skin)[...,None]; Q=Q*(1-al)+ink*al
    # hair-thin lines
    lw=max(.036,1.1/ppc); ln=(ss(lw,lw*.3,Dl)*zone*np.clip(flow*1.3,0,1)*skin)[...,None]*(.55+.45*leather[...,None]); Q=Q*(1-.66*ln)+np.array((.90,.93,.96))*(.52*np.minimum(shade,2.0)[...,None]+.02)*.66*ln
    # a shadow of the same colour round the eyes
    er=np.hypot((phi-64)/17,(zz-.1)/1.5); lid=(np.exp(-er**2*1.2)*skin*.26)[...,None]; Q=Q*(1-lid)+K['a']*.35*np.minimum(shade,1.6)[...,None]*lid
    # hair: real strands, two colours
    hl=lum/np.maximum(np.percentile(lum[hair>.7],88) if (hair>.7).sum()>500 else .1,.01); hl=np.clip(hl,0,2.6)**.85; ey=px(J,J['spots']['FACIAL_R_Eye']); hx=(np.mgrid[0:H,0:W][1]-ey[0])/ppc; hy=(ey[1]-np.mgrid[0:H,0:W][0])/ppc; top=(ss(-1.5,6.5,hy+.45*hx+1.5))[...,None]
    hc=K['h'][1]*(1-top)+K['h'][0]*top; Q=Q*(1-hair[...,None])+(hc*(hl*.62)[...,None] if HD is None else P*1.0/(1+.30*P))*hair[...,None]
    ir=G(np.clip(iris,0,1),1.0)*(1-.94*np.clip(pup,0,1)); il=lum/max(np.percentile(lum[iris>.5],75) if (iris>.5).any() else .1,.01); rim=np.clip(G(np.clip(iris,0,1),max(1.5,ppc*.07))*1.9-.95,0,1); Q=Q*(1-ir[...,None])+(K['e']*((.03+.30*np.clip(il,0,1.8)**1.2)*(.35+.65*rim))[...,None]+np.clip(lum-.45,0,1)[...,None])*ir[...,None]; Q*=1-.30*(G(white*eyes,1)*(1-ir))[...,None]
    sm=G(shirt,1.5)[...,None]; Q=Q*(1-sm)+sm*np.array((.020,.023,.030))*(.15+2.2*np.minimum(lum,1.2)[...,None])
    yyn,xxn=np.mgrid[0:H,0:W]/H; fog=zoom(np.random.default_rng(4).random((8,7)),(H/8,W/7),order=3)[:H,:W]; bg=np.array((.010,.017,.028))+(.35*K['a']+np.array((.02,.05,.08)))*.10*(fog*np.exp(-(((xxn-.62)/.45)**2+((yyn-.30)/.5)**2)))[...,None]; bm=np.clip(1-on*1.05,0,1)*ss(.05,.006,G(lum,1.2))*(1-np.clip(G(hair,1.0),0,1)*.8); Q+=bg*bm[...,None]
    hi=np.clip(Q-.5,0,None); Q+=np.stack([G(hi[...,i],22) for i in range(3)],-1)*.45; vg=1-.45*(((xxn-.4)/.62)**2+((yyn-.5)/.72)**2)[...,None]; Q=np.clip(Q*np.clip(vg,.35,1),0,None)*1.28; l3=(Q@[.2126,.7152,.0722])[...,None]; Q=np.clip(l3+(Q-l3)*1.16,0,None); Q=Q*(1+Q*.30)/(1+Q*.78); y=srgb(np.clip(Q,0,1)); y=y+.20*(y*y*(3-2*y)-y)*1.6; Q=lin(np.clip(y,0,1))
    o=srgb(np.clip(Q,0,1)); o=np.clip(o+(np.random.default_rng(2).standard_normal((H,W,1))*.010),0,1); return Image.fromarray((o*255).astype(np.uint8))
if __name__=='__main__':
    for a in sys.argv[1:]: n,_,v=a.partition(':'); v=v or 'head'; go(n,view=v).save(f's3_{n}_{v}.png')
