// search for the certificate. usage: search OUTFILE C NTHREADS NODECAP_PER_PIECE
#include "bb.h"
#include <string>
#include <random>
struct Box{R c[9],h[9],p[9];};
static vector<array<R,14>> dirs; static R TOL=1e-10;
static int husimi(const Box&b){for(size_t di=0;di<dirs.size();di++){auto&q=dirs[di];R re=q[0],im=0,er=0,ei=0; // u1 real
   re+=q[1]*b.c[0];im+=q[2]*b.c[0];er+=fabs(q[1])*b.h[0];ei+=fabs(q[2])*b.h[0];
   for(int a=0;a<4;a++){R x=b.c[1+2*a],y=b.c[2+2*a],hx=b.h[1+2*a],hy=b.h[2+2*a],C=q[3+2*a],S=q[4+2*a];
     re+=C*x-S*y;im+=C*y+S*x;er+=fabs(C)*hx+fabs(S)*hy;ei+=fabs(C)*hy+fabs(S)*hx;}
   R x=max(0.,fabs(re)-er),y=max(0.,fabs(im)-ei);if(x*x+y*y>1)return di;}return -1;}

static R TV(const R*u){ // direct quadrature of the excess, independent of build()
  static const int Nx=1500,Np=256;static vector<R> G;if(G.empty()){G.resize(Nx*49);for(int i=0;i<Nx;i++){R x=-1+(i+.5)*2/Nx;for(int a=0;a<7;a++)for(int b=0;b<7;b++){R g=0;for(int j=6;j>=0;j--)g=g*x+TT[a][b][j];if((a-b)&1)g*=sqrt(1-x*x);G[i*49+a*7+b]=g;}}}
  R re[7]={1,0,u[0],u[1],u[3],u[5],u[7]},im[7]={0,0,0,u[2],u[4],u[6],u[8]},s=0,n=0;for(int a=0;a<7;a++)n+=re[a]*re[a]+im[a]*im[a];
  for(int k=0;k<Np;k++){R f=2*PI*k/Np,cr[7],ci[7];for(int a=0;a<7;a++){R C=cos(a*f),S=sin(a*f);cr[a]=re[a]*C+im[a]*S;ci[a]=im[a]*C-re[a]*S;}
    for(int i=0;i<Nx;i++){R w=0;const R*g=&G[i*49];for(int a=0;a<7;a++)for(int b=0;b<7;b++)w+=g[a*7+b]*(cr[a]*cr[b]+ci[a]*ci[b]);if(w<0)s-=w;}}
  return s*3.5*2/Nx/Np-D00*n-CC*(n-1);}
struct Stat{long n=0,l=0,h=0,s=0;int md=0;R worst=1e9;bool cap=false;};
static void dfs(Box b,int d,string&o,Stat&S,long cap,const R*loc,mt19937_64&rg){
  if(S.n>cap){S.cap=true;return;}
  S.n++;S.md=max(S.md,d);R mx=0;for(int i=0;i<9;i++)mx=max(mx,fabs(b.c[i])+b.h[i]);
  if(mx>.4){int k=husimi(b);if(k>=0){S.h++;o+="H"+to_string(k)+" ";return;}}
  R loss[9]={},lb;int n=0,tq[9],ab;int r=relax(b.c,b.h,b.p,loss,&lb,n,14,TOL,tq,&ab);S.s+=n;
  if(r){S.l++;o+="C"+to_string(ab);for(int i=0;i<9;i++)o+=","+to_string(tq[i]);o+=" ";
    if(rg()%64==0){R u[9];for(int i=0;i<9;i++){R t=(rg()%2001)/1000.-1;if(rg()%3==0)t=b.h[i]>0?(b.p[i]-b.c[i])/b.h[i]:0;u[i]=b.c[i]+b.h[i]*t;}R f=TV(u);S.worst=min(S.worst,(f-lb)/(fabs(lb)+1e-7));}
    return;}
  R gm=0;for(int i=0;i<9;i++)gm=max(gm,b.h[i]/loc[i]);for(int i=0;i<9;i++)if(b.h[i]/loc[i]<gm/100)loss[i]=0;
  int sd=0;for(int i=1;i<9;i++)if(loss[i]>loss[sd])sd=i;
  if(!(loss[sd]>0)){R m=0;for(int i=0;i<9;i++)if(b.h[i]/loc[i]>m){m=b.h[i]/loc[i];sd=i;}}
  if(getenv("DBG")&&d==atoi(getenv("DBG"))){static mutex mu;lock_guard<mutex> g(mu);static int cnt=0;if(cnt++<3){R lb2;int n2=0;R q[9];printf("STUCK\n c");for(R x:b.c)printf(" %.5g",x);printf("\n h");for(R x:b.h)printf(" %.3g",x);printf("\n loss");for(R x:loss)printf(" %.3g",x);
    for(int f=1;f<=14;f++){for(int i=0;i<9;i++)q[i]=b.c[i];R l2[9];Mat Y,A;relax(b.c,b.h,q,l2,&lb2,n2,f,1e3);R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=q[i];for(int i=0;i<100;i++)Y[i]=y[i/10]*y[i%10];R G=build(Y,A);printf("\n it%d lb %.4g Gpure %.4g t",f,lb2,G);for(int i=0;i<9;i++)printf(" %.3f",(q[i]-b.c[i])/b.h[i]);}puts("");}}
  o+=to_string(sd)+" ";b.h[sd]/=2;Box c=b;b.c[sd]-=b.h[sd];c.c[sd]+=b.h[sd];dfs(b,d+1,o,S,cap,loc,rg);dfs(c,d+1,o,S,cap,loc,rg);}
int main(int argc,char**v){init();CC=atof(v[2]);int nth=atoi(v[3]);long cap=atol(v[4]);
  const int nt=16;for(int i=1;i<=nt;i++)for(int k=0;k<24;k++){if(i==nt&&k)continue;R th=PI*i/nt,ph=2*PI*k/24;array<R,14>q{};R C=cos(th/2),S=sin(th/2);q[0]=pow(C,6);int o=1;
    for(int a=2;a<7;a++){R s=SB[a]*pow(C,6-a)*pow(S,a);q[o++]=s*cos(a*ph);q[o++]=-s*sin(a*ph);}dirs.push_back(q);}
  // nested boxes, all sides dyadic
  vector<array<R,9>> B;const R w[9]={1,1,1,1,1,3/16.,3/16.,3/32.,3/32.};
  for(int k=-10;k<=-4;k++){array<R,9>b;for(int i=0;i<9;i++)b[i]=ldexp(w[i],k);B.push_back(b);}
  B.push_back({.125,.125,.125,.125,.125,.03125,.03125,.015625,.015625});
  B.push_back({.25,.25,.25,.25,.25,.09375,.09375,.0625,.0625});
  B.push_back({.5,.5,.5,.5,.5,.3125,.3125,.1875,.1875});
  B.push_back({1,1,1,1,1,.75,.75,.5,.5});
  B.push_back({1.75,1.7890625,1.7890625,1.75,1.75,1.578125,1.578125,1,1});
  struct P{Box b;int sh;string o;Stat s;};vector<P> ps;
  for(size_t s=0;s+1<B.size();s++)for(int i=0;i<9;i++)for(int g=1;g>=-1;g-=2){if(i<3&&g<0)continue;P p;p.sh=s;for(int j=0;j<9;j++){R L=j<i?B[s][j]:B[s+1][j],l=j<3?0:-L;p.b.c[j]=(L+l)/2;p.b.h[j]=(L-l)/2;p.b.p[j]=0;}
     p.b.c[i]=g*(B[s][i]+B[s+1][i])/2;p.b.h[i]=(B[s+1][i]-B[s][i])/2;ps.push_back(p);}
  atomic<size_t> nx{0};vector<thread> th;for(int t=0;t<nth;t++)th.emplace_back([&]{for(;;){size_t i=nx++;if(i>=ps.size())return;size_t j=ps.size()-1-i;mt19937_64 rg(j);dfs(ps[j].b,0,ps[j].o,ps[j].s,cap,w,rg);}});
  for(auto&t:th)t.join();
  vector<Stat> T(B.size());for(auto&p:ps){Stat&s=T[p.sh];s.n+=p.s.n;s.l+=p.s.l;s.h+=p.s.h;s.s+=p.s.s;s.md=max(s.md,p.s.md);s.worst=min(s.worst,p.s.worst);s.cap|=p.s.cap;}
  long tn=0;bool ok=true;for(size_t s=0;s+1<B.size();s++){printf("shell %g..%g nodes %ld cert %ld husimi %ld evals %ld depth %d sampled (f-LB)/LB min %.3g%s\n",B[s][0],B[s+1][0],T[s].n,T[s].l,T[s].h,T[s].s,T[s].md,T[s].worst,T[s].cap?" CAPPED":"");tn+=T[s].n;ok&=!T[s].cap;}
  printf("C %g total nodes %ld %s\n",CC,tn,ok?"COMPLETE":"INCOMPLETE");
  if(ok){FILE*f=fopen(v[1],"w");fprintf(f,"%zu %zu\n",B.size(),ps.size());for(auto&b:B){for(R x:b)fprintf(f,"%.17g ",x);fputs("\n",f);}for(auto&p:ps)fprintf(f,"%s\n",p.o.c_str());fclose(f);}
}
