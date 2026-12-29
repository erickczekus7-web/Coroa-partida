# folhas finas que curvam e enrolam (penas, nadadeiras, folhas); roda com exec depois de motor.py
KS=14;E0=max(.0042,H*.72)
@njit(parallel=True,fastmath=True)
def _fitas(P,PT,LD,WD,E,CB,BC,lim):
    n=len(P);D=np.empty(n,np.float32);I=np.empty(n,np.int32);TT=np.empty(n,np.float32);SS=np.empty(n,np.float32);K=PT.shape[1]-1
    for i in prange(n):
        x,y,z=P[i,0],P[i,1],P[i,2];bd=9.;bi=0;bt=0.;bs=0.
        for f in range(len(PT)):
            c=((x-BC[f,0])**2+(y-BC[f,1])**2+(z-BC[f,2])**2)**.5-BC[f,3]
            if c>=min(bd,9.):continue
            if c>lim:
                if c<bd:bd=c;bi=f;bt=.5;bs=0.
                continue
            m=9.;md=9.;mt=0.;ms=0.
            for k in range(K):
                ax,ay,az=PT[f,k,0],PT[f,k,1],PT[f,k,2];ex,ey,ez=PT[f,k+1,0]-ax,PT[f,k+1,1]-ay,PT[f,k+1,2]-az;le=(ex*ex+ey*ey+ez*ez)**.5+1e-9;ex/=le;ey/=le;ez/=le;lx,ly,lz=LD[f,k,0],LD[f,k,1],LD[f,k,2];nx,ny,nz_=ey*lz-ez*ly,ez*lx-ex*lz,ex*ly-ey*lx
                qx,qy,qz=x-ax,y-ay,z-az;u=(qx*ex+qy*ey+qz*ez)/le;s=qx*lx+qy*ly+qz*lz;h=qx*nx+qy*ny+qz*nz_+CB[f]*s*s;v=0. if u<0 else 1. if u>1 else u;o=(u-v)*le;ip=(h*h+o*o)**.5;w=WD[f,k]+(WD[f,k+1]-WD[f,k])*v;a=abs(s)-w;t=(k+v)/K;r=s/max(w,.003);r2=min(r*r,1.);e=E[f]*(1.15-.35*t)*(1.-.35*r2)+.0022*np.exp(-(s/.0045)**2)*(1.-t);j=max(ip-e,a*.8);q=ip+max(a,0.)
                if q<m:m=q;md=j;mt=t;ms=r
            if md<bd:bd=md;bi=f;bt=mt;bs=ms
        D[i]=bd;I[i]=bi;TT[i]=bt;SS[i]=bs
    return D,I,TT,SS
FI=[]
def fita(pt,w,lado,ossos,cor=0,esp=1.,camb=0.,perf=(.30,.72,.95,1.,.98,.88,.66,.10),n=KS,rasg=.07):
    """pt: caminho; w: meia largura; lado: direção da largura; ossos: [(osso, até t)]"""
    c=V(cr([V(p,float) for p in pt],n));t=np.linspace(0,1,n+1);k=len(FI);wd=np.interp(t,np.linspace(0,1,len(perf)),perf)*w*(1+rasg*np.sin(t*37+k*2.1)*np.sin(t*13+k));e=c[1:]-c[:-1];e/=np.linalg.norm(e,axis=1,keepdims=True);l=V(lado,float);l=l-(e@l)[:,None]*e;l/=np.linalg.norm(l,axis=1,keepdims=True);m=(c.min(0)+c.max(0))/2
    FI.append(dict(c=c,l=l,w=wd,e=E0*esp,cb=camb,bc=[*m,np.linalg.norm(c-m,axis=1).max()+w*1.1+.012],o=ossos if isinstance(ossos,list) else [(ossos,1.)],cor=cor,W=w,L=np.linalg.norm(c[1:]-c[:-1],axis=1).sum()))
esq=lambda q,s:V(q,float)*V((s,1,1))
def caracol(p0,dir_,cima,R,volta=1.5,n=9,enc=.80):  # pontos de uma ponta que se enrola: começa em p0 seguindo dir_, gira para 'cima'
    d=nz(V(dir_,float));u=nz(V(cima,float)-d*(V(cima,float)@d));p=V(p0,float);P=[];a=0;r=R
    for k in range(n):da=2*np.pi*volta/n;st=r*da;m=a+da/2;p=p+(d*np.cos(m)+u*np.sin(m))*st;a+=da;r*=enc;P.append(p.copy())
    return P
def fecha_fitas():
    global NK,FT
    NK=max(len(f['c']) for f in FI)-1;FT=_enche()
def _enche():
    a=np.zeros((len(FI),NK+1,3),f4);b=np.zeros((len(FI),NK,3),f4);w=np.zeros((len(FI),NK+1),f4)
    for i,f in enumerate(FI):
        n=len(f['c'])-1
        if n<NK:   # reamostra para o mesmo número de trechos
            t=np.linspace(0,n,NK+1);k=np.minimum(t.astype(int),n-1);u=(t-k)[:,None];c=f['c'][k]*(1-u)+f['c'][k+1]*u;ww=f['w'][k]*(1-u[:,0])+f['w'][k+1]*u[:,0];e=c[1:]-c[:-1];l=f['l'][np.minimum(((t[1:]+t[:-1])/2).astype(int),n-1)]
        else:c,ww,l=f['c'],f['w'],f['l']
        a[i]=c;b[i]=l;w[i]=ww
    return a,b,w,np.asarray([f['e'] for f in FI],f4),np.asarray([f['cb'] for f in FI],f4),np.asarray([f['bc'] for f in FI],f4)
def fitas(p,tudo=0,lim=.02):s=p.shape[:-1];r=_fitas(p.reshape(-1,3).astype(f4),*FT,lim);return r if tudo else r[0].reshape(s)
