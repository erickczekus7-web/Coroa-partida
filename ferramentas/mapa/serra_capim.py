sn=lambda x,z:1-.88*neve(x,z,0*x)
capim(int(12000*q),(.3,41,.5,30),lambda x,z,i,j:.60*ss(.2,.52,n2(x,z,.9,12.))*sn(x,z),.05,.15);capim(int(3400*q),(.3,41,.5,30),lambda x,z,i,j:ss(.50,.66,n2(x,z,1.1,90.))*sn(x,z),.13,.27,6,.05)
capim(int(15000*q),(0,30.5,1,24.6),lambda x,z,i,j:ss(.45,.8,le(MATO,x,z))*(1-.45*neve(x,z,0*x)),.36,.60,6,.075);capim(int(3500*q),(0,41.5,1,30),lambda x,z,i,j:((M[j,i]==1)&((x>30)|(z>24)))*1.,.26,.46,6,.08)
FLOR=('ffffff','c8d8ff','b99cff','f0e0ff','9fc0ff','ffe08a','ffffff');fl_chao(int(900*q),(.5,41,5,29.5))
