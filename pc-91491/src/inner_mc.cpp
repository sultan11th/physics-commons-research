// Inner cycles of the full parabolic bottle. Start at the midplane with |u| = a*sqrt(ell), stop at loss or at the first
// midplane crossing with |u| >= R*sqrt(ell). Output: samples, losses, and the sums of Z, Z^2, Z over lost
// paths, and t, where t is the elapsed time and Z = t + 2 log|u| for survivors, Z = t for lost paths.
// Splitting: exact scattering-free orbit flow, isotropic rotation of the direction by Gaussian tangent vectors.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <chrono>
int main(int c,char**v){double m=atof(v[1]),eta=atof(v[2]),a0=atof(v[3]),R0=atof(v[4]);int seed=atoi(v[5]);double tmax=atof(v[6]);
 const double q=log(m),h=q/(2*M_PI*m),ell=M_PI*h,Xb=sqrt(m-1),R=R0*sqrt(ell);
 std::mt19937_64 g(seed);std::normal_distribution<double> n;auto st=std::chrono::steady_clock::now();
 long done=0,lost=0;double S=0,S2=0,SL=0,ST=0;
 while(std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count()<tmax){
  double X=0,s=a0*sqrt(ell),mu=sqrt(1-s*s);bool out=false,end=false;double t=0,Y=0; // s=sin(pitch)
  while(!out&&!end){double B=1+X*X,y=s/sqrt(B),dt=eta*h*fmin(sqrt(B),1/y);
   for(int half=0;half<2&&!out&&!end;half++){B=1+X*X;y=s/sqrt(B);double f=y*dt/2/h,cs=cos(f),sn=sin(f),X1=X*cs+mu*(f<1e-9?dt/2/h:sn/y),mu1=mu*cs-y*X*sn;
    if(fabs(X1)>=Xb||(mu*mu1<0&&y*y*m<=1)){out=true;break;}
    if(X*X1<0||(X1==0)){if(y>=R){end=true;Y=2*log(y);break;}}
    t+=dt/2;X=X1;mu=mu1;s=y*sqrt(1+X*X);if(s>1)s=1;
    if(half==0){double g1=n(g)*sqrt(dt),g2=n(g)*sqrt(dt),r=sqrt(g1*g1+g2*g2),sr=r>1e-12?sin(r)/r:1,cr=cos(r);
     // tangent frame: e1 along increasing mu, e2 azimuthal
     double mu2=mu*cr+s*g1*sr,p1=s*cr-mu*g1*sr,p2=g2*sr;mu=mu2;s=sqrt(p1*p1+p2*p2);}
   }}
  done++;Y+=t;S+=Y;S2+=Y*Y;ST+=t;if(out){lost++;SL+=t;}}
 printf("%g %g %g %g %ld %ld %.10g %.10g %.10g %.10g\n",m,eta,a0,R0,done,lost,S,S2,SL,ST);}
