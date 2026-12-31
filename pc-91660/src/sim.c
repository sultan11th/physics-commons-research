// ARW stationary sampler (all-active start, abelian stack toppling). usage: sim n lambda samples seed
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline double U(){return (nx()>>11)*0x1p-53;}
int n;int *c,*sl,*st,*in;int top;
static inline void push(int v){if(!in[v]){in[v]=1;st[top++]=v;}}
// sites: spine 1..n, teeth n+2..2n+1 (tooth of i = n+1+i)
void run(int comb,double q){int N=2*n+2;top=0;for(int v=0;v<N;v++){c[v]=0;sl[v]=0;in[v]=0;}
 for(int i=1;i<=n;i++){c[i]=1;push(i);if(comb){c[n+1+i]=1;push(n+1+i);}}
 while(top){int v=st[--top];in[v]=0;
  while(c[v]>0&&!sl[v]){ if(U()<q){if(c[v]==1)sl[v]=1;continue;}
   int w; if(v>n+1)w=v-n-1; else if(comb){double u=U()*3;w=u<1?v-1:u<2?v+1:v+n+1;} else w=(nx()>>63)?v+1:v-1;
   c[v]--; if(w==0||w==n+1)continue; c[w]++;sl[w]=0;
   if(c[v]==0){v=w; if(in[v]){break;} } else push(w);
  }
 }}
int main(int a,char**b){n=atoi(b[1]);double l=atof(b[2]);int M=atoi(b[3]);uint64_t z=atoll(b[4]);
 for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}
 int N=2*n+2;c=malloc(4*N);sl=malloc(4*N);st=malloc(4*N);in=malloc(4*N);
 double q=l/(1+l),S[4]={0},S2[4]={0};double lp=l*(4+3*l)/(2*(1+l));
 // bulk window = middle half
 for(int m=0;m<M;m++){double x[4]={0};int lo=n/4+1,hi=n-n/4;
  run(1,q);for(int i=lo;i<=hi;i++){x[0]+=c[n+1+i];x[1]+=c[i];}
  run(0,q);for(int i=lo;i<=hi;i++)x[2]+=c[i];
  run(0,lp/(1+lp));for(int i=lo;i<=hi;i++)x[3]+=c[i];
  for(int k=0;k<4;k++){x[k]/=(hi-lo+1);S[k]+=x[k];S2[k]+=x[k]*x[k];}}
 printf("n=%d lam=%g M=%d",n,l,M);const char*nm[4]={"T","B","I","I(l')"};
 for(int k=0;k<4;k++){double m=S[k]/M;printf(" %s=%.5f(%.5f)",nm[k],m,sqrt((S2[k]/M-m*m)/(M-1)));}
 printf(" B/I=%.4f T/B=%.4f I/sqrt(l)=%.3f\n",S[1]/S[2],S[0]/S[1],S[2]/M/sqrt(l));}
