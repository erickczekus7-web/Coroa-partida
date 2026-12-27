# Interiores (igreja, loja, estábulo e casa) num arquivo só; cada sala fica 20 unidades à direita da anterior.  uso: python3 interior.py saida.glb [rapido]
import sys
src=open('vila.py').read();sys.argv=[sys.argv[0],sys.argv[1]]+(['rapido'] if 'rapido' in sys.argv else [])
exec(src[:src.index("print('pronto para montar'")].replace("('brilha','solido'","('brilha','ceu','facho','solido'"))
sl_=open('vila_lugares.py').read();exec(sl_[:sl_.index('# ---- mata, moitas')]);sp_=open('pantano_lugares.py').read();exec(sp_[:sp_.index('# ---- distribuição')])
for k in PT:PT[k].clear()
CHAM.clear();LUZES.clear();CLAR=[];LZ=[];FOGOS=[]
al=lambda x,z:0.
painel_=painel
def painel(o,u,v,nu,nv,cor,can=ROUGH,k='solido',mancha=None,esc=.8):painel_(o,u,v,nu,nv,cor,.72 if can==ROUGH else can,k,mancha,esc)
H=2.9;OURO='e2b040'
def lampada(x,y,z,cor='ffb870',i=1.,r=2.4):LZ.append((*TF[-1][1]+TF[-1][0]@V([x,y,z],float),*hx(cor)**2,i,r))
def vela(x,y,z,h=.12,cera='efe4c8',luz_=0):
    tubo([(x,y,z),(x,y+h,z)],[.020,.017],cera,7,can=ROUGH,liso=True,tampa=True);bola((x,y+h+.030,z),(.011,.026,.011),'ffd070',1,k='brilha');P_=TF[-1][1]+TF[-1][0]@V([x,y+h+.03,z],float);CLAR.append((*P_,1.,.62,.28,.36));luz_ and lampada(x,y+h+.05,z,'ffb060',luz_,1.3)
def lampiao_teto(x,z,y=2.05,i=1.1):
    tubo([(x,H,z),(x,y+.18,z)],[.010,.010],'332f30',4,can=ROUGH,liso=True);lanterna(x,y,z,1.35);a,b,c=LUZES.pop();CLAR.append((a,b,c,1.,.66,.32,.75));lampada(x,y-.12,z,'ffb468',i,2.6)
def tabuado(x0,x1,z0,z1,cor,w=.30,var=.13):  # tábuas ao longo de x
    z=z0;i=0
    while z<z1-.01:
        x=x0-(i%3)*.9
        while x<x1:
            L=rng.uniform(1.9,2.9);a,b=max(x,x0),min(x+L,x1)
            if b-a>.08:viga((a+.006,-.03,z+w/2),(b-.006,-.03,z+w/2),w-.012,.06,cor,ch=.12,var=var,seg=max(1,int((b-a)/.16)));[bola((q,.001,z+w/2+s*w*.32),(.012,.004,.012),'3a2c22',0,ROUGH) for q in(a+.06,b-.06) for s in(-1,1)]
            x+=L
        z+=w;i+=1
def lajeado(x0,x1,z0,z1,cores,t=.52):
    nz_=round((z1-z0)/t);nx_=round((x1-x0)/t);tx,tz=(x1-x0)/nx_,(z1-z0)/nz_
    for j in range(nz_):
        for i in range(nx_):
            x,z=x0+(i+.5)*tx,z0+(j+.5)*tz;c=cores[rng.integers(len(cores))] if len(cores)>2 else cores[(i+j)%2]
            for a in(-.25,.25):
                pass
            painel((x-tx/2+.008,0,z+tz/2-.008),(tx-.016,0,0),(0,0,-tz+.016),4,4,c,mancha=lambda P,C:np.clip(C*(.90+.22*fb(P,2.6,x*3+z,3))[:,None],0,1));
    painel((x0,-.012,z1),(x1-x0,0,0),(0,0,z0-z1),20,16,'4a443c')
def parede_f(x0,x1,z,cor,furos=(),y1=H,can=ROUGH,base=None):  # parede do fundo com buracos (x,y,w,h)
    xs=sorted({x0,x1,*[f[0]-f[2]/2 for f in furos],*[f[0]+f[2]/2 for f in furos]});ys=sorted({0.,y1,*[f[1]-f[3]/2 for f in furos],*[f[1]+f[3]/2 for f in furos]})
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(ys,ys[1:]):
            m,n=(a+b)/2,(c+d)/2
            if any(abs(m-f[0])<f[2]/2 and abs(n-f[1])<f[3]/2 for f in furos):continue
            painel((a,c,z),(b-a,0,0),(0,d-c,0),max(1,int((b-a)/.13)),max(1,int((d-c)/.13)),cor,can,mancha=sujo(0,.6))
def ceu_janela(x,y,z,w,h,quad=(2,3),arco=False,cores=None,facho=True,mold=CARV):
    """janela do fundo: céu claro, caixilho; o facho e a mancha de sol são ligados pelo jogo durante o dia"""
    if cores is None:painel((x-w/2,y-h/2,z-.10),(w,0,0),(0,h,0),6,6,'bfe0ff',k='ceu',mancha=lambda P,C:hx('fff2c8')*(1-(t:=ss(y-h/2,y+h/2,P[:,1:2])))+hx('8ec4f4')*t)
    else:
        nx,ny=cores[1],cores[2]
        for i in range(nx):
            for j in range(ny):a=x-w/2+w*i/nx;b=y-h/2+h*j/ny;c=cores[0][(i*3+j*5+i*j)%len(cores[0])];painel((a+.006,b+.006,z-.09),(w/nx-.012,0,0),(0,h/ny-.012,0),1,1,c,k='ceu');
        painel((x-w/2,y-h/2,z-.095),(w,0,0),(0,h,0),1,1,'14100c',k='solido')
    for s in(-1,1):viga((x+s*(w/2+.045),y-h/2-.05,z+.03),(x+s*(w/2+.045),y+h/2+.05,z+.03),.09,.12,mold,(0,0,1),seg=4,can=WOOD if mold==CARV else ROUGH);viga((x+s*w/2,y-h/2,z-.05),(x+s*w/2,y+h/2,z-.05),.02,.12,mold,(0,0,1),seg=3)
    viga((x-w/2-.10,y+h/2+.05,z+.03),(x+w/2+.10,y+h/2+.05,z+.03),.12,.10,mold,seg=4,can=WOOD if mold==CARV else ROUGH);viga((x-w/2-.12,y-h/2-.04,z+.07),(x+w/2+.12,y-h/2-.04,z+.07),.20,.07,mold,seg=4,can=WOOD if mold==CARV else ROUGH)
    if cores is None:
        for i in range(1,quad[0]):viga((x-w/2+w*i/quad[0],y-h/2,z-.05),(x-w/2+w*i/quad[0],y+h/2,z-.05),.032,.04,'4a2f1a',(0,0,1),seg=1)
        for j in range(1,quad[1]):viga((x-w/2,y-h/2+h*j/quad[1],z-.05),(x+w/2,y-h/2+h*j/quad[1],z-.05),.04,.028,'4a2f1a',seg=1)
    if facho:  # sol entrando: vem de trás, desce para a frente e um pouco para a direita
        d=V([.28,-1.,.95]);q=cores[1:] if cores else quad
        for i in range(q[0]):
            for j in range(q[1]):
                a0,a1=x-w/2+w*(i+.10)/q[0],x-w/2+w*(i+.90)/q[0];b0,b1=y-h/2+h*(j+.10)/q[1],y-h/2+h*(j+.90)/q[1];c=hx(cores[0][(i*3+j*5+i*j)%len(cores[0])]) if cores else hx('ffdf9a');P=V([p+d*(p[1]-.014) for p in(V([a0,b0,z]),V([a1,b0,z]),V([a1,b1,z]),V([a0,b1,z]))]);add(P,np.tile([0,1.,0],(4,1)),c,[(0,1,2),(0,2,3)],'facho',np.tile([.55,1.],(4,1)))
        c=hx('ffe8b8');
        for k in range(3):
            t=(k+.5)/3;xx=x-w/2+w*t;P=[];U=[]
            for s,(yy) in enumerate((y+h/2,y-h/2)):
                L=yy-.02;P+=[(xx-w*.16,yy,z+.02),(xx+w*.16,yy,z+.02),tuple(V([xx+w*.16,yy,z])+d*L),tuple(V([xx-w*.16,yy,z])+d*L)];U+=[(.085,1.),(.085,1.),(.0,1.),(.0,1.)]
                add(V(P[-4:]),np.tile([0,1.,0],(4,1)),c,[(0,1,2),(0,2,3)],'facho',V(U[-4:]))
def sala(nome,cor_l,cor_t,furos=(),can=ROUGH,topo=CARV,zf=1.2,zp=8.75):
    for s,x in((1,0.),(-1,10.)):  # laterais, vistas por dentro
        a,b=((x,0,zp),(0,0,zf-zp)) if s>0 else ((x,0,zf),(0,0,zp-zf));painel(a,b,(0,H,0),56,22,cor_l,can,mancha=sujo(0,.6));caixa((x-s*.11,H/2,(zf+zp)/2),(.10,H/2,(zp-zf)/2),topo,2,can=can,seg=1) if False else None
        viga((x-s*.10,H+.02,zf-.2),(x-s*.10,H+.02,zp),.24,.10,topo,seg=8,can=can if topo!=CARV else WOOD);painel((x-s*.02 if s>0 else x+.02-.22,0,zp),(.22 if s<0 else .22,0,0),(0,H,0),1,8,cor_t,can) if False else None
        viga((x-s*.10,0,zp+.02),(x-s*.10,H+.05,zp+.02),.24,.16,topo,(0,0,1),seg=8,can=can if topo!=CARV else WOOD)
    viga((-.2,H+.02,zf-.10),(10.2,H+.02,zf-.10),.24,.10,topo,seg=20,can=can if topo!=CARV else WOOD)
    viga((-.2,-.10,zp+.06),(10.2,-.10,zp+.06),.14,.24,topo,seg=20,can=can if topo!=CARV else WOOD);viga((4.1,.02,zp+.10),(5.9,.02,zp+.10),.34,.07,'8a6a44' if topo==CARV else 'a69c88',seg=6)
def tapete(x0,x1,z0,z1,cor,borda,meio=None):
    n,m=max(4,int((x1-x0)/.09)),max(4,int((z1-z0)/.09))
    def pin(P,C):
        d=np.minimum(np.minimum(P[:,0]-x0,x1-P[:,0]),np.minimum(P[:,2]-z0,z1-P[:,2]));c=np.where(((d>.07)&(d<.15))[:,None],hx(borda),hx(cor));
        if meio:u=np.abs(((P[:,0]-(x0+x1)/2)*1.6)%.6-.3)+np.abs(((P[:,2]-(z0+z1)/2)*1.6)%.6-.3);c=np.where(((d>.2)&(u<.11))[:,None],hx(meio),c)
        return c*(.9+.14*fb(P,9.,2.,2))[:,None]
    painel((x0,.022,z1),(x1-x0,0,0),(0,0,z0-z1),n,m,cor,ROUGH,mancha=pin)
    for s in(x0,x1):[viga((s,.012,z),(s+(.07 if s==x1 else -.07),.008,z+rng.normal(0,.008)),.02,.01,borda,seg=1) for z in np.arange(z0+.04,z1,.075)]
def frasco(x,y,z,cor,e=1.,t=0):
    if t==0:tubo([(x,y,z),(x,y+.02*e,z),(x,y+.10*e,z),(x,y+.135*e,z),(x,y+.18*e,z)],V([.040,.058,.052,.020,.020])*e,cor,10,can=ROUGH,liso=True);tubo([(x,y+.175*e,z),(x,y+.205*e,z)],[.017*e,.017*e],'8a6238',6,tampa=True)
    elif t==1:tubo([(x,y,z),(x,y+.13*e,z),(x,y+.15*e,z)],V([.045,.045,.030])*e,cor,9,can=ROUGH,liso=True);tubo([(x,y+.148*e,z),(x,y+.18*e,z)],[.034*e,.034*e],'c8b48a',8,tampa=True)
    else:tubo([(x,y,z),(x,y+.05*e,z),(x,y+.11*e,z),(x,y+.13*e,z)],V([.035,.065,.050,.038])*e,cor,10,can=CLAY,liso=True)
VID=('c8323a','3a8a5a','3a6ac0','c89030','8a4ab0','d8d0c0','2a9a9a','e07a3a')
def livros(x0,x1,y,z,prof=.16):
    x=x0
    while x<x1-.03:
        w=rng.uniform(.025,.055);h=rng.uniform(.16,.24)
        if rng.random()<.10:x+=.07;continue
        g=rng.normal(0,.05) if rng.random()<.2 else 0;viga((x+w/2,y,z),(x+w/2+g,y+h,z),w-.004,prof,('7a2a2a','2a4a6a','3a5a3a','6a4a2a','4a2a5a','8a6a3a','2a2a30')[rng.integers(7)],(0,0,1),can=ROUGH,ch=.15,seg=1);x+=w
def estante(x,z,w,n,encher,h=.46,prof=.30,cor='7a5230',y0=.10):
    T_=y0+n*h
    for s in(-1,1):viga((x+s*w/2,0,z),(x+s*w/2,T_+.05,z),.05,prof,cor,(0,0,1),seg=5)
    painel((x-w/2,0,z-prof/2+.02),(w,0,0),(0,T_,0),8,10,'4a3220',WOOD)
    for i in range(n+1):viga((x-w/2,y0+i*h,z),(x+w/2,y0+i*h,z),prof,.035,cor,seg=6)
    viga((x-w/2-.05,T_+.07,z+.02),(x+w/2+.05,T_+.07,z+.02),prof+.08,.06,cor,seg=6)
    for i in range(n):encher(i,x-w/2+.06,x+w/2-.06,y0+i*h+.018,z)
def mesa(x,z,w,d,h=.56,cor='8a5e34',toalha=None):
    for a in(-1,1):
        for b in(-1,1):viga((x+a*(w/2-.07),0,z+b*(d/2-.07)),(x+a*(w/2-.07),h-.04,z+b*(d/2-.07)),.075,.075,cor,(0,0,1),seg=2)
    n=max(3,int(d/.17));[viga((x-w/2,h,z-d/2+d*(k+.5)/n),(x+w/2,h,z-d/2+d*(k+.5)/n),d/n-.006,.05,cor,seg=int(w/.2)+1) for k in range(n)];viga((x-w/2+.08,h-.07,z+d/2-.05),(x+w/2-.08,h-.07,z+d/2-.05),.03,.09,cor,seg=3)
    if toalha:painel((x-w*.28,h+.030,z+d/2+.005),(w*.56,0,0),(0,0,-d-.01),6,6,toalha);painel((x-w*.28,h-.17,z+d/2+.012),(w*.56,0,0),(0,.20,0),6,2,toalha)
def cadeira(x,z,g=0,cor='7a5232'):
    with em(x,0,z,g):
        for a in(-1,1):viga((a*.13,0,.13),(a*.13,.32,.13),.04,.04,cor,(0,0,1),seg=1);viga((a*.13,0,-.13),(a*.14,.78,-.17),.04,.04,cor,(0,0,1),seg=2)
        viga((-.16,.34,0),(.16,.34,0),.32,.035,cor,seg=2);[viga((-.13,y,-.165),(.13,y,-.165),.03,.07,cor,seg=1) for y in(.52,.68)]
def castical(x,z,h=1.15,n=3):
    tubo([(x,0,z),(x,.05,z),(x,.09,z),(x,h,z)],[.13,.11,.025,.020],OURO,9,can=ROUGH,liso=True)
    if n>1:tubo([(x-.20,h+.06,z),(x-.17,h-.02,z),(x,h-.10,z),(x+.17,h-.02,z),(x+.20,h+.06,z)],[.014]*5,OURO,6,can=ROUGH,liso=True)
    for k in range(n):u=(k-(n-1)/2)*.20;vela(x+u,h+(.06 if k!=(n-1)/2 else 0),z,.15,luz_=.35 if k==n//2 else 0)
def saco(x,z,cor='c8b48a',e=1.,topo='e8d8b0'):tubo([(x,0,z),(x,.10*e,z),(x,.22*e,z),(x,.28*e,z)],V([.11,.135,.11,.075])*e,cor,11,can=ROUGH);bola((x,.265*e,z),V([.075,.04,.075])*e,topo,1)
# ======== IGREJA ========
def igreja_():
    PCi=('b8ae98','a89e88','c8bea6','9a907c');vit=(('e0484a','3f7ae0','f0c040','50b070','a060d0','f08040'),3,7)
    F=[(1.45,1.55,.72,1.75),(3.0,1.55,.72,1.75),(7.0,1.55,.72,1.75),(8.55,1.55,.72,1.75)];lajeado(0,10,1.2,8.75,('b4aa94','a0967f'),.52);parede_f(0,10,1.2,'c8bda4',F);sala('igreja','c4b99f','b0a68e',topo='b8ae98')
    for f in F:ceu_janela(f[0],f[1],1.2,f[2],f[3],cores=vit,mold='b8ae98')
    # rosácea e arco do altar
    an=np.linspace(0,6.283,25)
    for k in range(12):
        a0,a1=k/12*6.283,(k+1)/12*6.283
        for r0,r1,j in((.10,.36,0),(.38,.60,1)):P=V([(5+np.cos(a)*r,2.08+np.sin(a)*r,1.235) for a,r in((a0+.03,r0),(a1-.03,r0),(a1-.03,r1),(a0+.03,r1))]);add(P,np.tile([0,0,1.],(4,1)),hx(vit[0][(k*(1+j)+j*3)%6]),[(0,1,2),(0,2,3)],'ceu')
    tubo(np.stack([5+np.cos(an)*.66,2.08+np.sin(an)*.66,0*an+1.25],1),[.065]*25,'c8bea6',8,can=ROUGH);painel((4.4,1.48,1.225),(1.2,0,0),(0,1.2,0),6,6,'2a241c')
    for k in range(6):g=k*np.pi/6;viga((5-np.cos(g)*.62,2.08-np.sin(g)*.62,1.255),(5+np.cos(g)*.62,2.08+np.sin(g)*.62,1.255),.03,.03,'8a806c',(0,0,1),can=ROUGH,seg=1)
    for x in(.32,2.22,3.86,6.14,7.78,9.68):  # colunas
        z=1.42;caixa((x,.10,z),(.19,.10,.19),'a89e88',can=ROUGH,ch=.2);tubo([(x,.2,z),(x,.27,z),(x,1.3,z),(x,2.42,z)],[.155,.125,.120,.115],'c4b99f',14,can=ROUGH,var=.04);tubo([(x,2.40,z),(x,2.47,z),(x,2.58,z)],[.12,.17,.20],'b8ae98',12,can=ROUGH,liso=True);caixa((x,2.65,z),(.22,.07,.20),'a89e88',can=ROUGH,ch=.2)
    for a,b in((2.22,3.86),(6.14,7.78)):[viga((a+(b-a)*k/6,2.78,1.42),(a+(b-a)*(k+1)/6,2.78,1.42),.26,.14,PCi[k%4],can=ROUGH,ch=.2,seg=1) for k in range(6)]
    # presbitério, altar e tapete azul
    viga((3.2,.045,2.95),(6.8,.045,2.95),1.95,.09,'b0a68e',can=ROUGH,ch=.1,seg=14);tapete(4.35,5.65,3.95,8.6,'2f5a9a','e2b040','4a78ba');tapete(4.1,5.9,2.15,3.05,'2f5a9a','e2b040')if False else None
    caixa((5,.50,3.42),(.95,.40,.27),'b4aa94',0,can=ROUGH,ch=.08,seg=8);viga((3.98,.94,3.42),(6.02,.94,3.42),.66,.09,'cfc5ad',can=ROUGH,seg=10);painel((4.05,.992,3.76),(1.9,0,0),(0,0,-.68),10,4,'f6f0e2');painel((4.05,.62,3.765),(1.9,0,0),(0,.375,0),16,4,'f6f0e2',mancha=lambda P,C:np.where((np.abs(P[:,1:2]-.68)<.035),hx(OURO),hx('f6f0e2')));viga((4.92,.80,3.785),(5.08,.80,3.785),.012,.05,OURO,can=ROUGH,seg=1) if False else None
    for y0,y1,w in((.70,.92,.05),):viga((5,.64,3.775),(5,.95,3.775),.05,.012,OURO,(0,0,1),can=ROUGH,seg=1);viga((4.90,.84,3.775),(5.10,.84,3.775),.012,.05,OURO,can=ROUGH,seg=1)
    tubo([(5,1.0,3.30),(5,1.05,3.30),(5,1.08,3.30),(5,1.62,3.30)],[.10,.08,.022,.020],OURO,8,can=ROUGH,liso=True);viga((4.84,1.44,3.30),(5.16,1.44,3.30),.035,.045,OURO,can=ROUGH,seg=1)
    for x in(4.22,4.40,5.60,5.78):vela(x,1.0,3.36,.12+.06*(x%.4>.2),luz_=.35 if x in(4.22,5.78) else 0)
    viga((5.30,1.03,3.50),(5.56,1.03,3.50),.24,.05,'7a2a2a',can=ROUGH,seg=1);painel((5.30,1.062,3.61),(.25,0,0),(0,0,-.21),2,2,'f4ecd8')
    castical(3.55,2.75);castical(6.45,2.75)
    # fonte da cura
    with em(8.35,0,3.0):
        tubo([(0,0,0),(0,.06,0),(0,.10,0),(0,.45,0),(0,.52,0),(0,.66,0),(0,.70,0)],[.32,.30,.15,.13,.30,.42,.43],'c4b99f',18,can=ROUGH,liso=True);a=np.linspace(0,6.283,21);add(V([(0,.655,0)]+[(np.cos(q)*.38,.655,np.sin(q)*.38) for q in a]),np.tile([0,1.,0],(22,1)),np.vstack([hx('d8fff4'),np.tile(hx('58d0c0'),(21,1))]),[(0,k+1,k) for k in range(1,21)],'brilha');CLAR.append((*(TF[-1][1]+V([0,.7,0])),.3,1.,.85,.9));lampada(0,.95,0,'60e8d0',.5,1.2);FOGOS.append((TF[-1][1][0],.72,TF[-1][1][2],-1.))
    with em(1.65,0,3.0):  # velário
        for j in range(3):
            viga((-.5,.42+.20*j,.16-.17*j),(.5,.42+.20*j,.16-.17*j),.15,.035,'4a4446',can=ROUGH,seg=3)
            for k in range(6):vela(-.42+.168*k,.44+.20*j,.16-.17*j,rng.uniform(.05,.12),('efe4c8','c8424a')[k%2])
        for s in(-1,1):viga((s*.47,0,.2),(s*.47,.86,-.2),.04,.04,'4a4446',(0,0,1),can=ROUGH,seg=2)
        lampada(0,1.0,.15,'ff9a50',.6,1.4)
    # bancos dos dois lados do tapete
    for z in(5.1,6.05,7.0,7.95):
        for x0,x1 in((.35,2.75),(7.25,9.65)):
            viga((x0,.34,z),(x1,.34,z),.32,.05,'7a5030',seg=10);viga((x0,.66,z+.17),(x1,.66,z+.17),.045,.36,'7a5030',(0,1,0),seg=10)
            for x in(x0+.03,x1-.03):viga((x,0,z),(x,.40,z),.05,.36,'6a4426',(0,0,1),seg=2);viga((x,.40,z+.13),(x,.88,z+.18),.05,.10,'6a4426',(0,0,1),seg=2)
    for x in(2.6,7.4):  # lustres
        tubo([(x,H,5.4),(x,2.32,5.4)],[.012,.012],'4a4446',4,can=ROUGH,liso=True);a=np.linspace(0,6.283,17);tubo(np.stack([x+np.cos(a)*.42,0*a+2.25,5.4+np.sin(a)*.42],1),[.022]*17,OURO,6,can=ROUGH,liso=True)
        for k in range(8):b=k/8*6.283;vela(x+np.cos(b)*.42,2.27,5.4+np.sin(b)*.42,.10)
        for k in range(4):b=k*np.pi/2;tubo([(x+np.cos(b)*.42,2.25,5.4+np.sin(b)*.42),(x,2.55,5.4)],[.008,.008],'4a4446',3,liso=True)
        lampada(x,2.2,5.4,'ffb868',1.0,2.8)
    for s,x in((1,.02),(-1,9.98)):  # estandartes e tochas nas laterais
        for z in(4.0,6.5):
            with em(x,0,z,s*np.pi/2):painel((-.32,1.05,.04),(.64,0,0),(0,1.35,0),6,10,'2f5a9a',mancha=lambda P,C:np.where((np.abs(np.abs(P[:,0:1])-.27)<.03)|(P[:,1:2]<1.13),hx(OURO),hx('2f5a9a')));viga((0,1.45,.06),(0,2.05,.06),.05,.01,'f4e8c0',(0,0,1),seg=1);viga((-.15,1.85,.06),(.15,1.85,.06),.01,.05,'f4e8c0',seg=1);viga((-.40,2.42,.06),(.40,2.42,.06),.04,.04,OURO,can=ROUGH,seg=1)
    for x,z in((3.35,3.75),(6.65,3.75)):vaso(x,z,1.25,0,('fff6e0','f59ac0'))
igreja_.nome='cura'
# ======== LOJA ========
def loja_():
    tabuado(0,10,1.2,8.75,'8a6240');F=[(8.9,1.62,.95,.85)];parede_f(0,10,1.2,'e2cd9c',F);sala('loja','dcc694','c8b080');[ceu_janela(*f[:2],1.2,*f[2:]) for f in F]
    for x in(.05,2.45,5.0,7.55,9.95):viga((x,0,1.25),(x,H,1.25),.13,.10,CARV,(0,0,1),seg=9)
    viga((0,.08,1.24),(10,.08,1.24),.07,.16,CARV,seg=20)
    for s,x in((1,.03),(-1,9.97)):[viga((x,0,z),(x,H,z),.13,.09,CARV,(1,0,0),seg=9) for z in(3.0,5.6,8.0)]
    def cheia(i,x0,x1,y,z):
        if i==0:
            x=x0+.12
            while x<x1-.05:[caixote,lambda a,b,s,q:tubo([(a,y,b),(a,y+.10,b),(a,y+.24,b),(a,y+.28,b)],[.09,.125,.10,.06],('b8663c','8a9a9a','c8a06a')[rng.integers(3)],10,can=CLAY,liso=True)][1](x,z,0,0);x+=.29
        elif i==4:livros(x0,x1-.4,y,z);[tubo([(x1-.33+.07*k,y+.04,z-.10),(x1-.33+.07*k,y+.04,z+.12)],[.032,.032],'e8d8b0',8,can=ROUGH,tampa=True) for k in range(5)]
        else:
            x=x0+.05
            while x<x1:frasco(x,y,z+rng.normal(0,.02),VID[rng.integers(8)],rng.uniform(1.,1.35),int(rng.choice([0,0,1,2])));x+=rng.uniform(.13,.19)
    estante(1.25,1.45,2.1,5,cheia);estante(3.73,1.45,2.3,5,cheia);estante(6.28,1.45,2.3,5,cheia)
    # balcão
    viga((2.7,.86,3.42),(7.3,.86,3.42),.68,.075,'9a6a3a',seg=22);painel((2.8,0,3.70),(4.4,0,0),(0,.83,0),24,6,'7a5030',WOOD);[viga((2.8+.4*k,.04,3.72),(2.8+.4*k,.82,3.72),.06,.05,'6a4426',(0,0,1),seg=3) for k in range(12)];[viga((2.78,y,3.72),(7.22,y,3.72),.05,.07,'6a4426',seg=14) for y in(.05,.78)]
    for s,x in((1,2.8),(-1,7.2)):painel(*(((x,0,3.1),(0,0,.6)) if s>0 else ((x,0,3.7),(0,0,-.6))),(0,.83,0),4,5,'7a5030',WOOD)
    for k,c in enumerate(('c8323a','c8323a','3a8a5a','3a6ac0')):frasco(3.05+.17*k,.90,3.45+.05*(k%2),c,1.35)
    for k in range(4):  # selos (cristais) numa bandeja
        x=6.35+.18*k;d=.075;P=V([(0,d*1.5,0),(d*.7,0,0),(0,0,d*.7),(-d*.7,0,0),(0,0,-d*.7),(0,-d*.7,0)])+V([x,.99,3.46]);I=[(0,2,1),(0,3,2),(0,4,3),(0,1,4),(5,1,2),(5,2,3),(5,3,4),(5,4,1)];add(np.concatenate([P[list(t)] for t in I]),np.repeat(V([[0,1,0]]),24,0),np.repeat(V([hx('8fe0ff')*(.6+.09*i) for i in range(8)]),3,0),np.arange(24).reshape(-1,3),'brilha')
    viga((6.2,.905,3.46),(7.05,.905,3.46),.26,.02,'4a2c5a',can=ROUGH,seg=3);CLAR.append((*(TF[-1][1]+V([6.62,.92,3.5])),.4,.8,1.,.6))
    with em(4.05,.90,3.40):  # balança
        tubo([(0,0,0),(0,.03,0),(0,.05,0),(0,.42,0)],[.09,.08,.016,.013],OURO,8,can=ROUGH,liso=True);viga((-.22,.40,0),(.22,.43,0),.02,.025,OURO,can=ROUGH,seg=1)
        for s in(-1,1):y=.415+.015*s;[tubo([(s*.21,y,0),(s*.21+np.cos(a)*.075,y-.20,np.sin(a)*.075)],[.003,.003],'c8a050',3,liso=True) for a in(0,2.1,4.2)];tubo([(s*.21,y-.215,0),(s*.21,y-.20,0)],[.02,.08],OURO,10,can=ROUGH,liso=True)
    for k in range(14):a=rng.normal(0,.09,2);tubo([(5.75+a[0],.898+.012*(k%4),3.52+a[1]*.6),(5.75+a[0],.910+.012*(k%4),3.52+a[1]*.6)],[.030,.030],'f0c040',8,can=ROUGH,tampa=True,liso=True)
    viga((5.15,.92,3.40),(5.45,.92,3.40),.34,.035,'f0e4c4',can=ROUGH,seg=1);viga((5.13,.945,3.40),(5.29,.95,3.40),.32,.02,'fff8e4',can=ROUGH,seg=1);tubo([(5.5,.90,3.28),(5.5,.96,3.28)],[.035,.028],'2a2a3a',7,can=ROUGH);tubo([(5.5,.95,3.28),(5.58,1.14,3.22)],[.004,.016],'f4f0e8',4)
    # frente: barris, caixotes, sacos, armas e armadura
    for x,z,e in((.55,7.9,1.25),(.95,7.35,1.1),(.5,6.9,1.2)):barril(x,z,e)
    for x,z,g,c in((.62,5.9,.1,('c8322a','d84a30')),(.62,5.35,-.1,('e8a02c','f0b840')),(.62,4.8,.05,('6a9a3a','84b04a'))):caixote(x,z,.23,0,g,c)
    for x,z,c in((.45,4.1,'c8b48a'),(.85,4.0,'d8c8a0'),(.6,3.7,'b8a070')):saco(x,z,c,1.15)
    with em(9.55,0,4.55):  # cabide de armas
        viga((-.1,0,-.9),(-.1,1.3,-.9),.07,.07,CARV,(1,0,0),seg=3);viga((-.1,0,.9),(-.1,1.3,.9),.07,.07,CARV,(1,0,0),seg=3);[viga((-.1,y,-.95),(-.1,y,.95),.07,.07,CARV,seg=6) for y in(.35,1.1)]
        for k in range(5):
            z=-.7+.35*k
            if k%2:tubo([(-.15,.02,z),(-.12,1.62,z)],[.018,.018],'8a6a44',6);tubo([(-.12,1.60,z),(-.12,1.84,z)],[.045,.002],'c8d2dc',4,can=ROUGH,liso=True)
            else:viga((-.18,.15,z),(-.15,.92,z),.075,.018,'c8d2dc',(1,0,0),can=ROUGH,ch=.8,seg=2,w2=.085);viga((-.15,.94,z-.13),(-.15,.94,z+.13),.035,.04,OURO,can=ROUGH,seg=1);tubo([(-.15,.95,z),(-.15,1.14,z)],[.02,.02],'4a2c1c',6);bola((-.15,1.17,z),.032,OURO,1)
    P,N,I=malha_glb('armadura.glb','armadura');c=cor_glb('armadura.glb','armadura')  # armadura completa num pedestal
    with em(9.0,.0,6.35,-.80):caixa((0,.07,0),(.40,.07,.34),'7a4e2a',can=ROUGH,ch=.25);caixa((0,.165,0),(.34,.03,.28),CARV,can=ROUGH,ch=.3);[bola((a*.30,.07,.345),.022,OURO,1) for a in(-1,0,1)];caixa((0,.075,.342),(.13,.035,.008),OURO,can=ROUGH,ch=.3);add(P*1.22+V([0,.195,0]),N,np.clip(c*1.06,0,1),I,'solido',P[:,:2],ROUGH)
    for k,(x,c) in enumerate(((3.1,'7a8a4a'),(3.9,'9a6ab0'),(6.1,'c8a04a'),(6.9,'6a8a5a'))):  # ervas penduradas na viga
        tubo([(x,2.62,2.5),(x,2.45,2.5)],[.006,.006],'c8b48a',3,liso=True);folhas((x,2.28,2.5),(.09,.20,.09),(c,'d8c890'),34,.12,0.,-1.)
    viga((0,2.68,2.5),(10,2.68,2.5),.16,.18,CARV,seg=24);viga((0,2.68,5.6),(0.5,2.68,5.6),.16,.18,CARV);viga((9.5,2.68,5.6),(10,2.68,5.6),.16,.18,CARV)
    lampiao_teto(3.4,3.9);lampiao_teto(6.6,3.9);lampiao_teto(1.3,6.3,2.15,.9);lampiao_teto(8.7,6.2,2.15,.9);tapete(3.2,6.8,5.0,7.6,'8a2f3a','e2b040','c8704a')
    for k,(x,c) in enumerate(((2.45,'2f5a9a'),(7.55,'7a2a3a'))):
        with em(x,1.55,1.36):an=np.linspace(0,6.283,17);add(V([(0,0,.05)]+[(np.cos(q)*.28,np.sin(q)*.28,0) for q in an]),np.tile([0,0,1.],(18,1)),np.vstack([hx(OURO),np.tile(hx(c),(17,1))]),[(0,i,i+1) for i in range(1,17)],'solido',None,ROUGH);tubo(np.stack([np.cos(an)*.29,np.sin(an)*.29,0*an+.01],1),[.026]*17,OURO,6,can=ROUGH,liso=True);bola((0,0,.05),.06,OURO,1)
loja_.nome='loja'
# ======== ESTÁBULO ========
def feno_(c,r,n):feno(c,r,n)
def estabulo_():
    painel((0,0,8.75),(10,0,0),(0,0,-7.55),110,84,'a07c50',ROUGH,mancha=lambda P,C:np.clip(mix_(hx('9a764a'),hx('6f5232'),ss(.40,.68,n2(P[:,0],P[:,2],.9,5.)))*(1-(q:=ss(.52,.70,n2(P[:,0],P[:,2],1.5,9.)+.25*(P[:,2]<3.2)))[:,None])+hx('d0ac58')*q[:,None],0,1)*(.86+.28*fb(P,7.,2.,3))[:,None])
    for _ in range(2600):  # palha solta
        x,z=rng.uniform(.2,9.8),rng.uniform(1.4,8.6)
        if n2(V([x]),V([z]),1.5,9.)[0]+.25*(z<3.2)<.46:continue
        a=rng.random()*3.14;L=rng.uniform(.05,.13);d=V([np.cos(a),0,np.sin(a)])*L;s=V([-np.sin(a),0,np.cos(a)])*.006;p=V([x,.012+rng.random()*.015,z]);add(V([p-d-s,p-d+s,p+d]),np.tile([0,1.,0],(3,1)),hx(('e0bc64','c89a44','f0d488')[rng.integers(3)]),[(0,1,2)],'folha',None,0,np.zeros(3),V([p]*3)+V([0,.04,0]))
    for k in range(34):x0=k*.295;viga((x0+.147,0,1.2),(x0+.147,H,1.2),.285,.05,('8a6238','7a5430','946c40')[k%3],(0,0,1),seg=14,var=.12)
    sala('estabulo','84603a','70502e',can=WOOD)
    for s,x in((1,.02),(-1,9.98)):[viga((x,0,z),(x,H,z),.02,.05,'5a3f24',(1,0,0),seg=9) for z in np.arange(1.5,8.7,.42)]
    for x in(.02,2.0,4.0,6.0,8.0,9.98):viga((x,0,1.5),(x,H,1.5),.17,.17,CARV,(0,0,1),seg=8);viga((x,0,3.0),(x,1.65,3.0),.15,.15,CARV,(0,0,1),seg=5);[viga((x,y,1.5),(x,y,3.0),.045,.16,'8a6238',(0,1,0),seg=6) for y in(.25,.50,.75,1.0,1.25)];bola((x,1.68,3.0),.085,CARV,1,WOOD)
    viga((0,2.70,1.55),(10,2.70,1.55),.17,.17,CARV,seg=24)
    for k in range(5):  # porteiras das baias
        x0=2*k+.10
        for y in(.24,.50,.76):viga((x0,y,3.0),(x0+1.8,y,3.0),.045,.10,'9a7040',(0,1,0),seg=8)
        viga((x0+.05,.20,3.03),(x0+1.75,.80,3.03),.03,.08,'8a6238',(0,1,0),seg=6);[viga((x0+u,.14,3.03),(x0+u,.86,3.03),.08,.045,'8a6238',(0,0,1),seg=3) for u in(.04,1.76)]
        feno((2*k+.62,0,1.62),(.34,.30,.20),330)
        with em(2*k+1.0,1.30,1.26):caixa((0,.72,0),(.26,.09,.02),'5a3a22',seg=1);caixa((0,.72,.015),(.19,.03,.012),('8a6a4a','b06a30','ddd6c8','2e2c34','dca83c')[k],can=ROUGH,seg=1)
    # frente
    for x,z,g in((.62,8.05,0),(.62,7.45,.05),(.60,7.75,.02),(9.35,7.95,0),(9.35,7.35,-.05)):
        y=.42 if x==.60 else 0;viga((x-.42,y+.21,z),(x+.42,y+.21,z),.50,.40,'d0a850',ch=.18,seg=4);feno((x,y+.24,z),(.44,.20,.27),420);[viga((x+s*.2,y+.21,z-.262),(x+s*.2,y+.21,z+.262),.025,.415,'8a5a30',(0,1,0),seg=1) for s in(-1,1)]
    with em(9.55,0,5.0):  # selas no cavalete
        for z in(-.62,.62):
            viga((-.05,0,z-.45),(-.05,.72,z),.06,.06,CARV,(1,0,0),seg=2);viga((-.05,0,z+.45),(-.05,.72,z),.06,.06,CARV,(1,0,0),seg=2)
        viga((-.05,.74,-1.0),(-.05,.74,1.0),.09,.09,CARV,seg=5)
        for z,c in((-.5,'7a4424'),(.42,'5a3018')):bola((-.06,.80,z),(.21,.12,.28),c,3);bola((-.06,.90,z-.20),(.10,.09,.06),c,2);bola((-.06,.90,z+.18),(.16,.08,.07),c,2);[painel(*(((-.265,.42,z-.2),(0,0,.4)) if s<0 else ((.145,.42,z+.2),(0,0,-.4))),(-.0*s,.40,0),3,3,'9c2338') for s in(-1,1)];[tubo([(-.06+s*.20,.62,z),(-.06+s*.215,.34,z)],[.012,.012],c,4,liso=True) for s in(-1,1)]
    with em(.08,0,5.0,np.pi/2):  # ferramentas na parede
        viga((-1.1,1.70,.05),(1.1,1.70,.05),.06,.10,CARV,seg=4)
        for k in(-1,0,1):viga((-.80,.55,.10),(-.80,1.62,.10),.028,.028,'8a5a30',(0,0,1),seg=1);viga((-.80+k*.07,.30,.10),(-.80+k*.07,.55,.10),.014,.014,'6a6a72',(0,0,1),can=ROUGH,seg=1)
        a_=np.linspace(-2.4,2.4,13)
        for x in(-.35,-.05,.25):tubo(np.stack([x+np.sin(a_)*.10,1.42-np.cos(a_)*.12,0*a_+.08],1),[.020]*13,'9aa2ac',6,can=ROUGH,liso=True)
        an=np.linspace(0,6.283,17);[tubo(np.stack([.75+np.cos(an)*r,1.35+np.sin(an)*r*1.25,0*an+.09],1),[.016]*17,'c89a50',5) for r in(.15,.19,.22)]
    barril(.55,6.35,1.3);barril(.55,3.75,1.2);tubo([(9.45,.0,3.75),(9.45,.32,3.75)],[.15,.19],'8a5a30',12);tubo([(9.45,.28,3.75),(9.45,.285,3.75)],[.17,.001],'5a90b0',12,can=ROUGH,liso=True)
    lampiao_teto(3.0,3.6,2.05,1.15);lampiao_teto(7.0,3.6,2.05,1.15);lampiao_teto(1.6,6.5,2.2,.9);lampiao_teto(8.4,6.5,2.2,.9)
    for k in range(3):x=1.0+4*k;painel((x-.35,1.75,1.235),(.70,0,0),(0,.55,0),4,4,'bfe0ff',k='ceu');[viga((x-.35+.70*i/3,1.72,1.26),(x-.35+.70*i/3,2.33,1.26),.05,.06,CARV,(0,0,1),seg=1) for i in range(4)];[viga((x-.42,y,1.27),(x+.42,y,1.27),.08,.07,CARV,seg=2) for y in(1.72,2.33)]
mix_=lambda a,b,w:a*(1-w[:,None])+b*w[:,None]
estabulo_.nome='estabulo'
# ======== CASA ========
def casa_():
    tabuado(0,10,1.2,8.75,'94683f',.27);F=[(2.2,1.58,.90,.85),(8.3,1.58,.90,.85)];parede_f(0,10,1.2,'ecdcb4',F);sala('casa','e6d4a8','d0bc90');[ceu_janela(*f[:2],1.2,*f[2:]) for f in F]
    for x in(.05,3.35,6.65,9.95):viga((x,0,1.25),(x,H,1.25),.13,.10,CARV,(0,0,1),seg=9)
    viga((0,.08,1.24),(10,.08,1.24),.07,.16,CARV,seg=20);viga((0,2.68,3.6),(10,2.68,3.6),.16,.18,CARV,seg=24)
    for s,x in((1,.03),(-1,9.97)):[viga((x,0,z),(x,H,z),.13,.09,CARV,(1,0,0),seg=9) for z in(3.6,6.2,8.0)]
    with em(5,0,1.25):  # lareira
        cs=('a89f8c','938a78','b8ae98','857d6e')
        for i in range(9):
            y=.03+.165*i
            for s in(-1,1):caixa((s*(.80+.05*(i%2)),y+.08,.28),(.24-.05*(i%2),.078,.30),cs[rng.integers(4)],0,can=ROUGH,ch=.3,seg=2)
        for i in range(10):
            y=1.52+.165*i
            if y>H-.05:break
            w=.95-.30*ss(0,5,V(float(i)));n=5
            for k in range(n):caixa((-w+2*w*(k+.5)/n,y+.08,.26),(w/n-.008,.078,.28-.02*i),cs[rng.integers(4)],0,can=ROUGH,ch=.3,seg=1)
        viga((-1.15,1.42,.34),(1.15,1.42,.34),.62,.13,'6b4527',seg=8);painel((-.62,0,.04),(1.24,0,0),(0,1.4,0),8,8,'241a14',mancha=lambda P,C:C*(.6+.6*fb(P,4.,1.,2))[:,None]);viga((-1.15,.03,.78),(1.15,.03,.78),.50,.07,'a89f8c',can=ROUGH,seg=8)
        for k in(-1,1):tubo([(-.34,.10+.0*k,.26+.10*k),(.34,.11,.26-.06*k)],[.065,.06],'4a3020',8,tampa=True)
        tubo([(-.26,.21,.26),(.24,.23,.27)],[.06,.055],'5a3a26',8,tampa=True);bola((0,.10,.28),(.30,.06,.16),'ff7a28',2,k='brilha')
        FOGOS.append((TF[-1][1][0],.30,1.25+.28,1.7));lampada(0,.55,.55,'ff8a3a',2.3,2.4);CLAR.append((*(TF[-1][1]+V([0,.05,1.1])),1.,.52,.18,1.9))
        tubo([(0,1.30,.30),(0,.98,.30)],[.010,.010],'2a2628',4,can=ROUGH,liso=True);tubo([(0,.66,.30),(0,.72,.30),(0,.86,.30),(0,.92,.30)],[.10,.17,.17,.14],'2e2a2e',12,can=ROUGH,liso=True)
        for x,c in((-.85,'3a6ac0'),(-.6,'c8a06a'),(.62,'8a4a3a')):tubo([(x,1.49,.36),(x,1.53,.36),(x,1.62,.36),(x,1.68,.36)],[.05,.075,.06,.045],c,10,can=CLAY,liso=True)
        vela(.90,1.49,.36,.14,luz_=.25);viga((-.22,1.95,.60),(.22,1.95,.60),.035,.06,'8a6a4a',seg=1) if False else None
        with em(0,2.02,.56):an=np.linspace(0,6.283,17);tubo(np.stack([np.cos(an)*.24,np.sin(an)*.24,0*an],1),[.06]*17,'5a7a3a',7);flores((0,-.20,.05),(.10,.06,.04),['c8323a','ffc845'],6,.04)
    # cama
    with em(8.75,0,3.0):
        for a in(-1,1):viga((a*.62,0,-1.35),(a*.62,1.05,-1.35),.10,.10,CARV,(0,0,1),seg=3);viga((a*.62,0,.85),(a*.62,.70,.85),.10,.10,CARV,(0,0,1),seg=2);viga((a*.62,.32,-1.35),(a*.62,.32,.85),.07,.20,'7a5232',(0,1,0),seg=6)
        painel((-.62,.35,-1.32),(1.24,0,0),(0,.62,0),6,4,'7a5232',WOOD);painel((-.60,.20,.90),(1.20,0,0),(0,.45,0),6,3,'7a5232',WOOD);viga((-.60,.42,-.25),(.60,.42,-.25),2.15,.20,'f0e6d0',can=ROUGH,ch=.5,seg=8)
        def colcha(P,C):u=(np.floor(P[:,0]/.24)+np.floor(P[:,2]/.24)).astype(int)%3;return np.stack([V([hx('9c3a3a'),hx('e6d6b0'),hx('3f6a8a')])[k] for k in u])*(.92+.12*fb(P,8.,1.,2))[:,None]
        painel((-.66,.545,.84),(1.32,0,0),(0,0,-1.42),16,16,'9c3a3a',mancha=colcha);[painel(*(((-.66,.26,-.58),(0,0,1.42)) if s<0 else ((.66,.26,.84),(0,0,-1.42))),(0,.285,0),14,3,'9c3a3a',mancha=colcha) for s in(-1,1)];bola((-.24,.58,-.98),(.27,.10,.20),'fbf6ea',2);bola((.28,.58,-.98),(.27,.10,.20),'fbf6ea',2)
    mesa(7.65,2.0,.55,.5,.55);vela(7.62,.58,2.0,.16,luz_=.35);livros(7.72,7.88,.575,1.95)
    # mesa de jantar à esquerda da lareira
    mesa(2.05,3.35,1.75,.95,.58,toalha='e8dcc0');cadeira(1.45,2.62);cadeira(2.55,2.62);cadeira(.92,3.35,np.pi/2)
    for x,z in((1.6,3.2),(2.5,3.25)):tubo([(x,.60,z),(x,.615,z),(x,.64,z)],[.07,.12,.135],'c8b8a0',14,can=CLAY,liso=True);bola((x,.625,z),(.10,.02,.10),'b86a30',1)
    bola((2.05,.68,3.42),(.17,.085,.10),'c88a44',2);[viga((2.05-.08+.08*k,.755,3.36),(2.05-.05+.08*k,.755,3.48),.012,.012,'8a5a28',seg=1) for k in range(3)];tubo([(2.1,.60,3.02),(2.1,.70,3.02),(2.1,.82,3.02),(2.1,.86,3.02)],[.07,.085,.05,.06],'7a9ab0',12,can=CLAY,liso=True);vela(1.95,.60,3.18,.13,luz_=.3)
    def louca(i,x0,x1,y,z):
        if i==3:livros(x0,x1,y,z);return
        x=x0+.06
        while x<x1:
            if i==1:tubo([(x,y+.10,z-.08),(x,y+.10,z-.06)],[.095,.10],('d8c8b0','8ab0c8')[rng.integers(2)],14,can=CLAY,liso=True,tampa=True);x+=.22
            else:frasco(x,y,z,('b8663c','c8a06a','8a9a9a','6a8a5a')[rng.integers(4)],1.25,2 if i else 1);x+=.19
    estante(.95,1.45,1.5,4,louca,.44);estante(6.95 if False else 9.62,6.2,.1,1,lambda *a:None,.1) if False else None
    with em(.22,0,6.3,np.pi/2):estante(0,0,1.7,4,lambda i,a,b,y,z:livros(a,b,y,z) if i!=1 else [frasco(a+.1+.2*k,y,z,VID[(k*3)%8],1.2) for k in range(7)],.42)
    with em(9.5,0,6.4):  # baú e roca
        viga((-.02,.24,-.45),(-.02,.24,.45),.46,.46,'7a5030',ch=.08,seg=5);viga((-.02,.50,-.47),(-.02,.50,.47),.50,.09,'8a5e34',ch=.4,seg=5);[viga((-.02,.26,z),(-.02,.26,z+.05),.49,.52,'c8963a',can=ROUGH,ch=.1,seg=1) for z in(-.32,.27)];folhas((0,.60,0),(.12,.05,.12),('c8a0a0','e8c8b0'),1,.05)
    barril(9.55,7.6,1.2);saco(9.15,8.1);vaso(.5,8.2,1.5,0,('f59ac0','ffffff'));vaso(9.5,4.75,1.4,0,('ffc845','e8486a'));cadeira(6.55,3.05,-.7);cadeira(3.75,2.95,.7)
    tapete(3.3,6.7,4.6,7.2,'35608a','e8d8a8','c8603a');lampiao_teto(2.1,4.3,2.1,.95);lampiao_teto(7.9,4.6,2.1,.95)
casa_.nome='casa'
SALAS=[]
def grava_sala(k,f):
    with em(k*20,0,0):f()
    SALAS.append(f.nome)
for k,f in enumerate((igreja_,loja_,estabulo_,casa_)):grava_sala(k,f)
print('peças',{k:sum(len(x[3]) for x in v) for k,v in PT.items() if v},'luzes',len(LZ),round(time.time()-T0,1),flush=True)
# ---- luz ----
gv=open('vila_grava.py').read();i=gv.index("lib=ctypes.CDLL");exec(gv[i:gv.index("JT={k:junta")]);lib.ponto.argtypes=[fp,fp,ctypes.c_int,fp,ctypes.c_float,ctypes.c_float,ctypes.c_int,ctypes.c_float,fp]
JT={k:junta(k) for k in PT if PT[k]};tr=np.ascontiguousarray(np.concatenate([JT[k][0][JT[k][3]].reshape(-1,9) for k in('solido','folha','folha2','ceu') if k in JT]).astype('f4'));lib.prepara(tr,len(tr))
lin=lambda c:np.clip(c,0,1)**2
def ilumina(P,N):
    P=np.ascontiguousarray(P.astype('f4'));N=np.ascontiguousarray(N.astype('f4'));n=len(P);o=np.zeros((n,2),'f4');lib.luz(P,N,n,np.array([0,1,0],'f4'),1,8 if RAP else 34,1.7,.012,o);ao=np.clip(o[:,1],0,1)**1.35;k=(P[:,0]+5)//20
    S_=(.30*(.55+.45*(.5+.5*N[:,1]))*ao+.035)[:,None]*V([1.04,.98,1.0])
    for l in LZ:
        m=np.abs(P[:,0]-l[0])<11
        if not m.any():continue
        v=np.zeros(int(m.sum()),'f4');lib.ponto(np.ascontiguousarray(P[m]),np.ascontiguousarray(N[m]),int(m.sum()),np.array(l[:3],'f4'),.07,l[7]**2,3 if RAP else 9,.012,v);S_[m]+=v[:,None]*V(l[3:6])*l[6]*1.05
    return S_
SA={}
for k,(P,N,C,I,U,W,L) in JT.items():
    if k in('folha','folha2'):C=np.sqrt(np.clip(lin(C)*ilumina(L,N)*1.1/.94,0,1))
    elif k=='solido':C=np.sqrt(np.clip(lin(C)*ilumina(P,N)/.94,0,1))
    SA[k]=(P,np.clip(C,0,1),I,U,W,N)
print('luz',round(time.time()-T0,1),flush=True)
i=gv.index("# ---- ladrilhos de detalhe");exec(gv[i:gv.index("# atlas de ramos")]);exec(gv[gv.index("# atlas de ramos"):gv.index("CXb,CZb=")])
NOMES=[];TOT={}
def blocos(nome,P,C,I,m,UV=None):
    k=np.floor((P[I].mean(1)[:,0]+5)/20).astype(int);pr=[]
    for q in np.unique(k):t=I[k==q];u_,inv=np.unique(t.ravel(),return_inverse=True);inv=inv.ravel();pp=np.full(len(u_),1<<30);np.minimum.at(pp,inv,np.arange(inv.size));o=np.argsort(pp);rk=np.empty(len(u_),int);rk[o]=np.arange(len(u_));pr.append(prim(P[u_[o]],C[u_[o]],rk[inv].reshape(-1,3),m,None if UV is None else UV[u_[o]]))
    ME.append(dict(name=nome,primitives=pr));TOT[nome]=len(I)
for k,m in(('solido',1),('folha',2),('folha2',2),('luz',4),('brilha',5),('ceu',6),('facho',7)):
    if k not in SA:continue
    P,C,I,U,W,N=SA[k];c4=np.c_[C,(1-W) if k in('folha','folha2') else U[:,0] if k=='facho' else W];blocos(k,P,c4,I,m,U if k in('solido','folha','folha2') else None)
jpg=lambda im,q:cv2.imencode('.jpg',(np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[1,q])[1].tobytes()
ims=[dict(bufferView=pb(x),mimeType='image/jpeg') for x in(jpg(detS,88),jpg(ATL,88))];mt=lambda n,**k:dict(name=n,pbrMetallicRoughness=dict(metallicFactor=0,**k))
mats=[mt('nada'),{**mt('solido'),'emissiveTexture':dict(index=0)},{**mt('folha'),'doubleSided':True,'emissiveTexture':dict(index=1)},mt('nada2'),mt('luz'),mt('brilha'),mt('ceu'),{**mt('facho'),'doubleSided':True}]
J=dict(asset=dict(version='2.0',generator='interior.py'),scene=0,scenes=[dict(nodes=list(range(len(ME))))],nodes=[dict(mesh=i,name=m['name']) for i,m in enumerate(ME)],meshes=ME,materials=mats,textures=[dict(source=i,sampler=0) for i in range(2)],samplers=[dict(magFilter=9729,minFilter=9987)],images=ims,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))],extras=dict(x0=-5,x1=75,z0=0,z1=10,chamines=[],luzes=[],pontes=[],clar=[list(map(float,c)) for c in CLAR],velas=[],salas=SALAS,fogos=[list(map(float,c)) for c in FOGOS]))
x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,'tri',TOT,'MB',round((len(x)+len(y))/1e6,2),round(time.time()-T0,1),'s')
