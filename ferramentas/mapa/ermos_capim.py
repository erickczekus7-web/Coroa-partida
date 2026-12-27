capim(int(11000*q),(19,59.5,.5,30),lambda x,z,i,j:.52*ss(.25,.6,n2(x,z,.9,12.)),.05,.15);capim(int(3400*q),(29,59.5,.5,30),lambda x,z,i,j:ss(.50,.66,n2(x,z,1.1,90.)),.14,.28,6,.05)
capim(int(17500*q),(28.5,59.5,1,24.8),lambda x,z,i,j:ss(.45,.8,le(MATO,x,z)),.36,.62,6,.075);capim(int(3500*q),(19,59.5,1,30),lambda x,z,i,j:((M[j,i]==1)&((x<29)|(z>24)))*1.,.26,.46,6,.08)
FLOR=('c8a0ff','f0e0ff','8a5ad8','ff8ab8','b0a0ff','ffffff','a070e0');fl_chao(int(900*q),(29,59.5,1,29))
