# capim, mato alto e flores de Aldoria: sorteio preso ao lugar, igual em todos os pedaços do mapa
def hs(k,l,s):v=np.sin(k*127.1+l*311.7+s*74.7)*43758.5453;return v-np.floor(v)
def tufos(dens,passo,h0,h1,sal,m=5,esp=.045,reg=None):
    a0,a1,b0,b1=reg or(X0,X1,Z0,Z1);a0,a1,b0,b1=max(a0,X0),min(a1,X1),max(b0,Z0),min(b1,Z1)
    if a0>=a1 or b0>=b1:return
    k,l=np.meshgrid(np.arange(int(np.floor(a0/passo)),int(a1/passo)+1),np.arange(int(np.floor(b0/passo)),int(b1/passo)+1));k=k.ravel().astype(float);l=l.ravel().astype(float);x=(k+hs(k,l,sal))*passo;z=(l+hs(k,l,sal+1))*passo
    ix=np.clip(np.round(x),0,GW-1).astype(int);iz=np.clip(np.round(z),0,GH-1).astype(int);lv=1-np.maximum(ss(.12,.45,le(CAM,x,z)),ss(1.45,1.20,dist_rio(x,z)));lv=lv*(1-ss(.1,.4,le(MOR,x,z)));ok=hs(k,l,sal+2)<dens(x,z,ix,iz)*lv*(q if RAP else 1);x,z,k,l=x[ok],z[ok],k[ok],l[ok];n=len(x)
    if not n:return
    nr=lambda s:np.stack([(hs(k,l,sal+s+3*j)+hs(k,l,sal+s+3*j+1)-1)*1.7 for j in range(m)],1).ravel();un=lambda s:np.stack([hs(k,l,sal+s+7*j) for j in range(m)],1).ravel()
    x=np.repeat(x,m)+nr(11)*esp;z=np.repeat(z,m)+nr(51)*esp;n*=m;y=alt(x,z);h=(h0+(h1-h0)*un(101))*(.6+.8*n2(x,z,.8,50.));a=un(151)*6.28;w=.014+.011*un(201);s=np.stack([np.cos(a),0*a,np.sin(a)],1)*w[:,None];t=np.stack([nr(251)*.36,0*a+1,nr(301)*.36],1)*h[:,None];b=np.stack([x,y-.01,z],1);P=np.stack([b-s,b+s,b+t],1);sec=((un(351)<.13)&(h1>.5))[:,None];c=cor_c(x,z)*(.88+.24*un(401))[:,None]
    C=np.stack([c*.82,c*.82,np.where(sec,hx('d8c878'),np.clip(c*(1.32 if h1<.5 else 1.55)+hx('a4ab52' if h1<.5 else 'b4c850')*(.14 if h1<.5 else .20),0,1))],1);i=np.arange(n)[:,None]*3
    add(P.reshape(-1,3),np.tile([0.,1,0],(n*3,1)),C.reshape(-1,3),i+V([[0,1,2]]),'capim',None,0,np.tile([0,0,1.],n)*np.repeat(h,3)*4,np.repeat(b+V([0,.07,0]),3,0))
gd=lambda i,j,c:np.isin(GC[j,i],list(c));fora=lambda x,z:(x<-.5)|(x>GW-.5)|(z<-.5)|(z>GH-.5)
tufos(lambda x,z,i,j:(1-.72*z_desf(x,z))*(gd(i,j,'.,')*(.75*ss(.2,.55,n2(x,z,.9,12.)))+gd(i,j,'#')*.35)*(~fora(x,z)),.175,.05,.14,500)
tufos(lambda x,z,i,j:gd(i,j,'.')*ss(.50,.66,n2(x,z,1.1,90.))*(~fora(x,z)),.33,.13,.27,1500,6,.05)
tufos(lambda x,z,i,j:ss(.45,.8,le(MATO,x,z))*(~fora(x,z)),.150,.34,.56,2500,6,.075,(0,GW-.5,1,GH-1))
tufos(lambda x,z,i,j:(gd(i,j,'T')&((i>32)|(j>47)))*.55*(~fora(x,z)),.36,.10,.26,3500)
tufos(lambda x,z,i,j:fora(x,z)*.6,.40,.08,.2,4500)
# flores
def flor_(passo,sal):
    k,l=np.meshgrid(np.arange(int(X0/passo),int(X1/passo)),np.arange(int(Z0/passo),int(Z1/passo)));k=k.ravel().astype(float);l=l.ravel().astype(float);x=(k+hs(k,l,sal))*passo;z=(l+hs(k,l,sal+1))*passo;ix=np.clip(np.round(x),0,GW-1).astype(int);iz=np.clip(np.round(z),0,GH-1).astype(int);ok=(hs(k,l,sal+2)<ss(.52,.68,n2(x,z,.75,77.))*.55)&(le(CAM,x,z)<.10)&(dist_rio(x,z)>1.5)&gd(ix,iz,'.')&~fora(x,z);x,z,k,l=x[ok],z[ok],k[ok],l[ok];kk=(n2(x,z,.55,13.)*23).astype(int)%7;y=alt(x,z);P=[];C=[];I=[];N=[];Lp=[];W=[]
    for a,b,y_,c_,u,v in zip(x,z,y,kk,hs(k,l,sal+4),hs(k,l,sal+5)):
        h=.08+.11*u;cc=hx(FLOR[c_]);s=.028+.020*v;c0=V([a,y_+h,b]);o=len(P);P.append(c0+V([0,.012,0]));C.append(hx('ffc845') if c_!=5 else hx('b86a2a'))
        for w in range(10):t=w/10*6.283;P.append(c0+V([np.cos(t),.25*(w%2),np.sin(t)])*s*(1 if w%2 else .45));C.append(cc*(1.0 if w%2 else .84))
        I+=[(o,o+1+(w+1)%10,o+1+w) for w in range(10)];P+=[V([a-.006,y_,b]),V([a+.006,y_,b]),c0];C+=[hx('4b7a2c')]*3;I.append((o+11,o+12,o+13));N+=[(0,1.,0)]*14;Lp+=[c0+V([0,.05,0])]*14;W+=[h*3]*11+[0,0,h*3]
    P and add(V(P),V(N),V(C),V(I),'capim',None,0,V(W),V(Lp))
flor_(.30,7000)
