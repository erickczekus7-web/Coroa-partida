# pelo branco pintado em mechas finas e pele fria com poros e dobras
sk=pele9(pt,nt);F1,t1=worley(pt,.0062,12);f1=fios(pt,ft,.0070,.050,14);f2=fios(pt,ft,.0032,.030,14);f3=fios(pt,ft,.0015,.016,12)
alt=(1-sk)*(.60*st(f1)+.55*st(f2)+.35*st(f3))+sk*(.30*(ss(.05,.5,F1)-.7)+.25*nn_(g4)+.18*st(f2));C=C*(1+(1-sk)*(.10*st(f1)+.12*st(f2)+.08*st(f3))+sk*(.07*nn_(g1)+.05*nn_(g3)+.05*st(f2)-.07*(1-ss(.03,.35,F1))))[:,None];tom=V([.42,.44,.82]) if GLN else V([.44,.38,.66])
