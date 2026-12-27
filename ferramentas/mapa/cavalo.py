# Cavalo com sela, cinco pelagens.  uso: python3 cavalo.py saida.glb
import sys,gente as g,numpy as np
from gente import V,hx,ss,nz,L,ru,caps,eli,cx,toro,un,mecha,mix
OS=dict(corpo=(None,(0,.68,0)),pesc=('corpo',(0,.76,.24)),cab=('pesc',(0,1.00,.43)),rabo1=('corpo',(0,.79,-.37)),rabo2=('rabo1',(0,.60,-.47)))
for s,n in((1,'E'),(-1,'D')):
    OS['fa'+n]=('corpo',(s*.078,.60,.21));OS['fb'+n]=('fa'+n,(s*.080,.345,.222));OS['fc'+n]=('fb'+n,(s*.080,.095,.212))
    OS['ta'+n]=('corpo',(s*.085,.66,-.24));OS['tb'+n]=('ta'+n,(s*.084,.325,-.352));OS['tc'+n]=('tb'+n,(s*.084,.095,-.338))
g.OS=OS;g.NO=NO=list(OS);g.IO=IO={n:i for i,n in enumerate(NO)};g.PO=V([OS[n][1] for n in NO])
def corpo(p,q):
    d=eli(p,(0,.665,-.02),(.138,.150,.30));d=un(d,eli(p,(0,.690,.19),(.118,.150,.145)),.07);d=un(d,eli(p,(0,.715,-.235),(.134,.140,.165)),.07);d=un(d,eli(q,(.055,.640,.255),(.060,.075,.055)),.05)
    d=un(d,caps(p*V((1.25,1,1),'f4'),(0,.745,.235),(0,1.005,.425),.112,.066),.07);c=caps(p*V((1.12,1,1),'f4'),(0,1.010,.440),(0,.868,.610),.062,.036);c=un(c,eli(p,(0,.965,.468),(.044,.068,.066)),.04);c=un(c,eli(p,(0,.852,.628),(.038,.037,.044)),.03);c=-un(-c,eli(q,(.024,.862,.662),(.0085,.010,.010)),.008);c=un(c,eli(q,(.043,1.000,.492),(.016,.018,.022)),.012);d=un(d,c,.04)
    e=caps(q,(.030,1.055,.432),(.042,1.128,.440),.021,.004);e=-un(-e,caps(q,(.034,1.070,.450),(.042,1.115,.452),.011,.003),.006);return un(d,e,.012)
def pernas(q):
    f=un(caps(q,(.078,.615,.205),(.080,.345,.222),.066,.034),eli(q,(.080,.345,.226),(.034,.040,.036)),.02);f=un(f,caps(q,(.080,.345,.222),(.080,.105,.212),.028,.022),.02);f=un(f,eli(q,(.080,.100,.212),(.027,.027,.029)),.02);f=un(f,caps(q,(.080,.095,.212),(.081,.045,.234),.023,.027),.015)
    t=un(eli(q,(.082,.610,-.245),(.066,.120,.105)),caps(q,(.084,.560,-.235),(.084,.430,-.265),.072,.050),.05);t=un(t,caps(q,(.084,.450,-.262),(.084,.325,-.350),.048,.031),.03);t=un(t,eli(q,(.084,.328,-.352),(.029,.040,.036)),.02);t=un(t,caps(q,(.084,.325,-.350),(.084,.105,-.338),.028,.023),.02);t=un(t,eli(q,(.084,.100,-.338),(.028,.027,.030)),.02);t=un(t,caps(q,(.084,.095,-.338),(.085,.045,-.316),.024,.028),.015);return np.minimum(f,t)
def casco(q):
    d=9.
    for x,z in((.081,.242),(.085,-.308)):c=np.maximum(np.hypot(q[...,0]-x,(q[...,2]-z)/1.12)-(.037-.16*(q[...,1]-.0)*1.0),np.abs(q[...,1]-.026)-.026);d=np.minimum(d,c)
    return d
def cavalo(p,q):
    b=corpo(p,q);yield 'pelo',un(b,pernas(q),.04);yield 'casco',casco(q)
    y,z=p[...,1],p[...,2];m=9.
    for k in range(9):t=k/8;o=V((.012*(1 if k%2 else -1),.800+.265*t,.150+.258*t));lado=1.;m=un(m,mecha(p,(o,o+V((.040,.012,-.022)),o+V((.078-.02*t,-.055,-.012)),o+V((.088-.02*t,-.125+.03*t,.004))),.028),.012)
    m=un(m,mecha(p,((0,1.075,.420),(.008,1.085,.470),(.004,1.030,.515),(.0,.985,.530)),.024),.012);yield 'crina',m
    r=9.
    for a,b_ in((0,0),(.022,.01),(-.022,.012),(.010,-.016),(-.012,-.014)):r=un(r,np.minimum(caps(p,(a*.3,.800,-.375),(a*.8,.720,-.455+b_),.026,.032),mecha(p,((a*.8,.720,-.455+b_),(a*1.2,.56,-.492+b_*1.5),(a*1.4,.40,-.490+b_*2),(a*.9,.24+abs(a)*2,-.470+b_*2)),.036)),.012)
    yield 'crina',r
    k=np.maximum(b-.010,np.maximum(np.abs(z+.035)-.150,.560-y+.10*np.abs(z+.035)));yield 'manta',k
    s=np.maximum(b-.024,np.maximum(np.abs(z+.025)-.098-.25*(y-.80),.700-y));s=un(s,eli(p,(0,.838,.055),(.036,.034,.024)),.03);s=un(s,eli(p,(0,.842,-.125),(.078,.036,.024)),.03);yield 'sela',s
    yield 'sela',np.maximum(b-.015,np.abs(z-.045)-.014);yield 'sela',np.minimum(np.maximum(np.abs(eli(p,(0,.965,.50),(.062,.2,.05)))-.0,9),cx(q,(.158,.560,.040),(.006,.10,.010),.004));yield 'ouro',np.maximum(np.abs(np.hypot(q[...,2]-.040,(q[...,1]-.440)/1.15)-.030)-.006,np.abs(q[...,0]-.162)-.012)
    # cabresto: faixas em volta da cabeça
    dv=nz(V((0,-.142,.170)));u=(p-V((0,1.010,.440),'f4'))@dv.astype('f4');yield 'sela',np.maximum(b-.007,np.minimum(np.abs(u-.150)-.008,np.minimum(np.abs(u-.035)-.008,9))-0*u+np.maximum(.86-y,0)*0+np.maximum(.44-z,0)*9)
    re=caps(q,(.040,.900,.560),(.105,.900,.260),.0055);re=np.minimum(re,caps(q,(.105,.900,.260),(.030,.905,.060),.0055));yield 'sela',re;yield 'ouro',eli(q,(.043,.905,.560),(.010,.012,.012))
COR=[('8a6a4a','3a2a1e','d8c8b0',1),('b06a30','7a3c18','f0e0c8',1),('ddd6c8','b8b0a4','ffffff',0),('2e2c34','141318','5a5866',0),('dca83c','f4e8c8','fff4d8',1)]
def pinta(q,nome,P,N):
    n=len(P);x,y,z=P.T;ax=np.abs(x);r1=ru(P,14.,1.,3);r2=ru(P*V([1,.4,1]),90.,2.,2);b,cr,cl,meia=COR[int(q[-1])] if q[-1].isdigit() else COR[0];c=np.tile(hx(dict(pelo=b,casco='4a3c30',crina=cr,manta='9c2338',sela='6a3c20',ouro='e2ae3c')[nome]),(n,1))
    if nome=='pelo':
        c=c*(.80+.30*r1+.10*r2)[:,None];c=mix(c,cl,.32*ss(-.3,-.95,N[:,1])*(y>.4));c=mix(c,hx(b)*.42,.75*ss(.20,.08,y)*(1-meia)+.55*ss(.40,.16,y)*meia*(z>0)*0);c=mix(c,'f6f0e4',meia*ss(.185,.165,y+.02*np.sin(x*200+z*160)));c=mix(c,hx(b)*.35+hx('5a4040')*.2,.75*ss(.045,.015,np.hypot(np.hypot(x,(y-.850)),z-.640)-.03))
        if meia or b=='2e2c34':d=np.hypot(x/.013,(y-.985)/.028);c=mix(c,'fbf6ea',ss(1.15,.9,d)*(z>.46)*(N[:,2]>.2));
        if b=='ddd6c8':c=mix(c,'a8a098',.45*ss(.56,.66,ru(P,16.,7.))*(y>.45))
        o=np.hypot((y-1.000)/.0150,(z-.496)/.0175);f=(ax>.036)*(y>.97)*(y<1.03);c=mix(c,hx(b)*.35,f*ss(1.45,1.1,o)*.85);c=mix(c,'1c100a',f*ss(1.08,.95,o));c=mix(c,'fff6e8',f*ss(.28,.18,np.hypot((y-1.005)/.015,(z-.500)/.0175)));return c
    if nome=='crina':h=np.sin(ru(P*V([1,.3,1]),26.,3.,2)*30+x*260);return mix(c*(.78+.24*r1+.18*h)[:,None],hx(cr)*1.5+.06,.35*ss(.3,1,h)*ss(-.1,.6,N[:,1]))
    if nome=='manta':
        c=c*(.84+.24*r1+.06*np.sin(y*900)*np.sin(z*900))[:,None];e=np.minimum(.150-np.abs(z+.035),(y-.560-.10*np.abs(z+.035)));c=mix(c,'e2ae3c',ss(.026,.022,e)*ss(.010,.013,e));d=np.hypot(z+.105,y-.655);c=mix(c,'e2ae3c',ss(.004,.002,np.abs(d-.022)));return c
    if nome=='sela':c=c*(.74+.42*r1+.10*r2)[:,None];return mix(c,'b07a48',.40*ss(.5,.95,N[:,1])*ss(.4,.7,r1))
    if nome=='casco':return c*(.7+.5*r1)[:,None]
    return mix(c*(.75+.4*r1)[:,None],'fff2b0',.5*ss(.2,.9,N[:,1]))
def pesos(nome,P):
    W=np.zeros((len(P),len(NO)));x,y,z=P.T;f=lambda n:IO[n]
    if nome=='crina':
        t=z<-.30;a=ss(.78,.70,y);b=ss(.66,.52,y);W[t,f('corpo')]=(1-a)[t]*.5;W[t,f('rabo1')]=((1-a)*.5+a*(1-b))[t];W[t,f('rabo2')]=(a*b)[t];c=ss(.30,.42,z+(y-.9)*.35);u=ss(.13,.24,z+.4*(y-.80));W[~t,f('cab')]=(c*u)[~t];W[~t,f('pesc')]=((1-c)*u)[~t];W[~t,f('corpo')]=(1-u)[~t]
    elif nome in('manta',):W[:,f('corpo')]=1
    else:
        u=ss(.16,.32,z+.55*(y-.78))*ss(.66,.78,y);c=ss(-.03,.03,((P-V((0,.985,.405)))@nz(V((0,.35,1.)))));W[:,f('corpo')]=1-u;W[:,f('pesc')]=u*(1-c);W[:,f('cab')]=u*c
        if nome in('pelo','casco'):
            for s,n in((1,'E'),(-1,'D')):
                for tr,(a,y0,y1) in dict(f=('f',.345,.100),t=('t',.325,.100)).items():
                    m=((x>0) if s>0 else (x<=0))&((z>-.03) if tr=='f' else (z<=-.03));k=ss(.66,.50,y) if tr=='f' else ss(.72,.52,y)*ss(-.06,-.16,z);b=ss(y0+.045,y0-.045,y);d=ss(y1+.02,y1-.03,y);W[m]*=(1-k[m])[:,None];W[m,f(a+'a'+n)]+=(k*(1-b))[m];W[m,f(a+'b'+n)]+=(k*b*(1-d))[m];W[m,f(a+'c'+n)]+=(k*b*d)[m]
        if nome=='sela' or nome=='ouro':
            m=((y<.80)&(z<.2))|(np.abs(x)>.15);W[m]=0;W[m,f('corpo')]=1
    return W/np.maximum(W.sum(1,keepdims=True),1e-9)
g.MO={'cavalo':cavalo};g.pinta=pinta;g.pesos=pesos;g.LIM=((-.20,-.012,-.56),(.20,1.15,.70));g.ALVO=10500;g.H_=.0062;g.EXTRA_COR=['c1','c2','c3','c4']
g.escreve(['cavalo'],[g.faz('cavalo')],sys.argv[1])
