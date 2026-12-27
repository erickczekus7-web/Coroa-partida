# pesos, direção do pelo e cores do povo do gelo
sg9=lambda g:np.clip((g-g.mean())/(g.std()*2.2+1e-6),-1,1);mix9=lambda c,k,w:c*(1-np.clip(w,0,1))[:,None]+hx(k)*np.clip(w,0,1)[:,None]
def runas(p,n):return np.zeros(len(p))
def pesos(p):
    D=partes9(p);B=list(D);M=np.stack([D[b] for b in B],1);W=np.zeros((len(p),NJ));W[:,B]=np.exp(-np.minimum((M-M.min(1,keepdims=True))/(.022 if GLN else .014),30));W[W<.02]=0
    if YET:k=ss(.030,-.006,elip(HL_(p),(0,-.095,.075),(.044,.028,.060))*HM)*(p[:,2]>HC[2]+.02)*(HL_(p)[:,1]<-.070)*.75;W[:,3]+=W[:,2]*k;W[:,2]*=1-k
    return W/W.sum(1,keepdims=True)
def fluxo(p,n):
    z0=0*p[:,0];sx=np.sign(p[:,0])
    if GLN:
        q=p-V([0,.475,.10]);f=nz(q*V([1,1,.6]));k=ss(.42,.26,p[:,1])[:,None];f=f*(1-k)+np.stack([sx*.30+p[:,0]*.6,-1+z0,.10+z0],1)*k;b=ss(.10,-.15,p[:,2])[:,None];f=f*(1-b*.6)+V([0,-.75,-.55])*b*.6
    else:
        f=np.stack([sx*.12,-1+z0,-.10+z0],1);q=HL_(p);c=ss(-.13,-.10,q[:,1])[:,None]*(p[:,1]>NEC-.03)[:,None];g=nz(q-V([0,-.03,.12]))+V([0,.05,-.55]);f=f*(1-c)+g*c
        D=partes9(p)
        for s,b in((-1,(4,5)),(1,(6,7))):
            for i,k in enumerate(b):m=ss(.010,-.010,D[k]-np.min([D[x] for x in D if x not in b],0))[:,None];f=f*(1-m)+nz(BR7[s][i+1]-BR7[s][i])*m
    return nz(f-n*(f*n).sum(1,keepdims=True))
def pele9(p,n):  # onde a pele aparece (rosto, mãos, pés, peito), 1 = sem pelo
    if GLN:q=_ag(p);return np.maximum(ss(.010,-.004,bra9(q.astype('f4'))-np.minimum(cor9(q.astype('f4')),cab9(q.astype('f4'))))*ss(.030,.045,rolos(q,DGL,.006)*-1+.045),ss(.075,.05,p[:,1])*ss(.17,.21,p[:,2]))
    q=HL_(p);a=np.abs(q[:,0]);r=ss(.074,.056,np.hypot(q[:,0]*1.02,(q[:,1]+.030)*.84))*(q[:,2]>.02)*(p[:,1]>NEC);r=np.maximum(r,ss(.082,.092,a)*(np.abs(q[:,1]-.01)<.07)*(p[:,1]>NEC));pf=p.astype('f4')
    m=np.maximum(ss(.012,.0,punho_(pf)),ss(.012,.0,aberta_(pf)));t=ss(.085,.060,p[:,1]);r=np.maximum(np.maximum(r,m),t)
    pe=ss(TR[0][1][0]*.95,TR[0][1][0]*.60,np.abs(p[:,0]))*ss(.25,.55,n[:,2])*ss(CIN-.02,CIN+.02,p[:,1])*ss(NEC,NEC-.03,p[:,1]);return np.maximum(r,pe*(.95 if YTR else .60))
def corz(p,n,cabz):
    z0=np.zeros(len(p));c=np.tile(hx(PAL[0]),(len(p),1))
    if cabz:return c,z0,z0,z0
    od=olhod(p);r1=ruido(p,9.);r2=ruido(p,34.,9.);g1=sg9(fios(p,fluxo(p,n),.010,.06,12));sk=pele9(p,n)
    c=mix9(c,PAL[1],ss(.45,.78,r1)*.35+ss(.15,-.75,n[:,1])*.65);c=mix9(c,PAL[2],ss(.1,.95,n[:,1])*.70);c=mix9(c,PAL[2],ss(.1,.8,g1)*.45);c=mix9(c,PAL[1],ss(-.1,-.8,g1)*.50)
    if GLN:
        c=mix9(c,PAL[3],ss(.34,.10,p[:,1])*.35);s=np.tile(hx('dfe2f6'),(len(p),1));s=mix9(s,'9aa4dc',ss(.3,-.6,n[:,1])*.6);c=c*(1-sk*.7)[:,None]+s*(sk*.7)[:,None];q=_ag(p);c=mix9(c,PAL[3],ss(.045,.004,od)*.60);c=mix9(c,PAL[3],ss(.055,.02,np.abs(p[:,1]-.345+.25*np.abs(p[:,0])**2))*(p[:,2]>.05)*.55)
    else:
        q=HL_(p);a=np.abs(q[:,0]);s=np.tile(hx(PLS[0]),(len(p),1));s=mix9(s,PLS[1],ss(.25,-.65,n[:,1])*.70+ss(.45,.75,r2)*.22);s=mix9(s,PLS[2],ss(.35,1.,n[:,1]+.5*n[:,2])*.55);c=c*(1-sk*.88)[:,None]+s*(sk*.88)[:,None]
        fr=(p[:,1]>NEC)*(q[:,2]>.03);c=mix9(c,PLS[1],ss(.030,.004,od)*fr*.75);c=mix9(c,PLS[3],ss(.0055,.0015,np.abs(a-.020-.42*np.maximum(-.010-q[:,1],0)-.012))*ss(.0,-.02,q[:,1])*ss(-.075,-.055,q[:,1])*fr*.55);c=mix9(c,'2a1838',ss(.0045,.0,bocal(p))*fr*.92);c=mix9(c,PLS[3],ss(.010,.003,np.hypot(a-.013,(q[:,1]+.036)*1.1))*(q[:,2]>.105)*.85)
        for k in range(3):c=mix9(c,PLS[1],ss(.0045,.001,np.abs(q[:,1]-.062-.012*k+.25*a))*(a<.045)*fr*.40)  # rugas da testa
        t=V(TR[0][0]);pe=(p[:,1]<NEC)*(n[:,2]>.2)*(p[:,1]>CIN);c=mix9(c,PLS[1],ss(.0075,.001,np.abs(p[:,0]))*pe*.55);c=mix9(c,PLS[1],ss(.012,.002,np.abs(p[:,1]-(t[1]-TR[0][1][1]*.40+.6*p[:,0]**2)))*pe*(np.abs(p[:,0])<TR[0][1][0]*.8)*.55);c=mix9(c,PLS[3],ss(.0085,.0050,np.hypot(np.abs(p[:,0])-TR[0][1][0]*.50,p[:,1]-t[1]+.012))*pe*.55)
        pf=p.astype('f4')
        for d in(np.minimum(rolos(p,DMS,.004),9),):c=mix9(c,PLS[1],ss(.0,.35,np.sin(p[:,1]*420)*.5+.5)*ss(.006,.0,d)*.22)
    c=mix9(c,LIVO[3],ss(.0070 if GLN else .0050,.0005,od)*.95*(p[:,2]>.05));return np.clip(c,0,1),z0,z0,z0
