"""
GONGPOD (fantasy version), part 4: THE MANE
-------------------------------------------
No crown. Feathery oil-bean fronds grow only along the backs of the arches and over
the shoulders, like the crest of an animal. They lie back along the limb and sag.
gust 0..1 blows the struck arch's fronds away from the sound.
"""
import numpy as np, pose as Q, foliage
unit=foliage.unit
def grow(p,seed=5):
    rng=np.random.default_rng(seed); VV=[];FF=[];TT=[];off=0
    def put(o,d,L,kind,arch):
        nonlocal off
        v,f=foliage.leaf(o,unit(d),L,rng,kind); VV.append(v);FF.append(f+off);TT.append(np.full(len(v),rng.random()+(1.0 if rng.random()<.10 else 0)));off+=len(v)
    for i,A in enumerate(Q.ARCHES):
        P,w,h,R,T=Q.arch_line(p,A,i); q=(A['pod']/5)**.62; n=len(P); tan=np.gradient(P,axis=0); tan/=np.linalg.norm(tan,axis=1)[:,None]; back=np.cross(T,tan); back*=np.sign((back[8]*([0,0,1]-R)).sum())
        s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; L0=s[-1]; x=.02*L0
        while x<.83*L0:
            u=x/L0; c=[np.interp(x,s,P[:,k]) for k in range(3)]; b=unit(np.array([np.interp(x,s,back[:,k]) for k in range(3)])); t=unit(np.array([np.interp(x,s,tan[:,k]) for k in range(3)])); r=np.interp(x,s,w)
            for sd in (-1,0,1):
                a=.55*sd+rng.normal(0,.16); o=np.array(c)+r*.90*(b*np.cos(a)+T*np.sin(a)); blow=p['gust']*(i==0)
                d=b*(.50+.25*(sd==0))+T*(1.05*sd+rng.normal(0,.22))+t*rng.uniform(.35,.9)
                wind=np.array([-.95,.1,.55]); d=unit(d)*(1-.80*blow)+unit(wind+rng.normal(0,.16,3))*1.0*blow
                L=rng.uniform(.95,1.55)*q**.6*(.62+.5*np.sin(np.pi*min(1,u/.83)**.7))*(1.0+.12*blow)
                put(o,d,L,1 if (rng.random()<.34) else 0,i)
            x+=.27*q**.5*rng.uniform(.75,1.25)
    # shoulders and the top of the throat
    top=Q.barrel_axis(p,1.0)
    for k in range(120):
        a=rng.uniform(0,6.283); rr=1.75*np.sqrt(rng.random()); o=top+np.array([np.cos(a)*rr,np.sin(a)*rr,1.08-.42*rr**1.5]); put(o,np.array([np.cos(a),np.sin(a),.75-.2*rr])+rng.normal(0,.2,3),rng.uniform(.9,1.5),1 if rng.random()<.4 else 0,-1)
    return np.vstack(VV),np.vstack(FF),np.concatenate(TT)
