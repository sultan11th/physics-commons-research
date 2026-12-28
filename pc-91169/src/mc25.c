/* Sequential ABOBA as stated: N=25, d=3, a=25, lambda=1/2, L=(25/3)^(1/3). Time average of psi=|grad U|^2-Laplace U,
   whose mean under mu_beta is exactly 0 (integration by parts). usage: mc25 dt gamma seconds seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#define N 25
static uint64_t s[4]; static inline uint64_t rl(uint64_t x,int k){return x<<k|x>>(64-k);}
static double un(void){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return ((r>>11)+0.5)/9007199254740992.0;}
static double ga(void){static int h=0;static double g;if(h){h=0;return g;}double r=sqrt(-2*log(un())),t=2*M_PI*un();h=1;g=r*sin(t);return r*cos(t);}
int main(int c,char**v){double h=atof(v[1]),G=atof(v[2]),sec=atof(v[3]),L=cbrt(25./3);s[0]=atoi(v[4]);s[1]=77;s[2]=1234567;s[3]=99;for(int i=0;i<100;i++)un();
 double q[N][3],p[N][3],F[N][3],m[3]={0,0,0};for(int i=0;i<N;i++)for(int k=0;k<3;k++){q[i][k]=L*un();p[i][k]=ga();m[k]+=p[i][k]/N;}for(int i=0;i<N;i++)for(int k=0;k<3;k++)p[i][k]-=m[k];
 double T0=time(0),t=0,bs=0,S=0,S2=0,K=0;long nb=0,n=0,B=(long)(20/h),tot=0;
 for(;;){for(int i=0;i<N;i++)for(int k=0;k<3;k++){q[i][k]+=h/2*p[i][k];F[i][k]=0;}
  static double R[300][4];int I[300],J[300],a=0;double lap=0;
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=q[i][k]-q[j][k];d[k]-=L*rint(d[k]/L);r2+=d[k]*d[k];}
   if(r2>=1)continue;double w=1/(1-r2),b=exp(1-w),g1=-25*b*w*w,g2=25*b*(w*w*w*w-2*w*w*w);for(int k=0;k<3;k++){F[i][k]-=2*g1*d[k];F[j][k]+=2*g1*d[k];R[a][k]=d[k];}R[a][3]=b;I[a]=i;J[a]=j;a++;}
  for(int i=0;i<N;i++)for(int k=0;k<3;k++)p[i][k]+=h/2*F[i][k];
  for(int x=0;x<a;x++){int i=I[x],j=J[x];double*d=R[x],r2=d[0]*d[0]+d[1]*d[1]+d[2]*d[2],b=d[3],g[3],vd=0,gd=0;
   for(int k=0;k<3;k++){g[k]=ga();vd+=(p[i][k]-p[j][k])*d[k];gd+=g[k]*d[k];}vd/=r2;gd/=r2;
   double ep=exp(-G*b*(1+r2)*h),es=exp(-G*b*h),np=sqrt(-2*expm1(-2*G*b*(1+r2)*h)),ns=sqrt(-2*expm1(-2*G*b*h));
   for(int k=0;k<3;k++){double V=p[i][k]-p[j][k],W=ep*vd*d[k]+es*(V-vd*d[k])+np*gd*d[k]+ns*(g[k]-gd*d[k]),D=(W-V)/2;p[i][k]+=D;p[j][k]-=D;}}
  for(int i=0;i<N;i++)for(int k=0;k<3;k++){p[i][k]+=h/2*F[i][k];q[i][k]+=h/2*p[i][k];}
  /* psi at the full step position q^{n+1} */
  double f2=0;lap=0;for(int i=0;i<N;i++)for(int k=0;k<3;k++)F[i][k]=0;
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=q[i][k]-q[j][k];d[k]-=L*rint(d[k]/L);r2+=d[k]*d[k];}
   if(r2>=1)continue;double w=1/(1-r2),b=exp(1-w),g1=-25*b*w*w,g2=25*b*(w*w*w*w-2*w*w*w);for(int k=0;k<3;k++){F[i][k]-=2*g1*d[k];F[j][k]+=2*g1*d[k];}lap+=2*(6*g1+4*r2*g2);}
  for(int i=0;i<N;i++)for(int k=0;k<3;k++)f2+=F[i][k]*F[i][k];
  bs+=f2-lap;K+=f2;tot++;if(++n==B){n=0;bs/=B;nb++;if(nb>5){S+=bs;S2+=bs*bs;}bs=0;if(time(0)-T0>sec)break;}}
 double M=nb-5,mu=S/M,er=sqrt((S2/M-mu*mu)/(M-1));
 printf("dt=%-6g gamma=%-8g steps=%ld mean|F|^2=%.1f bias=%+.3f +- %.3f bias/(dt^2 mean|F|^2)=%+.3f +- %.3f\n",h,G,tot,K/tot,mu,er,mu/(h*h*K/tot),er/(h*h*K/tot));}
