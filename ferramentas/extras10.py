# pelo, chifres, colares de dentes, couro e gelo de Glacin, Glacior e Yetarion (roda no fim de extras9.py)
GL=Pc();GEL_=('06347e','1672cc','58bcf2','d8f6ff');DEN=('9c7a48','ecd8aa','fffaea');COU=('2a120a','70381a','b0703c')
def prisma(P_,R_,W,cs_=GEL_,n=6,ach=1.,torc=0.,tom=(0.,1.),rug=.10,seed=0,ref=None):  # cristal lapidado: anéis de n lados, faces planas
    P_=V(P_,float);R_=V(R_,float);r9=np.random.default_rng(seed);T=nz(np.gradient(P_,axis=0));A=[]
    for i,t in enumerate(T):
        a=nz(np.cross(t,V([.13,.21,1.]) if ref is None else V(ref,float)));b=np.cross(t,a);g=np.arange(n)*2*np.pi/n+torc*i;A.append(P_[i]+((np.cos(g)*ach)[:,None]*a+np.sin(g)[:,None]*b)*(R_[i]*(1+r9.uniform(-rug,rug,n)))[:,None])
    A=np.stack(A);Q=[];N_=[];C_=[];I_=[];o=0;u=np.linspace(0,1,len(P_))
    for i in range(len(P_)-1):
        for k in range(n):
            q=V([A[i,k],A[i,(k+1)%n],A[i+1,(k+1)%n],A[i+1,k]]);m=np.cross(q[2]-q[0],q[3]-q[1]);m=nz(m);cm=(P_[i]+P_[i+1])/2
            if m@(q.mean(0)-cm)<0:m=-m
            br=r9.uniform(-.16,.16)+.22*m[1];uu=V([u[i],u[i],u[i+1],u[i+1]]);c=pal(cs_,np.clip(tom[0]+(tom[1]-tom[0])*uu+br+.18*(ruido(q,40.)-.5)+V([.08,-.05,.08,-.05]),0,1));f=[(0,1,2),(0,2,3)]
            if np.cross(q[1]-q[0],q[2]-q[0])@m<0:f=[(0,2,1),(0,3,2)]
            Q.append(q);N_.append(np.tile(m,(4,1)));C_.append(c);I_+=[(o+x,o+y,o+z) for x,y,z in f];o+=4
    Q=np.concatenate(Q);GL.add(Q,np.concatenate(N_),np.clip(np.concatenate(C_),0,1),W(Q) if callable(W) else osso(W,len(Q)),V(I_,int))
def caco(b,d,L,r,W,seed=0,n=6,tom=(.15,1.)):b=V(b,float);d=nz(V(d,float));prisma([b-d*L*.12,b+d*L*.10,b+d*L*.62,b+d*L],[r*.80,r,r*.72,r*.03],W,n=n,seed=seed,tom=tom,rug=.16)
def dente(b,d,L,r,W,cs_=DEN):b=V(b,float);d=nz(V(d,float));MD.add(*tubo([b-d*L*.12,b+d*L*.45+V([0,0,.003]),b+d*L],lambda u:r*np.sqrt(np.clip(1.02-u,0,1))*(1-.25*u)+.0004,lambda u,v,X:np.clip(pal(cs_,.18+.80*u+.25*(ruido(X,70.)-.5)),0,1),W,9,9))
def pelo9(n,f_,l0,l1,lg,lift,cs0,cs1,dirf=None,cai=.22,sol=.16,junta=14,seg=3,W=None):  # mechas compridas em uma região: f_(centro, normal) -> densidade
    n=max(int(n*(.78 if DET==1 else 1.)),12);ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);ce=P[I].mean(1);nc=N[I[:,0]];w=ar*np.clip(f_(ce,nc),0,None)
    if w.sum()<=0:return
    fx=ESPES**.72
    if DET<.5 and GLN:seg=2;n=int(n*(2.6 if VOX>.02 else 1.7));fx=min(fx,1.75);cs0=[*cs0[1:],cs0[-1]]
    p=amostra(w,n);nn=norm(p);d=nz((dirf(p,nn) if dirf else fluxo(p,nn))+rng.normal(0,sol,(n,3)));l=rng.uniform(l0,l1,n)*(1 if callable(l1)==False else 1);mechas(p,nn,d,l,lg*rng.uniform(.75,1.3,n)*fx,lift*rng.uniform(.55,1.35,n),pal(cs0,rng.random(n)),pal(cs1,rng.random(n)),(W or pesos)(p),np.clip(oclusao(p,nn),0,1)**.6,seg=seg,junta=max(2,int(junta*min(1,n/2500))) if n<2500 else junta,cai=cai,sol=.10)
def chifre(pts,r0,W,cs_,an=16):
    MD.add(*tubo(pts,lambda u:r0*(1-u)**.80*(1+.055*np.sin(u*an*6.283)*ss(1.,.6,u))+.0012,lambda u,v,X:np.clip(pal(cs_,np.clip(.15+.75*u+.18*np.sin(u*an*6.283)+.35*(ruido(X*V([1,.5,1]),60.)-.5),0,1))*(.86+.24*ruido(X,150.))[:,None],0,1),W,64 if DET>.5 else 30,17 if DET>.5 else 11))
eol=lambda c:ss(.006,.020,olhod(c))
if GLN:
    B0,B1=('6673c6','9ba6e2','cdd4f5'),('ccd3f5','eef0fd','ffffff');Z0,Z1=('3f4ba0','5f6cc0','8792d4'),('7a87d0','a8b2e8','d4daf6')
    pel=lambda c,n:(1-pele9(c,n)*.93)*ss(.045,.075,np.linalg.norm(_ag(c)-V([.180,.765,.0]),axis=1))
    pelo9(NPEL*.50,lambda c,n:pel(c,n)*eol(c)*(1.3-.5*ss(.3,.5,c[:,1])),.020,.040,.0110,.40,B0,B1,cai=.18,junta=12)
    pelo9(NPEL*.22,lambda c,n:pel(c,n)*ss(.018,.05,olhod(c))*ss(.16,.24,c[:,1])*(1-ss(.10,.24,c[:,2])*ss(.17,.12,np.abs(c[:,0]))),.055,.095,.0150,.62,B0,B1,cai=.20,junta=16,seg=4)
    pelo9(NPEL*.10,lambda c,n:pel(c,n)*ss(.30,.10,c[:,1]),.030,.055,.0120,.45,Z0,Z1,cai=.45)
    pelo9(NPEL*.05,lambda c,n:pel(c,n)*ss(.66,.74,c[:,1])*ss(.16,.11,np.abs(c[:,0])),.060,.095,.0150,.70,B0,B1,lambda p,n:nz(n*.4+V([0,.15,-.8])),cai=.10,seg=4)
    pelo9(NPEL*.045,lambda c,n:ss(.060,.035,np.linalg.norm((_ag(c)-V([.095,.585,.262]))*V([.6,1,1]),axis=1)),.018,.030,.0085,.40,B0,B1,lambda p,n:nz(np.stack([np.sign(p[:,0])*.95,.30+0*p[:,0],-.1+0*p[:,0]],1)))
    pelo9(NPEL*.05,lambda c,n:ss(.10,.05,np.hypot(c[:,0],(c[:,1]-.44)*1.2))*(c[:,2]>.15),.034,.060,.0110,.45,B0,B1,lambda p,n:nz(np.stack([p[:,0]*5,-1+0*p[:,0],.25+0*p[:,0]],1)),cai=.4)
    for s in(-1,1):
        b=ES((.168,.775,.015),s);MD.add(*esf(b+V([s*.030,.012,.0]),(.043,.082,.043),lambda X,q:np.clip(pal(('c8ae86','f0e0c2','fffaea'),.55+.3*q[:,1]+.3*(ruido(X,60.)-.5)-.30*ss(.0,-.6,q[:,1])),0,1),2,16,21,R=rot('z',-s*26)@rot('x',8)))
        w=5 if s<0 else 7;m=ES(MAOG,s);caco(m+V([s*.030,-.010,.030]),(s*.86,-.55,.30),.150,.0150,w,seed=3+s,tom=(.45,1.))
        for k,x in enumerate((-1.3,-.35,.6,1.5)):dente(m+V([s*(x*.030-.008),-.050,.070]),(0,-1,.12),.022,.0068,w,('5a7ac8','a8c8f4','f0faff'))
        for x in(-1.1,0,1.1):dente(ES((.130+x*.034,.016,.300),s),(0,-.35,1),.022,.0080,9 if s<0 else 11,('5a7ac8','a8c8f4','f0faff'))
    # colar de dentes
    def fr(x,y):
        z=np.linspace(.55,0,600);k=np.nonzero(sdf(np.stack([x+0*z,y+0*z,z],1))<0)[0];return V([x,y,z[k[0]]]) if len(k) else V([x,y,.2])
    A=[fr(x,.318-.040*np.cos(x*6.5)+.02)+V([0,0,.030]) for x in np.linspace(-.235,.235,15)];MD.add(*tubo(A,lambda u:.0062+0*u,lambda u,v,X:pal(COU,.3+.5*ruido(X,60.)),1,40,7));C9=CubicSpline(np.linspace(0,1,15),V(A))
    for k in range(13):t=.05+.90*k/12;q=C9(t);dente(q+V([0,.004,.004]),(q[0]*.5,-1,.16),.060*(1.12-.35*abs(t-.5)*2)*(1+.12*(k%2)),.0145,1)
    for k in range(9):a=k*.7+.3;r=.42+.05*(k%3);folha((np.sin(a)*r,.10+.08*(k%4),np.cos(a)*r),(0,1,.2),(np.sin(a),0,np.cos(a)),.0,.0,DEN,np.eye(NJ)[1]) if 0 else None
if YET:
    B0,B1=('7f75b0','a79ecc','cfc9e4'),('cfc9e6','eceaf6','fdfcff')
    if YTR:M0,M1=('4e3a6e','765f92','9d88b0'),('9a84ae','c3b1cc','e6dae8')
    else:M0,M1=('655a98','8e84b8','b6aed4'),('b4acd4','dcd8ec','f8f6fd')
    pel=lambda c,n:(1-pele9(c,n))*eol(c);H=HC;hd=lambda c:c[:,1]>NEC
    pelo9(NPEL*(.46 if GIO else .34),lambda c,n:pel(c,n)*(1-.6*ss(CIN,CIN-.12,c[:,1])*ss(CIN-.16,CIN-.10,c[:,1])),.012,.024,.0070,.24,B0,B1,cai=.25,junta=10,seg=2)
    # juba: testa para trás, nuca, ombros e costas
    topo=lambda c,n:ss(.035,.065,HL_(c)[:,1])*hd(c)*ss(.070,.045,HL_(c)[:,2]);nuca=lambda c,n:hd(c)*ss(-.01,-.05,HL_(c)[:,2])
    pelo9(NPEL*.075,topo,.070*HM,.125*HM,.0125,.62,B0,B1,lambda p,n:nz(np.stack([p[:,0]*3.5,.42+0*p[:,0],-1+0*p[:,0]],1)),cai=.14,seg=4)
    pelo9(NPEL*.10,nuca,.090*HM,(.160 if GIO else .20)*HM,.0140,.60,M0,M1,lambda p,n:nz(np.stack([p[:,0]*3.,-.35+0*p[:,0],-1+0*p[:,0]],1)),cai=.30,seg=4)
    pelo9(NPEL*.05,lambda c,n:hd(c)*ss(.055,.075,np.abs(HL_(c)[:,0]))*ss(.025,-.02,HL_(c)[:,2])*ss(-.10,-.02,HL_(c)[:,1]),.045*HM,.085*HM,.0105,.42,B0,B1,lambda p,n:nz(np.stack([np.sign(p[:,0])*.35,-.65+0*p[:,0],-.75+0*p[:,0]],1)),cai=.30)
    cost=lambda c,n:ss(-.15,-.65,n[:,2])*ss(CIN+.02,CIN+.10,c[:,1])*(c[:,1]<NEC+.05)*ss(TR[0][1][0]*1.5,TR[0][1][0]*1.1,np.abs(c[:,0]))
    pelo9(NPEL*(.10 if GIO else .19),cost,.060 if GIO else .13,.115 if GIO else .26,.0130 if GIO else .0170,.55 if GIO else .50,M0,M1,lambda p,n:nz(np.stack([p[:,0]*(1.2 if GIO else 2.6),-1+0*p[:,0],-.50+0*p[:,0]],1)),cai=.35,seg=4,junta=16)
    omb=lambda c,n:np.maximum.reduce([ss(BRR[0]*2.1,BRR[0]*1.2,np.linalg.norm(c-BR7[s][0]-V([0,.012,-.01]),axis=1)) for s in(-1,1)])*ss(-.3,.4,n[:,1]+.4*np.abs(n[:,0]))
    pelo9(NPEL*.07,omb,.035,.070 if GIO else .100,.0115,.45,M0 if YTR else B0,M1 if YTR else B1,lambda p,n:nz(np.stack([np.sign(p[:,0])*.7,-.75+0*p[:,0],-.35+0*p[:,0]],1)),cai=.30)
    ant=lambda c,n:np.maximum.reduce([ss(.055,.03,np.linalg.norm(c-(BR7[s][1]*.75+BR7[s][2]*.25),axis=1)) for s in(-1,1)]);pelo9(NPEL*.030,ant,.030,.055,.0095,.55,B0,B1,cai=.2)
    can=lambda c,n:np.maximum.reduce([ss(.075,.04,np.linalg.norm((c-(PN[s][1]*.35+PN[s][2]*.65))*V([1,.7,1]),axis=1)) for s in(-1,1)])*ss(.10,.13,c[:,1]);pelo9(NPEL*.040,can,.024,.044,.0095,.40,B0,B1,cai=.3)
    # chifres
    CH=('8c7ca8','d6cce2','fbf8ff') if GIO else ('9a86ae','d8cadd','f8f2f8');K=HM
    HP=[(.045,.070,.030),(.082,.098,.028),(.128,.128,.012),(.150,.185,.004),(.138,.245,.010),(.112,.292,.024)] if GIO else [(.045,.070,.030),(.095,.092,.030),(.150,.130,.016),(.178,.205,.004),(.166,.285,.008),(.128,.345,.022),(.104,.376,.034)]
    for s in(-1,1):chifre([HC+ES(q,s)*K for q in HP],.0255*K if GIO else .0320*K,2,CH,13 if GIO else 17)
    # dentes da boca
    for s in(-1,1):
        dente(HC+ES((.026,-.076,.116),s)*K,(s*.10,1,.10),.022*K,.0054*K,3,('c8bca8','f2ece0','ffffff'));dente(HC+ES((.017,-.066,.124),s)*K,(0,-1,.05),.015*K,.0044*K,2,('c8bca8','f2ece0','ffffff'))
        for x in(.006,.0):dente(HC+ES((x+.004,-.0675,.124),s)*K,(0,-1,0),.0075*K,.0034*K,2,('c8bca8','f2ece0','ffffff'))
    # garras
    for q in DEM:a,b=V(q[-2][:3]),V(q[-1][:3]);dente(b,nz(b-a),.030*gm,.0072*gm,7,('4a3a5c','a898b8','f0eaf4'))
    for s in(-1,1):
        for q in DPE[s][3]:a,b=V(q[-2][:3]),V(q[-1][:3]);dente(b+V([0,.004,0]),nz(nz((b-a)*V([1,0,1]))+V([0,-.30,0])),.026*PEM,.0085*PEM,9 if s<0 else 11,('4a3a5c','a898b8','f0eaf4'))
    cco=lambda u,v,X:np.clip(pal(COU,.32+.55*(ruido(X,26.)-.3)+.25*(ruido(X,90.,3.)-.5))*(.84+.30*ruido(X,260.))[:,None],0,1)
    def faixa9(a,b,t0,t1,r,W,n=7,e=.0085,sobra=2,seed=0):  # tiras de couro enroladas no membro
        a,b=V(a,float),V(b,float);u_=nz(b-a);e1=nz(np.cross(u_,V([.12,.2,1.])));e2=np.cross(u_,e1);L=np.linalg.norm(b-a);r9=np.random.default_rng(seed)
        def sup9(t,g):o=e1*np.cos(g)+e2*np.sin(g);c=a+u_*L*t;R_=np.linspace(.012,r*2.3,60);d=sdf((c+o*R_[:,None]).astype('f4'));k=np.nonzero(d>0)[0];return c+o*(R_[k[0]] if len(k) else r)
        for k in range(n):
            t=t0+(t1-t0)*k/(n-1);inc=r9.uniform(-.045,.045);f0=r9.uniform(0,6.28);pts=[sup9(np.clip(t+inc*np.sin(g+f0)*.5,0,1),g) for g in np.linspace(0,2*np.pi,17)];c0=a+u_*L*t;pts=[c0+(q-c0)*1.05 for q in pts];MD.add(*tubo(pts,lambda u:e*(1+.18*np.sin(u*23+k)),cco,W,33 if DET>.5 else 18,7))
        for k in range(sobra):
            g=r9.uniform(0,6.28);q=sup9(t0+.1*(t1-t0),g);o=nz(q-a-u_*((q-a)@u_));d=nz(o*.8+u_*.3+V([0,-.8,0]));l=r*r9.uniform(1.2,2.0);tira9([q,q+d*l*.5+o*l*.15,q+d*l],r*.20,W,o)
    def tira9(P_,w,W,no):  # ponta de couro chata e rasgada
        C_=CubicSpline(np.linspace(0,1,len(P_)),V(P_,float));no=nz(V(no,float))
        def f(u,v):X=C_(u);T_=nz(C_(u,1));l=nz(np.cross(T_,no));x=v*2-1;return X+(x*w*(1-.75*u**2))[:,None]*l+(.12*w*np.sin(u*9))[:,None]*no,np.clip(cco(u,v,X)*(1-.25*ss(.6,1.,np.abs(x)))[:,None],0,1)
        MB.add(*grade(f,14,7,W,fech=False))
    faixa9(BR7[-1][1],BR7[-1][2],.36,.86,BRR[3]*1.35,5,7 if GIO else 6,.0092*HM,2,1);faixa9(BR7[1][1],BR7[1][2],.36,.90,BRR[3]*1.35,7,8 if GIO else 6,.0092*HM,1,2)
    for s in(-1,1):faixa9(PN[s][1],PN[s][2],.66,1.0,PR_[3]*1.35,9 if s<0 else 11,6,.0100*HM,2,4+s)
    # braçadeira com pontas soltas no braço livre
    a,b,_=BR7[1];faixa9(a,b,.58,.74,BRR[1]*1.2,6,3,.0090*HM,0,9);q=a*.36+b*.64;o=V([.75,.30,-.55])
    for k in range(4):d=nz(o+V([.1*k,.35-.28*k,-.1]));l=(.085,.115,.075,.10)[k];tira9([q+o*.040,q+o*.04+d*l*.5+V([0,.012,0]),q+o*.04+d*l],.0125,6,(0,1,.4))
    # cinto e tanga de couro rasgado
    s_real=sdf;sdf=lambda p:(lambda a:un(tronco_(a),np.minimum(pcox(p.astype('f4'),-1),pcox(p.astype('f4'),1)),.03))(np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1).astype('f4')).astype('f4')
    for k,(dy,o_) in enumerate(((.016,.010),(-.004,.014),(-.022,.011))):veste((0,CIN+dy-.012,-.008),(0,CIN+dy+.012,-.008),0,1,0,360,o_,cco,1,nu=6,nv=49,rmax=.4,borda=.005,on=lambda u,v,k=k:.004*np.sin(v*40+k*2))
    sdf=s_real;Rq=TR[3][1][0];zf_=TR[3][1][2]/Rq;fz=TR[3][1][2]
    ct9=lambda u,v,X:np.clip(pal(COU,.42+.30*np.sin(v*23+2*np.sin(v*7)+u*1.5)+.35*(ruido(X,24.)-.5))*(.86+.24*ruido(X,170.))[:,None]*(1-.35*ss(.82,1.,u))[:,None],0,1);lc=.135 if GIO else .165
    for g0,g1,l,ab_,sd in((-26,28,1.18,.030,1),(24,82,.80,.075,2),(78,130,.72,.085,3),(126,234,.95,.070,4),(230,284,.74,.085,5),(278,336,.82,.075,6)):
        pano([(CIN+.006,Rq*1.16,-.008),(CIN-lc*.45*l,Rq*1.16+ab_*.7,-.004),(CIN-lc*l,Rq*1.16+ab_*1.15,-.006)],g0,g1,ct9,Wn(1),.50,3,6,.030,20,33,sd,0.,max(zf_*1.05,.82))
    for k,(x,l) in enumerate(((-.022,.145),(.006,.185),(.030,.150),(-.050,.105),(.055,.110))):z=fz+.032;tira9([(x,CIN-.004,z),(x*1.25,CIN-l*.5,z+.030),(x*1.5+.006*np.sin(k*3),CIN-l*1.05,z+.030)],.0145,1,(0,.1,1))
    for q_,e_ in(((0,CIN,fz+.030),(1.2,.9,.7)),((-.026,CIN+.006,fz+.030),(1.2,.7,.6)),((.026,CIN+.004,fz+.030),(1.2,.7,.6))):bola(q_,.0185*HM,1,COU,MD,esc=e_)
    # colar de dentes
    def pf9(g,y,off):
        o=V([np.sin(g),0,np.cos(g)]);R_=np.linspace(.42,.0,421);q=V([0,y,.0])+o*R_[:,None];a=q.copy();a[:,0]=np.abs(a[:,0]);d=np.minimum(tronco_(a.astype('f4')),pesc_(a.astype('f4')));k=np.nonzero(d<0)[0];return q[k[0]]+o*off if len(k) else q[-1]+o*.08
    yt,yb=NEC+.004,NEC-(.082 if GIO else .092);nd=17 if GIO else 19;A=[pf9(g,yb+(yt-yb)*(.5-.5*np.cos(g))**.75,.011) for g in np.linspace(-np.pi,np.pi,33)];MD.add(*tubo(A,lambda u:.0050*HM+0*u,cco,1,64 if DET>.5 else 36,7));C9=CubicSpline(np.linspace(0,1,33),V(A))
    for k in range(nd):t=.24+.52*k/(nd-1);q=C9(t);o=nz(q*V([1,0,1]));dente(q+o*.004,nz(V([0,-1,0])+o*.30),(.052 if k%2 else .040)*HM*(1.15-.5*abs(t-.5)*3.0*.5),.0078*HM,1,DEN);k%3==1 and bola(q+o*.006,.0085*HM,1,COU,MD)
    # lança de gelo
    c0=MAOL;e_=LT1-LT0;G=[c0+LA*t for t in np.linspace(LT0,LT1*(.42 if GIO else .52),11)];rl=.0150*HM;g9_=np.random.default_rng(4);prisma([q+g9_.normal(0,.0022,3) for q in G],[rl*x for x in(.55,.92,1.,1.06,.98,1.04,1.,1.08,1.02,1.12,1.25)],5,n=7,torc=.22,tom=(.10,.62),rug=.12,seed=1)
    f_=nz(np.cross(LA,V([0,0,1.])));pt9=G[-1]
    if GIO:  # garfo de duas pontas
        for s,l in((-1,.92),(1,1.)):
            L9=(LT1-LT1*.42)*l*1.02;prisma([pt9-LA*.03,pt9+LA*.045+f_*s*.018,pt9+LA*L9*.40+f_*s*.029,pt9+LA*L9*.75+f_*s*.026,pt9+LA*L9+f_*s*.012],[.015,.0165,.0140,.0100,.0006],5,n=6,tom=(.45,1.),seed=5+s)
        for k in range(5):o=nz(f_*np.cos(k*1.3)+np.cross(LA,f_)*np.sin(k*1.3)+LA*.8);caco(pt9-LA*.012+o*.006,o,.040,.0085,5,seed=k)
    else:  # lâmina larga lapidada
        L9=.40;nb=np.cross(LA,f_)
        def lam(sg):
            U=[(0,.024),(.05,.034),(.085,.086),(.120,.060),(.21,.064),(.33,.040),(.48,.0)];Q=[]
            for (u0,w0),(u1,w1) in zip(U[:-1],U[1:]):
                for s in(-1,1):
                    e0,e1=.020*(1-u0/.52),.024*(1-u1/.52);q=V([pt9+LA*u0+nb*sg*e0,pt9+LA*u0+f_*s*w0,pt9+LA*u1+f_*s*w1,pt9+LA*u1+nb*sg*e1]);Q.append(q)
            return Q
        o=0;PQ,NQ,CQ_,IQ=[],[],[],[]
        for sg in(-1,1):
            for q in lam(sg):
                m=nz(np.cross(q[1]-q[0],q[2]-q[0])+np.cross(q[2]-q[0],q[3]-q[0])+1e-12);m=m if m@nb*sg>0 else -m;t=((q-pt9)@LA)/.48;c=np.clip(pal(GEL_,np.clip(.40+.60*t+V([.22,-.18,-.18,.22])+g9_.uniform(-.08,.08)+.25*(ruido(q,30.)-.5),0,1)),0,1);i=[(0,1,2),(0,2,3)]
                if np.cross(q[1]-q[0],q[2]-q[0])@m<0:i=[(0,2,1),(0,3,2)]
                PQ.append(q);NQ.append(np.tile(m,(4,1)));CQ_.append(c);IQ+=[(o+x,o+y,o+z) for x,y,z in i];o+=4
        X=np.concatenate(PQ);GL.add(X,np.concatenate(NQ),np.concatenate(CQ_),osso(5,len(X)),V(IQ,int))
        for k in range(8):a_=k*.785;o=nz(f_*np.cos(a_)+nb*np.sin(a_)+LA*(.55 if k%2 else -.5));caco(pt9+LA*(.010 if k%2 else -.012)+o*.010,o,.060 if k%2 else .042,.0115,5,seed=20+k)
    # lascas de gelo no corpo
    r9=np.random.default_rng(8)
    if YTR:
        for s in(-1,1):
            w=4 if s<0 else 6;a=BR7[s][0]
            for k in range(9):g=r9.uniform(-1.0,1.0);d=nz(V([s*(.55+.45*np.cos(g)),.55+.55*r9.random(),np.sin(g)*.9-.1]));caco(a+d*BRR[0]*.95,nz(d+V([0,.35,0])),r9.uniform(.105,.180),r9.uniform(.020,.031),w,seed=40+k+s)
        a,b=BR7[1][1],BR7[1][2]
        for k in range(6):q=a*(1-k*.10)+b*k*.10;d=nz(V([.80,.05,-.75])+r9.normal(0,.22,3));caco(q+d*BRR[2]*.8,nz(d+V([0,-.35 if k>2 else .3,0])),r9.uniform(.085,.140),r9.uniform(.016,.024),7,seed=60+k)
    else:
        a,b=BR7[1][1],BR7[1][2]
        for k in range(3):q=a*(.92-k*.12)+b*(.08+k*.12);d=nz(V([.8,.30,-.5])+r9.normal(0,.2,3));caco(q+d*BRR[2]*.75,nz(d+V([0,.5,0])),r9.uniform(.040,.062),.0095,7,seed=70+k)
GL.fim(11)
