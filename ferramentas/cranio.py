# caveira usada pelo Ossorio e pelo Ossavar; q em coordenadas da cabeça (x = lado, y = cima, z = frente), do tamanho do Ossorio
def cranio(q):
    a=np.concatenate([np.abs(q[...,:1]),q[...,1:]],-1);d=eli(q,(0,.004,-.018),(.120,.114,.138));d=un(d,eli(q,(0,.022,.055),(.100,.088,.074)),.04)
    d=un(d,caps(a,(.004,-.017,.128),(.094,.030,.084),.0195,.0165),.016);d=un(d,caps(a,(.086,-.052,.082),(.101,-.044,.0),.0150,.0105),.020);d=un(d,caps(a,(.062,-.078,.100),(.090,-.050,.076),.014,.014),.02)
    d=un(d,eli(q,(0,-.094,.094),(.056,.042,.051)),.030);d=un(d,caps(q,(0,-.016,.122),(0,-.050,.139),.013,.010),.014)
    d=-un(-d,eli(a,(.126,-.012,.062),(.022,.042,.042)),.022);ro=nz(V((.10,-.02,1.)))
    s=eli((a-V((.0475,-.0345,.118),f4))@V([[np.cos(.34),np.sin(.34),0],[-np.sin(.34),np.cos(.34),0],[0,0,1]]).T.astype(f4),(0,-.002,0),(.0390,.0275,.060));d=-un(-d,s,.010)
    d=-un(-d,un(eli(a,(.0095,-.074,.146),(.0085,.015,.034)),eli(q,(0,-.060,.146),(.0065,.013,.030)),.006),.004);return d
AR_=[(.0095,.1445),(.0265,.1385),(.0405,.1245),(.0490,.1060)]
def dentes(q,mand=0):
    a=np.concatenate([np.abs(q[...,:1]),q[...,1:]],-1);d=np.full(q.shape[:-1],9.,f4)
    for k,(x,z) in enumerate(AR_):
        x_=x*.93 if mand else x;z_=z-.010 if mand else z;y0,y1=((-.172,-.147) if mand else (-.100,-.131));e=.004 if (k==2 and not mand) else 0;d=np.minimum(d,cx(a,(x_,(y0+y1)/2-e/2,z_),(.0068,abs(y1-y0)/2+e/2+.003,.0055),.0040))
    return d
def mandibula(q):
    a=np.concatenate([np.abs(q[...,:1]),q[...,1:]],-1);return capsulas(a,[[.085,-.052,.012,.079,-.128,.022,.0135,.0125],[.079,-.128,.022,.052,-.166,.092,.0125,.0125],[.052,-.166,.092,.020,-.176,.126,.0125,.0140],[.020,-.176,.126,-.01,-.178,.128,.0140,.0140]],.012)
OLH_=V((.0465,-.0365,.0790))
def globo(q):a=np.concatenate([np.abs(q[...,:1]),q[...,1:]],-1);return eli(a,OLH_,(.0215,.0190,.0190))
def fendas(q,P):  # rachaduras finas: 0..1
    n=np.abs(ru(P*V((1,1,1)),13.,17.,3)-.5);return ss(.013,.003,n)*ss(.60,.74,ru(P,7.,3.))
