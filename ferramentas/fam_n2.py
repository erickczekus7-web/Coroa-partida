# pesos e cores de Veldrava, louva-a-deus (Voltixa, Tormantis) e monges de madeira (Zenkron, Aurelius)
sg7=lambda g:np.clip((g-g.mean())/(g.std()*2.2+1e-6),-1,1)
mix7=lambda c,k,w:c*(1-np.clip(w,0,1))[:,None]+hx(k)*np.clip(w,0,1)[:,None]
fluxo_n=fluxo;corz_n=corz
if MAN:
    def perna1(q,i):
        a,b,c,e=PER[i];return np.minimum(np.minimum(caps(q,a,b,RP*1.25,RP),caps(q,b,c,RP*1.2,RP)),np.minimum(caps(q,c,e,RP,RP*.5),caps(q,e,e+V([.05,0,0]),.01,.01)))
    def pesos(p):
        q=_ag(p);W=np.zeros((len(p),NJ));W[:,1]=1;dT=torso_(q);dA,uA=abdome(q,1);dC=cabeca_(q);dB=braco7(q);s_=p[:,0]>=0
        k=ss(.008,-.008,dA-dT);
        for b,u0,u1 in((12,.22,.36),(13,.42,.58),(14,.64,.78)):
            m=k*ss(u0,u1,uA);W*=(1-m)[:,None];W[:,b]+=m
        _doma(W,ss(.010,-.010,dC-np.minimum(dT,dA)),2)
        for i in(0,1):
            d=perna1(q,i);m=ss(.010,-.004,d-np.minimum(np.minimum(dT,dA),np.minimum(perna1(q,1-i),dB)));a,b,c,e=PER[i];t=ss(-.018,.018,(q-b)@nz(nz(c-b)+nz(b-a)))
            for sx,sel in((0,~s_),(1,s_)):b0=(8+2*sx) if i==0 else (15+2*sx);w=m*sel;W*=(1-w)[:,None];W[:,b0]+=w*(1-t);W[:,b0+1]+=w*t
        m=ss(.010,-.004,dB-np.minimum(np.minimum(dT,dA),np.minimum(dC,np.minimum(perna1(q,0),perna1(q,1)))));t=ss(-.022,.022,(q-BR7[1])@nz(nz(BR7[2]-BR7[1])+nz(BR7[1]-CX)))
        for sx,sel in((0,~s_),(1,s_)):w=m*sel;W*=(1-w)[:,None];W[:,4+2*sx]+=w*(1-t);W[:,5+2*sx]+=w*t
        return W/np.maximum(W.sum(1,keepdims=True),1e-9)
    def fluxo(p,n):
        q=_ag(p);z0=0*p[:,0];f=np.stack([z0,-1+z0,-.4+z0],1);d,u,t,_=rolou(q,ABDS,.02);k=ss(.01,-.01,d-torso_(q))[:,None];f=f*(1-k)+t*k;k=ss(.01,-.01,braco7(q)-np.minimum(d,torso_(q)))[:,None];f=f*(1-k)+(BR7[2]-BR7[1])*3*k;return nz(f-n*(f*n).sum(1,keepdims=True))
def raios7(p,s,o,w):  # veios de relâmpago
    a=np.abs(ruido(p,s,o)+.40*ruido(p,s*2.6,o+7.)-.70);return ss(w,w*.25,a)
def bolt7(q,A,B,r,sd=0,nb=6):  # relâmpago em ziguezague ao longo de um braço, com ramos
    A,B=V(A,float),V(B,float);d=nz(B-A);L_=np.linalg.norm(B-A);s=nz(np.cross(d,nz(np.cross(d,V([.35,.1,1.])))));s=nz(np.cross(d,V([.45,.25,1.])));w=q-A;x=w@d;y=w@s;g=np.random.default_rng(sd);t=np.linspace(.02,.97,12);m=np.stack([t*L_,r*np.where(np.arange(12)%2,.34,-.34)*g.uniform(.4,1.2,12)],1);Ls=[]
    for k in range(nb):i=1+int(k*10/nb);z=1 if k%2 else -1;a=m[i];Ls.append(np.stack([a,a+V([.045*L_,z*r*.45]),a+V([.075*L_,z*r*.62]),a+V([.13*L_,z*r*1.15])]))
    return np.maximum(ss(.0052,.0018,dlin(x,y,[m]))*(x>0)*(x<L_),.85*ss(.0036,.0012,dlin(x,y,Ls)))
def madeira7(p,e=1.):  # desenho da madeira: linhas de crescimento e fibras
    q=p*V([1.,.30,1.]);w=ruido(q,13./e,3.)+.35*ruido(q,31./e,8.);l=np.abs(np.mod(w*5.,1)-.5)*2;f=.6*ruido(p*V([1.,.10,1.]),150./e,5.)+.4*ruido(p*V([1.,.07,1.]),320./e,15.);return ss(.16,.0,l)*ss(.35,.6,ruido(p,9./e,31.)),f,w
def regm(p):  # monges: calça, pé
    q=_ag(p);co=ss(.004,-.004,perna_(q)-np.minimum(tronco_(q),bracos_(p)));y=p[:,1]+.006*(ruido(p,30.)-.5);return np.maximum(co,ss(CIN+.004,CIN-.004,y)*ss(-.004,.004,bracos_(p)-.0))*ss(JOE-.004,JOE+.004,y)*ss(CIN+.02,CIN+.012,y)
def corz(p,n,cabz):
    if cabz or not(VLD or MAN or MON):return corz_n(p,n,cabz)
    ax_=np.abs(p[:,0]);z0=np.zeros(len(p));q=_ag(p);od=olhod(p);r1=ruido(p,11.);r2=ruido(p,40.,9.);c=np.tile(hx(PAL[0]),(len(p),1));f_=fluxo(p,n);g1=sg7(fios(p,f_,.018,.11,14))
    c=mix7(c,PAL[1],ss(.40,.72,r1)*.45);c=mix7(c,PAL[2],ss(.5,.8,ruido(p,8.,4.))*.5)
    if VLD:
        dl=np.minimum.reduce([caps(q,BR7[0],BR7[1],.05,.04),caps(q,BR7[1],BR7[2],.04,.02),caps(q,PT[0],PT[1],.08,.05),caps(q,PT[1],PT[2],.05,.03)]);be=ss(.25,-.30,n[:,1])*ss(.385,.33,p[:,1])*(p[:,2]>-.42);be=np.maximum(be,ss(.010,-.010,p[:,1]-yb_(p)+.012+.012*(r2-.5))*ss(.10,.20,p[:,2])*ss(.19,.14,ax_)*(p[:,1]>.28));be=be*ss(.0,.02,dl)
        c=mix7(c,PAL[1],ss(.1,-.7,n[:,1])*.60);c=mix7(c,PAL[2],ss(.35,1.,n[:,1])*.60);c=mix7(c,PAL[2],ss(.1,.8,g1)*.28);c=mix7(c,PAL[1],ss(-.1,-.8,g1)*.32);c=mix7(c,'2c6e12',ss(.52,.70,ruido(p,19.,6.))*.42*ss(-.2,.6,n[:,1]));c=mix7(c,PAL[3],be*.95);c=mix7(c,'c89a5a',be*ss(.1,.8,g1)*.40)
        pt=pintas7(p)*(1-be)*(od>.012);c=mix7(c,'1c5210',ss(.0,.4,pt)*(1-pt)*.8);c=mix7(c,'189c80',pt*.94);c=mix7(c,'1c3a08',ss(.0075,.0040,np.linalg.norm(q-V([.030,.480,.385]),axis=1)))
        c=mix7(c,'1e3e08',ss(.0080,.0030,np.abs(p[:,1]-yb_(p)))*(p[:,2]>.17)*(ax_<.175)*.95);c=mix7(c,'6a1c26',ss(.0040,-.002,bocal(p))*(ax_<.045)*(p[:,2]>.2))
        for b,L_ in((BR7[2],.135),(PB,.180)):l=np.linalg.norm((q-b)*V([1,0,1]),axis=1);c=mix7(c,PAL[3],ss(L_*.70,L_*1.0,l)*(p[:,1]<.06)*(l<L_*1.35)*.80)
    if MAN:
        dT,pl=torso_(q,1);dA,uA=abdome(q,1);dC=cabeca_(q);dB=braco7(q);dP=pernas7(q);mi=np.minimum;kA=ss(.004,-.004,dA-mi(dT,mi(dC,mi(dB,dP))));kT=ss(.004,-.004,dT-mi(dA,mi(dC,mi(dB,dP))));kC=ss(.004,-.004,dC-mi(dT,dB));kB=ss(.004,-.004,dB-mi(dT,mi(dA,dC)));kP=ss(.004,-.004,dP-mi(dT,dA))
        c=mix7(c,PAL[1],ss(.2,-.8,n[:,1])*.55);c=mix7(c,PAL[2],ss(.2,1.,n[:,1])*.45);c=mix7(c,PAL[2],ss(.1,.8,g1)*.25);c=mix7(c,PAL[1],ss(-.1,-.8,g1)*.28)
        for k,x in((kA,np.mod(uA*NA,1)),(kT,np.mod(pl,1))):c=mix7(c,'0e3a18',k*np.maximum(ss(.82,.98,x),ss(.05,.0,x))*.75);c=mix7(c,PAL[2],k*ss(.45,.78,x)*ss(.90,.80,x)*.55)
        if VOL:am=kT*ss(.45,.85,n[:,2])*ss(.050,.036,ax_)*ss(.40,.43,p[:,1])*ss(.60,.56,p[:,1])
        else:am=kA*np.maximum(ss(.05,.55,n[:,2]-.35*n[:,1])*ss(.72,.55,uA),ss(.30,.62,uA)*ss(-.3,.3,n[:,1])*ss(.060,.030,ax_)*.6)
        c=mix7(c,PAL[3],am*.94);c=mix7(c,'c87a10',am*ss(.62,.95,np.mod(uA*NA if TOR else pl,1))*.70);c=mix7(c,'fff0a0',am*ss(.25,.55,np.mod(uA*NA if TOR else pl,1))*ss(.75,.6,np.mod(uA*NA if TOR else pl,1))*.35)
        tb=ss(-.02,.05,(q-BR7[1])@nz(BR7[2]-BR7[1]));ra=raios7(p,17. if VOL else 14.,4.,.050)*kB*(.35+.65*tb);c=mix7(c,'a8e03a',kB*tb*(.45+.35*ss(-.3,.8,g1)));c=mix7(c,'e8f04a',kB*tb*ss(.45,.95,(q-BR7[1])@nz(BR7[2]-BR7[1])/np.linalg.norm(BR7[2]-BR7[1]))*.55);ra=np.maximum(bolt7(q,BR7[1],BR7[2],RB[2],3,7),bolt7(q,CX,BR7[1],RB[1],5,5)*(1. if TOR else .55))*kB;c=mix7(c,'f6ee4a',ss(.0,.5,ra)*.55);c=mix7(c,'fffcb8',ss(.4,1.,ra)*.95)
        de,ue,_,_=rolou(q,ESPS,.003);ke=ss(.006,.0,de);c=mix7(c,'f4ea58',ke*ss(.25,.9,ue)*.90);de,ue,_,_=rolou(q,CRIS,.006);ke=ss(.008,.0,de)*kC;c=mix7(c,PAL[1],ke*ss(.5,.0,ue)*.3);c=mix7(c,'c8ec4a',ke*ss(.45,1.,ue)*.80)
        for a,b,c_,e in PER:
            for j_ in(b,c_):l=np.linalg.norm(q-j_,axis=1);c=mix7(c,'0e3a18',kP*ss(RP*2.2,RP*1.5,l)*ss(RP*1.0,RP*1.35,l)*.6);c=mix7(c,PAL[2],kP*ss(RP*1.4,RP*.9,l)*.5)
        # rosto: placas, boca e anel dos olhos
        ph7=(p-HP7)/HS7+HP7 if VOL else p;axh=np.abs(ph7[:,0])
        fc=kC*(ph7[:,2]>(.17 if VOL else .15));yl=.755 if VOL else 1.0;c=mix7(c,'1c5a22',fc*ss(.0045,.0012,np.abs(axh-(.020 if VOL else .010)-.55*np.maximum(ph7[:,1]-(yl-.10),0)*(.6 if VOL else .3)))*(ph7[:,1]>(.665 if VOL else .95))*.65);c=mix7(c,'1c5a22',fc*ss(.0040,.0012,np.abs(ph7[:,1]-((.662 if VOL else .945)+.5*axh)))*(axh<(.075 if VOL else .04))*.65)
        c=mix7(c,'3a1a08',fc*ss(.0050,.0015,np.abs(ph7[:,1]-(.583 if VOL else .905)-(0 if VOL else .10*(.30-ph7[:,2]))))*(ph7[:,2]>(.24 if VOL else .235))*.9);c=mix7(c,'f0e8c0',fc*ss(.022,.012,np.abs(ph7[:,1]-(.572 if VOL else .8935)))*(ph7[:,2]>(.262 if VOL else .285))*.55);c=mix7(c,'d8f060',kC*ss(.016,.006,od)*.55)
    if MON:
        ca=regm(p);l,f,w=madeira7(p,1. if ZEN else 1.25);wd=np.tile(hx(PAL[0]),(len(p),1));wd=mix7(wd,PAL[1],ss(.35,.75,w)*.38);wd=mix7(wd,PAL[2],ss(.62,.95,f)*.40+ss(.2,.95,n[:,1]*.7+n[:,2]*.5)*.38);wd=mix7(wd,PAL[1],l*.55+ss(.42,.12,f)*(.34 if ZEN else .48)+ss(.1,-.8,n[:,1])*.45)
        ra=ss(.010,.003,np.abs(ruido(p*V([1,.45,1]),9. if ZEN else 7.,21.)-.5))*ss(.55,.68,ruido(p,6.,2.));wd=mix7(wd,'4a1e0a',ra*.60)
        yo_,ro_=((.868,.036) if ZEN else (1.110,.020));esp7=ss(.0050 if ZEN else .0034,.0020 if ZEN else .0012,np.minimum(dlin(p[:,0]+(.020 if ZEN else 0),p[:,1],[espi_(0,yo_,ro_*.74,2.2,.4)]),np.abs(np.hypot(p[:,0]+(.020 if ZEN else 0),p[:,1]-yo_)-ro_)))*(p[:,2]>.05);wd=mix7(wd,'5a240c' if ZEN else 'fff0a0',esp7*.88)
        m=bocal(p);wd=mix7(wd,'4a1e0a',ss(.0040,.0,m)*(p[:,2]>.05)*.85);wd=mix7(wd,'3a1406',ss(.007 if ZEN else .012,.001,od)*(.85 if ZEN else .55))
        do=dob_(p);n1=ruido(p,24.,3.);pc=pal(('5e4022','b89868','e2cc9e'),np.clip(.42+.62*do+.30*(n1-.5)+.16*n[:,1]-.30*ss(.1,-.8,n[:,1]),0,1));pc=pc*(1-.45*ss(.022,.0,np.abs(p[:,1]-JOE)))[:,None]
        if AUR:
            for s_ in(-1,1):
                h=np.linalg.norm(p-BR7[s_][2],axis=1);b=BR7[s_][1];t=(p-b)@(BR7[s_][2]-b)/((BR7[s_][2]-b)@(BR7[s_][2]-b))*(np.linalg.norm(p-(b+BR7[s_][2])/2,axis=1)<.2);g=np.maximum(ss(.16,.06,h),ss(.45,1.05,t)*.9);wd=mix7(wd,'ffa81e',g*.80);wd=mix7(wd,'ffe070',ss(.105,.05,h)*ss(-.2,.9,n@nz(V([s_*.2,.5,1.])))*.75);wd=mix7(wd,'c8680c',ss(.0,-.004,np.abs(np.mod((p-BR7[s_][2])@MAOS[s_][2]/(.0205*1.45*.95),1)-.0)-.09)*ss(.10,.06,h)*.0)
            r=np.hypot(p[:,0],p[:,1]-.795);fr=(p[:,2]>.04)*(n[:,2]>.2);wd=mix7(wd,'ffc23a',ss(.115,.03,r)*fr*.92);wd=mix7(wd,'fff6b8',ss(.060,.0,r)*fr*.75);wd=mix7(wd,'c86a10',ss(.0045,.0015,np.abs(np.mod(r,.020)-.010))*ss(.082,.07,r)*fr*.75);wd=mix7(wd,'ffc850',ra*.55)
        c=wd*(1-ca)[:,None]+pc*ca[:,None]
    c=mix7(c,LIVO[3],ss(.0055,.0010,od)*.92*(p[:,2]>.02)*(p[:,1]>.3));return np.clip(c,0,1),z0,z0,z0
