#include <set>
#include <array>
#include <fstream>
#include <string>
// adaptive cover of the exceptional cells for every ring. output: one line per accepted box
#include "search.hpp"
#include "tail.hpp"
#include <omp.h>
static vector<unsigned char> MK;static bool hit(int i0,int j0,int ni,int nj){for(int i=i0;i<min(768,i0+ni);i++)for(int j=j0;j<min(560,j0+nj);j++)if(MK[i*560+j])return true;return false;}
struct Task{int i,j,ni,nj,r;};
int main(int c,char**v){int R0=atoi(v[1]),R1=atoi(v[2]);int SI=atoi(v[3]),SJ=atoi(v[4]);FILE*f=fopen("mask.bin","rb");MK.resize(768*560);if(fread(MK.data(),1,MK.size(),f)!=MK.size())return 1;fclose(f);
  vector<D> ed={1.35,1.45,1.57,1.73,1.93,2.2,2.55,3.0,3.6,4.4,5.4,6.8,8.4,10.2};while(ed.back()<45)ed.push_back(ed.back()+2);if(R0<0){printf("%zu rings last %.2f\n",ed.size()-1,ed.back());return 0;}
  set<array<int,3>> known;for(const char*nm:{"all_frozen.txt","ext_frozen.txt"}){ifstream g(nm);string L;while(getline(g,L)){int r,i,j;if(sscanf(L.c_str(),"%d %d %d",&r,&i,&j)==3)known.insert({r,i,j});}}vector<Task> q;for(int r=R0;r<R1;r++)for(int i=0;i<768;i+=SI)for(int j=0;j<560;j+=SJ)if(hit(i,j,SI,SJ)&&!known.count({r,i,j}))q.push_back({i,j,SI,SJ,r});
  double t0=now(),cpu=0;long nn=0;int acc=0,fail=0;
  #pragma omp parallel
  #pragma omp single
  {
    struct G{static void go(Task t,const vector<D>&ed,double&cpu,long&nn,int&acc,int&fail){double s=now();D lb=-(ed[t.r]+ed[t.r+1])/2,h=(ed[t.r+1]-ed[t.r])/2*(1+1e-12),w=t.ni/2048.,wt=t.nj*.000125,xc=.25+(t.i+t.ni/2.)/1024,tc=.86+(t.j+t.nj/2.)*.00025;bool ok=false;Out o;Par p;long mine=0;int stage=0;
      try{Box B;B.init(xc,tc,w,wt);auto dv=devs(B);Poly P;D b=exp(lb);NE=24;nodes(B,lb,h,sqrt(b)*exp(h/2),6,6,8,P);D S[3]={0,0,0};for(int k=0;k<3;k++)for(D e:P.q[k])S[k]+=fabs(e);D imm=exp(lb+h)<2e-2?2.2:PI/4*.999;const D C4[3]={4,6,4},tol[3]={3e-3,1e-4,1e-3};const int ne[3]={32,38,42};
        int s0=3;for(int g=0;g<3&&s0==3;g++){D lim[3];for(int k=0;k<3;k++)lim[k]=C4[k]*exp(2*B.Lam[k]*h)+(k<g?1e-3:k==1?3e-4:3*tol[k])*S[k];int cnt;D w;if(leaves(P,lim,cnt,w,g+1,200))s0=g;}
        if(s0==3&&t.ni<=2)s0=2;
        for(stage=s0;stage<3&&!ok;stage++){auto C=choose(B,lb,h,stage,log(S[stage]),log(tol[stage]),imm,dv);if(C.cost>2.5e5)continue;p=C.p;ok=true;if(ok)break;}
      }catch(Fail&e){}
      double el=now()-s;
      #pragma omp critical
      {cpu+=el;nn+=mine;if(ok){acc++;printf("%d %d %d %d %d %.17g %.17g %.17g %d %d %d %d %.3g %.1e %.1e %.1e %.1e %.1e %.1e %.2f %d\n",t.r,t.i,t.j,t.ni,t.nj,p.rx,p.rt,p.rz,p.nx,p.nt,p.nz,o.leaves,o.worst,o.e[0]/o.S[0],o.e[1]/o.S[1],o.e[2]/o.S[2],o.rnd[0]/o.S[0],o.rnd[1]/o.S[1],o.rnd[2]/o.S[2],el,stage);fflush(stdout);}
       else if(t.ni<=2){fail++;printf("FAIL %d %d %d %d %d\n",t.r,t.i,t.j,t.ni,t.nj);fflush(stdout);}}
      if(!ok&&t.ni>2){int a=t.ni/2,b=t.nj/2;for(int u=0;u<2;u++)for(int w=0;w<2;w++)if(hit(t.i+u*a,t.j+w*b,a,b)){Task n={t.i+u*a,t.j+w*b,a,b,t.r};
        #pragma omp task firstprivate(n) shared(ed,cpu,nn,acc,fail)
        go(n,ed,cpu,nn,acc,fail);}}}};
    for(auto&t:q){
      #pragma omp task firstprivate(t) shared(ed,cpu,nn,acc,fail)
      G::go(t,ed,cpu,nn,acc,fail);}
  }
  fprintf(stderr,"rings %d-%d start %zu accepted %d failed %d nodes %.3g cpu %.0f s wall %.0f s\n",R0,R1,q.size(),acc,fail,(double)nn,cpu,now()-t0);}
