# Ossorio (050): esqueleto de quatro apoios, cabeçudo, olhos de fogo azul e fumaça roxa
# uso: python3 ossorio.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME='Ossorio'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'cranio.py')).read())
KH=1.11;CH=V((0,.640,.330));RH=Rx(np.radians(9));cab=lambda p:((p-CH.astype(f4))@RH.astype(f4))/KH;daca=lambda q:CH+RH@V(q,float)*KH
# pontos do esqueleto (lado +x; o outro é espelho)
OM_,CO_,PU_=V((.118,.560,.120)),V((.172,.345,.060)),V((.160,.092,.170))
QU_,JO_,TO_=V((.078,.455,-.270)),V((.172,.262,-.135)),V((.150,.082,-.320))
ESP=[(0,.560,.225),(0,.590,.160),(0,.612,.070),(0,.605,-.030),(0,.565,-.130),(0,.505,-.215),(0,.465,-.290),(0,.405,-.340),(0,.345,-.345)]
OSS={}   # osso do esqueleto -> cápsulas
def osso(n,a,b,r,k=1.55,duplo=1):  # fêmur de desenho: haste fina com duas cabeças em cada ponta
    a,b=V(a,float),V(b,float);e=nz(b-a);l=nz(np.cross(e,V((0,0,1.)) if abs(e[2])<.8 else V((0,1.,0))));m=(a+b)/2;L_=OSS.setdefault(n,[]);L_+=[[*a,*m,r*1.12,r*.86],[*m,*b,r*.86,r*1.12]]
    for q,s in((a,1),(b,-1)):
        for z in((1,-1) if duplo else (0,)):c=q+l*z*r*.72;L_.append([*c,*(c+e*s*r*.5),r*k*.86,r*k*.70])
VER=[]
c_=cr([V(x,float) for x in ESP],22)
for i in range(1,22):
    e=nz(c_[i+1]-c_[i-1]);up=nz(np.cross(e,V((1.,0,0))));up=up if up[1]>0 or i>17 else -up;r=.0185*(1-.012*i) if i<17 else .0150*(1-(i-16)*.10);p=c_[i];b='pesc' if i<5 else 'corpo' if i<14 else 'lombo';VER.append((p,e,b))
    q=[[*(p-e*.008),*(p+e*.008),r,r]]
    if i<18:h=.032 if i>4 else .020;q+=[[*p,*(p+up*h-e*.010),r*.55,r*.26],[*p,*(p+V((r*1.9,.006,0))),r*.45,r*.30],[*p,*(p+V((-r*1.9,.006,0))),r*.45,r*.30]]
    OSS.setdefault(b,[]).extend(q)
def costela(z,w,h,cz):
    y=np.interp(z,[-.13,-.03,.07,.16],[.565,.605,.612,.590]);return [(.010,y,z),(w*.62,y+.012,z-.008),(w,y-.055,z+.004),(w*.98,y-h*.62,z+cz*.6),(w*.62,y-h*.95,z+cz),(.014,y-h,z+cz*1.25)]
CO=[costela(z,w,h,cz) for z,w,h,cz in((.112,.074,.150,.030),(.072,.092,.180,.034),(.032,.103,.198,.036),(-.008,.106,.200,.036),(-.048,.102,.176,.034),(-.088,.092,.128,.026))]
for k,pt in enumerate(CO):
    n=5 if k<5 else 4
    for s in(1,-1):OSS['corpo']+=tubo_q([V(p_)*V((s,1,1)) for p_ in (pt if k<5 else pt[:5])],(.0085,.0098,.0100,.0098,.0088,.0080),12)
OSS['corpo']+=tubo_q([(0,.445,.155),(0,.425,.080),(0,.402,.000),(0,.430,-.030)],(.0125,.0145,.0135,.008),6)   # esterno
def mao(n,pu,fr,ab,L1,L2,L3,r,ex=0):  # punho, palma e dedos em garra apoiados no chão
    s=np.sign(pu[0]);B=OSS.setdefault(n,[]);D=[]
    for k,(a,c) in enumerate(ab):
        a_=np.radians(a);d=V((s*np.sin(a_),0,np.cos(a_)));k0=pu+V((s*c*.6,-.012,.012));k1=pu+d*L1+V((s*c,0,0));k1[1]=.046-ex*.010;k2=k1+d*L2;k2[1]=.040;k3=k2+d*L3;k3[1]=.0085;m=k1+(k2-k1)*.5;m[1]+=.006
        for u,v,ra in((k0,k1,r),(k1,k2,r*.92),(k2,k3,r*.80)):e=nz(v-u);B+=[[*u,*v,ra*1.0,ra*.78],[*u,*(u+e*ra*.6),ra*1.42,ra*1.25],[*v,*(v-e*ra*.5),ra*1.25,ra*1.05]]
        B[-1]=[*k3,*(k3+d*.016-V((0,.004,0))),ra*.75,.0022]
    B+=[[*(pu+V((s*x,-.010,z))),*(pu+V((s*x,-.016,z+.012))),.0125,.0125] for x in(-.014,.004,.020) for z in(.0,.020)]
for s,n in((1,'E'),(-1,'D')):
    M_=V((s,1,1));om,co,pu,qu,jo,to=[x*M_ for x in(OM_,CO_,PU_,QU_,JO_,TO_)]
    # escápula e clavícula
    OSS['corpo']+=[[*V((s*.098,.588,.105)),*V((s*.082,.618,-.010)),.017,.008],[*V((s*.098,.588,.105)),*V((s*.110,.545,.020)),.016,.007],[*V((s*.110,.545,.020)),*V((s*.082,.618,-.010)),.008,.008],[*V((s*.095,.580,.060)),*V((s*.092,.590,.03)),.013,.011],[*om,*V((s*.045,.500,.170)),.0125,.0095]]
    osso('ba'+n,om,co,.0150);e=nz(pu-co);l=nz(np.cross(e,V((s,0,.4))));osso('bb'+n,co+l*.0155,pu+l*.014,.0085,1.55,0);osso('bb'+n,co-l*.0155,pu-l*.014,.0088,1.6,0)
    mao('bc'+n,pu,1,((-20,-.024),(-4,-.010),(9,.004),(24,.017),(58,.022)),.066,.048,.046,.0078)
    osso('ca'+n,qu,jo,.0165);e=nz(to-jo);l=nz(np.cross(e,V((s,0,.4))));osso('cb'+n,jo+l*.013,to+l*.010,.0112,1.45,0);osso('cb'+n,jo-l*.021,to-l*.015,.0070,1.5,0)
    mao('cc'+n,to,1,((-14,-.020),(-1,-.008),(11,.004),(26,.015)),.092,.044,.040,.0080,1);OSS['cc'+n]+=[[*to,*(to+V((0,-.050,-.034))),.018,.0175]]
    # bacia: asa do ilíaco e arco de baixo
    OSS['lombo']+=tubo_q([(s*.020,.505,-.225),(s*.075,.545,-.235),(s*.105,.515,-.265),(s*.082,.465,-.285),(s*.040,.430,-.300),(s*.052,.395,-.325),(s*.018,.392,-.305),(0,.405,-.290)],(.011,.012,.013,.022,.014,.013,.011,.011),14)
    OSS['lombo']+=tubo_q([(s*.030,.500,-.240),(s*.070,.515,-.255),(s*.080,.470,-.280)],(.014,.011,.016),5)
TUDO={n:np.asarray(c,f4) for n,c in OSS.items()};ORD=list(TUDO)
def ossos_(p):
    d=None
    for n in ORD:e=capsulas(p,TUDO[n],.007 if n[:2] not in('bc','cc') else .0045);d=e if d is None else np.minimum(d,e)
    return d
TEND=np.asarray(tubo_q([V(x)-V((0,.004,0)) for x in ESP[:7]],(.013,.015,.014,.013,.015,.016,.012),20)+tubo_q([(.0,.60,.12),(.020,.53,.10),(-.012,.47,.06),(.0,.42,.03)],(.010,.008,.007,.005),8)+tubo_q([(.0,.60,.0),(-.018,.52,-.01),(.014,.46,-.02),(.0,.41,.0)],(.010,.007,.007,.005),8)+tubo_q([(0,.555,-.13),(.016,.50,-.17),(0,.47,-.23)],(.009,.007,.010),6),f4)
def pecas(p):
    q=cab(p);yield 'osso',ossos_(p);yield 'cranio',so(p,CH,.23,lambda x:cranio(cab(x))*KH);yield 'mand',so(p,daca((0,-.12,.07)),.19,lambda x:mandibula(cab(x))*KH);yield 'dente',so(p,daca((0,-.13,.11)),.11,lambda x:dentes(cab(x))*KH);yield 'dente_b',so(p,daca((0,-.14,.10)),.11,lambda x:dentes(cab(x),1)*KH)
    yield 'olho',so(p,daca((0,-.03,.09)),.12,lambda x:globo(cab(x))*KH);yield 'tendao',capsulas(p,TEND,.01)
def dist(p):
    n,d=zip(*pecas(p));a=un(d[1],d[3],.004);b=un(d[2],d[4],.004);r=d[0]
    for x in(a,b,d[5],d[6]):r=np.minimum(r,x)
    return r
LO,HI=V([-.37,-.008,-.47]),V([.37,.83,.58]);lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('osso','cranio','mand','dente','dente_b','olho');LUZ_=('olho',);PEDACO=60
def relevo(n,P):
    if n in('osso','cranio','mand'):return .0016*(ru(P*V((1,1,1)),46.,1.,3)-.5)+.0010*(ru(P,150.,4.,2)-.5)-.0022*fendas(None,P)-.0012*ss(.26,.10,cel(P,95.,5,.95)[0])*ss(.45,.65,ru(P,18.,8.))
    if n in('dente','dente_b'):return .0005*(ru(P*V((3,.6,3)),120.,1.)-.5)
    if n=='tendao':return .0016*np.sin(ru(P,30.,2.,2)*26)
    return np.zeros(len(P))
def pinta(n,P,N):
    m=len(P);r1=ru(P,15.,1.,3);r2=ru(P,95.,2.,2);r3=ru(P,38.,7.,2)
    if n in('osso','cranio','mand'):
        c=np.tile(hx('dfc894'),(m,1));c=mix(c,'c29a5e',.70*ss(.44,.70,r1));c=mix(c,'f3e6c0',.50*ss(.50,.75,ru(P,9.,22.,2)));c=mix(c,'8f6a3c',.40*ss(-.2,-.95,N[:,1]));f=fendas(None,P);c=mix(c,'4a2e1c',.85*f);p_=ss(.26,.12,cel(P,95.,5,.95)[0])*ss(.45,.65,ru(P,18.,8.));c=mix(c,'6e4c2c',.65*p_)
        if n=='osso':
            c=mix(c,'6b4a2c',.45*ss(.10,.02,P[:,1]));Y=P;b=np.min(np.stack([np.linalg.norm(Y-v[0],axis=1) for v in VER],1),1);c=mix(c,'6a4636',.35*ss(.030,.012,b))
            for a_,w in((CO_,.05),(JO_,.05),(OM_,.045),(QU_,.05)):c=mix(c,'fff1cc',.30*ss(w,.015,np.linalg.norm(np.abs(P)*V((1,1,0))+P*V((0,0,1))-a_,axis=1)))
        else:
            q=cab(P);a=np.c_[np.abs(q[:,0]),q[:,1:]];o=np.linalg.norm((a-V((.0475,-.0345,.108)))/V((.040,.032,.05)),axis=1);dz=ss(1.15,.70,o) if n=='cranio' else 0*o;c=mix(c,'2a1420',.96*dz);c=mix(c,'2f86d8',.45*ss(.85,.40,o)*(n=='cranio'));na=np.linalg.norm((a-V((.007,-.070,.140)))/V((.012,.022,.03)),axis=1);c=mix(c,'2c1812',.95*ss(1.05,.75,na)*(n=='cranio'))
            br=ss(.020,.0,np.abs(q[:,1]-(.010+.40*a[:,0]-.0)))*ss(.05,.09,q[:,2])*(n=='cranio');c=mix(c,'fff0c4',.45*br);c=mix(c,'7a5230',.45*ss(-.095,-.118,q[:,1])*(n=='cranio')*ss(.05,.1,q[:,2]));c=mix(c,'a57c48',.35*ss(-.02,-.10,q[:,2]))
            su=np.abs(q[:,2]-.018-.010*np.sin(q[:,0]*160)-.006*np.sin(q[:,0]*380+1));c=mix(c,'6b4326',.75*ss(.0030,.0012,su)*ss(.055,.080,q[:,1])*(n=='cranio'))
        return c*(.80+.24*r3+.14*r2)[:,None]
    if n in('dente','dente_b'):q=cab(P);u=(q[:,1]+.112)/-.022 if n=='dente' else (q[:,1]+.160)/.022;c=mix(np.tile(hx('f0e2b8'),(m,1)),'a87c46',.75*ss(.45,-.1,u));return c*(.82+.25*r3)[:,None]
    if n=='olho':q=cab(P);a=np.c_[np.abs(q[:,0]),q[:,1:]];e=np.hypot(a[:,0]-.0455,a[:,1]+.0375);c=mix(np.tile(hx('1f74dc'),(m,1)),'52c0ff',ss(.021,.011,e));return mix(c,'f0ffff',ss(.0125,.0055,e))
    c=np.tile(hx('38203f'),(m,1));c=mix(c,'6a3a78',.6*ss(.5,.75,r1));return mix(c,'1c0e22',.6*ss(.5,.3,r3))*(.8+.3*r2)[:,None]
def rugo(n,X):return {'olho':.15,'dente':.30,'dente_b':.30,'tendao':.38}.get(n,.62)+.14*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):
    if n=='olho':return C*1.
    if n=='cranio':q=cab(X);a=np.c_[np.abs(q[:,0]),q[:,1:]];o=np.linalg.norm((a-V((.0475,-.0345,.105)))/V((.044,.036,.05)),axis=1);return hx('1a6fd0')*(.55*ss(1.15,.45,o))[:,None]
    return np.zeros((len(X),3))
O=dict(base=(None,(0,0,0)),lombo=('base',(0,.500,-.215)),corpo=('lombo',(0,.575,-.110)),pesc=('corpo',(0,.600,.120)),cabeca=('pesc',(0,.585,.215)),mandibula=('cabeca',daca((0,-.052,.010))))
for s,n in((1,'E'),(-1,'D')):
    M_=V((s,1,1));O['ba'+n]=('corpo',OM_*M_);O['bb'+n]=('ba'+n,CO_*M_);O['bc'+n]=('bb'+n,PU_*M_);O['ca'+n]=('lombo',QU_*M_);O['cb'+n]=('ca'+n,JO_*M_);O['cc'+n]=('cb'+n,TO_*M_)
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)))
    if n in('cranio','dente','olho'):W[:,IO['cabeca']]=1
    elif n in('mand','dente_b'):W[:,IO['mandibula']]=1
    elif n=='osso':
        D=np.stack([capsulas(P.astype(f4),TUDO[k],.0001) for k in ORD],1);k=np.argmin(D,1)
        for i,b in enumerate(ORD):W[k==i,IO[b]]=1
    else:z=P[:,2];a=ss(-.17,-.10,z);b=ss(.10,.17,z);W[:,IO['lombo']]=1-a;W[:,IO['corpo']]=a*(1-b);W[:,IO['pesc']]=a*b
    return W
def chamas():
    r=np.random.default_rng(3);F=[];roxo=('5a2a96','1e0c34');az=('2f8ff0','bff0ff')
    for z,y,l in((.17,.605,.10),(.10,.640,.13),(.03,.645,.14),(-.05,.635,.13),(-.12,.600,.11),(-.20,.555,.09)):   # fumaça roxa que sai da espinha
        for s in(1,-1):b=V((s*r.uniform(.006,.022),y,z+r.uniform(-.02,.02)));F.append(lingua([b,b+V((s*.016,l*.34,-.026)),b+V((s*.002,l*.58,-.070)),b+V((s*.024,l*.84,-.112)),b+V((s*.010,l*.95,-.160))],r.uniform(.012,.018),'pesc' if z>.12 else 'corpo' if z>-.11 else 'lombo',*roxo,16))
    for s,n in((1,'E'),(-1,'D')):   # fogo azul nos calcanhares, nos punhos e escapando dos olhos
        t=TO_*V((s,1,1));p=PU_*V((s,1,1));o=daca((s*.066,-.018,.098))
        for k in range(4):x=t+V((s*r.uniform(-.022,.026),-.058,r.uniform(-.03,.03)));h=r.uniform(.07,.13);F.append(lingua([x,x+V((s*.010,h*.35,-.012)),x+V((-s*.004,h*.7,-.034)),x+V((s*.010,h,-.062))],r.uniform(.011,.017),'cc'+n,*az))
        F.append(lingua([o,o+V((s*.016,.030,-.010)),o+V((s*.020,.062,-.044)),o+V((s*.030,.090,-.088))],.0095,'cabeca',*az))
    return junta_chamas(F)
def pernas(p,al,x0):
    """al: {'E'/'D' + 'b'/'c': (alvo do punho/tornozelo, inclinação da mão em graus)}"""
    for (n,t),(alvo,inc) in al.items():
        s=1 if n=='E' else -1;cad=[(t+'a'+n,'xz'),(t+'b'+n,'x'),(t+'c'+n,'xz')];b=(PU_ if t=='b' else TO_)*V((s,1,1));pt=b+V((0,-.04,.05));q=ik(p,cad,t+'c'+n,pt,V(alvo)+Rx(np.radians(inc))@V((0,-.04,.05)),x0.get((n,t),[0,0,0,0,0]),[50,25,60,50,25],.22,(b+V((0,.03,-.05)),Rx(np.radians(inc))@V((0,-.07,.10)),1.6));x0[(n,t)]=q
def casa(n,t):return (PU_ if t=='b' else TO_)*V((1 if n=='E' else -1,1,1))
def ciclo(N,S,duty,alto,fases,cor_):
    ps=[];x0={}
    for f in list(np.linspace(0,1,N)[:-1])*2:
        p=cor_(f);al={}
        for k,(n,t) in enumerate((('E','b'),('D','b'),('E','c'),('D','c'))):
            u=(f+fases[k])%1
            if u<duty:z=S*duty*(.5-u/duty);y=0;i=0
            else:w=(u-duty)/(1-duty);e=w*w*(3-2*w);z=S*duty*(e-.5);y=alto*np.sin(np.pi*w)**.9;i=(38 if t=='b' else 46)*np.sin(np.pi*min(1,w*1.25))*(1-w)
            al[(n,t)]=(casa(n,t)+V((0,y,z)),i)
        pernas(p,al,x0);ps.append(p)
    ps=ps[N-1:];return ps+[ps[0]]
def parado(p,x0,des=V((0,0,0))):pernas(p,{(n,t):(casa(n,t)+des,0) for n in'ED' for t in'bc'},x0)
def CLIPES():
    R={};t=np.linspace(0,2.4,25);x0={};ps=[];s=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
    for f in t/2.4:
        p=dict(lombo=dict(t=(0,-.006+.006*s(f,1),0),r=(1.5*s(f,1,.1),0,1.5*s(f,1,.3))),corpo=dict(r=(-1.5*s(f,1,.05),2*s(f,1,.35),0)),pesc=dict(r=(3*s(f,1,.2),5*s(f,1,.55),0)),cabeca=dict(r=(-4*s(f,1,.25)+(6*max(0,s(f,2,.1))**6),7*s(f,1,.6),5*s(f,1,.45))),mandibula=dict(r=(3+5*max(0,s(f,3))**2*max(0,s(f,1,.2)),0,0)));parado(p,x0);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def anda(f):c=lambda n,h=0.:np.cos(2*np.pi*(n*f+h));return dict(lombo=dict(t=(0,-.022+.012*c(2,.1),0),r=(2*c(2,.2),5*c(1,.0),4*c(1,.25))),corpo=dict(r=(-2*c(2,.2),-9*c(1,.0),-6*c(1,.25))),pesc=dict(r=(4*c(2,.3),5*c(1),0)),cabeca=dict(r=(-5*c(2,.42),4*c(1,.05),4*c(1,.3))),mandibula=dict(r=(4+3*c(2,.5),0,0)))
    R['walk']=quadros(np.linspace(0,.6,21),ciclo(21,.44,.58,.060,(0,.5,.5,0),anda),True)
    def corre(f):c=lambda n,h=0.:np.cos(2*np.pi*(n*f+h));return dict(lombo=dict(t=(0,-.010+.045*c(1,.35),0),r=(10*c(1,.05),0,0)),corpo=dict(r=(-14*c(1,.0),0,0)),pesc=dict(r=(6*c(1,.45),0,0)),cabeca=dict(r=(8*c(1,.5),0,3*c(1,.2))),mandibula=dict(r=(10+6*c(1,.3),0,0)))
    R['run']=quadros(np.linspace(0,.6,25),ciclo(25,1.02,.34,.110,(0,.90,.50,.42),corre),True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_
    # bote: encolhe, salta com as duas mãos à frente e morde
    K_=lambda l:curva([(0,(0,0,0))]+l+[(1,(0,0,0))],f);bz=K_([(p_,(0,-.075,-.11)),(i_,(0,.030,.21)),(.56,(0,-.02,.23)),(.80,(0,-.01,.08))]);lr=K_([(p_,(13,0,0)),(i_,(-9,0,0)),(.56,(4,0,0))]);cr_=K_([(p_,(6,0,0)),(i_,(-5,0,0)),(.56,(8,0,0))]);ca=K_([(p_,(-20,0,0)),(i_,(-2,0,0)),(.52,(20,0,0)),(.75,(5,0,0))]);mb=K_([(p_,(14,0,0)),(i_-.04,(42,0,0)),(.50,(-2,0,0)),(.7,(3,0,0))]);mz=curva([(0,(0,0,0)),(p_,(0,0,.0)),(p_+.04,(0,.10,.02)),(i_,(0,.22,.36)),(.56,(0,.0,.30)),(.72,(0,.0,.26)),(.88,(0,.05,.10)),(1,(0,0,0))],f);pz_=curva([(0,(0,0,0)),(i_-.03,(0,0,0)),(.55,(0,.05,.12)),(.66,(0,0,.20)),(.86,(0,.04,.08)),(1,(0,0,0))],f);x0={};ps=[]
    for k in range(len(t)):
        p=dict(base=dict(t=(0,0,0)),lombo=dict(t=tuple(bz[k]),r=tuple(lr[k])),corpo=dict(r=tuple(cr_[k])),cabeca=dict(r=tuple(ca[k])),pesc=dict(r=tuple(cr_[k]*.6)),mandibula=dict(r=tuple(mb[k])));al={}
        for n in'ED':al[(n,'b')]=(casa(n,'b')+mz[k]*V((1,1 if n=='D' else .86,1))+V((0,0,0)),-46*mz[k][1]/.25);al[(n,'c')]=(casa(n,'c')+pz_[k],0)
        pernas(p,al,x0);ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;x0={};ps=[];hz=K_=None
    q=lambda l:curva([(0,(0,0,0))]+l+[(1,(0,0,0))],f);bz=q([(.24,(0,-.05,-.10)),(.6,(0,-.02,-.04))]);lr=q([(.24,(-6,12,5)),(.6,(2,-3,0))]);ca=q([(.22,(-34,22,10)),(.55,(12,-6,-4))]);mb=q([(.22,(30,0,0)),(.55,(4,0,0))])
    for k in range(len(t)):p=dict(lombo=dict(t=tuple(bz[k]),r=tuple(lr[k])),corpo=dict(r=tuple(-lr[k]*.8)),cabeca=dict(r=tuple(ca[k])),mandibula=dict(r=tuple(mb[k])));parado(p,x0);ps.append(p)
    R['hit']=quadros(t,ps)
    # derrota: as juntas soltam e o monte de ossos desaba
    t=np.linspace(0,.95,30);f=t/.95;q=lambda *l:curva([(0,(0,0,0))]+list(l),f);d=dict(lombo=dict(t=q((.12,(0,.03,-.02)),(.40,(0,-.31,-.02)),(.50,(0,-.285,-.02)),(.60,(0,-.315,-.02)),(1,(0,-.315,-.02))),r=q((.14,(-6,0,0)),(.42,(4,10,18)),(1,(5,12,22)))),corpo=dict(r=q((.40,(-4,-14,-12)),(1,(-3,-16,-14)))),pesc=dict(r=q((.14,(-16,0,0)),(.44,(34,16,0)),(1,(38,20,0)))),
        cabeca=dict(r=q((.14,(-20,0,8)),(.46,(-10,24,48)),(.56,(-6,20,40)),(.68,(-10,26,52)),(1,(-10,26,52))),t=q((.38,(0,0,0)),(.50,(.05,-.03,.05)),(1,(.07,-.045,.07)))),mandibula=dict(r=q((.14,(30,0,0)),(.46,(8,0,0)),(.56,(24,0,0)),(1,(16,0,0)))))
    ps=[{n:{c:tuple(v[k]) for c,v in x.items()} for n,x in d.items()} for k in range(len(t))];x0={};AL={('E','b'):(.40,.040,.16),('D','b'):(-.30,.040,.40),('E','c'):(.36,.045,-.24),('D','c'):(-.26,.045,-.60)}
    for x,p in zip(f,ps):w=float(ss(.12,.46,x));pu=.10*np.sin(np.pi*np.clip((x-.10)/.36,0,1));pernas(p,{k:(casa(*k)*(1-w)+V(v)*w+V((0,pu,0)),(20 if k[1]=='b' else -14)*w) for k,v in AL.items()},x0)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));a=[-pele(mundo_ossos(p),sub)[:,1].min() for p in ps]
    for x,p,y in zip(f,ps,a):p['base']=dict(t=(0,max(y,-.004) if x<.45 else y,0))
    R['defeat']=quadros(t,ps);print('juntas fora do alvo (m)',round(max(ERR),4),'média',round(float(np.mean(ERR)),4),'derrota sobe',np.round(a,2)[::6]);return R
if __name__=='__main__':roda()
