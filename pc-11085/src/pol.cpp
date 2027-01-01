// discrete-time policy certificate for the jamming dual: energies V_l, slopes, total energy
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double ph(double u){return exp(-u*u/2)/sqrt(2*M_PI);} static double Ph(double u){return 0.5*erfc(-u/M_SQRT2);}
// D[0..L-1] (D_L=0), b[0..L-1], s[0..L-1]; out: V[0..L-1], slope[0..L] (slope[l]: E m_l'(X_l)^2 for l<L, slope[L]=mass(X_end<0)), out tot=E N^2
extern "C" void pol(int L,const double*D,const double*b,const double*s,double pg,double eta,double Dr,double gam,int nz,const double*z2,const double*wz,double A,double B,double H,double*Vo,double*So,double*tot){
  int N=(int)round((A+B)/H)+1; V x(N); for(int i=0;i<N;i++) x[i]=-A+i*H;
  vector<V> m(L+1,V(N)),mp(L+1,V(N)),VV(L,V(N)),Z(L,V(N)),BB(L,V(N)); V q(N),q2(N);
  for(int l=L-1;l>=0;l--){ double d=D[l]-(l<L-1?D[l+1]:0),sd=sqrt(d);
    for(int i=0;i<N;i++){ double u=x[i]/s[l],be=b[l]*(s[l]*ph(u)-x[i]*Ph(-u)),bp=-b[l]*Ph(-u),z=x[i]+be; Z[l][i]=z;BB[l][i]=be; double e1,e2,ep,eq;
      if(l==L-1){ double t=z/sd; e1=z*Ph(-t)-sd*ph(t); e2=(z*z+d)*Ph(-t)-z*sd*ph(t); ep=Ph(-t); eq=e2; }
      else { int j0=max(0,(int)ceil((z-8*sd+A)/H)),j1=min(N-1,(int)floor((z+8*sd+A)/H)); e1=e2=ep=eq=0; double c=H/sd/sqrt(2*M_PI);
        double t0=(x[j0]-z)/sd,dt=H/sd,g=exp(-t0*t0/2),r=exp(-t0*dt-dt*dt/2),rr=exp(-dt*dt); for(int j=j0;j<=j1;j++){ double w=c*g; g*=r; r*=rr; double a=m[l+1][j]; e1+=w*a;e2+=w*a*a;ep+=w*mp[l+1][j];eq+=w*q[j]; } }
      m[l][i]=e1-be; mp[l][i]=-bp+(1+bp)*ep; VV[l][i]=max(0.,e2-e1*e1); q2[i]=eq-2*be*e1+be*be; }
    q=q2; }
  V w(N); double tt=0; for(int i=0;i<N;i++){ double hp=x[i]+eta-D[0]/2,t=0; for(int k=0;k<nz;k++){double v=2*Dr-D[0]+gam*gam*z2[k]; t+=wz[k]*Ph((hp+v/2)/sqrt(v));} w[i]=H*exp(hp)*t*pg/2; tt+=w[i]*q[i]; } *tot=tt;
  for(int l=0;l<L;l++){ double a=0,c0=0; for(int i=0;i<N;i++){a+=w[i]*VV[l][i]; c0+=w[i]*mp[l][i]*mp[l][i];} Vo[l]=a; So[l]=c0;
    double d=D[l]-(l<L-1?D[l+1]:0),sd=sqrt(d); if(l==L-1){ double M=0; for(int i=0;i<N;i++) M+=w[i]*Ph(-Z[l][i]/sd); So[L]=M; break; }
    V wn(N,0.); double c=H/sd/sqrt(2*M_PI); for(int i=0;i<N;i++){ if(w[i]<1e-30) continue; double z=Z[l][i]; int j0=max(0,(int)ceil((z-8*sd+A)/H)),j1=min(N-1,(int)floor((z+8*sd+A)/H)); if(j1<j0) continue;
      double t0=(x[j0]-z)/sd,dt=H/sd,g=exp(-t0*t0/2),r=exp(-t0*dt-dt*dt/2),rr=exp(-dt*dt); for(int j=j0;j<=j1;j++){ wn[j]+=w[i]*c*g; g*=r; r*=rr; } }
    w=wn; }
}
