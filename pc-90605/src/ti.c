/* Thermodynamic integration of log I_p(n x n), modified two-neighbour model.
   d log I / d theta = E[|A| | filled] - p n^2, theta=log(p/(1-p)). MCMC conditioned on filling.
   usage: ti n N sweeps seed ; prints log I at p=1/N^2 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s[2]; static inline uint64_t rnd(){uint64_t a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return s[1]+b;}
static inline double U(){return (rnd()>>11)*(1.0/9007199254740992.0);}
static int n; static unsigned char A[66*66],B[66*66]; static int st[66*66];
static int filled(){ /* closure by queue */
  int w=n+2,top=0,c=0; memset(B,0,sizeof B);
  for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)if(A[y*w+x]){B[y*w+x]=1;st[top++]=y*w+x;c++;}
  while(top){int u=st[--top]; int d[4]={1,-1,w,-w};
    for(int k=0;k<4;k++){int v=u+d[k],x=v%w,y=v/w; if(x<1||y<1||x>n||y>n||B[v])continue;
      if((B[v+1]|B[v-1])&&(B[v+w]|B[v-w])){B[v]=1;c++;st[top++]=v;}}}
  return c==n*n;}
int main(int c,char**v){ n=atoi(v[1]);double N=atof(v[2]);long sw=atol(v[3]);s[0]=atol(v[4])*7919+13;s[1]=88172645463325252ULL; for(int i=0;i<50;i++)rnd();
  int w=n+2; double p1=0.6,th1=log(p1/(1-p1)),p0=1/(N*N),th0=log(p0/(1-p0)); int G=(int)ceil((th1-th0)/0.15); double h=(th1-th0)/G,acc=0,var=0;
  /* start value: log I at p1 by direct sampling */
  long ok=0,T=20000; for(long t=0;t<T;t++){for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)A[y*w+x]=U()<p1; ok+=filled();}
  double base=log((double)ok/T); int m=0;
  do{m=0;for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)m+=A[y*w+x]=U()<p1;}while(!filled());
  int *pos=malloc(sizeof(int)*w*w); 
  for(int g=0;g<=G;g++){ double th=th1-g*h,p=1/(1+exp(-th)),r=p/(1-p),sum=0,s2=0; long cnt=0; double blk=0;long nb=0;
    m=0;for(int y=1;y<=n;y++)for(int x=1;x<=n;x++)if(A[y*w+x])pos[m++]=y*w+x;
    long steps=sw*(long)(n*4+20), burn=steps/5;
    for(long t=0;t<steps+burn;t++){ double q=U();
      if(q<0.5){ /* move an occupied site: same row, same column, or near */
        int i=rnd()%m,u=pos[i],x=u%w,y=u/w,X=x,Y=y; int k=rnd()%3; if(k==0)X=1+rnd()%n; else if(k==1)Y=1+rnd()%n; else {X=x-1+rnd()%3;Y=y-1+rnd()%3;}
        if(X>=1&&Y>=1&&X<=n&&Y<=n&&!A[Y*w+X]){A[u]=0;A[Y*w+X]=1; if(filled())pos[i]=Y*w+X; else {A[u]=1;A[Y*w+X]=0;}} }
      else if(q<0.75){ /* add: choose uniform site */
        int X=1+rnd()%n,Y=1+rnd()%n,z=Y*w+X; if(!A[z]&&U()<r*n*n/(m+1.0)){A[z]=1;pos[m++]=z;} }
      else { int i=rnd()%m,z=pos[i]; if(U()<m/(r*n*n)){A[z]=0; if(filled()){pos[i]=pos[--m];} else A[z]=1;} }
      if(t>=burn){sum+=m;cnt++;blk+=m; if(cnt%(steps/20)==0){double b=blk/(steps/20);s2+=b*b;nb++;blk=0;}} }
    double e=sum/cnt,d=e-p*n*n,wgt=(g==0||g==G)?0.5:1; acc+=wgt*h*d; double vb=(s2/nb-e*e)/(nb-1); if(vb>0)var+=wgt*wgt*h*h*vb; }
  double lI=base-acc; printf("n %d N %g logI %.4f se %.4f  (logI+2n logN)/N %.5f\n",n,N,lI,sqrt(var),(lI+2*n*log(N))/N); return 0;}
