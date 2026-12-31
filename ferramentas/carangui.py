# Carangui (030): caranguejinho de casco esmaltado. uso: python3 carangui.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME='Carangui'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'crusta.py')).read())
rg=np.random.default_rng(30);esp=lambda p:np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)
# ---- casco: cúpula que cobre as costas, sobe na testa e termina em bico dos lados
CC=V((0,.300,-.035));CR=V((.308,.222,.262))
def beira(x,z):return .252+.150*ss(-.02,.215,z)*(1-.55*ss(.05,.26,x))-.012*np.sin(np.clip(x/.3,0,1)*np.pi)*ss(.05,-.1,z)-.026*np.exp(-(x/.030)**2)*ss(.1,.2,z)
def cupula(a):
    x,y,z=a[...,0],a[...,1],a[...,2];q=np.stack([x,np.where(y>CC[1],y,CC[1]+(y-CC[1])*.55),z],-1);d=eli(q,CC,CR);d=un(d,caps(a,(.235,.292,-.085),(.372,.262,-.120),.052,.010),.085);return un(d,caps(a,(.0,.500,-.02),(.0,.415,-.255),.030,.018),.09)
def casco(p):
    a=esp(p);d=cupula(a);b=beira(a[...,0],a[...,2]);u=a[...,1]-b;fr=1-.55*ss(.12,.21,a[...,2]);d=d+.012*ss(.13,.215,a[...,2])*ss(.13,.05,a[...,0])-.0085*fr*np.exp(-((u-.010)/.0125)**2)+.0035*np.exp(-((u-.034)/.010)**2);c=np.maximum(d,(b-a[...,1])*.80);h=np.maximum(0,.010-np.abs(d-(b-a[...,1])*.80))/.010;return c+h*h*.010*.25
# ---- corpo macio: rosto, bochechas, barriga em gomos
BO=V((0,.2520,.268))
def boca(p):x=p[...,0];q=p-BO.astype(f4);return np.maximum(eli(q,(0,.004,0),(.056,.043,.045)),q[...,1]+.004-.0150*(x/.045)**2)
ANG=lambda x,z:np.arctan2(z+.02,np.maximum(np.abs(x),1e-6))
def gomo(a):   # riscos da barriga: raios que saem do centro
    an=ANG(a[...,0],a[...,2]);return np.abs(((an/.262+.5)%1)-.5)*.262*np.hypot(a[...,0],a[...,2]+.02)
def corpo(p,semboca=0):
    a=esp(p);d=eli(a,(0,.252,.0),(.262,.140,.232));d=un(d,eli(a,(0,.302,.135),(.198,.122,.128)),.06);d=un(d,eli(a,(.100,.232,.200),(.080,.056,.058)),.030);d=un(d,eli(a,(0,.196,.205),(.090,.034,.050)),.03)
    d=un(d,caps(a,(.066,.268,.245),(.088,.276,.226),.012,.012),.022)
    w=ss(.205,.180,a[...,1]);d=d+.0050*w*np.exp(-(gomo(a)/.0075)**2)
    if semboca:return d
    m=boca(p);h=np.maximum(0,.008-np.abs(d+m))/.008;return np.maximum(d,-m)+h*h*.002
lingua_=lambda p:eli(p,(0,.219,.247),(.032,.014,.024))
# ---- olhos em hastes curtas
OP=[(V((s*.098,.478,.222)),.0500) for s in(1,-1)];OE=OP[0][0];OD=nz(V((.10,-.02,1.)))
olho=lambda p:L(esp(p)-OE.astype(f4))-.0500
def haste(p):
    a=esp(p);d=caps(a,(.080,.345,.170),(.094,.440,.208),.035,.027);q=a-OE.astype(f4);e=q@OD.astype(f4);cap=np.maximum(L(q)-.0605,e-.0155);cap=np.maximum(cap,-(L(q)-.046));r=np.hypot(np.sqrt(np.maximum((q*q).sum(-1)-e*e,0))-.0525,e-.0155)-.0078;return un(un(d,cap,.016),r,.006)
# ---- pernas: quatro de cada lado
PF=Fila();PJ=Fila();PERNAS=[]
for i,(az,l,z0) in enumerate(((20,1.04,.066),(-2,1.06,.008),(-25,1.04,-.055),(-50,1.0,-.118))):
    for s,c in((1,'E'),(-1,'D')):
        r=V((s*np.cos(np.radians(az)),0,np.sin(np.radians(az))));y=V((0,1.,0));H_=V((s*.178,.186,z0*1.15));K_=H_+r*.108*l+y*.052;A_=H_+r*.186*l-y*.058;F_=H_+r*.208*l;F_[1]=.004;n=f'p{i}{c}';PERNAS.append(dict(n=n,H=H_,K=K_,F=F_,i=i,s=s,r=r));e=nz(K_-H_);PJ.poe([H_-r*.040,H_+e*.016],[.030,.0265],3,o=n+'a');m=H_+e*.012
        PF.poe([m,H_+(K_-H_)*.55+y*.007,K_-e*.002],[.0225,.0285,.0300,.0265],6,o=n+'a',t='coxa');g_=nz(A_-K_);PJ.poe([K_-e*.004,K_+g_*.010],[.0245,.0225],2,o=n+'b');PF.poe([K_+g_*.009,(K_+A_)/2+r*.006,A_],[.0200,.0250,.0262,.0225],6,o=n+'b',t='canela');h=nz(F_-A_);PJ.poe([A_-g_*.004,A_+h*.008],[.0205,.0180],2,o=n+'b');PF.poe([A_+h*.007,A_+h*.040+r*.010,F_],[.0165,.0190,.0125,.0030],7,o=n+'b',t='unha')
PF.pronto();PJ.pronto()
# ---- braços e pinças
PALMA=[[(.02,0,.150),(.20,.005,.265),(.40,-.02,.315)],[(.42,-.12,.245),(.66,-.245,.185),(.86,-.205,.118),(1.02,-.045,.030)]];DEDO=[[(.50,.205,.125),(.64,.305,.150),(.82,.285,.112),(.985,.140,.028)]]
DEN=[(.660,-.050,.044,0,0),(.755,-.072,.040,0,0),(.840,-.074,.034,0,0),(.915,-.062,.026,0,0),(.700,.150,.034,0,1),(.790,.162,.032,0,1),(.870,.158,.025,0,1)]
BF=Fila();BJ=Fila();BR={};PI={}
for c,S_,E_,P_,u,v,tam in(('D',(-.205,.262,.150),(-.312,.252,.212),(-.338,.330,.236),(-.20,1.,.10),(1.,.18,.10),.300),('E',(.186,.216,.180),(.268,.186,.278),(.292,.137,.368),(-.70,-.02,.62),(.10,1.,.10),.292)):
    S_,E_,P_=V(S_),V(E_),V(P_);k=Pinca(P_,u,v,tam,PALMA,DEDO,DEN);PI[c]=k;BR[c]=dict(c=c,S=S_,E=E_,P=P_,e1=E_-S_,e2=P_-E_,B=k.B);a=nz(E_-S_);b=nz(P_-E_);BJ.poe([S_-a*.045,S_+a*.02],[.044,.036],3,o='br'+c);BF.poe([S_+a*.016,(S_+E_)/2,E_],[.031,.041,.043,.037],6,o='br'+c);BJ.poe([E_-a*.006,E_+b*.014],[.035,.033],2,o='pu'+c);BF.poe([E_+b*.012,(E_+P_)/2,P_-b*.004],[.030,.040,.042,.037],6,o='pu'+c);BJ.poe([P_-b*.006,P_+k.B[0]*.026],[.036,.037],2,o='ga'+c)
BF.pronto();BJ.pronto()
# ---- cracas pequenas no casco
_cr=[]
for x,z,r in((.232,-.120,.0130),(.252,-.082,.0095),(.205,-.158,.0085),(-.120,-.232,.0110),(-.150,-.215,.0080)):
    X=V((x,.44,z));
    for _ in range(12):g_=nz(sum(K4[i].astype(float)*casco((X+K4[i]*.002)[None].astype(f4))[0] for i in range(4)));X=X-g_*casco(X[None].astype(f4))[0]
    _cr.append((X,g_,r))
def craca(p):
    d=np.full(p.shape[:-1],9.,f4)
    for X,n_,r in _cr:q=p-X.astype(f4);h=q@n_.astype(f4);w=np.sqrt(np.maximum((q*q).sum(-1)-h*h,0));e=np.maximum((w-(r-.42*h))*.9,np.abs(h-.35*r)-.62*r);e=np.maximum(e,-(np.maximum(w-.36*r,.25*r-h)));d=np.minimum(d,e)
    return d
# ---- arabescos
cas=lambda p:casco(p)
def ramo(x,y,a,c,giro,w=1.,filhos=((.38,.42,1),(.62,.30,-1))):   # haste principal (giro em voltas) e filhas que nascem dela
    s_=np.sign(giro);k=abs(giro)*2*np.pi/c;k0=.16*k;m=voluta(x,y,a,c,s_*k0,s_*(k0+(k-k0)*3.4),.0050*w,60,2.4);R=[m]
    for t,q,l in filhos:
        i=int(t*60);x0,y0,_=m[i];x1,y1,_=m[i+1];h=np.arctan2(y1-y0,x1-x0);cc=c*q;kk=1.25*2*np.pi/cc;R.append(voluta(x0,y0,h-l*s_*.25,cc,-l*s_*kk*.2,-l*s_*kk*2.9,.0040*w,40,2.2))
    return R
for s in(1,-1):
    assenta(cas,(s*.105,.500,.030),(s,0,0),(0,0,-1),ramo(-.070,-.095,1.45,.34,-1.55)+ramo(.020,.080,.35,.16,1.3,.8,((.45,.4,1),)),'casco')
    assenta(cas,(s*.255,.375,.010),(0,0,-1),(-s*.45,1,0),ramo(-.110,-.075,.35,.36,1.6)+ramo(.045,-.045,-.10,.20,1.35,.8,((.45,.4,1),))+ramo(-.105,-.020,1.0,.16,-1.3,.8,()),'casco')
    assenta(cas,(s*.110,.420,-.215),(s,0,0),(0,1,0),ramo(-.095,-.095,1.15,.34,-1.55)+ramo(.030,-.085,.10,.19,1.35,.8,((.45,.4,1),)),'casco')
for c,k in PI.items():
    for z in(1,-1):f=lambda p,k=k:k.palma(p);assenta(f,k.mundo((.30,.0,z*.28)),k.B[0],k.B[1],ramo(-.052,-.050,.15,.215,1.5,.86,((.36,.42,1),(.60,.3,-1))),'pinca'+c)
fecha_ouro()
def pecas(p):
    yield 'corpo',corpo(p);yield 'casco',casco(p);yield 'perna',PF.d(p);yield 'junta',np.minimum(PJ.d(p),BJ.d(p));yield 'braco',BF.d(p);yield 'olho',olho(p);yield 'haste',haste(p);yield 'lingua',lingua_(p);yield 'craca',craca(p)
    for c,k in PI.items():yield 'palma'+c,k.palma(p);yield 'dedo'+c,k.dedo(p);yield 'dentep'+c,k.dente(p,0);yield 'dented'+c,k.dente(p,1)
def dist(p):
    d=dict(pecas(p));r=un(d['corpo'],d['haste'],.022);r=un(r,d['casco'],.009)
    for n,k in(('junta',.010),('perna',.003),('braco',.003),('craca',.003)):r=un(r,d[n],k)
    for c in'ED':r=un(r,un(un(d['palma'+c],d['dentep'+c],.005),un(d['dedo'+c],d['dented'+c],.005),.003),.003)
    return np.minimum(np.minimum(r,d['olho']),d['lingua'])
LO=V((-.62,-.02,-.36));HI=V((.52,.70,.62));lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('olho',);LUZ_=('olho',);PEDACO=90
# ---- pincelada: no casco corre do meio para a beirada
def fio(n,P):
    if n=='casco':a=np.arctan2(P[:,2]+.09,P[:,0]);r=np.linalg.norm((P-V((0,.46,-.05)))*V((1,1.2,1)),axis=1);return np.c_[a*9.,r*9.,a*0+.3]
    if n=='corpo' or n=='haste':return np.c_[P[:,0]*46+.8*np.sin(P[:,1]*20),P[:,1]*12,P[:,2]*48]
    if n[:5] in('palma','dedoE','dedoD'):q=PI[n[-1]].loc(P);return np.c_[q[:,0]*3.,q[:,1]*7.,q[:,2]*7.]
    return P*26.
def relevo(n,P):
    if n=='olho' or n=='lingua':return np.zeros(len(P))
    if n=='casco':k=ouro(P,'casco');d,_,i=cel(P,46.,7,.9);u=P[:,1]-beira(np.abs(P[:,0]),P[:,2]);k=np.where(u<.040,9.,k);return .0022*ss(1.6,.8,k)*(1-.35*ss(.7,.0,k))+.0011*ss(.30,.10,d)*(i<.40)*ss(1.8,2.6,k)+.0016*(ru(fio(n,P),1.,2.,3)-.5)+.0010*np.sin(np.arctan2(P[:,2]+.03,P[:,0])*46)*ss(.022,.004,np.abs(u-.012))
    if n=='craca':return .0010*np.sin(P[:,0]*900)*0+.0014*(ru(P,140.,1.,2)-.5)
    if n=='corpo':return .0012*(ru(P,70.,2.,3)-.5)+.0007*(ru(P,190.,4.,2)-.5)
    if n[:5]=='palma':k=ouro(P,'pinca'+n[-1]);return .0020*ss(1.6,.8,k)+.0016*(ru(P,60.,2.,3)-.5)+.0008*(ru(P,170.,4.,2)-.5)
    if n in('perna','braco'):i,t,d=(PF if n=='perna' else BF).acha(P);return .0012*np.sin(t*2*np.pi*5)*ss(.1,.4,t)*.5+.0012*(ru(P,90.,2.,3)-.5)
    return .0011*(ru(P,110.,2.,3)-.5)
def pinta(n,P,N):
    m=len(P);a=esp(P);r3=ru(P,34.,7.,3);cre=lambda:mix(mix(np.tile(hx('f3d59a'),(m,1)),'fff2cc',.7*ss(.45,.75,ru(P,40.,2.,3))),'d99a62',.6*ss(.50,.30,ru(P,22.,6.,3)))
    if n=='olho':return pinta_olho(P,N,OP)
    if n=='lingua':c=np.tile(hx('ee7a86'),(m,1));c=mix(c,'ffb4b0',.6*ss(.3,.9,N[:,1]));return mix(c,'b03a56',.6*ss(.006,.001,np.abs(P[:,0])))
    if n=='craca':
        c=cre();c=mix(c,'b7a08c',.5*ss(.4,.6,r3));q=np.min(np.stack([np.linalg.norm(P-X-n_*r*.95,axis=1)/r for X,n_,r in _cr],-1),-1);return mix(c,'4a2c3a',.85*ss(.55,.25,q))
    c=esmalte(P,N,fio(n,P),{'casco':.10,'corpo':.32,'haste':.28}.get(n,.12))
    if n=='casco':
        u=P[:,1]-beira(a[:,0],P[:,2]);d,_,i=cel(P,46.,7,.9);k=ouro(P,'casco');c=mix(c,'ffce8a',.75*ss(.26,.12,d)*(i<.30)*ss(1.8,2.6,k)*ss(.2,.7,N[:,1]+.3));c=mix(c,'8c1a30',.65*ss(.052,.030,u)*ss(.020,.030,u));c=mix(c,'f89048',.75*ss(.024,.006,u));c=mix(c,'ffdf9c',.60*ss(.010,.004,np.abs(u-.012)));c=mix(c,'ffa65a',.30*ss(.44,.53,P[:,1]));c=mix(c,'8a1f58',.30*ss(.34,.27,P[:,1])*ss(.45,.60,ru(P,12.,8.,3)));c=mix(c,'3f8fa8',.22*ss(.05,-.45,N[:,1]));c=doura(c,np.where(u<.040,9.,k),P)
        return mix(c,'5a1a38',.8*ss(-.002,-.010,u))
    if n=='corpo':
        w=ss(.212,.180,P[:,1]+.010*(r3-.5));b=cre();b=mix(b,'c06a3c',.75*ss(.0095,.003,gomo(a)));b=mix(b,'e8925a',.45*ss(.170,.205,P[:,1]));b=mix(b,'8a5a78',.50*ss(-.35,-.95,N[:,1]));c=c*(1-w[:,None])+b*w[:,None]
        f=np.exp(-((a[:,0]-.118)**2+(P[:,1]-.262)**2+(P[:,2]-.238)**2)/.036**2);c=mix(c,'ff9aa0',.50*f);d,_,i=cel(P,95.,3,.9);c=mix(c,'c8382c',.45*ss(.30,.16,d)*(i<.5)*ss(.10,.13,a[:,0])*(P[:,2]>.12)*(1-w))
        q=boca(P);dn=ss(.0035,-.0015,q);c=mix(c,'8a1f2c',.70*ss(.0075,.001,q)*(1-dn));c=mix(c,'3a0d1c',dn);sm=np.abs(P[:,1]-(BO[1]-.004+.0150*(np.minimum(a[:,0],.072)/.045)**2));c=mix(c,'8a1f2c',.75*ss(.0040,.0014,sm)*ss(.074,.066,a[:,0])*(P[:,2]>.2));return c*(.93+.12*r3)[:,None]
    if n=='haste':q=a-OE;e=q@OD;c=mix(c,'ffb36a',.70*ss(.004,.013,e)*(np.linalg.norm(q,axis=1)<.07));return c
    if n[:6]=='dentep' or n[:6]=='dented':return cre()
    if n[:5]=='palma' or n[:4]=='dedo':
        k=PI[n[-1]];q=k.loc(P);u,v=q[:,0],q[:,1];r=.030*(r3-.5)
        if n[:5]=='palma':w=ss(.52,.66,u)*ss(-.215,-.110,v+r*2);w=np.maximum(w,ss(.86,.95,u+r))
        else:w=ss(.60,.72,u)*ss(.285,.200,v+r*2);w=np.maximum(w,ss(.86,.95,u+r))
        c=mix(c,'a81f30',.40*ss(.20,.02,u));c=c*(1-w[:,None])+cre()*w[:,None];c=mix(c,'c05a34',.60*np.exp(-((w-.35)/.22)**2))
        return doura(c,ouro(P,'pinca'+n[-1]),P,1-w*.9) if n[:5]=='palma' else c
    if n=='junta':c=cre();c=mix(c,'e08848',.55);return mix(c,'7a2a2c',.45*ss(.0,-.7,N[:,1]))
    F=PF if n=='perna' else BF;i,t,_=F.acha(P);c=mix(c,'7c1830',.60*ss(.16,.02,t));c=mix(c,'ffd694',.80*ss(.80,.88,t)*ss(1.02,.95,t)*np.array([x.get('t')!='unha' for x in F.info])[i]);c=mix(c,'b8302a',.5*ss(.035,.012,np.abs(t-.78)))
    un_=np.array([x.get('t')=='unha' for x in F.info])[i];c=mix(c,'6a1226',.90*un_*ss(.42,.75,t+.10*(r3-.5)));return mix(c,'3a0a20',.6*un_*ss(.8,1.,t))
def rugo(n,X):return {'olho':.06,'casco':.34,'corpo':.46,'lingua':.25,'junta':.55,'craca':.85,'haste':.42}.get(n,.36 if n[:4] in('palm','dedo') else .42)+.16*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):
    k=ouro(X,'casco') if n=='casco' else ouro(X,'pinca'+n[-1]) if n[:5]=='palma' else np.full(len(X),9.);return C*np.where(k<1.05,.30,.12 if n=='olho' else .03)[:,None]
def chamas():return None
BOL=[((.330,.560,.120),.0270,'bo0'),((.372,.505,.085),.0105,'bo0'),((-.420,.300,.080),.0150,'bo1'),((-.455,.240,.020),.0095,'bo1'),((.470,.330,-.060),.0125,'bo2'),((.055,.330,.360),.0110,'bo3')]
def extra():return[bolhas(BOL)]
O=dict(base=(None,(0,0,0)),corpo=('base',(0,.250,0)))
for s,c in((1,'E'),(-1,'D')):O['ol'+c]=('corpo',(s*.082,.360,.178));b=BR[c];O['br'+c]=('corpo',b['S']);O['pu'+c]=('br'+c,b['E']);O['ga'+c]=('pu'+c,b['P']);O['de'+c]=('ga'+c,PI[c].ju)
for q in PERNAS:O[q['n']+'a']=('corpo',q['H']);O[q['n']+'b']=(q['n']+'a',q['K'])
for n,p_ in(('bo0',(.33,.54,.11)),('bo1',(-.43,.27,.05)),('bo2',(.47,.33,-.06)),('bo3',(.055,.33,.36))):O[n]=('base',p_)
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n=='olho':W[:,I['olE']]=P[:,0]>0;W[:,I['olD']]=P[:,0]<=0;return W
    if n=='haste':w=ss(.355,.395,P[:,1]);W[:,I['corpo']]=1-w;W[:,I['olE']]=w*(P[:,0]>0);W[:,I['olD']]=w*(P[:,0]<=0);return W
    if n in('perna','braco'):F=PF if n=='perna' else BF;i,_,_=F.acha(P);W[np.arange(len(P)),np.array([I[x['o']] for x in F.info])[i]]=1;return W
    if n=='junta':
        i1,t1,d1=PJ.acha(P);i2,t2,d2=BJ.acha(P);k=np.where(d1<d2,np.array([I[x['o']] for x in PJ.info])[i1],np.array([I[x['o']] for x in BJ.info])[i2]);t=np.where(d1<d2,t1,t2);pa=np.array(PAI)[k];w=ss(.15,.85,t);W[np.arange(len(P)),k]=w;W[np.arange(len(P)),pa]+=1-w;return W
    if n[:-1] in('palma','dentep'):W[:,I['ga'+n[-1]]]=1;return W
    if n[:-1] in('dedo','dented'):W[:,I['de'+n[-1]]]=1;return W
    W[:,I['corpo']]=1;return W
# ---- movimentos
def comuns(p,f,ab=(0,0),ol=1.):
    for k,(h,n) in enumerate(((0,1),(.35,1),(.7,1),(.5,2))):   # bolhas sobem e somem
        u=(n*f+h)%1.;p[f'bo{k}']=dict(t=(.018*np.sin(2*np.pi*(u*2+h)),-.16+.36*u,0),s=(max(.02,float(ss(.0,.22,u)*ss(1.,.86,u))),)*3)
    for c,s in(('E',1),('D',-1)):p['ol'+c]=dict(r=(ol*(3*sn(f,1,.1*s)),0,ol*s*(-2+3*sn(f,1,.25+.08*s))))
RE,RD=repouso(BR['E']),repouso(BR['D'])
def bra(p,xE,xD):braco_pose(p,BR['E'],xE);braco_pose(p,BR['D'],xD)
def gx(x,g=(0,0,0),ab=0.):   # gira toda a pose de um braço em volta do ombro
    R_=eu(g);y=x.copy()
    for k in(0,3,6,9):y[k:k+3]=R_@x[k:k+3]
    y[12]+=ab;return y
def pes(p,alvo):
    M=mundo_ossos({k:p[k] for k in('base','corpo') if k in p})
    for q in PERNAS:perna_ik(p,q,alvo(q),M=M)
ABRE=1   # sinal do giro que abre o dedo
def CLIPES():
    R={};t=np.linspace(0,3.2,49);ps=[]
    for f in t/3.2:
        p=dict(corpo=dict(t=(.007*sn(f,1,.1),-.006+.008*sn(f,2),0),r=(1.2*sn(f,2,.2),2.*sn(f,1,.3),2.2*sn(f,1,.05))));comuns(p,f);cl=max(0,sn(f,1,.02))**2*(.5+.5*sn(f,5))
        bra(p,gx(RE,(3*sn(f,1,.4),4*sn(f,1,.6),0),5+5*sn(f,2,.3)),gx(RD,(4*sn(f,2,.1),0,6*sn(f,1,.2)),8-20*cl));pes(p,lambda q:q['F']);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def anda(N,A_,er,beta,bal,inc):
        ps=[]
        for f in np.linspace(0,1,N):
            p=dict(corpo=dict(t=(bal*sn(f,1,.25),.006+.012*(A_/.16)*abs(sn(f,1)),0),r=(inc,0,bal*230*sn(f,1,.05))));comuns(p,f,ol=1.6);bra(p,gx(RE,(5*sn(f,2),0,4*sn(f,1)),6),gx(RD,(-inc*1.2+6*sn(f,2,.2),0,5*sn(f,1,.3)),8));pes(p,lambda q:passada(q,f,A_,er,beta,(q['i']*.25+(.5 if q['s']>0 else 0)+(.08 if q['i']%2 else 0))%1,.012));ps.append(p)
        ps[-1]=ps[0];return ps
    R['walk']=quadros(np.linspace(0,.6,25),anda(25,.200,.055,.55,.010,2),True);R['run']=quadros(np.linspace(0,.6,31),anda(31,.300,.090,.38,.014,6),True)
    # golpe: recolhe, abre a pinça grande e fecha com estalo na frente
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,26),.16,.24]);f=t/T_;C_=lambda l,z:curva([(0,z)]+l+[(1,z)],f)
    dE=lambda e1,e2,u,v,a:V([*nz(V(e1,float)),*nz(V(e2,float)),*u,*v,a],float)
    cD=dE((-.75,.30,-.55),(-.35,.85,-.30),(-.35,.80,-.45),(.80,.45,.20),34);gD=dE((-.10,.12,1),(.30,-.05,1),(.30,-.16,1),(1,.10,-.28),30);fD=gD.copy();fD[12]=-14;cE=dE((.8,.1,.5),(.6,.1,.8),(-.30,.25,.9),(.4,1,-.1),24);gE=dE((.75,.0,-.35),(.6,-.1,.7),(-.4,.1,.9),(.1,1,0),4)
    xD=C_([(p_,cD),(i_,gD),(i_+.07,fD),(.62,fD)],RD);xE=C_([(p_,cE),(i_,gE),(.60,gE)],RE);b=C_([(p_,(0,-.020,-.075)),(i_,(0,.022,.120)),(.58,(0,.004,.110))],(0,-.006,0));r=C_([(p_,(-9,-16,0)),(i_,(10,18,0)),(.58,(8,14,0))],(0,0,0));z=C_([(p_,(0,)),(i_,(1,)),(.60,(1,)),(.72,(.5,))],(0,))[:,0];ps=[]
    for k in range(len(t)):p=dict(corpo=dict(t=tuple(b[k]),r=tuple(r[k])));comuns(p,f[k],ol=1);bra(p,xE[k],xD[k]);pes(p,lambda q:q['F']+V((0,.030*np.sin(np.pi*z[k]) if q['i']==0 else 0,(.050 if q['i']==0 else .02 if q['i']==1 else 0)*z[k])));ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;hD=dE((-.35,.30,.9),(.45,.55,.75),(.35,.95,.10),(.6,-.2,.75),-8);hE=dE((.5,.35,.8),(-.2,.6,.8),(-.55,.80,.25),(-.6,-.4,.7),-6);b=C_([(.24,(0,-.040,-.075)),(.6,(0,-.015,-.03))],(0,-.006,0));r=C_([(.24,(-15,10,7)),(.6,(4,-3,-2))],(0,0,0));xD=C_([(.24,hD),(.6,(hD+RD)/2)],RD);xE=C_([(.24,hE),(.6,(hE+RE)/2)],RE);e=C_([(.24,(1,)),(.6,(.35,))],(0,))[:,0];ps=[]
    for k in range(len(t)):
        p=dict(corpo=dict(t=tuple(b[k]),r=tuple(r[k])));comuns(p,f[k],ol=0)
        for c,s in(('E',1),('D',-1)):p['ol'+c]=dict(r=(-22*e[k],0,s*-10*e[k]))
        bra(p,xE[k],xD[k]);pes(p,lambda q:q['F']);ps.append(p)
    R['hit']=quadros(t,ps)
    # derrota: salta, vira de costas e encolhe as pernas
    t=np.linspace(0,.95,32);f=t/.95;q_=lambda l,z:curva([(0,z)]+l,f);vi=q_([(.14,(-10,)),(.55,(168,)),(.70,(186,)),(.84,(176,)),(1,(180,))],(0,))[:,0];pu=q_([(.12,(-.02,)),(.36,(.20,)),(.60,(.0,)),(.70,(.035,)),(.80,(0,)),(1,(0,))],(0,))[:,0];en=q_([(.2,(0,)),(.45,(.35,)),(.75,(.85,)),(1,(1,))],(0,))[:,0]
    mD=dE((-.9,.45,.35),(-.75,.65,.3),(-.55,.55,.65),(.5,.8,-.2),16);mE=dE((.9,.40,.45),(.75,.6,.35),(.35,.55,.75),(-.5,.8,-.3),14);xD=q_([(.3,(mD+RD)/2),(.75,mD),(1,mD)],RD);xE=q_([(.3,(mE+RE)/2),(.75,mE),(1,mE)],RE);ps=[]
    for k in range(len(t)):
        p=dict(base=dict(r=(0,0,float(vi[k]))),corpo=dict(r=(float(-10*en[k]),0,0)));comuns(p,f[k]*.5,ol=0)
        for j in range(4):p[f'bo{j}']=dict(s=(max(.02,1-3*f[k]),)*3)
        for c,s in(('E',1),('D',-1)):p['ol'+c]=dict(r=(14*en[k],0,s*-16*en[k]))
        bra(p,xE[k],xD[k])
        for q in PERNAS:h=.012*np.sin(9*f[k]+q['i']*1.7)*(1-f[k]);perna_ik(p,q,q['F']*(1-en[k])+(q['H']+q['r']*(.095+.01*q['i'])+V((0,-.135+h+.012*(q['i']%2),0)))*en[k],local=True)
        ps.append(p)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));al=[np.percentile(pele(mundo_ossos(p),sub)[:,1],.4) for p in ps]
    for p,v,u in zip(ps,al,pu):p['base']['t']=(0,float(-v+.004+max(u,0)),0)
    R['defeat']=quadros(t,ps);return R
if __name__=='__main__':roda()
