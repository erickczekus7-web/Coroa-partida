# peças dos corpos livres: pelo dos espíritos, mechas de luz, dentes, barbatanas de água, bolhas (roda dentro de extras3.py)
def Wn(b):return lambda X:np.tile(np.eye(NJ)[b],(len(X),1))
OUR_=('c07a14','ffc83c','fff2a8','ffffe0');AZU=('1a5ab8','3a9ae8','a0e8ff','f4ffff')
def bolhas(L):
    for q_,r_ in L:esfera(V(q_),r_,1,AZU)
def faisca(c,r_,W=1,cs_=('d08a1c','ffd24a','fff6c0')):
    for d in((0,1,0),(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1)):cristal(V(c),d,r_*(1.7 if d[1] else 1.),r_*.30,W,cs_)
if ESPI:
    # pelo macio acompanhando a cor da pele
    def pelagem_(n,l,lg,lf):
        n=int(n*FR**.8)+60;dn=ar0.copy();ce=ce0;od=olhod(ce);dn=dn*(od>.006);dn*=np.linalg.norm((ce-(V([0,.584,.24]) if not AL else V([0,.582,.268])))*V([1. if not AL else .75,1.2,.8]),axis=1)>(.034 if not AL else .030);dn=dn*(1+.8*(ce[:,1]>.45));rnm=runas(ce,n0) if AL else 0*od;dn=dn*(rnm<.02);p=amostra(dn,n);nn=norm(p);d=fluxo(p,nn);L=l*(1+.9*ss(CB_C[1]+.10,CB_C[1]+.22,p[:,1])+.7*ss(.42,.25,p[:,1]))*rng.uniform(.65,1.25,n);fc=ss(.04,.16,olhod(p))*.6+.4;L=L*np.where(p[:,2]>.10,fc,1);c=corz(p,nn,0)[0]
        mechas(p,nn,d,L,lg*rng.uniform(.75,1.25,n)*ESPES**.8,lf*rng.uniform(.5,1.5,n),c*.97,np.clip(c*1.06+.01,0,1),pesos(p),oclusao(p,nn)**.4,seg=2 if l<.04 else 3,junta=9,cai=.18,sol=.12)
    pelagem_(17000 if not AL else 24000,.024 if not AL else .0195,.0078,.22)
    # tufos longos
    def tufo(n,ptf,l,lg,cs0,cs1,W,cai=.0):
        n=int(n*FR**.8)+24;P0=[ptf(rng.random()) for _ in range(n)];p=V([q[0] for q in P0]);d=nz(V([q[1] for q in P0]));mechas(p,d,nz(d+rng.normal(0,.16,(n,3))),l*rng.uniform(.55,1.2,n),lg*rng.uniform(.8,1.3,n)*ESPES**.6,.05+0*p[:,0],pal(cs0,rng.random(n)),pal(cs1,rng.random(n)),W(p),.95+0*p[:,0],seg=4,junta=16,cai=cai,sol=.08)
    CT=CubicSpline(np.linspace(0,1,19),CAUV)
    def caud_(t):t=.12+.86*t;c_=CT(t);T_=nz(CT(t,1)[:3]);a=rng.random()*6.283;o=np.cos(a)*V([1.,0,0])+np.sin(a)*nz(np.cross(T_,V([1.,0,0])));return c_[:3]+o*c_[3]*.9,T_*1.+o*.45
    LV0,LV1=(('d8c8f0','f0e4fa'),('f4ecff','ffffff')) if not AL else (('a898e8','dcd0fa'),('d4c4ff','ffffff'))
    tufo(1500 if not AL else 2000,caud_,.075 if not AL else .110,.0135,LV0,LV1,pesos)
    def cacho(pts,r0,cs_,W,ach=.75,nu=34):  # cacho esculpido com fios
        MD.add(*tubo(pts,lambda u:r0*np.sin(np.pi*np.clip(.16+.84*u,0,1))**.75*(1-.25*u)+.0012,lambda u,v,X:pal(cs_,np.clip(u*.95+.10*(ruido(X,20.)-.5),0,1))*(.80+.24*np.abs(np.sin(v*np.pi*7+u*5)))[:,None],W,nu,17,ach))
    def nevoa(ps,r_,n):
        c=CubicSpline(np.linspace(0,1,len(ps)),V(ps))
        def g(t):T_=nz(c(t,1));o=nz(np.cross(T_,rng.normal(size=3)));return c(t)+o*r_*np.sin(np.pi*min(1,.12+.88*t))**.6*rng.random(),T_+o*.30+V([0,.25,0])
        tufo(n,g,.085 if not AL else .115,.0165,LV0,LV1,Wn(1))
    if not AL:
        CS=('fff4ee','efe2fa','d4c0f0')
        for q in([(0,.80,.05),(.012,.90,.02),(-.018,.975,-.04),(.030,1.015,-.075)],[(.06,.79,.01),(.10,.86,-.03),(.13,.90,-.09)],[(-.06,.79,.01),(-.11,.85,-.04),(-.12,.91,-.10)],[(.0,.78,-.06),(.03,.86,-.13),(-.01,.92,-.20)]):cacho(q,.040,CS,Wn(2))
        for s_ in(-1,1):  # rolos de névoa no chão
            for k in range(3):
                a0=.6+k*1.0;ps=[V([s_*np.sin(a0+t*2.2)*(.13+.10*t),.05+.05*np.sin(t*3.1+k),-.16-np.cos(a0+t*2.2)*(.13+.09*t)]) for t in np.linspace(0,1,7)];nevoa(ps,.030,260)
        for q_,r_ in(((.30,.92,.05),.016),((-.29,.86,.10),.013),((.37,.42,.05),.015),((-.36,.40,.08),.016),((-.20,.18,.14),.011),((.24,.20,.16),.013)):faisca(q_,r_)
        # língua
    else:
        CS=('fffaf4','eadffc','b49af0','7a52d8');CS2=('fff6f0','ded0fa','9a78e4','6a3ec8')
        H0=[([(.02,.84,.02),(.05,.98,-.03),(.13,1.08,-.09),(.10,1.20,-.13),(-.02,1.26,-.13),(-.05,1.20,-.11)],.085),([(.12,.82,.0),(.20,.93,-.06),(.24,1.02,-.13),(.34,1.05,-.17),(.38,1.12,-.17)],.066),([(-.12,.82,.0),(-.17,.94,-.06),(-.13,1.03,-.13),(-.19,1.11,-.18)],.062),([(.20,.74,-.05),(.29,.82,-.12),(.34,.86,-.20),(.43,.86,-.23)],.056),([(-.20,.74,-.05),(-.30,.81,-.12),(-.33,.88,-.20),(-.42,.90,-.23)],.056),([(0,.83,-.10),(.04,.95,-.20),(-.03,1.03,-.29),(.03,1.11,-.35)],.075),([(.13,.76,-.15),(.20,.85,-.26),(.17,.92,-.35),(.25,.97,-.42)],.062),([(-.13,.76,-.15),(-.19,.86,-.26),(-.24,.90,-.35),(-.20,.98,-.41)],.062),([(0,.70,-.22),(-.03,.76,-.35),(.03,.82,-.44),(0,.90,-.49)],.062),([(.06,.86,.06),(.03,.96,.05),(.08,1.04,.0),(.06,1.10,-.03)],.046),([(-.05,.86,.06),(-.09,.94,.04),(-.06,1.01,-.01),(-.11,1.05,-.04)],.044)]
        for k,(q,r_) in enumerate(H0):cacho(q,r_*1.12,CS if k%2 else CS2,Wn(2),.62)
        HC=[(CubicSpline(np.linspace(0,1,len(q)),V(q)),r_) for q,r_ in H0]
        def cab_t(t):c,r_=HC[rng.integers(len(HC))];t=t**.8*.92;T_=nz(c(t,1));o=nz(np.cross(T_,rng.normal(size=3)));return c(t)+o*r_*.62*(1-.7*t),T_+o*.06
        tufo(2600,cab_t,.100,.0135,('cbb8f4','fff4f2'),('8a60e0','e4d8ff'),lambda p:np.tile(np.eye(NJ)[2],(len(p),1)))
        for s_ in(-1,1):
            for k in range(5):a0=.3+k*.85;ps=[V([s_*np.sin(a0+t*2.6)*(.20+.17*t),.045+.055*np.sin(t*3.1+k)+.02*(k%2),-.10-np.cos(a0+t*2.6)*(.20+.13*t)]) for t in np.linspace(0,1,8)];nevoa(ps,.048,330)
            # cílios e sobrancelha
            for k in range(4):a=np.radians(28+22*k);b=OA*V([s_,1,1])+V([s_*np.cos(a)*OE[0]*1.02,np.sin(a)*OE[1]*1.12,.004]);MD.add(*tubo([b,b+V([s_*np.cos(a)*.016,np.sin(a)*.014+.004,.008]),b+V([s_*np.cos(a)*.036,np.sin(a)*.026+.012,.004])],lambda u:.0044*(1-u)+.0006,lambda u,v,X:pal(('2a1640','4a2a70'),u),Wn(2),9,7))
        for L_ in curvas_al():
            for s_ in(-1,1):
                P_=[]
                for x,y in L_:
                    z=.45
                    for _ in range(60):
                        d=float(sdf(V([[x,y,z]]))[0])
                        if d<1e-4:break
                        z-=max(d*.95,3e-4)
                    P_.append(V([x*s_,y,z+.0055]))
                P_=[P_[0]]+[b for a,b in zip(P_[:-1],P_[1:]) if np.linalg.norm(a-b)>1e-4]
                if len(P_)>2 or np.linalg.norm(P_[0]-P_[-1])>.01:P_=P_ if len(P_)>2 else [P_[0],(P_[0]+P_[-1])/2,P_[-1]];MD.add(*tubo(P_,lambda u:.0050*np.sin(np.pi*np.clip(.10+.84*u,0,1))**.5,lambda u,v,X:pal(('c88a20','ffd45a','fff4b8'),.3+.5*ruido(X,30.)),Wn(2),max(16,len(P_)*2),7))
        for q_,r_ in(((-.40,.96,.10),.042),((.46,.86,.16),.040),((-.42,.34,.18),.040)):
            esfera(V(q_),r_,1,OUR_);anelfogo(V(q_),r_*1.55,1,rot('x',70),.0030,('e0a02c','fff0a0'));anelfogo(V(q_),r_*1.55,1,rot('x',15)@rot('z',30),.0026,('e0a02c','fff0a0'))
            for k in range(4):a=k*1.571;cristal(V(q_)+V([np.cos(a),np.sin(a),0])*r_*1.45,(np.cos(a),np.sin(a),0),r_*.75,r_*.14,1,('d08a1c','ffd24a','fff6c0'))
        for q_,r_ in(((.30,1.16,.02),.010),((-.30,1.10,-.02),.009),((.36,.36,.20),.011)):faisca(q_,r_)
if TUB:
    # dentes triangulares
    y0_=(lambda x:.402+1.5*x*x) if not BG else (lambda x:.452+.35*x*x);hb,XB=(.0165,.092) if not BG else (.0125,.115)
    for k in range(-6,7) if not BG else range(-9,10):
        x=k*(XB*.86/(6 if not BG else 9));h=hb*np.sqrt(max(0,1-(x/XB)**2))*.72;z=.55
        for _ in range(120):
            d=float(sdf(V([[x,y0_(x)+h+.006,z]]))[0])
            if d<1e-4:break
            z-=max(d*.9,3e-4)
        for s_,bn in((-1,2),(1,3)):
            if s_>0 and k%2:continue
            b=V([x,y0_(x)-s_*h*1.0,z-.015]);GR.add(*tubo([b-V([0,s_*.004,0]),b+V([0,s_*h*.62,.001]),b+V([0,s_*h*1.15,-.001])],con(.0052 if not BG else .0048),gr('dcd4c0','ffffff'),bn,8,7))
    MD.add(*esf((0,.392 if not BG else .444,(.265 if not BG else .345)),(.060 if not BG else .070,.010,.050),lambda X,q:pal(('8a2a3a','e0707e'),.4+.5*ruido(X,50.)),3,12,17))
    if not BG:bolhas([((.33,.66,.10),.026),((.38,.60,.02),.015),((-.34,.62,.16),.019),((-.30,.30,.22),.017),((.36,.26,.14),.013),((-.38,.44,-.10),.020),((.20,.74,-.20),.014)])
    else:
        AG2=('1c6a90','3ab0cc','8ae8ec','e0fff4');FGA=('1a90b0','4ae0e8','c8fff8','80f0f0','2aa8c8')
        def fiapo(b,pts,r_,W,cs_=AG2,ach=.35):b=V(b,float);MD.add(*tubo([b]+[b+V(q,float) for q in pts],lambda u:r_*(1-u)**.65+.0008,lambda u,v,X:pal(cs_,np.clip(u+.15*(ruido(X,24.)-.5),0,1))*(.82+.22*np.abs(np.sin(v*18+u*6)))[:,None],W,20,9,ach))
        for sx in(-1,1):
            O_,C_,M2=[q*V([sx,1,1]) for q in(OMB,COT,MAO)];w1=lambda X:pesos(X)
            for k in range(9):t=.18+.095*k;b=(O_*(1-t*2)+C_*t*2) if t<.5 else (C_*(2-2*t)+M2*(2*t-1));b=b+V([0,0,-.055*(1-.6*t)]);fiapo(b,[(sx*.02,-.010,-.045),(sx*.045,-.004+.02*(k%2),-.095),(sx*.06,.014-.03*(k%2),-.150-.02*(k%3))],.0165,w1)
            for k in range(4):b=V([sx*.115,.42,-.02-.07*k]);fiapo(b,[(sx*.02,-.035,-.02),(sx*.03,-.075,-.05),(sx*.02,-.110,-.10)],.0125,w1)
        for k in range(12):
            t=k/11;b=V([0,.645+.285*t,-.50])
            while float(sdf(b[None])[0])>0 and b[2]<.1:b[2]+=.002
            fiapo(b+V([0,0,.006]),[(.0,.004,-.045),(.010*(-1)**k,.014,-.090),(-.008,.034+.02*(k%2),-.140-.02*(k%3))],.0205,pesos)
        for k in range(9):z=-.20-.055*k;c_=np.array([np.interp(-z,-CAUV[:,2],CAUV[:,j]) for j in range(4)]);b=V([0,c_[1]+c_[3]*.9,z]);fiapo(b,[(.0,.030,-.030),(.008*(-1)**k,.060,-.075),(0,.075,-.120)],.0115,pesos)
        # fita de luz que sai da cauda
        FT_=[(0,.80,-.825),(.03,.93,-.90),(.10,1.04,-.89),(.06,1.13,-.80),(-.06,1.16,-.76),(-.10,1.23,-.70),(-.02,1.29,-.66),(.09,1.28,-.64)]
        for o_,r_,cs_ in((0,.034,('2a88b0','7adce0','f4e8a0','e8fff4')),(.016,.018,('e8c050','fff0a0','c0fff4','ffffff'))):MD.add(*tubo([V(q)+V([o_,o_*.6,0]) for q in FT_],lambda u:r_*np.sin(np.pi*np.clip(.18+.80*u,0,1))**.7+.0008,lambda u,v,X:pal(cs_,u)*(.80+.25*np.abs(np.sin(v*16+u*22)))[:,None],14,56,11,.42))
        for q,l in(((.0,.345,.02),.10),((.09,.36,.10),.08),((-.09,.36,.08),.08),((.05,.35,-.14),.09),((-.05,.35,-.12),.09)):chama(V(q)+V([0,.03,0]),(0,-1,-.45),l,l*.15,1,2,FGA)
        bolhas([((-.30,.82,.16),.034),((.24,.84,.12),.024),((.40,.68,-.10),.020),((-.42,.70,-.05),.018),((-.26,.28,.20),.016),((.32,.24,.18),.018)])
if CAR:
    for k in range(4):
        n_=15+2*k;s_,i=((-1,1)[k%2],1+k//2);NOVOS.append((f'rabo{k}a',1,PER[i][0]*V([s_,1,1]),'pata',(s_,i,0)));NOVOS.append((f'rabo{k}b',n_,PER[i][1]*V([s_,1,1]),'pata',(s_,i,1)))
    # serrilha dentro das pinças e espinhos na borda da casca
    for sx in(-1,1):
        bn=(5,7)[sx>0]
        for k in range(6):
            y=.612+.026*k
            for dx,lim in((1,.60),(-1,.28)):
                x=.445;z=.312+.05*(y-.6)
                while float(sdf(V([[x,y,z]]))[0])>0 and dx*(lim-x)>0:x+=dx*.002
                if dx*(lim-x)>.01:GR.add(*esf((x*sx+dx*sx*.002,y,z),(.0115*(1-.09*k),.0100*(1-.09*k),.0115),lambda X,q:pal(('e8a860','ffe8b8'),q[:,1]*.5+.5),bn,8,11))
        for k in range(7):
            g=np.radians(62+17*k);o=V([np.sin(g)*sx,0,np.cos(g)]);b=V([o[0]*.300,.352,-.025+o[2]*.240]);MD.add(*tubo([b-o*.012,b+o*.014+V([0,.002,0]),b+o*.034+V([0,.012,0])],con(.0135),lambda u,v,X:pal(('c8341a','ff8a4a','ffd890'),u),Wn(2),10,9))
        for a,b,c_,e in PER:pass
        for pr in((.050,.505,.045),):pass
    for k in range(26):  # verruguinhas claras na casca
        a=rng.uniform(-2.6,2.6);h=rng.uniform(.05,.95);q=V([np.sin(a)*np.cos(h),np.sin(h),-np.cos(a)*np.cos(h)]);c_=V([0,.415,-.025])+q*V([.279,.204,.224]);MD.add(*esf(c_,(rng.uniform(.005,.0085),)*3,lambda X,q:pal(('ff8a4a','ffc890'),q[:,1]*.5+.5),Wn(2),6,9))
    bolhas([((.30,.80,.05),.030),((.34,.72,.12),.014),((-.34,.24,.32),.018),((.52,.30,.20),.014),((-.50,.36,-.10),.013)])
    PZN.update({1:qz(('x',-4.)),4:qz(('y',-24.),('z',-34.)),5:qz(('z',-14.),('x',-6.),('y',14.)),6:qz(('y',22.),('z',-14.),('x',22.)),7:qz(('x',34.),('y',6.))})
