# pele de duende: couro em células, poros, rugas e nervuras (roda no meio da textura, no lugar dos fios de pelo)
def worley(p,s,seed):
    r_=np.random.default_rng(seed);a=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1)/2;n=int(a.sum()/s**2);f=r_.choice(len(I),n,p=a/a.sum());u=r_.random((n,2));fl=u.sum(1)>1;u[fl]=1-u[fl]
    c=P[I[f,0]]+(P[I[f,1]]-P[I[f,0]])*u[:,:1]+(P[I[f,2]]-P[I[f,0]])*u[:,1:]
    t=cKDTree(c);d,i=t.query(c,k=6,workers=-1);c=c*.45+c[i].mean(1)*.55;d,i=cKDTree(c).query(p,k=2,workers=-1);return (d[:,1]-d[:,0])/(d[:,1]+d[:,0]+1e-9),r_.random(n)[i[:,0]]
def risca(x,y,L,w):  # distância às linhas (no plano), com ponta que some
    k=np.zeros(len(x))
    for pts in L:
        m=len(pts)-1
        for e,((x0,y0),(x1,y1)) in enumerate(zip(pts[:-1],pts[1:])):
            dx,dy=x1-x0,y1-y0;t=np.clip(((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy),0,1);d=np.hypot(x-x0-t*dx,y-y0-t*dy);g=(e+t)/m;k=np.maximum(k,ss(w,w*.15,d)*(.35+.65*np.sin(np.pi*np.clip(g*.86+.07,0,1))))
    return k
CHAP=('zorbin','zefirin','aerolin','marelis','gorbin','velbin','umbralis','florbin','silvaris')
wc=wcab(pt);hp=Ti(pt);q=hp.copy();q[:,0]=np.abs(q[:,0]);tr=.004*(ruido(pt,60.,5.)-.5);MAR=ESP in('nerebin','marelis')
fr=(not REP)*(hp[:,2]>.40)*(wc>.5)*ss(0,.25,nt[:,2])
CR=[[(0,.777),(.030,.781),(.064,.775)],[(0,.789),(.034,.794),(.076,.786)],[(0,.766),(.022,.768),(.040,.774)],[(.010,.732),(.014,.760)],[(.036,.676),(.066,.666),(.100,.680)],[(.044,.667),(.070,.657),(.098,.669)],[(.028,.686),(.047,.657),(.062,.634)],[(.057,.644),(.068,.628),(.062,.610)],[(.108,.704),(.126,.714)],[(.109,.698),(.128,.697)],[(.107,.691),(.124,.682)],[(0,.713),(.017,.709)],[(0,.703),(.018,.698)],[(0,.693),(.015,.689)],[(0,.601),(.022,.604)],[(.075,.655),(.090,.632),(.088,.612)]]
cre=risca(q[:,0]+tr,q[:,1]+tr,CR,.0031)*fr
nar=ss(.0075,.0035,np.linalg.norm(q-V([.0135,.668,.503]),axis=1))*(wc>.5)*(not REP)
bc=1-wc;ax_=np.abs(pt[:,0]);m3=pt.copy();m3[:,0]=ax_
def junta_(J_,u,r_,k,larg):
    s=(m3-J_)@nz(V(u,float));d=np.linalg.norm(m3-J_,axis=1);return ss(.42,.05,np.abs(np.sin((s+tr*1.4)*k)))*np.exp(-(s/larg)**2)*(d<r_)
A_,B_,C_=V((xo,yo,.01)),V(M_['cot'],float),MAO;Jj=V(M_['joe'],float);Hh=V((.060,yq-.02,0));gm=M_['gb']
cre=np.maximum(cre,bc*np.maximum.reduce([.75*junta_(B_,C_-A_,.075*gm,190,.018),.8*junta_(C_-nz(C_-B_)*.012,C_-B_,.05*gm,260,.012),.7*junta_(Jj,ANK-Hh,.10*M_['gl'],170,.022),.7*junta_(ANK+V([0,.005,.01]),(0,1,-.4),.055,230,.014)]))
dm=nz(MAO-JW[7]);sd=(m3-MAO)@dm;cre=np.maximum(cre,bc*.75*ss(.4,.05,np.abs(np.sin((sd+tr*.5)*290)))*ss(.030*gm,.040*gm,sd)*(np.linalg.norm(m3-MAO,axis=1)<.12))
ym_=(yq+yo)/2;cost=ss(.30,.05,np.abs(np.sin((pt[:,1]+.35*ax_*np.sign(1)+tr)*np.pi/.021)))*ss(yo-.055,yo-.075,pt[:,1])*ss(ym_-.045,ym_-.015,pt[:,1])*ss(.020,.036,ax_)*ss(M_['peito'][0]*1.15,M_['peito'][0]*.7,ax_)*bc*M_.get('cost',.55)
alba=ss(.0055,.0010,ax_+tr*.6)*ss(yq+.01,yq+.05,pt[:,1])*ss(yo-.02,yo-.05,pt[:,1])*bc*.7;umb=ss(.010,.003,np.hypot(ax_,(pt[:,1]-(yq*.70+yo*.30))*.8))*(nt[:,2]>.2)*bc;cre=np.maximum.reduce([cre,cost*.8,alba,umb,nar]) if not REP else cre*.8
if REP:
    vt_=ventre(pt,nt)*bc;eix=np.where(pt[:,2]<CAUV[1,2]+.06,pt[:,2],pt[:,1]) if ESP!='calangui' else pt[:,2];fx=ss(.16,.03,np.abs(np.mod(eix/(.030 if ESP!='albadrag' else .038)+.9*(ax_/.1)**2*(1 if ESP=='calangui' else -1),1)-.5));cre=np.maximum(cre,fx*vt_*.95)
# orelha: nervuras que correm da base para a ponta
L_=(q-OR)@RO[:,1];lx=(q-OR)@RO[:,0];a0,b0_,_c=SP['ORR'];tq=np.clip((L_+.6*b0_)/(1.6*b0_),0,1);wq=(a0*.74)*(1-tq**1.7)+.004;xx=lx/wq;ore_=orelha(hp)*wc;con_=oc*wc
ner=np.zeros(len(pt))
for x0 in(-.72,-.40,-.10,.22,.55):ner=np.maximum(ner,ss(.105,.02,np.abs(xx-x0*(1-.25*tq)-.10*np.sin(tq*7+x0*9)))*ss(1.,.72,tq))
ner=np.maximum(ner,.6*ss(.035,.008,np.abs(ruido(pt,34.,63.)-.5))*ss(.12,.3,tq))
F1,t1=worley(pt,.0125*M_.get('cel',1.),11);F2,t2=worley(pt,.0050,12);g1=ruido(pt,42.,2.);g3=ruido(pt,300.,3.)
C=np.clip(C,0,1);bar=vt_ if REP else np.clip(ss(.25,.8,nt[:,2])*ss(yo-.03,ym_,pt[:,1])*ss(yq-.05,yq,pt[:,1])*ss(.075,.045,ax_)*bc,0,1)
k1=(1-.65*bar)*(1-con_)*(1-.45*fr);e1=1-ss(.02,.26,F1);e2=1-ss(.02,.34,F2)
C=C*(1-(.21 if not MAR and not REP else .26 if MAR else .13)*e1*k1)[:,None]*(1-.16*e2*(1-con_*.5))[:,None]*(1+(.16*(t1-.5)*k1+.10*(t2-.5)))[:,None];C=C+hx(PAL[2])*(.16*ss(.35,.8,F1)*k1)[:,None]*(.6+.4*(g1>.5))[:,None]
C=C*(1+.16*np.clip((g1-.5)*3,-1,1))[:,None]*(1+.08*np.clip((g3-.5)*3,-1,1))[:,None]
bas=hx('b9835a' if not MAR else '2f78b0');C=C*(1-con_)[:,None]+(bas*(1-.34*ss(.45,.0,tq))[:,None]*(.86+.28*g1)[:,None]*(1-.10*e2)[:,None])*con_[:,None];C=C*(1-ner*con_)[:,None]+(hx('7c4433' if not MAR else '6a4ac0')*(ner*con_)[:,None])
ver=ss(.030,.016,worley(pt,.055,31)[0]*0+1)*0
C=C*(1-.44*np.clip(cre,0,1))[:,None];C=C*(1-.75*nar)[:,None]
alt=(.95*(ss(.0,.34,F1)-.7)*k1+.42*(ss(0,.4,F2)-.6)+.30*np.clip((g1-.5)*3,-1,1)+.14*np.clip((g3-.5)*4,-1,1))*(1-.8*con_)-1.7*np.clip(cre,0,1)+1.1*ner*con_
if REP and ESP!='albadrag':alt=alt+1.3*pintas_(pt)*bc*(1-vt_)
alt=alt*(1-bo)*1.7
C=C*(1-(.38*ss(.775,.815,hp[:,1])*(hp[:,2]>.2)*(wc>.5) if ESP in CHAP else 0*wc))[:,None]
C=np.clip(C*(1.20 if not REP else 1.10)*oclusao(pt,nt)[:,None]**.75,0,1)
