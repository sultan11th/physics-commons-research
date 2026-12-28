// Independent cross-check of the exclusion part. Own branch and bound (no certificate is read), hardware directed
// rounding, root bounds by bisection on the sign of the cubic, unknown b replaced by its two ends separately.
// Build: g++ -O2 -frounding-math -o cross_check cross_check.cpp    Run: ./cross_check SLICE NSLICES
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
// upward rounding is on during the whole run. lower bounds are obtained as -(upper bound of the negative).
typedef double R;
static inline R ad(R a,R b){return a+b;} static inline R ml(R a,R b){return a*b;} static inline R dv(R a,R b){return a/b;}
static inline R adl(R a,R b){return -((-a)-b);} static inline R mll(R a,R b){return -((-a)*b);} static inline R dvl(R a,R b){return -((-a)/b);}
struct V{R l,h;};
static V add(V a,V b){return{adl(a.l,b.l),ad(a.h,b.h)};} static V neg(V a){return{-a.h,-a.l};}
static V mul(V a,V b){return{std::min({mll(a.l,b.l),mll(a.l,b.h),mll(a.h,b.l),mll(a.h,b.h)}),std::max({ml(a.l,b.l),ml(a.l,b.h),ml(a.h,b.l),ml(a.h,b.h)})};}
static V sqr(V a){R m=std::max(std::fabs(a.l),std::fabs(a.h)),k=a.l>0?a.l:a.h<0?-a.h:0;return{mll(k,k),ml(m,m)};}
static V pt(R x){return{x,x};}
static V Lam; // lambda = 2/(3 sqrt 15) = sqrt(4/135)
static const R dh=0.24920000000000003,dl=0.13; // floats at or outside the proved bounds
// sign of 2 a f^3 - lb f^2 - 2P : upper value and lower value
static R cu(R f,R a,R lb,R P){return ad(ml(ml(f,f),ad(ml(ml(2,a),f),-lb)>0?ad(ml(ml(2,a),f),-lb):0),
   ad(ad(ml(ml(2,a),f),-lb)>0?0:-mll(mll(f,f),-ad(ml(ml(2,a),f),-lb)),-2*P));}
static R clo(R f,R a,R lb,R P){R k=adl(mll(mll(2,a),f),-lb);if(k<=0)return -1;return adl(mll(mll(f,f),k),-2*P);}
static R fdown(R a,R lb,R P){if(cu(1,a,lb,P)<=0)return 1;R x=0,y=1;for(int i=0;i<34;i++){R m=.5*(x+y);if(cu(m,a,lb,P)<=0)x=m;else y=m;}return x;}
static R fup(R a,R lb,R P){R x=0,y=1;for(int i=0;i<34;i++){R m=.5*(x+y);if(clo(m,a,lb,P)>=0)y=m;else x=m;}return y;}
struct Bx{R l[3],h[3];int dep;};
static bool pre(const Bx&x){ // relations between z0,q,b for a minimizer (Lemma 7), only d<=dh, d>=dl are used
  V pi={3.141592653589793,3.1415926535897936};R s135=std::sqrt(135.0);R s135l=std::nextafter(s135,0.0);
  R third=dvl(1,3);R Ml=adl(x.l[0],dl),Mh=ad(x.h[0],dh);R D=1;
  for(int i=0;i<30;i++){R c=adl(third,-ml(dh,D));R g=ml(dv(pi.h,s135l),ad(1,dv(ml(dh,std::sqrt(D)),c)));D=std::min(D,dv(g,Ml));}
  R Dm=dvl(dvl(4,9),Mh);if(Dm>D)return true;
  R c=adl(third,-ml(dh,D));
  R sl=adl(1,-std::sqrt(ad(1,-Dm)));if(sl>0){R A=mll(mll(mll(sl,sl),sl),adl(dvl(4,3),-sl));if(A>0&&x.l[2]>dv(ml(Lam.h,Dm),2*A))return true;}
  if(x.h[2]<dvl(2*mll(c,c),ml(Lam.h,D)))return true;
  R p=dvl(adl(adl(.5,-dh),-dv(1,mll(270,mll(c,c)))),ml(8,ml(Mh,Mh)));return ml(x.h[1],x.h[0])<p;}
static bool contradiction(const Bx&x,int n){
  V z={x.l[0],x.h[0]},P=mul({x.l[1],x.h[1]},z),b={x.l[2],x.h[2]},w={0,0},q={0,0},A={0,0},B={0,0},D={0,0};V h=pt(1.0/n),hh=pt(.5/n);V hl={Lam.l/2,Lam.h/2};
  for(int i=0;i<n;i++){V t=pt(double(i)/n),u=pt(double(i+1)/n);R v=double(n-i-1)/n;
    V Z={-dh,z.h},Q={std::max(0.0,add(pt(P.l),mul(h,add(pt(q.l),neg(mul(hh,pt(std::max(z.h,0.0))))))).l),P.h};if(Q.l>Q.h)Q.l=Q.h;
    V F={0,1};V t2=sqr(t),u2=sqr(u);
    for(int k=0;k<3;k++){V z2=sqr(Z);R lo=1,hi=0;
      for(int e=0;e<2;e++){R bb=e?b.h:b.l;V b2=sqr(pt(bb)),lb=mul(Lam,pt(bb));lo=std::min(lo,fdown(ad(ml(b2.h,u2.h),z2.h),lb.l,Q.l));}
      hi=k<2?1:fup(adl(mll(sqr(pt(b.l)).l,t2.l),z2.l),ml(Lam.h,b.h),Q.h);
      F={lo,std::max(lo,hi)};if(lo<=0)return false;
      Z.l=std::max(-dh,add(pt(z.l),mul(h,add(pt(w.l),neg(mul(hh,pt(dv(1,lo))))))).l);if(Z.l>Z.h)Z.l=Z.h;}
    V g={dvl(1,F.h),dv(1,F.l)},f2=sqr(F),G=mul(f2,Z);
    z=add(z,mul(h,add(w,neg(mul(hh,g)))));w=add(w,neg(mul(h,g)));P=add(P,mul(h,add(q,neg(mul(hh,G)))));q=add(q,neg(mul(h,G)));
    A=add(A,mul(mul(h,{t2.l,u2.h}),f2));B=add(B,mul(mul(h,sqr(Z)),f2));D=add(D,mul(h,F));
    if(z.h<-dh||P.h<0)return true;z.l=std::max(z.l,-dh);P.l=std::max(P.l,0.0);q.h=std::min(q.h,0.0);w.h=std::min(w.h,0.0);
    R Dm=ad(D.h,v);if(mll(b.l,A.l)>ml(hl.h,Dm))return true;if(B.l>ml(b.h,ml(hl.h,Dm)))return true;
    if(v>0){V vv=pt(v);w.l=std::max(w.l,mul(add(add(pt(mll(v,v)/2),pt(-dh)),pt(-z.h)),{dvl(1,v),dv(1,v)}).l);
      q.l=std::max(q.l,-ad(dv(P.h,v),ml(dh,v)/2));q.h=std::min(q.h,ad(ml(std::max(z.h,0.0),v)/2,-dvl(P.l,v)));if(w.l>w.h||q.l>q.h)return true;}
  }
  if(z.l>-dl||P.l>0)return true;if(ml(b.h,A.h)<mll(hl.l,D.l))return true;if(B.h<mll(b.l,mll(hl.l,D.l)))return true;return false;}
int main(int c,char**v){int s=atoi(v[1]),N=atoi(v[2]);fesetround(FE_UPWARD);
  volatile R four=4,h135=135;Lam.h=std::sqrt(four/h135);Lam.l=std::nextafter(std::nextafter(std::nextafter(Lam.h,0.0),0.0),0.0);
  const R C[3]={.26693926,.34958235,.37270626},rad=.00499;std::vector<Bx> st;long lf=0,in=0,steps=0;
  R lo=.25,hi=1.05;R a=lo+(hi-lo)*s/N,b=s+1==N?hi:lo+(hi-lo)*(s+1)/N;st.push_back({{s?a:lo,0,.14},{b,.5,3.1},0});
  while(!st.empty()){Bx x=st.back();st.pop_back();if(x.dep>70||lf>3000000){printf("FAIL stuck z0 %g q %g b %g\n",x.l[0],x.l[1],x.l[2]);return 1;}
    if(pre(x)){lf++;continue;}bool ins=true;for(int j=0;j<3;j++)ins=ins&&x.l[j]>C[j]-rad&&x.h[j]<C[j]+rad;if(ins){in++;continue;}
    R sc[3]={1,.7,.35/x.h[2]},wd=0;int k=0;for(int j=0;j<3;j++){R q=(x.h[j]-x.l[j])*sc[j];if(q>wd){wd=q;k=j;}}
    int n=16;while(n<2/wd&&n<4096)n*=2;steps+=n;if(contradiction(x,n)){lf++;continue;}
    R m=.5*(x.l[k]+x.h[k]);Bx p=x,r=x;p.h[k]=m;r.l[k]=m;p.dep=r.dep=x.dep+1;st.push_back(p);st.push_back(r);}
  printf("slice %d of %d: everything outside the cube excluded, %ld leaves, %ld inside, %ld steps\n",s,N,lf,in,steps);return 0;}
