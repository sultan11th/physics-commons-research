// spin-3 branch and bound with minimax sign regions. double precision (search only, not the proof)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <atomic>
#include <thread>
#include <mutex>
#include "table.h"
using namespace std; typedef double R;
const int K=64,NX=64; const R PI=3.14159265358979323846;
static R CC=0; static bool SNAP=true; static R D00=0.0031128421805;  // delta(|3>)
// coordinates y[0]=1, y[1]=u1 (real), y[2],y[3]=u0, y[4],y[5]=u-1, y[6],y[7]=u-2, y[8],y[9]=u-3
static const int RE[7]={0,-1,1,2,4,6,8}, IM[7]={-1,-1,-1,3,5,7,9};
static R xg[NX],Bg[13][NX],cq[7][K],sq[7][K],om[7];
static void init(){
  for(int i=0;i<NX;i++){xg[i]=-cos(PI*i/(NX-1));} xg[0]=-1;xg[NX-1]=1;
  for(int i=0;i<NX;i++){R p=1,s=sqrt(max(0.,1-xg[i]*xg[i]));for(int j=0;j<7;j++){Bg[j][i]=p;if(j<6)Bg[7+j][i]=p*s;p*=xg[i];}}
  for(int q=0;q<7;q++){om[q]=q?2*sin(q*PI/K)/q:2*PI/K;for(int k=0;k<K;k++){R f=(k+.5)*2*PI/K;cq[q][k]=cos(q*f);sq[q][k]=sin(q*f);}}
}
static inline void anti(R x,R*F){ // antiderivatives of x^j (j<7), x^j sqrt(1-x^2) (j<6)
  R s2=max(0.,1-x*x),s=sqrt(s2),p=x;for(int j=0;j<7;j++){F[j]=p/(j+1);p*=x;}
  F[7]=(x*s+asin(x))/2;F[8]=-s2*s/3;R q=x;for(int j=2;j<6;j++){F[7+j]=(-q*s2*s+(j-1)*F[7+j-2])/(j+2);q*=x;}
}
typedef array<R,100> Mat; // 10x10 symmetric
static R HREG=.003;
// q-form matrix A_S - d0 from S={w_Y<0}
static R build(const Mat&Y,Mat&A,const R*yy=nullptr,Mat*HG=nullptr){
  if(HG)HG->fill(0);
  alignas(64) R cc[7][13]={},cs[7][13]={};
  for(int a=0;a<7;a++){ if(RE[a]<0)continue;R p=Y[RE[a]*11]+(IM[a]>=0?Y[IM[a]*11]:0);for(int j=0;j<7;j++)cc[0][j]+=p*TT[a][a][j];
    for(int b=a+1;b<7;b++){if(RE[b]<0)continue;int q=b-a;R zr=Y[RE[a]*10+RE[b]],zi=0;
      if(IM[a]>=0&&IM[b]>=0)zr+=Y[IM[a]*10+IM[b]]; if(IM[b]>=0)zi+=Y[RE[a]*10+IM[b]]; if(IM[a]>=0)zi-=Y[IM[a]*10+RE[b]];
      int o=(q&1)?7:0,nj=(q&1)?6:7;for(int j=0;j<nj;j++){cc[q][o+j]+=2*zr*TT[a][b][j];cs[q][o+j]+=2*zi*TT[a][b][j];}}}
  R Hc[7][13]={},Hs[7][13]={};
  for(int k=0;k<K;k++){
    R c[13];for(int j=0;j<13;j++){R s=0;for(int q=(j<7?0:1);q<7;q+=2)s+=cc[q][j]*cq[q][k]+cs[q][j]*sq[q][k];c[j]=s;}
    alignas(64) R w[NX]={};for(int j=0;j<13;j++){R t=c[j];const R*B=Bg[j];for(int i=0;i<NX;i++)w[i]+=t*B[i];}
    R E[13]={},F[13];bool any=false;
    auto add=[&](R x,R sg){anti(x,F);for(int j=0;j<13;j++)E[j]+=sg*F[j];any=true;};
    if(w[0]<0)add(-1,-1);
    for(int i=0;i<NX-1;i++)if((w[i]<0)!=(w[i+1]<0)){
      R a=xg[i],b=xg[i+1],fa=w[i],fb=w[i+1],x=a;int side=0;
      for(int it=0;it<12;it++){x=(a*fb-b*fa)/(fb-fa);R s=sqrt(max(0.,1-x*x));R f=c[6];R g=c[12];for(int j=5;j>=0;j--)f=f*x+c[j];for(int j=4;j>=0;j--)g=g*x+c[7+j];f+=s*g;
        if(fabs(f)<1e-13)break; if((f<0)==(fa<0)){a=x;fa=f;if(side==1)fb/=2;side=1;}else{b=x;fb=f;if(side==2)fa/=2;side=2;} if(b-a<1e-9)break;}
      if(SNAP)x=nearbyint(x*16384)/16384;add(x,w[i]<0?1:-1);
      if(HG){R s=sqrt(max(1e-12,1-x*x)),pw[7];pw[0]=1;for(int j=1;j<7;j++)pw[j]=pw[j-1]*x;R d=0,g=0,dg=0;for(int j=1;j<7;j++)d+=j*c[j]*pw[j-1];for(int j=0;j<6;j++)g+=c[7+j]*pw[j];for(int j=1;j<6;j++)dg+=j*c[7+j]*pw[j-1];
        d+=s*dg-x/s*g; R cr[7],ci[7];for(int b=0;b<7;b++){R r=RE[b]>=0?yy[RE[b]]:0,m=IM[b]>=0?yy[IM[b]]:0;R C=b?cq[b%7][k]:1,S=b?sq[b%7][k]:0;cr[b]=r*C+m*S;ci[b]=m*C-r*S;}
        R v[10];for(int a=0;a<7;a++){if(RE[a]<0)continue;R tr=0,ti=0;for(int b=0;b<7;b++){if(RE[b]<0)continue;R G=0;const R*T=TT[a][b];int q=abs(a-b);for(int j=0;j<7;j++)G+=T[j]*pw[j];if(q&1)G*=s;tr+=G*cr[b];ti+=G*ci[b];}
          R C=a?cq[a][k]:1,S=a?sq[a][k]:0;v[RE[a]]=tr*C-ti*S;if(IM[a]>=0)v[IM[a]]=ti*C+tr*S;}
        R wt=2*(7/(4*PI))*(2*PI/K)/(fabs(d)+HREG);for(int i2=1;i2<10;i2++)for(int j2=1;j2<10;j2++)(*HG)[i2*10+j2]+=wt*v[i2]*v[j2];}}
    if(w[NX-1]<0)add(1,1);
    if(any)for(int q=0;q<7;q++){int o=(q&1)?7:0,nj=(q&1)?6:7;for(int j=0;j<nj;j++){Hc[q][o+j]+=cq[q][k]*E[o+j];Hs[q][o+j]+=sq[q][k]*E[o+j];}}
  }
  const R pre=-7/(4*PI);A.fill(0);
  auto S=[&](int i,int j,R v){A[i*10+j]=v;A[j*10+i]=v;};
  for(int a=0;a<7;a++){if(RE[a]<0)continue;for(int b=a;b<7;b++){if(RE[b]<0)continue;int q=b-a,o=(q&1)?7:0,nj=(q&1)?6:7;R ac=0,as=0;
    for(int j=0;j<nj;j++){ac+=TT[a][b][j]*Hc[q][o+j];as+=TT[a][b][j]*Hs[q][o+j];}ac*=pre*om[q];as*=pre*om[q];
    if(q==0){R e=D00+(a?CC:0);A[RE[a]*11]=ac-e;if(IM[a]>=0)A[IM[a]*11]=ac-e;}
    else{S(RE[a],RE[b],ac);if(IM[a]>=0&&IM[b]>=0)S(IM[a],IM[b],ac);if(IM[b]>=0)S(RE[a],IM[b],as);if(IM[a]>=0)S(IM[a],RE[b],-as);}}}
  R f=0;for(int i=0;i<100;i++)f+=A[i]*Y[i];return f;}
static void jacobi(R*A,R*V,int n){
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)V[i*n+j]=i==j; R sc=0;for(int i=0;i<n;i++)sc=max(sc,fabs(A[i*n+i]));
  for(int s=0;s<15;s++){R off=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)off=max(off,fabs(A[i*n+j]));if(off<1e-10*sc)break;
  for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){R a=A[p*n+q];if(fabs(a)<1e-13*sc)continue;R t=(A[q*n+q]-A[p*n+p])/(2*a);R tt=(t>=0?1:-1)/(fabs(t)+sqrt(1+t*t)),c=1/sqrt(1+tt*tt),sn=tt*c;
  for(int k=0;k<n;k++){R x=A[k*n+p],y=A[k*n+q];A[k*n+p]=c*x-sn*y;A[k*n+q]=sn*x+c*y;}
  for(int k=0;k<n;k++){R x=A[p*n+k],y=A[q*n+k];A[p*n+k]=c*x-sn*y;A[q*n+k]=sn*x+c*y;}
  for(int k=0;k<n;k++){R x=V[k*n+p],y=V[k*n+q];V[k*n+p]=c*x-sn*y;V[k*n+q]=sn*x+c*y;}}}}
// diagonal D (in scaled coords t=(u-c)/h) from the negative part; returns lower bound over the box, minimiser p (u coords)
static R qp(const Mat&A,const R*c,const R*h,R*p,R*dd,int sweeps=30){
  R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=c[i];
  R g[10],f=0;for(int i=0;i<10;i++){g[i]=0;for(int j=0;j<10;j++)g[i]+=A[i*10+j]*y[j];f+=g[i]*y[i];}
  R M[81],B[81],V[81];for(int i=0;i<9;i++)for(int j=0;j<9;j++)M[i*9+j]=B[i*9+j]=A[(i+1)*10+j+1]*h[i]*h[j];
  jacobi(B,V,9);R N[81]={};for(int e=0;e<9;e++){R l=-B[e*10];if(l>0)for(int i=0;i<9;i++)for(int j=0;j<9;j++)N[i*9+j]+=l*V[i*9+e]*V[j*9+e];}
  R q[9],b[9];for(int i=0;i<9;i++){dd[i]=0;for(int j=0;j<9;j++)dd[i]+=fabs(N[i*9+j]);M[i*10]+=dd[i];q[i]=g[i+1]*h[i];f-=dd[i];}
  // min over |t|<=1 of f + 2 q.t + t M t, coordinate descent; t warm start from p
  R t[9];for(int i=0;i<9;i++)t[i]=max(-1.,min(1.,(p[i]-c[i])/h[i]));
  for(int i=0;i<9;i++){b[i]=q[i];for(int j=0;j<9;j++)b[i]+=M[i*9+j]*t[j];} // half gradient
  R val=0;
  for(int s=0;s<sweeps;s++){for(int i=0;i<9;i++){R m=M[i*10];R nt=m>1e-300?t[i]-b[i]/m:(b[i]>0?-1:1);nt=max(-1.,min(1.,nt));R dl=nt-t[i];if(dl!=0){t[i]=nt;for(int j=0;j<9;j++)b[j]+=M[i*9+j]*dl;}}
    // certified value by tangent plane at t
    if(s%5==4||s==sweeps-1){R v=f,gap=0;for(int i=0;i<9;i++){v+=(b[i]+q[i])*t[i];gap+=2*(fabs(b[i])+b[i]*t[i]);}
      val=v-gap;if(gap<1e-3*fabs(v)+1e-14||val>0)break;}}
  for(int i=0;i<9;i++)p[i]=c[i]+h[i]*t[i];
  return val;}

// relaxed convex problem min over mean m in box, variance h^2-(m-c)^2 on active coords. returns 1 if certified. m warm start / result
static int relax(const R*c,const R*h,R*m,R*loss,R*lb,int&nS,int maxit,R tol,int*tq=nullptr,int*ab=nullptr){
  R act[9];for(int i=0;i<9;i++)act[i]=1;R old[9],stp=1,Gold=1e99;*lb=-1e99;Mat Y,A,H;R dd[9];
  for(int i=0;i<9;i++)m[i]=max(c[i]-h[i],min(c[i]+h[i],m[i]));
  for(int it=0;it<maxit;it++){
    R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=m[i];for(int i=0;i<10;i++)for(int j=0;j<10;j++)Y[i*10+j]=y[i]*y[j];
    for(int i=0;i<9;i++)if(act[i]>0)Y[(i+1)*11]+=max(0.,h[i]*h[i]-(m[i]-c[i])*(m[i]-c[i]));
    R G=build(Y,A,y,&H);nS++;R p[9];for(int i=0;i<9;i++)p[i]=m[i];
    R v=qp(A,c,h,p,dd,20);if(v>*lb){*lb=v;}
    if(v>tol){if(!tq)return 1;
      R mq[9],y2[10];y2[0]=1;*ab=0;for(int i=0;i<9;i++){tq[i]=(int)nearbyint((m[i]-c[i])/h[i]*999);mq[i]=c[i]+h[i]*(tq[i]/999.);y2[i+1]=mq[i];if(act[i]>0)*ab|=1<<i;}
      Mat Y2,A2;for(int i=0;i<10;i++)for(int j=0;j<10;j++)Y2[i*10+j]=y2[i]*y2[j];for(int i=0;i<9;i++)if(act[i]>0)Y2[(i+1)*11]+=max(0.,h[i]*h[i]-(mq[i]-c[i])*(mq[i]-c[i]));
      build(Y2,A2);nS++;if(qp(A2,c,h,mq,dd,200)>tol)return 1;}
    for(int i=0;i<9;i++){R r=(m[i]-c[i])/h[i],g=0;for(int j=0;j<10;j++)g+=A[(i+1)*10+j]*y[j];g*=h[i];if(act[i]>0)g-=A[(i+1)*11]*h[i]*h[i]*r;loss[i]=max(dd[i],.4*h[i]*h[i])*(1-.9*r*r)+2*(fabs(g)+g*r);}
    if(G<=(tol<1?tol:-1e9))return 0;
    if(it==maxit-1)return 0;
    if(G>Gold*(1+1e-9)&&stp>.1){stp/=2;for(int i=0;i<9;i++)m[i]=(m[i]+old[i])/2;continue;}
    bool ch=false;for(int i=0;i<9;i++){R a=A[(i+1)*11]<0;if(a!=act[i]){act[i]=a;ch=true;}}
    Gold=ch?1e99:G;stp=1;
    // model in t: q_A + (1/2)(u-m)Hg(u-m)+ D
    R M[81],b[9],t[9];for(int i=0;i<9;i++){t[i]=(m[i]-c[i])/h[i];b[i]=0;for(int j=0;j<10;j++)b[i]+=A[(i+1)*10+j]*y[j];b[i]*=h[i];if(act[i]>0)b[i]-=A[(i+1)*11]*h[i]*h[i]*t[i];old[i]=m[i];}
    for(int i=0;i<9;i++)for(int j=0;j<9;j++)M[i*9+j]=(A[(i+1)*10+j+1]+H[(i+1)*10+j+1])*h[i]*h[j];
    for(int i=0;i<9;i++){M[i*10]+=dd[i]+1e-12;}
    for(int s=0;s<40;s++){R mx=0;for(int i=0;i<9;i++){R nt=max(-1.,min(1.,t[i]-b[i]/M[i*10]));R d=nt-t[i];if(d!=0){mx=max(mx,fabs(d));t[i]=nt;for(int j=0;j<9;j++)b[j]+=M[i*9+j]*d;}}if(mx<1e-4)break;}
    for(int i=0;i<9;i++)m[i]=c[i]+h[i]*t[i];
  }
  return 0;}
