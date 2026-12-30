// Static cone lemma probe. Critical site percolation on triangular lattice, half plane rows 1..n.
// Arm: apex x=(0,row1) joined to row n inside cone of half-opening a=60deg. D = cone half-opening 75deg.
// chi = cluster of x in D. Burn chi and its boundary in D. EVERYTHING else open (worst case). Sprinkle s,
// no sprinkle within distance m0 of x. Ask: open left-right path in the box (must cross the arm)?
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){int n=atoi(v[1]);double s=atof(v[2]);int m0=atoi(v[3]);int want=atoi(v[4]);mt19937_64 g(atoi(v[5]));
 int W=5*n+20,o=3*n+10;auto id=[&](int i,int j){return (j-1)*W+(i+o);};
 int di[6]={1,-1,0,0,1,-1},dj[6]={0,0,1,-1,-1,1};double T60=tan(M_PI/3),T75=tan(5*M_PI/12);
 vector<char> w(W*n),D(W*n),C(W*n),st(W*n);vector<double>X(W*n),Y(W*n);
 for(int j=1;j<=n;j++)for(int i=-o;i<W-o;i++){int k=id(i,j);X[k]=i+(j-1)/2.0;Y[k]=(j-1)*sqrt(3)/2;D[k]=fabs(X[k])<=T75*Y[k]+0.6;C[k]=fabs(X[k])<=T60*Y[k]+0.6;}
 double L=2.0*n; // box |X|<=L
 long tries=0;int got=0,cross=0;vector<int>q;uniform_real_distribution<double>U;
 auto bfs=[&](auto ok){size_t h=0;while(h<q.size()){int k=q[h++];int j=k/W+1,i=k%W-o;for(int d=0;d<6;d++){int a=i+di[d],b=j+dj[d];if(b<1||b>n||a<-o||a>=W-o)continue;int z=id(a,b);if(fabs(X[z])>L||st[z]||!ok(z))continue;st[z]=1;q.push_back(z);}}};
 while(got<want){tries++; // lazy exploration for the arm
  fill(w.begin(),w.end(),2);auto oc=[&](int z){if(w[z]==2)w[z]=g()&1;return w[z]==1;};
  int x=id(0,1);if(!oc(x))continue;
  fill(st.begin(),st.end(),0);q={x};st[x]=1;bfs([&](int z){return C[z]&&oc(z);});
  bool top=false;for(int k:q)if(k/W+1==n)top=true;if(!top)continue;got++;
  fill(st.begin(),st.end(),0);q={x};st[x]=1;bfs([&](int z){return D[z]&&oc(z);});
  vector<char> ch=st,cl=st;for(int k:q){int j=k/W+1,i=k%W-o;for(int d=0;d<6;d++){int a=i+di[d],b=j+dj[d];if(b<1||b>n)continue;int z=id(a,b);if(D[z])cl[z]=1;}}
  for(int k=0;k<W*n;k++)if(cl[k]&&hypot(X[k],Y[k])>m0&&U(g)<s)cl[k]=0;
  fill(st.begin(),st.end(),0);q.clear();for(int k=0;k<W*n;k++)if(X[k]<-L+1&&X[k]>=-L&&!cl[k]){st[k]=1;q.push_back(k);}
  bfs([&](int z){return !cl[z];});for(int k:q)if(X[k]>L-1){cross++;break;}
 }
 printf("n=%d s=%.3f m0=%d P(arm)=%.4f P(crossed|arm)=%.4f +- %.4f\n",n,s,m0,got/(double)tries,cross/(double)got,sqrt(cross*(double)(got-cross)/got)/got);}
