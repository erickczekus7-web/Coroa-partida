# pose abaixada e movimento dos ossos novos (roda dentro de esculpe.py)
def qe(ex,g):
    g=np.radians(np.asarray(g,float))/2;q=np.zeros(np.shape(g)+(4,));q[...,'xyz'.index(ex)]=np.sin(g);q[...,3]=np.cos(g);return q
def qm(a,b):
    x1,y1,z1,w1=np.moveaxis(np.asarray(a,float),-1,0);x2,y2,z2,w2=np.moveaxis(np.asarray(b,float),-1,0);return np.stack([w1*x2+x1*w2+y1*z2-z1*y2,w1*y2-x1*z2+y1*w2+z1*x2,w1*z2+x1*y2-y1*x2+z1*w2,w1*w2-x1*x2-y1*y2-z1*z2],-1)
inv=lambda q:q*V([-1,-1,-1,1])
pz=SP['pose'];POSE={1:qe('x',3.4*pz),2:qe('x',-3.0*pz)}
for a_,b_,sx in((4,5,-1),(6,7,1)):q=qm(qe('z',sx*13*pz),qe('x',-38*pz));POSE[a_]=q;POSE[b_]=qm(inv(q),qe('x',-3*pz))
for a_,b_,sx in((8,9,-1),(10,11,1)):q=qm(qe('z',sx*9*pz),qe('x',26*pz));POSE[a_]=q;POSE[b_]=qm(inv(q),qe('x',-3*pz))
DESCE=V([0,-.0275*pz,0])
if ESP in MED:POSE=PZ3()
elif MOR:POSE={1:qe('x',7.),2:qe('x',-8.),4:qm(qe('z',-14.),qe('x',-8.)),6:qm(qe('z',14.),qe('x',-8.)),5:qe('x',-16.),7:qe('x',-16.)}
NOS=[dict(n) for n in j['nodes']];JI=list(j['skins'][0]['joints']);pv={}
for nome,pai,piv,tipo,dd in NOVOS:
    k=len(JI);pp=V([0,.42,0]) if pai==1 else pv[pai] if pai>14 else V(JW[pai]);pv[k]=V(piv,float);NOS.append(dict(name=nome,translation=[float(x) for x in pv[k]-pp]));no=len(NOS)-1;tipo in('flecha','lingua') and NOS[no].update(extras=dd,**({} if ESP!='aerolin' else dict(scale=[.001]*3)));JI.append(no);p_=JI[pai];NOS[p_]=dict(NOS[p_]);NOS[p_]['children']=list(NOS[p_].get('children',[]))+[no]
if CER or MOR:
    PAI_=[0,0,1,2,1,4,1,6,1,8,1,10,1,12,13]
    if CER:
        JW=V([[0,0,0],[0,.42,0],[0,.56,.27],[0,0,0],[-.13,.40,.19],[-.16,.22,.18],[.13,.40,.19],[.16,.22,.18],[-.13,.41,-.22],[-.17,.25,-.15],[.13,.41,-.22],[.17,.25,-.15],[0,.50,-.33],[0,.50,-.36],[0,.50,-.40]]);JW[:,0]*=FX;JW[2]=V([0,.56,.22]);JW[3]=Tf(V([0,.60,.42]))
    for k in range(2,15):NOS[JI[k]]=dict(NOS[JI[k]],translation=[float(x) for x in JW[k]-JW[PAI_[k]]])
assert len(JI)==NJ,(len(JI),NJ)
def ossos():
    b=ac(j,B,j['skins'][0]['inverseBindMatrices']).astype('<f4').reshape(-1,16).copy()
    if CER or MOR:
        for k in range(15):b[k]=np.eye(4,dtype='<f4').reshape(16);b[k,12:15]=-JW[k]
    for k in sorted(pv):m_=np.eye(4,dtype='<f4');m_[3,:3]=-pv[k];b=np.vstack([b,m_.reshape(1,16)])
    return [{**j['skins'][0],'joints':JI,'inverseBindMatrices':pa(b.astype('<f4'),5126,'MAT4',alvo=None)}]
def mov(cl,tipo,dd,t,T):
    f=2*np.pi*t/T;env=np.sin(np.pi*np.clip(t/T,0,1))
    if tipo in('flecha','corda','lingua'):return np.tile([0,0,0,1.],(len(t),1))
    if tipo=='rabo':
        k,b=dd;fase=k*.9+b*1.1;am={'idle':1,'walk':1.5,'attack':1.2,'hit':.8,'defeat':.0}[cl];x=(4.+3*b)*am*np.sin(f+fase);z=(3.5+3*b)*am*np.sin(f+fase*1.7+.6)
        if cl=='attack':x=x+16*env*(1+b*.5)
        if cl=='hit':x=x-14*env
        if cl=='defeat':x=x-22*ss(0,.7,t/T)*(1-b*.4)
        return qm(qe('z',z),qe('x',x))
    if tipo=='pata':
        sx,i,b=dd;fa=f*(2 if cl=='walk' else 1)+i*2.1+(sx>0)*3.14;am={'idle':1.2,'walk':9.,'attack':5.,'hit':5.,'defeat':0}[cl];z=am*np.maximum(np.sin(fa),-.2)*(1 if b==0 else -1.3)+(26*ss(0,.8,t/T)*(1 if b==0 else -1.8) if cl=='defeat' else 0);y=am*.8*np.cos(fa)*(b==0);return qm(qe('y',y),qe('z',sx*z))
    sx,b=dd;z={'idle':(3+2.5*b)*np.sin(f-b*.8),'walk':(6+4*b)*np.sin(f-b*.8),'attack':26*np.sin(f*1.-.3*b)*env*1.0+10*env,'hit':-16*env,'defeat':-(34 if b==0 else 48)*ss(0,.8,t/T)}[cl];return qm(qe('z',sx*z),qe('x',(-9 if cl!='defeat' else -9-20*ss(0,.8,t/T))*(1-b)*np.ones_like(z)))
an=[]
for a in j['animations']:
    cl=a['name'];sm=[];chn=[];T=0
    for c in a['channels']:
        s_=a['samplers'][c['sampler']];y=ac(j,B,s_['output']).astype(float);k=JI.index(c['target']['node']) if c['target']['node'] in JI else -1;T=max(T,float(ac(j,B,s_['input']).max()))
        if ESP in('zefirin','pirotek') and c['target']['path']=='rotation' and k in(4,5,6,7) and cl!='defeat':y=y*np.where(y[:,3:]<0,-1,1)*V([.2,.2,.2,1.]);y=y/np.linalg.norm(y,axis=1,keepdims=True)
        if c['target']['path']=='rotation' and k in POSE:y=qm(POSE[k],y)
        if c['target']['path']=='translation' and k==1:y=y+(DESCE if ESP not in('zefirin','velbin') else np.outer((np.linspace(1,0,len(y))**.5 if cl=='defeat' else np.ones(len(y))),V([0,.075,0])))
        sm.append({**s_,'input':c_(s_['input']),'output':pa(y.astype('<f4'),5126,'VEC4' if y.shape[1]==4 else 'VEC3',alvo=None)});chn.append({**c,'sampler':len(sm)-1})
    if NOVOS:
        t=np.linspace(0,T,17);ti=pa(t.astype('<f4').reshape(-1,1),5126,'SCALAR',mm=True,alvo=None);acs[ti]['count']=17
        for i,(nome,pai,piv,tipo,dd) in enumerate(NOVOS):sm.append({'input':ti,'output':pa(mov(cl,tipo,dd,t,T).astype('<f4'),5126,'VEC4',alvo=None),'interpolation':'LINEAR'});chn.append({'sampler':len(sm)-1,'target':{'node':JI[15+i],'path':'rotation'}})
    an.append({'name':cl,'channels':chn,'samplers':sm})
