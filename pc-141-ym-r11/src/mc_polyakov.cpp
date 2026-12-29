// SU(2) heat bath plus overrelaxation on N^4, weight exp(b sum tr U_p). Measures Polyakov loops P (half trace).
// args: N b sweeps therm seed hot. Output: 1-u, C(0), S0=N^2 a(0), M0=N^2(a(0)-a(1)), Mpi (momentum (pi,pi)), r1=a(1)/a(0), rh=a(N/2)/a(0), axis correlator C(1), C(2)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <vector>
using namespace std; typedef double D; struct Q{D a,b,c,d;};
static Q mul(const Q&x,const Q&y){return{x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static Q cj(const Q&x){return{x.a,-x.b,-x.c,-x.d};} static void ad(Q&s,const Q&y){s.a+=y.a;s.b+=y.b;s.c+=y.c;s.d+=y.d;}
int N,V;vector<Q>U;vector<int>up,dn;mt19937_64 rg;D rnd(){return((rg()>>11)+0.5)*0x1.0p-53;}
Q staple(int x,int m){Q S{0,0,0,0};for(int n=0;n<4;n++)if(n!=m){int xm=up[4*x+m],xn=up[4*x+n],y=dn[4*x+n],ym=up[4*y+m];
 ad(S,mul(mul(U[4*xm+n],cj(U[4*xn+m])),cj(U[4*x+n])));ad(S,mul(mul(cj(U[4*ym+n]),cj(U[4*y+m])),U[4*y+n]));}return S;}
int main(int c,char**v){N=atoi(v[1]);D b=atof(v[2]);int ns=atoi(v[3]),nt=atoi(v[4]);rg.seed(atoi(v[5]));int hot=atoi(v[6]);V=N*N*N*N;U.resize(4*V);up.resize(4*V);dn.resize(4*V);
 int st[4]={1,N,N*N,N*N*N};for(int x=0;x<V;x++)for(int m=0;m<4;m++){int k=x/st[m]%N;up[4*x+m]=x+((k+1)%N-k)*st[m];dn[4*x+m]=x+((k+N-1)%N-k)*st[m];}
 normal_distribution<D>nd;for(Q&u:U){if(!hot)u=Q{1,0,0,0};else{D g[4],s=0;for(D&q:g){q=nd(rg);s+=q*q;}s=1/sqrt(s);u=Q{g[0]*s,g[1]*s,g[2]*s,g[3]*s};}}
 const int NB=10,NO=9;vector<vector<D>>B(NB,vector<D>(NO,0.));vector<int>nb(NB,0);
 for(int s=0;s<ns+nt;s++){for(int o=0;o<4;o++)for(int m=0;m<4;m++)for(int x=0;x<V;x++){Q S=staple(x,m);D k=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d);Q W{S.a/k,-S.b/k,-S.c/k,-S.d/k};Q&u=U[4*x+m];
   if(o)u=mul(mul(W,cj(u)),W);else{D al=2*b*k,d;for(;;){D r1=-log(rnd())/al,r2=-log(rnd())/al,cc=cos(2*M_PI*rnd());d=r1*cc*cc+r2;D r=rnd();if(r*r<=1-d/2)break;}
    D a=1-d,z=2*rnd()-1,ph=2*M_PI*rnd(),r=sqrt(max(0.,1-a*a)),t=sqrt(1-z*z);u=mul(Q{a,r*t*cos(ph),r*t*sin(ph),r*z},W);}
   D n=1/sqrt(u.a*u.a+u.b*u.b+u.c*u.c+u.d*u.d);u=Q{u.a*n,u.b*n,u.c*n,u.d*n};}
  if(s<nt)continue;int bi=(long)(s-nt)*NB/ns;nb[bi]++;vector<D>&O=B[bi];
  D p=0;for(int x=0;x<V;x++)for(int m=0;m<4;m++)p+=mul(U[4*x+m],staple(x,m)).a;O[0]+=1-p/(24.*V);
  for(int w=0;w<4;w++){vector<D>P(V,0.);for(int x=0;x<V;x++)if(x/st[w]%N==0){Q q{1,0,0,0};int y=x;for(int i=0;i<N;i++){q=mul(q,U[4*y+w]);y=up[4*y+w];}P[x]=q.a;O[1]+=q.a*q.a/(4.*N*N*N);
     }
   for(int x=0;x<V;x++)if(x/st[w]%N==0)for(int t=0;t<4;t++)if(t!=w){int y=up[4*x+t];O[7]+=P[x]*P[y]/(12.*N*N*N);y=up[4*y+t];O[8]+=P[x]*P[y]/(12.*N*N*N);}
   for(int t=0;t<4;t++)if(t!=w){vector<D>f(N,0.),g(N,0.);for(int x=0;x<V;x++)if(x/st[w]%N==0){int par=0;for(int j=0;j<4;j++)if(j!=t&&j!=w)par+=x/st[j]%N;f[x/st[t]%N]+=P[x];g[x/st[t]%N]+=par%2?-P[x]:P[x];}
     for(int r=0;r<N;r++){D n2=1./(12.*N*N*N);O[2]+=f[r]*f[r]*n2;O[3]+=f[r]*(f[r]-f[(r+1)%N])*n2;O[4]+=g[r]*(g[r]-g[(r+1)%N])*n2;O[5]+=f[r]*f[(r+1)%N]*n2;O[6]+=f[r]*f[(r+N/2)%N]*n2;}}}}
 const char*nm[]={"1-u","C(0)","S0","M0","Mpi","a1","ah","C(1)","C(2)"};printf("N=%d b=%.2f hot=%d sweeps=%d ",N,b,hot,ns);D mean[NO];
 for(int i=0;i<NO;i++){D m=0,q=0;for(int j=0;j<NB;j++){D z=B[j][i]/nb[j];m+=z/NB;q+=z*z/NB;}mean[i]=m;printf("%s=%.5f(%.5f) ",nm[i],m,sqrt(max(0.,q-m*m)/(NB-1)));}
 printf("a1/a0=%.4f ah/a0=%.4f bound_M=%.4f\n",mean[5]/mean[2],mean[6]/mean[2],(pow(1+2/b,N)-1)/8);}
