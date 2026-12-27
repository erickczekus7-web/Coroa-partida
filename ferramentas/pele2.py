# textura dos corpos livres (no lugar de pele.py)
C=np.clip(C,0,1);st=lambda g:np.clip((g-g.mean())/(g.std()*2.2),-1,1);rn_=runas(pt,nt)
oq=oclusao(pt,nt)
exec(open('pele.py').read().split('def risca')[0].split('no lugar dos fios de pelo)')[1])
if ESPI:  # nuvem esculpida: sulcos compridos que seguem a névoa e pelinho fino por cima
    g1=fios(pt,ft,.0160,.120,14);g2=fios(pt,ft,.0065,.055,14);g3=fios(pt,ft,.0022,.022,12);corpo_=1-np.clip(ss(.03,.0,rolos(pt,TOPO,.022))+ss(.03,.0,rolos(pt,CHAO,.016)),0,1);alt=st(g1)*(1.5-.8*corpo_)+st(g2)*(.85-.15*corpo_)+st(g3)*.34;C=C*(1+st(g2)*.055+st(g3)*.045)[:,None];alt=alt*(1-.8*rn_)+1.6*rn_
    C=C*(oq[:,None]**.9*V([1.,1.,1.])+(1-oq[:,None]**.9)*V([.62,.50,.92]))
else:  # pele lisa e molhada (tubarões) ou casca pintada com poros (caranguejo)
    F1,t1=worley(pt,.0052 if TUB else .0120,12) if 'worley' in globals() else (None,None)
    g1=ruido(pt,22.,2.);g2=fios(pt,ft,.0040,.040,12);g3=ruido(pt,330.,3.);g4=ruido(pt,90.,5.);e1=1-ss(.03,.30,F1);nn_=lambda g:np.clip((g-.5)*3,-1,1)
    C=C*(1+.10*nn_(g1))[:,None]*(1+(.075 if TUB else .035)*st(g2))[:,None]*(1+.06*nn_(g3))[:,None]*(1+(.0 if TUB else .09)*nn_(g4))[:,None]
    alt=(st(g2)*.35+.10*nn_(g3)+.10*(ss(0,.4,F1)-.6)) if TUB else .22*nn_(g4)+.16*nn_(g1)+.16*nn_(g3)-.30*e1*(t1>.80)
    alt=alt*(1-.7*rn_)-1.1*np.maximum(0,rn_-.3)
    if CAR:  # casca: anéis de crescimento e grãozinhos
        r_=np.hypot(pt[:,0]/.35,(pt[:,2]+.04)/.27);cs_=ss(.29,.33,pt[:,1])*(np.abs(pt[:,0])<.35)*(elip(pt,KC,KR)<.02);an_=np.sin((r_+.05*nn_(g1))*46)*ss(.25,.6,r_)*cs_;F3,t3=worley(pt,.0175,21);gr_=ss(.42,.80,F3)*(t3>.45);alt=alt+.30*an_+.75*gr_-.10;C=C*(1+.055*an_)[:,None];C=C+(np.clip(C*1.18+.03,0,1)-C)*(gr_*.75)[:,None]
    if CAR:C=C*(1-.12*e1*(t1>.80))[:,None]
    C=C*(oq[:,None]**.9+(1-oq[:,None]**.9)*(V([.28,.50,.62]) if TUB else V([.55,.16,.14])))
C=np.clip(C*(.845 if ESPI else 1.10 if ESP!='tubaris' else .96),0,1)
exec(open('rico9.py').read())
