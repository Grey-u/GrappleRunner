"""Takes clay pictures of the finished tree.
   python3 render.py <view> [quick]     views: whole bare base fork pod below"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, meshtools as M, sculpt, barkclay
view=sys.argv[1]; quick='quick' in sys.argv; o=sculpt.load(); M.wipe()
OUTP='/tmp/plants/GongpodTree/r_%s.png'%view; res=(540,360) if quick else (900,600); sm=8 if quick else 24
wood=M.clay('wood clay',(0.50,0.47,0.435)); leafc=M.clay('leaf clay',(0.36,0.37,0.32),0.6); podc=M.clay('pod clay',(0.50,0.47,0.435))
sun={'whole':(50,6,-48),'bare':(50,6,-48),'base':(46,6,-62),'fork':(58,0,-75),'pod':(58,0,-88),'below':(35,10,-60)}[view]
barkw=barkclay.bark(M.clay('bark clay',(0.50,0.47,0.435))); podc=barkclay.pod(podc)
w=o['wood'][0]; M.stage(sun_rot=sun,sun=5.2,sky={'whole':0.40,'fork':0.60,'pod':0.36}.get(view,0.30),mound=w[(np.abs(w[:,2])<0.03)&(np.hypot(w[:,0],w[:,1])>0.5)][::3])
for k,(V,F,*N) in o.items():
    if k=='leaves' and view in('bare',): continue
    ob=M.add(k,V,F,leafc if k=='leaves' else podc if k.startswith('pair') else barkw if k=='wood' else wood,N[0] if N else None,N[1] if len(N)>1 else None)
    if k=='leaves' and view in('pod','fork','base'): ob.visible_shadow=False        # let the light in, so the relief can be judged
hang=np.load(sculpt.OUT+'wood.npz')['hang']
if view in('whole','bare'): M.shoot(OUTP,(1.75,-31.0,1.9),(1.75,0,7.9),42,res,sm)
if view=='base': M.shoot(OUTP,(0.10,-5.6,1.70),(0.0,0,0.98),46,res,sm)
if view=='fork': M.shoot(OUTP,tuple(float(x) for x in os.environ.get('EYE','2.6,-6.2,1.8').split(',')),tuple(float(x) for x in os.environ.get('LOOK','3.7,-2.2,5.15').split(',')),float(os.environ.get('LENS','34')),res,sm)
if view=='below': M.shoot(OUTP,(-4.5,-7.5,1.7),(1,0.5,6.4),24,res,sm)
if view=='pod':
    n=int(os.environ.get('PAIR','6')); h=hang[n]; a=h[3]; c=h[:3]+[0,0,-0.44]; f=np.array([np.sin(a),-np.cos(a),0]); az=float(os.environ.get('AZ','-0.25')); f=np.array([f[0]*np.cos(az)-f[1]*np.sin(az),f[0]*np.sin(az)+f[1]*np.cos(az),0]); M.shoot(OUTP,tuple(c+f*2.35+np.array([0,0,float(os.environ.get('UP','-1.25'))])),tuple(c-[0,0,0.05]),54,res,sm)
