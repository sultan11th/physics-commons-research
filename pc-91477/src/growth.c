/* growth.c: phase function P on the line Im x = pi/2 - delta, by Taylor steps for the
   half-period system.  usage: growth a lambda delta K [i0 i1]
   K phases per period.  With i0 i1 only phases i0<=i<i1 are done, then combine parts: largest max, sum of means
   prints delta, L=log(1/delta), max log|P|, mean log|P|, relative change over the last half period */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex C;
#define ORD 26
#define NF 10
static double a,lam;
static void entries(C s,C e[4]){            /* e = A(++),B(+-),C(--),D(-+), factor p removed */
  double S=cabs(s),t=0,PI=M_PI; C al[2]={1,0},be[2]={0,1}, z=-a+I;
  double fl=2*fmin(1/sqrt(S+1),.5);
  while(t<PI-1e-15){
    double ft=2*exp(-a*t)*fabs(sin(t)), dt=fmin(2.0/(S*fmax(ft,fl)+3*lam+3),PI-t), F[NF];
    C w=2*cexp(z*t); for(int m=0;m<NF;m++){F[m]=cimag(w);w*=z*dt/(m+1);}
    for(int j=0;j<2;j++){ C A[ORD+1],B[ORD+1]; A[0]=al[j];B[0]=be[j]; C sa=0,sb=0;
      for(int n=0;n<ORD;n++){ C acc=0; int mm=n<NF-1?n:NF-1; for(int m=0;m<=mm;m++)acc+=F[m]*B[n-m];
        A[n+1]=lam*dt*B[n]/(n+1); B[n+1]=(lam*dt*A[n]-s*dt*acc)/(n+1);}
      for(int n=ORD;n>=0;n--){sa+=A[n];sb+=B[n];} al[j]=sa;be[j]=sb; }
    t+=dt; }
  e[0]=al[0];e[1]=be[0];e[2]=be[1];e[3]=al[1]; }
int main(int c,char**v){
  a=atof(v[1]);lam=atof(v[2]);double d=atof(v[3]);int K=atoi(v[4]);
  double h=M_PI*a,q=exp(-h),p=exp(-lam*M_PI),cc=lam*sqrt(M_PI)/2,M=2*(1+q)/(1+a*a);
  double b=.25+(log(lam*sqrt(M_PI))-lam*M_PI)/h, r=fmax(300.,12/M*log(1/d+3)/sin(d));
  double mx=-1e300,mean=0,err=0;
  int i0=c>6?atoi(v[5]):0,i1=c>6?atoi(v[6]):K;
  for(int i=i0;i<i1;i++){ C x=log(r)+i*h/K+I*(M_PI/2-d),u0=1,u1=1,V[3]={0,0,0};
    int n=ceil((creal(x)+14)/h);
    for(int k=n;k>=0;k--){ C xx=x-k*h,e[4]; entries(cexp(xx),e);
      C w0=p*(e[1]*u0+e[0]*u1),w1=p*(e[2]*u0+e[3]*u1);u0=w0;u1=w1;
      C H=cexp(-xx*xx/(4*h)+b*xx); V[0]=V[1];V[1]=V[2];V[2]=(u0+cexp(xx/2)*u1/cc)/H/4; }
    double g=exp(-h/2); C P=(V[2]-g*V[1])/(1-g),P0=(V[1]-g*V[0])/(1-g);
    double l=log(cabs(P)); mean+=l/K; if(l>mx)mx=l; err=fmax(err,cabs(P-P0)); }
  printf("%.10e %.6f %.6f %.6f %.1e\n",d,log(1/d),mx,mean,err/exp(mx)); return 0; }
