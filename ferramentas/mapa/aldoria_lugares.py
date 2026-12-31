# Aldoria: cidade murada no vale, rio com duas pontes de pedra, campo, floresta, lago e morro com caverna.
# Cada peça sorteia pelo próprio lugar: assim os quatro pedaços do mapa saem iguais onde se encostam.
[PT[k].clear() for k in('brilha','solido','folha','folha2','capim','luz')];CHAM.clear();LUZES.clear();PONTE.clear();CLAR=[];VELAS=[];FONTES=[];FOGOS=[];ANEL_=[(15,24,1.30,1.72,22),(10,26,.62,.94,14),(23,16,.62,1.0,16)]
def sem(x,z,k=0):
    global rng
    rng=np.random.default_rng([int(round(x*100))+20000,int(round(z*100))+20000,k])
aqui=lambda x,z,m=2.:X0-m<x<X1+m and Z0-m<z<Z1+m
# ---- trechos da vila antiga reaproveitados em qualquer lugar ----
def trecho(a,b,*tr):
    t=sl_[sl_.index(a):sl_.index(b)]
    for x,y in tr:assert x in t,x;t=t.replace(x,y)
    return compile(t,a,'exec')
T_LOJA=trecho('# ---- loja (12,37)','# ---- estábulo',('casa(12,37+FR','casa(LX,LZ+FR'),('em(12,0,37+FR)','em(LX,0,LZ+FR)'));T_EST=trecho('# ---- estábulo','# ---- quatro casas',('casa(16,37+FR','casa(LX,LZ+FR'),('em(16,0,37+FR)','em(LX,0,LZ+FR)'))
T_POCO=trecho('# ---- poço','# ---- bancas',('em(12,0,40)','em(LX,0,LZ)'));T_EST2=trecho('with em(4,0,40):','# ---- moinho',('em(4,0,40)','em(LX,0,LZ)'));T_MOI=trecho('# ---- moinho','# pás (nó',('em(20,0,42.0)','em(LX,0,LZ)'))
def banca(bx,bz,i):
    global LX,LZ
    ca,pr=(('c8323a',(('c8322a','d84a30'),('e8a02c','f0b840'),('6a9a3a','84b04a'))),('2f7f8c',(('c89a58','b8803c'),('e8d8b0','f0e4c4'),('8a4a9a','a05ab0'))),('5a8a3a',(('e8c04a','f0d878'),('c8703a','d88a50'),('b84a6a','d06a8a'))))[i]
    t=sl_[sl_.index("    with em(bx,0,40.10):"):sl_.index("# ---- estátua do herói")];exec('if 1:\n'+t.replace('em(bx,0,40.10)','em(bx,0,bz)').replace('bx<15.5','i<1').replace('bx>15.5','i>0'),globals()|dict(bx=bx,bz=bz,ca=ca,pr=pr,i=i))
def poe(cod,x,z):
    global LX,LZ
    LX,LZ=x,z;exec(cod,globals())
# ---- muralha ----
PM=('a39b8a','8f8775','b5ab96','7f7868')
def muro(x0,z0,x1,z1,H=1.55,g=.24):
    hor=z0==z1
    if hor:pedras_parede((x0,0,z0+g),(x1-x0,0,0),H,PM,.50,.26,.05);pedras_parede((x1,0,z0-g),(x0-x1,0,0),H,PM,1.2,.5,.03)
    else:pedras_parede((x0+g,0,z1),(0,0,z0-z1),H,PM,.50,.26,.05);pedras_parede((x0-g,0,z0),(0,0,z1-z0),H,PM,.50,.26,.05)
    L=(x1-x0) if hor else (z1-z0);n=max(1,round(L/.62))
    for i in range(n):
        t=(i+.5)/n*L;c=(x0+t,H+.05,z0) if hor else (x0,H+.05,z0+t);caixa(c,((L/n/2-.006),.05,g+.07) if hor else (g+.07,.05,(L/n/2-.006)),PM[rng.integers(3)],0 if hor else 2,can=ROUGH,ch=.25,seg=1)
        if i%2==0:
            for s in((1,-1) if hor else (1,-1)):
                q=(c[0],H+.24,z0+s*(g-.02)) if hor else (x0+s*(g-.02),H+.24,c[2]);caixa(q,(.20,.15,.09) if hor else (.09,.15,.20),PM[rng.integers(4)],1,can=ROUGH,ch=.25,seg=1)
def torre(x,z,r=.62,H=2.5,teto=True,cor='3f64a0'):
    with em(x,0,z):
        nl=int(H/.24)
        tubo([(0,-.1,0),(0,H*.5,0),(0,H,0)],[r*1.06,r*.99,r*.97],'6a6254',18,can=ROUGH)
        for i in range(nl):
            rr=r*(1.08-.09*min(1,i/5));n=max(8,int(6.283*rr/.40))
            for k in range(n):
                a=(k+.5*(i%2))/n*6.283;c,s=np.cos(a),np.sin(a)
                if s<-.55:continue
                o=V([c*rr,i*.24+.12,s*rr]);t=V([-s,0,c]);h_=np.pi*rr/n*.95;viga(o-t*h_,o+t*h_,.12,.228,PM[rng.integers(4)],can=ROUGH,ch=.35,seg=1)
        a=np.linspace(0,6.283,19);tubo(np.stack([np.cos(a)*r*1.10,0*a+H+.04,np.sin(a)*r*1.10],1),[.085]*19,PM[2],6,can=ROUGH)
        for k in range(9):a=k/9*6.283;c,s=np.cos(a),np.sin(a);o=V([c*r*1.10,H+.25,s*r*1.10]);t=V([-s,0,c]);viga(o-t*.13,o+t*.13,.13,.30,PM[k%4],can=ROUGH,ch=.25,seg=1)
        painel((-r*.8,H+.02,r*.8),(1.6*r,0,0),(0,0,-1.6*r),3,3,'6a6254')
        if teto:
            for q in range(4):aa=q*1.571+.785;viga((np.cos(aa)*r*.72,H,np.sin(aa)*r*.72),(np.cos(aa)*r*.72,H+.72,np.sin(aa)*r*.72),.09,.09,CARV,(0,0,1),seg=1)
            y0_=H+.66;nq=8
            for i in range(nq):
                n=18;y0,y1=y0_+1.15*i/nq,y0_+1.15*(i+1)/nq;q0,q1=(r+.26)*(1-i/nq)**.9,(r+.26)*(1-(i+1)/nq)**.9+.004
                for k in range(n):
                    a0,a1=(k+.5*(i%2))/n*6.283,(k+1+.5*(i%2))/n*6.283;am=(a0+a1)/2;f=lambda a,q,y:(np.cos(a)*q,y,np.sin(a)*q);P=V([f(a0,q0+.02,y0-.03),f(a1,q0+.02,y0-.03),f(a1,q1,y1),f(a0,q1,y1),f(a0,q0,y0-.06),f(a1,q0,y0-.06)]);nn=nz(V([np.cos(am),.75,np.sin(am)]));c0=hx(cor)*rng.uniform(.76,1.14);add(P,V([nn]*4+[[0,-1,0]]*2),V([c0]*4+[c0*.4]*2),[(0,2,1),(0,3,2),(4,1,5),(4,0,1)],'solido',P[:,:2],ROUGH)
            y=y0_+1.15;tubo([(0,y-.06,0),(0,y+.62,0)],[.024,.014],'8a6a3a',6,liso=True);P=[];t=np.linspace(0,1,7)
            for u in t:P+=[(.02+.52*u,y+.58-.05*u+.03*np.sin(u*6),.05*np.sin(u*7)),(.02+.52*u,y+.30+.09*u+.03*np.sin(u*6),.05*np.sin(u*7))]
            add(V(P),np.tile([0,.2,1.],(14,1)),hx('b8323a')*V([1.])[0]*np.ones((14,1)),[q for i in range(6) for q in((i*2,i*2+1,i*2+2),(i*2+1,i*2+3,i*2+2))],'folha',None,0,np.repeat(t,2)*.9,V(P)+V([0,.05,.05]))
def portao(x,z0,z1,fechado=False):  # passagem leste-oeste entre as torres
    torre(x,z0-.62,.60,2.45);torre(x,z1+.62,.60,2.45)
    for z,s in((z0,1),(z1,-1)):viga((x,0,z+s*.05),(x,1.86,z+s*.05),.34,.16,CARV,(1,0,0));viga((x,1.40,z+s*.08),(x,1.82,z+s*.48),.12,.12,CARV,(1,0,0),seg=1)
    viga((x,1.94,z0-.1),(x,1.94,z1+.1),.42,.20,CARV);pedras_parede((x+.21,2.04,z1+.05),(0,0,z0-z1-.1),.42,PM,.40,.20);pedras_parede((x-.21,2.04,z0-.05),(0,0,z1-z0+.1),.42,PM,.40,.20);n=5
    for i in range(n):zz=z0+(z1-z0)*(i+.5)/n;caixa((x,2.50,zz),(.28,.05,(z1-z0)/n/2-.01),PM[i%4],2,can=ROUGH,ch=.25,seg=1);i%2==0 and caixa((x,2.66,zz),(.24,.12,.15),PM[(i+1)%4],1,can=ROUGH,ch=.25,seg=1)
    # brasão e lanternas viradas para quem chega
    for s in(1,-1):
        with em(x+s*.25,2.24,(z0+z1)/2,s*np.pi/2):caixa((0,0,0),(.17,.17,.03),'b8323a',can=ROUGH,ch=.4);tubo([(-.09,-.02,.04),(-.09,.06,.04),(-.045,.01,.04),(0,.09,.04),(.045,.01,.04),(.09,.06,.04),(.09,-.02,.04)],[.014]*7,'f0c450',5,liso=True)
        for z in(z0+.02,z1-.02):lanterna(x+s*.30,1.55,z,1.)
    if fechado:
        for z,s in((z0+.10,1),(z1-.10,-1)):
            for k in range(6):viga((x,.02,z+s*(.09+.17*k)),(x,1.80,z+s*(.09+.17*k)),.10,.155,'7a5230',(1,0,0),seg=2,var=.14)
            for y in(.42,1.32):viga((x+.07,y,z),(x+.07,y,z+s*1.02),.03,.09,'332f30',can=ROUGH,seg=1)
    else:
        for z,s in((z0-.0,-1),(z1+.0,1)):  # folhas abertas, encostadas do lado de dentro
            for k in range(5):viga((x-.32-.16*k,.02,z+s*.02),(x-.32-.16*k,1.72,z+s*.02),.15,.07,'7a5230',(0,0,1),seg=2,var=.14)
            for y in(.42,1.28):viga((x-.24,y,z-s*.03),(x-1.04,y,z-s*.03),.08,.025,'332f30',(0,1,0),can=ROUGH,seg=1)
def ponte_pedra(x0,x1,z,hw=1.02):
    n=13;f=lambda t:.30*np.sin(np.pi*t)
    for i in range(n):
        t=(i+.5)/n;x=x0+(x1-x0)*t
        for j in range(5):zz=z-hw+(j+.5)*2*hw/5;caixa((x,f(t)-.045,zz),((x1-x0)/n/2-.006,.05,hw/5-.006),PM[rng.integers(3)],2,can=ROUGH,ch=.3,seg=1)
    for s in(-1,1):
        for i in range(n):
            t0,t1=i/n,(i+1)/n;t=(t0+t1)/2;x=x0+(x1-x0)*t;zz=z+s*(hw+.08);caixa((x,f(t)+.14,zz),((x1-x0)/n/2-.004,.17,.09),PM[rng.integers(4)],0,can=ROUGH,ch=.25,seg=1);viga((x0+(x1-x0)*t0,f(t0)+.34,zz),(x0+(x1-x0)*t1,f(t1)+.34,zz),.24,.08,'b5ab96',can=ROUGH,ch=.3,seg=1)
            c=.5-abs(t-.5);h=f(t)+.40-.46*np.sqrt(max(0,1-((t-.5)/.34)**2)) if abs(t-.5)<.34 else f(t)+.42;h>.03 and caixa((x,f(t)-.06-h/2,zz),((x1-x0)/n/2-.003,h/2,.07),PM[rng.integers(4)],1,can=ROUGH,ch=.15,seg=1)
        for x in(x0-.02,x1+.02):caixa((x,.28,z+s*(hw+.08)),(.15,.34,.15),PM[2],1,can=ROUGH,ch=.2);caixa((x,.65,z+s*(hw+.08)),(.19,.04,.19),'c0b69e',can=ROUGH,ch=.4,seg=1);bola((x,.76,z+s*(hw+.08)),.10,'b5ab96',2)
def chafariz(x,z):
    with em(x,0,z):
        for i,(r,q) in enumerate(((1.12,.13),(1.10,.13),(1.12,.11))):
            n=24
            for k in range(n):a=(k+.5*(i%2))/n*6.283;c,s=np.cos(a),np.sin(a);o=V([c*r,.07+i*.135,s*r]);t=V([-s,0,c]);h_=np.pi*r/n*.95;viga(o-t*h_,o+t*h_,.17 if i<2 else .24,q,('c0b69e','aea48c','cfc6b0')[rng.integers(3)],can=ROUGH,ch=.35,seg=1)
        a=np.linspace(0,6.283,29);add(V([(0,.27,0)]+[(np.cos(q)*1.04,.27,np.sin(q)*1.04) for q in a]),np.tile([0,1.,0],(30,1)),np.vstack([hx('a4d4e2'),np.tile(hx('4b94b2'),(29,1))]),[(0,k+1,k) for k in range(1,29)],'folha',None,0,np.zeros(30),V([(0,2.6,0)]*30))
        ts=[(.24,0),(.26,.10),(.17,.20),(.13,.45),(.15,.62),(.44,.74),(.52,.82),(.50,.86)];tubo([(0,h,0) for _,h in ts],[r for r,_ in ts],'c9bfa8',20,can=ROUGH);add(V([(0,.83,0)]+[(np.cos(q)*.47,.83,np.sin(q)*.47) for q in a]),np.tile([0,1.,0],(30,1)),np.vstack([hx('c4e6ee'),np.tile(hx('6ab4cc'),(29,1))]),[(0,k+1,k) for k in range(1,29)],'folha',None,0,np.zeros(30),V([(0,2.6,0)]*30))
        tubo([(0,.80,0),(0,.98,0),(0,1.08,0),(0,1.14,0)],[.10,.07,.12,.03],'c9bfa8',14,can=ROUGH)
        a=np.linspace(0,6.283,13);tubo(np.stack([np.cos(a)*.11,0*a+1.20,np.sin(a)*.11],1),[.022]*13,'e2b040',6,can=ROUGH,liso=True)
        for k in range(6):q=k*1.047;viga((np.cos(q)*.11,1.20,np.sin(q)*.11),(np.cos(q)*.13,1.34,np.sin(q)*.13),.035,.035,'e2b040',can=ROUGH,seg=1,h2=.008,w2=.008)
        for k in range(8):  # fios de água da taça
            q=k*.785+.39;c,s=np.cos(q),np.sin(q);tt=np.linspace(0,1,6);tubo([(c*(.50+.20*t),.84-.56*t*t,s*(.50+.20*t)) for t in tt],[.016,.016,.018,.020,.022,.028],'d8f4fa',5,k='solido',can=ROUGH,liso=True)
    FONTES.append((float(x),.86,float(z)))
# ---- casas ----
PAR=('ecd9ae','e6d8bc','efe0b8','e8d2a0','dcd2c0','e4c8a0');JAN=('3f7a8c','b0563a','5f8a46','3f7a8c','7a4a6a','4a6aa0')
for i,(x,z,w,t) in enumerate(D['CASAS']):
    if not aqui(x,z,3):continue
    sem(x,z);tp=(0,1,2,0,2,1,0,2,1)[(i*4+x)%9];px=.46*(1 if (i+z)%2 else -1);js=[(-px*1.15,.66)];pc=PAR[(i*5+z)%6];v=JAN[(i*7+x)%6];ch=((.82 if i%2 else -.82),-1.15)
    if tp==0:casa(x,z+FR,w,1.75,1.22,0,.90,t,pc,ven=v,portax=px,jan=dict(t=js,dorm=0.,cham=ch))
    elif tp==1:casa(x,z+FR,w,1.75,1.22,0,.94,t,pc,gab=True,ven=v,portax=px,jan=dict(t=js,cham=ch))
    else:casa(x,z+FR,w,1.75,1.12,.95,.92,t,pc,gab=(i%4==1),ven=v,portax=px,pedra1=(i%3==0),jan=dict(t=js,s=[(-.62,1.62),(0,1.62),(.62,1.62)],cham=ch))
    with em(x,0,z+FR):
        if tp==1:janela(0,1.62,.0,.26,.30,None,False)
        s=-1 if px>0 else 1;hera((s*w/2-(.0 if s<0 else .40),.1,0),(.40,0,0),(0,1.12 if tp else .88,0),9,(FLOR[(i+1)%7],FLOR[(i+2)%7]))
        (lambda x,z:barril(x,z),lambda x,z:caixote(x,z,.13,0,.3,('e2c040','c8822a')),lambda x,z:vaso(x,z,1.,0,FLOR[i%7]),lambda x,z:(barril(x,z,.9),vaso(x-.3*s,z,.6)))[i%4](-s*(w/2-.10),.22);vaso(px+(.42 if px<0 else -.42),.18,.75);lanterna(px+(.40 if px<0 else -.40),1.04,.14,.9)
    for s in(-1,1):arbusto(x+s*(w/2+.16),z-.35+rng.normal(0,.2),rng.uniform(.55,.85),[FLOR[rng.integers(7)] for _ in range(2)])
for x,z,t in D['LOC']:
    if not aqui(x,z,3):continue
    sem(x,z)
    if t=='cura':igreja(x,z+FR)
    elif t=='loja':poe(T_LOJA,x,z)
    elif t=='estabulo':poe(T_EST,x,z)
# ---- muralha em trechos (menos onde ficam os portões) ----
for z in range(3,46,3):
    if z in(12,15,33):continue
    for x in(28,):
        if aqui(x,z+1.5):sem(x,z);muro(x,z-.5 if z!=18 else z-1.4,x,z+2.5 if z!=9 else z+2.9)
for a,b in((11.4,12.7),(16.3,17.0),(32.4,32.7),(36.3,36.6)):
    if aqui(28,a):sem(28,a);muro(28,a,28,b)
for x in range(2,28,3):
    if aqui(x+1.5,2):sem(x,2);muro(x-.5,2,min(28,x+2.5),2)
for z in range(3,45,3):
    if z in(24,):continue
    if aqui(1,z+1.5):sem(1,z);muro(1,z-.5,1,z+2.5 if z!=21 else z+1.6)
if aqui(1,26.7):sem(1,26);muro(1,26.6,1,26.6+.0+.9)
for x,z in((1,2),(28,2),(28,45.4),(1,45.4)):
    if aqui(x,z):sem(x,z,3);torre(x,z,.72,2.7)
if aqui(28,14.5):sem(28,14,5);portao(28,13.55,15.95)
if aqui(28,34.5):sem(28,34,5);portao(28,33.55,35.95)
if aqui(1,24.5):sem(1,24,5);portao(1,23.55,25.95,True)
for y,k in((14,0),(34,1)):
    xs=[x for x in range(28,38) if GC[y,x]=='B'];a,b=min(xs)-.95,max(xs)+.95
    if aqui((a+b)/2,y,4):sem(a,y);ponte_pedra(a,b,y+.88)
    PONTE+=[(a,b,y+.33),(a,b,y+1.33)]
# ---- praça, jardim e miudezas ----
for x,z,t in D['DEC']:
    if not aqui(x,z,2.5):continue
    sem(x,z,1)
    if t=='chafariz':chafariz(x,z)
    elif t=='estatua':poe(T_EST2,x,z)
    elif t=='banca':banca(x,z+.10,(x+z)%3)
    elif t=='poco':poe(T_POCO,x,z)
    elif t=='banco':banco(x,z+.1)
    elif t=='moinho':poe(T_MOI,x,z);VELAS.append((x,2.22,z+.90))
    elif t=='cerca':(x-2)%2==0 and cerca((x-.45,z),(x+1.45,z))
    elif t=='caixas':caixote(x-.2,z,.18,0,.2,('c8822a','e2a030'));caixote(x+.24,z+.10,.14,0,-.3);caixote(x-.12,z,.13,.36,.6);barril(x+.30,z-.30,1.);barril(x-.34,z+.34,.9)
    elif t=='canteiro':
        for q in range(12):a=q*.5236;pedra(x+.42*np.cos(a),z+.36*np.sin(a),.09,y=.03)
        folhas((x,.10,z),(.36,.14,.30),VERDES[1],90,.12,.2);flores((x,.14,z),(.38,.16,.32),[FLOR[1],FLOR[3],FLOR[5]],40,.05)
    elif t=='arvorep':
        for q in range(11):a=q*.571;pedra(x+.40*np.cos(a),z+.36*np.sin(a),.10,y=.03)
        arvore(x,z,.80,1.,VERDES[(x+z)%4]);flores((x,.06,z),(.32,.06,.28),[FLOR[(x+z)%7]],12,.045)
    elif t=='pomar':
        arvore(x,z,.62,1.,VERDES[1]);y=1.15
        for _ in range(16):a=rng.random()*6.28;q=rng.uniform(.30,.52);bola((x+np.cos(a)*q,y+rng.uniform(-.25,.30),z+np.sin(a)*q*.9+.05),.045,'d8342a' if x%4 else 'e8a02c',1)
        [bola((x+rng.uniform(-.4,.4),.03,z+rng.uniform(.1,.45)),.04,'d8342a',1) for _ in range(3)]
    elif t=='tumba':
        H=.62;viga((x,0,z),(x,H,z),.38,.11,'a8a296',(0,0,1),can=ROUGH,ch=.5,seg=1);bola((x,H,z),(.19,.12,.055),'a8a296',2);caixa((x,.03,z+.28),(.24,.04,.26),'8f8878',can=ROUGH,ch=.4,seg=1);viga((x,.26,z+.062),(x,.52,z+.062),.035,.02,'7a7468',(0,0,1),seg=1);viga((x-.07,.43,z+.062),(x+.07,.43,z+.062),.035,.02,'7a7468',seg=1);flores((x+.1,.09,z+.34),(.10,.05,.08),[FLOR[3],FLOR[4]],9,.045)
    elif t=='lenha':
        for i in range(4):
            for k in range(5-i%2):u=x-.32+.16*k+.08*(i%2);viga((u,.09+.145*i,z-.22),(u,.09+.145*i,z+.22),.15,.145,('8a6238','a5743e','7a5230')[rng.integers(3)],(0,1,0),ch=.6,seg=1)
        for s in(-1,1):viga((x+s*.44,0,z),(x+s*.44,.72,z),.06,.06,CARV,(0,0,1),seg=1)
        viga((x+.62,.0,z+.2),(x+.62,.26,z+.2),.26,.26,'9a6a3a',(0,0,1),ch=.6,seg=1);viga((x+.58,.26,z+.2),(x+.40,.60,z+.24),.03,.03,'c09058',seg=1);viga((x+.55,.30,z+.2),(x+.72,.30,z+.2),.12,.03,'b8bcc4',can=ROUGH,seg=1)
    elif t=='varal':
        for s in(-1,1):viga((x+s*.92,0,z),(x+s*.92,1.18,z),.06,.06,CARV,(0,0,1));viga((x+s*.92-.12,1.08,z),(x+s*.92+.12,1.08,z),.04,.04,CARV,seg=1)
        tubo([(x+.92*u,1.10-.07*(1-u*u),z) for u in np.linspace(-1,1,9)],[.008]*9,'d8c08a',4,liso=True)
        for k,(u,w,h,c) in enumerate(((-.66,.30,.50,'f4ecd8'),(-.24,.34,.42,'b8424a'),(.20,.26,.55,'e8e0c8'),(.60,.32,.40,'4a78a8'))):
            m=5;g=np.linspace(0,1,m);P=V([(x+u-w/2+w*a,1.06-.07*(1-u*u)-h*b,z+.03*np.sin(a*7+k)*b+.01) for b in g for a in g]);I=[q for i in range(m-1) for j in range(m-1) for q in((i*m+j,i*m+m+j,i*m+j+1),(i*m+j+1,i*m+m+j,i*m+m+j+1))];co=hx(c)*(.92+.10*np.sin(P[:,0:1]*22));add(P,np.tile(nz(V([0,.25,1.])),(m*m,1)),np.clip(co,0,1),I,'folha',None,0,np.repeat(g,m)*.75,P+V([0,.1,.25]))
        feno((x+.5,.0,z+.36),(.16,.12,.14),90) if False else tubo([(x+.3,0,z+.34),(x+.3,.10,z+.34),(x+.3,.17,z+.34)],[.15,.19,.20],'a5743e',12,can=WOOD)
    elif t=='feno':feno((x,0,z),(.42,.50,.36),760);feno((x+.52,0,z+.16),(.20,.16,.18),180);viga((x+.34,0,z+.40),(x+.12,1.0,z+.12),.03,.03,'8a5a30',(0,0,1))
    elif t=='carroca':
        with em(x,0,z,.25):
            for s in(-1,1):roda(-.12,.24,.33*s,.24);viga((-.48,.34,.25*s),(.95,.20,.16*s),.05,.05,CARV)
            for k in range(6):viga((-.46+.15*k,.36,-.26),(-.46+.15*k,.36,.26),.14,.03,'9a6a3a',seg=1)
            for s in(-1,1):
                for k in(0,1):viga((-.52,.44+.11*k,.26*s),(.34,.44+.11*k,.26*s),.025,.09,'8a5a34',seg=2)
            for _ in range(20):bola((rng.uniform(-.42,.26),.44+rng.random()*.10,rng.uniform(-.18,.18)),rng.uniform(.06,.085),('e2902a','c8d060','d8742a')[rng.integers(3)],1)
    elif t=='lancas':
        for k in range(6):
            a=k*1.05+rng.random();u,v=x+.40*np.cos(a),z+.32*np.sin(a);b=rng.normal(0,.20,2);h=rng.uniform(1.0,1.5) if k%3 else rng.uniform(.4,.6);t0,t1=V([u,-.05,v]),V([u+b[0]*h,h,v+b[1]*h*.6]);viga(t0,t1,.040,.040,'7a5a3a',(0,0,1));k%3 and viga(t1,t1+nz(t1-t0)*.20,.075,.02,'c0c6d0',(0,0,1),can=ROUGH,seg=1,w2=.01)
        co=('a83238','3a5a98')[(x+z)%2];q=V([x-.1,.0,z]);viga(q,q+V([.10,1.75,0]),.05,.05,CARV,(0,0,1));m=6;g=np.linspace(0,1,m);P=V([(q[0]+.10+.55*a*(1-.25*b*(j%2)),1.68-.62*b-.05*a,z+.05*np.sin(a*6+b*3)*a+.02) for i,b in enumerate(g) for j,a in enumerate(g)]);I=[p for i in range(m-1) for j in range(m-1) for p in((i*m+j,i*m+m+j,i*m+j+1),(i*m+j+1,i*m+m+j,i*m+m+j+1)) if not(i>2 and (i*3+j*5)%4==0)];add(P,np.tile(nz(V([0,.3,1.])),(m*m,1)),np.tile(hx(co),(m*m,1))*(.85+.2*np.tile(g,m))[:,None],I,'folha',None,0,np.tile(g,m)*.9,P+V([0,.1,.2]))
        with em(x+.34,.16,z+.36,.5):tubo([(0,-.02,-.03),(0,.0,.02),(0,.02,.06)],[.24,.21,.05],'8a6a3a',14);bola((0,.03,.06),.06,'c8ccd4',1)
        pedra(x-.3,z+.3,.14);arbusto(x+.1,z-.25,.45,['ffffff'])
    elif t=='rocha':
        pedra(x,z,.52,(1.15,1.15,1.0));pedra(x+.42,z+.22,.26);pedra(x-.40,z+.26,.20);arbusto(x-.45,z-.2,.5,['ffffff'])
    elif t=='tronco':
        y=.17;tubo([(x-.86,y,z+.16),(x-.3,y+.02,z+.04),(x+.3,y+.01,z-.05),(x+.88,y,z-.16)],[.20,.185,.175,.165],'6b4a30',10,tampa=True);tubo([(x+.1,y,z),(x+.24,y+.34,z+.02),(x+.42,y+.46,z)],[.06,.045,.02],'5f4229',6)
        a=np.linspace(0,6.283,13)
        for q in(.05,.10,.14):tubo(np.stack([0*a+x-.868,y+np.sin(a)*q,z+.16+np.cos(a)*q],1),[.010]*13,'c89a60',4,liso=True)
        folhas((x-.1,y+.17,z),(.55,.05,.14),('6f9a40','a0c050'),60,.09,.1);[bola((x+.3+.09*q,y+.18,z-.05),(.05,.03,.05),'d86a4a',1) for q in range(3)]
    elif t=='menir':
        H=1.45 if x==50 else 1.15;C_=[(x+.012*q,H*q/6-.08,z) for q in range(7)];rs=[.30*(1-.28*(q/6)**2)*(1 if q<6 else .55) for q in range(7)];tubo(C_,rs,'9a9486',9,can=ROUGH,var=.05);pedra(x+.07,z,.19,(1.1,.5,1.1),y=H-.12);[pedra(x+.36*np.cos(a),z+.32*np.sin(a),rng.uniform(.08,.14)) for a in(1.,2.9,5.)];y=H*.52;[viga((x-.02,y+a,z+.268),(x+.08,y+b,z+.268),.022,.02,'9fe8ff',(0,0,1),seg=1,k='luz') for a,b in((.12,.03),(.03,.12),(-.08,-.08))]
# três pedras do céu no jardim: monólito gravado, base redonda e o símbolo aceso de cada céu
for x,z,t in D['DEC']:
    if t not in('p0','p1','p2') or not aqui(x,z):continue
    sem(x,z,7);k=int(t[1]);co=('ffb27a','b4e0ff','b4ffc8')[k];H=1.70
    a=np.linspace(0,6.283,19)
    for r,y,w in((.50,.03,.09),(.40,.09,.08)):tubo(np.stack([x+np.cos(a)*r,0*a+y,z+np.sin(a)*r*.92],1),[w]*19,'8a8478',6,can=ROUGH)
    n=9;C_=[(x+.02*np.sin(q*.9),H*q/(n-1)-.05,z) for q in range(n)];rs=[.33*(1-.30*(q/(n-1))**2)*(1 if q<n-1 else .45) for q in range(n)];tubo(C_,rs,'a29c8e',11,can=ROUGH,var=.05);pedra(x+.02,z,.17,(1.1,.6,1.1),y=H-.10)
    for q in(.6,2.2,3.6,5.2):pedra(x+.55*np.cos(q),z+.50*np.sin(q),rng.uniform(.06,.11))
    arbusto(x-.42,z-.30,.42,[('ffb08a','bcd8ff','b8ffc8')[k]])
    fz=z+.33;L=lambda p,q,w=.050:[viga((x+p[0]*1.35,.86+p[1]*1.45,fz-.012),(x+q[0]*1.35,.86+q[1]*1.45,fz-.012),w*1.9,.03,'4a463e',(0,0,1),seg=1),viga((x+p[0]*1.35,.86+p[1]*1.45,fz+.012),(x+q[0]*1.35,.86+q[1]*1.45,fz+.012),w,.03,co,(0,0,1),seg=1,k='luz')]
    if k==0:L((0,-.26),(0,.30));L((-.12,-.10),(.12,-.10));L((-.05,.20),(0,.32));L((.05,.20),(0,.32));L((-.04,-.27),(.04,-.27),.08)
    elif k==1:
        g=np.linspace(.9,5.4,9);P_=[(.15*np.cos(q),.05+.19*np.sin(q)) for q in g];[L(p,q) for p,q in zip(P_,P_[1:])];g2=[(.05+.05*np.cos(q),.06+.05*np.sin(q)) for q in np.linspace(0,6.283,6)];[L(p,q,.038) for p,q in zip(g2,g2[1:])];L((-.08,-.26),(.08,-.26))
    else:
        for s in(-1,1):P_=[(s*.075+.105*np.cos(q),.05+s*.06+.12*np.sin(q)) for q in np.linspace(0,6.283,10)];[L(p,q) for p,q in zip(P_,P_[1:])]
        L((-.08,-.26),(.08,-.26))
    LUZES.append((x,.95,z+.4))
# lavoura: fileiras em cada quadra da horta, com cultivo trocado
for x,z,t in D['DEC']:
    if t!='horta' or not aqui(x,z):continue
    sem(x,z,2);tipo=(x+z*2)%3
    for l in(-1,1):
        zz=z+l*.24;P=[]
        for q in np.linspace(-.48,.48,7):
            for a in np.linspace(0,np.pi,6):P.append((x+q,.085*np.sin(a)-.01+.012*rng.random(),zz+np.cos(a)*.17))
        P=V(P);I=[q for i in range(6) for j in range(5) for q in((i*6+j,i*6+j+1,i*6+j+6),(i*6+j+1,i*6+j+7,i*6+j+6))];n=nz(np.stack([0*P[:,0],P[:,1]+.02,(P[:,2]-zz)*.4],1));add(P,n,hx('6b4629')*(.7+.6*fb(P,14.,1.,3))[:,None],I,'solido',P[:,[0,2]],ROUGH)
        for k in range(4):
            u=x-.36+.24*k
            if tipo==0:bola((u,.125,zz),.058,'b4d480',1);folhas((u,.10,zz),(.09,.05,.09),('6a9a4a','a8cc70'),16,.08,.1)
            elif tipo==1:folhas((u,.17,zz),(.08,.08,.08),('4a8030','86b048'),24,.08,.15);[bola((u+rng.normal(0,.05),.15+rng.random()*.06,zz+.06),.022,'d8382a',1) for _ in range(3)]
            else:
                for _ in range(14):p=V([u+rng.normal(0,.07),.05,zz+rng.normal(0,.08)]);h=rng.uniform(.30,.44);q=p+V([rng.normal(0,.03),h,rng.normal(0,.03)]);a=rng.random()*3.14;s=V([np.cos(a),0,np.sin(a)]);P=V([p-s*.006,p+s*.006,q,q-s*.017+V([0,-.01,0]),q+s*.017+V([0,-.01,0]),q+V([.01,.10,0]),q+V([0,-.05,0])]);add(P,np.tile(V([0,.8,.6]),(7,1)),V([hx('9a8a3a')]*2+[hx('d8b850')]+[hx('f0cc60')]*3+[hx('d8a840')]),[(0,1,2),(3,4,5),(3,6,4)],'folha',None,0,V([0,0,.8,.9,.9,1.1,.8]),np.tile(p+V([0,.32,0]),(7,1)))
# postes de luz nas esquinas e tochas nos portões
for x,z,l in((13.4,7.55,1),(16.6,10.3,-1),(4.45,13.6,1),(6.62,16.4,-1),(13.4,13.55,1),(24.5,13.6,1),(8.55,20.6,1),(20.5,20.6,-1),(8.55,27.6,1),(20.5,27.6,-1),(13.4,33.55,1),(16.6,36.3,-1),(24.5,33.6,1),(4.4,36.3,1),(13.4,39.6,1),(24.4,42.3,1),(16.6,30.2,-1),(13.4,4.6,1)):
    if aqui(x,z) and GC[int(round(z)),int(round(x))]!='#':sem(x,z,4);lampiao(x,z,0,1.5,l)
for x,z in((29.2,13.35),(29.2,16.15),(29.2,33.35),(29.2,36.15),(37.2,13.4),(37.2,33.4),(51.5,9.9),(54.6,9.9)):
    FOGOS.append((x,1.10,z,1))
    if aqui(x,z):sem(x,z,4);y=al(x,z);viga((x,y,z),(x,.95,z),.065,.065,CARV,(0,0,1));tubo([(x,.90,z),(x,1.06,z)],[.05,.095],'3a3638',9,can=ROUGH,liso=True);[pedra(x+.10*np.cos(a),z+.10*np.sin(a),.07,y=.02) for a in(0,2.1,4.2)]
if aqui(36.6,13.2):sem(36,13);placas(36.7,13.0,((1,'9a7040'),(-1,'8a6238'),(1,'a5743e')))
if aqui(36.6,33.2):sem(36,33);placas(36.6,33.0,((1,'9a7040'),(1,'8a6238')))
# acampamento abandonado no campo e feno
# ---- boca da caverna ----
CX_,CZ_=53,8.62
if aqui(CX_,CZ_,3):
    sem(53,8,7);n=12;t=np.linspace(0,np.pi,n);P=V([(CX_,.0,CZ_-.1)]+[(CX_-np.cos(a)*.82,np.sin(a)*1.5,CZ_-.1) for a in t]);add(P,np.tile([0,0,1.],(n+1,1)),np.vstack([hx('1a1418')]+[hx('0a0709')]*n),[(0,k+1,k) for k in range(1,n)],'brilha')
    for k in range(9):a=np.pi*k/8;pedra(CX_-np.cos(a)*1.02,CZ_+.12,rng.uniform(.34,.46),(1,1,.9),y=np.sin(a)*1.52-.12,musgo=k%2==0)
    for x,z,q in((51.4,8.7,.62),(54.7,8.75,.60),(50.6,8.9,.45),(55.5,9.0,.5),(52.2,7.9,.7),(53.9,7.8,.72),(53.,7.5,.66)):pedra(x,z,q,(1,1.25,1),y=None if z>8.5 else 1.35)
    for x,z,c in((51.75,9.35,'7ac8ff'),(54.25,9.38,'9fe8ff'),(54.5,9.6,'7ac8ff')):
        for _ in range(4):a=rng.random()*6.28;h=rng.uniform(.22,.42);tubo([(x,.0,z),(x+np.cos(a)*.08,h*.7,z+np.sin(a)*.06),(x+np.cos(a)*.12,h,z+np.sin(a)*.09)],[.045,.040,.004],c,5,k='brilha',liso=True)
        CLAR.append((x,.2,z,*hx(c),1.1))
    for k in range(3):viga((CX_-.55,.03,9.0+.26*k),(CX_+.55,.03,9.0+.26*k),.10,.05,'6b4a30',seg=1)
    for s in(-1,1):viga((CX_+s*.30,.075,8.7),(CX_+s*.30,.075,9.75),.035,.045,'6a6a72',can=ROUGH,seg=2)
# pedras no pé e no corpo do morro
for y in range(GH):
    for x in range(33,GW):
        if GC[y,x]=='M' and aqui(x,y):
            sem(x,y,8);fr_=any(0<=y-v<GH and 0<=x+u<GW and GC[y-v,x+u] in '.,=B' for v in(1,2,3,4) for u in(-1,0,1));de=x>88 and y>28;pc_=('b89468','7a5a3c') if de else ('a39c8a','6e685c');b=any(0<=y+v<GH and 0<=x+u<GW and GC[y+v,x+u] not in 'MO' for u,v in((0,1),(1,0),(-1,0)))
            if b and(abs(x-53)>1.4 or y>12):pedra(x+rng.normal(0,.12),y+rng.normal(0,.12),rng.uniform(.38,.62)*(.8 if fr_ and x>60 else 1),(1,1.1 if not fr_ or x<60 else .8,1),*pc_,musgo=not de)
            elif rng.random()<(.07 if de else .30) and not(fr_ and x>60):pinheiro(x,y,rng.uniform(.5,.8),.7)
            elif rng.random()<(.60 if de else .35):pedra(x+rng.normal(0,.2),y+rng.normal(0,.2),rng.uniform(.25,.7 if de and not fr_ else .5),(1,1,1),*pc_,musgo=not de)
# ---- cais, barco e juncos ----
if aqui(30,43.5):
    sem(30,43)
    for k in range(12):viga((29.0+.155*k,.03,43.18),(29.0+.155*k,.03,43.92),.140,.045,'9a6f42',ch=.3,var=.18,seg=2)
    for x_ in(29.1,29.9,30.8):
        for s in(-1,1):tubo([(x_,-.42,43.55+s*.35),(x_,.18,43.55+s*.35)],[.042,.038],CARV,7,tampa=True)
    barco(31.3,44.35,1.2)
if aqui(50,36.5):sem(50,36);barco(50.2,36.2,.5);
agd=lambda x,z:float(dist_rio(V([x]),V([z]))[0])
for iz in range(max(0,int(Z0)-1),min(GH+6,int(Z1)+1)):
    for ix in range(max(3,int(X0)-1),min(GW,int(X1)+1)):
        if iz<GH and not any(0<=iz+b<GH and 0<=ix+a<GW and GC[iz+b,ix+a] in '~' for a in(-1,0,1) for b in(-1,0,1)):continue
        for q in range(5):
            sem(ix,iz,20+q);x,z=ix+rng.uniform(-.5,.5),iz+rng.uniform(-.5,.5);d_=agd(x,z);k_=rng.random()
            if any(abs(x-31.5)<3.2 and abs(z-p)<1.5 for p in(14.88,34.88)) or any(a_-1<x<b_+1 and abs(z-c_)<1.5 for a_,b_,c_ in D['MADEIRA']) or not .50<d_<1.6 or(abs(z-43.5)<.7 and x<31.2):continue
            if d_>1.22:
                if k_<.35:pedra(x,z,rng.uniform(.10,.26))
            elif d_>.92 and k_<.60:
                for _k in range(9):p=V([x+rng.normal(0,.10),-.20,z+rng.normal(0,.08)]);h=rng.uniform(.45,.80);a=rng.random()*3.14;s=V([np.cos(a),0,np.sin(a)])*.016;w_=p+V([rng.normal(0,.10),h,rng.normal(0,.08)]);add(V([p-s,p+s,w_]),np.tile(V([0,.7,.7]),(3,1)),V([hx('4a6a30')]*2+[hx('9ab854')]),[(0,1,2)],'folha',None,0,V([0,0,h*2.2]),np.tile(p+V([0,.4,0]),(3,1)))
                if k_<.3:w_=V([x,.42,z]);tubo([w_,w_+V([.01,.07,0]),w_+V([.012,.14,0])],[.017,.02,.014],'6a4020',6,liso=True);tubo([V([x,-.2,z]),w_],[.006,.006],'5a7a34',4,liso=True)
            elif d_<.9 and k_<.5:
                r_=rng.uniform(.08,.14);a=np.linspace(.35,6.0,13)+rng.random()*6;P=np.vstack([[x,-.128,z],np.stack([x+np.cos(a)*r_,0*a-.126,z+np.sin(a)*r_],1)]);add(P,np.tile([0,1.,0],(14,1)),np.vstack([hx('7aa04a'),np.tile(hx('4f8038'),(13,1))]),[(0,i+1,i) for i in range(1,13)],'folha',None,0,np.zeros(14),P+V([0,.08,0]))
                if k_<.2:flores((x,-.10,z),(.03,.03,.03),['f8c0d8'],2,.075)
# lago: vitórias-régias no miolo
for iz in range(33,49):
    for ix in range(48,90):
        if GC[iz,ix]=='~' and aqui(ix,iz):
            for q in range(2):
                sem(ix,iz,30+q)
                if rng.random()<.35:x,z=ix+rng.uniform(-.5,.5),iz+rng.uniform(-.5,.5);r_=rng.uniform(.10,.20);a=np.linspace(.35,6.0,13)+rng.random()*6;P=np.vstack([[x,-.128,z],np.stack([x+np.cos(a)*r_,0*a-.126,z+np.sin(a)*r_],1)]);add(P,np.tile([0,1.,0],(14,1)),np.vstack([hx('7aa04a'),np.tile(hx('4f8038'),(13,1))]),[(0,i+1,i) for i in range(1,13)],'folha',None,0,np.zeros(14),P+V([0,.08,0]));rng.random()<.5 and flores((x,-.10,z),(.03,.03,.03),['f8c0d8' if q else 'fff6e0'],2,.085)
# ---- mata: árvores altas atrás dos espaços de luta; do lado da câmera, só moita, tronco e pedra ----
livre_=lambda x,y:0<=x<GW and 0<=y<GH and GC[y,x] in '.,=pB'
cont=0
for y in range(GH):
    for x in range(GW):
        if GC[y,x]!='T' or not aqui(x,y):continue
        sem(x,y,9);jx,jz=rng.normal(0,.14,2);perto_=min([9]+[max(abs(a),abs(b)) for a in range(-3,4) for b in range(-3,4) if livre_(x+a,y+b)])
        frente=any(livre_(x+a,y-b) for b in(1,2,3) for a in(-1,0,1));lado=any(livre_(x+a,y) for a in(-1,1));e=rng.uniform(.78,1.02);p=.9 if perto_<=2 else .55;cid=x<29 and y<48;bq=x>87 and y<26;ms=33<x<63 and y>47;ru=x>62 and y>50
        if x<34 and not cid:e*=.72
        if cid and(y>=46 or y<2 or x==0):
            if y>=46:arbusto(x+jx,y+jz,rng.uniform(.8,1.2),[FLOR[rng.integers(7)]] if rng.random()<.4 else None);continue
            e*=.85
        if frente:
            k=rng.random()
            if k<.62:arbusto(x+jx,y+jz,rng.uniform(.8,1.25),[FLOR[rng.integers(7)]] if rng.random()<.35 else None);arbusto(x+jx+.4,y+jz+.25,rng.uniform(.5,.8))
            elif k<.80:pedra(x+jx,y+jz,rng.uniform(.30,.48));arbusto(x+.35,y+.3,.6)
            else:arvore(x+jx,y+jz,.50,1.)
            if not any(livre_(x+a,y-1) for a in(-1,0,1)):rng.random()<.45 and pinheiro(x-jx*2,y+.2,.55,.8)
            continue
        cont+=1;r_=rng.random();norte=y<16
        if bq:   # bosque fundo: troncos grossos, copas escuras, pinheiros e cogumelos que brilham
            if perto_<=3 and (x*7+y*13)%17==0:arvore(x,y,1.6,1.2,('1f5038','3a8058'),'4a3626');continue
            if perto_>3 and (x+y)%2:continue
            if r_<.42:pinheiro(x+jx,y+jz,e*1.2,p)
            else:arvore(x+jx,y+jz,e*1.12,p,('245a40','4a8a5a') if r_<.8 else ('2f6a5a','68a890'),'4a3626')
            continue
        if ms:   # mata do sul: folhas douradas e vermelhas
            if perto_>3 and (x+y)%2:rng.random()<.5 and arbusto(x+jx,y+jz,1.1);continue
            c_=int(rng.integers(5));arvore(x+jx,y+jz,e*(1.35 if (x*7+y*13)%31==0 else 1.),p,(('c88a2a','f0c050'),('b8642a','e8a048'),('8fae3a','d2d868'),('a84a2a','dc8040'),('d0a030','f4d870'))[c_],'d8d4c8' if c_ in(0,2) else '6b4a30');continue
        if ru and r_>.45:arvore(x+jx,y+jz,e,p,('6a8a3a','b0b858') if r_<.8 else ('8a9a4a','c8c070'));continue
        if perto_<=3 and (x*7+y*13)%29==0:arvore(x,y,1.5,1.2,VERDES[2]);continue
        if perto_>3 and (x+y)%2:rng.random()<.5 and arbusto(x+jx,y+jz,1.1);continue   # miolo da mata, nunca visto de perto
        if r_<(.60 if norte else .26):pinheiro(x+jx,y+jz,e*1.05,p)
        elif r_>.90:arvore(x+jx,y+jz,e*.95,p,('8fae3a','d2d868'),'d8d4c8')
        else:arvore(x+jx,y+jz,e,p)
nf=0
for iz in range(int(Z0),int(Z1)+1):  # morros fora da grade
    for ix in range(int(X0),int(X1)+1):
        if -1<=ix<=GW-1 and -1<=iz<=GH-1 or not aqui(ix,iz,-.8):continue
        sem(ix,iz,10);x,z=ix+rng.uniform(-.35,.35),iz+rng.uniform(-.35,.35)
        if agd(x,z)<1.7 or rng.random()>(.42 if min(abs(ix-(GW-1)/2)-GW/2,abs(iz-(GH-1)/2)-GH/2,key=lambda v:-v)<5 else .22):continue
        nf+=1;(pinheiro if rng.random()<.35 else arvore)(x,z,rng.uniform(.8,1.1),.5)
print('árvores',cont,nf,flush=True)
# ---- moitas, flores e pedrinhas em grama livre, sem atrapalhar os caminhos ----
for y in range(GH):
    for x in range(GW):
        if GC[y,x] not in '.,' or not aqui(x,y):continue
        sem(x,y,11);dentro_=2<=x<=27 and y<48
        if le(CAM,V([x]),V([y]))[0]>.05 or agd(x,y)<1.5:continue
        borda_=any(0<=y+b<GH and 0<=x+a<GW and GC[y+b,x+a] in 'TW#M' for a in(-1,0,1) for b in(-1,0,1));k=rng.random()
        if dentro_ and borda_ and k<.30:arbusto(x+rng.uniform(-.3,.3),y+rng.uniform(-.3,.3),rng.uniform(.45,.75),[FLOR[rng.integers(7)]] if rng.random()<.6 else None)
        elif not dentro_ and borda_ and k<.34:arbusto(x+rng.uniform(-.4,.4),y+rng.uniform(-.4,.4),rng.uniform(.40,.70),[FLOR[rng.integers(7)]] if rng.random()<.5 else None)
        elif k>.955:pedra(x+rng.uniform(-.4,.4),y+rng.uniform(-.4,.4),rng.uniform(.09,.18))
exec(open('aldoria_novo.py').read())
rng=np.random.default_rng(3)
