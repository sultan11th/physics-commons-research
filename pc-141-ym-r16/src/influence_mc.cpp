// Heat bath plus over-relaxation for the O(N) model (N=2,3) in the box |x|<=n with fixed outside spins.
// Prints the mean of the energy and of s_o.s_{o+(2,0)} near the centre, and |mean spin| at the centre, with errors from 20 bins.
// usage: influence_mc N beta n boundary(0 free,1 constant,2 half/half,3 one full turn,4 random) sweeps seed
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <vector>
using namespace std;
int N; double be; typedef struct{double v[3];} S;
int main(int c,char**a){N=atoi(a[1]);be=atof(a[2]);int n=atoi(a[3]),bc=atoi(a[4]);long sw=atol(a[5]);mt19937_64 g(atol(a[6]));
 uniform_real_distribution<double>U(0,1);normal_distribution<double>G(0,1);int W=2*n+3;vector<S>s(W*W);const double P=acos(-1.0);
 auto rnd=[&](){S t;double q=0;for(int k=0;k<3;k++){t.v[k]=k<N?G(g):0;q+=t.v[k]*t.v[k];}q=sqrt(q);for(int k=0;k<3;k++)t.v[k]/=q;return t;};
 for(int i=0;i<W;i++)for(int j=0;j<W;j++){S t=rnd();bool out=(i==0||j==0||i==W-1||j==W-1);double x=i-n-1,y=j-n-1;
  if(out){if(bc==0)t=S{{0,0,0}};if(bc==1)t=S{{1,0,0}};if(bc==2)t=S{{y>=0?1.:-1.,0,0}};if(bc==3){double f=atan2(y,x);t=S{{cos(f),sin(f),0}};}}
  s[i*W+j]=t;}
 int m=n/8;const int B=20;double e[3][B]={{0}};vector<double>Mx(B*3,0.);long burn=sw/10;
 for(long k=-burn;k<sw;k++){for(int rep=0;rep<4;rep++)for(int par=0;par<2;par++)for(int i=1;i<W-1;i++)for(int j=1+((i+par)&1);j<W-1;j+=2){S&t=s[i*W+j];double h[3];
   for(int q=0;q<3;q++)h[q]=s[(i+1)*W+j].v[q]+s[(i-1)*W+j].v[q]+s[i*W+j+1].v[q]+s[i*W+j-1].v[q];
   double hh=sqrt(h[0]*h[0]+h[1]*h[1]+h[2]*h[2]);if(hh<1e-12){t=rnd();continue;}
   if(rep){double d=2*(h[0]*t.v[0]+h[1]*t.v[1]+h[2]*t.v[2])/(hh*hh);for(int q=0;q<3;q++)t.v[q]=d*h[q]-t.v[q];continue;}
   double K=be*hh;
   if(N==3){double u=U(g),z=1+log(u+(1-u)*exp(-2*K))/K;if(z<-1)z=-1;S r=rnd();double d=(r.v[0]*h[0]+r.v[1]*h[1]+r.v[2]*h[2])/hh;double q2=0;for(int q=0;q<3;q++){r.v[q]-=d*h[q]/hh;q2+=r.v[q]*r.v[q];}
     double f=sqrt(max(0.,1-z*z)/q2);for(int q=0;q<3;q++)t.v[q]=z*h[q]/hh+f*r.v[q];}
   else{double f=atan2(t.v[1],t.v[0]),h0=atan2(h[1],h[0]);for(int q=0;q<4;q++){double p=2*P*U(g);if(U(g)<exp(K*(cos(p-h0)-cos(f-h0))))f=p;}t.v[0]=cos(f);t.v[1]=sin(f);}
  }
  if(k<0)continue;int b=k*B/sw;double E=0,F=0;int ct=0;int o=n+1;auto dot=[&](S&x,S&y){return x.v[0]*y.v[0]+x.v[1]*y.v[1]+x.v[2]*y.v[2];};
  for(int i=o-m;i<=o+m;i++)for(int j=o-m;j<=o+m;j++){E+=.5*(dot(s[i*W+j],s[(i+1)*W+j])+dot(s[i*W+j],s[i*W+j+1]));F+=.5*(dot(s[i*W+j],s[(i+2)*W+j])+dot(s[i*W+j],s[i*W+j+2]));ct++;}
  e[0][b]+=E/ct;e[1][b]+=F/ct;for(int q=0;q<3;q++)Mx[b*3+q]+=s[o*W+o].v[q];}
 double nb=sw/(double)B;for(int t=0;t<2;t++){double m1=0,m2=0;for(int b=0;b<B;b++){double v=e[t][b]/nb;m1+=v;m2+=v*v;}m1/=B;m2=m2/B-m1*m1;printf("%.6f %.6f  ",m1,sqrt(max(0.,m2)/(B-1)));}
 double M[3]={0,0,0};for(int b=0;b<B;b++)for(int q=0;q<3;q++)M[q]+=Mx[b*3+q]/nb/B;printf("%.4f\n",sqrt(M[0]*M[0]+M[1]*M[1]+M[2]*M[2]));}
