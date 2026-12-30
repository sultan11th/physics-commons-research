// PROBE ONLY: plain double intervals, no directed rounding. tr(G)<1 on the relaxed set, side 12 shortest, r14<=r23.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <vector>
#include <ctime>
using namespace std; typedef double D;
struct I{D l,h; I(D a=0):l(a),h(a){} I(D a,D b):l(a),h(b){}};
I operator+(I a,I b){return I(a.l+b.l,a.h+b.h);} I operator-(I a,I b){return I(a.l-b.h,a.h-b.l);}
I operator*(I a,I b){D p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return I(min(min(p,q),min(r,s)),max(max(p,q),max(r,s)));}
I operator/(I a,I b){ if(b.l<=0) return I(-1e300,1e300); return a*I(1/b.h,1/b.l);}
I sq(I a){D p=a.l*a.l,q=a.h*a.h;return I(a.l<=0&&a.h>=0?0:min(p,q),max(p,q));}
I pw(I a,I s){ // a>=0
  I L(a.l>0?log(a.l):-1e300,a.h>0?log(a.h):-1e300);I m=L*s;return I(a.l>0?exp(m.l):0,exp(m.h));}
I cap(I a,I b){return I(max(a.l,b.l),min(a.h,b.h));}
I ac(I c){return I(acos(min(1.,max(-1.,c.h))),acos(min(1.,max(-1.,c.l))));}
I Sin(I t){D a=sin(t.l),b=sin(t.h);D lo=min(a,b),hi=max(a,b);if(t.l<=M_PI/2&&t.h>=M_PI/2)hi=1;return I(lo,hi);} // t in [0,pi]
I Cos(I t){return I(cos(t.h),cos(t.l));}
// 0 = excluded, 1 = proved tr<1, 2 = undecided
int test(I*b,D&T){ I e=b[0],x=b[1],y=b[2],z=b[3],s=b[4]; I one(1);
  I r13=one+e*x,r24=one+e*y,r14=one-e*z; if(r14.h<=0)return 0; r14.l=max(r14.l,max(e.l,1e-9)); if(r14.l>r14.h)return 0; z.h=min(z.h,e.l>0?(1-e.l)/e.l:1.);if(z.l>z.h)return 0;
  I sm=s-one, ms1=I(0)-s-one;
  I h13=s*x*pw(I(1,r13.h),ms1),h24=s*y*pw(I(1,r24.h),ms1),h14=s*z*pw(I(r14.l,1),ms1);
  I ms=I(0)-s; bool big=e.l>0.02;
  if(big){h13=cap(h13,(one-pw(r13,ms))/e);h24=cap(h24,(one-pw(r24,ms))/e);h14=cap(h14,(pw(r14,ms)-one)/e);}
  // r14<=r23 : h14^2>=h13 h24
  if(sq(h14).h<(h13*h24).l) return 0;
  // side 12 shortest
  if(e.l>r14.h) return 0;
  I H=h13*h24/h14; H.h=min(H.h,h14.h); H.l=max(H.l,0.); I is=I(1/s.h,1/s.l);
  I t=H*is*pw(I(1,1+e.h*H.h),I(0)-is-one); if(big)t=cap(t,(one-pw(one+e*H,I(0)-is))/e); t.h=min(t.h,min(1.,z.h)); if(t.l>t.h)return 0;
  I r23=one-e*t; r23.l=max(r23.l,max(e.l,1e-9)); if(r23.l>r23.h)return 0;
  // w34=w13w24/w12 = e^2 h13 h24 e^s/(1-e^s)
  I es=pw(e,s); I om=one-es; I r34;
  if(om.l<=1e-6) r34=I(0.3,1); else {I w34=sq(e)*h13*h24*es/om; r34=pw(one+w34,I(0)-is);}
  r34=cap(r34,I(e.l,1)); if(r34.l>r34.h)return 0;
  I c13=(((x+t)*(r13+r23))+e)/(I(2)*r13); I c14=(e-(z+y)*(r14+r24))/(I(2)*r14);
  if(c13.l>=1||c14.h<=-1)return 0;
  I c34=(sq(r13)+sq(r14)-sq(r34))/(I(2)*r13*r14); if(c34.l>=1)return 0;
  I th=ac(c13),ph=ac(c34),ts=ac(c14); I sum=cap(th+ph,ts); if(sum.l>sum.h)return 0;
  th=cap(th,sum-ph); ph=cap(ph,sum-th); if(th.l>th.h||ph.l>ph.h)return 0; th.l=max(th.l,0.);ph.l=max(ph.l,0.); if(sum.h>M_PI)sum.h=M_PI;
  I a3=I(.5)*r14*Sin(sum),a4=I(.5)*r13*Sin(th),A2=I(.5)*r13*r14*Sin(ph);
  if(a3.l<=0||a4.l<=0||A2.l<=0)return 2;
  I A1=cap(A2+e*(a4-a3), I(0,1e9)); // also direct area of 234
  if(A1.l<=0)return 2;
  I ex=Cos(th),ey=I(0)-Sin(th); I q3x=r13,q4x=r14*Cos(ph),q4y=r14*Sin(ph),q2x=e*ex,q2y=e*ey;
  // Mhat
  I mxx=a3*sq(q3x)-a4*sq(q4x)-A2*e*sq(ex), mxy=I(0)-a4*q4x*q4y-A2*e*ex*ey, myy=I(0)-a4*sq(q4y)-A2*e*sq(ey);
  I det=I(4)*A1*A2*a3*a4, dt2=sq(det);
  I dd[6]={A1*A2*om*is,a3*a4*sq(r34)*(I(max(0.,1-pow(r34.h,s.l)),1-pow(r34.l,s.h)))*is,A1*a3*sq(r13)*x*pw(I(1,r13.h),sm),A2*a4*sq(r24)*y*pw(I(1,r24.h),sm),
           A1*a4*sq(r14)*z*pw(I(r14.l,1),sm),A2*a3*sq(r23)*t*pw(I(r23.l,1),sm)};
  if(big){I c=is/e;I p;
   p=A1*a3*sq(r13)*(pw(r13,s)-one)*c;dd[2]=cap(dd[2],p);p=A2*a4*sq(r24)*(pw(r24,s)-one)*c;dd[3]=cap(dd[3],p);
   p=A1*a4*sq(r14)*(one-pw(r14,s))*c;dd[4]=cap(dd[4],p);p=A2*a3*sq(r23)*(one-pw(r23,s))*c;dd[5]=cap(dd[5],p);}
  I nx[6]={q2x,q3x+q4x,q3x,q2x+q4x,q4x,q2x+q3x},ny[6]={q2y,q4y,I(0),q2y+q4y,q4y,q2y};
  D W=0,cx=0,cy=0;for(int k=0;k<6;k++){D w=(dd[k].l+dd[k].h)/2;W+=w;cx+=w*(nx[k].l+nx[k].h)/2;cy+=w*(ny[k].l+ny[k].h)/2;}cx/=W;cy/=W;
  D S=0;for(int k=0;k<6;k++){I u=nx[k]-I(cx),v=ny[k]-I(cy);I p=myy*u-mxy*v,q=mxx*v-mxy*u;S+=(dd[k]*(sq(p)+sq(q))).h;}
  S/=dt2.l;T=S;return S<1?1:2;}
int main(int c,char**v){D e0=atof(v[1]),e1=atof(v[2]),lim=atof(v[3]);struct B{I b[5];int d;};vector<B>st;B r;r.b[0]=I(e0,e1);r.b[1]=r.b[2]=r.b[3]=I(0,1);r.b[4]=I(2,4);r.d=0;st.push_back(r);
 long n=0,ex=0,pr=0;D vol=0;int md=0;D sc[5]={1,1,1,1,.15};clock_t t0=clock();
 while(!st.empty()){B b=st.back();st.pop_back();n++;D T;int k=test(b.b,T);md=max(md,b.d);
  if(k<2){vol+=pow(.5,b.d);k?pr++:ex++;}else{int j=0;D w=-1;for(int i=0;i<5;i++){D q=(b.b[i].h-b.b[i].l)*sc[i];if(q>w)w=q,j=i;}
   D m=(b.b[j].l+b.b[j].h)/2;B p=b;p.d++;p.b[j].h=m;st.push_back(p);p=b;p.d++;p.b[j].l=m;st.push_back(p);}
  if(!(n&4095)&&(D)(clock()-t0)/CLOCKS_PER_SEC>lim){break;}}
 B z=st.empty()?r:st.back();
 printf("eps[%g,%g] %s boxes %ld excluded %ld proved %ld maxdepth %d volume_done %.6f time %.1f\n",e0,e1,st.empty()?"COMPLETE":"STOPPED",n,ex,pr,md,vol,(D)(clock()-t0)/CLOCKS_PER_SEC);
 if(!st.empty())printf("   stopped at e %.4f x %.4f y %.4f z %.4f s %.4f\n",z.b[0].l,z.b[1].l,z.b[2].l,z.b[3].l,z.b[4].l);}
