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
# ======== CASA DA TECELÃ ========
LAS=('c23a4a','e0902e','e8c84a','4a9a5a','3a7ab8','7a4aa8','e88ab0','2a9a9a','f0e8d8')
def novelo(x,y,z,r,cor):
    bola((x,y+r,z),(r,r,r),cor,2);a=np.linspace(0,6.283,13)
    for g in(.5,1.5,2.5):u=V([np.cos(g),.3*np.sin(g*3),np.sin(g)]);v=nz(np.cross(u,V([.2,1,.1])));w=np.cross(nz(u),v);tubo(V([x,y+r,z])+(np.cos(a)[:,None]*v+np.sin(a)[:,None]*w)*r*1.02,[r*.10]*13,tuple(np.clip(hx(cor)*1.18,0,1)) if False else cor,4,can=ROUGH,liso=True,var=.25)
def cesto(x,z,r=.2,h=.22,cor='b8803c',y=0.):
    for k in range(6):t=k/5;a=np.linspace(0,6.283,15);R_=r*(.80+.22*t);tubo(np.stack([x+np.cos(a)*R_,0*a+y+.025+h*t,z+np.sin(a)*R_],1),[h*.115]*15,cor if k%2 else 'a06c30',5)
    tubo([(x,y+.01,z),(x,y+h*.55,z)],[r*.8,r*.8],'5a3a20',10,tampa=True)
def pano(x0,x1,y0,y1,z,cor,listra,seg=10):  # pano pendurado com dobras e listras
    n,m=seg,8;P=[];C=[];N=[]
    for j in range(m+1):
        for i in range(n+1):
            u=i/n;v=j/m;q=u*9+x0;P.append((x0+(x1-x0)*u,y0+(y1-y0)*v,z+.035*np.sin(q)*(1.2-v*.8)));N.append((-.30*np.cos(q),0,1.));C.append(hx(listra if (j%4==1) else cor)*(.86+.16*np.sin(q+.8)))
    k=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(m) for i in range(n)];add(V(P),nz(V(N)),np.clip(V(C),0,1),[t for a,b,c,d in k for t in((a,b,c),(a,c,d))],'solido',V(P)[:,:2],ROUGH)
def tecela_():
    tabuado(0,10,1.2,8.75,'a87c50',.27);F=[(1.5,1.62,.85,.85),(5.0,1.62,.85,.85)];parede_f(0,10,1.2,'d6dfd2',F);sala('tecela','cdd8ca','b4c0b0');[ceu_janela(*f[:2],1.2,*f[2:]) for f in F]
    for x in(.05,3.2,6.6,9.95):viga((x,0,1.25),(x,H,1.25),.13,.10,CARV,(0,0,1),seg=9)
    viga((0,.08,1.24),(10,.08,1.24),.07,.16,CARV,seg=20);viga((0,2.72,1.9),(10,2.72,1.9),.14,.16,CARV,seg=24)
    for s,x in((1,.03),(-1,9.97)):[viga((x,0,z),(x,H,z),.13,.09,CARV,(1,0,0),seg=9) for z in(3.4,6.2,8.0)]
    # tear grande com o pano pela metade
    with em(8.05,0,2.55):
        T='7a5232'
        for a in(-1,1):
            for z in(-.75,.55):viga((a*.95,0,z),(a*.95,1.75 if z<0 else 1.05,z),.12,.12,T,(0,0,1),seg=6)
            viga((a*.95,1.02,-.75),(a*.95,1.02,.60),.08,.12,T,seg=4);viga((a*.95,.20,-.75),(a*.95,.20,.55),.08,.10,T,seg=4);viga((a*.95,1.70,-.75),(a*.95,1.05,.50),.06,.08,T,seg=4)
        viga((-1.05,1.72,-.75),(1.05,1.72,-.75),.13,.13,T,seg=7);tubo([(-.98,1.0,.55),(.98,1.0,.55)],[.075,.075],'9a7040',10,tampa=True);tubo([(-.98,.45,.50),(.98,.45,.50)],[.06,.06],'9a7040',10)
        def tear(P,C):
            x,y=P[:,0]-TF[-1][1][0],P[:,1];b=(np.floor(y/.085).astype(int));q=V([hx(c) for c in('c23a4a','f0e2c0','2f6a8a','e0a83a','f0e2c0')])[b%5];l=np.abs(((x*4)%1)-.5)+np.abs(((y*4)%1)-.5)<.22;return np.where(l[:,None],hx('f8f0dc'),q)*(.92+.12*fb(P,20.,1.,2))[:,None]
        painel((-.84,.46,.575),(1.68,0,0),(0,.55,0),24,14,'c23a4a',mancha=tear);painel((-.84,1.06,.52),(1.68,0,0),(0,.12,-.30),24,5,'c23a4a',mancha=tear)
        for k in range(42):x=-.82+k*.04;viga((x,1.18,.22),(x,1.70,-.68),.007,.007,('f0e8d8','e0c890')[k%2],seg=1,can=ROUGH)
        for z,y in((.02,1.30),(-.16,1.40)):viga((-.88,y+.13,z),(.88,y+.13,z),.03,.035,'a5743e',seg=3);viga((-.88,y-.10,z),(.88,y-.10,z),.03,.03,'a5743e',seg=3)
        viga((-.55,.38,1.05),(.55,.38,1.05),.26,.05,'8a5e34',seg=4);[viga((a*.45,0,1.05),(a*.45,.36,1.05),.06,.20,'8a5e34',(0,0,1),seg=2) for a in(-1,1)];viga((-.15,1.09,.50),(.12,1.09,.52),.05,.04,'c89a5a',ch=.4,seg=1)
    # panos tingidos no varal
    tubo([(3.2,2.42,1.9),(4.9,2.32,1.9),(6.6,2.42,1.9)],[.012]*3,'c8b48a',4,liso=True)
    for x0,x1,y0,c,l in((3.32,3.98,1.10,'3a7ab8','e8e0c8'),(4.06,4.52,1.45,'e0902e','f8e8c0'),(5.52,5.98,1.40,'7a4aa8','e8d0f0'),(6.04,6.50,1.10,'c23a4a','f8e0b0')):pano(x0,x1,y0,2.36,1.9,c,l);[viga((x,2.33,1.92),(x,2.42,1.92),.022,.02,'c89a5a',(0,0,1),seg=1) for x in(x0+.05,x1-.05)]
    def las(i,x0,x1,y,z):
        x=x0+.09;k=i
        while x<x1-.05:novelo(x,y,z-.02,.082,LAS[k%9]);(k%3==0) and novelo(x+.07,y+.13,z,.07,LAS[(k+4)%9]);x+=.185;k+=2 if i%2 else 1
    estante(2.45,1.45,1.15,4,las,.44)
    # roca de fiar
    with em(1.35,0,3.55,.35):
        viga((-.42,.34,0),(.46,.40,0),.15,.07,'8a5a34',seg=4);[viga((x,0,z),(x*.86,.35,z*.4),.05,.05,'8a5a34',(0,0,1),seg=2) for x,z in((-.38,.16),(-.38,-.16),(.42,0))]
        roda(.22,.80,0,.38);[viga((.22,.36,s*.07),(.22,.84,s*.07),.05,.035,'7a4a2a',(0,0,1),seg=2) for s in(-1,1)];viga((-.34,.36,0),(-.34,1.18,0),.04,.04,'7a4a2a',(0,0,1),seg=3);bola((-.34,1.16,0),(.095,.17,.095),'f4ecdc',2);tubo([(-.34,1.02,.03),(-.10,.80,.03),(.20,1.17,.03)],[.006]*3,'f4ecdc',3,liso=True);bola((-.18,.50,0),(.05,.06,.05),'c23a4a',1)
    cadeira(.62,4.25,1.2)
    # tinas de tingir
    for x,z,c in((9.35,5.15,'3a7ab8'),(9.30,5.95,'c23a4a'),(9.40,6.75,'e0a02e')):
        tubo([(x,0,z),(x,.34,z)],[.27,.32],'8a5a30',14);[tubo(np.stack([x+np.cos(a)*r_,0*a+y,z+np.sin(a)*r_],1),[.016]*17,'4a4644',5,can=ROUGH,liso=True) for a in[np.linspace(0,6.283,17)] for y,r_ in((.09,.29),(.27,.318))];a=np.linspace(0,6.283,17);add(V([(x,.30,z)]+[(x+np.cos(q)*.30,.30,z+np.sin(q)*.30) for q in a]),np.tile([0,1.,0],(18,1)),np.vstack([np.clip(hx(c)*1.35,0,1),np.tile(hx(c),(17,1))]),[(0,k+1,k) for k in range(1,17)],'solido',None,ROUGH);viga((x-.12,.24,z+.05),(x+.30,.70,z-.12),.035,.035,'a5743e',seg=2)
    # mesa de costura
    mesa(1.05,6.35,.95,1.75,.56)
    for k,c in enumerate(('3a7ab8','f0e2c0','c23a4a','4a9a5a')):viga((.72,.615+.05*k,5.85),(1.22,.615+.05*k,5.85),.36-.02*k,.045,c,can=ROUGH,ch=.45,seg=2)
    painel((.72,.592,7.10),(.66,0,0),(0,0,-.80),8,8,'e0a83a',mancha=lambda P,C:np.where((np.abs(((P[:,0]*7)%1)-.5)<.12)[:,None]|(np.abs(((P[:,2]*7)%1)-.5)<.12)[:,None],hx('f8f0dc'),C));[viga((1.24,.60,6.45),(1.24+s*.05,.60,6.70),.016,.012,'b8c0c8',can=ROUGH,seg=1) for s in(-1,1)];[bola((1.24+s*.035,.60,6.41),(.03,.010,.04),'2a2a30',1) for s in(-1,1)];vela(.70,.59,6.22,.15,luz_=.35);novelo(1.32,.59,6.05,.06,'e88ab0');cadeira(1.95,6.3,-1.57)
    for x,z,cs in((2.95,2.25,(0,2,4)),(8.9,7.75,(5,3,1)),(.65,7.95,(6,7,8))):
        cesto(x,z,.24,.24);[novelo(x+np.cos(i*2.1)*.10,.17,z+np.sin(i*2.1)*.10,.105,LAS[c]) for i,c in enumerate(cs)];novelo(x,.28,z,.09,LAS[(cs[0]+3)%9])
    novelo(3.35,0,4.15,.085,'c23a4a');a=np.linspace(0,9,28);tubo(np.stack([3.35+a*.10,0*a+.012,4.22+np.sin(a)*.10+a*.02],1),[.008]*28,'c23a4a',3,liso=True)
    tapete(3.2,6.8,4.9,7.3,'2f6a72','f0dca8','e0703a');vaso(5.0,2.0,1.1,0,('f59ac0','ffffff'));vaso(9.55,8.15,1.3,0,('ffc845','e8486a'))
    lampiao_teto(2.0,4.6,2.1,1.0);lampiao_teto(7.9,4.7,2.1,1.0);lampiao_teto(5.0,2.7,2.2,.75)
tecela_.nome='tecela'
# ======== OFICINA DO MARCENEIRO ========
def marceneiro_():
    tabuado(0,10,1.2,8.75,'8a6440',.33);F=[(2.6,1.70,1.1,.80),(7.6,1.70,1.1,.80)];parede_f(0,10,1.2,'d8b88a',F);sala('marceneiro','d0ae80','b08e62');[ceu_janela(*f[:2],1.2,*f[2:]) for f in F]
    for x in(.05,4.2,5.8,9.95):viga((x,0,1.25),(x,H,1.25),.14,.10,CARV,(0,0,1),seg=9)
    for k in range(34):x=k*.295+.147;viga((x,0,1.235),(x,1.02,1.235),.28,.05,('9a7040','8a6238','a87c4a')[k%3],(0,0,1),seg=5)
    viga((0,1.05,1.27),(10,1.05,1.27),.10,.07,CARV,seg=20);viga((0,2.72,1.9),(10,2.72,1.9),.14,.16,CARV,seg=24)
    for s,x in((1,.03),(-1,9.97)):[viga((x,0,z),(x,H,z),.13,.09,CARV,(1,0,0),seg=9) for z in(3.4,6.2,8.0)]
    for cx_,cz_,n,r in((2.6,3.0,420,1.2),(7.4,3.4,300,1.0),(5.0,3.3,90,1.3)):  # serragem e cavacos
        for _ in range(n):
            a=rng.random()*6.28;q=r*rng.random()**.6;x,z=np.clip(cx_+np.cos(a)*q*1.3,.2,9.8),max(1.5,cz_+np.sin(a)*q);b=rng.random()*3.14;L=rng.uniform(.02,.055);d=V([np.cos(b),0,np.sin(b)])*L;s=V([-np.sin(b),0,np.cos(b)])*L*.45;p=V([x,.010+rng.random()*.01,z]);add(V([p-d-s,p-d+s+V([0,.02,0]),p+d]),np.tile([0,1.,0],(3,1)),hx(('ecd0a0','d8b070','f4e0b8')[rng.integers(3)]),[(0,1,2)],'folha',None,0,np.zeros(3),V([p]*3)+V([0,.04,0]))
    # bancada
    mesa(2.6,1.95,2.5,.85,.66,'9a6e3e');viga((1.45,.24,1.95),(3.75,.24,1.95),.62,.05,'8a5e34',seg=6)
    with em(1.62,.70,2.38):viga((0,-.10,.05),(0,.05,.05),.34,.10,'7a4a2a',(0,0,1),seg=1);tubo([(0,-.05,.05),(0,-.05,.22)],[.022,.022],'8a929c',7,can=ROUGH,liso=True);viga((-.13,-.05,.21),(.13,-.05,.21),.022,.022,'6b4527',seg=1)
    viga((2.0,.725,2.0),(3.4,.725,2.05),.20,.045,'e0b878',seg=5)
    with em(2.62,.755,2.02,.03):viga((-.17,.04,0),(.17,.04,0),.085,.075,'7a4424',seg=2,ch=.25);viga((-.03,.09,0),(.02,.17,0),.05,.016,'c8d2dc',(0,0,1),can=ROUGH,seg=1);bola((-.12,.11,0),(.028,.045,.024),'5a3018',1);bola((.12,.10,0),(.026,.03,.026),'5a3018',1)
    for k in range(7):a=np.linspace(0,8,12);x,z=2.85+.09*k+rng.normal(0,.03),2.1+rng.normal(0,.09);tubo(np.stack([x+np.cos(a)*.030,0*a+.755+.030+np.sin(a)*.026,z+a*.007],1),[.009]*12,'f4dca8',3,liso=True)
    viga((3.5,.72,1.8),(3.5,.72,1.62),.22,.06,'c89a5a',seg=1);[viga((1.9+.10*k,.70,1.68),(1.9+.10*k,.90,1.62),.022,.022,('c8902e','8a3a2a','6b4527')[k%3],(0,0,1),seg=1) for k in range(4)]
    for k,z in enumerate((1.75,2.1)):viga((1.55+1.0*k,.33,z),(2.35+1.0*k,.33,z),.30,.12,('b8834a','caa06a')[k],seg=3)
    # painel de ferramentas entre as janelas
    painel((4.32,1.18,1.262),(1.36,0,0),(0,1.10,0),8,8,'6b4a2c',WOOD);[viga((4.28,y,1.28),(5.72,y,1.28),.05,.06,CARV,seg=4) for y in(1.16,2.30)]
    with em(4.72,1.98,1.31):add(V([(-.30,.05,0),(.30,.02,0),(.30,-.05,0),(-.30,-.13,0)]),np.tile([0,0,1.],(4,1)),hx('c0c8d0'),[(0,2,1),(0,3,2)],'solido',None,ROUGH);[add(V([(x,-.13+.13*(x+.3)-.0,0),(x+.03,-.13+.13*(x+.33),0),(x+.015,-.165+.13*(x+.3),0)]),np.tile([0,0,1.],(3,1)),hx('a8b0b8'),[(0,2,1)],'solido',None,ROUGH) for x in np.arange(-.30,.28,.035)];caixa((-.36,-.03,.01),(.075,.10,.018),'8a4a2a',seg=1)
    for x,h,t in((5.20,.34,0),(5.42,.30,1),(5.60,.32,0)):
        viga((x,1.66,1.31),(x,1.66+h,1.31),.028,.028,'a06a38',(0,0,1),seg=1)
        if t:viga((x-.09,1.66+h,1.31),(x+.09,1.66+h,1.31),.085,.09,'8a5a30',seg=1)
        else:viga((x-.075,1.66+h,1.31),(x+.075,1.66+h,1.31),.05,.055,'7a828c',can=ROUGH,seg=1)
    for k in range(7):x=4.46+.10*k;viga((x,1.34,1.31),(x,1.47,1.31),.022,.012,'c0c8d0',(0,0,1),can=ROUGH,seg=1);tubo([(x,1.47,1.31),(x,1.58,1.31)],[.017,.021],('8a3a2a','c8902e','3a6a8a')[k%3],6,tampa=True)
    an=np.linspace(0,6.283,15);tubo(np.stack([5.42+np.cos(an)*.13,1.42+np.sin(an)*.13,0*an+1.32],1),[.016]*15,'c89a50',5)
    # pilha de tábuas e toras
    for i in range(5):
        for j in range(3-(i>3)):viga((9.05+.28*j-.28,.10+.115*i,2.0+rng.normal(0,.05)),(9.05+.28*j-.28,.10+.115*i,4.7+rng.normal(0,.08)),.25,.09,('d0a468','b8834a','e0b878','a8743e')[(i*2+j)%4],seg=10,ch=.12)
    for x,l in((6.35,2.25),(6.6,2.45),(6.85,2.15),(7.08,2.4)):viga((x,0,1.75),(x+.06,l,1.33),.20,.045,('d0a468','b8834a','e0b878')[int(x*10)%3],(0,0,1),seg=9)
    # cavaletes, com uma cadeira em construção
    for x in(7.0,8.1):
        for z in(3.15,3.65):[viga((x+s*.13,0,z+(.05 if z>3.4 else -.05)),(x,.56,z),.05,.05,'8a5e34',(0,0,1),seg=2) for s in(-1,1)]
        viga((x,.58,3.0),(x,.58,3.8),.08,.09,'8a5e34',seg=3)
    viga((6.65,.655,3.28),(8.5,.655,3.28),.26,.05,'e0b878',seg=8);viga((6.75,.655,3.60),(8.35,.655,3.60),.24,.05,'d0a468',seg=8);viga((7.35,.70,3.28),(7.95,.86,3.36),.012,.13,'c0c8d0',can=ROUGH,seg=2);caixa((7.30,.70,3.27),(.08,.06,.02),'8a4a2a',seg=1)
    cadeira(8.95,6.35,-.5,'e0b878')
    # carrinho de cavalo de brinquedo e prateleira de brinquedos
    with em(8.95,0,7.65,-.5):
        a=np.linspace(-.9,.9,9)
        for s in(-1,1):tubo(np.stack([np.sin(a)*.52,.52-np.cos(a)*.48,0*a+s*.14],1),[.026]*9,'8a3a2a',6);[viga((x,.06,s*.14),(x*.8,.36,s*.07),.05,.05,'d8a860',(0,0,1),seg=2) for x in(-.22,.22)]
        viga((-.30,.43,0),(.28,.43,0),.19,.18,'d8a860',ch=.45,seg=3);viga((.24,.46,0),(.40,.76,0),.12,.15,'d8a860',(0,0,1),ch=.4,seg=3);viga((.36,.78,0),(.60,.70,0),.11,.12,'d8a860',ch=.4,seg=2);viga((.24,.56,0),(.33,.88,0),.05,.06,'8a3a2a',(0,0,1),seg=2);bola((-.02,.54,0),(.15,.045,.11),'c23a4a',1);[bola((.46,.77,s*.06),(.018,.018,.012),'1a1410',1) for s in(-1,1)];viga((.38,.70,-.17),(.38,.70,.17),.026,.026,'8a3a2a',seg=1);bola((-.38,.44,0),(.05,.12,.04),'8a3a2a',1)
    def brinq(i,x0,x1,y,z):
        x=x0+.12;k=i
        while x<x1-.06:
            c=VID[(k*3+i)%8]
            if k%4==0:tubo([(x,y,z),(x,y+.05,z),(x,y+.13,z),(x,y+.17,z)],[.03,.075,.06,.03],c,10,can=ROUGH,liso=True);tubo([(x,y+.16,z),(x,y+.24,z)],[.012,.012],'d8a860',5,tampa=True)
            elif k%4==1:caixa((x,y+.06,z),(.06,.06,.06),c,can=ROUGH,ch=.2,seg=1);caixa((x+.01,y+.165,z),(.045,.045,.045),VID[(k+5)%8],can=ROUGH,ch=.2,seg=1)
            elif k%4==2:tubo([(x,y,z),(x,y+.15,z)],[.055,.045],c,9,can=ROUGH,tampa=True,liso=True);bola((x,y+.20,z),(.050,.050,.050),'e8b890',1);bola((x,y+.235,z),(.052,.032,.052),'6b4527',1)
            else:viga((x-.09,y+.07,z),(x+.09,y+.07,z),.08,.05,c,can=ROUGH,ch=.3,seg=1);[tubo([(x+a*.055,y+.03,z+.045),(x+a*.055,y+.03,z+.06)],[.03,.03],'3a2a20',9,tampa=True) for a in(-1,1)];viga((x,y+.09,z),(x,y+.22,z),.012,.012,'d8a860',(0,0,1),seg=1)
            x+=.215;k+=1
    with em(.22,0,4.95,np.pi/2):estante(0,0,1.75,4,brinq,.42)
    # roda de carroça, barris de ripas, tamborete
    with em(.30,.62,7.05,1.35):
        a=np.linspace(0,6.283,21);tubo(np.stack([np.cos(a)*.56,np.sin(a)*.56,0*a],1),[.05]*21,'8a5a34',7);bola((0,0,0),(.10,.10,.09),'5a3820',1,WOOD);[viga((0,0,0),(np.cos(q)*.55,np.sin(q)*.55,0),.045,.045,'a87848',(0,0,1),seg=2) for q in np.arange(8)*.785]
    barril(.62,8.15,1.25);[viga((.62+rng.normal(0,.06),.30,8.15+rng.normal(0,.06)),(.62+rng.normal(0,.16),.95+rng.random()*.3,8.15+rng.normal(0,.14)),.04,.03,('d0a468','e0b878')[k%2],(0,0,1),seg=2) for k in range(7)]
    tubo([(4.35,0,3.05),(4.35,.30,3.05),(4.35,.34,3.05)],[.18,.17,.19],'9a7040',12,tampa=True);[viga((4.35+rng.normal(0,.05),.35+.02*k,3.02),(4.45,.36+.02*k,3.10),.05,.02,'e0b878',seg=1) for k in range(2)]
    saco(9.45,8.3,'d8c8a0',1.0);lampiao_teto(2.6,3.6,2.1,1.05);lampiao_teto(7.6,4.4,2.1,1.05);lampiao_teto(5.0,2.6,2.2,.8);tapete(3.5,6.5,5.4,7.3,'7a5a3a','d8b070','a83a2a')
marceneiro_.nome='marceneiro'
# ======== CABANA DO PÂNTANO ========
def verde_(P,C):  # madeira úmida, com limo que sobe do chão
    m=ss(.42,.66,fb(P,2.2,5.,3))*ss(1.7,.0,P[:,1]);return np.clip(C*(.75+.4*fb(P,3.,1.,3))[:,None]*(1-.6*m[:,None])+hx('5f7a3a')*.6*m[:,None],0,1)
def rede(x0,x1,y0,y1,z,cor='b8a878',n=11):  # rede de pesca pendurada
    f=lambda u,v:(x0+(x1-x0)*u,y1-(y1-y0)*v-.34*np.sin(np.pi*u)*(.35+.65*(1-v)),z+.05*np.sin(u*8+v*3)+.03)
    for s in(1,-1):
        for k in range(-7,n+1):
            pts=[f(u,(u*n-k)/7 if s>0 else (k+7-u*n)/7) for u in np.linspace(0,1,2*n+1) if 0<=((u*n-k)/7 if s>0 else (k+7-u*n)/7)<=1]
            if len(pts)>1:tubo(pts,[.0065]*len(pts),cor,3,liso=True)
    tubo([f(u,0) for u in np.linspace(0,1,13)],[.014]*13,'8a7a50',5);[bola(f(u,1),(.035,.035,.035),'c8562e',1) for u in np.linspace(.05,.95,7)]
def peixe(x,y,z,e=1.,cor='8a9aa8',g=0):
    with em(x,y,z,g):bola((0,-.13*e,0),(.045*e,.13*e,.022*e),cor,2);[add(V([(0,-.25*e,0),(s*.06*e,-.34*e,0),(0,-.31*e,0)]),np.tile([0,0,1.],(3,1)),hx(cor)*.8,[(0,1,2),(0,2,1)],'solido',None,ROUGH) for s in(-1,1)];bola((.012*e,-.045*e,.020*e),(.009*e,)*3,'1a1410',1);tubo([(0,-.01,0),(0,.06*e,0)],[.004,.004],'c8b48a',3,liso=True)
def limo_(pc):
    P,C=pc[0],pc[2];x=P[:,0]-TF[-1][1][0];b=np.minimum(np.minimum(x,10-x),P[:,2]-1.2);m=ss(.40,.62,fb(P,2.0,5.,3))*ss(1.0,.05,b)*ss(2.4,.1,P[:,1]);C[:]=C*(1-.70*m[:,None])+hx('5a7a38')*.70*m[:,None]
def pantano_():
    i0_=len(PT['solido'])
    tabuado(0,10,1.2,8.75,'6a5a3e',.34,.2);painel((0,-.02,8.75),(10,0,0),(0,0,-7.55),30,24,'1c2a20')
    F=[(1.7,1.62,.80,.80),(8.35,1.62,.80,.80)]
    parede_f(0,10,1.2,'5a4a34',F)
    for k in range(36):
        x=(k+.5)*10/36
        for a,b in(((0,H),) if not any(abs(x-f[0])<.55 for f in F) else ((0,1.16),(2.08,H))):viga((x,a,1.22),(x,b,1.22),.268,.05,('7a6a4a','6a5c40','847450')[k%3],(0,0,1),seg=9 if b-a>2 else 4,var=.14)
    sala('pantano','6e6044','564a34',can=WOOD);[ceu_janela(*f[:2],1.24,*f[2:],quad=(2,2)) for f in F]
    for s,x in((1,.02),(-1,9.98)):
        [viga((x,0,q),(x,H,q),.02,.05,'463a28',(1,0,0),seg=9) for q in np.arange(1.5,8.7,.36)]
        for q in(1.4,3.5,6.1,8.2):tubo([(x+s*.06,0,q),(x+s*.04,1.4,q+.03),(x+s*.07,H,q-.02)],[.115,.095,.105],'5a4a32',9)
    for x in(.10,3.3,6.7,9.90):tubo([(x,0,1.34),(x+.03,1.5,1.32),(x-.02,H,1.34)],[.12,.10,.11],'5a4a32',9)
    tubo([(-.1,2.76,1.75),(3.3,2.70,1.78),(6.7,2.76,1.74),(10.1,2.72,1.75)],[.10]*4,'5a4a32',9)
    for x in np.arange(.5,9.8,.62):q=V([x+rng.normal(0,.1),2.66,1.80]);(rng.random()<.45) and musgo(q,.42,1)
    for x,y in((.9,2.5),(4.1,2.75),(6.0,2.75),(9.2,2.5)):cipos((x,y,1.45),.12,2,.55)
    # fogareiro de pedra com caldeirão no centro
    with em(5.0,0,2.35):
        for k in range(11):a=k/11*6.283;pedra(np.cos(a)*.62,np.sin(a)*.46,.15,(1.1,.8,1.),y=.05,cor='7a7a6c',cor2='4e5248')
        bola((0,.03,0),(.50,.05,.36),'2a2420',2);[tubo([(np.cos(a)*.40,.05,np.sin(a)*.30),(-np.cos(a)*.12,.16,-np.sin(a)*.09)],[.05,.045],'4a3020',7,tampa=True) for a in(.4,1.7,2.9,4.2,5.4)]
        bola((0,.07,0),(.26,.05,.20),'ff7a28',2,k='brilha');[tubo([(np.cos(a)*.60,0,np.sin(a)*.42),(np.cos(a)*.02,1.62,0)],[.030,.024],'5a4a32',6) for a in(.5,2.65,4.71)];tubo([(0,1.55,0),(0,.92,0)],[.010,.010],'2a2628',4,can=ROUGH,liso=True)
        with em(0,.40,0):
            t=np.linspace(0,1,8);tubo([(0,.10+.40*q,0) for q in t],[.12+.17*np.sin(min(1,q*1.35)*np.pi*.5)-.05*ss(.6,1,V(float(q))) for q in t],'2e2c34',14,can=ROUGH,liso=True);a=np.linspace(0,6.283,17);tubo(np.stack([np.cos(a)*.245,0*a+.50,np.sin(a)*.245],1),[.028]*17,'3a3842',6,can=ROUGH,liso=True)
            add(V([(0,.475,0)]+[(np.cos(q)*.225,.465,np.sin(q)*.225) for q in a]),np.tile([0,1.,0],(18,1)),np.vstack([hx('f0c070'),np.tile(hx('b8622a'),(17,1))]),[(0,k+1,k) for k in range(1,17)],'solido',None,ROUGH);[bola((np.cos(q)*.12,.48,np.sin(q)*.12),(.045,.03,.035),c,1) for q,c in((.4,'e88a3a'),(1.9,'f0e0c0'),(3.2,'8ab04a'),(4.8,'e88a3a'))];viga((.05,.46,.05),(.26,.86,.12),.026,.026,'a5743e',(0,0,1),seg=2)
            a_=np.linspace(0,np.pi,9);tubo(np.stack([np.cos(a_)*.24,.50+np.sin(a_)*.30,0*a_],1),[.012]*9,'3a3842',5,can=ROUGH,liso=True)
        FOGOS.append((TF[-1][1][0],.16,2.35,1.4));lampada(0,.40,.62,'ff9040',1.9,2.4);CLAR.append((*(TF[-1][1]+V([0,.05,.55])),1.,.52,.18,1.8))
    rede(5.95,8.0,1.0,2.35,1.36);rede(2.25,4.0,1.25,2.40,1.36,'98a088',9)
    # varal de peixes
    tubo([(6.75,2.52,2.0),(8.3,2.40,2.02),(9.9,2.52,2.0)],[.012]*3,'c8b48a',4,liso=True)
    for k,x in enumerate(np.arange(7.05,9.7,.30)):peixe(x,2.36,2.02,1.15+.25*np.sin(k*2.3),('8a9aa8','a8a088','7a94a0','b08a70')[k%4],.3*np.sin(k*3))
    # rede de dormir
    with em(8.85,0,4.45):
        tubo([(.95,1.55,-1.0),(.42,1.02,-.72)],[.018,.018],'c8b48a',5);tubo([(.95,1.55,1.15),(.42,1.02,.88)],[.018,.018],'c8b48a',5)
        n=14;m=8;P=[];C=[];cs=('4a7a6a','e0d0a0','8a4a3a','e0d0a0')
        for i_ in range(n+1):
            t=i_/n;w=.36*np.sin(np.pi*min(max(t,.04),.96))**.5
            for j in range(m+1):u=-1+2*j/m;P.append((.36+u*w-.10*np.sin(np.pi*t),1.02-.50*np.sin(np.pi*t)+.20*u*u*np.sin(np.pi*t),-.72+1.60*t));C.append(hx(cs[(i_)%4]))
        P=V(P);I=[q for i_ in range(n) for j in range(m) for a in[i_*(m+1)+j] for q in((a,a+m+1,a+1),(a+1,a+m+1,a+m+2))];N=np.zeros_like(P);T_=V(I);g=np.cross(P[T_[:,1]]-P[T_[:,0]],P[T_[:,2]]-P[T_[:,0]]);[np.add.at(N,T_[:,k],g) for k in range(3)];N=nz(N);N*=np.sign(N[:,1:2])+(N[:,1:2]==0);I=[(a,b,c) if np.cross(P[b]-P[a],P[c]-P[a])[1]>0 else (a,c,b) for a,b,c in I];add(P,N,V(C),I,'solido',P[:,[0,2]],ROUGH);add(P-V([0,.012,0]),-N,V(C)*.7,[(a,c,b) for a,b,c in I],'solido',P[:,[0,2]],ROUGH);bola((.24,.80,-.42),(.17,.08,.13),'d8c8a0',2)
    # bancada de iscas e frascos
    def pote(i_,x0,x1,y,z_):
        x=x0+.08;k=i_
        while x<x1:
            if k%5==3:caveira((x,y,z_),.95,rng.normal(0,.3))
            elif k%5==1:frasco(x,y,z_,('6adf7a','c8f08a')[i_%2],1.3,1);CLAR.append((*(TF[-1][1]+TF[-1][0]@V([x,y+.1,z_])),.45,1.,.5,.22))
            else:frasco(x,y,z_,('6a7a3a','8a5a3a','4a7a7a','a8a060')[k%4],1.25,k%3)
            x+=.20;k+=1
    with em(.24,0,4.6,np.pi/2):estante(0,0,1.7,4,pote,.42,cor='5e5038')
    mesa(1.30,7.0,1.0,1.3,.56,'6e5c3e');vela(1.05,.59,6.65,.14,luz_=.4);caveira((1.55,.585,6.60),1.15,.5);[peixe(1.05+.02*k,.62,7.05+.16*k,1.2,'8a9aa8') if False else bola((1.20,.615,7.02+.15*k),(.17,.030,.045),('8a9aa8','a8a088','7a94a0')[k],2) for k in range(3)];viga((1.48,.60,7.2),(1.62,.60,7.40),.03,.012,'c0c8d0',can=ROUGH,seg=1)
    # armadilhas, remos, barris, cogumelos
    for x,q,g in((9.35,7.1,.2),(9.2,7.8,-.3),(9.35,7.45,.1)):
        y=.42 if q==7.45 else 0
        with em(x,y,q,g):
            for t in(-.28,0,.28):a=np.linspace(0,np.pi,9);tubo(np.stack([np.cos(a)*.26,np.sin(a)*.36+.03,0*a+t],1),[.016]*9,'9a7a48',5)
            [tubo([(np.cos(a)*.26,np.sin(a)*.36+.03,-.30),(np.cos(a)*.26,np.sin(a)*.36+.03,.30)],[.012,.012],'b08c54',4) for a in np.linspace(0,np.pi,9)];viga((-.28,.02,0),(.28,.02,0),.60,.03,'7a6238',seg=2)
    for x,a_ in((3.55,.05),(3.75,-.03)):viga((x,0,1.62),(x+a_,1.65,1.42),.04,.04,'a5743e',(0,0,1),seg=4);viga((x+a_,1.62,1.43),(x+a_*1.2,2.10,1.39),.15,.03,'8a5a34',(0,0,1),ch=.3,seg=3)
    [viga((6.45+.09*k,0,1.72),(6.30+.12*k,2.35,1.42),.018,.018,('c8a868','a88848')[k%2],(0,0,1),seg=4) for k in range(3)]
    barril(.62,2.15,1.35,cor='6e5a38');barril(1.05,1.75,1.1,cor='7a6640');cesto(9.4,2.9,.25,.28,'9a7a48');[bola((9.4+np.cos(a)*.11,.28,2.9+np.sin(a)*.11),(.07,.05,.07),('7a94a0','8a9aa8')[int(a)%2],1) for a in(0.,1.6,3.2,4.7)]
    for x,q,e,c in((.45,8.25,1.0,1),(9.62,5.95,1.0,0),(2.75,1.75,.9,1),(9.55,8.45,.8,1),(6.2,1.6,.72,0),(.40,3.35,.8,0)):cogus(x,q,e,c,3)
    for x,q in((.35,3.2),(9.7,3.55),(7.6,1.5),(2.2,8.55),(7.9,8.55),(4.2,1.5)):folhas((x,.06,q),(.24,.08,.16),('4f6a30','8aa04a'),46,.10,.1)
    tapete(3.4,6.6,4.9,7.1,'4a5a3a','c8b070','8a5a3a');tubo([(6.55,0,2.95),(6.55,.30,2.95)],[.17,.19],'6a5436',10,tampa=True);tubo([(3.45,0,3.05),(3.45,.30,3.05)],[.19,.17],'6a5436',10,tampa=True)
    for pc in PT['solido'][i0_:]:  # limo subindo das paredes e dos cantos
        limo_(pc)
    lampiao_teto(2.0,4.9,2.05,.80);lampiao_teto(7.7,5.4,2.05,.80);[lampada(x,y,z,c,i,2.4) for x,y,z,c,i in((.75,1.15,4.6,'6aff8a',.75),(9.35,.60,5.95,'5affd0',.70),(.75,.65,8.0,'a8ff70',.65),(2.75,.55,2.0,'a8ff70',.55),(9.2,.55,8.3,'a8ff70',.5))]
pantano_.nome='pantano'
# ======== CASAS PRÓPRIAS: padaria da Marta, biblioteca do Valdo, velas do Otávio ========
def casca(nome,chao,par,lat,tr,F,vig=(.05,3.35,6.65,9.95)):  # chão, paredes, vigas e janelas
    chao();parede_f(0,10,1.2,par,F);sala(nome,lat,tr);[ceu_janela(*f[:2],1.2,*f[2:]) for f in F]
    for x in vig:viga((x,0,1.25),(x,H,1.25),.13,.10,CARV,(0,0,1),seg=9)
    viga((0,.08,1.24),(10,.08,1.24),.07,.16,CARV,seg=20)
    for s,x in((1,.03),(-1,9.97)):[viga((x,0,z),(x,H,z),.13,.09,CARV,(1,0,0),seg=9) for z in(3.6,6.2,8.0)]
CROSTA=('c88a44','b8742e','d8a058','a86428')
def pao(x,y,z,t=0,g=0.,e=1.,cor=None):  # 0 redondo · 1 comprido · 2 pãozinho
    c=cor or CROSTA[rng.integers(4)];cs=np.cos(g);sn=np.sin(g)
    if t==1:
        q=np.linspace(-1,1,7);tubo(np.stack([x+q*.19*e*cs,0*q+y+.045*e,z+q*.19*e*sn],1),V([.012,.036,.044,.046,.044,.036,.012])*e,c,8,can=ROUGH)
        for k in(-.10,-.035,.03,.095):viga((x+k*e*cs-.022*sn,y+.090*e,z+k*e*sn+.022*cs),(x+(k+.03)*e*cs+.022*sn,y+.090*e,z+(k+.03)*e*sn-.022*cs),.014*e,.010,'f0d8a0',seg=1,can=ROUGH)
    else:
        r=.105*e if t==0 else .055*e;bola((x,y+r*.55,z),(r,r*.66,r),c,2)
        for k in((-.4,0.,.4) if t==0 else (0.,)):viga((x+k*r-.45*r*sn*0-.0,y+r*1.18-abs(k)*r*.22,z-.5*r),(x+k*r,y+r*1.18-abs(k)*r*.22,z+.5*r),.014*e,.010,'f0d8a0',seg=1,can=ROUGH)
def padaria_():
    casca('padaria',lambda:lajeado(0,10,1.2,8.75,('b8785a','c4886a','a86a4e','bc8062'),.55),'f2dfbc','ecd6ae','d8b888',[(1.75,1.62,1.0,.85),(8.55,1.62,.90,.85)],(.05,3.05,6.95,9.95))
    viga((0,2.72,1.9),(10,2.72,1.9),.14,.16,CARV,seg=24)
    cs=('b0685a','c07a62','a05c4c','c88a70')
    with em(5,0,1.25):  # forno de tijolo com cúpula
        for i in range(5):
            for k in range(8):x=-1.30+2.6*(k+.5)/8+(.08 if i%2 else -.08);caixa((np.clip(x,-1.18,1.18),.075+.15*i,.46),(.155,.070,.50),('a89f8c','938a78','b8ae98')[rng.integers(3)],0,can=ROUGH,ch=.3,seg=1)
        viga((-1.42,.79,.50),(1.42,.79,.50),1.10,.09,'8a8272',can=ROUGH,seg=10)
        for i in range(7):  # cúpula em fiadas
            y=.88+.145*i;t=i/7;R_=1.18*np.sqrt(max(0,1-(t*.92)**2));n=max(5,int(R_*11))
            for k in range(n):
                a=np.pi*(k+.5)/n;x,z=np.cos(a)*R_,.02+np.sin(a)*R_*.72
                if abs(x)<.50 and z>.3 and y<1.50-.45*x*x*2:continue
                with em(x,y,z,np.pi/2-a):caixa((0,0,-.07),(np.pi*R_/n*.5-.006,.066,.10),cs[rng.integers(4)],0,can=ROUGH,ch=.3,seg=1)
        for k in range(11):  # arco da boca
            a=np.pi*(k+.5)/11;x,y=np.cos(a)*.54,.93+np.sin(a)*.54
            viga((x*.86,.93+(y-.93)*.86,.86),(x*1.16,.93+(y-.93)*1.16,.86),.155,.16,('d8c8a8','c8b490')[k%2],(0,0,1),can=ROUGH,ch=.3,seg=1)
        painel((-.56,.84,.70),(1.12,0,0),(0,.62,0),8,8,'1c100c',mancha=lambda P,C:np.clip(C+hx('ff7a20')*.75*np.exp(-(P[:,0]**2/.10+(P[:,1]-.92)**2/.035))[:,None],0,1));bola((-.18,.90,.74),(.24,.07,.08),'ff7a28',2,k='brilha');bola((.20,.89,.76),(.16,.05,.07),'ffb040',2,k='brilha')
        for k in range(3):tubo([(-.32+.2*k,.88,.80),(-.10+.2*k,.92,.76)],[.045,.04],'4a3020',7,tampa=True)
        FOGOS.append((TF[-1][1][0]-.02,.96,1.25+.78,1.05));lampada(0,1.05,1.05,'ff8a3a',2.2,2.4);CLAR.append((*(TF[-1][1]+V([0,.86,1.15])),1.,.52,.18,1.5));CLAR.append((*(TF[-1][1]+V([0,.05,1.9])),1.,.52,.18,1.9))
        for i in range(6):y=1.92+.165*i;[caixa((-.36+.24*k+(.05 if i%2 else -.05),y,.16),(.115,.076,.24),cs[rng.integers(4)],0,can=ROUGH,ch=.3,seg=1) for k in range(4)]
        for x,z,t in((-.98,.86,0),(-1.18,.62,0),(.92,.88,1),(1.14,.66,1)):pao(x,.84,z,t,.3)
        # vão da lenha
        painel((-.55,.06,.975),(1.10,0,0),(0,.52,0),4,4,'241812');[tubo([(-.42+.17*(k%6)+.08*(k//6),.12+.15*(k//6),.80),(-.42+.17*(k%6)+.08*(k//6),.12+.15*(k//6),1.03)],[.072,.072],('8a5a34','a5743e')[k%2],8,tampa=True) for k in range(11)]
    for x,g in((3.62,.05),(3.42,-.03)):  # pás de forno
        viga((x,.02,1.62),(x+g,1.72,1.40),.035,.035,'a5743e',(0,0,1),seg=4);viga((x+g,1.70,1.40),(x+g*1.3,2.12,1.35),.24,.03,'b8874e',(0,0,1),seg=2)
    def paes(i,x0,x1,y,z):
        x=x0+.10
        while x<x1-.03:
            if i%2:pao(x,y,z+.02,1,1.35);x+=.125
            else:pao(x,y,z+.02,0);x+=.235
    estante(1.75,1.0+.45,1.0,1,lambda *a:None,.40);[pao(1.36+.26*k,.52+.045,1.45,(0,1)[k%2],1.2) for k in range(4)]
    with em(.24,0,4.75,np.pi/2):estante(0,0,1.8,4,paes,.44,.36)
    with em(9.76,0,4.75,-np.pi/2):estante(0,0,1.8,4,lambda i,a,b,y,z:paes(i+1,a,b,y,z) if i in(0,2) else [frasco(a+.11+.2*k,y,z,('f0e2c0','c8a06a','e8b0b0','8a5a3a')[k%4],1.35,1) for k in range(8)] if i==1 else [saco(a+.17+.31*k,z,'e0d0a8',.95) if False else tubo([(a+.14+.27*k,y,z),(a+.14+.27*k,y+.10,z),(a+.14+.27*k,y+.20,z)],[.09,.115,.10],('b8663c','8a9a9a','d8b888')[k%3],11,can=CLAY,liso=True) for k in range(6)],.44,.36)
    # bancada com a massa
    mesa(2.35,3.05,1.9,.90,.62,cor='a5743e');farinha=lambda P,C:C*(1-.0)+(hx('fdf8ec')-C)*(np.clip(fb(P,5.,3.,3)*2.4-.75,0,.9))[:,None];painel((1.45,.652,3.46),(1.8,0,0),(0,0,-.82),18,9,'a5743e',WOOD,mancha=farinha)
    bola((2.15,.71,3.20),(.19,.085,.16),'f6e8c8',2);bola((2.62,.69,3.02),(.085,.055,.085),'f6e8c8',2);bola((2.80,.69,3.20),(.085,.055,.085),'f6e8c8',2);tubo([(1.60,.71,3.36),(1.66,.71,3.35),(1.67,.71,3.35),(2.02,.71,3.28),(2.03,.71,3.28),(2.10,.71,3.27)],[.018,.020,.044,.044,.020,.018],'c89a5a',9,can=WOOD,tampa=True)
    tubo([(1.62,.65,2.88),(1.62,.70,2.88),(1.62,.80,2.88),(1.62,.82,2.88)],[.08,.13,.165,.17],'7a9ab0',14,can=CLAY,liso=True);bola((1.62,.80,2.88),(.14,.05,.14),'fdf8ec',2);[bola((3.06,.695,2.86+.09*k),(.034,.042,.034),'f4e4cc',1) for k in range(3)];vela(3.12,.65,3.30,.14,luz_=.3)
    # balcão de venda, à direita
    mesa(7.75,3.05,1.9,.85,.72,cor='8a5e34',toalha='f6efe0')
    for k in range(3):cesto(7.12+.62*k,3.05,.23,.13,y=.75);[pao(7.12+.62*k+np.cos(a)*.10,.86,3.05+np.sin(a)*.08,2 if k!=1 else 0,0,1.15 if k!=1 else .8) for a in np.linspace(0,6.28,6 if k!=1 else 4)[:-1]];k==0 and pao(7.12,.93,3.05,2,0,1.15)
    tubo([(8.62,.75,3.0),(8.62,.77,3.0),(8.62,.80,3.0),(8.62,.90,3.0),(8.62,.91,3.0)],[.10,.03,.02,.02,.19],'e8e0d0',14,can=CLAY,liso=True);tubo([(8.62,.915,3.0),(8.62,1.02,3.0)],[.16,.155],'e8a8b8',16,can=ROUGH,liso=True,tampa=True);[bola((8.62+np.cos(a)*.115,1.045,3.0+np.sin(a)*.115),(.026,)*3,'c8283a',1) for a in np.linspace(0,6.28,8)[:-1]]
    # sacos de farinha, cesto de pão comprido e barris
    for x,z,e in((.62,6.55,1.7),(.98,6.95,1.55),(.55,7.35,1.75),(9.35,6.75,1.6)):saco(x,z,'e2d6b8',e,'fdf8ec')
    cesto(9.15,7.55,.30,.42);[tubo([(9.15+np.cos(a)*.12,.12,7.55+np.sin(a)*.12),(9.15+np.cos(a)*.21,.50,7.55+np.sin(a)*.21),(9.15+np.cos(a)*.25,.82,7.55+np.sin(a)*.25),(9.15+np.cos(a)*.255,.87,7.55+np.sin(a)*.255)],[.05,.055,.045,.01],CROSTA[k%4],8,can=ROUGH) for k,a in enumerate(np.linspace(0,6.28,8)[:-1])];barril(.55,8.15,1.15)
    for k,x in enumerate((6.72,7.08,3.70,7.42)):  # panelas de cobre na viga
        if x==3.70:continue
        tubo([(x,2.60,1.96),(x,2.36,1.96)],[.006,.006],'332f30',3,liso=True);tubo([(x,2.36,1.98),(x,2.14,2.00)],[.012,.014],'c07840',5,can=ROUGH);tubo([(x,1.98,1.92),(x,1.98,2.02)],[.15-.02*(k%2),.13-.02*(k%2)],'c87a44',14,can=ROUGH,liso=True,tampa=True)
    for x in(2.62,2.90):tubo([(x,2.60,1.92),(x,2.42,1.92)],[.006,.006],'c8b48a',3,liso=True);folhas((x,2.20,1.92),(.07,.20,.07),('e0b850','f0d078'),34,.12,0.,-1.)
    tapete(3.5,6.5,5.0,7.1,'c86a3a','f4e4c0','e8b050');vaso(9.5,8.25,1.2,0,('ffc845','ffffff'));lampiao_teto(2.3,4.4,2.1,.95);lampiao_teto(7.8,4.4,2.1,.95)
padaria_.nome='padaria'
def rei(k):  # retrato pintado: fundo, manto, rosto, barba e coroa
    pele,barba,manto,fundo,coroa=(('e0b090','e8e2d8','7a1f2c','2c4038','e8b840'),('c08a64','2a1c16','2c4a86','4a2c30','d8dce4'),('ecc4a4','a85a2a','3a6a42','2a3050','e8b840'))[k]
    def f(P,C):
        x0,y0,w,h=f.q;u=(P[:,0]-x0)/w*2;v=(P[:,1]-y0)/h*2;c=np.tile(hx(fundo),(len(P),1))*(1.25-.45*np.hypot(u,v))[:,None];p=lambda m,q:c.__setitem__(m,hx(q))
        p((v<-.18-.9*u*u*.8)&(np.abs(u)<.86),manto);p((v<-.22)&(np.abs(u)<.16+.10*(-.2-v)),'f0e8d8');p((np.abs(np.abs(u)-.30-.30*(-.2-v))<.055)&(v<-.22),'e8b840');p(np.hypot(u/.36,(v-.16)/.40)<1,pele);p((np.hypot(u/.40,(v+.08)/.42)<1)&(v<.08)&~((np.abs(u)<.12)&(np.abs(v+.06)<.03)),barba)
        p((np.hypot((np.abs(u)-.145)/.055,(v-.20)/.045)<1),'2a1a14');p((np.abs(np.abs(u)-.15)<.09)&(np.abs(v-.29)<.022),barba);p((np.abs(u)<.40)&(v>.40)&(v<.60+.14*np.abs(np.sin(u*11.8+1.57))),coroa);p((np.abs(u)<.045)&(np.abs(v-.50)<.05),'c8283a')
        return np.clip(c*(.88+.24*fb(P,14.,1.+k,2))[:,None],0,1)
    return f
def quadro_(x,y,w,h,z,k):
    f=rei(k);f.q=(x,y,w,h);painel((x-w/2,y-h/2,z),(w,0,0),(0,h,0),40,48,'888888',mancha=f)
    for s in(-1,1):viga((x+s*(w/2+.02),y-h/2-.05,z+.02),(x+s*(w/2+.02),y+h/2+.05,z+.02),.075,.06,OURO,(0,0,1),can=ROUGH,ch=.4,seg=4);viga((x-w/2-.05,y+s*(h/2+.02),z+.02),(x+w/2+.05,y+s*(h/2+.02),z+.02),.06,.075,OURO,can=ROUGH,ch=.4,seg=4)
    bola((x,y+h/2+.09,z+.03),(.05,.04,.03),OURO,1);viga((x-.13,y-h/2-.13,z+.01),(x+.13,y-h/2-.13,z+.01),.02,.05,'c8a040',can=ROUGH,seg=1)
def poltrona(x,z,g,cor):
    with em(x,0,z,g):
        viga((-.30,.27,.02),(.30,.27,.02),.62,.24,cor,can=ROUGH,ch=.35,seg=4);viga((-.27,.42,.06),(.27,.42,.06),.50,.12,''.join('%02x'%int(min(255,v*306)) for v in hx(cor)),can=ROUGH,ch=.6,seg=4);viga((0,.30,-.27),(0,1.05,-.36),.64,.17,cor,(1,0,0),can=ROUGH,ch=.5,seg=5) if False else [viga((-.32,y,-.27-.05*k),(.32,y,-.27-.05*k),.16,.24,cor,can=ROUGH,ch=.5,seg=4) for k,y in enumerate((.45,.67,.89))]
        for s in(-1,1):viga((s*.36,.50,-.28),(s*.36,.50,.30),.13,.13,cor,can=ROUGH,ch=.6,seg=3);viga((s*.36,.32,-.28),(s*.36,.32,.28),.10,.30,cor,can=ROUGH,ch=.3,seg=3);[viga((s*.30,0,a),(s*.30,.16,a),.06,.06,CARV,(0,0,1),seg=1) for a in(-.24,.26)];[bola((s*.31+0,.93+.0*q,-.27),.018,OURO,1) for q in(0,)]
def lareira_nobre(x):  # lareira escura e larga, com brasão
    with em(x,0,1.25):
        cs=('6e6a70','7e7a7e','5e5a62','8a868a')
        for i in range(9):
            y=.03+.165*i
            for s in(-1,1):caixa((s*(.80+.05*(i%2)),y+.08,.28),(.24-.05*(i%2),.078,.30),cs[rng.integers(4)],0,can=ROUGH,ch=.3,seg=2)
        for i in range(9):y=1.52+.165*i;[y<H-.05 and caixa((-.86+1.72*(k+.5)/5,y+.08,.22),(.166,.078,.24),cs[rng.integers(4)],0,can=ROUGH,ch=.3,seg=1) for k in range(5)]
        viga((-1.15,1.42,.34),(1.15,1.42,.34),.62,.13,CARV,seg=8);painel((-.62,0,.04),(1.24,0,0),(0,1.4,0),8,8,'1c1616');viga((-1.15,.03,.78),(1.15,.03,.78),.50,.07,'7e7a7e',can=ROUGH,seg=8)
        for k in(-1,1):tubo([(-.34,.10,.26+.10*k),(.34,.11,.26-.06*k)],[.065,.06],'4a3020',8,tampa=True)
        tubo([(-.26,.21,.26),(.24,.23,.27)],[.06,.055],'5a3a26',8,tampa=True);bola((0,.10,.28),(.30,.06,.16),'ff7a28',2,k='brilha');FOGOS.append((TF[-1][1][0],.30,1.53,1.6));lampada(0,.55,.55,'ff8a3a',2.2,2.4);CLAR.append((*(TF[-1][1]+V([0,.05,1.1])),1.,.52,.18,1.9))
        # escudo real e espadas cruzadas
        with em(0,2.12,.50):
            for s in(-1,1):viga((-s*.44,-.40,.0),(s*.36,.33,.0),.055,.014,'c8d2dc',(0,0,1),can=ROUGH,ch=.8,seg=3);viga((-s*.44+s*.07-.07,-.40+.12-.05,.01),(-s*.44+s*.07+.07,-.40+.12+.05*1-.04,.01),.03,.03,OURO,can=ROUGH,seg=1)
            P=[(0,0,.09)];n=20
            for i in range(n+1):a=i/n*6.2832;c_,s_=np.sin(a),np.cos(a);P.append((c_*.27*(1 if s_>0 else (1+s_*.55)),s_*(.27 if s_>0 else .37),.03))
            col=lambda p:hx('b0283a') if (p[0]>0)==(p[1]>0) else hx('e8dcc0');add(V(P),np.tile([0,0,1.],(n+2,1)),np.vstack([hx(OURO)]+[col(p) for p in P[1:]]),[(0,i+1,i) for i in range(1,n+1)],'solido',None,ROUGH);tubo(V(P[1:]),[.022]*(n+1),OURO,5,can=ROUGH,liso=True);bola((0,0,.09),(.06,.06,.03),OURO,1)
        for x_,h_ in((-.92,.20),(.92,.16)):tubo([(x_,1.49,.36),(x_,1.52,.36),(x_,1.60,.36)],[.055,.014,.022],OURO,8,can=ROUGH,liso=True);vela(x_,1.59,.36,h_,luz_=.25)
        livros(-.62,-.20,1.49,.36);tubo([(.45,1.49,.36),(.45,1.51,.36),(.45,1.60,.36),(.45,1.68,.36)],[.055,.018,.05,.055],'d8dce4',10,can=ROUGH,liso=True)
def biblioteca_():
    casca('biblioteca',lambda:tabuado(0,10,1.2,8.75,'7a4e30',.27),'8fa0a8','8a9aa4','6e7e88',[(8.55,1.62,.95,.90)],(.05,3.55,6.45,9.95))
    painel((0,0,1.215),(10,0,0),(0,.95,0),40,6,'6b4527',WOOD);viga((0,.97,1.24),(10,.97,1.24),.07,.07,CARV,seg=20);viga((0,2.72,1.9),(10,2.72,1.9),.14,.16,CARV,seg=24);lareira_nobre(5)
    def lv(i,a,b,y,z):livros(a,b,y,z);rng.random()<.0 and None
    estante(1.05,1.45,1.75,5,lv,.46);estante(2.78,1.45,1.45,5,lambda i,a,b,y,z:lv(i,a,b,y,z) if i!=2 else (livros(a,a+.45,y,z),tubo([(b-.38,y,z),(b-.38,y+.02,z),(b-.38,y+.05,z)],[.09,.07,.015],'7a5030',10,can=ROUGH,liso=True),bola((b-.38,y+.17,z),(.115,)*3,'3a7ab0',2),bola((b-.35,y+.20,z+.045),(.075,.05,.075),'5a9a4a',1)),.46)
    with em(.22,0,5.15,np.pi/2):estante(0,0,2.5,5,lv,.46)
    # reis nas paredes
    quadro_(7.18,1.78,.62,.78,1.275,0)
    with em(9.93,0,4.35,-np.pi/2):quadro_(0,1.72,.62,.78,0,1)
    with em(9.93,0,5.55,-np.pi/2):quadro_(0,1.72,.62,.78,0,2)
    # relógio alto
    with em(9.55,0,1.72):
        viga((0,0,0),(0,1.95,0),.46,.36,'5a3420',(0,0,1),ch=.08,seg=8);viga((-.29,1.98,.0),(.29,1.98,.0),.42,.09,'6b4527',seg=2);viga((-.20,2.08,0),(.20,2.08,0),.34,.12,'6b4527',ch=.6,seg=2);viga((-.27,.06,.0),(.27,.06,.0),.42,.12,'6b4527',seg=2);painel((-.13,.45,.19),(.26,0,0),(0,.80,0),2,4,'20140e')
        a=np.linspace(0,6.283,21);add(V([(0,1.62,.195)]+[(np.cos(q)*.165,1.62+np.sin(q)*.165,.195) for q in a]),np.tile([0,0,1.],(22,1)),np.tile(hx('f8f0dc'),(22,1)),[(0,i,i+1) for i in range(1,21)],'solido',None,ROUGH);tubo(np.stack([np.cos(a)*.172,1.62+np.sin(a)*.172,0*a+.195],1),[.017]*21,OURO,5,can=ROUGH,liso=True);[viga((np.cos(q)*.125,1.62+np.sin(q)*.125,.20),(np.cos(q)*.150,1.62+np.sin(q)*.150,.20),.014,.006,'2a1a14',(0,0,1),seg=1) for q in np.arange(12)*.5236];viga((0,1.62,.205),(.06,1.70,.205),.018,.006,'2a1a14',(0,0,1),seg=1);viga((0,1.62,.207),(-.03,1.745,.207),.013,.006,'2a1a14',(0,0,1),seg=1);tubo([(0,1.24,.20),(0,.72,.20)],[.007,.007],OURO,4,can=ROUGH,liso=True);bola((0,.70,.205),(.075,.075,.014),OURO,2)
    # poltronas junto ao fogo, mesinha de xadrez
    poltrona(3.55,2.95,.55,'7a2430');poltrona(6.55,2.95,-.55,'2f4a72')
    mesa(8.05,2.75,1.35,.80,.60,cor='6b4527')  # escrivaninha com mapa
    painel((7.55,.632,3.05),(.95,0,0),(0,0,-.60),26,16,'ecd8a8',mancha=lambda P,C:np.where((fb(P,3.2,7.,3)>.56)[:,None],hx('8ab0a8'),np.where((np.abs(fb(P,3.2,7.,3)-.56)<.012)[:,None],hx('5a3a20'),C))*(.92+.14*fb(P,9.,1.,2))[:,None]);[bola((x,.645,z),(.018,.022,.018),c,1) for x,z,c in((7.75,2.65,'c8283a'),(8.15,2.80,'2a6ae8'),(8.32,2.58,'1fae5a'))]
    vela(8.62,.63,2.55,.16,luz_=.4);livros(8.52,8.70,.63,2.92,.15);tubo([(7.46,.63,2.55),(7.46,.69,2.55)],[.035,.028],'2a2a3a',7,can=ROUGH);tubo([(7.46,.68,2.55),(7.54,.88,2.49)],[.004,.016],'f4f0e8',4);cadeira(8.05,3.52,np.pi)
    # xadrez no canto da frente
    with em(8.95,0,6.75):
        tubo([(0,0,0),(0,.04,0),(0,.08,0),(0,.50,0)],[.24,.20,.05,.05],'6b4527',12,liso=True);caixa((0,.53,0),(.36,.025,.36),'5a3420',can=ROUGH);painel((-.28,.558,.28),(.56,0,0),(0,0,-.56),32,32,'e8d8b0',mancha=lambda P,C:np.where((((P[:,0]+.28)//.07+(P[:,2]+.28)//.07)%2>0)[:,None],hx('4a2c1c'),hx('ecdcb4')))
        for i,(a,b,q,e) in enumerate(((0,0,1,1.),(3,0,1,1.7),(4,1,1,1.9),(6,0,1,1.2),(2,2,1,.9),(5,3,1,.9),(1,1,1,.9),(0,7,0,1.2),(3,6,0,1.9),(4,7,0,1.7),(7,7,0,1.),(2,5,0,.9),(5,5,0,.9),(6,6,0,.9))):x=-.245+.07*a;z=-.245+.07*b;c=('2a1c18','f4ead0')[q];tubo([(x,.56,z),(x,.572,z),(x,.60*1,z),(x,.56+.055*e,z)],[.022,.016,.009,.014],c,7,can=ROUGH,liso=True);bola((x,.565+.06*e,z),.014,c,1)
    cadeira(8.35,6.75,np.pi/2);cadeira(9.52,6.75,-np.pi/2)
    # escada de biblioteca, livros empilhados, baú de lembranças
    for z in(4.35,4.72):viga((.95,0,z),(.44,2.35,z),.05,.05,'a5743e',(0,0,1),seg=6)
    for k in range(7):t=(k+.7)/7.5;viga((.95-.51*t,2.35*t,4.35),(.95-.51*t,2.35*t,4.72),.06,.035,'a5743e',seg=2)
    for x,z,n in((.72,6.75,5),(1.02,7.05,3),(6.0,2.05,4)):[viga((x-.13,.03+.05*k,z+rng.normal(0,.015)),(x+.13,.03+.05*k,z+rng.normal(0,.015)),.20,.045,('7a2a2a','2a4a6a','3a5a3a','8a6a3a')[(k+int(x*7))%4],can=ROUGH,ch=.15,seg=1) for k in range(n)]
    with em(.62,0,7.85,.25):viga((-.42,.22,0),(.42,.22,0),.46,.42,'6b3a22',ch=.08,seg=5);viga((-.44,.47,0),(.44,.47,0),.50,.10,'7a4a2c',ch=.4,seg=5);[viga((z,.24,0),(z+.05,.24,0),.49,.48,'c8963a',can=ROUGH,ch=.1,seg=1) for z in(-.30,.25)];bola((0,.56,.02),(.17,.05,.15),'8a1f2c',2);tubo([(0,.60,.02),(0,.66,.02)],[.085,.10],OURO,12,can=ROUGH,liso=True);[tubo([(np.cos(a)*.10,.655,.02+np.sin(a)*.10),(np.cos(a)*.115,.725,.02+np.sin(a)*.115)],[.022,.004],OURO,5,can=ROUGH,liso=True) for a in np.linspace(0,6.28,8)[:-1]]
    tapete(3.0,7.0,4.6,7.3,'7a1f2c','e2b040','c8604a');lampiao_teto(2.2,4.5,2.1,1.5);lampiao_teto(7.8,4.7,2.1,1.5);lampada(5,2.3,6.2,'ffc890',.9,3.);vaso(9.5,8.2,1.3,0,('ffffff','f59ac0'))
biblioteca_.nome='biblioteca'
CERAS=('fbf3dc','f0c84a','c8303a','3a6ac0','4a9a5a','8a4ab0','e88a3a','e8a0b8','fbf3dc')
def velao(x,y,z,r,h,cor,acesa=True):
    n=9;tubo([(x,y,z),(x,y+h,z)],[r,r*.94],cor,10,can=ROUGH,liso=True,tampa=True);[tubo([(x+np.cos(a)*r*.98,y+h,z+np.sin(a)*r*.98),(x+np.cos(a)*r*1.02,y+h*(1-q),z+np.sin(a)*r*1.02)],[r*.16,r*.20],cor,5,can=ROUGH) for a,q in zip(rng.uniform(0,6.28,3),rng.uniform(.2,.6,3))];viga((x,y+h,z),(x,y+h+.022,z),.006,.006,'2a1c14',(0,0,1),seg=1)
    if acesa:bola((x,y+h+.045,z),(.013,.030,.013),'ffd070',1,k='brilha');P_=TF[-1][1]+TF[-1][0]@V([x,y+h+.05,z],float);CLAR.append((*P_,1.,.62,.28,.36))
def velas_():
    casca('velas',lambda:tabuado(0,10,1.2,8.75,'8a6248',.27),'cdbfd2','c4b4ca','a898b0',[(5.0,1.66,.95,.90)])
    viga((0,2.72,1.9),(10,2.72,1.9),.14,.16,CARV,seg=24)
    def vs(i,x0,x1,y,z):
        x=x0+.09;k=i*3
        while x<x1-.03:r=rng.uniform(.034,.060);velao(x,y,z+rng.normal(0,.03),r,rng.uniform(.12,.30),CERAS[k%9],k%5==0 and i in(1,3));x+=r*2+.045;k+=1
    estante(1.75,1.45,2.6,5,vs,.45);estante(8.15,1.45,2.9,5,lambda i,a,b,y,z:vs(i+1,a,b,y,z) if i!=2 else [caixa((a+.17+.31*k,y+.075,z),(.13,.075,.09),('f0c84a','e0b038')[k%2],can=ROUGH,ch=.25) for k in range(9)],.45)
    # varal de velas mergulhadas
    for z in(3.10,3.52):
        viga((3.45,2.06,z),(6.55,2.06,z),.045,.045,'a5743e',seg=8);[tubo([(x,2.95,z),(x,2.08,z)],[.008,.008],'c8b48a',3,liso=True) for x in(3.6,5.0,6.4)]
        for k in range(17):x=3.56+.18*k;c=CERAS[(k//3+int(z*3))%9];tubo([(x,2.07,z),(x,1.97,z)],[.004,.004],'f4f0e8',3,liso=True);tubo([(x,1.98,z),(x,1.90,z),(x,1.66,z),(x,1.63,z)],[.006,.022,.028,.012],c,7,can=ROUGH,liso=True)
    # caldeirão de cera sobre o braseiro
    with em(1.35,0,3.35):
        for k in range(9):a=k*.698;caixa((np.cos(a)*.36,.10,np.sin(a)*.36),(.12,.10,.10),('a89f8c','938a78','b8ae98')[k%3],0,can=ROUGH,ch=.35,seg=1)
        bola((0,.10,0),(.26,.07,.26),'ff7a28',2,k='brilha');FOGOS.append((*(TF[-1][1]+V([0,.20,.20])),.75));lampada(0,.45,.45,'ff8a3a',1.4,1.8);CLAR.append((*(TF[-1][1]+V([0,.05,.5])),1.,.52,.18,1.3))
        tubo([(0,.26,0),(0,.32,0),(0,.52,0),(0,.66,0),(0,.70,0)],[.18,.31,.36,.30,.33],'2e2a2e',16,can=ROUGH,liso=True);a=np.linspace(0,6.283,19);add(V([(0,.665,0)]+[(np.cos(q)*.30,.655,np.sin(q)*.30) for q in a]),np.tile([0,1.,0],(20,1)),np.tile(hx('ffe49a'),(20,1)),[(0,k+1,k) for k in range(1,19)],'solido',None,ROUGH);viga((.10,.60,.05),(.42,1.05,-.10),.035,.035,'a5743e',seg=3)
        for s in(-1,1):viga((s*.52,0,0),(s*.30*0+s*.06,1.55,0),.05,.05,CARV,(0,0,1),seg=4)
        tubo([(0,1.52,0),(0,.95,0)],[.010,.010],'2a2628',4,can=ROUGH,liso=True)
    # bancada de moldes
    mesa(7.85,3.30,1.9,.90,.62,cor='7a5232')
    for k in range(5):tubo([(7.12+.17*k,.65,3.10),(7.12+.17*k,.86,3.10)],[.055,.055],'a8b0b8',9,can=ROUGH,liso=True);tubo([(7.12+.17*k,.861,3.10),(7.12+.17*k,.872,3.10)],[.045,.045],CERAS[k+1],8,can=ROUGH,tampa=True)
    for k,(x,z,r,h,c) in enumerate(((8.20,3.12,.07,.26,1),(8.38,3.24,.055,.17,2),(8.55,3.08,.06,.33,0),(8.28,3.40,.05,.13,5),(8.62,3.36,.05,.20,3))):velao(x,.65,z,r,h,CERAS[c])
    lampada(8.4,1.05,3.35,'ffb060',1.0,1.9);tubo([(7.25,.65,3.48),(7.25,.70,3.48),(7.25,.78,3.48)],[.06,.11,.13],'c87a44',12,can=ROUGH,liso=True);viga((7.55,.66,3.45),(7.85,.66,3.50),.05,.03,'c8d2dc',can=ROUGH,seg=1);[tubo([(7.55+.03*k,.655,3.32),(7.95,.655,3.28+.02*k)],[.005,.005],'f4f0e8',3,liso=True) for k in range(4)]
    # favos, colmeia de palha, caixotes com velas embaladas
    with em(9.45,0,4.75):
        for k in range(8):y=.10+.085*k;R_=.33*np.sqrt(max(.03,1-(k/8.4)**2.4));a=np.linspace(0,6.283,19);tubo(np.stack([np.cos(a)*R_,0*a+y,np.sin(a)*R_],1),[.050]*19,('d8a848','c89838')[k%2],6,can=ROUGH)
        bola((-.33,.16,.06),(.03,.055,.06),'2a1a10',1);viga((-.42,.03,0),(.42,.03,0),.84,.06,'8a5e34',seg=3)
    for x,z,g,cs_ in((.55,5.2,.1,(0,1,2)),(.60,5.95,-.12,(3,4,5)),(9.42,6.0,.08,(6,7,0)),(9.38,6.75,-.1,(2,5,1))):
        caixote(x,z,.25,0,g);[tubo([(x-.15+.10*i,.20,z-.14+.095*j),(x-.15+.10*i,.55-.02*((i+j)%3),z-.14+.095*j)],[.036,.034],CERAS[cs_[(i+j)%3]],7,can=ROUGH,tampa=True,liso=True) for i in range(4) for j in range(4)]
    # castiçais grandes e lustre
    for x,z in((3.15,2.15),(6.35,2.15)):castical(x,z,1.25,3)
    with em(5.0,2.02,5.0):
        a=np.linspace(0,6.283,25);tubo(np.stack([np.cos(a)*.52,0*a,np.sin(a)*.52],1),[.028]*25,CARV,6);[tubo([(np.cos(q)*.52,.02,np.sin(q)*.52),(0,.62,0)],[.008,.008],'332f30',3,liso=True) for q in(0,2.094,4.189)];tubo([(0,.60,0),(0,.90,0)],[.012,.012],'332f30',4,liso=True)
        for k in range(8):q=k*.7854;tubo([(np.cos(q)*.52,.02,np.sin(q)*.52),(np.cos(q)*.52,.045,np.sin(q)*.52)],[.02,.05],OURO,8,can=ROUGH,liso=True);velao(np.cos(q)*.52,.045,np.sin(q)*.52,.024,.13,'fbf3dc')
        lampada(0,-.10,0,'ffb468',1.5,3.0)
    for x,z,l in((.45,7.55,((0,0,.11,.42,2),(.26,.10,.08,.26,0),(.08,.27,.07,.17,1))),(9.45,7.95,((0,0,.11,.36,5),(-.26,.06,.08,.24,0),(-.05,-.26,.07,.16,6)))):[velao(x+a,.0,z+b,r,h,CERAS[c]) for a,b,r,h,c in l];lampada(x,.55,z,'ffb060',.55,1.5)
    cadeira(6.55,3.35,np.pi/2);barril(.6,8.3,1.05);tapete(3.3,6.7,4.6,7.2,'4a2f6a','e8c050','9a6ac0');lampiao_teto(2.4,4.7,2.15,.6) if False else None
velas_.nome='velas'
SALAS=[]
def grava_sala(k,f):
    with em(k*20,0,0):f()
    SALAS.append(f.nome)
for k,f in enumerate((igreja_,loja_,estabulo_,casa_,tecela_,marceneiro_,pantano_,padaria_,biblioteca_,velas_)):grava_sala(k,f)
print('peças',{k:sum(len(x[3]) for x in v) for k,v in PT.items() if v},'luzes',len(LZ),round(time.time()-T0,1),flush=True)
# ---- luz ----
gv=open('vila_grava.py').read();i=gv.index("lib=ctypes.CDLL");exec(gv[i:gv.index("JT={k:junta")]);lib.ponto.argtypes=[fp,fp,ctypes.c_int,fp,ctypes.c_float,ctypes.c_float,ctypes.c_int,ctypes.c_float,fp]
# palha e cavacos no chão não fazem sombra
JT={k:junta(k) for k in PT if PT[k]};tr=np.concatenate([JT[k][0][JT[k][3]].reshape(-1,9) for k in('solido','folha','folha2','ceu') if k in JT]);tr=np.ascontiguousarray(tr[~((tr[:,[1,4,7]].max(1)<.05)&(tr[:,[1,4,7]].min(1)>.0095))].astype('f4'));  lib.prepara(tr,len(tr))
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
J=dict(asset=dict(version='2.0',generator='interior.py'),scene=0,scenes=[dict(nodes=list(range(len(ME))))],nodes=[dict(mesh=i,name=m['name']) for i,m in enumerate(ME)],meshes=ME,materials=mats,textures=[dict(source=i,sampler=0) for i in range(2)],samplers=[dict(magFilter=9729,minFilter=9987)],images=ims,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))],extras=dict(x0=-5,x1=195,z0=0,z1=10,chamines=[],luzes=[],pontes=[],clar=[list(map(float,c)) for c in CLAR],velas=[],salas=SALAS,fogos=[list(map(float,c)) for c in FOGOS]))
x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,'tri',TOT,'MB',round((len(x)+len(y))/1e6,2),round(time.time()-T0,1),'s')
