# pesos, cores e regiões de Carangax, gnomos e Lumbraxa (roda depois de fam_l2.py)
def pal(cs_,u):
    u=np.clip(u,0,1)*(len(cs_)-1);i=np.minimum(u.astype(int),len(cs_)-2);t=(u-i)[:,None];A=V([hx(c) for c in cs_]);return A[i]*(1-t)+A[i+1]*t
def _ag(p):q=p.copy();q[:,0]=np.abs(q[:,0]);return q
pesos_base=pesos
def _doma(W,k,b):W*=(1-k)[:,None];W[:,b]+=k
def pesos(p):
    W=pesos_base(p);q=_ag(p)
    if CGX:
        k=ss(.030,.0,np.minimum(elip(p,KC,KR),elip(p,(0,.285,-.05),(.255,.085,.225))));k=np.maximum(k,ss(.02,.0,rolos(q,ESPS[(ESPS[:,8]<6)|(ESPS[:,8]>11)],.006))*(q[:,1]>.22));L=np.minimum.reduce([caps(q,a,b,.046,.054) for a,b,c,e in PER]);k=k*(1-ss(.27,.33,q[:,0])*ss(.02,.0,L));k=np.maximum(k,ss(.012,.0,np.minimum(placas7(q),aba7(q)))*ss(-.004,.012,L));_doma(W,k,2)
        for s_,dd,b0 in((-1,braco_e(p*V([-1,1,1])),4),(1,braco_d(p),6)):
            d_=dd;m=ss(.016,.0,d_)*(p[:,0]*s_>.24);a,b,c=BR7[s_];t=ss(-.02,.02,(p-b)@nz(c-b));_doma(W,m*(1-t),b0);_doma(W,m*t,b0+1)
    if VLD:
        k=ss(.06,.13,p[:,2])*ss(.33,.39,p[:,1]);_doma(W,np.clip(np.maximum(k,(p[:,1]>.54)*(p[:,2]>.05)),0,1),2);j=.38*ss(.012,-.030,p[:,1]-yb_(p))*ss(.14,.26,p[:,2])*ss(.32,.37,p[:,1]);W[:,3]+=W[:,2]*j;W[:,2]*=1-j
        for a in(8,9,10,11):m=ss(-.38,-.44,p[:,2])*(p[:,1]>.25);W[:,12]+=W[:,a]*m;W[:,a]*=1-m
        for b in(8,10,9,11):m=ss(.11,.08,q[:,0]);W[:,1]+=W[:,b]*m;W[:,b]*=1-m
    if RAN and not VLD:
        k=ss(.02,.09,p[:,2]+.6*(p[:,1]-.40))*ss(.285,.34,p[:,1]);_doma(W,np.clip(np.maximum(k,(p[:,1]>.50)*(p[:,2]>.0)),0,1),2);j=.38*ss(.012,-.030,p[:,1]-yb_(p))*ss(.08,.19,p[:,2])*ss(.28,.34,p[:,1]);W[:,3]+=W[:,2]*j;W[:,2]*=1-j
        for a,b in((8,12),(9,12),(10,12),(11,12)):m=ss(-.32,-.36,p[:,2])*(p[:,1]>.2);W[:,12]+=W[:,a]*m;W[:,a]*=1-m
        for b in(8,10,9,11):m=ss(.12,.09,q[:,0]);W[:,1]+=W[:,b]*m;W[:,b]*=1-m
    if GNO or MON:
        dT=np.minimum(tronco_(q),perna_(q));dC=cabeca_(q);h=ss(NEC-.02,NEC+.03,p[:,1])*ss(.03,-.03,dC-np.minimum(tronco_(q),bracos_(p)));_doma(W,h,2)
        for s_,b0 in((-1,4),(1,6)):
            d_=braco_(p,s_);a,b,c=BR7[s_];m=ss(.012,-.012,d_-np.minimum(dT,dC))*(p[:,0]*s_>(TR[0][1][0]*.30 if not PK else -.02));t=ss(-.03,.03,(p-b)@nz(nz(c-b)+nz(b-a)));o=ss(.0,.06,(p-a)@nz(b-a)+BRR[0]*.55);_doma(W,m*o*(1-t),b0);_doma(W,m*o*t,b0+1)
            o_=4 if b0==6 else 6
            for k in(o_,o_+1):z=m*o;W[:,k]*=1-z
        t=ss(CIN-.02,CIN-.10,p[:,1])*(1-ss(.012,-.012,bracos_(p)-np.minimum(dT,dC)))
        for b in(4,5,6,7):W[:,1]+=W[:,b]*t;W[:,b]*=1-t
    if GNO or MON:  # barriga e peito acompanham o colete, sem atravessar a roupa
        k=ss(.010,-.010,tronco_(q)-np.minimum(np.minimum(bracos_(p),dC),perna_(q)))*ss(NEC+.02,NEC-.03,p[:,1])*ss(CIN-.05,CIN-.01,p[:,1]);_doma(W,k,1)
    return W/np.maximum(W.sum(1,keepdims=True),1e-9)
fluxo_base=fluxo
def fluxo(p,n):
    z0=0*p[:,0]
    if GNO or MON:f=np.stack([z0,-1+z0,-.1+z0],1);k=ss(.03,.0,bracos_(p))[:,None];s_=np.where(p[:,0]<0,-1,1);a=np.stack([V(BR7[s][1])-V(BR7[s][0]) for s in(-1,1)]);f=f*(1-k)+a[(s_>0).astype(int)]*3*k
    elif RAN:f=np.stack([np.sign(p[:,0])*.2,-.25+z0,-1+z0],1);t=ss(-.30,-.40,p[:,2])[:,None];f=f*(1-t)+V([0,.6,-.6])*t
    else:f=np.stack([p[:,0]-KC[0],-.2+z0,(p[:,2]-KC[2])],1)*4
    return nz(f-n*(f*n).sum(1,keepdims=True))
def pintas7(p):  # manchinhas do sapo
    global PT7
    if 'PT7' not in globals():
        r_=np.random.default_rng(5);a=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);c=P[I[r_.choice(len(I),6000,p=a/a.sum()),0]];n=norm(c);L=[]
        for q,m in zip(c,n):
            if m[1]>.12 and q[1]>.10 and not(q[2]>(.16 if not VLD else .24) and q[1]<.52) and not(VLD and abs(q[0])>.24) and all(np.linalg.norm(q-z)>(.040 if not VLD else .052) for z in L):L.append(q)
        PT7=(cKDTree(V(L)),r_.uniform(.0070,.0165,len(L))*(1.3 if VLD else 1.))
    d,i=PT7[0].query(p,workers=-1);return ss(1.10,.84,d/PT7[1][i]*(1+.35*(ruido(p,55.)-.5)))
def runas(p,n):
    if not CGX:return np.zeros(len(p))
    ax_=np.abs(p[:,0]);az=np.arctan2(ax_,p[:,1]-.25)*.29;zz=p[:,2]
    L=[[(.215,.020),(.180,.045),(.180,.090),(.145,.105)],[(.200,.120),(.165,.140),(.150,.175)],[(.13,.020),(.10,.035),(.10,.075),(.06,.095),(.06,.050),(.02,.035)],[(.10,.075),(.13,.100),(.11,.140)],[(.06,.095),(.02,.120),(.02,.080),(-.03,.065),(-.03,.030)],[(.02,.120),(.03,.165),(-.01,.190),(-.01,.150),(-.05,.130)],[(-.03,.065),(-.07,.085),(-.07,.125),(-.11,.145),(-.11,.100),(-.15,.085)],[(-.07,.040),(-.12,.045),(-.12,.070)],[(-.05,.130),(-.06,.175),(-.10,.195),(-.10,.165)],[(-.11,.145),(-.15,.165),(-.15,.210),(-.19,.225)],[(-.15,.085),(-.19,.100),(-.19,.145),(-.23,.160)],[(-.16,.030),(-.20,.040),(-.20,.070)],[(.07,.150),(.06,.200),(.02,.215)],[(-.01,.215),(-.05,.235),(-.09,.225)]]
    k=ss(.0062,.0026,dlin(zz,az,L))*(p[:,1]>.415)*(ax_<.36)*(n[:,2]<.96)*(np.linalg.norm((_ag(p)-V([.078,.372,.222])),axis=1)>.055)
    q=p*V([-1,1,1]);f=ss(.02,.0,rolos(q,PINS,.012))*(p[:,0]<-.3)*(n[:,2]>.0);L2=[[(.500,.395),(.520,.350),(.495,.320),(.530,.295),(.560,.320)],[(.530,.295),(.545,.250),(.580,.255),(.585,.205)],[(.545,.250),(.550,.205),(.570,.170),(.560,.130)],[(.480,.345),(.470,.300),(.450,.270),(.440,.230)],[(.590,.165),(.575,.130)]];return np.maximum(k,ss(.0062,.0026,dlin(q[:,0],p[:,1],L2))*f)
def regioes(p):  # gnomo: 0 pele, 1 calça, 2 bota, 3 manga
    q=_ag(p);dB=bracos_(p);dT=np.minimum(tronco_(q),perna_(q));dC=cabeca_(q);br=ss(.004,-.004,dB-np.minimum(dT,dC));co=1-br;y=p[:,1]+.006*(ruido(p,30.)-.5);bo=co*ss(JOE+.004,JOE-.004,y);ca=co*ss(CIN+.004,CIN-.004,y)*(1-bo)
    if PK:ca=ca*ss(.350,.342,y)*0+ca*ss(.395,.40,y)  # Pirotek: coxa nua, tanga de couro
    ma=0*br
    if PI:
        for s_ in(-1,1):a,b,c=BR7[s_];ma=np.maximum(ma,br*(p[:,0]*s_>0)*(1-ss(.60,.64,(p-b)@(c-b)/((c-b)@(c-b)))))
    return ca,bo,ma,br
def corz(p,n,cabz):
    ax_=np.abs(p[:,0]);z0=np.zeros(len(p));r1=ruido(p,11.);r2=ruido(p,40.,9.);c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-np.clip(w,0,1))[:,None]+hx(k)*np.clip(w,0,1)[:,None]
    if cabz:return c,z0,z0,z0
    q=_ag(p);od=olhod(p);c=mix(c,PAL[1],ss(.40,.72,r1)*.45);c=mix(c,PAL[2],ss(.5,.8,ruido(p,8.,4.))*.5);sg=lambda g:np.clip((g-g.mean())/(g.std()*2.2+1e-6),-1,1);f_=fluxo(p,n);g1=sg(fios(p,f_,.018,.11,14))
    if CGX:
        c=mix(c,PAL[2],ss(.0,.95,n[:,1]+.25*n[:,2])*.66);c=mix(c,PAL[1],ss(.25,-.7,n[:,1])*.80);c=mix(c,PAL[1],ss(.55,.85,ruido(p,7.,5.))*.32);c=mix(c,'ff8a3c',ss(.60,.9,ruido(p,17.,8.))*ss(.1,.8,n[:,1])*.40);c=mix(c,PAL[2],ss(.1,.8,g1)*.28)
        S_=[ESPS];d,u,_,_=rolou(q,ESPS,.006);k=ss(.012,.0,d);c=mix(c,'8a1408',k*ss(.45,.05,u)*.35);c=mix(c,'ffb468',k*ss(.55,1.,u)*.80)
        dp,tp_=placas7(q,1);k=ss(.008,.0,dp)*(p[:,1]>.33);c=mix(c,'8a1408',k*ss(.30,-.1,tp_)*.60);c=mix(c,'ff9a48',k*ss(.55,1.,tp_)*.55);c=mix(c,'ffca80',k*ss(.86,1.02,tp_)*.65);da,ta=aba7(q,1);k=ss(.008,.0,da)*(ax_>.12);c=mix(c,'ffb468',k*ss(.55,1.05,ta)*.62)
        for S_,s_ in((PINS,-1),(FOIS,1)):d,u,_,_=rolou(p*V([s_,1,1]),S_,.012);k=ss(.014,.0,d)*(p[:,0]*s_>.28);c=mix(c,'8a1408',k*ss(.25,.55,ruido(p,15.,3.))*.25);c=mix(c,'2a0a08' if s_<0 else 'ffb468',k*ss(.80,1.,u)*.75)
        for a,b,d_,e in PER:
            for w_,m in((np.linalg.norm(q-b,axis=1)-.050,.016),(np.linalg.norm(q-d_,axis=1)-.036,.013)):c=mix(c,'5a0c06',ss(m*.5,m*.1,np.abs(w_+.012))*.75*(ax_>.33));c=mix(c,'ff9a50',ss(m,m*.2,np.abs(w_-.002))*.55*(ax_>.33))
            c=mix(c,'3a0a08',ss(.085,.0,np.linalg.norm(q-e,axis=1))*.85)
        for s_,(a,b,c_) in BR7.items():
            c=mix(c,'5a0c06',ss(.010,.002,np.abs(np.linalg.norm(p-b,axis=1)-.052))*(p[:,0]*s_>.28)*.6)
        c=mix(c,'3a0806',ss(.010,.003,np.abs(p[:,1]-(.312-.9*ax_**2*3)))*(ax_<.10)*(p[:,2]>.20)*.85);c=mix(c,'4a0a06',ss(.020,.0,np.abs(p[:,1]-.300))*(ax_<.30)*.5);rn=runas(p,n)*(1-ss(.62,.85,tp_)*ss(.008,.0,dp));c=mix(c,'5a0a04',ss(.0,.3,rn)*(1-rn)*.6);c=mix(c,'ffc050',rn)
    if RAN and not VLD:
        be=ss(.30,-.25,n[:,1]-.45*ss(.10,.30,p[:,2])*0)*ss(.405,.36,p[:,1])*ss(.235,.17,ax_)*(p[:,2]>-.36);be=np.maximum(be,ss(.010,-.010,p[:,1]-yb_(p)+.012+.012*(r2-.5))*ss(.06,.14,p[:,2])*ss(.205,.16,ax_)*(p[:,1]>.20));lb=ss(.10,.14,ax_)*ss(.20,.10,p[:,1]);be=be*(1-lb)
        c=mix(c,PAL[1],ss(.1,-.7,n[:,1])*.55);c=mix(c,PAL[2],ss(.35,1.,n[:,1])*.62);c=mix(c,PAL[2],ss(.1,.8,g1)*.30);c=mix(c,PAL[1],ss(-.1,-.8,g1)*.30);c=mix(c,PAL[3],be*.95);c=mix(c,'e0b070',be*ss(.1,.8,g1)*.35)
        c=mix(c,PAL[2],ss(.055,.0,np.abs(np.linalg.norm(q-OLHO,axis=1)-.075))*ss(.45,.50,p[:,1])*.5)
        pt=pintas7(p)*(1-be)*(od>.012);c=mix(c,'2c6a10',ss(.0,.4,pt)*(1-pt)*.7);c=mix(c,'1fae86',pt*.92)
        c=mix(c,'ff8a72',ss(.046,.010,np.linalg.norm((q-V([.178,.392,.205]))*V([.8,1.1,.7]),axis=1))*.75);c=mix(c,'24400a',ss(.0085,.0045,np.linalg.norm(q-V([.036,.470,.298]),axis=1)))
        lm=np.abs(p[:,1]-yb_(p));c=mix(c,'2a4a0c',ss(.0085,.0035,lm)*(p[:,2]>.11)*(ax_<.225)*.95);c=mix(c,'6a1c26',ss(.0040,-.002,bocal(p))*(ax_<.05)*(p[:,2]>.12))
        for b,L_ in((BR7[2],.098),(V([.275,.035,-.2]),.135)):c=mix(c,PAL[3],ss(L_*.72,L_*1.0,np.linalg.norm((q-b)*V([1,0,1]),axis=1))*(p[:,1]<.06)*(np.linalg.norm((q-b)*V([1,0,1]),axis=1)<L_*1.45)*.80)
        c=mix(c,PAL[2],ss(-.55,-.85,p[:,2])*.4)
    if GNO:
        ca,bo,ma,br=regioes(p);pe_=1-np.clip(ca+bo+ma,0,1);c=mix(c,PAL[1],ss(.2,-.7,n[:,1])*.50);c=mix(c,PAL[2],ss(.3,.95,n[:,1]*.7+n[:,2]*.5)*.50);c=mix(c,PAL[2],ss(.1,.8,g1)*.07);c=mix(c,PAL[1],ss(-.1,-.8,g1)*.08);sa_=ss(.72,.80,ruido(p,75.,21.))*(p[:,1]>.3);c=mix(c,PAL[2],sa_*.28)
        cb=(p[:,1]>NEC);c=mix(c,PAL[3],concha_(p)*.62);c=mix(c,PAL[3],ss(.8,1.5,1/np.maximum(np.linalg.norm((q-NAR[0])/(V(NAR[1])*1.15),axis=1),.1))*(.45 if not MG else .55)*(p[:,2]>HC[2]))
        if PI:c=mix(c,'f28a92',ss(.052,.008,np.linalg.norm((q-V([.112,.590,.140]))*V([.85,1.15,.6]),axis=1))*.72)
        c=mix(c,PAL[1],ss(.030,.004,od)*(p[:,2]>HC[2])*.55)
        # boca
        m=bocal(p);c=mix(c,'4a1626',ss(.0035,-.001,m)*(p[:,2]>HC[2])*.95);c=mix(c,PAL[1],ss(.012,.003,m)*(m>.002)*.5*cb)
        if PI:c=mix(c,'f07a90',ss(.018,.010,np.hypot(p[:,0]*.7,p[:,1]-.549))*(p[:,2]>.13)*(m<.003)*.9)
        # tecido, couro e lã
        w=lambda cs_,t:pal(cs_,np.clip(t,0,1));n1=ruido(p,24.,3.);n2=ruido(p,95.,7.);do=.5+.5*np.sin(p[:,1]*(150 if PI else 95)+9*ruido(p,9.,2.)+3*np.arctan2(p[:,0],p[:,2]))
        CC=('2e1a10','5a3420','8a5634') if not MG else ('26241a','4a4630','6e6844');cal=w(CC,.12+.45*n1+.35*do*ss(.2,.6,n1)+.15*n2);LB=('4a2414','854a28','b87440');bt=w(LB,.10+.50*n1+.25*n2+.28*ss(.1,.9,n[:,1]));sl=ss(.024,.020,p[:,1]);bt=bt*(1-sl)[:,None]+hx('1c100a')*sl[:,None];ct=ss(.004,.0015,np.abs(p[:,1]-.030))*(p[:,1]>.02);bt=bt*(1-ct*.6)[:,None];mg=w(('a88a62','d8c094','f6e8c8'),.10+.40*n1+.45*do)
        for k_,cc in((ca,cal),(bo,bt),(ma,mg)):c=c*(1-k_)[:,None]+cc*k_[:,None]
    c=mix(c,LIVO[3],ss(.0062 if not GNO else .0045,.0010,od)*.92*(p[:,2]>.02));return np.clip(c,0,1),z0,z0,z0

if NV8:exec(open('fam_n2.py').read())

if NV9:exec(open('fam_p2.py' if GEL else 'fam_o2.py').read())
