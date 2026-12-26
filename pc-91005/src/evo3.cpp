// evo3.cpp SECS SEED CMAX FLOOR OUT POOLS... : evolution of the central section only.
// Two-contact launcher of k steps is computed exactly from mu=m_1. Genome: k, mu, cc central half masses, log gaps.
// A prefix that reaches mirror-symmetric velocities gives the full word prefix (centre) mirrored reversed prefix.
#include <bits/stdc++.h>
using namespace std; typedef double D;
int n,d; 
int idx(int i){return min(i,n-i)-1;} // unknown index of particle i, -1 = unit
bool run(const vector<int>&w,const D*z,D*v,D (*g)[72],bool chk){
  D M[160];for(int i=0;i<=n;i++){int k=idx(i);M[i]=k<0?1:z[k];}
  for(int i=0;i<=n;i++){v[i]=i==0;for(int k=0;k<d;k++)g[i][k]=0;}
  for(int i:w){D a=M[i],b=M[i+1],s=a+b,dv=v[i]-v[i+1];if(chk&&dv<1e-9)return false;
    int ka=idx(i),kb=idx(i+1);D ca=2*b/s,cb=2*a/s;
    for(int k=0;k<d;k++){D da=(k==ka),db=(k==kb),dd=g[i][k]-g[i+1][k];
      D dca=2*(db*a-b*da)/(s*s),dcb=-dca; 
      g[i][k]-=dca*dv+ca*dd;g[i+1][k]+=dcb*dv+cb*dd;}
    v[i]-=ca*dv;v[i+1]+=cb*dv;}
  return true;}
bool lin(D A[72][73]){for(int i=0;i<d;i++){int p=i;for(int r=i;r<d;r++)if(fabs(A[r][i])>fabs(A[p][i]))p=r;if(fabs(A[p][i])<1e-11)return false;
  swap_ranges(A[i],A[i]+d+1,A[p]);for(int r=0;r<d;r++)if(r!=i){D f=A[r][i]/A[i][i];for(int c=i;c<=d;c++)A[r][c]-=f*A[i][c];}}return true;}


struct S{int k,cc,odd;D mn;vector<D>p;vector<int>u;vector<D>m;}; // p: mu, cc masses, g0, gaps of the particles right of the pair ; m: all half masses
// launcher: returns masses m_1.. of k+1 particles and pair state
bool lnch(D mu,int k,vector<D>&m,D&a,D&b,D&x,D&y){a=1;b=mu;x=(1-mu)/(1+mu);y=2/(1+mu);m={mu};for(int j=0;j<k;j++){D y1=-x*(a-b)/(2*b),r=y1/y;if(r<=-1||r>=1)return false;D q=b*(1-r)/(1+r);if(q>=1||q<=.05)return false;m.push_back(q);D vb=x+y1;/*a stops, b gets x+(b's rel)*/ D V=(a*x+b*y1)/(a+b);D nb=2*V-y1;D ny=y1+y;a=b;b=q;x=nb;y=ny;(void)vb;}return true;}

// small dense simplex: maximize s with (rows)z >= s, equalities, z>=0, sum of gaps <= 1. Returns s (0 if infeasible)
D margin(const vector<int>&u,const vector<D>&M,D X0,D Y0,int nl,bool odd){int V=nl+2; // gaps 0..nl-1, T=nl, s=nl+1
  typedef array<D,100> F;if(V>98)return 1;vector<F>A,Eq;F z0;z0.fill(0);vector<F>G(nl,z0);for(int i=0;i<nl;i++)G[i][i]=1;vector<D>v(nl+1,0.);v[0]=X0;v[1]=Y0;vector<F>tl(nl+1,z0);
  for(int e:u){D sl=v[e+1]-v[e];if(sl>-1e-10)return 0;F t;for(int j=0;j<V;j++)t[j]=-G[e][j]/sl;for(int q=e;q<=e+1;q++){F r;for(int j=0;j<V;j++)r[j]=t[j]-tl[q][j];A.push_back(r);tl[q]=t;}
    D a=M[e],b=M[e+1],W=(a*v[e]+b*v[e+1])/(a+b),x=2*W-v[e],y=2*W-v[e+1];for(int j=0;j<V;j++){G[e][j]+=(sl-(y-x))*t[j];if(e)G[e-1][j]+=(v[e]-x)*t[j];if(e+1<nl)G[e+1][j]+=(y-v[e+1])*t[j];}v[e]=x;v[e+1]=y;}
  for(int i=0;i<nl;i++)G[i][nl]+=v[i+1]-v[i];
  for(int i=0;2*i<nl-1;i++){F r;for(int j=0;j<V;j++)r[j]=G[i][j]-G[nl-1-i][j];Eq.push_back(r);}if(odd)Eq.push_back(G[nl/2]);
  for(int i=0;i<nl;i++){F r=z0;r[i]=1;A.push_back(r);}for(int j=0;2*j<=nl;j++){F r;for(int q=0;q<V;q++)r[q]=-tl[j][q]-tl[nl-j][q];r[nl]+=2;A.push_back(r);}
  int m=A.size()+2*Eq.size()+1;vector<vector<D>>T(m+1,vector<D>(V+1,0.));int r=0;static thread_local mt19937_64 Q(5);auto eps=[&]{return 1e-9*(1+(Q()%1000)/1000.);};
  auto put=[&](const F&f,D sg,D sc){D mx=1e-300;for(int j=0;j<nl+1;j++)mx=max(mx,fabs(f[j]));for(int j=0;j<=nl;j++)T[r][j]=sg*f[j]/mx;T[r][nl+1]=sc/mx;T[r][V]=eps();r++;};
  for(auto&f:A)put(f,-1,1);for(auto&f:Eq)put(f,1,0),put(f,-1,0);for(int j=0;j<nl;j++)T[r][j]=1;T[r][V]=1;r++;T[m][nl+1]=-1;
  for(int it=0;it<1500;it++){int c=-1;D b=-1e-9;for(int j=0;j<V;j++)if(T[m][j]<b)b=T[m][j],c=j;if(c<0)break;int p=-1;D br=1e99;for(int i=0;i<m;i++)if(T[i][c]>1e-9){D q=T[i][V]/T[i][c];if(q<br)br=q,p=i;}if(p<0)return 1;
    D pv=T[p][c];T[p][c]=1;for(D&x:T[p])x/=pv;for(int i=0;i<=m;i++)if(i!=p){D f=T[i][c];if(f==0)continue;T[i][c]=0;D*a=T[i].data(),*q=T[p].data();for(int j=0;j<=V;j++)a[j]-=f*q[j];}}
  return T[m][V];}
int main(int c,char**a){const int NMAX=getenv("NMAX")?atoi(getenv("NMAX")):999;const bool BYN=NMAX<999; // NMAX: search short chains, pool sorted by n
 D secs=atof(a[1]);mt19937_64 R(atoi(a[2]));int cmax=atoi(a[3]);D m1=atof(a[4]);string out=a[5];uniform_real_distribution<D>U(0,1);normal_distribution<D>N;
 map<int,vector<S>>P;auto t0=chrono::steady_clock::now();long kids=0,sols=0,nw=0,lps=0,rej=0;
 auto el=[&]{return chrono::duration<D>(chrono::steady_clock::now()-t0).count();};
 auto add=[&](S s){auto&v=P[BYN?2*(s.k+s.cc+1)+s.odd:2*s.cc+s.odd];for(auto&o:v)if(fabs(o.mn-s.mn)<1e-8)return false;if(v.size()>=40&&s.mn<v.back().mn)return false;v.push_back(s);sort(v.begin(),v.end(),[](const S&x,const S&y){return x.mn>y.mn;});if(v.size()>40)v.pop_back();sols++;return true;};
 for(int q=6;q<c;q++){ifstream f(a[q]);string l;while(getline(f,l)){istringstream is(l);S s;int L,np,nn;if(!(is>>nn>>s.mn>>np))continue;vector<D>p(np);for(D&x:p)is>>x;is>>L;s.u.resize(L);for(int&x:s.u)is>>x;if(!is)continue;int d0=nn/2;s.odd=nn%2;s.m.assign(p.begin(),p.begin()+d0);
   int k=0;vector<D>m;D A,B,x,y;for(int t=1;t<d0-1;t++){if(!lnch(p[0],t,m,A,B,x,y)||fabs(m[t]-p[t])>1e-7)break;k=t;}
   // launcher must also be the start of the word up to order: trust, Newton rechecks
   k-=(int)(R()%2);if(k<0)k=0;s.k=k;s.cc=d0-k-1;if(s.cc<1||s.cc>cmax||nn>NMAX)continue;s.p.push_back(p[0]);for(int i=k+1;i<d0;i++)s.p.push_back(p[i]);
   s.p.push_back(k>0?p[d0+k+1-2]:0);int tot=2*s.cc+(s.odd?2:1);for(int i=0;i<tot;i++){int e=d0+(k+2+i)-2;s.p.push_back(e<np?p[e]:0);}add(s);}}
 while(el()<secs){vector<int>ks;for(auto&q:P)if(q.second.size())ks.push_back(q.first);S par;
  if(ks.empty()||U(R)<.03){par.k=3+R()%12;par.cc=1+R()%min(6,cmax);par.odd=R()%2;par.mn=.3;par.p={max(m1,.3334)+.001*U(R)};for(int i=0;i<par.cc;i++)par.p.push_back(.36+.15*U(R));for(int i=0;i<2*par.cc+3-!par.odd;i++)par.p.push_back(3*U(R)-1);}
  else{par.mn=-1;int T=1+R()%5;while(T--){auto&v=P[ks[R()%ks.size()]];auto&o=v[min(v.size()-1,(size_t)(v.size()*U(R)*U(R)))];if(o.mn>par.mn)par=o;}}
  int k=par.k,cc=par.cc,odd=par.odd;vector<D>z(par.p.begin()+1,par.p.begin()+1+cc),h(par.p.begin()+1+cc,par.p.end());D mu=par.p[0];
  D o=U(R);if(o<.4&&cc<cmax){int rep=1+(U(R)<.3);while(rep--&&cc<cmax){int i=R()%(cc+1);z.insert(z.begin()+i,U(R)<.5?z[min(i,cc-1)]:m1+(.55-m1)*U(R));h.insert(h.begin()+1+i,h[R()%h.size()]);h.insert(h.end()-i,h[R()%h.size()]);cc++;}}
  else if(o<.5&&cc>1){int i=R()%cc;z.erase(z.begin()+i);h.erase(h.begin()+1+i);h.erase(h.end()-1-i);cc--;}
  else if(o<.6){if(odd){h.pop_back();odd=0;}else{h.push_back(h[R()%h.size()]);odd=1;}}
  else if(o<.78&&!ks.empty()){auto&v=P[ks[R()%ks.size()]];auto&q=v[R()%v.size()];int L=min(q.cc,2+(int)(R()%9));if(cc+L<=cmax){int f=R()%(q.cc-L+1),i=U(R)<.3?cc:R()%(cc+1);vector<D>zz(q.p.begin()+1+f,q.p.begin()+1+f+L),hl(q.p.begin()+1+q.cc+1+f,q.p.begin()+1+q.cc+1+f+L),hr(q.p.end()-f-L,q.p.end()-f);if(U(R)<.3)reverse(zz.begin(),zz.end());
     z.insert(z.begin()+i,zz.begin(),zz.end());h.insert(h.begin()+1+i,hl.begin(),hl.end());h.insert(h.end()-i,hr.begin(),hr.end());cc+=L;}}
  if(U(R)<.4)k=max(0,k+(int)(R()%5)-2);if(U(R)<.3)mu=max(m1,mu+.002*N(R)*U(R));
  int nl=2*(2+cc)-1-!odd; // local particles 0..nl
  int n=2*k+nl;d=n/2;::n=n;if(n>NMAX||d>70||(int)h.size()!=nl){continue;}
  int m=1+cc+(int)h.size();vector<D>p,r;p.push_back(mu);p.insert(p.end(),z.begin(),z.end());p.insert(p.end(),h.begin(),h.end());
  D big=U(R)<.4?.06:.012;for(int i=1;i<=cc;i++)p[i]+=big*N(R)*(U(R)<.5);for(int i=1+cc;i<m;i++)p[i]=min(6.,max(-5.,p[i]+(U(R)<.3?1.:.1)*N(R)));
  D lo=max(.2,min(.45,par.mn-.02+.03*U(R)));auto cl=[&](int i,D x){return min(i?.9:.45,max(i?lo:max(lo,m1),x));};for(int i=0;i<=cc;i++)p[i]=cl(i,p[i]);
  vector<D>lm;int hc=nl/2; // mirror pairs i<->nl-i
  auto sim=[&](const vector<D>&p,vector<int>&w,size_t&bl)->D{D v[160],M[160],x[160],A,B,X,Y;bl=0;w.clear();if(!lnch(p[0],k,lm,A,B,X,Y))return 9;M[0]=A;M[1]=B;for(int i=0;i<cc;i++)M[2+i]=p[1+i];for(int i=0;i<=nl/2;i++)M[nl-i]=M[i];if(!odd)M[nl/2]=M[nl/2];
   for(int i=0;i<=nl;i++)v[i]=0;v[0]=X;v[1]=Y;x[0]=0;for(int i=1;i<=nl;i++)x[i]=x[i-1]+exp(p[cc+i]);
   int ct[160]={0},miss=0;ct[0]=1;D b=9;auto need=[&](int i){return !(odd&&i==hc)&&ct[i]+ct[nl-1-i]<2;};for(int i=0;i<nl;i++)miss+=need(i);
   while(w.size()<10*(size_t)nl){int e=-1;D bt=1e99;for(int i=0;i<nl;i++){D dv=v[i]-v[i+1];if(dv>1e-9){D t=(x[i+1]-x[i])/dv;if(t<bt)bt=t,e=i;}}if(e<0)break;if(bt<0)bt=0;for(int i=0;i<=nl;i++)x[i]+=bt*v[i];
    D dv=v[e]-v[e+1],s=M[e]+M[e+1];v[e]-=2*M[e+1]*dv/s;v[e+1]+=2*M[e]*dv/s;w.push_back(e);miss-=need(e);if(e!=nl-1-e)miss-=need(nl-1-e);ct[e]++;miss+=need(e);if(e!=nl-1-e)miss+=need(nl-1-e);if(miss||(odd&&v[hc]<=v[hc+1]))continue;
    D q=0;for(int i=0;2*i<nl;i++)if(!(odd&&i==hc))q+=(v[i]-v[nl-i])*(v[i]-v[nl-i]);if(q<b)b=q,bl=w.size();}return b;};
  vector<int>w,w2;size_t bl,b2;D q=sim(p,w,bl);kids++;int ST=2500;set<vector<int>>seen;
  for(int st=0;st<ST;st++){D f=1-(D)st/ST,T=.002*f*f+1e-7,sc=.025*f*f+.0007;r=p;int C=1+R()%3;while(C--){D t=U(R);int i=t<.06?0:t<.5?1+R()%cc:1+cc+R()%(m-1-cc);if(i<=cc)r[i]=cl(i,r[i]+(i?sc:.05*sc)*N(R));else r[i]=min(7.,max(-6.,r[i]+8*sc*N(R)));}
   D q2=sim(r,w2,b2);if(q2>=q&&U(R)>=exp((q-q2)/T))continue;p=r;q=q2;w=w2;bl=b2;if(q>.004)continue;
   vector<int>u(w.begin(),w.begin()+bl);for(bool ch=true;ch;){ch=false;for(size_t j=0;j+1<u.size();j++)if(u[j]>u[j+1]+1)swap(u[j],u[j+1]),ch=true;}
   if(seen.size()>60||!seen.insert(u).second)continue;nw++;vector<int>fw={0};for(int j=1;j<=k;j++)fw.push_back(j),fw.push_back(j-1);for(int e:u)fw.push_back(e+k);
   D y[72];{D A,B,X,Y;lnch(p[0],k,lm,A,B,X,Y);for(int i=0;i<=k;i++)y[i]=lm[i];for(int i=0;i<cc;i++)y[k+1+i]=p[1+i];}static D V[160],G[160][72];bool ok=false;
   for(int it=0;it<25;it++){run(fw,y,V,G,false);static D A[72][73];D e2=0;for(int i=0;i<d;i++){for(int j=0;j<d;j++)A[i][j]=G[i][j]-G[n-i][j];A[i][d]=-(V[i]-V[n-i]);e2=max(e2,fabs(A[i][d]));}
    if(e2<2e-13){ok=true;break;}if(!lin(A))break;D mx=0;for(int j=0;j<d;j++)mx=max(mx,fabs(A[j][d]/A[j][j]));D s=min(1.,.05/mx);bool bad=false;for(int j=0;j<d;j++){y[j]+=s*A[j][d]/A[j][j];if(y[j]<.15||y[j]>1.1)bad=true;}if(bad)break;}
   if(!ok)continue;D mn=9,mx=0;for(int j=0;j<d;j++)mn=min(mn,y[j]),mx=max(mx,y[j]);if(mx>1-1e-7||y[0]<m1||!run(fw,y,V,G,true)||(odd&&V[d]-V[d+1]<1e-9))continue;
   S s;s.k=k;s.cc=cc;s.odd=odd;s.mn=mn;s.p=p;s.p[0]=y[0];for(int i=0;i<cc;i++)s.p[1+i]=y[k+1+i];s.u=fw;s.m.assign(y,y+d);auto&vv=P[BYN?n:2*cc+odd];if(vv.size()>=40&&mn<vv.back().mn)continue;bool dup=false;for(auto&o:vv)if(fabs(o.mn-mn)<1e-8)dup=true;if(dup)continue;{D A,B,X,Y;vector<D>lm2;if(!lnch(y[0],k,lm2,A,B,X,Y))continue;vector<D>M(nl+1);for(int i=0;i<=nl;i++)M[i]=i+k==0||i+k==n?1:y[idx(i+k)];lps++;D mg=margin(u,M,X,Y,nl,odd);if(mg<3e-7){rej++;continue;}}add(s);}}
 ofstream f(out);f.precision(16);for(auto&q:P)for(auto&s:q.second){int d=s.m.size(),n=2*d+(s.odd?1:0);vector<D>g(n-1,0.);int k=s.k;if(k>0)g[k-1]=s.p[1+s.cc];for(int i=0;i+2+s.cc<(int)s.p.size();i++)if(k+i<n-1)g[k+i]=s.p[2+s.cc+i];
   f<<n<<' '<<s.mn<<' '<<d+n-1;for(D x:s.m)f<<' '<<x;for(D x:g)f<<' '<<x;f<<' '<<s.u.size();for(int x:s.u)f<<' '<<x;f<<'\n';}
 printf("kids=%ld newton=%ld lp=%ld rej=%ld sols=%ld:",kids,nw,lps,rej,sols);for(auto&q:P)if(q.second.size())printf(" %d:%.5f",q.first,q.second[0].mn);puts("");}
