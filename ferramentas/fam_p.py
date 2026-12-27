# povo do gelo: Glacin (bola de pelo), Glacior e Yetarion (yetis com lança de gelo); já na pose final
GLN,GIO,YTR=[ESP==x for x in('glacin','glacior','yetarion')];YET=GIO or YTR
bocal=lambda p:elip(p,(0,-5,0),(.01,)*3)
def _min(*a):
    d=a[0]
    for x in a[1:]:d=np.minimum(d,x)
    return d
if GLN:
    olhar((.094,.520,.236),.0440,(.0420,.0170,.05),18,20,.0);NECY=.355
    def cab9(p):  # testa pesada e focinho de pelo
        d=elip(p,(0,.520,-.010),(.312,.285,.290));d=un(d,elip(p,(0,.455,.190),(.170,.095,.105)),.08);d=un(d,elip(p,(0,.415,.235),(.085,.060,.070)),.05);d=un(d,caps(p,(.020,.545,.274),(.170,.606,.218),.030,.036),.030);d=un(d,elip(p,(.185,.430,.130),(.100,.095,.110)),.06);return d
    def cor9(p):return un(elip(p,(0,.265,-.015),(.372,.245,.325)),elip(p,(0,.170,.010),(.335,.160,.300)),.06)
    MAOG=V((.330,.300,.175));OMB=V((.290,.375,.080));COT=V((.335,.325,.125));MAO=MAOG
    DGL=rolo_([[(*(MAOG+V([x*.030-.004,.004,.030])),.0185),(*(MAOG+V([x*.034-.006,-.012,.062])),.0165),(*(MAOG+V([x*.030-.008,-.040,.068])),.0135)] for x in(-1.3,-.35,.6,1.5)],6)
    def bra9(p):d=caps(p,OMB,COT,.075,.066);d=un(d,elip(p,MAOG,(.062,.056,.058)),.03);return un(d,rolos(p,DGL,.006),.012)
    DPG=rolo_([[(.130+x*.030,.034,.230,.022),(.130+x*.034,.028,.272,.020),(.130+x*.034,.019,.292,.014)] for x in(-1.1,0,1.1)],6)
    def pe9_(p):return un(elip(p,(.130,.036,.200),(.064,.038,.085)),rolos(p,DPG,.006),.015)
    def sdc(p):d=un(cor9(p),cab9(p),.090);d=un(d,bra9(p),.035);d=un(d,pe9_(p),.03);return np.maximum(tira(d,elip(p,OA,OE,RA),.006),.002-p[...,1])
    def sdf(p):p=p.astype('f4').copy();p[...,0]=np.abs(p[...,0]);return sdc(p).astype('f4')
    JW=V([[0,0,0],[0,.42,0],[0,NECY,.0],[0,.40,.12],ES(OMB,-1),ES(COT,-1),OMB,COT,[-.12,.12,.12],[-.13,.06,.17],[.12,.12,.12],[.13,.06,.17],[0,.4,-.1],[0,.4,-.15],[0,.4,-.2]])
    def partes9(p):  # distância até cada osso
        q=np.abs(p*V([1,0,0]))+p*V([0,1,1]);q=q.astype('f4');s=p[:,0]>=0;big=np.full(len(p),9.);b=bra9(q);f=pe9_(q);return {1:cor9(q),2:cab9(q),5:np.where(s,big,b),7:np.where(s,b,big),9:np.where(s,big,f),11:np.where(s,f,big)}
if YET:
    # medidas: cabeça, tronco, braços e pernas de cada lado (−1 = lado da lança)
    if GIO:
        HC=V((0,.812,.120));HM=1.20;NEC=.700;CIN=.455;olhar(HC+V((.0390,.0135,.0665))*HM,.0250*HM,(.0265*HM,.0088*HM,.04),18,20,.0)
        TR=[((0,.645,.005),(.128,.082,.090)),((0,.575,.0),(.098,.080,.070)),((0,.510,-.012),(.078,.060,.060)),((0,.445,-.010),(.094,.052,.074))]
        BR7={-1:(V((-.140,.690,.020)),V((-.255,.545,.045)),V((-.305,.520,.205))),1:(V((.140,.690,.0)),V((.305,.600,-.015)),V((.345,.415,.065)))};BRR=(.054,.038,.040,.026);MUSC=.75
        PN={-1:(V((-.060,.425,-.005)),V((-.150,.255,.105)),V((-.150,.075,.010))),1:(V((.060,.425,-.005)),V((.190,.250,.070)),V((.255,.075,-.020)))};PR_=(.068,.046,.046,.029);PEM=1.0
        LA=nz(V((-.390,.900,.015)));LT0,LT1=-.42,.60
    else:
        HC=V((0,.880,.100));HM=1.14;NEC=.775;CIN=.505;olhar(HC+V((.0390,.0135,.0665))*HM,.0250*HM,(.0265*HM,.0080*HM,.04),18,21,.0)
        TR=[((0,.705,.0),(.170,.100,.108)),((0,.630,.0),(.135,.090,.086)),((0,.560,-.006),(.096,.066,.070)),((0,.495,-.006),(.112,.056,.084))]
        BR7={-1:(V((-.185,.755,.010)),V((-.275,.590,.020)),V((-.300,.560,.180))),1:(V((.185,.755,.0)),V((.300,.590,-.010)),V((.320,.425,.075)))};BRR=(.078,.055,.056,.035);MUSC=1.25
        PN={-1:(V((-.075,.470,-.005)),V((-.135,.275,.065)),V((-.145,.080,-.005))),1:(V((.075,.470,-.005)),V((.160,.275,.050)),V((.195,.080,-.015)))};PR_=(.088,.062,.060,.038);PEM=1.2
        LA=nz(V((-.260,1.070,.02)));LT0,LT1=-.47,.62
    MAOL=BR7[-1][2]+nz(BR7[-1][2]-BR7[-1][1])*.036  # centro do punho que segura a lança
    HL_=lambda p:(p-HC.astype('f4'))/HM
    def cabeca_(p):
        q=HL_(p);d=elip(q,(0,.022,-.012),(.088,.094,.098));d=un(d,elip(q,(0,-.030,.045),(.066,.066,.060)),.04);d=un(d,elip(q,(.047,-.014,.066),(.032,.024,.030)),.016);d=un(d,elip(q,(0,-.052,.084),(.047,.034,.046)),.022);d=un(d,elip(q,(0,-.092,.066),(.043,.030,.048)),.016)
        d=un(d,caps(q,(0,.018,.094),(0,-.022,.112),.011,.013),.012);d=un(d,elip(q,(0,-.027,.114),(.024,.012,.014)),.010);d=un(d,elip(q,(.021,-.030,.108),(.012,.010,.013)),.006);d=tira(d,elip(q,(.013,-.036,.124),(.0055,.0045,.009)),.004)
        d=un(d,caps(q,(.022,.014,.090),(.050,-.040,.078),.0075,.0065),.010)  # sulco do rosto
        o=elip(q,(.100,.004,-.006),(.016,.040,.027),rot('z',-20)@rot('y',28));o=un(o,elip(q,(.114,.034,-.018),(.008,.020,.013),rot('z',-26)),.014);o=tira(o,elip(q,(.110,.004,.010),(.012,.024,.015),rot('z',-20)),.006);d=un(d,o,.008)*HM
        d=olho_(d,p,1.02,.006);d=un(d,caps(q,(.010,.0275,.096),(.070,.052,.066),.0145,.0150)*HM,.010);b=elip(q,(0,-.070,.118),(.034,.0042,.030));return tira(d,b*HM,.004)
    def bocal(p):return elip(HL_(p),(0,-.070,.118),(.034,.0042,.030))*HM
    def tronco_(p):
        d=None
        for c,r in TR:e=elip(p,c,r);d=e if d is None else un(d,e,.05)
        t=V(TR[0][0]);r=TR[0][1];w=TR[1];d=un(d,elip(p,(r[0]*.44,t[1]+.012,r[2]*.66),(r[0]*.44,r[1]*.52,r[2]*.40)),.010 if YTR else .016)
        for k in range(3):y=TR[1][0][1]+.012-k*(.040 if YTR else .034);d=un(d,elip(p,(r[0]*.19,y,TR[1][1][2]*.86-.006*k),(r[0]*.185,.0165,.017)),.007)
        for k in range(3):y=TR[1][0][1]+.030-k*.026;d=un(d,caps(p,(w[1][0]*.62,y-.006,w[1][2]*.72),(w[1][0]*.95,y+.012,w[1][2]*.10),.0085,.0085),.012)
        d=un(d,caps(p,(.012,NEC+.012,-.005),(BR7[1][0][0]*.86,BR7[1][0][1]+.022,-.008),.030*HM,.034 if YTR else .024),.035);return un(d,caps(p,(.010,NEC-.05,.062 if YTR else .050),(BR7[1][0][0]*.80,BR7[1][0][1]+.004,.034),.010,.009),.012)
    def pesc_(p):return caps(p,(0,NEC-.045,.005),(0,HC[1]-.045,HC[2]*.72),.056*HM if YTR else .046*HM,.048*HM)
    def bsup(p,s):  # braço de cima, com ombro, bíceps e tríceps
        a,b,c=BR7[s];u_=nz(b-a);l=nz(V([s*.35,.1,1.]));l=nz(l-u_*(l@u_));R_=np.stack([u_,l,np.cross(u_,l)],1);L=np.linalg.norm(b-a);d=caps(p,a,b,BRR[0]*.86,BRR[1]*.82);d=un(d,elip(p,a+V([s*.010,.008,0]),V((1.12,1.,1.08))*BRR[0]),.02);d=un(d,elip(p,a*.46+b*.54+l*BRR[1]*.40,(L*.27,BRR[1]*.78*MUSC,BRR[1]*.84),R_),.015);return un(d,elip(p,a*.52+b*.48-l*BRR[1]*.42,(L*.30,BRR[1]*.70*MUSC,BRR[1]*.80),R_),.015)
    def bfre(p,s):a,b,c=BR7[s];d=caps(p,b,c,BRR[2]*.84,BRR[3]);u_=nz(c-b);return un(d,elip(p,b*.70+c*.30,(BRR[2]*1.08,)*3),.03)
    gm=.86*HM if GIO else 1.05*HM
    def punho_(p):  # mão fechada na lança
        b=MAOL;g_=LA;d_=nz(BR7[-1][2]-BR7[-1][1]);n_=nz(np.cross(g_,d_));f=nz(d_-g_*(d_@g_));r=.030*gm;d=elip(p,b-f*.022*gm+n_*.012*gm,(.027*gm,.034*gm,.030*gm))
        for k in range(4):
            o=g_*((1.5-k)*.0205*gm);A=[b+o+n_*r*1.05-f*.018*gm,b+o+n_*r*.72+f*r*.86,b+o-n_*r*.30+f*r*1.02,b+o-n_*r*.92+f*r*.25]
            for x,y in zip(A[:-1],A[1:]):d=un(d,caps(p,x,y,.0118*gm,.0110*gm),.0035)
        A=[b+g_*.026*gm-f*.030*gm,b+g_*.036*gm-n_*r*.70-f*.008*gm,b+g_*.030*gm-n_*r*1.05+f*.014*gm]
        for x,y in zip(A[:-1],A[1:]):d=un(d,caps(p,x,y,.0135*gm,.0115*gm),.006)
        return d
    # mão aberta com garras
    W1=BR7[1][2];dm=nz(nz(W1-BR7[1][1])+V([0,-.55,.10]));lm=nz(np.cross(dm,V([.95,.0,-.35])));nm_=np.cross(lm,dm);DEM=[]
    for k,(x,l,ab) in enumerate(((-1.5,.92,-.20),(-.5,1.08,-.05),(.5,1.02,.10),(1.5,.82,.28))):
        q=W1+dm*.050*gm+lm*x*.0165*gm;e=nz(dm+lm*ab*.8);DEM.append([(*(W1+dm*.012*gm+lm*x*.010*gm),.0130*gm),(*q,.0122*gm),(*(q+(e*.034+nm_*.013)*gm*l),.0105*gm),(*(q+(e*.056+nm_*.002)*gm*l),.0098*gm),(*(q+(e*.074-nm_*.020)*gm*l),.0078*gm)])
    q=W1+dm*.014*gm-lm*.022*gm;DEM.append([(*q,.0140*gm),(*(q+(dm*.018-lm*.022-nm_*.010)*gm),.0125*gm),(*(q+(dm*.044-lm*.030-nm_*.024)*gm),.0090*gm)]);DMS=rolo_([[(*q_[:3],max(q_[3],.60*VOX)) for q_ in L_] for L_ in DEM],7)
    def aberta_(p):return un(elip(p,W1+dm*.026*gm,(.028*gm,.030*gm,.024*gm)),rolos(p,DMS,.004),.012)
    def pcox(p,s):a,b,c=PN[s];d=caps(p,a,b,PR_[0],PR_[1]);return un(d,elip(p,a*.6+b*.4+V([0,0,.012]),(PR_[0]*.88,PR_[0]*1.25,PR_[0]*.90)),.03)
    DPE={}
    for s in(-1,1):
        c=PN[s][2];yw=rot('y',s*(16 if s<0 else 26));T_=[]
        for k in range(4):o=lambda x,y,z:c*V([1,0,1])+yw@V([x*s,y,z])*PEM;x=(k-1.5)*.0225;l=1.-.10*abs(k-1);T_.append([(*o(x*.65,.034,.045),.0170*PEM),(*o(x*1.05,.036,.082*l),.0145*PEM),(*o(x*1.30,.026,.112*l),.0128*PEM),(*o(x*1.38,.014,.130*l),.0095*PEM)])
        DPE[s]=(rolo_([[(*q_[:3],max(q_[3],.62*VOX)) for q_ in L_] for L_ in T_],7),c*V([1,0,1])+yw@V([0,.030,.030])*PEM,yw,T_)
    def pcan(p,s):
        a,b,c=PN[s];d=caps(p,b,c,PR_[2]*.92,PR_[3]);u_=nz(c-b);d=un(d,elip(p,b*.68+c*.32-V([0,0,.014]),(PR_[2]*.92,PR_[2]*1.7,PR_[2]*.95)),.025);d=un(d,elip(p,b+V([0,.0,PR_[1]*.45]),(PR_[1]*.62,)*3),.015);S_,m,yw,_=DPE[s]
        d=un(d,caps(p,c,c*V([1,0,1])+V([0,.034,-.004])*PEM,PR_[3],.027*PEM),.015);d=un(d,elip(p,m,V((.032,.026,.058))*PEM,yw),.018);return un(d,rolos(p,S_,.005),.010)
    def sdf(p):
        p=p.astype('f4');a=p.copy();a[...,0]=np.abs(a[...,0]);d=un(tronco_(a),pesc_(a),.035);d=un(d,cabeca_(a),.018)
        for s in(-1,1):d=un(d,un(bsup(p,s),bfre(p,s),.012),.024);d=un(d,un(pcox(p,s),pcan(p,s),.012),.030)
        d=un(d,punho_(p),.010);d=un(d,aberta_(p),.010);d=tira(d,elip(a,OA,OE,RA),.004);return np.maximum(d,.002-p[...,1]).astype('f4')
    sdc=sdf;OMB,COT,MAO=BR7[1];JOE=.1
    JW=V([[0,0,0],[0,.42,0],[0,NEC,.02],[0,HC[1]-.05,HC[2]],BR7[-1][0],BR7[-1][1],BR7[1][0],BR7[1][1],PN[-1][0],PN[-1][1],PN[1][0],PN[1][1],[0,.4,-.1],[0,.4,-.15],[0,.4,-.2]])
    def partes9(p):
        q=p.copy();q[:,0]=np.abs(q[:,0]);q=q.astype('f4');p=p.astype('f4');return {1:tronco_(q),2:np.minimum(cabeca_(q),pesc_(q)+.012),4:bsup(p,-1)+.006,5:np.minimum(bfre(p,-1),punho_(p)),6:bsup(p,1)+.006,7:np.minimum(bfre(p,1),aberta_(p)),8:pcox(p,-1),9:pcan(p,-1),10:pcox(p,1),11:pcan(p,1)}
