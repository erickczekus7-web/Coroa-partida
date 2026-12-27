# Marelis, Gorbin, Gorath, Velbin e Umbralis (roda dentro de extras3.py)
def posa(q1,alvos,polos,pernas,q2):  # mãos no lugar pedido (coordenadas do mundo, já na pose)
    R1=_mq(q1);RM={};PZN.update({1:q1,2:q2,**pernas})
    for sx,(k0,k1) in((-1,(4,5)),(1,(6,7))):
        H0,H1,M_n=JW[k0],JW[k1],MAO*V([sx,1,1]);S0=JW[1]+R1@(H0-JW[1]);a_,b_=np.linalg.norm(H1-H0),np.linalg.norm(M_n-H1);D_=V(alvos[sx],float)-S0;d_=np.clip(np.linalg.norm(D_),abs(a_-b_)*1.05,(a_+b_)*.985);u_=nz(D_);co=np.clip((a_*a_+d_*d_-b_*b_)/(2*a_*d_),-1,1);po=V(polos[sx],float);po=nz(po-u_*(po@u_));EL=S0+u_*a_*co+po*a_*np.sqrt(max(1-co*co,0));FM=S0+u_*d_
        qa=_q2(H1-H0,R1.T@(EL-S0));Ra=_mq(qa);qb=_q2(M_n-H1,Ra.T@R1.T@(FM-EL));PZN[k0],PZN[k1]=qa,qb;dm=nz(M_n-H1);lt=nz(np.cross(dm,V([0,0,1.])));RM[sx]=(M_n+np.cross(lt,dm)*(.034 if ESP in PUNHO else .022)*gb+dm*.012*gb,(R1@Ra@_mq(qb)).T,k1)
    return RM
def leva(rm,off):m_,Rt,_=rm;return m_+Rt@V(off,float)  # deslocamento no mundo -> lugar na malha, preso à mão
def vara(rm,pts,raio,cor,nu=40,nv=13,ach=1):MD.add(*tubo([leva(rm,p) for p in pts],raio,cor,rm[2],nu,nv,ach))
def pedra(c,r,W,cor,R=np.eye(3),sem=0,nu=15,nv=21,dz=.30):
    o=rng.random(3)*9;W0_=W;W=W if np.isscalar(W) or callable(W) else (lambda X:np.tile(W0_,(len(X),1)))
    def fn(q):n=ruido(q+o,2.1);m=ruido(q+o,5.,3.);return q*(1+dz*(np.round(n*5)/5*.6+n*.4-.5)+.12*(m-.5))[:,None]
    MD.add(*esf(c,V(r)*1.,lambda X,q:cor(q[:,1]*.5+.5,q[:,0]*.5+.5,X),W,nu,nv,R=R,fn=fn))
def gemas(c,n,L_,r_,W,dirs,esp_=.4,cs_=(('3a1290','8038e8','d8b0ff'),('4a1a9a','9a50f0','f0d8ff'))):
    for k in range(n):d=nz(V(dirs,float)+rng.normal(0,esp_,3));cristal(V(c)+rng.normal(0,.35,3)*r_-d*.012,d,rng.uniform(*L_),r_*rng.uniform(.75,1.25),W,cs_[k%2])
def barba(m,l,cs0,cs1,larg=.050,y0=.604,wd=.0085,cai=.12):
    m=int(m*FR**.8)+30;x=rng.uniform(-larg,larg,m);t=np.abs(x)/larg;p=Tf(np.stack([x,y0+.030*t*t+rng.normal(0,.007,m),.468-5.5*x*x+rng.normal(0,.006,m)],1));nn=nz(np.stack([x*9,0*x-.3,1+0*x],1));mechas(p,nn,nz(np.stack([x*1.6,0*x-1.,.20+0*x],1)),l*rng.uniform(.6,1.15,m)*(1-.62*t**1.5),wd*rng.uniform(.8,1.3,m)*ESPES**.7,.10+0*x,pal(cs0,rng.random(m)),pal(cs1,rng.random(m)),osso(3,m)*.55+osso(2,m)*.45,.85+.2*rng.random(m),seg=4,junta=22,cai=cai,sol=.05)
def esfera(c,r,W,cs_=CSE if 0 else ('4a14b8','8a40f0','d0a0ff','fbf0ff')):FG.add(*esf(c,(r,)*3,lambda X,q:(lambda g,h:g*(1-h)[:,None]+h[:,None])(pal(cs_,ss(.20,.85,.7*ruido(X-V(c),1.3/r)+.3*ruido(X-V(c),3.1/r,4.))*.8+.22*q[:,1]),np.maximum(ss(.93,.985,q@nz(V([-.42,.62,.66]))),.55*ss(.955,.99,q@nz(V([.40,-.55,.62]))))),W,24 if DET>.9 else 17,33 if DET>.9 else 21))
def anelfogo(c,r,W,Rr,e=.0035,cs_=('8a40f0','e8c8ff')):t=np.linspace(0,2*np.pi,25);FG.add(*tubo([V(c)+Rr@V([np.cos(g)*r,0,np.sin(g)*r]) for g in t],lambda u:e*(1+.6*np.sin(u*19)),lambda u,v,X:pal(cs_,ruido(X,30.)),W,40,7))
def fogueira(c,W,l=.10,n=4,cs_=('4a1aa8','7a40e8','c8a0ff','a878f8','5a28c0')):
    for k in range(n):a=k*6.28/n+rng.random();chama(V(c)+V([np.sin(a)*l*.14,0,np.cos(a)*l*.14]),(np.sin(a)*.3,1,np.cos(a)*.3),l*rng.uniform(.7,1.15),l*.20,W,1,cs_)
def caveira(c,r,W,R):
    def fn(q):y=q[:,1:2];w=np.where(y<-.15,1-.50*ss(-.15,-.7,y),1);q=q*np.concatenate([w,1+0*y,.92*w+.18*(q[:,2:]>0)*(y<-.1)],1);return q
    def co(X,q):
        c_=pal(('8a7a5c','d8ccac','f6f0dc'),.35+.6*ruido(X,60.));x=np.abs(q[:,0]);y=q[:,1];f=q[:,2]>.15;h=ss(1.15,.85,np.hypot((x-.36)/.23,(y-.02)/.24))*f;h=np.maximum(h,ss(1.1,.8,np.hypot(x/.10,(y+.28)/.12))*f);h=np.maximum(h,.75*ss(.2,.05,np.abs(np.mod(q[:,0]*7,1)-.5))*(np.abs(y+.62)<.13)*f);return c_*(1-.92*h)[:,None]
    MD.add(*esf(c,(r,r*1.08,r),co,W,25,33,R=R,fn=fn))
def chapelao(y0,R_,CC,RR,cs_,az=0.,ax=8.,onda=.07,cor=None,rasga=0.,nu=46):
    c0_=V([0,y0,.338]);RT=rot('z',az)@rot('x',-ax);RT=RT if (RT@V([0,0,1.]))[1]>0 else rot('z',az)@rot('x',ax);n=len(RR);U_=np.linspace(0,1,n);Cs=CubicSpline(U_,V(CC,float)*R_);Rs=CubicSpline(U_,V(RR,float)*R_)
    def pt_(u,v):
        g=v*2*np.pi;t=-Cs(u,1);t=nz(t+V([0,1e-6,0]));w=ss(.50,.28,u)[:,None];A=nz(t*w+V([0,1.,0])*(1-w));e1=nz(np.cross(A,V([0,0,1.]))*-1);e2=np.cross(e1,A);aba=ss(.62,1.,u);r_=np.maximum(Rs(u),.0006)*(1+aba*(onda*np.sin(g*2+.8)+onda*.6*np.sin(g*5+2))-rasga*ss(.86,1.,u)*np.abs(np.mod(g*4.3+1.3*np.sin(g*3),1)-.5)*2);X=Cs(u)+e1*(np.sin(g)*-r_)[:,None]+e2*(np.cos(g)*r_)[:,None]
        X[:,1]+=aba*R_*(onda*1.7*np.sin(g*2-.6)+onda*.9*np.sin(g*3+1));return X
    def f(u,v):
        X=pt_(u,v)
        if cor is not None:g=cor(u,v,X)
        else:n_=ruido(X,20.);fb=ruido(np.stack([np.sin(v*6.283)*40,np.cos(v*6.283)*40,u*7],1),1.);g=pal(cs_,.08+.45*n_+.22*fb+.25*ss(.9,.2,u))*(.66+.32*ruido(X,110.)+.28*fb)[:,None]
        return Tf(c0_+X@RT.T),np.clip(g*(1-.35*ss(.94,1.,u))[:,None],0,1)
    MD.add(*grade(f,nu,61 if DET>.5 else 49,2));return lambda u,v:Tf(c0_+(pt_(np.array([u]),np.array([v]))[0])@RT.T)
def pano(perfil,g0,g1,cor,W,rasga=.25,dentes=7,dob=8,amp=.035,nu=26,nv=61,seed=1,cz=0.,zf=.9,alvo=None):
    # tecido em volta do corpo; g=0 é a frente, 180 são as costas; perfil: (y,raio)
    pf=V(perfil,float);U_=np.linspace(0,1,len(pf));Ys,Rs=CubicSpline(U_,pf[:,0]),CubicSpline(U_,pf[:,1]);cx=pf[:,2] if pf.shape[1]>2 else 0*U_;Zs=CubicSpline(U_,cx)
    def f(u,v):
        g=np.radians(g0+(g1-g0)*v);s_=np.abs(np.mod(v*dentes+.35*np.sin(v*17+seed),1)-.5)*2;m_=.5+.5*np.sin(v*dentes*2.4+seed*2);cp=1-rasga*(s_*.75+.25*m_);uu=u*(1-ss(.45,1.,u)*(1-cp));r_=Rs(uu)*(1+amp*2*ss(.1,.8,uu)*np.sin(g*dob+seed)+.03*np.sin(g*3+seed)*uu)+amp*.4*uu*np.sin(g*dob*2.3+1);X=np.stack([np.sin(g)*r_,Ys(uu),np.cos(g)*r_*zf+cz+Zs(uu)],1);return X,cor(u,v,X)
    (alvo or MB).add(*grade(f,nu,nv,W,fech=False))
def manga(sx,a,b,r0,r1,cor,W,rasga=.25,n=6,cai=.0,nu=16,nv=29):
    a,b=V(a,float),V(b,float);d=nz(b-a);e1=nz(np.cross(d,V([0,.2,1.])));e2=np.cross(e1,d)
    def f(u,v):
        g=v*2*np.pi;s_=np.abs(np.mod(v*n,1)-.5)*2;uu=u*(1-rasga*ss(.5,1,u)*s_);r_=r0+(r1-r0)*uu**1.6;r_=r_*(1+.07*np.sin(g*5)*uu);X=a+np.outer(uu,b-a)+(np.cos(g)*r_)[:,None]*e1+(np.sin(g)*r_)[:,None]*e2;X[:,1]-=cai*uu**2*(.5-.5*np.sin(g)*np.sign(e2[1]+1e-9));return X,cor(u,v,X)
    MB.add(*grade(f,nu,nv,W))
def ossos_capa(K,y,r,abre,desce):
    AN=[np.radians(x) for x in np.linspace(-abre,abre,K)]
    for k,a in enumerate(AN):o=V([np.sin(a),0,-np.cos(a)]);NOVOS.append((f'rabo{k}a',1,o*r+V([0,y,0]),'rabo',(k,0)));NOVOS.append((f'rabo{k}b',15+2*k,o*r*1.5+V([0,y-desce,0]),'rabo',(k,1)))
    def W(X):
        a=np.arctan2(X[:,0],-X[:,2]);k=np.clip((a+np.radians(abre))/np.radians(2*abre)*(K-1),0,K-1);i=np.minimum(np.floor(k).astype(int),K-2);t=ss(0,1,k-i);s0=ss(y+.02,y-desce*.55,X[:,1]);s1=ss(y-desce*.8,y-desce*1.5,X[:,1]);W=np.zeros((len(X),NJ));n=np.arange(len(X));W[:,1]=1-s0
        for j_,w in((i,1-t),(i+1,t)):np.add.at(W,(n,15+2*j_),w*s0*(1-s1));np.add.at(W,(n,16+2*j_),w*s0*s1)
        return W
    return W
qz=lambda *a:__import__('functools').reduce(_qm,[_qe(e,g) for e,g in a])
CUR=('34130f','6a3420','a8683c');PE_=dict(PANO=('0e0a1a','221836','49315f'))
def cajado(rm,alto,baixo,W,chifre=0,cav=1):
    c_=c_madeira(('241512','4e3026','8a6048'));vara(rm,[(0,-baixo,-.01),(.006,-baixo*.5,.004),(0,0,0),(-.006,alto*.5,-.004),(0,alto,0)],lambda u:.0145*(1+.16*np.sin(u*46)+.10*np.sin(u*17)),c_,60,13)
    for s_ in(0,np.pi):vara(rm,[(np.cos(k+s_)*.017,alto*.45+k*.0062,np.sin(k+s_)*.017) for k in np.linspace(0,17,26)],lambda u:.0052+0*u,c_madeira(('1c0f10','43282a','70483e')),60,7)
    up=nz(leva(rm,(0,1,0))-rm[0]);fr=nz(leva(rm,(0,0,1))-rm[0]);lt=np.cross(up,fr);cav and caveira(leva(rm,(0,alto+.035,.012)),.036,rm[2],np.stack([lt,up,fr],1))
    for s_ in(-1,1):vara(rm,[(s_*.012,alto+.055,0),(s_*.060,alto+.085,0),(s_*.066,alto+.150,0),(s_*.036,alto+.205,.008)],con(.0145 if chifre else .0105),c_madeira(('2a1a1c','5a4038','a08468')),22,9)
    if chifre:
        for s_ in(-1,1):vara(rm,[(s_*.055,alto+.085,0),(s_*.105,alto+.095,0),(s_*.115,alto+.135,.01)],con(.0085),c_madeira(('2a1a1c','5a4038','a08468')),14,7)
    cristal(leva(rm,(0,alto+.070,0)),up,.165 if chifre else .115,.034 if chifre else .029,rm[2],('3a1290','8a40f0','ecd0ff'));cristal(leva(rm,(0,alto+.095,0)),-up,.030,.028,rm[2],('3a1290','8a40f0','ecd0ff'))
    for s_ in(-1,1):cristal(leva(rm,(s_*.022,alto+.075,.006)),nz(up+lt*s_*.5),.070,.014,rm[2])
    for k in range(3):a=k*2.1;q_=(np.cos(a)*.022,alto-.02,np.sin(a)*.022);vara(rm,[q_,(q_[0]*1.5,alto-.06,q_[2]*1.5),(q_[0]*1.6,alto-.10-.02*k,q_[2]*1.6)],lambda u:.0026+0*u,c_faixa(n=9.),10,5);cristal(leva(rm,(q_[0]*1.6,alto-.098-.02*k,q_[2]*1.6)),-up,.034,.0085,rm[2])
VDM=('1d2a0e','43591c','7d9836')
def musgo(c,r,n,W,l=.030):  # tufos de musgo
    m=int(n*FR**.7)+8;o=nz(rng.normal(size=(m,3))+V([0,.5,0]));p=V(c)+o*V(r);mechas(p,o,nz(o+V([0,-.9,0])),l*rng.uniform(.6,1.3,m),.0075*ESPES**.6*rng.uniform(.8,1.3,m),.3+0*p[:,0],pal(VDM,rng.random(m)*.7),pal(VDM,.35+.65*rng.random(m)),np.tile(np.eye(NJ)[W],(m,1)) if np.isscalar(W) else W(p),.8+.3*rng.random(m),seg=3,junta=9,cai=.25)
if ESP=='marelis':
    AZ=('0a2e5a','1a5aa0','3a7ad8','7a58d8');AG=('0c4a6a','1a80b0','3f62cc','8a50d0');GE_=(('5a6aa8','b8c4ec','ffffff'),('6a58b0','bcaaf0','fbf4ff'));GL=('6a9ac0','c4e4f4','fafeff')
    RM=posa(qz(('x',6.),('y',-8.)),{-1:(-.285,.500,.120),1:(.300,.520,.110)},{-1:(-1,0,-.6),1:(1,0,-.6)},{8:qz(('z',-10.),('x',-16.)),9:qz(('x',16.),('z',6.)),10:qz(('z',14.),('x',6.)),11:qz(('x',8.),('z',-8.))},qz(('x',-4.),('y',6.)))
    H_=chapelao(.800,.300,[(-.10,.62,-.22),(-.06,.64,-.16),(0,.58,-.08),(.01,.46,-.02),(0,.30,0),(0,.13,0),(0,.05,0),(0,.02,0),(0,.04,0)],[.0,.17,.30,.38,.415,.43,.55,.80,1.04],('0c3a74','1c6ab8','4aa0e0'),az=-5,ax=9,onda=.095)
    vt=lambda q:np.tile(np.eye(NJ)[2],(len(q),1))
    for k in range(9):a=rng.uniform(0,6.28);b=H_(.52,a/6.283);cristal(b,(np.sin(a)*.6,1.,np.cos(a)*.5),rng.uniform(.045,.090),.0105,2,GE_[k%2])
    for sx in(-1,1):  # corais no chapéu
        for j_ in range(3):b=H_(.40,.5+sx*(.16+.05*j_));d=V([sx*(.3+.3*j_),1.,-.2]);MD.add(*tubo([b-d*.01,b+d*.045+V([0,0,.01]),b+d*.10+V([sx*.02,0,-.01])],lambda u:.0092*(1-u)**.6+.0022,lambda u,v,X:pal(('5a3a98','9a68d8','e0c0ff'),u*.7+.3*ruido(X,50.)),2,16,9));e=b+d*.05;MD.add(*tubo([e,e+V([sx*.030,.022,.012]),e+V([sx*.036,.050,.016])],lambda u:.0062*(1-u)**.6+.0018,lambda u,v,X:pal(('5a3a98','9a68d8','e0c0ff'),.3+u*.6),2,10,7))
    joia(H_(.60,.0),(0,.25,1),.024,2);barba(700,.085,('0c3a3a','14585a'),('1f8078','48b098'),.040)
    # ombreiras de concha e barbatanas dos braços
    for sx in(-1,1):
        b4,b5=BR_[sx];s0=esp((xo,yo,.01),sx);a,b=JW[b5],esp(MAO,sx)
        for i_ in range(3):
            for k in range(7):t=(k-3)/3;o=nz(V([sx*(.75-.12*i_),.75-.35*i_,t*.95]));folha(s0+o*V([.036,.030,.036])+V([0,.004-.010*i_,0]),o+V([sx*.25,.30-.30*i_,0]),o+V([0,.6,0]),.120-.012*i_,.026,('7a8cd0','d0dcff','ffffff') if (k+i_)%2 else ('8a78d0','d0c6ff','ffffff'),b4,cv=.10,dobra=.28)
        membrana(a*.8+b*.2,[a+V([sx*.050,.095,-.085]),a+V([sx*.110,.020,-.120]),a*.5+b*.5+V([sx*.120,-.075,-.110]),b*.8+a*.2+V([sx*.060,-.090,-.050])],b5,AG,.26,.0045)
        for k in range(4):q_=a*(1-(.25+.18*k))+b*(.25+.18*k);folha(q_+V([sx*.012,.004,0]),nz(a-b)*.7+V([sx*.8,.2,-.1]),(0,.5,1),.070,.013,('5a6cb0','c4d4f4','ffffff'),b5,cv=.05)
        kn=JW[PN_[sx][1]];membrana(kn+V([0,-.03,-.02]),[kn+V([sx*.030,.040,-.105]),kn+V([sx*.055,-.045,-.120]),kn+V([sx*.030,-.120,-.090])],PN_[sx][1],AG,.24,.0045)
        # espadas de gelo com guarda de coral
        rm=RM[sx];co_=lambda u,v,X:pal(('4a3a80','8a70c8','d8c8f4'),ruido(X,60.));vara(rm,[(-sx*.045,.030,-.045),(0,0,0),(sx*.030,-.020,.045)],lambda u:.0125*(1+.18*np.sin(u*30)),co_,20,11)
        for k in range(5):o=nz(rng.normal(size=3)+V([sx*.2,.4,.3]));q0=V([sx*.030,-.020,.045]);vara(rm,[q0,q0+o*.026,q0+o*.050+V([0,.010,0])],lambda u:.0068*(1-.75*u),co_,10,7)
        lamina(rm[1]@V([sx*.2,1.,.3]),[leva(rm,q) for q in((sx*.030,-.020,.045),(sx*.090,-.048,.145),(sx*.148,-.082,.245),(sx*.200,-.126,.345),(sx*.236,-.190,.435))],.0265,rm[2],('4a88b8','b4e0f4','f8ffff'),GR,.20)
    # barbatanas-capa nas costas
    for e_,sx in enumerate((-1,1)):
        A0=esp((.050,.790,-.065),sx);A1=esp((.215,.900,-.170),sx);b0=15+2*e_;NOVOS.append((f'asa{e_}a',1,A0,'asa',(sx*.5,0)));NOVOS.append((f'asa{e_}b',b0,A1,'asa',(sx*.5,1)));wa=lambda X,b0=b0:(lambda t:np.outer(1-t,np.eye(NJ)[b0])+np.outer(t,np.eye(NJ)[b0+1]))(ss(.10,.26,np.abs(X[:,0])))
        MD.add(*tubo([A0-esp((.02,.03,-.02),sx),A0,A1],lambda u:.0190*(1-.5*u),lambda u,v,X:pal(('123a6a','2a6ab0'),ruido(X,60.)),wa,12,9));membrana(A1,[esp(q,sx) for q in((.330,1.090,-.300),(.500,1.010,-.330),(.560,.830,-.340),(.520,.640,-.330),(.420,.470,-.300))],wa,AZ,.34,.0088,('0f3a70','3a80c8'),bar=.045,nu=19,nv=13);membrana(A0,[esp(q,sx) for q in((.470,.560,-.290),(.420,.380,-.270),(.300,.250,-.230),(.170,.260,-.180),(.050,.330,-.130))],wa,('0a2a5a','1c4c98','4a48c0','9a5ad8'),.32,.0070,('0f3a70','3a80c8'),bar=.03,nu=19,nv=13)
        for k in range(5):MD.add(*tubo([A1,A1+esp((.03+.02*k,.10,-.05),sx),A1+esp((.10+.05*k,.19-.03*k,-.12),sx),A1+esp((.13+.05*k,.17-.05*k,-.16),sx)],lambda u:.0070*(1-u)**.7+.0010,lambda u,v,X:pal(AZ,u),wa,16,7)) if k<3 else 0
    # cinto, pingentes e saiote de barbatanas
    veste((0,.48,0),(0,.60,0),.12,.50,0,360,.013,c_metal(('3a3a68','8a90c8','eef0ff')),1,nu=9,nv=41,rmax=.13,borda=.006);joia((0,.518,.088),(0,.1,1),.026,1)
    for x,l in((-.045,.07),(-.022,.12),(.022,.12),(.045,.07)):MD.add(*tubo([V([x,.505,.080]),V([x*1.1,.500-l*.5,.100]),V([x*1.1,.500-l,.098])],lambda u:.0034+0*u,lambda u,v,X:pal(('5a68a0','dfe6ff'),.5+.5*np.sin(u*60)),1,16,6));cristal(V([x*1.1,.503-l,.098]),(0,-1,.05),.042,.0095,1,GE_[0])
    for k in range(int(34+16*(DET>.5))):
        g=np.pi+rng.uniform(-2.65,2.65);o=V([np.sin(g),0,np.cos(g)]);b=V([0,.515,.002])+o*V([.074,0,.068]);sd_=1 if o[0]>0 else -1;folha(b,o*.34+V([0,-1,0]),o,rng.uniform(.16,.32)*(1-.25*max(0,o[2])),rng.uniform(.022,.034),[AZ[:3],('1a5aa0','4a8ae0','a8d8f8'),('3a2a90','7a58d8','c0a0f8')][k%3],quad(1,PN_[sd_][0],.45*min(1,abs(o[0])*1.4)),cv=-.12,dobra=.18)
    # cauda longa em espiral
    tc=CubicSpline(np.linspace(0,1,7),V([(0,yq+.05,-.030),(-.02,yq-.10,-.150),(-.10,.230,-.250),(-.12,.095,-.340),(.02,.060,-.440),(.20,.085,-.450),(.330,.190,-.400)]));MD.add(*tubo([tc(t) for t in np.linspace(0,1,15)],lambda u:.060*(1-u)**.7+.011,lambda u,v,X:pal(('0f3f7a','1f70b0','4a50c0','7a48c8'),u+.3*(ruido(X,30.)-.5))*(.62+.55*np.abs(np.sin(u*92+np.cos(v*6.28*4)*1.5)))[:,None],pcad,64,19))
    e=tc(1.);t=nz(tc(1.,1));membrana(e-t*.03,[e+V(q) for q in((-.120,.195,-.030),(-.020,.250,-.060),(.090,.235,-.050),(.180,.140,-.020),(.175,.020,.010))],pcad,AG,.28,.0075,('0f3a70','3a80c8'),bar=.02,nu=17)
    for t in(.35,.52,.68):c_=tc(t);membrana(c_,[c_+V([-.03,.115,-.03]),c_+V([.03,.125,-.05]),c_+V([.08,.085,-.05])],pcad,AG,.24,.0048)
    for q_,r_ in(((-.33,1.10,.05),.026),((.36,1.16,-.05),.020),((.42,.86,.12),.024),((-.36,.80,.12),.016),((.30,.30,.16),.018)):esfera(V(q_),r_,2 if q_[1]>1 else 1,('0f4ab0','2a90e8','90e0ff','f4ffff'))
if ESP in('gorbin','gorath'):
    GO=ESP=='gorath';ROC=c_rocha(musgo=.35) if not GO else c_rocha(('33241a','6a4c34','a88460'),musgo=.75);CAS=c_madeira(('2c1a12','5c3a24','946640')) if not GO else c_madeira(('2a1a10','573820','8c6238'))
    if not GO:RM=posa(qz(('x',8.),('y',6.)),{-1:(-.275,.330,.150),1:(.305,.300,.130)},{-1:(-1,-.3,-.5),1:(1,-.4,-.4)},{8:qz(('z',-10.),('x',-14.)),9:qz(('z',8.),('x',10.)),10:qz(('z',10.),('x',-14.)),11:qz(('z',-8.),('x',10.))},qz(('x',-7.),('y',-4.)))
    else:RM=posa(qz(('x',5.)),{-1:(-.420,.470,.170),1:(.400,.440,.150)},{-1:(-1,-.2,-.5),1:(1,-.2,-.5)},{8:_qe('z',-5.),9:_qe('z',4.),10:_qe('z',5.),11:_qe('z',-4.)},qz(('x',-3.),))
    re,rd=RM[-1],RM[1];esc=1. if not GO else 1.38
    # clava
    alt_,bx=(.255,.120) if not GO else (.400,.400)
    vara(re,[(0,-bx,.01),(0,-bx*.4,0),(0,alt_*.35,0),(-.012,alt_*.75,.004),(-.020,alt_,.004),(-.020,alt_+.018,.004)],(lambda u:np.interp(u,[0,.15,.42,.72,.90,.97,1.],[.024,.021,.034,.068,.086,.074,.003])*(1+.09*np.sin(u*37)+.07*np.sin(u*15+2))) if not GO else (lambda u:np.interp(u,[0,.04,.16,.35,.6,.8,.92,.985,1.],[.003,.062,.056,.036,.034,.044,.070,.050,.003])*(1+.09*np.sin(u*41)+.08*np.sin(u*17+2))),CAS,56,21)
    for k in range(13 if not GO else 15):
        a=k*2.4;y=(alt_*.55+alt_*.42*rng.random()) if not GO or k%2 else -bx+.05+.13*rng.random();o=V([np.cos(a),.25,np.sin(a)]);cristal(leva(re,V([-.014*(y>0),y,.004])+o*(.062 if not GO else .040)),re[1]@o,rng.uniform(.030,.062)*esc,.0125*esc,re[2],(('3a1290','8038e8','d8b0ff'),('4a1a9a','9a50f0','f0d8ff'))[k%2])
    for k in range(6 if GO else 4):a=k*1.7;vara(re,[(np.cos(a)*(.03 if GO else .06)*esc,alt_*.86,np.sin(a)*.03*esc),(np.cos(a)*(.066 if GO else .098)*esc,alt_*.96,np.sin(a)*(.066 if GO else .098)*esc),(np.cos(a)*(.070 if GO else .104)*esc,alt_*1.07,np.sin(a)*(.070 if GO else .104)*esc)],con(.0155*esc),CAS,12,8)
    # escudo
    if not GO:
        oS=V([.075,.020,.062]);nS=nz(V([1.05,.10,.85]));aS=nz(np.cross([0,1.,0],nS));bS=np.cross(nS,aS);RS=.158;onde=lambda x,y,z:leva(rd,oS+aS*x+bS*y+nS*z)
        def esc_f(lado):
            def f(u,v):
                g=v*2*np.pi;r=u*RS*(1+.030*np.sin(g*7)+.018*np.sin(g*13+1));x,y=np.sin(g)*r,np.cos(g)*r;bd=ss(.76,.80,u);z=.040*(1-u*u)+.018*bd*ss(1.0,.93,u)*(1+.35*np.sin(g*9))-(.0 if lado else .020);X=np.stack([x,y,z],1);X=rd[0]+(oS+X[:,:1]*aS+X[:,1:2]*bS+X[:,2:]*nS)@rd[1].T;Y=np.stack([x,y,z*0],1);mad=pal(('2c1a12','6a4228','a87648'),.15+.7*ruido(Y*V([1,.15,1]),70.))*(.62+.6*ruido(Y*V([1,.1,1]),230.,3.))[:,None]*(1-.75*ss(.10,.02,np.abs(np.mod(x/.046,1)-.5)))[:,None];pe=c_rocha()(u,v,X);jt=1-.7*ss(.10,.03,np.abs(np.mod(v*11,1)-.5));c=mad*(1-bd)[:,None]+(pe*jt[:,None])*bd[:,None];return X,np.clip(c*(1-.6*ss(.03,0,np.abs(u-.775)))[:,None],0,1)
            return f
        MD.add(*grade(esc_f(1),24,57,rd[2]));MB.add(*grade(esc_f(0),12,41,rd[2]))
        for k in range(4):a0,a1=[np.radians(45+90*k+q) for q in(-45,45)];p0,p1=[V([np.sin(a)*.062,np.cos(a)*.078]) for a in(a0,a1)];MD.add(*tubo([onde(*(p0*(1-t)+p1*t),.050) for t in(0,.33,.66,1)],lambda u:.0125*(1+.12*np.sin(u*21)),c_rocha(('3a3848','6e6c80','a8a6bc')),rd[2],14,9))
        joia(onde(0,0,.050),rd[1]@nS,.040,rd[2])
        for k in range(9):a=k*.70+.35;cristal(onde(np.sin(a)*.135,np.cos(a)*.135,.018),rd[1]@(nS*.75+aS*np.sin(a)*.8+bS*np.cos(a)*.8),rng.uniform(.045,.090),.0165,rd[2],(('3a1290','8038e8','d8b0ff'),('4a1a9a','9a50f0','f0d8ff'))[k%2])
        for k in range(5):a=k*1.25;musgo(onde(np.sin(a)*.12,np.cos(a)*.12,.03),(.022,.016,.022),16,rd[2],.022)
    else:
        oS=V([.050,-.030,.110]);nS=nz(V([.42,.04,1.]));aS=nz(np.cross([0,1.,0],nS));bS=np.cross(nS,aS);onde=lambda x,y,z:leva(rd,oS+aS*x+bS*y+nS*z)
        lar=lambda t:np.interp(t,[0,.10,.30,.62,.86,1.],[.150,.176,.180,.168,.112,.014])
        def esc_f(lado):
            def f(u,v):
                x=(v*2-1);w=lar(u)*(1+.03*np.sin(u*31));y=.330-u*.740+(.055*x+.014*np.sin(x*9))*(1-u)**5;z=.026*(1-x*x)-(.0 if lado else .030);bd=np.maximum(ss(.80,.86,np.abs(x)),np.maximum(ss(.075,.045,u),ss(.90,.94,u)));z=z+.020*bd*ss(1.,.95,np.abs(x))+.004*np.sin(x*24+2*np.sin(u*9))*(1-bd);X=np.stack([x*w,y,z],1);Y=X.copy();X=rd[0]+(oS+X[:,:1]*aS+X[:,1:2]*bS+X[:,2:]*nS)@rd[1].T
                mad=pal(('24150e','5a3822','946640'),.12+.75*ruido(Y*V([1,.16,1]),52.))*(.60+.62*ruido(Y*V([1,.1,1]),190.,3.))[:,None]*(1-.70*ss(.10,.02,np.abs(np.mod(x*2.6+.16*np.sin(u*8),1)-.5)))[:,None];ru=ss(.030,.012,np.abs(ruido(Y,17.,23.)-.5))*ss(.42,.55,ruido(Y,8.,5.))*(1-bd);mad=mad*(1-ru)[:,None]+hx('9a48f0')*ru[:,None]*1.1;mu=ss(.52,.66,ruido(Y,15.,61.)+.35*ss(.55,1,u)-.05)[:,None]*(.85+0*x)[:,None];pe=c_madeira(('33221a','6e4e36','a88258'))(u,v,Y);c=mad*(1-bd)[:,None]+pe*bd[:,None];c=c*(1-mu)+pal(VDM,ruido(Y,190.))*(.6+.6*ruido(Y,380.,2.))[:,None]*mu;return X,np.clip(c*(1-.55*ss(.05,0,np.abs(np.abs(x)-.80)))[:,None],0,1)
            return f
        MD.add(*grade(esc_f(1),41,29,rd[2],fech=False));MB.add(*grade(esc_f(0),18,15,rd[2],fech=False))
        for y,l,r_ in((.165,.215,.030),(-.075,.200,.030),(-.250,.110,.019)):
            for s_ in(1,-1):cristal(onde(0,y,.030),rd[1]@(bS*s_+nS*.10),l*.55,r_,rd[2],('4a1aa8','9048f4','ecd0ff'))
            for k in range(4):a=k*1.57+.6;cristal(onde(np.sin(a)*r_*.8,y+np.cos(a)*r_*1.3,.028),rd[1]@(nS*.6+aS*np.sin(a)+bS*np.cos(a)*.5),.045,.011,rd[2])
        for k in range(12):x=rng.uniform(-.9,.9);t=rng.choice([rng.uniform(.0,.12),rng.uniform(.6,.95)]);musgo(onde(x*lar(t),.330-t*.740,.026*(1-x*x)+.014),(.030,.020,.022),18,rd[2],.038)
    # armadura de pedra
    ys=yo
    for sx in(-1,1):
        b4,b5=BR_[sx];b8,b9=PN_[sx];s0=esp((xo,yo,.01),sx);a,b=JW[b5],esp(MAO,sx);kn=JW[b9];an_=esp(ANK,sx);hp_=JW[b8]
        if not GO:
            pedra(s0+V([sx*.028,.028,-.004]),(.068,.050,.066),b4,ROC);pedra(s0+V([sx*.062,-.002,.004]),(.044,.040,.056),b4,ROC);gemas(s0+V([sx*.045,.052,-.006]),6,(.055,.110),.0165,b4,(sx*.55,1,-.15))
        else:
            for q_,r_ in(((sx*.030,.070,-.010),(.120,.080,.115)),((sx*.100,.030,.010),(.085,.070,.100)),((sx*.070,.055,.070),(.070,.055,.050)),((sx*.060,.060,-.085),(.080,.060,.055))):pedra(s0+V(q_),r_,b4,ROC,nu=19,nv=27)
            gemas(s0+V([sx*.050,.120,-.020]),9,(.100,.215),.030,b4,(sx*.55,1,-.2),.38);gemas(s0+V([sx*.125,.060,.030]),5,(.070,.130),.022,b4,(sx*1.,.35,.3),.35)
            for k in range(9):musgo(s0+V([sx*rng.uniform(-.02,.13),.02+.05*rng.random(),rng.uniform(-.09,.09)]),(.050,.030,.045),26,b4,.060)
        k_=.050 if GO else .034
        veste(a,b,.12,.84,0,360,.020*esc,ROC,b5,nu=16,nv=27,rmax=.105*esc,borda=.010,on=lambda u,v:.010*esc*(np.round(ruido(np.stack([u*3,np.sin(v*6.28)*2,np.cos(v*6.28)*2],1),1.)*4)/4))
        for k in range(3):o=nz(V([sx*1.,.2,rng.normal(0,.5)]));cristal(a*(.7-.18*k)+b*(.3+.18*k)+o*.045*esc,o+nz(a-b)*.6,.055*esc,.0135*esc,b5)
        pedra(kn+V([0,.004,.038*esc]),(.042*esc,.042*esc,.026*esc),b9,ROC);veste(kn,an_,.30,.95,0,360,.018*esc,ROC,b9,nu=13,nv=25,rmax=.095*esc,borda=.010,on=lambda u,v:.009*esc*(np.round(ruido(np.stack([u*3,np.sin(v*6.28)*2,np.cos(v*6.28)*2],1),1.,5.)*4)/4))
        if GO:
            for k in range(3):pedra(an_+V([sx*(k-1)*.040,-.030,.085]),(.034,.026,.040),b9,ROC,nu=11,nv=15)
            musgo(kn+V([0,.02,.05]),(.045,.03,.02),22,b9,.040);musgo(an_,(.055,.03,.05),26,b9,.040)
        else:cristal(kn+V([sx*.030,.010,.030]),(sx*.8,.5,.5),.045,.013,b9)
    if not GO:
        veste((0,yq-.03,0),(0,yo+.02,0),.10,.86,0,360,.014,CAS,1,nu=26,nv=49,rmax=.17,borda=.010,on=lambda u,v:.006*np.abs(np.sin(v*np.pi*13)))
        veste((0,yq-.03,0),(0,yo+.02,0),.80,.99,0,360,.026,ROC,1,nu=9,nv=41,rmax=.17,borda=.010);veste((0,yq-.03,0),(0,yo+.02,0),.06,.20,0,360,.024,ROC,1,nu=9,nv=41,rmax=.17,borda=.010)
        cg=V([0,(yq+yo)/2+.012,.0]);zf=.128
        for k in range(4):a0,a1=[np.radians(45+90*k+q) for q in(-45,45)];p0,p1=[cg+V([np.sin(a)*.050,np.cos(a)*.056,zf-.010*abs(np.sin(a))]) for a in(a0,a1)];MD.add(*tubo([p0*(1-t)+p1*t for t in(0,.33,.66,1)],lambda u:.0130*(1+.12*np.sin(u*21)),c_rocha(('3a3848','6e6c80','a8a6bc')),1,14,9))
        joia(cg+V([0,0,zf]),(0,.05,1),.034,1);chapeu(.808,.200,('3a1466','5e2496','8a4cc0'),-5,11,36,1.15,1.)
        gemas((0,yo-.02,-.105),9,(.060,.130),.0190,1,(0,.8,-.7),.55)
        for k in range(8):g=rng.random()*6.28;musgo((np.sin(g)*.125,yq+.02+.12*rng.random(),np.cos(g)*.105),(.025,.018,.02),14,1,.026)
        for q_,r_ in(((.33,.22,.20),.026),((-.34,.62,.10),.018)):esfera(V(q_),r_,1)
    else:
        veste((0,yq-.05,0),(0,yq+.16,0),.10,.80,0,360,.016,CAS,1,nu=20,nv=57,rmax=.22,borda=.012,on=lambda u,v:.010*np.abs(np.sin(v*np.pi*17)));veste((0,yq-.05,0),(0,yq+.16,0),.52,.74,0,360,.024,c_faixa(('241a0e','5a4424','8a6c3c'),4.,.4),1,nu=11,nv=49,rmax=.24,borda=.010)
        joia((0,yq+.085,.186),(0,.05,1),.036,1);pedra((0,yq+.085,.160),(.056,.050,.024),1,ROC)
        for sx in(-1,1):
            for k in range(3):pedra(V([sx*(.070+.055*k),yq-.005-.012*k,.130-.050*k]),(.042,.070,.022),quad(1,PN_[sx][0],.4),ROC,R=rot('y',sx*(12+26*k)))
            pedra(V([sx*.085,yo-.055,.125]),(.070,.055,.030),1,ROC,R=rot('y',sx*18));musgo((sx*.09,yo-.03,.14),(.06,.03,.02),26,1,.05)
        cristal(V([.085,yo-.055,.140]),(.2,.2,1),.070,.026,1);cristal(V([.105,yo-.070,.138]),(.6,-.1,1),.050,.017,1)
        # tanga de musgo
        m=int(620*FR**.8)+30;x=rng.uniform(-.055,.055,m);p=np.stack([x,yq+.045+rng.normal(0,.012,m),.172-2*x*x+rng.normal(0,.006,m)],1);mechas(p,nz(np.stack([x*4,0*x,1+0*x],1)),nz(np.stack([x*1.2,0*x-1,.12+0*x],1)),.215*rng.uniform(.6,1.1,m)*(1-6*np.abs(x)),.0105*ESPES**.6*rng.uniform(.8,1.3,m),.08+0*x,pal(VDM,rng.random(m)*.6),pal(VDM,.3+.7*rng.random(m)),osso(1,m),.8+.3*rng.random(m),seg=4,junta=18,cai=.1)
        # barba e gorro de raízes
        barba(2300,.255,('26360f','46601c'),('6c8a2c','a4b848'),.078,.612,.0100,.10)
        for sx in(-1,1):  # bigode
            m=int(260*FR**.8)+20;t=rng.random(m);p=Tf(np.stack([sx*(.010+.040*t),.648-.010*t+rng.normal(0,.004,m),.500-.030*t+rng.normal(0,.004,m)],1));mechas(p,np.tile(nz(V([sx*.3,.1,1.])),(m,1)),nz(np.stack([sx*(.5+0*t),-1+0*t,.35+0*t],1)),.105*rng.uniform(.6,1.1,m),.0085*ESPES**.7+0*t,.2+0*t,pal(('26360f','46601c'),t),pal(('6c8a2c','a4b848'),t),osso(2,m),1+0*t,seg=4,junta=16,cai=.2)
        def gor(u,v):
            g=v*2*np.pi;t=u*1.75;q=np.stack([np.sin(t)*np.sin(g),np.cos(t),np.sin(t)*np.cos(g)],1);s_=np.abs(np.sin(g*4.5+3*u+1.2*np.sin(u*6)));X=V([0,.752,.338])+q*V([.140,.118,.140])*(1.03+.10*s_*ss(0,.4,u)+.05*ruido(q,4.))[:,None]+np.outer(.05*(1-u)**2,V([.1,.6,-.8]));mu=ss(.56,.68,ruido(q,3.6,7.))[:,None];c=pal(('2a1c12','66482c','a88656'),.12+.55*s_+.33*ruido(X,60.))*(.68+.5*ruido(X*V([1,.3,1]),200.))[:,None]*(.45+.55*ss(0,.35,s_))[:,None];return Tf(X),np.clip(c*(1-mu*.8)+pal(VDM,ruido(X,180.))*mu*.8,0,1)
        MD.add(*grade(gor,36,61,2));joia(hd((0,.800,.484)),(0,.3,1),.024,2)
        for sx in(-1,1):gemas(hd((.110,.820,.300),sx),4,(.080,.170),.022,2,(sx*.8,.9,-.25),.30)
        gemas((0,yo+.03,-.150),10,(.110,.240),.030,1,(.1,1,-.7),.50)
        for q_,r_ in(((-.47,.32,.24),.022),((.50,.98,.02),.030),((-.30,.60,.32),.020),((.54,.24,.22),.024)):esfera(V(q_),r_,1)
if ESP in('velbin','umbralis'):
    UM=ESP=='umbralis';BD=('4a1c8a','8a4ad8','c89aff') if not UM else ('32205a','5a3a8c','8a68b8');PA=PE_['PANO'];PN=c_pano(PA,9.,BD)
    if not UM:RM=posa(qz(('x',4.),('y',4.)),{-1:(-.235,.415,.150),1:(.225,.470,.140)},{-1:(-1,-.5,-.6),1:(1,-.6,-.4)},{8:qz(('z',-5.),('x',-30.)),9:_qe('x',46.),10:qz(('z',5.),('x',-10.)),11:_qe('x',26.)},qz(('x',-4.),('y',-6.)))
    else:RM=posa(qz(('x',3.),),{-1:(-.335,.640,.170),1:(.345,.830,.140)},{-1:(-1,-.6,-.4),1:(.8,-1,-.5)},{8:_qe('z',-4.),9:_qe('z',3.),10:_qe('z',4.),11:_qe('z',-3.)},qz(('x',2.),))
    lado_c=1 if not UM else -1;rc,ro=RM[lado_c],RM[-lado_c];cajado(rc,.300 if not UM else .420,.400 if not UM else .560,rc[2],UM)
    # orbe na outra mão
    o=V([0,.085,.040]) if not UM else V([.010,.130,.030]);R_o=.046 if not UM else .056;esfera(leva(ro,o),R_o,ro[2])
    if UM:
        for k,(ax_,g) in enumerate((('x',25),('z',60),('x',95),('z',-35))):anelfogo(leva(ro,o),R_o*(1.45+.22*k),ro[2],ro[1]@rot(ax_,g)@rot('y',40*k),.0034)
        for k in range(7):a=k*.9;p_=o+V([np.sin(a)*.10,.05*np.cos(a*1.7),np.cos(a)*.10]);esfera(leva(ro,p_),.0065,ro[2])
    else:
        for k in range(6):a=k*1.05;chama(leva(ro,o+V([np.sin(a)*.030,.014,np.cos(a)*.030])),ro[1]@V([np.sin(a)*.5,1,np.cos(a)*.5]),.070,.0145,ro[2],1,('5a1cc8','9a58f8','d8b0ff','a868f8','6a2ad8'))
    K=SP['rab'];WC=ossos_capa(K,yo-.10,.09,105,.20 if not UM else .28)
    if not UM:
        # manto aberto na frente, gola alta e capa rasgada
        pano([(.592,.060),(.560,.098),(.500,.100),(.420,.125),(.330,.170),(.200,.240)],38,322,PN,WC,.60,11,9,.030,28,69,1,-.004,.95);pano([(.585,.068,-.01),(.545,.112,-.01),(.470,.128,-.015),(.360,.180,-.03),(.230,.270,-.06),(.030,.380,-.11)],84,276,c_pano(('160e2a','2e1c54','5a3490'),7.,BD),WC,.80,9,7,.060,34,85,5,-.004,.95)
        def gola_(u,v):g=np.radians(42+276*v);h_=.085*np.sin(np.pi*np.clip(.12+.76*v,0,1))**.5*(1+.16*np.abs(np.sin(v*22)));r_=.060+.050*u;X=np.stack([np.sin(g)*r_,.578+u*h_*1.0,np.cos(g)*r_*.95-.012],1);return X,c_pano(('1a1030','38205e','6a3aa0'),12.,BD)(u,v,X)
        MB.add(*grade(gola_,12,53,2 if 0 else 1,fech=False));chapeu(.812,.215,('1e1a5a','30308e','5a58c0'),-7,12,44,1.55,1.35)
        for k in range(9):a=k*.7;b=hd((np.sin(a)*.205,.812+.03*np.cos(a),.338+np.cos(a)*.200));folha(b,(np.sin(a)*.8,-.7,np.cos(a)*.8),(np.sin(a),.5,np.cos(a)),rng.uniform(.045,.085),.016,('1a1038','3a2470','6a48b0'),2,cv=.05)
        pedra(hd((0,.770,.462)),V((.030,.034,.012))*KH,2,c_rocha(('2a2434','4a4258','7a7090')))
        for q_,l in(((-.10,.10,.10),.13),((.13,.06,-.02),.16),((.02,.05,-.12),.13),((-.16,.05,-.06),.10)):fogueira(V(q_),1,l,4)
        for q_,r_ in(((.34,.62,.06),.028),((.30,.50,.12),.022),((-.30,.30,.16),.016)):esfera(V(q_),r_,1)
    else:
        pano([(.905,.058),(.865,.095),(.820,.150),(.730,.138),(.600,.128),(.430,.170),(.240,.225),(.060,.290)],13,347,PN,WC,.20,13,11,.030,40,97,2,.0,.82)
        pano([(.900,.070,-.01),(.850,.150,-.01),(.760,.170,-.02),(.600,.190,-.04),(.400,.260,-.07),(.200,.440,-.12),(.020,.600,-.17)],58,302,c_pano(('0c0816','1c1430','3e2a58'),9.,('3a2468','6a48a0','9a78d0')),WC,.78,13,9,.070,42,113,6,.0,.82)
        def tab(u,v):x=v*2-1;y=.800-u*(.560-.05*np.abs(np.mod(v*3,1)-.5)*2);bz=np.interp(y,[.24,.45,.60,.72,.82],[.200,.140,.108,.112,.090]);X=np.stack([x*(.040+.012*u),y,bz+.018-.012*x*x],1);c=pal(('1a1030','36205a','5c3a8c'),ruido(X,40.))*(.8+.3*ruido(X,200.))[:,None];r_=np.maximum(ss(.10,.03,np.abs(np.abs(x)-.82)),ss(.10,.03,np.abs(np.abs(x)+np.abs(np.mod(u*7,1)-.5)*1.3-.55)));return X,np.clip(c*(1-r_)[:,None]+pal(('8a6a3a','d8b070'),ruido(X,70.))*r_[:,None],0,1)
        MB.add(*grade(tab,30,13,lambda X:WC(X)*0+np.eye(NJ)[1],fech=False))
        for y in(.760,.690,.610,.520):joia((0,y,np.interp(y,[.45,.60,.72,.82],[.140,.108,.112,.090])+.024),(0,.1,1),.0155,1)
        veste((0,.50,0),(0,.62,0),.2,.6,0,360,.062,c_faixa(('1c1010','4a2e26','7c5a44'),3.,.3),1,nu=9,nv=41,rmax=.13,borda=.006)
        for x,l in((-.060,.16),(.060,.12),(-.085,.09),(.088,.19)):MD.add(*tubo([V([x,.545,.135]),V([x*1.1,.545-l*.5,.165]),V([x*1.15,.545-l,.175])],lambda u:.0034+0*u,lambda u,v,X:pal(('4a2e26','b08850'),.5+.5*np.sin(u*50)),1,14,6));(cristal(V([x*1.15,.547-l,.175]),(0,-1,.1),.045,.0110,1) if abs(x)>.07 else caveira(V([x*1.15,.532-l,.178]),.0165,1,np.eye(3)))
        # chapéu de bruxo
        H_=chapelao(.792,.300,[(.52,1.02,-.30),(.46,1.10,-.24),(.30,1.06,-.16),(.17,.88,-.09),(.08,.62,-.04),(.02,.34,0),(0,.12,0),(0,.05,0),(0,.02,0),(0,.03,0)],[.0,.06,.115,.18,.26,.34,.42,.62,.88,1.16],('120c1e','2a1c40','52386e'),az=-5,ax=6,onda=.06,rasga=.10,nu=52)
        for k in range(16):a=k/16;b=H_(.60,a);d=b-H_(.70,a);cristal(b,(np.sin(a*6.283)*.9,.7,np.cos(a*6.283)*.9),rng.uniform(.028,.060),.0110,2)
        MD.add(*tubo([H_(.655,a)+V([0,.006,0]) for a in np.linspace(0,1,25)],lambda u:.0120*(1+.15*np.sin(u*90)),c_faixa(('241410','5a3626','946a48'),22.,0.),2,64,9));caveira(H_(.60,0.)+V([0,.0,.016]),.026,2,rot('x',-10))
        for k in range(5):a=.10+k*.20;b=H_(.985,a);MD.add(*tubo([b,b+V([0,-.03,0]),b+V([0,-.062,.002])],lambda u:.0026+0*u,lambda u,v,X:pal(('4a2e26','b08850'),.5+.5*np.sin(u*40)),2,8,5));cristal(b+V([0,-.058,.002]),(0,-1,0),.036,.0085,2)
        barba(1700,.40,('4c4854','6e6a76'),('a8a4b0','e4e0ea'),.052,.608,.0085,.04)
        for sx in(-1,1):  # cabelo comprido dos lados
            m=int(420*FR**.8)+20;t=rng.random(m);p=Tf(np.stack([sx*(.112+.010*t),.735+.03*t,.300-.05*t],1)+rng.normal(0,.006,(m,3)));mechas(p,np.tile(nz(V([sx*1.,.1,.2])),(m,1)),nz(np.stack([sx*.18+0*t,-1+0*t,.12+0*t],1)),.300*rng.uniform(.6,1.1,m),.0085*ESPES**.7+0*t,.12+0*t,pal(('3c3844','5e5a66'),t),pal(('98949e','d4d0da'),t),osso(2,m)*.7+osso(1,m)*.3,.9+0*t,seg=4,junta=20,cai=.05)
        for sx in(-1,1):
            b4=BR_[sx][0];s0=esp((xo,yo,.01),sx);pedra(s0+V([sx*.012,.030,-.004]),(.062,.036,.062),b4,c_rocha(('1a1420','3a2e48','6a5a80')));gemas(s0+V([sx*.020,.050,-.004]),9,(.060,.135),.0165,b4,(sx*.7,1,0),.42)
        for k in range(12):a=k*.55;r_=rng.uniform(.10,.30);fogueira(V([np.sin(a)*r_,.015,np.cos(a)*r_*.9]),1,rng.uniform(.09,.17),3)
        for k in range(22):  # névoa que rodopia no chão
            a0=k*.86;r0=.13+.07*(k%4);h0_=rng.uniform(.03,.13);nv_=[V([np.sin(a0+t*.95)*(r0+.13*t),.008+h0_*t**1.7,np.cos(a0+t*.95)*(r0+.13*t)*.9]) for t in np.linspace(0,1,7)];FG.add(*tubo(nv_,lambda u:.0135*np.sin(np.pi*np.clip(u,0,1)**.7)**.8+.0006,lambda u,v,X:pal(('241050','4a22a0','7a48d8','4a22a0'),.5+.5*np.sin(u*9+v*6.28))*(.75+.4*ruido(X,30.))[:,None],1,30,9,.42))
        for q_,l in(((-.36,.50,.16),.085),((.36,.36,.18),.085),((-.22,.86,.20),.055)):fogueira(V(q_),1,l,4)
    for sx in(-1,1):
        b4,b5=BR_[sx];s0=esp((xo,yo,.01),sx);a,b=JW[b5],esp(MAO,sx);k_=1. if not UM else 1.3
        manga(sx,s0-nz(a-s0)*.030,a+nz(a-s0)*.020,.044*k_,.050*k_,PN,b4,0.);manga(sx,a-nz(b-a)*.022,a*.10+b*.90,.045*k_,.092*k_,PN,b5,.35,7,.075*k_)
