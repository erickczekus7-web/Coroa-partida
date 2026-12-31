# ---- chão ----
nx,nzz=int((X1-X0)/.30)+1,int((Z1-Z0)/.30)+1;mx,mz=np.meshgrid(np.linspace(X0,X1,nx),np.linspace(Z0,Z1,nzz));my=alt(mx,mz);PC_=np.stack([mx,my,mz],-1).reshape(-1,3);i=np.arange(nx*nzz).reshape(nzz,nx);A_,B_,C_,E_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();IC=np.concatenate([np.stack([A_,E_,B_],1),np.stack([B_,E_,C_],1)]);UVC=np.stack([(PC_[:,0]-X0)/(X1-X0),(PC_[:,2]-Z0)/(Z1-Z0)],1)
TX_=2560;TZ_=int(TX_*(Z1-Z0)/(X1-X0));gx,gz=np.meshgrid(X0+(np.arange(TX_)+.5)/TX_*(X1-X0),Z0+(np.arange(TZ_)+.5)/TZ_*(Z1-Z0));px=TX_/(X1-X0)
CO=dict(g=('62863a','46682c','a4ab52'),d=('b18c5c','8a673f'),mato='3d6226',marg=('9a7f56','5a5238'),amb=(.50,.52,.50),sol=(.86,.80,.80)) if REG=='vale' else dict(g=('7d8a52','5f6e42','a8a468'),d=('9a917e','726a5a'),mato='5a6a38',marg=('8f8878','4f5a5c'),amb=(.53,.54,.54),sol=(.88,.82,.82)) if REG=='serra' else dict(g=('64546e','483a58','8a7894'),d=('6e6068','4a3e4c'),mato='4a3a60',marg=('5e5060','352c44'),amb=(.56,.58,.56),sol=(.72,.68,.68),pt=('9a80b8','b49ad8','c8a8e8')) if REG=='ermos' else dict(g=('56713c','36522e','858a48'),d=('6b5638','4a3b26'),mato='33552c',marg=('5a4c32','2e3424'),amb=(.54,.56,.54),sol=(.70,.66,.66))
a=n2(gx,gz,.35,1.);b=n2(gx,gz,1.7,2.);c=n2(gx,gz,7.,3.,3);mix=lambda A,k,w:A*(1-w[...,None])+hx(k)*w[...,None]
cam=le(CAM,gx,gz);ped=le(PED,gx,gz);dr=dist_rio(gx,gz)
G=np.tile(hx(CO['g'][0]),(TZ_,TX_,1));G=mix(G,CO['g'][1],ss(.42,.68,a)*.75);G=mix(G,CO['g'][2],ss(.50,.75,b)*.50);G=mix(G,'4f7a3c',ss(.60,.72,n2(gx,gz,2.6,66.))*.45)
mt_=le(MATO,gx,gz);G=mix(G,CO['mato'],ss(.25,.75,mt_+.3*(c-.5))*.62);G=mix(G,'3f6a34',np.maximum(ss(33,36,gx+1.5*(b-.5)),ss(47,50,gz+1.5*(b-.5)))*.35) if CID else mix(G,'4c5f3a',ss(29.5,34,gx+1.5*(b-.5))*.55) if REG=='vale' else mix(mix(G,'62863a',ss(32,28.5,gx+1.5*(b-.5))*.7),'3f3a26',ss(.56,.74,n2(gx,gz,.7,31.))*.55);G=mix(G,'8f8a68',ss(24,20.5,gz+1.5*(b-.5))*.55*(gx<32)*(REG=='pantano'))
if CID:G=mix(G,'a8a448',z_colina(gx,gz)*.42);G=mix(G,'24503a',z_bosque(gx,gz)*.55);G=mix(G,'b89a66',z_desf(gx,gz)*.80);G=mix(G,'8c9450',z_ruina(gx,gz)*.45);G=mix(G,'9a8a34',z_mata(gx,gz)*.40);G=mix(G,'86ac3e',z_faz(gx,gz)*.35)
if REG=='serra':G=mix(G,'62863a',ss(20.5,24.5,gz+1.8*(b-.5))*.8);G=mix(G,'9a9484',ss(.50,.66,n2(gx,gz,.8,31.)+.12*(c-.5))*.75*ss(23,17,gz))
if REG=='ermos':G=mix(G,'6f7550',ss(30.5,26,gx+1.8*(b-.5))*.75);G=mix(G,'4c5f3a',ss(21,24.5,gz+1.5*(b-.5))*.7);G=mix(G,'2c2432',ss(.57,.72,n2(gx,gz,.75,31.)+.10*(c-.5))*.7*ss(29,33,gx))
if REG=='pantano':G=mix(G,'5a4a6a',ss(23.5,20,gz+1.5*(b-.5))*.6*ss(29,33,gx))
te=ss(.32,.60,cam+.55*(c-.5)+.25*(b-.5));gs=(1-ped)*ss(.62,.80,n2(gx,gz,.9,40.))*le(QUI,gx,gz)*.55;tt=np.maximum(te,gs);DD=np.tile(hx(CO['d'][0]),(TZ_,TX_,1));DD=mix(DD,CO['d'][1],ss(.4,.7,b)*.8);G=G*(1-tt[...,None])+DD*tt[...,None]
st=ss(.40,.62,ped+.45*(c-.5)+.12*(b-.5));SS=np.tile(hx('b5a88e'),(TZ_,TX_,1));SS=mix(SS,'94886f',ss(.35,.7,b)*.8);SS=mix(SS,'c9bb9c',ss(.55,.8,n2(gx,gz,3.1,60.))*.6);G=G*(1-st[...,None])+SS*st[...,None]
be=ss(1.42,1.12,dr);G=mix(G,CO['marg'][0],be*.9);G=mix(G,CO['marg'][1],ss(1.08,.86,dr)*.95);tt=np.maximum(tt*(1-st),be)
if REG=='ermos':
    e_=.12;dy_=np.hypot(alt(gx+e_,gz)-alt(gx-e_,gz),alt(gx,gz+e_)-alt(gx,gz-e_))/(2*e_);ro_=ss(.45,.9,dy_+.3*(c-.5))*(dr>1.4);RO=mix(np.tile(hx('5c5466'),(TZ_,TX_,1)),'3a3446',ss(.35,.65,b)*.8);G=G*(1-ro_[...,None])+RO*ro_[...,None]
if REG=='serra':  # rocha nas encostas e neve no alto
    e_=.12;dy_=np.hypot(alt(gx+e_,gz)-alt(gx-e_,gz),alt(gx,gz+e_)-alt(gx,gz-e_))/(2*e_);ro_=ss(.45,.9,dy_+.3*(c-.5))*(dr>1.4);RO=mix(mix(np.tile(hx('8f8a80'),(TZ_,TX_,1)),'5f5b56',ss(.35,.65,b)*.8),'a8a294',ss(.55,.8,n2(gx,gz,2.4,71.))*.6);G=G*(1-ro_[...,None])+RO*ro_[...,None];nv_=neve(gx,gz,.35*(c-.5)+.25*(b-.5))*(1-.85*ss(.75,1.5,dy_))*(dr>1.12);nv_=nv_*(1-.62*np.maximum(tt,st)*(1-ro_));G=G*(1-nv_[...,None])+(hx('eef3fb')*(.93+.10*c)[...,None])*nv_[...,None];tt=np.maximum(tt,nv_*.0)
if CID:  # rocha nas encostas do morro e chão batido debaixo da mata fechada
    e_=.12;dy_=np.hypot(alt(gx+e_,gz)-alt(gx-e_,gz),alt(gx,gz+e_)-alt(gx,gz-e_))/(2*e_);ro_=ss(.45,.9,dy_+.3*(c-.5))*(dr>1.4);RO=mix(mix(np.tile(hx('948b7c'),(TZ_,TX_,1)),'625c52',ss(.35,.65,b)*.8),'b0a894',ss(.55,.8,n2(gx,gz,2.4,71.))*.6);RO=mix(RO,'7f9a45',ss(.60,.74,n2(gx,gz,1.1,72.))*.55);_zd=z_desf(gx,gz);RO=mix(RO,'b98d5e',_zd*.75);RO=RO*(1-.16*_zd*ss(.35,.65,np.sin(alt(gx,gz)*9.+2*b)*.5+.5))[...,None];G=G*(1-ro_[...,None])+RO*ro_[...,None];fm=le(MATA,gx,gz);G=mix(G,'4a4a2a',ss(.35,.8,fm+.3*(c-.5))*.55);G=mix(G,'7a5a26',ss(.35,.8,fm+.3*(c-.5))*.45*z_mata(gx,gz))
# lajes em volta do poço e da estátua
ANEL=ANEL_ if CID else [(12,40,.62,1.02,16),(4,40,.62,.92,14),(5,29.4,.95,1.22,18)]
for ax_,az,ri,ro,nl in(ANEL if REG=='vale' else []):
    r=np.hypot(gx-ax_,gz-az);th=np.arctan2(gz-az,gx-ax_);u=(th/(2*np.pi)*nl)%1;k=np.floor(th/(2*np.pi)*nl);e=np.minimum(np.minimum(u,1-u)*2*np.pi*np.maximum(r,.3)/nl,np.minimum(r-ri,ro-r))+.03*(c-.5);l=ss(.012,.035,e);cc=hx('c0b69e')*(.84+.3*((k*127.1)%1.7)/1.7+.4*(c-.5))[...,None];G=G*(1-l[...,None])+cc*l[...,None];j_=ss(-.02,.0,np.minimum(r-ri,ro-r))*(1-l);G*=(1-.5*j_)[...,None];st=np.where((r>ri-.02)&(r<ro+.02),0,st);tt=np.where((r>ri-.02)&(r<ro+.02),1,tt)
G*=(.82+.36*c)[...,None]
CT=np.stack([tt*255,st*255,np.clip((1.25-dr)/1.25,0,1)*255],-1);CT=cv2.resize(CT.astype('u1'),(1024,int(1024*TZ_/TX_)),interpolation=cv2.INTER_AREA)
# ---- capim ----
G2=cv2.GaussianBlur(G.astype('f4'),(0,0),3);cor_c=lambda x,z:G2[np.clip(((z-Z0)*px).astype(int),0,TZ_-1),np.clip(((x-X0)*px).astype(int),0,TX_-1)].astype(float)
def capim(n,area,dens,h0,h1,m=5,esp=.045):
    x=rng.uniform(area[0],area[1],n*4);z=rng.uniform(area[2],area[3],n*4);livre=1-np.maximum(ss(.12,.45,le(CAM,x,z)),ss(1.45,1.20,dist_rio(x,z)));ix=np.clip(np.round(x),0,GW-1).astype(int);iz=np.clip(np.round(z),0,GH-1).astype(int);k=rng.random(n*4)<dens(x,z,ix,iz)*livre;x,z=x[k][:n],z[k][:n];n=len(x);x=(x[:,None]+rng.normal(0,esp,(n,m))).ravel();z=(z[:,None]+rng.normal(0,esp,(n,m))).ravel();n*=m;y=alt(x,z);h=rng.uniform(h0,h1,n)*(.6+.8*n2(x,z,.8,50.));a=rng.random(n)*6.28;w=.014+.011*rng.random(n);s=np.stack([np.cos(a),0*a,np.sin(a)],1)*w[:,None];l=np.stack([rng.normal(0,.36,n),0*a+1,rng.normal(0,.36,n)],1)*h[:,None];b=np.stack([x,y-.01,z],1);P=np.stack([b-s,b+s,b+l],1);sec=((rng.random(n)<.13)&(h1>.5))[:,None];c=cor_c(x,z)*rng.uniform(.88,1.12,n)[:,None];C=np.stack([c*.82,c*.82,np.where(sec,hx(CO['pt'][2] if 'pt' in CO else 'd8c878'),np.clip(c*(1.32 if h1<.5 else 1.55)+hx(CO['pt'][h1>.5] if 'pt' in CO else 'a4ab52' if h1<.5 else 'b4c850')*(.14 if h1<.5 else .20),0,1))],1);i=np.arange(n)[:,None]*3
    add(P.reshape(-1,3),np.tile([0.,1,0],(n*3,1)),C.reshape(-1,3),i+V([[0,1,2]]),'capim',None,0,np.tile([0,0,1.],n)*np.repeat(h,3)*4,np.repeat(b+V([0,.07,0]),3,0))
def fl_chao(n,area):
    P=[];C=[];I=[];N=[];Lp=[];W=[];x=rng.uniform(area[0],area[1],n*9);z=rng.uniform(area[2],area[3],n*9);k=(rng.random(n*9)<ss(.50,.66,n2(x,z,.75,77.)))&(le(CAM,x,z)<.10)&(dist_rio(x,z)>1.5);x,z=x[k][:n],z[k][:n];kk=(n2(x,z,.55,13.)*23).astype(int)%7;y=alt(x,z)
    for a,b,y_,c_ in zip(x,z,y,kk):
        h=rng.uniform(.08,.19);cc=hx(FLOR[c_]);s=rng.uniform(.028,.048);c0=V([a,y_+h,b]);o=len(P);P.append(c0+V([0,.012,0]));C.append(hx('ffc845') if c_!=5 else hx('b86a2a'))
        for q in range(10):t=q/10*6.283;P.append(c0+V([np.cos(t),.25*(q%2),np.sin(t)])*s*(1 if q%2 else .45));C.append(cc*(1.0 if q%2 else .84))
        I+=[(o,o+1+(q+1)%10,o+1+q) for q in range(10)];P+=[V([a-.006,y_,b]),V([a+.006,y_,b]),c0];C+=[hx('4b7a2c')]*3;I.append((o+11,o+12,o+13));N+=[(0,1.,0)]*14;Lp+=[c0+V([0,.05,0])]*14;W+=[h*3]*11+[0,0,h*3]
    add(V(P),V(N),V(C),V(I),'capim',None,0,V(W),V(Lp))
q=.35 if RAP else 1
if REG!='vale':exec(open(REG+'_capim.py').read())
elif CID:exec(open('aldoria_capim.py').read())
else:exec('''
capim(int(8500*q),(0.3,21,33.6,46.8),lambda x,z,i,j:np.where(M[j,i]==5,.5,.75)*ss(.25,.55,n2(x,z,.9,12.)),.05,.12);capim(int(2600*q),(0.3,21,33.6,46.8),lambda x,z,i,j:ss(.50,.66,n2(x,z,1.1,90.)),.13,.27,6,.05)
capim(int(11000*q),(21,41,17,53),lambda x,z,i,j:.6+0*x,.06,.15);capim(int(9500*q),(0.3,21,17,33.4),lambda x,z,i,j:.75*ss(.2,.55,n2(x,z,.9,12.)),.05,.15);capim(int(2600*q),(0.3,30,17,33.4),lambda x,z,i,j:ss(.50,.66,n2(x,z,1.1,90.)),.13,.27,6,.05);capim(int(15500*q),(0,31,23,47),lambda x,z,i,j:ss(.45,.8,le(MATO,x,z)),.36,.60,6,.075);capim(int(5000*q),(0,41.5,16,47),lambda x,z,i,j:((M[j,i]==1)&((x>30)|(z<23.5)))*1.,.32,.54,6,.08);capim(int(6000*q),(X0+.5,41,16.5,53),lambda x,z,i,j:((x<.4)|(z>46.6))*.8,.08,.2)
fl_chao(int(1500*q),(.5,21,33.7,46.6));fl_chao(int(1300*q),(.5,40,17,33.4));fl_chao(int(600*q),(21,35,33,47))
''')
print('peças',{k:sum(len(x[3]) for x in v) for k,v in PT.items()},round(time.time()-T0,1),flush=True)
# ---- luz: sol com sombra suave + céu, por raios ----
lib=ctypes.CDLL('./raio.so');fp=np.ctypeslib.ndpointer('f4',flags='C');lib.luz.argtypes=[fp,fp,ctypes.c_int,fp,ctypes.c_int,ctypes.c_int,ctypes.c_float,ctypes.c_float,fp];lib.prepara.argtypes=[fp,ctypes.c_int]
def junta(k):
    o=0;a=[[] for _ in range(7)]
    for P,N,C,I,U,W,L in PT[k]:
        a[0].append(P);a[1].append(nz(N));a[2].append(C);a[3].append(I+o);a[4].append(U);a[5].append(W);a[6].append(P if L is None else L);o+=len(P)
    return [np.concatenate(x) for x in a]
JT={k:junta(k) for k in PT if PT[k]}
if REG=='serra':  # neve por cima do que aponta para o céu
    for k in('solido','folha2','capim'):
        P,N,C,I,U,W,L=JT[k];w=neve(P[:,0],P[:,2],0*P[:,0])
        if k=='solido':w=w*ss(.50,.80,N[:,1]+.35*(fb(P,3.2,5.,3)-.5))*(P[:,1]>.05)
        elif k=='folha2':w=w*np.repeat(ss(.25,.75,N[::4,1]+.5*(rng.random(len(N)//4)-.5)),4)*.92
        else:w=w*.55
        JT[k][2]=C*(1-w[:,None])+hx('f0f5fc')*w[:,None]
tr=[PC_[IC].reshape(-1,9)]+[JT[k][0][JT[k][3]].reshape(-1,9) for k in('solido','folha','folha2','luz') if k in JT];tr=np.ascontiguousarray(np.concatenate(tr).astype('f4'));lib.prepara(tr,len(tr));print('BVH',len(tr),round(time.time()-T0,1),flush=True)
SO=SOL.astype('f4').copy()
def luz(P,N,ns,na,eps,tm=2.6):o=np.zeros((len(P),2),'f4');lib.luz(np.ascontiguousarray(P.astype('f4')),np.ascontiguousarray(N.astype('f4')),len(P),SO,ns,na,tm,eps,o);return o
QUENTE,FRIO=V([1.10,1.,.86]),V([.86,.95,1.14])
def cor_luz(n,o,amb=.50,sol=.86,pot=1.35):
    l=np.clip(n@SOL,0,1)*o[:,0];ao=np.clip(o[:,1],0,1)**pot;c=.55+.45*(.5+.5*n[:,1]);return (l*sol)[:,None]*QUENTE+(amb*c*ao+.05)[:,None]*FRIO
lin=lambda c:np.clip(c,0,1)**2
SA={}
for k,(P,N,C,I,U,W,L) in JT.items():
    if k in('folha','folha2','capim'):
        st_=4 if k=='folha' else 1;o=luz(L,N,3 if RAP else 8,6 if RAP else 18,.02);q_=cor_luz(N,o,CO['amb'][1],CO['sol'][1],1.1);
        if k=='capim':o[:,1]=np.maximum(o[:,1],.45);q_=cor_luz(np.tile(nz(V([-.1,1,.2])),(len(N),1)),o,CO['amb'][0],CO['sol'][0],.9)
        C=np.clip(np.sqrt(lin(C)*q_/.94),0,1)
    elif k in('vela','bauF','bauA'):C=np.sqrt(np.clip(lin(C)*cor_luz(N,np.ones((len(N),2))*V([1,.9]))/.94,0,1))
    elif k in('luz','brilha'):C=np.clip(C,0,1)
    else:o=luz(P,N,4 if RAP else 12,10 if RAP else 40,.012);C=np.sqrt(np.clip(lin(C)*cor_luz(N,o,CO['amb'][0],CO['sol'][0])/.94,0,1))
    SA[k]=(P,C,I,U,W,N)
print('luz peças',round(time.time()-T0,1),flush=True)
_mh2=-9.
if CID:  # altura exata dos triângulos da malha: a luz não pode sair de baixo deles
    _u=np.clip((gx-X0)/(X1-X0)*(nx-1),0,nx-1.001);_v=np.clip((gz-Z0)/(Z1-Z0)*(nzz-1),0,nzz-1.001);_i=_u.astype(int);_j=_v.astype(int);_u=_u-_i;_v=_v-_j;_A,_B,_E,_Cc=my[_j,_i],my[_j,_i+1],my[_j+1,_i],my[_j+1,_i+1];_mh2=np.where(_u+_v<=1,_A+_u*(_B-_A)+_v*(_E-_A),_Cc+(1-_u)*(_E-_Cc)+(1-_v)*(_B-_Cc))
Pg=np.stack([gx,np.maximum(alt(gx,gz)+.004,_mh2+.02)+(.16*(1-le(FL,gx,gz)) if REG in('serra','ermos') else 0),gz],-1);e=.02;Ng=nz(np.stack([-(alt(gx+e,gz)-alt(gx-e,gz))/(2*e),1+0*gx,-(alt(gx,gz+e)-alt(gx,gz-e))/(2*e)],-1));f_=2 if RAP else 1
Q=luz(Pg[::f_,::f_].reshape(-1,3),Ng[::f_,::f_].reshape(-1,3),4 if RAP else 10,8 if RAP else 30,.01);sh=Pg[::f_,::f_].shape[:2];Q=cv2.resize(cv2.GaussianBlur(Q.reshape(*sh,2),(0,0),.8),(TX_,TZ_));Lg=cor_luz(Ng.reshape(-1,3),Q.reshape(-1,2),CO['amb'][2],CO['sol'][2],1.3).reshape(TZ_,TX_,3)
G=np.sqrt(np.clip(lin(G)*Lg*1.02,0,1));lu=G.mean(-1,keepdims=True);G=np.clip(lu+(G-lu)*1.04,0,1);print('luz chão',round(time.time()-T0,1),flush=True)
# mapa de claridade para escurecer personagens na sombra (4 por quadra)
sm=cv2.resize(Q[...,0],(int((X1-X0)*4),int((Z1-Z0)*4)),interpolation=cv2.INTER_AREA)
# ---- ladrilhos de detalhe ----
S=1024;p_=np.arange(S)/S;u,v=np.meshgrid(p_,p_);r2_=np.random.default_rng(3)
def per(f,an=1.,semente=0):
    r=np.random.default_rng(semente);F=np.hypot(np.fft.fftfreq(S)[:,None]*S*an,np.fft.fftfreq(S)[None]*S);x=sum(np.real(np.fft.ifft2(np.fft.fft2(r.normal(size=(S,S)))*np.exp(-((F-g)/(g*.5))**2)))/(1+i)*g for i,g in enumerate(f));return (x-x.mean())/x.std()
eq=lambda q,k:np.clip(.5+q*k,0,1)
cap=eq(per((50,110,220),1,1),.10);ter=per((18,45,150),1,2);grao=np.zeros((S,S),'f4')
def cic(im,cx,cy,ax,ang,val):
    for ox in(-S,0,S):
        for oy in(-S,0,S):
            if -60<cx+ox<S+60 and -60<cy+oy<S+60:cv2.ellipse(im,(int(cx+ox),int(cy+oy)),ax,ang,0,360,val,-1,cv2.LINE_AA)
for _ in range(700):rr=int(r2_.integers(3,14));cic(grao,*r2_.integers(0,S,2),(rr,max(1,int(rr*.7))),float(r2_.integers(180)),float(r2_.uniform(.4,1)))
ter=np.clip(eq(ter,.085)+.20*(grao-cv2.GaussianBlur(grao,(0,0),4)),0,1)
nq=9;pt=[];  # calçada: células de Voronoi que se repetem
for j in range(nq):
    for i_ in range(nq):pt.append(((i_+.5+.5*(j%2)+r2_.uniform(-.23,.23))/nq%1,(j+.5+r2_.uniform(-.20,.20))/nq%1))
pt=V(pt);from scipy.spatial import cKDTree
tt_=np.concatenate([pt+V([a,b]) for a in(-1,0,1) for b in(-1,0,1)]);tree=cKDTree(tt_);w1=.010*per((6,14),1,5);w2=.010*per((6,14),1,6);dd,ii=tree.query(np.stack([(u+w1*.5).ravel(),(v+w2*.5).ravel()],1),k=2);p0,p1=tt_[ii[:,0]],tt_[ii[:,1]];bd=(((np.stack([(u+w1*.5).ravel(),(v+w2*.5).ravel()],1)-(p0+p1)/2)*nz(p0-p1)).sum(1)).reshape(S,S);cel=(ii[:,0]%len(pt)).reshape(S,S)
hh=ss(.004,.030,bd)*(.75+.25*ss(.02,.06,bd))+.05*per((25,60),1,7);hs=cv2.GaussianBlur(np.tile(hh,(1,1)).astype('f4'),(0,0),1.6,borderType=cv2.BORDER_WRAP if False else cv2.BORDER_REFLECT);gxh=np.roll(hs,-2,1)-np.roll(hs,2,1);gzh=np.roll(hs,-2,0)-np.roll(hs,2,0);tomc=r2_.uniform(-.075,.075,len(pt))[cel];ped_=np.clip(.52+tomc+(gxh*1.0-gzh*1.1)*.55+.018*per((40,120),1,8)-.30*ss(.012,.001,bd),0,1)
fio=per((3,9,40),.045,9);mad=np.clip(.5+.085*fio-.14*ss(1.1,2.2,np.abs(per((2,5),.05,10)))*1.0+.02*per((90,200),1,11),0,1)
mad=mad.T.copy() if False else mad
reb=per((20,60,180),1,12);reb=np.clip(.5+.055*reb+.035*per((5,11),1,13)-.10*ss(1.7,2.6,per((30,70),1,14)),0,1);bar=np.clip(.5+.06*per((16,50,140),1,15)+.05*per((4,9),1,16),0,1)
detC=np.stack([cap,ter,ped_],-1);detS=np.stack([mad,reb,bar],-1);[detC.__setitem__((...,k),np.clip(detC[...,k]+.5-detC[...,k].mean(),0,1)) for k in range(3)];[detS.__setitem__((...,k),np.clip(detS[...,k]+.5-detS[...,k].mean(),0,1)) for k in range(3)]
# atlas de ramos: vermelho = recorte, verde = claridade
q_=512;ATL=np.zeros((q_*2,q_*2,3),'f4');ATL[...,1]=.5;ra_=np.random.default_rng(11)
def folha_(cx,cy,a,L,w,cl):
    t=np.linspace(0,1,14);lw=w*np.sin(np.pi*t**.80)**.9*(1-.25*t);c,s=np.cos(a),np.sin(a);curva=ra_.uniform(-.25,.25)*L*t**2;px_=cx+c*L*t-s*curva;py_=cy+s*L*t+c*curva;A=np.concatenate([np.stack([px_-s*lw,py_+c*lw],1),np.stack([px_+s*lw,py_-c*lw],1)[::-1]]);B=np.stack([px_,py_],1);ov=ATL[...,1].copy()
    m=np.zeros(ATL.shape[:2],'f4');cv2.fillPoly(m,[np.round(A*8).astype(int)],1.,cv2.LINE_AA,3);h=np.zeros_like(m);cv2.fillPoly(h,[np.round(np.concatenate([np.stack([px_-s*lw,py_+c*lw],1),B[::-1]])*8).astype(int)],1.,cv2.LINE_AA,3);v_=cl+.09*h;ATL[...,1]=ATL[...,1]*(1-m)+v_*m;cv2.polylines(ATL[...,1:2] if False else ov,[np.round(B*8).astype(int)],False,1.,1,cv2.LINE_AA,3)
    n=np.zeros_like(m);cv2.polylines(n,[np.round(B*8).astype(int)],False,1.,3,cv2.LINE_AA,3);ATL[...,1]-=.10*n*m;ATL[...,0]=np.maximum(ATL[...,0],m)
for k in(0,1):
    cx,cy=q_*(k+.5),q_*.5
    for camada,(nn_,r0_,L_) in enumerate(((11,95,125),(8,45,115),(5,8,95))):
        for i_ in range(nn_):a=i_/nn_*6.283+ra_.uniform(-.25,.25)+camada*.4;folha_(cx+np.cos(a)*r0_,cy+np.sin(a)*r0_,a+ra_.uniform(-.35,.35),L_*ra_.uniform(.85,1.12),34*ra_.uniform(.85,1.15),.36+.10*camada+ra_.uniform(-.05,.05))
    cx=q_*(k+.5);y0_,y1_=q_*1.04,q_*1.96
    for i_ in range(46):
        t=i_/45;y=y0_+(y1_-y0_)*t*.80;l=(.50-.30*t)*q_*.86
        for s_ in(-1,1):folha_(cx,y,np.pi/2-s_*(1.02-.55*t)+ra_.uniform(-.10,.10),l*ra_.uniform(.8,1.05),9.5,.40+.16*t+ra_.uniform(-.07,.07))
# ---- GLB ----
bufs=[];bv=[];ac=[]
def pb(x,al=None,st=None):o=sum(map(len,bufs));x+=b'\0'*(-len(x)%4);bufs.append(x);v_=dict(buffer=0,byteOffset=o,byteLength=len(x));al and v_.update(target=al);st and v_.update(byteStride=st);bv.append(v_);return len(bv)-1
def pa(x,ct,tp,nm=False,mm=False,al=34962,st=None):
    a=dict(bufferView=pb(x.tobytes(),al,st),componentType=ct,count=len(x) if x.ndim>1 else x.size,type=tp);nm and a.update(normalized=True);mm and a.update(min=x.min(0).tolist(),max=x.max(0).tolist());ac.append(a);return len(ac)-1
ME=[]
def prim(P,C,I,m,UV=None):
    q9=(0,1024,512,256,1024,1024,1024,1024)[m];P=np.round(P*(q9 or 1024))/(q9 or 1024);UV=None if UV is None else np.round(UV*512)/512
    A=dict(POSITION=pa(P.astype('<f4'),5126,'VEC3',mm=True),COLOR_0=pa((np.clip(C,0,1)*255+.5).astype('u1'),5121,'VEC4',True))
    if UV is not None:A['TEXCOORD_0']=pa(UV.astype('<f4'),5126,'VEC2')
    return dict(attributes=A,indices=pa(I.ravel().astype('<u4' if len(P)>65535 else '<u2'),5125 if len(P)>65535 else 5123,'SCALAR',al=34963),material=m)
CXb,CZb=4.6,4.25;NOMES=[];TOT={}
def blocos(nome,P,C,I,m,UV=None,jt=1):
    ce=P[I].mean(1);k=np.floor((ce[:,0]-X0)/CXb).astype(int)*100+np.floor((ce[:,2]-Z0)/CZb).astype(int);pr=[]
    if jt>1:k=np.repeat(k.reshape(-1,jt)[:,0],jt)
    for q in np.unique(k):
        t=I[k==q]
        if jt>1:t=t.reshape(-1,jt,3)[rng.permutation(len(t)//jt)].reshape(-1,3)
        fl=t.ravel();u_,inv=np.unique(fl,return_inverse=True);inv=inv.ravel();pp=np.full(len(u_),1<<30);np.minimum.at(pp,inv,np.arange(inv.size));o=np.argsort(pp);rk=np.empty(len(u_),int);rk[o]=np.arange(len(u_));pr.append(prim(P[u_[o]],C[u_[o]],rk[inv].reshape(-1,3),m,None if UV is None else UV[u_[o]]))
    ME.append(dict(name=nome,primitives=pr));TOT[nome]=len(I)
blocos('chao',PC_,np.ones((len(PC_),4)),IC,0,UVC)
for k,m in(('solido',1),('folha',2),('capim',3),('luz',4),('brilha',5)):
    if k not in SA:continue
    P,C,I,U,W,N=SA[k];c4=np.c_[C,(1-W) if k in('folha','capim') else W]
    if k in('capim',):I=I[rng.permutation(len(I))]
    if k=='folha':  # primeiro o que não pode faltar; depois as folhas em pares sorteados, para desenhar menos nas qualidades baixas
        P2,C2,I2,U2,W2,N2=SA['folha2'];o=len(P);nf=len(I);par=np.concatenate([np.zeros(nf,int),np.ones(len(I2),int)]);P=np.vstack([P,P2]);UU=np.vstack([U,U2]);c4=np.vstack([c4,np.c_[C2,1-W2]]);I=np.vstack([I,I2+o]);ce=np.concatenate([P[I[:nf]].mean(1),np.repeat(P[I[nf:]].mean(1)[::2],2,0)]);kb=np.floor((ce[:,0]-X0)/CXb).astype(int)*100+np.floor((ce[:,2]-Z0)/CZb).astype(int);pr=[]
        for q in np.unique(kb):
            a_=I[(kb==q)&(par==0)];b_=I[(kb==q)&(par==1)].reshape(-1,2,3);b_=b_[rng.permutation(len(b_))].reshape(-1,3);t=np.vstack([a_,b_]);fl=t.ravel();u_,inv=np.unique(fl,return_inverse=True);inv=inv.ravel();pp=np.full(len(u_),1<<30);np.minimum.at(pp,inv,np.arange(inv.size));oo=np.argsort(pp);rk=np.empty(len(u_),int);rk[oo]=np.arange(len(u_));x_=prim(P[u_[oo]],c4[u_[oo]],rk[inv].reshape(-1,3),m,UU[u_[oo]]);x_['extras']=dict(nucleo=len(a_));pr.append(x_)
        ME.append(dict(name=k,primitives=pr));TOT[k]=len(I);continue
    blocos(k,P,c4,I,m,U if k=='solido' else None)
for k in('vela','bauF','bauA'):P,C,I,U,W,N=SA[k];ME.append(dict(name=k,primitives=[prim(P,np.c_[C,W],I,1,U)]))
jpg=lambda im,q:cv2.imencode('.jpg',(np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[1,q])[1].tobytes()
ims=[jpg(G,90),cv2.imencode('.jpg',CT[...,::-1],[1,92])[1].tobytes(),jpg(detC,88),jpg(detS,88),jpg(ATL,90)];ims=[dict(bufferView=pb(x),mimeType='image/jpeg') for x in ims]
mt=lambda n,**k:dict(name=n,pbrMetallicRoughness=dict(metallicFactor=0,**k))
mats=[{**mt('chao',baseColorTexture=dict(index=0)),'emissiveTexture':dict(index=2),'occlusionTexture':dict(index=1)},{**mt('solido'),'emissiveTexture':dict(index=3)},{**mt('folha'),'doubleSided':True,'emissiveTexture':dict(index=4)},{**mt('capim'),'doubleSided':True},mt('luz'),mt('brilha')]
J=dict(asset=dict(version='2.0',generator='vila.py'),scene=0,scenes=[dict(nodes=list(range(len(ME))))],nodes=[dict(mesh=i,name=m['name']) for i,m in enumerate(ME)],meshes=ME,materials=mats,textures=[dict(source=i,sampler=0) for i in range(5)],samplers=[dict(magFilter=9729,minFilter=9987)],images=ims,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))],extras=dict(fontes=globals().get('FONTES',[]),fogos_=globals().get('FOGOS',[]),x0=X0,x1=X1,z0=Z0,z1=Z1,chamines=[list(map(float,c)) for c in CHAM],luzes=[list(map(float,c)) for c in LUZES],pontes=PONTE,clar=[list(map(float,c)) for c in CLAR],velas=[list(map(float,c)) for c in VELAS],sombra=dict(w=sm.shape[1],h=sm.shape[0],d=__import__('base64').b64encode((np.clip(sm,0,1)*255).astype('u1').tobytes()).decode())))
x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,'tri',TOT,'MB',round((len(x)+len(y))/1e6,2),round(time.time()-T0,1),'s')
cv2.imwrite('/tmp/atl.png',(ATL[...,::-1]*255).astype('u1'));cv2.imwrite('/tmp/chao.png',(G[...,::-1]*255).astype('u1'));cv2.imwrite('/tmp/det.png',np.hstack([detC[:512,:512,k] for k in range(3)]+[detS[:512,:512,k] for k in range(3)])*255)
