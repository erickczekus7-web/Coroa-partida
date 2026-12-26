# caudas de raposa, chamas, juba, crista e asas (roda dentro de esculpe.py)
FG=Pc();TF=Pc();CQ=Pc();FR=NPEL/34000;NOVOS=[] # NOVOS: (nome, pai, pivô, tipo, dados)
def pal(cs_,u):
    u=np.clip(u,0,1)*(len(cs_)-1);i=np.minimum(u.astype(int),len(cs_)-2);t=(u-i)[:,None];A=V([hx(c) for c in cs_]);return A[i]*(1-t)+A[i+1]*t
CHC=('ff6a14','ffb42c','ffe05a','ffc83c','ff8a1c')
def chama(base,dr,L,R,W,n=3,CHC=CHC):
    base=V(base,float);dr=nz(V(dr,float));lado=nz(np.cross(dr,V([.3,.1,.9])));o2=np.cross(dr,lado)
    for k in range(n):
        a=k*2.4+rng.random();lz=lado*np.cos(a)+o2*np.sin(a);l=L*(1 if k==0 else rng.uniform(.5,.75));q=R*(1 if k==0 else .7);b=base+lz*R*(0 if k==0 else .55)
        FG.add(*tubo([b,b+dr*l*.33+lz*l*.11,b+dr*l*.66-lz*l*.08,b+dr*l+lz*l*.12],lambda u:q*1.75*(u+.10)**.42*(1-u)**.95+.0002,lambda u,v,X:pal(CHC,u*(.85+.15*np.cos(v*6.28))),W,14,11))
espelha=lambda p,sx:V(p)*V([sx,1,1])
def ponta(sx):return Tf(espelha(OR+RO@V([0,SP['ORR'][1]*.80,0]),sx)),nz(espelha(RO@V([0,1,-.05]),sx))
ce0=P[I].mean(1);ar0=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);w0=wcab(ce0);h0=Ti(ce0);n0=N[I[:,0]];ax0=np.abs(ce0[:,0])
fluxo_=lambda p,n:nz(p*0+n)
if RAP:
    PONT={'faiscote':('b52a10','dc4818','f0701e','fba42c','ffdc58'),'brasara':('b03410','da5016','ec6a1c','f99a2a','ffd44c'),'kyubara':('6e120a','a82410','cc3614','e05a1e','f2a860','fcecd0','fff4e0')}[ESP]
    SPAN={3:36,5:64,9:84}[NRB];LT={3:.47,5:.55,9:.66}[NRB];RT={3:.088,5:.080,9:.070}[NRB]
    for k in range(NRB):
        th=np.radians(SPAN*(2*k/(NRB-1)-1));o=V([np.sin(th),np.cos(th),0.]);l=LT*(1-.10*abs(np.sin(th))**2+.03*(k%2));zz=-.030*(k%2)
        b0=V([.030*np.sin(th),.475,-.315]);pts=[b0-V([0,0,-.05]),b0,b0+o*l*.22+V([0,0,-.105+zz]),b0+o*l*.55+V([0,0,-.165+zz]),b0+o*l*.83+V([0,.01,-.150+zz]),b0+o*l*1.02+V([.035*np.sign(np.sin(th)+1e-9)*abs(np.sin(th)),.02,-.095+zz])]
        sg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(V(pts),axis=0),axis=1))];sg/=sg[-1];ct=CubicSpline(sg,V(pts));rr=lambda u:RT*np.clip(.22+1.05*np.sin(np.pi*np.clip(u,0,1)**1.12)**1.15,0,2)*np.clip((1-u)/.18,0,1)**.55*.86+.0003
        uu=np.linspace(0,1,60);KU=cKDTree(ct(uu));b1=15+2*k
        def pw(X,KU=KU,b1=b1):
            u=uu[KU.query(X)[1]];W=np.zeros((len(X),NJ));a=ss(.02,.12,u);b=ss(.28,.62,u);W[:,1]=1-a;W[:,b1]=a*(1-b);W[:,b1+1]=a*b;return W
        cf=lambda u,v,X:pal(PONT,u**1.25+.05*np.sin(v*25))*(.80+.25*ruido(X,40.)[:,None])
        CQ.add(*tubo(pts,rr,cf,pw,26,19));m=int({3:3000,5:2500,9:1900}[NRB]*FR)
        u=rng.beta(1.5,1.15,m)*.97;v=rng.random(m);C_=ct(u);t=nz(ct(u,1));a=nz(np.cross(t,np.where(np.abs(t[:,:1])>.8,V([[0,0,1.]]),V([[1.,0,0]]))));b=np.cross(t,a);nn=np.cos(v*6.283)[:,None]*a+np.sin(v*6.283)[:,None]*b
        p=C_+nn*rr(u)[:,None];uc=u**1.25+rng.normal(0,.045,m);mechas(p,nn,t,.060*rng.uniform(.75,1.3,m)*(1-.30*ss(.7,1,u)),rng.uniform(.0085,.0135,m)*ESPES**.8,.22*rng.uniform(.6,1.5,m),pal(PONT,uc),pal(PONT,uc+.16),pw(p),.80+.25*(nn@V([0,1.,0])*.5+.5),seg=3,cai=0,mat=7,raiz=.88)
        if ESP!='kyubara':e=ct(.93);chama(e,nz(ct(1.,1)),.135 if k%2==0 else .11,.022,osso(b1+1,1)[0:1].repeat(1,0) if 0 else b1+1,3)
        NOVOS.append((f'rabo{k}a',1,ct(.05),'rabo',(k,0)));NOVOS.append((f'rabo{k}b',b1,ct(.42),'rabo',(k,1)))
    # orelhas em chama (Kyubara também), topete e tornozelos
    for sx in(-1,1):
        q,dr=ponta(sx);chama(q-dr*.012,dr+V([sx*.12,0,-.1]),{'faiscote':.125,'brasara':.115,'kyubara':.12}[ESP],.021,2,4)
        if SP['tornoz']:
            for z,bs in((.215,(5,7)),(-.225,(9,11))):
                for dx,dz,l in((.040*GX,-.035,.105),(-.036*GX,-.030,.085),(.0,-.052,.12)):chama((sx*.165+sx*dx,.085,z+dz),(sx*dx*5,1,-.55),l,.0165,bs[sx>0],2)
    tp_=(w0>.5)*ss(.026,.004,np.abs(h0[:,0]))*ss(.775,.795,h0[:,1])*ss(.440,.42,h0[:,2])*ss(.32,.35,h0[:,2])*ar0
    m=int(420*FR)+30;p=amostra(tp_,m);nn=norm(p);cq=('d8481a','f88a22','ffd650') if ESP!='kyubara' else ('ff9a24','ffd860','fff2c0')
    mechas(p,nn,nz(nn*.45+V([0,.70,-.75])-np.stack([p[:,0]*14,0*p[:,0],0*p[:,0]],1)),(.085 if ESP!='faiscote' else .070)*rng.uniform(.6,1.3,m),rng.uniform(.008,.013,m)*ESPES**.8,.35+0*nn[:,0],pal(cq,0*nn[:,0]+.05),pal(cq,.7+.3*rng.random(m)),pesos(p),1+0*nn[:,0],seg=3,cai=-.1,mat=1,raiz=.72)
    if ESP=='faiscote':
        chama(Tf(V([0,.812,.375])),(0,1,-.55),.13,.028,2,3)
        for z,l in((-.02,.13),(-.10,.15),(-.17,.12)):chama((0,.590-.03*(z<-.05),z),(0,1,-.9),l,.032,1,4)
    # peito felpudo
    pt_=(w0<.5)*ss(.17,.21,ce0[:,2]+.10*(ce0[:,1]-.5))*ss(.36,.42,ce0[:,1])*ss(.115 if ESP!='kyubara' else .16,.07,ax0)*ar0*(ss(.10,.45,n0[:,2]-.5*np.maximum(n0[:,1],0)) if ESP!='kyubara' else 1);m=int({'faiscote':1500,'brasara':2000,'kyubara':3600}[ESP]*FR)
    if ESP=='kyubara':pt_=np.maximum(pt_,ar0*(w0<.6)*ss(.12,.18,ce0[:,2])*ss(.48,.54,ce0[:,1]))*ss(.70,.35,n0[:,1]);pt_=pt_+ar0*(w0>.5)*ss(.665,.640,h0[:,1])*ss(.42,.39,h0[:,2])
    p=amostra(pt_,m);nn=norm(p);l={'faiscote':.050,'brasara':.066,'kyubara':.115}[ESP];d=nz(nn*.35+V([0,-1,.12])+np.stack([np.sign(p[:,0])*.25,0*p[:,0],0*p[:,0]],1))
    c=pal(('ecc48c','fdf0d2'),rng.random(m));mechas(p,nn,d,l*rng.uniform(.7,1.25,m),rng.uniform(.0085,.0135,m)*ESPES**.8,.34*rng.uniform(.6,1.4,m),c*.93,np.clip(c*1.06,0,1),pesos(p),oclusao(p,nn)**.5,seg=3)
    # bochechas em ponta
    bj_=(w0>.5)*ss(.040,.006,np.linalg.norm((np.abs(h0)*V([1,1,1])-V([.135,.640,.360]))*V([1,1,.9]),axis=1)-.018)*ar0;m=int(900*FR)+20;p=amostra(bj_,m);nn=norm(p);h=Ti(p);cc=pal((PAL[0],PAL[3]),ss(.672,.640,h[:,1]))
    mechas(p,nn,nz(nn*.35+np.stack([np.sign(p[:,0])*.75,-.42+0*p[:,0],-.75+0*p[:,0]],1)),.050*rng.uniform(.6,1.25,m),rng.uniform(.007,.011,m)*ESPES**.8,.30+0*p[:,0],cc,np.clip(cc*1.08,0,1),pesos(p),1+0*p[:,0],seg=3)
if SP['juba']==1:
    cr_=ar0*ss(.052,.018,ax0)*np.where(w0>.5,ss(.790,.812,h0[:,1])*ss(.425,.40,h0[:,2]),ss(-.24,-.14,ce0[:,2])*ss(.35,.75,n0[:,1])*(ce0[:,1]>.5));m=int(2600*FR);p=amostra(cr_*(1+1.8*ss(-.02,.12,ce0[:,2])),m);nn=norm(p);al=ss(-.20,.14,p[:,2])
    mechas(p,nn,nz(nn*.18+V([0,.12,-1.])+np.stack([rng.normal(0,.22,m),0*al,0*al],1)),(.050+.095*al)*(1-.55*wcab(p)*ss(.36,.42,Ti(p)[:,2]))*rng.uniform(.65,1.25,m),rng.uniform(.010,.016,m)*ESPES**.8,(.22+.34*al)*rng.uniform(.4,1.6,m),pal(('5c120a','a8280f'),rng.random(m)),pal(('d2401a','f47a34'),rng.random(m)),pesos(p),1+0*al,seg=3,cai=.05,junta=14,sol=.16)
    for sx in(-1,1):
        q,dr=ponta(sx);m=int(110*FR)+14;p=q-dr*rng.uniform(-.004,.028,m)[:,None]+rng.normal(0,.0045,(m,3));nn=nz(rng.normal(size=(m,3)));mechas(p,nn,nz(dr+rng.normal(0,.12,(m,3))),.062*rng.uniform(.6,1.2,m),.006*ESPES**.8+0*p[:,0],0*p[:,0]+.05,pal(('5c120a','8c1f10'),rng.random(m)),pal(('c03418','ee6a30'),rng.random(m)),osso(2,m),1+0*p[:,0],seg=3,cai=0)
    bj_=(w0>.5)*ss(.045,.008,np.linalg.norm((np.abs(h0)-V([.140,.625,.350]))*V([1,.9,.9]),axis=1)-.022)*ar0;m=int(1300*FR);p=amostra(bj_,m);nn=norm(p);cc=pal(('e0a458','f8e6c4'),ss(.69,.61,Ti(p)[:,1]))
    mechas(p,nn,nz(nn*.35+np.stack([np.sign(p[:,0])*.6,-.55+0*p[:,0],-.75+0*p[:,0]],1)),.075*rng.uniform(.6,1.25,m),rng.uniform(.008,.013,m)*ESPES**.8,.35+0*p[:,0],cc*.9,np.clip(cc*1.05,0,1),pesos(p),1+0*p[:,0],seg=3)
if SP['juba']==2:
    C1=Tf(V([0,.700,.40]));oe_=orelha(h0)*w0
    jb=ar0*np.where(w0>.5,ss(.412,.385,h0[:,2]-.10*ss(.76,.82,h0[:,1])*0)*(oe_<.15),ss(-.02,.06,ce0[:,2])*ss(.40,.46,ce0[:,1])*(1+0*ax0))+1e-12;m=int(11500*FR**.8);p=amostra(jb,m);nn=norm(p);h=Ti(p);wp_=wcab(p)
    rd=p-C1;rd[:,2]=0;ra=np.linalg.norm(rd,axis=1);rd=nz(rd);fr=wp_*ss(.33,.40,h[:,2]);ba=ss(C1[1]-.05,C1[1]-.20,p[:,1])
    d=nz(rd*(.95-.35*ba)[:,None]+V([0,-1,.10])*(.75*ba)[:,None]+V([0,-.10,-1])*(.62-.42*fr-.30*ba)[:,None]+nn*.25)
    k=np.clip(fr*.9+rng.normal(0,.16,m),0,1);c0_=pal(('7c160a','b83410','e8861e'),k*.8);c1_=pal(('d8481a','f28a22','ffc44a'),np.clip(k+rng.normal(.05,.12,m),0,1))
    mechas(p,nn,d,(.165-.030*fr+.020*ba)*rng.uniform(.6,1.25,m),rng.uniform(.010,.0165,m)*ESPES**.7,(.42+.15*fr)*rng.uniform(.6,1.3,m),c0_,c1_,pesos(p),.86+.18*rng.random(m),seg=4,junta=16,cai=.20,sol=.11)
ASP=dict(aurelion=dict(A=((.075,.560,.045),(.235,.800,-.055),(.345,1.010,-.115)),k=1.,da=0,ver=('ef8a24','e4561c','b8241a','8e1414'),our=('ffc24e','f59a2c','e4601e'),mi=('ffd470','f7ac38','ee7a22'),br=('d98a2c','f0a63a')),
 zefirin=dict(A=((.040,.520,-.055),(.165,.690,-.120),(.240,.850,-.155)),k=.66,da=-4,ver=('6a4ac8','4a62e0','4aa8ee','a4ecfc'),our=('8a5cd8','5c5ce0','58a8f0'),mi=('a87ae6','7a62e0','5a86ec'),br=('5a48b8','7a5ad0')),
 aerolin=dict(A=((.050,.725,-.065),(.185,.900,-.130),(.275,.760,-.170)),k=1.06,da=-112,ver=('3a2a98','3c56d0','3aa0dc','a8f0f4'),our=('6a3ac0','4a48c8','3a8ad8'),mi=('8a4ad0','6248c8','3f78d8'),br=('3a2c80','5a40a8'))).get(ESP)
if ASP:
    exec(open('trama.py').read());TF=Tx()
    for e_,sx in enumerate((-1,1)):
        A=[espelha(q,sx) for q in ASP['A']];b0=15+2*e_;NOVOS.append((f'asa{e_}a',1,A[0],'asa',(sx,0)));NOVOS.append((f'asa{e_}b',b0,A[1],'asa',(sx,1)))
        def wa(X):t=ss(-.05,.05,(X-A[1])@nz(A[2]-A[0]));W=np.zeros((len(X),NJ));W[:,b0]=1-t;W[:,b0+1]=t;return W
        TF.add(*tubo([A[0]-V([sx*.03,.03,0]),A[0],A[1],A[2]],lambda u:.030*ASP['k']*(1-.5*u),lambda u,v,X:pal(ASP['br'],ruido(X,60.)),wa,18,13));nw=nz(V([0,.16,1.]))
        def pena(raiz,dr,L,W_,cs_,bw,desl):
            L=L*ASP['k'];W_=W_*ASP['k'];desl=desl*ASP['k'];dr=nz(dr);lat=nz(np.cross(nw,dr));nn=np.cross(dr,lat)
            def f(u,v):
                x=(v*2-1);w=W_*np.sin(np.pi*np.clip(.10+.90*u,0,1)**.72)**.55;X=raiz+nw*desl+np.outer(u*L,dr)+np.outer(x*w,lat)-np.outer((x*x*w*.35)+u*u*L*.10,nn)*1.+np.outer(-u*u*L*.07*sx,lat)
                g=pal(cs_,u**1.1+.05*np.abs(x));g=g*(1-.20*(.5+.5*np.sin(u*95-np.abs(x)*9)))[:,None]*(1-.22*ss(.55,1,np.abs(x)))[:,None];r_=ss(.13,.03,np.abs(x))*ss(1,.7,u);return X,np.clip(g*(1-r_[:,None]*.6)+hx('ffe2a0' if ESP=='aurelion' else 'd8f4ff')*(r_*.6)[:,None],0,1)
            TF.add(*grade(f,15,9,lambda X:np.tile(bw,(len(X),1)),fech=False))
        ang=lambda g:V([np.cos(np.radians(g+ASP['da']))*sx,np.sin(np.radians(g+ASP['da'])),-.16]);w1=lambda t:(lambda W:W/W.sum())(np.eye(NJ)[b0]*(1-t)+np.eye(NJ)[b0+1]*t)
        ver=ASP['ver'];our=ASP['our']
        for i_ in range(11):t=i_/10;pena(A[1]*(1-t)+A[2]*t,ang(2+82*t),.33+.19*np.sin(t*2.2),.034,ver,w1(.35+.65*t),-.012-.0015*i_)
        for i_ in range(9):t=i_/8;pena(A[0]*(1-t)+A[1]*t,ang(-52+54*t),.20+.13*t,.036,ver,w1(.3*t),-.010-.0015*i_)
        for lado_ in(1,-1):
            for i_ in range(14):t=i_/13;q=(A[0]*(1-2*t)+A[1]*2*t) if t<.5 else A[1]*(2-2*t)+A[2]*(2*t-1);pena(q-nz(ang(-48+126*t))*.03,ang(-48+126*t),.22+.08*t,.032,our,w1(t),lado_*.014)
            for i_ in range(13):t=i_/12;q=(A[0]*(1-2*t)+A[1]*2*t) if t<.5 else A[1]*(2-2*t)+A[2]*(2*t-1);pena(q-nz(ang(-40+116*t))*.045,ang(-40+116*t),.15+.03*t,.029,ASP['mi'],w1(t),lado_*.026)
if TF.L:TF.fim(1)
if CQ.L:CQ.fim(7)
if FG.L:FG.fim(6)
