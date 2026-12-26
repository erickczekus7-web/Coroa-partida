# ===== esculpe.py: saida.glb .0072 2048 22000 1 | _m .0105 1024 9000 1.5 | _l .0155 1024 2600 2.2 | _b .021 512 1300 3 ; orig.glb = 000_esqueleto.glb
import numpy as np,json,struct,sys,cv2,xatlas,time
from numba import njit,prange
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from comum import *
V=np.array
OUT,VOX,TEX,NPEL,ESPES=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
DET=1 if VOX<.008 else .68 if VOX<.012 else .48;dt=lambda n:n if DET==1 else max(6,int(n*DET)+1)
rng=np.random.default_rng(7);t0=time.time()
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
# ---------- forma ----------
def elip(p,c,r,R=None):
    q=p-V(c,'f4')
    if R is not None:q=q@R.astype('f4')
    r=V(r,'f4');k0=np.linalg.norm(q/r,axis=-1);k1=np.linalg.norm(q/(r*r),axis=-1);return k0*(k0-1)/np.maximum(k1,1e-6)
def caps(p,a,b,ra,rb):
    a,b=V(a,'f4'),V(b,'f4');ba=b-a;h=np.clip(((p-a)@ba)/(ba@ba),0,1);return np.linalg.norm(p-a-h[...,None]*ba,axis=-1)-(ra+(rb-ra)*h)
def un(a,b,k):h=np.maximum(k-np.abs(a-b),0)/k;return np.minimum(a,b)-h*h*k/4
def tira(a,b,k):return -un(-a,b,k)
def rot(ax,g):
    g=np.radians(g);c,s=np.cos(g),np.sin(g);return {'x':V([[1,0,0],[0,c,-s],[0,s,c]]),'y':V([[c,0,s],[0,1,0],[-s,0,c]]),'z':V([[c,-s,0],[s,c,0],[0,0,1]])}[ax]
RO=rot('y',28)@rot('z',-24)@rot('x',-8);OR=V([.112,.812,.345])
RA=rot('y',14)@rot('z',20);OA=V([.0625,.7005,.478]);OLHO=V([.060,.700,.4500]);RO_=.0335
def sdf(p):
    p=p.astype('f4').copy();p[...,0]=np.abs(p[...,0])
    d=elip(p,(0,.475,.13),(.132,.15,.17));d=un(d,elip(p,(0,.462,-.06),(.112,.118,.2)),.09);d=un(d,elip(p,(0,.475,-.22),(.125,.13,.135)),.08)
    d=un(d,caps(p,(0,.53,.18),(0,.655,.31),.122,.112),.08);d=un(d,elip(p,(0,.42,.24),(.075,.10,.07)),.06)
    # pernas da frente
    d=un(d,elip(p,(.108,.43,.165),(.06,.115,.08)),.05);d=un(d,caps(p,(.125,.4,.17),(.152,.235,.182),.058,.045),.04);d=un(d,caps(p,(.152,.235,.182),(.166,.075,.225),.045,.04),.03)
    # de trás
    d=un(d,elip(p,(.105,.39,-.2),(.066,.125,.1),rot('x',-12)),.05);d=un(d,caps(p,(.13,.32,-.165),(.16,.245,-.15),.066,.05),.05);d=un(d,caps(p,(.16,.245,-.15),(.17,.13,-.235),.047,.032),.03);d=un(d,caps(p,(.17,.13,-.235),(.17,.05,-.195),.033,.036),.025)
    for z in(.268,-.165):
        d=un(d,elip(p,(.169,.045,z),(.056,.043,.068)),.03)
        for k,(x,dz) in enumerate(((-.039,-.012),(-.014,.006),(.014,.006),(.039,-.012))):d=un(d,elip(p,(.169+x,.031,z+.052+dz),(.0175,.027,.03)),.010)
    # cabeça
    h=elip(p,(0,.712,.352),(.143,.122,.128));h=un(h,elip(p,(.08,.65,.375),(.066,.062,.075)),.05)
    h=un(h,elip(p,(0,.638,.468),(.062,.046,.066)),.04);h=un(h,elip(p,(.027,.628,.512),(.032,.0265,.032)),.018)
    h=un(h,caps(p,(0,.735,.445),(0,.668,.525),.031,.021),.035)
    h=un(h,elip(p,(.068,.671,.458),(.042,.017,.030)),.025)
    for x,y,z,X,Y,Z in((.020,.722,.489,.100,.757,.437),):h=un(h,caps(p,(x,y,z),(X,Y,Z),.0175,.0145),.022)
    e=V([.112,.812,.345]);or_=elip(p,OR,(.062,.07,.026),RO);h=un(h,or_,.03)
    h=tira(h,elip(p,OR+RO@V([0,.004,.026]),(.044,.052,.026),RO),.012)
    o=elip(p,OA,(.0335,.0215,.05),RA);h=tira(h,o,.006)
    m=elip(p,(0,.586,.496),(.046,.026,.075));h=tira(h,m,.012)
    jw=elip(p,(0,.553,.462),(.046,.022,.072),rot('x',6));jw=un(jw,elip(p,(0,.549,.51),(.027,.019,.022)),.02);jw=tira(jw,elip(p,(0,.577,.475),(.034,.02,.058)),.008)
    h=un(h,jw,.012);return un(d,h,.045)
lo,hi=V([-.27,-.02,-.4]),V([.27,.93,.6]);n=np.ceil((hi-lo)/VOX).astype(int);ax=[lo[i]+np.arange(n[i])*VOX for i in range(3)]
G=np.stack(np.meshgrid(*ax,indexing='ij'),-1).astype('f4');D=np.concatenate([sdf(G[i:i+16]) for i in range(0,len(G),16)]);del G
P,I,_,_=marching_cubes(D,0,spacing=(VOX,)*3);P=(P+lo).astype('f8');P[:,1]=np.maximum(P[:,1],0)
def norm(p,e=.0015):
    g=np.stack([sdf(p+e*V(a))-sdf(p-e*V(a)) for a in np.eye(3)],-1);return nz(g.astype('f8'))
N=norm(P)
a=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);
if (a*N[I[:,0]]).sum()<0:I=I[:,::-1]
# suaviza a malha de volta para a superfície
for _ in range(2):P-=N*sdf(P)[:,None].astype('f8')*.8
print('corpo',len(P),len(I),round(time.time()-t0,1))
# ---------- pele (pesos) ----------
j,B=le('orig.glb');old=prims(j,B);op=old[0]['POSITION'];oj=old[0]['JOINTS_0'];ow=old[0]['WEIGHTS_0']/255.
OW=np.zeros((len(op),15));np.put_along_axis(OW,oj.astype(int),0,1);[np.add.at(OW,(np.arange(len(op)),oj[:,k]),ow[:,k]) for k in range(4)]
KT=cKDTree(op)
def pesos(p):
    d,i=KT.query(p,k=12);w=1/(d+.012)**2;w/=w.sum(1,keepdims=True);W=(OW[i]*w[...,None]).sum(1)
    W[:,2]+=W[:,3];W[:,3]=0;q=ss(.592,.576,p[:,1])*ss(.40,.445,p[:,2])*ss(.09,.06,np.abs(p[:,0]));W*=(1-q)[:,None];W[:,3]=q
    # cabeça rígida, para o rosto não dobrar
    c=ss(.36,.42,p[:,2])*ss(.56,.62,p[:,1]);W[:,:]=W*(1-c)[:,None];W[:,2]+=c*(1-q);W[:,3]+=c*q
    return W/W.sum(1,keepdims=True)
def top4(W):
    o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w/=w.sum(1,keepdims=True);q=np.floor(w*255).astype(int);q[:,0]+=255-q.sum(1);o=np.where(q>0,o,0);return o.astype('u1'),q.astype('u1')
# ---------- pelo: direção, comprimento e cor ----------
def fluxo(p,n):
    ax_=np.abs(p[:,0]);sx=np.sign(p[:,0]);z0=np.zeros(len(p));corpo=np.stack([z0,-.45+z0,-1+z0],1)
    cab=p-V([0,.665,.545]);cab[:,1]-=.03*ss(.68,.6,p[:,1]);cab=nz(cab)
    pern=np.stack([z0,-1+z0,-.12+z0],1);pes=np.stack([z0,-.35+z0,.9+z0],1);peito=np.stack([sx*.12,-1+z0,.1+z0],1)
    k=ss(.27,.36,p[:,2]+.45*(p[:,1]-.6))*ss(.50,.56,p[:,1]);l=ss(.40,.30,p[:,1])*ss(.07,.1,ax_);q=ss(.10,.06,p[:,1]);c=ss(.14,.22,p[:,2])*ss(.60,.54,p[:,1])*ss(.36,.42,p[:,1])
    f=corpo
    for g,w in((peito,c),(pern,l),(pes,q),(cab,k)):f=f*(1-w)[:,None]+g*w[:,None]
    e=orelha(p);s=np.stack([sx*.5,1+z0,-.1+z0],1);f=f*(1-e)[:,None]+s*e[:,None]
    f=f-n*(f*n).sum(1,keepdims=True);return nz(f)
def orelha(p):
    q=p.copy();q[:,0]=np.abs(q[:,0]);return ss(.012,-.004,elip(q,OR,(.066,.074,.034),RO))*ss(.765,.79,q[:,1])
def conc(p):
    q=p.copy();q[:,0]=np.abs(q[:,0]);return ss(.012,.001,elip(q,OR+RO@V([0,.004,.024]),(.044,.052,.027),RO))*ss(.765,.782,q[:,1])
def olhod(p):
    q=p.copy();q[:,0]=np.abs(q[:,0]);return elip(q,OA,(.0335,.0215,.05),RA)
def bocad(p):return elip(p,(0,.582,.49),(.042,.0225,.068))
def ruido(p,s,o=0):return RN(p*s+o)
@njit(parallel=True,fastmath=True)
def RN(p):
    r=np.empty(len(p),np.float32)
    for i in prange(len(p)):r[i]=rn(p[i,0],p[i,1],p[i,2])
    return r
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
def fios(p,f,cel,comp,ns):  # ruído esticado na direção do pelo
    r=np.empty(len(p),np.float32)
    for i in prange(len(p)):
        s=0.;w=0.
        for k in range(ns):
            t=(k/(ns-1)-.5);g=1-abs(t)*1.6;u=t*comp;s+=g*rn((p[i,0]+f[i,0]*u)/cel,(p[i,1]+f[i,1]*u)/cel,(p[i,2]+f[i,2]*u)/cel);w+=g
        r[i]=s/w
    return r
# rosetas espalhadas pelo dorso
am=P[rng.permutation(len(P))];man=[]
ok=(am[:,1]>.2)&(am[:,1]<.95)&~((am[:,2]>.36)&(am[:,1]>.5))
for q in am[ok]:
    rr=.024 if abs(q[0])<.2 and q[1]>.36 and q[2]<.22 else .013
    if len(man)>230:break
    if all((q[0]-m[0])**2+(q[1]-m[1])**2+(q[2]-m[2])**2>(1.18*(rr+m[3]))**2 for m in man):man.append((*q,rr*rng.uniform(.8,1.15)))
man=V(man);MT=cKDTree(man[:,:3])
hx=lambda s:V([int(s[i:i+2],16) for i in(0,2,4)])/255.
def cor(p,n,fl):
    ax_=np.abs(p[:,0]);r1=ruido(p,14.);r2=ruido(p,55.,9.)
    c=np.tile(hx('d98a35'),(len(p),1));mix=lambda c,k,w:c*(1-w)[:,None]+hx(k)*w[:,None]
    c=mix(c,'b2601f',ss(.35,.95,n[:,1])*.6*ss(.4,.5,p[:,1])+.25*ss(.45,.7,r1));c=mix(c,'eaa651',ss(.5,.75,ruido(p,9.,4.))*.5)
    corpo=~((p[:,2]>.34)&(p[:,1]>.52));clar=np.zeros(len(p))
    clar=np.maximum(clar,ss(-.15,-.75,n[:,1])*ss(.30,.38,p[:,1])*(p[:,1]<.56))                         # barriga
    clar=np.maximum(clar,ss(.10,.05,ax_+.03*(r1-.5))*ss(.20,.27,p[:,2])*ss(.605,.56,p[:,1])*ss(.3,.36,p[:,1]))       # peito
    clar=np.maximum(clar,ss(.095,.03,p[:,1]+.03*(r1-.5))*.8)                                       # patas
    cb=ss(.36,.40,p[:,2])*ss(.53,.56,p[:,1]);foc=np.maximum(ss(.66,.632,p[:,1]+.02*(r1-.5)-.25*ax_)*cb,0)
    clar=np.maximum(clar,foc*.95);q=p.copy();q[:,0]=ax_
    clar=np.maximum(clar,ss(.020,.004,np.linalg.norm((q-V([.05,.745,.46]))*V([.8,1.6,1]),axis=1)-.006)*.75*cb)      # sobrancelha clara
    clar=np.maximum(clar,ss(.025,.0,np.linalg.norm((q-V([.115,.635,.40]))*V([1,1,.7]),axis=1)-.03)*.7)               # bochecha
    d,i=MT.query(p+.006*np.stack([ruido(p,60.)-.5,ruido(p,60.,5.)-.5,ruido(p,60.,11.)-.5],1)*2);R_=man[i,3];x=d/R_
    grande=R_>.018;quebra=ss(.30,.48,ruido(p,42.,20.));anel=ss(.42,.56,x)*ss(1.0,.84,x)*quebra;cheio=ss(.95,.7,x)
    w=np.where(grande,anel*.92,cheio*.85)*(1-clar*.85)*corpo*ss(.13,.2,p[:,1])
    c=mix(c,'f3dcb2',clar);c=mix(c,'a85a1e',np.where(grande,ss(.75,.5,x)*.45,0)*(1-clar)*corpo);c=mix(c,'5c2c10',w)
    # riscos da testa e da bochecha
    tst=np.zeros(len(p))
    for x0,y0,z0,dx,dy,dz,L in((.0,.80,.44,0,.8,-.6,.02),(.026,.775,.455,.25,.8,-.5,.022),(.052,.80,.42,.35,.7,-.6,.02),(.022,.83,.40,.1,.5,-.85,.02),(.0,.765,.468,0,.9,-.4,.011),(.105,.70,.43,.6,-.1,-.8,.02),(.118,.67,.41,.6,-.3,-.8,.018),(.085,.775,.41,.5,.5,-.7,.016)):
        e=q-V([x0,y0,z0]);u=nz(V([dx,dy,dz]));t=np.clip(e@u,-L,L);tst=np.maximum(tst,ss(.0075,.004,np.linalg.norm(e-t[:,None]*u,axis=1)+.002*(r2-.5)))
    c=mix(c,'6b3413',tst*.85)
    od=olhod(p);c=mix(c,'2a1208',ss(.0065,.0015,od)*.95*(p[:,2]>.42))
    # lágrima escura do canto do olho ao focinho
    e=q-V([.036,.680,.497]);u=nz(V([-.25,-1,.45]));t=np.clip(e@u,0,.022);c=mix(c,'55280f',ss(.006,.002,np.linalg.norm(e-t[:,None]*u,axis=1))*.7)
    oc=conc(p);c=mix(c,'c98d6a',oc*.9);oe=orelha(p)*(1-oc);c=mix(c,'8a4617',oe*ss(.1,-.5,n[:,2])*.7)
    bd=bocad(p);b=ss(.006,.001,bd)*(p[:,2]>.40);c=mix(c,'2c0f0d',ss(.010,.003,bd)*(p[:,2]>.44)*.55);c=mix(c,'8c2f33',b)
    foc2=ss(.03,.012,np.linalg.norm(q-V([.028,.626,.535]),axis=1));bg=np.zeros(len(p))
    for x0,y0 in((.018,.628),(.03,.633),(.042,.630),(.022,.617),(.036,.619),(.047,.618)):bg=np.maximum(bg,ss(.0032,.0015,np.hypot(ax_-x0,p[:,1]-y0)))
    c=mix(c,'4a2413',bg*(p[:,2]>.49)*(1-b));return np.clip(c,0,1),clar,b,oc
def oclusao(p,n):
    a=np.zeros(len(p))
    for h,w in((.012,.25),(.03,.35),(.07,.4)):a+=w*np.clip(sdf(p+n*h)/h,0,1)
    return .42+.58*np.clip(a*1.15,0,1)
# ---------- textura ----------
at=xatlas.Atlas();at.add_mesh(P.astype('f4'),I.astype('u4'),N.astype('f4'));co=xatlas.ChartOptions();co.max_iterations=1;po=xatlas.PackOptions();po.resolution=TEX;po.padding=4;po.bilinear=True;po.bruteForce=False
at.generate(co,po);vm,fi,uv=at[0];print('atlas',at.width,at.height,at.chart_count,'util',round(at.utilization,2),round(time.time()-t0,1))
uv=uv*V([at.width,at.height])/max(at.width,at.height)
@njit
def rast(uv,fi,T):
    tid=np.full((T,T),-1,np.int32);bc=np.zeros((T,T,3),np.float32)
    for f in range(len(fi)):
        a,b,c=uv[fi[f,0]]*T-.5,uv[fi[f,1]]*T-.5,uv[fi[f,2]]*T-.5;A=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(A)<1e-12:continue
        for y in range(max(0,int(min(a[1],b[1],c[1]))),min(T,int(max(a[1],b[1],c[1]))+2)):
            for x in range(max(0,int(min(a[0],b[0],c[0]))),min(T,int(max(a[0],b[0],c[0]))+2)):
                u=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/A;v=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/A
                if u>=-.02 and v>=-.02 and u+v<=1.02:tid[y,x]=f;bc[y,x,0]=1-u-v;bc[y,x,1]=u;bc[y,x,2]=v
    return tid,bc
tid,bc=rast(uv.astype('f8'),fi.astype('i8'),TEX);M=tid>=0;F_=fi[tid[M]];b_=bc[M].astype('f8');pt=(P[vm][F_]*b_[...,None]).sum(1);nt=nz((N[vm][F_]*b_[...,None]).sum(1));ft=fluxo(pt,nt)
C,cl,bo,oc=cor(pt,nt,ft)
g1=fios(pt,ft,.0070,.042,14);g2=fios(pt,ft,.0030,.026,14);g3=fios(pt,ft,.0014,.014,12);st=lambda g:np.clip((g-g.mean())/(g.std()*2.2),-1,1)
nu=1-np.maximum(bo,oc*.6);alt=(st(g1)*.55+st(g2)*.5+st(g3)*.35)*nu
C=C*(1+(st(g1)*.16+st(g2)*.17+st(g3)*.13)*nu)[:,None]*V([1,1,1])+np.clip(st(g2)*st(g3),0,1)[:,None]*.05*nu[:,None]
C=np.clip(C*oclusao(pt,nt)[:,None]**.8,0,1)
img=np.zeros((TEX,TEX,3),'f4');img[M]=C;H=np.zeros((TEX,TEX),'f4');H[M]=alt
def espalha(im,m):
    m=m.copy();k=np.ones((3,3),'f4')
    for _ in range(8):
        s=cv2.filter2D(im*(m[...,None] if im.ndim==3 else m),-1,k,borderType=cv2.BORDER_CONSTANT);q=cv2.filter2D(m.astype('f4'),-1,k,borderType=cv2.BORDER_CONSTANT);z=(~m.astype(bool))&(q>0);im[z]=(s[z].T/q[z]).T;m[z]=1
    return im,m
img,m2=espalha(img,M.astype('f4'));img[m2==0]=C.mean(0);H,_=espalha(H,M.astype('f4'))
s=1.1*TEX/2048*1.;gx=cv2.Sobel(H,-1,1,0,ksize=3)/8*2;gy=cv2.Sobel(H,-1,0,1,ksize=3)/8*2;nm=nz(np.stack([-gx*s,gy*s,np.ones_like(H)],-1))
enc=lambda im,q:cv2.imencode('.jpg',(np.clip(im,0,1)[...,::-1]*255+.5).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,q])[1].tobytes()
JC=enc(img,90);JN=enc(cv2.resize((nm*.5+.5).astype('f4'),(TEX//2,)*2,interpolation=cv2.INTER_AREA),86);print('texturas KB',len(JC)//1024,len(JN)//1024,round(time.time()-t0,1))
lin=lambda c:np.where(c<=.04045,c/12.92,((np.clip(c,0,1)+.055)/1.055)**2.4)
PR=[]  # primitivas
jj,ww=top4(pesos(P));PR.append(dict(P=P[vm],N=N[vm],UV=uv,J=jj[vm],W=ww[vm],I=fi,mat=0))
# ---------- pelos em geometria ----------
if NPEL:
    ar=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);ce=P[I].mean(1);q=ce.copy();q[:,0]=np.abs(q[:,0])
    cabe=ss(.34,.38,ce[:,2])*ss(.55,.6,ce[:,1]);bj=ss(.05,.0,np.linalg.norm((q-V([.128,.632,.36]))*V([1,1,.8]),axis=1)-.035);pe=ss(.12,.05,q[:,0])*ss(.17,.23,ce[:,2])*ss(.60,.55,ce[:,1])*ss(.33,.38,ce[:,1])
    top=ss(.05,.02,q[:,0])*ss(.80,.83,ce[:,1])*(ce[:,2]>.27);nuca=ss(.12,.2,ce[:,2])*ss(.40,.30,ce[:,2])*ss(.5,.6,ce[:,1])
    L=.017+.0*ar;L=L*(1-.45*ss(.35,.2,ce[:,1]));L=np.where(ce[:,1]<.09,.007,L);L=L*(1-cabe)+.011*cabe;L=np.where((ce[:,2]>.455)&(ce[:,1]>.53),.0055,L)
    cot=ss(.02,-.01,np.abs(ce[:,1]-.22)-.03)*ss(.17,.14,ce[:,2])*(ce[:,2]>.05);bar=ss(-.2,-.7,N[I[:,0]][:,1])*ss(.30,.34,ce[:,1])*(ce[:,2]<.25)*(ce[:,1]<.5)
    L=L+.040*bj+.036*pe*ss(.41,.37,ce[:,2])+.006*pe+.030*top+.014*nuca+.012*cot+.012*bar;oe=orelha(ce);oc_=conc(ce);L=np.where(oe>.3,.011,L);L=np.where(oc_>.5,.020,L)
    dens=ar*(1+1.6*np.maximum(bj,pe)+1.2*cabe+3*top+.8*oe);dens*=(olhod(ce)>.006)|(ce[:,2]<.42);dens*=~((bocad(ce)<.007)&(ce[:,2]>.42));dens*=ce[:,1]>.03
    dens*=np.linalg.norm(ce-V([0,.66,.545]),axis=1)>.022;dens*=np.where(oc_>.5,ss(.0,-.03,(q[:,0]-OR[0]))*.9+.05,1)
    f=rng.choice(len(I),NPEL,p=dens/dens.sum());u=rng.random((NPEL,2));fl=u.sum(1)>1;u[fl]=1-u[fl];p=P[I[f,0]]+(P[I[f,1]]-P[I[f,0]])*u[:,:1]+(P[I[f,2]]-P[I[f,0]])*u[:,1:]
    nn=norm(p);d=fluxo(p,nn);tufo=(rng.random(NPEL)<.4);oo=conc(p)>.5
    # tufos: vizinhos convergem para a mesma mecha
    cen=p[rng.choice(NPEL,NPEL//9,replace=False)];_,ic=cKDTree(cen).query(p);puxa=cen[ic]-p;puxa-=nn*(puxa*nn).sum(1,keepdims=True)
    d=nz(d+rng.normal(0,.16,(NPEL,3)));len_=L[f]*rng.uniform(.7,1.25,NPEL)*np.where(tufo,1.25,1);wd=np.where(tufo,rng.uniform(.0055,.0085,NPEL),rng.uniform(.0022,.0038,NPEL))*ESPES*np.clip(len_/.016,.45,1.5)**.6
    lift=np.where(L[f]>.03,.42,.26)*rng.uniform(.6,1.4,NPEL);d1=nz(d+nn*lift[:,None]);d1[oo]=nz(d1[oo]*.5+V([0,.5,.35])+np.stack([np.sign(p[oo,0])*.6,0*p[oo,0],0*p[oo,0]],1))
    d2=nz(d1+V([0,-.28,0])*np.clip(len_/.03,0,1)[:,None]-nn*.12);sd=nz(np.cross(d1,nn)+rng.normal(0,.25,(NPEL,3)))
    r=p-nn*.0015;mi=r+d1*(len_*.5)[:,None]+puxa*.25;ti=mi+d2*(len_*.55)[:,None]+puxa*.35;w=wd[:,None]*.5
    Q=np.stack([r-sd*w,r+sd*w,mi-sd*w*.8,mi+sd*w*.8,ti],1)
    c,_,_,_=cor(p,nn,d);tom=(1+rng.normal(0,.10,NPEL)+.09*np.sin(ic*12.9898))*oclusao(p,nn)**.7;c=np.where(oo[:,None],hx('ecd2a4'),c)
    cc=np.stack([c*(.70*tom)[:,None]]*2+[c*(.96*tom)[:,None]]*2+[np.clip(c*(1.16*tom)[:,None]+.03,0,1)],1);n1=nz(nn+d1*.12);n2=nz(nn+rng.normal(0,.16,(NPEL,3)));NQ=np.stack([n1,n1,n2,n2,n2],1)
    b=np.arange(NPEL)[:,None]*5;T=np.concatenate([b+V([[0,1,2]]),b+V([[1,3,2]]),b+V([[2,3,4]])]);
    g=np.cross(Q[:,1]-Q[:,0],Q[:,2]-Q[:,0]);iv=(g*nn).sum(1)<0;T=np.where(np.tile(iv,3)[:,None],T[:,::-1],T)
    J,W=top4(pesos(p));PR.append(dict(P=Q.reshape(-1,3),N=NQ.reshape(-1,3),C=lin(cc.reshape(-1,3)),J=np.repeat(J,5,0),W=np.repeat(W,5,0),I=T,mat=1))
# ---------- peças: olhos, nariz, dentes, garras, bigodes, cauda, pulseiras ----------
class Pc:
    def __init__(s):s.L=[]
    def add(s,P,N,C,W,I):s.L.append((P,N,C,W,I))
    def fim(s,mat):
        o=0;A=[[],[],[],[],[]]
        for P,N,C,W,I in s.L:
            for k,x in enumerate((P,N,C,W,I+o)):A[k].append(x)
            o+=len(P)
        P,N,C,W,I=[np.concatenate(x) for x in A];J,W=top4(W);PR.append(dict(P=P,N=N,C=lin(C),J=J,W=W,I=I,mat=mat))
osso=lambda k,n:np.tile(np.eye(15)[k],(n,1))
def grade(f,nu,nv,W,fech=True):
    if DET<.5 or callable(W) or W!=2 or nu!=40:nu,nv=dt(nu),dt(nv)  # superfície f(u,v), normais por diferença
    u,v=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij');X,C=f(u.ravel(),v.ravel());i=np.arange(nu*nv).reshape(nu,nv);a,b,c,d=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel();T=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)])
    n=np.zeros_like(X);g=np.cross(X[T[:,1]]-X[T[:,0]],X[T[:,2]]-X[T[:,0]]);[np.add.at(n,T[:,k],g) for k in range(3)];G=n.reshape(nu,nv,3)
    if fech:G[:,0]+=G[:,-1];G[:,-1]=G[:,0]
    G[0]=G[0].sum(0) if np.ptp(X.reshape(nu,nv,3)[0],0).max()<1e-6 else G[0];G[-1]=G[-1].sum(0) if np.ptp(X.reshape(nu,nv,3)[-1],0).max()<1e-6 else G[-1]
    n=nz(G.reshape(-1,3));m=X.reshape(nu,nv,3).mean(1)[:,None].repeat(nv,1).reshape(-1,3)
    if ((X-m)*n).sum()<0:n=-n;T=T[:,::-1]
    return X,n,C,W(X) if callable(W) else osso(W,len(X)),T
# olhos: íris laranja-avermelhada, pupila em fenda, brilho
OL=Pc();PC=Pc();MT_=Pc()
for sx in(-1,1):
    c=OLHO*V([sx,1,1]);dr=nz(V([sx*.16,-.04,1.]));e1=nz(np.cross([0,1,0],dr));e2=np.cross(dr,e1)
    def f(u,v):
        th=u*np.pi*.62;ph=v*2*np.pi;x=np.sin(th)*np.cos(ph);y=np.sin(th)*np.sin(ph);z=np.cos(th);X=c+RO_*(x[:,None]*e1+y[:,None]*e2+z[:,None]*dr);r=np.sin(th)
        ray=.5+.5*np.sin(ph*23+3*np.sin(ph*5));ir=hx('f08a1c')*(1-ss(.25,.62,r))[:,None]+hx('b8300c')*ss(.25,.62,r)[:,None];ir=ir*(.78+.34*ray*ss(.12,.4,r))[:,None]+hx('ffcf4a')*(ss(.34,.16,r)*.45)[:,None]
        w=ss(.62,.70,r);C=ir*(1-w)[:,None]+hx('2a0d06')*w[:,None];w=ss(.76,.84,r);C=C*(1-w)[:,None]+hx('7a4a20')*w[:,None]
        pu=ss(1.12,.86,np.hypot(x/.115,y/.50));C=C*(1-pu)[:,None]+hx('0a0302')*pu[:,None];C=C*(1-.55*ss(.15,.6,y))[:,None]
        lx,ly=-.20,.24;br=ss(.15,.09,np.hypot(x-lx,y-ly))+.5*ss(.07,.03,np.hypot(x-.2,y+.24));C=C+(1-C)*np.clip(br,0,1)[:,None];return X,np.clip(C,0,1)
    OL.add(*grade(f,40,73,2))
OL.fim(3)
def esf(c,r,cor_,W,nu=18,nv=25,R=np.eye(3),fn=None):
    def f(u,v):
        th=u*np.pi;ph=v*2*np.pi;q=np.stack([np.sin(th)*np.cos(ph),np.cos(th),np.sin(th)*np.sin(ph)],1)
        if fn is not None:q=fn(q)
        X=V(c)+(q*V(r))@R.T;return X,(cor_(X,q) if callable(cor_) else np.tile(hx(cor_),(len(X),1)))
    return grade(f,nu,nv,W)
# nariz em T com narinas
def fnar(q):q=q.copy();q[:,0]*=1+.45*q[:,1];return q
def cnar(X,q):
    c=np.tile(hx('7c3a30'),(len(X),1));w=ss(.0062,.0035,np.hypot((np.abs(X[:,0])-.0125)*.8,X[:,1]-.6555));c=c*(1-w)[:,None]+hx('1c0705')*w[:,None];w=ss(.0016,.0008,np.abs(X[:,0]))*(X[:,1]<.659);return c*(1-.6*w)[:,None]*(.85+.3*ruido(X,900.)[:,None])
OL.L=[];OL.add(*esf((0,.659,.540),(.0215,.0145,.0135),cnar,2,36,57,fn=fnar))
# língua e dentes
OL.add(*esf((0,.572,.488),(.024,.0085,.046),lambda X,q:np.tile(hx('b8505a'),(len(X),1))*(1-.35*ss(.004,.001,np.abs(X[:,0])))[:,None],3,16,25,rot('x',6)));OL.fim(3)
def tubo(pts,raio,corf,W,nu=20,nv=13,ach=1):
    pts=V(pts,float);from scipy.interpolate import CubicSpline;s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))];s/=s[-1];cs=CubicSpline(s,pts)
    def f(u,v):
        X=cs(u);t=nz(cs(u,1));a=nz(np.cross(t,np.where(np.abs(t[:,:1])>.8,V([[0,0,1.]]),V([[1.,0,0]]))));b=np.cross(t,a);ph=v*2*np.pi;r=raio(u);return X+(np.cos(ph)*r)[:,None]*a+(np.sin(ph)*r*ach)[:,None]*b,corf(u,v,X)
    return grade(f,nu,nv,W)
gr=lambda a,b:lambda u,v,X:hx(a)*(1-u)[:,None]+hx(b)*u[:,None]
con=lambda r:lambda u:r*np.sqrt(np.clip(1-u,0,1))*(1-.35*u)
for sx in(-1,1):
    PC.add(*tubo([(sx*.0285,.612,.526),(sx*.0295,.592,.531),(sx*.0275,.572,.527)],con(.0066),gr('d9c08a','fffaf0'),2))
    PC.add(*tubo([(sx*.0225,.562,.517),(sx*.0235,.578,.521),(sx*.0225,.591,.519)],con(.0054),gr('d9c08a','fffaf0'),3))
    for k in range(3):
        PC.add(*tubo([(sx*(.004+k*.0068),.609,.541-k*.001),(sx*(.004+k*.0068),.6035,.542-k*.001),(sx*(.004+k*.0068),.598,.541-k*.001)],con(.0033),gr('dcc797','fffaf0'),2,8,9))
        PC.add(*tubo([(sx*(.0035+k*.0055),.561,.524),(sx*(.0035+k*.0055),.5665,.525),(sx*(.0035+k*.0055),.571,.524)],con(.0028),gr('dcc797','fffaf0'),3,8,9))
    # garras
    for z,b in((.268,(5,7)),(-.165,(9,11))):
        for x,dz in((-.039,-.012),(-.014,.006),(.014,.006),(.039,-.012)):
            z0=z+.052+dz+.022;PC.add(*tubo([(sx*.169+x,.037,z0-.004),(sx*.169+x*1.05,.032,z0+.018),(sx*.169+x*1.05,.010,z0+.030)],con(.0072),gr('8a6a48','f3e6c8'),b[sx>0],14,11))
    # bigodes
    for k,(y,g) in enumerate(((.634,.16),(.627,.02),(.62,-.12),(.631,.32))):
        a=V([sx*(.044+.004*(k%2)),y,.526]);PC.add(*tubo([a,a+V([sx*.055,.055*g+.004,-.004]),a+V([sx*.118,.118*g-.012,-.03])],lambda u:.0015*(1-u)+.0003,gr('f6ead0','fffdf6'),2,9,6))
# cauda: placas de quitina sobrepostas
from scipy.interpolate import CubicSpline
tp=V([(0,.475,-.27),(0,.535,-.365),(0,.655,-.465),(0,.80,-.515),(0,.945,-.487),(0,1.055,-.395),(0,1.112,-.27),(0,1.112,-.155)]);s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(tp,axis=0),axis=1))];s_/=s_[-1];cs=CubicSpline(s_,tp)
tw=old[1]['POSITION'];tm=(old[1]['JOINTS_0'][:,0]>=12)|(old[1]['JOINTS_0'][:,0]==1);TW=np.zeros((len(tw),15));[np.add.at(TW,(np.arange(len(tw)),old[1]['JOINTS_0'][:,k]),old[1]['WEIGHTS_0'][:,k]/255.) for k in range(4)]
sel=tm&(np.abs(tw[:,0])<.07)&(tw[:,2]<-.17);KT2=cKDTree(tw[sel]);TW=TW[sel]
def pcau(X):d,i=KT2.query(X,k=10);w=1/(d+.02)**2;w/=w.sum(1,keepdims=True);return (TW[i]*w[...,None]).sum(1)
NS=10
for k in range(NS):
    a,b=k/NS-.012,(k+1)/NS+.028;rk=.050*(1-.42*k/NS)
    def f(u,v):
        t=a+(b-a)*u;X=cs(np.clip(t,0,1))+cs(np.clip(t,0,1),1)*(t-np.clip(t,0,1))[:,None];T=nz(cs(np.clip(t,0,1),1));A=np.tile(V([[1.,0,0]]),(len(u),1));Bn=np.cross(T,A);ph=v*2*np.pi;cs_=np.cos(ph);sn=np.sin(ph)
        r=rk*(.70+.34*ss(0,.22,u)*1-.10*(u-.5)**2-.30*ss(.80,1,u)+.07*ss(.62,.76,u)*ss(.9,.8,u));dors=np.clip(-sn,0,1) if (Bn[len(u)//2]@V([0,0,0]))else np.clip(sn,0,1)
        cr=np.exp(-((np.mod(ph-np.pi/2+np.pi,2*np.pi)-np.pi)/.20)**2);lt=np.exp(-((np.abs(np.mod(ph-np.pi/2+np.pi,2*np.pi)-np.pi)-.95)/.16)**2);es=ss(.15,.72,u)*ss(1,.80,u);r=r*(1+.42*cr*es+.20*lt*es)
        r=r*(1+.035*(ruido(X*1.+np.stack([cs_,sn,0*sn],1)*.05,70.,k*7)-.5)*4);Y=X+(cs_*r)[:,None]*A+(sn*r)[:,None]*Bn
        g=ruido(Y,45.,3.);g2=ruido(Y*V([1,1,1]),190.);C=hx('3a1c1c')*(1-g)[:,None]+hx('6e3a2c')*g[:,None];C=C*(.62+.62*g2)[:,None];C=C*(1-.6*ss(.16,.0,u))[:,None];C=C*(1-.55*ss(.86,1,u))[:,None]
        C=C+hx('b06a40')*(.42*(cr+.6*lt)*es)[:,None]+hx('d08a50')*(.35*ss(.66,.76,u)*ss(.86,.78,u))[:,None];w=ss(.2,-.8,sn);C=C*(1-.55*w)[:,None]+hx('6b4032')*(.55*w)[:,None];return Y,np.clip(C,0,1)
    X,N_,C,_,T=grade(f,22,49,14);cm=cs((k+.5)/NS)[None];PC.add(X,N_,C,.35*np.repeat(pcau(cm),len(X),0)+.65*pcau(X),T)
# bulbo translúcido de veneno e ferrão
end=cs(1.);wd_=lambda X:np.tile(.0*np.eye(15)[13]+np.eye(15)[14],(len(X),1))
def bul(X,q):
    h=ss(1.03,1.13,X[:,1]);g=ruido(X,38.);C=hx('f7a427')*(1-h)[:,None]+hx('7d2f14')*h[:,None];C=C*(.8+.35*g)[:,None];ve=ss(.5,.56,ruido(X,30.,40.))*ss(.62,.56,ruido(X,30.,40.));C=C*(1-.45*ve)[:,None];m=np.exp(-((X[:,0])/.007)**2)*ss(.0,.5,q[:,1]);return np.clip(C*(1-.4*m)[:,None]+hx('fff0a0')*(.35*ss(1.075,1.03,X[:,1]))[:,None],0,1)
MT_.add(*esf((0,1.082,-.082),(.056,.052,.078),bul,wd_,36,49,rot('x',28),fn=lambda q:q*(1+.05*np.sin(np.arctan2(q[:,0],q[:,1])*8)*(1-np.abs(q[:,2]))**1)[:,None]))
MT_.add(*tubo([(0,1.050,-.028),(0,1.010,.012),(0,.955,.020),(0,.905,-.004)],lambda u:.0235*(1-u)**.8+.0004,gr('f2a12a','4a1c0c'),wd_,26,21));MT_.fim(4)
PC.fim(2)
OU=Pc()
for sx,b in((-1,5),(1,7)):
    ct=V([sx*.1635,.108,.214]);R=rot('x',14)@rot('z',sx*5)
    def f(u,v):a=u*2*np.pi;q=v*2*np.pi;r=.0068*(1+.22*np.cos(a*22)*np.abs(np.cos(a*11)));X=np.stack([np.cos(a)*(.0515+r*np.cos(q)),r*np.sin(q)*1.25,np.sin(a)*(.0515+r*np.cos(q))],1);return ct+X@R.T,np.tile(hx('e2a93c'),(len(u),1))*(.72+.4*np.cos(a*11)**2)[:,None]
    X,n_,C,W,T=grade(f,133,15,b);c=np.stack([np.cos(np.linspace(0,2*np.pi,dt(133))).repeat(dt(15))*.0515,np.zeros(dt(133)*dt(15)),np.sin(np.linspace(0,2*np.pi,dt(133))).repeat(dt(15))*.0515],1)@R.T+ct
    if ((X-c)*n_).sum()<0:n_=-n_;T=T[:,::-1]
    OU.add(X,n_,C,W,T);OU.add(*esf(ct+R@V([sx*.02,-.004,.056]),(.0085,.0105,.0065),lambda X,q:np.tile(hx('3fb6c9'),(len(X),1)),b,12,17))
    for g in(-.9,-.45,.45,.9):OU.add(*tubo([ct+R@V([np.sin(g)*.055,-.002,np.cos(g)*.055]),ct+R@V([np.sin(g)*.060,-.010,np.cos(g)*.061]),ct+R@V([np.sin(g)*.061,-.021,np.cos(g)*.063])],con(.0048),gr('d8c08c','fff6df'),b,9,9))
OU.fim(5)
# ---------- grava ----------
bufs=[];bv=[];acs=[]
def pb(x,alvo=None):
    o=sum(map(len,bufs));x=x+b'\0'*(-len(x)%4);bufs.append(x);v={'buffer':0,'byteOffset':o,'byteLength':len(x)};alvo and v.update(target=alvo);bv.append(v);return len(bv)-1
def pa(x,ct,tp,norm=False,mm=False,alvo=34962):
    a={'bufferView':pb(x.tobytes(),alvo),'componentType':ct,'count':len(x) if x.ndim>1 else x.size,'type':tp};norm and a.update(normalized=True);mm and a.update(min=x.min(0).tolist() if x.ndim>1 else [float(x.min())],max=x.max(0).tolist() if x.ndim>1 else [float(x.max())]);acs.append(a);return len(acs)-1
ps=[]
for q in PR:
    A={'POSITION':pa(q['P'].astype('<f4'),5126,'VEC3',mm=True)};n8=np.c_[np.round(nz(q['N'])*127),np.zeros(len(q['P']))].astype('i1')
    A['NORMAL']=pa(n8,5120,'VEC3',True);bv[acs[-1]['bufferView']]['byteStride']=4
    if 'C' in q:A['COLOR_0']=pa(np.c_[np.round(np.clip(q['C'],0,1)*65535),np.full(len(q['P']),65535)].astype('<u2'),5123,'VEC4',True)
    if 'UV' in q:A['TEXCOORD_0']=pa(q['UV'].astype('<f4'),5126,'VEC2')
    A['JOINTS_0']=pa(q['J'],5121,'VEC4');A['WEIGHTS_0']=pa(q['W'],5121,'VEC4',True)
    i=q['I'].ravel();g=len(q['P'])>65535;ps.append({'attributes':A,'indices':pa(i.astype('<u4' if g else '<u2'),5125 if g else 5123,'SCALAR',alvo=34963),'material':q['mat']})
def cop(k):
    a=j['accessors'][k];x=ac(j,B,k);acs.append({**{z:a[z] for z in a if z not in('bufferView','byteOffset')},'bufferView':pb(x.tobytes())});return len(acs)-1
mp={};c_=lambda k:mp.setdefault(k,None) or mp.update({k:cop(k)}) or mp[k]
an=[{'name':a['name'],'channels':a['channels'],'samplers':[{**s,'input':c_(s['input']),'output':c_(s['output'])} for s in a['samplers']]} for a in j['animations']]
sk=[{**s,'inverseBindMatrices':c_(s['inverseBindMatrices'])} for s in j['skins']]
ims=[{'bufferView':pb(x),'mimeType':'image/jpeg'} for x in(JC,JN)]
m=lambda r,me=0,**k:{'pbrMetallicRoughness':{'metallicFactor':me,'roughnessFactor':r,**k.pop('p',{})},**k}
mats=[m(.82,p={'baseColorTexture':{'index':0}},normalTexture={'index':1,'scale':1},name='pele'),m(.78,doubleSided=True,name='pelo'),m(.5,name='quitina'),m(.10,name='olho',emissiveFactor=[.02,.006,0]),m(.16,name='veneno',emissiveFactor=[.16,.05,0]),m(.28,.25,name='ouro',emissiveFactor=[.05,.03,0])]
J={'asset':{'version':'2.0','generator':'esculpe.py'},'extensionsUsed':['KHR_mesh_quantization'],'extensionsRequired':['KHR_mesh_quantization'],'scene':j.get('scene',0),'scenes':j['scenes'],'nodes':j['nodes'],'skins':sk,'animations':an,'meshes':[{'primitives':ps}],'materials':mats,'textures':[{'source':0,'sampler':0},{'source':1,'sampler':0}],'samplers':[{'magFilter':9729,'minFilter':9987}],'images':ims,'accessors':acs,'bufferViews':bv,'buffers':[{'byteLength':sum(map(len,bufs))}]}
x=json.dumps(J,separators=(',',':')).encode();x+=b' '*(-len(x)%4);y=b''.join(bufs);open(OUT,'wb').write(struct.pack('<III',0x46546c67,2,28+len(x)+len(y))+struct.pack('<II',len(x),0x4e4f534a)+x+struct.pack('<II',len(y),0x4e4942)+y)
print(OUT,'tri',sum(len(q['I']) for q in PR),[len(q['I']) for q in PR],'vert',sum(len(q['P']) for q in PR),'MB',round((len(x)+len(y))/1e6,2),round(time.time()-t0,1),'s')
