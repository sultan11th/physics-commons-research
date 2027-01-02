// Same calculation as response.py in quadruple precision (about 33 digits).
// g++ -O2 -fext-numeric-literals response_quad.cpp -lquadmath -o respq ; usage: respq gnum gden T1 T2 ...
// prints g T M h Phi2 Phi3 N check, u = 1
#include <quadmath.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std; typedef __float128 R; typedef __complex128 C;
static const R PI=M_PIq;
static C mk(R a,R b){C z;__real__ z=a;__imag__ z=b;return z;}
static R re(C z){return __real__ z;} static R im(C z){return __imag__ z;}
struct S{R g,a,T,L0,c,s,h,Sg,Cg;int n;
 void ini(R g_,R T_){g=g_;a=1-g;T=T_;Sg=cosq(PI*g/2);Cg=sinq(PI*g/2);n=(int)(80/(2*T*(a<g?a:g)))+3;R B=a,D=a*a/2;
  for(int m=1;m<=n;m++){R v=2*m*T;R s1=sinhq(v),sa=sinhq(a*v);B+=2*sa/s1;R u=a*sa/s1-(coshq(a*v)-1)*coshq(v)/s1/s1;D+=2*u;}
  L0=2*Sg/sqrtq(D);c=L0/(4*Sg*Sg*Cg);s=Cg*L0*B/Sg;h=1/(2*s);}
 // X, dX/dt and w at t
 void ev(C t,C&X,C&dX,C*w=0){X=0;dX=0;if(w)*w=0;for(int m=-n-1;m<=n;m++){C v=t-(2*m+1)*T;C ch=ccoshq(v);X+=1/ch;dX-=csinhq(v)/(ch*ch);if(w)*w+=ccoshq(a*v)/ch;}X*=L0;dX*=L0;}
};
int main(int ac,char**av){
 R g=(R)atoi(av[1])/atoi(av[2]);
 for(int q=3;q<ac;q++){S o;o.ini(g,strtoflt128(av[q],0));C X,dX,w;
  o.ev(mk(0,0),X,dX);R M=re(X);o.ev(mk(o.T,0),X,dX);R L=re(X);R aX=-(M+L)/2,rho=(L-M)/4,nn=-2*cosq(PI*g);
  R xm=(M-aX)/rho,zm=(xm+sqrtq(xm*xm-4))/2,lz=logq(zm);int N=2*(int)(3*74/lz/2);if(N<256)N=256;int H=N/2;
  vector<C> z[2],x[2],W[2],G[2];R err=0;
  for(int k=0;k<2;k++){R r=expq(lz*(k+1)/3);z[k].resize(N);x[k].resize(N);W[k].resize(N);G[k].resize(N);C cur=0,xp=0;
   for(int i=0;i<=H;i++){C zz=i==H?mk(-r,0):r*cexpq(mk(0,2*PI*i/N));C xx=aX+rho*(zz+1/zz);C t;
    if(i==0||i==H){R lo=0,hi=PI;   // real points: bisection
     if(i==0)for(int j=0;j<125;j++){R mid=(lo+hi)/2;o.ev(mk(0,mid),X,dX);if(re(X)>re(xx))lo=mid;else hi=mid;}
     if(i==H){lo=PI/2+1e-9Q;hi=PI;for(int j=0;j<125;j++){R mid=(lo+hi)/2;o.ev(mk(o.T,mid),X,dX);if(re(X)<re(xx))lo=mid;else hi=mid;}}
     t=mk(i?o.T:0,lo);}
    else{for(int st=1;st<=4;st++){C y=xp+(xx-xp)*((R)st/4);int mx=st<4?3:9;for(int j=0;j<mx;j++){o.ev(cur,X,dX);C d=(X-y)/dX;cur-=d;if(cabsq(d)<1e-33Q)break;}}t=cur;}
    cur=t;xp=xx;C w1,w2,X2;o.ev(t,X,dX,&w1);R e=cabsq(X-xx);if(e>err)err=e;
    o.ev(t-mk(0,im(t)>0?PI:-PI),X2,dX,&w2);auto WW=[&](C Xv,C wv){return Xv/(4*o.Sg*o.Sg)+o.s/(4*o.Cg*o.Cg)-o.c*wv;};
    z[k][i]=zz;x[k][i]=xx+o.s;W[k][i]=WW(X,w1);G[k][i]=nn*WW(X2,w2);
    if(i>0&&i<H){int j=N-i;z[k][j]=conjq(zz);x[k][j]=conjq(x[k][i]);W[k][j]=conjq(W[k][i]);G[k][j]=conjq(G[k][i]);}}}
  // k and k' on the inner circle
  vector<C> k0(N),k1(N),wq(N),y2(N),thx(N);for(int i=0;i<N;i++){wq[i]=G[1][i]*rho*(z[1][i]-1/z[1][i])/(R)N;y2[i]=x[1][i]-W[1][i];thx[i]=rho*(z[0][i]-1/z[0][i]);}
  for(int i=0;i<=H;i++){C y=x[0][i]-W[0][i],a0=0,a1=0;for(int j=0;j<N;j++){C u=1/(y2[j]-y);C v=u*wq[j];a0+=v;a1+=v*u;}k0[i]=a0;k1[i]=a1;if(i>0&&i<H){k0[N-i]=conjq(a0);k1[N-i]=conjq(a1);}}
  vector<C> rt(N);for(int i=0;i<N;i++)rt[i]=cexpq(mk(0,-2*PI*i/N));
  auto dft=[&](vector<C>&f,vector<R>&o_){o_.resize(N);for(int j=0;j<N;j++){R sm=0;for(int i=0;i<N;i++)sm+=re(f[i]*rt[(long)i*j%N]);o_[j]=sm/N;}};
  vector<C> f(N);vector<R> Q,V;for(int i=0;i<N;i++)f[i]=k0[i]/thx[i];dft(f,Q);for(int i=0;i<N;i++)f[i]=x[0][i]-G[0][i];dft(f,V);
  R lr=lz/3,r1=expq(lr);R chk=fabsq(V[0]);R e2=fabsq(V[N-1]*r1*rho-1);if(e2>chk)chk=e2;if(err>chk)chk=err;
  int K=H-1;vector<R> pw(2*K+3);for(int j=0;j<(int)pw.size();j++)pw[j]=expq(-lr*j);
  auto get=[&](int j)->R{return j<H?Q[j]:(R)0;};
  vector<vector<R>> A(K,vector<R>(K+1));for(int j=1;j<=K;j++){for(int m=1;m<=K;m++)A[j-1][m-1]=(j==m)+m*get(j+m)*pw[m]*pw[m];A[j-1][K]=-get(j);}
  for(int i=0;i<K;i++){int p=i;for(int j=i+1;j<K;j++)if(fabsq(A[j][i])>fabsq(A[p][i]))p=j;swap(A[i],A[p]);for(int j=i+1;j<K;j++){R m=A[j][i]/A[i][i];if(m!=0)for(int l=i;l<=K;l++)A[j][l]-=m*A[i][l];}}
  vector<R> E(K);for(int i=K-1;i>=0;i--){R s=A[i][K];for(int l=i+1;l<K;l++)s-=A[i][l]*E[l];E[i]=s/A[i][i];}
  R F2=2*logq(rho),F3=-1,s2=0,s3=0;
  for(int i=0;i<N;i++){C iz=1/z[0][i],p=1,Ad=1;for(int m=1;m<=K;m++){p*=iz;Ad+=p*((R)m*E[m-1]*pw[m]);}C Wd=Ad/thx[i];s2+=re(k0[i]*Wd);s3+=re(k1[i]*Wd*Wd*Wd*thx[i]);}
  F2-=s2/N;F3+=s3/N;
  for(int sg=1;sg>=-1;sg-=2){R Aq=1,tW=0;for(int m=1;m<=K;m++){R sm=(sg<0&&(m&1))?-1:1;Aq+=sm*m*E[m-1]*pw[m];tW-=sm*m*V[m]*pw[m];}F3-=Aq*Aq*Aq/tW*sg/(2*rho);}
  char b[5][64];R o5[5]={o.T,M,o.h,F2,F3};for(int i=0;i<5;i++)quadmath_snprintf(b[i],64,i?"%.33Qe":"%.4Qf",o5[i]);
  printf("%d/%s %s %s %s %s %s %d %.1e\n",atoi(av[1]),av[2],b[0],b[1],b[2],b[3],b[4],N,(double)chk);fflush(stdout);}
}
