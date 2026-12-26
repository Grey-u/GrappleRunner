"""
GONGPOD (fantasy version), part 1: THE POSE
-------------------------------------------
One organism, half tree, half forest elephant, carrying double gongs.
Everything that moves is driven by a few numbers from 0 to 1:

  stand   0 = kneeling on folded legs      1 = standing tall
  spread  0 = arches curled in, asleep     1 = arches thrown wide
  open    0 = pods shut like clams         1 = pod lips flared
  slit    0 = throat slits closed          1 = throat slits open
  glow    0 = dark inside                  1 = violet-blue light deep inside
  flare   0 = throat at rest               1 = throat ribs pushed out by the note
  hit     0 = nothing                      1 = the struck pair kicks up, its tongue swings
  gust    0 = leaves at rest               1 = leaves of the struck arch blown back

This file turns those numbers into bones (centre lines with a thickness).
body.py and gongs.py grow the solid shapes round them.
Units are metres, z is up, x is right, y is away from the main camera.
"""
import numpy as np

ASLEEP=dict(stand=0.,spread=0.,open=0.,slit=0.,glow=0.,flare=0.,hit=0.,gust=0.)
AWAKE =dict(stand=1.,spread=1.,open=1.,slit=1.,glow=1.,flare=0.,hit=0.,gust=0.)

mix=lambda a,b,t: np.asarray(a,float)*(1-t)+np.asarray(b,float)*t
rad=np.radians

# ---- five legs: direction round the body, thickness, small personal differences
#      (the two fattest stand under the heaviest gongs)
LEGS=[dict(a=-38,s=1.10,toe=5,out=.10),dict(a=28,s=1.16,toe=5,out=-.05),dict(a=101,s=1.00,toe=5,out=.05),
      dict(a=172,s=.96,toe=5,out=.15),dict(a=242,s=1.03,toe=5,out=-.02)]
# ---- five arches, in size order round the tree like a snail shell. pod = length of one gong pod
ARCHES=[dict(a=-8, pod=5.0,yaw=70,nap=62,  rise=1.0),
        dict(a=62, pod=3.9,yaw=-12, nap=20, rise=.97),
        dict(a=127,pod=2.95,yaw=26,nap=-15, rise=.95),
        dict(a=186,pod=2.15,yaw=-64,nap=-60,rise=1.0),
        dict(a=236,pod=1.5,yaw=-28, rise=1.0)]

BARREL_H=6.3          # from the hips to the shoulders
def body_z(p):
    """Height of the bottom of the hollow body."""
    return 1.35*(1-p['stand'])+6.05*p['stand']

def barrel_axis(p,t):
    """Middle line of the body, t=0 hips, t=1 shoulders. It leans away from the biggest gongs, like someone carrying a bucket."""
    t=np.asarray(t,float); lean=mix(.25,.62,p['stand'])
    return np.stack([-lean*t**1.4+.10*np.sin(3*t),.12*np.sin(2.2*t),body_z(p)+BARREL_H*t*mix(.90,1,p['stand'])],-1)

def smooth(P,n=2):
    P=np.array(P,float)
    for _ in range(n): P[1:-1]=.25*P[:-2]+.5*P[1:-1]+.25*P[2:]
    return P

def resample(P,n):
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,:3],axis=0),axis=1))]; t=np.linspace(0,s[-1],n)
    return np.stack([np.interp(t,s,P[:,k]) for k in range(P.shape[1])],1)

def leg_bones(p):
    """Each leg: hip, knee, ankle, then a broad foot whose toes are roots.
    Proportions from elephants: a column with hardly any taper, foot about as
    wide as 1/6 of the shoulder height, joints low and thick.
    Folding: the thigh swings out level, the shin tucks back under, as when an elephant kneels."""
    out=[]; k=p['stand']; z0=body_z(p)
    for i,L in enumerate(LEGS):
        a=rad(L['a']); s=L['s']; R=np.array([np.cos(a),np.sin(a),0]); T=np.array([-R[1],R[0],0]); Z=np.array([0,0,1.])
        hip=barrel_axis(p,mix(.16,.17,k))+R*mix(1.55,1.45,k)
        th=rad(mix(-24+4*np.sin(i*1.9),-57-5*np.sin(i*2.1),k))      # thigh angle below level
        A,Bn=3.75*s**.3,2.95*s**.3
        knee=hip+A*(np.cos(th)*R+np.sin(th)*Z)+T*.18*np.sin(i*2.7)
        sh=rad(mix(-170,-86+4*np.sin(i*3.3),k)); 
        tuck=(1-k)*(-R*.30+T*.95)*(-1 if i in (1,3) else 1)*[1,1,0]+(1-k)*-R*.25*(1 if i in (1,3) else 0); sd=mix(tuck/(np.linalg.norm(tuck)+1e-9),np.cos(sh)*R+np.sin(sh)*Z,k); sd/=np.linalg.norm(sd); ank=knee+Bn*mix(.86,1,k)*sd+T*.10*k      # asleep: the shin tucks round sideways, foot against the next leg
        if k<1:                                                  # while folded the shin lies along the ground
            ank[2]=mix(.62,ank[2],k)
        fz=ank[2]; foot=ank+(sd*.35*(1-k)+R*.22*k); foot[2]=mix(.45,.42,k); 
        if k>.98: ank[2]=max(ank[2],.95)
        knee[2]=max(knee[2],.95)
        # one smooth line down the leg with a thickness at each point (elephant: thick thigh, tight below the knee, wide at the foot)
        P=np.array([hip-R*.25+Z*.75,hip+.0*R,mix(hip,knee,.45)+R*.10*k,mix(hip,knee,.82)+R*.12,knee+R*.10*k,mix(knee,ank,.30),mix(knee,ank,.72),ank,mix(ank,foot,.7)])
        r=np.array([1.05,1.18,1.02,.80,.80,.66,.61,.68,.80])*s*mix([1,1,.95,.90,.86,.86,.9,.95,.95],[1]*9,k)
        C=smooth(resample(np.c_[P,r],23),2)
        out.append(dict(P=C[:,:3],R=C[:,3],kind=0,k=.95,leg=i,joint=(knee,ank),foot=foot,dir=R))
        # buttress blade: the root ridge that runs from the shoulder down the outside of the thigh
        top=barrel_axis(p,.62)+R*mix(2.35,2.38,k); b=np.array([top,mix(top,hip,.45)+R*mix(1.25,.72,k),mix(hip,knee,.42)+R*mix(.25,1.02,k)+Z*mix(1.05,.18,k),mix(hip,knee,.86)+R*mix(.10,.70,k)+Z*mix(.72,.05,k),mix(knee,ank,.35)+R*mix(.35,.50,k)+Z*mix(.3,0,k)])
        C=smooth(resample(np.c_[b,np.array([.20,.30,.30,.24,.12])*s],15),2); out.append(dict(P=C[:,:3],R=C[:,3],kind=0,k=.55,leg=i))
        # root toes: thick, knuckled, gripping
        n=L['toe']; fd=sd*(1-k)+R*k; fa=np.arctan2(fd[1],fd[0])
        for j in range(n):
            u=(j-(n-1)/2)/((n-1)/2); aa=fa+rad(78)*u+.10*np.sin(j*3+i); D=np.array([np.cos(aa),np.sin(aa),0]); N=np.array([-D[1],D[0],0])
            ln=mix(1.25,2.0,k)*s*(1-.30*abs(u))*(1+.16*np.sin(j*2.3+i*1.7)); t=np.linspace(0,1,9)[:,None]; g=foot*[1,1,0]
            z=.40*(1-t)**.8*s+.17*np.sin(np.pi*np.clip(t*1.25,0,1))*(1-t)+.10-.22*t**2.2
            Q=g+D*(.42*s+ln*t)+N*(.16*np.sin(3.2*t+j+i)*t)+Z*z; rr=(.30*(1-t[:,0])**.65+.092+.055*np.exp(-((t[:,0]-.42)/.14)**2))*s*(1-.12*abs(u))
            out.append(dict(P=Q,R=rr,kind=1,k=.30,leg=i))
            for m in range(2):                                   # rootlets gripping the soil
                c=[4,6][m]; sg=(-1)**(j+m); q=Q[c]; d2=D*np.cos(.75)+N*sg*np.sin(.75); tt=np.linspace(0,1,6)[:,None]; l2=ln*[.55,.38][m]
                out.append(dict(P=q+d2*l2*tt+N*.10*np.sin(4*tt+j)*tt-Z*(.10*tt+.12*tt**2),R=rr[c]*.62*(1-tt[:,0])**.7+.075,kind=1,k=.14,leg=i))
        # heel pad
        Q=np.array([foot+Z*.20-R*.30,foot+Z*.12+R*.28]); out.append(dict(P=Q,R=np.array([.78,.70])*s,kind=0,k=.40,leg=i))
    return out

def arch_line(p,A,i):
    """A limb like a bent gong handle that is also an elephant's trunk. We draw it by
    steering: at every step along the limb we know which way it is heading."""
    k=p['spread']; q=(A['pod']/5)**.62; a=rad(A['a']); R=np.array([np.cos(a),np.sin(a),0]); T=np.array([-R[1],R[0],0]); Z=np.array([0,0,1.])
    L=16.2*q*A['rise']; n=64; s=np.linspace(0,1,n)
    awake=74-168*np.clip((s-.16)/.84,0,1)**1.02+12*np.exp(-((s-.05)/.10)**2)
    awake=np.interp(s,[0,.12,.30,.55,.75,.90,1],[58,76,62,8,-48,-70,-78])
    sleep=np.interp(s,[0,.10,.24,.42,.60,.78,.90,1],[62,88,76,14,-52,-86,-104,-104])
    h=rad(mix(sleep,awake,k)); h=h-rad(16)*p['hit']*(i==0)*np.sin(np.pi*s)*-1*np.clip(s-.3,0,1)
    st=L/(n-1); r=np.r_[0,np.cumsum(np.cos(h[:-1])*st)]; z=np.r_[0,np.cumsum(np.sin(h[:-1])*st)]
    side=(.55*np.sin(2.6*s+i*1.9)-.55*np.sin(i*1.9))*q*s**.5+(1-k)*1.1*q*s**2*(-1)**i
    base=barrel_axis(p,.93)+R*1.30
    P=base+r[:,None]*R+z[:,None]*Z+side[:,None]*T
    P+= (.05*q*np.stack([np.sin(9*s+i),np.sin(7*s+2*i),0*s],1))
    w=np.interp(s,[0,.07,.2,.45,.7,.88,1],[1.22,1.00,.74,.56,.43,.36,.40])*q**.85*1.05
    return P,w,h,R,T

def arch_bones(p):
    out=[]
    for i,A in enumerate(ARCHES):
        P,w,h,R,T=arch_line(p,A,i)
        out.append(dict(P=P,R=w,kind=2,k=min(1.0,.85*(A['pod']/5)**.4),arch=i))
    return out

def pair_frame(p,i):
    """Where pair i hangs and which way it looks: origin, and three axes
    (side = from one pod to the other, front = way the mouths tip, down)."""
    A=ARCHES[i]; P,w,h,R,T=arch_line(p,A,i); tip=P[-1]; d=P[-1]-P[-4]; d/=np.linalg.norm(d); k=p['spread']
    y=rad(mix(A.get('nap',A['yaw']*.35),A['yaw']-28*p['hit']*(i==0),k)); side=np.cos(y)*T+np.sin(y)*R; Z=np.array([0,0,1.])
    front=np.cross(side,Z); front*=np.sign(front@R); front/=np.linalg.norm(front)
    tilt=rad(mix(-10,33,k)+42*p['hit']*(i==0))                       # awake: mouths tip up and outward; struck: they kick
    down=-Z*np.cos(tilt)+front*np.sin(tilt); f2=front*np.cos(tilt)+Z*np.sin(tilt)
    return tip,side,f2,down,w[-1]
