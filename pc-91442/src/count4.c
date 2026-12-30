// Exact number of points over F_p of the zero fibre S for n=4.
// phi nilpotent for all x  <=>  B nilpotent and c_a^T phi_a^k c_a = 0 for k=0..3 and all a.
// usage: count4 p part nparts   (nodes a = 0,1,2,3)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define N 4
typedef long long ll; static int p; static int inv[64];
static ll key(int B[N][N]){ll k=0;for(int i=0;i<N;i++)for(int j=i;j<N;j++)k=k*p+B[i][j];return k;}
static void unkey(ll k,int B[N][N]){for(int i=N-1;i>=0;i--)for(int j=N-1;j>=i;j--){B[i][j]=B[j][i]=k%p;k/=p;}}
static int nil(int B[N][N]){int C[N][N],D[N][N];
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){int s=0;for(int k=0;k<N;k++)s+=B[i][k]*B[k][j];C[i][j]=s%p;}
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){int s=0;for(int k=0;k<N;k++)s+=C[i][k]*C[k][j];D[i][j]=s%p;if(D[i][j])return 0;}
 return 1;}
static int V[4000][N],w[4000],nv; static int nzv[4000][N],nz;
static int cond(int B[N][N],int*c[N],int a){ // c_a^T phi_a^k c_a, k=1..3
 int *v=c[a],u[N],t[N];memcpy(u,v,sizeof u);
 for(int k=1;k<N;k++){
  for(int i=0;i<N;i++){int s=0;for(int j=0;j<N;j++)s+=B[i][j]*u[j];t[i]=s;}
  for(int b=0;b<N;b++)if(b!=a&&c[b]){int d=0;for(int j=0;j<N;j++)d+=c[b][j]*u[j];d=(d%p)*inv[((a-b)%p+p)%p]%p;for(int i=0;i<N;i++)t[i]+=d*c[b][i];}
  int s=0;for(int i=0;i<N;i++){u[i]=t[i]%p;s+=u[i]*v[i];}
  if(s%p)return 0;}
 return 1;}
int main(int ac,char**av){p=atoi(av[1]);int part=atoi(av[2]),np=atoi(av[3]);
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)inv[i]=j;
 // isotropic vectors up to sign
 ll tot=1;for(int i=0;i<N;i++)tot*=p;
 for(ll m=0;m<tot;m++){int v[N];ll q=m;int s=0;for(int i=0;i<N;i++){v[i]=q%p;q/=p;s+=v[i]*v[i];}if(s%p)continue;
  if(m){memcpy(nzv[nz++],v,sizeof v);}
  int f=0;for(int i=0;i<N&&!f;i++)f=v[i]; if(m&&f>p/2)continue; memcpy(V[nv],v,sizeof v);w[nv++]=m?2:1;}
 // nilpotent symmetric B and their orbits under reflections
 ll M=1;for(int i=0;i<10;i++)M*=p; char*st=calloc(M,1);ll nn=0;
 for(ll k=0;k<M;k++){int B[N][N];unkey(k,B);if((B[0][0]+B[1][1]+B[2][2]+B[3][3])%p)continue;if(nil(B)){st[k]=1;nn++;}}
 ll*q=malloc(sizeof(ll)*nn);ll total=0;int orb=0;
 for(ll k0=0;k0<M;k0++)if(st[k0]==1){ll h=0,t=0;q[t++]=k0;st[k0]=2;
  while(h<t){int B[N][N];unkey(q[h++],B);
   for(ll m=1;m<tot;m++){int v[N];ll z=m;int s=0;for(int i=0;i<N;i++){v[i]=z%p;z/=p;s+=v[i]*v[i];}s%=p;if(!s)continue;
    int f=0;for(int i=0;i<N&&!f;i++)f=v[i];if(f!=1)continue;
    int c=2*inv[s]%p,R[N][N],T[N][N],D[N][N];
    for(int i=0;i<N;i++)for(int j=0;j<N;j++)R[i][j]=(((i==j)-c*v[i]*v[j])%p+p)%p;
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){int e=0;for(int k=0;k<N;k++)e+=R[i][k]*B[k][j];T[i][j]=e%p;}
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){int e=0;for(int k=0;k<N;k++)e+=T[i][k]*R[k][j];D[i][j]=e%p;}
    ll kk=key(D);if(st[kk]==1){st[kk]=2;q[t++]=kk;}}}
  int B[N][N];unkey(k0,B);ll cnt=0;
  for(int i0=part;i0<nv;i0+=np)for(int i1=0;i1<nv;i1++)for(int i2=0;i2<nv;i2++){
   int*c[N]={V[i0],V[i1],V[i2],0};ll w3=(ll)w[i0]*w[i1]*w[i2];

   for(int i3=0;i3<nv;i3++){c[3]=V[i3];
     if(cond(B,c,3)&&cond(B,c,0)&&cond(B,c,1)&&cond(B,c,2))cnt+=w3*w[i3];}}
  orb++;total+=cnt*t;
  printf("p=%d part=%d orbit=%d size=%lld count=%lld\n",p,part,orb,t,cnt);fflush(stdout);}
 printf("TOTAL p=%d part=%d/%d nilpotent=%lld orbits=%d isotropic=%d sum=%lld\n",p,part,np,nn,orb,nz+1,total);}
