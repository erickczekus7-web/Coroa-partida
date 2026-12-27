# Ermos Amaldiçoados: terra roxa, cemitério, castelo de Morvane. Usa as peças das outras regiões.
ss_=open('serra_lugares.py').read();exec(ss_[:ss_.index('\n# ---- distribuição')].replace("'ffd98a',k='luz'","'e07aff',k='brilha'"));CLAR=[];VELAS=[]
MUSGO='6a5a86';PC1=('5e586a','4c4658','6e687c','433d50');AZ='5a1c6a';VP=(('46325f','8a6ab0'),('54357a','9a5ab0'),('5a2f5a','b06a98'),('3c3464','7a6ac0'))
ROXO='b45aff';NEG='38323f'
G_VERDE=VERDES;VERDES=VP
def musgo(p,L,n=1):
    for _ in range(n):q=V(p)+rng.normal(0,.05,3);l=L*rng.uniform(.5,.9);folhas(q-V([0,l*.5,0]),(.05,l*.5,.05),('4a3e58','8a7a9c'),int(12*l/.4)+4,.10,.5,-1.)
def fissura(x,z,L,g,n=9,cor=ROXO):
    p=V([x,z],float);a=g;pts=[p]
    n=int(n*1.7)
    for _ in range(n):a+=rng.normal(0,.62);p=p+V([np.cos(a),np.sin(a)])*L/n;pts.append(p)
    pts=V(pts);t=np.linspace(0,1,n+1);w=.036*np.sin(np.pi*np.clip(t*.94+.03,0,1))**.7+.004;w=w*rng.uniform(.65,1.25,n+1);d=np.gradient(pts,axis=0);d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6);s=np.stack([-d[:,1],d[:,0]],1)
    for k,(e,c,y) in enumerate(((2.3,'1c1424',.006),(1.,cor,.012),(.38,'f4dcff',.016))):
        A=pts-s*(w*e)[:,None];B=pts+s*(w*e)[:,None];P=np.concatenate([np.stack([q[:,0],0*q[:,0]+y,q[:,1]],1) for q in(A,B)]);m=n+1;I=[q for i in range(n) for q in((i,i+m,i+1),(i+1,i+m,i+m+1))];add(P,np.tile([0,1.,0],(2*m,1)),hx(c),I,'brilha' if k else 'solido',P[:,[0,2]],ROUGH)
    m=pts[n//2];h=hx(cor);CLAR.append((m[0],.03,m[1],*(h*.8),.9+L*.25))
    if rng.random()<.6 and n>5:q=pts[rng.integers(2,n-2)];fissura(q[0],q[1],L*.45,a+rng.choice([-1.2,1.2]),5,cor)
def assombrada(x,z,e=1.,perto=1.):  # árvore retorcida com copa roxa rala
    y=al(x,z);b=V([x,y,z]);k=rng.normal(0,.20,2);H=1.35*e;t=np.linspace(0,1,8);pts=[b+V([k[0]*np.sin(q*4),H*q-.1,k[1]*np.sin(q*3.4)]) for q in t];tubo(pts,[.21*e*(1.6-1.4*q if q<.4 else 1.04-.6*(q-.4))*.8 for q in t],'3e3444',8);co=VP[rng.integers(4)];top=pts[-1]
    for _ in range(4):a=rng.random()*6.28;tubo([b+V([0,.14,0]),b+V([np.cos(a)*.26,.04,np.sin(a)*.26])*e,b+V([np.cos(a)*.52,-.08,np.sin(a)*.52])*e],[.09*e,.055*e,.02],'342c3a',5)
    for q in range(5):
        a=q/5*6.28+rng.random()*.6;d=V([np.cos(a)*.62,rng.uniform(.05,.42),np.sin(a)*.62])*e;tubo([top-V([0,.12,0]),top+d*.55+V([0,.06,0]),top+d],[.075*e,.045*e,.02*e],'3e3444',5);folhas(top+d+V([0,.10,0]),V([.42,.27,.42])*e,co,int(62*perto),.31*e/perto**.4)
        if rng.random()<.5*perto:folhas(top+d-V([0,.22*e,0]),(.05,.26*e,.05),co,12,.12,.8,-1.)
    folhas(top+V([0,.30*e,0]),V([.40,.26,.40])*e,co,int(60*perto),.31*e/perto**.4)
def obelisco(x,z,H=1.9):
    y=al(x,z);caixa((x,y+.07,z),(.34,.09,.34),PC1[1],can=ROUGH,ch=.2);viga((x,y+.14,z),(x,y+H,z),.40,.40,PC1[0],(0,0,1),can=ROUGH,ch=.12,w2=.24,h2=.24);viga((x,y+H,z),(x,y+H+.24,z),.24,.24,PC1[2],(0,0,1),can=ROUGH,ch=.12,w2=.02,h2=.02,seg=1)
    for k in range(5):
        yy=y+.42+.27*k;zf=z+.20-.08*(yy-y)/H+.012;r=.065-.006*k
        for a,b in(((-r,.07),(r,.0)),((r,.0),(-r*.4,-.07)),((-r,-.02),(r*.3,.08)))[:2+(k%2)]:viga((x+a[0],yy+a[1],zf),(x+b[0],yy+b[1],zf),.020,.016,ROXO,(0,0,1),k='brilha',seg=1)
    CLAR.append((x,y+.03,z+.25,.62,.28,1.,1.5));[pedra(x+.42*np.cos(a),z+.38*np.sin(a),rng.uniform(.08,.15),cor=PC1[2],cor2=PC1[3]) for a in(.5,2.2,4.0,5.3)]
def castelo(cx,zf):
    with em(cx,0,zf):
        w=2.75;H=2.3;gw=.62
        for s in(-1,1):pedras_parede((gw if s>0 else -w,0,0),(w-gw,0,0),H,PC1,.32,.19)
        pedras_parede((-gw,1.75,0),(2*gw,0,0),H-1.75,PC1,.28,.18);ameias((-w,0,-.10),(2*w,0,0),H);painel((-w,H,0),(2*w,0,0),(0,0,-.6),8,2,'3a3444')
        for s in(-1,1):pedras_parede(*(((w,0,0),(0,0,-3.4)) if s>0 else ((-w,0,-3.4),(0,0,3.4))),H,PC1,.36,.20);ameias((s*(w-.05),0,-3.4),(0,0,3.4),H)
        # portão em ogiva com boca de luz
        painel((-gw,0,-.14),(2*gw,0,0),(0,2.0,0),5,7,'ff3a5a',k='brilha',mancha=lambda P,C:hx('16080e')+(hx('b0203a')-hx('16080e'))*ss(1.5,.0,P[:,1:2])*(.4+.6*ss(.62,.1,np.abs(P[:,0:1]))))
        for k in range(7):viga((-gw+.09+.175*k,.42,-.06),(-gw+.09+.175*k,2.0,-.06),.035,.035,'1c1a22',(0,0,1),can=ROUGH,seg=2);tubo([(-gw+.09+.175*k,.44,-.06),(-gw+.09+.175*k,.30,-.06)],[.026,.002],'1c1a22',4,can=ROUGH,liso=True)
        for y in(.62,1.0,1.38):viga((-gw,y,-.06),(gw,y,-.06),.03,.03,'1c1a22',can=ROUGH,seg=1)
        for s in(-1,1):
            y=0
            while y<1.35:caixa((s*(gw+.09),y+.09,.07),(.105,.085,.14),PC1[2],0,can=ROUGH,ch=.3,seg=1);y+=.18
            for k in range(5):a0,a1=k/5,(k+1)/5;f=lambda t:V([s*(gw+.08)*(1-t**1.6),1.35+.68*np.sin(t*np.pi/2),.08]);viga(f(a0),f(a1),.17,.24,PC1[2],(0,0,1),can=ROUGH,ch=.25,seg=1)
        caveira((0,2.0,.20),2.3)
        for s in(-1,1):tubo([(s*.17,2.22,.20),(s*.38,2.36,.20),(s*.36,2.62,.18)],[.05,.036,.005],'b8ac9c',7,can=ROUGH,liso=True)
        for s in(-1,1):bola((s*.078,2.15,.385),(.03,.035,.02),'ff4a5a',1,k='brilha')
        for s in(-1,1):
            estandarte(s*1.42,1.98,.03,.40,1.15,'6a1238');torre(s*(w+.12),-.05,.74,3.5,'4a2a5e',0,((0,2.3),(s*.9,1.3),(-s*.5,1.2)));estandarte(s*(w+.12),1.95,.66,.34,.95,'6a1238')
            for q in range(4):a=q*1.571+.785;tubo([(s*(w+.12)+np.cos(a)*.74,3.62,-.05+np.sin(a)*.74),(s*(w+.12)+np.cos(a)*.90,3.80,-.05+np.sin(a)*.90),(s*(w+.12)+np.cos(a)*.88,4.12,-.05+np.sin(a)*.88)],[.06,.045,.005],PC1[3],6,can=ROUGH,liso=True)
        # corpo principal
        with em(0,0,-2.35):
            a=1.55;K=3.9;pedras_parede((-a,0,1.0),(2*a,0,0),K,PC1,.34,.20)
            for s in(-1,1):pedras_parede(*(((a,0,1.0),(0,0,-2.0)) if s>0 else ((-a,0,-1.0),(0,0,2.0))),K,PC1,.36,.21)
            an=np.linspace(0,6.283,25);add(V([(0,3.0,1.055)]+[(np.cos(q)*.46,3.0+np.sin(q)*.46,1.055) for q in an]),np.tile([0,0,1.],(26,1)),np.vstack([hx('ffd0ff'),V([hx(('e05aff','7a3aff','ff5a9a')[k//2%3]) for k in range(25)])]),[(0,i,i+1) for i in range(1,25)],'brilha');tubo(np.stack([np.cos(an)*.50,3.0+np.sin(an)*.50,0*an+1.07],1),[.07]*25,PC1[2],8,can=ROUGH)
            for k in range(6):g=k*np.pi/6;viga((-np.cos(g)*.48,3.-np.sin(g)*.48,1.08),(np.cos(g)*.48,3.+np.sin(g)*.48,1.08),.03,.03,PC1[3],(0,0,1),can=ROUGH,seg=1)
            for s in(-1,1):e=V([-(a+.2),K-.1,s*1.2]);r=V([-(a+.2),K+1.7,0]);telhado(e,(2*(a+.2),0,0),r-e,'4a2a5e',(.19,.22),'ardosia')
            for s in(-1,1):P=V([(s*a,K,-1.0),(s*a,K,1.0),(s*a,K+1.55,0)]);add(P,np.tile([s*1.,0,0],(3,1)),hx(PC1[0]),[(0,1,2) if s<0 else (0,2,1)],'solido',P[:,[2,1]],ROUGH)
            cumeeira((-(a+.22),K+1.73,0),(a+.22,K+1.73,0),'3a204a',.06);[tubo([(x,K+1.7,0),(x,K+2.25,0)],[.03,.004],'1c1a22',5,can=ROUGH,liso=True) for x in np.linspace(-a,a,7)]
            for s in(-1,1):torre(s*(a+.35),-.2,.52,5.1,'4a2a5e',0,((0,3.2),(0,4.3)))
        for s in(-1,1):barril(s*1.95,.32,1.)
        for s in(-1,1):CLAR.append((cx+s*1.4,.03,zf+.6,.8,.25,.9,1.5))
        CLAR.append((cx,.035,zf+.75,1.,.18,.28,2.1))
def mausoleu(cx,zf):
    with em(cx,0,zf):
        w=.95;H=1.25;caixa((0,.07,-.7),(w+.18,.08,.95),PC1[1],can=ROUGH,ch=.15);caixa((0,.05,.42),(.5,.05,.18),PC1[2],can=ROUGH,ch=.2)
        pedras_parede((-w,.14,0),(2*w,0,0),H,PC1,.30,.18,furo=lambda x,y:abs(x-w)<.30 and y<.98)
        for s in(-1,1):pedras_parede(*(((w,.14,0),(0,0,-1.5)) if s>0 else ((-w,.14,-1.5),(0,0,1.5))),H,PC1,.32,.19);tubo([(s*.62,.14,.20),(s*.62,H+.10,.20)],[.095,.085],PC1[2],10,can=ROUGH);caixa((s*.62,H+.12,.20),(.13,.04,.13),PC1[2],can=ROUGH,seg=1)
        painel((-.30,.14,.02),(.60,0,0),(0,.98,0),3,4,'2a1c38',k='brilha',mancha=lambda P,C:hx('0c0812')+(hx('7a3ac8')-hx('0c0812'))*ss(.95,.1,P[:,1:2])*.8);[viga((-.24+.12*k,.14,.05),(-.24+.12*k,1.10,.05),.022,.022,'1c1a22',(0,0,1),can=ROUGH,seg=1) for k in range(5)]
        for s in(-1,1):viga((0,H+.62,.12),(s*(w+.22),H+.14,.12),.12,.62,PC1[2],(0,1,0),can=ROUGH,ch=.15) if False else None
        for s in(-1,1):e=V([s*(w+.20),H+.12,.40]);r=V([0,H+.75,.40]);telhado(e,(0,0,-2.0),r-e,'4a4458',(.19,.21),'ardosia');viga(e-V([0,.04,0]),r-V([0,.04,0]),.08,.10,PC1[2],can=ROUGH)
        n_=5
        for i in range(n_):y0,y1=H+.14+.58*i/n_,H+.14+.58*(i+1)/n_;x0=w*(1-i/n_);x1=w*(1-(i+1)/n_);P=V([(-x0,y0,.02),(x0,y0,.02),(x1,y1,.02),(-x1,y1,.02)]);add(P,np.tile([0,0,1.],(4,1)),cv_(PC1[0],.1),[(0,1,2),(0,2,3)],'solido',P[:,:2],ROUGH)
        caveira((0,H+.24,.08),1.5);cumeeira((0,H+.80,.42),(0,H+.80,-1.6),'3a3446',.05);tubo([(0,H+.8,.36),(0,H+1.25,.36)],[.03,.02],'1c1a22',5,can=ROUGH,liso=True);viga((-.13,H+1.08,.36),(.13,H+1.08,.36),.04,.04,'1c1a22',can=ROUGH,seg=1)
        for s in(-1,1):
            for k in range(3):tubo([(s*(.42+.10*k),.10,.48),(s*(.42+.10*k),.20+.05*(k%2),.48)],[.026,.022],'e8dcc0',6,can=ROUGH,liso=True);bola((s*(.42+.10*k),.245+.05*(k%2),.48),(.014,.032,.014),'c07aff',1,k='brilha')
        CLAR.append((cx,.13,zf+.6,.62,.30,1.,1.6))
def grade(pontos):
    for (a,b) in pontos:
        a,b=V(a,float),V(b,float);L=np.linalg.norm(b-a);n=max(1,int(L/.24))
        for i in range(n+1):p=a+(b-a)*i/n;g=i%6==0;tubo([(p[0],-.05,p[1]),(p[0]+rng.normal(0,.012),(.74 if g else .58)+.04*(i%2),p[1])],[.026 if g else .014,.018 if g else .010],'1e1b24',5 if g else 4,can=ROUGH,liso=True);tubo([(p[0],.60+.04*(i%2),p[1]),(p[0],.70+.04*(i%2),p[1])],[.020,.001],'1e1b24',4,can=ROUGH,liso=True)
        for h in(.14,.48):viga((a[0],h,a[1]),(b[0],h,b[1]),.024,.024,'1e1b24',can=ROUGH,seg=max(1,int(L/.6)))
def catapulta(x,z):
    with em(x,0,z,.5):
        for s in(-1,1):
            viga((-.55,.14,.26*s),(.60,.14,.26*s),.10,.12,'4a3c34');viga((-.05,.16,.26*s),(.02,.80,.26*s),.09,.09,'4a3c34',(0,0,1));viga((-.42,.18,.26*s),(.0,.72,.26*s),.06,.06,'5a4a3e',(0,0,1),seg=1)
            for u in(-.40,.42):roda(u,.17,.36*s,.17)
        viga((0,.80,-.30),(0,.80,.30),.10,.10,'4a3c34');viga((.50,.30,.0),(-.52,1.18,.0),.08,.08,'5a4a3e',(0,1,0));tubo([(-.52,1.13,0),(-.56,1.22,0),(-.60,1.30,0)],[.05,.14,.17],'3e3230',10);pedra(-.58,0,.13,y=1.26,cor=PC1[2],cor2=PC1[3]);[pedra(.8+.2*np.cos(a),.35+.2*np.sin(a),.13,cor=PC1[2],cor2=PC1[3]) for a in(0,2,4)]
def espadona(x,z):
    with em(x,0,z,.3):
        A_=.16;TF.append((TF[-1][0]@V([[np.cos(A_),-np.sin(A_),0],[np.sin(A_),np.cos(A_),0],[0,0,1]]),TF[-1][1]));viga((0,-.2,0),(0,1.55,0),.34,.07,'8a8698',(0,0,1),can=ROUGH,ch=.6,w2=.38);viga((0,-.1,.04),(0,1.45,.04),.05,.02,ROXO,(0,0,1),k='brilha',seg=3);viga((-.52,1.62,0),(.52,1.62,0),.13,.13,'6a5432',can=ROUGH,ch=.4);tubo([(0,1.66,0),(0,2.15,0)],[.065,.055],'3a2a34',8);bola((0,2.24,0),.11,'6a5432',2);TF.pop()
    pedra(x,z,.42,(1.2,.55,1),cor=PC1[2],cor2=PC1[3]);[pedra(x+.5*np.cos(a),z+.42*np.sin(a),rng.uniform(.12,.2),cor=PC1[2],cor2=PC1[3]) for a in(.4,1.9,3.3,4.9)];CLAR.append((x,.03,z+.2,.62,.28,1.,1.5))
# ---- distribuição ----
DECS={(x,y):t for x,y,t in D['DEC']}
castelo(52,5.42);mausoleu(36,5.35)
for (x,y),t in DECS.items():
    if y>23 or x<28:continue
    if t=='tumba':
        tumba(x,y,rng.uniform(-.2,.2),(x+y)%3)
    if t=='obelisco':obelisco(x,y)
    if t=='catapulta':catapulta(x,y)
    if t=='espadona':espadona(x,y)
    if t=='totem':totem(x,y,3)
    if t=='cristal':cristais(x,y,('b45aff','ff5aa0','7a6aff')[(x+y)%3],1.35)
    if t=='ruina':ruina(x,y);arco_(x,y-.05,0,.45,1.0,.35)
    if t=='tenda':barraca(x,y,.25 if x<52 else -.25,'4a2a5a')
    if t=='tocha':viga((x,0,y),(x,.95,y),.065,.065,NEG,(0,0,1));tubo([(x,.90,y),(x,1.06,y)],[.05,.095],'2a2630',9,can=ROUGH,liso=True)
# cemitério com grade
grade((((33.3,6.45),(34.9,6.45)),((37.4,6.45),(41.4,6.45)),((33.3,6.45),(33.3,8.4)),((33.3,9.5),(33.3,11.8)),((33.3,11.8),(36.2,11.8)),((37.7,11.8),(41.4,11.8)),((41.4,6.45),(41.4,9.4)),((41.4,10.5),(41.4,11.8)))) if False else None
for x,z in((33.6,8.7),(35.0,8.55),(36.9,8.6),(37.4,9.7),(39.2,9.9),(34.5,10.6),(36.4,11.4),(39.5,8.6)):
    y=al(x,z);bola((x,y-.02,z),(.24,.07,.34),'4a3c4c',2);rng.random()<.6 and tubo([(x,y+.03,z-.32),(x,y+.03,z-.31)],[.05,.05],'5a4a5a',5)
# estátua de Morvane (43,12)
with em(43,0,12):
    caixa((0,.06,0),(.46,.06,.46),PC1[1],can=ROUGH,ch=.2);caixa((0,.38,0),(.31,.28,.31),PC1[0],1,can=ROUGH,ch=.12);caixa((0,.69,0),(.37,.04,.37),PC1[2],can=ROUGH,ch=.4);P,N,I=malha_glb('chefes.glb','morvane');P=P*1.45;c=hx('77708a')*(.62+.58*fb(P,14.,2.,4))[:,None];add(P+V([0,.72,0]),N,c,I,'solido',P[:,:2],ROUGH);viga((-.14,.38,.322),(.14,.38,.322),.10,.012,ROXO,(0,1,0),k='brilha',seg=1)
CLAR.append((43,.03,12.5,.62,.28,1.,1.4))
# ossada do dragão sobre as pedras (38-40,19)
so_=open('pantano_lugares.py').read();so_=so_[so_.index('with em(38.6,-.22,33.3,.5):'):so_.index('# ---- mata do pântano')].replace('with em(38.6,-.22,33.3,.5):','with em(39.0,.0,19.0,1.45):').replace('d8d0b0','b8b0a8').replace('cfc6a4','aaa29c');exec(so_)
# caminho do castelo: lajes escuras e fissuras
for z in np.arange(6.75,12.6,.52):
    for x in(-.24,.24):
        if rng.random()<.88:caixa((52+x+rng.normal(0,.02),.012,z+.12*(x>0)),(.215,.022,.235),PC1[rng.integers(4)],can=ROUGH,ch=.4,seg=1)
for x in np.arange(31.2,51.4,.55):
    for z in(-.22,.24):
        if rng.random()<.42:caixa((x,.008,13.12+z+rng.normal(0,.03)),(.235,.018,.20),PC1[rng.integers(4)],can=ROUGH,ch=.4,seg=1)
F_=0
for _ in range(400):
    x,z=rng.uniform(31.5,58),rng.uniform(2,23);ix,iz=int(round(x)),int(round(z))
    if M[iz,ix]!=0 or le(CAM,V([x]),V([z]))[0]>.05 or dist_rio(V([x]),V([z]))[0]<2 or (47.5<x<56.5 and z<6):continue
    fissura(x,z,rng.uniform(.9,2.0),rng.random()*6.28);F_+=1
    if F_>=26:break
PONTE.clear()
for zc in(8.,27.):r_=float(rio(zc));ponte(r_-1.75,r_+1.75,zc+.12);PONTE.append((r_-1.75,r_+1.75,zc+.12))
# ---- mata dos ermos ----
cont=0;livre_=lambda x,y:not(48<=x<=56 and 1<=y<=6 or 35<=x<=37 and 3<=y<=6 or 38<=x<=40 and y==19)
for y in range(0,31):
    for x in range(20,GW):
        if M[y,x]==2 and livre_(x,y) and dist_rio(V([float(x)]),V([float(y)]))[0]>1.15:
            viz=[(x+a,y+b) for a in(-1,0,1) for b in(-1,0,1) if 0<=x+a<GW and 0<=y+b<GH and M[y+b,x+a] in(4,6)];jx,jz=rng.normal(0,.11,2);e=rng.uniform(.80,1.06);x_,y_=x,y;cont+=1
            if viz:e*=.78;c_=np.mean(viz,0);q=V([x,y])-c_;q=q/max(np.linalg.norm(q),.1)*.24;x_,y_=x+q[0],y+q[1]
            r_=rng.random();p=1. if x>=29 and y<24 else .7
            if y>=24:(salgueiro if r_<.5 else seca)(x_+jx,y_+jz,e,.7) if x>=30 else (arvore if r_<.7 else pinheiro)(x_+jx,y_+jz,e,.7,*([G_VERDE[1]] if r_<.7 else []))
            elif x<29:(pinheiro if r_<.7 else penhasco)(x_+jx,y_+jz,e)
            elif y==0 or x==GW-1 and r_<.6 or r_<.13:
                G_=pedra;pedra=lambda *a,**k:G_(*a[:4],PC1[0],PC1[3],**{u:v for u,v in k.items() if u not in('cor','cor2')});penhasco(x_+jx,y_+jz,e*1.15);pedra=G_
            elif r_<.62:assombrada(x_+jx,y_+jz,e,p)
            elif r_<.94:seca(x_+jx,y_+jz,e*1.08,p)
            else:cristais(x_+jx,y_+jz,('b45aff','ff5aa0','7a6aff')[(x+y)%3],1.1)
pts=[]
for _ in range(5000):
    x=rng.uniform(60.6,X1-.8) if rng.random()<.35 else rng.uniform(X0+.8,X1-.8);z=rng.uniform(Z0+1,Z1-1) if x>60 else rng.uniform(Z0+1,-1.2)
    if dist_rio(V([x]),V([z]))[0]<1.7 or any((x-a)**2+(z-b)**2<2.6 for a,b in pts):continue
    pts.append((x,z));r_=rng.random()
    if x<29:pinheiro(x,z,rng.uniform(.85,1.1),.6)
    elif r_<.30:assombrada(x,z,rng.uniform(.85,1.1),.6)
    elif r_<.62:seca(x,z,rng.uniform(.9,1.2),.7)
    else:G_=pedra;pedra=lambda *a,**k:G_(*a[:4],PC1[0],PC1[3],**{u:v for u,v in k.items() if u not in('cor','cor2')});penhasco(x,z,rng.uniform(1.,1.6),4);pedra=G_
    if len(pts)>=105:break
print('árvores',cont,len(pts),'fissuras',F_)
G0=(M==0)|(M==1)
def solto(x,z):ix,iz=int(round(x)),int(round(z));return 0<=ix<GW and 0<=iz<GH and G0[iz,ix] and le(CAM,V([x]),V([z]))[0]<.10 and not(47.6<x<56.4 and z<6.6) and not(34.5<x<37.5 and z<6.4)
for _ in range(360):
    x,z=rng.uniform(20,59),rng.uniform(1,29.5)
    if not solto(x,z) or dist_rio(V([x]),V([z]))[0]<1.35:continue
    r_=rng.random()
    if r_<.50:pedra(x,z,rng.uniform(.10,.32),cor=PC1[2] if x>29 else '9a958b',cor2=PC1[3] if x>29 else '66625b')
    elif r_<.57 and x>30:cristais(x,z,('b45aff','ff5aa0','7a6aff')[int(rng.integers(3))],.55,4,rng.random()<.5)
    elif r_<.64 and x>30:caveira((x,al(x,z)-.02,z),rng.uniform(.8,1.1),rng.uniform(-1,1))
    elif r_<.72 and x>30:cogus(x,z,rng.uniform(.45,.85),3,2)
    else:VERDES_=VERDES;VERDES=VP if x>29 else G_VERDE;arbusto(x,z,rng.uniform(.5,.95),['c8a0ff'] if rng.random()<.3 else None);VERDES=VERDES_
for _ in range(200):
    x,z=rng.uniform(23,34),rng.uniform(Z0+1,29.5);d_=float(dist_so_rio(V([x]),V([z]))[0])
    if not .95<d_<1.5 or any(abs(z-c)<1.2 for c in(8,27)):continue
    pedra(x,z,rng.uniform(.09,.28),cor='7a7484',cor2='4a4456')
