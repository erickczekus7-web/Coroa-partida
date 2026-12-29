# liquido.py: peças lisas sem textura (água, poça, brilho), cor por vértice; roda com exec depois de motor.py
def malha_sdf(f,lo,hi,h,alvo):
    lo,hi=V(lo,float),V(hi,float);xs=[np.arange(lo[i],hi[i],h,dtype=f4) for i in range(3)];S=[len(a) for a in xs];D=np.zeros(S,f4)
    for i in range(0,S[1],16):D[:,i:i+16]=f(np.stack(np.meshgrid(xs[0],xs[1][i:i+16],xs[2],indexing='ij'),-1))
    v,t,_,_=marching_cubes(D,0.,spacing=(h,)*3);v=v+lo;t=t[:,::-1]
    if (v[t[:,0]]*np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])).sum()<0:t=t[:,::-1]
    if alvo:v,t=fast_simplification.simplify(np.ascontiguousarray(v).astype(f4),np.ascontiguousarray(t).astype('i4'),target_count=alvo,agg=3)
    v=v.astype(float)
    k=V([[1,-1,-1],[-1,-1,1],[-1,1,-1],[1,1,1]],f4);gr=lambda P,e:nz(sum(k[i]*f((P+k[i]*e).astype(f4))[:,None] for i in range(4)))
    for _ in range(2):v-=gr(v,.002)*np.clip(f(v.astype(f4)),-.004,.004)[:,None]
    return v,gr(v,.004),t
def uma(n,osso):W=np.zeros((n,len(NO)));W[:,IO[osso]]=1;return W
def bola(c,r,osso,cor,m=10,n=7,mat=1):
    c=V(c,float);r=V(r,float)*np.ones(3);P=[];I=[]
    for i in range(n+1):
        a=np.pi*i/n
        for j in range(m):b=2*np.pi*j/m;P.append((np.sin(a)*np.cos(b),np.cos(a),np.sin(a)*np.sin(b)))
    for i in range(n):
        for j in range(m):a=i*m+j;b=i*m+(j+1)%m;I+=[[a,b,a+m],[b,b+m,a+m]]
    N=V(P,float);return dict(P=c+N*r,N=nz(N/r),C=np.tile(hx(cor),(len(N),1)),W=uma(len(N),osso),I=V(I),mat=mat)
def poca(c,R,osso,na=56,nr=12,mat=2):  # disco: cor.r = raio de 0 a 1
    P=[];C=[];I=[]
    for i in range(nr+1):
        u=(i/nr)**.8
        for j in range(na):a=2*np.pi*j/na;q=R*u*(1+.05*np.sin(a*3+1)+.035*np.sin(a*7));P.append((c[0]+np.cos(a)*q,.010+.012*(1-u)*np.sin(u*18)**2,c[2]+np.sin(a)*q*.96));C.append((u,(np.cos(a)+1)/2,(np.sin(a)+1)/2))
    for i in range(nr):
        for j in range(na):a=i*na+j;b=i*na+(j+1)%na;I+=[[a,a+na,b],[b,a+na,b+na]]
    P=V(P);return dict(P=P,N=np.tile((0,1.,0),(len(P),1)),C=V(C),W=uma(len(P),osso),I=V(I)[:,::-1],mat=mat,cru=1)
MATS=[dict(name='agua'),dict(name='halo_fogo'),dict(name='poca_fogo'),dict(name='brasa'),dict(name='agua_fogo')]
def grava(L_):
    global MALHA
    bufs=[];bv=[];ac=[]
    def pb(x,al=None):o=sum(map(len,bufs));x+=b'\0'*(-len(x)%4);bufs.append(x);v=dict(buffer=0,byteOffset=o,byteLength=len(x));al and v.update(target=al);bv.append(v);return len(bv)-1
    def pa(x,ct,tp,nm=False,mm=False,al=34962):a=dict(bufferView=pb(x.tobytes(),al),componentType=ct,count=len(x) if x.ndim>1 else x.size,type=tp);nm and a.update(normalized=True);mm and a.update(min=np.atleast_1d(x.min(0)).tolist(),max=np.atleast_1d(x.max(0)).tolist());ac.append(a);return len(ac)-1
    J0=np.argsort(-L_[0]['W'],1)[:,:4];MALHA=dict(P=L_[0]['P'],J=J0,W=np.take_along_axis(L_[0]['W'],J0,1))
    nos=[dict(name=n,translation=(PO[IO[n]]-(PO[IO[OS[n][0]]] if OS[n][0] else 0)).tolist()) for n in NO]
    for n in NO:
        if OS[n][0]:nos[IO[OS[n][0]]].setdefault('children',[]).append(IO[n])
    ib=np.tile(np.eye(4),(len(NO),1,1));ib[:,3,:3]=-PO;ib=pa(ib.astype('<f4'),5126,'MAT4',al=None);k=len(nos);pr=[];usa=sorted({x['mat'] for x in L_});tri=0
    for m in usa:
        X=[x for x in L_ if x['mat']==m];o=0;I=[]
        for x in X:I.append(x['I']+o);o+=len(x['P'])
        q={c:np.concatenate([x[c] for x in X]) for c in('P','N','W')};C=np.concatenate([x['C'] if x.get('cru') else np.where(x['C']<=.04045,x['C']/12.92,((np.maximum(x['C'],0)+.055)/1.055)**2.4) for x in X]);I=np.concatenate(I);tri+=len(I)
        J=np.argsort(-q['W'],1)[:,:4];w=np.take_along_axis(q['W'],J,1);w/=w.sum(1,keepdims=True)
        pr.append(dict(attributes=dict(POSITION=pa(q['P'].astype('<f4'),5126,'VEC3',mm=True),NORMAL=pa(q['N'].astype('<f4'),5126,'VEC3'),COLOR_0=pa(np.c_[np.round(np.clip(C,0,1)*65535),np.full(len(C),65535)].astype('<u2'),5123,'VEC4',True),JOINTS_0=pa(J.astype('u1'),5121,'VEC4'),WEIGHTS_0=pa(w.astype('<f4'),5126,'VEC4')),indices=pa(I.ravel().astype('<u4'),5125,'SCALAR',al=34963),material=usa.index(m)))
    mt=[dict(name=MATS[m]['name'],pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.1 if MATS[m].get('lit') else 1.),**(dict(emissiveFactor=[.9,.97,1.]) if MATS[m].get('lit') else dict(extensions=dict(KHR_materials_unlit={})))) for m in usa]
    nos+=[dict(name='malha',mesh=0,skin=0),dict(name=NOME,children=[0,k])];an=[]
    for nome,(t,fx) in CLIPES().items():
        ti=pa(t.astype('<f4').reshape(-1,1),5126,'SCALAR',mm=True,al=None);sm=[];ch=[]
        for (b,c),y in fx.items():sm.append(dict(input=ti,output=pa(y.astype('<f4'),5126,'VEC4' if y.shape[1]==4 else 'VEC3',al=None),interpolation='LINEAR'));ch.append(dict(sampler=len(sm)-1,target=dict(node=IO[b],path=c)))
        an.append(dict(name=nome,channels=ch,samplers=sm))
    J=dict(asset=dict(version='2.0',generator='liquido.py'),extensionsUsed=['KHR_materials_unlit'],scene=0,scenes=[dict(nodes=[k+1])],nodes=nos,meshes=[dict(name=NOME,primitives=pr)],skins=[dict(joints=list(range(len(NO))),inverseBindMatrices=ib)],materials=mt,animations=an,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))])
    x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,round((28+len(x)+len(y))/1e6,2),'MB',tri,'tri',flush=True)
def cabecalho():pass
