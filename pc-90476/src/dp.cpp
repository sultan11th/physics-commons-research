// adversarial search: config of n starts/n ends (grid 1/20) minimizing the best slack over zero-set trials
#include <bits/stdc++.h>
using namespace std; typedef vector<double> V; const int m=20;
double T,be,ga,S,K,pl; V G,A2,LL; 
double Aw(int s){ return s<=m? (s%2==0? A2[s/2]:0.5*(A2[s/2]+A2[s/2+1])) : A2[m/2]+pl*(s-m)/m; }
double Gx(int two){ // argument in half-steps
  if(two>=m) return G[m/2]; return two%2==0?G[two/2]:0.5*(G[two/2]+G[two/2+1]); }
int main(int c,char**v){ ifstream f(v[1]); double want=atof(v[2]); int n=atoi(v[3]); int seed=atoi(v[4]); double secs=atof(v[5]); int linked=atoi(v[6]);
 int nl; while(f>>T>>nl){ f>>be>>ga>>S>>K>>pl; G.assign(m/2+1,0);A2=G;LL.assign(nl,0); for(auto&x:G)f>>x; for(auto&x:A2)f>>x; for(auto&x:LL)f>>x; if(fabs(T-want)<1e-9)break;}
 int L=lround(n*T*m); mt19937 r(seed); V rr(m); for(int i=0;i<m;i++){double t=(i+.5)/m; rr[i]=1-sin(M_PI/2*t);} 
 double sh=0;for(double x:rr)sh+=x/m; double rho=1-2/M_PI; for(double&x:rr)x*=rho/sh;
 double tgt=n*(be*T+ga-K-S);
 vector<double> Gc(m); // profile at cell midpoints distance i+.5
 for(int i=0;i<m;i++)Gc[i]=Gx(2*i+1);
 auto eval=[&](vector<int>&a,vector<int>&b,bool pr)->double{ // cells
   vector<int> N(L,0); V D(L,0); vector<int> st(L,0); for(int x:a)st[x%L]++; for(int x:b)st[x%L]--;
   int cur=0; vector<int> w(L); long sum=0; for(int i=0;i<L;i++){cur+=st[i];w[i]=cur;sum+=cur;} 
   long want=(long)n*m; if((want-sum)%L!=0) return 1e9; int sft=(want-sum)/L; for(int i=0;i<L;i++)N[i]=w[i]+sft;
   for(int x:a)for(int i=0;i<m;i++)D[(x+i)%L]+=rr[i]; for(int x:b)for(int i=0;i<m;i++)D[((x-1-i)%L+L)%L]+=rr[i];
   vector<int> bases; for(int i=0;i<L&&bases.size()<1;i++) if(N[i]<=0&&N[(i+L-1)%L]>0) bases.push_back(i); if(bases.empty())for(int i=0;i<m;i++)bases.push_back(i);
   double best=-1e9; V Fp(L+1); V bestv; vector<pair<int,int>> bw;
   { double z=0; for(int i=0;i<L;i++)z+=N[i]-D[i]-1; best=pl*L/m+2*G[m/2]*z/m; }
   for(int b0:bases){ V E(L+1,-1e9); vector<int> from(L+1,0); E[0]=0; auto at=[&](int i){i=(b0+i)%L;return N[i]-D[i]-1;};
     V P(L+1,0); for(int i=0;i<L;i++)P[i+1]=P[i]+at(i);
     vector<int> lowrun(L+1,0); for(int i=0;i<L;i++)lowrun[i+1]=N[(b0+i)%L]<=0?lowrun[i]+1:0;
     V Lr(L+1,0),Rr(L+1,0); int h=m/2; for(int p=0;p<=L;p++){double s1=0,s2=0; for(int i=0;i<h;i++){ if(p+i<L)s1+=at(p+i)*Gc[i]; if(p-1-i>=0)s2+=at(p-1-i)*Gc[i];} Lr[p]=s1;Rr[p]=s2;}
     for(int q=1;q<=L;q++){ E[q]=E[q-1]; from[q]=q-1; 
       for(int p=q-1;p>=0;p--){ int s=q-p; double val; if(s>=m) val=Aw(s)+2.0/m*(Lr[p]+Rr[q]+G[h]*(P[q-h]-P[p+h])); else { double z=0; for(int i=0;i<s;i++)z+=at(p+i)*Gx(min(2*i+1,2*(s-i)-1)); val=Aw(s)+2*z/m; }
         if(E[p]+val>E[q]){E[q]=E[p]+val;from[q]=p;} }
       for(int s=1;s<=lowrun[q]&&s<(int)LL.size();s++) if(E[q-s]+LL[s]>E[q]){E[q]=E[q-s]+LL[s];from[q]=q-s;} }
     if(E[L]>best){best=E[L]; bw.clear(); int q=L; while(q>0){ if(from[q]<q-1)bw.push_back({(from[q]+b0),(q+b0)}); q=from[q];}}
   }
   if(pr){ printf("N:"); for(int i=0;i<L;i++)printf("%s%d",i%m==0?"|":"",N[i]); printf("\nwindows:"); for(auto&x:bw)printf(" [%.2f,%.2f]",x.first/(double)m,x.second/(double)m); puts(""); }
   return best-tgt; };
 double glob=1e9; vector<int> ga_,gb_; auto t0=chrono::steady_clock::now(); long ev=0; 
 {vector<int>a(n),b(n); for(int i=0;i<n;i++){a[i]=lround(i*T*m);b[i]=a[i]+m;} printf("T=%g grid slack %.5f\n",T,eval(a,b,false));}
 while(chrono::duration<double>(chrono::steady_clock::now()-t0).count()<secs){ vector<int>a(n),b(n); int spread=1+r()%L; for(int i=0;i<n;i++){a[i]=r()%spread; b[i]=r()%spread;} 
   if(linked){int k=1+r()%(n-1); for(int i=0;i<n;i++)b[i]=(a[i]+(int)lround(k*T*m)+m)%L;}
   else { long d=0; for(int i=0;i<n;i++)d+=b[i]-a[i]; d=((long)n*m-d)%L; b[0]=((b[0]+d)%L+L)%L; }
   double e=eval(a,b,false); double Tm=.02; for(int it=0;it<400;it++){ auto a2=a,b2=b; int s=(r()%4==0)?(int)(r()%L):(int)(r()%7)-3; int i=r()%n,j=r()%n; auto M=[&](int x,int y){return ((x+y)%L+L)%L;};
       if(linked){a2[i]=M(a2[i],s);b2[i]=M(b2[i],s);} else switch(r()%3){case 0:a2[i]=M(a2[i],s);b2[j]=M(b2[j],s);break;case 1:a2[i]=M(a2[i],s);a2[j]=M(a2[j],-s);break;default:b2[i]=M(b2[i],s);b2[j]=M(b2[j],-s);}
       double e2=eval(a2,b2,false); ev++; double tt=Tm*(1-it/400.)+1e-6; if(e2<e||exp((e-e2)/tt)*4294967296.0>r()){a=a2;b=b2;e=e2;} 
       // ignore near-grid configurations
       bool trivial=false; if(e<glob&&!trivial){glob=e;ga_=a;gb_=b;} if(chrono::duration<double>(chrono::steady_clock::now()-t0).count()>secs)break; } }
 printf("n=%d linked=%d min slack %.5f after %ld evals\n",n,linked,glob,ev); eval(ga_,gb_,true); }
