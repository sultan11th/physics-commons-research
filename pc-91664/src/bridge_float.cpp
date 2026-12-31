// weighted bridges of span S (x-direction), horizontal weight x, vertical r*x. float probe
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u; 
struct T{int from,to;int e;}; // e: 0 none 1 top 2 right 3 both ; to=-1 complete
struct TM{int S; vector<vector<T>> tr; vector<int> n; int empty0;
 static int g(u s,int p){return (s>>(3*p))&7;} static u st(u s,int p,int v){return (s&~(7ULL<<(3*p)))|((u)v<<(3*p));}
 static int partner(u s,int p){int v=g(s,p),d=v==1?1:-1,c=0;for(int q=p;;q+=d){int w=g(s,q);if(w==1)c++;if(w==2)c--;if(c==0)return q;}}
 TM(int S):S(S){ // rows: states at row start: pos0=0 (left edge), pos i = bottom of col i
  vector<unordered_map<u,int>> id(S+1); vector<vector<u>> L(S+1); tr.resize(S);
  id[0][0]=0;L[0].push_back(0); vector<size_t> done(S,0); bool ch=true;
  auto get=[&](int k,u s){auto it=id[k].find(s);if(it!=id[k].end())return it->second;int j=L[k].size();id[k][s]=j;L[k].push_back(s);return j;};
  while(ch){ch=false;for(int i=1;i<=S;i++){for(;done[i-1]<L[i-1].size();done[i-1]++){ch=true;int f=done[i-1];u s=L[i-1][f];
   int a=g(s,i-1),b=g(s,i);bool h3=false,h4=false;for(int q=0;q<=S;q++){h3|=g(s,q)==3;h4|=g(s,q)==4;}
   u z=st(st(s,i-1,0),i,0);
   auto out=[&](u t,int e){ if(i==S){ if(g(t,S))return; t<<=3; if(t==0)return; tr[i-1].push_back({f,get(0,t),e});} else tr[i-1].push_back({f,get(i,t),e});};
   auto comp=[&](u t){if(t==0)tr[i-1].push_back({f,-1,0});};
   bool cs=(i==1&&!h3),ce=(i==S&&!h4);
   if(!a&&!b){ if(i==S&&z==0){} else out(z,0); out(st(st(z,i-1,1),i,2),3);
     if(cs){out(st(z,i-1,3),1);out(st(z,i,3),2);} if(ce){out(st(z,i-1,4),1);} if(cs&&ce)comp(z);}
   else if(!a||!b){int v=a?a:b,p=a?i-1:i; out(st(z,i-1,v),1);out(st(z,i,v),2);
     if(cs){if(v==4)comp(z);else {out(st(z,partner(s,p),3),0);}}
     if(ce){if(v==3)comp(z);else {out(st(z,partner(s,p),4),0);}} }
   else { if(a==1&&b==2)continue; if(a>=3&&b>=3){comp(z);continue;}
     if(a>=3){out(st(z,partner(s,i),a),0);} else if(b>=3){out(st(z,partner(s,i-1),b),0);}
     else if(a==2&&b==1)out(z,0); else if(a==1){int q=partner(s,i);out(st(z,q,1),0);} else {int q=partner(s,i-1);out(st(z,q,2),0);} }
  }}}
  for(int k=0;k<S;k++)n.push_back(L[k].size());
 }
 double eval(double x,double r){vector<double> v(n[0],0.0),w;v[0]=1;double tot=0;double W[4]={1,x,r*x,r*x*x};
  for(int it=0;it<100000;it++){double add=0;for(int k=0;k<S;k++){int m=k+1<S?n[k+1]:n[0];w.assign(m,0.0);
    for(auto&t:tr[k]){double q=v[t.from]*W[t.e];if(t.to<0)add+=q;else w[t.to]+=q;}v.swap(w);}
   tot+=add; if(it>5&&add<1e-13*tot)break; if(tot>1e6)return 1e6;} return tot*x*r;}
};
int main(int c,char**a){int M=atoi(a[1]);vector<TM*> t;double rs[4]={.1,.25,.5,.75},prev[4]={1.18,1.42,1.78,2.10};
 for(int S=1;S<=M;S++){t.push_back(new TM(S));printf("S=%d states=%d",S,t.back()->n[0]);
  for(int j=0;j<4;j++){double r=rs[j];auto F=[&](double mu){double x=1/mu;vector<double>B(S+1),A(S+1);B[0]=1;double s=0;
     for(int k=1;k<=S;k++){B[k]=t[k-1]->eval(x,r);A[k]=B[k];for(int i=1;i<k;i++)A[k]-=A[i]*B[k-i];s+=A[k];}return s-1;};
   double m0=prev[j],m1=m0*1.004,f0=F(m0),f1=F(m1);for(int i=0;i<6&&fabs(m1-m0)>1e-9;i++){double m2=m1-f1*(m1-m0)/(f1-f0);m0=m1;f0=f1;m1=m2;f1=F(m1);}
   prev[j]=m1;printf("  r=%.2f mu>=%.7f",r,m1);}
  puts("");fflush(stdout);}
}
