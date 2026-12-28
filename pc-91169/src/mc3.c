/* Direct simulation of the three-particle model of claim 1 (d=1, unit masses, sequential pair sweep (12),(13),(23)).
   Average of cos(2 pi (q1-q2)/L) at the full steps, minus its mean under mu_beta (2000 x 2000 point quadrature).
   usage: mc3 L a dt gamma seconds seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
static uint64_t s[4]; static inline uint64_t rl(uint64_t x,int k){return x<<k|x>>(64-k);}
static double un(void){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return ((r>>11)+0.5)/9007199254740992.0;}
static double ga(void){static int h=0;static double g;if(h){h=0;return g;}double r=sqrt(-2*log(un())),t=2*M_PI*un();h=1;g=r*sin(t);return r*cos(t);}
static double L,a; static double w(double r){return r-L*rint(r/L);} static double b(double r){double x=1-r*r;return x>0?exp(1-1/x):0;}
int main(int c,char**v){L=atof(v[1]);a=atof(v[2]);double h=atof(v[3]),G=atof(v[4]),sec=atof(v[5]);uint64_t z=atoi(v[6]);
 for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ull;uint64_t y=z;y=(y^y>>30)*0xbf58476d1ce4e5b9ull;y=(y^y>>27)*0x94d049bb133111ebull;s[i]=y^y>>31;}
 int n=2000;double A=0,Z=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++){double x=L*i/n,y=L*j/n,e=exp(-a*(b(w(x))+b(w(y))+b(w(x+y))));Z+=e;A+=e*cos(2*M_PI*x/L);}A/=Z;
 double q[3]={0,.3,.9},p[3]={.5,-.2,-.3},S=0,S2=0;long B=(long)(2000/h),nb=0;int I[3]={0,0,1},J[3]={1,2,2};time_t T0=time(0);
 while(time(0)-T0<sec){double m=0;for(long t=0;t<B;t++){double F[3]={0,0,0},e[3],R[3];
  for(int i=0;i<3;i++)q[i]+=h/2*p[i];
  for(int k=0;k<3;k++){double r=w(q[I[k]]-q[J[k]]),x=1-r*r;R[k]=r;e[k]=x>0?exp(1-1/x):0;if(x>0){double f=a*2*r/(x*x)*e[k];F[I[k]]+=f;F[J[k]]-=f;}}
  for(int i=0;i<3;i++)p[i]+=h/2*F[i];
  for(int k=0;k<3;k++)if(e[k]>0){double u=p[I[k]]-p[J[k]],E=exp(-G*e[k]*(1+R[k]*R[k])*h),D=.5*((E-1)*u+sqrt(2*(1-E*E))*ga());p[I[k]]+=D;p[J[k]]-=D;}
  for(int i=0;i<3;i++){p[i]+=h/2*F[i];q[i]+=h/2*p[i];}
  m+=cos(2*M_PI*(q[0]-q[1])/L);}
  for(int i=0;i<3;i++)q[i]=w(q[i]); m/=B;if(nb++>0){S+=m;S2+=m*m;}}
 double M=nb-1,mu=S/M,er=sqrt((S2/M-mu*mu)/(M-1));
 printf("L=%g a=%g dt=%g gamma=%g steps=%.3g mu_beta(psi)=%.8f bias/dt^2= %+.4f +- %.4f\n",L,a,h,G,M*B,A,(mu-A)/h/h,er/h/h);}
