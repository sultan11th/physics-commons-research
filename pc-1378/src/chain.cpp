// reads lines "T ring word" from stdin; word chars 0,1,2 (types, rotation), F (type 0 fold). prints value
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdint>
#include <cstring>
#include <algorithm>
typedef int64_t I; typedef std::vector<double> V;
double t1=2.624987253996300470101950760132048977452,t3=0.6041504500963657348766210286190496968564;
static double RL=1,RR=1;static void expv(int L,const std::vector<int>&fd,bool ring,const std::vector<I>&F,const std::vector<uint64_t>&B,V&x,double T){
 I n=B.size();std::vector<uint64_t>nb(L);uint64_t wrap=ring?(1ull|(1ull<<(L-1))):0;
 for(int i=0;i<L;i++){nb[i]=0;if(ring||i<L-1)nb[i]|=1ull<<((i+1)%L);if(ring||i>0)nb[i]|=1ull<<((i+L-1)%L);}
 uint64_t fm=0;for(int i=0;i<L;i++)if(fd[i])fm|=1ull<<i;
 int K=std::max(1,(int)ceil(T*L/12.));double dt=T/K;V y(n),t(n);
 for(int st=0;st<K;st++){t=x;for(int q=1;q<80;q++){double nt=0,no=0;
  #pragma omp parallel for schedule(static) reduction(+:nt,no)
  for(I k=0;k<n;k++){uint64_t s=B[k];if(ring&&L>1&&(s&wrap)==wrap){y[k]=0;continue;}double a=0;
   for(int i=0;i<L;i++){if(s&nb[i])continue;bool up=s>>i&1;double p=t[up?k-F[i]:k+F[i]];if(i==0)p*=RL;if(i==L-1)p*=RR;a+=(up&&!(fm>>i&1))?-p:p;}
   y[k]=a*(dt/q);x[k]+=y[k];nt+=y[k]*y[k];no+=x[k]*x[k];}
  std::swap(t,y);if(nt<1e-34*no)break;}}}
int main(){double T;int ring;char w[200];double rl,rr;double c1=cos(t1),s1=sin(t1),c3=cos(t3),s3=sin(t3);
 while(scanf("%lf %d %199s %lf %lf",&T,&ring,w,&rl,&rr)==5){int L=strlen(w);RL=rl;RR=rr;if(w[0]=='-'){printf("%.17g %d %s 1\n",T,ring,w);continue;}
 std::vector<int>ty(L),fd(L);for(int i=0;i<L;i++){fd[i]=w[i]=='F';ty[i]=fd[i]?0:w[i]-'0';}
 std::vector<I>F(L+2);F[0]=1;F[1]=2;for(int i=2;i<L+2;i++)F[i]=F[i-1]+F[i-2];I n=F[L];
 std::vector<uint64_t>B(n);B[0]=0;I cnt=1;for(int i=0;i<L;i++){I b=i==0?1:F[i-1];for(I k=0;k<b;k++)B[cnt+k]=B[k]|(1ull<<i);cnt+=b;}
 uint64_t z=0,rot=0;std::vector<std::pair<int,int>>pr;
 for(int i=0;i<L;i++){if(ty[i]==0)z|=1ull<<i;if(!fd[i])rot|=1ull<<i;}
 for(int i=0;i<L;i++){int j=i+1; if(ty[i]==0)continue; if(j<L&&ty[j]!=0){pr.push_back(ty[i]==1?std::make_pair(i,j):std::make_pair(j,i));i++;}
  else pr.push_back(ty[i]==1?std::make_pair(i,-1):std::make_pair(-1,i));}
 V x(n),u(n);
 #pragma omp parallel for
 for(I k=0;k<n;k++){uint64_t s=B[k];double a=1;if(s&z)a=0;for(auto&p:pr){bool b1=p.first>=0&&(s>>p.first&1),b2=p.second>=0&&(s>>p.second&1);a*=b1?s3*c1:(b2?s1:c3*c1);}
  x[k]=a;u[k]=__builtin_parityll(s&rot)?-a:a;}
 expv(L,fd,ring,F,B,x,T/2);expv(L,fd,ring,F,B,u,T/2);double r=0;
 #pragma omp parallel for reduction(+:r)
 for(I k=0;k<n;k++)r+=x[k]*u[k]*(__builtin_parityll(B[k]&rot)?-1:1);
 printf("%.17g %d %s %.17g %.17g %.17g\n",T,ring,w,rl,rr,r);fflush(stdout);}}
