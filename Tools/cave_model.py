# cave_model.py - flies messy approaches through the real cave models, offline (31 Dec 2026). Run Tools/cave_grid.py first.
# python cave_model.py 0 = the old 'open air' check that pinned you to walls; 1 = the game's check now.
import re,sys,numpy as np,numba as nb,math
src=open("Source/GrappleRunner/GrappleRig.cpp").read()
rows=[(n,np.array([[float(v) for v in p.replace("f","").split(",")] for p in re.findall(r"\{(-?[\d.]+f,-?[\d.]+f,-?[\d.]+f)\}",b)])) for n,b in re.findall(r'TEXT\("Cave_(\w+)"\), \{(.*)\} \}',src)]
MOUTH={"SBend":(-21,0,0),"Fork":(-23,0,0),"Cavern":(-28,0,0),"Arch":(-9,0,0),"Twist":(-26,0,-3)}
EXIT={"SBend":(21,0,0),"Fork":(23,19,2),"Cavern":(28,0,0),"Arch":(9,0,0),"Twist":(26,0,6)}
@nb.njit
def dist(D,lo,st,sc,p):
    q=np.empty(3)
    for k in range(3): q[k]=(p[k]/sc-lo[k])/st
    for k in range(3):
        if q[k]<0 or q[k]>=D.shape[k]-1: return 20.0
    i,j,k=int(q[0]),int(q[1]),int(q[2]);a,b,c=q[0]-i,q[1]-j,q[2]-k;r=0.0
    for u in range(2):
        for v in range(2):
            for w in range(2): r+=D[i+u,j+v,k+w]*(a if u else 1-a)*(b if v else 1-b)*(c if w else 1-c)
    return r*sc
RULE=int(sys.argv[1])
@nb.njit
def sweep(D,lo,st,sc,A,B,rad,shell):     # -1 = starts touching; else how far (m). shell: like Unreal, the inside of rock is empty: only its skin is solid
    W=B-A;L=math.sqrt((W**2).sum());d=dist(D,lo,st,sc,A)
    if (abs(d)<rad if shell else d<rad): return -1.0
    t=0.0;ins=d<0
    while t<L:
        d=dist(D,lo,st,sc,A+W*(t/L))
        if shell and ins and d<0: t+=.25;continue            # leaving rock through its back side isn't noticed
        if ins and d>=0:
            if d>rad: ins=False
            t+=.25;continue
        if d<rad: return t
        t+=max(d-rad,.2)
    return L
@nb.njit
def clear(D,lo,st,sc,A,B,rad):
    W=B-A;L=math.sqrt((W**2).sum())
    if L<.01: return 1.0
    if RULE==0:                                              # what the game does now
        for skip in (0.0,1.5,3.0):
            if skip>=L: return 1.0
            r=sweep(D,lo,st,sc,A+W*(skip/L),B,rad,True)
            if r>=0: return (skip+r)/L
        return 0.0
    r=sweep(D,lo,st,sc,A,B,rad,True)                         # the fix: touching something? squeeze out the first 3 m as a small ball, then the big one
    if r>=0: return r/L
    n=min(3.0,L);M=A+W*(n/L);r=sweep(D,lo,st,sc,A,M,.25,True)
    if r<0: return 0.0
    if r<n-.01: return r/L
    if n>=L: return 1.0
    r=sweep(D,lo,st,sc,M,B,rad,True)
    if r<0: return n/L
    return (n+r)/L
@nb.njit
def along(P,c):
    best=0.0;w=0.0;aw=1e9
    for k in range(len(P)-1):
        d=P[k+1]-P[k];L=math.sqrt((d**2).sum());t=min(max(((c-P[k])*d).sum()/L/L,0),1);n=P[k]+d*t;a=math.sqrt(((c-n)**2).sum())
        if a<aw: aw=a;best=w+L*t
        w+=L
    return best,aw,w
@nb.njit
def pt(P,s):
    for k in range(len(P)-1):
        d=P[k+1]-P[k];L=math.sqrt((d**2).sum())
        if s<=L: return P[k]+d*(max(s,0)/L)
        s-=L
    return P[-1].copy()
@nb.njit
def unit(v): return v/max(math.sqrt((v**2).sum()),1e-6)
@nb.njit
def see(D,lo,st,sc,P,c,L,at):            # the furthest useful point of the tunnel you could fly straight to. returns s or -1
    s=min(at+18,L)
    while s>=max(at-25,0):
        if clear(D,lo,st,sc,c,pt(P,s),1.1)>.97: return s
        s-=2.5
    return -1.0
@nb.njit
def detour(D,lo,st,sc,P,c,L,at,rnd):
    best=1e9;m=c.copy();ok=False;past=at>.3*L;E=P[-1]
    for r in (10.0,20.0,32.0):
        for a in range(12):
            for e in (-50,-20,10,40,75):
                th=a*math.pi/6;ph=e*math.pi/180;q=c+r*np.array([math.cos(th)*math.cos(ph),math.sin(th)*math.cos(ph),math.sin(ph)])
                if clear(D,lo,st,sc,c,q,1.1)<.97: continue
                dn=max(0.0,P[0][2]-25-q[2])                       # sinking under the cave is no good
                cost=(0.0 if past else 300.0)+r*.35+math.sqrt(((q-E)**2).sum())+dn*3
                if clear(D,lo,st,sc,q,E,1.1)>.97: cost-=25
                if cost<best: best=cost;m=q;ok=True
                if past: continue
                for k in range(8):
                    s=max(0.0,min(at+15-k*7.0,L)); g=pt(P,s)
                    if clear(D,lo,st,sc,q,g,1.1)>.97:
                        cost=r+math.sqrt(((q-g)**2).sum())-s*.6+dn*3
                        if cost<best: best=cost;m=q;ok=True
                        break
    return ok,m
@nb.njit
def fly(D,lo,st,sc,P,In,Out,c,v,mode,seed,trace,speed):
    np.random.seed(seed);dt=1/60;hook=False;A=c.copy();Pass=c.copy();wait=.2;hold=0.0;lim=3.0;kind=0;hits=0;last=-9.0;slow=0.0;t=0.0;hk=0;hh=0;hitthis=False;L=along(P,c)[2];n=0;passed=False;stall=0.0;Hl=0.0
    end=P[-1][0]-4;g=9.8;via=False
    while t<40 and c[0]<end:
        t+=dt;v0=v.copy();v=v-v*.06*dt;v[2]-=g*dt
        if hook:
            hold+=dt;s,aw,_=along(P,c)
            if hold>lim: hook=False;wait=np.random.uniform(.2,.5);hh+=hitthis
            elif kind==1:
                slowf=1.0
                if mode==0:
                    for a in (18.0,13.0,9.0,5.5,2.5,0.0):
                        Pass=pt(P,s+a);slowf=.55 if a<5 else 1.0
                        if clear(D,lo,st,sc,c,Pass,1.3)>.97: break
                else:
                    w=see(D,lo,st,sc,P,c,L,s)
                    if w>=0: Pass=pt(P,w);via=False
                    elif not via or ((Pass-c)**2).sum()<9:
                        ok,m=detour(D,lo,st,sc,P,c,L,s,0)
                        if ok: Pass=m;via=True
                    if ((Pass-c)**2).sum()<36: slowf=.6
                U=unit(Pass-c);al=(v*U).sum();v=v+U*min(max((speed*slowf-al)*2,-9),17)*dt;v=v-(v-U*(v*U).sum())*min(1,2.6*1.6*dt);v[2]+=g*dt
                if ((c-P[-1])**2).sum()<25: hook=False;v=v*1.06;v[2]+=2.6;wait=.3
                elif (unit(c-A)*U).sum()>.7: hook=False;wait=np.random.uniform(.2,.5);hh+=hitthis
            else:
                U=unit(Pass-c);F=math.sqrt(((Pass-c)**2).sum());al=(v*U).sum()
                if F<2.6 or (F<9 and ((Pass-c)*v).sum()<0): hook=False;v[2]+=2.6;wait=np.random.uniform(.2,.5);hh+=hitthis
                else: v=v+U*min((max(al,min(23,7+F*.9))-al)*3,17)*dt;v=v-(v-U*(v*U).sum())*min(1,2.6*dt);v[2]+=g*.55*dt
            dv=v-v0;m=math.sqrt((dv**2).sum())
            if m>42*dt: v=v0+dv*(42*dt/m)
        else:
            wait-=dt
            if wait<=0:
                T=(In+np.array([0,0,9.0]) if c[0]<In[0]-3 else c+unit(Out-c)*17+np.array([0,0,13.0]))+unit(np.random.normal(0,1,3))*3
                q=unit(T-c);r=.5
                while r<60 and dist(D,lo,st,sc,c+q*r)>.15: r+=max(.2,dist(D,lo,st,sc,c+q*r)*.8)
                if r<60:
                    A=c+q*r;hook=True;hk+=1;hold=0.0;lim=np.random.uniform(2,4);hitthis=False;s,aw,_=along(P,c);via=False;passed=False;kind=0
                    if mode==0: 
                        if L-s>6 and (aw<7.5*sc or clear(D,lo,st,sc,c,pt(P,s+3),.9)>.9): kind=1
                    elif L-s>6:
                        w=see(D,lo,st,sc,P,c,L,s)
                        if w>=0: kind=1
                        else:
                            ok,m=detour(D,lo,st,sc,P,c,L,s,0)
                            if ok: kind=1;Pass=m;via=True
                    if kind==0:
                        F=unit((A-c)*np.array([1.0,1,0]));S=np.array([-F[1],F[0],0.0]);b=-1e9
                        for dr in (4.5,7.0,10.0,13.5):
                            for asd in (0.0,3.0,-3.0,6.0,-6.0,9.0,-9.0):
                                p=A+np.array([0,0,-dr])+S*asd+F*1.2;o=p+F*15+np.array([0,0,3.5]);sco=clear(D,lo,st,sc,c,p,1.1)*6+clear(D,lo,st,sc,p,o,1.1)*4-abs(asd)/7
                                if sco>b: b=sco;Pass=p
                else: wait=.3
        nc=c+v*dt;d=dist(D,lo,st,sc,nc)
        if d<.55:
            e=.4;N=unit(np.array([dist(D,lo,st,sc,nc+np.array([e,0,0]))-dist(D,lo,st,sc,nc-np.array([e,0,0])),dist(D,lo,st,sc,nc+np.array([0,e,0]))-dist(D,lo,st,sc,nc-np.array([0,e,0])),dist(D,lo,st,sc,nc+np.array([0,0,e]))-dist(D,lo,st,sc,nc-np.array([0,0,e]))]))
            vn=(v*N).sum();sp=math.sqrt((v**2).sum())
            if vn<0:
                v=v-N*vn
                if abs(N[2])<.7: v=unit(v)*max(math.sqrt((v**2).sum()),sp*.8)+N*1.2
            nc=nc+N*(.56-d);hitthis=True
            if t-last>.3: hits+=1
            last=t
        c=nc;slow+=dt*(math.sqrt((v**2).sum())<3)
        if c[2]<P[0][2]-70: break
        if n<len(trace): trace[n]=c
        n+=1
    return t,hits,hk,hh,slow,1.0 if c[0]>=end else 0.0
def run(mode,speed=17.,N=150,show=True):
    tot=[];i=0
    for name,p in rows:
        z=np.load("/tmp/cave_grid_%s.npz"%name)
        d0=p[0]-p[1];d1=p[-1]-p[-2];q=np.vstack([p[0]+d0/np.linalg.norm(d0)*9,p,p[-1]+d1/np.linalg.norm(d1)*9]);R=[]
        for k in range(N):
            r=np.random.default_rng(k);sc=r.uniform(1.8,2.8);c=np.array([q[0][0]*sc-r.uniform(-15,25),r.uniform(-25,25),q[0][2]*sc+r.uniform(-14,18)]);v=np.array([r.uniform(8,22),r.uniform(-6,6),r.uniform(-8,4)])
            if k%2: c=np.array([r.uniform(q[0][0],q[-1][0]*.3)*sc,r.choice([-1,1])*r.uniform(12,45),r.uniform(-10,30)])   # half of them start beside the cave
            if dist(z["D"],z["lo"],float(z["st"]),sc,c)<2: continue
            R.append(fly(z["D"],z["lo"],float(z["st"]),sc,q*sc,np.array(MOUTH[name],float)*sc,np.array(EXIT[name],float)*sc,c,v,mode,k,np.zeros((1,3)),speed))
        R=np.array(R);tot.append(R)
        if show: print("  %-7s got through %3.0f%%  time %4.1f s  touches %4.1f a minute  slow %2.0f%%  hooks that touch %2.0f%%"%(name,100*R[:,5].mean(),R[:,0].mean(),R[:,1].sum()/R[:,0].sum()*60,100*R[:,4].sum()/R[:,0].sum(),100*R[:,3].sum()/max(1,R[:,2].sum())))
    R=np.vstack(tot);print("mode",mode,"speed",speed,"ALL: through %.0f%% touches/min %.1f slow %.0f%%"%(100*R[:,5].mean(),R[:,1].sum()/R[:,0].sum()*60,100*R[:,4].sum()/R[:,0].sum()))
if __name__=="__main__":
    run(1)
