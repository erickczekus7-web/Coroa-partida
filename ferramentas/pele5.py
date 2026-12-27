# pedra (lascas, rachaduras, quinas claras, veios de luz) e musgo
def celas9(p,s,seed):  # placas de tamanho parecido, sem pontos amontoados
    r_=np.random.default_rng(seed);a=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1);n=int(a.sum()/2/s**2*6)+20;c=P[I[r_.choice(len(I),n,p=a/a.sum()),0]];t=cKDTree(c);viva=np.ones(n,bool)
    for i in range(n):
        if viva[i]:k=[j_ for j_ in t.query_ball_point(c[i],s*.80) if j_>i];viva[k]=False
    c=c[viva];d,i=cKDTree(c).query(p,k=2,workers=-1);return (d[:,1]-d[:,0])/(d[:,1]+d[:,0]+1e-9),r_.random(len(c))[i[:,0]]
if GOL:
    pd=pt+.016*np.stack([ruido(pt,24.,a)-.5 for a in(1.,2.,3.)],1)*2;F1,t1=celas9(pd,.135 if PED else .110 if ROC else .100,12);F2,t2=celas9(pd,.052,21);F3,t3=worley(pt,.0075,33);boc_=boca9(pt);longe=ss(.012,.03,boc_)*ss(.004,.02,olhod(pt))
    r1=ss(.032,.008,F1)*longe*ss(.40,.55,ruido(pt,8.,17.));r2=ss(.050,.012,F2)*longe*ss(.56,.68,ruido(pt,11.,27.));qn=np.clip((sdf(pt-nt*.011)+.011)/.011,0,1)**1.2;gr_=ss(.55,.85,t3)*ss(.0,.4,F3);poro=ss(.82,.90,t3)*ss(.15,.45,F3);cu=ss(.02,.0,np.abs(F1-.10))*longe*(1-r1)
    lz=luz9(pt,nt);ru=runas9(pt,nt)
    alt=-1.5*r1-.9*r2+.35*(gr_-.4)-.9*poro+.35*nn_(g4)+.22*nn_(g1)+.18*nn_(g3)+.25*qn-1.4*ss(.0055,.002,boc_)-.8*ru
    C=C*(1+.13*nn_(g1)+.10*nn_(g3)+.07*nn_(g4))[:,None]*(1-.20*poro)[:,None]*(1+.10*(t2-.5))[:,None]*(1+.16*(t1-.5))[:,None];C=C*(1-r1*.62)[:,None]*(1-r2*.38)[:,None];C=C+(hx('f2e8d4')-C)*(np.clip(qn*.85+cu*.16,0,1)*.62)[:,None]
    tom=V([.26,.25,.34]);LZ9=np.zeros((len(pt),4))
    if ROC or SAN:
        F4,t4=celas9(pd,.085 if ROC else .072,44);v1=ss(.055,.012,F4)*lz*longe;ha_=ss(.30,.02,F4)*lz*longe;k=np.clip(ha_*(.22 if ROC else .32),0,1);C=C*(1-k)[:,None]+hx('e07a14')*k[:,None];alt=alt-1.1*v1
        if SAN:
            m9=(np.abs(pt[:,0])/.105+np.abs(pt[:,1]-.655)/.125)+9*((pt[:,2]<.07)|(nt[:,2]<.1));v1=np.maximum(v1,ss(1.05,.92,m9)*(.62+.38*ss(.10,.03,np.abs(np.mod(m9*3.5,1)-.5))));k=ss(1.9,.9,m9)*.7;C=C*(1-k)[:,None]+hx('e07a14')*k[:,None];v1=np.maximum(v1,ru)
            d_=pt-ARC;r_=np.hypot(d_[:,0],d_[:,1]);k=ss(AI+.045,AI,r_)*(pt[:,2]<-.12)*(r_>AI-.03)*.75;C=C*(1-k)[:,None]+hx('f09a1c')*k[:,None]
        C=C*(1-v1)[:,None]+(hx('ff9614')*(1-ss(.5,1.,v1))[:,None]+hx('ffd048')*ss(.5,1.,v1)[:,None])*v1[:,None];LZ9=v1;oq=1-(1-oq)*(1-v1)
else:
    F1,t1=worley(pt,.0110,12);F3,t3=worley(pt,.0050,21);alt=(.45 if VRX else .75)*(ss(.0,.6,F1)-.6)+(.35 if VRX else .55)*(ss(.0,.6,F3)-.6)+.55*st(g2)+.25*nn_(g3);C=C*(1+.16*nn_(g1))[:,None]*(1+.12*nn_(g3))[:,None]*(1+.14*st(g2))[:,None]*(1-(.14 if VRX else .36)*(1-ss(.0,.35,F1)))[:,None]*(1+(.16 if VRX else .42)*(t1-.5))[:,None];C=C+(hx(PAL[3])-C)*(ss(.75,.95,t3)*.30)[:,None];tom=V([.20,.26,.06])
