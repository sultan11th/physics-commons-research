// Ridges of heavy facets by recursive adjacency decomposition with a bank of solved faces.
// build: g++ -O3 -march=native -std=c++17 -pthread -o rec12 rec12.cpp (AVX vector units recommended)
// args: list.txt IDX THREADS 52 82 OUTPREFIX 2000 HCLASSES [KNOWNPREFIX 40 [BANKFILES]]
// list.txt has one facet per line: 30 integers (h_1..h_5, a), see proof.md, section 2. HCLASSES: 0,1,2 for row 2 and 0,1 for row 1.
// KNOWNPREFIX_IDX.known stores the set of start facets. It is written if it does not exist and read if it does.
// output OUTPREFIX_IDX.rid: one line per ridge orbit with the neighbouring class (-1 = not in the list), the orbit size and the neighbour (30 integers)
#include "dd.h"
#include <thread>
#include <mutex>
#include <atomic>
#include <memory>
typedef Bits<8> B; typedef std::vector<uint16_t> P; const int N=30;
std::vector<V> VT,pool; int TC,TH,NT,TD=40;size_t DL=12000; size_t LIM=3000000;
struct HB{size_t operator()(const B&b)const{size_t h=7;for(int i=0;i<8;i++){h^=b.w[i];h=(h<<29|h>>35)*0x9E3779B97F4A7C15ull;}return h;}};
struct EB{bool operator()(const B&a,const B&b)const{return !memcmp(a.w,b.w,64);}};
typedef std::unordered_set<B,HB,EB> SB;
std::vector<int> els(const B&b){std::vector<int> r;for(int k=0;k<8;k++){uint64_t q=b.w[k];while(q){r.push_back(64*k+__builtin_ctzll(q));q&=q-1;}}return r;}
bool pref(const B&a,const B&b){for(int k=0;k<8;k++){uint64_t d=a.w[k]^b.w[k];if(d)return a.w[k]&(d&-d);}return false;}
// ---------- group elements: (alice g, bob element m)
std::vector<std::array<int,32>> BM; std::vector<std::array<int,6>> BI; int lp[384][16];
struct El{int g,m;};
P perm(El e){P p(512);for(int i=0;i<512;i++)p[i]=16*BM[e.m][i>>4]+lp[e.g][i&15];return p;}
V actV(El e,const V&f){V n(N,0);for(int y=0;y<6;y++){int t=y<5?BI[e.m][y]:5;ll s=(y<5&&(BI[e.m][5]>>t&1))?-1:1;const ll*h=&f[5*y];ll*o=&n[5*t];o[0]=s*h[0];for(int j=0;j<4;j++)o[1+GP[e.g][j]]=s*GS[e.g][j]*h[1+j];}return n;}
struct Grp{ std::vector<P> el; bool ix=false; std::vector<int> om; std::vector<std::vector<int>> to; std::vector<int> orb;
  void fin(){ om.assign(512,512); for(auto&p:el)for(int e=0;e<512;e++)om[e]=std::min(om[e],(int)p[e]); ix=el.size()>8; if(ix){to.assign(512,{});for(size_t q=0;q<el.size();q++)for(int e=0;e<512;e++)if(el[q][e]==om[e])to[e].push_back(q);} } };
B canonG(const B&b,const Grp&G,size_t*stab=nullptr){auto e=els(b);B best;size_t st=0;bool f=true;auto tr=[&](const P&p){B x;for(int i:e)x.set(p[i]);if(f||pref(x,best)){best=x;f=false;st=1;}else if(EB()(x,best))st++;};
  if(G.ix){int r=512;for(int i:e)r=std::min(r,G.om[i]);for(int i:e)if(G.om[i]==r)for(int q:G.to[i])tr(G.el[q]);}else for(auto&p:G.el)tr(p); if(stab)*stab=st;return best;}
B zero(const V&f,const B&in){B r;for(int i:els(in))if(dot(VT[i],f)==0)r.set(i);return r;}
int rnk(const B&b,std::vector<int>*cols=nullptr){ // rank over a 61 bit prime field; entries +-1, all minors of order <=30 are below 30^15<2^74, see note in proof; pivots recorded
  const ll p=2305843009213693951ll; std::vector<std::vector<ll>> E;std::vector<int> pv; auto mul=[&](ll a,ll b){return (ll)((LL)a*b%p);}; auto inv=[&](ll a){ll r=1,e=p-2;while(e){if(e&1)r=mul(r,a);a=mul(a,a);e>>=1;}return r;};
  for(int i:els(b)){std::vector<ll> r(N);for(int j=0;j<N;j++)r[j]=(VT[i][j]%p+p)%p;for(size_t k=0;k<E.size();k++){ll c=r[pv[k]];if(c)for(int j=0;j<N;j++)r[j]=(r[j]+mul(p-c,E[k][j]))%p;}int q=-1;for(int j=0;j<N;j++)if(r[j]){q=j;break;}if(q<0)continue;ll v=inv(r[q]);for(auto&x:r)x=mul(x,v);E.push_back(r);pv.push_back(q);if((int)E.size()==N)break;}
  if(cols){*cols=pv;std::sort(cols->begin(),cols->end());} return E.size();}
// exact test rank(b) >= target on 0/1 coordinates (1, a_x, b_y, a_x b_y). A nonzero minor of order <= 30 of a 0/1 matrix is at most 31^15.5/2^30 < 1.3e14,
// which is smaller than the product of the two primes, so it is nonzero modulo one of them
alignas(64) static double UT[512][32]; const double PR[2]={67108859.0,67108837.0};
bool rankge(const B&b,int target){ alignas(64) double E[30][32],r[32]; for(int w=0;w<2;w++){ double p=PR[w],ip=1/p; int pv[30],n=0;
  for(int k=0;k<8;k++){uint64_t q=b.w[k];while(q){int i=64*k+__builtin_ctzll(q);q&=q-1; for(int j=0;j<32;j++)r[j]=UT[i][j];
    for(int e=0;e<n;e++){double c=r[pv[e]];if(c==0)continue;double P=E[e][pv[e]];for(int j=0;j<32;j++){double x=r[j]*P-E[e][j]*c;x-=p*std::floor(x*ip);x+=x<0?p:0.0;x-=x>=p?p:0.0;r[j]=x;}}
    int z=-1;for(int j=0;j<30;j++)if(r[j]!=0){z=j;break;} if(z<0)continue; for(int j=0;j<32;j++)E[n][j]=r[j];pv[n++]=z;if(n>=target)return true;}} } return false;}
struct Fac{V f;B z;bool d=false;};
std::vector<Fac> HF; std::vector<char> HC; std::unordered_map<V,int,VH> K; V FTOP; bool SEP=true,REV=getenv("REV")!=nullptr; std::string KD,BK; std::atomic<size_t> nsep{0},nchk{0};
V rotate(const V&f,const V&g,const B&I){LL tn=0,td=0;for(int i:els(I)){ll s=dot(VT[i],f);if(s>0){ll q=-dot(VT[i],g);if(!td||(LL)q*td>tn*(LL)s){tn=q;td=s;}}}V n(N);for(int i=0;i<N;i++)n[i]=ck(td*g[i]+tn*f[i]);primit(n);return n;}
std::atomic<size_t> nd{0};
std::vector<Fac> direct(const B&I,const std::vector<int>&c,size_t lim=3000000){nd++;auto e=els(I);std::vector<V> A;for(int i:e){V r;for(int j:c)r.push_back(VT[i][j]);A.push_back(r);}auto R=dd<8>(A,c.size(),lim);std::vector<Fac> o;for(auto&r:R){Fac f;f.f.assign(N,0);for(size_t j=0;j<c.size();j++)f.f[c[j]]=r.x[j];for(int k:els(r.z))f.z.set(e[k]);o.push_back(f);}return o;}
std::vector<Fac> sample(const B&I){std::vector<int> c;int r=rnk(I,&c);if(I.cnt()<=std::min(TC,48))return direct(I,c);
  std::vector<Fac> cand;for(auto&p:pool){B z=zero(p,I);if(z.cnt()<I.cnt()&&z.cnt()>=r-1&&rnk(z)==r-1)cand.push_back({p,z});} if(cand.empty())throw std::runtime_error("no start facet");
  std::stable_sort(cand.begin(),cand.end(),[](const Fac&a,const Fac&b){return a.z.cnt()<b.z.cnt();}); Fac f=cand[0]; auto S=sample(f.z); std::vector<Fac> o; SB u; for(auto&g:S){V n=rotate(f.f,g.f,I);B z=zero(n,I);if(u.insert(z).second)o.push_back({n,z});} return o;}
// stopping rule: at most r-2 unprocessed facets, or all unprocessed facets share a vertex
// Vertex rule (Lemma 7 in proof.md). A vertex v of an unknown facet that lies in a processed facet lies in at least r-2 unprocessed facets, and their intersection is {v}.
// B = set of the vertices that satisfy this or lie in no processed facet. Closed if rank(B) < r-1 or if B lies in a known facet. All images under G are counted.
int lastB=0; std::string lastC;
bool stop(const std::vector<Fac>&F,const std::vector<char>&dn,const std::vector<int>&pend,const std::vector<size_t>&os,const Grp&G,const B&I,int r,size_t&tot){
  tot=0;for(int i:pend)tot+=os[i]; std::vector<int> e=els(I); std::vector<int> osz(512,0),c(512); for(int x:e)osz[G.om[x]]++; std::vector<size_t> cnt(512,0); std::vector<char> cov(512,0),inB(512,0);
  for(int i:pend){std::fill(c.begin(),c.end(),0);for(int x:els(F[i].z))c[G.om[x]]++;for(int x:e)if(G.om[x]==x&&c[x]){size_t q=os[i]*(size_t)c[x];if(q%osz[x])throw std::runtime_error("orbit count");cnt[x]+=q/osz[x];}}
  {size_t need=0,have=0;for(int x:e)if(G.om[x]==x)need++;for(size_t i=0;i<F.size()&&have<need;i++)if(dn[i])for(int x:els(F[i].z))if(!cov[G.om[x]]){cov[G.om[x]]=1;have++;}}
  B b;int nb=0; for(int x:e)if(G.om[x]==x){ if(cov[x]){ if(cnt[x]<(size_t)(r-2))continue; B a=I; bool one=false; for(int i:pend){ auto ez=els(F[i].z); for(auto&p:G.el){ bool in=false; B q; for(int y:ez){q.set(p[y]);if(p[y]==x)in=true;} if(!in)continue; a=a&q; if(a.cnt()==1){one=true;break;} } if(one)break; } if(!one)continue; } inB[x]=1;nb+=osz[x]; }
  for(int x:e)if(inB[G.om[x]])b.set(x); lastB=nb; int rb=nb?rnk(b):0; if(rb<r-1){lastC="rank of B is "+std::to_string(rb)+", needed "+std::to_string(r-1);return true;} for(auto&f:F)if(b.sub(f.z)){lastC="rank of B is "+std::to_string(rb)+", B lies in a known facet with "+std::to_string(f.z.cnt())+" vertices";return true;} return false;}
std::vector<Fac> tryface(const B&I,int tc){std::vector<int> c;rnk(I,&c);return direct(I,c,I.cnt()<=tc?LIM:DL);} // throws Limit when the intermediate size exceeds DL
B ALLB;
int hcount(const B&V_,int stopat){int c=0;for(auto&h:HF)if(V_.sub(h.z)&&++c>stopat)break;return c;}
std::atomic<size_t> nlink{0}; double now(); double TM[8]={0}; struct Tm{int k;double t;Tm(int k):k(k),t(now()){}~Tm(){TM[k]+=now()-t;}};
// all facets of P that contain the face S: extreme rays of the cone of functionals that vanish on S. Returns true if one of them is a processed facet
bool inD(const B&S){ std::vector<std::vector<LL>> E;std::vector<int> pv; for(int i:els(S)){std::vector<LL> r(VT[i].begin(),VT[i].end());for(size_t k=0;k<E.size();k++){LL c=r[pv[k]];if(!c)continue;LL p=E[k][pv[k]],g=0;for(int j=0;j<N;j++){r[j]=r[j]*p-E[k][j]*c;LL a=r[j]<0?-r[j]:r[j];while(a){LL t=g%a;g=a;a=t;}}if(g>1)for(auto&x:r)x/=g;for(auto&x:r)ck(x);}int q=-1;for(int j=0;j<N;j++)if(r[j]){q=j;break;}if(q<0)continue;E.push_back(r);pv.push_back(q);}
  int n=N-E.size(); if(n>9)return false; for(int k=(int)E.size()-1;k>=0;k--)for(int l=0;l<k;l++){LL c=E[l][pv[k]];if(!c)continue;LL p=E[k][pv[k]],g=0;for(int j=0;j<N;j++){E[l][j]=E[l][j]*p-E[k][j]*c;LL a=E[l][j]<0?-E[l][j]:E[l][j];while(a){LL t=g%a;g=a;a=t;}}if(g>1)for(auto&x:E[l])x/=g;for(auto&x:E[l])ck(x);}
  std::vector<char> isp(N,0);for(int p:pv)isp[p]=1; LL lc=1;for(size_t k=0;k<E.size();k++){LL p=E[k][pv[k]];if(p<0)p=-p;LL a=lc,b=p;while(b){LL t=a%b;a=b;b=t;}lc=lc/a*p;ck(lc);}
  std::vector<V> nb;for(int j=0;j<N;j++)if(!isp[j]){V v(N,0);v[j]=ck(lc);for(size_t k=0;k<E.size();k++)v[pv[k]]=ck(-E[k][j]*(lc/E[k][pv[k]]));primit(v);nb.push_back(v);}
  for(auto&v:nb)for(int i:els(S))if(dot(VT[i],v)!=0)throw std::runtime_error("kernel");
  std::vector<V> A;std::set<V> sn;for(int i=0;i<512;i++)if(!S.has(i)){V r;for(auto&v:nb)r.push_back(dot(VT[i],v));if(sn.insert(r).second)A.push_back(r);} auto R=dd<8>(A,n,200000);nlink++; bool d=false;
  for(auto&ray:R){V f(N,0);for(int j=0;j<N;j++){LL t=0;for(int k=0;k<n;k++)t+=(LL)ray.x[k]*nb[k][j];f[j]=ck(t);}primit(f);auto it=K.find(canonB(f,5));if(it==K.end()){printf("UNLISTED FACET");for(ll x:f)printf(" %lld",x);puts("");fflush(stdout);}else if(!HC[it->second])d=true;} return d;}
struct Res{B I;std::vector<El> st;Grp G;std::vector<Fac> F;std::vector<size_t> os;size_t unproc,utot;};
std::map<std::vector<int>,std::vector<std::shared_ptr<Res>>> bank; B ALL;
std::vector<int> inva(const B&I){std::vector<int> r(16,0),c(32,0);for(int i:els(I)){r[i&15]++;c[i>>4]++;}std::sort(r.begin(),r.end());std::sort(c.begin(),c.end());r.insert(r.end(),c.begin(),c.end());return r;}
template<class Fn> void par(size_t n,Fn fn){std::atomic<size_t> nx{0};std::mutex mu;std::string err;auto w=[&]{while(true){size_t j=nx++;if(j>=n)break;try{fn(j);}catch(std::exception&e){std::lock_guard<std::mutex> l(mu);err=e.what();}catch(Limit&){std::lock_guard<std::mutex> l(mu);err="limit";}catch(Overflow&){std::lock_guard<std::mutex> l(mu);err="overflow";}}};std::vector<std::thread> T;for(int i=0;i<NT;i++)T.emplace_back(w);for(auto&t:T)t.join();if(!err.empty())throw std::runtime_error(err);}
std::vector<El> maps(const B&A,const B&Bb,bool one){ // all (g,m) with image of A equal to Bb, compared row by row (32 rows of 16 bits)
  uint16_t ra[32]={0},rb[32]={0};int na=0,nb_=0;for(int b=0;b<32;b++)for(int l=0;l<16;l++){if(A.has(16*b+l)){ra[b]|=1<<l;na++;}if(Bb.has(16*b+l)){rb[b]|=1<<l;nb_++;}} if(na!=nb_)return {};
  std::vector<std::vector<El>> out(384); std::atomic<bool> stopf{false};
  par(384,[&](size_t g){if(one&&stopf)return;uint16_t r[32];for(int b=0;b<32;b++){r[b]=0;for(int l=0;l<16;l++)if(ra[b]>>l&1)r[b]|=1<<lp[g][l];} for(size_t m=0;m<BM.size();m++){bool ok=true;for(int b=0;b<32;b++)if(r[b]!=rb[BM[m][b]]){ok=false;break;}if(ok){out[g].push_back({(int)g,(int)m});if(one){stopf=true;return;}}}});
  std::vector<El> o;for(auto&v:out)for(auto&e:v){o.push_back(e);if(one)return o;}return o;}
auto T0=std::chrono::steady_clock::now(); double now(){return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count();}
std::shared_ptr<Res> solve(const B&I,int depth,const std::vector<Fac>*seeds){
  auto key=inva(I); for(auto&r:bank[key]){std::vector<El> m;{Tm z(0);m=maps(r->I,I,true);}if(m.empty())continue; if(EB()(r->I,I))return r; auto q=std::make_shared<Res>();q->I=I;q->st=maps(I,I,false);for(auto&e:q->st)q->G.el.push_back(perm(e));q->G.fin();P p=perm(m[0]);for(size_t i=0;i<r->F.size();i++){Fac f;f.f=actV(m[0],r->F[i].f);for(int x:els(r->F[i].z))f.z.set(p[x]);if(i<50&&!EB()(zero(f.f,I),f.z))throw std::runtime_error("action");q->F.push_back(f);}q->os=r->os;return q;}
  auto R=std::make_shared<Res>();R->I=I;{Tm z(1);R->st=maps(I,I,false);}for(auto&e:R->st)R->G.el.push_back(perm(e));R->G.fin();Grp&G=R->G;auto&F=R->F;auto&os=R->os;
  std::vector<int> c;int r=rnk(I,&c); std::unordered_map<B,int,HB,EB> id;std::vector<char> dn,hard; auto add=[&](const V&f,const B&z,const B&q,size_t s,bool d=false){auto it=id.find(q);if(it!=id.end()){if(d)F[it->second].d=true;return;}id[q]=F.size();F.push_back({f,z,d});os.push_back(G.el.size()/s);dn.push_back(0);hard.push_back(z.cnt()>TH);};
  struct O{V n;B z,q;size_t s;};
  std::vector<Fac> S0; if(seeds)S0=*seeds; else{S0=sample(I); if(depth==0)for(auto&h:HF){B z=zero(h.f,I);if(z.cnt()<I.cnt()&&z.cnt()>=r-1&&rnk(z)==r-1)S0.push_back({h.f,z});}}{std::vector<O> o(S0.size());par(S0.size(),[&](size_t j){o[j].q=canonG(S0[j].z,G,&o[j].s);});for(size_t j=0;j<o.size();j++)add(S0[j].f,S0[j].z,o[j].q,o[j].s,S0[j].d);} size_t nseed=F.size(); bool flagged=false; if(depth>0)flagged=true; int cod=30-r;
  auto flagtop=[&]{ if(flagged)return; flagged=true; nseed=F.size(); std::vector<char> d(F.size(),0); par(F.size(),[&](size_t i){auto it=K.find(canonB(rotate(FTOP,F[i].f,ALLB),5)); d[i]=it!=K.end()&&!HC[it->second];}); for(size_t i=0;i<F.size();i++)F[i].d=d[i]; printf("[0] flags set, known orbits %zu\n",F.size()); if(!KD.empty()&&!seeds){std::ofstream o(KD);for(auto&f:F){for(ll x:f.f)o<<x<<" ";o<<"\n";}o.close();printf("dumped\n");fflush(stdout);if(getenv("DUMPONLY"))exit(0);} };
  std::vector<char> sepd,lt; typedef std::array<uint64_t,4> PK; struct HK{PK z;int m,q;B all;}; std::vector<HK> hk; std::vector<int> kp(512,-1); {int c=0;for(int i:els(I))kp[i]=c++;}
  auto pk=[&](const B&b){PK p={0,0,0,0};for(int i:els(b))p[kp[i]>>6]|=1ull<<(kp[i]&63);return p;}; if(I.cnt()>256)throw std::runtime_error("face too large");
  double lp_=now(),t0=lp_; size_t np=0; std::set<int> leave; size_t leaveN=0;
  printf("%*s[%d] face inc %d rank %d stab %zu start orbits %zu t %.0f\n",2*depth,"",depth,I.cnt(),r,G.el.size(),F.size(),now());fflush(stdout);
  while(true){ std::vector<int> pend;for(size_t i=0;i<F.size();i++)if(!dn[i])pend.push_back(i); size_t tot=0; if(pend.empty()||(np&&pend.size()<4000&&stop(F,dn,pend,os,G,I,r,tot))){R->unproc=pend.size();R->utot=tot;if(depth==0&&!pend.empty()){printf("[0] stop by Lemma 7: %s. Unprocessed orbits (vertices x size):",lastC.c_str());for(int i:pend)printf(" %dx%zu",F[i].z.cnt(),os[i]);puts("");}break;}
    std::sort(pend.begin(),pend.end(),[&](int a,int b){if(hard[a]!=hard[b])return hard[a]<hard[b];int x=F[a].z.cnt(),y=F[b].z.cnt(); if(REV&&depth==0&&hard[a]){bool sa=os[a]<=16,sb=os[b]<=16;if(sa!=sb)return sb;return x!=y?x>y:a<b;} return x!=y?x<y:a<b;}); int lo=F[pend[0]].z.cnt();
    if(SEP&&(depth>0||seeds||hard[pend[0]]||lo>TC)){ flagtop(); sepd.resize(F.size(),0); lt.resize(F.size(),0); if(depth>0||hard[pend[0]]){std::vector<int> ts;for(int i:pend)if(!F[i].d&&!lt[i])ts.push_back(i);std::vector<char> r2(ts.size(),0);Tm z(2);par(ts.size(),[&](size_t j){r2[j]=inD(F[ts[j]].z);});for(size_t j=0;j<ts.size();j++){lt[ts[j]]=1;if(r2[j])F[ts[j]].d=true;}}
      std::vector<int> ps;for(int i:pend)if(F[i].d&&!sepd[i]&&(depth>0||seeds||F[i].z.cnt()>TC))ps.push_back(i);
      if(!ps.empty()){ std::vector<std::vector<O>> out(ps.size()); std::vector<char> okk(ps.size(),0);Tm z(3);
        // H restricted to K: distinct sets h cap K with at least r-2 vertices, with multiplicity, in packed coordinates of K
        if(hk.empty()){ std::unordered_map<B,int,HB,EB> w; for(size_t q=0;q<HF.size();q++){B v=HF[q].z&I; if(v.cnt()<r-2)continue; auto it=w.find(v); if(it==w.end()){w[v]=hk.size();hk.push_back({pk(v),1,(int)q,HF[q].z});}else{hk[it->second].m++;hk[it->second].all=hk[it->second].all&HF[q].z;}} }
        int nw=(I.cnt()+63)/64;
        par(ps.size(),[&](size_t j){const Fac&S=F[ps[j]]; PK s=pk(S.z); int ns=S.z.cnt(),rs=r-1; auto cntH=[&](const PK&v){int c=0;for(auto&h:hk){bool in=true;for(int t=0;t<nw&&in;t++)in=!(v[t]&~h.z[t]);if(in&&(c+=h.m)>cod)break;}return c;};
          auto clos=[&](const PK&v){B a=ALLB;for(auto&h:hk){bool in=true;for(int t=0;t<nw&&in;t++)in=!(v[t]&~h.z[t]);if(in)a=a&h.all;}return a;};
          okk[j]=1; std::vector<std::pair<PK,int>> cand;
          for(auto&h:hk){PK v={0,0,0,0};int c=0;for(int t=0;t<nw;t++){v[t]=s[t]&h.z[t];c+=__builtin_popcountll(v[t]);} if(c<rs-1||c==ns)continue; cand.push_back({v,h.q});}
          std::sort(cand.begin(),cand.end()); for(size_t x=0;x<cand.size();x++){ if(x&&cand[x].first==cand[x-1].first)continue; if(cntH(cand[x].first)<=cod)continue; const Fac&h=HF[cand[x].second]; B vv=S.z&h.z; if(!EB()(clos(cand[x].first),vv))continue; if(!rankge(vv,rs-1))continue; nchk++; O o;o.n=rotate(S.f,h.f,I);o.z=zero(o.n,I);o.q=canonG(o.z,G,&o.s);out[j].push_back(o);} });
        for(size_t j=0;j<ps.size();j++){sepd[ps[j]]=1;if(okk[j]){dn[ps[j]]=1;np++;nsep++;for(auto&o:out[j])add(o.n,o.z,o.q,o.s);}} continue; } }
    if(hard[pend[0]]){ int b=pend[0]; // recurse with all threads. Order only: leave out a set of heavy faces that already satisfies the vertex rule, and process the others first
      if(pend.size()<=300&&pend.size()*G.el.size()<=100000){ if(leaveN!=F.size()){leaveN=F.size();leave.clear();std::vector<int> w;size_t tt; std::vector<char> d1(F.size(),1); for(size_t k=pend.size();k-->0;){w.push_back(pend[k]);if(stop(F,d1,w,os,G,I,r,tt))leave.insert(pend[k]);else w.pop_back();}} for(int x:pend)if(!leave.count(x)){b=x;break;} }
      Fac fa=F[b]; std::vector<Fac> sd; if(SEP){flagtop();Tm z(4); std::vector<std::pair<B,int>> im;SB u;auto e=els(I);for(size_t k=0;k<G.el.size();k++){B z;for(int i:e)if(fa.z.has(G.el[k][i]))z.set(i);if(u.insert(z).second)im.push_back({z,(int)k});}
        int rs=r-1; std::vector<std::vector<Fac>> out(F.size()); par(F.size(),[&](size_t j){for(auto&q:im){B v=F[j].z&q.first;int c=v.cnt();if(c<rs-1||c==q.first.cnt())continue;if(!rankge(v,rs-1))continue;Fac f;f.f=actV(R->st[q.second],F[j].f);for(int i:els(v))f.z.set(G.el[q.second][i]);f.d=F[j].d||fa.d;out[j].push_back(f);}});
        std::unordered_map<B,size_t,HB,EB> w;for(auto&v:out)for(auto&f:v){auto it=w.find(f.z);if(it==w.end()){w[f.z]=sd.size();sd.push_back(f);}else if(f.d)sd[it->second].d=true;} }
      auto Q=solve(fa.z,depth+1,SEP?&sd:nullptr); Grp S;for(auto&p:G.el){bool ok=true;for(int i:els(fa.z))if(!fa.z.has(p[i])){ok=false;break;}if(ok)S.el.push_back(p);}S.fin();
      Tm z7(7);std::vector<std::vector<O>> out(Q->F.size()); bool same=S.el.size()==Q->G.el.size();
      par(Q->F.size(),[&](size_t j){ auto&g=Q->F[j]; auto put=[&](const V&gf){V n=rotate(fa.f,gf,I);O o;o.n=n;o.z=zero(n,I);o.q=canonG(o.z,G,&o.s);for(auto&x:out[j])if(EB()(x.q,o.q))return;out[j].push_back(o);};
        if(same){put(g.f);return;} SB u;auto e=els(g.z);for(size_t k=0;k<Q->st.size();k++){B z;for(int i:e)z.set(Q->G.el[k][i]);B q=canonG(z,S);if(!u.insert(q).second)continue;put(actV(Q->st[k],g.f));} });
      for(auto&v:out)for(auto&o:v)add(o.n,o.z,o.q,o.s); dn[b]=1;np++;
    } else { size_t bs=0;int tc=depth?std::min(TC,TD):TC;bool li=lo<=tc; size_t mx=NT*(li?200:12);while(bs<pend.size()&&bs<mx&&!hard[pend[bs]]&&(F[pend[bs]].z.cnt()<=tc)==li)bs++; std::vector<std::vector<O>> out(bs); std::vector<char> hd(bs,0);Tm z(li?5:6);
      par(bs,[&](size_t j){const Fac&fa=F[pend[j]];std::vector<Fac> R;try{R=tryface(fa.z,tc);}catch(Limit&){if(li)throw;hd[j]=1;return;} SB loc;for(auto&g:R){O o;o.n=rotate(fa.f,g.f,I);o.z=zero(o.n,I);o.q=canonG(o.z,G,&o.s);if(loc.insert(o.q).second)out[j].push_back(o);}});
      for(size_t j=0;j<bs;j++){if(hd[j]){hard[pend[j]]=1;continue;}dn[pend[j]]=1;np++;for(auto&o:out[j])add(o.n,o.z,o.q,o.s);} }
    if(now()-lp_>20){lp_=now();size_t p=0;std::map<int,int> h;for(size_t i=0;i<F.size();i++)if(!dn[i]){p++;h[F[i].z.cnt()]++;}printf("%*s[%d] t %.0f orbits %zu pending %zu dd %zu | top",2*depth,"",depth,now(),F.size(),p,(size_t)nd);int k=0;for(auto it=h.rbegin();it!=h.rend()&&k<8;++it,++k)printf(" %d:%d",it->first,it->second);printf(" | bank %.0f stab %.0f link %.0f sep %.0f seeds %.0f light %.0f try %.0f expand %.0f",TM[0],TM[1],TM[2],TM[3],TM[4],TM[5],TM[6],TM[7]);puts("");fflush(stdout);} }
  printf("%*s[%d] closed inc %d orbits %zu (known at start %zu) unprocessed %zu (%zu facets, B %d) t %.0f (+%.0f)\n",2*depth,"",depth,I.cnt(),F.size(),nseed,R->unproc,R->utot,R->unproc?lastB:0,now(),now()-t0);fflush(stdout);
  bank[key].push_back(R); if(depth>0&&!BK.empty()&&(F.size()>2000||now()-t0>2)){std::string t="FACE "+std::to_string(I.cnt());for(int i:els(I))t+=" "+std::to_string(i);t+=" "+std::to_string(F.size())+"\n";for(size_t i=0;i<F.size();i++){for(ll x:F[i].f)t+=std::to_string(x)+" ";t+=std::to_string(os[i])+"\n";}std::ofstream o(BK,std::ios::app);o<<t;}
  return R;}
void loadbank(const std::string&fn){std::ifstream q(fn);std::string w;size_t n=0;while(q>>w){int k;q>>k;auto R=std::make_shared<Res>();std::vector<int> e(k);for(int&x:e){q>>x;R->I.set(x);}size_t m;q>>m;R->F.resize(m);R->os.resize(m);for(size_t i=0;i<m;i++){R->F[i].f.resize(N);for(auto&x:R->F[i].f)q>>x;q>>R->os[i];}if(!q)break;par(m,[&](size_t i){R->F[i].z=zero(R->F[i].f,R->I);});R->st=maps(R->I,R->I,false);for(auto&x:R->st)R->G.el.push_back(perm(x));R->G.fin();bank[inva(R->I)].push_back(R);n++;}printf("bank %s: %zu faces\n",fn.c_str(),n);fflush(stdout);}
int main(int c,char**v){initB();for(int b=0;b<32;b++)for(int l=0;l<16;l++){double*u=UT[16*b+l];int a[4],e[5];for(int j=0;j<4;j++)a[j]=LM[l][1+j]>0;for(int y=0;y<5;y++)e[y]=b>>y&1;u[0]=1;for(int j=0;j<4;j++)u[1+j]=a[j];for(int y=0;y<5;y++){u[5+y]=e[y];for(int j=0;j<4;j++)u[10+4*y+j]=a[j]*e[y];}u[30]=u[31]=0;}
  std::ifstream f(v[1]);NT=atoi(v[3]);TC=atoi(v[4]);TH=atoi(v[5]);std::string pre=v[6];if(c>7)DL=atoi(v[7]);std::vector<V> L;V x(N);while(f>>x[0]){for(int i=1;i<N;i++)f>>x[i];L.push_back(x);}
  std::vector<int> ids;{std::stringstream ss(v[2]);std::string t;while(std::getline(ss,t,','))ids.push_back(atoi(t.c_str()));}
  for(int b=0;b<32;b++)for(int l=0;l<16;l++){V r(N);for(int y=0;y<5;y++)for(int i=0;i<5;i++)r[5*y+i]=-((b>>y&1)?1:-1)*LM[l][i];for(int i=0;i<5;i++)r[25+i]=LM[l][i];VT.push_back(r);}
  for(size_t i=0;i<L.size();i++)K[canonB(L[i],5)]=i;
  for(int g=0;g<384;g++)for(int l=0;l<16;l++){int m[4]={0,0,0,0};for(int j=0;j<4;j++)m[GP[g][j]]=GS[g][j]*LM[l][1+j];for(int q=0;q<16;q++)if(LM[q][1]==m[0]&&LM[q][2]==m[1]&&LM[q][3]==m[2]&&LM[q][4]==m[3])lp[g][l]=q;}
  std::array<int,6> bp={0,1,2,3,4,0};do{for(int s=0;s<32;s++){std::array<int,32> a;for(int b=0;b<32;b++){int o=0;for(int y=0;y<5;y++)if(b>>y&1)o|=1<<bp[y];a[b]=o^s;}BM.push_back(a);bp[5]=s;BI.push_back(bp);}bp[5]=0;}while(std::next_permutation(bp.begin(),bp.begin()+5));
  for(int i=0;i<512;i++)ALL.set(i);
  for(int s=0;s<2;s++){std::set<V> im;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++)im.insert(actV({g,(int)m},L[s]));for(auto&q:im)pool.push_back(q);}
  ALLB=ALL; HC.assign(L.size(),0); {std::stringstream ss(c>8?v[8]:"");std::string t;int k=0;while(std::getline(ss,t,',')){int s=atoi(t.c_str());HC[s]=1;k++;std::set<V> im;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++)im.insert(actV({g,(int)m},L[s]));for(auto&q:im)HF.push_back({q,zero(q,ALL)});} SEP=k>0;}
  {std::mt19937 rg(1);size_t bad=0;for(int t=0;t<20000;t++){B b;int n=5+rg()%45;int g=rg()%560;auto e=els(zero(pool[g],ALL));for(int i=0;i<n;i++)b.set(e[rg()%e.size()]);int r=rnk(b);if(!rankge(b,r)||rankge(b,r+1))bad++;}printf("rank self test, 20000 sets, disagreements %zu\n",bad);if(bad)return 1;}
  printf("pool %zu unprocessed classes give %zu facets\n",pool.size(),HF.size());
  if(c>11){std::stringstream ss(v[11]);std::string t;bool first=true;while(std::getline(ss,t,',')){if(first)BK=t;first=false;loadbank(t);}}
  for(int idx:ids){ double t0=now(); try{ const V&F=L[idx];B I=zero(F,ALL);FTOP=F; if(SEP&&!HC[idx])throw std::runtime_error("facet must belong to an unprocessed class"); if(c>10)TD=atoi(v[10]);if(c>9)KD=std::string(v[9])+"_"+std::to_string(idx)+".known"; std::vector<Fac> kn; if(!KD.empty()){std::ifstream q(KD);V y(N);while(q>>y[0]){for(int i=1;i<N;i++)q>>y[i];Fac g;g.f=y;g.z=zero(y,I);kn.push_back(g);} if(!kn.empty())printf("loaded %zu known orbits\n",kn.size());} auto R=solve(I,0,kn.empty()?nullptr:&kn); size_t miss=0;double tot=0;std::map<int,size_t> nb; std::vector<int> cl(R->F.size());std::vector<V> nn(R->F.size());
      par(R->F.size(),[&](size_t i){nn[i]=rotate(F,R->F[i].f,ALL);auto it=K.find(canonB(nn[i],5));cl[i]=it==K.end()?-1:it->second;});
      std::ofstream o(pre+"_"+std::to_string(idx)+".rid"); for(size_t i=0;i<nn.size();i++){tot+=R->os[i];if(cl[i]<0)miss++;nb[cl[i]]+=R->os[i];o<<cl[i]<<' '<<R->os[i];for(ll w:nn[i])o<<' '<<w;o<<'\n';}
      printf("DONE idx %d inc %d stab %zu ridge orbits %zu ridges %.0f neighbour classes %zu MISSING %zu dd %zu t %.1f | separation: %zu faces, %zu checks, %zu links\n",idx,I.cnt(),R->G.el.size(),R->F.size(),tot,nb.size(),miss,(size_t)nd,now()-t0,(size_t)nsep,(size_t)nchk,(size_t)nlink);printf("time: bank %.1f stab %.1f link %.1f sep %.1f seeds %.1f light %.1f try %.1f expand %.1f\n",TM[0],TM[1],TM[2],TM[3],TM[4],TM[5],TM[6],TM[7]);fflush(stdout);}catch(std::exception&x){printf("FAIL idx %d %s\n",idx,x.what());fflush(stdout);} }
}
