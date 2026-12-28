// Search for an exclusion tree. Plain doubles with a small slack. The result is only a certificate proposal:
// verify.py re-checks every leaf with outward rounding.
// Build: g++ -O2 -o gen gen.cpp   Run: ./gen 60 2 .005 .005 .005 ../exclusion_tree.txt
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <string>
#include <algorithm>
#include <ctime>
using namespace std;
const double lam=2/(3*sqrt(15.)),DH=0.2492,DL=0.13,PI=acos(-1.);
const double LO[3]={0.25,0,0.14},HI[3]={1.05,0.5,3.1};
double RC[3]={.26693926,.34958235,.37270626},RR[3]={.005,.005,.005};
static inline double root(double a,double lb,double P){ // unique positive root of 2a f^3-lb f^2-2P, capped at 1
  if(2*a-lb-2*P<=0)return 1;double f=1;for(int i=0;i<80;i++){double s=((2*a*f-lb)*f*f-2*P)/((6*a*f-2*lb)*f);f-=s;if(s<1e-14*f)break;}return f;}
struct Bx{double l[3],h[3];int dep;};
long why[12];long steps=0;
bool apriori(const Bx&x){double zl=x.l[0],zh=x.h[0],Dh=1;double Ml=zl+DL,Mh=zh+DH;if(Mh<.5)return true;
  for(int i=0;i<30;i++)Dh=min(Dh,PI/sqrt(135.)*(1+DH*sqrt(Dh)/(1./3-DH*Dh))/Ml);
  double Dl=4./9/Mh;if(Dl>Dh)return true;double c=1./3-DH*Dh;
  double s=1-sqrt(1-Dl);if(x.l[2]>lam*Dl/2/(s*s*s*(4./3-s)))return true;
  if(x.h[2]<2*c*c/(lam*Dh))return true;
  double p=(0.5-DH-1/(270*c*c))/(8*Mh*Mh);if(x.h[1]*zh<p)return true;return false;}
bool excl(const Bx&x,int n){
  const double e=1e-11;double zl=x.l[0],zh=x.h[0],Pl=x.l[1]*zl,Ph=x.h[1]*zh,bl=x.l[2],bh=x.h[2],wl=0,wh=0,ql=0,qh=0,Al=0,Ah=0,Bl=0,Bh=0,Dl=0,Dh=0,h=1.0/n;
  for(int i=0;i<n;i++){steps++;double t=i*h,u=(i+1)*h,v=1-u;
    double zm=max(zh*zh,DH*DH);if(zl>0&&zh>DH)zm=zh*zh;
    double f0=min(1.,min(lam*bl/2/(bl*bl*u*u+zm),lam*bh/2/(bh*bh*u*u+zm)));
    double Pr=max(0.,Pl+h*(min(ql,0.)-h/2*max(zh,0.))),Zr=0,fl=f0;
    for(int k=0;k<2;k++){Zr=max(-DH,zl+h*(min(wl,0.)-h/2/fl));zm=max(zh*zh,Zr*Zr);
      fl=min(root(bl*bl*u*u+zm,lam*bl,Pr),root(bh*bh*u*u+zm,lam*bh,Pr));}
    double zn=Zr>0?Zr*Zr:zh<0?zh*zh:0;
    double r1=root(bl*bl*t*t+zn,lam*bl,Ph),r2=root(bh*bh*t*t+zn,lam*bh,Ph),fh;
    if(4*t*t*r2*bh<=lam)fh=r2;else if(4*t*t*r1*bl>=lam)fh=r1;else fh=root(bl*bl*t*t+zn,lam*bh,Ph);
    double Gl=Zr>=0?fl*fl*Zr:fh*fh*Zr,Gh=zh>=0?fh*fh*zh:fl*fl*zh;
    zl+=h*(wl-h/2/fl);zh+=h*(wh-h/2/fh);wl-=h/fl;wh-=h/fh;
    Pl+=h*(ql-h/2*Gh);Ph+=h*(qh-h/2*Gl);ql-=h*Gh;qh-=h*Gl;
    double c=h*(t*t+t*u+u*u)/3;Al+=c*fl*fl;Ah+=c*fh*fh;Bl+=h*zn*fl*fl;Bh+=h*zm*fh*fh;Dl+=h*fl;Dh+=h*fh;
    // facts about minimizers
    zl=max(zl,-DH);Pl=max(Pl,0.);qh=min(qh,0.);
    if(zh<-DH-e){why[1]++;return true;}
    if(Ph<-e){why[0]++;return true;}
    double Dm=Dh+v;
    if(bl*Al>lam/2*Dm+e){why[2]++;return true;}
    if(Bl>bh*lam/2*Dm+e){why[3]++;return true;}
    if(i<n-1){
      wl=max(wl,(v*v/2-DH-zh)/v);ql=max(ql,-Ph/v-DH/2*v);qh=min(qh,max(zh,0.)*v/2-Pl/v);
      if(wl>wh+e/v){why[1]++;return true;}
      if(ql>qh+e/v){why[5]++;return true;}
    }
  }
  if(zl>-DL+e){why[4]++;return true;} if(Pl>e){why[5]++;return true;}
  if(bh*Ah<lam/2*Dl-e){why[6]++;return true;} if(Bh<bl*lam/2*Dl-e){why[7]++;return true;}
  return false;}
string out;long tested=0,leaves=0,ap=0,in=0,cost=0;int maxd=0;double tl;clock_t t0;bool bad=false;double K;
void go(const Bx&x){
  if(bad)return;if(double(clock()-t0)/CLOCKS_PER_SEC>tl||x.dep>60){bad=true;printf("stuck z0[%g,%g] q[%g,%g] b[%g,%g] dep %d\n",x.l[0],x.h[0],x.l[1],x.h[1],x.l[2],x.h[2],x.dep);return;}
  maxd=max(maxd,x.dep);
  if(apriori(x)){ap++;out+='A';return;}
  bool ins=true;for(int j=0;j<3;j++)if(x.l[j]<RC[j]-RR[j]||x.h[j]>RC[j]+RR[j])ins=false;if(ins){in++;out+='I';return;}
  double sc[3]={1,.7,.35/x.h[2]};double wd=0;int k=0;for(int j=0;j<3;j++){double s=(x.h[j]-x.l[j])*sc[j];if(s>wd){wd=s;k=j;}}

  int lev=0;while((16<<lev)<K/wd&&lev<6)lev++;
  tested++;
  if(excl(x,16<<lev)){while(lev>0&&excl(x,16<<(lev-1)))lev--;leaves++;cost+=16<<lev;out+=char('0'+lev);return;}
  Bx a=x,b=x;double m=.5*(x.l[k]+x.h[k]);
  a.h[k]=m;b.l[k]=m;a.dep=b.dep=x.dep+1;out+=char('x'+k);go(a);go(b);}
int main(int c,char**v){tl=atof(v[1]);K=atof(v[2]);for(int j=0;j<3;j++)RR[j]=atof(v[3+j]);t0=clock();
  Bx x;for(int j=0;j<3;j++){x.l[j]=LO[j];x.h[j]=HI[j];}x.dep=0;go(x);
  printf("bad=%d tested=%ld leaves=%ld apriori=%ld inside=%ld maxdepth=%d leafsteps=%ld time=%.1f\n",bad,tested,leaves,ap,in,maxd,cost,double(clock()-t0)/CLOCKS_PER_SEC);
  for(int i=0;i<8;i++)printf("%ld ",why[i]);puts("");
  if(!bad&&c>6){FILE*f=fopen(v[6],"w");fputs(out.c_str(),f);fclose(f);}}
