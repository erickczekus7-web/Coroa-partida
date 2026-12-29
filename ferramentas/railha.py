# Railha (057): arraia de folha e água que flutua. uso: python3 railha.py saida.glb voxel triângulos textura
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .008;ALVO=int(A[3]) if len(A)>3 else 24000;T=int(A[4]) if len(A)>4 else 1024;f4='f4';NOME='Railha'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'folhas.py')).read())
YC=.520;rg=np.random.default_rng(11)
_th=np.radians([0,22,45,62,80,100,120,140,158,180]);_rb=V((.225,.235,.300,.400,.455,.420,.375,.385,.340,.200))
def rb(th):a=np.abs(th);return np.interp(a,_th,_rb)+(.014*np.sin(a*13.+.6)+.006*np.sin(a*29.))*ss(.45,.9,a)
def folha(x,z):  # superfície média da raia: altura, espessura, u (0 centro, 1 beirada)
    r=np.hypot(x,z)+1e-6;th=np.arctan2(x,z);R=rb(th);u=r/R;a=np.abs(th);uc=np.minimum(u,1.12);asa_=ss(.45,.95,a)
    y=.050*(uc*np.sin(a))**2*1.2-.030*(uc*np.sin(a))**4;y=y+asa_*uc**2.6*(.068*np.sin(a*8.6+.5+.35*np.sign(x))+.024*np.sin(a*18.5+2.)*uc-.018)+.045*uc**2*ss(2.2,3.0,a)
    t=.0050+.050*np.clip(1-(np.abs(x)/.135)**2,0,1)*np.clip(1-((z+.02)/.27)**2,0,1)**.8+.017*np.clip(1-u,0,1);t=t*(1-.25*ss(.86,1.,u));return y+YC,t,u,th,R
HEAD=V((0,YC+.016,.165));OL=V((.0660,YC+.0440,.2120));OR_=.0375
CD=V(cr([V(p,float) for p in((0,YC+.002,-.12),(0,YC+.008,-.24),(-.015,YC-.045,-.355),(-.055,.335,-.430),(-.110,.205,-.410),(-.120,.120,-.300),(-.055,.092,-.180),(.045,.120,-.090),(.130,.185,-.040),(.205,.225,-.010),(.262,.190,.012),(.255,.128,.022),(.205,.115,.026),(.185,.150,.028))],260));CR_=np.interp(np.linspace(0,1,261),[0,.10,.25,.55,.80,1],[.030,.027,.021,.0150,.0110,.0050]);TQ=np.asarray([[*CD[i],*CD[min(i+3,260)],CR_[i],CR_[min(i+3,260)]] for i in range(0,258,3)],f4);KC_=cKDTree(CD)
def corpo(p):
    y,t,u,th,R=folha(p[...,0],p[...,2]);n=(.0016*np.cos(np.abs(th)*46)*ss(.35,.8,u)*ss(.4,.8,np.abs(th))).astype(f4);d=np.abs(p[...,1]-y)-t+n;e=(u-1)*R;d=np.where(e>0,np.hypot(np.maximum(d,0),e),np.maximum(d,e))*.52;d=d.astype(f4)
    q=p-HEAD.astype(f4);a=np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)
    h=eli(q,(0,0,0),(.100,.056,.100));h=un(h,eli(q,(0,-.010,.055),(.070,.036,.062)),.03);h=un(h,L(a-(OL+V((-.010,-.004,-.010))).astype(f4))-.0420,.022)
    d=un(d,h,.045);d=-un(-d,(L(a-OL.astype(f4))-(OR_+.0015)),.004)
    m=np.abs(d)<.03
    if m.any():
        b=q[m];x=b[:,0];bo=np.hypot(b[:,1]+.030-6.*x*x*.55,np.maximum(np.abs(x)-.046,0));bo=np.where(b[:,2]>.03,bo,1.);d=d.copy();d[m]+=(.0055*ss(.0075,.0,bo)).astype(f4)
    return d
olho=lambda p:L(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)-OL.astype(f4))-OR_
# ---- folhagem
def top(x,z):y,t,*_=folha(V(x,float),V(z,float));return float(y+t*.75)
def osso_de(x,z):
    if abs(x)<.115:return 'corpo'
    n='E' if x>0 else 'D'
    if abs(x)<.21:return 'a'+n
    a=np.arctan2(abs(x),z);return ('f' if a<1.25 else 'm' if a<2.05 else 't')+n
def ramo(b,dirc,osso,n=5,l=.055,w=.0085,abre=1.,cor=1,cima=V((0,1.,0))):  # raminho: folhas em leque
    d=nz(V(dirc,float));la=nz(np.cross(d,cima)+1e-6);b=V(b,float)
    for k in range(n):
        a=(k/(max(n-1,1))-.5)*2.1*abre if n>1 else 0;e=nz(d*np.cos(a)+la*np.sin(a)+cima*rg.uniform(.10,.45));m=l*(1-.30*abs(a)/1.05)*rg.uniform(.85,1.15);w_=nz(np.cross(e,cima)+la*.2);q=b+la*np.sin(a)*.004
        fita([q-e*.006,q+e*m*.35+cima*m*.10,q+e*m*.72+cima*m*.13,q+e*m+cima*m*.02],w,w_,osso,cor,.85,18.,perf=(.25,.70,1.,1.,.85,.55,.10),n=8,rasg=.05)
def samambaia(x0,z0,dx,dz,l,n=6,w=.034,sobe=.35):  # ramo de samambaia: haste e pares de folhinhas, deitado sobre a nadadeira
    o=osso_de(x0,z0);b=V((x0,top(x0,z0)-.004,z0));e=nz(V((dx,0,dz),float));K=V([b+e*l*k/4+V((0,sobe*l*np.sin(np.pi*.72*k/4),0)) for k in range(5)]);c=V(cr(K,24));fita(list(K),.0050,V((-e[2],.15,e[0])),o,1,.95,0.,perf=(1.,.9,.8,.6,.3),n=10,rasg=0)
    for k in range(n):
        i=int(4+19*k/n);d=nz(c[min(i+2,23)]-c[i-2]);la=nz(np.cross(d,V((0,1.,0))));m=w*(1.18-.75*k/n)*rg.uniform(.88,1.12)
        for z in(1,-1):q=c[i];v=nz(d*.62+la*z+V((0,.38,0)));fita([q,q+v*m*.4,q+v*m*.78+d*m*.10,q+v*m+d*m*.28-V((0,m*.12,0))],.0060*(1.1-.35*k/n),nz(d+V((0,.12,0))),o,1,.82,16.,perf=(.4,.85,1.,.95,.7,.12),n=7,rasg=.04)
    q=c[-1];d=nz(c[-1]-c[-4]);fita([q-d*.004,q+d*w*.35,q+d*w*.7,q+d*w*.95],.0070,V((-e[2],0,e[0])),o,1,.82,16.,perf=(.5,1,1,.6,.1),n=7,rasg=0)
samambaia(0,.070,-.10,-1,0.142,5,0.043,.55);samambaia(.012,-.02,.25,-1,0.155,5,0.045,.50);samambaia(-.012,-.09,-.3,-1,0.155,5,0.043,.45);samambaia(0,-.17,.05,-1,0.142,5,0.039,.40)
for s in(1,-1):
    samambaia(.070*s,.105,s*.9,-.45,0.135,5,0.039,.45);samambaia(.085*s,.015,s,-.55,0.162,5,0.043,.36);samambaia(.080*s,-.080,s*.8,-1,0.169,5,0.043,.34);samambaia(.185*s,-.150,s*.7,-1,0.128,5,0.037,.35);samambaia(.215*s,.045,s*1.,.15,0.121,5,0.035,.32)
    for a in np.radians([47,62,77,92,107,122,137,152,166]):  # folhinhas na beirada
        R=float(rb(V(a)))*.945;x,z=np.sin(a)*R*s,np.cos(a)*R;ramo((x,float(folha(V(x),V(z))[0]),z),(x,.12,z),osso_de(x,z),4,rg.uniform(.050,.070),.0088,.85)
osc=lambda i:'c%d'%int(np.clip(np.searchsorted([38,78,118,160,205],i),0,5))
for i in range(24,214,9):
    e=nz(CD[i+3]-CD[i-3]);u_=nz(np.cross(e,V((np.cos(i*1.9),np.sin(i*1.9),.3))));ramo(CD[i]+u_*CR_[i]*.7,u_+e*.9,osc(i),4 if i%2 else 3,.050+.016*np.sin(i)**2,.0084,.8,1,u_)
b=CD[205];e=nz(CD[208]-CD[202])   # leque de samambaia no fim da cauda
for k in range(13):
    i=int(178+5.6*k);i=min(i,255);e=nz(CD[min(i+3,260)]-CD[i-3]);f_=nz(np.cross(e,V((0,0,1.))));f_=f_ if f_@(CD[i]-V((.225,.165,.02)))>0 else -f_;l=.105*np.sin(np.pi*np.clip((k+2.2)/15,0,1))**.8;q=CD[i];fita([q-f_*.004,q+f_*l*.36+e*l*.10,q+f_*l*.72+e*l*.28,q+f_*l*.95+e*l*.58],.0100,e+V((0,0,.35)),'c5' if i>205 else 'c4',1,.9,14.,perf=(.35,.75,1.,1.,.85,.6,.12),n=9,rasg=.05)
fecha_fitas()
cauda=lambda p:capsulas(p,TQ,.010)
def pecas(p):yield 'corpo',corpo(p);yield 'cauda',cauda(p);yield 'olho',olho(p);yield 'fita',fitas(p)
def dist(p):
    d=dict(pecas(p));return un(np.minimum(un(d['corpo'],d['cauda'],.022),d['olho']),d['fita'],.003)
_a,_b=FT[0].reshape(-1,3).min(0)-.03,FT[0].reshape(-1,3).max(0)+.03;LO=np.minimum(_a,V((-.50,.05,-.47)));HI=np.maximum(_b,V((.50,.70,.33)));lote=lambda f,X,n=60000:np.concatenate([f(X[i:i+n]) for i in range(0,len(X),n)])
RIGIDO=('olho',);LUZ_=('olho',);PEDACO=60
_p=[]
while len(_p)<62:
    a=rg.uniform(.35,2.95)*rg.choice([-1,1]);r=float(rb(V(a)))*rg.uniform(.30,.90);q=V((np.sin(a)*r,np.cos(a)*r))
    if all(np.hypot(*(q-c[:2]))>.034 for c in _p) and q[1]<.20:_p.append((*q,rg.uniform(.0045,.0105)))
KP=cKDTree(V(_p)[:,:2]);RP=V(_p)[:,2]
def pinta_ponto(P):d,i=KP.query(P[:,[0,2]],workers=-1);return ss(1.15,.65,d/RP[i]),np.exp(-(d/(RP[i]*2.1))**2)
def relevo(n,P):
    if n=='corpo':_,_,u,th,_r=folha(P[:,0],P[:,2]);a=np.abs(th);return .0012*np.cos(a*92)*ss(.45,.9,u)*ss(.4,.8,a)+.0012*(ru(P,85.,1.,3)-.5)+.0007*(ru(P,230.,2.,2)-.5)
    if n=='cauda':return .0010*(ru(P,120.,1.,2)-.5)
    if n=='fita':d,i,t,s=fitas(P,1);return .0011*np.exp(-(s/.13)**2)+.0006*np.cos((np.abs(s)*1.2-t*4)*9)
    return np.zeros(len(P))
def pinta(n,P,N):
    m=len(P);r1=ru(P,11.,1.,3);r2=ru(P,95.,2.,2);r3=ru(P,34.,7.,3)
    if n=='corpo':
        y,t,u,th,_=folha(P[:,0],P[:,2]);a=np.abs(th);c=np.tile(hx('1f8f8c'),(m,1));c=mix(c,'146474',.70*ss(.42,.66,r1));c=mix(c,'2fb59a',.60*ss(.50,.75,r3));c=mix(c,'5fd8c8',.75*ss(.62,.96,u)*ss(.4,.9,a));c=mix(c,'c4fff0',.70*ss(.945,.99,u)*ss(.4,.9,a));c=mix(c,'0f5560',.45*ss(.35,.9,np.cos(a*46))*ss(.35,.7,u)*ss(.4,.8,a));c=mix(c,'3f8a3a',.55*ss(.09,.02,np.abs(P[:,0])+.05*(r3-.5))*ss(.12,.02,P[:,2])*(N[:,1]>.2))
        c=mix(c,'9fe0d0',.55*ss(-.1,-.7,N[:,1])*ss(.9,.3,u));hd=ss(.13,.06,np.linalg.norm((P-HEAD)*V((.8,1.2,.9)),axis=1));c=mix(c,'6cc4b8',.65*hd);c=mix(c,'2a7a80',.45*hd*ss(.55,.72,r3));q=P-HEAD;c=mix(c,'c8f4e4',.55*hd*ss(-.005,-.04,q[:,1]));x=q[:,0];bo=np.hypot(q[:,1]+.030-3.3*x*x,np.maximum(np.abs(x)-.046,0));bo=np.where(q[:,2]>.03,bo,1.);c=mix(c,'0a3038',.92*ss(.0062,.0022,bo));ab=np.c_[np.abs(P[:,0]),P[:,1:]];o=np.linalg.norm(ab-OL,axis=1);c=mix(c,'11606c',.60*ss(OR_*1.30,OR_*1.08,o));k,h=pinta_ponto(P);to=(N[:,1]>-.2)*(1-hd);c=mix(c,'3fe8e0',.55*h*to);c=mix(c,'dcffff',.95*k*to);return c*(.84+.20*r3+.12*r2)[:,None]
    if n=='olho':
        x=(np.c_[np.abs(P[:,0]),P[:,1:]]-OL)/OR_;d=nz(V((.50,.14,.86)));g_=np.degrees(np.arccos(np.clip(x@d,-1,1)));e1=nz(np.cross(V([0,1.,0]),d));e2=np.cross(d,e1);X,Y=x@e1*np.sign(P[:,0]),x@e2;c=np.tile(hx('0a0f16'),(m,1));an=np.arctan2(Y,X);c=mix(c,'38c8d0',ss(30,40,g_)*(.75+.25*np.sin(an*24)));c=mix(c,'9ff4ee',.55*ss(40,52,g_)*ss(.2,-.6,Y));c=mix(c,'0c4450',ss(54,62,g_));c=mix(c,'e8fbf8',ss(66,74,g_));c=mix(c,'ffffff',ss(.22,.17,np.hypot(X+.26,Y-.34)));return mix(c,'d8ffff',.9*ss(.11,.07,np.hypot(X-.26,Y+.24)))
    if n=='cauda':_,i=KC_.query(P);c=np.tile(hx('1f7f62'),(m,1));c=mix(c,'2f9a88',ss(90,20,i));c=mix(c,'4f8a2c',.7*ss(110,220,i));c=mix(c,'0e4a3c',.6*ss(.45,.68,r1));c=mix(c,'8fd06a',.4*ss(.55,.75,r3));return c*(.84+.24*r2)[:,None]
    d,i,t,sl=fitas(P,1);z=(i*.618)%1;c=np.tile(hx('4c8a26'),(m,1));c=mix(c,'28601e',.85*ss(.45,.0,t));c=mix(c,'a8cc3c',.70*ss(.55,1.,t)*(.4+.6*z));c=mix(c,'2f8a5a',.55*(z>.62));c=mix(c,'c8e070',.75*ss(.20,.05,np.abs(sl)));c=mix(c,'1f4a18',.35*ss(.75,1.,np.abs(sl)));return c*(.82+.28*r3)[:,None]
def rugo(n,X):return {'olho':.05,'corpo':.24,'cauda':.38,'fita':.55}[n]+.12*(ru(X,40.,1.,2)-.5)
def brilho(n,X,C):
    if n=='olho':return C*.22
    if n=='corpo':k,h=pinta_ponto(X);hd=ss(.13,.06,np.linalg.norm((X-HEAD)*V((.8,1.2,.9)),axis=1));y,t,u,th,_=folha(X[:,0],X[:,2]);k=k*(1-hd);h=h*(1-hd);return hx('6ff6f0')*(.95*k+.26*h)[:,None]+C*(.10+.16*ss(.6,1.,u))[:,None]
    return C*.04
def chamas():return None
P1=lambda x,z:(x,float(folha(V(x),V(z))[0]),z)
O=dict(base=(None,(0,0,0)),corpo=('base',(0,YC,0)),cabeca=('corpo',(0,YC,.09)))
for s,n in((1,'E'),(-1,'D')):O['a'+n]=('corpo',(.10*s,YC,0));O['f'+n]=('a'+n,(.225*s,YC+.02,.07));O['m'+n]=('a'+n,(.245*s,YC+.02,-.01));O['t'+n]=('a'+n,(.170*s,YC+.02,-.14))
CI=[34,78,118,160,205]
O['c0']=('corpo',tuple(CD[8]))
for k,i in enumerate(CI):O[f'c{k+1}']=(f'c{k}',tuple(CD[i]))
esqueleto(O)
def pesos(n,P):
    W=np.zeros((len(P),len(NO)));I=IO
    if n=='olho':W[:,I['cabeca']]=1
    elif n=='cauda':
        _,i=KC_.query(P);r=np.ones(len(P))
        W[:,I['corpo']]=1-ss(0,22,i);r=ss(0,22,i)
        for k in range(5):q=ss(CI[k]-9,CI[k]+9,i);W[:,I[f'c{k}']]+=r*(1-q);r=r*q
        W[:,I['c5']]+=r
    else:
        X=P
        if n=='fita':  # cada folha segue o ponto onde nasce
            d,i,t,s=fitas(P,1);X=V([FI[j]['c'][0] for j in range(len(FI))])[i];cb=np.array([FI[j]['o'][0][0] for j in range(len(FI))])[i];cc=np.array([c[0]=='c' and c!='corpo' for c in cb])
        x=np.abs(X[:,0]);a=np.arctan2(x,X[:,2]);k=ss(.055,.155,x);j=ss(.15,.29,np.hypot(x,np.minimum(X[:,2],0)*.75))*k;wf,wt=ss(1.60,.95,a),ss(1.65,2.35,a);wm=1-wf-wt;cz=ss(.05,.14,X[:,2])*(1-k)
        W[:,I['corpo']]=(1-k)*(1-cz);W[:,I['cabeca']]=cz
        for s,c in((1,'E'),(-1,'D')):
            m=X[:,0]*s>=0;W[m,I['a'+c]]=(k*(1-j))[m]
            for nm,w in(('f',wf),('m',wm),('t',wt)):W[m,I[nm+c]]=(k*j*w)[m]
        if n=='fita':
            W[cc]=0;W[np.nonzero(cc)[0],[I[c] for c in cb[cc]]]=1
        elif n=='corpo':  # raiz da cauda acompanha a cauda
            d,i=KC_.query(P);q=(ss(.034,.024,d)*ss(0,22,i))[:,None];C=np.zeros_like(W);C[:,I['c0']]=1;W=W*(1-q)+C*q
    return W
sn=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
def nada(p,f,n,am,desl=0.,vira=0.,fa=0.):  # onda que corre da frente para trás da nadadeira
    for s,c in((1,'E'),(-1,'D')):
        o=lambda h:am*sn(f,n,fa-h)+desl;p['a'+c]=dict(r=(0,-s*vira*.3,s*.60*o(0)));p['f'+c]=dict(r=(-.35*am*sn(f,n,fa+.12),0,s*1.05*o(.08)));p['m'+c]=dict(r=(0,-s*vira,s*1.10*o(.20)));p['t'+c]=dict(r=(.45*am*sn(f,n,fa-.45),0,s*1.0*o(.34)))
def rabo(p,f,n,am,abre=0.):
    for k in range(6):p[f'c{k}']=dict(r=(abre*(.5 if k<2 else 1.)*[.6,.5,.7,.7,.5,.2][k]+.6*am*sn(f,n,-.13*k),am*(.6+.25*k)*sn(f,n,-.16*k+.1),0))
def CLIPES():
    R={};t=np.linspace(0,3.2,41);ps=[]
    for f in t/3.2:p=dict(corpo=dict(t=(.010*sn(f,1,.2),.020*sn(f,1),0),r=(7+3*sn(f,1,.2),4*sn(f,1,.4),3*sn(f,1,.1))),cabeca=dict(r=(-14+3*sn(f,2,.1),6*sn(f,1,.3),0)));nada(p,f,2,11,2);rabo(p,f,1,5);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def voo(N,inc,am,ab,des):
        ps=[]
        for f in np.linspace(0,1,N):p=dict(corpo=dict(t=(0,.012*sn(f,1,.55)*am/14,0),r=(inc+2.5*sn(f,1,.3),0,2*sn(f,1,.1))),cabeca=dict(r=(-inc*.75-6,0,0)));nada(p,f,1,am,des,10);rabo(p,f,1,am*.38,ab);ps.append(p)
        ps[-1]=ps[0];return ps
    R['walk']=quadros(np.linspace(0,.6,21),voo(21,2,17,16,3),True);R['run']=quadros(np.linspace(0,.6,25),voo(25,14,27,34,3),True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);i0=(7,0,0);b=K_([(p_,(0,.07,-.07)),(i_,(0,-.05,.17)),(.58,(0,-.04,.17))]);r=K_([(p_,(-31,0,0)),(i_,(20,0,0)),(.55,(14,0,0))],i0);w=K_([(p_,(44,-20,0)),(i_,(-40,24,0)),(.52,(-28,14,0)),(.75,(10,0,0))]);h=K_([(p_,(8,0,0)),(i_,(-22,0,0)),(.55,(-16,0,0))],(-14,0,0));ps=[]
    for k in range(len(t)):p=dict(base=dict(t=tuple(b[k])),corpo=dict(r=tuple(r[k])),cabeca=dict(r=tuple(h[k])));nada(p,0,1,0,w[k][0],w[k][1]);rabo(p,0,1,0,-w[k][0]*.45);ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);b=K_([(.24,(0,.03,-.08)),(.6,(0,.01,-.03))]);r=K_([(.24,(-34,12,14)),(.6,(-6,-4,-4))],i0);w=K_([(.24,(-34,0,0)),(.6,(16,0,0))]);h=K_([(.24,(-22,10,8)),(.6,(0,0,0))],(-14,0,0));ps=[]
    for k in range(len(t)):p=dict(base=dict(t=tuple(b[k])),corpo=dict(r=tuple(r[k])),cabeca=dict(r=tuple(h[k])));nada(p,0,1,0,w[k][0]);rabo(p,0,1,0,w[k][0]*.35);ps.append(p)
    R['hit']=quadros(t,ps);t=np.linspace(0,.95,30);f=t/.95;q=lambda *l,z=(0,0,0):curva([(0,z)]+list(l),f);r=q((.14,(-32,0,0)),(.40,(6,0,14)),(.66,(1,0,4)),(1,(1,0,3)),z=i0);w=q((.14,(-24,0,0)),(.45,(30,0,0)),(.66,(-10,0,0)),(.76,(-2,0,0)),(1,(-14,0,0)));h=q((.14,(-16,0,0)),(.66,(6,0,0)),(1,(3,8,0)),z=(-14,0,0));cs=q((.35,(10,0,0)),(.66,(62,0,0)),(1,(64,0,0)));ps=[]
    for k in range(len(t)):
        p=dict(corpo=dict(r=tuple(r[k])),cabeca=dict(r=tuple(h[k])));nada(p,0,1,0,w[k][0])
        for j,(x,y) in enumerate(((.75,0),(.35,.1),(.80,.3),(.75,.4),(.55,.2),(.1,.1))):p[f'c{j}']=dict(r=(cs[k][0]*x,cs[k][0]*y,0))
        ps.append(p)
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));al=[np.percentile(pele(mundo_ossos(p),sub)[:,1],.6) for p in ps];e=ss(.16,.62,f)**1.3;pul=.018*np.exp(-((f-.72)/.05)**2)
    for p,v,x,u in zip(ps,al,e,pul):p['base']=dict(t=(0,float(-v*x+u),0))
    R['defeat']=quadros(t,ps);print('queda',np.round(al,2)[::6]);return R
if __name__=='__main__':roda()
