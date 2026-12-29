// artificial psi on the same configuration space: pair factors with random site fields, sign and roughness from a hash. L2 holds for every psi.
#include <random>
struct Fake{vector<double> f;Fake(const Net&,const Plan&){std::mt19937_64 g(5);std::normal_distribution<double> n;f.resize(512);for(auto&v:f)v=0.35*n(g);}
 int amp(const uint8_t*x,double&l){l=0;double r=0;for(int i=0;i<N;i++){int a=i/16,b=i%16,j=((a+1)&15)*16+b,k=a*16+((b+1)&15);int n=x[i]+x[N+i],m=x[i]-x[N+i];
   l+=x[i]*f[i]+x[N+i]*f[N+i]-0.9*(x[i]&x[N+i])-0.12*n*(x[j]+x[N+j]+x[k]+x[N+k])-0.25*m*(x[j]-x[N+j]+x[k]-x[N+k]);}
  uint64_t h=1469598103934665603ull;for(int i=0;i<512;i+=8){uint64_t q;memcpy(&q,x+i,8);h=(h^q)*0x9E3779B97F4A7C15ull;h^=h>>29;}
  r=(h>>11)*0x1p-53;l+=0.3*(r-0.5);return (h&31)<2?-1:1;}};
