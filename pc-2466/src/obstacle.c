// Equal-mass static two-body problem (quartic+cubic) in gradient space, units E0=1, separation a=1.
// H harmonic where H<psi-u0, H<=psi-u0, H=psi on |p|=1. psi=|mu| q/2. Projected SOR. prints c2/(5/16).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){double ga=atof(v[1]);int N=atoi(v[2]),M=N/2,it,i,j;double om=2/(1+3.0/N);
 double*H=malloc(sizeof(double)*(N+1)*M),*O=malloc(sizeof(double)*(N+1)*M);
 #define I(i,j) ((i)*M+(j))
 double dq=1.0/N,dm=1.0/M;
 for(i=0;i<=N;i++)for(j=0;j<M;j++){double q=i*dq,m=(j+.5)*dm,psi=.5*q*m;double u0=i?-(2/q+q*q-3)/(6*ga):-1e30;O[I(i,j)]=psi-u0;H[I(i,j)]=i==N?psi:.25*q*m+.125;}
 double ch=1;for(it=0;it<200000&&ch>1e-11;it++){ch=0;
  for(int col=0;col<2;col++)for(i=1;i<N;i++){double q=i*dq,ap=(q+dq/2)*(q+dq/2)/dq/dq,am=(q-dq/2)*(q-dq/2)/dq/dq;
   for(j=(i+col)&1;j<M;j+=2){double m0=j*dm,m1=(j+1)*dm,bp=j<M-1?(1-m1*m1)/dm/dm:0,bm=j>0?(1-m0*m0)/dm/dm:0;
    double s=ap*H[I(i+1,j)]+am*H[I(i-1,j)]+(j<M-1?bp*H[I(i,j+1)]:0)+(j>0?bm*H[I(i,j-1)]:0);
    double h=s/(ap+am+bp+bm),n=H[I(i,j)]+om*(h-H[I(i,j)]);if(n>O[I(i,j)])n=O[I(i,j)];double d=fabs(n-H[I(i,j)]);if(d>ch)ch=d;H[I(i,j)]=n;}}
  double s=0;for(j=0;j<M;j++)s+=H[I(1,j)];for(j=0;j<M;j++)H[I(0,j)]=s/M;}
 double tmin=1;for(i=1;i<N;i++)for(j=0;j<M;j++)if(H[I(i,j)]>=O[I(i,j)]-1e-13&&i*dq<tmin)tmin=i*dq;
 i=(int)(.4*N);double c2=0,q=i*dq;for(j=0;j<M;j++){double m=(j+.5)*dm;c2+=5*.5*(3*m*m-1)*H[I(i,j)]*dm;}
 printf("ga %g a/r34 %g N %d it %d contact_min_q %.4f c2ratio %.6f\n",ga,3*ga,N,it,tmin,c2/q/q/(5./16));}
