# Cavalo-ave: corredor de duas pernas altas, plumagem em camadas, focinho longo de cavalo coberto de corno, sem bico e sem asas de voo.
# uso: python3 ave.py saida.glb [voxel] [triângulos] [textura]
import sys,inspect,gente as g,numpy as np
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,toro,un,mecha,mix
A=sys.argv;H=float(A[2]) if len(A)>2 else .0055;ALVO=int(A[3]) if len(A)>3 else 26000;TX=int(A[4]) if len(A)>4 else 1536
OS=dict(corpo=(None,(0,.70,.0)),pesc1=('corpo',(0,.83,.185)),pesc2=('pesc1',(0,.965,.265)),pesc3=('pesc2',(0,1.095,.300)),cab=('pesc3',(0,1.225,.370)),crista=('cab',(0,1.31,.38)),rabo1=('corpo',(0,.77,-.27)),rabo2=('rabo1',(0,.74,-.52)))
for s,n in((1,'E'),(-1,'D')):
    OS['ta'+n]=('corpo',(s*.085,.655,-.030));OS['tb'+n]=('ta'+n,(s*.112,.475,.085));OS['tc'+n]=('tb'+n,(s*.112,.245,-.075));OS['td'+n]=('tc'+n,(s*.112,.050,.010));OS['asa'+n]=('corpo',(s*.120,.780,.120))
g.OS=OS;NO=g.NO=list(OS);IO=g.IO={n:i for i,n in enumerate(NO)};g.PO=V([OS[n][1] for n in NO])
# ---- penas: folha curva, com raque no meio ----
def pena(a,b,cima,lg,esp=.0085,cai=.0,pt=1.):
    a,b=V(a,float),V(b,float);d=b-a;c=np.linalg.norm(d);d=d/c;l=nz(np.cross(d,V(cima,float)));n=np.cross(l,d);return dict(a=a,d=d,l=l,n=n,c=c,lg=lg,esp=esp,cai=cai,pt=pt,lo=np.minimum(a,b)-lg-abs(cai)-.03,hi=np.maximum(a,b)+lg+abs(cai)+.03)
def folha(P,f):  # devolve distância, posição ao longo (0..1) e de lado (-1..1)
    q=P-f['a'];t=q@f['d']/f['c'];k=np.clip(t,0,1);s=q@f['l'];h=q@f['n']+f['cai']*k*k;w=f['lg']*np.clip(np.sin(np.pi*np.clip(k*.86+.10,0,1))**.62*(1-.25*k*f['pt']),.02,1)*np.sqrt(np.clip((1.0001-k)*7,0,1))
    e=f['esp']*(1-.35*k)*(1-.45*np.clip(np.abs(s)/np.maximum(w,.004),0,1)**2)+.0035*np.exp(-(s/.0050)**2)*(1-k);h=h+.30*s*s/max(f['lg'],.01)
    return np.maximum(np.maximum(np.abs(h)-e,(np.abs(s)-w)*.8),np.maximum(-t,t-1)*f['c']),t,s/np.maximum(w,.004)
CAU,ASA,CRI=[],[],[]
# cauda em leque: sobe um pouco e cai; as do meio são as mais longas
for i,(x,c) in enumerate(((0,.62),(.045,.60),(.088,.55),(.126,.47),(.155,.38))):CAU.append(pena((x*.35,.785-.012*i,-.235),(x*2.0,.880-.050*i,-.235-c),(0,1,.15),.064,cai=.20-.02*i))
CAU+= [pena((.02,.750,-.225),(.075,.755,-.60),(0,1,.1),.058,cai=.14),pena((.05,.735,-.215),(.150,.705,-.50),(.2,1,.1),.046,cai=.11)]
# manto dos flancos: três fileiras de penas deitadas, da frente para trás, como uma armadura
for f,(y0,z0,n,c,lg) in enumerate(((.690,.060,4,.215,.036),(.735,.110,5,.200,.036),(.785,.135,5,.170,.034))):
    for i in range(n):z=z0-.062*i;ASA.append(pena((.128-.012*f+.004*(i%2),y0+.004*i,z),(.158-.004*f-.012*i,y0-.050+.014*i,z-c),(1,.35,0),lg,.0095,cai=.018))
# crina e topete de penas compridas
for i,(y,z,c,al) in enumerate(((1.310,.420,.15,.16),(1.312,.385,.23,.17),(1.300,.345,.28,.13),(1.265,.310,.29,.07),(1.215,.285,.28,.02),(1.160,.262,.26,-.03),(1.100,.240,.25,-.06),(1.035,.215,.23,-.08),(.970,.180,.20,-.09),(.905,.130,.15,-.08))):
    CRI.append(pena((0,y,z+.02),(0,y+al,z-c),(1,.05,.1),.036,.0085,cai=.050+.014*i))
    if i<9:CRI.append(pena((.012,y-.02,z+.005),(.050,y+al*.7-.045,z-c*.90),(1,.35,.1),.034,.0085,cai=.045+.012*i))
ORE=[pena((.040,1.290,.375),(.092,1.445,.330),(-.5,.2,1),.030,.0095,cai=-.02),pena((.044,1.280,.365),(.110,1.385,.285),(-.5,.2,1),.024,.0085,cai=-.02)]
def grupo(P,F):
    d=np.full(P.shape[:-1],9.,'f4');t=np.zeros_like(d);s=np.zeros_like(d);k=np.zeros(P.shape[:-1],int)
    for i,f in enumerate(F):
        m=((P>f['lo'].astype('f4'))&(P<f['hi'].astype('f4'))).all(-1)
        if not m.any():continue
        a,b,c=folha(P[m],f);b9=a<d[m];ix=np.nonzero(m);ix=tuple(j[b9] for j in ix);d[ix]=a[b9];t[ix]=b[b9];s[ix]=c[b9];k[ix]=i
    return d,t,s,k
PESC=[((0,.780,.150),.128),((0,.880,.225),.112),((0,.985,.275),.094),((0,1.090,.300),.080),((0,1.180,.330),.070),((0,1.235,.375),.060)]
def corpo(p,q):
    d=eli(p,(0,.685,-.030),(.138,.145,.255));d=un(d,eli(p,(0,.710,.125),(.128,.150,.150)),.06);d=un(d,eli(p,(0,.735,-.215),(.100,.090,.120)),.06)
    for (a,ra),(b,rb) in zip(PESC,PESC[1:]):d=un(d,caps(p,a,b,ra,rb),.030)
    return un(d,eli(p,(0,.755,.215),(.092,.120,.085)),.05)
def cabeca(p,q):
    d=eli(p,(0,1.255,.405),(.060,.066,.080));d=un(d,caps(p*V((1.10,1,1),'f4'),(0,1.240,.440),(0,1.090,.640),.056,.036),.045);d=un(d,eli(q,(.034,1.195,.425),(.034,.060,.060)),.03)   # bochecha
    d=un(d,eli(p,(0,1.080,.652),(.041,.037,.044)),.03);d=un(d,eli(p,(0,1.050,.640),(.026,.020,.030)),.018)      # focinho e lábio
    d=un(d,caps(p*V((1.6,1,1),'f4'),(0,1.292,.455),(0,1.128,.660),.016,.012),.014)    # chanfro
    d=un(d,caps(q,(.030,1.285,.478),(.054,1.300,.405),.009,.013),.018)
    d=-un(-d,eli(q,(.029,1.092,.676),(.010,.013,.014)),.008);o=eli(q,(.0515,1.262,.452),(.016,.0175,.020));d=-un(-d,o-.004,.008);d=np.minimum(d,o+.003)
    return -un(-d,caps(q,(0,1.058,.690),(.040,1.072,.595),.0026),.006)
def coxa(q):return un(eli(q,(.098,.600,-.005),(.082,.150,.128)),caps(q,(.100,.640,-.010),(.112,.485,.080),.092,.043),.04)
def canela(q):
    d=caps(q,(.112,.490,.085),(.112,.250,-.070),.037,.026);d=un(d,eli(q,(.112,.478,.088),(.036,.040,.037)),.02);d=un(d,eli(q,(.112,.245,-.074),(.032,.036,.036)),.018)
    d=un(d,caps(q,(.112,.245,-.075),(.112,.065,.000),.026,.026),.015);return un(d,eli(q,(.112,.062,.006),(.035,.030,.040)),.018)
def casco(q):  # dois dedos longos com casco fendido e um esporão atrás
    d=9.
    for a in(-1,1):
        k=caps(q,(.112+a*.010,.050,.018),(.112+a*.030,.026,.098),.024,.025);o=q-V((.112+a*.036,.0,.122),'f4');u=np.maximum(L(o*V((1.35,.80,.80),'f4'))-.044,np.maximum(-o[...,1],o[...,1]-.040));d=np.minimum(d,un(k,u,.012))
    return un(d,caps(q,(.112,.075,-.022),(.112,.050,-.066),.012,.005),.012)
SE=V((0,.0,-.045))
def ave(p,q):
    b=corpo(p,q);c=cabeca(p,q);cx_=coxa(q);yield 'pluma_',un(b,cx_,.035);yield 'cara',c;yield 'perna',canela(q);yield 'casco',casco(q)
    yield 'cauda',grupo(q,CAU)[0];yield 'asa',grupo(q,ASA)[0];yield 'crina_',grupo(q,CRI)[0];yield 'orelha',grupo(q,ORE)[0]
    x,y,z=p[...,0],p[...,1],p[...,2];zz=np.abs(z+.045);yield 'manta',np.maximum(b-.013,np.maximum(zz-.135,.700-y+.10*zz))
    e=np.maximum(b-.028,np.maximum(np.abs(z+.040)-.092,.745-y));e=un(e,eli(p,(0,.858,.055),(.034,.036,.024)),.03);e=un(e,eli(p,(0,.858,-.140),(.074,.036,.024)),.03);yield 'sela',e
    yield 'sela',np.maximum(b-.016,np.abs(z-.060)-.0125);yield 'sela',cx(q,(.196,.610,.045),(.006,.10,.010),.004);yield 'ouro',np.maximum(np.abs(np.hypot(q[...,2]-.045,(q[...,1]-.490)/1.15)-.030)-.006,np.abs(q[...,0]-.196)-.014)

    yield "sela",np.maximum(b-.012,np.maximum(np.abs(y-.800+.35*(z-.10))-.0125,.06-z));yield 'ouro',eli(p,(0,.735,.300),(.026,.030,.014))
    t=(p-V((0,1.240,.440),'f4'))@nz(V((0,-.150,.200))).astype('f4');yield 'sela',np.maximum(c-.0055,np.minimum(np.abs(t-.140)-.0085,9.))
    re=np.minimum(caps(q,(.046,1.130,.545),(.142,1.020,.280),.005),caps(q,(.142,1.020,.280),(.036,.900,.080),.005));yield 'sela',re;yield 'ouro',eli(q,(.047,1.132,.548),(.010,.012,.012))
def pecas(q,p):
    for n,d in ave(p,np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)):yield n,np.broadcast_to(d,p.shape[:-1])
g.pecas=pecas;g.MO['ave']=ave
# ---- pintura ----
def telha(a,b):  # penas curtas em telhado: devolve distância à ponta (0 na borda), lado e sorteio
    m=np.full(a.shape,-9.);S=np.zeros(a.shape);I=np.zeros(a.shape);T=np.zeros(a.shape)
    for dr in(0,1,2):   # a ponta da fileira de cima cobre a raiz da de baixo
        r=np.floor(b)-dr+1;k=a+.5*(r%2);i=np.floor(k);x=(k-i-.5)*2;t=(b-r)/1.75;w=np.sqrt(np.clip(1-np.clip((t-.45)/.55,0,1)**2,0,1))*1.02;d=(t>=0)&(t<1)&(np.abs(x)<w);S=np.where(d,x/np.maximum(w,.05),S);T=np.where(d,t,T);m=np.where(d,np.minimum((1-t)*1.6,(w-np.abs(x))*1.1),m);h=np.sin(i*12.9898+r*78.233)*43758.5453;I=np.where(d,h-np.floor(h),I)
    return m,S,T,I
def raios(c,t,s,n=26,f=.20):return c*(1-f*ss(.35,.95,np.sin((t*n*2.2-np.abs(s)*4.5)*3.14)*.5+.5))[:,None]
AZ,AZ2,CR,OU='2c4f9e','141f4f','f1e6cf','e9b85a'
def pinta(q,nome,P,N):
    n=len(P);x,y,z=P.T;ax=np.abs(x);Q=np.c_[ax,y,z];r1=ru(P,14.,1.,3);r2=ru(P,85.,2.,2);c=np.tile(hx(dict(pluma_=AZ,cara='cbb28a',perna='3d4256',casco='241c20',cauda=AZ,asa=AZ,crina_='b3242e',orelha=AZ,sela='6a3c20',manta='7a1f34',ouro='e2ae3c')[nome]),(n,1))
    if nome=='pluma_':
        # as penas correm da cabeça para a cauda: ao longo do pescoço descem, no corpo vão para trás, na coxa descem
        cor=corpo(P.astype('f4'),Q.astype('f4'));cxa=ss(.012,-.012,coxa(Q.astype('f4'))-cor)*ss(.70,.62,y);nk=ss(.05,.20,z+.9*(y-.86))
        an=np.arctan2(x,y-.70+.0*z);m1,s1,t1,i1=telha(an*3.6,(.45-z)/.040);an2=np.arctan2(x,-(z-.27));m2,s2,t2,i2=telha(an2*2.9,(1.4-y)/.030);m3,s3,t3,i3=telha(np.arctan2(ax-.09,z)*2.6,(1.-y)/.034)
        pick=lambda a,b,d:np.where(cxa>.5,d,np.where(nk>.5,b,a));m,s,t,i=pick(m1,m2,m3),pick(s1,s2,s3),pick(t1,t2,t3),pick(i1,i2,i3)
        dorso=ss(.62,.80,y-.10*nk+.0*z)*(1-cxa);peito=nk*ss(-.2,.75,N[:,2])*ss(1.20,1.12,y);c=mix(np.tile(hx(AZ),(n,1)),AZ2,.65*dorso);c=mix(c,'5b7fd0',.35*(i>.7));c=mix(c,CR,np.clip(.95*peito+.95*ss(.665,.610,y)*(1-cxa)+.55*cxa*ss(.60,.50,y),0,1))
        esc=ss(1.05,1.18,y)*nk;c=mix(c,AZ2,.55*esc)
        c=raios(c,t,s,9,.12);c=c*(1-.50*ss(.16,.0,m))[:,None];c=c*(.86+.24*t+.16*(r1-.5)+.10*(i-.5))[:,None];c=mix(c,'a8c4ff',.22*ss(.25,.9,N[:,1])*ss(.12,.45,m)*(1-peito));return mix(c,hx(OU),.55*ss(.20,.12,m)*ss(.02,.07,m)*dorso)
    if nome=='cara':
        o=V((.0515,1.262,.452));d=L((Q-o)*V((.6,1.,.86)));u_=(P-V((0,1.292,.455)))@nz(V((0,-.164,.205)));fr=np.maximum(ss(.155,.190,u_),ss(.026,.018,ax+.02*ss(.10,-.02,u_))*ss(.2,.5,N[:,1]+N[:,2]));pl=1-fr;m,s,t,i=telha(np.arctan2(x,y-1.20)*3.2,(.262-u_)/.0165)
        c=mix(c,'5a4038',.70*ss(.215,.262,u_));c=mix(c,'f0dcb0',.45*ss(.3,.95,N[:,1])*fr);c=c*(.86+.22*r1)[:,None];c=c*(1-.10*fr*ss(.55,.95,np.sin(u_*150)*.5+.5))[:,None]
        cp=mix(np.tile(hx(AZ2),(n,1)),AZ,.6*i);cp=cp*(1-.45*ss(.16,0,m))[:,None]*(.9+.2*t)[:,None];cp=mix(cp,CR,ss(1.215,1.180,y+.75*(z-.42)));c=mix(c,cp,pl)
        c=mix(c,CR,.85*ss(.034,.027,d)*ss(.020,.024,d));c=mix(c,'160c12',.95*ss(.0245,.0200,d));c=mix(c,'c8342c',ss(.0172,.0155,d));c=mix(c,'ff9a4a',.8*ss(.0125,.004,d)*(y<1.262));c=mix(c,'0a0406',ss(.0082,.0068,np.hypot(y-1.262,(z-.452)*.95))*(d<.0172));c=mix(c,'ffffff',ss(.0046,.003,np.hypot(y-1.2690,z-.4590))*(d<.0172))
        c=mix(c,'1a0e0c',.85*ss(.011,.006,L((Q-V((.034,1.092,.680)))*V((.8,.8,.8)))));return mix(c,'2a1610',.8*ss(.0062,.003,caps(Q.astype('f4'),(0,1.058,.690),(.040,1.072,.595),.0)))
    if nome in('cauda','asa','crina_','orelha'):
        F=dict(orelha=ORE,cauda=CAU,asa=ASA,crina_=CRI)[nome];d,t,s,k=grupo(Q,F);t=np.clip(t,0,1);s=np.clip(s,-1,1);b=np.abs(s);kr=(k*.618)%1
        if nome=='crina_':c=mix(np.tile(hx('8a1622'),(n,1)),'d8402e',ss(.1,.7,t));c=mix(c,'ffb45a',.85*ss(.80,.97,t+.10*(1-b)))
        elif nome=='orelha':c=mix(np.tile(hx(AZ2),(n,1)),AZ,ss(.1,.7,t));c=mix(c,CR,ss(.80,.92,t))
        elif nome=='asa':c=mix(np.tile(hx(AZ2),(n,1)),AZ,.55+.45*kr);c=mix(c,'6f96e6',.45*ss(.35,.75,t)*(1-b));c=mix(c,hx(OU),.95*ss(.80,.88,t+.06*b)*ss(1.02,.95,t+.05*b));c=mix(c,CR,ss(.93,.98,t+.06*b))
        else:
            c=mix(np.tile(hx(AZ2),(n,1)),AZ,.35+.55*ss(.0,.6,t));o=np.hypot((t-.86)*3.4,s*.62);c=mix(c,hx(OU),ss(.56,.50,o));c=mix(c,'8a1622',ss(.42,.36,o));c=mix(c,'1a2a6a',ss(.25,.20,o));c=mix(c,CR,.85*ss(.955,.99,t))
        c=raios(c,t*F[0]['c']/.2,s,20,.20);c=mix(c,'f6ead0',.75*ss(.085,.03,b)*(1-.6*t));c=c*(1-.35*ss(.82,1.,b))[:,None]*(.84+.18*r1+.14*r2+.10*kr)[:,None];return mix(c,'cfe0ff',.16*ss(.4,.95,N[:,1]))
    if nome=='perna':
        t=(y/.0175);f=t-np.floor(t);c=c*(.80+.36*r1)[:,None];fr=ss(-.1,.6,N[:,2]);c=mix(c,'7d86a6',.55*fr*ss(.15,.6,f));c=c*(1-.55*fr*ss(.14,.0,f))[:,None];return mix(c,hx(AZ2),.85*ss(.455,.495,y))
    if nome=='casco':dg=ss(.052,.040,y)*ss(.080,.092,z);c=mix(np.tile(hx('3d4256'),(n,1))*(.8+.4*r1)[:,None],'1c1416',dg);return mix(c,'c9a878',.40*ss(.2,.9,N[:,1])*dg)
    if nome=='manta':
        zz=np.abs(z+.045);c=c*(.82+.22*r1+.06*np.sin(y*900)*np.sin(z*900))[:,None];e=np.minimum(.135-zz,y-.700-.10*zz);c=mix(c,'e2ae3c',ss(.026,.022,e)*ss(.010,.013,e));u=((z+.045)/.034)%1-.5;w=(y-.725)/.024;return mix(c,'f1e6cf',ss(.40,.30,np.abs(u)+np.abs(w))*(np.abs(w)<.5)*(zz<.10))
    if nome=='sela':c=c*(.74+.42*r1+.10*r2)[:,None];return mix(c,'b07a48',.40*ss(.5,.95,N[:,1])*ss(.4,.7,r1))
    return mix(c*(.75+.4*r1)[:,None],'fff2b0',.5*ss(.2,.9,N[:,1]))
def pesos(nome,P):
    W=np.zeros((len(P),len(NO)));x,y,z=P.T;f=lambda n:IO[n];Q=np.c_[np.abs(x),y,z];a=np.arange(len(P))
    if nome=='cauda':t=np.clip(grupo(Q,CAU)[1],0,1);k=ss(.0,.30,t);m=ss(.35,.75,t);W[:,f('corpo')]=(1-k)*.6;W[:,f('rabo1')]=(1-k)*.4+k*(1-m);W[:,f('rabo2')]=k*m
    elif nome=='asa':
        t=np.clip(grupo(Q,ASA)[1],0,1);k=ss(.15,.9,t)*.9
        for sg,n in((1,'E'),(-1,'D')):m=(x>0) if sg>0 else (x<=0);W[m,f('asa'+n)]=k[m];W[m,f('corpo')]=1-k[m]
    else:
        yy=y.copy()
        if nome=='crina_':
            _,t,_,k=grupo(Q,CRI);yy=V([F_['a'][1] for F_ in CRI])[k]
        sn=[('corpo',.79),('pesc1',.93),('pesc2',1.075),('pesc3',1.215),('cab',1.285)];cc=V([.77,.90,1.03,1.14,1.215]);t_=np.interp(yy+.25*np.clip(z-.30,-.1,.4)*(nome!='crina_'),cc,np.arange(5.));i=np.floor(t_).astype(int).clip(0,3);k_=t_-i;k_=k_*k_*(3-2*k_);ids=V([f(n) for n,_ in sn]);fr=(z>.04)|(nome=='crina_');k_=np.where(fr,k_,0);i=np.where(fr,i,0);W[a,ids[i]]+=1-k_;W[a,ids[i+1]]+=k_
        if nome in('cara','orelha'):W[:]=0;W[:,f('cab')]=1
        if nome=='crina_':m=(k<4);u=ss(.1,.8,np.clip(t,0,1));W[m]*=(1-u[m])[:,None];W[m,f('crista')]+=u[m]
        if nome in('pluma_','perna','casco'):
            for sg,n in((1,'E'),(-1,'D')):
                m=((x>0) if sg>0 else (x<=0))&(y<.76)&(z<.20)&(z>-.20)&((np.abs(x)>.035)|(y<.45));k=ss(.72,.56,y)*ss(.035,.085,np.abs(x));k=np.where(y<.5,1,k)
                kn=ss(.02,-.02,(P-V((0,.475,.085)))@nz(V((0,1.,.15))));tn=ss(.018,-.018,(P-V((0,.245,-.075)))@nz(V((0,1.,-.10))));pe=ss(.075,.045,y);w=dict(ta=1-kn,tb=kn*(1-tn),tc=kn*tn*(1-pe),td=kn*tn*pe);W[m]*=(1-k[m])[:,None]
                for b_ in w:W[m,f(b_+n)]+=(k*w[b_])[m]
        if nome in('manta','sela','ouro'):
            m=((z<.10)&(y<.93))|((np.abs(x)>.15)&(y<.76));W[m]=0;W[m,f('corpo')]=1;m=(z>.40)&(y>1.0);W[m]=0;W[m,f('cab')]=1
    return W/np.maximum(W.sum(1,keepdims=True),1e-9)
g.pinta=pinta;g.pesos=pesos;g.LIM=((-.36,-.012,-.93),(.36,1.60,.72));g.ALVO=ALVO;g.H_=H;g.EXTRA_COR=None;g.ida=lambda P:P;g._ys=np.linspace(-.1,2.2,1501);g._sx=np.ones(1501);g._yn=g._ys.copy()
exec(compile(inspect.getsource(g.faz).replace('T=1024','T=%d'%TX),'faz','exec'),g.__dict__)
if __name__=='__main__':g.escreve(['ave'],[g.faz('ave')],A[1])
