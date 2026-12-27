# uso: python3 esculpe.py saida.glb VOXEL TEXTURA MECHAS ESPESSURA ESPECIE ; tudo.sh [numeros] gera nas quatro qualidades ; orig.glb = 000_esqueleto.glb
import numpy as np,json,struct,sys,cv2,xatlas,time
from numba import njit,prange
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from comum import *
V=np.array
NZ=None;OUT,VOX,TEX,NPEL,ESPES=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
ESP=sys.argv[6] if len(sys.argv)>6 else 'solvexa'
# fam: fel(ino) ou rap(osa); KH/SH: tamanho e lugar da cabeça; gp/gt: grossura de pernas e tronco; pose: 1 = abaixado, 0 = em pé
SP=dict(fam='fel',KH=1.27,SH=(0,-.052,-.004),gp=1.,gt=1.,ore='red',ORC=(.119,.803,.340),ORR=(.074,.080,.029),pose=1.,rab=0,asas=0,juba=0,tornoz=0,man=1);SP.update(dict(
 solvexa=dict(),
 solvarion=dict(KH=1.13,SH=(0,-.040,.012),gp=1.02,gt=1.04,ore='pont',ORC=(.098,.812,.335),ORR=(.044,.078,.020),juba=1),
 aurelion=dict(KH=1.10,SH=(0,-.010,.010),gp=1.12,gt=1.10,ORC=(.112,.800,.350),ORR=(.046,.048,.022),pose=.25,juba=2,asas=1,man=0),
 faiscote=dict(fam='rap',KH=1.24,SH=(0,-.045,-.004),gp=.80,gt=.92,ore='pont',ORC=(.086,.835,.325),ORR=(.052,.108,.022),rab=3,tornoz=1,pose=.8),
 brasara=dict(fam='rap',KH=1.06,SH=(0,-.020,.006),gp=.74,gt=.90,ore='pont',ORC=(.080,.832,.325),ORR=(.047,.108,.021),rab=5,pose=.55),
 verdanta=dict(fam='cer',KH=.84,SH=(0,.152,-.010),gp=1.,ore='pont',ORC=(.128,.768,.318),ORR=(.034,.100,.021),OZ=-56,rab=1,pose=0.,man=1),
 florantia=dict(fam='cer',KH=.78,SH=(0,.212,-.014),gp=.94,ore='pont',ORC=(.128,.735,.322),ORR=(.034,.108,.021),OZ=-106,rab=5,pose=0.,man=1),
 brotelha=dict(fam='cer',KH=1.18,SH=(0,.075,-.020),gp=1.16,ore='pont',ORC=(.138,.785,.318),ORR=(.044,.104,.022),OZ=-50,rab=1,pose=0.,man=1),
 vespero=dict(fam='mor',KH=1.36,SH=(0,.090,-.310),ore='pont',ORC=(.100,.868,.330),ORR=(.068,.150,.022),OZ=-24,pose=0.,asas=1),
 umbrix=dict(fam='mor',KH=1.14,SH=(0,.080,-.300),ore='pont',ORC=(.102,.862,.330),ORR=(.060,.150,.021),OZ=-27,pose=0.,asas=1),
 marelis=dict(fam='gob',KH=.92,SH=(0,.228,-.290),ore='pont',ORC=(.165,.755,.316),ORR=(.036,.130,.020),OZ=-58,pose=0.,asas=1),
 gorbin=dict(fam='gob',KH=1.38,SH=(0,-.118,-.306),ore='pont',ORC=(.178,.716,.318),ORR=(.052,.122,.022),OZ=-80,pose=0.),
 gorath=dict(fam='gob',KH=1.02,SH=(0,.160,-.225),ore='pont',ORC=(.165,.735,.325),ORR=(.040,.105,.022),OZ=-64,pose=0.),
 velbin=dict(fam='gob',KH=1.20,SH=(0,.018,-.300),ore='pont',ORC=(.205,.785,.318),ORR=(.086,.205,.022),OZ=-56,pose=0.,rab=4),
 umbralis=dict(fam='gob',KH=.90,SH=(0,.255,-.288),ore='pont',ORC=(.172,.765,.316),ORR=(.032,.150,.018),OZ=-58,pose=0.,rab=6),
 lumenbra=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 almalux=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 tubalin=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 tubaris=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 carangui=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.,rab=4),
 carangax=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.,rab=4),
 pirolin=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 pirotek=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 mogulao=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 lumbraxa=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 veldrava=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 voltixa=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.,rab=2,asas=1),
 tormantis=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.,rab=2,asas=1),
 zenkron=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 aurelius=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 glacin=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 glacior=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 yetarion=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 pedrin=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 rochelon=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 sanctelon=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 verdexa=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.),
 nebulor=dict(fam='gob',KH=1.,SH=(0,0,0),ore='pont',pose=0.,rab=6,asas=1),
 florbin=dict(fam='gob',KH=1.34,SH=(0,-.052,-.310),ore='pont',ORC=(.182,.722,.318),ORR=(.054,.130,.022),OZ=-74,pose=0.,rab=4),
 silvaris=dict(fam='gob',KH=.90,SH=(0,.255,-.288),ore='pont',ORC=(.170,.750,.316),ORR=(.036,.130,.020),OZ=-62,pose=0.,rab=4,asas=1),
 calangui=dict(fam='gob',KH=1.36,SH=(0,-.235,-.040),ore='pont',ORC=(.17,.75,.32),ORR=(.03,.10,.02),pose=0.),
 calanguix=dict(fam='gob',KH=1.02,SH=(0,.120,-.255),ore='pont',ORC=(.17,.75,.32),ORR=(.03,.10,.02),pose=0.),
 albadrag=dict(fam='gob',KH=.98,SH=(0,.345,-.245),ore='pont',ORC=(.17,.75,.32),ORR=(.03,.10,.02),pose=0.,asas=1),
 noctivar=dict(fam='mor',KH=1.02,SH=(0,.205,-.262),ore='pont',ORC=(.090,.858,.326),ORR=(.052,.140,.020),OZ=-16,pose=0.,asas=1),
 zorbin=dict(fam='gob',KH=1.50,SH=(0,-.125,-.318),ore='pont',ORC=(.178,.716,.318),ORR=(.052,.122,.022),OZ=-82,pose=0.),
 zefirin=dict(fam='gob',KH=1.16,SH=(0,.008,-.300),ore='pont',ORC=(.178,.724,.318),ORR=(.046,.128,.021),OZ=-79,pose=0.,asas=1),
 aerolin=dict(fam='gob',KH=.98,SH=(0,.196,-.290),ore='pont',ORC=(.170,.752,.316),ORR=(.040,.150,.020),OZ=-60,pose=0.,asas=1),
 nerebin=dict(fam='gob',KH=1.34,SH=(0,-.040,-.310),ore='pont',ORC=(.150,.735,.322),ORR=(.034,.070,.020),OZ=-62,pose=0.),
 kyubara=dict(fam='rap',KH=.96,SH=(0,.045,-.010),gp=.72,gt=.90,ore='pont',ORC=(.076,.832,.325),ORR=(.044,.110,.020),rab=9,tornoz=1,pose=0.))[ESP])
CER=SP['fam']=='cer';REP=ESP in('calangui','calanguix','albadrag');NV8=ESP in('veldrava','voltixa','tormantis','zenkron','aurelius');GEL=ESP in('glacin','glacior','yetarion');NV9=GEL or ESP in('pedrin','rochelon','sanctelon','verdexa','nebulor');NV7=NV8 or NV9 or ESP in('carangax','pirolin','pirotek','mogulao','lumbraxa');LIV=NV7 or ESP in('lumenbra','almalux','tubalin','tubaris','carangui');RL=REP or LIV;LIVO={'lumenbra':('b48af8','5a2ab0','f4ecff','2a1440'),'almalux':('b07aff','5222b8','f4ecff','2a1240'),'tubalin':('e89a34','8a4a10','f4ead0','0c3a50'),'tubaris':('f0b84a','8a5a18','9a8a4a','0c3a50'),'carangui':('5a9cc8','16406c','f6f0e6','6a160a'),'carangax':('58b0ea','1a4a9a','20304a','4a0c06'),'pirolin':('d89048','8a4a1c','fbf6ea','1c3a6a'),'pirotek':('f2cc86','a8682c','f4e4c4','2a1a12'),'mogulao':('f0c880','a4642a','f0dcb8','2a1a12'),'lumbraxa':('ffe23a','e8a410','3a3408','2c4a0a'),'veldrava':('f8c42a','d08a10','2c3408','1c3a0a'),'voltixa':('d8420c','ffd81e','c8b020','1c4a10'),'tormantis':('e04a10','ffc020','7a5a08','143a0c'),'zenkron':('1a0c06','0c0502','2a140a','2a1208'),'glacin':('1c3490','0c1848','5a6cc0','0a0f30'),'glacior':('7fd4ff','1c5cd0','dff2ff','1c1240'),'yetarion':('7fd4ff','1c54c8','dff2ff','1c1038'),'pedrin':('fff0a0','f0981c','b85c10','2a160a'),'rochelon':('fff2a8','ffb42a','c86a10','2a160a'),'sanctelon':('fff6c0','ffb830','d87814','2a140a'),'verdexa':('0c1006','060803','0a0e05','1e2c08'),'nebulor':('0b0d08','050603','090b05','141c06'),'aurelius':('fffbd0','ffe25a','ffd860','7a3a08')}.get(ESP);GOB=SP['fam']=='gob';MOR=SP['fam'] in('mor','gob');LAT=.0 if not(CER or GOB) else .088 if CER else .118;RAP=SP['fam']!='fel';PERN={'verdanta':.17,'florantia':.30,'brotelha':.13}.get(ESP,0);GX=.74 if RAP and ESP!='faiscote' else .84 if RAP else 1.04 if ESP=='aurelion' else 1.;NRB=SP['rab'];NJ=15+2*NRB+4*SP['asas']+2*(ESP in('zefirin','aerolin'))+(ESP in('lumbraxa','veldrava'));gp,gt=SP['gp'],SP['gt']
DET=1 if VOX<.008 else .68 if VOX<.012 else .48;dt=lambda n:n if DET==1 else max(6,int(n*DET)+1)
rng=np.random.default_rng(7);t0=time.time()
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
# ---------- forma ----------
def elip(p,c,r,R=None):
    q=p-V(c,'f4')
    if R is not None:q=q@R.astype('f4')
    r=V(r,'f4');k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
def caps(p,a,b,ra,rb):
    a,b=V(a,'f4'),V(b,'f4');ba=b-a;h=np.clip(((p-a)@ba)/(ba@ba),0,1);return np.linalg.norm(p-a-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def un(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k/4
def tira(a,b,k):return -un(-a,b,k)
def rot(ax,g):
    g=np.radians(g);c,s=np.cos(g),np.sin(g);return {'x':V([[1,0,0],[0,c,-s],[0,s,c]]),'y':V([[c,0,s],[0,1,0],[-s,0,c]]),'z':V([[c,-s,0],[s,c,0],[0,0,1]])}[ax]
RO=rot('y',28)@rot('z',-24)@rot('x',-8) if SP['ore']=='red' else rot('y',22)@rot('z',SP.get('OZ',-24 if RAP else -30))@rot('x',-6);OR=V(SP['ORC'])
RA=rot('y',14)@rot('z',{'nerebin':32,'florbin':26,'silvaris':28,'marelis':30,'gorbin':28,'gorath':30,'velbin':28,'umbralis':30,'zorbin':28,'zefirin':28,'aerolin':28}.get(ESP,20));OA=V([.0690,.6995,.478]) if not RAP else V([.0680,.7000,.468]);OLHO=V([.0630,.6985,.4465]) if not RAP else V([.0605,.6990,.4300]);RO_=.0400;_k=np.radians({'calangui':46,'calanguix':58,'albadrag':52,'lumenbra':22,'almalux':20,'tubalin':38,'tubaris':62,'carangui':16}.get(ESP,0));OD=V([np.sin(_k),.04,np.cos(_k)]);RO_={'calangui':.0540,'albadrag':.0370,'lumenbra':.0500,'almalux':.0570,'tubalin':.0700,'tubaris':.0420,'carangui':.0590}.get(ESP,RO_);OLHO,OA,RA=(OLHO,OA,RA) if not RL else (lambda c:(V(c),V(c)+OD*(RO_*.80),rot('y',np.degrees(_k))@rot('z',{'calangui':0,'calanguix':16,'albadrag':24,'almalux':15}.get(ESP,0))))({'calangui':(.092,.742,.408),'calanguix':(.066,.722,.410),'albadrag':(.058,.718,.412),'lumenbra':(.082,.655,.196),'almalux':(.120,.640,.250),'tubalin':(.226,.522,.262),'tubaris':(.318,.533,.362),'carangui':(.100,.560,.168),'carangax':(.1,.6,.2),'pirolin':(.1,.6,.2),'pirotek':(.1,.6,.2),'mogulao':(.1,.6,.2),'lumbraxa':(.1,.6,.2),'veldrava':(.1,.6,.2),'voltixa':(.1,.6,.2),'tormantis':(.1,.6,.2),'zenkron':(.1,.6,.2),'aurelius':(.1,.6,.2),'pedrin':(.1,.6,.2),'rochelon':(.1,.6,.2),'sanctelon':(.1,.6,.2),'verdexa':(.1,.6,.2),'nebulor':(.1,.6,.2),'glacin':(.1,.6,.2),'glacior':(.1,.6,.2),'yetarion':(.1,.6,.2)}[ESP]);OE=(.0335,.0195,.05) if not RAP else {'noctivar':(.0320,.0150,.05),'zorbin':(.0322,.0178,.05),'zefirin':(.0322,.0170,.05),'aerolin':(.0275,.0125,.05),'nerebin':(.0325,.0138,.05),'florbin':(.0322,.0180,.05),'silvaris':(.0285,.0115,.05),'calangui':(.0440,.0425,.05),'calanguix':(.0300,.0205,.045),'albadrag':(.0290,.0135,.045),'lumenbra':(.0350,.0440,.05),'almalux':(.0480,.0360,.05),'tubalin':(.0575,.0575,.055),'tubaris':(.0335,.0335,.04),'carangui':(.0480,.0490,.05),'carangax':(.02,.012,.03),'pirolin':(.04,.04,.05),'pirotek':(.03,.03,.04),'mogulao':(.03,.03,.04),'lumbraxa':(.05,.05,.05),'veldrava':(.03,.02,.04),'voltixa':(.05,.05,.05),'tormantis':(.03,.02,.04),'zenkron':(.03,.02,.04),'aurelius':(.03,.02,.04),'pedrin':(.03,.02,.04),'rochelon':(.03,.02,.04),'sanctelon':(.03,.02,.04),'verdexa':(.03,.02,.04),'nebulor':(.03,.02,.04),'glacin':(.03,.02,.04),'glacior':(.03,.02,.04),'yetarion':(.03,.02,.04),'marelis':(.0280,.0110,.05),'gorbin':(.0322,.0172,.05),'gorath':(.0275,.0086,.05),'velbin':(.0318,.0170,.05),'umbralis':(.0285,.0110,.05),'verdanta':(.0290,.0235,.05),'florantia':(.0290,.0185,.05),'brotelha':(.0350,.0320,.05),'vespero':(.0340,.0305,.05),'umbrix':(.0330,.0185,.05),'faiscote':(.0315,.0275,.05),'brasara':(.0315,.0225,.05),'kyubara':(.0325,.0155,.05)}[ESP]
KH=SP['KH'];C0=V([0,.655,.31]);SH=V(SP['SH'])
Tf=lambda p:C0+(p-C0)*KH+SH
Ti=lambda p:C0+(p-SH-C0)/KH
def osd(q,g=0.):
    a,b,c=SP['ORR']
    if SP['ore']=='red':return elip(q,OR,(a+g,b+g,c+g*2),RO)
    q=(q-V(OR,'f4'))@RO.astype('f4');t=np.clip((q[...,1]+.6*b)/(1.6*b),0,1);w=((a+g)*(1-t**1.7) if not CER else (a+g)*np.maximum(np.sin(np.pi*np.clip(.16+.84*t,0,1)**1.15),0)**.85)+.003;z=(c+g)*(1-.6*t)+.002
    return np.maximum((np.sqrt((q[...,0]/w)**2+(q[...,2]/z)**2)-1)*np.minimum(w,z)*.9,np.maximum(q[...,1]-b-g,-.75*b-q[...,1]))
def ocd(q,g=0.):
    a,b,c=SP['ORR']
    if SP['ore']=='red':return elip(q,OR+RO@V([0,.004,.026-g*.3]),(a*.73+g*.0,b*.75,c*.93+g*.2),RO)
    q=(q-V(OR,'f4')-(RO@V([0,-.002,c*1.05])).astype('f4'))@RO.astype('f4');t=np.clip((q[...,1]+.6*b)/(1.6*b),0,1);w=((a*.74+g)*(1-t**1.7) if not CER else (a*.74+g)*np.maximum(np.sin(np.pi*np.clip(.14+.86*t,0,1)**1.15),0)**.85)+.0015;z=c*1.05+g
    return np.maximum((np.sqrt((q[...,0]/w)**2+(q[...,2]/z)**2)-1)*np.minimum(w,z)*.9,np.maximum(q[...,1]-b*.86,-.5*b-q[...,1]))
def sdf(p):
    p=p.astype('f4').copy();p[...,0]=np.abs(p[...,0]);return un(sdc(p),sdh(Ti(p).astype('f4'))*KH,.05).astype('f4')
def wcab(p):
    p=p.astype('f4').copy();p[...,0]=np.abs(p[...,0]);return ss(.018,-.022,sdh(Ti(p).astype('f4'))*KH-sdc(p)).astype('f8')
def sdc(p):
    d=elip(p,(0,.475,.13),(.140*gt,.158*gt,.17));d=un(d,elip(p,(0,.458+.010*RAP,-.06),(.124*gt,.128*gt-.012*RAP,.2)),.09);d=un(d,elip(p,(0,.472,-.215),(.136*gt,.14*gt,.14)),.08)
    d=un(d,caps(p,(0,.53,.18),(0,.655+SP['SH'][1]*.6*(ESP=='kyubara'),.31),.136*(gt if not RAP else .86),.128 if not RAP else .098),.08);d=un(d,elip(p,(0,.42,.24),(.085,.105,.075)),.06)
    # pernas da frente
    d=un(d,elip(p,(.108,.43,.165),(.066*gt,.12,.088*gt)),.05);d=un(d,caps(p,(.125,.4,.17),(.150,.235,.182),.070*gp,.057*gp),.04);d=un(d,caps(p,(.150,.235,.182),(.163,.075,.222),.057*gp,.052*gp),.03)
    # de trás
    d=un(d,elip(p,(.105,.39,-.2),(.074*gt,.135,.112*gt),rot('x',-12)),.05);d=un(d,caps(p,(.13,.32,-.165),(.158,.245,-.15),.078*gp,.060*gp),.05);d=un(d,caps(p,(.158,.245,-.15),(.168,.13,-.228),.057*gp,.042*gp),.03);d=un(d,caps(p,(.168,.13,-.228),(.17,.05,-.195),.043*gp,.045*gp),.025)
    for z in(.268,-.165):
        d=un(d,elip(p,(.169,.048,z),(.067*GX,.050*GX,.078*GX)),.03)
        for k,(x,dz) in enumerate(((-.049,-.012),(-.0175,.008),(.0175,.008),(.049,-.012))):d=un(d,elip(p,(.169+x*GX,.031*GX,z+.060*GX+dz),(.0215*GX,.032*GX,.035*GX)),.010)
    return d
def sdh(p):
    if RAP:
        h=elip(p,(0,.712,.352),(.130,.110,.120));h=un(h,elip(p,(0,.752,.398),(.084,.056,.070)),.05);h=un(h,elip(p,(.080,.655,.378),(.070,.054,.068)),.05)
        h=un(h,caps(p,(0,.684,.420),(0,.6445,.560),.052,.0205),.045);h=un(h,elip(p,(.0125,.6335,.540),(.019,.014,.032)),.018)
        h=un(h,caps(p,(.024,.7215,.482),(.098,.752,.432),.0145,.0125),.022)
        h=un(h,osd(p),.022);h=tira(h,ocd(p),.006);h=tira(h,elip(p,OA,OE,RA),.006)
        h=tira(h,elip(p,(0,.6185,.522),(.040,.0085,.052)),.006)
        jw=caps(p,(0,.594,.400),(0,.6035,.540),.036,.0120);return un(h,jw,.006)
    # cabeça
    h=elip(p,(0,.712,.352),(.146,.120,.128));h=un(h,elip(p,(0,.762,.392),(.098,.066,.075)),.05);h=un(h,elip(p,(.090,.648,.378),(.074,.066,.075)),.05)
    h=un(h,elip(p,(0,.637,.462),(.072,.048,.062)),.04);h=un(h,elip(p,(.0305,.628,.506),(.0375,.0295,.035)),.018)
    h=un(h,caps(p,(0,.735,.445),(0,.668,.525),.036,.025),.035)
    h=un(h,elip(p,(.074,.668,.452),(.044,.018,.030)),.025)
    for x,y,z,X,Y,Z in((.020,.7165,.494,.112,.768,.430),):h=un(h,caps(p,(x,y,z),(X,Y,Z),.0205,.0165),.022)
    h=un(h,osd(p),.03 if SP['ore']=='red' else .022)
    h=tira(h,ocd(p),.012 if SP['ore']=='red' else .006)
    o=elip(p,OA,OE,RA);h=tira(h,o,.006)
    m=elip(p,(0,.586,.496),(.046,.026,.075));h=tira(h,m,.012)
    jw=elip(p,(0,.553,.462),(.048,.023,.060),rot('x',9));jw=un(jw,elip(p,(0,.548,.498),(.030,.020,.022)),.02);jw=tira(jw,elip(p,(0,.577,.475),(.034,.02,.058)),.008)
    jw=un(jw,caps(p,(.030,.560,.440),(.050,.598,.365),.024,.040),.03);jw=un(jw,caps(p,(0,.553,.430),(0,.585,.350),.028,.050),.03);return un(h,jw,.022)
exec(open('fam_a.py').read());exec(open('fam_d.py').read());exec(open('fam_e.py').read());exec(open('fam_l.py').read());exec(open('fam_m.py').read())
if NV9:exec(open('fam_o.py').read())
XL=.72 if LIV else .56 if GOB else .30
lo,hi=V([-XL,-.02,-.4 if not RL else -.90]),V([XL,1.30,.70]);n=np.ceil((hi-lo)/VOX).astype(int);ax=[lo[i]+np.arange(n[i])*VOX for i in range(3)]
G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype('f4');D=np.concatenate([sdf(G[i:i+16]) for i in range(0,len(G),16)]);del G
P,I,_,_=marching_cubes(D,0,spacing=(VOX,)*3)
if GOB or MOR:
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as _cc
    _n,_l=_cc(coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(len(P),)*2));_k=np.bincount(_l);_b=_k[_l]>=max(24,.004*len(P));I=I[_b[I[:,0]]];_m=np.cumsum(_b)-1;P=P[_b];I=_m[I]
P=(P+lo).astype('f8');P[:,1]=np.maximum(P[:,1],0)
def norm(p,e=.0015):
    g=np.stack([sdf(p+e*V(a))-sdf(p-e*V(a)) for a in np.eye(3)],-1);return nz(g.astype('f8'))
N=norm(P)
a=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);
if (a*N[I[:,0]]).sum()<0:I=I[:,::-1]
# suaviza a malha de volta para a superfície
for _ in range(2):P-=N*sdf(P)[:,None].astype('f8')*.8
print('corpo',len(P),len(I),round(time.time()-t0,1))
# ---------- pele (pesos) ----------
j,B=le('orig.glb');old=prims(j,B);op=old[0]['POSITION'];oj=old[0]['JOINTS_0'];ow=old[0]['WEIGHTS_0']/255.
OW=np.zeros((len(op),NJ));np.put_along_axis(OW,oj.astype(int),0,1);[np.add.at(OW,(np.arange(len(op)),oj[:,k]),ow[:,k]) for k in range(4)]
KT=cKDTree(op)
def pesos(p):
    w_=wcab(p)[:,None];p=p*(1-w_)+Ti(p)*w_
    d,i=KT.query(p,k=12);w=1/(d+.012)**2;w/=w.sum(1,keepdims=True);W=(OW[i]*w[...,None]).sum(1);W[:,1]+=W[:,12:15].sum(1);W[:,12:15]=0
    W[:,2]+=W[:,3];W[:,3]=0;q=ss(.592+.027*RAP,.576+.027*RAP,p[:,1])*ss(.375,.445,p[:,2])*ss(.09,.06,np.abs(p[:,0]));W*=(1-q)[:,None];W[:,3]=q
    # cabeça rígida, para o rosto não dobrar
    c=ss(.36,.42,p[:,2])*ss(.56,.62,p[:,1]);W[:,:]=W*(1-c)[:,None];W[:,2]+=c*(1-q);W[:,3]+=c*q
    return W/W.sum(1,keepdims=True)
def top4(W):
    o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True);q=np.floor(w*255).astype(int);q[:,0]+=255-q.sum(1);o=np.where(q>0,o,0);return o.astype('u1'),q.astype('u1')
# ---------- pelo: direção, comprimento e cor ----------
def fluxo(p,n):
    wc=wcab(p);hp=Ti(p);ax_=np.abs(p[:,0]);sx=np.sign(p[:,0]);z0=np.zeros(len(p));corpo=np.stack([z0,-.45+z0,-1+z0],1)
    cab=hp-V([0,.665,.545+.035*RAP]);cab[:,1]-=.03*ss(.68,.6,hp[:,1]);cab=nz(cab)
    pern=np.stack([z0,-1+z0,-.12+z0],1);pes=np.stack([z0,-.35+z0,.9+z0],1);peito=np.stack([sx*.12,-1+z0,.1+z0],1)
    k=wc;l=ss(.40,.30,p[:,1])*ss(.07,.1,ax_);q=ss(.10,.06,p[:,1]);c=ss(.14,.22,p[:,2])*ss(.60,.54,p[:,1])*ss(.36,.42,p[:,1])
    f=corpo
    for g,w in((peito,c),(pern,l),(pes,q),(cab,k)):f=f*(1-w)[:,None]+g*w[:,None]
    e=orelha(hp)*wc;s=np.stack([sx*.5,1+z0,-.1+z0],1);f=f*(1-e)[:,None]+s*e[:,None]
    f=f-n*(f*n).sum(1,keepdims=True);return nz(f)
def orelha(p):
    if RL:return np.zeros(len(p))
    q=p.copy();q[:,0]=np.abs(q[:,0]);return ss(.012,-.004,osd(q,.004))*(ss(.765,.79,q[:,1]) if not LAT else ss(LAT,LAT+.016,q[:,0]))
def conc(p):
    if RL:return np.zeros(len(p))
    q=p.copy();q[:,0]=np.abs(q[:,0]);return ss(.012 if SP['ore']=='red' else .006,.001,ocd(q,.001))*(ss(.765,.782,q[:,1]) if not LAT else ss(LAT+.008,LAT+.022,q[:,0]))
def olhod(p):
    q=p.copy();q[:,0]=np.abs(q[:,0]);return elip(q,OA,OE,RA)
def bocad(p):return elip(p,(0,.582,.49),(.042,.0225,.068)) if not RAP else elip(p,(0,.6185,.522),(.040,.0085,.052))
def ruido(p,s,o=0):return RN(p*s+o)
@njit(parallel=True,fastmath=True)
def RN(p):
    r=np.empty(len(p),np.float32)
    for i in prange(len(p)):r[i]=rn(p[i,0],p[i,1],p[i,2])
    return r
@njit(fastmath=True,inline='always')
def ha(x,y,z):
    h=(x*374761393+y*668265263+z*2147483647+1274126177)&0xffffffff;h=((h^(h>>13))*1274126177)&0xffffffff;h=((h^(h>>16))*2246822519)&0xffffffff;return ((h^(h>>13))&0xffffff)/16777215.
@njit(fastmath=True)
def rn(x,y,z):
    X=int(np.floor(x));Y=int(np.floor(y));Z=int(np.floor(z));x-=X;y-=Y;z-=Z;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);s=0.
    for i in range(2):
        for k in range(2):
            for l in range(2):s+=ha(X+i,Y+k,Z+l)*(x if i else 1-x)*(y if k else 1-y)*(z if l else 1-z)
    return s
@njit(parallel=True,fastmath=True)
def fios(p,f,cel,comp,ns):  # ruído esticado na direção do pelo
    r=np.empty(len(p),np.float32)
    for i in prange(len(p)):
        s=0.;w=0.
        for k in range(ns):
            t=(k/(ns-1)-.5);g=1-abs(t)*1.6;u=t*comp;s+=g*rn((p[i,0]+f[i,0]*u)/cel,(p[i,1]+f[i,1]*u)/cel,(p[i,2]+f[i,2]*u)/cel);w+=g
        r[i]=s/w
    return r
# rosetas espalhadas pelo dorso
am=P[rng.permutation(len(P))];man=[]
ok=(am[:,1]>.17)&(wcab(am)<.25)
for q in am[ok]:
    rr=.0290 if q[1]>.37 and q[2]<.24 else .0165
    if len(man)>240:break
    if all((q[0]-m[0])**2+(q[1]-m[1])**2+(q[2]-m[2])**2>(1.10*(rr+m[3]))**2 for m in man):man.append((*q,rr*rng.uniform(.8,1.15)))
man=V(man);MT=cKDTree(man[:,:3])
hx=lambda s:V([int(s[i:i+2],16) for i in(0,2,4)])/255.
def cor(p,n,fl):
    wc=wcab(p);a=corz(p,n,0);b=corz(Ti(p),n,1);return tuple(x*(1-wc if x.ndim==1 else (1-wc)[:,None])+y*(wc if y.ndim==1 else wc[:,None]) for x,y in zip(a,b))
PAL=dict(lumenbra=('f0e8f2','ddd0ee','fffaf8','b496e2'),almalux=('dccff0','bca8ea','f8f2fc','7f5cd8'),tubalin=('1fa6b8','0f7690','52d6d6','f4f4ea'),tubaris=('2788b0','15568c','58d8e0','b8f4f0'),carangui=('e23c18','a4210c','ff7432','ffc890'),carangax=('d8341a','8e180c','ff6c34','f0b070'),pirolin=('4c9ae4','3068bc','8ac8f8','f09a9a'),pirotek=('4286cc','28589c','78b4ea','8a6a9a'),mogulao=('4284cc','27549a','78b4ee','6f86c8'),lumbraxa=('6cbc1c','3c8412','a8dc34','f0dc96'),veldrava=('62b01e','2e7414','a0d630','e8cf88'),voltixa=('58b42a','1f7030','a8e03c','f0dc3a'),tormantis=('48a82a','186030','9cd83a','f4c426'),zenkron=('b86c2c','7e4418','e0a050','f0d8a8'),glacin=('a3addf','5c68b6','d4daf4','4652a2'),glacior=('dcd8ee','988fc4','fbfaff','7468ac'),yetarion=('d2c6dc','947eae','f2ebf5','735e92'),pedrin=('9a9188','645c58','cdc2b0','ad977c'),rochelon=('9a8f82','62584f','cfc2ae','b09676'),sanctelon=('8c7c66','54483a','c4b294','a88452'),verdexa=('8cab22','5a7614','b8d234','d2e45a'),nebulor=('6c8418','3a4c0c','9cae28','b8b442'),aurelius=('d07a20','843c08','ffb648','f6e2b4'),florbin=('6f9a34','4a7426','9cc050','ccc884'),silvaris=('6c9438','456a26','96b850','b8c078'),calangui=('ccd6e6','9fb0cc','eef4fb','f4e2b4'),calanguix=('bccbdf','8a9ebf','e6eef8','ead9a6'),albadrag=('e4e8f0','b4bfd6','fbfbff','f2dfac'),marelis=('1f7f8c','125262','3fb4b0','9adcd2'),gorbin=('7c9632','566e26','a4ba4c','cdc27a'),gorath=('667c2e','40541e','8ca244','a09a5a'),velbin=('9ea37e','72775a','c4c8a0','dedcb8'),umbralis=('8c9884','5a6658','b4bca6','c8c8b4'),noctivar=('33267c','20185a','5038a0','8a6cc0'),zorbin=('7c9632','566e26','a4ba4c','cdc27a'),zefirin=('84a038','5c762a','aac254','d2c882'),aerolin=('6f9438','4a6a28','96b850','b8c078'),nerebin=('1c8290','12586c','36acb0','86d8d0'),verdanta=('5f8f34','3f7030','94b84a','f1e3b8'),florantia=('86ac48','5f9040','b8cf6a','f8e8c8'),brotelha=('86b64a','5f9a3e','b6d66a','f6e8bc'),vespero=('3f2c88','2b1d5e','5c42aa','b094d2'),umbrix=('2a1f5c','1c1542','41317e','9a7ebc'),solvexa=('d98a35','b2601f','eaa651','f3dcb2'),solvarion=('d39043','a5602a','e6ab5e','f0dab0'),aurelion=('e0922c','b8651a','f3b24a','f7dba0'),faiscote=('e2561a','b52a10','f58a2e','f8d8a4'),brasara=('ea6a1e','c03c12','f7962f','fbe0b0'),kyubara=('d8421a','a81f10','ec6a22','fbe9cc')).get(ESP)
def brilho(p,cabz):
    """desenhos que brilham no flanco das raposas"""
    if not RAP or cabz:return np.zeros(len(p))
    z=ss(.34,.42,p[:,1])*ss(.27,.16,p[:,2])*ss(.045,.085,np.abs(p[:,0]))
    if ESP=='faiscote':d,i=MT.query(p);return ss(1,.55,d/(man[i,3]*.34))*z
    k=ruido(p*V([1,1,.62]),17.,3.);w=ss(.034,.012,np.abs(k-.5))*ss(.40,.52,ruido(p,11.,50.));return w*z*(1. if ESP=='kyubara' else .85)
def corz(p,n,cabz):
    if not RAP:return corfel(p,n,cabz)
    ax_=np.abs(p[:,0]);r1=ruido(p,14.);r2=ruido(p,55.,9.);q=p.copy();q[:,0]=ax_;c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*w[:,None]
    c=mix(c,PAL[1],ss(.25,.95,n[:,1])*.7*ss(.4,.5,p[:,1])+.35*ss(.45,.7,r1));c=mix(c,PAL[2],ss(.5,.75,ruido(p,9.,4.))*.55);clar=np.zeros(len(p))
    if not cabz:
        c=mix(c,'8a1c0e',ss(.34,.20,p[:,1]+.05*(r1-.5))*.85);c=mix(c,'3d0d08',ss(.20,.06,p[:,1]+.05*(r1-.5))*(.9 if ESP!='brasara' else .55))
        clar=np.maximum(ss(-.35,-.85,n[:,1])*ss(.30,.38,p[:,1])*(p[:,1]<.56)*.75,ss(.125,.07,ax_+.03*(r1-.5))*ss(.21,.27,p[:,2]+.02*(r1-.5))*(ss(.60,.54,p[:,1]) if ESP!='kyubara' else 1)*ss(.33,.40,p[:,1]))
        g=brilho(p,0);c=mix(c,PAL[3],clar);c=mix(c,'ff9a1e',ss(.05,.5,g)*.9);c=mix(c,'ffe27a',ss(.5,.95,g));z0=np.zeros(len(p));return np.clip(c,0,1),clar,z0,z0
    # máscara clara: focinho por baixo e bochechas em ponta
    li=.655+.30*np.maximum(ax_-.030,0)*(p[:,2]<.50)-.15*np.maximum(p[:,2]-.47,0)
    clar=ss(.007,-.010,p[:,1]-li+.012*(r1-.5)+.006*(r2-.5))*ss(.33,.40,p[:,2]+.03*(r1-.5));clar=np.maximum(clar,ss(.018,.004,np.linalg.norm((q-V([.046,.741,.45]))*V([.7,1.5,.6]),axis=1))*.55)
    c=mix(c,PAL[2],ss(.03,-.02,p[:,1]-li)*ss(.33,.40,p[:,2])*.8);c=mix(c,PAL[3],clar)
    od=olhod(p);c=mix(c,'2a0a06',ss(.0052,.0012,np.abs(od-.0006))*.95*(p[:,2]>.41));e=q-V([.040,.688,.480]);u=nz(V([-.35,-.5,.9]));t=np.clip(e@u,0,.024);c=mix(c,'5a1a0c',ss(.0055,.002,np.linalg.norm(e-t[:,None]*u,axis=1))*.75)
    oc=conc(p);c=mix(c,'e8b48a' if ESP!='kyubara' else 'd99a78',oc*.92);oe=orelha(p)*(1-oc);c=mix(c,'6a1408',oe*ss(.06,.10,(q-OR)@RO[:,1]+.02)*.85)
    bd=bocad(p);b=ss(.004,.000,bd)*(p[:,2]>.455);c=mix(c,'3a0f0b',ss(.0055,.001,bd)*(p[:,2]>.455)*.85);c=mix(c,'8c2f33',b)
    return np.clip(c,0,1),clar,b,oc
def corfel(p,n,cabz):
    ax_=np.abs(p[:,0]);r1=ruido(p,14.);r2=ruido(p,55.,9.)
    c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*w[:,None]
    c=mix(c,PAL[1],ss(.35,.95,n[:,1])*.6*ss(.4,.5,p[:,1])+.25*ss(.45,.7,r1));c=mix(c,PAL[2],ss(.5,.75,ruido(p,9.,4.))*.5)
    corpo=np.full(len(p),1.-cabz);clar=np.zeros(len(p))
    clar=np.maximum(clar,ss(-.15,-.75,n[:,1])*ss(.30,.38,p[:,1])*(p[:,1]<.56)*corpo)                         # barriga
    clar=np.maximum(clar,ss(.10,.05,ax_+.03*(r1-.5))*ss(.20,.27,p[:,2])*ss(.66,.58,p[:,1])*ss(.3,.36,p[:,1])*corpo)       # peito
    clar=np.maximum(clar,ss(.105,.03,p[:,1]+.03*(r1-.5))*.8*corpo)                                       # patas
    cb=np.full(len(p),float(cabz));foc=ss(.668,.630,p[:,1]+.030*(r1-.5)+.016*(r2-.5)+.10*ax_)*np.maximum(ss(.385,.450,p[:,2]+.03*(r1-.5)),ss(.625,.585,p[:,1]+.02*(r1-.5)))*cb
    clar=np.maximum(clar,foc*.95);q=p.copy();q[:,0]=ax_
    clar=np.maximum(clar,ss(.020,.004,np.linalg.norm((q-V([.05,.745,.46]))*V([.8,1.6,1]),axis=1)-.006)*.75*cb)      # sobrancelha clara
    clar=np.maximum(clar,ss(.025,.0,np.linalg.norm((q-V([.150,.612,.36]))*V([1,1,.8]),axis=1)-.022+.02*(r1-.5))*.75*cabz)               # bochecha
    d,i=MT.query(p+.006*np.stack([ruido(p,60.)-.5,ruido(p,60.,5.)-.5,ruido(p,60.,11.)-.5],1)*2);R_=man[i,3];x=d/R_
    grande=R_>.021;dd=p-man[i,:3];an=np.arctan2(dd[:,1],np.where(np.abs(n[:,1])>.6,dd[:,0],dd[:,2]))+i*1.7;gomo=.5+.5*np.cos(an*(4+i%2));x=x+(ruido(p,70.,33.)-.5)*.30;an=an+(ruido(p,48.,71.)-.5)*2.6;anel=ss(.34,.50,x)*ss(1.04,.86,x)*(.30+.70*ss(.12,.45,gomo));cheio=ss(1.0,.72,x)
    w=np.where(grande,anel*.86,cheio*.78)*(1-clar*.85)*corpo*ss(.11,.18,p[:,1])
    w=w*SP['man']*(1. if ESP=='solvexa' else .72);c=mix(c,PAL[3],clar);c=mix(c,'a85a1e',np.where(grande,ss(.80,.5,x)*.62*SP['man'],0)*(1-clar)*corpo);c=mix(c,'64300f',w)
    # riscos da testa e da bochecha
    tst=np.zeros(len(p))
    for x0,y0,z0,dx,dy,dz,L in((.0,.80,.44,0,.8,-.6,.02),(.026,.775,.455,.25,.8,-.5,.022),(.052,.80,.42,.35,.7,-.6,.02),(.022,.83,.40,.1,.5,-.85,.02),(.0,.765,.468,0,.9,-.4,.011),(.105,.70,.43,.6,-.1,-.8,.02),(.118,.67,.41,.6,-.3,-.8,.018),(.085,.775,.41,.5,.5,-.7,.016)):
        e=q-V([x0,y0,z0]);nq=n.copy();nq[:,0]*=np.where(p[:,0]<0,-1,1);k_=(e*nq).sum(1);e=e-nq*np.clip(k_,-.04,.04)[:,None];u=nz(V([dx,dy,dz]));L=L*.78;t=np.clip(e@u,-L,L);tst=np.maximum(tst,ss(.0078,.0040,np.linalg.norm(e-t[:,None]*u,axis=1)+.004*(r2-.5)))
    c=mix(c,'6b3413',tst*.72*cabz*(1. if ESP=='solvexa' else .55 if ESP=='solvarion' else .12))
    od=olhod(p);c=mix(c,'6a3517',ss(.0015,-.004,od)*(p[:,2]>.42)*cabz);c=mix(c,'2a1208',ss(.0042,.0012,np.abs(od-.0008))*.92*(p[:,2]>.42)*cabz)
    # lágrima escura do canto do olho ao focinho
    e=q-V([.036,.680,.497]);u=nz(V([-.25,-1,.45]));t=np.clip(e@u,0,.022);c=mix(c,'55280f',ss(.006,.002,np.linalg.norm(e-t[:,None]*u,axis=1))*.7*cabz)
    oc=conc(p)*cabz;c=mix(c,'c98d6a',oc*.9);oe=orelha(p)*(1-oc)*cabz;c=mix(c,'8a4617',oe*ss(.1,-.5,n[:,2])*.7);c=mix(c,'6a3020',oc*ss(.03,.0,np.abs(np.linalg.norm((q-OR)*V([1,.9,0]),axis=1)-.012))*.55)
    bd=bocad(p);b=ss(.006,.001,bd)*(p[:,2]>.40)*cabz;c=mix(c,'2c0f0d',ss(.010,.003,bd)*(p[:,2]>.44)*.55*cabz);c=mix(c,'8c2f33',b)
    foc2=ss(.03,.012,np.linalg.norm(q-V([.028,.626,.535]),axis=1));bg=np.zeros(len(p))
    for x0,y0 in((.018,.628),(.03,.633),(.042,.630),(.022,.617),(.036,.619),(.047,.618)):bg=np.maximum(bg,ss(.0032,.0015,np.hypot(ax_-x0,p[:,1]-y0)))
    c=mix(c,'4a2413',bg*(p[:,2]>.49)*(1-b)*cabz);return np.clip(c,0,1),clar,b,oc
def oclusao(p,n):
    a=np.zeros(len(p))
    for h,w in((.012,.25),(.03,.35),(.07,.4)):a+=w*np.clip(sdf(p+n*h)/h,0,1)
    return .42+.58*np.clip(a*1.15,0,1)
exec(open('fam_b.py').read())
# ---------- textura ----------
at=xatlas.Atlas();wc_=wcab(P);esc_=1+.75*wc_*ss(.33,.45,Ti(P)[:,2])+.0;PA=P*(1-wc_)[:,None]+Tf(C0+(Ti(P)-C0)*esc_[:,None])*wc_[:,None]
at.add_mesh(PA.astype('f4'),I.astype('u4'),N.astype('f4'));co=xatlas.ChartOptions();co.max_iterations=1;po=xatlas.PackOptions();po.resolution=TEX;po.padding=4;po.bilinear=True;po.bruteForce=False
at.generate(co,po);vm,fi,uv=at[0];print('atlas',at.width,at.height,at.chart_count,'util',round(at.utilization,2),round(time.time()-t0,1))
uv=uv*V([at.width,at.height])/max(at.width,at.height)
@njit
def rast(uv,fi,T):
    tid=np.full((T,T),-1,np.int32);bc=np.zeros((T,T,3),np.float32)
    for f in range(len(fi)):
        a,b,c=uv[fi[f,0]]*T-.5,uv[fi[f,1]]*T-.5,uv[fi[f,2]]*T-.5;A=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(A)<1e-12:continue
        for y in range(max(0,int(min(a[1],b[1],c[1]))),min(T,int(max(a[1],b[1],c[1]))+2)):
            for x in range(max(0,int(min(a[0],b[0],c[0]))),min(T,int(max(a[0],b[0],c[0]))+2)):
                u=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/A;v=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/A
                if u>=-.02 and v>=-.02 and u+v<=1.02:tid[y,x]=f;bc[y,x,0]=1-u-v;bc[y,x,1]=u;bc[y,x,2]=v
    return tid,bc
tid,bc=rast(uv.astype('f8'),fi.astype('i8'),TEX);M=tid>=0;F_=fi[tid[M]];b_=bc[M].astype('f8');pt=(P[vm][F_]*b_[...,None]).sum(1);nt=nz((N[vm][F_]*b_[...,None]).sum(1));ft=fluxo(pt,nt)
C,cl,bo,oc=cor(pt,nt,ft)
if GOB:exec(open('pele.py' if not LIV else 'pele2.py' if not NV7 else 'pele3.py').read())
else:
    g1=fios(pt,ft,.0070,.042,14);g2=fios(pt,ft,.0030,.026,14);g3=fios(pt,ft,.0014,.014,12);st=lambda g:np.clip((g-g.mean())/(g.std()*2.2),-1,1)
    nu=1-np.maximum(bo,oc*.6);alt=(st(g1)*.55+st(g2)*.5+st(g3)*.35)*nu
    C=C*(1+(st(g1)*.16+st(g2)*.17+st(g3)*.13)*nu)[:,None]*V([1,1,1])+np.clip(st(g2)*st(g3),0,1)[:,None]*.05*nu[:,None]
    C=np.clip(C*oclusao(pt,nt)[:,None]**.8,0,1)
img=np.zeros((TEX,TEX,3),'f4');img[M]=C;H=np.zeros((TEX,TEX),'f4');H[M]=alt
def espalha(im,m):
    m=m.copy();k=np.ones((3,3),'f4')
    for _ in range(8):
        s=cv2.filter2D(im*(m[...,None] if im.ndim==3 else m),-1,k,borderType=cv2.BORDER_CONSTANT);q=cv2.filter2D(m.astype('f4'),-1,k,borderType=cv2.BORDER_CONSTANT);z=(~m.astype(bool))&(q>0);im[z]=(s[z].T/q[z]).T;m[z]=1
    return im,m
img,m2=espalha(img,M.astype('f4'));img[m2==0]=C.mean(0);H,_=espalha(H,M.astype('f4'))
s=1.1*TEX/2048*1.;gx=cv2.Sobel(H,-1,1,0,ksize=3)/8*2;gy=cv2.Sobel(H,-1,0,1,ksize=3)/8*2;nm=nz(np.stack([-gx*s,gy*s,np.ones_like(H)],-1))
enc=lambda im,q:cv2.imencode('.jpg',(np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,q])[1].tobytes()
JC=enc(img,90);JN=enc(cv2.resize((nm*.5+.5).astype('f4'),(TEX//2,)*2,interpolation=cv2.INTER_AREA),86);print('texturas KB',len(JC)//1024,len(JN)//1024,round(time.time()-t0,1))
lin=lambda c:np.where(c<=.04045,c/12.92,((np.clip(c,0,1)+.055)/1.055)**2.4)
PR=[]  # primitivas
jj,ww=top4(pesos(P));PR.append(dict(P=P[vm],N=N[vm],UV=uv,J=jj[vm],W=ww[vm],I=fi,mat=0))
# ---------- pelos em geometria ----------
def mechas(p,nn,d,len_,wd,lift,c0,c1,W,oc_,oo=None,seg=2,junta=10,cai=.30,sol=.085,mat=1,raiz=.66):
    # vizinhos convergem para o mesmo centro; cada peça termina em três pontas finas
    n_=len(p);cen=p[rng.choice(n_,max(n_//junta,1),replace=False)];_,ic=cKDTree(cen).query(p);puxa=cen[ic]-p;puxa-=nn*(puxa*nn).sum(1,keepdims=True);lm=len_[:,None]
    d=nz(d+rng.normal(0,sol,(n_,3)));d1=nz(d+nn*lift[:,None])
    if oo is not None and oo.any():sxo=np.sign(p[oo,0]);d1[oo]=nz(np.stack([-sxo*.15+rng.normal(0,.25,oo.sum()),.75+0*sxo,.55+0*sxo],1))
    d2=nz(d1+V([0,-cai,0])*np.clip(len_/.03,0,1)[:,None]-nn*.13);sd=nz(np.cross(d1,nn)+rng.normal(0,.16,(n_,3)));w=wd[:,None]*.5
    r=p-nn*.0015;S=[r]
    for k in range(1,seg+1):t=k/seg;S.append(r+d1*lm*(.42*2*t*(1-t)+.42*t*t)*1.0+d2*lm*.60*t*t+puxa*(.6*t))
    if seg==2:S[1]=r+d1*lm*.42+puxa*.22;S[2]=S[1]+d2*lm*.60+puxa*.38
    tom=(1+rng.normal(0,.075,n_)+.07*np.sin(ic*12.9898))*oc_;n1=nz(nn+d1*.12);n2=nz(nn+rng.normal(0,.08,(n_,3)))
    X=[r-sd*w,r+sd*w];Nn=[n1,n1];Cc=[c0*(raiz*tom)[:,None]]*2
    for k in range(1,seg):
        t=k/seg;g=np.sin(np.pi*min(1,.30+t*.62))*1.12 if seg>2 else 1.;cm=c0*(1-t)+c1*t;cm=c0 if seg==2 else cm
        X+=[S[k]-sd*w*1.05*g,S[k]-sd*w*.36*g,S[k]+sd*w*.36*g,S[k]+sd*w*1.05*g];Nn+=[nz(n2-sd*.22),n2,n2,nz(n2+sd*.22)];Cc+=[cm*(.93*tom)[:,None],cm*(.99*tom)[:,None],cm*(.95*tom)[:,None],cm*(.93*tom)[:,None]]
    a,b=S[-2],S[-1]-S[-2];j1,j2,j3=[rng.uniform(.72,1.05,n_)[:,None] for _ in range(3)];ab=rng.uniform(.9,1.7,(n_,1))*(1 if seg==2 else .8)
    X+=[a+b*j1-sd*w*ab,a+b*j2*1.1+sd*w*(ab-1.3)*.6,a+b*j3+sd*w*ab];Nn+=[nz(n2-sd*.3),n2,nz(n2+sd*.3)];Cc+=[np.clip(c1*((1.17+rng.normal(0,.06,n_))*tom)[:,None]+.025,0,1) for _ in range(3)]
    Q=np.stack(X,1);NQ=np.stack(Nn,1);cc=np.stack(Cc,1);m=Q.shape[1];F=[(0,3,2),(0,1,3),(1,4,3),(1,5,4)]
    for k in range(1,seg-1):o=2+4*(k-1);F+=[t for e in range(3) for t in((o+e,o+e+1,o+e+5),(o+e,o+e+5,o+e+4))]
    o=2+4*(seg-2);F+=[(o,o+1,m-3),(o+1,o+2,m-2),(o+2,o+3,m-1)]
    b=np.arange(n_)[:,None]*m;T=np.concatenate([b+V([t_]) for t_ in F]);g=np.cross(Q[:,1]-Q[:,0],Q[:,3]-Q[:,0]);iv=(g*nn).sum(1)<0;T=np.where(np.tile(iv,len(F))[:,None],T[:,::-1],T)
    J,W=top4(W);PR.append(dict(P=Q.reshape(-1,3),N=NQ.reshape(-1,3),C=lin(np.clip(cc.reshape(-1,3),0,1)),J=np.repeat(J,m,0),W=np.repeat(W,m,0),I=T.reshape(len(F),n_,3).transpose(1,0,2).reshape(-1,3),mat=mat,G=len(F)))
def amostra(dens,n):
    f=rng.choice(len(I),n,p=dens/dens.sum());u=rng.random((n,2));fl=u.sum(1)>1;u[fl]=1-u[fl];return P[I[f,0]]+(P[I[f,1]]-P[I[f,0]])*u[:,:1]+(P[I[f,2]]-P[I[f,0]])*u[:,1:]
if NPEL:
    ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);ce=P[I].mean(1);wc=wcab(ce);cw=ce;hc=Ti(ce);ce=np.where(wc[:,None]>.5,hc,ce);q=ce.copy();q[:,0]=np.abs(q[:,0])
    cabe=wc;bj=wc*ss(.05,.0,np.linalg.norm((q-V([.150,.620,.355]))*V([1,1,.8]),axis=1)-.030);pe=(1-wc)*ss(.13,.05,q[:,0])*ss(.17,.23,ce[:,2])*ss(.60,.55,ce[:,1])*ss(.33,.38,ce[:,1])
    top=wc*ss(.05,.02,q[:,0])*ss(.80,.83,ce[:,1])*(ce[:,2]>.27);nuca=(1-wc)*ss(.12,.2,ce[:,2])*ss(.40,.30,ce[:,2])*ss(.5,.6,ce[:,1])
    L=.017+.0*ar;L=L*(1-.45*ss(.35,.2,ce[:,1]));L=np.where(ce[:,1]<.09,.007,L);L=L*(1-cabe)+.011*cabe;L=np.where((ce[:,2]>.452)&(wc>.5),.0062,L)
    cot=ss(.02,-.01,np.abs(ce[:,1]-.22)-.03)*ss(.17,.14,ce[:,2])*(ce[:,2]>.05);bar=ss(-.2,-.7,N[I[:,0]][:,1])*ss(.30,.34,ce[:,1])*(ce[:,2]<.25)*(ce[:,1]<.5)
    L=L+.040*bj+.044*pe*ss(.41,.37,ce[:,2])+.006*pe+.030*top+.014*nuca+.012*cot+.012*bar;oe=orelha(hc)*wc;oc_=conc(hc)*wc;L=np.where(oe>.3,.010,L);L=np.where(oc_>.5,.030,L)
    dens=ar*(1+1.6*np.maximum(bj,pe)+1.2*cabe+3*top+.8*oe);dens*=(olhod(hc)>.0065)|(hc[:,2]<.42)|(wc<.5);dens*=~((bocad(hc)<.007)&(hc[:,2]>.42)&(wc>.5));dens*=ce[:,1]>.03*GX
    dens*=(np.linalg.norm(hc-V([0,.66-.005*RAP,.545+.038*RAP]),axis=1)>.022)|(wc<.5);dens*=1+1.3*wc*(hc[:,2]>.43);dens*=1-.92*np.maximum(brilho(cw,0)*(wc<.5),0);dens*=np.where(oc_>.5,ss(-.012,-.045,(np.abs(hc[:,0])-OR[0])),1)
    exec(open('fam_c.py').read())
    f=rng.choice(len(I),NPEL,p=dens/dens.sum());u=rng.random((NPEL,2));fl=u.sum(1)>1;u[fl]=1-u[fl];p=P[I[f,0]]+(P[I[f,1]]-P[I[f,0]])*u[:,:1]+(P[I[f,2]]-P[I[f,0]])*u[:,1:]
    nn=norm(p);d=fluxo(p,nn);wp=wcab(p);oo=conc(Ti(p))*wp>.5
    fino=(Ti(p)[:,2]>.44)&(wp>.5)
    len_=L[f]*1.18*rng.uniform(.78,1.2,NPEL);wd=np.where(fino,rng.uniform(.0026,.0042,NPEL),rng.uniform(.0044,.0074,NPEL))*ESPES*np.clip(len_/.018,.6,1.35)**.5
    lift=np.where((L[f]>.026)&(wp>.5),.52,np.where(L[f]>.03,.30,.17))*rng.uniform(.5,1.4,NPEL)
    c,_,_,_=cor(p,nn,d);c=np.where(oo[:,None],hx('ecd2a4' if not MOR else PAL[1]),c)
    mechas(p,nn,d,len_,wd,lift,c,c,pesos(p),oclusao(p,nn)**.7,oo)
    NPEL=globals().get('NPEL0',NPEL)
    if GOB:PR.pop()
# ---------- peças: olhos, nariz, dentes, garras, bigodes, cauda, pulseiras ----------
ULT=None
class Pc:
    def __init__(s):s.L=[]
    def add(s,P,N,C,W,I,cab=0):s.L.append((Tf(P) if cab else P,N,C,W,I))
    def fim(s,mat):
        if not s.L:return
        o=0;A=[[],[],[],[],[]]
        for P,N,C,W,I in s.L:
            for k,x in enumerate((P,N,C,W,I+o)):A[k].append(x)
            o+=len(P)
        P,N,C,W,I=[np.concatenate(x) for x in A];J,W=top4(W);PR.append(dict(P=P,N=N,C=lin(C),J=J,W=W,I=I,mat=mat))
osso=lambda k,n:np.tile(np.eye(NJ)[k],(n,1))
def grade(f,nu,nv,W,fech=True):
    if DET<.5 or callable(W) or W!=2 or nu!=40:nu,nv=dt(nu),dt(nv)  # superfície f(u,v), normais por diferença
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij');X,C=f(u.ravel(),v.ravel());i=np.arange(nu*nv).reshape(nu,nv);a,b,c,d=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel();T=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)])
    n=np.zeros_like(X);g=np.cross(X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]]);[np.add.at(n,T[:,k],g) for k in range(3)];G=n.reshape(nu,nv,3)
    if fech:G[:,0]+=G[:,-1];G[:,-1]=G[:,0]
    G[0]=G[0].sum(0) if np.ptp(X.reshape(nu,nv,3)[0],0).max()<1e-6 else G[0];G[-1]=G[-1].sum(0) if np.ptp(X.reshape(nu,nv,3)[-1],0).max()<1e-6 else G[-1]
    n=nz(G.reshape(-1,3));m=X.reshape(nu,nv,3).mean(1)[:,None].repeat(nv,1).reshape(-1,3)
    if ((X-m)*n).sum()<0:n=-n;T=T[:,::-1]
    global ULT;ULT=(X,f,nu,nv,fech)
    return X,n,C,W(X) if callable(W) else osso(W,len(X)),T
# olhos: íris laranja-avermelhada, pupila em fenda, brilho
OL=Pc();PC=Pc();MT_=Pc();IR=('f08a1c','b8300c') if not RAP else ('f6a62c','a8500e') if REP else LIVO[:2] if LIV else ('d79cf6','7a34c0') if GOB and ESP!='aerolin' else ('d8602c','5a160c') if GOB else ('c8fff4','48d8d0') if ESP=='noctivar' else ('ffb020','c86a08');PUP=.115 if not RAP else {'noctivar':.0001,'zorbin':.24,'zefirin':.22,'aerolin':.20,'nerebin':.20,'florbin':.24,'silvaris':.16,'calangui':.44,'calanguix':.13,'albadrag':.11,'lumenbra':.36,'almalux':.30,'tubalin':.42,'tubaris':.34,'carangui':.46,'carangax':.20,'pirolin':.34,'pirotek':.30,'mogulao':.30,'lumbraxa':.46,'veldrava':.20,'voltixa':.19,'tormantis':.16,'zenkron':.5,'aurelius':.06,'pedrin':.1,'rochelon':.1,'sanctelon':.1,'verdexa':.1,'nebulor':.1,'glacin':.1,'glacior':.1,'yetarion':.1,'marelis':.18,'gorbin':.22,'gorath':.16,'velbin':.22,'umbralis':.14,'verdanta':.30,'florantia':.24,'brotelha':.36,'vespero':.32,'umbrix':.16,'faiscote':.24,'brasara':.17,'kyubara':.12}[ESP]
for sx in(-1,1):
    c=OLHO*V([sx,1,1]);dr=nz(V([sx*.16,-.04,1.])) if not RL else nz(OD*V([sx,1,1]));e1=nz(np.cross([0,1,0],dr));e2=np.cross(dr,e1)
    def f(u,v):
        th=u*np.pi*.62;ph=v*2*np.pi;x=np.sin(th)*np.cos(ph);y=np.sin(th)*np.sin(ph);z=np.cos(th);X=c+RO_*(x[:,None]*e1+y[:,None]*e2+z[:,None]*dr);r=np.sin(th)
        ray=.5+.5*np.sin(ph*23+3*np.sin(ph*5));ir=hx(IR[0])*(1-ss(.28,.70,r))[:,None]+hx(IR[1])*ss(.28,.70,r)[:,None] if ESP!='voltixa' else hx(IR[0])*ss(.62,.36,r)[:,None]+hx(IR[1])*ss(.36,.62,r)[:,None];ir=ir*(.78+.34*ray*ss(.12,.4,r))[:,None]+hx('ffcf4a')*(ss(.34,.16,r)*.45*(ESP not in('zenkron','verdexa','nebulor','glacin','glacior','yetarion')))[:,None]
        w=ss(.70,.76,r);C=ir*(1-w)[:,None]+hx('3a1207')*w[:,None];w=ss(.78,.83,r);C=C*(1-w)[:,None]+hx('b98a50' if not GOB else ('efe6e0' if not RL else '7a3a10' if REP else LIVO[2]))*w[:,None]
        pu=ss(1.12,.86,np.hypot(x/PUP,y/(.50 if ESP not in('pirotek','mogulao','voltixa') else PUP)))*(ESP not in('zenkron','aurelius') and not NV9);C=C*(1-pu)[:,None]+hx('0a0302')*pu[:,None];C=C*(1-.55*ss(.15,.6,y))[:,None]
        lx,ly=-.20,.24;br=ss(.15,.09,np.hypot(x-lx,y-ly))+.5*ss(.07,.03,np.hypot(x-.2,y+.24));br=br*(0 if ESP in('zenkron','aurelius','verdexa') else 0 if ESP=='nebulor' else .45 if NV9 else 1);C=C+(1-C)*np.clip(br,0,1)[:,None];C=C*(.05 if ESP=='nebulor' else 1);return X,np.clip(C,0,1)
    OL.add(*grade(f,40,73,2),1)
OL.fim(3)
def esf(c,r,cor_,W,nu=18,nv=25,R=np.eye(3),fn=None):
    def f(u,v):
        th=u*np.pi;ph=v*2*np.pi;q=np.stack([np.sin(th)*np.cos(ph),np.cos(th),np.sin(th)*np.sin(ph)],1)
        if fn is not None:q=fn(q)
        X=V(c)+(q*V(r))@R.T;return X,(cor_(X,q) if callable(cor_) else np.tile(hx(cor_),(len(X),1)))
    return grade(f,nu,nv,W)
# nariz em T com narinas
def fnar(q):q=q.copy();q[:,0]*=1+.45*q[:,1];return q
def cnar(X,q):
    c=np.tile(hx('7c3a30'),(len(X),1));w=ss(.0062,.0035,np.hypot((np.abs(X[:,0])-.0125)*.8,X[:,1]-.6555));c=c*(1-w)[:,None]+hx('1c0705')*w[:,None];w=ss(.0016,.0008,np.abs(X[:,0]))*(X[:,1]<.659);return c*(1-.6*w)[:,None]*(.85+.3*ruido(X,900.)[:,None])
if not RAP:
    OL.L=[];OL.add(*esf((0,.659,.540),(.0215,.0145,.0135),cnar,2,36,57,fn=fnar),1)
    # língua e dentes
    OL.add(*esf((0,.571,.476),(.025,.0085,.040),lambda X,q:np.tile(hx('b8505a'),(len(X),1))*(1-.35*ss(.004,.001,np.abs(X[:,0])))[:,None],3,16,25,rot('x',6)),1);OL.fim(3)
elif not GOB:
    def cn2(X,q):c=np.tile(hx('2c1210'),(len(X),1));w=ss(.0045,.0025,np.hypot((np.abs(X[:,0])-.0080)*.8,X[:,1]-(.6505 if not CER else .640)));return c*(1-.8*w)[:,None]*(.85+.3*ruido(X,900.)[:,None])
    OL.L=[];OL.add(*esf((0,.6535,.5785) if not(CER or MOR) else (0,.6415,.5745) if CER else (0,.6535,.5385),(.0150,.0112,.0110) if not CER else (.0205,.0145,.0110),cn2,2,30,41,fn=fnar),1);(CER or GOB) or OL.add(*esf((0,.6085,.496 if not MOR else .470),(.0165,.0035,.042),lambda X,q:np.tile(hx('c0525c'),(len(X),1)),3,14,21,rot('x',-3)),1);OL.fim(3)
def tubo(pts,raio,corf,W,nu=20,nv=13,ach=1):
    pts=V(pts,float);from scipy.interpolate import CubicSpline;s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];s/=s[-1];cs=CubicSpline(s,pts)
    def f(u,v):
        X=cs(u);t=nz(cs(u,1));a=nz(np.cross(t,np.where(np.abs(t[:,:1])>.8,V([[0,0,1.]]),V([[1.,0,0]]))));b=np.cross(t,a);ph=v*2*np.pi;r=raio(u);return X+(np.cos(ph)*r)[:,None]*a+(np.sin(ph)*r*ach)[:,None]*b,corf(u,v,X)
    return grade(f,nu,nv,W)
gr=lambda a,b:lambda u,v,X:hx(a)*(1-u)[:,None]+hx(b)*u[:,None]
con=lambda r:lambda u:r*np.sqrt(np.clip(1-u,0,1))*(1-.35*u)
for sx in(-1,1):
    if CER or GOB:pass
    elif RAP:
        DZ=-.036*MOR;PC.add(*tubo([(sx*.0135,.6285,.553+DZ),(sx*.0140,.6205,.5555+DZ),(sx*.0132,.6120,.5535+DZ)],con(.0034),gr('d9c08a','fffaf0'),2,12,9),1)
        PC.add(*tubo([(sx*.0105,.6105,.545+DZ),(sx*.0108,.6165,.5465+DZ),(sx*.0103,.6225,.5455+DZ)],con(.0026),gr('d9c08a','fffaf0'),3,10,9),1)
    else:
        PC.add(*tubo([(sx*.0305,.613,.526),(sx*.0320,.590,.533),(sx*.0295,.566,.529)],con(.0078),gr('d9c08a','fffaf0'),2),1)
        PC.add(*tubo([(sx*.0225,.560,.505),(sx*.0238,.578,.510),(sx*.0225,.594,.509)],con(.0054),gr('d9c08a','fffaf0'),3),1)
        for k in range(3):
            PC.add(*tubo([(sx*(.004+k*.0068),.609,.541-k*.001),(sx*(.004+k*.0068),.6035,.542-k*.001),(sx*(.004+k*.0068),.598,.541-k*.001)],con(.0033),gr('dcc797','fffaf0'),2,8,9),1)
            PC.add(*tubo([(sx*(.0035+k*.0055),.560,.512),(sx*(.0035+k*.0055),.5665,.513),(sx*(.0035+k*.0055),.572,.512)],con(.0028),gr('dcc797','fffaf0'),3,8,9),1)
    # garras
    for z,b in((.268,(5,7)),(-.165,(9,11))) if not(CER or MOR) else ():
        for x,dz in((-.049,-.012),(-.0175,.008),(.0175,.008),(.049,-.012)):
            z0=z+.060*GX+dz+.027*GX;PC.add(*tubo([(sx*.169+x*GX,.037*GX,z0-.004),(sx*.169+x*1.05*GX,.032*GX,z0+.018*GX),(sx*.169+x*1.05*GX,.010*GX,z0+.030*GX)],con(.0080*GX),gr(*(('8a6a48','f3e6c8') if not RAP else ('4a2018','2a0e0a'))),b[sx>0],14,11))
    # bigodes
    for k,(y,g) in () if CER or MOR else enumerate(((.634,.16),(.627,.02),(.62,-.12),(.631,.32))):
        a=V([sx*(.044+.004*(k%2)),y,.526]) if not RAP else V([sx*(.0225+.003*(k%2)),y+.008,.545]);PC.add(*tubo([a,a+V([sx*.055,.055*g+.004,-.004]),a+V([sx*.118,.118*g-.012,-.03])],lambda u:.0011*(1-u)+.0002,gr('f6ead0','fffdf6'),2,9,6),1)
from scipy.interpolate import CubicSpline
if not RAP:
    # cauda: placas de quitina sobrepostas
    from scipy.interpolate import CubicSpline
    tp=V([(0,.475,-.27),(0,.535,-.365),(0,.655,-.465),(0,.80,-.515),(0,.945,-.487),(0,1.055,-.395),(0,1.112,-.27),(0,1.112,-.155)]);s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(tp,axis=0),axis=1))];s_/=s_[-1];cs=CubicSpline(s_,tp)
    tw=old[1]['POSITION'];tm=(old[1]['JOINTS_0'][:,0]>=12)|(old[1]['JOINTS_0'][:,0]==1);TW=np.zeros((len(tw),NJ));[np.add.at(TW,(np.arange(len(tw)),old[1]['JOINTS_0'][:,k]),old[1]['WEIGHTS_0'][:,k]/255.) for k in range(4)]
    sel=tm&(np.abs(tw[:,0])<.07)&(tw[:,2]<-.17);KT2=cKDTree(tw[sel]);TW=TW[sel]
    def pcau(X):d,i=KT2.query(X,k=10);w=1/(d+.02)**2;w/=w.sum(1,keepdims=True);return (TW[i]*w[...,None]).sum(1)
    NS=10;QT=dict(solvarion=('2c1420','5c2a34','c0704a'),aurelion=('24163c','4c2c66','e8a640')).get(ESP,('3a1c1c','6e3a2c','b06a40'))
    for k in range(NS):
        a,b=k/NS-.012,(k+1)/NS+.028;rk=.050*(1-.42*k/NS)
        def f(u,v):
            t=a+(b-a)*u;X=cs(np.clip(t,0,1))+cs(np.clip(t,0,1),1)*(t-np.clip(t,0,1))[:,None];T=nz(cs(np.clip(t,0,1),1));A=np.tile(V([[1.,0,0]]),(len(u),1));Bn=np.cross(T,A);ph=v*2*np.pi;cs_=np.cos(ph);sn=np.sin(ph)
            r=rk*(.70+.34*ss(0,.22,u)*1-.10*(u-.5)**2-.30*ss(.80,1,u)+.07*ss(.62,.76,u)*ss(.9,.8,u));dors=np.clip(-sn,0,1) if (Bn[len(u)//2]@V([0,0,0]))else np.clip(sn,0,1)
            cr=np.exp(-((np.mod(ph-np.pi/2+np.pi,2*np.pi)-np.pi)/.20)**2);lt=np.exp(-((np.abs(np.mod(ph-np.pi/2+np.pi,2*np.pi)-np.pi)-.95)/.16)**2);es=ss(.15,.72,u)*ss(1,.80,u);r=r*(1+.42*cr*es+.20*lt*es)
            r=r*(1+.035*(ruido(X*1.+np.stack([cs_,sn,0*sn],1)*.05,70.,k*7)-.5)*4);Y=X+(cs_*r)[:,None]*A+(sn*r)[:,None]*Bn
            g=ruido(Y,45.,3.);g2=ruido(Y*V([1,1,1]),190.);C=hx(QT[0])*(1-g)[:,None]+hx(QT[1])*g[:,None];C=C*(.62+.62*g2)[:,None];C=C*(1-.6*ss(.16,.0,u))[:,None];C=C*(1-.55*ss(.86,1,u))[:,None]
            C=C+hx(QT[2])*(.42*(cr+.6*lt)*es)[:,None]+hx('d08a50' if ESP!='aurelion' else 'c87a18')*((.35 if ESP!='aurelion' else .95)*ss(.66,.76,u)*ss(.86,.78,u))[:,None];w=ss(.2,-.8,sn);C=C*(1-.55*w)[:,None]+hx('6b4032')*(.55*w)[:,None];return Y,np.clip(C,0,1)
        X,N_,C,_,T=grade(f,22,49,14);cm=cs((k+.5)/NS)[None];PC.add(X,N_,C,.35*np.repeat(pcau(cm),len(X),0)+.65*pcau(X),T)
    # bulbo translúcido de veneno e ferrão
    end=cs(1.);wd_=lambda X:np.tile(.0*np.eye(NJ)[13]+np.eye(NJ)[14],(len(X),1))
    def bul(X,q):
        h=ss(1.03,1.13,X[:,1]);g=ruido(X,38.);C=hx('f7a427')*(1-h)[:,None]+hx('7d2f14')*h[:,None];C=C*(.8+.35*g)[:,None];ve=ss(.5,.56,ruido(X,30.,40.))*ss(.62,.56,ruido(X,30.,40.));C=C*(1-.45*ve)[:,None];m=np.exp(-((X[:,0])/.007)**2)*ss(.0,.5,q[:,1]);return np.clip(C*(1-.4*m)[:,None]+hx('fff0a0')*(.35*ss(1.075,1.03,X[:,1]))[:,None],0,1)
    MT_.add(*esf((0,1.082,-.082),(.056,.052,.078),bul,wd_,36,49,rot('x',28),fn=lambda q:q*(1+.05*np.sin(np.arctan2(q[:,0],q[:,1])*8)*(1-np.abs(q[:,2]))**1)[:,None]))
    MT_.add(*tubo([(0,1.050,-.028),(0,1.010,.012),(0,.955,.020),(0,.905,-.004)],lambda u:.0235*(1-u)**.8+.0004,gr('f2a12a','4a1c0c'),wd_,26,21));MT_.fim(4)
    PC.fim(2)
else:PC.fim(2)
exec(open('extras.py').read().replace('if RAP:',"if SP['fam']=='rap':"))
GR=Pc();MB=Pc()
if CER or MOR:exec(open('extras2.py').read())
OU=Pc()
if ESP in('solvexa','solvarion'):
  for sx,b in((-1,5),(1,7)):
      ct=V([sx*.1610,.112,.212]);R=rot('x',14)@rot('z',sx*5)
      def f(u,v):a=u*2*np.pi;q=v*2*np.pi;r=.0068*(1+.22*np.cos(a*22)*np.abs(np.cos(a*11)));X=np.stack([np.cos(a)*(.0625+r*np.cos(q)),r*np.sin(q)*1.25,np.sin(a)*(.0625+r*np.cos(q))],1);return ct+X@R.T,np.tile(hx('e2a93c'),(len(u),1))*(.72+.4*np.cos(a*11)**2)[:,None]
      X,n_,C,W,T=grade(f,133,15,b);c=np.stack([np.cos(np.linspace(0,2*np.pi,dt(133))).repeat(dt(15))*.0625,np.zeros(dt(133)*dt(15)),np.sin(np.linspace(0,2*np.pi,dt(133))).repeat(dt(15))*.0625],1)@R.T+ct
      if ((X-c)*n_).sum()<0:n_=-n_;T=T[:,::-1]
      OU.add(X,n_,C,W,T);OU.add(*esf(ct+R@V([sx*.02,-.004,.068]),(.0085,.0105,.0065),lambda X,q:np.tile(hx('3fb6c9'),(len(X),1)),b,12,17))
      for g in(-.9,-.45,.45,.9):OU.add(*tubo([ct+R@V([np.sin(g)*.066,-.002,np.cos(g)*.066]),ct+R@V([np.sin(g)*.071,-.010,np.cos(g)*.072]),ct+R@V([np.sin(g)*.072,-.021,np.cos(g)*.074])],con(.0048),gr('d8c08c','fff6df'),b,9,9))
  OU.fim(5)
# ---------- grava ----------
bufs=[];bv=[];acs=[];TRM=fecha_trama() if 'Tx' in globals() else None
def pb(x,alvo=None):
    o=sum(map(len,bufs));x=x+b'\0'*(-len(x)%4);bufs.append(x);v={'buffer':0,'byteOffset':o,'byteLength':len(x)};alvo and v.update(target=alvo);bv.append(v);return len(bv)-1
def pa(x,ct,tp,norm=False,mm=False,alvo=34962):
    a={'bufferView':pb(x.tobytes(),alvo),'componentType':ct,'count':len(x) if x.ndim>1 else x.size,'type':tp};norm and a.update(normalized=True);mm and a.update(min=x.min(0).tolist() if x.ndim>1 else [float(x.min())],max=x.max(0).tolist() if x.ndim>1 else [float(x.max())]);acs.append(a);return len(acs)-1
ps=[]
if ESP in('lumbraxa','veldrava'):  # sapo agachado: encurta as pernas sem mexer no resto
    baixa=(lambda y:np.interp(y,[0,.05,.20,3.],[0,.043,.118,2.918])) if ESP=='lumbraxa' else (lambda y:np.interp(y,[0,.05,.28,3.],[0,.044,.210,2.930]))
    for q_ in PR:q_['P']=q_['P'].copy();q_['P'][:,1]=baixa(q_['P'][:,1])
    JW=V(JW,float);JW[2:,1]=baixa(JW[2:,1])
if ESP in('lumbraxa','veldrava'):  # sapo agachado: encurta as pernas sem mexer no resto
    baixa=(lambda y:np.interp(y,[0,.05,.20,3.],[0,.043,.118,2.918])) if ESP=='lumbraxa' else (lambda y:np.interp(y,[0,.05,.28,3.],[0,.044,.210,2.930]))
    for q_ in PR:q_['P']=q_['P'].copy();q_['P'][:,1]=baixa(q_['P'][:,1])
    JW=V(JW,float);JW[2:,1]=baixa(JW[2:,1])
# junta as peças de mesmo material: menos chamadas de desenho no celular
JT={}
for q in PR:JT.setdefault((q['mat'],'UV' in q),[]).append(q)
PR=[]
for (m_,_),L_ in JT.items():
    # mechas embaralhadas no fim da lista: o jogo pode desenhar só uma parte delas, sem trocar de modelo
    o=0;I_=[];mc=[]
    for q in L_:
        i_=q['I']+o;o+=len(q['P'])
        if q.get('G'):mc+=list(i_.reshape(-1,q['G'],3))
        else:I_.append(i_)
    nuc=sum(map(len,I_))
    if mc:I_+=[mc[k] for k in np.random.default_rng(5).permutation(len(mc))]
    PR.append({**{k_:np.concatenate([q[k_] for q in L_]) for k_ in L_[0] if k_ not in('I','mat','G')},'I':np.concatenate(I_),'mat':m_,'nuc':nuc if mc else None})
for q in PR:
    A={'POSITION':pa(q['P'].astype('<f4'),5126,'VEC3',mm=True)};n8=np.c_[np.round(nz(q['N'])*127),np.zeros(len(q['P']))].astype('i1')
    A['NORMAL']=pa(n8,5120,'VEC3',True);bv[acs[-1]['bufferView']]['byteStride']=4
    if 'C' in q:A['COLOR_0']=pa(np.c_[np.round(np.clip(q['C'],0,1)*65535),np.full(len(q['P']),65535)].astype('<u2'),5123,'VEC4',True)
    if 'UV' in q:A['TEXCOORD_0']=pa(q['UV'].astype('<f4'),5126,'VEC2')
    A['JOINTS_0']=pa(q['J'],5121,'VEC4');A['WEIGHTS_0']=pa(q['W'],5121,'VEC4',True)
    i=q['I'].ravel();g=len(q['P'])>65535;ps.append({'attributes':A,'indices':pa(i.astype('<u4' if g else '<u2'),5125 if g else 5123,'SCALAR',alvo=34963),'material':q['mat'],**({'extras':{'nucleo':int(q['nuc'])}} if q.get('nuc') is not None else {})})
def cop(k):
    a=j['accessors'][k];x=ac(j,B,k);acs.append({**{z:a[z] for z in a if z not in('bufferView','byteOffset')},'bufferView':pb(x.tobytes())});return len(acs)-1
mp={};c_=lambda k:mp.setdefault(k,None) or mp.update({k:cop(k)}) or mp[k]
exec(open('anima.py').read())
sk=ossos()
ims=[{'bufferView':pb(x),'mimeType':'image/jpeg'} for x in(JC,JN)+(TRM or ())]
m=lambda r,me=0,**k:{'pbrMetallicRoughness':{'metallicFactor':me,'roughnessFactor':r,**k.pop('p',{})},**k}
mats=[m(.82,p={'baseColorTexture':{'index':0}},normalTexture={'index':1,'scale':1},name='pele') if not LIV else m(.70 if ESPI else .47 if TUB else .50 if not NV7 else .50 if CGX else .44 if RAN else .47 if MAN else .58 if MON else .82 if GOL else .86 if MUS else .80 if GEL else .66,p={'baseColorTexture':{'index':0}},normalTexture={'index':1,'scale':1},name='pele_luz' if ESPI else 'pele_runa' if ESP in('rochelon','sanctelon') else 'pele_ouro' if ESP=='aurelius' else 'pele_agua' if ESP=='tubaris' else 'pele',**({'emissiveTexture':{'index':0},'emissiveFactor':[.030,.018,.06] if ESPI else [.12,.075,.025] if ESP=='aurelius' else [.12,.20,.24]} if ESPI or ESP in('tubaris','aurelius') else {})),m(.78,doubleSided=True,name='pelo'),m(.5,name='quitina'),m(.10 if ESP!='nebulor' else 1.,name='olho',emissiveFactor=[.02,.006,0] if not NV9 else [.42,.20,.03] if GOL else [.01,.09,.24] if ESP in('glacior','yetarion') else [0,0,0]),m(.16,name='veneno',emissiveFactor=[.16,.05,0]),m(.28 if not GOL else .46,.25 if not GOL else .40,name='ouro',emissiveFactor=[.05,.03,0] if not GOL else [.02,.012,0]),m(1.,doubleSided=True,name='fogo',extensions={'KHR_materials_unlit':{}}),m(.8,doubleSided=True,name='pelo_quente',emissiveFactor=[.22,.070,.004] if ESP!='kyubara' else [.09,.020,.006]),m(.12,name='gema',emissiveFactor=[.045,.012,.11]),m(.22,name='brasa',emissiveFactor=[.55,.035,.02] if ESP=='noctivar' else [.03,.10,.12]),m(.66,doubleSided=True,name='trama',**(dict(p={'baseColorTexture':{'index':2}},normalTexture={'index':3,'scale':1}) if TRM else {})),m(.10,name='pele_gelo') if GEL else m(.06,p={'baseColorFactor':[1,1,1,.84]},doubleSided=True,alphaMode='BLEND',name='pele_bolha')][:12 if ESP=='nebulor' or GEL else 11 if TRM else 10]
J={'asset':{'version':'2.0','generator':'esculpe.py'},'extensionsUsed':['KHR_mesh_quantization','KHR_materials_unlit'],'extensionsRequired':['KHR_mesh_quantization'],'scene':j.get('scene',0),'scenes':j['scenes'],'nodes':NOS,'skins':sk,'animations':an,'meshes':[{'primitives':ps}],'materials':mats,'textures':[{'source':0,'sampler':0},{'source':1,'sampler':0}]+([{'source':2,'sampler':0},{'source':3,'sampler':0}] if TRM else []),'samplers':[{'magFilter':9729,'minFilter':9987}],'images':ims,'accessors':acs,'bufferViews':bv,'buffers':[{'byteLength':sum(map(len,bufs))}]}
x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y)
print(OUT,'tri',sum(len(q['I']) for q in PR),[len(q['I']) for q in PR],'vert',sum(len(q['P']) for q in PR),'MB',round((len(x)+len(y))/1e6,2),round(time.time()-t0,1),'s')
