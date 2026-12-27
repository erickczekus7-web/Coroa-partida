// gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC raio.c -o raio.so
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef struct{float lo[3],hi[3];int a,n;}No; // n>0 folha: tris a..a+n ; senao filhos a,a+1
static float*T;static int*O;static No*B;static int nb;static float*C;
static void caixa(int a,int n,float*lo,float*hi){for(int k=0;k<3;k++){lo[k]=1e9;hi[k]=-1e9;}for(int i=a;i<a+n;i++)for(int v=0;v<3;v++)for(int k=0;k<3;k++){float x=T[O[i]*9+v*3+k];if(x<lo[k])lo[k]=x;if(x>hi[k])hi[k]=x;}}
static int EX;static int cmp(const void*a,const void*b){float d=C[*(int*)a*3+EX]-C[*(int*)b*3+EX];return d<0?-1:d>0;}
static void sel(int*o,int n,int k){int l=0,r=n-1;while(l<r){float p=C[o[(l+r)/2]*3+EX];int i=l,j=r;while(i<=j){while(C[o[i]*3+EX]<p)i++;while(C[o[j]*3+EX]>p)j--;if(i<=j){int t=o[i];o[i]=o[j];o[j]=t;i++;j--;}}if(k<=j)r=j;else if(k>=i)l=i;else return;}}
static void monta(int q,int a,int n){No*b=&B[q];caixa(a,n,b->lo,b->hi);if(n<=4){b->a=a;b->n=n;return;}
 float cl[3]={1e9,1e9,1e9},ch[3]={-1e9,-1e9,-1e9};for(int i=a;i<a+n;i++)for(int k=0;k<3;k++){float x=C[O[i]*3+k];if(x<cl[k])cl[k]=x;if(x>ch[k])ch[k]=x;}int e=0;for(int k=1;k<3;k++)if(ch[k]-cl[k]>ch[e]-cl[e])e=k;EX=e;int m=n/2;sel(O+a,n,m);int f=nb;nb+=2;b->a=f;b->n=0;monta(f,a,m);monta(f+1,a+m,n-m);}
void prepara(float*t,int n){T=malloc(n*36);memcpy(T,t,n*36);O=malloc(n*4);C=malloc(n*12);B=malloc(sizeof(No)*(2*n+4));for(int i=0;i<n;i++){O[i]=i;for(int k=0;k<3;k++)C[i*3+k]=(T[i*9+k]+T[i*9+3+k]+T[i*9+6+k])/3;}nb=1;monta(0,0,n);
 float*u=malloc(n*36);for(int i=0;i<n;i++){float*s=T+O[i]*9,*d=u+i*9;for(int k=0;k<3;k++){d[k]=s[k];d[3+k]=s[3+k]-s[k];d[6+k]=s[6+k]-s[k];}}free(T);T=u;}
static float raio(const float*o,const float*d,float tm){float id[3];for(int k=0;k<3;k++)id[k]=1.f/(fabsf(d[k])<1e-7f?1e-7f:d[k]);int st[64],sp=0;st[sp++]=0;float best=tm;
 while(sp){No*b=&B[st[--sp]];float a=0,z=best;for(int k=0;k<3;k++){float x=(b->lo[k]-o[k])*id[k],y=(b->hi[k]-o[k])*id[k];float m=x<y?x:y,M=x<y?y:x;if(m>a)a=m;if(M<z)z=M;}if(a>z)continue;
  if(b->n){for(int i=b->a;i<b->a+b->n;i++){float*t=T+i*9;float*e1=t+3,*e2=t+6;float px=d[1]*e2[2]-d[2]*e2[1],py=d[2]*e2[0]-d[0]*e2[2],pz=d[0]*e2[1]-d[1]*e2[0];float det=e1[0]*px+e1[1]*py+e1[2]*pz;if(fabsf(det)<1e-12f)continue;float iv=1/det,sx=o[0]-t[0],sy=o[1]-t[1],sz=o[2]-t[2];float u=(sx*px+sy*py+sz*pz)*iv;if(u<0||u>1)continue;float qx=sy*e1[2]-sz*e1[1],qy=sz*e1[0]-sx*e1[2],qz=sx*e1[1]-sy*e1[0];float v=(d[0]*qx+d[1]*qy+d[2]*qz)*iv;if(v<0||u+v>1)continue;float w=(e2[0]*qx+e2[1]*qy+e2[2]*qz)*iv;if(w>1e-4f&&w<best)best=w;}}
  else{st[sp++]=b->a;st[sp++]=b->a+1;}}return best;}
static inline unsigned rx(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return*s;}
#define RF(s) ((rx(s)&0xffffff)/16777216.f)
void luz(float*P,float*N,int n,float*sol,int ns,int na,float tm,float eps,float*out){
#pragma omp parallel for schedule(dynamic,512)
for(int i=0;i<n;i++){unsigned s=i*2654435761u+12345u;s|=1;for(int k=0;k<4;k++)rx(&s);float o[3],*m=N+i*3;for(int k=0;k<3;k++)o[k]=P[i*3+k]+m[k]*eps;float v=0;
 float nl=m[0]*sol[0]+m[1]*sol[1]+m[2]*sol[2];if(nl>-.2f){for(int j=0;j<ns;j++){float d[3];for(int k=0;k<3;k++)d[k]=sol[k]+(RF(&s)-.5f)*.07f;if(raio(o,d,60)>=59.9f)v+=1;}}out[i*2]=v/ns;
 float a[3]={fabsf(m[0])>.8f?0:1,fabsf(m[0])>.8f?1:0,0},b[3],c[3];b[0]=a[1]*m[2]-a[2]*m[1];b[1]=a[2]*m[0]-a[0]*m[2];b[2]=a[0]*m[1]-a[1]*m[0];float l=1/sqrtf(b[0]*b[0]+b[1]*b[1]+b[2]*b[2]+1e-12f);for(int k=0;k<3;k++)b[k]*=l;c[0]=m[1]*b[2]-m[2]*b[1];c[1]=m[2]*b[0]-m[0]*b[2];c[2]=m[0]*b[1]-m[1]*b[0];float q=0,r0=RF(&s);
 for(int j=0;j<na;j++){float u=(j+RF(&s))/na,ph=6.2831853f*(j*.61803399f+r0),r=sqrtf(u),h=sqrtf(1-u),d[3];for(int k=0;k<3;k++)d[k]=(b[k]*cosf(ph)+c[k]*sinf(ph))*r+m[k]*h;float t=raio(o,d,tm);if(d[1]<0)t=t<tm?t:tm;float f=t/tm;q+=f>=1?1:f*f*.0f+f*.75f;}out[i*2+1]=q/na;}}
// luz de um ponto (lampada, vela, fogo): soma visibilidade * cosseno * queda, com fonte de tamanho s
void ponto(float*P,float*N,int n,float*lp,float s,float r2,int ns,float eps,float*out){
#pragma omp parallel for schedule(dynamic,512)
for(int i=0;i<n;i++){unsigned q=i*2654435761u+777u;q|=1;for(int k=0;k<4;k++)rx(&q);float o[3],*m=N+i*3,v=0;for(int k=0;k<3;k++)o[k]=P[i*3+k]+m[k]*eps;
 for(int j=0;j<ns;j++){float d[3],l=0;for(int k=0;k<3;k++){d[k]=lp[k]+(RF(&q)-.5f)*2*s-o[k];l+=d[k]*d[k];}float L=sqrtf(l)+1e-6f;for(int k=0;k<3;k++)d[k]/=L;float c=m[0]*d[0]+m[1]*d[1]+m[2]*d[2];c=c*.85f+.15f;if(c<=0||l>r2*30)continue;if(raio(o,d,L-.10f)>=L-.11f)v+=c/(1+l/r2);}out[i]=v/ns;}}
