# Lumiaqua (052): espírito de água alto, corpo em onda, cauda em caracol, poça grande e faíscas douradas.  uso: python3 lumiaqua.py saida.glb voxel
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d='/home/claude/gera' if not '__file__' in globals() else os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .014;f4='f4';NOME='Lumiaqua'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'liquido.py')).read())
CV=[(.0,1.150,-.150,.004),(.006,1.150,-.095,.016),(.006,1.115,-.035,.036),(.002,1.050,.030,.075),(0,.960,.085,.122),(0,.880,.108,.140),(0,.795,.110,.112),(0,.715,.098,.084),(0,.625,.076,.094),(0,.530,.042,.122),(0,.430,-.010,.142),(0,.335,-.090,.144),(.0,.260,-.200,.128),(.008,.215,-.325,.104),(.018,.215,-.455,.080),(.022,.265,-.575,.060),(.014,.355,-.655,.045),(.004,.460,-.670,.035),(-.006,.540,-.615,.027),(-.010,.545,-.540,.021),(-.006,.490,-.505,.015),(0,.450,-.535,.010),(.004,.462,-.572,.005)]
def linha(n):
    X=cr([V(c,float) for c in CV],n);return V(X)
LN=linha(76);LQ=np.asarray([[*a[:3],*b[:3],max(a[3],.004),max(b[3],.004)] for a,b in zip(LN[:-1],LN[1:])],f4);LF=linha(520);KL=cKDTree(LF[:,:3]);LN=LF[np.linspace(0,520,77).astype(int)]
JT=np.asarray([[0,.215,-.215,.004,.130,-.200,.050,.017],[.004,.130,-.200,-.003,.060,-.196,.017,.0095],[-.003,.060,-.196,0,.022,-.196,.0095,.012],[0,.022,-.196,0,.004,-.196,.012,.034]],f4)
def escorre(p):  # sulcos de correnteza ao longo do corpo
    s=p.shape[:-1];q=p.reshape(-1,3);nf=len(LF);d,i=KL.query(q,k=3,workers=-1);w3=1/(d+1e-4)**2;fi=(i*w3).sum(1)/w3.sum(1);i0=np.clip(np.round(fi).astype(int),6,nf-7);e=LF[i0+6,:3]-LF[i0-6,:3];e/=np.linalg.norm(e,axis=1,keepdims=True)+1e-9;w=np.cross(e,[1.,0,0]);w/=np.linalg.norm(w,axis=1,keepdims=True)+1e-9;v=q-LF[i0,:3];a=np.arctan2(v[:,0],(v*w).sum(1));t=fi/nf
    k=ss(.27,.42,t)*ss(.99,.78,t)*np.interp(t,[.3,.5,.8,1.],[.6,1.,.6,.2]);c=lambda x:1-np.abs(np.sin(x))**.75   # lâminas de água com quina viva
    return (k*(.020*c(a*2.+t*8)+.008*c(a*4.5-t*13+1)-.008)).reshape(s).astype(f4),t.reshape(s),a.reshape(s)
def corpo(p):
    d=capsulas(p,LQ,.030);d=un(d,capsulas(p,JT,.03),.055);m=np.abs(d)<.06
    if m.any():d=d.copy();d[m]-=escorre(p[m])[0]
    return np.maximum(d,.003-p[...,1])
ix=lambda y0:None
P_=dict(b0=(0,.310,-.120),b1=(0,.450,.000),b2=(0,.610,.070),b3=(0,.735,.102),p0=(0,1.040,.040),c0=(0,.235,-.265),c1=(.012,.215,-.440),c2=(.018,.340,-.645))
esqueleto(dict(base=(None,(0,0,0)),poca=('base',(0,.01,-.16)),halo=('base',(0,.45,-.16)),corpo=('base',(0,.030,-.196)),b0=('corpo',P_['b0']),b1=('b0',P_['b1']),b2=('b1',P_['b2']),b3=('b2',P_['b3']),p0=('b3',P_['p0']),c0=('b0',P_['c0']),c1=('c0',P_['c1']),c2=('c1',P_['c2']),olhoE=('b3',(.054,.892,.225)),olhoD=('b3',(-.054,.892,.225)),luz=('b1',(0,.45,0))))
# posição (0..1) de cada osso na linha do corpo, da ponta da cabeça ao fim da cauda
POS={k:KL.query(V(v))[1]/len(LF) for k,v in P_.items()}
def peso(P):
    _,i=KL.query(P);t=i/len(LF);W=np.zeros((len(P),len(NO)));o=['p0','b3','b2','b1','b0','c0','c1','c2'];lim=[(POS[o[0]]+.01,.045)]+[(POS[k],.055) for k in('b3','b2','b1')]+[((POS['b0']+POS['c0'])/2,.05)]+[(POS['c1'],.05),(POS['c2'],.05)];r=np.ones(len(P))
    for k,(c,l) in zip(o,lim):q=ss(c-l,c+l,t);W[:,IO[k]]+=r*(1-q);r=r*q
    W[:,IO['c2']]+=r;j=ss(.150,.060,P[:,1])*ss(.10,.05,np.hypot(P[:,0],P[:,2]+.196)-.02);W*=(1-j)[:,None];W[:,IO['corpo']]+=j;return W
def pecas_():
    v,n,t=malha_sdf(corpo,(-.20,-.002,-.76),(.20,1.19,.28),H,0);_,u,a=escorre(v.astype(f4));m=len(v);c=np.tile(hx('3aa2f2'),(m,1));c=mix(c,'2462d8',.55*ss(.45,.18,v[:,1])*ss(.1,-.1,n[:,1]));c=mix(c,'2a78e4',.45*ss(.3,.5,u)*(np.sin(a*2.+u*8)**2>.6))
    c=mix(c,'d8f8ff',.90*ss(.30,.05,np.abs(np.sin(a*2.+u*8)))*ss(.27,.42,u)*ss(1.05,.80,u));c=mix(c,'a8e6ff',.60*ss(.25,.05,np.abs(np.sin(a*4.5-u*13+1)))*ss(.27,.42,u));f=ss(1.15,.80,np.sqrt((v[:,0]/.108)**2+((v[:,1]-.870)/.150)**2))*ss(.08,.16,v[:,2]);c=mix(c,'86dcff',.80*f);c=mix(c,'b0ecff',.6*ss(.72,.95,u))
    F=[dict(P=v,N=n,C=c,W=peso(v),I=t,mat=0),poca((0,0,-.16),.55,'poca',72,16)];r=np.random.default_rng(6)
    for s,o in((1,'olhoE'),(-1,'olhoD')):F.append(bola((s*.054,.892,.2360),(.0240,.0360,.0180),o,'ffffff',14,10,3))
    F+=[bola((0,.45,0),(.095,.170,.085),'luz','ffd890',14,10),bola((0,.05,-.16),(.32,.05,.30),'poca','ffd27a',16,8)]
    for k in range(9):q=LN[r.integers(16,50)];w=peso(q[None,:3]);b=bola(q[:3]+r.uniform(-.045,.045,3),r.uniform(.007,.015),'b1','d4f6ff',8,6);b['W']=np.repeat(w,len(b['P']),0);F.append(b)
    for k in range(20):a_=k/20*6.28+r.uniform(-.2,.2);q=r.uniform(.26,.50);F.append(bola((np.cos(a_)*q,r.uniform(.05,1.05),-.16+np.sin(a_)*q),r.uniform(.006,.014),'halo','ffdf86' if k%4 else 'ecfcff',7,5))
    for k in range(12):a_=k/12*6.28+r.uniform(-.2,.2);q=r.uniform(.24,.46);F.append(bola((np.cos(a_)*q,r.uniform(.020,.085),-.16+np.sin(a_)*q),r.uniform(.008,.019),'poca','7cd0fa',8,6,4))
    return F
def pose(b=(0,0,0),t=(0,0,0),e=(1,1,1),r=None,pc=1.,hl=0.,ol=1.,lz=1.,cr_=(0,0,0)):
    p=dict(base=dict(t=b),corpo=dict(s=e,t=t,r=cr_),poca=dict(s=(pc,1,pc),r=(0,-hl*.33,0)),halo=dict(r=(0,hl,0)),olhoE=dict(s=(1,ol,1)),olhoD=dict(s=(1,ol,1)),luz=dict(s=(lz,)*3))
    for k in('b0','b1','b2','b3','p0','c0','c1','c2'):p[k]=dict(r=tuple((r or {}).get(k,(0,0,0))))
    return p
def onda(f,n,ax,ay,at,base=None):  # ondulação que sobe da cauda à cabeça
    s=lambda h,k=n:np.sin(2*np.pi*(k*f-h));R_=dict(b0=(ax*.5*s(.0),ay*.6*s(.05),ay*.5*s(.1)),b1=(ax*.8*s(.12),ay*.8*s(.17),ay*.7*s(.2)),b2=(ax*s(.24),ay*s(.29),ay*.8*s(.3)),b3=(-ax*1.1*s(.30),ay*1.1*s(.41),ay*.6*s(.45)),p0=(ax*2.2*s(.45),0,ay*1.6*s(.5)),c0=(at*.5*s(.1),at*.5*s(.2),0),c1=(at*.8*s(.25),at*.7*s(.35),0),c2=(at*1.1*s(.4),at*.9*s(.5),0))
    if base:R_={k:tuple(V(R_[k])+V(base.get(k,(0,0,0)))) for k in R_}
    return R_
def CLIPES():
    R={};t=np.linspace(0,3.2,33);ps=[]
    for f in t/3.2:s=np.sin(2*np.pi*f);ps.append(pose((0,0,0),(0,.008*np.sin(4*np.pi*f),0),(1-.012*np.sin(4*np.pi*f),1+.022*np.sin(4*np.pi*f),1-.012*np.sin(4*np.pi*f)),onda(f,1,3.2,5.,7.),1+.04*np.sin(4*np.pi*f),360*f,1-.95*max(0,1-abs(f-.55)/.03),1+.10*np.sin(6*np.pi*f)))
    R['idle']=quadros(t,ps)
    def anda(N,ax,ay,at,inc,alto):
        B=dict(b0=(inc*.35,0,0),b1=(inc*.45,0,0),b2=(inc*.30,0,0),b3=(-inc*.80,0,0),p0=(-inc*1.4,0,0),c0=(-inc*.35,0,0),c1=(-inc*.45,0,0),c2=(-inc*.3,0,0));return [pose((0,0,0),(0,alto*(.5+.5*np.sin(4*np.pi*f)),0),(1-.03*np.sin(4*np.pi*f),1+.04*np.sin(4*np.pi*f),1),onda(f,1,ax,ay,at,B),1+.06*np.sin(4*np.pi*f),360*f) for f in np.linspace(0,1,N)]
    R['walk']=quadros(np.linspace(0,.6,21),anda(21,4.,7.,11.,12,.012));R['run']=quadros(np.linspace(0,.6,25),anda(25,6.,9.,15.,30,.030))
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);u=(1,1,1)
    # ergue-se para trás e desaba como onda sobre o alvo
    Q=dict(b0=K_([(p_,(-14,0,0)),(i_,(26,0,0)),(.56,(20,0,0))]),b1=K_([(p_,(-18,8,0)),(i_,(34,-6,0)),(.56,(26,0,0))]),b2=K_([(p_,(-16,10,0)),(i_,(30,-8,0)),(.56,(20,0,0))]),b3=K_([(p_,(24,0,0)),(i_,(-34,0,0)),(.56,(-20,0,0))]),p0=K_([(p_,(-30,0,0)),(i_,(-50,0,0)),(.56,(40,0,0)),(.78,(-14,0,0))]),c0=K_([(p_,(16,0,0)),(i_,(-34,0,0)),(.56,(-22,0,0))]),c1=K_([(p_,(20,0,0)),(i_,(-34,0,0)),(.56,(-20,0,0))]),c2=K_([(p_,(26,0,0)),(i_,(-40,0,0)),(.56,(10,0,0))]))
    e=K_([(p_,(1.05,.90,1.05)),(i_,(.92,1.18,.95)),(.56,(1.06,.94,1.04))],u);b=K_([(p_,(0,0,-.06)),(i_,(0,0,.16)),(.60,(0,0,.18))]);l=K_([(p_,(1.4,)*3),(i_,(1.7,)*3),(.6,(1.1,)*3)],u);pc=K_([(p_,(.88,0,0)),(i_,(1.10,0,0)),(.6,(1.22,0,0))],(1,0,0))
    R['attack']=quadros(t,[pose(tuple(b[k]),(0,0,0),tuple(e[k]),{q:tuple(v[k]) for q,v in Q.items()},pc[k][0],220*f[k],1,l[k][0]) for k in range(len(t))])
    t=np.linspace(0,.34,14);f=t/.34;Q=dict(b0=K_([(.24,(-10,6,4)),(.6,(4,0,0))]),b1=K_([(.24,(-14,10,6)),(.6,(5,-3,0))]),b2=K_([(.24,(-14,10,6)),(.6,(6,-4,0))]),b3=K_([(.24,(-20,8,10)),(.6,(9,-4,-4))]),p0=K_([(.24,(40,0,20)),(.6,(-18,0,-8))]),c0=K_([(.24,(12,-10,0)),(.6,(-4,4,0))]),c1=K_([(.24,(16,-14,0)),(.6,(-6,6,0))]),c2=K_([(.24,(22,-18,0)),(.6,(-8,8,0))]));e=K_([(.22,(1.10,.86,1.06)),(.55,(.95,1.07,.98))],u);b=K_([(.24,(0,0,-.08)),(.6,(0,0,-.03))]);o=K_([(.2,(0,.25,0)),(.6,(0,.55,0))],(0,1,0))
    R['hit']=quadros(t,[pose(tuple(b[k]),(0,0,0),tuple(e[k]),{q:tuple(v[k]) for q,v in Q.items()},1.08,0,o[k][1]) for k in range(len(t))])
    t=np.linspace(0,.95,30);f=t/.95;q=lambda z,*l:curva([(0,z)]+list(l),f);Q=dict(b0=q((0,0,0),(.15,(-6,0,0)),(.55,(16,0,8)),(1,(20,0,10))),b1=q((0,0,0),(.15,(-8,0,0)),(.55,(30,0,12)),(1,(40,0,14))),b2=q((0,0,0),(.15,(-10,0,0)),(.55,(34,0,10)),(1,(46,0,12))),b3=q((0,0,0),(.15,(-12,0,0)),(.55,(22,0,10)),(1,(30,0,12))),p0=q((0,0,0),(.5,(30,0,10)),(1,(50,0,10))),c0=q((0,0,0),(1,(10,0,0))),c1=q((0,0,0),(1,(14,0,0))),c2=q((0,0,0),(1,(24,0,0))))
    e=q(u,(.14,(.95,1.08,.95)),(.42,(1.08,.70,1.08)),(.72,(1.75,.16,.78)),(1,(2.05,.060,.60)));pc=q((1,0,0),(.4,(1.08,0,0)),(1,(1.30,0,0)));o=q((0,1,0),(.35,(0,.5,0)),(.6,(0,.1,0)),(1,(0,.08,0)));l=q(u,(.5,(.8,)*3),(1,(.3,)*3));z=q((0,0,0),(.5,(0,-.01,0)),(1,(0,-.032,0)))
    R['defeat']=quadros(t,[pose((0,0,0),tuple(z[k]),tuple(e[k]),{a:tuple(v[k]) for a,v in Q.items()},pc[k][0],40*f[k],o[k][1],l[k][0]) for k in range(len(t))]);return R
if __name__=='__main__':grava(pecas_())
