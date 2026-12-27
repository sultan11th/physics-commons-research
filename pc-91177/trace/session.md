# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91177. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T12:52:59 to 2026-12-27T14:04:11.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T12:52:59

[Instruction text removed. It starts the work on PC-91177 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T12:53:02

````
command:
cd /WORK/PC-9010605; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; head -c 6000 notes_plan.md; python3 -I /TOOLS/list_issues.py PC-9010605 | head -30
````

### TOOL RESULT  2026-12-27T12:53:03

````
Sun Dec 27 12:53:02 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 12:52 .
drwxrwxr-x 870 user user 36864 Dec 27 12:53 ..
-rw-rw-r--   1 user user  5494 Dec 27 12:42 notes_statement.md
-rw-rw-r--   1 user user  8483 Dec 27 12:47 code_search.md
drwxrwxr-x   7 user user  4096 Dec 27 12:51 dl
drwxrwxr-x   2 user user  4096 Dec 27 12:34 input
drwxrwxr-x   2 user user  4096 Dec 27 12:42 out
-rw-rw-r--   1 user user  4812 Dec 27 12:42 notes_plan.md
-rw-rw-r--   1 user user  5424 Dec 27 12:52 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 12:41 probe
drwxrwxr-x   2 user user  4096 Dec 27 12:52 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 12:34 .
drwxrwxr-x 7 user user 4096 Dec 27 12:52 ..
-rw-rw-r-- 1 user user    2 Dec 27 12:34 accepted_results.json
-rw-rw-r-- 1 user user 6499 Dec 27 12:34 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 12:34 proposal_comments.md
-rw-rw-r-- 1 user user 6757 Dec 27 12:34 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 12:34 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 12:34 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 12:42 .
drwxrwxr-x 7 user user 4096 Dec 27 12:52 ..
-rw-rw-r-- 1 user user 1321 Dec 27 12:52 log.md
-rw-rw-r-- 1 user user 2121 Dec 27 12:52 sources.md
   68   767  5494 notes_statement.md
   58   222  8483 code_search.md
   65   772  4812 notes_plan.md
   43   811  5424 notes_literature.md
    0     1     2 input/accepted_results.json
    8   662  6499 input/problem.json
   14   140   856 input/proposal_comments.md
   76   770  6757 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  477  6282 51330 total
[setup line removed]

## Main target
Theorem. For every stable (R''(r)<=0, marginal included) spherical timelike Kerr geodesic with 0<=a<=1, r>1+sqrt(1-a^2),
0<E<1, and every off-axis event on it, the isotropic rest-frame photon escape probability satisfies P >= P_*, with
P_* = 5/12 + (1/2pi) sum_{+-} arctan(b_pm/sqrt3)/b_pm, b_pm = sqrt(9 +- 4 sqrt3), P_* = 0.5396467581267852...
The numerics say the inequality is true and strict, with P-P_* at least about 0.068 sqrt(r-1) up to r-1 near 0.1 and more beyond.
So the answer to the question is expected to be YES.

## What counts as settled
A proof that covers ALL sources: an explicit near-horizon interval 0<x<=x0 (x=r-1), a rigorous interval cover of x0<=x<=23,
and the far region r>=24 (P>=4/5, already proved in the proposal). No gap in parameters. The cover must be
rerunnable by a short independent program.

## Routes
Route A (best): analytic near horizon plus interval box cover.
1. Carter-frame reduction, two monotone cuts L_o, L_i, one-dimensional integral. Known (proposal sections 3-6). Re-derive it.
2. Closed-form upper bounds on the cuts. Routine. Outer: f=sqrt(Delta) is concave, so any tangent line bounds it, and
   the sup of (linear)/(quadratic) is algebraic. Inner: L_i is an infimum, so any test radius gives an upper bound.
   No root finding needs certification.
3. Limit x->0: P_0(c,w) >= P_* by formula (9), monotone in c and w^2. Known (proposal sections 9-10).
4. Explicit x0. OPEN but tested, the hardest step. With sigma=sqrt(x), delta=2r^2/W^2-1, zeta=cos^2(theta): show dP_lb/dsigma>0
   for delta<=0.1 and small zeta, and show that the horizon gap exceeds the change elsewhere. Numbers under Probe.
5.
[... 3105 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:53:03

````
command:
cd /WORK/PC-9010605; head -c 9000 notes_statement.md; echo; echo =======; head -c 7000 notes_literature.md; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-27T12:53:03

````
# Brief: PC-9010605, escape floor for stable spherical Kerr orbiters

## Exact statement
G=c=M=1, 0<=a<=1, Boyer-Lindquist. Source: future-directed timelike geodesic at constant r>1+sqrt(1-a^2), 0<E<1, constants J, Q,
K=Q+(J-aE)^2, R(y)=[(y^2+a^2)E-aJ]^2-(y^2-2y+a^2)(y^2+K), R(r)=R'(r)=0, R''(r)<=0 (marginal included). Both senses of rotation. Any
event off the axis, including polar turning points: p_theta^2=K-a^2cos^2(th)-(J/sin(th)-aE sin(th))^2>=0.
P = fraction of uniform rest-sky solid angle whose photons reach future null infinity in the same exterior. Inward photons that turn
and escape count. No obscuration, redshift weight or orbit average.
Question: is P>=P_* always? P_*=5/12+(1/2pi)sum_{+-} arctan(b/sqrt3)/b, b=sqrt(9+-4sqrt3), P_*=0.5396467581267852...
Success: a proof for all these sources, or one certified strict violation. Expected answer: yes.

## Bar
- Proposal 10605, dl/repo/proof.md: sharp limit and unspecified neighbourhood (sections 8-14), P>=1/4 everywhere and P>=4/5 for r>=24
  (section 7), an example with P<0.54 at x=1e-20 (section 15). Middle region unresolved.
- Equatorial limit: 1910.12682 Eq. (51) "0.5464...", 2010.07330 Eq. (80) 5/12+arctan(sqrt(5/3))/(sqrt5 pi). Both opened.

## Formulas (proposal sections 3-9, re-derive before use)
x=r-1, kappa=sqrt(1-a^2), S=sqrt(x^2-kappa^2), b=a sin(th), zeta=cos^2(th), Sig=r^2+a^2 zeta, W=sqrt(r^2+K), q=W^2/r^2.
2rE/W = x/S + rS/W^2.   Sig E/W = S + b v.   aJ=(r^2+a^2)E-SW.
v=(J/sin(th)-bE)/W, h=p_theta/W, v^2+h^2=1-Sig/W^2 (<=1/2 for stable sources).
R''/2 = kappa^2W^2/S^2 + xW^2/r - 2rx + r^2S^2/W^2.
With m=kappa^2/S^2 (so S=x/sqrt(1+m)), stable means m + S^2/(r^2q^2) <= (x/r)(2/q-1). Hence W^2<=2r^2.
Photon direction in the Carter frame (n_r,p,u), rho=sqrt(u^2+p^2)=sqrt(1-n_r^2), measure (1-v^2-h^2)/(1-vu-hp)^2 dOmega/4pi.
L=2r(S+bu)/Sig, f(y)=sqrt((y-1)^2-kappa^2), B(y)=2r(rho f(y)-S)/(y^2-r^2).
Outward rays escape iff L>L_o=sup_{y>r}B. Inward rays escape iff L>L_i=inf_{r_+<y<r}B.
Azimuth at fixed rho: u=rho cos(phi), escape iff b rho cos(phi) > L_cut Sig/(2r)-S. The phi integral is closed form (function az in scan.cpp).

## Closed-form cut bounds (tested in probe/simple.cpp)
- f concave, so f(r+d)<=S+d x/S. Also f(r+d)<=x+d. With f<=f0+g d and al=S-rho f0>0, G=rho g:
  L_o <= 2r(G d-al)/(d(d+2r)) at d=(al+sqrt(al^2+2 r al G))/G. Take the smaller of the two lines. For a tighter bound use the
  tangent at any other point (a line is then a bound with a different f0).
- L_i <= B(y) for ANY y in (r_+,r). Test y=r_+: H=2rS/((x-kappa)(2r-(x-kappa))). Good for x<=0.4. For larger x choose y near the
  solution of C(y)=S/rho (proposal section 6), found by plain floating point.

## Limit
c=(1+zeta)/(2sqrt(1-zeta)), w=h/sqrt(1-c^2). P_0(c,w)=1/2+(1/2pi) int_0^1 arcsin(c sqrt((1-y)/(1+y))) dM_w,
M_w=(1-w^2)y/(1-w^2y^2). Increasing in c, decreasing in w^2. Minimum P_*=P_0(1/2,1/sqrt3), at zeta=0, W^2=2r^2.
First correction there: +A sqrt(x), A about 0.07698.

## Proposed proof
1. r>=24: quote and re-prove P>=4/5.
2. x0<=x<=23: interval box cover in (log x, s, q, zeta), kappa^2/S^2=s(x/r)(2/q-1), s in [0,1]. This slightly enlarges the
   stable set. Discard a box only if infeasible in interval arithmetic. Use h^2 as the variable (P is even in h). Charge unresolved
   rho cells as captured. P_lower needs outward rounding (no python-flint here: write double intervals in C++ with nextafter
   or fesetround, or use mpmath.iv for a slow check).
3. 0<x<=x0, sigma=sqrt(x), delta=2/q-1: corner delta<=0.1, small zeta: dP_lb/dsigma>0, and P_lb(0)>=P_*. Outside the corner:
   P_0-P_* exceeds the sigma change. x0 near 0.0025 is suggested by the numbers.
   A quadratic form also works: P-P_* >= A sigma - B sigma sqrt(delta) + G delta, with rough values A=.077, B=.2, G=.015.
4. b->0 and a=0 (v from the formula is ill-conditioned): treat v as free with v^2+h^2=1-Sig/W^2. A random test with free v had
   gap >=0.24 for x in [3.8,24] and FAILED below x=3.8, so keep the link there. Sourc
[... 6926 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:53:06

````
command:
cd /WORK/PC-9010605; ls dl dl/* probe runs | head -60; F=$(find dl -name proof.md | head -1); wc $F; sed -n '1,230p' $F | cut -c1-900; cat out/log.md out/sources.md | cut -c1-400
````

### TOOL RESULT  2026-12-27T12:53:06

````
dl:
gh
goodchild
han
repo
zen

dl/gh:
blake_extreme.tex
blake_kerr.tex
blake_ls.json
ggc10.tex
ggc13.tex
norman_commits.json
s1.json
s2.json
s3.json
s4.json

dl/goodchild:
b.txt
paperB.pdf

dl/han:
cr.json
ctp.html
ctp.txt
iop.html
iop.txt
oa.json

dl/repo:
README.md
algebra.py
bounds.py
proof.md
quartic.py
rays.py

dl/zen:
1.json
2.json
3.json
4.json
5.json
insp1.json
insp2.json

probe:
corner
corner.cpp
cover
cover.cpp
cover2
cover2.cpp
deriv
deriv.cpp
highlat
highlat.cpp
mc.py
  391  3071 22826 dl/repo/proof.md
# Photon escape from inclined Kerr orbiters

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A new extremal problem and partial results for review.

## 1. A question about a single flash

A stable spherical timelike geodesic of the Kerr metric has constant Boyer–Lindquist radius, but its polar angle can vary. Flash isotropically in its instantaneous rest frame. What fraction of photon directions reach future null infinity? We seek the lowest possible fraction over spins, orbits **and emission events**. In particular we do not average over a polar period or weight photons by their energies at infinity.

The limiting probability for high-spin near-horizon **equatorial circular** orbiters is about $0.546455$ [1,2]. We find a smaller sharp limit when inclination is allowed:
$$
 P_*=\frac5{12}+\frac1{2\pi}\sum_{\pm}
       \frac{\arctan(b_\pm/\sqrt3)}{b_\pm},
 \qquad b_\pm=\sqrt{9\pm4\sqrt3}.
$$
This is approximately $0.539646758127$.

**Problem.** Is $P\ge P_*$ for every source specified in §2? A positive answer would be sharp. A negative answer needs one admissible event with a certified strict inequality in the opposite direction.

We prove sharpness as a near-horizon limit, strict exclusion of violations in some uniform neighborhood of that end, and a far-region bound. We also give an explicit subextremal example with $P<0.54$, as distinct from a formal limiting sky. We do not resolve the intervening region.

\newpage

## 2. Domain

Use $G=c=M=1$, signature $(-,+,+,+)$ and $0\le a\le1$. Put
$$
 \kappa=\sqrt{1-a^2},\quad r_+=1+\kappa,\quad
 \Delta(y)=(y-1)^2-\kappa^2 .
$$
Take a future-directed timelike Kerr geodesic with constant radius $r>r_+$ and specific energy $0<E<1$. Write $J$ for the axial angular momentum, $Q$ for the Carter constant in [3, §2], and $K=Q+(J-aE)^2$. The radial polynomial is
$$
 R(y)=[(y^2+a^2)E-aJ]^2-\Delta(y)(y^2+K).
$$
Require $R(r)=R'(r)=0$ and $R''(r)\le0$, the radial stability test including its marginal case. Both senses of rotation are allowed.

Take any event away from the coordinate axis, $0<\theta<\pi$, including a polar turning point. In particular the covariant polar momentum satisfies
$$
 p_\theta^2=K-a^2\cos^2\theta-
            (J/\sin\theta-aE\sin\theta)^2\ge0.
$$
The separation equations follow from Kerr geodesic motion [3]. Neither a horizon generator nor an accelerated source is included.

The escaping fraction $P$ is probability area on the source's rest sky. Photons propagate freely in the Kerr exterior; escape means reaching future null infinity in this exterior, allowing radial turns. Critical rays on separatrices do not affect the probability. Section 5 explains this last qualification.

\newpage

## 3. The source in the Carter frame

At the event put
$$
 x=r-1,\quad S=\sqrt{\Delta(r)},\quad b=a\sin\theta,\quad
 \Sigma=r^2+a^2\cos^2\theta,\quad W=\sqrt{r^2+K}.
$$
Use the orthonormal frame
$$
 \begin{aligned}
 e_0&=((r^2+a^2)\partial_t+a\partial_\phi)/(S\sqrt\Sigma),\\
 e_r&=S\partial_r/\sqrt\Sigma,\qquad e_\theta=\partial_\theta/\sqrt\Sigma,\\
 e_\phi&=(b\partial_t+\csc\theta\,\partial_\phi)/\sqrt\Sigma .
 \end{aligned}
$$
The time component in this frame gives $(r^2+a^2)E-aJ=SW$ by future orientation and $R=0$. Write the source as $\gamma(e_0+v e_\phi+h e_\theta)$. Its components obey
$$
 \gamma=W/\sqrt\Sigma,\quad
 v=(J/\sin\theta-bE)/W,\quad h=p_\theta/W,
 \qquad v^2+h^2=1-\Sigma/W^2 .
$$
Below one can take $h\ge0$ since refl
[... 12329 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:53:07

````
command:
cd /WORK/PC-9010605; wc -l probe/*; cat probe/scan.cpp | head -150; cat runs/f0*.log | head -40; python3 -c "
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:1800]) for k,v in d.items()})"; nproc; uptime; gcc --version|head -1; python3 -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version)"
````

### TOOL RESULT  2026-12-27T12:53:08

````
25 probe/corner
    54 probe/corner.cpp
    29 probe/cover
    59 probe/cover.cpp
    30 probe/cover2
    60 probe/cover2.cpp
    25 probe/deriv
    52 probe/deriv.cpp
    38 probe/highlat
    34 probe/highlat.cpp
    24 probe/mc.py
    44 probe/mk2.py
    21 probe/scan
    38 probe/scan.cpp
    35 probe/simple
    50 probe/simple.cpp
   618 total
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
#include <random>
#include <algorithm>
using namespace std;
static vector<double> gx,gw;
void gl(int n){gx.resize(n);gw.resize(n);for(int i=0;i<n;i++){double z=cos(M_PI*(i+.75)/(n+.5)),pp;for(int it=0;it<60;it++){double p1=1,p2=0;for(int j=0;j<n;j++){double p3=p2;p2=p1;p1=((2*j+1)*z*p2-j*p3)/(j+1);}pp=n*(z*p1-p2)/(z*z-1);double dz=p1/pp;z-=dz;if(fabs(dz)<1e-15)break;}gx[i]=.5*(1-z);gw[i]=1/((1-z*z)*pp*pp);}}
struct Src{double x,kap,r,S,a,b,Sig,W,E,J,v,h,Rpp;bool ok;};
// q=W^2/r^2, z=cos^2 theta
Src mk(double x,double kap,double q,double z){Src s;s.x=x;s.kap=kap;s.ok=false;double r=s.r=1+x;double a2=1-kap*kap;s.a=sqrt(a2);if(a2<=0||kap>=x)return s;
 s.S=sqrt((x-kap)*(x+kap));double sn=sqrt(1-z);s.b=s.a*sn;s.Sig=r*r+a2*z;s.W=r*sqrt(q);double W=s.W;
 s.E=(x/s.S+r*s.S/(W*W))*W/(2*r);if(!(s.E<1))return s;
 s.J=((r*r+a2)*s.E-s.S*W)/s.a;s.v=(s.Sig*s.E/W-s.S)/s.b; // (1)
 double h2=1-s.Sig/(W*W)-s.v*s.v;if(h2<0)return s;s.h=sqrt(h2);
 s.Rpp=kap*kap/(s.S*s.S)*W*W+x*W*W/r-2*r*x+r*r*s.S*s.S/(W*W);if(s.Rpp>0)return s;s.ok=true;return s;}
double az(double A,double psi){double k=sqrt((1+A)/(1-A)),sh=sin(psi/2),ch=cos(psi/2);double T=psi+2*atan2((k-1)*sh*ch,ch*ch+k*sh*sh);return (A*sin(psi)/(1-A*cos(psi))+T/sqrt(1-A*A))/(1-A*A);}
double cutL(const Src&s,double rho,int in){double x=s.x,k=s.kap,r=s.r,S=s.S;auto C=[&](double t){double f=sqrt((t-k)*(t+k));return f-(t-x)*(t+x+2)*t/(2*(1+t)*f);};double tg=S/rho,lo,hi;
 if(in){ // log variable d=t-k
  if(k==0&&(r*r-1)/2<=tg)return 2*r/(r+1);
  double a=log((x-k)*1e-30),b=log(x-k);for(int i=0;i<70;i++){double m=.5*(a+b);if(C(k+exp(m))>tg)a=m;else b=m;}double t=k+exp(.5*(a+b));double f=sqrt((t-k)*(t+k));return r*rho*t/f/(1+t);}
 double a=log(x*1e-12),b=log(1e6/(1-rho)+1e6);for(int i=0;i<75;i++){double m=.5*(a+b);if(C(x+exp(m))<tg)a=m;else b=m;}double t=x+exp(.5*(a+b));double f=sqrt((t-k)*(t+k));return r*rho*t/f/(1+t);}
double P(const Src&s){double be=sqrt(s.v*s.v+s.h*s.h),ph0=atan2(s.h,s.v),tot=0;
 for(size_t i=0;i<gx.size();i++){double g=gx[i];double c=g*g*(3-2*g),wc=gw[i]*6*g*(1-g);double rho=sqrt((1-c)*(1+c));double A=be*rho;
  for(int in=0;in<2;in++){double L=cutL(s,rho,in);double U=(L*s.Sig/(2*s.r)-s.S)/(s.b*rho);double pc=U>=1?0:(U<=-1?M_PI:acos(U));if(pc>0)tot+=wc*(1-be*be)*(az(A,pc-ph0)-az(A,-pc-ph0))/(4*M_PI);}}
 return tot;}
int main(int c,char**v){double Ps=5./12;for(int s=-1;s<=1;s+=2){double b=sqrt(9+s*4*sqrt(3.));Ps+=atan(b/sqrt(3.))/b/(2*M_PI);}
 if(c>1&&v[1][0]=='p'){gl(atoi(v[6]));Src s=mk(atof(v[2]),atof(v[3]),atof(v[4]),atof(v[5]));printf("ok=%d a=%.12g E=%.12g J=%.12g v=%.6g h=%.6g Rpp=%.4g P=%.10f P-P*=%.4g\n",s.ok,s.a,s.E,s.J,s.v,s.h,s.Rpp,P(s),P(s)-Ps);return 0;}
 double l0=atof(v[1]),l1=atof(v[2]);int n=atoi(v[3]);int N=atoi(v[4]);gl(48);mt19937_64 g(7);uniform_real_distribution<double>u(0,1);
 for(int i=0;i<n;i++){double x=pow(10,l0+(l1-l0)*i/(n-1.0));double r=1+x;
  auto dec=[&](const double*p,Src&s){ // p[0]:kap fraction, q, z
    double z=p[2];double qmin=1,qmax=2;double q=qmin+(qmax-qmin)*p[1];double kmax2=x*x*(x/r*(2/q-1))/(1+x/r*(2/q-1));double kap=sqrt(max(0.,min(kmax2,1.)))*p[0];s=mk(x,kap,q,z);return s.ok;};
  double best=9,bp[3]={0,0,0};int cnt=0;auto cl=[](double t){return min(1.,max(0.,t));};
  for(int j=0;j<N;j++){double p[3]={u(g),u(g),u(g)};if(j%4==0)p[0]=0;if(j%4==1)p[0]=1-1e-9;Src s;if(!dec(p,s))continue;cnt++;double q=P(s);if(q<best){best=q;copy(p,p+3,bp);}}
  double sg=.2;normal_distribution<double>nd;for(int j=0;j<N&&best<9;j++){double p[3];for(int k=0;k<3;k++)p[k]=cl(bp[k]+(u(g)<.6?sg*nd(g):0));Src s;bool good=dec(p,s);double q=good?P(s):9;
[... 4416 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:53:11

````
command:
cd /WORK/PC-9010605; sed -n '228,391p' dl/repo/proof.md; cat input/proposal_comments.md | head -20; nproc --all; taskset -p $$; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; python3 -c "import numba;print(numba.__version__)"
````

### TOOL RESULT  2026-12-27T12:53:12

````
$$
Consequently the lowest possible limiting value is bounded below by $P_0(1/2,1/\sqrt3)$. Equality requires $\zeta\to0$, $h\to1/2$ (in absolute value), and $W^2\to2$. In particular (3) then forces
$$
 \kappa=o(x^{3/2}). \tag{10}
$$

To evaluate this value, integrate (9) by parts and put $t=\sqrt{(1-y)/(1+y)}$. The integral before the factor $1/(2\pi)$ becomes
$$
 \int_0^1
 \frac{(1-w^2)(1-t^4)}{(1+t^2)^2-w^2(1-t^2)^2}
 \,\frac{c\,dt}{\sqrt{1-c^2t^2}}.
$$
At the candidate, the rational factor equals
$$
 -1+\sum_\pm\frac{1}{1+(2\pm\sqrt3)t^2}.
$$
Putting $t=2\sin\chi$ and then integrating with $\tan\chi$, $0\le\chi\le\pi/6$, gives precisely $P_*$ in §1. By contrast $w=0$, $c=1/2$ gives $5/12+\arctan\sqrt{5/3}/(\pi\sqrt5)$, the equatorial result [2, Eq. (80)].

\newpage

## 11. The outer cut opens at order $\sqrt x$

A limit by itself does not exclude a smaller value arbitrarily close to the horizon. Fix $0<\rho<1$. We first prove
$$
 L_o=\rho-\sqrt{2\rho(1-\rho)}\sqrt x+o(\sqrt x).
 \tag{11}
$$
For $y=r+d$ with $d>0$, $f(y)\le x+d$. Set $A=S-\rho x=(1-\rho)x+O(x^2)>0$. The ratio of §6 satisfies
$$
 B(r+d)\le\frac{\rho-A/d}{1+d/(2r)}.
$$
At the maximizing $d$ this implies
$$
 \rho-L_o\ge L_o d/(2r)+A/d\ge\sqrt{2L_o A/r}.
$$
Since $L_o\to\rho$ this gives one side. For the other take $d=\sqrt{2r A/\rho}$. The replacement of $f(y)$ by $x+d$ costs at most $\kappa/d=O(x)$ in $B$. Expanding the resulting quotient now gives (11). These comparisons are pointwise in $\rho$; §8 supplied the separate uniform bound needed at the angular endpoints.

On any sequence tending to equality in §10, equations (6) and (10) also give
$$
 1\le L_i\le1+o(\sqrt x)
$$
uniformly in $\rho$. It is the stronger constraint (10), rather than $\kappa=O(x^{3/2})$ alone, that removes inward losses at the leading order on such sequences.

\newpage

## 12. Integrating the change of angle

Use $u=\rho\cos\alpha$, $p=\rho\sin\alpha$, with area element $\rho\,d\rho\,d\alpha/\sqrt{1-\rho^2}$ on each half. Write
$$
 D_{v,h}(\rho,\alpha)=\frac{1-v^2-h^2}
 {(1-v\rho\cos\alpha-h\rho\sin\alpha)^2}.
$$
The outward half-width of the comparison arc is $\alpha_0=\arccos c$. At finite radius the cut on $\cos\alpha$ is
$$
 \frac{\Sigma L_o/(2r)-S}{b\rho}.
$$
For each fixed interior $\rho$, by (7), (11) the half-width increases by
$$
 \frac{c}{\sqrt{1-c^2}}\sqrt{\frac{2(1-\rho)}{\rho}}\sqrt x
       +o(\sqrt x).
$$
Uniformly, the change in the cut is $O(\sqrt x/\rho)$. The arccosine clipped to the full or empty arc has bounded difference quotient **from** $c\in[1/2,3/4]$ to any real argument: use smoothness near this interval and bounded range elsewhere. Thus after division by $\sqrt x$ the angular integral has majorant $C/\rho$, integrable against the stated radial weight.

On a sequence tending to equality, the inward comparison changes by $o(\sqrt x)$ in probability: the cuts on $u$ differ uniformly by that amount, and $u$ has bounded density by (4). Replacing $v$ by $c$ in (4) costs only $O(x)$. Dominated convergence therefore applies to the difference of the actual probability and the current comparison probability, including at the ends $\rho=0,1$.

\newpage

## 13. Strict separation near the horizon

Set $c_0=1/2$ and $\alpha_*=\pi/3$. On all the sequences of §§11–12 tending to equality, the two ends of the outward arc give the expansion
$$
 P=P_0(c,w)+A_*\sqrt{x}+o(\sqrt{x}), \tag{12}
$$
where
$$
 A_*=\frac{c_0}{4\pi\sqrt{1-c_0^2}}\int_0^1
 \sqrt{\frac{2\rho}{1+\rho}}
 \sum_{\pm}D_{1/2,1/2}(\rho,\pm\alpha_*)\,d\rho >0 .
$$
The square root here combines the angular displacement with the area element. Numerically $A_*\simeq0.0769753$; positivity is analytic. Since $c\ge1/2$ and $w^2\le1/3+O(x)$, (9) gives $P_0(c,w)\ge P_*-O(x)$. For this estimate $M_w'$ is uniformly Lipschitz in $w^2$ near $1/3$.

**Uniform conclusion.** There is an $\epsilon>0$ such that every source of §2 with $0<r-1<\epsilon$ satisfies
$$
 P\ge P_*+\tfrac12 A_*\sqrt{r-1}.
$$
Otherwise choose a violating 
[... 7591 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:55:45

````
command:
cd /WORK/PC-9010605; mkdir -p out/src out/runs work
cat > notes.md <<'E'
# notes (started 2026-12-27 12:53 UTC)
Key idea: P = 1/2 + X - Y exactly (hemisphere u>v has prob 1/2). X=prob(outward, L_o<L<D), Y=prob(inward, D<L<L_i) signed.
- Outer cut one line: L_o <= rho*mu*r/(r+d*), mu=x/S, tau=(1-rho)/rho, d*=(S^2/x)tau(1+sqrt(1+2r x/(S^2 tau))) (tangent of f at r).
- region contains {v rho<u<v} exactly => X >= F(v,w)+Xextra, F(c,w)=P_0(c,w)-1/2 closed form (arctans), w^2=1-(Sig/W^2)/(1-v^2).
- horizon test: Y <= (1/4) t1/sqrt(1-w^2+w^2 t1^2), t1=(u1-v)/(1-v u1), u1=v+(H-D)Sig/(2rb).
Plan: chart 1 (x,k=kappa/x,q,zeta), everything divided by sigma=sqrt x so that box touching x=0 is fine. chart 2 for larger x: (x,a,theta,v), q explicit.
E
cat > work/t1.py <<'E'
import numpy as np
rng=np.random.default_rng(1)
Ps=5/12+sum(np.arctan(b/3**.5)/b for b in (np.sqrt(9+4*3**.5),np.sqrt(9-4*3**.5)))/(2*np.pi)
def F(c,w2,N=400):
    # by gauss on chi: ct=sin chi
    g,wt=np.polynomial.legendre.leggauss(40); t=(g+1)/2; wt=wt/2
    c=c[...,None];w2=w2[...,None]
    R=(1-w2)*(1-t**4)/((1+t*t)**2-w2*(1-t*t)**2)
    return (R*c/np.sqrt(1-c*c*t*t)*wt).sum(-1)/(2*np.pi)
def Fc(c,w2):
    # closed form: R=-1+sum 1/(1+B t^2)*A..  denominators (1+t^2)^2-w^2(1-t^2)^2=((1-w)+(1+w)t^2)((1+w)+(1-w)t^2)
    w=np.sqrt(w2); s=np.sqrt(1-c*c)
    def I(B): return np.arctan(np.sqrt(B+c*c)/s)/np.sqrt(B+c*c)*c
    return (-np.arcsin(c)+I((1+w)/(1-w))+I((1-w)/(1+w)))/(2*np.pi)
c=rng.uniform(.4,.7,5);w2=rng.uniform(0,.4,5);print(F(c,w2)-Fc(c,w2)); print(Fc(.5,1/3)+.5-Ps)
def src(x,k,q,z):
    r=1+x;kap=k*x;S=x*np.sqrt(1-k*k);mu=x/S;m=mu*mu-1
    a2=1-kap**2;b=np.sqrt(a2*(1-z));Sig=r*r+a2*z;W2=q*r*r
    D=mu+r*S/W2;v=(Sig*D/(2*r)-S)/b;h2=1-Sig/W2-v*v
    st=m+S*S/(r*r*q*q)-(x/r)*(2/q-1)
    ok=(h2>=0)&(st<=0)&(a2>0)
    return dict(r=r,kap=kap,S=S,mu=mu,b=b,Sig=Sig,W2=W2,D=D,v=v,h2=h2,ok=ok,x=x)
def Plb(s,N=64,inner=True):
    g,wt=np.polynomial.legendre.leggauss(N);n=(g+1)/2;wt=wt/2
    e={k:(val[...,None]) for k,val in s.items()}
    r,kap,S,mu,b,Sig,v,h2,x,D=[e[k] for k in 'r kap S mu b Sig v h2 x D'.split()]
    rho=np.sqrt(1-n*n);tau=(1-rho)/rho
    d=(S*S/x)*tau*(1+np.sqrt(1+2*r*x/(S*S*tau)))
    Lo=rho*mu*r/(r+d);z1=np.maximum((Lo*Sig/(2*r)-S)/(b*rho),-np.abs(v))
    A=1-v*rho*z1;B2=h2*rho**2*(1-v*v)
    X=((np.arccos(z1)-np.arccos(v))*(1-v*v-h2)*2*(A*A+B2)/(A*A-B2)**2*wt).sum(-1)/(4*np.pi)
    v,h2=s['v'],s['h2'];w2=h2/(1-v*v)
    H=2*s['r']*s['S']/((s['x']-s['kap'])*(2*s['r']-s['x']+s['kap']))
    u1=v+(H-s['D'])*s['Sig']/(2*s['r']*s['b']);t1=(u1-v)/(1-v*u1)
    Y=np.where(u1<1,.25*t1/np.sqrt(1-w2+w2*t1*t1),.25)
    return Fc(v,w2),X,Y,.5+Fc(v,w2)+X-Y-Ps
if __name__=="__main__":
    for x0 in [1e-6,1e-4,1e-3,3e-3,1e-2,.03,.05,.1,.2,.3,.4,.6,.8,1,1.5,2,3]:
        n=300000;x=np.full(n,x0);q=rng.uniform(1,2,n);q[:n//3]=2-rng.uniform(0,1,n//3)**3*.3
        km=np.sqrt(np.clip(x0/(1+x0)*(2/q-1),0,1/x0**2));k=km*rng.uniform(0,1,n)**.5;k[::3]*=0;k=np.minimum(k,.9999999)
        z=rng.uniform(0,1,n)**3
        s=src(x,k,q,z);i=s['ok'];s={kk:vv[i] for kk,vv in s.items()}
        if i.sum()==0: print(x0,'none');continue
        f,X,Y,g=Plb(s);j=g.argmin();print(x0,i.sum(),'min gap %.5f /sig %.4f'%(g[j],g[j]/x0**.5),'q %.4f k/km %.3f z %.4f v %.3f h2 %.3f X %.4f Y %.4f F %.4f bmin %.3f zmax %.3f vmin %.3f'%(q[i][j],k[i][j]/km[i][j],z[i][j],s['v'][j],s['h2'][j],X[j],Y[j],f[j],s['b'].min(),z[i].max(),s['v'].min()))
E
python3 work/t1.py
````

### TOOL RESULT  2026-12-27T12:55:48

````
[ 0.00000000e+00  0.00000000e+00 -2.08166817e-17 -2.08166817e-17
 -2.77555756e-17]
0.0
1e-06 111558 min gap 0.00008 /sig 0.0764 q 1.9999 k/km 0.980 z 0.0000 v 0.500 h2 0.250 X 0.0001 Y 0.0000 F 0.0396 bmin 0.910 zmax 0.171 vmin 0.500
0.0001 108246 min gap 0.00071 /sig 0.0709 q 1.9920 k/km 0.989 z 0.0000 v 0.500 h2 0.248 X 0.0008 Y 0.0001 F 0.0397 bmin 0.910 zmax 0.172 vmin 0.500
0.001 103341 min gap 0.00183 /sig 0.0578 q 1.9222 k/km 0.997 z 0.0000 v 0.500 h2 0.230 X 0.0025 Y 0.0013 F 0.0403 bmin 0.910 zmax 0.171 vmin 0.500
0.003 99452 min gap 0.00248 /sig 0.0453 q 1.8018 k/km 0.996 z 0.0000 v 0.499 h2 0.196 X 0.0044 Y 0.0035 F 0.0413 bmin 0.910 zmax 0.172 vmin 0.499
0.01 91994 min gap 0.00270 /sig 0.0270 q 1.5666 k/km 0.990 z 0.0000 v 0.499 h2 0.113 X 0.0082 Y 0.0094 F 0.0435 bmin 0.909 zmax 0.174 vmin 0.498
0.03 82331 min gap 0.00184 /sig 0.0106 q 1.3767 k/km 0.977 z 0.0000 v 0.499 h2 0.024 X 0.0150 Y 0.0193 F 0.0458 bmin 0.906 zmax 0.179 vmin 0.493
0.05 76163 min gap 0.00127 /sig 0.0057 q 1.3350 k/km 0.961 z 0.0000 v 0.500 h2 0.001 X 0.0200 Y 0.0255 F 0.0464 bmin 0.903 zmax 0.184 vmin 0.488
0.1 66828 min gap 0.00072 /sig 0.0023 q 1.3370 k/km 0.930 z 0.0000 v 0.500 h2 0.002 X 0.0296 Y 0.0356 F 0.0464 bmin 0.896 zmax 0.197 vmin 0.476
0.2 55653 min gap 0.00000 /sig 0.0000 q 1.3369 k/km 0.877 z 0.0016 v 0.501 h2 0.001 X 0.0431 Y 0.0500 F 0.0465 bmin 0.881 zmax 0.224 vmin 0.452
0.3 49073 min gap -0.00172 /sig -0.0031 q 1.3338 k/km 0.835 z 0.0000 v 0.500 h2 0.001 X 0.0526 Y 0.0611 F 0.0464 bmin 0.865 zmax 0.251 vmin 0.430
0.4 44287 min gap -0.00380 /sig -0.0060 q 1.3528 k/km 0.799 z 0.0008 v 0.496 h2 0.015 X 0.0597 Y 0.0695 F 0.0457 bmin 0.849 zmax 0.279 vmin 0.408
0.6 37906 min gap -0.01181 /sig -0.0153 q 1.3486 k/km 0.742 z 0.0106 v 0.501 h2 0.005 X 0.0698 Y 0.0884 F 0.0464 bmin 0.817 zmax 0.333 vmin 0.368
0.8 33718 min gap -0.02241 /sig -0.0251 q 1.3402 k/km 0.699 z 0.0001 v 0.496 h2 0.008 X 0.0762 Y 0.1048 F 0.0459 bmin 0.783 zmax 0.387 vmin 0.329
1 31493 min gap -0.03789 /sig -0.0379 q 1.3806 k/km 0.650 z 0.0757 v 0.512 h2 0.001 X 0.0807 Y 0.1266 F 0.0476 bmin 0.746 zmax 0.444 vmin 0.293
1.5 28033 min gap -0.08740 /sig -0.0714 q 1.4450 k/km 0.527 z 0.2712 v 0.519 h2 0.013 X 0.0855 Y 0.1812 F 0.0479 bmin 0.646 zmax 0.583 vmin 0.210
2 28075 min gap -0.15632 /sig -0.1105 q 1.4246 k/km 0.479 z 0.3614 v 0.504 h2 0.022 X 0.0870 Y 0.2500 F 0.0463 bmin 0.548 zmax 0.700 vmin 0.134
3 34413 min gap -0.17901 /sig -0.1034 q 1.4490 k/km 0.447 z 0.6186 v 0.315 h2 0.189 X 0.0843 Y 0.2500 F 0.0264 bmin 0.320 zmax 0.898 vmin 0.000
````

### TOOL CALL Bash  2026-12-27T12:56:02

````
command:
cd /WORK/PC-9010605; cat > work/t2.py <<'E'
import numpy as np, sys
sys.path.insert(0,'work')
from t1 import *
def arc(s,rho,n_a,U,sgn=1):
    pass
def parts(s,n=400,m=400):
    # dense midpoint on single source: X simple, X full density, Y horizon, Y exact inner
    r,kap,S,mu,b,Sig,v,h2,x,D=[float(s[k]) for k in 'r kap S mu b Sig v h2 x D'.split()]
    g,wt=np.polynomial.legendre.leggauss(n);nn=(g+1)/2;wt=wt/2;rho=np.sqrt(1-nn**2)
    al=(np.arange(m)+.5)/m*np.pi
    A=1-v*rho[:,None]*np.cos(al);B2=h2*rho[:,None]**2*np.sin(al)**2
    dens=(1-v*v-h2)*2*(A*A+B2)/(A*A-B2)**2*np.pi/m
    u=rho[:,None]*np.cos(al);L=2*r*(S+b*u)/Sig
    f=lambda y:np.sqrt(np.maximum((y-1)**2-kap**2,0))
    y=r+x*np.logspace(-6,6,4000);BB=2*r*(rho[:,None]*f(y)-S)/(y*y-r*r);Lo=BB.max(1)
    lam=np.linspace(0,1,2001)[:-1]**2;y=1+kap+lam*(x-kap);BI=2*r*(rho[:,None]*f(y)-S)/(y*y-r*r);Li=BI.min(1);lb=lam[BI.argmin(1)]
    tau=(1-rho)/rho;d=(S*S/x)*tau*(1+np.sqrt(1+2*r*x/(S*S*tau)));Lo1=rho*mu*r/(r+d)
    I=lambda Lc:((L>Lc[:,None])*dens).sum(1)@wt/(4*np.pi)
    H=np.full(n,BI[0,0])
    return dict(Po=I(Lo),Po1=I(Lo1),Pi=I(Li),PiH=I(H)),rho[::40],lb[::40],Li[::40],BI[0,0]
for x0,q0,kf,z in [(.05,1.335,.96,0),(.1,1.337,.95,0),(.3,1.3338,.86,0),(.3,1.6,.95,0),(1,1.38,.65,.0757),(2,1.42,.48,.36)]:
    x=np.array([x0]);km=min((x0/(1+x0)*(2/q0-1))**.5,1/x0)
    s=src(x,np.array([kf*km]),np.array([q0]),np.array([z]));s={k:v[0] for k,v in s.items()}
    f,X,Y,g=Plb({k:np.array([v]) for k,v in s.items()})
    p,rh,lb,Li,H=parts(s);print(x0,q0,s['ok'],'k',kf*km,'lb gap',g,'X',f+X,'Y',Y,{k:round(v-.25,4) for k,v in p.items()},'gap',p['Po']+p['Pi']-Ps)
    print('  lam*',np.round(lb,3),'\n  Li',np.round(Li,3),'H',H,'D',s['D'],'rho',np.round(rh,2))
E
python3 work/t2.py
````

### TOOL RESULT  2026-12-27T12:56:02

````
/WORK/PC-9010605/work/t1.py:12: RuntimeWarning: invalid value encountered in sqrt
  w=np.sqrt(w2); s=np.sqrt(1-c*c)
[ 0.00000000e+00  0.00000000e+00 -2.08166817e-17 -2.08166817e-17
 -2.77555756e-17]
0.0
0.05 1.335 True k 0.14785355645808243 lb gap [0.0013098] X [0.06639607] Y [0.02543951] {'Po': np.float64(0.0682), 'Po1': np.float64(0.0676), 'Pi': np.float64(-0.0114), 'PiH': np.float64(-0.0255)} gap 0.017091882637388478
  lam* [0.999 0.893 0.637 0.383 0.218 0.123 0.067 0.034 0.014 0.003] 
  Li [1.011 1.018 1.034 1.056 1.08  1.106 1.131 1.153 1.17  1.181] H 1.1846450089885925 D 1.0463905362417567 rho [1.   1.   1.   0.98 0.94 0.86 0.75 0.61 0.42 0.22]
0.1 1.337 False k 0.20170577067460865 lb gap [-0.00017466] X [0.0760385] Y [0.03656641] {'Po': np.float64(0.08), 'Po1': np.float64(0.079), 'Pi': np.float64(-0.0146), 'PiH': np.float64(-0.0366)} gap 0.02580899616159138
  lam* [0.999 0.917 0.709 0.468 0.281 0.163 0.09  0.046 0.019 0.004] 
  Li [1.021 1.03  1.054 1.086 1.123 1.16  1.196 1.227 1.252 1.268] H 1.2731203140912313 D 1.0875824423614378 rho [1.   1.   1.   0.98 0.94 0.86 0.75 0.61 0.42 0.22]
0.3 1.3338 False k 0.29197412129289463 lb gap [nan] X [nan] Y [0.06392368] {'Po': np.float64(0.1139), 'Po1': np.float64(0.1122), 'Pi': np.float64(-0.0172), 'PiH': np.float64(-0.0639)} gap 0.057041500215460283
  lam* [0.999 0.941 0.786 0.582 0.386 0.235 0.133 0.068 0.028 0.007] 
  Li [1.046 1.06  1.098 1.154 1.217 1.282 1.343 1.395 1.436 1.462] H 1.4710096827350176 D 1.2110363470133634 rho [1.   1.   1.   0.98 0.94 0.86 0.75 0.61 0.42 0.22]
0.3 1.6 False k 0.22818261917224913 lb gap [-0.00327454] X [0.09144562] Y [0.05507339] {'Po': np.float64(0.1082), 'Po1': np.float64(0.107), 'Pi': np.float64(-0.0133), 'PiH': np.float64(-0.0551)} gap 0.05528340041360058
  lam* [0.999 0.941 0.784 0.572 0.367 0.214 0.117 0.058 0.024 0.006] 
  Li [1.027 1.04  1.076 1.126 1.181 1.235 1.284 1.325 1.358 1.378] H 1.3847852852699454 D 1.1675222235492058 rho [1.   1.   1.   0.98 0.94 0.86 0.75 0.61 0.42 0.22]
1 1.38 True k 0.3080737254130172 lb gap [-0.03788864] X [0.12836265] Y [0.12660454] {'Po': np.float64(0.1871), 'Po1': np.float64(0.1856), 'Pi': np.float64(-0.004), 'PiH': np.float64(-0.1266)} gap 0.1433811113181197
  lam* [0.999 0.956 0.837 0.67  0.486 0.318 0.186 0.095 0.039 0.009] 
  Li [1.051 1.071 1.125 1.205 1.298 1.394 1.483 1.558 1.615 1.651] H 1.6625358117394318 D 1.395820614165685 rho [1.   1.   1.   0.98 0.94 0.86 0.75 0.61 0.42 0.22]
2 1.42 True k 0.24 lb gap [-0.15583835] X [0.13380841] Y [0.25] {'Po': np.float64(0.2406), 'Po1': np.float64(0.2403), 'Pi': np.float64(0.0271), 'PiH': np.float64(-0.25)} gap 0.22802504174623284
  lam* [0.999 0.962 0.861 0.715 0.547 0.378 0.229 0.118 0.047 0.011] 
  Li [1.03  1.052 1.111 1.201 1.308 1.418 1.519 1.602 1.662 1.699] H 1.710713500870996 D 1.4858689735183939 rho [1.   1.   1.   0.98 0.94 0.86 0.75 0.61 0.42 0.22]
````

### TOOL CALL Bash  2026-12-27T12:57:40

````
command:
cd /WORK/PC-9010605; cat >> notes.md <<'E'
## 13:2x Improved pieces (derived)
Vars: x=sig^2, k=kappa/x=sig*z*s (s in[0,1]), z^2=2/q-1, e=sqrt(1-k^2), S=xe, mu=1/e, g=Sig/W^2>=1/q=(1+z^2)/2, c'=Sig/(2rbe).
- v = c' - (S/b)(1-g/2);  v >= 1/2 - x(1-z^2)/4 always (x<2). F odd & increasing in v, F(v,1-g/(1-v^2)) increasing in v,g (v>0).
- near 0: F(v..)>=Phi(1/2,Z)-x(1-Z)/12, Phi(1/2,Z)=F(1/2,1-(2/3)(1+Z)), Z=min(z^2,1/2). (C<=1/3 derivative bound)
- Xextra: arcs z1<cos(alpha)<v, v-z1 = c' d*/(r+d*) + (S/b)(1/rho-1+g/2), d*/sig=e^2 tau(sig+sqrt(sig^2+2r/(e^2 tau)))
- inner test y0=1+kappa+lam(x-kappa): B-D = E1/(1-d/2r)+(1/e)d/(2r-d)-xe/(rq), d=x(1-lam)(1-k),
  E1=[(k+lam)-rho sqrt(1+k) sqrt(lam(2k+lam(1-k)))]/(e(1-lam)).  lam=k*l, l=1/n-1 gives ~ k*n at small k.
- Y=(1/4pi) int dpsi int_0^T dt (1-w^2)/(1-w sqrt(1-t^2) sin psi)^2 in boosted frame, T=Lam/(1-v(v+Lam)), Lam=(Sig/2rb)(B-D) at n=sqrt(1-v^2)cos psi.
- v<0: X >= F(v,w) (odd) + arcs[z1,v].
E
cat > work/t3.py <<'E'
import numpy as np, sys
sys.path.insert(0,'work')
from t1 import src,Fc,Ps
np.seterr(all='ignore')
def gl(N):
    g,w=np.polynomial.legendre.leggauss(N);return (g+1)/2,w/2
def Plb3(s,N=40,Np=16,M=6):
    e={k:(val[...,None]) for k,val in s.items()}
    r,kap,S,mu,b,Sig,v,h2,x,D,W2=[e[k] for k in 'r kap S mu b Sig v h2 x D W2'.split()]
    n,wt=gl(N);rho=np.sqrt(1-n*n);tau=(1-rho)/rho
    g=Sig/W2;w2=h2/(1-v*v);k=kap/x;ee=np.sqrt(1-k*k)
    ds=(S*S/x)*tau*(1+np.sqrt(1+2*r*x/(S*S*tau)))
    diff=Sig*mu/(2*r*b)*ds/(r+ds)+(S/b)*(tau+g/2)
    diff=np.minimum(diff,v+.98)
    X=0
    gz,wz=gl(M)
    for j in range(M):
        z=v-diff*gz[j];A=1-v*rho*z;B2=h2*rho**2*(1-z*z)
        X=X+diff*wz[j]/np.sqrt(1-z*z)*g*2*(A*A+B2)/(A*A-B2)**2
    X=(X*wt).sum(-1)/(4*np.pi)
    ps,wp=gl(Np);ps=ps*np.pi/2;wp=wp*np.pi/2
    n=np.sqrt(1-v*v)*np.cos(ps);rho=np.sqrt(1-n*n)
    best=np.inf
    for lam in np.concatenate([np.linspace(0,.98,50)**2]):
        d=x*(1-lam)*(1-k)
        E1=((k+lam)-rho*np.sqrt(1+k)*np.sqrt(lam*(2*k+lam*(1-k))))/(ee*(1-lam))
        BD=E1/(1-d/(2*r))+d/(2*r-d)/ee-S*r/W2
        best=np.minimum(best,BD)
    # small lambda
    for l in np.linspace(0,1,30)[1:-1]:
        lam=np.minimum(k*(1/l-1),.99); d=x*(1-lam)*(1-k)
        E1=((k+lam)-rho*np.sqrt(1+k)*np.sqrt(lam*(2*k+lam*(1-k))))/(ee*(1-lam))
        best=np.minimum(best,E1/(1-d/(2*r))+d/(2*r-d)/ee-S*r/W2)
    La=np.maximum(Sig/(2*r*b)*best,0);T=np.where(v+La<1,La/(1-v*(v+La)),1.);T=np.minimum(T,1)
    Y=0
    for j in range(M):
        t=T*gz[j];xi=w2*(1-t*t)*np.sin(ps)**2
        Y=Y+T*wz[j]*2*(1-w2)*(1+xi)/(1-xi)**2
    Y=(Y*wp).sum(-1)/(4*np.pi)
    f=Fc(s['v'],s['h2']/(1-s['v']**2))
    return f,X,Y,.5+f+X-Y-Ps
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for x0 in [1e-6,1e-4,1e-3,3e-3,1e-2,.03,.05,.1,.2,.3,.5,.7,1,1.5,2,3,4,6,10,15,23]:
        n=100000;x=np.full(n,x0);q=rng.uniform(1,2,n);q[:n//3]=2-rng.uniform(0,1,n//3)**3*.3
        km=np.sqrt(np.clip(x0/(1+x0)*(2/q-1),0,1/x0**2));k=km*rng.uniform(0,1,n)**.5;k[::3]*=0;k=np.minimum(k,.9999999)
        z=rng.uniform(0,1,n)**2
        s=src(x,k,q,z);i=s['ok'];s={kk:vv[i] for kk,vv in s.items()}
        if i.sum()==0: print(x0,'none');continue
        m=min(i.sum(),12000);
        s={kk:(vv[:m]) for kk,vv in s.items()};f,X,Y,g=Plb3(s);j=np.nanargmin(g);i=np.nonzero(i)[0][:m];print(x0,m,'gap %.5f /sig %.4f'%(g[j],g[j]/x0**.5),'q %.4f k/km %.3f z %.4f v %.3f h2 %.3f X %.4f Y %.4f F %.4f bmin %.3f zmax %.3f vmin %.3f Ymax %.3f'%(q[i][j],k[i][j]/km[i][j],z[i][j],s['v'][j],s['h2'][j],X[j],Y[j],f[j],s['b'].min(),z[i].max(),s['v'].min(),Y.max()),np.isnan(g).sum())
E
time python3 work/t3.py | tail -21
````

### TOOL RESULT  2026-12-27T12:57:43

````
1e-06 12000 gap 0.00008 /sig 0.0774 q 1.9999 k/km 0.553 z 0.0000 v 0.500 h2 0.250 X 0.0001 Y 0.0000 F 0.0396 bmin 0.910 zmax 0.171 vmin 0.500 Ymax 0.000 0
0.0001 12000 gap 0.00076 /sig 0.0765 q 1.9979 k/km 0.949 z 0.0000 v 0.500 h2 0.249 X 0.0008 Y 0.0000 F 0.0397 bmin 0.910 zmax 0.171 vmin 0.500 Ymax 0.000 0
0.001 12000 gap 0.00238 /sig 0.0751 q 1.9861 k/km 0.979 z 0.0000 v 0.500 h2 0.247 X 0.0025 Y 0.0002 F 0.0397 bmin 0.910 zmax 0.172 vmin 0.500 Ymax 0.002 0
0.003 12000 gap 0.00406 /sig 0.0741 q 1.9692 k/km 0.970 z 0.0000 v 0.499 h2 0.243 X 0.0045 Y 0.0006 F 0.0398 bmin 0.911 zmax 0.171 vmin 0.499 Ymax 0.003 0
0.01 12000 gap 0.00720 /sig 0.0720 q 1.8598 k/km 0.977 z 0.0004 v 0.498 h2 0.214 X 0.0086 Y 0.0024 F 0.0406 bmin 0.909 zmax 0.174 vmin 0.498 Ymax 0.006 0
0.03 12000 gap 0.01211 /sig 0.0699 q 1.5452 k/km 0.969 z 0.0003 v 0.497 h2 0.106 X 0.0158 Y 0.0076 F 0.0436 bmin 0.907 zmax 0.177 vmin 0.493 Ymax 0.010 0
0.05 12000 gap 0.01575 /sig 0.0705 q 1.4513 k/km 0.954 z 0.0001 v 0.497 h2 0.064 X 0.0214 Y 0.0106 F 0.0446 bmin 0.904 zmax 0.183 vmin 0.488 Ymax 0.012 0
0.1 12000 gap 0.02329 /sig 0.0737 q 1.3913 k/km 0.926 z 0.0000 v 0.497 h2 0.034 X 0.0326 Y 0.0150 F 0.0453 bmin 0.896 zmax 0.196 vmin 0.476 Ymax 0.016 0
0.2 12000 gap 0.03663 /sig 0.0819 q 1.3489 k/km 0.878 z 0.0003 v 0.498 h2 0.010 X 0.0504 Y 0.0202 F 0.0461 bmin 0.882 zmax 0.222 vmin 0.452 Ymax 0.020 0
0.3 11746 gap 0.04865 /sig 0.0888 q 1.3572 k/km 0.835 z 0.0012 v 0.497 h2 0.016 X 0.0652 Y 0.0226 F 0.0458 bmin 0.866 zmax 0.249 vmin 0.430 Ymax 0.023 0
0.5 10084 gap 0.06939 /sig 0.0981 q 1.3840 k/km 0.760 z 0.0000 v 0.484 h2 0.043 X 0.0900 Y 0.0249 F 0.0439 bmin 0.836 zmax 0.302 vmin 0.388 Ymax 0.027 0
0.7 9174 gap 0.08588 /sig 0.1026 q 1.3444 k/km 0.713 z 0.0000 v 0.493 h2 0.013 X 0.1089 Y 0.0288 F 0.0455 bmin 0.801 zmax 0.359 vmin 0.348 Ymax 0.029 0
1 8099 gap 0.10593 /sig 0.1059 q 1.3513 k/km 0.653 z 0.0058 v 0.488 h2 0.021 X 0.1331 Y 0.0322 F 0.0447 bmin 0.747 zmax 0.442 vmin 0.293 Ymax 0.033 0
1.5 7737 gap 0.12839 /sig 0.1048 q 1.3347 k/km 0.584 z 0.0006 v 0.490 h2 0.011 X 0.1613 Y 0.0385 F 0.0452 bmin 0.649 zmax 0.579 vmin 0.210 Ymax 0.039 0
2 8152 gap 0.13873 /sig 0.0981 q 1.3482 k/km 0.602 z 0.0012 v 0.467 h2 0.040 X 0.1824 Y 0.0465 F 0.0424 bmin 0.549 zmax 0.699 vmin 0.135 Ymax 0.049 0
3 10177 gap 0.11697 /sig 0.0675 q 1.4555 k/km 0.413 z 0.8293 v 0.530 h2 0.003 X 0.1882 Y 0.0809 F 0.0493 bmin 0.332 zmax 0.889 vmin 0.000 Ymax 0.081 0
4 12000 gap 0.09823 /sig 0.0491 q 1.4451 k/km 0.000 z 0.9715 v 0.207 h2 0.238 X 0.2152 Y 0.0942 F 0.0169 bmin 0.104 zmax 0.989 vmin -0.117 Ymax 0.095 0
6 12000 gap 0.07049 /sig 0.0288 q 1.2706 k/km 0.987 z 0.7020 v -0.444 h2 0.016 X 0.2280 Y 0.0772 F -0.0407 bmin 0.014 zmax 0.999 vmin -0.504 Ymax 0.093 0
10 6908 gap 0.11058 /sig 0.0350 q 1.1298 k/km 0.985 z 0.8647 v -0.293 h2 0.029 X 0.2274 Y 0.0507 F -0.0265 bmin 0.026 zmax 0.999 vmin -0.430 Ymax 0.057 0
15 3419 gap 0.13745 /sig 0.0355 q 1.0768 k/km 0.999 z 0.6857 v 0.024 h2 0.071 X 0.2184 Y 0.0434 F 0.0021 bmin 0.029 zmax 0.993 vmin -0.333 Ymax 0.043 0
23 1732 gap 0.14802 /sig 0.0309 q 1.0480 k/km 0.915 z 0.9889 v -0.026 h2 0.045 X 0.2197 Y 0.0296 F -0.0024 bmin 0.043 zmax 0.996 vmin -0.255 Ymax 0.030 0

real	0m2.551s
user	0m2.049s
sys	0m0.503s
````

## ASSISTANT  2026-12-27T12:58:33

The new analytic decomposition works. In floating-point tests, one closed-form lower bound stays above P_* for every sampled source from r-1=1e-6 to 23. I'm now writing the rigorous interval version.

### TOOL CALL Bash  2026-12-27T12:59:20

````
command:
cd /WORK/PC-9010605; cat > work/core.py <<'E'
import numpy as np, math
INF = math.inf
np.seterr(all='ignore')
def dn(a): return np.nextafter(a, -INF)
def up(a): return np.nextafter(a, INF)
class I:
    """closed interval [lo,hi], every operation rounded outward by one ulp"""
    __slots__ = ('lo', 'hi')
    __array_priority__ = 1000
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(s, o):
        o = mk(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o):
        o = mk(o); return I(dn(s.lo - o.hi), up(s.hi - o.lo))
    def __rsub__(s, o): return mk(o) - s
    def __mul__(s, o):
        o = mk(o)
        a, b, c, d = z0(s.lo * o.lo), z0(s.lo * o.hi), z0(s.hi * o.lo), z0(s.hi * o.hi)
        return I(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def __truediv__(s, o):
        """denominator must be >= 0 (zero allowed: the bound becomes infinite)"""
        o = mk(o)
        if not np.all(o.lo >= 0): raise ValueError('division by an interval that is not >= 0')
        lo = np.where(s.lo >= 0, s.lo / np.where(o.hi > 0, o.hi, 1.), np.where(o.lo > 0, s.lo / np.where(o.lo > 0, o.lo, 1.), -INF))
        hi = np.where(s.hi <= 0, s.hi / np.where(o.hi > 0, o.hi, 1.), np.where(o.lo > 0, s.hi / np.where(o.lo > 0, o.lo, 1.), INF))
        return I(dn(lo), up(hi))
    def __rtruediv__(s, o): return mk(o) / s
    def sq(s):
        a, b = np.abs(s.lo), np.abs(s.hi)
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0., np.minimum(a, b)); M = np.maximum(a, b)
        return I(np.maximum(dn(m * m), 0.), up(M * M))
    def sqrt(s):
        """square root of the part of the interval that is >= 0"""
        return I(np.maximum(dn(np.sqrt(np.maximum(s.lo, 0.))), 0.), up(np.sqrt(np.maximum(s.hi, 0.))))
    def cap(s, lo=-INF, hi=INF):
        """intersection with [lo,hi], valid when the true value is known to lie there"""
        l = np.clip(s.lo, lo, hi); h = np.clip(s.hi, lo, hi); return I(l, h)
    def __getitem__(s, k): return I(s.lo[k], s.hi[k])
    def ex(s): return I(s.lo[..., None], s.hi[..., None])
def z0(a): return np.where(np.isnan(a), 0., a)     # 0*inf = 0 for bounds of products
def mk(o): return o if isinstance(o, I) else I(o)
def atan_(p):
    """arctan of a nonnegative interval"""
    for _ in range(3): p = p / (1 + (1 + p.sq()).sqrt())
    y = p.sq(); s = I(np.zeros_like(p.lo))
    for j in range(12, -1, -1):          # alternating series, |p| < 0.2
        s = I((-1.) ** j) / (2 * j + 1) + y * s
    rem = 0.2 ** 27 / 27 * 1.01
    s = p * s
    return 8 * I(dn(s.lo - rem), up(s.hi + rem))
PI = I(dn(math.pi), up(math.pi))
def F(c, w2):
    """P_0(c,w)-1/2 for thin intervals 0<=c<=0.71, 0<=w2<=0.9"""
    w = w2.sqrt(); s = (1 - c.sq()).sqrt(); tot = -atan_(c / s)
    for B in ((1 + w) / (1 - w), (1 - w) / (1 + w)):
        g = (B + c.sq()).sqrt(); tot = tot + c * atan_(g / s) / g
    return tot / (2 * PI)
def Fstar():
    s3 = I(3.).sqrt(); t = I(5.) / 12 - I(.5)
    for b2 in (9 + 4 * s3, 9 - 4 * s3):
        b = b2.sqrt(); t = t + atan_(b / s3) / b / (2 * PI)
    return t
FS = Fstar()
def thin(a): return I(a, a)

NC = 14; NP = 10; MZ = 3
nn = np.concatenate([[0.], np.linspace(1 / NC, 1, NC)]); nn[-1] = 1.
n_ = I(nn[:-1], nn[1:]); dN = I(nn[1:]) - I(nn[:-1])
tt = np.linspace(0, 1, NP + 1); tt = np.sqrt(tt); tt = np.linspace(0,1,NP+1)
t_ = I(tt[:-1], tt[1:]); T0 = I(tt[:-1]); T1 = I(tt[1:])
dPsi = 2 * (atan_(T1) - atan_(T0))
cosPsi_hi = ((1 - T0.sq()) / (1 + T0.sq())).hi          # upper end of cos(psi) on the cell
sin2_hi = np.minimum((2 * T1 / (1 + T1.sq())).sq().hi, 1.)

def bound(c):
    """c: dict of enclosures for a batch of boxes. Returns a lower bound of (P-P_*)/sigma."""
    sg, r, x, k, e, b, Sig, Q, g, v = (c[i] for i in ('sg', 'r', 'x', 'k', 'e', 'b', 'Sig', 'Q', 'g', 'v'))
    # ---- F term
    w2hi = np.clip((1 - thin(g.lo) / (1 - thin(np.maximum(v.lo, 0)).sq())).hi, 0., .9)
    w2 = (1 - g / (1 - v.sq())).cap(0., .5)
    pos = v.lo >= 0
    ww = np.where(pos, w2hi, w2.lo); cc = np.minimum(np.abs(v.lo), .7072)
    f = F(thin(cc), thin(ww)); flo = np.where(pos, f.lo, -f.hi)
    num = dn(flo - FS.hi)
    fa = dn(np.where(num >= 0, num / sg.hi, np.where(sg.lo > 0, num / np.where(sg.lo > 0, sg.lo, 1), -INF)))
    if 'Z' in c:
        Z = thin(np.minimum(c['Z'].lo, .5))
        ph = F(thin(np.full_like(Z.lo, .5)), thin(np.clip((1 - (I(2.) / 3) * (1 + Z)).hi, 0, .5)))
        fb = dn(dn(np.maximum(dn(ph.lo - FS.hi), 0.) / sg.hi) - up(sg.hi / 12))
        fb = np.where(x.hi < 1, fb, -INF)
        fa = np.maximum(fa, fb)
    # ---- outward extra
    sg_, r_, x_, k_, e_, b_, Sig_, Q_, g_, v_ = (i.ex() for i in (sg, r, x, k, e, b, Sig, Q, g, v))
    h2_ = (1 - g_ - v_.sq()).cap(0., .5)
    rho = (1 - n_.sq()).sqrt().cap(0., 1.); tau = n_.sq() / (rho * (1 + rho))
    tl = thin(tau.lo)                       # diff increases with tau
    ds = e_.sq() * tl * sg_ + (e_.sq() * tl).sqrt() * (e_.sq() * tl * sg_.sq() + 2 * r_).sqrt()      # d*/sigma
    diff = c['cp'].ex() * ds / (r_ + sg_ * ds) + sg_ * e_ * (tl + g_ / 2) / b_        # (v-z1)/sigma
    room = dn(v_.lo + .95)
    big = sg_.hi * diff.lo > room
    dl = np.where(big, np.maximum(dn(room / sg_.hi), 0), diff.lo)                   # usable length / sigma
    X = I(np.zeros(1))
    for j in range(MZ):
        z = v_ - thin(dl) * sg_ * I(j / MZ, (j + 1) / MZ)
        A = 1 - v_ * rho * z; B2 = h2_ * rho.sq() * (1 - z.sq())
        A2 = A.sq().hi; B2 = thin(np.maximum(B2.lo, 0)); A2 = thin(A2)
        den = 2 * g_ * (A2 + B2) / (A2 - B2).sq()
        X = X + den / (1 - z.sq()).sqrt()
    X = X * thin(dl) / MZ * dN / (4 * PI)
    Xlo = np.maximum(X.lo, 0)
    Xs = np.zeros(Xlo.shape[0])
    for j in range(NC): Xs = dn(Xs + Xlo[:, j])
    # ---- inward loss
    vm = np.where(v.lo <= 0, 0., v.lo)
    nmax = np.minimum(((1 - thin(vm).sq()).sqrt().ex() * thin(cosPsi_hi)).hi, 1.)
    rmin = np.maximum((1 - thin(nmax).sq()).sqrt().lo, 0)
    ell, lam0 = c['lam'](nmax)
    ro = thin(rmin)
    if c['small']:
        lam = (k_ * thin(ell)).cap(0, .999)
        E1 = c['kh'].ex() * ((1 + thin(ell)) - ro * (1 + k_).sqrt() * (thin(ell) * (2 + thin(ell) * (1 - k_))).sqrt()) / (e_ * (1 - lam))
        d1 = (1 - lam) * (1 - k_)
        d = x_ * d1
        BD = E1 / (1 - d / (2 * r_)) + sg_ * (d1 / ((2 * r_ - d) * e_) - e_ * Q_ / r_)
        La = BD * (c['cp'] * e).ex()                 # Lambda/sigma
        La = thin(np.maximum(La.hi, 0)); s1 = sg_
    else:
        lam = thin(lam0)
        E1 = ((k_ + lam) - ro * (1 + k_).sqrt() * (lam * (2 * k_ + lam * (1 - k_))).sqrt()) / (e_ * (1 - lam))
        d1 = (1 - lam) * (1 - k_); d = x_ * d1
        BD = E1 / (1 - d / (2 * r_)) + d / ((2 * r_ - d) * e_) - x_ * e_ * Q_ / r_
        La = c['cp'].ex() * e_ * BD / sg_
        La = thin(np.maximum(La.hi, 0)); s1 = sg_
    vL = v_ + La * s1
    den = 1 - v_ * vL
    ok = (vL.hi < 1) & (den.lo > 0)
    T = np.where(ok, (La / thin(np.where(ok, den.lo, 1))).hi, INF)      # T/sigma
    T = np.minimum(T, up(1 / sg_.lo))
    Ts = np.minimum(up(T * sg_.hi), 1.)
    q1 = (g_ / (1 - v_.sq())).cap(.5, 1.); w2_ = w2.ex(); Y = I(np.zeros(1)); MT = 2
    for j in range(MT):
        tlo = thin(dn(Ts * (j / MT)))if j else thin(np.zeros_like(Ts))
        # density decreases with t: on the j-th part of [0,T] use its left end, true left end is >= ... only for the actual T
        xi = w2_ * thin(sin2_hi) if j == 0 or not c.get('tp', False) else w2_ * thin(sin2_hi)
        Y = Y + 2 * q1 * (1 + xi) / (1 - xi).sq()
        break
    Y = Y * thin(np.where(np.isfinite(T), T, 1e300)) * dPsi / (4 * PI)
    Yh = Y.hi; Ys = np.zeros(Yh.shape[0])
    for j in range(NP): Ys = up(Ys + Yh[:, j])
    return dn(dn(fa + Xs) - Ys), fa, Xs, Ys

def chart1(B):
    """B: (N,8) array lo/hi of sigma, z, s, zeta"""
    sg, z, s, ze = (I(B[:, 2 * i], B[:, 2 * i + 1]) for i in range(4))
    x = sg.sq(); r = 1 + x; Z = z.sq(); Q = ((1 + Z) / 2).cap(.5, 1.); kh = z * s
    k = (sg * kh).cap(0., 1.); dead = (sg * kh).lo >= 1
    kap = k * x; dead |= kap.lo > 1; k = I(k.lo, np.minimum(k.hi, 1 - 1e-9))
    e2 = 1 - k.sq(); e = e2.sqrt(); a2 = (1 - kap.sq()).cap(0., 1.)
    st = 1.*0
    lhs = Z * (1 - s.sq() * r / e2) if False else Z - kh.sq() * r / e2 - x * e2 * Q.sq() / r
    dead |= lhs.hi < 0
    sth2 = 1 - ze; b = (a2 * sth2).sqrt(); az = a2 * ze
    Sig = r.sq() + az; g = (Q * (1 + az / r.sq())).cap(.5, INF); dead |= g.lo > 1; g = g.cap(.5, 1.)
    cp = Sig / (2 * r * b * e)
    v1 = (Sig / (2 * r * e) - x * e * (1 - g / 2)) / b
    dead |= v1.lo > .70711
    vlo = np.maximum(v1.lo, np.where(x.hi < 1, (I(.5) - x * (1 - Z) / 4).lo, -INF))
    v = I(vlo, np.maximum(v1.hi, vlo)); vm = (1 - g).sqrt().hi; dead |= vlo > vm; v = v.cap(-vm, vm)
    h2 = 1 - g - v.sq(); dead |= h2.hi < 0
    small = c_small
    mid = lambda i: .5 * (i.lo + i.hi)
    c = dict(sg=sg, r=r, x=x, k=k, e=e, b=b, Sig=Sig, Q=Q, g=g, v=v, Z=Z, kh=kh, cp=cp)
    return c, dead, mid
c_small = True
def lamsel(small, k, x, r, e):
    k = k[:, None, None]; x = x[:, None, None]; r = r[:, None, None]; e = e[:, None, None]
    if small: L = np.concatenate([[0], np.geomspace(.02, 60, 24)])[None, None]
    else: L = (np.linspace(0, .985, 40) ** 2)[None, None]
    def f(nmax):
        ro = np.sqrt(1 - nmax ** 2)[..., None]
        lam = np.minimum(k * L, 5) if small else L
        E1 = ((k + lam) - ro * np.sqrt(1 + k) * np.sqrt(np.maximum(lam * (2 * k + lam * (1 - k)),0))) / (e * (1 - lam))
        d = x * (1 - lam) * (1 - k); BD = E1 / (1 - d / (2 * r)) + d / ((2 * r - d) * e)
        BD = np.where(lam > .97, INF, BD) if small else BD
        j = BD.argmin(-1); l = np.broadcast_to(L, BD.shape[:-1] + L.shape[-1:])
        l = np.take_along_axis(l, j[..., None], -1)[..., 0]
        return (l, None) if small else (None, l)
    return f
def eval1(B, small):
    c, dead, mid = chart1(B); c['small'] = small
    c['lam'] = lamsel(small, c['k'].hi, mid(c['x']), mid(c['r']), mid(c['e']))
    return (dead,) + bound(c)
E
cat > work/t4.py <<'E'
import sys; sys.path.insert(0,'work')
import core, numpy as np, mpmath as mp
from core import *
from t1 import src
from t3 import Plb3
print('FS',FS.lo,FS.hi-FS.lo, 'dPsi sum',dPsi.lo.sum())
rng=np.random.default_rng(3)
p=I(10**rng.uniform(-6,3,200)); a=atan_(p); print('atan ok',all(a.lo[i]<=mp.atan(mp.mpf(float(p.lo[i])))<=a.hi[i] for i in range(200)), (a.hi-a.lo).max())
for x0 in [1e-6,1e-3,.01,.05,.1,.3,.5,1,2,3]:
    n=200000; sg=np.full(n,x0**.5); z=rng.uniform(0,1,n); s=rng.uniform(0,1,n); s[::3]=1-rng.uniform(0,1,len(s[::3]))**2*.2; ze=rng.uniform(0,1,n)**3
    q=2/(1+z*z); S=src(sg**2,sg*z*s,q,ze); i=S['ok']; S={k:v[i][:1500] for k,v in S.items()}
    B=np.stack([sg,sg,z,z,s,s,ze,ze],1)[i][:1500]
    f,X,Y,g=Plb3(S)
    for small in (True,False):
        dead,lb,fa,Xs,Ys=eval1(B,small)
        j=lb.argmin();print(x0,small,'dead',dead.sum(),'min lb/sig %.4f float %.4f'%(lb.min(),(g/x0**.5).min()),'viol',(lb>g/x0**.5+1e-6).sum(),'at z %.3f s %.3f ze %.3f'%(z[i][j],s[i][j],ze[i][j]),'F %.4f/%.4f X %.4f/%.4f Y %.4f/%.4f'%(fa[j],(f[j]-FS.lo)/x0**.5,Xs[j],X[j]/x0**.5,Ys[j],Y[j]/x0**.5))
E
python3 work/t4.py 2>&1 | tail -30
````

### TOOL RESULT  2026-12-27T12:59:20

````
[ 0.00000000e+00  0.00000000e+00 -2.08166817e-17 -2.08166817e-17
 -2.77555756e-17]
0.0
FS 0.039646758126784545 1.3530843112619095e-15 dPsi sum 1.5707963267948541
atan ok True 8.881784197001252e-15
Traceback (most recent call last):
  File "/WORK/PC-9010605/work/t4.py", line 15, in <module>
    dead,lb,fa,Xs,Ys=eval1(B,small)
                     ^^^^^^^^^^^^^^
  File "/WORK/PC-9010605/work/core.py", line 196, in eval1
    return (dead,) + bound(c)
                     ^^^^^^^^
  File "/WORK/PC-9010605/work/core.py", line 99, in bound
    rho = (1 - n_.sq()).sqrt().cap(0., 1.); tau = n_.sq() / (rho * (1 + rho))
                                                  ~~~~~~~~^~~~~~~~~~~~~~~~~~~
  File "/WORK/PC-9010605/work/core.py", line 27, in __truediv__
    if not np.all(o.lo >= 0): raise ValueError('division by an interval that is not >= 0')
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: division by an interval that is not >= 0
````

### TOOL CALL Bash  2026-12-27T12:59:28

````
command:
cd /WORK/PC-9010605; python3 - <<'E'
s=open('work/core.py').read()
s=s.replace("o = mk(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))","o = mk(o); l = dn(s.lo + o.lo); return I(np.where((s.lo >= 0) & (o.lo >= 0), np.maximum(l, 0.), l), up(s.hi + o.hi))")
s=s.replace("return I(dn(np.minimum(np.minimum(a, b), np.minimum(c, d))), up(","l = dn(np.minimum(np.minimum(a, b), np.minimum(c, d)))\n        return I(np.where((s.lo >= 0) & (o.lo >= 0), np.maximum(l, 0.), l), up(")
s=s.replace("""        return I(dn(lo), up(hi))
    def __rtruediv""","""        l = dn(lo); return I(np.where(s.lo >= 0, np.maximum(l, 0.), l), up(hi))
    def __rtruediv""")
open('work/core.py','w').write(s)
E
python3 work/t4.py 2>&1 | tail -21
````

### TOOL RESULT  2026-12-27T12:59:30

````
atan ok True 8.881784197001252e-15
1e-06 True dead 0 min lb/sig 0.0619 float 0.0780 viol 0 at z 0.010 s 0.795 ze 0.000 F 0.0017/0.0017 X 0.0611/0.0770 Y 0.0008/0.0007
1e-06 False dead 0 min lb/sig 0.0612 float 0.0780 viol 0 at z 0.010 s 0.795 ze 0.000 F 0.0017/0.0017 X 0.0611/0.0770 Y 0.0016/0.0007
0.001 True dead 0 min lb/sig 0.0574 float 0.0754 viol 0 at z 0.100 s 0.943 ze 0.000 F 0.0042/0.0042 X 0.0634/0.0798 Y 0.0102/0.0086
0.001 False dead 0 min lb/sig 0.0573 float 0.0754 viol 0 at z 0.100 s 0.943 ze 0.000 F 0.0042/0.0042 X 0.0634/0.0798 Y 0.0103/0.0086
0.01 True dead 0 min lb/sig 0.0498 float 0.0714 viol 0 at z 0.312 s 0.977 ze 0.000 F 0.0127/0.0127 X 0.0683/0.0856 Y 0.0312/0.0269
0.01 False dead 0 min lb/sig 0.0498 float 0.0714 viol 0 at z 0.312 s 0.977 ze 0.000 F 0.0127/0.0127 X 0.0683/0.0856 Y 0.0312/0.0269
0.05 True dead 0 min lb/sig 0.0462 float 0.0699 viol 0 at z 0.568 s 0.932 ze 0.000 F 0.0183/0.0183 X 0.0772/0.0961 Y 0.0493/0.0438
0.05 False dead 0 min lb/sig 0.0463 float 0.0699 viol 0 at z 0.568 s 0.932 ze 0.000 F 0.0183/0.0183 X 0.0772/0.0961 Y 0.0492/0.0438
0.1 True dead 0 min lb/sig 0.0490 float 0.0738 viol 0 at z 0.595 s 0.884 ze 0.000 F 0.0132/0.0132 X 0.0836/0.1038 Y 0.0478/0.0425
0.1 False dead 0 min lb/sig 0.0491 float 0.0738 viol 0 at z 0.595 s 0.884 ze 0.000 F 0.0132/0.0132 X 0.0836/0.1038 Y 0.0477/0.0425
0.3 True dead 0 min lb/sig 0.0615 float 0.0891 viol 0 at z 0.638 s 0.727 ze 0.000 F 0.0073/0.0073 X 0.0968/0.1200 Y 0.0427/0.0376
0.3 False dead 0 min lb/sig 0.0615 float 0.0891 viol 0 at z 0.638 s 0.727 ze 0.000 F 0.0073/0.0073 X 0.0968/0.1200 Y 0.0426/0.0376
0.5 True dead 0 min lb/sig 0.0696 float 0.0975 viol 0 at z 0.598 s 0.609 ze 0.002 F 0.0012/0.0012 X 0.1040/0.1292 Y 0.0356/0.0307
0.5 False dead 0 min lb/sig 0.0696 float 0.0975 viol 0 at z 0.598 s 0.609 ze 0.002 F 0.0012/0.0012 X 0.1040/0.1292 Y 0.0355/0.0307
1 True dead 0 min lb/sig 0.0712 float 0.1063 viol 0 at z 0.672 s 0.461 ze 0.012 F 0.0034/0.0034 X 0.1043/0.1343 Y 0.0365/0.0315
1 False dead 0 min lb/sig 0.0712 float 0.1063 viol 0 at z 0.672 s 0.461 ze 0.012 F 0.0034/0.0034 X 0.1043/0.1343 Y 0.0365/0.0315
2 True dead 0 min lb/sig 0.0552 float 0.0983 viol 0 at z 0.691 s 0.304 ze 0.000 F 0.0010/0.0010 X 0.0931/0.1297 Y 0.0389/0.0323
2 False dead 0 min lb/sig 0.0553 float 0.0983 viol 0 at z 0.691 s 0.304 ze 0.000 F 0.0010/0.0010 X 0.0931/0.1297 Y 0.0388/0.0323
3 True dead 0 min lb/sig 0.0250 float 0.0674 viol 0 at z 0.605 s 0.105 ze 0.820 F 0.0011/0.0011 X 0.0775/0.1127 Y 0.0535/0.0442
3 False dead 0 min lb/sig 0.0251 float 0.0674 viol 0 at z 0.626 s 0.153 ze 0.784 F 0.0053/0.0053 X 0.0754/0.1088 Y 0.0556/0.0467
````

### TOOL CALL Bash  2026-12-27T12:59:43

````
command:
cd /WORK/PC-9010605; cat > work/search1.py <<'E'
import sys,time; sys.path.insert(0,'work')
import numpy as np, core
from core import eval1
def evalb(B,small,target,ch=1000):
    dead=np.zeros(len(B),bool); lb=np.full(len(B),-np.inf)
    for i in range(0,len(B),ch):
        b=B[i:i+ch]; c,d,_=core.chart1(b); dead[i:i+ch]=d
        k=np.nonzero(~d)[0]
        if len(k): lb[i+k]=np.nan_to_num(eval1(b[k],small)[1],nan=-np.inf)
    return dead,lb
def split(B,j):
    m=.5*(B[:,2*j]+B[:,2*j+1]); a=B.copy(); b=B.copy(); a[:,2*j+1]=m; b[:,2*j]=m; return a,b
def run(root,small,target,maxn=400000,verbose=True):
    B=np.array([root],float); nev=0; acc=0; dd=0; dep=0; leaves=[]
    while len(B):
        dead,lb=evalb(B,small,target); nev+=len(B)
        ok=lb>target; acc+=ok.sum(); dd+=dead.sum(); leaves.append(B[ok|dead]); R=B[~ok&~dead]; 
        if verbose: print(dep,len(B),'acc',ok.sum(),'dead',dead.sum(),'left',len(R),'worst',np.nanmin(np.where(dead,np.inf,lb)),flush=True)
        if len(R)==0: break
        if len(R)>maxn or dep>45: print('FAIL',R[:3]); return None
        sc=[]
        for j in range(4):
            a,b=split(R,j); da,la=evalb(a,small,target); db,lb_=evalb(b,small,target)
            la=np.where(da,target+.02,np.clip(la,-50,target+.01)); lb_=np.where(db,target+.02,np.clip(lb_,-50,target+.01)); sc.append(la+lb_+1e-9*0)
        sc=np.array(sc); w=np.array([(R[:,2*j+1]-R[:,2*j])/(root[2*j+1]-root[2*j]) for j in range(4)])
        j=(sc+1e-3*w).argmax(0); nx=[]
        # when nothing helps split the relatively widest side
        flat=sc.max(0)-2*np.clip(lb[~ok&~dead],-50,None)<1e-3; j=np.where(flat,w.argmax(0),j)
        for q in range(4):
            a,b=split(R[j==q],q); nx+= [a,b]
        B=np.concatenate(nx); dep+=1
    return acc,dd,nev
if __name__=="__main__":
    t=time.time(); lo,hi,small,tg=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3]=='1',float(sys.argv[4])
    print(run([lo,hi,0,1,0,1,0,1],small,tg),time.time()-t)
E
for a in "0 .01 1" ".1 .12 1" ".5 .55 1" "1 1.1 0" "1.4 1.5 0"; do echo "== $a"; OMP_NUM_THREADS=1 timeout 300 python3 work/search1.py $a 0.02 | tail -4; done
````

### TOOL RESULT  2026-12-27T13:00:35

````
== 0 .01 1
5 2 acc 1 dead 0 left 1 worst -0.014116621070552499
6 2 acc 1 dead 0 left 1 worst 0.007680390732575911
7 2 acc 2 dead 0 left 0 worst 0.030032335239174583
(np.int64(6), np.int64(2), 15) 0.5626263618469238
== .1 .12 1
11 14 acc 9 dead 0 left 5 worst 0.007729322970722609
12 10 acc 5 dead 0 left 5 worst 0.015385658185022617
13 10 acc 10 dead 0 left 0 worst 0.023886334819675527
(np.int64(43), np.int64(5), 95) 1.06709885597229
== .5 .55 1
17 178 acc 118 dead 9 left 51 worst 0.00832939078293493
18 102 acc 89 dead 11 left 2 worst 0.019036903212448286
19 4 acc 4 dead 0 left 0 worst 0.025691997774404726
(np.int64(827), np.int64(220), 2093) 1.9370567798614502
== 1 1.1 0
20 1546 acc 1051 dead 272 left 223 worst 0.008893967415680491
21 446 acc 257 dead 188 left 1 worst 0.0185461553503812
22 2 acc 0 dead 2 left 0 worst inf
(np.int64(6799), np.int64(2614), 18825) 5.384963274002075
== 1.4 1.5 0
27 6374 acc 4607 dead 1159 left 608 worst 0.010849208694916066
28 1216 acc 720 dead 484 left 12 worst 0.017120545917747056
29 24 acc 0 dead 24 left 0 worst inf
(np.int64(74287), np.int64(19916), 188405) 42.781134605407715
````

### TOOL CALL Bash  2026-12-27T13:01:02

````
command:
cd /WORK/PC-9010605; echo "- 13:5x core.py interval version works: chart1 [0,.01] closes with 8 boxes, chart1 good to sigma~1 (boxes grow after). Now chart2 (sigma,t,p,v) for sigma>=1." >> notes.md; date -u
cat >> work/core.py <<'E'
def chart2(B):
    """boxes in sigma, t, p, v: a=2t/(1+t^2), kappa=(1-t^2)/(1+t^2), sin(theta)=2p/(1+p^2)"""
    sg, t, p, v = (I(B[:, 2 * i], B[:, 2 * i + 1]) for i in range(4))
    x = sg.sq(); r = 1 + x
    one = lambda q: I(q.lo, q.hi)
    TL, TH = thin(t.lo), thin(t.hi); PL, PH = thin(p.lo), thin(p.hi)
    a = I((2 * TL / (1 + TL.sq())).lo, (2 * TH / (1 + TH.sq())).hi).cap(0., 1.)
    kap = I(((1 - TH.sq()) / (1 + TH.sq())).lo, ((1 - TL.sq()) / (1 + TL.sq())).hi).cap(0., 1.)
    sn = I((2 * PL / (1 + PL.sq())).lo, (2 * PH / (1 + PH.sq())).hi).cap(0., 1.)
    ct = I(((1 - PH.sq()) / (1 + PH.sq())).lo, ((1 - PL.sq()) / (1 + PL.sq())).hi).cap(0., 1.)
    dead = kap.lo >= x.hi
    k = I((thin(kap.lo) / thin(x.hi)).lo, (thin(kap.hi) / thin(x.lo)).hi).cap(0., 1.)
    k = I(np.minimum(k.lo, 1 - 1e-6), np.minimum(k.hi, 1 - 1e-6))
    e2 = 1 - k.sq(); e = e2.sqrt(); S = x * e
    b = a * sn; az = (a * ct).sq(); Sig = r.sq() + az
    g = 2 + 2 * b * v / S - Sig / (r * x * e2)
    dead = dead | (g.hi < .5) | (g.lo > 1); g = g.cap(.5, 1.)
    dead |= (1 - g - v.sq()).hi < 0
    Q = g * (r.sq() / Sig); dead |= (Q.hi < .5) | (Q.lo > 1); Q = Q.cap(.5, 1.)
    dead |= ((x / r) * (2 * Q - 1) - k.sq() / e2 - (x * e * Q / r).sq()).hi < 0
    cp = Sig / (2 * r * b * e)
    return dict(sg=sg, r=r, x=x, k=k, e=e, b=b, Sig=Sig, Q=Q, g=g, v=v, cp=cp), dead, None
def eval2(B, small=False):
    c, dead, _ = chart2(B); c['small'] = False; m = lambda i: .5 * (i.lo + i.hi)
    c['lam'] = lamsel(False, c['k'].hi, m(c['x']), m(c['r']), m(c['e']))
    return (dead,) + bound(c)
E
sed -i 's/^from core import eval1/from core import eval1,eval2/; s/def evalb(B,small,target,ch=1000):/def evalb(B,small,target,ch=1000):\n    ch1=core.chart2 if small==2 else core.chart1; ev=eval2 if small==2 else eval1/; s/core.chart1(b)/ch1(b)/; s/eval1(b\[k\],small)/ev(b[k],small)/; s/sys.argv\[3\]==.1./int(sys.argv[3])/; s/\[lo,hi,0,1,0,1,0,1\]/[lo,hi,0,1,0,1]+([-.7072,.7072] if small==2 else [0,1])/' work/search1.py
python3 - <<'E'
import sys; sys.path.insert(0,'work')
import core,numpy as np
from t1 import src; from t3 import Plb3
rng=np.random.default_rng(5)
for x0 in [.5,1,2,4,6,8,12,23]:
    n=400000;t=rng.uniform(0,1,n);p=rng.uniform(0,1,n);v=rng.uniform(-.7,.7,n);sg=np.full(n,x0**.5)
    B=np.stack([sg,sg,t,t,p,p,v,v],1);c,d,_=core.chart2(B);B=B[~d][:3000];d,lb,fa,X,Y=core.eval2(B);j=lb.argmin();print(x0,len(B),lb.min(),lb.min()*x0**.5,B[j,::2],fa[j],X[j],Y[j])
    # compare q
    c,_,_=core.chart2(B[:3]);a=2*B[:3,2]/(1+B[:3,2]**2);k=c['k'].lo;S=src(np.full(3,x0),k,1/c['Q'].lo,1-(2*B[:3,4]/(1+B[:3,4]**2))**2);print(S['v']-B[:3,6],S['ok'])
E
for a in ".7 .75 2" "1 1.1 2" "2 2.1 2" "3 3.1 2"; do (OMP_NUM_THREADS=1 timeout 100 python3 work/search1.py $a 0.01 > work/s_${a// /_}.log 2>&1 )& done; wait; tail -n 2 work/s_*
````

### TOOL RESULT  2026-12-27T13:02:46

````
Sun Dec 27 13:01:02 UTC 2026
[ 0.00000000e+00  0.00000000e+00 -2.08166817e-17 -2.08166817e-17
 -2.77555756e-17]
0.0
0.5 537 0.0702651125959635 0.049684937597442094 [0.70710678 0.86030479 0.95025151 0.49039126] 0.007404670906766471 0.10348205344489285 0.040621611755695786
[-2.99760217e-15 -2.83106871e-15 -3.05311332e-15] [ True  True  True]
1 2617 0.07149654704391827 0.07149654704391827 [1.         0.75075115 0.93362526 0.43647976] -0.001520106455126236 0.1055717031955315 0.03255504969648696
[-3.60822483e-15 -3.21964677e-15 -3.66373598e-15] [ True  True  True]
2 3000 0.055305974187148596 0.07821445877572186 [1.41421356 0.55473881 0.58338513 0.48751101] 0.003412753714440828 0.09210100134733307 0.04020778087462528
[-6.55031585e-15 -8.99280650e-15 -7.21644966e-15] [ True  True  True]
4 3000 0.008161732428131818 0.016323464856263636 [2.         0.92255776 0.1234651  0.1283073 ] -0.014647815955089023 0.07934901509486843 0.056539466711647564
[-3.14748227e-14 -1.07691633e-14 -1.17406085e-14] [ True  True  True]
6 3000 -0.025096088103831557 -0.06147261039431833 [ 2.44948974  0.07295345  0.70899455 -0.46000728] -0.03349373554077071 0.05767455718060517 0.04927690974366601
[-3.92116895e-13 -4.18554080e-14 -2.71171974e-14] [ True  True  True]
8 3000 -0.008107354822635563 -0.022931062290284264 [ 2.82842712  0.17917973  0.26201061 -0.39645708] -0.026916914153874375 0.0515741174649457 0.032764558133706885
[-4.88498131e-14 -1.04971587e-13 -2.41473508e-14] [ True  True  True]
12 3000 0.00427318999577543 0.014802764366156162 [ 3.46410162  0.11583632  0.6197292  -0.31792479] -0.019854120204695777 0.04354650539484196 0.019419195194370745
[-4.93646790e-13 -3.82263665e-14 -3.06143999e-14] [ True  True  True]
23 3000 0.00756113560634251 0.03626193249293964 [ 4.79583152  0.00981698  0.45149639 -0.20542182] -0.012166668090549703 0.03279463882789759 0.013066835131005372
[-2.26596519e-13 -1.51961776e-13 -7.27196081e-14] [ True  True  True]
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 work/search1.py $a 0.01 > work/s_${a// /_}.log 2>&1 )
[2]   Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 work/search1.py $a 0.01 > work/s_${a// /_}.log 2>&1 )
[3]-  Exit 124                ( OMP_NUM_THREADS=1 timeout 100 python3 work/search1.py $a 0.01 > work/s_${a// /_}.log 2>&1 )
[4]+  Exit 124                ( OMP_NUM_THREADS=1 timeout 100 python3 work/search1.py $a 0.01 > work/s_${a// /_}.log 2>&1 )
==> work/s_.7_.75_2.log <==
28 1810 acc 230 dead 1580 left 0 worst 0.01287093112285785
(np.int64(45068), np.int64(56892), 203919) 39.56538152694702

==> work/s_1_1.1_2.log <==
29 4 acc 0 dead 4 left 0 worst inf
(np.int64(98105), np.int64(168366), 532941) 93.83946776390076

==> work/s_2_2.1_2.log <==
17 84304 acc 2565 dead 7838 left 73901 worst -0.23338203343305144
18 147802 acc 4703 dead 16478 left 126621 worst -0.21197342799282207

==> work/s_3_3.1_2.log <==
19 110806 acc 6758 dead 1378 left 102670 worst -0.018129427500053728
20 205340 acc 10808 dead 2333 left 192199 worst -0.017671868222474935
````

### TOOL CALL Bash  2026-12-27T13:03:14

````
command:
cd /WORK/PC-9010605; sed -i 's/^- 13:5x/- 13:01 UTC/; s/^## 13:2x/## 12:58 UTC/' notes.md
cat > work/t5.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np, core
np.seterr(all='ignore')
rng=np.random.default_rng(5); Ps=.5396467581267852
def P2(S,k,x,b,Sig,g,N=60):
    r=1+x;e=S/x;nn=np.linspace(0,1,N+1)
    h=lambda n:n/np.sqrt(g[:,None]+(1-g[:,None])*n*n)
    n=nn[None,:]; rho=np.sqrt(1-n*n); tau=n*n/(rho*(1+rho))
    E=lambda q:q[:,None]
    d=E(S*S/x)*tau*(1+np.sqrt(1+2*E(r*x/(S*S))/tau)); d[:,0]=0
    thr=rho/E(e)*E(r)/(E(r)+d)*E(Sig/(2*r))
    out=(E(S)-E(b)*rho>thr)   # all azimuths escape
    lam=(np.linspace(0,.985,60)**2)[None,None]
    K=k[:,None,None];R=r[:,None,None];X=x[:,None,None];Ee=e[:,None,None]
    f=np.sqrt(lam*(1-K)*(2*K+lam*(1-K)));dd=X*(1-lam)*(1-K)
    B=(2*R*X*(Ee-rho[...,None]*f)/(dd*(2*R-dd))).min(-1)
    inn=(E(S)-E(b)*rho>B*E(Sig/(2*r)))
    H=h(n);dH=np.diff(H,axis=1)
    o=(out[:,1:]&out[:,:-1])*dH; i=(inn[:,1:]&inn[:,:-1])*dH
    return .5*o.sum(1),.5*i.sum(1)
for x0 in [1,1.5,2,2.5,3,3.5,4,5,6,8,12,23]:
    n=600000;t=rng.uniform(0,1,n);p=rng.uniform(0,1,n);v=rng.uniform(-.7,.7,n);sg=np.full(n,x0**.5)
    B=np.stack([sg,sg,t,t,p,p,v,v],1);c,d,_=core.chart2(B);j=np.nonzero(~d)[0][:4000];c={k:(q.lo[j]) for k,q in c.items()}
    o,i=P2(c['x']*c['e'],c['k'],c['x'],c['b'],c['Sig'],c['g']);P=o+i;m=P.argmin();print(x0,len(j),'P2 min %.4f gap %.4f'%(P[m],P[m]-Ps),'o %.3f i %.3f'%(o[m],i[m]),'b %.3f g %.3f v %.3f k %.3f'%(c['b'][m],c['g'][m],c['v'][m],c['k'][m]), 'gmin/max',c['g'].min().round(3),c['g'].max().round(3))
E
python3 work/t5.py
````

### TOOL RESULT  2026-12-27T13:03:25

````
1 4000 P2 min 0.0830 gap -0.4567 o 0.083 i 0.000 b 0.984 g 0.624 v 0.341 k 0.162 gmin/max 0.588 0.827
1.5 4000 P2 min 0.1784 gap -0.3612 o 0.178 i 0.000 b 0.990 g 0.615 v 0.217 k 0.013 gmin/max 0.615 0.848
2 4000 P2 min 0.2880 gap -0.2516 o 0.288 i 0.000 b 0.993 g 0.637 v 0.141 k 0.002 gmin/max 0.637 0.865
2.5 4000 P2 min 0.3976 gap -0.1420 o 0.398 i 0.000 b 0.991 g 0.653 v 0.069 k 0.004 gmin/max 0.653 0.875
3 4000 P2 min 0.5000 gap -0.0396 o 0.500 i 0.000 b 0.964 g 0.755 v 0.148 k 0.054 gmin/max 0.669 0.888
3.5 4000 P2 min 0.5616 gap 0.0219 o 0.500 i 0.062 b 0.998 g 0.896 v 0.319 k 0.000 gmin/max 0.681 0.896
4 4000 P2 min 0.6225 gap 0.0829 o 0.500 i 0.123 b 0.993 g 0.901 v 0.307 k 0.029 gmin/max 0.692 0.901
5 4000 P2 min 0.7107 gap 0.1710 o 0.500 i 0.211 b 1.000 g 0.882 v 0.206 k 0.004 gmin/max 0.713 0.915
6 4000 P2 min 0.7747 gap 0.2351 o 0.500 i 0.275 b 0.967 g 0.919 v 0.272 k 0.017 gmin/max 0.728 0.919
8 4000 P2 min 0.8476 gap 0.3080 o 0.500 i 0.348 b 0.993 g 0.936 v 0.248 k 0.013 gmin/max 0.752 0.936
12 4000 P2 min 0.9198 gap 0.3801 o 0.500 i 0.420 b 0.989 g 0.952 v 0.214 k 0.002 gmin/max 0.855 0.952
23 4000 P2 min 0.9675 gap 0.4279 o 0.500 i 0.468 b 0.991 g 0.971 v 0.169 k 0.001 gmin/max 0.934 0.971
````

### TOOL CALL Bash  2026-12-27T13:04:05

````
command:
cd /WORK/PC-9010605; cat >> notes.md <<'E'
## 13:08 Large-x simplification (float tested)
Radial marginal: P(|n_r|<n) = H(n)=n/sqrt(g+(1-g)n^2), g=1-beta^2=Sig/W^2. Conditional azimuth law given n: if v>=0, frac{cos(alpha)>z} >= arccos(z)/pi for z<=0
(unimodality + symmetrisation), >= (arccos z/pi)(1-beta^2rho^2)^{3/2} for z>0. If v<0: lost <= (psi'/pi)(1+A)^{1.5}/(1-A)^{.5}, A=rho beta.
=> P >= sum_cells dH/2 (frac_out+frac_in): v eliminated. Works for x>=3.5 even with full-azimuth rays only (t5.py). Test t6.py for smaller x.
chart1 (sig,z,s,zeta) closes: [0,.01] 8 boxes; sigma [1.4,1.5] 74k boxes. chart2 (v as var) is worse.
E
cat > work/t6.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np, core
np.seterr(all='ignore')
rng=np.random.default_rng(5); Ps=.5396467581267852
def P3(S,k,x,b,Sig,g,vneg,N=60):
    r=1+x;e=S/x;nn=np.linspace(0,1,N+1);E=lambda q:q[:,None]
    H=nn/np.sqrt(E(g)+(1-E(g))*nn*nn);dH=np.diff(H,axis=1)
    n=.5*(nn[1:]+nn[:-1])[None,:]; rho=np.sqrt(1-n*n); tau=n*n/(rho*(1+rho))
    d=E(S*S/x)*tau*(1+np.sqrt(1+2*E(r*x/(S*S))/tau))
    To=rho/E(e)*E(r)/(E(r)+d)*E(Sig/(2*r))
    lam=(np.linspace(0,.985,60)**2)[None,None]
    K=k[:,None,None];R=r[:,None,None];X=x[:,None,None];Ee=e[:,None,None]
    f=np.sqrt(lam*(1-K)*(2*K+lam*(1-K)));dd=X*(1-lam)*(1-K)
    B=(2*R*X*(Ee-rho[...,None]*f)/(dd*(2*R-dd))).min(-1)
    Ti=B*E(Sig/(2*r)); tot=0
    A=rho*np.sqrt(1-E(g))
    for T in (To,Ti):
        z=np.clip((T-E(S))/(E(b)*rho),-1,1); th=np.arccos(z)/np.pi
        good=np.where(z<=0,th,th*(1-A*A)**1.5)
        bad=1-np.minimum(1,(1-th)*(1+A)**1.5/(1-A)**.5)
        tot=tot+.5*((np.where(E(vneg),bad,good))*dH).sum(1)
    return tot
if __name__=="__main__":
  for x0 in [.3,.5,.7,1,1.25,1.5,2,2.5,3,3.25,3.5,4,5]:
    n=600000;t=rng.uniform(0,1,n);p=rng.uniform(0,1,n);v=rng.uniform(-.7,.7,n);sg=np.full(n,x0**.5)
    B=np.stack([sg,sg,t,t,p,p,v,v],1);c,d,_=core.chart2(B);j=np.nonzero(~d)[0][:3000];c={k:(q.lo[j]) for k,q in c.items()}
    P=P3(c['x']*c['e'],c['k'],c['x'],c['b'],c['Sig'],c['g'],c['v']<0);m=P.argmin();print(x0,len(j),'P3 min %.4f gap %.4f'%(P[m],P[m]-Ps),'b %.3f g %.3f v %.3f k %.3f'%(c['b'][m],c['g'][m],c['v'][m],c['k'][m]),'vmin',c['v'].min().round(3))
E
python3 work/t6.py
````

### TOOL RESULT  2026-12-27T13:04:16

````
0.3 225 P3 min 0.2115 gap -0.3281 b 0.902 g 0.596 v 0.567 k 0.031 vmin 0.434
0.5 857 P3 min 0.2652 gap -0.2744 b 0.879 g 0.612 v 0.547 k 0.048 vmin 0.388
0.7 1834 P3 min 0.3177 gap -0.2219 b 0.812 g 0.646 v 0.592 k 0.089 vmin 0.35
1 3000 P3 min 0.4053 gap -0.1344 b 0.803 g 0.683 v 0.562 k 0.181 vmin 0.296
1.25 3000 P3 min 0.4646 gap -0.0751 b 0.899 g 0.746 v 0.504 k 0.321 vmin 0.252
1.5 3000 P3 min 0.5154 gap -0.0243 b 0.872 g 0.746 v 0.490 k 0.315 vmin 0.211
2 3000 P3 min 0.6050 gap 0.0653 b 0.766 g 0.742 v 0.493 k 0.292 vmin 0.138
2.5 3000 P3 min 0.6765 gap 0.1368 b 0.687 g 0.750 v 0.486 k 0.290 vmin 0.07
3 3000 P3 min 0.7360 gap 0.1964 b 0.569 g 0.754 v 0.495 k 0.274 vmin 0.003
3.25 3000 P3 min 0.6102 gap 0.0706 b 1.000 g 0.674 v -0.030 k 0.006 vmin -0.03
3.5 3000 P3 min 0.6505 gap 0.1109 b 0.996 g 0.682 v -0.055 k 0.026 vmin -0.056
4 3000 P3 min 0.7202 gap 0.1806 b 0.996 g 0.695 v -0.108 k 0.023 vmin -0.113
5 3000 P3 min 0.8149 gap 0.2752 b 0.970 g 0.715 v -0.211 k 0.048 vmin -0.503
````

### TOOL CALL Bash  2026-12-27T13:05:03

````
command:
cd /WORK/PC-9010605; python3 - <<'E'
s=open('work/core.py').read()
s=s.replace("np.where(x.hi < 1, (I(.5) - x * (1 - Z) / 4).lo, -INF))","np.where((I(.5) - x * (1 - Z) / 4).lo >= 0, (I(.5) - x * (1 - Z) / 4).lo, -INF))")
s=s.replace("ell, lam0 = c['lam'](nmax)","ell, lam0 = lamsel(c['small'], *c['mids'])(nmax)")
s=s.replace("    c['lam'] = lamsel(small, c['k'].hi, mid(c['x']), mid(c['r']), mid(c['e']))\n","    c['mids'] = (c['k'].hi, mid(c['x']), mid(c['r']), mid(c['e']))\n")
s+='''
NB = 32
nb = np.linspace(0, 1, NB + 1); nb_ = I(nb[:-1], nb[1:]); nbH = thin(nb[1:])
rhoB = (1 - nb_.sq()).sqrt().cap(0., 1.); tauB = thin((thin(nb[:-1]).sq() / (thin(rhoB.hi) * (1 + thin(rhoB.hi)))).lo)
def asin_over_pi(z):
    """enclosure of arcsin(z)/pi for floats -1<=z<=1 (upper end wanted)"""
    m = np.abs(z); p = thin(m) / (1 - thin(m).sq()).cap(0., 1.).sqrt()
    P = I(np.minimum(p.lo, 1e6), np.minimum(p.hi, 1e6))
    t = atan_(P) / PI
    hi = np.where(p.hi >= 1e6, .5, np.minimum(t.hi, .5))
    return np.where(z >= 0, hi, -t.lo)
def boundB(c):
    """lower bound of P - P_* from the radial marginal"""
    r_, x_, k_, e_, b_, Sig_, g_, v_ = (c[i].ex() for i in ('r', 'x', 'k', 'e', 'b', 'Sig', 'g', 'v'))
    S_ = x_ * e_
    q = e_.sq() * x_ * tauB; ds = q + (q * (q + 2 * r_)).sqrt()
    To = rhoB / e_ * r_ / (r_ + ds)
    lam = thin(lamsel(False, *c['mids'])(np.broadcast_to(nb[1:], (len(c['x'].lo), NB)))[1])
    ro = thin(rhoB.lo)
    E1 = ((k_ + lam) - ro * (1 + k_).sqrt() * (lam * (2 * k_ + lam * (1 - k_))).sqrt()) / (e_ * (1 - lam))
    d = x_ * (1 - lam) * (1 - k_)
    Ti = (E1 + 1 / e_) / (1 - d / (2 * r_))
    A2 = rhoB.sq() * (1 - g_); A2 = A2.cap(0., .5)
    c1 = (1 - A2) * (1 - A2).sqrt(); c2 = (1 + A2.sqrt()).sq() / (1 - A2).sqrt()
    gl, gh = thin(g_.lo), thin(g_.hi)
    den = lambda G: (G / ((G + (1 - G) * nbH.sq()) * (G + (1 - G) * nbH.sq()).sqrt())).lo
    w = thin(dn(np.minimum(den(gl), den(gh)) / NB)) if NB in (16, 32, 64) else None
    pos = v_.lo >= 0; tot = 0.
    for T in (To, Ti):
        z = (T * Sig_ / (2 * r_) - S_) / (b_ * rhoB); z = np.clip(z.hi, -1., 1.)
        as_ = thin(asin_over_pi(z)); th = I(.5) - as_; no = I(.5) + as_        # arccos(z)/pi and its complement
        good = np.where(z <= 0, th.lo, (thin(np.maximum(th.lo, 0)) * c1).lo)
        bad = np.maximum((1 - no * c2).lo, 0)
        f = thin(np.maximum(np.where(pos, good, bad), 0.))
        m = np.maximum((f * w / 2).lo, 0.); s = np.zeros(m.shape[0])
        for j in range(NB): s = dn(s + m[:, j])
        tot = dn(tot + s)
    return dn(dn(tot - .5) - FS.hi)
def evalB(B):
    c, dead, mid = chart1(B); c['mids'] = (c['k'].hi, mid(c['x']), mid(c['r']), mid(c['e']))
    return dead, boundB(c)
'''
i=s.index("def chart2"); j=s.index("NB = 32"); s=s[:i]+s[j:]
s=s.replace("def eval1(B, small):","def eval1(B, small=False):")
open('work/core.py','w').write(s)
E
cat > work/search1.py <<'E'
import sys,time; sys.path.insert(0,'work')
import numpy as np, core
# modes: 0 = decomposition with lambda=k*l, 1 = decomposition general, 2 = radial marginal
CNT=[0]
def evalb(B,mode,ch=1000):
    dead=np.zeros(len(B),bool); lb=np.full(len(B),-np.inf); CNT[0]+=len(B)
    for i in range(0,len(B),ch):
        b=B[i:i+ch]; d=core.chart1(b)[1]; dead[i:i+ch]=d; k=np.nonzero(~d)[0]
        if len(k):
            l=core.evalB(b[k])[1] if mode==2 else core.eval1(b[k],mode==0)[1]
            lb[i+k]=np.nan_to_num(l,nan=-np.inf,neginf=-1e9)
    return dead,lb
def split(B,j):
    m=.5*(B[:,2*j]+B[:,2*j+1]); a=B.copy(); b=B.copy(); a[:,2*j+1]=m; b[:,2*j]=m; return a,b
def run(root,mode,target,verbose=True):
    B=np.array([root],float); acc=0; dd=0; dep=0
    while len(B):
        dead,lb=evalb(B,mode); ok=lb>target; acc+=ok.sum(); dd+=dead.sum(); q=~ok&~dead; R=B[q]; L=lb[q]
        if verbose: print(dep,len(B),'acc',ok.sum(),'dead',dead.sum(),'left',len(R),'worst',np.min(np.where(dead,np.inf,lb)),flush=True)
        if len(R)==0: break
        sc=[]
        for j in range(4):
            a,b=split(R,j); da,la=evalb(a,mode); db,lb_=evalb(b,mode)
            sc.append(np.where(da,target+.02,np.clip(la,-50,target+.01))+np.where(db,target+.02,np.clip(lb_,-50,target+.01)))
        sc=np.array(sc); w=np.array([(R[:,2*j+1]-R[:,2*j])/(root[2*j+1]-root[2*j]) for j in range(4)])
        j=(sc+1e-3*w).argmax(0); flat=sc.max(0)-2*np.clip(L,-50,None)<1e-3; j=np.where(flat,w.argmax(0),j)
        B=np.concatenate([y for q in range(4) for y in split(R[j==q],q)]); dep+=1
    return int(acc),int(dd),CNT[0]
if __name__=="__main__":
    t=time.time(); print(run([float(sys.argv[1]),float(sys.argv[2]),0,1,0,1,0,1],int(sys.argv[3]),float(sys.argv[4])),time.time()-t)
E
cat > work/t7.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np, core
from t1 import src; from t6 import P3
rng=np.random.default_rng(3)
for x0 in [1,2,2.5,3,3.3,4,8,23]:
    n=400000; sg=np.full(n,x0**.5); z=rng.uniform(0,1,n); s=rng.uniform(0,1,n); ze=rng.uniform(0,1,n)
    S=src(sg**2,sg*z*s,2/(1+z*z),ze); i=np.nonzero(S['ok'])[0][:2000]; S={k:v[i] for k,v in S.items()}
    P=P3(S['S'],sg[i]*z[i]*s[i],S['x'],S['b'],S['Sig'],S['Sig']/S['W2'],S['v']<0)-core.FS.lo-.5
    d,l=core.evalB(np.stack([sg,sg,z,z,s,s,ze,ze],1)[i]); print(x0,len(i),d.sum(),'float',P.min(),'interval',l.min(),'maxviol',(l-P).max())
E
python3 work/t7.py | tail -8
for a in "1.45 1.5 2" "1.7 1.75 2" "2 2.1 2" "3 3.2 2" "4.5 4.8 2" "1.2 1.25 1" "1.45 1.5 1"; do (OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )& done; wait; for f in work/s_*_[12].log; do echo $f; tail -n 1 $f;done
````

### TOOL RESULT  2026-12-27T13:05:33

````
1 2000 0 float -0.13344271048928524 interval -0.14751756758335868 maxviol -0.008959483502270715
2 2000 0 float 0.0640757445713056 interval 0.050873806540665034 maxviol -0.010163736559164208
2.5 2000 0 float 0.13940815088689706 interval 0.12692193913625507 maxviol -0.010181576324332559
3 2000 0 float 0.2015631240809589 interval 0.18836704514897443 maxviol -0.009805110046241516
3.3 2000 0 float 0.08322900099382258 interval 0.06542398435493683 maxviol -0.010104869793514604
4 2000 0 float 0.1806009293379579 interval 0.15911646657035008 maxviol -0.010134055044498658
8 2000 0 float 0.3852588202942854 interval 0.3671395995471805 maxviol -0.008701368889112604
23 62 0 float 0.44918608305735264 interval 0.43780943479038553 maxviol -0.005610479709134475
[1]   Done                    ( OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )
[4]   Done                    ( OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )
[5]   Exit 1                  ( OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )
[6]-  Done                    ( OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )
[2]   Done                    ( OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )
[7]+  Done                    ( OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )
[3]+  Done                    ( OMP_NUM_THREADS=1 timeout 90 python3 work/search1.py $a 0 > "work/s_${a// /_}.log" 2>&1 )
work/s_.7_.75_2.log
(np.int64(45068), np.int64(56892), 203919) 39.56538152694702
work/s_1.2_1.25_1.log
(2993, 1178, 41701) 3.105625867843628
work/s_1.45_1.5_1.log
(12619, 3260, 158781) 8.597821474075317
work/s_1.45_1.5_2.log
(4254, 2077, 63301) 6.649594306945801
work/s_1.7_1.75_2.log
(6826, 2932, 97571) 9.99535608291626
work/s_1_1.1_2.log
(np.int64(98105), np.int64(168366), 532941) 93.83946776390076
work/s_2_2.1_2.log
(25571, 2545, 281151) 27.196240425109863
work/s_3_3.1_2.log
20 205340 acc 10808 dead 2333 left 192199 worst -0.017671868222474935
work/s_3_3.2_2.log
(3117, 1231, 43471) 4.716500282287598
work/s_4.5_4.8_2.log
ValueError: division by an interval that is not >= 0
````

### TOOL CALL Bash  2026-12-27T13:05:59

````
command:
cd /WORK/PC-9010605; cat >> notes.md <<'E'
## 13:14 UTC One chart (sig,z,s,zeta) root [0,4.8]x[0,1]^3 suffices. Modes 0/1 (decomposition, per sigma) for sigma<=~1.45, mode 2 (radial marginal) for sigma>=1.45. Target 0 closes with few 1e4 boxes per piece.
Aim: P >= P_* + 0.04 min(sqrt(r-1),1). k<=1/sqrt2 from stability. a=0 only in mode 2 (b.lo=0 allowed there).
E
python3 - <<'E'
s=open('work/core.py').read()
s=s.replace("k = (sg * kh).cap(0., 1.); dead = (sg * kh).lo >= 1\n","k = sg * kh; dead = k.lo > .70711; k = k.cap(0., .70711)      # stability gives k^2/(1-k^2) <= x/r < 1\n")
s=s.replace("dead |= kap.lo > 1; k = I(k.lo, np.minimum(k.hi, 1 - 1e-9))","dead |= kap.lo > 1")
s=s.replace("NC = 14; NP = 10; MZ = 3","import os\nNC = int(os.environ.get('NC', 14)); NP = 10; MZ = 3")
open('work/core.py','w').write(s)
E
grep -n "sg \* kh\|kap.lo > 1" work/core.py
rm work/s_*
run(){ (NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )& }
run 0 .02 0 .04 20; run .02 .1 1 .04 20; run .1 .15 1 .04 20; run .2 .25 1 .04 20; run .3 .32 1 .04 20; run .5 .52 1 .04 20; run .8 .82 1 .04 20; run 1.2 1.22 1 .04 20; run 1.5 1.52 2 .04 0; run 1.7 1.72 2 .04 0; run 2.2 2.3 2 .04 0; run 4.3 4.8 2 .04 0; wait
for f in work/s_*; do echo $f; tail -n 1 $f;done
````

### TOOL RESULT  2026-12-27T13:06:15

````
162:    k = sg * kh; dead = k.lo > .70711; k = k.cap(0., .70711)      # stability gives k^2/(1-k^2) <= x/r < 1
163:    kap = k * x; dead |= kap.lo > 1
[1]   Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[9]   Exit 1                  ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[10]   Exit 1                  ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[11]-  Exit 1                  ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[12]+  Exit 1                  ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[2]   Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[7]-  Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[3]   Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[5]   Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[6]-  Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[4]-  Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
[8]+  Done                    ( NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )
work/s_.02_.1_1_.04_20.log
(2917, 35, 29511) 3.2750487327575684
work/s_.1_.15_1_.04_20.log
(8927, 73, 89991) 6.474165201187134
work/s_.2_.25_1_.04_20.log
(23071, 3662, 267321) 15.2115478515625
work/s_.3_.32_1_.04_20.log
(7100, 1065, 81641) 5.817746877670288
work/s_.5_.52_1_.04_20.log
(3155, 513, 36671) 3.40065860748291
work/s_.8_.82_1_.04_20.log
(2181, 565, 27451) 2.8317720890045166
work/s_0_.02_0_.04_20.log
(11, 3, 131) 0.8269987106323242
work/s_1.2_1.22_1_.04_20.log
(9428, 2325, 117521) 7.5114710330963135
work/s_1.5_1.52_2_.04_0.log
ZeroDivisionError: division by zero
work/s_1.7_1.72_2_.04_0.log
ZeroDivisionError: division by zero
work/s_2.2_2.3_2_.04_0.log
ZeroDivisionError: division by zero
work/s_4.3_4.8_2_.04_0.log
ZeroDivisionError: division by zero
````

### TOOL CALL Bash  2026-12-27T13:06:20

````
command:
cd /WORK/PC-9010605; rm work/s_*
run(){ (NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )& }
run 1.3 1.32 1 .04 20; run 1.4 1.42 1 .04 20;run 1.45 1.47 2 .04 20; run 1.5 1.52 2 .04 20; run 1.6 1.62 2 .04 20; run 1.7 1.72 2 .04 20; run 1.8 1.82 2 .04 20;run 1.9 1.95 2 .04 20; run 2.2 2.3 2 .04 20;run 2.6 3 2 .04 20;  run 4.3 4.8 2 .04 20; wait 2>/dev/null
for f in work/s_*; do echo $f $(tail -n 1 $f);done
````

### TOOL RESULT  2026-12-27T13:07:09

````
work/s_1.3_1.32_1_.04_20.log (21500, 4845, 263441) 15.253403425216675
work/s_1.45_1.47_2_.04_20.log (9356, 3567, 129221) 12.52855372428894
work/s_1.4_1.42_1_.04_20.log (77235, 16702, 939361) 48.96245241165161
work/s_1.5_1.52_2_.04_20.log (3088, 1371, 44581) 4.722463607788086
work/s_1.6_1.62_2_.04_20.log (1165, 588, 17521) 2.3754541873931885
work/s_1.7_1.72_2_.04_20.log (1269, 911, 21791) 2.742316484451294
work/s_1.8_1.82_2_.04_20.log (41196, 4731, 459261) 44.12705111503601
work/s_1.9_1.95_2_.04_20.log (35523, 4284, 398061) 37.323060035705566
work/s_2.2_2.3_2_.04_20.log (9179, 1815, 109931) 11.038021087646484
work/s_2.6_3_2_.04_20.log (4722, 2551, 72721) 7.271052122116089
work/s_4.3_4.8_2_.04_20.log (19, 176, 1941) 0.6431050300598145
````

### TOOL CALL Bash  2026-12-27T13:07:27

````
command:
cd /WORK/PC-9010605; cat >> notes.md <<'E'
- v<0 smooth version: lost <= ratio*lost0, ratio=1/(1-rho|v|/(1-rho h))^2, lost0 = fraction for v=0 (same h); total mass monotone. Also keep old bound.
E
python3 - <<'E'
s=open('work/core.py').read()
a=s.index("        good = np.where(z <= 0"); b=s.index("        m = np.maximum((f * w / 2).lo, 0.)")
s=s[:a]+'''        lost0 = np.where(z <= 0, no.hi, (1 - thin(np.maximum(th.lo, 0)) * c1).hi)
        lost = np.minimum((thin(lost0) * rat).hi, (no * c2).hi); lost = np.where(vn == 0, lost0, lost)
        f = thin(np.maximum((1 - thin(lost)).lo, 0.))
'''+s[b:]
s=s.replace("    pos = v_.lo >= 0; tot = 0.\n",'''    vn = np.maximum(-v_.lo, 0.); hh = (1 - g_).sqrt()
    dd = (1 - rhoB * thin(vn) / (1 - rhoB * hh)).cap(0., 1.); rat = 1 / dd.sq(); tot = 0.
''')
open('work/core.py','w').write(s)
E
python3 work/t7.py | tail -8
run(){ (NC=$5 OMP_NUM_THREADS=1 timeout 75 python3 work/search1.py $1 $2 $3 $4 > "work/s_$1_$2_$3_$4_$5.log" 2>&1 )& }
run 1.35 1.37 1 .04 24;run 1.42 1.44 2 .04 20;run 1.43 1.45 2 .04 20; run 1.6 1.62 2 .04 20; run 1.75 1.8 2 .04 20; run 1.8 1.82 2 .04 20;run 1.9 1.95 2 .04 20; run 2.0 2.1 2 .04 20;run 2.2 2.3 2 .04 20; wait 2>/dev/null
for f in $(ls -t work/s_*|head -9); do echo $f $(tail -n 1 $f);done
````

### TOOL RESULT  2026-12-27T13:08:08

````
1 2000 0 float -0.13344271048928524 interval -0.14751756758335874 maxviol -0.008959483502270826
2 2000 0 float 0.0640757445713056 interval 0.050873806540665034 maxviol -0.010163736559164319
2.5 2000 0 float 0.13940815088689706 interval 0.12692193913625507 maxviol -0.010181576324332559
3 2000 0 float 0.2015631240809589 interval 0.18836704514897432 maxviol -0.009805110046241627
3.3 2000 0 float 0.08322900099382258 interval 0.21697773525197794 maxviol 0.17522972814114318
4 2000 0 float 0.1806009293379579 interval 0.25830613474104663 maxviol 0.10645604610890663
8 2000 0 float 0.3852588202942854 interval 0.3671395995471805 maxviol 0.005292208026322631
23 62 0 float 0.44918608305735264 interval 0.43793764883435676 maxviol -0.005610479709134475
work/s_1.42_1.44_2_.04_20.log (29686, 9753, 394381) 38.34924054145813
work/s_1.35_1.37_1_.04_24.log (36736, 8028, 447631) 26.43888235092163
work/s_1.43_1.45_2_.04_20.log (18808, 6626, 254331) 24.424838304519653
work/s_2.0_2.1_2_.04_20.log (11514, 2673, 141861) 14.586092710494995
work/s_2.2_2.3_2_.04_20.log (8591, 1815, 104051) 11.079568862915039
work/s_1.9_1.95_2_.04_20.log (3645, 1013, 46571) 5.343817949295044
work/s_1.75_1.8_2_.04_20.log (3186, 1283, 44681) 5.177258014678955
work/s_1.8_1.82_2_.04_20.log (1357, 549, 19051) 2.689234495162964
work/s_1.6_1.62_2_.04_20.log (1165, 588, 17521) 2.499437093734741
````

### TOOL CALL Bash  2026-12-27T13:10:56

````
command:
cd /WORK/PC-9010605; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: P >= P_* + 0.04 min(sqrt(r-1),1) for every stable spherical timelike Kerr geodesic.

Run from this folder:  python3 -I verify.py
Needs numpy and mpmath (mpmath only for testing the enclosures). The notation is that of proof.md.
Box parameters: sigma=sqrt(r-1), z, s, zeta in [0,1] with
  z^2 = 2r^2/W^2-1,  kappa = sigma^3 z s,  zeta = cos(theta)^2.
"""
import math, os, sys, time, zlib
from fractions import Fraction as Fr
import numpy as np

np.seterr(all='ignore')
INF = math.inf
C0 = 0.04                      # the constant of the theorem
HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, 'cover.bin')
SIGMA_END = 4.8                # 4.8^2 = 23.04 > 23

# ------------------------------------------------------------------ interval arithmetic
# IEEE +,-,*,/ and sqrt are correctly rounded, so one step outward gives an enclosure.
def dn(a): return np.nextafter(a, -INF)
def up(a): return np.nextafter(a, INF)

def prod(a, b):
    p = a * b
    if np.isnan(p).any():      # a bound 0 times an infinite bound counts as 0. Other NaN stay NaN.
        p = np.where(((a == 0) & np.isinf(b)) | ((b == 0) & np.isinf(a)), 0., p)
    return p

class I:
    """closed interval [lo,hi] with array ends"""
    __slots__ = ('lo', 'hi')
    __array_priority__ = 1000
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = s.lo if hi is None else np.asarray(hi, float)
    def __add__(s, o):
        o = mk(o); l = dn(s.lo + o.lo)
        return I(np.where((s.lo >= 0) & (o.lo >= 0), np.maximum(l, 0.), l), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o):
        o = mk(o); return I(dn(s.lo - o.hi), up(s.hi - o.lo))
    def __rsub__(s, o): return mk(o) - s
    def __mul__(s, o):
        o = mk(o)
        a, b, c, d = prod(s.lo, o.lo), prod(s.lo, o.hi), prod(s.hi, o.lo), prod(s.hi, o.hi)
        l = dn(np.minimum(np.minimum(a, b), np.minimum(c, d)))
        return I(np.where((s.lo >= 0) & (o.lo >= 0), np.maximum(l, 0.), l),
                 up(np.maximum(np.maximum(a, b), np.maximum(c, d))))
    __rmul__ = __mul__
    def __truediv__(s, o):
        """the divisor must be >= 0. If it can be 0 the affected end becomes infinite."""
        o = mk(o)
        if not np.all((o.lo >= 0) & (o.hi > 0)): raise ValueError('divisor interval not >= 0')
        z = o.lo > 0; ol = np.where(z, o.lo, 1.)
        lo = np.where(s.lo >= 0, s.lo / o.hi, np.where(z, s.lo / ol, -INF))
        hi = np.where(s.hi <= 0, s.hi / o.hi, np.where(z, s.hi / ol, INF))
        lo = np.where(np.isnan(s.lo), np.nan, lo); hi = np.where(np.isnan(s.hi), np.nan, hi)
        l = dn(lo); return I(np.where(s.lo >= 0, np.maximum(l, 0.), l), up(hi))
    def __rtruediv__(s, o): return mk(o) / s
    def sq(s):
        a, b = np.abs(s.lo), np.abs(s.hi)
        m = np.where((s.lo <= 0) & (s.hi >= 0), 0., np.minimum(a, b)); M = np.maximum(a, b)
        return I(np.maximum(dn(m * m), 0.), up(M * M))
    def sqrt(s):
        """square root of the nonnegative part (used only for quantities known to be >= 0)"""
        return I(np.maximum(dn(np.sqrt(np.maximum(s.lo, 0.))), 0.), up(np.sqrt(np.maximum(s.hi, 0.))))
    def cap(s, lo, hi):
        """intersection with [lo,hi], used only when the true value is known to lie there"""
        return I(np.clip(s.lo, lo, hi), np.clip(s.hi, lo, hi))
    def ex(s): return I(s.lo[..., None], s.hi[..., None])

def mk(o): return o if isinstance(o, I) else I(o)
def pt(a): return I(a, a)

def atan_(p):
    """arctan of an interval with 0 <= p <= 1e7: three half-angle steps, then the alternating series"""
    for _ in range(3): p = p / (1 + (1 + p.sq()).sqrt())
    y = p.sq(); s = I(np.zeros_like(p.lo))
    for j in range(12, -1, -1): s = I((-1.) ** j) / (2 * j + 1) + y * s
    s = p * s                                         # now 0 <= p < 0.2
    rem = 0.2 ** 27 / 27 * 1.01
    return 8 * I(dn(s.lo - rem), up(s.hi + rem))
PI = I(dn(math.pi), up(math.pi))

def F(c, w2):
    """F(c,w^2) of Lemma 3 in closed form, 0<=c<=0.7072, 0<=w2<=0.9"""
    w = w2.sqrt(); s = (1 - c.sq()).sqrt(); tot = -atan_(c / s)
    for B in ((1 + w) / (1 - w), (1 - w) / (1 + w)):
        g = (B + c.sq()).sqrt(); tot = tot + c * atan_(g / s) / g
    return tot / (2 * PI)

def p_star():
    s3 = I(3.).sqrt(); t = I(5.) / 12
    for b2 in (9 + 4 * s3, 9 - 4 * s3):
        b = b2.sqrt(); t = t + atan_(b / s3) / b / (2 * PI)
    return t
PS = p_star()
FS = PS - .5                                          # F(1/2,1/3)

def sum_dn(m):
    s = np.zeros(m.shape[0])
    for j in range(m.shape[1]): s = dn(s + m[:, j])
    return s
def sum_up(m):
    s = np.zeros(m.shape[0])
    for j in range(m.shape[1]): s = up(s + m[:, j])
    return s

# ------------------------------------------------------------------ source quantities on a box
SQH = 0.70711                                         # > 1/sqrt(2)
def source(B):
    """B: rows (sigma0,sigma1,z0,z1,s0,s1,zeta0,zeta1). Returns enclosures and the flag 'no source in the box'."""
    sg, z, s, ze = (I(B[:, 2 * i], B[:, 2 * i + 1]) for i in range(4))
    x = sg.sq(); r = 1 + x; Z = z.sq(); Q = ((1 + Z) / 2).cap(.5, 1.)
    kh = z * s; k = sg * kh                           # k = kappa/(r-1), kh = k/sigma
    dead = k.lo > SQH; k = k.cap(0., SQH)
    kap = k * x; dead |= kap.lo > 1
    e2 = 1 - k.sq(); e = e2.sqrt(); a2 = (1 - kap.sq()).cap(0., 1.)
    dead |= (Z - kh.sq() * r / e2 - x * e2 * Q.sq() / r).hi < 0           # stability (4)
    b = (a2 * (1 - ze)).sqrt(); az = a2 * ze; Sig = r.sq() + az
    g = Q * (1 + az / r.sq()); dead |= g.lo > 1; g = g.cap(.5, 1.)
    cp = Sig / (2 * r * b * e)
    v1 = (Sig / (2 * r * e) - x * e * (1 - g / 2)) / b
    dead |= v1.lo > SQH
    low = (I(.5) - x * (1 - Z) / 4).lo                # Lemma 2(c)
    vlo = np.maximum(v1.lo, np.where(low >= 0, low, -INF)); vhi = np.maximum(v1.hi, vlo)
    vm = (1 - g).sqrt().hi; dead |= vlo > vm; v = I(vlo, vhi).cap(-vm, vm)
    dead |= (1 - g - v.sq()).hi < 0
    return dict(sg=sg, r=r, x=x, k=k, e=e, b=b, Sig=Sig, g=g, v=v, Q=Q, Z=Z, kh=kh, cp=cp), dead

def pick(small, c, nmax):
    """plain floating point choice of the inner test radius. Any choice is valid, a bad one only weakens the bound."""
    m = lambda i: (.5 * (i.lo + i.hi))[:, None, None]
    k, x, r, e = c['k'].hi[:, None, None], m(c['x']), m(c['r']), m(c['e'])
    L = np.concatenate([[0], np.geomspace(.02, 60, 24)]) if small else np.linspace(0, .985, 40) ** 2
    L = L[None, None]; lam = np.minimum(k * L, 5) if small else L
    ro = np.sqrt(1 - nmax ** 2)[..., None]
    E1 = ((k + lam) - ro * np.sqrt(1 + k) * np.sqrt(np.maximum(lam * (2 * k + lam * (1 - k)), 0))) / (e * (1 - lam))
    d = x * (1 - lam) * (1 - k); BD = E1 / (1 - d / (2 * r)) + d / ((2 * r - d) * e)
    if small: BD = np.where(lam > .97, INF, BD)
    return L[0, 0][BD.argmin(-1)]

# ------------------------------------------------------------------ first bound (Theorem A): (P-P_*)/sigma
NC, NP, MZ = 20, 10, 3
_n = np.arange(NC + 1) / NC
n_ = I(_n[:-1], _n[1:]); dN = I(_n[1:]) - I(_n[:-1])
rhoA = (1 - n_.sq()).sqrt().cap(0., 1.)
tauA = pt((pt(n_.lo).sq() / (pt(rhoA.hi) * (1 + pt(rhoA.hi)))).lo)        # lower end of 1/rho-1
_t = np.arange(NP + 1) / NP
T0, T1 = pt(_t[:-1]), pt(_t[1:])
dPsi = 2 * (atan_(T1) - atan_(T0))
cosPsi = np.minimum(((1 - T0.sq()) / (1 + T0.sq())).hi, 1.)               # largest cos(psi) on the cell
sin2Psi = np.minimum((2 * T1 / (1 + T1.sq())).sq().hi, 1.)                # largest sin(psi)^2 on the cell

def bound_A(c, small):
    sg, x, g, v = c['sg'], c['x'], c['g'], c['v']
    # --- F(v,w^2)-F(1/2,1/3), Lemma 3 and Lemma 4
    pos = v.lo >= 0
    w2hi = np.clip((1 - pt(g.lo) / (1 - pt(np.maximum(v.lo, 0)).sq())).hi, 0., .9)
    w2 = (1 - g / (1 - v.sq())).cap(0., .5)
    f = F(pt(np.minimum(np.abs(v.lo), .7072)), pt(np.where(pos, w2hi, w2.lo)))
    num = dn(np.where(pos, f.lo, -f.hi) - FS.hi); z = sg.lo > 0
    fa = dn(np.where(num >= 0, num / sg.hi, np.where(z, num / np.where(z, sg.lo, 1), -INF)))
    ph = F(pt(np.full_like(sg.lo, .5)),
           pt(np.clip((1 - (I(2.) / 3) * (1 + pt(np.minimum(c['Z'].lo, .5)))).hi, 0, .5)))
    fb = dn(dn(np.maximum(dn(ph.lo - FS.hi), 0.) / sg.hi) - up(sg.hi / 12))
    fa = np.maximum(fa, np.where(x.hi < 1, fb, -INF))
    # --- outward gain, Lemma 5
    sg_, r_, x_, k_, e_, b_, Sig_, Q_, g_, v_, cp_, kh_ = \
        (c[i].ex() for i in ('sg', 'r', 'x', 'k', 'e', 'b', 'Sig', 'Q', 'g', 'v', 'cp', 'kh'))
    h2 = (1 - g_ - v_.sq()).cap(0., .5)
    q = e_.sq() * tauA
    ds = q * sg_ + (q * (q * sg_.sq() + 2 * r_)).sqrt()                   # d*/sigma
    diff = (cp_ * ds / (r_ + sg_ * ds) + sg_ * e_ * (tauA + g_ / 2) / b_).lo       # (v-z1)/sigma
    room = dn(v_.lo + .95)
    dl = np.where(up(sg_.hi * diff) > room, np.maximum(dn(room / sg_.hi), 0), diff)
    X = I(np.zeros(1))
    for j in range(MZ):
        zz = v_ - pt(dl) * sg_ * I(j / MZ, (j + 1) / MZ).cap(0., 1.) if MZ in (1, 2, 4) else \
             v_ - pt(dl) * sg_ * (I(float(j), float(j + 1)) / MZ)
        A2 = pt((1 - v_ * rhoA * zz).sq().hi); B2 = pt((h2 * rhoA.sq() * (1 - zz.sq())).lo)
        X = X + 2 * g_ * (A2 + B2) / (A2 - B2).sq() / (1 - zz.sq()).sqrt()
    Xs = sum_dn(np.maximum((X * pt(dl) / MZ * dN / (4 * PI)).lo, 0))
    # --- inward loss, Lemma 6
    vm = np.maximum(v.lo, 0.)
    nmax = np.minimum(((1 - pt(vm).sq()).sqrt().ex() * pt(cosPsi)).hi, 1.)
    ro = pt((1 - pt(nmax).sq()).sqrt().lo); L = pt(pick(small, c, nmax))
    if small:                                         # lambda = k L
        lam = k_ * L
        if not np.all(lam.hi < 1): raise ValueError('lambda')
        E1s = kh_ * ((1 + L) - ro * (1 + k_).sqrt() * (L * (2 + L * (1 - k_))).sqrt()) / (e_ * (1 - lam))
        d1 = (1 - lam) * (1 - k_); d = x_ * d1
        BD = E1s / (1 - d / (2 * r_)) + sg_ * (d1 / ((2 * r_ - d) * e_) - e_ * Q_ / r_)     # (B-D)/sigma
        La = cp_ * e_ * BD
    else:                                             # lambda = L
        E1 = ((k_ + L) - ro * (1 + k_).sqrt() * (L * (2 * k_ + L * (1 - k_))).sqrt()) / (e_ * (1 - L))
        d = x_ * (1 - L) * (1 - k_)
        BD = E1 / (1 - d / (2 * r_)) + d / ((2 * r_ - d) * e_) - x_ * e_ * Q_ / r_          # B-D
        La = cp_ * e_ * BD / sg_
    La = pt(np.maximum(La.hi, 0)); vL = v_ + La * sg_; den = 1 - v_ * vL                     # Lambda/sigma
    ok = (vL.hi < 1) & (den.lo > 0)
    T = np.where(ok, (La / pt(np.where(ok, den.lo, 1))).hi, INF)                             # T/sigma
    T = np.minimum(T, np.where(sg_.lo > 0, up(1 / np.where(sg_.lo > 0, sg_.lo, 1)), INF))
    q1 = (g_ / (1 - v_.sq())).cap(.5, 1.); xi = w2.ex() * pt(sin2Psi)
    Y = 2 * q1 * (1 + xi) / (1 - xi).sq() * pt(np.where(np.isinf(T), 1e300, T)) * dPsi / (4 * PI)
    return dn(dn(fa + Xs) - sum_up(Y.hi))

# ------------------------------------------------------------------ second bound (Theorem B): P-P_*
NB = 32                                               # a power of two, so the cell ends are exact
_m = np.arange(NB + 1) / NB
mB = I(_m[:-1], _m[1:]); mBH = pt(_m[1:])
rhoB = (1 - mB.sq()).sqrt().cap(0., 1.)
tauB = pt((pt(mB.lo).sq() / (pt(rhoB.hi) * (1 + pt(rhoB.hi)))).lo)

def asin_pi_up(z):
    """upper bound of arcsin(z)/pi for floats -1<=z<=1"""
    m = pt(np.abs(z)); p = m / (1 - m.sq()).cap(0., 1.).sqrt()
    t = atan_(I(np.minimum(p.lo, 1e6), np.minimum(p.hi, 1e6))) / PI
    return np.where(z >= 0, np.where(p.hi >= 1e6, .5, np.minimum(t.hi, .5)), -t.lo)

def bound_B(c):
    r_, x_, k_, e_, b_, Sig_, g_, v_ = (c[i].ex() for i in ('r', 'x', 'k', 'e', 'b', 'Sig', 'g', 'v'))
    S_ = x_ * e_; q = e_.sq() * x_ * tauB; ds = q + (q * (q + 2 * r_)).sqrt()
    To = rhoB / e_ * r_ / (r_ + ds)                                       # bound for the outer cut
    L = pt(pick(False, c, np.broadcast_to(_m[1:], (len(c['x'].lo), NB)))); ro = pt(rhoB.lo)
    E1 = ((k_ + L) - ro * (1 + k_).sqrt() * (L * (2 * k_ + L * (1 - k_))).sqrt()) / (e_ * (1 - L))
    Ti = (E1 + 1 / e_) / (1 - x_ * (1 - L) * (1 - k_) / (2 * r_))         # bound for the inner cut
    A2 = (rhoB.sq() * (1 - g_)).cap(0., .5)
    c1 = (1 - A2) * (1 - A2).sqrt(); c2 = (1 + A2.sqrt()).sq() / (1 - A2).sqrt()
    dens = lambda G: (G / ((G + (1 - G) * mBH.sq()) * (G + (1 - G) * mBH.sq()).sqrt())).lo
    w = pt(np.minimum(dens(pt(g_.lo)), dens(pt(g_.hi))) / NB)
    vn = np.maximum(-v_.lo, 0.); h = (1 - g_).sqrt()
    rat = 1 / (1 - rhoB * pt(vn) / (1 - rhoB * h)).cap(0., 1.).sq()
    tot = 0.
    for T in (To, Ti):
        z = np.clip(((T * Sig_ / (2 * r_) - S_) / (b_ * rhoB)).hi, -1., 1.)
        a = pt(asin_pi_up(z)); th = pt(np.maximum((I(.5) - a).lo, 0.)); no = (I(.5) + a).hi
        lost0 = np.where(z <= 0, no, (1 - th * c1).hi)                    # lost fraction for v>=0
        lost = np.where(vn == 0, lost0, np.minimum((pt(lost0) * rat).hi, (pt(no) * c2).hi))
        tot = dn(tot + sum_dn(np.maximum((pt(np.maximum((1 - pt(lost)).lo, 0.)) * w / 2).lo, 0.)))
    return dn(tot - PS.hi)

def leaf_ok(B, mode, c0=C0):
    """mode 0,1: first bound, 2: second bound, 3: the box contains no source"""
    c, dead = source(B)
    if mode == 3: return dead
    if mode == 2: return bound_B(c) >= c0
    return (bound_A(c, mode == 0) >= c0) & (c['b'].lo > 0)

# ------------------------------------------------------------------ the certificate
# Header: number of pieces, piece ends in sigma. Then the subdivision tree, breadth first, one byte per box:
# 0..3 = halve that side, 4..7 = leaf with mode 0..3. The cover property holds by construction.
def read_cert(path):
    raw = zlib.decompress(open(path, 'rb').read()); m = int.from_bytes(raw[:4], 'little')
    ends = np.frombuffer(raw[4:4 + 8 * (m + 1)], '<f8'); return ends, np.frombuffer(raw[4 + 8 * (m + 1):], np.uint8)
def check_cover(ends, sym, c0=C0, every=1, batch=1500):
    """expands the tree and tests every leaf (or every 'every'-th leaf). Returns (complete, tested, failed)."""
    if ends[0] != 0 or ends[-1] < SIGMA_END or not np.all(np.diff(ends) > 0): return False, 0, 0
    m = len(ends) - 1; B = np.zeros((m, 8)); B[:, 0] = ends[:-1]; B[:, 1] = ends[1:]; B[:, [3, 5, 7]] = 1.
    p = tested = failed = 0; count = np.zeros(4, int)
    while len(B):
        s = sym[p:p + len(B)]; p += len(B)
        if len(s) < len(B) or s.max() > 7: return False, tested, failed
        for mode in range(4):
            L = B[s == 4 + mode][::every]; count[mode] += len(L)
            for i in range(0, len(L), batch):
                failed += int((~leaf_ok(L[i:i + batch], mode, c0)).sum()); tested += len(L[i:i + batch])
        R = B[s < 4]; ax = s[s < 4].astype(int); i = np.arange(len(R))
        mid = .5 * (R[i, 2 * ax] + R[i, 2 * ax + 1])
        N = np.repeat(R, 2, axis=0); N[2 * i, 2 * ax + 1] = mid; N[2 * i + 1, 2 * ax] = mid; B = N
    check_cover.count = count
    return p == len(sym), tested, failed
E
cat > out/src/search.py <<'E'
"""Search for the subdivision tree. usage: python3 -I search.py SIGMA0 SIGMA1 MODE OUTFILE
Writes the tree of one sigma piece, breadth first (one byte per box), see verify.py."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import numpy as np, verify as V
GOAL = V.C0 * (1 + 1e-9)
def evalb(B, mode, ch=1000):
    dead = np.zeros(len(B), bool); lb = np.full(len(B), -1e9)
    for i in range(0, len(B), ch):
        c, d = V.source(B[i:i+ch]); dead[i:i+ch] = d; k = np.nonzero(~d)[0]
        if len(k):
            c, _ = V.source(B[i+k]); l = V.bound_B(c) if mode == 2 else np.where(c['b'].lo > 0, V.bound_A(c, mode == 0), -1e9)
            lb[i+k] = np.nan_to_num(l, nan=-1e9, neginf=-1e9)
    return dead, lb
def split(B, j):
    m = .5*(B[:,2*j]+B[:,2*j+1]); a = B.copy(); b = B.copy(); a[:,2*j+1] = m; b[:,2*j] = m; return a, b
def main(s0, s1, mode, out):
    t = time.time(); root = np.array([s0, s1, 0, 1, 0, 1, 0, 1.]); B = root[None]; syms = []; dep = 0
    while len(B):
        dead, lb = evalb(B, mode); ok = (lb >= GOAL) & ~dead; q = ~ok & ~dead; R = B[q]; L = lb[q]
        s = np.where(dead, 7, 4 + mode).astype(np.uint8)
        if len(R):
            sc = []
            for j in range(4):
                v = 0
                for h in split(R, j):
                    d, l = evalb(h, mode); v = v + np.where(d, GOAL+.02, np.clip(l, -50, GOAL+.01))
                sc.append(v)
            sc = np.array(sc); w = np.array([(R[:,2*j+1]-R[:,2*j])/(root[2*j+1]-root[2*j]) for j in range(4)])
            ax = (sc+1e-3*w).argmax(0); flat = sc.max(0)-2*np.clip(L, -50, None) < 1e-3; ax = np.where(flat, w.argmax(0), ax)
            s[q] = ax; i = np.arange(len(R)); mid = .5*(R[i,2*ax]+R[i,2*ax+1])
            N = np.repeat(R, 2, axis=0); N[2*i, 2*ax+1] = mid; N[2*i+1, 2*ax] = mid
        else: N = B[:0]
        syms.append(s); B = N; dep += 1
        if dep > 60 or len(B) > 2000000: print('FAILED', s0, s1, mode, R[:2]); return 1
    s = np.concatenate(syms); s.tofile(out); print('%g %g mode %d boxes %d leaves %d depth %d time %.0f' % (s0, s1, mode, len(s), (s > 3).sum(), dep, time.time()-t), flush=True)
if __name__ == '__main__': sys.exit(main(float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
E
cat > work/drive.py <<'E'
import subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
E=[0,.02,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.6,.7,.8,.9,1,1.05,1.1,1.15,1.2,1.225,1.25,1.275,1.3,1.3125,1.325,1.3375,1.35,1.3625,1.375,1.3875,1.4,1.4125,1.425,1.4375,1.45,1.475,1.5,1.55,1.6,1.65,1.7,1.75,1.8,1.9,2,2.1,2.2,2.3,2.5,2.75,3,3.5,4,4.8]
def go(i):
    a,b=E[i],E[i+1]; mode=0 if i==0 else (1 if b<=1.4 else 2)
    r=subprocess.run([sys.executable,'-I','out/src/search.py',str(a),str(b),str(mode),f'work/tree/{i:03d}.bin'],capture_output=True,text=True,env={**os.environ,'OMP_NUM_THREADS':'1'})
    return (r.stdout+r.stderr[-300:]).strip()
os.makedirs('work/tree',exist_ok=True)
import json; json.dump(E,open('work/tree/ends.json','w'))
with ThreadPoolExecutor(12) as ex:
    for o in ex.map(go,range(len(E)-1)): print(o,flush=True)
E
(time timeout 1500 python3 work/drive.py) > work/drive.log 2>&1 &
sleep 60; cat work/drive.log | head -30
````

### TOOL RESULT  2026-12-27T13:11:56

````
0 0.02 mode 0 boxes 27 leaves 14 depth 11 time 1
0.02 0.05 mode 1 boxes 933 leaves 467 depth 21 time 2
0.05 0.1 mode 1 boxes 4953 leaves 2477 depth 24 time 3
0.1 0.15 mode 1 boxes 17999 leaves 9000 depth 27 time 6
0.15 0.2 mode 1 boxes 40785 leaves 20393 depth 28 time 11
0.2 0.25 mode 1 boxes 53465 leaves 26733 depth 28 time 15
0.25 0.3 mode 1 boxes 47791 leaves 23896 depth 28 time 13
0.3 0.35 mode 1 boxes 39207 leaves 19604 depth 27 time 11
0.35 0.4 mode 1 boxes 30809 leaves 15405 depth 26 time 9
0.4 0.45 mode 1 boxes 25117 leaves 12559 depth 25 time 7
0.45 0.5 mode 1 boxes 20965 leaves 10483 depth 25 time 6
0.5 0.6 mode 1 boxes 32685 leaves 16343 depth 25 time 9
0.6 0.7 mode 1 boxes 27793 leaves 13897 depth 24 time 8
0.7 0.8 mode 1 boxes 26095 leaves 13048 depth 24 time 8
0.8 0.9 mode 1 boxes 28281 leaves 14141 depth 24 time 8
0.9 1 mode 1 boxes 34591 leaves 17296 depth 24 time 10
1 1.05 mode 1 boxes 22417 leaves 11209 depth 24 time 7
1.05 1.1 mode 1 boxes 27975 leaves 13988 depth 24 time 8
1.1 1.15 mode 1 boxes 34933 leaves 17467 depth 25 time 10
1.15 1.2 mode 1 boxes 46591 leaves 23296 depth 26 time 12
1.2 1.225 mode 1 boxes 29731 leaves 14866 depth 25 time 9
1.225 1.25 mode 1 boxes 35079 leaves 17540 depth 25 time 10
1.25 1.275 mode 1 boxes 42939 leaves 21470 depth 26 time 12
1.275 1.3 mode 1 boxes 52499 leaves 26250 depth 26 time 14
1.3 1.3125 mode 1 boxes 32021 leaves 16011 depth 26 time 9
1.3125 1.325 mode 1 boxes 36013 leaves 18007 depth 26 time 10
1.325 1.3375 mode 1 boxes 40823 leaves 20412 depth 26 time 11
1.3375 1.35 mode 1 boxes 47565 leaves 23783 depth 27 time 13
1.35 1.3625 mode 1 boxes 54741 leaves 27371 depth 27 time 14
1.3625 1.375 mode 1 boxes 63857 leaves 31929 depth 27 time 17
````

### TOOL CALL Bash  2026-12-27T13:12:15

````
command:
cd /WORK/PC-9010605; tail -n 27 work/drive.log | cut -c1-90; cat >> notes.md <<'E'
## 13:30 UTC out/verify.py (bounds+cert reader), out/src/search.py, work/drive.py -> work/tree/*.bin. Theorem target: P>=P_*+0.04 min(sqrt(r-1),1). Next: pack cover.bin, add main() claims 1-6, proof.md.
E
cat > work/pack.py <<'E'
import json,zlib,struct,sys
import numpy as np
E=json.load(open('work/tree/ends.json')); T=[np.fromfile(f'work/tree/{i:03d}.bin',np.uint8) for i in range(len(E)-1)]
# merge breadth first: split each tree in levels
lv=[]
for t in T:
    p=0;n=1;L=[]
    while n: s=t[p:p+n]; assert len(s)==n; L.append(s); p+=n; n=2*int((s<4).sum())
    assert p==len(t); lv.append(L)
D=max(map(len,lv)); sym=np.concatenate([L[d] for d in range(D) for L in lv if d<len(L)])
raw=struct.pack('<I',len(E)-1)+np.array(E,'<f8').tobytes()+sym.tobytes()
open('out/cover.bin','wb').write(zlib.compress(raw,9)); print(len(sym),(sym>3).sum(),np.bincount(sym),len(zlib.compress(raw,9)))
E
ls work/tree | wc -l
````

### TOOL RESULT  2026-12-27T13:12:15

````
0.2 0.25 mode 1 boxes 53465 leaves 26733 depth 28 time 15
0.25 0.3 mode 1 boxes 47791 leaves 23896 depth 28 time 13
0.3 0.35 mode 1 boxes 39207 leaves 19604 depth 27 time 11
0.35 0.4 mode 1 boxes 30809 leaves 15405 depth 26 time 9
0.4 0.45 mode 1 boxes 25117 leaves 12559 depth 25 time 7
0.45 0.5 mode 1 boxes 20965 leaves 10483 depth 25 time 6
0.5 0.6 mode 1 boxes 32685 leaves 16343 depth 25 time 9
0.6 0.7 mode 1 boxes 27793 leaves 13897 depth 24 time 8
0.7 0.8 mode 1 boxes 26095 leaves 13048 depth 24 time 8
0.8 0.9 mode 1 boxes 28281 leaves 14141 depth 24 time 8
0.9 1 mode 1 boxes 34591 leaves 17296 depth 24 time 10
1 1.05 mode 1 boxes 22417 leaves 11209 depth 24 time 7
1.05 1.1 mode 1 boxes 27975 leaves 13988 depth 24 time 8
1.1 1.15 mode 1 boxes 34933 leaves 17467 depth 25 time 10
1.15 1.2 mode 1 boxes 46591 leaves 23296 depth 26 time 12
1.2 1.225 mode 1 boxes 29731 leaves 14866 depth 25 time 9
1.225 1.25 mode 1 boxes 35079 leaves 17540 depth 25 time 10
1.25 1.275 mode 1 boxes 42939 leaves 21470 depth 26 time 12
1.275 1.3 mode 1 boxes 52499 leaves 26250 depth 26 time 14
1.3 1.3125 mode 1 boxes 32021 leaves 16011 depth 26 time 9
1.3125 1.325 mode 1 boxes 36013 leaves 18007 depth 26 time 10
1.325 1.3375 mode 1 boxes 40823 leaves 20412 depth 26 time 11
1.3375 1.35 mode 1 boxes 47565 leaves 23783 depth 27 time 13
1.35 1.3625 mode 1 boxes 54741 leaves 27371 depth 27 time 14
1.3625 1.375 mode 1 boxes 63857 leaves 31929 depth 27 time 17
1.375 1.3875 mode 1 boxes 79351 leaves 39676 depth 28 time 20
1.3875 1.4 mode 1 boxes 91429 leaves 45715 depth 28 time 23
55
````

### TOOL CALL Bash  2026-12-27T13:12:55

````
command:
cd /WORK/PC-9010605; cat >> out/verify.py <<'E'

# ------------------------------------------------------------------ claims
def claim1(rng):
    """exact rational test of the source identities (1)-(3) and of the photon factorisation (6)"""
    for _ in range(300):
        q = lambda a, b: Fr(int(rng.integers(a, b)), int(rng.integers(50, 99)))
        kap = min(q(1, 60), Fr(1)); t = 1 + q(1, 300)
        x = kap * (t + 1 / t) / 2; S = kap * (t - 1 / t) / 2                # x^2-kappa^2=S^2
        r = 1 + x; a2 = 1 - kap ** 2; W = r * (1 + q(1, 60)); K = W ** 2 - r ** 2
        D = x / S + r * S / W ** 2; E = W * D / (2 * r); aJ = (r ** 2 + a2) * E - S * W
        # R(y) as a coefficient list in y
        def mul(p, q_):
            o = [Fr(0)] * (len(p) + len(q_) - 1)
            for i, u in enumerate(p):
                for j, w in enumerate(q_): o[i + j] += u * w
            return o
        br = [a2 * E - aJ, 0, E]; R = [u - w for u, w in zip(mul(br, br), mul([a2, -2, 1], [K, 0, 1]))]
        ev = lambda p, y: sum(c * y ** i for i, c in enumerate(p)); der = lambda p: [i * c for i, c in enumerate(p)][1:]
        if ev(R, r) != 0 or ev(der(R), r) != 0: return False
        rhs = kap ** 2 * W ** 2 / S ** 2 + x * W ** 2 / r - 2 * r * x + r ** 2 * S ** 2 / W ** 2
        if ev(der(der(R)), r) / 2 != rhs: return False
        # speed identity: with Sigma=r^2+a2*zeta and b v = Sigma E/W - S the momentum p_theta^2 is W^2 h^2
        ze = q(1, 45); Sig = r ** 2 + a2 * ze; b2 = a2 * (1 - ze); bv = Sig * E / W - S
        # b^2 p_theta^2 = b^2(K-a2 zeta)-(aJ-b^2 E)^2
        if b2 * (K - a2 * ze) - (aJ - b2 * E) ** 2 != W ** 2 * (b2 * (1 - Sig / W ** 2) - bv ** 2): return False
        # photon: Sigma-scaled bracket at y equals S+(y^2-r^2)L/(2r)
        bu = q(-60, 60); y = r + q(1, 400); L = 2 * r * (S + bu) / Sig
        eg = (S + bu) / Sig; aj = (r ** 2 + a2) * eg - S                    # energy and a*J divided by sqrt(Sigma)
        if (y ** 2 + a2) * eg - aj != S + (y ** 2 - r ** 2) * L / (2 * r): return False
    return True

def claim2(rng):
    """enclosures against mpmath with 50 digits, and the value of P_*"""
    import mpmath as mp
    mp.mp.dps = 50; m = lambda a: mp.mpf(float(a)); ok = True
    p = np.concatenate([10 ** rng.uniform(-300, 7, 300), rng.uniform(0, 5, 300), [0., 5e-324, 1., 1e7]]); a = atan_(pt(p))
    ok &= all(m(l) <= mp.atan(m(q)) <= m(h) for q, l, h in zip(p, a.lo, a.hi)) and float((a.hi - a.lo).max()) < 1e-13
    z = np.concatenate([rng.uniform(-1, 1, 300), [-1., 1., 0., 1 - 1e-16, -1 + 1e-16, 1 - 1e-13, 1e-300]]); h = asin_pi_up(z)
    ok &= all(mp.asin(m(q)) / mp.pi <= m(u) for q, u in zip(z, h)) and float((h - np.arcsin(z) / np.pi).max()) < 1e-6
    ok &= m(PI.lo) < mp.pi < m(PI.hi)
    A = lambda n: rng.choice([-1, 1], n) * 10. ** rng.uniform(-160, 150, n); n = 400
    u, v = A(n), A(n); u[:9] = 0; v[5:12] = 0; U = I(np.minimum(u, u * .9), np.maximum(u, u * .9)); V = I(np.minimum(v, v * 1.1), np.maximum(v, v * 1.1))
    for f in (lambda s, t: s + t, lambda s, t: s - t, lambda s, t: s * t, lambda s, t: s / (abs(t) if not isinstance(t, I) else I(np.minimum(abs(t.lo), abs(t.hi)), np.maximum(abs(t.lo), abs(t.hi)))),
              lambda s, t: s.sq() if isinstance(s, I) else s * s):
        sel = v != 0; Us, Vs = I(U.lo[sel], U.hi[sel]), I(V.lo[sel], V.hi[sel]); w = f(Us, Vs)
        ok &= all(m(l) <= f(m(s), m(t)) <= m(h) for s, t, l, h in zip(u[sel], v[sel], w.lo, w.hi) if np.isfinite(l) and np.isfinite(h))
    sq = pt(np.abs(u)).sqrt(); ok &= all(m(l) <= mp.sqrt(m(s)) <= m(h) for s, l, h in zip(np.abs(u), sq.lo, sq.hi))
    c = np.concatenate([rng.uniform(0, .7072, 25), [0., .5, .7072]]); w2 = np.concatenate([rng.uniform(0, .9, 25), [.3, 0., .5]]); f = F(pt(c), pt(w2))
    for ci, wi, l, h in zip(c, w2, f.lo, f.hi):         # the defining integral of Lemma 3
        cc, ww = m(ci), m(wi)
        g = lambda y: mp.asin(cc * mp.sqrt((1 - y) / (1 + y))) * (1 - ww) * (1 + ww * y * y) / (1 - ww * y * y) ** 2
        t = mp.quad(g, [0, .5, .9, .99, .9999, 1]) / (2 * mp.pi); ok &= bool(m(l) - 1e-12 <= t <= m(h) + 1e-12)
    s3 = mp.sqrt(3); ex = mp.mpf(5) / 12 + sum(mp.atan(b / s3) / b for b in (mp.sqrt(9 + 4 * s3), mp.sqrt(9 - 4 * s3))) / (2 * mp.pi)
    ok &= bool(m(PS.lo) <= ex <= m(PS.hi)); g = F(pt(np.array([.5])), I(1.) / 3)
    ok &= bool(m(g.lo[0]) <= ex - .5 <= m(g.hi[0])); print('  P_* in [%.16f, %.16f]' % (PS.lo, PS.hi))
    return bool(ok)

def claim3():
    """r>=24: the two inequalities at r=24 in exact arithmetic (both sides are monotone in r, proof.md section 8)"""
    r = Fr(24); L = 2 * r * (r - 3) / (r ** 2 + 1); one = L ** 2 > 2
    A = 1 - Fr(3, 8) * L; two = 0 < A and A ** 2 < Fr(4, 25) * (1 - 4 / r)
    return one and two and Fr(4, 5) > Fr(float(PS.hi)) + Fr(1, 25)

def random_sources(rng, n, lo, hi):
    out = []
    while len(out) < n:
        sg = math.sqrt(10 ** rng.uniform(math.log10(lo), math.log10(hi))); z, s, ze = rng.uniform(0, 1, 3)
        x = sg * sg; r = 1 + x; kap = sg ** 3 * z * s
        if not 1e-3 * x < kap < min(1, x): continue
        S = math.sqrt(x * x - kap * kap); a = math.sqrt(1 - kap * kap); W2 = 2 * r * r / (1 + z * z); W = math.sqrt(W2)
        E = (x / S + r * S / W2) * W / (2 * r); J = ((r * r + a * a) * E - S * W) / a; K = W2 - r * r; th = math.acos(math.sqrt(ze))
        pt2 = K - a * a * ze - (J / math.sin(th) - a * E * math.sin(th)) ** 2
        R2 = kap ** 2 * W2 / S ** 2 + x * W2 / r - 2 * r * x + r * r * S * S / W2
        if pt2 < 0 or R2 > 0 or not 0 < E < 1: continue
        out.append((sg, z, s, ze, x, r, kap, S, a, W, E, J, K, th, math.sqrt(pt2)))
    return out

def claim5(rng, n=150, rays=2500):
    """rest-sky sampling with the roots of the unfactored photon quartic, against the bounds used in the proof"""
    i = np.arange(rays) + .5; ct = 1 - 2 * i / rays; ph = math.pi * (1 + 5 ** .5) * i; st = np.sqrt(1 - ct ** 2)
    base = np.stack([st * np.cos(ph), st * np.sin(ph), ct]); bad = amb = 0; worst = INF; over = -INF
    src = random_sources(rng, n // 3, 1e-3, .3) + random_sources(rng, n // 3, .3, 3) + random_sources(rng, n - 2 * (n // 3), 3, 23)
    for (sg, z, s, ze, x, r, kap, S, a, W, E, J, K, th, pth) in src:
        O, _ = np.linalg.qr(rng.normal(size=(3, 3))); nr, nt, nf = O @ base                # rest-frame directions
        Sig = r * r + a * a * ze; b = a * math.sin(th); v = (J / math.sin(th) - b * E) / W; h = pth / W
        gam = W / math.sqrt(Sig); vn = v * nf + h * nt; k0 = gam * (1 + vn)               # boost to the Carter frame
        c = gam + gam * gam / (gam + 1) * vn; kt, kf = nt + c * h, nf + c * v
        Eg = (S * k0 + b * kf) / math.sqrt(Sig); Kg = Sig * (kt ** 2 + kf ** 2); aJ = (r * r + a * a) * Eg - S * math.sqrt(Sig) * k0
        d = a * a * Eg - aJ                                                               # (E y^2+d)^2-(y^2-2y+a^2)K
        co = np.stack([2 * d * Eg - Kg, 2 * Kg, d * d - a * a * Kg], 1) / (Eg ** 2)[:, None]
        C = np.zeros((rays, 4, 4)); C[:, 1, 0] = C[:, 2, 1] = C[:, 3, 2] = 1; C[:, 0, 1:] = -co; ro = np.linalg.eigvals(C)
        near = np.abs(ro.imag) < 1e-6 * (1 + np.abs(ro)); re = ro.real; real = np.abs(ro.imag) < 1e-12 * (1 + np.abs(ro))
        unsure = ((near & ~real) & (re > 1 + kap)).any(1) | (np.abs(Eg) < 1e-9)
        up_ = (real & (re > r)).any(1); dn_ = (real & (re < r) & (re > 1 + kap * (1 + 1e-9))).any(1)
        esc = (Eg > 0) & ~up_ & ((nr > 0) | dn_)
        # sufficient tests of the proof
        rho = np.sqrt((kt ** 2 + kf ** 2)) / k0; L = 2 * r * (S + b * kf / k0) / Sig; mu = x / S; q = S * S / x * (1 / rho - 1)
        o = L > rho * mu * r / (r + q + np.sqrt(q * (q + 2 * r)))
        y = 1 + kap + np.linspace(0, .999, 60) ** 2 * (x - kap)
        Bi = (2 * r * (S - rho[:, None] * np.sqrt((y - 1) ** 2 - kap ** 2)) / (r * r - y * y)).min(1)
        suf = np.where(nr > 0, o, L > Bi); bad += int((suf & ~esc & ~unsure).sum()); amb += int(unsure.sum())
        P = esc.mean(); gap = P - PS.lo; worst = min(worst, (gap - C0 * min(sg, 1)))
        box = np.repeat([[sg, z, s, ze]], 2, 1); c_, dead = source(box)
        if dead[0]: bad += 1; continue
        over = max(over, float((sg * bound_A(c_, False) - gap)[0]), float((bound_B(c_) - gap)[0]))
    print('  %d sources, %d rays: wrongly counted rays %d, unresolved %d' % (len(src), len(src) * rays, bad, amb))
    print('  sampled P-P_*-0.04min(sqrt(r-1),1): smallest %.4f.  proof bound minus sampled value: largest %.4f' % (worst, over))
    return bad == 0 and amb < 1e-3 * len(src) * rays and worst > -.004 and over < .004

def claim6(ends, sym):
    """negative controls: all of these must be rejected"""
    pt4 = lambda *p: np.repeat(np.array([p], float), 2, 1)
    a = not leaf_ok(pt4(1e-3, .0, .0, .0), 0, .08)[0] and leaf_ok(pt4(1e-3, .02, .5, .0), 0)[0]   # constant too large, constant 0.04
    b = not check_cover(ends, sym[:-1], every=10 ** 9)[0] and not check_cover(ends[1:], sym, every=10 ** 9)[0]
    bigger = sym.copy(); i = np.nonzero(bigger < 4)[0][-1]; bigger[i] = 5; c = not check_cover(ends, bigger, every=10 ** 9)[0]
    d = not leaf_ok(np.array([[1.4, 1.5, 0, 1, 0, 1, 0, 1.]]), 3)[0]        # a box with sources is not 'empty'
    e = check_cover(ends, sym, c0=.09, every=997)[2] > 0                    # the certificate does not support 0.09
    return bool(a and b and c and d and e)

def main():
    rng = np.random.default_rng(20261227); res = []; t0 = time.time()
    def say(k, ok, txt): res.append(bool(ok)); print('CLAIM %d: %s  %s  [%.0f s]' % (k, 'PASS' if ok else 'FAIL', txt, time.time() - t0), flush=True)
    say(1, claim1(rng), 'source and photon identities, exact rational arithmetic, 300 random cases')
    say(2, claim2(rng), 'interval enclosures and P_* against 50-digit arithmetic')
    say(3, claim3(), 'r>=24: P>=4/5, exact inequalities at r=24')
    ends, sym = read_cert(CERT); full, tested, failed = check_cover(ends, sym)
    print('  leaves by type (first bound small, first bound, second bound, no source):', check_cover.count.tolist())
    say(4, full and failed == 0, 'r<=24: P>=P_*+0.04min(sqrt(r-1),1), %d leaves tested, %d failed, tree complete: %s' % (tested, failed, full))
    say(5, claim5(rng), 'independent rest-sky sampling with quartic roots (test, not part of the proof)')
    say(6, claim6(ends, sym), 'negative controls are rejected')
    print('ALL PASS' if all(res) else 'SOME CLAIM FAILED'); return 0 if all(res) else 1

if __name__ == '__main__': sys.exit(main())
E
sleep 5; tail -n 4 work/drive.log; python3 work/pack.py && cd out && (time OMP_NUM_THREADS=1 timeout 590 python3 -I verify.py) 2>&1 | tail -25
````

### TOOL RESULT  2026-12-27T13:13:00

````
Exit code 1
1.35 1.3625 mode 1 boxes 54741 leaves 27371 depth 27 time 14
1.3625 1.375 mode 1 boxes 63857 leaves 31929 depth 27 time 17
1.375 1.3875 mode 1 boxes 79351 leaves 39676 depth 28 time 20
1.3875 1.4 mode 1 boxes 91429 leaves 45715 depth 28 time 23
Traceback (most recent call last):
  File "/WORK/PC-9010605/work/pack.py", line 3, in <module>
    E=json.load(open('work/tree/ends.json')); T=[np.fromfile(f'work/tree/{i:03d}.bin',np.uint8) for i in range(len(E)-1)]
                                                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'work/tree/032.bin'
````

### TOOL CALL Bash  2026-12-27T13:13:05

````
command:
cd /WORK/PC-9010605; cat > work/tc.py <<'E'
import sys,time; sys.path.insert(0,'out')
import numpy as np, verify as V
rng=np.random.default_rng(1)
for f in (lambda:V.claim1(rng),lambda:V.claim2(rng),V.claim3,lambda:V.claim5(rng,n=60)):
    t=time.time(); print(f(),round(time.time()-t,1),flush=True)
E
OMP_NUM_THREADS=1 timeout 110 python3 work/tc.py; tail -n 3 work/drive.log; ls -t work/tree | head -30 | tr '\n' ' '; ps aux | grep search.py | grep -v grep | awk '{print $10,$14,$15,$16}' | head -20
````

### TOOL RESULT  2026-12-27T13:13:07

````
True 0.1
  P_* in [0.5396467581267844, 0.5396467581267860]
True 1.0
True 0.0
  60 sources, 150000 rays: wrongly counted rays 0, unresolved 0
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0048.  proof bound minus sampled value: largest 0.0023
True 1.1
1.3625 1.375 mode 1 boxes 63857 leaves 31929 depth 27 time 17
1.375 1.3875 mode 1 boxes 79351 leaves 39676 depth 28 time 20
1.3875 1.4 mode 1 boxes 91429 leaves 45715 depth 28 time 23
033.bin 050.bin 049.bin 046.bin 047.bin 048.bin 045.bin 052.bin 034.bin 054.bin 044.bin 053.bin 051.bin 031.bin 042.bin 030.bin 043.bin 036.bin 041.bin 035.bin 040.bin 038.bin 037.bin 039.bin 029.bin 028.bin 027.bin 023.bin 026.bin 025.bin 0:00 /PYTHON/.claude/shell-snapshots/snapshot-bash-kszolnjuutxv.sh 2>/dev/null ||
1:51 1.4 1.4125 2
````

### TOOL CALL Bash  2026-12-27T13:13:13

````
command:
cd /WORK/PC-9010605; ls -la work/tree/03[0-6].bin | awk '{print $5,$9}'; OMP_NUM_THREADS=1 python3 -I out/src/search.py 1.4 1.4125 1 work/tree/x32.bin; cat > work/hi.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V
rng=np.random.default_rng(int(sys.argv[1])); 
print(V.claim5(rng,n=36,rays=60000))
E
for i in 1 2 3 4 5; do OMP_NUM_THREADS=1 timeout 110 python3 work/hi.py $i > work/hi$i.log 2>&1 & done; wait %1 %2 %3 %4 %5 2>/dev/null; sleep 25; cat work/hi?.log; tail -n 2 work/drive.log; ls -la work/tree/*32.bin
````

### TOOL RESULT  2026-12-27T13:14:11

````
79351 work/tree/030.bin
91429 work/tree/031.bin
91791 work/tree/033.bin
44921 work/tree/034.bin
26877 work/tree/035.bin
30365 work/tree/036.bin
1.4 1.4125 mode 1 boxes 110623 leaves 55312 depth 29 time 27
  36 sources, 2160000 rays: wrongly counted rays 0, unresolved 3
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0109.  proof bound minus sampled value: largest -0.0007
True
  36 sources, 2160000 rays: wrongly counted rays 0, unresolved 2
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0038.  proof bound minus sampled value: largest -0.0006
True
  36 sources, 2160000 rays: wrongly counted rays 2, unresolved 4
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0068.  proof bound minus sampled value: largest -0.0005
False
  36 sources, 2160000 rays: wrongly counted rays 0, unresolved 5
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0055.  proof bound minus sampled value: largest -0.0007
True
  36 sources, 2160000 rays: wrongly counted rays 0, unresolved 5
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0051.  proof bound minus sampled value: largest -0.0004
True
1.375 1.3875 mode 1 boxes 79351 leaves 39676 depth 28 time 20
1.3875 1.4 mode 1 boxes 91429 leaves 45715 depth 28 time 23
-rw-rw-r-- 1 user user 110623 Dec 27 13:13 work/tree/x32.bin
````

## ASSISTANT  2026-12-27T13:14:15

Five high-resolution runs agree with the bounds, but one flagged 2 rays out of 2.16 million as wrongly counted. I'm tracking those two down before going on.

### TOOL CALL Bash  2026-12-27T13:14:18

````
command:
cd /WORK/PC-9010605; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("bad += int((suf & ~esc & ~unsure).sum())","DBG(locals()); bad += int((suf & ~esc & ~unsure).sum())")
open('work/vdbg.py','w').write(s.replace("def claim5","def DBG(l):\n    w=np.nonzero(l['suf']&~l['esc']&~l['unsure'])[0]\n    for i in w: print({k:float(l[k]) for k in ('sg','z','s','ze','x','kap','r')},'nr',l['nr'][i],'Eg',l['Eg'][i],'roots',l['ro'][i],'L',l['L'][i],'Bi',l['Bi'][i],'rho',l['rho'][i],'aJ',l['aJ'][i],'Kg',l['Kg'][i])\ndef claim5"))
E
cat > work/dbg.py <<'E'
import sys; sys.path.insert(0,'work')
import numpy as np, vdbg as V
np.set_printoptions(precision=17)
V.claim5(np.random.default_rng(3),n=36,rays=60000)
E
OMP_NUM_THREADS=1 timeout 100 python3 work/dbg.py
````

### TOOL RESULT  2026-12-27T13:14:24

````
{'sg': 0.15384236313525546, 'z': 0.19814971361353295, 's': 0.49518739153540214, 'ze': 0.12540947264525315, 'x': 0.023667472695039805, 'kap': 0.0003572653144689889, 'r': 1.0236674726950399} nr 7.727931960372531e-07 Eg 1.7398607281364493 roots [-2.2332184981081395 +0.j  1.0236674726950488 +0.j
  1.0058340109921104 +0.j  0.20371701442098053+0.j] L 1.6680412971614693 Bi 1.0001369399296733 rho 0.9999999999999233 aJ 3.512516247101127 Kg 4.560297463812384
{'sg': 0.031828660181923214, 'z': 0.26270991579966285, 's': 0.930775743504317, 'ze': 0.04954138894481064, 'x': 0.0010130636089763442, 'kap': 7.88454424447752e-06, 'r': 1.0010130636089762} nr 5.551926917786456e-05 Eg 1.8281656067238767 roots [-2.2266047813151477+0.j  1.0010130636098147+0.j  1.0002432791282263+0.j
  0.2253484385771026+0.j] L 1.632492575564061 Bi nan rho 0.9999999996775764 aJ 3.6577659739454096 Kg 5.026528166211297
  36 sources, 2160000 rays: wrongly counted rays 2, unresolved 4
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0068.  proof bound minus sampled value: largest -0.0005
````

### TOOL CALL Bash  2026-12-27T13:14:34

````
command:
cd /WORK/PC-9010605; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("| (np.abs(Eg) < 1e-9)\n","| (np.abs(Eg) < 1e-9)\n        unsure |= (real & (np.abs(re - r) < 1e-9)).any(1)                                 # turning point at the source\n")
open('out/verify.py','w').write(s)
s=open('work/drive.py').read().replace("work/tree","runs_tree").replace("'out/src/search.py'","os.path.join(H,'search.py')").replace("b<=1.4 ","b<=1.4125 ").replace("runs_tree/{i:03d}.bin'","{O}/{i:03d}.bin'").replace("'runs_tree/ends.json'","O+'/ends.json'").replace("'runs_tree'","O")
s=s.replace("import subprocess,sys,os\n",'"""Runs search.py on all sigma pieces with 12 processes. usage: python3 -I drive.py OUTDIR"""\nimport subprocess,sys,os\nH=os.path.dirname(os.path.abspath(__file__)); O=sys.argv[1]\n')
open('out/src/drive.py','w').write(s)
s=open('work/pack.py').read().replace("import json,zlib","\"\"\"Joins the piece trees into cover.bin. usage: python3 -I pack.py TREEDIR OUTFILE\"\"\"\nimport json,zlib").replace("'work/tree/ends.json'","sys.argv[1]+'/ends.json'").replace("f'work/tree/{i","sys.argv[1]+f'/{i").replace("'out/cover.bin'","sys.argv[2]")
open('out/src/pack.py','w').write(s)
E
pkill -P $(pgrep -f "python3 work/drive.py" | tail -1) 2>/dev/null; pgrep -af "drive.py|search.py" | grep 9010605 ; pgrep -af "work/drive.py|1.4 1.4125 2"
mv work/tree/x32.bin work/tree/032.bin; python3 -I out/src/pack.py work/tree out/cover.bin; sleep 1; cat work/drive.log | tail -n 25 | cut -c1-100
cd out; (time OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py) 2>&1 | tail -20
````

### TOOL RESULT  2026-12-27T13:15:19

````
1728891 864473 [198352 235411 245179 185476     11 527178 167601 169683] 279440
1.425 1.4375 mode 2 boxes 44921 leaves 22461 depth 30 time 22
1.4375 1.45 mode 2 boxes 26877 leaves 13439 depth 27 time 13
1.45 1.475 mode 2 boxes 30365 leaves 15183 depth 27 time 15
1.475 1.5 mode 2 boxes 16707 leaves 8354 depth 25 time 9
1.5 1.55 mode 2 boxes 18431 leaves 9216 depth 24 time 9
1.55 1.6 mode 2 boxes 10935 leaves 5468 depth 22 time 6
1.6 1.65 mode 2 boxes 8207 leaves 4104 depth 23 time 4
1.65 1.7 mode 2 boxes 8277 leaves 4139 depth 23 time 4
1.7 1.75 mode 2 boxes 9259 leaves 4630 depth 23 time 5
1.75 1.8 mode 2 boxes 8937 leaves 4469 depth 22 time 5
1.8 1.9 mode 2 boxes 16017 leaves 8009 depth 22 time 8
1.9 2 mode 2 boxes 19745 leaves 9873 depth 23 time 10
2 2.1 mode 2 boxes 28373 leaves 14187 depth 24 time 14
2.1 2.2 mode 2 boxes 25639 leaves 12820 depth 24 time 13
2.2 2.3 mode 2 boxes 20811 leaves 10406 depth 21 time 11
2.3 2.5 mode 2 boxes 24949 leaves 12475 depth 22 time 13
2.5 2.75 mode 2 boxes 27145 leaves 13573 depth 21 time 13
2.75 3 mode 2 boxes 6029 leaves 3015 depth 21 time 3
3 3.5 mode 2 boxes 4453 leaves 2227 depth 23 time 3
3.5 4 mode 2 boxes 467 leaves 234 depth 15 time 1
4 4.8 mode 2 boxes 473 leaves 237 depth 14 time 1

real	3m38.457s
user	11m30.051s
sys	1m2.761s
CLAIM 1: PASS  source and photon identities, exact rational arithmetic, 300 random cases  [0 s]
  P_* in [0.5396467581267844, 0.5396467581267860]
CLAIM 2: PASS  interval enclosures and P_* against 50-digit arithmetic  [1 s]
CLAIM 3: PASS  r>=24: P>=4/5, exact inequalities at r=24  [1 s]
  leaves by type (first bound small, first bound, second bound, no source): [11, 527178, 167601, 169683]
CLAIM 4: PASS  r<=24: P>=P_*+0.04min(sqrt(r-1),1), 864473 leaves tested, 0 failed, tree complete: True  [38 s]
  150 sources, 375000 rays: wrongly counted rays 0, unresolved 61
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0006.  proof bound minus sampled value: largest 0.0020
CLAIM 5: PASS  independent rest-sky sampling with quartic roots (test, not part of the proof)  [40 s]
CLAIM 6: PASS  negative controls are rejected  [41 s]
ALL PASS

real	0m41.419s
user	0m40.610s
sys	0m0.782s
````

### TOOL CALL Bash  2026-12-27T13:15:41

````
command:
cd /WORK/PC-9010605; cat >> notes.md <<'E'
## 13:35 UTC cover.bin complete (864473 leaves), verify.py ALL PASS in 41 s. Remaining: stress tests (work/stress.py), prior-work repeat, proof.md, README, summary.json.
E
cat > work/stress.py <<'E'
# random leaves: (1) no source in 'empty' leaves, (2) leaf bound <= thin bound at sampled sources, (3) exact P (own quadrature with exact cuts) >= leaf bound
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V
rng=np.random.default_rng(int(sys.argv[1])); ends,sym=V.read_cert(V.CERT)
m=len(ends)-1;B=np.zeros((m,8));B[:,0]=ends[:-1];B[:,1]=ends[1:];B[:,[3,5,7]]=1;p=0;LV={0:[],1:[],2:[],3:[]};vol=0.
while len(B):
    s=sym[p:p+len(B)];p+=len(B)
    for md in range(4): LV[md].append(B[s==4+md])
    R=B[s<4];ax=s[s<4].astype(int);i=np.arange(len(R));mid=.5*(R[i,2*ax]+R[i,2*ax+1]);N=np.repeat(R,2,0);N[2*i,2*ax+1]=mid;N[2*i+1,2*ax]=mid;B=N
LV={k:np.concatenate(v) for k,v in LV.items()}; vol=sum(np.prod(v[:,1::2]-v[:,::2],axis=1).sum() for v in LV.values()); print('volume of leaves',vol,'root',ends[-1])
def ok(p):
    sg,z,s,ze=p.T;x=sg**2;r=1+x;k=sg*z*s;kap=k*x
    with np.errstate(all='ignore'):
        S=np.sqrt(x*x-kap*kap);W2=2*r*r/(1+z*z);a2=1-kap**2;b=np.sqrt(a2*(1-ze));Sig=r*r+a2*ze;D=x/S+r*S/W2;v=(Sig*D/(2*r)-S)/b;h2=1-Sig/W2-v*v
        st=kap**2/S**2+S*S*r*r/W2**2-x/r*z*z
    return (kap<1)&(k<1)&(h2>=0)&(st<=0)
def samp(L,n): return (L[:,None,::2]+(L[:,None,1::2]-L[:,None,::2])*rng.choice([0,1,-1],(len(L),n,4)).clip(0,1)*0+(L[:,None,1::2]-L[:,None,::2])*np.where(rng.random((len(L),n,4))<.3,rng.integers(0,2,(len(L),n,4)),rng.random((len(L),n,4))))
L=LV[3][rng.permutation(len(LV[3]))[:40000]];q=samp(L,40).reshape(-1,4);print('empty leaves: sources found',int(ok(q).sum()),'of',len(q))
for md in (0,1,2):
    L=LV[md][rng.permutation(len(LV[md]))[:3000]];q=samp(L,6);o=ok(q.reshape(-1,4)).reshape(q.shape[:2])
    c,d=V.source(L);lb=V.bound_B(c) if md==2 else V.bound_A(c,md==0)
    idx=np.nonzero(o);T=np.repeat(q[idx],2,1);c,d=V.source(T);tb=V.bound_B(c) if md==2 else V.bound_A(c,md==0)
    print('mode',md,'leaves',len(L),'points',len(T),'dead among sources',int(d.sum()),'min thin-leaf',float((tb-lb[idx[0]]).min()),'min leaf bound',lb.min(),'share with source',len(set(idx[0]))/len(L))
E
for i in 1 2 3; do OMP_NUM_THREADS=1 timeout 110 python3 work/stress.py $i > work/st$i.log 2>&1 & done
python3 -I /TOOLS/list_issues.py PC-9010605 | head; python3 -I /TOOLS/list_issues.py PC-9010605 --comments 10605 | tail -5 | cut -c1-400
for a in 1910.12682 2010.07330; do python3 -I /TOOLS/list_citing.py $a --grep escape,spherical,inclin,off-equatorial,isotropic 2>&1 | head -25 | cut -c1-200; done
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/inclined-kerr-flashes/commits | python3 -c "
import sys,json
for c in json.load(sys.stdin): print(c['sha'][:8],c['commit']['committer']['date'],c['commit']['message'][:80])"
wait; cat work/st?.log
````

### TOOL CALL WebSearch  2026-12-27T13:15:42

````
query:
photon escape probability lower bound inclined spherical timelike orbits Kerr black hole off-equatorial emitter isotropic emission near-horizon

mode:
extended
````

### TOOL CALL WebSearch  2026-12-27T13:15:43

````
query:
doctoral thesis photon escape probability Kerr black hole emitter non-equatorial spherical orbit

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:15:44

````
query:
github.io OR zenodo Kerr photon escape fraction stable spherical orbits minimum 0.5396 5/12 arctan bound proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:15:44

````
query:
computer-assisted proof interval arithmetic escape cone solid angle Kerr geodesics more than half photons escape all stable orbits theorem

mode:
standard
````

### TOOL RESULT  2026-12-27T13:16:11

````
0 issue(s) name PC-9010605
0 issue(s) name PC-9010605
== public issues that name 1910.12682: 0
== papers that cite 1910.12682: 15, 5 with escape/spherical/inclin/off-equatorial/isotropic
  2024-03-25  Escape probability for isotropic emitters near Kerr black hole with astrometric  10.1088/1572-9494/ad3745
  2023-08-26  Photon escape cones, physical and optical metrics, asymptotic and near-horizon physics  2308.13766
  2021-11-05  Photon escape in the extremal Kerr black hole spacetime  2111.03243
  2020-11-09  Complete classification of photon escape in the Kerr black hole spacetime  2011.04380
  2020-04-07  Escape probability of particle from Kerr-Sen black hole  2004.03367
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 work/stress.py $i > work/st$i.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 work/stress.py $i > work/st$i.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 work/stress.py $i > work/st$i.log 2>&1
== public issues that name 2010.07330: 0
== papers that cite 2010.07330: 14, 3 with escape/spherical/inclin/off-equatorial/isotropic
  2024-03-25  Escape probability for isotropic emitters near Kerr black hole with astrometric  10.1088/1572-9494/ad3745
  2021-11-05  Photon escape in the extremal Kerr black hole spacetime  2111.03243
  2020-11-09  Complete classification of photon escape in the Kerr black hole spacetime  2011.04380
e73b3564 2026-12-27T09:52:14Z Derive the sharp stable near-horizon limit for inclined spherical Kerr emitters
volume of leaves 4.8 root 4.8
empty leaves: sources found 0 of 1600000
mode 0 leaves 11 points 32 dead among sources 0 min thin-leaf 0.08201850324878568 min leaf bound 0.042718551310892944 share with source 0.9090909090909091
mode 1 leaves 3000 points 11490 dead among sources 0 min thin-leaf 0.008310146121282454 min leaf bound 0.04000260156980125 share with source 0.7736666666666666
mode 2 leaves 3000 points 9360 dead among sources 0 min thin-leaf 0.007181202961126232 min leaf bound 0.04000135803923487 share with source 0.6826666666666666
volume of leaves 4.8 root 4.8
empty leaves: sources found 0 of 1600000
mode 0 leaves 11 points 39 dead among sources 0 min thin-leaf 0.030567721402793263 min leaf bound 0.042718551310892944 share with source 0.9090909090909091
mode 1 leaves 3000 points 11288 dead among sources 0 min thin-leaf 0.008426083994753718 min leaf bound 0.0400009792923676 share with source 0.7713333333333333
mode 2 leaves 3000 points 9275 dead among sources 0 min thin-leaf 0.006132975632602622 min leaf bound 0.04000116109638651 share with source 0.6806666666666666
volume of leaves 4.8 root 4.8
empty leaves: sources found 0 of 1600000
mode 0 leaves 11 points 35 dead among sources 0 min thin-leaf 0.02700600406627978 min leaf bound 0.042718551310892944 share with source 0.8181818181818182
mode 1 leaves 3000 points 11452 dead among sources 0 min thin-leaf 0.008261939447872957 min leaf bound 0.040004292974524056 share with source 0.775
mode 2 leaves 3000 points 9325 dead among sources 0 min thin-leaf 0.007009542292050308 min leaf bound 0.040000092719056794 share with source 0.675
````

### TOOL RESULT  2026-12-27T13:16:16

````
Web search results for query: "doctoral thesis photon escape probability Kerr black hole emitter non-equatorial spherical orbit"

Links: [{"title":"Photon emission from inside the innermost stable circular orbit","url":"https://ar5iv.labs.arxiv.org/html/2102.13427"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2102.13427v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2011.04380"},{"title":"Photon emissions from Kerr equatorial geodesic orbits","url":"https://arxiv.org/html/2211.09344v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2102.13427v2"},{"title":"Photon escape in the extremal Kerr black hole spacetime","url":"https://arxiv.org/pdf/2111.03243"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2011.04380v1"},{"title":"Complete classification of photon escape in the Kerr black hole spacetime","url":"https://ar5iv.labs.arxiv.org/html/2011.04380"},{"title":"Complete classification of photon escape in the Kerr black hole spacetime","url":"https://arxiv.org/pdf/2011.04380"},{"title":"s10052 021 09649 w","url":"https://link.springer.com/article/10.1140/epjc/s10052-021-09649-w"}]

I didn't find a doctoral thesis on this exact topic. The results are journal and arXiv papers, mostly by Igata, Ogasawara, and collaborators, which cover the same ground.

- **Off-equatorial emission:** Ogasawara and Igata give a full classification of photon escape in Kerr spacetime. They note that for emission away from the equatorial plane, the polar-angle equation adds restrictions beyond the radial ones. ([arxiv.org/abs/2011.04380](https://arxiv.org/abs/2011.04380))
- **Extremal Kerr limit:** A Springer paper reports that for a zero-angular-momentum source falling toward the horizon, the escape probability approaches an analytic value of 7/24 (about 29%) in the extremal case. ([link.springer.com](https://link.springer.com/article/10.1140/epjc/s10052-021-09649-w))
- **Plunging emitters from the ISCO:** Igata, Kohri, and Ogasawara find that the last radius where more than half of isotropically emitted photons escape lies roughly halfway between the ISCO and the horizon. ([arxiv.org/abs/2102.13427](https://arxiv.org/abs/2102.13427v1))
- **Equatorial geodesics:** Su et al. study photon emission from equatorial geodesic sources of all types, including plunging, bound, and deflected orbits, for general non-extremal Kerr. ([arxiv.org/html/2211.09344v2](https://arxiv.org/html/2211.09344v2))

For a thesis specifically, a targeted search of university repositories or the authors' publication lists would be the next step.


````

### TOOL RESULT  2026-12-27T13:16:17

````
Web search results for query: "photon escape probability lower bound inclined spherical timelike orbits Kerr black hole off-equatorial emitter isotropic emission near-horizon"

Links: [{"title":"Photon emissions from near-horizon extremal and near-extremal Kerr equatorial","url":"https://arxiv.org/pdf/2108.09051"},{"title":"KUNS-2900, KEK-Cosmo-0279, KEK-TH-2363 Photon escape in the extremal Kerr black","url":"https://arxiv.org/pdf/2111.03243v1"},{"title":"Photon Emission from Circular Equatorial Kerr Orbiters Delilah E. A. Gates,1,","url":"https://arxiv.org/pdf/2010.07330"},{"title":"Photon escape in the extremal Kerr black hole spacetime","url":"https://arxiv.org/pdf/2111.03243"},{"title":"Observability of the innermost stable circular orbit in a near-extremal Kerr black hole","url":"https://arxiv.org/pdf/1910.12682"},{"title":"KUNS-2842, KEK-Cosmo-0265, KEK-TH-2271","url":"https://arxiv.org/pdf/2011.04380"},{"title":"Photon emission from inside the innermost stable circular orbit","url":"https://arxiv.org/html/2102.13427v2"},{"title":"Photon emissions from near-horizon extremal and near-extremal Kerr equatorial emitters","url":"https://arxiv.org/html/2108.09051"},{"title":"Photon emission from inside the innermost stable circular orbit","url":"https://arxiv.org/pdf/2102.13427"}]

The search didn't turn up a result that gives a lower bound on escape probability for inclined spherical timelike orbits. The closest matches cover equatorial emitters, with a few pointers toward off-equatorial cases.

- **Equatorial emitters:** For isotropic emission from equatorial circular orbits, the escape probability was shown to be more than 50% for an arbitrary black hole spin parameter and an arbitrary orbital radius. For emitters at the ISCO of an extremal Kerr black hole, the value is still about 55%.
- **Off-equatorial relevance:** One paper notes that its condition for photon escape is also applicable to off-equatorial emission phenomena near the horizon. Another states that if a small perturbation is applied to the source orbiting around a Kerr black hole, it will no longer be confined to the equatorial plane and will fall into the black hole.
- **Near-horizon, plunging orbits:** A paper on near-NHEK equatorial emitters reports that for all plunging emitters that fall into the black hole we always have P_e<55%, while anti-plunging and deflecting emitters have P_e above 50%. This is for equatorial emitters, not inclined ones.
- **Extremal Kerr classification:** One paper aims to completely classify the necessary and sufficient parameter region for photons emitted from an arbitrary spacetime position of the extremal Kerr black hole to escape to infinity. This could be a useful starting point for off-equatorial bounds.

A targeted search on inclined or non-equatorial NHEK emitters with spherical timelike orbits, or on the Kerr escape-probability literature that covers them, would be the next step.


````

### TOOL RESULT  2026-12-27T13:16:17

````
Web search results for query: "computer-assisted proof interval arithmetic escape cone solid angle Kerr geodesics more than half photons escape all stable orbits theorem"

Links: [{"title":"Computer-assisted proofs in PDE: a survey","url":"https://arxiv.org/pdf/1810.00745"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1310.3410"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.15073"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2403.13058"},{"title":"Perturbative photon escape cones","url":"https://arxiv.org/html/2403.13058v3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2011.04380"},{"title":"Exact analytic photon escape cones and silhouettes for extremal Kerr","url":"https://arxiv.org/html/2405.08875v1"},{"title":"A generalization of photon sphere based on escape/capture cone","url":"https://arxiv.org/pdf/2305.11208"},{"title":"Perturbative photon escape cones in the Kerr spacetime","url":"https://arxiv.org/pdf/2403.13058"},{"title":"Arnold Diffusion, Quantitative Estimates and Stochastic Behavior in the Three-Body Problem","url":"https://arxiv.org/pdf/1812.03665"}]

The search didn't find the specific result you described: a computer-assisted proof, using interval arithmetic, that more than half of photons escape in Kerr spacetime, or a theorem about escape from all stable orbits. The results cover the surrounding topics, though.

- **Escape-cone geometry in Kerr:** A 2024 paper by Baines and Visser gives perturbative analytic expressions for the shape of the Kerr escape cone and the solid angle it subtends. They give explicit expressions for the first and second order (in a) contributions to both the escape cone's shape and its solid angle. A separate 2024 paper on extremal Kerr claims fully analytic escape cones, which the authors contrast with the non-extremal case, where one typically has to resort to either numerical and/or perturbative investigations.
- **Photon escape classification:** Ogasawara and Igata give necessary and sufficient conditions for photons emitted from the vicinity of a Kerr black hole horizon to escape to infinity.
- **Ratio of escaping photons:** A 2024 paper notes that the solid angle yields the ratio of photons which escape to future null infinity to the total number of photons emitted. That is the quantity closest to your "more than half" claim, but the snippet doesn't give a value.
- **Interval arithmetic methods:** The general technique is described in a survey where the philosophy behind the theory of interval analysis consists in working with and producing objects which are not numbers, but intervals in which we are sure that the true result lies. Other sources use it to validate theorem hypotheses, for example interval arithmetic methods to validate the assumptions of the mathematical theorems.

I found no source confirming that a computer-assisted Kerr escape-fraction proof exists. Searching for a paper by title (for example, on the escape fraction or the photon capture problem in Kerr) would be the next step.


````

### TOOL RESULT  2026-12-27T13:16:17

````
Web search results for query: "github.io OR zenodo Kerr photon escape fraction stable spherical orbits minimum 0.5396 5/12 arctan bound proof"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2111.03243"},{"title":"Perturbative photon escape cones","url":"https://arxiv.org/html/2403.13058v3"},{"title":"Photon escape in the extremal Kerr black hole spacetime","url":"https://ar5iv.labs.arxiv.org/html/2111.03243"},{"title":"Complete classification of photon escape in the Kerr black hole spacetime","url":"https://ar5iv.labs.arxiv.org/html/2011.04380"},{"title":"link.aps.org","url":"https://link.aps.org/accepted/10.1103/PhysRevD.103.044050"},{"title":"Photon emission from inside the innermost stable circular orbit","url":"https://ar5iv.labs.arxiv.org/html/2102.13427"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2010.07330"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2011.04380"},{"title":"Photon emission from inside the innermost stable circular orbit","url":"https://arxiv.org/pdf/2102.13427"},{"title":"Observability of Zero-angular-momentum Sources Near Kerr Black Holes","url":"https://arxiv.org/pdf/2104.07889"}]

The search did not find a source that proves a 0.5396 bound or a 5/12 arctan formula for Kerr photon escape, and it returned nothing from GitHub Pages or Zenodo. I dropped the OR operator and the other search terms, since the search tool doesn't support them.

Related results:

- **Equatorial emitters near extremal Kerr:** One paper reports that about 54.64% of photons escape to infinity for an emitter in a circular orbit of an extremal Kerr black hole, in the limit where the orbital radius approaches the innermost stable circular orbit. That figure is close to 0.5464, not 0.5396, so it may be the number you're thinking of or a related one.
- **General escape probability:** Another source says the escape probability for emitters on stable circular Kerr orbits was shown to be more than 50% for an arbitrary spin parameter and an arbitrary orbital radius.
- **Off-equatorial sources:** Ogasawara and Igata study necessary and sufficient conditions for photons emitted from an arbitrary spacetime position of the extremal Kerr black hole to escape to infinity, and they treat sources that are not confined to the equatorial plane, using spherical photon orbits.
- **Perturbative analysis:** Baines and Visser analyse the perturbative, fully explicit, analytical behaviour of photon escape cones in the Kerr spacetime, which may be the closest match to an analytic bound.

I could not verify the 0.5396 bound, the 5/12 arctan expression, or a proof of either. A follow-up search aimed at the Baines–Visser paper or at the Ogasawara–Igata classification would be the most promising next step.


````

### TOOL CALL Bash  2026-12-27T13:18:02

````
command:
cd /WORK/PC-9010605; for a in 2603.15073 2308.13766; do python3 -I /TOOLS/read_paper.py $a | head -6 | cut -c1-500; done
sed -i 's/def claim5(rng, n=150, rays=2500)/def claim5(rng, n=150, rays=8000)/; s/worst > -.004 and over < .004/worst > -.002 and over < .002/' out/verify.py
cat > out/proof.md <<'E'
# At least a fraction P_* of the photons escapes from every stable spherical Kerr orbiter

## 1. Statement

Units $G=c=M=1$, spin $0\le a\le1$, $\kappa=\sqrt{1-a^2}$, $r_+=1+\kappa$, $\Delta(y)=(y-1)^2-\kappa^2$. The source is a future-directed timelike geodesic with constant Boyer-Lindquist radius $r>r_+$, energy $E$, axial angular momentum $J$, Carter constant $Q_C$ and $K=Q_C+(J-aE)^2$. With
$$R(y)=[(y^2+a^2)E-aJ]^2-\Delta(y)(y^2+K)$$
we require $R(r)=R'(r)=0$ and $R''(r)\le0$. The event is any point of the orbit off the axis, turning points of the polar motion included. $P$ is the fraction of the solid angle of the rest sky whose photons reach future null infinity in the same exterior. Inward photons that turn and escape count. Put
$$P_*=\frac5{12}+\frac1{2\pi}\sum_\pm\frac{\arctan(b_\pm/\sqrt3)}{b_\pm},\qquad b_\pm=\sqrt{9\pm4\sqrt3},\qquad P_*=0.53964675812678\ldots$$

**Theorem.** For every such source and every such event
$$P\ \ge\ P_*+\tfrac1{25}\min\left(\sqrt{r-1},\,1\right).$$
In particular $P>P_*$ always, so the answer to the question is yes. $P_*$ is the infimum of $P$ and it is not attained.

The condition $0<E<1$ of the question is not used. The proof is analytic for $r\ge24$. For $r_+<r\le24$ it combines two analytic lower bounds (Theorems A and B) with a finite cover of the parameter set that is checked in outward rounded interval arithmetic.

**Credit.** The Carter-frame reduction (sections 2 and 3), the function $F$ of Lemma 3, the value $P_*$, its sharpness as a limit and the bound $P\ge4/5$ for $r\ge24$ are due to Zhang and Cui (proposal issue #10605, proof text in their repository). They are proved again here so that the argument is complete. New are the splitting of $P$ around the plane $u=v$ with a closed main term, the bounds of Lemmas 4 to 6 (which hold uniformly down to the horizon end), Theorem B, and the cover.

## 2. The source

Put $x=r-1$, $S=\sqrt{\Delta(r)}$, $b=a\sin\theta$, $\zeta=\cos^2\theta$, $\Sigma=r^2+a^2\zeta$, $W=\sqrt{r^2+K}$. Since $K=p_\theta^2+a^2\cos^2\theta+(J/\sin\theta-aE\sin\theta)^2\ge0$ we have $W\ge r$. In the orthonormal frame
$$e_0=\frac{(r^2+a^2)\partial_t+a\partial_\phi}{S\sqrt\Sigma},\quad e_r=\frac{S\partial_r}{\sqrt\Sigma},\quad e_\theta=\frac{\partial_\theta}{\sqrt\Sigma},\quad e_\phi=\frac{b\,\partial_t+\csc\theta\,\partial_\phi}{\sqrt\Sigma}$$
the time component of the source momentum is $((r^2+a^2)E-aJ)/(S\sqrt\Sigma)$. It is positive, and $R(r)=0$ gives $(r^2+a^2)E-aJ=SW$. So the four-velocity is $\gamma(e_0+ve_\phi+he_\theta)$ with
$$\gamma=\frac W{\sqrt\Sigma},\quad v=\frac{J/\sin\theta-bE}W,\quad h=\frac{p_\theta}W,\quad v^2+h^2=1-g,\quad g:=\frac\Sigma{W^2}\in(0,1]. \tag{1}$$
From $R'(r)=0$, that is $4rE\,SW=2x\,W^2+2rS^2$, and from $E$ in terms of the frame components we get
$$D:=\frac{2rE}W=\frac xS+\frac{rS}{W^2},\qquad \frac{\Sigma E}W=S+bv. \tag{2}$$
The second derivative of $R$ at $r$, with (2) inserted, is
$$\frac{R''(r)}2=\frac{\kappa^2W^2}{S^2}+\frac{xW^2}r-2rx+\frac{r^2S^2}{W^2}. \tag{3}$$
These identities are also tested in exact rational arithmetic (claim 1 of the checker).

**Parameters.** Put $k=\kappa/x\in[0,1)$, $e=\sqrt{1-k^2}$, so $S=xe$ and $x/S=1/e$. Put $q=W^2/r^2\ge1$ and $z^2=2/q-1$, so $1/q=(1+z^2)/2$. Dividing (3) by $W^2$, the condition $R''(r)\le0$ reads
$$\frac{k^2}{e^2}+\frac{x^2e^2}{r^2q^2}\le\frac xr z^2. \tag{4}$$
Hence $z^2\ge0$ is consistent and $0\le z\le1$, $1/q\in[1/2,1]$. Also $k^2\le k^2/e^2\le xz^2/r<1$. So $k^2<1/2$ and $k\le\sqrt x\,z$. With $\sigma=\sqrt x$ we can therefore write
$$x=\sigma^2,\qquad k=\sigma zs,\qquad \kappa=\sigma^3zs,\qquad (\sigma,z,s,\zeta)\in(0,\infty)\times[0,1]^3 . \tag{5}$$
Every source with event has such parameters. (If $z=0$ then $k=0$ and any $s$ will do.) Furthermore $g=\frac1q(1+a^2\zeta/r^2)\in[1/2,1]$, thus $v^2+h^2\le1/2$.

If $b>0$, (2) gives $v=(\Sigma D/(2r)-S)/b$. With $c':=\Sigma/(2rbe)$ this is
$$v=c'-\frac Sb\left(1-\frac g2\right). \tag{6}$$

**Lemma 2.** (a) $v^2\le1-g\le1/2$. (b) $g\ge(1+z^2)/2$. (c) If $b>0$ and $\frac12-\frac x4(1-z^2)\ge0$, then $v\ge\frac12-\frac x4(1-z^2)$.

Proof. (a) and (b) are contained in the above. (c) The numerator of $v$ is $N=\Sigma D/(2r)-S\ge rD/2-S=\frac r{2e}+\frac{xe}{2q}-xe$. Since $e\le1$ and $1-\frac1{2q}>0$ this is at least $\frac{1+x}2-x\left(1-\frac1{2q}\right)=\frac12-\frac x2\left(1-\frac1q\right)=\frac12-\frac x4(1-z^2)$. This is nonnegative by hypothesis and $0<b\le1$, so $v=N/b\ge N$. $\square$

When $b=0$ (which for an event off the axis means $a=0$), (6) is not available. This case occurs only in Theorem B, where only a lower bound of $v$ is used and any $v$ with $v^2\le1-g$ is admitted.

## 3. The photon

Let a photon have frame momentum $e_0+n_re_r+pe_\theta+ue_\phi$ with $n_r^2+p^2+u^2=1$, and put $n=|n_r|$, $\rho=\sqrt{u^2+p^2}=\sqrt{1-n^2}$. Isotropy in the rest frame means that the probability measure on the sphere of these directions is
$$d\mu=\frac{g}{(1-uv-ph)^2}\,\frac{d\Omega}{4\pi}, \tag{7}$$
because $1-v^2-h^2=g$ and solid angle transforms under a boost by this factor. The map $n_r\mapsto-n_r$ preserves $\mu$.

The conserved energy is $(S+bu)/\sqrt\Sigma$, the constant $K$ of the photon is $\Sigma\rho^2$ and $(r^2+a^2)E_\gamma-aJ_\gamma=S\sqrt\Sigma$. Put
$$L=\frac{2r(S+bu)}\Sigma,\qquad f(y)=\sqrt{\Delta(y)},\qquad G_\pm(y)=S+\frac{y^2-r^2}{2r}L\pm\rho f(y).$$
Then $(y^2+a^2)E_\gamma-aJ_\gamma=\sqrt\Sigma\,(S+\frac{y^2-r^2}{2r}L)$ and the radial potential of the photon is $\Sigma\,G_-(y)G_+(y)$. Polar motion separates from the radial motion in Mino time and does not limit it. By (2), $L=D$ exactly when $u=v$, and
$$L-D=\frac{2rb}\Sigma(u-v). \tag{8}$$

**Lemma 1 (sufficient conditions for escape).** Let $0<\rho<1$.
(a) If $n_r>0$, $L>0$ and $G_-(y)>0$ for all $y>r$, the photon escapes.
(b) If $n_r<0$, $L>0$ and $G_-(y_0)<0$ for some $y_0\in(r_+,r)$, the photon escapes.

Proof. In (a) the potential is positive for all $y>r$ and grows like a positive multiple of $y^4$. So $r$ increases without a turning point to infinity. In (b), $f$ is concave, so $G_-$ is strictly convex. $G_-(r)=S(1-\rho)>0>G_-(y_0)$, so $G_-$ has exactly one zero $y_1$ in $(y_0,r)$, the zero is simple, and $G_->0$ on $(y_1,\infty)$ by convexity. Where $G_-\ge0$ we have $G_+>0$ as well for $y>r_+$. So the photon moves inward to the simple zero $y_1>r_+$ of the potential, turns there, and then escapes as in (a). $\square$

**The two cuts.** $G_-(y)>0$ for $y>r$ means $L>B(y):=2r\frac{\rho f(y)-S}{y^2-r^2}$. For $y<r$, $G_-(y)<0$ means $L>B(y)$ with the same formula.

*Outer cut.* $f$ is concave with $f(r)=S$, $f'(r)=x/S=1/e$. So for $y=r+d$, $d>0$,
$$B(y)\le\frac{2r(\rho d/e-(1-\rho)S)}{d(d+2r)} .$$
The maximum of $2r(Gd-A)/(d(d+2r))$ over $d>0$ for $G,A>0$ is at $d^*=\bar q+\sqrt{\bar q^2+2r\bar q}$ with $\bar q=A/G$, and it equals $Gr/(r+d^*)$. (The derivative vanishes when $Gd^2-2Ad-2rA=0$, and there the value is $2rG/(2d+2r)$.) Here $\bar q=xe^2\tau$ with $\tau=\frac1\rho-1$. So every outward photon with
$$L>\frac\rho e\,\frac r{r+d^*},\qquad d^*=xe^2\tau+\sqrt{xe^2\tau(xe^2\tau+2r)} \tag{9}$$
escapes. The right side is positive, so $L>0$ is automatic.

*Inner cut.* Take $y_0=r_++\lambda(x-\kappa)$ with $0\le\lambda<1$. ($\lambda=0$ is allowed. Then $L>B(r_+)$ gives $L>B(y)$ for $y$ slightly above $r_+$ by continuity.) With $d=r-y_0=x(1-\lambda)(1-k)$ and $f(y_0)=x\sqrt{\lambda(1-k)(2k+\lambda(1-k))}$ a direct computation gives
$$B(y_0)=\frac{E_1+1/e}{1-d/(2r)},\qquad E_1=\frac{k+\lambda-\rho\sqrt{1+k}\sqrt{\lambda(2k+\lambda(1-k))}}{e(1-\lambda)} . \tag{10}$$
(Use $\frac{e}{(1-\lambda)(1-k)}-\frac1e=\frac{(k+\lambda)}{e(1-\lambda)}$, which follows from $e^2-(1-k)(1-\lambda)=(1-k)(k+\lambda)$, and $e/\sqrt{1-k}=\sqrt{1+k}$.) $B(y_0)>0$ since $f(y_0)<S$. So every inward photon with $L>B(y_0)$ escapes, for any choice of $\lambda$. The choice may depend on $\rho$. For fixed $\lambda$, $B(y_0)$ decreases in $\rho$. Subtracting $D=\frac1e+\frac{xe}{rq}$ gives
$$B(y_0)-D=\frac{E_1}{1-d/(2r)}+\frac{d}{(2r-d)e}-\frac{xe}{rq}. \tag{11}$$
For $\lambda=k\ell$ this has the form $k\,\frac{(1+\ell)-\rho\sqrt{1+k}\sqrt{\ell(2+\ell(1-k))}}{e(1-k\ell)(1-d/2r)}+O(x)$ with an explicit remainder. So it can be divided by $\sigma$ without loss as $\sigma\to0$, because $k/\sigma=zs$.

## 4. The main term

The set $u>v$ has $\mu$-measure $1/2$: in the rest frame it is a half sphere, since the functional $k^\phi-vk^0$ on photon momenta vanishes on the source velocity. By reflection its outward and inward halves have measure $1/4$ each.

For $0\le c<1$, $0\le w<1$ let
$$F(c,w^2)=\frac1{2\pi}\int_0^1\arcsin\left(c\sqrt{\frac{1-y}{1+y}}\right)dM_w(y),\quad M_w(y)=\frac{(1-w^2)y}{1-w^2y^2},$$
and $F(-c,w^2)=-F(c,w^2)$.

**Lemma 3.** Let $w=h/\sqrt{1-v^2}$, so $1-w^2=g/(1-v^2)$ and $w^2\le1/2$.
(a) $\mu(n_r>0,\ u>v\rho)=\frac14+F(v,w^2)$.
(b) $F$ increases in $c$. For $c\ge0$ it decreases in $w^2$.
(c) With $B_\pm=\frac{1\pm w}{1\mp w}$,
$$F(c,w^2)=\frac1{2\pi}\left[-\arcsin c+\sum_\pm\frac c{\sqrt{B_\pm+c^2}}\arctan\sqrt{\frac{B_\pm+c^2}{1-c^2}}\right],\qquad F(\tfrac12,\tfrac13)=P_*-\tfrac12 .$$

Proof. (a) Let $v\ge0$. Boost along $e_\phi$ with speed $v$. The new components are
$$t=\frac{u-v}{1-uv},\quad y=\frac{p\sqrt{1-v^2}}{1-uv},\quad n'=\frac{n_r\sqrt{1-v^2}}{1-uv},$$
and the source now has velocity $w$ along $e_\theta$. So $\mu$ has density $\frac1{4\pi}\frac{1-w^2}{(1-wy)^2}$ with respect to the new solid angle, which on $n'>0$ is $dt\,dy/n'$. The set $u>v$ is $t>0$ and contributes $1/4$. On $v\rho<u\le v$ (for $v>0$) we have $u>0$ and $u^2(1-v^2)>v^2p^2$. With $u=\frac{t+v}{1+vt}$ and $p=\frac{y\sqrt{1-v^2}}{1+vt}$ this is $|y|<1+t/v$, $-v<t\le0$. Integrating $dt/\sqrt{1-y^2-t^2}$ over $-v(1-|y|)<t<0$ gives $\arcsin\left(v\sqrt{\frac{1-|y|}{1+|y|}}\right)$. Adding the values at $y$ and $-y$ gives $F(v,w^2)$, since $M_w'(y)$ is the mean of $\frac{1-w^2}{(1\mp wy)^2}$. For $v<0$ apply the case $|v|$ to the complement after $u\mapsto-u$. It gives $\frac12-(\frac14+F(|v|,w^2))$.
(b) Monotonicity in $c$ is clear from the integrand. For $c\ge0$ integrate by parts: $F=\frac1{2\pi}\int_0^1M_w\,d\left(-\arcsin(c\sqrt{(1-y)/(1+y)})\right)$ with a nonnegative measure of total mass $\arcsin c$, and
$$\frac{\partial M_w}{\partial(w^2)}=-\frac{y(1-y^2)}{(1-w^2y^2)^2}\le0. \tag{12}$$
(c) In the last integral put $y=\frac{1-t^2}{1+t^2}$. Then $F=\frac1{2\pi}\int_0^1\frac{(1-w^2)(1-t^4)}{(1+t^2)^2-w^2(1-t^2)^2}\frac{c\,dt}{\sqrt{1-c^2t^2}}$. The denominator is $(1-w^2)(1+B_+t^2)(1+B_-t^2)$ and $B_+B_-=1$. So the rational factor is $\frac{1-t^4}{(1+B_+t^2)(1+B_-t^2)}=-1+\sum_\pm\frac1{1+B_\pm t^2}$. With $ct=\sin\chi$ each term is elementary. For $c=\frac12$, $w^2=\frac13$ we have $B_\pm=2\pm\sqrt3$, $B_\pm+\frac14=b_\pm^2/4$ and $\arcsin\frac12=\frac\pi6$, which gives the last statement. $\square$

**Lemma 4 (lower bounds of the main term).**
(a) If $v\ge v_0\ge0$ and $g\ge g_0$, then $F(v,w^2)\ge F\left(v_0,1-\frac{g_0}{1-v_0^2}\right)$. If $v\ge-v_0$ with $v_0\ge0$ and $w^2\ge w_0^2$, then $F(v,w^2)\ge-F(v_0,w_0^2)$.
(b) If $b>0$ and $x<1$, then with $Z=\min(z^2,\frac12)$
$$F(v,w^2)\ge F\left(\tfrac12,1-\tfrac23(1+Z)\right)-\frac x{12},\qquad F\left(\tfrac12,1-\tfrac23(1+Z)\right)\ge F(\tfrac12,\tfrac13).$$

Proof. (a) $w^2=1-\frac g{1-v^2}\le1-\frac{g_0}{1-v_0^2}$, and Lemma 3(b). The second part follows from oddness.
(b) By Lemma 2, $v\ge v_0:=\frac12-\frac x4(1-z^2)\in(\frac14,\frac12]$ and $g\ge g_0:=\frac{1+Z}2$. By (a), $F(v,w^2)\ge\Phi(v_0)$ with $\Phi(c)=F(c,1-\frac{g_0}{1-c^2})$. For $c\in[v_0,\frac12]$ the second argument $\omega$ lies in $[0,\frac12]$, because $\frac12\le g_0\le\frac34\le1-c^2$. We bound $\Phi'$. First, $\partial_cF\le\frac1{2\pi}\frac1{\sqrt{1-c^2}}\le\frac1{2\pi}\frac2{\sqrt3}<0.184$, because $M_w$ has total mass one. Second, by (12) and $(1-y^2)\le(1-y^2/2)^2$ we have $|\partial_{w^2}F|\le\frac1{2\pi}\arcsin\frac12=\frac1{12}$. Third, $|\omega'(c)|=\frac{2cg_0}{(1-c^2)^2}\le\frac{3/4}{9/16}=\frac43$. So $0\le\Phi'\le0.184+\frac19<\frac13$ and $\Phi(v_0)\ge\Phi(\frac12)-\frac13\cdot\frac x4$. Finally $1-\frac23(1+Z)\le\frac13$ and $F$ decreases in $w^2$. $\square$

## 5. First bound

Let $b>0$. By (9) and (8), an outward photon escapes if $u>\rho z_1$, where, by (6),
$$v-z_1=\frac{c'd^*}{r+d^*}+\frac Sb\left(\tau+\frac g2\right)>0. \tag{13}$$
(Write (9) as $u>\left[\frac\rho e\frac r{r+d^*}\frac\Sigma{2r}-S\right]/b$ and divide by $\rho$.)

**Lemma 5 (outward gain).** Let $u=\rho\cos\alpha$, $p=\rho\sin\alpha$. The outward escaping measure is at least $\frac14+F(v,w^2)+X$ with
$$X=\frac1{4\pi}\int_0^1dn\int_{\max(z_1,-1)}^{v}\frac{2g(A^2+H^2)}{(A^2-H^2)^2}\frac{d\xi}{\sqrt{1-\xi^2}},\quad A=1-v\rho\xi,\ \ H^2=h^2\rho^2(1-\xi^2).$$
Proof. The set $\cos\alpha>v$ has measure $\frac14+F(v,w^2)$ by Lemma 3(a). The set $z_1<\cos\alpha\le v$ is disjoint from it. In the coordinates $(n,\alpha)$ solid angle is $dn\,d\alpha$. Put $\xi=\cos\alpha$ and add the densities at $\alpha$ and $-\alpha$. $\square$

**Lemma 6 (inward loss).** Let $\lambda(\psi)\in[0,1)$ be any piecewise constant function on $[0,\frac\pi2]$ and let $\rho_0(\psi)=\sqrt{1-n_0(\psi)^2}$, where $n_0(\psi)$ is any upper bound for $n$ on the inward directions $u>v$ with $n=\sqrt{1-u^2}\cos\psi$. Let $\Lambda=\max(0,\frac\Sigma{2rb}(B(y_0)-D))$ with $\rho=\rho_0(\psi)$. Let $T=\frac\Lambda{1-v(v+\Lambda)}$ if $v+\Lambda<1$ and $T=1$ otherwise. Then the inward escaping measure is at least $\frac14-Y$ with
$$Y=\frac1{4\pi}\int_0^{\pi/2}T(\psi)\,\frac{2(1-w^2)(1+w^2\sin^2\psi)}{(1-w^2\sin^2\psi)^2}\,d\psi .$$
Proof. Use the axis $e_\phi$ as polar axis: $|n_r|=\sqrt{1-u^2}\cos\psi$, $p=\sqrt{1-u^2}\sin\psi$, $|\psi|<\frac\pi2$. The boost of Lemma 3 changes $n_r$ and $p$ by the same factor, so it keeps $\psi$ and maps $u$ to $t=\frac{u-v}{1-uv}$. The new solid angle is $dt\,d\psi$. Inward photons with $u>v$ that do not escape have $L\le B(y_0)$ for the actual $\rho\ge\rho_0$, hence for $\rho_0$, because $B(y_0)$ decreases in $\rho$. By (8), $0<u-v\le\Lambda$. As $t$ increases in $u$, $0<t\le T$. The density is $\frac1{4\pi}\frac{1-w^2}{(1-wy)^2}$ with $y=\sqrt{1-t^2}\sin\psi$. Its sum over $\pm\psi$ is $\frac{2(1-w^2)(1+w^2y^2)}{(1-w^2y^2)^2}$ and this increases with $y^2\le\sin^2\psi$. $\square$

In the checker $n_0=\sqrt{1-\max(v,0)^2}\cos\psi$. For $v\ge0$ this bounds $n$ since $u>v$. For $v<0$ it bounds $n$ since $\sqrt{1-u^2}\le1$.

**Theorem A.** If $b>0$ then $P\ge\frac12+F(v,w^2)+X-Y$. $\square$

At the horizon end $X$ and $Y$ are of size $\sigma$. All the formulas above can be divided by $\sigma$ in closed form: $d^*/\sigma=\sigma e^2\tau+\sqrt{e^2\tau(\sigma^2e^2\tau+2r)}$, $S/\sigma=\sigma e$ and $k/\sigma=zs$. This is why one finite cover reaches $\sigma=0$.

## 6. Second bound

It removes $v$ almost completely and also covers $b=0$. By (7) and rotation, the law of $n$ is explicit: integrating $\alpha$ out,
$$\mu(n_r>0,\ n\in dn)=\tfrac12\eta_g(n)\,dn,\qquad \eta_g(n)=\frac g{(g+(1-g)n^2)^{3/2}},\qquad\int_0^1\eta_g=1, \tag{14}$$
since $\int_0^{2\pi}\frac{d\alpha}{(1-m\cos\alpha)^2}=\frac{2\pi}{(1-m^2)^{3/2}}$ with $m^2=\rho^2(v^2+h^2)$ and $1-m^2=g+(1-g)n^2$. The same holds for $n_r<0$.

**Lemma 7.** $\eta_g(n)$ decreases in $n$. For fixed $n$, as a function of $g\in(0,1]$ it first increases and then decreases. So on $g_1\le g\le g_2$ it is at least $\min(\eta_{g_1}(n),\eta_{g_2}(n))$.
Proof. $\partial_g\log\eta_g$ has the sign of $n^2-\frac g2(1-n^2)$, which decreases in $g$. $\square$

**Lemma 8.** Fix $n\in(0,1)$, put $m=\rho\sqrt{1-g}$ and let $-1\le\xi\le1$, $\vartheta=\arccos(\xi)/\pi$. Let $\ell$ be the conditional probability of $\cos\alpha\le\xi$ given $n$ (outward or inward). Define $\ell_0=1-\vartheta$ if $\xi\le0$ and $\ell_0=1-\vartheta(1-m^2)^{3/2}$ if $\xi>0$.
(a) If $v\ge0$ then $\ell\le\ell_0$.
(b) If $v<0$ then $\ell\le\ell_0\left(1-\frac{\rho|v|}{1-\rho\bar h}\right)^{-2}$ with $\bar h=\sqrt{1-g}$, whenever the bracket is positive.
(c) Always $\ell\le(1-\vartheta)\frac{(1+m)^2}{\sqrt{1-m^2}}$.
Proof. Given $n$, the density of $\alpha$ is $\delta(\alpha)/I$ with $\delta=(1-\rho v\cos\alpha-\rho h\sin\alpha)^{-2}$, $I=2\pi(1-m^2)^{-3/2}$. We may take $h\ge0$, since the sets are symmetric in $\alpha$.
(c) $\delta\le(1-m)^{-2}$ on a set of length $2\pi(1-\vartheta)$.
(a), case $\xi\le0$. On the lost set $\cos\alpha\le0$, so $\delta\le\delta_0:=(1-\rho h\sin\alpha)^{-2}$. And $I\ge I_0:=2\pi(1-\rho^2h^2)^{-3/2}$, the total of $\delta_0$. So $\ell\le\ell^0$, the value for $v=0$. With $\alpha'=\pi-\alpha$ the mean of $\delta_0$ at $\pm\alpha'$ increases in $\alpha'\in[0,\frac\pi2]$. So its mean over $[0,\pi(1-\vartheta)]$ is at most the mean over $[0,\frac\pi2]$, which is $I_0/2\pi$. Thus $\ell^0\le1-\vartheta$.
(a), case $\xi>0$. On the kept set $\cos\alpha>0$, so the mean of $\delta$ at $\pm\alpha$ is at least $(1-\rho v\cos\alpha)^{-2}\ge1$ by convexity. The kept mass is at least $2\pi\vartheta$, a fraction $\vartheta(1-m^2)^{3/2}$ of $I$.
(b) For $v<0$ we have $1-\rho v\cos\alpha-\rho h\sin\alpha\ge(1-\rho h\sin\alpha)\left(1-\frac{\rho|v|}{1-\rho\bar h}\right)$, as $h\le\bar h$. So $\delta\le\delta_0$ times the stated factor. Again $I\ge I_0$. The value $\ell^0$ for $v=0$ is at most $\ell_0$ by (a) and by $m\ge\rho h$. $\square$

**Theorem B.** For $n\in(0,1)$ let $T_o$ be the right side of (9) and $T_i=B(y_0)$ from (10) with any $\lambda\in[0,1)$. Outward (inward) photons with $S+bu>\frac{\Sigma}{2r}T_o$ (respectively $T_i$) escape. For $b>0$ this is $\cos\alpha>\xi_{o,i}$, $\xi_{o,i}=\frac{\Sigma T_{o,i}/(2r)-S}{b\rho}$. With $\ell_{o,i}$ any upper bound from Lemma 8 for the lost fraction at $\xi_{o,i}$ (0 below $-1$, and 1 above $1$),
$$P\ge\frac12\int_0^1\eta_g(n)\left[(1-\ell_o)_++(1-\ell_i)_+\right]dn. \tag{15}$$
For $b=0$ all photons with given $n$ escape or none, and (15) holds with $\xi=-\infty$ or $+\infty$. $\square$

## 7. The cover for $r\le24$

By (5) it is enough to treat $(\sigma,z,s,\zeta)\in[0,4.8]\times[0,1]^3$, since $4.8^2>23$. The file `cover.bin` contains a subdivision tree of this box. The interval $[0,4.8]$ is first divided into 55 pieces. After that each step halves one side of a box. So the leaves cover the whole box by construction, whatever the file contains. There are 864,473 leaves. For each leaf the checker verifies one of three statements for all sources with parameters in the leaf.

* No source (169,683 leaves). One of these necessary conditions fails on the whole leaf: (4), $k\le1/\sqrt2$, $\kappa\le1$, $g\le1$, $v^2\le1-g$.
* First bound (527,189 leaves, all with $\sigma\le1.4125$ and $b>0$). $F(v,w^2)-F(\frac12,\frac13)+X-Y\ge0.04\,\sigma$, verified after division by $\sigma$.
* Second bound (167,601 leaves, $\sigma\ge1.4125$). The right side of (15) is at least $P_*+0.04$.

Both leaf statements imply the Theorem on the leaf. In detail:

*Main term.* A lower bound for $(F(v,w^2)-F(\frac12,\frac13))/\sigma$ is the larger of two numbers. The first comes from Lemma 4(a) at the ends of the enclosures of $v,g,w^2$. The second is $\max(0,F(\frac12,1-\frac23(1+Z))-F(\frac12,\frac13))/\sigma_{\max}-\sigma_{\max}/12$ from Lemma 4(b), used if $x<1$. It is finite for leaves that touch $\sigma=0$.

*Outward gain.* $[0,1]$ is divided into 20 equal cells in $n$. On a cell (13) is bounded below by its value at the smallest $\tau$, as $d^*$ increases with $\tau$. The $\xi$-interval of that length (shortened where it would pass below $-0.95$) is divided into three equal parts. On each part the integrand is bounded below with the largest $A^2$ and the smallest $H^2$.

*Inward loss.* $[0,\frac\pi2]$ is divided into 10 cells, equal in $\tan(\psi/2)$. The test radius $\lambda$ on each cell is picked by ordinary floating point. This choice does not affect validity.

*Second bound.* $[0,1]$ is divided into 32 cells in $n$. On each cell $\eta_g$ is bounded by Lemma 7, $\xi_o$ and $\xi_i$ are bounded above, and Lemma 8 is applied.

*Arithmetic.* All enclosures are intervals with binary64 ends. The operations $+,-,\times,/,\sqrt{\ }$ are correctly rounded in IEEE arithmetic with rounding to nearest, and each result is moved outward by one unit in the last place. The arctangent is computed from three exact half-angle steps and an alternating series with 13 terms, with the remainder $0.2^{27}/27$ added. No library value of a transcendental function enters a bound, and $\pi$ is an interval. A box that can contain $b=0$ gives an infinite upper end in a quotient, which weakens the bound and never strengthens it. A result that is not a number counts as a failure.

*Marginal and extreme cases.* Marginal stability is equality in (4) and is included. The case $a=1$ is $s=0$ or $z=0$. The case $a=0$ is $\kappa=1$, which by (4) is excluded for all first-bound leaves (the checker verifies $b>0$ there, and $b=0$ only at $\zeta=1$ or $\kappa=1$). Polar turning points are $h=0$ and are included.

## 8. The range $r\ge24$

Here $b\le1$, $\Sigma\le r^2+1$ and $S^2\ge(r-1)^2-1\ge(r-2)^2$. So $L\ge\frac{2r(S-1)}{\Sigma}\ge\frac{2r(r-3)}{r^2+1}$, which increases with $r$ and exceeds $\sqrt2$ at $r=24$. By (4), $(x/S)^2=1+k^2/e^2<2$. The right side of (9) is below $\rho/e<\sqrt2$. So all outward photons escape. At $y_0=r/2>r_+$, using $S\le r$ and $f(r/2)^2\ge(\frac r2-1)^2-1=\frac{r^2}4-r$,
$$\frac{G_-(r/2)}r\le1-\frac34\,\frac{r(r-3)}{r^2+1}-\frac\rho2\sqrt{1-\frac4r}<0\qquad(\rho\ge\tfrac45).$$
The middle expression decreases in $r$ and is negative at $r=24$, $\rho=\frac45$. So inward photons with $n\le\frac35$ escape. By (14) and Lemma 7 they have measure at least $\frac12\cdot\frac35$. Hence $P\ge\frac12+\frac3{10}=\frac45>P_*+\frac1{25}$. The two inequalities at $r=24$ are checked in exact arithmetic (claim 3). With section 7 this proves the Theorem. $\square$

## 9. $P_*$ is the infimum

This is due to the proposal. Here is a short argument. Take $\kappa=x^2$, $W^2=2r^2(1-4x)$, $\theta=\frac\pi2$ and $x\to0$. Then $k=x$, $z^2=4x+O(x^2)$, the left side of (4) is $\frac54x^2+O(x^3)$ and the right side is $4x^2+O(x^3)$, so the source is stable. By (6) and (1), $v\to\frac12$, $g\to\frac12$ and $h^2\to\frac14>0$. So the source exists, and $E=WD/(2r)\to\frac1{\sqrt2}<1$. Also $L\to2u$ uniformly. The outer threshold $\sup_{y>r}B(y)$ tends to $\rho$ for each $\rho<1$: it is at most the right side of (9), which tends to $\rho$, and at least $B(r+\sqrt x)\to\rho$. The inner threshold $\inf_{y<r}B(y)$ tends to 1: it is at most $B(r_+)\to1$. It is at least 1, because $f'\ge1$ gives $S-\rho f(r-d)\ge d$, and $r^2-(r-d)^2\le2rd$. By dominated convergence $P$ tends to the measure of $\{n_r>0,u>\rho/2\}\cup\{n_r<0,u>\frac12\}$ for $v=h=\frac12$. By Lemma 3 this is $\frac14+F(\frac12,\frac13)+\frac14=P_*$. (Failure to satisfy the thresholds means capture, up to sets of measure zero.) By the Theorem the value $P_*$ is never attained.

The order $\sqrt{r-1}$ in the Theorem cannot be improved near the horizon end. The proposal shows $P=P_*+A_*\sqrt x+o(\sqrt x)$ on this family with $A_*\simeq0.07698$. So the constant $\frac1{25}$ cannot be raised above $A_*$. We do not determine the best constant.

## 10. Status of the proof

Sections 2 to 6, 8 and 9 are proved by hand. Section 7 depends on the correctness of the interval program `verify.py` and of binary64 arithmetic. The program does not rerun the search that produced the tree.
E
grep -n ";" out/proof.md | head; cd out && (time OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py) > check_output.txt 2> ../work/time.txt; cat check_output.txt; grep real ../work/time.txt
````

### TOOL RESULT  2026-12-27T13:18:51

````
cache file: /PAPERS/2603.15073.txt (1346 lines)
# The Evolution of Computer-Assisted Proof In Analysis

arXiv:2603.15073 (fetched 2026-12-27)

## Abstract
cache file: /PAPERS/2308.13766.txt (1568 lines)
# Photon escape cones, physical and optical metrics, asymptotic and near-horizon physics

arXiv:2308.13766 (fetched 2026-12-27)

## Abstract
CLAIM 1: PASS  source and photon identities, exact rational arithmetic, 300 random cases  [0 s]
  P_* in [0.5396467581267844, 0.5396467581267860]
CLAIM 2: PASS  interval enclosures and P_* against 50-digit arithmetic  [1 s]
CLAIM 3: PASS  r>=24: P>=4/5, exact inequalities at r=24  [1 s]
  leaves by type (first bound small, first bound, second bound, no source): [11, 527178, 167601, 169683]
CLAIM 4: PASS  r<=24: P>=P_*+0.04min(sqrt(r-1),1), 864473 leaves tested, 0 failed, tree complete: True  [38 s]
  150 sources, 1200000 rays: wrongly counted rays 0, unresolved 201
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0031.  proof bound minus sampled value: largest -0.0002
CLAIM 5: PASS  independent rest-sky sampling with quartic roots (test, not part of the proof)  [42 s]
CLAIM 6: PASS  negative controls are rejected  [43 s]
ALL PASS
real	0m43.526s
````

### TOOL CALL Bash  2026-12-27T13:19:25

````
command:
cd /WORK/PC-9010605; sed -i 's/computed from three exact half-angle steps/computed from three half-angle steps in interval arithmetic/' out/proof.md
(timeout 600 python3 -I out/src/drive.py work/tree2 > out/runs/search.log 2>&1; python3 -I out/src/pack.py work/tree2 work/cover2.bin > work/pack2.log 2>&1; cmp work/cover2.bin out/cover.bin && echo SAME >> work/pack2.log) &
cat > out/README.md <<'E'
# Photon escape floor for stable spherical Kerr orbiters: the answer is yes

**Theorem.** Take any stable (or marginally stable) spherical timelike geodesic of Kerr with $0\le a\le1$, $r>1+\sqrt{1-a^2}$, and any event on it off the axis. The fraction $P$ of isotropically emitted photons that reach future null infinity satisfies

$$P\ \ge\ P_*+\tfrac1{25}\min(\sqrt{r-1},1),\qquad P_*=\frac5{12}+\frac1{2\pi}\sum_\pm\frac{\arctan(b_\pm/\sqrt3)}{b_\pm},\quad b_\pm=\sqrt{9\pm4\sqrt3}.$$

So $P>P_*=0.539646758\ldots$ for every source of the question. $P_*$ is the infimum and it is never attained. The whole question is settled, with an explicit margin.

## Claims

1. The source and photon identities behind the reduction hold (proof.md, sections 2 and 3, exact rational test).
2. The interval enclosures used are correct, and $P_*$ lies in $[0.5396467581267844,\,0.5396467581267860]$.
3. For $r\ge24$, $P\ge4/5$ (proof.md, section 8). This bound is from the proposal.
4. For $r_+<r\le24$, $P\ge P_*+0.04\min(\sqrt{r-1},1)$. This follows from Theorems A and B of proof.md and a cover of the parameter set by 864,473 boxes, each checked in outward rounded interval arithmetic.
5. An independent test agrees: 150 random sources, 1,200,000 rays from the rest sky, classified by the roots of the unfactored photon quartic. No ray counted as escaping in the proof is captured. This is a test and not part of the proof.
6. Negative controls (a larger constant, a damaged certificate, a wrong leaf label) are rejected.

## Reproduce

`python3 -I verify.py` in this folder. It needs numpy and mpmath, runs in about 45 seconds on one core and exits with 0 only if all claims pass. It reads the certificate `cover.bin` and does not rerun the search. The expected output is in `check_output.txt`.

The search that produced the certificate: `python3 -I src/drive.py TREEDIR`, then `python3 -I src/pack.py TREEDIR cover.bin` (a few minutes with 12 processes).

## What is new and what is not

The question, the reduction to the Carter frame, the function behind $P_*$, the sharpness of $P_*$ as a limit, an unspecified neighbourhood of the horizon end without violations, and $P\ge4/5$ for $r\ge24$ are from the proposal (issue #10605, Zhang and Cui). It states that the middle region is unresolved. New here are two explicit lower bounds that together work for all $r\le24$ (one of them uniformly down to the horizon end), the cover, and the quantitative margin. The equatorial limit $0.5464\ldots$ is due to Igata, Nakashi and Ogasawara and to Gates, Hadar and Lupsasca.

## What stays open

The best constant in place of $1/25$. The expansion in the proposal shows that it is at most about $0.07698$. The proof for $r\le24$ is computer assisted. Sources on the axis, unstable orbits, plunging orbits and averages over an orbit are not treated.

## Files

`proof.md` (full proof), `verify.py` (checker), `cover.bin` (certificate), `check_output.txt`, `log.md`, `sources.md`, `src/` (search code), `runs/search.log` (search log).
E
cat >> out/log.md <<'E'

## 2026-12-27 12:53 to 13:35 UTC Proof
- 12:58 UTC. Split the escape probability around the plane u=v. The main term is a closed form, the remaining gain and loss are one-dimensional integrals of size sqrt(r-1).
- 13:01 UTC. A second set of box coordinates with the azimuthal velocity as a variable needed far more boxes. Dropped.
- 13:08 UTC. Found a second bound from the radial marginal and the conditional azimuth law. It works from r-1 about 2 upwards.
- 13:14 UTC. One four-parameter box suffices for r<=24. The first bound is divided by sqrt(r-1), so the cover reaches the horizon end.
- 13:35 UTC. The cover with margin 0.04 min(sqrt(r-1),1) is complete with 864,473 leaves. The checker passes in about 45 seconds.
- A high-resolution test flagged 2 of 2,160,000 rays. Both were tangential rays whose quartic root coincides with the emission radius up to rounding. Such rays are now reported as unresolved.
- Random tests of the certificate: no source in 4,800,000 points of boxes labelled empty, and all leaf bounds stayed below the bounds at sampled sources.
- Repeated the public issue search, the citing-paper lists of arXiv 1910.12682 and 2010.07330, and web searches for papers, theses, personal pages and records. No earlier or competing answer found. The proposal repository still has one commit.
E
cat >> out/sources.md <<'E'

## Opened while writing the proof
- https://github.com/DelicateNorman/inclined-kerr-flashes : proof.md, all sections. Taken: reduction, function F, value and sharpness of P_*, expansion coefficient 0.07698, bound for r>=24.
- Lists of papers that cite arXiv 1910.12682 and arXiv 2010.07330 (titles only). No title states a bound for inclined orbits.
E
grep -n ";" out/*.md; date -u; sleep 20; python3 -c "import platform,numpy,mpmath;print(platform.python_version(),numpy.__version__,mpmath.__version__)"
````

### TOOL CALL Bash  2026-12-27T13:19:38

````
command:
cd /WORK/PC-9010605; cat > work/res.py <<'E'
import json
d=dict([setup field],claim="full solution",
title="Yes: every stable spherical Kerr orbiter has P >= P_* + 0.04 min(sqrt(r-1),1), so P_* is the infimum",
open_part="The whole question: is P >= P_* for every stable spherical timelike Kerr geodesic and every off-axis event? The proposal settled an unspecified neighbourhood of the horizon end and r >= 24, and left the region between unresolved.",
builds_on="#10605 (the proposal itself: Carter-frame reduction, the value P_* and its sharpness, P >= 4/5 for r >= 24)",
result="The answer is yes. For every stable or marginally stable spherical timelike geodesic of Kerr with $0\\le a\\le 1$ and $r>1+\\sqrt{1-a^2}$, and every event on it off the axis, the escaping fraction satisfies $P\\ge P_*+\\frac{1}{25}\\min(\\sqrt{r-1},1)$. Hence $P>P_*=0.539646758...$ always, and with the sharp limit from the proposal $P_*$ is the infimum and is never attained. The proof splits $P$ around the plane $u=v$ of the source velocity: $P\\ge \\frac12+F+X-Y$, where $F$ is a closed form that is at least its corner value $P_*-\\frac12$ up to $O(r-1)$, $X$ is an outward gain and $Y$ an inward loss, both of order $\\sqrt{r-1}$ and given by explicit one-dimensional integrals. For larger radii a second bound uses only the radial marginal of the rest sky and a comparison lemma for the azimuth. For $r\\le 24$ the two bounds are verified on a cover of the four-parameter source set by 864,473 boxes in outward rounded interval arithmetic, and the cover includes the horizon end because the first bound is divided by $\\sqrt{r-1}$. For $r\\ge 24$ the proposal's bound $P\\ge 4/5$ is proved again.",
checker_note="verify.py expands the subdivision tree in cover.bin (a cover by construction), bounds every leaf with outward rounded intervals without rerunning the search, and finishes in about 45 seconds on one core. It also tests the enclosures against 50-digit arithmetic, compares with 1,200,000 rays classified by the roots of the unfactored photon quartic, and rejects damaged inputs.",
sources=["X. Zhang and Z. Cui, Photon escape from inclined Kerr orbiters, https://github.com/DelicateNorman/inclined-kerr-flashes, proof.md: the problem, reduction, P_*, sharpness, far region",
"E. Teo, arXiv 2007.04022, https://arxiv.org/abs/2007.04022, sections 3 and 4.1: spherical orbits and radial stability",
"T. Igata, K. Nakashi, K. Ogasawara, arXiv 1910.12682, https://arxiv.org/abs/1910.12682, Eq. (51): equatorial limit 0.5464",
"D. Gates, S. Hadar, A. Lupsasca, arXiv 2010.07330, https://arxiv.org/abs/2010.07330, Eq. (80): exact equatorial limit",
"K. Ogasawara, T. Igata, arXiv 2011.04380, https://arxiv.org/abs/2011.04380, conclusion: off-equatorial escape probability announced for a later paper",
"arXiv 2111.03243, https://arxiv.org/abs/2111.03243, introduction: P above 50 percent for stable equatorial circular orbits",
"arXiv 2211.09344, https://arxiv.org/abs/2211.09344, conclusion: emitters off the equatorial plane left to future work",
"J. Goodchild, https://doi.org/10.5281/zenodo.23136851, Results 8 and 9: horizon limit for zero-angular-momentum emitters"],
software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
notes=["Method: closed main term plus gain minus loss near the horizon, radial-marginal bound farther out, interval cover of four parameters for r<=24, analytic bound for r>=24",
"Hypotheses: 0<=a<=1, constant r>r_+, R''(r)<=0 with equality allowed, event off the axis. The condition 0<E<1 is not needed",
"The part r<=24 is computer assisted and relies on IEEE binary64 rounding",
"Open: the best constant in place of 1/25. The expansion in the proposal shows it is at most about 0.07698",
"Closest earlier result: proposal #10605, which has P>P_* only for r-1 below an unspecified number and P>=4/5 for r>=24. New: all radii between, with an explicit margin down to the horizon end"],
[setup field])
assert len(d['title'])<=110 and ';' not in json.dumps(d), len(d['title'])
json.dump(d,open('out/summary.json','w'),indent=1); print(len(d['title']))
E
python3 work/res.py; sleep 75; tail -n 2 out/runs/search.log; cat work/pack2.log; grep -c mode out/runs/search.log; python3 -I /TOOLS/list_issues.py PC-9010605 | head -3; rm -rf out/__pycache__ out/src/__pycache__; ls -la out out/src out/runs; date -u
````

### TOOL RESULT  2026-12-27T13:19:45

````
Sun Dec 27 13:19:25 UTC 2026
3.12.9 2.3.4 1.4.1
````

### TOOL RESULT  2026-12-27T13:21:01

````
100
3.5 4 mode 2 boxes 467 leaves 234 depth 15 time 1
4 4.8 mode 2 boxes 473 leaves 237 depth 14 time 1
1728891 864473 [198352 235411 245179 185476     11 527178 167601 169683] 279440
SAME
55
0 issue(s) name PC-9010605
out:
total 364
drwxrwxr-x 4 user user   4096 Dec 27 13:21 .
drwxrwxr-x 8 user user   4096 Dec 27 13:03 ..
-rw-rw-r-- 1 user user   3019 Dec 27 13:19 README.md
-rw-rw-r-- 1 user user    842 Dec 27 13:18 check_output.txt
-rw-rw-r-- 1 user user 279440 Dec 27 13:14 cover.bin
-rw-rw-r-- 1 user user   2635 Dec 27 13:19 log.md
-rw-rw-r-- 1 user user  23444 Dec 27 13:19 proof.md
-rw-rw-r-- 1 user user   3953 Dec 27 13:19 summary.json
drwxrwxr-x 2 user user   4096 Dec 27 13:19 runs
-rw-rw-r-- 1 user user   2472 Dec 27 13:19 sources.md
drwxrwxr-x 2 user user   4096 Dec 27 13:14 src
-rw-rw-r-- 1 user user  25489 Dec 27 13:18 verify.py

out/runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 27 13:19 .
drwxrwxr-x 4 user user 4096 Dec 27 13:21 ..
-rw-rw-r-- 1 user user 3143 Dec 27 13:20 search.log

out/src:
total 20
drwxrwxr-x 2 user user 4096 Dec 27 13:14 .
drwxrwxr-x 4 user user 4096 Dec 27 13:21 ..
-rw-rw-r-- 1 user user  961 Dec 27 13:14 drive.py
-rw-rw-r-- 1 user user  746 Dec 27 13:14 pack.py
-rw-rw-r-- 1 user user 2298 Dec 27 13:10 search.py
Sun Dec 27 13:21:01 UTC 2026
````

## ASSISTANT  2026-12-27T13:21:06

The regenerated certificate is byte-identical to the shipped one. My log entries carry times I estimated, some of them later than the actual clock, so I'm correcting them from the file timestamps.

### TOOL CALL Bash  2026-12-27T13:21:08

````
command:
cd /WORK/PC-9010605; ls -l --time-sort=yes --time-style=+%H:%M work/*.py work/*.log work/tree/032.bin out/cover.bin 2>/dev/null | awk '{print $6,$7}' | tail -40 | tr '\n' ' '
````

### TOOL RESULT  2026-12-27T13:21:08

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-27T13:21:10

````
command:
cd /WORK/PC-9010605; stat -c '%y %n' work/*.py work/drive.log work/st1.log work/hi3.log out/cover.bin | cut -c12-16,36- | sort
````

### TOOL RESULT  2026-12-27T13:21:10

````
12:55 work/t1.py
12:56 work/t2.py
12:57 work/t3.py
12:59 work/t4.py
13:03 work/t5.py
13:04 work/t6.py
13:05 work/search1.py
13:05 work/t7.py
13:07 work/core.py
13:10 work/drive.py
13:12 work/pack.py
13:13 work/hi.py
13:13 work/hi3.log
13:13 work/tc.py
13:14 out/cover.bin
13:14 work/dbg.py
13:14 work/drive.log
13:14 work/vdbg.py
13:15 work/st1.log
13:15 work/stress.py
13:19 work/res.py
````

### TOOL CALL Bash  2026-12-27T13:21:18

````
command:
cd /WORK/PC-9010605; python3 - <<'E'
p='out/log.md'; s=open(p).read()
i=s.index("## 2026-12-27 12:53 to 13:35 UTC Proof")
h,t=s[:i],s[i:]
for a,b in [("12:53 to 13:35 UTC Proof","12:53 to 13:21 UTC Proof (times from file timestamps, to the minute)"),("- 12:58 UTC. Split","- 12:57 UTC. Split"),("- 13:08 UTC. Found","- 13:04 UTC. Found"),("- 13:14 UTC. One four","- 13:05 UTC. One four"),("- 13:35 UTC. The cover","- 13:14 UTC. The cover"),("- A high-resolution","- 13:14 UTC. A high-resolution"),("- Random tests","- 13:15 UTC. Random tests"),("- Repeated","- 13:15 UTC. Repeated")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
t+="- 13:20 UTC. Ran the search again from the files in src/. The certificate came out byte for byte the same.\n- 13:21 UTC. Last public issue search: no issue names this problem.\n"
open(p,'w').write(h+t)
n=open('notes.md').read()
for a,b in [("## 12:58 UTC","## 12:57 UTC"),("## 13:08","## 13:04"),("## 13:14 UTC One","## 13:05 UTC One"),("## 13:30 UTC","## 13:12 UTC"),("## 13:35 UTC","## 13:14 UTC")]: n=n.replace(a,b)
open('notes.md','w').write(n+"\nDONE 13:2x UTC: deliverables written, [setup value] full solution.\n")
E
sed -n '/12:53 to/,$p' out/log.md | cut -c1-110; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|;" out/*.md out/summary.json out/runs/search.log | head
rm -rf /tmp/chk && cp -r out /tmp/chk && cd /tmp/chk && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > o.txt; echo exit $?; diff <(sed 's/\[[0-9]* s\]//' o.txt) <(sed 's/\[[0-9]* s\]//' check_output.txt) && echo identical; rm -rf /tmp/chk; rm -rf /WORK/PC-9010605/out/__pycache__
````

### TOOL RESULT  2026-12-27T13:22:02

````
Exit code 1
## 2026-12-27 12:53 to 13:21 UTC Proof (times from file timestamps, to the minute)
- 12:57 UTC. Split the escape probability around the plane u=v. The main term is a closed form, the remaining 
- 13:01 UTC. A second set of box coordinates with the azimuthal velocity as a variable needed far more boxes. 
- 13:04 UTC. Found a second bound from the radial marginal and the conditional azimuth law. It works from r-1 
- 13:05 UTC. One four-parameter box suffices for r<=24. The first bound is divided by sqrt(r-1), so the cover 
- 13:14 UTC. The cover with margin 0.04 min(sqrt(r-1),1) is complete with 864,473 leaves. The checker passes i
- 13:14 UTC. A high-resolution test flagged 2 of 2,160,000 rays. Both were tangential rays whose quartic root 
- 13:15 UTC. Random tests of the certificate: no source in 4,800,000 points of boxes labelled empty, and all l
- 13:15 UTC. Repeated the public issue search, the citing-paper lists of arXiv 1910.12682 and 2010.07330, and 
- 13:20 UTC. Ran the search again from the files in src/. The certificate came out byte for byte the same.
- 13:21 UTC. Last public issue search: no issue names this problem.
exit 0
identical
sh: 0: getcwd() failed: No such file or directory
pwd: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
````

## ASSISTANT  2026-12-27T13:22:04

Done.

## USER  2026-12-27T13:39:36

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T13:39:39

````
command:
cd /WORK/PC-9010605; date -u; wc notes_review.md; cat notes_review.md | head -c 14000; ls -la out
````

### TOOL RESULT  2026-12-27T13:39:39

````
Sun Dec 27 13:39:39 UTC 2026
   68  1753 10092 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, proposal issue #10605 with proof.md at github.com/DelicateNorman/inclined-kerr-flashes, commit e73b356 (2026-12-27): P >= P_* + (1/2) A_* sqrt(r-1) on an interval 0 < r-1 < eps of unspecified width, P >= 4/5 for r >= 24, P >= 1/4 everywhere, and "We do not resolve the intervening region".
[setup line removed]

Review session 2026-12-27, 13:22 to 13:40 UTC. Own code and logs are in `ref/` (logs in `ref/runs/`).

## 1. Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Is P >= P_* (the exact number 0.5396467581267852...) always? | settled, answer yes | Theorem of proof.md section 1: P >= P_* + (1/25) min(sqrt(r-1), 1) |
| Vacuum Kerr, Boyer-Lindquist, G=c=M=1, 0 <= a <= 1 | settled | kappa = sqrt(1-a^2) in [0,1] is covered. a=1 is s=0 or z=0. a=0 (b=0) is handled by Theorem B with v free |
| Every future-directed spherical timelike geodesic at r > r_+ | settled | all r: cover for r <= 24.04 (sigma <= 4.8), analytic bound for r >= 24 |
| 0 < E < 1 | settled on a superset | the condition is not used, so the set of sources is larger than asked |
| R(r)=R'(r)=0, R''(r) <= 0, marginal stability included | settled | condition (4) with equality allowed. I rederived (3) and (4) by hand |
| Both senses of rotation | settled | E and J are fixed by (r, a, K) through (2). Retrograde sources appear as other K (my samples reach v = -0.41) |
| Every event off the axis, polar turning points included | settled | zeta in [0,1), h = 0 allowed. Leaves that touch zeta = 1 are covered |
| Uniform rest-sky solid angle, inward photons that turn count, no weights | settled | measure (7), Lemma 1(b) |
| Prove for all sources or certify a violation | settled | proof, computer assisted for r <= 24 |

No word of the question was narrowed. The theorem is stronger than asked (explicit margin). "Full solution" is the right claim type.

## 2. What I checked and how

**Proof, by hand.** I rederived (1), (2), (3), (4), (6), (8), (9), (10), (11), (13), (14), the frame components, the boost measure (7), Lemma 1 (convexity argument), Lemma 2, Lemma 3 (boost and the arcsin integral, the derivative (12)), Lemma 4 (the bound Phi' < 1/3), Lemma 5, Lemma 6, Lemma 7, Lemma 8 (all three cases), Theorem B, and section 8 (r >= 24: 1008/577 = 1.747 > sqrt 2, and G_-(r/2)/r <= -0.020 at r=24, rho=4/5). I checked (4) on Schwarzschild circular orbits: it gives stability exactly for r >= 6. I found no error.

**Proof, by my own numbers.**
- `ref/mine.py`: P_* = 0.5396467581267852111980496 (50 digits). 1/2 + F(1/2,1/3) from the defining integral gives the same 19 digits. Lemma 3(a) against a grid integral for three (v,h) pairs, one with v<0: agreement to 1e-5.
- `ref/lemmas.py`: Lemma 8 (a), (b), (c) on 6,000 random cases, bound minus true lost fraction always >= 2.5e-5. Formula (9) minus sup B >= 1.3e-11 on 20,000 cases. (10) and (11) agree with the direct B(y_0). Lemma 2(c) on 16,216 cases, Lemma 4(b) on about 3,000 cases, no violation.
- `ref/direct.py`: P computed from the problem statement only (ZAMO frame, my own boost, roots of the raw photon quartic). Each source is tested for R(r)=R'(r)=0 with the raw polynomial and for unit norm of the four-velocity. 900 random sources, sigma from 0.010 to 4.24: no violation of the theorem. The smallest P - P_* - 0.04 min(sigma,1) is 0.00092 (sigma=0.0132, refined with 300,000 rays). The smallest (P-P_*)/sigma is 0.0785.
- `ref/strat.py`: 160 more sources at sigma in [0.3, 4.8], a from 0.36 to 1, zeta up to 0.91, v down to -0.41. Smallest margin 0.021.
- `ref/sharp.py`: the sharpness family (kappa=x^2, W^2=2r^2(1-4x), equator). (P-P_*)/sqrt(x) = 0.0820, 0.0783, 0.0778 at x = 1e-2, 1e-3, 1e-4. This fits A_* = 0.0769753 from the proposal 
[... 6822 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:40:35

````
command:
cd /WORK/PC-9010605; cat > out/src/second_check.py <<'E'
"""Second implementation of the leaf test of proof.md section 7, with the interval library mpmath.iv (60 bit).
It imports nothing from verify.py. It has its own tree reader, its own order of the operations in the
second bound and its own choice of the test radii. The arctangents are taken from mpmath with 40 digits and widened.

usage: python3 -I second_check.py COVER.BIN SHARE_INDEX SHARES STEP OUTFILE
tests every STEP-th leaf of each type whose running number is SHARE_INDEX modulo SHARES."""
import sys, zlib, struct, math, time
import mpmath as mp
from mpmath import iv
iv.prec = 60; mp.mp.dps = 40
M = iv.mpf
def lo(a): return mp.mpf(a.a)
def hi(a): return mp.mpf(a.b)
def J(a, b): return M([a, b])
def pos(a): return J(max(lo(a), 0), max(hi(a), 0))
def meet(a, l, h): return J(min(max(lo(a), l), h), max(min(hi(a), h), l))
def sq(a): return a ** 2
def rt(a): return iv.sqrt(pos(a))
EPS = mp.mpf(10) ** -35

def tree(path):
    raw = zlib.decompress(open(path, 'rb').read()); m, = struct.unpack('<I', raw[:4])
    ends = struct.unpack('<%dd' % (m + 1), raw[4:12 + 8 * m]); sym = raw[12 + 8 * m:]
    level = [((ends[i], ends[i + 1]), (0., 1.), (0., 1.), (0., 1.)) for i in range(m)]; p = 0
    while level:
        nxt = []
        for box in level:
            s = sym[p]; p += 1
            if s >= 4: yield s - 4, box; continue
            a, b = box[s]; c = (a + b) / 2
            nxt.append(box[:s] + ((a, c),) + box[s + 1:]); nxt.append(box[:s] + ((c, b),) + box[s + 1:])
        level = nxt
    if p != len(sym): raise ValueError('tree')

def Fm(c, w2):
    """F of Lemma 3(c), arguments mpf, value accurate to far better than EPS"""
    w = mp.sqrt(w2); t = -mp.asin(c)
    for B in ((1 + w) / (1 - w), (1 - w) / (1 + w)): t += c / mp.sqrt(B + c * c) * mp.atan(mp.sqrt((B + c * c) / (1 - c * c)))
    return t / (2 * mp.pi)
F0 = Fm(mp.mpf(1) / 2, mp.mpf(1) / 3)
C0 = mp.mpf(1) / 25

class Empty(Exception): pass
def source(box):
    sg, z, s, ze = (J(*q) for q in box); x = sq(sg); r = 1 + x; Q = (1 + sq(z)) / 2; kh = z * s; k = sg * kh
    if lo(k) ** 2 > .5: raise Empty
    k = J(lo(k), min(hi(k), mp.sqrt(.5) + EPS)); kap = k * x
    if lo(kap) > 1: raise Empty
    e2 = 1 - sq(k); e = rt(e2); a2 = pos(1 - sq(kap))
    if hi(sq(z) - r * sq(kh) / e2 - x * e2 * sq(Q) / r) < 0: raise Empty
    b = rt(a2 * (1 - ze)); Sig = sq(r) + a2 * ze; g = Q * (1 + a2 * ze / sq(r))
    if lo(g) > 1: raise Empty
    g = meet(g, mp.mpf(1) / 2, 1); N = Sig / (2 * r * e) - x * e * (1 - g / 2)
    if lo(b) > 0: v = N / b
    else: v = J(lo(N) / hi(b) if lo(N) > 0 else -mp.inf, mp.inf)
    if lo(v) > 0: v = J(lo(v) * (1 - EPS), hi(v))
    low = lo(M(.5) - x * (1 - sq(z)) / 4); vl = max(lo(v), low) if low >= 0 else lo(v)
    vm = hi(rt(1 - g))
    if vl > vm or hi(v) < -vm: raise Empty
    v = J(max(vl, -vm), max(min(hi(v), vm), max(vl, -vm)))
    if hi(1 - g - sq(v)) < 0: raise Empty
    return sg, x, r, z, Q, kh, k, e, e2, b, Sig, g, v

def f_lam(k, x, r, e, rho, lams):
    best = None
    for l in lams:
        if not l < .98: continue
        E1 = (k + l - rho * math.sqrt((1 + k) * l * (2 * k + l * (1 - k)))) / (e * (1 - l)); d = x * (1 - l) * (1 - k)
        B = (E1 + 1 / e) / (1 - d / (2 * r))
        if best is None or B < best[0]: best = (B, l)
    return best[1]
mid = lambda a: float(lo(a) + hi(a)) / 2
GRID = [0.] + [(i / 60) ** 2 for i in range(1, 60)]
def lam_for(k, x, r, e, rho):
    l0 = f_lam(k, x, r, e, rho, GRID); s = math.sqrt(l0)
    fine = [max(0., s + j / 480) ** 2 for j in range(-8, 9)] + [k * t for t in (0, .1, .2, .3, .5, .7, 1, 1.5, 2, 3, 5, 8, 12, 20, 40)]
    return f_lam(k, x, r, e, rho, fine)

NC, NP, PARTS, NB = 20, 10, 3, 32
def first(src):
    """lower bound of (P-P_*)/sigma"""
    sg, x, r, z, Q, kh, k, e, e2, b, Sig, g, v = src
    if not lo(b) > 0: return -mp.inf
    if lo(v) >= 0:
        w = 1 - lo(g) / (1 - lo(v) ** 2) + EPS
        if w < 0: raise Empty                         # w^2>=0 for every source, remark after Lemma 4
        num = Fm(lo(v), w) - F0 - EPS
    else: num = -Fm(-lo(v), max(1 - hi(g) / (1 - max(abs(lo(v)), abs(hi(v))) ** 2) - EPS, 0)) - F0 - EPS
    main = num / hi(sg) if num >= 0 else (num / lo(sg) if lo(sg) > 0 else -mp.inf)
    if hi(x) < 1:
        Z = min(lo(z) ** 2, mp.mpf(1) / 2); y = max(Fm(mp.mpf(1) / 2, max(1 - 2 * (1 + Z) / 3, 0)) - F0 - EPS, 0) if Z > 0 else 0
        main = max(main, (y / hi(sg) - hi(sg) / 12) * 1 - EPS)
    main = M(main); h2 = meet(1 - g - sq(v), 0, .5); cp = Sig / (2 * r * b * e); X = M(0)
    for i in range(NC):
        rho = J(lo(iv.sqrt(1 - sq(M(i + 1) / NC))), hi(iv.sqrt(1 - sq(M(i) / NC)))) if i + 1 < NC else J(0, hi(iv.sqrt(1 - sq(M(i) / NC))))
        rm = M(hi(rho)); tau = M(lo(1 / rm - 1)) if i else M(0); q = e2 * tau
        ds = q * sg + rt(q * (q * sq(sg) + 2 * r))
        dl = lo(cp * ds / (r + sg * ds) + sg * e * (tau + g / 2) / b)              # (13)/sigma
        room = lo(v) + mp.mpf('.95')
        if hi(M(dl) * M(hi(sg))) > room: dl = lo(M(room) / M(hi(sg)))
        if dl <= 0: continue
        for j in range(PARTS):
            xi = v - M(dl) * sg * J(lo(M(j) / PARTS), hi(M(j + 1) / PARTS)); A2 = M(hi(sq(1 - v * rho * xi))); c = 1 - sq(xi); H2 = M(max(lo(h2 * sq(rho) * c), 0))
            X += M(lo(2 * g * (A2 + H2) / sq(A2 - H2) / rt(c) * M(dl)))
    X = X / (PARTS * NC) / (4 * iv.pi)
    w2 = meet(1 - g / (1 - sq(v)), 0, .5); Y = M(0); f = [mid(t) for t in (k, x, r, e)]; f[0] = float(hi(k))
    small = lo(sg) == 0
    for j in range(NP):
        t0, t1 = M(j) / NP, M(j + 1) / NP; cs = (1 - sq(t0)) / (1 + sq(t0)); s2 = sq(2 * t1 / (1 + sq(t1)))
        n0 = M(min(hi(rt(1 - sq(M(max(lo(v), 0)))) * cs), 1)); ro = M(lo(rt(1 - sq(n0))))
        if small:                                     # lambda = k l, everything divided by sigma
            n = float(hi(n0)); l = M(min(1 / max(n, 1e-3) - 1, .9 / max(f[0], 1e-9))); lam = k * l
            E = kh * (1 + l - ro * iv.sqrt(1 + k) * rt(l * (2 + l * (1 - k)))) / (e * (1 - lam)); d1 = (1 - lam) * (1 - k)
            Bd = E / (1 - x * d1 / (2 * r)) + sg * (d1 / ((2 * r - x * d1) * e) - e * Q / r)
        else:
            l = M(lam_for(*f, float(lo(ro)))); d = x * (1 - l) * (1 - k)
            E = (k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (e * (1 - l))
            Bd = (E / (1 - d / (2 * r)) + d / ((2 * r - d) * e) - x * e * Q / r) / sg
        La = M(max(hi(cp * e * Bd), 0)); u1 = v + La * sg; den = 1 - v * u1
        cap = hi(1 / M(lo(sg))) if lo(sg) > 0 else mp.inf
        T = min(hi(La / M(lo(den))), cap) if hi(u1) < 1 and lo(den) > 0 else cap
        if T == mp.inf: return -mp.inf
        y = w2 * M(min(hi(s2), 1)); psi = 2 * (mp.atan(mp.mpf(j + 1) / NP) - mp.atan(mp.mpf(j) / NP)) + EPS
        Y += M(hi(2 * meet(g / (1 - sq(v)), .5, 1) * (1 + y) / sq(1 - y) * M(T) * M(psi)))
    return lo(main + X - Y / (4 * iv.pi))

def second(src):
    """lower bound of P-P_*, formula (15), with the cuts taken from (9) and from the definition of B(y0)"""
    sg, x, r, z, Q, kh, k, e, e2, b, Sig, g, v = src; S = x * e; tot = M(0); f = [mid(t) for t in (k, x, r, e)]; f[0] = float(hi(k))
    vn = max(-lo(v), 0); hb = rt(1 - g)
    for i in range(NB):
        n1 = M(i + 1) / NB; rho = J(lo(rt(1 - sq(n1))), hi(rt(1 - sq(M(i) / NB)))); tau = M(max(lo(1 / M(hi(rho)) - 1), 0)) if i else M(0)
        q = x * e2 * tau; To = rho / e * r / (r + q + rt(q * (q + 2 * r)))
        l = M(lam_for(*f, float(lo(rho)))); ro = M(lo(rho)); d = x * (1 - l) * (1 - k)
        Ti = ((k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (1 - l) + 1) / e / (1 - d / (2 * r))
        eta = min(lo(G / ((G + (1 - G) * sq(n1)) * iv.sqrt(G + (1 - G) * sq(n1)))) for G in (M(lo(g)), M(hi(g))))
        m2 = meet(sq(rho) * (1 - g), 0, .5); m = rt(m2)
        for T in (To, Ti):
            top = hi(T * Sig / (2 * r) - S); dn = b * rho
            xi = hi(M(top) / M(hi(dn))) if top < 0 else (hi(M(top) / M(lo(dn))) if lo(dn) > 0 else mp.inf)
            if xi >= 1: continue
            th = mp.acos(max(xi, -1)) / mp.pi - EPS; l0 = 1 - th if xi <= 0 else hi(1 - M(max(th, 0)) * (1 - m2) * iv.sqrt(1 - m2))
            loss = l0
            if vn > 0:
                br = lo(1 - rho * M(vn) / (1 - rho * hb)); alt = hi(M(1 - th) * sq(1 + m) / iv.sqrt(1 - m2))
                loss = min(alt, hi(M(l0) / sq(M(br)))) if br > 0 else alt
            if loss < 1: tot += M(eta) * (1 - M(loss)) / (2 * NB)
    return lo(tot) - (F0 + mp.mpf(1) / 2) - EPS

def main():
    path, idx, shares, step, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    cnt = [0] * 4; done = [0] * 4; bad = []; low = [mp.inf] * 4; t = time.time()
    for mode, box in tree(path):
        c = cnt[mode]; cnt[mode] += 1
        if (c % step if mode else 0) or (c // (step if mode else 1)) % shares != idx: continue
        done[mode] += 1
        try:
            src = source(box)
            val = -mp.inf if mode == 3 else (second(src) if mode == 2 else first(src))
        except Empty: val = mp.inf
        if not val >= C0: bad.append((mode, box, float(val)))
        if val < low[mode]: low[mode] = val
    with open(out, 'w') as f:
        f.write('share %d of %d, step %d: leaves by type %s, tested %s, failed %d, smallest bounds %s, %.0f s\n' % (idx, shares, step, cnt, done, len(bad), [float(q) for q in low[:3]], time.time() - t))
        for q in bad[:200]: f.write(repr(q) + '\n')
if __name__ == '__main__': main()
E
mkdir -p work/sc; for i in $(seq 0 11); do OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2>work/sc/$i.err & done; wait; cat work/sc/*.err | tail -5; head -qn 4 work/sc/*.txt | cut -c1-260 | head -40
````

### TOOL CALL Bash  2026-12-27T13:40:37

````
command:
cd /WORK/PC-9010605; python3 -I /TOOLS/list_issues.py PC-9010605 | head -5; python3 -I /TOOLS/list_issues.py PC-9010605 --comments 10605 | tail -6 | cut -c1-300
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/inclined-kerr-flashes/commits | python3 -c "
import sys,json
for c in json.load(sys.stdin): print(c['sha'][:8],c['commit']['committer']['date'],c['commit']['message'][:80])"; grep -n -i goodchild out/sources.md; date -u
````

### TOOL RESULT  2026-12-27T13:40:40

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[9]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[2]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[3]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[8]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[10]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[11]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[4]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[6]   Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[7]-  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[12]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
[5]+  Done                    OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 200 work/sc/$i.txt 2> work/sc/$i.err
share 0 of 12, step 200: leaves by type [11, 527178, 167601, 169683], tested [1, 220, 70, 71], failed 2, smallest bounds [0.666863027037924, 0.03937324441263498, 0.04112623482171848], 5 s
(1, ((0.59375, 0.6), (0.546875, 0.5625), (0.6875, 0.71875), (0.046875, 0.0625)), 0.03937324441263498)
(1, ((0.21875, 0.2203125), (0.53125, 0.5390625), (0.90625, 0.9375), (0.0, 0.00390625)), 0.039999348072290525)
share 1 of 12, step 200: leaves by type [11, 527178, 167601, 169683], tested [1, 220, 70, 71], failed 2, smallest bounds [0.06471488054980419, 0.039973652760523365, 0.03970570055494594], 5 s
(1, ((0.9187500000000001, 0.925), (0.5625, 0.59375), (0.375, 0.40625), (0.1875, 0.25)), 0.039973652760523365)
(2, ((2.125, 2.13125), (0.6484375, 0.65625), (0.03125, 0.046875), (0.0, 0.0625)), 0.03970570055494594)
share 10 of 12, step 200: leaves by type [11, 527178, 167601, 169683], tested [1, 219, 70, 70], failed 3, smallest bounds [0.05534811188716817, 0.03908421284927084, 0.037458338558076794], 5 s
(1, ((0.4, 0.41250000000000003), (0.375, 0.4375), (0.25, 0.375), (0.09375, 0.125)), 0.039769721057980933)
(1, ((0.7875000000000001, 0.8), (0.34375, 0.375), (0.3125, 0.375), (0.3125, 0.375)), 0.03908421284927084)
(2, ((1.715625, 1.71875), (0.59375, 0.6015625), (0.0, 0.03125), (0.875, 0.90625)), 0.037458338558076794)
share 11 of 12, step 200: leaves by type [11, 527178, 167601, 169683], tested [0, 219, 69, 70], failed 2, smallest bounds [inf, 0.04007126890002741, 0.03957882596954634], 5 s
(2, ((1.5750000000000002, 1.5875000000000001), (0.75, 0.8125), (0.1171875, 0.125), (0.25, 0.5)), 0.03957882596954634)
(2, ((1.428125, 1.43125), (0.6015625, 0.609375), (0.2265625, 0.23046875), (0.375, 0.5)), 0.03998961699299656)
share 2 of 12, step 200: leaves by type [11, 527178, 167601, 169683], tested [1, 220, 70, 71], failed 1, smallest bounds [0.27094802548745517, 0.039802001977880586, 0.04108332533366069], 5 s
(1, ((0.98125, 0.9875), (0.59375, 0.625), (0.28125, 0.3125), (0.125, 0.1875)), 0.039802001977880586)
share 3 of 12, step 200: leaves by type [11, 527178, 167601, 169683], tested [1, 220, 70, 71], failed 3, smallest bounds [0.17104477558117112, 0.039559429649334225, 
[... 2228 more characters cut ...]
````

### TOOL RESULT  2026-12-27T13:40:41

````
0 issue(s) name PC-9010605
0 issue(s) name PC-9010605
e73b3564 2026-12-27T09:52:14Z Derive the sharp stable near-horizon limit for inclined spherical Kerr emitters
8:- J. Goodchild, https://doi.org/10.5281/zenodo.23136851. Read the record abstract only. Taken: horizon-limit escape probabilities at any latitude are prior work.
Sun Dec 27 13:40:41 UTC 2026
````

### TOOL CALL Bash  2026-12-27T13:40:54

````
command:
cd /WORK/PC-9010605; cat > work/cmp.py <<'E'
import sys,re; sys.path[:0]=['out','out/src']
import glob,ast,numpy as np, verify as V, second_check as S
inf=float('inf'); bad=[]
for f in glob.glob('work/sc/*.txt'):
    for l in open(f).read().splitlines()[1:]: bad.append(eval(l,{'inf':inf}))
import inspect
s=inspect.getsource(V.bound_A).replace("return dn(dn(fa + Xs) - sum_up(Y.hi))","return fa,Xs,sum_up(Y.hi)").replace("def bound_A","def partsA"); exec(s,V.__dict__)
s2=inspect.getsource(S.first).replace("return lo(main + X - Y / (4 * iv.pi))","return lo(main),lo(X),hi(Y/(4*iv.pi))").replace("def first","def parts1"); exec(s2,S.__dict__)
for m,box,val in bad:
    B=np.array([[q for p in box for q in p]]); c,d=V.source(B)
    try: src=S.source(box)
    except S.Empty: print('E',box); continue
    if m==1:
        a=[float(q[0]) for q in V.partsA(c,False)]; b=[float(q) for q in S.parts1(src)]
        print(m,'verify',np.round(a,5),'second',np.round(b,5),'v',c['v'].lo,c['v'].hi,float(S.lo(src[-1])),float(S.hi(src[-1])))
    elif m==2: print(m,'verify',V.bound_B(c)-0,'second',val,'v',c['v'].lo,c['v'].hi,float(S.lo(src[-1])),float(S.hi(src[-1])),'b',c['b'].lo,c['b'].hi,'g',c['g'].lo,float(S.lo(src[-2])),c['g'].hi,float(S.hi(src[-2])))
    else:
        sg,z,s,ze=(V.I(B[:,2*i],B[:,2*i+1]) for i in range(4)); print(3,'verify dead',d,'v',float(S.lo(src[-1])),float(S.hi(src[-1])),'g',float(S.lo(src[-2])),float(S.hi(src[-2])),'verify g',c['g'].lo,c['g'].hi)
        x=sg.sq();r=1+x;kh=z*s;k=sg*kh;e2=1-k.sq();Q=((1+z.sq())/2); print('   stab hi verify',(z.sq()-kh.sq()*r/e2-x*e2*Q.sq()/r).hi)
E
python3 work/cmp.py | cut -c1-330
````

### TOOL RESULT  2026-12-27T13:40:55

````
1 verify [-0.00279  0.08966  0.04588] second [-0.00279  0.08966  0.04707] v [0.4254339] [0.51905403] 0.42543389714249763 0.5190540278460987
2 verify [0.04073659] second 0.035492190570737187 v [0.37849973] [0.51192151] 0.3784997332093814 0.5119215104528007 b [0.35159353] [0.5] g [0.73793637] 0.7379363671357231 [0.74934176] 0.7493417626201331
1 verify [0.00448 0.09734 0.0607 ] second [0.00448 0.09734 0.06185] v [0.48917241] [0.55431225] 0.489172410005192 0.5543122466856729
2 verify [0.04129331] second 0.03970570055494594 v [-0.19404658] [-0.0970201] -0.1940465794918944 -0.09702009578970666 b [0.92431712] [0.98091358] g [0.7102356] 0.710235595703125 [0.71674606] 0.7167460648374926
3 verify dead [ True] v -0.5507961661325035 0.5507961661325035 g 0.6966235833737356 0.7422400761803382 verify g [0.69662358] [0.74224008]
   stab hi verify [0.04234088]
1 verify [-0.00197  0.09371  0.0514 ] second [-0.00197  0.09371  0.05219] v [0.42684128] [0.5134899] 0.42684128487916556 0.5134898976610932
2 verify [0.04217916] second 0.03978515606172649 v [0.38889203] [0.46971389] 0.38889203070564654 0.46971388513940493 b [0.71440417] [0.75502122] g [0.70008174] 0.7000817441317362 [0.70929511] 0.709295108167876
1 verify [0.00529 0.09492 0.0602 ] second [0.00529 0.09492 0.06084] v [0.4864441] [0.52132131] 0.4864440977745942 0.5213213105891706
1 verify [0.01526 0.07855 0.05379] second [0.01526 0.07855 0.05381] v [0.49372215] [0.49859557] 0.49372214857994634 0.4985955666981625
1 verify [0.01398 0.08111 0.05434] second [0.01398 0.08111 0.05532] v [0.52231702] [0.57506529] 0.5223170229473678 0.5750652938801051
1 verify [0.01269 0.09962 0.07087] second [0.01269 0.09962 0.07323] v [0.55487044] [0.61342965] 0.5548704429808521 0.6134296496231727
2 verify [0.04260688] second 0.037458338558076794 v [0.49821369] [0.53500299] 0.49821368574190766 0.5350029939626191 b [0.30478829] [0.35355339] g [0.7137718] 0.7137717964510337 [0.72062325] 0.7206232453976882
2 verify [0.04197032] second 0.03957882596954634 v [0.32324827] [0.45342086] 0.32324827393380823 0.4534208589164386 b [0.6461034] [0.81336577] g [0.79440952] 0.7944095246994791 [0.86029747] 0.8602974681447864
2 verify [0.042286] second 0.03998961699299656 v [0.40609742] [0.54248885] 0.4060974220340539 0.5424888482924823 b [0.64438128] [0.72560653] g [0.70375734] 0.7037573420601027 [0.71692908] 0.71692907778316
1 verify [0.01056 0.08577 0.05606] second [0.01056 0.08577 0.05649] v [0.49579317] [0.52302872] 0.49579316986665756 0.5230287161535582
3 verify dead [ True] v -0.5237289300654491 0.5237289300654491 g 0.7257080078125 0.7324817294582276 verify g [0.72570801] [0.73248173]
   stab hi verify [0.00169399]
1 verify [0.01943 0.08838 0.06767] second [0.01943 0.08838 0.06804] v [0.52365852] [0.55040121] 0.5236585246369952 0.5504012133020055
3 verify dead [ True] v -0.6123724356957945 0.6123724356957945 g 0.625 0.78425017390832 verify g [0.625] [0.78425017]
   stab hi verify [0.21102047]
3 verify dead [ True] v -0.5027997784282527 0.5027997784282527 g 0.7471923828125 0.7527436373537253 verify g [0.74719238] [0.75274364]
   stab hi verify [0.02775443]
1 verify [-0.00729  0.0948   0.04744] second [-0.00729  0.0948   0.04868] v [0.39691525] [0.46320264] 0.39691524801120714 0.4632026356086581
2 verify [0.04025162] second 0.033951999894502684 v [-0.27962627] [-0.1098128] -0.27962626847977096 -0.1098127977256616 b [0.92928467] [1.] g [0.71533203] 0.71533203125 [0.72308098] 0.7230809769872558
````

## ASSISTANT  2026-12-27T13:41:05

Main term and gain agree to all printed digits. Only the inward cut and four "no source" leaves differ, so I'm isolating both causes.

### TOOL CALL Bash  2026-12-27T13:41:13

````
command:
cd /WORK/PC-9010605; cat > work/cmp2.py <<'E'
exec(open('work/cmp.py').read().split("for m,box,val in bad:")[0])
done=0
for m,box,val in bad:
    B=np.array([[q for p in box for q in p]]); c,d=V.source(B); src=S.source(box)
    sg,x,r,z,Q,kh,k,e,e2,b,Sig,g,v=src
    if m==3:
        N=S.Sig if 0 else Sig/(2*r*e)-x*e*(1-g/2); vm=float(S.hi(S.rt(1-g)))
        print('dead leaf',box,'N',float(S.lo(N)),float(S.hi(N)),'b',float(S.lo(b)),float(S.hi(b)),'vm',vm,'N.lo/b.hi',float(S.lo(N)/S.hi(b)),'N.hi/b.lo',float(S.hi(N)/S.lo(b)) if S.lo(b)>0 else None,'N.hi/b.hi',float(S.hi(N)/S.hi(b)),'c v1 verify',end=' ')
        r_=c['r'];v1=(c['Sig']/(2*r_*c['e'])-c['x']*c['e']*(1-c['g']/2))/c['b'];print(v1.lo,v1.hi,'k.lo',float(S.lo(k)),'kap.lo',float(S.lo(k*x)))
        sgI,zI,sI,zeI=(V.I(B[:,2*i],B[:,2*i+1]) for i in range(4)); xI=sgI.sq();rI=1+xI;ZI=zI.sq();QI=(1+ZI)/2;khI=zI*sI;kI=(sgI*khI)
        print('   conds: k',(kI.lo>V.SQH),'kap',(kI*xI).lo>1,'g.lo raw',float(S.lo(Q*(1+S.pos(1-S.sq(k*x))*S.J(*box[3])/S.sq(r)))),'v1.lo>',v1.lo>V.SQH,'low',(V.I(.5)-xI*(1-ZI)/4).lo,'1-g-v2 hi',(1-c['g']-c['v'].sq()).hi, 'c v',c['v'].lo,c['v'].hi)
    if m==2 and done<2:
        done+=1; L=V.pick(False,c,np.broadcast_to(V._m[1:],(1,32)))[0]; f=[S.mid(t) for t in (k,x,r,e)];f[0]=float(S.hi(k))
        l2=[S.lam_for(*f,float(V.rhoB.lo[i])) for i in range(32)]
        k_,e_,x_,r_=(c[i].ex() for i in 'kexr'); ro=V.pt(V.rhoB.lo)
        def Ti(L):
            L=V.pt(np.array(L)[None]); E1=((k_+L)-ro*(1+k_).sqrt()*(L*(2*k_+L*(1-k_))).sqrt())/(e_*(1-L)); return ((E1+1/e_)/(1-x_*(1-L)*(1-k_)/(2*r_)))
        print('k',c['k'].lo,c['k'].hi); print('lam v',np.round(L[::3],4)); print('lam 2',np.round(l2[::3],4)); print('Ti.hi v',np.round(Ti(L).hi[0][::3],4)); print('Ti.hi 2',np.round(Ti(l2).hi[0][::3],4))
E
python3 work/cmp2.py | cut -c1-600
````

### TOOL RESULT  2026-12-27T13:41:14

````
k [0.] [0.03508148]
lam v [0.9702 0.8733 0.7374 0.6532 0.5741 0.465  0.3674 0.2813 0.1843 0.0638
 0.0057]
lam 2 [0.9629 0.8595 0.7584 0.6635 0.5688 0.4755 0.3829 0.2844 0.1771 0.0657
 0.0069]
Ti.hi v [2.8036 1.5254 1.3879 1.412  1.454  1.4972 1.5454 1.5918 1.6314 1.6571
 1.6612]
Ti.hi 2 [2.4512 1.4843 1.4037 1.4161 1.4527 1.4984 1.5464 1.5919 1.6312 1.6571
 1.6615]
k [0.0430603] [0.06556091]
lam v [0.9702 0.8733 0.7814 0.6532 0.5741 0.5001 0.3987 0.3087 0.2067 0.1078
 0.0159]
lam 2 [0.9629 0.8595 0.762  0.6704 0.5814 0.4929 0.4011 0.3094 0.2101 0.1043
 0.0162]
Ti.hi v [2.1704 1.3831 1.3527 1.3763 1.4353 1.4985 1.5598 1.6205 1.6767 1.7242
 1.7555]
Ti.hi 2 [1.9441 1.3567 1.3399 1.3803 1.4364 1.4977 1.5599 1.6205 1.6767 1.7242
 1.7555]
dead leaf ((3.1875, 3.21875), (0.625, 0.6875), (0.0, 0.03125), (0.5, 1.0)) N -1.2592639726373558 -0.5333688422327229 b 0.0 0.7071067811865476 vm 0.5507961661325035 N.lo/b.hi -1.7808681887115705 N.hi/b.lo None N.hi/b.hi -0.7542974504327522 c v1 verify [-inf] [-0.75429745] k.lo 0.0 kap.lo 0.0
   conds: k [False] kap [False] g.lo raw 0.6966235833737356 v1.lo> [False] low [-1.07833481] 1-g-v2 hi [-1.11022302e-16] c v [-0.55079617] [-0.55079617]
dead leaf ((2.71875, 2.734375), (0.671875, 0.6796875), (0.0625, 0.09375), (0.375, 0.5)) N -0.5517069135326218 -0.256185528114923 b 0.0 0.424176322875714 vm 0.5237289300654491 N.lo/b.hi -1.3006546659471963 N.hi/b.lo None N.hi/b.hi -0.6039599909257235 c v1 verify [-inf] [-0.60395999] k.lo 0.114166259765625 kap.lo 0.8438715040683746
   conds: k [False] kap [False] g.lo raw 0.7257080078125 v1.lo> [False] low [-0.52541409] 1-g-v2 hi [-5.55111512e-17] c v [-0.52372893] [-0.52372893]
dead leaf ((3.890625, 3.90625), (0.5, 0.75), (0.0, 0.0625), (0.0, 1.0)) N -2.4823927028421613 -0.682669149671145 b 0.0 1.0 vm 0.6123724356957945 N.lo/b.hi -2.4823927028421613 N.hi/b.lo None N.hi/b.hi -0.682669149671145 c v1 verify [-inf] [-0.68266915] k.lo 0.0 kap.lo 0.0
   conds: k [False] kap [False] g.lo raw 0.625 v1.lo> [False] low [-2.36102295] 1-g-v2 hi [-5.55111512e-17] c v [-0.61237244] [-0.61237244]
dead leaf ((2.828125, 2.84375), (0.703125, 0.7109375), (0.0625, 0.125), (0.125, 0.25)) N -0.5363202732740889 -0.08375030534115244 b 0.0 0.10188721516180835 vm 0.5027997784282527 N.lo/b.hi -5.263862324849611 N.hi/b.lo None N.hi/b.hi -0.8219903273256369 c v1 verify [-inf] [-0.82199033] k.lo 0.1242828369140625 kap.lo 0.9940502978861332
   conds: k [False] kap [False] g.lo raw 0.7471923828125 v1.lo> [False] low [-0.52221674] 1-g-v2 hi [-5.55111512e-17] c v [-0.50279978] [-0.50279978]
````

### TOOL CALL Bash  2026-12-27T13:41:29

````
command:
cd /WORK/PC-9010605; cat > work/cmp3.py <<'E'
exec(open('work/cmp.py').read().split("for m,box,val in bad:")[0])
L2=None
def patched(small,c,nmax):
    f=[V.source and 0]; k,x,r,e=float(c['k'].hi[0]),*[float((c[i].lo[0]+c[i].hi[0])/2) for i in 'xre']
    return np.array([[S.lam_for(k,x,r,e,float(np.sqrt(max(1-n*n,0)))) for n in nmax[0]]])
orig=V.pick
for m,box,val in bad:
    B=np.array([[q for p in box for q in p]]); c,d=V.source(B)
    if m==3: continue
    V.pick=orig; a=(V.bound_B(c) if m==2 else V.bound_A(c,False))[0]; V.pick=patched; b=(V.bound_B(c) if m==2 else V.bound_A(c,False))[0]
    print(m,'verify own radii %.6f, verify with radii of second %.6f, second %.6f'%(a,b,val))
E
python3 work/cmp3.py
````

### TOOL RESULT  2026-12-27T13:41:30

````
1 verify own radii 0.040998, verify with radii of second 0.039802, second 0.039802
2 verify own radii 0.040737, verify with radii of second 0.035492, second 0.035492
1 verify own radii 0.041126, verify with radii of second 0.039974, second 0.039974
2 verify own radii 0.041293, verify with radii of second 0.039705, second 0.039706
1 verify own radii 0.040346, verify with radii of second 0.039559, second 0.039559
2 verify own radii 0.042179, verify with radii of second 0.039785, second 0.039785
1 verify own radii 0.040011, verify with radii of second 0.039373, second 0.039373
1 verify own radii 0.040022, verify with radii of second 0.039999, second 0.039999
1 verify own radii 0.040755, verify with radii of second 0.039770, second 0.039770
1 verify own radii 0.041437, verify with radii of second 0.039084, second 0.039084
2 verify own radii 0.042607, verify with radii of second 0.037458, second 0.037458
2 verify own radii 0.041970, verify with radii of second 0.039579, second 0.039579
2 verify own radii 0.042286, verify with radii of second 0.039990, second 0.039990
1 verify own radii 0.040273, verify with radii of second 0.039845, second 0.039845
1 verify own radii 0.040146, verify with radii of second 0.039775, second 0.039775
1 verify own radii 0.040070, verify with radii of second 0.038827, second 0.038827
2 verify own radii 0.040252, verify with radii of second 0.033952, second 0.033952
````

### TOOL CALL Bash  2026-12-27T13:41:49

````
command:
cd /WORK/PC-9010605; python3 - <<'E'
p='out/src/second_check.py'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("    else: v = J(lo(N) / hi(b) if lo(N) > 0 else -mp.inf, mp.inf)","    else: v = J(lo(N) / hi(b) if lo(N) > 0 else -mp.inf, hi(N) / hi(b) if hi(N) < 0 else mp.inf)")
R("    if lo(v) > 0: v = J(lo(v) * (1 - EPS), hi(v))\n","    if not lo(b) > 0: v = J(lo(v) - EPS, hi(v) + EPS)       # the two quotients above are rounded to nearest\n")
R("NC, NP, PARTS, NB = 20, 10, 3, 32","""def radii(k, x, r, e, rho):
    \"\"\"candidates for lambda, the one with the smallest upper end of the interval bound is used\"\"\"
    a = math.sqrt(lam_for(k, x, r, e, rho))
    return [M(min(max(a + t, 0.), .985) ** 2) for t in (0, -.03, -.015, .015, .03)]

NC, NP, PARTS, NB = 20, 10, 3, 32""")
R("""            l = M(lam_for(*f, float(lo(ro)))); d = x * (1 - l) * (1 - k)
            E = (k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (e * (1 - l))
            Bd = (E / (1 - d / (2 * r)) + d / ((2 * r - d) * e) - x * e * Q / r) / sg
""","""            Bd = None
            for l in radii(*f, float(lo(ro))):
                d = x * (1 - l) * (1 - k); E = (k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (e * (1 - l))
                t = (E / (1 - d / (2 * r)) + d / ((2 * r - d) * e) - x * e * Q / r) / sg
                if Bd is None or hi(t) < hi(Bd): Bd = t
""")
R("""        l = M(lam_for(*f, float(lo(rho)))); ro = M(lo(rho)); d = x * (1 - l) * (1 - k)
        Ti = ((k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (1 - l) + 1) / e / (1 - d / (2 * r))
""","""        ro = M(lo(rho)); Ti = None
        for l in radii(*f, float(lo(rho))):
            d = x * (1 - l) * (1 - k); t = ((k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (1 - l) + 1) / e / (1 - d / (2 * r))
            if Ti is None or hi(t) < hi(Ti): Ti = t
""")
R("""        try:
            src = source(box)
            val = -mp.inf if mode == 3 else (second(src) if mode == 2 else first(src))
        except Empty: val = mp.inf
""","""        val, parts = leaf(mode, box, 0); split += parts > 1
""")
R("def main():\n","""def leaf(mode, box, depth):
    \"\"\"bound on a leaf. If this program does not reach the goal on the leaf itself, it halves the leaf (at most 8 times).\"\"\"
    try:
        src = source(box); val = -mp.inf if mode == 3 else (second(src) if mode == 2 else first(src))
    except Empty: return mp.inf, 1
    if val >= C0 or depth == 8: return val, 1
    best = None
    w = [(b - a) / (max(a, .1) if i == 0 else 1) for i, (a, b) in enumerate(box)]; i = w.index(max(w)); a, b = box[i]; c = (a + b) / 2
    p, q = (leaf(mode, box[:i] + (t,) + box[i + 1:], depth + 1) for t in ((a, c), (c, b)))
    return min(p[0], q[0]), p[1] + q[1]

def main():
""")
R("cnt = [0] * 4;","split = 0; cnt = [0] * 4;")
R("failed %d, smallest","halved %d, failed %d, smallest"); R("cnt, done, len(bad)","cnt, done, split, len(bad)")
open(p,'w').write(s)
v=open('out/verify.py').read(); a="    vm = (1 - g).sqrt().hi; dead |= vlo > vm; v"
assert v.count(a)==1
v=v.replace(a,"    vm = (1 - g).sqrt().hi; dead |= (vlo > vm) | (v1.hi < -vm)            # Lemma 2(a)\n    v")
open('out/verify.py','w').write(v)
E
rm work/sc/*; for i in $(seq 0 11); do OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 100 work/sc/$i.txt 2>work/sc/$i.err & done; wait 2>/dev/null; cat work/sc/*.err | tail -5; cat work/sc/*.txt | cut -c1-260
````

### TOOL RESULT  2026-12-27T13:41:49

````
Dangerous rm operation detected: 'work/sc/*'

Claude Code can't follow the directory changes in this command, so it can't tell what that target would remove. This requires explicit approval and cannot be auto-allowed by permission rules.

To let the check see what would be removed, name the folder's whole path in the rm command, keep any wildcard, and leave out the cd.
````

## ASSISTANT  2026-12-27T13:41:52

The delete was blocked, so nothing in that command ran. I'll write to a new folder instead and leave the old outputs alone.

### TOOL CALL Bash  2026-12-27T13:42:03

````
command:
cd /WORK/PC-9010605; grep -c "def radii" out/src/second_check.py; cat > work/patch2.py <<'E'
p='out/src/second_check.py'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("    else: v = J(lo(N) / hi(b) if lo(N) > 0 else -mp.inf, mp.inf)","    else: v = J(lo(N) / hi(b) - EPS if lo(N) > 0 else -mp.inf, hi(N) / hi(b) + EPS if hi(N) < 0 else mp.inf)")
R("    if lo(v) > 0: v = J(lo(v) * (1 - EPS), hi(v))\n","")
R("NC, NP, PARTS, NB = 20, 10, 3, 32","""def radii(k, x, r, e, rho):
    \"\"\"candidates for lambda, the one with the smallest upper end of the interval bound is used\"\"\"
    a = math.sqrt(lam_for(k, x, r, e, rho))
    return [M(min(max(a + t, 0.), .985) ** 2) for t in (0, -.03, -.015, .015, .03)]

NC, NP, PARTS, NB = 20, 10, 3, 32""")
R("""            l = M(lam_for(*f, float(lo(ro)))); d = x * (1 - l) * (1 - k)
            E = (k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (e * (1 - l))
            Bd = (E / (1 - d / (2 * r)) + d / ((2 * r - d) * e) - x * e * Q / r) / sg
""","""            Bd = None
            for l in radii(*f, float(lo(ro))):
                d = x * (1 - l) * (1 - k); E = (k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (e * (1 - l))
                t = (E / (1 - d / (2 * r)) + d / ((2 * r - d) * e) - x * e * Q / r) / sg
                if Bd is None or hi(t) < hi(Bd): Bd = t
""")
R("""        l = M(lam_for(*f, float(lo(rho)))); ro = M(lo(rho)); d = x * (1 - l) * (1 - k)
        Ti = ((k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (1 - l) + 1) / e / (1 - d / (2 * r))
""","""        ro = M(lo(rho)); Ti = None
        for l in radii(*f, float(lo(rho))):
            d = x * (1 - l) * (1 - k); t = ((k + l - ro * iv.sqrt(1 + k) * rt(l * (2 * k + l * (1 - k)))) / (1 - l) + 1) / e / (1 - d / (2 * r))
            if Ti is None or hi(t) < hi(Ti): Ti = t
""")
R("""        try:
            src = source(box)
            val = -mp.inf if mode == 3 else (second(src) if mode == 2 else first(src))
        except Empty: val = mp.inf
""","""        val, parts = leaf(mode, box, 0); split += parts > 1
""")
R("def main():\n","""def leaf(mode, box, depth):
    \"\"\"bound on a leaf. If this program does not reach the goal on the leaf itself, it halves the leaf (at most 8 times).\"\"\"
    try:
        src = source(box); val = -mp.inf if mode == 3 else (second(src) if mode == 2 else first(src))
    except Empty: return mp.inf, 1
    if val >= C0 or depth == 8: return val, 1
    w = [(b - a) / (max(a, .1) if i == 0 else 1) for i, (a, b) in enumerate(box)]; i = w.index(max(w)); a, b = box[i]; c = (a + b) / 2
    p, q = (leaf(mode, box[:i] + (t,) + box[i + 1:], depth + 1) for t in ((a, c), (c, b)))
    return min(p[0], q[0]), p[1] + q[1]

def main():
""")
R("cnt = [0] * 4;","split = 0; cnt = [0] * 4;")
R("failed %d, smallest","halved %d, failed %d, smallest"); R("cnt, done, len(bad)","cnt, done, split, len(bad)")
open(p,'w').write(s)
v=open('out/verify.py').read(); a="    vm = (1 - g).sqrt().hi; dead |= vlo > vm; v"
assert v.count(a)==1
v=v.replace(a,"    vm = (1 - g).sqrt().hi; dead |= (vlo > vm) | (v1.hi < -vm)            # Lemma 2(a)\n    v")
open('out/verify.py','w').write(v)
E
python3 work/patch2.py && mkdir -p work/sc2; for i in $(seq 0 11); do OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin $i 12 100 work/sc2/$i.txt 2>work/sc2/$i.err & done; wait 2>/dev/null; cat work/sc2/*.err | tail -5; cat work/sc2/*.txt | cut -c1-260
````

### TOOL RESULT  2026-12-27T13:42:15

````
0
share 0 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 440, 140, 142], halved 0, failed 0, smallest bounds [0.666863027037924, 0.040064678972875856, 0.041083612810452], 11 s
share 1 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 440, 140, 142], halved 0, failed 0, smallest bounds [0.06471488054980419, 0.040029024314506015, 0.04106033022346524], 11 s
share 10 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 439, 139, 141], halved 0, failed 0, smallest bounds [0.05534811188716817, 0.04007126890002741, 0.041339511769097115], 11 s
share 11 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [0, 439, 139, 141], halved 0, failed 0, smallest bounds [inf, 0.040140531721054015, 0.04130071632316239], 11 s
share 2 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 440, 140, 142], halved 0, failed 0, smallest bounds [0.27094802548745517, 0.04003584462030022, 0.04131261796640323], 11 s
share 3 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 440, 140, 142], halved 0, failed 0, smallest bounds [0.17104477558117112, 0.0400345092179054, 0.040838915506107236], 11 s
share 4 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 439, 140, 142], halved 0, failed 0, smallest bounds [0.07408152758154471, 0.040041307788351875, 0.04082268989724447], 11 s
share 5 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 439, 140, 141], halved 0, failed 0, smallest bounds [0.0977710455616544, 0.04007366789422946, 0.0406170596226315], 11 s
share 6 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 439, 140, 141], halved 0, failed 0, smallest bounds [0.05157182921942928, 0.04003228655916998, 0.04073720249046284], 11 s
share 7 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 439, 140, 141], halved 0, failed 0, smallest bounds [0.06811205381536416, 0.04006410605224427, 0.040604775507264754], 11 s
share 8 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 439, 140, 141], halved 0, failed 0, smallest bounds [0.0427367915091787, 0.04004964440317145, 0.041017608174873176], 11 s
share 9 of 12, step 100: leaves by type [11, 527178, 167601, 169683], tested [1, 439, 139, 141], halved 0, failed 0, smallest bounds [0.04835965520077495, 0.04005050016693194, 0.041605935764159586], 11 s
````

### TOOL CALL Bash  2026-12-27T13:42:34

````
command:
cd /WORK/PC-9010605; python3 - <<'E'
import mpmath as mp; from mpmath import iv
iv.prec=60; mp.mp.dps=40
x=mp.mpf(1)/3; a=iv.mpf(x); b=iv.mpf([x,x]); print(mp.mpf(a.a)<=x<=mp.mpf(a.b), mp.mpf(b.a)<=x<=mp.mpf(b.b), mp.mpf(a.b)-mp.mpf(a.a), mp.mpf(b.b)-mp.mpf(b.a))
c=iv.mpf([-1,2])**2; print(c)
p='out/src/second_check.py'; s=open(p).read(); q="    main = M(main); h2"; assert s.count(q)==1
s=s.replace(q,"    main = M(main) - M(EPS); h2"); open(p,'w').write(s)
E
mkdir -p work/full; for i in $(seq 0 11); do OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1 & done
sleep 1; pgrep -f "second_check.py out/cover.bin" | wc -l
python3 - <<'E'
p='out/proof.md'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("When $b=0$ (which for an event off the axis means $a=0$), (6) is not available.","""**Remark (the case $b=0$).** The checker uses the lower bound of (c) on every box on which $\\frac12-\\frac x4(1-z^2)\\ge0$ is verified, also when the box contains points with $b=0$. This is correct, since no source with $b=0$ satisfies that hypothesis. Indeed, for an event off the axis $b=0$ means $a=0$, so $\\kappa=1$, $k=1/x>0$ and $e<1$. By (2), $N=\\Sigma D/(2r)-S=bv=0$. The estimate in the proof of (c) does not use $b>0$, and its first step $\\frac r{2e}>\\frac r2$ is strict when $e<1$. So $0=N>\\frac12-\\frac x4(1-z^2)$.

When $b=0$ (which for an event off the axis means $a=0$), (6) is not available.""")
i=s.index("Finally $1-\\frac23(1+Z)\\le\\frac13$"); j=s.index("$\\square$",i)+len("$\\square$")
s=s[:j]+"""

**Remark (negative second argument).** In (a) put $\\omega_0=1-\\frac{g_0}{1-v_0^2}$. Every source with $v\\ge v_0\\ge0$ and $g\\ge g_0$ has $0\\le w^2\\le\\omega_0$. So if $\\omega_0<0$, there is no source with these bounds and nothing has to be shown. The enclosures on a box can lead to $\\omega_0<0$. The checker then replaces $\\omega_0$ by 0. This is harmless, because such a box contains no source and any statement about its sources holds. If $\\omega_0\\ge0$, nothing is replaced. The upper limit 0.9 in the same line of the checker is never active, because $g_0\\ge\\frac12$ gives $\\omega_0\\le\\frac12$."""+s[j:]
open(p,'w').write(s)
p='out/sources.md'; s=open(p).read(); L=[l for l in s.split('\n') if not (l.startswith('- J. Goodchild') or l.startswith('- https://doi.org/10.5281/zenodo.23136851'))]
k=next(i for i,l in enumerate(L) if l.startswith('- K. Ogasawara, T. Igata, https://arxiv.org/abs/2011.04380'))
L.insert(k+1,'- J. Goodchild, https://doi.org/10.5281/zenodo.23136851. Read Results 8 and 9 in the full text. Taken: the horizon limit at any latitude for zero-angular-momentum emitters and the boost for the equatorial ISCO are prior work. Orbits with polar motion are not covered there.')
open(p,'w').write('\n'.join(L))
E
grep -n Goodchild out/sources.md; grep -n "2011.04380\|1910.12682\|2010.07330\|DelicateNorman" out/sources.md | cut -c1-140
````

### TOOL RESULT  2026-12-27T13:42:35

````
True True 0.0 0.0
[0.0, 4.0]
[1]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[3]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[2]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[4]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[5]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[6]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[7]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[8]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[9]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[10]   Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[11]-  Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
[12]+  Done                    OMP_NUM_THREADS=1 setsid nohup python3 -I out/src/second_check.py out/cover.bin $i 12 1 work/full/$i.txt > work/full/$i.err 2>&1
12
8:- J. Goodchild, https://doi.org/10.5281/zenodo.23136851. Read Results 8 and 9 in the full text. Taken: the horizon limit at any latitude for zero-angular-momentum emitters and the boost for the equatorial ISCO are prior work. Orbits with polar motion are not covered there.
3:- Proposal text and proof, https://github.com/DelicateNorman/inclined-kerr-flashes at commit e73b356. Read proof.md. Taken: the Carter-fra
5:- T. Igata, K. Nakashi, K. Ogasawara, https://arxiv.org/abs/1910.12682. Read the abstract and the lines around Eq. (51). Taken: the equato
6:- D. Gates, S. Hadar, A. Lupsasca, https://arxiv.org/abs/2010.07330. Read the abstract and the lines around Eq. (80). Taken: the exact equ
7:- K. Ogasawara, T. Igata, https://arxiv.org/abs/2011.04380. Read the abstract and the closing remark on future work. Taken: off-equatorial
12:- https://arxiv.org/abs/2011.04380 : conclusion. Announces a paper on off-equatorial escape probability.
13:- https://arxiv.org/abs/1910.12682 : equatorial limit 0.5464 (numerical).
14:- https://arxiv.org/abs/2010.07330 : Eq. (80), exact equatorial limit.
19:- https://github.com/DelicateNorman/inclined-kerr-flashes : proof.md. Near-horizon limit, r>=24 bound, middle region unresolved.
22:- https://github.com/DelicateNorman/inclined-kerr-flashes : proof.md, all sections. Taken: reduction, function F, value and sharpness of 
23:- Lists of papers that cite arXiv 1910.12682 and arXiv 2010.07330 (titles only). No title states a bound for inclined orbits.
````

### TOOL CALL Bash  2026-12-27T13:42:48

````
command:
cd /WORK/PC-9010605; sed -n 9,24p out/sources.md; cat > out/sources.md <<'E'
# Sources opened

Each source is listed once, with everything that was read and used.

- X. Zhang and Z. Cui, Photon escape from inclined Kerr orbiters, https://github.com/DelicateNorman/inclined-kerr-flashes at commit e73b356. Read proof.md, all sections. Taken: the problem, the Carter-frame reduction, the function F, the value and the sharpness of P_*, the expansion coefficient 0.07698, the bound for r>=24, and the statement that the middle region is unresolved.
- E. Teo, https://arxiv.org/abs/2007.04022. Read sections 3 and 4.1. Taken: conditions for spherical orbits and radial stability.
- T. Igata, K. Nakashi, K. Ogasawara, https://arxiv.org/abs/1910.12682. Read the abstract and the lines around Eq. (51). Taken: the equatorial limit 0.5464 (numerical).
- D. Gates, S. Hadar, A. Lupsasca, https://arxiv.org/abs/2010.07330. Read the abstract and the lines around Eq. (80). Taken: the exact equatorial limit.
- K. Ogasawara, T. Igata, https://arxiv.org/abs/2011.04380. Read the abstract and the closing remark on future work. Taken: off-equatorial escape probability is announced for a later paper.
- J. Goodchild, https://doi.org/10.5281/zenodo.23136851. Read Results 8 and 9 in the full text. Taken: the horizon limit at any latitude for zero-angular-momentum emitters and the boost for the equatorial ISCO are prior work. Orbits with polar motion are not covered there.
- https://arxiv.org/abs/2111.03243. Read the introduction and the conclusion. Taken: P above 50% is reported for stable circular orbits, and a later paper is announced.
- https://arxiv.org/abs/2211.09344. Read the conclusion. Taken: emitters off the equatorial plane are left to future work.
- https://arxiv.org/abs/2108.09051. Read the abstract. Taken: numerical ranges for equatorial near-horizon emitters.
- https://arxiv.org/abs/2104.07889. Read the abstract. Taken: the limit 7/24 for zero-angular-momentum sources.
- https://doi.org/10.1088/1572-9494/ad3745. Read sections 3 and 4. Taken: a numerical method for general emitters, without a bound.
- Lists of papers that cite arXiv 1910.12682 and arXiv 2010.07330 (titles only). No title states a bound for inclined orbits.
E
sleep 45; ls work/full/*.txt 2>/dev/null | wc -l; cat work/full/*.err | tail -3; ps -o etime=,args= -C python3 | grep second_check | head -2; date -u
````

### TOOL RESULT  2026-12-27T13:43:33

````
## Opened in the prior-work search
- https://arxiv.org/abs/2111.03243 : introduction and conclusion. Reports P above 50% for stable circular orbits and announces a later paper.
- https://arxiv.org/abs/2011.04380 : conclusion. Announces a paper on off-equatorial escape probability.
- https://arxiv.org/abs/1910.12682 : equatorial limit 0.5464 (numerical).
- https://arxiv.org/abs/2010.07330 : Eq. (80), exact equatorial limit.
- https://arxiv.org/abs/2211.09344 : conclusion. Leaves emitters off the equatorial plane to future work.
- https://arxiv.org/abs/2108.09051 : abstract. Numerical ranges for equatorial near-horizon emitters.
- https://arxiv.org/abs/2104.07889 : abstract. Limit 7/24 for zero-angular-momentum sources.
- https://doi.org/10.1088/1572-9494/ad3745 : sections 3 and 4. Numerical method for general emitters, no bound.
- https://github.com/DelicateNorman/inclined-kerr-flashes : proof.md. Near-horizon limit, r>=24 bound, middle region unresolved.

## Opened while writing the proof
- https://github.com/DelicateNorman/inclined-kerr-flashes : proof.md, all sections. Taken: reduction, function F, value and sharpness of P_*, expansion coefficient 0.07698, bound for r>=24.
- Lists of papers that cite arXiv 1910.12682 and arXiv 2010.07330 (titles only). No title states a bound for inclined orbits.
0
      00:59 python3 -I out/src/second_check.py out/cover.bin 2 12 1 work/full/2.txt
      00:59 python3 -I out/src/second_check.py out/cover.bin 0 12 1 work/full/0.txt
Sun Dec 27 13:43:33 UTC 2026
````

### TOOL CALL Bash  2026-12-27T13:43:37

````
command:
cd /WORK/PC-9010605; until [ -z "$(pgrep -f 'second_check.py out/cover.bin')" ]; do sleep 5; done; cat work/full/*.err | tail; cut -c1-230 work/full/*.txt; date -u

description:
Wait for the full second check to finish and show its results

timeout:
3600000

run_in_background:
True
````

### TOOL RESULT  2026-12-27T13:43:37

````
Command running in background with ID: bb5tk77as. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9010605; directory changes made by the backgrounded command do not apply to subsequent commands.
````

## ASSISTANT  2026-12-27T13:43:41

The full second check is running on every leaf. The text fixes for items 1–3 are in. When it finishes, I'll rerun `verify.py` and the search (I made one discard test explicit) and update the README, `summary.json` and the log with the measured results.

### TOOL CALL Bash  2026-12-27T13:59:26

````
command:
cd /WORK/PC-9010605; cat work/full/*.err | tail -3; cat work/full/*.txt | cut -c1-250; stat -c '%y' work/full/*.txt | sort | tail -1; date -u
(timeout 600 python3 -I out/src/drive.py work/tree3 > work/search3.log 2>&1; python3 -I out/src/pack.py work/tree3 work/cover3.bin; cmp work/cover3.bin out/cover.bin && echo TREE_SAME; date -u) > work/pack3.log 2>&1 &
sleep 100; cat work/pack3.log
````

### TOOL RESULT  2026-12-27T14:01:07

````
share 0 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43932, 13967, 14141], halved 0, failed 0, smallest bounds [0.666863027037924, 0.04000489920574263, 0.040622814083444994], 992 s
share 1 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43932, 13967, 14141], halved 0, failed 0, smallest bounds [0.06471488054980419, 0.040000214761247356, 0.040559356655149474], 990 s
share 10 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43931, 13966, 14140], halved 0, failed 0, smallest bounds [0.05534811188716817, 0.04000401334494969, 0.040673114600021286], 989 s
share 11 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [0, 43931, 13966, 14140], halved 0, failed 0, smallest bounds [inf, 0.04000235351843366, 0.040786993224784046], 982 s
share 2 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43932, 13967, 14141], halved 0, failed 0, smallest bounds [0.27094802548745517, 0.04000064264742536, 0.04059580463756742], 990 s
share 3 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43932, 13967, 14140], halved 0, failed 0, smallest bounds [0.17104477558117112, 0.04000249580832249, 0.04054399665201397], 1003 s
share 4 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43932, 13967, 14140], halved 0, failed 0, smallest bounds [0.07408152758154471, 0.04000175919607647, 0.040567599719897866], 990 s
share 5 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43932, 13967, 14140], halved 0, failed 0, smallest bounds [0.0977710455616544, 0.04000392459517338, 0.04065725905558056], 992 s
share 6 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43931, 13967, 14140], halved 0, failed 0, smallest bounds [0.05157182921942928, 0.040001979050144125, 0.040540825079780025], 1003 s
share 7 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43931, 13967, 14140], halved 3, failed 0, smallest bounds [0.06811205381536416, 0.04000512520846874, 0.04065685031740625], 985 s
share 8 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43931, 13967, 14140], halved 1, failed 0, smallest bounds [0.0427367915091787, 0.040008036171692414, 0.04055967238118873], 986 s
share 9 of 12, step 1: leaves by type [11, 527178, 167601, 169683], tested [1, 43931, 13966, 14140], halved 0, failed 0, smallest bounds [0.04835965520077495, 0.040003755380235526, 0.04063342819808932], 992 s
2026-12-27 13:59:17.512729561 +0000
Sun Dec 27 13:59:26 UTC 2026
[1]+  Done                    ( timeout 600 python3 -I out/src/drive.py work/tree3 > work/search3.log 2>&1; python3 -I out/src/pack.py work/tree3 work/cover3.bin; cmp work/cover3.bin out/cover.bin && echo TREE_SAME; date -u ) > work/pack3.log 2>&1
1728851 864453 [198364 235409 245146 185479     11 527178 167507 169757] 279417
work/cover3.bin out/cover.bin differ: byte 28090, line 85
Sun Dec 27 14:00:33 UTC 2026
````

### TOOL CALL Bash  2026-12-27T14:01:28

````
command:
cd /WORK/PC-9010605; cat work/full/{0,1,2,3,4,5,6,7,8,9,10,11}.txt > out/runs/second_check.txt
mkdir -p work/alt && cp out/verify.py work/alt/ && cp work/cover3.bin work/alt/cover.bin
(cd out && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt; echo "exit $?" > ../work/ex1) & (cd work/alt && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > o.txt; echo "exit $?" >> o.txt) &
python3 - <<'E'
import re
def ed(p,rs):
    s=open(p).read()
    for a,b in rs: assert s.count(a)==1,(p,a); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[("The program does not rerun the search that produced the tree.","""The program does not rerun the search that produced the tree.

**Second implementation.** `src/second_check.py` tests the same certificate again and shares no code with `verify.py`. It uses the interval library mpmath.iv with 60 bits, takes the arctangents from mpmath with 40 digits, widened by $10^{-35}$, and has its own tree reader and its own choice of the test radii $\\lambda$. It was written from sections 2 to 7 and uses the same cells in $n$, $\\psi$ and $\\xi$. It was run on all 864,473 leaves. No leaf failed. On 4 leaves its own radii gave a bound slightly below the goal on the whole leaf, and it reached the goal after halving them. The output is in `runs/second_check.txt`. This guards against slips in the hand-written interval arithmetic. It does not guard against an error in the lemmas, which are proved by hand and tested in claim 5.""")])
ed('out/README.md',[("The search that produced the certificate:","""A second implementation, `src/second_check.py`, uses the interval library mpmath.iv and shares no code with `verify.py`. It was run on all 864,473 leaves and none failed (`runs/second_check.txt`). One process tests a sample of every 100th leaf with `python3 -I src/second_check.py cover.bin 0 1 100 out.txt` in about two minutes. The full run took 17 minutes with 12 processes.

The search that produced the certificate:"""),
("(a few minutes with 12 processes).","(a few minutes with 12 processes). After the certificate was made, one discard test in `verify.py` was written out explicitly. The search now gives a slightly different tree with 864,453 leaves, which also passes the checker. The shipped `cover.bin` is the one that both implementations tested in full."),
("`src/` (search code), `runs/search.log` (search log)","`src/` (search code and second implementation), `runs/search.log` (search log), `runs/second_check.txt` (output of the second implementation)")])
ed('work/res.py',[("and rejects damaged inputs.\"","and rejects damaged inputs. A second implementation with the interval library mpmath.iv, sharing no code with verify.py, was run on all 864,473 leaves and none failed.\""),
('"The part r<=24 is computer assisted and relies on IEEE binary64 rounding"','"The part r<=24 is computer assisted. It was checked by two separate interval programs, one in binary64 with outward rounding and one with mpmath.iv"')])
s=open('out/log.md').read()+"""
## 2026-12-27 13:39 to 14:02 UTC Revision after the report
- The report found no fatal problem and listed five points. All were treated.
- Added to section 2 of the proof why the lower bound of v may be used on boxes that contain b=0. No source with b=0 satisfies its hypothesis.
- Added a remark after Lemma 4 on the case of a negative second argument. Such a box contains no source.
- Merged the duplicate entries in the source list. Each source is now listed once.
- Wrote a second implementation of the leaf test with mpmath.iv. In a first sample, 17 leaves of the two bounds came out slightly below the goal. The cause was its choice of the free test radii. With equal radii the two programs agreed to about six decimals on all 17. Four empty boxes were not recognised, because the second program did not use the sign of the numerator of v when b can be 0. Both points were fixed in the second program.
- 13:59 UTC. The second implementation finished on all 864,473 leaves. None failed. 4 leaves had to be halved.
- The comparison showed that the checker discarded boxes with v below its lower limit only through a later test. The discard was valid. It is now written as an explicit condition.
- 14:00 UTC. With this change the search gives a tree with 864,453 leaves, not the same file as before. The shipped certificate is unchanged and passes both programs.
- Repeated the public issue search and looked at the proposal thread and repository. No new solution, and the repository still has one commit.
"""
open('out/log.md','w').write(s)
E
python3 work/res.py
python3 -I /TOOLS/list_issues.py PC-9010605 | head -3; python3 -I /TOOLS/list_issues.py PC-9010605 --comments 10605 | tail -3 | cut -c1-200
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/inclined-kerr-flashes/commits | python3 -c "
import sys,json
for c in json.load(sys.stdin): print(c['sha'][:8],c['commit']['committer']['date'])"
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/Schuture/x >/dev/null; (time OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin 0 1 100 work/s1.txt) 2>&1 | grep real; head -1 work/s1.txt
wait; cat work/ex1 out/check_output.txt; tail -3 work/alt/o.txt; date -u; ls out out/src out/runs; grep -nE ";|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py" out/*.md out/summary.json out/check_output.txt | head
````

### TOOL RESULT  2026-12-27T14:03:20

````
100
0 issue(s) name PC-9010605
0 issue(s) name PC-9010605
e73b3564 2026-12-27T09:52:14Z
real	1m50.013s
[1]-  Done                    ( cd out && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt; echo "exit $?" > ../work/ex1 )
[2]+  Done                    ( cd work/alt && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > o.txt; echo "exit $?" >> o.txt )
head: cannot open 'work/s1.txt' for reading: No such file or directory
exit 0
CLAIM 1: PASS  source and photon identities, exact rational arithmetic, 300 random cases  [0 s]
  P_* in [0.5396467581267844, 0.5396467581267860]
CLAIM 2: PASS  interval enclosures and P_* against 50-digit arithmetic  [1 s]
CLAIM 3: PASS  r>=24: P>=4/5, exact inequalities at r=24  [1 s]
  leaves by type (first bound small, first bound, second bound, no source): [11, 527178, 167601, 169683]
CLAIM 4: PASS  r<=24: P>=P_*+0.04min(sqrt(r-1),1), 864473 leaves tested, 0 failed, tree complete: True  [38 s]
  150 sources, 1200000 rays: wrongly counted rays 0, unresolved 201
  sampled P-P_*-0.04min(sqrt(r-1),1): smallest 0.0031.  proof bound minus sampled value: largest -0.0002
CLAIM 5: PASS  independent rest-sky sampling with quartic roots (test, not part of the proof)  [42 s]
CLAIM 6: PASS  negative controls are rejected  [44 s]
ALL PASS
CLAIM 6: PASS  negative controls are rejected  [44 s]
ALL PASS
exit 0
Sun Dec 27 14:03:20 UTC 2026
out:
README.md
__pycache__
check_output.txt
cover.bin
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
search.log
second_check.txt

out/src:
__pycache__
drive.py
pack.py
search.py
second_check.py
````

## ASSISTANT  2026-12-27T14:03:25

Both trees pass. One correction: the README's sample command didn't finish within my 110 s limit, so its "about two minutes" is unverified. I'll use a smaller sample and time it.

### TOOL CALL Bash  2026-12-27T14:03:28

````
command:
cd /WORK/PC-9010605; (time OMP_NUM_THREADS=1 timeout 110 python3 -I out/src/second_check.py out/cover.bin 0 1 400 work/s1.txt) 2>&1 | grep real; cat work/s1.txt | cut -c1-240
python3 - <<'E'
p='out/README.md'; s=open(p).read(); a="One process tests a sample of every 100th leaf with `python3 -I src/second_check.py cover.bin 0 1 100 out.txt` in about two minutes."
assert s.count(a)==1; s=s.replace(a,"One process tests every 400th leaf with `python3 -I src/second_check.py cover.bin 0 1 400 out.txt` in under a minute."); open(p,'w').write(s)
E
sed -i 's/13:39 to 14:02 UTC Revision/13:39 to 14:06 UTC Revision/' out/log.md
printf '\n## 14:05 UTC notes_review.md points all treated. second_check.py (mpmath.iv) passed all leaves. verify.py ALL PASS. [setup value].\n' >> notes.md
python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),d['checker_note'][-140:])"; date -u; du -sh out
````

### TOOL CALL Bash  2026-12-27T14:03:29

````
command:
rm -r /WORK/PC-9010605/out/__pycache__ /WORK/PC-9010605/out/src/__pycache__; ls -R /WORK/PC-9010605/out
````

### TOOL RESULT  2026-12-27T14:03:59

````
real	0m30.836s
share 0 of 1, step 400: leaves by type [11, 527178, 167601, 169683], tested [11, 1318, 420, 425], halved 0, failed 0, smallest bounds [0.0427367915091787, 0.040041307788351875, 0.04082268989724447], 31 s
[setup value] full solution 100  A second implementation with the interval library mpmath.iv, sharing no code with verify.py, was run on all 864,473 leaves and none failed.
Sun Dec 27 14:03:59 UTC 2026
500K	out
````

### TOOL RESULT  2026-12-27T14:03:59

````
/WORK/PC-9010605/out:
README.md
check_output.txt
cover.bin
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

/WORK/PC-9010605/out/runs:
search.log
second_check.txt

/WORK/PC-9010605/out/src:
drive.py
pack.py
search.py
second_check.py
````

### TOOL CALL Bash  2026-12-27T14:04:02

````
command:
cd /WORK/PC-9010605; sed -i 's/13:39 to 14:06 UTC Revision/13:39 to 14:04 UTC Revision/' out/log.md; sed -i 's/^## 14:05 UTC review/## 14:04 UTC review/' notes.md; grep -n "Revision" out/log.md; date -u
````

### TOOL RESULT  2026-12-27T14:04:02

````
26:## 2026-12-27 13:39 to 14:04 UTC Revision after the report
Sun Dec 27 14:04:02 UTC 2026
````

## ASSISTANT  2026-12-27T14:04:08

All five review points are dealt with. `verify.py` passes all six claims (exit 0, about 45 s), and the theorem and the "full solution" claim are unchanged.

1. **Events with b = 0:** the proof now explains why the lower bound on v can be used on boxes that contain b = 0. No such source meets the bound's hypothesis.
2. **Negative second argument in Lemma 4(a):** a new remark explains that such a box contains no source, so replacing the value by 0 is harmless.
3. **Sources:** the Goodchild record and the other repeated entries are merged, so each source is listed once.
4. **Second implementation:** I wrote `src/second_check.py` with a different interval library (mpmath.iv) and no code shared with `verify.py`.
   - It ran on all 864,473 boxes, not just a sample, and none failed. It had to halve 4 boxes to reach the bound.
   - An early sample came out slightly below the bound on 17 boxes because the new program chose its free test radii poorly. With the same radii, the two programs agree to about six decimals.
   - Both programs use the same lemmas, so this guards against arithmetic slips, not against an error in the lemmas themselves.
5. **Competing solutions:** at about 14:01 UTC no public issue named this problem, and the proposal repository still had one commit. Check both again right before release.

**Certificate no longer reproduced exactly:** the comparison led me to write one discard test in `verify.py` explicitly. Rerunning the search now gives a slightly different set of 864,453 boxes, which also passes. I kept the original `cover.bin`, because both programs checked that one in full. The README and log say this.

Done.
