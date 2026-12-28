// Exact diagonalisation of the twisted periodic clock ring in blocks of charge Q, twist D and momentum n.
// H = sum_i f[p_i] + sum_i sum_m c_m |p_i+m, p_{i+1}-m><p_i, p_{i+1}|, last bond times w^{D m}.
// Momentum P = 2 pi (n + Q D/5)/N. usage: ed f0 f1 f2 f3 f4 N Q D n0 n1 nev maxit outfile
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <complex>
#include <algorithm>
#include <cstdint>
#include <omp.h>
using namespace std; typedef complex<double> cd; typedef uint32_t u32; typedef int64_t i64;
extern "C" void dstev_(const char*,const int*,double*,double*,double*,const int*,double*,int*);
int main(int ac,char**av){
  double f[5]; for(int i=0;i<5;i++) f[i]=atof(av[1+i]);
  int N=atoi(av[6]),Q=atoi(av[7]),D=atoi(av[8]),n0=atoi(av[9]),n1=atoi(av[10]),nev=atoi(av[11]),maxit=atoi(av[12]);
  FILE*out=fopen(av[13],"a"); const double PI=acos(-1.0);
  cd c[5]; for(int m=0;m<5;m++){c[m]=0; for(int j=0;j<5;j++) c[m]+=f[j]*polar(1.0,-2*PI*j*m/5)/5.0;}
  vector<i64> pw(N+1,1); for(int i=1;i<=N;i++) pw[i]=pw[i-1]*5; i64 tot=pw[N];
  // reps of charge Q
  vector<u32> idx(tot,0xffffffffu); vector<uint8_t> code(tot,0); vector<u32> reps; vector<uint8_t> per;
  for(i64 s=0;s<tot;s++){ if(idx[s]!=0xffffffffu) continue; int q=0; i64 t=s; for(int i=0;i<N;i++){q+=t%5;t/=5;}
    if(q%5!=Q) continue; u32 id=reps.size(); reps.push_back(s); t=s; int S=0,j=0;
    do{ idx[t]=id; code[t]=j*5+S; int hi=t/pw[N-1]; t=(t%pw[N-1])*5+hi; j++; S=(S+hi)%5; }while(t!=s); per.push_back(j*5+S>255?0:j*5+S); }
  size_t M=reps.size();
  // per code: period j and accumulated digit sum S
  int nm=0; // hops: N bonds * 4
  size_t nh=(size_t)N*4; vector<u32> col(M*nh); vector<uint8_t> ph(M*nh); // phase code: m-1 + 4*( a + 5*j )
  vector<double> diag(M);
  #pragma omp parallel for schedule(static)
  for(size_t r=0;r<M;r++){ int d[32]; i64 t=reps[r]; double e=0; for(int i=0;i<N;i++){d[i]=t%5;t/=5;e+=f[d[i]]+c[0].real();} diag[r]=e;
    size_t k=r*nh; for(int i=0;i<N;i++){int i2=(i+1)%N; for(int m=1;m<5;m++){ int a=(d[i]+m)%5,b=(d[i2]+5-m)%5; i64 s=(i64)reps[r]+(a-d[i])*pw[i]+(b-d[i2])*pw[i2];
      int j=code[s]/5,S=code[s]%5; int al=(i==N-1)?D*m:0; // |s> = w^{+D S} T_D^j |r'>
      al=(al+D*S)%5; col[k]=idx[s]; ph[k]=(m-1)+4*(al+5*0); ph[k]=(uint8_t)((m-1)+4*al); // j stored in separate table below
      k++; (void)j; } } }
  vector<uint8_t> jj(M*nh);
  #pragma omp parallel for schedule(static)
  for(size_t r=0;r<M;r++){ int d[32]; i64 t=reps[r]; for(int i=0;i<N;i++){d[i]=t%5;t/=5;} size_t k=r*nh;
    for(int i=0;i<N;i++){int i2=(i+1)%N; for(int m=1;m<5;m++){ int a=(d[i]+m)%5,b=(d[i2]+5-m)%5; i64 s=(i64)reps[r]+(a-d[i])*pw[i]+(b-d[i2])*pw[i2]; jj[k++]=code[s]/5; }}}
  for(int n=n0;n<=n1;n++){ double kap=2*PI*(n+Q*D/5.0)/N;
    vector<double> nu(M); size_t good=0; for(size_t r=0;r<M;r++){int j=per[r]/5,S=per[r]%5; if(j==N){nu[r]=1/sqrt((double)N)*1.0;good++;continue;}
      // T_D^j|r> = w^{-D S}|r>, allowed if e^{i kap j} w^{-D S}=1
      cd z=polar(1.0,kap*j-2*PI*D*S/5); if(abs(z-1.0)<1e-9){nu[r]=1/sqrt((double)j);good++;} else nu[r]=0; }
    cd tab[20*32]; for(int j=0;j<N;j++)for(int al=0;al<5;al++)for(int m=1;m<5;m++) tab[(m-1)+4*al+20*j]=c[m]*polar(1.0,2*PI*al/5-kap*j);
    vector<double> nui(M); for(size_t r=0;r<M;r++) nui[r]=nu[r]>0?1/nu[r]:0;
    auto mv=[&](const vector<cd>&x,vector<cd>&y){
      #pragma omp parallel for schedule(static)
      for(size_t r=0;r<M;r++){ if(nu[r]==0){y[r]=0;continue;} cd s=0; size_t k=r*nh; for(size_t h=0;h<nh;h++,k++) s+=conj(tab[ph[k]+20*jj[k]])*(nu[col[k]]*x[col[k]]); y[r]=diag[r]*x[r]+s*nui[r]; } };
    // matrix element <r'|H|r> = tab * nu_{r'}/nu_r, row r of H is the conjugate of column r
    vector<vector<cd>> V; vector<double> al,be; vector<cd> v(M),w(M); srand(7+n);
    double nr=0; for(size_t r=0;r<M;r++){v[r]=nu[r]>0?cd(rand()/(double)RAND_MAX-.5,rand()/(double)RAND_MAX-.5):cd(0);nr+=norm(v[r]);} nr=sqrt(nr); for(auto&z:v)z/=nr;
    vector<double> ev,rs; int it=0;
    for(it=0;it<maxit;it++){ V.push_back(v); mv(v,w); double a=0;
      #pragma omp parallel for reduction(+:a)
      for(size_t r=0;r<M;r++) a+=(conj(v[r])*w[r]).real();
      al.push_back(a);
      for(int pass=0;pass<2;pass++){ int K=V.size(); vector<cd> ov(K);
        #pragma omp parallel for schedule(dynamic)
        for(int q=0;q<K;q++){ double sr=0,si=0; const cd*vq=V[q].data(); for(size_t r=0;r<M;r++){sr+=vq[r].real()*w[r].real()+vq[r].imag()*w[r].imag(); si+=vq[r].real()*w[r].imag()-vq[r].imag()*w[r].real();} ov[q]=cd(sr,si);}
        #pragma omp parallel for schedule(static)
        for(size_t b=0;b<(M+4095)/4096;b++) for(int q=0;q<K;q++){ const cd*vq=V[q].data(); double or_=ov[q].real(),oi=ov[q].imag(); for(size_t r=b*4096;r<min(M,(b+1)*4096);r++) w[r]-=cd(or_*vq[r].real()-oi*vq[r].imag(),or_*vq[r].imag()+oi*vq[r].real()); } }
      double b=0; for(size_t r=0;r<M;r++) b+=norm(w[r]); b=sqrt(b); be.push_back(b); int K=al.size();
      bool stop=(b<1e-9)||it==maxit-1;
      if(stop||(K>=30&&K%10==0)){ vector<double> d=al,e=be,z((size_t)K*K),wk(2*K); int info; dstev_("V",&K,d.data(),e.data(),z.data(),&K,wk.data(),&info);
        ev.clear();rs.clear(); bool ok=true; for(int q=0;q<min(nev,K);q++){ev.push_back(d[q]);rs.push_back(fabs(b*z[(size_t)q*K+K-1])); if(rs.back()>1e-7)ok=false;} if(ok||stop){it++;break;} }
      for(size_t r=0;r<M;r++) v[r]=w[r]/b; }
    fprintf(out,"%d %d %d %d %zu %d",N,Q,D,n,good,it); for(size_t q=0;q<ev.size();q++) fprintf(out," %.9f",ev[q]); fprintf(out," | %.1e\n",rs.empty()?0.:*max_element(rs.begin(),rs.end())); fflush(out);
  }
}
