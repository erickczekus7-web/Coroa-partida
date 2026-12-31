# crusta.py: ferramentas dos caranguejos (Carangui e Carangax); roda com exec depois de motor.py e folhas.py
@njit(parallel=True,fastmath=True)
def _ossos(P,Q,k):  # igual ao do motor, mas pula as cápsulas longe
    n=len(P);o=np.empty(n,np.float32);m=len(Q);C=np.empty((m,4),np.float32)
    for j in range(m):q=Q[j];C[j,0]=(q[0]+q[3])/2;C[j,1]=(q[1]+q[4])/2;C[j,2]=(q[2]+q[5])/2;C[j,3]=((q[0]-q[3])**2+(q[1]-q[4])**2+(q[2]-q[5])**2)**.5/2+max(q[6],q[7])
    for i in prange(n):
        x,y,z=P[i,0],P[i,1],P[i,2];d=9.
        for j in range(m):
            lm=d+k+C[j,3]
            if lm<=0 or (x-C[j,0])**2+(y-C[j,1])**2+(z-C[j,2])**2>lm*lm:continue
            q=Q[j];bx,by,bz=q[3]-q[0],q[4]-q[1],q[5]-q[2];px,py,pz=x-q[0],y-q[1],z-q[2];L2=bx*bx+by*by+bz*bz+1e-12;t=(px*bx+py*by+pz*bz)/L2;t=0. if t<0 else 1. if t>1 else t
            e=((px-t*bx)**2+(py-t*by)**2+(pz-t*bz)**2)**.5-(q[6]+(q[7]-q[6])*t);h=k-abs(d-e);d=min(d,e)-(h*h/k*.25 if h>0 else 0.)
        o[i]=d
    return o
_eu=eu
def eu(e):return e if isinstance(e,np.ndarray) and e.shape==(3,3) else _eu(e)
@njit(parallel=True,fastmath=True)
def _perto(P,Q):  # cápsula mais próxima: índice, posição ao longo, distância
    n=len(P);I=np.empty(n,np.int32);TT=np.empty(n,np.float32);D=np.empty(n,np.float32)
    for i in prange(n):
        x,y,z=P[i,0],P[i,1],P[i,2];bd=9.;bi=0;bt=0.
        for j in range(len(Q)):
            q=Q[j];bx,by,bz=q[3]-q[0],q[4]-q[1],q[5]-q[2];px,py,pz=x-q[0],y-q[1],z-q[2];L2=bx*bx+by*by+bz*bz+1e-12;t=(px*bx+py*by+pz*bz)/L2;t=0. if t<0 else 1. if t>1 else t
            e=((px-t*bx)**2+(py-t*by)**2+(pz-t*bz)**2)**.5-(q[6]+(q[7]-q[6])*t)
            if e<bd:bd=e;bi=j;bt=t
        I[i]=bi;TT[i]=bt;D[i]=bd
    return I,TT,D
# ---- segmentos de carapaça (pernas e braços): cada um é uma fila de cápsulas com dono
class Fila:
    def __init__(s):s.Q=[];s.dono=[];s.t=[];s.info=[]
    def poe(s,pt,rs,n=6,**k):
        q=tubo_q(pt,rs,n);i=len(s.info);s.info.append(dict(k,a=V(pt[0],float),b=V(pt[-1],float)))
        for j,c in enumerate(q):s.Q.append(c);s.dono.append(i);s.t.append((j/n,1/n))
        return s
    def pronto(s):s.Q=np.asarray(s.Q,f4);s.dono=np.asarray(s.dono);s.t=np.asarray(s.t);return s
    def d(s,p,k=.004):return capsulas(p,s.Q,k)
    def acha(s,P):i,t,d=_perto(np.asarray(P,f4),s.Q);return s.dono[i],s.t[i,0]+s.t[i,1]*t,d
# ---- pinça: tudo num quadro próprio (u: para as pontas, v: lado do dedo que abre, w: grossura), tamanho 1 = comprimento
class Pinca:
    def __init__(s,O,u,v,tam,palma,dedo,dentes,gros=1.3,kp=.09,kd=.035,juntas=(.50,.20)):
        s.O=V(O,float);u=nz(V(u,float));v=V(v,float);v=nz(v-u*(u@v));s.B=np.stack([u,v,np.cross(u,v)]);s.tam=tam;s.g=gros;s.kp,s.kd=kp,kd;f=lambda pts,n:np.concatenate([np.asarray(tubo_q([(a,b,0) for a,b,_ in L_],[r for *_,r in L_],n),f4) for L_ in pts]);s.QP=f(palma,7);s.QD=f(dedo,8);s.de=V(dentes,f4);s.ju=s.mundo(V((*juntas,0)));s.R=1.5*tam;s.c=s.mundo(V((.5,0,0)))
    def mundo(s,q):return s.O+(V(q,float)*s.tam)@s.B
    def loc(s,p):return ((p-s.O.astype(f4))@s.B.T.astype(f4))/s.tam
    def _q(s,p):q=s.loc(p);q=np.concatenate([q[...,:2],q[...,2:]*s.g],-1);return q
    def palma(s,p):return so(p,s.c,s.R*.62,lambda x:capsulas(s._q(x),s.QP,s.kp)*s.tam*.86)
    def dedo(s,p):return so(p,s.c,s.R*.62,lambda x:capsulas(s._q(x),s.QD,s.kd)*s.tam*.86)
    def dente(s,p,qual):   # qual 0 = da palma, 1 = do dedo
        T_=s.de[s.de[:,4]==qual];return so(p,s.c,s.R*.62,lambda x:(lambda q:np.min(np.stack([L((q-V((a,b,0),f4))/V((1.,1.,1.25),f4))-r for a,b,r,_,_ in T_],-1),-1)*s.tam*.86)(s.loc(x)))
# ---- arabescos dourados: curvas desenhadas no plano e assentadas na superfície
OURO=[]
def voluta(x,y,ang,comp,k0,k1,w,n=46,p=2.2):   # traço que nasce reto e se fecha em caracol
    P=[];h=ang;ds=comp/n
    for i in range(n+1):t=i/n;P.append((x,y,w*(.35+.65*np.sin(np.pi*min(1.,.18+t*.70))**.8)));h+=(k0+(k1-k0)*t**p)*ds;x+=np.cos(h)*ds;y+=np.sin(h)*ds
    return P
def assenta(f,anc,e1,e2,curvas,grupo,passos=5):   # f: distância da peça; anc: ponto; e1,e2: eixos do desenho
    anc=V(anc,float);e1=nz(V(e1,float));e2=V(e2,float);e2=nz(e2-e1*(e1@e2))
    for c in curvas:
        c=V(c,float);k=np.linspace(0,len(c)-1,len(c)*4);c=np.stack([np.interp(k,np.arange(len(c)),c[:,j]) for j in range(3)],-1);X=anc+c[:,:1]*e1+c[:,1:2]*e2
        for _ in range(passos):
            e=.002;g_=nz(sum(K4[i].astype(float)*f((X+K4[i]*e).astype(f4))[:,None] for i in range(4)));X=X-g_*np.clip(f(X.astype(f4)),-.03,.03)[:,None]*.95
        l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))];q=np.linspace(0,l[-1],int(l[-1]/.0011)+2);X=np.stack([np.interp(q,l,X[:,j]) for j in range(3)],-1);OURO.append((grupo,X,np.interp(q,l,c[:,2])))
def fecha_ouro():
    global _OU
    _OU={}
    for g_ in {o[0] for o in OURO}:X=np.concatenate([o[1] for o in OURO if o[0]==g_]);w=np.concatenate([o[2] for o in OURO if o[0]==g_]);_OU[g_]=(cKDTree(X),w)
def ouro(P,grupo):   # distância em larguras do traço (<1 = dentro)
    if grupo not in _OU:return np.full(len(P),9.)
    d,i=_OU[grupo][0].query(P,workers=-1);return d/_OU[grupo][1][i]
# ---- pintura à mão: pinceladas que seguem uma direção (Q já esticado), luz quente, sombra violeta e reflexo azul da água
def esmalte(P,N,Q,claro=0.,esc=1.):
    m=len(P);r1=ru(P,8.*esc,1.,3);r2=ru(P,26.*esc,5.,3);f1=ru(Q,1.,2.,3);f2=ru(Q*V((2.3,1.6,2.3)),1.,9.,2);ny=N[:,1];c=np.tile(hx('d63a24'),(m,1));c=mix(c,'ec5a2c',.85*ss(-.1,.75,ny+.5*(r1-.5)+claro));c=mix(c,'b3242a',.55*ss(.50,.30,r1)*(1-1.6*claro));c=mix(c,'8e1c34',.75*ss(.10,-.55,ny));c=mix(c,'4c1c4e',.70*ss(-.30,-.95,ny));c=mix(c,'2f6c94',.20*ss(-.35,-.95,ny+.3*(r2-.5)))
    c=mix(c,'a81f28',.50*ss(.46,.28,f1));c=mix(c,'ff8a4a',.62*ss(.52,.72,f1+.12*ny+.3*claro));c=mix(c,'ffb876',.55*ss(.60,.80,f2*.55+f1*.45+.12*ny+.2*claro));c=mix(c,'ffe2b0',.35*ss(.70,.86,f2*.6+f1*.3+.14*ny));return c*(.90+.18*r2)[:,None]
def doura(c,k,P,forca=1.):   # traço dourado com contorno escuro, como tinta sobre esmalte
    r=ru(P,60.,3.,2);c=mix(c,'7a1624',.62*forca*ss(2.3,1.25,k));o=mix(np.tile(hx('f6b843'),(len(P),1)),'fff0a8',ss(.75,.15,k)*.85);o=mix(o,'d8842c',.55*ss(.55,.35,r));w=forca*ss(1.12,.82,k);return c*(1-w[:,None])+o*w[:,None]
# ---- pernas: conta exata de duas barras no plano da perna, com os pés presos no chão
def _B(a):e=V((np.cos(a),0,np.sin(a)));y=V((0,1.,0));return np.stack([e,y,np.cross(e,y)],1)
_z=lambda g:V([[np.cos(g),-np.sin(g),0],[np.sin(g),np.cos(g),0],[0,0,1]])
def perna_ik(p,PE,alvo,oc='corpo',local=False,M=None):   # PE: dict(n,H,K,F); alvo no mundo (ou no repouso do corpo)
    if not local:M=mundo_ossos(p) if M is None else M;i=IO[oc];alvo=(np.linalg.inv(M[i])@np.append(alvo,1))[:3]+PO[i]
    H,K,F=PE['H'],PE['K'],PE['F'];az=np.arctan2(F[2]-H[2],F[0]-H[0]);d=V(alvo)-H;a2=np.arctan2(d[2],d[0]);r=np.hypot(d[0],d[2]);pl=lambda q:V((np.hypot(q[0],q[2])*(1 if q@_B(az)[:,0]>=0 else -1),q[1]));k0=pl(K-H);f0=pl(F-H);l1=np.linalg.norm(k0);l2=np.linalg.norm(f0-k0);D=np.clip(np.hypot(r,d[1]),abs(l1-l2)*1.02+1e-4,(l1+l2)*.995);th=np.arctan2(d[1],r);c=np.clip((l1*l1+D*D-l2*l2)/(2*l1*D),-1,1);t1=th+np.arccos(c);k=V((np.cos(t1),np.sin(t1)))*l1;f=V((np.cos(th),np.sin(th)))*D;t2=np.arctan2(*(f-k)[::-1])
    g1=t1-np.arctan2(k0[1],k0[0]);g2=t2-np.arctan2(*(f0-k0)[::-1]);R1=_B(a2)@_z(g1)@_B(az).T;R2=_B(a2)@_z(g2)@_B(az).T;p[PE['n']+'a']=dict(r=R1);p[PE['n']+'b']=dict(r=R1.T@R2)
def passada(PE,f,anda,ergue,beta,fase,lado=0.):   # alvo do pé: apoio andando para trás, volta pelo ar
    h=(f+fase)%1.;F=PE['F']
    if h<beta:u=h/beta;return F+V((0,0,anda*(.5-u)))
    u=(h-beta)/(1-beta);e=u*u*(3-2*u);return F+V((lado*np.sin(np.pi*u)*np.sign(F[0]),ergue*np.sin(np.pi*u)**.9,anda*(e-.5)))
# ---- braços: direções desejadas (no repouso do corpo) para os dois trechos e para a pinça
def mira(a,b):
    a,b=nz(V(a,float)),nz(V(b,float));v=np.cross(a,b);c=a@b
    if c<-.9999:return eu((180,0,0))
    K_=V([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K_+K_@K_/(1+c)
def eixo(w,g):from scipy.spatial.transform import Rotation as Q;return Q.from_rotvec(nz(V(w,float))*np.radians(g)).as_matrix()
def braco_pose(p,BR,x):   # x: 13 números (e1,e2,u,v, abre em graus)
    x=V(x,float);e1,e2,u,v=x[:3],x[3:6],x[6:9],x[9:12];c=BR['c'];R1=mira(BR['e1'],e1);R2=mira(BR['e2'],e2);u=nz(u);v=nz(v-u*(u@v));R3=np.stack([u,v,np.cross(u,v)]).T@BR['B'];p['br'+c]=dict(r=R1);p['pu'+c]=dict(r=R1.T@R2);p['ga'+c]=dict(r=R2.T@R3)
    if 'de'+c in IO:p['de'+c]=dict(r=eixo(BR['B'][2],x[12]))
def repouso(BR,abre=0.):return V([*nz(BR['e1']),*nz(BR['e2']),*BR['B'][0],*BR['B'][1],abre],float)
# ---- bolhas de água: esferas com transparência e reflexos pintados
def pinta_bolha(n):
    y,x=np.mgrid[0:n,0:n];u=(x.ravel()+.5)/n;v=(y.ravel()+.5)/n;a=u*2*np.pi;b=(.5-v)*np.pi;P=np.c_[np.cos(b)*np.sin(a),np.sin(b),np.cos(b)*np.cos(a)];r=ru(P,1.6,3.,3);c=np.tile(hx('58b8ea'),(len(P),1));c=mix(c,'2a6fc8',.75*ss(.1,-.8,P[:,1]));c=mix(c,'a6f0f4',.8*ss(.45,.75,r));c=mix(c,'e6a8e0',.55*ss(.60,.78,ru(P,2.3,8.,2)));al=.34+.30*ss(.45,.75,r)+.25*ss(-.3,-.95,P[:,1])
    for d,g0,k in((( -.45,.62,.64),.30,1.),((.5,-.45,.72),.16,.8),((.55,.60,-.58),.26,.9),((-.5,-.4,-.75),.15,.7)):q=np.arccos(np.clip(P@nz(V(d)),-1,1));h=ss(g0,g0*.6,q)*k;c=mix(c,'ffffff',h);al=np.maximum(al,h)
    return np.c_[c,np.clip(al,0,.97)].reshape(n,n,4)
def bolhas(B):   # B: [(centro, raio, osso)]
    n,m=(12,18) if T>1000 else (8,12);P=[];N=[];U=[];I=[];W=[]
    for c,r,o in B:
        k=len(P)
        for i in range(n+1):
            for j in range(m+1):b=np.pi*(.5-i/n);a=2*np.pi*j/m;q=V((np.cos(b)*np.sin(a),np.sin(b),np.cos(b)*np.cos(a)));P.append(V(c)+q*r);N.append(q);U.append((j/m,i/n));w=np.zeros(len(NO));w[IO[o]]=1;W.append(w)
        for i in range(n):
            for j in range(m):a=k+i*(m+1)+j;I+=[[a,a+m+1,a+1],[a+1,a+m+1,a+m+2]]
    return dict(mat='pele_bolha',im=pinta_bolha(128 if T>1000 else 64),ru=.08,P=V(P),N=V(N),UV=V(U),W=V(W),I=V(I).astype(int))
def pinta_olho(P,N,OL,cor=('101f4a','2f7fd0','8fe0ff'),fr=(.10,-.02,1.),iris=45,pup=(.36,.40),escl='f6e8c8'):
    c=np.zeros((len(P),3));m0=np.argmin(np.stack([np.linalg.norm(P-o,axis=1) for o,_ in OL],-1),-1)
    for k,(o,r) in enumerate(OL):
        m=m0==k
        if not m.any():continue
        s=np.sign(o[0]);q=nz(P[m]-o);d=nz(V((s*fr[0],fr[1],fr[2])));k_=q@d;g_=np.degrees(np.arccos(np.clip(k_,-1,1)));e1=nz(np.cross(V([0,1.,0]),d));e2=np.cross(d,e1);X,Y=q@e1,q@e2;an=np.arctan2(Y,X);C=np.tile(hx(escl),(len(q),1));C=mix(C,'d89a78',.45*ss(58,92,g_));C=mix(C,'b8c8d8',.40*ss(.15,.75,Y))
        si=np.sin(np.radians(iris));ir=np.tile(hx(cor[0]),(len(q),1));ra=ru(np.c_[np.cos(an)*4,np.sin(an)*4,g_*.03],3.,2.,3);ir=mix(ir,cor[1],.95*ss(.25*si,-.75*si,Y+.12*(ra-.5)));ir=mix(ir,cor[2],.80*ss(.50,.72,ra)*ss(.0,-.8*si,Y));ir=mix(ir,cor[0],.7*ss(iris-9,iris-1,g_));w=ss(iris+.8,iris-.8,g_)[:,None];C=C*(1-w)+ir*w;C=mix(C,'0a0c1c',ss(4.2,2.4,np.abs(g_-iris-.6)))
        C=mix(C,'04060e',ss(1.08,.94,np.hypot(X/pup[0],Y/pup[1]))*(k_>0));C=mix(C,'ffffff',ss(.215,.180,np.hypot(X+.20,Y-.25))*(k_>0));C=mix(C,'e8fbff',.85*ss(.095,.070,np.hypot(X-.24,Y+.24))*(k_>0));c[m]=C
    return c
sn=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
@njit(parallel=True,fastmath=True)
def _laminas(P,Q,k):  # espinhos achatados: cápsulas com direção de achatamento (nx ny nz g) nas colunas 8..11
    n=len(P);o=np.empty(n,np.float32);m=len(Q);C=np.empty((m,4),np.float32)
    for j in range(m):q=Q[j];C[j,0]=(q[0]+q[3])/2;C[j,1]=(q[1]+q[4])/2;C[j,2]=(q[2]+q[5])/2;C[j,3]=((q[0]-q[3])**2+(q[1]-q[4])**2+(q[2]-q[5])**2)**.5/2+max(q[6],q[7])
    for i in prange(n):
        x,y,z=P[i,0],P[i,1],P[i,2];d=9.
        for j in range(m):
            lm=(d+k)/.72+C[j,3]
            if lm<=0 or (x-C[j,0])**2+(y-C[j,1])**2+(z-C[j,2])**2>lm*lm:continue
            q=Q[j];bx,by,bz=q[3]-q[0],q[4]-q[1],q[5]-q[2];px,py,pz=x-q[0],y-q[1],z-q[2];L2=bx*bx+by*by+bz*bz+1e-12;t=(px*bx+py*by+pz*bz)/L2;t=0. if t<0 else 1. if t>1 else t
            rx,ry,rz=px-t*bx,py-t*by,pz-t*bz;h=rx*q[8]+ry*q[9]+rz*q[10];e=((rx*rx+ry*ry+rz*rz+(q[11]*q[11]-1.)*h*h)**.5-(q[6]+(q[7]-q[6])*t))*.72
            h2=k-abs(d-e);d=min(d,e)-(h2*h2/k*.25 if h2>0 else 0.)
        o[i]=d
    return o
@njit(parallel=True,fastmath=True)
def _perto_l(P,Q):
    n=len(P);I=np.empty(n,np.int32);TT=np.empty(n,np.float32);D=np.empty(n,np.float32)
    for i in prange(n):
        x,y,z=P[i,0],P[i,1],P[i,2];bd=9.;bi=0;bt=0.
        for j in range(len(Q)):
            q=Q[j];bx,by,bz=q[3]-q[0],q[4]-q[1],q[5]-q[2];px,py,pz=x-q[0],y-q[1],z-q[2];L2=bx*bx+by*by+bz*bz+1e-12;t=(px*bx+py*by+pz*bz)/L2;t=0. if t<0 else 1. if t>1 else t
            rx,ry,rz=px-t*bx,py-t*by,pz-t*bz;h=rx*q[8]+ry*q[9]+rz*q[10];e=(rx*rx+ry*ry+rz*rz+(q[11]*q[11]-1.)*h*h)**.5-(q[6]+(q[7]-q[6])*t)
            if e<bd:bd=e;bi=j;bt=t
        I[i]=bi;TT[i]=bt;D[i]=bd
    return I,TT,D
class Espinhos:
    def __init__(s):s.Q=[];s.info=[];s.dono=[];s.t=[]
    def poe(s,b,d,cima,l,r,g=2.,curva=.18,osso='corpo',cor=0,n=5,perfil=(1.,1.02,.78,.42,.05)):   # b: raiz; d: direção; cima: normal da lâmina
        b=V(b,float);d=nz(V(d,float));c=V(cima,float);c=nz(c-d*(c@d));pt=[b-d*.35*r,b+d*l*.35+c*l*curva*.10,b+d*l*.70+c*l*curva*.5,b+d*l+c*l*curva*1.2];q=tubo_q(pt,[p*r for p in perfil],n);i=len(s.info);s.info.append(dict(o=osso,cor=cor,l=l))
        for j,x in enumerate(q):s.Q.append([*x,*c,g]);s.dono.append(i);s.t.append((j/n,1/n))
    def pronto(s):s.Q=np.asarray(s.Q,f4);s.dono=np.asarray(s.dono);s.t=np.asarray(s.t);return s
    def d(s,p,k=.004):z=p.shape[:-1];return _laminas(p.reshape(-1,3).astype(f4),s.Q,k).reshape(z)
    def acha(s,P):i,t,d=_perto_l(np.asarray(P,f4),s.Q);return s.dono[i],s.t[i,0]+s.t[i,1]*t,d
def pousa(f,X,n=14):   # leva um ponto até a superfície; volta ponto e normal
    X=V(X,float)
    for _ in range(n):g_=nz(sum(K4[i].astype(float)*float(f((X+K4[i]*.002)[None].astype(f4))[0]) for i in range(4)));X=X-g_*float(f(X[None].astype(f4))[0])
    return X,g_
