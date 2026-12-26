// symmetric perfect-transfer search: prefix w from (1,0..0) to mirror-symmetric velocities; full word = w (c) rev(mirror w)
#include <bits/stdc++.h>
using namespace std; typedef double D;
int n,d; 
int idx(int i){return min(i,n-i)-1;} // unknown index of particle i, -1 = unit
bool run(const vector<int>&w,const D*z,D*v,D (*g)[36],bool chk){
  D M[80];for(int i=0;i<=n;i++){int k=idx(i);M[i]=k<0?1:z[k];}
  for(int i=0;i<=n;i++){v[i]=i==0;for(int k=0;k<d;k++)g[i][k]=0;}
  for(int i:w){D a=M[i],b=M[i+1],s=a+b,dv=v[i]-v[i+1];if(chk&&dv<1e-9)return false;
    int ka=idx(i),kb=idx(i+1);D ca=2*b/s,cb=2*a/s;
    for(int k=0;k<d;k++){D da=(k==ka),db=(k==kb),dd=g[i][k]-g[i+1][k];
      D dca=2*(db*a-b*da)/(s*s),dcb=-dca; 
      g[i][k]-=dca*dv+ca*dd;g[i+1][k]+=dcb*dv+cb*dd;}
    v[i]-=ca*dv;v[i+1]+=cb*dv;}
  return true;}
bool lin(D A[36][37]){for(int i=0;i<d;i++){int p=i;for(int r=i;r<d;r++)if(fabs(A[r][i])>fabs(A[p][i]))p=r;if(fabs(A[p][i])<1e-11)return false;
  swap_ranges(A[i],A[i]+d+1,A[p]);for(int r=0;r<d;r++)if(r!=i){D f=A[r][i]/A[i][i];for(int c=i;c<=d;c++)A[r][c]-=f*A[i][c];}}return true;}

struct S{int n;D mn;vector<D>p;vector<int>u;};
int main(int c,char**a){D secs=atof(a[1]);mt19937_64 R(atoi(a[2]));int nmax=atoi(a[3]);D m1=atof(a[4]);string out=a[5];uniform_real_distribution<D>U(0,1);normal_distribution<D>N;
 map<int,vector<S>>P;auto t0=chrono::steady_clock::now();long kids=0,sols=0;
 auto el=[&]{return chrono::duration<D>(chrono::steady_clock::now()-t0).count();};
 auto add=[&](S s){auto&v=P[s.n];for(auto&o:v)if(fabs(o.mn-s.mn)<1e-8)return false;if(v.size()>=30&&s.mn<v.back().mn)return false;v.push_back(s);sort(v.begin(),v.end(),[](const S&x,const S&y){return x.mn>y.mn;});if(v.size()>30)v.pop_back();sols++;return true;};
 for(int k=6;k<c;k++){ifstream f(a[k]);string l;while(getline(f,l)){istringstream q(l);S s;int L;if(!(q>>s.n>>s.mn))continue;int np;q>>np;if(np<=0||np>120)continue;s.p.resize(np);for(D&x:s.p)q>>x;q>>L;s.u.resize(L);for(int&x:s.u)q>>x;if(q&&s.n<=nmax)add(s);}}
 while(el()<secs){vector<int>ks;for(auto&q:P)if(q.second.size()&&q.first<=nmax)ks.push_back(q.first);S par;
  if(ks.empty()||U(R)<.02){n=6+R()%(nmax-5);d=n/2;par.n=n;par.mn=.15;par.p.resize(d+n-1);for(int k=0;k<d+n-1;k++)par.p[k]=k<d?.2+.7*U(R):3*U(R)-1;}
  else{par.mn=-1;int T=1+R()%5;while(T--){auto&v=P[ks[R()%ks.size()]];auto&o=v[min(v.size()-1,(size_t)(v.size()*U(R)*U(R)))];if(o.mn>par.mn)par=o;}}
  n=par.n;d=n/2;vector<D>z(par.p.begin(),par.p.begin()+d),h(par.p.begin()+d,par.p.end());D o=U(R);int dn=0;
  if(o<.55&&n+2<=nmax){int i=R()%(d+1);z.insert(z.begin()+i,U(R)<.5?z[min(i,d-1)]:.25+.7*U(R));h.insert(h.begin()+min((size_t)i,h.size()),h[R()%h.size()]);h.insert(h.end()-min((size_t)i,h.size()-1),h[R()%h.size()]);dn=2;}
  else if(o<.65&&n>8){int i=R()%d;z.erase(z.begin()+i);h.erase(h.begin()+min((size_t)i,h.size()-1));h.pop_back();dn=-2;}
  else if(o<.72&&n<nmax&&n>7){if(n%2){h.pop_back();dn=-1;}else{h.push_back(h[R()%h.size()]);dn=1;}}
  n+=dn;d=n/2;if((int)z.size()!=d||(int)h.size()!=n-1)continue;int m=d+n-1;D p[128],r[128];copy(z.begin(),z.end(),p);copy(h.begin(),h.end(),p+d);
  D big=U(R)<.4?.12:.02;for(int k=0;k<d;k++)p[k]+=big*N(R)*(U(R)<.5);for(int k=d;k<m;k++)p[k]=min(6.,max(-5.,p[k]+(U(R)<.3?1.:.1)*N(R)));
  D lo=min(.36,par.mn-.03+.05*U(R));auto cl=[&](int k,D x){return min(.985,max(k?lo:max(lo,m1),x));};for(int k=0;k<d;k++)p[k]=cl(k,p[k]);
  auto sim=[&](const D*p,vector<int>&w,size_t&bl){D v[80],M[80],x[80];w.clear();for(int i=0;i<=n;i++){int k=idx(i);M[i]=k<0?1:p[k];v[i]=i==0;x[i]=i?x[i-1]+(i==1?1:exp(p[d+i-2])):0;}
   int ct[80]={0},miss=0;D b=9;bl=0;auto need=[&](int i){return !(n%2&&i==d)&&ct[i]+ct[n-1-i]<2;};for(int i=0;i<n;i++)miss+=need(i);
   while(w.size()<8*(size_t)n){int e=-1;D bt=1e99;for(int i=0;i<n;i++){D dv=v[i]-v[i+1];if(dv>1e-9){D t=(x[i+1]-x[i])/dv;if(t<bt)bt=t,e=i;}}if(e<0)break;if(bt<0)bt=0;for(int i=0;i<=n;i++)x[i]+=bt*v[i];
    D dv=v[e]-v[e+1],s=M[e]+M[e+1];v[e]-=2*M[e+1]*dv/s;v[e+1]+=2*M[e]*dv/s;w.push_back(e);ct[e]++;miss=0;for(int i=0;i<n;i++)miss+=need(i);if(miss||(n%2&&v[d]<=v[d+1]))continue;
    D q=0;for(int i=0;i<d;i++)q+=(v[i]-v[n-i])*(v[i]-v[n-i]);if(q<b)b=q,bl=w.size();}return b;};
  vector<int>w,w2;size_t bl,b2;D q=sim(p,w,bl);kids++;int ST=2500;set<vector<int>>seen;
  for(int st=0;st<ST;st++){D f=1-(D)st/ST,T=.004*f*f+1e-7,sc=.04*f*f+.001;copy(p,p+m,r);int cc=1+R()%3;while(cc--){int k=U(R)<.5?R()%d:d+R()%(n-1);if(k<d)r[k]=cl(k,r[k]+sc*N(R));else r[k]=min(6.,max(-5.,r[k]+6*sc*N(R)));}
   D q2=sim(r,w2,b2);if(q2>=q&&U(R)>=exp((q-q2)/T))continue;copy(r,r+m,p);q=q2;w=w2;bl=b2;if(q>.02)continue;
   vector<int>u(w.begin(),w.begin()+bl);for(bool ch=true;ch;){ch=false;for(size_t j=0;j+1<u.size();j++)if(u[j]>u[j+1]+1)swap(u[j],u[j+1]),ch=true;}
   if(!seen.insert(u).second)continue;D y[36];copy(p,p+d,y);D V[80],G[80][36];bool ok=false;
   for(int it=0;it<30;it++){run(u,y,V,G,false);D A[36][37],e2=0;for(int i=0;i<d;i++){for(int k=0;k<d;k++)A[i][k]=G[i][k]-G[n-i][k];A[i][d]=-(V[i]-V[n-i]);e2=max(e2,fabs(A[i][d]));}
    if(e2<1e-13){ok=true;break;}if(!lin(A))break;D mx=0;for(int k=0;k<d;k++)mx=max(mx,fabs(A[k][d]/A[k][k]));D s=min(1.,.1/mx);bool bad=false;for(int k=0;k<d;k++){y[k]+=s*A[k][d]/A[k][k];if(y[k]<.08||y[k]>1.3)bad=true;}if(bad)break;}
   if(!ok)continue;D mn=9,mx=0;for(int k=0;k<d;k++)mn=min(mn,y[k]),mx=max(mx,y[k]);if(mx>1-1e-7||y[0]<m1||!run(u,y,V,G,true)||(n%2&&V[d]-V[d+1]<1e-9))continue;
   S s;s.n=n;s.mn=mn;s.p.assign(p,p+m);copy(y,y+d,s.p.begin());s.u=u;add(s);if(mn>1./3){printf("HIT %d %.12f\n",n,mn);fflush(stdout);}}}
 ofstream f(out);f.precision(16);for(auto&q:P)for(auto&s:q.second){f<<s.n<<' '<<s.mn<<' '<<s.p.size();for(D x:s.p)f<<' '<<x;f<<' '<<s.u.size();for(int x:s.u)f<<' '<<x;f<<'\n';}
 printf("kids=%ld sols=%ld:",kids,sols);for(auto&q:P)if(q.second.size())printf(" %d:%.4f",q.first,q.second[0].mn);puts("");}
