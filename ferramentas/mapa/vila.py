# Cenário 3D da vila a partir da grade do jogo (grade.json).  uso: python3 vila.py saida.glb [rapido]
import numpy as np,json,struct,sys,cv2,ctypes,time
from numba import njit,prange
OUT=sys.argv[1];RAP='rapido' in sys.argv;REG=next((r_ for r_ in('pantano','serra','ermos') if r_ in sys.argv),'vale');V=np.array;rng=np.random.default_rng(7);f4='f4';T0=time.time()
s_=open('/home/claude/gera/arena.py').read();exec(s_[s_.index("hx=lambda"):s_.index("B=[dict(")].replace("nz=lambda v:v/","nz=lambda v:v/"))
CID=next((a for a in sys.argv if a[:3]=='ald' and a[3:].isdigit()),None);D=json.load(open('aldoria.json' if CID else '/home/claude/gera/grade.json'));M=V(D['M']);GH,GW=M.shape;SOL=nz(V([-1.5,3.,2.1]))
X0,X1,Z0,Z1=dict(vale=(-10.,42.,15.,54.),pantano=(19.,70.,15.,54.),serra=(-10.,42.,-9.,30.),ermos=(18.,70.,-9.,30.))[REG]
if CID:_a,_b,_c,_d=((0,30,0,24),(30,60,0,24),(0,30,24,48),(30,60,24,48),(60,90,0,24),(90,120,0,24),(60,90,24,48),(90,120,24,48),(0,30,48,72),(30,60,48,72),(60,90,48,72),(90,120,48,72))[int(CID[3:])];X0,X1,Z0,Z1=float(_a-(11 if _a else 10)),float(_b+(11 if _b<GW else 10)),float(_c-(11 if _c else 9)),float(_d+(11 if _d<GH else 6));GC=V([list(l) for l in D['C']]);GD=lambda ix,iz,c:np.isin(GC[iz,ix],list(c))
rio=lambda z:26.5+2*np.sin(z/5.)
def dist_rio(x,z):return np.minimum(dist_so_rio(x,z),(.5-le(LAGO,np.asarray(x,float),np.asarray(z,float)))*4)
def dist_so_rio(x,z):return np.full(np.broadcast(x,z).shape,9.) if CID else np.abs(x-rio(z)+.18*(n2(x,z,1.1,3.)-.5)*2)/1.18
# ---- máscaras do chão ----
R=24;NXm,NZm=int((X1-X0)*R),int((Z1-Z0)*R);mgx,mgz=np.meshgrid(X0+(np.arange(NXm)+.5)/R,Z0+(np.arange(NZm)+.5)/R)
def mascara(teste,bl=.16,wob=.30):
    wx=mgx+wob*(n2(mgx,mgz,1.3,5.)-.5)*2;wz=mgz+wob*(n2(mgx,mgz,1.3,17.)-.5)*2;ix=np.clip(np.round(wx),0,GW-1).astype(int);iz=np.clip(np.round(wz),0,GH-1).astype(int);dn=(mgx>-.5)&(mgz<GH-.5)
    return cv2.GaussianBlur((teste(ix,iz)&dn&(mgx<GW-.5)&(mgz>-.5)).astype('f4'),(0,0),bl*R)
via=lambda ix,iz:(M[iz,ix]==4)|(M[iz,ix]==6)
LAGO=mascara(lambda ix,iz:(M[iz,ix]==3)&(np.abs(ix-rio(iz))>1.9),.30,.45);CAM=mascara(via);MATO=mascara(lambda ix,iz:M[iz,ix]==1,.22,.35);PED=mascara(lambda ix,iz:via(ix,iz)&(ix<=19)&(iz>=37)&(iz<=45),.12,.18);PED=PED*ss(20.6,19.2,mgx+.8*(n2(mgx,mgz,.9,30.)-.5))
if CID:
    LAGO=mascara(lambda ix,iz:GD(ix,iz,'~B'),.30,.40);PED=mascara(lambda ix,iz:GD(ix,iz,'pO')|((GC[iz,ix]=='#')&(ix>8)&(ix<21)&(iz>19)&(iz<29)),.12,.30);CAM=np.maximum(PED,mascara(lambda ix,iz:GD(ix,iz,'B'),.16,.2));_w=.55*(n2(mgx,mgz,.55,5.)-.5)*2+.25*(n2(mgx,mgz,1.7,6.)-.5)*2
    for t_ in D['TR']+[[(33,14.6),(36,14.6)],[(33,34.6),(36,34.6)]]:
        for (a_,b_),(c_,d_) in zip(t_,t_[1:]):
            b_,d_=b_+.45,d_+.45;L2=(c_-a_)**2+(d_-b_)**2;tq=np.clip(((mgx-a_)*(c_-a_)+(mgz-b_)*(d_-b_))/L2,0,1);dq=np.hypot(mgx-a_-tq*(c_-a_),mgz-b_-tq*(d_-b_))+_w;CAM=np.maximum(CAM,ss(1.02,.62,dq).astype('f4'))
    MOR=mascara(lambda ix,iz:GD(ix,iz,'M'),.42,.55);MATA=mascara(lambda ix,iz:GD(ix,iz,'T')&((ix>32)|(iz>47)),.5,.4)
    # regiões com cor e pedra próprias
    zn=lambda x,z,cx,cz,rx,rz:ss(1.18,.82,np.sqrt(((x-cx)/rx)**2+((z-cz)/rz)**2)+.30*(n2(x,z,.35,81.)-.5))
    z_colina=lambda x,z:zn(x,z,75,10,17,12);z_bosque=lambda x,z:zn(x,z,104,12,17,14);z_desf=lambda x,z:zn(x,z,105,41,17,12.5);z_ruina=lambda x,z:zn(x,z,92,61,28,11);z_mata=lambda x,z:zn(x,z,47,61,14,13);z_faz=lambda x,z:zn(x,z,14,61,17,11)
    LAJ=mascara(lambda ix,iz:GD(ix,iz,'.,=#')&(iz>50)&(ix>64),.16,.30)*ss(.50,.60,n2(mgx,mgz,.42,91.)+.10*(n2(mgx,mgz,1.9,92.)-.5))*np.maximum.reduce([ss(1.05,.75,np.hypot((mgx-a)/b,(mgz-c)/d)) for a,b,c,d in((75,7.5,61,4.8),(92,6.2,60,5.),(108.5,6.,61.5,5.4))]);PED=np.maximum(PED,LAJ*.95);CAM=np.maximum(CAM,LAJ*.9)
    # altura dos paredões: baixa quando há caminho logo atrás, para não esconder quem passa
    _an=np.isin(GC,list('.,=pB#'));_mh=np.ones((GH,GW),'f4')
    for _z in range(GH):
        for _x in range(GW):
            for _k in(1,2,3,4,5):
                if _z>=_k and _an[_z-_k,max(0,_x-1):_x+2].any():_mh[_z,_x]=(.20,.30,.45,.65,.85)[_k-1];break
    MOH=cv2.GaussianBlur(_mh[np.clip(np.round(mgz),0,GH-1).astype(int),np.clip(np.round(mgx),0,GW-1).astype(int)],(0,0),.5*R)
QUI=mascara(lambda ix,iz:(ix>=1)&(ix<=20)&(iz>=34)&(iz<=46) if not CID else (ix>=2)&(ix<=27)&(iz>=3)&(iz<=45),.5)  # dentro da vila
def le(A,x,z):
    x=np.asarray(x,float);z=np.asarray(z,float);n=x.size;l=max(1,-(-n//8192)) if x.ndim==1 else 0
    if l:u=np.zeros((l,8192),'f4');v=u.copy();u.ravel()[:n]=(x-X0)*R-.5;v.ravel()[:n]=(z-Z0)*R-.5
    else:u=((x-X0)*R-.5).astype('f4');v=((z-Z0)*R-.5).astype('f4')
    r=cv2.remap(A.astype('f4'),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return r.ravel()[:n] if l else r
FL=cv2.GaussianBlur(((mgx>-.6)&(mgz<GH-1.4)&(mgx<GW-.8)&(mgz>.4)).astype('f4'),(0,0),1.0*R)
def alt(x,z):
    x=np.asarray(x,float);z=np.asarray(z,float);f=le(FL,np.clip(x,X0,X1),np.clip(z,Z0,Z1));h=(1-f)*(.25+1.3*n2(x,z,.22,3.))
    if REG in('serra','ermos'):k_=np.clip(np.maximum(-z,-x*.9 if REG=='serra' else (x-59.5)*.9)/7,0,1);h=h+(1-f)*k_*(1.2+5.2*(1-np.abs(n2(x,z,.30,41.)*2-1))**1.5+.9*n2(x,z,1.1,42.))
    if CID:mo=le(MOR,np.clip(x,X0,X1),np.clip(z,Z0,Z1));h=h+ss(.12,.80,mo)*(2.0+1.5*n2(x,z,.42,8.)+.35*n2(x,z,1.6,9.))*np.where(x<60.5,1.,le(MOH,np.clip(x,X0,X1),np.clip(z,Z0,Z1)))
    d=dist_rio(x,z);return h*ss(1.0,2.6,d)-.42*ss(1.28,.72,d)
al=lambda x,z:float(alt(V([x]),V([z]))[0])
# ---- peças ----
PT={k:[] for k in('brilha','solido','folha','folha2','capim','luz','vela','bauF','bauA')};TF=[(np.eye(3),np.zeros(3))]
class em:
    def __init__(s,x,y,z,g=0):c,q=np.cos(g),np.sin(g);s.m=(V([[c,0,q],[0,1,0],[-q,0,c]]),V([x,y,z],float))
    def __enter__(s):A,b=TF[-1];TF.append((A@s.m[0],A@s.m[1]+b))
    def __exit__(s,*a):TF.pop()
def add(P,N,C,I,k='solido',uv=None,can=0,w=None,luzp=None):
    A,b=TF[-1];P=np.asarray(P,float)@A.T+b;N=np.asarray(N,float)@A.T;n=len(P);C=np.asarray(C,float);C=np.tile(C,(n,1)) if C.ndim==1 else C
    PT[k].append((P,N,C,np.asarray(I,int),(np.zeros((n,2)) if k not in('folha','folha2') else np.full((n,2),-1.)) if uv is None else uv,(np.zeros(n) if w is None else np.asarray(w,float)) if k in('folha','folha2','capim') else np.full(n,float(can)),None if luzp is None else luzp@A.T+b))
WOOD,ROUGH,CLAY=0.,.5,1.
def cv_(c,v=.12):return np.clip(hx(c)*(1+rng.uniform(-v,v))+rng.uniform(-.012,.012,3),0,1)
def viga(a,b,w,h,cor,up=(0,1,0),ch=.18,can=WOOD,seg=None,k='solido',var=.12,esc=1.,w2=None,h2=None):
    """prisma chanfrado de a até b"""
    a=V(a,float);b=V(b,float);L=np.linalg.norm(b-a);d=(b-a)/L;u=V(up,float);u=u-d*(u@d)
    if np.linalg.norm(u)<1e-3:u=V([1.,0,0])-d*d[0]
    if np.linalg.norm(u)<1e-3:u=V([0,0,1.])
    u=u/np.linalg.norm(u);r=np.cross(d,u);seg=seg or max(1,int(np.ceil(L/.35)));c=min(w,h)*ch*.5;W,H=w/2,h/2;w2=w if w2 is None else w2;h2=h if h2 is None else h2
    S=[(W,-H+c,r),(W,H-c,r),(W-c,H,u),(-W+c,H,u),(-W,H-c,-r),(-W,-H+c,-r),(-W+c,-H,-u),(W-c,-H,-u)];P=[];N=[];U=[];o=rng.random(2)*7;co=cv_(cor,var);C=[]
    for i in range(seg+1):
        t=i/seg;fw=1+(w2/w-1)*t;fh=1+(h2/h-1)*t;e=c*(i in(0,seg))
        for j,(x,y,n) in enumerate(S):
            P.append(a+d*(L*t)+r*x*fw*(1-0*e)+u*y*fh);N.append(n);U.append(((L*t)*esc+o[0],(x+y+ [0,0,.3,.3,.6,.6,.9,.9][j])*esc+o[1]))
    I=[]
    for i in range(seg):
        for j in range(8):q=i*8+j;q2=i*8+(j+1)%8;I+=[(q,q2,q+8),(q2,q2+8,q+8)]
    for t,s in((0,-1),(seg,1)):
        n0=len(P);fw=w2/w if s>0 else 1;fh=h2/h if s>0 else 1
        for x,y,n in S:P.append(a+d*(L*(t/seg)+s*c*.6)+r*x*fw*(1-c/W*.5)+u*y*fh*(1-c/H*.5));N.append(d*s);U.append((x*esc+o[0],y*esc+o[1]))
        for j in range(1,7):I.append((n0,n0+j,n0+j+1) if s>0 else (n0,n0+j+1,n0+j))
        for j in range(8):q=t*8+j;q2=t*8+(j+1)%8;e=n0+j;e2=n0+(j+1)%8;I+=[(q,q2,e),(q2,e2,e)] if s>0 else [(q,e,q2),(q2,e,e2)]
    P=V(P);N=V(N);I=V(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);m=(g*N[I].sum(1)).sum(1)<0;I[m]=I[m][:,::-1];add(P,N,co,I,k,V(U),can)
def caixa(c,h,cor,eixo=None,**kw):
    c=V(c,float);h=V(h,float);e=int(np.argmax(h)) if eixo is None else eixo;d=np.zeros(3);d[e]=h[e];o=[i for i in range(3) if i!=e];up=np.zeros(3);k=1 if e!=1 else 2;up[k]=1;q=[i for i in o if i!=k][0];viga(c-d,c+d,h[q]*2,h[k]*2,cor,up,**kw)
def painel(o,u,v,nu,nv,cor,can=ROUGH,k='solido',mancha=None,esc=1.):
    o,u,v=V(o,float),V(u,float),V(v,float);a,b=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));P=o+a.reshape(-1,1)*u+b.reshape(-1,1)*v;n=nz(np.cross(u,v));i=np.arange((nu+1)*(nv+1)).reshape(nv+1,nu+1);A,B_,C_,E=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();C=np.tile(cv_(cor,.03),(len(P),1))
    if mancha:C=mancha(P,C)
    of=rng.random(2)*7;add(P,np.tile(n,(len(P),1)),C,np.concatenate([np.stack([A,B_,C_],1),np.stack([A,C_,E],1)]),k,np.stack([a.ravel()*np.linalg.norm(u)*esc+of[0],b.ravel()*np.linalg.norm(v)*esc+of[1]],1),can)
def tubo(pts,rs,cor,nv=9,k='solido',can=WOOD,var=.1,liso=False,cores=None,tampa=False,vento=None):
    pts=V(pts,float);n=len(pts);t=nz(np.gradient(pts,axis=0));a=nz(np.cross(t,V([.31,.2,.93])));b=np.cross(t,a);ph=np.arange(nv+1)/nv*2*np.pi;rs=V(rs,float);nn=np.cos(ph)[None,:,None]*a[:,None]+np.sin(ph)[None,:,None]*b[:,None];P=(pts[:,None]+nn*rs[:,None,None]);dr=np.gradient(rs)/np.maximum(np.linalg.norm(np.gradient(pts,axis=0),axis=1),1e-6);N=nz(nn-t[:,None]*dr[:,None,None])
    m=nv+1;i=np.arange(n-1)[:,None]*m+np.arange(nv);j=i+1;I=np.concatenate([np.stack([i,j,i+m],-1).reshape(-1,3),np.stack([j,j+m,i+m],-1).reshape(-1,3)]);P=P.reshape(-1,3);N=N.reshape(-1,3);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
    if (g*N[I[:,0]]).sum()<0:I=I[:,::-1]
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];U=np.stack([np.repeat(L,m)+rng.random()*5,np.tile(ph,n)*np.repeat(np.maximum(rs,.02),m)],1);C=np.tile(cv_(cor,var),(len(P),1)) if cores is None else np.repeat(V([hx(c) for c in cores]),m,0)
    if not liso:C=C*(.72+.5*fb(P*V([1,.35,1]),9.,2.,3))[:,None]
    add(P,N,C,I,k,U,can,None if vento is None else np.full(len(P),vento))
    if tampa:o=len(P);c=pts[-1];q=P[-m:];add(np.vstack([q,c]),np.tile(t[-1],(m+1,1)),C[-1],[(x,x+1,m) if np.cross(q[1]-q[0],c-q[0])@t[-1]>0 else (x+1,x,m) for x in range(nv)],k,None,can)
s2=s_[s_.index("def ico(n)"):s_.index("def pedra")];exec(s2)
def bola(c,r,cor,n=2,can=ROUGH,k='solido',amassa=0.):
    v,f=(IV3,IF3) if n==3 else (IV2,IF2) if n==2 else ico(n);r=V(r,float)*np.ones(3);q=v*(1+amassa*(fb(v+rng.random(3)*9,2.,1.,2)-.5))[:,None] if amassa else v;add(V(c,float)+q*r,nz(v/r),np.clip(cv_(cor)*(.9+.2*v[:,1:2]*.5),0,1),f,k,v[:,:2]*.5,can)
MUSGO='7f9a45'
def pedra(x,z,r,esc=(1,.75,1),cor='a39c8a',cor2='6e685c',musgo=True,y=None,can=ROUGH):
    I,F=(IV3,IF3) if r>.42 else (IV2,IF2);q=I.copy();o=rng.random(3)*50
    for _ in range(9):n=nz(rng.normal(size=3));d=rng.uniform(.62,.9);h=q@n;q-=np.maximum(h-d,0)[:,None]*n
    q*=(.86+.32*fb(I+o,2.2,1.,3))[:,None];q*=V(esc)*rng.uniform(.85,1.15,3);a=rng.random()*6.28;c,s=np.cos(a),np.sin(a);q=q@V([[c,0,s],[0,1,0],[-s,0,c]]);P=q*r;g=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);n=np.zeros_like(P);[np.add.at(n,F[:,k],g) for k in range(3)];n=nz(n);y0=(al(x,z) if y is None else y)-.12*r
    t=fb(P+o,5./max(r,.25)**.5,2.,4);cc=hx(cor2)*(1-t)[:,None]+hx(cor)*t[:,None]
    if musgo:w=(ss(.55,.9,n[:,1])*ss(.42,.58,fb(P+o,6.,4.,3)))[:,None]*.8;cc=cc*(1-w)+hx(MUSGO)*w
    add(P+V([x,y0,z]),n,cc,F,'solido',np.stack([P[:,0]*.8+P[:,2]*.6,P[:,1]+P[:,2]*.45-P[:,0]*.2],1),can)
FOLHA=1.15
def folhas(c,r,cores,n,tam,vento=.5,baixo=-.35,larg=.32):
    c=V(c,float);d=nz(rng.normal(size=(n,3)));d[:,1]=np.where(d[:,1]<baixo,-d[:,1],d[:,1]);ra=rng.uniform(.72,1.03,n);r=V(r,float)*np.ones(3);p=c+d*r*ra[:,None];nn=nz(d/r+nz(rng.normal(size=(n,3)))*.42/r.mean());a=nz(np.cross(nn,rng.normal(size=(n,3))));b=np.cross(nn,a);s=tam*rng.uniform(.7,1.3,n)[:,None]
    s=s*.62*FOLHA;P=np.stack([p-a*s-b*s,p+a*s-b*s,p+a*s+b*s,p-a*s+b*s],1);P-=(nn*s*.30)[:,None]*V([1,1,.0,.6])[None,:,None];t=np.clip(.5+.5*d[:,1]+rng.normal(0,.22,n)+.7*(fb(p,2.6,3.,2)-.5),0,1);cc=hx(cores[0])*(1-t)[:,None]+hx(cores[1])*t[:,None];cc=cc*(.88+.24*rng.random(n))[:,None]*(.62+.38*ss(.70,1.0,ra))[:,None];n3=nz(d/r+V([0,.25,0]));C=np.repeat(cc[:,None],4,1)*V([.94,.94,1.08,1.08])[None,:,None];i=np.arange(n)[:,None]*4
    add(P.reshape(-1,3),np.repeat(n3,4,0),np.clip(C.reshape(-1,3),0,1),np.concatenate([i+V([[0,1,2]]),i+V([[0,2,3]])],1).reshape(-1,3),'folha2',uvf(n,0),0,np.full(n*4,vento),np.repeat(c+d*r*(ra[:,None]+.10)+n3*.04,4,0))
VERDES=(('5b8f2e','a6c048'),('4b8230','8fb845'),('3f7a34','86b04a'),('6a9a30','b8cc50'));OUTONO=(('c98a35','f0c060'),('c86a3a','f0a050'))
def uvf(n,lin_):  # recorte do atlas: linha 0 = ramos de folhas, linha 1 = ramos de pinheiro
    a=rng.integers(0,2,n)*.5;b=np.full(n,lin_*.5);q=V([[.02,.02],[.48,.02],[.48,.48],[.02,.48]]);f=rng.random(n)<.5;t=np.repeat(q[None],n,0);t[f,:,0]=.5-t[f,:,0];t[...,0]+=a[:,None];t[...,1]+=b[:,None];return t.reshape(-1,2)
def flores(c,r,cor,n,t=.05):  # florzinhas sobre um arbusto
    c=V(c,float);d=nz(rng.normal(size=(n,3)));d[:,1]=np.abs(d[:,1]);d[:,2]=np.where(rng.random(n)<.6,np.abs(d[:,2]),d[:,2]);r=V(r,float)*np.ones(3);p=c+d*r*1.04;P=[];C=[];I=[];N=[];Lp=[]
    for q,u in zip(p,nz(d/r+V([0,.4,.25]))):
        a=nz(np.cross(u,V([.3,.1,.9])));b=np.cross(u,a);s=t*rng.uniform(.7,1.25);cc=cv_(cor if isinstance(cor,str) else cor[rng.integers(len(cor))],.08);o=len(P);P.append(q+u*s*.35);C.append(hx('ffd860') if rng.random()<.7 else cc*.7);g=rng.random()*6
        for k in range(10):w=g+k/10*6.283;P.append(q+(a*np.cos(w)+b*np.sin(w))*s*(1 if k%2 else .50)+u*s*(.25 if k%2 else .1));C.append(cc*(1. if k%2 else .84));I.append((o,o+1+k,o+1+(k+1)%10))
        N+=[u]*11;Lp+=[q+u*.05]*11
    add(V(P),V(N),np.clip(V(C),0,1),V(I),'folha',None,0,np.full(len(P),.25),V(Lp))
FLOR=('fff6e0','f59ac0','e8486a','ffffff','b99cff','ffc845','6a8ae8')
def arvore(x,z,e=1.,perto=1.,co=None,casca='6b4a30'):
    y=al(x,z);b=V([x,y,z]);co=co or (VERDES[rng.integers(4)] if rng.random()<.88 else OUTONO[rng.integers(2)]);inc=rng.normal(0,.10,2);H=rng.uniform(1.15,1.6)*e;ts=np.linspace(0,1,7);pts=[b+V([inc[0]*t*t*2,H*t-.1,inc[1]*t*t*2]) for t in ts];tubo(pts,[.21*e*(1.5-.8*min(1,t*3) if t<.33 else .7-.3*(t-.33)) for t in ts],casca,8,var=.04 if casca!='6b4a30' else .1);top=pts[-1]
    for _ in range(4):a=rng.random()*6.28;tubo([b+V([0,.1,0]),b+V([np.cos(a)*.24,.02,np.sin(a)*.24])*e,b+V([np.cos(a)*.48,-.08,np.sin(a)*.48])*e],[.09*e,.06*e,.02],'5f4229',5)
    ce=top+V([0,.30*e,0]);q=6 if perto>.8 else 5
    for k in range(q):a=k/(q-1)*6.28+rng.random();o=V([np.cos(a)*.58,rng.uniform(-.2,.30),np.sin(a)*.58])*e*(k>0);folhas(ce+o,V([.66,.52,.66])*e*rng.uniform(.8,1.1),co,int(118*perto*(2.2 if e>1.4 else 1)),.36*min(e,1.1)/min(perto,1)**.4)
def pinheiro(x,z,e=1.,perto=1.):
    y=al(x,z);b=V([x,y,z]);H=rng.uniform(2.3,3.1)*e;tubo([b-V([0,.1,0]),b+V([0,H*.5,0]),b+V([0,H,0])],[.15*e,.09*e,.02],'5a4030',7);co=(('2f5a3a','5f8a4e'),('385f36','78934c'))[rng.integers(2)];LL=9
    for q in range(LL):
        u=q/(LL-1);yy=.40*e+(H-.40*e)*u;r=(.88*(1-u)+.09)*e;n=int((120*(1-u)+16)*perto);a=rng.random(n)*6.28;ra=r*rng.uniform(.25,1,n)**.6;p=b+np.stack([np.cos(a)*ra,yy-.32*ra+rng.normal(0,.05,n),np.sin(a)*ra],1);dr=nz(np.stack([np.cos(a),-.35+0*a,np.sin(a)],1));sd=np.stack([-np.sin(a),0*a,np.cos(a)],1);s=.33*e/perto**.4*rng.uniform(.8,1.2,n)[:,None];P=np.stack([p-sd*s*.55-dr*s*.25,p+sd*s*.55-dr*s*.25,p+sd*s*.55+dr*s,p-sd*s*.55+dr*s],1);t=np.clip(ra/r*.8+rng.normal(0,.2,n),0,1);c=hx(co[0])*(1-t)[:,None]+hx(co[1])*t[:,None];nn=nz(np.stack([np.cos(a)*.7,.75+0*a,np.sin(a)*.7],1));i=np.arange(n)[:,None]*4
        add(P.reshape(-1,3),np.repeat(nn,4,0),np.clip((np.repeat(c[:,None],4,1)*V([.8,.8,1.18,1.18])[None,:,None]).reshape(-1,3),0,1),np.concatenate([i+V([[0,1,2]]),i+V([[0,2,3]])],1).reshape(-1,3),'folha2',uvf(n,1),0,np.full(n*4,.2*u),np.repeat(p+dr*s*.6+nn*.06,4,0))
def arbusto(x,z,e,flor=None,y=None):
    c=V([x,(al(x,z) if y is None else y)+.15*e,z]);co=VERDES[rng.integers(4)]
    for _ in range(3):
        o=c+V([rng.normal(0,.18),rng.uniform(-.03,.08),rng.normal(0,.16)])*e;folhas(o,V([.30,.25,.30])*e,co,58,.19*max(e,.6),.3)
        if flor:flores(o,V([.31,.26,.31])*e,flor,int(9*e+3),.045)
# ---- construção ----
CARV='6b4527';PALHA='c9a04e'
def pedras_parede(o,u,H,cores=('a89f8c','938a78','b8ae98','857d6e'),l=.26,a=.15,rel=.05,furo=None):
    """fileiras de pedra aparelhada sobre uma parede; o=canto, u=vetor horizontal; frente = u x y"""
    o=V(o,float);u=V(u,float);L=np.linalg.norm(u);d=u/L;n=np.cross(d,V([0,1.,0]));y=0;k=0
    painel(o-n*.0,u,(0,H,0),max(1,int(L/.3)),max(1,int(H/.3)),'6a6254')
    while y<H-.04:
        h=min(a*rng.uniform(.85,1.15),H-y);h=H-y if H-y-h<.06 else h;x=-(k%2)*l*.5
        while x<L-.01:
            w=l*rng.uniform(.7,1.3);x0=max(x,0);x1=min(x+w,L);x1=L if L-x1<.08 else x1
            if x1-x0>.03 and not(furo and furo((x0+x1)/2,y+h/2)):c=o+d*((x0+x1)/2)+V([0,y+h/2,0])+n*rel*rng.uniform(.0,.45);viga(c-d*((x1-x0)/2-.008),c+d*((x1-x0)/2-.008),rel*2,h-.016,cores[rng.integers(len(cores))],can=ROUGH,ch=.45,seg=1,var=.10,esc=1.3)
            x+=w
        y+=h;k+=1
def telhado(p0,u,sv,cor,tam=(.155,.20),tipo='telha',beiral=.0):
    """água de telhas: p0=canto de baixo, u=ao longo do beiral, sv=vetor beiral->cumeeira"""
    p0,u,sv=V(p0,float),V(u,float),V(sv,float);L=np.linalg.norm(u);S=np.linalg.norm(sv);d=u/L;s=sv/S;n=np.cross(d,s);n=n if n[1]>0 else -n
    q=max(1,int(L/.4));a=p0-n*.045
    if np.cross(u,sv)[1]>0:painel(a,u,sv,q,max(1,int(S/.4)),'5a3a28')
    else:painel(a+u,-u,sv,q,max(1,int(S/.4)),'5a3a28')
    nl=max(1,round(S/tam[1]));nc=max(1,round(L/tam[0]));w=L/nc;h=S/nl;P=[];N=[];C=[];I=[];U=[];m=4 if tipo=='telha' else 3;base=hx(cor)
    for i in range(nl):
        for j in range(-(i%2 and tipo!='telha'),nc):
            x=(j+.5+(.5 if i%2 and tipo!='telha' else 0))*w;x0=max(x-w*.5,0);x1=min(x+w*.5,L)
            if x1-x0<.03:continue
            le_=h*1.28;y=i*h-.02+rng.normal(0,.006);sub=.020+rng.uniform(0,.010);tn=ss(.30,.70,n2(V([x+p0[0]]),V([y*1.6+p0[2]*3]),1.1,9.)[0]);c=base*(.74+.36*tn+rng.uniform(-.10,.12))+rng.uniform(-.02,.02,3);c=c*V([1,1+.10*rng.random()*(cor[0] in'bcd'),1]);o=len(P);gi=rng.normal(0,.018);uo=rng.random(2)*5
            if rng.random()<.055:c=c*.6+hx('7f9a45')*.4
            for e in range(m):
                t=e/(m-1);xx=x0+(x1-x0)*t;arc=np.sin(np.pi*t) if tipo=='telha' else 0;al_=arc*.040;nx=np.cos(np.pi*t)*.75 if tipo=='telha' else 0;nn=nz(n+d*(-nx));off=d*0
                for v,(yy,hh) in enumerate(((y,sub+.022),(y+le_,.004))):P.append(p0+d*xx+s*(yy+gi*(t-.5))+n*(hh+al_*(1 if v==0 else .8)));N.append(nn);C.append(c*(1.06 if v==0 else .92));U.append((xx+uo[0],yy+uo[1]))
                P.append(p0+d*xx+s*(y+gi*(t-.5))+n*(sub+.022+al_));N.append(nz(-s+n*.2));C.append(c*.8);U.append((xx+uo[0],uo[1]));P.append(p0+d*xx+s*(y+.004)+n*(sub-.012+al_*.75));N.append(-s);C.append(c*.45);U.append((xx+uo[0],uo[1]+.05))
            for e in range(m-1):
                a,b=o+e*4,o+e*4+4;I+=[(a,b,a+1),(b,b+1,a+1),(a+2,a+3,b+2),(b+2,a+3,b+3)]
    P=V(P);N=V(N);I=V(I);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);b=(g*N[I].sum(1)).sum(1)<0;I[b]=I[b][:,::-1];add(P,N,np.clip(V(C),0,1),I,'solido',V(U),CLAY if tipo=='telha' else ROUGH if tipo=='ardosia' else WOOD)
def cumeeira(a,b,cor,r=.060):
    a,b=V(a,float),V(b,float);L=np.linalg.norm(b-a);n=max(1,int(L/.2));d=(b-a)/L
    for i in range(n):p=a+d*(L*i/n);tubo([p-d*.012,p+d*(L/n*.5),p+d*(L/n+.012)],[r*1.10,r*1.03,r],cor,8,can=CLAY,var=.16,liso=True)
def janela(x,y,z,w=.34,h=.40,ven='3f7a8c',flor=True,arco=False,luzcor='ffd98a',ncx=2):
    """janela virada para +z, centro em (x,y), z = face da parede"""
    n=max(1,ncx);P=[];C=[]
    painel((x-w/2,y-h/2,z+.012),(w,0,0),(0,h,0),4,4,luzcor,k='luz',mancha=lambda P,C:np.clip(C*(.62+.5*ss(y+h*.6,y-h*.5,P[:,1:2]))+V([0,.0,.02])*0,0,1))
    t=.045
    for s in(-1,1):viga((x+s*(w/2+t/2),y-h/2-t,z+.02),(x+s*(w/2+t/2),y+h/2+t,z+.02),t,.075,CARV,(0,0,1),seg=1)
    viga((x-w/2-t*1.6,y+h/2+t/2,z+.025),(x+w/2+t*1.6,y+h/2+t/2,z+.025),.09,t,CARV,seg=1);viga((x-w/2-t*1.8,y-h/2-t/2,z+.045),(x+w/2+t*1.8,y-h/2-t/2,z+.045),.13,t,'7a5232',seg=1)
    for i in range(1,ncx):viga((x-w/2+w*i/ncx,y-h/2,z+.022),(x-w/2+w*i/ncx,y+h/2,z+.022),.018,.02,'4a2f1a',(0,0,1),seg=1)
    for i in range(1,3):viga((x-w/2,y-h/2+h*i/3,z+.022),(x+w/2,y-h/2+h*i/3,z+.022),.02,.016,'4a2f1a',seg=1)
    if ven:
        for s in(-1,1):
            vx=x+s*(w/2+t+.105);
            for k in range(3):viga((vx-.066+.066*k,y-h/2-.02,z+.022),(vx-.066+.066*k,y+h/2+.02,z+.022),.062,.026,ven,(0,0,1),seg=1,var=.10)
            for yy in(-.30,.30):viga((vx-.10,y+h*yy,z+.042),(vx+.10,y+h*yy,z+.042),.016,.032,ven,seg=1)
    if flor:
        fy=y-h/2-t-.075;caixa((x,fy,z+.10),(w/2+.05,.055,.062),'7a4c2c',seg=1);folhas((x,fy+.075,z+.105),(w/2+.04,.065,.075),VERDES[rng.integers(4)],70,.085,.15);flores((x,fy+.085,z+.115),(w/2+.05,.075,.085),[FLOR[rng.integers(len(FLOR))] for _ in range(2)],20,.036)
def porta(x,z,w=.52,h=1.02,cor='7a4a26',arco=True,jamba=True,degrau=True):
    r=w/2;ha=h-r*.75;n=6;
    painel((x-r,0,z-.02),(w,0,0),(0,h,0),2,3,'2a1a10')
    for i in range(5):
        x0=x-r+w*(i+.5)/5;top=ha+(np.sqrt(max(0,1-((x0-x)/r)**2))*r*.75 if arco else h-ha);viga((x0,.03,z+.012),(x0,top,z+.012),w/5-.006,.045,cor,(0,0,1),seg=2,var=.14)
    for y in(h*.24,h*.66):viga((x-r+.01,y,z+.042),(x+r*.55,y,z+.042),.018,.038,'2e2a2a',can=ROUGH,seg=1)
    bola((x+r*.62,h*.45,z+.058),.024,'d8a83c',1)
    if jamba:
        co=('b0a690','988e7a','c0b69e')
        for s in(-1,1):
            y=0;k=0
            while y<ha:hh=.16;viga((x+s*(r+.05+.012*(k%2)),y+.006,z+.03),(x+s*(r+.05+.012*(k%2)),min(y+hh,ha)-.006,z+.03),.11+.03*(k%2),.13,co[rng.integers(3)],(0,0,1),can=ROUGH,ch=.3,seg=1);y+=hh;k+=1
        if arco:
            for k in range(7):
                a0,a1=np.pi*(k+.06)/7,np.pi*(k+.94)/7;am=(a0+a1)/2;p=lambda a,q:V([x-np.cos(a)*(r+q),ha+np.sin(a)*(r*.75+q),z+.03]);viga(p(am,.0),p(am,.125 if k!=3 else .16),(r+.06)*(a1-a0)*.92,.13,co[rng.integers(3)],(0,0,1),can=ROUGH,ch=.25,seg=1)
        else:viga((x-r-.14,h+.05,z+.03),(x+r+.14,h+.05,z+.03),.14,.12,CARV,seg=1)
    if degrau:caixa((x,.030,z+.17),(r+.12,.036,.14),'a69c88',can=ROUGH,ch=.4,seg=2);
def chamine(x,z,y0,y1,s=.17):
    y=y0;k=0
    while y<y1:
        h=.12
        for q in range(4):
            a=q*np.pi/2+(k%2)*0;c,sn=round(np.cos(a)),round(np.sin(a));d=V([sn,0,c])*1.;t=V([c,0,-sn])*1.;o=V([x,y+h/2,z])+d*(s-.045);viga(o-t*(s-.004),o+t*(s-.10 if k%2 else s-.09),.09,h-.012,('a89f8c','938a78','b07a5c','9c6a50')[rng.integers(4)],can=ROUGH,ch=.3,seg=1)
        y+=h;k+=1
    caixa((x,y1+.03,z),(s+.04,.035,s+.04),'9a917e',can=ROUGH,seg=1);
    for a,b in((-.06,.0),(.07,.02)):tubo([(x+a,y1+.05,z+b),(x+a,y1+.20,z+b)],[.048,.040],'b0603c',9,can=CLAY,tampa=False)
CHAM=[]
def hera(p,u,v,n,flor=None):  # trepadeira numa parede (z+)
    p,u,v=V(p,float),V(u,float),V(v,float)
    for i in range(n):
        a,b=rng.random(),rng.random()**1.4;c=p+u*(a*(1-.55*b)+.0)+v*b+V([0,0,.05]);r=rng.uniform(.10,.17)*(1.15-.5*b);folhas(c,(r,r*1.1,.055),VERDES[rng.integers(3)],34,.10,.12,-1.);flor and rng.random()<.6 and flores(c+V([0,0,.02]),(r,r,.06),flor,5,.038)
def barril(x,z,e=1.,y=0.,cor='8a5a30'):
    H=.36*e;r=.135*e;ts=np.linspace(0,1,5)
    for k in range(12):
        a=k/12*6.283;c,s=np.cos(a),np.sin(a);P=[(x+c*r*(1+.22*np.sin(np.pi*t)),y+H*t,z+s*r*(1+.22*np.sin(np.pi*t))) for t in ts]
        for i in range(4):viga(P[i],P[i+1],.066*e*(1+.12*np.sin(np.pi*(i+.5)/4)),.03,cor,(c,0,s),seg=1,ch=.3,var=.03 if i else .10)
    for t in(.10,.33,.67,.90):rr=r*(1+.22*np.sin(np.pi*t))+.012;a=np.linspace(0,6.283,17);tubo(np.stack([x+np.cos(a)*rr,0*a+y+H*t,z+np.sin(a)*rr],1),[.013*e]*17,'4a4644',5,can=ROUGH,liso=True)
    v,f=[(x,y+H-.035*e,z)],[];a=np.arange(12)/12*6.283;v+=[(x+np.cos(q)*r*1.02,y+H-.035*e,z+np.sin(q)*r*1.02) for q in a];add(V(v),np.tile([0,1.,0],(13,1)),cv_('a8743e'),[(0,1+(q+1)%12,1+q) for q in range(12)],'solido',V(v)[:,[0,2]]*1.,WOOD)
def caixote(x,z,s=.17,y=0.,g=0.,cheio=None):
    with em(x,y,z,g):
        for q in range(4):
            with em(0,0,0,q*np.pi/2):
                for k in range(3):viga((-s,.05+k*s*.62,s-.012),(s,.05+k*s*.62,s-.012),.024,s*.56,'a5743e',seg=1)
                for e in(-1,1):viga((e*(s-.02),.0,s+.008),(e*(s-.02),s*1.95,s+.008),.05,.02,'8a5a30',(0,0,1),seg=1)
        painel((-s,s*1.45,s),(2*s,0,0),(0,0,-2*s),2,2,'5a3a20',WOOD)
        if cheio:
            for _ in range(16):bola((rng.uniform(-s,s)*.72,s*1.55+rng.uniform(0,.05),rng.uniform(-s,s)*.72),rng.uniform(.045,.06),cheio[rng.integers(len(cheio))],1)
def vaso(x,z,e=1.,y=0.,flor=None):
    tubo([(x,y,z),(x,y+.10*e,z),(x,y+.19*e,z),(x,y+.20*e,z),(x,y+.24*e,z)],V([.075,.105,.125,.145,.145])*e,'b8663c',12,can=CLAY,liso=True);folhas((x,y+.31*e,z),V([.15,.12,.15])*e,VERDES[rng.integers(4)],60,.11*e,.25);flores((x,y+.32*e,z),V([.16,.13,.16])*e,flor or FLOR[rng.integers(len(FLOR))],15,.045)
def lampiao(x,z,y=0.,H=1.45,lado=1):
    tubo([(x,y,z),(x,y+.10,z),(x,y+.14,z),(x,y+H,z)],[.075,.07,.032,.026],'3a3638',8,can=ROUGH,liso=True);a=np.linspace(0,np.pi*.95,8);tubo(np.stack([x+lado*(.13-.13*np.cos(a)),y+H+.11*np.sin(a),z+0*a],1),[.016]*8,'3a3638',6,can=ROUGH,liso=True);lanterna(x+lado*.26,y+H-.16,z)
LUZES=[]
def lanterna(x,y,z,e=1.):
    tubo([(x,y+.13*e,z),(x,y+.19*e,z)],[.075*e,.008],'332f30',6,can=ROUGH,liso=True);caixa((x,y-.10*e,z),V([.055,.012,.055])*e,'332f30',can=ROUGH,seg=1)
    for a in(-1,1):
        for b in(-1,1):viga((x+a*.05*e,y-.10*e,z+b*.05*e),(x+a*.06*e,y+.13*e,z+b*.06*e),.012*e,.012*e,'332f30',can=ROUGH,seg=1)
    v,f=ico(1);add(V([x,y+.01*e,z])+v*V([.044,.085,.044])*e,v,hx('ffdf9a'),f,'luz');LUZES.append((x,y,z))
def placa(x,y,z,cor='3a2c24',desenho='loja'):  # placa pendurada de lado para a rua
    viga((x,y+.24,z),(x,y+.24,z+.46),.03,.03,'332f30',can=ROUGH,seg=1);tubo([(x,y+.02,z+.01),(x,y+.10,z+.13),(x,y+.22,z+.17)],[.011]*3,'332f30',5,can=ROUGH,liso=True)
    with em(x,y,z+.27,-.62):
        caixa((0,0,0),(.19,.17,.018),'6b4426',ch=.3,seg=2);caixa((0,0,.012),(.16,.14,.016),cor,ch=.2,seg=2)
        for s in(-1,1):tubo([(s*.13,.16,0),(s*.13,.24,0)],[.007,.007],'332f30',4,can=ROUGH)
        o='e8bc4c'
        if desenho=='loja':bola((0,-.030,.030),(.060,.055,.014),o,2);tubo([(-.03,.035,.03),(0,.022,.034),(.03,.035,.03)],[.012,.010,.012],o,6,liso=True);bola((0,.05,.030),(.036,.018,.012),o,1)
        else:a=np.linspace(-2.4,2.4,11);tubo(np.stack([np.sin(a)*.065,.01-np.cos(a)*.075*-1*-1,0*a+.032],1),[.016]*11,o,6,liso=True)
def enxaimel(x0,x1,y0,y1,z,xs=(),diag=(),mid=None,cor=CARV,esp=.085):
    pro=.03
    viga((x0-.03,y0+.04,z+pro*.6),(x1+.03,y0+.04,z+pro*.6),.10,esp,cor);viga((x0-.03,y1-.04,z+pro*.6),(x1+.03,y1-.04,z+pro*.6),.10,esp,cor)
    for x in(x0+.03,x1-.03,*xs):viga((x,y0,z+pro*.5),(x,y1,z+pro*.5),esp,.085,cor,(0,0,1))
    if mid:viga((x0,mid,z+pro*.4),(x1,mid,z+pro*.4),.08,esp*.8,cor)
    for a,b,c,d in diag:viga((a,b,z+pro*.35),(c,d,z+pro*.35),esp*.75,.07,cor,(0,0,1))
sujo=lambda y0,h:(lambda P,C:np.clip(C*(1-.30*ss(h,0,P[:,1:2]-y0)*(.5+fb(P*3.,1.,2.,3))[:,None])*(.93+.14*fb(P,2.2,5.,3))[:,None],0,1))
def parede(x0,x1,y0,y1,z,cor):painel((x0,y0,z),(x1-x0,0,0),(0,y1-y0,0),max(2,int((x1-x0)/.14)),max(2,int((y1-y0)/.14)),cor,mancha=sujo(y0,.5))
def lateral(x,z0,z1,y0,y1,s,cor):  # parede lateral, s=+1 leste
    a,b=((x,y0,z1),(0,0,z0-z1)) if s>0 else ((x,y0,z0),(0,0,z1-z0));painel(a,b,(0,y1-y0,0),max(2,int((z1-z0)/.16)),max(2,int((y1-y0)/.16)),cor,mancha=sujo(y0,.5))
def casa(cx,zf,w,d,h1,h2,inc,telha,parede_c='ecd9ae',gab=False,ven='3f7a8c',tipo='casa',portax=0.,pedra1=False,jan=None):
    """casa enxaimel. zf = face da frente. gab: empena virada para a rua"""
    with em(cx,0,zf):
        a=w/2;bs=.26
        # térreo
        pedras_parede((-a,0,0),(w,0,0),h1 if pedra1 else bs,furo=lambda x,y:abs(x-a-portax)<.30 and y<1.0);
        for s in(-1,1):o,u=((a,0,0),(0,0,-d)) if s>0 else ((-a,0,-d),(0,0,d));pedras_parede(o,u,h1 if pedra1 else bs,l=.30)
        if not pedra1:
            parede(-a+.01,a-.01,bs,h1,-.015,parede_c);[lateral(s*(a-.015),-d,0,bs,h1,s,parede_c) for s in(-1,1)];enxaimel(-a,a,bs,h1,-.015,xs=[portax-.36,portax+.36] if tipo!='estabulo' else [])
        ov=.12 if h2 else 0;ht=h1+h2
        if h2:
            for x in np.linspace(-a+.08,a-.08,7):viga((x,h1-.03,-.3),(x,h1-.03,ov+.05),.07,.09,CARV,seg=1)
            painel((-a-.02,h1+.01,ov),(w+.04,0,0),(0,0,-ov-.05),4,1,'4a3020',WOOD);painel((-a-.02,h1,-.05),(w+.04,0,0),(0,0,ov+.05),4,1,'4a3020',WOOD)
            parede(-a,a,h1,ht,ov,parede_c);[lateral(s*a,-d,ov,h1,ht,s,parede_c) for s in(-1,1)]
            enxaimel(-a,a,h1,ht,ov,xs=[-a*.38,a*.38],diag=[(-a+.05,h1+.08,-a*.42,ht-.08),(a-.05,h1+.08,a*.42,ht-.08)])
            for s in(-1,1):
                with em(s*a,0,0,s*np.pi/2):enxaimel(-ov if s>0 else -d,d if s>0 else ov,h1,ht,0,xs=[d*.33*s,d*.66*s],diag=[(d*.36*s,h1+.08,d*.62*s,ht-.08)])
        else:
            for s in(-1,1):
                with em(s*(a-.015),0,0,s*np.pi/2):enxaimel(0 if s>0 else -d,d if s>0 else 0,bs,h1,0,xs=[d*.5*s])
        be=.20;zf2=ov
        if gab:  # cumeeira em z, empena na frente
            hr=a*inc;yr=ht+hr
            for z,n in((zf2,1),(-d,-1)):P=V([(-a,ht,z),(a,ht,z),(0,yr,z)]);m=8;PP=[];
            nn=7
            for i in range(nn):
                y0=ht+hr*i/nn;y1=ht+hr*(i+1)/nn;x0=a*(1-i/nn);x1=a*(1-(i+1)/nn);t=np.linspace(-1,1,9);P=np.concatenate([np.stack([t*x0,0*t+y0,0*t+zf2],1),np.stack([t*x1,0*t+y1,0*t+zf2],1)]);I=[q for k in range(8) for q in((k,k+1,k+9),(k+1,k+10,k+9))];add(P,np.tile([0,0,1.],(18,1)),cv_(parede_c,.0)*(.94+.12*fb(P,2.2,5.,3))[:,None],I,'solido',P[:,:2],ROUGH)
            viga((0,ht,zf2+.02),(0,yr-.05,zf2+.02),.085,.08,CARV,(0,0,1))
            for s in(-1,1):viga((s*a*.52,ht,zf2+.015),(s*a*.52,ht+hr*.46,zf2+.015),.07,.07,CARV,(0,0,1),seg=1);viga((s*.03,ht+.10,zf2+.012),(s*a*.50,ht+hr*.42,zf2+.012),.06,.06,CARV,(0,0,1),seg=2)
            viga((-a*.56,ht+hr*.46,zf2+.022),(a*.56,ht+hr*.46,zf2+.022),.08,.07,CARV)
            for s in(-1,1):
                e=V([s*(a+be),ht-be*inc+.03,zf2+.22]);u=V([0,0,-(d+zf2+.40)]);r=V([0,yr+.03,zf2+.22]);sv=r-e;telhado(e,u,sv,telha);viga(e+V([0,-.045,.0]),r+V([0,-.045,.0]),.05,.10,'5a3820',(0,1,0));viga(e+u+V([0,-.045,.0]),r+u+V([0,-.045,.0]),.05,.10,'5a3820')
            cumeeira((0,yr+.065,zf2+.24),(0,yr+.065,-d-.20),telha)
        else:
            zc=(zf2-d)/2;hd=(d+zf2)/2;hr=hd*inc;yr=ht+hr
            for s in(-1,1):
                t=np.linspace(-1,1,9);P=[];I=[];N=[]
                for i in range(6):
                    for y,k in((ht+hr*i/6,1-i/6),(ht+hr*(i+1)/6,1-(i+1)/6)):
                        for q in t:P.append((s*a,y,zc+q*hd*k));N.append((s,0,0))
                    o=len(P)-18;I+=[q for k in range(8) for q in((o+k,o+k+1,o+k+9),(o+k+1,o+k+10,o+k+9))]
                P=V(P);I=V(I);I=I[:,::-1] if s>0 else I;add(P,N,cv_(parede_c,.0)*(.94+.12*fb(P,2.2,5.,3))[:,None],I,'solido',P[:,[2,1]],ROUGH);viga((s*(a+.02),ht,zc),(s*(a+.02),yr-.04,zc),.08,.08,CARV,(1,0,0));viga((s*(a+.02),ht+hr*.45,zc-hd*.55),(s*(a+.02),ht+hr*.45,zc+hd*.55),.07,.07,CARV)
            for s in(1,-1):
                e=V([-(a+.20),ht-be*inc+.03,zc+s*(hd+be)]);u=V([w+.40,0,0]);r=V([-(a+.20),yr+.03,zc]);telhado(e,u,r-e,telha)
                for k in(0,1):viga(e+u*k+V([0,-.045,0]),r+u*k+V([0,-.045,0]),.05,.10,'5a3820')
            cumeeira((-(a+.22),yr+.065,zc),(a+.22,yr+.065,zc),telha)
        # água-furtada
        if not gab and h2 is not None and jan and jan.get('dorm') is not None:
            x=jan['dorm'];zz=zf2-.02;y=ht+.05;hh=.52;ww=.66;
            parede(x-ww/2,x+ww/2,y,y+hh,zz,parede_c)
            for s in(-1,1):lateral(x+s*ww/2,zz-.7,zz,y,y+hh,s,parede_c);viga((x+s*(ww/2-.02),y,zz+.015),(x+s*(ww/2-.02),y+hh,zz+.015),.07,.07,CARV,(0,0,1),seg=1)
            janela(x,y+.27,zz,.28,.30,None,False);P=V([(x-ww/2,y+hh,zz),(x+ww/2,y+hh,zz),(x,y+hh+.34,zz)]);add(P,np.tile([0,0,1.],(3,1)),hx(parede_c),[(0,1,2)],'solido',P[:,:2],ROUGH)
            for s in(-1,1):e=V([x+s*(ww/2+.12),y+hh-.10,zz+.14]);r=V([x,y+hh+.40,zz+.14]);telhado(e,(0,0,-1.05),r-e,telha,(.14,.17));viga(e-V([0,.035,0]),r-V([0,.035,0]),.045,.08,'5a3820')
            cumeeira((x,y+hh+.43,zz+.16),(x,y+hh+.43,zz-.85),telha,.05)
        J_=jan or {}
        for x,y in J_.get('t',[]):janela(x,y,.0,.32,.36,ven)
        for x,y in J_.get('s',[]):janela(x,y,ov,.32,.40,ven)
        for y in J_.get('g',[]):janela(0,y,zf2+.0,.26,.30,None,False) if False else None
        if tipo!='estabulo':porta(portax,.0)
        if 'cham' in J_:x,z=J_['cham'];chamine(x,z,ht*.6,yr+.32);CHAM.append((cx+x,yr+.55,zf+z))
        return yr
print('pronto para montar',round(time.time()-T0,1),flush=True)
sl_=open('vila_lugares.py').read();exec(sl_ if REG=='vale' and not CID else sl_[:sl_.index('# ---- mata, moitas')]+sl_[sl_.index('# baús (nós'):])
if CID:exec(open('aldoria_lugares.py').read())
if REG!='vale':[PT[k].clear() for k in('brilha','solido','folha','folha2','capim','luz')];CHAM.clear();LUZES.clear();PONTE.clear();CLAR=[];VELAS=[];exec(open(REG+'_lugares.py').read())
exec(open('vila_grava.py').read())
