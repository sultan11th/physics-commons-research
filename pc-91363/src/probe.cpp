// usage: probe mode q T L reps seed.  Discrete-event sim on arrows (rate-1 clock per site).
// mode 0: h(T): sites 1..L-1 iid, sinks at 0 and L. P(0 unhit by T), plus error terms.
// mode 1: ring of L sites: killed-label fraction, trap density at T.
// mode 2: monotonicity test under shared arrows, random ordered pairs.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <cmath>
using namespace std;
int main(int c,char**v){int mode=atoi(v[1]);double q=atof(v[2]),T=atof(v[3]);int L=atoi(v[4]);long R=atol(v[5]);mt19937_64 g(atoi(v[6]));
 uniform_real_distribution<double> U(0,1);
 if(mode==2){long bad=0;for(long r=0;r<R;r++){vector<int>a(L),b(L);for(int i=0;i<L;i++){a[i]=int(g()%3)-1;b[i]=int(g()%3)-1;if(a[i]>b[i])swap(a[i],b[i]);}
   for(int s=0;s<20*L;s++){int x=g()%L,y=(x+((g()&1)?1:L-1))%L;for(auto*e:{&a,&b})if((*e)[x]==1){(*e)[x]=0;(*e)[y]=min(1,(*e)[y]+1);}
    for(int i=0;i<L;i++)bad+=a[i]>b[i];}}
  printf("monotonicity violations %ld in %ld pairs\n",bad,R);return 0;}
 double un=0,dead=0,lab=0,tr=0;double S2=0,nk=0;
 for(long r=0;r<R;r++){vector<int>m(L);// m>0 mass, -1 trap
  vector<int>pos,idx(L,-1);
  for(int i=0;i<L;i++){m[i]=U(g)<q?-1:1;if(mode==0&&i==0)m[i]=0;if(m[i]>0){idx[i]=pos.size();pos.push_back(i);lab++;}}
  auto rem=[&](int x){int k=idx[x],z=pos.back();pos[k]=z;idx[z]=k;pos.pop_back();idx[x]=-1;};
  double t=0;bool hit=false;
  while(!pos.empty()){t+=-log(1-U(g))/pos.size();if(t>T)break;int x=pos[g()%pos.size()];int y=x+((g()&1)?1:-1);
   if(mode==0){if(y==0){hit=true;break;}if(y==L){rem(x);m[x]=0;continue;}}else y=(y+L)%L;
   int w=m[x];m[x]=0;
   if(m[y]==-1){m[y]=0;rem(x);dead+=w;nk++;S2+=w;}
   else if(m[y]>0){m[y]+=w;rem(x);}
   else{m[y]=w;int k=idx[x];pos[k]=y;idx[y]=k;idx[x]=-1;}}
  if(!hit)un++;for(int i=0;i<L;i++)tr+=m[i]==-1;}
 if(mode==0)printf("q=%g T=%g L=%d h=%.5f +- %.5f  h*sqrt(T)=%.3f\n",q,T,L,un/R,sqrt(un/R*(1-un/R)/R),un/R*sqrt(T));
 else printf("q=%g T=%g ring=%d dead fraction=%.5f mean S per kill=%.3f trap density*T/q=%.4f\n",q,T,L,dead/lab,nk?S2/nk:0,tr/(double(R)*L)*T/q);
}
