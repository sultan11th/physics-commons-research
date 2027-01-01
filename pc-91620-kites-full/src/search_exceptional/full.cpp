// interpolation test on (box in (x,t)) x (ring in log beta). see text. g++ -O3 -march=native -o full full.cpp
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <stdexcept>
#include <quadmath.h>
#include <immintrin.h>
using namespace std; typedef double D; typedef __float128 Q; typedef complex<D> Z; typedef double v8 __attribute__((vector_size(64)));
const D PI=3.14159265358979323846,SQ3=1.7320508075688772,U=1.1102230246251565e-16;
struct Fail:runtime_error{using runtime_error::runtime_error;};
typedef D M4[4][4];typedef D M8[8][8];
// ---------- complex balls (radius with allowance 1e-14 relative per operation) and first order duals
struct Ball{Z c;D r;Ball(D a=0,D b=0):c(a),r(b){}Ball(Z a,D b):c(a),r(b){}};
thread_local vector<Z>*CEN=nullptr;thread_local size_t CP=0;thread_local bool REC=false; // values at the centre, for the zero test
static Ball mk(Z c,D r){return Ball(c,r*(1+1e-13)+abs(c)*1e-14+1e-300);}
static Ball operator+(Ball a,Ball b){return mk(a.c+b.c,a.r+b.r+1e-14*(abs(a.c)+abs(b.c)));}
static Ball operator-(Ball a){return Ball(-a.c,a.r);} static Ball operator-(Ball a,Ball b){return a+(-b);}
static Ball operator*(Ball a,Ball b){return mk(a.c*b.c,abs(a.c)*b.r+a.r*abs(b.c)+a.r*b.r);}
static void near0(Ball s){if(!CEN)return;if(REC){CEN->push_back(s.c);return;}Z c=(*CEN)[CP++];if(!(abs(s.c-c)+s.r<abs(c)*(1-1e-6)))throw Fail("zero not excluded");}
static Ball inv(Ball s){near0(s);D a=abs(s.c);if(!(a>s.r*1.0001))throw Fail("pole");return mk(1./s.c,s.r/(a*(a-s.r)));}
static Ball sqrt(Ball s){near0(s);if(!(s.c.real()>s.r))throw Fail("branch");return mk(std::sqrt(s.c),s.r/std::sqrt(abs(s.c)-s.r));}
static Ball operator/(Ball a,Ball b){return a*inv(b);}
struct Dual{Ball v,a,b;Dual(D x=0):v(x),a(0.),b(0.){}Dual(Ball x,Ball p=Ball(0.),Ball q=Ball(0.)):v(x),a(p),b(q){}};
static Dual operator+(Dual x,Dual y){return Dual(x.v+y.v,x.a+y.a,x.b+y.b);} static Dual operator-(Dual x){return Dual(-x.v,-x.a,-x.b);} static Dual operator-(Dual x,Dual y){return x+(-y);}
static Dual operator*(Dual x,Dual y){return Dual(x.v*y.v,x.a*y.v+x.v*y.a,x.b*y.v+x.v*y.b);}
static Dual inv(Dual s){Ball i=inv(s.v),j=-(i*i);return Dual(i,j*s.a,j*s.b);} static Dual operator/(Dual x,Dual y){return x*inv(y);}
static Dual sqrt(Dual s){Ball q=sqrt(s.v),i=inv(q*Ball(2.));return Dual(q,i*s.a,i*s.b);}
static D inv(D x){return 1/x;}
static inline Q sqrt(Q x){return sqrtq(x);}
template<class T> struct KT{T M[2][2][2],g[3];};
template<class T> KT<T> kite(T x,T t,T K3){
  auto c=[](D v){return T(v);};T one=c(1),r2=x*x+one,r=sqrt(r2),b=K3+t*(x+r-K3),h2=b*b+one,h=sqrt(h2),d=b-x,l=one-t,r3=r2*r,h3=h2*h,d3=d*d*d;
  T c1=(b+K3)*(h2+h*c(2)+c(4))/(h3*(h+c(2))*c(8)),m1=b*d*d*c1*t*r3*c(2)/(r2+r*d+d*d);
  T n=x*d*d*c(2)*(one/r3-c(.125))/(one-d3/h3),L=l*(n/h3+c(.25))+m1/r3,iL=one/L,px=(x*x-one)/r2,pb=(b*b-one)/h2;KT<T> k;
  for(int q=0;q<2;q++){D s=q?-1:1;T cs=c(.5+1.5*s);auto&M=k.M[q];
    M[0][0]=one+iL*(l*(n/d3*cs+(px*c(3*s)+one)/r3)+m1/r3*(px*c(1.5*s)+c(.5)-x*x/r2*c(3*s)));
    M[0][1]=iL*l*n*((pb*c(1.5*s)+c(.5)-b*x/h2*c(3*s))/h3-one/d3*cs);
    M[1][0]=iL*m1*((px*c(1.5*s)+c(.5)-x*b/r2*c(3*s))/r3-one/d3*cs);
    M[1][1]=one+iL*(m1/d3*cs+l*(pb*c(3*s)+one)/h3+l*n/h3*(pb*c(1.5*s)+c(.5)-b*b/h2*c(3*s)));}
  k.g[0]=l/m1+r2*c(.5);k.g[1]=(x*b+one)*c(.5);k.g[2]=one/n+h2*c(.5);return k;}
// ---------- small linear algebra

template<int n> void jac(D (*A)[n],D*w,D (*V)[n]){ // eigenvalues of a symmetric matrix, descending not guaranteed
  if(V)for(int i=0;i<n;i++)for(int j=0;j<n;j++)V[i][j]=i==j;
  D tot=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)tot+=A[i][j]*A[i][j];
  for(int s=0;s<30;s++){D o=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)o+=A[i][j]*A[i][j];if(o<=1e-31*tot)break;
    for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){D a=A[p][q];if(a*a<1e-36*tot)continue;D th=(A[q][q]-A[p][p])/(2*a),t=(th>=0?1:-1)/(fabs(th)+std::sqrt(th*th+1)),c=1/std::sqrt(t*t+1),z=t*c;
      for(int k=0;k<n;k++){D u=A[k][p],v=A[k][q];A[k][p]=c*u-z*v;A[k][q]=z*u+c*v;}for(int k=0;k<n;k++){D u=A[p][k],v=A[q][k];A[p][k]=c*u-z*v;A[q][k]=z*u+c*v;}
      if(V)for(int k=0;k<n;k++){D u=V[k][p],v=V[k][q];V[k][p]=c*u-z*v;V[k][q]=z*u+c*v;}}}
  for(int i=0;i<n;i++)w[i]=A[i][i];}
template<int n> D onorm(const Z (*M)[n]){ // upper bound of the operator norm: (tr (M*M)^8)^(1/16)
  Z H[n][n];for(int i=0;i<n;i++)for(int j=0;j<n;j++){Z s=0;for(int k=0;k<n;k++)s+=conj(M[k][i])*M[k][j];H[i][j]=s;}
  D sc=0;for(int i=0;i<n;i++)sc+=H[i][i].real();if(sc==0)return 0;for(auto&r:H)for(auto&e:r)e/=sc;
  for(int q=0;q<2;q++){Z K[n][n];for(int i=0;i<n;i++)for(int j=0;j<n;j++){Z s=0;for(int k=0;k<n;k++)s+=H[i][k]*H[k][j];K[i][j]=s;}memcpy(H,K,sizeof H);}
  D f=0;for(auto&r:H)for(auto&e:r)f+=norm(e);return std::sqrt(sc*pow(f,1/8.))*(1+1e-10);}
static void inv2(const D a[2][2],D b[2][2]){D d=a[0][0]*a[1][1]-a[0][1]*a[1][0];b[0][0]=a[1][1]/d;b[1][1]=a[0][0]/d;b[0][1]=-a[0][1]/d;b[1][0]=-a[1][0]/d;}
static void top2(const M8 X,D&s1,D&s12,D*s3=nullptr){ // upper bounds of s1 and s1 s2
  M8 H;for(int i=0;i<8;i++)for(int j=0;j<=i;j++){D s=0;for(int k=0;k<8;k++)s+=X[k][i]*X[k][j];H[i][j]=H[j][i]=s;}D w[8];jac<8>(H,w,(D(*)[8])0);sort(w,w+8);
  D a=w[7]*(1+1e-12),b=max(w[6],0.)+1e-12*w[7];s1=std::sqrt(a);s12=std::sqrt(a*b);if(s3)*s3=std::sqrt(a*b*(max(w[5],0.)+1e-12*w[7]));}
// ---------- series
template<class T> struct CellT{vector<T> al,ka,ga,ak;T eta,h;int kind;D p,q;bool kc;};typedef CellT<D> Cell;
static inline Q exp(Q x){return expq(x);}static inline Q log(Q x){return logq(x);}static inline Q asinh(Q x){return asinhq(x);}static inline Q fabs(Q x){return fabsq(x);}
template<class T> void smul(const vector<T>&a,const vector<T>&b,vector<T>&r){int n=a.size();r.assign(n,T(0));for(int k=0;k<n;k++)for(int j=0;j<=k;j++)r[k]+=a[j]*b[k-j];}
template<class T> void sinv(const vector<T>&a,vector<T>&r){int n=a.size();r.assign(n,T(0));r[0]=1/a[0];for(int k=1;k<n;k++){T s=0;for(int j=1;j<=k;j++)s+=a[j]*r[k-j];r[k]=-s*r[0];}}
template<class T> vector<T> es(T c0,D rate,int n){vector<T> r(n+1);r[0]=c0;for(int k=1;k<=n;k++)r[k]=r[k-1]*rate/k;return r;}
static inline void sico(D x,D&s,D&c){s=sin(x);c=cos(x);}static inline void sico(Q x,Q&s,Q&c){s=sinq(x);c=cosq(x);}
// path: inner v in [0,V1], middle from g=1 to gs, junction, middle from as to a=1, outer E in [pi/2,pi]. if gs<0: no junction, middle straight
template<class T> void cells(T b,D gs,D as,D hs,int n,vector<CellT<T>>&C,int&mj,int mul=1,bool jn=false){ // mul: subdivide the cells of width hs. jn: also integrate the junction for this beta
  C.clear();typedef CellT<T> Ce;const T V=asinh(T(1)),HP=2*asinh(T(1))*0+(sizeof(T)>8?T(M_PI_2q):T(PI/2));T b2=b*b;int m=mul*(int)ceil(asinh(1.)/hs-1e-9);T h=V/m;
  for(int i=0;i<m;i++){T v=i*h;Ce c;auto ep=es<T>(exp(v)/2,1,n),em=es<T>(exp(-v)/2,-1,n);vector<T> ch(n+1),sh(n+1),De,iD,q;for(int k=0;k<=n;k++)ch[k]=ep[k]+em[k],sh[k]=ep[k]-em[k];
    smul(sh,sh,De);for(auto&e:De)e*=b2;De[0]+=1;sinv(De,iD);smul(ch,iD,q);for(auto&e:q)e*=2*(1+b2);sinv(ch,c.al);c.ga=q;c.ka.assign(n+1,T(0));c.ka[0]=2;c.kc=true;c.eta=0;c.h=h;c.kind=0;c.p=cosh((D)v);c.q=cosh((D)(v+h));C.push_back(c);}
  T lb=log(b),lg=log(T(gs)),la=log(T(as));
  // widths: the number of cells is fixed by gs and as; positions in the first middle part are given through g, in the second through a
  auto mid=[&](T w0,T L,int kind){int m=(kind==4?1:mul)*max(1,(int)ceil((D)L/hs-1e-9));T h=L/m;for(int i=0;i<m;i++){T w=w0+i*h,a=exp(w),g=b/a;Ce c;auto a2=es<T>(a*a,2,n),g2=es<T>(g*g,-2,n);a2[0]+=1;g2[0]+=1;sinv(g2,c.al);c.ka=es<T>(2*g,-1,n);sinv(a2,c.ga);for(auto&e:c.ga)e*=2*(1+b2);c.kc=false;c.eta=.5;c.h=h;c.kind=kind;c.p=(D)(a*exp(h));c.q=(D)g;C.push_back(c);}};
  mid(lb,-lg,1);mj=C.size();if(jn){T w0=lb-lg;if(la-w0>T(1e-12))mid(w0,la-w0,4);}mid(la,-la,2);
  m=mul*(int)ceil(PI/2/hs-1e-9);h=HP/m;
  for(int i=0;i<m;i++){T E=HP+i*h,f=1,sn,cs;sico(E,sn,cs);Ce c;vector<T> rh(n+1);T cc[4]={cs,-sn,-cs,sn};for(int k=0;k<=n;k++){if(k)f/=k;rh[k]=-(1-b2)*cc[k&3]*f;}rh[0]+=1+b2;sinv(rh,c.al);c.ka.assign(n+1,T(0));c.ka[0]=2*b;c.kc=true;c.ga.assign(n+1,T(0));c.ga[0]=1+b2;c.eta=0;c.h=h;c.kind=3;c.p=c.q=0;C.push_back(c);}
  for(auto&c:C)smul(c.al,c.ka,c.ak);}
struct St{v8 y[4],p[4];};
// ---------- double-double vectors (8 columns)
static inline v8 fms(v8 a,v8 b,v8 p){ // a*b-p with one rounding
#ifdef __AVX512F__
  return (v8)_mm512_fmsub_pd((__m512d)a,(__m512d)b,(__m512d)p);
#else
  v8 r;for(int i=0;i<8;i++)r[i]=__builtin_fma(a[i],b[i],-p[i]);return r;
#endif
}
static inline v8 bc(D x){return (v8){x,x,x,x,x,x,x,x};}
struct W{v8 h,l;};struct dd{D h,l;};
static dd todd(Q x){dd r;r.h=(D)x;r.l=(D)(x-r.h);return r;}
static inline void nrm(W&s){v8 t=s.h+s.l;s.l=s.l-(t-s.h);s.h=t;}
static inline void acc(W&s,const dd&a,const W&y,D sg=1){v8 ah=bc(sg*a.h),al=bc(sg*a.l),p=ah*y.h,e=fms(ah,y.h,p);e+=ah*y.l+al*y.h;v8 t=s.h+p,b=t-s.h;s.l+=((s.h-(t-b))+(p-b))+e;s.h=t;} // s += sg*a*y (compensated)
struct CellQ{vector<dd> al,ka,ga,ak;dd eta,h;bool kc;};
struct SW{W y[4],p[4];};
static void stepdd(const CellQ&c,const dd*R,const dd*J,SW&X,int n){static thread_local W y[48][4],p[48][4],z[48][4];for(int i=0;i<4;i++)y[0][i]=X.y[i],p[0][i]=X.p[i];const W O={bc(0),bc(0)};
  const dd*al=c.al.data(),*ka=c.ka.data(),*ga=c.ga.data(),*ak=c.ak.data();static thread_local dd iv[64];static thread_local bool init=false;if(!init){for(int k=1;k<64;k++)iv[k]=todd((Q)1/k);init=true;}
  dd me={-c.eta.h,-c.eta.l};bool et=c.eta.h!=0;
  for(int k=0;k<n;k++){W s[4],gy[4],az[4],kz[4];for(int i=0;i<4;i++){s[i]=gy[i]=az[i]=kz[i]=O;for(int j=0;j<=(c.kc?0:k);j++)acc(s[i],ka[j],y[k-j][i]);nrm(s[i]);z[k][i]=p[k][i];}
    acc(z[k][0],J[0],s[2]);acc(z[k][0],J[1],s[3]);acc(z[k][1],J[2],s[2]);acc(z[k][1],J[3],s[3]);acc(z[k][2],J[4],s[0],-1);acc(z[k][2],J[5],s[1],-1);acc(z[k][3],J[6],s[0],-1);acc(z[k][3],J[7],s[1],-1);
    for(int i=0;i<4;i++){nrm(z[k][i]);for(int j=0;j<=k;j++){acc(gy[i],ga[j],y[k-j][i]);acc(az[i],al[j],z[k-j][i]);acc(kz[i],ak[j],z[k-j][i]);}nrm(gy[i]);nrm(kz[i]);if(et)acc(az[i],c.eta,y[k][i]);nrm(az[i]);W t=O;acc(t,iv[k+1],az[i]);nrm(t);y[k+1][i]=t;}
    W q[4];for(int i=0;i<4;i++)q[i]=O;acc(q[0],R[0],gy[0]);acc(q[0],R[1],gy[1]);acc(q[0],J[0],kz[2]);acc(q[0],J[1],kz[3]);acc(q[1],R[2],gy[0]);acc(q[1],R[3],gy[1]);acc(q[1],J[2],kz[2]);acc(q[1],J[3],kz[3]);
    acc(q[2],R[4],gy[2]);acc(q[2],R[5],gy[3]);acc(q[2],J[4],kz[0],-1);acc(q[2],J[5],kz[1],-1);acc(q[3],R[6],gy[2]);acc(q[3],R[7],gy[3]);acc(q[3],J[6],kz[0],-1);acc(q[3],J[7],kz[1],-1);
    for(int i=0;i<4;i++){if(et)acc(q[i],me,p[k][i]);nrm(q[i]);W t=O;acc(t,iv[k+1],q[i]);nrm(t);p[k+1][i]=t;}}
  for(int i=0;i<4;i++){W a=y[n][i],b=p[n][i];for(int k=n-1;k>=0;k--){W t=y[k][i];acc(t,c.h,a);nrm(t);a=t;t=p[k][i];acc(t,c.h,b);nrm(t);b=t;}X.y[i]=a;X.p[i]=b;}}
static inline void step(const Cell&c,const D*R,const D*J,St&X,int n){ // R: a00 a01 a10 a11 b00 b01 b10 b11 ; J(u,v)=(-Cv, C'u), J=C00 C01 C10 C11 C'00 C'01 C'10 C'11
  v8 y[40][4],p[40][4],z[40][4];for(int i=0;i<4;i++)y[0][i]=X.y[i],p[0][i]=X.p[i];
  const D*al=c.al.data(),*ka=c.ka.data(),*ga=c.ga.data(),*ak=c.ak.data();
  for(int k=0;k<n;k++){v8 s[4]={},gy[4]={},az[4]={},kz[4]={};
    if(c.kc)for(int i=0;i<4;i++)s[i]=ka[0]*y[k][i];else for(int j=0;j<=k;j++)for(int i=0;i<4;i++)s[i]+=ka[j]*y[k-j][i];
    z[k][0]=p[k][0]+J[0]*s[2]+J[1]*s[3];z[k][1]=p[k][1]+J[2]*s[2]+J[3]*s[3];z[k][2]=p[k][2]-J[4]*s[0]-J[5]*s[1];z[k][3]=p[k][3]-J[6]*s[0]-J[7]*s[1];
    for(int j=0;j<=k;j++)for(int i=0;i<4;i++){gy[i]+=ga[j]*y[k-j][i];az[i]+=al[j]*z[k-j][i];kz[i]+=ak[j]*z[k-j][i];}
    D f=1./(k+1);for(int i=0;i<4;i++)y[k+1][i]=(az[i]+c.eta*y[k][i])*f;
    p[k+1][0]=(R[0]*gy[0]+R[1]*gy[1]+J[0]*kz[2]+J[1]*kz[3]-c.eta*p[k][0])*f;p[k+1][1]=(R[2]*gy[0]+R[3]*gy[1]+J[2]*kz[2]+J[3]*kz[3]-c.eta*p[k][1])*f;
    p[k+1][2]=(R[4]*gy[2]+R[5]*gy[3]-J[4]*kz[0]-J[5]*kz[1]-c.eta*p[k][2])*f;p[k+1][3]=(R[6]*gy[2]+R[7]*gy[3]-J[6]*kz[0]-J[7]*kz[1]-c.eta*p[k][3])*f;}
  for(int i=0;i<4;i++){v8 a=y[n][i],b=p[n][i];for(int k=n-1;k>=0;k--){a=a*c.h+y[k][i];b=b*c.h+p[k][i];}X.y[i]=a;X.p[i]=b;}}
static void ident(St&X){for(int i=0;i<4;i++)for(int j=0;j<8;j++)X.y[i][j]=i==j,X.p[i][j]=i+4==j;}
// e1,e2 of G = N_PP Winv_PQ (N_QQ)^T W_QP, P=(y0,y1,p2,p3), Qi=(p0,p1,y2,y3). W[y,p]=g, W[p,y]=-g with g=O^T (metric) O
static void e12(const SW&N,const Q*gi,const M4&O,D&e1,D&e2,D&e3){Q det=gi[0]*gi[2]-gi[1]*gi[1],g2[2][2]={{gi[2]/det,-gi[1]/det},{-gi[1]/det,gi[0]/det}};
  Q A[4][4],B[4][4];const W*rp[4]={&N.y[0],&N.y[1],&N.p[2],&N.p[3]},*rq[4]={&N.p[0],&N.p[1],&N.y[2],&N.y[3]};int cp[4]={0,1,6,7},cq[4]={4,5,2,3};
  for(int i=0;i<4;i++)for(int j=0;j<4;j++)A[i][j]=(Q)rp[i]->h[cp[j]]+rp[i]->l[cp[j]],B[j][i]=(Q)rq[i]->h[cq[j]]+rq[i]->l[cq[j]];
  Q WQ[4][4]={},WP[4][4]={};
  for(int q=0;q<2;q++){Q H[2][2]={};for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int m=0;m<2;m++)for(int n=0;n<2;n++)H[i][j]+=(Q)O[2*q+m][2*q+i]*g2[m][n]*O[2*q+n][2*q+j];Q dd=H[0][0]*H[1][1]-H[0][1]*H[1][0];Q Hi[2][2]={{H[1][1]/dd,-H[0][1]/dd},{-H[1][0]/dd,H[0][0]/dd}};int sg=q?1:-1;for(int i=0;i<2;i++)for(int j=0;j<2;j++)WQ[2*q+i][2*q+j]=sg*H[i][j],WP[2*q+i][2*q+j]=sg*Hi[i][j];}
  auto mm=[](Q a[4][4],Q b[4][4],Q c[4][4]){for(int i=0;i<4;i++)for(int j=0;j<4;j++){Q s=0;for(int k=0;k<4;k++)s+=a[i][k]*b[k][j];c[i][j]=s;}};
  Q T1[4][4],T2[4][4],G[4][4],a=0,b=0;mm(B,WQ,T1);mm(WP,T1,T2);mm(A,T2,G);for(int i=0;i<4;i++){a+=G[i][i];for(int j=0;j<i;j++)b+=G[i][i]*G[j][j]-G[i][j]*G[j][i];}e1=(D)a;e2=(D)b;auto cof=[](Q m[4][4],Q c[4][4]){for(int i=0;i<4;i++)for(int j=0;j<4;j++){int r[3],s[3],u=0,v=0;for(int k=0;k<4;k++){if(k!=i)r[u++]=k;if(k!=j)s[v++]=k;}Q d=0;for(int k=0;k<3;k++)d+=m[r[0]][s[k]]*(m[r[1]][s[(k+1)%3]]*m[r[2]][s[(k+2)%3]]-m[r[1]][s[(k+2)%3]]*m[r[2]][s[(k+1)%3]]);c[i][j]=d;}};
  Q CA[4][4],CK[4][4],c=0;cof(A,CA);cof(T2,CK);for(int i=0;i<4;i++)for(int j=0;j<4;j++)c+=CA[i][j]*CK[j][i];e3=(D)c;}
// ---------- box data
struct Box{D xc,tc,wx,wt;D R0[8],gi[3],J[8],RO[8];
  void toO(const D*R,D*Q){for(int q=0;q<2;q++)for(int i=0;i<2;i++)for(int j=0;j<2;j++){D v=0;for(int m=0;m<2;m++)for(int n=0;n<2;n++)v+=iO[2*q+i][2*q+m]*R[4*q+2*m+n]*O[2*q+n][2*q+j];Q[4*q+2*i+j]=v;}}
M4 O,iO;D s[4],d[4];M8 Dm,iD;D nR,nA,nI,nJ,cD,Lam[3],Ak[3];
  void init(D a,D b,D c,D e){xc=a;tc=b;wx=c;wt=e;auto k=kite<D>(xc,tc,SQ3);for(int q=0;q<8;q++)R0[q]=k.M[q>>2][(q>>1)&1][q&1];for(int i=0;i<3;i++)gi[i]=k.g[i];
    D L[2][2]={{std::sqrt(gi[0]),0},{gi[1]/std::sqrt(gi[0]),0}};L[1][1]=std::sqrt(gi[2]-L[1][0]*L[1][0]);D iL[2][2];inv2(L,iL);memset(O,0,sizeof O);memset(iO,0,sizeof iO);
    for(int q=0;q<2;q++){D S[2][2]={},V[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int m=0;m<2;m++)for(int n=0;n<2;n++)S[i][j]+=iL[i][m]*R0[4*q+2*m+n]*L[n][j];S[0][1]=S[1][0]=(S[0][1]+S[1][0])/2;jac<2>(S,d+2*q,V);
      D W[2][2]={},iW[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int m=0;m<2;m++)W[i][j]+=L[i][m]*V[m][j];inv2(W,iW);for(int i=0;i<2;i++)for(int j=0;j<2;j++)O[2*q+i][2*q+j]=W[i][j],iO[2*q+i][2*q+j]=iW[i][j];}
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){D a=0,b=0;for(int m=0;m<2;m++)a+=iO[i][m]*O[2+m][2+j],b+=iO[2+i][2+m]*O[m][j];J[2*i+j]=a;J[4+2*i+j]=b;}toO(R0,RO);
    for(int i=0;i<4;i++)s[i]=pow(max(2*fabs(d[i]),1.),.25);memset(Dm,0,sizeof Dm);memset(iD,0,sizeof iD);
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){Dm[i][j]=O[i][j]/s[j];Dm[4+i][4+j]=O[i][j]*s[j];iD[i][j]=iO[i][j]*s[i];iD[4+i][4+j]=iO[i][j]/s[i];}
    Z M[4][4];toD(R0,M);nR=onorm<4>(M);nA=nI=0;for(int i=0;i<4;i++)nA=max(nA,s[i]*s[i]),nI=max(nI,1/(s[i]*s[i]));
    nJ=0;for(int q=0;q<2;q++){Z P[4][4];for(int i=0;i<4;i++)for(int j=0;j<4;j++){D v=0;for(int m=0;m<4;m++){int n=m<2?m+2:m-2;D sg=m<2?-1:1;v+=iO[i][m]*sg*O[n][j];}P[i][j]=q?v*s[i]/s[j]:v/s[i]*s[j];}nJ=max(nJ,onorm<4>(P));}
    cD=0;
    M8 L0={},H,K;for(int i=0;i<4;i++){L0[i][i]=.5;L0[4+i][4+i]=-.5;L0[i][4+i]=s[i]*s[i];for(int j=0;j<4;j++)L0[4+i][j]=2*M[i][j].real();}
    for(int i=0;i<8;i++)for(int j=0;j<8;j++)H[i][j]=(L0[i][j]+L0[j][i])/2,K[i][j]=(L0[i][j]-L0[j][i])/2;D w[8];jac<8>(H,w,(D(*)[8])0);sort(w,w+8);Lam[0]=w[7]+1e-12;Lam[1]=w[7]+w[6]+2e-12;Lam[2]=w[7]+w[6]+w[5]+3e-12;
    D a1,a12;top2(K,a1,a12);Ak[0]=a1;Ak[1]=2*a1;Ak[2]=3*a1;}
  void toD(const D*R,Z (*M)[4]){for(int i=0;i<4;i++)for(int j=0;j<4;j++){Z v=0;if((i<2)==(j<2)){int q=i<2?0:1;for(int m=0;m<2;m++)for(int n=0;n<2;n++)v+=iO[i][2*q+m]*R[4*q+2*m+n]*O[2*q+n][j];v/=s[i]*s[j];}M[i][j]=v;}}
  // sup over the polyellipse of |R(z)-R0|_D and metric distortion
  void dev(D rx,D rt,int m,D&dR,D&kW){vector<Z> cen;CEN=&cen;REC=true;kite<Dual>(Dual(Ball(xc,0.),Ball(1.),Ball(0.)),Dual(Ball(tc,0.),Ball(0.),Ball(1.)),Dual(Ball(SQ3,2e-16)));REC=false;dR=0;D eps=0;
    D L[2][2]={{std::sqrt(gi[0]),0},{gi[1]/std::sqrt(gi[0]),0}};L[1][1]=std::sqrt(gi[2]-L[1][0]*L[1][0]);D iL[2][2];inv2(L,iL);
    try{for(int i=0;i<m;i++)for(int j=0;j<(m+1)/2;j++){auto pt=[&](D rho,int q,D&rad){D th=2*PI*(q+.5)/m;rad=PI/m*(rho+1/rho)/2*1.0001;return (polar(rho,th)+polar(1/rho,-th))*.5;};D ex,et;Z zx=xc+wx*pt(rx,i,ex),zt=tc+wt*pt(rt,j,et);ex=ex*wx+1e-15;et=et*wt+1e-15;
      CP=0;auto k=kite<Dual>(Dual(Ball(zx,ex),Ball(1.),Ball(0.)),Dual(Ball(zt,et),Ball(0.),Ball(1.)),Dual(Ball(SQ3,2e-16)));vector<Z>*sv=CEN;CEN=nullptr;auto k0=kite<Ball>(Ball(zx,0.),Ball(zt,0.),Ball(SQ3,2e-16));CEN=sv;
      auto f=[&](Dual&u,Ball&v){return Ball(v.c,v.r+(abs(u.a.c)+u.a.r)*ex+(abs(u.b.c)+u.b.r)*et);};
      Z M[4][4];D r2=0;for(int a=0;a<4;a++)for(int b=0;b<4;b++){Z v=0;D r=0;if((a<2)==(b<2)){int q=a<2?0:1;for(int c=0;c<2;c++)for(int e=0;e<2;e++){Ball B=f(k.M[q][c][e],k0.M[q][c][e]);D w1=iO[a][2*q+c]*O[2*q+e][b]/(s[a]*s[b]);v+=w1*(B.c-R0[4*q+2*c+e]);r+=fabs(w1)*B.r;}}M[a][b]=v;r2+=r*r;}
      dR=max(dR,onorm<4>(M)+std::sqrt(r2));
      Z E[2][2];D e2=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++){Z v=0;D r=0;for(int c=0;c<2;c++)for(int e=0;e<2;e++){Ball B=f(k.g[c+e],k0.g[c+e]);D w1=iL[a][c]*iL[b][e];v+=w1*(B.c-gi[c+e]);r+=fabs(w1)*B.r;}E[a][b]=v;e2+=r*r;}eps=max(eps,onorm<2>(E)+std::sqrt(e2));}}catch(...){CEN=nullptr;throw;}
    CEN=nullptr;dR=dR*(1+1e-9)+1e-13;if(!(eps<.99))throw Fail("metric");kW=(1+eps)/(1-eps)*(1+1e-9);}
};
struct Par{D rx,rt,rz;int nx,nt,nz;};
struct Res{bool ok;long nodes;int leaves;D worst,e1,e2,b1,b2;int k;};
static const int NC=16,KE=80;static thread_local int NE=36;static const D UD=0x1p-92;static const D HE=.25;   // order and cell of the centre propagators
template<class T> void cells0(D gs,D as,D hs,int n,vector<CellT<T>>&C,int&mj,int mul);
struct Ring{ // centre propagators and norms
  Box&B;D lb,h,b,gs,as,nJT=2;vector<Cell> C;int mj,M;vector<D> b1,b2,b3,ns,fr;D&at(vector<D>&v,int i,int j){return v[i*(M+1)+j];}
  D dLj=0;
  Ring(Box&B,D lb,D h,D gap):B(B),lb(lb),h(h){b=exp(lb);gs=as=std::sqrt(b)*exp(gap/2);if(!(gs<1))throw Fail("gs");cells<D>(b,gs,as,HE,NC,C,mj,2);prep();}
  Ring(Box&B):B(B),lb(0),h(0){}
  void prep(){M=C.size();b1.assign((M+1)*(M+1),0);b2=b3=b1;ns.resize(M);fr.resize(M);
    vector<array<array<D,8>,8>> S(M);for(int i=0;i<M;i++){St X;ident(X);step(C[i],B.RO,B.J,X,NC);auto sc=[&](int a){return a<4?B.s[a]:1/B.s[a-4];};for(int a=0;a<8;a++)for(int c=0;c<8;c++)S[i][a][c]=(a<4?X.y[a][c]:X.p[a-4][c])*sc(a)/sc(c);
      M8 Q;for(int a=0;a<8;a++)for(int c=0;c<8;c++)Q[a][c]=S[i][a][c];D u;top2(Q,ns[i],u);}
    for(int part=0;part<2;part++){int lo=part?mj:0,hi=part?M:mj;for(int j=lo;j<=hi;j++){M8 X={};for(int i=0;i<8;i++)X[i][i]=1;at(b1,j,j)=at(b2,j,j)=at(b3,j,j)=1+1e-12;for(int i=j;i<hi;i++){M8 Y;for(int a=0;a<8;a++)for(int c=0;c<8;c++){D v=0;for(int e=0;e<8;e++)v+=S[i][a][e]*X[e][c];Y[a][c]=v;}memcpy(X,Y,sizeof X);top2(X,at(b1,i+1,j),at(b2,i+1,j),&at(b3,i+1,j));}}}}
  // chain bound of the two halves for exterior power k with cell perturbations dl
  void chain(int k,const vector<D>&dl,D*r){vector<D>&BB=k==1?b1:k==2?b2:b3;for(int part=0;part<2;part++){int lo=part?mj:0,hi=part?M:mj;vector<D> n(M+1,0.),dk(M);for(int i=lo;i<hi;i++){D d=dl[i],u=ns[i];dk[i]=k==1?d:k==2?2*u*d+d*d:3*u*u*d+3*u*d*d+d*d*d;}n[lo]=1;for(int i=lo+1;i<=hi;i++){D s=at(BB,i,lo);for(int j=lo;j<i;j++)s+=at(BB,i,j+1)*dk[j]*n[j];n[i]=s;}r[part]=n[hi]*(1+1e-12);}}
  // log of the bound for |f_k| e^{sigma_k eta} / C(4,k) (k=1,2) for parameters in the (complex) set given by dR,kW and re,im
  void bound(D re,D im,D gap,D dR,D kW,D*out,vector<D>*dlo=nullptr,D (*lr)[2]=nullptr){D bb=b*b,t=hypot(re,im),E1=expm1(t),E2=expm1(2*t),dX=bb*E2,X=bb*(1+E2);bool wide=im>PI/4*(1-1e-9);D er=exp(re);vector<D> dl(M);
    for(int i=0;i<M;i++){Cell&c=C[i];D A,AK,AKK,Gm,dA=0,dAK=0,dAKK=0,dG,p=c.p,q=c.q,den=1,L;
      if(c.kind==0){if(wide)den=1-X;D k=2*q*(1+bb);A=1/p;AK=2/p;AKK=4/p;Gm=k;dG=2*q*dX/den;}
      else if(c.kind==1){if(wide)den=1-p*p*er*er;A=1;AK=2*q;AKK=min(4.,4*q*q);Gm=2*(1+bb);dG=(2*dX+2*(1+bb)*p*p*E2)/den;}
      else if(c.kind==2){if(wide)den=1-q*q*er*er;A=1;AK=2*q;AKK=min(4.,4*q*q);Gm=2*(1+bb);dA=q*q*E2/den;dAK=2*q*E1/den+2*q*dA;dAKK=4*dA;dG=2*dX;}
      else{if(wide)den=1-X;A=1;AK=2*b;AKK=4*bb;Gm=1+bb;dA=dX/den;dAK=2*b*E1/den+2*b*dA;dAKK=4*dA;dG=dX;}
      if(!(den>.3))throw Fail("den");
      D De=dAK*B.nJ+max(dA*B.nA,(Gm+dG)*dR+dG*B.nR+dAKK*B.nI);L=c.eta+AK*B.nJ+max(A*B.nA,Gm*B.nR+AKK*B.nI);dl[i]=c.h*De*exp(c.h*(L+De))+1e-10;}
    D a2=b*exp(gap),g1=std::sqrt(a2);if(wide&&!(a2<.3))throw Fail("a2");D dn=wide?1-a2:1;
    D dL=max((2*(1+X)*dR+2*dX*B.nR+2*bb*B.nR+2*(1+X)*a2*(B.nR+dR)+4*a2*B.nI)/dn,a2*B.nA/dn)+2*g1*B.nJ/dn;
    dLj=dL;for(int k=1;k<=3;k++){D r[2];chain(k,dl,r);if(lr)lr[k-1][0]=r[0],lr[k-1][1]=r[1];
      // junction has w-length gap-eta, |Re eta|<=re<=gap
      out[k-1]=2*(log(r[0]*r[1])+gap*B.Lam[k-1]+im*B.Ak[k-1]+hypot(gap+re,im)*k*dL)+k*log(kW)+1e-9;}
    if(dlo)*dlo=dl;}
  // error of one computed node step (order NE, width c.h) in the D norm; c carries the series to order KE at the beta of the node
  D steperr(const Cell&c,D bn,D cT,D sg,D nRT){const int K=KE;D b2=bn*bn;vector<D> Aal,Aga,Aak,Aakk,akk,l(K+1),lA(K+1),k0(K+1,0.);
    auto ainv=[](const vector<D>&a,D a0){int n=a.size();vector<D> r(n,0.);r[0]=1/a0;for(int k=1;k<n;k++){D s=0;for(int j=1;j<=k;j++)s+=a[j]*r[k-j];r[k]=s/a0;}return r;}; // absolute recurrence of the inverse
    D g0=0;
    if(c.kind==0){auto ch=es(c.p,1,K);Aal=ainv(ch,c.p);auto De=es(b2*c.p*c.p,2,K);Aga=ainv(De,1.);vector<D> t;smul(ch,Aga,t);for(auto&e:t)e*=2*(1+b2);Aga=t;k0[0]=2;}
    else if(c.kind==3){Aal=ainv(es(1.,1,K),1.);Aga=vector<D>(K+1,0.);Aga[0]=1+b2;k0[0]=2*bn;}
    else{D a=c.p*exp(-c.h);g0=c.q;Aal=ainv(es(g0*g0,2,K),1.);Aga=ainv(es(a*a,2,K),1.);for(auto&e:Aga)e*=2*(1+b2);k0=es(2*g0,1,K);}
    smul(Aal,k0,Aak);smul(Aak,k0,Aakk);smul(c.ak,c.ka,akk);
    // Cauchy bounds: sup of the coefficients on a disc of radius r0 around the expansion point
    D A_,G_,K_,r0=1;if(c.kind==0){D x=acosh(max(1.,c.p))+1;A_=1/cos(1.);K_=2;G_=2*cosh(x)*(1+b2)/max(1e-3,1-b2*(1+.4162*cosh(2*x))/2);}
    else if(c.kind==3){r0=.8;K_=2*bn;G_=1+b2;A_=1/(.282-2.34*b2);}
    else{A_=1/sin(2.);G_=2*(1+b2)*A_;K_=2*g0*exp(1.);}
    D Ls=c.eta+A_*K_*nJT+max(A_*sg,(G_*nRT+A_*K_*K_*nJT*nJT)/sg);
    for(int j=0;j<=K;j++){D w=(4*j+20)*U;lA[j]=Aak[j]*nJT+max(Aal[j]*sg,(Aga[j]*nRT+Aakk[j]*nJT*nJT)/sg);D t=(fabs(c.ak[j])+w*Aak[j])*nJT+max((fabs(c.al[j])+w*Aal[j])*sg,((fabs(c.ga[j])+w*Aga[j])*nRT+(fabs(akk[j])+w*Aakk[j])*nJT*nJT)/sg);l[j]=min(t,Ls*pow(r0,-j));}
    l[0]+=c.eta;lA[0]+=c.eta;
    vector<D> cc(K+2,0.),rr(K+2,0.);cc[0]=1;for(int k=0;k<=K;k++){D s=0,r=0;for(int j=0;j<=k;j++){s+=l[j]*cc[k-j];r+=l[j]*rr[k-j]+(j<=NE?(4*j+20)*lA[j]*cc[k-j]:0);}cc[k+1]=s/(k+1);rr[k+1]=r/(k+1)+(6*k+440)*cc[k+1];}
    D tr=0,ro=0,su=0,hh=c.h,p=1;for(int k=0;k<=K+1;k++){if(k>NE)tr+=cc[k]*p;else ro+=rr[k]*p,su+=cc[k]*p;p*=hh;}
    D be=1e300;for(D s=.3;s<r0-.05;s+=.05)be=min(be,exp(-r0*Ls*log(1-s/r0)+(K+2)*log(hh/s))/(1-hh/s));tr+=be;
    return cT*(UD*(ro+60*su)+tr);}
  // relative error of the computed N, sup over the real box and ring
  void nodeerr0(const vector<D>&dl,const D (*n)[2],D dRr,D&mx,D*rel,D g0,D a0){tg=g0;ta=a0;tailm=true;nodeerr(dl,n,0,dRr,1,mx,rel);}
  D tg,ta;bool tailm=false;
  void nodeerr(const vector<D>&dl,const D (*n)[2],D gap,D dRr,int nz,D&mx,D*rel){Z Ma[4][4]={},Ja[4][4]={};D sg=1.6;
    for(int p=0;p<2;p++)for(int i=0;i<2;i++)for(int j=0;j<2;j++)Ma[2*p+i][2*p+j]=fabs(B.RO[4*p+2*i+j]),Ja[2*p+i][2-2*p+j]=fabs(B.J[4*p+2*i+j]);
    D a=1e300,c=0;for(int i=0;i<4;i++){D u=B.s[i];a=min(a,min(u,sg/u));c=max(c,max(u,sg/u));}D cT=c/a,nRT=onorm<4>(Ma)+cT*dRr*B.nA;nJT=onorm<4>(Ja); // T=diag(1,sg) against D=diag(1/s,s)
    vector<D> d2=dl;mx=0;int nj=(int)ceil(2*gap/HE)+1;for(int l=0;l<nz;l++){D bn=exp(lb+h*cos(PI*(l+.5)/nz));vector<Cell> N;int m;if(tailm)cells0<D>(tg,ta,HE,KE,N,m,1),bn=0;else cells<D>(bn,gs,gs,HE,KE,N,m,1,true);for(auto&c:N)mx=max(mx,steperr(c,bn,cT,sg,nRT));}
    for(auto&d:d2)d+=mx;for(int k=1;k<=3;k++){D r[2];chain(k,d2,r);D a0=r[0]/n[k-1][0],a1=r[1]/n[k-1][1];rel[k-1]=((a0-1)+(a1-1)*a0+k*nj*mx*exp((k-1)*HE*(B.Lam[0]+dLj)))*1.01+1e4*UD*cT*cT+2e-15*(a0>1||a1>1);}}
};
static vector<D> chebT(int n){vector<D> V(n*n);for(int i=0;i<n;i++)for(int j=0;j<n;j++)V[i*n+j]=(i?2.:1.)/n*cos(PI*i*(j+.5)/n);return V;} // coefficient i from node j
struct Poly{int n[3];vector<D> q[3];};
static void mulax(vector<D>&q,int*n,int ax,const vector<D>&H){int a=ax==0?1:ax==1?n[0]:n[0]*n[1],m=n[ax],c=ax==0?n[1]*n[2]:ax==1?n[2]:1;vector<D> r(q.size(),0.);for(int i=0;i<a;i++)for(int j=0;j<m;j++)for(int k=0;k<m;k++){D h=H[j*m+k];if(h!=0)for(int l=0;l<c;l++)r[(i*m+j)*c+l]+=h*q[(i*m+k)*c+l];}q.swap(r);}
static vector<D> halfm(int n,int s){auto V=chebT(n);vector<D> H(n*n,0.);for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++)H[i*n+j]+=V[i*n+k]*cos(j*acos((cos(PI*(k+.5)/n)+(s?1:-1))/2));return H;}
static bool leaves(Poly P,const D*lim,int&cnt,D&worst,int kmax,int maxc=20000){ // |p_k|>lim_k for some k on every leaf
  vector<D> H[3][2];for(int a=0;a<3;a++)for(int s=0;s<2;s++)H[a][s]=halfm(P.n[a],s);struct It{vector<D> q[3];int d;};vector<It> st;st.push_back({{P.q[0],P.q[1],P.q[2]},0});cnt=0;worst=1e300;D S0[3];for(int k=0;k<kmax;k++){S0[k]=0;for(D v:P.q[k])S0[k]+=fabs(v);}
  while(!st.empty()){It I=move(st.back());st.pop_back();D best=-1e300,br=-1e300;int bk=0;for(int k=0;k<kmax;k++){D s=0;for(D v:I.q[k])s+=fabs(v);D c=fabs(I.q[k][0]),mg=(2*c-s-1e-13*(I.d+1)*S0[k]*4)/lim[k];if(mg>best)best=mg;D r=(2*c-s)/s;if(r>br)br=r,bk=k;}
    if(best>1){cnt++;worst=min(worst,best);continue;}if(I.d>=30||cnt+(int)st.size()>maxc)return false;
    D v[3]={0,0,0};int a=0;for(int i=0;i<P.n[0];i++)for(int j=0;j<P.n[1];j++)for(int k=0;k<P.n[2];k++,a++){D u=fabs(I.q[bk][a]);if(i)v[0]+=u;if(j)v[1]+=u;if(k)v[2]+=u;}int ax=max_element(v,v+3)-v;
    for(int s=0;s<2;s++){It J;J.d=I.d+1;for(int k=0;k<kmax;k++){J.q[k]=I.q[k];mulax(J.q[k],P.n,ax,H[ax][s]);}st.push_back(move(J));}}
  return true;}
static void framedata(Box&B,int nx,int nt,vector<dd>&R,vector<Q>&g,dd*J){int N=nx*nt;R.resize(8*N);g.resize(3*N);auto cn=[](int i,int n){return cosq(M_PIq*(2*i+1)/(2*n));};
  Q iO[2][2][2];const M4&O=B.O;for(int q=0;q<2;q++){Q a=O[2*q][2*q],b=O[2*q][2*q+1],c=O[2*q+1][2*q],d=O[2*q+1][2*q+1],e=a*d-b*c;iO[q][0][0]=d/e;iO[q][1][1]=a/e;iO[q][0][1]=-b/e;iO[q][1][0]=-c/e;}
  for(int i=0;i<2;i++)for(int j=0;j<2;j++){Q a=0,b=0;for(int m=0;m<2;m++)a+=iO[0][i][m]*O[2+m][2+j],b+=iO[1][i][m]*O[m][j];J[2*i+j]=todd(a);J[4+2*i+j]=todd(b);}
  for(int i=0;i<nx;i++)for(int j=0;j<nt;j++){auto k=kite<Q>((Q)B.xc+(Q)B.wx*cn(i,nx),(Q)B.tc+(Q)B.wt*cn(j,nt),sqrtq((Q)3));int a=i*nt+j;for(int q=0;q<2;q++)for(int u=0;u<2;u++)for(int w=0;w<2;w++){Q v=0;for(int m=0;m<2;m++)for(int n=0;n<2;n++)v+=iO[q][u][m]*k.M[q][m][n]*O[2*q+n][2*q+w];R[8*a+4*q+2*u+w]=todd(v);}for(int q=0;q<3;q++)g[3*a+q]=k.g[q];}
}
static void nodes(Box&B,D lb,D h,D gs,int nx,int nt,int nz,Poly&P){ // coefficients of f_k e^{sigma_k h zeta}
  P.n[0]=nx;P.n[1]=nt;P.n[2]=nz;int N=nx*nt;vector<dd> R;vector<Q> g;dd J[8];framedata(B,nx,nt,R,g,J);const M4&O=B.O;auto cn=[](int i,int n){return cosq(M_PIq*(2*i+1)/(2*n));};
  for(int k=0;k<3;k++)P.q[k].assign(N*nz,0.);vector<CellT<Q>> C;int mj;auto cv=[](const vector<Q>&v){vector<dd> r;for(Q x:v)r.push_back(todd(x));return r;};
  for(int l=0;l<nz;l++){Q z=cn(l,nz);cells<Q>(expq(lb+h*z),gs,gs,HE,NE,C,mj,1,true);vector<CellQ> K;for(auto&c:C)K.push_back({cv(c.al),cv(c.ka),cv(c.ga),cv(c.ak),todd(c.eta),todd(c.h),c.kc});
    D s1=(D)expq(2*(Q)B.Lam[0]*h*z),s2=(D)expq(2*(Q)B.Lam[1]*h*z),s3=(D)expq(2*(Q)B.Lam[2]*h*z);for(int a=0;a<N;a++){SW X;for(int i=0;i<4;i++){X.y[i]=X.p[i]={bc(0),bc(0)};X.y[i].h[i]=1;X.p[i].h[i+4]=1;}for(auto&c:K)stepdd(c,&R[8*a],J,X,NE);D e1,e2,e3;e12(X,&g[3*a],O,e1,e2,e3);P.q[2][a*nz+l]=e3*s3;P.q[0][a*nz+l]=e1*s1;P.q[1][a*nz+l]=e2*s2;}}
  for(int k=0;k<3;k++)for(int ax=0;ax<3;ax++)mulax(P.q[k],P.n,ax,chebT(P.n[ax]));}
static D interp(D bd,int k,const Par&p){auto S=[](D r){return 1/(1-1/r);};D a=S(p.rx),b=S(p.rt),c=S(p.rz),u=pow(p.rx,-p.nx)*a,v=pow(p.rt,-p.nt)*b,w=pow(p.rz,-p.nz)*c;return 16*(k==1?6:4)*exp(bd)*(u*b*c+a*v*c+a*b*w)*(1+1e-9);}

struct Out{bool ok;int leaves;D worst,S[3],e[3],rnd[3];long nodes;D mx;};
static Out check(D xc,D tc,D wx,D wt,D lb,D h,Par p,int kmax=3,int maxc=20000){Out o;Box B;B.init(xc,tc,wx,wt);D dR,kW,dRr,kWr;B.dev(p.rx,p.rt,48,dR,kW);B.dev(1,1,48,dRr,kWr);D re=h*(p.rz+1/p.rz)/2,im=h*(p.rz-1/p.rz)/2;Ring G(B,lb,h,re);D bd[3],br[3],n[3][2],rel[3],lim[3];vector<D> dl;G.bound(re,im,re,dR,kW,bd);G.bound(h,0,re,dRr,kWr,br,&dl,n);
  G.nodeerr(dl,n,re,dRr,p.nz,o.mx,rel);Poly P;nodes(B,lb,h,G.gs,p.nx,p.nt,p.nz,P);D leb=std::sqrt(8.*p.nx*p.nt*p.nz);const D C4[3]={4,6,4};
  for(int k=0;k<3;k++){o.S[k]=0;for(D q:P.q[k])o.S[k]+=fabs(q);o.rnd[k]=leb*C4[k]*(exp(br[k])*rel[k]*(2+rel[k])+1e-28*exp((k+1)*br[0]+2*fabs(B.Lam[k]-(k+1)*B.Lam[0])*h));o.e[k]=interp(bd[k],k,p);lim[k]=(C4[k]*exp(2*B.Lam[k]*h)+o.e[k]+o.rnd[k]+1e-12*o.S[k])*(1+1e-9);}
  o.nodes=(long)p.nx*p.nt*p.nz;o.ok=leaves(P,lim,o.leaves,o.worst,kmax,maxc);return o;}
