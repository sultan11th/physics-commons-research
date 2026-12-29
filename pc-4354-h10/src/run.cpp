// Metropolis sampling of psi^2 and measurement of e(x) and of drawn neighbours. One chain per thread.
// usage: run base start n outfile seed sweeps [previous outfile: continue each chain from its stored configuration]
#include "ev.hpp"
#include <random>
#include <string>
#include <map>
static const double Er=-0.760115*256;
struct Meas{double l0,e,Z,Vv;int sg,np,nh;vector<double> w;vector<Hop> h;};
static Meas measure(Eval<float>&E,const uint8_t*x){Meas r;r.sg=E.amp(x,r.l0);r.h=hops(x);r.nh=r.h.size();r.np=0;r.Z=0;double T=0;uint8_t y[512];memcpy(y,x,512);
 for(auto&h:r.h){double l;y[h.sp*N+h.i]=0;y[h.sp*N+h.j]=1;int s=E.amp(y,l);y[h.sp*N+h.i]=1;y[h.sp*N+h.j]=0;double w=-h.sg*r.sg*s*exp(l-r.l0);r.w.push_back(w);T+=w;r.Z+=fabs(w);r.np+=w>0;}
 int d=0;for(int i=0;i<N;i++)d+=x[i]&x[N+i];r.Vv=8*d;r.e=r.Vv+T-Er;return r;}
static std::string hex(const uint8_t*x){std::string s;for(int i=0;i<512;i+=4){int v=x[i]*8+x[i+1]*4+x[i+2]*2+x[i+3];s+="0123456789abcdef"[v];}return s;}
static int Kf(double e){
#ifdef K1
 return 1; // diagnostic run only
#endif
 e=fabs(e);return e<2?1:e<3?3:e<4?6:e<6?12:20;}
int main(int c,char**v){if(c<7)return 9;Net n;Plan P;std::string b=v[1];n.load((b+".w").c_str());P.load((b+".p").c_str());int st=atoi(v[2]),nn=atoi(v[3]),sw=atoi(v[6]);unsigned long seed=atol(v[5]);
 vector<uint8_t> S(8192*512);FILE*f=fopen((b+".s").c_str(),"rb");if(!f||fread(S.data(),1,S.size(),f)!=S.size())return 1;fclose(f);
 if(c>7){FILE*g=fopen(v[7],"r");static char ln[4096],hx[256];int ch;vector<char> got(8192,0);while(fgets(ln,4096,g))if(ln[0]=='C'&&sscanf(ln,"C %d %200s",&ch,hx)==2){for(int i=0;i<128;i++){int q=hx[i]<='9'?hx[i]-'0':hx[i]-'a'+10;for(int k=0;k<4;k++)S[(size_t)ch*512+4*i+k]=(q>>(3-k))&1;}got[ch]=1;}fclose(g);for(int i=st;i<st+nn;i++)if(!got[i]){printf("missing %d\n",i);return 8;}}
 vector<char> done(8192,0);{FILE*g=fopen(v[4],"r");char ln[4096];int ch;if(g){while(fgets(ln,4096,g))if(ln[0]=='E'&&sscanf(ln,"E %d",&ch)==1)done[ch]=1;fclose(g);}}
 FILE*o=fopen(v[4],"a");double t0=now();int cnt=0;
 #pragma omp parallel
 {Eval<float> E(n,P);
 #pragma omp for schedule(dynamic,1)
 for(int k=st;k<st+nn;k++){if(done[k])continue;double t1=now();uint8_t x[512];memcpy(x,&S[(size_t)k*512],512);std::mt19937_64 rg(seed*1000003ul+k);std::uniform_real_distribution<double> U(0,1);
  // proposal: one of the 224 electrons, one of 4 directions, both uniform. It is symmetric. A blocked move is a rejection.
  vector<int> pos;for(int i=0;i<512;i++)if(x[i])pos.push_back(i);double l=0;int na=0,nt=0;if(sw)E.amp(x,l);
  for(int q=0;q<sw*224;q++){int p=(int)(U(rg)*224),d=(int)(U(rg)*4);double u=U(rg);int sp=pos[p]/N,i=pos[p]%N,a=i/16,bb=i%16;int j=d==0?((a+1)&15)*16+bb:d==1?((a+15)&15)*16+bb:d==2?a*16+((bb+1)&15):a*16+((bb+15)&15);
   if(x[sp*N+j])continue;nt++;x[sp*N+i]=0;x[sp*N+j]=1;double l2;E.amp(x,l2);if(log(u)<2*(l2-l)){l=l2;pos[p]=sp*N+j;na++;}else{x[sp*N+i]=1;x[sp*N+j]=0;}}
  Meas R=measure(E,x);std::string out;char ln[512];snprintf(ln,512,"C %d ",k);out=ln+hex(x)+"\n";int K_=Kf(R.e);
  snprintf(ln,512,"X %d %.8f %.9f %.0f %.9f %d %d %d %d %d %.1e\n",k,R.l0,R.e,R.Vv,R.Z,R.nh,R.np,K_,nt,na,sw?fabs(l-R.l0):0.);out+=ln;
  for(int d=0;d<K_;d++){double u=U(rg)*R.Z;size_t h=0;while(h+1<R.w.size()&&(u-=fabs(R.w[h]))>0)h++;auto&H=R.h[h];uint8_t y[512];memcpy(y,x,512);y[H.sp*N+H.i]=0;y[H.sp*N+H.j]=1;Meas Q=measure(E,y);
   snprintf(ln,512,"N %d %d %d %d %.10f %.9f %.0f %.9f %.8f\n",k,H.sp,H.i,H.j,R.w[h],Q.e,Q.Vv,Q.Z,Q.l0);out+=ln;}
  snprintf(ln,512,"E %d %.0f\n",k,now()-t1);out+=ln;
  #pragma omp critical
  {fputs(out.c_str(),o);fflush(o);cnt++;printf("chain %d finished, %d in this run, %.0f s\n",k,cnt,now()-t0);fflush(stdout);}
 }}
 fclose(o);printf("END %d chains %.0f s\n",cnt,now()-t0);}
