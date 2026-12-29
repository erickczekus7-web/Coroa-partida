# Ossavar (051): cavaleiro de osso com espadão de aura roxa, ombreira de espinhos e capa rasgada
# uso: python3 ossavar.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME='Ossavar'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'cranio.py')).read())
KH=.90;CH=V((0,.915,.055));RH=Rx(np.radians(7));cab=lambda p:((p-CH.astype(f4))@RH.astype(f4))/KH;daca=lambda q:CH+RH@V(q,float)*KH
OM_=V((.158,.735,-.012));QU_,JO_,TO_=V((.072,.462,-.005)),V((.172,.280,.075)),V((.205,.075,-.025))
# ---- espada: eixo S (para cima), largura B, espessura Z
S_=nz(V((-.28,.92,.26)));Z_=nz(V((0,0,1.))-S_*S_[2]);B_=np.cross(S_,Z_);G0=V((-.100,.500,.205));PD=G0+S_*.055;PE=G0+S_*.150;MS=np.stack([S_,B_,Z_],1).astype(f4)
esp=lambda p:(p-G0.astype(f4))@MS;doesp=lambda a,b,c:G0+S_*a+B_*b+Z_*c
CO_={'E':V((.080,.590,.185)),'D':V((-.265,.565,.055))};MA_={'E':PE,'D':PD};PU_={k:MA_[k]+nz(CO_[k]-MA_[k])*.040 for k in'ED'}
def meia(a):  # meia largura da lâmina, de um lado e do outro (o gume de baixo é mais curto na ponta)
    w=np.interp(a,[.20,.26,.34,.70,1.02,1.12,1.30],[.050,.082,.078,.086,.094,.074,.0]);v=np.interp(a,[.20,.26,.34,.70,.98,1.10,1.30],[.050,.080,.074,.082,.088,.040,-.002]);return w,v
def lamina(p):
    q=esp(p);a,b,c=q[...,0],q[...,1],q[...,2];w,v=meia(a);n=lambda s:.0085*(np.abs(((a*9.+s+.25*np.sin(a*31+s))%1)-.5)*2)**4+.0040*(ru(np.stack([a,b*0+s,c*0],-1),26.,1.,2)-.5)
    e=np.where(b>0,b-(w-n(0.)),-b-(v-n(.37)));x=np.clip(-e/.060,0,1);th=.0035+.0185*np.sqrt(x)-.0085*ss(.020,.010,np.abs(b+.012))*ss(.30,.36,a)*ss(1.10,.98,a)
    d=np.maximum(e*.75,(np.abs(c)-th)*.80);d=np.maximum(d,.205-a)
    for a_,s,h in((.33,1,.034),(.55,-1,.026),(.79,1,.028),(1.00,-1,.036),(.90,1,.020)):
        w_,v_=meia(V([a_]));m=(w_ if s>0 else v_)[0];d=un(d,caps(q,(a_,s*(m-.014),0),(a_+.034,s*(m+h),0),.0125,.0015),.010)
    return d
def punho(p):
    q=esp(p);a=q[...,0];an=np.arctan2(q[...,1],q[...,2]);return caps(q,(-.010,0,0),(.205,0,0),.0165+.0,.0165)-.0022*np.sin(an+a*2*np.pi/.022)
GU=[]   # guarda: chifres, costelas que abraçam a lâmina e pomo
for s in(1,-1):
    GU+=tubo_q([doesp(.215,s*.012,0),doesp(.200,s*.070,.0),doesp(.222,s*.118,0),doesp(.272,s*.140,0)],(.026,.021,.015,.0025),10)
    for k,a_ in enumerate((.250,.290,.330)):GU+=tubo_q([doesp(a_-.012,s*.004,.030),doesp(a_,s*.048,.030),doesp(a_+.022,s*(.090-.004*k),.010),doesp(a_+.030,s*(.092-.004*k),-.012)],(.0085,.0085,.0070,.0030),7)
GU+=[[*doesp(.195,0,0),*doesp(.345,0,.024),.026,.010],[*doesp(-.012,0,0),*doesp(-.030,0,0),.024,.020],[*doesp(-.030,0,0),*doesp(-.075,0,0),.013,.002]];GU=np.asarray(GU,f4)
KG=.29;CG=doesp(.212,0,.036);RG=np.stack([-B_,S_,Z_],1);
if np.linalg.det(RG)<0:RG[:,0]*=-1
cabg=lambda p:((p-CG.astype(f4))@RG.astype(f4))/KG   # caveirinha da guarda
KB=.30;CB=V((0,.462,.098));cabb=lambda p:(p-CB.astype(f4))/KB   # fivela do cinto
ESP=[(0,.470,-.020),(0,.530,-.038),(0,.610,-.060),(0,.690,-.066),(0,.765,-.048),(0,.840,-.005)]
OSS={}
def osso(n,a,b,r,k=1.55,duplo=1):
    a,b=V(a,float),V(b,float);e=nz(b-a);l=nz(np.cross(e,V((0,0,1.)) if abs(e[2])<.8 else V((0,1.,0))));m=(a+b)/2;L_=OSS.setdefault(n,[]);L_+=[[*a,*m,r*1.12,r*.86],[*m,*b,r*.86,r*1.12]]
    for q,s in((a,1),(b,-1)):
        for z in((1,-1) if duplo else (0,)):c=q+l*z*r*.72;L_.append([*c,*(c+e*s*r*.5),r*k*.86,r*k*.70])
VER=[];c_=cr([V(x,float) for x in ESP],16)
for i in range(1,16):
    e=nz(c_[i+1]-c_[i-1]);tr=-nz(np.cross(V((1.,0,0)),e));tr=tr if tr[2]<0 else -tr;r=.0185;p=c_[i];b='quadril' if i<4 else 'peito' if i<13 else 'cabeca';VER.append(p);OSS.setdefault(b,[]).extend([[*(p-e*.008),*(p+e*.008),r,r],[*p,*(p+tr*.036-e*.008),r*.55,r*.26],[*p,*(p+V((r*1.9,0,0))),r*.45,r*.30],[*p,*(p+V((-r*1.9,0,0))),r*.45,r*.30]])
for y,w in((.765,.082),(.733,.108),(.700,.122),(.667,.126),(.634,.120),(.602,.106)):
    z0=np.interp(y,[.60,.69,.765],[-.058,-.066,-.048])
    for s in(1,-1):
        pt=[(.012,y,z0),(w*.62,y+.010,z0-.004),(w,y-.022,z0+.062),(w*.90,y-.050,z0+.122),(w*.48,y-.060,z0+.150),(.012,y-.052,z0+.158)] if y>.61 else [(.012,y,z0),(w*.62,y+.006,z0-.004),(w,y-.022,z0+.055),(w*.92,y-.044,z0+.100)]
        OSS['peito']+=tubo_q([V(q)*V((s,1,1)) for q in pt],(.0092,.0105,.0108,.0100,.0092,.0085),12)
OSS['peito']+=tubo_q([(0,.745,.092),(0,.700,.100),(0,.640,.104),(0,.600,.098),(0,.575,.088)],(.0145,.0155,.0150,.0110,.004),7)
def dedos_pe(n,pu,s):
    B=OSS.setdefault(n,[])
    for k,(a,c) in enumerate(((-6,-.022),(8,-.008),(20,.005),(34,.017))):
        a_=np.radians(a);d=V((s*np.sin(a_),0,np.cos(a_)));k0=pu+V((s*c*.6,-.018,.014));k1=pu+d*.075+V((s*c,0,0));k1[1]=.038;k2=k1+d*.040;k2[1]=.034;k3=k2+d*.042;k3[1]=.0085
        for u,v,ra in((k0,k1,.0108),(k1,k2,.0100),(k2,k3,.0088)):e=nz(v-u);B+=[[*u,*v,ra,ra*.78],[*u,*(u+e*ra*.6),ra*1.4,ra*1.2]]
        B[-1]=[*k3,*(k3+d*.018),ra*.8,.0022]
    B+=[[*pu,*(pu+V((0,-.045,-.030))),.021,.0185],[*(pu+V((s*-.010,-.014,.012))),*(pu+V((s*.012,-.016,.014))),.016,.016]]
def punho_mao(n,k):  # mão fechada no cabo
    c=MA_[k];w=PU_[k];B=OSS.setdefault(n,[]);out=nz(w-c);out=nz(out-S_*(out@S_));la=np.cross(S_,out)
    for j,t in enumerate((-.027,-.009,.009,.027)):
        pts=[c+S_*t*.9+out*.046,c+S_*t+out*.030+la*.026,c+S_*t-out*.010+la*.034,c+S_*t-out*.032+la*.008,c+S_*t-out*.024-la*.020];B+=tubo_q(pts,(.0092,.0098,.0090,.0085,.0060),7)
    B+=tubo_q([c+out*.046-S_*.010,c+out*.034-la*.026,c+S_*.030-out*.004-la*.030,c+S_*.036-out*.024-la*.014],(.0105,.0100,.0090,.0065),6)+[[*w,*(c+out*.040),.017,.020]]
ARM={}   # placas de armadura (osso escuro): osso -> cápsulas
for s,n in((1,'E'),(-1,'D')):
    M_=V((s,1,1));om,qu,jo,to=[x*M_ for x in(OM_,QU_,JO_,TO_)];co,pu=CO_[n],PU_[n]
    OSS['peito']+=[[*om,*V((s*.050,.770,.055)),.0130,.0100],[*V((s*.050,.770,.055)),*V((s*.010,.748,.092)),.0100,.0105],[*V((s*.140,.735,-.045)),*V((s*.080,.760,-.075)),.017,.009],[*V((s*.140,.735,-.045)),*V((s*.090,.640,-.085)),.016,.007],[*V((s*.080,.760,-.075)),*V((s*.090,.640,-.085)),.008,.007]]
    osso('ba'+n,om,co,.0165);e=nz(pu-co);l=nz(np.cross(e,V((0,1.,.2))));osso('bb'+n,co+l*.0145,pu+l*.012,.0088,1.5,0);osso('bb'+n,co-l*.0145,pu-l*.012,.0092,1.55,0);punho_mao('bc'+n,n)
    osso('ca'+n,qu,jo,.0205);e=nz(to-jo);l=nz(np.cross(e,V((s,0,.4))));osso('cb'+n,jo+l*.012,to+l*.008,.0150,1.45,0);osso('cb'+n,jo-l*.022,to-l*.016,.0085,1.5,0);dedos_pe('cc'+n,to,s)
    OSS['quadril']+=tubo_q([(s*.020,.500,-.035),(s*.075,.535,-.030),(s*.108,.505,.010),(s*.082,.465,.015),(s*.040,.432,.020),(s*.050,.398,-.005),(s*.018,.402,.025),(0,.415,.030)],(.012,.013,.014,.024,.015,.014,.012,.012),14)
    # braçadeira e greva: aros de placa com aba; joelheira com espinho
    e=nz(pu-co);f_=[co+e*np.linalg.norm(pu-co)*t for t in(.22,.45,.68,.90)];a=ARM.setdefault('bb'+n,[]);a+=[[*f_[0],*f_[1],.031,.028],[*f_[1],*f_[2],.0305,.027],[*f_[2],*f_[3],.0295,.0275]]
    e=nz(to-jo);b0,b1=jo+e*.040,to-e*.020;fr=nz(V((s*.35,.25,1.)));a=ARM.setdefault('cb'+n,[]);a+=[[*(b0+fr*.008),*((b0+b1)/2+fr*.007),.036,.034],[*((b0+b1)/2+fr*.006),*(b1+fr*.004),.0345,.030]];a+=[[*(jo+fr*.018),*(jo+fr*.026+V((0,.012,0))),.034,.026],[*(jo+fr*.030),*(jo+fr*.082+V((s*.014,.040,0))),.0155,.002]]
    a=ARM.setdefault('ca'+n,[]);m=qu*.55+jo*.45;a+=[[*(m+fr*.012),*(jo*.75+qu*.25+fr*.013),.034,.030]]
# ombreiras: cúpulas em camadas e espinhos (a esquerda é enorme)
def ombreira(n,om,s,gr):
    a=ARM.setdefault('om'+n,[]);c=om+V((s*.012,.030,.0));a+=[[*(c+V((-s*.020,.012,.0))),*(c+V((s*.030,-.006,0))),.058*gr,.052*gr],[*(c+V((s*.030,-.034,0))),*(c+V((s*.050,-.058,0))),.046*gr,.034*gr]]
    for ex,ey,ez,l,r in(((.10,1.,.25,.150,.0185),(.55,.90,-.15,.170,.0190),(.95,.55,.20,.160,.0180),(1.,.12,-.10,.125,.0160),(.35,.75,.75,.095,.0140),(.75,.45,.70,.085,.0130),(.60,.70,-.75,.100,.0140)) if gr>.95 else ((.35,1.,.1,.075,.0140),(.95,.6,0.,.080,.0140),(.6,.5,.7,.050,.0110))):
        d=nz(V((s*ex,ey,ez)));b=c+d*.040*gr;a+=tubo_q([b,b+d*l*.5+V((0,l*.05,0)),b+d*l+V((0,l*.22,0))],(r*1.25,r*.8,.0018),6)
ombreira('E',OM_,1,1.);ombreira('D',OM_*V((-1,1,1)),-1,.80)
TUDO={n:np.asarray(c,f4) for n,c in OSS.items()};ORD=list(TUDO);ARMA={n:np.asarray(c,f4) for n,c in ARM.items()};ORDA=list(ARMA)
OSA={'omE':'peito','omD':'peito'}
def grupo(p,D,OR,k):
    d=None
    for n in OR:e=capsulas(p,D[n],k);d=e if d is None else np.minimum(d,e)
    return d
def capa_xyz(u,v):  # u 0..1 de um ombro ao outro, v 0..1 para baixo: pano esvoaçando para a direita dele e para trás
    x=(.150-.300*u);b=v**1.25;X=x*(1-.10*v)-b*(.26+.10*u)+.030*np.sin(u*9+v*5)*v;Y=.775-.030*np.abs(u-.5)*2-v*(.50-.12*u)+.022*np.sin(u*13+v*3)*v;Z=-.085-.020*np.sin(u*np.pi)-b*.14+.034*np.sin(u*15+v*4.2)*(.25+v);return np.stack([X,Y,Z],-1)
_u,_v=np.meshgrid(np.linspace(0,1,120),np.linspace(0,1,130));_cp=capa_xyz(_u.ravel(),_v.ravel());_uv=np.c_[_u.ravel(),_v.ravel()]
def rasgo(u):return .66+.30*np.abs(np.sin(u*17.3+1.1))**.7*(.55+.45*np.sin(u*5.1+.4))+.06*np.sin(u*61)
_f=(_uv[:,1]<rasgo(_uv[:,0]))
for a,b,r_ in((.30,.55,.035),(.62,.62,.030),(.48,.42,.022),(.80,.50,.026)):_f&=np.hypot((_uv[:,0]-a)*1.,(_uv[:,1]-b)*.7)>r_
def _saia():
    P=[]
    for s,(x0,x1,y1,z0) in enumerate(((-.052,.052,.255,.095),(-.050,.050,.270,-.075))):
        u,v=np.meshgrid(np.linspace(0,1,44),np.linspace(0,1,70));u,v=u.ravel(),v.ravel();c=(.72+.28*np.abs(np.sin(u*9.5+s*2)));k=v<c;u,v=u[k],v[k];sg=1 if s==0 else -1;P.append(np.c_[x0+(x1-x0)*u+(u-.5)*.030*v,.452-(.452-y1)*v,z0+sg*(.014*np.sin(u*np.pi)+.040*v+.010*np.sin(u*14+v*3)*v)])
    return np.concatenate(P)
PCAPA=_cp[_f];PSAIA=_saia();KC,KS=cKDTree(PCAPA),cKDTree(PSAIA)
def pano(p,K_,lo,hi,e=.0052):
    s=p.shape[:-1];q=p.reshape(-1,3);m=np.all((q>lo)&(q<hi),1);d=np.full(len(q),.05,f4)
    if m.any():d[m]=np.minimum(K_.query(q[m],distance_upper_bound=.06,workers=-1)[0],.06)-e
    return d.reshape(s)
B0,B1=PCAPA.min(0)-.05,PCAPA.max(0)+.05;S0,S1=PSAIA.min(0)-.05,PSAIA.max(0)+.05
def cinto(p):q=np.hypot(p[...,0]/1.18,p[...,2]-.012);return np.maximum(np.abs(q-.090)-.012,np.abs(p[...,1]-.462-.0*p[...,0])-.022)*.85
TEND=np.asarray(tubo_q([V(x)+V((0,0,.012)) for x in ESP],(.018,.017,.016,.017,.016,.012),12)+tubo_q([(0,.735,-.01),(.028,.690,.03),(-.022,.650,.02),(0,.590,.03),(0,.52,.0)],(.016,.022,.022,.018,.012),12)+tubo_q([(.0,.72,.03),(-.035,.67,.01),(.026,.62,.0)],(.012,.016,.010),8),f4)
def pecas(p):
    yield 'osso',grupo(p,TUDO,ORD,.006);yield 'cranio',so(p,CH,.19,lambda x:cranio(cab(x))*KH);yield 'mand',so(p,daca((0,-.12,.07)),.16,lambda x:mandibula(cab(x))*KH);yield 'dente',so(p,daca((0,-.13,.11)),.09,lambda x:dentes(cab(x))*KH);yield 'dente_b',so(p,daca((0,-.14,.10)),.09,lambda x:dentes(cab(x),1)*KH);yield 'olho',so(p,daca((0,-.03,.09)),.09,lambda x:globo(cab(x))*KH)
    d=grupo(p,ARMA,ORDA,.007);m=np.abs(d)<.012
    if m.any():d=d.copy();d[m]-=relevo_arma(p[m])
    yield 'arma',d;yield 'lamina',so(p,doesp(.75,0,0),.64,lamina);yield 'punho',so(p,doesp(.1,0,0),.16,punho)
    e=capsulas(p,GU,.008);e=np.minimum(e,so(p,CG,.060,lambda x:np.minimum(cranio(cabg(x)),dentes(cabg(x)))*KG));e=np.minimum(e,so(p,CB,.060,lambda x:np.minimum(cranio(cabb(x)),dentes(cabb(x)))*KB));yield 'guarda',e
    yield 'cinto',so(p,(0,.462,.01),.17,cinto);yield 'capa',pano(p,KC,B0,B1);yield 'saia',pano(p,KS,S0,S1,.0046);yield 'tendao',capsulas(p,TEND,.01)
def relevo_arma(p):  # filetes ao longo das placas
    return .0020*ss(.80,.97,np.abs(np.sin(p[...,1]*np.pi/.078+p[...,0]*9)))-.0004
def dist(p):
    d=dict(pecas(p));a=un(d['cranio'],d['dente'],.004);b=un(d['mand'],d['dente_b'],.004);r=un(d['lamina'],d['guarda'],.006)
    for x in(a,b,d['osso'],d['arma'],d['olho'],d['punho'],d['cinto'],d['capa'],d['saia'],d['tendao']):r=np.minimum(r,x)
    return r
_P=np.stack([doesp(1.31,0,0),doesp(-.08,0,0),B0+.04,B1-.04]);LO=np.minimum(_P.min(0)-.02,V([-.34,-.008,-.24]));HI=np.maximum(_P.max(0)+.02,V([.40,1.03,.31]));LO[1]=-.008;lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('osso','cranio','mand','dente','dente_b','olho','arma','lamina','punho','guarda','cinto');LUZ_=('olho',);PEDACO=60
def relevo(n,P):
    if n in('osso','cranio','mand'):return .0014*(ru(P,52.,1.,3)-.5)+.0009*(ru(P,170.,4.,2)-.5)-.0020*fendas(None,P)
    if n=='arma':return .0012*(ru(P,60.,1.,3)-.5)+.0010*(ru(P*V((1,.3,1)),90.,2.,2)-.5)-.0018*fendas(None,P*1.4)
    if n in('lamina','guarda'):q=esp(P);return .0022*(ru(np.c_[q[:,0]*.16,q[:,1],q[:,2]],110.,2.,3)-.5)+.0014*(ru(np.c_[q[:,0]*.3,q[:,1],q[:,2]],34.,5.,2)-.5)-.0022*fendas(None,P*1.2)
    if n in('capa','saia'):return .0011*np.sin(P[:,0]*620)*np.sin(P[:,1]*620)*.5+.0020*(ru(P*V((1,.35,1)),40.,2.,2)-.5)
    if n in('tendao','cinto'):return .0014*(ru(P,50.,2.,3)-.5)
    return np.zeros(len(P))
def pinta(n,P,N):
    m=len(P);r1=ru(P,15.,1.,3);r2=ru(P,95.,2.,2);r3=ru(P,38.,7.,2)
    if n in('osso','cranio','mand'):
        c=np.tile(hx('d8bd84'),(m,1));c=mix(c,'b0854c',.70*ss(.44,.70,r1));c=mix(c,'f0dfb2',.50*ss(.50,.75,ru(P,9.,22.,2)));c=mix(c,'7c5630',.45*ss(-.2,-.95,N[:,1]));c=mix(c,'46291a',.85*fendas(None,P))
        if n=='osso':b=np.min(np.stack([np.linalg.norm(P-v,axis=1) for v in VER],1),1);c=mix(c,'5e3c34',.45*ss(.034,.014,b));c=mix(c,'6b4a2c',.45*ss(.10,.02,P[:,1]))
        else:
            q=cab(P);a=np.c_[np.abs(q[:,0]),q[:,1:]];o=np.linalg.norm((a-V((.0475,-.0345,.108)))/V((.040,.032,.05)),axis=1);dz=ss(1.15,.70,o) if n=='cranio' else 0*o;c=mix(c,'1e0c22',.96*dz);c=mix(c,'8a3ae0',.45*ss(.85,.40,o)*(n=='cranio'));na=np.linalg.norm((a-V((.007,-.070,.140)))/V((.012,.022,.03)),axis=1);c=mix(c,'2c1812',.95*ss(1.05,.75,na)*(n=='cranio'));c=mix(c,'6e4628',.45*ss(-.095,-.118,q[:,1])*(n=='cranio')*ss(.05,.1,q[:,2]))
            su=np.abs(q[:,2]-.018-.010*np.sin(q[:,0]*160)-.006*np.sin(q[:,0]*380+1));c=mix(c,'5e3a20',.75*ss(.0030,.0012,su)*ss(.055,.080,q[:,1])*(n=='cranio'))
        return c*(.78+.26*r3+.14*r2)[:,None]
    if n in('dente','dente_b'):q=cab(P);u=(q[:,1]+.112)/-.022 if n=='dente' else (q[:,1]+.160)/.022;return mix(np.tile(hx('ead9ac'),(m,1)),'94683a',.75*ss(.45,-.1,u))*(.82+.25*r3)[:,None]
    if n=='olho':q=cab(P);a=np.c_[np.abs(q[:,0]),q[:,1:]];e=np.hypot(a[:,0]-.0455,a[:,1]+.0375);c=mix(np.tile(hx('7a20d8'),(m,1)),'c070ff',ss(.021,.011,e));return mix(c,'fff0ff',ss(.0125,.0055,e))
    if n=='arma':
        c=np.tile(hx('b08a52'),(m,1));c=mix(c,'7a5630',.75*ss(.42,.66,r1));f=np.abs(np.sin(P[:,1]*np.pi/.078+P[:,0]*9));c=mix(c,'e2c68c',.40*ss(.80,.97,f));c=mix(c,'3a2416',.45*ss(.12,.02,f));c=mix(c,'d9b878',.45*ss(.55,.75,r3));c=mix(c,'f4e4b8',.55*ss(.80,.95,P[:,1])*ss(.10,.2,np.abs(P[:,0])));c=mix(c,'2e1a12',.8*fendas(None,P*1.4));return c*(.74+.30*r3+.16*r2)[:,None]
    if n in('lamina','guarda'):
        q=esp(P);a,b=q[:,0],q[:,1];fi=ru(np.c_[a*.16,b,q[:,2]],110.,2.,3)
        if n=='guarda':
            c=np.tile(hx('c9a566'),(m,1));c=mix(c,'8a6236',.7*ss(.4,.65,r1));c=mix(c,'f2e0b0',.45*ss(.55,.8,r3));cv=(L(P-CG)<.050)|(L(P-CB)<.050)
            for ca in(cabg(P),cabb(P)):x=np.c_[np.abs(ca[:,0]),ca[:,1:]];o=np.linalg.norm((x-V((.0475,-.0345,.108)))/V((.042,.034,.05)),axis=1);c=mix(c,'1e0c22',.95*ss(1.2,.75,o));na=np.linalg.norm((x-V((.007,-.070,.140)))/V((.014,.024,.03)),axis=1);c=mix(c,'2c1812',.9*ss(1.05,.75,na))
            return c*(.74+.30*r3+.16*r2)[:,None]
        c=np.tile(hx('d9c08c'),(m,1));c=mix(c,'a57c48',.70*ss(.52,.30,fi));c=mix(c,'f4e6be',.55*ss(.58,.78,fi));w,v=meia(a);e=np.where(b>0,w-b,v+b);sm=ss(.020,.010,np.abs(b+.012))*ss(.30,.36,a)*ss(1.10,.98,a);c=mix(c,'3a2030',.80*sm);c=mix(c,'8a4ad8',.45*ss(.010,.003,np.abs(b+.012))*sm);c=mix(c,'fff2cc',.45*ss(.016,.004,e));c=mix(c,'a060f0',.55*ss(.010,.0,e));c=mix(c,'8a623a',.45*ss(.012,.002,np.abs(b-.030-.010*np.sin(a*14)))*ss(.35,.5,a)*ss(1.05,.9,a));c=mix(c,'3e2418',.85*fendas(None,P*1.2));return c*(.78+.28*r3+.10*r2)[:,None]
    if n=='punho':q=esp(P);s=np.sin(np.arctan2(q[:,1],q[:,2])+q[:,0]*2*np.pi/.022);return mix(np.tile(hx('3a2030'),(m,1)),'7a4a5a',.6*ss(.2,.9,s))*(.75+.4*r3)[:,None]
    if n=='cinto':c=np.tile(hx('4a2c1c'),(m,1));c=mix(c,'c99a48',.85*ss(.005,.002,np.abs(np.abs(P[:,1]-.462)-.017)));return c*(.75+.35*r3)[:,None]
    if n=='capa':
        _,i=KC.query(P,workers=-1);uv=_uv[_f][i];bo=rasgo(uv[:,0])-uv[:,1];c=np.tile(hx('3c1c56'),(m,1));c=mix(c,'5e2f7e',.70*ss(.4,.75,np.sin(uv[:,0]*30+uv[:,1]*8)*.5+.5));c=mix(c,'1c0c2c',.65*ss(.45,.95,uv[:,1]));c=mix(c,'9a5ac8',.40*ss(.045,.0,bo)*r3*1.6);c=mix(c,'c9a04e',.80*ss(.030,.018,np.abs(uv[:,1]-.03)));return c*(.70+.35*r3+.14*r2)[:,None]
    if n=='saia':c=np.tile(hx('42204e'),(m,1));c=mix(c,'20102a',.6*ss(.40,.27,P[:,1]));c=mix(c,'8c5a30',.7*(np.abs(P[:,0])>.048)*ss(.3,.36,P[:,1]));return c*(.70+.4*r3)[:,None]
    c=np.tile(hx('2e1838'),(m,1));c=mix(c,'6a3488',.6*ss(.5,.75,r1));return c*(.8+.3*r2)[:,None]
def rugo(n,X):return {'olho':.15,'dente':.30,'dente_b':.30,'tendao':.36,'arma':.42,'lamina':.46,'guarda':.46,'capa':.88,'saia':.88,'punho':.70,'cinto':.60}.get(n,.62)+.12*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):
    if n=='olho':return C*1.
    if n=='cranio':q=cab(X);a=np.c_[np.abs(q[:,0]),q[:,1:]];o=np.linalg.norm((a-V((.0475,-.0345,.105)))/V((.044,.036,.05)),axis=1);return hx('7a2ae0')*(.55*ss(1.15,.45,o))[:,None]
    if n=='lamina':q=esp(X);a,b=q[:,0],q[:,1];w,v=meia(a);e=np.where(b>0,w-b,v+b);return hx('7a34e8')*(.55*ss(.022,.0,e)+.45*ss(.012,.002,np.abs(b+.012))*ss(.30,.36,a)*ss(1.10,.98,a))[:,None]
    if n=='tendao':return hx('5a20a0')*(.35*ss(.5,.75,ru(X,15.,1.,3)))[:,None]
    return np.zeros((len(X),3))
O=dict(base=(None,(0,0,0)),quadril=('base',(0,.470,-.010)),peito=('quadril',(0,.590,-.050)),cabeca=('peito',(0,.800,-.022)),mandibula=('cabeca',daca((0,-.052,.010))))
for s,n in((1,'E'),(-1,'D')):
    M_=V((s,1,1));O['ba'+n]=('peito',OM_*M_);O['bb'+n]=('ba'+n,CO_[n]);O['bc'+n]=('bb'+n,PU_[n]);O['ca'+n]=('quadril',QU_*M_);O['cb'+n]=('ca'+n,JO_*M_);O['cc'+n]=('cb'+n,TO_*M_)
SI=nz(V((.44,.86,-.20)));MI=V((-.300,.640,.140));GIRO=-27.   # postura de guarda: mãos ao lado da cabeça, lâmina subindo por trás dela
O.update(espada=('bcD',tuple(PD)),capa0=('peito',(0,.770,-.085)),capa1=('capa0',tuple(capa_xyz(V(.5),V(.34)))),capa2=('capa1',tuple(capa_xyz(V(.5),V(.66)))),saia0=('quadril',(0,.450,.010)))
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n in('cranio','dente','olho'):W[:,I['cabeca']]=1
    elif n in('mand','dente_b'):W[:,I['mandibula']]=1
    elif n in('osso','arma'):
        D_,O_=(TUDO,ORD) if n=='osso' else (ARMA,ORDA);k=np.argmin(np.stack([capsulas(P.astype(f4),D_[x],.0001) for x in O_],1),1)
        for i,b in enumerate(O_):W[k==i,I[OSA.get(b,b)]]=1
        if n=='arma':  # a cúpula acompanha um pouco o braço
            for i,b in enumerate(O_):
                if b in OSA:m=k==i;W[m,I['peito']]=.6;W[m,I['ba'+b[-1]]]=.4
    elif n in('lamina','punho'):W[:,I['espada']]=1
    elif n=='guarda':m=(L(P-CB)<.075)&(capsulas(P.astype(f4),GU,.0001)>.004);W[m,I['quadril']]=1;W[~m,I['espada']]=1
    elif n=='cinto':W[:,I['quadril']]=1
    elif n=='capa':
        _,i=KC.query(P,workers=-1);v=_uv[_f][i][:,1];a=ss(.04,.26,v);b=ss(.28,.50,v);c=ss(.55,.80,v);W[:,I['peito']]=1-a;W[:,I['capa0']]=a*(1-b);W[:,I['capa1']]=a*b*(1-c);W[:,I['capa2']]=a*b*c
    elif n=='saia':k=ss(.445,.36,P[:,1]);W[:,I['quadril']]=1-k;W[:,I['saia0']]=k
    else:k=ss(.53,.60,P[:,1]);W[:,I['quadril']]=1-k;W[:,I['peito']]=k
    return W
def chamas():
    r=np.random.default_rng(5);F=[];ro=('6a22d0','d090ff')
    for s in(1,-1):
        for a in np.arange(.27,1.24,.062):
            a=a+r.uniform(-.015,.015);w,v=meia(V([a]));m=max((w if s>0 else v)[0],.004);l=r.uniform(.060,.125);z=r.uniform(-.012,.012);F.append(lingua([doesp(a,s*(m-.016),z),doesp(a+l*.45,s*(m+l*.16),z*1.6),doesp(a+l*.95,s*(m+l*.13),z*.6),doesp(a+l*1.55,s*(m+l*.36),z*2)],r.uniform(.013,.021),'espada',*ro,n=11,m=7,ach=1.))
    for l,b in((.10,.012),(.13,-.010),(.09,.0)):F.append(lingua([doesp(1.20,b,0),doesp(1.26,b*2.4,.006),doesp(1.30+l*.4,b*1.2,-.006),doesp(1.32+l,b*3,.0)],.017,'espada',*ro,n=11,m=7))
    for s in(1,-1):o=daca((s*.060,-.022,.098));F.append(lingua([o,o+V((s*.012,.022,-.008)),o+V((s*.014,.046,-.032)),o+V((s*.024,.070,-.066))],.0075,'cabeca',*ro))
    return junta_chamas(F)
def pernas(p,al,x0):
    for n,(alvo,inc) in al.items():
        s=1 if n=='E' else -1;b=TO_*V((s,1,1));pt=b+V((0,-.04,.05));x0[n]=ik(p,[('ca'+n,'xz'),('cb'+n,'x'),('cc'+n,'xz')],'cc'+n,pt,V(alvo)+Rx(np.radians(inc))@V((0,-.04,.05)),x0.get(n,[0]*5),[50,25,60,50,25],.20,(b+V((0,.03,-.05)),Rx(np.radians(inc))@V((0,-.07,.10)),1.6))
def bracos(p,mao,direc,x0,solta=0,nor=(.80,0,.60),pn=1.6):
    """mão direita em 'mao', espada para 'direc', chapa da lâmina virada para 'nor'; a esquerda segura o cabo (solta=1 deixa cair)"""
    s=nz(V(direc,float));nr=V(nor,float);nr=nz(nr-s*(nr@s));gi=lambda M,q:[*((leva(M,'espada',PD+Z_*.1)-leva(M,'espada',PD))*10-nr)*pn]
    x0['D']=ik(p,[('baD','xyz'),('bbD','xy'),('bcD','xyz')],'espada',PD+S_*.30,V(mao)+s*.30,x0.get('D',[0]*8),[70,60,60,80,40,60,60,60],.10,(PD,s,9.),extra=gi)
    M=mundo_ossos(p);al=leva(M,'espada',PE);d2=leva(M,'espada',PE+S_*.05)-al
    if solta:al=al*(1-solta)+V(SOLTO)*solta
    x0['E']=ik(p,[('baE','xyz'),('bbE','xy'),('bcE','xyz')],'bcE',PE,al,x0.get('E',[0]*8),[70,60,60,80,40,60,60,60],.10,(PE-S_*.05,d2,1.2*(1-solta)))
SOLTO=(.30,.05,.20)
casa=lambda n:TO_*V((1 if n=='E' else -1,1,1))
def capa(p,f,v=0.,n=1):  # v = vento de correr
    s=lambda h,k=1:np.sin(2*np.pi*(k*n*f+h));p['capa0']=dict(r=(6+16*v+3*s(0),3*s(.2),-2*s(.1)));p['capa1']=dict(r=(4+14*v+5*s(-.15),5*s(.05),3*s(.3)));p['capa2']=dict(r=(3+12*v+8*s(-.32),7*s(-.1),5*s(.15)));p['saia0']=dict(r=(3*s(.1)+5*v,0,2*s(.3)));return p
def CLIPES():
    R={};t=np.linspace(0,2.4,25);x0={};xl={};ps=[];s=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
    for f in t/2.4:
        p=capa(dict(quadril=dict(t=(0,-.008+.007*s(f,1),0),r=(0,1.5*s(f,1,.3),0)),peito=dict(r=(3+1.8*s(f,1,.1),GIRO+2*s(f,1,.35),0)),cabeca=dict(r=(3-2*s(f,1,.2),-GIRO*.9+5*s(f,1,.6),2*s(f,1,.4))),mandibula=dict(r=(2+3*max(0,s(f,2,.2)),0,0))),f);pernas(p,{n:(casa(n),0) for n in'ED'},x0);bracos(p,MI+V((0,.010*s(f,1,-.05),.004*s(f,1,.2))),SI+V((.03*s(f,1,.1),0,.03*s(f,1,.3))),xl);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def ciclo(N,S,duty,alto,corre):
        ps=[];x0={};xl={}
        for f in list(np.linspace(0,1,N)[:-1])*2:
            c=lambda n,h=0.:np.cos(2*np.pi*(n*f+h));y=(-.030+.016*c(2,.12)) if not corre else (-.035+.040*c(2,.02));p=dict(quadril=dict(t=(.012*c(1,.25),y,0),r=(4+10*corre,7*c(1,.0),3*c(1,.25))),peito=dict(r=(3+8*corre+2*c(2,.3),GIRO-9*c(1,.0),-3*c(1,.25))),cabeca=dict(r=(-4-12*corre-2*c(2,.4),-GIRO*.9+4*c(1,.0),0)),mandibula=dict(r=(3+5*corre,0,0)));capa(p,f,.35+.85*corre,2);al={}
            for k,n in enumerate('ED'):
                u=(f+.5*k)%1
                if u<duty:z=S*duty*(.5-u/duty);h=0;i=0
                else:w=(u-duty)/(1-duty);e=w*w*(3-2*w);z=S*duty*(e-.5);h=alto*np.sin(np.pi*w)**.9;i=(40+20*corre)*np.sin(np.pi*min(1,w*1.25))*(1-w)-12*np.sin(np.pi*w)*w
                al[n]=(casa(n)*V((.72 if corre else .82,1,1))+V((0,h,z)),i)
            pernas(p,al,x0);bracos(p,MI+V((.01,.010*c(2,.3)-.03*corre,.02+.018*c(1,.05)+.05*corre)),(SI+V((.05*c(1,.1),0,-.08-.40*corre))),xl);ps.append(p)
        ps=ps[N-1:];return ps+[ps[0]]
    R['walk']=quadros(np.linspace(0,.6,21),ciclo(21,.50,.60,.055,0),True);R['run']=quadros(np.linspace(0,.6,25),ciclo(25,1.16,.36,.120,1),True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f)
    q=dict(b=K_([(p_,(0,0,-.06)),(i_,(0,0,.16)),(.60,(0,0,.18))]),qt=K_([(p_,(-.02,.010,-.02)),(i_,(.0,-.085,.05)),(.60,(0,-.080,.05))]),qr=K_([(p_,(-6,-16,0)),(i_,(10,16,0)),(.60,(9,20,0))]),pr=K_([(p_,(-12,-34,0)),(i_,(20,18,0)),(.60,(18,26,0))],(3,GIRO,0)),cr=K_([(p_,(6,34,0)),(i_,(-12,-20,0)),(.60,(-10,-26,0))],(3,-GIRO*.9,0)),mb=K_([(p_,(10,0,0)),(i_,(20,0,0)),(.6,(4,0,0))]),
        m=curva([(0,MI),(p_,(-.17,.850,.060)),((p_+i_)/2,(-.08,.820,.250)),(i_,(-.02,.530,.300)),(.56,(.05,.450,.280)),(.74,(-.10,.520,.230)),(1,MI)],f),d=curva([(0,SI),(p_,(.10,.62,-.78)),((p_+i_)/2,(.05,.95,.32)),(i_,(.10,.02,1.)),(.56,(.42,-.16,.90)),(.74,(.55,.45,.60)),(1,SI)],f),nn=curva([(0,(.80,0,.60)),(p_,(1,0,.1)),(i_,(1,0,0)),(.6,(1,0,-.2)),(.8,(.95,0,.3)),(1,(.80,0,.60))],f));x0={};xl={};ps=[]
    for k in range(len(t)):
        p=capa(dict(base=dict(t=tuple(q['b'][k])),quadril=dict(t=tuple(q['qt'][k]),r=tuple(q['qr'][k])),peito=dict(r=tuple(q['pr'][k])),cabeca=dict(r=tuple(q['cr'][k])),mandibula=dict(r=tuple(q['mb'][k]))),f[k],.7);z=q['b'][k];w=float(ss(.05,i_,f[k])*ss(1.,.72,f[k]));pernas(p,{'E':(casa('E')+V((0,.05*np.sin(np.pi*w)*(w<1),.13*w))+z,0),'D':(casa('D')+V((0,0,-.10*w))+z,14*w)},x0);bracos(p,V(q['m'][k])+z,q['d'][k],xl,0,q['nn'][k]);ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);a=K_([(.24,(0,-.035,-.08)),(.6,(0,-.012,-.03))]);b=K_([(.24,(-14,GIRO+12,4)),(.6,(6,GIRO-4,0))],(3,GIRO,0));c=K_([(.22,(-24,14-GIRO,8)),(.55,(10,-5-GIRO*.9,0))],(3,-GIRO*.9,0));d=K_([(.22,(24,0,0)),(.55,(4,0,0))]);x0={};xl={};ps=[]
    for k in range(len(t)):p=capa(dict(quadril=dict(t=tuple(a[k])),peito=dict(r=tuple(b[k])),cabeca=dict(r=tuple(c[k])),mandibula=dict(r=tuple(d[k]))),f[k],.4);pernas(p,{n:(casa(n),0) for n in'ED'},x0);bracos(p,MI+a[k]*V((1,1.2,1.4)),SI+V((0,0,-.35))*float(ss(0,.24,f[k])*ss(1,.4,f[k])),xl);ps.append(p)
    R['hit']=quadros(t,ps)
    # derrota: cai de joelhos, larga a espada no chão e a cabeça rola
    t=np.linspace(0,.95,30);f=t/.95;q=lambda *l:curva([(0,(0,0,0))]+list(l),f);a=q((.12,(0,.015,-.04)),(.40,(0,-.265,-.03)),(.50,(0,-.250,-.03)),(.62,(0,-.275,-.03)),(1,(0,-.275,-.03)));b=curva([(0,(3,GIRO,0)),(.14,(-16,GIRO*.6,0)),(.42,(16,0,0)),(.68,(58,-8,0)),(1,(62,-8,0))],f);c=curva([(0,(3,-GIRO*.9,0)),(.14,(-22,-GIRO*.5,6)),(.44,(18,0,0)),(.70,(30,14,20)),(1,(34,16,24))],f);ct=q((.44,(0,0,0)),(.66,(.05,.02,.16)),(1,(.06,.02,.175)));d=q((.14,(26,0,0)),(.44,(6,0,0)),(.70,(24,0,0)),(1,(18,0,0)));e=curva([(0,MI),(.14,(-.28,.64,.14)),(.44,(-.26,.24,.20)),(.58,(-.27,.075,.22)),(1,(-.27,.070,.22))],f);g_=curva([(0,SI),(.14,(.45,.85,-.25)),(.44,(.25,.62,.75)),(.58,(.12,-.035,1.)),(1,(.12,-.035,1.))],f);x0={};xl={};ps=[]
    for k in range(len(t)):
        w=float(ss(.14,.42,f[k]));p=capa(dict(quadril=dict(t=tuple(a[k]),r=(-6*w,0,0)),peito=dict(r=tuple(b[k])),cabeca=dict(r=tuple(c[k]),t=tuple(ct[k])),mandibula=dict(r=tuple(d[k]))),f[k]*.5,-.2);pernas(p,{n:(casa(n)*(1-w)+V(((.20 if n=='E' else -.20),.070,-.30))*w,62*w) for n in'ED'},x0);bracos(p,e[k],g_[k],xl,float(ss(.40,.70,f[k])),(.80*float(1-ss(.1,.5,f[k])),float(ss(.1,.5,f[k])),.60*float(1-ss(.1,.5,f[k]))));ps.append(p)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));a=[-pele(mundo_ossos(p),sub)[:,1].min() for p in ps]
    for x,p,y in zip(f,ps,a):p['base']=dict(t=(0,max(y,0) if x<.45 else y,0))
    R['defeat']=quadros(t,ps);E_=np.array(ERR);print('juntas fora do alvo (m)',round(E_.max(),4),'média',round(float(E_.mean()),4),'derrota sobe',np.round(a,2)[::6]);return R
if __name__=='__main__':roda()
