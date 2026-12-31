# Verdexa (044): larva de musgo, forma jovem do Nebulor. uso: python3 verdexa.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME='Verdexa'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'folhas.py')).read())
rg=np.random.default_rng(44)
esp=lambda p:np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)
# ---- corpo: z do meio, altura do centro, meia largura, meia altura
_z=V((-.735,-.705,-.640,-.550,-.440,-.300,-.150,-.030,.080,.190,.300,.400,.480,.535,.568,.582));_yc=V((.152,.142,.122,.112,.118,.142,.166,.158,.176,.204,.206,.186,.166,.156,.152,.150));_rx=V((.012,.056,.082,.094,.108,.138,.160,.152,.172,.196,.202,.192,.166,.126,.074,.012));_ry=V((.012,.056,.080,.090,.106,.138,.164,.146,.172,.206,.204,.184,.156,.120,.072,.012))
from scipy.interpolate import PchipInterpolator as PI_
_gz=np.linspace(-.76,.60,900);_YC,_RX,_RY=[np.where((_gz<_z[0])|(_gz>_z[-1]),.004,PI_(_z,v,extrapolate=True)(np.clip(_gz,_z[0],_z[-1]))) for v in(_yc,_rx,_ry)]
CEN=V((.330,.255,.170,.085,.0,-.080,-.160,-.240,-.318,-.394,-.468,-.538,-.604,-.662));LAR=np.diff(np.r_[CEN[0]+.07,CEN])*-1   # dobras entre os gomos
def dobras(z):
    d=np.full(np.shape(z),9.)
    for c in CEN:d=np.minimum(d,np.abs(z-c))
    return d
def miolo(p,liso=0):
    z=p[...,2];yc=np.interp(z,_gz,_YC);rx=np.interp(z,_gz,_RX);ry=np.interp(z,_gz,_RY);x=p[...,0];y=p[...,1]-yc;y=np.where(y<0,y*1.10,y)
    if not liso:
        a=np.arctan2(np.abs(x),y);zd=z+.030*np.sin(a*.9)-.010*np.sin(a*3.)+.006*np.sin(x*31);d=dobras(zd);w=ss(.46,.30,z);g_=((.0095+.0060*np.sin(z*23.+1.))*np.exp(-(d/.0125)**2)-.0045*ss(.040,.012,np.abs(d-.036)))*w*ss(2.9,1.9,a);rx=rx-g_;ry=ry-g_
    k=np.hypot(x/rx,y/ry);g2=np.hypot(x/(rx*rx),y/(ry*ry))+1e-9;return (np.where(k>.05,k*(k-1)/g2,-np.minimum(rx,ry))*.72).astype(f4)
EY=V((.112,.140,.500));EI=V((.94,.10,.40))
def corpo(p):
    a=esp(p);d=un(np.maximum(miolo(p),p[...,2]-.500),eli(p,(0,.166,.430),(.176,.162,.156)),.030);d=un(d,caps(a,(.052,.196,.528),(.150,.170,.440),.0230,.0170),.024);d=un(d,caps(a,(.040,.086,.535),(.135,.092,.455),.0260,.0240),.026)   # pálpebra e bochecha
    c,s=np.cos(-.62),np.sin(-.62);q=a-EY.astype(f4);q=np.stack([q[...,0]*c+q[...,2]*s,q[...,1]+q[...,0]*.20,-q[...,0]*s+q[...,2]*c],-1);e=eli(q,(0,0,0),(.0420,.0270,.054));return -un(-d,e,.007)
AL=EY-V((.013,-.001,.020));alma=lambda p:L(esp(p)-AL.astype(f4))-.0118
# ---- patinhas de musgo
PER=[(z,.072+.034*ss(-.6,.2,z)) for z in(.255,.170,.085,-.110,-.195,-.280,-.360,-.560)];PQ=[]
for k,(z,x) in enumerate(PER):
    for s_ in(1,-1):r=.0265 if k<3 else .0235;PQ+=[[x*s_,.085,z,(x+.020)*s_,.045,z+.006,r*1.10,r],[(x+.020)*s_,.045,z+.006,(x+.022)*s_,.019,z+.013,r,r*.80]]
PQ=np.asarray(PQ,f4);perna=lambda p:np.maximum(capsulas(p,PQ,.010),.0015-p[...,1])
# ---- folhagem
def pende(b,n,osso,l,w=.0040,cor=0):   # fiapo de musgo que cai rente ao corpo
    b=V(b,float);n=nz(V(n,float));la=nz(np.cross(n,V((0,1.,0)))+1e-6);d=rg.uniform(-.35,.35);P_=[b-n*.004,b+n*l*.24-V((0,l*.10,0)),b+n*l*.30+la*l*d*.4-V((0,l*.50,0)),b+n*l*.16+la*l*d-V((0,l*1.0,0))]
    for q in P_:q[1]=max(q[1],.006)
    fita(P_,w,la,osso,cor,.90,14.,perf=(.45,.85,1.,.95,.75,.45,.08),n=7,rasg=.16)
def raminho(b,dirc,osso,n=3,l=.03,w=.0052,cor=0,abre=1.):
    d=nz(V(dirc,float));la=nz(np.cross(d,V((0,1.,.13)))+1e-6);ci=nz(np.cross(la,d));b=V(b,float)
    for k in range(n):
        a=(k/(max(n-1,1))-.5)*1.7*abre if n>1 else 0;e=nz(d*np.cos(a)+la*np.sin(a)+ci*rg.uniform(-.1,.25));m=l*(1-.22*abs(a))*rg.uniform(.8,1.2);fita([b-e*.004,b+e*m*.35+ci*m*.08,b+e*m*.70+ci*m*.06,b+e*m-V((0,m*.16,0))],w,nz(np.cross(e,ci)+la*.2),osso,cor,.85,20.,perf=(.35,.85,1.,.95,.7,.10),n=6,rasg=.05)
def pende(b,n,osso,l,w=.0040,cor=0):   # fiapo de musgo que cai rente ao corpo
    b=V(b,float);n=nz(V(n,float));la=nz(np.cross(n,V((0,1.,0)))+1e-6);d=rg.uniform(-.35,.35);fita([b-n*.004,b+n*l*.26-V((0,l*.10,0)),b+n*l*.34+la*l*d*.4-V((0,l*.50,0)),b+n*l*.22+la*l*d-V((0,l*1.0,0))],w,la,osso,cor,.90,14.,perf=(.45,.85,1.,.95,.75,.45,.08),n=7,rasg=.16)
def samambaia(b,e0,cima,l,osso,n=7,w=.030,cor=1,enr=.0):
    b=V(b,float);e=nz(V(e0,float));c0=nz(V(cima,float));K=[b+e*l*t+c0*(.55*l*np.sin(np.pi*.62*t))-V((0,enr*l*t*t,0)) for t in np.linspace(0,1,6)];c=V(cr(K,24));la0=nz(np.cross(e,c0));fita(K,.0036,la0,osso,cor,.95,0.,perf=(1.,.9,.8,.6,.3),n=10,rasg=0)
    for k in range(n):
        i=int(3+19*k/n);d=nz(c[min(i+2,23)]-c[i-2]);m=w*np.sin(np.pi*(.22+.70*k/n))**.7*rg.uniform(.9,1.1)
        for z in(1,-1):q=c[i];v=nz(d*.60+la0*z+c0*.18);fita([q,q+v*m*.42,q+v*m*.80+d*m*.10,q+v*m+d*m*.24-V((0,m*.10,0))],.0050*(1.1-.35*k/n),nz(d),osso,cor,.82,18.,perf=(.45,.9,1.,.92,.65,.12),n=6,rasg=.04)
    q=c[-1];d=nz(c[-1]-c[-4]);fita([q-d*.003,q+d*w*.3,q+d*w*.6,q+d*w*.85],.0052,la0,osso,cor,.82,18.,perf=(.5,1,1,.6,.1),n=6,rasg=0)
OZ=[('cabeca',.420),('g1',.215),('g2',.040),('corpo',-.130),('g3',-.300),('g4',-.460),('g5',-.620)]
osso_z=lambda z:OZ[int(np.argmin([abs(z-c) for _,c in OZ]))][0]
def ponto(z,a):   # ponto e direção para fora na pele, a = ângulo a partir do alto
    yc,rx,ry=(float(np.interp(z,_gz,v)) for v in(_YC,_RX,_RY));p=V((np.sin(a)*rx,yc+np.cos(a)*ry*(1 if np.cos(a)>0 else 1/1.10),z));n=nz(V((np.sin(a)/rx,np.cos(a)/ry,-(float(np.interp(z+.01,_gz,_RY))-float(np.interp(z-.01,_gz,_RY)))/.02/max(rx,.03)*.6)));return p,n
def olho_perto(p):q=np.abs(p[0])-EY[0],p[1]-EY[1],p[2]-EY[2];return (q[0]/.062)**2+(q[1]/.044)**2+(q[2]/.075)**2<1
for z in np.arange(-.705,.545,.0205):   # saia de musgo caindo dos lados e fiapos no dorso
    R=float(np.interp(z,_gz,_RX))
    for a0,l0,dn in((2.05,.050,1),(1.78,.056,1),(1.50,.050,1),(1.22,.042,1),(.94,.036,1),(.66,.030,.9),(.38,.026,.9),(.12,.022,.8)):
        for s_ in(1,-1):
            if rg.random()>dn:continue
            a=(a0+rg.uniform(-.14,.14))*s_;zz=z+rg.uniform(-.010,.010);p_,n=ponto(zz,a)
            if olho_perto(p_) or (z>.40 and p_[1]<.075):continue
            k_=ss(.36,.48,V(zz));pende(p_-n*.002,n,osso_z(zz),l0*rg.uniform(.7,1.35)*(.6+2.2*R)*(1-.40*float(k_)),rg.uniform(.0032,.0050),0)
for s_ in(1,-1):   # franja caindo sobre os olhos
    for k in range(9):
        x=.060+.013*k;p_=V((x*s_,.186-.045*(x-.05)/.12+.004*np.sin(k*2.),.533-.75*(x-.05)-1.2*(x-.05)**2));pende(p_,V((.45*s_,.2,.9)),'cabeca',rg.uniform(.012,.021),.0040,0)
for _ in range(120):   # musgo em pé, fino, que dá a silhueta felpuda
    z=rg.uniform(-.72,.52);a=rg.normal(0,.78);p_,n=ponto(z,a);q=nz(n+V((rg.uniform(-.35,.35),.45,rg.uniform(-.45,.35))));l=rg.uniform(.012,.030)*(1.25 if rg.random()<.25 else 1.)
    if olho_perto(p_) or abs(a)>1.5:continue
    fita([p_-n*.004,p_+q*l*.4,p_+q*l*.75+V((0,0,-.003)),p_+q*l+V((rg.uniform(-.004,.004),-.12*l,-.18*l))],rg.uniform(.0028,.0042),V((rg.uniform(-1,1),0,rg.uniform(-1,1)))+1e-3,osso_z(z),0 if rg.random()<.8 else 1,.85,10.,perf=(.8,1.,.8,.5,.12),n=5,rasg=.05)
for _ in range(46):   # brotinhos de três folhas
    z=rg.uniform(-.70,.40);a=rg.normal(0,.55);p_,n=ponto(z,a);raminho(p_-n*.002,n+V((0,.35,rg.uniform(-.3,.3))),osso_z(z),3,rg.uniform(.018,.032),.0040,1 if rg.random()<.45 else 0,.9)
for z,a,l in((.250,.10,.092),(.205,-.28,.078),(.165,.34,.070),(-.120,-.12,.080),(-.165,.25,.066),(-.200,-.35,.058),(-.640,.0,.060)):   # samambaias nas duas corcovas e na ponta
    p_,n=ponto(z,a);samambaia(p_-n*.004,n+V((np.sin(a)*1.2,.25,-.55)),(0,1,0),l,osso_z(z),6,.022,1 if l<.075 else 2,.25)
GO=[]
for z,a,l in((.300,-.16,.060),(.120,.22,.052),(-.060,-.20,.046),(-.420,.12,.040)):   # hastes finas com gota de orvalho aceso
    p_,n=ponto(z,a);e=nz(n+V((np.sin(a)*.8,.5,.25)));q=[p_-n*.004,p_+e*l*.45,p_+e*l*.85+V((0,.0,.10*l)),p_+e*l*.95+V((0,-.06*l,.34*l))];fita(q,.0030,V((1.,0,0)),osso_z(z),1,1.,0.,perf=(1.,.9,.8,.7,.5),n=10,rasg=0);GO.append((*(q[-1]-V((0,.007,0))),osso_z(z)))
fecha_fitas()
GP_=V([q[:3] for q in GO],float);GR=.0098;gota=lambda p:np.min(np.stack([L(p-q.astype(f4))-GR for q in GP_],-1),-1)
def pecas(p):yield 'corpo',corpo(p);yield 'perna',perna(p);yield 'alma',alma(p);yield 'gota',gota(p);yield 'fita',fitas(p)
def dist(p):
    d=dict(pecas(p));return np.minimum(un(un(un(d['corpo'],d['perna'],.016),d['fita'],.0025),d['gota'],.003),d['alma'])
_a,_b=FT[0].reshape(-1,3).min(0)-.03,FT[0].reshape(-1,3).max(0)+.03;LO=np.minimum(_a,V((-.27,-.02,-.78)));HI=np.maximum(_b,V((.27,.46,.62)));lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('alma','gota');LUZ_=('alma','gota');PEDACO=90
def fibra(P):   # coordenada da pincelada: desce do dorso para os lados
    a=np.arctan2(np.abs(P[:,0]),P[:,1]-np.interp(P[:,2],_gz,_YC));zd=P[:,2]+.030*np.sin(a*.9)-.010*np.sin(a*3.)+.006*np.sin(P[:,0]*31);return zd,a
def relevo(n,P):
    if n in('corpo','perna'):z,a=fibra(P);Q=np.c_[z,a*.022,np.sign(P[:,0])*.2+0*a];kq=ss(.33,.45,P[:,2])[:,None];Q=Q*(1-kq)+np.c_[P[:,0]*1.0+.012*np.sin(P[:,1]*24),P[:,1]*.16,P[:,2]*.75+.9]*kq;return .0026*(ru(Q,300.,2.,3)-.5)+.0012*(ru(Q,620.,9.,2)-.5)+.0020*(ru(P,60.,3.,2)-.5)
    if n=='fita':d,i,t,s=fitas(P,1);return .0008*np.exp(-(s/.15)**2)+.0004*np.cos((np.abs(s)*1.2-t*4)*9)
    return np.zeros(len(P))
def musgo(P,N):   # mesmas camadas do Nebulor, mais claras e macias
    m=len(P);z,a=fibra(P);Q=np.c_[z,a*.022,np.sign(P[:,0])*.2+0*a];kq=ss(.33,.45,P[:,2])[:,None];Q=Q*(1-kq)+np.c_[P[:,0]*1.0+.012*np.sin(P[:,1]*24),P[:,1]*.16,P[:,2]*.75+.9]*kq;r1=ru(P,9.,1.,3);f1=ru(Q,300.,2.,3);f2=ru(Q,620.,9.,2);f3=ru(Q,95.,4.,3);h=P[:,1]
    c=np.tile(hx('6a9a2c'),(m,1));c=mix(c,'35744c',.80*ss(.17,.02,h));c=mix(c,'9ab23a',.70*ss(.22,.40,h));c=mix(c,'3f7a3a',.45*ss(.50,.30,r1));c=mix(c,'b0a83a',.35*ss(.54,.74,r1))
    c=mix(c,'2a5a30',.70*ss(.46,.26,f1));c=mix(c,'1c4238',.50*ss(.1,-.7,N[:,1]));c=mix(c,'bcd84a',.80*ss(.50,.70,f1+.10*(f3-.5)));c=mix(c,'e6ec86',.70*ss(.60,.80,f2*.55+f1*.45+.08*N[:,1]));c=mix(c,'fbf6bc',.55*ss(.70,.86,f2*.6+f3*.3+.13*N[:,1]));c=mix(c,'c8903c',.35*ss(.66,.82,f3)*ss(.10,.25,h));c=mix(c,'6accaa',.35*ss(.60,.78,ru(Q,60.,11.,2)));return c
def pinta(n,P,N):
    m=len(P);r3=ru(P,34.,7.,3)
    if n=='alma':
        d=np.linalg.norm(esp(P)-(AL+V((.006,.001,.008))),axis=1)/.0118;c=np.tile(hx('2fd8d0'),(m,1));c=mix(c,'eafff8',ss(.75,.25,d));return mix(c,'0d5a64',ss(.9,1.4,d))
    if n=='gota':c=np.tile(hx('58e0d8'),(m,1));c=mix(c,'f4fff0',ss(.2,.8,N[:,1])*.9);return mix(c,'1f8a9a',ss(-.1,-.8,N[:,1])*.7)
    if n=='fita':
        d,i,t,sl=fitas(P,1);z=(i*.618)%1;k=np.array([f['cor'] for f in FI])[i];c=np.tile(hx('6f9f2e'),(m,1));c=mix(c,'35702c',.80*ss(.45,.0,t));c=mix(c,'cfe058',.80*ss(.50,1.,t)*(.4+.6*z));c=mix(c,'3f9f72',.55*(z>.72)*(k<1));c2=np.tile(hx('3f9a5a'),(m,1));c2=mix(c2,'1f6248',.8*ss(.4,.0,t));c2=mix(c2,'b4e884',.75*ss(.45,1.,t));c=np.where((k==1)[:,None],c2,c);c=mix(c,'eaa848',.70*(k==2)*ss(.25,.95,t));c=mix(c,'f0f6b4',.65*ss(.18,.05,np.abs(sl)));c=mix(c,'2a5a22',.35*ss(.75,1.,np.abs(sl)));return c*(.84+.26*r3)[:,None]
    c=musgo(P,N)
    if n=='perna':return mix(c,'2f6a4c',.45*ss(.07,.01,P[:,1]))*(.86+.22*r3)[:,None]
    z,a=fibra(P);d=dobras(z);w=ss(.46,.30,P[:,2])*ss(2.9,1.9,a);c=mix(c,'1a3a26',.80*w*ss(.0170,.0030,d));c=mix(c,'eef4a0',.30*w*ss(.030,.040,d)*ss(.0,.6,N[:,1]))
    A2=esp(P);c_,s_=np.cos(-.62),np.sin(-.62);q=A2-EY;eo=np.sqrt(((q[:,0]*c_+q[:,2]*s_)/.0420)**2+((q[:,1]+q[:,0]*.20)/.0270)**2+((-q[:,0]*s_+q[:,2]*c_)/.054)**2);c=mix(c,'2c4a24',.60*ss(1.45,1.08,eo));c=mix(c,'070c0c',.985*ss(1.24,1.04,eo));fa=ss(.40,.50,P[:,2])*(eo>1.3);c=mix(c,'dff08c',.22*fa*ss(-.1,.6,N[:,1]));c=mix(c,'e8a070',.30*np.exp(-((A2[:,0]-.120)**2+(A2[:,1]-.086)**2+(A2[:,2]-.480)**2)/.026**2))
    return c*(.86+.22*r3)[:,None]
def rugo(n,X):r={'alma':.1,'gota':.05,'corpo':.84,'perna':.84,'fita':.55}[n]+.10*(ru(X,40.,1.,2)-.5);return np.where((np.abs(np.abs(X[:,0])-EY[0])<.05)&(np.abs(X[:,1]-EY[1])<.032)&(X[:,2]>.44),1.,r) if n=='corpo' else r
def brilho(n,X,C):return C*{'alma':.90,'gota':.80}.get(n,.035)
def chamas():return None
def extra():
    def onde(o,X,N):q=np.abs(X[:,0])-EY[0],X[:,1]-EY[1],X[:,2]-EY[2];return np.isin(o,['corpo','perna'])*ss(.75,1.1,np.sqrt((q[0]/.050)**2+(q[1]/.034)**2+(q[2]/.07)**2))*ss(.012,.03,X[:,1])
    return[felpa(FIOS_N.get(T,2600)*13//10,onde,lambda o,X,N:np.where(o=='perna',.012,.0175)*(1-.25*ss(.36,.48,X[:,2]))*(1+.35*ss(.2,.9,N[:,1])),.62,.0013 if T>1600 else .0019 if T>1000 else .0026)]
O=dict(base=(None,(0,0,0)))
for n,z in OZ:O[n]=('base',(0,float(np.interp(z,_gz,_YC)),z))
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n=='alma':W[:,I['cabeca']]=1;return W
    if n=='gota':
        i=np.argmin(np.linalg.norm(P[:,None]-GP_[None],axis=2),1);W[np.arange(len(P)),[I[GO[k][3]] for k in i]]=1;return W
    z=P[:,2]
    if n=='fita':d,i,t,s=fitas(P,1);z=np.array([f['c'][0][2] for f in FI])[i]
    c=V([q for _,q in OZ]);r=np.ones(len(P))
    for k in range(len(OZ)):
        lo=ss((c[k]+c[k-1])/2+.055,(c[k]+c[k-1])/2-.055,z) if k else np.ones(len(z));hi=ss((c[k]+c[k+1])/2+.055,(c[k]+c[k+1])/2-.055,z) if k<len(OZ)-1 else np.zeros(len(z));W[:,I[OZ[k][0]]]=np.maximum(lo-hi,0)
    return W
sn=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
def onda(p,f,n,sobe,encolhe,gira,lado=0.):   # onda que nasce na cauda e corre até a cabeça
    for k,(o,z) in enumerate(OZ):
        h=.125*(k-6);u=max(0.,sn(f,n,h))**1.4;p[o]=dict(t=(lado*sn(f,n,h+.1),sobe*u*(.55 if o=='cabeca' else 1.),encolhe*sn(f,n,h-.25)),r=(gira*np.cos(2*np.pi*(n*f+h))*(sn(f,n,h)>-.35),lado*260*sn(f,n,h+.3),0))
def CLIPES():
    R={};t=np.linspace(0,3.2,41);ps=[]
    for f in t/3.2:
        p={}
        for k,(o,z) in enumerate(OZ):q=sn(f,1,-.05*k);p[o]=dict(t=(.004*sn(f,1,.13*k),.006*(q+1),0),s=(1+.016*q,1+.024*q,1.))
        p['cabeca']=dict(t=(.010*sn(f,1,.1),.008+.008*sn(f,1,.2),.004*sn(f,2)),r=(3*sn(f,1,.2),7*sn(f,1,.1),3*sn(f,1,.35)));p['g5']['r']=(-6+6*sn(f,2,.1),8*sn(f,2,.3),0);p['g5']['t']=(.008*sn(f,2,.3),.012+.010*sn(f,2,.1),0);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def anda(N,sobe,enc,gi,la):
        ps=[]
        for f in np.linspace(0,1,N):
            p={};onda(p,f,1,sobe,enc,gi,la);x=p['cabeca'];x['r']=(x['r'][0]*.6-4,x['r'][1],0);ps.append(p)
        ps[-1]=ps[0];return ps
    R['walk']=quadros(np.linspace(0,.6,25),anda(25,.050,.034,11,.006),True);R['run']=quadros(np.linspace(0,.6,25),anda(25,.082,.052,17,.004),True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,26),.16,.24]);f=t/T_;K_=lambda l,z=0.:curva([(0,(z,))]+[(a,(b,)) for a,b in l]+[(1,(z,))],f)[:,0]
    ps=[{} for _ in t]   # recolhe como mola, ergue a cabeça e cai com o peso
    for k,(o,z) in enumerate(OZ):
        w=1-k/6;zz=K_([(p_,-.13*w),(i_,.17*(.45+.55*w)),(.55,.15*(.45+.55*w))]);yy=K_([(p_,.165*w**1.6+.05*np.sin(np.pi*k/6)),(i_,.0),(.40,.018*w)]);rx=K_([(p_,-30*w**1.4),(i_,13*w),(.45,8*w),(.7,-3*w)]);sy=K_([(p_,1.05),(i_,.90 if k<3 else .97),(.5,.95)],1.)
        for j in range(len(t)):ps[j][o]=dict(t=(0,float(yy[j]),float(zz[j])),r=(float(rx[j]),0,0),s=(float(2-sy[j]),float(sy[j]),1.))
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;ps=[{} for _ in t]
    for k,(o,z) in enumerate(OZ):
        w=1-k/6;zz=K_([(.24,-.10*w-.01),(.6,-.03*w)]);yy=K_([(.24,.05*w),(.6,.008)]);rx=K_([(.24,-22*w),(.6,5*w)]);ry=K_([(.24,20*w-6),(.6,-5*w)])
        for j in range(len(t)):ps[j][o]=dict(t=(0,float(yy[j]),float(zz[j])),r=(float(rx[j]),float(ry[j]),0))
    R['hit']=quadros(t,ps);t=np.linspace(0,.95,32);f=t/.95;ps=[]
    q=lambda l:curva([(0,(0,))]+[(a,(b,)) for a,b in l],f)[:,0];er=q([(.18,1),(.40,.55),(.62,0),(1,0)]);vi=q([(.20,-8),(.62,88),(.74,80),(1,84)]);en=q([(.2,0),(.62,.7),(1,1)])   # ergue, tomba de lado e se enrola
    for j in range(len(t)):
        p=dict(base=dict(r=(0,0,float(vi[j])),t=(0,0,0)))
        for k,(o,z) in enumerate(OZ):
            u=(k-2.6)/3.4;p[o]=dict(t=(float(en[j]*.20*u*u),float(er[j]*.10*(1-k/6)),float(-en[j]*.16*u)),r=(float(-18*er[j]*(1-k/6)),float(en[j]*-44*u),0))
        ps.append(p)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));al=[np.percentile(pele(mundo_ossos(p),sub)[:,1],.6) for p in ps]
    for p,v in zip(ps,al):p['base']['t']=(0,float(-v+.004),0)
    R['defeat']=quadros(t,ps);return R
if __name__=='__main__':roda()
