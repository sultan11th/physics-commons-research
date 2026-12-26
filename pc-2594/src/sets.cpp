// Second, independent completeness test for the ridges of a facet K (row 1 or row 2). Works with vertex sets only.
// It takes the list A_K of ridge orbits as input and proves that it is complete. It never searches for new facets. If something is absent it stops with an error.
// build: g++ -O3 -march=native -std=c++17 -fopenmp -o sets sets.cpp
// usage: OMP_NUM_THREADS=n ./sets LIST.txt ROW HCLASSES RIDGES.rid [LIGHT=48]
// HCLASSES = none switches the separation rule off: then no facet is settled by Lemmas 5 and 6, only by recursion, count equality and Lemma 7.
// LIST.txt: 30 integers per facet. RIDGES.rid: per ridge orbit "class size 30 integers of the neighbour".
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <array>
#include <algorithm>
#include <map>
#include <unordered_map>
#include <unordered_set>
#include <string>
#include <fstream>
#include <sstream>
#include <mutex>
#include <memory>
#include <atomic>
#include <chrono>
#include <numeric>
#include <new>
#include <omp.h>
using namespace std; typedef int64_t ll; typedef __int128 LL; typedef uint64_t u64;
struct S4{ u64 w[4]={0,0,0,0}; bool has(int i)const{return w[i>>6]>>(i&63)&1;} void set(int i){w[i>>6]|=1ull<<(i&63);} int n()const{return __builtin_popcountll(w[0])+__builtin_popcountll(w[1])+__builtin_popcountll(w[2])+__builtin_popcountll(w[3]);}
  bool operator==(const S4&o)const{return !memcmp(w,o.w,32);} bool operator<(const S4&o)const{for(int i=0;i<4;i++)if(w[i]!=o.w[i])return w[i]<o.w[i];return false;}
  S4 operator&(const S4&o)const{S4 r;for(int i=0;i<4;i++)r.w[i]=w[i]&o.w[i];return r;} bool in(const S4&o)const{return !((w[0]&~o.w[0])|(w[1]&~o.w[1])|(w[2]&~o.w[2])|(w[3]&~o.w[3]));} };
struct HS{size_t operator()(const S4&s)const{u64 h=0x243F6A8885A308D3ull;for(int i=0;i<4;i++){h=(h^s.w[i])*0xFF51AFD7ED558CCDull;h^=h>>32;}return h;}};
[[noreturn]] void die(const string&s){printf("ERROR %s\n",s.c_str());fflush(stdout);_Exit(2);}
template<class F> inline void each(const S4&s,F f){for(int k=0;k<4;k++)for(u64 x=s.w[k];x;x&=x-1)f(64*k+__builtin_ctzll(x));}
// ---- the 512 points. A point is (a,b), a = 4 bits, b = 5 bits. Coordinates (1, a_x, b_y, a_x b_y) with values 0 and 1
int nv; vector<int> pt; vector<array<uint8_t,30>> X;                          // K: local index -> point, coordinates
const u64 Q=(1ull<<61)-1; inline u64 mulq(u64 a,u64 b){LL t=(LL)a*b;u64 r=(u64)(t&Q)+(u64)(t>>61);return r>=Q?r-Q:r;} u64 powq(u64 a,u64 e){u64 r=1;while(e){if(e&1)r=mulq(r,a);a=mulq(a,a);e>>=1;}return r;}
// rank >= t ? Exact, since a nonzero minor of a 0/1 matrix of order <= 30 is below 1.3e14 < 2^61-1
bool rankge(const S4&s,int t){ if(s.n()<t)return false; u64 E[30][30];int pc[30],k=0; bool ok=t<=0; each(s,[&](int v){ if(ok)return; u64 r[30];for(int i=0;i<30;i++)r[i]=X[v][i]; for(int j=0;j<k;j++){u64 c=r[pc[j]];if(c)for(int i=0;i<30;i++)if(E[j][i]){u64 y=mulq(c,E[j][i]);r[i]=r[i]>=y?r[i]-y:r[i]+Q-y;}}
    int p=0;while(p<30&&!r[p])p++; if(p==30)return; u64 iv=powq(r[p],Q-2);for(int i=0;i<30;i++)E[k][i]=mulq(r[i],iv);pc[k++]=p;if(k>=t)ok=true;}); return ok; }
int rnk(const S4&s){int t=0;while(rankge(s,t+1))t++;return t;}
// ---- double description, counts the facets of the hull of at most 64 points. Rays are given by their values on the points. -1 if more than cap rays
ll ddcount(const S4&s,int r,size_t cap){ vector<int> v;each(s,[&](int i){v.push_back(i);}); int n=v.size(); vector<vector<ll>> M(30,vector<ll>(n)); for(int i=0;i<30;i++)for(int j=0;j<n;j++)M[i][j]=X[v[j]][i];
  // fraction free Gauss-Jordan: afterwards row i is D times the i-th barycentric coordinate, which is the slack of the i-th facet of the start simplex
  vector<int> bas;ll D=1;int k=0; for(int j=0;j<n&&k<r;j++){int p=k;while(p<30&&!M[p][j])p++;if(p==30)continue;swap(M[p],M[k]);ll d=M[k][j];for(int i=0;i<30;i++)if(i!=k){ll f=M[i][j];for(int c=0;c<n;c++){LL q=(LL)d*M[i][c]-(LL)f*M[k][c];if(q%D)die("elimination");q/=D;if(q>(LL)1<<62||q<-((LL)1<<62))die("overflow");M[i][c]=(ll)q;}}D=d;bas.push_back(j);k++;} if(k!=r)die("rank in dd");
  struct R{vector<ll> s;u64 z;}; vector<R> L; u64 done=0;for(int j:bas)done|=1ull<<j; auto fin=[&](vector<ll>&s){ll g=0;for(ll x:s)g=__gcd(g,x<0?-x:x);for(ll&x:s)x/=g;}; for(int i=0;i<r;i++){R q;q.s=M[i];if(q.s[bas[i]]<0)for(ll&x:q.s)x=-x;fin(q.s);q.z=0;for(int j:bas)if(!q.s[j])q.z|=1ull<<j;L.push_back(q);}
  vector<int> ord;for(int j=0;j<n;j++)if(!(done>>j&1))ord.push_back(j);
  while(!ord.empty()){ size_t bi=0,bc=SIZE_MAX;for(size_t x=0;x<ord.size();x++){size_t a=0,b=0;for(auto&q:L){a+=q.s[ord[x]]>0;b+=q.s[ord[x]]<0;}if(a*b<bc){bc=a*b;bi=x;}} int j=ord[bi];ord.erase(ord.begin()+bi); // insert the point with the fewest pairs next
    vector<int> P,Ng;vector<R> nw;for(size_t i=0;i<L.size();i++){if(L[i].s[j]>0)P.push_back(i);else if(L[i].s[j]<0)Ng.push_back(i);}
    for(int a:P)for(int b:Ng){u64 c=L[a].z&L[b].z;if(__builtin_popcountll(c)<r-2)continue;bool adj=true;for(size_t i=0;i<L.size();i++)if((int)i!=a&&(int)i!=b&&!(c&~L[i].z)){adj=false;break;}if(!adj)continue; R q;q.s.resize(n);ll x=L[a].s[j],y=-L[b].s[j];for(int t=0;t<n;t++){LL w=(LL)y*L[a].s[t]+(LL)x*L[b].s[t];if(w>(LL)1<<62||w<-((LL)1<<62))die("overflow");q.s[t]=(ll)w;}fin(q.s);q.z=c|1ull<<j;nw.push_back(move(q));}
    for(size_t i=0;i<L.size();i++)if(L[i].s[j]>=0){if(L[i].s[j]==0)L[i].z|=1ull<<j;nw.push_back(move(L[i]));} L.swap(nw); done|=1ull<<j; if(L.size()>cap)return -1; }
  return L.size(); }
// ---- input data on K
typedef vector<uint8_t> Pm; vector<Pm> GK; vector<vector<int16_t>> SR;        // stabiliser of K on local indices, slack of the ridge functionals on K
struct Fc{S4 z;uint32_t id;uint16_t g;bool d;};                               // facet of a face: vertex set, neighbour = image of ridge functional id under g, d: lies in a facet of P from D
vector<vector<uint8_t>> GI; inline int slk(const Fc&f,int v){return SR[f.id][GI[f.g][v]];}
struct H1{S4 z;uint32_t q;}; vector<H1> HK; vector<vector<int16_t>> SH;       // facets from H, cut with K
inline S4 img(const Pm&p,const S4&s){S4 r;each(s,[&](int i){r.set(p[i]);});return r;}
int LIGHT=48; atomic<ll> nface{0},nsep{0},nchk{0},ndd{0},nmemo{0}; mutex mm; unordered_map<S4,ll,HS> memo; auto T0=chrono::steady_clock::now(); double now(){return chrono::duration<double>(chrono::steady_clock::now()-T0).count();}
S4 canK(const S4&s){S4 b=s;for(auto&p:GK){S4 t=img(p,s);if(t<b)b=t;}return b;}
struct Node{S4 I;int r;vector<int> st;vector<Fc> F;vector<uint32_t> os;ll total;};    // st: stabiliser (indices into GK), F: orbit representatives, os: orbit sizes, total: number of facets
S4 canN(const Node&N,const S4&s,uint32_t*os=nullptr){S4 b=s;uint32_t c=0;for(int g:N.st){S4 t=img(GK[g],s);if(t==s)c++;if(t<b)b=t;}if(os)*os=N.st.size()/c;return b;}
template<class Fn> void loop(size_t n,size_t grain,Fn f){ grain=max(grain,n/(20*omp_get_num_threads())+1); // libgomp runs a loop with more than 64 tasks per thread serially
  if(n<=grain){for(size_t i=0;i<n;i++)f(i);return;}
  #pragma omp taskloop grainsize(grain) default(shared)
  for(size_t i=0;i<n;i++)f(i); }
// orbit representatives under the stabiliser of N.I of a list of facets, flags are joined
void setlist(Node&N,vector<Fc>&A){ vector<S4> c(A.size());vector<uint32_t> o(A.size()); loop(A.size(),2000,[&](size_t i){c[i]=canN(N,A[i].z,&o[i]);}); unordered_map<S4,uint32_t,HS> m;m.reserve(A.size()*2);N.total=0;
  for(size_t i=0;i<A.size();i++){auto it=m.find(c[i]);if(it==m.end()){m[c[i]]=N.F.size();N.F.push_back(A[i]);N.os.push_back(o[i]);N.total+=o[i];}else if(A[i].d)N.F[it->second].d=true;} }
// Lemma 7: may the facets in W (indices of representatives, all images) stay unprocessed? all[v] = number of known facets through v
struct Imgs{map<int,vector<S4>> m;}; 
string why; // filled for the top level only
bool vertexrule(const Node&N,const vector<int>&W,const vector<ll>&all,Imgs&im){ vector<const S4*> L;vector<ll> c(nv,0); for(int w:W){auto&v=im.m[w];if(v.empty()){for(int g:N.st)v.push_back(img(GK[g],N.F[w].z));sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());if(v.size()!=N.os[w])die("orbit size");}for(auto&s:v){L.push_back(&s);each(s,[&](int x){c[x]++;});}}
  S4 B;int d=N.r-1; each(N.I,[&](int v){ if(all[v]>c[v]){ if(c[v]<d-1)return; S4 a=N.I;for(auto s:L)if(s->has(v)){a=a&*s;if(a.n()==1)break;} if(a.n()!=1)return; } B.set(v); }); bool top=N.r==29; if(!rankge(B,N.r-1)){if(top)why="B has "+to_string(B.n())+" vertices of rank "+to_string(rnk(B))+", needed "+to_string(N.r-1);return true;} for(auto&f:N.F)if(B.in(f.z)){if(top)why="B has "+to_string(B.n())+" vertices and lies in a known facet with "+to_string(f.z.n())+" vertices";return true;} return false; }
void complete(Node&N,int depth);
// facets of the face T = N.F[t].z of N.I: all T cap S'' with S'' a known facet of N.I. Proves that these are all facets of T
void child(const Node&N,int t,int depth){ const Fc T=N.F[t]; int r=N.r-1; vector<vector<Fc>> part((N.F.size()+999)/1000);
  vector<S4> TI(N.st.size());for(size_t a=0;a<N.st.size();a++){const Pm&q=GI[N.st[a]];TI[a]=img(q,T.z);} // images of T under the inverses: (g f) cap T = g (f cap g^-1 T)
  loop(part.size(),1,[&](size_t b){auto&o=part[b];for(size_t i=1000*b;i<min(N.F.size(),1000*(b+1));i++){const Fc&f=N.F[i];if(f.z.n()<r-1)continue;vector<S4> seen;for(size_t a=0;a<TI.size();a++){S4 w=f.z&TI[a];if(w.n()<r-1||w==TI[a])continue;int g=N.st[a];S4 u=img(GK[g],w);if(find(seen.begin(),seen.end(),u)!=seen.end())continue;seen.push_back(u);
        // image of the functional (id,h) under g is (id, g h)
        Fc q;q.z=u;q.id=f.id;q.d=f.d||T.d;q.g=0;extern vector<vector<uint16_t>> MU;q.g=MU[g][f.g];o.push_back(q);}}});
  vector<Fc> A;{size_t n=0;for(auto&p:part)n+=p.size();A.reserve(n);for(auto&p:part){A.insert(A.end(),p.begin(),p.end());vector<Fc>().swap(p);}} sort(A.begin(),A.end(),[](const Fc&a,const Fc&b){return a.z<b.z;}); size_t m=0;for(size_t i=0;i<A.size();i++){if(m&&A[m-1].z==A[i].z)A[m-1].d|=A[i].d;else A[m++]=A[i];}A.resize(m);
  vector<char> ok(m);loop(m,500,[&](size_t i){ok[i]=rankge(A[i].z,r-1);}); size_t k=0;for(size_t i=0;i<m;i++)if(ok[i])A[k++]=A[i];A.resize(k); ll n0=k;
  S4 key=canK(T.z); {lock_guard<mutex> l(mm);auto it=memo.find(key);if(it!=memo.end()){nmemo++;if(it->second!=n0)die("facet count differs from an equivalent face");return;}}
  if(T.z.n()<=LIGHT){ll c=ddcount(T.z,r,30000);if(c>=0){ndd++;if(c!=n0)die("double description finds "+to_string(c)+" facets, known "+to_string(n0));lock_guard<mutex> l(mm);memo[key]=n0;return;}}
  Node C;C.I=T.z;C.r=r;for(size_t g=0;g<GK.size();g++)if(img(GK[g],T.z)==T.z)C.st.push_back(g); setlist(C,A); vector<Fc>().swap(A); if(C.total!=n0)die("known facets of a face are not invariant"); complete(C,depth+1); lock_guard<mutex> l(mm);memo[key]=n0; }
void complete(Node&N,int depth){ nface++; double t0=now(); int r=N.r,cod=30-r; unordered_set<S4,HS> known; vector<S4> ck(N.F.size());loop(N.F.size(),2000,[&](size_t i){ck[i]=canN(N,N.F[i].z);});known.reserve(2*ck.size());for(auto&c:ck)known.insert(c);
  // distinct sets h cap I with at least r-2 points, with multiplicity and with the intersection of the h cap K
  struct HH{S4 z,all;int m;uint32_t q;};vector<HH> hs;{unordered_map<S4,int,HS> m;for(auto&h:HK){S4 u=h.z&N.I;if(u.n()<r-2)continue;auto it=m.find(u);if(it==m.end()){m[u]=hs.size();hs.push_back({u,h.z,1,h.q});}else{hs[it->second].m++;hs[it->second].all=hs[it->second].all&h.z;}}}
  if(depth==0){printf("  sets from H: %zu, t %.0f\n",hs.size(),now());fflush(stdout);}
  // case 1: facets T in a D facet. Lemma 6(c): only V = T cap h with more than cod facets from H through V, whose intersection is V, and rank r-2
  loop(N.F.size(),50,[&](size_t i){const Fc&T=N.F[i];if(!T.d)return;nsep++;int nt=T.z.n();vector<S4> seen; vector<const HH*> hc;for(auto&h:hs){int c=(h.z&T.z).n();if(c>=r-2)hc.push_back(&h);}
    for(auto h:hc){S4 V=h->z&T.z;int c=V.n();if(c==nt)continue; int cnt=0;S4 cl=hs.empty()?N.I:h->all;for(auto k:hc)if(V.in(k->z)){cnt+=k->m;cl=cl&k->all;} if(cnt<=cod||!(cl==V))continue; if(find(seen.begin(),seen.end(),V)!=seen.end())continue;seen.push_back(V);if(!rankge(V,r-2))continue; nchk++;
      ll bn=-1,bd=1;const auto&sh=SH[h->q];each(N.I,[&](int v){if(T.z.has(v))return;ll a=sh[v],b=slk(T,v);if(b<=0)die("slack");if(bn<0||a*bd<bn*b){bn=a;bd=b;}}); S4 Y=V;each(N.I,[&](int v){if(T.z.has(v))return;if((ll)sh[v]*bd==bn*slk(T,v))Y.set(v);}); if(!known.count(canN(N,Y)))die("UNKNOWN FACET next to a facet of case 1");}});
  if(depth==0){printf("  case 1 done, t %.0f\n",now());fflush(stdout);}
  // case 2: the others. Choose a set W for Lemma 7, heaviest first, and prove the completeness of the rest by recursion
  vector<int> q;for(size_t i=0;i<N.F.size();i++)if(!N.F[i].d)q.push_back(i); if(q.empty())return; vector<ll> all(nv,0);{vector<int> ob(nv,-1);vector<int> sz(nv,0);each(N.I,[&](int v){int m=v;for(int g:N.st)m=min(m,(int)GK[g][v]);ob[v]=m;sz[m]++;});vector<ll> t(nv,0);vector<int> c(nv);for(size_t i=0;i<N.F.size();i++){fill(c.begin(),c.end(),0);each(N.F[i].z,[&](int v){c[ob[v]]++;});for(int v=0;v<nv;v++)if(c[v])t[v]+=(ll)N.os[i]*c[v]/sz[v];}each(N.I,[&](int v){all[v]=t[ob[v]];});}
  sort(q.begin(),q.end(),[&](int a,int b){int x=N.F[a].z.n(),y=N.F[b].z.n();return x!=y?x>y:a<b;}); vector<int> W,rest;Imgs im; size_t fails=0; for(int i:q){W.push_back(i);if(N.F[i].z.n()<=LIGHT||fails>400||!vertexrule(N,W,all,im)){W.pop_back();rest.push_back(i);fails++;}}
  reverse(rest.begin(),rest.end()); if(depth==0){printf("[0] %zu orbits, %lld facets, case 1 done, case 2: %zu orbits, %zu left out by Lemma 7, %zu by recursion, t %.0f\n",N.F.size(),(long long)N.total,q.size(),W.size(),rest.size(),now());if(!W.empty()){vertexrule(N,W,all,im);printf("  Lemma 7: %s. Left out (vertices x orbit size):",why.c_str());for(int i:W)printf(" %dx%u",N.F[i].z.n(),N.os[i]);puts("");}fflush(stdout);}
  atomic<int> dn{0}; loop(rest.size(),1,[&](size_t i){child(N,rest[i],depth);int k=++dn;if(depth==0){printf("  %d/%zu closed: vertices %d, t %.0f (faces %lld, case 1 %lld, checks %lld, dd %lld, memo %lld)\n",k,rest.size(),N.F[rest[i]].z.n(),now(),(long long)nface.load(),(long long)nsep.load(),(long long)nchk.load(),(long long)ndd.load(),(long long)nmemo.load());fflush(stdout);}});
  if(depth==1){printf("    face with %d vertices, rank %d, %lld facets in %zu orbits complete, case 2: %zu, left out %zu, %.0f s\n",N.I.n(),r,(long long)N.total,N.F.size(),q.size(),W.size(),now()-t0);fflush(stdout);} }
vector<vector<uint16_t>> MU;
int main(int c,char**v){ if(c<5)return 1; if(c>5)LIGHT=atoi(v[5]); int row=atoi(v[2]);
  vector<array<int,30>> L;{ifstream f(v[1]);array<int,30> x;while(f>>x[0]){for(int i=1;i<30;i++)f>>x[i];L.push_back(x);}}
  // value of a functional (h_1..h_5,a) at the point with signs beta, lambda: a(lambda) - sum_y beta_y h_y(lambda), lambda = (1,l_1..l_4)
  auto val=[&](const array<int,30>&f,int a,int b){int s=0;for(int k=0;k<5;k++){int l=k==0?1:(a>>(k-1)&1?1:-1);int t=f[25+k];for(int y=0;y<5;y++)t-=(b>>y&1?1:-1)*f[5*y+k];s+=l*t;}return s;};
  nv=0;for(int b=0;b<32;b++)for(int a=0;a<16;a++)if(val(L[row],a,b)==0){pt.push_back(16*b+a);array<uint8_t,30> x;x[0]=1;for(int i=0;i<4;i++)x[1+i]=a>>i&1;for(int y=0;y<5;y++){x[5+y]=b>>y&1;for(int i=0;i<4;i++)x[10+4*y+i]=(a>>i&1)&(b>>y&1);}X.push_back(x);nv++;} if(nv>256)die("too many vertices");
  vector<int> loc(512,-1);for(int i=0;i<nv;i++)loc[pt[i]]=i; Node N;for(int i=0;i<nv;i++)N.I.set(i); N.r=rnk(N.I); if(N.r!=29)die("K is not a facet");
  // relabelings: maps of the 16 points a and of the 32 points b
  vector<array<int,16>> PA;vector<array<int,32>> PB;{vector<int> p={0,1,2,3};do for(int s=0;s<16;s++){array<int,16> m;for(int a=0;a<16;a++){int o=0;for(int i=0;i<4;i++)o|=(a>>i&1)<<p[i];m[a]=o^s;}PA.push_back(m);}while(next_permutation(p.begin(),p.end()));}{vector<int> p={0,1,2,3,4};do for(int s=0;s<32;s++){array<int,32> m;for(int a=0;a<32;a++){int o=0;for(int i=0;i<5;i++)o|=(a>>i&1)<<p[i];m[a]=o^s;}PB.push_back(m);}while(next_permutation(p.begin(),p.end()));}
  for(auto&A:PA)for(auto&B:PB){Pm m(nv);bool ok=true;for(int i=0;i<nv&&ok;i++){int j=loc[16*B[pt[i]>>4]+A[pt[i]&15]];if(j<0)ok=false;else m[i]=j;}if(ok)GK.push_back(m);} if(GK.size()>65535)die("group");
  {map<Pm,int> ix;for(size_t g=0;g<GK.size();g++)ix[GK[g]]=g;if(ix.size()!=GK.size())die("group acts with a kernel");GI.assign(GK.size(),Pm(nv));MU.assign(GK.size(),vector<uint16_t>(GK.size()));for(size_t g=0;g<GK.size();g++){for(int i=0;i<nv;i++)GI[g][GK[g][i]]=i;for(size_t h=0;h<GK.size();h++){Pm m(nv);for(int i=0;i<nv;i++)m[i]=GK[g][GK[h][i]];MU[g][h]=ix.at(m);}}} int e=0;for(size_t g=0;g<GK.size();g++){bool id=true;for(int i=0;i<nv;i++)id&=GK[g][i]==i;if(id)e=g;} for(size_t g=0;g<GK.size();g++)N.st.push_back(g);
  // H: all images of the classes in HCLASSES
  bool nosep=string(v[3])=="none"; vector<char> isH(L.size(),nosep);if(!nosep){stringstream ss(v[3]);string t;while(getline(ss,t,','))isH[stoi(t)]=1;} if(!isH[row]||!isH[0])die("H must contain K and positivity");
  {set_new_handler([]{die("memory");});unordered_set<string> sn;for(size_t k=0;k<L.size();k++)if(isH[k]&&!nosep){vector<int> s(512);for(int b=0;b<32;b++)for(int a=0;a<16;a++){s[16*b+a]=val(L[k],a,b);if(s[16*b+a]<0||s[16*b+a]>255)die("slack above 255 in H");}for(auto&A:PA)for(auto&B:PB){string t(512,0);for(int b=0;b<32;b++)for(int a=0;a<16;a++)t[16*b+a]=(char)s[16*B[b]+A[a]];if(sn.insert(t).second){S4 z;vector<int16_t> q(nv);for(int i=0;i<nv;i++){q[i]=(unsigned char)t[pt[i]];if(!q[i])z.set(i);}HK.push_back({z,(uint32_t)SH.size()});SH.push_back(q);}}}}
  // ridges
  vector<Fc> A;{ifstream f(v[4]);ll cl,sz;array<int,30> x;ll sum=0;while(f>>cl>>sz){for(int i=0;i<30;i++)f>>x[i];if(cl<0||cl>=(ll)L.size())die("class");vector<int16_t> s(nv);S4 z;for(int i=0;i<nv;i++){int q=val(x,pt[i]&15,pt[i]>>4);if(q<0||q>32000)die("not valid");s[i]=q;if(!q)z.set(i);}A.push_back({z,(uint32_t)SR.size(),(uint16_t)e,!isH[cl]});SR.push_back(s);sum+=sz;}
    #pragma omp parallel for schedule(dynamic,1000)
    for(size_t i=0;i<A.size();i++)if(!rankge(A[i].z,28))die("not a ridge");
    #pragma omp parallel
    #pragma omp single
    setlist(N,A); if(N.F.size()!=A.size()||N.total!=sum)die("orbits"); }
  printf("row %d: %d vertices, stabiliser %zu, facets in H %zu, ridge orbits %zu, ridges %lld, t %.0f\n",row,nv,GK.size(),HK.size(),N.F.size(),(long long)N.total,now());fflush(stdout);
  #pragma omp parallel
  #pragma omp single
  complete(N,0);
  printf("COMPLETE row %d: the %zu ridge orbits (%lld ridges) are all ridges. faces %lld, case 1 %lld, checks %lld, dd %lld, memo %lld, t %.0f\n",row,N.F.size(),(long long)N.total,(long long)nface.load(),(long long)nsep.load(),(long long)nchk.load(),(long long)ndd.load(),(long long)nmemo.load(),now()); }
