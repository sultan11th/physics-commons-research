// 3D Ising, periodic L^3, Wolff updates. Prints sums for spin and energy two-point functions (illustration only, not used in any proof).
// usage: ising_mc L beta seed seconds
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <chrono>
#include <cmath>
#include <cstdint>
using namespace std;
int main(int c,char**v){
  int L=atoi(v[1]);double b=atof(v[2]);int seed=atoi(v[3]);double T=atof(v[4]);
  int N=L*L*L;mt19937_64 g(seed);uint64_t pa=(uint64_t)((1-exp(-2*b))*18446744073709551615.0);
  vector<int8_t>s(N,1);vector<int>e(N);vector<int>st;st.reserve(N);
  auto id=[&](int x,int y,int z){x=((x%L)+L)%L;y=((y%L)+L)%L;z=((z%L)+L)%L;return (x*L+y)*L+z;};
  vector<int>nb(6*N);for(int x=0;x<L;x++)for(int y=0;y<L;y++)for(int z=0;z<L;z++){int i=id(x,y,z);int*n=&nb[6*i];n[0]=id(x+1,y,z);n[1]=id(x-1,y,z);n[2]=id(x,y+1,z);n[3]=id(x,y-1,z);n[4]=id(x,y,z+1);n[5]=id(x,y,z-1);}
  auto wolff=[&](){long tot=0;while(tot<N){int i=g()%N;int8_t a=s[i];s[i]=-a;st.clear();st.push_back(i);while(!st.empty()){int j=st.back();st.pop_back();tot++;for(int q=0;q<6;q++){int k=nb[6*j+q];if(s[k]==a&&g()<pa){s[k]=-a;st.push_back(k);}}}}};
  int A[8][3]={{3,0,0},{2,2,1},{5,0,0},{4,3,0},{6,0,0},{4,4,2},{9,0,0},{6,6,3}};int R[4]={3,5,6,9};
  vector<double>G(8,0),H(8,0);double X[4]={0},Y[4]={0},m1=0;long n=0;
  auto t0=chrono::steady_clock::now();auto el=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  for(int i=0;i<4*L;i++)wolff();
  vector<double>u(N),w(N),z0(N);
  auto box=[&](vector<double>f,int r){for(int d=0;d<3;d++){int sd=d==0?L*L:d==1?L:1;
      for(int i=0;i<N;i++){int p=(i/sd)%L;if(p)continue;double a=0;for(int k=-r;k<=r;k++)a+=f[i+((k+L)%L)*sd];for(int k=0;k<L;k++){z0[i+k*sd]=a;a+=f[i+((k+r+1)%L)*sd]-f[i+((k-r+L)%L)*sd];}}f.swap(z0);}return f;};
  while(el()<T){wolff();n++;double me=0;for(int i=0;i<N;i++){int h=0;for(int q=0;q<6;q++)h+=s[nb[6*i+q]];e[i]=s[i]*h;me+=e[i];}me/=N;m1+=me;
    for(int a=0;a<8;a++){double gs=0,ge=0;int cnt=0;int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}};
      for(auto&p:P)for(int sg=0;sg<4;sg++){int dx=A[a][p[0]],dy=A[a][p[1]]*(sg&1?-1:1),dz=A[a][p[2]]*(sg&2?-1:1);if((dy==0&&(sg&1))||(dz==0&&(sg&2)))continue;
        long q1=0,q2=0;for(int x=0;x<L;x++)for(int y=0;y<L;y++){int r0=(x*L+y)*L,r1=(((x+dx)%L)*L+((y+dy+L)%L))*L;for(int z=0;z<L;z++){int k=z+dz;k+=(k<0)*L-(k>=L)*L;q1+=s[r0+z]*s[r1+k];q2+=e[r0+z]*e[r1+k];}}
        gs+=q1;ge+=q2;cnt++;}
      G[a]+=gs/cnt/N;H[a]+=ge/cnt/N;}
    for(int i=0;i<N;i++){u[i]=s[i];w[i]=e[i];}
    for(int r=0;r<4;r++){auto f=box(u,R[r]);double t=0;for(int i=0;i<N;i++)t+=f[i]*u[i];X[r]+=t/N;f=box(w,R[r]);t=0;for(int i=0;i<N;i++)t+=f[i]*w[i];Y[r]+=t/N;}
  }
  printf("%d %.8f %d %ld %.10f",L,b,seed,n,m1/n);for(double q:G)printf(" %.10f",q/n);for(double q:H)printf(" %.10f",q/n);for(double q:X)printf(" %.8f",q/n);for(double q:Y)printf(" %.8f",q/n);puts("");
}
