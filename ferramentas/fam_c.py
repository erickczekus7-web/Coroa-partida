# comprimento e densidade do pelo
if CER:
    L=np.where(wc>.5,.0075,.0100)*(1+.35*(ce[:,1]>.5)*(wc<.5));L=np.where(cw[:,1]<.10,.006,L);L=np.where(orelha(hc)*wc>.3,.008,L);L=np.where(conc(hc)*wc>.5,.016,L);dens=dens*(cw[:,1]>.058)*(np.linalg.norm(hc-V([0,.640,.572]),axis=1)>.024)
if MOR:
    L=np.where(wc>.5,.0105,.0125);L=np.where(cw[:,1]<.09,.006,L);L=np.where((hc[:,2]>.44)&(wc>.5),.0062,L);oe=orelha(hc)*wc;L=np.where(oe>.3,.0075,L);dens=dens*(conc(hc)*wc<.5)*(cw[:,1]>.022)*(np.linalg.norm(hc-V([0,.650,.545]),axis=1)>.020)
    mao_=np.linalg.norm(np.abs(cw)*V([1,1,1])-MAO,axis=1);dens=dens*(mao_>(.045 if ESP not in MED else .055))
if GOB:
    NPEL0=NPEL;NPEL=60;L=np.full(len(L),.002);dens=ar*(ce[:,1]>.1)
