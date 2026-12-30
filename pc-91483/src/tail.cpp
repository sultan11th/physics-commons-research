// Exact law of T_n in floating point from the finite path formula of proof.md, Section 9.
// usage: tail n Tmax > file   (prints t and log P(T_n > t))
#include <bits/stdc++.h>
using namespace std; typedef vector<double> V;
int main(int a,char**v){int n=atoi(v[1]),T=atoi(v[2])+1; double c0=n*(double)n/4;
 V lg(n+2); for(int i=0;i<=n+1;i++) lg[i]=lgamma(i+1.);
 // W[f][k][D*T+t], weight = W c0^(points) exp(-c0/p), f=0 before the maximum, f=1 after it
 vector<V> W[2]; W[0].resize(n+1); W[1].resize(n+1); V fin(T+1,0.);
 auto logI=[&](int k,double x){ // P(Bin(n-1,x)>=k)
   if(k==0) return 0.0; double mx=-1e300; V l; for(int i=k;i<=n-1;i++){double y=lg[n-1]-lg[i]-lg[n-1-i]+(i?i*log(x):0)+(n-1-i?(n-1-i)*log1p(-x):0); l.push_back(y); mx=max(mx,y);} double s=0; for(double y:l)s+=exp(y-mx); return mx+log(s);};
 auto finish=[&](int p,int k,const double*w,int shift){ // all k remaining fibres fail in the next round
   double L=lg[n-k-1]+(n-k)*log((double)p)-(n-k-1)*log(c0)+c0/p+logI(k,(double)(p-k)/p); double g=exp(L);
   for(int t=0;t+shift<=T;t++) if(w[t]>0) fin[min(t+shift,T)]+=g*w[t]; };
 vector<V> S(n+1);
 auto step=[&](int f,int p,int k,const double*w){ double m=c0/k-(p?c0/p:0.), lm=log(m);
   for(int d=0;d<k;d++){ double q=exp(-m+d*lm-lg[d]); if(q<1e-90){ if(d>m) break; else continue; }
     if(d==0){ if(f==0){ if(S[k].empty())S[k].assign(T,0.); for(int t=0;t<T;t++)S[k][t]+=q*w[t]; } continue; }
     V&z=W[f][k-d]; if((int)z.size()<(d+1)*T) z.resize((d+1)*T,0.); double*y=&z[d*T]; for(int t=0;t+1<T;t++) y[t+1]+=q*w[t]; } };
 auto inject=[&](int r){ if(S[r].empty())return; V w(T,0.); for(int t=0;t+1<T;t++)w[t+1]=S[r][t]/r; if(r==1){finish(1,0,w.data(),0);return;}
   V&z=W[1][r-1]; if((int)z.size()<2*T)z.resize(2*T,0.); for(int t=0;t<T;t++)z[T+t]+=w[t]; };
 V one(T,0.); one[0]=1; step(0,0,n,one.data()); inject(n);
 for(int k=n-1;k>=1;k--){ for(int f=0;f<2;f++){ V z; z.swap(W[f][k]); for(int D=1;D*T<(int)z.size();D++){ double*w=&z[D*T]; double s=0; for(int t=0;t<T;t++)s+=w[t]; if(s<1e-220)continue;
     step(f,k+D,k,w); if(f==1)finish(k+D,k,w,1); } } inject(k); }
 double tot=0; for(double x:fin)tot+=x; fprintf(stderr,"n %d sum (rounds up to %d) %.12f\n",n,T,tot);
 double s=0; V tail(T+1); for(int t=T;t>=0;t--){tail[t]=s; s+=fin[t];} for(int t=1;t<T-1;t++) printf("%d %.10g\n",t,log(tail[t])); }
