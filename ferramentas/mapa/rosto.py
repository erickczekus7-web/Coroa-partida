# Rosto humano de verdade: crânio, maçãs, mandíbula, pálpebras sobre o globo ocular, narinas, lábios, orelhas e pescoço.
# As posições (olhos .8895, boca .8465, nariz .868) são as mesmas de gente.py, para barbas, chapéus e cabelos continuarem encaixando.
import numpy as np
V=np.array;f4='f4'
ATUAL='';EXPR=''   # quem está sendo feito; expressão da boca e dos olhos
# largura do rosto, mandíbula, queixo, nariz (tamanho, largura), olho, lábio, idade, peso, sorriso, sobrancelha (grossura)
P0=dict(lar=1.,man=1.,que=1.,nar=1.,nla=1.,olh=1.,lab=1.,ida=0.,gor=0.,sor=.35,sob=1.,ped=0.)
FEM=dict(lar=.93,man=.74,que=.84,nar=.92,nla=.92,olh=1.12,lab=1.22,sob=.78)
R=dict(
 heroi=dict(man=.92,nar=.92,olh=1.06,sor=.3),abadessa=dict(FEM,ida=.55,olh=1.,lab=.95,sor=.5),freira=dict(FEM,sor=.5,olh=1.12),
 aldeao=dict(lar=1.03,man=1.08,nar=1.10,nla=1.10,ida=.25),alde_=dict(FEM,sor=.7,lab=1.2),mercador=dict(man=.95,nar=1.12,nla=.95,sor=.6,ida=.15),campones=dict(FEM,lar=1.0,lab=1.35,nla=1.0,sor=.5),
 bruxa=dict(FEM,ida=.75,lar=.92,man=.75,nar=1.25,olh=1.04,lab=.9,sor=.55,ped=.3),baldo=dict(man=1.12,nar=1.12,ida=.6,sob=1.3,sor=.1),guarda=dict(man=1.12,ida=.1,sob=1.2,sor=0.),isolda=dict(FEM,man=.84,sor=.15,olh=1.08,lab=1.2),
 morvane=dict(lar=.93,man=.96,nar=1.10,nla=.85,sob=1.15,sor=.05,ida=.35),tecela=dict(FEM,ida=.8,gor=.3,olh=1.,lab=.9,sor=.7),marceneiro=dict(lar=1.06,man=1.18,nar=1.15,nla=1.2,sob=1.35,ida=.35),pescador=dict(nar=1.15,ida=.9,sob=1.2),cavalarico=dict(nar=1.05,nla=1.05,sor=.6),
 damiao=dict(man=1.06,nla=1.25,lab=1.3,sob=1.15),anselmo=dict(lar=1.05,man=1.12,nar=1.15,nla=1.2,sob=1.3,ida=.3),valdo=dict(nar=1.12,ida=1.,sob=1.25,sor=.5),mensageiro=dict(man=.86,nar=.9,olh=1.1,sor=.7),iolanda=dict(FEM,sor=.45,lar=.94,ida=.1),marta=dict(FEM,gor=.8,lar=1.03,sor=.9,ida=.25),
 jurandir=dict(nla=1.2,lab=1.2,sor=.7,man=.96),ciro=dict(lar=1.02,nar=1.05,sor=.6,sob=1.1),otavio=dict(gor=.8,ida=.6,nar=1.12,nla=1.1,sor=.5),nair=dict(FEM,sor=.8,olh=1.14),jacira=dict(FEM,ida=.6,lab=1.35,nla=1.05,sor=.5))
def par():return {**P0,**R.get(ATUAL,{})}
L=lambda p:np.sqrt((p*p).sum(-1))
def eli(p,c,r):
    r=V(r,f4);q=p-V(c,f4);k0=L(q/r);k1=L(q/(r*r));return k0*(k0-1)/np.maximum(k1,1e-6)
def caps(p,a,b,ra,rb=None):
    a=V(a,f4);b=V(b,f4);rb=ra if rb is None else rb;d=b-a;t=np.clip(((p-a)@d)/(d@d),0,1);return L(p-a-t[...,None]*d)-(ra+(rb-ra)*t)
def un(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k*.25
def tira(a,b,k):return -un(-a,b,k)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fenda(x,y):  # abertura do olho em forma de amêndoa: <0 dentro. Canto de fora um pouco mais alto
    g=par();e=g['olh'];u=(x-.0268)/(.0142*e);v=(y-.8893-.0011*u*(1-g['ped'])+.0012*g['ped']*u)/(.0142*e);cs=np.sqrt(np.clip(1-u*u,0,1));cima=.46*cs**.80+.02;baixo=.30*cs**1.15+.01
    if EXPR=='pisca':cima=-.20*cs-.0;baixo=.235*cs
    h=np.where(v>0,v-cima,-v-baixo) if EXPR!='pisca' else np.maximum(v-cima,-v-baixo);return np.maximum(h,np.abs(u)-1.)*.0142*e
def cabeca(p,q,sexo):
    g=par();m=sexo=='m';lw,mw,qw,ns,nl,ol,lb,ida,gor,sor=(g[k] for k in('lar','man','que','nar','nla','olh','lab','ida','gor','sor'))
    d=eli(p,(0,.915,-.011),(.0665,.0735,.0800));d=un(d,eli(p,(0,.882,.012),(.0545*lw,.0540,.0585)),.024)
    # têmporas para dentro, maçãs para fora
    d=tira(d,eli(q,(.0725,.906,.040),(.012,.020,.020)),.016);d=un(d,eli(q,(.0400*lw,.8745,.0420),(.0140,.0095,.0145)),.018)
    # mandíbula e queixo
    d=un(d,caps(q,(.0475*lw*(.74+.26*mw),.8560,.0040),(.0150*mw,.8270,.0480),.0130*mw,.0115*mw),.026);d=un(d,eli(p,(0,.8262,.0540),(.0150*qw,.0105,.0120*qw)),.016)
    if gor:d=un(d,eli(q,(.034,.846,.036),(.022,.020,.024)*V([1,1,1])*(.85+.25*gor)),.022);d=un(d,eli(p,(0,.813,.032),(.034,.014*gor+.006,.028)),.022)
    # testa e arcada
    d=un(d,eli(p,(0,.930,.036),(.040,.026,.034)),.03);d=un(d,caps(q,(.0100,.9040,.0685),(.0400,.9055,.0520),.0052 if m else .0030,.0040 if m else .0026),.014 if m else .012)
    # órbita, globo e pálpebras
    d=tira(d,eli(q,(.0262,.8905,.0760),(.0165,.0105,.0100)),.013)
    ce=(.0268,.8893,.0555);R_=.0142*ol;lid=L(q-V(ce,f4))-R_*1.085;ab=fenda(q[...,0],q[...,1]);lid=np.maximum(lid,-np.maximum(ab,.045-q[...,2]));dob=.0006*ss(.0016,.0,np.abs(q[...,1]-.8893-.0088*ol+9.*(q[...,0]-.0268)**2))*(q[...,2]>.05)*ss(.0148*ol,.011*ol,np.abs(q[...,0]-.0268));d=un(d,lid,.0052)
    d=np.maximum(d,-np.maximum(np.maximum(ab,L(q-V(ce,f4))-R_*1.35),.050-q[...,2]));d=d+dob*(m*.5+.6)
    if ida:d=un(d,eli(q,(.0270,.8765,.0610),(.0110,.0036,.0050)*V([1,1,1])*(.7+.4*ida)),.008) # bolsa sob o olho
    # nariz: dorso, ponta, asas e narinas
    zt=.0800+.0035*(ns-1);d=un(d,caps(p,(0,.9010,.0640),(0,.8735,zt-.0035),.0040*nl**.5,.0056*nl**.5),.011);d=un(d,eli(p,(0,.8690-.0015*(ns-1),zt),(.0068*nl,.0060*ns,.0064)),.006);d=un(d,eli(q,(.0083*nl,.8668,zt-.0085),(.0046*nl,.0044*ns,.0066)),.0050)
    d=tira(d,eli(q,(.0043*nl,.8628,zt-.0040),(.0024*nl,.0019,.0036)),.0022)
    # boca: volume, sulco, lábios
    d=un(d,eli(p,(0,.8485,.0560),(.0250,.0165,.0165)),.018);d=tira(d,caps(p,(0,.8605,.0775),(0,.8535,.0765),.0011),.0045)
    sy=.0026*sor;zb=.0722;ab_=.0030 if EXPR=='fala' else 0.;up=caps(q,(.0022,.8494+ab_*.3,zb),(.0168,.8468+sy,zb-.0085),.0030*lb,.0011);lo=caps(q,(.0,.8436-ab_*1.5,zb-.0008),(.0150,.8458+sy*.9,zb-.0082),.0036*lb,.0011);d=un(d,up,.0038);d=un(d,lo,.0038)
    yb=.8466+sy*np.clip(q[...,0]/.0165,0,1.1)**2-.0004*np.cos(np.clip(q[...,0]/.006,0,3.1));d=d+.0011*np.exp(-((p[...,1]-yb)/.0011)**2)*ss(.0185,.0150,q[...,0])*(p[...,2]>.05)
    if ab_:d=tira(d,np.maximum(eli(p,(0,.8452,zb),(.0125,.0060,.030)),.058-p[...,2]),.0016)
    d=tira(d,eli(p,(0,.8355,.0745),(.0130,.0032,.0060)),.0060);d=tira(d,eli(q,(.0200,.8455+sy,.0690),(.0014,.0030,.0024)),.0055)
    if ida>.3:  # sulcos do nariz à boca e testa
        d=d+.0010*ida*ss(.0020,.0004,np.abs((q[...,0]-.0125)-.34*(.866-p[...,1])-6.*np.maximum(.866-p[...,1],0)**2))*ss(.840,.846,p[...,1])*ss(.868,.862,p[...,1])*(p[...,2]>.04);y=p[...,1]
        for yy in(.924,.932,.940):d=d+.0005*ida*ss(.0014,.0003,np.abs(y-yy-.0012*np.sin(p[...,0]*90+yy*900)))*ss(.040,.026,q[...,0])*(p[...,2]>.03)
        for k in(-1,0,1):d=d+.0005*ida*ss(.0010,.0003,np.abs((y-.8890)-k*.0045-k*.35*(q[...,0]-.045)))*ss(.043,.046,q[...,0])*ss(.055,.050,q[...,0])*(p[...,2]>.02)
    # orelha com borda e concha
    o=q@V([[1,0,-.30],[0,1,0],[.30,0,1.]],f4)*.98 if False else q;e=eli(o,(.0690,.8860,-.0060),(.0052,.0175,.0105));e=tira(e,eli(o,(.0745,.8880,-.0035),(.0045,.0115,.0062)),.004);e=un(e,eli(o,(.0705,.8755,-.0010),(.0036,.0050,.0042)),.004);d=un(d,e,.006)
    # pescoço, músculos e pomo
    r=(.0335,.0315) if m else (.0265,.0250);n=caps(p,(0,.755,-.010),(0,.842,-.010),r[0],r[1]);n=un(n,caps(q,(.0100,.772,.0190),(.0420,.862,-.0140),.0060,.0075),.013)
    if m:n=un(n,eli(p,(0,.806,.0215),(.0060,.0085,.0065)),.010)
    return un(d,n,.014)
def olho(p,q):  # globo ocular, peça separada: a córnea salta um pouco
    g=par();R_=.0142*g['olh'];d=L(q-V((.0268,.8893,.0555),f4))-R_;return un(d,L(q-V((.0262,.8893,.0555+R_*.36),f4))-R_*.665,.0015)
