// Ridges of heavy facets by recursive adjacency decomposition with a bank of solved faces.
// args: list.txt idx threads TC TH outprefix
#include "dd.h"
#include <thread>
#include <mutex>
#include <atomic>
#include <memory>
typedef Bits<8> B; typedef std::vector<uint16_t> P; const int N=30;
std::vector<V> VT,pool; int TC,TH,NT;size_t DL=12000; size_t LIM=3000000;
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
struct Fac{V f;B z;};
V rotate(const V&f,const V&g,const B&I){LL tn=0,td=0;for(int i:els(I)){ll s=dot(VT[i],f);if(s>0){ll q=-dot(VT[i],g);if(!td||(LL)q*td>tn*(LL)s){tn=q;td=s;}}}V n(N);for(int i=0;i<N;i++)n[i]=ck(td*g[i]+tn*f[i]);primit(n);return n;}
std::atomic<size_t> nd{0};
std::vector<Fac> direct(const B&I,const std::vector<int>&c,size_t lim=3000000){nd++;auto e=els(I);std::vector<V> A;for(int i:e){V r;for(int j:c)r.push_back(VT[i][j]);A.push_back(r);}auto R=dd<8>(A,c.size(),lim);std::vector<Fac> o;for(auto&r:R){Fac f;f.f.assign(N,0);for(size_t j=0;j<c.size();j++)f.f[c[j]]=r.x[j];for(int k:els(r.z))f.z.set(e[k]);o.push_back(f);}return o;}
std::vector<Fac> sample(const B&I){std::vector<int> c;int r=rnk(I,&c);if(I.cnt()<=std::min(TC,48))return direct(I,c);
  std::vector<Fac> cand;for(auto&p:pool){B z=zero(p,I);if(z.cnt()<I.cnt()&&z.cnt()>=r-1&&rnk(z)==r-1)cand.push_back({p,z});} if(cand.empty())throw std::runtime_error("no start facet");
  std::stable_sort(cand.begin(),cand.end(),[](const Fac&a,const Fac&b){return a.z.cnt()<b.z.cnt();}); Fac f=cand[0]; auto S=sample(f.z); std::vector<Fac> o; SB u; for(auto&g:S){V n=rotate(f.f,g.f,I);B z=zero(n,I);if(u.insert(z).second)o.push_back({n,z});} return o;}
// stopping rule: at most r-2 unprocessed facets, or all unprocessed facets share a vertex
bool stop(const std::vector<Fac>&F,const std::vector<int>&pend,const std::vector<size_t>&os,const Grp&G,const B&I,int r,size_t&tot){
  tot=0;for(int i:pend)tot+=os[i]; if(tot<=(size_t)(r-2))return true; std::vector<char> okv(512,0);std::vector<int> e=els(I);std::vector<char> bad(512);for(int i:e)okv[G.om[i]]=1;
  for(int i:pend){bool any=false;std::fill(bad.begin(),bad.end(),0);for(int x:e)if(!F[i].z.has(x))bad[G.om[x]]=1;for(int x:e)if(okv[G.om[x]]&&!bad[G.om[x]])any=true;else okv[G.om[x]]=0;if(!any)return false;} return true;}
std::vector<Fac> tryface(const B&I){std::vector<int> c;rnk(I,&c);return direct(I,c,I.cnt()<=TC?LIM:DL);} // throws Limit when the intermediate size exceeds DL
struct Res{B I;std::vector<El> st;Grp G;std::vector<Fac> F;std::vector<size_t> os;size_t unproc,utot;};
std::map<std::vector<int>,std::vector<std::shared_ptr<Res>>> bank; B ALL;
std::vector<int> inva(const B&I){std::vector<int> r(16,0),c(32,0);for(int i:els(I)){r[i&15]++;c[i>>4]++;}std::sort(r.begin(),r.end());std::sort(c.begin(),c.end());r.insert(r.end(),c.begin(),c.end());return r;}
std::vector<El> maps(const B&A,const B&Bb,bool one){auto e=els(A);std::vector<El> o;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++){bool ok=true;for(int i:e)if(!Bb.has(16*BM[m][i>>4]+lp[g][i&15])){ok=false;break;}if(ok){o.push_back({g,(int)m});if(one)return o;}}return o;}
template<class Fn> void par(size_t n,Fn fn){std::atomic<size_t> nx{0};std::mutex mu;std::string err;auto w=[&]{while(true){size_t j=nx++;if(j>=n)break;try{fn(j);}catch(std::exception&e){std::lock_guard<std::mutex> l(mu);err=e.what();}catch(Limit&){std::lock_guard<std::mutex> l(mu);err="limit";}catch(Overflow&){std::lock_guard<std::mutex> l(mu);err="overflow";}}};std::vector<std::thread> T;for(int i=0;i<NT;i++)T.emplace_back(w);for(auto&t:T)t.join();if(!err.empty())throw std::runtime_error(err);}
auto T0=std::chrono::steady_clock::now(); double now(){return std::chrono::duration<double>(std::chrono::steady_clock::now()-T0).count();}
std::shared_ptr<Res> solve(const B&I,int depth){
  auto key=inva(I); for(auto&r:bank[key]){auto m=maps(r->I,I,true);if(m.empty())continue; if(EB()(r->I,I))return r; auto q=std::make_shared<Res>();q->I=I;q->st=maps(I,I,false);for(auto&e:q->st)q->G.el.push_back(perm(e));q->G.fin();P p=perm(m[0]);for(size_t i=0;i<r->F.size();i++){Fac f;f.f=actV(m[0],r->F[i].f);for(int x:els(r->F[i].z))f.z.set(p[x]);if(i<50&&!EB()(zero(f.f,I),f.z))throw std::runtime_error("action");q->F.push_back(f);}q->os=r->os;return q;}
  auto R=std::make_shared<Res>();R->I=I;R->st=maps(I,I,false);for(auto&e:R->st)R->G.el.push_back(perm(e));R->G.fin();Grp&G=R->G;auto&F=R->F;auto&os=R->os;
  std::vector<int> c;int r=rnk(I,&c); std::unordered_map<B,int,HB,EB> id;std::vector<char> dn,hard; auto add=[&](const V&f,const B&z,const B&q,size_t s){if(id.count(q))return;id[q]=F.size();F.push_back({f,z});os.push_back(G.el.size()/s);dn.push_back(0);hard.push_back(z.cnt()>TH);};
  struct O{V n;B z,q;size_t s;};
  auto S0=sample(I);{std::vector<O> o(S0.size());par(S0.size(),[&](size_t j){o[j].q=canonG(S0[j].z,G,&o[j].s);});for(size_t j=0;j<o.size();j++)add(S0[j].f,S0[j].z,o[j].q,o[j].s);}
  double lp_=now(),t0=lp_; size_t np=0;
  printf("%*s[%d] face inc %d rank %d stab %zu start orbits %zu t %.0f\n",2*depth,"",depth,I.cnt(),r,G.el.size(),F.size(),now());fflush(stdout);
  while(true){ std::vector<int> pend;for(size_t i=0;i<F.size();i++)if(!dn[i])pend.push_back(i); size_t tot=0; if(pend.empty()||(np&&pend.size()<4000&&stop(F,pend,os,G,I,r,tot))){R->unproc=pend.size();R->utot=tot;break;}
    std::sort(pend.begin(),pend.end(),[&](int a,int b){if(hard[a]!=hard[b])return hard[a]<hard[b];int x=F[a].z.cnt(),y=F[b].z.cnt();return x!=y?x<y:a<b;}); int lo=F[pend[0]].z.cnt();
    if(hard[pend[0]]){ int b=pend[0]; // recurse with all threads
      Fac fa=F[b]; auto Q=solve(fa.z,depth+1); Grp S;for(auto&p:G.el){bool ok=true;for(int i:els(fa.z))if(!fa.z.has(p[i])){ok=false;break;}if(ok)S.el.push_back(p);}S.fin();
      std::vector<std::vector<O>> out(Q->F.size()); bool same=S.el.size()==Q->G.el.size();
      par(Q->F.size(),[&](size_t j){ auto&g=Q->F[j]; auto put=[&](const V&gf){V n=rotate(fa.f,gf,I);O o;o.n=n;o.z=zero(n,I);o.q=canonG(o.z,G,&o.s);for(auto&x:out[j])if(EB()(x.q,o.q))return;out[j].push_back(o);};
        if(same){put(g.f);return;} SB u;auto e=els(g.z);for(size_t k=0;k<Q->st.size();k++){B z;for(int i:e)z.set(Q->G.el[k][i]);B q=canonG(z,S);if(!u.insert(q).second)continue;put(actV(Q->st[k],g.f));} });
      for(auto&v:out)for(auto&o:v)add(o.n,o.z,o.q,o.s); dn[b]=1;np++;
    } else { size_t bs=0;bool li=lo<=TC; size_t mx=NT*(li?200:12);while(bs<pend.size()&&bs<mx&&!hard[pend[bs]]&&(F[pend[bs]].z.cnt()<=TC)==li)bs++; std::vector<std::vector<O>> out(bs); std::vector<char> hd(bs,0);
      par(bs,[&](size_t j){const Fac&fa=F[pend[j]];std::vector<Fac> R;try{R=tryface(fa.z);}catch(Limit&){if(li)throw;hd[j]=1;return;} SB loc;for(auto&g:R){O o;o.n=rotate(fa.f,g.f,I);o.z=zero(o.n,I);o.q=canonG(o.z,G,&o.s);if(loc.insert(o.q).second)out[j].push_back(o);}});
      for(size_t j=0;j<bs;j++){if(hd[j]){hard[pend[j]]=1;continue;}dn[pend[j]]=1;np++;for(auto&o:out[j])add(o.n,o.z,o.q,o.s);} }
    if(now()-lp_>20){lp_=now();size_t p=0;std::map<int,int> h;for(size_t i=0;i<F.size();i++)if(!dn[i]){p++;h[F[i].z.cnt()]++;}printf("%*s[%d] t %.0f orbits %zu pending %zu dd %zu | top",2*depth,"",depth,now(),F.size(),p,(size_t)nd);int k=0;for(auto it=h.rbegin();it!=h.rend()&&k<8;++it,++k)printf(" %d:%d",it->first,it->second);puts("");fflush(stdout);} }
  printf("%*s[%d] closed inc %d orbits %zu unprocessed %zu (%zu facets, bound %d) t %.0f (+%.0f)\n",2*depth,"",depth,I.cnt(),F.size(),R->unproc,R->utot,r-2,now(),now()-t0);fflush(stdout);
  bank[key].push_back(R);return R;}
int main(int c,char**v){initB();std::ifstream f(v[1]);NT=atoi(v[3]);TC=atoi(v[4]);TH=atoi(v[5]);std::string pre=v[6];if(c>7)DL=atoi(v[7]);std::vector<V> L;V x(N);while(f>>x[0]){for(int i=1;i<N;i++)f>>x[i];L.push_back(x);}
  std::vector<int> ids;{std::stringstream ss(v[2]);std::string t;while(std::getline(ss,t,','))ids.push_back(atoi(t.c_str()));}
  for(int b=0;b<32;b++)for(int l=0;l<16;l++){V r(N);for(int y=0;y<5;y++)for(int i=0;i<5;i++)r[5*y+i]=-((b>>y&1)?1:-1)*LM[l][i];for(int i=0;i<5;i++)r[25+i]=LM[l][i];VT.push_back(r);}
  std::unordered_map<V,int,VH> K;for(size_t i=0;i<L.size();i++)K[canonB(L[i],5)]=i;
  for(int g=0;g<384;g++)for(int l=0;l<16;l++){int m[4]={0,0,0,0};for(int j=0;j<4;j++)m[GP[g][j]]=GS[g][j]*LM[l][1+j];for(int q=0;q<16;q++)if(LM[q][1]==m[0]&&LM[q][2]==m[1]&&LM[q][3]==m[2]&&LM[q][4]==m[3])lp[g][l]=q;}
  std::array<int,6> bp={0,1,2,3,4,0};do{for(int s=0;s<32;s++){std::array<int,32> a;for(int b=0;b<32;b++){int o=0;for(int y=0;y<5;y++)if(b>>y&1)o|=1<<bp[y];a[b]=o^s;}BM.push_back(a);bp[5]=s;BI.push_back(bp);}bp[5]=0;}while(std::next_permutation(bp.begin(),bp.begin()+5));
  for(int i=0;i<512;i++)ALL.set(i);
  for(int s=0;s<2;s++){std::set<V> im;for(int g=0;g<384;g++)for(size_t m=0;m<BM.size();m++)im.insert(actV({g,(int)m},L[s]));for(auto&q:im)pool.push_back(q);}
  printf("pool %zu\n",pool.size());
  for(int idx:ids){ double t0=now(); try{ const V&F=L[idx];B I=zero(F,ALL);auto R=solve(I,0); size_t miss=0;double tot=0;std::map<int,size_t> nb; std::vector<int> cl(R->F.size());std::vector<V> nn(R->F.size());
      par(R->F.size(),[&](size_t i){nn[i]=rotate(F,R->F[i].f,ALL);auto it=K.find(canonB(nn[i],5));cl[i]=it==K.end()?-1:it->second;});
      std::ofstream o(pre+"_"+std::to_string(idx)+".rid"); for(size_t i=0;i<nn.size();i++){tot+=R->os[i];if(cl[i]<0)miss++;nb[cl[i]]+=R->os[i];o<<cl[i]<<' '<<R->os[i];for(ll w:nn[i])o<<' '<<w;o<<'\n';}
      printf("DONE idx %d inc %d stab %zu ridge orbits %zu ridges %.0f neighbour classes %zu MISSING %zu dd %zu t %.1f\n",idx,I.cnt(),R->G.el.size(),R->F.size(),tot,nb.size(),miss,(size_t)nd,now()-t0);fflush(stdout);}catch(std::exception&x){printf("FAIL idx %d %s\n",idx,x.what());fflush(stdout);} }
}
