# Cavalo-urso: cara comprida de cavalo num corpo de urso; corcova nos ombros, pescoço curto, pelo em mechas, patas largas com unhas de casco. Leva alforjes.
# uso: python3 urso.py saida.glb [voxel] [triângulos] [textura]
import sys,inspect,gente as g,numpy as np
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,toro,un,mecha,mix
A=sys.argv;H=float(A[2]) if len(A)>2 else .0055;ALVO=int(A[3]) if len(A)>3 else 27000;TX=int(A[4]) if len(A)>4 else 1536
OS=dict(corpo=(None,(0,.66,-.05)),pesc=('corpo',(0,.80,.27)),cab=('pesc',(0,.975,.440)),rabo1=('corpo',(0,.72,-.44)),rabo2=('rabo1',(0,.66,-.49)))
for s,n in((1,'E'),(-1,'D')):
    OS['fa'+n]=('corpo',(s*.122,.640,.200));OS['fb'+n]=('fa'+n,(s*.138,.385,.165));OS['fc'+n]=('fb'+n,(s*.138,.150,.190))
    OS['ta'+n]=('corpo',(s*.115,.620,-.290));OS['tb'+n]=('ta'+n,(s*.138,.370,-.225));OS['tc'+n]=('tb'+n,(s*.138,.170,-.345));OS['td'+n]=('tc'+n,(s*.138,.055,-.315))
g.OS=OS;NO=g.NO=list(OS);IO=g.IO={n:i for i,n in enumerate(NO)};g.PO=V([OS[n][1] for n in NO])
def mechas(a,b):  # tufos em telhado irregular: altura 0..1, lado, ao longo, sorteio
    m=np.zeros(a.shape);S=np.zeros(a.shape);T=np.zeros(a.shape);I=np.zeros(a.shape)
    for dr in(0,1,2):
        r=np.floor(b)-dr;k=a+.5*(r%2);i=np.floor(k);h=np.sin(i*12.9898+r*78.233)*43758.5453;h=h-np.floor(h);x=(k-i-.5)*2;t=(b-r-.45*h)/2.1;w=1.12*np.clip(1-np.clip(t,0,1)**1.7,0,1)**.72;x=x+.22*np.sin(t*2.6+h*6);d=(t>=0)&(t<1)&(np.abs(x)<w);al=(.30+.70*np.clip(t,0,1)**.7)*np.sqrt(np.clip(1-(x/np.maximum(w,.05))**2,0,1));m=np.where(d,al,m);S=np.where(d,x,S);T=np.where(d,t,T);I=np.where(d,h,I)
    return m,S,T,I
def malha(p):  # coordenadas do pelo: em volta e ao longo, por região
    x,y,z=p[...,0],p[...,1],p[...,2];ax=np.abs(x);n1=ru(p,7.,2.)-.5;n2=ru(p,7.,9.)-.5
    corpo=(np.arctan2(x,y-.56)*5.6+n1*1.9,(1.-z*.95-.38*y)/.062+n2*1.6)
    pz=np.where(z>-.06,.185,-.285);pern=(np.arctan2(ax-.146,z-pz)*3.0+n1*1.4,(1.2-y)/.052+n2*1.3)
    pe=(z-.30)*.62+(y-.80)*.78;cab=(np.arctan2(x,(y-.88)*.85-(z-.36)*.45)*5.2+n1*1.6,(1.+.0-(z*.80+y*.62))/.060+n2*1.5)   # colar e pescoço
    kp=ss(.50,.40,y);kc=ss(.27,.35,z+.35*(y-.80))*(1-kp);return corpo,pern,cab,kp,kc
def pelo(p):
    C,P_,N_,kp,kc=malha(p);m=mechas(*C)[0]*(1-kp)*(1-kc)*.0120+mechas(*P_)[0]*kp*.0070+mechas(*N_)[0]*kc*.0170;x,y,z=p[...,0],p[...,1],p[...,2]
    return m*(1-.92*ss(.52,.60,z))*ss(.03,.12,y)
def tronco(p,q):
    d=eli(p,(0,.655,-.075),(.195,.170,.335));d=un(d,eli(p,(0,.800,.180),(.178,.150,.180)),.08);d=un(d,eli(p,(0,.600,.215),(.196,.190,.180)),.07);d=un(d,eli(p,(0,.650,-.300),(.185,.172,.170)),.06)
    d=un(d,caps(p*V((1.0,1,1),'f4'),(0,.780,.250),(0,.945,.430),.162,.120),.08);return un(d,eli(p,(0,.690,-.455),(.040,.055,.040)),.03)
def cabeca(p,q):
    d=eli(p,(0,1.005,.490),(.088,.080,.098));d=un(d,caps(p*V((1.02,1,1),'f4'),(0,.985,.540),(0,.875,.745),.066,.050),.05);d=un(d,eli(q,(.058,.940,.500),(.042,.066,.066)),.04)
    d=un(d,eli(p,(0,.868,.770),(.050,.043,.042)),.03);d=un(d,eli(p,(0,.832,.745),(.034,.024,.038)),.02)
    d=un(d,caps(q,(.034,1.040,.565),(.062,1.050,.505),.013,.017),.025);d=un(d,eli(p,(0,.895,.795),(.030,.021,.019)),.012)
    d=-un(-d,eli(q,(.0175,.888,.812),(.0085,.0095,.012)),.006)
    o=eli(q,(.0600,1.006,.560),(.0155,.0165,.019));d=-un(-d,o-.004,.008);d=np.minimum(d,o+.003);return -un(-d,caps(q,(0,.838,.797),(.046,.858,.690),.0028),.006)
def orelha(q):
    e=eli(q,(.090,1.106,.452),(.049,.053,.024));return -un(-e,eli(q,(.095,1.109,.474),(.031,.035,.015)),.008)
def patas(q):
    f=un(eli(q,(.118,.600,.195),(.100,.165,.120)),caps(q,(.130,.600,.195),(.146,.385,.165),.108,.083),.05);f=un(f,caps(q,(.146,.385,.165),(.146,.150,.190),.083,.071),.03);f=un(f,eli(q,(.148,.055,.222),(.084,.062,.106)),.035)
    t=un(eli(q,(.112,.580,-.270),(.108,.175,.150)),caps(q,(.125,.560,-.270),(.146,.370,-.225),.124,.088),.05);t=un(t,caps(q,(.146,.370,-.225),(.146,.170,-.345),.084,.062),.03);t=un(t,caps(q,(.146,.170,-.345),(.146,.070,-.325),.062,.062),.02);t=un(t,eli(q,(.148,.055,-.285),(.082,.062,.110)),.035)
    return np.maximum(np.minimum(f,t),.004-q[...,1])
def unhas(q):
    d=np.full(q.shape[:-1],9.,'f4')
    for z in(.318,-.186):
        for k in(-1.5,-.5,.5,1.5):o=q-V((.148+k*.038,.0,z-abs(k)*.012),'f4');d=np.minimum(d,np.maximum(L(o*V((1.55,.80,.80),'f4'))-.033,-o[...,1]+.002))
    return d
def crina(p,q):
    d=9.
    for k in range(12):
        t=k/11;b=V((0,1.075,.500))*(1-t)+V((0,.955,.215))*t+V((0,.030*np.sin(t*3.14),0))
        for s in(-1,0,1):
            o=b+V((s*.016,-.02,.012*((k*7+s)%3-1)));al=(.095+.030*np.sin(t*3.14))*(1-.18*abs(s));d=np.minimum(d,mecha(p,(o,o+V((s*.022+.010*(-1)**k,al*.62,-.022)),o+V((s*.052+.022*(-1)**k,al*.92,-.066)),o+V((s*.082+.022*(-1)**k,al*.72,-.115))),.0215))
    for i,(a,c) in enumerate(((0,.0),(.024,.012),(-.024,.010),(.012,-.018),(-.012,-.016))):d=np.minimum(d,mecha(p,((a*.4,.745,-.455),(a*.9,.690,-.535+c),(a*1.5,.545,-.565+c),(a*1.7,.40+abs(a)*2,-.545+c)),.030))
    return d
def bolsa(q):  # alforje de couro com aba
    d=cx(q,(.240,.600,-.215),(.036,.088,.098),.022);return un(d,cx(q,(.254,.652,-.215),(.032,.046,.104),.016),.004)
def urso(p,q):
    b=tronco(p,q);c=cabeca(p,q);h=pelo(p);yield 'pelo_',un(un(b,c,.05),patas(q),.05)-h;yield 'unha',unhas(q);yield 'orelha',orelha(q);yield 'crina',crina(p,q)
    x,y,z=p[...,0],p[...,1],p[...,2];w=b-.014;zz=np.abs(z+.080);yield 'manta',np.maximum(w-.012,np.maximum(zz-.190,.610-y+.05*zz))
    e=np.maximum(w-.026,np.maximum(np.abs(z+.035)-.105,.690-y));e=un(e,eli(p,(0,.872,.045),(.040,.036,.024)),.03);e=un(e,eli(p,(0,.868,-.150),(.090,.038,.024)),.03);yield 'sela',e
    yield 'sela',np.maximum(w-.018,np.abs(z-.050)-.016);yield 'sela',np.maximum(w-.018,np.abs(z+.215)-.013)
    yield 'sela',bolsa(q);yield 'ouro',cx(q,(.290,.628,-.215),(.006,.018,.014),.003);yield 'corda',caps(q,(.0,.885,-.235),(.195,.880,-.235),.050,.050);yield 'sela',np.maximum(np.abs(caps(q,(.0,.885,-.235),(.195,.880,-.235),.053,.053))-.006,np.minimum(np.abs(q[...,0]-.110)-.010,9.))
    yield 'sela',cx(q,(.240,.560,.035),(.007,.10,.011),.004);yield 'ouro',np.maximum(np.abs(np.hypot(q[...,2]-.035,(q[...,1]-.440)/1.15)-.032)-.0065,np.abs(q[...,0]-.240)-.015)
    t=(p-V((0,.985,.540),'f4'))@nz(V((0,-.110,.205))).astype('f4');yield 'sela',np.maximum(c-.007,np.minimum(np.abs(t-.120)-.0095,9.))
    re=np.minimum(caps(q,(.066,.925,.625),(.225,.905,.330),.0055),caps(q,(.225,.905,.330),(.045,.890,.070),.0055));yield 'sela',re;yield 'ouro',eli(q,(.067,.927,.628),(.010,.013,.013))
def pecas(q,p):
    for n,d in urso(p,np.concatenate([np.abs(p[...,:1]),p[...,1:]],-1)):yield n,np.broadcast_to(d,p.shape[:-1])
g.pecas=pecas;g.MO['urso']=urso
def pinta(q,nome,P,N):
    n=len(P);x,y,z=P.T;ax=np.abs(x);Q=np.c_[ax,y,z];r1=ru(P,14.,1.,3);r2=ru(P,85.,2.,2);c=np.tile(hx(dict(pelo_='7a4a28',unha='2a201c',orelha='5a3520',crina='2c1a14',sela='6a3c20',manta='2f5a3c',ouro='e2ae3c',corda='b59a62')[nome]),(n,1))
    if nome=='pelo_':
        C,P_,N_,kp,kc=malha(P);pk=lambda a,b,d:np.where(kp>.5,b,np.where(kc>.5,d,a));M=[pk(a,b,d) for a,b,d in zip(mechas(*C),mechas(*P_),mechas(*N_))];h,s,t,i=M;a=pk(C[0],P_[0],N_[0]);b=pk(C[1],P_[1],N_[1])
        cara=ss(.035,-.005,cabeca(P.astype('f4'),Q.astype('f4'))-0)*ss(.50,.60,z)
        dorso=ss(.60,.86,y);c=mix(c,'4a2a18',.55*dorso*(1-ss(.10,.22,z)*ss(-.1,.3,z)));c=mix(c,'3a2114',.80*ss(.34,.12,y));c=mix(c,'c08a4e',.45*ss(-.2,-.9,N[:,1])*ss(.3,.5,y))
        # colar cor de mel e corcova grisalha
        c=mix(c,'b5763a',.75*kc*(1-cara));gr=ss(.80,.93,y)*ss(-.02,.10,z)*ss(.36,.24,z);c=mix(c,'c9bda8',.60*gr*ss(.35,.9,t))
        lu=np.hypot(x/.120,(y-.660)/.085);lu2=np.hypot(x/.105,(y-.700)/.085);c=mix(c,'f2dfb4',.92*ss(1.05,.92,lu)*ss(.92,1.05,lu2)*(z>.25)*(N[:,2]>.2))
        # fios finos correndo ao longo da mecha
        f1=ru(np.c_[a*8.,b*.55,i*2.],3.,2.,2);f2=ru(np.c_[a*19.,b*.9,i*1.],3.,5.,1);lz=(1-cara)
        c=c*(1-.36*lz*ss(.45,.05,h))[:,None];c=c*(.60+.50*f1+.36*f2+.18*(t-.4)*lz+.14*(i-.5)*lz)[:,None];c=mix(c,'e0aa68',.30*lz*ss(.55,.95,t)*ss(.45,.75,f1)*(1-.7*ss(.30,.15,y)))
        # cara: pelo curto, focinho claro, nariz e boca
        u=(P-V((0,.985,.540)))@nz(V((0,-.110,.205)));cc=mix(np.tile(hx('8a5730'),(n,1)),'d9b27c',ss(.050,.120,u));cc=mix(cc,'e8cfa0',.6*ss(.93,.86,y)*(z>.58));cc=mix(cc,'5a3520',.55*ss(.022,.008,ax)*ss(.13,.02,u)*(N[:,1]>.2));sf=ru(P*V([3.,1.,1.2]),42.,3.,2);cc=cc*(.78+.36*sf+.10*r1)[:,None];c=mix(c,cc,cara)
        nr=eli(Q.astype('f4'),(0,.895,.795),(.031,.022,.020));c=mix(c,'1a1210',.95*ss(.006,.000,nr));c=mix(c,'5a4a48',.5*ss(.004,-.002,nr)*ss(.4,.95,N[:,1]));c=mix(c,'080505',ss(.012,.008,L(Q-V((.0175,.888,.812)))))
        o=V((.0600,1.006,.560));d=L((Q-o)*V((.6,1.,.86)));c=mix(c,'1c100a',.92*ss(.0275,.0195,d));c=mix(c,'7a4414',ss(.0170,.0155,d));c=mix(c,'c98a3a',.7*ss(.0125,.004,d)*(y<1.006));c=mix(c,'080403',ss(.0095,.0082,np.hypot(y-1.006,(z-.560)*.9))*(d<.0170));c=mix(c,'ffffff',ss(.0046,.003,np.hypot(y-1.0125,z-.5665))*(d<.0170))
        return mix(c,'1a0d0a',.85*ss(.0075,.0035,caps(Q.astype('f4'),(0,.838,.797),(.046,.858,.690),.0)))
    if nome=='orelha':d=L((Q-V((.095,1.109,.474)))*V((1.,.85,1.)));c=mix(c,'c99a72',.8*ss(.036,.024,d));return c*(.70+.45*ru(P*V([1.,.4,1.]),60.,3.,2)+.1*r1)[:,None]
    if nome=='crina':h=ru(P*V([1.,.28,.6]),70.,3.,2);return mix(c*(.55+.95*h)[:,None],'8a5a38',.40*ss(.55,.95,N[:,1])*ss(.4,.7,h))
    if nome=='unha':return mix(c*(.7+.5*r1)[:,None],'b8a488',.55*ss(.1,.9,N[:,1]))
    if nome=='manta':
        zz=np.abs(z+.080);c=c*(.82+.22*r1+.06*np.sin(y*900)*np.sin(z*900))[:,None];e=np.minimum(.190-zz,y-.610-.05*zz);c=mix(c,'e6d2a0',ss(.030,.026,e)*ss(.010,.013,e));k=np.minimum(np.abs((z*18)%1-.5),np.abs((y*18)%1-.5))*2;return mix(c,'1d3a28',.6*(k<.16)*(e>.034))
    if nome=='corda':return mix(c*(.75+.35*r1)[:,None],'8a7040',.55*ss(.5,.9,np.sin(ax*210+np.arctan2(y-.885,z+.235)*1.)*.5+.5))
    if nome=='sela':
        c=c*(.74+.42*r1+.10*r2)[:,None];c=mix(c,'b07a48',.40*ss(.5,.95,N[:,1])*ss(.4,.7,r1));bo=bolsa(Q.astype('f4'));m=ss(.012,.004,bo)*(ax>.17)*(z<-.09);c=mix(c,hx('7a4a28')*.95,.35*m);e=np.minimum(np.abs(np.abs(z+.215)-.086),np.abs(y-.618));return mix(c,'e0c088',.75*m*(e<.0028)*(np.sin((y+z)*900)>-.2))
    return mix(c*(.75+.4*r1)[:,None],'fff2b0',.5*ss(.2,.9,N[:,1]))
def pesos(nome,P):
    W=np.zeros((len(P),len(NO)));x,y,z=P.T;f=lambda n:IO[n]
    u=ss(.24,.40,z+.35*(y-.80));c=ss(-.045,.045,(P-V((0,.965,.425)))@nz(V((0,.10,1.))));W[:,f('corpo')]=1-u;W[:,f('pesc')]=u*(1-c);W[:,f('cab')]=u*c
    if nome=='orelha':W[:]=0;W[:,f('cab')]=1
    if nome=='crina':
        m=z<-.40;W[m]=0;k=ss(.73,.62,y);W[m,f('rabo1')]=1-k[m];W[m,f('rabo2')]=k[m]
    if nome in('pelo_','unha'):
        t=(z<-.42)&(y>.56);k=ss(-.42,-.47,z);W[t]*=(1-k[t])[:,None];W[t,f('rabo1')]+=k[t]
        for sg,n in((1,'E'),(-1,'D')):
            for tr,y0,y1 in(('f',.385,.140),('t',.370,.170)):
                m=((x>0) if sg>0 else (x<=0))&((z>-.045) if tr=='f' else (z<=-.045))&(y<.76)&(z<.36);k=ss(.66,.46,y)*ss(.035,.100,np.abs(x));k=np.where(y<.36,1,k);b=ss(y0+.05,y0-.05,y);d=ss(y1+.03,y1-.03,y);W[m]*=(1-k[m])[:,None]
                if tr=='f':L_=dict(fa=1-b,fb=b*(1-d),fc=b*d)
                else:e=ss(.09,.05,y);L_=dict(ta=1-b,tb=b*(1-d),tc=b*d*(1-e),td=b*d*e)
                for q_,v in L_.items():W[m,f(q_+n)]+=(k*v)[m]
    if nome in('manta','sela','ouro','corda'):m=(z<.30)|(np.abs(x)>.15);W[m]=0;W[m,f('corpo')]=1;m=(z>.50);W[m]=0;W[m,f('cab')]=1
    return W/np.maximum(W.sum(1,keepdims=True),1e-9)
g.pinta=pinta;g.pesos=pesos;g.LIM=((-.325,-.012,-.640),(.325,1.17,.86));g.ALVO=ALVO;g.H_=H;g.EXTRA_COR=None;g.ida=lambda P:P;g._ys=np.linspace(-.1,2.2,1501);g._sx=np.ones(1501);g._yn=g._ys.copy()
exec(compile(inspect.getsource(g.faz).replace('T=1024','T=%d'%TX),'faz','exec'),g.__dict__)
if __name__=='__main__':g.escreve(['urso'],[g.faz('urso')],A[1])
