# golpes.py --js saida.js 000_m.glb ... : golpe, dano e derrota próprios de cada criatura, num arquivo que o jogo carrega (número no começo do nome)
# golpes.py --prova clipe entrada.glb saida.glb : grava um dos clipes dentro do modelo, para conferir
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

# --- receber dano (.34 s) ---
def recuo(a=1.,b=1.):return dict(corpo=[(.22,(-17*a,16*b,0)),(.52,(6*a,-4*b,0))],cabeca=[(.22,(-24*a,8*b,0)),(.52,(10*a,0,0))],boca=[(.22,(18,0,0)),(.52,(4,0,0))],vai=[(.22,(0,-.02,-.12*a)),(.52,(0,-.03,-.07*a))],bD=[(.24,E(-24*a,0,-24*a)),(.55,E(6,0,-6))],aD=[(.27,E(-34*a,0,-16*a)),(.58,E(4,0,-4))],bE=[(.24,E(-24*a,0,24*a)),(.55,E(6,0,6))],aE=[(.27,E(-34*a,0,16*a)),(.58,E(4,0,4))],pD=[(.24,E(8*a))],pE=[(.24,E(-13*a))])
def coice(a=.8):  # braços presos ao que seguram
    g=recuo(a);[g.pop(k) for k in('bD','aD','bE','aE')];return g
def bloqueio():return dict(corpo=[(.22,(8,-20,0)),(.55,(4,-12,0))],cabeca=[(.22,(6,0,0))],vai=[(.22,(0,-.05,-.09)),(.55,(0,-.04,-.07))],bE=[(.20,(.02,.05,1)),(.60,(.05,.0,1))],aE=[(.20,(-.30,.30,1)),(.60,(-.28,.24,1))],bD=[(.24,E(14,0,-12))],pD=[(.24,E(14))],pE=[(.24,E(-12))])
def guarda():return dict(corpo=[(.22,(9,0,0)),(.55,(4,0,0))],vai=[(.22,(0,-.05,-.10)),(.55,(0,-.03,-.06))],bD=[(.22,(.30,.45,.85)),(.55,(.35,.35,.85))],aD=[(.22,(-.55,.40,.75)),(.55,(-.45,.35,.8))],bE=[(.22,(.30,.45,.85)),(.55,(.35,.35,.85))],aE=[(.22,(-.55,.40,.75)),(.55,(-.45,.35,.8))])
def nado():return dict(corpo=[(.24,(-8,30,26)),(.58,(4,-10,-8))],boca=[(.22,(24,0,0)),(.55,(2,0,0))],vai=[(.24,(0,.03,-.13)),(.58,(0,0,-.05))],bD=[(.24,E(0,0,-22))],bE=[(.24,E(0,0,22))])
def aperta(a=1.):return dict(corpo=[(.22,(-9*a,8,0)),(.55,(4,-3,0))],cabeca=[(.22,(-14*a,0,0)),(.55,(5,0,0))],boca=[(.22,(14,0,0))],vai=[(.22,(0,0,-.08)),(.55,(0,0,-.04))],esc=[(.20,(1+.14*a,1-.20*a,1+.10*a)),(.50,(1-.06*a,1+.09*a,1-.05*a)),(.75,(1.02,.98,1.02))],chao=1)
# --- derrota (.95 s): termina no chão, sem voltar ---
def costas(b=1.):return dict(corpo=[(.10,(-12,12*b,0)),(.28,(7,5*b,0)),(.46,(-20,12*b,0)),(.70,(-93,18*b,0)),(.80,(-83,18*b,0)),(.90,(-91,18*b,0)),(1,(-90,18*b,0))],cabeca=[(.10,(-16,0,0)),(.28,(14,0,0)),(.55,(16,0,0)),(.72,(-12,0,0)),(.82,(12,8*b,0)),(1,(2,22*b,0))],boca=[(.10,(18,0,0)),(.30,(4,0,0)),(1,(12,0,0))],perna=[(.42,(0,)*3),(.70,(1,)*3),(1,(1,)*3)],
    bD=[(.12,E(-26,0,-26)),(.30,E(8,0,-6)),(.52,(.60,.10,.80)),(.74,(1,.20,.05)),(1,(.95,.12,-.05))],aD=[(.12,E(-36,0,-20)),(.30,E(4,0,0)),(.55,(.30,.35,.85)),(.78,(.85,.55,-.05)),(1,(.80,.60,-.10))],bE=[(.12,E(-26,0,26)),(.30,E(8,0,6)),(.52,(.60,.10,.80)),(.74,(1,-.10,.05)),(1,(.95,-.20,-.05))],aE=[(.12,E(-36,0,20)),(.30,E(4,0,0)),(.55,(.30,.35,.85)),(.78,(.80,-.55,-.05)),(1,(.75,-.65,-.10))],pD=[(.46,E(-10)),(.72,E(-22,0,-10)),(.85,E(-4,0,-12)),(1,E(-6,0,-12))],pE=[(.46,E(12)),(.72,E(-34,0,10)),(.85,E(-14,0,12)),(1,E(-18,0,12))],jE=[(.72,E(10)),(1,E(16))],jD=[(1,E(2))],chao=1)
def preso(g):[g.pop(k,0) for k in('bD','aD','bE','aE')];return g
def frente(b=1.):return dict(corpo=[(.10,(-14,8*b,0)),(.30,(8,-4*b,0)),(.50,(20,-6*b,0)),(.60,(26,-6*b,0)),(.80,(90,-10*b,0)),(.88,(82,-10*b,0)),(1,(87,-10*b,0))],cabeca=[(.10,(-18,0,0)),(.32,(18,0,0)),(.58,(22,0,0)),(.80,(-24,14*b,0)),(1,(-20,44*b,0))],boca=[(.10,(18,0,0)),(1,(8,0,0))],perna=[(.58,(0,)*3),(.80,(1,)*3),(1,(1,)*3)],
    bD=[(.12,E(-24,0,-20)),(.34,E(4,0,-4)),(.58,(.35,-.75,.45)),(.80,(.75,.60,.25)),(1,(.80,.50,.12))],aD=[(.12,E(-32,0,-14)),(.34,E(0,0,0)),(.58,(.10,-.6,.7)),(.80,(-.05,1,.1)),(1,(.05,1,.05))],bE=[(.12,E(-24,0,20)),(.34,E(4,0,4)),(.58,(.35,-.75,.45)),(.80,(.85,.30,.25)),(1,(.90,.15,.12))],aE=[(.12,E(-32,0,14)),(.34,E(0,0,0)),(.58,(.10,-.6,.7)),(.80,(.35,.9,.1)),(1,(.45,.85,.05))],pD=[(.30,E(-8)),(.52,E(-12)),(.60,E(-6)),(.82,E(0,0,-8)),(1,E(0,0,-8))],jD=[(.30,E(22)),(.52,E(82)),(.60,E(84)),(.82,E(4,0,-8)),(1,E(4,0,-8))],pE=[(.30,E(-14)),(.52,E(-20)),(.60,E(-14)),(.82,E(6,0,9)),(1,E(6,0,9))],jE=[(.30,E(26)),(.52,E(80)),(.60,E(82)),(.82,E(20,0,9)),(1,E(20,0,9))],chao=1)
def lado(b=1.):return dict(corpo=[(.10,(-12,10*b,0)),(.28,(8,0,0)),(.46,(4,-6*b,14*b)),(.70,(0,-14*b,-88*b)),(.80,(0,-14*b,-78*b)),(.90,(0,-14*b,-88*b)),(1,(0,-14*b,-86*b))],cabeca=[(.10,(-18,0,0)),(.30,(14,0,0)),(.72,(-8,0,14*b)),(.82,(6,0,-8*b)),(1,(8,0,-4*b))],boca=[(.10,(22,0,0)),(.35,(4,0,0)),(1,(14,0,0))],perna=[(.42,(0,)*3),(.70,(1,)*3),(1,(1,)*3)],bD=[(.12,E(-24,0,-20)),(.55,(.5,.0,.8)),(1,(.25,-.35,.9))],aD=[(.12,E(-30)),(1,(.0,-.4,.9))],bE=[(.12,E(-24,0,20)),(.55,(.5,.0,.8)),(1,(.10,-.6,.7))],aE=[(.12,E(-30)),(1,(.0,-.7,.7))],pD=[(.72,E(-14)),(1,E(-10))],pE=[(.72,E(16)),(1,E(12))],chao=1)
def vira(b=1.):return dict(corpo=[(.12,(-14,6*b,0)),(.32,(-8,0,34*b)),(.62,(-8,0,160*b)),(.74,(-4,0,190*b)),(.86,(-6,0,172*b)),(1,(-5,0,178*b))],cabeca=[(.12,(-16,0,0)),(.34,(8,0,0)),(1,(-6,0,0))],boca=[(.12,(22,0,0)),(1,(20,0,0))],vai=[(.12,(0,.0,-.08)),(.40,(0,.07,-.10)),(.62,(0,.02,-.10)),(1,(0,0,-.10))],perna=[(.12,(.2,)*3),(.30,(1,)*3),(1,(1,)*3)],bD=[(.40,E(0,0,-26)),(.70,E(0,0,20)),(.84,E(0,0,-8)),(1,E(0,0,16))],bE=[(.40,E(0,0,26)),(.70,E(0,0,-20)),(.84,E(0,0,8)),(1,E(0,0,-16))],aD=[(1,E(0,0,30))],aE=[(1,E(0,0,-30))],pD=[(.45,E(0,0,-20)),(.74,E(0,0,18)),(1,E(0,0,10))],pE=[(.45,E(0,0,20)),(.74,E(0,0,-18)),(1,E(0,0,-10))],chao=1)
def derrete():return dict(corpo=[(.12,(-14,10,0)),(.32,(6,-6,0)),(.70,(12,-10,0)),(1,(14,-12,0))],cabeca=[(.12,(-20,0,0)),(.35,(12,0,0)),(1,(26,-10,8))],boca=[(1,(10,0,0))],esc=[(.12,(1.10,.88,1.10)),(.30,(.92,1.12,.92)),(.62,(1.18,.52,1.18)),(.82,(1.34,.24,1.34)),(1,(1.38,.20,1.38))],some=[(.22,(1,)*3),(.34,(1.12,)*3),(.42,(.05,)*3),(1,(.02,)*3)],chao=1)
Z=lambda f,*a:(lambda:f(*a))
DANO={**{k:recuo for k in(10,11,12,15,16,19,20,21,22,23,24,25,34,39,40,47,48)},13:coice,14:recuo,17:bloqueio,18:bloqueio,**{k:Z(aperta,.8) for k in(26,27,45,46)},35:aperta,36:aperta,44:aperta,28:nado,29:nado,30:guarda,31:guarda,32:Z(coice,1.),33:coice,37:guarda,38:guarda,41:Z(recuo,.6,.6),42:Z(recuo,.5,.6),43:Z(recuo,.5,.6)}
QUEDA={**{k:costas for k in(11,12,14,16,19,21,40,46,47)},32:costas,34:Z(costas,-1.),13:lambda:preso(costas()),**{k:frente for k in(10,15,18,20,25,39)},17:Z(frente,-1.),22:Z(frente,-1.),48:Z(frente,-1.),33:lambda:preso(costas(-1.)),23:lado,24:Z(lado,-1.),37:lado,38:Z(lado,-1.),28:vira,29:Z(vira,-1.),30:vira,31:Z(vira,-1.),35:Z(vira,-1.),36:vira,44:vira,26:derrete,27:derrete,45:derrete,41:Z(costas,-1.),42:frente,43:frente}
# --- andar (ciclo de .6 s; o jogo acelera conforme a velocidade): cada valor é função da fase, de 0 a 1 ---
S_=lambda t,d=0.:np.sin(2*np.pi*(t+d));C_=lambda t,d=0.:np.cos(2*np.pi*(t+d))
# passada com o pé preso: no apoio (fração d do ciclo) a perna recua em ritmo constante, como o corpo avança; depois volta rápido pelo ar. t=.25 é o toque no chão
def _pg(t,d):
    q=(t-.25)%1.
    if q<d:return 1-2*q/d,0.
    u=(q-d)/(1-d);m=-1.3*(1-d)/d;u2,u3=u*u,u**3;return -(2*u3-3*u2+1)+(u3-2*u2+u)*m+(3*u2-2*u3)+(u3-u2)*m,np.sin(np.pi*u**.8)
def pernas(A,B,base=0.,ab=3.,d=.5):  # coxa vai e volta; o joelho só dobra quando a perna está no ar
    def cx(f):return lambda t:E(base-A*_pg(t+f,d)[0],0,ab*(-1 if f==0 else 1))
    def jo(f):return lambda t:(lambda k,u:E(base-A*k+7+B*u,0,ab*(-1 if f==0 else 1)))(*_pg(t+f,d))
    return dict(pD=cx(0),jD=jo(0),pE=cx(.5),jE=jo(.5),ritmo='pe',fases={9:(0,d),11:(.5,d)},amp=(A,B,d))
def corrida(A=34,B=62,inc=15,armas=0,rol=3.,vira=9.,salto=.075,d=.25):
    g=dict(corpo=lambda t:(inc+2.5*C_(2*t),vira*S_(t),rol*C_(t)),cabeca=lambda t:(inc*.25+2*C_(2*t,.1),0,0),vai=lambda t:(0,salto*max(0,C_(2*(t-.25-d/2),.5)),0),chao=1,**pernas(A,B,2,3.,d))
    if armas==1:g.update(bD=lambda t:E(50+7*S_(t),0,-18),aD=lambda t:E(66+8*S_(t),0,-12),bE=lambda t:E(50-7*S_(t),0,18),aE=lambda t:E(66-8*S_(t),0,12))  # lâminas para trás
    elif armas==0:g.update(bD=lambda t:E(30*S_(t),0,-4),aD=lambda t:E(30*S_(t)-24,0,0),bE=lambda t:E(-30*S_(t),0,4),aE=lambda t:E(-30*S_(t)-24,0,0))
    elif armas==2:g.update(bD=lambda t:E(-6+5*S_(t),0,-4),aD=lambda t:E(-3+4*S_(t),0,0),bE=lambda t:E(-26*S_(t),0,5),aE=lambda t:E(-26*S_(t)-12,0,0))  # lança firme na direita
    elif armas==3:g.update(bD=lambda t:E(8*S_(t),0,0),aD=lambda t:E(10*S_(t),0,0),bE=lambda t:E(-8*S_(t),0,0),aE=lambda t:E(-10*S_(t),0,0))
    return g
def pesado(A=21,B=36,rol=7.,inc=5.,br=13.,preso_=0,d=.58,salto=0.):
    g=dict(corpo=lambda t:(inc+3.5*max(0,C_(2*t,.02)),7*S_(t),rol*C_(t)),cabeca=lambda t:(3+3*C_(2*t,-.08),0,rol*.3*C_(t)),vai=lambda t:(.012*C_(t),salto*max(0,C_(2*(t-.25-d/2),.5)),0),chao=1,**pernas(A,B,0,5.,d))
    if not preso_:g.update(bD=lambda t:E(br*S_(t),0,-3),aD=lambda t:E(br*S_(t,-.04)*1.15-3,0,0),bE=lambda t:E(-br*S_(t),0,3),aE=lambda t:E(-br*S_(t,-.04)*1.15-3,0,0))
    return g
def cajado(lado_='D',A=20,B=34,d=.58,inc=8.):  # apoia o cajado a cada dois passos
    o={'D':'E','E':'D'}[lado_];k=1 if lado_=='D' else -1;g=dict(corpo=lambda t:(inc+2.5*C_(2*t),k*5*S_(t),3.5*C_(t)),cabeca=lambda t:(3+2*C_(2*t,-.1),0,0),vai=lambda t:(0,(.06 if d<.5 else 0)*max(0,C_(2*(t-.25-d/2),.5)),0),chao=1,**pernas(A,B,0,3.,d))
    g['b'+lado_]=lambda t:E(-9-11*S_(t,.5),0,0);g['a'+lado_]=lambda t:E(-2-3*S_(t,.5),0,0);g['b'+o]=lambda t:E(-4+6*S_(t),0,0);g['a'+o]=lambda t:E(-4+8*S_(t,-.05),0,0);return g
def voo(inc=17.,alto=.10,bra=1):
    g=dict(corpo=lambda t:(inc+4*S_(t),3*S_(t,.25),4*C_(t)),cabeca=lambda t:(4+2*S_(t),0,0),vai=lambda t:(0,alto+.035*S_(t),0),chao=1)
    if bra:g.update(pD=lambda t:E(30+7*S_(t),0,-4),jD=lambda t:E(52+10*S_(t,-.1),0,-4),pE=lambda t:E(22-7*S_(t),0,4),jE=lambda t:E(46-10*S_(t,-.1),0,4))
    return g
def quatro(A,B,d,fr,corpo,cab,salto=0.):  # quatro patas; fr = fase de cada uma: frente direita, frente esquerda, trás direita, trás esquerda
    def f(p,A):return lambda t:E(-A*_pg(t+p,d)[0])
    def j(p,A,B):return lambda t:(lambda k,u:E(-A*k+B*u))(*_pg(t+p,d))
    return dict(corpo=corpo,cabeca=cab,vai=salto if callable(salto) else (lambda t:(0,salto,0)),chao=1,ritmo='pe',fases={5:(fr[0],d),7:(fr[1],d),9:(fr[2],d),11:(fr[3],d)},amp=(A,B,d),bD=f(fr[0],A),aD=j(fr[0],A,B),bE=f(fr[1],A),aE=j(fr[1],A,B),pD=f(fr[2],A),jD=j(fr[2],A,-B*.62),pE=f(fr[3],A),jE=j(fr[3],A,-B*.62))
def galope(A=40):return quatro(A,64,.24,(0,-.10,.46,.36),lambda t:(7*C_(t,.02),0,1.5*S_(t)),lambda t:(-5*C_(t,.06)+2,0,0),lambda t:(0,.075*max(0,C_(t,-.62)),0))
def passo4(A=24):return quatro(A,40,.64,(.25,.75,0,.5),lambda t:(1.2*C_(2*t),3*S_(t),2.5*C_(t)),lambda t:(2+2.5*C_(2*t,-.1),-2*S_(t),0))
def rasteja(A=34,d=.46):  # lagarto: diagonal, corpo em S
    g=quatro(A,38,d,(0,.5,.5,0),lambda t:(1.5*C_(2*t),11*S_(t,.2),2.5*C_(t)),lambda t:(0,-7*S_(t,.2),0));g['jD'],g['jE']=[(lambda p:lambda t:(lambda k,u:E(-A*k+34*u))(*_pg(t+p,d)))(p) for p in(.5,0)];return g
# quem pula ou rasteja sem pernas anda por impulsos: parado no chão, avança só no salto. x = quanto já andou em cada momento do ciclo
def impulso(g,x,passo):v=g['vai'] if 'vai' in g else (lambda t:(0,0,0));c=PchipInterpolator(*zip(*x));g['vai']=lambda t:(v(t)[0],v(t)[1],v(t)[2]+passo*(float(c(t))-t));g['ritmo']=passo;return g
def _pts(*L):t,v=zip(*L);c=PchipInterpolator(t,V(v),axis=0);return lambda x:tuple(c(x%1 if x<1 else 0))
def pulo(alto=.17):  # agacha, salta esticado, cai amassado
    e=lambda c:lambda t:E(*c(t));z3=lambda *L:_pts(*[(t,(v,0,0)) for t,v in L]);return dict(corpo=_pts((0,(6,0,0)),(.16,(-4,0,0)),(.34,(-17,0,0)),(.55,(-2,0,0)),(.74,(13,0,0)),(.86,(9,0,0)),(1,(6,0,0))),cabeca=_pts((0,(5,0,0)),(.34,(-10,0,0)),(.74,(5,0,0)),(1,(5,0,0))),vai=_pts((0,(0,0,0)),(.18,(0,0,0)),(.34,(0,alto*.72,.0)),(.50,(0,alto,.0)),(.66,(0,alto*.62,.0)),(.80,(0,0,0)),(1,(0,0,0))),esc=_pts((0,(1.05,.92,1.03)),(.18,(1.02,.96,1.)),(.36,(.96,1.03,1.05)),(.62,(.98,1.02,1.02)),(.84,(1.09,.85,1.06)),(1,(1.05,.92,1.03))),chao=1,
        pD=e(z3((0,-6),(.18,4),(.36,46),(.60,30),(.80,-10),(1,-6))),pE=e(z3((0,-6),(.18,4),(.36,46),(.60,30),(.80,-10),(1,-6))),bD=e(z3((0,4),(.18,10),(.40,-34),(.68,-40),(.82,2),(1,4))),bE=e(z3((0,4),(.18,10),(.40,-34),(.68,-40),(.82,2),(1,4))))
def nada():return dict(corpo=lambda t:(2*S_(2*t),13*S_(t),9*C_(t)),vai=lambda t:(.03*S_(t,.25),.03*S_(t),0),bD=lambda t:E(0,10*S_(t),-14*S_(t,.1)),bE=lambda t:E(0,-10*S_(t),14*S_(t,.1)))
def ladeia():return dict(corpo=lambda t:(2.5*C_(2*t),9*S_(t),5*S_(2*t)),vai=lambda t:(.03*S_(t),.018*abs(S_(2*t)),0),bD=lambda t:E(-8+9*S_(2*t),0,-6),aD=lambda t:E(-10+13*S_(2*t,-.08),0,0),bE=lambda t:E(-8-9*S_(2*t),0,6),aE=lambda t:E(-10-13*S_(2*t,-.08),0,0))
def balanca():return dict(corpo=lambda t:(4+4*S_(2*t),4*S_(t),4*C_(t)),cabeca=lambda t:(2-4*S_(2*t),5*S_(t),0),vai=lambda t:(.02*C_(t),0,.03*S_(2*t)),bD=lambda t:E(-10+8*S_(2*t),0,0),aD=lambda t:E(-12+12*S_(2*t,-.06),0,0),bE=lambda t:E(-10+8*S_(2*t,.12),0,0),aE=lambda t:E(-12+12*S_(2*t,.06),0,0))
def lagarta():return dict(corpo=lambda t:(6*S_(t,.1),3*S_(t),0),cabeca=lambda t:(8*S_(t,-.1),4*S_(t),0),esc=lambda t:(1-.04*S_(t),1+.09*S_(t),1-.13*S_(t)),vai=lambda t:(0,0,-.05*C_(t)),chao=1)
def desliza():return dict(corpo=lambda t:(13+3*S_(2*t),7*S_(t),6*C_(t)),cabeca=lambda t:(3,0,4*C_(t,-.1)),esc=lambda t:(1-.03*S_(2*t),1+.045*S_(2*t),1-.02*S_(2*t)),chao=1,bD=lambda t:E(16+10*S_(t),0,-8),bE=lambda t:E(16-10*S_(t),0,8))
def quica():return dict(corpo=lambda t:(5+3*C_(2*t),7*S_(t),10*C_(t)),cabeca=lambda t:(3,5*S_(t),5*C_(t)),vai=lambda t:(0,.05*abs(S_(t)),0),esc=lambda t:(1+.05*C_(2*t),1-.08*C_(2*t),1+.05*C_(2*t)),chao=1,bD=lambda t:E(10*S_(t),0,-10-10*C_(2*t)),bE=lambda t:E(-10*S_(t),0,10+10*C_(2*t)),**pernas(26,20,0,0))
PULA=((0,0),(.20,.02),(.80,.98),(1,1));LAG=((0,0),(.30,.05),(.75,.95),(1,1));DOIS=((0,0),(.14,.06),(.36,.44),(.5,.5),(.64,.56),(.86,.94),(1,1))
Q4=(0,2,5,6,7,8,9)
ANDAR={**{k:passo4 for k in Q4},1:Z(passo4,22),3:Z(passo4,22),4:Z(passo4,24),10:Z(corrida,22,40,6,1,3,5,0,.58),11:Z(corrida,22,40,8,1,3,5,0,.58),15:Z(corrida,22,38,6,1,3,5,0,.58),16:Z(corrida,22,40,6,1,3,5,0,.58),12:Z(corrida,20,36,4,3,5,6,0,.58),13:voo,14:Z(corrida,22,40,5,3,3,6,0,.58),17:Z(pesado,20,34,8.,5.,8.),18:Z(pesado,18,30,6.,5.,7.),19:Z(cajado,'E'),20:cajado,21:cajado,22:cajado,23:Z(rasteja,28,.56),24:Z(corrida,24,40,10,3,4,7,0,.56),25:Z(pesado,22,36,6.,8.,10.),26:Z(lambda:impulso(desliza(),DOIS,.55)),27:Z(lambda:impulso(desliza(),DOIS,.55)),28:nada,29:nada,30:Z(lambda:impulso(ladeia(),DOIS,.60)),31:Z(lambda:impulso(ladeia(),DOIS,.60)),32:Z(corrida,20,36,3,3,6,6,0,.58),33:Z(pesado,18,30,6.,6.,0.,1),34:Z(pesado,19,32,9.,4.,6.),35:Z(lambda:impulso(pulo(.12),PULA,.70)),36:Z(lambda:impulso(pulo(.10),PULA,.70)),37:Z(lambda:impulso(balanca(),DOIS,.60)),38:Z(lambda:impulso(balanca(),DOIS,.60)),39:Z(corrida,22,38,6,3,3,5,0,.58),40:Z(corrida,22,38,6,3,3,5,0,.58),41:Z(pesado,18,28,10.,4.,18.),42:Z(pesado,18,30,6.,5.,17.),43:Z(pesado,16,27,7.,4.,15.),44:Z(lambda:impulso(lagarta(),LAG,.45)),45:Z(voo,13.,.07,0),46:Z(lambda:impulso(quica(),DOIS,.55)),47:Z(corrida,20,36,9,2,5,6,0,.58),48:Z(corrida,20,36,9,2,5,6,0,.58)}
CORRER={**{k:galope for k in Q4},1:Z(galope,38),3:Z(galope,38),4:Z(galope,42),10:Z(corrida,40,70,17,1),11:Z(corrida,42,72,20,1),15:Z(corrida,39,66,16,1),16:Z(corrida,42,72,16,1),12:Z(corrida,37,62,11,3,6),14:Z(corrida,40,68,14,3),17:Z(pesado,38,58,8.,9.,14.,0,.25,.085),18:Z(pesado,36,46,7.,8.,12.,0,.25,.080),19:Z(cajado,'E',36,52,.26,13.),20:Z(cajado,'D',36,52,.26,13.),21:Z(cajado,'D',36,52,.26,13.),22:Z(cajado,'D',36,52,.26,13.),23:Z(rasteja,42,.28),24:Z(corrida,42,66,20,3,4,7),25:Z(pesado,38,58,6.,12.,16.,0,.25,.085),26:Z(lambda:impulso(desliza(),DOIS,.95)),27:Z(lambda:impulso(desliza(),DOIS,.95)),30:Z(lambda:impulso(ladeia(),DOIS,1.0)),31:Z(lambda:impulso(ladeia(),DOIS,1.0)),32:Z(corrida,34,58,7,3,8,6),33:Z(pesado,36,46,6.,9.,0.,1,.25,.080),34:Z(pesado,36,48,8.,8.,10.,0,.25,.080),35:Z(lambda:impulso(pulo(.26),PULA,1.50)),36:Z(lambda:impulso(pulo(.24),PULA,1.50)),37:Z(lambda:impulso(balanca(),DOIS,1.0)),38:Z(lambda:impulso(balanca(),DOIS,1.0)),39:Z(corrida,40,68,14,3),40:Z(corrida,40,68,15,3),41:Z(pesado,36,44,9.,8.,24.,0,.25,.080),42:Z(pesado,36,46,6.,9.,22.,0,.25,.080),43:Z(pesado,34,42,7.,8.,20.,0,.26,.075),44:Z(lambda:impulso(lagarta(),LAG,.75)),46:Z(lambda:impulso(quica(),PULA,.95)),47:Z(corrida,37,62,20,2,6,8),48:Z(corrida,36,60,19,2,7,8)}
TB=np.unique(np.concatenate([np.linspace(0,1,24),[p,i_,SOLTA]]));CLIPES=dict(attack=(QUEM,T,TB),hit=(DANO,.34,np.linspace(0,1,13)),defeat=(QUEDA,.95,np.linspace(0,1,27)),walk=(ANDAR,.6,np.linspace(0,1,21)),run=(CORRER,.6,np.linspace(0,1,25)))
NC=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16);CT={5121:np.uint8,5123:np.uint16,5125:np.uint32,5126:np.float32}
SEM_PERNA=(26,27,28,29,30,31,37,38,44,45)
class Bicho:
    def __init__(s,f):
        b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];s.j=j=json.loads(b[20:20+n]);s.B=B=bytearray(b[28+n:]);nl=s.nl=j['nodes'];J=s.J=j['skins'][0]['joints'];le=s.le;pai={c:k for k,x in enumerate(nl) for c in x.get('children',[])};PA=s.PA=[J.index(pai[a]) if pai.get(a) in J else -1 for a in J];s.NJ=len(J)
        s.R0=R0={k:V(nl[J[k]].get('rotation',[0,0,0,1])) for k in range(len(J))};s.TR={k:V(nl[J[k]].get('translation',[0,0,0])) for k in range(len(J))}
        for c in next(a for a in j['animations'] if a['name']=='idle')['channels']:
            k=J.index(c['target']['node']);y=le(next(a for a in j['animations'] if a['name']=='idle')['samplers'][c['sampler']]['output'])[0]
            if c['target']['path']=='rotation':R0[k]=nz(V(y))
            elif c['target']['path']=='translation':s.TR[k]=V(y)
        s.t0=s.TR[1];s.W0={};s.PW={}
        for k in range(len(J)):P=PA[k];s.W0[k]=R0[k] if P<0 else qmul(s.W0[P],R0[k]);s.PW[k]=s.TR[k] if P<0 else s.PW[P]+rot(s.W0[P],s.TR[k])
        ib=le(j['skins'][0]['inverseBindMatrices']).reshape(-1,4,4);s.bind=-ib[:,3,:3];pr=j['meshes'][0]['primitives'][0]['attributes'];s.X=le(pr['POSITION']).astype(float);s.jo=le(pr['JOINTS_0']);we=le(pr['WEIGHTS_0']).astype(float);s.we=we/we.sum(1,keepdims=True);m=np.zeros((len(s.X),len(J)));[np.add.at(m,(np.arange(len(s.X)),s.jo[:,c]),s.we[:,c]) for c in range(4)];q=np.linspace(0,len(s.X)-1,min(len(s.X),3500)).astype(int);s.Xs,s.Ws=s.X[q],m[q];s.M=m;s.nome={x.get('name'):k for k,x in enumerate(nl)}
    def le(s,i):
        a=s.j['accessors'][i];v=s.j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);c=NC[a['type']];t=CT[a['componentType']];w=t().nbytes*c;st=v.get('byteStride') or w;b=bytes(s.B[o:o+st*(a['count']-1)+w])
        return np.frombuffer(b,t).reshape(-1,c) if st==w else np.stack([np.frombuffer(b,t,offset=k*st,count=c) for k in range(a['count'])])
    def direc(s,k):S=s.X[s.M[:,k]>.6];return nz(rot(s.W0[k],V(S.mean(0)-s.bind[k])))
def mat(q):x,y,z,w=q;return V([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
I=V([0,0,0,1.])
def gera(b,num,clipe):  # -> {nome.faixa: valores}
    QM,T_,ts=CLIPES[clipe];G=QM[num]();N=len(ts);cai=clipe=='defeat';J,PA,W0,PW,nl=b.J,b.PA,b.W0,b.PW,b.nl;sai={}
    def curva(L,fim):
        if callable(L):return np.stack([V(L(t)) for t in ts])
        L=[(0,V(fim))]+[(t,V(v)) for t,v in L]+([] if L and L[-1][0]>=1 else [(1,V(L[-1][1] if cai and L else fim))]);return PchipInterpolator([t for t,_ in L],np.stack([v for _,v in L]),axis=0)(ts)
    os_={'bD':4,'aD':5,'bE':6,'aE':7,'pD':8,'jD':9,'pE':10,'jE':11}
    def cv(k,L):
        o=[];ult=None;ciclo=callable(L);L=[(t,L(t)) for t in ts] if ciclo else L
        for t,v in L:
            if v[0]=='e':q=eul(*v[1:])
            else:s=-1 if k in(4,5) else 1;q=entre(nz(PW[k+1]-PW[k]) if k in(4,6) else b.direc(k),nz(V(v[:3])*V([s,1,1])))
            r=logq(q)
            if ult is not None:
                g=np.linalg.norm(r)
                if g>1e-6:r=min((r,r*(1-2*np.pi/g)),key=lambda z:np.linalg.norm(z-ult))
            ult=r;o.append((t,r))
        return np.stack([v for _,v in o]) if ciclo else curva(o,(0,0,0))
    # o corpo usa graus direto (giros grandes, como virar de costas), o resto usa vetor de rotação
    corpo=curva(G.get('corpo',[]),(0,0,0));gr=lambda n:cv(2,(lambda t:E(*G[n](t))) if callable(G.get(n)) else [(t,E(*v)) for t,v in G.get(n,[])]);D={2:gr('cabeca'),3:gr('boca')};D.update({k:cv(k,G[n]) for n,k in os_.items() if n in G})
    if num==28:D.update({k:D[k]*.25 for k in(4,5,6,7) if k in D})  # nadadeiras presas perto do olho: movimento pequeno para não puxar a pele
    vai=curva(G.get('vai',[]),(0,0,0));esc=curva(G['esc'],(1,1,1)) if 'esc' in G else np.ones((N,3));pf=curva(G['perna'],(0,0,0))[:,0] if 'perna' in G else None;soma=lambda k,a:expq(D[k][a]) if k in D else I;Wt=[]
    for a in range(N):
        c=eul(*corpo[a]);w={0:I,1:c};w[2]=(qmul(c,soma(2,a)) if cai else soma(2,a)) if 'cabeca' in G else c;w[3]=qmul(w[2],soma(3,a))
        for s in(4,6):w[s]=qmul(c,soma(s,a));w[s+1]=qmul(c,soma(s+1,a)) if s+1 in D else w[s]
        for s in(8,10):
            f=pf[a] if pf is not None else .25;cf=eul(*(corpo[a]*f)) if f<1 else c;c2=eul(*(corpo[a]*(f if pf is not None else .10)))
            w[s]=qmul(cf,soma(s,a));w[s+1]=qmul(c2,soma(s+1,a) if s+1 in D else expq(D[s][a]*.35) if s in D else I)
            if num in SEM_PERNA:w[s]=w[s+1]=c if not cai else qmul(c,soma(s,a))
        Wt.append({k:qmul(w[k],W0[k]) for k in range(1,12)})
    def mundo(a,dy=0.,loc=None):  # rotação e posição de cada osso no mundo
        R,Pp={0:W0[0]},{0:PW[0]};S={0:np.eye(3)}
        for k in range(1,b.NJ):
            P=PA[k];tr=b.t0+vai[a]+V([0,dy,0]) if k==1 else b.TR[k];R[k]=Wt[a][k] if k<12 else qmul(R[P],b.R0[k]);Pp[k]=Pp[P]+S[P]@tr;S[k]=S[P]@mat(qmul(qi(R[P]),R[k]))@(np.diag(esc[a]) if k==1 else np.eye(3))
        return R,Pp,S
    def baixo(a,dy=0.):R,Pp,S=mundo(a,dy);y=sum(b.Ws[:,k]*((b.Xs-b.bind[k])@S[k][1]+Pp[k][1]) for k in range(b.NJ) if b.Ws[:,k].any());return np.percentile(y,.6)
    if G.get('fases'):  # o pé tem lugar marcado no chão; o corpo segue uma curva suave e a perna dobra o que for preciso
        A_,B_,du=G['amp'];alt=max(vai[:,1].max(),0);vai[:,1]=0;PN={};SO={};ang_=lambda y,z:np.arctan2(-z,-y)
        for k in G['fases']:
            m=b.M[:,k]>.55
            if m.sum()<8:m=b.M[:,k]>.25
            if m.sum()<8:continue
            X=np.stack([rot(W0[k],x)+PW[k] for x in (b.X[m]-b.bind[k])[::max(1,m.sum()//900)]]);F_=X[X[:,1]<=np.percentile(X[:,1],14)].mean(0);F_[1]=np.percentile(X[:,1],2);H_,K_=PW[k-1],PW[k];a1,b1=np.hypot(*(K_-H_)[1:]),np.hypot(*(F_-K_)[1:]);PN[k]=(H_,K_,F_,a1,b1);SO[k]=X[X[:,1]<=np.percentile(X[:,1],45)]-K_
        ell=np.mean([a1+b1 for _,_,_,a1,b1 in PN.values()]);An=ell*np.sin(np.radians(A_))*.82;corre=du<.4;quad=len(PN)>2
        # quanto o corpo precisa baixar para as patas alcançarem o começo e o fim do apoio
        ba=.0
        for H_,K_,F_,a1,b1 in PN.values():ba=max(ba,(H_[1]-F_[1])-np.sqrt(max(((a1+b1)*.985)**2-(An+abs(F_[2]-H_[2])*.4)**2,(.45*ell)**2)))
        meio=[(.25-fa+du/2) for fa,_ in G['fases'].values()]
        for a in range(N):
            t=ts[a]
            if quad and corre:y=alt*.62*C_(t-np.mean([.25+.05+du/2,.25-.41+du/2])-.5)
            elif quad:y=-.006*C_(4*(t-meio[0]))
            else:y=(-alt*.55 if corre else .010)*C_(2*(t-meio[0]))
            vai[a][1]=-ba*(1. if corre else .9)-(.012 if corre else .004)+y
        def _ik(H2,T2,a1,b1,sg):
            dy,dz=T2[0]-H2[0],T2[1]-H2[1];D=np.clip(np.hypot(dy,dz),.02,(a1+b1)*.998);k_=ang_(dy,dz);c1=np.arccos(np.clip((a1*a1+D*D-b1*b1)/(2*a1*D),-1,1));c2=np.arccos(np.clip((b1*b1+D*D-a1*a1)/(2*b1*D),-1,1));return k_-sg*c1,k_+sg*c2
        for k,(H_,K_,F_,a1,b1) in PN.items():
            fa=G['fases'][k][0];sg=(1 if k in(9,11) and not quad else 1 if k in(5,7) else -1);r1_,r2_=ang_(*(K_-H_)[1:]),ang_(*(F_-K_)[1:])
            for a in range(N):
                kz,up=_pg(ts[a]+fa,du);R,Pp,Sx=mundo(a);q_=(ts[a]+fa-.25)%1;x_=q_/du if q_<du else 2;ro=(.55 if corre else .30)*(max(0,(x_-.62)/.38)**1.5 if x_<=1 else max(0,1-(q_-du)/(1-du)*1.6))
                T2=(F_[1]+up*ell*(B_/62)*(.50 if corre else .42)+.25*ell*np.sin(ro)*.35,F_[2]+An*kz);t1,t2=_ik(Pp[k-1][1:],T2,a1,b1,sg)
                for _ in range(3):  # a sola gira com a canela: levanta o tornozelo para ela não entrar no chão
                    g_=t2-r2_+ro*.5;Y_=SO[k][:,1]*np.cos(g_)-SO[k][:,2]*np.sin(g_);f_=(F_-K_);fy=f_[1]*np.cos(g_)-f_[2]*np.sin(g_);t1,t2=_ik(Pp[k-1][1:],(T2[0]+(fy-Y_.min())-(f_[1]-SO[k][:,1].min()),T2[1]),a1,b1,sg)
                Wt[a][k-1]=qmul(eix((1,0,0),np.degrees(t1-r1_)),W0[k-1]);Wt[a][k]=qmul(eix((1,0,0),np.degrees(t2-r2_+ro*.5)),W0[k])
        G['_passo']=2*An/du*1.13  # a sola rola no apoio e rende um pouco mais (medido no jogo)
    elif G.get('chao'):
        y0=baixo(0)
        for a in range(N):alvo=y0*(1-min(1,ts[a]/.6)) if cai else y0;pulo=vai[a][1];vai[a][1]=0;vai[a][1]=alvo-baixo(a)+max(pulo,0)
    q={k:V([qmul(qi(Wt[a][PA[k]] if PA[k]>0 else W0[0]),Wt[a][k]) for a in range(N)]) for k in range(1,12)}
    if num in SEM_PERNA and not cai:[q.pop(k) for k in(8,9,10,11)]
    for k,L in q.items():
        for a in range(1,N):
            if L[a]@L[a-1]<0:L[a]*=-1
        sai[nl[J[k]]['name']+'.quaternion']=L
    sai[nl[J[1]]['name']+'.position']=b.t0+vai
    if 'esc' in G:sai[nl[J[1]]['name']+'.scale']=esc
    if 'some' in G:
        for n in b.nome:
            if n and re.match(r'asa\da$',n):sai[n+'.scale']=curva(G['some'],(1,1,1))
    z=ts
    if clipe=='attack' and 'flecha' in b.nome:
        F,C=b.nome['flecha'],b.nome['corda'];ex=nl[F]['extras'];d=V(ex['d']);pu=ex['puxa'];fo=ex['folga'];tf,tc=V(nl[F]['translation']),V(nl[C]['translation'])
        if num==13:sc=np.interp(z,[0,SOLTA,.40,.48,.72,.92,1],[0,0,fo,fo,fo,0,0]);sc=sc+.022*np.sin((z-.40)*70)*np.exp(-(z-.40)*14)*(z>.40);sf=np.interp(z,[0,.29,SOLTA,.50,.505,1],[0,-.012,0,1.7,0,0]);es=np.interp(z,[0,.49,.50,.76,.95,1],[1,1,.001,.001,1,1])
        else:sc=np.interp(z,[0,.14,p,SOLTA,.40,1],[0,0,-pu,-pu*1.05,0,0]);sc=sc+.022*np.sin((z-.40)*70)*np.exp(-(z-.40)*14)*(z>.40);sf=np.where(z<SOLTA+1e-6,sc,np.interp(z,[SOLTA,.50,.505,1],[-pu,1.7,0,0]));es=np.interp(z,[0,.08,.22,.49,.50,1],[.001,.001,1,1,.001,.001])
        sai['corda.position']=tc+sc[:,None]*d;sai['flecha.position']=tf+sf[:,None]*d;sai['flecha.scale']=es[:,None]*np.ones((1,3))
    if 'lingua' in b.nome:  # língua: recolhe no preparo, estica no contato
        L=b.nome['lingua'];ex=nl[L]['extras'];d=V(ex['d']);t0=V(nl[L]['translation']);C=dict(attack=[(0,0),(p,-.13),(i_,ex['l']),(.52,ex['l']*.92),(.72,-.04),(.85,.02),(1,0)],hit=[(0,0),(.25,-.10),(.6,.03),(1,0)],defeat=[(0,0),(.15,-.10),(.6,.05),(1,.10)],walk=[(0,0),(.35,-.05),(.8,.05),(1,0)]).get(clipe,[(0,0),(.35,-.05),(.8,.05),(1,0)]);k=PchipInterpolator(*zip(*C))(z);sai['lingua.position']=t0+k[:,None]*d
        if clipe=='attack':g=PchipInterpolator(*zip((0,0),(p,-16),(i_,10),(.6,6),(1,0)))(z);sai['lingua.position']+=np.stack([0*g,.0*g,0*g],1)
    if clipe in('walk','run'):
        R_=G.get('ritmo')
        if R_=='pe':
            sai['_p']=V([G['_passo']])
        else:sai['_p']=V([R_ if R_ else 1.1 if clipe=='walk' else 2.])
    return sai
def poe_clipe(f,sa,num,clipe):  # grava no próprio modelo (só para conferir)
    b=Bicho(f);j,B=b.j,b.B;_,T_,ts=CLIPES[clipe];an=next(a for a in j['animations'] if a['name']==clipe);S=gera(b,num,clipe);S.pop('_p',0)
    def poe(x):
        while len(B)%4:B.append(0)
        x=x.astype('<f4');j['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=x.nbytes));B.extend(x.tobytes());j['accessors'].append(dict(bufferView=len(j['bufferViews'])-1,componentType=5126,count=len(x),type={1:'SCALAR',3:'VEC3',4:'VEC4'}[x.shape[1]],**(dict(min=[float(x.min())],max=[float(x.max())]) if x.shape[1]==1 else {})));return len(j['accessors'])-1
    ti=poe((ts*T_).reshape(-1,1));cam=dict(quaternion='rotation',position='translation',scale='scale');nv={(b.nome[k.split('.')[0]],cam[k.split('.')[1]]):v for k,v in S.items()};an['channels']=[c for c in an['channels'] if(c['target']['node'],c['target']['path']) not in nv]
    for(no,pa),y in nv.items():an['samplers'].append(dict(input=ti,output=poe(V(y)),interpolation='LINEAR'));an['channels'].append(dict(sampler=len(an['samplers'])-1,target=dict(node=no,path=pa)))
    while len(B)%4:B.append(0)
    j['buffers'][0]['byteLength']=len(B);Jb=json.dumps(j,separators=(',',':')).encode();Jb+=b' '*(-len(Jb)%4);open(sa,'wb').write(struct.pack('<III',0x46546c67,2,28+len(Jb)+len(B))+struct.pack('<II',len(Jb),0x4e4f534a)+Jb+struct.pack('<II',len(B),0x4e4942)+bytes(B))
if __name__=='__main__':
    a=sys.argv[1:];num=lambda f:int(re.match(r'z?(\d+)',os.path.basename(f)).group(1))
    if a[0]=='--prova':
        for f in a[3:]:
            if CLIPES[a[1]][0].get(num(f)):poe_clipe(f,a[2]+'/'+os.path.basename(f),num(f),a[1])
    elif a[0]=='--js':
        so=dict(prep=PREP,contato=IMP)
        for c,(QM,T_,ts) in CLIPES.items():
            so[c]=dict(t=[round(float(x*T_),4) for x in ts],c={})
            for f in a[2:]:
                if QM.get(num(f)):
                    o=gera(Bicho(f),num(f),c);pp=o.pop('_p',None);so[c]['c'][num(f)]={k:[round(float(x)*1e4) for x in V(v).reshape(-1)] for k,v in o.items()}
                    if pp is not None:so[c].setdefault('p',{})[num(f)]=round(float(pp[0]),3)
        [so[c]['c'].pop(k,None) for c in CLIPES for k in(30,31,44,45,'30','31','44','45')];open(a[1],'w').write('// golpe, dano e derrota de cada criatura, gerado por ferramentas/golpes.py (valores x 10000)\nwindow.GOLPES='+json.dumps(so,separators=(',',':'))+';\n// criaturas novas trazem os movimentos no próprio modelo (ferramentas/motor.py): só o avanço por ciclo fica aqui\nconst PASSO={30:[.36,.79],31:[.45,.95],44:[.30,.62],45:[.55,1.25],49:[.46,.86],50:[.44,1.02],51:[.50,1.16],52:[.55,1.20],53:[.44,.95],54:[.26,.56],55:[.44,.98],56:[.60,1.30],57:[.50,1.15],58:[.40,.95],59:[.46,1.10]};for(const i in PASSO){GOLPES.walk.p[i]=PASSO[i][0];GOLPES.run.p[i]=PASSO[i][1]}\n');print({c:len(so[c]['c']) for c in CLIPES},os.path.getsize(a[1])//1000,'KB')
