# Bicabra (058) e Duplosso (059): cobra de duas cabeças, uma em cada ponta do corpo.
# uso: python3 serpentes.py saida.glb bicabra|duplosso voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=[sys.argv[0],sys.argv[1]]+sys.argv[3:];ESP=sys.argv[2];OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME=ESP.capitalize();DUP=ESP=='duplosso'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'folhas.py')).read())
S2=((1,'E'),(-1,'D'))
if not DUP:
    MEIA=[(.270,.606,.136,.034,0,-1,.15),(.256,.619,.070,.047,0,-.6,.8),(.236,.578,.000,.054,0,-.1,1),(.226,.480,-.026,.060,.05,.12,1),(.244,.375,.012,.069,.12,.2,1),(.282,.262,.062,.079,.25,.10,1),(.300,.150,.066,.083,.40,-.35,.9),(.262,.088,-.006,.080,.20,-1,.3),(.180,.086,-.086,.077,0,-1,0),(.100,.130,-.140,.075,0,-1,0),(.040,.192,-.160,.074,0,-1,0),(0,.206,-.164,.074,0,-1,0)]
    HC,GY,GP,KC=V((.272,.602,.190)),14.,7.,1.22
else:
    MEIA=[(.264,.748,.110,.036,0,-1,.15),(.246,.765,.040,.050,0,-.6,.8),(.222,.725,-.030,.055,0,-.1,1),(.212,.615,-.060,.062,.05,.12,1),(.236,.490,-.020,.072,.12,.2,1),(.282,.350,.050,.084,.25,.10,1),(.300,.205,.088,.090,.40,-.2,.9),(.245,.098,.100,.088,.10,-1,.4),(.100,.092,.120,.084,0,-1,0),(-.070,.098,.030,.081,0,-1,0),(-.200,.090,-.110,.078,0,-1,0),(-.190,.092,-.260,.076,0,-1,0),(-.075,.170,-.320,.075,0,-1,0),(0,.225,-.325,.075,0,-1,0)]
    HC,GY,GP,KC=V((.268,.752,.176)),12.,12.,1.20
def linha(s):
    P=[]
    for i,q in enumerate(MEIA):
        x,y,z,r,vx,vy,vz=q
        if DUP and s<0 and 7<=i<=9:y+=(.0,.150,.075)[i-7]   # a metade direita passa por cima
        P.append((x*s,y,z,r,vx*s,vy,vz))
    return V(cr([V(p,float) for p in P],440))
LN_={s:linha(s) for s,_ in S2};KL={s:cKDTree(LN_[s][:,:3]) for s in LN_};CP={s:np.r_[0,np.cumsum(np.linalg.norm(LN_[s][1:,:3]-LN_[s][:-1,:3],axis=1))] for s in LN_};LQ={s:np.asarray([[*a[:3],*b[:3],a[3],b[3]] for a,b in zip(LN_[s][:-5:5],LN_[s][5::5])],f4) for s in LN_}
RH={s:Ry(np.radians(GY*s))@Rx(np.radians(GP)) for s in(1,-1)};HP={s:HC*V((s,1,1)) for s in(1,-1)};cab=lambda p,s:((p-HP[s].astype(f4))@RH[s].astype(f4))/KC;daca=lambda q,s:HP[s]+RH[s]@V(q,float)*KC
ab_=lambda q:np.concatenate([np.abs(q[...,:1]),q[...,1:]],-1)
AJ=20. if not DUP else 24.;HJ=V((0,-.014,-.050)) if not DUP else V((0,-.020,-.050));RJ=Rx(np.radians(AJ));jaw=lambda q:(q-HJ.astype(f4))@RJ.astype(f4)+HJ.astype(f4)
OL=(V((.0480,.0150,.0400)),.0190) if not DUP else (V((.0400,.0165,.0330)),.0125)
def cabeca(q):
    a=ab_(q)
    if not DUP:
        d=eli(q,(0,.004,-.030),(.066,.046,.066));d=un(d,eli(q,(0,.001,.045),(.054,.037,.072)),.04);d=un(d,eli(q,(0,-.002,.102),(.037,.027,.040)),.03);d=un(d,eli(a,(.042,-.010,-.040),(.034,.030,.052)),.02);d=un(d,caps(a,(.034,.0270,.076),(.0575,.0330,-.004),.0085,.0120),.020)
        d=-un(-d,(q[...,1]+.0135+.012*ss(.02,.12,q[...,2])*0+.006*np.cos(q[...,2]*26)),.006);d=-un(-d,L(a-V((.0150,.0120,.1330),f4))-.0050,.003)
        return np.minimum(d,caps(a,(.0205,-.008,.106),(.0205,-.040,.112),.0052,.0012))
    d=eli(q,(0,.010,-.035),(.060,.049,.064));m=q*V((1.,1.18,1.),f4);d=un(d,caps(m,(0,.012,.02),(0,-.006,.150),.044,.0245),.03);d=un(d,caps(a,(.040,-.004,.030),(.062,-.012,-.050),.0125,.0130),.014);d=un(d,caps(a,(.020,.036,.070),(.050,.036,.004),.0085,.0120),.012)
    for x0,x1,r in(((.034,.040,-.060),(.066,.080,-.150),.0135),((.050,.014,-.075),(.092,.030,-.150),.0105),((.014,.050,-.070),(.024,.105,-.150),.0100)):d=un(d,caps(a,x0,x1,r,.0018),.010)
    d=-un(-d,eli(a,(.046,.0165,.0345),(.0225,.0145,.0270)),.006);d=-un(-d,eli(a,(.060,.002,-.020),(.016,.015,.022)),.006);d=-un(-d,eli(a,(.0150,.0120,.1500),(.0065,.0070,.0150)),.004);d=-un(-d,(q[...,1]+.017),.005)
    for k in range(9):z=.040+.0145*k;x=.0385-.0165*(k/8)**1.6;l=.017+.016*(k==7)+.006*(k%2);d=np.minimum(d,caps(a,(x,-.012,z),(x*.98,-.014-l,z+.004),.0052,.0010))
    return d
def mandib(q):
    q=jaw(q);a=ab_(q)
    if not DUP:d=eli(q,(0,-.018,.030),(.052,.021,.098));d=np.maximum(d,q[...,1]+.0150-.006*np.cos(q[...,2]*26)*0);return un(d,eli(a,(.040,-.022,-.040),(.018,.014,.030)),.012)
    d=capsulas(a,[[.052,-.022,-.055,.044,-.040,.010,.0135,.0125],[.044,-.040,.010,.024,-.042,.118,.0125,.0095],[.024,-.042,.118,-.004,-.043,.143,.0095,.0110]],.012)
    for k in range(8):z=.036+.0140*k;x=.0375-.0135*(k/7)**1.5;l=.014+.013*(k==7)+.005*(k%2);d=np.minimum(d,caps(a,(x,-.038,z),(x*.98,-.032+l*.9,z+.003),.0048,.0010))
    return d
def olho_(q):return L(ab_(q)-OL[0].astype(f4))-OL[1]
def dois(p,f,c,R):
    d=np.full(p.shape[:-1],9.,f4)
    for s,_ in S2:d=np.minimum(d,so(p,daca(c,s),R,lambda x:f(cab(x,s))*KC))
    return d
def coord(P,s):
    d,i=KL[s].query(P,k=2,workers=-1);w=1/(d+1e-4)**2;fi=(i*w).sum(1)/w.sum(1);n=len(LN_[s]);i0=np.clip(np.round(fi).astype(int),5,n-6);e=LN_[s][i0+5,:3]-LN_[s][i0-5,:3];e/=np.linalg.norm(e,axis=1,keepdims=True);v=LN_[s][i0,4:7];v=v-(v*e).sum(1,keepdims=True)*e;v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-9;q=P-LN_[s][i0,:3];b=np.cross(e,v);an=np.arctan2((q*b).sum(1),(q*v).sum(1));return an,np.interp(fi,np.arange(n),CP[s]),d[:,0]-LN_[s][i0,3],fi/n   # ângulo 0 = barriga
def lado(P):
    a,b=coord(P,1),coord(P,-1);k=a[2]<=b[2];return [np.where(k,x,y) for x,y in zip(a,b)]+[k]
def escamas(a,b):
    h=np.zeros(a.shape);I=np.zeros(a.shape);X=np.zeros(a.shape);U=np.zeros(a.shape)
    for dr in(0,1):r=np.floor(b)-dr;k=a+.5*(r%2);i=np.floor(k);x=2*(k-i-.5);u=(b-r)/1.55;w=1.06*np.sqrt(np.clip(1-np.clip(u,0,1)**2.4,0,1));m=(u<1)&(np.abs(x)<w);z=(.25+.75*np.clip(u,0,1))*(1-.55*(x/np.maximum(w,.05))**2);h=np.where(m,z,h);X=np.where(m,x,X);U=np.where(m,u,U);n=np.sin(i*12.9898+r*78.233)*43758.5453;I=np.where(m,n-np.floor(n),I)
    return h,I,X,U
def pele_(P):  # relevo e desenho: escamas nas costas, placas na barriga
    an,l,_,t,k=lado(P);bar=ss(1.10,.98,np.abs(an));NA=(11 if not DUP else 12)/np.pi;h,i,x,u=escamas((np.abs(an)-1.05)*NA*(np.sign(an))+.0,l/.0205);pl=(l/.034)%1;hp=ss(0,.16,pl)*(1-.55*pl);return an,l,t,bar,h,i,pl,hp
def corpo(p):
    d=np.minimum(capsulas(p,LQ[1],.012),capsulas(p,LQ[-1],.012));m=np.abs(d)<.022
    if m.any():an,l,t,bar,h,i,pl,hp=pele_(p[m].astype(float));d=d.copy();d[m]-=(((1-bar)*.0052*h+bar*.0050*hp)*ss(.0,.05,l)).astype(f4)
    return np.maximum(d,.004-p[...,1])
# ---- nadadeiras em raios e línguas
def dorso(s,u,r_=1.):
    i=int(np.clip(u*440,4,435));q=LN_[s];e=nz(q[i+4,:3]-q[i-4,:3]);v=q[i,4:7]-e*(q[i,4:7]@e);v=nz(v);return q[i,:3]-v*q[i,3]*.86*r_,-v,e
def leque(s,u0,u1,n,alt,osso,inc=.55,w=.017,cor=1,arco=None):
    for k in range(n):
        x=k/max(n-1,1);u=u0+(u1-u0)*x;b,d,e=dorso(s,u);y=arco(x) if arco else .12+.80*x;d=nz(d+V((0,2.4,0))) if DUP and arco else d;l=alt*(np.sin(np.pi*np.clip(y,.05,.95))**.7)*(1+.10*np.sin(k*2.3));v=e*inc;fita([b,b+(d+v*.35)*l*.42,b+(d+v*.75)*l*.78,b+(d+v*1.25)*l*1.02],w*(1.15-.2*x),e,osso(u) if callable(osso) else osso,cor,1.1,perf=(1.25,1.2,1.10,.95,.72,.40,.05),rasg=.03)
ob=lambda s:(lambda u:'n2'+s if u<.13 else 'n1'+s if u<.34 else 'n0'+s if u<.55 else 'c0'+s)
if not DUP:
    for s,n in S2:leque(s,.800,.998,10,.100,'meio',.55*s*-1,.021,1,lambda x,s=s:.10+.40*x if s>0 else .90-.40*x)
else:
    for s,n in S2:leque(s,.055,.310,15,.165,ob(n),.80,.022);leque(s,.30,.44,6,.055,ob(n),.8,.013)
if DUP:   # crista do meio: um leque só, do lado de cá ao de lá do arco
    _K=np.concatenate([LN_[1][330:],LN_[-1][330:]]);_K=_K[np.argsort(_K[:,0])]
    for k in range(14):
        x=-.125+.250*k/13;y_=np.interp(x,_K[:,0],_K[:,1]);z=np.interp(x,_K[:,0],_K[:,2]);sl=(np.interp(x+.02,_K[:,0],_K[:,1])-np.interp(x-.02,_K[:,0],_K[:,1]))/.04;l=.185*np.sin(np.pi*(.16+.70*k/13))**.9*(1+.09*np.sin(k*2.3));b=V((x,y_+.062*np.sqrt(1+sl*sl),z));v=V((-.42,0,0));u_=V((0,1.,0));fita([b,b+(u_+v*.35)*l*.42,b+(u_+v*.75)*l*.78,b+(u_+v*1.25)*l*1.02],.0225,(1.,0,0),'meio',1,1.1,perf=(1.25,1.2,1.10,.95,.72,.40,.05),rasg=.03)
for s,n in S2:
    q=[daca(c,s) for c in((0,-.020,.060),(0,-.026,.115),(0,-.030,.160),(0,-.040,.190))]
    if DUP:q=[daca(c,s) for c in((0,-.045,.040),(0,-.055,.110),(0,-.070,.165),(0,-.092,.200))]
    lx=RH[s]@V((1.,0,0));fita(q,.0085,lx,'lin'+n,2,1.1,perf=(1,1,.9,.8,.7),n=10,rasg=0)
    for z in(1,-1):e=nz(q[3]-q[2]);fita([q[3]-e*.012,q[3]+e*.018+lx*z*.008,q[3]+e*.036+lx*z*.020,q[3]+e*.050+lx*z*.024+V((0,.006,0))],.0050,lx,'lin'+n,2,1.,perf=(1,.9,.7,.15),n=8,rasg=0)
fecha_fitas()
def pecas(p):
    yield 'pele',corpo(p);yield 'cab',dois(p,cabeca,(0,.01,.02),.24);yield 'mand',dois(p,mandib,(0,-.04,.03),.22);yield 'olho',dois(p,olho_,(0,.016,.036),.10);yield 'fita',fitas(p)
def dist(p):
    d=dict(pecas(p));r=un(d['pele'],d['cab'],.020)
    for k in('mand','olho'):r=np.minimum(r,d[k])
    return un(r,d['fita'],.004)
_a,_b=FT[0].reshape(-1,3).min(0)-.03,FT[0].reshape(-1,3).max(0)+.03;_c=np.concatenate([LN_[1][:,:3],LN_[-1][:,:3]]);LO=np.minimum(_a,_c.min(0)-.12);HI=np.maximum(_b,_c.max(0)+.12);HI=np.maximum(HI,V([0,HC[1]+.16,HC[2]+.24]));LO[1]=-.004;lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('olho','mand');LUZ_=('olho',);PEDACO=60
def loc(P):
    s=np.where(P[:,0]>0,1,-1);q=np.zeros(P.shape)
    for z in(1,-1):m=s==z;q[m]=cab(P[m],z)
    return q,s
def relevo(n,P):
    if n=='pele':an,l,t,bar,h,i,pl,hp=pele_(P);return (1-bar)*.0007*np.sin(an*70)*h+.0008*(ru(P,120.,1.,2)-.5)+bar*.0009*(ru(P*V((1,.4,1)),60.,2.,2)-.5)
    if n in('cab','mand'):
        if DUP:return .0016*(ru(P,60.,1.,3)-.5)-.0014*ss(.03,.0,np.abs(ru(P,22.,9.,2)-.5))
        d,b,_=cel(P,72.,4,.75);return .0016*ss(.0,.22,b)+.0005*(ru(P,200.,1.,2)-.5)
    if n=='fita':d,i,t,s=fitas(P,1);return .0010*np.cos(np.clip(s,-1,1)*9)+.0006*(ru(P,90.,1.,2)-.5)
    return np.zeros(len(P))
def pinta(n,P,N):
    m=len(P);r1=ru(P,13.,1.,3);r2=ru(P,95.,2.,2);r3=ru(P,34.,7.,3);VD=('5a6b26','36481a','a8a644','1f2c10') if not DUP else ('2c4a2a','1a3020','6a8444','0e1c12')
    if n=='pele':
        an,l,t,bar,h,i,pl,hp=pele_(P);c=np.tile(hx(VD[0]),(m,1));c=mix(c,VD[1],.75*ss(.42,.66,r1));c=mix(c,VD[2],.55*ss(.55,1.,h)*(.5+.5*i));fx=ss(.62,.80,np.sin(l*2*np.pi/.150+.9*np.cos(an*3))*.5+.5)*ss(1.5,2.2,np.abs(an));c=mix(c,VD[3],.60*fx);c=mix(c,VD[3],.70*ss(.34,.05,h));c=c*(.88+.24*i)[:,None]
        b=np.tile(hx('d9793c' if not DUP else 'c8683a'),(m,1));b=mix(b,'f2b070',.60*ss(.25,.6,pl)*ss(.9,.3,np.abs(an)));b=mix(b,'8a3a1c',.80*ss(.14,.02,pl)+.35*ss(.88,1.,pl));b=mix(b,'a04a26',.45*ss(.6,1.05,np.abs(an)));c=c*(1-bar[:,None])+b*bar[:,None]
        if DUP:gh=ss(.085,.015,l);c=mix(c,'b8d4dc',.85*gh);c=mix(c,'6aa8b8',.35*ss(.20,.05,l)*ss(.5,.7,r3))
        return c*(.84+.20*r3+.12*r2)[:,None]
    q,s=loc(P)
    if n in('cab','mand'):
        a=np.c_[np.abs(q[:,0]),q[:,1:]]
        if DUP:
            c=np.tile(hx('d4e2e2'),(m,1));c=mix(c,'8fb4c0',.65*ss(.42,.68,r1));c=mix(c,'f8fff8',.45*ss(.55,.8,r3));c=mix(c,'35586a',.55*ss(.030,.004,np.abs(ru(P,22.,9.,2)-.5)))
            if n=='cab':
                o=np.linalg.norm((a-V((.046,.0165,.0345)))/V((.026,.0175,.031)),axis=1);c=mix(c,'0c1420',.95*ss(1.15,.75,o));o2=np.linalg.norm((a-V((.060,.002,-.020)))/V((.018,.017,.024)),axis=1);c=mix(c,'14283a',.85*ss(1.1,.7,o2));o3=np.linalg.norm((a-V((.015,.012,.150)))/V((.008,.0085,.018)),axis=1);c=mix(c,'14283a',.9*ss(1.15,.75,o3));c=mix(c,'3f6a48',.55*ss(-.03,-.075,q[:,2])*ss(.0,.03,q[:,1])*ss(.45,.6,r3));c=mix(c,'f4ead0',.6*ss(-.020,-.030,q[:,1]))
            else:qj=jaw(q);c=mix(c,'f4ead0',.6*ss(-.030,-.018,qj[:,1]));c=mix(c,'6a2a3a',.5*(np.abs(qj[:,0])<.018)*ss(-.05,-.035,qj[:,1]))
            return np.clip(c*(.86+.20*r3+.10*r2)[:,None],0,1)
        d,b,i=cel(P,72.,4,.75);c=np.tile(hx('6e7a2c'),(m,1));c=mix(c,'3f4e1c',.65*ss(.42,.66,r1));c=mix(c,'b8b452',.45*i*ss(.1,.3,b));c=mix(c,'2c4016',.65*ss(.10,.01,b));qj=jaw(q) if n=='mand' else q;lab=ss(.012,-.004,q[:,1]+.004) if n=='cab' else np.ones(m);c=mix(c,'e09a58',.85*lab*ss(-.06,-.02,q[:,2])*ss(.035,.050,a[:,0]+.03*ss(.04,.10,q[:,2])) if n=='cab' else .92*lab)
        if n=='mand':c=mix(c,'c06a34',.45*ss(-.024,-.036,qj[:,1]));c=mix(c,'b8505a',.85*ss(-.0175,-.0155,qj[:,1])*ss(.047,.038,a[:,0]))
        else:c=mix(c,'8a3440',.80*ss(-.010,-.0125,q[:,1])*ss(-.6,-.9,(N@RH[1][:,1]))*(a[:,0]<.045));fg=ss(.0090,.0050,np.hypot(a[:,0]-.0205,q[:,2]-.108))*ss(-.013,-.017,q[:,1]);c=mix(c,'f6ecd0',fg);c=mix(c,'1c2a0c',.85*ss(.0085,.0050,np.linalg.norm(a-V((.0150,.0120,.1330)),axis=1)))
        o=np.linalg.norm(a-OL[0],axis=1);c=mix(c,'2c3a12',.75*ss(OL[1]*1.45,OL[1]*1.08,o)*(n=='cab'));fx=ss(.007,.003,np.abs(q[:,1]-.010-.10*(q[:,2]-.02)))*(q[:,2]<.02)*(q[:,2]>-.08)*(a[:,0]>.04);c=mix(c,'2c4016',.55*fx*(n=='cab'));return c*(.86+.20*r3+.10*r2)[:,None]
    if n=='olho':
        c=np.zeros((m,3))
        for z in(1,-1):
            k=s==z;x=(np.c_[np.abs(q[k,0]),q[k,1:]]-OL[0])/OL[1];d=nz(V((.86,.10,.48)));g_=np.degrees(np.arccos(np.clip(x@d,-1,1)));e1=nz(np.cross(V([0,1.,0]),d));e2=np.cross(d,e1);X,Y=x@e1,x@e2;co=('ffd21e','e08a10','fff39a') if z>0 else ('f01c2c','8a0818','ff8a80')
            if DUP:C=mix(np.tile(hx(co[0]),(k.sum(),1)),co[2],ss(48,18,g_));C=mix(C,'fffbe8',ss(22,8,g_));c[k]=C;continue
            C=mix(np.tile(hx(co[0]),(k.sum(),1)),co[2],.6*ss(40,18,g_));C=mix(C,co[1],ss(38,60,g_));C=mix(C,'0a0604',ss(1.08,.92,np.hypot(X/.17,Y/.62)));C=mix(C,'1a0e06',ss(62,74,g_));c[k]=mix(C,'ffffff',ss(.20,.14,np.hypot(X+.28,Y-.34)))
        return c
    d,i,t,sl=fitas(P,1);cor=np.array([f['cor'] for f in FI])[i];c=np.tile(hx('b8442c' if not DUP else 'a83a30'),(m,1));c=mix(c,'e8824a',.55*ss(.35,.0,np.abs(sl)));c=mix(c,'6a1e18',.60*ss(.25,.0,t)+.35*ss(.7,1.,np.abs(sl)));c=mix(c,'f0a868' if not DUP else 'd86a5a',.45*ss(.75,1.,t));c=np.where((cor==2)[:,None],mix(np.tile(hx('c8364e'),(m,1)),'7a1428',.6*ss(.55,1.,t)),c);return c*(.84+.24*r3)[:,None]
def rugo(n,X):return {'olho':.08,'cab':.46 if not DUP else .52,'mand':.46,'fita':.50}.get(n,.52)+.12*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):
    if n=='olho':return C*(1. if DUP else .30)
    if DUP and n in('cab','mand'):
        q,s=loc(X);e=C*.20;a=np.c_[np.abs(q[:,0]),q[:,1:]];o=np.linalg.norm((a-V((.046,.0165,.0345)))/V((.030,.021,.036)),axis=1);k=(.7*ss(1.25,.5,o)*(n=='cab'))[:,None];return e*(1-k)+np.where((s>0)[:,None],hx('d8a010'),hx('d01828'))*k
    return np.zeros((len(X),3))
def chamas():
    if not DUP:return None
    r=np.random.default_rng(7);F=[];gel=('2f9aa8','c8fff0');azl=('2a62c8','a8d8ff')
    for s,n in S2:
        for k in range(4):   # bafo espectral que sai pelos lados da boca e enrola para trás
            z=1 if k%2 else -1;b=daca((.020*z,-.040+r.uniform(-.008,.008),.118),s);f_=RH[s]@V((z*.75,.0,.65));u_=V((0,1.,0));c_=RH[s]@V((z*.5,0,-.9));l=r.uniform(.13,.19)*(1.15 if k<2 else .75);F.append(lingua([b,b+f_*l*.35-u_*.012,b+f_*l*.62+u_*l*.10,b+f_*l*.72+u_*l*.42,b+f_*l*.50+c_*l*.10+u_*l*.70,b+f_*l*.52+c_*l*.22+u_*l*1.0],r.uniform(.0095,.0135),'mand'+n,*gel,18,7))
        for k in range(4):   # fios de névoa que descem soltos pela garganta
            u=.05+.050*k;i=int(u*440);q=LN_[s][i];v=nz(q[4:7]);e=nz(LN_[s][i+4,:3]-LN_[s][i-4,:3]);z=1 if k%2 else -1;g_=np.cross(e,v)*z;b=q[:3]+v*q[3]*.80+g_*q[3]*.55;l=r.uniform(.15,.22);F.append(lingua([b,b+v*.045+e*l*.22+g_*.010,b+v*.062+e*l*.50+g_*.022,b+v*.040+e*l*.78+g_*.012,b+v*.066+e*l*1.05+g_*.030],r.uniform(.0070,.0110),ob(n)(u),*azl,14,6))
        for k in range(8):   # chamas frias em volta da base
            i=min(int((.50+.055*k)*440),436);q=LN_[s][i];e=nz(LN_[s][i+3,:3]-LN_[s][i-3,:3]);d=nz(np.cross(e,V((0,1.,0))));d=d*(1 if d@V((q[0],0,q[2]))>0 else -1);b=V((q[0],.012,q[2]))+d*q[3]*.90;h=r.uniform(.13,.23);w_=r.uniform(-.03,.03);F.append(lingua([b,b+d*.030+V((0,h*.28,0)),b+d*.040+e*w_*.6+V((0,h*.55,0)),b+d*.022+e*w_*.2+V((0,h*.80,0)),b+d*.040+e*w_+V((0,h,0))],r.uniform(.013,.021),'c0'+n if k<5 else 'meio',*azl,12,7))
    return junta_chamas(F)
def piv(s,u):return tuple(LN_[s][int(u*440),:3])
UN=dict(n2=.17,n1=.34,n0=.52,c0=.74) if not DUP else dict(n2=.15,n1=.29,n0=.43,c0=.62)
O=dict(base=(None,(0,0,0)),meio=('base',tuple(LN_[1][438,:3]*V((0,1,1)))))
for s,n in S2:O['c0'+n]=('base',piv(s,UN['c0']));O['n0'+n]=('c0'+n,piv(s,UN['n0']));O['n1'+n]=('n0'+n,piv(s,UN['n1']));O['n2'+n]=('n1'+n,piv(s,UN['n2']));O['cab'+n]=('n2'+n,tuple(daca((0,-.004,-.075),s)));O['mand'+n]=('cab'+n,tuple(daca(HJ,s)));O['lin'+n]=('cab'+n,tuple(daca((0,-.02,.02),s)))
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n in('cab','mand','olho'):
        for s,k in S2:m=P[:,0]*s>0;W[m,I[('mand' if n=='mand' else 'cab')+k]]=1
    elif n=='fita':
        d,i,t,s=fitas(P,1)
        for f in np.unique(i):m=i==f;W[m,I[FI[f]['o'][0][0]]]=1
    else:
        an,l,_,t,k=lado(P);la=.080
        for z,s in((True,'E'),(False,'D')):
            m=k==z;r=np.ones(m.sum());x=t[m]
            for b,c,w in(('cab',.030,.028),('n2',(UN['n2']+UN['n1'])/2,la),('n1',(UN['n1']+UN['n0'])/2,la),('n0',(UN['n0']+UN['c0'])/2,la),('c0',.88,la)):
                if b=='n2':c=UN['n2']+.02
                if b=='n1':c=UN['n1']+.02
                if b=='n0':c=UN['n0']+.02
                q=ss(c-w,c+w,x);W[m,I[b+s]]+=r*(1-q);r=r*q
            W[m,I['meio']]+=r
    return W
sn=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
def pesco(p,n,s,a,y=(0,0,0),z=0.,cb=(0,0,0),mj=0.,li=0.):  # a = inclinação de n0,n1,n2
    p['n0'+n]=dict(r=(a[0],y[0],z));p['n1'+n]=dict(r=(a[1],y[1],z*.6));p['n2'+n]=dict(r=(a[2],y[2],z*.3));p['cab'+n]=dict(r=tuple(cb));p['mand'+n]=dict(r=(mj-AJ+(9 if DUP else 1.5),0,0));f=RH[s]@V((0,0,1.));p['lin'+n]=dict(t=tuple(f*(-.105*(1-li)-.0)),r=(6*np.sin(li*9),0,0))
def CLIPES():
    R={};t=np.linspace(0,3.2,41);ps=[]
    for f in t/3.2:
        p=dict(meio=dict(t=(0,.004*sn(f,1),0),r=(0,2*sn(f,1),0)))
        for s,n in S2:
            h=.0 if s>0 else .42;li=max(0,sn(f,2,h*1.7))**3;pesco(p,n,s,(2.5*sn(f,1,h),3.5*sn(f,1,h-.12),4*sn(f,1,h-.22)),(5*sn(f,1,h+.3),6*sn(f,1,h+.18),5*sn(f,1,h+.05)),4*sn(f,1,h+.4),(-6*sn(f,1,h-.20),8*sn(f,1,h-.1),5*sn(f,1,h+.2)),4*max(0,sn(f,1,h+.5))+4*li,li);p['c0'+n]=dict(r=(0,2*sn(f,1,h),0))
        ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def rasteja(N,am,inc,mj):
        ps=[]
        for f in np.linspace(0,1,N):
            p=dict(base=dict(t=(.016*am/8*sn(f,1),0,0),r=(0,.55*am*sn(f,1,.1),0)),meio=dict(r=(0,-1.3*am*sn(f,1,-.10),0),t=(0,.012*(1+sn(f,2)),0)))
            for s,n in S2:h=0. if s>0 else .5;p['c0'+n]=dict(r=(0,1.2*am*sn(f,1,.05),0));pesco(p,n,s,(inc*.45+.35*am*sn(f,1,h),inc*.45+.35*am*sn(f,1,h-.12),-inc*.10+.3*am*sn(f,1,h-.24)),(-.9*am*sn(f,1,-.05),-.9*am*sn(f,1,-.17),-.6*am*sn(f,1,-.29)),.4*am*sn(f,1,.2),(-inc*.75-.4*am*sn(f,1,h-.2),.9*am*sn(f,1,-.2),0),mj,.4+.4*sn(f,1,h))
            ps.append(p)
        ps[-1]=ps[0];return ps
    R['walk']=quadros(np.linspace(0,.6,21),rasteja(21,8.,10.,2.),True);R['run']=quadros(np.linspace(0,.6,25),rasteja(25,12.,34.,12.),True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f)
    # bote duplo: as duas recuam em S e avançam juntas de boca aberta
    a=K_([(p_,(-22,-20,16)),(i_,(46,40,-14)),(.54,(42,34,-10)),(.78,(10,6,0))]);y=K_([(p_,(8,6,0)),(i_,(-16,-14,-6)),(.54,(-15,-12,-4))]);c=K_([(p_,(16,0,0)),(i_,(-62,0,0)),(.54,(-52,0,0))]);mj=K_([(p_,(10,0,0)),(i_-.05,(42,0,0)),(i_,(38,0,0)),(.52,(-2,0,0))]);b=K_([(p_,(0,0,-.05)),(i_,(0,0,.13)),(.58,(0,0,.14))]);ps=[]
    for k in range(len(t)):
        p=dict(base=dict(t=tuple(b[k])),meio=dict(r=(0,0,0),t=(0,.03*float(ss(0,p_,f[k])*ss(i_+.1,p_,f[k])),0)))
        for s,n in S2:pesco(p,n,s,a[k],y[k]*s,0,c[k],mj[k][0],0.)
        ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);a=K_([(.24,(-20,-16,-10)),(.58,(7,5,3))]);c=K_([(.24,(-24,10,12)),(.58,(9,-4,-4))]);mj=K_([(.22,(28,0,0)),(.55,(3,0,0))]);b=K_([(.24,(0,0,-.07)),(.6,(0,0,-.03))]);ps=[]
    for k in range(len(t)):
        p=dict(base=dict(t=tuple(b[k])),meio=dict(t=(0,0,0)))
        for s,n in S2:pesco(p,n,s,a[k]*(1 if s>0 else .8),(0,a[k][0]*.5*s,0),-a[k][0]*.4*s,c[k]*V((1,s,s)),mj[k][0],0.)
        ps.append(p)
    R['hit']=quadros(t,ps);t=np.linspace(0,.95,30);f=t/.95;q=lambda *l:curva([(0,(0,0,0))]+list(l),f)
    a=q((.14,(-18,-12,-8)),(.46,(48,30,6)),(.62,(66,38,10)),(.72,(60,36,8)),(1,(67,39,10)));y=q((.4,(20,14,0)),(1,(34,26,10)));z=q((.4,(-16,0,0)),(1,(-34,0,0)));c=q((.14,(-20,0,0)),(.5,(-44,0,20)),(.64,(-70,0,34)),(1,(-72,0,38)));mj=q((.14,(26,0,0)),(.6,(6,0,0)),(.68,(20,0,0)),(1,(14,0,0)));ps=[]
    for k in range(len(t)):
        p=dict(meio=dict(t=(0,-.05*float(ss(.2,.7,f[k])),0)))
        for s,n in S2:u=1. if s>0 else .92;pesco(p,n,s,a[k]*u*V((.68,1.1,1.6)),y[k]*s,z[k][0]*s*.62,c[k]*V((1,s,s)),mj[k][0],float(ss(.5,.8,f[k])));p['c0'+n]=dict(r=(a[k][0]*.24*u,y[k][0]*s*.3,z[k][0]*s*.30))
        ps.append(p)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));al=[-pele(mundo_ossos(p),sub)[:,1].min() for p in ps]
    for p,v in zip(ps,al):p['base']=dict(t=(0,float(max(v,0)) if v>-.02 else float(v),0))
    R['defeat']=quadros(t,ps);print('queda sobe',np.round(al,2)[::6]);return R
if __name__=='__main__':roda()
