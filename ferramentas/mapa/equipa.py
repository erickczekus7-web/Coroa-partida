# Equipamentos do herói: cada peça é uma malha própria com o mesmo esqueleto das pessoas.  uso: python3 equipa.py pasta_de_saida [peça...]
import sys,os
_a=sys.argv[:];PASTA=_a[1];sys.argv=['gente.py','/tmp/_eq.glb']
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,_d);s=open(os.path.join(_d,'gente.py')).read();s=s[:s.index("if __name__=='__main__'")]
def _t(a,b):
    global s;assert a in s,a;s=s.replace(a,b)
_t("T=1024;P=v2[vm];","T=TEX(q);P=v2[vm];");_t("else ALVO;v2,t2","else TRI(q);v2,t2");_t("d=np.concatenate([dist((X[i:i+80000]+dr[i:i+80000]*e).astype(f4))","d=np.concatenate([np.minimum(dist((X[i:i+80000]+dr[i:i+80000]*e).astype(f4)),ref(q,(X[i:i+80000]+dr[i:i+80000]*e).astype(f4)))")
exec(s)
TEX=lambda q:{'base':512,'cabelo':256,'c':704,'h':448,'b':320,'k':576}.get(q[3:] if q[3:] in('base','cabelo') else q[3])
TRI=lambda q:{'base':3600,'cabelo':1900,'c':5600,'h':2600,'b':1500,'k':1700}.get(q[3:] if q[3:] in('base','cabelo') else q[3])
def ref(q,P):   # corpo por baixo, só para a sombra de contato
    if q in('eq_base',):return np.minimum(tronco(P,1.04,k=.006),9)
    if q[3]=='k':Q=np.concatenate([np.abs(P[...,:1]),P[...,1:]],-1);return np.minimum(np.minimum(tronco(P,1.04),perna(Q)),braco(Q))
    return np.full(P.shape[:-1],9.,f4)
esq=lambda p:np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)
def do_heroi(p,q,quer):
    for n,d in heroi(p,q):
        if n in quer:yield n,d
def bainha(p):
    for i,(n,d) in enumerate(heroi(p,esq(p))):
        if n in('bainha','couro') or n=='ouro' and i>10:yield n,(np.maximum(d,-.062-p[...,2]) if n=='bainha' else d)
def folha(p,b,u,n,l,w,g=.0032):   # folha: raiz, direção, normal
    b,u,n=V(b,float),nz(V(u,float)),nz(V(n,float));n=nz(n-u*(n@u));v=np.cross(u,n);q=p-b.astype(f4);a=q@u.astype(f4);c=q@v.astype(f4);h=q@n.astype(f4);t=np.clip(a/l,0,1);wd=w*np.sin(np.pi*np.clip(t,.0,1)**.72)+.0012;h=h+.22*l*t*t-.35*np.abs(c)*.6;return np.maximum(np.maximum(np.abs(c)-wd,np.abs(h)-g),np.abs(a-l/2)-l/2)*.75
CAB=lambda p,q:next(d for n,d in heroi(p,q) if n=='cabelo')
dentro=lambda p,k=0.:eli(p,(0,.902,-.008),(.079+k,.089+k,.086+k))
def elmo_(p,q,crista=True):
    y=p[...,1];e=np.abs(eli(p,(0,.905,-.006),(.0845,.096,.092)))-.006;e=np.maximum(e,.812-y);ab=np.maximum(np.maximum(np.abs(p[...,0])-.052-.10*np.maximum(y-.90,0),y-.926),-(p[...,2]-.02));e=np.maximum(e,-ab);e=np.minimum(e,np.maximum(np.abs(eli(p,(0,.905,-.004),(.0925,.104,.0995)))-.004,np.abs(y-.932)-.010))
    if crista:e=np.minimum(e,np.maximum(np.maximum(np.abs(p[...,0])-.006,np.abs(eli(p,(0,.905,-.006),(.090,.106,.101)))-.007),.93-y))
    return e
# ===== peças =====
def base(p,q):yield 'pele',cabeca(p,q,PELE,'m');yield 'pele_mao',maos(q)
def cabelo_(p,q):yield 'cabelo',CAB(p,q)
def c0(p,q):
    for n,d in do_heroi(p,q,('tunica','colete','manga','bracal','calca','cinto','ouro','aco','bainha','couro')):yield n,(np.maximum(d,-.062-p[...,2]) if n=='bainha' else d)
def c1(p,q):   # cota da guarda: malha de aço, tabardo azul com o sol de Aldoria
    y=p[...,1];t=np.minimum(tronco(p,1.07,k=.003),saia(p,.545,.315,.085,.122,.84,9,.007,1.));yield 'cota',t
    yield 'manga',np.maximum(braco(q,(.041,.036,.028)),.530-y);yield 'bracal',caps(q,CO_+(MA-CO_)*.26,MA+V((0,.008,-.001)),.0360,.0300)
    tb=np.minimum(tronco(p,1.07,k=.012),saia(p,.550,.285,.093,.130,.84,9,.006,1.));tb=np.maximum(np.maximum(tb,-(tb+.012)),np.maximum(np.abs(p[...,0])-.060-.018*ss(.55,.3,y)+.016*ss(.66,.76,y),np.maximum(y-.768,.285+.010*np.sin(p[...,0]*90)-y)));yield 'avental',tb
    for dy,rx in((0,.052),(-.024,.047)):yield 'aco',np.maximum(np.abs(eli(q,(.114-dy*.25,.752+dy,-.002),(rx,.038,rx+.003)))-.0042,.738+dy-y)
    yield 'cinto',np.maximum(tronco(p,1.07,k=.019),np.abs(y-.520)-.012);yield 'ouro',cx(p,(0,.520,.085),(.018,.016,.006),.003);yield 'calca',perna(q);yield from bainha(p)
def c2(p,q):   # armadura de placas de Aldoria
    for n,d in baldo(p,q):
        if n in('cota','couraca','aco','manopla','cinto'):yield n,d
        if n=='ouro':yield n,np.maximum(d,-.35+0*d)
    y=p[...,1];yield 'manopla',maos(q)-.0032;yield 'calca',perna(q,.0465);yield 'aco',np.maximum(np.abs(eli(q,(.128,.770,-.002),(.040,.030,.046)))-.0045,.768-y)
    for a in(-1,0,1):yield 'ouro',eli(q,(.150+.0*a,.764-.012*abs(a),.034*a),(.0055,.0055,.0055))
    yield from bainha(p)
def c3(p,q):   # manto do sábio
    y=p[...,1];ro=un(tronco(p,1.03,k=.005),saia(p,.60,.150,.080,.142,.88,9,.013,6.),.03);ab=np.maximum(np.maximum(np.abs(p[...,0])-.012-.10*np.maximum(.46-y,0),y-.47),.03-p[...,2]);yield 'manto',np.maximum(ro,-ab)
    man=un(caps(q,OM,CO_,.043,.037),caps(q,CO_,MA+V((0,.016,-.002)),.037,.056),.02);yield 'manga_b',np.maximum(man,-caps(q,CO_+(MA-CO_)*.70,MA+V((.004,-.05,.01)),.031,.060));yield 'manga',np.maximum(caps(q,CO_,MA+V((0,.010,0)),.027,.0225),9*0-9)
    g=np.arctan2(p[...,0],p[...,2]);h=np.clip((.795-y)/.175,0,1);x=np.abs(np.hypot(p[...,0],(p[...,2]+.004)/.80)-(.068+(.094-.056*ss(.1,-.7,np.cos(g)))*h**.58+.004*h*np.sin(g*8)))*.78-.0075;yield 'xale',np.maximum(np.maximum(x,y-.795),.660-.050*np.cos(g)-y)
    yield 'cinto',np.maximum(tronco(p,1.03,k=.013),np.abs(y-.548)-.020);yield 'ouro',np.minimum(cx(p,(0,.548,.084),(.017,.017,.006),.003),toro(p,(0,.702,.090),.0145,.0045,1.,.4));yield 'gema',eli(p,(0,.702,.092),(.0115,.0125,.008))
    fx=np.maximum(np.maximum(np.abs(p[...,0]-.040)-.013,np.abs(ro+.0)-.0055-.004),np.maximum(y-.545,.250-y));yield 'fita_c',np.maximum(fx,.0-p[...,2]);yield 'calca',perna(q,.044)
def c4(p,q):   # couraça de casca (Carangax)
    y=p[...,1];yield 'gibao',np.minimum(tronco(p,1.06,k=.002),saia(p,.545,.345,.086,.122,.84,9,.007,1.));yield 'manga',np.maximum(braco(q,(.040,.034,.024)),.545-y)
    seg=.0042*np.abs(np.sin((y-.55)*46))**.6;co=np.maximum(np.maximum(un(tronco(p,1.15,.012,k=.010),eli(p,(0,.668,.028),(.098,.088,.070)),.03)-seg+.002,y-.757),.548-y);yield 'couraca_m',co
    f=np.maximum(np.abs(np.abs(p[...,0])-.062)-.038,np.maximum(np.abs(np.minimum(tronco(p,1.15,.012,k=.016),saia(p,.545,.420,.102,.130,.86,8,0,2.)))-.0055,np.maximum(y-.545,.420+.25*np.abs(np.abs(p[...,0])-.062)-y)));yield 'couraca_s',f
    d=np.maximum(np.abs(eli(q,(.128,.756,-.002),(.062,.050,.062)))-.0055,.742-y);d=np.minimum(d,np.maximum(np.abs(eli(q,(.140,.728,-.002),(.054,.044,.056)))-.0050,np.maximum(.708-y,y-.752)))
    for a,b in(((.118,.795,.0),(.150,.875,-.022)),((.150,.785,.022),(.205,.832,.030)),((.150,.785,-.026),(.205,.830,-.046)),((.172,.762,.0),(.232,.780,-.008))):d=un(d,mecha(q,(a,tuple((V(a)+V(b))/2+V((.002,.007,0))),b),.0165),.008)
    yield 'aco',d
    m=un(caps(q,CO_+(MA-CO_)*.10,MA+V((0,.010,-.001)),.038,.031),eli(q,CO_,(.036,.034,.038)),.008)
    for t in(.18,.45,.72):b=CO_+(MA-CO_)*t+V((.030,0,-.008));m=un(m,mecha(q,(b,b+V((.018,.004,-.006)),b+V((.034,.014,-.012))),.011),.005)
    yield 'manopla',m;yield 'cinto',np.maximum(tronco(p,1.15,.012,k=.020),np.abs(y-.540)-.011);yield 'ouro',toro(p*V((1,1,1),f4),(0,.540,.104),.018,.005,1.,.35);yield 'gema',eli(p,(0,.540,.104),(.012,.012,.007));yield 'calca',perna(q,.0445);yield from bainha(p)
def c5(p,q):   # traje do bosque: couro verde e folhas
    y=p[...,1];yield 'tunica',np.minimum(tronco(p,1.05,k=.001),saia(p,.545,.355,.080,.120,.82,9,.009,3.));yield 'manga',np.maximum(braco(q,(.040,.033,.023)),.545-y)
    yield 'colete',np.maximum(np.maximum(tronco(p,1.05,k=.009),y-.752),.500-y);yield 'bracal',caps(q,CO_+(MA-CO_)*.20,MA+V((0,.008,-.001)),.0365,.0300)
    d=9.
    for k,(a,h,z,l) in enumerate(((.095,.782,.034,.072),(.095,.782,-.036,.072),(.092,.792,.0,.080),(.122,.768,.020,.066),(.122,.768,-.022,.066),(.112,.778,.0,.078))):d=np.minimum(d,folha(q,(a,h-.004*(k>2),z),(1,-.55-.25*(k>2),z*9),(.45,1,z*4),l,.024))
    yield 'aco',d
    e=9.
    for k in range(9):g=(k-4)*.42+.0;e=np.minimum(e,folha(p,(np.sin(g)*.088,.505,np.cos(g)*.074),(np.sin(g)*.42,-1,np.cos(g)*.42),(np.sin(g),.30,np.cos(g)),.105+.018*(k%2),.027))
    for k in range(5):g=np.pi+(k-2)*.46;e=np.minimum(e,folha(p,(np.sin(g)*.088,.505,np.cos(g)*.070),(np.sin(g)*.42,-1,np.cos(g)*.42),(np.sin(g),.30,np.cos(g)),.110,.028))
    yield 'gibao',e;yield 'correia',np.maximum(tronco(p,1.05,k=.0145),np.abs(p[...,0]*.72+(y-.635)*.70)-.0105)
    yield 'cinto',np.maximum(tronco(p,1.05,k=.018),np.abs(y-.515)-.012);yield 'ouro',np.minimum(cx(p,(0,.515,.080),(.016,.015,.006),.003),eli(p,(-.036,.672,.082),(.010,.010,.006)));yield 'calca',perna(q);yield from bainha(p)
def h1(p,q):   # capuz do bosque
    y=p[...,1];v=np.abs(eli(p,(0,.902,-.012),(.0935,.102,.102)))-.0052;v=np.maximum(v,p[...,2]-.052-.30*(y-.90));v=np.maximum(v,.80-y);bico=caps(p,(0,.965,-.060),(0,.945,-.135),.046,.012);v=un(v,np.maximum(bico,-eli(p,(0,.902,-.012),(.088,.097,.097))),.03)
    h=np.clip((.835-y)/.13,0,1);g=np.arctan2(p[...,0],p[...,2]);w=np.maximum(np.maximum(np.abs(np.hypot(p[...,0],(p[...,2]+.006)/.84)-(.074+.075*h**.65+.004*h*np.sin(g*9)))*.8-.0065,y-.832),.722-.034*np.cos(g)+.010*np.abs(np.sin(g*5))-y);yield 'touca',un(v,w,.018)
    f=np.minimum(folha(q,(.062,.960,.052),(.55,.75,-.45),(.6,.2,.8),.058,.014),folha(q,(.064,.952,.050),(.95,.25,-.45),(.4,.2,.9),.050,.012));f=np.maximum(f,-p[...,0]);yield 'fita',f;yield 'cabelo',np.maximum(np.maximum(CAB(p,q),dentro(p,.004)),.84-y)
def h2(p,q):   # elmo de ferro
    y=p[...,1];e=elmo_(p,q);n=np.maximum(np.maximum(np.abs(p[...,0])-.0075+.0*y,np.abs(eli(p,(0,.905,-.006),(.090,.106,.101)))-.0055),np.maximum(y-.935,.872-y));n=np.maximum(n,-p[...,2]);yield 'elmo',np.minimum(e,n);yield 'cabelo',np.maximum(np.maximum(CAB(p,q),dentro(p,-.001)),.84-y)
    g=np.arctan2(p[...,0],p[...,2]);yield 'cota_h',np.maximum(np.maximum(np.abs(np.hypot(p[...,0],(p[...,2]+.004)/.90)-(.077+.16*np.maximum(.84-y,0)))*.9-.005,y-.835),np.maximum(.765-y,np.cos(g)*.10-.066))
def h3(p,q):   # elmo alado de Aldoria
    y=p[...,1];yield 'elmo',elmo_(p,q,False);c=9.
    for k in range(13):t=k/12;a_=1.35+1.95*t;c=un(c,eli(p,(0,.905+np.sin(a_)*(.120+.016*np.sin(t*3)),-.006+np.cos(a_)*.124),(.013-.003*t,.026,.026)),.014)
    yield 'pluma',c-.004*np.sin(y*260+p[...,2]*200)
    d=eli(q,(.092,.915,.004),(.010,.022,.022))
    for k,(dx,dy,dz,r) in enumerate(((.030,.115,-.070,.0150),(.044,.090,-.090,.0145),(.050,.060,-.098,.0135),(.048,.030,-.094,.0120),(.038,.004,-.080,.0100))):a=V((.094,.918-.006*k,.0));b=a+V((dx,dy,dz));d=un(d,mecha(q,(a,(a+b)/2+V((.012,.014,.004)),b),r),.004)
    yield 'fita',d;yield 'capacete',np.maximum(np.abs(eli(p,(0,.905,-.004),(.094,.107,.1015)))-.0035,np.maximum(np.abs(y-.940-.022*ss(.05,.0,np.abs(p[...,0]))*(p[...,2]>0))-.0085,-p[...,2]*0-9));yield 'lamp',eli(p,(0,.962,.090),(.009,.011,.006));yield 'cabelo',np.maximum(np.maximum(CAB(p,q),dentro(p,-.001)),.84-y)
def h4(p,q):   # chapéu do sábio
    for n,d in bruxa(p,q):
        if n in('chapeu','fita'):yield n,d
    yield 'lamp',eli(p,(0,.966,.074),(.011,.013,.007));yield 'capacete',np.minimum(toro(p,(.098,1.128,-.100),.010,.003,1.,1.),eli(p,(.100,1.106,-.104),(.008,.012,.004)))
def h5(p,q):   # elmo de casca
    y=p[...,1];e=np.abs(eli(p,(0,.905,-.008),(.0865,.098,.095)))-.0065-.0022*np.abs(np.sin(np.arctan2(p[...,0],y-.86)*7));e=np.maximum(e,.820-y);ab=np.maximum(np.maximum(np.abs(p[...,0])-.053-.10*np.maximum(y-.90,0),y-.928+.35*np.abs(p[...,0])),-(p[...,2]-.02));e=np.maximum(e,-ab)
    for a,b in(((.030,.985,.030),(.052,1.075,-.004)),((.056,.965,.0),(.108,1.040,-.030)),((.074,.925,-.018),(.140,.965,-.056)),((.066,.895,-.055),(.118,.905,-.112))):e=un(e,mecha(q,(a,tuple((V(a)+V(b))/2+V((.004,.006,.004))),b),.0165),.008)
    e=un(e,mecha(p,((0,.995,.0),(0,1.045,-.030),(0,1.085,-.075)),.018),.008);e=un(e,np.maximum(caps(q,(.004,.934,.092),(.060,.950,.062),.0085,.0065),9*0-9),.006);yield 'elmo',e;yield 'cabelo',np.maximum(np.maximum(CAB(p,q),dentro(p,-.001)),.84-y)
def b0(p,q):yield 'bota',bota(q,.215)
def b1(p,q):yield 'greva',np.minimum(np.minimum(bota(q,.245,.041),eli(q,(.054,.262,.022),(.040,.038,.034))),un(caps(q,(.055,.225,.034),(.058,.075,.030),.013,.010),9,.01));yield 'greva',np.maximum(np.abs(eli(q,(.060,.030,.030),(.036,.034,.052)))-.004,.030-q[...,1])
def b2(p,q):   # botas do vento
    yield 'bota',bota(q,.225,.0375);d=9.
    for dy,l in((.0,.070),(-.014,.060),(-.028,.048)):a=V((.086,.130+dy,-.012));d=np.minimum(d,mecha(q,(a,a+V((l*.42,l*.42,-l*.35)),a+V((l*.52,l*.95,-l*.95))),.0085))
    yield 'greva',np.minimum(d,eli(q,(.088,.118,-.010),(.008,.016,.016)))
def b3(p,q):   # botas do bosque
    d=bota(q,.235,.0375);yield 'bota',d-.0022*np.abs(np.sin((q[...,1]+q[...,2]*.5)*95))*(q[...,1]>.07)*(q[...,1]<.20);f=np.minimum(folha(q,(.090,.236,.010),(.35,-1,.15),(1,.25,.2),.080,.020),folha(q,(.074,.240,.034),(.10,-1,.45),(.3,.25,1),.075,.019));yield 'greva',f
def k0(p,q):yield from do_heroi(p,q,('capa',))
def capa_(p,barra,larg=1.,rec=0.):
    y=p[...,1];h=np.clip((.765-y)/.655,0,1);g=np.arctan2(p[...,0],-(p[...,2]));ra=.108+.085*h**.8+.013*h*np.sin(g*7+1.2*np.sin(y*9))+.004*np.sin(g*15);r=np.hypot(p[...,0]/1.12,(p[...,2]+.012)/.80);ca=np.abs(r-ra)*.80-.0055;ca=np.maximum(ca,np.maximum(y-.772,barra(g)-y));return np.maximum(ca,(np.abs(g)-(1.72-.42*h)*larg)*np.maximum(r,.02)),g,h
def k2(p,q):
    c,g,h=capa_(p,lambda g:.150+.075*np.abs(np.sin(g*3.1))**.7);go=toro(p,(0,.772,-.010),.066,.018,.80,.86);yield 'capa',un(c,go,.02)
    f=9.
    for k in range(7):a=np.pi+(k-3)*.44;f=np.minimum(f,folha(p,(np.sin(a)*.086,.775,np.cos(a)*.074-.008),(np.sin(a)*.75,-1,np.cos(a)*.75),(np.sin(a),.7,np.cos(a)),.088,.025))
    yield 'xale',f
def k3(p,q):
    c,g,h=capa_(p,lambda g:.060+.006*np.sin(g*9),1.04);yield 'capa',c;y=p[...,1];a=np.arctan2(p[...,0],p[...,2]);yield 'xale',toro(p,(0,.770,-.008),.082,.031,.82,.86)-.006*(ru(p,70.,2.,2)-.5)-.003*np.sin(a*26);yield 'ouro_x',np.minimum(eli(q,(.040,.752,.076),(.013,.013,.008)),caps(p,(-.040,.748,.080),(.040,.748,.080),.0045))
def k4(p,q):   # asas de Nebulor: duas pétalas longas
    c,g,h=capa_(p,lambda g:.085+.26*np.exp(-(g/.16)**2)+.10*np.maximum(np.abs(g)-.75,0)**1.5,1.10);yield 'capa',c;y=p[...,1];a=np.arctan2(p[...,0],p[...,2]);yield 'xale',toro(p,(0,.772,-.010),.070,.020,.85,.86)-.006*(ru(p,60.,2.,2)-.5)
PE=dict(base=base,cabelo=cabelo_,c0=c0,c1=c1,c2=c2,c3=c3,c4=c4,c5=c5,h1=h1,h2=h2,h3=h3,h4=h4,h5=h5,b0=b0,b1=b1,b2=b2,b3=b3,k0=k0,k2=k2,k3=k3,k4=k4)
for k,f in PE.items():MO['eq_'+k]=f;BASE_DE['eq_'+k]='heroi';RO.R['eq_'+k]=dict(RO.R.get('heroi',{}))
for k in PE:
    for D in(CB,PL,OLH):D['eq_'+k]=D['heroi']
_pecas=pecas;_pesos=pesos;_pinta=pinta
TECIDO|={'touca','manga_b'}
def pecas(q,p):
    for n,d in _pecas(q,p):
        if n=='olho' and q!='eq_base':continue
        yield n,d
def pesos(nome,P):
    if nome=='fita_c':nome='avental'
    if nome in('couraca_s','couraca_m'):nome='couraca'
    if nome=='correia':nome='cinto'
    if nome=='ouro_x':nome='xale'
    if nome=='cota_h':
        W=np.zeros((len(P),len(NO)));c=ss(.79,.83,P[:,1]);W[:,IO['cabeca']]=c;W[:,IO['peito']]=1-c;return W
    if nome=='xale' :
        W=np.zeros((len(P),len(NO)));W[:,IO['peito']]=1;return W
    return _pesos(nome,P)
# ===== pintura =====
def metal(P,N,b,luz='f4f8ff',som='2a3040',f=.62):
    n=len(P);x,y,z=P.T;r1=ru(P,30.,1.,3);r2=ru(P,110.,2.,2);c=np.tile(hx(b),(n,1))*(.84+.16*r1+.10*r2)[:,None];c=mix(c,luz,f*ss(.30,.95,N[:,1]*.75+N[:,2]*.35));c=mix(c,som,.42*ss(.25,-.75,N[:,1]));c=mix(c,'6f86a8',.40*ss(.55,.95,np.abs(N[:,0])));c=mix(c,luz,.55*ss(.80,.97,np.sin(N[:,0]*3.3+N[:,1]*2.2+.9)));ri=ru(np.stack([x*22+y*9,y*420-x*160,z*22],-1),1.,3.,1);c=mix(c,luz,.26*ss(.86,.93,ri));return mix(c,som,.34*ss(.13,.06,ri))
def couro_(P,N,b):r1=ru(P,30.,1.,3);r2=ru(P,110.,2.,2);c=np.tile(hx(b),(len(P),1))*(.72+.42*r1+.16*r2)[:,None];return mix(c,np.clip(hx(b)*1.7+.05,0,1),.32*ss(.55,.8,r1)*ss(-.2,.7,N[:,1]+.3))
def pano(P,N,b,esc=None):
    x,y,z=P.T;r1=ru(P,30.,1.,3);g=np.arctan2(x,z);tr=np.sin(g*420)*np.sin(y*1700);c=np.tile(hx(b),(len(P),1))*(1+.05*tr)[:,None]*(.84+.24*r1)[:,None];c=mix(c,esc or hx(b)*.45,.45*ss(.4,.95,.5-.5*np.sin(g*9+ru(P*V([1,.25,1]),9.,6.)*2.2+1)));return mix(c,np.clip(hx(b)*1.4+.08,0,1),.30*ss(.55,.8,ru(P*V([1,.3,1]),40.,3.,2)))
def esmalte(P,N):   # casca do Carangax: vermelho pintado com luz laranja
    Q=P*V((60,160,60));r1=ru(P,14.,1.,3);f1=ru(Q,1.,2.,3);ny=N[:,1];c=np.tile(hx('cc3322'),(len(P),1));c=mix(c,'ea5a2c',.8*ss(-.1,.75,ny+.5*(r1-.5)));c=mix(c,'8e1c34',.75*ss(.10,-.6,ny));c=mix(c,'a81f28',.5*ss(.46,.28,f1));c=mix(c,'ff9a50',.6*ss(.55,.75,f1+.15*ny));return mix(c,'ffd49a',.45*ss(.68,.85,f1+.2*ny))
def folhagem(P,N,b='4f8a34'):r1=ru(P,40.,1.,3);f=ru(P*V((200,60,200)),1.,2.,2);c=np.tile(hx(b),(len(P),1))*(.72+.5*r1)[:,None];c=mix(c,'a8d060',.55*ss(.5,.8,f)*ss(-.2,.6,N[:,1]+.3));c=mix(c,'e8f0a0',.35*ss(.72,.9,f));return mix(c,'24502c',.45*ss(.45,.2,f))
OU=lambda P,N:mix(np.tile(hx('e2ae3c'),(len(P),1))*(.75+.4*ru(P,30.,1.,3))[:,None],'fff2b0',.55*ss(.2,.9,N[:,1]*.7+N[:,2]*.3))
def volu(x,y,e=1.):return np.abs(np.sin(x*210*e+1.7*np.sin(y*190*e))*np.sin(y*330*e+1.2*np.sin(x*120*e)))   # enfeite gravado
def sol(x,y,c,r):d=np.hypot(x,y-c)/r;an=np.arctan2(x,y-c);return np.maximum(ss(.11,.06,np.abs(d-1.)),ss(.0,.2,.68+.38*np.abs(np.cos(an*4))-d)*ss(.22,.32,d)*(np.cos(an*8)>-.2))
def pinta(q,nome,P,N):
    k=q[3:];x,y,z=P.T;ax=np.abs(x);n=len(P);g=np.arctan2(x,z);r1=ru(P,30.,1.,3);yb=MA[1]
    if nome in('ouro','ouro_x'):return OU(P,N)
    if nome in('bainha','couro') or k in('base','cabelo','c0','b0','k0') or nome in('cabelo','olho'):return _pinta(q,nome,P,N)
    if k=='c1':
        if nome in('cota','manga'):h=np.sin(y*620)*np.sin((g*.1 if nome=='cota' else (ax+z)*.8)*620);c=np.tile(hx('7e8896'),(n,1))*(.70+.4*r1)[:,None];c=mix(c,'e8f0f8',.55*ss(.1,.8,h));c=mix(c,'2a3040',.5*ss(-.1,-.8,h));return mix(c,'d8a83c',ss(.0035,.002,np.abs(y-.330))*(nome=='cota'))
        if nome=='avental':
            c=pano(P,N,'2f5aa8','1c2f6a');bx=.060+.018*ss(.55,.3,y)-.016*ss(.66,.76,y);c=mix(c,'e2ae3c',ss(.0030,.0015,np.abs(ax-bx+.007))+ss(.0035,.002,np.abs(y-.300-.010*np.sin(x*90))));c=mix(c,'f0c04a',.95*sol(x,y,.650,.036)*(np.abs(z)>.02));return mix(c,'c8d8f8',.25*ss(.6,.9,N[:,1]))
        if nome=='aco':return mix(metal(P,N,'aab4c0'),'d8a83c',ss(.0045,.003,np.abs(y-.7415))+ss(.0045,.003,np.abs(y-.7175)))
        if nome=='bracal':c=couro_(P,N,'3a2c4a');return mix(c,'c8d0dc',ss(.004,.002,np.abs(y-yb-.022))+ss(.004,.002,np.abs(y-yb-.090)))
        return couro_(P,N,'3c4660') if nome=='calca' else couro_(P,N,'4a2c18')
    if k=='c2':
        if nome=='cota':h=np.sin(y*620)*np.sin(g*62);c=np.tile(hx('5a6472'),(n,1))*(.75+.3*r1)[:,None];c=mix(c,'dfe8f2',.5*ss(.1,.8,h));return mix(c,'d8a83c',ss(.004,.002,np.abs(y-.362)))
        if nome in('couraca','aco','manopla'):
            c=metal(P,N,'b4c0cc');fr=(z>-.02)
            if nome=='couraca':
                c=mix(c,'e2b24a',.90*(ss(.0040,.0025,np.abs(y-.553))+ss(.0045,.003,np.abs(y-.430))*(z>0)+ss(.0030,.0018,np.abs(np.abs(y-.722)-.0150))*fr));c=mix(c,'2a4a86',.80*ss(.0150,.0125,np.abs(y-.722))*fr);c=mix(c,'ffe9a0',.9*ss(.0150,.0125,np.abs(y-.722))*ss(.55,.75,volu(ax,y))*fr);c=mix(c,'f0c04a',.95*sol(x,y,.648,.030)*(z>.02));c=mix(c,'5a6880',.55*ss(.0030,.0015,np.abs(ax-.055-.03*np.sin(y*16)))*(y>.56)*(y<.70)*(z>0))
            if nome=='aco':
                for h in(.7415,.7155,.6915,.7715):c=mix(c,'e2b24a',.9*ss(.0045,.003,np.abs(y-h)))
                c=mix(c,'2a4a86',.55*ss(.60,.80,volu(ax+z,y,.8))*(y>.772))
            if nome=='manopla':c=mix(c,'4a5870',.6*ss(.0022,.001,np.abs(((y+.3*ax)%.052)-.026)));c=mix(c,'e2b24a',.9*(ss(.0040,.0025,np.abs(y-CO_[1]+.030))+ss(.0035,.002,np.abs(y-yb-.018))))
            return c
        return couro_(P,N,'2c3650') if nome=='calca' else couro_(P,N,'4a2c18')
    if k=='c3':
        if nome in('manto','manga_b','xale'):
            c=pano(P,N,'1f6a78' if nome!='xale' else '2a3a86','123a56' if nome!='xale' else '161c50');ru_=lambda a,b,e:np.maximum(ss(.10,.05,np.abs(np.abs(((a*e)%1)-.5)-.28)),ss(.08,.04,np.abs(((a*e+b*60)%1)-.5))*(np.sin(b*900)>-.2))
            if nome=='manto':yy=y-.150;c=mix(c,'17324e',.85*ss(.052,.049,yy)*ss(.012,.015,yy));c=mix(c,'e8c25a',ss(.0032,.0018,np.abs(yy-.052))+ss(.0032,.0018,np.abs(yy-.012)));c=mix(c,'8ff0e0',.95*ru_(g,yy,4.)*ss(.044,.042,yy)*ss(.019,.021,yy));c=mix(c,'e8c25a',.9*ss(.0035,.002,np.abs(ax-.0165-.10*np.maximum(.46-y,0)))*(z>0)*(y<.47));c=mix(c,'8a7ad0',.30*ss(.6,.85,ru(P,9.,4.,3)))
            if nome=='manga_b':c=mix(c,'17324e',.9*ss(yb+.034,yb+.030,y));c=mix(c,'e8c25a',ss(.003,.0015,np.abs(y-yb-.032)));c=mix(c,'8ff0e0',.9*(np.sin((ax+z)*620)>.3)*ss(yb+.026,yb+.022,y)*ss(yb+.006,yb+.010,y))
            if nome=='xale':b=y-(.660-.050*np.cos(g));c=mix(c,'e8c25a',ss(.0038,.002,np.abs(b-.012))+.8*ss(.0025,.0012,np.abs(b-.024)));c=mix(c,'ffe9a0',.9*ss(.0065,.004,np.hypot(((g*3.2)%1-.5)*.050,b-.046)));c=mix(c,'c8d8ff',.8*(ru(P,140.,3.)>.86))
            return c
        if nome=='gema':return mix(np.tile(hx('3fe0d0'),(n,1)),'ffffff',.7*ss(.3,.9,N[:,1]))
        if nome=='fita_c':c=pano(P,N,'c8912e','7a4a18');return mix(c,'fff0b0',.8*(np.sin(y*420)>.6))
        if nome=='cinto':c=pano(P,N,'c8912e','7a4a18');return mix(c,'fff0b0',.5*ss(.4,.9,np.sin(y*500+g*8)))
        return couro_(P,N,'3a4058')
    if k in('c4','h5'):
        if nome in('couraca_m','couraca_s','aco','manopla','elmo'):
            c=esmalte(P,N)
            if nome=='couraca_m':c=mix(c,'f4d49a',.92*ss(.044,.036,ax+.012*np.sin(y*40))*(z>.02)*ss(.735,.72,y));c=mix(c,'a85a34',.7*ss(.0025,.001,np.abs(((y-.55)%.0341)-.017))*(z>.02)*(ax<.045));c=mix(c,'5a0e2a',.6*ss(.0030,.001,np.abs(ax-.046-.012*np.sin(y*40)))*(z>.02));c=mix(c,'ffd860',.95*ss(.62,.78,volu(ax*.8,y,.62))*(ax>.052)*(y>.60))
            if nome=='couraca_s':c=mix(c,'ffc870',ss(.007,.004,y-(.420+.25*np.abs(ax-.062))));c=mix(c,'ffd860',.9*ss(.6,.8,volu(ax,y,.6)))
            if nome=='aco':sp=ss(.160,.215,np.hypot(ax,(y-.755)*1.2)+.0)*0+ss(.815,.865,y)+ss(.190,.226,ax);c=mix(c,'ffd49a',np.clip(sp,0,1)*.9);c=mix(c,'ffd860',.9*ss(.60,.78,volu(ax+z*.7,y,.55))*(y>.745)*(y<.80));c=mix(c,'5a0e2a',.6*ss(.004,.002,np.abs(y-.7435)))
            if nome=='manopla':c=mix(c,'ffd860',.9*ss(.62,.80,volu(z+ax,y,.6)));c=mix(c,'f4d49a',.8*(ss(.004,.002,np.abs(y-yb-.020))+ss(.004,.002,np.abs(y-CO_[1]+.030))))
            if nome=='elmo':r=np.linalg.norm(P-V((0,.905,-.008)),axis=1);c=mix(c,'ffd49a',.9*ss(.125,.165,r));c=mix(c,'ffd860',.95*ss(.62,.78,volu(ax*.9,y+z*.4,.55))*(r<.106)*(y>.935));c=mix(c,'f4d49a',.85*ss(.006,.003,np.abs(y-.826)))
            return c
        if nome=='gema':return mix(np.tile(hx('3aa0ff'),(n,1)),'ffffff',.7*ss(.3,.9,N[:,1]))
        if nome=='gibao':c=pano(P,N,'5a1c34','2c0c22');return mix(c,'f0b050',ss(.0045,.0025,np.abs(y-.366)))
        if nome=='manga':return pano(P,N,'ecd2a0','a87048')
        return couro_(P,N,'4a2430') if nome=='calca' else couro_(P,N,'3a1c18')
    if k in('c5','h1','b3','k2'):
        if nome in('aco','gibao','fita','greva','xale'):return folhagem(P,N,'5a9438' if nome!='gibao' else '4a8232')
        if nome=='tunica':c=pano(P,N,'c8b878','7a6a3a');return mix(c,'4a7a34',ss(.381,.378,y)*ss(.366,.369,y))
        if nome=='manga':return pano(P,N,'c8b878','7a6a3a')
        if nome=='colete':c=couro_(P,N,'3f5a2c');c=mix(c,'2a1a0c',ss(.0030,.0015,ax)*(z>0));l=ss(.0026,.0012,np.abs(((y+ax*.9)%.034)-.017))*(ax<.020)*(z>0);c=mix(c,'e8d0a0',l);return mix(c,'a8c860',.85*ss(.66,.8,volu(ax,y,.5))*(ax>.028))
        if nome=='touca':c=pano(P,N,'3a6a34','1c3a22');c=mix(c,'a8c860',.8*ss(.0040,.002,np.abs(z-.0445-.30*(y-.90)))*(y>.83));return c
        if nome=='capa':
            gg=np.arctan2(x,-z);c=pano(P,N,'2f6a34','17402a');ve=ss(.05,.015,np.abs(np.abs(((gg*3.1/np.pi+.5)%1)-.5)));c=mix(c,'8fc050',.7*ve*(y<.72));gal=np.abs(((y+np.abs(((gg*3.1/np.pi+.5)%1)-.5)*.16)%.075)-.0375);c=mix(c,'8fc050',.45*ss(.0030,.0012,gal)*(y<.70));return mix(c,'d8c860',.8*ss(.012,.006,y-(.150+.075*np.abs(np.sin(gg*3.1))**.7)))
        if nome=='bota':c=couro_(P,N,'5a4a28');return mix(c,'8a9a4a',.6*ss(.3,.9,np.sin((y+z*.5)*190))*(y>.07)*(y<.20))
        if nome=='bracal':c=couro_(P,N,'4a3a20');return mix(c,'8fb850',ss(.004,.002,np.abs(y-yb-.024))+ss(.004,.002,np.abs(y-yb-.090)))
        return couro_(P,N,'4e4a30') if nome=='calca' else couro_(P,N,'4a2c18')
    if k=='h2' or k=='h3':
        if nome=='elmo':c=metal(P,N,'8a94a2' if k=='h2' else 'b8c4d0');c=mix(c,'5a6472' if k=='h2' else 'e2b24a',.85*ss(.013,.011,np.abs(y-.932)));c=mix(c,'c8a860' if k=='h2' else 'e2b24a',.8*ss(.004,.002,np.abs(y-.8165)));return mix(c,'2a4a86',.6*(k=='h3')*ss(.62,.8,volu(ax,y+z,.6))*(y>.945))
        if nome=='cota_h':h=np.sin(y*620)*np.sin(g*62);c=np.tile(hx('6a7482'),(n,1))*(.75+.3*r1)[:,None];return mix(c,'dfe8f2',.5*ss(.1,.8,h))
        if nome=='fita':c=metal(P,N,'e8dcc0','ffffff','a88a58');return mix(c,'e2b24a',.85*ss(.030,.014,np.linalg.norm(np.c_[ax,y,z]-V((.094,.915,.002)),axis=1)))
        if nome=='capacete':return OU(P,N)
        if nome=='lamp':return mix(np.tile(hx('3a7af0'),(n,1)),'ffffff',.7*ss(.3,.9,N[:,1]))
        if nome=='pluma':return np.tile(hx('c82440'),(n,1))*(.72+.42*r1+.14*np.sin(y*300+z*240))[:,None]
    if k=='h4':
        if nome=='chapeu':c=pano(P,N,'2a3a86','161c50');st=ru(P,120.,3.);c=mix(c,'fff0b0',.9*(st>.875));c=mix(c,'8a7ad0',.35*ss(.5,.8,ru(P,16.,4.,3)));rr=np.hypot(x,z+.006);return mix(c,'e8c25a',.95*ss(.008,.004,np.abs(rr-.162-.006*np.sin(g*5)))*(y<.985))
        if nome=='fita':return pano(P,N,'1f7a80','123a56')
        if nome=='lamp':return mix(np.tile(hx('3fe0d0'),(n,1)),'ffffff',.7*ss(.3,.9,N[:,1]))
        return OU(P,N)
    if k=='b1':c=metal(P,N,'b4c0cc');c=mix(c,'e2b24a',.9*(ss(.004,.0025,np.abs(y-.238))+ss(.004,.0025,np.abs(y-.062))));return mix(c,'4a5870',.5*ss(.0022,.001,np.abs((y%.050)-.025))*(y<.22))
    if k=='b2':
        if nome=='greva':return mix(np.tile(hx('f0ece0'),(n,1))*(.8+.3*r1)[:,None],'e2b24a',.9*ss(.022,.012,np.linalg.norm(np.c_[ax,y,z]-V((.088,.118,-.010)),axis=1)))
        c=couro_(P,N,'2f6ab0');c=mix(c,'e2b24a',.95*(ss(.0045,.003,np.abs(y-.205))+ss(.004,.0025,np.abs(y-.060))));c=mix(c,'dff4ff',.85*ss(.66,.8,volu(ax+z,y,.5))*(y>.075)*(y<.195));return mix(c,'1a2c50',ss(.013,.010,y))
    if k=='k3':
        if nome=='xale':d=np.sin(P[:,0]*170+3*r1)*np.sin(y*190)*np.sin(z*170);c=np.tile(hx('f4efe6'),(n,1))*(.80+.28*ru(P*V((200,60,200)),1.,2.,2))[:,None];return mix(c,'2a2430',.9*ss(.42,.60,d))
        gg=np.arctan2(x,-z);c=pano(P,N,'2a4a9a','16246a');b=y-(.060+.006*np.sin(gg*9));c=mix(c,'e8c25a',ss(.032,.029,b)*ss(.010,.013,b)+ss(.0030,.0015,np.abs(b-.042)));c=mix(c,'2a4a9a',.8*ss(.55,.75,volu(gg*.12,b,.7))*ss(.028,.026,b)*ss(.012,.014,b));c=mix(c,'f0c04a',.95*sol(x,y,.50,.060)*(z<-.05));cr=np.maximum(np.abs(x)-.034,np.abs(y-.405-.0)-.012);cr=np.minimum(cr,np.maximum(np.abs(np.abs(x)-.024)-.006+.5*np.maximum(y-.418,0),np.abs(y-.424)-.014));cr=np.minimum(cr,np.maximum(np.abs(x)-.007+.4*np.maximum(y-.418,0),np.abs(y-.430)-.020));return mix(c,'f0c04a',.95*ss(.0012,-.0012,cr)*(z<-.05))
    if k=='k4':
        if nome=='xale':return folhagem(P,N,'5a8a30')
        gg=np.arctan2(x,-z);Q=np.c_[gg*.16,y,0*y];pin=ru(Q*V((70,16,1)),1.,2.,4);w1=ru(Q,9.,3.,3)-.5;s_=(np.abs(gg)*.16)*2.4+y*1.3+.5*w1;c=np.tile(hx('2a9cc4'),(n,1));c=mix(c,'1a5fa8',.9*ss(.45,.15,y+.3*w1));c=mix(c,'4fd0d8',.85*ss(.12,.03,np.abs((s_%.62)-.20)+.12*(pin-.5)));c=mix(c,'9a72d8',.85*ss(.10,.02,np.abs((s_%.62)-.40)+.12*(pin-.5)));c=mix(c,'fff2dc',.85*ss(.06,.01,np.abs((s_%.62)-.05)+.10*(pin-.5)))
        ph=np.arctan2(np.abs(gg)*.16-.0,.80-y);ve=ss(.16,.05,np.abs(((ph*9)%1)-.5));c=mix(c,'effff8',.55*ve*(y<.70));c=mix(c,'fffbe0',.9*(ru(P,110.,5.)>.90));b=y-(.085+.26*np.exp(-(gg/.16)**2)+.10*np.maximum(np.abs(gg)-.75,0)**1.5);return mix(c,'ffffff',.8*ss(.012,.004,b))
    return _pinta(q,nome,P,N)
if __name__=='__main__':
    l=_a[2:] or list(PE);os.makedirs(PASTA,exist_ok=True)
    from multiprocessing import Pool
    with Pool(2) as pool:R=pool.map(faz,['eq_'+x for x in l],1)
    import copy;PO0=PO.copy()
    for x,m in zip(l,R):PO=PO0.copy();globals()['PO']=PO;escreve(['eq_'+x],[m],f'{PASTA}/{x}.glb')
