# Aves de pergaminho: Plumim (054), Garvalia (055) e Vellumara (056). Penas são folhas de papel antigo que curvam e enrolam.
# uso: python3 aves.py saida.glb plumim|garvalia|vellumara voxel triângulos textura      (só 2 argumentos: refaz os movimentos)
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=[sys.argv[0],sys.argv[1]]+sys.argv[3:];ESP=sys.argv[2];OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME=ESP.capitalize()
PLU,GAR,VEL=[ESP==x for x in('plumim','garvalia','vellumara')]
exec(open(os.path.join(_d,'motor.py')).read())
KS=14;E0=max(.0042,H*.72)
@njit(parallel=True,fastmath=True)
def _fitas(P,PT,LD,WD,E,CB,BC,lim):
    n=len(P);D=np.empty(n,np.float32);I=np.empty(n,np.int32);TT=np.empty(n,np.float32);SS=np.empty(n,np.float32);K=PT.shape[1]-1
    for i in prange(n):
        x,y,z=P[i,0],P[i,1],P[i,2];bd=9.;bi=0;bt=0.;bs=0.
        for f in range(len(PT)):
            c=((x-BC[f,0])**2+(y-BC[f,1])**2+(z-BC[f,2])**2)**.5-BC[f,3]
            if c>=min(bd,9.):continue
            if c>lim:
                if c<bd:bd=c;bi=f;bt=.5;bs=0.
                continue
            m=9.;md=9.;mt=0.;ms=0.
            for k in range(K):
                ax,ay,az=PT[f,k,0],PT[f,k,1],PT[f,k,2];ex,ey,ez=PT[f,k+1,0]-ax,PT[f,k+1,1]-ay,PT[f,k+1,2]-az;le=(ex*ex+ey*ey+ez*ez)**.5+1e-9;ex/=le;ey/=le;ez/=le;lx,ly,lz=LD[f,k,0],LD[f,k,1],LD[f,k,2];nx,ny,nz_=ey*lz-ez*ly,ez*lx-ex*lz,ex*ly-ey*lx
                qx,qy,qz=x-ax,y-ay,z-az;u=(qx*ex+qy*ey+qz*ez)/le;s=qx*lx+qy*ly+qz*lz;h=qx*nx+qy*ny+qz*nz_+CB[f]*s*s;v=0. if u<0 else 1. if u>1 else u;o=(u-v)*le;ip=(h*h+o*o)**.5;w=WD[f,k]+(WD[f,k+1]-WD[f,k])*v;a=abs(s)-w;t=(k+v)/K;r=s/max(w,.003);r2=min(r*r,1.);e=E[f]*(1.15-.35*t)*(1.-.35*r2)+.0022*np.exp(-(s/.0045)**2)*(1.-t);j=max(ip-e,a*.8);q=ip+max(a,0.)
                if q<m:m=q;md=j;mt=t;ms=r
            if md<bd:bd=md;bi=f;bt=mt;bs=ms
        D[i]=bd;I[i]=bi;TT[i]=bt;SS[i]=bs
    return D,I,TT,SS
FI=[]
def fita(pt,w,lado,ossos,cor=0,esp=1.,camb=0.,perf=(.30,.72,.95,1.,.98,.88,.66,.10),n=KS,rasg=.07):
    """pt: caminho; w: meia largura; lado: direção da largura; ossos: [(osso, até t)]"""
    c=V(cr([V(p,float) for p in pt],n));t=np.linspace(0,1,n+1);k=len(FI);wd=np.interp(t,np.linspace(0,1,len(perf)),perf)*w*(1+rasg*np.sin(t*37+k*2.1)*np.sin(t*13+k));e=c[1:]-c[:-1];e/=np.linalg.norm(e,axis=1,keepdims=True);l=V(lado,float);l=l-(e@l)[:,None]*e;l/=np.linalg.norm(l,axis=1,keepdims=True);m=(c.min(0)+c.max(0))/2
    FI.append(dict(c=c,l=l,w=wd,e=E0*esp,cb=camb,bc=[*m,np.linalg.norm(c-m,axis=1).max()+w*1.1+.012],o=ossos if isinstance(ossos,list) else [(ossos,1.)],cor=cor,W=w,L=np.linalg.norm(c[1:]-c[:-1],axis=1).sum()))
RO=[]   # rolos: (ponta a, ponta b, raio, osso)
def rolo(a,b,r,o):RO.append((V(a,float),V(b,float),r,o))
def rolos(p):
    d=np.full(p.shape[:-1],9.,f4)
    for a,b,r,o in RO:e=nz(b-a);q=p-((a+b)/2).astype(f4);x=q@e.astype(f4);ra=np.sqrt(np.maximum((q*q).sum(-1)-x*x,0));m=np.linalg.norm(b-a)/2;d=np.minimum(d,np.maximum(ra-r*(1+.05*np.sin(x*140)),np.abs(x)-m+.35*np.maximum(r*.55-ra,0)))
    return d
esq=lambda q,s:V(q,float)*V((s,1,1))
def caracol(p0,dir_,cima,R,volta=1.5,n=9,enc=.80):  # pontos de uma ponta que se enrola: começa em p0 seguindo dir_, gira para 'cima'
    d=nz(V(dir_,float));u=nz(V(cima,float)-d*(V(cima,float)@d));p=V(p0,float);P=[];a=0;r=R
    for k in range(n):da=2*np.pi*volta/n;st=r*da;m=a+da/2;p=p+(d*np.cos(m)+u*np.sin(m))*st;a+=da;r*=enc;P.append(p.copy())
    return P
# ================= medidas de cada espécie =================
S2=((1,'E'),(-1,'D'))
if PLU:
    ESPI=[(0,.555,.205,.030),(0,.585,.165,.085),(0,.560,.095,.132),(0,.470,.055,.118),(0,.385,.045,.118),(0,.310,.020,.146),(0,.275,-.050,.150),(0,.262,-.120,.112),(0,.265,-.185,.055)]
    CAB=V((0,.548,.100));BO=V((0,.520,.215));OV,OR_=V((.0800,.562,.1935)),.0400;PQ,PJ,PT_=V((.062,.225,-.005)),V((.070,.140,-.045)),V((.074,.022,.010));RP=.0125;OC=dict(corpo=(0,.290,-.03),pesc1=(0,.395,.040),pesc2=(0,.440,.050),cab=(0,.480,.060),asa=(.115,.370,.030),asb=(.150,.335,-.060),rabo0=(0,.265,-.170),rabo1=(0,.215,-.320))
elif GAR:
    ESPI=[(0,.795,.300,.030),(0,.808,.262,.055),(0,.787,.212,.053),(0,.718,.182,.035),(0,.645,.212,.034),(0,.572,.212,.048),(0,.505,.140,.092),(0,.460,.030,.130),(0,.445,-.090,.134),(0,.455,-.200,.098),(0,.470,-.285,.045)]
    CAB=V((0,.795,.255));BO=V((0,.782,.305));OV,OR_=V((.0455,.800,.285)),.0165;PQ,PJ,PT_=V((.072,.385,-.050)),V((.092,.250,-.150)),V((.100,.026,.020));RP=.0135;OC=dict(corpo=(0,.455,-.050),pesc1=(0,.520,.150),pesc2=(0,.640,.215),cab=(0,.740,.195),asa=(.105,.545,.080),asb=(.150,.540,-.070),rabo0=(0,.470,-.260),rabo1=(0,.440,-.420))
else:
    ESPI=[(0,1.115,.165,.022),(0,1.128,.130,.041),(0,1.110,.085,.043),(0,1.045,.038,.029),(0,.968,.044,.028),(0,.890,.072,.041),(0,.800,.066,.073),(0,.700,.022,.084),(0,.610,-.040,.074),(0,.540,-.100,.050),(0,.495,-.145,.026)]
    CAB=V((0,1.118,.125));BO=V((0,1.106,.168));OV,OR_=V((.0350,1.126,.150)),.0135;PQ,PJ,PT_=V((.050,.565,-.040)),V((.066,.420,-.120)),V((.072,.235,-.060));RP=.0110;OC=dict(corpo=(0,.690,0.),pesc1=(0,.850,.065),pesc2=(0,.965,.050),cab=(0,1.060,.055),asa=(.070,.800,.020),asb=(.225,.905,-.030),rabo0=(0,.515,-.120),rabo1=(0,.330,-.230))
LF=V(cr([V(c,float) for c in ESPI],400));KL=cKDTree(LF[:,:3]);LQ=np.asarray([[*a[:3],*b[:3],a[3],b[3]] for a,b in zip(LF[:-8:8],LF[8::8])],f4);CL=np.r_[0,np.cumsum(np.linalg.norm(LF[1:,:3]-LF[:-1,:3],axis=1))]
def mechas(a,b):  # tufos em telhado irregular: altura, lado, ao longo, sorteio (do urso)
    m=np.zeros(a.shape);S=np.zeros(a.shape);T_=np.zeros(a.shape);I=np.zeros(a.shape)
    for dr in(0,1,2):
        r=np.floor(b)-dr;k=a+.5*(r%2);i=np.floor(k);h=np.sin(i*12.9898+r*78.233)*43758.5453;h=h-np.floor(h);x=(k-i-.5)*2;t=(b-r-.45*h)/2.1;w=1.12*np.clip(1-np.clip(t,0,1)**1.7,0,1)**.72;x=x+.18*np.sin(t*2.6+h*6);d=(t>=0)&(t<1)&(np.abs(x)<w);al=(.30+.70*np.clip(t,0,1)**.7)*np.sqrt(np.clip(1-(x/np.maximum(w,.05))**2,0,1));m=np.where(d,al,m);S=np.where(d,x,S);T_=np.where(d,t,T_);I=np.where(d,h,I)
    return m,S,T_,I
def plumas(q):  # coordenadas das peninhas: volta, ao longo da espinha (da cabeça para a cauda)
    d,i=KL.query(q,k=2,workers=-1);w=1/(d+1e-4)**2;fi=(i*w).sum(1)/w.sum(1);i0=np.clip(np.round(fi).astype(int),5,395);e=LF[i0+5,:3]-LF[i0-5,:3];e/=np.linalg.norm(e,axis=1,keepdims=True);v=q-LF[i0,:3];u=np.cross(e,[1.,0,0]);u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;a=np.arctan2(v[:,0],(v*u).sum(1));l=np.interp(fi,np.arange(401),CL);n1=ru(q,9.,2.)-.5;n2=ru(q,9.,7.)-.5;esc=.034 if PLU else .036
    return mechas(a*(4.5 if PLU else 3.4 if GAR else 2.6)+n1*1.3,l/esc+n2*1.3),l/CL[-1],a
face=lambda q:ss(.0,.06 if PLU else .03,.055+(.045 if PLU else 0)-np.linalg.norm((np.abs(q)*V((1,0,0))+q*V((0,1,1))-(OV+V((-.02,-.012,.012))))/V((1.,1.,1.)),axis=-1))
def corpo(p):
    d=capsulas(p,LQ,.02)
    if PLU:d=un(d,eli(np.abs(p)*V((1,0,0),f4)+p*V((0,1,1),f4),(.060,.505,.150),(.055,.045,.050)),.04)
    for s,_ in S2:d=un(d,caps(p,esq(PQ+V((0,.03,.01)),s),esq(PQ*.55+PJ*.45,s),.052 if PLU else .050 if GAR else .038,RP*1.5),.035)
    d=-un(-d,np.minimum(L(p-OV.astype(f4)),L(p-esq(OV,-1).astype(f4)))-OR_*1.02,.006) ;m=np.abs(d)<.03
    if m.any():
        q=p[m].astype(float);(h,_,_,_),l,a=plumas(q);am=(.0075 if PLU else .0085)*(1-.85*face(q))*ss(.0,.10,l)*np.interp(l,[0,.25,.5,1],[.55,.8,1.1,1.] if PLU else [.40,.40,1.05,1.]);d=d.copy();d[m]-=(h*am).astype(f4)
    return d
def olhos(p):return np.minimum(L(p-OV.astype(f4)),L(p-esq(OV,-1).astype(f4)))-OR_
def palp(p):
    d=np.full(p.shape[:-1],9.,f4)
    for s,_ in S2:
        q=p-esq(OV,s).astype(f4);c=np.abs(L(q)-OR_*1.05)-.0042;n=nz(V((s*.05,.92,.42)) if PLU else V((-s*.42,.80,.50)));e=2*OR_ if PLU else .20*OR_;d=np.minimum(d,np.maximum(c,e-q@n.astype(f4)))
    return d
BI=dict(plumim=([(0,.522,.190),(0,.516,.235),(0,.500,.275),(0,.474,.300)],(.036,.026,.015,.004),[(0,.500,.195),(0,.488,.238),(0,.474,.270)],(.022,.016,.004)),garvalia=([(0,.795,.290),(0,.762,.350),(0,.690,.430),(0,.600,.515)],(.026,.0165,.0105,.0028),[(0,.772,.292),(0,.738,.345),(0,.668,.428),(0,.596,.503)],(.017,.0115,.0075,.0022)),vellumara=([(0,1.116,.158),(0,1.090,.205),(0,1.035,.268),(0,.965,.335)],(.0195,.0130,.0085,.0022),[(0,1.098,.160),(0,1.072,.203),(0,1.018,.265),(0,.962,.325)],(.0125,.0090,.0060,.0018)))[ESP]
_mr=max(.0036,H*.70);BI=(BI[0],[max(x,_mr) for x in BI[1]],BI[2][:-1]+[tuple(V(BI[2][-2])*.30+V(BI[2][-1])*.70)],[max(x,_mr) for x in BI[3]])
BQ,BB=np.asarray(tubo_q(BI[0],BI[1],14),f4),np.asarray(tubo_q(BI[2],BI[3],14),f4)
def pata(s):
    j,t=esq(PJ,s),esq(PT_,s);q=esq(PQ,s);k=1.15 if PLU else 1.;r=RP;B=[[*(q*.6+j*.4),*j,r*1.45,r*1.05],[*(j-V((0,.004,0))),*(j+V((0,.004,0))),r*1.42,r*1.35],[*j,*(t+V((0,.012,-.004))),r*.92,r*.82],[*(t+V((0,.010,-.002))),*(t+V((0,.004,.004))),r*1.35,r*1.25]]
    for a,c in((-28,.095),(2,.110),(30,.095)):
        a=np.radians(a*s if 1 else a);d=V((np.sin(a),0,np.cos(a)));b=t+V((0,.006,0));m=b+d*c*.52*k+V((0,.004,0));f=b+d*c*k;f[1]=t[1]-.010;B+=[[*b,*m,r*.95,r*.78],[*m,*(m+d*.004),r*1.0,r*.95],[*m,*f,r*.78,r*.55],[*f,*(f+d*.030*k-V((0,.006,0))),r*.55,.0016]]
    d=V((-.12*s,0,-1.));b=t+V((0,.008,0));B+=[[*b,*(b+d*.048*k-V((0,.012,0))),r*.85,r*.6],[*(b+d*.048*k-V((0,.012,0))),*(b+d*.070*k-V((0,.018,0))),r*.55,.0016]];return np.asarray(B,f4)
PE=[pata(1),pata(-1)]
# ================= penas =================
rg=np.random.default_rng({'plumim':3,'garvalia':5,'vellumara':8}[ESP])
if PLU:
    for k,(x,y,z,dx,l) in enumerate(((0,.690,.110,.00,.085),(.022,.688,.095,.35,.075),(-.024,.686,.100,-.40,.072),(.010,.690,.070,.20,.080),(-.012,.688,.065,-.15,.090),(.040,.676,.075,.75,.062),(-.042,.674,.078,-.80,.058),(0,.680,.040,.05,.070))):b=V((x,y-.018,z));fita([b,b+V((dx*l*.3,l*.5,.012)),b+V((dx*l*.8,l*.95,-.004)),b+V((dx*l*1.35,l*.98,-.030))],.0125,(0,.3,1) if k%2 else (1,0,.3),[('cab',.35),('crista',1.)],1)
    for s,n in S2:
        for j in range(9):   # bochecha e nuca arrepiadas
            a=-.4+j*.33;b=V((s*(.118-.012*abs(j-4)/4),.505+.095*np.sin(a*.9),.085-.085*np.cos(a*.6+.6)+.02));fita([b,b+V((s*.022,-.010,-.026)),b+V((s*.030,-.016,-.056))],.014,(.2,1,.2),'cab',1,perf=(.6,1,.8,.05))
        A0,A1='asa'+n+'0','asa'+n+'1'
        for j,(z,c,yb,w) in enumerate(((.020,.165,.300,.034),(-.004,.180,.322,.036),(-.030,.185,.346,.036),(-.052,.170,.368,.034))):   # rêmiges
            b=V((s*(.132+.005*j),.318+.016*j,z+.03));fita([b,b+V((s*.030,-.022,-c*.42)),b+V((s*.026,-.030+.012*j,-c*.84)),b+V((s*.036,-.012+.018*j,-c*1.14)),b+V((s*.042,.012+.020*j,-c*1.28))],w*1.12,(.25*s,1,.05),[(A0,.25),(A1,1.)],0,camb=s*2.)
        for j,(z,y,c) in enumerate(((.052,.345,.090),(.030,.368,.095),(.005,.388,.095),(.040,.322,.085))):b=V((s*.140,y,z));fita([b,b+V((s*.034,-.010,-c*.5)),b+V((s*.030,-.022,-c))],.040,(.25*s,1,.1),A0,0,camb=s*3.,perf=(.45,.9,1,.92,.5))
        rolo((s*.092,.432,.062),(s*.118,.420,-.150),.0300,A0)
        fita([(s*.118,.392,.050),(s*.140,.400,-.045),(s*.140,.396,-.140)],.030,(.3*s,1,0),A0,0,perf=(.9,1,1,.9),camb=s*2.)
    cu=[(0,.262,-.150),(0,.222,-.230),(0,.190,-.320),(0,.205,-.400)]+caracol((0,.205,-.400),(0,.25,-1),(0,1,.2),.078,1.32,9,.80);fita(cu,.050,(1,0,0),[('corpo',.08),('rabo0',.40),('rabo1',1.)],0,1.3,perf=(.75,.95,1,.95,.85,.72,.55,.36),n=26,rasg=.03)
    for s,_ in S2:fita([(s*.040,.275,-.165),(s*.070,.262,-.235),(s*.085,.285,-.300),(s*.070,.325,-.310),(s*.060,.318,-.285)],.026,(1,.2*s,0),[('corpo',.2),('rabo0',1.)],0)
elif GAR:
    for k in range(20):   # cabeleira: cai sobre a testa e escorre para trás
        a=k/20*6.28;x=.030*np.cos(a)*(1 if k%2 else .6);fr=np.sin(a);b=V((x,.848-abs(x)*.25,.245+.028*fr));l=.135+.05*((k*7)%5)/4
        if fr>.15:sg=np.sign(x) or 1.;pt=[b,b+V((x*.9,.040,.040)),b+V((x*2.2+sg*.012,.034,.085)),b+V((x*2.6+sg*.030,-.010,.118)),b+V((x*2.6+sg*.046,-.030-l*.2,.120))]
        else:pt=[b,b+V((x*1.2,.050,-.020)),b+V((x*2.4,.058,-.085)),b+V((x*3.2,.020,-l*1.05)),b+V((x*3.4,.034,-l*1.32)),b+V((x*3.3,.058,-l*1.26))]
        fita(pt,.0185 if k%3 else .024,(1,.35*np.sign(x or 1),0) if abs(x)<.02 else (.5*np.sign(x),1,.1),[('cab',.30),('crista',1.)],1,perf=(.5,.85,1,.95,.8,.55,.30,.05))
    for s,n in S2:
        for j in range(8):b=V((s*(.030-.001*j),.748-.027*j,.162+.007*j+.010*(j>5)));fita([b,b+V((s*.010,-.030,-.012)),b+V((s*.016,-.062,-.016)),b+V((s*.022,-.082,-.026))],.0115,(.5,.2,.8*s),'pesc2',1,perf=(.6,1,.8,.05))
        for j in range(16):   # peitoral desfiado
            u=(j%8)/7;f2=j//8;l=.115+.055*np.sin(j*2.7+s)**2-.02*u;b=V((s*(.006+.086*u),.560-.038*f2-.010*np.sin(j*1.7),.268-.075*u**1.6-.016*f2));fita([b,b+V((s*.006,-l*.36,.016)),b+V((s*(.008+.010*np.sin(j)),-l*.75,.012)),b+V((s*(.012+.016*np.sin(j*1.3)),-l,-.008+.020*np.sin(j*2.1)))],.0115+.003*(j%3),(1,.1,-.9*s*u),[('pesc1',.4),('corpo',1.)],1 if j%3 else 0,perf=(.5,1,.95,.75,.45,.03),rasg=.03)
        A0,A1='asa'+n+'0','asa'+n+'1'
        for j in range(8):   # rêmiges longas, em degraus, apontando para trás
            u=j/7;b=V((s*(.128+.012*u),.445+.120*u,.040-.075*u));c=.340-.055*u;fita([b,b+V((s*.040,-.012+.02*u,-c*.35)),b+V((s*.042,-.030+.045*u,-c*.75)),b+V((s*.030,-.040+.080*u,-c*1.05)),b+V((s*.022,-.020+.100*u,-c*1.18))],.040,(.32*s,1,.12),[(A0,.22),(A1,1.)],2 if j<2 else 0,camb=s*1.6)
        for j in range(6):u=j/5;b=V((s*(.140+.006*u),.470+.100*u,.085-.030*u));fita([b,b+V((s*.036,-.004,-.090)),b+V((s*.036,-.012+.02*u,-.190))],.036,(.32*s,1,.1),A0,0,camb=s*2.4,perf=(.45,.9,1,.95,.55))
        for j in range(5):u=j/4;b=V((s*.138,.490+.075*u,.112-.012*u));fita([b,b+V((s*.030,.000,-.050)),b+V((s*.032,-.010,-.108))],.030,(.32*s,1,.1),A0,1,camb=s*3.,perf=(.5,1,1,.6))
        fita([(s*.122,.540,.115),(s*.152,.578,-.010),(s*.170,.612,-.150),(s*.166,.634,-.262)],.050,(.42*s,1,.12),[(A0,.35),(A1,1.)],0,1.2,perf=(.5,.9,1,1,1))
        rolo((s*.150,.690,-.270),(s*.186,.590,-.276),.0240,A1);rolo((s*.150,.618,-.330),(s*.196,.560,-.345),.0200,A1)
    for k,(x,y,c,r_,w) in enumerate(((0,.030,.20,.050,.026),(.040,.000,.22,.042,.024),(-.040,.004,.21,.044,.024),(.075,-.030,.17,.036,.020),(-.075,-.026,.18,.036,.020),(.018,-.045,.19,.034,.018),(-.020,.055,.15,.034,.018))):
        b=V((x*.45,.470+y*.4,-.250));p1=b+V((x*.9,y*.6-.010,-c*.5));p2=b+V((x*1.5,y*1.3-.018,-c));up=(0,1,.1) if k%3!=1 else (0,-1,.1);fita([b,p1,p2]+caracol(p2,p2-p1,up,r_,1.25,8,.80),w,(1,0,0),[('corpo',.10),('rabo0',.42),('rabo1',1.)],2 if k in(3,4) else 0,n=22,perf=(.5,.85,1,.95,.85,.70,.50,.25),rasg=.04)
else:
    for k in range(17):   # coroa de penas para trás e para cima, pontas azuis
        u=k/16;x=.022*np.sin(k*2.4);an=np.radians(100+75*u);l=.215-.07*abs(u-.35)+.02*np.sin(k*1.7);b=V((x*.8,1.158-.030*u,.135-.055*u));d=V((x*2.2/.022*.10,np.sin(an),np.cos(an)));fita([b,b+d*l*.45,b+d*l*.80+V((0,-.004,-.014)),b+d*l+V((x*.8,-.022*u,-.040))],.0125,(1,0,.2) if k%2 else (0,.3,1),[('cab',.30),('crista',1.)],3 if k%3 else 1,perf=(.4,.8,1,.9,.6,.04))
    for s,n in S2:
        for j in range(9):b=V((s*(.022+.004*np.sin(j)),1.062-.026*j,.014+.0035*j));fita([b,b+V((s*.010,-.034,-.014)),b+V((s*.018,-.074,-.022)),b+V((s*.026,-.100,-.036))],.0095,(.5,.2,.8*s),'pesc2',3 if j%3==0 else 1,perf=(.5,1,.8,.05))
        for j in range(12):u=(j%6)/5;f2=j//6;l=.120+.050*np.sin(j*2.7+s)**2;b=V((s*(.005+.056*u),.880-.040*f2,.112-.050*u**1.6-.014*f2));fita([b,b+V((s*.004,-l*.36,.010)),b+V((s*.008,-l*.75,.002)),b+V((s*(.012+.010*np.sin(j)),-l,-.016))],.0105,(1,.1,-.9*s*u),[('pesc1',.4),('corpo',1.)],3 if j%5==4 else 1,perf=(.5,1,.95,.75,.45,.03),rasg=.03)
        A0,A1,A2='asa'+n+'0','asa'+n+'1','asa'+n+'2';om,co,pu,po=[esq(q,s) for q in((.055,.800,.020),(.225,.905,-.030),(.385,1.075,-.045),(.560,1.345,-.070))]
        BR=V(cr([om,co,pu,po],40))
        def ram(u):i=u*40;k=min(int(i),39);return BR[k]*(1-(i-k))+BR[k+1]*(i-k)
        for j in range(17):   # rêmiges: das costas à ponta, abrindo em leque
            u=.06+.94*j/16;b=ram(u);g_=np.radians(np.interp(u,[0,.35,.65,1.],[-82,-68,-28,42]));l=np.interp(u,[0,.3,.6,.85,1.],[.24,.31,.36,.33,.24]);d=V((s*np.cos(g_),np.sin(g_),-.10));zz=V((0,0,-.012*(j%2)-.018));m='asa';o=[(A0,1.)] if u<.30 else [(A1,1.)] if u<.62 else [(A2,1.)]
            cu=V((0,-.030,-.020)) if u<.7 else V((s*.012,.012,-.012));pts=[b+zz,b+d*l*.35+zz,b+d*l*.72+zz+cu*.4,b+d*l+zz+cu];fita(pts,np.interp(u,[0,1],[.036,.031]),np.cross(d,V((0,0,1.))),o,3 if j%5==1 else 0,camb=0.8,perf=(.35,.75,.95,1.,.98,.86,.60,.08))
        for f,(n_,lk,wk,zf) in enumerate(((13,.60,.032,.004),(11,.36,.030,.018),(9,.20,.026,.030))):   # coberteiras
            for j in range(n_):u=.05+.90*j/(n_-1);b=ram(u);g_=np.radians(np.interp(u,[0,.35,.65,1.],[-80,-66,-28,40]));l=np.interp(u,[0,.3,.6,1.],[.25,.31,.34,.25])*lk;d=V((s*np.cos(g_),np.sin(g_),-.04));o=A0 if u<.30 else A1 if u<.62 else A2;fita([b+V((0,.006,zf-.012)),b+d*l*.5+V((0,0,zf)),b+d*l+V((0,0,zf-.014))],wk,np.cross(d,V((0,0,1.))),o,1 if f==2 else (3 if (j+f)%5==0 else 0),camb=1.5,perf=(.45,.9,1,.95,.55))
        for a,b_,r in((.02,.36,.024),(.34,.70,.022),(.68,1.,.019)):   # borda da asa: pergaminho enrolado ao longo do osso
            p0,p1=ram(a),ram(b_);rolo(p0+V((0,.006,.012)),p1+V((0,.006,.012)),r,A0 if a<.1 else A1 if a<.5 else A2)
        for u,r,o in((.36,.034,A0),(.70,.036,A1),(1.,.040,A2),(.86,.027,A2)):p=ram(u);d=nz(V((s*.55,.75,0)));rolo(p+d*.012+V((0,0,-.030)),p+d*.012+V((0,0,.048)),r,o)
        p=ram(.30)+V((s*np.cos(-1.1),np.sin(-1.1),0))*.30;rolo(p+V((0,0,-.030)),p+V((0,0,.026)),.026,A1)
    for k in range(13):   # cauda: fitas longas que descem e se enrolam
        x=(k-6)/6;c=.46-.12*abs(x)+.05*np.sin(k*2.3);b=V((x*.028,.520+.012*np.cos(k),-.135));z=-.10-.16*np.cos(x*1.2)-.05*(k%2);p1=b+V((x*.10,-c*.28,z*.55));p2=b+V((x*.22,-c*.66,z*1.05));p3=b+V((x*.34,-c*.98,z*1.15+.03*np.sin(k*1.3)));q=nz(p3-p2);up=(np.sign(x+.01)*.8,.55,-.4 if k%2 else .5);r_=.034+.014*((k*5)%3)/2;fita([b,p1,p2,p3]+caracol(p3,q,up,r_,.95,7,.82),.027 if k%2 else .021,(1,0,.25*x),[('corpo',.05),('rabo0',.36),('rabo1',.70),('rabo2',1.)],3 if k%3==1 else 0,n=24,perf=(.35,.65,.85,1,1,.95,.80,.35),rasg=.10,camb=.6)
PT,LD,WD=np.asarray([V(cr(f['c'],0)) if 0 else f['c'][np.linspace(0,len(f['c'])-1,27).astype(int)] if 0 else f['c'] for f in FI],dtype=object),0,0
NK=max(len(f['c']) for f in FI)-1
def _enche():
    a=np.zeros((len(FI),NK+1,3),f4);b=np.zeros((len(FI),NK,3),f4);w=np.zeros((len(FI),NK+1),f4)
    for i,f in enumerate(FI):
        n=len(f['c'])-1
        if n<NK:   # reamostra para o mesmo número de trechos
            t=np.linspace(0,n,NK+1);k=np.minimum(t.astype(int),n-1);u=(t-k)[:,None];c=f['c'][k]*(1-u)+f['c'][k+1]*u;ww=f['w'][k]*(1-u[:,0])+f['w'][k+1]*u[:,0];e=c[1:]-c[:-1];l=f['l'][np.minimum(((t[1:]+t[:-1])/2).astype(int),n-1)]
        else:c,ww,l=f['c'],f['w'],f['l']
        a[i]=c;b[i]=l;w[i]=ww
    return a,b,w,np.asarray([f['e'] for f in FI],f4),np.asarray([f['cb'] for f in FI],f4),np.asarray([f['bc'] for f in FI],f4)
FT=_enche()
def fitas(p,tudo=0,lim=.02):s=p.shape[:-1];r=_fitas(p.reshape(-1,3).astype(f4),*FT,lim);return r if tudo else r[0].reshape(s)
def pecas(p):
    yield 'pluma',corpo(p);yield 'pena',fitas(p);yield 'rolo',rolos(p);yield 'olho',olhos(p);yield 'palp',palp(p);yield 'bico',capsulas(p,BQ,.004);yield 'bicob',capsulas(p,BB,.004);yield 'perna',np.minimum(capsulas(p,PE[0],.006),capsulas(p,PE[1],.006))
def dist(p):
    n,d=zip(*pecas(p));r=un(d[0],d[5],.006);r=un(r,d[6],.005);r=un(r,d[7],.010)
    for x in(d[1],d[2],d[3],d[4]):r=np.minimum(r,x)
    return r
_a,_b=FT[0].reshape(-1,3).min(0)-.05,FT[0].reshape(-1,3).max(0)+.05;LO=np.minimum(_a,V([-.20,-.006,-.30]));HI=np.maximum(_b,V([.20,.60,max(BI[0][-1][2]+.03,.20)]));LO[1]=max(LO[1],-.006) if not VEL else LO[1];lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('olho','rolo','palp','bico','bicob');LUZ_=('olho',);PEDACO=50
CR=[hx(c) for c in(('f8e2ac','fff0c8','e6ad5e','fbe8bc'))]
def letras(t,s,i,W,Lg):  # linhas de escrita apagada, atravessando a folha
    y=t*Lg/.0135;ln=np.floor(y);v=y-ln;x=s*W/.0052;pal=np.sin(np.floor(x*.35+ln*3.7+i*1.9)*12.9898+ln*78.2)*43758.5;pal=pal-np.floor(pal);tr=np.sin(x*2.1+ln*5+i)*.5+.5;m=(np.abs(v-.5)<.13+.16*tr)&(pal>.30)&(np.abs(s)<.70);return m*ss(.10,.2,t)*ss(.94,.80,t)
def relevo(n,P):
    if n=='pena':d,i,t,s=fitas(P,1);b=np.sin((t*np.array([f['L'] for f in FI])[i]-np.abs(s)*np.array([f['W'] for f in FI])[i]*.9)*2*np.pi/.0062);return .0008*b*ss(.05,.3,np.abs(s))+.0010*(ru(P,60.,2.,3)-.5)
    if n=='pluma':(h,s,t,i),l,a=plumas(P);return .0012*np.sin(s*14)*h+.0009*(ru(P,90.,2.,2)-.5)
    if n=='rolo':return .0014*(ru(P,45.,2.,3)-.5)
    if n=='perna':return .0011*np.abs(np.sin(P[:,1]*2*np.pi/.013+ru(P,20.,1.)*2))+.0006*(ru(P,150.,1.,2)-.5)
    if n in('bico','bicob'):return .0008*(ru(P*V((3,1,1)),60.,2.,2)-.5)
    return np.zeros(len(P))
def pinta(n,P,N):
    m=len(P);r1=ru(P,14.,1.,3);r2=ru(P,95.,2.,2);r3=ru(P,36.,7.,3);az=hx('9db9f2')
    if n=='pena':
        d,i,t,s=fitas(P,1);cor=np.array([f['cor'] for f in FI])[i];Lg=np.array([f['L'] for f in FI])[i];Wd=np.array([f['W'] for f in FI])[i];c=V(CR)[cor];v=np.sin(i*12.9898)*43758.5;v=v-np.floor(v);c=c*(.93+.12*v)[:,None]
        c=mix(c,'d2a468',.55*ss(.42,.70,r1));c=mix(c,'fdf3d6',.45*ss(.55,.8,r3));bo=np.maximum(ss(.70,1.02,np.abs(s)+.12*(r3-.5)),ss(.90,1.,t));c=mix(c,'b97a38',.72*bo);c=mix(c,'7e4a1e',.60*ss(.92,1.05,np.abs(s)+.10*(r2-.5))*(cor!=1));c=mix(c,'c08a4c',.50*ss(.22,.0,t));le=letras(t,s,i,Wd,Lg)*(cor==0)*(Wd>.022)*(i%3!=1);c=mix(c,'9a6432',(.30+.22*(r3-.5))*le);c=mix(c,'b8874a',.60*ss(.0035,.0012,np.abs(s)*Wd)*(1-t*.5));bb=np.sin((t*Lg-np.abs(s)*Wd*.9)*2*np.pi/.0062);c=c*(1+.055*bb)[:,None]
        if VEL:c=mix(c,az,.78*(cor==3)*ss(.15,.45,t)*(1-.75*ss(.72,1.,t))*(1-.5*bo));c=mix(c,az,.42*(cor==0)*ss(.50,.05,t)*ss(.75,.35,np.abs(s)));c=mix(c,'fff6dc',.35*(cor==3)*ss(.92,1.,t))
        return np.clip(c*(.92+.18*r3+.08*r2)[:,None],0,1)
    if n in('pluma','palp'):
        (h,s,t,i),l,a=plumas(P);c=np.tile(hx('ffe9b8'),(m,1));c=mix(c,'f0c27c',.45*ss(.45,.72,r1));c=mix(c,'fff6da',.65*ss(.30,.95,h)*ss(.3,.7,t));c=mix(c,'cf9348',.55*ss(.40,.02,h)*(1-face(P)*.8));c=c*(.95+.12*(i-.5))[:,None];c=mix(c,'c98d58' if PLU else 'cf9a58',.35*ss(-.1,-.9,N[:,1])*ss(.3,.6,l));c=mix(c,'fbeed0',.35*face(P))
        o=np.linalg.norm(np.abs(P)*V((1,0,0))+P*V((0,1,1))-OV,axis=1);c=mix(c,'6a3a1a',.80*ss(OR_*1.42,OR_*1.10,o)*(1 if not PLU else .75))
        if PLU:c=mix(c,'f0b088',.35*ss(.050,.015,np.linalg.norm(np.abs(P)*V((1,0,0))+P*V((0,1,1))-V((.098,.505,.150)),axis=1))*1.)
        if VEL:c=mix(c,az,.32*ss(.40,.02,h)*ss(.2,.5,l)*ss(1.,.8,l))
        if n=='palp':c=mix(c,'c08a50',.45)
        return np.clip(c*(.92+.18*r3+.08*r2)[:,None],0,1)
    if n=='rolo':
        c=np.zeros((m,3));dm=np.full(m,9.)
        for a,b,r,_ in RO:
            e=nz(b-a);q=P-(a+b)/2;x=q@e;ra=np.linalg.norm(q-x[:,None]*e,axis=1);h=np.linalg.norm(b-a)/2;d=np.maximum(ra-r,np.abs(x)-h);k=d<dm;dm=np.where(k,d,dm);u=nz(np.cross(e,V((.3,.9,.2))));w=np.cross(e,u);an=np.arctan2(q@w,q@u)/(2*np.pi);top=ss(h*.0+h-.010,h-.004,np.abs(x))*(ra<r*.97);sp=((ra/r*2.6-an*np.sign(x))%1);cc=mix(np.tile(hx('ecd6a4'),(m,1)),'c79554',.6*ss(.4,.7,r1));cc=mix(cc,'b8773a',.6*ss(h-.016,h-.004,np.abs(x)));cc=mix(cc,'a56a2c',.35*(np.abs(((an*1.)%1)-.5)<.012))
            le=letras(np.clip((x+h)/(2*h),0,1),((an*2)%1-.5)*2,7.,r*1.5,2*h);cc=mix(cc,'8a5a2c',.40*le*(1-top));ec=mix(np.tile(hx('d9a45c'),(m,1)),'4e2a10',ss(.30,.08,sp)+ss(.75,.98,sp)*.6);ec=mix(ec,'3a1c0a',ss(.24,.10,ra/r));cc=cc*(1-top[:,None])+ec*top[:,None];c=np.where(k[:,None],cc,c)
        return c*(.84+.22*r3)[:,None]
    if n=='olho':
        c=np.zeros((m,3))
        for s,_ in S2:
            k=(P[:,0]*s)>0;q=(P-esq(OV,s))/OR_;d=nz(V((s*.55,.02,.84)) if PLU else V((s*.80,-.05,.60)));g_=np.degrees(np.arccos(np.clip(q@d,-1,1)));e1=nz(np.cross(V([0,1.,0]),d));e2=np.cross(d,e1);X,Y=q@e1,q@e2
            if PLU:C=mix(np.tile(hx('0c0a1c'),(m,1)),'2c3f86',.75*ss(62,30,g_)*ss(.35,-.65,Y));C=mix(C,'7a4a24',.6*ss(66,82,g_));C=mix(C,'ffffff',ss(.26,.20,np.hypot(X+.26,Y-.34)));C=mix(C,'cfe0ff',.9*ss(.13,.09,np.hypot(X-.26,Y+.30)))
            else:C=mix(np.tile(hx('ff9a1e'),(m,1)),'ffd24a',ss(40,16,g_));C=mix(C,'b0440c',ss(38,58,g_));C=mix(C,'120804',ss(19,16.5,g_));C=mix(C,'2a1006',ss(60,72,g_));C=mix(C,'ffffff',ss(.20,.14,np.hypot(X+.26,Y-.32)))
            c[k]=C[k]
        return c
    if n in('bico','bicob'):
        t,_=ao_longo(P,BI[0] if n=='bico' else BI[2]);c=np.tile(hx('e2a24a'),(m,1));c=mix(c,'f4cf8a',.6*ss(.4,.7,r3));c=mix(c,'a8641e',.75*ss(.55,1.,t));c=mix(c,'8a4a16',.5*ss(-.2,-.9,N[:,1]));nr=np.linalg.norm((np.abs(P)*V((1,0,0))+P*V((0,1,1))-(V(BI[0][0])*.45+V(BI[0][1])*.55+V((.012 if not PLU else .014,.010,0))))/V((.007,.004,.012)),axis=1);c=mix(c,'4a2008',.85*ss(1.2,.8,nr)*(n=='bico'));return c*(.80+.28*r3)[:,None]
    c=np.tile(hx('dc9a48'),(m,1));c=mix(c,'f2c988',.45*ss(.5,.8,r3));an=np.abs(np.sin(P[:,1]*2*np.pi/.013+ru(P,20.,1.)*2));c=mix(c,'9a5a20',.55*ss(.30,.05,an));c=mix(c,'8a4a18',.4*ss(-.1,-.9,N[:,1]));y0=PT_[1];c=mix(c,'5a3014',.7*ss(y0-.008,y0-.014,P[:,1]));return c*(.80+.28*r3)[:,None]
def rugo(n,X):return {'olho':.08,'bico':.38,'bicob':.40,'perna':.52,'rolo':.70}.get(n,.80)+.10*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):  # luz de papel contra o sol: calor leve em tudo, azul que acende na Vellumara
    if n=='olho':return C*(.35 if not PLU else .10)
    if n in('pena','pluma','rolo'):return C*C*(.13 if VEL else .08)
    return np.zeros((len(X),3))
O=dict(base=(None,(0,0,0)),corpo=('base',OC['corpo']),pesc1=('corpo',OC['pesc1']),pesc2=('pesc1',OC['pesc2']),cab=('pesc2',OC['cab']),crista=('cab',tuple(CAB+V((0,.05,-.01)))),bicob=('cab',BI[2][0]),rabo0=('corpo',OC['rabo0']),rabo1=('rabo0',OC['rabo1']))
if VEL:O['rabo2']=('rabo1',(0,.200,-.300))
for s,n in S2:
    O['asa'+n+'0']=('corpo',esq(OC['asa'],s));O['asa'+n+'1']=('asa'+n+'0',esq(OC['asb'],s))
    if VEL:O['asa'+n+'2']=('asa'+n+'1',esq((.385,1.075,-.045),s))
    O['ta'+n]=('corpo',esq(PQ,s));O['tb'+n]=('ta'+n,esq(PJ,s));O['tc'+n]=('tb'+n,esq(PT_+V((0,.010,0)),s))
esqueleto(O)
_l=lambda p:KL.query(V(p,float))[1]/400;CORTE=[_l(OC[k]) for k in('cab','pesc2','pesc1')]+[_l(OC['rabo0'])]
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n in('olho','palp','bico'):W[:,I['cab']]=1
    elif n=='bicob':W[:,I['bicob']]=1
    elif n=='rolo':
        dm=np.full(len(P),9.)
        for a,b,r,o in RO:e=nz(b-a);q=P-(a+b)/2;x=q@e;d=np.maximum(np.linalg.norm(q-x[:,None]*e,axis=1)-r,np.abs(x)-np.linalg.norm(b-a)/2);k=d<dm;dm=np.where(k,d,dm);W[k]=0;W[k,I[o]]=1
    elif n=='pena':
        d,i,t,s=fitas(P,1)
        for f in np.unique(i):
            m=i==f;o=FI[f]['o'];r=np.ones(m.sum())
            for (b,lim) in o[:-1]:q=ss(lim-.12,lim+.12,t[m]);W[m,I[b]]+=r*(1-q);r=r*q
            W[m,I[o[-1][0]]]+=r
    elif n=='perna':
        for s,k in S2:m=P[:,0]*s>0;y=P[:,1];a=ss(PJ[1]+.016,PJ[1]-.016,y);b=ss(PT_[1]+.026,PT_[1]+.008,y);W[m,I['ta'+k]]=(1-a)[m];W[m,I['tb'+k]]=(a*(1-b))[m];W[m,I['tc'+k]]=(a*b)[m]
    else:
        _,i=KL.query(P);t=i/400;r=np.ones(len(P));la=.045
        for b,c in zip(('cab','pesc2','pesc1'),CORTE[:3]):q=ss(c-la,c+la,t);W[:,I[b]]+=r*(1-q);r=r*q
        q=ss(CORTE[3]-.03,CORTE[3]+.05,t)*.8;W[:,I['corpo']]+=r*(1-q);W[:,I['rabo0']]+=r*q
        for s,k in S2:m=P[:,0]*s>0;f=ss(PQ[1]+.03,PJ[1]*.45+PQ[1]*.55,P[:,1])*ss(.0,.03,P[:,0]*s)*(np.abs(P[:,2]-PQ[2])<.11);W[m]*=(1-f[m])[:,None];W[m,I['ta'+k]]+=f[m]
    return W
exec(open(os.path.join(_d,'aves_anima.py')).read())
if __name__=='__main__':roda()
