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
    def pesos(p):
        W=np.zeros((len(p),NJ))
        for b,a,c,r in SEG:
            a,c=V(a,float),V(c,float);ba=c-a;h=np.clip((p-a)@ba/(ba@ba),0,1);d=np.maximum(np.linalg.norm(p-a-h[:,None]*ba,axis=1)-r*.6,.002);W[:,b]=np.maximum(W[:,b],1/d**3.2)
        W/=W.sum(1,keepdims=True);w_=wcab(p);w_=np.maximum(w_,ss(.60,.68,p[:,1]));h=Ti(p);q=ss(.619,.603,h[:,1])*ss(.375,.445,h[:,2])*ss(.09,.06,np.abs(h[:,0]))*wcab(p);W*=(1-w_)[:,None];W[:,2]+=w_*(1-q);W[:,3]+=w_*q;return W/W.sum(1,keepdims=True)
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
