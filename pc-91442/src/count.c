/* counts (B,c_1..c_n) over F_p with B sym, phi(x)=B+sum c_a c_a^T/(x-a) nilpotent for all x (n=2,3) */
#include <stdio.h>
#include <stdlib.h>
int p,n,inv[64];
static int det(int *M,int m){int a[6][6],d=1;for(int i=0;i<m;i++)for(int j=0;j<m;j++)a[i][j]=((M[i*m+j]%p)+p)%p;
 for(int c=0;c<m;c++){int r=c;while(r<m&&!a[r][c])r++;if(r==m)return 0;if(r!=c){for(int j=0;j<m;j++){int t=a[r][j];a[r][j]=a[c][j];a[c][j]=t;}d=p-d;}
 d=d*a[c][c]%p;int iv=inv[a[c][c]];for(int i=c+1;i<m;i++){int f=a[i][c]*iv%p;if(f)for(int j=c;j<m;j++)a[i][j]=((a[i][j]-f*a[c][j])%p+p)%p;}}return d%p;}
int main(int ac,char**av){n=atoi(av[1]);p=atoi(av[2]);for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
 int nb=n*(n+1)/2;long NB=1;for(int i=0;i<nb;i++)NB*=p;int (*Bs)[9]=malloc(sizeof(int[9])*NB);long nB=0;
 for(long t=0;t<NB;t++){int b[9];long u=t;for(int i=0;i<n;i++)for(int j=i;j<n;j++){b[i*n+j]=b[j*n+i]=u%p;u/=p;}
  int tr=0,t2=0;for(int i=0;i<n;i++){tr+=b[i*n+i];for(int j=0;j<n;j++)t2+=b[i*n+j]*b[i*n+j];}
  if(tr%p||t2%p)continue;for(int i=0;i<n*n;i++)Bs[nB][i]=b[i];nB++;}
 int cs[4096][3],nc=0;int P=1;for(int i=0;i<n;i++)P*=p;for(int t=0;t<P;t++){int u=t,s=0,v[3]={0};for(int i=0;i<n;i++){v[i]=u%p;u/=p;s+=v[i]*v[i];}if(s%p==0){for(int i=0;i<3;i++)cs[nc][i]=v[i];nc++;}}
 long T=1;for(int i=0;i<n;i++)T*=nc;long cnt=0,byr[4]={0};
 for(long t=0;t<T;t++){int *c[3];long u=t;for(int a=0;a<n;a++){c[a]=cs[u%nc];u/=nc;}
  int rhs[3];for(int a=0;a<n;a++){int s=0;for(int b=0;b<n;b++)if(b!=a){int d=0;for(int i=0;i<n;i++)d+=c[a][i]*c[b][i];d%=p;s+=d*d%p*inv[((a-b)%p+p)%p];}rhs[a]=s%p;}
  for(long k=0;k<nB;k++){int*b=Bs[k],ok=1;for(int a=0;a<n&&ok;a++){int s=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)s+=c[a][i]*b[i*n+j]*c[a][j];if((s+rhs[a])%p)ok=0;}
   if(!ok)continue;
   for(int x=0;x<=n&&ok;x++){int m=2*n,M[36]={0};for(int a=0;a<n;a++){M[a*m+a]=x-a;for(int i=0;i<n;i++)M[a*m+n+i]=M[(n+i)*m+a]=-c[a][i];}
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)M[(n+i)*m+n+j]=-b[i*n+j];if(det(M,m))ok=0;}
   if(ok)cnt++;}}
 double q=cnt;printf("n=%d p=%d count=%ld",n,p,cnt);for(int e=1;e<=7;e++){q/=p;if(e>=2)printf("  /p^%d=%.3f",e,q);}puts("");}
