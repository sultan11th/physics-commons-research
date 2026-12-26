#pragma once
#include <bits/stdc++.h>
typedef long long ll; typedef __int128 LL; typedef std::vector<ll> V;
struct Overflow{}; struct Limit{};
static inline ll ck(LL x){ if(x>(LL)4e18||x<-(LL)4e18) throw Overflow(); return (ll)x; }
static inline void primit(V&v){ ll g=0; for(ll x:v) g=std::__gcd(g,x<0?-x:x); if(g>1) for(ll&x:v) x/=g; }
static inline ll dot(const V&a,const V&b){ LL s=0; for(size_t i=0;i<a.size();i++) s+=(LL)a[i]*b[i]; return ck(s);}
template<int W> struct Bits{ uint64_t w[W]={}; void set(int i){w[i>>6]|=1ull<<(i&63);} bool has(int i)const{return w[i>>6]>>(i&63)&1;}
  int cnt()const{int c=0;for(int i=0;i<W;i++)c+=__builtin_popcountll(w[i]);return c;}
  Bits operator&(const Bits&o)const{Bits r;for(int i=0;i<W;i++)r.w[i]=w[i]&o.w[i];return r;}
  bool sub(const Bits&o)const{for(int i=0;i<W;i++)if(w[i]&~o.w[i])return false;return true;} };
template<int W> struct Ray{ V x; Bits<W> z; };
// extreme rays of {x in R^n: A x >= 0}, exact integers. A must have rank n.
template<int W> std::vector<Ray<W>> dd(const std::vector<V>&A,int n,size_t limit){
  int m=A.size(); std::vector<int> bas; std::vector<char> used(m,0);
  // greedy basis with fraction-free elimination, tracking the inverse
  std::vector<std::vector<LL>> E; std::vector<int> piv;
  auto red=[&](std::vector<LL> r){ for(size_t k=0;k<E.size();k++){ LL c=r[piv[k]]; if(!c)continue; LL p=E[k][piv[k]]; LL g=0; for(int j=0;j<2*n;j++){ r[j]=r[j]*p-E[k][j]*c; LL a=r[j]<0?-r[j]:r[j]; while(a){LL t=g%a;g=a;a=t;} } if(g>1)for(auto&x:r)x/=g; for(auto&x:r)ck(x);} return r; };
  for(int i=0;i<m&&(int)E.size()<n;i++){ std::vector<LL> r(2*n,0); for(int j=0;j<n;j++)r[j]=A[i][j]; r[n+E.size()]=1; r=red(r); int p=-1; for(int j=0;j<n;j++)if(r[j]){p=j;break;} if(p<0)continue;
    if(r[p]<0)for(auto&x:r)x=-x; E.push_back(r); piv.push_back(p); bas.push_back(i); used[i]=1; }
  if((int)E.size()<n) throw std::runtime_error("not pointed");
  for(int k=n-1;k>=0;k--) for(int l=0;l<k;l++){ LL c=E[l][piv[k]]; if(!c)continue; LL p=E[k][piv[k]],g=0; for(int j=0;j<2*n;j++){E[l][j]=E[l][j]*p-E[k][j]*c; LL a=E[l][j]<0?-E[l][j]:E[l][j]; while(a){LL t=g%a;g=a;a=t;}} if(g>1)for(auto&x:E[l])x/=g; for(auto&x:E[l])ck(x);}
  // now E[k]: piv[k] unit * p_k, right block R: x_{piv k} = sum_j R[k][j] y_j / p_k ; column j of the inverse is ray j
  std::vector<Ray<W>> R;
  LL lc=1; for(int k=0;k<n;k++){ LL p=E[k][piv[k]],a=lc,b=p; while(b){LL t=a%b;a=b;b=t;} lc=lc/a*p; ck(lc);}
  for(int j=0;j<n;j++){ Ray<W> r; r.x.assign(n,0); for(int k=0;k<n;k++) r.x[piv[k]]=ck(E[k][n+j]*(lc/E[k][piv[k]])); primit(r.x); for(int k=0;k<n;k++) if(k!=j) r.z.set(bas[k]); R.push_back(r);}
  std::vector<int> rest; for(int i=0;i<m;i++)if(!used[i])rest.push_back(i);
  while(!rest.empty()){
    // choose the row that creates fewest candidate pairs
    size_t bi=0; double bc=1e300; std::vector<ll> bv;
    for(size_t q=0;q<rest.size();q++){ double P=0,N=0; std::vector<ll> v(R.size()); for(size_t i=0;i<R.size();i++){v[i]=dot(A[rest[q]],R[i].x); if(v[i]>0)P++; else if(v[i]<0)N++;} double c=P*N-1e-3*N; if(c<bc){bc=c;bi=q;bv=v;} if(R.size()>3000&&q>=12)break; }
    int row=rest[bi]; rest.erase(rest.begin()+bi);
    std::vector<int> P,N; std::vector<Ray<W>> S; for(size_t i=0;i<R.size();i++){ if(bv[i]>0)P.push_back(i); else if(bv[i]<0)N.push_back(i); else R[i].z.set(row);}
    for(size_t i=0;i<R.size();i++) if(bv[i]>=0) S.push_back(R[i]);
    std::vector<std::vector<int>> inv(m); for(size_t i=0;i<R.size();i++)for(int k=0;k<W;k++){uint64_t q=R[i].z.w[k]; while(q){inv[64*k+__builtin_ctzll(q)].push_back(i); q&=q-1;}}
    for(int a:P)for(int b:N){ Bits<W> c=R[a].z&R[b].z; if(c.cnt()<n-2)continue; bool ok=true; const std::vector<int>*bl=nullptr; for(int k=0;k<W;k++){uint64_t q=c.w[k]; while(q){auto&l=inv[64*k+__builtin_ctzll(q)]; if(!bl||l.size()<bl->size())bl=&l; q&=q-1;}} if(bl){for(int i:*bl) if(i!=a&&i!=b&&c.sub(R[i].z)){ok=false;break;}} else ok=R.size()==2; if(!ok)continue;
      Ray<W> r; r.x.resize(n); ll g=std::__gcd(bv[a],-bv[b]); ll u=-bv[b]/g,w=bv[a]/g; for(int j=0;j<n;j++) r.x[j]=ck((LL)u*R[a].x[j]+(LL)w*R[b].x[j]); primit(r.x); r.z=c; r.z.set(row); S.push_back(r); if(S.size()>limit) throw Limit(); }
    R.swap(S);
  }
  return R;
}
// ---- Bell part. x = (h_1..h_ny, a), each 5 coefficients on (1,l1..l4). Constraint a(l) - sum_y b_y h_y(l) >= 0.
static int LM[16][5]; static int GP[384][4],GS[384][4];
static void initB(){ for(int i=0;i<16;i++){LM[i][0]=1; for(int j=0;j<4;j++)LM[i][1+j]=(i>>(3-j)&1)?1:-1;} int p[4]={0,1,2,3},c=0; do{ for(int s=0;s<16;s++){for(int j=0;j<4;j++){GP[c][j]=p[j];GS[c][j]=(s>>j&1)?-1:1;} c++;} }while(std::next_permutation(p,p+4)); }
static inline ll pack(const ll*h){ ll k=0; for(int i=0;i<5;i++){ if(h[i]>=2048||h[i]<-2048) throw Overflow(); k=k*4096+(h[i]+2048);} return k; }
static inline void act(int g,const ll*h,ll*o){ o[0]=h[0]; for(int j=0;j<4;j++)o[1+j]=GS[g][j]*h[1+GP[g][j]]; }
static V canonB(const V&x,int ny){ ll o[5]; ll ka[384]; ll mn=LLONG_MAX; for(int g=0;g<384;g++){act(g,&x[5*ny],o);ka[g]=pack(o);mn=std::min(mn,ka[g]);}
  V best; for(int g=0;g<384;g++) if(ka[g]==mn){ V k(1+ny); k[0]=mn; for(int y=0;y<ny;y++){act(g,&x[5*y],o); int s=0; for(int i=0;i<5&&!s;i++)s=o[i]>0?1:o[i]<0?-1:0; if(s<0)for(int i=0;i<5;i++)o[i]=-o[i]; k[1+y]=pack(o);} std::sort(k.begin()+1,k.end()); if(best.empty()||k<best)best=k;} return best; }
struct VH{ size_t operator()(const V&v)const{ size_t h=1469598103934665603ull; for(ll x:v){h^=(size_t)x*0x9E3779B97F4A7C15ull; h=(h<<31|h>>33)*0xBF58476D1CE4E5B9ull;} return h;} };
