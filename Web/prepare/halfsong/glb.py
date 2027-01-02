# glb.py - opens a .glb model as plain lists of numbers, and saves one again.
import json,struct,numpy as np
T={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; N={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class Glb:
    def __init__(s,f):
        b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; s.j=json.loads(b[20:20+n]); s.b=b[28+n:]
    def get(s,i):
        a=s.j['accessors'][i]; v=s.j['bufferViews'][a['bufferView']]; t=T[a['componentType']]; k=N[a['type']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride',0)
        if st and st!=k*np.dtype(t).itemsize: x=np.stack([np.frombuffer(s.b,t,k,o+q*st) for q in range(a['count'])])
        else: x=np.frombuffer(s.b,t,a['count']*k,o).reshape(a['count'],k)
        if a.get('normalized'): x=x/np.iinfo(t).max
        return x
    def image(s,i): v=s.j['bufferViews'][s.j['images'][i]['bufferView']]; o=v.get('byteOffset',0); return s.b[o:o+v['byteLength']]
