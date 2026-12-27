# peças dos corpos livres: pelo dos espíritos, mechas de luz, dentes, barbatanas de água, bolhas (roda dentro de extras3.py)
def Wn(b):return lambda X:np.tile(np.eye(NJ)[b],(len(X),1))
OUR_=('c07a14','ffc83c','fff2a8','ffffe0');AZU=('1a5ab8','3a9ae8','a0e8ff','f4ffff')
def bolhas(L):
    for q_,r_ in L:esfera(V(q_),r_,1,AZU)
def faisca(c,r_,W=1,cs_=('d08a1c','ffd24a','fff6c0')):
    for d in((0,1,0),(0,-1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1)):cristal(V(c),d,r_*(1.7 if d[1] else 1.),r_*.30,W,cs_)
if ESPI:
    def pelo_esp(n,f_,l0,l1,lg,lift,seg=3,cai=.18):
        n=int(n);ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);ce=P[I].mean(1);w=ar*ss(.006,.022,olhod(ce))*ss(.004,.018,bocal(ce) if not AL else np.hypot(np.maximum(np.abs(ce[:,0])-.045,0),ce[:,1]-.552)+9*(ce[:,2]<.15))*(1-.96*np.clip(runas(ce,N[I[:,0]]),0,1))*f_(ce)
        p=amostra(w,n);nn=norm(p);d=fluxo(p,nn);c=cor(p,nn,d)[0];c=np.clip(c*(1+rng.normal(0,.07,(n,1))),0,1);mechas(p,nn,d,rng.uniform(l0,l1,n),lg*rng.uniform(.7,1.3,n)*ESPES**.7,lift*rng.uniform(.5,1.4,n),c*.97,np.clip(c*1.05+.02,0,1),pesos(p),oclusao(p,nn)**.5,raiz=.93,seg=seg,junta=max(2,int(10*min(1,n/4000))),cai=cai,sol=.10)
    dtp=lambda c:ss(.045,.0,rolos(c,TOPO,.022));pelo_esp(NPEL*(.30 if DET==1 else .18),lambda c:dtp(c)*ss(CB_C[1]+.10,CB_C[1]+.20,c[:,1]),.024,.044,.0050,.14,4,.06)
    # fiapos de névoa que se soltam dos rolos e das mechas
    LU_=('e2d8e6','cbb8e4','a688d6') if not AL else ('dcd2e6','b49ae0','7c56d0','5a34b8')
    def solto(pts,r_,W,cs_=LU_,ach=.55):MD.add(*tubo(pts,lambda u:r_*np.sin(np.pi*np.clip(.10+.90*u,0,1))**.8+.0006,lambda u,v,X:pal(cs_,np.clip(u*.95+.16*(ruido(X,16.)-.5),0,1))*(.86+.16*np.abs(np.sin(v*np.pi*4+u*5)))[:,None],W,22,9,ach))
    rq=np.random.default_rng(11)
    def fiapos_(S,W,nq,r_,la):
        cur=[S[S[:,8]==c] for c in np.unique(S[:,8])]
        for k in range(nq):
            G=cur[k%len(cur)];m=len(G);a=int(m*rq.uniform(.18,.42));b=min(m-1,a+int(m*rq.uniform(.42,.62)));t=nz(G[a,4:7]);o=rq.normal(size=3);o[1]=abs(o[1])*.8;o=nz(o-t*(o@t));pts=[]
            for z in np.linspace(0,1,7):q=G[int(a+(b-a)*z)];pts.append(q[:3]+o*(q[3]*.86+la*z**2.2)+t*la*.5*z*z)
            pts=V(pts);pts[:,1]=np.maximum(pts[:,1],.012);solto(pts,r_*rq.uniform(.7,1.3),W)
    fiapos_(TOPO,Wn(2),10 if not AL else 34,.0105 if not AL else .0150,.030 if not AL else .055)
    fiapos_(CHAO,Wn(1),14 if not AL else 26,.0105 if not AL else .0140,.030 if not AL else .045)
    if not AL:
        for q_,r_ in(((.32,.92,.05),.016),((-.31,.86,.10),.013),((.40,.44,.05),.015),((-.38,.42,.08),.016),((-.30,.24,.20),.011),((.33,.24,.22),.013)):faisca(q_,r_)
    else:
        for s_ in(-1,1):
            for k in range(4):a=np.radians(20+20*k);b=OA*V([s_,1,1])+V([s_*np.cos(a)*OE[0]*1.0,np.sin(a)*OE[1]*1.10,.010]);MD.add(*tubo([b,b+V([s_*np.cos(a)*.020,np.sin(a)*.014+.004,.010]),b+V([s_*np.cos(a)*.046,np.sin(a)*.026+.014,.004])],lambda u:.0056*(1-u)+.0006,lambda u,v,X:pal(('2a1640','4a2a70'),u),Wn(2),9,7))
        for L_ in curvas_al():
            for s_ in(-1,1):
                P_=[]
                for x,y in L_:
                    z=.45
                    for _ in range(60):
                        d=float(sdf(V([[x*s_,y,z]]))[0])
                        if d<1e-4:break
                        z-=max(d*.95,3e-4)
                    d<2e-3 and P_.append(V([x*s_,y,z+.0020]))
                if len(P_)<2:continue
                P_=[P_[0]]+[b for a,b in zip(P_[:-1],P_[1:]) if np.linalg.norm(a-b)>1e-4]
                if len(P_)>2 or np.linalg.norm(P_[0]-P_[-1])>.01:P_=P_ if len(P_)>2 else [P_[0],(P_[0]+P_[-1])/2,P_[-1]];MD.add(*tubo(P_,lambda u:.0056*np.sin(np.pi*np.clip(.10+.84*u,0,1))**.5,lambda u,v,X:pal(('c08020','f4c448','fff0a8'),.3+.5*ruido(X,30.)),Wn(2),max(16,len(P_)*2),7))
        for q_,r_ in(((-.47,1.00,.12),.050),((.60,.93,.12),.046),((-.58,.36,.24),.046)):
            esfera(V(q_),r_,1,OUR_);anelfogo(V(q_),r_*1.55,1,rot('x',70),.0032,('e0a02c','fff0a0'));anelfogo(V(q_),r_*1.55,1,rot('x',15)@rot('z',30),.0028,('e0a02c','fff0a0'))
            for k in range(4):a=k*1.571;cristal(V(q_)+V([np.cos(a),np.sin(a),0])*r_*1.45,(np.cos(a),np.sin(a),0),r_*.75,r_*.14,1,('d08a1c','ffd24a','fff6c0'))
        for q_,r_ in(((.26,1.24,.02),.011),((-.30,1.18,-.02),.010),((.58,.38,.22),.012),((-.62,.72,.05),.010)):faisca(q_,r_)
if TUB:
    # dentes triangulares
    y0_=lambda x:BY+BC*x*x;hb,XB=BH,BW
    for k in range(-6,7) if not BG else range(-9,10):
        x=k*(XB*.86/(6 if not BG else 9));h=hb*np.sqrt(max(0,1-(x/XB)**2))*.72;z=.55
        for _ in range(120):
            d=float(sdf(V([[x,y0_(x)+h+.006,z]]))[0])
            if d<1e-4:break
            z-=max(d*.9,3e-4)
        for s_,bn in((-1,2),(1,3)):
            if s_>0 and k%2:continue
            b=V([x,y0_(x)-s_*h*1.0,z-.015]);GR.add(*tubo([b-V([0,s_*.004,0]),b+V([0,s_*h*.62,.001]),b+V([0,s_*h*1.15,-.001])],con(.0052 if not BG else .0048),gr('dcd4c0','ffffff'),bn,8,7))
    MD.add(*esf((0,BY-.006,(.262 if not BG else .345)),(.066 if not BG else .074,.011,.050),lambda X,q:pal(('8a2a3a','e0707e'),.4+.5*ruido(X,50.)),3,12,17))
    if not BG:bolhas([((.33,.66,.10),.026),((.38,.60,.02),.015),((-.34,.62,.16),.019),((-.30,.30,.22),.017),((.36,.26,.14),.013),((-.38,.44,-.10),.020),((.20,.74,-.20),.014)])
    else:
        AG2=('2a92b8','52c8dc','9af0f0','eafffa');FGA=('1a90b0','4ae0e8','c8fff8','80f0f0','2aa8c8')
        def fiapo(b,pts,r_,W,cs_=AG2,ach=.35):b=V(b,float);MD.add(*tubo([b]+[b+V(q,float) for q in pts],lambda u:r_*(1-u)**.65+.0008,lambda u,v,X:pal(cs_,np.clip(u+.15*(ruido(X,24.)-.5),0,1))*(.82+.22*np.abs(np.sin(v*18+u*6)))[:,None],W,20,9,ach))
        for sx in(-1,1):
            O_,C_,M2=[q*V([sx,1,1]) for q in(OMB,COT,MAO)];w1=lambda X:pesos(X)
            for k in range(8):t=.22+.10*k+rng.uniform(-.03,.03);l=rng.uniform(.75,1.6)*(1.2-.5*abs(t-.55));b=(O_*(1-t*2)+C_*t*2) if t<.5 else (C_*(2-2*t)+M2*(2*t-1));b=b+V([0,0,-.095*(1-.72*t)]);h_=rng.uniform(-.02,.03);fiapo(b,[(sx*.012*l,h_*.3,-.045*l),(sx*.040*l,h_,-.095*l),(sx*.075*l,h_*.4+.02,-.135*l),(sx*.080*l,h_+.05*l,-.165*l)],rng.uniform(.017,.026),w1,AG2,.24)
            for k in range(4):b=V([sx*.125,.405,.0-.075*k]);l=rng.uniform(.8,1.5);fiapo(b,[(sx*.02,-.035*l,-.02),(sx*.035,-.075*l,-.05),(sx*.015,-.110*l,-.10*l)],.0150,w1,AG2,.3)
        for k in range(6):
            t=(k+.8*rng.random())/6;b=V([0,.660+.300*t,-.55])
            while float(sdf(b[None])[0])>0 and b[2]<.1:b[2]+=.002
            l=rng.uniform(.7,1.55);d_=rng.uniform(-.02,.02);fiapo(b+V([0,0,.010]),[(d_*.3,.004,-.045*l),(d_,.012,-.095*l),(d_*.4,.040*l,-.135*l),(-d_,.085*l,-.150*l)],rng.uniform(.028,.044),pesos,AG2,.20)
        for k in range(7):z=-.24-.066*k+rng.uniform(-.015,.015);l=rng.uniform(.7,1.5);c_=np.array([np.interp(-z,-CAUV[:,2],CAUV[:,j]) for j in range(4)]);b=V([0,c_[1]+c_[3]*.9,z]);d_=rng.uniform(-.015,.015);fiapo(b,[(d_,.024*l,-.030*l),(-d_,.048*l,-.075*l),(0,.078*l,-.100*l)],.0165,pesos,AG2,.26)
        # fita de luz que sai da cauda
        FT_=[(0,.80,-.825),(.03,.93,-.90),(.10,1.04,-.89),(.06,1.13,-.80),(-.06,1.16,-.76),(-.10,1.23,-.70),(-.02,1.29,-.66),(.09,1.28,-.64)]
        for o_,r_,cs_ in((0,.040,('2a88b0','7adce0','c8f4e0','f4fff8')),(.018,.020,('f0c040','fff0a0','c0fff4','ffffff')),(-.020,.014,('58d8e8','c8fff8','fff0a0','ffffff'))):MD.add(*tubo([V(q)+V([o_,o_*.6,0]) for q in FT_],lambda u:r_*np.sin(np.pi*np.clip(.18+.80*u,0,1))**.7+.0008,lambda u,v,X:pal(cs_,u)*(.80+.25*np.abs(np.sin(v*16+u*22)))[:,None],14,56,11,.42))
        for q,l in(((.0,.345,.02),.10),((.09,.36,.10),.08),((-.09,.36,.08),.08),((.05,.35,-.14),.09),((-.05,.35,-.12),.09)):chama(V(q)+V([0,.03,0]),(0,-1,-.45),l,l*.15,1,2,FGA)
        bolhas([((-.30,.82,.16),.034),((.24,.84,.12),.024),((.40,.68,-.10),.020),((-.42,.70,-.05),.018),((-.26,.28,.20),.016),((.32,.24,.18),.018)])
if CAR:
    for k in range(4):
        n_=15+2*k;s_,i=((-1,1)[k%2],1+k//2);NOVOS.append((f'rabo{k}a',1,PER[i][0]*V([s_,1,1]),'pata',(s_,i,0)));NOVOS.append((f'rabo{k}b',n_,PER[i][1]*V([s_,1,1]),'pata',(s_,i,1)))
    # serrilha dentro das pinças e espinhos na borda da casca
    for sx in(-1,1):
        bn=(5,7)[sx>0]
        for k in range(6):
            y=.612+.026*k;z=.312+.05*(y-.6);Y_,Z_=TP((0,y,z))[1:]
            for dx,lim in((1,.60),(-1,.28)):
                x=.445
                while float(sdf(V([[TP((x,0,0))[0],Y_,Z_]]))[0])>0 and dx*(lim-x)>0:x+=dx*.002
                if dx*(lim-x)>.01:GR.add(*esf(((TP((x,0,0))[0]+dx*.001)*sx,Y_,Z_),(.0150*(1-.09*k),.0135*(1-.09*k),.0145),lambda X,q:pal(('e8a860','ffe8b8'),q[:,1]*.5+.5),bn,8,11))
    for k in range(26):  # verruguinhas claras na casca
        a=rng.uniform(-2.6,2.6);h=rng.uniform(.05,.95);q=V([np.sin(a)*np.cos(h),np.sin(h),-np.cos(a)*np.cos(h)]);c_=KC+q*KR*.997;MD.add(*esf(c_,(rng.uniform(.005,.0085),)*3,lambda X,q:pal(('ff8a4a','ffc890'),q[:,1]*.5+.5),Wn(2),6,9))
    bolhas([((.36,.80,.05),.032),((.40,.71,.12),.015),((-.30,.10,.42),.018),((.60,.42,.10),.014),((-.56,.40,-.10),.013)])
    PZN.update({1:qz(('x',-4.)),4:qz(('y',-36.),('z',-34.)),5:qz(('z',-14.),('x',-6.),('y',14.)),6:qz(('y',22.),('z',-14.),('x',22.)),7:qz(('x',34.),('y',6.))})
