# cores e relevo fino de cada peça (roda dentro de concha.py)
from scipy.spatial import cKDTree
def cel(P,f,s=3,jit=.8):  # células: distância à semente mais próxima e à borda, em unidades de célula
    r=np.random.default_rng(s);q=P*f;lo=np.floor(q.min(0))-1;hi=np.ceil(q.max(0))+1;m=np.stack(np.meshgrid(*[np.arange(lo[i],hi[i]+1) for i in range(3)],indexing='ij'),-1).reshape(-1,3);m=m+r.uniform(.5-jit/2,.5+jit/2,m.shape);d,i=cKDTree(m).query(q,k=2,workers=-1);return d[:,0],d[:,1]-d[:,0],(i[:,0]*.61803)%1
def ondas(Q,f,n):return .5+.5*np.sin(Q*f+n)
def relevo(nome,P):  # altura em metros, só para o mapa de relevo
    if nome=='concha':
        q=loc(P);b=dorso(q);r,a,u,R,h,k=perfil(q);n=ru(P,16.,3.,2);cord=np.sin(u*2*np.pi/.0165+n*2.2);cres=np.sin(a*2*np.pi*46+n*5+u*20)
        fora=.0011*cord*(.5+.5*n)+.0006*cres+.0026*(ru(P,70.,1.,3)-.5)+.0016*(ru(P,190.,5.,2)-.5)
        dent=.0007*np.sin(a*2*np.pi*20+n*4)*ss(.3,.7,ru(P,8.,9.))+.0005*(ru(P,40.,2.)-.5);return fora*b+dent*(1-b)
    if nome=='craca':return .0014*np.sin(np.arctan2(P[:,0]*91,P[:,1]*83)*9)+.0012*(ru(P,120.,1.,2)-.5)
    if nome in('corpo','haste','tromba','manto'):
        d,b,_=cel(P,78.,4);h=.0017*ss(.02,.32,b)+.0014*(ru(P,60.,2.,2)-.5)+.0005*(ru(P,260.,2.)-.5)
        if nome=='tromba':t,_=ao_longo(P,TR);h=h*.5+.0024*np.sin(t*2*np.pi*13)
        if nome=='corpo':h=h+.0040*(np.sin(P[:,1]*2*np.pi/.030+4*ru(P,9.,1.))*.5)*ss(.10,.16,P[:,1])*ss(.42,.30,P[:,1])*ss(.2,.6,ru(P,11.,6.))
        return h
    if nome=='garra':t,_=ao_longo(P,GA);return .0010*np.sin(t*2*np.pi*22+3*ru(P,20.,1.))+.0006*(ru(P,150.,1.,2)-.5)
    return np.zeros(len(P))
def pinta(nome,P,N):
    n=len(P);x,y,z=P.T;r1=ru(P,13.,1.,3);r2=ru(P,85.,2.,2);r3=ru(P,34.,7.,2);c=np.zeros((n,3))+.5
    if nome=='concha':
        q=loc(P);b=dorso(q);v,u,w=q.T;r,a,uu,R,h,k=perfil(q)
        # por dentro: esmalte vermelho-fogo, laranja nos ombros, amarelo na beirada
        i=np.tile(hx('c9401c'),(n,1));dv=np.abs(v-.075);f=ss(.30,.05,dv)*ss(-.30,-.05,u);i=mix(i,'8a1e16',.80*ss(.17,.04,dv)*ss(-.26,-.10,u)*ss(.50,.36,u));i=mix(i,'ea7424',.85*ss(-.02,-.17,u+.05*(r1-.5)))
        i=mix(i,'f0a83e',.85*ss(-.12,-.235,u+.07*(r1-.5)));i=mix(i,'ee8a2c',.80*ss(.24,.46,u+.05*(r1-.5)));i=mix(i,'f4b64a',.75*ss(.40,.56,u))
        esq=ss(-.24,-.33,v+.05*(r1-.5));i=mix(i,'f3b04a',.7*esq);vb=borda(u);bo=ss(.075,.012,vb-v)*(v>.12)*ss(-.24,-.2,u);i=mix(i,'f0952f',.70*bo);lab=ss(.030,.004,np.abs(v-vb+.008))*(v>.12);i=mix(i,'7a2018',.55*lab*ss(.35,.6,np.sin(u*2*np.pi/.052+3*r1)*.5+.5))
        ban=np.sin(a*2*np.pi*3.0+u*7+r1*3);i=i*(1+.13*ban*ss(.2,.6,r1))[:,None];i=mix(i,'ffcf8a',.22*ss(.62,.85,ru(P*V([1,.4,1]),22.,4.,2)));i=i*(.90+.18*r3)[:,None]
        # por fora: creme com riscos em zigue-zague, cordões, algas nos sulcos
        o=np.tile(hx('c9a26c'),(n,1));o=mix(o,'9c6434',.70*ss(.42,.68,r1));o=mix(o,'d9793a',.55*ss(-.02,-.14,u)*ss(-.30,-.20,u));zz=(a*13+.55*np.abs(((u*15)%2)-1)+.9*(ru(P,7.,3.,2)-.5))%1;o=mix(o,'5e2c14',.82*ss(.21,.11,np.abs(zz-.5)*1.2)*ss(.30,.55,ru(P,10.,6.,2)));fa=ss(.6,.95,np.sin(u*2*np.pi/.135+1.2+r1*1.5)*.5+.5);o=mix(o,'8a4420',.50*fa)
        co=np.sin(u*2*np.pi/.0165+ru(P,16.,3.,2)*2.2);o=o*(1+.10*co)[:,None];o=mix(o,'f0dcb0',.60*ss(.030,.055,nos(a,u,h,k)))
        al=ss(.50,.74,ru(P,8.,11.,3)+.12*(r2-.5)+.10*ss(.0,.9,N[:,1])-.05);o=mix(o,'5e6a34',.72*al);o=mix(o,'37401f',.55*al*ss(.45,.65,r2));o=mix(o,'4a3a26',.55*ss(.34,.12,y)*ss(.3,.6,r3));o=o*(.76+.30*r3+.14*r2)[:,None]
        c=i*(1-b[:,None])+o*b[:,None]
        # dedos: crosta escura e sulco dourado virado para a frente, ponta de marfim
        for pt,j in DED:
            t,d=ao_longo(q,pt);m=(d<.062)*ss(.10,.30,t)
            if not m.any():continue
            fr=ss(.15,.75,(N@FR));e=mix(np.tile(hx('54432c'),(n,1))*(.6+.75*r3)[:,None],'6f7a3c',.45*ss(.45,.65,r1));g_=mix(np.tile(hx('e8963a'),(n,1)),'f6d27a',ss(.45,.95,t));e=mix(e,'efdfae',ss(.62,.95,t)*.85);dd=e*(1-fr[:,None])+g_*fr[:,None];c=c*(1-m[:,None])+dd*m[:,None]
        return c
    if nome=='craca':
        q=loc(P);c[:]=hx('b9a88a');c=mix(c,'8a7a5c',.6*ss(.4,.7,r3));c=c*(.62+.40*r2+.12*r1)[:,None];return mix(c,'4a3a28',.80*ss(.0025,-.001,buraco(q)))
    if nome=='corpo':
        c[:]=hx('74773c');c=mix(c,'4f5426',.80*ss(.40,.62,r1));c=mix(c,'8d7a3c',.50*ss(.50,.72,ru(P,7.,21.,3)));ve=np.abs(ru(P,15.,31.,3)-.5);c=mix(c,'353a1a',.55*ss(.035,.008,ve));c=mix(c,'a3a05a',.55*ss(.2,-.75,N[:,1])+.30*ss(.10,.03,y));d,b,i=cel(P,46.,8,.95);pin=ss(.30,.20,d)*(i<.42);c=mix(c,'e4d79a',.80*pin*(1-.6*ss(.12,.05,y)));d2,_,j=cel(P,30.,5,.9);c=mix(c,'2c3018',.70*ss(.34,.18,d2+.25*(r2-.5))*(j<.55))
        ca=ss(.14,.05,L(P-CB)-.02);c=mix(c,'b9a94c',.35*ca);d3,b3,_=cel(P,64.,2,.9);c=mix(c,'f0e2a2',.65*ca*ss(.32,.22,d3));t,db=ao_longo(P,BR);br=ss(.12,.09,db)*ss(.55,1.,t);c=mix(c,'4a2e18',.65*br);fr=ss(.29,.40,z)*ss(.10,.05,y);c=mix(c,'c9b867',.55*fr);c=mix(c,'3a3a1c',.45*(np.sin(x*2*np.pi/.030+4*r1)>.35)*fr)
        return c*(.72+.34*r3+.20*r2)[:,None]
    if nome=='manto':
        q=loc(P);ro=np.hypot((q[:,0]-.055)/.118,(q[:,1]+.055)/.185);a=np.arctan2((q[:,1]+.055)/.185,(q[:,0]-.055)/.118);c[:]=hx('7c5a24');c=mix(c,'d9b24e',ss(.85,1.12,ro));d,_,i=cel(P,52.,3,.8);c=mix(c,'5a2c12',.75*ss(.34,.22,d)*ss(.8,1.0,ro));c=mix(c,'f6e8b0',.85*ss(1.09,1.16,ro+.02*(r2-.5)));return c*(.74+.34*r3+.14*r2)[:,None]
    if nome=='haste':
        c[:]=hx('5d3a1e');c=mix(c,'7f6a2c',.6*ss(.4,.65,r1));d,b,i=cel(P,40.,6,.75);m=ss(.40,.30,d);c=mix(c,'f3e4a6',.94*m);c=mix(c,'c99a48',.5*m*ss(.24,.36,d))
        for a,m_,o,r in OLH:
            s=np.sign(o[0]-CB[0]);q=P-o;e=q@nz(V((s*.46,-.62,.74)));bo=(np.abs(L(q)-r-.005)<.012)*ss(.016,.004,np.abs(e-.002));c=mix(c,'2a160c',.85*bo)
        return c*(.76+.30*r3+.16*r2)[:,None]
    if nome=='olho':
        for a,m_,o,r in OLH:
            s=np.sign(o[0]-CB[0]);m=np.sign(x-CB[0])==s;q=(P-o)/r;d=nz(V((s*.10,-.10,1.)));k=q@d;g_=np.degrees(np.arccos(np.clip(k,-1,1)));e1=nz(np.cross(V([0,1.,0]),d));e2=np.cross(d,e1);an=np.arctan2(q@e2,q@e1);C=np.tile(hx('f4e8c8'),(n,1));C=mix(C,'c98a5a',.40*ss(60,95,g_));C=mix(C,'8a5a34',.55*ss(3.0,1.0,np.abs(g_-58)))
            ir=np.tile(hx('eda422'),(n,1));ra=ru(np.c_[np.cos(an)*3.2,np.sin(an)*3.2,g_*.02],3.,2.,3);ir=mix(ir,'b8420e',ss(26,42,g_));ir=mix(ir,'ffe07a',.75*ss(.50,.70,ra)*ss(44,24,g_));ir=mix(ir,'5a1c06',.6*ss(.45,.30,ra));C=mix(C,ir,ss(46.5,45,g_)) if 0 else C*(1-ss(46.5,45,g_)[:,None])+ir*ss(46.5,45,g_)[:,None];C=mix(C,'160a06',ss(4.6,2.8,np.abs(g_-45.5)))
            pu=np.hypot((q@e1)/.27,(q@e2)/.36);C=mix(C,'080504',ss(1.06,.96,pu)*(k>0));C=mix(C,'ffffff',ss(.155,.125,np.hypot(q@e1+.24,q@e2-.28))*(k>0));C=mix(C,'fff0d0',.7*ss(.085,.06,np.hypot(q@e1-.20,q@e2+.24))*(k>0));c[m]=C[m]
        return c
    if nome=='tromba':
        t,d=ao_longo(P,TR);c[:]=hx('5c7424');c=mix(c,'33480f',.75*ss(.3,1.,t));ba=np.sin(t*2*np.pi*13+1.2*(r1-.5));c=mix(c,'efe3a0',.85*ss(.55,.85,ba)*ss(1.02,.55,t));tp=nz(TR[3]-TR[2]);c=mix(c,'b03428',ss(.030,.024,L(P-TR[3]-tp*.050))*.95);c=mix(c,'5a1210',ss(.004,-.02,(P-TR[3])@tp-.018)*ss(.034,.028,L(P-TR[3]-tp*.050)))
        return c*(.78+.28*r3+.14*r2)[:,None]
    t,d=ao_longo(P,GA);c[:]=hx('5a1f10');c=mix(c,'230b07',ss(.34,.0,t));c=mix(c,'8e3514',ss(.35,.85,t)*.8);c=mix(c,'e8a040',.85*ss(.78,1.,t));fi=np.sin(t*2*np.pi*22+3*ru(P,20.,1.));c=mix(c,'b8602a',.30*ss(.3,.9,fi));c=mix(c,'e09a48',.75*ss(.034,.056,d)*ss(.05,.25,t));return c*(.75+.35*r3+.12*r2)[:,None]
