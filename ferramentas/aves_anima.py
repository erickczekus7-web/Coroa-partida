# movimentos das aves (roda dentro de aves.py)
casa=lambda n:PT_*V((1 if n=='E' else -1,1,1))+V((0,.010,0))
def pernas(p,al,x0):
    for n,(alvo,inc) in al.items():
        b=casa(n);x0[n]=ik(p,[('ta'+n,'xz'),('tb'+n,'x'),('tc'+n,'xz')],'tc'+n,b+V((0,-.01,.03)),V(alvo)+Rx(np.radians(inc))@V((0,-.01,.03)),x0.get(n,[0]*5),[50,25,60,50,25],.20,(b+V((0,.0,-.03)),Rx(np.radians(inc))@V((0,-.01,.06)),1.6))
S_=lambda f,n,h=0.:np.sin(2*np.pi*(n*f+h))
def asas(p,ab,var=0.,ant=0.,dob=0.):  # ab: abre para o lado (graus); var: para trás; ant: rotação da pena
    for s,n in S2:p['asa'+n+'0']=dict(r=(ant,-s*var,s*ab));p['asa'+n+'1']=dict(r=(ant*.5,-s*var*.6+s*dob,s*ab*.45))
    return p
def olha(f):  # olhadas rápidas de passarinho: para, vira, para
    k=[0,0,1,1,-1,-1,.3,0];x=f*7;i=int(x)%7;u=x-int(x);u=ss(.62,.95,u);return k[i]*(1-u)+k[i+1]*u
def CLIPES_CHAO():
    R={};G_=GAR;t=np.linspace(0,3.2,41);x0={};ps=[]
    for f in t/3.2:
        o=olha(f);p=dict(corpo=dict(t=(0,-.004-.045*G_+.004*S_(f,2),0),r=(1.2*S_(f,2,.1),0,0)),pesc1=dict(r=(2*S_(f,1,.2),4*o,0)),pesc2=dict(r=(-2*S_(f,1,.25)+3*abs(o),7*o,0)),cab=dict(r=(3*abs(o)+2*S_(f,2,.3),(14 if G_ else 20)*o,(7 if not G_ else 4)*o)),bicob=dict(r=(9*max(0,S_(f,3,.1))**6,0,0)),crista=dict(r=(4*S_(f,2,.1)-3*abs(o),0,3*S_(f,1,.4))),rabo0=dict(r=(3*S_(f,1,.1),5*S_(f,2,.2),0)),rabo1=dict(r=(5*S_(f,1,-.05),8*S_(f,2,.08),0)))
        k=max(0,1-abs(f-.80)/.05);asas(p,2*S_(f,2)+k*(16 if not G_ else 10)*abs(S_(f,16)),0,0);pernas(p,{n:(casa(n),0) for n in'ED'},x0);ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    def ciclo(N,S,duty,alto,corre):
        ps=[];x0={}
        for f in list(np.linspace(0,1,N)[:-1])*2:
            c=lambda n,h=0.:np.cos(2*np.pi*(n*f+h));wd=1. if not G_ else .45;p=dict(corpo=dict(t=(.014*wd*c(1,.25),(-.012 if not corre else -.016)-.030*G_+(.010 if not corre else .024)*c(2,.10),0),r=(3+(12 if G_ else 9)*corre+1.5*c(2,.2),6*wd*c(1,0),8*wd*c(1,.25))),pesc1=dict(r=((6+18*corre)*(1 if G_ else .5)+5*c(2,.35),-4*wd*c(1,0),-4*wd*c(1,.25))),pesc2=dict(r=(-(4+10*corre)*(1 if G_ else .4)-9*c(2,.35),0,0)),cab=dict(r=(-(4+16*corre)*(1 if G_ else .7)+5*c(2,.35),-3*wd*c(1,0),-4*wd*c(1,.25))),bicob=dict(r=(8*corre,0,0)),crista=dict(r=(-8*corre-7*c(2,.2),0,0)),rabo0=dict(r=(-6*corre+5*c(2,.0),7*c(1,.1),0)),rabo1=dict(r=(8*c(2,-.12),10*c(1,-.02),0)))
            asas(p,(2+2*c(2,.1)) if not corre else ((52+22*c(2,.0)) if not G_ else (30+13*c(2,.0))),0,0);al={}
            for k,n in enumerate('ED'):
                u=(f+.5*k)%1
                if u<duty:z=S*duty*(.5-u/duty);h=0;i=0
                else:w=(u-duty)/(1-duty);e=w*w*(3-2*w);z=S*duty*(e-.5);h=alto*np.sin(np.pi*w)**.9;i=(50+15*corre)*np.sin(np.pi*min(1,w*1.25))*(1-w)
                al[n]=(casa(n)*V((.80 if corre else .92,1,1))+V((0,h,z)),i)
            pernas(p,al,x0);ps.append(p)
        ps=ps[N-1:];return ps+[ps[0]]
    R['walk']=quadros(np.linspace(0,.6,21),ciclo(21,PASSO[0],.60,.045 if not G_ else .075,0),True);R['run']=quadros(np.linspace(0,.6,25),ciclo(25,PASSO[1],.38,.070 if not G_ else .130,1),True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f)
    if G_:  # estocada: recolhe o pescoço em S e lança o bico
        q=dict(b=K_([(p_,(0,0,-.05)),(i_,(0,0,.10)),(.58,(0,0,.12))]),c=K_([(p_,(0,-.030,-.05)),(i_,(0,-.010,.07)),(.58,(0,-.015,.06))]),cr=K_([(p_,(-10,0,0)),(i_,(14,0,0)),(.58,(10,0,0))]),p1=K_([(p_,(-26,0,0)),(i_,(44,0,0)),(.55,(36,0,0))]),p2=K_([(p_,(42,0,0)),(i_,(26,0,0)),(.55,(18,0,0))]),h=K_([(p_,(-24,0,0)),(i_,(-84,0,0)),(.55,(-66,0,0))]),mb=K_([(p_,(12,0,0)),(i_,(4,0,0)),(.52,(16,0,0)),(.7,(0,0,0))]),a=K_([(p_,(44,0,0)),(i_,(26,0,0)),(.60,(12,0,0))]))
    else:q=dict(b=K_([(p_,(0,0,-.05)),(i_,(0,.0,.16)),(.58,(0,0,.17))]),c=K_([(p_,(0,-.050,-.02)),((p_+i_)/2,(0,.050,.02)),(i_,(0,.020,.03)),(.58,(0,-.020,.02))]),cr=K_([(p_,(-14,0,0)),(i_,(24,0,0)),(.58,(16,0,0))]),p1=K_([(p_,(-8,0,0)),(i_,(10,0,0)),(.55,(8,0,0))]),p2=K_([(p_,(-10,0,0)),(i_,(8,0,0)),(.55,(6,0,0))]),h=K_([(p_,(-20,0,0)),(i_,(-4,0,0)),(.55,(0,0,0))]),mb=K_([(p_,(26,0,0)),(i_,(2,0,0)),(.55,(12,0,0)),(.75,(0,0,0))]),a=K_([(p_,(74,0,0)),(i_,(30,0,0)),(.45,(66,0,0)),(.66,(24,0,0))]))
    x0={};ps=[]
    for k in range(len(t)):
        z=q['b'][k];pul=0 if G_ else .045*float(np.sin(np.pi*np.clip((f[k]-p_)/(.50-p_),0,1)));p=dict(corpo=dict(t=tuple(q['c'][k]+z),r=tuple(q['cr'][k])),pesc1=dict(r=tuple(q['p1'][k])),pesc2=dict(r=tuple(q['p2'][k])),cab=dict(r=tuple(q['h'][k])),bicob=dict(r=tuple(q['mb'][k])),crista=dict(r=tuple(-q['p1'][k]*.5)),rabo0=dict(r=tuple(-q['cr'][k]*.6)),rabo1=dict(r=tuple(-q['cr'][k]*.8)));asas(p,q['a'][k][0]);pernas(p,{'E':(casa('E')+z*(1.5 if G_ else 1)+V((0,pul,0)),20*pul/.045 if pul else 0),'D':(casa('D')+z*(.4 if G_ else 1)+V((0,pul,0)),20*pul/.045 if pul else 0)},x0);ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);a=K_([(.24,(0,-.025,-.06)),(.6,(0,-.008,-.02))]);b=K_([(.24,(-16,10,6)),(.6,(5,-3,0))]);c=K_([(.22,(-22,16,10)),(.55,(9,-5,0))]);d=K_([(.22,(30,0,0)),(.55,(4,0,0))]);w=K_([(.24,(58 if not G_ else 34,0,0)),(.6,(16,0,0))]);x0={};ps=[]
    for k in range(len(t)):p=dict(corpo=dict(t=tuple(a[k]),r=tuple(b[k])),pesc1=dict(r=tuple(c[k]*.5)),pesc2=dict(r=tuple(c[k]*.4)),cab=dict(r=tuple(c[k])),bicob=dict(r=tuple(d[k])),crista=dict(r=tuple(-c[k]*1.2)),rabo0=dict(r=tuple(-b[k])),rabo1=dict(r=tuple(-b[k])));asas(p,w[k][0]);pernas(p,{n:(casa(n),0) for n in'ED'},x0);ps.append(p)
    R['hit']=quadros(t,ps)
    # derrota: tomba de lado, com as asas moles
    t=np.linspace(0,.95,30);f=t/.95;q=lambda *l:curva([(0,(0,0,0))]+list(l),f);a=q((.14,(-10,0,-5)),(.34,(6,6,18)),(.58,(4,10,86)),(.70,(4,10,76)),(.82,(4,10,84)),(1,(4,10,83)));n1=q((.14,(-16,0,0)),(.55,(10,0,18)),(1,(16,0,24)));h=q((.14,(-20,0,0)),(.58,(12,0,20)),(1,(20,0,26)));w=q((.16,(50,0,0)),(.5,(24,0,0)),(1,(16,0,0)));lg=q((.4,(10,0,0)),(1,(38,0,0)));mb=q((.14,(24,0,0)),(1,(10,0,0)));ps=[]
    for k in range(len(t)):
        p=dict(base=dict(r=tuple(a[k])),pesc1=dict(r=tuple(n1[k])),pesc2=dict(r=tuple(n1[k])),cab=dict(r=tuple(h[k])),bicob=dict(r=tuple(mb[k])),crista=dict(r=(12*f[k],0,0)),rabo0=dict(r=(-10*f[k],0,0)),rabo1=dict(r=(-14*f[k],0,0)))
        for s,n in S2:x=w[k][0]*(1.6 if s>0 else .15);p['asa'+n+'0']=dict(r=(0,-s*10*f[k],s*x));p['asa'+n+'1']=dict(r=(0,0,s*x*.5));j=lg[k][0]*(1 if s>0 else .7);p['ta'+n]=dict(r=(-j,0,0));p['tb'+n]=dict(r=(j*1.3,0,0));p['tc'+n]=dict(r=(j*.9,0,0))
        ps.append(p)
    cai(ps,f);R['defeat']=quadros(t,ps);return R
def cai(ps,f,lado=0.):
    sub=np.arange(0,len(MALHA['P']),max(1,len(MALHA['P'])//6000));a=[-pele(mundo_ossos(p),sub)[:,1].min() for p in ps]
    for x,p,y in zip(f,ps,a):b=p.setdefault('base',{});b['t']=(.10*ss(.3,.6,x)*(not VEL),float(y) if not VEL else float(y*ss(.10,.62,x)),0)
# ---- Vellumara voa: nunca pisa
def voo(f,n,A,cen,dob,ab=0.):  # batida: desce forte com a asa aberta, sobe dobrando
    p={};c=np.cos(2*np.pi*n*f);c1=np.cos(2*np.pi*(n*f-.09));c2=np.cos(2*np.pi*(n*f-.17));sb=np.clip(-np.sin(2*np.pi*(n*f-.06)),0,1)
    for s,k in S2:p['asa'+k+'0']=dict(r=(-6*c1,-s*ab,s*(cen+A*c)));p['asa'+k+'1']=dict(r=(-9*c1,-s*dob*.4*sb,s*(A*.42*c1-dob*sb)));p['asa'+k+'2']=dict(r=(-12*c2,0,s*(A*.38*c2-dob*.8*sb)))
    return p
def corpo_voo(p,f,inc,y,n=1,lg=0.,ca=0.):
    s=lambda h,k=n:np.sin(2*np.pi*(k*f-h));p.update(corpo=dict(t=(0,y+.030*s(.30),0),r=(inc+2.5*s(.2),0,0)),pesc1=dict(r=(-inc*.35+4*s(.32),0,0)),pesc2=dict(r=(-inc*.30-3*s(.38),0,0)),cab=dict(r=(-inc*.30+ca-3*s(.45),0,0)),crista=dict(r=(-inc*.25-6*s(.5),0,0)),rabo0=dict(r=(-inc*.20+5*s(.40),3*s(.2,1),0)),rabo1=dict(r=(-inc*.18+9*s(.55),6*s(.35,1),0)),rabo2=dict(r=(-inc*.10+13*s(.70),9*s(.5,1),0)))
    for q,k in S2:p['ta'+k]=dict(r=(lg+3*s(.4+.05*q),0,0));p['tb'+k]=dict(r=(-lg*.5+4*s(.5+.05*q),0,0));p['tc'+k]=dict(r=(24+lg*.8+5*s(.6),0,0))
    return p
def CLIPES_VOO():
    R={};t=np.linspace(0,3.2,49);ps=[]
    for f in t/3.2:o=olha(f);p=corpo_voo(voo(f,2,19,-8,16,-46),f,0,.045,2);p['cab']=dict(r=(p['cab']['r'][0]+3*abs(o),18*o,5*o));p['pesc2']=dict(r=(p['pesc2']['r'][0],8*o,0));p['bicob']=dict(r=(10*max(0,S_(f,2,.1))**6,0,0));ps.append(p)
    ps[-1]=ps[0];R['idle']=quadros(t,ps,True)
    R['walk']=quadros(np.linspace(0,.6,21),[corpo_voo(voo(f,1,28,-12,26,-36),f,22,.050,1,18,-4) for f in np.linspace(0,1,21)],True);R['run']=quadros(np.linspace(0,.6,25),[corpo_voo(voo(f,1,36,-16,36,-30),f,52,.010,1,42,-14) for f in np.linspace(0,1,25)],True)
    T_=.55;p_,i_=.16/T_,.24/T_;t=np.unique(np.r_[np.linspace(0,T_,24),.16,.24]);f=t/T_;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f)
    w=K_([(p_,(22,-52,-10)),(i_,(-50,40,6)),(.50,(-60,34,10)),(.76,(-10,-20,-20))],(7,-44,0));c=K_([(p_,(0,.11,-.10)),(i_,(0,.0,.17)),(.56,(0,-.02,.18))],(0,.045,0));r_=K_([(p_,(-30,0,0)),(i_,(36,0,0)),(.56,(24,0,0))]);h=K_([(p_,(18,0,0)),(i_,(-30,0,0)),(.56,(-18,0,0))]);mb=K_([(p_,(26,0,0)),(i_,(18,0,0)),(.6,(0,0,0))]);tl=K_([(p_,(20,0,0)),(i_,(-34,0,0)),(.56,(-26,0,0)),(.78,(12,0,0))]);ps=[]
    for k in range(len(t)):
        a,b,d=w[k];p=dict(corpo=dict(t=tuple(c[k]),r=tuple(r_[k])),pesc1=dict(r=tuple(h[k]*.4)),pesc2=dict(r=tuple(-h[k]*.4)),cab=dict(r=tuple(h[k])),bicob=dict(r=tuple(mb[k])),crista=dict(r=tuple(-h[k])),rabo0=dict(r=tuple(tl[k]*.6)),rabo1=dict(r=tuple(tl[k]*.8)),rabo2=dict(r=tuple(tl[k])))
        for s,n in S2:p['asa'+n+'0']=dict(r=(-b*.3,-s*b,s*a));p['asa'+n+'1']=dict(r=(-b*.3,-s*b*.5,s*(a*.35+d)));p['asa'+n+'2']=dict(r=(-b*.3,-s*b*.5,s*(a*.30+d)));l=26*ss(.1,i_,f[k])*ss(1.,.6,f[k]);p['ta'+n]=dict(r=(-l*1.4,0,0));p['tb'+n]=dict(r=(l,0,0));p['tc'+n]=dict(r=(24-l,0,0))
        ps.append(p)
    R['attack']=quadros(t,ps);t=np.linspace(0,.34,14);f=t/.34;K_=lambda l,z=(0,0,0):curva([(0,z)]+l+[(1,z)],f);c=K_([(.24,(0,.02,-.11)),(.6,(0,.03,-.04))],(0,.045,0));r_=K_([(.24,(-24,14,8)),(.6,(8,-4,0))]);w=K_([(.24,(-30,0,0)),(.6,(14,0,0))],(11,0,0));ps=[]
    for k in range(len(t)):
        q=r_[k];p=dict(corpo=dict(t=tuple(c[k]),r=tuple(q)),pesc1=dict(r=tuple(q*.4)),pesc2=dict(r=tuple(q*.5)),cab=dict(r=tuple(q)),bicob=dict(r=(26*ss(0,.24,f[k])*ss(1,.4,f[k]),0,0)),crista=dict(r=tuple(-q)),rabo0=dict(r=tuple(-q)),rabo1=dict(r=tuple(-q)),rabo2=dict(r=tuple(-q)))
        for s,n in S2:a=w[k][0];p['asa'+n+'0']=dict(r=(0,s*(44*abs(1-2*min(f[k],.5))+abs(a)*.4*(a<0)),s*a));p['asa'+n+'1']=dict(r=(0,0,s*a*.5));p['asa'+n+'2']=dict(r=(0,0,s*a*.5));p['tc'+n]=dict(r=(24,0,0))
        ps.append(p)
    R['hit']=quadros(t,ps)
    # derrota: perde altura rodando e pousa de bruços com as asas abertas no chão
    t=np.linspace(0,.95,30);f=t/.95;q=lambda z,*l:curva([(0,z)]+list(l),f);r_=q((0,0,0),(.16,(-26,0,6)),(.45,(40,20,8)),(.66,(84,30,0)),(1,(86,30,0)));w=q((11,0,0),(.16,(34,0,0)),(.45,(4,0,0)),(.66,(-34,0,0)),(.76,(-26,0,0)),(1,(-32,0,0)));h=q((0,0,0),(.16,(-26,0,0)),(.6,(-30,10,0)),(1,(-14,30,20)));tl=q((0,0,0),(.2,(24,0,0)),(.5,(-10,0,0)),(1,(-20,0,0)));ps=[]
    for k in range(len(t)):
        p=dict(base=dict(r=(0,r_[k][1],0)),corpo=dict(r=(r_[k][0],0,r_[k][2])),pesc1=dict(r=tuple(h[k]*.8)),pesc2=dict(r=tuple(h[k]*.6)),cab=dict(r=tuple(h[k])),bicob=dict(r=(14,0,0)),crista=dict(r=(-20*f[k],0,0)),rabo0=dict(r=tuple(tl[k]*.4)),rabo1=dict(r=tuple(tl[k]*.7)),rabo2=dict(r=tuple(tl[k]*.6)))
        for s,n in S2:a=w[k][0];p['asa'+n+'0']=dict(r=(0,0,s*a));p['asa'+n+'1']=dict(r=(0,0,s*a*.6));p['asa'+n+'2']=dict(r=(0,0,s*a*.5));l=40*ss(.3,.7,f[k]);p['ta'+n]=dict(r=(l*.6,0,0));p['tb'+n]=dict(r=(-l*.6,0,0));p['tc'+n]=dict(r=(24+l*.6,0,0))
        ps.append(p)
    cai(ps,f);R['defeat']=quadros(t,ps);return R
PASSO=dict(plumim=(.26,.56),garvalia=(.44,.98),vellumara=(.6,1.3))[ESP]
def CLIPES():
    R=CLIPES_VOO() if VEL else CLIPES_CHAO();E_=np.array(ERR or [0]);print(ESP,'pé fora do alvo',round(float(E_.max()),4),'média',round(float(E_.mean()),4));return R
