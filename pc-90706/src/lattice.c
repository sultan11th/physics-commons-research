/* Lattice transfer matrices in the channel basis, flag chain.
   T = U exp(lam X), X = i S K, K_{(n,s),(m,t)} = d_n Vhat_{nm} d_m, d = v^{-1/2}.
   Prints N gamma_N / lam^2 (direct, and cv: the same after subtracting the first order term
   lam Re <psi, X psi>, which has mean zero given the past because V has mean zero) and the flag average of q q'/2 or q^2 - sum x^2 p^2 / 2.
   args: beta N lam steps seed E h1 h2 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
typedef double complex cd;
static uint64_t s[4];
static uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static uint64_t nxt(void){uint64_t r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static double uni(void){return (nxt()>>11)*0x1.0p-53;}
static double gau(void){double a=1-uni(),b=uni();return sqrt(-2*log(a))*cos(2*M_PI*b);}
#define MX 64
static cd B[MX][2*MX], G[MX][MX], ex[MX][MX], y[MX], Up[MX], Um[MX];
static double x[MX], d[MX], pot[MX];
int main(int c,char**v){
  int beta=atoi(v[1]),N=atoi(v[2]);double lam=atof(v[3]);long L=atol(v[4]);uint64_t sd=atol(v[5]);
  double E=atof(v[6]),h1=atof(v[7]),h2=atof(v[8]);
  for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
  double g=beta==1?0:M_PI/(2*N),sv=0,si=0;
  for(int n=0;n<N;n++){double th=g+2*M_PI*n/N;cd r=2+2*h2*cexp(I*th);double R=cabs(r),de=carg(r),ka=acos((E-2*h1*cos(th))/R);
    double ve=R*sin(ka);x[n]=1/ve;d[n]=sqrt(x[n]);Up[n]=cexp(I*(de+ka));Um[n]=cexp(I*(de-ka));sv+=ve;si+=1/ve;}
  for(int n=0;n<N;n++)for(int z=0;z<N;z++)ex[n][z]=cexp(2*M_PI*I*((n*z)%N)/N)/sqrt(N);
  /* Haar g, flag vectors (g_j, conj g_j) with - block index n standing for channel (-n,-), beta 1; independent second block for beta 2 */
  for(int rep=0;rep<2;rep++){
    for(int j=0;j<N;j++){for(int n=0;n<N;n++)G[j][n]=gau()+I*gau();
      for(int t=0;t<2;t++)for(int i=0;i<j;i++){cd q=0;for(int n=0;n<N;n++)q+=conj(G[i][n])*G[j][n];for(int n=0;n<N;n++)G[j][n]-=q*G[i][n];}
      double a=0;for(int n=0;n<N;n++)a+=creal(G[j][n]*conj(G[j][n]));a=1/sqrt(a);for(int n=0;n<N;n++)G[j][n]*=a;}
    if(rep==0){for(int j=0;j<N;j++)for(int n=0;n<N;n++){B[j][n]=G[j][n]/sqrt(2);if(beta==1)B[j][N+(N-n)%N]=conj(G[j][n])/sqrt(2);}if(beta==1)break;}
    else for(int j=0;j<N;j++)for(int n=0;n<N;n++)B[j][N+n]=G[j][n]/sqrt(2);
  }
  long burn=(long)(5*N/(lam*lam)); double cg=0,cg2=0,bc=0; double lg=0,lg2=0,fa=0,fa2=0,p4=0,bl=0,bf=0;long nb=40,blk=L/nb;
  for(long it=-burn;it<blk*nb;it++){
    for(int z=0;z<N;z++)pot[z]=sqrt(3.)*(2*uni()-1);
    double lin=0;
    for(int j=0;j<N;j++){
      /* psi = sum_n (a_n+ + a_n-) d_n chi_n ; delta a_{n,s} = i s lam d_n <chi_n, V psi> */
      for(int z=0;z<N;z++)y[z]=0;
      for(int n=0;n<N;n++){cd a=(B[j][n]+B[j][N+n])*d[n];for(int z=0;z<N;z++)y[z]+=a*ex[n][z];}
      for(int z=0;z<N;z++)y[z]*=pot[z];
      for(int n=0;n<N;n++){cd a=0;for(int z=0;z<N;z++)a+=conj(ex[n][z])*y[z];a*=I*lam*d[n];
        if(j==N-1)lin+=creal(conj(B[j][n])*a)-creal(conj(B[j][N+n])*a);
        B[j][n]=Up[n]*(B[j][n]+a);B[j][N+n]=Um[n]*(B[j][N+n]-a);}
    }
    double nr=1;
    for(int j=0;j<N;j++){
      for(int i=0;i<j;i++){cd q=0;for(int n=0;n<2*N;n++)q+=conj(B[i][n])*B[j][n];for(int n=0;n<2*N;n++)B[j][n]-=q*B[i][n];}
      nr=0;for(int n=0;n<2*N;n++)nr+=creal(B[j][n])*creal(B[j][n])+cimag(B[j][n])*cimag(B[j][n]);
      nr=sqrt(nr);for(int n=0;n<2*N;n++)B[j][n]/=nr;}
    if(it<0)continue;
    double q=0,qp=0,s4=0;for(int n=0;n<N;n++){double p=2*creal(B[N-1][n]*conj(B[N-1][n])),pp=2*creal(B[N-1][N+n]*conj(B[N-1][N+n]));q+=x[n]*p;qp+=x[n]*pp;s4+=x[n]*x[n]*p*p;}
    bl+=log(nr);bc+=log(nr)-lin;bf+=beta==2?q*qp/2:q*qp-s4/2;p4+=s4;
    if((it+1)%blk==0){double a=N*bl/blk/(lam*lam),b=bf/blk;lg+=a;lg2+=a*a;{double e=N*bc/blk/(lam*lam);cg+=e;cg2+=e*e;bc=0;}fa+=b;fa2+=b*b;bl=bf=0;}
  }
  lg/=nb;fa/=nb;cg/=nb;cg2=sqrt((cg2/nb-cg*cg)/(nb-1));lg2=sqrt((lg2/nb-lg*lg)/(nb-1));fa2=sqrt((fa2/nb-fa*fa)/(nb-1));
  double iso=0;for(int j=0;j<N;j++)for(int i=0;i<=j;i++){cd q=0;for(int n=0;n<N;n++)q+=conj(B[i][n])*B[j][n]-conj(B[i][N+n])*B[j][N+n];if(cabs(q)>iso)iso=cabs(q);}
  printf("beta %d N %d lam %g steps %ld seed %s direct %.5f +- %.5f cv %.5f +- %.5f flag %.5f +- %.5f drude %.5f rpp %.5f isotropy %.1e\n",beta,N,lam,blk*nb,v[5],lg,lg2,cg,cg2,fa,fa2,(si/sv)/beta,(si/N)*(si/N)/beta,iso);
}
