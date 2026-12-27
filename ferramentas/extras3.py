# Noctivar e duendes: chapéu, arco, lâminas, barbatanas, armadura (roda dentro de extras2.py)
def _qe(ex,g):g=np.radians(g)/2;q=np.zeros(4);q['xyz'.index(ex)]=np.sin(g);q[3]=np.cos(g);return q
def _qm(a,b):x1,y1,z1,w1=a;x2,y2,z2,w2=b;return V([w1*x2+x1*w2+y1*z2-z1*y2,w1*y2-x1*z2+y1*w2+z1*x2,w1*z2+x1*y2-y1*x2+z1*w2,w1*w2-x1*x2-y1*y2-z1*z2])
def _mq(q):x,y,z,w=q;return V([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def _q2(a,b):a=nz(V(a,float));b=nz(V(b,float));q=np.append(np.cross(a,b),1+a@b);return q/np.linalg.norm(q)
if ESP=='zefirin':
    q1=_qm(_qe('y',-56.),_qe('x',-4.));R1=_mq(q1);H4,H5,H6,H7=JW[4],JW[5],JW[6],JW[7];M4=MAO*V([-1,1,1]);pos=lambda p:JW[1]+R1@(p-JW[1]);S6,S4=pos(H6),pos(H4)
    def _ik(H0,H1,Mm,S0,alvo_,polo):  # dois ossos: ombro, cotovelo, mão
        a_,b_=np.linalg.norm(H1-H0),np.linalg.norm(Mm-H1);D_=alvo_-S0;d_=min(np.linalg.norm(D_),(a_+b_)*.985);u_=nz(D_);co=np.clip((a_*a_+d_*d_-b_*b_)/(2*a_*d_),-1,1);po=V(polo,float);po=nz(po-u_*(po@u_));EL=S0+u_*a_*co+po*a_*np.sqrt(max(1-co*co,0));FM=S0+u_*d_
        qa=_q2(H1-H0,R1.T@(EL-S0));Ra=_mq(qa);qb=_q2(Mm-H1,Ra.T@R1.T@(FM-EL));return qa,qb,R1@Ra@_mq(qb),FM,EL
    FR_=R1@V([0,0,1.]);AD=nz(V([-.04,.03,1.]));ALV=(S6+S4)/2+FR_*.118+V([0,.018,0])  # corda puxada: na frente do peito, sob o queixo
    c_=ALV-S6;L_=-(c_@AD)+np.sqrt(max((c_@AD)**2-c_@c_+(.97*(np.linalg.norm(H7-H6)+np.linalg.norm(MAO-H7)))**2,0));HB=ALV+AD*L_
    q6,q7,RG,HB,_e=_ik(H6,H7,MAO,S6,HB,(.6,-.8,0));q4,q5,_r,FM,EL=_ik(H4,H5,M4,S4,ALV-AD*.012+FR_*.008,(-.9,.25,-.8));PUXA=L_+.032*gb;DARC=RG.T@AD;UPB=RG.T@nz(V([-1.0,1,0]));print('arco',S4,S6,'mao',FM,'alvo',ALV,'cot',EL,'puxa',PUXA)
    PZF={1:q1,2:_qm(_qe('y',58.),_qe('x',4.)),4:q4,5:q5,6:q6,7:q7,8:_qm(_qe('z',-8.),_qe('x',16.)),9:_qe('x',62.),10:_qm(_qe('z',13.),_qe('x',-24.)),11:_qe('x',16.)}
GE=Pc();BZ=Pc();um=lambda W:(lambda X:np.tile(W,(len(X),1)))
def quad(a,b,t):W=np.zeros(NJ);W[a]=1-t;W[b]+=t;return W
def pcad(X):  # cauda: ossos 12-14
    d=[np.linalg.norm(X-JW[k],axis=1) for k in(1,12,13,14)];z=-X[:,2];W=np.zeros((len(X),NJ));a=ss(.06,.13,z);b=ss(.17,.27,z);c=ss(.30,.44,z);W[:,1]=1-a;W[:,12]=a*(1-b);W[:,13]=a*b*(1-c);W[:,14]=a*b*c;return W
def membrana(b,pts,W,cs_,rec=.24,raio=.006,crc=None,nu=11,nv=9,bar=0.):
    b=V(b,float);pts=[V(q,float) for q in pts];cn=pts[len(pts)//2]-b;nn=nz(np.cross(pts[0]-b,pts[-1]-b))
    for q in pts:MD.add(*tubo([b,b*.5+q*.5+nn*bar,q],lambda u:raio*(1-.80*u)+.0004,(lambda u,v,X:pal(crc or cs_[:2],u)),W,10,7))
    for q0,q1 in zip(pts[:-1],pts[1:]):
        def f(u,v):
            uu=u*(1-rec*np.sin(np.pi*v));m=q0*(1-v)[:,None]+q1*v[:,None];X=b*(1-uu)[:,None]+m*uu[:,None]+np.outer(np.sin(np.pi*uu)*bar,nn);g=pal(cs_,u**1.2+.10*(ruido(X,30.)-.5));st=.5+.5*np.cos((v*4)*2*np.pi);return X,np.clip(g*(.84+.22*st)[:,None]*(.88+.2*ruido(X,70.)[:,None]),0,1)
        MB.add(*grade(f,nu,nv,W,fech=False))
def facetas(F_,W):  # faces planas, cada uma com seu brilho: F_ = [(pontos, cores)]
    P_=np.concatenate([V(p) for p,_ in F_]);C_=np.clip(np.concatenate([V(c) for _,c in F_]),0,1);N_=[];I_=[];o=0;cg=P_.mean(0)
    for p,_ in F_:
        p=V(p);n=nz(np.cross(p[1]-p[0],p[2]-p[0]));t=[(o,o+a,o+a+1) for a in range(1,len(p)-1)]
        if n@(p.mean(0)-cg)<0:n=-n;t=[(a,c,b) for a,b,c in t]
        N_+=[n]*len(p);I_+=t;o+=len(p)
    GE.add(P_,V(N_),C_,W(P_) if callable(W) else osso(W,len(P_)) if np.isscalar(W) else np.tile(W,(len(P_),1)),V(I_))
def joia(c,nn,r_,W,cs_=('2c0c78','6a22cc','c48cff'),al=1.35):
    c=V(c,float);nn=nz(V(nn,float));a=nz(np.cross([0,1,0],nn));b=np.cross(nn,a);q=lambda g,r,h:c+(a*np.cos(g)+b*np.sin(g)*al)*r*r_+nn*h*r_;T=[pal(cs_,np.array([x]))[0] for x in(0,.35,.62,1.)];F_=[];h=np.pi/2
    F_.append(([q(k*h,.46,.62) for k in range(4)],[T[3],T[2],T[1],T[3]]))
    for k in range(4):
        g,g2=k*h,(k+1)*h;b_=(1.15,.72,.60,.92)[k];F_.append(([q(g,1,.12),q(g2,1,.12),q(g2,.46,.62),q(g,.46,.62)],[T[1]*b_,T[1]*b_*.9,T[2]*b_,T[2]*b_*1.1]));F_.append(([q(g,1,.12),q(g2,1,.12),q(g2,.9,-.35),q(g,.9,-.35)],[T[0]*b_]*4))
    facetas(F_,W)
def cristal(b,dr,L_,r_,W,cs_=('3a1a90','8a48e0','d8b8ff')):
    b=V(b,float);dr=nz(V(dr,float));a=nz(np.cross(dr,V([.3,.2,.9])));c=np.cross(dr,a);n=6;w0=rng.random()*6;ir=rng.uniform(.82,1.18,n);tp=b+dr*L_+a*r_*rng.normal(0,.25)+c*r_*rng.normal(0,.25);T=lambda x:pal(cs_,np.array([x]))[0];h=rng.uniform(.56,.74,n);F_=[]
    p=lambda k,r,t:b+dr*L_*t+(a*np.cos(w0+k*2*np.pi/n)+c*np.sin(w0+k*2*np.pi/n))*r_*r*ir[k%n]
    for k in range(n):
        q=(k+1)%n;l=rng.uniform(.55,1.25);F_.append(([p(k,.78,0),p(q,.78,0),p(q,1.,h[q]),p(k,1.,h[k])],[T(.02)*.7*l,T(.02)*.7*l,T(.52)*l,T(.45)*l]));l=rng.uniform(.75,1.35);F_.append(([p(k,1.,h[k]),p(q,1.,h[q]),tp],[T(.50)*l,T(.58)*l,T(.95)*l]))
    facetas(F_,W)
def lamina(m0,pts,larg,W,cs_,alvo,fino=.22):
    cl_=CubicSpline(np.linspace(0,1,len(pts)),V(pts))
    def f(u,v):
        X=cl_(u);tg=nz(cl_(u,1));nn=nz(np.cross(tg,m0));lt=np.cross(nn,tg);ph=v*2*np.pi;c9,s9=np.cos(ph),np.sin(ph);w=larg*np.maximum(np.sin(np.pi*np.clip(.14+.86*u,0,1)),0)**.6*(1-.045*np.abs(np.sin(u*37)*np.sin(u*19))*(np.abs(c9)>.7))+.0004;Y=X+(np.sign(c9)*np.abs(c9)**.8*w)[:,None]*lt+(s9*np.abs(s9)**.4*w*fino*1.08*(1-.38*ss(.34,.0,np.abs(c9))))[:,None]*nn
        fb=.5*ruido(Y,95.)+.5*ruido(np.stack([u*5,c9*10,0*u],1),1.8,5.);g=pal(cs_,np.clip(.10+.62*np.abs(c9)**1.8*ss(0,.25,u)+.55*(fb-.5)+.22*u,0,1));g=g*(1-.42*ss(.20,.05,np.abs(c9))*ss(.05,.14,u)*ss(.94,.78,u))[:,None];e=ss(.86,.97,np.abs(c9));return Y,np.clip(g*(1-.45*e)[:,None]+hx(cs_[-1])*(.45*e)[:,None],0,1)
    alvo.add(*grade(f,56 if DET>.9 else 32 if DET>.6 else 24,29 if DET>.9 else 19 if DET>.6 else 15,W))
def anel(c,dr,ax,W,r_=.008,cs_=('6a4426','b88848','e0b870')):
    c=V(c,float);dr=nz(V(dr,float));a=nz(np.cross(dr,V([.1,.2,1.])));b=np.cross(dr,a);t=np.linspace(0,2*np.pi,17);MD.add(*tubo([c+(a*np.cos(g)+b*np.sin(g))*ax for g in t],lambda u:r_+0*u,lambda u,v,X:pal(cs_,ruido(X,60.))*(.7+.5*np.abs(np.cos(v*6.28)))[:,None],W,30,9))
def placa(c,nn,up,l,w,W,cs_=('5a3a20','a87840','e0b468'),cv=.5):
    nn=nz(V(nn,float));c=V(c,float)+nn*.011;up=nz(V(up,float)-nn*(V(up,float)@nn));lt=np.cross(up,nn)
    def f(u,v):x=v*2-1;y=u*2-1;k=np.sqrt(np.clip(1-(y*.72)**2,0,1));X=c+np.outer(y*l,up)+np.outer(x*w*k,lt)+np.outer(-(x*x)*w*cv-(y*y)*l*.18+.004*np.cos(y*9),nn);g=pal(cs_,ruido(X,45.));bd=np.maximum(ss(.80,.95,np.abs(x)),ss(.84,.96,np.abs(y)));return X,np.clip(g*(1-bd[:,None]*.2)+hx(cs_[2])*(bd*.35)[:,None],0,1)
    MB.add(*grade(f,11,11,W,fech=False))
esp=lambda q,sx:V(q,float)*V([sx,1,1]);hd=lambda x,sx=1:Tf(V(x,float)*V([sx,1,1]))
BR_={-1:(4,5),1:(6,7)};PN_={-1:(8,9),1:(10,11)}
# unhas
for sx in(-1,1):
    CGA=2.1 if ESP=='albadrag' else 1.5 if ESP=='calanguix' else 1.;c_=('a8691a','ffdf90') if ESP=='albadrag' else ('b89a68','f6e6bc') if ESP=='calanguix' else ('d8ccb0','f4ead2') if ESP not in('nerebin','marelis') else ('9ad0d0','e8fbf8')
    for x,z in () if ESP=='calangui' or LIV else ((-.030,.082),(-.010,.096),(.012,.094),(.032,.078)) if GOB else ((-.026,.084),(.001,.098),(.028,.082)):a=V([sx*(ANK[0]+.004+x*M_['gp_']),.020,ANK[2]+z*M_['gp_']+.020]);GR.add(*tubo([a-V([0,0,.004*CGA]),a+V([0,.002*(CGA-1),.013*CGA]),a+V([0,-.012*min(CGA,1.45),.021*CGA])],con(.0058*M_['gp_']*(.55+.45*CGA)),gr(*c_),PN_[sx][1],8,7))
    dm=nz(MAO-JW[7]);lt=nz(np.cross(dm,V([0,0,1.])));ft=np.cross(lt,dm)
    for a_,b_,l in() if ESP in PUNHO or ESP=='calangui' or LIV else ((-.62,.55,.062),(-.20,.70,.074),(.22,.66,.072),(.62,.45,.062)):
        dd=dm*.80+ft*.30+lt*a_*.30;t_=MAO+(lt*a_*.024+ft*b_*.012)*gb+dd*l*gb;GR.add(*tubo([esp(t_-nz(dd)*.004,sx),esp(t_+nz(dd)*.008*CGA,sx),esp(t_+nz(dd)*.018*CGA+ft*.005*CGA,sx)],con(.0052*gb*(.55+.45*CGA)*(1.35 if not GOB else 1)),gr(*c_),BR_[sx][1],8,7))
def gola(cg,rx,rz,esp_,l,cores0,cores1,m,larg=(.011,.018),tras=1.,W2=None):
    m=int(m*FR**.75)+20;g=rng.random(m)*2*np.pi;h_=rng.random(m);o=np.stack([np.sin(g),0*g,np.cos(g)],1);p=V(cg)+o*V([rx,0,rz])+np.stack([0*g,esp_*(.6-h_),0*g],1);nn=nz(o+V([0,.35,0]));al=rng.uniform(.6,1.25,m);W=np.zeros((m,NJ));W[:,2]=ss(.7,.1,h_);W[:,1]=1-W[:,2];at_=ss(.2,-.7,o[:,2])
    d=nz(o*.95+V([0,-1.,0])*(.85-1.05*at_)[:,None]+V([0,0,-.45])*at_[:,None]);mechas(p,nn,d,l*(1+tras*at_)*al,rng.uniform(*larg,m)*ESPES**.7,.45*rng.uniform(.6,1.4,m),pal(cores0,rng.random(m)),pal(cores1,rng.random(m)),W,.85+.2*rng.random(m),seg=4,junta=15,cai=.10,sol=.13)
if GOB and not RL:
    joia(hd((0,.768,.468)),(0,.35,1),.0205*KH,2)
    for sx in(-1,1):  # dentes
        PC_=GR;PC_.add(*tubo([hd((.022,.640,.497),sx),hd((.0225,.632,.500),sx),hd((.022,.622,.499),sx)],con(.0042*KH),gr('d9c08a','fffaf0'),2,8,7));PC_.add(*tubo([hd((.034,.628,.484),sx),hd((.0345,.637,.487),sx),hd((.034,.645,.485),sx)],con(.0040*KH),gr('d9c08a','fffaf0'),3,8,7))
LMC=('6a3a90','b884cc','f0d6f0')
def chapeu(y0,R_,cs_,az=0.,ax=15.,npt=34,ach=1.,ponta_=1.,desl=(0,0),fr_=None):  # cogumelo: tampa redonda, ponta enrolada, aba com lamelas
    c0_=V([desl[0],y0,.338+desl[1]]);rng2=np.random.default_rng(3);RT=(rot('z',az)@rot('x',-ax));RT=RT if (RT@V([0,0,1.]))[1]>0 else rot('z',az)@rot('x',ax)
    U_=[0,.05,.11,.18,.27,.40,.55,.70,.84,.94,1.];q=ponta_
    CX=CubicSpline(U_,V([(.62,.50,-.30),(.735,.56,-.33),(.74,.70,-.32),(.60,.80,-.26),(.38,.775,-.17),(.16,.665,-.07),(.05,.51,-.02),(.01,.335,0),(0,.165,0),(0,.045,0),(0,-.03,0)])*V([q,ach,q])*R_)
    RA_=CubicSpline(U_,V([.002,.040,.075,.125,.235,.440,.655,.830,.945,.990,.985])*R_);TL=CubicSpline(U_,[165,140,85,48,28,9,2,0,0,0,0])
    def ab(u,v):
        g=v*2*np.pi;b=np.radians(TL(u))*q;r_=np.maximum(RA_(u),.0004)*(1+.040*np.sin(g*3+1)*u*u);x=np.sin(g)*r_;z=np.cos(g)*r_*.97;C_=CX(u);ez=V([.42,0,1.]);ez=nz(ez);e1=nz(V([1.,0,-.42]));p_=x*e1[0]+z*e1[2];w_=x*ez[0]+z*ez[2]
        return C_+np.outer(p_*np.cos(b),e1)+np.outer(w_,ez)+np.outer(-p_*np.sin(b)+.055*R_*np.sin(g*2+.6)*u**3,V([0,1.,0]))
    PT_=[]
    for k in range(500):
        u=np.array([rng2.uniform(.24,.93)]);v=np.array([rng2.random()]);r_=rng2.uniform(.036,.105)*R_*(.6+.4*u[0]);x=ab(u,v)[0]
        if len(PT_)>=npt or any(np.linalg.norm(x-y)<r_+q_+.045*R_ for y,q_ in PT_):continue
        PT_.append((x,r_))
    def f(u,v):
        X=ab(u,v);n=ruido(X,22./R_*.2);fb=ruido(np.stack([np.sin(v*2*np.pi)*46,np.cos(v*2*np.pi)*46,u*7],1),1.);g=pal(cs_,.10+.42*n+.30*ss(.95,.2,u)+.22*fb)*(.70+.30*ruido(X,120.)+.26*fb)[:,None];g*=(1-.55*ss(.05,.0,np.abs(ruido(X,9./R_*.4,5.)-.5)))[:,None]*.35+.65;g*=(1-.42*ss(.90,1.,u))[:,None]
        for y,r_ in PT_:
            d=np.linalg.norm(X-y,axis=1)/r_*(1+.16*(ruido(X,60.,3.)-.5));w=ss(1.05,.88,d);h=ss(1.45,1.0,d)*(1-w);g=g*(1-.45*h)[:,None];g=g*(1-w)[:,None]+pal(('9a98ee','cfe0ff','ffffff'),ss(1.,.2,d)*.9)*(.86+.2*ruido(X,150.)[:,None])*w[:,None]
        return Tf(c0_+X@RT.T),np.clip(g,0,1)
    MD.add(*grade(f,41 if DET>.5 else 26,61 if DET>.5 else 45,2))
    def lm(u,v):  # lamelas por baixo, da borda até a testa
        A=ab(np.ones_like(u),v);w=np.cos(v*2*np.pi*30);t=1-u*.50;h=-.020*np.sin(np.pi*u*.5)-.075*u;X=A*V([1,0,1])*t[:,None]+np.outer(A[:,1]*(1-u)+h*R_*2.+.028*R_*w*np.sin(np.pi*np.clip(u*.92+.04,0,1)),V([0,1.,0]));return Tf(c0_+X@RT.T),pal(globals().get('LMC',('6a3a90','b884cc','f0d6f0')),.5+.5*w)*(1-.35*u)[:,None]
    MB.add(*grade(lm,7,151 if DET>.5 else 121,2,fech=False))
def arco(sx,ang0,esc,cs_g,brilho_,puxa=None,dfl=None):
    b=BR_[sx][1];m0=esp(MAO,sx);d=nz(m0-JW[b]) if dfl is None else dfl;up=ang0;up=nz(V(up,float)-d*(V(up,float)@d));h=m0+d*.032*gb
    puxa=puxa or .215*esc;ic=NJ-1;fl_=NJ-2;NO_=h-d*(puxa if brilho_ else .040*esc)
    ex_=dict(d=[float(x) for x in d],puxa=float(.20*esc),folga=float(puxa-.040*esc));NOVOS.append(('flecha',b,NO_,'flecha',ex_));NOVOS.append(('corda',b,NO_,'corda',0))
    for s_ in(1,-1):
        def WC(X,s_=s_):c=np.clip((X-NO_)@(up*s_)/(.40*esc),0,1);W=np.zeros((len(X),NJ));W[:,b]=c;W[:,ic]=1-c;return W
        P_=[h,h+up*s_*.10*esc+d*.030*esc,h+up*s_*.22*esc+d*.022*esc,h+up*s_*.33*esc-d*.045*esc,h+up*s_*.40*esc-d*.030*esc,h+up*s_*.43*esc+d*.010*esc];MD.add(*tubo(P_,lambda u:(.0150-.0095*u)*esc*(1+.16*np.sin(u*34)),lambda u,v,X:pal(cs_g,ruido(X*1.,60.)),b,30,11))
        lat=np.cross(d,up);MD.add(*tubo([P_[1]+lat*.016*esc*np.cos(k)+(d*np.sin(k))*.016*esc+up*s_*(k*.011)*esc for k in np.linspace(0,11,14)],lambda u:.0042*esc+0*u,lambda u,v,X:pal(cs_g,ruido(X,40.)),b,40,7))
        joia(P_[2]+d*.012*esc,d,.013*esc,b)
        FG.add(*tubo([P_[4],P_[4]*.5+NO_*.5,NO_],lambda u:.0029*esc+0*u,lambda u,v,X:pal(('9a5cf8','e0c0ff'),u),WC,8,7))
    if 1:
        a=NO_;z_=a+d*(puxa+.155*esc);FG.add(*tubo([a,a*.5+z_*.5,z_],lambda u:.0048*esc+0*u,lambda u,v,X:pal(('8a48f0','f0e0ff'),u),fl_,10,7))
        for g in range(4):o=up*np.cos(g*np.pi/2)+np.cross(d,up)*np.sin(g*np.pi/2);FG.add(*tubo([z_+d*.060*esc,z_+o*.030*esc,z_-d*.020*esc+o*.042*esc],lambda u:.0105*esc*np.sin(np.pi*np.clip(.12+.8*u,0,1))+.0004,lambda u,v,X:pal(('e8d0ff','8a40f0'),u),fl_,10,7))
PZN={}
ROXO=('3c1a6a','5a2a98','7a48b8')
if ESP=='zorbin':
    chapeu(.808,.212,ROXO,-5,11,34,1.34,1.05)
    o=esp(MAO,-1)+nz(esp(MAO,-1)-JW[5])*.085+V([0,.075,.035]);FG.add(*esf(o,(.040,)*3,lambda X,q:pal(('6a24d8','b070ff','f4e6ff'),ruido(X,34.)*.9+.25*q[:,1]),5,17,21))
    for k in range(7):a=k*.9;chama(o+V([np.sin(a)*.028,.012,np.cos(a)*.028]),(np.sin(a)*.6,1,np.cos(a)*.6),.062,.0135,5,1,('5a1cc8','9a58f8','d8b0ff','a868f8','6a2ad8'))
    FG.add(*esf(esp(MAO,1)+V([.075,.085,-.01]),(.0165,)*3,lambda X,q:pal(('6a24d8','c090ff','f4e6ff'),ruido(X,60.)+.2*q[:,1]),7,9,11))
    FG.add(*esf(esp(MAO,1)+V([.045,.135,-.01]),(.0290,)*3,lambda X,q:pal(('6a24d8','c090ff','f4e6ff'),ruido(X,60.)+.2*q[:,1]),7,11,13))
if ESP=='zefirin':
    chapeu(.808,.186,ROXO,-6,11,34,1.30,1.05);arco(1,UPB,.95,('4a2c18','8a5a34','b88458'),1,PUXA,DARC)
    qv=V([-.045,.430,-.085]);qd=nz(V([-.35,.9,-.18]));MD.add(*tubo([qv,qv+qd*.09,qv+qd*.185],lambda u:.0300+.004*u,lambda u,v,X:pal(('4a2c1c','7a4c2c','a06c40'),ruido(X,50.))*(.75+.4*ss(.1,.04,np.abs(np.mod(u*3,1)-.5)))[:,None],1,16,17))
    for k in range(6):
        a=k*1.05;b=qv+qd*.165+V([np.cos(a),0,np.sin(a)])*.015;MD.add(*tubo([b,b+qd*.045,b+qd*.09],lambda u:.0026+0*u,lambda u,v,X:pal(('8a6a48','c0a070'),u),1,5,7))
        for g in(0,2.1,4.2):folha(b+qd*.055,qd+V([np.cos(g),0,np.sin(g)])*.25,V([np.sin(g),.1,np.cos(g)]),.050,.0115,('4a78e8','8ac8ff','d8f4ff'),osso(1,1)[0],cv=.02,dobra=.1,nu=6,nv=5)
    MD.add(*tubo([V([-.060,.555,-.030]),V([-.020,.545,.055]),V([.035,.470,.066]),V([.066,.410,.020]),V([.02,.400,-.075]),V([-.050,.470,-.075])],lambda u:.0068+0*u,lambda u,v,X:pal(('4a2c1c','7a4c2c'),ruido(X,50.)),1,40,7))
if ESP=='aerolin':
    chapeu(.804,.222,('28206c','3c4ab8','6a3ab8'),7,13,12,.62,.25);chapeu(.885,.140,('3a2488','5a3ac0','8a50d0'),-10,6,8,.72,.6,(.030,-.020))
    for k in range(18):a=rng.random()*6.28;t=rng.uniform(.45,.80);b=hd((np.sin(a)*.180*t,.812+.135*np.sqrt(1-t*t)-.020+.035*np.cos(a)*t,.338+np.cos(a)*.180*t));cristal(b,(np.sin(a)*t*.8+rng.normal(0,.2),1,np.cos(a)*t*.8),rng.uniform(.045,.115)*(1.2-t*.5),rng.uniform(.010,.019),2,[('3a1a90','8a48e0','d8b8ff'),('1a5ab0','48a8f0','d0f8ff')][k%2])
    gola((0,.745,.020),.075,.070,.050,.062,('1c2470','2c3a98'),('3a4ac0','6a4ad0'),1500,(.009,.014),.6)
    # barba
    m=int(1500*FR**.8)+20;p=hd((0,0,0))+0*np.zeros((m,3));x=rng.uniform(-.045,.045,m);p=Tf(np.stack([x,.606-.012*np.cos(x*30)+rng.normal(0,.006,m),.470-6*x*x+rng.normal(0,.004,m)],1));nn=nz(np.stack([x*8,0*x-.3,1+0*x],1));mechas(p,nn,nz(np.stack([x*3,0*x-1.,.25+0*x],1)),rng.uniform(.060,.120,m)*(1-8*np.abs(x)),.0085*ESPES**.7+0*x,.12+0*x,pal(('1c2a70','2c50a0'),rng.random(m)),pal(('3a78d0','6ab8e8'),rng.random(m)),osso(3,m)*.7+osso(2,m)*.3,1+0*x,seg=3)
    for sx in(-1,1):
        b4,b5=BR_[sx];s0=esp((xo,yo,.01),sx)
        for k in range(9):d=V([sx*rng.uniform(.2,1.),rng.uniform(.35,1.),rng.normal(0,.45)]);cristal(s0+nz(d)*.030,d,rng.uniform(.050,.095),rng.uniform(.012,.020),b4,[('3a1a90','8a48e0','d8b8ff'),('5a2ab8','a868f0','f0dcff')][k%2])
        a,b=JW[b5],esp(MAO,sx)
        for t in(.45,.62,.80):anel(a*(1-t)+b*t,b-a,.0285,b5,.0062,('2a5a8a','48a8c8','a8ecf0'))
        for k in range(5):o=V([sx*rng.uniform(.3,1),rng.uniform(-.2,.5),rng.normal(0,.6)]);cristal(a*.45+b*.55+nz(o)*.020,o+nz(a-b)*.8,.050,.0105,b5)
        anel(esp((ANK[0],.105,ANK[2]),sx),(0,1,0),.034,PN_[sx][1],.0065);anel(esp((ANK[0],.122,ANK[2]+.004),sx),(0,1,0.),.034,PN_[sx][1],.0055)
    anel((0,.515,.004),(0,1,0),.088,1,.0085);joia((0,.512,.085),(0,0,1),.022,1)
    for k in range(int(26+14*(DET>.5))):  # manto de penas nos ombros e costas
        g=np.pi+rng.uniform(-1.9,1.9);o=V([np.sin(g),0,np.cos(g)]);c_=k%3;b=V([0,.765-.035*c_,-.005])+o*V([.105+.022*c_,0,.075+.012*c_]);folha(b,o*.55+V([0,-1,0]),o+V([0,.35,0]),rng.uniform(.11,.17)+.03*c_,rng.uniform(.020,.028),[('1c2060','3a3ca8','5aa8e0'),('2c1a68','5a30a0','9a68d8'),('1a4a80','2a80b8','9ae4f0')][k%3],1,cv=-.14,dobra=.15)
    for x,l in((-.034,.10),(.0,.15),(.030,.115)):  # pingentes do cinto
        MD.add(*tubo([V([x,.508,.086]),V([x*1.1,.508-l*.5,.100]),V([x*1.15,.508-l,.098])],lambda u:.0034+0*u,lambda u,v,X:pal(('6a4426','c89850'),.5+.5*np.sin(u*50)),1,14,6));cristal(V([x*1.15,.512-l,.098]),(0,-1,.05),.050,.0115,1)
    placa((0,.640,.080),(0,.25,1),(0,1,0),.0,.0,1) if 0 else joia((0,.668,.098),(0,.25,1),.017,1)
    for q_,r_ in(((-.300,1.02,.06),.038),((.340,1.06,-.02),.046),((.360,.60,.10),.022),((-.330,.70,.02),.020)):FG.add(*esf(V(q_),(r_,)*3,lambda X,q:pal(('2a2aa8','4a7af0','a8d0ff','f4fcff'),ruido(X,40.)*.85+.22*q[:,1]),2 if q_[1]>.9 else 1,13,17))
    # saiote de penas e tiras
    for k in range(int(40+22*(DET>.5))):
        g=rng.random()*2*np.pi;o=V([np.sin(g),0,np.cos(g)]);b=V([0,.505,.002])+o*V([.078,0,.070]);l=rng.uniform(.14,.27);sd_=1 if o[0]>0 else -1;W=quad(1,PN_[sd_][0],.45*min(1,abs(o[0])*1.4));folha(b,o*.28+V([0,-1,0]),o,l,rng.uniform(.018,.028),[('1c2060','3a3ca8','6a58d0'),('2c1a68','5a30a0','8a58c8'),('1a4a80','2a80b8','7ad0e0')][k%3],W,cv=-.10,dobra=.15)
    arco(-1,(0,1,.25),1.12,('3a2430','6a4a5a','9a78a0'),0)
    for k in range(12):
        m0=esp(MAO,-1);d=nz(m0-JW[5]);up=V([0,1,.25]);up=nz(up-d*(up@d));s_=1 if k%2 else -1;t=rng.uniform(.10,.36);cristal(m0+d*.035+up*s_*t+d*(.03 if t<.25 else -.02),V([rng.normal(0,.5),s_*.3,1.])*1.,rng.uniform(.04,.08),.0115,5,[('3a1a90','8a48e0','d8b8ff'),('1a5ab0','48a8f0','d0f8ff')][k%2])
    # cauda de penas
    for k in range(7):
        x=(k-3)/3;b=V([x*.030,.470,-.070]);dr=V([x*.55,-.75+.18*abs(x),-.75]);folha(b,dr,(0,.6,-.8),.44-.08*abs(x),.030,('2a2070','4a48c0','3a98e0','b0f4fc'),quad(12,13,.55),cv=-.28,dobra=.12,nu=13,nv=7)
if ESP=='nerebin':
    AG=('0f5a78','1c8fb0','4a6ad8','8a58d8')
    for sx in(-1,1):
        b4,b5=BR_[sx];e0=hd((.112,.712,.335),sx);TI=[hd(q,sx) for q in((.225,.862,.300),(.270,.815,.285),(.262,.745,.282),(.222,.690,.290),(.165,.655,.310))];membrana(e0,TI,2,AG,.20,.0068*KH,('0f4a5a','2a9aa8'),bar=.012)
        a,b=JW[b5],esp(MAO,sx);m0=a*.55+b*.45;membrana(m0,[a+V([sx*.055,.060,-.075]),a+V([sx*.085,.005,-.085]),a*.6+b*.4+V([sx*.085,-.040,-.070]),b*.8+a*.2+V([sx*.050,-.045,-.035])],b5,AG,.22,.0045)
        kn=JW[PN_[sx][1]];membrana(kn+V([0,-.02,-.015]),[kn+V([sx*.030,.030,-.085]),kn+V([sx*.045,-.035,-.095]),kn+V([sx*.030,-.085,-.075])],PN_[sx][1],AG,.22,.0042)
        # adaga de coral
        d=nz(b-a);co_=lambda u,v,X:pal(('b86a6a','e8a49a','f8d8cc'),ruido(X,70.));c0_=b+d*.018;q_l=V([sx*.35,-.25,1.]);q_l=nz(q_l)
        MD.add(*tubo([c0_-q_l*.055,c0_,c0_+q_l*.055],lambda u:.0115*(1+.18*np.sin(u*26)),co_,b5,14,11))
        for k in range(5):r0=c0_+q_l*(.030+.006*k);o=nz(rng.normal(size=3)+V([sx*.3,.5,0]));MD.add(*tubo([r0,r0+o*.022,r0+o*.040+V([0,.008,0])],lambda u:.0062*(1-.7*u),co_,b5,8,7))
        lamina(V([sx*1.,0,.1]),[c0_+q_l*.040,c0_+q_l*.12+V([sx*.012,-.018,0]),c0_+q_l*.20+V([sx*.012,-.060,0]),c0_+q_l*.245+V([0,-.125,0]),c0_+q_l*.235+V([-sx*.010,-.185,0])],.0200,b5,('7a98a8','d0e4ea','fafeff'),GR)
    # tentáculos na cabeça
    for k in range(9):
        a=(k-4)*.32+rng.normal(0,.08);b=hd((np.sin(a)*.020,.826,.345));l=rng.uniform(.16,.25);s_=rng.choice([-1,1]);d=V([np.sin(a)*.65,1.,-.25+rng.normal(0,.15)]);MD.add(*tubo([b,b+d*l*.35,b+d*l*.7+V([s_*.03,0,-.03]),b+d*l*.95+V([s_*.075,-.012,-.075])],lambda u:.0145*(1-u)**.7+.0012,lambda u,v,X:pal(('146a80','2a9ad0','5a6ae0','9a7af0'),u),2,20,9))
    # cauda de peixe
    tc=CubicSpline(np.linspace(0,1,5),V([(0,yq+.05,-.030),(0,yq-.03,-.150),(.05,yq-.135,-.270),(.13,yq-.110,-.390),(.17,yq+.020,-.455)]));MD.add(*tubo([tc(t) for t in np.linspace(0,1,9)],lambda u:.046*(1-u)**.75+.010,lambda u,v,X:pal(('176f80','2488a0','2a5ab0'),u+.3*(ruido(X,40.)-.5))*(.8+.35*np.abs(np.sin(u*60+np.cos(v*6.28*3)*1.5)))[:,None],pcad,34,17))
    e=tc(1.);t=nz(tc(1.,1));membrana(e-t*.02,[e+V([-.150,.135,-.010]),e+V([-.075,.215,-.050]),e+V([.020,.235,-.070]),e+V([.110,.200,-.060]),e+V([.175,.105,-.030])],pcad,AG,.26,.0060,('0f4a6a','2a8ac0'),bar=.02,nu=15)
    membrana(V([0,ym+.02,-.055]),[V([0,yo+.06,-.150]),V([0,ym+.05,-.205]),V([0,ym-.03,-.190]),V([0,yq,-.150])],1,AG,.24,.0050)
    for q_,r_ in(((.275,.70,-.10),.020),((.315,.61,-.13),.026),((.270,.53,-.15),.015),((-.300,.50,.06),.018),((-.285,.42,.08),.012)):FG.add(*esf(V(q_),(r_,)*3,lambda X,q:pal(('1a5ab8','3a9ae8','a0e8ff','f4ffff'),.30+.35*q[:,1]+.25*q[:,2]),1,11,13))
if ESP=='noctivar':
    gola((0,.790,.010),.098,.090,.085,.125,('3a060c','741016'),('8e161a','c83426'),6500,(.012,.020),.75)
    # juba pela nuca
    jb=ar0*(w0>.4)*ss(.10,.05,np.abs(h0[:,0]))*ss(.34,.29,h0[:,2])*(h0[:,1]>.66)+1e-12;m=int(2200*FR**.8);p=amostra(jb,m);nn=norm(p);mechas(p,nn,nz(nn*.5+V([0,.25,-1.])),.150*rng.uniform(.6,1.25,m),rng.uniform(.011,.018,m)*ESPES**.7,.35*rng.uniform(.5,1.5,m),pal(('3a060c','741016'),rng.random(m)),pal(('8e161a','d03c28'),rng.random(m)),pesos(p),1+0*p[:,0],seg=4,junta=15,cai=.15,sol=.14)
    bj_=(w0>.5)*ss(.040,.006,np.linalg.norm(np.abs(h0)-V([.138,.640,.365]),axis=1)-.018)*ar0;m=int(800*FR)+20;p=amostra(bj_,m);nn=norm(p);cc=np.tile(hx(PAL[3]),(m,1));mechas(p,nn,nz(nn*.35+np.stack([np.sign(p[:,0])*.9,-.18+0*p[:,0],-.55+0*p[:,0]],1)),.048*rng.uniform(.6,1.25,m),.009*ESPES**.8+0*p[:,0],.30+0*p[:,0],cc*.88,np.clip(cc*1.1,0,1),pesos(p),1+0*p[:,0],seg=3)
    # cauda
    tc=CubicSpline(np.linspace(0,1,5),V([(0,.500,-.050),(0,.340,-.200),(.05,.150,-.330),(.16,.080,-.440),(.30,.130,-.480)]));MD.add(*tubo([tc(t) for t in np.linspace(0,1,9)],lambda u:.026*(1-u)**.8+.0035,lambda u,v,X:pal(('2c2068','46349a'),ruido(X,50.)),pcad,34,13))
    OR3=('5a3418','a8703a','e8b060')
    for sx in(-1,1):
        b4,b5=BR_[sx];b8,b9=PN_[sx];s0=esp((xo,yo,.01),sx);a,b=JW[b5],esp(MAO,sx);d=nz(b-a);dd=nz(a-s0)
        cm_=c_metal(OR3);kn=JW[b9];an_=esp(ANK,sx);hp_=JW[b8];ot=V([sx*1.,.25,.25])
        for t0_,t1_,o_ in((-.30,.18,.030),(.10,.44,.022),(.38,.66,.017)):t0_>=0 and veste(s0,a,t0_,t1_,-105,105,o_,cm_,b4,ref=(sx,.55,.1),nu=11,nv=25,rmax=.085,borda=.006)
        veste(a,b,.10,.90,-112,112,.018,cm_,b5,ref=V([sx*.9,.1,.5]),nu=17,nv=23,rmax=.07,borda=.006,on=lambda u,v:.007*np.sin(np.pi*np.mod(u*4,1))**2)
        for t in(.04,.93):anel(a*(1-t)+b*t,d,.036,b5,.0062,OR3)
        veste(hp_,kn,.42,.82,-95,95,.018,cm_,b8,ref=ot,nu=13,nv=21,rmax=.095,borda=.006);veste(kn+(kn-an_)*.16,an_,.0,.26,-85,85,.020,cm_,b9,ref=(0,.1,1),nu=11,nv=19,rmax=.075,borda=.006);veste(kn,an_,.30,.94,-100,100,.016,cm_,b9,ref=(0,.1,1),nu=17,nv=21,rmax=.07,borda=.006,on=lambda u,v:.005*np.sin(np.pi*np.mod(u*3,1))**2)
        c0_=b+d*.010;f_=nz(d+V([sx*.10,-.05,.30]));lamina(V([sx*.9,0,-.45]),[c0_-f_*.070,c0_+f_*.03+V([sx*.012,0,0]),c0_+f_*.17+V([sx*.034,-.005,.02]),c0_+f_*.30+V([sx*.030,-.030,.06]),c0_+f_*.405+V([-sx*.012,-.055,.12])],.0400,b5,('8a0c14','e0241e','ff8a70'),BZ,.20)
        placa(c0_-f_*.045+V([sx*.016,0,.012]),(sx*.8,.1,.6),f_,.046,.034,b5,OR3)
    veste((0,.47,0),(0,.62,0),.10,1.,-78,78,.016,c_faixa(OR3,5.,0.),1,nu=26,nv=31,rmax=.15,on=lambda u,v:.007*np.sin(np.pi*np.mod(u*5,1))**.6);veste((0,.45,0),(0,.54,0),.20,.72,0,360,.021,c_metal(OR3),1,nu=11,nv=41,rmax=.16,borda=.008)
    # asas erguidas
    for e_,sx in enumerate((-1,1)):
        E=lambda q:V(q,float)*V([sx,1,1]);A0=E((.060,.730,-.065));A1=E((.300,1.250,-.200));b0=15+2*e_;NOVOS.append((f'asa{e_}a',1,A0,'asa',(sx,0)));NOVOS.append((f'asa{e_}b',b0,A1,'asa',(sx,1)));W1=np.eye(NJ)[b0+1];W0=np.eye(NJ)[b0];wa=lambda X:(lambda t:np.outer(1-t,W0)+np.outer(t,W1))(ss(.14,.32,np.abs(X[:,0])))
        PT=[E(q) for q in((.985,1.160,-.320),(.960,.800,-.360),(.770,.555,-.350),(.520,.455,-.300),(.255,.520,-.200))];AS_=('2c1a5e','4c2c92','7a3aa0','b04a98')
        MD.add(*tubo([A0-E((.02,.03,-.02)),A0,A0*.45+A1*.55+V([0,.0,.02]),A1],lambda u:.0240*(1-.45*u),lambda u,v,X:pal(('3a2470','5c3aa0'),ruido(X,70.)),wa,16,11));GR.add(*tubo([A1,A1+E((.006,.045,.018)),A1+E((-.006,.080,.050))],con(.0115),gr('8a5a4a','f0d8c0'),b0+1,10,9))
        cur=lambda T_,u,k:np.outer(1-u,A1)+np.outer(u,T_)+np.outer(np.sin(np.pi*u)*(.085-.019*k),V([0,1,-.25]))
        for k,T_ in enumerate(PT):MD.add(*tubo([cur(T_,np.array([t]),k)[0] for t in(0,.33,.66,1)],lambda u:.0125*(1-.75*u)+.0006,lambda u,v,X:pal(('5a3a6a','a06a78'),u),wa,18,9))
        for k in range(5):
            Ta=PT[k];Tb=PT[k+1] if k<4 else None
            def f(u,v,k=k,Ta=Ta,Tb=Tb):
                uu=u*(1-.22*np.sin(np.pi*v));a=cur(Ta,uu,k);b=cur(Tb,uu,k+1) if Tb is not None else np.outer(1-uu,A0)+np.outer(uu,A0+E((.0,-.30,-.03)));X=a*(1-v)[:,None]+b*v[:,None]-np.outer(np.sin(np.pi*v)*np.sin(np.pi*np.clip(u,0,1)*.8)*.030,V([0,.1,1]));vv=ss(.10,.02,np.abs(np.mod(v*3+.25*np.sin(u*9),1)-.5));g=pal(AS_,u**1.4+.14*(ruido(X,18.)-.5));return X,np.clip(g*(1-.25*vv)[:,None]*(.85+.25*ruido(X,60.)[:,None])+hx('c05080')*(vv*ss(.6,.75,ruido(X,9.,5.))*.35)[:,None],0,1)
            MB.add(*grade(f,19,11,wa,fech=False))
if LIV:exec(open('extras4.py').read());exec(open('extras6.py').read());NV7 and exec(open('extras7.py').read())
if ESP in('marelis','gorbin','gorath','velbin','umbralis','florbin','silvaris','calangui','calanguix','albadrag'):
    exec(open('extras4.py').read());exec(open('extras5.py').read())
for q_p,mt_ in((GE,8),(BZ,9)):q_p.fim(mt_)
if FG.L:FG.fim(6)
def PZ3():
    if PZN or ESP=='calangui' or LIV:return PZN
    if ESP=='noctivar':return {1:qe('x',16.),2:qe('x',-17.),4:qm(qe('z',-22.),qe('x',-14.)),6:qm(qe('z',22.),qe('x',-14.)),5:qe('x',-14.),7:qe('x',-14.),8:qm(qe('z',-9.),qe('x',-20.)),10:qm(qe('z',9.),qe('x',-2.)),9:qm(qe('x',6.),qe('z',9.)),11:qm(qe('x',-10.),qe('z',-9.))}
    if ESP=='zorbin':return {1:qe('x',7.),2:qe('x',-6.),4:qm(qe('z',-16.),qe('x',-8.)),5:qe('x',-10.),6:qm(qe('z',8.),qe('x',2.)),7:qe('x',-20.),8:qe('z',-11.),10:qe('z',11.),9:qe('z',9.),11:qe('z',-9.)}
    if ESP=='zefirin':return PZF
    if ESP=='aerolin':return {1:qe('x',2.),4:qm(qe('z',-10.),qe('x',-8.)),6:qm(qe('z',10.),qe('x',-4.)),5:qe('x',-10.),7:qe('x',-8.),8:qe('z',-5.),10:qe('z',5.),9:qe('z',4.),11:qe('z',-4.)}
    if ESP=='nerebin':return {1:qe('x',20.),2:qe('x',-20.),4:qm(qe('z',-24.),qe('x',-20.)),6:qm(qe('z',24.),qe('x',-20.)),5:qe('x',-14.),7:qe('x',-14.),8:qm(qe('z',-14.),qe('x',-34.)),10:qm(qe('z',14.),qe('x',-34.)),9:qm(qe('x',18.),qe('z',12.)),11:qm(qe('x',18.),qe('z',-12.))}
    return {}
