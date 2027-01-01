/* One Monte Carlo sweep of the stationary scalar gap process in discrete time.
   usage: gap in.bin out.bin N seed
   in.bin : doubles n, Nfft, dt, zeta, lam, w[0..n] (memory weights, w[0] unused), D[0..n] (MSD at lag j*dt), c0 (sd of the frozen increment), a[0..Nfft-1] (spectral amplitudes of increments)
   out.bin: sums over samples of f_n f_{n-j} (j=0..n), V''_n H_{n,n-j} (j=0..n), then batch sums of second and third lag moments, f_n, f_n^2, f*v, f*hdot, V''_n
   Free path h_f(0) = u = -Exp(1), which is the exact e^u du measure on h_f(0)<0. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <complex.h>
static unsigned long s[2];
static double U(void){unsigned long a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return ((s[1]+b)>>11)*(1.0/9007199254740992.0)+1e-17;}
static void fft(double complex*x,int N,const double complex*tw){
 for(int i=1,j=0;i<N;i++){int b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){double complex t=x[i];x[i]=x[j];x[j]=t;}}
 for(int L=2;L<=N;L<<=1){int h=L/2,st=N/L;for(int i=0;i<N;i+=L)for(int k=0;k<h;k++){double complex o=x[i+k],q=x[i+k+h]*tw[k*st];x[i+k]=o+q;x[i+k+h]=o-q;}}}
static double dot(const double*a,const double*b,int n){double r=0;for(int i=0;i<n;i++)r+=a[i]*b[i];return r;}
int main(int c,char**v){FILE*f=fopen(v[1],"rb");double hd[5];if(fread(hd,8,5,f)!=5)return 1;int n=hd[0],M=hd[1];double dt=hd[2],ze=hd[3],lam=hd[4];long N=atol(v[3]);
 s[0]=atol(v[4])*7919+12345;s[1]=987654321;for(int i=0;i<100;i++)U();
 double*w=malloc(8*(n+1)),*D=malloc(8*(n+1)),*a=malloc(8*M),c0;
 if(fread(w,8,n+1,f)!=n+1||fread(D,8,n+1,f)!=n+1||fread(&c0,8,1,f)!=1||fread(a,8,M,f)!=M)return 1;fclose(f);
 double*wr=malloc(8*(n+1));double chi0=0;for(int j=1;j<=n;j++)chi0+=w[j];for(int j=0;j<=n;j++)wr[n-j]=w[j]; /* wr[n-j]=w[j] */
 double complex*g=malloc(16*M),*tw=malloc(16*M);for(int k=0;k<M/2;k++)tw[k]=cexp(-2*M_PI*I*k/M);
 double*F=malloc(8*(n+1)),*z=malloc(8*(n+1)),*y=malloc(8*(n+1)),*K=malloc(8*(n+1)),*ff=malloc(8*(n+1));
 double*CC=calloc(n+1,8),*RR=calloc(n+1,8);enum{B=20,Q=7};static double bs[B][Q];double A=ze/dt+chi0;
 for(long q=0;q<N;q++){int bt=q*B/N;
  if(q%2==0){for(int k=0;k<M;k++){double r=sqrt(-2*log(U())),t=2*M_PI*U();g[k]=a[k]*r*cexp(I*t);}fft(g,M,tw);}
  double r=sqrt(-2*log(U()))*cos(2*M_PI*U()),u=log(U()),x=0;
  F[n]=u;double v0=0;for(int i=n;i>0;i--){double d=c0*r+(q%2?cimag(g[i]):creal(g[i]));if(i==n)v0=d/dt;x-=d;F[i-1]=u+x+D[n-i+1];}
  int i0=0;while(F[i0]>=0)i0++;
  /* forward: (A+lam*[h<0]) z_i = -lam F_i [h<0] + ze/dt z_{i-1} + sum_j w_j z_{i-j} */
  for(int i=i0;i<=n;i++){double b=(i>i0?ze/dt*z[i-1]:0)+dot(wr+n-i+i0,z+i0,i-i0);double zz=b/A;if(F[i]+zz<0){zz=(b-lam*F[i])/(A+lam);K[i]=lam;}else K[i]=0;z[i]=zz;ff[i]=K[i]>0?-lam*(F[i]+zz):0;}
  if(K[n]>0){ /* adjoint */
   double m2=0,m3=0;
   for(int i=n;i>=i0;i--){double b=i==n?1:ze/dt*y[i+1]+dot(w+1,y+i+1,n-i);y[i]=b/(A+K[i]);double t=K[n]*y[i]*K[i],l=(n-i)*dt;RR[n-i]+=t;CC[n-i]+=ff[n]*ff[i];m2+=t*l*l;m3+=t*l*l*l;}
   double fv=ff[n]*v0,hd2=n>i0?ff[n]*(v0+(D[0]-D[1])/dt+(z[n]-z[n-1])/dt):0;double o[Q]={m2,m3,ff[n],ff[n]*ff[n],fv,hd2,K[n]};for(int p=0;p<Q;p++)bs[bt][p]+=o[p];}
 }
 f=fopen(v[2],"wb");fwrite(CC,8,n+1,f);fwrite(RR,8,n+1,f);fwrite(bs,8,B*Q,f);fclose(f);return 0;}
