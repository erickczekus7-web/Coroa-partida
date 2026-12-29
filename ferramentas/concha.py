# Estrombax (049): concha-guerreira. Volume (SDF) -> malha -> textura e relevo pintados -> GLB com esqueleto e golpes próprios.
# uso: python3 concha.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,un,mix
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .010;ALVO=int(A[3]) if len(A)>3 else 22000;T=int(A[4]) if len(A)>4 else 1024;f4='f4'
# ---- concha: eixo da ponta da espira (atrás, embaixo) ao canal (em cima, na frente). q=(v lado, u ao longo, w frente)
PH=np.radians(61);AX=V([0,np.sin(PH),np.cos(PH)]);FR=V([0,-np.cos(PH),np.sin(PH)]);KC=1.13;CC=V([-.050,.605,-.050]);MQ=np.stack([V([1,0,0]),AX,FR],1)
loc=lambda p:((p-CC.astype(f4))@MQ.astype(f4))/KC;mundo=lambda q:CC+V(q)@MQ.T*KC
VX,WX=-.085,-.085;UO,UA=-.150,-.560;QR=.70   # eixo da espiral, ombro, ápice, razão entre voltas
def perfil(q):
    v,u,w=q[...,0]-VX,q[...,1],q[...,2]-WX;r=np.hypot(v,w);a=np.arctan2(v,w)/(2*np.pi)   # a=0 na frente
    # corpo: ombro largo que afina até o canal, com leve cintura
    s=np.clip((u-UO)/.68,0,1);Rb=.268*(1-s)**.80*(1-.22*np.sin(np.pi*np.clip(s*1.15-.10,0,1)))+.026
    # espira: degraus em caracol
    h=np.clip((u-UA)/(UO-UA),1e-3,1);n=np.log(h)/np.log(QR)-a;k=n-np.floor(n);hh=1-k   # hh 0 na sutura de cima, 1 na de baixo
    deg=ss(0,.20,k)*(1-.30*k)*(1-ss(.84,1.,k))+.0;Rs=.268*h**.94*(.70+.34*deg)
    m=ss(UO-.055,UO+.02,u);R=Rs*(1-m)+Rb*m
    return r,a,u,R,h,k
def nos(a,u,h,k):  # nós do ombro e das voltas
    c=lambda n,f:np.clip(.5+.5*np.cos((a*n+f)*2*np.pi),0,1)**2.6
    e=c(9,.5)*np.exp(-((u-UO-.004)/.040)**2)*.052;return e+c(11,.2)*np.exp(-((k-.24)/.13)**2)*.020*h*(1-ss(UO-.09,UO-.03,u))
def casco(p,q):
    r,a,u,R,h,k=perfil(q);d=(r-R-nos(a,u,h,k))*.80;d=np.maximum(d,(UA-.004-u));d=np.maximum(d,u-.53)
    return d
UL=np.linspace(-.200,.420,15)
def borda(u):t=np.clip((u+.215)/.66,0,1);return .06+.305*np.clip(np.sin(np.pi*t**.80),0,1)**.62*(1-.18*t)   # até onde a aba abre
def fundo(v):t=np.clip((v-.02)/.33,0,1);return -.115+.175*t**1.7   # a aba vira para a frente na beirada
BORDA=[(borda(u),u,fundo(borda(u))) for u in UL]
def aba(q):
    v,u,w=q[...,0],q[...,1],q[...,2];vb=borda(u);d=np.abs(w-fundo(v))*.86-.0155;d=np.maximum(d,(v-vb)*.62);d=np.maximum(d,np.maximum(-.24-u,u-.445));d=np.maximum(d,-.10-v);b=9.
    for a_,b_ in zip(BORDA[:-1],BORDA[1:]):b=np.minimum(b,caps(q,a_,b_,.0235))
    return un(d,b,.03)
# dedos: raiz na beirada, curvam para fora e depois para o lado e para trás (coordenadas da concha)
DED=[]
for i,(u,cm,su) in enumerate(((-.165,.185,-.72),(-.060,.235,-.38),(.050,.262,-.04),(.160,.262,.30),(.262,.240,.66),(.352,.205,1.00))):
    b0=V((borda(u)-.012,u,fundo(borda(u))));o=V((np.cos(su*.95),np.sin(su*.95),0));pt=[b0]
    for t in(.33,.66,1.):pt.append(b0+o*cm*t+V((0,.085*t*t*cm/.2,0))+V((0,0,1))*(.060*np.sin(t*2.2)-.055*t*t))
    DED.append((pt,i))
_x=V((-.225,-.500,-.03));DED.append(([V((-.17,-.30,-.02)),V((-.245,-.345,-.015)),V((-.300,-.415,.0)),V((-.315,-.495,.03))],6))
def dedo(q,pt,r):
    n=len(pt)-1;d=9.;c=[]
    for k in range(9):
        t=k/8*n;i=min(int(t),n-1);f=t-i;p0=pt[max(i-1,0)];p1=pt[i];p2=pt[i+1];p3=pt[min(i+2,n)];c.append(.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3))
    for k in range(8):t0,t1=k/8,(k+1)/8;d=np.minimum(d,caps(q,c[k],c[k+1],r*(1-t0)**.62+.0045,r*(1-t1)**.62+.0045))
    return d
def dedos(q):
    d=9.
    for pt,i in DED:d=np.minimum(d,dedo(q,pt,(.037,.041,.043,.042,.039,.036,.031)[i]))
    return d
def canal(q):  # bico do canal, em crista virada para trás e para cima
    return caps(q,(-.075,.40,-.06),(-.035,.545,-.045),.040,.024)
def fenda(q):return eli(q,(.075,.055,.020),(.088,.300,.120))
def cracas(q):  # cracas no dorso: cones baixos com gomos e boca estreita
    d=9.
    for(v,u,w,r) in CRA:
        n=nz(V((v-VX,.10,w-WX)));e1=nz(np.cross(n,V((0,1.,0))));e2=np.cross(n,e1);o=q-V((v,u,w),f4);h=o@n.astype(f4);x,y=o@e1.astype(f4),o@e2.astype(f4);a=np.arctan2(y,x);k=np.hypot(x,y)-r*(1.12-.62*np.clip(h/(r*.95),0,1))*(1+.09*np.cos(a*6+r*900));b=np.maximum(k*.75,np.maximum(h-r*.92,-h-.012));b=-un(-b,np.hypot(x/.62,y)-r*.34+np.maximum(r*.35-h,0),.002);d=np.minimum(d,b)
    return d
def buraco(q):
    d=np.full(len(q),9.)
    for(v,u,w,r) in CRA:n=nz(V((v-VX,.10,w-WX)));o=q-V((v,u,w));h=o@n;d=np.minimum(d,L(o-h[:,None]*n)-r*.40+9*(h<r*.45))
    return d
CRA=[]
for a_,u_,r_ in((.42,-.02,.030),(.455,.028,.021),(.395,.040,.018),(.435,.075,.014),(-.36,-.08,.024),(-.335,-.035,.016),(-.40,.12,.019),(-.42,.155,.013),(.36,-.11,.017)):
    qq=V([[np.sin(a_*2*np.pi)*.3+VX,u_,np.cos(a_*2*np.pi)*.3+WX]]);_,_,_,R_,_,_=perfil(qq);CRA.append((VX+np.sin(a_*2*np.pi)*R_[0],u_,WX+np.cos(a_*2*np.pi)*R_[0],r_))
# ---- corpo
CB=V((.014,.560,.270))   # cabeça
OLH=[]   # (raiz, meio, olho, raio)
for s in(1,-1):OLH.append((CB+V((s*.050,.035,.005)),CB+V((s*.118,.120,-.008)),CB+V((s*.158,.215,.055)),.074))
TR=[CB+V((0,-.012,.050)),CB+V((.0,-.010,.130)),CB+V((0,-.040,.200)),CB+V((0,-.092,.232))]
BR=[V((-.050,.265,.050)),V((-.205,.300,.140)),V((-.290,.205,.275)),V((-.285,.215,.365))]
GA=[V((-.295,.205,.345)),V((-.310,.230,.470)),V((-.295,.325,.585)),V((-.245,.465,.630)),V((-.165,.600,.600))]
def cr(pt,n):
    r=[];m=len(pt)-1
    for k in range(n+1):t=k/n*m;i=min(int(t),m-1);f=t-i;a,b,c,d=pt[max(i-1,0)],pt[i],pt[i+1],pt[min(i+2,m)];r.append(.5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    return r
def tubo(p,pt,rs,n):
    c=cr(pt,n);r=np.interp(np.linspace(0,1,n+1),np.linspace(0,1,len(rs)),rs);d=9.
    for k in range(n):d=np.minimum(d,caps(p,c[k],c[k+1],r[k],r[k+1]))
    return d
def ao_longo(P,pt,n=24):  # parâmetro 0..1 e distância à linha
    c=V(cr(pt,n));b=np.full(len(P),9.);t=np.zeros(len(P))
    for k in range(n):
        e=c[k+1]-c[k];f=np.clip((P-c[k])@e/(e@e),0,1);d=np.linalg.norm(P-c[k]-f[:,None]*e,axis=1);m=d<b;b=np.where(m,d,b);t=np.where(m,(k+f)/n,t)
    return t,b
def corpo(p):
    d=caps(p,(.012,.440,-.020),CB-V((0,.030,.050)),.118,.100);d=un(d,eli(p,CB,(.098,.080,.096)),.05)
    d=un(d,caps(p,(.0,.340,.0),(.0,.130,.090),.112,.130),.07);b=tubo(p,BR,(.098,.090,.072,.060),12);d=un(d,b,.05)
    pe=eli(p,(.018,.052,.150),(.180,.070,.240));pe=np.maximum(pe,.004-p[...,1]);d=un(d,pe,.08)
    fr=eli(p,(.018,.032,.355),(.150,.032,.060));return np.maximum(un(d,fr,.03),.002-p[...,1])
def hastes(p):
    d=9.
    for a,m,o,r in OLH:
        e=o-V((0,.030,.022));d=np.minimum(d,tubo(p,[a,m,e],(.045,.031,.042),9));s=np.sign(o[0]-CB[0]);d=np.minimum(d,tubo(p,[m+V((s*.012,.03,.0)),m+V((s*.075,.050,.012)),m+V((s*.115,.020,.050))],(.014,.010,.005),6))
    return d
def palpebra(p):
    d=9.
    for a,m,o,r in OLH:
        s=np.sign(o[0]-CB[0]);q=p-o.astype(f4);c=L(q)-(r+.0100);nn=nz(V((s*.60,-.56,.72)));e=(q@nn.astype(f4))-.0     # some a parte da frente e de baixo
        c=np.maximum(c,e-.012);d=np.minimum(d,c)
    return d
def olhos(p):return np.minimum(L(p-OLH[0][2].astype(f4))-OLH[0][3],L(p-OLH[1][2].astype(f4))-OLH[1][3])
def tromba(p):
    d=tubo(p,TR,(.062,.050,.043,.050),12);t=TR[3];e=nz(t-TR[2]);return -un(-d,-(-eli(p,t+e*.050,(.031,.031,.031))),.008)
def garra(p):  # opérculo: foice chata com serrilha por dentro
    c=cr(GA,16);d=9.;n=len(c)-1
    for k in range(n):
        t=(k+.5)/n;a,b=c[k],c[k+1];e=nz(b-a);lado=nz(np.cross(e,V((1,.0,.15))));larg=nz(np.cross(lado,e));q=p-((a+b)/2).astype(f4);l_=np.abs(q@e.astype(f4))-(np.linalg.norm(b-a)/2+.003);w=.066*(1-t**1.7)*(.72+.5*np.sin(np.pi*min(1,t*1.6+.1)))+.0045
        x=q@lado.astype(f4);y=q@larg.astype(f4);gx=np.abs(x)/w;esp=.0165*(1-t*.55)*np.sqrt(np.clip(1-np.minimum(gx,1)**2,0,1))+.0022
        d=np.minimum(d,np.maximum(np.maximum(l_,np.abs(x)-w-.0055*(np.sin(k*2.1)>0)*(x>0)),np.abs(y)-esp))
    return d
def manto(q):  # franja do manto na boca da concha, em babados
    v,u,w=q[...,0]-.055,q[...,1]+.055,q[...,2];x,y=v/.118,u/.185;ro=np.hypot(x,y);a=np.arctan2(y,x);on=np.sin(a*13+1.3*np.sin(a*3))*ss(.72,1.12,ro);m=.098+.020*on+.050*(ro-1);return np.maximum(np.maximum(np.abs(w-m)*.72-.0085,(ro-1.17-.05*np.sin(a*13+1.6))*.10),(.62-ro)*.10)
def pecas(p):
    q=loc(p);c=casco(p,q);f=fenda(q);a=un(aba(q),dedos(q),.022);s=un(un(c,canal(q),.04),a,.035);s=-un(-s,f,.02);
    yield 'concha',(s-relevo_c(q,s))*KC;yield 'craca',cracas(q)*KC
    yield 'corpo',corpo(p);yield 'haste',np.minimum(hastes(p),palpebra(p));yield 'olho',olhos(p);yield 'tromba',tromba(p);yield 'garra',garra(p);yield 'manto',manto(q)*KC
def relevo_c(q,s):
    m=np.abs(s)<.03;r=np.zeros(s.shape,f4)
    if m.any():Q=q[m];b=dorso(Q);r[m]=b*(.0045*(ru(Q,26.,3.,2)-.5)+.0030*(ru(Q*V((1,3.4,1),f4),30.,7.)-.5))
    return r
def dorso(q):  # 1 = lado de fora, fosco e gasto; 0 = lado de dentro, envernizado
    v,u,w=q[...,0],q[...,1],q[...,2];a=np.arctan2(v-VX,w-WX);n=.35*(ru(q,9.,2.,2)-.5)
    col=1-ss(-1.42+n,-1.22+n,a)*ss(1.9,1.5,a)*ss(-.300,-.262,u+.10*n)   # calo brilhante que cobre a frente da concha
    lim=fundo(v)+.004;ab=1-ss(-.012,.004,w-lim);k=ss(.015,.075,v);return np.clip(col*(1-k)+ab*k,0,1)
KJ={'corpo':.030}
def dist(p):
    n,d=zip(*pecas(p));r=d[0];r=np.minimum(r,d[1]);c=un(un(d[2],d[3],.022),d[5],.016);c=un(c,d[6],.006);c=un(c,d[7],.010);return np.minimum(np.minimum(r,c),d[4])
LO,HI=V([-.56,-.012,-.60]),V([.68,1.30,.72])
lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concha_pinta.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concha_anima.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concha_faz.py')).read())
