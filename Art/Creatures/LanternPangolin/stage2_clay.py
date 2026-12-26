"""stage2_clay.py  -  works out the clay body once (about 2 minutes) and saves it in /tmp/lp/clay.pkl for the later stages."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.makedirs("/tmp/lp", exist_ok=True)
from look import *; import sculpt, pickle
V_,F_=sculpt.whole(.0026); H=sculpt.hard_parts(); pickle.dump((V_,F_,H),open('/tmp/lp/clay.pkl','wb'))
empty(); stage(); o=add('Clay',V_,F_,clay('clay',(.36,.31,.27),.6))
import bmesh; b=bmesh.new(); b.from_mesh(o.data); print('BODY verts',len(b.verts),'tris',len(b.faces),'open edges',sum(not e.is_manifold for e in b.edges),'size L/W/H m',np.ptp(V_,axis=0).round(3)); b.free()
for v,f in H['Claws']: add('Claw',v,f,clay('claw',(.20,.115,.055),.4))
for v,f in H['Eyes']: add('Eye',v,f,clay('eye',(.01,.008,.007),.08))
