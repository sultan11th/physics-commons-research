// Dual computation of the word space, mod prime. M = A/JA, A = U(t_{2n})/centre, right action.
// usage: dual n maxweight [flip 0/1]
#include <bits/stdc++.h>
using namespace std; typedef long long ll; const ll P=2147483629LL;
typedef vector<pair<int,ll>> SV; // sorted sparse vectors
ll pw(ll a,ll e){ll r=1;a%=P;while(e){if(e&1)r=(__int128)r*a%P;a=(__int128)a*a%P;e>>=1;}return r;}
SV axpy(const SV&x,const SV&y,ll c){SV r;r.reserve(x.size()+y.size());size_t i=0,j=0;while(i<x.size()||j<y.size()){
 if(j==y.size()||(i<x.size()&&x[i].first<y[j].first))r.push_back(x[i++]);
 else if(i==x.size()||y[j].first<x[i].first){r.push_back({y[j].first,c*y[j].second%P});j++;}
 else{ll v=(x[i].second+c*y[j].second)%P;if(v)r.push_back({x[i].first,v});i++;j++;}}return r;}
struct Ech{ // pivot = largest column
 unordered_map<int,SV> R; bool add(SV v){while(!v.empty()){auto it=R.find(v.back().first);if(it==R.end()){ll s=pw(v.back().second,P-2);for(auto&t:v)t.second=t.second*s%P;R[v.back().first]=v;return true;}v=axpy(v,it->second,P-v.back().second);}return false;}};
SV norm(map<int,ll>&m){SV r;for(auto&t:m){ll v=((t.second%P)+P)%P;if(v)r.push_back({t.first,v});}return r;}
int main(int c,char**v){int n=atoi(v[1]),W=atoi(v[2]);int N=2*n;vector<vector<int>> id(N,vector<int>(N,-1));vector<pair<int,int>> L;
 for(int p=0;p<N;p++)for(int q=p+1;q<N;q++){id[p][q]=id[q][p]=L.size();L.push_back({p,q});}int nl=L.size();
 vector<vector<array<int,3>>> rel; // (a,b,coef)
 for(int a=0;a<nl;a++)for(int b=a+1;b<nl;b++){set<int>s{L[a].first,L[a].second,L[b].first,L[b].second};if(s.size()==4)rel.push_back({{a,b,1},{b,a,-1}});}
 for(int p=0;p<N;p++)for(int q=p+1;q<N;q++)for(int r=q+1;r<N;r++){int x=id[p][q],y=id[p][r],z=id[q][r];
  rel.push_back({{x,y,1},{x,z,1},{y,x,-1},{z,x,-1}});rel.push_back({{y,x,1},{y,z,1},{x,y,-1},{z,y,-1}});}
 // act[w][e*nl+a] = vector in M_w of (basis e of M_{w-1}).a
 vector<vector<SV>> act(W+1);vector<int> dim(W+1);dim[0]=1;
 vector<vector<SV>> S(n);for(int i=1;i<n;i++)S[i]={SV{{0,1}}};
 vector<SV> flip={SV{{0,1}}}; // image of basis under reversal
 for(int w=1;w<=W;w++){Ech E;ll cols=(ll)dim[w-1]*nl;
  if(w==1){for(int a=0;a<nl;a++)if(!(L[a].first%2==0&&L[a].second%2==1))E.add(SV{{a,1}});}
  for(int e=0;e<dim[w-1];e++){SV s;for(int a=0;a<nl;a++)s.push_back({e*nl+a,1});E.add(s);}
  if(w>1)for(int f=0;f<dim[w-2];f++)for(auto&r:rel){map<int,ll>m;for(auto&t:r)for(auto&u:act[w-1][f*nl+t[0]])m[u.first*nl+t[1]]+=t[2]*u.second;E.add(norm(m));}
  // reduce every column to nonpivot columns
  vector<int> nb(cols,-1);int d=0;for(int k=0;k<cols;k++)if(!E.R.count(k))nb[k]=d++;dim[w]=d;act[w].resize(cols);
  for(int k=0;k<cols;k++){if(nb[k]>=0){act[w][k]=SV{{nb[k],1}};continue;}SV r;auto&q=E.R[k];for(size_t j=0;j+1<q.size();j++)r=axpy(r,act[w][q[j].first],P-q[j].second);act[w][k]=r;}
  auto mul=[&](const SV&x,const vector<int>&as){SV r;for(auto&t:x)for(int a:as)r=axpy(r,act[w][(ll)t.first*nl+a],t.second);return r;};
  Ech T;string sd;for(int i=1;i<n;i++){Ech B;int A1=2*i-1,A2=2*i;vector<vector<int>> gens;for(int p=0;p<N;p++)for(int q=p+1;q<N;q++)if(p!=A1&&p!=A2&&q!=A1&&q!=A2)gens.push_back({id[p][q]});
   for(int p=0;p<N;p++)if(p!=A1&&p!=A2)gens.push_back({id[p][A1],id[p][A2]});gens.push_back({id[A1][A2]});
   for(auto&x:S[i])for(auto&g:gens)B.add(mul(x,g));S[i].clear();for(auto&t:B.R)S[i].push_back(t.second);sd+=" "+to_string(S[i].size());for(auto&x:S[i])T.add(x);}
  int q=d-(int)T.R.size();
  // flip-coinvariants: add x - flip(x)
  vector<SV> nf(d);for(ll k=0;k<cols;k++)if(nb[k]>=0){int e=k/nl,a=k%nl;nf[nb[k]]=mul(flip[e],{id[N-1-L[a].first][N-1-L[a].second]});}
  Ech G;int fr=0;for(int k=0;k<d;k++){SV x=axpy(SV{{k,1}},nf[k],P-1);if(G.add(x))fr++;T.add(x);}flip=nf;
  // class of p = t01 t23 t45 ...
  printf("n=%d w=%d firstentry+integrable=%d flip-invariant=%d softdims:%s | soft only=%d soft+flip=%d\n",n,w,d,d-fr,sd.c_str(),q,d-(int)T.R.size());
  if(w==n){SV x{{0,1}};for(int k=0;k<n;k++){SV r;for(auto&t:x)r=axpy(r,act[k+1][(ll)t.first*nl+id[2*k][2*k+1]],t.second);x=r;}printf("  path word t01.t23... outside soft span: %s\n",T.add(x)?"yes":"no");}
  fflush(stdout);}
}
