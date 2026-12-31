// d-dim SRW: gamma (graph distance on own trace / n), capacity rate kappa, nonadjacent block contact prob
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <unordered_map>
#include <random>
using namespace std; typedef unsigned long long U;
int main(int c,char**v){int d=atoi(v[1]);long seed=atol(v[2]);mt19937_64 r(seed);
 int B=60/d; U off=0; vector<U> st(d); for(int i=0;i<d;i++){st[i]=1ULL<<(i*B);off+=(1ULL<<(B-1))*st[i];}
 auto step=[&](U x){U k=r()%(2*d);return k<(U)d?x+st[k]:x-st[k-d];};
 for(int n=1000;n<=64000;n*=4){int reps=n<=4000?400:(n<=16000?150:60);
  double g=0,g2=0,esc=0,con=0,dev=0;long ne=0;
  for(int q=0;q<reps;q++){vector<U>p(n+1);p[0]=off;unordered_map<U,int>id;id.reserve(2*n);vector<int>vi(n+1);
   vector<vector<int>>adj;for(int i=0;i<=n;i++){if(i)p[i]=step(p[i-1]);auto it=id.emplace(p[i],(int)id.size());vi[i]=it.first->second;if(it.second)adj.push_back({});
     if(i){adj[vi[i]].push_back(vi[i-1]);adj[vi[i-1]].push_back(vi[i]);}}
   vector<int>D(adj.size(),-1),Q{vi[0]};D[vi[0]]=0;for(size_t h=0;h<Q.size();h++)for(int y:adj[Q[h]])if(D[y]<0){D[y]=D[Q[h]]+1;Q.push_back(y);}
   double x=D[vi[n]]/(double)n;g+=x;g2+=x*x;double m=0;for(int i=0;i<=n;i++)m=max(m,fabs(D[vi[i]]-x*i)/n);dev+=m;
   // capacity rate: P(independent walk from middle avoids both arms) with past not revisiting point: estimate cap/n = mean over i of 1{i last visit} * P(escape)
   for(int t=0;t<200;t++){int i=r()%(n+1);bool last=true;for(int j=i+1;j<=n;j++)if(p[j]==p[i]){last=false;break;}ne++;if(!last)continue;U y=p[i];bool ok=true;for(int s=0;s<3*n;s++){y=step(y);if(id.count(y)){ok=false;break;}}esc+=ok;}
   // block contact: walk continued from end; skip n steps, then does block of n steps hit first block
   U y=p[n];for(int s=0;s<n;s++)y=step(y);bool hit=false;for(int s=0;s<n&&!hit;s++){y=step(y);hit=id.count(y);}con+=hit;}
  g/=reps;printf("d=%d n=%d gamma=%.4f se=%.4f kappa=%.4f se=%.4f maxdev=%.4f contact=%.4f\n",d,n,g,sqrt((g2/reps-g*g)/reps),esc/ne,sqrt(esc/ne*(1-esc/ne)/ne),dev/reps,con/reps);fflush(stdout);}
}
