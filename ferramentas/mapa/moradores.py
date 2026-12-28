# Moradores com aparência própria, montados com as peças de gente.py.  uso: python3 moradores.py saida.glb [nome...]
import sys
import gente as G
from gente import *
def sem(f,p,q,*fora):
    for n,d in f(p,q):
        if n not in fora:yield n,d
def so(f,p,q,*dentro):
    for n,d in f(p,q):
        if n in dentro:yield n,d
def bigode(q,g=1.,cai=.0):return np.minimum(caps(q,(.004,.8600,.083),(.030,.855-cai*.3,.070),.0078*g,.0062*g),caps(q,(.030,.855-cai*.3,.070),(.043,.848-cai,.061),.0062*g,.002))
def lanterna(m):  # pendurada na mão direita
    def f(p):
        c=V((m[0]-.004,m[1]-.135,m[2]+.022));u=p-c;r=np.hypot(u[...,0],u[...,2]);y=u[...,1]
        g=np.minimum(np.maximum(r-.026,np.abs(y+.036)-.007),np.maximum(r-.026+.55*np.maximum(y-.034,0),np.abs(y-.042)-.012));a=np.arctan2(u[...,0],u[...,2])
        b=np.maximum(np.abs(r-.023)-.0030,np.maximum((np.abs((a/1.5708+.5)%1-.5)-.10)*.036,np.abs(y)-.040));al=np.maximum(np.abs(np.hypot(u[...,0],y-.066)-.020)-.0030,np.abs(u[...,2])-.0030)
        return np.minimum(np.minimum(g,b),al),np.maximum(r-.0165,np.abs(y)-.032)
    return f
MD=MA*V((-1,1,1))
def damiao(p,q):  # viajante: chapéu de feltro, capa de estrada, cajado e manta enrolada nas costas
    yield from sem(aldeao,p,q,'palha','cabelo','couro','pele');yield 'pele',cabeca(p,q,'8a5a3c','m');y=p[...,1]
    c=np.maximum(cabelo(p,1.2),p[...,2]-.012);c=np.maximum(np.maximum(c,y-.945),.846-y);b=np.maximum(np.abs(eli(p,(0,.838,.028),(.051,.040,.050)))-.004,y-.862);b=np.maximum(b,-eli(p,(0,.890,.080),(.060,.036,.050)));b=np.maximum(b,-eli(p,(0,.849,.082),(.017,.0055,.020)));yield 'cabelo',np.minimum(un(c,b,.008),bigode(q,.85))
    r=np.hypot(p[...,0],p[...,2]+.004);g=np.arctan2(p[...,0],p[...,2]);ab=np.maximum(np.abs(y-(.940+.022*np.cos(2*g)*ss(.08,.15,r)*-1+.06*np.maximum(r-.10,0)))-.0055,r-.140);co=un(eli(p,(0,.972,-.006),(.076,.056,.080)),9,.01);co=np.maximum(co,.938-y);co=np.maximum(co,-eli(p,(0,1.036,-.004),(.020,.020,.056)));yield 'chapeu',np.maximum(un(ab,co,.012),-eli(p,(0,.900,-.004),(.070,.060,.076)));yield 'fita',np.maximum(np.abs(np.hypot(p[...,0]/.95,p[...,2]+.006)-.079+.10*(y-.955))-.0045,np.abs(y-.956)-.010)
    yield from so(heroi,p,q,'capa')
    yield 'couro',np.minimum(caps(p,(-.105,.700,-.135),(.105,.700,-.135),.040),np.minimum(cx(p,(-.055,.700,-.135),(.006,.044,.044),.004),cx(p,(.055,.700,-.135),(.006,.044,.044),.004)))
    m=MD+V((-.004,-.030,.020));z=m*V((1,0,1));yield 'madeira',np.minimum(caps(p,z+V((0,.01,0)),z+V((0,.86,0)),.0100,.0085),eli(p,z+V((0,.87,0)),(.017,.020,.017)))
def anselmo(p,q):  # mineiro: barba ruiva cheia, gorro de couro com lamparina, picareta
    yield from sem(marceneiro,p,q,'pele','pena','avental','lamina','madeira','cabelo');yield 'pele',cabeca(p,q,'c98f6c','m');y=p[...,1]
    for n,d in marceneiro(p,q):
        if n=='cabelo':yield n,un(d,eli(p,(0,.770,.066),(.036,.052,.024))-.003*np.sin(p[...,0]*260+ru(p,28.)*6),.02)
    ca=np.maximum(eli(p,(0,.915,-.008),(.0845,.090,.090)),.925-y+.10*p[...,2]);ca=un(ca,np.maximum(np.abs(y-(.928+.10*p[...,2]*-1))-.0065,np.hypot(p[...,0],p[...,2]+.008)-.097),.010);yield 'capacete',np.maximum(ca,-eli(p,(0,.890,-.004),(.070,.066,.074)))
    yield 'ouro_l',np.maximum(caps(p,(0,.956,.070),(0,.956,.092),.018,.020),-9.);yield 'lamp',eli(p,(0,.956,.104),(.0155,.0155,.012))
    m=MD+V((-.004,-.032,.018));a=m+V((0,.075,-.022));b=m+V((0,-.235,.060));yield 'madeira',caps(p,a,b,.0090,.0110);k=b+V((0,.012,-.003));cu=9.
    for s in(1,-1):cu=np.minimum(cu,np.minimum(caps(p,k,k+V((0,.012*0-.004,.050*s)),.0135,.0110),caps(p,k+V((0,-.004,.050*s)),k+V((0,.022,.100*s)),.0110,.0030)))
    yield 'picareta',cu
    yield 'cordao',np.maximum(np.hypot(tronco(p,1.20,.022,k=.013),(p[...,0]*.75+(y-.62)*.66))-.0095+.001*np.sin(y*500),.52-y)
def valdo(p,q):  # o mais velho da rua: careca, barba branca comprida, óculos, colete comprido e bengala
    yield 'pele',cabeca(p,q,'e6b898','m');yield 'pele_mao',maos(q);y=p[...,1]
    c=np.maximum(np.maximum(cabelo(p,1.5),y-.915+.35*np.maximum(p[...,2]+.02,0)),p[...,2]-.020);c=un(np.maximum(c,.840-y),eli(q,(.074,.900,-.022),(.017,.024,.026))-.002*np.sin(y*300),.012);b=un(eli(p,(0,.832,.034),(.050,.044,.050)),mecha(p,((0,.815,.062),(0,.755,.078),(.004,.690,.092),(.0,.640,.094)),.036),.03)-.003*np.sin(p[...,0]*240+ru(p,26.)*6);b=np.maximum(b,-eli(p,(0,.890,.080),(.062,.036,.050)));b=np.maximum(b,-eli(p,(0,.849,.082),(.016,.005,.020)));yield 'cabelo',np.minimum(np.minimum(un(c,b,.010),bigode(q,1.25,.012)),caps(q,(.013,.9120,.0755),(.043,.9135,.0605),.0062,.004))
    yield 'camisa',np.maximum(braco(q,(.041,.038,.033))-.0025*np.sin(y*160+q[...,0]*60),.490-y);t=un(tronco(p,1.06,.018),saia(p,.545,.400,.084,.112,.84,8,.005,3.),.02);yield 'camisa',t
    v=np.minimum(tronco(p,1.06,.018,k=.008),saia(p,.550,.255,.094,.142,.86,9,.009,2.));v=np.maximum(v,-(np.maximum(np.abs(p[...,0])-.026-.06*np.maximum(y-.55,0),.0-p[...,2])));yield 'gibao',v
    yield 'calca',perna(q);yield 'bota',bota(q,.10,.034);yield 'cinto',np.maximum(np.maximum(tronco(p,1.06,.018,k=.004),np.abs(y-.520)-.010),np.abs(p[...,0])-.05)
    m=MD+V((-.004,-.030,.020));z=m*V((1,0,1));yield 'madeira',un(caps(p,z+V((0,.01,.03)),m+V((0,.030,0)),.0080,.0090),caps(p,m+V((0,.030,-.018)),m+V((0,.030,.026)),.0105,.0100),.006)
def mensageiro(p,q):  # jovem, sem barba, gorro com pena vermelha, bolsa de cartas e meia capa
    y=p[...,1]
    for n,d in so(heroi,p,q,'pele','pele_mao','cabelo','manga','calca','bota','cinto','capa'):yield n,(np.maximum(d,y-.944-.25*np.maximum(p[...,2]-.03,0)) if n=='cabelo' else d)
    t=tronco(p,1.0);yield 'tunica',np.minimum(t,saia(p,.545,.375,.076,.108,.80,8,.006,1.));yield 'gibao',np.maximum(np.maximum(np.minimum(tronco(p,1.0,k=.007),saia(p,.545,.420,.084,.108,.82,8,.006,1.)),y-.752),-np.maximum(np.maximum(np.abs(p[...,0])-.012-.22*np.maximum(y-.66,0),.655-y),-p[...,2]))
    ch=un(eli(p,(.012,.978,-.018),(.090,.036,.094)),np.maximum(cabelo(p,0.)-.004,.938-y),.02);yield 'boina',np.maximum(ch,.938-y);yield 'pena',mecha(p,((.066,.965,.034),(.092,1.018,-.006),(.098,1.056,-.062)),.0100);yield 'ouro',eli(p,(.068,.962,.036),(.009,.009,.009))
    yield 'couro',np.minimum(np.minimum(cx(p,(.128,.470,.018),(.026,.046,.058),.010),cx(p,(.150,.490,.018),(.010,.028,.060),.006)),np.maximum(tronco(p,1.0,k=.0115),np.abs((p[...,0]*-.75+(y-.62)*.66))-.0095));yield 'papel',np.minimum(cx(p,(.124,.525,.006),(.012,.022,.034),.002,rot('x',12)),cx(p,(.134,.520,.034),(.010,.020,.026),.002,rot('x',-14)))
def iolanda(p,q):  # vizinha dos Ermos: cabelo prateado solto, faixa, xale lilás e lanterna
    yield from sem(alde_,p,q,'cabelo','fita','laco','avental');y=p[...,1]
    c=np.maximum(cabelo(p,1.2),np.minimum(p[...,2]-.016,.940-y));c=np.maximum(c,.85-y)
    for s in(1,-1):
        for a,b,e in(((.040,.950,.052),(.071,.890,.044),(.078,.760,.046)),((.066,.930,-.010),(.086,.830,-.010),(.092,.700,-.002)),((.046,.930,-.055),(.070,.820,-.070),(.072,.660,-.085)),((.014,.930,-.078),(.024,.800,-.098),(.024,.630,-.115))):c=un(c,mecha(p,[(s*u[0],u[1],u[2]) for u in(a,b,((b[0]+e[0])/2+.008,(b[1]+e[1])/2,(b[2]+e[2])/2),e)],.026),.022)
    yield 'cabelo',c;yield 'fita',np.maximum(np.abs(cabelo(p,0.)-.0035)-.0030,np.abs(y-.952-.25*(p[...,2]-.03))-.0085)
    yield from so(tecela,p,q,'xale');yield 'cinto',np.maximum(tronco(p,.90,k=.009),np.abs(y-.572)-.012);yield 'ouro',np.minimum(cx(p,(0,.572,.066),(.013,.013,.005),.003),eli(p,(0,.752,.078),(.011,.011,.006)))
    a,b=lanterna(MD)(p);yield 'lanterna',a;yield 'luz_l',b
def marta(p,q):  # padeira: robusta, touca alta de padeiro, bochechas coradas e pão debaixo do braço
    y=p[...,1];yield 'pele',un(cabeca(p,q,'f2c4a4','f'),eli(p,(0,.838,.034),(.042,.024,.036)),.02);yield 'pele_mao',maos(q)
    c=np.maximum(cabelo(p,1.1),np.minimum(p[...,2]-.022,.942-y));c=np.maximum(c,.850-y);c=un(c,eli(p,(0,.880,-.092),(.036,.034,.028))-.002*np.sin(y*200),.010);yield 'cabelo',c
    g=np.arctan2(p[...,0],p[...,2]+.012);to=un(eli(p,(0,1.022,-.014),(.098,.046,.098))-.0045*np.sin(g*11),np.maximum(np.hypot(p[...,0],p[...,2]+.012)-.0855,np.maximum(y-1.005,.946-y)),.014);yield 'touca',np.maximum(to,-np.maximum(eli(p,(0,.92,-.010),(.074,.080,.078)),9*0-9))
    yield 'vestido',un(tronco(p,1.14,.030,busto=1),saia(p,.590,.050,.090,.182,.90,9,.012,1.),.03);yield 'blusa',np.maximum(braco(q,(.046,.044,.040))-.0025*np.sin(y*170),.600-y);yield 'blusa',np.maximum(np.abs(braco(q,(.043,.043,.040)))-.0075,np.abs(y-.606)-.012);yield 'pele_mao',np.maximum(braco(q,(.034,.031,.021)),y-.61)
    e=np.minimum(saia(p,.585,.115,.098,.180,.90,9,.012,1.)-.004,np.maximum(tronco(p,1.14,.030,busto=1,k=.008),.57-y));e=np.maximum(e,np.abs(p[...,0])-.064-.028*ss(.55,.2,y)+.020*ss(.60,.70,y));e=np.maximum(np.maximum(e,.02-p[...,2]),y-.715);yield 'avental',np.minimum(e,np.maximum(tronco(p,1.14,.030,busto=1,k=.020),np.abs(y-.580)-.013));yield 'bota',bota(q,.10,.032)
    k=MA+V((.004,-.020,.050));pa=caps(p,k+V((-.010,-.050,-.085)),k+V((.006,.070,.085)),.0270,.0230);u=(p-k)@V((.0,.58,.81));yield 'pao',pa-.004*np.abs(np.sin(u*95))
def jurandir(p,q):  # vendedor de rua: bigode torcido, cartola, mochila alta com panelas penduradas
    yield from sem(mercador,p,q,'pele','cabelo','boina','pena','couro');yield 'pele',cabeca(p,q,'9c6846','m');y=p[...,1]
    c=np.maximum(np.maximum(cabelo(p,1.3),p[...,2]-.004),y-.940);c=np.maximum(c,.842-y);bg=np.minimum(caps(q,(.003,.8600,.086),(.030,.854,.074),.0092,.0078),np.minimum(caps(q,(.030,.854,.074),(.050,.862,.066),.0078,.0050),caps(q,(.050,.862,.066),(.052,.880,.066),.0050,.0025)));yield 'cabelo',np.minimum(c,bg)
    r=np.hypot(p[...,0],p[...,2]+.010);ab=np.maximum(np.abs(y-(.940+.9*np.maximum(np.abs(p[...,0])-.075,0)**1.5))-.0055,r-.118);co=np.maximum(r-(.074+.10*np.maximum(y-.97,0)),np.maximum(y-1.066,.936-y))-.004;yield 'chapeu',np.maximum(un(ab,co,.010),-eli(p,(0,.900,-.004),(.069,.060,.075)));yield 'fita',np.maximum(np.abs(r-.0785)-.0045,np.abs(y-.962)-.013)
    k=V((0,.660,-.150));mo=cx(p,k,(.088,.120,.055),.026)-.003*np.sin(y*70);mo=np.minimum(mo,un(caps(p,k+V((-.085,.150,0)),k+V((.085,.150,0)),.036),9,.01));al=np.maximum(np.maximum(tronco(p,1.16,.040,k=.0125),np.abs(q[...,0]-.070)-.010),.600-y);yield 'couro',np.minimum(mo,al)
    for s,h,r_ in((1,.655,.036),(-1,.700,.030)):
        u=p-V((s*.128,h,-.150));f=np.maximum(np.abs(np.hypot(u[...,1],u[...,2])-r_)-.004,np.abs(u[...,0])-.016);f=np.minimum(f,np.maximum(np.hypot(u[...,1],u[...,2])-r_,np.abs(u[...,0]-s*.013)-.004));yield 'panela',np.minimum(f,caps(p,V((s*.128,h+r_,-.150)),V((s*.122,h+r_+.060,-.150)),.0062,.0055))
def ciro(p,q):  # mascate da ponte: loiro, capuz caído, capa curta e o famoso queijo
    yield from sem(mercador,p,q,'pele','cabelo','boina','pena');yield 'pele',cabeca(p,q,'f0c0a0','m');y=p[...,1]
    c=None
    for n,d in heroi(p,q):
        if n=='cabelo':c=d
    b=np.maximum(np.abs(eli(p,(0,.836,.030),(.053,.043,.053)))-.005,y-.864);b=np.maximum(b,-eli(p,(0,.890,.080),(.060,.036,.050)));b=np.maximum(b,-eli(p,(0,.849,.082),(.017,.0055,.020)));yield 'cabelo',np.minimum(un(c,b,.006),bigode(q,1.05))
    g=np.arctan2(p[...,0],p[...,2]);h=np.clip((.79-y)/.20,0,1);x=np.abs(np.hypot(p[...,0],(p[...,2]+.004)/.82)-(.066+.100*h**.62+.005*h*np.sin(g*9)))*.78-.0075;x=np.maximum(np.maximum(x,y-.797),.610-.030*np.cos(g+3.14159)-y);x=un(x,toro(p,(0,.790,-.016),.064,.022,.9,.9),.02);yield 'xale',un(x,eli(p,(0,.775,-.078),(.064,.050,.032)),.02);yield 'ouro',eli(p,(0,.752,.084),(.012,.012,.007))
    k=MA+V((.016,.020,.046));u=p-k;r=np.hypot(u[...,1],u[...,2]);a=np.arctan2(u[...,1]-.0,u[...,2]);qj=np.maximum(r-.066,np.abs(u[...,0])-.024)-.004;f=np.maximum(np.abs(a-.6)-.42,.004-r)*.05;yield 'queijo',np.maximum(np.maximum(qj,-f),-np.minimum(eli(p,k+V((.028,.026,-.020)),(.010,.011,.011)),eli(p,k+V((.028,-.030,.010)),(.010,.014,.014))))
def otavio(p,q):  # vendedor de velas: calvo, suíças grisalhas, óculos, barriga e uma vela acesa
    y=p[...,1]
    for n,d in mercador(p,q):
        if n in('cabelo','boina','pena','pele','couro','gibao','camisa'):continue
        yield n,d
    yield 'pele',un(cabeca(p,q,'eebb9c','m'),eli(p,(0,.836,.034),(.044,.026,.038)),.02)
    c=np.maximum(np.maximum(cabelo(p,1.4),y-.912+.25*np.maximum(p[...,2]+.02,0)),p[...,2]-.014);c=np.maximum(c,.842-y);c=un(c,caps(q,(.067,.892,.028),(.058,.846,.044),.013,.011)-.002*np.sin(y*260),.010);yield 'cabelo',np.minimum(c,bigode(q,1.15,-.004))
    yield 'camisa',np.maximum(braco(q,(.045,.042,.037))-.0025*np.sin(y*160+q[...,0]*60),.500-y);yield 'camisa',tronco(p,1.18,.052)
    v=np.minimum(tronco(p,1.18,.052,k=.007),saia(p,.545,.300,.098,.140,.92,8,.007,2.,.01));v=np.maximum(v,-(np.maximum(np.abs(p[...,0])-.022-.10*np.maximum(y-.60,0),.0-p[...,2])));yield 'gibao',v
    yield 'laco',np.minimum(eli(p,(0,.768,.066),(.010,.010,.010)),eli(q,(.024,.768,.062),(.020,.013,.009)))
    m=MD+V((-.002,-.020,.034));yield 'ouro_l',np.minimum(np.maximum(np.hypot(p[...,0]-m[0],p[...,2]-m[2])-.030,np.abs(y-m[1]-.006)-.0045),caps(p,m-V((0,.030,0)),m+V((0,.012,0)),.0110,.0130));yield 'vela',caps(p,m+V((0,.012,0)),m+V((0,.066,0)),.0105,.0100);yield 'chama',un(eli(p,m+V((0,.092,0)),(.0080,.0110,.0080)),caps(p,m+V((0,.092,0)),m+V((0,.114,0)),.0060,.0015),.006)
def nair(p,q):  # colhe cogumelos que brilham: ruiva de cachos, chapéu de palha e cesto luminoso
    y=p[...,1]
    for n,d in campones(p,q):
        if n in('pele','cabelo','xale','ouro','fruta'):continue
        yield n,d
    yield 'pele',cabeca(p,q,'f4c8aa','f');c=np.maximum(cabelo(p,1.),np.minimum(p[...,2]-.018,.945-y));c=np.maximum(np.maximum(c,.86-y),y-.955)
    for i in range(11):
        a=1.05+i*(6.2832-2.1)/10;x0,z0=np.sin(a),np.cos(a)
        for j in range(4):o=V((x0*(.070+.012*j),.900-.040*j,z0*(.070+.010*j)-.010));c=un(c,eli(p,o,(.0215,.0230,.0215))-.002*np.sin(y*330+i),.006)
    yield 'cabelo',c
    for n,d in aldeao(p,q):
        if n=='palha':yield n,d
    yield 'fita',np.maximum(np.abs(np.hypot(p[...,0],p[...,2]+.008)-.0765)-.0045,np.abs(y-.952)-.009)
    k=MA+V((.002,-.118,.020))
    ca=9.;pe=9.
    for a,b_,s in((-.014,-.026,1.),(.015,-.010,.85),(-.012,.014,.9),(.012,.032,1.1)):o=k+V((a,.050+.006*s,b_));ca=np.minimum(ca,np.maximum(eli(p,o,(.0215*s,.0180*s,.0215*s)),o[1]-.003-y));pe=np.minimum(pe,caps(p,o-V((0,.030,0)),o,.0070,.0062))
    yield 'chama',ca;yield 'vela',pe
    yield 'laco',un(toro(p,(0,.768,.004),.056,.014,.9,1.),np.minimum(eli(p,(0,.750,.066),(.012,.012,.010)),caps(q,(.004,.745,.068),(.026,.700,.078),.0085,.0050)),.012)
def jacira(p,q):  # moradora do fim do pântano: trança grisalha, faixa, xale azul-esverdeado com franjas e colar
    yield from sem(campones,p,q,'pele','cabelo','avental','xale','cesto','fruta','ouro');yield 'pele',cabeca(p,q,'a26c4a','f');y=p[...,1]
    for n,d in alde_(p,q):
        if n=='cabelo':yield n,d
        if n=='fita':yield n,d
    yield 'fita',np.maximum(np.abs(cabelo(p,0.)-.0035)-.0032,np.abs(y-.948-.20*(p[...,2]-.03))-.0100)
    g=np.arctan2(p[...,0],p[...,2]);h=np.clip((.79-y)/.24,0,1);x=np.abs(np.hypot(p[...,0],(p[...,2]+.004)/.82)-(.062+.104*h**.60+.006*h*np.sin(g*8)))*.78-.0070;x=np.maximum(np.maximum(x,y-.792),.590-.120*np.cos(g+.7)*-1*.5+.010*np.sin(g*30)-y);yield 'xale',x
    co=9.
    for i in range(9):a=(i-4)*.26;co=np.minimum(co,eli(p,(np.sin(a)*.070,.742-.030*np.cos(a),.066+.030*np.cos(a)),(.0105,.0105,.0105)))
    yield 'ouro',co
    m=MD+V((-.004,-.030,.020));z=m*V((1,0,1));yield 'madeira',caps(p,z+V((0,.012,0)),z+V((.004,.700,0)),.0095,.0120)
B=dict(damiao='aldeao',anselmo='marceneiro',valdo='mercador',mensageiro='aldeao',iolanda='alde_',marta='alde_',jurandir='mercador',ciro='mercador',otavio='mercador',nair='campones',jacira='campones')
G.BASE_DE.update(B);G.OCULOS.update(('valdo','otavio'))
CABELO=dict(damiao='1c1412',anselmo='a8481c',valdo='e4e0d8',mensageiro='7a3a1c',iolanda='c4c0d2',marta='6a3418',jurandir='17100e',ciro='d8a848',otavio='8c8680',nair='b8461a',jacira='6c6664')
PELES=dict(damiao='8a5a3c',anselmo='c98f6c',valdo='e6b898',mensageiro='e2a884',iolanda='ecc8b4',marta='f2c4a4',jurandir='9c6846',ciro='f0c0a0',otavio='eebb9c',nair='f4c8aa',jacira='a26c4a')
OLHOS=dict(damiao='3a2412',anselmo='4a7a5a',valdo='4a7a9a',mensageiro='4a6a2a',iolanda='7a5aa8',marta='5a3a20',jurandir='3a2412',ciro='3a7ab0',otavio='5a6a7a',nair='3a8a4a',jacira='3a2412')
G.CB.update(CABELO);G.PL.update(PELES);G.OLH.update(OLHOS)
G.VAR.update(damiao=dict(tunica='c8ad7a',manga='c8ad7a',calca='4a4438',chapeu='5a3a24',fita='b8582c',capa='2f5a4c',couro='a86a3c',madeira='6a4426',bota='3c281a'),
 anselmo=dict(tunica='5a6a7c',manga='5a6a7c',calca='3c3a3c',capacete='6a4426',lamp='ffd060',picareta='8a96a2',madeira='7a5230',cordao='b8965e',bota='33261e'),
 valdo=dict(camisa='efe6d2',gibao='6a3a2c',calca='5a5248',bota='4a3426',madeira='5a3018'),
 mensageiro=dict(tunica='efe4cc',manga='efe4cc',gibao='a83038',calca='384a6a',boina='2c4478',pena='e04838',capa='2c4478',couro='8a5228',papel='f8efd8',bota='5a3620'),
 iolanda=dict(vestido='4a4468',blusa='d8d0e4',fita='8a5ab8',xale='7a68a0',lanterna='4a4450',luz_l='ffc860'),
 marta=dict(vestido='a83e48',blusa='fbf4e6',avental='fdf8ee',touca='fffdf8',pao='c8863c'),
 jurandir=dict(gibao='2f7450',camisa='f0dca8',chapeu='7a2438',fita='e2ae3c',couro='8a5a30',panela='c07840',calca='4a3a50'),
 ciro=dict(gibao='8a5a2c',camisa='f2ead6',xale='b84a2c',queijo='f0bc3c',calca='4a5a44'),
 otavio=dict(gibao='4c3a6a',camisa='f2ead6',laco='c8962c',vela='fbf3dc',chama='ffb040',calca='3c3844'),
 nair=dict(vestido='4c7a48',manga_v='e8dcc0',chama='58e8d0',vela='f0ecdc',laco='e0703c',fita='e0703c',palha='e0bc68'),
 jacira=dict(vestido='9a6a2c',manga_v='d8c49a',xale='2c7a78',fita='e0a030',madeira='6a4a2c'))
G.FRISO.update(damiao='1f3c34',mensageiro='e8dcc0');G.MO.update({n:globals()[n] for n in B})
if __name__=='__main__':
    nomes=sys.argv[2:] or list(B)
    from multiprocessing import Pool
    with Pool(2) as pool:R=pool.map(G.faz,nomes,1)
    G.escreve(nomes,R,sys.argv[1])
