FR=.36
# ---- igreja (5,37) ----
def igreja(cx,zf):
    with em(cx,0,zf):
        w,d,h=2.1,2.7,1.75;a=w/2;PC=('cfc4aa','bdb196','d9cfb8','aea38c')
        pedras_parede((-a,0,0),(w,0,0),h,PC,.30,.17,furo=lambda x,y:abs(x-a)<.36 and y<1.12)
        pedras_parede((a,0,0),(0,0,-d),h,PC,.34,.19);pedras_parede((-a,0,-d),(0,0,d),h,PC,.34,.19)
        inc=1.15;hr=a*inc
        y=h
        while y<h+hr-.05: # empena de pedra
            x=a*(1-(y-h)/hr)-.02;hh=.17;x1=max(.05,x-.10);pedras_parede((-x1,y,0),(2*x1,0,0),hh,PC,.28,.17);y+=hh
        painel((-.02,h,-.03),(.04,0,0),(0,hr,0),1,3,PC[0])
        for s in(-1,1):  # contrafortes
            for z in(0.02,):caixa((s*(a+.02),.55,z+.03),(.13,.55,.13),PC[1],1,can=ROUGH,ch=.2);caixa((s*(a+.02),1.16,z+.0),(.11,.10,.10),PC[2],1,can=ROUGH,ch=.3)
        porta(0,0,.60,1.12,'5a3a24');porta_=0
        # rosácea
        painel((-.24,1.62,.030),(.48,0,0),(0,.48,0),6,6,'ffe2a0',k='luz',mancha=lambda P,C:np.where((np.hypot(P[:,0]-0,P[:,1]-1.86)<.30)[:,None],np.where((np.sin(np.arctan2(P[:,0],P[:,1]-1.86)*4)>0)[:,None],hx('ffd070'),hx('7ab8ff')),hx('ffd070')))
        an=np.linspace(0,6.2832,17)
        for r_,q in((.27,.045),):tubo(np.stack([np.cos(an)*r_,1.86+np.sin(an)*r_,0*an+.05],1),[q]*17,'c9bea4',7,can=ROUGH)
        for k in range(4):g=k*np.pi/4;viga((-np.cos(g)*.25,1.86-np.sin(g)*.25,.05),(np.cos(g)*.25,1.86+np.sin(g)*.25,.05),.028,.03,'a89c84',(0,0,1),can=ROUGH,seg=1)
        # cantos quadrados do vitral tapados
        for sx in(-1,1):
            for sy in(-1,1):caixa((sx*.235,1.86+sy*.235,.045),(.045,.045,.02),PC[0],can=ROUGH,seg=1)
        for s in(-1,1):
            e=V([s*(a+.17),h-.17*inc+.04,.20]);r=V([0,h+hr+.05,.20]);u=V([0,0,-(d+.35)]);telhado(e,u,r-e,'3f64a0',(.17,.19),'ardosia');viga(e-V([0,.03,0]),r-V([0,.03,0]),.07,.10,'cfc4aa',can=ROUGH)
        cumeeira((0,h+hr+.085,.22),(0,h+hr+.085,-d-.1),'35568c',.055)
        tubo([(0,h+hr+.05,.16),(0,h+hr+.52,.16)],[.022,.018],'e2b040',6,can=ROUGH,liso=True);viga((-.13,h+hr+.38,.16),(.13,h+hr+.38,.16),.034,.034,'e2b040',can=ROUGH,seg=1)
        # torre do sino
        with em(-1.02,0,-1.55):
            t=.48;H=2.75
            for q in range(4):
                with em(0,0,0,q*np.pi/2):pedras_parede((-t,0,t),(2*t,0,0),H,PC,.28,.18);[caixa((s*(t-.06),H+.30,t-.06),(.075,.32,.075),PC[2],1,can=ROUGH,ch=.25) for s in(-1,1)];viga((-t-.06,H,t+.02),(t+.06,H,t+.02),.12,.09,'d9cfb8',can=ROUGH)
            for q in range(4):
                with em(0,H+.60,0,q*np.pi/2):viga((-t-.04,0,t),(t+.04,0,t),.13,.10,'d9cfb8',can=ROUGH)
            painel((-t,H+.02,t),(2*t,0,0),(0,0,-2*t),4,4,'6a6254');tubo([(0,H+.50,0),(0,H+.42,0),(0,H+.26,0),(0,H+.17,0)],[.04,.10,.13,.20],'d8a83c',14,can=ROUGH,liso=True);viga((-t,H+.52,0),(t,H+.52,0),.06,.06,CARV)
            for q in range(4):
                with em(0,H+.66,0,q*np.pi/2):
                    top=1.25;n=8
                    for i in range(n):
                        y0,y1=top*i/n,top*(i+1)/n;x0,x1=(t+.13)*(1-i/n)**.9,(t+.13)*(1-(i+1)/n)**.9;m=max(1,round(2*x0/.17))
                        for j in range(m):
                            u0,u1=-1+2*j/m,-1+2*(j+1)/m;c0=hx('3f64a0')*rng.uniform(.78,1.15);P=V([(u0*x0,y0-.03,x0+.03),(u1*x0,y0-.03,x0+.03),(u1*x1,y1,x1),(u0*x1,y1,x1),(u0*x0,y0-.055,x0+.005),(u1*x0,y0-.055,x0+.005)]);nn=nz(np.cross(P[1]-P[0],P[3]-P[0]+V([0,1e-4,0])));add(P,V([nn]*4+[[0,-1,0]]*2),V([c0]*4+[c0*.4]*2),[(0,1,2),(0,2,3),(4,5,1),(4,1,0)],'solido',P[:,:2]+j,ROUGH)
            y=H+.66+1.25;tubo([(0,y-.08,0),(0,y+.34,0)],[.024,.018],'e2b040',6,can=ROUGH,liso=True);viga((-.10,y+.20,0),(.10,y+.20,0),.03,.03,'e2b040',can=ROUGH,seg=1);bola((0,y-.04,0),.05,'e2b040',1)
        for s in(-1,1):arbusto(s*.78,.26,.75,[FLOR[0],FLOR[1]],0);lanterna(s*.50,1.02,.17);viga((s*.50,1.24,.0),(s*.50,1.24,.19),.025,.025,'332f30',can=ROUGH,seg=1)
igreja(5,37+FR)
# ---- loja (12,37) ----
casa(12,37+FR,2.6,2.1,1.15,1.0,.95,'c4502c',ven='3f7a8c',portax=-.62,jan=dict(s=[(-.0,1.66),(-.88,1.66),(.88,1.66)],dorm=.55,cham=(-.95,-1.35)))
with em(12,0,37+FR):
    # vitrine, toldo e placa
    janela(.50,.66,.0,.92,.56,None,False,ncx=4);caixa((.50,.29,.16),(.60,.035,.15),'8a5a34');[viga((.50+s*.5,.02,.24),(.50+s*.5,.27,.24),.06,.06,CARV,(0,0,1),seg=1) for s in(-1,1)]
    for k,c in enumerate(('c8322a','e8a02c','5a9a3a','8a4a9a','d8a83c','4a7ac0')):bola((.12+k*.15,.375,.18),(.045,.055 if k%2 else .045,.045),c,2)
    def toldo(x0,x1,y,z,prof,cai,ca,cb,n=8):
        for k in range(n):
            a_,b_=x0+(x1-x0)*k/n,x0+(x1-x0)*(k+1)/n;t=np.linspace(0,1,6);Y=y-cai*t-.05*np.sin(np.pi*t);Zz=z+prof*t;P=[];N=[];co=hx(ca if k%2 else cb)
            for i in range(6):
                for x in(a_,b_):P.append((x,Y[i],Zz[i]))
            m=np.linspace(0,1,7)
            for q in m:P.append((a_+(b_-a_)*q,Y[-1]-.02-.085*np.sin(np.pi*q)**.6,Zz[-1]+.005))
            for q in m:P.append((a_+(b_-a_)*q,Y[-1],Zz[-1]+.005))
            I=[q for i in range(5) for q in((i*2,i*2+2,i*2+1),(i*2+1,i*2+2,i*2+3))];I+=[q for i in range(6) for q in((12+i,12+i+1,19+i),(12+i+1,19+i+1,19+i))]
            n0=nz(V([0,prof,cai]));add(V(P),V([n0]*12+[[0,.1,1.]]*14),V([co]*12+[co*.92]*14),I,'folha',None,0,np.r_[np.zeros(12),np.full(7,.12),np.zeros(7)],V(P)+V([0,.03,.03]))
    toldo(-.08,1.14,1.10,.02,.46,.20,'b8323a','f4e8cc');placa(-1.02,1.02,.10)
    barril(1.18,.26,1.);caixote(-1.12,.22,.13,0,.2,('c8322a','e2a030','a83028'));caixote(1.14,.0+.60,.10,0,-.3,('6a9a3a','84b04a')) if False else None;vaso(-.28,.20,.8);hera((-1.3,.2,.0),(.34,0,0),(0,1.9,0),13,('f59ac0','fff6e0'))
# ---- estábulo (16,37) ----
casa(16,37+FR,2.75,2.1,1.35,0,.80,'9a6a34',parede_c='a5743e',tipo='estabulo',jan=dict())
with em(16,0,37+FR):
    for x in np.arange(-1.30,1.31,.13):
        if abs(x+.25)>.66:viga((x,.26,.0),(x,1.30,.0),.122,.05,'9a6a3a',(0,0,1),var=.16,seg=2)
    # vão escuro, feno, porteira e ferradura
    painel((-.90,.0,.025),(1.30,0,0),(0,1.16,0),6,6,'2a1c12',WOOD,mancha=lambda P,C:np.clip(C*(.5+.9*ss(1.1,0,P[:,1:2])),0,1));[viga((x,0,.06),(x,1.24,.06),.11,.11,CARV,(0,0,1)) for x in(-.93,.43)];viga((-1.0,1.22,.06),(.50,1.22,.06),.12,.12,CARV);viga((-.90,1.0,.06),(-.66,1.2,.06),.07,.07,CARV,(0,0,1),seg=1);viga((.40,1.0,.06),(.16,1.2,.06),.07,.07,CARV,(0,0,1),seg=1)
    for y in(.16,.34,.52):viga((-.88,y,.08),(-.26,y,.08),.075,.035,'a5743e',(0,1,0),seg=2)
    viga((-.86,.14,.105),(-.28,.54,.105),.06,.03,'a5743e',(0,0,1),seg=1);viga((-.84,.08,.09),(-.84,.62,.09),.06,.05,'8a5a30',(0,0,1),seg=1);viga((-.28,.08,.09),(-.28,.62,.09),.06,.05,'8a5a30',(0,0,1),seg=1)
    # telheiro de feno
    def feno(c,r,n):
        c=V(c,float);r=V(r,float);d=nz(rng.normal(size=(n,3)));d[:,1]=np.abs(d[:,1]);p=c+d*r*rng.uniform(.8,1.05,n)[:,None];t=nz(np.cross(d,rng.normal(size=(n,3)))+d*.25);sd=nz(np.cross(t,d))*.008;L=rng.uniform(.07,.16,n)[:,None];P=np.stack([p-t*L-sd,p-t*L+sd,p+t*L],1).reshape(-1,3);co=hx('b88a34')*(1-(u:=rng.random((n,1))))+hx('f0d078')*u;add(P,np.repeat(d,3,0),np.repeat(co,3,0),np.arange(n*3).reshape(-1,3),'folha',None,0,np.zeros(n*3),np.repeat(p+d*.03,3,0));bola(c,r*.90,'a87c30',2,WOOD)
    feno((.12,.0,.10),(.22,.30,.16),420);feno((.98,.0,.30),(.30,.34,.24),620);viga((1.22,.0,.52),(1.02,1.05,.10),.030,.030,'8a5a30',(0,0,1));
    for k in(-1,0,1):viga((1.02+k*.05,1.02,.11),(1.0+k*.07,1.26,.02),.012,.012,'5a5a60',(0,0,1),can=ROUGH,seg=1)
    viga((-1.05,1.60,.06),(-.45,1.60,.06),.02,.24,'6b4426',ch=.1);a_=np.linspace(-2.3,2.3,12);tubo(np.stack([-.75+np.sin(a_)*.075,1.615-np.cos(a_)*.085+.0,0*a_+.09],1),[.018]*12,'c8ccd4',6,can=ROUGH,liso=True)
    # cocho e poste de amarrar, junto à parede
    caixa((-1.16,.13,.26),(.17,.13,.12),'8a5a30');painel((-1.30,.235,.35),(.28,0,0),(0,0,-.18),2,2,'5a90b0',ROUGH)
    a_=np.linspace(0,6.283,13)
    for r_ in(.10,.125):tubo(np.stack([.72+np.cos(a_)*r_,.80+np.sin(a_)*r_,0*a_+.06],1),[.014]*13,'c89a50',5)
# ---- quatro casas da rua de baixo ----
CASAS=[(3,2.45,'c8552e','ecd9ae','3f7a8c',False,-.45,[(.55,.66)],.0,(.85,-1.2)),(7,2.4,'4f74a4','e6d8bc','b0563a',True,.52,[(-.50,.66)],None,(-.85,-1.1)),(12,2.45,'b9622e','efe0b8','5f8a46',True,-.48,[(.52,.66)],None,(.88,-1.1)),(16,2.45,'a8462c','e8d2a0','3f7a8c',False,.45,[(-.55,.66)],.0,(-.85,-1.2))]
for i,(x,w,t,pc,v,gb,px,js,dm,ch) in enumerate(CASAS):
    j=dict(t=js,cham=ch);dm is not None and j.update(dorm=dm);casa(x,43+FR,w,1.75,1.22,0,.92 if gb else .88,t,pc,gab=gb,ven=v,portax=px,jan=j)
    with em(x,0,43+FR):
        if gb:janela(0,1.62,.0,.26,.30,None,False)
        s=-1 if px>0 else 1;hera((s*w/2-(.0 if s<0 else .40),.1,0),(.40,0,0),(0,1.12 if gb else .88,0),10,(FLOR[1],FLOR[2]) if i%2 else (FLOR[4],FLOR[3]))
        [barril,lambda x,z:caixote(x,z,.13,0,.3,('e2c040','c8822a')),lambda x,z:vaso(x,z,1.,0,'e8486a'),lambda x,z:barril(x,z,.9)][i](-s*(w/2-.10),.22);vaso(px+(.42 if px<0 else -.42),.18,.75)
        lanterna(px+(.40 if px<0 else -.40),1.04,.14,.9)
# ---- poço (12,40) ----
with em(12,0,40):
    for y in range(4):
        n=13
        for k in range(n):a=(k+.5*(y%2))/n*6.283;a1=.48*.92*np.pi/n;c,s=np.cos(a),np.sin(a);o=V([c*.40,.055+y*.105,s*.40]);t=V([-s,0,c]);viga(o-t*a1*.86,o+t*a1*.86,.13,.10,('a89f8c','938a78','b8ae98','857d6e')[rng.integers(4)],can=ROUGH,ch=.4,seg=1)
    n=11
    for k in range(n):a=k/n*6.283;c,s=np.cos(a),np.sin(a);o=V([c*.40,.45,s*.40]);t=V([-s,0,c]);viga(o-t*.108,o+t*.108,.19,.06,'c0b69e',can=ROUGH,ch=.35,seg=1)
    a=np.linspace(0,6.283,17);add(V([(0,.22,0)]+[(np.cos(q)*.36,.22,np.sin(q)*.36) for q in a]),np.tile([0,1.,0],(18,1)),hx('3a6a80'),[(0,k+1,k) for k in range(1,17)],'solido',None,ROUGH)
    for s in(-1,1):viga((s*.42,.40,0),(s*.42,1.12,0),.075,.075,CARV,(0,0,1));viga((s*.42,.88,0),(s*.24,1.10,0),.05,.05,CARV,(0,0,1),seg=1)
    viga((-.52,1.12,0),(.52,1.12,0),.07,.07,CARV);tubo([(-.44,.78,0),(.44,.78,0)],[.045,.045],'9a6a3a',9);tubo([(.06,.78,.04),(.06,.60,.04)],[.012,.012],'d8c08a',5);tubo([(.06,.42,.04),(.06,.58,.04)],[.055,.075],'8a5a30',10);tubo([(-.14,.75,0),(.18,.75,0)],[.062,.062],'d8c08a',9,liso=True)
    for s in(1,-1):telhado((-.60,1.05,s*.46),(1.2,0,0),(0,.42,-s*.46),'4f74a4',(.13,.15),'ardosia')
    cumeeira((-.62,1.50,0),(.62,1.50,0),'3f5f90',.04)
    for k in range(9):
        a=k/9*6.283+.3
        if abs(np.sin(a)-1)>.3 or 1:x,z=np.cos(a)*.60,np.sin(a)*.60;folhas((x,.07,z),(.13,.10,.12),VERDES[k%4],38,.09,.2);flores((x,.085,z),(.14,.11,.13),[FLOR[k%7],FLOR[(k+2)%7]],8,.042)
# ---- bancas da feira (15,40),(16,40) ----
for bx,ca,pr in((15,'c8323a',(('c8322a','d84a30'),('e8a02c','f0b840'),('6a9a3a','84b04a'))),(16.02,'2f7f8c',(('c89a58','b8803c'),('e8d8b0','f0e4c4'),('8a4a9a','a05ab0')))):
    with em(bx,0,40.10):
        for x in(-.42,.42):viga((x,0,-.30),(x,1.18,-.30),.055,.055,CARV,(0,0,1));viga((x,0,.30),(x,1.02,.30),.055,.055,CARV,(0,0,1))
        for k in range(6):viga((-.44+.176*k,.02,.33),(-.44+.176*k,.40,.33),.165,.03,'8a5a34',(0,0,1),seg=1)
        painel((-.47,.44,.35),(.94,0,0),(0,.10,-.62),4,3,'9a6a3a',WOOD);viga((-.48,.43,.35),(.48,.43,.35),.05,.06,CARV)
        for k,cs in enumerate(pr):
            x=-.31+.31*k;caixa((x,.505,.03),(.145,.03,.25),'a5743e',2);
            for i in range(3):
                for j in range(5):bola((x-.09+.09*i,.56+.012*(j<3)+(.045 if i==1 and j in(1,2,3) else 0),.20-.09*j),(.047,.043,.047) if k!=1 or bx<15.5 else (.055,.035,.047),cs[rng.integers(2)],1)
        toldo(-.52,.52,1.24,-.36,.86,.20,ca,'f4e8cc',7);saco=[(.40,.52,'c8b48a'),(.22,.56,'d8c8a0')] if bx>15.5 else [(-.38,.52,'c8b48a')]
        for x,z,c in saco:tubo([(x,0,z),(x,.09,z),(x,.18,z),(x,.23,z)],[.085,.105,.085,.055],c,10,can=ROUGH);bola((x,.215,z),(.055,.03,.055),'c89a58' if x>0 else 'e8d8b0',1)
# ---- estátua do herói antigo (4,40) ----
def malha_glb(f,nome):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);bb=b[28+n:]
    def ac_(i):a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];t={5126:'f4',5123:'u2',5120:'i1',5121:'u1',5125:'u4'}[a['componentType']];k={'VEC3':3,'VEC2':2,'VEC4':4,'SCALAR':1}[a['type']];s=v.get('byteStride') or np.dtype(t).itemsize*k;o=v['byteOffset'];r=np.lib.stride_tricks.as_strided(np.frombuffer(bb,'u1',s*a['count'],o),(a['count'],np.dtype(t).itemsize*k),(s,1));return np.frombuffer(r.tobytes(),t).reshape(a['count'],k)
    p=next(m for m in J['meshes'] if m['name']==nome)['primitives'][0];A=p['attributes'];return ac_(A['POSITION']).astype(float),ac_(A['NORMAL']).astype(float)/127,ac_(p['indices']).reshape(-1,3).astype(int)
def cor_glb(f,nome):  # cor da textura do modelo em cada vértice
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);bb=b[28+n:];p=next(m for m in J['meshes'] if m['name']==nome)['primitives'][0];a=J['accessors'][p['attributes']['TEXCOORD_0']];v=J['bufferViews'][a['bufferView']];uv=np.frombuffer(bb,'<u2',a['count']*2,v['byteOffset']).reshape(-1,2)/65535.
    v=J['bufferViews'][J['images'][J['textures'][J['materials'][p['material']]['pbrMetallicRoughness']['baseColorTexture']['index']]['source']]['bufferView']];import cv2;im=cv2.imdecode(np.frombuffer(bb,'u1',v['byteLength'],v['byteOffset']),1)[...,::-1]/255.;im=cv2.blur(im,(5,5));q=np.clip((uv*im.shape[0]).astype(int),0,im.shape[0]-1);return im[q[:,1],q[:,0]]
with em(4,0,40):
    caixa((0,.06,0),(.42,.06,.42),'9a917e',can=ROUGH,ch=.2);caixa((0,.17,0),(.34,.06,.34),'a89f8c',can=ROUGH,ch=.2);caixa((0,.40,0),(.25,.18,.25),'b3aa96',1,can=ROUGH,ch=.12);caixa((0,.60,0),(.30,.035,.30),'a89f8c',can=ROUGH,ch=.4);caixa((0,.40,.255),(.16,.09,.012),'c89a40',can=ROUGH,ch=.3)
    P,N,I=malha_glb('gente.glb','heroi');P=P*1.12;c=hx('b9b3a4')*(.66+.55*fb(P,16.,2.,4))[:,None];mu=ss(.45,.95,N[:,1:2])*ss(.40,.60,fb(P,7.,8.,3))[:,None];c=c*(1-mu*.6)+hx('86945a')*mu*.6;add(P+V([0,.635,0]),N,c,I,'solido',P[:,:2]*1.,ROUGH)
    for k in range(10):
        a=k/10*6.283
        x,z=np.cos(a)*.56,np.sin(a)*.56;folhas((x,.06,z),(.12,.09,.12),VERDES[k%4],30,.09,.2);flores((x,.075,z),(.13,.10,.13),[FLOR[1],FLOR[3]],7,.04)
# ---- moinho (20,42) ----
with em(20,0,42.0):
    H=2.5;r0,r1=.78,.50;nr=15;Pc_=('cfc4aa','bdb196','d9cfb8','c4b898')
    for i in range(6):
        y0=i*.15;r=r0+(r1-r0)*y0/H;n=max(8,int(6.283*r/.30))
        for k in range(n):a=(k+.5*(i%2))/n*6.283;c,s=np.cos(a),np.sin(a);o=V([c*r,y0+.075,s*r]);t=V([-s,0,c]);h_=np.pi*r/n*.95;viga(o-t*h_,o+t*h_,.10,.142,Pc_[rng.integers(4)],can=ROUGH,ch=.4,seg=1)
    ts=np.linspace(0,1,9);tubo([(0,.05+(H-.05)*t,0) for t in ts],[r0-.03+(r1-r0)*t for t in ts],'eadcb8',22,can=ROUGH,var=.02)
    viga((0,0,0),(0,.01,0),.1,.1,CARV)
    for y in(.92,1.75):r=r0+(r1-r0)*y/H+.0;a=np.linspace(0,6.283,23);tubo(np.stack([np.cos(a)*r,0*a+y,np.sin(a)*r],1),[.035]*23,CARV,6)
    for i in range(7):
        n=16;y0,y1=H+.80*i/7,H+.80*(i+1)/7;q0,q1=(r1+.14)*(1-i/7)**.85,(r1+.14)*(1-(i+1)/7)**.85+.004
        for k in range(n):
            a0,a1=(k+.5*(i%2))/n*6.283,(k+1+.5*(i%2))/n*6.283;am=(a0+a1)/2;f=lambda a,q,y:(np.cos(a)*q,y,np.sin(a)*q);P=V([f(a0,q0+.025,y0-.03),f(a1,q0+.025,y0-.03),f(a1,q1,y1),f(a0,q1,y1),f(a0,q0,y0-.055),f(a1,q0,y0-.055)]);nn=nz(V([np.cos(am),.75,np.sin(am)]));c0=hx('b8502e')*rng.uniform(.76,1.14);add(P,V([nn]*4+[[0,-1,0]]*2),V([c0]*4+[c0*.4]*2),[(0,2,1),(0,3,2),(4,1,5),(4,0,1)],'solido',P[:,:2],CLAY)
    bola((0,H+.84,0),.06,'e2b040',1);
    zf=r0+(r1-r0)*.0-.02
    with em(0,0,.80):porta(0,-.03,.44,.86,'6b4426',jamba=True)
    with em(0,0,.60):janela(0,1.36,.03,.24,.28,'5f8a46',True)
    tubo([(0,2.22,.30),(0,2.22,.92)],[.06,.05],CARV,9)
# pás (nó separado, gira no jogo; eixo em (20,2.22,42.90))
TF.append((np.eye(3),np.zeros(3)));bola((0,0,.02),.085,CARV,2,WOOD,k='vela')
for k in range(4):
    a=k*np.pi/2+.4;d=V([np.cos(a),np.sin(a),0]);t=V([-np.sin(a),np.cos(a),0]);viga(d*.02,d*1.35,.05,.045,CARV,(0,0,1),k='vela',seg=2)
    for j in range(8):q=d*(.32+j*.145);viga(q,q+t*.34,.022,.022,'8a5a34',(0,0,1),k='vela',seg=1)
    viga(d*.30+t*.34,d*1.36+t*.34,.022,.022,'8a5a34',(0,0,1),k='vela',seg=1);o=d*.32+t*.02+V([0,0,.018]);painel(o,d*1.03,t*.31,6,2,'f0e6cc',ROUGH,k='vela',esc=.12);painel(o-V([0,0,.03]),t*.31,d*1.03,2,6,'d8ccb0',ROUGH,k='vela',esc=.12)
TF.pop()
# ---- horta, cercas, portões, ponte ----
for hx_,hz in((19,45),(20,45),(19,46),(20,46)):
    for l in(-1,1):
        z=hz+l*.24;t=np.linspace(-.46,.46,7);P=[];
        for x in t:
            for a in np.linspace(0,np.pi,6):P.append((hx_+x,.085*np.sin(a)-.01+.012*rng.random(),z+np.cos(a)*.17))
        P=V(P);I=[q for i in range(6) for j in range(5) for q in((i*6+j,i*6+j+1,i*6+j+6),(i*6+j+1,i*6+j+7,i*6+j+6))];n=nz(np.stack([0*P[:,0],P[:,1]+.02,(P[:,2]-z)*.4],1));add(P,n,hx('6b4629')*(.7+.6*fb(P,14.,1.,3))[:,None],I,'solido',P[:,[0,2]],ROUGH)
        for k in range(4):
            x=hx_-.36+.24*k
            if hz==45 and hx_==19:  # repolhos
                for _ in range(9):a=rng.random()*6.28;d=V([np.cos(a),.9,np.sin(a)]);q=V([x,.09,z]);b_=nz(np.cross(d,V([0,1,0])))*.055;P=V([q,q+d*.06+b_,q+d*.125,q+d*.06-b_]);add(P,np.tile(nz(d+V([0,.8,0])),(4,1)),V([hx('6a9a4a'),hx('8fc060'),hx('c4dc90'),hx('8fc060')])*rng.uniform(.85,1.1),[(0,1,2),(0,2,3)],'folha',None,0,np.full(4,.05),np.tile(q+V([0,.1,0])+d*.05,(4,1)))
                bola((x,.125,z),.052,'b4d480',1)
            elif hz==45:folhas((x,.17,z),(.08,.08,.08),('4a8030','86b048'),24,.08,.15);[bola((x+rng.normal(0,.05),.15+rng.random()*.06,z+.06),.022,'d8382a',1) for _ in range(3)]
            else:  # trigo
                for _ in range(16):
                    p=V([x+rng.normal(0,.07),.05,z+rng.normal(0,.08)]);h=rng.uniform(.30,.44);q=p+V([rng.normal(0,.03),h,rng.normal(0,.03)]);a=rng.random()*3.14;s=V([np.cos(a),0,np.sin(a)]);P=V([p-s*.006,p+s*.006,q,q-s*.017+V([0,-.01,0]),q+s*.017+V([0,-.01,0]),q+V([.01,.10,0]),q+V([0,-.05,0])]);add(P,np.tile(V([0,.8,.6]),(7,1)),V([hx('9a8a3a')]*2+[hx('d8b850')]+[hx('f0cc60')]*3+[hx('d8a840')]),[(0,1,2),(3,4,5),(3,6,4)],'folha',None,0,V([0,0,.8,.9,.9,1.1,.8]),np.tile(p+V([0,.32,0]),(7,1)))
def cerca(a,b,H=.50):
    a,b=V(a,float),V(b,float);L=np.linalg.norm(b-a);n=max(1,round(L/.5));d=(b-a)/L
    for i in range(n+1):p=a+(b-a)*i/n;y=al(p[0],p[1]);viga((p[0],y-.05,p[1]),(p[0]+rng.normal(0,.012),y+H*rng.uniform(.95,1.08),p[1]),.085,.075,'8a6238',(d[1],0,d[0]),ch=.35,var=.16)
    for h in(.20,.40):
        for i in range(n):p,q=a+(b-a)*(i-.06)/n,a+(b-a)*(i+1.06)/n;viga((p[0],al(*p)+h*H/.5+rng.normal(0,.012),p[1]+.045),(q[0],al(*q)+h*H/.5+rng.normal(0,.012),q[1]+.045),.03,.075,'9a7040',seg=2,ch=.35,var=.16)
cerca((1.6,46),(5.4,46));cerca((11.6,46),(15.4,46));cerca((18.45,44.45),(18.45,46.5),.42);cerca((18.45,44.45),(20.55,44.45),.42)
def portal(x,z,g=0,nome=True):
    with em(x,0,z,g):
        for s in(-1,1):
            y=0;k=0
            while y<1.25:
                for q in range(4):
                    with em(s*.72,y+.085,0,q*np.pi/2):viga((-.17,0,.12),(.10,0,.12),.12,.155,('a89f8c','938a78','b8ae98','857d6e')[rng.integers(4)],can=ROUGH,ch=.35,seg=1)
                y+=.17
            caixa((s*.72,1.32,0),(.22,.05,.22),'c0b69e',can=ROUGH,ch=.3);viga((s*.72,1.36,0),(s*.72,1.86,0),.12,.12,CARV,(0,0,1));viga((s*.72,1.52,0),(s*.44,1.82,0),.07,.07,CARV,(0,0,1),seg=1);folhas((s*.74,.55,.17),(.17,.42,.08),VERDES[s],85,.11,.2,-1);flores((s*.74,.6,.20),(.18,.42,.08),[FLOR[1],FLOR[2]],16,.045);lanterna(s*.48,1.52,.12,.9)
        viga((-1.02,1.88,0),(1.02,1.88,0),.14,.14,CARV)
        for s in(1,-1):telhado((-1.08,1.93,s*.40),(2.16,0,0),(0,.32,-s*.40),'c4502c',(.145,.16))
        cumeeira((-1.1,2.29,0),(1.1,2.29,0),'c4502c',.045)
        caixa((0,1.70,.03),(.30,.095,.022),'7a4c2c',ch=.3)
        for k in range(5):caixa((-.17+.085*k,1.70,.055),(.026 if k%2 else .032,.012 if k%2 else .045,.006),'f0dca8',seg=1,var=.0)
portal(10,33);portal(18,33);portal(21,39.12,np.pi/2)
def ponte(x0,x1,z):
    n=15
    f=lambda t:.30*np.sin(np.pi*t)
    for i in range(n):t=(i+.5)/n;x=x0+(x1-x0)*t;viga((x,f(t)-.02,z-.64),(x,f(t)-.02,z+.64),(x1-x0)/n-.018,.06,'9a6f42',ch=.3,var=.18,seg=3)
    for s in(-1,1):
        for i in range(6):t0,t1=i/6,(i+1)/6;p=lambda t,h:(x0+(x1-x0)*t,f(t)+h,z+s*.62);viga(p(t0,-.09),p(t1,-.09),.10,.12,CARV,seg=1);viga(p(t0,.42),p(t1,.42),.06,.06,'8a5a34',seg=1);viga(p(t0,-.1),p(t0,.46),.075,.075,CARV,(1,0,0),seg=1)
        viga(p(1,-.1),p(1,.46),.075,.075,CARV,(1,0,0),seg=1)
rx_=float(rio(39.));ponte(rx_-1.75,rx_+1.75,39.12);PONTE=[(rx_-1.75,rx_+1.75,39.12)];rx2=float(rio(27.));ponte(rx2-1.75,rx2+1.75,27.12);PONTE.append((rx2-1.75,rx2+1.75,27.12))
# postes de luz em cantos já ocupados e bancos
for x,z,l in((10.9,37.28,-1),(6.42,37.30,1),(8.15,42.9,1),(14.35,43.4,-1),(14.38,37.45,1)):lampiao(x,z,0,1.5,l)
def banco(x,z,g=0):
    with em(x,0,z,g):
        for k in(-1,0,1):viga((-.34,.20,k*.055),(.34,.20,k*.055),.050,.03,'9a6a3a',ch=.3)
        for s in(-1,1):viga((s*.27,0,0),(s*.27,.19,0),.13,.06,'7a5232',(1,0,0),seg=1)
banco(7.6,37.32) if False else None
for x,z in((7,37),(9,37),(14,38)):  # tochas (chama no jogo)
    viga((x,0,z),(x,.95,z),.065,.065,CARV,(0,0,1));tubo([(x,.90,z),(x,1.06,z)],[.05,.095],'3a3638',9,can=ROUGH,liso=True);[pedra(x+.10*np.cos(a),z+.10*np.sin(a),.07,y=.02) for a in(0,2.1,4.2)]
# ---- campos do vale: círculo de menires, placas, carroça, fogueira, píer com barco, barracas, ruína, casa do pântano ----
for i,(x,z) in enumerate(((4,28),(6,28),(3,30),(7,30),(5,31))):
    H=(1.25,1.45,1.05,1.3,.8)[i];n=7;k_=rng.normal(0,.07,2);C_=[]
    for q in range(n):t=q/(n-1);C_.append((x+k_[0]*t*2,H*t-.08,z+k_[1]*t*2))
    rs=[.27*(1-.28*(q/(n-1))**2)*(1 if q<n-1 else .55) for q in range(n)];o=len(PT['solido']);tubo(C_,rs,'9a9486',9,can=ROUGH,var=.05);P,N,C,I,U,W,L_=PT['solido'][o];f_=.80+.42*fb(P,2.6,x*3.,3)[:,None];P2=P.copy();P2[:,[0,2]]=V([x,z])+(P[:,[0,2]]-V([x,z]))*f_;mu=ss(.35,.62,fb(P,3.,4.,3))[:,None]*.75;PT['solido'][o]=(P2,N,np.clip(C*(1-mu)+hx('7f9a45')*mu,0,1),I,U,W,L_)
    pedra(x+k_[0]*2,z+k_[1]*2,.17,(1.1,.5,1.1),y=H-.12);[pedra(x+.34*np.cos(a),z+.30*np.sin(a),rng.uniform(.07,.13)) for a in(1.,2.9,5.)]
    y=H*.52;[viga((x-.05+k_[0],y+a,z+.262*.93),(x+.05+k_[0],y+b,z+.262*.93),.022,.02,'9fe8ff',(0,0,1),seg=1,k='luz') for a,b in((.12,.03),(.03,.12),(-.08,-.08))]
pedra(5,29.4,.40,(1.3,.42,1.0));a=np.linspace(0,6.283,25);tubo(np.stack([5+np.cos(a)*1.25,0*a+.012,29.45+np.sin(a)*.95],1),[.035]*25,'8a8474',5,can=ROUGH,liso=True) if False else None
def placas(x,z,l):
    tubo([(x,-.05,z),(x+.015,1.12,z)],[.05,.04],CARV,8);bola((x+.015,1.13,z),.05,CARV,1,WOOD)
    for i,(s,c) in enumerate(l):
        y=.96-.21*i
        with em(x,y,z+.05,rng.uniform(-.16,.16)):viga((-.12*s,0,0),(.36*s,0,0),.028,.155,c,seg=2,ch=.3);viga((.36*s,0,0),(.47*s,0,0),.028,.155,c,seg=1,h2=.02,var=.02);[viga((s*(-.02+.075*k),0,.018),(s*(.02+.075*k),0,.018),.008,.03,'3a2414',seg=1) for k in range(4)]
    [pedra(x+.11*np.cos(a),z+.1*np.sin(a),.07,y=.02) for a in(0,2.1,4.2)];arbusto(x-.22,z-.12,.45,['ffc845'])
placas(19,28,((1,'9a7040'),(-1,'8a6238'),(1,'a5743e')));placas(11,32,((-1,'9a7040'),(1,'8a6238')));placas(29,38,((1,'8a6238'),(-1,'9a7040')))
def roda(x,y,z,r,g=0):
    with em(x,y,z,g):
        a=np.linspace(0,6.283,17);tubo(np.stack([np.cos(a)*r,np.sin(a)*r,0*a],1),[.028]*17,'6b4527',6);bola((0,0,0),.05,'5a3820',1,WOOD);[viga((0,0,0),(np.cos(q)*r,np.sin(q)*r,0),.024,.024,'8a5a34',(0,0,1),seg=1) for q in np.arange(6)*1.047]
with em(14,0,29,.35):
    for s in(-1,1):roda(-.12,.24,.33*s,.24);viga((-.48,.34,.25*s),(.95,.20,.16*s),.05,.05,CARV)
    for k in range(6):viga((-.46+.15*k,.36,-.26),(-.46+.15*k,.36,.26),.14,.03,'9a6a3a',seg=1)
    for s in(-1,1):
        for k in(0,1):viga((-.52,.44+.11*k,.26*s),(.34,.44+.11*k,.26*s),.025,.09,'8a5a34',seg=2);
        for x in(-.48,.30):viga((x,.34,.28*s),(x,.62,.28*s),.04,.04,CARV,(0,0,1),seg=1)
    feno((-.10,.46,0),(.34,.26,.22),620);tubo([(.72,0,.42),(.72,.10,.42),(.72,.2,.42)],[.10,.12,.07],'c8b48a',10,can=ROUGH)
with em(21,0,30):
    for k in range(9):a=k/9*6.283;pedra(np.cos(a)*.27,np.sin(a)*.24,.085,y=.02)
    for k in range(5):a=k*1.257+.3;viga((np.cos(a)*.20,.03,np.sin(a)*.18),(-np.cos(a)*.03,.20,-np.sin(a)*.03),.055,.055,'4a3020',seg=1)
    bola((0,.03,0),(.16,.03,.15),'2a2220',1)
    viga((-.42,.09,.36),(.10,.09,.50),.17,.17,'6b4a30',ch=.5);
def barraca(x,z,g,cor):
    with em(x,0,z,g):
        for s in(-1,1):
            e,r=V([s*.44,0,.42]),V([0,.82,.42]);u=V([0,0,-.84]);sv=r-e
            painel(*( (e,u,sv) if np.cross(u,sv)[1]>0 else (e+u,-u,sv)),6,6,cor);painel(*((e,u,sv) if np.cross(u,sv)[1]<0 else (e+u,-u,sv)),4,4,'6a5232')
            viga(e-V([0,0,-.02])+V([0,.0,0]),V([-s*.05,.92,.44]),.035,.035,CARV,(0,0,1));painel((0 if s>0 else -.44,0,.40),(.44,0,0),(0,.02,0),2,1,cor)
        viga((0,.83,.50),(0,.83,-.48),.035,.035,CARV)
barraca(7,19,.3,'c0a060');barraca(9,20,-.35,'a86a4a')
def ruina(x,z):
    for dx,H in((-.32,1.25),(.30,.6)):
        y=0
        while y<H:pedra(x+dx+rng.normal(0,.012),z,.20,(1,.55,1),y=y+.02);y+=.17
    pedra(x+.05,z+.32,.18,(1.4,.6,.9));arbusto(x-.1,z+.3,.5)
ruina(22,20);ruina(39,20)
casa(33,29+FR,2.3,1.7,1.15,0,.95,'6a5a44',parede_c='b8a888',gab=True,ven='5a6a4a',portax=.4,jan=dict(t=[(-.5,.66)],cham=(.8,-1.1)))
# píer e barco
px_r=float(rio(42.));
for k in range(8):viga((px_r-1.35+.155*k,.03,41.72),(px_r-1.35+.155*k,.03,42.28),.140,.045,'9a6f42',ch=.3,var=.18,seg=2)
for x_ in(-1.25,-.72,-.18):
    for s in(-1,1):tubo([(px_r+x_,-.42,42+s*.27),(px_r+x_,.16 if x_<-.3 else .30,42+s*.27)],[.042,.038],CARV,7,tampa=True)
def barco(x,z,g):
    with em(x,-.17,z,g):
        n=11;P=[];m=7
        for i in range(n):
            t=-1+2*i/(n-1);w=.24*(1-abs(t)**2.4)+.012;hh=.17+.10*t*t
            for j in range(m):a=np.pi*(j/(m-1));P.append((-np.cos(a)*w,hh-np.sin(a)**.7*(hh+.03),t*.62))
        P=V(P);I=[q for i in range(n-1) for j in range(m-1) for q in((i*m+j,i*m+j+1,i*m+j+m),(i*m+j+1,i*m+j+m+1,i*m+j+m))];N=nz(np.stack([P[:,0],P[:,1]*0-.15,P[:,2]*.2],1));add(P,N,cv_('8a5a34'),I,'solido',P[:,[2,1]],WOOD);add(P*V([.93,1,.96])+V([0,.012,0]),-N,cv_('6a4428'),V(I)[:,::-1],'solido',P[:,[2,1]],WOOD)
        for s in(0,m-1):L_=P[np.arange(n)*m+s];[viga(L_[i],L_[i+1],.03,.025,'a5743e',seg=1,var=.02) for i in range(n-1)]
        for t in(-.25,.22):viga((-.20,.13,t),(.20,.13,t),.11,.025,'a5743e',seg=1)
        viga((-.10,.17,-.35),(.16,.19,.50),.022,.022,'c09058',seg=1);viga((.16,.19,.50),(.19,.19,.66),.075,.016,'c09058',seg=1)
barco(px_r+.18,42.62,1.35)
for x,z in((12.4,25.2),(13.3,24.7),(12.9,26.0)):feno((x,.0,z),(.36,.42,.34),520)
# ---- mata, moitas, pedras ----
def longe_via(x,z):return le(CAM,V([x]),V([z]))[0]<.05
cont=0;GIGANTE={(20,28),(2,27)}
for y in range(16,48):
    for x in range(0,42):
        if M[y,x]==2 and dist_rio(V([float(x)]),V([float(y)]))[0]>1.25:
            jx,jz=rng.normal(0,.13,2);p=1. if(33<=y and x<=22) else .75;e=rng.uniform(.72,.98)
            if y==47:e*=.62
            viz=[(x+a,y+b) for a in(-1,0,1) for b in(-1,0,1) if 0<=x+a<GW and 0<=y+b<GH and M[y+b,x+a] in(4,6)]
            if viz:e*=.74;c_=np.mean(viz,0);q=V([x,y])-c_;q=q/max(np.linalg.norm(q),.1)*.26;x_,y_=x+q[0],y+q[1]
            else:x_,y_=x,y
            if x==21:e*=.86
            cont+=1
            if (x,y) in GIGANTE:arvore(x,y,1.75,1.5,VERDES[2]);[pedra(x+1.0*np.cos(a),y+.8*np.sin(a),rng.uniform(.10,.2)) for a in(.4,2.3,4.4)];continue
            if y<33 and (x*7+y*13)%9==0 and not viz:  # pedreira musgosa no lugar de uma árvore
                for q in range(4):a=q*1.7+x;pedra(x+(.26*np.cos(a) if q else 0),y+(.24*np.sin(a) if q else 0),(.52 if q==0 else rng.uniform(.18,.30)),(1,.85 if q else 1.15,1))
                arbusto(x+.35,y+.32,.6,['ffffff']);continue
            r_=rng.random();serra=y<24 or x>30
            if r_<(.55 if serra else .22):pinheiro(x_+jx,y_+jz,e,p)
            elif r_>.86 and y<33:arvore(x_+jx,y_+jz,e*.95,p,('8fae3a','d2d868'),'d8d4c8')
            else:arvore(x_+jx,y_+jz,e,p)
pts=[]
for _ in range(4000):  # fora da grade
    x=rng.uniform(X0+.8,-1.) if rng.random()<.45 else rng.uniform(X0+.8,X1-.8);z=rng.uniform(Z0+1,Z1-1)
    if x>-.9 and z<47.8 or dist_rio(V([x]),V([z]))[0]<1.7 or any((x-a)**2+(z-b)**2<2.1 for a,b in pts):continue
    pts.append((x,z));(pinheiro if rng.random()<.35 else arvore)(x,z,rng.uniform(.8,1.1),.62)
    if len(pts)>=125:break
print('árvores',cont,len(pts))
G0=(M==0)|(M==1);
def solto(x,z,f=.55):  # ponto de grama livre, perto de borda
    ix,iz=int(round(x)),int(round(z));return 0<=ix<GW and 0<=iz<GH and G0[iz,ix] and le(CAM,V([x]),V([z]))[0]<.10
# canteiros nas laterais das casas (células ocupadas) e bordas da mata
for x,z in((3.6,37.2),(3.45,36.4),(6.55,36.9),(10.62,36.6),(13.5,36.9),(14.5,36.7),(17.55,36.9),(17.5,36.2),(1.62,43.1),(4.42,42.9),(5.62,42.9),(8.4,42.5),(10.66,43.1),(13.42,42.9),(14.62,42.7),(17.42,43.1)):arbusto(x,z,rng.uniform(.8,1.1),[FLOR[rng.integers(7)] for _ in range(2)])
for x in np.arange(.9,20.6,1.15):
    if all(abs(x-q)>1.2 for q in(10,18)):arbusto(x+rng.normal(0,.2),33.62,rng.uniform(.7,1.2),[FLOR[rng.integers(7)]] if rng.random()<.6 else None)
    arbusto(x+rng.normal(0,.2),46.62,rng.uniform(.6,1.),[FLOR[rng.integers(7)]] if rng.random()<.5 else None)
for z in np.arange(34.2,46.5,1.1):
    arbusto(.55,z,rng.uniform(.8,1.2),[FLOR[rng.integers(7)]] if rng.random()<.6 else None)
    if abs(z-39)>1.3:arbusto(20.55 if z<40.5 or z>44 else 21.0,z,rng.uniform(.7,1.1),[FLOR[rng.integers(7)]] if rng.random()<.6 else None)
for _ in range(290):
    x,z=(rng.uniform(22,41),rng.uniform(17,47)) if rng.random()<.5 else (rng.uniform(.5,29),rng.uniform(17,32.6))
    if solto(x,z) and dist_rio(V([x]),V([z]))[0]>1.35:arbusto(x,z,rng.uniform(.5,1.),[FLOR[rng.integers(7)]] if rng.random()<.4 else None) if rng.random()<.6 else pedra(x,z,rng.uniform(.14,.34))
for _ in range(260):  # juncos, vitórias-régias e pedras do lago
    z=rng.uniform(Z0+1,47);x=float(rio(z))+rng.choice([-1,1])*rng.uniform(.85,1.35) if rng.random()<.7 else rng.uniform(12,41);d_=float(dist_rio(V([x]),V([z]))[0]);k_=rng.random()
    if abs(z-39)<1.1 or abs(z-27)<1.1 or not .55<d_<1.25:continue
    if d_>.92 and k_<.75:
        for _k in range(9):p=V([x+rng.normal(0,.10),-.20,z+rng.normal(0,.08)]);h=rng.uniform(.45,.80);a=rng.random()*3.14;s=V([np.cos(a),0,np.sin(a)])*.016;q=p+V([rng.normal(0,.10),h,rng.normal(0,.08)]);add(V([p-s,p+s,q]),np.tile(V([0,.7,.7]),(3,1)),V([hx('4a6a30')]*2+[hx('9ab854')]),[(0,1,2)],'folha',None,0,V([0,0,h*2.2]),np.tile(p+V([0,.4,0]),(3,1)))
        if k_<.4:q=V([x,.42,z]);tubo([q,q+V([.01,.07,0]),q+V([.012,.14,0])],[.017,.02,.014],'6a4020',6,liso=True);tubo([V([x,-.2,z]),q],[.006,.006],'5a7a34',4,liso=True)
    elif d_<.92 and k_<.55:
        r_=rng.uniform(.08,.14);a=np.linspace(.35,6.0,13)+rng.random()*6;P=np.vstack([[x,-.128,z],np.stack([x+np.cos(a)*r_,0*a-.126,z+np.sin(a)*r_],1)]);add(P,np.tile([0,1.,0],(14,1)),np.vstack([hx('7aa04a'),np.tile(hx('4f8038'),(13,1))]),[(0,i+1,i) for i in range(1,13)],'folha',None,0,np.zeros(14),P+V([0,.08,0]))
        if k_<.22:flores((x,-.10,z),(.03,.03,.03),['f8c0d8'],2,.075)
for _ in range(150):  # margem do rio
    z=rng.uniform(Z0+1,Z1-1);s=rng.choice([-1,1]);x=float(rio(z))+s*rng.uniform(1.2,1.7)
    if abs(z-39)>.9 and abs(z-27)>.9:pedra(x,z,rng.uniform(.10,.30))
for _ in range(26):
    x,z=rng.uniform(1,20),rng.uniform(34,36)
    if solto(x,z):pedra(x,z,rng.uniform(.06,.13))
# baús (nós separados)
def bau(k,aberto):
    TF.append((np.eye(3),np.zeros(3)))
    for s in(1,-1):
        for i in range(3):viga((-.26,.06+.095*i,s*.165),(.26,.06+.095*i,s*.165),.03,.09,'8f5e30',seg=2,k=k)
    for s in(1,-1):
        for i in range(3):viga((s*.262,.06+.095*i,-.16),(s*.262,.06+.095*i,.16),.03,.09,'8a5a2c',seg=1,k=k)
    painel((-.25,.25 if aberto else .30,.15),(.50,0,0),(0,0,-.30),3,2,'e8b83c' if aberto else '5a3a20',ROUGH,k=k)
    if aberto:
        for _ in range(22):bola((rng.uniform(-.2,.2),.26+rng.random()*.03,rng.uniform(-.12,.12)),(.03,.014,.03),'f5c64a',1,k=k)
    with em(0,.31,-.17):
        A=0 if not aberto else -1.75;c,s=np.cos(A),np.sin(A);TF.append((TF[-1][0]@V([[1,0,0],[0,c,-s],[0,s,c]]),TF[-1][1]));n=7
        for i in range(n):a0,a1=np.pi*i/n,np.pi*(i+1)/n;am=(a0+a1)/2;p=lambda a,x:V([x,np.sin(a)*.15,.17-np.cos(a)*.17]);w=np.linalg.norm(p(a0,0)-p(a1,0));m=p(am,0);u=nz(V([0,np.sin(am)*.17,-np.cos(am)*.15]));viga(m-V([.26,0,0]),m+V([.26,0,0]),w*1.02,.03,'a06a36',u,seg=2,k=k)
        for x in(-.18,.18):an_=np.linspace(0,np.pi,9);tubo(np.stack([0*an_+x,np.sin(an_)*.170,.17-np.cos(an_)*.192],1),[.020]*9,'d8a83c',6,can=ROUGH,liso=True,k=k)
        TF.pop()
    for x in(-.18,.18):viga((x,0,.185),(x,.32,.185),.045,.02,'d8a83c',(0,0,1),can=ROUGH,seg=1,k=k)
    caixa((0,.27,.195),(.05,.055,.015),'f0c450',can=ROUGH,seg=1,k=k);TF.pop()
bau('bauF',False);bau('bauA',True);CLAR=[];VELAS=[(20,2.22,42.90)]
