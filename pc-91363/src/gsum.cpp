// usage: gsum q T Y reps seed. g_y(T)=P(interval (0,y), sinks at 0 and y: neither end reached by T). Prints sum_{y<=Y} g_y
// and max over y of g_y - h(floor(y/2),T)^2 in standard errors (should not be clearly positive).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <cmath>
using namespace std;mt19937_64 g;uniform_real_distribution<double>U(0,1);
double run(double q,double T,int y,long R,bool both){if(y<=1)return 1;long ok=0;for(long r=0;r<R;r++){vector<int>m(y+1,0),pos;
  for(int i=1;i<y;i++){m[i]=U(g)<q?-1:1;if(m[i]==1)pos.push_back(i);}
  double t=0;bool hit=false;while(!pos.empty()){t+=-log(1-U(g))/pos.size();if(t>T)break;int k=g()%pos.size(),x=pos[k],z=x+((g()&1)?1:-1);
   if(z==0||(z==y&&both)){hit=true;break;}m[x]=0;
   if(z==y||m[z]!=0){if(z!=y&&m[z]==-1)m[z]=0;pos[k]=pos.back();pos.pop_back();}else{m[z]=1;pos[k]=z;}}
  ok+=!hit;}return double(ok)/R;}
int main(int c,char**v){double q=atof(v[1]),T=atof(v[2]);int Y=atoi(v[3]);long R=atol(v[4]);g.seed(atoi(v[5]));double s=0,w=-99;
 for(int y=1;y<=Y;y++){double a=run(q,T,y,R,true),h=run(q,T,y/2,R,false);s+=a;double se=sqrt(a*(1-a)/R+4*h*h*h*(1-h)/R+1.0/R/R);if(y>1)w=max(w,(a-h*h)/se);}
 printf("q=%g T=%g Y=%d sum g_y=%.4f  worst (g-h^2)/se=%.2f\n",q,T,Y,s,w);}
