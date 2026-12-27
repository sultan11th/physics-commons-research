// Variational projector determinant Monte Carlo for the open Lx x Ly Hubbard model (t=1).
// State: |psi> = W_{n-1} V_{n-1} ... W_0 V_0 |P>,  V_l = exp(-sum_i g_{l,i} n_iu n_id),  W_l = exp(-K_l) (one-body),
//        |P> = lowest Ne orbitals per spin of a one-body matrix H_M.  Any parameters give a variational state.
// modes:  init  FILE n theta gu mstag sym         write a start file
//         opt   IN OUT nproc iters sweeps lr mu seed sym mask   lr2  (E - mu*log<sign>, momentum steps lr*g/(q+lr2), q = noise variance of g per sample)
//         run   IN nproc seconds seed therm OUT   (production, one line of sums per bin)
//         gchk  IN                                 (finite difference check of the gradient by exact enumeration, tiny lattices)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#include <string>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>
#include <pthread.h>
using namespace std; typedef vector<double> M;
extern "C"{void dgemm_(const char*,const char*,const int*,const int*,const int*,const double*,const double*,const int*,const double*,const int*,const double*,double*,const int*);
void dsyev_(const char*,const char*,const int*,double*,const int*,double*,double*,const int*,int*);
void dgetrf_(const int*,const int*,double*,const int*,int*,int*);
void dgetrs_(const char*,const int*,const int*,const double*,const int*,const int*,double*,const int*,int*);}
int Lx=8,Ly=8,N=64,Ne=28,NBd=0; double U=8; vector<pair<int,int>> bd;
static inline void mm(char ta,char tb,int m,int n,int k,const double*A,int la,const double*B,int lb,double*C,double be=0,double al=1){dgemm_(&ta,&tb,&m,&n,&k,&al,A,&la,B,&lb,&be,C,&m);}
void eigh(M&v,M&e,int n){e.resize(n);M w(1<<14);int lw=1<<14,info;dsyev_("V","U",&n,v.data(),&n,e.data(),w.data(),&lw,&info);}
void lattice(){N=Lx*Ly;bd.clear();for(int y=0;y<Ly;y++)for(int x=0;x<Lx;x++){int i=x+Lx*y;if(x+1<Lx)bd.push_back({i,i+1});if(y+1<Ly)bd.push_back({i,i+Lx});}NBd=bd.size();}
// parameters: block 0 = trial (bonds, rho, m, unused g), blocks 1..n = layers (bonds, rho, m, g). Block length NBd+3N.
struct Par{int n;M p;int bl()const{return NBd+3*N;}double*b(int k){return p.data()+k*bl();}const double*b(int k)const{return p.data()+k*bl();}};
bool rd(const char*f,Par&P){FILE*h=fopen(f,"r");if(!h)return false;int r=fscanf(h,"%d %d %d %lf %d",&Lx,&Ly,&Ne,&U,&P.n);lattice();P.p.resize((P.n+1)*(size_t)P.bl());for(auto&x:P.p)r=fscanf(h,"%lf",&x);fclose(h);return r==1;}
void wr(const char*f,const Par&P){FILE*h=fopen(f,"w");fprintf(h,"%d %d %d %.10g %d\n",Lx,Ly,Ne,U,P.n);for(size_t i=0;i<P.p.size();i++)fprintf(h,"%.9g%c",P.p[i],(i+1)%P.bl()?' ':'\n');fclose(h);}
M onebody(const double*b,int f){M K(N*N,0.);for(int q=0;q<NBd;q++){int i=bd[q].first,j=bd[q].second;K[i+j*N]=K[j+i*N]=-b[q];}for(int i=0;i<N;i++)K[i+i*N]=b[NBd+i]+(f?-1:1)*b[NBd+N+i];return K;}
struct Ops{int n;M P[2],EV[2],EE[2];vector<M>W[2],KV[2],KE[2],Wm;M a,ap,eg;
 void build(const Par&p){n=p.n;a.resize(n*N);ap=eg=a;for(int f=0;f<2;f++){EV[f]=onebody(p.b(0),f);eigh(EV[f],EE[f],N);P[f].assign(EV[f].begin(),EV[f].begin()+N*Ne);W[f].resize(n);KV[f].resize(n);KE[f].resize(n);
   for(int l=0;l<n;l++){M v=onebody(p.b(l+1),f),e;eigh(v,e,N);M t=v;for(int j=0;j<N;j++)for(int i=0;i<N;i++)t[i+j*N]*=exp(-e[j]);W[f][l].resize(N*N);mm('N','T',N,N,N,t.data(),N,v.data(),N,W[f][l].data());KV[f][l]=v;KE[f][l]=e;}}
  Wm.resize(2);for(int f=0;f<2;f++){Wm[f].resize(N*N);mm('N','N',N,N,N,W[f][n-1].data(),N,W[f][n-1].data(),N,Wm[f].data());}
  for(int l=0;l<n;l++)for(int i=0;i<N;i++){double g=p.b(l+1)[NBd+2*N+i],x=exp(g/2);a[l*N+i]=acosh(x);ap[l*N+i]=0.5*x/sqrt(x*x-1);eg[l*N+i]=1/x;}}};
struct Acc{ // sums for the gradient; layout per kind: trial Q (Ne*N*2), layers W (n*2*N*N), g (n*N)
 static size_t len(int n){return (size_t)2*Ne*N+(size_t)n*2*N*N+(size_t)n*N;}};
struct Sim{const Ops*o;int n,T;mt19937_64 g;uniform_real_distribution<double>u{0,1};vector<signed char>s;vector<M>R[2],L[2];M F[2],VR[2],S,X,Wk;int sg;long acc=0,tot=0;
 int lay(int l){return l<n?l:2*n-1-l;}
 const double*hop(int f,int l){return l==n-1?o->Wm[f].data():o->W[f][l<n?l:2*n-2-l].data();}
 double v(int f,int l,int i){int k=lay(l);double q=exp((f?-1:1)*o->a[k*N+i]*s[l*N+i]);return q*o->eg[k*N+i];}
 void init(const Ops*op,uint64_t seed){o=op;n=o->n;T=2*n;g.seed(seed);s.resize(T*N);for(auto&q:s)q=u(g)<.5?1:-1;for(int f=0;f<2;f++){R[f].assign(T+1,o->P[f]);L[f].assign(T+1,o->P[f]);F[f].resize(N*N);VR[f].resize(N*Ne);}S.resize(Ne*Ne);X.resize(Ne*N);Wk.resize(N*N);rebuild();}
 void rebuild(){for(int f=0;f<2;f++){R[f][0]=o->P[f];L[f][T-1]=o->P[f];for(int l=T-1;l>0;l--)down(f,l);}
  M r(N*Ne);sg=1;for(int f=0;f<2;f++){for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)r[i+j*N]=R[f][0][i+j*N]*v(f,0,i);sg*=gf(r.data(),L[f][0].data(),F[f].data(),nullptr);}}
 // G = R (L^T R)^-1 L^T, returns sign of det
 int gf(const double*r,const double*l,double*G,double*Q){mm('T','N',Ne,Ne,N,l,N,r,N,S.data());int p[256],info;dgetrf_(&Ne,&Ne,S.data(),&Ne,p,&info);int z=1;for(int i=0;i<Ne;i++){if(p[i]!=i+1)z=-z;if(S[i+i*Ne]<0)z=-z;}
  for(int i=0;i<N;i++)for(int j=0;j<Ne;j++)X[j+i*Ne]=l[i+j*N];dgetrs_("N",&Ne,&N,S.data(),&Ne,p,X.data(),&Ne,&info);if(Q)memcpy(Q,X.data(),8*Ne*N);if(G)mm('N','N',N,N,Ne,r,N,X.data(),Ne,G);return z;}
 void down(int f,int l){M&A=L[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);mm('N','N',N,Ne,N,hop(f,l-1),N,VR[f].data(),N,L[f][l-1].data());}
 void up(int f,int l){M&A=R[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);mm('N','N',N,Ne,N,hop(f,l),N,VR[f].data(),N,R[f][l+1].data());}
 void green(int l){int z=1;for(int f=0;f<2;f++){M&A=R[f][l];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,l,i);z*=gf(VR[f].data(),L[f][l].data(),F[f].data(),nullptr);}sg=z;}
 void flip(int f,int i,double D,double r){double col[256],row[256],x=D/r;double*G=F[f].data();for(int j=0;j<N;j++){col[j]=-G[j+i*N];row[j]=x*G[i+j*N];}col[i]+=1;for(int j=0;j<N;j++){double y=row[j];double*c=G+j*N;for(int m=0;m<N;m++)c[m]+=col[m]*y;}}
 void update(int l){int k=lay(l);for(int i=0;i<N;i++){int q=s[l*N+i];double A=2*o->a[k*N+i]*q,D[2]={exp(-A)-1,exp(A)-1},r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][i+i*N];double p=r[0]*r[1];tot++;if(u(g)*(1+fabs(p))<fabs(p)){acc++;if(p<0)sg=-sg;s[l*N+i]=-q;for(int f=0;f<2;f++)flip(f,i,D[f],r[f]);}}}
 void sweepup(int a,int b){for(int l=a;l<b;l++){green(l);update(l);if(l<T-1)for(int f=0;f<2;f++)up(f,l);}}
 void sweepdn(int a,int b){for(int l=b-1;l>=a;l--){green(l);update(l);if(l>0)for(int f=0;f<2;f++)down(f,l);}}
 double loc(const double*Gu,const double*Gd){double e=0,d=0;for(auto&b:bd){int i=b.first,j=b.second;e-=Gu[i+j*N]+Gu[j+i*N]+Gd[i+j*N]+Gd[j+i*N];}for(int i=0;i<N;i++)d+=Gu[i+i*N]*Gd[i+i*N];return e+U*d;}
 void mid(int f,double*Rm,double*Lm){const double*w=o->W[f][n-1].data();M&A=R[f][n-1];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=A[i+j*N]*v(f,n-1,i);mm('N','N',N,Ne,N,w,N,VR[f].data(),N,Rm);
  M&B=L[f][n];for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=B[i+j*N]*v(f,n,i);mm('N','N',N,Ne,N,w,N,VR[f].data(),N,Lm);}
 double esimple(){static M Rm(N*Ne),Lm(N*Ne);M G[2];int z=1;for(int f=0;f<2;f++){G[f].resize(N*N);mid(f,Rm.data(),Lm.data());z*=gf(Rm.data(),Lm.data(),G[f].data(),nullptr);}sg=z;return loc(G[0].data(),G[1].data());}
 // gradient sample: needs R[.][0..n-1], L[.][n..T-1] current.  a1: sg*(QX-Eref*Q1), a2: sg*Q1, a3: Q1
 double grad(double Eref,double cut,double*a1,double*a2,double*a3,double&sgn){static M Rm[2],Lm[2],G[2],Q[2],Qb[2],A,t1,t2,q1,q2,C,z;for(int f=0;f<2;f++){Rm[f].resize(N*Ne);Lm[f].resize(N*Ne);G[f].resize(N*N);Q[f].resize(Ne*N);Qb[f].resize(Ne*N);}A.resize(N*N);t1.resize(Ne*N);t2.resize(Ne*N);q1.resize(Ne*N);q2.resize(Ne*N);C.resize(N*N);z.resize(N*N);
  int zz=1;for(int f=0;f<2;f++){mid(f,Rm[f].data(),Lm[f].data());zz*=gf(Rm[f].data(),Lm[f].data(),G[f].data(),Q[f].data());gf(Lm[f].data(),Rm[f].data(),nullptr,Qb[f].data());}sg=zz;sgn=zz;
  double e=loc(G[0].data(),G[1].data()),cl=min(1.,cut/(fabs(e-Eref)+1e-300));
  for(int f=0;f<2;f++)for(int side=0;side<2;side++){q1=side?Qb[f]:Q[f];// A(1-G)
    for(int j=0;j<N;j++)for(int i=0;i<N;i++)C[i+j*N]=(i==j)-(side?G[f][j+i*N]:G[f][i+j*N]);
    fill(A.begin(),A.end(),0.);for(auto&b:bd){int i=b.first,j=b.second;for(int m=0;m<N;m++){A[i+m*N]-=C[j+m*N];A[j+m*N]-=C[i+m*N];}}for(int m=0;m<N;m++)for(int i=0;i<N;i++)A[i+m*N]+=U*G[1-f][i+i*N]*C[i+m*N];
    mm('N','N',Ne,N,N,q1.data(),Ne,A.data(),N,q2.data());for(int i=0;i<Ne*N;i++)q2[i]+=(e-Eref)*q1[i];
    for(int k=n-1;k>=0;k--){int l=side?T-1-k:k;const double*B=side?L[f][l].data():R[f][l].data();for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)VR[f][i+j*N]=B[i+j*N]*v(f,l,i);
      size_t w0=2*Ne*N+(size_t)(k*2+f)*N*N,g0=2*Ne*N+(size_t)o->n*2*N*N+k*N;const double*w=o->W[f][k].data();
      mm('N','N',N,N,Ne,VR[f].data(),N,q1.data(),Ne,z.data());for(int i=0;i<N*N;i++){a2[w0+i]+=zz*z[i];a3[w0+i]+=z[i];}
      mm('N','N',N,N,Ne,VR[f].data(),N,q2.data(),Ne,a1+w0,1.,zz*cl);
      mm('N','N',Ne,N,N,q1.data(),Ne,w,N,t1.data());mm('N','N',Ne,N,N,q2.data(),Ne,w,N,t2.data());
      for(int i=0;i<N;i++){double x1=0,x2=0;for(int j=0;j<Ne;j++){x1+=VR[f][i+j*N]*t1[j+i*Ne];x2+=VR[f][i+j*N]*t2[j+i*Ne];}double d=-0.5+(f?-1:1)*s[l*N+i]*o->ap[k*N+i];a1[g0+i]+=zz*cl*d*x2;a2[g0+i]+=zz*d*x1;a3[g0+i]+=d*x1;}
      for(int i=0;i<N;i++){double y=v(f,l,i);for(int j=0;j<Ne;j++){q1[j+i*Ne]=t1[j+i*Ne]*y;q2[j+i*Ne]=t2[j+i*Ne]*y;}}}
    size_t p0=(size_t)f*Ne*N;for(int i=0;i<Ne*N;i++){a1[p0+i]+=zz*cl*q2[i];a2[p0+i]+=zz*q1[i];a3[p0+i]+=q1[i];}}
  return e;}
 // improved estimator: sample from Q(s)=|w(s)|+sum_i|w(s^i)|, flips in slice n-1. F must hold G after V_{n-1}. returns sums/Q. dnum: total spin S^2 = Ne - tr(G_d G_u) (valid for Sz=0)
 void improved(double&num,double&den,double&dnum,double&ab){static M G[2],C[2],Rr[2],KC[2],Gm[2],t;static M Wi[2];static const Ops*last=nullptr;int l=n-1,k=n-1;
  if(last!=o){last=o;for(int f=0;f<2;f++){Wi[f].resize(N*N);M q=o->KV[f][k];for(int j=0;j<N;j++)for(int i=0;i<N;i++)q[i+j*N]*=exp(o->KE[f][k][j]);mm('N','T',N,N,N,q.data(),N,o->KV[f][k].data(),N,Wi[f].data());C[f].resize(N*N);Rr[f].resize(N*N);KC[f].resize(N*N);Gm[f].resize(N*N);}t.resize(N*N);}
  M sv[2]={F[0],F[1]};int ss=sg,j0=int(u(g)*(N+1));int q0=0;if(j0<N){q0=s[l*N+j0];double A=2*o->a[k*N+j0]*q0,D[2]={exp(-A)-1,exp(A)-1};double r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][j0+j0*N];if(r[0]*r[1]<0)sg=-sg;for(int f=0;f<2;f++)flip(f,j0,D[f],r[f]);s[l*N+j0]=-q0;}
  for(int f=0;f<2;f++){for(int j=0;j<N;j++)for(int i=0;i<N;i++)t[i+j*N]=(i==j)-F[f][i+j*N];mm('N','N',N,N,N,o->W[f][k].data(),N,t.data(),N,C[f].data());mm('N','N',N,N,N,F[f].data(),N,Wi[f].data(),N,Rr[f].data());mm('N','N',N,N,N,o->W[f][k].data(),N,Rr[f].data(),N,Gm[f].data());
   fill(KC[f].begin(),KC[f].end(),0.);for(auto&b:bd){int i=b.first,j=b.second;for(int m=0;m<N;m++){KC[f][i+m*N]-=C[f][j+m*N];KC[f][j+m*N]-=C[f][i+m*N];}}}
  double e0=0,d0=0,gd[2][256];for(auto&b:bd){int i=b.first,j=b.second;for(int f=0;f<2;f++)e0-=Gm[f][i+j*N]+Gm[f][j+i*N];}for(int i=0;i<N;i++){gd[0][i]=Gm[0][i+i*N];gd[1][i]=Gm[1][i+i*N];d0+=gd[0][i]*gd[1][i];}
  double tr=0;for(int j=0;j<N;j++)for(int i=0;i<N;i++)tr+=Gm[0][i+j*N]*Gm[1][j+i*N];
  num=sg*(e0+U*d0);den=sg;dnum=sg*(Ne-tr);ab=1;static M GC[2];for(int f=0;f<2;f++){GC[f].resize(N*N);mm('N','N',N,N,N,Gm[1-f].data(),N,C[f].data(),N,GC[f].data());}
  for(int i=0;i<N;i++){double A=2*o->a[k*N+i]*s[l*N+i],D[2]={exp(-A)-1,exp(A)-1},r[2];for(int f=0;f<2;f++)r[f]=1+D[f]*F[f][i+i*N];double p=r[0]*r[1];
   // w' * quantity, written so that small r does no harm: p*x_f = D_f r_{1-f}
   double x0=D[0]*r[1],x1=D[1]*r[0],x01=D[0]*D[1],k0=0,k1=0,du=0,dd=0,dud=0,h0=0,h1=0,z0=0,z1=0;const double*g0=&GC[0][i*N],*g1=&GC[1][i*N];const double*c0=&C[0][i*N],*c1=&C[1][i*N],*kc0=&KC[0][i*N],*kc1=&KC[1][i*N];
   for(int m=0;m<N;m++){double r0=Rr[0][i+m*N],r1=Rr[1][i+m*N];h0+=r0*g0[m];h1+=r1*g1[m];z0+=r0*c1[m];z1+=r1*c0[m];k0+=r0*kc0[m];k1+=r1*kc1[m];double y0=r0*c0[m],y1=r1*c1[m];du+=y0*gd[1][m];dd+=y1*gd[0][m];dud+=y0*y1;}
   double dd1=p*d0+x0*du+x1*dd+x01*dud,ee=p*e0+x0*k0+x1*k1+U*dd1;num+=sg*ee;den+=sg*p;dnum+=sg*(p*(Ne-tr)-x0*h0-x1*h1-x01*z0*z1);ab+=fabs(p);}
  num/=ab;den/=ab;dnum/=ab;if(j0<N)s[l*N+j0]=q0;F[0]=sv[0];F[1]=sv[1];sg=ss;}
 // projected overlaps at the middle: spin rotation exp(-i b Sy) for nb Gauss-Legendre nodes in cos b, times spatial {1, transpose}. nr[k], hr[k]: w_k/|w| and e_k w_k/|w|
 void proj(int nb,const double*cb,int nt,double*nr,double*hr){static M Rm[2],Lm[2],B,G,X2,Rb,Lb;static vector<int>p;int D=2*Ne,Z=2*N;B.resize(D*D);X2.resize(D*Z);Rb.assign(Z*D,0.);Lb.assign(Z*D,0.);G.resize(Z*Z);p.resize(D);double l0=0;int z0=1;
  for(int f=0;f<2;f++){Rm[f].resize(N*Ne);Lm[f].resize(N*Ne);mid(f,Rm[f].data(),Lm[f].data());mm('T','N',Ne,Ne,N,Lm[f].data(),N,Rm[f].data(),N,S.data());int info;dgetrf_(&Ne,&Ne,S.data(),&Ne,p.data(),&info);for(int i=0;i<Ne;i++){double x=S[i+i*Ne];l0+=log(fabs(x));if(x<0)z0=-z0;if(p[i]!=i+1)z0=-z0;}for(int j=0;j<Ne;j++)for(int i=0;i<N;i++)Lb[f*N+i+(f*Ne+j)*Z]=Lm[f][i+j*N];}
  (void)z0;for(int t=0;t<nt;t++)for(int k=0;k<nb;k++){double co=sqrt(.5*(1+cb[k])),si=sqrt(.5*(1-cb[k]));for(int f=0;f<2;f++)for(int j=0;j<Ne;j++)for(int i=0;i<N;i++){int q=t?(i%Lx)*Lx+i/Lx:i;double r=Rm[f][q+j*N];Rb[f*N+i+(f*Ne+j)*Z]=co*r;Rb[(1-f)*N+i+(f*Ne+j)*Z]=(f?-si:si)*r;}
   mm('T','N',D,D,Z,Lb.data(),Z,Rb.data(),Z,B.data());int info;dgetrf_(&D,&D,B.data(),&D,p.data(),&info);double l=0;int z=1;for(int i=0;i<D;i++){double x=B[i+i*D];l+=log(fabs(x));if(x<0)z=-z;if(p[i]!=i+1)z=-z;}
   for(int i=0;i<Z;i++)for(int j=0;j<D;j++)X2[j+i*D]=Lb[i+j*Z];dgetrs_("N",&D,&Z,B.data(),&D,p.data(),X2.data(),&D,&info);mm('N','N',Z,Z,D,Rb.data(),Z,X2.data(),D,G.data());
   double e=0,d=0;for(auto&b:bd){int i=b.first,j=b.second;for(int f=0;f<2;f++)e-=G[f*N+i+(f*N+j)*Z]+G[f*N+j+(f*N+i)*Z];}for(int i=0;i<N;i++)d+=G[i+i*Z]*G[N+i+(N+i)*Z]-G[i+(N+i)*Z]*G[N+i+i*Z];
   double w=z*exp(l-l0);nr[t*nb+k]=w;hr[t*nb+k]=w*(e+U*d);}}
};
// symmetric average of a parameter-like vector. sym 0 none, 1 stripe along y (Rx even, Ry odd in m), 2 Neel-like D4 (Rx,Ry odd, T even), 3 D4 with m=0, 4 D2 with m=0, 5 D2 with Rx,Ry odd in m (even number of walls)
void symm(M&p,int n,int sym){if(!sym)return;int B=NBd+3*N;vector<vector<int>>mp;vector<int>sm;auto add=[&](int t){vector<int>q(N);int z=1;for(int y=0;y<Ly;y++)for(int x=0;x<Lx;x++){int X=x,Y=y;if(t&4)swap(X,Y);if(t&1)X=Lx-1-X;if(t&2)Y=Ly-1-Y;q[x+Lx*y]=X+Lx*Y;}if(sym==1&&(t&2))z=-z;if(sym==5&&((t&1)!=((t>>1)&1)))z=-z;if((sym==2||sym==3)&&((t&1)!=((t>>1)&1)))z=-z;mp.push_back(q);sm.push_back(z);};
 for(int t=0;t<((sym==2||sym==3)?8:4);t++)add(t);vector<vector<int>>bm;vector<int>ix(N*N,-1);for(int q=0;q<NBd;q++)ix[bd[q].first+N*bd[q].second]=ix[bd[q].second+N*bd[q].first]=q;for(auto&m:mp){vector<int>r(NBd);for(int q=0;q<NBd;q++)r[q]=ix[m[bd[q].first]+N*m[bd[q].second]];bm.push_back(r);}
 M o(p.size(),0.);double w=1./mp.size();for(int k=0;k<=n;k++){double*a=&p[k*B],*b=&o[k*B];for(size_t t=0;t<mp.size();t++){for(int q=0;q<NBd;q++)b[q]+=w*a[bm[t][q]];for(int i=0;i<N;i++){int j=mp[t][i];b[NBd+i]+=w*a[NBd+j];b[NBd+N+i]+=((sym==3||sym==4)?0:w*sm[t])*a[NBd+N+j];b[NBd+2*N+i]+=w*a[NBd+2*N+j];}}}p=o;}
// chain rule from averaged Z to raw parameters
M chain(const Ops&o,const double*A){int n=o.n,B=NBd+3*N;M g((n+1)*B,0.),D(N*N),t(N*N),z(N*N);for(int f=0;f<2;f++){double sf=f?-1:1;
  {const double*Q=A+(size_t)f*Ne*N;const M&V=o.EV[f];mm('N','N',Ne,N,N,Q,Ne,V.data(),N,t.data());fill(z.begin(),z.end(),0.);for(int j=0;j<Ne;j++)for(int k=Ne;k<N;k++)z[k+j*N]=t[j+k*Ne]/(o.EE[f][j]-o.EE[f][k]);mm('N','N',N,N,N,V.data(),N,z.data(),N,t.data());mm('N','T',N,N,N,t.data(),N,V.data(),N,D.data());
   double*b=&g[0];for(int q=0;q<NBd;q++){int i=bd[q].first,j=bd[q].second;b[q]-=D[i+j*N]+D[j+i*N];}for(int i=0;i<N;i++){b[NBd+i]+=D[i+i*N];b[NBd+N+i]+=sf*D[i+i*N];}}
  for(int l=0;l<n;l++){const double*Z=A+2*Ne*N+(size_t)(l*2+f)*N*N;const M&V=o.KV[f][l];const M&e=o.KE[f][l];mm('T','N',N,N,N,V.data(),N,Z,N,t.data());mm('N','N',N,N,N,t.data(),N,V.data(),N,z.data());for(int b=0;b<N;b++)for(int a=0;a<N;a++){double d=e[a]-e[b];double G=fabs(d)<1e-7?-exp(-0.5*(e[a]+e[b])):(exp(-e[a])-exp(-e[b]))/d;z[a+b*N]*=G;}mm('N','N',N,N,N,V.data(),N,z.data(),N,t.data());mm('N','T',N,N,N,t.data(),N,V.data(),N,D.data());
   double*b=&g[(l+1)*B];for(int q=0;q<NBd;q++){int i=bd[q].first,j=bd[q].second;b[q]-=D[i+j*N]+D[j+i*N];}for(int i=0;i<N;i++){b[NBd+i]+=D[i+i*N];b[NBd+N+i]+=sf*D[i+i*N];}}}
 for(int l=0;l<n;l++)for(int i=0;i<N;i++)g[(l+1)*B+NBd+2*N+i]=A[2*Ne*N+(size_t)n*2*N*N+l*N+i];return g;}
double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**v){string m=v[1];Par P;
 if(m=="init"){// init FILE Lx Ly Ne U n theta gu mstag sym
  Lx=atoi(v[3]);Ly=atoi(v[4]);Ne=atoi(v[5]);U=atof(v[6]);P.n=atoi(v[7]);double th=atof(v[8]),gu=atof(v[9]),ms=atof(v[10]);int sym=atoi(v[11]);lattice();if((sym==2||sym==3)&&Lx!=Ly){puts("square lattice needed");return 1;}P.p.assign((P.n+1)*(size_t)P.bl(),0.);double dt=th/P.n;mt19937_64 r(5);normal_distribution<double>nd;
  for(int k=0;k<=P.n;k++){double*b=P.b(k);for(int q=0;q<NBd;q++)b[q]=k?(k==P.n?dt/2:dt):1;for(int i=0;i<N;i++){if(k){double x=(P.n-k+.5)/P.n;b[NBd+2*N+i]=U*dt*(1+gu*x);}else{int x=i%Lx,y=i/Lx;double st=((x+y)&1)?-1:1,pr=sym==1?tanh((x-0.5*(Lx-1))/1.5):1;b[NBd+N+i]=sym==3?0:ms*st*pr;b[NBd+i]=sym==1?-0.3*ms*fabs(pr):0;}}}
  symm(P.p,P.n,sym);wr(v[2],P);return 0;}
 if(!rd(v[2],P)){puts("bad file");return 1;}
 if(m=="gchk"){// exact enumeration of all fields on a tiny lattice
  auto ex=[&](const Par&p,M*g,double&ls){Ops o;o.build(p);Sim s;s.init(&o,1);int nb=s.T*N;double Z=0,E=0,Za=0;size_t len=Acc::len(p.n);M a1(len,0.),a2(len,0.),a3(len,0.);for(long q=0;q<(1L<<nb);q++){for(int i=0;i<nb;i++)s.s[i]=(q>>i&1)?1:-1;for(int f=0;f<2;f++){s.R[f][0]=o.P[f];s.L[f][s.T-1]=o.P[f];for(int l=0;l<s.T-1;l++)s.up(f,l);for(int l=s.T-1;l>0;l--)s.down(f,l);}
     double w=1;M Rm(N*Ne),Lm(N*Ne),S(Ne*Ne);for(int f=0;f<2;f++){s.mid(f,Rm.data(),Lm.data());mm('T','N',Ne,Ne,N,Lm.data(),N,Rm.data(),N,S.data());int ip[64],info;dgetrf_(&Ne,&Ne,S.data(),&Ne,ip,&info);for(int i=0;i<Ne;i++)w*=S[i+i*Ne]*(ip[i]!=i+1?-1:1);}
     double e,sg;if(g){M b1(len,0.),b2(len,0.),b3(len,0.);e=s.grad(0,1e300,b1.data(),b2.data(),b3.data(),sg);for(size_t i=0;i<len;i++){a1[i]+=fabs(w)*b1[i];a2[i]+=fabs(w)*b2[i];a3[i]+=fabs(w)*b3[i];}}else e=s.esimple();Z+=w;Za+=fabs(w);E+=w*e;}
    E/=Z;ls=log(Z/Za);if(g){for(size_t i=0;i<len;i++){a1[i]=(a1[i]-E*a2[i])/Z;a2[i]=a2[i]/Z-a3[i]/Za;}g[0]=chain(o,a1.data());g[1]=chain(o,a2.data());}return E;};
  M g[2];double ls;double E=ex(P,g,ls);printf("E exact enumeration %.10f per site, log sign %.6g\n",E/N,ls);double worst=0;mt19937_64 r(3);for(int t=0;t<24;t++){size_t i=r()%P.p.size();if(i<(size_t)P.bl()&&i>=(size_t)(NBd+2*N))continue;Par q=P;double h=1e-4,l1,l2;q.p[i]+=h;double e1=ex(q,nullptr,l1);q.p[i]-=2*h;double e2=ex(q,nullptr,l2);double fd=(e1-e2)/2/h,fs=(l1-l2)/2/h;printf("%5zu dE %.7f fd %.7f | dlogs %.7f fd %.7f\n",i,g[0][i],fd,g[1][i],fs);worst=max(worst,max(fabs(fd-g[0][i]),fabs(fs-g[1][i])));}printf("worst %.2e\n",worst);return 0;}
 if(m=="run"){int np=atoi(v[3]);double sec=atof(v[4]);long seed=atol(v[5]);int th=atoi(v[6]);const char*of=v[7];int pb=c>8?atoi(v[8]):200;int KL=c>9?atoi(v[9]):0,QL=c>10?atoi(v[10]):1;Ops o;o.build(P);vector<pid_t>k;FILE*h=fopen(of,"a");setvbuf(h,0,_IOLBF,1<<16);
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Sim s;s.init(&o,seed*1000003ULL+w);double t0=now(),err=0;for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}s.acc=s.tot=0;long b=0;double nx=0;while(1){double a[5]={0,0,0,0,0};double sq=0,ma=0;int cnt=0;for(int i=0;i<pb;i++)for(int d=0;d<2;d++){if(d==0){s.sweepup(0,s.n);}else s.sweepdn(s.n-1,s.T);
      auto ms=[&](){double x[4];s.improved(x[0],x[1],x[2],x[3]);a[0]+=x[0];a[1]+=x[1];a[2]+=x[2];sq+=x[0]*x[0];ma=max(ma,fabs(x[0]));cnt++;};ms();if(d==0&&i==0){double e=s.esimple();a[3]+=s.sg*e;a[4]+=s.sg;}
      for(int j=0;j<2*KL;j++){if((j+d)%2==0){s.sweepup(s.n,s.n+QL);s.sweepdn(s.n-1,s.n+QL);}else{s.sweepdn(s.n-1-QL,s.n-1);s.sweepup(s.n-1-QL,s.n);}ms();}
      if(d==0)s.sweepup(s.n,s.T);else s.sweepdn(0,s.n-1);}
     double el=now()-t0;fprintf(h,"%d %ld %d %.10g %.10g %.10g %.10g %.10g %.6g %.6g %.1f\n",w,b++,cnt,a[1],a[0],a[2],a[4],a[3],sq/cnt,ma,el);nx=el/b;if(el+nx>sec)break;}fflush(h);_exit(0);}k.push_back(p);}
  for(auto p:k)waitpid(p,0,0);return 0;}
 if(m=="proj"){// proj IN nproc seconds seed therm OUT nb : raw sums per bin of w_k and w_k e_k
  int np=atoi(v[3]);double sec=atof(v[4]);long seed=atol(v[5]);int th=atoi(v[6]),nb=atoi(v[8]),nt=Lx==Ly?2:1;Ops o;o.build(P);M cb(nb),wb(nb),J(nb*nb,0.),ev;for(int i=1;i<nb;i++)J[i-1+i*nb]=J[i+(i-1)*nb]=i/sqrt(4.*i*i-1);eigh(J,ev,nb);for(int i=0;i<nb;i++){cb[i]=ev[i];wb[i]=J[i*nb]*J[i*nb];}
  FILE*h=fopen(v[7],"w");setvbuf(h,0,_IOLBF,1<<16);for(int t=0;t<nt;t++)for(int i=0;i<nb;i++)fprintf(h,"%.17g ",cb[i]);for(int t=0;t<nt;t++)for(int i=0;i<nb;i++)fprintf(h,"%.17g ",wb[i]/nt);fprintf(h,"\n");fflush(h);vector<pid_t>k;
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Sim s;s.init(&o,seed*1000003ULL+w);double t0=now();for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}M a(2*nb*nt),r(2*nb*nt);while(now()-t0<sec){fill(a.begin(),a.end(),0.);for(int i=0;i<20;i++)for(int d=0;d<2;d++){if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);s.proj(nb,cb.data(),nt,r.data(),r.data()+nb*nt);for(size_t j=0;j<a.size();j++)a[j]+=r[j];if(!d){for(int f=0;f<2;f++)s.up(f,s.n-1);s.sweepup(s.n,s.T);}else s.sweepdn(0,s.n-1);}
     string l;char q[40];for(double x:a){snprintf(q,40,"%.8g ",x);l+=q;}l+="\n";fputs(l.c_str(),h);fflush(h);}_exit(0);}k.push_back(p);}for(auto p:k)waitpid(p,0,0);return 0;}
 if(m=="opt"){double cutE=getenv("CUT")?atof(getenv("CUT")):400;int np=atoi(v[4]),it=atoi(v[5]),sw=atoi(v[6]);double lr=atof(v[7]),mu=atof(v[8]);long seed=atol(v[9]);int sym=atoi(v[10]);int mask=atoi(v[11]);// mask bits: 1 trial bonds,2 trial fields,4 g,8 layer hop scale,16 layer bonds,32 layer fields
  double lr2=c>12?atof(v[12]):lr*0.2;symm(P.p,P.n,sym);size_t len=Acc::len(P.n),np0=P.p.size(),rec=3*len+16;auto sh=[&](size_t q){return(double*)mmap(0,q*8,PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);};double*sp=sh(np0+8),*sa=sh(rec*np);
  struct BB{pthread_barrier_t b;};BB*bb=(BB*)mmap(0,sizeof(BB),PROT_READ|PROT_WRITE,MAP_SHARED|MAP_ANONYMOUS,-1,0);pthread_barrierattr_t at;pthread_barrierattr_init(&at);pthread_barrierattr_setpshared(&at,PTHREAD_PROCESS_SHARED);pthread_barrier_init(&bb->b,&at,np+1);
  double Eref=-0.69*N;memcpy(sp,P.p.data(),8*np0);sp[np0]=Eref;vector<pid_t>kid;
  for(int w=0;w<np;w++){pid_t p=fork();if(!p){Par q=P;Ops o;Sim s;double*r=sa+rec*w;for(int t=0;t<it;t++){pthread_barrier_wait(&bb->b);memcpy(q.p.data(),sp,8*np0);o.build(q);if(!t)s.init(&o,seed*1000003ULL+w);else{s.o=&o;s.rebuild();}memset(r,0,8*rec);double er=sp[np0];int th=t?2:50;for(int i=0;i<th;i++){s.sweepup(0,s.T);s.sweepdn(0,s.T);}
      for(int i=0;i<sw;i++)for(int d=0;d<2;d++){if(!d)s.sweepup(0,s.n);else s.sweepdn(s.n-1,s.T);if(d){/* R[n-1] current, L[n] current */}double sg;double e=s.grad(er,cutE,r,r+len,r+2*len,sg);double*x=r+3*len;x[0]+=sg;x[1]+=sg*e;x[2]+=1;x[3]+=(e-er)*(e-er);if(!d){for(int f=0;f<2;f++)s.up(f,s.n-1);s.sweepup(s.n,s.T);}else s.sweepdn(0,s.n-1);}
      pthread_barrier_wait(&bb->b);}_exit(0);}kid.push_back(p);}
  M m1(np0,0.),m2(np0,0.),av(np0,0.);double wa=0;double t0=now();int B=P.bl();for(int t=0;t<it;t++){pthread_barrier_wait(&bb->b);Ops o;o.build(P);pthread_barrier_wait(&bb->b);M A(len,0.),C(len,0.);double x[4]={0,0,0,0};for(int w=0;w<np;w++)for(int j=0;j<4;j++)x[j]+=sa[rec*w+3*len+j];double E=x[1]/x[0],S=x[0]/x[2],ve=0;for(int w=0;w<np;w++){double*y=sa+rec*w+3*len;double z=(x[1]-y[1])/(x[0]-y[0])-E;ve+=z*z;}ve=sqrt(ve*(np-1.)/np);
    for(int w=0;w<np;w++){double*r=sa+rec*w;for(size_t i=0;i<len;i++){double a1=r[i],a2=r[len+i],a3=r[2*len+i];A[i]+=(a1-(E-sp[np0])*a2)/x[0]-mu*(a2/x[0]-a3/x[2]);}}
    M g=chain(o,A.data());symm(g,P.n,sym);if(!(mask&16))for(int k=1;k<=P.n;k++){double q=0;for(int j=0;j<NBd;j++)q+=g[k*B+j];for(int j=0;j<NBd;j++)g[k*B+j]=(mask&8)?q/NBd:0;}
    double f=t<it*0.6?1:max(0.05,(it-t)/(it*0.4));for(size_t i=0;i<np0;i++){int k=i/B,j=i%B;bool on=k==0?(j<NBd?mask&1:(j<NBd+2*N?mask&2:0)):(j<NBd?mask&24:(j<NBd+2*N?mask&32:mask&4));if(!on)continue;m1[i]=0.8*m1[i]+0.2*g[i];m2[i]=0.95*m2[i]+0.05*g[i]*g[i];double q=m2[i]/(1-pow(.95,t+1))*x[2],st=t<3?0:f*lr*(m1[i]/(1-pow(.8,t+1)))/(q+lr2);st=max(-0.03,min(0.03,st));P.p[i]-=st;if(k&&j>=NBd+2*N)P.p[i]=max(P.p[i],0.01);}
    double gb=1;(void)gb;if(t>=it*3/4){wa+=1;for(size_t i=0;i<np0;i++)av[i]+=P.p[i];}
    sp[np0]=E>-0.72*N&&E<-0.5*N?0.8*sp[np0]+0.2*E:sp[np0];memcpy(sp,P.p.data(),8*np0);double gn=0;for(auto q:g)gn+=q*q;
    if(t%5==0||t==it-1){printf("%4d E/N %.5f(%.5f) sign %.4f sd(e) %.2f |g| %.3f t %.0f\n",t,E/N,ve/N,S,sqrt(x[3]/x[2]),sqrt(gn),now()-t0);fflush(stdout);}}
  for(auto p:kid)waitpid(p,0,0);if(wa>0)for(size_t i=0;i<np0;i++)P.p[i]=av[i]/wa;wr(v[3],P);
  for(int k=1;k<=P.n;k++){double a=0,b=0;for(int j=0;j<NBd;j++)a+=P.b(k)[j]/NBd;for(int i=0;i<N;i++)b+=P.b(k)[NBd+2*N+i]/N;printf("layer %d hop %.4f g %.4f\n",k,a,b);}return 0;}
 return 1;}
