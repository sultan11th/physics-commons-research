// Second, independent proof program for H>0 on the set D of proof.md (other language, other quadrature than verify.py).
// It proves positivity only. For small t its constant is far below the 0.0414 of claim 2.
//   second box T0 T1 NCELLS   : boxes in (p,t), averages enclosed cell by cell (midpoint value + (h^2/24) W''), mean value form
//   second small T1 NCELLS    : 0<t<=T1, orders 0..9 in t exact by 12 midpoint nodes, order 10 as a Lagrange remainder over [0,T1]
// Build: g++ -O2 -ffp-contract=off -o second second.cpp      (never with -ffast-math)
// Every operation is rounded to nearest and then moved outward by at least one unit in the last place. Exit code 0 only if every box is closed.
#include <cstdio>
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdlib>
#include <cstring>
using namespace std;
struct I{double a,b;};
// 2.3e-16*|x| exceeds one unit in the last place of x (at most 2^-52*|x|), so x-+that, rounded to nearest, is at or beyond the neighbour of x.
// The term 1e-300 covers x=0 and the subnormal range. All arguments are finite because inv() refuses intervals that touch 0.
static inline double dn(double x){return x-(fabs(x)*2.3e-16+1e-300);} static inline double up(double x){return x+(fabs(x)*2.3e-16+1e-300);}
static inline I pt(double x){return{x,x};}
I operator+(I x,I y){return{dn(x.a+y.a),up(x.b+y.b)};} I operator-(I x,I y){return{dn(x.a-y.b),up(x.b-y.a)};}
I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return{dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s)))};}
static bool bad=false;                       // set when a quantity that must be positive may vanish
I inv(I x){if(!(x.a>0)){bad=true;return{0,1};}return{dn(1/x.b),up(1/x.a)};}
I sq(I x){double l=x.a>0?x.a:(x.b<0?-x.b:0),h=max(fabs(x.a),fabs(x.b));return{max(0.0,dn(l*l)),up(h*h)};}
I rt(I x){return{x.a>0?dn(sqrt(x.a)):0,up(sqrt(x.b))};}
const double r17=sqrt(17.0);
const I R17{dn(r17),up(r17)}, PP=(pt(5)+R17)*pt(.5);
#ifdef CUT85                                 // negative control: cutoff b=0.85, p*=0.7225/1.7225
const I PS{dn(7225.0/17225.0),up(7225.0/17225.0)};
#else
const I PS=(pt(5)-R17)*pt(.5);
#endif
const double pi_=3.14159265358979312;        // pi lies in (pi_, pi_+4.5e-16)
struct D{I v,p,t;};
D con(I x){return{x,pt(0),pt(0)};}
D operator+(D x,D y){return{x.v+y.v,x.p+y.p,x.t+y.t};} D operator-(D x,D y){return{x.v-y.v,x.p-y.p,x.t-y.t};}
D operator*(D x,D y){return{x.v*y.v,x.p*y.v+x.v*y.p,x.t*y.v+x.v*y.t};}
D inv(D x){I i=inv(x.v),m=pt(-1)*sq(i);return{i,m*x.p,m*x.t};}
D rsq(D x){I j=inv(x.v),i=rt(j),m=pt(-.5)*(i*j);return{i,m*x.p,m*x.t};}
vector<I> mid,cell,sin2;                     // cos at the midpoints, cos ranges and sin^2 ranges on the cells
void setup(int n){mid.clear();cell.clear();sin2.clear();
 for(int i=0;i<n;i++){double c=cos(pi_*(i+.5)/n);mid.push_back({c-4e-15,c+4e-15});     // argument error <2e-15, cos error <1e-15
  I r{max(-1.0,cos(pi_*(i+1)/n)-4e-15),min(1.0,cos(pi_*i/n)+4e-15)};cell.push_back(r);I q=sq(r);sin2.push_back({max(0.0,dn(1-q.b)),up(1-q.a)});}}
I one(int n){return inv(pt(n));}
template<class T,class K> T Hform(T Z,T N,T p,T t,T kap,K k){       // k: constant maker
 T E=(k(pt(1))-p)*(p-t*t),X=Z*Z,n=N*N,EX=E*X,S=n+EX,tau=t*t;
 T F1=X*(k(pt(2))*n-EX)-S,F2=k(pt(1)-PS)*n-k(PS)*EX;return F1-kap*tau*F2-k(pt(.5))*tau*tau*S;}
D HD(D Z,D N,I p,I t){D P{p,pt(1),pt(0)},T{t,pt(0),pt(1)};D i=inv(con(pt(3))*P-con(pt(1)));D kap=con(pt(1.5))*(con(PP)-P)*i*i;return Hform(Z,N,P,T,kap,con);}
D Hbox(I p,I t){D P{p,pt(1),pt(0)},T{t,pt(0),pt(1)},o=con(pt(1)),Z=con(pt(0)),N=Z;int n=cell.size();
 D V0=con(pt(3))*P-o-P*(T*T),k=con(pt(2))*(o-P);
 for(int i=0;i<n&&!bad;i++){D s=T*con(cell[i]),W=(o-s)*rsq(V0+s*(k-s));Z=Z+W;N=N+(P+s)*W;}
 D h=con(one(n));return HD(Z*h,N*h,p,t);}
I Hmid(I p,I t){I o=pt(1),z=pt(0),w=z,ez=z,ew=z,V0=pt(3)*p-o-p*sq(t),k=pt(2)*(o-p);int n=cell.size();
 for(int i=0;i<n&&!bad;i++){I s=t*mid[i],W=(o-s)*rt(inv(V0+s*(k-s)));z=z+W;w=w+(p+s)*W;
  s=t*cell[i];I iV=inv(V0+s*(k-s)),R=rt(iV),R3=R*iV,V1=k-pt(2)*s,R1=pt(-.5)*(V1*R3),R2=pt(.75)*(sq(V1)*(R3*iV))+R3;
  I g=(o-s)*R,g1=(o-s)*R1-R,g2=(o-s)*R2-pt(2)*R1,h1=g+(p+s)*g1,h2=pt(2)*g1+(p+s)*g2,ss=sq(t)*sin2[i];
  ez=ez+(g2*ss-g1*s);ew=ew+(h2*ss-h1*s);}
 I h=one(n),e=sq(I{pi_,up(pi_)}*h)*inv(pt(24));
 return HD(con((z+ez*e)*h),con((w+ew*e)*h),p,t).v;}
double Zlow(I p,I t){I a=pt(0),P=pt(p.b),tl=pt(t.a);int n=cell.size();      // Lemma 7
 for(int i=0;i<n;i++){double c=cell[i].b;I s=pt(((c>0?pt(t.b):tl)*pt(c)).b),V=pt(3)*P-pt(1)-P*sq(tl)+s*(pt(2)*(pt(1)-P)-s);
  if(V.a>0&&s.b<1){I q=(pt(1)-s)*rt(inv(pt(V.b)));a=a+pt(max(0.0,q.a));}}
 return (a*one(n)).a;}
int runbox(double t0,double t1,int n){setup(n);struct B{double a,b,c,d;};vector<B> st;const int M=32,MT=max(1,(int)ceil((t1-t0)*32));
 auto gp=[&](int i){return i==0?PS.a:i==M?1.0:PS.a+(1-PS.a)*i/M;};auto gt=[&](int j){return j==0?t0:j==MT?t1:t0+(t1-t0)*j/MT;};
 for(int i=0;i<M;i++)for(int j=0;j<MT;j++)st.push_back({gp(i),gp(i+1),gt(j),gt(j+1)});
 long cnt=0,c0=0,c1=0,c2=0,open=0;double w=1;
 while(!st.empty()){B x=st.back();st.pop_back();if(++cnt>200000){open+=st.size()+1;break;}
  I p{x.a,x.b},t{x.c,x.d},tl=pt(x.c),t2=sq(tl);
  if(x.b<(PS+pt(.5)*t2-pt(53)*inv(pt(1000))*sq(t2)).a||(pt(x.b)*(pt(3)-tl)).b<(pt(1)+tl).a){c0++;continue;}
  double pm=(x.a+x.b)/2,tm=(x.c+x.d)/2;bad=false;int dir=0;          // dir 1: split p, 2: split t, 0: both
  D H=Hbox(p,t);
  if(!bad){I h=Hmid(pt(pm),pt(tm))+H.p*(p-pt(pm))+H.t*(t-pt(tm));if(!bad&&h.a>0){c1++;w=min(w,x.b-x.a);continue;}
   double wp=max(fabs(H.p.a),fabs(H.p.b))*(x.b-x.a),wt=max(fabs(H.t.a),fabs(H.t.b))*(x.d-x.c);dir=wp>2*wt?1:wt>2*wp?2:0;}
  bad=false;double z=Zlow(p,t);I lim=pt(1)+pt(.5)*sq(sq(pt(x.d)));
  if(z>0&&(sq(pt(z))*(pt(3)*PS-pt(1))).a>lim.b){c2++;continue;}
  if(x.b-x.a<1e-7){open++;continue;}
  if(dir==1){st.push_back({x.a,pm,x.c,x.d});st.push_back({pm,x.b,x.c,x.d});continue;}
  if(dir==2){st.push_back({x.a,x.b,x.c,tm});st.push_back({x.a,x.b,tm,x.d});continue;}
  st.push_back({x.a,pm,x.c,tm});st.push_back({pm,x.b,x.c,tm});st.push_back({x.a,pm,tm,x.d});st.push_back({pm,x.b,tm,x.d});}
 printf("box t in [%g,%g] cells %d visited %ld outside %ld H>0 %ld X large %ld open %ld smallest p width %.2g\n",t0,t1,n,cnt,c0,c1,c2,open,w);return open?1:0;}
// ---- truncated Taylor series in t
const int K=10;struct S{array<I,K+1> a;};
S sc(I v){S r;r.a.fill(pt(0));r.a[0]=v;return r;}
S operator+(S x,S y){for(int i=0;i<=K;i++)x.a[i]=x.a[i]+y.a[i];return x;}S operator-(S x,S y){for(int i=0;i<=K;i++)x.a[i]=x.a[i]-y.a[i];return x;}
S operator*(S x,S y){S r;for(int i=0;i<=K;i++){r.a[i]=pt(0);for(int j=0;j<=i;j++)r.a[i]=r.a[i]+x.a[j]*y.a[i-j];}return r;}
S rsq(S V){S r;I j=inv(V.a[0]);r.a[0]=rt(j);for(int m=1;m<=K;m++){I q=pt(0);for(int i=1;i<=m;i++)q=q+pt(-.5*i-(m-i))*(V.a[i]*r.a[m-i]);r.a[m]=q*j*inv(pt(m));}return r;}
S Hser(I p,I T,const vector<I>&c){int n=c.size();S P=sc(p),o=sc(pt(1)),t=sc(T),Z=sc(pt(0)),N=Z;t.a[1]=pt(1);
 S V0=sc(pt(3)*p-pt(1))-P*(t*t),k=sc(pt(2)*(pt(1)-p));
 for(I ci:c){S s=t*sc(ci),W=(o-s)*rsq(V0+s*(k-s));Z=Z+W;N=N+(P+s)*W;}
 S h=sc(one(n));return Hform(Z*h,N*h,P,t,sc(pt(1.5)*(PP-p)*sq(inv(pt(3)*p-pt(1)))),sc);}
int runsmall(double t1,int nc){setup(12);vector<I> nd=mid;setup(nc);vector<I> ce=cell;
 vector<pair<double,double>> st;for(int j=0;j<64;j++)st.push_back({j?PS.a+(1-PS.a)*j/64:PS.a,j<63?PS.a+(1-PS.a)*(j+1)/64:1.0});
 long cnt=0,open=0;double mn=1e9,w=1;
 while(!st.empty()){auto x=st.back();st.pop_back();if(++cnt>200000){open+=st.size()+1;break;}I p{x.first,x.second};bad=false;
  S a=Hser(p,pt(0),nd);double lo=-1;
  if(!bad&&a.a[4].a>0){S b=Hser(p,{0,t1},ce);I q{0,up(t1*t1)};if(!bad)lo=(a.a[4]+q*(a.a[6]+q*(a.a[8]+q*b.a[10]))).a;}
  if(lo>0){mn=min(mn,lo);w=min(w,x.second-x.first);continue;}
  if(x.second-x.first<1e-9){open++;continue;}
  double u=(x.first+x.second)/2;st.push_back({x.first,u});st.push_back({u,x.second});}
 printf("small 0<t<=%g cells %d visited %ld open %ld lower bound of H/t^4 %.4g smallest p width %.2g\n",t1,nc,cnt,open,mn,w);return open?1:0;}
int main(int c,char**v){
 if(c==5&&!strcmp(v[1],"box"))return runbox(atof(v[2]),atof(v[3]),atoi(v[4]));
 if(c==4&&!strcmp(v[1],"small"))return runsmall(atof(v[2]),atoi(v[3]));
 puts("usage: second box T0 T1 NCELLS | second small T1 NCELLS");return 2;}
