// Fourier-Galerkin NLS on the invariant sublattice m+L Z^2: -i v_x' = E_x v_x + [|v|^2 v]_x, E_x=H|x|^2+e x2^2. Strang splitting, own FFT.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex C;
static int n; static C *tw;
static void fft(C*a,int st,int inv){ // iterative radix2 on stride
  for(int i=1,j=0;i<n;i++){int b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){C t=a[i*st];a[i*st]=a[j*st];a[j*st]=t;}}
  for(int len=2;len<=n;len<<=1){int h=len/2,s=n/len;for(int i=0;i<n;i+=len)for(int k=0;k<h;k++){C w=tw[k*s];if(inv)w=conj(w);C u=a[(i+k)*st],v=a[(i+k+h)*st]*w;a[(i+k)*st]=u+v;a[(i+k+h)*st]=u-v;}}
}
static void fft2(C*a,int inv){for(int i=0;i<n;i++)fft(a+i*n,1,inv);for(int j=0;j<n;j++)fft(a+j,n,inv);}
int main(int c,char**v){ // n H e A delta dt T nout J  then stdin: x1 x2 re im (relative amplitudes delta)
  n=atoi(v[1]);double H=atof(v[2]),e=atof(v[3]),A=atof(v[4]),d=atof(v[5]),dt=atof(v[6]),T=atof(v[7]);int no=atoi(v[8]);
  tw=malloc(n*sizeof(C));for(int k=0;k<n;k++)tw[k]=cexp(-2*M_PI*I*k/n);
  C*u=calloc(n*n,sizeof(C)),*ph=malloc(n*n*sizeof(C)),*w=malloc(n*n*sizeof(C));
  int X[64][2],m=0;double re,im;while(m<64&&scanf("%d %d %lf %lf",&X[m][0],&X[m][1],&re,&im)==4){u[((X[m][0]+n)%n)*n+(X[m][1]+n)%n]=d*(re+I*im);m++;}
  u[0]=A;
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){int a=i<n/2?i:i-n,b=j<n/2?j:j-n;double E=H*(a*a+b*b)+e*b*b;ph[i*n+j]=(abs(a)>n/3||abs(b)>n/3)?0:cexp(I*E*dt/2);}
  long N=lround(T/dt);double nn=n*n;
  for(long k=0;k<=N;k++){
    if(k%(N/no)==0){double tot=0,in=0;for(int i=0;i<n*n;i++)tot+=creal(u[i]*conj(u[i]));printf("%.6g",k*dt);for(int q=0;q<m;q++){double z=cabs(u[((X[q][0]+n)%n)*n+(X[q][1]+n)%n])/d;in+=z*z;printf(" %.4f",z);}double b0=cabs(u[0]);printf(" | %.5f %.3g\n",b0,(tot-b0*b0)/d/d-in);fflush(stdout);}
    for(int i=0;i<n*n;i++)u[i]*=ph[i];
    fft2(u,1);for(int i=0;i<n*n;i++){double a=creal(u[i]*conj(u[i]));u[i]*=cexp(I*a*dt);}
    fft2(u,0);for(int i=0;i<n*n;i++)u[i]*=ph[i]/nn;
  }
}
