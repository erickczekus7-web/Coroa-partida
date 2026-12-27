# peças de Veldrava, Voltixa, Tormantis, Zenkron e Aurelius (roda no fim de extras7.py)
if VLD:
    WL_=lambda X:np.tile(.38*np.eye(NJ)[3]+.62*np.eye(NJ)[2],(len(X),1))
    LG=[V(q) for q in((0,.428,.300),(.004,.424,.390),(.012,.414,.455),(.006,.388,.520),(-.018,.346,.575),(-.040,.306,.610))]
    NOVOS.append(('lingua',2,LG[-1],'lingua',dict(d=[float(x) for x in nz(V([-.06,.02,1.]))],l=.56)));LN_=lambda X:np.tile(np.eye(NJ)[NJ-1],(len(X),1))  # osso da ponta: puxa a língua inteira
    WL9=lambda X:(lambda t:WL_(X)*(1-t)[:,None]+LN_(X)*t[:,None])(np.clip((X[:,2]-LG[0][2])/(LG[-1][2]-.03-LG[0][2]),0,1))
    MD.add(*tubo(LG,lambda u:.027*(1-.45*u)+.003*np.sin(u*14),lambda u,v,X:np.clip(pal(('b8304a','ee6a86','ffa8b4'),.25+.45*ruido(X,60.)+.3*np.abs(np.sin(v*2*np.pi)))*(1-.35*ss(.08,.0,np.abs(np.mod(v,1)-.25)))[:,None],0,1),WL9,46,21,.52));d_=nz(V([-.14,-.24,1.]));p0=LG[-1]-d_*.035
    MD.add(*tubo([p0,p0+d_*.030,p0+d_*.090+V([0,.006,0]),p0+d_*.165+V([0,.004,0]),p0+d_*.255+V([0,-.014,0])],lambda u:np.interp(u,[0,.10,.30,.62,1],[.006,.032,.038,.024,.0008]),lambda u,v,X:np.clip(pal(('8a6a3c','dcc090','fff6dc'),.30+.65*u+.25*(ruido(X,50.)-.5))*(1-.25*ss(.10,.02,np.abs(np.mod(v*9,1)-.5)))[:,None],0,1),LN_,26,21,.55))
    for s_ in(-1,1):b=p0+d_*.045+V([s_*.022,.004,0]);MD.add(*tubo([b,b+V([s_*.026,.010,.0])-d_*.010,b+V([s_*.040,.022,0])-d_*.044],con(.0140),gr('dcc090','fff6dc'),LN_,9,9))
    HL=V((0,.602,.115))
    def folhao(u,v):  # folha dobrada como boina, com aba enrolada e pontas para cima
        g=v*2*np.pi;pt_=np.maximum(np.cos(g),0)**10;r=u*.205*(1+.16*pt_+.05*np.sin(g*2)+.022*np.sin(g*9)*u);x=np.sin(g)*r*1.10;z=np.cos(g)*r*.94;y=.100*(1-u**2.2)+.085*ss(.66,1.,u)*np.abs(np.sin(g))**2.5-.018*ss(.6,1.,u)*np.cos(g)*(np.cos(g)>0)+.005*np.cos(g*14)*u;X=HL+np.stack([x,y-z*.12,z],1);n_=np.abs(np.mod((z+.95*np.abs(x))/.066+.3,1)-.5)*2;ne=np.maximum(ss(.24,.08,n_)*ss(.02,.10,u),ss(.0085,.004,np.abs(x)));return X,np.clip(pal(('1a5212','3f8e1c','86c832'),.25+.25*ruido(X,20.)+.45*u)*(.90+.14*ruido(X,150.))[:,None]*(1-.30*ss(.92,1.,u))[:,None]*(1-.30*ss(.60,.30,n_)*ss(.2,.3,n_)*ss(.1,.3,u))[:,None]+hx('d8f08a')*(ne*.62)[:,None],0,1)
    MB.add(*grade(folhao,27,105,Wn(2),fech=True));MB.add(*grade(lambda u,v:(lambda X,c:(X-V([0,.0085,0])*(1-.5*u)[:,None],c*.55))(*folhao(u,v)),19,65,Wn(2),fech=True));MD.add(*tubo([HL+V([0,.080,-.01]),HL+V([.006,.115,-.020]),HL+V([.032,.150,-.034])],lambda u:.0090*(1-.45*u),c_madeira(('3a4a14','6a8a2a','a8c050')),Wn(2),12,9))
    TEA=('0a4a4c','178a84','58d0bc')
    for sx in(-1,1):
        e=lambda q:ES(q,sx);membrana(e((.215,.330,.085)),[e(q) for q in((.262,.075,.262),(.335,.040,.165),(.345,.035,.045),(.280,.065,-.065),(.190,.180,-.110),(.150,.300,-.105))],pesos,TEA,.20,.0060,('0e5a4e','3aa87a'),bar=.012,nu=12,nv=9)
        membrana(e((.300,.090,-.285)),[e(q) for q in((.255,.018,-.110),(.330,.018,-.105),(.390,.018,-.125),(.465,.018,-.195))],pesos,TEA,.30,.0030,('0e5a4e','3aa87a'),bar=.004,nu=8,nv=7)
if MAN:
    for k in range(2):s_=(-1,1)[k];NOVOS.append((f'rabo{k}a',1,ES(PER[1][0],s_),'pata',(s_,1,0)));NOVOS.append((f'rabo{k}b',15+2*k,ES(PER[1][1],s_),'pata',(s_,1,1)))
    ASC=('3c9ab4','86d6e4','e4fcff');rs8=np.random.default_rng(6)
    def asa8(b,t,w,W,s0,curva=.05):  # asa de inseto com nervuras e relâmpagos
        b,t=V(b,float),V(t,float);d=t-b;L_=np.linalg.norm(d);u_=nz(d);l=nz(np.cross(u_,V([0,.25,1.])));l=l if l[1]>0 else -l;m_=np.cross(u_,l)
        def f(u,v):
            x=v*2-1;ww=w*(np.sin(np.pi*np.clip(.04+.93*u**1.25,0,1))**.70 if VOL else .80*np.sin(np.pi*np.clip(.05+.95*u**1.15,0,1))**.95+.004)*(1+.018*np.sin(u*60));X=b+np.outer(u*L_,u_)+np.outer(x*ww+.18*w*np.sin(u*3),l)+np.outer(curva*np.sin(np.pi*u)*(1-.6*x*x)*L_,m_)
            q=np.stack([u*L_*1.,x*ww,0*u+s0],1);ner=np.maximum(ss(.030,.010,np.abs(x)),np.maximum(ss(.055,.018,np.abs(np.abs(x)-.42-.10*np.sin(u*5))),ss(.060,.018,np.abs(np.mod(u*13-np.abs(x)*2.2,1)-.5))*.6));bd=ss(.86,.97,np.abs(x));ra=ss(.055,.014,np.abs(ruido(q,11./(.6+L_),s0)+.42*ruido(q,27./(.6+L_),s0+5.)-.71));g=pal(ASC,.25+.40*ruido(q,16.)+.45*(1-np.abs(x))*u);g=g*(1-.34*ner)[:,None];g=g*(1-bd*.45)[:,None]+hx('2a8a5a')*(bd*.45)[:,None];rb=ss(.16,.02,u);g=g*(1-rb*.7)[:,None]+hx('3a9a30')*(rb*.7)[:,None];k=ra*0;return X,np.clip(g*(1-k)[:,None]+hx('fff07a')*k[:,None],0,1)
        MB.add(*grade(f,34,17,W,fech=False))
        if TOR:  # relâmpagos dentro da asa
            g_=np.random.default_rng(int(s0*10));P0=lambda u,x:f(np.array([min(u,.985)]),np.array([.5+x*.5]))[0][0]+m_*.0
            t=np.linspace(.03,.93,11);xx=np.where(np.arange(11)%2,.13,-.13)*g_.uniform(.5,1.5,11);cb=lambda u,v,X:pal(('fffbd0','ffee4a','e8d830'),.15+.8*u);e_=.0042
            FG.add(*tubo([P0(a,x) for a,x in zip(t,xx)],lambda u:e_*(1-.75*u),cb,W,34,5))
            for k in range(8):
                i=1+k;z=1 if k%2 else -1;a,x0=t[i],xx[i];n1=g_.uniform(.8,1.1);FG.add(*tubo([P0(a,x0),P0(a+.05,x0+z*.24*n1),P0(a+.075,x0+z*.33*n1),P0(a+.145,x0+z*.72*n1)],lambda u:e_*.62*(1-.8*u),cb,W,12,5))
    AS_=[((.030,.500,-.045),(.330,.600,-.480),.080),((.026,.520,-.030),(.200,.800,-.260),.062)] if VOL else [((.045,.800,-.035),(.640,1.270,-.330),.115),((.050,.740,-.040),(.720,.900,-.420),.105),((.050,.670,-.040),(.600,.560,-.420),.085)]
    for e_,sx in enumerate((-1,1)):
        A0=ES(AS_[0][0],sx);b0=15+4+2*e_;A1=A0*.55+ES(AS_[0][1],sx)*.45;NOVOS.append((f'asa{e_}a',1,A0,'asa',(sx*(.55 if TOR else .8),0)));NOVOS.append((f'asa{e_}b',b0,A1,'asa',(sx*(.30 if TOR else .5),1)));Lw=np.linalg.norm(V(AS_[0][1])-V(AS_[0][0]))
        W8=lambda X,A0=A0,b0=b0:(lambda t:np.outer(1-t,np.eye(NJ)[b0])+np.outer(t,np.eye(NJ)[b0+1]))(ss(.30,.60,np.linalg.norm(X-A0,axis=1)/Lw))
        for k,(b,t,w) in enumerate(AS_):asa8(ES(b,sx),ES(t,sx),w,W8,3.1*k+e_*1.7+2)
        # antenas em folha
        AN=[(.055,.855,.180),(.110,.965,.205),(.185,1.050,.205),(.255,1.095,.190),(.345,1.135,.160)] if VOL else [(.030,1.045,.130),(.120,1.175,.165),(.250,1.250,.160),(.390,1.265,.130),(.540,1.215,.090)];ca_=CubicSpline(np.linspace(0,1,5),V([ES(q,sx) for q in AN]))
        def ant(u,v):
            X=ca_(u);T_=nz(ca_(u,1));l=nz(np.cross(T_,V([0,.2,1.])));m=np.cross(l,T_);fo=ss(.40,.55,u) if VOL else ss(.12,.35,u);w=.0065+fo*((.0230 if VOL else .0300)*np.maximum(np.sin(np.pi*np.clip((u-(.36 if VOL else .05))/(.66 if VOL else .97),0,1)),0)**.75-.004);w=w*(1-ss(.96,1.,u)*.9);ph=v*2*np.pi;se=1+(.42*np.abs(np.mod(u*(9 if VOL else 17)+.5,1)-.5)*2-.1)*fo*np.abs(np.cos(ph))**2;X=X+(np.cos(ph)*w*se)[:,None]*l+(np.sin(ph)*np.minimum(w,.0060))[:,None]*m;g=pal(('2a6a1c','8ac02c','f0f060'),np.clip(fo*.85+.25*np.abs(np.cos(ph))*fo+.1*ruido(X,50.),0,1));return X,np.clip(g*(1-.35*fo*ss(.25,.05,np.abs(np.cos(ph))))[:,None],0,1)
        MD.add(*grade(ant,44 if DET>.5 else 26,13,Wn(2)))
        # faíscas nos braços
        for k in range(3 if VOL else 6):
            t=rs8.uniform(.05,.95);a=ES(BR7[1]*(1-t)+BR7[2]*t,sx);o=nz(rs8.normal(size=3)+V([sx*.6,0,.6]));P_=[a+o*.03]
            for j_ in range(4):P_.append(P_[-1]+(o*.8+rs8.normal(size=3)*.9)*(.016 if VOL else .022))
            FG.add(*tubo(P_,lambda u:(.0046 if VOL else .0052)*(1-u)**.6+.0004,lambda u,v,X:pal(('fffbd8','ffef5a','c8e83a'),u),Wn(5 if sx<0 else 7),14,6))
    for k in range(9 if VOL else 14):
        a=rs8.uniform(1.0,5.28);r=rs8.uniform(.34,.55)*(1 if VOL else 1.25);y=rs8.uniform(.35,.95)*(1 if VOL else 1.2);folha((np.sin(a)*r,y,np.cos(a)*r*.8),rs8.normal(size=3),(0,1,.5),rs8.uniform(.030,.050),.0115,[('5a7a1a','a8c83a','f0f07a'),('3a7a20','7ab83a','c8e86a')][k%2],1,nu=6,nv=5)
if MON:
    s_real=sdf;sdf=lambda p:(lambda q:np.minimum(tronco_(q),caps(q,(0,NEC-.07,.0),(0,NEC+.03,HC[2]*.7),.062 if AUR else .052,.058 if AUR else .048)))(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1).astype('f4')).astype('f4')
    K_=1. if ZEN else 1.32;CO7=('5a2410','a8562a','e09a5a') if ZEN else ('8a4410','d8842a','ffc870');CI7=('2a0e08','5a2414','8a4024')
    # colar de contas
    yt,yb=((.590,.418) if ZEN else (.925,.690));nb=25 if ZEN else 27;rb7=.0195 if ZEN else .0265
    for k in range(nb):
        g=k/nb*2*np.pi;o=V([np.sin(g),0,np.cos(g)*.95]);y=yb+(yt-yb)*(.5-.5*np.cos(g))**.50;R_=np.linspace(.02,.30,281);q_=V([0,y,0])+o*R_[:,None];i_=np.nonzero(sdf(q_.astype('f4'))<0)[0];r=R_[i_[-1]] if len(i_) else .06;bola(V([0,y,0])+o*(r+rb7*.62),rb7*(1.12 if k%9==0 else 1.),1 if y<yt-.03 else 1,CO7,MD)
    z_=lambda y:(lambda R_:R_[np.nonzero(sdf(np.stack([0*R_,y+0*R_,R_],1).astype('f4'))<0)[0][-1]])(np.linspace(.0,.30,301))
    for j_,(dy,m) in enumerate(((.026,1.25),(.052,.85),(.074,1.05))):bola((0,yb-dy*K_,z_(yb-dy*K_)+rb7*.9),rb7*m,1,CO7,MD)
    # faixa na cintura, nó e pontas
    sdf=lambda p:(lambda q:un(tronco_(q),perna_(q),.03))(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1).astype('f4')).astype('f4')
    c_f=c_faixa(CI7,3.,.5);veste((0,CIN-.012*K_,0),(0,CIN+.036*K_,0),0,1,0,360,.013*K_,c_f,1,nu=14,nv=57,rmax=.4,borda=.006);sdf=s_real;zk=z_(CIN) if 0 else TR[2][1][2]+.030*K_
    for q_,r_,e_ in(((0,CIN+.004,zk),.026*K_,(1.15,.85,.7)),((-.020*K_,CIN+.010,zk+.008),.017*K_,(1.2,.7,.7)),((.021*K_,CIN+.008,zk+.008),.017*K_,(1.2,.7,.7))):bola(q_,r_,1,CI7,MD,esc=e_)
    def tirap(x0,dx,l,w,cs_,z0=0.,on=.012,ra=.20,seed=0.):  # ponta de pano solta
        def f(u,v):x=v*2-1;ww=w*(1+.35*u);uu=u*(1-ra*np.abs(np.mod(v*2.5+seed,1)-.5)*2*ss(.5,1,u));X=np.stack([x0+dx*uu+x*ww,CIN-.012*K_-uu*l,zk+z0+.050*K_*uu**.8+on*np.sin(x*5+u*7+seed)*uu],1);return X,np.clip(cs_(u,v,X)*(1-.30*ss(.90,1.,u)-.25*ss(.82,.95,np.abs(x)))[:,None],0,1)
        MB.add(*grade(f,18,13,Wn(1),fech=False))
    pf7=c_pano(CI7,3.);tirap(-.022*K_,-.030*K_,.185*K_,.020*K_,pf7,.010,seed=.2);tirap(.024*K_,.040*K_,.215*K_,.019*K_,pf7,.006,seed=1.3)
    if AUR:tirap(.0,.012,.150,.018,pf7,.016,seed=2.2)
    # saia aberta de pano rasgado
    cs8=lambda u,v,X:np.clip(pal(('5e4022','b08e5e','dcc496'),.62+.42*np.sin(v*17+1.4*np.sin(v*5)+u*1.2)+.14*(ruido(X,14.)-.5))*(1-.35*ss(.80,1.,u))[:,None],0,1);Rq=TR[2][1][0]
    for g0,g1,l,ab_,sd in((104,180,.180,.060,2),(176,250,.150,.050,3)):
        pano([(CIN-.004*K_,Rq*1.10,0),(CIN-l*.45*K_,Rq*1.10+ab_*.62*K_,-.008),(CIN-l*K_,Rq*1.10+ab_*K_*1.25,-.030*K_)],g0,g1,cs8,Wn(1),.32,2,9,.018,18,41,sd,0.,.86)
    kd=K_;w0=Rq*1.12
    for g0,g1,sd,l in((40,84,5,1.),(16,46,7,.80),(80,112,8,.88)):pano([(CIN+.012*kd,w0,0),(CIN+.012*kd,w0+.075*kd,.004),(CIN-.050*kd*l,w0+.170*kd*l,.0),(CIN-.120*kd*l,w0+.245*kd*l,-.012),(CIN-.150*kd*l,w0+.330*kd*l,-.030)],g0,g1,cs8,Wn(1),.34,2,11,.020,24,45,sd,0.,.95)
    for s_ in(-1,1):  # tiras no tornozelo e no pulso
        b9=9 if s_<0 else 11;c_=ES(PN[2],s_)+V([0,.028*K_,0]);toro(c_,(0,1,.1),PR_[3]*1.14,.0110*K_,b9,CI7,MD);toro(c_+V([0,-.014*K_,.002]),(s_*.1,1,.1),PR_[3]*1.08,.0095*K_,b9,CI7,MD)
    if AUR:
        OU8=('8a3c08','e08a1c','ffd86a');Hc=V((0,1.050,-.115))
        def halo(u,v,z=0.,k=1.):
            g=v*2*np.pi;r=.205+.095*u;X=Hc+np.stack([np.sin(g)*r,np.cos(g)*r,z+.010*np.sin(np.pi*u)*k],1);t=g/(2*np.pi)*26;i_=np.floor(t);x=np.mod(t,1)-.5;y=(u-.5)*2;s=np.mod(i_*7.3,1);gl=np.maximum(ss(.11,.05,np.abs(np.abs(x)-.20-.10*s)),ss(.16,.08,np.abs(np.abs(y)-.28*(1+s)))*(np.abs(x)<.32));gl=np.maximum(gl,ss(.10,.05,np.abs(x-y*.5*(s-.5)*2))*(np.mod(i_,2)<1))*(np.abs(y)<.58);bd=np.maximum(ss(.10,.05,np.abs(np.abs(y)-.82)),ss(.95,1.,np.abs(y))*.6);c=pal(OU8,.18+.30*ruido(X,40.));k_=np.maximum(gl,bd);return X,np.clip(c*(1-k_*.88)[:,None]+pal(('ffb02a','fff2a0'),.4+.5*ruido(X,30.))*(k_*.88)[:,None],0,1)
        MB.add(*grade(halo,9,131 if DET>.5 else 79,Wn(2)));MB.add(*grade(lambda u,v:halo(u,v,-.016,-1.),9,131 if DET>.5 else 79,Wn(2)))
        for r,e in((.200,.0062),(.302,.0075)):FG.add(*tubo([Hc+V([np.sin(g)*r,np.cos(g)*r,-.004]) for g in np.linspace(0,2*np.pi,33)],lambda u:e+0*u,lambda u,v,X:pal(('ff9a1c','ffe070','ff9a1c'),.5+.5*np.sin(u*40)),Wn(2),80 if DET>.5 else 48,7))
        for k in range(20):g=k*.314+.1;o=V([np.sin(g),np.cos(g),0]);cristal(Hc+o*.300,o,(.034,.020)[k%2],.0060,2,('c86a0c','ffb82a','fff0a0'))
        FO8=('ff8a14','ffc42a','fff08a','ffd84a','ff9a1c');rs8=np.random.default_rng(9)
        for s_,b7 in((-1,5),(1,7)):
            h=BR7[s_][2]
            for k in range(13):o=nz(rs8.normal(size=3)*V([1,1,.6])+V([0,.35,-.75]));chama(h+o*.085,o*.8+V([0,.6,0]),rs8.uniform(.06,.11),.0150,b7,1,FO8)
            for k in range(2):anelfogo(h,.118+.022*k,b7,rot('x',74+20*k)@rot('z',55*k),.0036,('ffa81c','fff4a0'))
            for k in range(6):
                o=nz(rs8.normal(size=3)*V([1,1,.5]));P_=[h+o*.095]
                for j_ in range(4):P_.append(P_[-1]+(o*.7+rs8.normal(size=3)*.9)*.026)
                FG.add(*tubo(P_,lambda u:.0044*(1-u)**.6+.0004,lambda u,v,X:pal(('fffbe0','ffe25a','ff9a1c'),u),Wn(b7),14,6))
        zc_=.112
        for r,e in((.022,.0038),(.046,.0040),(.072,.0042)):FG.add(*tubo([(lambda x,y:V([x,y,zc_-.9*(x*x)-1.0*(y-.795)**2+.006]))(np.sin(g)*r,.795+np.cos(g)*r) for g in np.linspace(0,2*np.pi,25)],lambda u:e+0*u,lambda u,v,X:pal(('ffc02a','fff6b0'),.5+.5*np.sin(u*25)),Wn(1),40,6))
        for k in range(12):a=rs8.uniform(0,6.28);folha((np.sin(a)*rs8.uniform(.38,.58),rs8.uniform(.2,1.25),np.cos(a)*.3),rs8.normal(size=3),(0,1,.5),rs8.uniform(.022,.036),.010,('d8861c','ffcf4a','fff6c0'),1,nu=5,nv=5)
