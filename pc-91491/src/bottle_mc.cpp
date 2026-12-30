// Monte Carlo of the full bottle: exact harmonic orbit flow + isotropic direction kicks (Strang).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <chrono>
int main(int c,char**v){double m=atof(v[1]),eta=atof(v[2]);long N=atol(v[3]);int seed=atoi(v[4]);double tmax=atof(v[5]);
 const double pi=M_PI,q=log(m),h=q/(2*pi*m),b=h*sqrt(m-1),t0=6;std::mt19937_64 g(seed);std::normal_distribution<double> n;std::uniform_real_distribution<double> U;
 auto st=std::chrono::steady_clock::now();long done=0,k=0;double S=0,S2=0,A=0;
 for(;done<N;done++){ if(std::chrono::duration<double>(std::chrono::steady_clock::now()-st).count()>tmax)break;
  double y=U(g),ph=2*pi*U(g),a=sqrt(1/(y*y)-1),X=a*sin(ph),mu=y*a*cos(ph),t=0; if(fabs(X)*h>=b){X=0;mu=sqrt(1-y*y);}
  bool out=false;
  auto flow=[&](double dt){double B=1+X*X,yy=sqrt(fmax(1-mu*mu,1e-300)/B);double f=yy*dt/h,cs=cos(f),sn=sin(f);
    // X'' = -yy^2 X (time in units h), X'=mu
    double sf=f<1e-8?dt/h:sn/yy; double Xn=X*cs+mu*sf,mn=mu*cs-yy*X*sn; bool ex=fabs(Xn)*h>=b;
    if(!ex&&yy*yy*m<=1&&mu*mn<0)ex=true; // turned beyond the throat
    X=Xn;mu=mn;if(ex)out=true;};
  while(!out){double B=1+X*X,yy=sqrt(fmax(1-mu*mu,1e-300)/B),dt=eta*h*fmin(sqrt(B),1/yy);
    flow(dt/2);t+=dt/2;if(out)break;
    double s=sqrt(fmax(0.,1-mu*mu)),g1=n(g)*sqrt(dt),g2=n(g)*sqrt(dt),r=sqrt(g1*g1+g2*g2),sr=r>1e-12?sin(r)/r:1;
    mu=mu*cos(r)+s*g1*sr; if(mu>1)mu=1;if(mu<-1)mu=-1;
    flow(dt/2);t+=dt/2;}
  A+=t;if(t>t0){k++;S+=t-t0;S2+=(t-t0)*(t-t0);}}
 printf("%g %g %ld %ld %.8g %.8g %.8g\n",m,eta,done,k,A,S,S2);}
