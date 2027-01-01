# cheek_marks.py - the cheek design of each people in Nyxos. All drawn from scratch from what Grey's docs say about them.
# No real tribe's markings and no film character's pattern is copied.
# Each picture is a cheek seen from the side: left edge = ear, right edge = nose, top = temple, bottom = jaw.
import numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter,label
S=1024; K=2; W=S*K
def new(): im=Image.new('L',(W,W),0); return im,ImageDraw.Draw(im)
def P(x,y): return (x*W,y*W)
def line(d,pts,w,v=255,taper=None):
    n=len(pts)
    for i in range(n-1):
        t=i/max(n-2,1); k=1 if taper is None else taper(t); r=max(w*k*W/2,.6)
        a,b=P(*pts[i]),P(*pts[i+1]); d.line([a,b],fill=v,width=max(int(r*2),1)); d.ellipse([b[0]-r,b[1]-r,b[0]+r,b[1]+r],fill=v)
def dot(d,x,y,r,v=255): d.ellipse([(x-r)*W,(y-r)*W,(x+r)*W,(y+r)*W],fill=v)
def ring(d,x,y,r,w,v=255): d.ellipse([(x-r)*W,(y-r)*W,(x+r)*W,(y+r)*W],outline=v,width=int(w*W))
def curve(p0,p1,p2,p3,n=90): return [tuple((1-t)**3*np.array(p0)+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t*t*np.array(p2)+t**3*np.array(p3)) for t in np.linspace(0,1,n)]
ends=lambda t: max(.12,math.sin(math.pi*min(max(t,0),1))**.6)
tail=lambda t: max(.1,(1-t)**.7)
def aelorian():                                  # wind over a wing: long streams fan out from the ear, and short barbs between them read as feathers
    f,d=new(); C=[]
    for i in range(8):
        t=i/7; c=curve((.05,.47+.04*t),(.30,.24+.40*t),(.55,.20+.62*t),(.93-.30*t*t,.13+.80*t)); C.append(c); line(d,c,.0062-.0025*abs(t-.3),255,ends)
    for a,b in zip(C[:-1],C[1:]):
        for k in range(20,84,5): line(d,[a[k],b[min(k+7,89)]],.0024,210)
    return f
def edojin():                                    # craft and glowing magic: cast-bronze beadwork plaits folded into each other
    f,d=new()
    for k in range(3):
        cx,cy=.50-.05*k,.25+.235*k; R=.118-.008*k
        for j in range(4): ring(d,cx,cy,R-j*.026,.006 if j else .0105)
        for a in range(18): t=a/18*2*math.pi; dot(d,cx+(R+.022)*math.cos(t),cy+(R+.022)*math.sin(t),.0062)
    for s in (-1,1):
        line(d,[(.475+s*(.185+.030*math.sin(y*26))-.10*(y-.12),y) for y in np.linspace(.10,.90,160)],.0075,255,ends)
        line(d,[(.475+s*(.185-.030*math.sin(y*26))-.10*(y-.12),y) for y in np.linspace(.10,.90,160)],.0075,255,ends)
    return f
def ifaorin():                                   # lineage: a family tree. One line for the oldest ancestor, splitting with every generation
    f,d=new(); N=5; lev=[[(.10,.56)]]
    for g in range(1,N+1):
        n=2**g; R=.10+.145*g; sp=.30+.085*g; lev.append([(.03+R*math.cos(a)*1.02,.56+R*math.sin(a)*.86) for a in np.linspace(-sp-.12,sp-.02,n)])
    line(d,[(.02,.575),(.10,.56)],.012)
    for g in range(N):
        for i,p in enumerate(lev[g]):
            for c in (lev[g+1][2*i],lev[g+1][2*i+1]): line(d,curve(p,(p[0]+.07,p[1]),(c[0]-.07,c[1]),c,30),.0095*.76**g)
            dot(d,*p,.0125*.80**g)
        q=lev[g+1]; line(d,[q[int(k)] for k in np.linspace(0,len(q)-1,len(q))],.0022,190) if g>0 else None      # brothers, sisters and cousins joined by an arc
    for p in lev[N]: dot(d,*p,.0068)
    return f
def dawnian():                                   # the festival of dawn: a sun rising off the cheekbone, its rays turning into leaves, light on the water under it
    f,d=new(); cx,cy=.45,.60
    for j in range(4): r=.060+j*.030; line(d,[(cx+r*math.cos(t),cy+r*math.sin(t)) for t in np.linspace(math.pi*1.02,math.pi*1.98,60)],.0070-.0010*j)
    for ringn,(r0,L0,n,wd) in enumerate(((.165,.15,13,.020),(.255,.19,12,.024))):
        for i in range(n):
            a=math.pi*(1.05+(.90/(n-1))*i); L=L0*(.72+.36*math.sin(math.pi*i/(n-1))); u=np.array((math.cos(a),math.sin(a))); q=np.array((-u[1],u[0])); o=np.array((cx,cy))
            for s in (-1,1): line(d,[tuple(o+u*(r0+L*t)+s*q*wd*math.sin(math.pi*t**.8)**1.1) for t in np.linspace(0,1,40)],.0040)
            line(d,[tuple(o+u*r0),tuple(o+u*(r0+L*.82))],.0024,220)
    line(d,curve((.08,.625),(.3,.595),(.56,.655),(.86,.60)),.0085,255,ends)
    for i in range(7): w=.30-.036*i; y=.665+.036*i; line(d,[(cx-.02*i+x,y+.008*math.sin(x*42+i*1.7)) for x in np.linspace(-w,w*.9,70)],.0050-.0003*i,235,ends)
    return f
def kalarian():                                  # hunters and storytellers: a herd coming towards you, horn inside horn, and the trail of hooves they left
    f,d=new(); cx=.45
    for i in range(6):
        k=1-.145*i; cy=.70-.018*i
        for s in (-1,1):
            o=curve((cx+s*.012,cy),(cx+s*.33*k,cy-.05*k),(cx+s*.12*k,cy-.30*k),(cx+s*.40*k,cy-.56*k)); line(d,o,.0135*k+.002,255,tail)
            if i<5:
                k2=1-.145*(i+1); c2=.70-.018*(i+1); o2=curve((cx+s*.012,c2),(cx+s*.33*k2,c2-.05*k2),(cx+s*.12*k2,c2-.30*k2),(cx+s*.40*k2,c2-.56*k2))
                for q in range(14,80,8): line(d,[o[q],o2[q]],.0026,215)
    for i in range(5):
        y=.755+.046*i; x=cx-.035*i+(.022 if i%2 else -.022)
        for s in (-1,1): d.polygon([P(x+s*.0045,y),P(x+s*.019,y+.012),P(x+s*.016,y+.032),P(x+s*.0045,y+.029)],fill=255)
    return f
def liraxian():                                  # music: a harp of silver strings strung between two long curves, one plucked, with jewels where the notes fall
    f,d=new(); A=curve((.10,.20),(.34,.10),(.62,.14),(.90,.30)); B=curve((.14,.60),(.28,.84),(.44,.90),(.52,.92)); line(d,A,.0105,255,ends); line(d,B,.0085,255,ends)
    A2=[(x,y-.030) for x,y in A]; line(d,A2,.0032,220,ends)
    for i in range(12):
        t=int(6+i*6.9); a,b=np.array(A[t]),np.array(B[t]); n=np.array((-(b-a)[1],(b-a)[0]))/np.linalg.norm(b-a); amp=.016*math.exp(-((i-5)/.9)**2)
        line(d,[tuple(a+(b-a)*u+n*amp*math.sin(u*math.pi*7)*math.sin(math.pi*u)) for u in np.linspace(0,1,130)],.0036+.0012*(i%3==0),255)
        u=.28+.20*math.sin(i*1.3)+.22; p=a+(b-a)*u; r=.0125 if i%2 else .0085
        d.polygon([P(p[0],p[1]-r*1.7),P(p[0]+r,p[1]),P(p[0],p[1]+r*1.7),P(p[0]-r,p[1])],fill=255)
    return f
def manai():                                     # deep water: rows of living light like those down a deep-sea fish, scales between them, and the edge of a gill
    f,d=new()
    for j in range(8):
        for i in range(15-j):
            t=(i+.5*(j%2))/14; x=.10+.76*t; y=.22+.070*j-.13*math.sin(t*2.5)+.13*t*t; r=.034*(1-.35*t)
            line(d,[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(.15,math.pi-.15,24)],.0026,200)
            if j%2==0: dot(d,x,y,.0108*(1-.5*t)*(1-.05*j)+.002)
    for i in range(4): line(d,curve((.10+.05*i,.77),(.17+.05*i,.81),(.18+.05*i,.88),(.12+.05*i,.95)),.0085,255,ends)
    return f
def songlani():                                  # the river folk: a map of nine rivers running down to one, with the height lines of the hills between them
    f,d=new(); end=(.34,.93)
    for (cx,cy,n,sq) in ((.22,.40,4,1.5),(.47,.30,5,1.25),(.72,.33,4,1.4)):
        for j in range(n):
            R=.024+.024*j; line(d,[(cx+R*math.cos(a)*(1+.16*math.sin(3*a+cx*9)),cy+R*sq*math.sin(a)*(1+.10*math.cos(2*a+cx*5))) for a in np.linspace(0,2*math.pi,70)],.0024,205)
    for i in range(9):
        x0=.08+.098*i; y0=.16+.03*math.sin(i*1.7)+.022*abs(i-4); mx=end[0]+(x0-end[0])*.45
        c=curve((x0,y0),(x0+.02*math.sin(i*2.1),y0+.30),(mx,.66),(end[0]+(i-4)*.005,end[1])); line(d,[(x+.011*math.sin(y*36+i)*(1-t/90),y) for t,(x,y) in enumerate(c)],.0052+.0010*(i%3),255,lambda t:.5+.8*t)
        dot(d,x0,y0,.0082); ring(d,x0,y0,.017,.0028)
    return f
SET={ # name: (drawing, line colour, colour resting in the skin round it, strength of that, glow)
 'Aelorian':(aelorian,(214,246,246),(40,128,158),.46,.10),'Edojin':(edojin,(255,164,66),(176,58,14),.50,.9),'Ifaorin':(ifaorin,(255,216,112),(168,106,18),.34,.30),'Dawnian':(dawnian,(255,204,120),(178,84,22),.42,.16),
 'Kalarian':(kalarian,(244,142,78),(150,50,22),.44,.10),'Liraxian':(liraxian,(248,244,255),(112,78,160),.44,.12),"Manai":(manai,(120,255,244),(8,104,136),.50,1.0),'Songlani':(songlani,(186,250,222),(14,104,96),.46,.14)}
def make(name):
    fn,c,base,fill,glow=SET[name]; m=np.asarray(fn().filter(ImageFilter.MaxFilter(7)).resize((S,S),Image.LANCZOS)).astype(float)/255
    yy,xx=np.mgrid[0:S,0:S]/S; rng=np.random.default_rng(len(name)*7+3)
    # fade: strong on the cheekbone, melting away towards nose, temple and jaw, never a hard sticker edge
    edge=np.clip(1.18-((xx-.44)/.50)**2*1.0-((yy-.50)/.53)**2*1.0,0,1); edge=np.clip(edge*2.0,0,1)**.8
    pores=gaussian_filter(rng.random((S,S)),1.3); pores=(pores-pores.min())/np.ptp(pores); patch=gaussian_filter(rng.random((S,S)),22); patch=(patch-patch.min())/np.ptp(patch)
    wear=np.clip(.62+.75*(pores-.35),.30,1)*(.80+.25*patch)
    lab,n=label(m<.25); tone=rng.uniform(.25,1.0,n+1); big=np.bincount(lab.ravel(),minlength=n+1)>.16*S*S; tone[big]=.34; tone[0]=.6; field=gaussian_filter(tone[lab],2.2)
    near=np.clip(gaussian_filter((gaussian_filter(m,26)>.045).astype(float),34),0,1)          # where the design lives
    lines=np.clip(m,0,1)*wear; halo=np.clip(field*near*fill*2.1*(.55+.75*pores)*(.75+.4*patch),0,.85)
    a=np.clip(lines*.93+halo*(1-lines),0,1)*edge; k=(lines/(lines+halo*(1-lines)+1e-4))[...,None]
    rgb=np.array(c)*k+np.array(base)*(1-k); return Image.fromarray(np.dstack([rgb,a*255]).clip(0,255).astype(np.uint8),'RGBA')
if __name__=='__main__':
    skins=dict(Aelorian=(214,178,150),Edojin=(96,62,44),Ifaorin=(128,84,58),Dawnian=(140,92,62),Kalarian=(78,50,38),Liraxian=(176,128,98),Manai=(150,112,88),Songlani=(196,152,120)); o=Image.new('RGB',(4*480,2*480))
    for i,n in enumerate(SET):
        t=make(n); t.save(f'T_Mark_{n}.png'); b=Image.new('RGBA',(S,S),skins[n]+(255,)); b.alpha_composite(t); o.paste(b.convert('RGB').resize((480,480)),((i%4)*480,(i//4)*480))
    o.save('sheet.png')
