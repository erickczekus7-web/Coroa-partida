# motor.py: ferramentas comuns das criaturas novas (roda com exec dentro do arquivo de cada uma)
# a criatura define: NOME, pecas(p), dist(p), pinta, relevo, pesos, CLIPES e, se quiser, rugo, brilho, chamas, RIGIDO, LUZ_, PEDACO
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator
from numba import njit,prange
@njit(parallel=True,fastmath=True)
def _ossos(P,Q,k):  # união suave de cápsulas: Q = ax ay az bx by bz ra rb
    n=len(P);o=np.empty(n,np.float32)
    for i in prange(n):
        x,y,z=P[i,0],P[i,1],P[i,2];d=9.
        for j in range(len(Q)):
            q=Q[j];bx,by,bz=q[3]-q[0],q[4]-q[1],q[5]-q[2];px,py,pz=x-q[0],y-q[1],z-q[2];L2=bx*bx+by*by+bz*bz+1e-12;t=(px*bx+py*by+pz*bz)/L2;t=0. if t<0 else 1. if t>1 else t
            e=((px-t*bx)**2+(py-t*by)**2+(pz-t*bz)**2)**.5-(q[6]+(q[7]-q[6])*t)
            h=k-abs(d-e)
            d=min(d,e)-(h*h/k*.25 if h>0 else 0.)
        o[i]=d
    return o
def capsulas(p,Q,k=.006):s=p.shape[:-1];return _ossos(p.reshape(-1,3).astype(f4),np.asarray(Q,f4),k).reshape(s)
def so(p,c,R,f,fora=.03):  # avalia f só dentro da bola (c,R); fora dela devolve um limite seguro
    d=L(p-V(c,f4))-R+fora;m=d<fora
    if m.any():d[m]=f(p[m]);
    return d
def cel(P,f,s=3,jit=.8):
    r=np.random.default_rng(s);q=P*f;lo=np.floor(q.min(0))-1;hi=np.ceil(q.max(0))+1;m=np.stack(np.meshgrid(*[np.arange(lo[i],hi[i]+1) for i in range(3)],indexing='ij'),-1).reshape(-1,3);m=m+r.uniform(.5-jit/2,.5+jit/2,m.shape);d,i=cKDTree(m).query(q,k=2,workers=-1);return d[:,0],d[:,1]-d[:,0],(i[:,0]*.61803)%1
def cr(pt,n):
    r=[];m=len(pt)-1
    for k in range(n+1):t=k/n*m;i=min(int(t),m-1);f=t-i;a,b,c,d=pt[max(i-1,0)],pt[i],pt[i+1],pt[min(i+2,m)];r.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    return r
def tubo_q(pt,rs,n):  # curva -> cápsulas
    c=cr([V(x,float) for x in pt],n);r=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(rs)),rs);return [[*c[k],*c[k+1],r[k],r[k+1]] for k in range(n)]
def ao_longo(P,pt,n=24):
    c=V(cr([V(x,float) for x in pt],n));b=np.full(len(P),9.);t=np.zeros(len(P))
    for k in range(n):
        e=c[k+1]-c[k];f=np.clip((P-c[k])@e/(e@e),0,1);d=np.linalg.norm(P-c[k]-f[:,None]*e,axis=1);m=d<b;b=np.where(m,d,b);t=np.where(m,(k+f)/n,t)
    return t,b
def lingua(pt,r,osso,cor0,cor1,n=9,m=8,ach=1.):  # labareda: tubo afinado; volta P,N,C,W,I
    c=V(cr([V(x,float) for x in pt],n));P=[];N=[];C=[];I=[]
    for k in range(n+1):
        t=k/n;e=nz(c[min(k+1,n)]-c[max(k-1,0)]);a=nz(np.cross(e,V((.3,.2,.9))));b=np.cross(e,a);w=r*(np.sin(np.pi*min(1,.16+t*.84))**.8*(1-t*.35)+.02)*(k<n)
        for j in range(m):g=j/m*2*np.pi;v=a*np.cos(g)+b*np.sin(g)*ach;P.append(c[k]+v*w);N.append(v);C.append(hx(cor0)*(1-t)+hx(cor1)*t)
    for k in range(n):
        for j in range(m):a=k*m+j;b=k*m+(j+1)%m;I+=[[a,b,a+m],[b,b+m,a+m]]
    W=np.zeros((len(P),len(NO)));
    for o,w in (osso.items() if isinstance(osso,dict) else ((osso,1.),)):W[:,IO[o]]=w
    return dict(P=V(P),N=V(N),C=V(C),W=W,I=V(I))
def junta_chamas(L):
    o=0;I=[]
    for x in L:I.append(x['I']+o);o+=len(x['P'])
    return dict(I=np.concatenate(I),**{k:np.concatenate([x[k] for x in L]) for k in('P','N','C','W')})
def esqueleto(O):
    global OS,NO,IO,PO,PAI
    OS=O;NO=list(O);IO={n:i for i,n in enumerate(NO)};PO=V([V(O[n][1],float) for n in NO]);PAI=[IO[O[n][0]] if O[n][0] else -1 for n in NO]
rugo=lambda n,X:np.full(len(X),.6);brilho=lambda n,X,C:np.zeros((len(X),3));chamas=lambda:None;extra=lambda:[];RIGIDO=();LUZ_=();PEDACO=400
def ik(p,cad,osso,ponta,alvo,x0,lim,reg=.35,dirv=None,peso=60,extra=None):
    """acha os giros (graus) da cadeia cad=[(osso,eixos)] para levar 'ponta' (em repouso) até o alvo; dirv=(ponto de trás, direção desejada, peso)"""
    ix=[(o,'xyz'.index(e)) for o,ex in cad for e in ex];base={o:list(p.get(o,{}).get('r',(0,0,0))) for o,_ in cad}
    def poe(q):
        g={o:list(v) for o,v in base.items()}
        for (o,e),v in zip(ix,q):g[o][e]=v
        for o in g:p.setdefault(o,{})['r']=tuple(g[o])
    def erro(q):
        poe(q);M=mundo_ossos(p);t=leva(M,osso,ponta);r=[*(t-V(alvo))*peso,*(V(q)/V(lim)*reg*.3),*((V(q)-V(x0))/40*reg)]
        if dirv is not None:b=leva(M,osso,dirv[0]);r+=[*(nz(t-b)-nz(V(dirv[1],float)))*dirv[2]]
        if extra:r+=extra(M,q)
        return V(r)
    q=least_squares(erro,x0,max_nfev=60).x;poe(q);ERR.append(np.abs(leva(mundo_ossos(p),osso,ponta)-V(alvo)).max());return q
ERR=[]
# ---- contas de rotação
def Rx(g):c,s=np.cos(g),np.sin(g);return V([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(g):c,s=np.cos(g),np.sin(g);return V([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(g):c,s=np.cos(g),np.sin(g);return V([[c,-s,0],[s,c,0],[0,0,1]])
eu=lambda e:Ry(np.radians(e[1]))@Rx(np.radians(e[0]))@Rz(np.radians(e[2]))
def quat(R):from scipy.spatial.transform import Rotation as Q;return Q.from_matrix(R).as_quat()
def mundo_ossos(pose):  # pose: osso -> dict(r=(x,y,z) graus, t=deslocamento, s=escala)
    M=[]
    for i,n in enumerate(NO):
        q=pose.get(n,{});m=np.eye(4);m[:3,:3]=eu(q.get('r',(0,0,0)))*V(q.get('s',(1,1,1)));m[:3,3]=PO[i]-(PO[PAI[i]] if PAI[i]>=0 else 0)+V(q.get('t',(0,0,0)));M.append(m if PAI[i]<0 else M[PAI[i]]@m)
    return M
def leva(M,osso,p):i=IO[osso];return (M[i]@np.append(V(p)-PO[i],1))[:3]
def pele(M,sub):
    P=MALHA['P'][sub].astype(float);J=MALHA['J'][sub].astype(int);w=MALHA['W'][sub];Mi=np.stack([m@np.block([[np.eye(3),-PO[i][:,None]],[np.zeros((1,3)),1]]) for i,m in enumerate(M)]);H_=np.c_[P,np.ones(len(P))];return np.einsum('ij,ijkl,il->ik',w,Mi[J],H_)[:,:3]
def curva(ks,t):  # [(tempo, valores)] suave
    ks=sorted(ks,key=lambda k:k[0]);return PchipInterpolator([k[0] for k in ks],V([k[1] for k in ks]).astype(float))(t)
def quadros(t,poses,ciclo=False):
    fx={}
    for n in NO:
        i=IO[n];rs=np.stack([quat(eu(p.get(n,{}).get('r',(0,0,0)))) for p in poses])
        for k in range(1,len(rs)):rs[k]*=1 if rs[k]@rs[k-1]>=0 else -1
        fx[(n,'rotation')]=rs
        if any('t' in p.get(n,{}) for p in poses) or n in('base','corpo','pe0'):fx[(n,'translation')]=np.stack([PO[i]-(PO[PAI[i]] if PAI[i]>=0 else 0)+V(p.get(n,{}).get('t',(0,0,0))) for p in poses])
        if any('s' in p.get(n,{}) for p in poses):fx[(n,'scale')]=np.stack([V(p.get(n,{}).get('s',(1,1,1))).astype(float) for p in poses])
    if ciclo:
        for k in fx:fx[k][-1]=fx[k][0]
    return t,fx
# malha, atlas, texturas, ossos e arquivo final (roda dentro de concha.py)
from concurrent.futures import ThreadPoolExecutor
def nomes_(X):
    o=[];nm=None
    for i in range(0,len(X),60000):r=list(pecas(X[i:i+60000]));nm=[n for n,_ in r];o.append(np.argmin(np.stack([d for _,d in r],-1),-1))
    return nm,np.concatenate(o)
K4=V([[1,-1,-1],[-1,-1,1],[-1,1,-1],[1,1,1]],f4)
def grad(P,e=.0012):P=P.astype(f4);return nz(sum(K4[i]*lote(dist,P+K4[i]*e)[:,None] for i in range(4)))
def malha(h,alvo):
    fz=f'/tmp/_malha_{NOME}{h}.npz'
    if os.path.exists(fz) and os.path.getmtime(fz)>os.path.getmtime(os.path.abspath(A[0])):z=np.load(fz);v,t=z['v'],z['t']
    else:
        xs=[np.arange(LO[i],HI[i],h,dtype=f4) for i in range(3)];S=[len(a) for a in xs];D=np.zeros(S,f4)
        def faixa(i):D[:,i:i+12]=dist(np.stack(np.meshgrid(xs[0],xs[1][i:i+12],xs[2],indexing='ij'),-1))
        with ThreadPoolExecutor(2) as ex:list(ex.map(faixa,range(0,S[1],12)))
        v,t,_,_=marching_cubes(D,0.,spacing=(h,)*3);v=v+LO;t=t[:,::-1];nc,lb=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(len(v),len(v))));ct=np.bincount(lb);boa=ct>PEDACO;_,pri=np.unique(lb,return_index=True)
        for k in np.nonzero((ct>12)&~boa)[0]:   # peças pequenas soltas: ficam só as que são de propósito (olho, gota)
            nm,iq=nomes_(v[pri[k]][None].astype(f4));boa[k]=nm[iq[0]] in RIGIDO
        t=t[boa[lb[t[:,0]]]]
        if (v[t[:,0]]*np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])).sum()<0:t=t[:,::-1]
        np.savez(fz,v=v,t=t)
    v,t=fast_simplification.simplify(np.ascontiguousarray(v).astype(f4),np.ascontiguousarray(t).astype('i4'),target_count=alvo,agg=4);v=v.astype(float);n=grad(v);v-=n*np.clip(lote(dist,v.astype(f4)),-.004,.004)[:,None];return v,t
def faz():
    v,t=malha(H,ALVO);n=grad(v,.0022);at=xatlas.Atlas();at.add_mesh(v.astype(f4),t.astype('u4'),n.astype(f4));po=xatlas.PackOptions();po.resolution=T;po.padding=4 if T>800 else 2;po.bilinear=True;at.generate(pack_options=po);vm,idx,uv=at[0];uv=uv.astype(float);print('atlas',at.width,at.height,'cartas',at.chart_count,'uso',round(at.utilization,2),flush=True)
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
    ao=np.clip(ao/w*1.22,0,1);ao=np.where(np.isin(ip,[nm.index(q) for q in LUZ_ if q in nm]),np.maximum(ao,.8),ao);cs=V([.44,.36,.42]);C=np.clip(C*(cs+(1-cs)*ao[:,None])*(.80+.20*ss(0,.3,X[:,1]))[:,None],0,1)
    ro=np.zeros(len(X));em=np.zeros((len(X),3))
    for k in np.unique(ip):m=ip==k;ro[m]=rugo(nm[k],X[m].astype(float));em[m]=brilho(nm[k],X[m].astype(float),C[m])
    def enche(c,f):im=np.zeros((T,T,c.shape[1]));im[:]=f;im[mk]=c;_,lab=cv2.distanceTransformWithLabels((~mk).astype('u1'),cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);mp=np.zeros(lab.max()+1,int);yy,xx=np.nonzero(mk);mp[lab[yy,xx]]=np.arange(len(yy));return im[yy[mp[lab]],xx[mp[lab]]]
    ims=[enche(C,0),cv2.resize(enche(nt*.5+.5,.5),(T//2,T//2),interpolation=cv2.INTER_AREA) if T<1600 else enche(nt*.5+.5,.5),cv2.resize(enche(np.c_[ao*0+1,ro,ao*0],0),(T//4,T//4),interpolation=cv2.INTER_AREA)]
    if em.max()>0:ims.append(cv2.resize(enche(np.clip(em,0,1),0),(T//2,T//2),interpolation=cv2.INTER_AREA))
    nm,iv=nomes_(v.astype(f4));W=np.zeros((len(v),len(NO)))
    for k in np.unique(iv):m=iv==k;W[m]=pesos(nm[k],v[m])
    e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);dg=np.bincount(e[:,0],minlength=len(v))[:,None];rig=np.isin(iv,[nm.index(q) for q in RIGIDO if q in nm])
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
    nos+=[dict(name='malha',mesh=0,skin=0),dict(name=NOME,children=[0,k])];ig=[dict(mimeType='image/jpeg',bufferView=pb(cv2.imencode('.jpg',(np.clip(x[...,::-1],0,1)*255+.5).astype('u1'),[1,q])[1].tobytes())) for x,q in zip(m['ims'],(90,88,82,86))]
    an=[]
    for nome,(t,fx) in CLIPES().items():
        ti=pa(t.astype('<f4').reshape(-1,1),5126,'SCALAR',mm=True,al=None);sm=[];ch=[]
        for (b,c),y in fx.items():sm.append(dict(input=ti,output=pa(y.astype('<f4'),5126,'VEC4' if y.shape[1]==4 else 'VEC3',al=None),interpolation='LINEAR'));ch.append(dict(sampler=len(sm)-1,target=dict(node=IO[b],path=c)))
        an.append(dict(name=nome,channels=ch,samplers=sm))
    mt=[dict(name='pele',pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=1.,baseColorTexture=dict(index=0),metallicRoughnessTexture=dict(index=2)),normalTexture=dict(index=1,scale=1))]
    if len(m['ims'])>3:mt[0].update(emissiveTexture=dict(index=3),emissiveFactor=[1.,1.,1.])
    pr=[dict(attributes=A,indices=pa(m['I'].ravel().astype('<u4'),5125,'SCALAR',al=34963),material=0)];fo=chamas()
    if fo is not None:
        Jf=np.argsort(-fo['W'],1)[:,:4];wf=np.take_along_axis(fo['W'],Jf,1);wf/=wf.sum(1,keepdims=True);cf=np.where(fo['C']<=.04045,fo['C']/12.92,((fo['C']+.055)/1.055)**2.4)
        pr.append(dict(attributes=dict(POSITION=pa(fo['P'].astype('<f4'),5126,'VEC3',mm=True),NORMAL=pa(fo['N'].astype('<f4'),5126,'VEC3'),COLOR_0=pa(np.c_[np.round(np.clip(cf,0,1)*65535),np.full(len(cf),65535)].astype('<u2'),5123,'VEC4',True),JOINTS_0=pa(Jf.astype('u1'),5121,'VEC4'),WEIGHTS_0=pa(wf.astype('<f4'),5126,'VEC4')),indices=pa(fo['I'].ravel().astype('<u4'),5125,'SCALAR',al=34963),material=1))
        mt.append(dict(name='fogo',pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=1.),doubleSided=True,extensions=dict(KHR_materials_unlit={})))
    ex=extra()   # peças com textura e transparência próprias (asas de bolha, véus)
    for x in ex:
        Jf=np.argsort(-x['W'],1)[:,:4];wf=np.take_along_axis(x['W'],Jf,1);wf/=wf.sum(1,keepdims=True);at=dict(POSITION=pa(x['P'].astype('<f4'),5126,'VEC3',mm=True),NORMAL=pa(x['N'].astype('<f4'),5126,'VEC3'))
        if 'C' in x:cf=np.where(x['C']<=.04045,x['C']/12.92,((np.maximum(x['C'],0)+.055)/1.055)**2.4);at['COLOR_0']=pa(np.c_[np.round(np.clip(cf,0,1)*65535),np.full(len(cf),65535)].astype('<u2'),5123,'VEC4',True);mt.append(dict(name=x['mat'],pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=x.get('ru',.8)),doubleSided=True))
        else:tx=len(ig);ig.append(dict(mimeType='image/png',bufferView=pb(cv2.imencode('.png',(np.clip(x['im'][...,[2,1,0,3]],0,1)*255+.5).astype('u1'))[1].tobytes())));at['TEXCOORD_0']=pa(x['UV'].astype('<f4'),5126,'VEC2');mt.append(dict(name=x['mat'],alphaMode='BLEND',pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=x.get('ru',.2),baseColorTexture=dict(index=tx))))
        at['JOINTS_0']=pa(Jf.astype('u1'),5121,'VEC4');at['WEIGHTS_0']=pa(wf.astype('<f4'),5126,'VEC4');pr.append(dict(attributes=at,indices=pa(x['I'].ravel().astype('<u4'),5125,'SCALAR',al=34963),material=len(mt)-1))
    J=dict(asset=dict(version='2.0',generator='motor.py'),**(dict(extensionsUsed=['KHR_materials_unlit']) if fo is not None else {}),scene=0,scenes=[dict(nodes=[k+1])],nodes=nos,meshes=[dict(name=NOME,primitives=pr)],skins=[dict(joints=list(range(len(NO))),inverseBindMatrices=ib)],materials=mt,textures=[dict(source=i,sampler=0) for i in range(len(ig))],images=ig,samplers=[dict(magFilter=9729,minFilter=9987)],animations=an,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))])
    x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,round((28+len(x)+len(y))/1e6,2),'MB',len(m['I']),'tri',len(m['P']),'vert',flush=True)
def felpa(n,onde,comp,cai=.55,larg=.0016,topo=(1.18,1.22,.95),semente=5):
    """fiapos finos por cima da pele: n fios; onde(nomes,X,N)->0..1; comp(nomes,X,N)->comprimento; cai = quanto pende"""
    r=np.random.default_rng(semente);P,N,I=MALHA['P'].astype(float),MALHA['N'].astype(float),MALHA['I'].astype(int);A_=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);k=r.choice(len(I),n*3,p=A_/A_.sum());u=r.random((n*3,2));m=u.sum(1)>1;u[m]=1-u[m];b=np.c_[1-u.sum(1),u];tri=I[k];X=(P[tri]*b[...,None]).sum(1);Nx=nz((N[tri]*b[...,None]).sum(1));nm,ip=nomes_(X.astype(f4));nome=np.array(nm)[ip]
    q=r.random(len(X))<onde(nome,X,Nx);ix=np.nonzero(q)[0][:n];X,Nx,nome,tri,b=X[ix],Nx[ix],nome[ix],tri[ix],b[ix];n=len(X);W=np.zeros((n,len(NO)))
    for c in range(3):
        for j in range(4):np.add.at(W,(np.arange(n),MALHA['J'][tri[:,c],j].astype(int)),MALHA['W'][tri[:,c],j]*b[:,c])
    C=np.zeros((n,3))
    for o in np.unique(nome):s_=nome==o;C[s_]=pinta(o,X[s_],Nx[s_])
    l=comp(nome,X,Nx)*r.uniform(.6,1.4,n);D=nz(Nx*(1-cai*.45)[:,None]+V((0,-1.,0))*(cai*np.clip(1.15-np.maximum(Nx[:,1],0)*1.3,0,1))[:,None]+r.normal(0,.28,(n,3))) if isinstance(cai,np.ndarray) else nz(Nx*(1-cai*.45)+V((0,-1.,0))*(cai*np.clip(1.15-np.maximum(Nx[:,1],0)*1.3,0,1))[:,None]+r.normal(0,.28,(n,3)))
    S_=nz(np.cross(D,Nx+r.normal(0,.4,(n,3))))*(larg*r.uniform(.7,1.4,n))[:,None];M_=X+D*l[:,None]*.55;T_=X+D*l[:,None]+V((0,-1.,0))*(l*.22)[:,None];B_=X-Nx*.0015
    ps=np.stack([B_-S_,B_+S_,M_-S_*.75,M_+S_*.75,T_],1).reshape(-1,3);nn=np.repeat(nz(Nx+V((0,.25,0))),5,0);ao=(.80+.20*ss(0,.3,X[:,1]))[:,None];cc=np.stack([C*.62*ao,C*.62*ao,C*.98*ao,C*.98*ao,np.clip(C*V(topo),0,1)*ao],1).reshape(-1,3);o=np.arange(n)[:,None]*5;ii=np.concatenate([o+V([[0,1,2]]),o+V([[1,3,2]]),o+V([[2,3,4]])]).astype(int);ordem=np.argsort(np.tile(r.permutation(n),3),kind='stable')
    return dict(mat='pelo',P=ps,N=nn,C=cc,W=np.repeat(W,5,0),I=ii[ordem],ru=.85)
FIOS_N={2048:26000,1536:9500,1024:5200}
def so_anima(arq):  # troca só os movimentos de um arquivo já feito
    b=open(arq,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=b[28+n:];ac0=j['accessors'];p=j['meshes'][0]['primitives'][0];ler=lambda i,dt,c:np.frombuffer(B,dt,ac0[i]['count']*c,j['bufferViews'][ac0[i]['bufferView']]['byteOffset']).reshape(-1,c).copy();a=p['attributes']
    import cv2 as c2;ims=[c2.imdecode(np.frombuffer(B[(w:=j['bufferViews'][i['bufferView']])['byteOffset']:][:w['byteLength']],'u1'),1)[...,::-1]/255. for i in j['images'] if i['mimeType']=='image/jpeg']
    return dict(P=ler(a['POSITION'],'<f4',3),N=ler(a['NORMAL'],'<f4',3),UV=ler(a['TEXCOORD_0'],'<f4',2),J=ler(a['JOINTS_0'],'u1',4),W=ler(a['WEIGHTS_0'],'<f4',4),I=ler(p['indices'],'<u4',1).reshape(-1,3),ims=ims)
def roda():
    global MALHA
    MALHA=so_anima(OUT) if len(A)==2 else faz();escreve(MALHA)
