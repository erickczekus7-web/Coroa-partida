# Florbin, Silvaris e os répteis (roda dentro de extras3.py, depois de extras4.py)
VFO=('0f6a2a','2ac04a','9affa0','f0fff0');ROS=('d8608c','f29ab8','fde0ea');VER_=('14401c','2c7a30','6ab83c');VAZ=('0e4438','1f7a5a','58b888')
def folhas_em(n,ptf,l,w,W,pls,abre=.4,cv=.1):
    for k in range(n):b,d,nn=ptf(k);folha(b,nz(V(d,float))+rng.normal(0,abre*.4,3),nn,l*rng.uniform(.7,1.25),w*rng.uniform(.8,1.2),pls[k%len(pls)],W(V([b])[0:1])[0] if callable(W) else W,cv=cv,dobra=.24,nu=8,nv=6)
def orbe_verde(rm,o,R_):
    esfera(leva(rm,o),R_,rm[2],VFO)
    for k,(a_,g) in enumerate((('x',20),('z',55),('x',100))):anelfogo(leva(rm,o),R_*(1.38+.20*k),rm[2],rm[1]@rot(a_,g)@rot('y',50*k),.0032,('2ad050','d0ffd0'))
    for k in range(6):a=k*1.05;folha(leva(rm,V(o)+V([np.sin(a)*R_*1.9,R_*.9*np.cos(a*1.7),np.cos(a)*R_*1.9])),rm[1]@nz(rng.normal(size=3)),(0,1,.4),.034,.011,ROS if k%2 else VC,rm[2],nu=6,nv=5)
if ESP in('florbin','silvaris'):
    SI=ESP=='silvaris'
    if not SI:RM=posa(qz(('x',5.),('y',-4.)),{-1:(-.240,.350,.140),1:(.245,.340,.150)},{-1:(-1,-.5,-.6),1:(1,-.7,-.4)},{8:qz(('z',-10.),('x',-14.)),9:qz(('z',8.),('x',10.)),10:qz(('z',12.),('x',4.)),11:qz(('z',-8.),('x',8.))},qz(('x',-5.),('y',4.)))
    else:RM=posa(qz(('x',2.),),{-1:(-.330,.640,.160),1:(.330,.690,.150)},{-1:(-1,-.6,-.4),1:(.9,-1,-.5)},{8:qe_('z',-6.) if 0 else _qe('z',-6.),9:_qe('z',4.),10:_qe('z',8.),11:_qe('z',-5.)},qz(('x',-1.),))
    rc,ro=RM[-1],RM[1];K=4;WC=ossos_capa(K,yo-.10,.09,105,.18 if not SI else .27)
    cajado(rc,.270 if not SI else .430,.310 if not SI else .560,rc[2],SI,0);orbe_verde(ro,V([0,.085,.035]) if not SI else V([.008,.130,.030]),.044 if not SI else .056)
    at_=.270 if not SI else .430
    for k in range(9 if not SI else 16):y=at_*rng.uniform(-.5,1.12);a=rng.random()*6.28;b=leva(rc,(np.sin(a)*.016,y,np.cos(a)*.016));folha(b,rc[1]@V([np.sin(a),.5,np.cos(a)]),rc[1]@V([0,1,.3]),rng.uniform(.038,.060),rng.uniform(.013,.019),(VC,VD,VER_)[k%3],rc[2],nu=8,nv=6)
    for y in((at_*.55,at_*.98) if not SI else (at_*.3,at_*.72,at_*1.0)):flor(leva(rc,(.018,y,.018)),rc[1]@V([.4,.3,1]),.026,rc[2],ROS)
    if not SI:
        HT_=dict(y0=.808,R=.200);LMC=('4a6a34','a8c884','e8f4c8');chapeu(.808,.200,('14502c','2c8a48','6ac07a'),-5,12,36,1.32,1.10)
        hp_h=lambda a,t,h:hd((np.sin(a)*.200*t,.808+h,.338+np.cos(a)*.200*t))
        for a,t,h,r_ in((.35,.99,.045,.050),(2.6,.95,.055,.040),(-.75,.97,.050,.040),(1.35,1.0,.020,.034)):
            b=hp_h(a,t,h);o=V([np.sin(a),.45,np.cos(a)]);flor(b,o,r_*1.15,2,ROS)
            for k in range(4):folha(b-o*.006,nz(np.cross(o,[0,1,.2]))*np.cos(k*1.57)+V([0,1,0])*np.sin(k*1.57)+o*.2,o,.056,.019,(VC,VD)[k%2],2)
        for k in range(16):a=k*.393;b=hp_h(a,1.03,.022);folha(b,(np.sin(a)*.6,-.9,np.cos(a)*.6),(np.sin(a),.4,np.cos(a)),rng.uniform(.045,.090),.017,(VC,VD,VER_)[k%3],2)
        # colar e capa de folhas
        for c_ in range(3):
            for k in range(17):g=k/17*6.283+c_*.2;o=V([np.sin(g),0,np.cos(g)]);b=V([0,yo+.040-.024*c_,.0])+o*V([.060+.022*c_,0,.054+.016*c_]);folha(b,o*.75+V([0,-.75,0]),o+V([0,.5,0]),rng.uniform(.070,.095),.026,(VC,VD,VER_)[(k+c_)%3],1,cv=.04)
        flor((.050,yo+.020,.090),(.3,.3,1),.034,1,ROS);joia((0,yo+.006,.088),(0,.2,1),.017,1);PE_['PANO']=('0c2a20','164a34','2a7a50')
        pano([(yo+.03,.070,-.01),(yo-.02,.108,-.01),(yo-.14,.150,-.025),(yo-.28,.205,-.05),(.060,.260,-.07)],84,276,c_pano(('0a2620','143f30','286a48'),7.,('2c7a30','8ac850')),WC,.55,8,7,.040,28,65,5,-.004,.95)
        for k in range(int(34+20*(DET>.5))):g=np.pi+rng.uniform(-1.5,1.5);t=rng.random();r_=.115+.165*t;b=V([np.sin(g)*r_,yo-.02-.36*t,np.cos(g)*r_*.95-.02-.05*t]);folha(b,(np.sin(g)*.35,-1,np.cos(g)*.35),(np.sin(g),.3,np.cos(g)),rng.uniform(.070,.110),.026,(VC,VD,VER_,VAZ)[k%4],WC(b[None])[0],cv=.02,nu=8,nv=6)
        for sx in(-1,1):
            an_=esp(ANK,sx)
            for k in range(5):g=k*1.257;o=V([np.sin(g),0,np.cos(g)]);folha(an_+o*.022+V([0,.022,0]),o+V([0,.4,0]),(0,1,0),.034,.011,VC,PN_[sx][1],nu=6,nv=5)
        for q_,r_ in(((.33,.62,.05),.012),((-.33,.20,.10),.010),((.36,.20,-.02),.013)):esfera(V(q_),r_,1,VFO)
    else:
        BA=('231710','523722','8a6238')
        H_=chapelao(.798,.285,[(.70,.44,-.26),(.72,.56,-.25),(.50,.68,-.19),(.26,.62,-.11),(.10,.47,-.05),(.03,.28,0),(0,.12,0),(0,.05,0),(0,.02,0),(0,.00,0)],[.0,.055,.13,.25,.36,.43,.48,.66,.92,1.10],('123a22','246a3c','58a058'),az=-4,ax=6,onda=.055,rasga=.05,nu=50)
        for k in range(int(105+75*(DET>.5))):u=rng.uniform(.18,.99) if k%3 else rng.uniform(.92,.995);a=rng.random();b=H_(u,a);b2=H_(min(u+.04,1),a);d=nz(b2-b);folha(b+V([0,.004,0]),d+V([0,.10,0])+rng.normal(0,.35,3),(np.sin(a*6.28)*.5,1,np.cos(a*6.28)*.5),rng.uniform(.048,.086),.0215,(VD,VER_,VC,VER_)[k%4],2,cv=.03)
        for a in(.02,.22,.70,.88):flor(H_(.66,a)+V([0,.012,0]),(np.sin(a*6.28)*.6,.7,np.cos(a*6.28)*.6),.034,2,ROS)
        for k in range(7):a=.05+k*.14;b=H_(.52,a);cristal(b,(np.sin(a*6.28)*.7,1,np.cos(a*6.28)*.7),rng.uniform(.045,.085),.014,2)
        barba(2000,.330,('1e4a16','3a7422'),('6cae38','b4dc68'),.060,.610,.0092,.06)
        for k in range(22):x=rng.uniform(-.035,.035);y=rng.uniform(.10,.34);folha(Tf(V([x,.60,.480]))+V([0,-y,.012]),(rng.normal(0,.4),-1,.35),(0,.2,1),.036,.012,(VC,VER_)[k%2],osso(3,1)[0]*.5+osso(2,1)[0]*.5,nu=6,nv=5)
        # ombros de casca, folhas e cristais
        for sx in(-1,1):
            b4,b5=BR_[sx];s0=esp((xo,yo,.01),sx);a,b=JW[b5],esp(MAO,sx)
            for k in range(8):t=(k-3.5)/3.5;o=nz(V([sx*.9,.35-.3*(k%2),t*.9]));lamina(V([0,.3,1.]),[s0+o*.030+V([0,.030,0]),s0+o*.075+V([sx*.01,.026,0]),s0+o*.125+V([sx*.02,-.012-.02*(k%2),0])],.0330,b4,BA,MD,.30)
            for k in range(9):o=nz(V([sx*rng.uniform(.2,1),rng.uniform(.3,1),rng.normal(0,.6)]));folha(s0+o*.045,o,V([0,1,.2]),.070,.022,(VC,VD,VER_)[k%3],b4)
            if sx<0:gemas(s0+V([-.020,.045,-.01]),7,(.060,.120),.0150,b4,(-.7,1,0),.4)
            else:flor(s0+V([.030,.050,.040]),(.4,.6,1),.036,b4,ROS)
            veste(a,b,.18,.86,0,360,.012,c_faixa(BA,5.),b5,nu=18,nv=23,rmax=.06);[folha(a*(1-t)+b*t+V([sx*.024,.010,.010]),V([sx*.7,.3,.4]),(0,1,.3),.050,.017,VC,b5) for t in(.25,.5,.75)]
            kn=JW[PN_[sx][1]];an_=esp(ANK,sx);veste(kn,an_,.34,.92,0,360,.010,c_faixa(BA,6.),PN_[sx][1],nu=18,nv=23,rmax=.06)
        # cinto de raízes, saiote de casca e pano central
        veste((0,.48,0),(0,.62,0),.10,.55,0,360,.018,c_faixa(BA,4.,.5),1,nu=12,nv=45,rmax=.14,borda=.008);joia((0,.530,.088),(0,.1,1),.026,1);flor((.062,.545,.076),(.5,.2,1),.030,1,ROS)
        for k in range(int(26+10*(DET>.5))):g=k/26*6.283;o=V([np.sin(g),0,np.cos(g)]);b=V([0,.525,.002])+o*V([.080,0,.072]);sd_=1 if o[0]>0 else -1;fr=abs(np.sin(g/2));l=rng.uniform(.12,.20) if k%2 else rng.uniform(.22,.33);folha(b,o*.36+V([0,-1,0]),o,l,rng.uniform(.020,.028),[BA,VAZ,VER_][k%3],quad(1,PN_[sd_][0],.45*min(1,abs(o[0])*1.4)),cv=-.10,dobra=.2)
        folha((0,.520,.092),(0,-1,.10),(0,.1,1),.300,.046,('0c3a30','17604a','2f9068'),1,cv=-.02,dobra=.08,nu=14,nv=9)
        for x,l in((-.040,.12),(.036,.16)):MD.add(*tubo([V([x,.515,.086]),V([x*1.1,.515-l*.5,.108]),V([x*1.15,.515-l,.110])],lambda u:.0034+0*u,c_faixa(BA,9.),1,14,6));cristal(V([x*1.15,.517-l,.110]),(0,-1,.05),.045,.011,1)
        # manto escuro e asas de folhas
        pano([(.880,.070,-.01),(.830,.128,-.01),(.720,.150,-.02),(.540,.185,-.045),(.320,.250,-.08),(.090,.320,-.11)],88,272,c_pano(('07201e','0f3a34','1f6450'),8.,('1f7a5a','58c088')),WC,.58,8,8,.045,32,73,6,.0,.85)
        for e_,sx in enumerate((-1,1)):
            A0=esp((.050,.780,-.070),sx);A1=esp((.230,.900,-.150),sx);b0=15+2*K+2*e_;NOVOS.append((f'asa{e_}a',1,A0,'asa',(sx*.6,0)));NOVOS.append((f'asa{e_}b',b0,A1,'asa',(sx*.6,1)));wa=lambda X,b0=b0:(lambda t:np.outer(1-t,np.eye(NJ)[b0])+np.outer(t,np.eye(NJ)[b0+1]))(ss(.10,.26,np.abs(X[:,0])))
            MD.add(*tubo([A0,A0*.5+A1*.5+V([0,.03,0]),A1],lambda u:.0145*(1-.45*u),c_madeira(BA),wa,16,9))
            for lay,(n_,L_,w_,pls) in enumerate(((10,.46,.052,(('08301c','17602c','4f9c38'),('08332e','115a48','3a9a6c'))),(9,.32,.046,(('0f4020','2a7830','74b444'),('0c3c30','1d7050','56b484'))),(8,.19,.036,(('1c5224','468c34','98cc58'),)))):
                for k in range(n_):
                    t=k/(n_-1);b=A0*(1-t)+A1*t+V([0,.02*np.sin(t*3),.010*lay]);an_g=np.radians(-62+122*t);d=V([np.cos(an_g)*sx,np.sin(an_g),-.22]);l=L_*(.80+.30*np.sin(t*2.6));f0=len(FO.L);folha(b,d,V([0,.12,1.]),l,w_,pls[k%len(pls)],wa(V([b+d*.10]))[0],cv=-.08,dobra=.16,nu=16,nv=9);q_=FO.L[-1];FO.L[-1]=(q_[0],q_[1],q_[2]*V([.80,.84,.86]),q_[3],q_[4])
        for q_,r_ in(((.40,.98,.12),.012),((-.36,.30,.14),.013),((.42,.40,.10),.011),((-.42,.84,.05),.010)):esfera(V(q_),r_,1,VFO)
if REP:
    LAR=('7a2408','e06a18','ffb83c','ffe07a');bw_=lambda q:pesos(V([q],float))[0];CT=CubicSpline(np.linspace(0,1,17),CAUV)
    def esp_(b,up,l,w,W=None,atras=(0,0,-1.),cs_=LAR,cur=.55):
        b=V(b,float);up=nz(V(up,float));at=nz(V(atras,float));cl_=CubicSpline(np.linspace(0,1,4),V([b-up*.014,b+up*l*.40,b+up*l*.76+at*l*cur*.38,b+up*l*.98+at*l*cur*1.15]));lt_=nz(np.cross(up,at));Wb=(lambda Wb:(lambda X:np.tile(Wb,(len(X),1))))(bw_(b)) if W is None else W
        def f(u,v):
            X=cl_(u);tg=nz(cl_(u,1));ld=np.cross(np.tile(lt_,(len(u),1)),tg);ph=v*2*np.pi;w_=w*1.55*((1-u)**.72)*(1+.06*np.sin(u*30))+.0006;c=pal(cs_,np.clip(.06+.80*u+.22*np.abs(np.cos(ph))**3+.18*(ruido(X,40.)-.5),0,1))*(.72+.34*np.abs(np.sin(ph*4+u*3)))[:,None];return X+(np.cos(ph)*w_)[:,None]*ld+(np.sin(ph)*w_*.20)[:,None]*lt_,np.clip(c,0,1)
        MD.add(*grade(f,14,13,Wb))
    def lamW(W):return W
    def topo(z,y0=1.4,x=0.):  # acha o dorso por cima
        y=y0;q=V([[x,y,z]])
        for _ in range(80):
            d=float(sdf(q)[0])
            if d<1e-4:break
            q[0,1]-=max(d*.9,2e-4)
        return q[0]
    def raio_boca(z,dy=0.):  # largura da boca nessa altura
        a,b=0.,.2;y=float(YB(np.array(z)))+dy
        for _ in range(24):m=(a+b)/2;a,b=(m,b) if float(sdh(V([[m,y,z]],'f4'))[0])<0 else (a,m)
        return a,y
    def dentes(zs,l,r_):
        for z in zs:
            for sx in(-1,1):
                for dy,s_,bn in((.006,-1,2),(-.006,1,3)):
                    if s_>0 and z>zs[0]-.01:continue
                    x,y=raio_boca(z+(.010 if s_>0 else 0),dy);x=(x-.0045)*sx;b=V([x,y+.002*-s_,z+(.010 if s_>0 else 0)]);GR.add(*tubo([Tf(b),Tf(b+V([sx*.0015,s_*l*.55,.001])),Tf(b+V([sx*.0008,s_*l,-.001]))],con(r_*KH),gr('d8c08a','fffaf0'),bn,8,7))
    for sx in(-1,1):  # garras da Calangui
        if ESP=='calangui':
            for F0,bn in((FT,BR_[sx][1]),(HT,PN_[sx][1])):
                for a in(-48,-16,16,48):o=V([np.sin(np.radians(a+18)),0,np.cos(np.radians(a+18))]);q=F0+V([0,-.031,.006])+o*.070;GR.add(*tubo([esp(q,sx),esp(q+o*.012,sx),esp(q+o*.021+V([0,-.008,0]),sx)],con(.0066),gr('c8c0b0','fffdf4'),bn,9,7))
    fim_=CAUV[-1,:3];td=nz(CT(1.,1)[:3])
    if ESP=='calangui':
        for k,(z,l,w) in enumerate(((.455,.075,.024),(.420,.120,.034),(.375,.140,.036),(.325,.120,.032),(.275,.095,.026),(.232,.070,.020))):q=V([0,.60,z]);
        for z,l,w in((.440,.115,.030),(.405,.165,.036),(.360,.165,.036),(.312,.135,.032),(.265,.105,.028),(.225,.080,.024)):
            zz=Tf(V([0,.7,z]))[2];q=topo(zz);esp_(q,(0,1,-.15-(.44-z)*2.6),l,w,2,cur=.9)
        for k in range(8):t=k/7;z=.115-.27*t;q=topo(z,.36);esp_(q,(0,1,-.25),.078*(1-.45*t)*(1.1 if k%2 else .85),.0225*(1-.3*t))
        for k in range(8):t=.18+.09*k;c_=CT(t);T_=nz(CT(t,1)[:3]);up=nz(np.cross(T_,V([1.,0,0])));up=up if up@V([0,1,-.4])>0 else -up;esp_(c_[:3]+up*c_[3]*.95,up,.040*(1-.5*t),.0145,None,T_)
        for s_,l in((1,.165),(-.55,.115)):o=nz(td+V([0,.25,.25])*s_ if s_>0 else td*.7+V([0,.35,-.75]));esp_(fim_-td*.02,o,l,.026,14,nz(td+V([0,.5,.8*s_])),LAR,.45)
        # língua bifurcada
        a=Tf(V([0,YB(np.array(.50))-.002,.482]));f1=a+V([0,-.012,.055]);f2=f1+V([0,-.036,.018]);cl=lambda u,v,X:pal(('b83a4a','f07a80'),.4+.5*ruido(X,60.))
        OLG=MD;OLG.add(*tubo([a-V([0,0,.03]),a,f1,f2],lambda u:.0125*(1-.35*u),cl,3,18,11,.45))
        for sx in(-1,1):OLG.add(*tubo([f2-V([0,-.004,.002]),f2+V([sx*.010,-.020,.002]),f2+V([sx*.024,-.036,.014])],lambda u:.0072*(1-.7*u),cl,3,12,9,.6))
    if ESP=='calanguix':
        PZN.update({1:qz(('x',15.)),2:qz(('x',-15.)),4:qz(('z',-10.),('x',-12.)),5:qz(('x',-22.)),6:qz(('z',10.),('x',-24.)),7:qz(('x',-14.)),8:qz(('z',-8.),('x',-34.)),9:qz(('x',22.),('z',5.)),10:qz(('z',8.),('x',-10.)),11:qz(('x',4.),('z',-5.)),12:qz(('x',-15.))})
        dentes(np.linspace(.565,.400,10),.0135,.0040)
        for k in range(7):t=k/6;z=Tf(V([0,.7,.440-.20*t]))[2];q=topo(z);esp_(q,(0,1,-.35-.5*t),.105*(.75+.4*np.sin(t*2.6)),.0225,2)
        for k in range(15):
            t=k/14;y=.800-.42*t;q=V([0,y,-.35])
            for _ in range(70):
                d=float(sdf(q[None])[0])
                if d<1e-4:break
                q[2]+=max(d*.9,2e-4)
            esp_(q,(0,.45,-1),.066*(1-.25*t)*(1.12 if k%2 else .9),.0195,None,(0,-1.,-.2))
        for k in range(17):t=.10+.052*k;c_=CT(t);T_=nz(CT(t,1)[:3]);up=nz(np.cross(T_,V([1.,0,0])));up=up if up@V([0,1,-.6])>0 else -up;esp_(c_[:3]+up*c_[3]*.95,up,.056*(1-.45*t),.0175,None,T_)
        for k in range(9):a=(k-4)*.42;o=nz(td*np.cos(a)+nz(np.cross(td,[1.,0,0]))*np.sin(a));esp_(fim_-td*(.02+.012*abs(k-4)),o,.125-.012*abs(k-4),.0185,14,nz(np.cross(o,[1.,0,0])),LAR,.15)
        # gola aberta em leque
        CG=V([0,.742,.030]);ex=nz(V([0,.86,.50]))
        def gol(u,v):
            g=np.radians(-152+304*v);o=np.sin(g)[:,None]*V([1.,0,0])+np.cos(g)[:,None]*nz(V([0,-.55,.92]));ra=np.abs(np.mod(v*13,1)-.5)*2;r_=.058+u*(.170-.030*np.abs(np.sin(g/2))**2)*(1-.11*(1-ra)**2*u);X=CG+o*r_[:,None]+np.outer(-.075*u**1.4+.010*np.cos(v*13*2*np.pi)*u,ex)
            ri=ss(.80,.97,ra);c=pal(('6a1c06','c04a10','f08a24','ffc858'),.10+.72*u+.18*(ruido(X,30.)-.5));return X,np.clip(c*(1-.50*ss(.30,.0,ra))[:,None]*(.80+.30*ruido(X*V([1,1,1]),150.))[:,None]+hx('ffd070')*(.35*ri)[:,None],0,1)
        MB.add(*grade(gol,17,105 if DET>.5 else 67,2,fech=False))
        for k in range(14):
            v=np.array([k/13.]);p0,p1,p2=[gol(np.array([u]),np.clip(v,.002,.998))[0][0] for u in(.02,.5,1.)];MD.add(*tubo([p0,p1,p2+nz(p2-p1)*.012],lambda u:.0062*(1-.65*u),lambda u,v,X:pal(('8a2c0a','f0a040'),u),2,12,7))
    if ESP=='albadrag':
        OUR=('8a5a1c','e0a83c','ffe9a8');PZN.update({1:qz(('x',9.)),2:qz(('x',-8.)),4:qz(('z',-10.),('x',-10.)),5:qz(('x',-20.)),6:qz(('z',10.),('x',-22.)),7:qz(('x',-16.)),8:qz(('z',-9.),('x',-26.)),9:qz(('x',18.),('z',6.)),10:qz(('z',9.),('x',-8.)),11:qz(('x',4.),('z',-6.)),12:qz(('x',-9.))})
        dentes(np.linspace(.585,.420,7),.0175,.0050)
        for sx in(-1,1):
            c_h=lambda u,v,X:pal(OUR,.15+.75*u+.2*(ruido(X,50.)-.5))*(.62+.45*np.abs(np.sin(u*58)))[:,None]
            MD.add(*tubo([hd(q,sx) for q in((.050,.775,.360),(.072,.850,.300),(.082,.930,.215),(.070,1.010,.170),(.050,1.085,.190))],lambda u:.0255*KH*(1-u)**.75+.0012,c_h,2,40,13));MD.add(*tubo([hd(q,sx) for q in((.078,.735,.330),(.115,.765,.260),(.140,.790,.185))],lambda u:.0120*KH*(1-u)**.75+.001,c_h,2,22,9))
            for k,(y,z,l) in enumerate(((.690,.345,.095),(.660,.350,.110),(.628,.358,.090),(.700,.300,.080))):b=hd((.092,y,z),sx);lamina(V([0,1.,.2]),[b-V([sx*.01,0,-.01]),b+V([sx*l*.45,.10*l,-l*.40]),b+V([sx*l*.70,.25*l,-l*.95])],.0125,2,('b4bfd6','f4f6fc','ffffff'),MD,.35)
        # juba de fogo na nuca e no peito
        FO1,FO2=('9a2c08','d8580f','f08a20'),('f28a1e','ffb83c','ffe58a')
        m=int(4200*FR**.8)+40;t=rng.random(m);g=rng.normal(0,.62,m);y=1.215-.42*t;zc=np.interp(t,[0,.35,1],[.015,-.03,-.055]);rr=np.interp(t,[0,.3,1],[.085,.082,.105]);o=np.stack([np.sin(g),0*g+.25*(1-t),-np.cos(g)],1);p=np.stack([np.sin(g)*rr,y,zc-np.cos(g)*rr*.55],1);W=np.zeros((m,NJ));W[:,2]=ss(.75,.35,t);W[:,1]=1-W[:,2];nn=nz(o)
        mechas(p,nn,nz(o*.75+V([0,-.45,-.75])),.170*rng.uniform(.6,1.2,m)*(1-.25*t),rng.uniform(.014,.023,m)*ESPES**.6,.45*rng.uniform(.5,1.5,m),pal(FO1,rng.random(m)),pal(FO2,rng.random(m)),W,.85+.2*rng.random(m),seg=4,junta=18,cai=.12,sol=.12)
        m=int(700*FR**.8)+30;x=rng.normal(0,.024,m);y=rng.uniform(.82,.87,m);p=Tf(np.stack([x,y-.06,.400-.6*rng.random(m)*.25],1));mechas(p,np.tile(nz(V([0,1.,.1])),(m,1)),nz(np.stack([x*8,.55+0*x,-1+0*x],1)),.120*rng.uniform(.6,1.2,m),.016*ESPES**.6+0*x,.4+0*x,pal(FO1,rng.random(m)),pal(FO2,rng.random(m)),osso(2,m),.95+0*x,seg=4,junta=14,cai=.1)
        m=int(2600*FR**.8)+40;g=rng.uniform(-1.7,1.7,m);h_=rng.random(m);o=np.stack([np.sin(g),0*g,np.cos(g)],1);p=np.stack([np.sin(g)*(.088+.030*h_),.905-.060*h_,.022+np.cos(g)*(.082+.026*h_)],1);W=np.zeros((m,NJ));W[:,2]=ss(.6,.0,h_)*.7;W[:,1]=1-W[:,2];mechas(p,nz(o+V([0,.3,0])),nz(o*.8+V([0,-1.,0])),.105*rng.uniform(.6,1.25,m),rng.uniform(.013,.021,m)*ESPES**.6,.40*rng.uniform(.5,1.4,m),pal(FO1,rng.random(m)),pal(FO2,rng.random(m)),W,.9+.15*rng.random(m),seg=4,junta=16,cai=.1,sol=.12)
        # tufos ao longo da cauda e chama na ponta
        m=int(1500*FR**.8)+40;t=rng.uniform(.02,.80,m);C_=CT(t);T_=nz(CT(t,1)[:,:3]);up=nz(np.cross(T_,V([1.,0,0])));up*=np.sign(up@V([0,1,-.7]))[:,None];xx=rng.normal(0,.30,m);p=C_[:,:3]+up*(C_[:,3]*.93)[:,None]+np.stack([xx*C_[:,3],0*t,0*t],1);mechas(p,up,nz(up*.55+T_),.135*(1-.35*t)*rng.uniform(.6,1.2,m),.0190*ESPES**.6+0*t,.45+0*t,pal(FO1,rng.random(m)),pal(FO2,rng.random(m)),pesos(p),.95+0*t,seg=4,junta=14,cai=.0)
        m=int(1700*FR**.8)+60;o=nz(rng.normal(size=(m,3)));p=fim_+o*.022-td*.12*rng.random(m)[:,None];mechas(p,o,nz(td*1.2+o*.45+V([0,.35,.1])),.350*rng.uniform(.45,1.15,m),.027*ESPES**.6+0*p[:,0],.2+0*p[:,0],pal(FO1,rng.random(m)),pal(FO2,rng.random(m)),osso(14,m),1+0*p[:,0],seg=4,junta=16,cai=-.15)
        for k in range(9):a=k*.70;chama(fim_-td*(.03+.05*rng.random())+V([np.sin(a),0,np.cos(a)])*.022,nz(td+V([np.sin(a)*.42,.45,np.cos(a)*.42-.10])),.33*rng.uniform(.6,1.25),.036,14,2,('e05a12','ff8c1e','ffc84a','ffe890','ffb040'))
        for sx in(-1,1):
            b5=BR_[sx][1];a,b=JW[b5],esp(MAO,sx);veste(a,b,.30,.86,0,360,.016,c_metal(OUR),b5,nu=15,nv=27,rmax=.085,borda=.007,on=lambda u,v:.006*np.sin(np.pi*np.mod(u*3,1))**2)
            for k in range(6):g=k*1.05;o=nz(V([sx*np.cos(g),.25*np.sin(g),np.sin(g)]));q=a*.62+b*.38+o*.046;lamina(nz(np.cross(o,a-b)),[q,q+o*.022+nz(a-b)*.030,q+o*.030+nz(a-b)*.082],.0130,b5,LAR,MD,.30)
            kn=JW[PN_[sx][1]];an_=esp(ANK,sx);veste(kn,an_,.55,.92,0,360,.012,c_metal(OUR),PN_[sx][1],nu=11,nv=25,rmax=.085,borda=.006)
        # asas brancas com dedos dourados
        for e_,sx in enumerate((-1,1)):
            E=lambda q:V(q,float)*V([sx,1,1]);A0=E((.070,.800,-.075));A1=E((.330,1.280,-.190));b0=15+2*e_;NOVOS.append((f'asa{e_}a',1,A0,'asa',(sx,0)));NOVOS.append((f'asa{e_}b',b0,A1,'asa',(sx,1)));wa=lambda X,b0=b0:(lambda t:np.outer(1-t,np.eye(NJ)[b0])+np.outer(t,np.eye(NJ)[b0+1]))(ss(.15,.35,np.abs(X[:,0])))
            PT=[E(q) for q in((.900,1.080,-.330),(.905,.690,-.370),(.730,.430,-.360),(.490,.350,-.310),(.250,.440,-.210))];AS_=('c9d2e6','eef1f8','fbf6ea','f6cf7c')
            MD.add(*tubo([A0-E((.02,.04,-.02)),A0,A0*.45+A1*.55+V([0,.0,.025]),A1],lambda u:.0300*(1-.45*u),lambda u,v,X:pal(('b8c4da','f2f4fa'),ruido(X,60.)),wa,20,13));MD.add(*tubo([A1,A1+E((.012,.060,.024)),A1+E((-.004,.120,.064))],con(.0155),lambda u,v,X:pal(OUR,.3+.7*u),b0+1,14,9))
            cur=lambda T_,u,k:np.outer(1-u,A1)+np.outer(u,T_)+np.outer(np.sin(np.pi*u)*(.085-.017*k),V([0,1,-.25]))
            for k,T_ in enumerate(PT):MD.add(*tubo([cur(T_,np.array([t]),k)[0] for t in(0,.33,.66,1)],lambda u:.0125*(1-.72*u)+.0008,lambda u,v,X:pal(OUR,.25+.6*u),wa,20,9))
            for k in range(5):
                Ta=PT[k];Tb=PT[k+1] if k<4 else None
                def f(u,v,k=k,Ta=Ta,Tb=Tb):
                    uu=u*(1-.20*np.sin(np.pi*v));a=cur(Ta,uu,k);b=cur(Tb,uu,k+1) if Tb is not None else np.outer(1-uu,A0)+np.outer(uu,A0+E((.0,-.30,-.03)));X=a*(1-v)[:,None]+b*v[:,None]-np.outer(np.sin(np.pi*v)*np.sin(np.pi*np.clip(u,0,1)*.8)*.032,V([0,.1,1]));vv=ss(.09,.02,np.abs(np.mod(v*3+.25*np.sin(u*9),1)-.5));g=pal(AS_,u**1.5+.12*(ruido(X,16.)-.5));return X,np.clip(g*(1-.16*vv)[:,None]*(.86+.20*ruido(X,60.)[:,None]),0,1)
                MB.add(*grade(f,19,11,wa,fech=False))
