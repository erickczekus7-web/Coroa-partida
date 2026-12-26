# acessórios com textura própria (cor + relevo) desenhada pela mesma função da forma, e roupa que acompanha o corpo
class Tx(Pc):
    TL=[]
    def add(s,P_,N_,C_,W_,I_,cab=0):
        if cab or not ULT or ULT[0] is not P_:return Pc.add(s,P_,N_,C_,W_,I_,cab)
        _,f,nu,nv,fech=ULT;Q=P_.reshape(nu,nv,3);Lu=np.linalg.norm(np.diff(Q,axis=0),axis=2).sum(0).max();Lv=np.linalg.norm(np.diff(Q,axis=1),axis=2).sum(1).max();rho=TEX*.62
        h,w=[int(np.clip(L*rho,6,TEX*.42)) for L in(Lu,Lv)];u,v=np.meshgrid((np.arange(h+4)-1.5)/h,(np.arange(w+4)-1.5)/w,indexing='ij');v=np.mod(v,1) if fech else np.clip(v,0,1);u=np.clip(u,0,1)
        X,c=f(u.ravel(),v.ravel());c=np.clip(c*(1+.13*np.clip((ruido(X,170.,3.)-.5)*3,-1,1)+.10*np.clip((ruido(X,430.,8.)-.5)*3,-1,1))[:,None],0,1);im=c.reshape(h+4,w+4,3).astype('f4')
        a,b=np.meshgrid(np.linspace(0,1,nu),np.linspace(0,1,nv),indexing='ij');Tx.TL.append(dict(im=im,h=h,w=w,uv=np.stack([b.ravel(),a.ravel()],1),P=P_,N=N_,W=W_,I=I_))
def fecha_trama():
    L=Tx.TL
    if not L:return None
    esc=1.
    while 1:
        o=sorted(range(len(L)),key=lambda k:-L[k]['im'].shape[0]);x=y=hl=0;ok=True;pos={}
        for k in o:
            H_,W_=[max(6,int(np.ceil(z*esc))) for z in L[k]['im'].shape[:2]]
            if x+W_>TEX:x=0;y+=hl;hl=0
            if y+H_>TEX or W_>TEX:ok=False;break
            pos[k]=(x,y,W_,H_);x+=W_;hl=max(hl,H_)
        if ok:break
        esc*=.95
    A=np.full((TEX,TEX,3),.3,'f4');Hh=np.zeros((TEX,TEX),'f4')
    for k,(x,y,W_,H_) in pos.items():
        t=L[k];im=cv2.resize(t['im'],(W_,H_),interpolation=cv2.INTER_AREA) if (W_,H_)!=t['im'].shape[1::-1] else t['im'];A[y:y+H_,x:x+W_]=im;g=im.mean(2);d=g-cv2.GaussianBlur(g,(0,0),max(2.,TEX/2048*9),borderType=cv2.BORDER_REPLICATE);Hh[y:y+H_,x:x+W_]=np.clip(d/(max(g.mean(),.05)*.32),-1.3,1.3)
        fx,fy=W_/t['im'].shape[1],H_/t['im'].shape[0];uv=np.stack([(x+(2+t['uv'][:,0]*t['w'])*fx),(y+(2+t['uv'][:,1]*t['h'])*fy)],1)/TEX;J_,Wt=top4(t['W']);PR.append(dict(P=t['P'],N=t['N'],UV=uv,J=J_,W=Wt,I=t['I'],mat=10))
    s=1.5*TEX/2048;gx=cv2.Sobel(Hh,-1,1,0,ksize=3)/4;gy=cv2.Sobel(Hh,-1,0,1,ksize=3)/4;nm=nz(np.stack([-gx*s,gy*s,np.ones_like(Hh)],-1));print('trama',len(L),'escala',round(esc,2),'uso',round((y+hl)/TEX,2))
    return enc(A,88),enc((nm*.5+.5).astype('f4'),86)
from scipy.ndimage import map_coordinates,gaussian_filter,spline_filter
def veste(a,b,t0,t1,g0,g1,off,cor,W,ref=(0,0,1),nu=24,nv=33,rmax=.4,borda=.004,on=None,suave=1.,ret=0,alvo=None):
    # folha em volta do eixo a-b, encostada na superfície; g em graus a partir de ref; on(u,v): folga extra
    a,b=V(a,float),V(b,float);ax_=nz(b-a);e1=V(ref,float);e1=nz(e1-ax_*(e1@ax_));e2=np.cross(ax_,e1);todo=abs(g1-g0)>=359;M1,M2=32,48
    U_,V_=np.meshgrid(np.linspace(0,1,M1),np.linspace(0,1,M2),indexing='ij');X0=a+(b-a)*(t0+(t1-t0)*U_.ravel())[:,None];g=np.radians(g0+(g1-g0)*V_.ravel());D_=np.cos(g)[:,None]*e1+np.sin(g)[:,None]*e2;r=np.zeros(len(g));vivo=np.ones(len(g),bool)
    for _ in range(60):
        d=sdf(X0+D_*r[:,None]).astype(float);vivo&=d<-2e-4;r[vivo]=np.minimum(r[vivo]-d[vivo]*.9+2e-4,rmax)
        if not vivo.any():break
    RR=r.reshape(M1,M2);RR=gaussian_filter(RR,(suave,suave),mode=('nearest','wrap' if todo else 'nearest')) if suave else RR
    def f(u,v):
        u_=np.clip(u,0,1);v_=np.clip(v,0,1);q=map_coordinates(RR,[u_*(M1-1),v_*(M2-1)],order=1,mode='nearest');e=np.minimum(u_,1-u_)*np.linalg.norm(b-a)*abs(t1-t0)
        if not todo:e=np.minimum(e,np.minimum(v_,1-v_)*np.radians(abs(g1-g0))*q.mean())
        k=ss(0,borda,e);q=q+off*k-.004*(1-k)+(on(u_,v_) if on else 0);g=np.radians(g0+(g1-g0)*v_);X=a+(b-a)*(t0+(t1-t0)*u_)[:,None]+(np.cos(g)[:,None]*e1+np.sin(g)[:,None]*e2)*q[:,None];return X,np.clip(cor(u_,v_,X)*(.45+.55*ss(0,borda*2.2,e))[:,None],0,1)
    return f if ret else (alvo or MB).add(*grade(f,nu,nv,W,fech=todo))
# materiais: cada um devolve cor com sulcos, para virar relevo
def linhas(x,w=.12):return ss(w,w*.25,np.abs(np.mod(x,1)-.5))  # risco fino e escuro
def c_madeira(cs_=('3a2314','6e4526','a87443'),esc_=1.):
    def c(u,v,X):
        n=ruido(X*V([1,.22,1]),110.*esc_);m=ruido(X*V([1,.12,1]),260.*esc_,4.);return pal(cs_,.15+.75*n)*(.62+.62*m)[:,None]*(1-.55*ss(.06,.0,np.abs(ruido(X*V([1,.2,1]),46.*esc_,9.)-.5)))[:,None]
    return c
def c_rocha(cs_=('34323e','5f5c6c','918da0'),musgo=0.,cm=('3c4c1c','7a9436')):
    def c(u,v,X):
        n=ruido(X,28.);m=ruido(X,90.,3.);f_=ss(.045,.0,np.abs(ruido(X,34.,17.)-.5));g=pal(cs_,.55*n+.45*m)*(.74+.45*ruido(X,240.,5.))[:,None]*(1-.62*f_)[:,None]
        if musgo:w=ss(.62-musgo*.4,.72-musgo*.4,ruido(X,20.,41.)+.18*(ruido(X,160.,2.)-.5));g=g*(1-w)[:,None]+pal(cm,ruido(X,210.,6.))*(.62+.6*ruido(X,420.,7.))[:,None]*w[:,None]
        return g
    return c
def c_metal(cs_=('4a2c14','a06a30','f0c070')):
    def c(u,v,X):
        n=ruido(X,38.);m=ruido(X,130.,3.);bd=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v));r_=ss(.17,.13,bd)*ss(.03,.06,bd);sul=ss(.20,.175,bd)*ss(.155,.17,bd);return np.clip(pal(cs_,.22+.5*n)*(.72+.5*m)[:,None]*(1-.70*sul)[:,None]+hx(cs_[2])*(.30*r_)[:,None],0,1)
    return c
def c_faixa(cs_=('4a2c1c','7a4e30','b88a5c'),n=5.,inc=.6):  # tiras enroladas, uma por cima da outra
    def c(u,v,X):
        k=u*n+inc*np.sin(v*2*np.pi)*.5;t=np.mod(k,1);i=np.floor(k);return pal(cs_,.30+.45*ruido(X*V([1,3.,1]),70.)+.18*np.sin(i*2.3))*(.42+.62*ss(.0,.16,t)*ss(1.02,.86,t))[:,None]*(.84+.32*ruido(X*V([1,6,1]),210.,3.))[:,None]
    return c
def c_pano(cs_=('1c1230','34224e','5a3c7c'),dob=9.,bd_=None):
    def c(u,v,X):
        n=ruido(X,26.);d=.5+.5*np.sin(v*dob*2*np.pi+3*n);g=pal(cs_,.16+.42*n+.34*d)*(.80+.34*ruido(X*V([1,.35,1]),190.,4.))[:,None]*(.86+.2*np.sin(X[:,1]*1500)*np.sin((X[:,0]+X[:,2])*1500))[:,None]
        if bd_:w=ss(.88,.92,u);g=g*(1-w)[:,None]+pal(bd_,ruido(X,80.))*w[:,None]
        return g
    return c
