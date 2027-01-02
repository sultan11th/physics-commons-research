// FK clusters and bridge-free components on the L x L square torus at the self-dual point.
// Q=1: independent bonds. Q>1: Chayes-Machta dynamics (active colour with probability 1/Q).
// usage: mc Q L seed seconds therm outfile
// Output per block: for each r: P3 and pair probabilities for cluster and bridge-free labels.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
static uint64_t s4[4];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t rnd(void){uint64_t r=rotl(s4[1]*5,7)*9,t=s4[1]<<17;s4[2]^=s4[0];s4[3]^=s4[1];s4[1]^=s4[2];s4[0]^=s4[3];s4[2]^=t;s4[3]=rotl(s4[3],45);return r;}
static uint64_t sm(uint64_t*x){uint64_t z=(*x+=0x9e3779b97f4a7c15ULL);z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;return z^(z>>31);}
int L,N,M; uint8_t*b; int*disc,*low,*cl,*bl,*st,*vs; uint8_t*it; int8_t*pe;
static inline int nb(int v,int d){ // d 0:+x 1:+y 2:-x 3:-y
  switch(d){case 0:return (v&M)==M?v-M:v+1;case 1:return (v+L)&(N-1);case 2:return (v&M)==0?v+M:v-1;default:return (v-L+N)&(N-1);}}
static inline int open_(int v,int d){ if(d<2) return (b[v]>>d)&1; return (b[nb(v,d)]>>(d-2))&1;}
static void label(void){
  memset(disc,0,sizeof(int)*N); int t=0;
  for(int r=0;r<N;r++) if(!disc[r]){
    int sp=0,vp=0; st[sp++]=r; vs[vp++]=r; disc[r]=low[r]=++t; it[r]=0; pe[r]=-1; cl[r]=r;
    while(sp){int v=st[sp-1];
      if(it[v]<4){int d=it[v]++; if(d==pe[v]||!open_(v,d)) continue; int w=nb(v,d);
        if(!disc[w]){disc[w]=low[w]=++t;it[w]=0;pe[w]=(d+2)&3;cl[w]=r;st[sp++]=w;vs[vp++]=w;}
        else if(disc[w]<low[v]) low[v]=disc[w];
      } else { sp--; if(sp){int p=st[sp-1]; if(low[v]<low[p]) low[p]=low[v];}
        if(low[v]==disc[v]){int w;do{w=vs[--vp];bl[w]=v;}while(w!=v);} }
    }}
}
int main(int c,char**a){
  double Q=atof(a[1]); L=atoi(a[2]); uint64_t sd=strtoull(a[3],0,10); double secs=atof(a[4]); int th=atoi(a[5]);
  N=L*L;M=L-1; for(int i=0;i<4;i++) s4[i]=sm(&sd);
  b=calloc(N,1);disc=malloc(4*N);low=malloc(4*N);cl=malloc(4*N);bl=malloc(4*N);st=malloc(4*N);vs=malloc(4*N);it=malloc(N);pe=malloc(N);
  int rs[]={2,3,4,6,8,12,16,24,32,48,64,96,128,192,256},nr=0; while(nr<15&&rs[nr]<=L/4)nr++;
  double p=sqrt(Q)/(1+sqrt(Q)); uint64_t pt=(uint64_t)(p*18446744073709551615.0),qt=Q>1?(uint64_t)(18446744073709551615.0/Q):~0ULL;
  uint8_t*act=malloc(N);
  for(int i=0;i<N;i++) b[i]=(rnd()<pt)|((rnd()<pt)<<1);
  FILE*f=fopen(a[6],"w"); time_t t0=time(0); long it_=0; int nblk=0; int B=(N>=(1<<24))?4:((N>=(1<<22))?10:20);
  static double acc[15][8]; 
  while(1){
    label(); 
    if(it_>=th){
      for(int k=0;k<nr;k++){int r=rs[k]; long n[8]={0};
        for(int y=0;y<L;y++){int y1=((y+r)&M)*L,y2=((y-r)&M)*L,y0=y*L;
          for(int x=0;x<L;x++){int x1=(x+r)&M,x2=(x-r)&M;
            for(int z=0;z<2;z++){int*q=z?bl:cl; int s=q[y0+x]; int e=s==q[y0+x1],w=s==q[y0+x2],u=s==q[y1+x],d=s==q[y2+x];
              n[4*z]+=(e+w)*(u+d); n[4*z+1]+=e; n[4*z+2]+=u; n[4*z+3]+=(s==q[y1+x1])+(s==q[y1+x2]);}
          }}
        for(int z=0;z<2;z++){acc[k][4*z]+=n[4*z]/4.0/N;acc[k][4*z+1]+=n[4*z+1]/1.0/N;acc[k][4*z+2]+=n[4*z+2]/1.0/N;acc[k][4*z+3]+=n[4*z+3]/2.0/N;}
      }
      if((it_-th+1)%B==0){nblk++; for(int k=0;k<nr;k++){fprintf(f,"%d",rs[k]);for(int j=0;j<8;j++){fprintf(f," %.10g",acc[k][j]/B);acc[k][j]=0;}fprintf(f,"\n");} fflush(f);
        if(difftime(time(0),t0)>secs)break;}
    }
    it_++;
    // cl[v] is the root of v, and roots have cl[r]==r
    if(Q>1){ for(int i=0;i<N;i++) if(cl[i]==i) act[i]=rnd()<qt;
      for(int i=0;i<N;i++){int e=b[i]; int A=act[cl[i]];
        if(A){ if(act[cl[nb(i,0)]]) e=(e&2)|(rnd()<pt); if(act[cl[nb(i,1)]]) e=(e&1)|((rnd()<pt)<<1);} b[i]=e;}
    } else for(int i=0;i<N;i++){ b[i]=(rnd()<pt)|((rnd()<pt)<<1);} 
  }
  fclose(f); fprintf(stderr,"Q %g L %d blocks %d its %ld\n",Q,L,nblk,it_); }
