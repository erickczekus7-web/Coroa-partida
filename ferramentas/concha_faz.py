# malha, atlas, texturas, ossos e arquivo final (roda dentro de concha.py)
from concurrent.futures import ThreadPoolExecutor
def nomes_(X):
    o=[];nm=None
    for i in range(0,len(X),60000):r=list(pecas(X[i:i+60000]));nm=[n for n,_ in r];o.append(np.argmin(np.stack([d for _,d in r],-1),-1))
    return nm,np.concatenate(o)
K4=V([[1,-1,-1],[-1,-1,1],[-1,1,-1],[1,1,1]],f4)
def grad(P,e=.0012):P=P.astype(f4);return nz(sum(K4[i]*lote(dist,P+K4[i]*e)[:,None] for i in range(4)))
def malha(h,alvo):
    fz=f'/tmp/_malha{h}.npz'
    if os.path.exists(fz) and os.path.getmtime(fz)>os.path.getmtime(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concha.py')):z=np.load(fz);v,t=z['v'],z['t']
    else:
        xs=[np.arange(LO[i],HI[i],h,dtype=f4) for i in range(3)];S=[len(a) for a in xs];D=np.zeros(S,f4)
        def faixa(i):D[:,i:i+12]=dist(np.stack(np.meshgrid(xs[0],xs[1][i:i+12],xs[2],indexing='ij'),-1))
        with ThreadPoolExecutor(2) as ex:list(ex.map(faixa,range(0,S[1],12)))
        v,t,_,_=marching_cubes(D,0.,spacing=(h,)*3);v=v+LO;t=t[:,::-1];nc,lb=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(len(v),len(v))));ct=np.bincount(lb);t=t[ct[lb[t[:,0]]]>400]
        if (v[t[:,0]]*np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])).sum()<0:t=t[:,::-1]
        np.savez(fz,v=v,t=t)
    v,t=fast_simplification.simplify(np.ascontiguousarray(v).astype(f4),np.ascontiguousarray(t).astype('i4'),target_count=alvo,agg=4);v=v.astype(float);n=grad(v);v-=n*np.clip(lote(dist,v.astype(f4)),-.004,.004)[:,None];return v,t
def faz():
    v,t=malha(H,ALVO);n=grad(v,.0022);esc=np.ones(len(v));m=L(v-V(CB)-V((0,.12,0)))<.30;esc[m]=1.;at=xatlas.Atlas();at.add_mesh(v.astype(f4),t.astype('u4'),n.astype(f4));po=xatlas.PackOptions();po.resolution=T;po.padding=4 if T>800 else 2;po.bilinear=True;at.generate(pack_options=po);vm,idx,uv=at[0];uv=uv.astype(float);print('atlas',at.width,at.height,'cartas',at.chart_count,'uso',round(at.utilization,2),flush=True)
    P=v[vm];Nv=n[vm];pos=np.zeros((T,T,3),f4);nor=np.zeros((T,T,3),f4);tan=np.zeros((T,T,3),f4);bit=np.zeros((T,T,3),f4);mk=np.zeros((T,T),bool);A_=uv[idx]*T-.5
    for a,pt,nt in zip(A_,P[idx],Nv[idx]):
        x0,y0=np.maximum(np.floor(a.min(0)).astype(int)-1,0);x1,y1=np.minimum(np.ceil(a.max(0)).astype(int)+2,T);gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));d0=a[1]-a[0];d1=a[2]-a[0];den=d0[0]*d1[1]-d0[1]*d1[0]
        if abs(den)<1e-9:continue
        qx,qy=gx-a[0,0],gy-a[0,1];b1=(qx*d1[1]-qy*d1[0])/den;b2=(d0[0]*qy-d0[1]*qx)/den;e=.03;w=(b1>=-e)&(b2>=-e)&(b1+b2<=1+e);jj,ii=gy[w],gx[w];B1,B2=b1[w][:,None],b2[w][:,None];e1,e2=pt[1]-pt[0],pt[2]-pt[0]
        pos[jj,ii]=pt[0]+B1*e1+B2*e2;nor[jj,ii]=nt[0]+B1*(nt[1]-nt[0])+B2*(nt[2]-nt[0]);tan[jj,ii]=(e1*d1[1]-e2*d0[1])/den;bit[jj,ii]=(e2*d0[0]-e1*d1[0])/den;mk[jj,ii]=True
    X=pos[mk].astype(f4);N0=nz(nor[mk].astype(float))
    for _ in range(2):X=X-(grad(X)*np.clip(lote(dist,X),-.004,.004)[:,None]).astype(f4)
    N=grad(X,.0010);nm,ip=nomes_(X);C=np.zeros((len(X),3));Nd=N.copy()
    for k in np.unique(ip):
        m=ip==k;Q=X[m].astype(float);C[m]=pinta(nm[k],Q,N[m]);e=.0011 if T>1200 else .0016;gh=sum(K4[i].astype(float)*relevo(nm[k],Q+K4[i]*e)[:,None] for i in range(4))/(4*e);gh-=(gh*N[m]).sum(1,keepdims=True)*N[m];Nd[m]=nz(N[m]-gh*1.0)
    # relevo no espaço da textura (u para a direita, v para cima)
    Tn=tan[mk].astype(float);Tn=nz(Tn-(Tn*N0).sum(1,keepdims=True)*N0);Bi=-bit[mk].astype(float);Bi=nz(Bi-(Bi*N0).sum(1,keepdims=True)*N0-(Bi*Tn).sum(1,keepdims=True)*Tn);nt=np.stack([(Nd*Tn).sum(1),(Nd*Bi).sum(1),np.maximum((Nd*N0).sum(1),.15)],-1);nt=nz(nt)
    ao=np.zeros(len(X));w=0
    for e,pw in((.012,1.),(.03,.9),(.065,.7),(.13,.5)):
        for dv in(V((0,0,0)),V((.6,.3,0)),V((-.6,.3,0)),V((0,.3,.6)),V((0,.3,-.6))):ao+=pw*np.clip(lote(dist,(X+nz(N+dv)*e).astype(f4))/e,0,1);w+=pw
    ao=np.clip(ao/w*1.22,0,1);ao=np.where(ip==nm.index('olho'),np.maximum(ao,.72),ao);cs=V([.44,.36,.42]);C=np.clip(C*(cs+(1-cs)*ao[:,None])*(.80+.20*ss(0,.3,X[:,1]))[:,None],0,1)
    b=np.where(ip==nm.index('concha'),dorso(loc(X)),0)
    # brilho por ponto: esmalte e olho espelham, crosta é fosca, pele é úmida
    ro=np.select([ip==nm.index('olho'),ip==nm.index('concha'),ip==nm.index('garra'),ip==nm.index('craca')],[.07,.20+.62*b+.10*(ru(X,30.,1.,2)-.5),.24,.85],.40+.22*(ru(X,60.,1.,2)-.5))
    def enche(c,f):im=np.zeros((T,T,c.shape[1]));im[:]=f;im[mk]=c;_,lab=cv2.distanceTransformWithLabels((~mk).astype('u1'),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);mp=np.zeros(lab.max()+1,int);yy,xx=np.nonzero(mk);mp[lab[yy,xx]]=np.arange(len(yy));return im[yy[mp[lab]],xx[mp[lab]]]
    ims=[enche(C,0),cv2.resize(enche(nt*.5+.5,.5),(T//2,T//2),interpolation=cv2.INTER_AREA) if T<1600 else enche(nt*.5+.5,.5),cv2.resize(enche(np.c_[ao*0+1,ro,ao*0],0),(T//4,T//4),interpolation=cv2.INTER_AREA)]
    nm,iv=nomes_(v.astype(f4));W=np.zeros((len(v),len(NO)))
    for k in np.unique(iv):m=iv==k;W[m]=pesos(nm[k],v[m])
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);dg=np.bincount(e[:,0],minlength=len(v))[:,None];rig=np.isin(iv,[nm.index(q) for q in('concha','craca','olho','garra')])
    for _ in range(3):s=np.zeros_like(W);np.add.at(s,e[:,0],W[e[:,1]]);s/=np.maximum(dg,1);W=np.where(rig[:,None],W,.5*W+.5*s)
    W=W[vm];J=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,J,1);w/=w.sum(1,keepdims=True);return dict(P=P,N=Nv,UV=uv,I=idx,J=J,W=w,ims=ims)
def escreve(m):
    bufs=[];bv=[];ac=[]
    def pb(x,al=None):o=sum(map(len,bufs));x+=b'\0'*(-len(x)%4);bufs.append(x);v=dict(buffer=0,byteOffset=o,byteLength=len(x));al and v.update(target=al);bv.append(v);return len(bv)-1
    def pa(x,ct,tp,nm=False,mm=False,al=34962):a=dict(bufferView=pb(x.tobytes(),al),componentType=ct,count=len(x) if x.ndim>1 else x.size,type=tp);nm and a.update(normalized=True);mm and a.update(min=np.atleast_1d(x.min(0)).tolist(),max=np.atleast_1d(x.max(0)).tolist());ac.append(a);return len(ac)-1
    nos=[dict(name=n,translation=(PO[IO[n]]-(PO[IO[OS[n][0]]] if OS[n][0] else 0)).tolist()) for n in NO]
    for n in NO:
        if OS[n][0]:nos[IO[OS[n][0]]].setdefault('children',[]).append(IO[n])
    ib=np.tile(np.eye(4),(len(NO),1,1));ib[:,3,:3]=-PO;ib=pa(ib.astype('<f4'),5126,'MAT4',al=None);k=len(nos)
    A=dict(POSITION=pa(m['P'].astype('<f4'),5126,'VEC3',mm=True),NORMAL=pa(m['N'].astype('<f4'),5126,'VEC3'),TEXCOORD_0=pa(m['UV'].astype('<f4'),5126,'VEC2'),JOINTS_0=pa(m['J'].astype('u1'),5121,'VEC4'),WEIGHTS_0=pa(m['W'].astype('<f4'),5126,'VEC4'))
    nos+=[dict(name='malha',mesh=0,skin=0),dict(name='Estrombax',children=[0,k])];ig=[dict(mimeType='image/jpeg',bufferView=pb(cv2.imencode('.jpg',(np.clip(x[...,::-1],0,1)*255+.5).astype('u1'),[1,q])[1].tobytes())) for x,q in zip(m['ims'],(90,88,82))]
    an=[]
    for nome,(t,fx) in CLIPES().items():
        ti=pa(t.astype('<f4').reshape(-1,1),5126,'SCALAR',mm=True,al=None);sm=[];ch=[]
        for (b,c),y in fx.items():sm.append(dict(input=ti,output=pa(y.astype('<f4'),5126,'VEC4' if y.shape[1]==4 else 'VEC3',al=None),interpolation='LINEAR'));ch.append(dict(sampler=len(sm)-1,target=dict(node=IO[b],path=c)))
        an.append(dict(name=nome,channels=ch,samplers=sm))
    mt=[dict(name='pele',pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=1.,baseColorTexture=dict(index=0),metallicRoughnessTexture=dict(index=2)),normalTexture=dict(index=1,scale=1))]
    J=dict(asset=dict(version='2.0',generator='concha.py'),scene=0,scenes=[dict(nodes=[k+1])],nodes=nos,meshes=[dict(name='Estrombax',primitives=[dict(attributes=A,indices=pa(m['I'].ravel().astype('<u4'),5125,'SCALAR',al=34963),material=0)])],skins=[dict(joints=list(range(len(NO))),inverseBindMatrices=ib)],materials=mt,textures=[dict(source=i,sampler=0) for i in range(3)],images=ig,samplers=[dict(magFilter=9729,minFilter=9987)],animations=an,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))])
    x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,round((28+len(x)+len(y))/1e6,2),'MB',len(m['I']),'tri',len(m['P']),'vert',flush=True)
def so_anima(arq):  # troca só os movimentos de um arquivo já feito
    b=open(arq,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[28+n:];ac0=j['accessors'];p=j['meshes'][0]['primitives'][0];ler=lambda i,dt,c:np.frombuffer(B,dt,ac0[i]['count']*c,j['bufferViews'][ac0[i]['bufferView']]['byteOffset']).reshape(-1,c).copy();a=p['attributes']
    import cv2 as c2;ims=[c2.imdecode(np.frombuffer(B[(w:=j['bufferViews'][i['bufferView']])['byteOffset']:][:w['byteLength']],'u1'),1)[...,::-1]/255. for i in j['images']]
    return dict(P=ler(a['POSITION'],'<f4',3),N=ler(a['NORMAL'],'<f4',3),UV=ler(a['TEXCOORD_0'],'<f4',2),J=ler(a['JOINTS_0'],'u1',4),W=ler(a['WEIGHTS_0'],'<f4',4),I=ler(p['indices'],'<u4',1).reshape(-1,3),ims=ims)
if __name__=='__main__':
    MALHA=so_anima(OUT) if len(A)==2 else faz();escreve(MALHA)
