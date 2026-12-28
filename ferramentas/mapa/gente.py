# Pessoas da vila: volume (SDF) -> malha -> textura pintada -> GLB com um esqueleto comum.  uso: python3 gente.py saida.glb [nome...]
import numpy as np,json,struct,sys,cv2,xatlas,fast_simplification
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
OUT=sys.argv[1];V=np.array;f4='f4'
hx=lambda s:(V([int(s[i:i+2],16) for i in(0,2,4)])/255.)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
L=lambda p:np.sqrt((p*p).sum(-1))
_r=np.random.default_rng(5);_G=_r.random((32,32,32)).astype(f4)
def ru(p,f,o=0.,oc=1):
    s=0;a=1;w=0
    for k in range(oc):
        q=p*f+o+k*5.3;i=np.floor(q).astype(int);t=q-i;t=t*t*(3-2*t);r=0
        for dx in(0,1):
            for dy in(0,1):
                for dz in(0,1):r=r+_G[(i[...,0]+dx)&31,(i[...,1]+dy)&31,(i[...,2]+dz)&31]*np.abs(1-dx-t[...,0])*np.abs(1-dy-t[...,1])*np.abs(1-dz-t[...,2])
        s=s+a*r;w+=a;a*=.5;f=f*2.03
    return s/w
def caps(p,a,b,ra,rb=None):
    a=V(a,f4);b=V(b,f4);rb=ra if rb is None else rb;d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return L(p-a-t[...,None]*d)-(ra+(rb-ra)*t)
def eli(p,c,r):
    r=V(r,f4);q=p-V(c,f4);k0=L(q/r);k1=L(q/(r*r));return k0*(k0-1)/np.maximum(k1,1e-6)
def cx(p,c,h,r=.004,R=None):
    q=p-V(c,f4)
    if R is not None:q=q@V(R,f4)
    q=np.abs(q)-(V(h,f4)-r);return L(np.maximum(q,0))+np.minimum(q.max(-1),0)-r
def toro(p,c,R,r,ey=1.,ez=1.):
    q=p-V(c,f4);return np.hypot(np.hypot(q[...,0],q[...,2]/ez)-R,q[...,1]/ey)-r
def un(a,b,k):
    h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def rot(e,g):
    c,s=np.cos(np.radians(g)),np.sin(np.radians(g));return V({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[e])
# ---- esqueleto comum (altura 1, frente +z, esquerda dela +x) ----
OS=dict(quadril=(None,(0,.47,0)),coluna=('quadril',(0,.56,0)),peito=('coluna',(0,.66,0)),pescoco=('peito',(0,.775,-.004)),cabeca=('pescoco',(0,.812,0)))
for s,n in((1,'E'),(-1,'D')):
    OS['braco'+n]=('peito',(s*.098,.742,0));OS['ante'+n]=('braco'+n,(s*.158,.600,-.006));OS['mao'+n]=('ante'+n,(s*.196,.468,.018))
    OS['coxa'+n]=('quadril',(s*.050,.455,0));OS['canela'+n]=('coxa'+n,(s*.054,.258,.008));OS['pe'+n]=('canela'+n,(s*.056,.062,-.006))
OS['capa1']=('peito',(0,.735,-.055));OS['capa2']=('capa1',(0,.45,-.10));NO=list(OS);IO={n:i for i,n in enumerate(NO)};PO=V([OS[n][1] for n in NO])
OM,CO_,MA=V(OS['bracoE'][1]),V(OS['anteE'][1]),V(OS['maoE'][1])
PELE='e6ad86'
# ---- modelos: cada peça = (nome, distância). A cor e os ossos vêm do nome ----
def dobra(p,n,f,y0,y1,a,s=0.):  # pregas de tecido que abrem para baixo
    g=np.arctan2(p[...,0],p[...,2]);q=ru(p*V([1,.25,1],f4),9.,s)*2.2;return a*ss(y0,y1,p[...,1])*(np.sin(g*n+q+f)*.7+.3*np.sin(g*n*1.9+q*2+1))
def franja(p,comp=.86,e=1.,z=0.,meio=0.):  # cabelo repartido: mechas finas, sobrepostas, que descem dos dois lados do rosto
    c=9.
    for s in(1,-1):
        for k,(a,b,h,r) in enumerate(((.044,.066,comp,.0135),(.051,.072,comp+.030,.0125),(.036,.060,comp+.052,.0110),(.058,.0745,comp-.020,.0120),(.026,.050,comp+.072,.0085))):
            m=meio;pts=((m+s*(.003+.002*k),.9835-.001*k,.030-.004*k+z),(m+s*a*.62,.9665-.002*k,.0590-.005*k+z),(s*a*1.12,.945-.003*k,.0600-.007*k+z),(s*b,.912,.0440-.008*k+z),(s*(b+.002),(.912+h)/2,.0370-.008*k+z),(s*(b-.004),h,.0420-.006*k+z));c=un(c,mecha(p,pts,r*e),.0035)
    return c
def saia(p,y0,y1,r0,r1,ez=.85,n=9,a=.010,s=0.,fr=0.):
    y=p[...,1];t=np.clip((y0-y)/(y0-y1),0,1);z=p[...,2]-fr*t;r=np.hypot(p[...,0],z/ez);R=r0+(r1-r0)*t**.85+dobra(p,n,s,y0-.02,y1,a,s);k=(r-R)*ez*.93;return np.maximum(np.maximum(k,y-y0),y1+.006*np.sin(np.arctan2(p[...,0],z)*n+s)-y)
import rosto as RO
def cabeca(p,q,pele,sexo,idade=0):return RO.cabeca(p,q,sexo)
def maos(q):
    m=MA;d=eli(q,m+V((.004,-.022,.006)),(.0135,.024,.019));
    for k in range(4):b=m+V((.007,-.036,-.008+k*.0092));d=un(d,caps(q,b,b+V((-.004,-.022+.003*abs(k-1.4),.006)),.0056,.0046),.004)
    return un(d,caps(q,m+V((.0,-.014,.018)),m+V((-.004,-.034,.030)),.0062,.0050),.006)
def braco(q,r=(.036,.029,.022),k=1.):return un(caps(q,OM,CO_,r[0]*k,r[1]*k),caps(q,CO_,MA,r[1]*k,r[2]*k),.012)
def perna(q,r=.043):return un(caps(q,(.050,.46,0),(.054,.258,.008),r*1.18,r*.80),caps(q,(.054,.258,.008),(.056,.07,-.006),r*.80,r*.58),.015)
def bota(q,h=.20,r=.036):
    d=caps(q,(.0555,h,.002),(.056,.045,-.006),r*1.05,r*.88);d=un(d,caps(q,(.056,.030,-.012),(.064,.022,.066),.030,.024),.018);d=np.maximum(d,.0-q[...,1]);d=np.minimum(d,np.maximum(np.maximum(un(caps(q,(.056,.012,-.014),(.064,.010,.068),.034,.028),9,.01),q[...,1]-.012),-q[...,1]));return np.minimum(d,np.abs(np.maximum(caps(q,(.0555,h+.01,.002),(.0555,h-.03,.002),r*1.18),q[...,1]-h))-.0035) if h else d
def tronco(p,larg=1.,barriga=0.,busto=0.,k=0.):
    d=eli(p,(0,.69,-.004),(.094*larg+k,.085+k,.062+k));d=un(d,eli(p,(0,.575,0),(.074*larg+k,.085+k,.054+k)),.05);d=un(d,eli(p,(0,.485,-.004),(.084*larg+k,.062+k,.066+k)),.045);d=un(d,caps(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1),(.02,.762,-.006),OM-V((.008,.002,0)),.032+k,.035+k),.03)
    if barriga:d=un(d,eli(p,(0,.565,.032),(.082*larg+k,.085+k,.055+barriga+k)),.05)
    if busto:q=np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1);d=un(d,eli(q,(.034,.678,.040),(.034,.036,.030)),.025)
    return d
def mecha(p,pts,r):
    d=9.
    for i in range(len(pts)-1):d=np.minimum(d,caps(p,pts[i],pts[i+1],r*(1-.8*i/(len(pts)-1)),r*(1-.8*(i+1)/(len(pts)-1))+.0008))
    return d
def cabelo(p,ondas=1.):  # calota com fios em relevo
    g=np.arctan2(p[...,0],p[...,2]);d=eli(p,(0,.908,-.012),(.0775,.086,.083));return d-.0016*ondas*np.sin(g*17+ru(p,24.)*5)*ss(.99,.93,p[...,1])
FR=lambda p,y,z:np.maximum(-(p[...,2]-z),0)
def heroi(p,q):
    t=tronco(p,1.04);yield 'pele',cabeca(p,q,PELE,'m');yield 'pele_mao',maos(q)
    c=np.maximum(cabelo(p),np.minimum(np.maximum(p[...,2]-.030,.925-p[...,1]),.030+.5*(p[...,1]-.86)*0+p[...,2]-.030));c=np.maximum(cabelo(p),np.minimum(p[...,2]-.022,.928-p[...,1]+0*p[...,2]))
    c=np.maximum(c,.835-p[...,1]);
    for a,b,e in(((-.02,.982,.045),(.018,.968,.080),(.040,.932,.080)),((.0,.985,.040),(-.030,.968,.078),(-.050,.925,.070)),((.03,.978,.035),(.058,.955,.055),(.072,.910,.040)),((-.04,.978,.03),(-.066,.950,.045),(-.076,.900,.030)),((.0,.985,.0),(.02,1.000,.03),(.040,.985,.056)),((-.02,.985,-.03),(-.035,.985,-.06),(-.055,.950,-.092)),((.02,.980,-.04),(.045,.970,-.070),(.060,.930,-.090)),((.05,.93,-.05),(.07,.89,-.065),(.070,.845,-.075)),((-.05,.93,-.05),(-.07,.885,-.065),(-.072,.840,-.070)),((0,.92,-.08),(.01,.86,-.095),(-.01,.815,-.095)),((.03,.92,-.075),(.045,.86,-.085),(.035,.82,-.09)),((-.03,.92,-.075),(-.04,.86,-.09),(-.045,.82,-.085))):c=un(c,mecha(p,(a,b,e),.024),.012)
    yield 'cabelo',c
    yield 'tunica',np.minimum(un(t,9,.01),saia(p,.545,.335,.078,.118,.80,8,.007,1.))
    yield 'colete',np.maximum(np.maximum(tronco(p,1.04,k=.007),p[...,1]-.755),.500-p[...,1])
    yield 'manga',np.maximum(braco(q,(.040,.033,.022)),.545-q[...,1])
    b=caps(q,CO_+(MA-CO_)*.30,MA+V((0,.008,-.001)),.0350,.0290);yield 'bracal',b
    yield 'calca',perna(q);yield 'bota',bota(q,.215)
    yield 'cinto',np.maximum(tronco(p,1.04,k=.016),np.abs(p[...,1]-.515)-.013)
    yield 'ouro',np.minimum(cx(p,(0,.515,.078),(.019,.017,.006),.003),np.minimum(toro(p,(0,.752,.050),.012,.0045,1.,.6),eli(q,(.062,.752,.040),(.013,.013,.009))))
    # ombreira
    o=np.abs(eli(q,(.112,.752,-.002),(.050,.036,.050)))-.004;o=np.maximum(o,.735-q[...,1]);o=np.minimum(o,np.maximum(np.maximum(np.abs(eli(q,(.128,.730,-.002),(.046,.036,.049)))-.004,.710-q[...,1]),q[...,1]-.752));yield 'aco',o
    # capa: casca atrás, presa nos ombros
    y=p[...,1];h=np.clip((.765-y)/.655,0,1);g=np.arctan2(p[...,0],-(p[...,2]+.0));ra=.108+.085*h**.8+.013*h*np.sin(g*7+1.2*np.sin(y*9))+.004*np.sin(g*15);r=np.hypot(p[...,0]/1.12,(p[...,2]+.012)/.80);ca=np.abs(r-ra)*.80-.0055;ca=np.maximum(ca,np.maximum(y-.772,.105+.008*np.sin(g*9)-y));ca=np.maximum(ca,(np.abs(g)-(1.72-.42*h))*np.maximum(r,.02))
    go=np.minimum(toro(p,(0,.772,-.010),.066,.021,.80,.86),9);yield 'capa',un(ca,np.maximum(go,-(9)),.02)
    # espada na cinta
    a,b_=V((.112,.520,.055)),V((.150,.235,-.150));yield 'bainha',caps(p*V([1,1,1],f4),a,b_,.0135,.0095);dv=nz(a-b_);yield 'ouro',np.minimum(caps(p,a+dv*.010,a+dv*.013,.017),np.minimum(caps(p,a+dv*.020+V((.0,.012,-.032))*1.,a+dv*.020-V((.0,.012,-.032)),.0062),eli(p,a+dv*.098,(.012,.012,.012))));yield 'couro',caps(p,a+dv*.02,a+dv*.09,.0085)
def abadessa(p,q):
    yield 'pele',cabeca(p,q,'e8bd9c','f');yield 'pele_mao',maos(q)
    yield 'habito',un(tronco(p,.98,busto=1),saia(p,.60,.012,.068,.158,.86,10,.013,2.),.03)
    man=un(caps(q,OM,CO_,.040,.036),caps(q,CO_,MA+V((.0,.012,-.002)),.036,.048),.02);man=np.maximum(man,-caps(q,CO_+(MA-CO_)*.75,MA+V((.004,-.05,.01)),.030,.052));yield 'manga_h',man
    y=p[...,1];v=np.abs(eli(p,(0,.898,-.014),(.088,.094,.094)))-.005;v=np.maximum(v,p[...,2]-.040-.35*(y-.90));h=np.clip((.86-y)/.40,0,1);g=np.arctan2(p[...,0],-(p[...,2]));r=np.hypot(p[...,0],(p[...,2]+.006)/.86);w=np.abs(r-(.088+.060*h**.7+.008*h*np.sin(g*8)))*.86-.005;w=np.maximum(np.maximum(w,y-.88),.44+.010*np.sin(g*6)-y);w=np.maximum(w,(np.abs(g)-1.75)*np.maximum(r,.02));yield 'veu',un(v,w,.03)
    yield 'touca',np.maximum(np.minimum(np.abs(eli(p,(0,.893,.0),(.076,.088,.082)))-.004,np.maximum(eli(p,(0,.795,.006),(.074,.060,.066)),y-.838)),-eli(p,(0,.888,.085),(.050,.052,.060)))
    e=np.maximum(np.abs(np.abs(p[...,0]))-.034-.010*ss(.6,.1,y),np.maximum(np.minimum(un(tronco(p,.98,busto=1),saia(p,.60,.012,.068,.158,.86,10,.013,2.),.03),9)-.005,.045-y));e=np.maximum(e,np.maximum(-p[...,2]+.0,y-.735));yield 'estola',e
    yield 'cordao',np.maximum(tronco(p,.98,k=.010),np.abs(y-.548)-.008)
    c=V((0,.640,.096));yield 'ouro',np.minimum(cx(p,c,(.005,.026,.004),.002),cx(p,c+V((0,.007,0)),(.016,.005,.004),.002))
    m=MA*V((-1,1,1))+V((-.004,-.030,.020));yield 'madeira',caps(p,m*V((1,0,1))+V((0,.01,0)),m*V((1,0,1))+V((0,.93,0)),.0085,.0075);k=m*V((1,0,1))+V((0,.985,0));an=np.hypot(np.hypot(p[...,0]-k[0],p[...,1]-k[1])-.042,p[...,2]-k[2])-.0065;yield 'ouro',np.minimum(np.minimum(an,cx(p,k,(.0055,.040,.0045),.002)),np.minimum(cx(p,k,(.040,.0055,.0045),.002),caps(p,k-V((0,.075,0)),k-V((0,.045,0)),.012,.009)))
    yield 'bota',bota(q,.10)
def freira(p,q):
    for n,d in abadessa(p,q):
        if n=='madeira' or n=='ouro' and False:continue
        if n=='ouro':d=np.maximum(d,-.12-p[...,0])
        yield n,d
def aldeao(p,q):
    yield 'pele',cabeca(p,q,'d99c74','m');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(cabelo(p),np.minimum(p[...,2]-.026,9));c=np.maximum(c,.850-y);b=un(eli(p,(0,.838,.030),(.054,.046,.052)),eli(p,(0,.800,.058),(.030,.036,.022)),.03)-.0012*np.sin(p[...,0]*300+ru(p,30.)*5);b=np.maximum(b,-eli(p,(0,.888,.080),(.060,.034,.050)));b=np.maximum(b,-eli(p,(0,.849,.082),(.017,.0055,.020)));bg=caps(q,(.004,.8595,.080),(.034,.848,.062),.0075,.004);yield 'cabelo',np.minimum(un(c,b,.01),bg)
    ab=np.maximum(eli(p,(0,.930,-.006),(.128,.020,.122)),eli(p,(0,.928,-.006),(.150,.016,.140))*.9);ab=np.minimum(np.abs(y-(.936+.10*(p[...,0]**2)-.10*p[...,2]))-.0042,9);ab=np.maximum(ab,np.hypot(p[...,0],(p[...,2]+.004))-.135);co=un(eli(p,(0,.965,-.008),(.074,.050,.076)),9,.01);co=np.maximum(co,.932-y);co=np.maximum(co,-eli(p,(0,1.026,.0),(.018,.018,.050)));yield 'palha',np.maximum(un(ab,co,.012),-eli(p,(0,.900,-.004),(.069,.06,.074)));yield 'fita',np.maximum(np.abs(eli(p,(0,.965,-.008),(.078,.054,.080)))-.003,np.abs(y-.950)-.007)
    yield 'tunica',np.minimum(tronco(p,1.08,.012),saia(p,.545,.345,.086,.122,.82,9,.008,3.));yield 'manga',np.maximum(braco(q,(.042,.038,.034)),.545-q[...,1]);yield 'pele_mao',np.maximum(braco(q,(.03,.027,.020)),q[...,1]-.60)
    yield 'calca',perna(q);yield 'bota',bota(q,.17);yield 'cinto',np.maximum(tronco(p,1.08,.012,k=.012),np.abs(y-.520)-.011);yield 'ouro',cx(p,(0,.520,.092),(.014,.014,.005),.003)
    yield 'couro',np.minimum(un(cx(p,(-.108,.470,.020),(.020,.034,.032),.012),cx(p,(-.112,.488,.020),(.021,.018,.035),.010),.006),np.maximum(tronco(p,1.08,.012,k=.009),np.abs((p[...,0]*.75+(y-.62)*.66))-.010))
def cavalarico(p,q):  # tratador: boné de couro, camisa arregaçada, lenço, avental de couro e corda a tiracolo
    yield 'pele',cabeca(p,q,'e8b08c','m');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(cabelo(p,1.2),np.minimum(p[...,2]-.030,.930-y));c=np.maximum(c,.846-y);c=un(c,np.minimum(caps(q,(.066,.892,.030),(.064,.852,.034),.012,.007),9),.008)
    for s,a in((1,.030),(1,.052),(-1,.018),(-1,.046)):c=un(c,mecha(p,((s*a,.950,.060),(s*a*1.15,.925,.078),(s*a*1.3,.905,.076)),.013),.008)
    bg=np.minimum(caps(q,(.004,.8600,.084),(.030,.856,.070),.0070,.0055),caps(q,(.030,.856,.070),(.040,.846,.062),.0055,.002));yield 'cabelo',np.minimum(np.maximum(c,y-.932+.5*np.maximum(p[...,2]-.055,0)),bg)
    bo=un(eli(p,(0,.962,-.012),(.090,.036,.094)),np.maximum(cabelo(p,0.),.930-y)-.004,.02);bo=np.maximum(bo,.930-y);ab=np.maximum(np.abs(y-.937+.35*np.maximum(p[...,2]-.075,0))-.0050,np.hypot(p[...,0]/1.05,p[...,2]-.050)-.074);ab=np.maximum(ab,.045-p[...,2]);yield 'boina',np.minimum(un(bo,ab,.008),eli(p,(0,.999,-.012),(.010,.007,.010)))
    yield 'tunica',np.minimum(tronco(p,1.10,.004),saia(p,.545,.420,.088,.110,.80,9,.005,3.))
    yield 'manga',np.maximum(braco(q,(.043,.041,.037)),.600-q[...,1]);yield 'manga',np.maximum(np.abs(braco(q,(.040,.040,.037)))-.0075,np.abs(q[...,1]-.604)-.012);yield 'pele_mao',np.maximum(braco(q,(.031,.028,.021)),q[...,1]-.62)
    yield 'bracal',np.maximum(braco(q,(.031,.030,.026)),np.abs(q[...,1]-(MA[1]+.034))-.026)
    le=un(toro(p,(0,.768,.004),.060,.017,.9,1.),eli(p,(0,.742,.066),(.034,.034,.016)),.02);yield 'laco',un(le,np.minimum(caps(p,(.004,.738,.078),(.026,.690,.086),.010,.004),caps(p,(-.004,.738,.078),(-.018,.694,.088),.010,.004)),.008)
    e=np.maximum(np.minimum(tronco(p,1.10,.004,k=.009),saia(p,.570,.215,.096,.140,.88,8,.006,2.)-.008),np.abs(p[...,0])-.052-.045*ss(.68,.56,y));e=np.maximum(np.maximum(e,.03-p[...,2]),np.maximum(y-.700,.220-y));yield 'avental',np.minimum(e,np.minimum(cx(p,(0,.440,.122),(.040,.030,.007),.006),9))
    yield 'cinto',np.maximum(tronco(p,1.10,.004,k=.014),np.abs(y-.532)-.012);yield 'ouro',cx(p,(0,.532,.092),(.016,.014,.006),.003)
    u=(p[...,0]*.80+(y-.655)*.60);l=p[...,0]*-.6+y*.8;t=tronco(p,1.10,.004,k=.017);ro=9.
    for k in range(3):ro=np.minimum(ro,np.hypot(t-.002*(k%2),u-.0175*k+.010+.0018*np.sin(l*40+k*2))-.0098+.0010*np.sin(l*300+u*260))
    yield 'cordao',np.maximum(ro,.505-y)
    yield 'calca',np.maximum(perna(q,.043),y-.450);yield 'bota',bota(q,.235,.040)
def tecela(p,q):  # tecelã: coque grisalho, óculos, xale cor de mostarda, avental bordado e novelo na mão
    yield 'pele',cabeca(p,q,'e6b494','f');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(cabelo(p,1.1),np.minimum(p[...,2]-.022,.942-y));c=np.maximum(c,.850-y);c=un(c,eli(p,(0,.985,-.040),(.040,.034,.040))-.002*np.sin(np.arctan2(p[...,0],p[...,2]+.04)*9+y*90),.010)
    for s in(1,-1):c=un(c,mecha(p,((0,.976,.046),(s*.040,.950,.066),(s*.068,.905,.046),(s*.072,.872,.020)),.017),.010)
    yield 'cabelo',c;yield 'fita',toro(p,(0,.966,-.034),.036,.0055)
    yield 'vestido',un(tronco(p,.98,busto=1),saia(p,.585,.045,.066,.170,.90,9,.013,2.),.03);yield 'blusa',np.maximum(braco(q,(.040,.037,.033)),.530-y);yield 'pele_mao',np.maximum(braco(q,(.027,.023,.018)),y-.57)
    g=np.arctan2(p[...,0],p[...,2]);h=np.clip((.79-y)/.17,0,1);rr=np.hypot(p[...,0],(p[...,2]+.004)/.82);x=np.abs(rr-(.060+.092*h**.62+.005*h*np.sin(g*9)))*.78-.0065;x=np.maximum(np.maximum(x,y-.792),.640-.070*np.cos(g+np.pi)-.030+.005*np.sin(g*24)-y);yield 'xale',np.maximum(x,-(np.maximum(np.abs(p[...,0])-.020-.30*np.maximum(.76-y,0),.0-p[...,2])));yield 'ouro',eli(p,(0,.752,.078),(.010,.010,.006))
    e=np.maximum(np.maximum(saia(p,.585,.105,.071,.168,.90,9,.013,2.)-.005,np.abs(p[...,0])-.058-.03*ss(.5,.2,y)),.02-p[...,2]);yield 'avental',np.minimum(e,np.maximum(tronco(p,.98,k=.009),np.abs(y-.572)-.011))
    k=MA+V((.004,-.066,.030));yield 'fruta',eli(p,k,(.036,.035,.036))-.0016*np.sin((p[...,0]-k[0])*300+(y-k[1])*220);yield 'bota',bota(q,.10,.030)
def marceneiro(p,q):  # marceneiro: careca, barba cheia, camisa xadrez arregaçada, avental, lápis na orelha e martelo
    yield 'pele',cabeca(p,q,'b87a54','m');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(np.maximum(cabelo(p),y-.915+.25*np.maximum(p[...,2]+.02,0)),p[...,2]-.022);c=np.maximum(c,.842-y);b=un(eli(p,(0,.832,.034),(.056,.048,.052)),eli(p,(0,.792,.056),(.038,.042,.028)),.03)-.0012*np.sin(p[...,0]*260+ru(p,30.)*5);b=np.maximum(b,-eli(p,(0,.890,.080),(.062,.034,.050)));b=np.maximum(b,-eli(p,(0,.849,.082),(.017,.0055,.020)));yield 'cabelo',np.minimum(un(c,b,.012),caps(q,(.004,.8600,.082),(.036,.847,.066),.0088,.005))
    yield 'pena',np.minimum(caps(p,(.076,.918,-.030),(.078,.905,.046),.0048),9)
    yield 'tunica',np.minimum(tronco(p,1.20,.022),saia(p,.545,.420,.098,.120,.86,9,.005,3.));yield 'manga',np.maximum(braco(q,(.049,.046,.041)),.600-y);yield 'manga',np.maximum(np.abs(braco(q,(.046,.046,.042)))-.0075,np.abs(y-.604)-.012);yield 'pele_mao',np.maximum(braco(q,(.037,.034,.024)),y-.62)
    e=np.maximum(np.minimum(tronco(p,1.20,.022,k=.009),saia(p,.570,.215,.104,.146,.90,8,.006,2.)-.008),np.abs(p[...,0])-.054-.047*ss(.68,.56,y));e=np.maximum(np.maximum(e,.03-p[...,2]),np.maximum(y-.705,.220-y));al=np.maximum(np.maximum(tronco(p,1.20,.022,k=.010),np.abs(np.abs(p[...,0])-.046-.25*np.maximum(y-.70,0))-.009),.690-y);yield 'avental',np.minimum(np.minimum(e,al),cx(p,(0,.440,.134),(.040,.030,.007),.006))
    yield 'cinto',np.maximum(tronco(p,1.20,.022,k=.015),np.abs(y-.532)-.012);yield 'ouro',cx(p,(0,.532,.104),(.016,.014,.006),.003)
    yield 'calca',np.maximum(perna(q,.047),y-.450);yield 'bota',bota(q,.17,.040)
    m=MA*V((-1,1,1))+V((-.004,-.032,.018));yield 'madeira',caps(p,m+V((0,.045,-.012)),m+V((0,-.155,.040)),.0095,.0110);k=m+V((0,-.165,.043));yield 'lamina',np.minimum(cx(p,k,(.013,.016,.036),.004),caps(p,k+V((0,0,.030)),k+V((0,0,.046)),.019))
def pescador(p,q):  # pescador do pântano: barba comprida grisalha, chapéu largo com musgo, casaco remendado, vara e cesto
    yield 'pele',cabeca(p,q,'cf9a78','m');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(np.maximum(cabelo(p,1.3),p[...,2]-.015),y-.930);c=np.maximum(c,.800+.02*np.sin(p[...,0]*90)-y);b=un(eli(p,(0,.830,.034),(.052,.044,.050)),eli(p,(0,.765,.066),(.036,.075,.026)),.035)-.0014*np.sin(p[...,0]*240+ru(p,26.)*6);b=np.maximum(b,-eli(p,(0,.890,.080),(.062,.036,.050)));b=np.maximum(b,-eli(p,(0,.849,.082),(.016,.005,.020)));yield 'cabelo',np.minimum(un(c,b,.010),caps(q,(.004,.8600,.083),(.042,.838,.066),.0085,.004))
    ra=np.hypot(p[...,0],p[...,2]+.004);ab=np.abs(y-(1.028-.72*ra+1.1*np.maximum(ra-.10,0)**2+.004*np.sin(np.arctan2(p[...,0],p[...,2])*5)))*.80-.0060;ab=np.maximum(ab,ra-.158);yield 'palha',np.maximum(un(ab,eli(p,(0,1.012,-.004),(.034,.020,.034)),.02),-eli(p,(0,.895,-.004),(.070,.075,.076)))
    yield 'musgo',np.maximum(np.abs(y-(1.036-.72*ra+1.1*np.maximum(ra-.10,0)**2))-.0085-.004*np.sin(p[...,0]*120)*np.sin(p[...,2]*130),np.maximum(ra-.150,.40-ru(p,15.,3.)*.72)*.6)
    co=un(tronco(p,1.14,.014),saia(p,.560,.235,.094,.142,.86,9,.011,4.),.03);yield 'tunica',co;yield 'manga',np.maximum(braco(q,(.044,.042,.042)),.492-y)
    yield 'couro',np.maximum(np.maximum(np.abs(tronco(p,1.14,.014,k=.010))-.006,np.abs(p[...,0]*-.75+(y-.63)*.66)-.0105),.515-y);yield 'cinto',np.maximum(tronco(p,1.14,.014,k=.012),np.abs(y-.535)-.012);yield 'ouro',cx(p,(0,.535,.096),(.015,.013,.006),.003)
    k=V((.128,.455,.010));l=y-k[1];f=np.hypot((p[...,0]-k[0])/.80,p[...,2]-k[2]);w=np.maximum(f-.052-.012*np.sin((l+.05)*22)-.002*np.sin(y*420)*np.sign(np.sin(np.arctan2(p[...,0]-k[0],p[...,2]-k[2])*12)),np.abs(l)-.058)*.85;yield 'bainha',np.minimum(w,np.maximum(f-.056,np.abs(l-.060)-.010)*.85)
    yield 'calca',perna(q,.043);yield 'bota',bota(q,.260,.042)
    m=MA*V((-1,1,1))+V((-.004,-.030,.020));z=m*V((1,0,1));yield 'madeira',np.minimum(caps(p,z+V((0,.012,0)),z+V((-.004,1.150,-.012)),.0095,.0052),caps(p,z+V((0,.36,0)),z+V((0,.50,0)),.0130))
def coroa_(k):  # um terço da coroa de Aldoria, com a quebra irregular nas duas pontas
    def f(p,q):
        x,y,z=p[...,0],p[...,1]-.45,p[...,2]+.03;r=np.hypot(x,z);g=np.arctan2(x,z);u=(g/6.28318*9+.5)%1-.5  # 9 florões
        rr=r-.165-.16*np.maximum(y,0);al=np.abs(u)*.1155  # distância lateral ao centro do florão
        cr=.062+.075*np.exp(-(u/.17)**2)+.020*np.exp(-((np.abs(u)-.5)/.10)**2);aro=np.maximum(np.maximum(np.abs(rr)-.0075,-.062-y),(y-cr)*.62)
        aro=np.maximum(aro,.0085-np.hypot(al,y-.066))  # furo no pé do florão
        a2=9.
        for yy,e in((-.058,.0125),(.034,.0095)):a2=np.minimum(a2,np.hypot(rr,y-yy)-e-.0018*np.sin(g*54+yy*900))
        ou=un(aro,a2,.006);ou=un(ou,np.sqrt((al)**2+(y-.146)**2+rr**2)-.0165,.008);ou=un(ou,np.sqrt((np.maximum(0,.5-np.abs(u))*.1155)**2+(y-.088)**2+rr**2)-.0100,.006)
        ou=un(ou,np.maximum(np.abs(np.hypot(al*.8,y+.012)-.0215)-.0035,np.abs(rr-.008)-.0055),.003)
        ge=np.sqrt((al/.0165)**2+((y+.012)/.0195)**2+((rr-.007)/.0110)**2);ge=(ge-1)*.0110
        # corte: cunha de 120 graus com borda quebrada
        c=(g-k*2.0944+3.14159)%6.28318-3.14159;zz=.055*np.sin(y*70+k)+.035*np.sin(y*190+k*2.+1.);ct=(np.abs(c+zz*np.sign(c)*.6)-1.0472+.012)*r
        yield 'ouro_c',np.maximum(ou,ct);yield 'gema',np.maximum(ge,ct)
    return f
def armadura(p,q):  # armadura vazia em exposição, elmo fechado
    y=p[...,1]
    for n,d in baldo(p,q):
        if n in('pele','cabelo','capa','lamina','couro','ouro_l'):continue
        if n=='pele_mao':yield 'manopla',maos(q)-.003;continue
        if n=='elmo':
            v=np.abs(eli(p,(0,.893,.004),(.083,.074,.100)))-.0065;v=np.maximum(np.maximum(v,y-.932),.020-p[...,2]);bico=caps(p,(0,.900,.090),(0,.850,.108),.020,.012);v=un(v,np.maximum(bico,-eli(p,(0,.89,.0),(.078,.08,.092))),.018)
            f=np.maximum(np.abs(y-.904)-.0052,np.maximum(np.abs(q[...,0]-.036)-.026,.03-p[...,2]));v=np.maximum(v,-f)
            for k in range(5):v=np.maximum(v,-caps(q,(.016+.011*k,.868-.004*k,.05),(.016+.011*k,.846-.002*k,.16),.0030))
            d=np.minimum(d,v);d=np.minimum(d,eli(q,(.084,.905,.004),(.010,.015,.015)));d=np.minimum(d,np.maximum(np.maximum(np.abs(eli(p,(0,.80,.0),(.070,.055,.068)))-.007,y-.830),.755-y));yield 'escuro',np.maximum(eli(p,(0,.905,-.004),(.077,.088,.085)),.80-y)
        yield n,d
    yield from espadao(p)
def colo(p,q,larg):  # peito e clavículas à mostra
    d=np.maximum(tronco(p,larg,k=-.002,busto=1),.66-p[...,1]);return un(d,caps(q,(.012,.7560,.036),(.075,.7660,.012),.0036,.0040),.010)
def alde_(p,q):
    y=p[...,1];yield 'pele',un(cabeca(p,q,'efc09c','f'),colo(p,q,.90),.012);yield 'pele_mao',maos(q)
    c=np.maximum(cabelo(p,.8),np.minimum(p[...,2]-.018,.935-y));c=np.maximum(c,.842-y)
    c=un(c,franja(p,.842),.006)
    tr=9.
    for k in range(9):t=k/8;o=V((.052+.030*np.sin(t*2.2),.835-.235*t,-.030+.095*ss(0,.35,V(t))+.012*np.sin(t*5)));tr=un(tr,eli(p,o,(.0185-.007*t,.0205,.0175-.006*t)),.004)
    yield 'cabelo',un(c,tr,.008);yield 'fita',eli(p,(.082,.600,.075),(.012,.008,.012))
    yield 'vestido',np.maximum(un(tronco(p,.90,busto=1),saia(p,.585,.050,.060,.168,.88,9,.014,1.),.03),y-.690)
    yield 'blusa',np.minimum(np.minimum(np.maximum(np.maximum(np.abs(tronco(p,.90,k=.005,busto=1))-.004,.690-y),y-.722-1.4*np.maximum(np.abs(p[...,0])-.045,0)-.25*np.maximum(-p[...,2],0)),np.maximum(np.abs(tronco(p,.90,k=.009,busto=1)+.0035*np.sin(np.arctan2(p[...,0],p[...,2])*46))-.0042,np.abs(y-.722-1.4*np.maximum(np.abs(p[...,0])-.045,0)-.25*np.maximum(-p[...,2],0))-.0075)),un(eli(q,OM+V((.010,-.020,0)),(.044,.046,.042)),np.maximum(braco(q,(.038,.034,.030)),.560-y),.02));yield 'pele_mao',np.maximum(braco(q,(.026,.022,.018)),y-.60)
    e=np.minimum(saia(p,.578,.115,.066,.166,.88,9,.014,1.),9)-.004;e=np.maximum(e,np.abs(p[...,0])-.058-.028*ss(.55,.2,y));e=np.maximum(e,.02-p[...,2]);yield 'avental',np.minimum(e,np.maximum(tronco(p,.90,k=.008),np.abs(y-.572)-.010))
    yield 'laco',np.minimum(np.minimum(eli(q,(.030,.578,-.068),(.028,.017,.010)),eli(p,(0,.576,-.068),(.010,.010,.012))),caps(q,(.006,.570,-.070),(.024,.480,-.092),.007,.009));yield 'bota',bota(q,.10,.030)
def mercador(p,q):
    yield 'pele',cabeca(p,q,'dfa380','m');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(np.maximum(cabelo(p),p[...,2]-.010),y-.905);c=np.maximum(c,.845-y);c=np.minimum(c,np.minimum(caps(q,(.003,.8600,.086),(.026,.855,.072),.0088,.0075),caps(q,(.026,.855,.072),(.048,.868,.062),.0075,.002)));c=np.minimum(c,eli(p,(0,.822,.060),(.012,.018,.010)));yield 'cabelo',c
    ch=un(eli(p,(0,.962,-.016),(.092,.038,.096)),np.maximum(cabelo(p,0.),.925-y)-.003,.02);yield 'boina',np.maximum(ch,.925-y);yield 'pena',mecha(p,((.068,.950,.030),(.094,1.005,-.010),(.100,1.045,-.070)),.0095)
    yield 'camisa',np.maximum(braco(q,(.044,.041,.036)),.500-y);t=tronco(p,1.16,.040);yield 'camisa',t
    v=np.minimum(tronco(p,1.16,.040,k=.007),saia(p,.545,.385,.094,.128,.92,8,.007,2.,.01));v=np.maximum(v,-(np.maximum(np.abs(p[...,0])-.022-.10*np.maximum(y-.60,0),.0-p[...,2])));yield 'gibao',v
    yield 'ouro',np.minimum(np.minimum(cx(p,(0,.530,.114),(.016,.014,.006),.003),np.minimum(eli(q,(.034,.640,.092),(.006,.006,.005)),eli(q,(.030,.590,.103),(.006,.006,.005)))),np.maximum(tronco(p,1.16,.040,k=.0105),np.abs(y-.690-.9*np.abs(p[...,0])+.0)-.0045)+0*y)
    yield 'cinto',np.maximum(tronco(p,1.16,.040,k=.013),np.abs(y-.530)-.012);yield 'calca',perna(q,.046);yield 'bota',bota(q,.19,.039)
    yield 'couro',un(eli(p,(.108,.470,.050),(.024,.030,.022)),caps(p,(.105,.500,.050),(.104,.512,.050),.010),.012)
def campones(p,q):
    yield 'pele',cabeca(p,q,'c98d66','f');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(cabelo(p),np.minimum(p[...,2]-.020,.945-y));c=np.maximum(c,.86-y);yield 'cabelo',un(c,np.minimum(mecha(p,((.0,.978,.050),(.045,.945,.066),(.066,.895,.050)),.017),mecha(p,((.0,.978,.050),(-.045,.945,.066),(-.066,.895,.050)),.017)),.01)
    yield 'vestido',un(tronco(p,.94,busto=1),saia(p,.59,.045,.064,.162,.88,8,.013,4.),.03);yield 'manga_v',np.maximum(braco(q,(.038,.034,.030)),.500-y)
    # xale com capuz caído
    g=np.arctan2(p[...,0],p[...,2]);h=np.clip((.80-y)/.20,0,1);r=np.hypot(p[...,0],(p[...,2]+.004)/.80);x=np.abs(r-(.066+.092*h**.62+.006*h*np.sin(g*9)))*.78-.007;x=np.maximum(np.maximum(x,y-.805),.600-.060*np.cos(g)+.006*np.sin(g*22)-y);x=un(x,toro(p,(0,.795,-.014),.062,.020,.9,.9),.02);yield 'xale',un(x,eli(p,(0,.770,-.070),(.062,.045,.030)),.02);yield 'ouro',eli(p,(0,.752,.078),(.012,.012,.008))
    e=np.maximum(np.maximum(saia(p,.585,.13,.069,.160,.88,8,.013,4.)-.004,np.abs(p[...,0])-.052-.02*ss(.5,.2,y)),.02-p[...,2]);yield 'avental',np.minimum(e,np.maximum(tronco(p,.94,k=.008),np.abs(y-.575)-.010))
    # cesto no braço
    k=MA+V((.002,-.118,.020));b=np.maximum(np.hypot(p[...,0]-k[0],(p[...,2]-k[2])/1.3)-(.036+.30*(y-k[1]+.02)*.6)-.0022*np.sin(y*420)*np.sign(np.sin(np.arctan2(p[...,0]-k[0],p[...,2]-k[2])*14)),np.abs(y-k[1])-.030);al=np.maximum(np.hypot(np.hypot((p[...,2]-k[2])/1.0,(y-k[1]-.020)/1.9)-.046,p[...,0]-k[0])-.0055,k[1]+.01-y);yield 'cesto',np.minimum(b,al)
    f=9.
    for i,(a,b_) in enumerate(((-.016,-.020),(.016,-.012),(-.012,.018),(.014,.026),(0,.002))):f=np.minimum(f,eli(p,k+V((a,.034,b_)),(.0165,.0155,.0165)))
    yield 'fruta',f;yield 'bota',bota(q,.10,.030)
def bruxa(p,q):
    y=p[...,1];d=cabeca(p,q,'c9c69c','f');d=un(d,caps(p,(0,.884,.070),(0,.862,.100),.0085,.0055),.010);d=un(d,caps(p,(0,.836,.050),(0,.822,.070),.012,.006),.012);yield 'pele',d;yield 'pele_mao',maos(q)
    c=np.maximum(cabelo(p,1.3),np.minimum(p[...,2]-.016,.940-y));c=np.maximum(c,.85-y)
    for s in(1,-1):
        for a,b,e in(((.055,.945,.030),(.078,.850,.036),(.070,.700,.062)),((.066,.930,-.010),(.094,.830,-.006),(.106,.680,.010)),((.050,.930,-.055),(.080,.820,-.070),(.090,.650,-.085)),((.018,.920,-.080),(.030,.800,-.105),(.034,.620,-.120))):c=un(c,mecha(p,[(s*u[0],u[1],u[2]) for u in(a,b,((b[0]+e[0])/2+.010,(b[1]+e[1])/2,(b[2]+e[2])/2),e)],.027),.012)
    yield 'cabelo',np.maximum(c,y-.938+.30*np.maximum(np.hypot(p[...,0],p[...,2])-.08,0))
    r=np.hypot(p[...,0],(p[...,2]+.006));ab=np.maximum(np.abs(y-(.945+.020*np.sin(np.arctan2(p[...,0],p[...,2])*2+.6)-.10*p[...,2]-.55*np.maximum(r-.09,0)**1.4))-.0052,r-.168-.006*np.sin(np.arctan2(p[...,0],p[...,2])*5));co=9.
    P_=[(0,.945,-.010),(.004,1.030,-.018),(.022,1.100,-.040),(.062,1.140,-.075),(.098,1.128,-.100)];R_=[.082,.056,.036,.020,.004]
    for i in range(4):co=un(co,caps(p,P_[i],P_[i+1],R_[i],R_[i+1]),.012)
    co=np.maximum(co,.938-y);yield 'chapeu',np.maximum(un(ab,co,.014),-eli(p,(0,.890,-.004),(.071,.066,.076)));yield 'fita',np.maximum(np.abs(np.hypot(p[...,0],p[...,2]+.012)-.074+.55*(y-.962))-.005,np.abs(y-.964)-.012);yield 'ouro',cx(p,(.0,.964,.068),(.016,.015,.006),.003)
    yield 'manto',un(tronco(p,.94,busto=1),saia(p,.60,.022,.066,.158,.88,9,.016,6.),.03)
    man=un(caps(q,OM,CO_,.041,.036),caps(q,CO_,MA+V((.0,.012,-.002)),.036,.052),.02);yield 'manga_b',np.maximum(man,-caps(q,CO_+(MA-CO_)*.75,MA+V((.004,-.05,.01)),.030,.056))
    g=np.arctan2(p[...,0],p[...,2]);h=np.clip((.79-y)/.20,0,1);x=np.abs(np.hypot(p[...,0],(p[...,2]+.004)/.80)-(.064+.092*h**.6+.007*h*np.sin(g*8)))*.78-.008;yield 'musgo',np.maximum(np.maximum(x,y-.79),.630-.030*np.cos(g)+.016*np.sin(g*13)+.010*np.sin(g*29)-y)
    yield 'cinto',np.maximum(tronco(p,.94,k=.011),np.abs(y-.560)-.012);yield 'ouro',cx(p,(0,.560,.074),(.015,.014,.006),.003)
    for i,(a,b) in enumerate(((.060,.046),(-.058,.050),(.030,.066))):yield ('pocao','pocao2','pocao')[i],un(eli(p,(a,.515,b+.022),(.016,.017,.015)),caps(p,(a,.515,b+.020),(a,.545,b+.012),.006),.006)
    m=MA*V((-1,1,1))+V((-.004,-.030,.020));w=lambda t:m*V((1,0,1))+V((.010*np.sin(t*9),.01+.93*t,.010*np.cos(t*7)));dm=9.
    for i in range(12):dm=np.minimum(dm,caps(p,w(i/12),w((i+1)/12),.0105,.0105))
    k=m*V((1,0,1))+V((0,1.0,0))
    for a in range(4):b=a*1.571+.4;dm=un(dm,mecha(p,(w(1.),k+V((np.cos(b)*.030,-.035,np.sin(b)*.030)),k+V((np.cos(b)*.036,.010,np.sin(b)*.036)),k+V((np.cos(b)*.014,.050,np.sin(b)*.014))),.011),.006)
    yield 'madeira',dm;u=np.abs(p-k.astype('f4'));yield 'cristal',np.maximum(u[...,0]*.75+u[...,2]*.75+u[...,1]*.42-.022,u[...,1]-.042);yield 'bota',bota(q,.10)
def espadao(p):
    y=p[...,1]
    # espadão cravado no chão, na mão direita
    m=MA*V((-1,1,1))+V((-.004,-.030,.020));w=m*V((1,0,1));yield 'lamina',np.maximum(np.maximum(np.abs(p[...,0]-w[0])-.024-.004*ss(.05,.3,y)+.030*ss(.06,.0,y),np.abs(p[...,2]-w[2])*1.0-.0065+.004*np.abs(p[...,0]-w[0])/.024),np.maximum(y-.40,.004-y));yield 'couro',caps(p,w+V((0,.405,0)),w+V((0,.520,0)),.0105);yield 'ouro_l',np.minimum(un(caps(p,w+V((-.070,.402,0)),w+V((.070,.402,0)),.0100),eli(p,w+V((0,.402,0)),(.020,.018,.016)),.006),eli(p,w+V((0,.538,0)),(.018,.018,.018)))
def guarda(p,q):yield from baldo(p,q)
def isolda(p,q):
    y=p[...,1];yield 'pele',cabeca(p,q,'f0c4a4','f');yield 'pele_mao',maos(q)
    c=np.maximum(cabelo(p,1.),np.minimum(p[...,2]-.018,.938-y));c=np.maximum(c,.842-y)
    c=un(c,franja(p,.760,1.05),.006)
    for a,b_ in((0,-.105),(.035,-.098),(-.035,-.098),(.062,-.078),(-.062,-.078)):c=un(c,mecha(p,((a*.8,.940,-.070),(a*1.1,.850,b_),(a*1.2+.01,.740,b_-.012),(a*1.3-.006,.640,b_-.010),(a*1.1,.555,b_-.002)),.034),.014)
    yield 'cabelo',c
    ti=np.maximum(np.abs(eli(p,(0,.905,-.008),(.083,.092,.089)))-.0035,np.maximum(np.abs(y-.934-.10*p[...,2])-.0085,-.030-p[...,2]));yield 'ouro',un(ti,eli(p,(0,.948,.076),(.010,.018,.006)),.006)
    for s in(1,-1):  # asinhas da tiara
        d=9.
        for k in range(3):d=np.minimum(d,mecha(p,((s*.080,.925-.012*k,.020-.010*k),(s*(.098),.945-.012*k,-.010-.012*k),(s*.108,.985-.026*k,-.050-.010*k)),.0095))
        yield 'ouro',d
    yield 'cristal',eli(p,(0,.950,.082),(.0065,.0085,.005))
    yield 'cota',np.minimum(tronco(p,.94,k=.002,busto=1),saia(p,.565,.360,.066,.122,.88,9,.009,2.))
    yield 'couraca',np.maximum(np.maximum(tronco(p,.95,k=.010,busto=1),y-.752),.570-y)
    f=np.maximum(np.abs(np.arctan2(np.abs(p[...,0]),p[...,2])-.75)*.09-.036,np.maximum(np.abs(np.minimum(tronco(p,.95,k=.014,busto=1),saia(p,.565,.430,.080,.116,.88,8,0,2.)))-.0045,np.maximum(y-.565,.440-y-.02*np.abs(p[...,0]))));yield 'couraca',f
    for dy,rx in((0,.047),(-.022,.043)):yield 'aco',np.maximum(np.abs(eli(q,(.108-dy*.25,.750+dy,-.002),(rx,.036,rx+.003)))-.004,.738+dy-q[...,1])
    yield 'manga',np.maximum(np.maximum(braco(q,(.034,.030,.026)),q[...,1]-.735),.60-q[...,1]);yield 'manopla',un(caps(q,CO_+(MA-CO_)*.08,MA+V((0,.010,-.001)),.031,.026),eli(q,CO_,(.030,.029,.032)),.008)
    yield 'greva',perna(q,.043);yield 'greva',np.minimum(bota(q,.23,.035),eli(q,(.054,.262,.020),(.034,.036,.030)))
    yield 'cinto',np.maximum(tronco(p,.95,k=.016,busto=1),np.abs(y-.562)-.010);yield 'ouro',np.minimum(cx(p,(0,.562,.072),(.016,.014,.006),.003),toro(p,(0,.752,-.004),.060,.0055,1.,.86))
    h=np.clip((.765-y)/.655,0,1);g=np.arctan2(p[...,0],-(p[...,2]));ra=.106+.080*h**.8+.013*h*np.sin(g*7+1.2*np.sin(y*9));r=np.hypot(p[...,0]/1.12,(p[...,2]+.012)/.80);ca=np.maximum(np.abs(r-ra)*.80-.0060,np.maximum(y-.752,.125+.008*np.sin(g*9)-y));yield 'capa',np.maximum(ca,(np.abs(g)-(1.45-.30*h))*np.maximum(r,.02))
    # alabarda com flâmula
    m=MA*V((-1,1,1))+V((-.004,-.030,.020));w=m*V((1,0,1));yield 'madeira',caps(p,w+V((0,.01,0)),w+V((0,.98,0)),.0085,.0080)
    u=p-w.astype('f4');l=np.maximum(np.abs(u[...,0])*.0+np.abs(u[...,2])-.0055,np.abs(u[...,0])-.030*np.clip((1.155-y)/.10,0,1)*np.clip((y-.965)/.05,0,1)**.6);l=np.maximum(l,np.maximum(y-1.155,.965-y));yield 'lamina_i',l
    yield 'ouro_l',np.maximum(np.hypot(u[...,0],u[...,2])-.0135,np.abs(y-.965)-.014)
    fl=np.maximum(np.abs(u[...,2]-.010*np.sin(u[...,0]*50))-.0045,np.maximum(np.maximum(u[...,0]*-1*-1-0,-.150-u[...,0]),np.abs(y-.885)-.045*(1+u[...,0]/.21)));yield 'flamula',fl
def morvane(p,q):
    y=p[...,1];yield 'pele',cabeca(p,q,'d6c2c0','m');yield 'pele_mao',maos(q)
    c=np.maximum(cabelo(p,1.2),np.minimum(p[...,2]-.020,.946-y));c=np.maximum(c,.842-y)
    for s in(1,-1):
        for a,b_,e in(((.060,.945,.020),(.080,.850,.016),(.078,.735,.040)),((.052,.930,-.050),(.082,.820,-.060),(.088,.700,-.070)),((.018,.920,-.080),(.030,.800,-.100),(.030,.670,-.112))):c=un(c,mecha(p,[(s*u[0],u[1],u[2]) for u in(a,b_,e)],.025),.012)
    b=un(eli(p,(0,.826,.056),(.026,.030,.024)),mecha(p,((0,.822,.066),(0,.785,.082),(.0,.735,.086)),.020),.012)-.002*np.sin(p[...,0]*300);b=np.maximum(b,-eli(p,(0,.849,.082),(.017,.0055,.020)));b=np.minimum(b,caps(q,(.005,.8595,.081),(.036,.846,.066),.0060,.003));yield 'cabelo',np.minimum(c,b)
    r=np.hypot(p[...,0],p[...,2]+.008);g=np.arctan2(p[...,0],p[...,2]+.008);k=np.abs(((g/6.2832*9)%1)-.5)*2;co=np.maximum(np.abs(r-.083-.10*(y-.945))-.0055,np.maximum(.935-y,y-(.962+.058*(1-k)**.9*-1*-1*(1)*(k<2)*(1-k*0)-.058*k*0)));co=np.maximum(np.abs(r-.083-.12*(y-.945))-.0055,np.maximum(.932-y,y-.960-.062*k));yield 'ouro',co
    for a in range(9):a_=(a+.5)/9*6.2832+3.1416/9*0;yield 'gema',eli(p,(np.sin(a_)*.092,.950,np.cos(a_)*.092-.008),(.0065,.0085,.0065))
    yield 'manto_m',np.minimum(tronco(p,1.10,.010,k=.002),saia(p,.60,.025,.076,.158,.88,9,.014,3.))
    co=np.maximum(np.maximum(tronco(p,1.12,.012,k=.012),y-.758),.560-y);yield 'couraca_m',co
    for dy,rx in((0,.060),(-.028,.054)):
        o=np.maximum(np.abs(eli(q,(.120-dy*.25,.752+dy,-.002),(rx,.044,rx+.004)))-.0045,.738+dy-q[...,1]);yield 'couraca_m',o
    for a,b_ in(((.130,.785,.0),(.175,.850,-.012)),((.150,.765,.030),(.205,.805,.036)),((.150,.765,-.032),(.205,.805,-.044))):yield 'couraca_m',mecha(q,(a,tuple((V(a)+V(b_))/2+V((0,.006,0))),b_),.017)
    yield 'manto_m',np.maximum(np.maximum(braco(q,(.038,.034,.030)),q[...,1]-.735),.56-q[...,1]);yield 'couraca_m',un(caps(q,CO_+(MA-CO_)*.08,MA+V((0,.010,-.001)),.037,.030),eli(q,CO_,(.035,.033,.037)),.008)
    yield 'cinto',np.maximum(tronco(p,1.12,.012,k=.019),np.abs(y-.552)-.013);yield 'ouro',cx(p,(0,.552,.098),(.022,.020,.007),.003);yield 'gema',eli(p,(0,.552,.105),(.009,.009,.005));yield 'bota',bota(q,.10)
    h=np.clip((.765-y)/.75,0,1);g2=np.arctan2(p[...,0],-(p[...,2]));ra=.122+.092*h**.8+.014*h*np.sin(g2*7+1.2*np.sin(y*9));r=np.hypot(p[...,0]/1.14,(p[...,2]+.012)/.82);ca=np.maximum(np.abs(r-ra)*.80-.0060,np.maximum(y-.765,.030+.010*np.sin(g2*9)-y));ca=np.maximum(ca,(np.abs(g2)-(1.70-.34*h))*np.maximum(r,.02))
    gl=np.maximum(np.maximum(np.abs(np.hypot(p[...,0],(p[...,2]+.006)/.92)-(.078+.34*np.maximum(y-.76,0)))-.0050,.755-y),np.maximum(y-(.885-.06*np.cos(g2*2)*0),(np.abs(g2)-1.75)*.08));yield 'capa',np.minimum(ca,gl)
    yield from espadao(p)
def baldo(p,q):
    y=p[...,1];yield 'pele',cabeca(p,q,'e0a884','m');yield 'pele_mao',maos(q)
    b=un(eli(p,(0,.832,.036),(.044,.036,.046)),eli(p,(0,.800,.058),(.024,.030,.018)),.02)-.0012*np.sin(p[...,0]*280+ru(p,30.)*5);b=np.maximum(b,-eli(p,(0,.888,.080),(.060,.036,.050)));b=np.maximum(b,-eli(p,(0,.849,.082),(.017,.0055,.020)));yield 'cabelo',np.minimum(b,un(caps(q,(.004,.8595,.081),(.036,.850,.066),.0085,.006),caps(q,(.036,.850,.066),(.058,.862,.050),.006,.002),.006))
    # elmo aberto com crista
    e=np.abs(eli(p,(0,.905,-.006),(.084,.096,.092)))-.006;e=np.maximum(e,.812-y);ab=np.maximum(np.maximum(np.abs(p[...,0])-.050-.10*np.maximum(y-.90,0),y-.928),-(p[...,2]-.02));e=np.maximum(e,-ab);e=np.minimum(e,np.maximum(np.abs(eli(p,(0,.905,-.004),(.092,.103,.099)))-.004,np.abs(y-.934)-.010));e=np.minimum(e,np.maximum(np.maximum(np.abs(p[...,0])-.006,np.abs(eli(p,(0,.905,-.006),(.090,.106,.101)))-.007),.93-y));yield 'elmo',e
    c=9.
    for k in range(15):t=k/14;a_=1.15+2.05*t;c=un(c,eli(p,(0,.905+np.sin(a_)*(.122+.012*np.sin(t*3)),-.006+np.cos(a_)*.124),(.016-.004*t,.029,.027)),.014)
    yield 'pluma',c-.004*np.sin(y*260+p[...,2]*200)
    yield 'cota',np.minimum(tronco(p,1.16,.018,k=.002),saia(p,.545,.350,.092,.128,.86,8,.007,2.))
    co=np.maximum(np.maximum(tronco(p,1.18,.020,k=.013),y-.758),.548-y);co=un(co,np.maximum(np.maximum(eli(p,(0,.665,.030),(.100,.090,.070)),y-.755),.56-y),.03);yield 'couraca',co
    f=np.maximum(np.abs(np.abs(p[...,0])-.062)-.040,np.maximum(np.abs(np.minimum(tronco(p,1.18,.020,k=.016),saia(p,.545,.420,.106,.128,.86,8,.0,2.)))-.005,np.maximum(y-.545,.425-y)));yield 'couraca',f
    for dy,rx in((0,.060),(-.026,.055),(-.050,.050)):yield 'aco',np.maximum(np.abs(eli(q,(.122-dy*.25,.752+dy,-.002),(rx,.044,rx+.004)))-.0045,.738+dy-q[...,1])
    yield 'manopla',np.maximum(caps(q,OM+(CO_-OM)*.35,CO_,.041,.036),9*0-9);yield 'manopla',un(caps(q,CO_+(MA-CO_)*.12,MA+V((0,.010,-.001)),.038,.031),eli(q,CO_,(.036,.034,.038)),.008);yield 'manopla',np.minimum(np.abs(caps(q,CO_+(MA-CO_)*.62,CO_+(MA-CO_)*.72,.040,.043))-.003,9)
    yield 'greva',perna(q,.050);yield 'greva',np.minimum(bota(q,.23,.041),eli(q,(.054,.262,.024),(.040,.040,.034)))
    yield 'cinto',np.maximum(tronco(p,1.18,.020,k=.020),np.abs(y-.540)-.012);yield 'ouro',np.minimum(cx(p,(0,.540,.108),(.019,.017,.007),.003),np.minimum(toro(p,(0,.758,-.004),.074,.0065,1.,.85),np.maximum(np.abs(p[...,0])-.0055,np.maximum(np.maximum(tronco(p,1.18,.020,k=.017),eli(p,(0,.665,.030),(.106,.096,.076))*-1*-1),np.maximum(y-.75,.56-y)))))
    h=np.clip((.765-y)/.655,0,1);g=np.arctan2(p[...,0],-(p[...,2]));ra=.124+.080*h**.8+.013*h*np.sin(g*7+1.2*np.sin(y*9));r=np.hypot(p[...,0]/1.14,(p[...,2]+.012)/.82);ca=np.maximum(np.abs(r-ra)*.80-.0060,np.maximum(y-.765,.105+.008*np.sin(g*9)-y));yield 'capa',np.maximum(ca,(np.abs(g)-(1.62-.36*h))*np.maximum(r,.02))
    yield from espadao(p)
    # escudo no braço esquerdo
    k=(CO_+MA)*.5+V((.046,-.030,.012));u=(p-k.astype('f4'))@V(rot('y',68)@rot('x',0),'f4');sx,sy,sz=u[...,0],u[...,1],u[...,2];lar=.092*(1-ss(-.02,-.150,sy)**1.5*.98);d=np.maximum(np.maximum(np.abs(sx)-lar,np.abs(sy+.015)-.128),np.abs(sz+1.9*sx*sx)-.0075);yield 'escudo',d;yield 'ouro_e',np.maximum(np.abs(np.maximum(np.abs(sx)-lar,np.abs(sy+.015)-.128))-.0075,np.abs(sz+1.9*sx*sx)-.0115)
MO=dict(coroa1=coroa_(0),coroa2=coroa_(1),coroa3=coroa_(2),tecela=tecela,marceneiro=marceneiro,pescador=pescador,cavalarico=cavalarico,armadura=armadura,freira=freira,isolda=isolda,morvane=morvane,guarda=guarda,baldo=baldo,bruxa=bruxa,heroi=heroi,abadessa=abadessa,aldeao=aldeao,alde_=alde_,mercador=mercador,campones=campones)
TECIDO={'tunica','manga','camisa','gibao','vestido','blusa','manga_v','manga_h','manga_b','habito','manto','manto_m','xale','avental','calca','veu','capa','colete','laco','estola'}
def fios(p):  # fios de cabelo e barba: listras finas que acompanham a cabeça e caem
    g=np.arctan2(p[...,0],p[...,2]+.012)*.085
    if RO.ATUAL in('alde_','jacira'):g=np.where((p[...,1]<.835)&(p[...,0]>.02),p[...,1]*.55+(p[...,0]-.062)*.75*np.where(np.sin(p[...,1]*214)>0,1,-1),g)
    w=ru(p*V([1,.6,1],f4),16.,3.)*.016+ru(p*V([1,.8,1],f4),48.,8.)*.0035;u=np.stack([(g+w)*1.,p[...,1]*.022,0*g+.1],-1)
    return (ru(u,430.,1.)-.5)*.6+(ru(u,1150.,4.)-.5)*.4
SOLTO={'alde_':(.835,34),'isolda':(.70,40),'iolanda':(.70,40),'campones':(.865,24),'heroi':(.86,26),'mensageiro':(.86,18),'ciro':(.86,22),'jacira':(.835,26),'tecela':(.87,26),'morvane':(.72,24),'marta':(.87,14),'cavalarico':(.87,14)}
_so={}
def soltos(q,p):  # fios finos que escapam do penteado
    if q not in _so:
        r=np.random.default_rng(sum(map(ord,q)));fim,n=SOLTO[q];l=[]
        for _ in range(n):
            a=r.uniform(-2.9,2.9);a=np.sign(a)*max(abs(a),.95);h=r.uniform(.915,.965);R_=.0795*np.sqrt(max(.05,1-((h-.908)/.090)**2))+.0015;x,z=np.sin(a)*R_,np.cos(a)*R_*1.04-.012;y1=r.uniform(fim,h-.045);b=r.uniform(.002,.011)
            pt=[(x*(1+0*t)+np.sin(a)*b*np.sin(t*2.6)+.0022*np.sin(t*7+a*5),h+(y1-h)*t,z+np.cos(a)*b*np.sin(t*2.6)+.0022*np.cos(t*6+a*3)) for t in np.linspace(0,1,6)];l.append((pt,r.uniform(.00055,.0010)))
        _so[q]=l
    d=np.full(p.shape[:-1],9.,f4)
    for pt,r in _so[q]:
        c=V(pt).mean(0);m=np.abs(p-c.astype(f4)).max(-1)<.09
        if m.any():
            pm=p[m];e=9.
            for i in range(5):e=np.minimum(e,caps(pm,pt[i],pt[i+1],r*(1-.13*i),r*(1-.13*(i+1))))
            d[m]=np.minimum(d[m],e)
        far=~m;d[far]=np.minimum(d[far],np.abs(p[far]-c.astype(f4)).max(-1)-.075)
    return d
def pecas(q,p):
    RO.ATUAL=q;Q=np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1);fo=None;fi=None
    for n,d in MO[q](p,Q):
        if n in TECIDO:
            if fo is None:a=ru(p*V([1.,.42,1.],f4),17.,2.);b=ru(p*V([1.,.55,1.],f4),39.,6.);fo=.0078*(1-np.sqrt((a*2-1)**2+.035)*2.1)+.0030*(1-np.sqrt((b*2-1)**2+.05)*2.)
            fc=fo*(1-.85*np.exp(-((p[...,1]-.535)/.030)**2));d=d-(np.clip(fc*.6,-.0008,.004)+(.0022 if n=='capa' else 0.) if n in('capa','veu','xale','avental','estola','laco') else fc*(.55 if n=='colete' else 1.))
        elif n in('cabelo','pluma'):
            if fi is None:fi=fios(p)
            d=d-fi*.0024
        yield n,d
    if HD and q in SOLTO:yield 'cabelo',soltos(q,p)
    if not q.startswith('coroa') and q!='armadura':yield 'olho',RO.olho(p,Q)
def junta_(ds,nm,k):
    d=ds[0]
    for n,e in zip(nm[1:],ds[1:]):d=np.minimum(d,e) if n=='olho' else un(d,e,k)
    return d
# ---- proporções: cabeça menor e pernas mais longas (7 cabeças de altura) ----
_ys=np.linspace(-.1,1.4,1501);_in=ss(.44,.50,_ys);_ca=ss(.775,.835,_ys);_in2=1.095*(1-_in)+.985*_in;_esc=_in2*(1-_ca)+.865*_ca;_yn=np.concatenate([[0],np.cumsum((_esc[1:]+_esc[:-1])/2*np.diff(_ys))]);_yn-=np.interp(0.,_ys,_yn);_sx=1-(1-.865)*_ca+.02*_in*(1-_ca)
def ida(P):y=P[...,1];k=np.interp(y,_ys,_sx);k=1-(1-k)*(1-ss(.150,.172,np.abs(P[...,0])));return np.stack([P[...,0]*k,np.interp(y,_ys,_yn),P[...,2]*k],-1)  # cajados e lanças, longe do corpo, continuam retos
def volta(P):y=np.interp(P[...,1],_yn,_ys);k=1/np.interp(y,_ys,_sx);return np.stack([P[...,0]*k,y,P[...,2]*k],-1)
# ---- ossos de cada peça ----
def pesos(nome,P):
    W=np.zeros((len(P),len(NO)));y=P[:,1];x=P[:,0];E=x>0
    def lados(f):
        for s,n in((1,'E'),(-1,'D')):f(E if s>0 else ~E,n)
    def tr(m=None):
        m=np.ones(len(P),bool) if m is None else m;a=ss(.50,.60,y);b=ss(.60,.70,y);c=ss(.765,.80,y);W[m,IO['quadril']]+=(1-a)[m];W[m,IO['coluna']]+=(a*(1-b))[m];W[m,IO['peito']]+=(b*(1-c))[m];W[m,IO['pescoco']]+=c[m]
    def pernas():
        k=ss(.42,.50,y)
        def f(m,n):
            j=ss(.285,.225,y);t=ss(.085,.050,y);W[m,IO['quadril']]+=k[m];W[m,IO['coxa'+n]]+=((1-k)*(1-j))[m];W[m,IO['canela'+n]]+=((1-k)*j*(1-t))[m];W[m,IO['pe'+n]]+=((1-k)*j*t)[m]
        lados(f)
    def bracos():
        q=P.copy();q[:,0]=np.abs(x);u=((q-OM)@(CO_-OM))/((CO_-OM)@(CO_-OM));v=((q-CO_)@(MA-CO_))/((MA-CO_)@(MA-CO_));a=ss(-.18,.22,u);j=ss(-.14,.16,v);h=ss(.90,1.08,v)
        def f(m,n):W[m,IO['peito']]+=(1-a)[m];W[m,IO['braco'+n]]+=(a*(1-j))[m];W[m,IO['ante'+n]]+=(a*j*(1-h))[m];W[m,IO['mao'+n]]+=(a*j*h)[m]
        lados(f)
    if nome in('olho','cabelo','elmo','escuro','pluma','chapeu','palha','fita','boina','pena','touca','capacete','lamp') and nome!='laco':
        c=ss(.800,.835,y);c=np.where(nome=='touca',ss(.80,.86,y),c);W[:,IO['cabeca']]=c;W[:,IO['peito']]=1-c
    elif nome=='pele':c=ss(.805,.832,y);d=ss(.755,.785,y);W[:,IO['cabeca']]=c;W[:,IO['pescoco']]=(1-c)*d;W[:,IO['peito']]=(1-c)*(1-d)
    elif nome in('pele_mao','manopla','manga','manga_b','manga_h','manga_v','bracal'):bracos()
    elif nome in('calca','bota','greva'):pernas()
    elif nome in('escudo','ouro_e'):W[:,IO['anteE']]=1
    elif nome in('lamina','ouro_l','lamina_i','flamula'):W[:,IO['maoD']]=1
    elif nome=='aco':
        q=ss(.735,.700,y)*.6;lados(lambda m,n:(W.__setitem__((m,IO['peito']),(.55-.0*q)[m]),W.__setitem__((m,IO['braco'+n]),(.45+0*q)[m])))
    elif nome=='capa':a=ss(.74,.56,y);b=ss(.52,.30,y);f=ss(.0,-.05,P[:,2])*0+1;W[:,IO['peito']]=1-a;W[:,IO['capa1']]=a*(1-b);W[:,IO['capa2']]=a*b
    elif nome=='veu':c=ss(.80,.88,y);a=ss(.72,.50,y);W[:,IO['cabeca']]=c;W[:,IO['peito']]=(1-c)*(1-a*.8);W[:,IO['capa1']]=(1-c)*a*.8
    elif nome in('madeira','cristal','lanterna','luz_l','picareta','vela','chama'):W[:,IO['maoD']]=1
    elif nome in('cesto','fruta','queijo','pao'):W[:,IO['anteE']]=1
    elif nome=='bainha':W[:,IO['quadril']]=1
    else:tr()
    if nome in('manto','manto_m','cota','tunica','gibao','habito','vestido','avental','estola','ouro','couro'): # a saia acompanha as coxas
        b=ss(.47,.20,y)*(1 if nome!='ouro' else 0);b=np.maximum(b,ss(.48,.38,y)*.55*(nome in('tunica','gibao','cota')));e=ss(-.05,.05,x);t=b*.62;c=ss(.26,.10,y)*.45;W*=(1-t)[:,None]
        for w,n in((e,'E'),(1-e,'D')):W[:,IO['coxa'+n]]+=t*w*(1-c);W[:,IO['canela'+n]]+=t*w*c
    if nome=='ouro':  # cajado
        m=(x<-.15)&(y>.80);W[m]=0;W[m,IO['maoD']]=1;m=(x>.09)&(y<.62)&(y>.4);W[m]=0;W[m,IO['quadril']]=1
    if nome=='couro':W[:]=0;tr();m=x<-.16;W[m]=0;W[m,IO['maoD']]=1
    return W/np.maximum(W.sum(1,keepdims=True),1e-9)
# ---- pintura ----
CB=dict(coroa1='c8902a',coroa2='c8902a',coroa3='c8902a',tecela='b9b2ac',marceneiro='3a2318',pescador='a8a49a',cavalarico='a04a1c',armadura='8f8a86',freira='7a5232',isolda='b98f56',morvane='1c1620',guarda='3a3440',baldo='8f8a86',bruxa='2f7a4e',heroi='5a3218',aldeao='7a4a24',alde_='c49a5a',mercador='4a3020',campones='2c1c16',abadessa='999999');PL=dict(coroa1='c8902a',coroa2='c8902a',coroa3='c8902a',tecela='e6b494',marceneiro='b87a54',pescador='cf9a78',cavalarico='e8b08c',armadura='e0a884',freira='f0c4a2',isolda='f0c4a4',morvane='d6c2c0',guarda='a89c98',baldo='e0a884',bruxa='c9c69c',heroi=PELE,abadessa='e8bd9c',aldeao='d99c74',alde_='efc09c',mercador='dfa380',campones='c98d66');OLH=dict(coroa1='c8902a',coroa2='c8902a',coroa3='c8902a',tecela='4a6a5a',marceneiro='4a2c18',pescador='5a7a8a',cavalarico='3a7a8a',armadura='4a6a8a',freira='4a7a4a',isolda='2f7fa8',morvane='d02818',guarda='c03828',baldo='4a6a8a',bruxa='b8c020',heroi='4a7a3a',abadessa='4a6a9a',aldeao='5a3a20',alde_='3a78b0',mercador='5a3a20',campones='4a2a18')
def mix(c,k,w):
    w=np.asarray(w,float)
    if not w.ndim:w=np.full(len(c),float(w))
    return mix_(c,k,w)
def mix_(c,k,w):k=hx(k) if isinstance(k,str) else k;return c*(1-w[:,None])+k*w[:,None]
EXPR='';HD=0;SERIO=set()
def pinta_olho(q,P,vc):
    RO.ATUAL=q;g=RO.par();x,y,z=P.T;ax=np.abs(x);R_=.0142*g['olh'];u=(ax-.0262+.0013*np.sign(x))/R_;v=(y-.8893)/R_;r=np.hypot(u,v);a=np.arctan2(v,u);c=np.tile(hx('ece6df'),(len(P),1));c=mix(c,'d8a8a0',.40*ss(.62,1.,np.abs(u)));c=mix(c,'b8aeb0',.45*ss(.10,.62,v))
    f1=ru(np.stack([np.cos(a)*3,np.sin(a)*3,r*1.2],-1),3.2,1.,3);f2=ru(np.stack([np.cos(a)*9,np.sin(a)*9,r*2.],-1),3.,5.,2);io=hx(OLH[q]);ir=np.tile(io,(len(P),1))*(.55+.95*f1+.35*(f2-.5))[:,None];ir=mix(ir,np.clip(io*1.9+.10,0,1),.55*ss(.38,.20,r)*f2);ir=mix(ir,io*.22,ss(.36,.47,r));ir=mix(ir,io*.35,.55*ss(-.05,.34,v));ir=mix(ir,'0a0606',ss(.215,.180,r))
    c=mix(c,ir,ss(.485,.450,r));return c
def pinta_pele(q,q0,nome,base,P,N):
    RO.ATUAL=q0;g=RO.par();x,y,z=P.T;ax=np.abs(x);n=len(P);b=hx(base);c=np.tile(b,(n,1));fem=g['lab']>1.05 and g['sob']<.8 or q0 in('abadessa','tecela','bruxa');verde=q0=='bruxa';esc=b.mean()<.62
    m1=ru(P,34.,1.,3);m2=ru(P,150.,2.,2);m3=ru(P,620.,5.,1);sangue='c8543c' if not esc else '9a3a26'
    if verde:sangue='8a9a50'
    c=c*(.93+.10*m1+.06*m2+.035*(m3-.5))[:,None];c=mix(c,sangue,.10*ss(.45,.75,m1))
    if nome=='pele_mao':c=mix(c,sangue,.20*ss(MA[1]-.02,MA[1]-.05,y));return np.clip(c,0,1)
    f=ss(.005,.03,z);G2=lambda cx_,cy_,sx,sy:np.exp(-(((ax-cx_)/sx)**2+((y-cy_)/sy)**2))
    c=mix(c,sangue,(.34 if fem else .24)*f*G2(.040,.8715,.0140,.0105));c=mix(c,sangue,.30*f*G2(0,.8685,.0085,.0070));c=mix(c,sangue,.16*f*G2(0,.8300,.012,.008));c=mix(c,sangue,.35*ss(.062,.070,ax)*(z<.02))
    c=mix(c,'8a5a5a' if not esc else '4a2620',(.24+.18*g['ida'])*f*G2(.0265,.8885,.0150,.0105))
    c=mix(c,'f8e4c8' if not esc else 'd0906a',.10*f*G2(0,.935,.03,.02))
    if g['ida']>.5:c=mix(c,'9a6a48',.22*ss(.62,.72,ru(P,75.,9.,2))*(g['ida']-.3))
    if q0 in('nair','ciro','alde_','cavalarico','mensageiro'):s_=ru(P,300.,3.,1);c=mix(c,'a8603a',.55*ss(.72,.82,s_)*f*np.exp(-(((ax-.025)/.022)**2+((y-.872)/.010)**2)))
    if not fem:c=mix(c,'5a4a48' if not esc else '1c100c',.20*f*ss(.868,.852,y)*ss(.815,.828,y)*(.6+.8*(m3-.2)))
    # lábios
    sy=.0026*g['sor'];lb=g['lab'];uu=np.clip(ax/.0172,0,1.2);yb=.8466+sy*uu**2;ab=.0042 if EXPR=='fala' else 0;ci=.0040*lb*(1-uu**2.2)*(1-.22*np.exp(-(ax/.0022)**2));bx=(.0052*lb+ab)*(1-uu**2.);dl=np.where(y>yb,y-yb-ci,yb-y-bx)
    co='b04a48' if fem else '9a5a4c'
    if esc:co='7e3a34' if fem else '6a342a'
    if verde:co='6a6a48'
    li=f*ss(.0009,-.0006,dl)*(uu<1.05)*(z>.05);c=mix(c,hx(co)*(.86+.28*ru(P*V([1,.2,1]),900.,2.,1))[:,None],li*(.88 if fem else .62));c=mix(c,'3a1414',f*.75*ss(.0011,.0003,np.abs(y-yb))*(ax<.0168)*(z>.05)*(EXPR!='fala'))
    if EXPR=='fala':
        d_=np.hypot(x/.0125,(y-.8450)/.0064);bo=f*ss(1.03,.93,d_)*(z>.04);c=mix(c,'2a0a0c',bo);c=mix(c,'a84a48',bo*ss(1.1,.8,np.hypot(x/.0092,(y-.8405)/.0030)));c=mix(c,'f2ebe0',bo*ss(.8474,.8480,y)*(ax<.0098))
    # cílios e linha d'água
    fe=RO.fenda(ax,y);u=(ax-.0268)/(.0142*g['olh']);cima=(y>.8893-.0008+.0011*u) if EXPR!='pisca' else np.zeros(n,bool);esp=.00105 if fem else .00060
    if EXPR!='pisca':
        c=mix(c,'1c0f0c',f*.95*cima*ss(esp*1.5,esp*.7,fe)*ss(-.0012,-.0002,fe)*(ax>.013)*(z>.03));c=mix(c,'c07a70',f*.6*~cima*ss(.0007,.0002,np.abs(fe)));c=mix(c,'4a2a22',f*.45*~cima*ss(.0006,.0002,np.abs(fe-.0009))*(u>-.2))
        if fem:
            w=np.abs((y-.8893)-.35*(ax-.0268-.0142*g['olh']*.80)-.0012);c=mix(c,'1c0f0c',f*.9*ss(.0011,.0004,w)*ss(.94,1.0,u)*ss(1.34,1.16,u))
        c=mix(c,'6a3a30',f*.40*ss(.0010,.0003,np.abs(fe-.0034*g['olh']))*cima*(np.abs(u)<.95))
        if fem and not verde:c=mix(c,'8a5058' if not esc else '4a2028',f*.24*cima*ss(.0052,.0010,fe)*(np.abs(u)<1.05))
    else:c=mix(c,'1c0f0c',f*.95*ss(.0011,.0004,np.abs(y-.8893+.0142*g['olh']*.215*np.sqrt(np.clip(1-u*u,0,1))+.0004))*(np.abs(u)<.99))
    # sobrancelhas em fios
    k=g['sob'];t=(ax-.0095)/.0335;ys_=.9040+(.0068 if fem else .0050)*np.sin(np.clip(t,0,1)*2.15)-(.0018)*np.clip(t,0,1);
    if q0 in('morvane','guarda','baldo'):ys_=ys_-.0030*(1-np.clip(t,0,1))
    gr=.0030*k**.7*(1-.70*np.clip(t,0,1)**1.6)*ss(-.05,.12,t);fio=ru(np.stack([(ax*.8-(y-ys_)*1.1),(y*.3+ax*.12),0*y],-1),900.,1.,1);sb=f*ss(1.25,.55,np.abs(y-ys_)/np.maximum(gr,1e-5))*(t>-.06)*(t<1.02)*(.45+.55*ss(.25,.50,fio))
    cs=hx('b8b2ac' if q0=='abadessa' else CB[q0]);cs=cs*(.72 if cs.mean()<.7 else .86);c=mix(c,cs,sb*(.80 if fem else .92))
    if 'oculos'=='oculos' and (q=='tecela' or q0 in OCULOS):
        d=np.minimum(np.abs(np.hypot(ax-.0272,(y-.8880)/.95)-.0180),np.maximum(np.abs(y-.8915),ax-.0098));d=np.minimum(d,np.maximum(np.abs(y-.8905),.0450-ax));c=mix(c,'b8842a',(z>-.01)*ss(.0014,.0007,d))
    return np.clip(c,0,1)
BASE_DE={};VAR={};OCULOS=set();FRISO={}  # moradores.py preenche: modelo de base, cores por peça, óculos e friso da capa
def pinta(q,nome,P,N):
    q0=q;q=BASE_DE.get(q,q);vc=VAR.get(q0,{})
    n=len(P);x,y,z=P.T;ax=np.abs(x);r1=ru(P,30.,1.,3);r2=ru(P,110.,2.,2);tec=.5+.5*np.sin(y*1500)*np.sin((x+z)*1500)
    if nome=='cordao' and q=='cavalarico':
        t=.5+.5*np.sin((x*-.6+y*.8)*300+(x*.8+(y-.655)*.6)*260);return mix(np.tile(hx('b8965e'),(n,1))*(.80+.30*r1+.1*r2)[:,None],'6a4a26',.6*ss(.55,1.,t))
    if q.startswith('coroa'):
        rr=np.hypot(x,z+.03);fo=ss(.0,.5,N[:,0]*x/rr+N[:,2]*(z+.03)/rr);yy=y-.45
        if nome=='gema':
            c=np.tile(hx({'coroa1':'d8203a','coroa2':'2a6ae8','coroa3':'1fae5a'}[q]),(n,1))*(.75+.5*r1)[:,None];return np.clip(mix(c,'ffffff',.75*ss(.80,.97,N[:,1]*.75+N[:,2]*.3+.35*np.abs(N[:,0])))+.10,0,1)
        c=np.tile(hx('dca032'),(n,1))*(.80+.30*r1)[:,None];c=mix(c,'8a5414',.55*(1-fo)*(np.abs(N[:,1])<.8));c=mix(c,'fff0a8',.60*ss(.25,.95,N[:,1]*.8+fo*.35));c=mix(c,'7a4410',.45*ss(.012,.0,np.abs(yy+.040))+.45*ss(.010,.0,np.abs(yy-.020)));g_=np.arctan2(x,z+.03);return np.clip(mix(c,'8a5414',.35*fo*(np.sin(g_*108)*np.sin(yy*330)>.45)*(np.abs(yy+.010)<.026)),0,1)
    if nome=='escuro':return np.tile(hx('08070a'),(n,1))
    base=dict(tunica={'marceneiro':'8a3428','pescador':'56684e','cavalarico':'e4d8bc','heroi':'e2d3ae','aldeao':'748c38'}.get(q,'888888'),colete='6b4226',manga={'marceneiro':'8a3428','pescador':'56684e','cavalarico':'e4d8bc','isolda':'2d5a78','heroi':'e2d3ae','aldeao':'748c38'}.get(q,'888888'),bracal='5a3620',calca={'cavalarico':'4c5a6a','heroi':'4a4238','aldeao':'6b5238','mercador':'5c4632','marceneiro':'4a4038','pescador':'5a4e40'}.get(q,'5a4a3a'),bota={'heroi':'4c2f1c','abadessa':'5a4030','mercador':'3a2a22','pescador':'33302c'}.get(q,'5e4028'),cinto='4a2c18',couro='7a4c28',bainha='54301c',ouro='e2ae3c',aco='aab4c0',capa={'baldo':'2c4478','isolda':'2d6a8f','morvane':'7a1230','guarda':'4a1c5c'}.get(q,'a81c40'),habito='f1ece2',manga_h='f1ece2',veu='3f7a62' if q=='freira' else '42568c',touca='fffdf8',estola='4a8a6a' if q=='freira' else '3f6fb5',cordao='d8b254',madeira='7a5230',palha='a8905a' if q=='pescador' else 'dcb560',fita={'tecela':'b8342c','aldeao':'8a3a2a','alde_':'c8344a','bruxa':'8a3a9a'}.get(q,'aa3333'),vestido={'tecela':'2f6670','alde_':'b4642c','campones':'8e4668'}.get(q,'888888'),manga_v='9c5274',blusa='f4ecda',avental='b08a58' if q=='marceneiro' else '7e4a26' if q=='cavalarico' else 'f3ead6',laco='b8342c' if q=='cavalarico' else 'f3ead6',gibao='41598f',camisa='efe4cc',boina='7a4a26' if q=='cavalarico' else '8c2f3c',pena='e8b030' if q=='marceneiro' else 'f3f0e6',xale='c8902e' if q=='tecela' else '6a5a8a',cesto='b8803c',fruta='c8322a',lamina_i='d4dee8',flamula='2f7fa8',gema='b050ff',manto_m='2c2038',couraca_m='4a4458',elmo='9aa6b4',couraca='94a0b0',manopla='8a96a6',greva='808c9c',lamina='c8d2dc',ouro_l='e2ae3c',ouro_e='e2ae3c',escudo='2f4f86',cota='6a7078',pluma='b8283a',chapeu='35204c',manto='402a5c',manga_b='402a5c',musgo='55683a',pocao='58e070',pocao2='c050e0',cristal='7dff9a',cabelo=CB[q0],pele=PL[q0],pele_mao=PL[q0]).get(nome,'888888');base=vc.get(nome,base)
    c=np.tile(hx(base),(n,1))
    if nome=='olho':return pinta_olho(q0,P,vc)
    if nome in('pele','pele_mao'):return pinta_pele(q,q0,nome,base,P,N)
    if nome=='cabelo':
        h=fios(P);c=c*(.80+.20*r1+.62*h)[:,None];c=mix(c,hx(base)*.5,.42*ss(-.02,-.36,h));return np.clip(mix(c,np.clip(hx(base)*1.7+.05,0,1),.38*ss(.05,.35,h)*ss(.0,.7,N[:,1])),0,1)
    if nome in('ouro','ouro_l','ouro_e'):return mix(c*(.75+.4*r1)[:,None],'fff2b0',.55*ss(.2,.9,N[:,1]*.7+N[:,2]*.3))
    if q=='guarda':base=dict(elmo='4a4456',couraca='423c50',manopla='3c3648',greva='38323f',aco='4a4456',pluma='7a2aa8',escudo='3a1a4c',cota='302c36',lamina='8a86a0').get(nome,base);c=np.tile(hx(base),(n,1))
    if q=='morvane' and nome=='lamina':base='6a5a8a';c=np.tile(hx(base),(n,1))
    if nome in('couraca','elmo','manopla','greva','lamina','couraca_m','lamina_i'):
        c=c*(.70+.36*r1+.14*r2)[:,None];c=mix(c,'f2f7ff',(.62 if q in('baldo','isolda','armadura') else .26)*ss(.30,.95,N[:,1]*.75+N[:,2]*.35));c=mix(c,'3a4250',.45*ss(.62,.80,ru(P,60.,5.,2))*ss(.2,-.5,N[:,1]))
        if nome in('couraca','aco','elmo','couraca_m','manopla','greva'):  # gravura, riscos e desgaste
            ri=ru(np.stack([x*22+y*9,y*420-x*160,z*22],-1),1.,3.,1);c=mix(c,'f4f8ff',.26*ss(.86,.93,ri));c=mix(c,'20262e',.34*ss(.13,.06,ri));c=mix(c,'5a4a3a',.22*ss(.60,.80,ru(P,34.,8.,2)))
            if nome in('couraca','couraca_m'):
                fx=ss(.0150,.0125,np.abs(y-.722))+ss(.0100,.0080,np.abs(y-.583));vi=np.sin(ax*210+1.7*np.sin(y*190))*np.sin(y*330+1.2*np.sin(ax*120));c=mix(c,'2a3038',.62*fx*ss(.10,.38,np.abs(vi)-.05)*(z>-.02));c=mix(c,'e8c060' if q!='guarda' else 'a878d8',.85*(ss(.0016,.0008,np.abs(np.abs(y-.722)-.0150))+ss(.0014,.0007,np.abs(np.abs(y-.583)-.0100)))*(z>-.02))
        if nome=='couraca':c=mix(c,'d8a83c',ss(.0045,.003,np.abs(y-.553))+ss(.0045,.003,np.abs(y-.430))*(z>0));c=mix(c,'5a6472',ss(.0030,.0015,np.abs(ax-.055-.03*np.sin(y*16)))*(y>.56)*(z>0)*.7)
        if nome=='elmo':c=mix(c,'d8a83c',ss(.013,.011,np.abs(y-.934))*(np.abs(z)<2))
        if nome in('manopla','greva'):c=mix(c,'4a5462',.6*ss(.0022,.001,np.abs(((y+.3*ax)%.052)-.026)))
        if nome=='couraca_m':c=mix(c,'c8963a',ss(.0045,.003,np.abs(y-.565)));c=mix(c,'b050ff',.9*(z>0)*(ss(.0040,.002,np.abs(np.hypot(x,y-.665)-.030))+ss(.0035,.0015,np.abs(ax-.035-.5*(y-.665)))*(np.abs(y-.665)<.05)))
        if nome=='couraca' and q=='isolda':c=mix(c,'2f7fa8',.9*(z>0)*(y>.60)*ss(.0035,.002,np.abs(ax-.42*(y-.612))))
        if nome=='lamina' and q=='morvane':c=mix(c,'c070ff',.9*ss(.010,.004,np.abs(x-(-.200)))*(y<.38))
        elif nome=='lamina':c=mix(c,'7a8696',.6*ss(.006,.003,np.abs(x-(-.200)))*(y<.36))
        return c
    if nome=='cota':h=np.sin(y*620)*np.sin((np.arctan2(x,z)*.1+ax*.0)*620);return mix(c*(.80+.25*r1)[:,None],'c8d0d8',.45*ss(.1,.8,h))
    if nome=='pluma':return c*(.78+.35*r1+.12*np.sin(y*300+z*240))[:,None]
    if nome=='escudo':
        c=c*(.80+.30*r1)[:,None];k=(CO_+MA)*.5+V((.046,-.030,.012));u=(P-k)@rot('y',68);a,b=u[:,0],u[:,1]+.0;t=np.minimum(np.maximum(np.abs(a)-.008,np.abs(b+.01)-.085),np.maximum(np.abs(b-.018)-.008,np.abs(a)-.060));c=mix(c,'f0e2b8',ss(.002,.0,t));return c
    if nome=='aco':
        c=c*(.72+.36*r1+.12*r2)[:,None];c=mix(c,'f4f8ff',.60*ss(.35,.95,N[:,1]*.8+N[:,2]*.3));return mix(c,'d8a83c',ss(.0055,.004,np.abs(y-.738))*(q=='heroi'))
    if nome in('madeira','bainha','cesto','palha'):
        fi=np.sin(y*(60 if nome!='palha' else 700)+x*(500 if nome!='palha' else 200)+ru(P,20.)*6);c=c*(.80+.25*r1+.12*fi)[:,None]
        if nome=='palha':c=mix(c,'8a6428',.5*ss(.4,1,np.sin(np.hypot(x,z)*900)))
        if nome=='cesto':c=mix(c,'6a4218',.45*ss(.2,.9,np.sin(y*420)*np.sign(np.sin(np.arctan2(x-.198,z-.038)*14))))
        return c
    if nome=='fruta' and q=='tecela':return mix(np.tile(hx('c23a5a'),(n,1))*(.85+.3*r1)[:,None],'f08aa0',.55*ss(.2,.9,np.sin((x-.198)*300+(y-.4)*220)))
    if nome=='fruta':k=ru(np.floor(P*30)/30,9.);c=mix(c,'e8a02c',(ru(P,14.,4.)>.52)*1.);return mix(c*(.85+.3*r1)[:,None],'fff0d0',.5*ss(.6,.95,N[:,1]))
    if nome in('bota','couro','cinto','colete','bracal'):
        c=c*(.72+.42*r1+.16*r2)[:,None];c=mix(c,hx(base)*1.7+.04,.30*ss(.55,.8,r1)*ss(-.2,.7,N[:,1]+.3))
        if nome=='colete':
            c=mix(c,'2a160c',ss(.0030,.0015,ax)*(z>0));l=ss(.0026,.0012,np.abs(((y*1.+ax*.9)%.034)-.017))*(ax<.020)*(z>0);c=mix(c,'e8d0a0',l);c=mix(c,'c89a4a',ss(.0035,.002,np.abs(y-.507)));c=mix(c,'3a2010',ss(.0022,.0012,np.abs(ax-.060-.03*np.sin(y*14)))*.7)
        if nome=='bracal':t=(y-MA[1])/(CO_[1]-MA[1]);c=mix(c,'c89a4a',ss(.03,.015,np.abs(t-.10))+ss(.03,.015,np.abs(t-.66)))
        if nome=='bota':c=mix(c,hx(base)*.45,ss(.013,.010,y));c=mix(c,'5a4a36',.45*ss(.10,.02,y)*ss(.35,.6,r1))
        return c
    if nome in('luz_l','chama','lamp'):return mix(np.tile(hx(base),(n,1)),'fffbe0',.6*ss(.2,.9,N[:,1]*.5+N[:,2]*.6))
    if nome in('lanterna','picareta','capacete','panela'):c=c*(.72+.36*r1+.12*r2)[:,None];return mix(c,'f2ead8',.40*ss(.35,.95,N[:,1]*.8+N[:,2]*.3))
    if nome in('queijo','pao'):
        c=c*(.86+.24*r1)[:,None];return mix(c,'fff2c0' if nome=='queijo' else 'f4d9a0',.45*ss(.3,.9,N[:,1])+.25*(nome=='pao')*ss(.5,.9,np.sin(y*260+x*120)))
    # tecidos
    if nome in('tunica','gibao','vestido','camisa','colete','manga','blusa','avental','xale','habito'):  # trama, costura e barra pespontada
        tr=np.sin(np.arctan2(x,z+.02)*420)*np.sin(y*1700);c=c*(1+.055*tr)[:,None];cl=np.clip(hx(base)*1.45+.10,0,1)
        if nome in('gibao','tunica','vestido'):po=ss(.0011,.0005,np.abs(ax-.0085))*(z>0)*(y>.60)*(np.sin(y*820)>-.2);c=mix(c,cl,.75*po);c=mix(c,hx(base)*.5,.45*ss(.0016,.0006,np.abs(ax-.0062))*(z>0)*(y>.60))
        if nome in('gibao','xale','colete'):c=mix(c,cl,.6*ss(.0011,.0005,np.abs(y-.742+.0*x))*(np.sin(np.arctan2(x,z)*190)>-.2))
    c=c*(.86+.20*r1+.07*tec+.05*r2)[:,None]
    if nome in('capa',):
        g=np.arctan2(x,-z);c=mix(c,'6a0c28' if q=='heroi' else hx(base)*.5,.55*ss(.5,.95,.5-.5*np.sin(g*7+1.2*np.sin(y*9))));b=ss(.0,.0,y);bb={'morvane':.030,'isolda':.125}.get(q,.105)+.008*np.sin(g*9);c=mix(c,FRISO.get(q0,'e2ae3c'),ss(.030,.026,y-bb)*ss(.014,.018,y-bb)+ss(.010,.007,y-bb));h=np.clip((.765-y)/.655,0,1);c=mix(c,FRISO.get(q0,'e2ae3c'),ss(.055,.045,np.abs(np.abs(g)-(1.62-.42*h)))*(y<.74)*.9);c=mix(c,'5a1226',.0*y)
        if 1: # sol bordado
            d=np.hypot(x,y-.50);an=np.arctan2(x,y-.5);co=(q=='heroi')*(z<-.05)*np.maximum(ss(.0055,.003,np.abs(d-.052)),ss(.0,.012,.036+.020*np.abs(np.cos(an*4))-d)*ss(.012,.018,d)*(np.cos(an*8)>-.2));c=mix(c,'e2ae3c',co*.95)
        return c
    if nome in('habito','manga_h'):
        c=mix(c,'c9bfd8',.35*ss(.5,.95,.5-.5*np.sin(np.arctan2(x,z)*10+ru(P*V([1,.25,1]),9.,2.)*2.2+2)))
        if nome=='habito':c=mix(c,'4a8a6a' if q=='freira' else '3f6fb5',ss(.050,.046,y)*ss(.022,.026,y));c=mix(c,'e2ae3c',ss(.003,.0015,np.abs(y-.054))+ss(.003,.0015,np.abs(y-.020)))
        else:c=mix(c,'e2ae3c',ss(MA[1]+.014,MA[1]+.010,y))
    if nome=='estola':
        c=mix(c,'e2ae3c',ss(.004,.002,np.abs(ax-.029-.010*ss(.6,.1,y)))+ss(.004,.002,np.abs(y-.062)));d=np.minimum(np.maximum(ax-.004,np.abs(y-.16)-.030),np.maximum(ax-.018,np.abs(y-.170)-.004));c=mix(c,'f4d878',ss(.0015,.0,d))
    if nome=='veu':c=mix(c,'e2ae3c',ss(.0045,.0025,np.abs(y-.464-.010*np.sin(np.arctan2(x,-z)*6)))*.95);c=mix(c,'2c3a68' if q!='freira' else '2a5a46',.45*ss(.4,.8,r1))
    if nome=='vestido':
        bo={'tecela':('e8c070','.'),'alde_':('f0c878','.'),'campones':('d8a8c0','.')}[q][0];c=mix(c,bo,.9*(ss(.004,.002,np.abs(y-.092))+ss(.0045,.002,np.abs(y-.112+.006*np.sin(np.arctan2(x,z)*60)))))
        if q=='alde_':c=mix(c,'4a2414',(y>.585)*(y<.70)*(z>0)*ss(.024,.021,ax+.0*(y))*.9);c=mix(c,'f4e4c0',(y>.590)*(y<.695)*(z>0)*(ax<.018)*ss(.0026,.0012,np.minimum(np.abs(((y+x*.9)%.026)-.013),np.abs(((y-x*.9)%.026)-.013))))
    if q in('cavalarico','marceneiro') and nome in('avental','boina'):
        c=c*(.82+.36*r1)[:,None];c=mix(c,'b07a48' if q=='cavalarico' else 'd8b888',.35*ss(.5,.8,ru(P,18.,4.,2)))
        if nome=='boina':return mix(c,'4a2a14',.8*ss(.0022,.001,np.abs((np.arctan2(x,z+.012)*6/np.pi+.5)%1-.5)*.03)*(y>.945))
        b=np.minimum(.052+.045*ss(.68,.56,y)-ax,y-.220);c=mix(c,'e0c090',ss(.0022,.001,np.abs(b-.009))*(np.sin(y*900+x*900)>-.3));c=mix(c,'4a2a14',.8*ss(.0025,.001,np.abs(np.maximum(ax-.036,np.abs(y-.440)-.026)))*(y<.48));return c
    if nome=='avental' and q=='tecela':
        for k,cc in((.150,'b8342c'),(.166,'2f6670'),(.206,'c8902e')):c=mix(c,cc,.9*ss(.0035,.002,np.abs(y-k)))
        c=mix(c,'b8342c',.9*ss(.0015,.0,np.abs(((x*40)%1-.5)/40)+np.abs(y-.186)-.010))
        return c
    if nome=='avental':c=mix(c,'b8433c' if q=='alde_' else '4a6a9a',.85*(ss(.003,.0015,np.abs(y-.145))+ss(.003,.0015,np.abs(y-.157))));c=mix(c,'c8bca0',.30*ss(.5,.95,.5-.5*np.sin(np.arctan2(x,z)*9+ru(P*V([1,.25,1]),9.,1.)*2.2+1)))
    if nome=='manto_m':g=np.arctan2(x,z);c=mix(c,'120c1a',.5*ss(.4,.95,.5-.5*np.sin(g*9+ru(P*V([1,.25,1]),9.,3.)*2.2+3)));c=mix(c,'c8963a',.95*(ss(.004,.002,np.abs(y-.070))+ss(.004,.002,np.abs(y-.052))));c=mix(c,'8a2a4a',.8*(z>0)*(y<.55)*ss(.040,.036,ax));c=mix(c,'c8963a',.9*(z>0)*(y<.55)*ss(.003,.0015,np.abs(ax-.040)))
    if nome=='gema':return mix(np.tile(hx(base),(n,1)),'ffffff',.5*ss(.3,.9,N[:,1]))
    if nome=='flamula':c=mix(c,'f0e2b8',.9*ss(.004,.002,np.abs(np.abs(y-.885)-.026)))
    if nome=='manto':g=np.arctan2(x,z);c=mix(c,'1e1230',.45*ss(.4,.95,.5-.5*np.sin(g*9+ru(P*V([1,.25,1]),9.,6.)*2.2+6)));c=mix(c,'7ae08a',.85*(ss(.004,.002,np.abs(y-.105))+ss(.004,.002,np.abs(np.hypot(((g*4)%1-.5)*.045,y-.135)-.013))));c=mix(c,'5a5238',.5*ss(.09,.02,y)*ss(.3,.6,r1))
    if nome=='manga_b':c=mix(c,'7ae08a',.8*ss(MA[1]+.018,MA[1]+.012,y))
    if nome=='chapeu' and q=='bruxa':c=mix(c,'6a4a8a',.35*ss(.4,.8,r1));c=mix(c,'8a7a50',(0. if HD else .6)*(ru(P,22.,3.)>.70)*(y>.99))
    if nome=='musgo':c=mix(c,'8a9a50',.6*ss(.45,.7,r1));c=mix(c,'34452a',.5*ss(.4,.9,np.sin(np.arctan2(x,z)*26)*np.sin(y*180)))
    if nome in('cristal','pocao','pocao2'):return mix(np.tile(hx(base),(n,1)),'ffffff',.5*ss(.3,.9,N[:,1]))
    if nome=='xale':g=np.arctan2(x,z);c=mix(c,'c8a8d8',.75*ss(.003,.0015,np.abs(y-.625+.060*np.cos(g))));c=mix(c,'e0cce8',.55*ss(.4,.7,np.sin(g*26)*np.sin(y*260))*(y<.72));
    if nome=='gibao':c=mix(c,'d8b050',.95*ss(.0045,.0025,np.abs(y-.394)));c=mix(c,'26365e',.45*ss(.3,.9,np.sin(x*180+y*180)*np.sin(x*180-y*180)))
    if nome=='tunica':
        bo='a0342c' if q=='heroi' else '36442f' if q=='pescador' else 'e0a868' if q=='marceneiro' else 'c8a850';y1=.335 if q=='heroi' else .345;c=mix(c,bo,ss(y1+.026,y1+.023,y)*ss(y1+.010,y1+.013,y))
        if q=='cavalarico':c=mix(c,'8a7450',ss(.004,.002,ax)*(y>.70)*(z>0))
        if q=='pescador':
            for a_,b_,w_,h_,cc in((.055,.40,.030,.032,'8a6a48'),(-.075,.60,.026,.024,'6a4a5a'),(-.030,.300,.028,.026,'7a7a58')):
                d=np.maximum(np.abs(x-a_)-w_,np.abs(y-b_)-h_);c=mix(c,cc,.9*(z>0)*ss(.001,-.001,d));c=mix(c,'e0d0a8',(z>0)*ss(.0022,.001,np.abs(d+.004))*(np.sin((x+y)*700)>0))
            c=mix(c,'2c3a2c',(z>0)*ss(.003,.0015,ax)*.9)
        if q=='aldeao':c=mix(c,'4a5c20' if q0==q else hx(base)*.6,ss(.004,.002,ax)*(y>.62)*(z>0));c=mix(c,'8a7a50',(ru(P,4.,9.)>.62)*(ru(P*V([1,1,1]),4.,2.)>.55)*.0)
    if nome in('tunica','manga') and q=='marceneiro':u=np.where(np.abs(N[:,0])>.75,z,x);c=mix(c,'2a1a1c',.55*(np.sin(u*190)>.2));c=mix(c,'2a1a1c',.55*(np.sin(y*190)>.2));c=mix(c,'e0b060',.6*ss(.95,.99,np.sin(u*190+2.2)))
    if nome=='manga' and q=='aldeao':c=mix(c,'c8a850',ss(.566,.562,y))
    return c
# ---- gera ----
LIM=((-.36,-.012,-.27),(.31,1.170,.20));ALVO=12000;H_=.0043;EXTRA_COR=None
def faz(q):
    f=MO[q];h=H_;lo,hi=map(V,LIM);xs=[np.arange(lo[i],hi[i],h,dtype=f4) for i in range(3)];S=[len(a) for a in xs];D=np.full(S,9.,f4)
    def campo(P):
        nomes=[];ds=[]
        for n,d in pecas(q,P):ds.append(d.astype(f4));nomes.append(n)
        return nomes,ds
    def dist(P):
        nm,ds=campo(P);return junta_(ds,nm,.0045)
    for i in range(0,S[1],24):
        G=np.stack(np.meshgrid(xs[0],xs[1][i:i+24],xs[2],indexing='ij'),-1);D[:,i:i+24]=dist(G)
    v,t,_,_=marching_cubes(D,0.,spacing=(h,)*3);v=v+lo;t=t[:,::-1]
    # tira ilhas pequenas
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
    nc,lb=connected_components(coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),(len(v),len(v))));ct=np.bincount(lb);ok=ct[lb]>60;t=t[ok[t[:,0]]]
    g=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);vol=(v[t[:,0]]*g).sum()
    if vol<0:t=t[:,::-1]
    # mais triângulos no rosto e nas mãos: simplifica em duas partes
    alvo=3200 if q.startswith('coroa') else ALVO;v2,t2=fast_simplification.simplify(v.astype(f4),t.astype('i4'),target_count=alvo,agg=4);v2=v2.astype(float)
    def grad(P,e=.0015):
        k=V([[1,-1,-1],[-1,-1,1],[-1,1,-1],[1,1,1]],f4);return nz(sum(k[i]*dist((P+k[i]*e).astype(f4))[:,None] for i in range(4)))
    n2=grad(v2);d=dist(v2.astype(f4));v2-=n2*np.clip(d,-.003,.003)[:,None]
    vm,idx,uv=xatlas.parametrize(v2.astype(f4),t2.astype('u4'));T=1024;P=v2[vm];
    at=xatlas.Atlas();at.add_mesh(v2.astype(f4),t2.astype('u4'));po=xatlas.PackOptions();po.resolution=T;po.padding=3;po.bilinear=True;at.generate(pack_options=po);vm,idx,uv=at[0];uv=uv.astype(float);P=v2[vm]
    # texels -> posição
    pos=np.zeros((T,T,3),f4);mk=np.zeros((T,T),bool);A=uv[idx]*T-.5;Pt=P[idx]
    for a,pt in zip(A,Pt):
        x0,y0=np.maximum(np.floor(a.min(0)).astype(int)-1,0);x1,y1=np.minimum(np.ceil(a.max(0)).astype(int)+2,T);gx,gy=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1));d0=a[1]-a[0];d1=a[2]-a[0];den=d0[0]*d1[1]-d0[1]*d1[0]
        if abs(den)<1e-9:continue
        qx,qy=gx-a[0,0],gy-a[0,1];b1=(qx*d1[1]-qy*d1[0])/den;b2=(d0[0]*qy-d0[1]*qx)/den;e=.02;w=(b1>=-e)&(b2>=-e)&(b1+b2<=1+e);jj,ii=gy[w],gx[w];pos[jj,ii]=pt[0]+b1[w][:,None]*(pt[1]-pt[0])+b2[w][:,None]*(pt[2]-pt[0]);mk[jj,ii]=True
    X=pos[mk].astype(f4);N=np.concatenate([grad(X[i:i+80000]) for i in range(0,len(X),80000)]);
    for _ in range(2):X=X-(N*np.clip(np.concatenate([dist(X[i:i+80000]) for i in range(0,len(X),80000)]),-.004,.004)[:,None]).astype(f4)
    def nome_de(X):
        nm=None;o=[]
        for i in range(0,len(X),80000):nm,ds=campo(X[i:i+80000]);o.append(np.argmin(np.stack(ds,-1),-1))
        return nm,np.concatenate(o)
    nm,ip=nome_de(X);C=np.zeros((len(X),3))
    
    for k in np.unique(ip):m=ip==k;C[m]=pinta(q,nm[k],X[m].astype(float),N[m])
    outras=[]
    for v_ in EXTRA_COR or []:
        c2=np.zeros((len(X),3))
        for k in np.unique(ip):m=ip==k;c2[m]=pinta(v_,nm[k],X[m].astype(float),N[m])
        outras.append(c2)
    # oclusão pelo próprio volume: mede o vazio ao longo da normal e em cone
    ao=np.zeros(len(X));w=0
    for e,pw in((.012,1.),(.03,.8),(.065,.6),(.12,.35)):
        for dv in(V((0,0,0)),V((.6,.3,0)),V((-.6,.3,0)),V((0,.3,.6)),V((0,.3,-.6))):
            dr=nz(N+dv);d=np.concatenate([dist((X[i:i+80000]+dr[i:i+80000]*e).astype(f4)) for i in range(0,len(X),80000)]);ao+=pw*np.clip(d/e,0,1);w+=pw
    ao=np.clip(ao/w*1.25,0,1);ch=ss(0,.25,X[:,1])*.25+.75;esc_=(V([.46,.36,.42])+(1-V([.46,.36,.42]))*ao[:,None])*ch[:,None]
    im=np.zeros((T,T,3));im[mk]=np.clip(C*esc_,0,1);inv=(~mk).astype('u1');_,lab=cv2.distanceTransformWithLabels(inv,cv2.DIST_L2,3,labelType=cv2.DIST_LABEL_PIXEL);mp=np.zeros(lab.max()+1,int);yy,xx=np.nonzero(mk);mp[lab[yy,xx]]=np.arange(len(yy));im=im[yy[mp[lab]],xx[mp[lab]]];outras=[(lambda i_:(i_.__setitem__(mk,np.clip(c2*esc_,0,1)),i_)[1])(np.zeros((T,T,3)))[yy[mp[lab]],xx[mp[lab]]] for c2 in outras]
    # pesos por vértice, suavizados na malha
    nm,iv=nome_de(v2.astype(f4));W=np.zeros((len(v2),len(NO)))
    for k in np.unique(iv):m=iv==k;W[m]=pesos(nm[k],v2[m])
    e=np.concatenate([t2[:,[0,1]],t2[:,[1,2]],t2[:,[2,0]]]);e=np.concatenate([e,e[:,::-1]]);dg=np.bincount(e[:,0],minlength=len(v2))[:,None]
    rig=np.isin(iv,[i for i,n in enumerate(nm) if n in('madeira','cesto','fruta','bainha','aco')])
    for _ in range(2):
        s=np.zeros_like(W);np.add.at(s,e[:,0],W[e[:,1]]);s/=np.maximum(dg,1);W=np.where(rig[:,None],W,.5*W+.5*s)
    W=W[vm];J=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,J,1);w/=w.sum(1,keepdims=True);N_=n2[vm]
    print(q,'tri',len(idx),'verts',len(P),flush=True);return dict(P=P,N=N_,UV=uv,I=idx,J=J,W=w,im=im,outras=outras)
def escreve(nomes,R,OUT,imgs=None):
    global PO
    POv=PO;novo=not any(q=='armadura' for q in nomes)
    if novo:
        PO=ida(POv)
        for q,m in zip(nomes,R):
            if q.startswith('coroa'):continue
            P=m['P'];e=1e-3;m['P']=ida(P);sy=(np.interp(P[:,1]+e,_ys,_yn)-np.interp(P[:,1]-e,_ys,_yn))/(2*e);k=np.interp(P[:,1],_ys,_sx);m['N']=nz(np.stack([m['N'][:,0]/k,m['N'][:,1]/sy,m['N'][:,2]/k],-1))
    bufs=[];bv=[];ac=[]
    def pb(x,al=None):o=sum(map(len,bufs));x+=b'\0'*(-len(x)%4);bufs.append(x);v=dict(buffer=0,byteOffset=o,byteLength=len(x));al and v.update(target=al);bv.append(v);return len(bv)-1
    def pa(x,ct,tp,nm=False,mm=False,al=34962):
        a=dict(bufferView=pb(x.tobytes(),al),componentType=ct,count=len(x) if x.ndim>1 else x.size,type=tp);nm and a.update(normalized=True);mm and a.update(min=x.min(0).tolist(),max=x.max(0).tolist());ac.append(a);return len(ac)-1
    nos=[];
    for n in NO:p=OS[n][0];nos.append(dict(name=n,translation=(PO[IO[n]]-(PO[IO[p]] if p else 0)).tolist(),children=[]))
    for n in NO:
        if OS[n][0]:nos[IO[OS[n][0]]]['children'].append(IO[n])
    for x in nos:
        if not x['children']:del x['children']
    ib=np.tile(np.eye(4),(len(NO),1,1));ib[:,3,:3]=-PO;ib=pa(ib.astype('<f4'),5126,'MAT4',al=None);ms=[];mt=[];tx=[];ig=[];raiz=[0]
    for k,(q,m) in enumerate(zip(nomes,R)):
        A=dict(POSITION=pa(m['P'].astype('<f4'),5126,'VEC3',mm=True),NORMAL=pa(np.c_[np.round(m['N']*127),0*m['N'][:,0]].astype('i1'),5120,'VEC3',True),TEXCOORD_0=pa((np.clip(m['UV'],0,1)*65535).astype('<u2'),5123,'VEC2',True),JOINTS_0=pa(m['J'].astype('u1'),5121,'VEC4'),WEIGHTS_0=pa(np.round(m['W']*255).astype('u1'),5121,'VEC4',True))
        bv[ac[A['NORMAL']]['bufferView']]['byteStride']=4
        ms.append(dict(name=q,primitives=[dict(attributes=A,indices=pa(m['I'].ravel().astype('<u2'),5123,'SCALAR',al=34963),material=k)]));mt.append(dict(name=q,pbrMetallicRoughness=dict(metallicFactor=0,roughnessFactor=.8,baseColorTexture=dict(index=k))));tx.append(dict(source=k,sampler=0));ig.append(dict(mimeType='image/jpeg',bufferView=pb(cv2.imencode('.jpg',(m['im'][...,::-1]*255+.5).astype('u1'),[1,90])[1].tobytes())));raiz.append(len(nos));nos.append(dict(name=q,mesh=k,skin=0))
    for k,x in enumerate(R[0]['outras']):ig.append(dict(mimeType='image/jpeg',bufferView=pb(cv2.imencode('.jpg',(x[...,::-1]*255+.5).astype('u1'),[1,88])[1].tobytes())));tx.append(dict(source=len(ig)-1,sampler=0));mt.append(dict(name='cor'+str(k+1),pbrMetallicRoughness=dict(metallicFactor=0,baseColorTexture=dict(index=len(tx)-1))));ms.append(dict(name='cor'+str(k+1),primitives=[{**ms[0]['primitives'][0],'material':len(mt)-1}]));raiz.append(len(nos));nos.append(dict(name='cor'+str(k+1),mesh=len(ms)-1,skin=0))
    J=dict(asset=dict(version='2.0',generator='gente.py'),scene=0,scenes=[dict(nodes=raiz)],nodes=nos,meshes=ms,skins=[dict(joints=list(range(len(NO))),inverseBindMatrices=ib)],materials=mt,textures=tx,images=ig,samplers=[dict(magFilter=9729,minFilter=9987)],accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))])
    x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,round((28+len(x)+len(y))/1e6,2),'MB')
if __name__=='__main__':
    nomes=sys.argv[2:] or list(MO)
    from multiprocessing import Pool
    with Pool(2) as pool:R=pool.map(faz,nomes,1)
    escreve(nomes,R,OUT)
