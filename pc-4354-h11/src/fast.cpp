// Fast sampler for fixed states written by vpq.cpp. Same state, same estimator, lattice size fixed at compile time.
// build: g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -DLX=8 -DLY=8 -DNE=28 -o fast fast.cpp -lopenblas (LAPACK dsyev only)
// usage: fast PARAMS nproc seconds seed therm OUT sweeps_per_bin
// With -DCHECK every comparison of the updated with a fresh Green function is printed to stderr (lines "U error"), and sampled configurations are dumped.
// There is no stabilisation of the matrix products. Deeper or stronger layers than those of F5 need it. Look at the update errors first.
// Output line: walker bin count sum(den) sum(num) sum(docc) sum(sign) 0 mean(num^2) max|num| seconds.   E = sum(num)/sum(den).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#include <unistd.h>
#include <sys/wait.h>
using namespace std;
extern "C" void dsyev_(const char*,const char*,const int*,double*,const int*,double*,double*,const int*,int*);
#ifndef LX
#define LX 8
#define LY 8
#define NE 28
#endif
const int N=LX*LY,Ne=NE,ND=(N+7)/8*8,EP=(Ne+7)/8*8; // padded leading dimensions
typedef double v8 __attribute__((vector_size(64)));typedef double v8u __attribute__((vector_size(64),aligned(8)));
struct alignas(64) MG{double a[ND*N];};struct alignas(64) MR{double a[ND*Ne];};struct alignas(64) ML{double a[EP*N];};struct alignas(64) MS{double a[EP*Ne];};
// C(8*R x nc) = A(8*R x K) * B(K x nc), leading dimensions 8R for A and C, lb for B
template<int R,int K>static inline __attribute__((always_inline)) void gemm(const double*__restrict A,const double*__restrict B,int lb,double*__restrict C,int nc){const int J=R>=8?3:(R>=4?6:8);int j=0;
 for(;j+J<=nc;j+=J){v8 c[J][R];for(int x=0;x<J;x++)for(int r=0;r<R;r++)c[x][r]=v8{};const v8*a=(const v8*)A;for(int k=0;k<K;k++,a+=R)for(int x=0;x<J;x++){double y=B[k+(j+x)*lb];v8 b=v8{}+y;for(int r=0;r<R;r++)c[x][r]+=a[r]*b;}for(int x=0;x<J;x++)for(int r=0;r<R;r++)((v8*)(C+(j+x)*8*R))[r]=c[x][r];}
 for(;j<nc;j++){v8 c[R];for(int r=0;r<R;r++)c[r]=v8{};const v8*a=(const v8*)A;for(int k=0;k<K;k++,a+=R){v8 b=v8{}+B[k+j*lb];for(int r=0;r<R;r++)c[r]+=a[r]*b;}for(int r=0;r<R;r++)((v8*)(C+j*8*R))[r]=c[r];}}
// in-place inverse, Gauss-Jordan with column pivoting, returns sign of det
static int inv(double*__restrict S){const int R=EP/8;int sw[Ne],z=1;for(int p=0;p<Ne;p++){int q=p;double m=fabs(S[p+p*EP]);for(int j=p+1;j<Ne;j++){double x=fabs(S[p+j*EP]);if(x>m){m=x;q=j;}}sw[p]=q;v8*cp=(v8*)(S+p*EP);if(q!=p){z=-z;v8*cq=(v8*)(S+q*EP);for(int r=0;r<R;r++){v8 t=cp[r];cp[r]=cq[r];cq[r]=t;}}
  double pv=S[p+p*EP];if(pv<0)z=-z;double d=1/pv;v8 t[R],dd=v8{}+d;for(int r=0;r<R;r++)t[r]=cp[r]*dd;((double*)t)[p]=1+d;for(int j=0;j<Ne;j++){v8*cj=(v8*)(S+j*EP);if(j==p)continue;v8 f=v8{}+S[p+j*EP];for(int r=0;r<R;r++)cj[r]-=f*t[r];}for(int r=0;r<R;r++)cp[r]=t[r];S[p+p*EP]=d;}
 alignas(64) double o[EP*Ne];int pr[Ne];for(int i=0;i<Ne;i++)pr[i]=i;for(int p=Ne-1;p>=0;p--)swap(pr[p],pr[sw[p]]);for(int j=0;j<Ne;j++)for(int i=0;i<Ne;i++)o[i+j*EP]=S[pr[i]+j*EP];memcpy(S,o,sizeof o);return z;}
int n,T;double U;vector<pair<int,int>>bd;typedef vector<double>M;
struct Layer{M W[2],Wi[2];double a[N],eg[N];};vector<Layer>Ly_;M P[2],Wmid[2];
void eigh(M&v,M&e){e.resize(N);M w(1<<14);int lw=1<<14,info,nn=N;dsyev_("V","U",&nn,v.data(),&nn,e.data(),w.data(),&lw,&info);}
bool load(const char*f){FILE*h=fopen(f,"r");if(!h)return false;int lx,ly,ne;if(fscanf(h,"%d %d %d %lf %d",&lx,&ly,&ne,&U,&n)!=5||lx!=LX||ly!=LY||ne!=NE){puts("size mismatch");return false;}T=2*n;
 for(int y=0;y<LY;y++)for(int x=0;x<LX;x++){int i=x+LX*y;if(x+1<LX)bd.push_back({i,i+1});if(y+1<LY)bd.push_back({i,i+LX});}int B=bd.size();Ly_.resize(n);
 for(int k=0;k<=n;k++){M p(B+3*N);for(auto&x:p)if(fscanf(h,"%lf",&x)!=1)return false;for(int f=0;f<2;f++){M K(N*N,0.),e;for(int q=0;q<B;q++){int i=bd[q].first,j=bd[q].second;K[i+j*N]=K[j+i*N]=-p[q];}for(int i=0;i<N;i++)K[i+i*N]=p[B+i]+(f?-1:1)*p[B+N+i];eigh(K,e);
   if(!k){P[f].assign(K.begin(),K.begin()+N*Ne);continue;}Layer&L=Ly_[k-1];auto ex=[&](double s){M r(ND*N,0.);for(int a=0;a<N;a++){double y=exp(s*e[a]);for(int j=0;j<N;j++)for(int i=0;i<N;i++)r[i+j*ND]+=K[i+a*N]*y*K[j+a*N];}return r;};L.W[f]=ex(-1);L.Wi[f]=ex(1);if(k==n)Wmid[f]=ex(-2);
   for(int i=0;i<N;i++){double g=p[B+2*N+i];L.a[i]=acosh(exp(g/2));L.eg[i]=exp(-g/2);}}}fclose(h);return true;}
struct alignas(64) Sim{vector<MR>R[2];vector<ML>L[2];MG F[2],Fs[2],Cc[2],Rr[2],Gm[2],KC[2],tm,W1[2],Wi1[2];MR VR;ML X;MS S;vector<double>ev[2];vector<vector<double>>al;vector<signed char>s;int sg;mt19937_64 g;vector<MG>hp[2];
 int lay(int l){return l<n?l:2*n-1-l;}double u(){return (g()>>11)*0x1.0p-53;}
 double v(int f,int l,int i){return ev[f][(l*N+i)*2+(s[l*N+i]>0)];}
 void init(uint64_t seed){g.seed(seed);s.resize(T*N);for(auto&q:s)q=(g()>>40)&1?1:-1;for(int f=0;f<2;f++){R[f].resize(T);L[f].resize(T);ev[f].resize(2*T*N);hp[f].resize(T);for(int l=0;l<T;l++){Layer&y=Ly_[lay(l)];for(int i=0;i<N;i++)for(int q=0;q<2;q++)ev[f][(l*N+i)*2+q]=y.eg[i]*exp((f?-1:1)*(q?1:-1)*y.a[i]);
    const M&w=l==n-1?Wmid[f]:Ly_[l<n?l:2*n-2-min(l,2*n-2)].W[f];memcpy(hp[f][l].a,w.data(),sizeof(MG));}memcpy(W1[f].a,Ly_[n-1].W[f].data(),sizeof(MG));memcpy(Wi1[f].a,Ly_[n-1].Wi[f].data(),sizeof(MG));
   memset(R[f][0].a,0,sizeof(MR));memset(L[f][T-1].a,0,sizeof(ML));for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)R[f][0].a[i+j*ND]=L[f][T-1].a[j+i*EP]=P[f][i+j*N];for(int l=T-1;l>0;l--)down(f,l);}}
 void down(int f,int l){double*A=L[f][l].a;for(int i=0;i<N;i++){double y=v(f,l,i);for(int j=0;j<EP;j++)X.a[j+i*EP]=A[j+i*EP]*y;}gemm<EP/8,N>(X.a,hp[f][l-1].a,ND,L[f][l-1].a,N);}
 void vr(int f,int l){alignas(64) double y[ND]={0};for(int i=0;i<N;i++)y[i]=v(f,l,i);double*A=R[f][l].a;for(int j=0;j<Ne;j++)for(int i=0;i<ND;i++)VR.a[i+j*ND]=A[i+j*ND]*y[i];}
 void up(int f,int l){vr(f,l);gemm<ND/8,N>(hp[f][l].a,VR.a,ND,R[f][l+1].a,Ne);}
 void green(int l){int z=1;for(int f=0;f<2;f++){vr(f,l);gemm<EP/8,N>(L[f][l].a,VR.a,ND,S.a,Ne);z*=inv(S.a);gemm<EP/8,Ne>(S.a,L[f][l].a,EP,X.a,N);gemm<ND/8,Ne>(VR.a,X.a,EP,F[f].a,N);}sg=z;}
 void flip(int f,int i,double x){alignas(64) double c[ND],r[N];double*G=F[f].a;for(int j=0;j<ND;j++)c[j]=-G[j+i*ND];for(int j=0;j<N;j++)r[j]=x*G[i+j*ND];c[i]+=1;for(int j=0;j<N;j++){double y=r[j];double*q=G+j*ND;for(int m=0;m<ND;m++)q[m]+=c[m]*y;}}
 void deltas(int l,int i,double*D){double a=ev[0][(l*N+i)*2],b=ev[0][(l*N+i)*2+1];double x=s[l*N+i]>0?a/b:b/a;D[0]=x-1;D[1]=1/x-1;}
 // delayed rank-one updates: F = F0 + sum_k c_k r_k^T, flushed after KD accepted flips
 static const int KD=8;alignas(64) double uc[2][KD*ND],ur[2][KD*ND];int nu=0;
 void flush(){if(!nu)return;for(int f=0;f<2;f++){alignas(64) double B[KD*N];for(int j=0;j<N;j++)for(int k=0;k<KD;k++)B[k+j*KD]=k<nu?ur[f][j+k*ND]:0;const int R=ND/8,J=R>=8?2:4;double*G=F[f].a;const v8*A=(const v8*)uc[f];int kk=nu;for(int j=0;j<N;j+=J){v8 c[J][R];int jj=min(J,N-j);for(int x=0;x<jj;x++)for(int r=0;r<R;r++)c[x][r]=((v8*)(G+(j+x)*ND))[r];for(int k=0;k<kk;k++)for(int x=0;x<jj;x++){v8 b=v8{}+B[k+(j+x)*KD];for(int r=0;r<R;r++)c[x][r]+=A[k*R+r]*b;}for(int x=0;x<jj;x++)for(int r=0;r<R;r++)((v8*)(G+(j+x)*ND))[r]=c[x][r];}}nu=0;}
 void update(int l){for(int i=0;i<N;i++){double D[2],r[2];deltas(l,i,D);for(int f=0;f<2;f++){double x=F[f].a[i+i*ND];for(int k=0;k<nu;k++)x+=uc[f][i+k*ND]*ur[f][i+k*ND];r[f]=1+D[f]*x;}double p=r[0]*r[1],y=fabs(p);if(u()*(1+y)<y){if(p<0)sg=-sg;s[l*N+i]=-s[l*N+i];
    for(int f=0;f<2;f++){double*__restrict c=uc[f]+nu*ND,*__restrict w=ur[f]+nu*ND;const double*G=F[f].a,x=D[f]/r[f];for(int j=0;j<ND;j++)c[j]=-G[j+i*ND];for(int j=0;j<N;j++)w[j]=G[i+j*ND];for(int k=0;k<nu;k++){double a=ur[f][i+k*ND],b=uc[f][i+k*ND];const double*uk=uc[f]+k*ND,*rk=ur[f]+k*ND;for(int j=0;j<ND;j++){c[j]-=a*uk[j];w[j]+=b*rk[j];}}for(int j=0;j<N;j++)w[j]*=x;c[i]+=1;}
    if(++nu==KD)flush();}}flush();}
 void sweepup(int a,int b){for(int l=a;l<b;l++){green(l);update(l);if(l<T-1)for(int f=0;f<2;f++)up(f,l);}}
 void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){green(l);update(l);if(l>0)for(int f=0;f<2;f++)down(f,l);}}
 // neighbour averaged estimator at the middle: one random flip (or none) in slice n-1, then the sum over all single flips
#ifdef CHECK
 FILE*dump=0; // when set, the next measurement writes: sign, local energy (total) from the updated matrices, all fields slice by slice
#endif
 void measure(double&num,double&den,double&dnum){int l=n-1,ss=sg,j0=int(u()*(N+1)),q0=0;Fs[0]=F[0];Fs[1]=F[1];if(j0<N){double D[2];deltas(l,j0,D);double r0=1+D[0]*F[0].a[j0+j0*ND],r1=1+D[1]*F[1].a[j0+j0*ND];if(r0*r1<0)sg=-sg;q0=s[l*N+j0];flip(0,j0,D[0]/r0);flip(1,j0,D[1]/r1);s[l*N+j0]=-q0;}
  for(int f=0;f<2;f++){for(int i=0;i<ND*N;i++)tm.a[i]=-F[f].a[i];for(int i=0;i<N;i++)tm.a[i+i*ND]+=1;gemm<ND/8,N>(W1[f].a,tm.a,ND,Cc[f].a,N);gemm<ND/8,N>(F[f].a,Wi1[f].a,ND,Rr[f].a,N);gemm<ND/8,N>(W1[f].a,Rr[f].a,ND,Gm[f].a,N);
   memset(KC[f].a,0,sizeof(MG));for(int m=0;m<N;m++){double*k=KC[f].a+m*ND;const double*c=Cc[f].a+m*ND;for(auto&b:bd){k[b.first]-=c[b.second];k[b.second]-=c[b.first];}}}
  double e0=0,d0=0;alignas(64) double gd[2][ND]={{0}};for(auto&b:bd)for(int f=0;f<2;f++)e0-=Gm[f].a[b.first+b.second*ND]+Gm[f].a[b.second+b.first*ND];for(int i=0;i<N;i++){gd[0][i]=Gm[0].a[i+i*ND];gd[1][i]=Gm[1].a[i+i*ND];d0+=gd[0][i]*gd[1][i];}
#ifdef CHECK
  if(dump){string q;for(int i=0;i<T*N;i++)q+=s[i]>0?'1':'0';fprintf(dump,"%d %.17g %s\n",sg,e0+U*d0,q.c_str());dump=0;}
#endif
  num=sg*(e0+U*d0);den=sg;dnum=sg*d0;double ab=1;static MG Rt[2];for(int f=0;f<2;f++)for(int j=0;j<N;j++)for(int i=0;i<N;i++)Rt[f].a[j+i*ND]=Rr[f].a[i+j*ND];
  for(int i=0;i<N;i++){double D[2];deltas(l,i,D);double r0=1+D[0]*F[0].a[i+i*ND],r1=1+D[1]*F[1].a[i+i*ND],p=r0*r1,x0=D[0]*r1,x1=D[1]*r0,x01=D[0]*D[1],k0=0,k1=0,du=0,dd=0,dud=0;const double*c0=Cc[0].a+i*ND,*c1=Cc[1].a+i*ND,*q0_=KC[0].a+i*ND,*q1=KC[1].a+i*ND,*t0=Rt[0].a+i*ND,*t1=Rt[1].a+i*ND;
   for(int m=0;m<N;m++){k0+=t0[m]*q0_[m];k1+=t1[m]*q1[m];double y0=t0[m]*c0[m],y1=t1[m]*c1[m];du+=y0*gd[1][m];dd+=y1*gd[0][m];dud+=y0*y1;}
   double d=p*d0+x0*du+x1*dd+x01*dud;num+=sg*(p*e0+x0*k0+x1*k1+U*d);den+=sg*p;dnum+=sg*d;ab+=fabs(p);}
  num/=ab;den/=ab;dnum/=ab;if(j0<N)s[l*N+j0]=q0;F[0]=Fs[0];F[1]=Fs[1];sg=ss;}
};
double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){if(c<8||!load(v[1]))return 1;int np=atoi(v[2]);double sec=atof(v[3]);long seed=atol(v[4]);int th=atoi(v[5]),pb=atoi(v[7]);FILE*h=fopen(v[6],"a");setvbuf(h,0,_IOLBF,1<<16);
 for(int w=0;w<np;w++)if(!fork()){Sim*p=new Sim;Sim&s=*p;s.init(seed*1000003ULL+w);double t0=now(),err=0;for(int i=0;i<th;i++){s.sweepup(0,T);s.sweepdn(0,T);}
  for(long b=0;;b++){double a[5]={0,0,0,0,0},ma=0;int cnt=0;for(int i=0;i<pb;i++)for(int d=0;d<2;d++){if(d)s.sweepdn(n-1,T);else s.sweepup(0,n);double x,y,z;
#ifdef CHECK
     if(!i&&!d&&b%200==0)s.dump=stderr;
#endif
     s.measure(x,y,z);a[0]+=x;a[1]+=y;a[2]+=z;a[3]+=s.sg;a[4]+=x*x;ma=max(ma,fabs(x));cnt++;
     if(!i&&!d){
#ifdef CHECK
      double keep=err;err=0;
#endif
      MG o=s.F[0];int q=s.sg;s.green(n-1);if(q!=s.sg)err=1e9;for(int k=0;k<ND*N;k++)err=max(err,fabs(o.a[k]-s.F[0].a[k])/(1+fabs(o.a[k])));
#ifdef CHECK
      fprintf(stderr,"U %.3e\n",err);err=max(err,keep);
#endif
     }
     if(d)s.sweepdn(0,n-1);else s.sweepup(n,T);}
   double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g 0 %.6g %.6g %.1f\n",w,b,cnt,a[1],a[0],a[2],a[3],a[4]/cnt,ma,el);if(el+el/(b+1)>sec)break;}
  if(err>1e-4){fprintf(stderr,"walker %d update error %.1e\n",w,err);}fflush(h);_exit(0);}
 while(wait(0)>0);return 0;}
