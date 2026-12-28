# Retratos grandes das conversas, desenhados direto do volume (sem malha): nítidos em qualquer tamanho, com luz de estúdio, fundo
# transparente, boca aberta e olhos fechados.  uso: python3 retratos_hd.py [escala] nome...  ->  hd/nome.png, hd/nome_f.png, hd/nome_p.png
import sys,time;E_=float(sys.argv[1]);NOMES=sys.argv[2:];sys.argv=['x','/tmp/x.glb']
import numpy as np,cv2,moradores as M
from gente import V,nz,ss
G=M.G;G.HD=1;G.SERIO.update(('morvane','guarda','bruxa','isolda','baldo','valdo'));BLOCO=60000
METAL={'ouro':1.,'ouro_l':1.,'ouro_c':1.,'aco':1.,'elmo':1.,'couraca':1.,'couraca_m':.8,'manopla':1.,'lamina':1.,'lamina_i':1.,'panela':.8,'capacete':.35,'gema':1.2,'cristal':1.2,'lamp':1.}
SEM={'madeira','flamula','lamina','lamina_i','ouro_l','cesto','fruta','queijo','pao','lanterna','luz_l','picareta','vela','chama','bota','calca','greva','papel'}
def desenha(nome):
    t0=time.time();f=G.MO[nome]
    def campo(P):
        Q=np.concatenate([np.abs(P[...,:1]),P[...,1:]],-1);n=[];d=[]
        for a,b in f(P,Q):
            if a in SEM and not(a=='ouro_l' and nome=='anselmo'):continue
            if a in('ouro','cristal'):b=np.maximum(b,-(P[:,0]+.140))
            n.append(a);d.append(b.astype('f4'))
        return n,d
    def d1(P):
        _,ds=campo(P);d=ds[0]
        for e in ds[1:]:d=G.un(d,e,.0030)
        return d
    dist=lambda P:np.concatenate([d1(P[i:i+BLOCO].astype('f4')) for i in range(0,len(P),BLOCO)]) if len(P) else np.zeros(0,'f4')
    # topo da cabeça ou do chapéu, para o quadro
    g=np.stack(np.meshgrid(np.arange(-.11,.12,.008),np.arange(.95,1.19,.005),np.arange(-.11,.12,.012),indexing='ij'),-1).reshape(-1,3).astype('f4');ins=dist(g)<0;topo=g[ins,1].max() if ins.any() else .99
    y0,y1=.706,max(1.0,topo)+.010;L=.172;W=int(2*L*E_);H=int((y1-y0)*E_);an=np.radians(-15.);el=np.radians(3.5);fw=-V([np.sin(an)*np.cos(el),np.sin(el),np.cos(an)*np.cos(el)]);ri=V([np.cos(an),0,-np.sin(an)]);up=np.cross(ri,fw);C=V([0,.86,0])-fw*2.3
    ys,xs=np.mgrid[0:H,0:W];px=(xs+.5)/E_-L;py=y1-(ys+.5)/E_-.86;D=nz(fw*2.3+px[...,None]*ri+py[...,None]*up).reshape(-1,3);n=len(D);t=np.full(n,2.05);vivo=np.arange(n);hit=np.zeros(n,bool)
    for k in range(90):
        if not len(vivo):break
        d=dist(C+D[vivo]*t[vivo,None]);t[vivo]+=np.clip(d*.72,-.004,.03);ok=np.abs(d)<.00022;hit[vivo[ok]]=True;vivo=vivo[~ok&(t[vivo]<2.62)]
    q=vivo[dist(C+D[vivo]*t[vivo,None])<.0012] if len(vivo) else vivo;hit[q]=True
    I=np.nonzero(hit)[0];X=C+D[I]*t[I,None];k_=V([[1,-1,-1],[-1,-1,1],[-1,1,-1],[1,1,1]]);N=nz(sum(k_[i]*dist(X+k_[i]*.0009)[:,None] for i in range(4)));VW=-D[I]
    nm=None;ip=[]
    for i in range(0,len(X),BLOCO):nm,ds=campo(X[i:i+BLOCO].astype('f4'));ip.append(np.argmin(np.stack(ds,-1),-1))
    ip=np.concatenate(ip);print(nome,'pontos',len(I),round(time.time()-t0),flush=True)
    def cores(expr,mask=None):
        G.EXPR=expr;c=np.zeros((len(X),3))
        for k in np.unique(ip):
            m=ip==k
            if mask is not None:m&=mask
            if m.any():c[m]=G.pinta(nome,nm[k],X[m],N[m])
        G.EXPR='';return np.clip(c,0,1)
    nomes=np.array(nm)[ip];tecido=~np.isin(nomes,['pele','pele_mao','cabelo','pluma','gema','cristal'])&~np.isin(nomes,list(METAL));N0=N;h_=lambda P:G.ru(P,150.,7.,2)*.6+G.ru(P,420.,2.,1)*.4;b0=h_(X);gb=np.stack([(h_(X+V(e)*.0012)-b0) for e in((1,0,0),(0,1,0),(0,0,1))],-1);N=nz(N-(gb-(gb*N).sum(1,keepdims=True)*N)*(np.where(tecido,.85,np.where(nomes=='pele',.10,.25)))[:,None])
    ao=np.zeros(len(X));w=0
    for e,pw in((.008,1.),(.022,.9),(.055,.7)):
        for dv in(V((0,0,0)),V((.7,.2,0)),V((-.7,.2,0)),V((0,.3,.7))):ao+=pw*np.clip(dist(X+nz(N0+dv)*e)/e,0,1);w+=pw
    ao=np.clip(ao/w*1.28,0,1)
    K=nz(V([-.62,.72,.80]));s=np.ones(len(X));tt=np.full(len(X),.006)
    for _ in range(16):d=dist(X+N*.002+K*tt[:,None]);s=np.minimum(s,np.clip(9.*d/tt+.12,0,1));tt+=np.clip(d,.006,.03)
    s=s*s*(3-2*s);nl=N@K;F=nz(V([.85,.15,.65]));B=nz(V([.75,.45,-.75]));B2=nz(V([-.8,.35,-.75]));fr=np.clip(1-(N*VW).sum(1),0,1)
    nomes=np.array(nm)[ip];pele=(nomes=='pele')|(nomes=='pele_mao');cab=np.isin(nomes,['cabelo','pluma']);met=np.array([METAL.get(a,0.) for a in nm])[ip]
    wrap=np.where(pele,np.clip((nl+.28)/1.28,0,1),np.clip((nl+.08)/1.08,0,1));dif=wrap*(.18+.82*s)
    luz=dif[:,None]*V([1.12,1.00,.84])*1.10+(.27*(.55+.45*N[:,1])*ao)[:,None]*V([.80,.86,1.12])+(np.clip(N@F,0,1)*.20*ao)[:,None]*V([.75,.82,1.1])
    luz+=(pele*np.exp(-((nl-.02)/.22)**2)*.16*ao)[:,None]*V([1.,.30,.20]);luz*=(.52+.48*ao)[:,None]
    rim=(np.clip(N@B,0,1)**1.5*fr**1.6*1.6+np.clip(N@B2,0,1)**1.5*fr**2*.55)*(.35+.65*ao)
    hv=nz(K+VW);nh=np.clip((N*hv).sum(1),0,1);R=2*(N*VW).sum(1)[:,None]*N-VW
    esp=(nh**38*.10*pele+nh**22*.20*cab+(~pele&~cab)*nh**14*.035)*(.25+.75*s);env=(ss(.0,1.,R[:,1])*.22+ss(.90,.995,R@K)*.95+ss(.86,.98,R@F)*.22)*met*ao
    ol=pele*(X[:,2]>.05)*(np.hypot(np.abs(X[:,0])-.0265,X[:,1]-.8895)<.0115);esp=esp+ol*nh**60*.55
    def final(c):
        lin=c**2.1;o=lin*luz*1.10+rim[:,None]*V([.80,.86,1.15])*(.30+.70*lin)+esp[:,None]*V([1.,.95,.85])+(env[:,None]*(.35+.65*lin/np.maximum(lin.max(1,keepdims=True),.05)))*V([1.,.97,.92])
        bri=np.isin(nomes,['luz_l','chama','lamp']);o=np.where(bri[:,None],lin*1.6,o);o=o*(1+o*.10)/(1+o*.26);return np.clip(o,0,1)**(1/2.2)
    def salva(c,m,suf):
        im=np.zeros((n,4),'f4');im[I[m],:3]=c[m]*1.;im[I[m],3]=1;im=im.reshape(H,W,4);w2,h2=660,round(660*H/W);im=cv2.resize(im,(w2,h2),interpolation=cv2.INTER_AREA);a=im[...,3:];im[...,:3]=im[...,:3]/np.maximum(a,1e-4);cv2.imwrite(f'hd/{nome}{suf}.png',(np.clip(np.c_[im[...,:3][...,::-1].reshape(-1,3),a.reshape(-1,1)].reshape(h2,w2,4),0,1)*255+.5).astype('u1'))
    T_=np.ones(len(X),bool);c0=final(cores(''));salva(c0,T_,'')
    for e,suf,y_,ry in(('fala','_f',.8452,.017),('pisca','_p',.8895,.016)):
        m=(nomes=='pele')&(X[:,2]>.02)&(np.abs(X[:,1]-y_)<ry)&(np.abs(X[:,0])<(.022 if suf=='_f' else .046));salva(final(cores(e,m)),m,suf)
    print(nome,'pronto',W,H,round(time.time()-t0),'s',flush=True)
if __name__=='__main__':
    for q in NOMES:desenha(q)
