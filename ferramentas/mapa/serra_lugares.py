# Serra de Ferro: montanhas, neve, forte de Sir Baldo, mina e forja. Usa as peças de vila_lugares.py e pantano_lugares.py
sp_=open('pantano_lugares.py').read();exec(sp_[:sp_.index('# ---- distribuição')]);exec(sp_[sp_.index('def arco_('):sp_.index('with em(45.4')]);CLAR=[];VELAS=[]
def neve(x,z,e):return ss(.35,.75,ss(15.5,4.5,z+7*(n2(x,z,.28,55.)-.5))+e+.35*ss(-1,-5,x))*1.
nv=lambda x,z:float(neve(V([x]),V([z]),V([0.]))[0])
MUSGO='8a8a62';PC1=('9a968c','86827a','aca89c','78746c');AZ='3f5a86'
def torre(x,z,r,H,teto=None,y0=0.,janelas=((0,1.4),)):
    with em(x,y0,z):
        nl=int(H/.17);r1=r*.93
        for i in range(nl):
            y=i*.17;q=r+(r1-r)*y/H;n=max(8,int(6.283*q/.27))
            for k in range(n):
                a=(k+.5*(i%2))/n*6.283
                if np.sin(a)<-.45 and abs(r)<2:continue
                c,s=np.cos(a),np.sin(a);o=V([c*q,y+.085,s*q]);t=V([-s,0,c]);h=np.pi*q/n*.96;viga(o-t*h,o+t*h,.11,.160,PC1[rng.integers(4)],can=ROUGH,ch=.38,seg=1)
        tubo([(0,0,0),(0,H,0)],[r-.03,r1-.03],'6a665e',14,can=ROUGH)
        for k in range(12):a=k/12*6.283;c,s=np.cos(a),np.sin(a);viga((c*(r1+.05),H-.14,s*(r1+.05)),(c*(r1+.10),H+.02,s*(r1+.10)),.10,.10,PC1[1],(c,0,s),can=ROUGH,seg=1)
        a=np.linspace(0,6.283,19);tubo(np.stack([np.cos(a)*(r1+.10),0*a+H+.06,np.sin(a)*(r1+.10)],1),[.085]*19,PC1[2],6,can=ROUGH)
        n=11
        for k in range(n):a=k/n*6.283;c,s=np.cos(a),np.sin(a);o=V([c*(r1+.09),H+.24,s*(r1+.09)]);t=V([-s,0,c]);viga(o-t*(r1*.19),o+t*(r1*.19),.13,.24,PC1[rng.integers(4)],can=ROUGH,ch=.25,seg=1)
        for g,y in janelas:
            with em(np.sin(g)*(r+(r1-r)*y/H+.03),y,np.cos(g)*(r+(r1-r)*y/H+.03),g):painel((-.055,-.17,.035),(.11,0,0),(0,.34,0),1,2,'ffd98a',k='luz');[caixa((s*.09,0,.02),(.03,.19,.05),PC1[2],1,can=ROUGH,seg=1) for s in(-1,1)];caixa((0,.21,.02),(.12,.035,.05),PC1[2],can=ROUGH,seg=1)
        if teto:
            top=H+.10;hh=r*2.1;tubo([(0,top,0),(0,top+.12,0)],[r1-.06,r1-.06],'6b4527',14)
            for i in range(8):
                y0_,y1_=top+.08+hh*i/8,top+.08+hh*(i+1)/8;q0,q1=(r1-.02)*(1-i/8)**.9,(r1-.02)*(1-(i+1)/8)**.9+.004;n=15
                for k in range(n):a0,a1=(k+.5*(i%2))/n*6.283,(k+1+.5*(i%2))/n*6.283;am=(a0+a1)/2;f=lambda a,q,y:(np.cos(a)*q,y,np.sin(a)*q);P=V([f(a0,q0+.03,y0_-.03),f(a1,q0+.03,y0_-.03),f(a1,q1,y1_),f(a0,q1,y1_),f(a0,q0,y0_-.055),f(a1,q0,y0_-.055)]);nn=nz(V([np.cos(am),.5,np.sin(am)]));c0=hx(teto)*rng.uniform(.76,1.16);add(P,V([nn]*4+[[0,-1,0]]*2),V([c0]*4+[c0*.4]*2),[(0,2,1),(0,3,2),(4,1,5),(4,0,1)],'solido',P[:,:2]+k,ROUGH)
            tubo([(0,top+hh,0),(0,top+hh+.45,0)],[.022,.014],'e2b040',5,can=ROUGH,liso=True)
def bandeira(x,y,z,L=.42,cor=AZ,alt_=.26):  # flâmula no vento
    n=7;t=np.linspace(0,1,n);P=[];W=[]
    for q in t:
        for s in(0,1):P.append((x+L*q,y-alt_*s*(1-.0*q)-alt_*.5*(s-.5)*-1*q*.0+(alt_*.5-alt_*s)*-.9*q*-1*0,z+.04*np.sin(q*6)));W.append(q*1.2)
    P=V(P);P[:,1]=[y-alt_*(.5+(s-.5)*(1-.85*q)) for q in t for s in(0,1)];I=[e for i in range(n-1) for e in((i*2,i*2+1,i*2+2),(i*2+1,i*2+3,i*2+2))];add(P,np.tile(nz(V([-.2,.3,1.])),(len(P),1)),np.repeat(V([hx(cor)*(.85+.25*np.sin(q*6)) for q in t]),2,0),I,'folha',None,0,V(W),P+V([0,.05,.05]))
def estandarte(x,y,z,w=.30,h=.72,cor=AZ):
    viga((x-w/2-.05,y,z+.03),(x+w/2+.05,y,z+.03),.03,.03,CARV,seg=1);m=6;P=[];W=[];C=[]
    for i in range(m+1):
        for s in(0,.5,1):P.append((x-w/2+w*s,y-h*i/m-(.10*(1-abs(s-.5)*2) if i==m else 0),z+.035+.012*np.sin(i*1.3)));W.append(.25*i/m);C.append(hx('e2b040') if i==m or s!=.5 and False else hx(cor)*(.95+.1*np.sin(i)))
    I=[e for i in range(m) for j in(0,1) for e in((i*3+j,i*3+3+j,i*3+1+j),(i*3+1+j,i*3+3+j,i*3+4+j))];add(V(P),np.tile([0,.15,1.],(len(P),1)),V(C),I,'folha',None,0,V(W),V(P)+V([0,.02,.06]));viga((x,y-h*.18,z+.055),(x,y-h*.72,z+.055),.04,.008,'f0e2b8',(0,0,1),seg=1);viga((x-.09,y-h*.38,z+.055),(x+.09,y-h*.38,z+.055),.04,.008,'f0e2b8',(0,1,0),seg=1)
def ameias(p0,u,y,esp=.2):
    p0,u=V(p0,float),V(u,float);L=np.linalg.norm(u);d=u/L;viga(p0+V([0,y+.03,0]),p0+u+V([0,y+.03,0]),esp+.10,.08,PC1[2],can=ROUGH);n=max(1,int(L/.36))
    for k in range(n):q=p0+d*(L*(k+.5)/n)+V([0,y+.19,0]);viga(q-d*.10,q+d*.10,esp,.25,PC1[rng.integers(4)],can=ROUGH,ch=.25,seg=1)
def forte(cx,zf):
    with em(cx,0,zf):
        w=2.05;H=1.75;gw=.50
        for s in(-1,1):pedras_parede((s*gw if s>0 else -w,0,0),(w-gw,0,0),H,PC1,.30,.17)
        pedras_parede((-gw,1.35,0),(2*gw,0,0),H-1.35,PC1,.26,.17);ameias((-w,0,-.10),(2*w,0,0),H);painel((-w,H,0),(2*w,0,0),(0,0,-.5),8,2,'77736a')
        for s in(-1,1):pedras_parede(*(((w,0,0),(0,0,-2.5)) if s>0 else ((-w,0,-2.5),(0,0,2.5))),H,PC1,.32,.18);ameias((s*(w-.05),0,-2.5),(0,0,2.5),H)
        # portão
        painel((-gw,0,-.10),(2*gw,0,0),(0,1.36,0),4,5,'1c1712',WOOD,mancha=lambda P,C:C*(.5+.8*ss(1.2,0,P[:,1:2])))
        for k in range(6):viga((-gw+.08+.168*k,.30,-.05),(-gw+.08+.168*k,1.36,-.05),.030,.030,'3a3a40',(0,0,1),can=ROUGH,seg=2);tubo([(-gw+.08+.168*k,.32,-.05),(-gw+.08+.168*k,.22,-.05)],[.020,.002],'3a3a40',4,can=ROUGH,liso=True)
        for y in(.50,.80,1.10):viga((-gw,y,-.05),(gw,y,-.05),.026,.026,'3a3a40',can=ROUGH,seg=1)
        for s in(-1,1):
            y=0
            while y<1.12:caixa((s*(gw+.07),y+.08,.05),(.085,.076,.10),PC1[2],0,can=ROUGH,ch=.3,seg=1);y+=.165
        for k in range(9):a=np.pi*(k+.5)/9;p=lambda q:V([-np.cos(a)*(gw+q),1.12+np.sin(a)*(.28+q),.06]);viga(p(-.01),p(.15 if k!=4 else .20),.17,.17,PC1[2],(0,0,1),can=ROUGH,ch=.25,seg=1)
        for s in(-1,1):estandarte(s*.98,1.55,.03);torre(s*(w+.05),-.02,.56,2.35,None,0,((0,1.55),(s*.9,.95)));tubo([(s*(w+.05),2.4,-.02),(s*(w+.05),3.35,-.02)],[.022,.016],CARV,5);bandeira(s*(w+.05),3.32,-.02,.55);lanterna(s*(gw+.28),1.0,.17);viga((s*(gw+.28),1.22,.0),(s*(gw+.28),1.22,.19),.025,.025,'332f30',can=ROUGH,seg=1)
        # torre de menagem
        with em(0,0,-1.55):
            a=.95;K=2.75;pedras_parede((-a,0,.75),(2*a,0,0),K,PC1,.30,.18)
            for s in(-1,1):pedras_parede(*(((a,0,.75),(0,0,-1.5)) if s>0 else ((-a,0,-.75),(0,0,1.5))),K,PC1,.32,.19)
            for x,y in((-.45,1.95),(.45,1.95)):janela(x,y,.75,.20,.34,None,False)
            for s in(-1,1):e=V([-(a+.16),K-.12,s*.93]);r=V([-(a+.16),K+.95,0]);telhado(e,(2*(a+.16),0,0),r-e,AZ,(.17,.19),'ardosia')
            for s in(-1,1):P=V([(s*a,K,-.75),(s*a,K,.75),(s*a,K+.88,0)]);add(P,np.tile([s*1.,0,0],(3,1)),hx(PC1[0]),[(0,1,2) if s<0 else (0,2,1)],'solido',P[:,[2,1]],ROUGH)
            cumeeira((-(a+.18),K+.98,0),(a+.18,K+.98,0),'35507a',.055);chamine(.6,-.3,K+.2,K+1.35,.15);CHAM.append((cx+.6,K+1.55,zf-1.85))
        for x,z in((-1.35,.32),(1.45,.30)):barril(x,z,.95);
        for s in(-1,1):  # suporte de armas
            viga((s*1.72-.2,.42,.30),(s*1.72+.2,.42,.30),.04,.04,CARV,seg=1);[viga((s*1.72+k*.13,.02,.36),(s*1.72+k*.13,.92,.27),.018,.018,'8a6a44',(0,0,1),seg=1) for k in(-1,0,1)];[tubo([(s*1.72+k*.13,.90,.272),(s*1.72+k*.13,1.05,.262)],[.026,.003],'c8d2dc',4,can=ROUGH,liso=True) for k in(-1,0,1)]
def penhasco(x,z,e=1.,n=5):
    y=al(x,z);H=rng.uniform(1.2,1.75)*e;k=rng.random()*6.28
    for q in range(n):a=k+q*2.4;r=(0 if q==0 else .34)*e;h=H*(1 if q==0 else rng.uniform(.38,.75));w=(.42 if q==0 else rng.uniform(.24,.34))*e;pedra(x+np.cos(a)*r,z+np.sin(a)*r*.8,w,(1,h/w*.62,1),'9a958b','66625b',y=y+h*.40)
def cristais(x,z,cor,e=1.,n=6,cl=True):
    y=al(x,z);pedra(x,z,.30*e,(1.1,.6,1),'86827a','5c5852')
    for i in range(n):
        d=nz(rng.normal(0,.45,3)*V([1,0,1])+V([0,1,0]));L=rng.uniform(.30,.75)*e*(1.2 if i==0 else .8);b=V([x,y+.05,z])+rng.normal(0,.12*e,3)*V([1,0,1]);r=L*.15;a=nz(np.cross(d,V([.3,.1,.9])));c=np.cross(d,a);ph=np.arange(6)/6*6.283;an=np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*c;P=[];C=[];N=[];h=hx(cor)
        for j in range(6):
            m=(j+1)%6;nn=nz(an[j]+an[m]);k=.45+.55*max(0,nn@SOL)+.15*rng.random();P+=[b+an[j]*r*.8,b+an[m]*r*.8,b+d*L*.72+an[m]*r,b+d*L*.72+an[j]*r,b+d*L*.72+an[j]*r,b+d*L*.72+an[m]*r,b+d*L];C+=[h*k*.55]*2+[h*k]*2+[h*k*1.2]*2+[h*.5+.5];N+=[nn]*7
        q=np.arange(6)[:,None]*7;add(V(P),V(N),np.clip(V(C),0,1),np.concatenate([q+V([[0,2,1]]),q+V([[0,3,2]]),q+V([[4,6,5]])]),'brilha')
    if cl:CLAR.append((x,y+.03,z+.12,*hx(cor),1.15*e+.2))
def mina(cx,zf):
    with em(cx,0,zf):
        for x,z,r,h in((-1.0,-.7,.75,1.25),(1.05,-.6,.72,1.2),(0,-1.0,1.0,1.95),(-1.65,-.2,.45,.7),(1.7,-.1,.42,.6),(-.6,-1.6,.8,1.6),(.75,-1.5,.8,1.5)):pedra(x,z,r,(1,h/r*.72,1),'8f8a80','5c5852',y=h*.42)
        painel((-.46,0,-.02),(.92,0,0),(0,1.05,0),4,5,'0e0b0a',WOOD)
        for s in(-1,1):viga((s*.50,0,.10),(s*.44,1.10,.10),.13,.13,'6b4a2c',(0,0,1));viga((s*.50,.75,.12),(s*.22,1.08,.12),.07,.07,'6b4a2c',(0,0,1),seg=1)
        viga((-.70,1.14,.10),(.70,1.14,.10),.15,.15,'6b4a2c');viga((-.62,1.28,.06),(.62,1.28,.06),.10,.30,'7a5834',(0,1,0));lanterna(-.62,.88,.24);viga((-.62,1.08,.10),(-.62,1.08,.26),.025,.025,'332f30',can=ROUGH,seg=1)
        for k in range(12):viga((-.34,.012,.05+.24*k),(.34,.012,.05+.24*k),.09,.03,'5a4028',ch=.35,seg=1,var=.18)
        for s in(-1,1):viga((s*.19,.045,-.1),(s*.19,.045,2.85),.030,.040,'8a8078',can=ROUGH,seg=8)
        with em(0,.05,1.55,.0):  # vagonete
            for s in(-1,1):
                for z in(-.16,.16):
                    with em(s*.19,.075,z,np.pi/2):a=np.linspace(0,6.283,11);tubo(np.stack([np.cos(a)*.06,np.sin(a)*.06,0*a],1),[.018]*11,'3a3a40',5,can=ROUGH,liso=True)
            for s in(-1,1):viga((s*.21,.28,-.28),(s*.21,.28,.28),.03,.30,'5e5a58',(0,1,0),can=ROUGH,seg=1);viga((-.22,.28,s*.28),(.22,.28,s*.28),.03,.30,'5e5a58',(0,1,0),can=ROUGH,seg=1);viga((-.24,.42,s*.29),(.24,.42,s*.29),.03,.03,'8a6a3a',can=ROUGH,seg=1);viga((s*.225,.42,-.29),(s*.225,.42,.29),.03,.03,'8a6a3a',can=ROUGH,seg=1)
            painel((-.20,.36,.27),(.40,0,0),(0,0,-.54),2,2,'4a4038');[pedra(rng.uniform(-.14,.14),rng.uniform(-.2,.2),rng.uniform(.06,.10),y=.36+rng.random()*.04,cor='a8705a',cor2='6a3e30') for _ in range(11)]
            for _ in range(4):bola((rng.uniform(-.13,.13),.45,rng.uniform(-.18,.18)),.028,'ffb060',0,k='brilha')
        for x,z in((-1.0,.55),(-.82,.72),(1.0,.62)):pedra(x,z,.14,cor='a8705a',cor2='6a3e30')
        caixote(1.12,.42,.14,0,.3);viga((.80,.02,.40),(.92,.62,.18),.028,.028,'8a5a30',(0,0,1),seg=1);tubo([(.80,.62,.22),(.92,.66,.18),(1.05,.60,.14)],[.008,.022,.006],'8a929c',5,can=ROUGH,liso=True)
def forja(x,z):
    with em(x,0,z):
        y=0;i=0
        while y<1.5:
            q=.46-.13*ss(.5,1.5,y);n=10
            for k in range(n):
                a=(k+.5*(i%2))/n*6.283
                if y<.55 and abs(((a-1.571+3.14)%6.283)-3.14)<.42:continue
                c,s=np.cos(a),np.sin(a);o=V([c*q,y+.08,s*q]);t=V([-s,0,c]);h=np.pi*q/n*.96;viga(o-t*h,o+t*h,.14,.155,('8a6a5a','7a5648','96786a','6a5048')[rng.integers(4)],can=ROUGH,ch=.35,seg=1)
            y+=.165;i+=1
        bola((0,.26,.26),(.20,.22,.16),'ff8a2a',2,k='brilha');bola((0,.20,.34),(.13,.12,.10),'ffd070',1,k='brilha');viga((-.24,.60,.44),(.24,.60,.44),.12,.12,'6a5048',can=ROUGH,seg=1);CHAM.append((x,1.75,z));CHAM.append((x+.05,1.75,z));CLAR.append((x,.04,z+.85,1.,.50,.16,1.9))
        with em(.72,0,.42):tubo([(0,0,0),(0,.30,0)],[.15,.14],'6b4a2c',9,tampa=True);viga((-.05,.35,0),(.05,.35,0),.10,.10,'4a4e56',can=ROUGH,seg=1);viga((-.13,.43,0),(.15,.43,0),.10,.07,'5a5e68',can=ROUGH,seg=1);tubo([(.14,.43,0),(.27,.44,0)],[.04,.004],'5a5e68',6,can=ROUGH,liso=True);viga((-.08,.475,.0),(.10,.475,.02),.03,.012,'ff9a3a',k='brilha',seg=1)
        for _ in range(16):pedra(-.72+rng.normal(0,.13),.30+rng.normal(0,.10),rng.uniform(.05,.10),cor='3a3638',cor2='1e1c1e',musgo=False)
        for i_ in range(3):
            for j in range(3-i_):viga((-.55+.17*j+.08*i_,.05+.085*i_,.72),(-.55+.17*j+.08*i_,.05+.085*i_,.98),.13,.075,'9aa4b0',(0,1,0),can=ROUGH,ch=.35,seg=1)
def vigia(x,z):
    with em(x,0,z):
        for a in(-1,1):
            for b in(-1,1):viga((a*.40,-.05,b*.40),(a*.28,1.75,b*.28),.085,.085,'6b4a2c',(0,0,1))
        for y,q in((.5,.37),(1.1,.325)):
            for s in(-1,1):viga((-q,y,s*q),(q,y+.42,s*(q-.03)),.05,.05,'7a5834',seg=2);viga((s*q,y,-q),(s*(q-.03),y+.42,q),.05,.05,'7a5834',(1,0,0),seg=2)
        for k in range(6):viga((-.42+.168*k,1.78,-.46),(-.42+.168*k,1.78,.46),.155,.045,'8a6a44',seg=1,var=.16)
        for q in range(4):
            with em(0,1.80,0,q*np.pi/2):[viga((-.42+.21*k,0,.43),(-.42+.21*k,.34,.43),.04,.04,'7a5834',(0,0,1),seg=1) for k in range(5)];viga((-.45,.34,.43),(.45,.34,.43),.05,.05,'7a5834',seg=1);viga((.40,0,.40),(.40,.95,.40),.06,.06,'6b4a2c',(0,0,1),seg=1)
        for s in(-1,1):e=V([-.60,2.62,s*.62]);telhado(e,(1.2,0,0),V([0,.52,-s*.62]),'7a5a3a',(.17,.19),'ardosia')
        for k in range(7):viga((-.13,.15+.24*k,.47-.018*k),(.13,.15+.24*k,.47-.018*k),.03,.03,'8a6a44',seg=1)
        lanterna(.0,2.42,.30,.9)
# ---- distribuição ----
DECS={(x,y):t for x,y,t in D['DEC']}
forte(10,6.55)
mina(15.5,3.35)
for (x,y),t in DECS.items():
    if y>23 or x>30:continue
    if t=='forja':forja(x,y)
    if t=='vigia':vigia(x,y)
    if t=='cristal':cristais(x,y,('6ac8ff','ffae4a','8affc8','c08aff')[(x+y)%4],1.25)
    if t=='ruina':ruina(x,y);arco_(x,y-.05,0,.42,.9,.35)
    if t=='tocha' and y<20:viga((x,0,y),(x,.95,y),.065,.065,CARV,(0,0,1));tubo([(x,.90,y),(x,1.06,y)],[.05,.095],'3a3638',9,can=ROUGH,liso=True)
    if t=='placa':placas(x,y,((-1,'8a6238'),(1,'9a7040')))
for x,z,g in((7,19,.3),(9,20,-.35)):barraca(x,z,g,('8a9ab0','a8894a')[x>8])
with em(8.2,0,20.7):
    for k in range(9):a=k/9*6.283;pedra(np.cos(a)*.25,np.sin(a)*.22,.08,y=.02)
    for k in range(5):a=k*1.257+.3;viga((np.cos(a)*.18,.03,np.sin(a)*.16),(-np.cos(a)*.03,.18,-np.sin(a)*.03),.05,.05,'4a3020',seg=1)
with em(13,0,12):  # rei antigo de pedra
    caixa((0,.06,0),(.46,.06,.46),'8c887e',can=ROUGH,ch=.2);caixa((0,.36,0),(.30,.26,.30),'9a968c',1,can=ROUGH,ch=.12);caixa((0,.65,0),(.36,.04,.36),'8c887e',can=ROUGH,ch=.4);P,N,I=malha_glb('chefes.glb','baldo');P=P*1.25;c=hx('a5a198')*(.62+.58*fb(P,14.,2.,4))[:,None];add(P+V([0,.68,0]),N,c,I,'solido',P[:,:2],ROUGH)
# colosso (4,12): roda de pilares gravados
for k in range(6):
    a=k/6*6.283+.52;x,z=4+np.cos(a)*1.75,12.2+np.sin(a)*1.35
    if abs(x-4)<.95 or M[int(round(z)),int(round(x))]==4:continue
    H=(1.5,1.1,.7,1.6,1.2,.9)[k];y=0
    while y<H:caixa((x,y+.12,z),(.17,.115,.17),PC1[rng.integers(4)],1,can=ROUGH,ch=.25,seg=1);y+=.235
    viga((x-.05,H*.45,z+.178),(x+.05,H*.65,z+.178),.02,.012,'ffd070',(0,0,1),k='brilha',seg=1);viga((x+.05,H*.45,z+.178),(x-.05,H*.65,z+.178),.02,.012,'ffd070',(0,0,1),k='brilha',seg=1)
PONTE.clear()
for zc in(8.,27.):
    b_=[x for x in range(20,32) if M[int(zc),x]==6]
    if b_:r_=float(rio(zc));ponte(r_-1.75,r_+1.75,zc+.12);PONTE.append((r_-1.75,r_+1.75,zc+.12))
for i,(x,z) in enumerate(((34,9),(36,9),(38,10),(35,11),(37,7),(40,9))):tumba(x,z,.1*(i%3-1),i)
CLAR=[c for c in CLAR if not(c[0]>33 and c[3]==1.)]
# gelo no lago
for _ in range(60):
    x,z=rng.uniform(11.5,24),rng.uniform(13.5,20.5);d=float(dist_rio(V([x]),V([z]))[0])
    if not(-.9<d<.72):continue
    n=int(rng.integers(5,8));a=np.sort(rng.random(n)*6.283);r=rng.uniform(.16,.42);P=np.stack([x+np.cos(a)*r*rng.uniform(.8,1.2,n),0*a-.10,z+np.sin(a)*r*.8*rng.uniform(.8,1.2,n)],1);P2=P-V([0,.07,0]);C=V([hx('dcecf8')]*n+[hx('7ab0d0')]*n);I=[(0,i+1,i) for i in range(1,n-1)]+[e for i in range(n) for e in((i,(i+1)%n,n+i),((i+1)%n,n+(i+1)%n,n+i))];add(np.vstack([P,P2]),np.tile([0,1.,0],(2*n,1)),C,I,'solido',np.vstack([P,P2])[:,[0,2]],ROUGH)
# ---- mata e penhascos ----
cont=0;livre_=lambda x,y:not(7<=x<=13 and 3<=y<=6 or 13<=x<=18 and 1<=y<=6 or x==10 and y==7)
for y in range(0,31):
    for x in range(0,42):
        if M[y,x]==2 and livre_(x,y) and dist_rio(V([float(x)]),V([float(y)]))[0]>1.15:
            viz=[(x+a,y+b) for a in(-1,0,1) for b in(-1,0,1) if 0<=x+a<GW and 0<=y+b<GH and M[y+b,x+a] in(4,6)];jx,jz=rng.normal(0,.11,2);e=rng.uniform(.80,1.05);x_,y_=x,y;cont+=1
            if viz:e*=.78;c_=np.mean(viz,0);q=V([x,y])-c_;q=q/max(np.linalg.norm(q),.1)*.24;x_,y_=x+q[0],y+q[1]
            r_=rng.random();p=1. if x<=30 and y<=24 else .7
            if y>=24:(arvore if r_<.7 else pinheiro)(x_+jx,y_+jz,e,.75)
            elif x>31:(seca if r_<.6 else pinheiro)(x_+jx,y_+jz,e,.7)
            elif x==0 or y==0 or r_<.42:penhasco(x_+jx,y_+jz,e*(1.15 if x==0 or y==0 else 1.))
            elif r_<.92:pinheiro(x_+jx,y_+jz,e*1.05,p)
            else:seca(x_+jx,y_+jz,e,p)
pts=[]
for _ in range(5000):
    x=rng.uniform(X0+.8,-1.2) if rng.random()<.35 else rng.uniform(X0+.8,X1-.8);z=rng.uniform(Z0+1,Z1-1) if x<-1 else rng.uniform(Z0+1,-1.2)
    if dist_rio(V([x]),V([z]))[0]<1.7 or any((x-a)**2+(z-b)**2<2.6 for a,b in pts):continue
    pts.append((x,z));(pinheiro(x,z,rng.uniform(.85,1.15),.6) if rng.random()<.62 else penhasco(x,z,rng.uniform(1.,1.5),4))
    if len(pts)>=110:break
print('árvores',cont,len(pts))
G0=(M==0)|(M==1)
def solto(x,z):ix,iz=int(round(x)),int(round(z));return 0<=ix<GW and 0<=iz<GH and G0[iz,ix] and le(CAM,V([x]),V([z]))[0]<.10 and not(13.6<x<17.4 and z<6.4) and not(7<x<13 and z<7.4)
for _ in range(360):
    x,z=rng.uniform(.8,40),rng.uniform(1,29.5)
    if not solto(x,z) or dist_rio(V([x]),V([z]))[0]<1.35:continue
    r_=rng.random()
    if r_<.62:pedra(x,z,rng.uniform(.10,.36),cor='9a958b',cor2='66625b');rng.random()<.5 and pedra(x+rng.normal(0,.3),z+rng.normal(0,.25),rng.uniform(.07,.16),cor='9a958b',cor2='66625b')
    elif r_<.68 and x<30:cristais(x,z,('6ac8ff','ffae4a','8affc8')[int(rng.integers(3))],.55,4,rng.random()<.5)
    else:VERDES_=VERDES;VERDES=(('5a6a3a','93a05a'),('4a6238','7f9450'))*2;arbusto(x,z,rng.uniform(.5,.9),['ffffff'] if rng.random()<.25 else None);VERDES=VERDES_
for _ in range(330):  # margens com pedra e junco seco
    x,z=rng.uniform(11,31),rng.uniform(Z0+1,29.5);d_=float(dist_rio(V([x]),V([z]))[0])
    if not .95<d_<1.5 or any(abs(z-c)<1.2 and x>22 for c in(8,27)):continue
    if rng.random()<.75:pedra(x,z,rng.uniform(.09,.30),cor='9a958b',cor2='66625b')
    else:
        for _k in range(8):p=V([x+rng.normal(0,.10),-.15,z+rng.normal(0,.08)]);h=rng.uniform(.40,.7);a=rng.random()*3.14;s=V([np.cos(a),0,np.sin(a)])*.015;q=p+V([rng.normal(0,.10),h,rng.normal(0,.08)]);add(V([p-s,p+s,q]),np.tile(V([0,.7,.7]),(3,1)),V([hx('7a6a40')]*2+[hx('c8b070')]),[(0,1,2)],'folha',None,0,V([0,0,h*2.]),np.tile(p+V([0,.4,0]),(3,1)))
