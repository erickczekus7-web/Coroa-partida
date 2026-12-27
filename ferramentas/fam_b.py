# cervos e morcegos: pesos, direção do pelo e cores (roda antes da textura)
if CER:
    _px=pesos
    def pesos(p):W=_px(p);W[:,2]+=W[:,3];W[:,3]=0;return W
    def fluxo(p,n):
        wc=wcab(p);hp=Ti(p);z0=0*p[:,0];corpo=np.stack([z0,-.40+z0,-1+z0],1);cab=nz(hp-V([0,.665,.565]));pern=np.stack([z0,-1+z0,-.1+z0],1);pesc=nz(np.stack([z0,-1+z0,-.30+z0],1))
        l=ss(.40,.30,p[:,1]);k=ss(.52,.60,p[:,1])*(1-wc);f=corpo
        for g,w in((pern,l),(pesc,k),(cab,wc)):f=f*(1-w)[:,None]+g*w[:,None]
        e=orelha(hp)*wc;s=np.stack([np.sign(p[:,0])*1.,.35+z0,-.1+z0],1);f=f*(1-e)[:,None]+s*e[:,None];return nz(f-n*(f*n).sum(1,keepdims=True))
    def corz(p,n,cabz):
        ax_=np.abs(p[:,0]);r1=ruido(p,14.);r2=ruido(p,55.,9.);q=p.copy();q[:,0]=ax_;c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*w[:,None];z0=np.zeros(len(p))
        c=mix(c,PAL[1],ss(.35,.62,ruido(p,8.,4.))*.65);c=mix(c,PAL[2],ss(.45,.75,r1)*.6)
        if not cabz:
            fr=ss(.05,.55,n[:,2]-.25*np.maximum(n[:,1],0)+.25*(r1-.5))*ss(.16,.22,p[:,2]);cl=np.maximum(ss(-.30,-.80,n[:,1])*ss(.30,.38,p[:,1]),fr*ss(.36,.44,p[:,1]));cl=np.maximum(cl,ss(PERN+.06,PERN-.05,p[:,1]+.07*(r1-.5)))
            d,i=MT.query(p);do=ss(.44,.50,p[:,1])*ss(.20,.10,p[:,2])*ss(-.1,.25,n[:,1]);w=ss(1.,.62,d/(man[i,3]*(.44 if ESP!='florantia' else .50)))*do
            c=mix(c,PAL[3],cl);c=mix(c,'fbf3cf' if ESP!='florantia' else 'e6ff9a',w*.95);c=mix(c,'4a3a2c',ss(.052,.036,p[:,1])*.92);c=mix(c,'8a7a4a',ss(.075,.055,p[:,1])*ss(.045,.055,p[:,1])*.6);return np.clip(c,0,1),cl,z0,z0
        fa=ss(.30,.72,n[:,2]+.35*(r1-.5)+.4*ss(.72,.62,p[:,1]))*ss(.36,.42,p[:,2]);fa=np.maximum(fa,ss(.685,.640,p[:,1]));fa=fa*(1-ss(.745,.785,p[:,1]+.02*(r2-.5))*(.85 if ESP!='florantia' else .45));c=mix(c,PAL[3],fa)
        sp=ss(.60,.68,ruido(p,42.,3.))*ss(.74,.77,p[:,1])*ss(.36,.42,p[:,2]);c=mix(c,PAL[1],sp*.55)
        od=olhod(p);c=mix(c,'2c1c10',ss(.0050,.0010,np.abs(od-.0006))*.92*(p[:,2]>.39));e=q-V([.046,.690,.470]);u=nz(V([-.3,-.6,.8]));t=np.clip(e@u,0,.014);c=mix(c,'6a5030',ss(.005,.002,np.linalg.norm(e-t[:,None]*u,axis=1))*.5)
        oc=conc(p);c=mix(c,'f6d9b8' if ESP!='florantia' else 'f2a09c',oc*.92);bd=np.abs(p[:,1]-.6215);b=ss(.0030,.0008,bd)*(p[:,2]>.525)*(ax_<.030);c=mix(c,'3a2418',b*.9);return np.clip(c,0,1),fa,0*b,oc
if MOR:
    SEG=[(1,(0,.36,0),(0,.54,0),.10),(2,(0,.62,.02),(0,.72,.02),.075)]+[(b,JW[b]*V([1,1,1]),JW[b+1],.035) for b in(4,6,8,10)]
    SEG+=[(5,JW[5],MAO*V([-1,1,1]),.03),(7,JW[7],MAO,.03),(9,JW[9],V([-.088,.075,-.012]),.03),(11,JW[11],V([.088,.075,-.012]),.03),(9,V([-.090,.034,.0]),V([-.090,.030,.07]),.03),(11,V([.090,.034,.0]),V([.090,.030,.07]),.03)]
    if ESP in MED:
        SEG=TSEG+[(b,JW[b],JW[b+1],.035) for b in(4,6,8,10)]
        for b,sx in((5,-1),(7,1)):SEG+=[(b,JW[b],MAO*V([sx,1,1]),.03),(b,MAO*V([sx,1,1]),MAO*V([sx,1,1])*1.+nz((MAO-JW[7])*V([sx,1,1]))*.07,.03)]
        for b,sx in((9,-1),(11,1)):a_=ANK*V([sx,1,1]);SEG+=[(b,JW[b],a_,.03),(b,a_*V([1,0,1])+V([0,.03,.01]),a_*V([1,0,1])+V([0,.025,.10]),.03)]
    if REP:
        SEG+=CSEG
        if ESP=='calangui':
            SEG=[(1,(0,.24,-.10),(0,.255,.12),.09)]+CSEG+[(2,(0,.31,.17),(0,.37,.22),.08)]
            for b,sx,F0 in((4,-1,FT),(6,1,FT),(8,-1,HT),(10,1,HT)):F1=F0*V([sx,1,1]);SEG+=[(b,JW[b],JW[b+1],.035),(b+1,JW[b+1],F1,.028),(b+1,F1,F1+V([sx*.02,-.03,.05]),.03)]
    def pesos(p):
        W=np.zeros((len(p),NJ))
        for b,a,c,r in SEG:
            a,c=V(a,float),V(c,float);ba=c-a;h=np.clip((p-a)@ba/(ba@ba),0,1);d=np.maximum(np.linalg.norm(p-a-h[:,None]*ba,axis=1)-r*.6,.002);W[:,b]=np.maximum(W[:,b],1/d**3.2)
        W/=W.sum(1,keepdims=True);w_=wcab(p);w_=np.maximum(w_,ss(*(NK if ESP in MED else(.60,.68)),p[:,1])*(np.abs(p[:,0])<.10));h=Ti(p);q=(ss(.619,.603,h[:,1]) if not GOB else ss(.630,.612,h[:,1]) if not REP else ss(.004,-.004,h[:,1]-YB(h[:,2])))*ss(.375,.445,h[:,2])*(ss(.09,.06,np.abs(h[:,0])) if not REP else 1.)*wcab(p);W*=(1-w_)[:,None];W[:,2]+=w_*(1-q);W[:,3]+=w_*q;return W/W.sum(1,keepdims=True)
    def fluxo(p,n):
        wc=wcab(p);hp=Ti(p);z0=0*p[:,0];sx=np.sign(p[:,0]);f=np.stack([sx*.12,-1+z0,-.12+z0],1);cab=hp-V([0,.665,.555]);cab[:,1]-=.03*ss(.68,.6,hp[:,1]);f=f*(1-wc)[:,None]+nz(cab)*wc[:,None];e=orelha(hp)*wc;s=np.stack([sx*.4,1+z0,-.1+z0],1);f=f*(1-e)[:,None]+s*e[:,None];return nz(f-n*(f*n).sum(1,keepdims=True))
    def corz(p,n,cabz):
        ax_=np.abs(p[:,0]);r1=ruido(p,14.);r2=ruido(p,55.,9.);q=p.copy();q[:,0]=ax_;c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*w[:,None];z0=np.zeros(len(p));c=mix(c,PAL[1],ss(.40,.70,r1)*.6);c=mix(c,PAL[2],ss(.5,.75,ruido(p,9.,4.))*.55)
        if not cabz:
            cl=ss(.35,.8,n[:,2])*ss(.33,.40,p[:,1])*ss(.085,.05,ax_)*.55*(ESP=='vespero');c=mix(c,PAL[3],cl);c=mix(c,PAL[1],ss(.13,.05,p[:,1])*.7);return np.clip(c,0,1),cl,z0,z0
        li=.662+.16*np.maximum(ax_-.030,0);cl=ss(.008,-.012,p[:,1]-li+.012*(r1-.5)+.006*(r2-.5))*ss(.33,.41,p[:,2]+.03*(r1-.5));cl=np.maximum(cl,ss(.016,.004,np.linalg.norm((q-V([.048,.742,.445]))*V([.6,1.6,.6]),axis=1))*.45);c=mix(c,PAL[3],cl*.95)
        od=olhod(p);c=mix(c,'120a24',ss(.0056,.0012,np.abs(od-.0006))*.95*(p[:,2]>.40))
        oc=conc(p);L_=(q-OR)@RO[:,1];lx=(q-OR)@RO[:,0];c=mix(c,'c06aa8' if ESP=='vespero' else 'a04c90',oc*.95);c=mix(c,'74306e',oc*ss(.55,.95,np.abs(np.sin((L_+2.2*lx*lx/.066)*170)))*.75);oe=orelha(p)*(1-oc);c=mix(c,PAL[1],oe*.6)
        bd=elip(p,(0,.6205,.490),(.040,.0080,.048));b=ss(.004,.0,bd)*(p[:,2]>.44);c=mix(c,'2a0d1c',ss(.0055,.001,bd)*(p[:,2]>.44)*.85);c=mix(c,'8c2f4a',b);return np.clip(c,0,1),cl,b,oc

if GOB:
    def corz(p,n,cabz):
        ax_=np.abs(p[:,0]);r1=ruido(p,14.);r2=ruido(p,55.,9.);r3=ruido(p,130.,4.);q=p.copy();q[:,0]=ax_;c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*w[:,None];z0=np.zeros(len(p));mar=ESP in('nerebin','marelis')
        c=mix(c,PAL[1],ss(.35,.80,r1)*.42);c=mix(c,PAL[2],ss(.45,.80,ruido(p,9.,4.))*.45);c=mix(c,PAL[2],ss(.68,.74,r3)*.28);c=mix(c,PAL[1],ss(-.1,-.9,n[:,1])*.35)
        RUN='ddd4ff' if not mar else '9af4f4';k=ruido(p,26. if not cabz else 21.,31.);li_=ss(.030,.012,np.abs(k-.5))
        if not cabz:
            bar=ss(.25,.8,n[:,2])*ss(yo-.03,ym,p[:,1])*ss(yq-.05,yq,p[:,1])*ss(.075,.045,ax_);c=mix(c,PAL[3],bar*.75);br=np.maximum(ss(xo+.005,xo+.03,ax_)*(p[:,1]>yq-.08),ss(yq-.06,yq-.12,p[:,1])*ss(.07,.10,p[:,1])*.8)
            c=mix(c,'9c8ee0' if not mar else '4ac0d0',br*ss(.60,.64,ruido(p,12.,55.)+.10*(r2-.5))*.80);c=mix(c,RUN,li_*br*ss(.38,.50,ruido(p,10.,77.))*.95);c=mix(c,PAL[1],ss(.05,.01,p[:,1])*.5);return np.clip(c,0,1),bar,z0,z0
        c=mix(c,PAL[3],ss(.012,.0,np.linalg.norm((q-V([0,.655,.555]))*V([1,.8,.6]),axis=1)-.012)*.55);c=mix(c,'a8603c' if not mar else '2f7f98',ss(.012,.0,np.linalg.norm(q-V([0,.652,.560]),axis=1)-.006)*.35)
        c=mix(c,RUN,li_*np.maximum(ss(.055,.075,ax_)*ss(.70,.68,p[:,1])*ss(.625,.64,p[:,1]),ss(.77,.80,p[:,1])*mar)*(p[:,2]>.33)*.85)
        c=mix(c,'9c8ee0' if not mar else '4ac0d0',ss(.54,.58,ruido(p,16.,55.)+.10*(r2-.5))*ss(.060,.080,ax_)*ss(.705,.685,p[:,1])*ss(.615,.635,p[:,1])*(p[:,2]>.33)*.85)
        od=olhod(p);c=mix(c,'2a2414' if not mar else '0c2a3a',ss(.016,.001,od)*.55*(p[:,2]>.40));c=mix(c,'120c10',ss(.0045,.0010,np.abs(od-.0004))*.95*(p[:,2]>.40))
        for x0,y0,z0_,dx,dy in((.0,.742,.474,.0,1.),(.013,.744,.472,.25,1.),(.040,.765,.455,1.,.25),(.036,.777,.450,1.,.18)):e=q-V([x0,y0,z0_]);u=nz(V([dx,dy,-.3]));t=np.clip(e@u,-.012,.012);e=e-n*np.clip((e*n).sum(1),-.03,.03)[:,None];c=mix(c,PAL[1],ss(.0040,.0012,np.linalg.norm(e-t[:,None]*u,axis=1))*.7)
        oc=conc(p);L_=(q-OR)@RO[:,1];lx=(q-OR)@RO[:,0];c=mix(c,'c08a52' if not mar else '2a6fb0',oc*.92)
        yb=.6265+(3.025 if ESP in ADU else 5.8)*p[:,0]**2;b=ss(.0075,.0035,np.abs(p[:,1]-yb))*(ax_<.056)*(p[:,2]>.44);c=mix(c,PAL[1],ss(.016,.006,np.abs(p[:,1]-yb))*(ax_<.062)*(p[:,2]>.44)*.6);c=mix(c,'3a1016',b*.95);return np.clip(c,0,1),0*b,b,oc

if REP:
    def pintas_(p):
        global PTR
        if 'PTR' not in globals():
            r_=np.random.default_rng(5);a=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);c=P[I[r_.choice(len(I),5000,p=a/a.sum()),0]];n=norm(c);s=.054 if ESP!='albadrag' else .07;L=[]
            for q,m in zip(c,n):
                if m[1]>-.25 and abs(q[0])>.012 and all(np.linalg.norm(q-z)>s for z in L):L.append(q)
            PTR=(cKDTree(V(L)),r_.uniform(.0085,.0165,len(L))*(1.35 if ESP=='calangui' else 1.12))
        d,i=PTR[0].query(p,workers=-1);return ss(1.08,.86,d/PTR[1][i]*(1+.25*(ruido(p,60.)-.5)))
    def ventre(p,n):
        ax_=np.abs(p[:,0]);tl=ss(CAUV[1,2]+.04,CAUV[1,2]-.10,p[:,2])
        if ESP=='calangui':return ss(.15,.60,-n[:,1]+.55*n[:,2]*(p[:,2]>.12))*ss(.125,.085,ax_)*(p[:,1]>.07)
        f=ss(.30,.62,n[:,2])*ss(.095 if ESP=='calanguix' else .125,.070 if ESP=='calanguix' else .095,ax_)*(p[:,1]>yq-.09)*(p[:,2]>-.02);return np.maximum(f,ss(.25,.6,-n[:,1])*tl*ss(.08,.05,ax_)*(p[:,2]<-.10))
    def corz(p,n,cabz):
        ax_=np.abs(p[:,0]);r1=ruido(p,14.);r2=ruido(p,55.,9.);c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*w[:,None];z0=np.zeros(len(p));c=mix(c,PAL[1],ss(.40,.75,r1)*.40+.38*ss(.1,-.8,n[:,1]));c=mix(c,PAL[2],ss(.5,.8,ruido(p,9.,4.))*.55)
        if not cabz:
            v=ventre(p,n);c=mix(c,PAL[3],v)
            if ESP!='albadrag':pt_=pintas_(p)*(1-v)*ss(.0 if ESP=='calangui' else -.35,.25,n[:,1]+(.5 if ESP=='calanguix' else 0))*(p[:,1]>.12);c=mix(c,'e8a63a',pt_*.95)
            else:c=mix(c,'f0b050',ss(.55,.85,ruido(p,11.,8.))*.35+.45*ss(.14,.05,p[:,1]))
            c=mix(c,PAL[1],ss(.09,.03,p[:,1])*.35*(ESP!='albadrag'));return np.clip(c,0,1),v,z0,z0
        yb=YB(p[:,2]);c=mix(c,PAL[3],ss(.012,-.006,p[:,1]-yb+.010*(r1-.5))*.92);od=olhod(p);q=p.copy();q[:,0]=ax_
        c=mix(c,'2a1a16',ss(.0060,.0010,od)*.9*(p[:,2]>.34));c=mix(c,PAL[1],ss(.022,.006,od)*.5)
        if ESP=='calangui':c=mix(c,'f49a80',ss(.034,.006,np.linalg.norm(q-V([.120,.672,.440]),axis=1))*.55);na=V([.030,.694,.500])
        elif ESP=='calanguix':na=V([.021,.688,.602]);c=mix(c,'e8a63a',ss(.64,.70,ruido(p,30.,3.))*(p[:,1]>.70)*.7)
        else:na=V([.026,.680,.616]);c=mix(c,'f0b050',ss(.55,.85,ruido(p,16.,8.))*.35*(p[:,1]>.68))
        c=mix(c,'2a1a1a',ss(.0085,.0045,np.linalg.norm((q-na)*V([1,1.3,.8]),axis=1))*.9);b=ss(.0065,.0035,np.abs(p[:,1]-yb))*(p[:,2]>.375);c=mix(c,'3a1a18',b*.92);return np.clip(c,0,1),0*b,b,z0

exec(open('fam_l2.py').read())
if NV7:exec(open('fam_m2.py').read())
