// Psi_v(m,n): least upper bound on E over the HC tests (p,s,t); then max over the 4-cycle.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
int main(int c,char**a){double v=atof(a[1]);int N=atoi(a[2]);int rev=c>3?atoi(a[3]):0;int sonly=0,fwd=atoi(a[4]);double um=atof(a[5]);
 vector<double> S;for(double z:{.01,.03,.06,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.94,.97,.99,1.})S.push_back(z);
 int L=S.size();vector<double>T;for(int i=L-1;i>=0;i--)T.push_back(-S[i]);for(double z:S)T.push_back(z);int K=T.size();
 vector<double> P; // p-1 = v*exp(u)
 double us[]={0,.2,.4,.7,1.,1.4,1.9,2.5,3.2,4.2,5.5};
 vector<double> U;for(double u:us){U.push_back(u);if(u>0)U.push_back(-u);} {vector<double>W;for(double u:U)if(fabs(u)<=um)W.push_back(u);U=W;}
 int M=2*N+1;vector<double> Psi(M*M,9);
 for(int i=0;i<M;i++)for(int j=0;j<M;j++){double m=(i-N)/(double)N,n=(j-N)/(double)N;Psi[i*M+j]=1-fabs(m-n);}
 auto run=[&](double p,double q,int sg){ // sg=1 forward st>0, sg=-1 reverse st<0
  vector<double>A(M*K),B(M*K);
  for(int i=0;i<M;i++)for(int k=0;k<K;k++){double m=(i-N)/(double)N,s=T[k];
   auto nm=[&](double r){double x=(1+m)/2*pow(1+s,r)+(1-m)/2*pow(1-s,r);return x>0?pow(x,1/r):0.;};
   A[i*K+k]=nm(p);B[i*K+k]=nm(q);}
  for(int i=0;i<M;i++)for(int j=0;j<M;j++){double m=(i-N)/(double)N,n=(j-N)/(double)N,b=Psi[i*M+j];
   for(int k=0;k<K;k++)for(int l=0;l<K;l++){double s=T[k],t=T[l];if(s*t*sg<=0)continue;
    double x=(A[i*K+k]*B[j*K+l]-1-m*s-n*t)/(s*t);if(x==x&&x<b)b=x;}
   Psi[i*M+j]=b;}};
 for(double u:U){double e=v*exp(u),f=v*v/e;if(fwd)run(1+e,1+f,1);if(rev&&e<.999&&f<.999)run(1-e,1-f,-1);}
 double best=-9;int b[4]={0};
 for(int j=0;j<M;j++)for(int k=0;k<M;k++){double x=-9,y=-9;int xi=0,yi=0;for(int i=0;i<M;i++){double w=Psi[i*M+j]+Psi[i*M+k];if(w>x)x=w,xi=i;w=Psi[i*M+j]+Psi[i*M+M-1-k];if(w>y)y=w,yi=i;}
  if(x+y>best){best=x+y;b[0]=xi;b[1]=yi;b[2]=j;b[3]=k;}}
 printf("v=%.4f rev=%d fwd=%d  maxS/4=%.6f excess=%.6f at m=(%.3f,%.3f) n=(%.3f,%.3f) Psi00=%.5f\n",v,rev,fwd,best/4,best/4-v,(b[0]-N)/(double)N,(b[1]-N)/(double)N,(b[2]-N)/(double)N,(b[3]-N)/(double)N,Psi[N*M+N]);
}
