# terras novas de Aldoria: ruínas, cristais do desfiladeiro, acampamento, fazenda, passadiços e cogumelos do bosque
_p=open('pantano_lugares.py').read();exec(_p[_p.index('def arco_('):_p.index('with em(45.4,0,35.4')]);exec(_p[_p.index("LUM=("):_p.index('def caveira(')])
_p=open('serra_lugares.py').read();exec(_p[_p.index('def cristais('):_p.index('def mina(')])
PR=('b0a78f','9c937c','c0b69c','8a8270')
def coluna(x,z,H=1.7):
    for r,y in((.40,.06),(.34,.16)):caixa((x,y,z),(r,.06,r),PR[rng.integers(3)],can=ROUGH,ch=.3)
    y=.22
    while y<H:h=.34;tubo([(x+rng.normal(0,.01),y,z),(x,y+h/2,z),(x,y+h-.02,z)],[.235,.225,.23],PR[rng.integers(4)],14,can=ROUGH,var=.06,tampa=True);y+=h
    if H>1.6:caixa((x,y+.05,z),(.31,.06,.31),PR[2],can=ROUGH,ch=.3)
    else:pedra(x+.04,z,.17,(1.1,.7,1.1),*PR[1::2],y=y-.03)
    hera((x-.2,.2,z+.235),(.4,0,0),(0,min(H,1.2)*.8,0),5,None)
    for k in range(3):a=rng.random()*6.28;pedra(x+.52*np.cos(a),z+.46*np.sin(a),rng.uniform(.08,.17),(1,.8,1),*PR[1::2])
def tombada(x,z,g):
    with em(x,0,z,g):
        for k in range(4):u=-.75+.42*k+rng.normal(0,.03);tubo([(u,.20,0),(u+.18,.20,0),(u+.36,.20,0)],[.22,.215,.22],PR[rng.integers(4)],12,can=ROUGH,tampa=True)
    arbusto(x+.4,z-.3,.5)
def muroq(x,z,g=0):
    with em(x,0,z,g):
        for k,(a,b,h) in enumerate(((-.85,-.30,.95),(-.30,.30,.62),(.30,.80,.34))):
            for s in(1,-1):pedras_parede((a if s>0 else b,0,s*.17),((b-a)*s,0,0),h,PR,.30,.17,.04)
            caixa(((a+b)/2,h+.02,0),((b-a)/2,.05,.20),PR[k%4],can=ROUGH,ch=.35,seg=1)
        hera((-.8,.1,.20),(.5,0,0),(0,.7,0),8,('ffffff',))
    for k in range(5):pedra(x+rng.uniform(-1,1),z+rng.uniform(.25,.5),rng.uniform(.07,.18),(1,.8,1),*PR[1::2])
for x,z,t in D['DEC']:
    if t not in('coluna','muroq','arcoq','cristal','tenda','tenda2','espantalho') or not aqui(x,z,2.5):continue
    sem(x,z,12)
    if t=='coluna':(tombada(x,z,rng.uniform(-.6,.6)) if (x*3+z)%4==0 else coluna(x,z,(1.0,1.75,1.4,1.9)[(x+z)%4]))
    elif t=='muroq':muroq(x,z,rng.uniform(-.2,.2))
    elif t=='arcoq':
        with em(x,0,z):arco_(-.62,0,0,.55,1.5,0);arco_(.62,0,0,.55,1.5,.45)
        for s in(-1,0,1):arbusto(x+s*.9,z-.3,.45,['ffffff'])
    elif t=='cristal':cristais(x,z,('ffb060','ff8a5a','ffd27a')[(x+z)%3],1.35,8)
    elif t in('tenda','tenda2'):
        with em(0,0,0):barraca(x,z,.35 if t=='tenda' else -.35,'b8623a' if t=='tenda' else '4a6a8a')
        caixote(x+(.75 if t=='tenda' else -.75),z+.2,.15,0,.3);barril(x+(.72 if t=='tenda' else -.72),z-.25,.8)
    elif t=='espantalho':
        viga((x,0,z),(x,1.35,z),.06,.06,CARV,(0,0,1));viga((x-.5,.98,z),(x+.5,.98,z),.05,.05,CARV);tubo([(x,.45,z+.02),(x,.75,z+.03),(x,1.02,z+.02)],[.21,.18,.13],'a8553a',12,can=ROUGH)
        for s in(-1,1):tubo([(x+s*.12,.98,z+.02),(x+s*.46,.95,z+.03)],[.085,.075],'a8553a',8,can=ROUGH);feno((x+s*.50,.90,z+.02),(.07,.08,.06),40)
        bola((x,1.20,z+.02),.13,'e0c890',2);tubo([(x,1.28,z+.02),(x,1.30,z+.02),(x,1.33,z+.02),(x,1.52,z)],[.24,.22,.12,.02],'8a6a3a',14);[bola((x+s*.05,1.21,z+.14),.018,'2a1a14',1) for s in(-1,1)]
# passadiços de tábuas largos
for a,b,z in D['MADEIRA']:
    PONTE+=[(a,b,z-.55),(a,b,z+.45)]
    if not aqui((a+b)/2,z,(b-a)/2+2):continue
    f=lambda t:.30*np.sin(np.pi*t);n=int((b-a)/.24);hw=1.04
    for i in range(n):sem(a+i*.24,z,13);t=(i+.5)/n;x=a+(b-a)*t;viga((x,f(t)-.02,z-hw),(x,f(t)-.02,z+hw),(b-a)/n-.018,.06,'9a6f42',ch=.3,var=.18,seg=3)
    m=max(4,int((b-a)/.95))
    for s in(-1,1):
        for i in range(m+1):
            t0,t1=i/m,min(1,(i+1)/m);p=lambda t,h:(a+(b-a)*t,f(t)+h,z+s*(hw-.03));viga(p(t0,-.50),p(t0,.50),.09,.09,CARV,(1,0,0),seg=1);bola(p(t0,.52),.055,CARV,1,WOOD)
            if i<m:viga(p(t0,-.09),p(t1,-.09),.10,.12,CARV,seg=1);viga(p(t0,.42),p(t1,.42),.05,.05,'8a5a34',seg=1)
        for i in(0,m):t=i/m;lanterna(a+(b-a)*t,.42+f(t),z+s*(hw+.02),.8)
# fogueira grande do acampamento, com bancos de tronco e panela
for x,y,z,e in D['FOGO']:
    if not aqui(x,z,3):continue
    sem(x,z,14)
    for k in range(12):q=k/12*6.283;pedra(x+np.cos(q)*.46,z+np.sin(q)*.42,.12,y=.03)
    for k in range(7):q=k*.898+.3;viga((x+np.cos(q)*.36,.03,z+np.sin(q)*.32),(x-np.cos(q)*.05,.34,z-np.sin(q)*.05),.085,.085,'4a3020',seg=1)
    bola((x,.03,z),(.28,.04,.26),'2a2220',1)
    for dx,dz,g in((-1.15,.55,1.0),(1.15,.55,-1.0),(0,-1.05,0.)):
        with em(x+dx,0,z+dz,g):tubo([(-.55,.15,0),(0,.16,.02),(.55,.15,0)],[.15,.155,.145],'6b4a30',10,tampa=True)
    lampiao(x-2.4,z-1.2,0,1.5,1)
    FOGOS.append((x,y,z,e))
# cogumelos que brilham no bosque fundo e pedras tombadas nas ruínas
for iz in range(max(1,int(Z0)),min(GH-1,int(Z1))):
    for ix in range(max(63,int(X0)),min(GW-1,int(X1))):
        if GC[iz,ix] not in '.,' or le(CAM,V([ix]),V([iz]))[0]>.25:continue
        sem(ix,iz,15);k=rng.random();bd=any(GC[iz+b,ix+a] in 'TM' for a in(-1,0,1) for b in(-1,0,1))
        if ix>87 and iz<26 and k<(.20 if bd else .03):cogus(ix+rng.uniform(-.3,.3),iz+rng.uniform(-.3,.3),rng.uniform(.7,1.15),int(rng.integers(3)),4)
        elif iz>50 and k<.055:pedra(ix+rng.uniform(-.3,.3),iz+rng.uniform(-.3,.3),rng.uniform(.12,.24),(1.3,.6,1),*PR[::2])
        elif ix>90 and 30<iz<50 and k<.16:pedra(ix+rng.uniform(-.4,.4),iz+rng.uniform(-.4,.4),rng.uniform(.10,.30),(1,.8,1),'b89468','7a5a3c',musgo=False)
