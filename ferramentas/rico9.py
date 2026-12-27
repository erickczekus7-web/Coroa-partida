# acabamento rico (régua: Solvexa): manchas em três escalas, grãos, poros, vincos e marcas de uso nas peles sem pelo
RQ={'tubalin':(.20,.30,.55,.0052,.55,'0c5a70','8ff0ea',.35),'tubaris':(.16,.20,.45,.0056,.35,'0e4a80','b4fbf6',.30),'carangui':(.20,.34,.80,.0105,.45,'7a1206','ffb878',.55),'carangax':(.16,.22,.40,.0100,.45,'5a0c06','ffa860',.35),'lumbraxa':(.22,.30,.75,.0085,.45,'2c6a10','d8f070',.55),'veldrava':(.22,.32,.80,.0085,.55,'24580e','d0ec60',.55),'pirolin':(.13,.24,.55,.0058,.30,'2a5698','a8d8ff',.40),'pirotek':(.16,.30,.65,.0062,.60,'204880','98ccf4',.55),'mogulao':(.16,.30,.65,.0068,.60,'204880','98ccf4',.55),'voltixa':(.15,.24,.45,.0075,.35,'14501c','d4f070',.35),'tormantis':(.16,.26,.50,.0080,.45,'104018','c8ec60',.40)}.get(ESP)
if RQ:
    km,kg,ka,es,kv,sombra,luzc,kf=RQ;am=np.ones(len(pt)) if not GNO else np.clip(1-sum(regioes(pt)[:3]),0,1);am=am*ss(.0,.010,olhod(pt));am=am*(1 if not TUB else ss(-.001,.006,bocat(pt)))
    m1,m2,m3=ruido(pt,6.5,41.),ruido(pt,15.,42.),ruido(pt,39.,43.);q9=pt+.004*np.stack([ruido(pt,60.,a)-.5 for a in(1.,2.,3.)],1);F7,t7=worley(q9,es,77);F8,t8=worley(q9,es*2.6,78)
    sul=ss(.17,.0,F7);gra=ss(.30,.85,F7);mt=.55*nn_(m1)+.45*nn_(m2)+.35*nn_(m3)
    C=C*(1+km*mt*am)[:,None]*(1-kg*.62*sul*am)[:,None]*(1+kg*.30*(gra-.4)*am)[:,None]*(1+.13*(t7-.5)*am)[:,None]
    e=ss(.52,.74,.6*m1+.4*m2)*am*.34;C=C*(1-e)[:,None]+hx(sombra)*e[:,None]*.9+0*C                       # manchas fundas
    e=ss(.60,.84,.5*ruido(pt,9.,51.)+.5*ruido(pt,24.,52.))*am*.34*ss(-.2,.6,nt[:,1]);C=C*(1-e)[:,None]+hx(luzc)*e[:,None]
    e=ss(.90,.965,t7)*gra*am*kf;C=C*(1-e)[:,None]+hx(luzc)*e[:,None];e=ss(.90,.965,1-t7)*gra*am*kf*.8;C=C*(1-e)[:,None]+hx(sombra)*e[:,None]   # sardas claras e escuras
    u9=np.abs(ruido(pt*V([1.,1.7,1.]),11.,61.)+.42*ruido(pt,27.,62.)-.71);vin=ss(.026,.004,u9)*ss(.42,.60,ruido(pt,5.,63.))*am*kv;C=C*(1-.42*vin)[:,None]             # vincos
    a9=ka*am*(.85*(gra-.45)-.95*sul+.35*(ss(.2,.7,F8)-.5)+.22*nn_(ruido(pt,150.,9.)))-1.0*vin;alt=alt+a9
    if TUB:  # riscos de mordida e poros do focinho
        for k in range(16):
            r9=np.random.default_rng(90+k);c=P[r9.integers(len(P))]
            if c[1]<yc or abs(c[0])<.03:continue
            d9=nz(r9.normal(size=3));w9=pt-c;t9=np.clip(w9@d9,-.05,.05);x9=np.linalg.norm(w9-t9[:,None]*d9+.004*np.sin(t9*60)[:,None]*V([0,1,0]),axis=1);e=ss(.0030,.0008,x9)*ss(.05,.03,np.abs(w9@d9));C=C*(1-.55*e)[:,None]+hx('d8fbf6')*(.55*e)[:,None];alt=alt-1.1*e
    C=np.clip(C*(.94+.10*oq)[:,None]**1.6,0,1)
