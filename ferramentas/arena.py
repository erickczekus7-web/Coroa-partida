# uso: python3 arena.py REGIAO saida.glb (0 vale, 1 pantano, 2 serra, 3 ermos)
import numpy as np,json,struct,sys,cv2
from numba import njit,prange
R_=int(sys.argv[1]);OUT=sys.argv[2];V=np.array;rng=np.random.default_rng(40+R_)
hx=lambda s:V([int(s[i:i+2],16) for i in(0,2,4)])/255.;ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
@njit(fastmath=True,inline='always')
def ha(x,y,z):
    h=(x*374761393+y*668265263+z*2147483647+1274126177)&0xffffffff;h=((h^(h>>13))*1274126177)&0xffffffff;h=((h^(h>>16))*2246822519)&0xffffffff;return ((h^(h>>13))&0xffffff)/16777215.
@njit(fastmath=True)
def rn(x,y,z):
    X=int(np.floor(x));Y=int(np.floor(y));Z=int(np.floor(z));x-=X;y-=Y;z-=Z;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);s=0.
    for i in range(2):
        for k in range(2):
            for l in range(2):s+=ha(X+i,Y+k,Z+l)*(x if i else 1-x)*(y if k else 1-y)*(z if l else 1-z)
    return s
@njit(parallel=True,fastmath=True)
def fb(p,f,o,oc):
    r=np.empty(len(p))
    for i in prange(len(p)):
        a=.5;s=0.;w=0.;g=f
        for k in range(oc):s+=a*rn(p[i,0]*g+o,p[i,1]*g+o*2,p[i,2]*g+k*7);w+=a;a*=.5;g*=2.03
        r[i]=s/w
    return r
N3=lambda x,z:np.stack([x,z,0*x],-1).reshape(-1,3).astype(float)
n2=lambda x,z,f,o=0.,oc=4:fb(N3(x,z),f,float(o),oc).reshape(np.shape(x))
B=[dict(g=('5f8f33','3f6b26','a9b84e'),d=('b18c5c','8a673f'),p=('a39c8a','6e685c'),musgo='7f9a45',arv='folha',cop=(('5b8f2e','a6c048'),('4b8230','8fb845'),('c98a35','f0c060')),flor=('fff6e0','ffd95a','f59ac0','ffffff'),luz=1.,tint=(1,1,1)),
 dict(g=('46633a','2b4730','7d8b3c'),d=('5d4e36','3c3426'),p=('6f7a68','454f48'),musgo='5f8a3c',arv='pant',cop=(('2f5a3c','6f9450'),('3a5f38','7f9444')),flor=('d6ff7a','9dffd8','e8ffb0'),luz=.9,tint=(.95,1.03,.98)),
 dict(g=('9a9078','776e5c','b8ac8c'),d=('8b7f68','665c4c'),p=('a8a294','6b665e'),musgo='8a8f55',arv='pinho',cop=(('2f5a3a','5f8a4e'),('385f36','78934c')),flor=('ffd9a0','9fd8ff','e8f4ff'),luz=1.,tint=(1.02,1,.97)),
 dict(g=('6a5080','432f5c','9a78ae'),d=('4b3f58','30283e'),p=('8a83a0','50496a'),musgo='7a5c96',arv='seca',cop=(('6b3f8a','b06ab8'),('54357a','9a5ab0')),flor=('cbb6e8','ff9a70','b080ff'),luz=.92,tint=(.95,.94,1.08))][R_]
SOL=nz(V([-1.5,3,2.5]));X0,X1,Z0,Z1=-22.,22.,-20.,14.
dentro=lambda x,z:np.hypot(x/7.0,z/5.25)   # <1 = área de luta
def alt(x,z):
    d=dentro(x,z);h=ss(1.0,1.9,d)*(.35+1.5*n2(x,z,.16,3.)*ss(1.1,2.4,d));h=np.where(z>0,h*.45,h);return h+ss(1.02,1.3,d)*.12*n2(x,z,.9,8.)
OBJ=[] # sombras: (x,z,raio,altura)
PT={'folha':[], 'capim':[], 'solido':[]}
def add(k,P,C,I,w=None):
    c=np.c_[np.clip(C,0,1),1-(w if w is not None else np.zeros(len(P)))];PT[k].append((P,c,I))
def luzir(n,ao=1,amb=.46):
    l=np.clip(n@SOL,0,1);ceu=.5+.5*n[:,1];q=(amb*(.55+.45*ceu)+.72*l)*ao;q=V(q)[:,None];return q*(V([1.05,1.,.90])*np.clip(l,0,1)[:,None]+V([.90,.96,1.12])*(1-np.clip(l,0,1))[:,None])
def tubo(pts,rs,cor,nv=9,k='solido',vento=0):
    pts=V(pts,float);n=len(pts);t=nz(np.gradient(pts,axis=0));a=nz(np.cross(t,V([.31,.2,.93])));b=np.cross(t,a);ph=np.arange(nv)/nv*2*np.pi
    nn=np.cos(ph)[None,:,None]*a[:,None]+np.sin(ph)[None,:,None]*b[:,None];P=pts[:,None]+nn*V(rs)[:,None,None];P=P.reshape(-1,3);nn=nn.reshape(-1,3);i=np.arange(n-1)[:,None]*nv+np.arange(nv);j=np.arange(n-1)[:,None]*nv+(np.arange(nv)+1)%nv
    I=np.concatenate([np.stack([i,i+nv,j],-1).reshape(-1,3),np.stack([j,i+nv,j+nv],-1).reshape(-1,3)]);g=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);
    if (g*nn[I[:,0]]).sum()<0:I=I[:,::-1]
    c=hx(cor)*(.62+.75*fb(P*V([1,.35,1]),9.,2.,3))[:,None];y=(P[:,1]-pts[:,1].min());add(k,P,c*luzir(nn,.65+.35*ss(0,.5,y)),I)
def ico(n):
    t=(1+5**.5)/2;v=nz(V([[-1,t,0],[1,t,0],[-1,-t,0],[1,-t,0],[0,-1,t],[0,1,t],[0,-1,-t],[0,1,-t],[t,0,-1],[t,0,1],[-t,0,-1],[-t,0,1]],float));f=V([[0,11,5],[0,5,1],[0,1,7],[0,7,10],[0,10,11],[1,5,9],[5,11,4],[11,10,2],[10,7,6],[7,1,8],[3,9,4],[3,4,2],[3,2,6],[3,6,8],[3,8,9],[4,9,5],[2,4,11],[6,2,10],[8,6,7],[9,8,1]])
    for _ in range(n):
        e=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1);u,inv=np.unique(e,axis=0,return_inverse=True);inv=inv.ravel();m=nz(v[u].mean(1));o=len(v);v=np.vstack([v,m]);a,b,c=inv.reshape(3,-1)+o;f=np.concatenate([np.stack([f[:,0],a,c],1),np.stack([f[:,1],b,a],1),np.stack([f[:,2],c,b],1),np.stack([a,b,c],1)])
    return v,f
IV3,IF3=ico(3);IV2,IF2=ico(2);IV,IF=IV2,IF2
def pedra(x,z,r,esc=(1,.75,1),cor=None,musgo=True,y=None):
    IV,IF=(IV3,IF3) if r>.5 else (IV2,IF2);q=IV.copy();o=rng.random(3)*50
    for _ in range(9):  # cortes planos = facetas
        n=nz(rng.normal(size=3));d=rng.uniform(.62,.9);h=q@n;q-=np.maximum(h-d,0)[:,None]*n
    q*=(.86+.32*fb(IV+o,2.2,1.,3))[:,None];q*=V(esc)*rng.uniform(.85,1.15,3);a=rng.random()*6.28;c,s=np.cos(a),np.sin(a);q=q@V([[c,0,s],[0,1,0],[-s,0,c]]);P=q*r
    g=np.cross(P[IF[:,1]]-P[IF[:,0]],P[IF[:,2]]-P[IF[:,0]]);n=np.zeros_like(P);[np.add.at(n,IF[:,k],g) for k in range(3)];n=nz(n);y0=(alt(V([x]),V([z]))[0] if y is None else y)-.12*r;t=fb(P+o,5./max(r,.25)**.5,2.,4);cc=hx(B['p'][1])*(1-t)[:,None]+hx(cor or B['p'][0])*t[:,None];cc=cc*(.8+.4*fb(P+o,24.,5.,2))[:,None]
    ra=ss(.52,.47,np.abs(fb(P+o,3.,9.,3)-.5)*8+.3)*.25;cc*=(1-ra)[:,None]
    if musgo:w=(ss(.55,.9,n[:,1])*ss(.42,.58,fb(P+o,6.,4.,3)))[:,None]*.85;cc=cc*(1-w)+hx(B['musgo'])*w
    P=P+V([x,y0,z]);add('solido',P,cc*luzir(n,.5+.5*ss(-.05,.6*r,P[:,1]-y0)),IF);OBJ.append((x,z,r*.95,r*esc[1]*1.3))
def copa(c,r,cores,n,tam,ce,vento=.5):
    """nuvem de folhas num elipsoide"""
    d=nz(rng.normal(size=(n,3)));d[:,1]=np.where(d[:,1]<-.35,-d[:,1],d[:,1]);ra=rng.uniform(.72,1.03,n);r=V(r,float);p=c+d*r*ra[:,None];nn=nz(d/r+nz(rng.normal(size=(n,3)))*.42/r.mean())
    a=nz(np.cross(nn,rng.normal(size=(n,3))));b=np.cross(nn,a);s=tam*rng.uniform(.7,1.3,n)[:,None];P=np.stack([p-a*s*.5,p+b*s*.32,p+a*s*.62,p-b*s*.32],1)+nn[:,None]*0;P[:,0]-=nn*s*.12;P[:,2]-=nn*s*.18
    t=np.clip(.5+.5*d[:,1]+rng.normal(0,.22,n)+.7*(fb(p,2.6,3.,2)-.5),0,1);cc=hx(cores[0])*(1-t)[:,None]+hx(cores[1])*t[:,None];ao=ss(.66,1.0,ra)*.45+.55;ao=ao*(.6+.4*ss(-1.2,.7,(p[:,1]-ce[1])/r[1]));n3=nz(d/r);cc=cc*luzir(n3,ao,.52)*(.9+.2*rng.random(n))[:,None]
    C=np.repeat(cc[:,None],4,1)*V([.88,1,1.12,1])[None,:,None];i=np.arange(n)[:,None]*4;add('folha',P.reshape(-1,3),C.reshape(-1,3),np.concatenate([i+V([[0,1,2]]),i+V([[0,2,3]])],1).reshape(-1,3),np.full(n*4,vento))
def arvore(x,z,e=1.):
    y=alt(V([x]),V([z]))[0];b=V([x,y,z]);k=B['arv'];co=B['cop'][rng.choice(len(B['cop']),p=(None if len(B['cop'])==2 else [.44,.4,.16]))];inc=rng.normal(0,.12,2)
    if k=='folha' or k=='pant':
        H=rng.uniform(1.5,2.1)*e;pts=[b+V([inc[0]*t*t*2,H*t-.1,inc[1]*t*t*2]) for t in np.linspace(0,1,8)];tubo(pts,[.26*e*(1.5-.8*min(1,t*3) if t<.33 else .7-.3*(t-.33)) for t in np.linspace(0,1,8)],'6b4a30' if k=='folha' else '4c4636');top=pts[-1]
        for _ in range(4):a=rng.random()*6.28;tubo([b+V([0,.1,0]),b+V([np.cos(a)*.3,.02,np.sin(a)*.3])*e,b+V([np.cos(a)*.62,-.08,np.sin(a)*.62])*e],[.11*e,.07*e,.02],'5f4229',6)
        ce=top+V([0,.35*e,0])
        for q in range(6):a=q/6*6.28+rng.random();o=V([np.cos(a)*.72,rng.uniform(-.25,.35),np.sin(a)*.72])*e*(q>0);copa(ce+o,V([.82,.62,.82])*e*rng.uniform(.8,1.1),co,320,.28*e,ce)
        if k=='pant':  # cipós
            for _ in range(9):a=rng.random()*6.28;p=ce+V([np.cos(a)*1.2,-.2,np.sin(a)*1.2])*e;tubo([p,p-V([0,.5,0]),p-V([.03,rng.uniform(.8,1.3),0])],[.02,.018,.006],'5f7a3c',4)
        OBJ.append((x,z,1.35*e,H+.4))
    elif k=='pinho':
        H=rng.uniform(2.6,3.6)*e;tubo([b-V([0,.1,0]),b+V([0,H*.5,0]),b+V([0,H,0])],[.17*e,.1*e,.02],'5a4030',7);ce=b+V([0,H*.5,0]);L=9
        for q in range(L):
            u=q/(L-1);yy=.45*e+(H-.45*e)*u;r=(1.05*(1-u)+.10)*e;n=int(260*(1-u)+40);a=rng.random(n)*6.28;ra=r*rng.uniform(.25,1,n)**.6;p=b+np.stack([np.cos(a)*ra,yy-.32*ra+rng.normal(0,.05,n),np.sin(a)*ra],1);dr=nz(np.stack([np.cos(a),-.35+0*a,np.sin(a)],1));sd=np.stack([-np.sin(a),0*a,np.cos(a)],1);s=.26*e*rng.uniform(.7,1.2,n)[:,None]
            P=np.stack([p-sd*s*.32,p+sd*s*.32,p+dr*s],1);t=np.clip(ra/r*.8+rng.normal(0,.2,n),0,1);c=hx(co[0])*(1-t)[:,None]+hx(co[1])*t[:,None];nn=nz(np.stack([np.cos(a)*.7,.75+0*a,np.sin(a)*.7],1));c=c*luzir(nn,.45+.55*ra/r,.5);i=np.arange(n)[:,None]*3;add('folha',P.reshape(-1,3),(np.repeat(c[:,None],3,1)*V([.8,.8,1.2])[None,:,None]).reshape(-1,3),i+V([[0,1,2]]),np.full(n*3,.25*u))
        OBJ.append((x,z,.95*e,H*.5))
    else:
        def ramo(p,d,L,r,n):
            q=[p];[q.append(q[-1]+nz(d+rng.normal(0,.28,3))*L/4) for _ in range(4)];tubo(q,np.linspace(r,r*.5,5),'5c4a66',6)
            if n:[ramo(q[-1 if k else 3],nz(d+rng.normal(0,.62,3)+V([0,.12,0])),L*.68,r*.5,n-1) for k in range(3 if n>1 else 2)]
            elif rng.random()<.5:copa(q[-1],V([.26,.2,.26])*e,co,46,.15*e,q[-1])
        ramo(b-V([0,.1,0]),V([inc[0],1,inc[1]]),1.4*e,.2*e,3);OBJ.append((x,z,.9*e,1.6))
def arbusto(x,z,e):y=alt(V([x]),V([z]))[0];c=V([x,y+.16*e,z]);co=B['cop'][rng.integers(2)];[copa(c+V([rng.normal(0,.22),rng.uniform(-.03,.1),rng.normal(0,.2)])*e,V([.36,.29,.36])*e,co,150,.15*e,c,.35) for _ in range(3)];OBJ.append((x,z,.5*e,.35*e))
def coluna(x,z,H,r=.3,queda=False):
    y=alt(V([x]),V([z]))[0];n=22;t=np.linspace(0,1,n);a=rng.random()*6.28
    pts=[V([x,y+H*u-.05,z]) if not queda else V([x+np.cos(a)*H*(u-.5),y+r*.85,z+np.sin(a)*H*(u-.5)]) for u in t];rs=[r*(1.25 if u<.08 else 1+.03*np.sin(u*30)-.08*u) for u in t];rs[-1]=.001;pts[-1]=pts[-2]+(pts[-2]-pts[-3])*.05;tubo(pts,rs,B['p'][0],14);pedra(x,z,r*1.7,(1,.35,1),y=y);OBJ.append((x,z,r*1.1,H*.6))
def cristal(x,z,cor):
    y=alt(V([x]),V([z]))[0]
    for _ in range(5):
        d=nz(rng.normal(0,.38,3)*V([1,0,1])+V([0,1,0]));L=rng.uniform(.3,.85);b=V([x,y-.05,z])+rng.normal(0,.13,3)*V([1,0,1]);r=L*.17;a=nz(np.cross(d,V([.3,.1,.9])));c=np.cross(d,a);ph=np.arange(6)/6*6.283;an=np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*c;P=[];C=[]
        for i in range(6):
            j=(i+1)%6;n=nz(an[i]+an[j]);k=.55+.6*max(0,n@SOL)+.12*rng.random();P+=[b+an[i]*r*.8,b+an[j]*r*.8,b+d*L*.72+an[j]*r,b+d*L*.72+an[i]*r,b+d*L*.72+an[i]*r,b+d*L*.72+an[j]*r,b+d*L];C+=[hx(cor)*k*.6]*2+[hx(cor)*k*1.05]*2+[hx(cor)*k*1.25]*2+[hx(cor)*.4+.6]
        q=np.arange(6)[:,None]*7;add('solido',V(P),V(C),np.concatenate([q+V([[0,2,1]]),q+V([[0,3,2]]),q+V([[4,6,5]])]))
def cogu(x,z,e,cor):
    y=alt(V([x]),V([z]))[0];tubo([V([x,y-.03,z]),V([x+.01,y+.16*e,z]),V([x,y+.3*e,z])],[.05*e,.04*e,.035*e],'e6dcc0',7);h=IV[:,1]>-.12;P=IV*V([.2,.15,.2])*e;P[:,1]=np.maximum(P[:,1],-.02*e);t=ss(.6,.68,fb(IV,3.2,x,1));c=hx(cor)*(1-t)[:,None]+V([1,1,.92])*t[:,None];add('solido',P+V([x,y+.3*e,z]),c*(.55+.55*ss(-.1,.9,IV[:,1]))[:,None],IF)
# ---- distribuição ----
def anel(n,d0,d1,f,frente,sep):
    o=[];t=0
    while len(o)<n and t<4000:
        t+=1;x=rng.uniform(-19,19);z=rng.uniform(-15,11);d=dentro(x,z)
        if d0<d<d1 and frente(x,z) and all((x-a)**2+(z-b)**2>sep*sep for a,b in o):o.append((x,z));f(x,z)
tras=lambda x,z:z<1.5 or abs(x)>12.5 and z<4;tudo=lambda x,z:True;Q=[1,1,.6,.8][R_]
anel(int(30*Q),1.17,2.8,lambda x,z:arvore(x,z,rng.uniform(.85,1.2)),tras,1.7)
anel(int(26 if R_!=2 else 8),1.10,2.2,lambda x,z:arbusto(x,z,rng.uniform(.7,1.25)),tudo,1.1)
anel(20 if R_!=2 else 40,1.06,2.3,lambda x,z:pedra(x,z,rng.uniform(.2,.62)*(1.5 if R_==2 and z<0 else 1)),tudo,.9)
for a in np.linspace(0,2*np.pi,15)[:-1]+.2:  # marcos baixos na borda da arena
    x,z=np.cos(a)*7.3,np.sin(a)*5.55;pedra(x,z,rng.uniform(.2,.34),(1,.8,1))
if R_ in(0,3):[coluna(*c) for c in((-7.6,-3.6,1.5),(-4.9,-5.7,2.1),(5.2,-5.6,1.2),(7.8,-3.3,1.9),(0.2,-6.2,.9,.34))];coluna(-2.6,-6.4,1.7,.3,True)
if R_ in(2,3):[cristal(x,z,c) for x,z,c in((-7.6,-2,'7fd8ff'),(7.8,-1.2,'ffb84a'),(-4,-5.7,'7fd8ff'),(3.4,-5.9,'7fd8ff'),(7.4,3.2,'ffb84a'),(-7.4,3.,'7fd8ff'))] if R_==2 else [cristal(x,z,'b070ff') for x,z in((-7.7,-1.2),(7.8,.8),(2.8,-5.9),(-6.6,4.1))]
if R_==1:anel(26,1.04,1.7,lambda x,z:cogu(x,z,rng.uniform(.7,1.7),('c7e86a','7fe0c0','d88a5a')[rng.integers(3)]),tudo,.7)
# ---- chão ----
lagos=[(-6.2,6.4,2.0),(9.4,.6,1.9),(-9.8,-2.4,2.0),(4.2,7.6,1.9)] if R_==1 else []
agua=lambda x,z:np.max([ss(.12,-.10,np.hypot((x-a)/1.25,z-b)/r-1+.25*(n2(x,z,.9,5.)-.5)) for a,b,r in lagos],0) if lagos else 0*x
def terra(x,z):
    d=dentro(x,z);n=n2(x,z,.55,11.);t=ss(.9,.45,d+.5*(n-.5));cam=ss(1.0,.35,np.abs(z-.5-.9*np.sin(x*.28))/ (1.1+.5*n));return np.clip(np.maximum(t*.85*ss(.42,.66,n+.26*(1-d)),cam*ss(.8,1.15,d)),0,1)
T=2048;gx,gz=np.meshgrid(X0+(np.arange(T)+.5)/T*(X1-X0),Z0+(np.arange(T)+.5)/T*(Z1-Z0));a=n2(gx,gz,.35,1.);b=n2(gx,gz,1.7,2.);c=n2(gx,gz,7.,3.,3);mix=lambda A,k,w:A*(1-w[...,None])+hx(k)*w[...,None]
G=np.tile(hx(B['g'][0]),(T,T,1));G=mix(G,B['g'][1],ss(.42,.68,a)*.75);G=mix(G,B['g'][2],ss(.50,.75,b)*.55);tr=terra(gx,gz);tr2=ss(.3,.7,tr+.7*(c-.5));D_=np.tile(hx(B['d'][0]),(T,T,1));D_=mix(D_,B['d'][1],ss(.4,.7,b)*.8);G=G*(1-tr2[...,None])+D_*tr2[...,None];G*=(.80+.40*c)[...,None]
# círculo de duelo: lajes gastas
r=np.hypot(gx,gz);th=np.arctan2(gz,gx)
for ri,ro,nl in((2.15,2.75,26),(1.05,1.5,14),(0,.55,1)):
    u=(th/(2*np.pi)*nl)%1;k=np.floor(th/(2*np.pi)*nl);jx=np.minimum(u,1-u)*2*np.pi*np.maximum(r,.3)/nl if nl>1 else 9+0*r;jr=np.minimum(r-ri if ri else 9,ro-r);e=np.minimum(jx,jr)+.05*(c-.5);l=ss(.015,.05,e);var=((k*127.1+ri*31)%1.7)/1.7
    some=ss(.36,.50,n2(gx,gz,.8,30.)+.10*var);st=hx(B['p'][0])*(.72+.3*var+.45*(c-.5))[...,None];st=st*(1+.25*ss(.10,.05,e)*ss(.02,.05,e))[...,None];w=(l*some)[...,None];G=G*(1-w*.92)+st*w*.92;junta=(ss(-.03,.0,jr)*(1-l)*some)[...,None];G*=1-.42*junta
for lz in(1.82,):  # runas
    k=((th/(2*np.pi)*48)%1);G=mix(G,B['p'][1],ss(.05,.03,np.abs(r-lz))*ss(.3,.35,n2(gx,gz,1.2,60.))*(k<.6)*.6)
if lagos:
    w=agua(gx,gz);G=mix(G,'3c3426',ss(.0,.5,w)*.8);ag=hx('1f423c')*(1-.6*c)[...,None]+hx('6fa08a')*(.6*ss(.55,.8,n2(gx*.6,gz*2.2,1.4,70.))[...,None]+.12);w=ss(.5,.62,w)[...,None];G=G*(1-w)+ag*w
# sombra projetada + oclusão de cada objeto
som=np.zeros((T,T),'f4');oc=np.zeros((T,T),'f4');px=T/(X1-X0);pz=T/(Z1-Z0);dx,dz=-SOL[0]/SOL[1],-SOL[2]/SOL[1]
for x,z,ra,h in OBJ:
    for q in np.linspace(.35,1.25,5):cv2.ellipse(som,(int((x+dx*h*q-X0)*px),int((z+dz*h*q-Z0)*pz)),(int(ra*(1.05-.35*abs(q-.8))*px),int(ra*(1.05-.35*abs(q-.8))*pz)),0,0,360,1.,-1,cv2.LINE_AA)
    cv2.ellipse(oc,(int((x-X0)*px),int((z-Z0)*pz)),(int(ra*.7*px),int(ra*.7*pz)),0,0,360,1.,-1,cv2.LINE_AA)
wx=((c-.5)*34).astype('f4');wz=((b-.5)*46).astype('f4');yy,xx=np.mgrid[0:T,0:T].astype('f4');som=cv2.remap(som,xx+wx,yy+wz,cv2.INTER_LINEAR);som=cv2.GaussianBlur(som,(0,0),4);oc=cv2.GaussianBlur(oc,(0,0),16)
G*=(1-.50*som)[...,None]*V([1,1.02,1.12])**som[...,None];G*=(1-.35*oc)[...,None];G*=(1.10-.18*ss(1.0,2.4,dentro(gx,gz)))[...,None]*V(B['tint']);G=G*V([1.06,1.0,.93])*1.10;lu=G.mean(-1,keepdims=True);G=np.clip(lu+(G-lu)*1.14,0,1)
# ladrilho de detalhe: R=capim, G=terra
S=512;p=np.arange(S)/S;u,v=np.meshgrid(p,p);per=lambda f,o:cv2.normalize(sum(np.real(np.fft.ifft2(np.fft.fft2(rng.normal(size=(S,S)))*np.exp(-((np.hypot(np.fft.fftfreq(S)[:,None]*S*(1 if o==0 else .35),np.fft.fftfreq(S)[None]*S)-g)/(g*.5))**2)))/(1+i) for i,g in enumerate(f)),None,0,1,cv2.NORM_MINMAX)
cap=per((60,30,110),1);ter=per((18,45,120),0);grao=np.zeros((S,S),'f4')
for _ in range(420):
    cx,cy=rng.integers(0,S,2);rr=int(rng.integers(2,8))
    for ox in(-S,0,S):
        for oy in(-S,0,S):cv2.ellipse(grao,(int(cx+ox),int(cy+oy)),(rr,max(1,int(rr*.7))),rng.integers(180),0,360,float(rng.uniform(.4,1)),-1,cv2.LINE_AA)
eq=lambda q,k:np.clip(.5+(q-q.mean())/q.std()*k,0,1);det=np.stack([0*cap,eq(ter,.085)+.18*(grao-cv2.GaussianBlur(grao,(0,0),3)),eq(cap,.105)],-1)
# malha do chão
nx,nzz=121,95;mx,mz=np.meshgrid(np.linspace(X0,X1,nx),np.linspace(Z0,Z1,nzz));my=alt(mx,mz)-(agua(mx,mz)*.12 if lagos else 0);P=np.stack([mx,my,mz],-1).reshape(-1,3);i=np.arange(nx*nzz).reshape(nzz,nx);A_,B_,C_,E_=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel();I=np.concatenate([np.stack([A_,E_,B_],1),np.stack([B_,E_,C_],1)])
uv=np.stack([(P[:,0]-X0)/(X1-X0),(P[:,2]-Z0)/(Z1-Z0)],1);ny=nz(np.stack([-np.gradient(my,axis=1)/(X1-X0)*nx,np.ones_like(my),-np.gradient(my,axis=0)/(Z1-Z0)*nzz],-1)).reshape(-1,3);lv=np.clip(.62+.45*(ny@SOL)/SOL[1]*.9,.3,1.25)[:,None]/1.03*np.ones(3);tm=np.maximum(terra(P[:,0],P[:,2]),(r_:=np.hypot(P[:,0],P[:,2]),(r_<2.8)*.9)[1])
CH=dict(P=P,C=np.c_[np.clip(lv/1.4,0,1),tm],UV=uv,I=I)
# ---- capim e flores ----
def corchao(x,z):ix=np.clip(((x-X0)*px).astype(int),0,T-1);iz=np.clip(((z-Z0)*pz).astype(int),0,T-1);return G2[iz,ix]
G2=cv2.GaussianBlur(G.astype('f4'),(0,0),3)
def capim(n,dens,h0,h1):
    x=rng.uniform(-18,18,n*4);z=rng.uniform(-14,10.5,n*4);d=dentro(x,z);p=dens(x,z,d)*(1-.93*ss(.15,.45,terra(x,z)))*(1-ss(.0,.2,agua(x,z)) if lagos else 1)*(np.hypot(x,z)>2.8);k=rng.random(n*4)<p;x,z=x[k][:n],z[k][:n];n=len(x);y=alt(x,z);m=5;x=(x[:,None]+rng.normal(0,.045,(n,m))).ravel();z=(z[:,None]+rng.normal(0,.045,(n,m))).ravel();y=np.repeat(y,m);n*=m
    h=rng.uniform(h0,h1,n)*(.6+.8*n2(x,z,.8,50.));a=rng.random(n)*6.28;w=.016+.012*rng.random(n);s=np.stack([np.cos(a),0*a,np.sin(a)],1)*w[:,None];l=np.stack([rng.normal(0,.38,n),0*a+1,rng.normal(0,.38,n)],1)*h[:,None];b=np.stack([x,y-.01,z],1)
    P=np.stack([b-s,b+s,b+l],1);c=corchao(x,z).astype(float)*rng.uniform(.88,1.12,n)[:,None];C=np.stack([c*.80,c*.80,np.clip(c*1.38+hx(B['g'][2])*.16,0,1)],1);i=np.arange(n)[:,None]*3;add('capim',P.reshape(-1,3),C.reshape(-1,3),i+V([[0,1,2]]),np.tile([0,0,1.],n)*np.repeat(h,3)*4)
capim(int(9000*(.3 if R_==2 else 1)),lambda x,z,d:np.where(d<1,.55,ss(2.3,1.2,d)),.08,.18);capim(int(3600*(.35 if R_==2 else 1)),lambda x,z,d:ss(.95,1.1,d)*ss(2.0,1.5,d)*ss(.45,.6,n2(x,z,.7,90.)),.18,.38)
nf=520 if R_!=2 else 160;x=rng.uniform(-15,15,nf*6);z=rng.uniform(-10,10,nf*6);k=(rng.random(nf*6)<ss(.52,.72,n2(x,z,.6,77.))*(terra(x,z)<.25)*np.where(dentro(x,z)<1,.6,1))&(np.hypot(x,z)>2.9)&(dentro(x,z)<1.9);x,z=x[k][:nf],z[k][:nf]
for a,b in zip(x,z):
    y=alt(V([a]),V([b]))[0];h=rng.uniform(.10,.24);cc=hx(B['flor'][int(n2(V([a]),V([b]),.5,13.)[0]*17)%len(B['flor'])]);s=rng.uniform(.035,.06);c0=V([a,y+h,b]);P=[c0+V([0,.012,0])];C=[hx('ffc845')]
    for q in range(10):t=q/10*6.283;P.append(c0+V([np.cos(t),.25*(q%2),np.sin(t)])*s*(1 if q%2 else .45));C.append(cc*(1.0 if q%2 else .82))
    I=[[0,1+(q+1)%10,1+q] for q in range(10)];P+=[V([a-.006,y,b]),V([a+.006,y,b]),c0];C+=[hx(B['g'][1])]*3;I.append([11,12,13]);add('capim',V(P),V(C),V(I),V([h*3]*11+[0,0,h*3]))
# ---- grava ----
bufs=[];bv=[];ac=[]
def pb(x,al=None,st=0):o=sum(map(len,bufs));x+=b'\0'*(-len(x)%4);bufs.append(x);v=dict(buffer=0,byteOffset=o,byteLength=len(x));al and v.update(target=al);bv.append(v);return len(bv)-1
def pa(x,ct,tp,nm=False,mm=False,al=34962):
    a=dict(bufferView=pb(x.tobytes(),al),componentType=ct,count=len(x) if x.ndim>1 else x.size,type=tp);nm and a.update(normalized=True);mm and a.update(min=x.min(0).tolist(),max=x.max(0).tolist());ac.append(a);return len(ac)-1
ps=[]
def prim(P,C,I,m,UV=None):
    A=dict(POSITION=pa(P.astype('<f4'),5126,'VEC3',mm=True),COLOR_0=pa((np.clip(C,0,1)*255+.5).astype('u1'),5121,'VEC4',True))
    if UV is not None:A['TEXCOORD_0']=pa(UV.astype('<f4'),5126,'VEC2')
    ps.append(dict(attributes=A,indices=pa(I.ravel().astype('<u4' if len(P)>65535 else '<u2'),5125 if len(P)>65535 else 5123,'SCALAR',al=34963),material=m))
tri=[0,0,0,0];CX,CZ=5.5,4.25
def blocos(P,C,I,m,UV=None,junta=1):
    ce=P[I].mean(1);k=np.floor((ce[:,0]-X0)/CX).astype(int)*100+np.floor((ce[:,2]-Z0)/CZ).astype(int);n=len(I)//junta
    if junta>1:k=np.repeat(k.reshape(n,junta)[:,0],junta)
    for q in np.unique(k):
        t=I[k==q]
        if junta>1:t=t.reshape(-1,junta,3)[rng.permutation(len(t)//junta)].reshape(-1,3)
        u,inv=np.unique(t.ravel(),return_inverse=True);
        # ordem dos vértices = ordem de uso (melhor cache)
        pr=np.full(len(u),1<<30);np.minimum.at(pr,inv.ravel(),np.arange(inv.size));o=np.argsort(pr);rk=np.empty(len(u),int);rk[o]=np.arange(len(u));prim(P[u[o]],C[u[o]],rk[inv].reshape(-1,3),m,None if UV is None else UV[u[o]])
    tri[m]+=len(I)
blocos(CH['P'],CH['C'],CH['I'],0,CH['UV'])
for k,m in(('folha',1),('capim',3),('solido',2)):
    o=0;a=[[],[],[]]
    for P,C,I in PT[k]:a[0].append(P);a[1].append(C);a[2].append(I+o);o+=len(P)
    if o:P,C,I=map(np.concatenate,a);blocos(P,C,I,m)
enc=lambda im,q:cv2.imencode('.jpg',(np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[1,q])[1].tobytes()
ims=[dict(bufferView=pb(x),mimeType='image/jpeg') for x in(enc(G,88),enc(det[...,::-1],88))]
mt=lambda n,**k:dict(name=n,pbrMetallicRoughness=dict(metallicFactor=0,**k))
J=dict(asset=dict(version='2.0',generator='arena.py'),extensionsUsed=['KHR_materials_unlit'],scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0)],meshes=[dict(primitives=ps)],materials=[{**mt('chao',baseColorTexture=dict(index=0)),'emissiveTexture':dict(index=1)},{**mt('folha'),'doubleSided':True},mt('solido'),{**mt('capim'),'doubleSided':True}],textures=[dict(source=0,sampler=0),dict(source=1,sampler=0)],samplers=[dict(magFilter=9729,minFilter=9987)],images=ims,accessors=ac,bufferViews=bv,buffers=[dict(byteLength=sum(map(len,bufs)))]);J.pop('extensionsUsed')
x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y);print(OUT,'tri',tri,'blocos',len(ps),'MB',round((len(x)+len(y))/1e6,2))
cv2.imwrite(OUT+'.png',cv2.resize((G[...,::-1]*255).astype('u1'),(700,700),interpolation=cv2.INTER_AREA))
