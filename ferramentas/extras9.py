# peças dos golens (cobre, engrenagens, sino, arco) e do musgo (tufos, folhas, asas de bolha); roda no fim de extras7.py
CBE=('1e0b05','6e3416','c98448');CBD=('140705','3e1b0c','84491f');OURO=('7a3c08','dc8c1c','ffe08a')
def glo(c,r_,W,esc=(1,1,1)):FG.add(*esf(c,V(esc)*r_,lambda X,q:pal(('ff8410','ffb02c','ffe68a'),.35+.65*q[:,2]),W,10,15))
if GOL:
    _omadd=OM.add
    def _gasto(X,N_,C_,*r):  # metal velho: manchas escuras, zinabre nas frestas, riscos e batidas claras
        X=V(X,float);N_=V(N_,float);C_=V(C_,float);C0=C_;N0=N_;a,b,c=ruido(X,42.,3.),ruido(X,120.,8.),ruido(X*V([1,.25,1]),210.,5.);C_=C_*(1-.52*ss(.46,.70,a))[:,None]*(.80+.42*b)[:,None]
        C_=C_+(hx('4f8a72')-C_)*(ss(.56,.72,ruido(X,30.,14.))*ss(.35,.6,b)*(.50 if not SAN else .22))[:,None];C_=C_+(hx('f0c08a')-C_)*(ss(.66,.78,c)*.55)[:,None];C_=C_*(1-.55*ss(.70,.82,ruido(X,85.,21.)))[:,None]
        N_=nz(N_+.55*np.stack([ruido(X,70.,k)-.5 for k in(1.,5.,9.)],1))
        if SAN:C_=C0*.68+C_*.32;N_=nz(N0*.65+N_*.35)
        return _omadd(X,N_,np.clip(C_,0,1),*r)
    OM.add=_gasto
    def sup(o,d):  # superfície vista de fora na direção d
        o,d=V(o,float),nz(V(d,float));t=np.linspace(.6,0,1201);s=sdf((o+t[:,None]*d).astype('f4'));k=np.nonzero(s<0)[0];return o+d*t[k[0]] if len(k) else o
    def disco(c,nn,r,W):  # disco de cobre com aro e rebite
        c=V(c,float);nn=nz(V(nn,float));a=nz(np.cross([.05,1,.05],nn));b=np.cross(nn,a);U=[0,.20,.26,.30,.52,.56,.62,.80,.86,1.,1.,.9];H=[.42,.36,.20,.10,.10,.24,.26,.26,.12,.08,-.30,-.4]
        def f(u,v):g=v*2*np.pi;x=u*11;R_=np.interp(x,range(12),U)*r;h=np.interp(x,range(12),H)*r;X=c+nn*h[:,None]+(a*np.cos(g)[:,None]+b*np.sin(g)[:,None])*R_[:,None];return X,np.clip(pal(CBE,.10+.55*ruido(X,55.)+1.1*np.maximum(h/r,0)+.1*ruido(X,190.)),0,1)
        OM.add(*grade(f,38 if DET>.9 else 26 if DET>.5 else 13,49 if DET>.9 else 25 if DET>.5 else 15,W))
    def reb(o,d,r,W):q=sup(o,d);bola(q,r,W,CBE,OM);toro(q,d,r*1.25,r*.32,W,CBD)
    def roda(c,nn,r,W,d1=15):  # engrenagem de camadas com luz no meio
        c=V(c,float);nn=nz(V(nn,float));disco(c-nn*r*.12,nn,r*1.02,W);toro(c+nn*r*.10,nn,r*1.02,r*.10,W,CBD);engr(c+nn*r*.10,nn,r*.90,W,CBE,d1);toro(c+nn*r*.24,nn,r*.60,r*.075,W,CBE);engr(c+nn*r*.26,nn,r*.52,W,CBD,9);toro(c+nn*r*.40,nn,r*.27,r*.06,W,CBE);glo(c+nn*r*.40,r*.21,Wn(W) if 0 else W,(1,1,.6))
        a=nz(np.cross([.05,1,.05],nn));b=np.cross(nn,a)
        for k in range(8):g=k*.785;bola(c+(a*np.cos(g)+b*np.sin(g))*r*.76+nn*r*.26,r*.050,W,CBE,OM)
if PED:
    q=sup((-.015,.335,0),(-.02,.02,1));roda(q-V([0,0,.024]),(-.06,.05,1),.112,1,20);q=sup((.105,.405,0),(.50,.12,1));engr(q,(.45,.15,1),.036,1,CBE,9);bola(q+V([.004,0,.010]),.012,1,CBE,OM)
    for s in(-1,1):
        w=5 if s<0 else 7;l=9 if s<0 else 11;toro((s*.262,.492,-.004),(s,-.22,0),.088,.019,w-1,CBE);toro((s*.285,.486,-.004),(s,-.22,0),.094,.010,w-1,CBD);toro((s*.240,.497,-.004),(s,-.22,0),.080,.012,1,CBD)
        disco(sup((s*.318,.480,0),(s,.12,.45)),(s,.12,.45),.046,w-1);toro((s*.365,.402,.012),(s*.55,-1,.2),.074,.016,w,CBE);disco(sup((s*.408,.335,.035),(s,-.05,.30)),(s,-.05,.30),.044,w)
        disco(sup((s*.165,.165,.015),(s*.35,.1,1)),(s*.35,.1,1),.044,l-1);toro((s*.165,.132,.018),(0,1,.05),.090,.011,l,CBD);toro((s*.400,.262,.075),(s*.1,1,-.35),.084,.012,w,CBE)
    for o,d in(((0,.665,0),(.62,.62,.55)),((0,.665,0),(.95,.10,.25)),((0,.665,0),(-.80,.55,.20)),((0,.665,0),(-.35,.9,-.4)),((0,.665,0),(.45,.35,-1)),((0,.665,0),(-.6,.2,-.9))):reb(o,d,.0125,2)
    for d in((.75,.42,.65),(-.80,.40,.60),(.55,-.50,.75),(-.60,-.45,.75),(.1,.2,-1)):reb((0,.345,0),d,.0105,1)
if ROC:
    q=sup((0,.612,0),(0,.0,1));roda(q-V([0,0,.006]),(0,.04,1),.066,1,13)
    for s in(-1,1):
        w=5 if s<0 else 7;l=9 if s<0 else 11
        for k,(x,r_,cs_) in enumerate(((.205,.066,CBD),(.225,.076,CBE),(.247,.070,CBD))):toro((s*x,.772-.12*(x-.2),.004),(s,-.22,.05),r_,.0135,w-1,cs_)
        toro((s*.345,.522,.018),(s*.10,1,-.05),.062,.013,w,CBE)
        for x,z in((-.040,.066),(.036,.070)):bola((s*(.348+x),.520,z),.0235,w,CBE,OM);toro((s*(.348+x),.520,z+.012),(0,0,1),.018,.0045,w,CBD)
        toro((s*.390,.196,.075),(s*.08,1,-.2),.086,.012,w,CBD)
        for x,z,y in((-.075,.128,.195),(.030,.150,.190),(.090,.085,.215)):bola((s*(.390+x),y,z),.020,w,CBE,OM)
        toro((s*.112,.432,.012),(s*.45,-1,.15),.074,.011,l-1,CBE);disco((s*.196,.262,.030),(s,.05,.35),.033,l);disco((s*.200,.108,.030),(s,.05,.35),.029,l);toro((s*.143,.235,.012),(0,1,0),.064,.010,l,CBD)
    for o,d in(((.03,.71,0),(.5,.4,1)),((-.03,.71,0),(-.5,.3,1)),((-.29,.79,.05),(-.2,-.1,1)),((-.262,.90,-.02),(.2,-.6,1))):reb(o,d,.0105,1 if abs(o[0])<.1 else 4)
if SAN:
    FGt=lambda P_,r_,W,cs_=('ff9a14','ffd64a','fff6b8'):FG.add(*tubo(P_,lambda u:r_+0*u,lambda u,v,X:pal(cs_,.45+.55*np.sin(u*40)**2),W,int(12+len(P_)*3),6))
    FGt([ARC+V([np.sin(g),np.cos(g),0])*(AI-.004)+V([0,0,.030]) for g in np.radians(np.linspace(-108,108,41))],.0085,1)
    for r_,z in((.052,.086),(.028,.090)):L=[ARC+V([x*r_,.588+y*r_,z]) for x,y in((0,1),(.5,.5),(1,0),(.5,-.5),(0,-1),(-.5,-.5),(-1,0),(-.5,.5),(0,1))];[FG.add(*tubo([a_,(a_+b_)/2,b_],lambda u:.0042+0*u,lambda u,v,X:pal(('ffb42a','ffec9a'),u),1,4,6)) for a_,b_ in zip(L[:-1:2],L[2::2])]
    FGt([ARC+V([0,.588+y,.091]) for y in(-.024,0,.024)],.0036,1);FGt([ARC+V([x,.595,.091]) for x in(-.012,0,.012)],.0036,1)
    # sino
    cb=sup((0,.42,0),(0,-.05,1))+V([0,-.020,.040])
    def sino(u,v):U=[0,.30,.42,.50,.56,.70,.88,1.,1.,.90,.55];H=[.95,.93,.80,.45,.05,-.50,-.78,-.86,-.98,-.96,-.6];g=v*2*np.pi;x=u*10;R_=np.interp(x,range(11),U)*.080;y=np.interp(x,range(11),H)*.080;X=cb+np.stack([np.cos(g)*R_,y,np.sin(g)*R_],1);fx=ss(.012,.004,np.abs(y+.062))+ss(.008,.003,np.abs(y-.030));return X,np.clip(pal(OURO,.30+.45*ruido(X,26.)+.35*fx+.15*np.cos(g-1.))*(1-.4*(x>9))[:,None],0,1)
    OM.add(*grade(sino,34 if DET>.5 else 18,33 if DET>.5 else 19,1));bola(cb+V([0,-.080,0]),.020,1,OURO,OM);toro(cb+V([0,.098,0]),(1,0,.1),.018,.0055,1,OURO)
    for k in range(3):toro(cb+V([0,.120+.022*k,-.017*k]),((0,0,1),(1,0,0))[k%2],.014,.0042,1,OURO)
    for s in(-1,1):
        w=5 if s<0 else 7;l=9 if s<0 else 11;toro((s*.405,.562,.012),(s*.25,-1,0),.076,.010,w,OURO);toro((s*.402,.548,.012),(s*.25,-1,0),.078,.006,w,CBE);toro((s*.165,.203,.012),(0,1,0),.088,.009,l,OURO);toro((s*.428,.262,.062),(0,1,-.3),.094,.009,w,OURO)
    rs9=np.random.default_rng(3)
    for k in range(11):a=rs9.uniform(0,6.28);r_=rs9.uniform(.34,.62);bola((np.sin(a)*r_,rs9.uniform(.02,.16),np.cos(a)*r_*.6),rs9.uniform(.010,.024),1,('5a5248','9a8c78','d8c8a8'),MD,esc=rs9.uniform(.6,1.3,3),R=rot('y',rs9.uniform(0,360)))
if MUS:
    def tufo(n,l0,l1,lg,lift,cs0,cs1,f_=None,cai=.25,sol=.35,junta=5):  # musgo em geometria
        n=int(n);junta=max(1,int(junta*min(1,n/5000)));ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);ce=P[I].mean(1);w=ar*ss(*((.012,.024) if NEB else (.010,.030)),olhod(ce))*ss(.004,.014,bocal(ce))*(ce[:,1]>.006)*(1 if f_ is None else f_(ce,N[I[:,0]]));p=amostra(w,n);nn=norm(p);d=nz(fluxo(p,nn)+rng.normal(0,sol,(n,3)));mechas(p,nn,d,rng.uniform(l0,l1,n),lg*rng.uniform(.7,1.3,n)*ESPES**.75,lift*rng.uniform(.5,1.4,n),pal(cs0,rng.random(n)),pal(cs1,rng.random(n)),pesos(p),oclusao(p,nn)**.8,junta=junta,cai=cai,sol=.12)
if VRX:
    V0,V1=('3c540c','6c8a16','98b426'),('6e8c18','a4c02a','d8ea5a');tufo(NPEL*.42,.005,.011,.0058,.30,V0,V1,junta=8);tufo(NPEL*.045,.018,.036,.0062,1.3,('6a8a16','98b826'),('b4d030','e0f060'),lambda c,n:ss(.3,.9,n[:,1])*(c[:,2]<.42),cai=.05,sol=.5,junta=3);tufo(NPEL*.06,.016,.030,.0070,.8,('4c6410','7a981c'),('94b028','c0d840'),lambda c,n:ss(.08,.02,c[:,1]),cai=.5)
if NEB:
    V0,V1=('2c3e08','566e12','8a9c20'),('54701a','90a624','ccc84a');tufo(NPEL*.40,.007,.015,.0064,.50,V0,V1,lambda c,n:np.where(c[:,1]>.33,1,.55),cai=.35);tufo(NPEL*.05,.020,.036,.0064,1.1,V0,V1,lambda c,n:ss(.30,.5,c[:,1]),sol=.6,junta=3)
    r9=np.random.default_rng(21);nf=int(150*max(DET,.35));a9=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);k9=r9.choice(len(I),nf,p=a9/a9.sum())
    for k in k9:
        q=P[I[k]].mean(0);nn=N[I[k,0]]
        if olhod(q[None])[0]<.014 or bocal(q[None])[0]<.014:continue
        W_=pesos(q[None])[0];d=nz(nn*.9+r9.normal(0,.45,3)+V([0,-.35,0]));folha(q-nn*.003,d,nn,r9.uniform(.018,.034),r9.uniform(.006,.010),(V0,('4a6a10','86a01c','c0c838'))[k%2],W_,nu=5,nv=5)
    for s in(-1,1):  # cipós enrolados no corpo e brotos nos ombros
        for j_ in range(4):b=V([s*.115,.675-.02*j_,.01]);d=nz(V([s*1.,.75-.5*j_,.15*(j_-1)]));folha(b+d*.02,d,(0,.6,1),.062,.011,('4a6a10','8aa820','d0dc50'),2 if 0 else 1,nu=7,nv=5)
    for k in ():MD.add(*tubo([(lambda y,g:V([np.sin(g)*.150*(1.0 if y>.36 else .9),y,np.cos(g)*.126]))(.64-.36*t,k*2.1+t*(5.2 if k%2 else -4.6)) for t in np.linspace(0,1,15)],lambda u:.0062+.0022*np.sin(u*60),lambda u,v,X:np.clip(pal(('3a4a0c','74881a','b4b83c'),.2+.7*ruido(X,40.)),0,1),lambda X:pesos(X),60,7))
    for k in range(4):NOVOS.append((f'rabo{k}a',1,(JR[k][0]*.075+V([0,.32,0])),'rabo',(k,0)));NOVOS.append((f'rabo{k}b',15+2*k,(JR[k][0]*.105+V([0,.165,0])),'rabo',(k,1)))
    for k,s_ in((4,-1),(5,1)):NOVOS.append((f'rabo{k}a',1,(s_*.115,.46,.01),'rabo',(k,0)));NOVOS.append((f'rabo{k}b',15+2*k,(s_*.225,.32,.03),'rabo',(k,1)))
    BO=Pc();rb=np.random.default_rng(5)
    for e_,s in enumerate((-1,1)):
        A0=V([s*.075,.60,-.060]);b0=15+12+2*e_;C0_=V([s*.450,.745,-.125]);A1=V([s*.36,.70,-.115]);NOVOS.append((f'asa{e_}a',1,A0,'asa',(s*.45,0)));NOVOS.append((f'asa{e_}b',b0,A1,'asa',(s*.20,1)));W9=lambda X,b0=b0,s=s:(lambda t:np.outer(1-t,np.eye(NJ)[b0])+np.outer(t,np.eye(NJ)[b0+1]))(ss(.18,.62,X[:,0]*s))
        Rb=Rm9=rot('y',s*-10)@rot('z',s*-5)
        def bolha(u,v,s=s,C0_=C0_,Rb=Rb):
            th=u*np.pi;ph=v*2*np.pi;x,y,z=np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th);r=1+.035*np.cos(ph*2+1)+.02*np.sin(ph*3);dent=1-.10*np.exp(-((np.mod(ph-(np.pi if s>0 else 0)+np.pi,6.2832)-np.pi+(.55 if s>0 else -.55))/.42)**2)*np.sin(th)
            X=C0_+np.stack([x*.430*r*dent,y*.490*r,z*.105],1)@Rb.T;q=np.stack([x*s,y,0*x],1);d=q[:,0]*.62-q[:,1]*.78;w=d*1.75+.42*(ruido(q,1.8,3.)-.5)+.16*(ruido(q,6.,9.)-.5)
            g=pal(('2a5cb0','1c94c8','4cc8e0','94ecf2','d8fcff','74dcf0','28a4d4','5468cc','22a4c0','5cd4d4','1c68c0'),np.mod(w*.42+.52,1));rr=np.hypot(x,y);k=ss(.90,.985,rr);g=g*(1-k*.8)[:,None]+hx('a8f4ff')*(k*.8)[:,None];f_=0*x;return X,np.clip(g*(1-f_)[:,None]+hx('eafff6')*f_[:,None],0,1)
        BO.add(*grade(bolha,44 if DET>.5 else 24,61 if DET>.5 else 35,W9))
        def aro(t,s=s,C0_=C0_,Rb=Rb):ph=t*2*np.pi;return bolha(np.array([.5]),np.array([t]))[0][0]
        FG.add(*tubo([aro(t) for t in np.linspace(0,1,37)],lambda u:.0040+.0012*np.sin(u*50),lambda u,v,X:pal(('58d8f0','c8fbff','6ae0f0'),.5+.5*np.sin(u*31)),W9,90 if DET>.5 else 50,6))
        for a0,a1,b0,b1 in((-.8,.55,.75,.25),(-.55,-.75,.8,-.15),(-.1,.9,.55,-.7),(-.85,-.1,.1,-.85)):  # reflexos finos
            def fio(t,s=s,a0=a0,a1=a1,b0=b0,b1=b1):x=a0+(b0-a0)*t;y=a1+(b1-a1)*t+.16*np.sin(np.pi*t);r=min(np.hypot(x,y),.97);return bolha(np.array([np.arcsin(r)/np.pi]),np.array([np.mod(np.arctan2(y,x),6.28318)/6.28318]))[0][0]+Rb@V([0,0,.002])
            FG.add(*tubo([fio(t) for t in np.linspace(0,1,9)],lambda u:.0020*np.sin(np.pi*np.clip(u,.03,.97))+.0003,lambda u,v,X:pal(('8ae0ee','f4ffff','8ae0ee'),u),W9,20,5))
    BO.fim(11)

if GEL:exec(open('extras10.py').read())
