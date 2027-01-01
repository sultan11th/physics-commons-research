// fullRSB state-following functional on a fixed plateau grid, value and gradient.
// D[0]>...>D[K-1]>0, x[0]<=...<=x[K-1]. mode 0: jamming limit (G=1 at D=0, f=-h_-^2/2). mode 1: finite pressure (x=1 below D[K-1]).
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double lT(double x){ if(x>0) return log1p(-0.5*erfc(x)); if(x>-5) return log(0.5*erfc(-x)); double y=x*x; return -y-log(-2*x*sqrt(M_PI))+log1p(-0.5/y+0.75/(y*y)-1.875/(y*y*y)+6.5625/(y*y*y*y));}
static void grid(int N,double hs,double um,double c,V&h){ // h=c*sinh(u)
  h.resize(N); double U=asinh(um/c); (void)hs; for(int i=0;i<N;i++) h[i]=c*sinh(-U+2*U*i/(N-1)); }
struct Sp{ // cubic spline, natural-free (finite difference slopes, 4th order Hermite on uniform u)
  int N;double c,U,du;const double*f;V s;
  Sp(int N,double c,double um,const double*f):N(N),c(c),f(f),s(N){U=asinh(um/c);du=2*U/(N-1);
    for(int i=0;i<N;i++){ if(i>=2&&i<N-2) s[i]=(8*(f[i+1]-f[i-1])-(f[i+2]-f[i-2]))/12; else if(i<2) s[i]=(-3*f[i]+4*f[i+1]-f[i+2])/2; else s[i]=(3*f[i]-4*f[i-1]+f[i-2])/2; }}
  double operator()(double h)const{ double t=(asinh(h/c)+U)/du; if(t>=N-1) return f[N-1]; int i=t<0?0:(int)t; if(i>N-2)i=N-2; double r=t-i;
    double a=f[i],b=f[i+1],p=s[i],q=s[i+1],d=b-a; return a+r*(p+r*(3*d-2*p-q+r*(p+q-2*d)));}
};
extern "C" double frsb(int mode,int K,const double*D,const double*x,double pg,double eta,double Dr,double gam,int N,double um,double c,int nq,const double*zq,const double*wq,int nz,const double*z2,const double*wz,
   double*gx,double*out,double*Rep){
  V h; grid(N,0,um,c,h); V G(K+1),r(N); vector<V> F(K+1,V(N)),Et(K,V(N)); 
  // innermost
  double d=D[K-1]; 
  if(mode==0){double m=x[K-1],cc=1+m*d; G[K]=1;
    for(int i=0;i<N;i++){double a=lT(h[i]/sqrt(2*d)),b=-m*h[i]*h[i]/(2*cc)-0.5*log(cc)+lT(-h[i]/sqrt(2*d*cc)),M=max(a,b); double Z=exp(a-M)+exp(b-M); if(h[i]>0) F[K-1][i]=log1p(-0.5*erfc(h[i]/sqrt(2*d))+exp(b))/m; else F[K-1][i]=(M+log(Z))/m;
      // tilted mean of f=-h^2/2 on negative side: second moment
      double mu=h[i]/cc,s2=d/cc,al=-mu/sqrt(s2); double ph=exp(-al*al/2)/sqrt(2*M_PI),Ph=0.5*erfc(-al/sqrt(2)); // X<0: z<al
      double m2=Ph>1e-280? (mu*mu+s2)-(2*mu*sqrt(s2)+s2*al)*ph/Ph : 0; Et[K-1][i]=-0.5*m2*exp(b-M)/Z; }
    G[K-1]=1+m*d;
  } else { for(int i=0;i<N;i++) F[K-1][i]=lT(h[i]/sqrt(2*d)); G[K]=0; G[K-1]=d; }
  for(int l=K-2;l>=0;l--){ double dd=D[l]-D[l+1],m=x[l],sd=sqrt(dd); Sp sp(N,c,um,F[l+1].data()); G[l]=G[l+1]+m*dd;
    double cc=G[l]/G[l+1]; // tilt: shift mean toward expected, h/cc for h<0
    for(int i=0;i<N;i++){ double mu=h[i]<0?h[i]/cc:h[i]; double M=-1e300; static thread_local double e[4096],fv[4096];
      for(int q=0;q<nq;q++){double y=mu+sd*zq[q]; fv[q]=sp(y); double t=(y-h[i])/sd; e[q]=m*fv[q]-t*t/2+zq[q]*zq[q]/2; if(e[q]>M)M=e[q];}
      double Z=0,A=0; for(int q=0;q<nq;q++){double w=wq[q]*exp(e[q]-M); Z+=w;A+=w*fv[q];}
      Et[l][i]=A/Z; if(h[i]<0) F[l][i]= m>1e-9? (M+log(Z))/m : A/Z; else { double fm=-1e300; for(int q=0;q<nq;q++) fm=max(fm,fv[q]); double t=0; for(int q=0;q<nq;q++) t+=wq[q]*(m>1e-12?expm1(m*(fv[q]-fm))/m:fv[q]-fm); F[l][i]=fm+(m>1e-12?log1p(m*t)/m:t);} } }
  // entropic
  double S=0; V ge(K,0.); double lim=mode==0?K-1:K-2; if(mode==1) S+=0.5*log(D[K-1]);
  // dS/dG_l accumulations: S=(2Dr-D0)/(2G0)+sum log(G_l/G_{l+1})/(2x_l)
  V dG(K+1,0.); S+=(2*Dr-D[0])/(2*G[0]); dG[0]-=(2*Dr-D[0])/(2*G[0]*G[0]);
  for(int l=0;l<=lim;l++){ double dn=l==K-1?0:D[l+1],dd=D[l]-dn,m=x[l],rr=m*dd/G[l+1]; double L=rr>1e-9?log1p(rr)/m:dd/G[l+1]; S+=L/2;
    // explicit derivs treating G_l=G_{l+1}+m dd
    double dm= rr>1e-4? (dd/(G[l])-L)/m : -dd*dd/(2*G[l+1]*G[l+1])*(1-4*rr/3); ge[l]+=dm/2; dG[l+1]+=(rr>1e-9?(1/G[l]-1/G[l+1])/m:-dd/(G[l+1]*G[l+1]))/2; }
  double acc=0; for(int l=0;l<=lim;l++){ acc+=dG[l]; ge[l]+=acc*(D[l]-(l==K-1?0:D[l+1])); }
  // forward density on grid in h: P0(h)=E_zeta e^{h'}Theta, h'=h+eta-D0/2
  double U=asinh(um/c),du=2*U/(N-1); V W(N); for(int i=0;i<N;i++){W[i]=du*c*cosh(-U+i*du)*((i==0||i==N-1)?0.5:1);}
  V P(N),LP(N); for(int i=0;i<N;i++){double hp=h[i]+eta-D[0]/2,M=-1e300; static thread_local double a[256]; for(int q=0;q<nz;q++){double dd=2*Dr-D[0]+gam*gam*z2[q]; a[q]=log(wz[q])+lT((hp+dd/2)/sqrt(2*dd)); M=max(M,a[q]);}
    double t=0; for(int q=0;q<nz;q++) t+=exp(a[q]-M); LP[i]=hp+M+log(t); P[i]=exp(LP[i]);}
  double T=0,Te=0; for(int i=0;i<N;i++) T+=W[i]*P[i]*F[0][i]; S+=pg/2*T;
  // derivative wrt eta and Dr, gamma^2 through f0'
  {Sp sp(N,c,um,F[0].data()); V fp(N); for(int i=0;i<N;i++) fp[i]=sp.s[i]/du/(c*cosh(-U+i*du)); for(int i=0;i<N;i++) Te-=W[i]*P[i]*fp[i];
   double A=0,B=0,Kk=0; for(int q=0;q<nz;q++){double v=gam*gam*z2[q],mm=Dr-eta+v/2,s2=v+2*Dr-D[0],t=0; for(int i=0;i<N;i++) t+=W[i]*exp(-(h[i]-mm)*(h[i]-mm)/(2*s2))/sqrt(2*M_PI*s2)*fp[i]; A+=wz[q]*t;B+=wz[q]*z2[q]*t;}
   out[0]=pg/2*Te; out[1]=1/G[0]-pg/2*A; out[2]=-pg/4*B; out[3]=G[0]; (void)Kk; }
  // gradient wrt x, and replicon at plateaus
  V A(N); for(int i=0;i<N;i++) A[i]=W[i]*P[i]; // adjoint weights (density times quadrature weight), propagated by the exact transpose of the backward step
  for(int l=0;l<K;l++){ if(l<=lim){ double t=0; for(int i=0;i<N;i++) t+=A[i]*(Et[l][i]-F[l][i]); ge[l]+= x[l]>1e-12? pg/2*t/x[l] : 0; }
    if(Rep){Sp sp(N,c,um,F[l].data()); V fp(N); for(int i=0;i<N;i++) fp[i]=sp.s[i]/du/(c*cosh(-U+i*du)); Sp s2(N,c,um,fp.data()); double e=0; for(int i=0;i<N;i++){double f2=s2.s[i]/du/(c*cosh(-U+i*du)); e+=A[i]*f2*f2;} Rep[l]=1-pg/2*G[l]*G[l]*e; double e1=0; for(int i=0;i<N;i++) e1+=A[i]*fp[i]*fp[i]; Rep[K+l]=pg/2*e1;}
    if(l<K-1){ double dd=D[l]-D[l+1],m=x[l],sd=sqrt(dd),cc=G[l]/G[l+1]; Sp sp(N,c,um,F[l+1].data()); V af(N,0.),as(N,0.);
      for(int i=0;i<N;i++){ if(fabs(A[i])<1e-22) continue; double mu=h[i]<0?h[i]/cc:h[i],M=-1e300; static thread_local double e[4096],tv[4096];
        for(int q=0;q<nq;q++){double y=mu+sd*zq[q],tt=(y-h[i])/sd; tv[q]=(asinh(y/c)+U)/du; e[q]=m*sp(y)-tt*tt/2+zq[q]*zq[q]/2; if(e[q]>M)M=e[q];}
        double Z=0; for(int q=0;q<nq;q++){e[q]=wq[q]*exp(e[q]-M);Z+=e[q];}
        for(int q=0;q<nq;q++){double w=A[i]*e[q]/Z,t=tv[q]; if(t>=N-1){af[N-1]+=w;continue;} int j=t<0?0:(int)t; if(j>N-2)j=N-2; double r=t-j,r2=r*r,r3=r2*r;
          af[j]+=w*(1-3*r2+2*r3); af[j+1]+=w*(3*r2-2*r3); as[j]+=w*(r-2*r2+r3); as[j+1]+=w*(r3-r2);} }
      for(int i=0;i<N;i++){ double v=as[i]; if(i>=2&&i<N-2){af[i+1]+=8*v/12;af[i-1]-=8*v/12;af[i+2]-=v/12;af[i-2]+=v/12;} else if(i<2){af[i]-=1.5*v;af[i+1]+=2*v;af[i+2]-=.5*v;} else {af[i]+=1.5*v;af[i-1]-=2*v;af[i-2]+=.5*v;} }
      A=af; } }
  for(int l=0;l<K;l++) gx[l]=l<=lim?ge[l]:0;
  return S;
}
