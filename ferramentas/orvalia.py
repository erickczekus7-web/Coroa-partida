# Orvalia (053): gota de água viva, luz dourada por dentro, sobre uma poça de anéis.  uso: python3 orvalia.py saida.glb voxel triângulos
import sys,json,struct,os,numpy as np,cv2,xatlas,fast_simplification
_d='/home/claude/gera' if not '__file__' in globals() else os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(_d,'mapa'))
import gente as g
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,un,mix
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
A=sys.argv;OUT=A[1];H=float(A[2]) if len(A)>2 else .010;ALVO=int(A[3]) if len(A)>3 else 0;f4='f4';NOME='Orvalia'
exec(open(os.path.join(_d,'motor.py')).read());exec(open(os.path.join(_d,'liquido.py')).read())
esqueleto(dict(base=(None,(0,0,0)),poca=('base',(0,.01,0)),halo=('base',(0,.30,0)),corpo=('base',(0,.062,0)),meio=('corpo',(0,.330,0)),ponta0=('meio',(0,.440,-.004)),ponta1=('ponta0',(.014,.525,-.010)),olhoE=('corpo',(.064,.292,.170)),olhoD=('corpo',(-.064,.292,.170)),luz=('corpo',(0,.235,0))))
GOTA=[(0,.262,0,.205),(0,.330,0,.182),(0,.395,-.002,.140),(.002,.450,-.006,.096),(.010,.500,-.010,.060),(.028,.545,-.012,.034),(.056,.580,-.010,.016),(.084,.592,-.006,.005)]
def gota(p):
    d=eli(p,(0,.258,0),(.212,.200,.206))
    for a,b in zip(GOTA[:-1],GOTA[1:]):d=un(d,caps(p,a[:3],b[:3],a[3],b[3]),.035)
    return d
def peso(P):
    y=P[:,1];W=np.zeros((len(P),len(NO)));a=ss(.24,.40,y);b=ss(.40,.49,y);c=ss(.50,.56,y);W[:,IO['corpo']]=1-a;W[:,IO['meio']]=a*(1-b);W[:,IO['ponta0']]=a*b*(1-c);W[:,IO['ponta1']]=a*b*c;return W
def pecas_():
    v,n,t=malha_sdf(gota,(-.25,.03,-.25),(.25,.64,.25),H,ALVO);c=np.tile(hx('3fa8f6'),(len(v),1));c=mix(c,'2468dc',.70*ss(.30,.10,v[:,1]));c=mix(c,'a8e8ff',.60*ss(.42,.58,v[:,1]));c=mix(c,'74ccff',.60*ss(.13,.05,np.hypot(v[:,0],(v[:,1]-.30)*.9))*ss(.08,.16,v[:,2]))
    F=[dict(P=v,N=n,C=c,W=peso(v),I=t,mat=0),poca((0,0,0),.36,'poca')]
    for s,o in((1,'olhoE'),(-1,'olhoD')):F.append(bola((s*.064,.292,.2015),(.0195,.0415,.0170),o,'ffffff',14,10,3))
    F+=[bola((0,.225,-.01),(.120,.115,.110),'luz','ffd98a',14,10)]
    r=np.random.default_rng(2)
    for k in range(7):a=r.uniform(0,6.28);q=r.uniform(.05,.13);F.append(bola((np.cos(a)*q,r.uniform(.14,.36),np.sin(a)*q),r.uniform(.007,.015),'luz' if k%2 else 'meio','cff4ff',8,6))   # bolhas
    for k in range(12):a=k/12*6.28+r.uniform(-.2,.2);q=r.uniform(.26,.40);F.append(bola((np.cos(a)*q,r.uniform(.05,.55),np.sin(a)*q),r.uniform(.006,.013),'halo','ffe08a' if k%3 else 'e8fbff',7,5))
    for k in range(9):a=k/9*6.28+r.uniform(-.25,.25);q=r.uniform(.22,.34);F.append(bola((np.cos(a)*q,r.uniform(.020,.050),np.sin(a)*q),r.uniform(.008,.017),'poca','7cd0fa',8,6,4))   # gotinhas
    return F
def pula(f,S,duty,alto):  # gota quicando: no chão achata e fica parada; no ar estica
    if f<duty:u=f/duty;z=S*duty*(.5-u);y=0;k=np.sin(np.pi*u);e=(1+.22*k,1-.30*k,1+.22*k)
    else:u=(f-duty)/(1-duty);z=S*duty*(u*u*(3-2*u)-.5);y=alto*4*u*(1-u);k=abs(np.cos(np.pi*u))**1.5;e=(1-.13*k,1+.20*k,1-.13*k)
    return z,y,e
def pose(e=(1,1,1),t=(0,0,0),r=(0,0,0),p0=(0,0,0),p1=(0,0,0),m=(0,0,0),pc=1.,hl=0.,ol=1.,lz=1.,b=(0,0,0)):
    return dict(base=dict(t=b),corpo=dict(s=e,t=t,r=r),meio=dict(r=m),ponta0=dict(r=p0),ponta1=dict(r=p1),poca=dict(s=(pc,1,pc)),halo=dict(r=(0,hl,0)),olhoE=dict(s=(1,ol,1)),olhoD=dict(s=(1,ol,1)),luz=dict(s=(lz,)*3))
def CLIPES():
    R={};t=np.linspace(0,3.,31);s=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h));ps=[]
    for f in t/3.:q=s(f,2);ps.append(pose((1+.030*q,1-.040*q,1+.030*q),(0,.012+.010*s(f,1,.1),0),(2*s(f,1,.3),4*s(f,1),2*s(f,1,.55)),(7*s(f,2,-.12),0,9*s(f,1,.2)),(12*s(f,2,-.22),0,15*s(f,1,.1)),(3*s(f,2,-.05),0,4*s(f,1,.3)),1+.05*s(f,2,.4),360*f,1-.95*max(0,1-abs(f-.62)/.035),1+.10*s(f,3)))
    ps[-1]=ps[0]
    R['idle']=quadros(t,ps)
    def anda(N,S,duty,alto,inc):
        ps=[]
        for f in np.linspace(0,1,N):z,y,e=pula(f,S,duty,alto);d=2*np.pi*f;ps.append(pose(e,(0,y,z),(inc*(.6-np.cos(d-.9)),0,0),(-22*np.cos(d-1.6)-inc,0,5*np.sin(d)),(-34*np.cos(d-2.3)-inc,0,8*np.sin(d-.5)),(-9*np.cos(d-1.1),0,0),1+.16*np.cos(d-np.pi*duty)*.8,360*f,1,1))
        return ps
    R['walk']=quadros(np.linspace(0,.6,21),anda(21,.44,.42,.075,7));R['run']=quadros(np.linspace(0,.6,25),anda(25,.95,.32,.165,13))
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);u=(1,1,1)
    e=K_([(p_,(1.26,.62,1.26)),(i_,(.82,1.02,1.42)),(.52,(1.30,.66,1.16)),(.72,(.94,1.10,.94))],u);z=K_([(p_,(0,0,-.10)),(i_,(0,.075,.26)),(.52,(0,.0,.27)),(.74,(0,.03,.12))]);r=K_([(p_,(-14,0,0)),(i_,(26,0,0)),(.52,(6,0,0))]);a=K_([(p_,(-26,0,0)),(i_,(-46,0,0)),(.52,(42,0,0)),(.74,(-12,0,0))]);l=K_([(p_,(1.5,)*3),(i_,(1.9,)*3),(.6,(1.1,)*3)],u);pc=K_([(p_,(.8,0,0)),(i_,(1.25,0,0)),(.6,(1.4,0,0))],(1,0,0))
    R['attack']=quadros(t,[pose(tuple(e[k]),tuple(z[k]),tuple(r[k]),tuple(a[k]),tuple(a[k]*1.3),tuple(r[k]*.3),pc[k][0],200*f[k],1,l[k][0]) for k in range(len(t))])
    t=np.linspace(0,.34,14);f=t/.34;e=K_([(.22,(1.20,.72,.86)),(.52,(.90,1.14,1.04)),(.76,(1.05,.95,1.03))],u);z=K_([(.24,(0,0,-.10)),(.6,(0,.01,-.04))]);r=K_([(.24,(-20,10,6)),(.55,(8,-4,-3))]);a=K_([(.24,(44,0,16)),(.55,(-22,0,-8))]);o=K_([(.20,(0,.25,0)),(.6,(0,.5,0))],(0,1,0))
    R['hit']=quadros(t,[pose(tuple(e[k]),tuple(z[k]),tuple(r[k]),tuple(a[k]),tuple(a[k]*1.3),tuple(r[k]*.4),1.12,0,o[k][1]) for k in range(len(t))])
    t=np.linspace(0,.95,30);f=t/.95;q=lambda z,*l:curva([(0,z)]+list(l),f);e=q(u,(.12,(.88,1.16,.88)),(.32,(1.28,.62,1.28)),(.44,(1.18,.72,1.18)),(.72,(1.58,.13,1.58)),(1,(1.66,.055,1.66)));a=q((0,0,0),(.2,(-20,0,10)),(.5,(50,0,30)),(1,(66,0,40)));pc=q((1,0,0),(.4,(1.15,0,0)),(1,(1.42,0,0)));o=q((0,1,0),(.35,(0,.5,0)),(.55,(0,.12,0)),(1,(0,.10,0)));l=q(u,(.5,(.9,)*3),(1,(.35,)*3));z=q((0,0,0),(.12,(0,.03,0)),(.4,(0,-.015,0)),(1,(0,-.040,0)))
    R['defeat']=quadros(t,[pose(tuple(e[k]),tuple(z[k]),(0,0,0),tuple(a[k]),tuple(a[k]*.6),tuple(a[k]*.2),pc[k][0],40*f[k],o[k][1],l[k][0]) for k in range(len(t))]);return R
if __name__=='__main__':grava(pecas_())
