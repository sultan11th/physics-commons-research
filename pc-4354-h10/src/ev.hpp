#include <immintrin.h>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <cstdint>
#include <algorithm>
#include <chrono>
#include <omp.h>
typedef __m512 V; using std::vector;
static const int L=16,N=256;
static double now(){return std::chrono::duration<double>(std::chrono::steady_clock::now().time_since_epoch()).count();}
static float* al(size_t n){return (float*)aligned_alloc(64,(n*4+63)/64*64);}
static bool ERF=false;
#pragma omp threadprivate(ERF)
static inline V vexp(V x){ x=_mm512_max_ps(_mm512_min_ps(x,_mm512_set1_ps(88)),_mm512_set1_ps(-87));
 V n=_mm512_roundscale_ps(_mm512_mul_ps(x,_mm512_set1_ps(1.44269504f)),0);
 V r=_mm512_fnmadd_ps(n,_mm512_set1_ps(0.693359375f),x); r=_mm512_fnmadd_ps(n,_mm512_set1_ps(-2.12194440e-4f),r);
 V p=_mm512_set1_ps(1.9875691500e-4f);
 for(float c:{1.3981999507e-3f,8.3334519073e-3f,4.1665795894e-2f,1.6666665459e-1f,5.0000001201e-1f,1.f,1.f}) p=_mm512_fmadd_ps(p,r,_mm512_set1_ps(c));
 return _mm512_scalef_ps(p,n);}
static inline void gelu(float*o,const float*x,float s,int n){
 if(ERF){V S=_mm512_set1_ps(s*0.70710678f),h=_mm512_set1_ps(0.70710678f),one=_mm512_set1_ps(1);for(int i=0;i<n;i+=16){V z=_mm512_mul_ps(_mm512_load_ps(x+i),S),a=_mm512_abs_ps(z),t=_mm512_div_ps(one,_mm512_fmadd_ps(a,_mm512_set1_ps(.5f),one));
  V p=_mm512_set1_ps(0.17087277f);for(float c:{-0.82215223f,1.48851587f,-1.13520398f,0.27886807f,-0.18628806f,0.09678418f,0.37409196f,1.00002368f,-1.26551223f})p=_mm512_fmadd_ps(p,t,_mm512_set1_ps(c));
  V q=_mm512_mul_ps(t,vexp(_mm512_fnmadd_ps(a,a,p)));/*erfc(|z|)*/__mmask16 m=_mm512_cmp_ps_mask(z,_mm512_setzero_ps(),_CMP_LT_OQ);V r=_mm512_mask_sub_ps(_mm512_sub_ps(_mm512_set1_ps(2),q),m,q,_mm512_setzero_ps());/*1+erf(z)*/
  _mm512_store_ps(o+i,_mm512_mul_ps(_mm512_mul_ps(z,h),r));}return;}
 V S=_mm512_set1_ps(s),k=_mm512_set1_ps(-2*0.79788456f),c=_mm512_set1_ps(0.044715f),one=_mm512_set1_ps(1);
 for(int i=0;i<n;i+=16){V v=_mm512_mul_ps(_mm512_load_ps(x+i),S);V u=_mm512_mul_ps(_mm512_fmadd_ps(_mm512_mul_ps(v,v),_mm512_mul_ps(c,v),v),k);
  _mm512_store_ps(o+i,_mm512_div_ps(v,_mm512_add_ps(one,vexp(u))));}}
struct Net{int C,nb,E;vector<float> emb,b,hw,hb;vector<float*> W;vector<float> raw;
 void load(const char*fn){FILE*f=fopen(fn,"rb");int h[3];if(!f||fread(h,4,3,f)!=3)exit(1);C=h[0];nb=h[1];E=h[2];
  auto rd=[&](vector<float>&v,size_t n){v.resize(n);if(fread(v.data(),4,n,f)!=n)exit(2);};
  rd(emb,4*C);b.resize(2*nb*C);W.resize(2*nb);raw.resize((size_t)2*nb*C*C*9);
  static const double G[6][3]={{.25,0,0},{-1/6.,-1/6.,-1/6.},{-1/6.,1/6.,-1/6.},{1/24.,1/12.,1/6.},{1/24.,-1/12.,1/6.},{0,0,1}};
  int P=(C+5)/6*6;
  for(int l=0;l<2*nb;l++){float*r=&raw[(size_t)l*C*C*9];if(fread(r,4,(size_t)C*C*9,f)!=(size_t)C*C*9)exit(3);if(fread(&b[l*C],4,C,f)!=(size_t)C)exit(3);
   W[l]=al((size_t)36*P*C);memset(W[l],0,(size_t)36*P*C*4);
   for(int o=0;o<C;o++)for(int c=0;c<C;c++){float*g=r+((size_t)o*C+c)*9;for(int a=0;a<6;a++)for(int e=0;e<6;e++){double s=0;for(int x=0;x<3;x++)for(int y=0;y<3;y++)s+=G[a][x]*G[e][y]*g[x*3+y];
     W[l][(size_t)(a*6+e)*P*C+(size_t)(o/6)*6*C+c*6+o%6]=s;}}}
  rd(hw,E*C);rd(hb,E);fclose(f);}
};
// one image row group -> phases
static inline void tr4(V r[4]){ // r[ti] over j -> r[p] over (ti,tj)
 const __m512i ix=_mm512_setr_epi32(0,4,8,12,1,5,9,13,2,6,10,14,3,7,11,15);V a[4];for(int i=0;i<4;i++)a[i]=_mm512_permutexvar_ps(ix,r[i]);
 V t0=_mm512_shuffle_f32x4(a[0],a[1],0x44),t1=_mm512_shuffle_f32x4(a[0],a[1],0xEE),t2=_mm512_shuffle_f32x4(a[2],a[3],0x44),t3=_mm512_shuffle_f32x4(a[2],a[3],0xEE);
 r[0]=_mm512_shuffle_f32x4(t0,t2,0x88);r[1]=_mm512_shuffle_f32x4(t0,t2,0xDD);r[2]=_mm512_shuffle_f32x4(t1,t3,0x88);r[3]=_mm512_shuffle_f32x4(t1,t3,0xDD);}
static inline void tr4i(V r[4]){ // inverse
 V t0=_mm512_shuffle_f32x4(r[0],r[1],0x44),t1=_mm512_shuffle_f32x4(r[0],r[1],0xEE),t2=_mm512_shuffle_f32x4(r[2],r[3],0x44),t3=_mm512_shuffle_f32x4(r[2],r[3],0xEE);
 V a[4]={_mm512_shuffle_f32x4(t0,t2,0x88),_mm512_shuffle_f32x4(t0,t2,0xDD),_mm512_shuffle_f32x4(t1,t3,0x88),_mm512_shuffle_f32x4(t1,t3,0xDD)};
 const __m512i ix=_mm512_setr_epi32(0,4,8,12,1,5,9,13,2,6,10,14,3,7,11,15);for(int i=0;i<4;i++)r[i]=_mm512_permutexvar_ps(ix,a[i]);}
#define K(x) _mm512_set1_ps(x)
static inline void BT(const V d[6],V o[6]){V a=_mm512_fnmadd_ps(K(4),d[2],d[4]),b=_mm512_fnmadd_ps(K(4),d[1],d[3]),c=_mm512_sub_ps(d[4],d[2]),e=_mm512_mul_ps(K(2),_mm512_sub_ps(d[3],d[1]));
 o[0]=_mm512_add_ps(_mm512_fmadd_ps(K(4),d[0],d[4]),_mm512_mul_ps(K(-5),d[2]));o[1]=_mm512_add_ps(a,b);o[2]=_mm512_sub_ps(a,b);o[3]=_mm512_add_ps(c,e);o[4]=_mm512_sub_ps(c,e);
 o[5]=_mm512_add_ps(_mm512_fmadd_ps(K(4),d[1],d[5]),_mm512_mul_ps(K(-5),d[3]));}
static inline void AT(const V m[6],V o[4]){V a=_mm512_add_ps(m[1],m[2]),b=_mm512_sub_ps(m[1],m[2]),c=_mm512_add_ps(m[3],m[4]),d=_mm512_sub_ps(m[3],m[4]);
 o[0]=_mm512_add_ps(m[0],_mm512_add_ps(a,c));o[1]=_mm512_fmadd_ps(K(2),d,b);o[2]=_mm512_fmadd_ps(K(4),c,a);o[3]=_mm512_add_ps(_mm512_fmadd_ps(K(8),d,b),m[5]);}
// kernel: R rows x 4 zmm
template<int R> static inline void ker(const float*w,const float*x,float*y,int k,bool acc){V a[R][4];for(int r=0;r<R;r++)for(int v=0;v<4;v++)a[r][v]=acc?_mm512_load_ps(y+r*64+v*16):_mm512_setzero_ps();
 for(int c=0;c<k;c++){V x0=_mm512_load_ps(x),x1=_mm512_load_ps(x+16),x2=_mm512_load_ps(x+32),x3=_mm512_load_ps(x+48);
  #pragma GCC unroll 6
  for(int r=0;r<R;r++){V q=_mm512_set1_ps(w[r]);a[r][0]=_mm512_fmadd_ps(q,x0,a[r][0]);a[r][1]=_mm512_fmadd_ps(q,x1,a[r][1]);a[r][2]=_mm512_fmadd_ps(q,x2,a[r][2]);a[r][3]=_mm512_fmadd_ps(q,x3,a[r][3]);}
  w+=6;x+=64;}
 for(int r=0;r<R;r++)for(int v=0;v<4;v++)_mm512_store_ps(y+r*64+v*16,a[r][v]);}
struct Scr{float*x,*h,*X,*Y;void init(int C){x=al(C*8*N);h=al(C*8*N);X=al((size_t)36*2*C*64);Y=al((size_t)36*2*(C+6)*64);}};
// act layout: [c][img8][256]
static void conv(const Net&n,int l,float*h,Scr&s){int C=n.C,P=(C+5)/6*6;const size_t FX=2*C*64,FY=2*(size_t)(C+6)*64;
 for(int c=0;c<C;c++)for(int g=0;g<8;g++){const float*z=h+(size_t)(c*8+g)*N;V R[6][4],row[16];for(int i=0;i<16;i++)row[i]=_mm512_load_ps(z+16*i);
  for(int t=0;t<4;t++){V d[6],o[6];for(int a=0;a<6;a++)d[a]=row[(4*t+a+15)&15];BT(d,o);for(int a=0;a<6;a++)R[a][t]=o[a];}
  for(int a=0;a<6;a++){tr4(R[a]);V d[6]={_mm512_permute_ps(R[a][3],0x93),R[a][0],R[a][1],R[a][2],R[a][3],_mm512_permute_ps(R[a][0],0x39)},o[6];BT(d,o);
   for(int b=0;b<6;b++)_mm512_store_ps(s.X+(a*6+b)*FX+(size_t)(g/4)*C*64+c*64+(g%4)*16,o[b]);}}
 for(int f=0;f<36;f++)for(int p=0;p<2;p++){const float*x=s.X+f*FX+(size_t)p*C*64;float*y=s.Y+f*FY+(size_t)p*(C+6)*64;const float*w=n.W[l]+(size_t)f*P*C;
  int k1=(C+1)/2;for(int q=0;q<2;q++){int k0=q?k1:0,kn=q?C-k1:k1;for(int o=0;o<C;o+=6){const float*ww=w+(size_t)o*C+k0*6;
    switch(std::min(6,C-o)){case 6:ker<6>(ww,x+k0*64,y+o*64,kn,q);break;case 5:ker<5>(ww,x+k0*64,y+o*64,kn,q);break;case 4:ker<4>(ww,x+k0*64,y+o*64,kn,q);break;case 3:ker<3>(ww,x+k0*64,y+o*64,kn,q);break;case 2:ker<2>(ww,x+k0*64,y+o*64,kn,q);break;case 1:ker<1>(ww,x+k0*64,y+o*64,kn,q);}}}}
 for(int c=0;c<C;c++)for(int g=0;g<8;g++){V T[6][4];for(int a=0;a<6;a++){V m[6];for(int b=0;b<6;b++)m[b]=_mm512_load_ps(s.Y+(a*6+b)*FY+(size_t)(g/4)*(C+6)*64+c*64+(g%4)*16);AT(m,T[a]);tr4i(T[a]);}
  V bb=K(n.b[l*C+c]);for(int t=0;t<4;t++){V m[6],o[4];for(int a=0;a<6;a++)m[a]=T[a][t];AT(m,o);for(int i=0;i<4;i++)_mm512_store_ps(h+(size_t)(c*8+g)*N+16*(4*t+i),_mm512_add_ps(o[i],bb));}}}
static void cnn(const Net&n,const uint8_t (*im)[512],float*Z,Scr&s){int C=n.C;
 for(int c=0;c<C;c++)for(int g=0;g<8;g++)for(int i=0;i<N;i++)s.x[(size_t)(c*8+g)*N+i]=n.emb[(im[g][i]+2*im[g][N+i])*C+c];
 for(int b=0;b<n.nb;b++){for(int g=0;g<8;g++){double q=0;for(int c=0;c<C;c++){const float*z=s.x+(size_t)(c*8+g)*N;V a=_mm512_setzero_ps();for(int i=0;i<N;i+=16){V v=_mm512_load_ps(z+i);a=_mm512_fmadd_ps(v,v,a);}q+=_mm512_reduce_add_ps(a);}
   float r=1/sqrt(q/(C*N)+1e-5);for(int c=0;c<C;c++)gelu(s.h+(size_t)(c*8+g)*N,s.x+(size_t)(c*8+g)*N,r,N);}
  conv(n,2*b,s.h,s);gelu(s.h,s.h,1,C*8*N);conv(n,2*b+1,s.h,s);for(int i=0;i<C*8*N;i+=16)_mm512_store_ps(s.x+i,_mm512_add_ps(_mm512_load_ps(s.x+i),_mm512_load_ps(s.h+i)));}
 float sc=1/sqrtf(n.nb+1.f);// Z[g][site][e]
 vector<float> t(8*N);
 for(int e=0;e<n.E;e++){std::fill(t.begin(),t.end(),n.hb[e]);for(int c=0;c<C;c++){float w=n.hw[e*C+c]*sc;const float*z=s.x+(size_t)c*8*N;for(int i=0;i<8*N;i++)t[i]+=w*z[i];}
  for(int g=0;g<8;g++)for(int i=0;i<N;i++)Z[((size_t)g*N+i)*n.E+e]=t[g*N+i];}}
// ---- Pfaffian
struct Fr{vector<int> own,up,ch;vector<int> ent;};
struct Plan{int M,m;vector<Fr> f;void load(const char*fn){FILE*g=fopen(fn,"rb");if(!g)exit(4);vector<int> v;int x;while(fread(&x,4,1,g)==1)v.push_back(x);fclose(g);size_t p=3;M=v[0];m=v[1];f.resize(v[2]);
 for(auto&r:f){int a=v[p],b=v[p+1],c=v[p+2],e=v[p+3];p+=4;r.own.assign(&v[p],&v[p]+a);p+=a;r.up.assign(&v[p],&v[p]+b);p+=b;r.ch.assign(&v[p],&v[p]+c);p+=c;r.ent.assign(&v[p],&v[p]+3*e);p+=3*e;}}};
template<class T> struct PS{vector<vector<T>> S;vector<vector<int>> rem;vector<int> nd,pos,seq;vector<T> M,a,b;};
static int parity(vector<int>&seq){vector<int> s(seq),o;std::sort(s.begin(),s.end());int n=seq.size(),cy=0;vector<char> v(n,0);vector<int> r(n);for(int i=0;i<n;i++)r[i]=std::lower_bound(s.begin(),s.end(),seq[i])-s.begin();
 for(int i=0;i<n;i++)if(!v[i]){cy++;for(int c=i;!v[c];c=r[c])v[c]=1;}return (n-cy)&1;}
template<class T> static int pf(const Plan&P,const float*Z,const uint8_t*s,double&la,PS<T>&w,bool dense=false){
 int F=P.f.size();w.S.resize(F);w.rem.resize(F);w.nd.assign(F,0);w.pos.assign(P.M,-1);w.seq.clear();la=0;int sg=1;int po=2*((P.m-2)/4);
 auto alive=[&](int x){int l=x%P.m;if(l==po)return (int)s[x/P.m];if(l==po+1)return (int)s[N+x/P.m];return 1;};
 vector<int> id;
 for(int t=0;t<(dense?1:F);t++){id.clear();
  if(dense){for(int x=0;x<P.M;x++)if(alive(x))id.push_back(x);}else{const Fr&f=P.f[t];for(int x:f.own)if(alive(x))id.push_back(x);for(int c:f.ch)for(int i=0;i<w.nd[c];i++)id.push_back(w.rem[c][i]);}
  int nc=id.size();if(!dense)for(int x:P.f[t].up)id.push_back(x);int n=id.size();int ld=(n+15)/16*16;w.M.assign((size_t)n*ld,0);T*M=w.M.data();for(int i=0;i<n;i++)w.pos[id[i]]=i;
  auto addent=[&](const Fr&f){for(size_t e=0;e<f.ent.size();e+=3){int p=f.ent[e],q=f.ent[e+1];if(!alive(p)||!alive(q))continue;T v=f.ent[e+2]<0?T(1):T(Z[f.ent[e+2]]);int i=w.pos[p],j=w.pos[q];M[(size_t)i*ld+j]+=v;M[(size_t)j*ld+i]-=v;}};
  if(dense)for(auto&f:P.f)addent(f);else{addent(P.f[t]);for(int c:P.f[t].ch){auto&R=w.rem[c];int k=R.size();for(int i=0;i<k;i++){T*d=M+(size_t)w.pos[R[i]]*ld;const T*q=&w.S[c][(size_t)i*k];for(int j=0;j<k;j++)d[w.pos[R[j]]]+=q[j];}}}
  auto sw=[&](int i,int j){if(i==j)return;std::swap(id[i],id[j]);std::swap_ranges(M+(size_t)i*ld,M+(size_t)i*ld+n,M+(size_t)j*ld);for(int r=0;r<n;r++)std::swap(M[(size_t)r*ld+i],M[(size_t)r*ld+j]);};
  int b=0;w.a.resize(ld);w.b.resize(ld);
  while(nc-b>=2){int k=-1,r=-1;for(int c=b;c<nc&&k<0;c++){const T*q=M+(size_t)c*ld;T m1=0,m2=0;int a=-1;for(int j=b;j<nc;j++)if(std::abs(q[j])>m1){m1=std::abs(q[j]);a=j;}for(int j=nc;j<n;j++)m2=std::max(m2,std::abs(q[j]));if(a>=0&&m1>=T(0.05)*std::max(m1,m2)){k=c;r=a;}}
   if(k<0)break;sw(b,k);if(r==b)r=k;sw(b+1,r);T a=M[(size_t)b*ld+b+1];la+=std::log(std::abs((double)a));if(a<0)sg=-sg;w.seq.push_back(id[b]);w.seq.push_back(id[b+1]);
   const T*__restrict p=M+(size_t)b*ld,*__restrict q=M+(size_t)(b+1)*ld;T ia=1/a;int j0=(b+2)/8*8;
   for(int i=b+2;i<n;i++){T u=p[i]*ia,v=q[i]*ia;if(u==0&&v==0)continue;T*__restrict d=M+(size_t)i*ld;
    #pragma GCC ivdep
    for(int j=j0;j<ld;j++)d[j]-=u*q[j]-v*p[j];}
   b+=2;}
  if(dense)break;int k=n-b;w.nd[t]=nc-b;w.rem[t].assign(id.begin()+b,id.end());w.S[t].resize((size_t)k*k);for(int i=0;i<k;i++)memcpy(&w.S[t][(size_t)i*k],M+(size_t)(b+i)*ld+b,k*sizeof(T));
  if(t==F-1&&k)return 0;}
 if(parity(w.seq))sg=-sg;return sg;}
static int reorder(const uint8_t*s){int d=0,e=0;for(int i=0;i<N;i++){e+=s[i]*d;d+=s[N+i];}return e&1?-1:1;}
static int permsign(const uint8_t*s,const int*pm){int inv=0;for(int sp=0;sp<2;sp++){int c[N],n=0;for(int i=0;i<N;i++)if(s[sp*N+i])c[n++]=pm[i];for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)inv+=c[i]>c[j];}return inv&1?-1:1;}
template<class T> struct Eval{const Net&n;const Plan&P;Scr s;PS<T> ps;vector<float> Z;alignas(64) uint8_t im[8][512];double tc=0,tp=0;double l8[8];int s8[8];
 Eval(const Net&a,const Plan&b):n(a),P(b),Z((size_t)8*N*a.E){s.init(n.C);}
 // projected amplitude (sum over 8 images), signed log in spin-block order
 int amp(const uint8_t*x,double&lg){int pg[8];for(int g=0;g<8;g++){int pm[N];for(int i=0;i<16;i++)for(int j=0;j<16;j++)pm[i*16+j]=((g&1)?15-i:i)*16+((g&2)?15-j:j);
   for(int sp=0;sp<2;sp++)for(int i=0;i<N;i++)im[g][((g&4)?1-sp:sp)*N+pm[i]]=x[sp*N+i];pg[g]=permsign(x,pm);}
  double t0=now();cnn(n,im,Z.data(),s);double t1=now();double mx=-1e300;for(int g=0;g<8;g++){s8[g]=pf<T>(P,&Z[(size_t)g*N*n.E],im[g],l8[g],ps)*reorder(im[g])*pg[g];mx=std::max(mx,l8[g]);}
  tc+=t1-t0;tp+=now()-t1;double q=0;for(int g=0;g<8;g++)q+=s8[g]*exp(l8[g]-mx);lg=mx+log(fabs(q));return q>0?1:-1;}};
struct Hop{int sp,i,j,sg;};
static vector<Hop> hops(const uint8_t*x){vector<Hop> h;for(int sp=0;sp<2;sp++)for(int i=0;i<N;i++)if(x[sp*N+i]){int a=i/16,b=i%16;int nb[4]={((a+1)&15)*16+b,((a+15)&15)*16+b,a*16+((b+1)&15),a*16+((b+15)&15)};
  for(int j:nb)if(!x[sp*N+j]){int c=0;for(int k=std::min(i,j)+1;k<std::max(i,j);k++)c+=x[sp*N+k];h.push_back({sp,i,j,c&1?-1:1});}}return h;}
