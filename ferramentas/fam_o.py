# golens de pedra (Pedrin, Rochelon, Sanctelon), lagarta de musgo (Verdexa) e espírito de musgo com asas de bolha (Nebulor); já na pose final
PED,ROC,SAN,VRX,NEB=[ESP==x for x in('pedrin','rochelon','sanctelon','verdexa','nebulor')];GOL=PED or ROC or SAN;MUS=VRX or NEB
@njit(fastmath=True,inline='always')
def ha9(x,y,z):
    h=(x*374761393+y*668265263+z*2147483647+1274126177)&0xffffffff;h=((h^(h>>13))*1274126177)&0xffffffff;h=((h^(h>>16))*2246822519)&0xffffffff;return ((h^(h>>13))&0xffffff)/16777215.
@njit(fastmath=True)
def rn9(x,y,z):
    X=int(np.floor(x));Y=int(np.floor(y));Z=int(np.floor(z));x-=X;y-=Y;z-=Z;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);s=0.
    for i in range(2):
        for k in range(2):
            for l in range(2):s+=ha9(X+i,Y+k,Z+l)*(x if i else 1-x)*(y if k else 1-y)*(z if l else 1-z)
    return s
@njit(parallel=True,fastmath=True)
def _pedras(p,S,F,ku,am):  # S: cx cy cz raio i0 i1 k ; F: nx ny nz h -> distância, pedra mais perto, segunda distância
    n=len(p);D=np.empty(n,np.float32);Q=np.empty(n,np.int32);E=np.empty(n,np.float32)
    for i in prange(n):
        x,y,z=p[i,0],p[i,1],p[i,2];d=9.;b=9.;b2=9.;q=0
        for s in range(len(S)):
            u=x-S[s,0];v=y-S[s,1];w=z-S[s,2];lo_=np.sqrt(u*u+v*v+w*w)-S[s,3]
            if lo_>b2+ku and lo_>b+ku:continue
            m=-9.;k=S[s,6]
            for f in range(int(S[s,4]),int(S[s,5])):
                a=u*F[f,0]+v*F[f,1]+w*F[f,2]-F[f,3];h=max(k-abs(a-m),0.)/k;m=max(a,m)+h*h*k*.25
            if m>lo_:lo_=m
            else:m=max(m,lo_)
            if m<b:b2=b;b=m;q=s
            elif m<b2:b2=m
            h=max(ku-abs(d-m),0.)/ku;d=min(d,m)-h*h*ku*.25
        if d<.05 and am>0:d+=am*(rn9(x*26,y*26,z*26)-.5)*2+am*.45*(rn9(x*70,y*70,z*70)-.5)*2
        D[i]=d;Q[i]=q;E[i]=b2-b
    return D,Q,E
if GOL:
    PS=[];PF=[];POS=[];g9=np.random.default_rng({'pedrin':3,'rochelon':5,'sanctelon':8}[ESP])
    def _fib(n):i=np.arange(n)+.5;ph=np.arccos(1-2*i/n);th=np.pi*(1+5**.5)*i;return np.stack([np.cos(th)*np.sin(ph),np.cos(ph),np.sin(th)*np.sin(ph)],1)
    def _poe(c,N_,H_,R,osso_,k):
        N_=nz(V(N_,float));H_=V(H_,float);R=np.eye(3) if R is None else R;Nw=N_@R.T;i0=sum(map(len,PF));PF.append(np.c_[Nw,H_]);dd=_fib(400);t=np.min(np.where(dd@N_.T>1e-3,H_/np.maximum(dd@N_.T,1e-3),9),1);PS.append([*c,t.max()+.01,i0,i0+len(N_),k]);POS.append(osso_)
    def pedra(c,r,b,nf=20,R=None,j=.10,k=.014):  # pedregulho facetado
        n=nz(_fib(nf)@rot('y',g9.uniform(0,360))+g9.normal(0,.10,(nf,3)));_poe(c,n,np.linalg.norm(n*V(r),axis=1)*(1-j*g9.random(nf)),R,b,k)
    def bloco(c,r,b,R=None,ch=.20,ponta=0,k=.008,t=.05,pd=(0,0)):  # bloco lapidado, com quinas chanfradas; ponta = altura da pirâmide
        r=V(r,float);N_=[];H_=[]
        for a in range(3):
            for s in(-1,1):n=np.zeros(3);n[a]=s;n=nz(n+g9.normal(0,t,3)*(np.arange(3)!=a));N_.append(n);H_.append(r[a])
        for a,e in((0,1),(0,2),(1,2)):
            for s in(-1,1):
                for z in(-1,1):n=np.zeros(3);n[a]=s;n[e]=z;n=nz(n+g9.normal(0,.10,3));N_.append(n);H_.append((abs(n[a])*r[a]+abs(n[e])*r[e])-ch*g9.uniform(.5,1.3)*min(r[a],r[e]))
        if ponta:
            for g in(0,90,180,270):o=V([np.sin(np.radians(g+20)),0,np.cos(np.radians(g+20))]);w=np.linalg.norm(o*r*V([1,0,1]));n=nz(o*ponta/w+V([0,1.,0]));a=V([pd[0],r[1],pd[1]]);N_.append(n);H_.append(n@a)
        _poe(c,N_,H_,R,b,k)
    ESg=lambda c,s:(c[0]*s,c[1],c[2])
    def Rm(R,s):return R if s>0 else V(np.diag([-1,1,1]))@R@np.diag([-1,1,1])
    def punho9(c,s,m,b,g=0.):  # punho de pedra: palma, quatro dedos dobrados e polegar
        c=V(c);R=Rm(rot('y',-16)@rot('z',g),s);P_=lambda *q:c+R@(V(q)*V([s,1,1])*m);pedra(P_(0,.02,-.02),V((.95,.80,.85))*m,b,18,k=.10*m)
        for k in range(4):x=(k-1.5)*.46;pedra(P_(x,-.18-.06*abs(k-1.4),.66),V((.27,.42,.36))*m,b,14,R,j=.06,k=.08*m);pedra(P_(x*.96,-.68,.42),V((.25,.30,.34))*m,b,14,R,j=.06,k=.08*m)
        pedra(P_(-.90,-.05,.45),V((.30,.46,.34))*m,b,14,R,j=.06,k=.08*m)
    def pe9(c,s,m,b,n=4):
        c=V(c);pedra(c+V([0,.42*m,-.25*m]),V((.78,.60,.95))*m,b,18,k=.10*m)
        for k in range(n):x=(k-(n-1)/2)*(1.62/n)*m;pedra(c+V([s*x,.27*m,(.74-.10*abs(k-(n-1)/2))*m]),V((.92/n,.30,.36))*m,b,14,j=.05,k=.08*m)
    if PED:
        olhar((.100,.638,.188),.0480,(.0480,.0260,.06),20,16,.0);HC,HR=V((0,.668,.0)),V((.300,.268,.266));NEC=.50;AMP9=.0020
        pedra(HC,HR,2,40,j=.04,k=.018);pedra((0,.545,.060),(.215,.120,.205),2,30,j=.05,k=.03)
        for s in(-1,1):
            bloco(ESg((.104,.686,.222),s),(.092,.027,.050),2,Rm(rot('y',22)@rot('z',19),s),ch=.35,k=.010);pedra(ESg((.140,.566,.128),s),(.095,.080,.095),2,22,j=.05,k=.03)
        bloco((0,.608,.246),(.040,.050,.030),2,rot('x',-14),ch=.5,k=.014);bloco((0,.500,.215),(.095,.030,.045),2,rot('x',10),ch=.5,k=.016)
        pedra((0,.345,-.005),(.262,.235,.238),1,36,j=.04,k=.020);BR9=[];PN9=[]
        for s in(-1,1):
            b=4 if s<0 else 6;l=8 if s<0 else 10
            pedra(ESg((.318,.475,-.010),s),(.088,.092,.092),b,22);pedra(ESg((.408,.330,.035),s),(.105,.130,.115),b+1,24);punho9(ESg((.392,.205,.120),s),s,.088,b+1)
            pedra(ESg((.150,.180,.015),s),(.100,.085,.105),l,20);pedra(ESg((.172,.095,.020),s),(.088,.070,.095),l+1,20);pe9(ESg((.180,.0,.060),s),s,.105,l+1)
        JW=V([[0,0,0],[0,.42,0],[0,NEC,0],[0,NEC,.1],[-.27,.50,-.01],[-.36,.41,.01],[.27,.50,-.01],[.36,.41,.01],[-.14,.23,0],[-.17,.14,.02],[.14,.23,0],[.17,.14,.02],[0,.4,-.1],[0,.4,-.15],[0,.4,-.2]])
    if ROC:
        olhar((.047,.943,.104),.0300,(.0290,.0095,.05),16,20,.0);HC,HR=V((0,.985,.040)),V((.108,.200,.108));NEC=.82;AMP9=.0012
        bloco((0,.950,.028),(.092,.125,.102),2,ch=.55,k=.006,t=.02);bloco((0,1.100,.014),(.090,.165,.088),2,rot('z',-2),ch=.45,ponta=.085,pd=(.01,0),t=.02);bloco((-.040,1.085,.066),(.030,.140,.038),2,rot('z',2),ch=.35,ponta=.06);bloco((.040,1.070,.060),(.030,.120,.042),2,rot('z',-2),ch=.35,ponta=.05)
        bloco((0,.965,.128),(.018,.062,.022),2,rot('x',-7),ch=.5);bloco((0,.862,.094),(.058,.036,.046),2,ch=.35,t=.02)
        for s in(-1,1):bloco(ESg((.052,.966,.122),s),(.050,.0125,.026),2,Rm(rot('y',18)@rot('z',21),s),ch=.35)
        bloco((0,.755,.010),(.205,.085,.100),1,ch=.45);bloco((0,.625,.020),(.112,.085,.088),1,ch=.45);bloco((0,.535,.012),(.090,.060,.076),1,ch=.45);pedra((0,.445,.010),(.112,.062,.088),1,18)
        for s in(-1,1):
            b=4 if s<0 else 6;l=8 if s<0 else 10;bloco(ESg((.105,.765,.070),s),(.095,.068,.054),1,Rm(rot('z',-10)@rot('y',14),s),ch=.45)
            pedra(ESg((.300,.745,-.005),s),(.085,.085,.085),b,18);bloco(ESg((.330,.615,.010),s),(.052,.095,.055),b,Rm(rot('z',9),s),ch=.4)
            R=Rm(rot('z',7)@rot('x',-5),s);bloco(ESg((.385,.355,.050),s),(.096,.175,.098),b+1,R,ch=.38,ponta=.045);bloco(ESg((.470,.400,.030),s),(.044,.200,.076),b+1,R,ch=.4,ponta=.075);bloco(ESg((.330,.330,.070),s),(.045,.120,.070),b+1,R,ch=.4,ponta=.04);punho9(ESg((.390,.125,.095),s),s,.088,b+1)
            bloco(ESg((.120,.360,.012),s),(.062,.095,.066),l,Rm(rot('z',9),s),ch=.42);bloco(ESg((.142,.265,.060),s),(.045,.050,.034),l+1,ch=.45);bloco(ESg((.145,.155,.005),s),(.060,.085,.064),l+1,Rm(rot('z',3),s),ch=.42);pe9(ESg((.152,.0,.045),s),s,.094,l+1)
        # ombros diferentes: um com pilar alto, outro com lascas em ponta
        bloco((-.250,.950,-.020),(.064,.200,.070),4,rot('z',3)@rot('y',12),ch=.35,ponta=.07,pd=(.02,0));bloco((-.355,.830,.010),(.052,.085,.075),4,rot('z',62),ch=.35,ponta=.10);bloco((-.290,.790,.060),(.080,.055,.050),4,rot('z',-14),ch=.45);bloco((-.330,.750,-.02),(.075,.050,.080),4,rot('z',20),ch=.45)
        for c,r,z,y,po in(((.270,.880,-.020),(.050,.090,.055),-24,10,.09),((.345,.850,.010),(.045,.085,.060),-56,0,.10),((.300,.830,.060),(.060,.045,.050),12,20,0),((.365,.785,.005),(.040,.075,.060),-84,10,.08),((.315,.790,-.045),(.075,.050,.060),-10,0,0)):bloco(c,r,6,rot('z',z)@rot('y',y),ch=.38,ponta=po)
        for x,y,z,a,h in((-.085,.80,-.10,14,.12),(.075,.83,-.095,-12,.10),(0,.70,-.10,0,.13)):bloco((x,y,z),(.045,h,.045),1,rot('x',-22)@rot('z',a),ch=.4,ponta=.05)
        JW=V([[0,0,0],[0,.42,0],[0,NEC,.02],[0,NEC,.1],[-.25,.77,0],[-.345,.525,.01],[.25,.77,0],[.345,.525,.01],[-.105,.44,0],[-.135,.275,.02],[.105,.44,0],[.135,.275,.02],[0,.4,-.1],[0,.4,-.15],[0,.4,-.2]])
    if SAN:
        olhar((.058,.882,.112),.0360,(.0350,.0110,.06),16,19,.0);HC,HR=V((0,.900,.020)),V((.128,.150,.130));NEC=.77;AMP9=.0024
        bloco((0,.905,.015),(.130,.150,.124),2,ch=.55,k=.008,t=.02);bloco((0,.990,.010),(.112,.080,.108),2,ch=.5,t=.02);bloco((0,.815,.076),(.092,.052,.070),2,ch=.5,t=.02);bloco((-.050,1.000,.090),(.034,.060,.040),2,rot('z',3),ch=.4);bloco((.052,.995,.090),(.036,.062,.040),2,rot('z',-3),ch=.4);bloco((0,.885,.150),(.020,.055,.024),2,rot('x',-8),ch=.5)
        for s in(-1,1):bloco(ESg((.062,.906,.134),s),(.062,.0150,.028),2,Rm(rot('y',16)@rot('z',20),s),ch=.35)
        pedra((0,.650,-.005),(.250,.155,.170),1,24,j=.07,k=.014);pedra((0,.440,.010),(.262,.200,.222),1,30,j=.06,k=.018)
        for s in(-1,1):
            b=4 if s<0 else 6;l=8 if s<0 else 10;pedra(ESg((.125,.690,.090),s),(.130,.095,.085),1,20)
            pedra(ESg((.345,.800,-.005),s),(.158,.160,.145),b,22,Rm(rot('z',-18),s),j=.12,k=.012);pedra(ESg((.270,.720,.03),s),(.090,.090,.090),b,16);pedra(ESg((.392,.610,.010),s),(.070,.085,.072),b,18)
            pedra(ESg((.445,.420,.030),s),(.108,.195,.125),b+1,26,Rm(rot('z',5),s),j=.10,k=.018);bloco(ESg((.505,.440,.015),s),(.048,.165,.085),b+1,Rm(rot('z',7),s),ch=.5,ponta=.05);punho9(ESg((.425,.200,.080),s),s,.092,b+1)
            pedra(ESg((.158,.255,.010),s),(.095,.085,.095),l,18);pedra(ESg((.170,.150,.012),s),(.082,.075,.088),l+1,20);pe9(ESg((.176,.0,.050),s),s,.100,l+1,3)
        # arco de pedra atrás
        ARC=V((0,.590,-.215));NB=19;AI,AO=.495,.665
        for k in range(NB):
            g=np.radians(-104+208*k/(NB-1));o=V([np.sin(g),np.cos(g),0]);R=rot('z',-np.degrees(g));w=(AO-.012)*np.radians(208/(NB-1))/2-.003;bloco(ARC+o*(AI+AO)/2,(w,(AO-AI)/2+(.004 if k%2 else 0),.040+(.004 if k%2 else 0)),1,R,ch=.10,t=.006,k=.004)
        bloco(ARC+V([0,.588,.030]),(.080,.080,.050),1,rot('z',45),ch=.10,t=.0,k=.006)
        JW=V([[0,0,0],[0,.42,0],[0,NEC,.0],[0,NEC,.1],[-.27,.76,0],[-.40,.55,.01],[.27,.76,0],[.40,.55,.01],[-.15,.31,0],[-.165,.20,.01],[.15,.31,0],[.165,.20,.01],[0,.4,-.1],[0,.4,-.15],[0,.4,-.2]])
    PS=V(PS,'f8');PF=np.concatenate(PF).astype('f8');POS=np.array(POS);bocal=lambda p:elip(p,(0,-5,0),(.01,)*3)
    def qual9(p):return _pedras(np.ascontiguousarray(p,'f8'),PS,PF,.006,0.)
    def sdf(p):
        s_=p.shape[:-1];d=_pedras(p.reshape(-1,3).astype('f8'),PS,PF,.006,AMP9)[0].reshape(s_);a=p.astype('f4').copy();a[...,0]=np.abs(a[...,0]);d=tira(d,elip(a,OA,OE,RA),.005);return np.maximum(d,.001-p[...,1]).astype('f4')
    sdc=sdf;OMB,COT=JW[6],JW[7];MAO=COT+V([.03,-.2,.05])
if VRX:
    olhar((.082,.112,.472),.0420,(.0400,.0130,.07),26,-24,.0)
    LAG=[(0,.150,.455,.128),(0,.190,.385,.178),(0,.225,.280,.214),(0,.218,.160,.200),(0,.182,.030,.168),(0,.176,-.100,.162),(0,.190,-.225,.174),(0,.160,-.350,.146),(0,.118,-.460,.110),(0,.098,-.555,.088),(0,.116,-.640,.080),(0,.150,-.715,.074)]
    LAS=rolo_([LAG],40);LCV=_CS(np.linspace(0,1,len(LAG)),V(LAG,float));_s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(V(LAG)[:,:3],axis=0),axis=1))];LCV=_CS(_s/_s[-1],V(LAG,float));LU=np.linspace(0,1,400);LZ=LCV(LU)[:,2]
    GOT=[];g9=np.random.default_rng(4)
    for k in range(13):  # dobras que escorrem até o chão
        z=.20-.072*k+g9.uniform(-.012,.012);c=LCV(np.interp(-z,-LZ,LU));r=c[3]
        for f_,e_ in((.78,1.02),(.40,.62)):x=r*(f_+g9.uniform(-.05,.05));GOT.append([(x,c[1]-r*.10,z,.034),(r*e_*.98,c[1]*.42,z+.012,.028),(r*e_*1.03,.040,z+.020,.021),(r*e_*1.06,.012,z+.030,.017)])
    GOS=rolo_(GOT,8);NAL=13
    def ulag(p):return np.interp(-p[...,2],-LZ,LU)
    def anel9(p):  # gomos: só depois da cabeça
        u=ulag(p);x=np.mod(u*NAL+.22*np.abs(p[...,1]-.15)*6,1);return (np.sin(np.pi*x)**.55-.62)*ss(.27,.36,u)*ss(1.0,.95,u),u,x
    def bocal(p):return elip(p,(0,-5,0),(.01,)*3)
    def sdc(p):
        s_=p.shape[:-1];q=p.reshape(-1,3).astype('f8');d=_rolos(q,LAS,.03)[0].reshape(s_);d=d-.032*anel9(p)[0];d=un(d,rolos(p,GOS,.012),.030);d=un(d,elip(p,(0,.118,.500),(.112,.078,.075)),.05)
        d=un(d,caps(p,(.050,.142,.545),(.125,.128,.488),.020,.022),.030);return np.maximum(tira(d,elip(p,OA,OE,RA),.005),.002-p[...,1])
    def sdf(p):p=p.astype('f4');a=p.copy();a[...,0]=np.abs(a[...,0]);return (sdc(a)+.010*(np.sin(p[...,0]*31+p[...,2]*17)*np.sin(p[...,1]*29+p[...,2]*23))*ss(.03,.10,p[...,1])).astype('f4')
    JW=V([[0,0,0],[0,.42,0],[0,.20,.16],[0,.15,.3],[-.12,.1,.1],[-.14,.05,.1],[.12,.1,.1],[.14,.05,.1],[-.1,.1,-.2],[-.12,.05,-.2],[.1,.1,-.2],[.12,.05,-.2],[0,.17,-.20],[0,.13,-.40],[0,.10,-.56]]);OMB,COT,MAO=JW[6],JW[7],JW[7]
if NEB:
    olhar((.0470,.795,.034),.0460,(.0410,.0330,.075),14,8,.0)
    RAZ=[];g9=np.random.default_rng(12);JR=[]
    for k in range(9):  # raízes penduradas
        a=np.radians(k*40+12);o=V([np.sin(a),0,np.cos(a)*.85]);r=.112 if k%3 else .055;y1=g9.uniform(.010,.085);L=[]
        for t in np.linspace(0,1,7):q=o*V([.92,1,1])*(r+.070*t+.022*np.sin(t*7+k*2))+V([.016*np.sin(t*8+k),.335+(y1-.335)*t,.016*np.cos(t*9+k*1.7)]);L.append((*q,(.030 if k%3 else .032)*(1-t)**.8+.0085))
        RAZ.append(L);JR.append((o,k))
    for s,L_ in((-1,((.465,.02,.205,.25,.150,.05),(.440,.07,.250,.17,.085,.14),(.430,-.05,.235,.13,.060,-.13))),(1,((.475,.01,.215,.27,.175,.04),(.445,.08,.240,.16,.070,.15),(.420,-.06,.250,.15,.090,-.12)))):  # tentáculos que saem dos lados do corpo
        for n_,(y0,z0,x1,ym,y1,z1) in enumerate(L_):
            P9=_CS([0,.28,.62,1],V([(.085*s,y0,z0*.6),(x1*.72*s,y0-.030,z0),(x1*s,(ym+y0)*.47,(z0+z1)/2),((x1+(.045 if n_%2 else -.035))*s,y1,z1)]));L=[]
            for t in np.linspace(0,1,9):q=P9(t)+V([.017*np.sin(t*11+n_*2+s),0,.017*np.cos(t*10+n_)])*ss(.15,.5,t);L.append((*q,.040*(1-t)**.75+.0085))
            RAZ.append(L)
    RAS=rolo_(RAZ,18);TUF=rolo_([[(.075*s,.655,.0,.030),(.125*s,.690,.0,.018),(.165*s,.715,-.01,.006)] for s in(-1,1)]+[[(.08*s,.63,.02,.026),(.140*s,.640,.02,.015),(.180*s,.625,.02,.006)] for s in(-1,1)],7)
    bocal=lambda p:elip(p,(0,.713,.112),(.0240,.0260,.060))
    def corpo9(p):d=elip(p,(0,.790,.005),(.108,.122,.106));d=un(d,elip(p,(0,.705,.012),(.092,.080,.092)),.05);d=un(d,elip(p,(0,.560,.0),(.130,.130,.108)),.06);d=un(d,elip(p,(0,.440,.0),(.146,.130,.120)),.05);return un(d,elip(p,(0,.345,0),(.112,.070,.098)),.05)
    def sdf(p):
        p=p.astype('f4');a=p.copy();a[...,0]=np.abs(a[...,0]);d=corpo9(a);d=un(d,rolos(p,RAS,.010),.022);d=un(d,rolos(p,TUF,.01),.02);w=ss(.045,.075,np.linalg.norm((a-OLHO.astype('f4'))*V([1,1,.6],'f4'),axis=-1))*ss(.035,.06,np.linalg.norm((p-V([0,.706,.106],'f4'))*V([1,1,.6],'f4'),axis=-1))
        d=d-.0065*w*(np.sin(p[...,0]*61+3*np.sin(p[...,1]*21))*np.sin(p[...,1]*57+2*np.sin(p[...,2]*31))*np.sin(p[...,2]*53+1.));d=tira(d,elip(a,OA,OE,RA),.008);return tira(d,bocal(p),.008).astype('f4')
    sdc=sdf;JW=V([[0,0,0],[0,.42,0],[0,.67,0],[0,.70,.06],[-.10,.60,.015],[-.205,.445,.06],[.10,.60,.015],[.205,.445,.06],[-.05,.3,0],[-.05,.2,0],[.05,.3,0],[.05,.2,0],[0,.36,0],[0,.24,0],[0,.13,0]]);OMB,COT,MAO=JW[6],JW[7],JW[7]

if GEL:PLS=dict(glacior=('bdb1d4','7c6da6','e6def0','43346a'),yetarion=('c2afc6','806790','e6d8e4','432c58')).get(ESP);exec(open('fam_p.py').read())
