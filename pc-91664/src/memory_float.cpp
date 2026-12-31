// memory-k automaton (no loop of length <=k), state = set of (dx,dy,remaining) still dangerous; float power iteration, D2 not used
#include <bits/stdc++.h>
using namespace std; typedef array<signed char,3> C; typedef vector<C> St;
int main(int c,char**a){int k=atoi(a[1]);map<St,int> id;vector<St> L;vector<array<int,4>> tr;
 int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};
 auto canon=[&](St&s){sort(s.begin(),s.end());};
 auto get=[&](St s){ // reflect canon
   St best;for(int f=0;f<4;f++){St t=s;for(auto&q:t){if(f&1)q[0]=-q[0];if(f&2)q[1]=-q[1];}canon(t);if(f==0||t<best)best=t;}
   auto it=id.find(best);if(it!=id.end())return it->second;int j=L.size();id[best]=j;L.push_back(best);return j;};
 get(St());for(size_t i=0;i<L.size();i++){St s=L[i];array<int,4> t;for(int e=0;e<4;e++){bool bad=false;St n;
   for(auto&q:s)if(q[0]==dx[e]&&q[1]==dy[e])bad=true; if(bad){t[e]=-1;continue;}
   // cells: q=(pos rel to head, remaining steps budget)
   for(auto q:s){C p={(signed char)(q[0]-dx[e]),(signed char)(q[1]-dy[e]),(signed char)(q[2]-1)};if(abs(p[0])+abs(p[1])<=p[2])n.push_back(p);}
   C o={(signed char)-dx[e],(signed char)-dy[e],(signed char)(k-1)};n.push_back(o);t[e]=get(n);}
  tr.push_back(t);}
 int N=L.size();printf("k=%d states %d",k,N);double rs[5]={.1,.25,.5,.75,1};
 for(double r:rs){vector<double>v(N,1),w(N);double lo=0,hi=9;for(int it=0;it<3000;it++){lo=1e9;hi=0;for(int i=0;i<N;i++){double q=v[i]*0;for(int e=0;e<4;e++)if(tr[i][e]>=0)q+=(e&1?r:1)*v[tr[i][e]];w[i]=q;}
   double m=0;for(int i=0;i<N;i++){double z=w[i]/v[i];hi=max(hi,z);if(i)lo=min(lo,z);m=max(m,w[i]);}for(int i=0;i<N;i++)v[i]=(w[i]/m+v[i]*0.3)/1.3;if(hi-lo<1e-8)break;}printf(" %.7f",hi);}puts("");}
