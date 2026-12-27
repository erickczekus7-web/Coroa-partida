# peças de Carangax, Pirolin, Pirotek, Mogulão e Lumbraxa (roda dentro de extras3.py)
OM=Pc();FE=('3a3a44','7a7e8c','d0d6e0');LAT_=('5a3210','c07a24','ffd878');COB=('4a1c0c','a8522a','f0a06a');BAM=('5a3a12','b07a2c','e8bc60')
c_couro=lambda cs_=('24110a','5e3018','9a5c30'):lambda u,v,X:np.clip(pal(cs_,.36+.24*(ruido(X,14.)-.5)*2+.10*(ruido(X,60.,3.)-.5)*2)*(1.02+.14*(ruido(X,330.,5.)-.5)*2)[:,None]*(1-.16*ss(.022,.0,np.abs(ruido(X,34.,9.)-.5)))[:,None],0,1)
if CGX:
    for k in range(4):n_=15+2*k;s_,i=((-1,1)[k%2],1+k//2);NOVOS.append((f'rabo{k}a',1,ES(PER[i][0],s_),'pata',(s_,i,0)));NOVOS.append((f'rabo{k}b',n_,ES(PER[i][1],s_),'pata',(s_,i,1)))
    # foice de osso
    t_=np.linspace(0,1,7);ENC=lambda q:V([BR7[1][2]+(V(x)-V([.560,.640,.280]))*V([.80,.76,.9])+V([.055,-.045,.02]) for x in q]);IN=CubicSpline(t_,ENC([(.470,.960,.215),(.560,.880,.236),(.620,.780,.256),(.636,.660,.284),(.622,.530,.320),(.575,.390,.364),(.500,.270,.410)]));EX=CubicSpline(t_,ENC([(.472,.985,.214),(.660,.970,.222),(.800,.865,.244),(.850,.705,.274),(.822,.535,.312),(.710,.365,.362),(.494,.250,.412)]))
    def foice(u,v):
        a,b=IN(u),EX(u);ph=v*2*np.pi;x=np.cos(ph);x=np.sign(x)*np.abs(x)**.8;m=(a+b)/2;h=(b-a)/2;w=np.linalg.norm(h,axis=1);nn=nz(np.cross(h,IN(u,1)));e=.027*np.minimum(1,w/.05)**.8*(1-np.abs(x)**1.3)+.0006;se=1+.045*np.sin(u*64)*ss(.0,.8,-x)+.05*np.abs(np.sin(u*40))*ss(.3,1.,x);X=m+h*(x*se)[:,None]+nn*(np.sign(np.sin(ph))*e*np.abs(np.sin(ph))**.25)[:,None]
        fb=ruido(np.stack([x*9+u*3,u*5,0*u],1),2.);g=pal(('9a6a34','e0b878','fff0cc'),.30+.30*fb+.35*np.abs(x)**2);q_=np.abs(np.sin(u*17+2.6*np.sin(x*3.2+u*9)+x*2.));lin_=ss(.36,.12,q_)*ss(.82,.55,np.abs(x))*ss(.04,.14,u)*ss(.96,.86,u);g=g*(1-lin_*.85)[:,None]+hx('c8401c')*(lin_*.85)[:,None];ra=ss(.12,.02,np.abs(np.mod(u*22+x*2.2,1)-.5));return X,np.clip(g*(1-.28*ra*ss(.35,.9,np.abs(x)))[:,None]*(.86+.24*ruido(X,150.))[:,None],0,1)
    MD.add(*grade(foice,64,33,Wn(7)));c0_=BR7[1][2]
    pass
    for sx in(-1,1):MD.add(*tubo([V([sx*.030,.330,.275]),V([sx*.055,.335,.34]),V([sx*.095,.310,.39]),V([sx*.13,.265,.41])],lambda u:.0050*(1-u)+.0008,lambda u,v,X:pal(('8a1a0c','ff8a4a'),u),Wn(2),18,7))
    bolhas([((.30,.10,.42),.018),((-.30,.06,.46),.014),((-.62,.62,.10),.020),((.40,.86,-.10),.016),((-.10,.80,-.10),.013)])
if RAN and not VLD:
    # língua com ponta de dente
    WL_=lambda X:np.tile(.38*np.eye(NJ)[3]+.62*np.eye(NJ)[2],(len(X),1))
    LG=[V(q) for q in((0,.404,.180),(.004,.396,.300),(.012,.392,.370),(.010,.372,.440),(-.010,.335,.500),(-.030,.300,.540))]
    NOVOS.append(('lingua',2,LG[-1],'lingua',dict(d=[float(x) for x in nz(V([-.06,.02,1.]))],l=.50)));LN_=lambda X:np.tile(np.eye(NJ)[NJ-1],(len(X),1))  # osso da ponta: puxa a língua inteira
    WL9=lambda X:(lambda t:WL_(X)*(1-t)[:,None]+LN_(X)*t[:,None])(np.clip((X[:,2]-LG[0][2])/(LG[-1][2]-.03-LG[0][2]),0,1))
    MD.add(*tubo(LG,lambda u:.031*(1-.45*u)+.004*np.sin(u*14),lambda u,v,X:np.clip(pal(('b8304a','ee6a86','ffa8b4'),.25+.45*ruido(X,60.)+.3*np.abs(np.sin(v*2*np.pi)))*(1-.35*ss(.08,.0,np.abs(np.mod(v,1)-.25)))[:,None]*(.88+.2*ruido(X,190.))[:,None],0,1),WL9,46,21,.52))
    d_=nz(V([-.12,-.22,1.]));p0=LG[-1]-d_*.035
    MD.add(*tubo([p0,p0+d_*.030,p0+d_*.085+V([0,.006,0]),p0+d_*.150+V([0,.004,0]),p0+d_*.225+V([0,-.012,0])],lambda u:np.interp(u,[0,.10,.30,.62,1],[.006,.030,.036,.023,.0008]),lambda u,v,X:np.clip(pal(('8a6a3c','dcc090','fff6dc'),.30+.65*u+.25*(ruido(X,50.)-.5))*(1-.30*ss(.10,.02,np.abs(np.mod(v*9,1)-.5)))[:,None]*(.86+.22*ruido(X,160.))[:,None],0,1),LN_,26,21,.62))
    for s_ in(-1,1):b=p0+d_*.045+V([s_*.020,.004,0]);MD.add(*tubo([b,b+V([s_*.022,.010,.0])-d_*.010,b+V([s_*.034,.022,0])-d_*.034],con(.0125),gr('dcc090','fff6dc'),LN_,9,9))
    # chapéu de folha
    HL=V((0,.598,.046))
    def folhao(u,v):
        g=v*2*np.pi;r=u*.168*(1+.13*np.cos(g)**8*(np.cos(g)>0)*1.6+.05*np.sin(g*2)+.030*np.sin(g*9)*u);x=np.sin(g)*r*1.02;z=np.cos(g)*r*1.08;y=.052*(1-u**2.2)-.012*ss(.75,1.,u)*np.cos(g*2)+.004*np.cos(g*14)*u;X=HL+np.stack([x,y-z*.06,z],1);n_=np.abs(np.sin(np.arctan2(np.abs(x)+1e-6,z+.10)*7));ne=np.maximum(ss(.20,.05,n_)*ss(.1,.3,u),ss(.010,.004,np.abs(x)));return X,np.clip(pal(('1e5a14','4a9a1e','8ed03a'),.25+.22*ruido(X,20.)+.45*u)*(.90+.14*ruido(X,150.))[:,None]*(1-.30*ss(.90,1.,u))[:,None]+hx('d8f08a')*(ne*.70)[:,None],0,1)
    MB.add(*grade(folhao,17,61,Wn(2),fech=True));MB.add(*grade(lambda u,v:(lambda X,c:(X-V([0,.0075,0])*(1-.5*u)[:,None],c*.55))(*folhao(u,v)),17,61,Wn(2),fech=True))
    MD.add(*tubo([HL+V([0,.045,-.01]),HL+V([.006,.080,-.018]),HL+V([.028,.112,-.030])],lambda u:.0085*(1-.45*u),c_madeira(('3a4a14','6a8a2a','a8c050')),Wn(2),12,9))
    bolhas([((.33,.20,.24),.012),((-.34,.14,.20),.015),((.30,.66,-.10),.013)])
if GNO or MON or NV9:
    KG=1. if NV9 else HR[0]/.172 if PI else HR[0]/.150
    def peliça(ps,nn_,W,n,l=.030,lg=.0085,cs0=('b89060','e0c498'),cs1=('f0dcb4','fff4dc'),cai=.12):  # gola/punho de pelo: ps(t)->ponto, nn_(t)->para fora, caimento
        n=int(n*FR**.7)+24;t=rng.random(n);Q=[(ps(a),nn_(a)) for a in t];p=V([q[0] for q in Q])+rng.normal(0,.0045,(n,3));o=nz(V([q[1] for q in Q]));mechas(p,o,nz(o+V([0,-.55,0])+rng.normal(0,.35,(n,3))),l*rng.uniform(.65,1.25,n),lg*rng.uniform(.8,1.3,n)*ESPES**.6,.35+0*t,pal(cs0,rng.random(n)),pal(cs1,rng.random(n)),W(p),.82+.2*rng.random(n),seg=3,junta=9,cai=cai,sol=.12)
    def anelp(c,ax,r1,r2,W,n,**k):  # anel de pelo em volta de um eixo
        c=V(c,float);ax=nz(V(ax,float));a=nz(np.cross(ax,V([.12,.1,1.])));b=np.cross(ax,a);d_=lambda t:a*np.cos(t*6.283)+b*np.sin(t*6.283);peliça(lambda t:c+a*np.cos(t*6.283)*r1+b*np.sin(t*6.283)*r2,d_,W,n,**k)
    def engr(c,nn,r,W,cs_=LAT_,d=9):  # engrenagem
        c=V(c,float);nn=nz(V(nn,float));a=nz(np.cross([.1,1,.05],nn));b=np.cross(nn,a);U=V([0,.22,.28,.30,.62,.66,.92,1.,1.,0]);H=V([.30,.30,.12,.30,.30,.12,.12,.10,-.10,-.10])
        def f(u,v):g=v*2*np.pi;x=u*(len(U)-1);R_=np.interp(x,range(len(U)),U);h=np.interp(x,range(len(U)),H)*r;de=1+.20*ss(-.25,.25,np.sin(g*d))*ss(.80,.95,R_);X=c+nn*h[:,None]+(a*np.cos(g)[:,None]+b*np.sin(g)[:,None])*(R_*r*de)[:,None];return X,np.clip(pal(cs_,.25+.55*ruido(X,70.)+.25*(h>.2*r))*(1-.65*(R_<.18))[:,None],0,1)
        OM.add(*grade(f,20 if DET>.5 else 12,d*6+1 if DET>.5 else d*4+1,W))
    def toro(c,nn,R_,r_,W,cs_,alvo=None,ach=1.):c=V(c,float);nn=nz(V(nn,float));a=nz(np.cross([.05,1,.05],nn));b=np.cross(nn,a);(alvo or OM).add(*tubo([c+(a*np.cos(g)+b*np.sin(g))*R_ for g in np.linspace(0,2*np.pi,25)],lambda u:r_+0*u,lambda u,v,X:np.clip(pal(cs_,.35+.45*ruido(X,60.)+.35*np.cos(v*6.283)),0,1),W,(73 if NV9 else 37) if DET>.9 else 37 if DET>.5 else 22,13 if NV9 and DET>.9 else 9,ach))
    def bola(c,r_,W,cs_,alvo=None,esc=(1,1,1),R=np.eye(3)):(alvo or MD).add(*esf(c,V(esc)*r_,lambda X,q:np.clip(pal(cs_,.30+.35*q[:,1]+.45*(ruido(X,34.)-.2))*(.84+.26*ruido(X,150.))[:,None],0,1),W,14,19,R=R))
if GNO:
    # óculos: aro grosso, rebites, ponte e tira de couro
    r_o=max(OE[0],OE[1])*1.16
    for s_ in(-1,1):
        o_=ES(OD,s_);c_=ES(OLHO,s_)+o_*RO_*(.92 if PI else 1.02);toro(c_,o_,r_o,.0100*KG,2,COB);toro(c_+o_*.007*KG,o_,r_o*.86,.0052*KG,2,LAT_);a=nz(np.cross([.05,1,.05],o_));b=np.cross(o_,a)
        for k in range(6):g=k*1.047+.3;bola(c_+(a*np.cos(g)+b*np.sin(g))*r_o+o_*.0085*KG,.0036*KG,2,LAT_,OM)
        MD.add(*tubo([c_-o_*.030*KG,c_-o_*.012*KG,c_+o_*.002],lambda u:r_o*1.04+0*u,c_couro(),2,6,25))
    pa_,pb_=[ES(OLHO,s_)+ES(OD,s_)*RO_*1.0-V([s_*r_o*.96,0,0]) for s_ in(-1,1)];pa_,pb_=ES(OLHO,-1)+ES(OD,-1)*RO_+V([r_o*.90,0,0]),V(OLHO)+OD*RO_-V([r_o*.90,0,0]);OM.add(*tubo([pa_,(pa_+pb_)/2+V([0,.006,.008])*KG,pb_],lambda u:.0062*KG+0*u,lambda u,v,X:pal(COB,.4+.5*ruido(X,50.)),2,9,9))
    s_real=sdf;sdf=lambda p:elip(p.astype('f4'),HC,V(HR)*1.0).astype('f4')
    veste(V([0,OLHO[1]-.020*KG,HC[2]]),V([0,OLHO[1]+.020*KG,HC[2]]),0,1,38 if PI else 40,322 if PI else 320,.010*KG,c_couro(),2,nu=6,nv=49,rmax=.4,borda=.004);sdf=s_real
    # chapéu
    def gorro(pts,aba,W=2,cs_=('2e140a','7a3c1c','b8683a'),dob=0.,remendo=1):
        q=V(pts,float);t=np.linspace(0,1,len(q));C_=CubicSpline(t,q[:,:3]);R_=lambda u:np.maximum(np.interp(u,t,q[:,3]),.0012);na=.30 if aba else 0.
        def f(u,v):
            g=v*2*np.pi;w=np.clip((u-na)/(1-na),0,1);T_=nz(C_(w,1));m=ss(.25,.0,w)[:,None];T_=nz(T_*(1-m)+V([0,1.,0])*m+1e-9);e1=nz(np.cross(T_,V([0,.12,1.])));e2=np.cross(e1,T_);r=R_(w)*(1+dob*np.sin(w*34+1.2*np.sin(g+w*4))*ss(.18,.45,w)+.02*np.sin(g*3+w*9));X=C_(w)+(np.cos(g)*r)[:,None]*e1+(np.sin(g)*r)[:,None]*-e2
            if aba:k=np.clip(1-u/na,0,1);ro=aba[0]*k;o=np.cos(g)[:,None]*e1-np.sin(g)[:,None]*e2;sob=aba[1]*np.sin(g*2+aba[2])+aba[3];X=X+(u<na)[:,None]*(o*(ro)[:,None]*(1+.06*np.sin(g*5)-(aba[5] if len(aba)>5 else 0)*np.maximum(o[:,2],0)**2)[:,None]+V([0,1.,0])*(k**1.6*sob+k*(aba[4] if len(aba)>4 else 0)*np.maximum(o[:,2],-.4))[:,None])
            n_=ruido(X,24.);g_=c_couro(cs_)(u,v,X)*(.82+.30*n_)[:,None]
            if remendo:co=ss(.035,.018,np.abs(np.mod(v+.12*np.sin(w*5),1)-.36))*ss(.10,.2,w)*ss(.9,.75,w);g_=g_*(1-.55*co*(np.abs(np.mod(w*26,1)-.5)<.32))[:,None]
            return X,np.clip(g_*(1-.30*ss(.05,.0,u))[:,None],0,1)
        (MB if aba else MD).add(*grade(f,50 if DET>.5 else 30,49 if DET>.5 else 33,W,fech=True));return lambda w,v,k=0.:f(V([na+(1-na)*w]) if k==0 else V([na*(1-k)]),V([v]))[0][0]
    # cabelo
    def cabelo(n,raiz,direc,l,lg,cs0=('3c8ad0','6ab8e8'),cs1=('8ad4f4','c8f2ff'),lift=.30,W=None,cai=.14):
        n=int(n*FR**.7)+30;T=[raiz(rng.random(),rng.random()) for _ in range(n)];p=V([x[0] for x in T]);o=nz(V([x[1] for x in T]));d=nz(V([direc(q) for q in p])+rng.normal(0,.10,(n,3)));d=nz(d-o*(d*o).sum(1,keepdims=True)*.6);mechas(p,o,d,l*rng.uniform(.6,1.2,n),lg*rng.uniform(.8,1.3,n)*ESPES**.65,lift*rng.uniform(.5,1.4,n),pal(cs0,rng.random(n)),pal(cs1,rng.random(n)),(W or Wn(2))(p),.80+.22*rng.random(n),seg=4,junta=16,cai=cai,sol=.09)
    cr_=lambda g,h,f=1.02:(lambda q:(HC+HR*q*f,q/HR))(V([np.sin(g)*np.cos(h),np.sin(h),np.cos(g)*np.cos(h)]))
    AZC=('4a9ad8','7cc4ee','b8ecfc')
    def mecha_g(pts,r_,W=2,cs_=AZC,ach=.45):MD.add(*tubo(pts,lambda u:r_*np.sin(np.pi*np.clip(.16+.84*u,0,1))**.75+.0008,lambda u,v,X:np.clip(pal(cs_,.10+.75*u+.35*(ruido(X,30.)-.5))*(.74+.32*np.abs(np.sin(v*np.pi*5+u*3)))[:,None],0,1),W,20,17,ach))
    # canhões
    def canhao(a,b,r,W,PI=PI):
        a,b=V(a,float),V(b,float);d=nz(b-a);L_=np.linalg.norm(b-a);e1=nz(np.cross(d,V([.1,1,0])));e2=np.cross(e1,d)
        if PI:U=[0,.02,.10,.105,.36,.365,.37,.62,.625,.63,.86,.865,.95,1.];R_=[.3,.80,.86,1.30,1.30,1.30,1.08,1.08,1.08,.90,.90,1.02,1.02,1.0]
        elif ESP=='pirotek':U=[0,.02,.06,.10,.12,.30,.55,.80,.82,.84,.92,.96,1.];R_=[.2,.70,.82,.84,.80,.84,.90,.96,1.18,1.22,1.20,1.30,1.28]
        else:U=[0,.02,.05,.10,.12,.5,.82,.84,.94,1.];R_=[.3,.80,.92,.94,.90,.95,1.0,1.10,1.14,1.12]
        rf=lambda u:np.interp(u,U,R_)*r;nb=9 if PI else 11;BC=BAM if not PI else ('4a4a14','8a8a30','c8b860')
        def f(u,v):
            g=v*2*np.pi;gom=np.abs(np.sin(g*nb/2));X=a+np.outer(u*L_,d)+((np.cos(g)*rf(u))[:,None]*e1+(np.sin(g)*rf(u))[:,None]*e2)*(.965+.035*gom**.5)[:,None];fb=ruido(np.stack([np.cos(g)*30,np.sin(g)*30,u*5],1),1.);c_=pal(BC,.26+.34*fb+.28*gom)*(.60+.45*gom**.35)[:,None]*(.86+.24*ruido(X,150.))[:,None];no=ss(.012,.003,np.abs(np.mod(u*5.3+.13*np.floor(v*nb),1)-.5)*.2);c_=c_*(1-.32*no)[:,None]
            if ESP=='pirotek':k=ss(.79,.80,u);c_=c_*(1-k)[:,None]+pal(COB,.25+.5*ruido(X,40.)+.2*ruido(X,140.))*k[:,None]
            return X,np.clip(c_,0,1)
        MD.add(*grade(f,60 if DET>.5 else 30,49 if DET>.5 else 27,W))
        rb=R_[-1]*r;boca=a+d*L_
        MD.add(*grade(lambda u,v:(lambda g,R2,z:(boca+np.outer(z,d)+(np.cos(g)*R2)[:,None]*e1+(np.sin(g)*R2)[:,None]*e2,pal(('6a3a18','2a120a','0c0504','2a0c04'),u*1.)*(1+0*u)[:,None]))(v*2*np.pi,np.interp(u,[0,.12,.2,1],[1.,.94,.70,.62])*rb,np.interp(u,[0,.12,.2,1],[0,.006,.0,-.16*L_/.5])),14,37,W));MD.add(*esf(boca-d*.155*L_/.5,(rb*.70,)*3,lambda X,q:np.tile(hx('160805'),(len(X),1)),W,8,13))
        for t,k in(((.12,1.),(.37,1.),(.62,1.),(.94,1.)) if PI else ((.12,1.),(.33,1.),(.56,1.),(.80,1.05),(.97,1.)) if ESP=='pirotek' else ((.10,1.),(.40,1.),(.72,1.),(.97,1.))):
            toro(a+d*L_*t,d,rf(t)*1.035,r*.115,W,COB if not PI else LAT_,ach=1.)
            for j_ in range(8):g=j_*.785+t*3;o=e1*np.cos(g)+e2*np.sin(g);bola(a+d*L_*t+o*rf(t)*1.13,r*.075,W,LAT_,OM)
        return a,d,L_,e1,e2,rf
    ARM=[canhao(a,b,r,w) for a,b,r,w in CANH]
    # coletes, cintos e botas
    s_real=sdf;sdf=lambda p:(lambda q:tronco_(np.concatenate([np.abs(q[...,:1]),q[...,1:]],-1)))(p.astype('f4')).astype('f4')
    TX=TR[0][1][0]
    if PI:ya,yb,off,ab=CIN+.022,.480,.014,24
    elif PK:ya,yb,off,ab=.520,.800,.016,34
    else:ya,yb,off,ab=.440,.830,.018,40
    CV=('24110a','5e3018','8e5630');co_=c_couro(CV);zc=0. if not MG else .02
    veste((0,ya,zc),(0,yb,zc),0,1,ab,360-ab,off,lambda u,v,X:np.clip(co_(u,v,X)*(1-.45*ss(.010,.004,np.abs(np.minimum(v,1-v)-.035)))[:,None]*(1-.35*ss(.03,.01,np.abs(np.mod(v*5+.1,1)-.5)))[:,None],0,1),1,nu=22,nv=57,rmax=TX*1.02,borda=.006,on=lambda u,v:.006*np.sin(v*31+u*4)*np.sin(np.pi*u))
    fv=veste((0,ya,zc),(0,yb,zc),0,1,ab,360-ab,off+.004,co_,1,rmax=TX*1.02,ret=1)
    pv_=lambda u,v:fv(V([float(u)]),V([float(v)]))[0][0]
    for v0 in(.022,.978):peliça(lambda t,v0=v0:pv_(.04+.92*t,v0),lambda t,v0=v0:nz(pv_(.04+.92*t,v0)*V([1,0,1])),Wn(1),190 if not MG else 260,l=.024 if PI else .030,lg=.0085)
    peliça(lambda t:pv_(.965,.03+.94*t)+V([0,.004,0]),lambda t:nz(pv_(.965,.03+.94*t)*V([1,0,1])+V([0,.05,0])),Wn(1),420 if not MG else 620,l=.028 if PI else .036,lg=.0090);peliça(lambda t:pv_(.03,.03+.94*t),lambda t:nz(pv_(.03,.03+.94*t)*V([1,0,1])+V([0,-.05,0])),Wn(1),260,l=.022,lg=.0085)
    # cinto e fivela
    c_cin=c_couro(('1c0c08','4a2412','7a4a28'));hc_=.020 if PI else .024 if PK else .034;veste((0,CIN-hc_,zc*.8),(0,CIN+hc_,zc*.8),0,1,0,360,.012,c_cin,1,nu=9,nv=57,rmax=.4,borda=.005)
    def pf(y,x=0.):
        for f_ in np.linspace(1,.0,21):
            zs=np.linspace(.40,0,300);d_=sdf(np.stack([x*f_+0*zs,y+0*zs,zs],1));k=np.nonzero(d_<0)[0]
            if len(k):return V([x*f_,y,zs[k[0]]])
        return V([0,y,.1])
    engr(pf(CIN)+V([0,0,.014]),(0,.0,1),.030 if PI else .034 if PK else .044,1);engr(pf(CIN,.072 if PI else .085 if PK else .13)+V([0,0,.013]),(.5,0,1),.015 if PI else .017 if PK else .022,1)
    # correia atravessada no peito
    P1=[];x0,x1=(TX*.72,-TX*.66)
    for t in np.linspace(0,1,9):x=x0+(x1-x0)*t;y=yb-.022-(yb-ya-.010)*t;P1.append(pf(y,x)+V([0,0,.006]))
    def tira(P_,w,W=1,cs_=None):  # tira chata de couro
        C_=CubicSpline(np.linspace(0,1,len(P_)),V(P_))
        def f(u,v):X=C_(u);T_=nz(C_(u,1));o=nz(X*V([1,0,1]));l=nz(np.cross(T_,o));ph=v*2*np.pi;return X+(np.cos(ph)*w)[:,None]*l+(np.sin(ph)*w*.28)[:,None]*o,np.clip((cs_ or c_couro(('2a140c','70401f','a8703c')))(u,v,X)*(1-.45*ss(.10,.03,np.abs(np.abs(np.cos(ph))-.80)))[:,None],0,1)
        MD.add(*grade(f,30,17,W))
    tira(P1,.013 if PI else .015 if PK else .022);bf=P1[4]+V([0,0,.008]);toro(bf,(0,.1,1),.016*(1 if not MG else 1.5),.0042*(1 if not MG else 1.4),1,LAT_)
    if PK or MG:tira([q*V([-1,1,1]) for q in P1],.015 if PK else .022)
    sdf=s_real
    # punhos de pelo/couro, gola das botas, fivelas
    for s_ in(-1,1):
        a,b,c=BR7[s_];b5=5 if s_<0 else 7;d=nz(c-b);b9=9 if s_<0 else 11;j0=ES(PN[1],s_);j1=ES(PN[2],s_);dj=nz(j1-j0);rj=PR_[3]*(1.24 if PI else 1.18)
        cp=j0+dj*((j0[1]-JOE)/max(-dj[1],1e-3));s2=sdf;sdf=lambda p,s_=s_:perna_((p*V([s_,1,1])).astype('f4')).astype('f4');veste(cp+dj*.010,cp-dj*.034,0,1,0,360,.010,c_couro(('24110a','6a3a20','a06a3c')),b9,nu=9,nv=31,rmax=rj*1.8,borda=.005);veste(cp+dj*.050,cp+dj*.072,0,1,0,360,.0085,c_cin,b9,nu=6,nv=31,rmax=rj*1.8,borda=.004);sdf=s2
        rr_=rj*1.18;anelp(cp-dj*.028,-dj,rr_,rr_,Wn(b9),230 if not MG else 330,l=.030 if PI else .036,lg=.0095);engr(cp+dj*.060+V([s_*.35,0,.94])*rr_*1.05,(s_*.35,0,1),.013*(1 if not MG else 1.5),b9)
        s2=sdf;sdf=lambda p,s_=s_:braco_(p.astype('f4'),s_).astype('f4');La=np.linalg.norm(c-b);t0,t1=(.46,.72) if PI else (.42,.86);veste(b,c,t0,t1,0,360,.009,c_couro() if PI else c_faixa(('2a140c','70401f','a8703c'),4. if PK else 5.),b5,nu=16,nv=31,rmax=BRR[2]*1.5,borda=.005);sdf=s2
        toro(b+(c-b)*(t0+.03),d,BRR[3]*(1.22 if PI else 1.42),.0050,b5,LAT_)
        if not PI:
            u_=nz(b-a);cs7=a+u_*BRR[0]*.18;e1_=nz(np.cross(u_,V([.12,.1,1.])));e2_=np.cross(u_,e1_)
            def om_(t,cs7=cs7,e1_=e1_,e2_=e2_,s_=s_):
                g=t*6.283;o=e1_*np.cos(g)+e2_*np.sin(g);R_=np.linspace(.02,.30,141);d_=braco_((cs7+o*R_[:,None]).astype('f4'),s_);k=np.nonzero(d_>0)[0];return cs7+o*(R_[k[0]] if len(k) else .2)
            toro_=[om_(t) for t in np.linspace(0,1,25)];MD.add(*tubo(toro_,lambda u:.013+0*u,c_couro(),1,37,9));peliça(om_,lambda t:nz(om_(t)-cs7),Wn(1),420 if MG else 320,l=.044 if MG else .034,lg=.0105)
        if MG:anelp(b+(c-b)*t0,-d,BRR[2]*1.02,BRR[2]*1.02,Wn(b5),260,l=.036,lg=.0095)
    if PI:
        for s_ in(-1,1):a,b,c=BR7[s_];anelp(a*.96+b*.04,b-a,.050,.050,Wn(4 if s_<0 else 6),240,l=.026,lg=.0085)
        gp=gorro([(0,.742,.012,.176),(0,.800,.004,.158),(-.010,.875,-.012,.128),(-.030,.945,-.034,.092),(-.072,1.000,-.052,.062),(-.130,1.020,-.060,.044),(-.178,.992,-.058,.030),(-.212,.985,-.050,.018),(-.238,1.010,-.045,.003)],(.124,.034,.6,-.004,.125,.42),dob=.055)
        for w,v,r_ in((.17,.84,.028),(.33,.72,.020),(.13,.62,.020)):q=gp(w,v);q0=V([0,q[1]-.02,.0]);engr(q+nz(q-q0)*.004,q-q0,r_,2)
        tira([gp(.15,v)*V([1.02,1,1.03]) for v in np.linspace(0,1,17)],.014,2);q=gp(.15,.82);toro(q+V([0,0,.012]),(0,.1,1),.018,.0044,2,LAT_)
        fr=lambda a,b:cr_((a-.5)*2.3,.46+.16*b,1.02);cabelo(520,fr,lambda q:V([q[0]*3.2+.25,-.62,.40]),.040,.0150,lift=.55)
        cabelo(420,lambda a,b:cr_((1 if a<.5 else -1)*(1.35+1.7*abs(a-.5)*2),.42*b-.05,1.02),lambda q:V([q[0]*2.4,-.9,q[2]*1.5]),.085,.0150)
        rf_=np.random.default_rng(8)
        for k in range(17):
            a=-1.25+2.5*k/16+rf_.normal(0,.05);l=rf_.uniform(.060,.098)*(1 if abs(a)>.75 or abs(a)<.14 else .74);dx=(.030 if a>-.25 else -.034)+rf_.normal(0,.014)+a*.012;b,o=cr_(a,.43+rf_.normal(0,.03),1.0);o=nz(o);t_=nz(np.cross([0,1,0],o));g_=rf_.uniform(.010,.030);mecha_g([b,b+o*(.018+g_*.5)+t_*dx*.3+V([0,-l*.20,0]),b+o*(.022+g_)+t_*dx*.9+V([0,-l*.58,0]),b+o*(.016+g_*1.3)+t_*dx*1.9+V([0,-l,0])],rf_.uniform(.0150,.0215),2,AZC,.55)
        for x,l,dx,rr_ in((.036,.150,-.004,.0130),(.052,.205,.026,.0195),(.071,.178,.052,.0170),(.086,.215,.050,.0150),(.101,.152,.078,.0145)):  # mecha rebelde por cima da aba
            l=l*.76;z0=.150-.5*x*x;mecha_g([V([x,.728,z0+.020]),V([x,.745,z0+.074]),V([x+dx*.08,.745+l*.30,z0+.120]),V([x+dx*.35,.745+l*.62,z0+.134]),V([x+dx*.95,.745+l*.90,z0+.112]),V([x+dx*1.55,.745+l*.90,z0+.118])],rr_,2,AZC,.60)
        for k in range(12):  # pontas para fora nos lados e atrás
            a=(1 if k%2 else -1)*(1.50+.25*(k//2));l=rf_.uniform(.080,.120);b,o=cr_(a,.20+rf_.normal(0,.08),1.0);o=nz(o);mecha_g([b,b+o*.026+V([0,-l*.35,0]),b+o*.040+V([0,-l*.75,0]),b+o*.070+V([0,-l*.98,0])],.0200,2,AZC,.5)
        # bolsa e ferramentas
        BG_=V((-.222,.262,-.035))
        def fb_(q):q=np.sign(q)*np.abs(q)**.72;return q
        MD.add(*esf(BG_,(.080,.086,.100),lambda X,q:np.clip(c_couro()(q[:,1]*.5+.5,q[:,0]*.5+.5,X)*(1-.5*ss(.05,.01,np.abs(q[:,1]-.18+.2*np.abs(q[:,2]))))[:,None],0,1),Wn(1),22,29,fn=fb_));MD.add(*esf(BG_+V([-.014,.040,0]),(.076,.054,.108),lambda X,q:c_couro(('341a0e','7a4420','b47844'))(q[:,1]*.5+.5,q[:,0]*.5+.5,X),Wn(1),14,25,fn=fb_));engr(BG_+V([-.092,.010,.0]),(-1,.1,.1),.026,1);engr(BG_+V([-.030,-.030,.100]),(-.3,0,1),.020,1);tira([BG_+V([.03,.05,.03]),V([-.130,.345,.060]),V([-.110,.352,.090])],.009)
        for k,(x,z,l,tp) in enumerate(((-.030,-.062,.170,0),(.000,-.030,.215,0),(-.034,.012,.175,1),(.004,.046,.150,2),(-.030,.066,.125,2))):
            b=BG_+V([x,.050,z]);d=nz(V([-.50+.07*k,1.,-.16+.09*k]));tp_=b+d*l;OM.add(*tubo([b,b+d*l*.5,tp_],lambda u:.0082+0*u if tp<2 else .0105+0*u,lambda u,v,X:pal(FE if tp<2 else ('4a2412','8a5028','c88a50'),.35+.45*ruido(X,40.)+.2*np.cos(v*6.28)),1,10,9))
            if tp==0:a=nz(np.cross(d,V([0,0,1.])));OM.add(*tubo([tp_+d*.020+(a*np.cos(g)+d*np.sin(g))*.0220 for g in np.linspace(2.3,7.1,11)],lambda u:.0100*(1-.25*np.abs(u-.5)*2),lambda u,v,X:pal(FE,.45+.4*np.cos(v*6.28)),1,18,9))
            elif tp==1:bola(tp_,.013,1,('8a5a2c','d8a860','ffe0a0'),MD)
            else:OM.add(*tubo([tp_,tp_+d*.030,tp_+d*.075],con(.0120),gr('7a7e8c','f0f4fa'),1,9,9))
        a,d,L_,e1,e2,rf=ARM[0];q=a+d*L_*.30+V([0,.066,0]);OM.add(*tubo([q-d*.035,q+d*.035],lambda u:.0125+.003*np.sin(u*20),lambda u,v,X:pal(COB,.3+.5*ruido(X,50.)),7,14,11));OM.add(*tubo([q-V([0,.025,0]),q],lambda u:.0085+0*u,lambda u,v,X:pal(COB,.4+.0*u),7,6,9))
    def osso_(a,b,r_,W):
        a,b=V(a,float),V(b,float);d=nz(b-a);l=nz(np.cross(d,V([.2,.1,1.])));OS=('a08858','e4d4a8','fff8e0');MD.add(*tubo([a,a*.5+b*.5,b],lambda u:r_*(.72+.5*(2*u-1)**2),lambda u,v,X:pal(OS,.4+.5*ruido(X,40.)),W,12,11));[bola(q+l*s*r_*.85+dd*r_*.3,r_*1.05,W,OS) for q,dd in((a,-d),(b,d)) for s in(-1,1)]
    if PK or MG:
        m_=MG;Y0=.690 if PK else .690;Z0=-.215 if PK else -.300;S_=(.190,.205,.115) if PK else (.305,.275,.175)
        MD.add(*esf((0,Y0,Z0),S_,lambda X,q:np.clip(c_couro(('24130c','56301a','8a5832'))(q[:,1]*.5+.5,q[:,0]*.5+.5,X)*(1-.45*ss(.05,.015,np.abs(np.mod(q[:,1]*2.6,1)-.5)))[:,None],0,1),Wn(1),30,41,fn=lambda q:np.sign(q)*np.abs(q)**.70*(1+.05*np.sin(q[:,1:2]*9)*np.cos(q[:,0:1]*7))))
        MD.add(*esf((0,Y0+S_[1]*.72,Z0-.004),(S_[0]*1.06,S_[1]*.42,S_[2]*1.10),lambda X,q:c_couro(('30180e','703e20','aa6e3c'))(q[:,1]*.5+.5,q[:,0]*.5+.5,X),Wn(1),16,33,fn=lambda q:np.sign(q)*np.abs(q)**.72))
        for s_ in(-1,1):toro((s_*S_[0]*.45,Y0+.02,Z0-S_[2]*1.02),(0,0,-1),.018,.0045,1,LAT_);MD.add(*tubo([V([s_*S_[0]*.45,Y0+S_[1]*.95,Z0-S_[2]*.7]),V([s_*S_[0]*.45,Y0+S_[1]*.45,Z0-S_[2]*1.10]),V([s_*S_[0]*.45,Y0-S_[1]*.6,Z0-S_[2]*1.04])],lambda u:.0135+0*u,c_couro(('1c0c08','4a2412','7a4a28')),1,16,11,.35))
        rr2=np.random.default_rng(4)
        for k in range(24 if PK else 20):  # trouxas, cabaças e bugigangas
            g=np.pi+rr2.uniform(-1.6,1.6);y=Y0+S_[1]*rr2.uniform(-.85,.80);b=V([np.sin(g)*S_[0]*1.05,y,Z0+np.cos(g)*S_[2]*1.05]);r_=rr2.uniform(.024,.046)*(1 if PK else 1.35);bola(b,r_,1,[('3a2010','8a5630','c89058'),('4a3018','9a6a3a','d8a868'),('2a2018','6a4a30','a07a50')][k%3],esc=(1,rr2.uniform(.85,1.35),1));toro(b+V([0,r_*.95,0]),(0,1,0),r_*.35,r_*.14,1,('6a4a28','c8a060','f0d898'),MD)
        for k in range(5):g=np.pi+rr2.uniform(-1.4,1.4);b=V([np.sin(g)*S_[0]*1.12,Y0-S_[1]*rr2.uniform(.1,.9),Z0+np.cos(g)*S_[2]*1.12]);MD.add(*tubo([b,b+V([.004,-.05,0]),b+V([-.004,-.10,0])],lambda u:.0032+0*u,gr('6a4426','c89850'),1,8,6));cristal(b+V([-.004,-.095,0]),(0,-1,0),.045,.0095,1,('0e5a5a','2ac0b8','b0fff0'))
        for q,nn,r_ in(((S_[0]*.75,Y0+.06,Z0-S_[2]*.86),(.6,.1,-1),.030),((-S_[0]*.55,Y0-.05,Z0-S_[2]*1.05),(-.2,0,-1),.024)):engr(q,nn,r_*(1 if PK else 1.3),1)
    if PK:
        PZN.update({1:qz(('x',15.)),2:qz(('x',-13.)),8:qz(('x',-15.),('z',-11.)),9:qz(('z',9.),('x',3.)),10:qz(('x',-24.),('z',12.)),11:qz(('x',14.),('z',-10.))})
        gp=gorro([(0,.965,.076,.106),(0,1.010,.070,.100),(.002,1.075,.058,.083),(.012,1.145,.040,.062),(.034,1.205,.020,.045),(.074,1.240,.004,.032),(.112,1.232,-.002,.022),(.130,1.200,.000,.013),(.128,1.170,.004,.002)],None,cs_=('34120a','8a3c20','c46a40'),dob=.04)
        toro((0,.972,.077),(0,1,0),.106,.0095,2,('2a140c','70401f','a8703c'),MD)
        cabelo(460,lambda a,b:cr_((a-.5)*2.5,.44+.16*b,1.03),lambda q:V([q[0]*7.,-.55,.35]),.050,.0125,lift=.60);cabelo(420,lambda a,b:cr_((1 if a<.5 else -1)*(1.35+1.75*abs(a-.5)*2),.40*b,1.02),lambda q:V([q[0]*6.,-.8,(q[2]-.08)*5.]),.062,.0125)
        for s_ in(-1,1):e=ES(ORE[0],s_);cabelo(60,lambda a,b:(e+V([s_*.01,-.02*a,.01*b]),V([s_,.0,.2])),lambda q:V([s_*.9,-.7,-.2]),.060,.0130,lift=.3)
        osso_((.130,.88,-.215),(.265,1.085,-.250),.030,1);osso_((.215,.62,-.235),(.255,.470,-.245),.018,1);osso_((-.205,.62,-.240),(-.235,.470,-.250),.018,1)
        MD.add(*tubo([V([-.165,.915,-.205]),V([0,.945,-.225]),V([.150,.915,-.205])],lambda u:.056*(1+.03*np.sin(u*40)),lambda u,v,X:c_couro(('3a2414','8a5c34','c8925c'))(u,v,X)*(.75+.3*np.abs(np.sin(v*12)))[:,None],1,18,21))
        # tanga de couro com franja de pelo
        for g0,g1,l in((-42,42,.185),(48,140,.130),(140,220,.170),(220,312,.130)):pano([(.505,.128,0),(.455,.146,.004),(.505-l,.172,.010)],g0,g1,c_couro(('2a150c','64381e','9a6236')),lambda X:quad_(X),.30,3,5,.018,12,25,int(g1),0.,.86)if 0 else MB.add(*grade(lambda u,v,g0=g0,g1=g1,l=l:(lambda g,uu:(lambda X:(X,np.clip(c_couro(('2a150c','64381e','9a6236'))(u,v,X)*(1-.4*ss(.93,1.,u))[:,None],0,1)))(np.stack([np.sin(g)*(.130+.050*uu),.500-uu*l,np.cos(g)*(.108+.050*uu)+.004],1)))(np.radians(g0+(g1-g0)*v),u*(1-.30*np.abs(np.mod(v*2.,1)-.5)*2*ss(.4,1,u))),14,21,Wn(1),fech=False))
        n=int(420*FR**.7)+40;g=rng.random(n)*6.283;p=np.stack([np.sin(g)*.178,.352+.030*np.abs(np.sin(g))+rng.normal(0,.006,n)-.030*(np.cos(g)>.7),np.cos(g)*.154+.004],1);o=nz(p*V([1,0,1]));mechas(p,o,nz(o*.4+V([0,-1,0])+rng.normal(0,.2,(n,3))),.034*rng.uniform(.7,1.3,n),.0095*ESPES**.6+0*g,.2+0*g,pal(('8a6238','c09a68'),rng.random(n)),pal(('d8b888','f4e0b8'),rng.random(n)),Wn(1)(p),.9+0*g,seg=3)
        osso_((.050,.455,.142),(.070,.365,.165),.0105,1)
        a,d,L_,e1,e2,rf=ARM[0]
        for t,s_ in((.30,1),(.58,-1)):  # canos, manômetro e mangueira
            q=a+d*L_*t+V([0,rf(t)*1.1,0]);OM.add(*tubo([q,q+V([0,.030,0])],lambda u:.0100+0*u,lambda u,v,X:pal(COB,.4+.4*ruido(X,40.)),1,6,9));toro(q+V([0,.046,.0]),nz(-d+V([0,.8,0])),.022,.0060,1,LAT_);bola(q+V([0,.046,0]),.019,1,('b8a888','f0e8d0','ffffff'),MD)
        s2_=V([-1,0,0]);hs=[a+d*L_*.86-e1*0+nz(np.cross(d,[0,1,0]))*rf(.86)*k_ for k_ in(1.05,)][0];l_=nz(np.cross(d,[0,1,0]));MD.add(*tubo([a+d*L_*.85+l_*rf(.85),a+d*L_*.74+l_*rf(.7)*1.75+V([0,-.01,0]),a+d*L_*.52+l_*rf(.5)*1.80,a+d*L_*.40+l_*rf(.4)],lambda u:.0115*(1+.12*np.sin(u*70)),lambda u,v,X:pal(('3a1a0c','8a4a28','c88050'),.4+.4*np.sin(u*70)),1,40,11));MD.add(*tubo([a+d*L_*.85-l_*rf(.85),a+d*L_*.72-l_*rf(.7)*1.8+V([0,.01,0]),a+d*L_*.60-l_*rf(.6)],lambda u:.0100*(1+.12*np.sin(u*50)),lambda u,v,X:pal(('3a1a0c','8a4a28','c88050'),.4+.4*np.sin(u*50)),1,30,11))
        for t,l in((.45,.085),(.68,.075)):q=a+d*L_*t-V([0,rf(t),0]);MD.add(*tubo([q,q-V([0,l*.6,0])],lambda u:.0032+0*u,gr('6a4426','c89850'),1,6,6));bola(q-V([0,l*.8,0]),.0155,1,('4a2412','9a6030','d8a060'),esc=(.8,1.3,.8))
        chama(a+d*L_*.965,d,.050,.026,1,3)
    if MG:
        PZN.update({1:qz(('x',7.)),2:qz(('x',-5.)),8:qz(('x',-7.),('z',-6.)),9:qz(('z',6.)),10:qz(('x',-7.),('z',6.)),11:qz(('z',-6.))})
        gp=gorro([(0,.965,.095,.132),(0,1.015,.088,.126),(.002,1.085,.070,.104),(.010,1.160,.046,.078),(.034,1.225,.022,.056),(.086,1.258,.006,.040),(.136,1.240,.000,.030),(.170,1.215,.004,.020),(.200,1.232,.008,.003)],(.036,.008,.4,-.002),dob=.050)
        tira([gp(.12,v)*V([1.03,1,1])+V([0,0,.0]) for v in np.linspace(0,1,17)],.021,2,c_faixa(COB,1.,0.) if 0 else c_couro(('4a1c10','9a4a28','d88858')));[bola((lambda q:q+nz(q-V([0,q[1],.09]))*.010)(gp(.12,v)),.0065,2,LAT_,OM) for v in np.linspace(0,1,13)[:-1]];q=gp(.20,.71);engr(q+V([.004,.0,.006]),q-V([0,1.0,.05]),.027,2)
        # barba cheia e bigode
        bb=lambda a,b:(lambda x,t:(V([x,.835-.070*t-1.2*x*x*(1-t),.205+.012*t-3.6*x*x]),V([x*5,-.15,1.])))((a-.5)*.215,b);cabelo(1500,bb,lambda q:V([q[0]*2.0,-1.,.42]),.200,.0165,('3a86c4','66b0e0'),('8ccef0','d0f4ff'),.32,cai=.10);cabelo(500,lambda a,b:(lambda s,h:(V([s*(.100+.012*h),.900-.100*h,.135+.045*h]),V([s*1.,-.1,.7])))((1 if a<.5 else -1),b),lambda q:V([np.sign(q[0])*.3,-1.,.35]),.110,.0150,('3a86c4','66b0e0'),('8ccef0','d0f4ff'))
        for k in range(11):x=(k-5)/5;b=V([x*.075,.792-.014*abs(x),.222-.040*x*x]);l=.285*(1-.42*abs(x));mecha_g([b,b+V([x*.026+.012*(-1)**k,-l*.35,.058]),b+V([x*.018-.014*(-1)**k,-l*.72,.082]),b+V([x*.0+.014*(-1)**k,-l,.088])],.0260,2)
        for s_ in(-1,1):mecha_g([V([s_*.008,.848,.244]),V([s_*.050,.846,.246]),V([s_*.095,.822,.215]),V([s_*.140,.838,.180]),V([s_*.158,.862,.165])],.0250,2);mecha_g([V([s_*.012,.842,.242]),V([s_*.048,.826,.248]),V([s_*.085,.796,.226]),V([s_*.112,.790,.200])],.0210,2);[mecha_g([V([s_*(.030+.030*k),.944,.212-.010*k]),V([s_*(.055+.030*k),.960+.004*k,.214-.014*k]),V([s_*(.085+.030*k),.955+.008*k,.196-.016*k])],.0130,2) for k in range(3)]
        cabelo(260,lambda a,b:cr_((1 if a<.5 else -1)*(1.5+1.6*abs(a-.5)*2),.35*b,1.02),lambda q:V([q[0]*5.,-.9,(q[2]-.11)*4.]),.075,.0140)
        # bombas e rolo na mochila
        for k in range(7):x=-.250+.074*k;b=V([x,1.000+.020*np.sin(k*2.1),-.270-.030*(k%2)]);bola(b,.047,1,('16161c','3a3c48','8a90a4'),OM);MD.add(*tubo([b+V([0,.034,0]),b+V([.008,.056,-.004]),b+V([.022,.066,0])],lambda u:.0042*(1-.4*u),gr('6a4a28','e8c890'),1,8,6))
        MD.add(*grade(lambda u,v:(lambda g,r_:(np.stack([.205+.075*(u-.5)*2*0+(v*0)+.0*u,0*u,0*u],1)*0+V([.285,.935,-.250])+np.stack([(u-.5)*.110,np.cos(v*6.283)*.052,np.sin(v*6.283)*.052],1),c_couro(('4a3018','9a6e40','d8ac74'))(u,v,V([0,0,0])+np.stack([u,np.cos(v*6.283)*.1,np.sin(v*6.283)*.1],1)*.2)))(0,0),10,25,Wn(1)))
        for s_ in(-1,1):MD.add(*tubo([V([.285+s_*.055,.935,-.250])+V([0,np.cos(g),np.sin(g)])*(.050-.0062*g/1.) for g in np.linspace(0,7,20)],lambda u:.0072+0*u,lambda u,v,X:pal(('5a3a1c','c89a60','f0d0a0'),.5+.4*np.cos(v*6.28)),1,40,7))
        for i,(a,d,L_,e1,e2,rf) in enumerate(ARM):
            w=(5,7)[i];sg=(-1,1)[i];q=a+d*.03+V([sg*rf(.06),.02,0]);MD.add(*tubo([q,q+V([sg*.090,.02,-.02]),q+V([sg*.150,.085,-.02])],lambda u:.0075*(1-.3*u),gr('6a4a28','e8c890'),w,14,8));chama(q+V([sg*.150,.085,-.02]),(sg*.12,1,0),.170,.044,w,5)
            for t in(.25,.60):engr(a+d*L_*t+V([(-1,1)[i]*rf(t)*1.02,.0,0]),((-1,1)[i],0,.1),.022,w)
        for x,l in((-.10,.070),(.06,.080)):q=V([x,CIN-.020,.245]);MD.add(*tubo([q,q+V([0,-l*.6,.006])],lambda u:.0034+0*u,gr('8a7a6a','e0d8c8'),1,6,6));bola(q+V([0,-l*.85,.008]),.015,1,LAT_,OM,esc=(.8,1.3,.6))
if NV8:exec(open('extras8.py').read())
if NV9:exec(open('extras9.py').read())
OM.fim(5)
