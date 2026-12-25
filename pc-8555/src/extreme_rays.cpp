// usage: ext m n umode v1 v2 ... (each v a comma list of nonneg ints). doubles, exploratory
#include <bits/stdc++.h>
using namespace std; typedef double D; int m,n,d,um; vector<vector<D>> G; 
struct Lev{int c;D v;}; // counts, increasing value
D worstv=0; string worsts; long cnt=0,bad=0; map<string,D> top_;
static D low(const vector<Lev>&L,int a,int b,D g){ // sum of min(lam,g) over positions [a,b) from bottom
  D s=0;int p=0; for(auto&l:L){int x=max(a,p),y=min(b,p+l.c); if(y>x)s+=(y-x)*min(l.v,g); p+=l.c;} return s;}
vector<vector<D>> TA,TB; double H3=4; 
vector<vector<D>> rd(int M){ifstream f("runs/tab"+to_string(M)); int a,NU; f>>a>>NU; vector<vector<D>>T(M+1,vector<D>(NU+1,0)); for(int k=0;k<=NU;k++)T[0][k]=1; for(int i=1;i<M;i++)for(auto&x:T[i])f>>x; return T;}
static D side(const vector<D>&blk,const vector<vector<D>>&T,int u){ int M=blk.size(); D prev=1,s=0; for(int f=0;f<M;f++){ D t=f+1<M?min(prev,T[f+1][u]):0; s+=(prev-t)*blk[f]; prev=t;} return s;}

static D nrm(const vector<vector<D>>&T,int M,int u){ // max sum omega^2 given tails, convex hull of tails
  vector<D> P(M+1); P[0]=0; D prev=1; for(int f=1;f<=M;f++){D t=f<M?min(prev,T[f][u]):0; P[f]=1-t; prev=t;}
  D s=0; int i=0; while(i<M){ int bj=i+1; D bs=-1; for(int j=i+1;j<=M;j++){D q=(P[j]-P[i])/(j-i); if(q>=bs-1e-15){bs=q;bj=j;}} s+=bs*bs*(bj-i); i=bj;} return s-1.0/M;}

void eval(vector<Lev>&L){ cnt++; D x1=0,x2=0; for(auto&l:L){x1+=l.c*l.v;x2+=l.c*l.v*l.v;} D mu=x1/d, De=x2/d/mu/mu-1, X=1-low(L,0,n,1e30)/n/mu, Y=1-low(L,0,m,1e30)/m/mu, k=(m-1.0)/(n-1);
  auto h=[&](D y){ D x=min((1-y)/2,X); return (1-x)*(1-y)+x*x+k*y*y;}; D mn=1e9; for(D y:{0.0,Y,1-2*X,(1-X)/(2*k),k>.25?1/(4*k-1):0.0}) mn=min(mn,h(max(0.0,min(Y,y))));
  D res=(m+1)*De/mn; if(res>1+1e-9)bad++; if(res>worstv*0.97){string t; char bf[90]; D lo=L[0].v>1e-9?L[0].v:1; for(auto&l:L){sprintf(bf,"%.4g^%d ",l.v/lo,l.c);t+=bf;} sprintf(bf,"[X %.2f Y %.2f De %.4f h %.3f]",X,Y,De,mn);t+=bf; top_[t]=res; if(res>worstv)worstv=res;} }
void ray(vector<int> S,vector<D> x){ // positive combination of top-i indicators; check all constraints
  for(auto&g:G){D s=0;for(size_t a=0;a<S.size();a++)s+=g[S[a]]*x[a]; if(s<-1e-9)return;}
  vector<Lev>L; D v=0; int prev=d; vector<int>o(S.size()); iota(o.begin(),o.end(),0); sort(o.begin(),o.end(),[&](int a,int b){return S[a]>S[b];});
  for(int a:o){ if(S[a]<prev)L.push_back({prev-S[a],v}); v+=x[a]; prev=S[a]; } L.push_back({prev,v}); eval(L);}
int main(int c,char**a){ m=atoi(a[1]);n=atoi(a[2]);um=atoi(a[3]);d=m*n; if(um==1){TA=rd(m);TB=rd(n);} else {TA.assign(m+1,vector<D>(21,0));TB.assign(n+1,vector<D>(21,0));TA[0].assign(21,1);TB[0].assign(21,1);} if(getenv("H3"))H3=atof(getenv("H3"));
  for(int q=4;q<c;q++){ stringstream ss(a[q]); string t; vector<D>v; while(getline(ss,t,','))v.push_back(atof(t.c_str())); vector<D>mu; for(size_t i=0;i<v.size();i++){mu.push_back(v[i]*v[i]);for(size_t j=0;j<i;j++){mu.push_back(v[i]*v[j]);mu.push_back(-v[i]*v[j]);}} while((int)mu.size()<d)mu.push_back(0); sort(mu.begin(),mu.end()); vector<D>g(d+1);for(int i=0;i<d;i++)g[i+1]=g[i]+mu[i]; G.push_back(g);} 
  int K=G.size(); for(int i=1;i<=d;i++)ray({i},{1});
  for(int k=0;k<K;k++)for(int i=1;i<=d;i++)for(int j=i+1;j<=d;j++){D p=G[k][i],q=G[k][j]; if(p*q<-1e-12)ray({i,j},{fabs(q),fabs(p)});}
  for(int k=0;k<K;k++)for(int l=k+1;l<K;l++)for(int i=1;i<=d;i++)for(int j=i+1;j<=d;j++)for(int h=j+1;h<=d;h++){D*p=&G[k][0],*q=&G[l][0]; D x=p[j]*q[h]-p[h]*q[j],y=p[h]*q[i]-p[i]*q[h],z=p[i]*q[j]-p[j]*q[i]; if(x<0)x=-x,y=-y,z=-z; if(x>1e-12&&y>1e-12&&z>1e-12)ray({i,j,h},{x,y,z});}
  if(getenv("K3"))for(int k=0;k<K;k++)for(int l=k+1;l<K;l++)for(int r=l+1;r<K;r++)for(int i=1;i<=d;i++)for(int j=i+1;j<=d;j++)for(int h=j+1;h<=d;h++)for(int e=h+1;e<=d;e++){ int S[4]={i,j,h,e}; D x[4]; D*R[3]={&G[k][0],&G[l][0],&G[r][0]}; bool ok=true; for(int z=0;z<4&&ok;z++){int t[3],u=0;for(int y=0;y<4;y++)if(y!=z)t[u++]=S[y]; D dt=R[0][t[0]]*(R[1][t[1]]*R[2][t[2]]-R[1][t[2]]*R[2][t[1]])-R[0][t[1]]*(R[1][t[0]]*R[2][t[2]]-R[1][t[2]]*R[2][t[0]])+R[0][t[2]]*(R[1][t[0]]*R[2][t[1]]-R[1][t[1]]*R[2][t[0]]); x[z]=(z%2?-dt:dt); if(fabs(x[z])<1e-12||x[z]*x[0]<=0)ok=false;} if(!ok)continue; ray({i,j,h,e},{fabs(x[0]),fabs(x[1]),fabs(x[2]),fabs(x[3])});}
  printf("%d %d um=%d nK=%d rays=%ld bad=%ld worst=%.4f",m,n,um,K,cnt,bad,worstv); int s=0; vector<pair<D,string>>v; for(auto&p:top_)v.push_back({p.second,p.first}); sort(v.rbegin(),v.rend()); for(auto&p:v)if(s++<3)printf(" | %.3f %s",p.first,p.second.c_str()); puts("");}
