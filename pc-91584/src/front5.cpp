// d=5 torus W^4 x X, one SRW of u*vol steps (local picture = interlacement at level u); slab-to-slab graph distance slope
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
int main(int c,char**v){double u=atof(v[1]);int W=atoi(v[2]),X=atoi(v[3]);mt19937_64 r(atol(v[4]));
 long n[5]={X,W,W,W,W},s[5];s[4]=1;for(int i=3;i>=0;i--)s[i]=s[i+1]*n[i+1];long V=s[0]*X;
 vector<unsigned short>E(V,0);int p[5]={0};long x=0;long T=(long)(u*V);
 auto mv=[&](long x,int i,int up){long ci=(x/s[i])%n[i];return up?(ci==n[i]-1?x-(n[i]-1)*s[i]:x+s[i]):(ci==0?x+(n[i]-1)*s[i]:x-s[i]);};
 for(long t=0;t<T;t++){unsigned k=r()%10;int i=k/2,up=k&1;long y=mv(x,i,up);E[x]|=1<<k;E[y]|=1<<(k^1);x=y;}
 vector<int>D(V,-1);vector<long>Q;for(long y=0;y<s[0];y++)if(E[y]){D[y]=0;Q.push_back(y);}
 vector<int>first(X,-1);for(size_t h=0;h<Q.size();h++){long y=Q[h];int cx=y/s[0];int ax=cx<X-cx?cx:X-cx;if(first[ax]<0)first[ax]=D[y];for(int k=0;k<10;k++)if(E[y]>>k&1){long z=mv(y,k/2,k&1);if(D[z]<0){D[z]=D[y]+1;Q.push_back(z);}}}
 int a=X/8,b=X/2-2;printf("u=%.4f W=%d X=%d first[%d]=%d first[%d]=%d slope=%.3f slope*sqrt(u)=%.4f\n",u,W,X,a,first[a],b,first[b],(first[b]-first[a])/(double)(b-a),(first[b]-first[a])/(double)(b-a)*sqrt(u));}
