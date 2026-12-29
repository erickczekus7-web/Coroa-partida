# ossos, pesos e movimentos próprios (roda dentro de concha.py)
from scipy.optimize import least_squares
from scipy.interpolate import PchipInterpolator
PV=V((.012,.440,.000));SB=V((.018,.060,.040))
OS=dict(base=(None,(0,0,0)),corpo=('base',(.010,.240,.030)),concha=('corpo',(-.02,.470,-.030)),pesc=('corpo',PV),cabeca=('pesc',(.014,.530,.180)),tromba0=('cabeca',TR[0]),tromba1=('tromba0',TR[1]+V((0,-.012,.030))),
 olhoE0=('cabeca',OLH[0][0]),olhoE1=('olhoE0',OLH[0][2]-V((0,.040,.022))),olhoD0=('cabeca',OLH[1][0]),olhoD1=('olhoD0',OLH[1][2]-V((0,.040,.022))),
 braco0=('corpo',BR[0]),braco1=('braco0',BR[1]),braco2=('braco1',BR[2]),garra=('braco2',BR[3]),pe0=('base',SB),pe1=('pe0',(.018,.040,.270)))
NO=list(OS);IO={n:i for i,n in enumerate(NO)};PO=V([OS[n][1] for n in NO]).astype(float);PAI=[IO[OS[n][0]] if OS[n][0] else -1 for n in NO]
def pesos(nome,P):
    W=np.zeros((len(P),len(NO)));x,y,z=P.T;I=IO
    if nome in('concha','craca'):W[:,I['concha']]=1;return W
    if nome=='garra':W[:,I['garra']]=1;return W
    if nome=='manto':k=ss(.075,.115,loc(P)[:,2]);W[:,I['concha']]=1-.45*k;W[:,I['corpo']]=.45*k;return W
    if nome in('olho','haste'):
        for (a,m_,o,r),s,n in zip(OLH,(1,-1),'ED'):
            m=(x-CB[0])*s>0;t,_=ao_longo(P,[a,m_,o-V((0,.030,.022))]);k=ss(.02,.35,t);e=ss(.62,.95,t);e=np.where(L(P-o)<r+.018,1.,e);e=np.ones(len(P)) if nome=='olho' else e;k=np.maximum(k,e);W[m,I['cabeca']]=(1-k)[m];W[m,I['olho'+n+'0']]=(k*(1-e))[m];W[m,I['olho'+n+'1']]=(k*e)[m]
        return W
    if nome=='tromba':t,_=ao_longo(P,TR);k=ss(.0,.22,t);e=ss(.35,.65,t);W[:,I['cabeca']]=1-k;W[:,I['tromba0']]=k*(1-e);W[:,I['tromba1']]=k*e;return W
    # corpo: coluna, pescoço, pé e braço
    s=ss(.05,.21,y);f=ss(.18,.34,z)*(1-s);W[:,I['pe0']]=(1-s)*(1-f);W[:,I['pe1']]=f;d=nz(PO[I['cabeca']]-PV);q=(P-PV)@d;p1=ss(-.05,.07,q)*ss(.30,.40,y);p2=ss(.10,.26,q)*ss(.36,.46,y);W[:,I['corpo']]=s*(1-p1);W[:,I['pesc']]=s*p1*(1-p2);W[:,I['cabeca']]=s*p1*p2
    t,db=ao_longo(P,BR);k=ss(.145,.095,db)*ss(.04,.24,t);a=ss(.26,.44,t);b=ss(.60,.76,t);c=ss(.92,1.,t)*.8;W*=(1-k)[:,None];W[:,I['braco0']]+=k*(1-a);W[:,I['braco1']]+=k*a*(1-b);W[:,I['braco2']]+=k*a*b*(1-c);W[:,I['garra']]+=k*a*b*c;return W/W.sum(1,keepdims=True)
# ---- contas de rotação
def Rx(g):c,s=np.cos(g),np.sin(g);return V([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(g):c,s=np.cos(g),np.sin(g);return V([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(g):c,s=np.cos(g),np.sin(g);return V([[c,-s,0],[s,c,0],[0,0,1]])
eu=lambda e:Ry(np.radians(e[1]))@Rx(np.radians(e[0]))@Rz(np.radians(e[2]))
def quat(R):from scipy.spatial.transform import Rotation as Q;return Q.from_matrix(R).as_quat()
def mundo_ossos(pose):  # pose: osso -> dict(r=(x,y,z) graus, t=deslocamento, s=escala)
    M=[]
    for i,n in enumerate(NO):
        q=pose.get(n,{});m=np.eye(4);m[:3,:3]=eu(q.get('r',(0,0,0)))*V(q.get('s',(1,1,1)));m[:3,3]=PO[i]-(PO[PAI[i]] if PAI[i]>=0 else 0)+V(q.get('t',(0,0,0)));M.append(m if PAI[i]<0 else M[PAI[i]]@m)
    return M
def leva(M,osso,p):i=IO[osso];return (M[i]@np.append(V(p)-PO[i],1))[:3]
def pele(M,sub):
    P=MALHA['P'][sub].astype(float);J=MALHA['J'][sub].astype(int);w=MALHA['W'][sub];Mi=np.stack([m@np.block([[np.eye(3),-PO[i][:,None]],[np.zeros((1,3)),1]]) for i,m in enumerate(M)]);H_=np.c_[P,np.ones(len(P))];return np.einsum('ij,ijkl,il->ik',w,Mi[J],H_)[:,:3]
def curva(ks,t):  # [(tempo, valores)] suave
    ks=sorted(ks,key=lambda k:k[0]);return PchipInterpolator([k[0] for k in ks],V([k[1] for k in ks]).astype(float))(t)
def quadros(t,poses,ciclo=False):
    fx={}
    for n in NO:
        i=IO[n];rs=np.stack([quat(eu(p.get(n,{}).get('r',(0,0,0)))) for p in poses])
        for k in range(1,len(rs)):rs[k]*=1 if rs[k]@rs[k-1]>=0 else -1
        fx[(n,'rotation')]=rs
        if any('t' in p.get(n,{}) for p in poses) or n in('base','corpo','pe0'):fx[(n,'translation')]=np.stack([PO[i]-(PO[PAI[i]] if PAI[i]>=0 else 0)+V(p.get(n,{}).get('t',(0,0,0))) for p in poses])
        if any('s' in p.get(n,{}) for p in poses):fx[(n,'scale')]=np.stack([V(p.get(n,{}).get('s',(1,1,1))).astype(float) for p in poses])
    if ciclo:
        for k in fx:fx[k][-1]=fx[k][0]
    return t,fx
PONTA=GA[-1]+V((.012,.028,-.004))
def repouso(f):  # respiração, olhos que passeiam cada um para um lado, tromba que fareja
    s=lambda n,h=0.:np.sin(2*np.pi*(n*f+h));return dict(corpo=dict(r=(1.6*s(1),1.2*s(1,.25),0),t=(0,.006*s(1,.1),0)),concha=dict(r=(-1.4*s(1,.05),0,.8*s(1,.3))),pesc=dict(r=(2.2*s(1,.15),2.0*s(1,.4),0)),cabeca=dict(r=(-2.5*s(1,.2),3.*s(1,.55),0)),
        olhoE0=dict(r=(5*s(2,.1),7*s(1,.0),-5*s(1,.35))),olhoE1=dict(r=(4*s(2,.2),13*s(1,.05),0)),olhoD0=dict(r=(5*s(2,.45),7*s(1,.42),5*s(1,.8))),olhoD1=dict(r=(4*s(2,.6),13*s(1,.47),0)),tromba0=dict(r=(6*s(2,.0),9*s(1,.3),0)),tromba1=dict(r=(11*s(2,-.1),13*s(1,.2),0)),
        braco0=dict(r=(3*s(1,.5),2*s(1),0)),braco1=dict(r=(-4*s(1,.45),0,0)),braco2=dict(r=(4*s(1,.35),0,0)),garra=dict(r=(6*s(1,.25),0,3*s(1,.1))),pe1=dict(r=(1.5*s(1,.5)-1.,0,0)))
def anda(N,S,duty,alto,incl):  # a garra finca na frente e puxa; o pé salta e pousa: nada escorrega
    ps=[];x0=None;zc=.52;fs=np.linspace(0,1,N)
    for f in list(fs[:-1])*2:   # duas voltas, para o ciclo fechar
        # garra: apoio em f 0..duty
        u=f/duty if f<duty else (f-duty)/(1-duty);A2=S*duty/2
        if f<duty:gz,gy=zc+A2-2*A2*u,.012-.028*np.sin(np.pi*u)
        else:w=u*u*(3-2*u);gz,gy=zc-A2+2*A2*w,.012+(.24+.25*S)*np.sin(np.pi*u)**.8
        # pé: apoio no resto do ciclo
        v=(f-duty)/(1-duty);B2=S*(1-duty)/2
        if f>=duty:pz_,py_=B2-2*B2*v,0.
        else:w=u*u*(3-2*u);pz_,py_=-B2+2*B2*w,alto*np.sin(np.pi*u)**1.2
        c=np.cos(2*np.pi*(f-duty*.5));y=alto*.62*max(0,np.sin(np.pi*u))**1.1 if f<duty else -.022*np.sin(np.pi*v)
        p=dict(corpo=dict(r=(incl*(.45+.55*np.cos(2*np.pi*(f+.10))),2.5*np.sin(2*np.pi*f),2.*np.cos(2*np.pi*f)),t=(0,y,.45*pz_)),concha=dict(r=(-incl*.45*np.cos(2*np.pi*(f-.06)),0,-2*np.sin(2*np.pi*f))),pe0=dict(r=(0 if f>=duty else 16*np.sin(2*np.pi*u)*min(1,alto/.10),0,0),t=(0,py_,pz_)),pe1=dict(r=(-7*np.sin(np.pi*u) if f<duty else 0,0,0)),
            pesc=dict(r=(-incl*.35*np.cos(2*np.pi*(f+.05)),0,0)),cabeca=dict(r=(-incl*.30*np.cos(2*np.pi*(f-.02)),0,0)),olhoE0=dict(r=(-10*np.cos(2*np.pi*(f-.10)),0,4*np.sin(2*np.pi*f))),olhoD0=dict(r=(-10*np.cos(2*np.pi*(f-.12)),0,-4*np.sin(2*np.pi*f))),olhoE1=dict(r=(6*np.cos(2*np.pi*(f-.20)),0,0)),olhoD1=dict(r=(6*np.cos(2*np.pi*(f-.22)),0,0)),tromba0=dict(r=(9*np.cos(2*np.pi*(f-.15)),0,0)),tromba1=dict(r=(16*np.cos(2*np.pi*(f-.25)),0,0)))
        al=V((-.30,gy,gz));dirz=V((.10,-1.,.50 if f<duty else .75));dirz=nz(dirz)
        def erro(q):
            p['braco0']=dict(r=(q[0],q[4],0));p['braco1']=dict(r=(q[1],q[5],0));p['braco2']=dict(r=(q[2],0,0));p['garra']=dict(r=(q[3],0,q[6]));M=mundo_ossos(p);t_=leva(M,'garra',PONTA);b_=leva(M,'garra',GA[-2]);pu=leva(M,'garra',BR[3]);r=[*(t_-al)*60,*(nz(t_-b_)-dirz)*.6,min(0,pu[1]-.13)*30,*(q/V([60,60,60,110,40,40,60])*.35)]
            return V(r+list((q-x0)/40*.35) if x0 is not None else r+[0]*7)
        q=least_squares(erro,x0 if x0 is not None else V([5.,15,20,80,0,0,0])).x;erro(q);x0=q;ps.append(p);al_=leva(mundo_ossos(p),'garra',PONTA)-al;ERR.append(np.abs(al_).max())
    ps=ps[N-1:];return ps+[ps[0]]
ERR=[]
def golpe(ks,t,T_):  # ks: osso -> lista (tempo relativo, (x,y,z)); 'osso.t' desloca; 'osso.s' escala
    f=t/T_;c={k:curva([(0,(1,1,1) if k.endswith('.s') else (0,0,0))]+l+([(1,(1,1,1) if k.endswith('.s') else (0,0,0))] if l[-1][0]<1 else []),f) for k,l in ks.items()};ps=[]
    for i in range(len(t)):
        p={}
        for k,v in c.items():n,q=(k.split('.')+['r'])[:2];p.setdefault(n,{})[q]=tuple(v[i])
        ps.append(p)
    return ps
def CLIPES():
    R={};t=np.linspace(0,3.2,33);R['idle']=quadros(t,[repouso(x/3.2) for x in t],True)
    R['walk']=quadros(np.linspace(0,.60,25),anda(25,.46,.46,.050,7.),True);R['run']=quadros(np.linspace(0,.60,21),anda(21,.86,.42,.130,13.),True);print('garra fora do lugar (m)',round(max(ERR),4))
    T_=.55;p,i_=.16/T_,.24/T_;t=np.linspace(0,T_,24);t=np.unique(np.r_[t,.16,.24])
    at={'corpo':[(p,(-13,-30,0)),(i_,(15,22,-3)),(.60,(13,26,-3)),(.80,(5,8,0))],'corpo.t':[(p,(0,-.015,-.050)),(i_,(0,-.010,.070)),(.60,(0,-.010,.080))],'base.t':[(p,(0,0,-.05)),(i_,(0,.0,.15)),(.60,(0,0,.17)),(.85,(0,0,.05))],'concha':[(p,(5,0,0)),(i_+.03,(-7,0,4)),(.65,(-3,0,2))],'pesc':[(p,(-8,12,0)),(i_,(12,-10,0)),(.6,(9,-10,0))],'cabeca':[(p,(-4,12,0)),(i_,(6,-8,0)),(.6,(4,-8,0))],
        'braco0':[(p,(-52,-22,0)),(i_,(-24,30,0)),(.58,(-16,54,0)),(.80,(-6,20,0))],'braco1':[(p,(-34,-12,0)),(i_,(-8,24,0)),(.58,(-6,38,0)),(.80,(-4,12,0))],'braco2':[(p,(-22,0,0)),(i_,(10,12,0)),(.58,(4,20,0)),(.80,(2,6,0))],'garra':[(p,(-30,-10,0)),(i_,(48,20,-34)),(.58,(34,34,-46)),(.80,(10,10,-10))],
        'olhoE0':[(p,(-16,0,8)),(i_,(22,0,0)),(.6,(12,0,0))],'olhoD0':[(p,(-16,0,-8)),(i_,(22,0,0)),(.6,(12,0,0))],'tromba0':[(p,(-24,0,0)),(i_,(-34,0,0)),(.6,(-14,0,0))],'tromba1':[(p,(-20,0,0)),(i_,(-40,0,0)),(.6,(-10,0,0))],'pe1':[(p,(-10,0,0)),(i_,(0,0,0))]}
    R['attack']=quadros(t,golpe(at,t,T_));t=np.linspace(0,.34,14)
    hi={'corpo':[(.22,(-10,14,3)),(.55,(4,-4,0))],'base.t':[(.22,(0,0,-.10)),(.55,(0,0,-.06))],'concha':[(.24,(20,0,-4)),(.58,(8,0,0))],'concha.t':[(.24,(0,-.02,.05)),(.60,(0,0,.02))],'pesc':[(.22,(16,8,0)),(.55,(4,0,0))],'pesc.t':[(.22,(0,-.02,-.050)),(.6,(0,0,-.02))],'cabeca':[(.22,(10,0,0)),(.55,(0,0,0))],'olhoE0':[(.24,(-52,0,18)),(.60,(-20,0,6))],'olhoD0':[(.24,(-52,0,-18)),(.60,(-20,0,-6))],'olhoE0.s':[(.24,(.94,.74,.94)),(.70,(1,1,1))],'olhoD0.s':[(.24,(.94,.74,.94)),(.70,(1,1,1))],'tromba0':[(.24,(34,0,0)),(.6,(8,0,0))],'tromba1':[(.24,(40,0,0)),(.6,(10,0,0))],'braco0':[(.24,(-30,14,0)),(.6,(-10,4,0))],'braco1':[(.24,(-28,10,0)),(.6,(-8,0,0))],'garra':[(.24,(18,20,0)),(.6,(6,4,0))]}
    R['hit']=quadros(t,golpe(hi,t,.34));T_=.95;t=np.linspace(0,T_,30)
    # derrota: recolhe tudo e a concha tomba de lado
    e=lambda a,b,c:[(.16,a),(.42,b),(1,c)]
    df={'base':[(.12,(-8,0,-4)),(.34,(0,0,14)),(.56,(0,0,74)),(.68,(0,0,62)),(.80,(0,0,72)),(1,(0,0,71))],'corpo':[(.14,(-12,0,0)),(.40,(6,0,0)),(1,(4,0,0))],'pesc':e((-14,0,0),(20,0,0),(24,0,0)),'pesc.t':e((0,0,0),(-.0,-.05,-.10),(-.0,-.06,-.12)),'cabeca':e((-12,0,0),(26,0,0),(30,0,0)),'cabeca.s':e((1,1,1),(.86,.86,.86),(.80,.80,.80)),
        'olhoE0':e((-26,0,14),(44,0,0),(58,0,10)),'olhoD0':e((-26,0,-14),(48,0,0),(62,0,-10)),'olhoE1':e((0,0,0),(24,0,0),(34,0,0)),'olhoD1':e((0,0,0),(24,0,0),(34,0,0)),'tromba0':e((-20,0,0),(26,0,0),(30,0,0)),'tromba1':e((-30,0,0),(34,0,0),(44,0,0)),
        'braco0':e((-46,-10,0),(0,48,0),(6,66,0)),'braco1':e((-30,0,0),(6,34,0),(12,48,0)),'braco2':e((-10,0,0),(6,24,0),(10,34,0)),'garra':e((-20,0,0),(30,20,0),(46,26,30)),'pe0.s':e((1,1,1),(.80,1,.66),(.72,1.05,.52)),'pe0.t':e((0,0,0),(-.0,.07,-.02),(-.0,.10,-.03)),'pe1':e((-8,0,0),(-34,0,0),(-46,0,0))}
    ps=golpe(df,t,T_);sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//5000))
    alt=[-pele(mundo_ossos(p),sub)[:,1].min() for p in ps]
    for x,p,a in zip(t/T_,ps,alt):p['base']['t']=(.16*ss(.3,.6,x),a*ss(.02,.25,x)+(.05*np.sin(np.pi*np.clip((x-.30)/.24,0,1))),-.04*ss(0,.3,x))
    R['defeat']=quadros(t,ps);cg=np.argmax(MALHA['W'][sub],1);oss=MALHA['J'][sub][np.arange(len(sub)),cg];q=pele(mundo_ossos(ps[-1]),sub);print('derrota: mais baixo por osso',{NO[k]:round(q[oss==k,1].min(),3) for k in np.unique(oss)})
    print('golpe: garra mais baixa',round(min(pele(mundo_ossos(p),sub)[oss==IO['garra'],1].min() for p in golpe(at,np.linspace(0,.55,24),.55)),3));return R
