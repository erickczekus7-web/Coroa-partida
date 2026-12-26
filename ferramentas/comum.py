# comum.py
import json,struct,numpy as np
CT={5120:'i1',5121:'u1',5122:'i2',5123:'u2',5125:'u4',5126:'f4'};NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
def le(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);return j,b[28+n:]
def ac(j,B,i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);c=NC[a['type']];d=np.dtype('<'+CT[a['componentType']])
    st=v.get('byteStride',0)
    if st and st!=c*d.itemsize:
        x=np.lib.stride_tricks.as_strided(np.frombuffer(B,'u1')[o:],(a['count'],c*d.itemsize),(st,1)).copy().view(d)
    else:x=np.frombuffer(B,d,a['count']*c,o)
    return x.reshape(-1,c).copy()
def prims(j,B):
    r=[]
    for p in j['meshes'][0]['primitives']:
        q={k:ac(j,B,i) for k,i in p['attributes'].items()};q['I']=ac(j,B,p['indices']).reshape(-1,3).astype('i8');q['m']=p['material'];r.append(q)
    return r

