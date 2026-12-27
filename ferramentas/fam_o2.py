# pesos, cores e regiões dos golens e dos bichos de musgo
sg9=lambda g:np.clip((g-g.mean())/(g.std()*2.2+1e-6),-1,1);mix9=lambda c,k,w:c*(1-np.clip(w,0,1))[:,None]+hx(k)*np.clip(w,0,1)[:,None]
def runas(p,n):return np.zeros(len(p))
if GOL:
    def pesos(p):  # pedra rígida, com passagem curta entre pedras de ossos diferentes
        p=np.ascontiguousarray(p,'f8');W=np.zeros((len(p),NJ));B=np.unique(POS);D9=np.stack([_pedras(p,PS[POS==b],PF,.006,0.)[0] for b in B],1);W[:,B]=np.exp(-np.minimum((D9-D9.min(1,keepdims=True))/.0065,30));W[W<.02]=0;return W/W.sum(1,keepdims=True)
    def fluxo(p,n):f=np.stack([0*p[:,0],-1+0*p[:,0],-.2+0*p[:,0]],1);return nz(f-n*(f*n).sum(1,keepdims=True))
    BOC=dict(pedrin=(.531,2.4,.088,.20),rochelon=(.868,.0,.036,.10),sanctelon=(.806,3.2,.052,.10))[ESP]
    def boca9(p):y,k,l,z=BOC;ax_=np.abs(p[:,0]);e=np.maximum(ax_-l,0);return np.hypot(p[:,1]-(y-k*np.minimum(ax_,l)**2),e)+9*(p[:,2]<z)
    GLI=[[(0,-1),(0,1)],[(-.6,1),(.6,1)],[(-.6,-1),(.6,-1)],[(-.4,0),(.4,0)]]
    GLA=[[[(-.6,-.7),(-.6,.7),(.6,.7),(.6,-.7),(-.6,-.7)],[(-.2,0),(.2,0)]],[[(0,-.8),(0,.8)],[(-.6,.3),(0,.8),(.6,.3)]],[[(-.6,.6),(.6,.6)],[(-.6,0),(.6,0)],[(0,0),(0,-.7)]],[[(0,.8),(.6,0),(0,-.8),(-.6,0),(0,.8)]],[[(-.5,-.7),(-.5,.7),(.5,0),(-.5,-.7)]],[[(-.6,-.6),(-.1,.7),(.5,-.6)],[(-.4,-.1),(.3,-.1)]]]
    def runas9(p,n):  # letras de luz do Sanctelon
        k=np.zeros(len(p))
        if not SAN:return k
        q=_ag(p);sg=lambda x,y,L,s:ss(.0062/s,.0030/s,dlin(x/s,y/s,L))
        k=sg(q[:,0]-.440,q[:,1]-.420,GLI,.055)*(n[:,2]>.25)*(q[:,2]>.05)
        k=np.maximum(k,sg(q[:,0]-.165,q[:,1]-.262,GLI,.030)*(n[:,2]>.3));k=np.maximum(k,sg(q[:,0]-.172,q[:,1]-.150,GLA[0],.030)*(n[:,2]>.3)*(q[:,1]>.10));k=np.maximum(k,sg(p[:,0],p[:,1]-.998,GLA[3],.024)*(n[:,2]>.2)*(p[:,2]>.04))
        d=p-ARC;r=np.hypot(d[:,0],d[:,1]);g=np.degrees(np.arctan2(d[:,0],d[:,1]));pa=208/(NB-1);i=np.round((g+104)/pa).astype(int);l=np.radians((g+104)-i*pa)*r;fr=(n[:,2]>.7)*(d[:,2]>.02)*(np.abs(p[:,2]-ARC[2])<.07)*(r>AI+.02)*(r<AO-.012)*(np.abs(i-9)>1)
        for m in range(6):k=np.maximum(k,sg(l,r-(AI+AO)/2-.002,GLA[m],.036)*fr*(np.mod(i*5+1,6)==m))
        return k
    def luz9(p,n):  # onde a rachadura brilha
        if PED:return np.zeros(len(p))
        q=_ag(p);b=POS[qual9(p)[1]];z=ruido(p,6.5,4.);br=np.isin(b,(4,5,6,7))
        if ROC:return br*ss(.50,.62,z)*(q[:,1]<.72)*.9+(b==1)*ss(.56,.66,z)*.9
        ar=(p[:,2]<-.12);ch=ss(.26,.10,np.hypot(p[:,0],(p[:,1]-.655)*.9))*(p[:,2]>.05);return np.where(ar|(b==2),0,np.clip(ss(.49,.62,z)+ch,0,1))
elif VRX:
    def pesos(p):
        W=np.zeros((len(p),NJ));z=-p[:,2];K=[-.30,-.14,.10,.26,.42,.58];B=[2,1,1,12,13,14]
        for a in range(6):W[:,B[a]]+=np.interp(z,K,np.eye(6)[a])
        return W
    def fluxo(p,n):f=np.stack([np.sign(p[:,0])*.35,-.35+0*p[:,0],-1+0*p[:,0]],1);return nz(f-n*(f*n).sum(1,keepdims=True))
else:
    def pesos(p):
        W=np.zeros((len(p),NJ));W[:,1]=1;_doma(W,ss(.655,.705,p[:,1])*(np.abs(p[:,0])<.125),2);a=p.copy();a[:,0]=np.abs(a[:,0]);dc=corpo9(a.astype('f4'));dR=rolos(p.astype('f4'),RAS,.010);dA=np.minimum(rolos(p.astype('f4'),BRS[-1],.012),rolos(p.astype('f4'),BRS[1],.012))
        for s,b in((-1,4),(1,6)):
            q=p*V([s,1,1]);d=rolos(p.astype('f4'),BRS[s],.012);m=ss(.012,-.012,d-np.minimum(dc,dR))*ss(.105,.135,q[:,0]);t=ss(.475,.415,q[:,1]);_doma(W,m*(1-t),b);_doma(W,m*t,b+1)
        d,u,_,c=rolou(p,RAS,.010);m=ss(.012,-.010,d-np.minimum(dc,dA))*ss(.33,.27,p[:,1]);t=ss(.21,.11,p[:,1]);g=(c.astype(int)%4)
        for k in range(4):w=m*(g==k);W*=(1-w)[:,None];W[:,15+2*k]+=w*(1-t);W[:,16+2*k]+=w*t
        return W/W.sum(1,keepdims=True)
    def fluxo(p,n):f=np.stack([.3*np.sin(p[:,1]*30),-1+0*p[:,0],.3*np.cos(p[:,1]*26)],1);return nz(f-n*(f*n).sum(1,keepdims=True))
corz_o=corz
def corz(p,n,cabz):
    z0=np.zeros(len(p));c=np.tile(hx(PAL[0]),(len(p),1))
    if cabz:return c,z0,z0,z0
    od=olhod(p);r1=ruido(p,9.);r2=ruido(p,34.,9.);r3=ruido(p,130.,3.)
    if GOL:
        _,i,e=qual9(p);tn=np.random.default_rng(2).uniform(-1,1,len(PS))[i];c=mix9(c,PAL[1],ss(.42,.72,r1)*.50+ss(.1,-.8,n[:,1])*.35);c=mix9(c,PAL[2],ss(.5,.8,ruido(p,7.,4.))*.35+ss(.35,1.,n[:,1])*.45);c=mix9(c,PAL[3],ss(.58,.75,ruido(p,5.,13.))*.38);c=c*(1+.075*tn)[:,None]
        c=mix9(c,PAL[1],ss(.55,.8,r2)*.35);c=mix9(c,PAL[2],ss(.62,.8,r3)*.30);c=mix9(c,'6a5038',ss(.10,.0,p[:,1]+.03*(r1-.5))*.40);c=mix9(c,'2a2622',ss(.0055,.0008,e)*.80)
        c=mix9(c,'241c18',ss(.0055,.0022,boca9(p))*.92);c=mix9(c,PAL[2],ss(.004,.0,np.abs(boca9(p)-.0085))*.45);c=mix9(c,LIVO[3],ss(.011,.001,od)*.95*(p[:,2]>.05))
    else:
        f_=fluxo(p,n);g1=sg9(fios(p,f_,.010,.05,12));c=mix9(c,PAL[1],ss(.42,.75,r1)*.45+ss(.1,-.7,n[:,1])*.55);c=mix9(c,PAL[2],ss(.45,.8,ruido(p,8.,4.))*.40+ss(.2,.95,n[:,1])*.45);c=mix9(c,PAL[2],ss(.1,.8,g1)*.35);c=mix9(c,PAL[1],ss(-.1,-.8,g1)*.40);c=mix9(c,PAL[3],ss(.60,.75,r2)*.35)
        if VRX:a_,u,x=anel9(p);c=mix9(c,PAL[1],ss(.22,.0,np.minimum(x,1-x))*ss(.27,.36,u)*.95);c=mix9(c,PAL[2],ss(.25,.5,x)*ss(.8,.5,x)*ss(.27,.36,u)*ss(-.1,.6,n[:,1])*.35);c=mix9(c,'3c4a0c',ss(.07,.0,p[:,1])*.55)
        else:c=mix9(c,'2c3a0a',ss(.0,.010,-bocal(p)+.006)*.95)
        c=mix9(c,LIVO[3],ss(.012 if VRX else .010,.001,od)*.92*(p[:,2]>.05))
    return np.clip(c,0,1),z0,z0,z0
