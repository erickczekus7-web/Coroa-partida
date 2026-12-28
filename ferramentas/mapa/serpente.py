# Cavalo-serpente: peito e pernas da frente de montaria, corpo inteiro de serpente.  uso: python3 serpente.py saida.glb [altura do voxel] [triângulos] [textura]
import sys,inspect,gente as g,numpy as np
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,toro,un,mecha,mix
from scipy.spatial import cKDTree
A=sys.argv;H=float(A[2]) if len(A)>2 else .0055;ALVO=int(A[3]) if len(A)>3 else 24000;TX=int(A[4]) if len(A)>4 else 1536
# ---- linha do corpo, reta de cima: quem ondula são os ossos.  (y, z, raio) da nuca à ponta da cauda ----
PT=V([(1.165,.470,.056),(1.120,.375,.066),(1.020,.300,.078),(.900,.250,.098),(.790,.160,.126),(.722,.040,.134),(.690,-.110,.130),(.650,-.250,.126),(.545,-.400,.121),(.400,-.520,.115),(.250,-.620,.108),(.140,-.740,.100),(.094,-.900,.090),(.076,-1.080,.076),(.060,-1.260,.058),(.043,-1.430,.038),(.028,-1.570,.018),(.024,-1.640,.006)])
from scipy.interpolate import PchipInterpolator,CubicSpline
_k=np.r_[0,np.cumsum(np.hypot(*np.diff(PT[:,:2],axis=0).T))];S_=np.linspace(0,_k[-1],3000);CY=CubicSpline(_k,PT[:,0])(S_);CZ=CubicSpline(_k,PT[:,1])(S_);CR=PchipInterpolator(_k,PT[:,2])(S_);SMAX=_k[-1]
_ty,_tz=np.gradient(CY),np.gradient(CZ);_m=np.hypot(_ty,_tz);_ty/=_m;_tz/=_m
# tabela 2D: para cada (y,z), o ponto mais perto da linha
_g=.004;_y=np.arange(-.10,1.50,_g);_z=np.arange(-1.80,.95,_g);_Y,_Z=np.meshgrid(_y,_z,indexing='ij');_ix=cKDTree(np.c_[CY,CZ]).query(np.c_[_Y.ravel(),_Z.ravel()])[1]
_dy=_Y.ravel()-CY[_ix];_dz=_Z.ravel()-CZ[_ix];TS=S_[_ix].reshape(_Y.shape).astype('f4');TU=(_dy*-_tz[_ix]+_dz*_ty[_ix]).reshape(_Y.shape).astype('f4');TW=(_dy*_ty[_ix]+_dz*_tz[_ix]).reshape(_Y.shape).astype('f4')
def linha(p):
    a=np.clip((p[...,1]+.10)/_g,0,len(_y)-1.01);b=np.clip((p[...,2]+1.80)/_g,0,len(_z)-1.01);i=a.astype(int);j=b.astype(int);u=a-i;v=b-j
    f=lambda T:(T[i,j]*(1-u)+T[i+1,j]*u)*(1-v)+(T[i,j+1]*(1-u)+T[i+1,j+1]*u)*v
    s=f(TS);return s,f(TU),f(TW),np.interp(s,S_,CR)   # s = distância da nuca, u = para cima do dorso, w = sobra além das pontas, r
SW=float(np.interp(.10,-CZ,S_))  # meio da sela
OS=dict(corpo=(None,(0,.70,.0)),pesc1=('corpo',(0,.86,.215)),pesc2=('pesc1',(0,1.02,.300)),cab=('pesc2',(0,1.150,.455)))
CZS=[-.24,-.48,-.70,-.90,-1.10,-1.28,-1.45]
for i,z in enumerate(CZS):OS['c%d'%(i+1)]=('c%d'%i if i else 'corpo',(0,float(np.interp(-z,-CZ,CY)),z))
for s,n in((1,'E'),(-1,'D')):OS['fa'+n]=('corpo',(s*.100,.700,.165));OS['fb'+n]=('fa'+n,(s*.118,.375,.215));OS['fc'+n]=('fb'+n,(s*.114,.105,.190))
OS['ore1']=('cab',(0,1.19,.44));NO=list(OS);g.OS=OS;g.NO=NO;g.IO=IO={n:i for i,n in enumerate(NO)};g.PO=V([OS[n][1] for n in NO])
SB=[float(np.interp(-z,-CZ,S_)) for z in CZS]
def tronco(p,q,l=None):
    s,u,w,r=l or linha(p);r=r*(1+.10*ss(.30,.42,s)*ss(.62,.48,s));x=p[...,0]
    # corte: flancos cheios, ventre mais chato e uma quilha leve no dorso
    e=np.where(u<0,1.0+.10*ss(.55,1.0,s/SMAX*1.6),1.03);cz_=1.02+.95*ss(.045,.17,s)*ss(.40,.24,s);d=(np.sqrt((x/cz_)**2+(u/(e*(1-.16*(cz_-1.02))))**2+w*w)-r)*(1-.30*(cz_-1.02))
    d=un(d,np.hypot(x*1.4,np.maximum(np.abs(u-r*.86),0))-.030*ss(.0,.2,s)*ss(SMAX,SMAX*.6,s),.03)
    d=un(d,eli(q,(.060,.700,.205),(.072,.105,.085)),.05)      # ombros
    return un(d,eli(p,(0,.700,.235),(.080,.115,.070)),.05)     # peito
def cabeca(p,q):
    d=eli(p,(0,1.172,.490),(.062,.054,.082));d=un(d,caps(p*V((1.10,1,1),'f4'),(0,1.158,.530),(0,1.062,.735),.050,.030),.045)
    d=un(d,eli(q,(.040,1.118,.505),(.034,.044,.060)),.03);d=un(d,caps(q,(.012,1.026,.690),(.026,1.092,.540),.016,.020),.025)  # mandíbula
    d=un(d,eli(p,(0,1.066,.738),(.036,.026,.026)),.02)
    d=un(d,caps(q,(.020,1.172,.600),(.046,1.206,.500),.009,.014),.018);d=un(d,caps(q,(.046,1.206,.500),(.056,1.240,.405),.013,.003),.014)  # arcada que termina em ponta
    d=-un(-d,caps(q,(.0185,1.078,.758),(.028,1.088,.742),.0065,.004),.006)   # narina
    o=eli(q,(.0475,1.158,.553),(.017,.0165,.020));d=-un(-d,o-.004,.008);d=np.minimum(d,o+.003)
    m=caps(q,(.0,1.040,.775),(.040,1.075,.600),.0026);return -un(-d,m,.006)   # linha da boca
def patas(q):
    f=un(caps(q,(.100,.715,.160),(.118,.375,.215),.082,.043),eli(q,(.118,.378,.222),(.042,.047,.045)),.025);f=un(f,eli(q,(.112,.560,.185),(.060,.105,.070)),.04)
    f=un(f,caps(q,(.118,.375,.215),(.114,.110,.190),.037,.028),.02);f=un(f,eli(q,(.114,.112,.190),(.035,.034,.037)),.02);return un(f,caps(q,(.114,.105,.190),(.115,.060,.222),.029,.033),.02)
def casco(q):  # dois dedos de casco, fendido
    d=9.
    for a in(-1,1):
        o=q-V((.115+a*.019,.0,.236),'f4');k=np.maximum(L(o*V((1.55,.78,.92),'f4'))-.054,-o[...,1]);d=np.minimum(d,np.maximum(k,o[...,1]-.052))
    return un(d,caps(q,(.115,.075,.166),(.116,.052,.140),.012,.006),.01)
def vela(p,w_,s,u,r,s0,s1,alt,inc=.55,passo=.052,gr=.0062,lado=1.):  # barbatana com raios, inclinada para trás
    t=s-inc*np.maximum(u-r,0);k=(t-s0)/(s1-s0);h=np.maximum(alt(np.clip(k,0,1)),0);fa=(t/passo)%1-.5;rec=1-.24*(1-np.minimum(np.abs(fa)*2,1)**2*0-np.cos(fa*np.pi*2)*.5-.5)*1.
    topo=r+h*(1-.26*(1-np.cos(fa*np.pi)**1.0));esp=gr*(1-.35*np.clip((u-r)/np.maximum(h,.02),0,1))+.0042*np.exp(-(fa*passo/.0055)**2)
    d=np.maximum(np.abs(p[...,0])-esp,np.maximum(u-topo,(r-.03)-u));return np.maximum(np.maximum(d,np.maximum(-k,k-1)*(s1-s0)),np.abs(w_)-.055)
_c=lambda *a:(lambda k:np.interp(k,np.linspace(0,1,len(a)),a))
CRINA=_c(.050,.140,.170,.165,.150,.120,.075,.012);RABO=_c(.0,.05,.10,.145,.165,.12,.0);RABOB=_c(.0,.02,.05,.085,.10,.07,.0)
def orelha(q):  # leque de três raios no lugar da orelha
    o=q-V((.050,1.165,.440),'f4');n=nz(V((.80,-.25,.55)));R=np.stack([nz(V((.45,.55,-.70))),nz(np.cross(n,V((.45,.55,-.70)))),n],1).astype('f4');o=o@R;a=np.arctan2(o[...,1],o[...,0]);h=np.hypot(o[...,0],o[...,1]);fa=(a/.42)%1-.5
    d=np.maximum(np.abs(o[...,2]-.10*h*h*4)-.0085-.0040*np.exp(-(((np.abs(fa)-.0)*h*.42)/.005)**2),np.maximum(h-(.165-.034*(1-np.cos(fa*np.pi*2))*.5-.05*np.abs(a)),(np.abs(a)-.80)*np.maximum(h,.02)));return np.where(h>.3,9.,d)
def serpe(p,q):
    l=linha(p);s,u,w,r=l;b=tronco(p,q,l);c=cabeca(p,q);d=un(b,c,.05);yield 'pele',un(d,patas(q),.045)
    yield 'casco',casco(q)
    yield 'barba',vela(p,w,s,u,r,-.02,SW-.25,CRINA)
    yield 'barba',vela(p,w,s,u,r,SMAX-.56,SMAX+.03,RABO,.9,.062)
    yield 'barba',vela(p,w,s,-u,r,SMAX-.36,SMAX+.03,RABOB,.9,.062)
    yield 'barba',orelha(q)
    # leque no cotovelo
    o=q-V((.122,.395,.180),'f4');a=np.arctan2(o[...,1],-o[...,2]);h=np.hypot(o[...,1],o[...,2]);fa=(a/.40)%1-.5;yield 'barba',np.maximum(np.maximum(np.abs(o[...,0]-.10*h)-.0085,h-(.150-.030*(1-np.cos(fa*np.pi*2))*.5)),(np.abs(a-.35)-.62)*np.maximum(h,.02))
    yield 'fio',np.minimum(mecha(q,((.030,1.055,.735),(.062,1.020,.755),(.082,.955,.735),(.074,.890,.745)),.0085),mecha(q,((.034,1.045,.690),(.060,.995,.690),(.064,.945,.665)),.0065))
    z=s-SW;k=np.maximum(b-.011,np.maximum(np.abs(z)-.155,-u-.035+.06*np.abs(z)));yield 'manta',k
    e=np.maximum(b-.026,np.maximum(np.abs(z-.005)-.100-.25*u*0,.018-u));e=un(e,eli(p,(0,.878,.055),(.034,.034,.024)),.03);e=un(e,eli(p,(0,.858,-.185),(.076,.036,.024)),.03);yield 'sela',e
    yield 'sela',np.maximum(b-.016,np.abs(z+.055)-.014)
    yield 'sela',np.maximum(b-.013,np.abs(s-.375+.55*u)-.0125)      # peitoral
    yield 'sela',cx(q,(.160,.575,.010),(.006,.10,.010),.004);yield 'ouro',np.maximum(np.abs(np.hypot(q[...,2]-.010,(q[...,1]-.455)/1.15)-.030)-.006,np.abs(q[...,0]-.160)-.014)
    yield 'ouro',eli(p,(0,.712,.326),(.026,.030,.014))
    t=(p-V((0,1.158,.530),'f4'))@nz(V((0,-.096,.205))).astype('f4');yield 'sela',np.maximum(c-.006,np.minimum(np.abs(t-.115)-.008,9.))
    re=caps(q,(.040,1.095,.620),(.112,1.005,.300),.0055);re=np.minimum(re,caps(q,(.112,1.005,.300),(.036,.900,.080),.0055));yield 'sela',re;yield 'ouro',eli(q,(.041,1.098,.624),(.010,.012,.012))
g.pecas=lambda q,p:serpe(p,np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1))
g.MO['serpente']=serpe
# ---- pintura ----
def escama(a,b):  # escamas em losango: devolve (borda 0..1, relevo, sorteio por escama)
    r=np.floor(b);k=a+.5*(r%2);i=np.floor(k);fx=k-i-.5;fy=b-r-.5;
    best=9.;idn=0;d1=np.full(a.shape,9.);d2=np.full(a.shape,9.);I=np.zeros(a.shape)
    for dr in(-1,0,1):
        rr=r+dr;kk=a+.5*(rr%2)
        for di in(-1,0,1):
            ii=np.floor(kk)+di;x=(kk-ii-.5);y=b-rr-.5;d=np.hypot(x*1.0,y*.86);n=d<d1;d2=np.where(n,d1,np.minimum(d2,d));I=np.where(n,(ii*12.9898+rr*78.233),I);d1=np.where(n,d,d1)
    h=np.sin(I)*43758.5453;return d2-d1,d1,h-np.floor(h)
def pinta(q,nome,P,N):
    n=len(P);x,y,z=P.T;ax=np.abs(x);Q=np.c_[ax,y,z];r1=ru(P,14.,1.,3);r2=ru(P,85.,2.,2);s,u,w,r=linha(P);luz=ss(-.2,1.,N[:,1]);c=np.tile(hx(dict(pele='1f6b5e',casco='4a3a2a',barba='e07a30',fio='d88a3c',sela='6a3c20',manta='efe2c0',ouro='e2ae3c')[nome]),(n,1))
    if nome=='pele':
        fi=np.arctan2(x,u);cb=cabeca(P.astype('f4'),Q.astype('f4'));cor=tronco(P.astype('f4'),Q.astype('f4'));per=patas(Q.astype('f4'));e_cab=ss(.02,-.01,cb-np.minimum(cor,per));e_per=ss(.012,-.012,per-np.minimum(cor,cb))*ss(.70,.60,y)
        # escamas do corpo acompanham a linha; na perna acompanham a altura; na cabeça são miúdas
        tam=np.clip(r*.20,.0085,.024);nv=np.clip(np.round(2*np.pi*.115/.023),8,40);B1,D1,H1=escama(fi/(2*np.pi)*nv,s/.0205)
        ap=np.arctan2(ax-.115,z-.20);B2,D2,H2=escama(ap/(2*np.pi)*12,y/.0175);B3,D3,H3=escama(np.arctan2(x,y-1.10)*5.2,z/.0135)
        m=lambda a,b,d:(a*(1-e_per)+b*e_per)*(1-e_cab)+d*e_cab;B,D,Hh=m(B1,B2,B3),m(D1,D2,D3),m(H1,H2,H3)
        dorso=ss(-.25,.75,u/np.maximum(r,.01));dorso=dorso*(1-e_per)+.55*e_per;c=mix(np.tile(hx('3f9a80'),(n,1)),'14463f',.80*dorso)
        # desenho das costas: selas escuras com borda dourada, irregulares
        v=s/.135+.35*(ru(P,9.,3.)-.5)*2;f=np.abs((v%1)-.5)*2;lg=.62*np.clip(1-np.abs(fi)/1.75,0,1)**.6+.10*(r1-.5)*2;k=(lg-f);corpo_=(1-e_cab)*(1-e_per);c=mix(c,'c9a24a',.62*ss(-.13,-.03,k)*ss(.09,.02,k)*corpo_);c=mix(c,'0c2a2b',.85*ss(.0,.10,k)*corpo_)
        c=mix(c,'3f9a80',.30*(Hh>.80));c=c*(.80+.34*Hh*.6+.22*r1)[:,None]
        # ventre: placas largas e claras
        bv=(1-e_per)*ss(1.95,2.25,np.abs(fi))*(1-e_cab);pl=(s/.030)%1;cp=mix(np.tile(hx('e6cf98'),(n,1)),'b98a4a',.75*ss(.80,1.,pl)+.30*r1);cp=cp*(.86+.20*ss(0,.5,pl))[:,None];c=c*(1-bv[:,None])+cp*bv[:,None]
        gm=e_cab*ss(1.115,1.070,y+.10*(z-.60));c=mix(c,'e0c88e',.80*gm)      # garganta e queixo claros
        c=mix(c,'c9a24a',.45*e_cab*ss(.012,.0,np.abs(ax-.032-.10*(.60-z)))*(z<.62)*(N[:,1]>.1))
        # relevo das escamas: sulco escuro, miolo claro, brilho molhado por cima
        rl=(1-bv)*(1-.45*gm);c=c*(1-.55*rl*ss(.13,.0,B))[:,None];c=c*(1+.20*rl*ss(.40,.0,D))[:,None];c=mix(c,'bff0dc',.34*rl*ss(.55,.98,N[:,1])*ss(.36,.05,D)*(.5+.5*Hh))
        c=mix(c,'2a1c18',.70*e_per*ss(.16,.08,y));c=mix(c,'d8c08a',.35*e_per*(N[:,2]>.55)*ss(.30,.0,(y/.034)%1)*(y<.40))
        o=V((.0475,1.158,.553));d=L((Q-o)*V((.6,1.,.86)));c=mix(c,'0a1614',.9*ss(.0255,.0185,d));c=mix(c,'f0a81e',ss(.0175,.0160,d));c=mix(c,'fbe27a',.7*ss(.0120,.004,d)*(y<1.158));fz=np.hypot((z-.553-.10*(y-1.158))/.0032,(y-1.158)/.0150);c=mix(c,'0a0604',ss(1.15,.8,fz)*(d<.0175));c=mix(c,'ffffff',ss(.0045,.0028,np.hypot(y-1.1655,z-.560))*(d<.0175))
        na=L(Q-V((.023,1.083,.750)));c=mix(c,'140a0a',.85*ss(.011,.006,na));mb=caps(Q.astype('f4'),(.0,1.040,.775),(.040,1.075,.600),.0);return mix(c,'1a0d0c',.8*ss(.0065,.003,mb))
    if nome=='barba':
        k=np.clip((np.abs(u)-r)/.12,0,1);o=(y>1.12)&(ax>.045);k=np.where(o,np.clip(L(Q-V((.05,1.165,.44)))/.13,0,1),k);ct=(ax>.10)&(y<.55);k=np.where(ct,np.clip(np.hypot(y-.395,z-.18)/.115,0,1),k)
        c=mix(np.tile(hx('8a2f1c'),(n,1)),'ef8a34',ss(.02,.60,k));c=mix(c,'ffd67a',.75*ss(.62,1.,k));t=s-np.where(s>SMAX-.6,.9,.55)*np.maximum(np.abs(u)-r,0);ps=np.where(s>SMAX-.6,.062,.052);fa=(t/ps)%1-.5;ra=ss(.0085,.0035,np.abs(fa)*ps)*(~o)*(~ct);c=mix(c,'5a1c12',.72*ra);return c*(.80+.20*r1+.16*r2)[:,None]
    if nome=='fio':return mix(c*(.75+.4*r1)[:,None],'ffe0a0',.5*ss(1.0,.90,y))
    if nome=='manta':
        c=c*(.82+.22*r1+.06*np.sin(y*900)*np.sin(z*900))[:,None];zz=np.abs(s-SW);e=np.minimum(.155-zz,u+.035-.06*zz);c=mix(c,'1f4a78',ss(.044,.040,e));c=mix(c,'e2ae3c',ss(.026,.022,e)*ss(.010,.013,e));d=np.hypot(zz-.128,u-.020)*0+9;return c
    if nome=='sela':c=c*(.74+.42*r1+.10*r2)[:,None];return mix(c,'b07a48',.40*ss(.5,.95,N[:,1])*ss(.4,.7,r1))
    if nome=='casco':return mix(c*(.65+.5*r1)[:,None],'c9a878',.45*ss(.2,.9,N[:,1]))
    return mix(c*(.75+.4*r1)[:,None],'fff2b0',.5*ss(.2,.9,N[:,1]))
# ---- pesos: a linha inteira vira uma corrente de ossos ----
def pesos(nome,P):
    W=np.zeros((len(P),len(NO)));x,y,z=P.T;s,u,w,r=linha(P);f=lambda n:IO[n]
    sp2=float(np.interp(-.300,-CZ,S_));sn=[('cab',-.02),('pesc2',.10),('pesc1',.27),('corpo',SW-.06)]+[('c%d'%(i+1),SB[i]+(SB[i+1]-SB[i])*.5 if i+1<len(SB) else SB[i]+.12) for i in range(len(SB))]
    c=V([a for _,a in sn]);t=np.interp(s,c,np.arange(len(c)));i=np.floor(t).astype(int).clip(0,len(c)-2);k=t-i;k=k*k*(3-2*k);a=np.arange(len(P));ids=V([f(n) for n,_ in sn]);W[a,ids[i]]+=1-k;W[a,ids[i+1]]+=k
    cb=(z>.40)&(y>.86)|(z>.62);W[cb]=0;kk=ss(.40,.47,z+.5*(y-1.10));W[cb,f('cab')]=np.where(z[cb]>.55,1,kk[cb]);W[cb,f('pesc2')]=1-W[cb,f('cab')]
    if nome in('pele','casco','barba'):
        for sg,n in((1,'E'),(-1,'D')):
            m=((x>0) if sg>0 else (x<=0))&(z>.04)&(z<.34)&(y<.80)&((np.abs(x)>.045)|(y<.5));k=ss(.70,.54,y)*ss(.045,.085,np.abs(x));b=ss(.420,.330,y);d=ss(.125,.085,y);W[m]*=(1-k[m])[:,None];W[m,f('fa'+n)]+=(k*(1-b))[m];W[m,f('fb'+n)]+=(k*b*(1-d))[m];W[m,f('fc'+n)]+=(k*b*d)[m]
    if nome in('manta','ouro','sela'):
        m=(np.abs(s-SW)<.19)|((np.abs(x)>.14)&(y<.75));W[m]=0;W[m,f('corpo')]=1
    return W/np.maximum(W.sum(1,keepdims=True),1e-9)
g.pinta=pinta;g.pesos=pesos;g.LIM=((-.235,-.012,-1.72),(.235,1.365,.80));g.ALVO=ALVO;g.H_=H;g.EXTRA_COR=None;g.ida=lambda P:P;g._sx=np.ones_like(g._sx);g._yn=g._ys.copy()
src=inspect.getsource(g.faz).replace('T=1024','T=%d'%TX);exec(compile(src,'faz','exec'),g.__dict__)
if __name__=='__main__':g.escreve(['serpente'],[g.faz('serpente')],A[1])
