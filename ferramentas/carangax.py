# Carangax (031): guerreiro de casco espinhoso, pinça de um lado e foice do outro. uso: python3 carangax.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME='Carangax'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'crusta.py')).read())
rg=np.random.default_rng(31);esp=lambda p:np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)
# ---- manto: cúpula inclinada, mais alta atrás, que afina num focinho em bico
CC=V((0,.470,-.085));CR=V((.245,.205,.305));_c,_s=np.cos(.20),np.sin(.20)
def beira(z):return .395-.085*ss(.02,.36,z)+.055*ss(-.08,-.36,z)
def cupula(a):
    y,z=a[...,1]-CC[1],a[...,2]-CC[2];q=np.stack([a[...,0],y*_c+z*_s,-y*_s+z*_c],-1);q=np.stack([q[...,0],np.where(q[...,1]>0,q[...,1],q[...,1]*.62),q[...,2]],-1);d=eli(q,(0,0,0),CR)
    d=un(d,caps(a*V((1,1,1),f4),(0,.440,.120),(0,.350,.385),.150,.036),.11);d=un(d,caps(a,(0,.665,-.10),(0,.415,.330),.030,.016),.050)   # quilha do dorso ao focinho
    d=un(d,caps(a,(.030,.398,.372),(.158,.492,.180),.018,.028),.026);return d   # sobrancelha brava
EY=V((.0875,.392,.281));ED=nz(V((.62,.02,.80)));RO_=.0335
NL=nz(V((-.42,.88,.22)));NB=nz(V((.25,-.95,.15)))
def olho(p):return L(esp(p)-EY.astype(f4))-RO_
def palpebra(a):q=a-EY.astype(f4);r=L(q);s_=np.maximum(r-RO_-.0075,-(r-RO_+.004));return np.minimum(np.maximum(s_,.0125-q@NL.astype(f4)),np.maximum(s_,.0215-q@NB.astype(f4)))
def casco(p):
    a=esp(p);d=cupula(a);u=a[...,1]-beira(a[...,2]);d=d-.0075*np.exp(-((u-.010)/.012)**2)+.0045*np.exp(-((u-.034)/.010)**2);c=np.maximum(d,-u*.85);h=np.maximum(0,.010-np.abs(d+u*.85))/.010;c=c+h*h*.0025
    e=eli(a,EY+ED*.018,(.030,.026,.034));return un(-un(-c,e,.012),palpebra(a),.010)
def corpo(p):
    a=esp(p);d=eli(a,(0,.355,-.02),(.205,.125,.300));d=un(d,eli(a,(0,.318,.235),(.112,.072,.115)),.05);w=ss(.33,.29,a[...,1]);an=np.arctan2(a[...,2]+.02,np.maximum(a[...,0],1e-6));g_=np.abs(((an/.30+.5)%1)-.5)*.30*np.hypot(a[...,0],a[...,2]+.02);return d+.006*w*np.exp(-(g_/.008)**2)
# ---- espinhos do dorso, serrilha da beirada e barba
ES=Espinhos();cas=lambda p:casco(p)
def espeta(x,z,l,r,ab=.0,sobe=.32,cor=0,curva=.22):
    l*=1.22;X,n=pousa(cas,(x,.62-.4*abs(x),z));d=n*sobe*.74+V((ab*np.sign(x),.10,-1.));ES.poe(X-n*.010,d,n,l,r*1.08,2.3,curva*1.5,cor=cor)
for x,z,l,r in((0,-.035,.120,.036),(0,-.150,.165,.044),(0,-.255,.175,.044),(0,-.345,.150,.038)):espeta(x,z,l,r,0,.55,1 if z<-.2 else 0)
for s in(1,-1):
    for x,z,l,r in((.085,-.075,.120,.037),(.095,-.190,.155,.043),(.085,-.300,.150,.040),(.165,-.030,.105,.034),(.178,-.135,.135,.040),(.165,-.245,.145,.040),(.135,-.330,.125,.034)):espeta(s*x,z,l*rg.uniform(.92,1.08),r,.34 if x>.13 else .16,.48,1 if z<-.18 else 0)
    for k in range(12):   # serrilha: pontas para fora, para baixo e para trás
        z=.300-.052*k;X=V((s*.24,beira(z)+.012,z))
        for _ in range(16):
            q=X[None].astype(f4);dd=float(cupula(esp(q))[0]);X[0]-=s*dd*.8
        l=(.062+.062*np.sin(np.pi*min(1,(k+1)/9)))*rg.uniform(.9,1.15);ES.poe(X-V((s*.012,0,0)),V((s*(.95-.03*k),-.34+.05*k,-.10-.085*k)),(0,1,0),l,.026+.008*np.sin(np.pi*k/11),1.8,.12,cor=1 if k>8 else 0)
    ES.poe(V((s*.150,.486,.190)),V((s*.75,.50,-.35)),(0,1,0),.070,.020,1.5,.25)   # ponta da sobrancelha
    for k,(x,y,z,l) in enumerate(((.020,.292,.338,.060),(.050,.290,.322,.066),(.080,.292,.292,.062),(.105,.298,.250,.054),(.034,.284,.300,.048),(.068,.280,.268,.050))):ES.poe((s*x,y,z),V((s*(.25+x*3),-1.,.55-.1*k)),(0,.4,1),l,.0135,1.3,.30,cor=2)
ES.poe((0,.352,.402),(0,-.42,1),(0,1,.3),.050,.024,1.2,-.25);ES.poe((0,.296,.345),(0,-1,.6),(0,.4,1),.058,.0135,1.3,.3,cor=2);
# ---- pernas grossas
PF=Fila();PJ=Fila();PERNAS=[]
for i,(az,l,z0) in enumerate(((27,1.03,.112),(1,1.10,.010),(-24,1.10,-.075),(-49,1.06,-.158))):
    for s,c in((1,'E'),(-1,'D')):
        r=V((s*np.cos(np.radians(az)),0,np.sin(np.radians(az))));y=V((0,1.,0));H_=V((s*.150,.304,z0));K_=H_+r*.155*l+y*.066;A_=H_+r*.268*l-y*.130;F_=H_+r*.292*l;F_[1]=.004;n=f'p{i}{c}';PERNAS.append(dict(n=n,H=H_,K=K_,F=F_,i=i,s=s,r=r));e=nz(K_-H_);g_=nz(A_-K_);h=nz(F_-A_)
        PJ.poe([H_-r*.050,H_+e*.020],[.044,.038],3,o=n+'a');PF.poe([H_+e*.014,H_+(K_-H_)*.55+y*.010,K_-e*.002],[.032,.041,.043,.037],6,o=n+'a',t='coxa');PJ.poe([K_-e*.006,K_+g_*.014],[.035,.031],2,o=n+'b')
        PF.poe([K_+g_*.012,K_+g_*.075+r*.006,K_+g_*.115],[.029,.036,.037,.031],5,o=n+'b',t='canela');PJ.poe([K_+g_*.112,K_+g_*.126],[.0295,.028],2,o=n+'b');PF.poe([K_+g_*.125,(K_+g_*.125+A_)/2+r*.006,A_],[.026,.032,.0325,.027],5,o=n+'b',t='canela')
        PJ.poe([A_-g_*.004,A_+h*.010],[.025,.022],2,o=n+'b');PF.poe([A_+h*.009,A_+h*.060+r*.014,F_],[.0205,.0235,.0150,.0035],7,o=n+'b',t='unha')
        ES.poe(K_+y*.026-e*.012,y*.8+r*.6,-e,.038,.0125,1.2,.1,osso=n+'a');ES.poe(A_-g_*.018+r*.020,r*.8-y*.35,y,.030,.0105,1.2,.1,osso=n+'b')
PF.pronto();PJ.pronto()
# ---- braço da pinça (direita dela) e braço da foice (esquerda dela)
PALMA=[[(.02,0,.120),(.16,.0,.200),(.34,-.02,.235)],[(.36,-.09,.200),(.60,-.215,.155),(.84,-.190,.100),(1.06,-.020,.020)]];DEDO=[[(.42,.165,.100),(.58,.250,.118),(.80,.230,.085),(1.02,.075,.018)]]
DEN=[(.56,-.055,.040,0,0),(.655,-.072,.038,0,0),(.75,-.080,.034,0,0),(.84,-.078,.028,0,0),(.62,.142,.030,0,1),(.71,.148,.028,0,1),(.80,.142,.024,0,1)]
BF=Fila();BJ=Fila();BR={};PI={}
def braco(c,S_,E_,P_,B,r):
    S_,E_,P_=V(S_),V(E_),V(P_);BR[c]=dict(c=c,S=S_,E=E_,P=P_,e1=E_-S_,e2=P_-E_,B=B);a=nz(E_-S_);b=nz(P_-E_);BJ.poe([S_-a*.050,S_+a*.025],[r*1.05,r*.90],3,o='br'+c);BF.poe([S_+a*.020,(S_+E_)/2,E_],[r*.74,r*.98,r*1.03,r*.88],6,o='br'+c);BJ.poe([E_-a*.008,E_+b*.016],[r*.84,r*.80],2,o='pu'+c);BF.poe([E_+b*.014,(E_+P_)/2,P_-b*.004],[r*.74,r*1.0,r*1.04,r*.88],6,o='pu'+c);BJ.poe([P_-b*.008,P_+B[0]*.030],[r*.84,r*.84],2,o='ga'+c);return a,b
_u=V((-.06,-1.,.26));_v=V((1.,-.05,.10));k=Pinca((-.440,.452,.300),_u,_v,.400,PALMA,DEDO,DEN,1.25);PI['D']=k;a,b=braco('D',(-.190,.430,.165),(-.335,.560,.225),(-.440,.452,.300),k.B,.052)
for t_,dv in((.30,.0),(.62,.01),(.92,.0)):q=V((-.190,.430,.165))+(V((-.335,.560,.225))-V((-.190,.430,.165)))*t_;ES.poe(q+V((0,.036,-.012)),V((-.35,1,-.35)),b,.046,.0150,1.3,.15,osso='brD')
for u_,v_,l in((.10,-.17,.030),(.26,-.235,.040),(.42,-.285,.044),(.58,-.355,.042),(.73,-.345,.036),(.87,-.285,.028)):ES.poe(k.mundo((u_,v_+.025,0)),k.B[0]*.55-k.B[1],k.B[2],l,.0150,1.3,-.10,osso='gaD')   # serrilha de fora
for u_,v_,l in((.52,.330,.030),(.68,.325,.028)):ES.poe(k.mundo((u_,v_,0)),k.B[0]*.55+k.B[1],k.B[2],l,.0125,1.3,-.10,osso='deD')
# foice: meia-lua de marfim num quadro próprio (u para cima, v para fora, w espessura)
_wf=V((.520,.575,.118));_uf=nz(V((-.28,1.,-.08)));_vf=V((1.,.10,.16));_vf=nz(_vf-_uf*(_vf@_uf));FB=np.stack([_uf,_vf,np.cross(_uf,_vf)]);a,b=braco('E',(.195,.432,.125),(.340,.475,.140),(.452,.556,.122),FB,.050)
R1,R2=.315,.276;C1=V((-.030,-.180));C2=V((.004,-.338))   # círculo de fora e de dentro (u,v)
def lam(p):   # contorno da lâmina: (distância 2D, u, v, w)
    q=((p-_wf.astype(f4))@FB.T.astype(f4));u,v,w=q[...,0],q[...,1],q[...,2];an=np.arctan2(u-C2[0],v-C2[1]);sr=np.abs(((an*7.2+.15)%1)-.5)*2;r2=R2+.016*ss(.45,1.,sr)*ss(-.72,-.60,an)*ss(.02,-.10,an)-.010*ss(.72,.86,np.abs(an))
    return np.maximum(np.hypot(u-C1[0],v-C1[1])-R1,r2-np.hypot(u-C2[0],v-C2[1])),u,v,w
def foice(p):
    d2,u,v,w=lam(p);h=.0235*np.sqrt(np.clip(-d2/.062,0,1))+.0016;return np.where(d2<0,np.maximum((np.abs(w)-h)*.80,d2),np.sqrt(np.maximum(d2,0)**2+np.maximum(np.abs(w)-.0016,0)**2)).astype(f4)
def punho_f(p):return un(caps(p,V((.452,.556,.122)),_wf-_vf*.040,.044,.040),caps(p,_wf-_vf*.062-_uf*.055,_wf-_vf*.058+_uf*.062,.029,.029),.03)   # engaste que segura a lâmina
for s_,l in((1,.075),(-1,.060)):ES.poe(_wf-_vf*.062+_uf*s_*.055,_uf*s_*.9-_vf*.35,-_vf,l,.0220,1.2,.2,osso='gaE')
ES.poe(V((.340,.475,.140))+V((0,.034,.0)),V((.2,1,-.25)),(1,0,0),.050,.0165,1.3,.1,osso='brE');ES.poe(V((.396,.520,.130))+V((-.026,.028,0)),V((-.55,.9,-.1)),(0,0,1),.040,.0140,1.3,.1,osso='puE')
BF.pronto();BJ.pronto();ES.pronto()
# ---- arabescos
def ramo(x,y,a,c,giro,w=1.,filhos=((.38,.42,1),(.62,.30,-1))):   # haste principal (giro em voltas) e filhas que nascem dela
    s_=np.sign(giro);k=abs(giro)*2*np.pi/c;k0=.16*k;m=voluta(x,y,a,c,s_*k0,s_*(k0+(k-k0)*3.4),.0050*w,60,2.4);R=[m]
    for t,q,l in filhos:
        i=int(t*60);x0,y0,_=m[i];x1,y1,_=m[i+1];h=np.arctan2(y1-y0,x1-x0);cc=c*q;kk=1.25*2*np.pi/cc;R.append(voluta(x0,y0,h-l*s_*.25,cc,-l*s_*kk*.2,-l*s_*kk*2.9,.0040*w,40,2.2))
    return R
for s in(1,-1):
    assenta(cas,(s*.070,.610,.060),(s,0,0),(0,.35,-1),ramo(-.040,-.150,1.62,.36,-1.45)+ramo(-.052,-.060,1.72,.17,1.2,.75,()),'casco')
    assenta(cas,(s*.185,.520,.015),(0,0,-1),(-s*.55,1,0),ramo(-.165,-.075,.50,.38,1.45)+ramo(.045,-.075,.20,.20,1.3,.8,((.45,.4,1),)),'casco')
    assenta(cas,(s*.075,.470,.265),(s,0,0),(0,.6,-1),ramo(-.045,-.070,1.35,.17,-1.2,.75,()),'casco');assenta(cas,(s*.125,.500,.170),(s,0,0),(0,.5,-1),ramo(-.030,-.060,1.30,.21,-1.35,.8,((.42,.42,1),)),'casco')
k=PI['D']
for z in(1,-1):f=lambda p,k=k:k.palma(p);assenta(f,k.mundo((.27,.0,z*.2)),k.B[0],k.B[1],ramo(-.075,-.030,.10,.25,1.45,.85)+ramo(.030,-.060,-.35,.16,1.1,.75,()),'pincaD')
for z in(1,-1):
    for (u0,v0),e,c_ in(((-.02,-.030),1,ramo(.0,.0,.25,.30,-1.2,1.05,((.30,.42,-1),(.55,.32,1)))),((-.03,-.032),-1,ramo(.0,.0,.25,.36,-1.2,1.05,((.28,.40,-1),(.52,.34,1)))),((-.01,.045),1,ramo(.0,.0,-.20,.17,1.3,.85,((.45,.4,-1),))),((-.03,.040),-1,ramo(.0,.0,-.25,.20,1.3,.85,((.45,.4,-1),)))):
        assenta(foice,_wf+_uf*u0+_vf*v0+FB[2]*z*.02,_uf*e,_vf,c_,'foice')
fecha_ouro()
EXT=dict(foice=foice)
def pecas(p):
    yield 'corpo',corpo(p);yield 'casco',casco(p);yield 'perna',PF.d(p);yield 'junta',np.minimum(PJ.d(p),BJ.d(p));yield 'braco',BF.d(p);yield 'olho',olho(p);yield 'espinho',ES.d(p);yield 'foice',foice(p);yield 'punho',punho_f(p)
    k=PI['D'];yield 'palmaD',k.palma(p);yield 'dedoD',k.dedo(p);yield 'dentepD',k.dente(p,0);yield 'dentedD',k.dente(p,1)
def dist(p):
    d=dict(pecas(p));r=un(d['corpo'],d['casco'],.004)
    for n,k in(('junta',.012),('perna',.003),('braco',.003)):r=un(r,d[n],k)
    r=un(r,un(d['punho'],d['foice'],.004),.004);r=un(r,un(un(d['palmaD'],d['dentepD'],.005),un(d['dedoD'],d['dentedD'],.005),.003),.003);r=un(r,d['espinho'],.012);return np.minimum(r,d['olho'])
LO=V((-.68,-.02,-.64));HI=V((.78,.98,.60));lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('olho','foice');LUZ_=('olho',);PEDACO=90
def fio(n,P):
    if n=='casco':a=np.arctan2(np.abs(P[:,0]),P[:,1]-.36);return np.c_[a*13.,P[:,2]*7.+a*1.5,np.sign(P[:,0])*.2]
    if n=='corpo':return P*V((20.,30.,20.))
    if n in('palmaD','dedoD'):q=PI['D'].loc(P);return np.c_[q[:,0]*3.,q[:,1]*9.,q[:,2]*9.]
    return P*26.
def marcas(n,P):return ouro(P,{'casco':'casco','palmaD':'pincaD','foice':'foice'}.get(n,'nada'))
def relevo(n,P):
    if n=='olho':return np.zeros(len(P))
    if n=='casco':k=marcas(n,P);d,_,i=cel(P,40.,7,.9);u=P[:,1]-beira(P[:,2]);k=np.where(u<.036,9.,k);return .0022*ss(1.6,.8,k)+.0018*ss(.32,.10,d)*(i<.45)*ss(1.8,2.6,k)+.0030*(ru(fio(n,P),1.,2.,3)-.5)
    if n=='foice':q=lam(P);return .0016*ss(1.6,.8,marcas(n,P))+.0012*(ru(np.c_[np.arctan2(q[1]-C1[0],q[2]-C1[1])*6,np.hypot(q[1]-C1[0],q[2]-C1[1])*120,q[3]*0],1.,2.,3)-.5)
    if n=='espinho':i,t,_=ES.acha(P);return .0012*np.sin(t*2*np.pi*4+3*ru(P,30.,1.))*ss(.9,.4,t)+.0020*(ru(P,70.,2.,3)-.5)
    if n=='palmaD':return .0020*ss(1.6,.8,marcas(n,P))+.0024*(ru(P,55.,2.,3)-.5)
    if n in('perna','braco'):i,t,d=(PF if n=='perna' else BF).acha(P);return .0014*np.sin(t*2*np.pi*4)*ss(.1,.4,t)*.5+.0018*(ru(P,80.,2.,3)-.5)
    return .0018*(ru(P,90.,2.,3)-.5)
def pinta(n,P,N):
    m=len(P);a=esp(P);r3=ru(P,34.,7.,3);r1=ru(P,11.,3.,3)
    if n=='olho':
        c=pinta_olho(P,N,[(EY*V((s,1,1)),RO_) for s in(1,-1)],('0a3f9a','3cc4ff','d8ffff'),(.62,.02,.80),58,(.13,.70),'f0a050');return c
    if n=='foice':
        d2,u,v,w=lam(P);an=np.arctan2(u-C1[0],v-C1[1]);R_=np.hypot(u-C1[0],v-C1[1]);f1=ru(np.c_[an*5,R_*90,w*0],1.,2.,3);c=np.tile(hx('ecc988'),(m,1));c=mix(c,'fff0c4',.80*ss(.45,.72,f1));c=mix(c,'c98a4c',.55*ss(.46,.24,f1));c=mix(c,'b9683a',.55*ss(-.050,-.095,d2)*0+.55*ss(.16,.05,np.hypot(u,v+.04)));c=mix(c,'fff8de',.75*ss(-.016,-.004,d2));c=mix(c,'a8543a',.45*ss(.62,.95,np.abs(an))*ss(.5,.7,r3));c=mix(c,'8a5a78',.30*ss(.0,-.8,N[:,1]))
        k=marcas(n,P);c=mix(c,'8a3420',.45*ss(2.4,1.3,k));o=mix(np.tile(hx('e07a2a'),(m,1)),'ffc45a',ss(.8,.1,k));w_=ss(1.12,.80,k)[:,None];return c*(1-w_)+o*w_
    c=esmalte(P,N,fio(n,P),{'casco':-.10,'corpo':-.25}.get(n,-.02));c=mix(c,'c8261f',.25)
    if n=='casco':
        u=P[:,1]-beira(P[:,2]);k=np.where(u<.036,9.,marcas(n,P));d,_,i=cel(P,40.,7,.9);c=mix(c,'8a1a5a',.60*ss(-.12,-.34,P[:,2]+.10*(r1-.5)));c=mix(c,'ff9a48',.34*ss(.05,.30,P[:,2])*ss(.0,.8,N[:,1]));c=mix(c,'ffb05c',.60*ss(.26,.10,d)*(i<.30)*ss(1.8,2.6,k));c=mix(c,'6a1230',.70*ss(.052,.030,u)*ss(.018,.030,u));c=mix(c,'f07a3a',.70*ss(.022,.004,u))
        q=np.linalg.norm((a-EY)*V((1,1.1,1)),axis=1);c=mix(c,'4a0c24',.70*ss(.052,.040,q)*ss(-.002,-.014,(a-EY)@NL));li=np.abs(np.linalg.norm(a-EY,axis=1)-RO_-.0075);c=mix(c,'ff9a4c',.65*ss(.006,.002,li)*ss(.2,.7,N[:,2]+.4));b=np.minimum(np.linalg.norm(np.cross(a-V((.030,.398,.372)),nz(V((.128,.094,-.192)))),axis=1),9);c=mix(c,'ff9a4a',.45*ss(.030,.012,b)*ss(.2,.8,N[:,1])*ss(.16,.2,P[:,2]));return doura(c,k,P)
    if n=='corpo':an=np.arctan2(a[:,2]+.02,np.maximum(a[:,0],1e-6));g_=np.abs(((an/.30+.5)%1)-.5)*.30*np.hypot(a[:,0],a[:,2]+.02);w=ss(.335,.29,P[:,1]);b=mix(np.tile(hx('d8804a'),(m,1)),'f4b878',ss(.45,.7,r3));b=mix(b,'7a2434',.85*ss(.012,.003,g_));b=mix(b,'6a2a58',.55*ss(-.3,-.95,N[:,1]));c=mix(c,'6a1230',.45);return c*(1-w[:,None])+b*w[:,None]
    if n=='espinho':
        i,t,_=ES.acha(P);cor=np.array([x['cor'] for x in ES.info])[i];tt=t+.16*(r3-.5);c=mix(c,'8c1630',.55*ss(.30,.02,tt));c=mix(c,'ff9a48',.70*ss(.35,.75,tt)*(cor!=1));c=mix(c,'ffe0a0',.75*ss(.74,.98,tt)*(cor!=1));c=mix(c,'a02468',.60*(cor==1)*ss(.15,.7,tt));c=mix(c,'f4a07c',.70*(cor==1)*ss(.74,1.,tt));return mix(c,'7a1a30',.35*(cor==2)*ss(.6,.1,tt))
    if n[:6] in('dentep','dented'):return mix(np.tile(hx('ffdc9a'),(m,1)),'d88a50',ss(.6,.4,r3))
    if n in('palmaD','dedoD'):
        q=PI['D'].loc(P);u,v=q[:,0],q[:,1];r=.05*(r3-.5);w=ss(.50,.66,u)*(ss(-.17,-.08,v+r) if n=='palmaD' else ss(.225,.15,v+r));c=mix(c,'a01a30',.45*ss(.20,.02,u));c=mix(c,'ffb866',.80*w);tr=ss(.55,.85,np.sin(u*2*np.pi*9+v*7+3*(r3-.5))*.5+.5)*ss(.10,.24,np.abs(v+.02)+.1*(r1-.5));c=mix(c,'ffc266',.55*tr*ss(.12,.2,u)*ss(.95,.7,u)*(1-w));c=mix(c,'5a0e26',.90*ss(.84,1.0,u+r));return doura(c,marcas(n,P),P)
    if n=='junta':c=mix(np.tile(hx('d06a34'),(m,1)),'f0a860',ss(.45,.7,r3));c=mix(c,'8a2430',.55*ss(.55,.9,np.sin((P[:,0]*1.3+P[:,1]+P[:,2])*330)*.5+.5));return mix(c,'6a1a34',.60*ss(.2,-.7,N[:,1]))
    if n=='punho':c=mix(c,'7a1430',.45*ss(.5,.35,r1));return mix(c,'ffb45c',.55*ss(.60,.75,np.sin(((P-_wf)@_uf)*180)*.5+.5)*.7)
    F=PF if n=='perna' else BF;i,t,_=F.acha(P);un_=np.array([x.get('t')=='unha' for x in F.info])[i];c=mix(c,'6a1230',.70*ss(.16,.02,t));c=mix(c,'ffc870',.80*ss(.80,.88,t)*ss(1.02,.95,t)*(1-un_));c=mix(c,'ffae58',.60*ss(.72,.92,np.sin(t*2*np.pi*3.2+3.*(r3-.5)+1.)*.5+.5)*ss(.2,.35,t)*ss(.78,.70,t)*(1-un_)*ss(.0,.5,N[:,1]+.35));return mix(c,'4a0a22',.92*un_*ss(.35,.80,t+.10*(r3-.5)))
def rugo(n,X):return {'olho':.05,'casco':.36,'corpo':.55,'junta':.55,'foice':.30,'espinho':.42}.get(n,.40)+.18*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):k=marcas(n,X);return C*np.where(k<1.05,.45 if n!='foice' else .25,.38 if n=='olho' else .03)[:,None]
def chamas():return None
BOL=[((-.62,.360,.150),.0160,'bo1'),((-.585,.300,.200),.0095,'bo1'),((.300,.330,.420),.0135,'bo0'),((.340,.270,.400),.0085,'bo0'),((.02,.250,-.52),.0125,'bo2')]
def extra():return[bolhas(BOL)]
O=dict(base=(None,(0,0,0)),corpo=('base',(0,.360,0)))
for c in'ED':b=BR[c];O['br'+c]=('corpo',b['S']);O['pu'+c]=('br'+c,b['E']);O['ga'+c]=('pu'+c,b['P'])
O['deD']=('gaD',PI['D'].ju)
for q in PERNAS:O[q['n']+'a']=('corpo',q['H']);O[q['n']+'b']=(q['n']+'a',q['K'])
for n,p_ in(('bo0',(.32,.30,.41)),('bo1',(-.60,.33,.17)),('bo2',(.02,.25,-.52))):O[n]=('base',p_)
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n in('perna','braco','espinho'):F={'perna':PF,'braco':BF,'espinho':ES}[n];i=F.acha(P)[0];W[np.arange(len(P)),np.array([I[x['o']] for x in F.info])[i]]=1;return W
    if n=='junta':
        i1,t1,d1=PJ.acha(P);i2,t2,d2=BJ.acha(P);k=np.where(d1<d2,np.array([I[x['o']] for x in PJ.info])[i1],np.array([I[x['o']] for x in BJ.info])[i2]);t=np.where(d1<d2,t1,t2);pa=np.array(PAI)[k];w=ss(.15,.85,t);W[np.arange(len(P)),k]=w;W[np.arange(len(P)),pa]+=1-w;return W
    if n in('foice','punho'):W[:,I['gaE']]=1;return W
    if n in('palmaD','dentepD'):W[:,I['gaD']]=1;return W
    if n in('dedoD','dentedD'):W[:,I['deD']]=1;return W
    W[:,I['corpo']]=1;return W
# ---- movimentos: pesado, baixo, ameaçador
def comuns(p,f,ab=(0,0),ol=1.):
    for k,(h,n) in enumerate(((0,1),(.45,1),(.75,1))):u=(n*f+h)%1.;p[f'bo{k}']=dict(t=(.018*np.sin(2*np.pi*(u*2+h)),-.16+.40*u,0),s=(max(.02,float(ss(.0,.22,u)*ss(1.,.86,u))),)*3)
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
        p=dict(corpo=dict(t=(.006*sn(f,1,.1),-.008+.010*sn(f,1),0),r=(1.4*sn(f,1,.2),1.8*sn(f,1,.35),1.*sn(f,1,.05))));comuns(p,f);cl=max(0,sn(f,1,.05))**2*(.5+.5*sn(f,4));bra(p,gx(RE,(3*sn(f,1,.4),5*sn(f,1,.55),3*sn(f,1,.3))),gx(RD,(4*sn(f,1,.15),3*sn(f,1,.4),0),6-16*cl));pes(p,lambda q:q['F']);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def anda(N,A_,er,beta,bal,inc):
        ps=[]
        for f in np.linspace(0,1,N):p=dict(corpo=dict(t=(bal*sn(f,1,.25),.004+.014*(A_/.2)*abs(sn(f,1)),0),r=(inc+1.*sn(f,2),2.5*sn(f,1),bal*180*sn(f,1,.05))));comuns(p,f);bra(p,gx(RE,(4*sn(f,2),4*sn(f,1,.2),4*sn(f,1))),gx(RD,(6*sn(f,1,.2),0,4*sn(f,1,.3)),5));pes(p,lambda q:passada(q,f,A_,er,beta,(q['i']*.25+(.5 if q['s']>0 else 0)+(.08 if q['i']%2 else 0))%1,.016));ps.append(p)
        ps[-1]=ps[0];return ps
    R['walk']=quadros(np.linspace(0,.6,25),anda(25,.250,.075,.55,.012,2),True);R['run']=quadros(np.linspace(0,.6,31),anda(31,.360,.115,.38,.016,6),True)
    # golpe: ergue a foice para trás e desce cortando para a frente, com o corpo inteiro
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,26),.16,.20,.24]);f=t/T_;C_=lambda l,z:curva([(0,z)]+l+[(1,z)],f)
    dE=lambda e1,e2,u,v,a=0:V([*nz(V(e1,float)),*nz(V(e2,float)),*u,*v,a],float)
    cE=dE((.75,.65,-.25),(.25,.95,-.35),(-.10,.55,.85),(.15,.85,-.55));mE_=dE((.65,.50,.55),(.10,.75,.65),(-.05,.90,-.10),(.10,.45,.90));gE=dE((.45,.12,.90),(-.10,-.05,1),(-.05,.93,-.45),(-.10,-.42,.95));fE=dE((.38,-.05,.95),(-.20,-.30,1),(-.10,.72,-.75),(-.15,-.75,.70));cD=dE((-.75,.75,-.05),(-.65,-.10,.70),(.10,-.70,.80),(1,.1,0),24);gD=dE((-.85,.55,-.35),(-.75,-.65,.05),(-.25,-.95,-.10),(1,-.2,.1),10)
    xE=C_([(p_,cE),(.20/T_,mE_),(i_,gE),(.60,fE)],RE);xD=C_([(p_,cD),(i_,gD),(.60,gD)],RD);b=C_([(p_,(-.015,.012,-.085)),(i_,(-.02,-.012,.135)),(.60,(-.02,-.020,.125))],(0,-.008,0));r=C_([(p_,(-11,24,4)),(i_,(11,-20,-4)),(.60,(12,-24,-4))],(0,0,0));z=C_([(p_,(0,)),(i_,(1,)),(.62,(1,)),(.74,(.5,))],(0,))[:,0];ps=[]
    for k in range(len(t)):p=dict(corpo=dict(t=tuple(b[k]),r=tuple(r[k])));comuns(p,f[k]);bra(p,xE[k],xD[k]);pes(p,lambda q:q['F']+V((0,.034*np.sin(np.pi*z[k]) if q['i']==0 else 0,(.060 if q['i']==0 else .025 if q['i']==1 else 0)*z[k])));ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;hE=dE((.72,.35,.55),(.30,.85,.40),(-.20,.95,.10),(.55,.10,.80));hD=dE((-.65,.70,.35),(-.45,-.25,.85),(.25,-.80,.55),(1,.1,0),-6);b=C_([(.24,(0,-.035,-.080)),(.6,(0,-.015,-.03))],(0,-.008,0));r=C_([(.24,(-13,-10,-6)),(.6,(4,3,2))],(0,0,0));xE=C_([(.24,hE),(.6,(hE+RE)/2)],RE);xD=C_([(.24,hD),(.6,(hD+RD)/2)],RD);ps=[]
    for k in range(len(t)):p=dict(corpo=dict(t=tuple(b[k]),r=tuple(r[k])));comuns(p,f[k]);bra(p,xE[k],xD[k]);pes(p,lambda q:q['F']);ps.append(p)
    R['hit']=quadros(t,ps)
    # derrota: recua, as pernas cedem e o casco desaba; foice e pinça batem no chão
    t=np.linspace(0,.95,32);f=t/.95;q_=lambda l,z:curva([(0,z)]+l,f);y=q_([(.18,(.035,)),(.55,(-.215,)),(.66,(-.190,)),(.78,(-.222,)),(1,(-.225,))],(0,))[:,0];r=q_([(.18,(-14,6,5)),(.55,(9,8,-9)),(.68,(5,8,-11)),(1,(7,9,-11))],(0,0,0));en=ss(.15,.70,f)
    mE=dE((.90,.10,.15),(.80,-.10,.45),(-.62,.20,.75),(.70,.42,.35));mD=dE((-.85,.05,.30),(-.55,-.35,.70),(.25,-.06,.95),(.95,.10,-.25),16);xE=q_([(.25,(RE*.7+mE*.3)),(.62,mE),(1,mE)],RE);xD=q_([(.25,(RD*.7+mD*.3)),(.62,mD),(1,mD)],RD);ps=[]
    for k in range(len(t)):
        p=dict(base=dict(r=(0,0,0)),corpo=dict(t=(0,float(y[k]),float(-.05*en[k])),r=tuple(r[k])));comuns(p,f[k]*.4)
        for j in range(3):p[f'bo{j}']=dict(s=(max(.02,1-3*f[k]),)*3)
        bra(p,xE[k],xD[k]);pes(p,lambda q:q['F']+V((q['r'][0]*.085*en[k],0,q['r'][2]*.085*en[k]+.03*en[k]*(-1)**q['i'])));ps.append(p)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));al=[np.percentile(pele(mundo_ossos(p),sub)[:,1],.5) for p in ps]
    for p,v in zip(ps,al):p['base']['t']=(0,float(max(0,-v+.004)),0)
    R['defeat']=quadros(t,ps);return R
if __name__=='__main__':roda()
