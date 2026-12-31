// Independent test data. Direct enumeration of n-step SAWs by the number of vertical steps, first step fixed.
// usage: enum N K  (first step K = 0 horizontal, 1 vertical). Prints n, v, count (count includes the mirror image).
#include <cstdio>
#include <cstdlib>
int N; static bool o[128][128]; static unsigned long long c[64][64];
void go(int x,int y,int n,int v){c[n][v]++; if(n==N)return; o[x][y]=true;
 if(!o[x+1][y])go(x+1,y,n+1,v); if(!o[x-1][y])go(x-1,y,n+1,v);
 if(!o[x][y+1])go(x,y+1,n+1,v+1); if(!o[x][y-1])go(x,y-1,n+1,v+1); o[x][y]=false;}
int main(int,char**a){N=atoi(a[1]);int K=atoi(a[2]);o[64][64]=true; if(K)go(64,65,1,1);else go(65,64,1,0);
 for(int n=1;n<=N;n++)for(int v=0;v<=n;v++)if(c[n][v])printf("%d %d %llu\n",n,v,2*c[n][v]);}
