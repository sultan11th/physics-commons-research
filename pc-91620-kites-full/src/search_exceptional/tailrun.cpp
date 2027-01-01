#include "search.hpp"
#include "tail.hpp"
#include <omp.h>
static vector<unsigned char> MK;static bool hit(int i0,int j0,int ni,int nj){for(int i=i0;i<min(768,i0+ni);i++)for(int j=j0;j<min(560,j0+nj);j++)if(MK[i*560+j])return true;return false;}
struct Task{int i,j,ni,nj;};static int nac=0,fl=0;static double cpu=0;
static void go(Task t){double s=now();D w=t.ni/2048.,wt=t.nj*.000125,xc=.25+(t.i+t.ni/2.)/1024,tc=.86+(t.j+t.nj/2.)*.00025;bool ok=false;TOut o;int nx=24;D rx=5;NE=40;
  try{for(int nn:{24,32}){nx=nn;o=tail(xc,tc,w,wt,rx,nx,exp(-46.2)*(1+1e-12),1e-10,1e-5,1500);if((ok=o.ok))break;if(o.eps[0]/o.S[0]>.3||(o.eps[1]/o.S[1]>1&&o.leaves>50))break;if(o.e[0]/o.S[0]<1e-3&&o.e[1]/o.S[1]<1e-2)break;}}catch(Fail&e){}
  double el=now()-s;
#pragma omp critical
  {cpu+=el;if(ok){nac++;printf("%d %d %d %d %g %d %d %.3g %.1e %.1e %.1e %.1e %.1e %.1e %.2f %.2f %.1f\n",t.i,t.j,t.ni,t.nj,rx,nx,o.leaves,o.worst,o.e[0]/o.S[0],o.e[1]/o.S[1],o.rnd[0]/o.S[0],o.rnd[1]/o.S[1],o.eps[0]/o.S[0],o.eps[1]/o.S[1],o.ulo,o.rho0,el);fflush(stdout);}else if(t.ni<=2){fl++;printf("FAIL %d %d %d %d\n",t.i,t.j,t.ni,t.nj);fflush(stdout);}}
  if(!ok&&t.ni>2){int a=t.ni/2,b=t.nj/2;for(int u=0;u<2;u++)for(int v=0;v<2;v++)if(hit(t.i+u*a,t.j+v*b,a,b)){Task n={t.i+u*a,t.j+v*b,a,b};
#pragma omp task firstprivate(n)
    go(n);}}}
int main(){FILE*f=fopen("mask.bin","rb");MK.resize(768*560);if(fread(MK.data(),1,MK.size(),f)!=MK.size())return 1;fclose(f);double t0=now();
#pragma omp parallel
#pragma omp single
  for(int i=0;i<768;i+=16)for(int j=0;j<560;j+=32)if(hit(i,j,16,32)){Task t={i,j,16,32};
#pragma omp task firstprivate(t)
    go(t);}
  fprintf(stderr,"tail accepted %d failed %d cpu %.0f wall %.0f\n",nac,fl,cpu,now()-t0);}
