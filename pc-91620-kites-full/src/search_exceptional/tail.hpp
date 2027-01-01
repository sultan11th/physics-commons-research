// beta <= beta0: N = N2 U N1, U = propagator of the middle part from g=gs to a=as, length T=log(as gs/beta)>=T0
template<class T> void cells0(D gs,D as,D hs,int n,vector<CellT<T>>&C,int&mj,int mul){vector<CellT<T>> I;int m0;cells<T>(T(1e-300),.5,.5,hs,n,I,m0,mul); // inner and outer parts at beta=1e-300, rebuilt below at beta=0
  C.clear();int mi=mul*(int)ceil(asinh(1.)/hs-1e-9);for(int i=0;i<mi;i++){auto c=I[i];auto De=vector<T>(n+1,T(0));vector<T> ch;sinv(c.al,ch);for(int k=0;k<=n;k++)c.ga[k]=2*ch[k];C.push_back(c);}
  auto zero=vector<T>(n+1,T(0)),one=zero;one[0]=1;
  auto mid=[&](T lo,int kind){T L=-lo;int m=mul*(int)ceil((D)L/hs-1e-9);T h=L/m;for(int i=0;i<m;i++){T w=kind==1?-i*h:lo+i*h,u=exp(w);CellT<T> c;auto e=es<T>(u*u,kind==1?-2:2,n);e[0]+=1;if(kind==1){sinv(e,c.al);c.ka=es<T>(2*u,-1,n);c.ga=zero;c.ga[0]=2;c.p=0;c.q=(D)u;}else{c.al=one;c.ka=zero;sinv(e,c.ga);for(auto&x:c.ga)x*=2;c.p=(D)(u*exp(h));c.q=0;}c.kc=false;c.eta=.5;c.h=h;c.kind=kind;C.push_back(c);}};
  mid(log(T(gs)),1);mj=C.size();mid(log(T(as)),2);int mo=mul*(int)ceil(PI/2/hs-1e-9);
  for(int i=(int)I.size()-mo;i<(int)I.size();i++){auto c=I[i];int j=i-((int)I.size()-mo);T E=(sizeof(T)>8?T(M_PI_2q):T(PI/2))*(1+T(j)/mo),f=1,sn,cs;sico(E,sn,cs);vector<T> rh(n+1);T cc[4]={cs,-sn,-cs,sn};for(int k=0;k<=n;k++){if(k)f/=k;rh[k]=-cc[k&3]*f;}rh[0]+=1;sinv(rh,c.al);c.ka=zero;c.ga=zero;c.ga[0]=1;C.push_back(c);}
  for(auto&c:C)smul(c.al,c.ka,c.ak);}
// ranges of the eigenvalues of A and B over the real box, by m x m subboxes and Bauer-Fike in the metric frame of each subbox
struct Eig{D tA0=1e9,tA1=-1e9,tB0=1e9,tB1=-1e9,u1=-1e9,sm=0;};
static Eig eig(D xc,D tc,D wx,D wt,int m){Eig e;for(int i=0;i<m;i++)for(int j=0;j<m;j++){Box B;B.init(xc+wx*(2*i+1-m)/m,tc+wt*(2*j+1-m)/m,wx/m*(1+1e-9),wt/m*(1+1e-9));D dr,kw,sm=0;B.dev(1,1,16,dr,kw);for(int q=0;q<4;q++)sm=max(sm,B.s[q]*B.s[q]);dr=sm*dr*(1+1e-9);D a=max(B.d[0],B.d[1]),b=max(B.d[2],B.d[3]),u=max(min(B.d[0],B.d[1]),min(B.d[2],B.d[3]));
  if(!(min(a,b)-dr>u+dr))throw Fail("sep");e.tA0=min(e.tA0,a-dr);e.tA1=max(e.tA1,a+dr);e.tB0=min(e.tB0,b-dr);e.tB1=max(e.tB1,b+dr);e.u1=max(e.u1,u+dr);}return e;}
struct TOut{bool ok=false;int leaves=0,nodes=0;D lo[8],ulo,c[4];D worst=0,S[2],e[2],rnd[2],eps[2],rho0=0,mx=0,kD=0,n1=0;};
static TOut tail(D xc,D tc,D wx,D wt,D rx,int nx,D beta0,D gs,D as,int maxc=3000){TOut o;Box B;B.init(xc,tc,wx,wt);D dR,kW,dRr,kWr;B.dev(rx,rx,48,dR,kW);B.dev(1,1,48,dRr,kWr);
  D T0=log(as*gs/beta0)*(1-1e-12);Ring G(B);cells0<D>(gs,as,HE,NC,G.C,G.mj,2);G.b=0;G.prep();
  auto dls=[&](D dr){vector<D> dl(G.M);for(int i=0;i<G.M;i++){Cell&c=G.C[i];D A=1,AK,AKK,Gm;if(c.kind==0)A=1/c.p,AK=2/c.p,AKK=4/c.p,Gm=2*c.q;else if(c.kind==3)AK=0,AKK=0,Gm=1;else AK=2*c.q,AKK=min(4.,4*c.q*c.q),Gm=2;D De=Gm*dr,L=c.eta+AK*B.nJ+max(A*B.nA,Gm*B.nR+AKK*B.nI);dl[i]=c.h*De*exp(c.h*(L+De))+1e-10;}return dl;};
  D n[3][2],m[3][2];auto dl=dls(dR);for(int k=1;k<=2;k++)G.chain(k,dl,n[k-1]);
  // projectors on the polyellipse: circle of radius 1 around the top eigenvalue of L0 in each block
  int tA=B.d[0]>B.d[1]?0:1,tB=B.d[2]>B.d[3]?2:3,uA=1-tA,uB=5-tB;auto pi=[&](int t,int u){D l=std::sqrt(.25+2*B.d[t]);if(!(B.d[t]>1))throw Fail("eig");D s2=B.s[u]*B.s[u],nl=max(.5,.5)+max(s2,2*fabs(B.d[u])/s2),z=l-1,mm=max(max(1.,1/(2*l-1)),(z+nl)/(z*z-fabs(.25+2*B.d[u])));if(!(z*z>fabs(.25+2*B.d[u]))||!(1/mm>2*dR))throw Fail("proj");return 1/(1/mm-2*dR);};
  D pA=pi(tA,uA),pB=pi(tB,uB);
  // real box: eigenvalue ranges (Bauer-Fike), frame distortion
  D sm=0;for(int i=0;i<4;i++)sm=max(sm,B.s[i]*B.s[i]);Eig E=eig(xc,tc,wx,wt,8);D dl0r=sm*dRr*(1+1e-9),er=(kWr-1)/(kWr+1)*(1+1e-9)+1e-15,tp=min(B.d[tA],B.d[tB]),gp=min(B.d[tA]-B.d[uA],B.d[tB]-B.d[uB]);if(!(gp>2*dl0r&&max(fabs(B.d[uA]),fabs(B.d[uB]))+dl0r<.5&&tp-dl0r>.5))throw Fail("frame");
  // norm of the change between the centre frame and the eigenframe of a real point: diagonal part + off-diagonal part
  D qq=pow(tp/(tp-dl0r),.25),nu=1/std::sqrt(1-er),tau=nu*dl0r/(gp-dl0r)*(1+er)/(1-er),kD=pow(qq*nu+tau*qq*std::sqrt(sm),2)*(1+1e-9);o.kD=kD;
  D lA0=std::sqrt(.25+2*E.tA0),lA1=std::sqrt(.25+2*E.tA1),lB0=std::sqrt(.25+2*E.tB0),lB1=std::sqrt(.25+2*E.tB1);D lm=min(lA0,lB0),dl0=min(lA0-lB1,lA0*0+lA0-lB1),dl1=lA1-lB0;D du=E.u1;if(!(du<.5))throw Fail("rest");D mu=std::sqrt(.25+pow((1+2*max(du,-.5))/2,2))*(1+1e-12);
  o.lo[0]=lA0;o.lo[1]=lA1;o.lo[2]=lB0;o.lo[3]=du;o.lo[4]=dR;o.lo[5]=dRr;o.lo[6]=pA;o.lo[7]=pB;
  D ulo=dl0>0?1/(1+exp(-dl0*T0)):0,uhi=dl1<0?1/(1+exp(-dl1*T0)):1;o.rho0=uhi;o.ulo=ulo;
  auto dq=dls(dRr);for(int k=1;k<=3;k++)G.chain(k,dq,m[k-1]);
  // difference between beta in (0,beta0] and beta=0 in one cell
  D aM=beta0/gs,gM=beta0/as,b2=beta0*beta0,nRr=B.nR+dRr,ex=max(6*b2*nRr,max((2*b2+2*aM*aM)*nRr,max(2*gM*B.nJ+gM*gM*(B.nA+4*B.nI)+2*b2*nRr,b2*B.nA+2*beta0*B.nJ+4*b2*B.nI+b2*nRr)));D Lm=2.*B.nJ+max(B.nA,3*nRr+4*B.nI)+.5,ec=.125*ex*exp(.125*(Lm+2*ex+1))+0.;
  auto dx=dq;for(auto&d:dx)d+=ec;D x[2][2];for(int k=1;k<=2;k++)G.chain(k,dx,x[k-1]);
  D dm=kD*(2*gs*B.nJ+gs*gs*(B.nA+4*B.nI)+(as*as*(1+b2)+2*beta0)*nRr);
  for(int k=0;k<2;k++){D K=pow(kD,k+1),n1=K*m[k][0],n2=K*m[k][1],d1=K*(x[k][0]-m[k][0]+1e-15*x[k][0]),d2=K*(x[k][1]-m[k][1]+1e-15*x[k][1]),ed=exp((k+1)*dm),De=d2*ed*(n1+d1)+n2*ed*d1+n1*n2*(expm1((k+1)*dm)+exp(-(lm-mu)*T0));o.eps[k]=(k?6:4)*(2*n1*n2*De+De*De)*(1+1e-9);}
  // nodes
  D rel[3];G.nodeerr0(dq,m,dRr,o.mx,rel,gs,as);
  Poly P;P.n[0]=P.n[1]=nx;P.n[2]=3;for(int k=0;k<3;k++)P.q[k].assign(3*nx*nx,0.);
  {vector<CellT<Q>> C;int mj;cells0<Q>(gs,as,HE,NE,C,mj,1);auto cv=[](const vector<Q>&v){vector<dd> r;for(Q x:v)r.push_back(todd(x));return r;};vector<CellQ> K;for(auto&c:C)K.push_back({cv(c.al),cv(c.ka),cv(c.ga),cv(c.ak),todd(c.eta),todd(c.h),c.kc});
   vector<dd> R;vector<Q> g;dd J[8];framedata(B,nx,nx,R,g,J);Q rn[3];for(int l=0;l<3;l++)rn[l]=((Q)ulo+uhi)/2+((Q)uhi-ulo)/2*cosq(M_PIq*(2*l+1)/6);
   for(int a=0;a<nx*nx;a++){SW X[2];for(int p=0;p<2;p++){for(int i=0;i<4;i++){X[p].y[i]=X[p].p[i]={bc(0),bc(0)};X[p].y[i].h[i]=1;X[p].p[i].h[i+4]=1;}for(int i=p?mj:0;i<(p?(int)K.size():mj);i++)stepdd(K[i],&R[8*a],J,X[p],NE);}
     Q N[2][8][8],F[2][8][8]={};for(int p=0;p<2;p++)for(int i=0;i<8;i++)for(int j=0;j<8;j++){W&w=i<4?X[p].y[i]:X[p].p[i-4];N[p][i][j]=(Q)w.h[j]+w.l[j];}
     for(int q=0;q<2;q++){Q r[2][2];for(int i=0;i<4;i++)r[i>>1][i&1]=(Q)R[8*a+4*q+i].h+R[8*a+4*q+i].l;Q tr=r[0][0]+r[1][1],de=r[0][0]*r[1][1]-r[0][1]*r[1][0],sq=sqrtq(tr*tr/4-de),r1=tr/2+sq,l=sqrtq((Q).25+2*r1),Pi[8][8]={};for(int i=0;i<2;i++)for(int j=0;j<2;j++){Q p=(r[i][j]-(i==j?tr/2-sq:(Q)0))/(2*sq)/(2*l);int u=2*q+i,v=2*q+j;Pi[u][v]=(l+(Q).5)*p;Pi[u][4+v]=p;Pi[4+u][v]=2*r1*p;Pi[4+u][4+v]=(l-(Q).5)*p;}
       Q T[8][8]={};for(int i=0;i<8;i++)for(int k=0;k<8;k++)if(Pi[i][k]!=0)for(int j=0;j<8;j++)T[i][j]+=Pi[i][k]*N[0][k][j];for(int i=0;i<8;i++)for(int k=0;k<8;k++)for(int j=0;j<8;j++)F[q][i][j]+=N[1][i][k]*T[k][j];}
     auto ev=[&](Q rho,Q mu,D*e){SW Y;for(int i=0;i<8;i++){W&w=i<4?Y.y[i]:Y.p[i-4];for(int j=0;j<8;j++){dd v=todd(mu*F[1][i][j]+rho*F[0][i][j]);w.h[j]=v.h;w.l[j]=v.l;}}e12(Y,&g[3*a],B.O,e[0],e[1],e[2]);};
     D e[3],f[3];ev(1,1,f);if(a==0){D z[3];ev(1,0,z);o.c[0]=z[0];ev(0,1,z);o.c[2]=z[0];o.c[1]=f[0]-o.c[0]-o.c[2];o.c[3]=f[1];}for(int l=0;l<3;l++){ev(rn[l],1-rn[l],e);P.q[0][3*a+l]=e[0];P.q[1][3*a+l]=f[1];}}
   for(int k=0;k<2;k++)for(int ax=0;ax<3;ax++)mulax(P.q[k],P.n,ax,chebT(P.n[ax]));}
  D leb=std::sqrt(24.*nx*nx),S=1/(1-1/rx),t=pow(rx,-nx)*S,lim[3];
  D bd[2]={4*kW*pow(n[0][0]*n[0][1]*max(pA,pB),2),6*kW*kW*pow(n[1][0]*n[1][1]*pA*pB,2)},br[2]={4*kWr*pow(m[0][0]*m[0][1]*kD,2),6*kWr*kWr*pow(m[1][0]*m[1][1]*kD*kD,2)};o.n1=bd[1];
  for(int k=0;k<2;k++){o.S[k]=0;for(D v:P.q[k])o.S[k]+=fabs(v);o.e[k]=16*bd[k]*2*S*t*(1+1e-9);o.rnd[k]=leb*(br[k]*rel[k]*(2+rel[k])+1e-28*pow(br[0]*4,k+1));lim[k]=((k?6*exp(-2*(lA0+lB0)*T0):4*exp(-2*lm*T0))+o.e[k]+o.rnd[k]+o.eps[k]+1e-12*o.S[k])*(1+1e-9);}
  o.nodes=nx*nx;o.ok=leaves(P,lim,o.leaves,o.worst,2,maxc);return o;}
