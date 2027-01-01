#include "full.cpp"
#include <chrono>
static double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
static const D RX[]={3,5,8,12,18,27,40},RZ[]={2,3,4,6,10,16};
// choose parameters for a target error tol*S_k ; returns cost in nodes, or 1e300
struct Choice{Par p;D cost,e;D bd,re;};
static Choice choose(Box&B,D lb,D h,int k,D lS,D ltol,D immax,const vector<array<D,2>>&dev,int verbose=0){Choice best;best.cost=1e300;
  for(D rz:RZ){D re=h*(rz+1/rz)/2,im=h*(rz-1/rz)/2;if(im>immax)continue;try{Ring G(B,lb,h,re);
    for(int i=0;i<7;i++){if(dev[i][0]>=1e9)continue;D o[3];try{G.bound(re,im,re,dev[i][0],dev[i][1],o);}catch(Fail&){continue;}
      D need=o[k]-lS+log(16.*(k==1?6:4)*3)-ltol;D S=log(1/(1-1/RX[i])/(1-1/rz)/(1-1/RX[i]))+.5;need+=S;int nx=max(3,(int)ceil(need/log(RX[i]))),nz=max(3,(int)ceil(need/log(rz)));D c=(D)nx*nx*nz;if(nx>60||nz>70)continue;if(c<best.cost){best.cost=c;best.p={RX[i],RX[i],rz,nx,nx,nz};best.bd=o[k];best.re=re;}}}catch(Fail&f){if(verbose)printf("fail %s\n",f.what());}}
  return best;}
static vector<array<D,2>> devs(Box&B){vector<array<D,2>> v;for(D r:RX){D a,b;try{B.dev(r,r,48,a,b);}catch(Fail&){a=b=1e9;}v.push_back({a,b});}return v;}
