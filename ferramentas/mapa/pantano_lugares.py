# Pântano do Bispo: usa as peças definidas em vila_lugares.py
VP=(('3a5f34','7f9a4a'),('2f5a40','6f9a5c'),('4a6430','95a24c'),('34583a','74904a'))
def cipos(c,r,n,L,cor='5f7a3c'):
    for _ in range(n):
        a=rng.random()*6.28;k=rng.uniform(.6,1.);p=V(c)+V([np.cos(a)*r*k,rng.uniform(-.1,.1),np.sin(a)*r*k]);l=L*rng.uniform(.6,1.2);tubo([p,p-V([.02,l*.5,0]),p-V([rng.normal(0,.03),l,0])],[.013,.010,.004],cor,3,liso=True)
        if rng.random()<.8:folhas(p-V([0,l*.55,0]),(.05,l*.42,.05),VP[rng.integers(4)],int(12+10*l),.11,.45,-1.)
def musgo(p,L,n=1):  # barba-de-velho
    for _ in range(n):q=V(p)+rng.normal(0,.05,3);l=L*rng.uniform(.6,1.2);folhas(q-V([0,l*.5,0]),(.055,l*.5,.055),('6f7f5a','a8b088'),int(16*l/.4)+6,.10,.5,-1.)
def salgueiro(x,z,e=1.,perto=1.):
    y=al(x,z);b=V([x,y,z]);H=1.35*e;k=rng.normal(0,.16,2);co=VP[rng.integers(4)];pts=[b+V([k[0]*np.sin(t*3),H*t-.1,k[1]*np.sin(t*2.6)]) for t in np.linspace(0,1,8)];tubo(pts,[.25*e*(1.6-1.3*t if t<.4 else 1.08-.5*(t-.4))*.8 for t in np.linspace(0,1,8)],'4f4634',9)
    for _ in range(5):a=rng.random()*6.28;tubo([b+V([0,.16,0]),b+V([np.cos(a)*.30,.05,np.sin(a)*.30])*e,b+V([np.cos(a)*.62,-.08,np.sin(a)*.62])*e],[.10*e,.065*e,.02],'463d2c',5)
    ce=pts[-1]+V([0,.18*e,0])
    for q in range(6):a=q/5*6.28+rng.random();o=V([np.cos(a)*.62,rng.uniform(-.10,.18),np.sin(a)*.62])*e*(q>0);folhas(ce+o,V([.62,.36,.62])*e,co,int(96*perto),.34*e/perto**.4)
    for q in range(int(15*perto)):  # cortina de galhos caídos
        a=q/int(15*perto)*6.28+rng.random()*.3;r=rng.uniform(.75,1.12)*e;l=rng.uniform(.55,1.0)*e;folhas(ce+V([np.cos(a)*r,-l*.45,np.sin(a)*r]),(.085,l*.5,.085),co,int(15*l)+7,.17,.9,-1.)
def mangue(x,z,e=1.,perto=1.):
    y=al(x,z);b=V([x,y,z]);H=1.5*e;co=VP[rng.integers(4)];j=b+V([0,.55*e,0]);n=7
    for q in range(n):a=q/n*6.28+rng.normal(0,.2);r=rng.uniform(.42,.66)*e;c,s=np.cos(a),np.sin(a);tubo([j+V([0,rng.uniform(-.05,.15),0]),j+V([c*r*.55,-.08*e,s*r*.55]),b+V([c*r*.92,.18*e,s*r*.92]),b+V([c*r,-.15,s*r])],V([.075,.062,.048,.040])*e,'54452f',5)
    top=b+V([rng.normal(0,.12),H,rng.normal(0,.12)]);tubo([j-V([0,.1,0]),(j+top)/2+V([rng.normal(0,.08),0,rng.normal(0,.08)]),top],V([.14,.11,.08])*e,'5a4a34',7);ce=top+V([0,.12*e,0])
    for q in range(5):a=q/4*6.28+rng.random();folhas(ce+V([np.cos(a)*.55,rng.uniform(-.12,.2),np.sin(a)*.55])*e*(q>0),V([.56,.38,.56])*e,co,int(92*perto),.33*e/perto**.4)
    cipos(ce,.75*e,int(6*perto),.7*e)
def seca(x,z,e=1.,perto=1.):
    y=al(x,z);cor=('5c5346','6a6052','4d463c')[rng.integers(3)]
    def ramo(p,d,L,r,n):
        q=[p];[q.append(q[-1]+nz(d+rng.normal(0,.30,3))*L/4) for _ in range(4)];tubo(q,np.linspace(r,r*.5,5),cor,5 if n<2 else 7)
        if n:[ramo(q[-1 if k else 3],nz(d+rng.normal(0,.62,3)+V([0,.12,0])),L*.68,r*.5,n-1) for k in range(3 if n>1 else 2)]
        elif rng.random()<.42*perto:musgo(q[-1],.42*e)
    ramo(V([x,y-.1,z]),V([rng.normal(0,.12),1,rng.normal(0,.12)]),1.25*e,.17*e,3 if perto>.8 else 2)
    for _ in range(4):a=rng.random()*6.28;b=V([x,y,z]);tubo([b+V([0,.12,0]),b+V([np.cos(a)*.24,.03,np.sin(a)*.24])*e,b+V([np.cos(a)*.46,-.08,np.sin(a)*.46])*e],[.08*e,.05*e,.02],cor,5)
LUM=('7fffd0','b8ff6a','7ac8ff','d08aff')
def cogu(x,z,e,cor=0,y=None,cl=True):
    y=al(x,z) if y is None else y;k=rng.normal(0,.05,2)*e;tubo([(x,y-.05,z),(x+k[0]*.5,y+.16*e,z+k[1]*.5),(x+k[0],y+.31*e,z+k[1])],V([.062,.045,.040])*e,'d8d0b8',8 if e>.6 else 5,can=ROUGH);c=V([x+k[0],y+.29*e,z+k[1]]);v,f=(IV3,IF3) if e>1.6 else (IV2,IF2) if e>.45 else ico(1);P=v.copy();P[:,1]=np.where(P[:,1]>0,P[:,1],P[:,1]*.12);h=hx(LUM[cor]);t=ss(.0,.9,v[:,1:2]);co=hx(('2f7a70','6a8a2c','2f5f96','6a3a96')[cor])*(1-t)+h*.8*t;add(c+P*V([.21,.17,.21])*e,nz(v*V([1,1.3,1])),co*(.85+.3*fb(v,3.,x,2))[:,None],f,'solido',v[:,[0,2]],ROUGH)
    n=int(7+3*min(e,2)) if e>1.2 else 5 if e>.45 else 3
    for i in range(n):  # pintas acesas
        a=i*2.4;s=.25+.62*(i/n);u=nz(V([np.cos(a)*s,1.02-s*.7,np.sin(a)*s]));bola(c+u*V([.212,.172,.212])*e,V([.020,.014,.020])*e*(1.25-.5*i/n),LUM[cor],1 if e>1.6 else 0,k='brilha')
    if e<.7:return
    a=np.linspace(0,6.283,15 if e>1.6 else 9);tubo(np.stack([c[0]+np.cos(a)*.185*e,0*a+c[1]-.016*e,c[2]+np.sin(a)*.185*e],1),[.013*e]*len(a),LUM[cor],4,k='brilha',liso=True)
    if cl:h=hx(LUM[cor]);CLAR.append((x,y+.03,z+.05,*h,min(1.9,.75*e+.3)))
def cogus(x,z,e,cor,n=4):
    cogu(x,z,e,cor)
    for i in range(n):a=i/n*6.28+rng.random();r=.24*e*rng.uniform(.9,1.4)+.06;cogu(x+np.cos(a)*r,z+np.sin(a)*r,e*rng.uniform(.22,.48),cor,cl=False)
def caveira(c,e=1.,g=0.,k='solido'):
    with em(*c,g):
        bola((0,.07*e,0),V([.085,.082,.092])*e,'d8d0b4',2);bola((0,.012*e,.028*e),V([.055,.040,.060])*e,'cfc6a8',1)
        for s in(-1,1):bola((s*.034*e,.066*e,.078*e),V([.022,.025,.016])*e,'1a1410',1)
        bola((0,.036*e,.090*e),V([.010,.014,.006])*e,'1a1410',1)
def totem(x,z,cor=0):
    y=al(x,z);tubo([(x,y-.05,z),(x+.03,y+.6,z),(x,y+1.18,z)],[.075,.060,.05],'5a4630',8);viga((x-.26,y+.92,z),(x+.26,y+.98,z),.05,.05,'5a4630',seg=2);caveira((x,y+1.16,z+.01),1.35)
    for s in(-1,1):tubo([(x+s*.10,y+1.27,z),(x+s*.20,y+1.38,z),(x+s*.19,y+1.52,z)],[.026,.019,.004],'b8ac8c',6,can=ROUGH,liso=True)
    for s in(-1,1):tubo([(x+s*.24,y+.95,z+.02),(x+s*.24,y+.72,z+.03)],[.006,.006],'8a7a5a',3,liso=True);bola((x+s*.24,y+.68,z+.03),(.045,.055,.045),LUM[(cor+(s>0)*2)%4],1,k='brilha')
    for q in range(5):a=q*1.3;tubo([(x+np.cos(a)*.05,y+1.02,z+np.sin(a)*.05),(x+np.cos(a)*.10,y+.82-.05*(q%2),z+np.sin(a)*.10)],[.016,.004],('8a3a4a','c8b48a','4a6a5a')[q%3],4,liso=True)
    CLAR.append((x,y+.03,z+.15,*hx(LUM[cor]),1.1));[pedra(x+.16*np.cos(a),z+.14*np.sin(a),.08,y=y+.02) for a in(0,2.1,4.2)]
def tumba(x,z,g=0.,t=0):
    y=al(x,z)
    with em(x,y,z,g):
        co=('8f8d88','7f7e78')[t%2]
        if t%3==0:caixa((0,.26,0),(.19,.28,.055),co,1,can=ROUGH,ch=.2);an=np.linspace(0,np.pi,8);P=[(np.cos(a)*.19,.54+np.sin(a)*.15,0) for a in an];[viga(((P[i][0]+P[i+1][0])/2*0,.54,0),((P[i][0]+P[i+1][0])/2*.93,.54+((P[i][1]+P[i+1][1])/2-.54)*.93,0),.115,.09,co,(0,0,1),can=ROUGH,seg=1,var=.02) for i in range(7)]
        elif t%3==1:caixa((0,.34,0),(.055,.36,.05),co,1,can=ROUGH,ch=.2);caixa((0,.46,0),(.20,.055,.05),co,0,can=ROUGH,ch=.2);caixa((0,.05,0),(.17,.06,.13),co,can=ROUGH)
        else:caixa((0,.10,.0),(.24,.11,.42),co,2,can=ROUGH,ch=.15);caixa((.02,.24,.0),(.26,.035,.45),'9c9a92',2,can=ROUGH,ch=.3)
        for s in(-.14,.15):tubo([(s,.0,.26),(s,.10,.26)],[.022,.020],'e8dcc0',6,can=ROUGH,liso=True);bola((s,.135,.26),(.012,.028,.012),'ffb84a',1,k='brilha')
    CLAR.append((x,y+.03,z+.3,1.,.6,.24,.9))
def palafita(cx,zf,telha,luz_='c8ff8a',w=1.9,d=1.5,bruxa=False):
    """cabana sobre estacas, torta"""
    with em(cx,0,zf):
        a=w/2;b=.34;h=1.12;t0=b+.05
        for x in(-a+.06,0,a-.06):
            for z in(-.05,-d+.08):tubo([(x,-.4,z),(x+rng.normal(0,.02),b,z)],[.065,.055],'4a3c28',7)
        for k in range(8):viga((-a-.1+(w+.2)*(k+.5)/8,b,.42),(-a-.1+(w+.2)*(k+.5)/8,b,-d),(w+.2)/8-.012,.05,'6a5638',ch=.3,var=.18,seg=4)
        for i in range(4):viga((-.52-.02*i+.50,b-.09-.09*i,.50+.10*i),(.10+.02*i+.44-.02,b-.09-.09*i,.50+.10*i),.12,.045,'75603e',ch=.3,seg=2)
        inc=.10
        for k in range(12):
            x=-a+w*(k+.5)/12
            if not(.02<x<.52):viga((x,t0,0),(x+inc*.7,t0+h,0),w/12-.008,.05,('6a5638','5c4a30','78643f')[k%3],(0,0,1),var=.14)
        for s in(-1,1):
            for k in range(8):z=-d*(k+.5)/8;viga((s*a,t0,z),(s*a+inc*.7,t0+h,z),d/8-.006,.05,('6a5638','5c4a30','78643f')[k%3],(1,0,0),var=.14)
        painel((-a+.02,t0,-.03),(w-.04,0,0),(inc*.6,h,0),6,5,'2a2016',WOOD)
        for k in range(4):viga((.07+.13*k+.02,t0+.02,.012),(.07+.13*k+.06,t0+.86,.012),.122,.04,'4a3826',(0,0,1),var=.14,seg=2)
        viga((-.02,t0,.03),(.05,t0+.96,.03),.07,.07,CARV,(0,0,1));viga((.55,t0,.03),(.62,t0+.96,.03),.07,.07,CARV,(0,0,1));viga((-.06,t0+.95,.03),(.72,t0+.99,.03),.08,.08,CARV);bola((.47,t0+.42,.045),.02,'c8a040',1)
        an=np.linspace(0,6.283,13);xj,yj=-.48,t0+.62;add(V([(xj,yj,.032)]+[(xj+np.cos(q)*.17,yj+np.sin(q)*.17,.032) for q in an]),np.tile([0,0,1.],(14,1)),np.vstack([hx('fff6c0'),np.tile(hx(luz_),(13,1))]),[(0,i,i+1) for i in range(1,13)],'luz');tubo(np.stack([xj+np.cos(an)*.185,yj+np.sin(an)*.185,0*an+.04],1),[.03]*13,CARV,6);viga((xj-.17,yj,.045),(xj+.17,yj,.045),.022,.02,CARV,seg=1);viga((xj,yj-.17,.045),(xj,yj+.17,.045),.022,.02,CARV,(0,0,1),seg=1)
        ht=t0+h;hr=.95 if not bruxa else 1.15;top=V([inc+.05,ht+hr,-d*.5])
        for s in(-1,1):
            e=V([s*(a+.28)+inc*.7,ht-.18,.30]);r=V([inc+.04,ht+hr,.34]);u=V([0,0,-(d+.55)]);telhado(e,u,r-e,telha,(.15,.19),'ardosia');viga(e-V([0,.04,0]),r-V([0,.04,0]),.06,.09,CARV)
        n_=6
        for i in range(n_):y0,y1=ht+hr*.95*i/n_,ht+hr*.95*(i+1)/n_;x0=a*(1-i/n_);x1=a*(1-(i+1)/n_);xm=inc*.7;P=V([(-x0+xm,y0,0),(x0+xm,y0,0),(x1+xm,y1,0),(-x1+xm,y1,0)]);add(P,np.tile([0,0,1.],(4,1)),cv_('5c4a30',.12),[(0,1,2),(0,2,3)],'solido',P[:,:2],WOOD)
        cumeeira((inc+.04,ht+hr+.05,.36),(inc+.04,ht+hr+.05,-d-.2),telha,.05)
        for _ in range(9):s=rng.choice([-1,1]);t=rng.random();musgo((s*(a+.26)*(1-t*.0)+inc*.7,ht-.14,.28-t*(d+.4)),.30)
        lanterna(.86*a+.05,t0+.78,.20,.9);viga((.86*a+.05,t0+1.0,0),(.86*a+.05,t0+1.0,.24),.025,.025,'332f30',can=ROUGH,seg=1)
        if bruxa:
            caveira((inc+.04,ht+hr-.42,.10),1.6);tubo([(-.75*a,ht+.35,-.8),(-.75*a-.05,ht+1.05,-.8),(-.75*a+.06,ht+1.35,-.8)],[.11,.10,.09],'5a5a5e',8,can=ROUGH);tubo([(-.75*a+.06,ht+1.33,-.8),(-.75*a+.06,ht+1.40,-.8)],[.13,.12],'4a4a4e',8,can=ROUGH,tampa=True);CHAM.append((cx-.75*a+.06,ht+1.5,zf-.8))
            for k in range(5):x=-a+.18+.17*k;tubo([(x,t0+h-.02,.06),(x+.01,t0+h-.2,.07)],[.005,.005],'a89a70',3,liso=True);[folhas,lambda c,r,co,n,t:bola(c,.035,LUM[k%4],1,k='brilha')][k%2]((x+.01,t0+h-.27,.07),(.03,.07,.03),(('7a5a8a','a87ab0'),('8a7a3a','b8a85a'))[k//2%2],14,.07)
def caldeirao(x,z):
    y=al(x,z);t=np.linspace(0,1,8);tubo([(x,y+.10+.40*q,z) for q in t],[.12+.17*np.sin(min(1,q*1.35)*np.pi*.5)-.05*ss(.6,1,q) for q in t],'2e2c34',14,can=ROUGH,liso=True);a=np.linspace(0,6.283,17);tubo(np.stack([x+np.cos(a)*.245,0*a+y+.50,z+np.sin(a)*.245],1),[.028]*17,'3a3842',6,can=ROUGH,liso=True)
    add(V([(x,y+.475,z)]+[(x+np.cos(q)*.225,y+.465,z+np.sin(q)*.225) for q in a]),np.tile([0,1.,0],(18,1)),np.vstack([hx('d8ffb0'),np.tile(hx('58e070'),(17,1))]),[(0,k+1,k) for k in range(1,17)],'brilha')
    for q in(0,1,2):b=q*2.09+.5;tubo([(x+np.cos(b)*.17,y+.16,z+np.sin(b)*.17),(x+np.cos(b)*.23,y-.02,z+np.sin(b)*.23)],[.035,.025],'2e2c34',6,can=ROUGH)
    for q in range(5):b=q*1.257;viga((x+np.cos(b)*.24,y+.03,z+np.sin(b)*.24),(x-np.cos(b)*.02,y+.08,z-np.sin(b)*.02),.05,.05,'4a3020',seg=1)
    for q in(.2,1.4,2.7,4.4):bola((x+np.cos(q)*.13,y+.49,z+np.sin(q)*.13),.030+.012*np.sin(q*7),'a8ff90',1,k='brilha')
    CLAR.append((x,y+.03,z+.1,.4,1.,.45,1.5))
def tabuas(x0,x1,z,eixo=0):  # passadiço de tábuas sobre a lama
    n=int(abs(x1-x0)/.19)
    for i in range(n):
        if rng.random()<.14:continue
        t=x0+(x1-x0)*(i+.5)/n;h=.018+rng.uniform(0,.012);w=.44+rng.uniform(-.06,.06);g=rng.normal(0,.05);viga(*(((t-g*.4,h,z-w),(t+g*.4,h,z+w)) if eixo==0 else ((z-w,h,t-g*.4),(z+w,h,t+g*.4))),.165,.04,('75603e','6a5638','84704a')[rng.integers(3)],ch=.35,var=.16,seg=2)
# ---- distribuição ----
palafita(47,44+FR,'4a3a5c','c8ff8a',2.05,1.6,True);palafita(55,39+FR,'5a5236','ffd08a');palafita(33,29+FR,'6a5a44','ffd08a')
caldeirao(49,43);viga((45,0,28),(45,.95,28),.065,.065,CARV,(0,0,1));tubo([(45,.90,28),(45,1.06,28)],[.05,.095],'3a3638',9,can=ROUGH,liso=True)
for i,(x,z) in enumerate(((32,38),(43,26),(52,28),(34,41))):totem(x,z,i)
for i,(x,z,e) in enumerate(((35,30,2.6),(41,29,3.0),(36,43,2.7),(46,26,2.4),(53,34,2.9),(53,41,2.5),(39,25,2.6))):cogus(x,z,e,i%4,5)
sm_=open('vila_lugares.py').read();sm_=sm_[sm_.index('# ---- moinho'):sm_.index('# pás (nó')].replace("with em(20,0,42.0):","with em(37,0,30.0):").replace('eadcb8','b8b09a').replace('b8502e','5a4a5c');exec(sm_);VELAS.append((37,2.22,30.90))
for k in range(6):a=rng.random()*6.28;musgo((37+np.cos(a)*.62,2.45,30+np.sin(a)*.62),.4)
for i,(x,z,g) in enumerate(((55,45,.1),(57,44,-.12),(54.55,44.5,.2),(55.6,44.4,-.1),(57.6,44.6,.15),(56.4,45.5,0.))):tumba(x,z,g,i)
for a,b in(((53.9,45.6),(58.2,45.6)),):
    n=17
    for i in range(n+1):x=a[0]+(b[0]-a[0])*i/n;tubo([(x,-.05,45.75),(x+rng.normal(0,.01),.52+.05*(i%2),45.75)],[.014,.010],'2e2c30',4,can=ROUGH,liso=True)
    for h in(.14,.42):viga((a[0],h,45.75),(b[0],h,45.75),.022,.022,'2e2c30',can=ROUGH,seg=6)
ruina(39,20);ruina(48,18)
# passadiços: estradas do pântano
tabuas(31.5,43.4,27.1);tabuas(46,55,27.1);tabuas(32,42.8,39.12);tabuas(45.2,51.5,39.12);tabuas(39.6,44.4,44.12,1)
for z in np.arange(39.7,44.2,.95):
    for s in(-1,1):tubo([(44+s*.50,-.4,z),(44+s*.50,.40,z)],[.045,.038],'4a3c28',6,tampa=True)
for s in(-1,1):tubo([(44+s*.50,.36-.05*(k%2),z) for k,z in enumerate(np.arange(39.7,44.2,.475))],[.012]*len(np.arange(39.7,44.2,.475)),'a8986a',4,liso=True)
rx_=float(rio(39.));ponte(rx_-1.75,rx_+1.75,39.12);PONTE=[(rx_-1.75,rx_+1.75,39.12)];rx2=float(rio(27.));ponte(rx2-1.75,rx2+1.75,27.12);PONTE.append((rx2-1.75,rx2+1.75,27.12))
placas(29,38,((1,'8a6238'),(-1,'9a7040')))
# ---- catedral afundada no meio do lago, com a estátua do Bispo ----
def arco_(x,z,y0,w,H,quebra=0.):
    PCc=('8c8f86','7c8078','9a9c90')
    for s in(-1,1):
        y=y0
        while y<y0+H*(1 if s<0 or not quebra else 1-quebra):viga((x+s*w,y,z-.13),(x+s*w,y,z+.13),.24,.17,PCc[rng.integers(3)],can=ROUGH,ch=.3,seg=1);y+=.175
    n=11
    for k in range(n):
        if quebra and k>n*(1-quebra):continue
        a0=np.pi*(k+.5)/n;p=lambda q:V([x-np.cos(a0)*(w+q),y0+H+np.sin(a0)*(w*1.35+q),z]);viga(p(-.11),p(.13),.17*w/.5,.26,PCc[rng.integers(3)],(0,0,1),can=ROUGH,ch=.25,seg=1)
with em(45.4,0,35.4,.12):
    b0=-.35
    for i,(x,z,H,q) in enumerate(((-2.4,-.6,1.5,0),(-1.05,-.6,1.7,0),(.3,-.6,1.6,.45),(2.2,-.6,.9,.6))):arco_(x,z,b0,.55,H,q)
    for x,z,H in((-3.05,1.2,1.9),(-3.0,-.55,2.4),(2.95,-.5,1.3),(2.6,1.3,.8),(.9,1.6,.55)):
        y=b0
        while y<b0+H:tubo([(x,y,z),(x+rng.normal(0,.01),y+.21,z)],[.20,.195],'8c8f86',10,can=ROUGH,tampa=True,var=.12);y+=.215
        musgo((x,b0+H,z+.15),.3,2)
    with em(-3.0,b0,-2.0,.2):  # torre inclinada
        A_=.13;TF.append((TF[-1][0]@V([[np.cos(A_),-np.sin(A_),0],[np.sin(A_),np.cos(A_),0],[0,0,1]]),TF[-1][1]))
        for q in range(4):
            with em(0,0,0,q*np.pi/2):pedras_parede((-.62,0,.62),(1.24,0,0),2.5,('8c8f86','7c8078','9a9c90','6c7068'),.30,.19,furo=lambda x,y:abs(x-.62)<.17 and 1.5<y<2.1);[viga((-.62+.31*k,2.5,.60),(-.62+.31*k,2.5+.32*(k%2)+.08,.60),.26,.14,'8c8f86',(0,0,1),can=ROUGH,seg=1) for k in range(5)]
        painel((-.17,1.5,.60),(.34,0,0),(0,.6,0),2,2,'8affc8',k='brilha');TF.pop()
    # Bispo: estátua com mitra
    with em(.2,b0,.9):
        caixa((0,.22,0),(.52,.24,.44),'7c8078',can=ROUGH,ch=.12);caixa((0,.52,0),(.42,.08,.36),'8c8f86',can=ROUGH,ch=.2);P,N,I=malha_glb('gente.glb','abadessa');P=P*1.75;c=hx('8f948a')*(.6+.6*fb(P,12.,2.,4))[:,None];mu=ss(.35,.85,N[:,1:2])*ss(.36,.56,fb(P,5.,8.,3))[:,None];c=c*(1-mu*.75)+hx('6f8a4a')*mu*.75;add(P+V([0,.58,0]),N,c,I,'solido',P[:,:2],ROUGH)
        yh=.58+.955*1.75
        for z_,s in((.055,1),(-.055,-1)):P=V([(-.13,yh,z_),(.13,yh,z_),(.155,yh+.20,z_*.8),(0,yh+.46,z_*.25),(-.155,yh+.20,z_*.8)]);add(P,np.tile([0,.2,s*1.],(5,1)),hx('a0a498'),[(0,1,2),(0,2,3),(0,3,4)] if s>0 else [(0,2,1),(0,3,2),(0,4,3)],'solido',P[:,:2],ROUGH)
        viga((0,yh+.06,.062),(0,yh+.34,.042),.03,.02,'c8a850',(0,0,1),can=ROUGH,seg=1);viga((-.07,yh+.22,.054),(.07,yh+.22,.054),.03,.02,'c8a850',can=ROUGH,seg=1);cipos((0,yh+.1,0),.18,4,.6)
    for _ in range(26):a=rng.random()*6.28;r=rng.uniform(.8,3.4);pedra(np.cos(a)*r,np.sin(a)*r*.6,rng.uniform(.12,.34),(1.2,.7,1),'8c8f86','5c6058',y=b0+.12)
    CLAR.append((45.3,-.12,36.4,.45,1.,.78,2.6))
# ---- ossada gigante na beira do lago ----
with em(38.6,-.22,33.3,.5):
    for i in range(7):
        z=-.9+.30*i;r=.62-.05*abs(i-3)
        for s in(-1,1):a=np.linspace(.15,2.5-.12*i,9);tubo(np.stack([s*np.sin(a)*r,.95-np.cos(a)*r*-1*-1*.95,0*a+z+a*.06],1),np.linspace(.050,.014,9),'d8d0b0',6,can=ROUGH,liso=True)
    tubo([(0,1.0+.10*np.sin(k*.5)-.08*max(0,k-7),-1.15+.27*k) for k in range(11)],[.055+.03*(k%2) for k in range(11)],'cfc6a4',8,can=ROUGH,liso=True)
    caveira((0,.12,2.15),4.6,.25)
# ---- mata do pântano ----
cont=0
for y in range(16,48):
    for x in range(20,GW):
        if M[y,x]==2 and dist_rio(V([float(x)]),V([float(y)]))[0]>1.15:
            viz=[(x+a,y+b) for a in(-1,0,1) for b in(-1,0,1) if 0<=x+a<GW and 0<=y+b<GH and M[y+b,x+a] in(4,6)];jx,jz=rng.normal(0,.12,2);e=rng.uniform(.78,1.02);x_,y_=x,y;cont+=1
            if y==47:e*=.66
            if viz:e*=.76;c_=np.mean(viz,0);q=V([x,y])-c_;q=q/max(np.linalg.norm(q),.1)*.26;x_,y_=x+q[0],y+q[1]
            r_=rng.random();p=1. if x>=30 and y>=24 else .7
            if x<29:(pinheiro if r_<.3 else arvore)(x_+jx,y_+jz,e,.75)
            elif y<24:(seca if r_<.6 else pinheiro)(x_+jx,y_+jz,e,.75)
            elif r_<.36:salgueiro(x_+jx,y_+jz,e,p)
            elif r_<.64:mangue(x_+jx,y_+jz,e,p)
            elif r_<.86:seca(x_+jx,y_+jz,e*1.05,p)
            else:pinheiro(x_+jx,y_+jz,e,p)
pts=[]
for _ in range(4000):
    x=rng.uniform(60.4,X1-.8) if rng.random()<.5 else rng.uniform(X0+.8,X1-.8);z=rng.uniform(Z0+1,Z1-1)
    if x<60.2 and z<47.9 or dist_rio(V([x]),V([z]))[0]<1.7 or any((x-a)**2+(z-b)**2<2.2 for a,b in pts):continue
    pts.append((x,z));r_=rng.random();(salgueiro if r_<.3 else mangue if r_<.5 else seca if r_<.7 else pinheiro)(x,z,rng.uniform(.85,1.1),.6)
    if len(pts)>=95:break
print('árvores',cont,len(pts))
G0=(M==0)|(M==1)
def solto(x,z):ix,iz=int(round(x)),int(round(z));return 0<=ix<GW and 0<=iz<GH and G0[iz,ix] and le(CAM,V([x]),V([z]))[0]<.10
for _ in range(430):
    x,z=rng.uniform(21,59),rng.uniform(17,46.6)
    if not solto(x,z) or dist_rio(V([x]),V([z]))[0]<1.35:continue
    r_=rng.random()
    if x<29:arbusto(x,z,rng.uniform(.5,1.),['ffffff'] if rng.random()<.4 else None)
    elif r_<.30:cogus(x,z,rng.uniform(.5,1.15),int(rng.integers(4)),2)
    elif r_<.55:pedra(x,z,rng.uniform(.13,.32),cor='7f8878',cor2='4a5248')
    elif r_<.80:
        VERDES_=VERDES;VERDES=VP;arbusto(x,z,rng.uniform(.5,1.05),['c8a0ff','9dffd8'] if rng.random()<.3 else None);VERDES=VERDES_
    else:  # samambaia
        y=al(x,z)
        for q in range(9):a=q/9*6.28+rng.random()*.4;d=V([np.cos(a),0,np.sin(a)]);p=V([x,y+.02,z]);t=V([-d[2],0,d[0]]);L=rng.uniform(.26,.42);P=V([p-t*.05,p+t*.05,p+d*L*.6+V([0,L*.75,0])+t*.10,p+d*L*.6+V([0,L*.75,0])-t*.10,p+d*L*1.15+V([0,L*.45,0])+t*.05,p+d*L*1.15+V([0,L*.45,0])-t*.05]);add(P,np.tile(nz(V([0,1,0])+d*.4),(6,1)),V([hx('2f5a34')]*2+[hx('5a8a44')]*2+[hx('86aa54')]*2),[(0,1,2),(0,2,3),(3,2,4),(3,4,5)],'folha2',V([[.04,.55],[.46,.55],[.46,.75],[.04,.75],[.40,.95],[.10,.95]]),0,V([0,0,.2,.2,.4,.4]),np.tile(p+d*L*.5+V([0,.25,0]),(6,1)))
# margens: juncos, vitórias-régias grandes, troncos caídos
for _ in range(900):
    x,z=rng.uniform(21,59),rng.uniform(17,46.5);d_=float(dist_rio(V([x]),V([z]))[0]);k_=rng.random()
    if x<30 and (abs(z-39)<1.1 or abs(z-27)<1.1) or abs(x-44)<.7 and z>39 or not(-.9<d_<1.15) or (abs(x-45.4)<3.6 and abs(z-35.2)<2.4):continue
    if d_>.75:
        if k_<.6:
            for _k in range(10):p=V([x+rng.normal(0,.12),-.22,z+rng.normal(0,.10)]);h=rng.uniform(.55,.95);a=rng.random()*3.14;s=V([np.cos(a),0,np.sin(a)])*.017;q=p+V([rng.normal(0,.12),h,rng.normal(0,.10)]);add(V([p-s,p+s,q]),np.tile(V([0,.7,.7]),(3,1)),V([hx('3a5a2c')]*2+[hx('8aa050')]),[(0,1,2)],'folha',None,0,V([0,0,h*2.]),np.tile(p+V([0,.4,0]),(3,1)))
            if k_<.3:q=V([x,.50,z]);tubo([q,q+V([.01,.07,0]),q+V([.012,.15,0])],[.018,.022,.014],'5a3a20',6,liso=True);tubo([V([x,-.2,z]),q],[.006,.006],'4a6a30',4,liso=True)
        elif k_<.75:pedra(x,z,rng.uniform(.10,.26),cor='7f8878',cor2='4a5248')
    elif k_<.42:
        r_=rng.uniform(.10,.27);a=np.linspace(.3,6.0,15)+rng.random()*6;P=np.vstack([[x,-.128,z],np.stack([x+np.cos(a)*r_,0*a-.122,z+np.sin(a)*r_],1)]);g=rng.uniform(.8,1.15);add(P,np.tile([0,1.,0],(16,1)),np.vstack([hx('86a850')*g,np.tile(hx('48703a')*g,(15,1))]),[(0,i+1,i) for i in range(1,15)],'folha',None,0,np.zeros(16),P+V([0,.08,0]))
        if k_<.12:flores((x,-.09,z),(.03,.03,.03),['f0b8e8','c8a0ff'],3,.10)
    elif k_<.46:g=rng.random()*3.1;c,s=np.cos(g),np.sin(g);L=rng.uniform(.5,1.);tubo([(x-c*L,-.18,z-s*L),(x,-.08,z),(x+c*L,-.05,z+s*L)],[.13,.12,.10],'54462f',8,tampa=True);rng.random()<.6 and cogu(x,z,.55,int(rng.integers(4)),y=.02,cl=False)
