# textura dos louva-a-deus (casca lisa com veios) e dos monges (madeira entalhada e pano)
if MAN:
    F1,t1=worley(pt,.0110,12);F3,t3=worley(pt,.0050,21);rb=ruido(pt,60.,5.);alt=.22*(ss(.0,.22,F1)-.8)+.20*(ss(.05,.5,F3)-.6)+.22*st(g2)+.18*nn_(rb);C=C*(1+.09*nn_(g1))[:,None]*(1+.05*nn_(g3))[:,None]*(1+.06*st(g2))[:,None]*(1-.09*(1-ss(.0,.20,F1)))[:,None];tom=V([.10,.34,.20])
else:
    ca=regm(pt);l,f,w=madeira7(pt,1. if ZEN else 1.25);tr=np.sin(pt[:,1]*1300)*np.sin((pt[:,0]+pt[:,2])*1300);do=dob_(pt);ra=ss(.010,.002,np.abs(ruido(pt*V([1,.45,1]),9. if ZEN else 7.,21.)-.5))*ss(.55,.68,ruido(pt,6.,2.))
    alt=(1-ca)*(-.55*l+.50*(f-.5)*2-1.3*ra+.10*nn_(g3))+ca*(.30*tr+.85*do+.20*nn_(g4));C=C*(1+(1-ca)*(.10*nn_(f)+.05*nn_(g3))+ca*(.07*tr+.05*nn_(g3)))[:,None];tom=V([.42,.20,.10])*(1-ca)[:,None]+V([.44,.32,.22])*ca[:,None]
