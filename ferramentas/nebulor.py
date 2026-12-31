# Nebulor (045): espírito de musgo com asas de bolha. Sem braços: só tentáculos de musgo. uso: python3 nebulor.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME='Nebulor'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'folhas.py')).read())
rg=np.random.default_rng(45)
# ---- corpo: coluna de raízes e musgo trançados
_y=V((.30,.36,.42,.49,.56,.625,.675,.72,.78,.835,.875,.900));_r=V((.128,.150,.150,.141,.126,.106,.092,.094,.102,.092,.060,.012))
R_=lambda y:np.interp(y,_y,_r)
ZS=.90;Z0=-.012
EY=V((.0385,.784,.094));BO=V((0,.722,.100))
def fio(a0,y0,y1,gira,on,fa,r0,r1,n=26):  # um fio que desce em volta do corpo, desviando dos olhos e da boca
    pt=[];rs=[]
    for k in range(n+1):
        t=k/n;y=y0+(y1-y0)*t;a=a0+gira*t+on*np.sin(t*7+fa);x=np.sin(a);z=np.cos(a);r=R_(y)*(1+.025*np.sin(t*19+fa*2))
        if z>0:
            for c,l in((EY*V((1,1,1)),.046),(EY*V((-1,1,1)),.046),(BO,.030)):
                dx=x*r-c[0];dy=y-c[1];d=np.hypot(dx,dy*1.05)
                if d<l:a+=(np.sign(dx) or 1)*(l-d)/r*.95;x=np.sin(a);z=np.cos(a)
        pt.append((x*r,y,z*r*ZS+Z0));rs.append(r0+(r1-r0)*t+.0022*np.sin(t*23+fa*3))
    return V(pt),V(rs)
FIOS=[]
for k in range(34):
    a=k/34*2*np.pi+rg.uniform(-.06,.06);FIOS.append(fio(a,rg.uniform(.880,.897),rg.uniform(.300,.345),rg.choice([-1,1])*rg.uniform(.25,.95),rg.uniform(.03,.12),rg.uniform(0,6.28),.0090,rg.uniform(.0165,.0225)))
for k in range(16):
    a=k/16*2*np.pi+rg.uniform(-.1,.1);FIOS.append(fio(a,rg.uniform(.60,.80),rg.uniform(.300,.36),rg.choice([-1,1])*rg.uniform(.6,1.5),.10,rg.uniform(0,6.28),.0070,rg.uniform(.011,.016)))
QF=np.asarray([[*p[i],*p[i+1],r[i],r[i+1]] for p,r in FIOS for i in range(len(p)-1)],f4)
_fp=np.concatenate([p for p,_ in FIOS]);KF=cKDTree(_fp);IF=np.concatenate([np.full(len(p),i) for i,(p,_) in enumerate(FIOS)]);TF=np.concatenate([np.linspace(0,1,len(p)) for p,_ in FIOS]);RF=np.concatenate([r for _,r in FIOS])
def nucleo(p):
    y=p[...,1];r=np.interp(y,_y,_r).astype(f4)*.88;d=np.hypot(p[...,0],(p[...,2]-Z0)/ZS)-r;return np.maximum(d*.82,np.maximum(y-.895,.315-y)).astype(f4)
esp=lambda p:np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)
def rosto(p):  # máscara de madeira velha: testa franzida, maçãs do rosto e queixo
    a=esp(p);d=eli(p,(0,.766,.034),(.078,.094,.062));d=un(d,caps(a,(.006,.822,.090),(.066,.812,.066),.0125,.0095),.014);d=un(d,caps(a,(.020,.744,.092),(.064,.756,.062),.0135,.0110),.016);d=un(d,caps(a,(0,.803,.094),(0,.756,.101),.0085,.0095),.012);d=un(d,caps(a,(0,.694,.082),(.022,.700,.076),.0120,.0110),.014);return d
def cavar(p,d):
    a=esp(p);c,s=np.cos(.26),np.sin(.26);q=a-EY.astype(f4);q=np.stack([q[...,0]*c+q[...,1]*s,-q[...,0]*s+q[...,1]*c,q[...,2]],-1);e=eli(q,(0,0,0),(.0275,.0205,.040));b=eli(p,BO,(.0135,.0185,.034));return -un(-d,un(e,b,.004),.006)
def corpo(p):return cavar(p,un(un(nucleo(p),capsulas(p,QF,.0055),.006),rosto(p),.012))
alma=lambda p:L(esp(p)-V((.0365,.783,.066),f4))-.0092
# ---- tentáculos de musgo
TEN=[]   # (nome, pontos, raios)
def tent(nm,pt,r0,r1=.0045):TEN.append((nm,V(cr([V(p,float) for p in pt],40)),np.interp(np.linspace(0,1,41),[0,.18,.55,.85,1],[r0*.95,r0,r0*.66,r0*.36,r1])))
for s,c in((1,'E'),(-1,'D')):
    tent('A'+c,[(.095*s,.520,.030),(.165*s,.462,.050),(.215*s,.375,.058),(.206*s,.285,.066),(.238*s,.200,.078),(.222*s,.128,.092),(.250*s,.070,.098)],.0285)
    tent('B'+c,[(.075*s,.400,.075),(.120*s,.320,.108),(.112*s,.235,.118),(.142*s,.165,.128),(.126*s,.095,.140),(.146*s,.040,.140)],.0270)
    tent('C'+c,[(.100*s,.430,-.050),(.165*s,.350,-.075),(.178*s,.260,-.080),(.160*s,.180,-.092),(.186*s,.110,-.100),(.172*s,.055,-.110)],.0260)
    tent('F'+c,[(.030*s,.380,.100),(.048*s,.300,.128),(.036*s,.215,.134),(.062*s,.140,.142),(.044*s,.070,.152),(.058*s,.018,.150)],.0245)
tent('T',[(.0,.390,-.095),(-.025,.300,-.120),(.018,.210,-.126),(-.016,.125,-.140),(.014,.055,-.148)],.0250)
TQ=[]
for i,(nm,c,r) in enumerate(TEN):
    TQ+=[[*c[k],*c[k+1],r[k],r[k+1]] for k in range(40)]
    fz=rg.uniform(0,6.28)   # um cipó fino enrolado em cada tentáculo
    e=nz(c[1:]-c[:-1]);e=np.vstack([e,e[-1:]]);u=nz(np.cross(e,V((.2,.1,1.))));w=np.cross(e,u);an=fz+np.linspace(0,15,41)[:,None];q=c+(u*np.cos(an)+w*np.sin(an))*(r*.92)[:,None];TQ+=[[*q[k],*q[k+1],r[k]*.44+.002,r[k+1]*.44+.002] for k in range(0,38)]
TQ=np.asarray(TQ,f4);_tp=np.concatenate([c for _,c,_ in TEN]);KT=cKDTree(_tp);IT=np.repeat(np.arange(len(TEN)),41);TT_=np.tile(np.linspace(0,1,41),len(TEN));RT=np.concatenate([r for *_,r in TEN])
tenta=lambda p:capsulas(p,TQ,.0065)
GO=V([c[-1]-V((0,.010,0)) for _,c,_ in TEN]);GR=.0105
def gota(p):return np.min(np.stack([L(p-q.astype(f4))-GR for q in GO],-1),-1)
# ---- folhagem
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
for s in(1,-1):   # colar de samambaia nos ombros
    samambaia((.084*s,.650,.030),(s,.12,.35),(0,1,0),.150,'corpo',7,.034);samambaia((.086*s,.628,.000),(s,-.18,.12),(0,1,.1),.165,'corpo',8,.036);samambaia((.070*s,.640,.062),(.62*s,-.10,.85),(0,1,0),.110,'corpo',6,.028);samambaia((.076*s,.655,-.045),(.8*s,.25,-.7),(0,1,0),.125,'corpo',6,.030)
for a,l in((-1.1,.050),(-.1,.062),(.95,.054),(2.6,.056),(3.9,.050)):   # broto no alto da cabeça
    samambaia((.022*np.sin(a),.884,.022*np.cos(a)*ZS+Z0),(1.1*np.sin(a),.55,1.1*np.cos(a)),(0,1,0),l,'cabeca',5,.018,2,.5)
def osso_y(y):return 'cabeca' if y>.70 else 'corpo'
for i,(p,r) in enumerate(FIOS):   # fiapos de musgo caindo dos fios, mais compridos embaixo
    for k in range(1+(i%3),len(p)-1,3 if i<34 else 4):
        q=p[k];n=nz(V((q[0],0,(q[2]-Z0)/ZS)));fr=n[2]>.30 and .675<q[1]<.845 and abs(q[0])<.090
        if fr:continue
        l=rg.uniform(.026,.046)*(1.35-.6*ss(.35,.80,q[1]));a=rg.uniform(-.35,.35);n=nz(n+V((n[2],0,-n[0]))*a);pende(q+n*r[k]*.7,n,osso_y(q[1]),l,rg.uniform(.0034,.0052),0)
        if (i*7+k)%11==0:raminho(q+n*r[k]*.6,n*.8+V((0,-.5,0)),osso_y(q[1]),3,rg.uniform(.018,.026),.0042,1,.9)
for nm,c,r in TEN:
    for k in range(4,40,3):
        e=nz(c[min(k+1,40)]-c[k-1]);a=k*2.4;u=nz(np.cross(e,V((np.sin(a),.2,np.cos(a)))));o_=nm+('0' if k<14 else '1' if k<27 else '2');pende(c[k]+u*r[k]*.75,u*.9+e*.3,o_,(.052-.022*k/40)*rg.uniform(.8,1.2),.0040,0);(k%2==0) and raminho(c[k]-u*r[k]*.7,-u*.8+e*.6,o_,2,.020*rg.uniform(.85,1.15),.0040,1)
fecha_fitas()
def pecas(p):yield 'corpo',corpo(p);yield 'tent',tenta(p);yield 'alma',alma(p);yield 'gota',gota(p);yield 'fita',fitas(p)
def dist(p):
    d=dict(pecas(p));return np.minimum(un(un(un(d['corpo'],d['tent'],.016),d['fita'],.0025),d['gota'],.003),d['alma'])
_a,_b=FT[0].reshape(-1,3).min(0)-.03,FT[0].reshape(-1,3).max(0)+.03;LO=np.minimum(_a,V((-.30,-.02,-.20)));HI=np.maximum(_b,V((.30,.93,.20)));lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('alma','gota');LUZ_=('alma','gota');PEDACO=90
def fluxo(P,k=0):   # ao longo do fio (t) e através dele (s), para a pincelada seguir a raiz
    d,i=(KF if k==0 else KT).query(P,workers=-1);return d,i
def relevo(n,P):
    if n in('corpo','tent'):
        d,i=fluxo(P,n=='tent');t=(TF if n=='corpo' else TT_)[i];q=IF[i] if n=='corpo' else IT[i];m=ru(P*V((1,.15,1)),300.,2.,3)-.5;w=.45 if n=='corpo' else 1.
        if n=='corpo':w=np.where((P[:,2]>.03)&(P[:,1]>.68)&(P[:,1]<.84)&(np.abs(P[:,0])<.07),.35,1.)
        return w*(.0026*m+.0012*(ru(P*V((1,.18,1)),620.,9.,2)-.5))+.0010*np.sin(P[:,1]*260+q*2.1+6*ru(P,30.,1.,2))*.5
    if n=='fita':d,i,t,s=fitas(P,1);return .0008*np.exp(-(s/.15)**2)+.0004*np.cos((np.abs(s)*1.2-t*4)*9)
    return np.zeros(len(P))
def mascara(P):a=np.abs(P[:,0]);return ss(1.10,.86,np.sqrt((a/.074)**2+((P[:,1]-.765)/.086)**2))*ss(.045,.066,P[:,2])
def musgo(P,N,t,q,claro=0.):  # musgo pintado em camadas: sombra fria, meio-tom, luz e pontas douradas
    m=len(P);r1=ru(P,9.,1.,3);z=(q*.618)%1;f1=ru(P*V((1,.15,1)),300.,2.,3);f2=ru(P*V((1,.18,1)),620.,9.,2);f3=ru(P*V((1,.30,1)),95.,4.,3);y=P[:,1]
    c=np.tile(hx('4f7a24'),(m,1));c=mix(c,'2f6a4c',.75*ss(.46,.10,y));c=mix(c,'7a8f2a',.60*ss(.55,.88,y));c=mix(c,'2f5a34',.45*ss(.50,.30,r1));c=mix(c,'93942c',.40*ss(.52,.72,r1+.12*(z-.5)))
    c=mix(c,'1c3a26',.80*ss(.47,.27,f1));c=mix(c,'14302e',.55*ss(.15,-.7,N[:,1]));c=mix(c,'a4c238',.80*ss(.50,.70,f1+.10*(f3-.5)));c=mix(c,'d8e06a',.70*ss(.60,.80,f2*.55+f1*.45+.07*N[:,1]));c=mix(c,'f4efa0',.55*ss(.70,.86,f2*.6+f3*.3+.12*N[:,1]))
    c=mix(c,'b8782c',.40*ss(.62,.80,f3)*(z>.55));c=mix(c,'58b89a',.35*ss(.60,.78,ru(P*V((1,.3,1)),60.,11.,2)));return c
def pinta(n,P,N):
    m=len(P);r1=ru(P,11.,1.,3);r2=ru(P,95.,2.,2);r3=ru(P,34.,7.,3)
    if n=='alma':
        d=np.linalg.norm(esp(P)-V((.0365,.783,.0752)),axis=1)/.0092;c=np.tile(hx('2fd8d0'),(m,1));c=mix(c,'eafff8',ss(.75,.25,d));return mix(c,'0d5a64',ss(.9,1.35,d))
    if n=='gota':c=np.tile(hx('58e0d8'),(m,1));c=mix(c,'f4fff0',ss(.2,.8,N[:,1])*.9);return mix(c,'1f8a9a',ss(-.1,-.8,N[:,1])*.7)
    if n=='fita':
        d,i,t,sl=fitas(P,1);z=(i*.618)%1;k=np.array([f['cor'] for f in FI])[i];c=np.tile(hx('5c8a26'),(m,1));c=mix(c,'2c5520',.85*ss(.45,.0,t));c=mix(c,'c0d048',.75*ss(.50,1.,t)*(.35+.65*z));c=mix(c,'2f8f6a',.60*(z>.66)*(k<2));sm=(k==1)[:,None];c2=np.tile(hx('3f9a5a'),(m,1));c2=mix(c2,'1c5a48',.8*ss(.4,.0,t));c2=mix(c2,'a8e07a',.75*ss(.45,1.,t));c=np.where(sm,c2,c);c=mix(c,'e09a3c',.75*(k==2)*ss(.25,.95,t));c=mix(c,'e8f0a0',.65*ss(.18,.05,np.abs(sl)));c=mix(c,'1f4a18',.35*ss(.75,1.,np.abs(sl)));return c*(.82+.28*r3)[:,None]
    d,i=fluxo(P,n=='tent');t=(TF if n=='corpo' else TT_)[i];q=(IF if n=='corpo' else IT)[i];rr=(RF if n=='corpo' else RT)[i];c=musgo(P,N,t,q)
    if n=='tent':c=mix(c,'2f8a80',.45*ss(.55,1.,t));return c*(.86+.22*r3)[:,None]
    fu=ss(rr*1.0,rr*1.9,d);c=mix(c,'1a2a16',.62*fu)   # fundo entre os fios
    c=mix(c,'c8862e',.55*ss(.80,.885,P[:,1])*ss(.42,.62,r3));c=mix(c,'f0c860',.45*ss(.84,.89,P[:,1])*ss(.55,.72,r2))
    k=mascara(P);w=np.tile(hx('857c48'),(m,1));vei=ru(np.c_[P[:,0]*1.+.35*np.sin(P[:,1]*30)*.02,P[:,1]*.14,P[:,2]],210.,4.,3);v2=ru(P*V((1,.12,1)),520.,14.,2);w=mix(w,'4a4426',.85*ss(.48,.28,vei));w=mix(w,'b8ac68',.80*ss(.50,.68,vei));w=mix(w,'e8dca0',.60*ss(.30,.95,N[:,2])*ss(.52,.74,v2*.6+vei*.4));w=mix(w,'5c8a30',.70*ss(.56,.70,r3)*ss(.05,.4,N[:,1]+.35));w=mix(w,'2f4a3a',.45*ss(.0,-.6,N[:,1]));c=c*(1-k[:,None]*.88)+w*k[:,None]*.88
    a=esp(P);eo=np.minimum(np.linalg.norm((a-EY)*V((1,1.28,.55)),axis=1)/.030,np.linalg.norm((P-BO)*V((1.35,1,.55)),axis=1)/.0195);c=mix(c,'2a2a16',.60*ss(1.40,1.05,eo));c=mix(c,'06090c',.97*ss(1.06,.90,eo)*(P[:,2]>.02));c=mix(c,'1c7078',.35*ss(.95,.4,eo)*ss(.085,.05,P[:,2])*(P[:,1]>.75))
    return c*(.86+.22*r3)[:,None]
def rugo(n,X):return {'alma':.1,'gota':.05,'corpo':.82,'tent':.80,'fita':.55}[n]+.10*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):
    if n=='alma':return C*.95
    if n=='gota':return C*.80
    if n=='tent':d,i=KT.query(X);return hx('4fe0c8')*(.20*ss(.80,1.,TT_[i]))[:,None]+C*.03
    return C*.035
# ---- ossos
RA=V((.075,.640,-.045));O=dict(base=(None,(0,0,0)),corpo=('base',(0,.50,0)),cabeca=('corpo',(0,.690,0)))
for s,c in((1,'E'),(-1,'D')):O['a'+c]=('corpo',(.075*s,.640,-.045));O['b'+c]=('a'+c,(.27*s,.665,-.070));O['p'+c]=('b'+c,(.50*s,.690,-.110))
for nm,c,_ in TEN:O[nm+'0']=('corpo',tuple(c[2]));O[nm+'1']=(nm+'0',tuple(c[14]));O[nm+'2']=(nm+'1',tuple(c[27]))
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n=='alma':W[:,I['cabeca']]=1;return W
    if n=='gota':
        i=np.argmin(np.linalg.norm(P[:,None]-GO[None],axis=2),1);W[np.arange(len(P)),[I[TEN[k][0]+'2'] for k in i]]=1;return W
    if n=='tent':
        d,j=KT.query(P);i=IT[j];t=TT_[j]*40;a,b,e=ss(0,7,t),ss(10,18,t),ss(23,31,t);r=np.arange(len(P));W[:,I['corpo']]=1-a
        for nm,w in(('0',a*(1-b)),('1',b*(1-e)),('2',e)):W[r,[I[TEN[k][0]+nm] for k in i]]+=w
        return W
    if n=='fita':
        d,i,t,s=fitas(P,1);cb=np.array([IO[FI[j]['o'][0][0]] for j in range(len(FI))])[i];W[np.arange(len(P)),cb]=1;m=(cb==I['cabeca'])|(cb==I['corpo']);y=np.array([FI[j]['c'][0][1] for j in range(len(FI))])[i];h=ss(.655,.735,y);W[m]=0;W[m,I['cabeca']]=h[m];W[m,I['corpo']]=1-h[m];return W
    h=ss(.655,.735,P[:,1]);W[:,I['cabeca']]=h;W[:,I['corpo']]=1-h;return W
# ---- asas de bolha: película fina, translúcida, pintada como madrepérola
def forma(th):return 1+.045*np.cos(2*th-.5)-.10*np.exp(-((np.angle(np.exp(1j*(th-np.pi))))/.55)**2)+.020*np.sin(3*th+1.)+.010*np.sin(5*th)
CW=V((.395,.700,-.080));RW=(.335,.352)
def asa(s,nr,na):
    P=[];UV=[];I=[];lado=[]
    for f in(1,-1):
        o=len(P)
        for i in range(nr+1):
            u=np.sin(np.pi/2*i/nr)
            for j in range(na):
                th=2*np.pi*j/na;k=forma(th)*u;a,b=np.cos(th)*k,np.sin(th)*k;e=.062*np.sqrt(max(0,1-u*u))*(1-.25*a);x=a*RW[0];y=b*RW[1];z=f*e+.018*np.sin(a*2.6+b*1.7)*u-.055*(a*.5+.5)**2+.020*b*b
                P.append(((CW[0]+x)*s,CW[1]+y+.05*a*.3,CW[2]+z));UV.append((a/2.3+.5,.5-b/2.3))
        for i in range(nr):
            for j in range(na):
                a_=o+i*na+j;b_=o+i*na+(j+1)%na;q=[[a_,a_+na,b_],[b_,a_+na,b_+na]]
                I+=q if f*s>0 else [[x[0],x[2],x[1]] for x in q]
    P=V(P);I=V(I).astype(int);N=np.zeros_like(P);fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]])
    for k in range(3):np.add.at(N,I[:,k],fn)
    n1=(nr+1)*na;b0=np.arange(nr*na,(nr+1)*na);so_=N[b0]+N[b0+n1];N[b0]=so_;N[b0+n1]=so_;c0=N[:na].sum(0);N[:na]=c0;c1=N[n1:n1+na].sum(0);N[n1:n1+na]=c1;N=nz(N+1e-12)
    W=np.zeros((len(P),len(NO)));c='E' if s>0 else 'D';x=np.abs(P[:,0]);w1,w2=ss(.17,.33,x),ss(.40,.58,x);W[:,IO['a'+c]]=1-w1;W[:,IO['b'+c]]=w1*(1-w2);W[:,IO['p'+c]]=w1*w2
    return dict(P=P,N=N,UV=V(UV),W=W,I=I)
def pinta_asa(n):
    y,x=np.mgrid[0:n,0:n];a=((x+.5)/n-.5)*2.3;b=(.5-(y+.5)/n)*2.3;a,b=a.ravel(),b.ravel();th=np.arctan2(b,a);u=np.hypot(a,b)/forma(th);Z=np.zeros_like(a);Q=np.c_[a,b,Z];w1=ru(Q,1.6,3.,3)-.5;w2=ru(Q,3.4,9.,3)-.5
    s=a*.62-b*.78+.55*w1+.16*w2;t=a*.78+b*.62+.40*w2   # s: atravessa as faixas; t: corre ao longo delas
    pin=ru(np.c_[s*13.,t*1.7,Z],1.,2.,4);pin2=ru(np.c_[s*42.,t*4.5,Z],1.,6.,3);fx=ru(np.c_[s*1.7+.3,t*.35,Z],1.6,5.,3)
    c=np.tile(hx('2a9cc4'),(len(a),1));c=mix(c,'1a5fa8',.90*ss(.05,.55,-s+.35*w1));c=mix(c,'2c3fa0',.70*ss(.55,.95,s+.25*(pin-.5)));c=mix(c,'4fd0d8',.85*ss(.34,.10,np.abs(s+.36+.10*w1)+.26*(pin-.5)));c=mix(c,'7a62cc',.90*ss(.22,.03,np.abs(s-.44-.12*w1)+.26*(pin-.5)));c=mix(c,'d694e0',.75*ss(.12,.01,np.abs(s-.31-.08*w1)+.22*(pin-.5)))
    lu=ss(.34,.03,np.abs(s-.03-.12*w1)+.40*(pin-.5))*ss(1.35,.2,np.abs(t-.10));c=mix(c,'aef0ee',.92*ss(.10,.60,lu));c=mix(c,'fff6dc',.95*ss(.55,.95,lu+.40*(pin2-.5)));lu2=ss(.13,.01,np.abs(s+.66+.10*w1)+.26*(pin-.5))*ss(1.2,.4,np.abs(t));c=mix(c,'c4fbf4',.85*lu2);lu3=ss(.07,.0,np.abs(s-.74)+.24*(pin-.5));c=mix(c,'9ad8ff',.75*lu3);c=mix(c,'46e0b0',.45*ss(.60,.78,fx))
    c=c*(.70+.34*pin+.26*pin2)[:,None];c=c+hx('2a4a60')*(.10*ss(.62,.80,ru(Q,38.,4.,2)))[:,None]
    ve=np.zeros(len(a));ro=V((-1.02,-.16));da,db=a-ro[0],b-ro[1];rh=np.hypot(da,db);ph=np.arctan2(db,da)   # nervuras em leque a partir da raiz da asa
    for k,(f0,cv,fim) in enumerate(((1.12,-.42,1.5),(.80,-.26,1.95),(.50,-.14,2.05),(.20,.0,2.1),(-.10,.10,2.05),(-.42,.18,1.8),(-.78,.30,1.35))):
        d=np.abs(np.angle(np.exp(1j*(ph-f0-cv*rh*.5-.06*np.sin(rh*5+k)))))*rh;l=(.0050*(1-.55*rh/fim)+.0016)*(.7+.6*pin);ve=np.maximum(ve,ss(l*1.8,l*.5,d)*ss(fim,fim*.72,rh))
        for m,(r0,f1) in enumerate(((.62,.34),(1.02,-.30),(1.36,.26))):   # galhos finos
            q=rh-r0;fk=f0+cv*rh*.5+f1*np.clip(q,0,9)**.8*.75;d=np.abs(np.angle(np.exp(1j*(ph-fk))))*rh;ve=np.maximum(ve,.50*ss(.0050,.0016,d)*(q>0)*ss(.62,.30,q))
    an=np.sin((u+.05*w1)*46.)*.5+.5;c=mix(c,'d8fff4',.10*an*ss(.45,.85,u));c=mix(c,'effff8',.62*ve)
    rg2=np.random.default_rng(7);bo=np.zeros(len(a))
    for _ in range(34):f=rg2.uniform(0,6.28);r=rg2.uniform(.12,.9)**.7;r0=rg2.uniform(.006,.020);bo=np.maximum(bo,np.exp(-((a-np.cos(f)*r)**2+(b-np.sin(f)*r)**2)/r0**2))
    c=mix(c,'fffbe0',.85*bo);bd=ss(.90,.985,u);c=mix(c,'8ff0f0',.75*bd);c=mix(c,'ffffff',.80*ss(.965,.99,u));c=mix(c,'14406a',.45*ss(.74,.90,u)*(1-bd))
    al=.66+.20*lu+.10*ss(.5,.9,u)+.30*bd+.18*ve+.3*bo+.12*(pin-.5);al=np.where(u>1.03,.9,al);return np.c_[np.clip(c,0,1),np.clip(al,.35,.98)].reshape(n,n,4)
def extra():
    n={2048:1024,1536:768,1024:512}.get(T,320);im=pinta_asa(1024);im=im if n==1024 else cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA);nr,na=(14,72) if T>1600 else (10,52) if T>1000 else (7,36);A_=[asa(s,nr,na) for s in(1,-1)];o=len(A_[0]['P']);I=np.concatenate([A_[0]['I'],A_[1]['I']+o]);bo=dict(mat='pele_bolha',im=im,ru=.16,I=I,**{k:np.concatenate([x[k] for x in A_]) for k in('P','N','UV','W')})
    def onde(o,X,N):a=esp(X);eo=np.minimum(np.linalg.norm((a-EY)*V((1,1.2,.5)),axis=1)/.036,np.linalg.norm((X-BO)*V((1.3,1,.5)),axis=1)/.024);return np.where(np.isin(o,['corpo','tent']),1.,0.)*ss(.95,1.15,eo)*(1-.72*mascara(X)*(o=='corpo'))
    comp=lambda o,X,N:np.where(o=='tent',.0135,.0165)*(1-.60*mascara(X)*(o=='corpo'))*(1+.5*ss(.80,.88,X[:,1]))
    return[felpa(FIOS_N.get(T,2600),onde,comp,.75,.0013 if T>1600 else .0019 if T>1000 else .0026),bo]
# ---- movimentos
sn=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
def asas(p,g,dob=0.,gi=0.,inc=0.):   # g: abre para trás (+) ou para a frente (-)
    for s,c in((1,'E'),(-1,'D')):p['a'+c]=dict(r=(inc,s*g*.55,s*gi));p['b'+c]=dict(r=(0,s*(g*.30+dob),s*gi*.35));p['p'+c]=dict(r=(0,s*(g*.22+dob*1.2),s*gi*.25))
FA={nm:i*.137%1 for i,(nm,*_) in enumerate(TEN)}
def tents(p,f,n,am,tr=0.,ab=0.,cu=0.):   # onda que desce; tr: arrasto para trás; ab: abre em volta; cu: enrola a ponta
    for nm,c,_ in TEN:
        h=FA[nm];d=c[27]-c[2];lx=np.clip(c[14][0]*6,-1,1);lz=np.clip(c[14][2]*7,-1,1)
        for k,w in enumerate((.55,.95,1.35)):p[nm+str(k)]=dict(r=(am*w*sn(f,n,h-.17*k)*.8+tr*(.8,.55,.35)[k]-ab*lz*(.8,.3,.1)[k]+cu*(0,.5,1.)[k]*(-lz if abs(lz)>.3 else .6),0,am*w*.7*sn(f,n,h+.27-.17*k)+ab*lx*(.8,.3,.1)[k]))
def CLIPES():
    R={};t=np.linspace(0,3.2,49);ps=[]
    for f in t/3.2:p=dict(base=dict(t=(.010*sn(f,1,.2),.026+.020*sn(f,1),0)),corpo=dict(r=(2+1.6*sn(f,1,.3),4*sn(f,1,.4),2.2*sn(f,1,.1))),cabeca=dict(r=(-2+3*sn(f,1,.05),6*sn(f,1,.55),2*sn(f,2,.2))));asas(p,8+9*sn(f,2),4*sn(f,2,-.18),3*sn(f,2,.25));tents(p,f,1,7.5);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def voo(N,inc,am,tr,nb):
        ps=[]
        for f in np.linspace(0,1,N):p=dict(base=dict(t=(0,.040+.016*sn(f,nb,.6),0)),corpo=dict(r=(inc+2.*sn(f,1,.3),0,1.6*sn(f,1,.1))),cabeca=dict(r=(-inc*.70,2*sn(f,1),0)));asas(p,am*sn(f,nb)+10,am*.42*sn(f,nb,-.16),5*sn(f,nb,.25));tents(p,f,1,6.5,tr);ps.append(p)
        ps[-1]=ps[0];return ps
    R['walk']=quadros(np.linspace(0,.6,25),voo(25,9,24,16,1),True);R['run']=quadros(np.linspace(0,.6,31),voo(31,24,32,34,2),True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,26),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);b=K_([(p_,(0,.09,-.07)),(i_,(0,.02,.17)),(.60,(0,.02,.15))],(0,.026,0));r=K_([(p_,(-20,0,0)),(i_,(24,0,0)),(.58,(15,0,0))],(2,0,0));w=K_([(p_,(42,14,0)),(i_,(-46,-16,0)),(.55,(-26,-8,0)),(.78,(16,4,0))],(8,0,0));k_=K_([(p_,(46,16,6)),(i_,(-80,6,4)),(.52,(-62,8,6)),(.78,(10,4,0))]);h=K_([(p_,(12,0,0)),(i_,(-18,0,0)),(.55,(-10,0,0))],(-2,0,0));ps=[]
    for k in range(len(t)):p=dict(base=dict(t=tuple(b[k])),corpo=dict(r=tuple(r[k])),cabeca=dict(r=tuple(h[k])));asas(p,w[k][0],w[k][1]);tents(p,f[k],1,4,*k_[k]);ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);b=K_([(.24,(0,.03,-.08)),(.6,(0,.02,-.03))],(0,.026,0));r=K_([(.24,(-26,12,12)),(.6,(5,-4,-3))],(2,0,0));w=K_([(.24,(-40,-14,0)),(.6,(20,6,0))],(8,0,0));k_=K_([(.24,(-26,10,20)),(.6,(12,0,0))]);h=K_([(.24,(-24,12,10)),(.6,(4,0,0))],(-2,0,0));ps=[]
    for k in range(len(t)):p=dict(base=dict(t=tuple(b[k])),corpo=dict(r=tuple(r[k])),cabeca=dict(r=tuple(h[k])));asas(p,w[k][0],w[k][1]);tents(p,f[k],1,4,*k_[k]);ps.append(p)
    R['hit']=quadros(t,ps);t=np.linspace(0,.95,32);f=t/.95;q=lambda *l,z=(0,0,0):curva([(0,z)]+list(l),f);r=q((.16,(-22,0,6)),(.46,(20,0,10)),(.70,(64,6,8)),(1,(70,8,8)),z=(2,0,0));w=q((.16,(-30,-10,0)),(.45,(44,16,0)),(.75,(56,10,-18)),(1,(60,8,-26)),z=(8,0,0));k_=q((.16,(-20,20,10)),(.50,(10,30,20)),(1,(26,46,34)));h=q((.16,(-22,0,0)),(.70,(10,8,0)),(1,(-14,14,8)),z=(-2,0,0));ps=[]
    for k in range(len(t)):p=dict(corpo=dict(r=tuple(r[k])),cabeca=dict(r=tuple(h[k])));asas(p,w[k][0],w[k][1],w[k][2]);tents(p,f[k],1,3*(1-f[k]),*k_[k]);ps.append(p)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));al=[np.percentile(pele(mundo_ossos(p),sub)[:,1],1.) for p in ps];e=ss(.12,.66,f)**1.3;pul=.016*np.exp(-((f-.76)/.05)**2)
    for p,v,x,u in zip(ps,al,e,pul):p['base']=dict(t=(0,float(.026*(1-x)-v*x+u),0))
    R['defeat']=quadros(t,ps);print('queda',np.round(al,2)[::6]);return R
if __name__=='__main__':roda()
