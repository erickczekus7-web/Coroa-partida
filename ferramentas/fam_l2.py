# pesos, cores e texturas dos corpos livres (roda no fim de fam_b.py)
if LIV:
    def pesos(p):
        W=np.zeros((len(p),NJ))
        for b,a,c,r in SEGL:
            a,c=V(a,float),V(c,float);ba=c-a;h=np.clip((p-a)@ba/max(ba@ba,1e-9),0,1);d=np.maximum(np.linalg.norm(p-a-h[:,None]*ba,axis=1)-r*.6,.002);W[:,b]=np.maximum(W[:,b],1/d**3.2)
        W/=W.sum(1,keepdims=True)
        if ESPI:k=np.clip(cab_(p),0,1)*(1-ss(.0,.05,np.abs(p[:,0])-OMB[0]+.0));W*=(1-k)[:,None];W[:,2]+=k;k=ss(.03,-.005,np.minimum(rolos(p,CHAO,.016),poca(p))-cauda_(p));W*=(1-k)[:,None];W[:,1]+=k;k=ss(.02,-.01,rolos(p,TOPO,.022))*ss(.44,.50,p[:,1]);W*=(1-k)[:,None];W[:,2]+=k
        if TUB:q=ss(.004,-.006,p[:,1]-BY-BC*p[:,0]**2*.7)*ss(.10,.21,p[:,2])*ss(.19,.14,np.abs(p[:,0]));W[:,3]+=W[:,2]*q;W[:,2]*=1-q
        if CAR:k=ss(.030,.0,elip(p,(0,.325,-.03),(.345,.20,.265)))*(1-ss(.24,.28,np.abs(p[:,0]))*ss(.262,.235,p[:,1]));k=np.maximum(k,(p[:,1]>.42)*(np.abs(p[:,0])<.18));W*=(1-k)[:,None];W[:,2]+=k
        if CAR:
            q=p.copy();q[:,0]=np.abs(q[:,0]);k=ss(.030,.004,pinca(q))*ss(.27,.31,q[:,1])*ss(.20,.225,q[:,0]);W*=(1-k)[:,None];W[p[:,0]<0,5]+=k[p[:,0]<0];W[p[:,0]>=0,7]+=k[p[:,0]>=0]
        return W/W.sum(1,keepdims=True)
    def fluxo(p,n):
        z0=0*p[:,0];f=np.stack([np.sign(p[:,0])*.15,-1+z0,-.35+z0],1) if ESPI else np.stack([z0,-.1+z0,-1+z0],1)
        if ESPI:t=ss(.42,.30,p[:,1]);f=f*(1-t)[:,None]+V([0,-.45,-1.])*t[:,None];u=ss(CB_C[1]+.12,CB_C[1]+.20,p[:,1]);f=f*(1-u)[:,None]+V([0,.9,-.6])*u[:,None];b=ss(OMB[0],COT[0],np.abs(p[:,0]));f=f*(1-b)[:,None]+np.stack([np.sign(p[:,0]),z0,.4+z0],1)*b[:,None]
        if ESPI:
            for S_,k_ in((TOPO,.022),(CHAO,.016)):d_,u_,t_,_=rolou(p,S_,k_);w_=ss(.035,.004,d_)[:,None];f=f*(1-w_)+t_*w_
            w_=(ss(.02,.0,poca(p))*ss(.03,.05,rolos(p,CHAO,.016)))[:,None];f=f*(1-w_)+np.stack([p[:,2]+.35*p[:,0],z0,-p[:,0]+.35*p[:,2]],1)*4*w_
            f=f+.25*np.stack([ruido(p,9.,3.)-.5,ruido(p,9.,13.)-.5,ruido(p,9.,23.)-.5],1)*2
        return nz(f-n*(f*n).sum(1,keepdims=True))
    def dlin(x,y,L):  # menor distância às curvas
        k=np.full(len(x),9.)
        for pts in L:
            pts=V(pts,float)
            for (x0,y0),(x1,y1) in zip(pts[:-1],pts[1:]):dx,dy=x1-x0,y1-y0;t=np.clip(((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy+1e-12),0,1);k=np.minimum(k,np.hypot(x-x0-t*dx,y-y0-t*dy))
        return k
    def espi_(cx,cy,r,n=1.6,a0=0.,s=1,m=22):t=np.linspace(0,1,m);return [(cx+s*r*(1-.86*u)*np.cos(a0+u*n*6.283),cy+r*(1-.86*u)*np.sin(a0+u*n*6.283)) for u in t]
    def onda_(pts):t=np.linspace(0,1,len(pts));c=_CS(t,V(pts,float));return [tuple(q) for q in c(np.linspace(0,1,len(pts)*6))]
    def curvas_al():
        D=[[(0,.800),(.040,.745),(0,.690),(-.0,.690)],[(0,.770),(.019,.745),(0,.718)],[(0,.832),(0,.800)],[(0,.690),(0,.668)],[(.040,.745),(.070,.764),(.085,.742),(.066,.730),(.055,.748)],[(.024,.778),(.048,.792),(.062,.784)]]
        R_=D+[espi_(.222,.505,.046,1.5,1.2),onda_([(.236,.548),(.258,.600),(.246,.650),(.220,.680)]),onda_([(.180,.470),(.160,.440),(.170,.412),(.195,.405)]),espi_(.105,.400,.028,1.3,2.),onda_([(.262,.490),(.268,.450),(.245,.415)]),onda_([(.130,.425),(.150,.455),(.140,.485)])];return [[(x*1.12,.598+(y-.615)*1.10) for x,y in L_] for L_ in R_]
    def runas(p,n):
        ax_=np.abs(p[:,0]);z0=np.zeros(len(p))
        if ESP=='almalux':
            w=.0052;return ss(w,w*.45,dlin(ax_,p[:,1],curvas_al()))*(n[:,2]>.05)*(p[:,1]>.36)*(p[:,1]<.92)*(ax_<.31)
        if 0:
            fr=(n[:,2]>.05)*(p[:,1]>.36)*(p[:,1]<.86)*(ax_<.345)*(p[:,1]>.33);D=[[(0,.835),(.034,.785),(0,.725),(0,.725)],[(0,.808),(.017,.783),(0,.755)],[(0,.862),(0,.835)],[(0,.725),(0,.700)],[(.034,.785),(.062,.800),(.075,.783),(.060,.772),(.050,.785)],[(.020,.812),(.040,.825),(.052,.818)],[(.022,.752),(.040,.745),(.050,.755)]]
            D+=[espi_(.215,.520,.046,1.5,1.2),onda_([(.245,.560),(.262,.610),(.250,.660),(.225,.690)]),onda_([(.180,.485),(.160,.455),(.170,.425),(.195,.418)]),espi_(.105,.415,.028,1.3,2.),onda_([(.255,.500),(.262,.460),(.240,.425)]),onda_([(.130,.440),(.150,.470),(.140,.500)])];w=.0044;return ss(w,w*.45,dlin(ax_,p[:,1],D))*fr
        if TUB:
            y1=yc-.02;az=np.arctan2(ax_,np.maximum(p[:,1]-y1,-.3)+1e-6)*(.165 if not BG else .145);zz=p[:,2]+(.0 if not BG else 0);s=1. if not BG else 1.35;Q=lambda L:[(a*s-(.0 if not BG else .02),b) for a,b in L]
            D=[Q(q) for q in([(.10,.030),(.05,.045),(.06,.075),(.02,.085),(.015,.055),(-.03,.045)],[(.02,.085),(-.02,.105),(-.05,.085),(-.09,.095),(-.10,.060),(-.06,.055)],[(-.10,.060),(-.15,.050),(-.19,.065),(-.24,.045)],[(-.09,.095),(-.12,.125),(-.17,.115),(-.18,.090)],[(.09,.075),(.06,.110),(.02,.125)],[(-.05,.030),(-.12,.028),(-.20,.022)],[(.16,.020),(.12,.030),(.10,.030)])]+[Q(espi_(-.055,.135,.020,1.2,0.)),Q(espi_(.035,.105,.016,1.2,2.))]
            w=.0050 if not BG else .0058;k=ss(w,w*.4,dlin(zz,az,D))*(p[:,1]>y1-.02)*(ax_<(.205 if not BG else .175))*(p[:,1]<yc+(.18 if not BG else .155))
            if BG:
                f=(ax_>.16)*(n[:,1]>.0)*(p[:,2]<.12);k=np.maximum(k,ss(w,w*.4,dlin(ax_,p[:,2],[[(.20,.06),(.27,.04),(.26,-.01),(.33,-.02),(.32,-.06),(.38,-.07)],[(.22,.0),(.21,-.05),(.28,-.07),(.27,-.11),(.34,-.12)],[(.38,-.07),(.42,-.11),(.46,-.135)]]))*f);g=(p[:,1]>.62)*(p[:,2]>-.35);k=np.maximum(k,ss(w,w*.4,dlin(p[:,2],p[:,1],[[(.02,.64),(-.04,.70),(-.01,.75),(-.08,.80),(-.09,.86),(-.15,.91),(-.18,.95)],[(-.06,.64),(-.10,.70),(-.14,.74),(-.13,.80),(-.17,.85)],[(.06,.65),(.03,.70),(.02,.73)]]))*g)
            return k
        if CAR:
            az=np.arctan2(ax_,p[:,1]-.22)*.29;zz=p[:,2];D=[onda_([(.12,.028),(.15,.060),(.115,.095),(.07,.085),(.055,.050)]),onda_([(.07,.085),(.02,.120),(-.04,.110),(-.06,.075),(-.02,.050)]),espi_(-.085,.155,.040,1.5,.6),espi_(.050,.185,.034,1.4,2.2),onda_([(-.06,.075),(-.12,.065),(-.17,.085)]),onda_([(-.13,.165),(-.18,.185),(-.17,.225)]),onda_([(.0,.020),(-.06,.022),(-.12,.020)]),onda_([(-.02,.215),(-.06,.235),(-.11,.225)])]
            k=ss(.0066,.0028,dlin(zz,az,D))*(p[:,1]>.325)*(ax_<.345)*(n[:,2]<.86);f=(ax_>.30)*(p[:,1]>.29)*(p[:,2]>.23)*(n[:,2]>.05);E_=lambda L_:[tuple(TP((x,y,.3))[:2]) for x,y in L_];return np.maximum(k,ss(.0066,.0028,dlin(ax_,p[:,1],[E_(espi_(.434,.495,.050,1.6,1.)),E_(onda_([(.488,.545),(.525,.600),(.540,.660),(.530,.710)])),E_(onda_([(.385,.440),(.415,.415),(.460,.420)])),E_(onda_([(.355,.560),(.340,.610),(.338,.660)]))]))*f)
        return z0
    def corz(p,n,cabz):
        ax_=np.abs(p[:,0]);z0=np.zeros(len(p));r1=ruido(p,11.);r2=ruido(p,40.,9.);c=np.tile(hx(PAL[0]),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*np.clip(w,0,1)[:,None]
        if cabz:return c,z0,z0,z0
        q=p.copy();q[:,0]=ax_;od=olhod(p);pe=(p[:,2]>.02)
        c=mix(c,PAL[1],ss(.40,.72,r1)*.45);c=mix(c,PAL[2],ss(.5,.8,ruido(p,8.,4.))*.6)
        if ESPI:
            du,uu,tt,_=rolou(p,TOPO,.022);dc,uc,_t,_=rolou(p,CHAO,.016);wt=ss(.030,.0,du)*(p[:,1]>CB_C[1]+.02);wc_=np.maximum(ss(.03,.0,dc),ss(.36,.22,p[:,1]));f_=fluxo(p,n);g1=fios(p,f_,.022,.150,14);g2=fios(p,f_,.0095,.085,14);sg=lambda g:np.clip((g-g.mean())/(g.std()*2.2+1e-6),-1,1);g1,g2=sg(g1),sg(g2)
            c=mix(c,PAL[1],.45+0*r1);c=mix(c,PAL[3],ss(.45,-.75,n[:,1])*.80);c=mix(c,PAL[3],ss(.0,.8,g1)*(.34+.42*wt+.44*wc_));c=mix(c,PAL[3],ss(.2,.95,g2)*(.10+.30*wt+.28*wc_));c=mix(c,PAL[2],ss(-.1,-.8,g1)*.65);c=mix(c,PAL[2],ss(.35,.95,n[:,1]*.75+n[:,2]*.55)*.55*(1-.5*wt))
            if AL:c=mix(c,'8b62e6',wt*ss(.30,1.,uu)*.85*(1-.55*ss(-.1,-.8,g1)));c=mix(c,'5a34b8',wt*ss(.62,1.,uu)*ss(-.1,.8,g1)*.8);c=mix(c,'7a54d0',wc_*ss(.0,.8,g1)*ss(.25,-.5,n[:,1])*.7)
            else:c=mix(c,'b89ae8',wt*ss(.45,1.,uu)*.55);c=mix(c,'9a78d8',wc_*ss(.1,.9,g1)*ss(.3,-.5,n[:,1])*.55)
            ck=V([.142,.588,.205] if not AL else [.205,.575,.250]);c=mix(c,'ff8a9c',ss(.052,.006,np.linalg.norm((q-ck)*V([.85,1.25,.6]),axis=1))*.80*(p[:,2]>.08))
            if not AL:c=mix(c,'5a1c34',ss(.0035,-.001,bocal(p))*.95*(p[:,2]>.15));c=mix(c,'f27a90',ss(.014,.007,np.hypot(p[:,0]*.8,p[:,1]-.569))*(p[:,2]>.18)*.9)
            else:
                bw=.560-.015*np.abs(np.sin(np.clip(ax_/.048,0,1)*np.pi));c=mix(c,'5a3a80',ss(.0056,.0022,np.abs(p[:,1]-bw))*(ax_<.048)*(p[:,2]>.15));rn1=runas(p,n);c=mix(c,'ffe9a0',ss(.018,.0,dlin(ax_,p[:,1],curvas_al()))*(n[:,2]>.05)*(p[:,1]>.36)*(p[:,1]<.86)*(ax_<.345)*.45);c=mix(c,'e2a83c',rn1*.95)
        if TUB:
            be=ss(.012,-.016,p[:,1]-(yc-.030)-(.0 if not BG else .015)*ss(.05,.30,p[:,2])+.014*(r1-.5)+.05*ss(-.10,-.40,p[:,2]))*(ss(.45,.0,n[:,1]) if not BG else ss(.25,-.25,n[:,1])*.8)*(ss(.24,.19,ax_) if not BG else 1);c=mix(c,PAL[3],be)
            for k_ in range(5):zg=(.120 if not BG else .150)-.021*k_;c=mix(c,'0c4660',ss(.0042,.0014,np.abs(p[:,2]-zg-.35*(p[:,1]-yc)))*ss(.052,.036,np.abs(p[:,1]-yc+.012))*(ax_>.07)*(np.abs(n[:,0])>.35)*.85)
            m=bocat(p);c=mix(c,'4a1420',ss(.0040,-.001,m));c=mix(c,'0c4660',ss(.012,.003,m)*.5*(m>.002));na=V([.050,.462,.318] if not BG else [.060,.515,.475]);c=mix(c,'0a3040',ss(.0085,.0045,np.linalg.norm(q-na,axis=1))*.9)
            f_=fluxo(p,n);g1=fios(p,f_,.020,.140,14);g2=fios(p,f_,.0085,.075,14);sg=lambda g:np.clip((g-g.mean())/(g.std()*2.2+1e-6),-1,1);g1,g2=sg(g1),sg(g2);ab_=(1-be)*(m>.004)
            c=mix(c,PAL[1],ss(.2,.9,n[:,1])*ab_*.40);c=mix(c,PAL[2],ss(.1,.8,g1)*ab_*(.45 if not BG else .50)*(1-.6*ss(.12,.26,p[:,2])));c=mix(c,PAL[1],ss(-.1,-.8,g1)*ab_*(.40 if not BG else .62)*(1-.6*ss(.12,.26,p[:,2])));c=mix(c,'c8fbf4',ss(.35,1.,g2)*ab_*(.22 if not BG else .45))
            if not BG:c=mix(c,'8ed4d8',be*ss(.0,.9,g1)*.30);c=mix(c,PAL[2],ss(.28,.38,ax_)*.55*(p[:,1]<.32)+ss(.72,.81,p[:,1])*.45)
            else:  # água por dentro: veias claras, pontos de luz e pontas acesas
                ve=1-ss(.0,.10,np.abs(ruido(p,15.,2.)+.35*ruido(p,38.,6.)-.67));c=mix(c,'8af6f4',ve*.36*ab_);lz=ss(.70,.92,ruido(p,13.,31.));c=mix(c,'2fd6ff',lz*.75);c=mix(c,'eaffff',ss(.90,.99,ruido(p,13.,31.))*.8);pt_=np.clip(ss(.30,.50,ax_)*(p[:,2]<.2)+ss(.80,1.,p[:,1])+ss(-.78,-.87,p[:,2]),0,1);c=mix(c,'a8fbf6',pt_*.65)
            rn2=runas(p,n);c=mix(c,'0e4a70',(.0 if not BG else .45)*ss(.0,.25,rn2)*(1-rn2));c=mix(c,'f8cc54',rn2*(.95 if not BG else 1.))
        if CAR:
            casca=ss(.012,.0,np.abs(elip(p,KC,KR)))*(p[:,1]>.27);aba=ss(.050,.012,np.abs(p[:,1]-.262))*ss(.86,.96,np.hypot(p[:,0]/.378,(p[:,2]+.055)/.292))
            c=mix(c,PAL[2],ss(.25,.95,n[:,1])*.62);c=mix(c,PAL[1],ss(.1,-.8,n[:,1])*.75);c=mix(c,PAL[1],ss(.55,.85,ruido(p,6.,5.))*.45);c=mix(c,'ff9a52',ss(.62,.90,ruido(p,16.,8.))*ss(.1,.8,n[:,1])*.45);c=mix(c,'ffb070',aba*ss(.0,.6,n[:,1])*.50);c=mix(c,'7a140a',ss(.012,.0,np.abs(p[:,1]-.232))*(ax_<.31)*.45)
            be=ss(.245,.215,p[:,1])*(ax_<.23)*ss(.15,-.25,n[:,1]);c=mix(c,PAL[3],be*.92);c=mix(c,'ff9c5c',ss(.075,.010,np.linalg.norm((q-V([.100,.275,.262]))*V([.8,1.1,.6]),axis=1))*.60)
            for a,l in((V([.110,.480,.100]),.03),):pass
            pi_=ss(.03,.0,pinca(q))*(ax_>.33);qo=(q-PC1)/PS+PC0;tip=np.maximum(ss(.075,.010,np.linalg.norm(qo-V([.505,.812,.330]),axis=1)-.020),ss(.070,.010,np.linalg.norm(qo-V([.396,.792,.326]),axis=1)-.018))*pi_;fen=ss(.020,.006,np.maximum(np.abs(qo[:,0]-.442-.03*ss(.62,.75,qo[:,1]))-.052,.66-qo[:,1]))*pi_*ss(.02,.0,np.abs(qo[:,2]-.318)-.035);c=mix(c,'ffe0a4',np.maximum(tip,fen*.55))
            for a,b,d_,e in PER:c=mix(c,'8a1a0a',ss(.10,.0,np.linalg.norm(q-e,axis=1)-.01)*.60);c=mix(c,'ffb06a',(ss(.018,.004,np.abs(np.linalg.norm(q-b,axis=1)-.046))+ss(.016,.004,np.abs(np.linalg.norm(q-d_,axis=1)-.034)))*.65*(p[:,1]<.345)*(ax_>.31))
            c=mix(c,'5a120c',ss(.0040,-.001,bocal(p))*.95*(p[:,2]>.12));c=mix(c,'f0808a',ss(.026,.014,np.hypot(p[:,0]*.62,p[:,1]-.252))*(p[:,2]>.15)*(bocal(p)<.003)*.9);c=mix(c,'f8c04e',runas(p,n)*.95)
        c=mix(c,LIVO[3],ss(.0062,.0010,od)*.92*pe*(p[:,1]>.35));return np.clip(c,0,1),z0,z0,z0
