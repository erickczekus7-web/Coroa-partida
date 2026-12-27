# textura de Carangax, gnomos e Lumbraxa (no lugar de pele.py)
C=np.clip(C,0,1);st=lambda g:np.clip((g-g.mean())/(g.std()*2.2),-1,1);nn_=lambda g:np.clip((g-.5)*3,-1,1);oq=oclusao(pt,nt)
exec(open('pele.py').read().split('def risca')[0].split('no lugar dos fios de pelo)')[1])
g1=ruido(pt,22.,2.);g2=fios(pt,ft,.0045,.045,12);g3=ruido(pt,330.,3.);g4=ruido(pt,90.,5.)
if CGX:  # placa grossa: grãos, riscos e sulcos
    F1,t1=worley(pt,.0135,12);F3,t3=worley(pt,.0060,21);rn_=runas(pt,nt);gr_=ss(.40,.80,F1)*(t1>.35);casca=ss(.02,.0,np.abs(elip(pt,KC,KR)))*(pt[:,1]>.34);r_=np.hypot(pt[:,0]/.365,(pt[:,2]+.085)/.315);an_=np.sin((r_+.06*nn_(g1))*40)*casca
    alt=.55*gr_+.25*(ss(.1,.6,F3)-.6)+.30*nn_(g4)+.30*st(g2)+.35*an_;alt=alt*(1-.8*rn_)-1.2*np.maximum(0,rn_-.3);C=C*(1+.10*nn_(g1))[:,None]*(1+.08*nn_(g3))[:,None]*(1+.07*st(g2))[:,None]*(1+.07*an_)[:,None]*(1-.08*(1-ss(.02,.3,F1)))[:,None];C=C+(np.clip(C*1.22+.03,0,1)-C)*(gr_*.6)[:,None];tom=V([.50,.12,.14])
elif GOL or MUS or GEL:exec(open('pele6.py' if GEL else 'pele5.py').read())
elif MAN or MON:exec(open('pele4.py').read())
elif RAN:  # pele molhada com verruguinhas
    F1,t1=worley(pt,.0105,12);F3,t3=worley(pt,.0048,21);pt_=pintas7(pt);gr_=ss(.42,.85,F1)*(t1>.55)*ss(-.1,.5,nt[:,1]);alt=.60*gr_+.55*pt_+.22*(ss(.1,.6,F3)-.6)+.05*st(g2)+.05*nn_(g3);C=C*(1+.10*nn_(g1))[:,None]*(1+.02*nn_(g3))[:,None]*(1+.02*st(g2))[:,None]*(1-.05*(1-ss(.02,.3,F3)))[:,None];C=C+(np.clip(C*1.18+.02,0,1)-C)*(gr_*.6)[:,None];tom=V([.16,.40,.20])
else:  # gnomo: pele com poros, pano com trama, couro rachado
    ca,bo,ma,br=regioes(pt);co_=np.clip(bo,0,1);pn=np.clip(ca+ma,0,1);pl=np.clip(1-co_-pn,0,1);F1,t1=worley(pt,.0062,12);F2,t2=worley(pt,.0190,13);tr=np.sin(pt[:,1]*1450)*np.sin((pt[:,0]+pt[:,2])*1450);do=np.sin(pt[:,1]*(150 if PI else 95)+9*ruido(pt,9.,2.)+3*np.arctan2(pt[:,0],pt[:,2]))
    alt=pl*(.26*(ss(.05,.5,F1)-.7)+.16*nn_(g4)+.05*st(g2)+.06*nn_(g3))+pn*(.45*tr+.75*do+.25*nn_(g4))+co_*(.70*(ss(.0,.16,F2)-.8)+.35*nn_(g4)+.25*nn_(g3));C=C*(1+pl*(.09*nn_(g1)+.025*nn_(g3)+.01*st(g2)-.06*(1-ss(.03,.35,F1)))+pn*(.10*tr+.12*do+.08*nn_(g3))+co_*(.12*nn_(g1)+.10*nn_(g3)-.16*(1-ss(.0,.10,F2))))[:,None];tom=V([.22,.24,.52])*pl[:,None]+V([.30,.20,.16])*(1-pl)[:,None]
C=np.clip(C*1.06*(oq[:,None]**.9+(1-oq[:,None]**.9)*tom),0,1)
exec(open('rico9.py').read())
