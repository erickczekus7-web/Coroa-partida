# folhas, flores, galhos, asas de couro, capuz, lâminas (cervos e morcegos)
if CER:
    def afina(X):return FX+(1-FX)*ss(.56,.68,X[:,1])
    for q in PR:
        s_=afina(q['P']);q['P']=q['P'].copy();q['P'][:,0]*=s_;n_=q['N'].copy();n_[:,0]/=s_;q['N']=nz(n_)
    P=P.copy();P[:,0]*=afina(P);ce0=P[I].mean(1)
FO=Pc();MD=Pc()
def folha(b,dr,nn,l,w,cs_,W,cv=.25,dobra=.30,nu=9,nv=7):
    b=V(b,float);dr=nz(V(dr,float));nn=V(nn,float);nn=nz(nn-dr*(nn@dr));lat=np.cross(nn,dr);t_=rng.uniform(.84,1.14);fs=rng.random()*9;gd=l>.16
    if gd:nu,nv=(max(nu,46),max(nv,17)) if DET>.9 else (max(nu,46),max(nv,15)) if DET>.6 else (nu,nv)
    nn9=7 if gd else 5
    def f(u,v):
        x=v*2-1;ax=np.abs(x);se=(.055*np.abs(np.mod(u*nn9*2.+fs,1)-.5)*2 if gd else .10*np.sin(u*26+fs))*ax;ww=w*np.sin(np.pi*np.clip(u,0,1)**.78)**.82*(1+se);X=b+np.outer(u*l,dr)+np.outer(x*ww,lat)+np.outer(ax*ww*dobra-u*u*l*cv+u*l*cv*.35,nn)
        ph=np.mod(u*nn9-ax*1.35+fs*.1,1);ne=ss(.20 if gd else .17,.05 if gd else .03,np.minimum(ph,1-ph))*ss(1.,.80,ax)*ss(.02,.10,u)*ss(1.,.93,u);r_=ss(.15,.03,ax)
        if gd:X=X+np.outer((.055*np.sin(np.pi*ph)-.03)*w*ss(.02,.2,ax)*ss(1.,.8,ax)+.02*w*r_+.05*w*np.sin(u*9+fs)*ax,nn)
        m_=ruido(X,26.,fs)*.6+ruido(X,80.,fs)*.4;g=pal(cs_,np.clip(u*.78+.22*ax+.30*(m_-.5),0,1))*t_*(1-.26*ss(.0,.5,ph)*ss(1.,.6,ph)*(.35+.65*ax))[:,None]*(.88+.24*m_)[:,None];k=np.maximum(r_*(.78 if gd else .50),ne*(.52 if gd else .16));bd=ss(.86,1.,ax);return X,np.clip((g*(1-k)[:,None]+np.clip(pal(cs_[-1:]*2,0*u)*.55+hx('e6f0b0')*.5,0,1)*k[:,None])*(1-.30*bd)[:,None],0,1)
    FO.add(*grade(f,nu,nv,(lambda X:np.tile(W,(len(X),1))) if not np.isscalar(W) else W,fech=False))
VD=('1f5a34','3a8a3c','7cb646');VC=('3f7f34','74ae40','b4d65a');OU_=('c07a1c','e8a82e','f8d860')
def flor(b,nn,r_,W,cs_=('e8788c','f7b0b0','fde4dc')):
    b=V(b,float);nn=nz(V(nn,float));a=nz(np.cross(nn,V([.31,.9,.2])));c=np.cross(nn,a);a0=rng.random()*6
    for k in range(5):g=a0+k*1.2566;folha(b,(a*np.cos(g)+c*np.sin(g))+nn*.35,nn,r_,r_*.40,cs_,W,cv=.10,dobra=.22,nu=7,nv=5)
    FO.add(*esf(b+nn*r_*.14,(r_*.20,)*3,lambda X,q:pal(('e09a1c','ffe27a'),q[:,1]*.5+.5),W if np.isscalar(W) else (lambda X:np.tile(W,(len(X),1))),9,11))
CA=lambda u,v,X:pal(('5a3a22','8a6238','6e4a2a'),ruido(X*V([1,.35,1]),90.))*(.75+.4*ruido(X,220.,3.)[:,None])
def galho(pts,r0,r1,W=2,nu=18):MD.add(*tubo(pts,lambda u:(r0*(1-u)+r1*u)*(1+.10*np.sin(u*23)),CA,W,nu,9))
if CER:
    ntop=lambda X:norm_(X)
    KP=cKDTree(P);NP_=N.copy()
    def pele(x):i=KP.query(V(x))[1];return P[i],nz(NP_[i]),pesos1[i]
    pesos1=np.zeros((len(P),NJ));jt,wt=top4(pesos(P/np.c_[afina(P),np.ones(len(P)),np.ones(len(P))]));np.put_along_axis(pesos1,jt.astype(int),0,1);[np.add.at(pesos1,(np.arange(len(P)),jt[:,k]),wt[:,k]/255.) for k in range(4)]
    hd=lambda x,sx=1:Tf(V(x)*V([sx,1,1]));BR=ESP=='brotelha'
    # galhos da cabeça
    if ESP=='verdanta':
        hd0=hd;bs_=V([.036,.800,.350]);hd=lambda x,sx=1:hd0(bs_+(V(x)-bs_)*V([1.38,1.30,1.35]),sx)
        for sx in(-1,1):
            t0_=[(.036,.800,.350),(.075,.890,.300),(.150,.965,.275),(.215,1.06,.285),(.215,1.17,.310),(.185,1.27,.330)];galho([hd(x,sx) for x in t0_],.0185,.0045,2,26)
            for q in([(.080,.895,.298),(.062,.965,.335),(.072,1.035,.372),(.050,1.075,.392)],[(.150,.965,.275),(.225,.995,.255),(.300,1.06,.262),(.318,1.135,.285)],[(.215,1.06,.285),(.280,1.13,.300),(.300,1.215,.318)],[(.215,1.13,.300),(.160,1.175,.345),(.140,1.24,.372)],[(.300,1.06,.262),(.350,1.085,.268),(.372,1.14,.282)]):galho([hd(x,sx) for x in q],.0115,.0034,2,14)
            for k in range(52):
                a=[(.150,.965,.275),(.215,1.06,.285),(.225,.995,.255),(.175,1.0,.285),(.240,1.07,.285),(.10,.93,.30)][k%6];b=hd(V(a)+rng.normal(0,.022,3),sx);d=rng.normal(size=3)+V([sx*.25,.1,.2]);folha(b,d,V([0,.6,.8])+rng.normal(0,.3,3),rng.uniform(.055,.092),rng.uniform(.018,.028),VD if k%3 else VC,2)
            for a,r_ in(((.190,1.03,.320),.050),((.235,1.075,.322),.045),((.150,.985,.318),.042),((.275,1.045,.300),.038)):flor(hd(a,sx),(sx*.25,.15,1),r_,2)
            for a in((.245,.935,.285),(.120,.915,.330),(.318,1.010,.285)):FO.add(*esf(hd(a,sx),(.0205,)*3,lambda X,q:pal(('d8901c','ffd450'),q[:,1]*.5+.5),2,13,15))
    if BR:
        for sx in(-1,1):
            galho([hd(x,sx) for x in((.040,.805,.350),(.062,.862,.338),(.098,.905,.330),(.112,.962,.338))],.0085,.0030);galho([hd(x,sx) for x in((.066,.868,.337),(.052,.915,.350),(.058,.945,.356))],.0052,.0022,2,12)
            b=hd((.113,.966,.338),sx);folha(b,(sx*.9,.35,.2),(0,1,.5),.055,.017,VC,2);folha(b,(-sx*.6,.5,.4),(0,1,.6),.045,.014,VC,2)
            for g in range(5):folha(b+V([0,.004,0]),(np.cos(g*1.257)*.34,1,np.sin(g*1.257)*.34),(np.cos(g*1.257),.1,np.sin(g*1.257)),.052,.0180,('e8788c','f7b8b4','fdeade'),2,cv=-.35)
    # manto de folhas no pescoço e no dorso
    def manto(n,zona,l,w,pls,sobe=.55,desce=0.):
        z=zona(ce0)*ar0;f=rng.choice(len(I),n,p=z/z.sum())
        for k in f:
            nn=n0[k];d=V([rng.normal(0,.35),-.35-desce,-1.]);d=nz(d-nn*(d@nn))+nn*sobe*rng.uniform(.5,1.5);i=I[k,0];folha(ce0[k],d,nn,l*rng.uniform(.7,1.25),w*rng.uniform(.8,1.2),pls[rng.integers(len(pls))],pesos1[i],nu=8,nv=6)
    HBw=HB
    if ESP=='verdanta':
        manto(int(70+60*(DET>.5)),lambda c:(w0<.5)*ss(.2,.7,n0[:,1]-.9*n0[:,2]+.2)*ss(.045,.02,np.abs(c[:,0]))*ss(-.27,-.20,c[:,2])*(c[:,1]>.5)*(1+3*ss(.0,.1,c[:,2])),.060,.018,(VD,VC,VD))
        hd=hd0
        manto(26,lambda c:(w0<.5)*ss(.2,.6,n0[:,2])*ss(.60,.50,c[:,1])*(c[:,1]>.40)*(c[:,2]>.14),.046,.015,(VC,VD),.75,2.2)
    if BR:manto(16,lambda c:(w0<.5)*ss(.3,.8,n0[:,1])*(np.abs(c[:,0])<.03)*(c[:,2]<.12)*(c[:,1]>.5),.032,.011,(VC,))
    # cipós
    def cipo(c,ax,ay,ex,W,n=10,voltas=1.,passo=0.,l=.030):
        c=V(c,float);ex=[V(e,float) for e in ex];t=np.linspace(0,1,26)*voltas*2*np.pi;pts=[c+ex[0]*np.cos(g)*ax+ex[1]*np.sin(g)*ay+ex[2]*passo*g for g in t]
        MD.add(*tubo(pts,lambda u:.0042+0*u,lambda u,v,X:pal(('3a5c24','5f8a34'),ruido(X,80.)),W,40,7))
        for k in range(n):
            g=rng.random()*voltas*2*np.pi;o=ex[0]*np.cos(g)+ex[1]*np.sin(g);folha(c+ex[0]*np.cos(g)*ax+ex[1]*np.sin(g)*ay+ex[2]*passo*g,o*.7+rng.normal(0,.6,3),o,l*rng.uniform(.8,1.3),l*.32,VC if k%2 else VD,W,nu=7,nv=5)
    for (x,z,b) in((.160*FX,.200,7),(-.160*FX,.200,5),(.166*FX,-.220,11),(-.166*FX,-.220,9)):
        if (x>0)==(z>0) or BR:cipo((x,.105,z),.024,.032,((1,0,0),(0,0,1),(0,1,0)),b,6,1.6,.006,.024)
    if ESP in('brotelha',):
        e2=nz(V([0,-.75,.55]));cipo((0,.560,.205),.090,.112,((1,0,0),e2,(0,.55,.75)),1,18,1.,0,.036);flor((0,.478,.312),(0,.1,1),.034,1)
    if ESP=='florantia':
        # colar de folhas e flores
        e1,e2=V([1,0,0]),nz(V([0,-.72,.50]));cc_=V([0,.545,.215])
        for k in range(int(70+50*(DET>.5))):
            g=rng.random()*2*np.pi;c_=rng.uniform(0,1);o=e1*np.cos(g)+e2*np.sin(g);b=cc_+o*V([.066,.085,.085])*1.+nz(V([0,.5,.72]))*(.03-.06*c_);folha(b,o*(.9)+V([0,-.75,.10])*(.4+.5*c_)+rng.normal(0,.14,3),o+V([0,.4,.5]),rng.uniform(.075,.125),rng.uniform(.022,.032),(VD,VD,('1f6a50','3a9a66','86c86a'),OU_)[rng.integers(4)],1 if o[1]<.3 else 1)
        for g,r_ in((.9,.050),(1.65,.058),(2.35,.046),(.25,.040),(2.95,.040)):o=e1*np.cos(g)+e2*np.sin(g);flor(cc_+o*V([.105,.135,.135])+V([0,0,.040]),o+V([0,.25,.9]),r_,1)
        # coroa
        for k in range(30):g=rng.random()*np.pi*2;b=hd((.088*np.cos(g),.792+.012*np.sin(k),.365+.080*np.sin(g)));folha(b,(np.cos(g),.9+rng.normal(0,.3),np.sin(g)*.9),(np.cos(g)*.4,.2,1),rng.uniform(.055,.095),rng.uniform(.017,.026),(OU_,VC,OU_,VD)[k%4],2)
        for g,r_ in((.85,.046),(2.2,.050),(1.55,.036),(3.6,.040),(5.6,.040)):flor(hd((.100*np.cos(g),.812,.372+.088*np.sin(g))),(np.cos(g)*.6,.45,np.sin(g)+.3),r_,2)
        # leque
        FB=V([0,.500,-.285]);SEG_=[np.radians(x) for x in(-72,-36,0,36,72)]
        for k,th in enumerate(SEG_):o=V([np.sin(th),np.cos(th),-.18]);NOVOS.append((f'rabo{k}a',1,FB,'rabo',(k,0)));NOVOS.append((f'rabo{k}b',15+2*k,FB+o*.30,'rabo',(k,1)))
        def pf(th,r_):k=int(np.argmin([abs(th-x) for x in SEG_]));W=np.zeros(NJ);b=float(ss(.18,.42,np.array(r_)));W[15+2*k]=1-b;W[16+2*k]=b;return W
        for r0_,n_,l,w,sp_,dz,pls in((.36,13,.36,.094,100,-.055,(('17553a','2f8a4a','c9b23a','f0c040'),)),(.20,12,.34,.086,104,-.025,(('1a5a40','37955a','86c060'),VD)),(.05,10,.30,.074,100,.005,(('1f6a50','3a9a66','9ccf68'),VC))):
            for k in range(n_):
                th=np.radians(sp_*(2*k/(n_-1)-1))+rng.normal(0,.02);o=V([np.sin(th),np.cos(th),-.20]);b=FB+o*r0_+V([0,0,dz]);folha(b,o,V([0,.22,1.]),l*rng.uniform(.94,1.06),w,pls[k%len(pls)],pf(th,r0_+l*.4),cv=-.06,dobra=.20,nu=13,nv=9)
        for r_,n_,s_,sp_ in((.62,6,.066,82),(.44,5,.074,62),(.30,4,.050,75),(.53,5,.030,70)):
            for k in range(n_):th=np.radians(sp_*(2*k/(n_-1)-1))+rng.normal(0,.05);o=V([np.sin(th),np.cos(th),-.20]);flor(FB+o*r_+V([0,0,.045]),(0,.15,1),s_*rng.uniform(.85,1.1),pf(th,r_))
    if ESP!='florantia':
        FB=V([0,.520,-.300]);NOVOS.append(('rabo0a',1,FB,'rabo',(0,0)));NOVOS.append(('rabo0b',15,FB+(V([0,-.10,-.16]) if not BR else V([0,.03,-.03])),'rabo',(0,1)))
        if BR:
            for a in((0,1,-.55),(.7,.7,-.6),(-.7,.7,-.6)):folha(FB+V([0,.005,-.004]),a,V([0,.5,1.]),.125,.040,VC,osso(15,1)[0],nu=9,nv=7)
        else:
            cv_=CubicSpline([0,.35,.7,1],V([(0,.535,-.290),(0,.530,-.400),(0,.400,-.490),(0,.215,-.520)]))
            for k in range(int(80+50*(DET>.5))):
                u=rng.random()**.85;a=rng.random()*2*np.pi;t=nz(cv_(u,1));lt=V([1.,0,0]);up=np.cross(lt,t);o=lt*np.cos(a)+up*np.sin(a);rd=.030*(1-.35*u);W=np.zeros(NJ);bb=float(ss(.2,.6,np.array(u)));W[15]=1-bb;W[16]=bb;folha(cv_(u)+o*rd,t+o*.42,o,rng.uniform(.075,.120)*(1-.25*u),rng.uniform(.022,.032),(VD,VC,VD,('2c6a2c','5a9a34','a8c84a'))[k%4],W)
if MOR:
    if 'Tx' not in globals():exec(open('trama.py').read())
    MD=Tx();MB=Tx()
if MOR and ESP not in MED:
    # gola vermelha
    cg=V([0,.600,.022]);m=int(5200*FR**.75);g=rng.random(m)*2*np.pi;h_=rng.random(m);o=np.stack([np.sin(g),0*g,np.cos(g)],1);p=cg+o*V([.084,0,.080])+np.stack([0*g,.050-.080*h_,0*g],1);nn=nz(o+V([0,.35,0]));al=rng.uniform(.6,1.25,m)
    WG=np.zeros((m,NJ));WG[:,2]=ss(.7,.1,h_);WG[:,1]=1-WG[:,2];atras=ss(.2,-.7,o[:,2]);d=nz(o*.95+V([0,-1.,0])*(.85-1.05*atras)[:,None]+V([0,.0,-.35])*atras[:,None])
    mechas(p,nn,d,(.105+.045*atras)*al,rng.uniform(.011,.018,m)*ESPES**.7,.45*rng.uniform(.6,1.4,m),pal(('3a060e','7a101a'),rng.random(m)),pal(('8e141c','c8302c'),rng.random(m)),WG,.85+.2*rng.random(m),seg=4,junta=15,cai=.10,sol=.12)
    # bochechas
    bj_=(w0>.5)*ss(.040,.006,np.linalg.norm(np.abs(h0)-V([.138,.640,.365]),axis=1)-.018)*ar0;m=int(900*FR)+20;p=amostra(bj_,m);nn=norm(p);cc=np.tile(hx(PAL[3]),(m,1))
    mechas(p,nn,nz(nn*.35+np.stack([np.sign(p[:,0])*.9,-.18+0*p[:,0],-.55+0*p[:,0]],1)),.052*rng.uniform(.6,1.25,m),rng.uniform(.007,.011,m)*ESPES**.8,.30+0*p[:,0],cc*.88,np.clip(cc*1.1,0,1),pesos(p),1+0*p[:,0],seg=3)
    if ESP=='vespero':
        tp_=(w0>.5)*ss(.030,.006,np.abs(h0[:,0]))*ss(.79,.81,h0[:,1])*ss(.43,.40,h0[:,2])*ss(.33,.36,h0[:,2])*ar0;m=int(260*FR)+24;p=amostra(tp_,m);nn=norm(p);mechas(p,nn,nz(nn*.7+V([0,.7,-.3])),.055*rng.uniform(.6,1.3,m),.008*ESPES**.8+0*p[:,0],.4+0*p[:,0],pal((PAL[1],PAL[0]),rng.random(m)),pal((PAL[2],PAL[3]),rng.random(m)*.6),pesos(p),1+0*p[:,0],seg=3,cai=0)
    # garras
    for sx in(-1,1):
        for x,z in((-.024,.062),(.001,.074),(.026,.060)):GR.add(*tubo([V([sx*(.090+x),.022,z+.020]),V([sx*(.090+x),.022,z+.036]),V([sx*(.090+x),.006,z+.046])],con(.0062),gr('8a7a86','efe6ea'),(9,11)[sx>0],10,9))
        for x,z in((-.018,.016),(0,.022),(.018,.014)):a=MAO*V([sx,1,1])+V([sx*x*1.2,-.052,z*1.3]);GR.add(*tubo([a+V([0,.008,0]),a+V([0,-.012,.006]),a+V([0,-.028,.016])],con(.0055),gr('8a7a86','efe6ea'),(5,7)[sx>0],10,9))
    # asas de couro: dedos e membrana recortada
    for e_,sx in enumerate((-1,1)):
        E=lambda q:V(q)*V([sx,1,1]);A0=E((.055,.560,-.060));A1=E((.235,.640,-.125));b0=15+2*e_;NOVOS.append((f'asa{e_}a',1,A0,'asa',(sx,0)));NOVOS.append((f'asa{e_}b',b0,A1,'asa',(sx,1)))
        PT=[E(q) for q in(((.500,.610,-.170),(.520,.400,-.200),(.430,.235,-.200),(.300,.165,-.180),(.150,.205,-.130)) if ESP=='vespero' else ((.470,.560,-.190),(.480,.350,-.215),(.400,.190,-.210),(.285,.130,-.185),(.150,.190,-.130)))]
        W1=np.zeros(NJ);W1[b0+1]=1;W0=np.zeros(NJ);W0[b0]=1;wa=lambda X:(lambda t:np.outer(1-t,W0)+np.outer(t,W1))(ss(.10,.24,np.abs(X[:,0])))
        cor_=lambda u,v,X:pal(('3a2470','5c3aa0'),ruido(X,70.));MD.add(*tubo([A0-E((.02,.03,-.02)),A0,A0*.45+A1*.55+V([0,.022,0]),A1],lambda u:.0195*(1-.45*u),cor_,wa,16,11));MD.add(*tubo([A1,A1+E((.004,.030,.018)),A1+E((-.004,.052,.044))],con(.0085),gr('6a5a72','efe6ea'),b0+1,10,9))
        cur=lambda T_,u,k:np.outer(1-u,A1)+np.outer(u,T_)+np.outer(np.sin(np.pi*u)*(.030-.008*k),V([0,1,-.25]))
        for k,T_ in enumerate(PT[:4]):MD.add(*tubo([cur(T_,np.array([t]),k)[0] for t in(0,.33,.66,1)],lambda u:.0085*(1-.72*u)+.0006,cor_,wa,16,9))
        for k in range(5):
            Ta=PT[k];Tb=PT[k+1] if k<4 else None
            def f(u,v,k=k,Ta=Ta,Tb=Tb):
                a=cur(Ta,u,k) if k<4 else np.outer(1-u,A1)+np.outer(u,Ta);b=(cur(Tb,u,k+1) if k<3 else np.outer(1-u,A1)+np.outer(u,Tb)) if k<4 else np.outer(1-u,A0*.75+A1*.25)+np.outer(u,A0+V([0,-.24,.0]));esc=1-.24*np.sin(np.pi*v);uu=u*esc
                a=(cur(Ta,uu,k) if k<4 else np.outer(1-uu,A1)+np.outer(uu,Ta));b=((cur(Tb,uu,k+1) if k<3 else np.outer(1-uu,A1)+np.outer(uu,Tb)) if k<4 else np.outer(1-uu,A0)+np.outer(uu,A0+E((.0,-.26,.0))));X=a*(1-v)[:,None]+b*v[:,None]-np.outer(np.sin(np.pi*v)*np.sin(np.pi*np.clip(u,0,1)*.8)*.022,V([0,.1,1]))
                g=pal(('3b1f6e','5a2f96','8a3f9c','c05a9a') if ESP=='vespero' else ('2c1a5a','46277e','6e3490','a04a8c'),u**1.4+.10*(ruido(X,22.)-.5));vv=ss(.10,.02,np.abs(np.mod(v*3+.25*np.sin(u*9),1)-.5));return X,np.clip(g*(1-.25*vv)[:,None]*(.85+.25*ruido(X,60.)[:,None]),0,1)
            MB.add(*grade(f,17,11,wa,fech=False))
    if ESP=='umbrix':
        CZ=('1c1440','2c2060','3c2c7a')
        # capuz
        def cap(u,v):
            ax_=nz(V([0,.70,-.71]));fr_=nz(np.cross(V([1.,0,0]),ax_));fr_=fr_ if fr_[2]>0 else -fr_;g=v*2*np.pi;cg_=np.cos(g);tm=np.radians(98-22*cg_+16*np.maximum(-cg_,0)+10*np.sin(g)**2);t=u*tm;d_=np.outer(np.cos(t),ax_)+np.sin(t)[:,None]*(cg_[:,None]*fr_+np.sin(g)[:,None]*V([1.,0,0]))
            X=V([0,.706,.338])+d_*V([.156,.146,.150])*(1+.018*np.sin(t*9+g*3)+.035*ss(.9,1.,u))[:,None]+np.outer(.075*np.exp(-(u/.17)**2),nz(V([0,.75,-.66])));do=np.sin(g*9+3*np.sin(t*4)+2*ruido(X,12.));X=X+d_*(.0045*do*ss(.15,.5,u))[:,None];return Tf(X),np.clip(pal(CZ,.30+.45*ruido(X,24.)+.28*do)*(.74+.45*ruido(X,150.)[:,None])*(1+.10*np.sin(u*230)*np.sin(g*160))[:,None],0,1)
        MB.add(*grade(cap,46 if DET>.9 else 26,97 if DET>.9 else 49,2));MD.add(*tubo([cap(np.array([.985]),np.array([t]))[0][0] for t in np.linspace(0,1,33)],lambda u:.0072+.0010*np.sin(u*120),lambda u,v,X:np.clip(pal(('141030','3a2c74','6a58b0'),.30+.5*ruido(X,60.)+.25*np.sin(u*300)),0,1),2,80 if DET>.5 else 40,9))
        CO=lambda u,v,X:pal(('4a2c1c','7a4e30','a87848'),ruido(X,60.))*(.75+.45*ss(.3,.0,np.abs(v-.5)))[:,None]
        def faixa(c,ax,az,W,h=.013,inc=0.):
            t=np.linspace(0,2*np.pi,25);MD.add(*tubo([V(c)+V([np.cos(g)*ax,inc*np.cos(g),np.sin(g)*az]) for g in t],lambda u:h*.5+0*u,CO,W,48,9))
        cf_=c_faixa();on_=lambda n,inc:lambda u,v:.0035*np.sin(np.pi*np.mod(u*n+inc*np.sin(v*2*np.pi)*.5,1))**.5
        veste((0,.30,0),(0,.56,0),.08,.86,0,360,.015,c_faixa(n=7.),1,nu=40,nv=49,rmax=.20,on=on_(7.,.6))
        for sx in(-1,1):
            i5,i9=(5,7)[sx>0],(9,11)[sx>0];a,b=JW[i5],MAO*V([sx,1,1])
            veste(a,b,.14,.86,0,360,.014,c_faixa(n=5.),i5,nu=26,nv=25,rmax=.07,on=on_(5.,.6));veste((sx*.088,.085,.002),(sx*.088,.175,.028),0,1,0,360,.014,c_faixa(n=4.),i9,nu=22,nv=25,rmax=.075,on=on_(4.,.6))
            for k in range(3):
                def om(u,v,k=k):th=(v-.5)*2.5;ph=u*1.1-.2;r_=.056-.004*k;X=JW[4 if sx<0 else 6]+V([sx*.004,.012-.020*k,0])+np.stack([sx*np.sin(ph+.5)*r_*np.cos(th),np.cos(ph+.5)*r_,np.sin(th)*r_*1.05],1);return X,CO(u,v,X)
                MB.add(*grade(om,9,13,(4,6)[sx>0],fech=False))
            # lâminas curvas
            m0=MAO*V([sx,1,1])+V([0,-.012,.012]);LN=[m0+V([sx*.010,.070,-.030]),m0,m0+V([sx*.050,-.100,.060]),m0+V([sx*.052,-.215,.150]),m0+V([sx*.004,-.268,.262])];cl_=CubicSpline(np.linspace(0,1,5),V(LN))
            def lam(u,v):t=.16+.84*u;X=cl_(t);tg=nz(cl_(t,1));lt=nz(np.cross(tg,V([sx*1.,0,.2])));nn=np.cross(tg,lt);w=.0225*np.sin(np.pi*np.clip(.18+.82*u,0,1))**.6;ph=v*2*np.pi;c9=np.cos(ph);w=w*(1-.05*np.abs(np.sin(u*31)*np.sin(u*17))*(c9<-.6));Y=X+(np.sign(c9)*np.abs(c9)**.8*w)[:,None]*lt+(np.sin(ph)*np.abs(np.sin(ph))**.4*w*.26*(1-.35*ss(.30,.0,np.abs(c9+.15))))[:,None]*nn;fb=ruido(Y*V([1,1,1]),90.)*.5+ruido(np.stack([u*4,c9*9,0*u],1),1.7,3.)*.5;g=pal(('7a6444','d8c8a4','f6ecd2','fffdf4'),np.clip(.22+.55*np.abs(c9)**2+.40*(fb-.5)*2*.7+.15*u,0,1));g=g*(1-.38*ss(.16,.04,np.abs(c9+.15))*ss(.04,.12,u)*ss(.95,.8,u))[:,None]*(1-.30*ss(.12,.0,u))[:,None];return Y,np.clip(g,0,1)
            GR.add(*grade(lam,60 if DET>.9 else 34 if DET>.6 else 26,29 if DET>.9 else 19 if DET>.6 else 15,i5));MD.add(*tubo([cl_(t) for t in(0,.08,.16,.20)],lambda u:.0105+0*u,CO,i5,12,11))
if ESP in MED:exec(open('extras3.py').read())
if GR.L:GR.fim(2)
if MB.L:MB.fim(1)
if MD.L:MD.fim(2)
if FO.L:FO.fim(1)
