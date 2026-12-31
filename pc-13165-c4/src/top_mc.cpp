// Flat Dobrushin box D_l, Swendsen-Wang with frozen walls plus single-site heat bath.
// Measures the largest height H of a site joined by open edges to the lower wall (C_-),
// and the mean spin at the centre column. Usage: top_mc l beta sweeps burn seed
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <random>
#include <algorithm>
using namespace std;
int main(int c,char**v){
  int l=atoi(v[1]); double b=atof(v[2]); int S=atoi(v[3]),B=atoi(v[4]); mt19937_64 g(atoi(v[5]));
  int W=2*l+3,Hh=2*l+2; // with one frozen layer on each side
  size_t n=(size_t)W*W*Hh; vector<signed char>s(n); vector<int>p(n); vector<char>fr(n);
  auto id=[&](int x,int y,int z){return (size_t)z*W*W+(size_t)y*W+x;};
  uniform_real_distribution<double>U(0,1); double pb=1-exp(-2*b);
  for(int z=0;z<Hh;z++)for(int y=0;y<W;y++)for(int x=0;x<W;x++){size_t i=id(x,y,z);
    s[i]=(z-l-1>=0)?1:-1; fr[i]=(x==0||y==0||z==0||x==W-1||y==W-1||z==Hh-1);}
  size_t d[3]={1,(size_t)W,(size_t)W*W};
  auto find=[&](int i){while(p[i]!=i){p[i]=p[p[i]];i=p[i];}return i;};
  double pr[13];for(int k=-6;k<=6;k++)pr[k+6]=1/(1+exp(-2*b*k));
  double sh=0,sh2=0;int cnt=0;vector<double>prof(Hh,0);vector<long>hist(Hh,0);
  vector<signed char>ns(n);
  for(int t=0;t<S+B;t++){
    for(size_t i=0;i<n;i++)if(!fr[i]){int k=0;for(int a=0;a<3;a++)k+=s[i+d[a]]+s[i-d[a]];s[i]=U(g)<pr[k+6]?1:-1;}
    for(size_t i=0;i<n;i++)p[i]=i;
    size_t rp=id(0,0,Hh-1),rm=id(0,0,0);
    for(size_t i=0;i<n;i++)if(fr[i])p[i]=s[i]>0?rp:rm;
    for(int z=0;z<Hh;z++)for(int y=0;y<W;y++)for(int x=0;x<W;x++){size_t i=id(x,y,z);
      int e[3]={x<W-1,y<W-1,z<Hh-1};
      for(int a=0;a<3;a++)if(e[a]){size_t j=i+d[a];if(fr[i]&&fr[j])continue;
        if(s[i]==s[j]&&U(g)<pb){int q=find(i),r=find(j);if(q!=r){if(r==(int)rp||r==(int)rm)p[q]=r;else p[r]=q;}}}}
    for(size_t i=0;i<n;i++)ns[i]=0; ns[rp]=1;ns[rm]=-1; int top=0;
    for(size_t i=0;i<n;i++){int r=find(i);if(!ns[r])ns[r]=U(g)<.5?1:-1;
      if(!fr[i]&&r==(int)rm)top=i/d[2]; }
    for(size_t i=0;i<n;i++)if(!fr[i])s[i]=ns[find(i)];
    if(t>=B){double H=top-l-1;sh+=H;sh2+=H*H;cnt++;hist[top]++;for(int z=0;z<Hh;z++)prof[z]+=s[id(l+1,l+1,z)];}
  }
  double m=sh/cnt,sd=sqrt(max(0.,sh2/cnt-m*m));
  printf("l=%d beta=%.4f samples=%d meanH=%.3f sdH=%.3f meanH/log(l)=%.3f",l,b,cnt,m,sd,m/log(l));
  printf(" centre:");for(int h=0;h<min(l,10);h++)printf(" %.3f",prof[l+1+h]/cnt);printf("\n");
}
