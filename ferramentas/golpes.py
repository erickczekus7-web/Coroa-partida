# golpes.py arquivo.glb ... : troca o clipe "attack" pelo golpe próprio de cada criatura (número no começo do nome, ou NUM=013)
import sys,os,re,json,struct,numpy as np
from scipy.interpolate import PchipInterpolator
V=lambda x:np.asarray(x,float);nz=lambda v:v/np.linalg.norm(v)
def qmul(a,b):x1,y1,z1,w1=a;x2,y2,z2,w2=b;return V([w1*x2+x1*w2+y1*z2-z1*y2,w1*y2-x1*z2+y1*w2+z1*x2,w1*z2+x1*y2-y1*x2+z1*w2,w1*w2-x1*x2-y1*y2-z1*z2])
qi=lambda q:q*V([-1,-1,-1,1]);rot=lambda q,v:qmul(qmul(q,np.append(v,0)),qi(q))[:3]
def eix(ax,g):g=np.radians(g)/2;return np.append(nz(V(ax))*np.sin(g),np.cos(g))
eul=lambda x,y=0,z=0:qmul(eix((0,1,0),y),qmul(eix((1,0,0),x),eix((0,0,1),z)))
def entre(a,b):
    a,b=nz(V(a)),nz(V(b));q=np.append(np.cross(a,b),1+a@b)
    return eix((0,1,0),180) if np.linalg.norm(q)<1e-6 else nz(q)
def logq(q):q=q if q[3]>=0 else -q;s=np.linalg.norm(q[:3]);return q[:3]*(2*np.arctan2(s,q[3])/s if s>1e-9 else 2)
def expq(r):g=np.linalg.norm(r);return V([0,0,0,1.]) if g<1e-9 else np.append(r/g*np.sin(g/2),np.cos(g/2))
T=.55;PREP=.16;IMP=.24  # preparo termina em .16 s, contato em .24 s (o jogo acerta a velocidade de cada parte)
E=lambda x=0,y=0,z=0:('e',x,y,z)   # giro direto em graus; tupla de 3 = direção do osso (x para fora do corpo); 4º valor = giro em torno do próprio osso
p,i_=PREP/T,IMP/T
# cada golpe: osso -> [(tempo, pose)]; corpo e cabeça em graus (x = inclinar para a frente, y = virar para a esquerda dela), 'vai' = deslocamento
def espelho(g):
    r={}
    for k,L in g.items():
        k2={'bD':'bE','aD':'aE','bE':'bD','aE':'aD','pD':'pE','pE':'pD'}.get(k,k);r[k2]=[(t,(v[0],-v[1],-v[2]) if k in('corpo','cabeca') else (-v[0],v[1],v[2]) if k=='vai' else ('e',v[1],-v[2],-v[3]) if v and v[0]=='e' else v) for t,v in L]
    return r
def corte(a=1.):return dict(corpo=[(p,(4,-40*a,0)),(i_,(13,36*a,0)),(.70,(9,-30*a,0)),(.80,(4,-26*a,0))],cabeca=[(p,(-4,-8,0)),(i_,(6,8,0)),(.70,(5,-6,0))],vai=[(p,(0,-.02,-.05)),(i_,(0,-.02,.13)),(.70,(0,-.02,.15))],
    bD=[(p,(.75,.62,-.35)),(i_,(-.05,-.05,1)),(.58,(-.5,-.45,.8))],aD=[(p,(.35,.95,-.25)),(i_,(-.30,-.05,1)),(.58,(-.9,-.35,.35))],bE=[(p,(.35,-.75,.55)),(i_,(.80,.35,-.45)),(.56,(.75,.60,-.25)),(.70,(-.05,-.05,1)),(.82,(-.45,-.5,.75))],aE=[(p,(.1,-.4,.9)),(i_,(.6,.6,-.1)),(.56,(.35,.95,-.2)),(.70,(-.30,-.05,1)),(.82,(-.8,-.4,.4))],pD=[(i_,E(-20)),(.7,E(6))],pE=[(p,E(8)),(i_,E(20)),(.7,E(-16))])
def estocada():return dict(corpo=[(p,(-2,-42,0)),(i_,(16,34,0)),(.56,(15,32,0))],cabeca=[(p,(0,-8,0)),(i_,(4,6,0))],vai=[(p,(0,-.03,-.08)),(i_,(0,-.05,.20)),(.56,(0,-.05,.20))],bD=[(p,(.45,-.35,-.85)),(i_,(.10,-.30,1)),(.56,(.10,-.30,1))],aD=[(p,E(74,0,0)),(i_,E(70,0,0)),(.56,E(71,0,0))],bE=[(p,(.35,-.35,.85)),(i_,(.75,-.35,-.6))],aE=[(p,(-.1,.1,1)),(i_,(.7,-.1,-.4))],pD=[(p,E(10)),(i_,E(26))],pE=[(p,E(-12)),(i_,E(-30))])
def porrada():return dict(corpo=[(p,(-14,-20,0)),(i_,(24,16,0)),(.56,(22,14,0))],cabeca=[(p,(-10,0,0)),(i_,(8,0,0))],vai=[(p,(0,.03,-.05)),(i_,(0,-.05,.12)),(.56,(0,-.05,.12))],bD=[(p,(.45,.88,.10)),(i_,(.10,-.12,1)),(.56,(.10,-.22,1))],aD=[(p,E(-52,0,0)),(i_,E(66,0,0)),(.56,E(74,0,0))],bE=[(p,(.6,-.45,.6)),(i_,(.75,-.55,.2))],pD=[(p,E(-10)),(i_,E(14))],pE=[(p,E(8)),(i_,E(-16))])
def magia():return dict(corpo=[(p,(-10,34,0)),(i_,(10,-26,0)),(.60,(9,-24,0))],cabeca=[(p,(-10,6,0)),(i_,(3,-4,0))],vai=[(p,(0,.02,-.05)),(i_,(0,0,.07)),(.60,(0,0,.07))],bE=[(p,(.60,-.25,-.65)),(i_,(.05,.12,1)),(.60,(.05,.12,1))],aE=[(p,(.15,.80,.25)),(i_,(-.05,.10,1)),(.60,(-.05,.14,1))],bD=[(p,(.55,-.60,.55)),(i_,(.80,.15,.45)),(.60,(.80,.18,.45))],aD=[(p,E(8,0,0)),(i_,E(-14,0,8)),(.60,E(-12,0,8))],pD=[(i_,E(12))],pE=[(p,E(8)),(i_,E(-14))])
def soco(a=1.):return dict(corpo=[(p,(-4,-38*a,0)),(i_,(12*a,40*a,0)),(.56,(11*a,37*a,0))],cabeca=[(p,(0,-6,0)),(i_,(4,8,0))],vai=[(p,(0,-.03*a,-.06)),(i_,(0,-.03*a,.15)),(.56,(0,-.03*a,.15))],bD=[(p,(.45,-.40,-.80)),(i_,(-.10,.05,1)),(.56,(-.10,.05,1))],aD=[(p,(.05,.10,1)),(i_,(-.08,.06,1)),(.56,(-.08,.06,1))],bE=[(p,(.15,-.25,.95)),(i_,(.45,-.55,-.70))],aE=[(p,(-.20,.35,.90)),(i_,(.0,.15,1))],pD=[(p,E(8)),(i_,E(24))],pE=[(p,E(-10)),(i_,E(-26))])
def marreta():return dict(corpo=[(p,(-18,0,0)),(i_,(26,0,0)),(.58,(25,0,0))],cabeca=[(p,(-14,0,0)),(i_,(12,0,0))],vai=[(p,(0,.05,-.06)),(i_,(0,-.06,.10)),(.58,(0,-.06,.10))],bD=[(p,(.42,.90,.05)),(i_,(.12,-.30,1)),(.58,(.12,-.38,1))],aD=[(p,(-.15,.95,-.15)),(i_,(-.12,-.60,.80)),(.58,(-.12,-.68,.75))],bE=[(p,(.42,.90,.05)),(i_,(.12,-.30,1)),(.58,(.12,-.38,1))],aE=[(p,(-.15,.95,-.15)),(i_,(-.12,-.60,.80)),(.58,(-.12,-.68,.75))],pD=[(i_,E(-10))],pE=[(i_,E(12))])
def garra(a=1.):return dict(corpo=[(p,(-14,-28*a,0)),(i_,(18,24*a,0)),(.60,(15,20*a,0))],cabeca=[(p,(-14,-6,0)),(i_,(12,6,0)),(.60,(10,5,0))],boca=[(p,(6,0,0)),(i_-.05,(26,0,0)),(.54,(0,0,0))],vai=[(p,(0,.02,-.06)),(i_,(0,-.03,.15)),(.60,(0,-.03,.14))],bD=[(p,(.75,.62,-.15)),(i_,(.0,-.05,1)),(.60,(-.35,-.55,.75))],aD=[(p,(.35,.90,.10)),(i_,(-.25,-.10,1)),(.60,(-.60,-.60,.5))],bE=[(p,(.5,-.4,.5)),(i_,(.6,-.4,-.2))],pD=[(i_,E(18))],pE=[(i_,E(-20))])
def tiro(lados='E',q=0.):  # q = quanto o cano aponta para cima do antebraço
    g=dict(corpo=[(p,(5,0,0)),(i_-.05,(5,0,0)),(i_+.04,(-17,0,0)),(.66,(-8,0,0))],cabeca=[(p,(4,0,0)),(i_+.04,(-9,0,0))],vai=[(p,(0,-.02,.03)),(i_-.05,(0,-.02,.03)),(i_+.04,(0,-.02,-.12)),(.66,(0,-.01,-.10))],pD=[(i_+.04,E(-14))],pE=[(i_+.04,E(12))])
    for s in lados:g['b'+s]=[(p,(.18,-.10-q*.5,1)),(i_-.05,(.18,-.10-q*.5,1)),(i_+.04,(.22,.12-q*.5,1)),(.66,(.20,-q*.5,1))];g['a'+s]=[(p,(-.02,.04-q,1)),(i_-.05,(-.02,.04-q,1)),(i_+.04,(-.02,.30-q,1)),(.66,(-.02,.12-q,1))]
    if not lados:g['corpo']=[(p,(-13,0,0)),(i_-.05,(-13,0,0)),(i_+.04,(-30,0,0)),(.66,(-20,0,0))]  # canhão preso ao corpo: o corpo mira
    return g
def lingua():return dict(corpo=[(p,(8,0,0)),(i_,(-14,0,0)),(.60,(-9,0,0))],cabeca=[(p,(10,0,0)),(i_,(-10,0,0))],boca=[(p,(0,0,0)),(i_,(22,0,0)),(.62,(3,0,0))],vai=[(p,(0,-.045,-.09)),(i_,(0,.07,.22)),(.60,(0,.02,.20))],pD=[(p,E(-8)),(i_,E(26))],pE=[(p,E(-8)),(i_,E(26))],bD=[(i_,E(-24))],bE=[(i_,E(-24))])
def louva():return dict(corpo=[(p,(-13,-8,0)),(i_,(15,6,0)),(.58,(13,5,0))],cabeca=[(p,(-6,0,0)),(i_,(6,0,0))],vai=[(p,(0,.01,-.07)),(i_,(0,-.02,.13)),(.58,(0,-.02,.12))],bD=[(p,(.40,.92,-.10)),(i_,(.05,.02,1)),(.58,(.0,-.20,1))],aD=[(p,(.10,.75,.65)),(i_,(-.10,-.30,1)),(.58,(-.15,-.65,.75))],bE=[(p,(.40,.92,-.10)),(i_+.09,(.05,.02,1)),(.68,(.0,-.20,1))],aE=[(p,(.10,.75,.65)),(i_+.09,(-.10,-.30,1)),(.68,(-.15,-.65,.75))])
def mordida():return dict(corpo=[(p,(12,-20,8)),(i_,(-5,14,-10)),(.58,(-2,10,-8)),(.74,(3,-6,4))],boca=[(p,(8,0,0)),(i_-.06,(30,0,0)),(i_+.05,(-3,0,0)),(.62,(0,0,0))],vai=[(p,(0,-.05,-.12)),(i_,(0,.05,.26)),(.58,(0,.03,.24))],bD=[(p,E(0,-10,14)),(i_,E(0,14,-20))],bE=[(p,E(0,10,-14)),(i_,E(0,-14,20))])
def pinca():return dict(corpo=[(p,(-9,0,0)),(i_,(9,0,0)),(.58,(8,0,0))],vai=[(p,(0,.0,-.08)),(i_,(0,-.01,.15)),(.58,(0,-.01,.15))],bD=[(p,(1,.45,.15)),(i_,(.10,.05,1)),(.58,(.02,.05,1))],aD=[(p,(.45,.8,.45)),(i_,(-.45,.05,1)),(.58,(-.60,.05,.9))],bE=[(p,(1,.45,.15)),(i_,(.10,.05,1)),(.58,(.02,.05,1))],aE=[(p,(.45,.8,.45)),(i_,(-.45,.05,1)),(.58,(-.60,.05,.9))])
def chifrada():return dict(corpo=[(p,(-9,0,0)),(i_,(7,0,0)),(.60,(-7,0,0))],cabeca=[(p,(16,0,0)),(i_,(44,0,0)),(.60,(-20,0,0))],vai=[(p,(0,-.02,-.09)),(i_,(0,-.02,.20)),(.60,(0,.03,.21))],bD=[(p,E(10)),(i_,E(-30)),(.60,E(-18))],bE=[(p,E(10)),(i_,E(-14)),(.60,E(-26))],pD=[(p,E(-8)),(i_,E(26)),(.60,E(20))],pE=[(p,E(-8)),(i_,E(30)),(.60,E(22))])
def tranco():return dict(corpo=[(p,(-24,0,0)),(i_,(6,0,0)),(.60,(4,0,0))],cabeca=[(p,(-30,0,0)),(i_,(16,0,0))],vai=[(p,(0,.13,-.06)),(i_,(0,.02,.17)),(.60,(0,.01,.16))])
def tapa():return dict(corpo=[(p,(-16,0,0)),(i_,(22,0,0)),(.62,(16,0,0))],cabeca=[(p,(-10,0,0)),(i_,(10,0,0))],vai=[(p,(0,.06,-.07)),(i_,(0,-.03,.15)),(.62,(0,-.02,.13))])
SOLTA=.34
def arcoZ():return dict(corpo=[(p,E(-3,0,0)[1:]),(SOLTA,(-4,0,0)),(SOLTA+.06,(3,0,0)),(.60,(0,0,0))],vai=[(p,(0,0,-.015)),(SOLTA+.06,(0,0,.03))],bD=[(p,E(0,4,0)),(SOLTA,E(0,5,0)),(SOLTA+.08,E(0,-16,0)),(.62,E(0,-12,0)),(.80,E(0,8,0))],aD=[(SOLTA,E(0,0,0)),(SOLTA+.08,E(0,-46,0)),(.62,E(0,-34,0)),(.80,E(0,10,0))],bE=[(SOLTA,E(0,0,0)),(SOLTA+.05,E(-5,0,0)),(.56,E(2,0,0))],aE=[(SOLTA,E(0,0,0)),(SOLTA+.05,E(-7,0,0)),(.56,E(2,0,0))])
def arcoA():return dict(corpo=[(.17,(0,30,0)),(p,(-3,38,0)),(SOLTA,(-3,38,0)),(SOLTA+.08,(4,34,0)),(.68,(2,28,0))],cabeca=[(p,(0,4,0)),(SOLTA+.08,(0,4,0))],vai=[(p,(0,0,-.03)),(SOLTA+.08,(0,0,.03))],bD=[(.17,(-.55,.0,.9)),(p,(-.62,.04,.8)),(.68,(-.60,.02,.8))],aD=[(.17,(-.55,.0,.85,ROLA)),(p,(-.62,.05,.8,ROLA)),(.68,(-.60,.04,.8,ROLA))],bE=[(.15,(.75,.05,.75)),(p,(.98,.12,.05)),(SOLTA,(.98,.12,.02)),(SOLTA+.08,(.95,.05,-.30)),(.66,(.95,-.10,-.25))],aE=[(.15,(-.85,.1,.75)),(p,(-1,.12,.12)),(SOLTA,(-1,.12,.10)),(SOLTA+.08,(.2,.35,-.4)),(.66,(.1,.0,-.2))])
ROLA=0
QUEM={**{k:chifrada for k in(1,3,4)},**{k:corte for k in(10,11,15,16)},12:lambda:espelho(magia()),19:lambda:espelho(magia()),20:magia,21:magia,22:magia,13:arcoZ,14:arcoA,17:porrada,18:porrada,23:garra,24:garra,25:garra,26:lambda:soco(.6),27:lambda:soco(.6),28:mordida,29:mordida,30:pinca,31:lambda:espelho(garra(.7)),32:tiro,33:lambda:tiro(''),34:lambda:tiro('DE',.62),35:lingua,36:lingua,37:louva,38:louva,39:soco,40:soco,41:soco,42:marreta,43:marreta,44:tranco,45:tapa,46:lambda:garra(.8),47:estocada,48:estocada}
CT={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32};NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)
def faz(f,num,so=None):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);B=bytearray(b[28+n:]);nl=j['nodes'];J=j['skins'][0]['joints']
    def le(i):a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);c=NC[a['type']];s=v.get('byteStride');t=CT[a['componentType']];q=np.frombuffer(bytes(B),t,offset=o,count=a['count']*c if not s else 0) if not s or s==c*t().nbytes else np.stack([np.frombuffer(bytes(B),t,offset=o+k*s,count=c) for k in range(a['count'])]);q=q if s and s!=c*t().nbytes else np.frombuffer(bytes(B),t,offset=o,count=a['count']*c);return q.reshape(a['count'],c)
    def poe(x):
        while len(B)%4:B.append(0)
        x=x.astype('<f4');j['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=x.nbytes));B.extend(x.tobytes());j['accessors'].append(dict(bufferView=len(j['bufferViews'])-1,componentType=5126,count=len(x),type={1:'SCALAR',3:'VEC3',4:'VEC4'}[x.shape[1]],**(dict(min=[float(x.min())],max=[float(x.max())]) if x.shape[1]==1 else {})));return len(j['accessors'])-1
    an=next(a for a in j['animations'] if a['name']=='attack');pai={c:k for k,x in enumerate(nl) for c in x.get('children',[])};PA=[J.index(pai[a]) if pai.get(a) in J else -1 for a in J]
    if QUEM.get(num) is None:return print(os.path.basename(f),'golpe original')
    # pose de descanso: a do repouso (idle) no começo
    R0={k:V(nl[J[k]].get('rotation',[0,0,0,1])) for k in range(len(J))};t0=V(nl[J[1]].get('translation',[0,0,0]));idl=next(a for a in j['animations'] if a['name']=='idle')
    for c in idl['channels']:
        k=J.index(c['target']['node']);y=le(idl['samplers'][c['sampler']]['output'])[0]
        if c['target']['path']=='rotation':R0[k]=nz(V(y))
        elif c['target']['path']=='translation' and k==1:t0=V(y)
    W0={};PW={}
    for k in range(len(J)):
        P=PA[k];tr=t0 if k==1 else V(nl[J[k]].get('translation',[0,0,0]));W0[k]=R0[k] if P<0 else qmul(W0[P],R0[k]);PW[k]=tr if P<0 else PW[P]+rot(W0[P],tr)
    # direção do antebraço: centro da pele presa a ele
    ib=le(j['skins'][0]['inverseBindMatrices']).reshape(-1,4,4);bind=-ib[:,3,:3];pr=j['meshes'][0]['primitives'][0]['attributes'];X=le(pr['POSITION']);jo=le(pr['JOINTS_0']);we=le(pr['WEIGHTS_0']).astype(float);we=we/we.sum(1,keepdims=True)
    def direc(k):m=(we*(jo==k)).sum(1);s=X[m>.6];return nz(rot(W0[k],V(s.mean(0)-bind[k])))
    G=QUEM[num]();ts=np.unique(np.concatenate([np.linspace(0,1,24),[p,i_,SOLTA]]));N=len(ts)
    def curva(L,fim):  # vetores de rotação ou de posição, com ida e volta suaves
        L=[(0,V(fim))]+[(t,V(v)) for t,v in L]+[(1,V(fim))];return PchipInterpolator([t for t,_ in L],np.stack([v for _,v in L]),axis=0)(ts)
    lado={'bD':4,'aD':5,'bE':6,'aE':7,'pD':8,'pE':10}
    def cv(k,L):  # chaves -> giro (vetor de rotação)
        o=[];ult=None
        for t,v in L:
            if v[0]=='e':q=eul(*v[1:])
            else:
                s=-1 if k in(4,5) else 1;alvo=nz(V(v[:3])*V([s,1,1]));base=nz(PW[k+1]-PW[k]) if k in(4,6) else direc(k);q=entre(base,alvo)
                if len(v)>3:q=qmul(eix(alvo,v[3]),q)
            r=logq(q)
            if ult is not None:  # caminho mais curto entre chaves
                g=np.linalg.norm(r)
                if g>1e-6:r=min((r,r*(1-2*np.pi/g)),key=lambda z:np.linalg.norm(z-ult))
            ult=r;o.append((t,r))
        return curva(o,(0,0,0))
    D={}
    D[1]=curva([(t,logq(eul(*v))) for t,v in G.get('corpo',[])],(0,0,0));D[2]=curva([(t,logq(eul(*v))) for t,v in G.get('cabeca',[])],(0,0,0));D[3]=curva([(t,logq(eul(*v))) for t,v in G.get('boca',[])],(0,0,0))
    for n_,k in lado.items():
        if n_ in G:D[k]=cv(k,G[n_])
    vai=curva(G.get('vai',[]),(0,0,0));out={}
    I=V([0,0,0,1.])
    for a in range(N):
        d={k:expq(D[k][a]) for k in D};c=d[1];w={0:I,1:c}
        w[2]=d[2] if 'cabeca' in G else c;w[3]=qmul(w[2],d[3])
        for s in(4,6):w[s]=qmul(c,d.get(s,I));w[s+1]=qmul(c,d[s+1]) if s+1 in d else w[s]
        for s in(8,10):w[s]=qmul(expq(D[1][a]*.25),d.get(s,I));w[s+1]=qmul(expq(D[1][a]*.10),expq(D[s][a]*.35) if s in d else I)
        for k in(1,2,3,4,5,6,7,8,9,10,11):
            if num in SEM_PERNA and k>7:continue
            P=PA[k];q=qmul(qi(qmul(w.get(P,I),W0[P])),qmul(w[k],W0[k]));out.setdefault(k,[]).append(q)
    nome={x.get('name'):k for k,x in enumerate(nl)}
    if so is not None:so[num]={}
    ti=poe((ts*T).reshape(-1,1));mant=[c for c in an['channels'] if not(c['target']['node'] in J and (J.index(c['target']['node']) in out and c['target']['path']=='rotation' or c['target']['node']==J[1]) or nl[c['target']['node']]['name'] in('flecha','corda'))]
    # os canais mantidos (cauda, asas, patas) terminam no mesmo tempo
    novo=[]
    def canal(no,path,y):
        if so is not None:so[num][nl[no]['name']+'.'+dict(rotation='quaternion',translation='position',scale='scale')[path]]=[round(float(x)*1e4) for x in V(y).reshape(-1)];return
        an['samplers'].append(dict(input=ti,output=poe(V(y)),interpolation='LINEAR'));novo.append(dict(sampler=len(an['samplers'])-1,target=dict(node=no,path=path)))
    for k,L in out.items():
        L=V(L)
        for a in range(1,N):
            if L[a]@L[a-1]<0:L[a]*=-1
        canal(J[k],'rotation',L)
    canal(J[1],'translation',t0+vai)
    if 'flecha' in nome:
        F,C=nome['flecha'],nome['corda'];ex=nl[F]['extras'];d=V(ex['d']);pu=ex['puxa'];fo=ex['folga'];tf,tc=V(nl[F]['translation']),V(nl[C]['translation']);z=ts
        if num==13:  # corda já puxada: solta, treme e volta a puxar outra flecha
            sc=np.interp(z,[0,SOLTA,.40,.48,.72,.92,1],[0,0,fo,fo,fo,0,0]);sc=sc+.022*np.sin((z-.40)*70)*np.exp(-(z-.40)*14)*(z>.40);sf=np.interp(z,[0,.29,SOLTA,.50,.505,1],[0,-.012,0,1.7,0,0]);es=np.interp(z,[0,.49,.50,.76,.95,1],[1,1,.001,.001,1,1])
        else:
            sc=np.interp(z,[0,.14,p,SOLTA,.40,1],[0,0,-pu,-pu*1.05,0,0]);sc=sc+.022*np.sin((z-.40)*70)*np.exp(-(z-.40)*14)*(z>.40);sf=np.where(z<SOLTA+1e-6,sc,np.interp(z,[SOLTA,.50,.505,1],[-pu,1.7,0,0]));es=np.interp(z,[0,.08,.22,.49,.50,1],[.001,.001,1,1,.001,.001])
        canal(C,'translation',tc+sc[:,None]*d);canal(F,'translation',tf+sf[:,None]*d);canal(F,'scale',es[:,None]*np.ones((1,3)))
    if so is not None:return ts*T
    an['channels']=mant+novo;us=sorted({c['sampler'] for c in an['channels']});an['samplers']=[an['samplers'][k] for k in us]
    for c in an['channels']:c['sampler']=us.index(c['sampler'])
    j['buffers'][0]['byteLength']=len(B);Jb=json.dumps(j,separators=(',',':')).encode();Jb+=b' '*(-len(Jb)%4)
    while len(B)%4:B.append(0)
    open(f,'wb').write(struct.pack('<III',0x46546c67,2,28+len(Jb)+len(B))+struct.pack('<II',len(Jb),0x4e4f534a)+Jb+struct.pack('<II',len(B),0x4e4942)+bytes(B));print(os.path.basename(f),'golpe',N)
SEM_PERNA=(26,27,28,29,30,31,37,38,44,45)
if __name__=='__main__':  # python3 golpes.py --js saida.js 001_m.glb ...  (arquivo que o jogo lê) | python3 golpes.py arquivos.glb (grava dentro do modelo)
    a=sys.argv[1:];num=lambda f:int(os.environ.get('NUM') or re.match(r'z?(\d+)',os.path.basename(f)).group(1))
    if a[0]=='--js':
        so={};t=None
        for f in a[2:]:
            if QUEM.get(num(f)):t=faz(f,num(f),so)
        open(a[1],'w').write('// golpes de cada criatura, gerado por ferramentas/golpes.py (valores x 10000)\nwindow.GOLPES='+json.dumps(dict(t=[round(float(x),4) for x in t],prep=PREP,contato=IMP,c=so),separators=(',',':'))+';\n');print(len(so),'golpes',os.path.getsize(a[1])//1000,'KB')
    else:
        for f in a:faz(f,num(f))
