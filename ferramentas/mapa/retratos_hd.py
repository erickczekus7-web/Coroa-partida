# Retratos grandes das conversas, desenhados direto do volume (sem malha), com luz de pintura e fundo transparente.
# uso: python3 retratos_hd.py [escala] nome...  ->  hd/nome.png, hd/nome_f.png (boca aberta), hd/nome_p.png (olhos fechados)
import sys,time;E_=float(sys.argv[1]);NOMES=sys.argv[2:];sys.argv=['x','/tmp/x.glb']
import numpy as np,cv2,moradores as M,rosto as RO
from gente import V,nz,ss
G=M.G;G.HD=1;BLOCO=60000
METAL={'ouro':1.,'ouro_l':1.,'ouro_c':1.,'aco':1.,'elmo':1.,'couraca':1.,'couraca_m':.8,'manopla':1.,'lamina':1.,'lamina_i':1.,'panela':.8,'capacete':.35,'gema':1.2,'cristal':1.2,'lamp':1.}
SEM={'madeira','flamula','lamina','lamina_i','ouro_l','cesto','fruta','queijo','pao','lanterna','luz_l','picareta','vela','chama','bota','calca','greva','papel'}
def expr(e):G.EXPR=RO.EXPR=e
def desenha(nome):
    t0=time.time()
    def campo(P0):
        P=G.volta(P0).astype('f4');n=[];d=[]
        for a,b in G.pecas(nome,P):
            if a in SEM and not(a=='ouro_l' and nome=='anselmo'):continue
            if a in('ouro','cristal'):b=np.maximum(b,-(P[:,0]+.140))
            n.append(a);d.append((b*.90).astype('f4'))
        return n,d
    def d1(P):n,d=campo(P);return G.junta_(d,n,.0022)
    dist=lambda P:np.concatenate([d1(P[i:i+BLOCO].astype('f4')) for i in range(0,len(P),BLOCO)]) if len(P) else np.zeros(0,'f4')
    expr('');g=np.stack(np.meshgrid(np.arange(-.11,.12,.008),np.arange(.95,1.19,.005),np.arange(-.11,.12,.012),indexing='ij'),-1).reshape(-1,3).astype('f4');ins=dist(g)<0;topo=g[ins,1].max() if ins.any() else .99
    oy=G.ida(V([[0,.8893,.07]]))[0,1];y0,y1=oy-.170,topo+.010;L=.152;W=int(2*L*E_);H=int((y1-y0)*E_);an=np.radians(-20.);el=np.radians(2.5);fw=-V([np.sin(an)*np.cos(el),np.sin(el),np.cos(an)*np.cos(el)]);ri=V([np.cos(an),0,-np.sin(an)]);up=np.cross(ri,fw);CY=oy-.02;C=V([-.004,CY,0])-fw*2.3
    ys,xs=np.mgrid[0:H,0:W];px=(xs+.5)/E_-L;py=y1-(ys+.5)/E_-CY;D=nz(fw*2.3+px[...,None]*ri+py[...,None]*up).reshape(-1,3);n=len(D)
    def quadro(raios,ex):
        expr(ex);DR=D[raios];nr=len(raios);t=np.full(nr,2.05);vivo=np.arange(nr);hit=np.zeros(nr,bool)
        for k in range(120):
            if not len(vivo):break
            d=dist(C+DR[vivo]*t[vivo,None]);t[vivo]+=np.clip(d*.62,-.003,.03);ok=np.abs(d)<.00016;hit[vivo[ok]]=True;vivo=vivo[~ok&(t[vivo]<2.62)]
        q=vivo[dist(C+DR[vivo]*t[vivo,None])<.0010] if len(vivo) else vivo;hit[q]=True
        I=np.nonzero(hit)[0];X=C+DR[I]*t[I,None];k_=V([[1,-1,-1],[-1,-1,1],[-1,1,-1],[1,1,1]]);N=nz(sum(k_[i]*dist(X+k_[i]*.00045)[:,None] for i in range(4)));VW=-DR[I];nm=None;ip=[]
        for i in range(0,len(X),BLOCO):nm,ds=campo(X[i:i+BLOCO]);ip.append(np.argmin(np.stack(ds,-1),-1))
        ip=np.concatenate(ip);nomes=np.array(nm)[ip];S=G.volta(X);c=np.zeros((len(X),3))
        for k in np.unique(ip):m=ip==k;c[m]=G.pinta(nome,nm[k],S[m],N[m])
        c=np.clip(c,0,1);pele=(nomes=='pele')|(nomes=='pele_mao');cab=np.isin(nomes,['cabelo','pluma']);olho=nomes=='olho';met=np.array([METAL.get(a,0.) for a in nm])[ip];tec=~pele&~cab&~olho&(met==0)
        N0=N;h_=lambda P:G.ru(P,170.,7.,2)*.55+G.ru(P,620.,2.,2)*.45;b0=h_(S);gb=np.stack([(h_(S+V(e)*.0008)-b0) for e in((1,0,0),(0,1,0),(0,0,1))],-1);N=nz(N-(gb-(gb*N).sum(1,keepdims=True)*N)*(np.where(tec,.75,np.where(pele,.22,np.where(met>0,.18,0.))))[:,None])
        ao=np.zeros(len(X));w=0
        for e,pw in((.0045,.8),(.013,1.),(.034,.9),(.075,.5)):
            for dv in(V((0,0,0)),V((.7,.2,0)),V((-.7,.2,0)),V((0,.3,.7)),V((0,-.5,.5))):ao+=pw*np.clip(dist(X+nz(N0+dv)*e)/e,0,1);w+=pw
        ao=np.clip(ao/w*1.22,0,1)
        # luz principal grande, vinda de cima e da frente; sombra macia
        K=nz(V([-.78,.70,.62]));s=np.zeros(len(X))
        for jx,jy in((0,0),(.16,.05),(-.12,.14)):
            K2=nz(K+V([jx,jy,-jx]));sh=np.ones(len(X));tt=np.full(len(X),.005)
            for _ in range(15):d=dist(X+N0*.0016+K2*tt[:,None]);sh=np.minimum(sh,np.clip(10.*d/tt+.10,0,1));tt+=np.clip(d,.005,.028)
            s+=sh/3
        s=s*s*(3-2*s);nl=N@K;F=nz(V([.85,.10,.60]));B=nz(V([.80,.40,-.70]));B2=nz(V([-.85,.45,-.65]));nv=np.clip((N*VW).sum(1),0,1);fr=1-nv
        wr=np.where(pele,np.clip((nl+.22)/1.22,0,1)**1.15,np.clip((nl+.05)/1.05,0,1));dif=wr*(.06+.94*s)
        ceu=.5+.5*N[:,1];luz=dif[:,None]*V([1.36,1.12,.84])*np.where(met>0,.30,np.where(tec,.86,1.))[:,None]+(ao*(.12+.17*ceu))[:,None]*V([.62,.74,1.12])+(np.clip(N@F,0,1)*.17*ao)[:,None]*V([.95,.72,.70])
        # pele: o sangue aparece na passagem da luz para a sombra; luz refletida quente embaixo
        ter=np.exp(-((nl-.05)/.24)**2)*(.35+.65*s)*ao;luz+=(pele*ter)[:,None]*V([.30,.075,.040])+(pele*np.clip(-N[:,1],0,1)*ao*.13)[:,None]*V([1.,.62,.45]);luz*=(.40+.60*ao)[:,None]
        rim=(np.clip(N@B,0,1)**1.3*fr**2.2*2.4+np.clip(N@B2,0,1)**1.4*fr**2.6*1.0)*(.25+.75*ao)
        hv=nz(K+VW);nh=np.clip((N*hv).sum(1),0,1);hf=nz(F+VW);nf=np.clip((N*hf).sum(1),0,1);R=2*(N*VW).sum(1)[:,None]*N-VW
        # cabelo: brilho em faixa, atravessado aos fios (dois lóbulos)
        T=V([0,-1.,0])+V([0,0,.25]);T=nz(T-(N0*(N0@T)[:,None]));fi=G.fios(S)*.55;T1=nz(T+N0*(.10+fi)[:,None]);T2=nz(T+N0*(-.16+fi*1.4)[:,None]);an_=lambda T_,p:np.sqrt(np.clip(1-(T_*hv).sum(1)**2,0,1))**p
        esp=pele*(nh**26*.085+nh**90*.10)*(.20+.80*s)+pele*nf**30*.03+tec*nh**10*.020*s;ecab=(cab*(.12+.88*s)*ao*np.clip(nl+.45,0,1))[:,None]*(an_(T1,170)[:,None]*.17*V([1.,.95,.85])+an_(T2,48)[:,None]*.30*np.clip(c*1.7,0,1))
        hz=R[:,1]+.05*G.ru(X,30.,3.,2);env=(ss(.05,.12,hz)*(1-.55*ss(.12,.9,hz))*.24+ss(.82,.95,R@K)*1.15*(.3+.7*s)+ss(.70,.90,R@F)*.22+ss(.0,-.7,hz)*.10+fr**4*.25)*met*(.25+.75*ao)
        x,y,z=S.T;ax=np.abs(x);lin=c**np.where(pele,2.12,np.where(cab,1.85,2.15))[:,None];lc=lin.mean(1,keepdims=True);lin=np.where((nomes=='cabelo')[:,None],lc+(lin-lc)*.80,lin);o=lin*luz+rim[:,None]*V([.72,.80,1.10])*(.22+.78*lin)*.9+esp[:,None]*V([1.,.93,.84])+ecab+env[:,None]*(.30+.70*lin/np.maximum(lin.max(1,keepdims=True),.05))*V([1.,.96,.90])
        # olho úmido: sombra da pálpebra e dois reflexos da janela
        if olho.any():
            RO.ATUAL=nome;g=RO.par();r_=.0142*g['olh'];u=(x-np.sign(x)*.0262+.0013)/r_;v=(y-.8893)/r_;fe=RO.fenda(ax,y);sb=.42+.58*ss(.0,.0036,-fe)*ss(.95,.10,v);oo=lin*(.86*sb*(.75+.25*s))[:,None]*V([1.05,1.,.97])
            ca=ss(.17,.10,np.hypot((u+.17)*1.,(v-.20)*.85))+.45*ss(.10,.05,np.hypot(u-.17,v+.17));oo+=ca[:,None]*V([.95,.97,1.])*.95+(ss(.45,.2,np.hypot(u,v+.10))*ss(-.35,-.05,-v)*.0)[:,None];oo+=(.10*ss(.30,.10,np.hypot(u*.9,v+.20)))[:,None]*lin*3.;o=np.where(olho[:,None],oo,o)
        bri=np.isin(nomes,['luz_l','chama','lamp']);o=np.where(bri[:,None],lin*1.6,o)
        o=o*1.10;o=o*.90;o=(o*(2.30*o+.05))/(o*(2.20*o+.62)+.11);l=(o@V([.30,.59,.11]))[:,None];o=l+(o-l)*1.10;return I,S,nomes,np.clip(o,0,1)**(1/2.2)*np.where(True,1.,1.)
    def salva(im,suf):
        w2=640;h2=round(w2*H/W);im=cv2.resize(im.reshape(H,W,4),(w2,h2),interpolation=cv2.INTER_AREA);a=im[...,3:];im[...,:3]=im[...,:3]/np.maximum(a,1e-4);cv2.imwrite(f'hd/{nome}{suf}.png',(np.clip(np.c_[im[...,:3][...,::-1].reshape(-1,3),a.reshape(-1,1)].reshape(h2,w2,4),0,1)*255+.5).astype('u1'))
    todos=np.arange(n);I,S,nomes,cor=quadro(todos,'');im=np.zeros((n,4),'f4');im[I,:3]=cor;im[I,3]=1;salva(im,'');print(nome,'base',len(I),round(time.time()-t0),flush=True)
    for e,suf,y_,ry,rx in(('fala','_f',.8440,.024,.026),('pisca','_p',.8895,.0165,.046)):
        m=(S[:,2]>.02)&(np.abs(S[:,1]-y_)<ry)&(np.abs(S[:,0])<rx);J,S2,nn,c2=quadro(I[m],e);r2=I[m][J];im2=np.zeros((n,4),'f4');im2[r2,:3]=c2;im2[r2,3]=1;dif=np.abs(im2-im).max(1)>.012;k=cv2.dilate(dif.reshape(H,W).astype('u1'),np.ones((9,9)));im2*=k.reshape(-1,1);salva(im2,suf)
    expr('');print(nome,'pronto',W,H,round(time.time()-t0),'s',flush=True)
if __name__=='__main__':
    for q in NOMES:desenha(q)
