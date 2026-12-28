// Search program: builds the tree of direction cells. Its output (one symbol per node, preorder) is the certificate.
// Every leaf is closed by a weak-duality bound that verify.py recomputes on its own.
// build: g++ -O3 -march=native -ffast-math -fno-finite-math-only -fopenmp -o tree tree.cpp
// run:   OMP_NUM_THREADS=12 ./tree ../runs/ustar.txt tree.txt 1 200 0.02
// arguments: optimal directions, output file, stride (1 = all 4096 roots), branching code (200 = midpoints, threshold 0.04),
// radius of the marked leaves, optional time limit in seconds
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <array>
#include <omp.h>
#include <string>
#include <algorithm>
using namespace std; typedef double D;
const int N=16; const D TARGET=3.7289322-2e-8; const D M=3;
struct V{D x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator*(D s,V a){return{s*a.x,s*a.y,s*a.z};}
static inline D dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline D len(V a){return sqrt(dot(a,a));} static inline V nrm(V a){return (1/len(a))*a;}
struct Node{V v[6][3];}; int own[15],vi[15]; const int off[6]={0,1,3,6,9,12},cnt[6]={1,2,3,3,3,3}; D sg[31][6]; V us[6]; D crad; long nsol=0;
#pragma omp threadprivate(nsol)
bool chol(D*A,D*b){for(int j=0;j<N;j++){D d=A[j*N+j];for(int k=0;k<j;k++)d-=A[j*N+k]*A[j*N+k];if(!(d>1e-300))return false;d=sqrt(d);A[j*N+j]=d;D id=1/d;
  for(int i=j+1;i<N;i++){D t=A[i*N+j];for(int k=0;k<j;k++)t-=A[i*N+k]*A[j*N+k];A[i*N+j]=t*id;}}
 for(int i=0;i<N;i++){D t=b[i];for(int k=0;k<i;k++)t-=A[i*N+k]*b[k];b[i]=t/A[i*N+i];}
 for(int i=N-1;i>=0;i--){D t=b[i];for(int k=i+1;k<N;k++)t-=A[k*N+i]*b[k];b[i]=t/A[i*N+i];}return true;}
// weak duality bound for the cell from the barrier multipliers at x
D dualbound(const Node&nd,const V*p,const D*x,D mu){
 V Y[6];for(int i=0;i<6;i++)Y[i]={0,0,0};D B=0;
 for(int c=0;c<31;c++){V w={0,0,0};for(int i=0;i<6;i++)w=w+(0.5*sg[c][i])*p[i];V y=(2*mu/(1-dot(w,w)))*w;B+=len(y);for(int i=0;i<6;i++)Y[i]=Y[i]+(0.5*sg[c][i])*y;}
 V s={0,0,0};for(int i=0;i<6;i++)s=s+p[i];V cc=(2*mu/(x[15]*x[15]-dot(s,s)))*s;for(int i=0;i<6;i++)Y[i]=Y[i]+cc;
 D n1=0,n2=0,t1=x[0],t2=x[1]+x[2];
 for(int j=1;j<6;j++){V w=(2*mu/(t1*t1-dot(p[j],p[j])))*p[j];n1+=len(w);Y[j]=Y[j]+w;}
 for(int j=2;j<6;j++){V w=(2*mu/(t2*t2-dot(p[j],p[j])))*p[j];n2+=len(w);Y[j]=Y[j]+w;}
 for(int j=2;j<5;j++){D q=mu/(x[15]+p[j].z-p[j+1].z);Y[j].z-=q;Y[j+1].z+=q;}
 D ka=Y[0].z-n1;for(int i=1;i<6;i++)for(int k=0;k<cnt[i];k++)ka=min(ka,dot(Y[i],nd.v[i][k])-(i==1?n2:0));
 return ka>0?B/ka:1e9;}
struct Sol{D ub;V p[6];D a[6];D x[N];};
bool solve(const Node&nd,Sol&S,D target,D tol){nsol++;
 V G[15];for(int k=0;k<15;k++)G[k]=nd.v[own[k]][vi[k]];
 D x[N];for(int k=0;k<15;k++)x[k]=0.04;x[0]=0.4;x[1]=x[2]=0.15;x[15]=2;D mu=0.1;const D nu=69;V p[6];S.ub=1e9;
 auto eval=[&](const D*x,D*g,D*H,D mu)->D{
  for(int k=0;k<N;k++)if(x[k]<=0)return INFINITY;
  V p[6];for(int i=0;i<6;i++){p[i]={0,0,0};for(int k=0;k<cnt[i];k++)p[i]=p[i]+x[off[i]+k]*G[off[i]+k];}
  D f=0;for(int k=0;k<15;k++)f-=x[k]/mu;f+=M*x[15]/mu;
  if(g){for(int k=0;k<15;k++)g[k]=-1/mu-1/x[k];g[15]=M/mu-1/x[15];memset(H,0,sizeof(D)*N*N);for(int k=0;k<N;k++)H[k*N+k]=1/(x[k]*x[k]);}
  D pr=1;for(int k=0;k<N;k++)pr*=x[k];f-=log(pr);
  D W[6][6]={};pr=1;
  for(int c=0;c<31;c++){V w={0,0,0};for(int i=0;i<6;i++)w=w+(0.5*sg[c][i])*p[i];D q=1-dot(w,w);if(q<=0)return INFINITY;pr*=q;
   if(g){D r[15];for(int k=0;k<15;k++)r[k]=sg[c][own[k]]*dot(w,G[k]);D iq=1/q;
    for(int k=0;k<15;k++){g[k]+=iq*r[k];D t=iq*iq*r[k];for(int l=0;l<=k;l++)H[k*N+l]+=t*r[l];}
    for(int i=0;i<6;i++)for(int j=0;j<=i;j++)W[i][j]+=0.5*iq*sg[c][i]*sg[c][j];}}
  f-=log(pr);
  if(g)for(int k=0;k<15;k++)for(int l=0;l<=k;l++)H[k*N+l]+=W[own[k]][own[l]]*dot(G[k],G[l]);
  auto cone=[&](const D*tc,int mask)->bool{
   D t=0;for(int k=0;k<N;k++)t+=tc[k]*x[k];V w={0,0,0};for(int i=0;i<6;i++)if(mask>>i&1)w=w+p[i];D q=t*t-dot(w,w);if(q<=0||t<=0)return false;f-=log(q);
   if(g){D r[N];for(int k=0;k<N;k++){r[k]=2*t*tc[k];if(k<15&&(mask>>own[k]&1))r[k]-=2*dot(w,G[k]);}D iq=1/q;
    for(int k=0;k<N;k++){g[k]-=iq*r[k];for(int l=0;l<=k;l++){D h=iq*iq*r[k]*r[l]-2*iq*tc[k]*tc[l];if(k<15&&(mask>>own[k]&1)&&(mask>>own[l]&1))h+=2*iq*dot(G[k],G[l]);H[k*N+l]+=h;}}}
   return true;};
  D tc[N]={};tc[15]=1;if(!cone(tc,63))return INFINITY;tc[15]=0;tc[0]=1;for(int j=1;j<6;j++)if(!cone(tc,1<<j))return INFINITY;
  tc[0]=0;tc[1]=tc[2]=1;for(int j=2;j<6;j++)if(!cone(tc,1<<j))return INFINITY;
  for(int j=2;j<5;j++){D r[N]={};r[15]=1;for(int k=0;k<3;k++){r[off[j]+k]=G[off[j]+k].z;r[off[j+1]+k]=-G[off[j+1]+k].z;}D q=0;for(int k=0;k<N;k++)q+=r[k]*x[k];if(q<=0)return INFINITY;f-=log(q);
   if(g){D iq=1/q;for(int k=0;k<N;k++){g[k]-=iq*r[k];for(int l=0;l<=k;l++)H[k*N+l]+=iq*iq*r[k]*r[l];}}}
  return f;};
 D g[N],H[N*N],d[N];bool pr=false;
 for(int it=0;it<90;it++){
  D f=eval(x,g,H,mu);for(int k=0;k<N;k++)d[k]=-g[k];if(!chol(H,d))break;D dec=0;for(int k=0;k<N;k++)dec-=g[k]*d[k];
  D st=1,xn[N];int ls=0;for(;ls<40;ls++){for(int k=0;k<N;k++)xn[k]=x[k]+st*d[k];D fn=eval(xn,0,0,mu);if(fn<=f-0.1*st*dec+1e-9)break;st*=0.6;}if(ls==40)break;
  for(int k=0;k<N;k++)x[k]=xn[k];
  if(dec<0.3){for(int i=0;i<6;i++){p[i]={0,0,0};for(int k=0;k<cnt[i];k++)p[i]=p[i]+x[off[i]+k]*G[off[i]+k];}
   D b=dualbound(nd,p,x,mu);if(b<S.ub)S.ub=b;if(S.ub<target){pr=true;break;}
   D obj=-M*x[15];for(int k=0;k<15;k++)obj+=x[k];
   if(obj>target&&mu*nu<tol)break;if(mu*nu<1e-9)break;if(dec<0.05||mu>1e-6)mu*=0.25;}}
 for(int k=0;k<N;k++)S.x[k]=x[k];
 for(int i=0;i<6;i++){S.p[i]={0,0,0};S.a[i]=0;for(int k=0;k<cnt[i];k++){S.p[i]=S.p[i]+x[off[i]+k]*G[off[i]+k];S.a[i]+=x[off[i]+k];}}
 return pr;}
bool isloc(const Node&n){for(int sw=0;sw<2;sw++){bool in=true;for(int i=1;i<6&&in;i++){int j=(sw&&(i==3||i==4))?7-i:i;for(int k=0;k<cnt[i];k++)if(dot(n.v[i][k],us[j])<crad){in=false;break;}}if(in)return true;}return false;}
// split code = c + 13*(m-2), m=2..6: new vertex is the normalised ((8-m)A+mB)/8 on edge AB.
// c=0 arc of particle 2, c=1+3*(i-2)+e for particle i=2..5 and edge e=0:(0,1) 1:(1,2) 2:(2,0)
void split(const Node&n,int code,Node&x,Node&y){int c=code%13;D m=(code/13+2)/8.;int i=c==0?1:2+(c-1)/3,A=c==0?0:(c-1)%3,B=c==0?1:(A+1)%3;x=n;y=n;
 V w=nrm((1-m)*n.v[i][A]+m*n.v[i][B]);x.v[i][A]=w;y.v[i][B]=w;if(c==0)x.v[1][2]=x.v[1][1],y.v[1][2]=w;}
int SPL=0;
long leaves=0,loc=0,inner=0;int maxdep=0;extern string out;int RULE=0;D THR=0;
#pragma omp threadprivate(leaves,loc,inner,maxdep,out)
string out;
void rec(const Node&n,int dep){maxdep=max(maxdep,dep);if(isloc(n)){loc++;out+='+';return;}
 Sol S;if(solve(n,S,TARGET,1e-3)){leaves++;out+='.';return;}
 D best=-1;int bc=0;D par=S.ub-TARGET;
 for(int c=0;c<13;c++){int i=c==0?1:2+(c-1)/3;if(S.a[i]-len(S.p[i])<1e-9)continue;int A=c==0?0:(c-1)%3,B=c==0?1:(A+1)%3;if(c){D l=0;for(int e=0;e<3;e++)l=max(l,1-dot(n.v[i][e],n.v[i][(e+1)%3]));if(1-dot(n.v[i][A],n.v[i][B])<0.2*l)continue;}
  int o=off[i];D xa=S.x[o+A],xb=S.x[o+B];int mm=(int)floor(8*xb/(xa+xb)+.5);mm=max(2,min(6,mm));
  for(int q=0;q<2;q++){int m=q?mm:4;if(q&&mm==4)continue;if(q==0&&SPL==1&&mm!=4)continue;if(q==1&&SPL==0)continue;int cd=c+13*(m-2);
  Node x[2];split(n,cd,x[0],x[1]);D pr=RULE==1?0:1;for(int s=0;s<2;s++){Sol T;D dl;if(isloc(x[s])||solve(x[s],T,TARGET,3e-3))dl=par*1.2;else dl=min(max(S.ub-T.ub,0.),par);if(RULE==1)pr-=exp(-4*dl/par);else pr*=dl/par+1e-3;}if(RULE==1)pr+=2;
  if(pr>best){best=pr;bc=cd;}}}
 if(best<THR){ // little visible progress: particle with the largest gap, its longest edge (this rule converges)
  D bg=-1;int bi=1;for(int i=1;i<6;i++){D q=S.a[i]-len(S.p[i]);if(q>bg){bg=q;bi=i;}}
  if(bi==1)bc=26;else{D m=2;for(int e=0;e<3;e++){D q=dot(n.v[bi][e],n.v[bi][(e+1)%3]);if(q<m){m=q;bc=27+3*(bi-2)+e;}}}}
 inner++;out+=char('0'+bc);Node x,y;split(n,bc,x,y);rec(x,dep+1);rec(y,dep+1);}
int main(int c,char**v){FILE*f=fopen(v[1],"r");for(int i=0;i<6;i++)if(fscanf(f,"%lf %lf %lf",&us[i].x,&us[i].y,&us[i].z)!=3)return 1;fclose(f);
 int stride=atoi(v[3]);RULE=0;SPL=atoi(v[4])%10;THR=0.002*(atoi(v[4])/10);crad=cos(atof(v[5]))+1e-12;double lim=c>6?atof(v[6]):1e9;
 for(int i=0;i<6;i++)for(int k=0;k<cnt[i];k++){own[off[i]+k]=i;vi[off[i]+k]=k;}
 for(int m=0;m<31;m++){sg[m][0]=1;for(int k=0;k<5;k++)sg[m][k+1]=(m>>k&1)?1:-1;}
 V E[3]={{1,0,0},{0,1,0},{0,0,1}};auto oc=[&](int s,int k){D t=(s>>k&1)?-1.:1.;return t*E[k];};
 // roots: index r = a + 2*(b' + 4*(d + 8*(e + 8*f))), b' in 0..3 gives octants with y>=0
 vector<string> res(4096);vector<array<long,5>> st(4096);double t0=omp_get_wtime();int nd=0;
 #pragma omp parallel for schedule(dynamic,1)
 for(int k=0;k<4096;k+=stride){int r=(k*1601)%4096;if(omp_get_wtime()-t0>lim)continue;int a=r&1,b=(r>>1)&3,d=(r>>3)&7,e=(r>>6)&7,g=(r>>9)&7;int bb=(b&1)|((b&2)<<1);
  Node n;for(int k2=0;k2<3;k2++)n.v[0][k2]=E[2];n.v[1][0]=E[0];n.v[1][1]=n.v[1][2]=(a?-1.:1.)*E[2];int q[4]={bb,d,e,g};for(int i=0;i<4;i++)for(int k2=0;k2<3;k2++)n.v[i+2][k2]=oc(q[i],k2);
  out.clear();leaves=loc=inner=nsol=0;maxdep=0;rec(n,0);
  #pragma omp critical
  {res[r]=out;st[r]={leaves,loc,inner,nsol,(long)maxdep};nd++;if(nd%200==0){printf("%d roots %.0f s\n",nd,omp_get_wtime()-t0);fflush(stdout);}}}
 long T[4]={};long md=0,big=0;for(auto&z:st){for(int j=0;j<4;j++)T[j]+=z[j];md=max(md,z[4]);big=max(big,z[2]);}
 FILE*o=fopen(v[2],"w");for(int r=0;r<4096;r++)fprintf(o,"%s\n",res[r].c_str());fclose(o);
 printf("rule %d roots %d leaves %ld loc %ld inner %ld solves %ld maxdepth %ld biggest %ld time %.1f DONE\n",RULE,nd,T[0],T[1],T[2],T[3],md,big,omp_get_wtime()-t0);}
