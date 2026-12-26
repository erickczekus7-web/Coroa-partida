# textura dos corpos livres (no lugar de pele.py)
C=np.clip(C,0,1);st=lambda g:np.clip((g-g.mean())/(g.std()*2.2),-1,1);rn_=runas(pt,nt)
if ESPI:
    g1=fios(pt,ft,.0075,.050,14);g2=fios(pt,ft,.0032,.028,14);g3=fios(pt,ft,.0015,.014,12);alt=st(g1)*.55+st(g2)*.5+st(g3)*.3;C=C*(1+st(g1)*.10+st(g2)*.09+st(g3)*.06)[:,None]*V([1,.985,1.01]);alt=alt*(1-.7*rn_)
else:
    exec(open('pele.py').read().split('def risca')[0].split('no lugar dos fios de pelo)')[1])
    F1,t1=worley(pt,.0105 if TUB else .0190,11);F2,t2=worley(pt,.0042 if TUB else .0062,12);g1=ruido(pt,24.,2.);g3=ruido(pt,320.,3.);e1=1-ss(.02,.26,F1);e2=1-ss(.02,.34,F2);kf=.10
    C=C*(1-kf*e1)[:,None]*(1-.13*e2)[:,None]*(1+.10*(t1-.5)+.10*(t2-.5))[:,None]*(1+.16*np.clip((g1-.5)*3,-1,1))[:,None]*(1+.07*np.clip((g3-.5)*3,-1,1))[:,None]
    alt=.35*(ss(0,.34,F1)-.7)+.50*(ss(0,.4,F2)-.6)+.35*np.clip((g1-.5)*3,-1,1)+.12*np.clip((g3-.5)*4,-1,1);alt=alt*(1-.7*rn_)-1.0*np.maximum(0,rn_-.3)
    if CAR:sul=ss(.10,.02,np.abs(np.mod((pt[:,1]-.36)/.034+.25*np.sin(pt[:,2]*9),1)-.5))*ss(.44,.36,pt[:,1])*(np.abs(pt[:,0])<.30)*(pt[:,2]<.12)*.5;alt=alt-sul;C=C*(1-.18*sul)[:,None]
    alt=alt*1.35
C=np.clip(C*(1.06 if ESPI else 1.14)*oclusao(pt,nt)[:,None]**(.55 if ESPI else .75),0,1)
