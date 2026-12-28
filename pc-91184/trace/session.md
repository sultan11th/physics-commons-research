# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91184. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T13:05:20 to 2026-12-27T13:57:23.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T13:05:20

[Instruction text removed. It starts the work on PC-91184 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T13:05:22

````
command:
date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; sed -n 1,80p notes_plan.md; python3 -I /TOOLS/list_issues.py PC-9010659 | head -40

description:
List files, show the plan and check public issues
````

### TOOL CALL Bash  2026-12-27T13:05:23

````
command:
sed -n 1,120p notes_statement.md; echo ======; sed -n 1,100p notes_literature.md

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2026-12-27T13:05:23

````
Sun Dec 27 13:05:23 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 13:05 .
drwxrwxr-x 873 user user 36864 Dec 27 13:05 ..
-rw-rw-r--   1 user user  5231 Dec 27 12:49 notes_statement.md
-rw-rw-r--   1 user user  9128 Dec 27 13:01 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 13:03 dl
drwxrwxr-x   2 user user  4096 Dec 27 12:37 input
drwxrwxr-x   2 user user  4096 Dec 27 12:49 out
-rw-rw-r--   1 user user  5285 Dec 27 12:49 notes_plan.md
-rw-rw-r--   1 user user  5253 Dec 27 13:05 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 12:47 runs
drwxrwxr-x   2 user user  4096 Dec 27 13:04 work

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 12:37 .
drwxrwxr-x 7 user user 4096 Dec 27 13:05 ..
-rw-rw-r-- 1 user user    2 Dec 27 12:37 accepted_results.json
-rw-rw-r-- 1 user user 6466 Dec 27 12:37 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 12:37 proposal_comments.md
-rw-rw-r-- 1 user user 7395 Dec 27 12:37 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 12:37 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 12:37 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 12:49 .
drwxrwxr-x 7 user user 4096 Dec 27 13:05 ..
-rw-rw-r-- 1 user user 1492 Dec 27 13:05 log.md
-rw-rw-r-- 1 user user 1658 Dec 27 13:05 sources.md
   69   894  5285 notes_plan.md
   59   849  5231 notes_statement.md
   33   809  5253 notes_literature.md
  161  2552 15769 total
[setup line removed]

## Main target
Theorem to prove: B(1000) = r*, where r* = 0.00049336069996607365796... is the last coordinate of the unique solution, in an explicit
small box, of an explicit algebraic system (8 equations, 8 unknowns: 5 shape, 2 dual weights, r). Corollary: r = 1/2000 is NOT feasible.
The value is the supremum and is not attained by a strict design. Designs approach it from below.

## What counts as settled
1. A universal upper proof: no shape and no density work at any r >= r*. All densities, all shapes, pattern I and pattern II.
2. Rational strict designs approaching r* (one at relative 1e-9 or closer, plus the continuity argument for the supremum).
3. r* identified exactly (system plus uniqueness box) and enclosed to many digits.

## Routes
Route A (best). Dual support function plus branch and bound over 5 shape variables.
 1. Strict monostability forces pattern I (0->1->2<-3) or II. Known (proof.md section 4 of the proposer, easy to reprove).
 2. Pattern II needs a^2 > 8(a+2b)(c+d), hence a > 8(c+d), impossible for R <= 1216. Known (proposer sections 5 to 8). Reprove it.
 3. For fixed shape and r, the three arrow conditions are linear in the moment vector m. If weights la_e >= 0 exist with
    S(q(la)) = sum q + 999 Phi(q) <= 0, no density works. Routine. The five-cut mixtures of proposer section 20 are not needed.
 4. Compact shape box from the nominal conditions g0.g1>0, g1.g2>0, g2.g3>0 with g0+g1=e unit. Routine.
 5. S is increasing in every q_i, and so are the moments. So interval bounds on q give tight bounds on S. Routine.
 6. Exclude every shape outside a small box round the optimum by branch and bound. Prototype DONE in floating point (37 s, 5 threads).
    To do: outward rounding.
 7. Local box: with la(s) affine in s, F(s) = S(q(s,la(s),r*)) has F=0 and grad F=0 at s*, and negative definite Hessian on the box.
    Routine interval Hessian. Reduced Hessian at s* is negative definite with room (see Probe).
 8. Interval Newton or K
[... 3261 more characters cut ...]
````

### TOOL RESULT  2026-12-27T13:05:23

````
# Brief: PC-9010659, sharp B(1000)

## Exact statement (from input/problem.json, field statement)
Solid nondegenerate tetrahedron K of any shape, diameter D. Measurable density 1 <= rho <= 1000 a.e., no point masses, p = centre of mass.
r >= 0 is feasible if K, rho and a face F exist so that for EVERY q with |q-p| <= rD: q is strictly inside K, its projection onto the plane of F
is in the relative interior of F, and its projection onto each other face plane is outside that closed triangle.
Determine the sharp supremum B(1000) of feasible r. Intermediate target: is r = 1/2000 feasible (equivalent to B > 1/2000)?
"A sharp answer also needs a universal upper proof and constructions approaching it." Exact inequalities or validated global certificates are accepted.

## Bar
B(1000) > 0.00049336 (dl/repo/near.json, exact). No upper bound is public. Proposer's proof: dl/repo/proof.md (sections 2 to 8, 15, 20).
Their exact ball checker: dl/repo/check.py (data, read only, do not run. Write our own).

## Answer found numerically
r* = 0.0004933606999660736579598
s* = (bx,by,cx,cy,cz) = (0.2103069925081563974705, 0.2225838548977698782689, -0.1959306974777157424652,
                         0.3078334597270426912564, 0.1001126707181969206081)
la* = (0.0550378266779898383, 0.881411784491508539, 1 - sum), for the scaled constraints below
q*/q0 = (1, -2.30922725199, -22.3506806446, 0.477555332211)
Moments there about (47.07, 7.92, 1.99, 32.91). D = |v1-v2|, strictly the longest edge. Face heights are far from active.

## Setup and formulas
Barycentric gradients g0=U, g1=B, g2=C, g3=W, sum zero. Scale and rotate: U+B = e = (1,0,0), B=(bx,by,0), C=(cx,cy,cz), by,cz > 0.
U=(1-bx,-by,0), W=-e-C. k_ij = g_i.g_j/|g_i|^2. Arrow i->j on the whole ball: k_ij p_i - p_j > h |k_ij g_i - g_j|, h = rD.
Pattern I arrows e=1,2,3: 0->1, 1->2, 3->2. Multiply by |g_i|^2 and by the total mass M = sum m_i:
  K_e m_i - N_e m_j - r T_e M > 0,  K_e = g_i.g_j, N_e = |g_i|^2, T_e = L |g_i x g_j| |g_i|, for any L <= D.
  K1=(1-bx)bx-by^2, K2=bx cx+by cy, K3=-((1+cx)cx+cy^2+cz^2). N1=(1-bx)^2+by^2, N2=bx^2+by^2, N3=(1+cx)^2+cy^2+cz^2.
  |U x B|=by, |B x C|^2=(bx cy-by cx)^2+cz^2 N2, |W x C|^2=cy^2+cz^2.
Edges: the vector v2-v3 pairs to (0,0,1) with (U,B,C), so it is (0,0,1/cz), length 1/cz.
  v1-v2 pairs to (0,1,-1): it is (1, uy, z) with uy=(1-bx)/by, z=-(1+cx+uy cy)/cz. So |v1-v2|^2 = 1+uy^2+((1+cx+uy cy)/cz)^2.
Moments m_i = 4E[rho lambda_i] = 1+999 w_i. Support function: max over densities of q.m = S(q) = sum q_i + 999 Phi(q),
  Phi(q)=4E[(q.lambda)_+] = sum_{q_i>0} q_i^4/prod_{j!=i}(q_i-q_j). m(q)=grad S. S convex, degree 1.
  Each m_i is in [1,1000] and increases in every q_j (d_i d_j Phi = 4E[lambda_i lambda_j delta(q.lambda)] >= 0). So S(q) <= S(q_hi), and m ranges
  over [m(q_lo), m(q_hi)]. This removes the dependency problem of interval arithmetic.
  Two positive knots A,E and negatives -B,-c: use the cancelled P/Q form (proof.md section 10, coded in phi() of work/bb.cpp).
  Three positive knots: Phi(q) = sum q + Phi(-q).
Dual test: q = sum_e la_e (K_e u_i - N_e u_j - r T_e (1,1,1,1)), la >= 0, u_i unit vectors. If S(q) <= 0 for one la, the shape is impossible at r
  (the constraints are strict). This covers all densities, so mixtures of cuts are not needed.
Domain: nominal K_e > 0 gives |B-e/2|<1/2, |C+e/2|<1/2. So bx in (0,1), by in (0,1/2], cx in (-1,0), cy in [-1/2,1/2], cz in (0,1/2].
  The prototype root box is the closure of exactly this box.
Pattern II: conditions force a^2 > 8(a+2b)(c+d), so a > 8(c+d). With q=(1,0,-8,-8), Phi=1/81, a-8(c+d) <= -15+999/81 < 0. Impossible.

## Files and results (work/, all plain doubles)
- opt.py: SLSQP multistart, geometry from vertices, independent of the dual code. Best 0.00049336068.
- kkt.py: 50-digit solve of the 8 by 8 system (3 equations g_e=0, 5 equations dF/ds=0). Run with system `python3` (mpmath, sympy, gmpy2 there).
  Eigenvalues of reduced Hessian / r*: -6091, -1011, -288, -86.9, -47.1.
- bb4.cpp: args eps 
[... 6490 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:05:27

````
command:
cat out/log.md; echo ====; cat out/sources.md; ls -la work runs dl dl/*; wc -l work/*; python3 --version; python3 -I -c "import numpy,scipy,sympy,mpmath;print('ok')"; python3 -I -c "import gmpy2;print('gmpy2')"; nproc; gcc --version | head -1; echo; python3 -I - <<'E'
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:1800])
E

description:
Show log, sources, work files and the problem statement
````

### TOOL RESULT  2026-12-27T13:05:27

````
# Log

- 2026-12-27 12:38 UTC. Read the problem and its discussion. No answer or partial result was posted.
- 2026-12-27 12:40 UTC. Read the cited papers and the proposer's proof text.
- 2026-12-27 12:41 UTC. Local search from 11,668 random starts. Best value 0.00049336068. No start did better.
- 2026-12-27 12:42 UTC. First branch and bound over shapes with a dual weight per box. It got stuck. The cause was the weight optimiser, which
  could not leave the edge of the weight simplex. Two repairs were needed.
- 2026-12-27 12:44 UTC. Repaired version excludes all shapes at 1.2 times the candidate radius and above.
- 2026-12-27 12:47 UTC. Solved the stationarity system with 50 digits. Candidate value 0.00049336069996607. The reduced Hessian is negative
  definite. An earlier finite difference Hessian had one positive eigenvalue, which was solver noise.
- 2026-12-27 12:48 UTC. Branch and bound closes over all shapes at 0.0004933611536. It uses plain doubles, so this is evidence and not yet a proof.
- 2026-12-27 12:49 UTC. Wrote the plan. Next steps are outward rounding, the local argument at the optimum, and exact designs from below.

- 2026-12-27 13:05 UTC: Prior-work search done. A public repository of 2026-12-24 (Tessera868) already certifies radius 0.00049336 D at ratio 1000. Our evaluation of its design gives 0.000493360697701. No public upper bound was found. The journal version of the monostable tetrahedron paper (403) and a master thesis at BME could not be read.
====
# Sources opened

- https://github.com/DelicateNorman/monostable-tetrahedra/tree/4b96eda114094cf0c48b9d723960d49b68ffc531 (proof.md, near.json, log.md). Took the
  conventions, the two arrow patterns, the simplex integration formula, the exclusion of the end-root pattern for R up to 1216, and the lower
  bound B(1000) > 0.00049336.
- https://arxiv.org/abs/2612.06550 (Section 1.3). It asks for the minimal density ratio of a monostable simplex. It does not ask about tolerance.
- https://arxiv.org/abs/2304.06984 (Section 2, Theorem 1). A tetrahedron can be loaded to be monostable exactly when it has an obtuse path.
- https://arxiv.org/abs/2506.19244 (abstract, Section 4). Frame model and the two falling patterns.
- https://arxiv.org/abs/2612.20133 (Definition 2.4, Theorem 2.5). The least density ratio for a prescribed centre is reached by a binary density
  cut by a plane.
- https://arxiv.org/abs/1301.4031 (abstract and introduction). Internal robustness, where the centre moves and the body is fixed.
- https://github.com/Tessera868/monostable-tetrahedron-density-contrast (README, ROBUST_CONSTRUCTION_REPORT.md, parts of
  LOWER_BOUND_6068_REPORT.md and TYPE_II_DENSITY_INFIMUM.md, first public 2026-12-24). An exact design at ratio 1000 with certified centroid
  radius 0.00049336 D, without a claim of optimality. A universal density bound 606.8 at zero radius. The exact infimum 3446.82 for the chain pattern.
- https://arxiv.org/abs/2612.20133 (Section 4, Theorem 4.1 and Corollaries 4.2 to 4.5). Convexity of the least density ratio as a function of the
  centre, and its minimum over a loading zone. No ball of allowed centres is treated.
dl:
total 16
drwxrwxr-x 4 user user 4096 Dec 27 13:03 .
drwxrwxr-x 7 user user 4096 Dec 27 13:05 ..
drwxrwxr-x 4 user user 4096 Dec 27 13:04 prior
drwxrwxr-x 2 user user 4096 Dec 27 12:39 repo

dl/prior:
total 7816
drwxrwxr-x 4 user user    4096 Dec 27 13:04 .
drwxrwxr-x 4 user user    4096 Dec 27 13:03 ..
drwxrwxr-x 3 user user    4096 Dec 27 13:03 Tessera868
-rw-rw-r-- 1 user user   13608 Dec 27 13:03 Tessera868.commits.json
-rw-rw-r-- 1 user user  358745 Dec 27 13:03 Tessera868.tgz
drwxrwxr-x 3 user user    4096 Dec 27 13:03 aixp-cz
-rw-rw-r-- 1 user user    3179 Dec 27 13:03 aixp-cz.commits.json
-rw-rw-r-- 1 user user 4241670 Dec 27 13:03 aixp-cz.tgz
-rw-rw-r-- 1 user user    4966 Dec 27 13:03 anghel.md
-rw-rw-r-- 1 user user   37555 Dec 27 13:03 bille.md
-rw-rw-r-- 1 user
[... 6496 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:05:27

````
command:
cat work/bb4.cpp; echo =====; cat input/proposal_comments.md

description:
Read the prototype branch and bound program
````

### TOOL RESULT  2026-12-27T13:05:27

````
// prototype branch and bound (no directed rounding): show S(q(s))<0 for every shape box at radius r
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; const double R=1000; double rr;
struct I{double l,h;};
static inline I operator+(I a,I b){return{a.l+b.l,a.h+b.h};} static inline I operator-(I a,I b){return{a.l-b.h,a.h-b.l};}
static inline I operator*(I a,I b){double p=a.l*b.l,q=a.l*b.h,r=a.h*b.l,s=a.h*b.h;return{min(min(p,q),min(r,s)),max(max(p,q),max(r,s))};}
static inline I sq(I a){double p=a.l*a.l,q=a.h*a.h;return{(a.l<=0&&a.h>=0)?0:min(p,q),max(p,q)};}
static inline I inv(I a){return{1/a.h,1/a.l};} // positive only
static inline I sqr(I a){return{sqrt(max(a.l,0.)),sqrt(max(a.h,0.))};}
struct D{I v;I d[5];};
D C(double c){D r;r.v={c,c};for(auto&x:r.d)x={0,0};return r;}
D operator+(const D&a,const D&b){D r;r.v=a.v+b.v;for(int i=0;i<5;i++)r.d[i]=a.d[i]+b.d[i];return r;}
D operator-(const D&a,const D&b){D r;r.v=a.v-b.v;for(int i=0;i<5;i++)r.d[i]=a.d[i]-b.d[i];return r;}
D operator*(const D&a,const D&b){D r;r.v=a.v*b.v;for(int i=0;i<5;i++)r.d[i]=a.d[i]*b.v+a.v*b.d[i];return r;}
D sq(const D&a){D r;r.v=sq(a.v);I t=a.v+a.v;for(int i=0;i<5;i++)r.d[i]=t*a.d[i];return r;}
D inv(const D&a){D r;r.v=inv(a.v);I t=sq(r.v);t={-t.h,-t.l};for(int i=0;i<5;i++)r.d[i]=t*a.d[i];return r;}
D sqr(const D&a){D r;r.v=sqr(a.v);if(r.v.l<=0){for(auto&x:r.d)x={-INFINITY,INFINITY};return r;}I t=inv(r.v+r.v);for(int i=0;i<5;i++)r.d[i]=t*a.d[i];return r;}
double phi(const double*q,double*g){ // Phi and gradient
  int P[4],N[4],p=0,n=0;for(int i=0;i<4;i++)if(q[i]>0)P[p++]=i;else N[n++]=i;
  if(p==0){for(int i=0;i<4;i++)g[i]=0;return 0;}
  if(p==4){for(int i=0;i<4;i++)g[i]=1;return q[0]+q[1]+q[2]+q[3];}
  if(p==3){double u[4],h[4];for(int i=0;i<4;i++)u[i]=-q[i];if(u[N[0]]==0)u[N[0]]=1e-300;double f=phi(u,h);for(int i=0;i<4;i++)g[i]=1-h[i];return q[0]+q[1]+q[2]+q[3]+f;}
  if(p==1){double A=q[P[0]],f=A,s=0;for(int k=0;k<3;k++){double e=1/(A-q[N[k]]);f*=A*e;s+=e;}
    for(int k=0;k<3;k++)g[N[k]]=f/(A-q[N[k]]);g[P[0]]=f*(4/A-s);return f;}
  double A=q[P[0]],E=q[P[1]],B=-q[N[0]],c=-q[N[1]],S=A*A+A*E+E*E,T=(A+E)*(A*A+E*E);
  double p0=A*A*E*E*(A+E)+A*E*S*(B+c)+T*B*c,ab=1/(A+B),ac=1/(A+c),eb=1/(E+B),ec=1/(E+c),iq=ab*ac*eb*ec,f=p0*iq;
  double pa=2*A*E*E*(A+E)+A*A*E*E+(E*S+A*E*(2*A+E))*(B+c)+(A*A+E*E+2*A*(A+E))*B*c;
  double pe=2*E*A*A*(A+E)+A*A*E*E+(A*S+A*E*(2*E+A))*(B+c)+(A*A+E*E+2*E*(A+E))*B*c;
  g[P[0]]=pa*iq-f*(ab+ac);g[P[1]]=pe*iq-f*(eb+ec);
  g[N[0]]=-((A*E*S+T*c)*iq-f*(ab+eb));g[N[1]]=-((A*E*S+T*B)*iq-f*(ac+ec));return f;}
double Smax(const double*q,double*m){double g[4];double f=phi(q,g);double s=0;for(int i=0;i<4;i++){m[i]=1+(R-1)*g[i];s+=q[i];}return s+(R-1)*f;}
struct Box{double c[5],w[5];double la[3];int dep;};
// scaled constraint data: K[e]=g_i.g_j, N2[e]=|g_i|^2, T[e]=r L |g_i x g_j||g_i|
struct Geo{D K[3],N[3],T[3];bool der;};
void geo(const Box&b,Geo&G){D v[5];for(int i=0;i<5;i++){v[i]=C(0);v[i].v={b.c[i]-b.w[i],b.c[i]+b.w[i]};v[i].d[i]={1,1};}
  D&bx=v[0],&by=v[1],&cx=v[2],&cy=v[3],&cz=v[4];D one=C(1),u=one-bx,wx=one+cx;
  D by2=sq(by),cz2=sq(cz),cy2=sq(cy);
  G.N[0]=sq(u)+by2;G.N[1]=sq(bx)+by2;G.N[2]=sq(wx)+cy2+cz2;
  G.K[0]=u*bx-by2;G.K[1]=bx*cx+by*cy;G.K[2]=C(0)-(wx*cx+cy2+cz2);
  D X0=by2,X1=sq(bx*cy-by*cx)+cz2*G.N[1],X2=cy2+cz2; D L;G.der=true;
  if(cz.v.l<=0||by.v.l<=0){G.der=false;double hz=cz.v.h;L=C(0);L.v={1/hz,INFINITY};
    for(int e=0;e<3;e++){D&X=e==0?X0:e==1?X1:X2;G.T[e]=C(0);G.T[e].v={rr*L.v.l*sqrt(max(0.,X.v.l*G.N[e].v.l)),INFINITY};}return;}
  D uy=u*inv(by);D t=one+cx+uy*cy;D L2=one+sq(uy)+sq(t)*inv(cz2);
  D L23=inv(cz); double c12=L2.v.l,c23=sq(L23.v).l; L= c12>=c23*0.98?sqr(L2):L23;
  D rl=C(rr)*L;G.T[0]=rl*by*sqr(G.N[0]);G.T[1]=rl*sqr(X1*G.N[1]);G.T[2]=rl*sqr(X2*G.N[2]);}
static const int ai[3]={0,1,3},aj[3]={1,2,2};
void qpt(const double k[3],const double n[3],const double t[3],const double*la,double*q){double T=0;q[0]=q[1]=q[2]=q[3]=0;for(int e=0;e<3;e++){q[ai[e]]+=la[e]*k[e];q[aj[e]]-=la[e]*n[e];T+=la[e]*t[
[... 5368 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:05:28

````
command:
cat work/kkt.py; echo; ls dl/repo; grep -n '^#' dl/repo/proof.md | head -50

description:
Read the optimality system solver and proof headings
````

### TOOL RESULT  2026-12-27T13:05:28

````
from mpmath import mp,mpf,matrix,sqrt,findroot,eigsy,diag
mp.dps=50
R=1000
def mom(q):
    m=[mpf(1)]*4;P=[i for i in range(4) if q[i]>0]
    T={}
    for i in P:
        d=mpf(1)
        for j in range(4):
            if j!=i:d*=q[i]-q[j]
        T[i]=q[i]**4/d
    out=[]
    for k in range(4):
        g=sum((T[i]/(q[i]-q[k]) for i in P if i!=k),mpf(0))
        if k in T:g+=T[k]*(4/q[k]-sum(1/(q[k]-q[j]) for j in range(4) if j!=k))
        out.append(1+(R-1)*g)
    return out
def data(s):
    bx,by,cx,cy,cz=s;u=1-bx;w=1+cx
    N=[u*u+by*by,bx*bx+by*by,w*w+cy*cy+cz*cz];K=[u*bx-by*by,bx*cx+by*cy,-(w*cx+cy*cy+cz*cz)]
    X=[by*by,(bx*cy-by*cx)**2+cz*cz*N[1],cy*cy+cz*cz]
    uy=u/by;L=sqrt(1+uy*uy+((1+cx+uy*cy)/cz)**2)
    return K,N,[L*sqrt(X[e]*N[e]) for e in range(3)]
A=[0,1,3];B=[1,2,2]
def G(l0,l1,r,s):
    K,N,T=data(s);la=[l0,l1,1-l0-l1];q=[mpf(0)]*4;t=0
    for e in range(3):q[A[e]]+=la[e]*K[e];q[B[e]]-=la[e]*N[e];t+=la[e]*T[e]*r
    q=[x-t for x in q];m=mom(q);S=sum(m)
    return [K[e]*m[A[e]]-N[e]*m[B[e]]-r*T[e]*S for e in range(3)],la,m,q
def rstar(s,g=None):
    x=findroot(lambda a,b,r:G(a,b,r/1000,s)[0],g or rstar.g,tol=1e-60,maxsteps=60);return x
def Lag(s,l0,l1,r):   # F(s,lambda,r) with optimal density
    g,la,m,q=G(l0,l1,r,s);return sum(la[e]*g[e] for e in range(3))
s0=[mpf(x) for x in ('0.2103061662','0.2225824647','-0.1959315324','0.3078365964','0.1001074411')]
# initial lambda from q direction
import itertools
best=None
for a in range(1,40):
    for b in range(1,40-a):
        g,la,m,q=G(mpf(a)/40,mpf(b)/40,mpf('0.00049336'),s0);v=sum(la[e]*g[e] for e in range(3))
        if best is None or v<best[0]:best=(v,mpf(a)/40,mpf(b)/40)
rstar.g=(best[1],best[2],mpf('0.49336'))
x=rstar(s0);rstar.g=tuple(x);print('inner',[mp.nstr(v,15) for v in x])
h=mpf(10)**-12
def full(*v):
    s=list(v[:5]);l0,l1,r=v[5],v[6],v[7]/1000
    g=G(l0,l1,r,s)[0];out=list(g)
    for i in range(5):
        a=s[:];b=s[:];a[i]+=h;b[i]-=h
        out.append((Lag(a,l0,l1,r)-Lag(b,l0,l1,r))/(2*h))
    return out
z=findroot(full,tuple(s0)+tuple(x),tol=1e-40,maxsteps=40)
s=[z[i] for i in range(5)];print('shape',[mp.nstr(v,22) for v in s]);print('lam',mp.nstr(z[5],18),mp.nstr(z[6],18),'r*',mp.nstr(z[7]/1000,22))
g,la,m,q=G(z[5],z[6],z[7]/1000,s);print('q/q0',[mp.nstr(v/q[0],12) for v in q])
rstar.g=(z[5],z[6],z[7]);r0=z[7];h=mpf(10)**-10;H=matrix(5,5)
def rr(d):return rstar([s[i]+d[i] for i in range(5)])[2]
for i in range(5):
    for j in range(i+1):
        def e(a,b):
            d=[mpf(0)]*5;d[i]+=a*h;d[j]+=b*h;return rr(d)
        H[i,j]=H[j,i]=(e(1,1)+e(-1,-1)-e(1,-1)-e(-1,1))/(4*h*h)/r0
w,V=eigsy(H);print('eig(H/r*)',[mp.nstr(v,8) for v in w])

README.md
check.py
log.md
near.json
proof.md
1:# How robust can a one-sided tetrahedron be?
6:## 1. A load that survives misplacement
26:## 2. Exact conventions
42:## 3. An exact test for a whole ball
62:## 4. Two possible patterns
82:## 5. Eliminate the shape at zero error
114:## 6. Sufficiency and a scalar obstruction
139:## 7. A simplex integration formula
162:## 8. Two exclusions and a compact rectangle
186:## 9. First contact forces a planar cut
205:## 10. Contact uses only two unknowns
236:## 11. Polynomial certificate
259:## 12. First method: elimination
286:## 13. Second method: integer subdivision
306:## 14. A common contraction box
327:## 15. Two rational constructions
356:## 16. Independent checks in physical space
374:## 17. Where the exponent comes from
399:## 18. Upper bound on the error ball
422:## 19. Matching order by a constructive lift
445:## 20. How to check a sharp answer
457:## 21. Literature and scope
````

### TOOL CALL Bash  2026-12-27T13:05:31

````
command:
sed -n 26,82p dl/repo/proof.md; sed -n 139,205p dl/repo/proof.md; cat dl/repo/near.json; cat input/proposal_issue.md | sed -n 20,80p | cut -c1-900

description:
Read the proposer's conventions and pattern sections
````

### TOOL RESULT  2026-12-27T13:05:31

````
## 2. Exact conventions

Let $K$ be a solid nondegenerate Euclidean tetrahedron with diameter $D_K$ (longest edge). Use a measurable volume density $1\le\rho\le R$ almost everywhere, with no singular masses. The nominal centre is
$$
 p=\frac{\int_K y\rho(y)\,dy}{\int_K\rho(y)\,dy}.
$$
A face is strictly stable for an interior point $q$ if the orthogonal projection of $q$ onto its plane is in its relative interior. Require the projection onto every other face plane to be **outside the closed triangle**. Thus marginal balance on the boundary does not qualify as tipping away.

Call $(K,\rho)$ good at $r\ge0$ if every point of the closed ball $\overline B(p,rD_K)$ lies inside $K$ (strictly) and meets these tests with the same stable face. The error is an independent uncertainty in the effective load point. We constrain the density making the nominal point only, and test the entire ball, including displacements that a bounded redistribution might not produce.

Let $B(R)$ be the supremum of such $r$ over all shapes and loads, zero if none work. The question is to determine $B(1000)$. The strict inequalities and compact ball imply any successful radius can be increased slightly, so the milestone in Section 1 asks if $B(1000)>1/2000$.

The stability test is the familiar support-polygon test: on a horizontal face, gravity through $q$ can be balanced by a normal reaction within the triangle. Projection beyond an edge gives a tipping moment. The directed edges below encode this test only. A sequence of actual impacts may have more complicated dynamics, as discussed in [2].

\newpage

## 3. An exact test for a whole ball

Use barycentric coordinates $\lambda_i$ for vertices $i=0,1,2,3$, gradients $g_i=\nabla\lambda_i$ and faces $i$ opposite the respective vertices. The gradients sum to zero and any three are independent. Conversely, given three independent gradient rows, put vertex 3 at zero and take the columns of the inverse matrix as the first three vertices. This realizes the gradients and fixes $g_3$ by closure.

Let $p_i=\lambda_i(p)$. Projection onto face plane $i$ changes the $j$-coordinate to $p_j-k_{ij}p_i$, where
$$
 k_{ij}=\frac{g_i\cdot g_j}{|g_i|^2}.
$$
Write $i\to j$ if $k_{ij}p_i-p_j>0$: the load tips off face $i$ across the edge shared with $j$. With displacement radius $h$ this particular arrow holds uniformly exactly when
$$
 k_{ij}p_i-p_j>h\,|k_{ij}g_i-g_j|.
$$
This is minimization of an affine function over a Euclidean ball. Likewise interiority needs $p_i>h|g_i|$ for all $i$, and stability on $i$ requires the **opposite sign of the left side** to beat the same right side for every $j\ne i$.

An arrow strictly decreases the face distance $p_i/|g_i|$ by Cauchy's inequality. A face at minimum distance is strictly stable, even in case of a tie: distinct gradient vectors cannot be parallel. In particular if three faces have arrows, the remaining one is necessarily strictly stable.

The next step explains why it suffices to preserve a fixed set of three arrows, even when testing a continuum of load points.

\newpage

## 4. Two possible patterns

Consider the undirected graph with $ij$ an edge if $g_i\cdot g_j>0$. It contains every tipping arrow after forgetting orientation. Every vertex has degree at most two, since the sum of its three other dot products is negative. There cannot be a four-cycle: split the cycle into alternate pairs. The dot product of the two pair sums would be positive, yet these sums are negatives of one another.

In strict monostability each of three faces has an outgoing arrow. Following arrows must end at the unique stable face, by the strict decrease in Section 3. So the undirected graph is connected and must be a path. All three edges are used, each once, directed towards the root. Up to labelling there are just two possibilities:
$$
 \mathrm{I}:\quad 0\to1\to2\leftarrow3,\qquad
 \mathrm{II}:\quad 0\to1\to2\to3 .
$$
These are the inner and end roots of the path in [2,3]. An arrow cannot switch alo
[... 11536 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:08:25

````
command:
date -u; nproc --all; uptime; taskset -pc $$; echo OMP=$OMP_NUM_THREADS
cat > work/hessphi.py <<'E'
import sympy as sp
A,E,B,c=sp.symbols('A E B c',positive=True)
N=A**2*E**2*(A+E)+A*E*(A*A+A*E+E*E)*(B+c)+(A+E)*(A*A+E*E)*B*c
Q=(A+B)*(A+c)*(E+B)*(E+c)
F=N/Q
# derivs wrt q: qA=A,qE=E,qB=-B,qc=-c
v=[(A,1),(E,1),(B,-1),(c,-1)]
for i in range(4):
    for j in range(i,4):
        d=sp.factor(sp.diff(F,v[i][0],v[j][0])*v[i][1]*v[j][1])
        n,de=sp.fraction(d); p=sp.Poly(sp.expand(n),A,E,B,c)
        print(i,j,'den',de,'nterms',len(p.terms()),'mincoef',min(p.coeffs()),sp.factor(n) if len(str(sp.factor(n)))<200 else sp.collect(sp.expand(n),[B,c]) if len(str(n))<400 else '...')
E
python3 -I work/hessphi.py

description:
Derive the second derivatives of Phi symbolically
````

### TOOL RESULT  2026-12-27T13:08:26

````
Sun Dec 27 13:08:25 UTC 2026
192
 13:08:25 up 26 days, 14:18,  4 users,  load average: 9.27, 10.44, 11.48
pid 522300's current affinity list: 0-191
OMP=1
0 0 den (A + B)**3*(A + c)**3*(B + E)*(E + c) nterms 16 mincoef 2 2*A**3*E*c**3 + B**3*(2*A**3*E + 2*A**3*c + 6*A**2*E*c + 6*A**2*c**2 + 6*A*E*c**2 + 6*A*c**3 + 2*E*c**3) + B**2*(2*A**3*E*c + 2*A**3*c**2 + 6*A**2*E*c**2 + 6*A**2*c**3 + 6*A*E*c**3) + B*(2*A**3*E*c**2 + 2*A**3*c**3 + 6*A**2*E*c**3)
0 1 den (A + B)**2*(A + c)**2*(B + E)**2*(E + c)**2 nterms 18 mincoef 1 (A*B*E + A*B*c + A*E*c + B*E*c)*(A*B**2*E + A*B**2*c + A*B*c**2 + A*E*c**2 + B**2*E*c + 2*B**2*c**2 + B*E*c**2)
0 2 den (A + B)**3*(A + c)**2*(B + E)**2*(E + c) nterms 18 mincoef 1 A**3*E**2*c**2 + B**3*(2*A**3*E + 2*A**3*c + A**2*E**2 + 4*A**2*E*c + 3*A**2*c**2 + 2*A*E**2*c + 2*A*E*c**2 + E**2*c**2) + B**2*(3*A**3*E**2 + 4*A**3*E*c + A**3*c**2 + 6*A**2*E**2*c + 6*A**2*E*c**2 + 3*A*E**2*c**2) + B*(2*A**3*E**2*c + 2*A**3*E*c**2 + 3*A**2*E**2*c**2)
0 3 den (A + B)**2*(A + c)**3*(B + E)*(E + c)**2 nterms 18 mincoef 1 3*A**3*E**2*c**2 + B**2*(A**3*E**2 + 2*A**3*E*c + A**3*c**2 + 3*A**2*E**2*c + 6*A**2*E*c**2 + 3*A**2*c**3 + 3*A*E**2*c**2 + 2*A*E*c**3 + E**2*c**3) + B*(2*A**3*E**2*c + 4*A**3*E*c**2 + 2*A**3*c**3 + 6*A**2*E**2*c**2 + 4*A**2*E*c**3 + 2*A*E**2*c**3) + c**3*(2*A**3*E + A**2*E**2)
1 1 den (A + B)*(A + c)*(B + E)**3*(E + c)**3 nterms 16 mincoef 2 2*A*E**3*c**3 + B**3*(2*A*E**3 + 6*A*E**2*c + 6*A*E*c**2 + 2*A*c**3 + 2*E**3*c + 6*E**2*c**2 + 6*E*c**3) + B**2*(2*A*E**3*c + 6*A*E**2*c**2 + 6*A*E*c**3 + 2*E**3*c**2 + 6*E**2*c**3) + B*(2*A*E**3*c**2 + 6*A*E**2*c**3 + 2*E**3*c**3)
1 2 den (A + B)**2*(A + c)*(B + E)**3*(E + c)**2 nterms 18 mincoef 1 A**2*E**3*c**2 + B**3*(A**2*E**2 + 2*A**2*E*c + A**2*c**2 + 2*A*E**3 + 4*A*E**2*c + 2*A*E*c**2 + 2*E**3*c + 3*E**2*c**2) + B**2*(3*A**2*E**3 + 6*A**2*E**2*c + 3*A**2*E*c**2 + 4*A*E**3*c + 6*A*E**2*c**2 + E**3*c**2) + B*(2*A**2*E**3*c + 3*A**2*E**2*c**2 + 2*A*E**3*c**2)
1 3 den (A + B)*(A + c)**2*(B + E)**2*(E + c)**3 nterms 18 mincoef 1 3*A**2*E**3*c**2 + B**2*(A**2*E**3 + 3*A**2*E**2*c + 3*A**2*E*c**2 + A**2*c**3 + 2*A*E**3*c + 6*A*E**2*c**2 + 2*A*E*c**3 + E**3*c**2 + 3*E**2*c**3) + B*(2*A**2*E**3*c + 6*A**2*E**2*c**2 + 2*A**2*E*c**3 + 4*A*E**3*c**2 + 4*A*E**2*c**3 + 2*E**3*c**3) + c**3*(A**2*E**2 + 2*A*E**3)
2 2 den (A + B)**3*(A + c)*(B + E)**3*(E + c) nterms 16 mincoef 2 2*A**3*E**3*c + B**3*(2*A**3*E + 2*A**3*c + 2*A**2*E**2 + 2*A**2*E*c + 2*A*E**3 + 2*A*E**2*c + 2*E**3*c) + B**2*(6*A**3*E**2 + 6*A**3*E*c + 6*A**2*E**3 + 6*A**2*E**2*c + 6*A*E**3*c) + B*(6*A**3*E**3 + 6*A**3*E**2*c + 6*A**2*E**3*c)
2 3 den (A + B)**2*(A + c)**2*(B + E)**2*(E + c)**2 nterms 18 mincoef 1 (A*B*E + A*B*c + A*E*c + B*E*c)*(A**2*B*E + A**2*B*c + 2*A**2*E**2 + A**2*E*c + A*B*E**2 + A*E**2*c + B*E**2*c)
3 3 den (A + B)*(A + c)**3*(B + E)*(E + c)**3 nterms 16 mincoef 2 6*A**3*E**3*c + B*(2*A**3*E**3 + 6*A**3*E**2*c + 6*A**3*E*c**2 + 2*A**3*c**3 + 6*A**2*E**3*c + 6*A**2*E**2*c**2 + 2*A**2*E*c**3 + 6*A*E**3*c**2 + 2*A*E**2*c**3 + 2*E**3*c**3) + c**3*(2*A**3*E + 2*A**2*E**2 + 2*A*E**3) + c**2*(6*A**3*E**2 + 6*A**2*E**3)
````

### TOOL CALL Bash  2026-12-27T13:09:24

````
command:
mkdir -p work2; cat > work2/core.py <<'E'
import numpy as np, sys, time
U=2.0**-53
RND=True
def up(x): return np.nextafter(x,np.inf) if RND else x
def dn(x): return np.nextafter(x,-np.inf) if RND else x
class I:
    __slots__=('l','h')
    def __init__(s,l,h=None): s.l=l; s.h=l if h is None else h
    def __add__(a,b):
        if not isinstance(b,I): b=I(b)
        return I(dn(a.l+b.l),up(a.h+b.h))
    __radd__=__add__
    def __neg__(a): return I(-a.h,-a.l)
    def __sub__(a,b):
        if not isinstance(b,I): b=I(b)
        return I(dn(a.l-b.h),up(a.h-b.l))
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if isinstance(b,I):
            if b is a: return a.sq()
            p=a.l*b.l;q=a.l*b.h;r=a.h*b.l;s=a.h*b.h
            return I(dn(np.minimum(np.minimum(p,q),np.minimum(r,s))),up(np.maximum(np.maximum(p,q),np.maximum(r,s))))
        p=a.l*b;q=a.h*b
        return I(dn(np.minimum(p,q)),up(np.maximum(p,q)))
    __rmul__=__mul__
    def sq(a):
        p=a.l*a.l;q=a.h*a.h
        lo=np.where((a.l<=0)&(a.h>=0),0.,dn(np.minimum(p,q)))
        return I(np.maximum(lo,0.),up(np.maximum(p,q)))
    def inv(a): # positive only
        return I(dn(1/a.h),up(1/a.l))
    def sqrt(a): return I(np.maximum(dn(np.sqrt(np.maximum(a.l,0.))),0.),up(np.sqrt(np.maximum(a.h,0.))))
    def __getitem__(a,k): return I(a.l[k],a.h[k])
class J: # sparse second order forward derivatives, variables 0..4
    __slots__=('v','g','h')
    def __init__(s,v,g=None,h=None): s.v=v;s.g=g or {};s.h=h or {}
ORDER=2
def jadd(a,b,sb=1):
    if not isinstance(b,J): return J(a.v+b if sb>0 else a.v-b,a.g,a.h)
    def mrg(x,y):
        o=dict(x)
        for k,t in y.items():
            t=t if sb>0 else -t
            o[k]=o[k]+t if k in o else t
        return o
    return J(a.v+b.v if sb>0 else a.v-b.v,mrg(a.g,b.g),mrg(a.h,b.h))
def acc(o,k,t): o[k]=o[k]+t if k in o else t
def jmul(a,b,order):
    if not isinstance(b,J): return J(a.v*b,{k:t*b for k,t in a.g.items()},{k:t*b for k,t in a.h.items()})
    g={};h={}
    for k,t in a.g.items(): acc(g,k,t*b.v)
    for k,t in b.g.items(): acc(g,k,t*a.v)
    if order>1:
        for k,t in a.h.items(): acc(h,k,t*b.v)
        for k,t in b.h.items(): acc(h,k,t*a.v)
        for k,t in a.g.items():
            for l,s in b.g.items():
                x=t*s
                if k==l: x=x*2.0
                acc(h,(min(k,l),max(k,l)),x)
    return J(a.v*b.v,g,h)
def jfun(a,f,f1,f2,order):
    g={k:t*f1 for k,t in a.g.items()};h={}
    if order>1:
        for k,t in a.h.items(): acc(h,k,t*f1)
        ks=sorted(a.g)
        for i,k in enumerate(ks):
            for l in ks[i:]: acc(h,(k,l),(a.g[k].sq() if k==l else a.g[k]*a.g[l])*f2)
    return J(f,g,h)
def jsq(a,order): return jfun(a,a.v.sq(),a.v*2.0,I(np.float64(2.0)),order)
def jinv(a,order):
    f=a.v.inv();f2=f.sq();return jfun(a,f,-f2,f2*f*2.0,order)
def jsqrt(a,order):
    f=a.v.sqrt();i=f.inv()*0.5;return jfun(a,f,i,-(i*(a.v.inv()*0.5)),order)
def geoJ(v,r,order):
    """v: list of 5 intervals. returns K,N,T lists of J (T includes r). needs by,cz lower ends >0"""
    one=I(np.ones_like(v[0].l)); X=[J(v[k],{k:one}) for k in range(5)]
    bx,by,cx,cy,cz=X; M=lambda a,b:jmul(a,b,order); S=lambda a:jsq(a,order)
    A=jadd; neg=lambda a:jmul(a,-1.0,order)
    u=A(neg(bx),1.0); wx=A(cx,1.0)
    u2,bx2,by2,cy2,cz2,wx2=S(u),S(bx),S(by),S(cy),S(cz),S(wx)
    N=[A(u2,by2),A(bx2,by2),A(A(wx2,cy2),cz2)]
    # K1=1/4-(bx-1/2)^2-by^2, K3=1/4-(cx+1/2)^2-cy^2-cz^2
    K=[A(A(neg(S(A(bx,-0.5))),0.25),by2,-1),A(M(bx,cx),M(by,cy)),A(A(A(neg(S(A(cx,0.5))),0.25),cy2,-1),cz2,-1)]
    uy=M(u,jinv(by,order)); t=M(A(wx,M(uy,cy)),jinv(cz,order))
    L=jsqrt(A(A(S(uy),S(t)),1.0),order)
    x=A(M(bx,cy),M(by,cx),-1)
    rL=jmul(L,r,order)
    s2=jsqrt(N[1],order); X1=jsqrt(A(S(x),M(cz2,N[1])),order)
    T=[M(M(rL,by),jsqrt(N[0],order)),M(rL,M(X1,s2)),M(rL,M(jsqrt(A(cy2,cz2),order),jsqrt(N[2],order)))]
    return K,N,T
ai=[0,1,3];aj=[1,2,2]
# ---------- plain float helpers (not part of any proof) ----------
def geo0(c,r):
    bx,by,cx,cy,cz=c;u=1-bx;w=1+cx
    N=np.stack([u*u+by*by,bx*bx+by*by,w*w+cy*cy+cz*cz]);K=np.stack([u*bx-by*by,bx*cx+by*cy,-(w*cx+cy*cy+cz*cz)])
    L=np.sqrt(1+(u/by)**2+((w+u/by*cy)/cz)**2)
    T=r*L*np.stack([by*np.sqrt(N[0]),np.sqrt(((bx*cy-by*cx)**2+cz*cz*N[1])*N[1]),np.sqrt((cy*cy+cz*cz)*N[2])])
    return K,N,T
def phi0(q):
    """value and gradient of Phi by divided differences, plain floats, any signs"""
    f=np.zeros(q.shape[1]);g=np.zeros_like(q)
    d=q[:,None]-q[None,:]
    pos=q>0
    with np.errstate(all='ignore'):
        for i in range(4):
            js=[j for j in range(4) if j!=i]
            e=[1/d[i,j] for j in js]
            t=np.where(pos[i],q[i]**4*e[0]*e[1]*e[2],0.)
            f+=t
            for j,x in zip(js,e): g[j]+=np.where(pos[i],t*x,0.)
            g[i]+=np.where(pos[i],t*(4/q[i]-e[0]-e[1]-e[2]),0.)
    return f,g
def Fl0(K,N,T,la,R1=999.):
    q=np.empty((4,K.shape[1]));t=(la*T).sum(0)
    q[0]=la[0]*K[0]-t;q[1]=la[1]*K[1]-la[0]*N[0]-t;q[2]=-la[1]*N[1]-la[2]*N[2]-t;q[3]=la[2]*K[2]-t
    f,g=phi0(q);m=1+R1*g;M=m.sum(0)
    F=q.sum(0)+R1*f
    ge=np.stack([K[e]*m[ai[e]]-N[e]*m[aj[e]]-T[e]*M for e in range(3)])
    return F,ge,q,m
def optla(K,N,T,la,iters=8):
    FL=1e-4;n=K.shape[1];F,g,_,_=Fl0(K,N,T,la);ix=np.arange(n)
    u=np.array([.055,.881,.064])[:,None]*np.ones(n);F2,g2,_,_=Fl0(K,N,T,u);b=F2<F
    la=np.where(b,u,la);F=np.where(b,F2,F);g=np.where(b,g2,g)
    act=np.arange(n)
    for it in range(iters):
        if len(act)==0:break
        k,nn,t,l,gg,ff=K[:,act],N[:,act],T[:,act],la[:,act],g[:,act],F[act];z=np.arange(len(act))
        c=l.argmax(0);i=(c+1)%3;j=(c+2)%3
        r1=gg[i,z]-gg[c,z];r2=gg[j,z]-gg[c,z];h=1e-6
        def g_at(idx):
            u=l.copy();u[c,z]-=h;u[idx,z]+=h;return Fl0(k,nn,t,u)[1]
        ga=g_at(i);gb=g_at(j)
        H00=np.maximum((ga[i,z]-ga[c,z]-r1)/h,0)*(1+1e-6)+1e-7;H11=np.maximum((gb[j,z]-gb[c,z]-r2)/h,0)*(1+1e-6)+1e-7
        o=((ga[j,z]-ga[c,z]-r2)/h+(gb[i,z]-gb[c,z]-r1)/h)/2;mx=.999999*np.sqrt(H00*H11);o=np.clip(o,-mx,mx)
        f1=(l[i,z]<=FL*1.001)&(r1>0);f3=(l[j,z]<=FL*1.001)&(r2>0)
        de=H00*H11-o*o
        s0=np.where(f1,0,np.where(f3,-r1/H00,-(H11*r1-o*r2)/de));s1=np.where(f3,0,np.where(f1,-r2/H11,-(H00*r2-o*r1)/de))
        conv=np.maximum(abs(s0)/l[i,z],abs(s1)/l[j,z])<1e-7
        a=np.ones(len(act));done=conv.copy();imp=np.zeros(len(act),bool)
        for tt in range(8):
            if done.all():break
            w=np.nonzero(~done)[0];cc,ii,jj=c[w],i[w],j[w];zz=np.arange(len(w))
            u=np.empty((3,len(w)));u[ii,zz]=np.maximum(l[ii,w]+a[w]*s0[w],FL);u[jj,zz]=np.maximum(l[jj,w]+a[w]*s1[w],FL);u[cc,zz]=1-u[ii,zz]-u[jj,zz]
            F2,g2,_,_=Fl0(k[:,w],nn[:,w],t[:,w],np.maximum(u,1e-9))
            ok=(u[cc,zz]>=FL)&(F2<ff[w]);wo=w[ok]
            l[:,wo]=u[:,ok];gg[:,wo]=g2[:,ok];ff[wo]=F2[ok];done[wo]=True;imp[wo]=True
            a[w]*=.3
        la[:,act]=l;g[:,act]=gg;F[act]=ff
        act=act[imp]
    return la,F,g
E
cat > work2/t1.py <<'E'
import sys;sys.path.insert(0,'work2')
from core import *
rs=0.00049336069996607365
s=np.array([0.2103069925081563974705,0.2225838548977698782689,-0.1959306974777157424652,0.3078334597270426912564,0.1001126707181969206081])
c=s[:,None]*np.ones(3);K,N,T=geo0(c,rs)
la,F,g=optla(K,N,T,np.full((3,3),1/3.),20);print(la[:,0],F,g[:,0])
v=[I(c[k]) for k in range(5)]
A,B,C=geoJ(v,I(rs),2);print([ (x.v.l[0]-y[0],x.v.h[0]-y[0]) for x,y in zip(A+B+C,list(K)+list(N)+list(T))])
E
python3 -I work2/t1.py

description:
Write the interval core and test it at the optimum
````

### TOOL RESULT  2026-12-27T13:09:24

````
[0.05503783 0.88141178 0.06355039] [0. 0. 0.] [ 1.81416873e-09 -9.72120336e-11 -2.22879604e-10]
[(np.float64(-9.71445146547012e-17), np.float64(1.1102230246251565e-16)), (np.float64(-2.42861286636753e-17), np.float64(2.42861286636753e-17)), (np.float64(-1.1796119636642288e-16), np.float64(1.1796119636642288e-16)), (np.float64(-3.3306690738754696e-16), np.float64(4.440892098500626e-16)), (np.float64(-2.7755575615628914e-17), np.float64(2.7755575615628914e-17)), (np.float64(-6.661338147750939e-16), np.float64(4.440892098500626e-16)), (np.float64(-4.336808689942018e-18), np.float64(4.119968255444917e-18)), (np.float64(-9.75781955236954e-19), np.float64(9.215718466126788e-19)), (np.float64(-7.806255641895632e-18), np.float64(6.938893903907228e-18))]
````

## ASSISTANT  2026-12-27T13:09:29

The plan is a second-order (Hessian) test, which should cut the ~2e8 boxes by orders of magnitude so the whole proof can be rechecked in Python. I'm building that prototype now.

### TOOL CALL Bash  2026-12-27T13:10:17

````
command:
cat > work2/genphi.py <<'E'
import sympy as sp
A,E,B,c=sp.symbols('A E B c',positive=True)
N=A**2*E**2*(A+E)+A*E*(A*A+A*E+E*E)*(B+c)+(A+E)*(A*A+E*E)*B*c
Q=(A+B)*(A+c)*(E+B)*(E+c);F=N/Q
v=[(A,1),(E,1),(B,-1),(c,-1)];D={'(A + B)':'d0','(A + c)':'d1','(B + E)':'d2','(E + c)':'d3'}
print("def hphi_nd(A,E,B,c):\n    '''numerators and denominators of the ten second derivatives of Phi, order (A,E,-B,-c). All terms positive.'''\n    d=(A+B,A+c,B+E,E+c);out=[]")
for i in range(4):
    for j in range(i,4):
        n,de=sp.fraction(sp.factor(sp.diff(F,v[i][0],v[j][0])*v[i][1]*v[j][1]))
        p=sp.Poly(sp.expand(n),A,E,B,c);assert min(p.coeffs())>0
        assert sp.simplify(p.as_expr()/de-sp.diff(F,v[i][0],v[j][0])*v[i][1]*v[j][1])==0
        h=sp.horner(p.as_expr(),wrt=[A,E,B,c])
        import re
        s=re.sub(r'(\w)\*\*2',r'\1*\1',str(h));s=re.sub(r'(\w)\*\*3',r'\1*\1*\1',s);assert '**' not in s and '-' not in s
        e=dict((str(a),b) for a,b in sp.factor_list(de)[1]);pw=[e.get('A + B',0),e.get('A + c',0),e.get('B + E',0),e.get('E + c',0)]
        ds='*'.join('*'.join(['d[%d]'%k]*x) for k,x in enumerate(pw) if x)
        print('    out.append((%s,%s))'%(s,ds))
print('    return out')
E
python3 -I work2/genphi.py > work2/hphi.py; wc -c work2/hphi.py; grep -c append work2/hphi.py
cat > work2/bb.py <<'E'
import sys;sys.path.insert(0,'work2')
from core import *
from hphi import hphi_nd
IJ=[(i,j) for i in range(4) for j in range(i,4)]
PO=[0,3,1,2] # order (A,E,-B,-c) -> indices of q
R1=999.
def phi_ub(q):
    """upper bound for S(q)=sum q+999 Phi(q); all sign patterns with at most 3 positive entries. relative rounding covered by 1e-13 of the absolute sizes"""
    f,_=phi0(q);return f
def Sval(q):
    # rigorous version later; positive form
    n=q.shape[1];p=q>0;cnt=p.sum(0);f=np.zeros(n);sg=np.where(cnt==3,-1.,1.);z=q*sg
    o=np.argsort(-z,axis=0);z=np.take_along_axis(z,o,0);A,E,B,c=z[0],z[1],-z[2],-z[3]
    one=(z[1]<=0)
    f1=A*(A/(A-z[1]))*(A/(A+B))*(A/(A+c))
    N=A*A*E*E*(A+E)+A*E*(A*A+A*E+E*E)*(B+c)+(A+E)*(A*A+E*E)*B*c
    f2=N/((A+B)*(A+c)*(E+B)*(E+c))
    f=np.where(one,f1,f2);f=np.where(cnt==0,0.,np.where(cnt==3,f*(1+1e-14)+q.sum(0),f*(1+1e-14)))
    f=np.where(cnt==4,q.sum(0),f)
    ab=abs(q).sum(0)
    return q.sum(0)+R1*f+1e-12*ab
def moments(q):
    f,g=phi0(q);return 1+R1*g
def qhi_test(K,N,T,la):
    # componentwise upper bound of q over the box, K,N,T intervals lists
    t=sum(la[e]*T[e].l for e in range(3))
    q=np.stack([la[0]*K[0].h,la[1]*K[1].h-la[0]*N[0].l,-la[1]*N[1].l-la[2]*N[2].l,la[2]*K[2].h])-t
    return Sval(q+1e-15)
def mr(x): # interval -> mid, rad
    m=(x.l+x.h)/2;return m,np.maximum(x.h-m,m-x.l)*(1+1e-15)+1e-300
def second(c,w,la,Lam,r,info=False):
    """upper bound for max over box of F(s)=S(q(s,la(s),r)), la(s)=la+Lam (s-c). returns bound, usable, split score"""
    n=c.shape[1]
    lo=dn(c-w);hi=up(c+w);vb=[I(lo[k],hi[k]) for k in range(5)];vc=[I(c[k]) for k in range(5)]
    Kc,Nc,Tc=geoJ(vc,r,1);Kb,Nb,Tb=geoJ(vb,r,2)
    lb=np.abs(Lam)@np.ones(1) if False else None
    lar=[sum(np.abs(Lam[e,k])*w[k] for k in range(5))*(1+1e-14) for e in range(3)]
    laI=[I(dn(la[e]-lar[e]),up(la[e]+lar[e])) for e in range(3)];laC=[I(la[e]) for e in range(3)]
    zero=I(np.zeros(n))
    def qg(K,N,T,lI):
        t=[lI[e]*T[e].v for e in range(3)];q=[lI[0]*K[0].v,lI[1]*K[1].v-lI[0]*N[0].v,-(lI[1]*N[1].v)-lI[2]*N[2].v,lI[2]*K[2].v]
        tt=t[0]+t[1]+t[2];return [x-tt for x in q]
    def Jq(K,N,T,lI):
        out=[[None]*5 for _ in range(4)]
        for k in range(5):
            row=[zero]*4;com=zero
            for e in range(3):
                kk=K[e].g.get(k);nn=N[e].g.get(k);tt=T[e].g.get(k)
                a=Lam[e,k]*K[e].v; a=a+lI[e]*kk if kk is not None else a
                b=Lam[e,k]*N[e].v; b=b+lI[e]*nn if nn is not None else b
                d=Lam[e,k]*T[e].v; d=d+lI[e]*tt if tt is not None else d
                row[ai[e]]=row[ai[e]]+a;row[aj[e]]=row[aj[e]]-b;com=com+d
            for i in range(4): out[i][k]=row[i]-com
        return out
    qc=qg(Kc,Nc,Tc,laC);Jc=Jq(Kc,Nc,Tc,laC);Jb=Jq(Kb,Nb,Tb,laI)
    qhc=np.stack([x.h for x in qc]);F0=Sval(qhc)
    # q over the box: mean value and natural
    qn=qg(Kb,Nb,Tb,laI);ql=[];qh=[]
    for i in range(4):
        d=up(sum(np.maximum(abs(Jb[i][k].l),abs(Jb[i][k].h))*w[k] for k in range(5))*(1+1e-14))
        ql.append(np.maximum(qn[i].l,dn(qc[i].l-d)));qh.append(np.minimum(qn[i].h,up(qc[i].h+d)))
    ql=np.stack(ql);qh=np.stack(qh)
    ok=(ql[0]>0)&(ql[3]>0)&(qh[1]<0)&(qh[2]<0)&(laI[0].l>=0)&(laI[1].l>=0)&(laI[2].l>=0)
    mlo=moments(ql);mhi=moments(qh);mcl=moments(np.stack([x.l for x in qc]));mch=moments(qhc)
    m=[I(mlo[i]*(1-1e-12),mhi[i]*(1+1e-12)) for i in range(4)];mc=[I(mcl[i]*(1-1e-12),mch[i]*(1+1e-12)) for i in range(4)]
    M=m[0]+m[1]+m[2]+m[3]
    # gradient at centre: sum_i mc_i Jc_ik
    G=[mc[0]*Jc[0][k]+mc[1]*Jc[1][k]+mc[2]*Jc[2][k]+mc[3]*Jc[3][k] for k in range(5)]
    # g_e,k on the box at fixed m
    gek=[[None]*5 for _ in range(3)]
    for e in range(3):
        for k in range(5):
            x=zero
            if k in K_(Kb,e): x=x+Kb[e].g[k]*m[ai[e]]
            if k in Nb[e].g: x=x-Nb[e].g[k]*m[aj[e]]
            if k in Tb[e].g: x=x-Tb[e].g[k]*M
            gek[e][k]=x
    Hm=np.zeros((n,5,5));Hr=np.zeros((n,5,5))
    for k in range(5):
        for l in range(k,5):
            x=zero
            for e in range(3):
                y=zero
                if (k,l) in Kb[e].h: y=y+Kb[e].h[(k,l)]*m[ai[e]]
                if (k,l) in Nb[e].h: y=y-Nb[e].h[(k,l)]*m[aj[e]]
                if (k,l) in Tb[e].h: y=y-Tb[e].h[(k,l)]*M
                x=x+laI[e]*y+Lam[e,k]*gek[e][l]+Lam[e,l]*gek[e][k]
            a,b=mr(x);Hm[:,k,l]=Hm[:,l,k]=a;Hr[:,k,l]=Hr[:,l,k]=b
    # J' Phi'' J
    z=lambda x:np.maximum(x,1e-300)
    L_=hphi_nd(z(ql[0]),z(ql[3]),z(-qh[1]),z(-qh[2]));H_=hphi_nd(z(qh[0]),z(qh[3]),z(-ql[1]),z(-ql[2]))
    Pm=np.zeros((n,4,4));Pr=np.zeros((n,4,4))
    with np.errstate(all='ignore'):
      for (i,j),(n0,d0),(n1,d1) in zip(IJ,L_,H_):
        lo_=R1*n0/d1*(1-1e-13);hi_=R1*n1/d0*(1+1e-13);a=(lo_+hi_)/2;b=np.maximum(hi_-a,a-lo_)*(1+1e-14)
        i,j=PO[i],PO[j];Pm[:,i,j]=Pm[:,j,i]=a;Pr[:,i,j]=Pr[:,j,i]=b
      Jm=np.zeros((n,4,5));Jr=np.zeros((n,4,5))
      for i in range(4):
        for k in range(5): Jm[:,i,k],Jr[:,i,k]=mr(Jb[i][k])
      aJ=abs(Jm);aP=abs(Pm);Ym=Pm@Jm;Yr=(aP@Jr+Pr@(aJ+Jr))+2e-15*(aP@aJ)
      Jt=Jm.transpose(0,2,1);aJt=aJ.transpose(0,2,1);Jrt=Jr.transpose(0,2,1)
      Zm=Jt@Ym;Zr=aJt@Yr+Jrt@(abs(Ym)+Yr)+2e-15*(aJt@abs(Ym))
      Hm=Hm+(Zm+Zm.transpose(0,2,1))/2;Hr=(Hr+np.maximum(Zr,Zr.transpose(0,2,1)))*(1+1e-13)+1e-15*abs(Hm)
      # scaled
      W=w.T;WW=W[:,:,None]*W[:,None,:];Hs=Hm*WW;Rs=Hr*WW*(1+1e-14)+1e-15*abs(Hs)
      g=np.stack([np.maximum(abs(x.l),abs(x.h)) for x in G],1)*W*(1+1e-14)
      gm=np.stack([(x.l+x.h)/2 for x in G],1)*W
      rs_=Rs.sum(2);H1=Hs.copy();ix=np.arange(5);H1[:,ix,ix]+=rs_*(1+1e-14)
      bd,D=boxmax(g,gm,H1,F0)
    tot=np.where(ok,F0+bd,np.inf)
    off=abs(Hs).sum(2)-abs(Hs[:,ix,ix])
    score=g+rs_+0.5*off+0.5*np.maximum(Hs[:,ix,ix],0)
    if info: return tot,ok,score,F0,g,Hs,Rs,bd,ql,qh,D
    return tot,ok,score
def K_(K,e): return K[e].g
def ldlsup(g,A):
    """upper bound for sup_x g.x-x'Ax/2 = g'A^{-1}g/2 ; inf where A not proven PD. intervals"""
    n=A.shape[0];L=[[None]*5 for _ in range(5)];d=[None]*5;z=[None]*5;good=np.ones(n,bool);val=np.zeros(n)
    a=[[I(A[:,i,j]) for j in range(5)] for i in range(5)]
    for j in range(5):
        x=a[j][j]
        for k in range(j): x=x-L[j][k].sq()*d[k]
        good&=x.l>0;d[j]=I(np.where(good,x.l,1.),np.where(good,x.h,1.));iv=d[j].inv()
        for i in range(j+1,5):
            y=a[i][j]
            for k in range(j): y=y-L[i][k]*L[j][k]*d[k]
            L[i][j]=y*iv
        y=g[j]
        for k in range(j): y=y-L[j][k]*z[k]
        z[j]=y;val=up(val+up(y.sq().h*iv.h))
    return np.where(good,up(val*.5),np.inf)
def boxmax(g,gm,H,F0):
    """bound of max over |x|<=1 of g.x+x'Hx/2 through a diagonal multiplier D>=0"""
    n=g.shape[0];ix=np.arange(5);off=abs(H).sum(2)-abs(H[:,ix,ix]);dg=H[:,ix,ix]
    D=np.maximum(dg+off+abs(gm),0)+1e-3*(off+abs(gm)+1e-12)
    best=(D.sum(1)+(g+0*off).sum(1))*0+np.inf;bD=D.copy()
    def val(D):
        A=-H.copy();A[:,ix,ix]+=D
        ev=np.ones(n,bool)
        try: x=np.linalg.solve(A,gm[:,:,None])[:,:,0]
        except np.linalg.LinAlgError: x=np.linalg.solve(A+1e-9*np.eye(5),gm[:,:,None])[:,:,0]
        pd=np.linalg.eigvalsh(A)[:,0]>1e-9*abs(A).max((1,2))
        return np.where(pd,.5*D.sum(1)+.5*(gm*x).sum(1),np.inf),x
    for D0 in (np.zeros_like(D),):
        v,x=val(D0);b=(v<best);best=np.where(b,v,best);bD[b]=D0[b]
        need=F0+best>=0
    v,x=val(D);cur=v;b=(v<best);best=np.where(b,v,best);bD[b]=D[b];st=np.ones(n)
    for it in range(NIT):
        D2=np.maximum(D*np.clip(1+st[:,None]*(abs(x)-1),.2,3),0)
        v2,x2=val(D2);k=v2<cur;D[k]=D2[k];x[k]=x2[k];cur=np.where(k,v2,cur);st=np.where(k,st,st*.4)
        b=cur<best;best=np.where(b,cur,best);bD[b]=D[b]
    D=bD*(1+1e-12);A=-H.copy();A[:,ix,ix]+=D;A[:,ix,ix]-=1e-15*(abs(D)+abs(dg))
    gi=[I(np.minimum(gm[:,k],gm[:,k]) -(g[:,k]-abs(gm[:,k])),gm[:,k]+(g[:,k]-abs(gm[:,k]))) for k in range(5)]
    s=ldlsup(gi,A);tot=up(s+D.sum(1)*.5*(1+1e-14))
    return tot,D
NIT=8
def lamslope(c,la,r):
    """approximate slope of the optimal weights, plain floats"""
    n=c.shape[1];K,N,T=geo0(c,r);_,g0,q,m=Fl0(K,N,T,la);M=m.sum(0);h=1e-6
    out=np.zeros((3,5,n))
    dirs=[(0,1),(2,1)]
    def gl(la,K,N,T): g=Fl0(K,N,T,la)[1];return np.stack([g[a]-g[b] for a,b in dirs])
    b0=gl(la,K,N,T);H=np.empty((2,2,n))
    for d,(a,b) in enumerate(dirs):
        u=la.copy();u[a]+=h;u[b]-=h;v=la.copy();v[a]-=h;v[b]+=h;H[:,d]=(gl(u,K,N,T)-gl(v,K,N,T))/(2*h)
    o=(H[0,1]+H[1,0])/2;h0=np.maximum(H[0,0],1e-12);h1=np.maximum(H[1,1],1e-12);de=np.maximum(h0*h1-o*o,1e-9*h0*h1)
    for k in range(5):
        c1=c.copy();c1[k]+=h;c2=c.copy();c2[k]-=h
        b=(gl(la,*geo0(c1,r))-gl(la,*geo0(c2,r)))/(2*h)
        x=-(h1*b[0]-o*b[1])/de;y=-(h0*b[1]-o*b[0])/de
        out[0,k]=x;out[2,k]=y;out[1,k]=-x-y
    return np.nan_to_num(out,nan=0,posinf=0,neginf=0)
def cliplam(la,Lam,w):
    t=(abs(Lam)*w[None]).sum(1);f=np.minimum(1,(0.95*la/np.maximum(t,1e-300)).min(0));return Lam*f
E
cat > work2/t2.py <<'E'
import sys;sys.path.insert(0,'work2')
from bb import *
rs=0.00049336069996607365
s=np.array([0.2103069925081563974705,0.2225838548977698782689,-0.1959306974777157424652,0.3078334597270426912564,0.1001126707181969206081])
np.set_printoptions(linewidth=160,precision=4)
W=[1e-5,1e-3,3e-3,1e-2,2e-2]
c=s[:,None]*np.ones(len(W));w=np.ones((5,1))*np.array(W);K,N,T=geo0(c,rs)
la,F,g=optla(K,N,T,np.full((3,len(W)),1/3.),20);L=lamslope(c,la,rs);print(L[:,:,0]);L2=cliplam(la,L,w)
tot,ok,sc,F0,g,Hs,Rs,bd,ql,qh,D=second(c,w,la,L2,I(rs),True)
print(tot,ok,F0);
for i in range(len(W)):
    H=Hs[i]/W[i]**2;Rr=Rs[i]/W[i]**2;print(W[i],'eigs',np.linalg.eigvalsh(H),'radsum',Rr.sum(1),'eig+rad',np.linalg.eigvalsh(H+np.diag(Rr.sum(1)))[-1]);print(ql[:,i],qh[:,i])
print(Hs[0]/W[0]**2)
E
python3 -I work2/t2.py

description:
Write the second-order box test and try it at the optimum
````

### TOOL RESULT  2026-12-27T13:10:21

````
Exit code 1
2891 work2/hphi.py
10
[[-0.4816  0.6664  0.7862  0.7771  0.0981]
 [ 1.304  -1.4572 -5.0934 -5.009  -0.9449]
 [-0.8224  0.7909  4.3072  4.232   0.8468]]
Traceback (most recent call last):
  File "/WORK/PC-9010659/work2/t2.py", line 9, in <module>
    tot,ok,sc,F0,g,Hs,Rs,bd,ql,qh,D=second(c,w,la,L2,I(rs),True)
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 55, in second
    qc=qg(Kc,Nc,Tc,laC);Jc=Jq(Kc,Nc,Tc,laC);Jb=Jq(Kb,Nb,Tb,laI)
                           ^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 52, in Jq
    row[ai[e]]=row[ai[e]]+a;row[aj[e]]=row[aj[e]]-b;com=com+d
               ~~~~~~~~~~^~
  File "/WORK/PC-9010659/work2/core.py", line 11, in __add__
    return I(dn(a.l+b.l),up(a.h+b.h))
             ^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/core.py", line 5, in dn
    def dn(x): return np.nextafter(x,-np.inf) if RND else x
                      ^^^^^^^^^^^^^^^^^^^^^^^
TypeError: ufunc 'nextafter' not supported for the input types, and the inputs could not be safely coerced to any supported types according to the casting rule ''safe''
````

### TOOL CALL Bash  2026-12-27T13:10:24

````
command:
sed -i "s/    __slots__=('l','h')/    __slots__=('l','h')\n    __array_ufunc__=None/" work2/core.py; python3 -I work2/t2.py

description:
Fix operator dispatch and rerun the test
````

### TOOL RESULT  2026-12-27T13:10:24

````
[[-0.4816  0.6664  0.7862  0.7771  0.0981]
 [ 1.304  -1.4572 -5.0934 -5.009  -0.9449]
 [-0.8224  0.7909  4.3072  4.232   0.8468]]
[1.0846e-08 1.3965e-02 4.0290e+00        inf        inf] [ True  True  True False False] [1.56e-13 1.56e-13 1.56e-13 1.56e-13 1.56e-13]
1e-05 eigs [-303.7353  -50.4145  -14.3749   -4.3317   -2.3496] radsum [19.8175 24.7879 65.4363 63.143  12.7491] eig+rad 60.309479434586464
[ 0.0059 -0.0135 -0.131   0.0028] [ 0.0059 -0.0135 -0.1309  0.0028]
0.001 eigs [-130.2389  -36.7103  -15.8352   -4.3036    1.4377] radsum [3035.4724 3693.134  9770.4953 9440.4384 1947.1466] eig+rad 9716.643117495818
[ 0.0056 -0.0152 -0.1382  0.0023] [ 0.0061 -0.0119 -0.1237  0.0033]
0.003 eigs [-3.0270e+01 -9.4792e+00 -5.2391e+00  9.0171e+02  9.7174e+03] radsum [101733.3445 111607.0863 295481.8857 286553.8678  61983.1829] eig+rad 301239.83658333693
[ 0.005  -0.0187 -0.1532  0.0011] [ 0.0067 -0.0084 -0.1087  0.0045]
0.01 eigs [-1.2451e+02 -1.0675e+01  2.5213e+01  1.0893e+04  1.1731e+05] radsum [3354614.1748 2827961.9272 9267300.9592 8950186.641  2588212.1367] eig+rad 9323008.324858772
[ 0.0042 -0.0215 -0.1779 -0.0009] [ 0.0075 -0.0055 -0.084   0.0068]
0.02 eigs [-5.2934e+02 -2.2421e+01  1.8895e+04  5.6946e+04  1.0899e+06] radsum [24308114.7431 37178799.5433 48405173.7616 48287453.1141 24156306.9259] eig+rad 48473754.310467765
[ 0.003  -0.0227 -0.193  -0.0012] [ 0.0087 -0.0044 -0.0689  0.0082]
[[ -34.26     31.9104   45.988    38.2641    5.8887]
 [  31.9104  -39.7437  -30.8401  -23.3034   -3.7636]
 [  45.988   -30.8401 -143.6352 -136.3504  -27.1134]
 [  38.2641  -23.3034 -136.3504 -138.3309  -24.5363]
 [   5.8887   -3.7636  -27.1134  -24.5363  -19.2361]]
````

### TOOL CALL Bash  2026-12-27T13:10:38

````
command:
cat >> work2/bb.py <<'E'
def gauge(c,la,Lam,r):
    """add a multiple of la to each slope so that q changes as little as possible (S is homogeneous)"""
    h=1e-6;K,N,T=geo0(c,r);q=Fl0(K,N,T,la)[2];Lam=Lam.copy()
    for k in range(5):
        a=c.copy();a[k]+=h;b=c.copy();b[k]-=h
        d=(Fl0(*geo0(a,r),la+h*Lam[:,k])[2]-Fl0(*geo0(b,r),la-h*Lam[:,k])[2])/(2*h)
        Lam[:,k]-=la*(d/q).mean(0)
    return Lam
E
sed -i 's/L=lamslope(c,la,rs);print(L\[:,:,0\])/L=gauge(c,la,lamslope(c,la,rs),rs);print(L[:,:,0]);import bb;q0=Fl0(K,N,T,la)[2][:,0];print(q0)/' work2/t2.py; python3 -I work2/t2.py

description:
Add a scale gauge for the weights and retest
````

### TOOL RESULT  2026-12-27T13:10:38

````
Exit code 1
[[ 7.0216e-02  1.9897e-02 -1.0799e+00 -1.0211e+00 -2.5547e-01]
 [ 1.0141e+01 -1.1810e+01 -3.4978e+01 -3.3806e+01 -6.6068e+00]
 [-1.8528e-01  4.4419e-02  2.1525e+00  2.1557e+00  4.3859e-01]]
[ 0.0059 -0.0135 -0.131   0.0028]
Traceback (most recent call last):
  File "/WORK/PC-9010659/work2/t2.py", line 9, in <module>
    tot,ok,sc,F0,g,Hs,Rs,bd,ql,qh,D=second(c,w,la,L2,I(rs),True)
                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 109, in second
    bd,D=boxmax(g,gm,H1,F0)
         ^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 145, in boxmax
    v,x=val(D0);b=(v<best);best=np.where(b,v,best);bD[b]=D0[b]
        ^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 142, in val
    pd=np.linalg.eigvalsh(A)[:,0]>1e-9*abs(A).max((1,2))
       ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 1376, in eigvalsh
    w = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 169, in _raise_linalgerror_eigenvalues_nonconvergence
    raise LinAlgError("Eigenvalues did not converge")
numpy.linalg.LinAlgError: Eigenvalues did not converge
````

### TOOL CALL Bash  2026-12-27T13:10:47

````
command:
cat > work2/t3.py <<'E'
import sys;sys.path.insert(0,'work2')
from bb import *
rs=0.00049336069996607365
s=np.array([0.2103069925081563974705,0.2225838548977698782689,-0.1959306974777157424652,0.3078334597270426912564,0.1001126707181969206081])
np.set_printoptions(linewidth=160,precision=4,suppress=True)
c=s[:,None]*np.ones(1);K,N,T=geo0(c,rs);la,F,g=optla(K,N,T,np.full((3,1),1/3.),20);L=lamslope(c,la,rs)
h=1e-6;q=Fl0(K,N,T,la)[2][:,0]
print('K',K[:,0],'N',N[:,0],'T',T[:,0]);print('q',q)
for Lm in (0*L,L):
    J=np.array([(Fl0(*geo0(c+h*np.eye(5)[:,[k]],rs),la+h*Lm[:,k])[2]-Fl0(*geo0(c-h*np.eye(5)[:,[k]],rs),la-h*Lm[:,k])[2])[:,0]/(2*h) for k in range(5)]).T
    print('J/q');print(J/q[:,None]);
E
python3 -I work2/t3.py

description:
Look at relative sensitivities of the cut
````

### TOOL RESULT  2026-12-27T13:10:47

````
K [0.1165 0.0273 0.0528] N [0.6732 0.0938 0.7513] T [0.0017 0.0003 0.0027]
q [ 0.0059 -0.0135 -0.131   0.0028]
J/q
[[  5.2835  -4.2187   0.0148  -0.3564   0.8432]
 [  6.4082 -18.2272 -13.707  -14.3461  -0.3651]
 [  2.8382   2.998    0.7798   0.3147   0.0594]
 [ -0.3332  -0.0773 -13.7815 -14.7298  -2.782 ]]
J/q
[[ -3.8504   8.5583  13.7407  13.2202   2.4317]
 [-20.3775  18.0746  36.5199  35.2423   6.5789]
 [ -0.9664   6.5132  21.9297  21.0918   4.2575]
 [-14.9091  13.8368  63.4308  61.1309  12.4268]]
````

### TOOL CALL Bash  2026-12-27T13:11:41

````
command:
cat >> notes.md <<'E'
# notes (session started 13:05 UTC)
- Plan: route A but with a much stronger box test so the whole cover runs in numpy inside verify.py. Code in work2/.
- Nice coordinates found (14:00): x=K1/N1,t=K2/N2,z=K3/N3 (arrow slopes), a=cot(angle e,U), c=cot(angle e,W), P=cos(azimuth between).
  xh=x/(1+x), zh=z/(1+z). bx=(1+xh a^2)/(1+a^2), by=(1-xh)a/(1+a^2), cx=-(1+zh c^2)/(1+c^2), cy=(1-zh)cP/(1+c^2), cz=(1-zh)c sqrt(1-P^2)/(1+c^2)
  P=[t(1+a^2xh^2)(1+c^2)+(1+xh a^2)(1+zh c^2)]/((1-xh)(1-zh)ac) <1. L^2=1+(a^2+c^2+2acP)/(1-P^2). tau1=L/sqrt(1+a^2), tau3=L/sqrt(1+c^2), tau2=L|BxC|/|B|
  q=(mu1 x, mu2 t-mu1, -mu2-mu3, mu3 z)-r(sum mu tau). Stiff: x,t,z. Soft: a,c.
E
cat > work2/samp.py <<'E'
import sys;sys.path.insert(0,'work2')
from bb import *
rs=0.00049336069996607365
s=np.array([0.2103069925081563974705,0.2225838548977698782689,-0.1959306974777157424652,0.3078334597270426912564,0.1001126707181969206081])
np.set_printoptions(linewidth=170,precision=4,suppress=True)
def new(c):
    bx,by,cx,cy,cz=c;K,N,T=geo0(c,rs);ro=np.hypot(cy,cz);return np.stack([K[0]/N[0],K[1]/N[1],K[2]/N[2],(1-bx)/by,(1+cx)/ro,cy/ro])
rng=np.random.default_rng(1);n=4000
def feas(c,fr):
    good=(c[1]>0)&(c[4]>0)&(c[4]<.5);cc=np.where(good,c,s[:,None]);K,N,T=geo0(cc,rs*fr);la,F,g=optla(K,N,T,np.full((3,c.shape[1]),1/3.),12);return good&(F>0)
for fr in (0.0,0.5,0.9):
    c=s[:,None]*np.ones(n)
    for it in range(150):
        d=rng.normal(size=(5,n))*np.where(rng.random(n)<.5,.02,.1)*(.1 if fr>.8 else 1)
        i,j=rng.integers(n,size=(2,n));d=np.where(rng.random(n)<.6,(c[:,i]-c[:,j])*rng.normal(size=n)*.7+d*.02,d)
        ok=feas(c+d,fr);c=np.where(ok,c+d,c)
    y=new(c);print('fr',fr);print(' s lo',c.min(1),'hi',c.max(1),'\n svals',np.sqrt(np.linalg.eigvalsh(np.cov(c))));print(' new lo',y.min(1),'hi',y.max(1),'\n svals',np.sqrt(np.linalg.eigvalsh(np.cov(y))),'\n std',y.std(1))
print(new(s[:,None]))
E
python3 -I work2/samp.py

description:
Sample the feasible shape region in old and new coordinates
````

### TOOL RESULT  2026-12-27T13:12:03

````
fr 0.0
 s lo [-0.0113  0.0072 -0.4125  0.1027  0.    ] hi [ 0.4255  0.3412 -0.0849  0.4469  0.1788] 
 svals [0.012  0.0212 0.0385 0.0676 0.0942]
 new lo [-0.0112  0.0884  0.0386  1.7666  1.3338  0.7583] hi [  0.4044  23.7714   0.4371 141.1908   7.7045   1.    ] 
 svals [0.0139 0.025  0.0498 0.1793 0.6165 3.1525] 
 std [0.0592 0.5844 0.0209 3.1027 0.6152 0.0249]
fr 0.5
 s lo [-0.0103  0.008  -0.3305  0.154   0.0361] hi [ 0.3297  0.301  -0.1181  0.3941  0.1589] 
 svals [0.0069 0.0129 0.0234 0.0427 0.058 ]
 new lo [-0.0103  0.1444  0.0483  2.2945  1.6923  0.8942] hi [  0.2864  28.6533   0.4047 126.8552   3.9711   0.9934] 
 svals [0.008  0.0199 0.0303 0.1143 0.3741 2.3487] 
 std [0.0364 0.5259 0.0132 2.2916 0.3735 0.02  ]
fr 0.9
 s lo [ 0.1673  0.1899 -0.2412  0.275   0.0728] hi [ 0.2583  0.2575 -0.1595  0.3437  0.1254] 
 svals [0.0022 0.0054 0.0101 0.018  0.0249]
 new lo [0.1378 0.2143 0.0598 2.9067 2.1083 0.9246] hi [0.2168 0.3985 0.0835 4.3777 2.9022 0.9735] 
 svals [0.0012 0.0048 0.0096 0.023  0.1558 0.2899] 
 std [0.0152 0.0355 0.0048 0.2864 0.1591 0.0095]
[[0.1731]
 [0.2913]
 [0.0702]
 [3.5478]
 [2.484 ]
 [0.951 ]]
````

### TOOL CALL Bash  2026-12-27T13:12:43

````
command:
cat > work2/patch.py <<'E'
s=open('work2/bb.py').read()
# second(): boxes in u coordinates, s = S0 + A u
s=s.replace('''def second(c,w,la,Lam,r,info=False):''','''def tos(uc,uw):
    """interval centre and hull of the parallelepiped S0+A(uc+-uw)"""
    vc=[];vb=[]
    for k in range(5):
        x=I(np.full(uc.shape[1],S0[k]))
        for j in range(5): x=x+I(uc[j])*A[k,j]
        d=up(sum(abs(A[k,j])*uw[j] for j in range(5))*(1+1e-14));vc.append(x);vb.append(I(dn(x.l-d),up(x.h+d)))
    return vc,vb
def second(c,w,la,Lam,r,info=False):''')
s=s.replace('''    lo=dn(c-w);hi=up(c+w);vb=[I(lo[k],hi[k]) for k in range(5)];vc=[I(c[k]) for k in range(5)]
''','''    vc,vb=tos(c,w)
''')
# transform geometry derivative to u
s=s.replace('''    Kc,Nc,Tc=geoJ(vc,r,1);Kb,Nb,Tb=geoJ(vb,r,2)
''','''    Kc,Nc,Tc=[[linu(x) for x in y] for y in geoJ(vc,r,1)];Kb,Nb,Tb=[[linu(x) for x in y] for y in geoJ(vb,r,2)]
''')
s=s.replace('''def K_(K,e)''','''def linu(x):
    """chain rule for s=S0+A u: gradients and Hessians as intervals in u"""
    z=I(np.zeros_like(x.v.l));g={}
    for j in range(5):
        t=z
        for k,y in x.g.items(): t=t+y*A[k,j]
        g[j]=t
    h={}
    if x.h:
        n=len(x.v.l);Hm=np.zeros((n,5,5));Hr=np.zeros((n,5,5))
        for (k,l),y in x.h.items():
            a,b=mr(y);Hm[:,k,l]=Hm[:,l,k]=a;Hr[:,k,l]=Hr[:,l,k]=b
        aA=abs(A);Um=A.T@Hm@A;Ur=aA.T@Hr@aA*(1+1e-14)+1e-14*(aA.T@abs(Hm)@aA)
        for i in range(5):
            for j in range(i,5): h[(i,j)]=I(dn(Um[:,i,j]-Ur[:,i,j]),up(Um[:,i,j]+Ur[:,i,j]))
    return J(x.v,g,h)
def K_(K,e)''')
# gauge removal in J
s=s.replace('''      Jm=np.zeros((n,4,5));Jr=np.zeros((n,4,5))
''','''      Jm=np.zeros((n,4,5));Jr=np.zeros((n,4,5));qI=[I(ql[i],qh[i]) for i in range(4)]
      for k in range(5):
        be=-sum((Jc[i][k].l/qc[i].l) for i in range(4))/4;be=np.where(np.isfinite(be),be,0.)
        for i in range(4): Jb[i][k]=Jb[i][k]+qI[i]*be
''')
s=s.replace("NIT=8\n","NIT=8\nS0=np.array([0.2103069925081563974705,0.2225838548977698782689,-0.1959306974777157424652,0.3078334597270426912564,0.1001126707181969206081])\nA=np.eye(5)\ndef cs(u): return S0[:,None]+A@u\n")
s=s.replace("c1=c.copy();c1[k]+=h;c2=c.copy();c2[k]-=h","c1=c+h*A[:,[k]];c2=c-h*A[:,[k]]")
s=s.replace("a=c.copy();a[k]+=h;b=c.copy();b[k]-=h","a=c+h*A[:,[k]];b=c-h*A[:,[k]]")
open('work2/bb.py','w').write(s)
E
cp work2/bb.py work2/bb_v1.py; python3 -I work2/patch.py
cat > work2/t2.py <<'E'
import sys;sys.path.insert(0,'work2')
import bb;from bb import *
rs=0.00049336069996607365;s=S0
np.set_printoptions(linewidth=160,precision=4,suppress=False)
W=[1e-5,1e-3,3e-3,1e-2,2e-2]
def run(W,th,gf,tag):
    u=np.zeros((5,len(W)));w=np.ones((5,1))*np.array(W);c=cs(u);K,N,T=geo0(c,rs)
    la,F,g=optla(K,N,T,np.full((3,len(W)),1/3.),20);L=lamslope(c,la,rs)*th
    if gf: L=gauge(c,la,L,rs)
    L2=cliplam(la,L,w);tot,ok,sc,F0,g,Hs,Rs,bd,ql,qh,D=second(u,w,la,L2,I(rs),True)
    print(tag,'tot',tot,'ok',ok)
    for i in range(len(W)):
        H=Hs[i]/W[i]**2;Rr=Rs[i]/W[i]**2;print('  ',W[i],'eigs',np.linalg.eigvalsh(H),'radsum',Rr.sum(1),'q lo/hi',ql[:,i]/qh[:,i])
    return Hs[0]/W[0]**2
H=run([1e-5,1e-3],1,1,'s-coords');e,V=np.linalg.eigh(H);bb.A=V/np.sqrt(-e/2.);np.save('work2/A.npy',bb.A);print(bb.A)
for th in (0,.5,1):
    for gf in (0,1): run([1e-4,.01,.03,.1,.2],th,gf,'u-coords th %g gauge %d'%(th,gf))
E
timeout 60 python3 -I work2/t2.py

description:
Rotate the boxes to principal axes and compare weight choices
````

### TOOL RESULT  2026-12-27T13:12:43

````
Exit code 1
s-coords tot [1.6876e-09 2.6915e-03] ok [ True  True]
   1e-05 eigs [-303.7467  -50.4155  -14.3748   -4.3317   -2.3498] radsum [ 6.2831  4.3835 12.1508 11.8158  2.4847] q lo/hi [0.9989 1.0004 1.0008 0.9986]
   0.001 eigs [-273.052   -48.4119  -15.1531   -4.3475   -1.8682] radsum [ 899.8946  648.1677 1730.6817 1685.5607  354.3399] q lo/hi [0.8969 1.0762 1.0867 0.8566]
[[-0.0189  0.1115  0.0125 -0.3376  0.572 ]
 [ 0.0136 -0.1529  0.0278 -0.3452  0.3183]
 [ 0.0554  0.0176  0.0068  0.3193  0.5095]
 [ 0.0535  0.0562 -0.0806 -0.3528 -0.3796]
 [ 0.0105  0.02    0.3628 -0.0463 -0.138 ]]
Traceback (most recent call last):
  File "/WORK/PC-9010659/work2/t2.py", line 17, in <module>
    for gf in (0,1): run([1e-4,.01,.03,.1,.2],th,gf,'u-coords th %g gauge %d'%(th,gf))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/t2.py", line 10, in run
    L2=cliplam(la,L,w);tot,ok,sc,F0,g,Hs,Rs,bd,ql,qh,D=second(u,w,la,L2,I(rs),True)
                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 120, in second
    bd,D=boxmax(g,gm,H1,F0)
         ^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 172, in boxmax
    v,x=val(D0);b=(v<best);best=np.where(b,v,best);bD[b]=D0[b]
        ^^^^^^^
  File "/WORK/PC-9010659/work2/bb.py", line 169, in val
    pd=np.linalg.eigvalsh(A)[:,0]>1e-9*abs(A).max((1,2))
       ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 1376, in eigvalsh
    w = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 169, in _raise_linalgerror_eigenvalues_nonconvergence
    raise LinAlgError("Eigenvalues did not converge")
numpy.linalg.LinAlgError: Eigenvalues did not converge
````

### TOOL CALL Bash  2026-12-27T13:12:51

````
command:
python3 -I - <<'E'
s=open('work2/bb.py').read()
s=s.replace('''    vc,vb=tos(c,w)
''','''    vc,vb=tos(c,w);dom=(vb[1].l>1e-9)&(vb[4].l>1e-9)&(vb[0].h<1.5)&(vb[2].h>-1.5)
    if not dom.all():
        c=np.where(dom,c,0.);w=np.where(dom,w,1e-9);vc,vb=tos(c,w)
''')
s=s.replace('''(laI[2].l>=0)
''','''(laI[2].l>=0)&dom
''')
s=s.replace('''      bd,D=boxmax(''','''      fin=np.isfinite(H1).all((1,2))&np.isfinite(g).all(1)&ok;H1[~fin]=-np.eye(5);g[~fin]=0;gm[~fin]=0;ok=fin
      bd,D=boxmax(''')
open('work2/bb.py','w').write(s)
E
timeout 60 python3 -I work2/t2.py 2>&1 | tail -40

description:
Mask unusable boxes and rerun the comparison
````

### TOOL RESULT  2026-12-27T13:12:51

````
s-coords tot [1.6876e-09 2.6915e-03] ok [ True  True]
   1e-05 eigs [-303.7467  -50.4155  -14.3748   -4.3317   -2.3498] radsum [ 6.2831  4.3835 12.1508 11.8158  2.4847] q lo/hi [0.9989 1.0004 1.0008 0.9986]
   0.001 eigs [-273.052   -48.4119  -15.1531   -4.3475   -1.8682] radsum [ 899.8946  648.1677 1730.6817 1685.5607  354.3399] q lo/hi [0.8969 1.0762 1.0867 0.8566]
[[-0.0189  0.1115  0.0125 -0.3376  0.572 ]
 [ 0.0136 -0.1529  0.0278 -0.3452  0.3183]
 [ 0.0554  0.0176  0.0068  0.3193  0.5095]
 [ 0.0535  0.0562 -0.0806 -0.3528 -0.3796]
 [ 0.0105  0.02    0.3628 -0.0463 -0.138 ]]
u-coords th 0 gauge 0 tot [2.9825e-08 2.1016e-02 1.3121e+02        inf        inf] ok [ True  True  True False False]
   0.0001 eigs [-2.     -2.     -1.9999  0.3854  1.3941] radsum [0.1755 0.2394 0.1112 0.5003 0.6022] q lo/hi [0.9993 1.0027 1.001  0.999 ]
   0.01 eigs [-2.4505 -2.0276 -0.9241  0.8781  7.4513] radsum [ 41.0951  57.1888  27.1761 123.5105 145.7614] q lo/hi [0.9096 1.3819 1.1115 0.8575]
   0.03 eigs [-2.1568e+00 -5.4237e-01  2.0515e+01  1.3293e+02  5.7938e+03] radsum [25604.7554 37777.5277 23012.6564 88016.8138 96858.6119] q lo/hi [0.6184 4.6948 1.4293 0.3869]
Traceback (most recent call last):
  File "/WORK/PC-9010659/work2/t2.py", line 17, in <module>
    for gf in (0,1): run([1e-4,.01,.03,.1,.2],th,gf,'u-coords th %g gauge %d'%(th,gf))
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010659/work2/t2.py", line 13, in run
    H=Hs[i]/W[i]**2;Rr=Rs[i]/W[i]**2;print('  ',W[i],'eigs',np.linalg.eigvalsh(H),'radsum',Rr.sum(1),'q lo/hi',ql[:,i]/qh[:,i])
                                                            ^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 1376, in eigvalsh
    w = gufunc(a, signature=signature)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/linalg/_linalg.py", line 169, in _raise_linalgerror_eigenvalues_nonconvergence
    raise LinAlgError("Eigenvalues did not converge")
numpy.linalg.LinAlgError: Eigenvalues did not converge
````

### TOOL CALL Bash  2026-12-27T13:12:59

````
command:
sed -i "s/    for i in range(len(W)):/    for i in range(len(W)):\n        if not ok[i]: continue/" work2/t2.py; timeout 60 python3 -I work2/t2.py 2>&1 | tail -n +9 | cut -c1-230

description:
Compare weight slopes in rotated coordinates
````

### TOOL RESULT  2026-12-27T13:12:59

````
u-coords th 0 gauge 0 tot [2.9825e-08 2.1016e-02 1.3121e+02        inf        inf] ok [ True  True  True False False]
   0.0001 eigs [-2.     -2.     -1.9999  0.3854  1.3941] radsum [0.1755 0.2394 0.1112 0.5003 0.6022] q lo/hi [0.9993 1.0027 1.001  0.999 ]
   0.01 eigs [-2.4505 -2.0276 -0.9241  0.8781  7.4513] radsum [ 41.0951  57.1888  27.1761 123.5105 145.7614] q lo/hi [0.9096 1.3819 1.1115 0.8575]
   0.03 eigs [-2.1568e+00 -5.4237e-01  2.0515e+01  1.3293e+02  5.7938e+03] radsum [25604.7554 37777.5277 23012.6564 88016.8138 96858.6119] q lo/hi [0.6184 4.6948 1.4293 0.3869]
u-coords th 0 gauge 1 tot [3.1017e-08 3.1122e-02 2.6960e+03        inf        inf] ok [ True  True  True False False]
   0.0001 eigs [-2.0001 -2.     -1.9999  0.3854  1.394 ] radsum [0.223  0.2849 0.1317 0.5902 0.6702] q lo/hi [0.9991 1.0021 1.0015 0.9992]
   0.01 eigs [-2.5961 -2.0696 -0.9028  1.054   8.614 ] radsum [ 72.0954  90.6934  40.3947 187.0317 202.9795] q lo/hi [0.8881 1.3692 1.1781 0.8623]
   0.03 eigs [-3.0308e+00  1.1967e+00  2.1586e+02  1.4989e+03  9.3192e+04] radsum [ 692077.0684  877535.8808  452717.4436 1860727.2936 1785383.757 ] q lo/hi [0.532  8.4089 1.7292 0.3179]
u-coords th 0.5 gauge 0 tot [1.5869e-13 1.3985e-02 1.3148e+02        inf        inf] ok [ True  True  True False False]
   0.0001 eigs [-2.0001 -2.     -1.9999 -1.4037 -1.1515] radsum [0.1274 0.0684 0.091  0.2862 0.3944] q lo/hi [0.9991 1.0013 1.0015 0.9991]
   0.01 eigs [-2.5596 -2.1301 -1.4795 -1.3379  0.7513] radsum [ 43.8255  21.1384  21.8375  82.0843 112.6146] q lo/hi [0.8888 1.2259 1.1695 0.8231]
   0.03 eigs [-4.1224e+00 -9.8419e-01  2.6935e+01  5.9546e+01  2.2349e+03] radsum [ 48881.4836  22996.9653  26730.354   78704.4833 109395.1732] q lo/hi [0.5309 3.2671 1.7219 0.1998]
u-coords th 0.5 gauge 1 tot [1.5869e-13 1.4062e-02 1.0795e+03        inf        inf] ok [ True  True  True False False]
   0.0001 eigs [-2.     -2.     -2.     -1.4037 -1.1515] radsum [0.1258 0.0699 0.0945 0.2686 0.3751] q lo/hi [0.9995 1.0013 1.001  0.9997]
   0.01 eigs [-2.4987 -2.0695 -1.4644 -1.3059  0.6746] radsum [ 44.0875  22.1707  22.9487  81.0034 113.0471] q lo/hi [0.9164 1.2807 1.1188 0.8849]
   0.03 eigs [-4.9132e+00  2.5291e+00  8.4233e+01  2.6941e+02  2.4969e+04] radsum [407008.1566 191318.0729 194343.6258 640024.2636 904073.6701] q lo/hi [0.578  6.9968 1.5608 0.2974]
u-coords th 1 gauge 0 tot [1.5869e-13 4.9608e-02        inf        inf        inf] ok [ True  True False False False]
   0.0001 eigs [-2.0001 -2.     -2.     -1.9999 -1.9998] radsum [0.5561 0.3126 0.1204 0.356  0.6322] q lo/hi [0.9987 1.0018 1.002  0.9973]
   0.01 eigs [-3.0498 -2.3778 -2.1081  0.2787  3.3945] radsum [294.2255 142.6911  49.7703 189.1891 306.9775] q lo/hi [0.8386 1.3114 1.2363 0.6455]
u-coords th 1 gauge 1 tot [1.5869e-13 4.4395e-02        inf        inf        inf] ok [ True  True False False False]
   0.0001 eigs [-2.0001 -2.     -2.     -2.     -1.9999] radsum [0.4709 0.2598 0.1168 0.326  0.5613] q lo/hi [0.9993 1.0015 1.0011 0.9988]
   0.01 eigs [-2.8285 -2.4523 -2.1581 -0.1954  3.1602] radsum [253.0021 129.7025  46.4927 168.7181 281.9165] q lo/hi [0.8992 1.4225 1.149  0.7848]
````

### TOOL CALL Bash  2026-12-27T13:13:29

````
command:
cat > work2/drive.py <<'E'
import sys;sys.path.insert(0,'work2')
import bb;from bb import *
bb.A=np.load('work2/A.npy')
def crude(vb,la,r):
    """value-only interval data on the hull; also valid when by or cz reach 0 (then L>=1/cz)"""
    one=1.0;bx,by,cx,cy,cz=vb
    by=I(np.maximum(by.l,0.),by.h);cz=I(np.maximum(cz.l,0.),cz.h)
    u=(-bx)+1.0;wx=cx+1.0;by2,cy2,cz2=by.sq(),cy.sq(),cz.sq()
    N=[u.sq()+by2,bx.sq()+by2,wx.sq()+cy2+cz2];K=[(-((bx-0.5).sq()))+0.25-by2,bx*cx+by*cy,(-((cx+0.5).sq()))+0.25-cy2-cz2]
    X=[by2,(bx*cy-by*cx).sq()+cz2*N[1],cy2+cz2]
    # |v1-v2|^2 = 1+uy^2+((1+cx+uy cy)/cz)^2 lower bound, and 1/cz^2
    ul=np.maximum(dn(np.maximum(u.l,0.)/by.h),0.);cyl=np.maximum(cy.l,0.);t=np.maximum(dn((np.maximum(wx.l,0.)+dn(ul*cyl))/cz.h),0.)
    L=np.maximum(np.sqrt(1+ul*ul+t*t),1/cz.h)*(1-1e-15)
    T=[I(np.maximum(r*L*np.sqrt(np.maximum(X[e].l*N[e].l,0.))*(1-1e-14),0.)) for e in range(3)]
    return K,N,T
def tests1(K,N,T,la):
    n=la.shape[1];p=np.zeros(n,bool)
    for e in range(3):
        l=np.zeros((3,n));l[e]=1;p|=qhi_test(K,N,T,l)<0
    return p|(qhi_test(K,N,T,la)<0)
def outside(vb): return (vb[0].h<=0)|(vb[0].l>=1)|(vb[1].h<=0)|(vb[1].l>=.5)|(vb[2].h<=-1)|(vb[2].l>=0)|(vb[3].h<=0)|(vb[3].l>=.5)|(vb[4].h<=0)|(vb[4].l>=.5)
def step(u,w,la,r,th,st):
    """returns pruned mask, new la, split dim"""
    n=u.shape[1];vc,vb=tos(u,w);pr=outside(vb);st['out']+=pr.sum()
    K,N,T=crude(vb,la,r);t=tests1(K,N,T,la);st['crude']+=(t&~pr).sum();pr|=t
    sd=np.argmax(w*WT[:,None],0);k=np.nonzero(~pr)[0]
    if len(k)==0: return pr,la,sd
    c=cs(u[:,k]);c[1]=np.maximum(c[1],1e-3);c[4]=np.maximum(c[4],1e-3)
    K0,N0,T0=geo0(c,r);l,F,_=optla(K0,N0,T0,la[:,k],6);la=la.copy();la[:,k]=l
    t=qhi_test(K[:] and [I(x.l[k],x.h[k]) for x in K],[I(x.l[k],x.h[k]) for x in N],[I(x.l[k],x.h[k]) for x in T],l)<0
    st['q']+=t.sum();pr[k[t]]=True
    k2=~t&(vb[1].l[k]>1e-3)&(vb[4].l[k]>1e-3);kk=k[k2]
    if len(kk)==0: return pr,la,sd
    Lam=cliplam(l[:,k2],lamslope(c[:,k2],l[:,k2],r)*th,w[:,kk])
    tot,ok,score=second(u[:,kk],w[:,kk],l[:,k2],Lam,I(np.float64(r)))
    st['try2']+=len(kk);st['ok2']+=ok.sum();g=tot<0;st['two']+=g.sum();pr[kk[g]]=True
    q=ok&~g;sd[kk[q]]=np.argmax(np.where(np.isfinite(score[q]),score[q],0),1)
    return pr,la,sd
WT=np.ones(5)
def run(us,ws,r,th=.5,W0=0.,batch=8192,tmax=50,verbose=True):
    from collections import Counter
    st=Counter();t0=time.time();stack=[(us,ws,np.full((3,us.shape[1]),1/3.))];n=0;hist=Counter()
    while stack:
        if time.time()-t0>tmax: break
        u,w,la=stack.pop()
        while u.shape[1]<batch and stack:
            a,b,c=stack.pop();u=np.concatenate([u,a],1);w=np.concatenate([w,b],1);la=np.concatenate([la,c],1)
        if u.shape[1]>batch: stack.append((u[:,batch:],w[:,batch:],la[:,batch:]));u,w,la=u[:,:batch],w[:,:batch],la[:,:batch]
        n+=u.shape[1]
        if W0>0:
            k=~((abs(u)+w<=W0).all(0));u,w,la=u[:,k],w[:,k],la[:,k]
            if u.shape[1]==0: continue
        pr,la,sd=step(u,w,la,r,th,st);k=~pr
        for x,y in zip(*np.unique(np.round(np.log2(w.max(0))),return_counts=True)): hist[int(x)]+=int(y)
        u,w,la,sd=u[:,k],w[:,k],la[:,k],sd[k]
        if u.shape[1]==0: continue
        z=np.arange(len(sd));w=w.copy();w[sd,z]/=2;a=u.copy();b=u.copy();a[sd,z]-=w[sd,z];b[sd,z]+=w[sd,z]
        stack.append((np.concatenate([a,b],1),np.concatenate([w,w],1),np.concatenate([la,la],1)))
    left=sum(x[0].shape[1] for x in stack)
    if verbose: print('boxes',n,'left',left,'time %.1f'%(time.time()-t0),dict(st),'hist(max w)',sorted(hist.items()),flush=True)
    return n,left
if __name__=='__main__':
    rs=0.00049336069996607365;mode=sys.argv[1];th=float(sys.argv[2]);eps=float(sys.argv[3])
    if mode=='shell':
        z=float(sys.argv[4]);run(np.zeros((5,1)),np.full((5,1),z),rs*(1+eps),th,W0=z/2)
    else:
        Ai=np.linalg.inv(bb.A);cor=np.array([[(0,1),(0,.5),(-1,0),(0,.5),(0,.5)][k][(m>>k)&1] for m in range(32) for k in range(5)]).reshape(32,5).T
        uu=Ai@(cor-S0[:,None]);W=float(sys.argv[4]) if len(sys.argv)>4 else 0
        lo,hi=uu.min(1),uu.max(1);print('root',lo,hi);run(((lo+hi)/2)[:,None],((hi-lo)/2)[:,None]*1.001,rs*(1+eps),th,W0=W)
E
(for a in "shell 0.5 0 0.01" "shell 0.5 0 0.05" "shell 0.5 0 0.2" "shell 0 0 0.05" "shell 0.7 0 0.05" "all 0.5 1 0" "all 0.5 0.2 0" "all 0 0.2 0"; do (timeout 100 python3 -I work2/drive.py $a > work2/o_"${a// /_}".txt 2>&1) & done; wait); for f in work2/o_*; do echo "$f: $(tail -2 $f)"; done

description:
Run the rotated branch and bound on shells and the whole domain in parallel
````

### TOOL RESULT  2026-12-27T13:14:19

````
work2/o_all_0.5_0.2_0.txt: root [-12.15253773  -2.50332904  -0.47504443  -1.52781662  -0.85639783] [5.02341733 3.63822928 1.35738981 0.70094894 0.90519958]
boxes 1280157 left 96624 time 50.3 {'out': np.int64(10048), 'crude': np.int64(498365), 'q': np.int64(49837), 'try2': 673999, 'ok2': np.int64(152499), 'two': np.int64(33517)} hist(max w) [(-10, 220717), (-9, 447381), (-8, 129729), (-7, 143507), (-6, 137987), (-5, 56868), (-4, 43301), (-3, 40766), (-2, 41236), (-1, 17642), (0, 992), (1, 24), (2, 6), (3, 1)]
work2/o_all_0.5_1_0.txt: root [-12.15253773  -2.50332904  -0.47504443  -1.52781662  -0.85639783] [5.02341733 3.63822928 1.35738981 0.70094894 0.90519958]
boxes 1321087 left 103912 time 50.3 {'out': np.int64(9712), 'crude': np.int64(543135), 'q': np.int64(45056), 'try2': 677003, 'ok2': np.int64(48623), 'two': np.int64(10685)} hist(max w) [(-10, 236883), (-9, 589227), (-8, 165767), (-7, 73168), (-6, 60760), (-5, 51306), (-4, 43313), (-3, 40732), (-2, 41284), (-1, 17624), (0, 992), (1, 24), (2, 6), (3, 1)]
work2/o_all_0_0.2_0.txt: root [-12.15253773  -2.50332904  -0.47504443  -1.52781662  -0.85639783] [5.02341733 3.63822928 1.35738981 0.70094894 0.90519958]
boxes 1329309 left 88450 time 50.0 {'out': np.int64(10081), 'crude': np.int64(550320), 'q': np.int64(41972), 'try2': 678607, 'ok2': np.int64(42347), 'two': np.int64(18057)} hist(max w) [(-10, 313869), (-9, 545108), (-8, 157665), (-7, 56442), (-6, 55614), (-5, 55163), (-4, 44655), (-3, 40892), (-2, 41236), (-1, 17642), (0, 992), (1, 24), (2, 6), (3, 1)]
work2/o_shell_0.5_0_0.01.txt:   f2=N/((A+B)*(A+c)*(E+B)*(E+c))
boxes 3127 left 0 time 0.5 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'try2': 2999, 'ok2': np.int64(2999), 'two': np.int64(1436)} hist(max w) [(-9, 784), (-8, 368), (-7, 1847)]
work2/o_shell_0.5_0_0.05.txt:   f2=N/((A+B)*(A+c)*(E+B)*(E+c))
boxes 53773 left 0 time 4.5 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'try2': 53586, 'ok2': np.int64(53570), 'two': np.int64(26700)} hist(max w) [(-7, 2624), (-6, 42129), (-5, 8802), (-4, 31)]
work2/o_shell_0.5_0_0.2.txt:   off=abs(Hs).sum(2)-abs(Hs[:,ix,ix])
boxes 867903 left 78386 time 50.4 {'out': np.int64(0), 'crude': np.int64(208227), 'q': np.int64(29820), 'try2': 628531, 'ok2': np.int64(592597), 'two': np.int64(156680)} hist(max w) [(-9, 36444), (-8, 280191), (-7, 329589), (-6, 136966), (-5, 58475), (-4, 25183), (-3, 992), (-2, 31)]
work2/o_shell_0.7_0_0.05.txt:   f2=N/((A+B)*(A+c)*(E+B)*(E+c))
boxes 98357 left 0 time 7.8 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'try2': 98162, 'ok2': np.int64(98133), 'two': np.int64(48984)} hist(max w) [(-7, 16204), (-6, 75077), (-5, 6850), (-4, 31)]
work2/o_shell_0_0_0.05.txt:   f2=N/((A+B)*(A+c)*(E+B)*(E+c))
boxes 88001 left 0 time 7.0 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'try2': 87873, 'ok2': np.int64(87860), 'two': np.int64(43873)} hist(max w) [(-7, 15382), (-6, 67928), (-5, 4532), (-4, 31)]
````

### TOOL CALL Bash  2026-12-27T13:14:30

````
command:
cat > work2/stuck.py <<'E'
import sys;sys.path.insert(0,'work2')
import drive;from drive import *
np.set_printoptions(linewidth=170,precision=4,suppress=True)
rs=0.00049336069996607365*1.2
Ai=np.linalg.inv(bb.A);cor=np.array([[(0,1),(0,.5),(-1,0),(0,.5),(0,.5)][k][(m>>k)&1] for m in range(32) for k in range(5)]).reshape(32,5).T
uu=Ai@(cor-S0[:,None]);lo,hi=uu.min(1),uu.max(1)
# breadth first to a level
u=((lo+hi)/2)[:,None];w=((hi-lo)/2)[:,None]*1.001;la=np.full((3,1),1/3.);from collections import Counter
t0=time.time();rng=np.random.default_rng(0)
for lev in range(60):
    st=Counter();U=[]
    if u.shape[1]>6000: p=rng.choice(u.shape[1],6000,replace=False);f=u.shape[1]/6000;u,w,la=u[:,p],w[:,p],la[:,p]
    else: f=1
    pr,la,sd=step(u,w,la,rs,.5,st);k=~pr;n0=len(pr);u,w,la,sd=u[:,k],w[:,k],la[:,k],sd[k]
    if lev%4==3: print(lev,n0,'f %.2f'%f,'surv %.3f'%k.mean(),{a:int(b) for a,b in st.items()},'medw',np.median(w,1))
    if u.shape[1]==0 or time.time()-t0>40: break
    z=np.arange(len(sd));last=(u,w,la);w=w.copy();w[sd,z]/=2;a=u.copy();b=u.copy();a[sd,z]-=w[sd,z];b[sd,z]+=w[sd,z]
    u=np.concatenate([a,b],1);w=np.concatenate([w,w],1);la=np.concatenate([la,la],1)
u,w,la=last;c=cs(u);K,N,T=geo0(c,rs);F,g,q,m=Fl0(K,N,T,la)
for i in range(0,min(u.shape[1],15)): print('s',c[:,i],'hull',(abs(bb.A)@w[:,i]),'la',la[:,i],'F',F[i],'q/|q|',q[:,i]/abs(q[:,i]).max())
E
timeout 60 python3 -I work2/stuck.py 2>/dev/null

description:
Inspect which boxes stay open
````

### TOOL RESULT  2026-12-27T13:14:43

````
3 8 f 1.00 surv 1.000 {'out': 0, 'crude': 0, 'q': 0} medw [2.1491 1.5369 0.9171 1.1155 0.8817]
7 128 f 1.00 surv 1.000 {'out': 0, 'crude': 0, 'q': 0} medw [0.5373 0.7685 0.9171 0.5577 0.8817]
11 1654 f 1.00 surv 0.710 {'out': 309, 'crude': 171, 'q': 0, 'try2': 256, 'ok2': 0, 'two': 0} medw [0.5373 0.3842 0.4586 0.2789 0.4408]
15 5872 f 1.00 surv 0.868 {'out': 296, 'crude': 477, 'q': 0, 'try2': 1819, 'ok2': 0, 'two': 0} medw [0.2686 0.1921 0.2293 0.2789 0.2204]
19 6000 f 1.68 surv 0.476 {'out': 1213, 'crude': 1932, 'q': 0, 'try2': 1477, 'ok2': 0, 'two': 0} medw [0.1343 0.1921 0.1146 0.1394 0.1102]
23 6000 f 1.89 surv 0.866 {'out': 275, 'crude': 529, 'q': 0, 'try2': 3457, 'ok2': 0, 'two': 0} medw [0.0672 0.0961 0.0573 0.0697 0.1102]
27 6000 f 1.36 surv 0.958 {'out': 10, 'crude': 243, 'q': 0, 'try2': 4585, 'ok2': 41, 'two': 0} medw [0.0336 0.048  0.0573 0.0349 0.0551]
31 6000 f 1.77 surv 0.674 {'out': 25, 'crude': 1814, 'q': 53, 'try2': 3797, 'ok2': 812, 'two': 66} medw [0.0336 0.024  0.0287 0.0174 0.0276]
35 5512 f 1.00 surv 0.747 {'out': 0, 'crude': 847, 'q': 137, 'try2': 4370, 'ok2': 2125, 'two': 412} medw [0.0168 0.012  0.0143 0.0174 0.0138]
39 6000 f 1.43 surv 0.458 {'out': 0, 'crude': 2491, 'q': 293, 'try2': 3097, 'ok2': 1646, 'two': 470} medw [0.0084 0.012  0.0072 0.0087 0.0069]
43 6000 f 1.38 surv 0.598 {'out': 0, 'crude': 1568, 'q': 587, 'try2': 3719, 'ok2': 984, 'two': 257} medw [0.0042 0.006  0.0036 0.0044 0.0069]
47 6000 f 1.02 surv 0.843 {'out': 0, 'crude': 652, 'q': 185, 'try2': 5127, 'ok2': 358, 'two': 106} medw [0.0021 0.003  0.0036 0.0022 0.0034]
51 6000 f 1.30 surv 0.558 {'out': 0, 'crude': 2610, 'q': 37, 'try2': 3353, 'ok2': 30, 'two': 4} medw [0.0021 0.0015 0.0018 0.0011 0.0017]
55 4714 f 1.00 surv 0.733 {'out': 0, 'crude': 1088, 'q': 166, 'try2': 3460, 'ok2': 8, 'two': 3} medw [0.001  0.0008 0.0009 0.0011 0.0009]
59 6000 f 1.88 surv 0.251 {'out': 0, 'crude': 4231, 'q': 260, 'try2': 1509, 'ok2': 4, 'two': 1} medw [0.0005 0.0008 0.0004 0.0005 0.0004]
s [ 0.041   0.0702 -0.4924  0.2892  0.1767] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0001 0.9998 0.0001] F -0.006897376475085738 q/|q| [-0.0095 -0.0083 -1.     -0.0081]
s [ 0.0387  0.0593 -0.2935  0.2088  0.1303] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0012 0.9987 0.0001] F -0.005208522363798635 q/|q| [-0.0006 -0.0147 -1.     -0.0053]
s [ 0.0385  0.0644 -0.4972  0.2993  0.1604] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0001 0.9998 0.0001] F -0.005909587223632653 q/|q| [-0.0116 -0.008  -1.     -0.0098]
s [ 0.038   0.0568 -0.2898  0.202   0.1331] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0005 0.9994 0.0001] F -0.0048404389810554425 q/|q| [-0.0046 -0.0067 -1.     -0.0049]
s [ 0.0429  0.0701 -0.502   0.3081  0.1498] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0001 0.9998 0.0001] F -0.007148615959690118 q/|q| [-0.0117 -0.0187 -1.     -0.0103]
s [ 0.0419  0.0703 -0.4946  0.2946  0.168 ] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0001 0.9998 0.0001] F -0.007087843336169533 q/|q| [-0.0101 -0.0228 -1.     -0.0086]
s [ 0.0378  0.0556 -0.2916  0.2049  0.1311] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0005 0.9994 0.0001] F -0.004773580208369603 q/|q| [-0.0049 -0.0237 -1.     -0.0051]
s [ 0.0385  0.0607 -0.2964  0.2068  0.1171] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0013 0.9986 0.0001] F -0.005405697690933949 q/|q| [-0.0003 -0.0225 -1.     -0.0058]
s [ 0.0389  0.0679 -0.4978  0.2956  0.1779] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0007 0.9992 0.0001] F -0.006336630025567306 q/|q| [-0.007  -0.0031 -1.     -0.0086]
s [ 0.0383  0.0668 -0.4944  0.2946  0.167 ] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0008 0.9991 0.0001] F -0.006227265118398317 q/|q| [-0.0069 -0.0165 -1.     -0.0091]
s [ 0.0372  0.0587 -0.2946  0.206   0.1161] hull [0.0005 0.0005 0.0004 0.0005 0.0003] la [0.0013 0.9986 0.0001] F -0.005077181437006451 q/|q| [-0.0003 -0.025  -1.     -0.0058]
s [ 0.0413  0.0684 -0.4971  0.3007  0.1565] hull [0.0005 0.000
[... 638 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:15:03

````
command:
cat > work2/patch2.py <<'E'
s=open('work2/bb.py').read()
s+='''
def first(c,w,la,r):
    """mean value bound with fixed weights: F(c)+sum_k w_k sup|dF/du_k|, any sign pattern. boxes need by,cz>0 on the hull"""
    n=c.shape[1];vc,vb=tos(c,w)
    Kc,Nc,Tc=geoJ(vc,r,0);Kb,Nb,Tb=geoJ(vb,r,1)
    qc=qfix(Kc,Nc,Tc,la);F0=Sval(np.stack([x.h for x in qc]))
    # derivative of q in u
    J_=[[None]*5 for _ in range(4)];D=[]
    for e in range(3):
        D.append([linu(x).g for x in (Kb[e],Nb[e],Tb[e])])
    z=I(np.zeros(n));rq=[0.]*4
    for k in range(5):
        com=D[0][2][k]*la[0]+D[1][2][k]*la[1]+D[2][2][k]*la[2]
        a=D[0][0][k]*la[0]-com;b=D[1][0][k]*la[1]-D[0][1][k]*la[0]-com;d=-(D[1][1][k]*la[1])-D[2][1][k]*la[2]-com;f=D[2][0][k]*la[2]-com
        for i,x in enumerate((a,b,d,f)): J_[i][k]=x;rq[i]=rq[i]+np.maximum(abs(x.l),abs(x.h))*w[k]
    qn=qfix(Kb,Nb,Tb,la);ql=np.stack([np.maximum(qn[i].l,dn(qc[i].l-rq[i]*(1+1e-14))) for i in range(4)]);qh=np.stack([np.minimum(qn[i].h,up(qc[i].h+rq[i]*(1+1e-14))) for i in range(4)])
    U1=Sval(qh);m=[I(a*(1-1e-12),b*(1+1e-12)) for a,b in zip(moments(ql),moments(qh))]
    M=m[0]+m[1]+m[2]+m[3];tot=F0.copy();sc=np.zeros((5,n))
    for k in range(5):
        # sum_i m_i dq_i ; grouped per constraint to keep the cancellations
        x=m[0]*J_[0][k]+m[1]*J_[1][k]+m[2]*J_[2][k]+m[3]*J_[3][k]
        y=z
        for e in range(3): y=y+(D[e][0][k]*m[ai[e]]-D[e][1][k]*m[aj[e]]-D[e][2][k]*M)*la[e]
        a=np.minimum(np.maximum(abs(x.l),abs(x.h)),np.maximum(abs(y.l),abs(y.h)));sc[k]=a*w[k];tot=up(tot+sc[k]*(1+1e-14))
    return np.minimum(tot,U1),sc
def qfix(K,N,T,la):
    t=T[0].v*la[0]+T[1].v*la[1]+T[2].v*la[2]
    return [K[0].v*la[0]-t,K[1].v*la[1]-N[0].v*la[0]-t,-(N[1].v*la[1])-N[2].v*la[2]-t,K[2].v*la[2]-t]
'''
open('work2/bb.py','w').write(s)
d=open('work2/drive.py').read()
d=d.replace('''    Lam=cliplam(''','''    if FIRST:
        t1,sc1=first(u[:,kk],w[:,kk],l[:,k2],r);g=t1<0;st['one']+=g.sum();pr[kk[g]]=True;sd[kk]=np.argmax(np.where(np.isfinite(sc1),sc1,0),0)
        i2=np.nonzero(k2)[0][~g];k2=np.zeros_like(k2);k2[i2]=True;kk=k[k2]
        if len(kk)==0: return pr,la,sd
    Lam=cliplam(''').replace("WT=np.ones(5)","WT=np.ones(5);FIRST=True")
open('work2/drive.py','w').write(d)
E
python3 -I work2/patch2.py
(for a in "shell 0.5 0 0.01" "shell 0.5 0 0.2" "shell 0.25 0 0.2" "all 0.5 1 0" "all 0.5 0.2 0" "all 0.5 5 0"; do (timeout 100 python3 -I work2/drive.py $a > work2/o_"${a// /_}".txt 2>&1) & done; (timeout 60 python3 -I work2/stuck.py > work2/o_stuck 2>/dev/null)& wait); for f in work2/o_*; do echo "$f: $(tail -1 $f)"; done;  head -14 work2/o_stuck; tail -5 work2/o_stuck

description:
Add a first-order test for all sign patterns and rerun in parallel
````

### TOOL RESULT  2026-12-27T13:15:53

````
work2/o_all_0.5_0.2_0.txt: boxes 1008171 left 53084 time 50.2 {'out': np.int64(13133), 'crude': np.int64(171299), 'q': np.int64(28419), 'one': np.int64(200468), 'try2': 481066, 'ok2': np.int64(298654), 'two': np.int64(64225)} hist(max w) [(-8, 1118), (-7, 88102), (-6, 260078), (-5, 367509), (-4, 158713), (-3, 56896), (-2, 49885), (-1, 23618), (0, 2221), (1, 24), (2, 6), (3, 1)]
work2/o_all_0.5_1_0.txt: boxes 975439 left 48884 time 50.2 {'out': np.int64(12757), 'crude': np.int64(139812), 'q': np.int64(25873), 'one': np.int64(215873), 'try2': 488679, 'ok2': np.int64(322906), 'two': np.int64(68963)} hist(max w) [(-8, 4010), (-7, 37760), (-6, 285212), (-5, 337806), (-4, 170156), (-3, 63424), (-2, 51083), (-1, 23739), (0, 2218), (1, 24), (2, 6), (3, 1)]
work2/o_all_0.5_5_0.txt: boxes 1008109 left 39698 time 50.0 {'out': np.int64(13983), 'crude': np.int64(174637), 'q': np.int64(7213), 'one': np.int64(216632), 'try2': 490486, 'ok2': np.int64(308500), 'two': np.int64(71741)} hist(max w) [(-7, 516), (-6, 122852), (-5, 364956), (-4, 307979), (-3, 127180), (-2, 58170), (-1, 24097), (0, 2328), (1, 24), (2, 6), (3, 1)]
work2/o_all_0_0.2_0.txt: boxes 1329309 left 88450 time 50.0 {'out': np.int64(10081), 'crude': np.int64(550320), 'q': np.int64(41972), 'try2': 678607, 'ok2': np.int64(42347), 'two': np.int64(18057)} hist(max w) [(-10, 313869), (-9, 545108), (-8, 157665), (-7, 56442), (-6, 55614), (-5, 55163), (-4, 44655), (-3, 40892), (-2, 41236), (-1, 17642), (0, 992), (1, 24), (2, 6), (3, 1)]
work2/o_shell_0.25_0_0.2.txt: boxes 720465 left 27372 time 50.0 {'out': np.int64(0), 'crude': np.int64(8835), 'q': np.int64(737), 'one': np.int64(215274), 'try2': 492220, 'ok2': np.int64(464976), 'two': np.int64(121548)} hist(max w) [(-7, 18734), (-6, 183289), (-5, 417131), (-4, 90384), (-3, 10743), (-2, 31)]
work2/o_shell_0.5_0_0.01.txt: boxes 3127 left 0 time 0.6 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'one': np.int64(0), 'try2': 2999, 'ok2': np.int64(2999), 'two': np.int64(1436)} hist(max w) [(-9, 784), (-8, 368), (-7, 1847)]
work2/o_shell_0.5_0_0.05.txt: boxes 53773 left 0 time 4.5 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'try2': 53586, 'ok2': np.int64(53570), 'two': np.int64(26700)} hist(max w) [(-7, 2624), (-6, 42129), (-5, 8802), (-4, 31)]
work2/o_shell_0.5_0_0.2.txt: boxes 745039 left 27406 time 50.2 {'out': np.int64(0), 'crude': np.int64(8308), 'q': np.int64(689), 'one': np.int64(235433), 'try2': 497418, 'ok2': np.int64(446428), 'two': np.int64(114246)} hist(max w) [(-7, 17646), (-6, 187696), (-5, 450458), (-4, 77716), (-3, 11351), (-2, 31)]
work2/o_shell_0.7_0_0.05.txt: boxes 98357 left 0 time 7.8 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'try2': 98162, 'ok2': np.int64(98133), 'two': np.int64(48984)} hist(max w) [(-7, 16204), (-6, 75077), (-5, 6850), (-4, 31)]
work2/o_shell_0_0_0.05.txt: boxes 88001 left 0 time 7.0 {'out': np.int64(0), 'crude': np.int64(0), 'q': np.int64(0), 'try2': 87873, 'ok2': np.int64(87860), 'two': np.int64(43873)} hist(max w) [(-7, 15382), (-6, 67928), (-5, 4532), (-4, 31)]
work2/o_stuck: s [ 0.0376  0.0686 -0.2988  0.1654  0.1941] hull [0.0009 0.0009 0.0009 0.0014 0.0028] la [0.0001 0.9998 0.0001] F -0.00625496599778441 q/|q| [-0.0044 -0.0004 -1.     -0.0025]
3 8 f 1.00 surv 1.000 {'out': 0, 'crude': 0, 'q': 0} medw [2.1491 1.5369 0.9171 1.1155 0.8817]
7 128 f 1.00 surv 1.000 {'out': 0, 'crude': 0, 'q': 0} medw [0.5373 0.7685 0.9171 0.5577 0.8817]
11 1648 f 1.00 surv 0.711 {'out': 294, 'crude': 182, 'q': 0, 'one': 0, 'try2': 254, 'ok2': 0, 'two': 0} medw [0.5373 0.3842 0.4586 0.2789 0.4408]
15 6000 f 1.06 surv 0.793 {'out': 543, 'crude': 646, 'q': 0, 'one': 50, 'try2': 1231, 'ok2': 0, 'two': 0} medw [0.2686 0.1921 0.2293 0.2789 0.2204]
19 6000 f 1.58 surv 0.510 {'out': 1229, 'crude': 1571, 'q': 0, 'one': 140, 'try2': 1313, 'ok2': 0, 'two': 0} medw [0.1343 0.1921 0.1146 0.1394 0.1102]
23 6000 f 1.64 surv 0.774 {'out': 406, 'crude': 717, 'q': 0, 'one': 233, 'try
[... 2192 more characters cut ...]
````

## ASSISTANT  2026-12-27T13:15:58

The whole domain now closes. Next I'm estimating the total box count by sampled breadth-first passes and comparing variants in parallel to cut it further.

### TOOL CALL Bash  2026-12-27T13:16:07

````
command:
cat >> notes.md <<'E'
- 14:2x: work2/bb.py second() = second order Taylor bound in rotated coords s=S0+A u, weights affine la+th*Lam(u-c), J gauge removal (Phi''q=0). first() = mean value bound, any sign pattern. Shell 0.05: 54k boxes (prototype 3e6). th=0.5 good. Whole domain closes at eps 0.2.
E
cat > work2/est.py <<'E'
import sys;sys.path.insert(0,'work2')
import drive;from drive import *
from collections import Counter
rsb=0.00049336069996607365
Ai=np.linalg.inv(bb.A);cor=np.array([[(0,1),(0,.5),(-1,0),(0,.5),(0,.5)][k][(m>>k)&1] for m in range(32) for k in range(5)]).reshape(32,5).T
uu=Ai@(cor-S0[:,None]);LO,HI=uu.min(1),uu.max(1)
def est(eps,th,W0,cap=4000,seed=0,tag='',tmax=50,root=None):
    r=rsb*(1+eps)
    u=((LO+HI)/2)[:,None];w=((HI-LO)/2)[:,None]*1.001
    if root: u=np.zeros((5,1));w=np.full((5,1),root)
    la=np.full((3,1),1/3.);t0=time.time();rng=np.random.default_rng(seed);tot=0.;cost=0.;mult=1.;st=Counter();lev=0
    while u.shape[1] and time.time()-t0<tmax:
        if u.shape[1]>cap: p=rng.choice(u.shape[1],cap,replace=False);mult*=u.shape[1]/cap;u,w,la=u[:,p],w[:,p],la[:,p]
        if W0: 
            k=~((abs(u)+w<=W0).all(0));u,w,la=u[:,k],w[:,k],la[:,k]
            if not u.shape[1]: break
        s2=Counter();t1=time.time();pr,la,sd=step(u,w,la,r,th,s2);tot+=mult*len(pr);cost+=mult*(time.time()-t1);k=~pr
        for a,b in s2.items(): st[a]+=float(b)*mult
        u,w,la,sd=u[:,k],w[:,k],la[:,k],sd[k];z=np.arange(len(sd));w=w.copy();w[sd,z]/=2;a=u.copy();b=u.copy();a[sd,z]-=w[sd,z];b[sd,z]+=w[sd,z]
        u=np.concatenate([a,b],1);w=np.concatenate([w,w],1);la=np.concatenate([la,la],1);lev+=1
    print(tag,'eps',eps,'th',th,'EST boxes %.3g'%tot,'cpu %.0f s'%cost,'lev',lev,'left',u.shape[1],{a:'%.2g'%b for a,b in st.items()},flush=True)
if __name__=='__main__':
    kw=eval('dict(%s)'%sys.argv[1]) if len(sys.argv)>1 else {}
    F=kw.pop('F',True);drive.FIRST=F
    W=kw.pop('WT',None)
    if W: drive.WT=np.array(W)
    est(**kw,tag=str(sys.argv[1:]))
E
(for a in "eps=.2,th=.5,W0=0" "eps=0,th=.5,W0=.01" "eps=0,th=.5,W0=.01,seed=1" "eps=0,th=.3,W0=.01" "eps=0,th=.7,W0=.01" "eps=0,th=.5,W0=.01,F=False" "eps=0,th=.5,W0=.01,root=.2" "eps=0,th=.5,W0=.01,root=.4"; do timeout 80 python3 -I work2/est.py "$a" 2>/dev/null & done; wait)

description:
Estimate total box counts for several settings in parallel
````

### TOOL RESULT  2026-12-27T13:16:17

````
['eps=0,th=.5,W0=.01,root=.2'] eps 0 th 0.5 EST boxes 4.25e+06 cpu 333 s lev 32 left 0 {'out': '0', 'crude': '5.3e+04', 'q': '3.9e+03', 'one': '1.3e+06', 'try2': '2.8e+06', 'ok2': '2.6e+06', 'two': '7.2e+05'}
['eps=0,th=.5,W0=.01,root=.4'] eps 0 th 0.5 EST boxes 2.53e+07 cpu 1627 s lev 39 left 0 {'out': '1.3e+04', 'crude': '3.6e+06', 'q': '5.9e+05', 'one': '5.4e+06', 'try2': '1.4e+07', 'ok2': '1.1e+07', 'two': '3.1e+06'}
['eps=.2,th=.5,W0=0'] eps 0.2 th 0.5 EST boxes 8.96e+07 cpu 5208 s lev 52 left 0 {'out': '2.8e+05', 'crude': '1.4e+07', 'q': '3.4e+06', 'one': '2.2e+07', 'try2': '4.2e+07', 'ok2': '2.8e+07', 'two': '5.3e+06'}
['eps=0,th=.5,W0=.01,seed=1'] eps 0 th 0.5 EST boxes 1.41e+08 cpu 8092 s lev 52 left 0 {'out': '3.3e+05', 'crude': '2.7e+07', 'q': '5.5e+06', 'one': '2.9e+07', 'try2': '6.7e+07', 'ok2': '4.3e+07', 'two': '9e+06'}
['eps=0,th=.7,W0=.01'] eps 0 th 0.7 EST boxes 2.43e+08 cpu 14322 s lev 55 left 0 {'out': '4.8e+05', 'crude': '3.1e+07', 'q': '1.2e+07', 'one': '6.7e+07', 'try2': '1.2e+08', 'ok2': '6.6e+07', 'two': '1.1e+07'}
['eps=0,th=.5,W0=.01'] eps 0 th 0.5 EST boxes 2.73e+08 cpu 17390 s lev 54 left 0 {'out': '4e+05', 'crude': '4.2e+07', 'q': '9.4e+06', 'one': '6.1e+07', 'try2': '1.5e+08', 'ok2': '1.1e+08', 'two': '2.4e+07'}
['eps=0,th=.3,W0=.01'] eps 0 th 0.3 EST boxes 2.64e+08 cpu 17045 s lev 56 left 0 {'out': '4.4e+05', 'crude': '3.6e+07', 'q': '1.1e+07', 'one': '6.1e+07', 'try2': '1.4e+08', 'ok2': '1.1e+08', 'two': '2.3e+07'}
['eps=0,th=.5,W0=.01,F=False'] eps 0 th 0.5 EST boxes 1.55e+10 cpu 711882 s lev 65 left 0 {'out': '9.7e+05', 'crude': '6.7e+09', 'q': '6.2e+08', 'try2': '8.1e+09', 'ok2': '1.9e+09', 'two': '4.5e+08'}
````

### TOOL CALL Bash  2026-12-27T13:18:18

````
command:
cat >> notes.md <<'E'
- 14:35 CHART (use this): y=(X,Z,rho,kap,P), X=x/(1+x),Z=z/(1+z) in [1/32.7,1), rho=a/c in [1/32.7,32.7], kap=ac in [1,1070], P in (0,1).
  t=[P(1-X)(1-Z)-Z/rho-X rho-kap X Z-1/kap]/(1/rho+kap X^2); L^2=1+kap(rho+1/rho+2P)/(1-P^2); tau1=L/sqrt(1+kap rho); tau3=L/sqrt(1+kap/rho);
  tau2^2=L^2[(1+c^2Z^2)/(1+c^2)-t^2(1+a^2X^2)/(1+a^2)], a^2=kap rho, c^2=kap/rho. q=sum mu_e(k_e u_i-u_j-r tau_e 1), k=(x,t,z).
  Reason: far region dominated count in rotated s coords (1e8+), near region 4e6.
E
cat > work2/ch.py <<'E'
import sys;sys.path.insert(0,'work2')
from core import *
import bb
from bb import Sval,moments,mr,boxmax,hphi_nd,IJ,PO,R1
one=1.0
def chart(v,r,order,cr=False):
    """k=(x,t,z) and T=r*tau as J"""
    X,Z,q,k,P=[J(v[i],{i:I(np.ones_like(v[i].l))} if order else {}) for i in range(5)]
    M=lambda a,b:jmul(a,b,order);A=jadd;inv=lambda a:jinv(a,order);sqj=lambda a:jsq(a,order);rt=lambda a:jsqrt(a,order);neg=lambda a:jmul(a,-1.0,order)
    X1=A(neg(X),1.);Z1=A(neg(Z),1.);iX=inv(X1);iZ=inv(Z1);x=A(iX,-1.);z=A(iZ,-1.)
    iq=inv(q);ik=inv(k);kX=M(k,X);kX2=M(kX,X)
    den=A(iq,kX2)
    t=M(A(A(A(A(M(P,M(X1,Z1)),M(Z,iq),-1),M(X,q),-1),M(kX,Z),-1),ik,-1),inv(den))
    s=A(q,iq);num=M(k,A(s,jmul(P,2.0,order)));P2=A(neg(sqj(P)),1.)
    L2=A(M(num,inv(P2)),1.)
    a2=M(k,q);c2=M(k,iq);ia=inv(A(a2,1.));ic=inv(A(c2,1.))
    t1=rt(M(L2,ia));t3=rt(M(L2,ic))
    # (1+c^2Z^2)/(1+c^2)=Z^2+(1-Z^2)/(1+c^2)
    Z2=sqj(Z);X2=sqj(X)
    w=A(A(Z2,M(A(neg(Z2),1.),ic)),M(sqj(t),A(X2,M(A(neg(X2),1.),ia))),-1)
    if order==0: w=J(I(np.maximum(w.v.l,0.),np.maximum(w.v.h,0.)))
    t2=rt(M(L2,w))
    return [x,t,z],[jmul(y,r,order) for y in (t1,t2,t3)]
def chart0(y,r):
    X,Z,q,k,P=y;x=X/(1-X);z=Z/(1-Z)
    t=(P*(1-X)*(1-Z)-Z/q-X*q-k*X*Z-1/k)/(1/q+k*X*X)
    L2=1+k*(q+1/q+2*P)/(1-P*P);a2=k*q;c2=k/q
    w=(1+c2*Z*Z)/(1+c2)-t*t*(1+a2*X*X)/(1+a2)
    return np.stack([x,t,z]),np.ones((3,)+x.shape),r*np.sqrt(np.maximum(L2*np.stack([1/(1+a2),np.maximum(w,0),1/(1+c2)]),0))
def qv(K,T,la):
    """q from intervals; la list of I"""
    t=la[0]*T[0]+la[1]*T[1]+la[2]*T[2]
    return [la[0]*K[0]-t,la[1]*K[1]-la[0]-t,-(la[1]+la[2])-t,la[2]*K[2]-t]
def mag(x): return np.maximum(abs(x.l),abs(x.h))
def crude(K,T,la): # upper bound S at componentwise upper q
    q=qv([I(x.h) for x in K],[I(x.l) for x in T],[I(l) for l in la]);return Sval(np.stack([x.h for x in q]))
def data(c,w,lo,hi,r,o2):
    vb=[I(lo[k],hi[k]) for k in range(5)];vc=[I(c[k]) for k in range(5)]
    return chart(vc,r,1),chart(vb,r,o2)
def qrange(qc,qn,rad):
    ql=np.stack([np.maximum(qn[i].l,dn(qc[i].l-rad[i]*(1+1e-14))) for i in range(4)]);qh=np.stack([np.minimum(qn[i].h,up(qc[i].h+rad[i]*(1+1e-14))) for i in range(4)]);return ql,qh
def mrange(ql,qh): return [I(a*(1-1e-12),b*(1+1e-12)) for a,b in zip(moments(ql),moments(qh))]
def first(w,la,dc,db):
    Kc,Tc=dc;Kb,Tb=db;n=w.shape[1];lI=[I(l) for l in la];z=I(np.zeros(n))
    qc=qv([x.v for x in Kc],[x.v for x in Tc],lI);F0=Sval(np.stack([x.h for x in qc]))
    qn=qv([x.v for x in Kb],[x.v for x in Tb],lI);rad=[0.]*4;co=[]
    for k in range(5):
        dK=[Kb[e].g[k]*la[e] if k in Kb[e].g else z for e in range(3)];dT=[Tb[e].g[k]*la[e] if k in Tb[e].g else z for e in range(3)]
        t=dT[0]+dT[1]+dT[2]
        for i,x in enumerate((dK[0]-t,dK[1]-t,-t,dK[2]-t)): rad[i]=rad[i]+mag(x)*w[k]
        co.append((dK,t))
    ql,qh=qrange(qc,qn,rad);U=Sval(qh);m=mrange(ql,qh);M=m[0]+m[1]+m[2]+m[3];tot=F0;sc=np.zeros((5,n))
    for k in range(5):
        dK,t=co[k];x=dK[0]*m[0]+dK[1]*m[1]+dK[2]*m[3]-t*M;sc[k]=mag(x)*w[k];tot=up(tot+sc[k]*(1+1e-14))
    return np.fmin(tot,U),sc
def second(c,w,la,Lam,dc,db,info=False):
    Kc,Tc=dc;Kb,Tb=db;n=c.shape[1];z=I(np.zeros(n))
    lar=[sum(abs(Lam[e,k])*w[k] for k in range(5))*(1+1e-14) for e in range(3)]
    lC=[I(l) for l in la];lB=[I(dn(la[e]-lar[e]),up(la[e]+lar[e])) for e in range(3)]
    qc=qv([x.v for x in Kc],[x.v for x in Tc],lC);qn=qv([x.v for x in Kb],[x.v for x in Tb],lB)
    qhc=np.stack([x.h for x in qc]);F0=Sval(qhc)
    def Jq(K,T,l):
        out=[]
        for k in range(5):
            a=[];t=z
            for e in range(3):
                y=K[e].v*Lam[e,k]
                if k in K[e].g: y=y+l[e]*K[e].g[k]
                a.append(y);y=T[e].v*Lam[e,k]
                if k in T[e].g: y=y+l[e]*T[e].g[k]
                t=t+y
            out.append([a[0]-t,a[1]-Lam[0,k]-t,-(I(Lam[1,k])+Lam[2,k])-t,a[2]-t])
        return out # [k][i]
    Jc=Jq(Kc,Tc,lC);Jb=Jq(Kb,Tb,lB)
    ql,qh=qrange(qc,qn,[sum(mag(Jb[k][i])*w[k] for k in range(5)) for i in range(4)])
    ok=(ql[0]>0)&(ql[3]>0)&(qh[1]<0)&(qh[2]<0)&(lB[0].l>=0)&(lB[1].l>=0)&(lB[2].l>=0)
    m=mrange(ql,qh);mc=[I(moments(np.stack([x.l for x in qc]))[i]*(1-1e-12),moments(qhc)[i]*(1+1e-12)) for i in range(4)] if False else None
    a_=moments(np.stack([x.l for x in qc]));b_=moments(qhc);mc=[I(a_[i]*(1-1e-12),b_[i]*(1+1e-12)) for i in range(4)]
    M=m[0]+m[1]+m[2]+m[3];mi=[m[0],m[1],m[3]]
    G=[mc[0]*Jc[k][0]+mc[1]*Jc[k][1]+mc[2]*Jc[k][2]+mc[3]*Jc[k][3] for k in range(5)]
    ge=[[None]*5 for _ in range(3)];neg_=[m[1],m[2],m[2]]
    for e in range(3):
        for k in range(5):
            x=z
            if k in Kb[e].g: x=x+Kb[e].g[k]*mi[e]
            if k in Tb[e].g: x=x-Tb[e].g[k]*M
            ge[e][k]=x
    Hm=np.zeros((n,5,5));Hr=np.zeros((n,5,5))
    for k in range(5):
        for l in range(k,5):
            x=z
            for e in range(3):
                y=None
                if (k,l) in Kb[e].h: y=Kb[e].h[(k,l)]*mi[e]
                if (k,l) in Tb[e].h: s=Tb[e].h[(k,l)]*M;y=-s if y is None else y-s
                if y is not None: x=x+lB[e]*y
                x=x+ge[e][l]*Lam[e,k]+ge[e][k]*Lam[e,l]
            a,b=mr(x);Hm[:,k,l]=Hm[:,l,k]=a;Hr[:,k,l]=Hr[:,l,k]=b
    ps=lambda x:np.maximum(x,1e-300);ix=np.arange(5)
    L_=hphi_nd(ps(ql[0]),ps(ql[3]),ps(-qh[1]),ps(-qh[2]));H_=hphi_nd(ps(qh[0]),ps(qh[3]),ps(-ql[1]),ps(-ql[2]))
    Pm=np.zeros((n,4,4));Pr=np.zeros((n,4,4));Jm=np.zeros((n,4,5));Jr=np.zeros((n,4,5));qI=[I(ql[i],qh[i]) for i in range(4)]
    for (i,j),(n0,d0),(n1,d1) in zip(IJ,L_,H_):
        lo_=R1*n0/d1*(1-1e-13);hi_=R1*n1/d0*(1+1e-13);a=(lo_+hi_)/2;b=np.maximum(hi_-a,a-lo_)*(1+1e-14)
        i,j=PO[i],PO[j];Pm[:,i,j]=Pm[:,j,i]=a;Pr[:,i,j]=Pr[:,j,i]=b
    for k in range(5):
        be=-sum(Jc[k][i].l/qc[i].l for i in range(4))/4;be=np.where(np.isfinite(be),be,0.)
        for i in range(4): Jm[:,i,k],Jr[:,i,k]=mr(Jb[k][i]+qI[i]*be)
    aJ=abs(Jm);aP=abs(Pm);Ym=Pm@Jm;Yr=(aP@Jr+Pr@(aJ+Jr))+2e-15*(aP@aJ)
    Jt=Jm.transpose(0,2,1);Zm=Jt@Ym;Zr=aJ.transpose(0,2,1)@Yr+Jr.transpose(0,2,1)@(abs(Ym)+Yr)+2e-15*(aJ.transpose(0,2,1)@abs(Ym))
    Hm=Hm+(Zm+Zm.transpose(0,2,1))/2;Hr=(Hr+np.maximum(Zr,Zr.transpose(0,2,1)))*(1+1e-13)+1e-15*abs(Hm)
    W=w.T;WW=W[:,:,None]*W[:,None,:];Hs=Hm*WW;Rs=Hr*WW*(1+1e-14)+1e-15*abs(Hs)
    g=np.stack([mag(x) for x in G],1)*W*(1+1e-14);gm=np.stack([(x.l+x.h)/2 for x in G],1)*W
    rs_=Rs.sum(2);H1=Hs.copy();H1[:,ix,ix]+=rs_*(1+1e-14)
    fin=np.isfinite(H1).all((1,2))&np.isfinite(g).all(1)&ok;H1[~fin]=-np.eye(5);g[~fin]=0;gm[~fin]=0;ok=fin
    bd,D=boxmax(g,gm,H1,F0);tot=np.where(ok,F0+bd,np.inf)
    off=abs(Hs).sum(2)-abs(Hs[:,ix,ix]);score=g+rs_+0.5*off+0.5*np.maximum(Hs[:,ix,ix],0)
    if info: return tot,ok,score,F0,g,Hs,Rs,ql,qh
    return tot,ok,score
def slope(c,la,r):
    n=c.shape[1];h=1e-6;dirs=[(0,1),(2,1)]
    def gl(la,y): 
        K,N,T=y;g=Fl0(K,N,T,la)[1];return np.stack([g[a]-g[b] for a,b in dirs])
    y0=chart0(c,r);H=np.empty((2,2,n))
    for d,(a,b) in enumerate(dirs):
        e=np.minimum(h,la.min(0)/4);u=la.copy();u[a]+=e;u[b]-=e;v=la.copy();v[a]-=e;v[b]+=e;H[:,d]=(gl(u,y0)-gl(v,y0))/(2*e)
    o=(H[0,1]+H[1,0])/2;h0=np.maximum(H[0,0],1e-12);h1=np.maximum(H[1,1],1e-12);de=np.maximum(h0*h1-o*o,1e-9*h0*h1);out=np.zeros((3,5,n))
    for k in range(5):
        hk=h*c[k] if k<4 else h*(1-c[4]);c1=c.copy();c1[k]+=hk;c2=c.copy();c2[k]-=hk
        b=(gl(la,chart0(c1,r))-gl(la,chart0(c2,r)))/(2*hk)
        x=-(h1*b[0]-o*b[1])/de;y=-(h0*b[1]-o*b[0])/de;out[0,k]=x;out[2,k]=y;out[1,k]=-x-y
    return np.nan_to_num(out,nan=0,posinf=0,neginf=0)
def cliplam(la,Lam,w):
    t=(abs(Lam)*w[None]).sum(1);return Lam*np.minimum(1,(0.95*la/np.maximum(t,1e-300)).min(0))
def ystar(s):
    bx,by,cx,cy,cz=s;a=(1-bx)/by;ro=np.hypot(cy,cz);c=(1+cx)/ro
    N1=(1-bx)**2+by**2;K1=(1-bx)*bx-by*by;N3=(1+cx)**2+ro*ro;K3=-((1+cx)*cx+ro*ro);x=K1/N1;z=K3/N3
    return np.array([x/(1+x),z/(1+z),a/c,a*c,cy/ro])
def step(lo,hi,la,r,th,st):
    n=lo.shape[1];ix=np.arange(n);c=(lo+hi)/2;w=np.maximum(up(hi-c),up(c-lo));rel=w/np.stack([c[0],c[1],c[2],c[3],1-lo[4]])
    vb=[I(lo[k],hi[k]) for k in range(5)];sd=np.argmax(rel*np.array([1,1,1,1,1.])[:,None],0)
    vb0=[x for x in vb];vb0[4]=I(lo[4],np.minimum(hi[4],1-1e-12));vb0[0]=I(lo[0],np.minimum(hi[0],1-1e-12));vb0[1]=I(lo[1],np.minimum(hi[1],1-1e-12))
    K,T=chart(vb0,r,0);K=[x.v for x in K];T=[x.v for x in T];pr=K[1].h<=1/31.7
    for e in range(3):
        l=np.zeros((3,n));l[e]=1;pr|=crude(K,T,l)<0
    pr|=crude(K,T,la)<0;st['crude']+=pr.sum();k=np.nonzero(~pr)[0]
    if not len(k): return pr,la,sd
    y0=chart0(c[:,k],r);l,F,_=optla(y0[0],y0[1],y0[2],la[:,k],6);la=la.copy();la[:,k]=l
    t=crude([x[k] for x in K],[x[k] for x in T],l)<0;st['q']+=t.sum();pr[k[t]]=True
    k2=~t&(hi[4,k]<1-1e-9)&(hi[0,k]<1-1e-9)&(hi[1,k]<1-1e-9);kk=k[k2]
    if not len(kk): return pr,la,sd
    def sub(d,s): return tuple([J(x.v[s],{a:b[s] for a,b in x.g.items()},{a:b[s] for a,b in x.h.items()}) for x in y] for y in d)
    dc,db=data(c[:,kk],w[:,kk],lo[:,kk],hi[:,kk],I(np.float64(r)),1)
    t1,s1=first(w[:,kk],l[:,k2],dc,db);g=t1<0;st['one']+=g.sum();pr[kk[g]]=True;fi=np.isfinite(s1).all(0);sd[kk[fi]]=np.argmax(s1[:,fi],0)
    j=np.nonzero(~g)[0]
    if not len(j): return pr,la,sd
    kk=kk[j];ll=la[:,kk];db=chart([I(lo[a,kk],hi[a,kk]) for a in range(5)],I(np.float64(r)),2)
    Lam=cliplam(ll,slope(c[:,kk],ll,r)*th,w[:,kk])
    tot,ok,sc=second(c[:,kk],w[:,kk],ll,Lam,sub(dc,j),db)
    st['try2']+=len(kk);st['ok2']+=ok.sum();g=tot<0;st['two']+=g.sum();pr[kk[g]]=True
    q=ok&~g;sd[kk[q]]=np.argmax(np.where(np.isfinite(sc[q]),sc[q],0),1)
    return pr,la,sd
def split(lo,hi,la,sd):
    z=np.arange(len(sd));m=(lo[sd,z]+hi[sd,z])/2;g=(sd==2)|(sd==3);m=np.where(g&(hi[sd,z]>1.5*lo[sd,z]),np.sqrt(lo[sd,z]*hi[sd,z]),m)
    a=hi.copy();a[sd,z]=m;b=lo.copy();b[sd,z]=m
    return np.concatenate([lo,b],1),np.concatenate([a,hi],1),np.concatenate([la,la],1)
def est(eps=0,th=.5,W0=0,cap=4000,seed=0,tag='',tmax=50,root=0,ret=False):
    from collections import Counter
    rsb=0.00049336069996607365;r=rsb*(1+eps);ys=ystar(bb.S0)
    lo=np.array([1/32.7,1/32.7,1/32.7,1.,0.])[:,None];hi=np.array([1,1,32.7,1070.,1.])[:,None]
    sc=np.array([ys[0],ys[1],ys[2],ys[3],1-ys[4]])
    if root: lo=(ys-root*sc)[:,None];hi=(ys+root*sc)[:,None]
    la=np.full((3,1),1/3.);t0=time.time();rng=np.random.default_rng(seed);tot=0.;cost=0.;mult=1.;st=Counter();lev=0
    while lo.shape[1] and time.time()-t0<tmax:
        if lo.shape[1]>cap: p=rng.choice(lo.shape[1],cap,replace=False);mult*=lo.shape[1]/cap;lo,hi,la=lo[:,p],hi[:,p],la[:,p]
        if W0:
            k=~((abs(lo-ys[:,None])<=W0*sc[:,None])&(abs(hi-ys[:,None])<=W0*sc[:,None])).all(0);lo,hi,la=lo[:,k],hi[:,k],la[:,k]
            if not lo.shape[1]: break
        s2=Counter();t1=time.time();pr,la,sd=step(lo,hi,la,r,th,s2);tot+=mult*len(pr);cost+=mult*(time.time()-t1);k=~pr
        for a,b in s2.items(): st[a]+=float(b)*mult
        if ret: last=(lo[:,k],hi[:,k],la[:,k])
        lo,hi,la=split(lo[:,k],hi[:,k],la[:,k],sd[k]);lev+=1
    print(tag,'EST boxes %.3g'%tot,'cpu %.0f s'%cost,'lev',lev,'left',lo.shape[1],{a:'%.2g'%b for a,b in st.items()},flush=True)
    if ret: return last
if __name__=='__main__':
    np.seterr(all='ignore');est(**eval('dict(%s)'%sys.argv[1]),tag=sys.argv[1])
E
cat > work2/t4.py <<'E'
import sys;sys.path.insert(0,'work2')
from ch import *
from core import geo0
np.seterr(all='ignore')
rng=np.random.default_rng(0);s=bb.S0[:,None]+rng.normal(size=(5,2000))*.02;y=ystar(s);r=.0005
K,N,T=geo0(s,r);k,o,t=chart0(y,r);print('chart vs s',abs(K/N/k-1).max(),abs(T/N/t-1).max());ys=ystar(bb.S0);print(ys)
for order in (0,1,2):
    a,b=chart([I(y[i]) for i in range(5)],I(r),order);print(max(abs(x.v.h-k[i]).max() for i,x in enumerate(a)),max(abs(x.v.h-t[i]).max() for i,x in enumerate(b)))
# derivative check by differences
h=1e-5;a,b=chart([I(y[i]) for i in range(5)],I(r),2);mx=0
for i in range(5):
    e=np.zeros((5,1));e[i]=h;p=chart0(y+e,r);m=chart0(y-e,r)
    for q,(A,j) in enumerate([(a,0),(b,2)]):
        for l in range(3): 
            d=(p[j][l]-m[j][l])/(2*h);g=A[l].g[i].l if i in A[l].g else 0*d;mx=max(mx,(abs(d-g)/(1+abs(g))).max())
            d=(p[j][l]-2*(k,o,t)[j][l]+m[j][l])/h/h;g=A[l].h[(i,i)].l if (i,i) in A[l].h else 0*d;mx=max(mx,(abs(d-g)/(1+abs(g))).max()/10)
print('deriv err',mx)
E
python3 -I work2/t4.py
(for a in "eps=.2" "eps=0,W0=.02" "eps=0,W0=.02,th=.3" "eps=0,W0=.02,th=.8" "eps=0,W0=.02,root=.4" "eps=0,W0=.02,root=.1" "eps=0,W0=.02,th=0" "eps=1"; do timeout 80 python3 -I work2/ch.py "$a" 2>&1 & done; wait)

description:
Write the global chart version, verify it, and estimate box counts
````

### TOOL RESULT  2026-12-27T13:19:08

````
chart vs s 0.19164716907407442 0.06942820398942451
[0.14756923 0.06561359 1.42829728 8.81273392 0.95097339]
2.1094237467877974e-15 1.474514954580286e-16
2.1094237467877974e-15 1.474514954580286e-16
2.1094237467877974e-15 1.474514954580286e-16
deriv err 1.4331225873405714e-06
eps=1 EST boxes 7.08e+08 cpu 28377 s lev 55 left 0 {'crude': '1.5e+08', 'q': '4.1e+07', 'one': '1.6e+08', 'try2': '3.5e+08', 'ok2': '4.3e+05', 'two': '6.7e+03'}
eps=0,W0=.02,root=.1 EST boxes 2.11e+65 cpu 12388704594191743338109650549384028559491845928847634335793152 s lev 217 left 8000 {'crude': '0', 'q': '0', 'one': '0', 'try2': '2.1e+65', 'ok2': '2.1e+65', 'two': '0'}
eps=0,W0=.02,th=.3 EST boxes 3.72e+63 cpu 216401070438471058407879725548984105321667198803835296415744 s lev 230 left 8000 {'crude': '6.3e+08', 'q': '1.7e+08', 'one': '2.1e+14', 'try2': '3.7e+63', 'ok2': '3.7e+63', 'two': '1.9e+14'}
eps=0,W0=.02 EST boxes 3.18e+62 cpu 18721733855379310606474816757874274989830893179082138189824 s lev 226 left 8000 {'crude': '9e+08', 'q': '2.4e+08', 'one': '2.4e+16', 'try2': '3.2e+62', 'ok2': '3.2e+62', 'two': '7.6e+11'}
eps=0,W0=.02,th=.8 EST boxes 8.91e+62 cpu 52735920647171081693927879344072614300548573433725462773760 s lev 227 left 8000 {'crude': '9.3e+08', 'q': '2.4e+08', 'one': '5.1e+16', 'try2': '8.9e+62', 'ok2': '8.9e+62', 'two': '6.9e+11'}
eps=0,W0=.02,root=.4 EST boxes 2.85e+63 cpu 170565818841294236103767911115839088601025972305144271863808 s lev 213 left 8000 {'crude': '1.2e+03', 'q': '4.3e+02', 'one': '9.9e+16', 'try2': '2.9e+63', 'ok2': '2.9e+63', 'two': '1.6e+13'}
eps=.2 EST boxes 2.57e+64 cpu 1486993902237406396096498506082905562474814174131286192422912 s lev 233 left 8000 {'crude': '7.3e+08', 'q': '1.8e+08', 'one': '5.3e+10', 'try2': '2.6e+64', 'ok2': '2.6e+64', 'two': '2.5e+11'}
eps=0,W0=.02,th=0 EST boxes 3.64e+63 cpu 214218916157253358780064255175436792080550265476205634387968 s lev 229 left 8000 {'crude': '6.7e+08', 'q': '1.6e+08', 'one': '1.5e+16', 'try2': '3.6e+63', 'ok2': '3.6e+63', 'two': '6.7e+11'}
````

### TOOL CALL Bash  2026-12-27T13:19:15

````
command:
cat > work2/t5.py <<'E'
import sys;sys.path.insert(0,'work2')
from ch import *
from core import geo0
np.set_printoptions(precision=5,linewidth=160)
rng=np.random.default_rng(0);s=bb.S0[:,None]+rng.normal(size=(5,6))*.02;s[:,0]=bb.S0;y=ystar(s);r=.0005
K,N,T=geo0(s,r);k,o,t=chart0(y,r);print(K/N/k-1);print(T/N/t-1)
bx,by,cx,cy,cz=s;X,Z,q,kk,P=y;a2=kk*q;c2=kk/q;a=np.sqrt(a2);c=np.sqrt(c2)
print(bx-(1+X*a2)/(1+a2),by-(1-X)*a/(1+a2),cx+(1+Z*c2)/(1+c2),cy-(1-Z)*c*P/(1+c2))
E
python3 -I work2/t5.py

description:
Locate the mismatch in the chart formulas
````

### TOOL RESULT  2026-12-27T13:19:15

````
[[-1.11022e-16 -2.22045e-16  0.00000e+00  0.00000e+00  0.00000e+00 -1.11022e-16]
 [-1.39468e-01 -1.56259e-01 -1.41976e-01 -1.60342e-01 -1.31215e-01 -1.47447e-01]
 [ 2.22045e-16  2.22045e-16  2.22045e-16  2.22045e-16  0.00000e+00  0.00000e+00]]
[[ 8.88178e-16 -1.11022e-16  1.11022e-15  8.88178e-16  2.22045e-16  0.00000e+00]
 [ 1.04704e-02  2.03138e-02  2.71147e-03  7.29363e-03  6.24542e-03  9.45756e-03]
 [ 2.22045e-16  2.22045e-16  1.11022e-15  4.44089e-16  4.44089e-16 -2.22045e-16]]
[-2.77556e-17  0.00000e+00  0.00000e+00  2.77556e-17  0.00000e+00  0.00000e+00] [5.55112e-17 0.00000e+00 0.00000e+00 0.00000e+00 0.00000e+00 2.77556e-17] [-2.77556e-17 -5.55112e-17  0.00000e+00  0.00000e+00  0.00000e+00  0.00000e+00] [ 0.00000e+00  0.00000e+00 -5.55112e-17  0.00000e+00  5.55112e-17  0.00000e+00]
````

## ASSISTANT  2026-12-27T13:19:19

Found it: my formula for t was missing two terms in the denominator, so the non-closing runs above were testing shapes that don't exist. Fixing that and rerunning.

### TOOL CALL Bash  2026-12-27T13:19:22

````
command:
python3 -I - <<'E'
s=open('work2/ch.py').read()
s=s.replace("den=A(iq,kX2)","den=A(A(iq,ik),M(sqj(X),A(q,k)))").replace("(1/q+k*X*X)","(1/q+1/k+X*X*(q+k))").replace("kX=M(k,X);kX2=M(kX,X)","kX=M(k,X)")
open('work2/ch.py','w').write(s)
n=open('notes.md').read().replace("/(1/rho+kap X^2)","/(1/rho+1/kap+X^2(rho+kap))");open('notes.md','w').write(n)
E
python3 -I work2/t4.py;python3 -I work2/t5.py|head -3
(for a in "eps=.2" "eps=0,W0=.02" "eps=0,W0=.02,th=.3" "eps=0,W0=.02,th=.8" "eps=0,W0=.02,root=.4" "eps=0,W0=.02,root=.1" "eps=0,W0=.02,th=0" "eps=1"; do timeout 60 python3 -I work2/ch.py "$a,tmax=40" 2>&1 & done; wait)

description:
Fix the chart formula, recheck it, and re-estimate counts
````

### TOOL RESULT  2026-12-27T13:19:29

````
chart vs s 3.951283744640932e-13 5.995204332975845e-15
[0.14756923 0.06561359 1.42829728 8.81273392 0.95097339]
1.9984014443252818e-15 1.5092094240998222e-16
1.9984014443252818e-15 1.5092094240998222e-16
1.9984014443252818e-15 1.5092094240998222e-16
deriv err 1.4331225873405714e-06
[[-1.11022e-16 -2.22045e-16  0.00000e+00  0.00000e+00  0.00000e+00 -1.11022e-16]
 [ 0.00000e+00  2.22045e-16 -3.33067e-16  6.66134e-16  0.00000e+00 -2.22045e-16]
 [ 2.22045e-16  2.22045e-16  2.22045e-16  2.22045e-16  0.00000e+00  0.00000e+00]]
eps=0,W0=.02,root=.1,tmax=40 EST boxes 8.81e+03 cpu 1 s lev 28 left 0 {'crude': '0', 'q': '0', 'one': '0', 'try2': '8.8e+03', 'ok2': '8.8e+03', 'two': '4.4e+03'}
eps=0,W0=.02,root=.4,tmax=40 EST boxes 2.14e+05 cpu 12 s lev 23 left 0 {'crude': '5.8e+02', 'q': '2.1e+02', 'one': '5.6e+04', 'try2': '1.6e+05', 'ok2': '1.3e+05', 'two': '5e+04'}
eps=.2,tmax=40 EST boxes 3.86e+08 cpu 15643 s lev 50 left 0 {'crude': '9.2e+07', 'q': '2.2e+07', 'one': '7.9e+07', 'try2': '1.9e+08', 'ok2': '6.5e+05', 'two': '6.1e+04'}
eps=1,tmax=40 EST boxes 4.38e+08 cpu 17100 s lev 49 left 0 {'crude': '9.5e+07', 'q': '2.6e+07', 'one': '9.9e+07', 'try2': '2.2e+08', 'ok2': '2.1e+05', 'two': '0'}
eps=0,W0=.02,th=0,tmax=40 EST boxes 5.89e+08 cpu 24449 s lev 52 left 0 {'crude': '1.3e+08', 'q': '3.1e+07', 'one': '1.3e+08', 'try2': '2.9e+08', 'ok2': '7e+05', 'two': '1.8e+05'}
eps=0,W0=.02,tmax=40 EST boxes 5.61e+08 cpu 22377 s lev 52 left 0 {'crude': '1.2e+08', 'q': '3.2e+07', 'one': '1.3e+08', 'try2': '2.8e+08', 'ok2': '5.4e+05', 'two': '8.3e+04'}
eps=0,W0=.02,th=.8,tmax=40 EST boxes 5.71e+08 cpu 22569 s lev 52 left 0 {'crude': '1.3e+08', 'q': '3.4e+07', 'one': '1.2e+08', 'try2': '2.9e+08', 'ok2': '8.8e+05', 'two': '1.5e+05'}
eps=0,W0=.02,th=.3,tmax=40 EST boxes 8.08e+08 cpu 31067 s lev 52 left 0 {'crude': '2.1e+08', 'q': '5.6e+07', 'one': '1.4e+08', 'try2': '4e+08', 'ok2': '6.3e+05', 'two': '1.2e+05'}
````

## ASSISTANT  2026-12-27T13:19:32

The region within ±40% of the optimum now takes only about 210,000 boxes (12 s). The rest is a far region that depends little on r, so I'm checking what those boxes have in common.

### TOOL CALL Bash  2026-12-27T13:19:37

````
command:
cat > work2/stuck2.py <<'E'
import sys;sys.path.insert(0,'work2')
from ch import *
np.seterr(all='ignore');np.set_printoptions(precision=4,linewidth=190,suppress=True)
rsb=0.00049336069996607365;r=rsb*2
lo=np.array([1/32.7,1/32.7,1/32.7,1.,0.])[:,None];hi=np.array([1,1,32.7,1070.,1.])[:,None];la=np.full((3,1),1/3.);rng=np.random.default_rng(0)
from collections import Counter
mult=1
for lev in range(38):
    if lo.shape[1]>3000: p=rng.choice(lo.shape[1],3000,replace=False);mult*=lo.shape[1]/3000;lo,hi,la=lo[:,p],hi[:,p],la[:,p]
    st=Counter();pr,la,sd=step(lo,hi,la,r,.5,st);k=~pr
    if lev in(20,28,36):
        L,H,l=lo[:,k],hi[:,k],la[:,k];c=(L+H)/2;K,N,T=chart0(c,r);F,g,q,m=Fl0(K,N,T,l)
        print('LEV',lev,'mult %.3g'%mult,'surv',k.sum(),'quantiles of c'); print(np.quantile(c,[0,.1,.5,.9,1],axis=1));print('rel w',np.median((H-L)/2/c,1),'F q',np.quantile(F,[0,.1,.5,.9,1]))
        for i in range(8): print('c',c[:,i],'w',((H-L)/2)[:,i],'k',K[:,i],'rT',T[:,i],'la',l[:,i],'F %.4f'%F[i],'q',q[:,i],'m',m[:,i])
    lo,hi,la=split(lo[:,k],hi[:,k],la[:,k],sd[k])
E
timeout 60 python3 -I work2/stuck2.py

description:
Inspect surviving boxes at deep levels
````

### TOOL RESULT  2026-12-27T13:19:40

````
LEV 20 mult 3.28 surv 2379 quantiles of c
[[  0.0382   0.0382   0.0931   1.2732   0.125 ]
 [  0.0457   0.0457   0.2965   3.0449   0.375 ]
 [  0.076    0.1215   1.395   11.2613   0.8125]
 [  0.2123   0.3335   7.2806  64.4071   0.9766]
 [  0.7576   0.7576  26.923  880.9532   0.999 ]]
rel w [0.2494 0.2494 0.2146 0.2146 0.0769] F q [-7.2225 -1.8921 -1.1279 -0.9274 -0.282 ]
c [0.076  0.0382 4.7081 7.282  0.25  ] w [0.0151 0.0076 1.0102 1.5627 0.25  ] k [ 0.0823 -0.7214  0.0397] rT [0.0011 0.004  0.0041] la [0.0001 0.9998 0.0001] F -1.7372 q [-0.004  -0.7254 -1.0039 -0.004 ] m [1. 1. 1. 1.]
c [ 0.0533  0.1215  0.3443 99.6025  0.625 ] w [ 0.0076  0.0303  0.0739 21.3741  0.125 ] k [ 0.0563 -0.1583  0.1383] rT [0.0045 0.0035 0.0016] la [0.0001 0.9998 0.0001] F -1.1723 q [-0.0035 -0.1619 -1.0034 -0.0035] m [1. 1. 1. 1.]
c [ 0.0382  0.3941 11.2587 11.2613  0.9062] w [0.0076 0.1212 2.4158 2.4166 0.0312] k [ 0.0397 -0.9248  0.6505] rT [0.0025 0.0215 0.0201] la [0.0001 0.9998 0.0001] F -2.0104 q [-0.0215 -0.9462 -1.0214 -0.0214] m [1. 1. 1. 1.]
c [0.076  0.1215 1.9689 3.0449 0.8125] w [0.0151 0.0303 0.4225 0.6534 0.0625] k [0.0823 0.1059 0.1383] rT [0.0023 0.0038 0.0038] la [0.1087 0.8912 0.0001] F -0.9072 q [ 0.0053 -0.018  -0.895  -0.0037] m [3.4945 1.1783 1.0046 1.464 ]
c [0.1215 0.0457 0.8233 4.7089 0.8125] w [0.0303 0.0151 0.1767 1.0105 0.0625] k [0.1383 0.1903 0.0479] rT [0.0032 0.0027 0.0027] la [0.1686 0.606  0.2254] F -0.6512 q [ 0.0205 -0.056  -0.8342  0.008 ] m [23.3012  3.7341  1.2461 14.8809]
c [ 0.0382  0.2123 11.2587  7.282   0.8125] w [0.0076 0.0606 2.4158 1.5627 0.0625] k [ 0.0397 -0.1154  0.2696] rT [0.0018 0.013  0.0128] la [0.0001 0.9998 0.0001] F -1.1674 q [-0.013  -0.1285 -1.0129 -0.013 ] m [1. 1. 1. 1.]
c [ 0.076   0.076   0.2226 41.6483  0.625 ] w [0.0151 0.0151 0.0478 8.9375 0.125 ] k [ 0.0823 -0.0188  0.0823] rT [0.0062 0.0021 0.0015] la [0.0001 0.9998 0.0001] F -1.0272 q [-0.0021 -0.021  -1.002  -0.0021] m [1. 1. 1. 1.]
c [0.0457 0.3941 1.2732 4.7089 0.9531] w [0.0151 0.1212 0.2732 1.0105 0.0156] k [ 0.0479 -0.1128  0.6505] rT [0.0053 0.0082 0.0065] la [0.0001 0.9998 0.0001] F -1.1453 q [-0.0081 -0.121  -1.0081 -0.0081] m [1. 1. 1. 1.]
LEV 28 mult 154 surv 2384 quantiles of c
[[  0.0325   0.0325   0.1962   1.1827   0.2188]
 [  0.0419   0.0419   0.4946   3.9236   0.5312]
 [  0.095    0.0987   1.395   11.2613   0.8438]
 [  0.1972   0.2275   4.8785  56.7462   0.9766]
 [  0.379    0.485   23.721  624.148    1.    ]]
rel w [0.0475 0.0765 0.0574 0.1086 0.0345] F q [-3.5997 -1.1648 -0.9942 -0.7691 -0.2574]
c [0.0722 0.2502 1.4707 7.9785 0.9062] w [0.0038 0.0076 0.0757 0.8662 0.0312] k [0.0779 0.0989 0.3337] rT [0.0037 0.006  0.0052] la [0.0871 0.9128 0.0001] F -0.9261 q [ 0.001  -0.0026 -0.9187 -0.0058] m [1.1516 1.0115 1.     1.0062]
c [ 0.1006  0.1139  2.6825 19.0808  0.9062] w [0.0019 0.0076 0.2912 2.0714 0.0312] k [0.1119 0.2148 0.1285] rT [0.0031 0.0082 0.0079] la [0.2018 0.7981 0.0001] F -0.7775 q [ 0.0154 -0.0375 -0.8054 -0.0072] m [12.1798  2.0816  1.0697  3.5341]
c [ 0.0495  0.1593  1.1218 34.7027  0.5312] w [0.0038 0.0076 0.1218 1.9918 0.0312] k [ 0.0521 -0.0751  0.1895] rT [0.0019 0.0029 0.0021] la [0.0001 0.9998 0.0001] F -1.0864 q [-0.0028 -0.078  -1.0028 -0.0028] m [1. 1. 1. 1.]
c [0.3032 0.0457 0.9021 5.1592 0.9971] w [0.0303 0.0151 0.0979 0.5601 0.001 ] k [0.4352 0.0394 0.0479] rT [0.0247 0.0227 0.0226] la [0.0001 0.639  0.3609] F -1.0480 q [-0.0226  0.0024 -1.0226 -0.0054] m [1.0068 1.2525 1.0002 1.0217]
c [0.1025 0.1139 1.7347 9.9218 0.7969] w [0.0038 0.0076 0.1883 1.0771 0.0156] k [0.1142 0.217  0.1285] rT [0.0024 0.004  0.0039] la [0.2204 0.7795 0.0001] F -0.6825 q [ 0.0215 -0.0549 -0.7833 -0.0037] m [19.2012  2.8052  1.1713  6.4793]
c [ 0.1025  0.0684  1.7347 12.3384  0.6406] w [0.0038 0.0076 0.1883 1.3395 0.0156] k [0.1142 0.187  0.0735] rT [0.0018 0.0031 0.003 ] la [0.193  0.7805 0.0265] F -0.7225 q [ 0.0192 -0.0499 -0.8098 -0.0009] m [17.9296  2.7186  1.1433  6.9087]
c [ 0.0836  0.1063  7.9769 41.
[... 2604 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:19:59

````
command:
cp work2/ch.py work2/ch_v1.py; python3 -I - <<'E'
s=open('work2/ch.py').read()
i=s.index("    y0=chart0(c[:,k],r);l,F,_=optla");j=s.index("    def sub(d,s)")
s=s[:i]+'''    def sub(d,s): return tuple([J(x.v[s],{a:b[s] for a,b in x.g.items()},{a:b[s] for a,b in x.h.items()}) for x in y] for y in d)
    k2=(hi[4,k]<1-1e-9)&(hi[0,k]<1-1e-9)&(hi[1,k]<1-1e-9);la=la.copy()
    # weights against the worst data on the box
    KH=np.stack([x.h[k] for x in K]);TL=np.stack([x.l[k] for x in T]);TL=np.where(np.isfinite(TL),TL,1e3)
    kk=k[k2];alive=np.ones(len(k),bool)
    if len(kk):
        dc,db=data(c[:,kk],w[:,kk],lo[:,kk],hi[:,kk],I(np.float64(r)),1)
        for e in range(3):
            a=sum(mag(db[0][e].g[a_])*w[a_,kk] for a_ in db[0][e].g);b=sum(mag(db[1][e].g[a_])*w[a_,kk] for a_ in db[1][e].g)
            KH[e,k2]=np.fmin(KH[e,k2],up(dc[0][e].v.h+a*(1+1e-14)));TL[e,k2]=np.fmax(TL[e,k2],dn(dc[1][e].v.l-b*(1+1e-14)))
    TL=np.maximum(TL,0.);lb,_,_=optla(KH,np.ones_like(KH),TL,la[:,k],NB)
    t=crude([I(x) for x in KH],[I(x) for x in TL],lb)<0;st['q']+=t.sum();pr[k[t]]=True
    d_=~t[k2];kk=kk[d_]
    if not len(kk): return pr,la,sd
    dc,db=sub(dc,d_),sub(db,d_)
    y0=chart0(c[:,kk],r);l,F,_=optla(y0[0],y0[1],y0[2],la[:,kk],6);la[:,kk]=l
'''+s[s.index("    t1,s1=first("):]
s=s.replace("first(w[:,kk],l[:,k2],dc,db)","first(w[:,kk],l,dc,db)").replace("def split(","NB=6\ndef split(")
open('work2/ch.py','w').write(s)
E
(for a in "eps=.2" "eps=0,W0=.02" "eps=0,W0=.02,seed=1" "eps=0,W0=.02,cap=8000" "eps=0,W0=.02,root=.4" "eps=0,W0=.02,root=.1" "eps=0,W0=.02,th=.3" "eps=1"; do timeout 60 python3 -I work2/ch.py "$a,tmax=40" 2>&1 & done; wait); timeout 30 python3 -I work2/stuck2.py | grep -v ^c

description:
Optimise weights against box worst case and re-estimate
````

### TOOL RESULT  2026-12-27T13:20:08

````
eps=0,W0=.02,root=.1,tmax=40 EST boxes 8.81e+03 cpu 1 s lev 28 left 0 {'crude': '0', 'q': '0', 'one': '0', 'try2': '8.8e+03', 'ok2': '8.8e+03', 'two': '4.4e+03'}
eps=0,W0=.02,root=.4,tmax=40 EST boxes 1.69e+05 cpu 14 s lev 37 left 0 {'crude': '1.4e+02', 'q': '1.9e+04', 'one': '7.8e+03', 'try2': '1.4e+05', 'ok2': '1.3e+05', 'two': '5.7e+04'}
eps=1,tmax=40 EST boxes 1.46e+05 cpu 7 s lev 35 left 0 {'crude': '6.5e+03', 'q': '6.6e+04', 'one': '3.7e+02', 'try2': '7e+04', 'ok2': '1.3e+04', 'two': '19'}
eps=.2,tmax=40 EST boxes 5.32e+05 cpu 27 s lev 38 left 0 {'crude': '8.6e+03', 'q': '2.1e+05', 'one': '2.9e+04', 'try2': '2.9e+05', 'ok2': '1.7e+05', 'two': '2.3e+04'}
eps=0,W0=.02,seed=1,tmax=40 EST boxes 9.25e+05 cpu 56 s lev 45 left 0 {'crude': '9.9e+03', 'q': '2.8e+05', 'one': '5.1e+04', 'try2': '5.8e+05', 'ok2': '4.3e+05', 'two': '1.2e+05'}
eps=0,W0=.02,th=.3,tmax=40 EST boxes 1.02e+06 cpu 60 s lev 44 left 0 {'crude': '1.1e+04', 'q': '3e+05', 'one': '5.5e+04', 'try2': '6.5e+05', 'ok2': '4.9e+05', 'two': '1.4e+05'}
eps=0,W0=.02,tmax=40 EST boxes 1.08e+06 cpu 68 s lev 48 left 0 {'crude': '1e+04', 'q': '3e+05', 'one': '5.8e+04', 'try2': '7.1e+05', 'ok2': '5.4e+05', 'two': '1.7e+05'}
eps=0,W0=.02,cap=8000,tmax=40 EST boxes 7.31e+05 cpu 37 s lev 39 left 0 {'crude': '9.5e+03', 'q': '2.5e+05', 'one': '3.7e+04', 'try2': '4.4e+05', 'ok2': '2.9e+05', 'two': '7.4e+04'}
Traceback (most recent call last):
  File "/WORK/PC-9010659/work2/stuck2.py", line 13, in <module>
    print('LEV',lev,'mult %.3g'%mult,'surv',k.sum(),'quantiles of c'); print(np.quantile(c,[0,.1,.5,.9,1],axis=1));print('rel w',np.median((H-L)/2/c,1),'F q',np.quantile(F,[0,.1,.5,.9,1]))
                                                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4556, in quantile
    return _quantile_unchecked(
           ^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4569, in _quantile_unchecked
    return _ureduce(a,
           ^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 3914, in _ureduce
    r = func(a, **kwargs)
        ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4744, in _quantile_ureduce_func
    result = _quantile(arr,
             ^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/lib/_function_base_impl.py", line 4866, in _quantile
    slices_having_nans = np.isnan(arr[-1, ...])
                                  ~~~^^^^^^^^^
IndexError: index -1 is out of bounds for axis 0 with size 0
LEV 20 mult 1.27 surv 2042 quantiles of c
[[  0.0382   0.0382   0.124    1.6958   0.375 ]
 [  0.0609   0.0457   0.5324   4.0554   0.625 ]
 [  0.1215   0.076    1.6957  11.2613   0.9062]
 [  0.3941   0.2123   7.2806  55.4697   0.9922]
 [  0.7576   0.7576  26.923  758.7076   0.999 ]]
rel w [0.2494 0.2494 0.2146 0.2146 0.0345] F q [    nan -1.6341 -1.0606 -0.6132     nan]
LEV 28 mult 5.66 surv 1457 quantiles of c
[[  0.0684   0.0382   0.4691   3.9236   0.7969]
 [  0.0987   0.0495   0.9021   5.1592   0.8594]
 [  0.1404   0.0684   1.395    9.9218   0.9453]
 [  0.2086   0.0987   2.5369  15.3436   0.9773]
 [  0.3335   0.2426   4.7081 168.7633   0.9998]]
rel w [0.0344 0.1106 0.1086 0.1086 0.0164] F q [-2.2862 -0.7606 -0.5273 -0.3709 -0.2574]
LEV 36 mult 5.66 surv 0 quantiles of c
````

### TOOL CALL Bash  2026-12-27T13:21:44

````
command:
date -u; python3 -I /TOOLS/list_issues.py PC-9010659 | tail -2
cat >> notes.md <<'E'
- 14:50 KEY: weights must be optimised against worst data on the box (KH,TL) for crude test. Then the WHOLE cover is ~1e6 boxes, ~60 s numpy (work2/ch.py, est()). Region +-40% rel round y*: 1.7e5.
- Root box: X,Z in [1/32.7,0.71] ((1-X)(1-Z)>2 sqrt(XZ)), rho in [1/32.7,32.7], kap in [1,1070], P in [0,1]. For boxes with P_hi=1 use 1-P^2+eps (lowers L, valid).
- Design: out/verify.py holds all rigorous code, reads cert/cover.npz (BFS codes: split dim 0-4, leaves 5 crude,6 first,7 second,8 local cube; la uint16, Lam float16). src/make_cover.py builds it.
- Lower side: at y* itself with half-space density all three slacks are (r*-r) tau M>0 for r<r*, so B=r* exactly, not attained.
- TODO rigor: moments() must use positive-term formulas (phi0 divided differences unstable if q0~q3); TL nan->0.
E
cat > work2/gengrad.py <<'E'
import sympy as sp,re
A,E,B,c=sp.symbols('A E B c',positive=True)
N=A**2*E**2*(A+E)+A*E*(A*A+A*E+E*E)*(B+c)+(A+E)*(A*A+E*E)*B*c
Q=(A+B)*(A+c)*(E+B)*(E+c);F=N/Q
# check F against divided differences
dd=A**4/((A-E)*(A+B)*(A+c))+E**4/((E-A)*(E+B)*(E+c));assert sp.simplify(F-dd)==0
v=[(A,1),(E,1),(B,-1),(c,-1)]
def code(p):
    s=str(sp.horner(p,wrt=[A,E,B,c]));s=re.sub(r'(\w)\*\*2',r'\1*\1',s);s=re.sub(r'(\w)\*\*3',r'\1*\1*\1',s);s=re.sub(r'(\w)\*\*4',r'\1*\1*\1*\1',s);assert '**' not in s and '-' not in s;return s
def emit(name,ds):
    print('def %s(A,E,B,c):\n    d=(A+B,A+c,B+E,E+c);o=[]'%name)
    for D in ds:
        n,de=sp.fraction(sp.factor(D));p=sp.Poly(sp.expand(n),A,E,B,c);assert min(p.coeffs())>0
        e=dict((str(a),b) for a,b in sp.factor_list(de)[1]);pw=[e.get(k,0) for k in('A + B','A + c','B + E','E + c')]
        assert sp.expand(de-(A+B)**pw[0]*(A+c)**pw[1]*(B+E)**pw[2]*(E+c)**pw[3])==0
        print('    o.append((%s,%s))'%(code(p.as_expr()),'*'.join('*'.join(['d[%d]'%k]*x) for k,x in enumerate(pw) if x)))
    print('    return o')
g=[sp.diff(F,a)*s for a,s in v]
emit('grad_nd',g)
emit('hess_nd',[sp.diff(g[i],v[j][0])*v[j][1] for i in range(4) for j in range(i,4)])
E
python3 -I work2/gengrad.py > work2/poly.py; wc work2/poly.py; head -7 work2/poly.py | cut -c1-200

description:
Check issues, save notes, generate gradient formulas
````

### TOOL RESULT  2026-12-27T13:21:46

````
Sun Dec 27 13:21:44 UTC 2026
0 issue(s) name PC-9010659
  20  484 3712 work2/poly.py
def grad_nd(A,E,B,c):
    d=(A+B,A+c,B+E,E+c);o=[]
    o.append((A*(A*(A*(A*(B*c + E*(B + E + c)) + B*(2*B*c + 2*c*c) + E*(B*(2*B + 4*c) + E*(2*B + 2*c) + 2*c*c)) + 3*B*B*c*c + E*(B*(4*B*c + 4*c*c) + E*(B*(B + 4*c) + c*c))) + E*(2*B*B*c*c + B*E*(2*B*c
    o.append((A*(A*(B*B*c*c + E*(B*(2*B*c + 2*c*c) + E*(B*(B + 4*c) + E*(2*B + E + 2*c) + c*c))) + E*(2*B*B*c*c + E*(B*(4*B*c + 4*c*c) + E*(B*(2*B + 4*c) + E*(B + c) + 2*c*c)))) + E*E*(3*B*B*c*c + E*(
    o.append((A*(A*(A*(B*B*c + E*(B*(B + 2*c) + E*(2*B + E + c))) + E*(B*B*c + E*(B*(B + 2*c) + E*(2*B + c)))) + E*E*(B*B*c + B*E*(B + 2*c))) + B*B*E*E*E*c,d[0]*d[0]*d[1]*d[2]*d[2]*d[3]))
    o.append((A*(A*(A*(B*c*c + E*(2*B*c + E*(B + E + 2*c) + c*c)) + E*(B*c*c + E*(2*B*c + E*(B + 2*c) + c*c))) + E*E*(B*c*c + E*(2*B*c + c*c))) + B*E*E*E*c*c,d[0]*d[1]*d[1]*d[2]*d[3]*d[3]))
    return o
````

### TOOL CALL Bash  2026-12-27T13:23:26

````
command:
mkdir -p out/src out/runs out/cert; cat > work2/v_head.py <<'E'
#!/usr/bin/env python3
"""Certificate check for the sharp centre-of-mass tolerance B(1000) of a monostable tetrahedron.

Run as  python3 -I verify.py  from inside this folder. Needs numpy and mpmath. One core, a few minutes.
The statements, the notation and the proofs are in proof.md. Section numbers below refer to that file.
Every number that enters the proof is an interval. Binary64 results are rounded outward with nextafter,
or carry an explicit error term. The high precision part uses the interval type of mpmath.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, time
from fractions import Fraction as Fr
import numpy as np
import mpmath
from mpmath import mp, iv

np.seterr(all="ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
R1 = 999.0                      # R-1 for the density cap R=1000


# ------------------------------------------------------------------ interval arithmetic (numpy arrays)
def up(x): return np.nextafter(x, np.inf)
def dn(x): return np.nextafter(x, -np.inf)


class I:
    """Arrays of closed intervals [l,h] with outward rounding."""
    __slots__ = ("l", "h")
    __array_ufunc__ = None

    def __init__(s, l, h=None):
        s.l = l; s.h = l if h is None else h
    def const(s, c): return I(np.float64(c))
    def ones(s): return I(np.ones_like(s.l))
    def __add__(a, b):
        if not isinstance(b, I): b = I(b)
        return I(dn(a.l + b.l), up(a.h + b.h))
    __radd__ = __add__
    def __neg__(a): return I(-a.h, -a.l)
    def __sub__(a, b):
        if not isinstance(b, I): b = I(b)
        return I(dn(a.l - b.h), up(a.h - b.l))
    def __rsub__(a, b): return (-a) + b
    def __mul__(a, b):
        if isinstance(b, I):
            if b is a: return a.sq()
            p = a.l * b.l; q = a.l * b.h; r = a.h * b.l; s = a.h * b.h
            return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, s))), up(np.maximum(np.maximum(p, q), np.maximum(r, s))))
        p = a.l * b; q = a.h * b
        return I(dn(np.minimum(p, q)), up(np.maximum(p, q)))
    __rmul__ = __mul__
    def sq(a):
        p = a.l * a.l; q = a.h * a.h
        lo = np.where((a.l <= 0) & (a.h >= 0), 0.0, dn(np.minimum(p, q)))
        return I(np.maximum(lo, 0.0), up(np.maximum(p, q)))
    def inv(a):                 # used for positive intervals only, a zero lower end gives the upper end inf
        return I(dn(1 / a.h), np.where(a.l > 0, up(1 / a.l), np.inf))
    def sqrt(a):                # a negative lower end is cut at 0, the caller knows that the true value is >= 0
        return I(np.maximum(dn(np.sqrt(np.maximum(a.l, 0.0))), 0.0), up(np.sqrt(np.maximum(a.h, 0.0))))
    def clip0(a): return I(np.maximum(a.l, 0.0), np.maximum(a.h, 0.0))
    def __getitem__(a, k): return I(a.l[k], a.h[k])


class V:
    """Scalar intervals of arbitrary precision (mpmath), same interface as I."""
    __slots__ = ("a",)
    def __init__(s, a): s.a = a if isinstance(a, iv.mpf) else iv.mpf(a)
    def const(s, c): return V(c)
    def ones(s): return V(1)
    @staticmethod
    def _c(b): return b.a if isinstance(b, V) else iv.mpf(b)
    def __add__(s, b): return V(s.a + V._c(b))
    __radd__ = __add__
    def __neg__(s): return V(-s.a)
    def __sub__(s, b): return V(s.a - V._c(b))
    def __rsub__(s, b): return V(V._c(b) - s.a)
    def __mul__(s, b): return V(s.a * V._c(b))
    __rmul__ = __mul__
    def __truediv__(s, b): return V(s.a / V._c(b))
    def sq(s): return V(s.a ** 2)
    def inv(s): return V(1 / s.a)
    def sqrt(s): return V(iv.sqrt(s.a))
    def clip0(s): return s
    @property
    def lo(s): return mp.mpf(s.a.a)
    @property
    def hi(s): return mp.mpf(s.a.b)


# ------------------------------------------------------------------ forward derivatives up to order 2
class J:
    """Value, gradient and Hessian entries of a function of the five shape variables. Missing entries are zero."""
    __slots__ = ("v", "g", "h")
    def __init__(s, v, g=None, h=None):
        s.v = v; s.g = g or {}; s.h = h or {}
    def __getitem__(s, k): return J(s.v[k], {a: b[k] for a, b in s.g.items()}, {a: b[k] for a, b in s.h.items()})


def _merge(x, y, neg):
    o = dict(x)
    for k, t in y.items():
        if neg: t = -t
        o[k] = o[k] + t if k in o else t
    return o
def jadd(a, b): 
    if not isinstance(b, J): return J(a.v + b, a.g, a.h)
    return J(a.v + b.v, _merge(a.g, b.g, 0), _merge(a.h, b.h, 0))
def jsub(a, b): return J(a.v - b.v, _merge(a.g, b.g, 1), _merge(a.h, b.h, 1))
def jneg(a): return J(-a.v, {k: -t for k, t in a.g.items()}, {k: -t for k, t in a.h.items()})
def jscale(a, c): return J(a.v * c, {k: t * c for k, t in a.g.items()}, {k: t * c for k, t in a.h.items()})
def _acc(o, k, t): o[k] = o[k] + t if k in o else t
def jmul(a, b, order):
    g = {}; h = {}
    for k, t in a.g.items(): _acc(g, k, t * b.v)
    for k, t in b.g.items(): _acc(g, k, t * a.v)
    if order > 1:
        for k, t in a.h.items(): _acc(h, k, t * b.v)
        for k, t in b.h.items(): _acc(h, k, t * a.v)
        for k, t in a.g.items():
            for l, s in b.g.items():
                x = t * s
                if k == l: x = x * 2.0
                _acc(h, (min(k, l), max(k, l)), x)
    return J(a.v * b.v, g, h)
def jfun(a, f, f1, f2, order):
    """chain rule for a scalar function with value f and derivatives f1, f2 at a"""
    g = {k: t * f1 for k, t in a.g.items()}; h = {}
    if order > 1:
        for k, t in a.h.items(): _acc(h, k, t * f1)
        ks = sorted(a.g)
        for i, k in enumerate(ks):
            for l in ks[i:]: _acc(h, (k, l), (a.g[k].sq() if k == l else a.g[k] * a.g[l]) * f2)
    return J(f, g, h)
def jsq(a, order): return jfun(a, a.v.sq(), a.v * 2.0, a.v.const(2.0), order)
def jinv(a, order):
    f = a.v.inv(); f2 = f.sq(); return jfun(a, f, -f2, f2 * f * 2.0, order)
def jsqrt(a, order):
    f = a.v.sqrt()
    if order == 0: return J(f)
    i = f.inv() * 0.5; return jfun(a, f, i, -(i * (a.v.inv() * 0.5)), order)


# ------------------------------------------------------------------ the shape chart (Section 3)
def chart(v, order, eps=None):
    """v = [X, Z, rho, kappa, P]. Returns k=(x,t,z) and tau=(tau_1,tau_2,tau_3) with derivatives.
    eps >= 0 replaces 1-P^2 by 1-P^2+eps in the length L. That lowers L, so it lowers every tau_e."""
    X, Z, q, k, P = [J(v[i], {i: v[i].ones()} if order else {}) for i in range(5)]
    M = lambda a, b: jmul(a, b, order)
    inv = lambda a: jinv(a, order); sqr = lambda a: jsq(a, order); rt = lambda a: jsqrt(a, order)
    X1 = jadd(jneg(X), 1.0); Z1 = jadd(jneg(Z), 1.0)
    x = jadd(inv(X1), -1.0); z = jadd(inv(Z1), -1.0)
    iq = inv(q); ik = inv(k); X2 = sqr(X); Z2 = sqr(Z); a2 = M(k, q); c2 = M(k, iq)
    den = jadd(jadd(iq, ik), M(X2, jadd(q, k)))
    num = jsub(jsub(jsub(jsub(M(P, M(X1, Z1)), M(Z, iq)), M(X, q)), M(M(k, X), Z)), ik)
    t = M(num, inv(den))
    Q = jadd(jneg(sqr(P)), 1.0)
    if eps is not None: Q = J(Q.v.clip0() + eps, Q.g, Q.h)
    L2 = jadd(M(M(k, jadd(jadd(q, iq), jscale(P, 2.0))), inv(Q)), 1.0)
    ia = inv(jadd(a2, 1.0)); ic = inv(jadd(c2, 1.0))
    w = jsub(jadd(Z2, M(jadd(jneg(Z2), 1.0), ic)), M(sqr(t), jadd(X2, M(jadd(jneg(X2), 1.0), ia))))
    if order == 0: w = J(w.v.clip0())
    return [x, t, z], [rt(M(L2, ia)), rt(M(L2, w)), rt(M(L2, ic))]


# ------------------------------------------------------------------ Phi, its gradient and its Hessian (Section 4)
# Knots (A,E,-B,-c) with A,E > 0 and B,c >= 0. Numerators and denominators have positive terms only.
def phi_nd(A, E, B, c):
    return (A*A*E*E*(A+E) + A*E*(A*A+A*E+E*E)*(B+c) + (A+E)*(A*A+E*E)*B*c, (A+B)*(A+c)*(E+B)*(E+c))
E
sed 's/^def hess_nd/\ndef hess_nd/' work2/poly.py > work2/v_poly.py
cat > work2/v_mid.py <<'E'


HIJ = [(0, 0), (0, 3), (0, 1), (0, 2), (3, 3), (3, 1), (3, 2), (1, 1), (1, 2), (2, 2)]   # index pairs of q for hess_nd
RE = 1e-13                      # relative error allowance, far above the rounding error of the positive formulas
TINY = 1e-280


def _sorted(q):
    """reduce to one or two positive knots with Phi(q)=sum q+Phi(-q), and sort in decreasing order"""
    cnt = (q > 0).sum(0); sg = np.where(cnt == 3, -1.0, 1.0); z = q * sg; o = np.argsort(-z, axis=0, kind="stable")
    return cnt, o, np.take_along_axis(z, o, 0)
def S_up(q):
    """upper bound for S(q) = sum q_i + 999 Phi(q), array of shape (4,n)"""
    cnt, _, z = _sorted(q); A = np.maximum(z[0], TINY); E = z[1]; B = -z[2]; c = -z[3]; s = q.sum(0)
    f1 = A * (A / (A - E)) * (A / (A + B)) * (A / (A + c))
    n, d = phi_nd(A, E, B, c)
    f = np.where(z[1] <= 0, f1, n / d) * (1 + RE) + TINY
    f = np.where(cnt == 0, 0.0, np.where(cnt == 4, s, np.where(cnt == 3, f + s, f)))
    return s + R1 * f + 1e-12 * abs(q).sum(0) + TINY
def moments(q):
    """lower and upper bounds for the moments m_i = 1 + 999 dPhi/dq_i"""
    cnt, o, z = _sorted(q); A = np.maximum(z[0], TINY); E = z[1]; B = -z[2]; c = -z[3]
    p = (A / (A - E)) * (A / (A + B)) * (A / (A + c))
    one = np.stack([p * (1 + (-E) / (A - E) + B / (A + B) + c / (A + c)), p * (A / (A - E)), p * (A / (A + B)), p * (A / (A + c))])
    two = np.stack([n / d for n, d in grad_nd(A, E, B, c)])
    g = np.empty_like(q); np.put_along_axis(g, o, np.where(z[1] <= 0, one, two), 0)
    g = np.where(cnt == 0, 0.0, np.where(cnt == 4, 1.0, np.where(cnt == 3, 1 - g, g)))
    return (1 + R1 * g) * (1 - 2 * RE) - 1e-10, (1 + R1 * g) * (1 + 2 * RE) + 1e-10


# ------------------------------------------------------------------ box tests (Section 6)
SLOT = (0, 1, 3)                # arrow e tips off face SLOT[e]


def qvec(K, T, la):
    """q = sum la_e (k_e u_i - u_j - r tau_e (1,1,1,1))"""
    t = la[0] * T[0] + la[1] * T[1] + la[2] * T[2]
    return [la[0] * K[0] - t, la[1] * K[1] - la[0] - t, -(la[1] + la[2]) - t, la[2] * K[2] - t]
def mag(x): return np.maximum(abs(x.l), abs(x.h))
def mr(x):
    m = (x.l + x.h) / 2; return m, np.maximum(x.h - m, m - x.l) * (1 + 1e-15) + 1e-300
def vals(y): return [x.v for x in y]
def lo_hi_q(q): return np.stack([x.l for x in q]), np.stack([x.h for x in q])
def bound_crude(Kh, Tl, la):
    """S at the componentwise largest q. Kh are upper bounds for k, Tl lower bounds for r tau"""
    return S_up(lo_hi_q(qvec([I(a) for a in Kh], [I(a) for a in Tl], [I(l) for l in la]))[1])
def halfwidth(lo, hi):
    c = (lo + hi) / 2; return c, np.maximum(up(hi - c), up(c - lo))
def rchart(v, r, order, eps=None):
    K, T = chart(v, order, eps); return K, [jscale(t, r) for t in T]
def boxes(lo, hi): return [I(lo[k], hi[k]) for k in range(5)]
def natural(lo, hi, r):
    """value bounds on the box, natural interval extension. Valid up to P=1"""
    eps = np.where(hi[4] >= 1, 2.0 ** -40, 0.0); K, T = rchart(boxes(lo, hi), r, 0, I(eps))
    Tl = np.stack([x.v.l for x in T]); return np.stack([x.v.h for x in K]), np.where(np.isfinite(Tl), np.maximum(Tl, 0.0), 0.0)
def meanvalue(w, dc, db):
    """value bounds from centre value and gradient range"""
    Kh = []; Tl = []
    for e in range(3):
        a = sum(mag(db[0][e].g[k]) * w[k] for k in db[0][e].g); b = sum(mag(db[1][e].g[k]) * w[k] for k in db[1][e].g)
        Kh.append(up(dc[0][e].v.h + a * (1 + 1e-14))); Tl.append(dn(dc[1][e].v.l - b * (1 + 1e-14)))
    return np.stack(Kh), np.stack(Tl)
def improved(lo, hi, w, r, dc, db):
    Kh, Tl = natural(lo, hi, r); a, b = meanvalue(w, dc, db)
    return np.fmin(Kh, a), np.maximum(np.fmax(Tl, b), 0.0)
def q_range(qc, qn, rad):
    a, b = lo_hi_q(qc); c, d = lo_hi_q(qn); rad = np.stack(rad) * (1 + 1e-14)
    return np.fmax(c, dn(a - rad)), np.fmin(d, up(b + rad))
def m_range(ql, qh):
    a = moments(ql)[0]; b = moments(qh)[1]; return [I(a[i], b[i]) for i in range(4)]


def bound_first(w, la, dc, db):
    """mean value form of S(q(y)) with fixed weights. Any sign pattern of q"""
    Kc, Tc = dc; Kb, Tb = db; n = w.shape[1]; lI = [I(l) for l in la]; z = I(np.zeros(n))
    qc = qvec(vals(Kc), vals(Tc), lI); F0 = S_up(lo_hi_q(qc)[1]); rad = [0.0] * 4; co = []
    for k in range(5):
        dK = [Kb[e].g[k] * la[e] if k in Kb[e].g else z for e in range(3)]
        t = sum([Tb[e].g[k] * la[e] for e in range(3) if k in Tb[e].g], z)
        for i, x in enumerate((dK[0] - t, dK[1] - t, -t, dK[2] - t)): rad[i] = rad[i] + mag(x) * w[k]
        co.append((dK, t))
    ql, qh = q_range(qc, qvec(vals(Kb), vals(Tb), lI), rad); m = m_range(ql, qh); M = m[0] + m[1] + m[2] + m[3]
    tot = F0; sc = np.zeros((5, n))
    for k in range(5):
        dK, t = co[k]; x = dK[0] * m[0] + dK[1] * m[1] + dK[2] * m[3] - t * M
        sc[k] = mag(x) * w[k]; tot = up(tot + sc[k] * (1 + 1e-14))
    return tot, sc


def q_jac(K, T, l, Lam):
    """dq_i/dy_k when the weights have slope Lam[e][k]. Result indexed [k][i]"""
    out = []; z = l[0] * 0.0
    for k in range(5):
        a = []; t = z
        for e in range(3):
            y = K[e].v * Lam[e][k]
            if k in K[e].g: y = y + l[e] * K[e].g[k]
            a.append(y); y = T[e].v * Lam[e][k]
            if k in T[e].g: y = y + l[e] * T[e].g[k]
            t = t + y
        out.append([a[0] - t, a[1] - Lam[0][k] - t, -((z + Lam[1][k]) + Lam[2][k]) - t, a[2] - t])
    return out


def hessian(Kb, Tb, lB, Lam, Jb, be, ql, qh):
    """midpoint and radius of an enclosure of the Hessian of F(y)=S(q(y,la(y))) on the box (Section 6.3).
    ok marks boxes where q has the signs (+,-,-,+) everywhere and the weights stay >= 0"""
    n = ql.shape[1]; z = I(np.zeros(n))
    ok = (ql[0] > 0) & (ql[3] > 0) & (qh[1] < 0) & (qh[2] < 0) & (lB[0].l >= 0) & (lB[1].l >= 0) & (lB[2].l >= 0)
    m = m_range(ql, qh); M = m[0] + m[1] + m[2] + m[3]; mi = [m[0], m[1], m[3]]; ge = []
    for e in range(3):
        row = []
        for k in range(5):
            x = z
            if k in Kb[e].g: x = x + Kb[e].g[k] * mi[e]
            if k in Tb[e].g: x = x - Tb[e].g[k] * M
            row.append(x)
        ge.append(row)
    Hm = np.zeros((n, 5, 5)); Hr = np.zeros((n, 5, 5))
    for k in range(5):
        for l in range(k, 5):
            x = z
            for e in range(3):
                y = z
                if (k, l) in Kb[e].h: y = y + Kb[e].h[(k, l)] * mi[e]
                if (k, l) in Tb[e].h: y = y - Tb[e].h[(k, l)] * M
                x = x + lB[e] * y + ge[e][l] * Lam[e][k] + ge[e][k] * Lam[e][l]
            a, b = mr(x); Hm[:, k, l] = Hm[:, l, k] = a; Hr[:, k, l] = Hr[:, l, k] = b
    ps = lambda x: np.maximum(x, 1e-300)
    LO = hess_nd(ps(ql[0]), ps(ql[3]), ps(-qh[1]), ps(-qh[2])); HI = hess_nd(ps(qh[0]), ps(qh[3]), ps(-ql[1]), ps(-ql[2]))
    Pm = np.zeros((n, 4, 4)); Pr = np.zeros((n, 4, 4)); Jm = np.zeros((n, 4, 5)); Jr = np.zeros((n, 4, 5))
    for (i, j), (n0, d0), (n1, d1) in zip(HIJ, LO, HI):
        a0 = R1 * n0 / d1 * (1 - RE); a1 = R1 * n1 / d0 * (1 + RE); a = (a0 + a1) / 2; b = np.maximum(a1 - a, a - a0) * (1 + 1e-14)
        Pm[:, i, j] = Pm[:, j, i] = a; Pr[:, i, j] = Pr[:, j, i] = b
    for k in range(5):          # Phi''(q) q = 0, so a multiple of q may be added to each column
        for i in range(4): Jm[:, i, k], Jr[:, i, k] = mr(Jb[k][i] + I(ql[i], qh[i]) * be[k])
    aJ = abs(Jm); aP = abs(Pm); T_ = lambda x: x.transpose(0, 2, 1)
    Ym = Pm @ Jm; Yr = (aP @ Jr + Pr @ (aJ + Jr)) + 2e-15 * (aP @ aJ)
    Zm = T_(Jm) @ Ym; Zr = T_(aJ) @ Yr + T_(Jr) @ (abs(Ym) + Yr) + 2e-15 * (T_(aJ) @ abs(Ym))
    Hr = (Hr + np.maximum(Zr, T_(Zr))) * (1 + 1e-13) + 1e-15 * (abs(Hm) + abs(Zm)); Hm = Hm + (Zm + T_(Zm)) / 2
    return Hm, Hr + 1e-15 * abs(Hm), ok


def scaled(Hm, Hr, w):
    """Hessian in the variables x=(y-c)/w. The radii are moved to the diagonal"""
    W = w.T; WW = W[:, :, None] * W[:, None, :]; Hs = Hm * WW; rs = (Hr * WW * (1 + 1e-14) + 1e-15 * abs(Hs)).sum(2) * (1 + 1e-14)
    ix = np.arange(5); H1 = Hs.copy(); H1[:, ix, ix] = up(Hs[:, ix, ix] + rs); return H1, Hs, rs
def ldl_sup(g, A):
    """g is a list of 5 intervals, A symmetric point matrices. Upper bound for sup_x g.x - x'Ax/2 = g'A^{-1}g/2.
    Returns inf unless interval LDL' proves A positive definite"""
    n = A.shape[0]; L = [[None] * 5 for _ in range(5)]; d = []; z = []; good = np.ones(n, bool); val = np.zeros(n)
    for j in range(5):
        x = I(A[:, j, j])
        for k in range(j): x = x - L[j][k].sq() * d[k]
        good &= x.l > 0; d.append(I(np.where(good, x.l, 1.0), np.where(good, x.h, 1.0))); v = d[j].inv()
        for i in range(j + 1, 5):
            y = I(A[:, i, j])
            for k in range(j): y = y - L[i][k] * L[j][k] * d[k]
            L[i][j] = y * v
        y = g[j]
        for k in range(j): y = y - L[j][k] * z[k]
        z.append(y); val = up(val + up(y.sq().h * v.h))
    return np.where(good, up(val * 0.5), np.inf)
def box_max(gm, gr, H, steps=8):
    """upper bound for max over |x_i|<=1 of g.x+x'Hx/2, g in gm+-gr, through a diagonal multiplier D>=0:
    the maximum is at most sum(D)/2 + sup_x g.x - x'(D-H)x/2. Any D is valid. The loop only looks for a good one"""
    n = gm.shape[0]; ix = np.arange(5); dg = H[:, ix, ix]; off = abs(H).sum(2) - abs(dg)
    D = np.maximum(dg + off + abs(gm), 0) + 1e-3 * (off + abs(gm) + 1e-12); best = np.full(n, np.inf); bD = D.copy()
    def val(D):
        A = -H; A[:, ix, ix] += D
        try: x = np.linalg.solve(A, gm[:, :, None])[:, :, 0]
        except np.linalg.LinAlgError: x = np.linalg.solve(A + 1e-9 * np.eye(5), gm[:, :, None])[:, :, 0]
        pd = np.linalg.eigvalsh(A)[:, 0] > 1e-9 * abs(A).max((1, 2))
        return np.where(pd, 0.5 * D.sum(1) + 0.5 * (gm * x).sum(1), np.inf), x
    v, _ = val(np.zeros_like(D)); b = v < best; best = np.where(b, v, best); bD[b] = 0
    cur, x = val(D); b = cur < best; best = np.where(b, cur, best); bD[b] = D[b]; st = np.ones(n)
    for _ in range(steps):
        D2 = np.maximum(D * np.clip(1 + st[:, None] * (abs(x) - 1), 0.2, 3), 0); v2, x2 = val(D2); k = v2 < cur
        D[k] = D2[k]; x[k] = x2[k]; cur = np.where(k, v2, cur); st = np.where(k, st, st * 0.4)
        b = cur < best; best = np.where(b, cur, best); bD[b] = D[b]
    D = bD * (1 + 1e-12); A = -H; A[:, ix, ix] = dn(dn(D - dg))
    g = [I(dn(gm[:, k] - gr[:, k]), up(gm[:, k] + gr[:, k])) for k in range(5)]
    return up(ldl_sup(g, A) + D.sum(1) * 0.5 * (1 + 1e-14))


def bound_second(w, la, Lam, dc, db):
    """second order Taylor bound of S(q(y,la(y))) with weights la+Lam(y-c). inf where it does not apply"""
    Kc, Tc = dc; Kb, Tb = db; n = w.shape[1]; lC = [I(l) for l in la]
    lar = [sum(abs(Lam[e, k]) * w[k] for k in range(5)) * (1 + 1e-14) for e in range(3)]
    lB = [I(dn(la[e] - lar[e]), up(la[e] + lar[e])) for e in range(3)]
    qc = qvec(vals(Kc), vals(Tc), lC); a, b = lo_hi_q(qc); F0 = S_up(b)
    Jc = q_jac(Kc, Tc, lC, Lam); Jb = q_jac(Kb, Tb, lB, Lam)
    ql, qh = q_range(qc, qvec(vals(Kb), vals(Tb), lB), [sum(mag(Jb[k][i]) * w[k] for k in range(5)) for i in range(4)])
    p = moments(a)[0]; q = moments(b)[1]; mc = [I(p[i], q[i]) for i in range(4)]
    G = [mc[0] * Jc[k][0] + mc[1] * Jc[k][1] + mc[2] * Jc[k][2] + mc[3] * Jc[k][3] for k in range(5)]
    be = [-sum(Jc[k][i].l / qc[i].l for i in range(4)) / 4 for k in range(5)]; be = [np.where(np.isfinite(x), x, 0.0) for x in be]
    Hm, Hr, ok = hessian(Kb, Tb, lB, Lam, Jb, be, ql, qh); H1, Hs, rs = scaled(Hm, Hr, w)
    gm = np.empty((n, 5)); gr = np.empty((n, 5))
    for k in range(5):
        a, b = mr(G[k]); gm[:, k] = a * w[k]; gr[:, k] = b * w[k] * (1 + 1e-14) + 1e-15 * abs(gm[:, k])
    fin = np.isfinite(H1).all((1, 2)) & np.isfinite(gm).all(1) & np.isfinite(gr).all(1) & ok
    H1[~fin] = -np.eye(5); gm[~fin] = 0; gr[~fin] = 0
    tot = np.where(fin, up(F0 + box_max(gm, gr, H1)), np.inf); ix = np.arange(5)
    score = abs(gm) + gr + rs + 0.5 * (abs(Hs).sum(2) - abs(Hs[:, ix, ix])) + 0.5 * np.maximum(Hs[:, ix, ix], 0)
    return tot, fin, score


# ------------------------------------------------------------------ the cover (Section 6.4)
ROOT_LO = np.array([1 / 32.7, 1 / 32.7, 1 / 32.7, 1.0, 0.0]); ROOT_HI = np.array([0.71, 0.71, 32.7, 1070.0, 1.0])
CRUDE, MVAL, FIRST, SECOND, CUBE = 5, 6, 7, 8, 9


def split_point(lo, hi, d):
    z = np.arange(len(d)); a = lo[d, z]; b = hi[d, z]; m = (a + b) / 2
    return np.where(((d == 2) | (d == 3)) & (b > 1.5 * a), np.sqrt(a * b), m)
def split(lo, hi, d):
    """children in the order all lower halves, then all upper halves. Both share the same cut, so they cover the parent"""
    z = np.arange(len(d)); m = split_point(lo, hi, d); a = hi.copy(); a[d, z] = m; b = lo.copy(); b[d, z] = m
    assert ((lo[d, z] < m) & (m < hi[d, z])).all()
    return np.concatenate([lo, b], 1), np.concatenate([a, hi], 1)
def weights(q):
    """stored integers to weights: la_1=q0/2^15, la_3=q1/2^15, la_2=1-la_1-la_3, exact in binary64"""
    a = q[0].astype(float) / 32768; b = q[1].astype(float) / 32768; return np.stack([a, 1 - a - b, b])
def slopes(s):
    """stored half precision slopes for la_1 and la_3. The slope of la_2 is minus their sum"""
    s = s.astype(float); return np.stack([s[0], -(s[0] + s[1]), s[1]])
def leaf_bound(kind, lo, hi, la, Lam, r):
    """upper bound for max over the box of min over weights of S(q). The box is excluded when it is negative"""
    if (la < 0).any(): return np.full(lo.shape[1], np.inf)
    if kind == CRUDE:
        Kh, Tl = natural(lo, hi, r); return bound_crude(Kh, Tl, la)
    c, w = halfwidth(lo, hi); rI = I(np.float64(r)); dc = rchart(boxes(c, c), rI, 1)
    if kind == MVAL:
        Kh, Tl = improved(lo, hi, w, r, dc, rchart(boxes(lo, hi), rI, 1)); return bound_crude(Kh, Tl, la)
    if kind == FIRST: return bound_first(w, la, dc, rchart(boxes(lo, hi), rI, 1))[0]
    return bound_second(w, la, Lam, dc, rchart(boxes(lo, hi), rI, 2))[0]
E
cat work2/v_head.py work2/v_poly.py work2/v_mid.py > out/verify.py; python3 -I -c "
import sys;sys.path.insert(0,'out');import verify"

description:
Write the rigorous core of the verification program
````

### TOOL RESULT  2026-12-27T13:23:26

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-27T13:24:11

````
command:
cat > out/src/make_cover.py <<'E'
#!/usr/bin/env python3
"""Search for the cover certificate. Not part of the proof: verify.py checks the result without this program.

Run as  python3 -I make_cover.py OUTPUT.npz [CUBE]  . Boxes are split breadth first. For each box the program looks for weights
(plain floating point, damped Newton on a convex function) and keeps them when a bound of verify.py is negative.
"""
import os, sys, time, importlib.util
from collections import Counter
import numpy as np
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py")
_s = importlib.util.spec_from_file_location("verify", _p); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
R1 = 999.0


def chart0(y, r):
    X, Z, q, k, P = y; t = (P*(1-X)*(1-Z) - Z/q - X*q - k*X*Z - 1/k) / (1/q + 1/k + X*X*(q+k))
    L2 = 1 + k*(q+1/q+2*P)/(1-P*P); a2 = k*q; c2 = k/q; w = (1+c2*Z*Z)/(1+c2) - t*t*(1+a2*X*X)/(1+a2)
    return np.stack([X/(1-X), t, Z/(1-Z)]), r*np.sqrt(np.maximum(L2*np.stack([1/(1+a2), np.maximum(w, 0), 1/(1+c2)]), 0))
def phi0(q):
    f = np.zeros(q.shape[1]); g = np.zeros_like(q); d = q[:, None] - q[None, :]; pos = q > 0
    for i in range(4):
        js = [j for j in range(4) if j != i]; e = [1/d[i, j] for j in js]; t = np.where(pos[i], q[i]**4*e[0]*e[1]*e[2], 0.0); f += t
        for j, x in zip(js, e): g[j] += np.where(pos[i], t*x, 0.0)
        g[i] += np.where(pos[i], t*(4/q[i]-e[0]-e[1]-e[2]), 0.0)
    return f, g
def F(K, T, la):
    t = (la*T).sum(0); q = np.stack([la[0]*K[0]-t, la[1]*K[1]-la[0]-t, -la[1]-la[2]-t, la[2]*K[2]-t]); f, g = phi0(q); m = 1+R1*g; M = m.sum(0)
    return q.sum(0)+R1*f, np.stack([K[0]*m[0]-m[1]-T[0]*M, K[1]*m[1]-m[2]-T[1]*M, K[2]*m[3]-m[2]-T[2]*M]), q
START = np.array([.27, .60, .13])
def optla(K, T, la, iters=6, FL=1e-4):
    """minimise F over the weight simplex (active set, damped Newton, difference Hessian)"""
    n = K.shape[1]; f, g, _ = F(K, T, la); u = START[:, None]*np.ones(n); f2, g2, _ = F(K, T, u); b = (f2 < f) | ~np.isfinite(f)
    la = np.where(b, u, la); f = np.where(b, f2, f); g = np.where(b, g2, g); act = np.arange(n)
    for _ in range(iters):
        if len(act) == 0: break
        k, t, l, gg, ff = K[:, act], T[:, act], la[:, act], g[:, act], f[act]; z = np.arange(len(act)); h = 1e-6
        c = l.argmax(0); i = (c+1) % 3; j = (c+2) % 3; r1 = gg[i, z]-gg[c, z]; r2 = gg[j, z]-gg[c, z]
        def at(ix): u = l.copy(); u[c, z] -= h; u[ix, z] += h; return F(k, t, u)[1]
        ga = at(i); gb = at(j)
        h0 = np.maximum((ga[i, z]-ga[c, z]-r1)/h, 0)*(1+1e-6)+1e-7; h1 = np.maximum((gb[j, z]-gb[c, z]-r2)/h, 0)*(1+1e-6)+1e-7
        o = ((ga[j, z]-ga[c, z]-r2)/h+(gb[i, z]-gb[c, z]-r1)/h)/2; mx = .999999*np.sqrt(h0*h1); o = np.clip(o, -mx, mx); de = h0*h1-o*o
        a1 = (l[i, z] <= FL*1.001) & (r1 > 0); a2 = (l[j, z] <= FL*1.001) & (r2 > 0)
        s0 = np.where(a1, 0, np.where(a2, -r1/h0, -(h1*r1-o*r2)/de)); s1 = np.where(a2, 0, np.where(a1, -r2/h1, -(h0*r2-o*r1)/de))
        done = np.maximum(abs(s0)/l[i, z], abs(s1)/l[j, z]) < 1e-7; a = np.ones(len(act)); imp = np.zeros(len(act), bool)
        for _ in range(8):
            if done.all(): break
            w = np.nonzero(~done)[0]; cc, ii, jj = c[w], i[w], j[w]; y = np.arange(len(w)); u = np.empty((3, len(w)))
            u[ii, y] = np.maximum(l[ii, w]+a[w]*s0[w], FL); u[jj, y] = np.maximum(l[jj, w]+a[w]*s1[w], FL); u[cc, y] = 1-u[ii, y]-u[jj, y]
            f2, g2, _ = F(k[:, w], t[:, w], np.maximum(u, 1e-9)); ok = (u[cc, y] >= FL) & (f2 < ff[w]); v = w[ok]
            l[:, v] = u[:, ok]; gg[:, v] = g2[:, ok]; ff[v] = f2[ok]; done[v] = True; imp[v] = True; a[w] *= .3
        la[:, act] = l; g[:, act] = gg; f[act] = ff; act = act[imp]
    return la
def slope(c, la, r):
    """slope of the best weights with respect to the shape (implicit function theorem, differences)"""
    n = c.shape[1]; h = 1e-6; dirs = [(0, 1), (2, 1)]
    def gl(la, y): g = F(y[0], y[1], la)[1]; return np.stack([g[a]-g[b] for a, b in dirs])
    y0 = chart0(c, r); H = np.empty((2, 2, n)); out = np.zeros((2, 5, n))
    for d, (a, b) in enumerate(dirs):
        e = np.minimum(h, la.min(0)/4); u = la.copy(); u[a] += e; u[b] -= e; v = la.copy(); v[a] -= e; v[b] += e; H[:, d] = (gl(u, y0)-gl(v, y0))/(2*e)
    o = (H[0, 1]+H[1, 0])/2; h0 = np.maximum(H[0, 0], 1e-12); h1 = np.maximum(H[1, 1], 1e-12); de = np.maximum(h0*h1-o*o, 1e-9*h0*h1)
    for k in range(5):
        e = h*c[k] if k < 4 else h*(1-c[4]); c1 = c.copy(); c1[k] += e; c2 = c.copy(); c2[k] -= e
        b = (gl(la, chart0(c1, r))-gl(la, chart0(c2, r)))/(2*e); out[0, k] = -(h1*b[0]-o*b[1])/de; out[1, k] = -(h0*b[1]-o*b[0])/de
    return np.nan_to_num(out, nan=0, posinf=0, neginf=0)
def qla(la):
    a = np.clip(np.round(la[0]*32768), 0, 32767); b = np.clip(np.round(la[2]*32768), 0, 32767); s = np.maximum(a+b-32768, 0); a -= np.minimum(s, a)
    return np.stack([a, b]).astype(np.uint16)
MARG = -1e-9
THETA = 0.5


def step(lo, hi, la, r, st):
    """returns code per box, stored weights, stored slopes, updated weights"""
    n = lo.shape[1]; c, w = V.halfwidth(lo, hi); rel = w/np.stack([c[0], c[1], c[2], c[3], 1-lo[4]]); code = np.argmax(rel, 0).astype(np.uint8)
    Q = qla(la); S = np.zeros((2, 5, n), np.float16); la = la.copy(); open_ = np.ones(n, bool); Kh, Tl = V.natural(lo, hi, r)
    def close(idx, kind, q=None): code[idx] = kind; open_[idx] = False; st[kind] += len(idx)
    for e in range(3):
        u = np.zeros((3, n)); u[e] = 1; k = np.nonzero(open_ & (V.bound_crude(Kh, Tl, u) < MARG))[0]; Q[:, k] = [[32768*(e == 0)], [32768*(e == 2)]]; close(k, V.CRUDE)
    k = np.nonzero(open_)[0]
    if not len(k): return code, Q, S, la
    lb = optla(Kh[:, k], Tl[:, k], la[:, k]); qb = qla(lb); g = V.bound_crude(Kh[:, k], Tl[:, k], V.weights(qb)) < MARG; Q[:, k[g]] = qb[:, g]; close(k[g], V.CRUDE); k = k[~g]; lb = lb[:, ~g]
    if not len(k): return code, Q, S, la
    rI = V.I(np.float64(r)); dc = V.rchart(V.boxes(c[:, k], c[:, k]), rI, 1); db = V.rchart(V.boxes(lo[:, k], hi[:, k]), rI, 1)
    a, b = V.improved(lo[:, k], hi[:, k], w[:, k], r, dc, db); lb = optla(a, b, lb); qb = qla(lb); g = V.bound_crude(a, b, V.weights(qb)) < MARG
    Q[:, k[g]] = qb[:, g]; close(k[g], V.MVAL); sub = lambda d, s: tuple([x[s] for x in y] for y in d); dc, db = sub(dc, ~g), sub(db, ~g); k = k[~g]
    if not len(k): return code, Q, S, la
    y0 = chart0(c[:, k], r); l = optla(y0[0], y0[1], la[:, k]); la[:, k] = l; qb = qla(l); lq = V.weights(qb); Q[:, k] = qb
    t, sc = V.bound_first(w[:, k], lq, dc, db); g = t < MARG; fi = np.isfinite(sc).all(0); code[k[fi]] = np.argmax(sc[:, fi], 0); close(k[g], V.FIRST)
    dc = sub(dc, ~g); lq = lq[:, ~g]; k = k[~g]
    if not len(k): return code, Q, S, la
    s = slope(c[:, k], lq, r)*THETA; full = np.stack([s[0], -(s[0]+s[1]), s[1]]); t = (abs(full)*w[None][:, :, k]).sum(1)
    s = np.clip(s*np.minimum(1, (0.95*lq/np.maximum(t, 1e-300)).min(0)), -6e4, 6e4).astype(np.float16); S[:, :, k] = s
    t, ok, sc = V.bound_second(w[:, k], lq, V.slopes(s), dc, V.rchart(V.boxes(lo[:, k], hi[:, k]), rI, 2)); g = t < MARG
    q = ok & ~g & np.isfinite(sc).all(1); code[k[q]] = np.argmax(sc[q], 1); st["ok2"] += int(ok.sum()); st["try2"] += len(k); close(k[g], V.SECOND)
    return code, Q, S, la


def run(r, lo, hi, cube=None, batch=8192, tmax=1e9, verbose=True):
    la = np.full((3, lo.shape[1]), 1/3); st = Counter(); C = []; QQ = []; SS = []; t0 = time.time(); lev = 0
    while lo.shape[1]:
        n = lo.shape[1]; code = np.empty(n, np.uint8); Q = np.zeros((2, n), np.uint16); S = np.zeros((2, 5, n), np.float16); nl = la.copy()
        inc = ((lo >= cube[0][:, None]) & (hi <= cube[1][:, None])).all(0) if cube is not None else np.zeros(n, bool); code[inc] = V.CUBE; todo = np.nonzero(~inc)[0]
        for i in range(0, len(todo), batch):
            k = todo[i:i+batch]; code[k], Q[:, k], S[:, :, k], nl[:, k] = step(lo[:, k], hi[:, k], la[:, k], r, st)
        C.append(code); QQ.append(Q[:, (code >= 5) & (code <= 8)]); SS.append(S[:, :, code == V.SECOND]); p = code < 5; lev += 1
        lo, hi = V.split(lo[:, p], hi[:, p], code[p].astype(int)) if p.any() else (lo[:, :0], hi[:, :0]); la = np.concatenate([nl[:, p]]*2, 1)
        if verbose and lev % 5 == 0: print(lev, n, "open", int(p.sum()), "%.0f s" % (time.time()-t0), flush=True)
        if time.time()-t0 > tmax: print("stopped, open", lo.shape[1]); return None
    print("boxes", sum(map(len, C)), "levels", lev, "leaves", {str(k): v for k, v in st.items()}, "%.0f s" % (time.time()-t0), flush=True)
    return dict(code=np.concatenate(C), sizes=np.array([len(x) for x in C]), weights=np.concatenate(QQ, 1), slopes=np.concatenate(SS, 2))
Y0 = np.array([0.14756923, 0.06561359, 1.42829728, 8.81273392, 0.95097339]); SC = np.array([Y0[0], Y0[1], Y0[2], Y0[3], 1-Y0[4]])
if __name__ == "__main__":
    W0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.01; r = 0.00049336069996607; cube = (Y0-W0*SC, Y0+W0*SC)
    if len(sys.argv) > 3: THETA = float(sys.argv[3])
    res = run(r, V.ROOT_LO[:, None].copy(), V.ROOT_HI[:, None].copy(), cube)
    if res: np.savez_compressed(sys.argv[1], cube=np.array(cube), r=np.array(r), **res); print("bytes", os.path.getsize(sys.argv[1]))
E
mkdir -p tmp; (for a in "0.01 0.5" "0.01 0.3" "0.01 0.7" "0.02 0.5"; do timeout 110 python3 -I out/src/make_cover.py tmp/c_${a// /_}.npz $a > tmp/c_${a// /_}.log 2>&1 & done; wait); tail -n 3 tmp/c_*.log

description:
Write the certificate generator and build covers with several settings in parallel
````

### TOOL RESULT  2026-12-27T13:25:11

````
==> tmp/c_0.01_0.3.log <==
55 132 open 48 47 s
boxes 835823 levels 59 leaves {'5': 94173, '6': 177762, '7': 45500, 'ok2': 377357, 'try2': 518352, '8': 100441} 47 s
bytes 3587157

==> tmp/c_0.01_0.5.log <==
55 60 open 12 49 s
boxes 863699 levels 58 leaves {'5': 95941, '6': 178285, '7': 43129, 'ok2': 395385, 'try2': 546327, '8': 114478} 49 s
bytes 3899234

==> tmp/c_0.01_0.7.log <==
55 50 open 6 59 s
boxes 1061067 levels 57 leaves {'5': 97343, '6': 212288, '7': 97619, 'ok2': 484788, 'try2': 653803, '8': 123270} 59 s
bytes 4462432

==> tmp/c_0.02_0.5.log <==
55 2 open 0 49 s
boxes 863405 levels 55 leaves {'5': 95941, '6': 178285, '7': 43129, 'ok2': 395053, 'try2': 545995, '8': 114293} 49 s
bytes 3896083
````

### TOOL CALL Bash  2026-12-27T13:25:47

````
command:
cat >> notes.md <<'E'
- 13:40 real time. out/verify.py core + out/src/make_cover.py work: whole cover closed rigorously at r=RLO in 47 s, 8.4e5 boxes, 3.6 MB (theta .3, cube .01). Next: v_tail (Krawczyk for 8x8 KKT in chart, local concavity in cube, lower design, controls).
E
cat > work2/v_tail.py <<'E'


# ------------------------------------------------------------------ the optimality system (Section 5), arbitrary precision
START = ["0.14756923", "0.06561359", "1.42829728", "8.81273392", "0.95097339", "0.2720", "0.6070", "0.49336070"]


def kkt(u, jac):
    """u=(X,Z,rho,kappa,P,la_1,la_2,1000 r). Values of the 8 equations and, if jac, their interval Jacobian"""
    y = u[:5]; la = [u[5], u[6], V(1) - u[5] - u[6]]; r = u[7] * V(Fr2(1, 1000)); K, T = chart(y, 2 if jac else 1); zero = V(0)
    q = qvec(vals(K), [t.v * r for t in T], la); m = [None] * 4
    nd = grad_nd(q[0], q[3], -q[1], -q[2])
    for i, (n, d) in zip((0, 3, 1, 2), nd): m[i] = n / d * 999 + 1
    M = m[0] + m[1] + m[2] + m[3]; mi = [m[0], m[1], m[3]]; mj = [m[1], m[2], m[2]]
    g = [K[e].v * mi[e] - mj[e] - T[e].v * r * M for e in range(3)]
    kg = lambda e, k: K[e].g.get(k, zero); tg = lambda e, k: T[e].g.get(k, zero)
    E = [sum((la[e] * (kg(e, k) * mi[e] - tg(e, k) * r * M) for e in range(3)), zero) for k in range(5)]
    if not jac: return g + E, q, m, la
    P2 = [[None] * 4 for _ in range(4)]
    for (i, j), (n, d) in zip(HIJ, hess_nd(q[0], q[3], -q[1], -q[2])): P2[i][j] = P2[j][i] = n / d * 999
    cons = [[K[0].v, V(-1), zero, zero], [zero, K[1].v, V(-1), zero], [zero, zero, V(-1), K[2].v]]
    cv = [[cons[e][i] - T[e].v * r for i in range(4)] for e in range(3)]; DQ = []
    for k in range(5):
        t = sum((la[e] * tg(e, k) for e in range(3)), zero) * r; b = [la[0] * kg(0, k), la[1] * kg(1, k), zero, la[2] * kg(2, k)]; DQ.append([x - t for x in b])
    for f in (0, 1): DQ.append([cv[f][i] - cv[2][i] for i in range(4)])
    tb = sum((la[e] * T[e].v for e in range(3)), zero); DQ.append([-tb] * 4); A = [[None] * 8 for _ in range(8)]
    for c in range(8):
        dm = [sum((P2[i][j] * DQ[c][j] for j in range(4)), zero) for i in range(4)]; dM = dm[0] + dm[1] + dm[2] + dm[3]
        di = [dm[0], dm[1], dm[3]]; dj = [dm[1], dm[2], dm[2]]
        for e in range(3):
            x = K[e].v * di[e] - dj[e] - T[e].v * r * dM
            if c < 5: x = x + kg(e, c) * mi[e] - tg(e, c) * r * M
            if c == 7: x = x - T[e].v * M
            A[e][c] = x
        for k in range(5):
            x = sum((la[e] * (kg(e, k) * di[e] - tg(e, k) * r * dM) for e in range(3)), zero); s = lambda e: kg(e, k) * mi[e] - tg(e, k) * r * M
            if c < 5:
                kl = (min(k, c), max(k, c)); x = x + sum((la[e] * (K[e].h.get(kl, zero) * mi[e] - T[e].h.get(kl, zero) * r * M) for e in range(3)), zero)
            elif c < 7: x = x + s(c - 5) - s(2)
            else: x = x - sum((la[e] * tg(e, k) for e in range(3)), zero) * M
            A[3 + k][c] = x
    for c in (7,):              # the last unknown is 1000 r
        for i in range(8): A[i][c] = A[i][c] * V(Fr2(1, 1000))
    return g + E, A
def Fr2(a, b): return iv.mpf(a) / b
def solve_kkt(dps=60, radius="1e-7"):
    """Newton for an approximate solution, then the Krawczyk test on a box of the given radius, then contraction.
    Returns the enclosure of the solution and the certified uniqueness radius"""
    mp.dps = iv.dps = dps; x = [mp.mpf(s) for s in START]
    def J_(u, j): return kkt([V(iv.mpf([a, b])) for a, b in u], j)
    mid = lambda v: (v.lo + v.hi) / 2
    for _ in range(40):
        g, A = J_([(a, a) for a in x], True); d = mp.lu_solve(mp.matrix([[mid(b) for b in row] for row in A]), mp.matrix([-mid(v) for v in g]))
        s = min([mp.mpf(1)] + [abs(a) / (10 * abs(b)) for a, b in zip(x, d) if b != 0]); x = [a + s * b for a, b in zip(x, d)]
        if max(abs(v) for v in d) < mp.mpf(10) ** (8 - dps): break
    rad = mp.mpf(radius); box = [(a - rad, a + rad) for a in x]; first = None
    for it in range(8):
        c = [(a + b) / 2 for a, b in box]; g = J_([(a, a) for a in c], False)[0]; A = J_(box, True)[1]
        Y = mp.matrix([[mid(b) for b in row] for row in A]) ** -1; new = []
        for i in range(8):
            s = V(c[i]) - sum((V(Y[i, j]) * g[j] for j in range(8)), V(0))
            for k in range(8):
                e = V(1 if i == k else 0) - sum((V(Y[i, j]) * A[j][k] for j in range(8)), V(0)); s = s + e * (V(iv.mpf(list(box[k]))) - c[k])
            new.append((s.lo, s.hi))
        inside = all(b[0] < n[0] and n[1] < b[1] for n, b in zip(new, box))
        if first is None:
            first = inside
            if not inside: return None, rad, x
        elif not inside: break
        box = [(max(a, n[0]), min(b, n[1])) for n, (a, b) in zip(new, box)]
    return box, rad, x


def f_out(a, b):
    """binary64 interval that contains [a,b]"""
    l = float(a); h = float(b)
    while mp.mpf(l) > a: l = float(np.nextafter(l, -np.inf))
    while mp.mpf(h) < b: h = float(np.nextafter(h, np.inf))
    return l, h


# ------------------------------------------------------------------ claim 3: strict concavity near the optimum (Section 6.5)
def local_check(box, cube, Lam, parts, r=None):
    """F(y)=S(q(y,la*+Lam(y-y*),r*)) has a negative definite Hessian on the whole cube"""
    lo, hi = cube; e = [lo[k] + (hi[k] - lo[k]) * np.arange(parts + 1) / parts for k in range(5)]
    for k in range(5): e[k][0] = lo[k]; e[k][-1] = hi[k]
    G = np.stack(np.meshgrid(*[np.arange(parts)] * 5, indexing="ij")).reshape(5, -1); good = 0
    ys = [I(*map(np.float64, f_out(*box[k]))) for k in range(5)]; ls = [V(iv.mpf(list(box[5]))), V(iv.mpf(list(box[6])))]; ls.append(V(1) - ls[0] - ls[1])
    ls = [I(*map(np.float64, f_out(v.lo, v.hi))) for v in ls]; b7 = V(iv.mpf(list(box[7]))) * V(Fr2(1, 1000)); rI = I(*map(np.float64, f_out(b7.lo, b7.hi))) if r is None else r
    for s in range(0, G.shape[1], 4096):
        g = G[:, s:s + 4096]; L = np.stack([e[k][g[k]] for k in range(5)]); H = np.stack([e[k][g[k] + 1] for k in range(5)]); c, w = halfwidth(L, H)
        Kc, Tc = rchart(boxes(c, c), rI, 1); Kb, Tb = rchart(boxes(L, H), rI, 2)
        def wt(a, b): 
            out = []
            for f in range(3):
                x = ls[f]
                for k in range(5): x = x + (I(a[k], b[k]) - ys[k]) * Lam[f, k]
                out.append(x)
            return out
        lC = wt(c, c); lB = wt(L, H); qc = qvec(vals(Kc), vals(Tc), lC); Jb = q_jac(Kb, Tb, lB, Lam); Jc = q_jac(Kc, Tc, lC, Lam)
        ql, qh = q_range(qc, qvec(vals(Kb), vals(Tb), lB), [sum(mag(Jb[k][i]) * w[k] for k in range(5)) for i in range(4)])
        be = [-sum(Jc[k][i].l / qc[i].l for i in range(4)) / 4 for k in range(5)]
        Hm, Hr, ok = hessian(Kb, Tb, lB, Lam, Jb, be, ql, qh); H1 = scaled(Hm, Hr, w)[0]; fin = ok & np.isfinite(H1).all((1, 2)); H1[~fin] = np.eye(5)
        zero = I(np.zeros(len(fin))); good += int((fin & np.isfinite(ldl_sup([zero] * 5, -H1))).sum())
    return good, G.shape[1]


# ------------------------------------------------------------------ claim 4: the cover
def cover_check(path, r, limit=None, batch=8192):
    """walk through the tree, rebuild every box from the root, and test every leaf. Returns counts and the number of failures"""
    d = np.load(path, allow_pickle=False); code = d["code"]; sizes = d["sizes"]; W = d["weights"]; Sl = d["slopes"]; cube = d["cube"]
    lo = ROOT_LO[:, None].copy(); hi = ROOT_HI[:, None].copy(); a = iw = isl = 0; fail = 0; cnt = {k: 0 for k in range(5, 10)}; nodes = 0
    for n in sizes:
        assert n == lo.shape[1]; c = code[a:a + n]; assert len(c) == n and (c <= CUBE).all(); a += n; nodes += int(n)
        lv = (c >= CRUDE) & (c <= SECOND); q = np.zeros((2, n), np.uint16); q[:, lv] = W[:, iw:iw + lv.sum()]; iw += int(lv.sum())
        sc = c == SECOND; s = np.zeros((2, 5, n), np.float16); s[:, :, sc] = Sl[:, :, isl:isl + sc.sum()]; isl += int(sc.sum())
        k = c == CUBE; cnt[CUBE] += int(k.sum()); fail += int((~((lo[:, k] >= cube[0][:, None]) & (hi[:, k] <= cube[1][:, None])).all(0)).sum())
        for kind in (CRUDE, MVAL, FIRST, SECOND):
            ix = np.nonzero(c == kind)[0]; cnt[kind] += len(ix)
            if limit is not None: ix = ix[::max(1, len(ix) // limit)] if len(ix) else ix
            for i in range(0, len(ix), batch):
                j = ix[i:i + batch]; b = leaf_bound(kind, lo[:, j], hi[:, j], weights(q[:, j]), slopes(s[:, :, j]) if kind == SECOND else None, r); fail += int((~(b < 0)).sum())
        p = c < 5; lo, hi = split(lo[:, p], hi[:, p], c[p].astype(int)) if p.any() else (lo[:, :0], hi[:, :0])
    assert lo.shape[1] == 0 and a == len(code) and iw == W.shape[1] and isl == Sl.shape[2]
    return cnt, nodes, fail
E
cat work2/v_head.py work2/v_poly.py work2/v_mid.py work2/v_tail.py > out/verify.py
cat > work2/t6.py <<'E'
import sys,time;sys.path.insert(0,'out');sys.path.insert(0,'out/src')
import verify as v,numpy as np;from verify import mp
t=time.time();box,rad,x=v.solve_kkt()
print('time',time.time()-t,'ok',box is not None)
for a in x: print(mp.nstr(a,30))
if box: print('width',mp.nstr(max(b-a for a,b in box),5));print('r',mp.nstr(box[7][0]/1000,45));print('r',mp.nstr(box[7][1]/1000,45))
for R in ('1e-3','1e-4','1e-5','1e-6'): print(R,v.solve_kkt(radius=R)[0] is not None)
E
timeout 100 python3 -I work2/t6.py

description:
Write the optimality system, local and cover checks, then test the solver
````

### TOOL RESULT  2026-12-27T13:25:48

````
time 0.2026374340057373 ok True
0.147569229869852689361616356201
0.0656135899384101766308351487309
1.42829727561189335902141854469
8.81273392174810513559759788854
0.950973393476493620515179154034
0.221258397674605465883916048994
0.493600854836792915805814994737
0.493360699966073657959794058795
width 8.7122e-58
r 0.000493360699966073657959794058794716133691463364
r 0.000493360699966073657959794058794716133691463364
1e-3 False
1e-4 False
1e-5 False
1e-6 False
````

### TOOL CALL Bash  2026-12-27T13:25:56

````
command:
cat > work2/t7.py <<'E'
import sys,time,importlib.util;sys.path.insert(0,'out')
s=importlib.util.spec_from_file_location('mc','out/src/make_cover.py');mc=importlib.util.module_from_spec(s);s.loader.exec_module(mc);v=mc.V
import numpy as np
box,rad,x=v.solve_kkt();x=np.array([float(a) for a in x]);c=x[:5,None];la=np.array([[x[5]],[x[6]],[1-x[5]-x[6]]]);sl=mc.slope(c,la,x[7]/1000)
print(np.round(sl[:,:,0],4).tolist())
for W0 in (.005,.01):
  cube=(mc.Y0-W0*mc.SC,mc.Y0+W0*mc.SC)
  for th in (0,.3,.5,.7,1):
    L=sl[:,:,0]*th;Lam=np.stack([L[0],-(L[0]+L[1]),L[1]])
    print(W0,th,[(p,)+v.local_check(box,cube,Lam,p) for p in (1,2,4,6)],flush=True)
E
cat > work2/t8.py <<'E'
import sys,time;sys.path.insert(0,'out')
import verify as v
r=float(sys.argv[1]);lim=int(sys.argv[2]) or None;t=time.time();print(sys.argv[1:],v.cover_check('tmp/c_0.01_0.3.npz',r,lim),'%.0f s'%(time.time()-t))
E
(timeout 100 python3 -I work2/t7.py & for a in "0.00049336069996607 0" "0.00049336 0" "0.000493 0" "0.00048 0";do timeout 100 python3 -I work2/t8.py $a & done; wait)

description:
Test the concavity check and replay the certificate at several radii
````

### TOOL RESULT  2026-12-27T13:26:03

````
[[-1.8996, 1.5763, -0.0011, 0.0, 0.043], [-2.9113, -16.9863, 0.0465, 0.0012, 1.6227]]
0.005 0 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.005 0.3 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.005 0.5 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.005 0.7 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.005 1 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.01 0 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.01 0.3 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.01 0.5 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.01 0.7 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
0.01 1 [(1, 0, 1), (2, 0, 32), (4, 0, 1024), (6, 0, 7776)]
['0.00049336', '0'] ({5: 94173, 6: 177762, 7: 45500, 8: 100441, 9: 36}, 835823, 23) 7 s
['0.000493', '0'] ({5: 94173, 6: 177762, 7: 45500, 8: 100441, 9: 36}, 835823, 4124) 7 s
['0.00048', '0'] ({5: 94173, 6: 177762, 7: 45500, 8: 100441, 9: 36}, 835823, 77770) 7 s
['0.00049336069996607', '0'] ({5: 94173, 6: 177762, 7: 45500, 8: 100441, 9: 36}, 835823, 0) 7 s
````

## ASSISTANT  2026-12-27T13:26:07

The certificate replays in 7 s with zero failures, and it fails as it should at radii below r*. The concavity check doesn't pass yet, so I'm looking at the conditioning there.

### TOOL CALL Bash  2026-12-27T13:26:11

````
command:
cat > work2/t9.py <<'E'
import sys,importlib.util;sys.path.insert(0,'out')
s=importlib.util.spec_from_file_location('mc','out/src/make_cover.py');mc=importlib.util.module_from_spec(s);s.loader.exec_module(mc);v=mc.V
import numpy as np;np.set_printoptions(precision=4,linewidth=160)
box,rad,x=v.solve_kkt();x=np.array([float(a) for a in x]);c=x[:5,None];la=np.array([[x[5]],[x[6]],[1-x[5]-x[6]]]);sl=mc.slope(c,la,x[7]/1000)
sv=v.scaled
for th in (0,.5,1):
  L=sl[:,:,0]*th;Lam=np.stack([L[0],-(L[0]+L[1]),L[1]])
  for W0 in (1e-6,1e-4,1e-3):
    def sc(Hm,Hr,w):
        W=mc.SC;H=(Hm[0]*W[:,None]*W[None]);R=Hr[0]*W[:,None]*W[None];print(th,W0,'eig',np.linalg.eigvalsh(H),'rad',R.sum(1));
        if W0==1e-6: print(H)
        return sv(Hm,Hr,w)
    v.scaled=sc;v.local_check(box,(x[:5]-W0*mc.SC,x[:5]+W0*mc.SC),Lam,1)
E
python3 -I work2/t9.py

description:
Print the Hessian and its enclosure radius at the optimum
````

### TOOL RESULT  2026-12-27T13:26:11

````
0 1e-06 eig [-2.5111 -1.1291 -0.2209  0.6197  6.533 ] rad [9.5830e-04 4.8598e-04 2.2116e-04 8.6944e-05 7.7777e-05]
[[ 5.64    0.7259 -2.4168 -0.6254 -0.291 ]
 [ 0.7259  0.6998 -0.3274 -0.2871 -0.0905]
 [-2.4168 -0.3274 -1.7574 -0.0155  0.049 ]
 [-0.6254 -0.2871 -0.0155 -1.0825 -0.0195]
 [-0.291  -0.0905  0.049  -0.0195 -0.2083]]
0 0.0001 eig [-2.5111 -1.1291 -0.2209  0.6197  6.533 ] rad [0.096  0.0487 0.0222 0.0087 0.0078]
0 0.001 eig [-2.5114 -1.1292 -0.2209  0.62    6.5363] rad [0.9735 0.4932 0.2253 0.0885 0.0789]
0.5 1e-06 eig [-6.4335 -2.709  -1.0812 -0.2209  0.3226] rad [2.7899e-04 1.9067e-04 1.6319e-04 6.9157e-05 3.7524e-05]
[[-3.2282 -2.3324 -2.1248 -0.5681  0.1553]
 [-2.3324 -3.7906 -0.0409 -0.2399  0.2693]
 [-2.1248 -0.0409 -1.7771 -0.0189  0.0231]
 [-0.5681 -0.2399 -0.0189 -1.083  -0.024 ]
 [ 0.1553  0.2693  0.0231 -0.024  -0.2431]]
0.5 0.0001 eig [-6.4335 -2.709  -1.0812 -0.2209  0.3226] rad [0.028  0.0191 0.0163 0.0069 0.0038]
0.5 0.001 eig [-6.4336 -2.7091 -1.0813 -0.2209  0.3227] rad [0.2851 0.1952 0.1652 0.0699 0.0381]
1 1e-06 eig [-9.4805 -3.343  -1.097  -0.4521 -0.2204] rad [0.0022 0.002  0.0004 0.0001 0.0002]
[[-6.1843 -3.3519 -2.0275 -0.549   0.304 ]
 [-3.3519 -5.2874  0.0547 -0.2242  0.3893]
 [-2.0275  0.0547 -1.7836 -0.02    0.0145]
 [-0.549  -0.2242 -0.02   -1.0832 -0.0255]
 [ 0.304   0.3893  0.0145 -0.0255 -0.2547]]
1 0.0001 eig [-9.4805 -3.343  -1.097  -0.4521 -0.2204] rad [0.2238 0.2029 0.0396 0.0141 0.0195]
1 0.001 eig [-9.4782 -3.3428 -1.0972 -0.4518 -0.2205] rad [2.2933 2.0786 0.405  0.1436 0.2   ]
````

### TOOL CALL Bash  2026-12-27T13:26:23

````
command:
cat > work2/t7.py <<'E'
import sys,time,importlib.util;sys.path.insert(0,'out')
s=importlib.util.spec_from_file_location('mc','out/src/make_cover.py');mc=importlib.util.module_from_spec(s);s.loader.exec_module(mc);v=mc.V
import numpy as np
box,rad,x=v.solve_kkt();x=np.array([float(a) for a in x]);c=x[:5,None];la=np.array([[x[5]],[x[6]],[1-x[5]-x[6]]]);sl=mc.slope(c,la,x[7]/1000)
for W0 in (.0002,.0005,.001):
  cube=(mc.Y0-W0*mc.SC,mc.Y0+W0*mc.SC)
  for th in (.7,.8,.9,1):
    L=sl[:,:,0]*th;Lam=np.stack([L[0],-(L[0]+L[1]),L[1]])
    print(W0,th,[(p,)+v.local_check(box,cube,Lam,p) for p in (1,2,3,4,6)],flush=True)
E
(timeout 100 python3 -I work2/t7.py & for a in "0.0002 0.3" "0.0005 0.3" "0.0005 0.4" "0.001 0.3"; do timeout 110 python3 -I out/src/make_cover.py tmp/c_${a// /_}.npz $a > tmp/c_${a// /_}.log 2>&1 & done; wait); tail -n 2 tmp/c_0.000[25]*.log tmp/c_0.001*.log

description:
Find a cube size where both concavity and cover pass
````

### TOOL RESULT  2026-12-27T13:28:13

````
0.0002 0.7 [(1, 1, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.0002 0.8 [(1, 1, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.0002 0.9 [(1, 1, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.0002 1 [(1, 1, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.0005 0.7 [(1, 1, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.0005 0.8 [(1, 1, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.0005 0.9 [(1, 1, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.0005 1 [(1, 0, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.001 0.7 [(1, 0, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.001 0.8 [(1, 0, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.001 0.9 [(1, 0, 1), (2, 32, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
0.001 1 [(1, 0, 1), (2, 0, 32), (3, 243, 243), (4, 1024, 1024), (6, 7776, 7776)]
==> tmp/c_0.0002_0.3.log <==
95 12408 open 9521 50 s
100 133322 open 114277 68 s

==> tmp/c_0.0005_0.3.log <==
boxes 837179 levels 81 leaves {'5': 94173, '6': 177762, '7': 45500, 'ok2': 378730, 'try2': 519725, '8': 101136} 47 s
bytes 3596620

==> tmp/c_0.0005_0.4.log <==
boxes 834209 levels 81 leaves {'5': 94935, '6': 175027, '7': 40156, 'ok2': 378877, 'try2': 524082, '8': 106978} 47 s
bytes 3698976

==> tmp/c_0.001_0.3.log <==
boxes 836897 levels 75 leaves {'5': 94173, '6': 177762, '7': 45500, 'ok2': 378431, 'try2': 519426, '8': 100978} 47 s
bytes 3594823
````

### TOOL CALL Bash  2026-12-27T13:29:29

````
command:
cp tmp/c_0.001_0.3.npz out/cert/cover.npz
cat >> notes.md <<'E'
- 13:55. UPPER BOUND PROVED: cert/cover.npz (cube W0=.001, theta .3, 836897 boxes) 0 failures at RLO=0.00049336069996607; local concavity passes in cube with slope factor .8, 3^5 sub-boxes. r*=0.000493360699966073657959794058794716133691463364.
- Remaining: v_main (lower design from vertices, pattern II, enclosure tests, controls), write-up, final prior search.
E
cat > work2/v_main.py <<'E'


# ------------------------------------------------------------------ claims 2 and 3: exact rational geometry from vertices
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
def minus(a, b): return [x - y for x, y in zip(a, b)]
def gradients(v):
    """gradients of the barycentric coordinates from the four vertices"""
    g = []
    for i in range(4):
        a, b, c = [v[j] for j in range(4) if j != i]; n = cross(minus(b, a), minus(c, a)); s = dot(n, minus(v[i], a)); g.append([x / s for x in n])
    return g
def cut_moments(q, R):
    """moments 4E[rho lambda] for density R on q.lambda>0 and 1 elsewhere, q of signs (+,-,-,+).
    The heavy part is a wedge with vertices e0, e3 and the four crossing points. It is cut into three tetrahedra"""
    def cr(i, j):
        p = [Fr(0)] * 4; p[i] = -q[j] / (q[i] - q[j]); p[j] = q[i] / (q[i] - q[j]); return p
    e0 = [Fr(1), Fr(0), Fr(0), Fr(0)]; e3 = [Fr(0), Fr(0), Fr(0), Fr(1)]; a1, a2, b1, b2 = cr(0, 1), cr(0, 2), cr(3, 1), cr(3, 2); m = [Fr(1)] * 4
    def det(M):
        if len(M) == 1: return M[0][0]
        return sum((-1) ** j * M[0][j] * det([r[:j] + r[j+1:] for r in M[1:]]) for j in range(len(M)))
    for T in ([e0, a1, a2, e3], [a1, a2, e3, b1], [a2, e3, b1, b2]):
        vol = abs(det(T)); m = [m[i] + (R - 1) * vol * sum(p[i] for p in T) for i in range(4)]
    return m
def certify_design(v, q, r, R=1000):
    """exact test that the design works for radius r with stable face 2 and arrows 0->1, 1->2, 3->2. All comparisons are rational"""
    g = gradients(v); m = cut_moments(q, R); M = sum(m); p = [x / M for x in m]; D2 = max(dot(minus(a, b), minus(a, b)) for i, a in enumerate(v) for b in v[:i])
    if not all(x > 0 and x * x > r * r * D2 * dot(h, h) for x, h in zip(p, g)): return False
    for i, j in ((0, 1), (1, 2), (3, 2)):
        k = dot(g[i], g[j]) / dot(g[i], g[i]); s = k * p[i] - p[j]; w = [k * a - b for a, b in zip(g[i], g[j])]
        if not (s > 0 and s * s > r * r * D2 * dot(w, w)): return False
    return True
def shape_vertices(y):
    """vertices from chart values, in the arithmetic of the entries (mpf or V). Returns bx,by,cx,cy,cz as well"""
    X, Z, q, k, P = y; s = lambda x: mp.sqrt(x); a = s(k * q); c = s(k / q)
    b = [(1+X*a*a)/(1+a*a), (1-X)*a/(1+a*a), mp.mpf(0)]; cc = [-(1+Z*c*c)/(1+c*c), (1-Z)*c*P/(1+c*c), (1-Z)*c*s(1-P*P)/(1+c*c)]
    return b, cc
def dual_vertices(B, C):
    """v3=0 and v0,v1,v2 dual to g0=e-B, g1=B, g2=C. Exact for rational input"""
    g = [[1 - B[0], -B[1], -B[2]], B, C]; d = dot(g[0], cross(g[1], g[2])); z = 0 * B[0]
    return [[x / d for x in cross(g[1], g[2])], [x / d for x in cross(g[2], g[0])], [x / d for x in cross(g[0], g[1])], [z, z, z]]


def lower_check(box):
    """interval check at the solution of the system: the longest edge is v1v2, q has signs (+,-,-,+), weights positive, ball inside"""
    u = [V(iv.mpf(list(b))) for b in box]; r = u[7] * V(Fr2(1, 1000)); X, Z, rho, k, P = u[:5]; one = V(1)
    a = (k * rho).sqrt(); c = (k / rho).sqrt(); da = one / (a.sq() + 1); dc = one / (c.sq() + 1)
    B = [(X * a.sq() + 1) * da, (one - X) * a * da, V(0)]; C = [-((Z * c.sq() + 1) * dc), (one - Z) * c * P * dc, (one - Z) * c * (one - P.sq()).sqrt() * dc]
    g = [[one - B[0], -B[1], V(0)], B, C]; g.append([-(one + C[0]), -C[1], -C[2]]); D = V(0) + dot_(g[0], cross_(g[1], g[2])); w = [[x / D for x in cross_(g[1], g[2])], [x / D for x in cross_(g[2], g[0])], [x / D for x in cross_(g[0], g[1])], [V(0)] * 3]
    e2 = {(i, j): dot_([p - q for p, q in zip(w[i], w[j])], [p - q for p, q in zip(w[i], w[j])]) for i in range(4) for j in range(i)}
    ok = all((e2[(2, 1)] - v).lo > 0 for key, v in e2.items() if key != (2, 1)) and D.lo > 0
    _, q, m, la = kkt(u, False); M = m[0] + m[1] + m[2] + m[3]
    ok &= q[0].lo > 0 and q[3].lo > 0 and q[1].hi < 0 and q[2].hi < 0 and all(x.lo > 0 for x in la) and all(0 < b[0] for b in box) and box[4][1] < 1
    Lh = e2[(2, 1)].sqrt(); return ok and all((m[i] / M - r * Lh * dot_(g[i], g[i]).sqrt()).lo > 0 for i in range(4))
def dot_(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def cross_(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


# ------------------------------------------------------------------ tests of the enclosures and of the statement
def phi_exact(q, der=()):
    """divided differences with 60 digits. der lists up to two indices, handled by duplicated knots shifted by 1e-20"""
    if not der: return sum((q[i] ** 4 / mp.fprod(q[i] - q[j] for j in range(4) if j != i) for i in range(4) if q[i] > 0), mp.mpf(0))
    h = mp.mpf(10) ** -15; k = der[0]; a = list(q); b = list(q); a[k] += h; b[k] -= h; return (phi_exact(a, der[1:]) - phi_exact(b, der[1:])) / (2 * h)
def test_enclosures(rng, n=60):
    """random and extreme arguments against 60 digit values. Returns the number of violations"""
    mp.dps = 60; bad = 0; Q = []
    for t in range(4 * n):
        s = 10.0 ** rng.uniform(-6 if t % 4 else -14, 1, 4); sg = rng.choice([-1.0, 1.0], 4); Q.append(s * sg)
    Q = np.array(Q).T; Q[3, :20] = Q[0, :20] * (1 + 1e-13); Su = S_up(Q); ml, mh = moments(Q)
    for t in range(Q.shape[1]):
        q = [mp.mpf(x) for x in Q[:, t]]; S = sum(q) + 999 * phi_exact(q); bad += not (S <= Su[t] <= S + mp.mpf(1e-9) * sum(abs(x) for x in q))
        if t < 20: continue     # nearly equal knots: the difference quotient is not usable there
        h = min(abs(x) for x in q) * mp.mpf(10) ** -12
        for i in range(4):
            a = list(q); b = list(q); a[i] += h; b[i] -= h; m = 1 + 999 * (phi_exact(a) - phi_exact(b)) / (2 * h); bad += not (ml[i, t] - 1e-9 <= m <= mh[i, t] + 1e-9 and mh[i, t] - ml[i, t] < 1e-8)
    for t in range(n):          # Hessian of Phi, signs (+,-,-,+)
        q = [mp.mpf(x) for x in 10.0 ** rng.uniform(-2, 0, 4) * np.array([1, -1, -1, 1])]; hs = hess_nd(q[0], q[3], -q[1], -q[2])
        for (i, j), (a, b) in zip(HIJ, hs): e = phi_exact(q, (i, j)); bad += not abs(a / b - e) < mp.mpf(10) ** -15 * (1 + abs(e))
    lo = np.array([rng.uniform(.05, .3, n), rng.uniform(.04, .2, n), rng.uniform(.8, 2.5, n), rng.uniform(4, 20, n), rng.uniform(.5, .95, n)]); hi = lo * (1 + 10.0 ** rng.uniform(-9, -2, n))
    K, T = chart(boxes(lo, hi), 2); X = lo + (hi - lo) * rng.uniform(0, 1, lo.shape)
    def f(y):
        B, C = shape_vertices(y); g = [[1 - B[0], -B[1], 0], B, C, [-1 - C[0], -C[1], -C[2]]]; w = dual_vertices(B, C); d = minus(w[1], w[2]); L = mp.sqrt(dot(d, d)); out = []
        for i, j in ((0, 1), (1, 2), (3, 2)): c = cross(g[i], g[j]); out.append(dot(g[i], g[j]) / dot(g[i], g[i])); out.append(L * mp.sqrt(dot(c, c) / dot(g[i], g[i])))
        return out[0::2] + out[1::2]
    for t in range(n):
        y = [mp.mpf(x) for x in X[:, t]]; f0 = f(y); h = [x * mp.mpf(10) ** -15 for x in y]
        def sh(*a):
            z = list(y)
            for k, s in a: z[k] += s * h[k]
            return f(z)
        for o, j in enumerate(K + T):
            tol = mp.mpf(10) ** -12 * (1 + abs(f0[o])); bad += not (j.v.l[t] - tol <= f0[o] <= j.v.h[t] + tol)
        for k in range(5):
            fp, fm = sh((k, 1)), sh((k, -1)); l = int(rng.integers(0, 5)); a, b = min(k, l), max(k, l)
            if a == b: d2 = [(p - 2 * c + m) / h[a] ** 2 for p, c, m in zip(fp, f0, fm)]
            else: d2 = [(p - q - r + s) / (4 * h[a] * h[b]) for p, q, r, s in zip(sh((a, 1), (b, 1)), sh((a, 1), (b, -1)), sh((a, -1), (b, 1)), sh((a, -1), (b, -1)))]
            for o, j in enumerate(K + T):
                d1 = (fp[o] - fm[o]) / (2 * h[k]); z = I(np.zeros(n)); e = j.g.get(k, z); tol = mp.mpf(10) ** -10 * (1 + abs(d1)); bad += not (e.l[t] - tol <= d1 <= e.h[t] + tol)
                e = j.h.get((a, b), z); tol = mp.mpf(10) ** -10 * (1 + abs(d2[o])); bad += not (e.l[t] - tol <= d2[o] <= e.h[t] + tol)
    A = rng.normal(size=(n, 5, 5)); H = (A + A.transpose(0, 2, 1)) / 2; g = rng.normal(size=(n, 5)); b = box_max(g, np.zeros((n, 5)), H)
    x = rng.uniform(-1, 1, (4000, 5)); x[:2000] = np.sign(x[:2000]); val = x @ g.T + 0.5 * np.einsum("ti,nij,tj->tn", x, H, x); bad += int((val.max(0) > b).sum())
    return bad


def random_designs(rng, y, q, n=200000):
    """largest tolerated radius of random designs near and far from the optimum, straight from vertices, every root face and arrow choice"""
    s = 10.0 ** rng.uniform(-5, 0, n); Y = np.array(y)[:, None] * np.exp(s * rng.normal(size=(5, n)) * .3); Y[4] = 1 - (1 - y[4]) * np.exp(s * rng.normal(size=n) * .3)
    qq = np.array(q)[:, None] * np.exp(s * rng.normal(size=(4, n)) * .3); X, Z, rho, k, P = Y; ok = (X < 1) & (Z < 1) & (abs(P) < 1); a = np.sqrt(k*rho); c = np.sqrt(k/rho); z = 0 * a
    P = np.where(ok, P, 0.5); B = np.stack([(1+X*a*a)/(1+a*a), (1-X)*a/(1+a*a), z]); C = np.stack([-(1+Z*c*c)/(1+c*c), (1-Z)*c*P/(1+c*c), (1-Z)*c*np.sqrt(1-P*P)/(1+c*c)])
    G = np.stack([np.stack([1-B[0], -B[1], z]), B, C]); W = np.linalg.inv(G.transpose(2, 0, 1)); v = np.concatenate([W, np.zeros((n, 3, 1))], 2)
    e = v[:, :, :, None] - v[:, :, None, :]; D = np.sqrt((e ** 2).sum(1).max((1, 2))); g = np.concatenate([G, -G.sum(0)[None]]).transpose(2, 0, 1)
    ml, mh = moments(qq); m = (ml + mh) / 2; p = (m / m.sum(0)).T; gg = g @ g.transpose(0, 2, 1); nn = np.einsum("nii->ni", gg); kij = gg / nn[:, :, None]
    sl = kij * p[:, :, None] - p[:, None, :]; de = np.sqrt(np.maximum(nn[:, None, :] - gg ** 2 / nn[:, :, None], 1e-300)); rad = sl / de / D[:, None, None]
    rad[:, np.arange(4), np.arange(4)] = -1; arrow = rad.max(2); inner = (p / np.sqrt(nn) / D[:, None]).min(1)
    best = np.stack([np.minimum(np.delete(arrow, f, 1).min(1), inner) for f in range(4)]).max(0); return np.where(ok, best, -1)


RLO = 0.00049336069996607       # the cover is checked at this radius, which is below r*
def main():
    t0 = time.time(); res = {}; rng = np.random.default_rng(20261227); note = lambda s: print("   " + s + "  [%.0f s]" % (time.time() - t0), flush=True)
    path = os.path.join(HERE, "cert", "cover.npz"); print("python", sys.version.split()[0], "numpy", np.__version__, "mpmath", mpmath.__version__)
    bad = test_enclosures(rng); note("enclosure functions against 60 digit arithmetic: %d violations" % bad)
    box, rad, x = solve_kkt()
    ok = box is not None; res[1] = ok and bad == 0
    if not ok: print("CLAIM 1: FAIL"); return 1
    a, b = box[7][0] / 1000, box[7][1] / 1000; note("Krawczyk test holds with radius " + mp.nstr(rad, 3)); note("r* in [%s," % mp.nstr(a, 45)); note("      %s]" % mp.nstr(b, 45))
    names = ("X", "Z", "rho", "kappa", "P", "la_1", "la_2")
    for nme, bb in zip(names, box): print("      %-6s %s" % (nme, mp.nstr((bb[0] + bb[1]) / 2, 30)))
    res[1] &= mp.mpf("0.000493360699966073657959794058794716") < a and b < mp.mpf("0.000493360699966073657959794058794717")
    print("CLAIM 1: %s  the optimality system has exactly one solution in the box, r* = 0.000493360699966073657959794058794716..." % ("PASS" if res[1] else "FAIL"), flush=True)

    ok = lower_check(box); B, C = shape_vertices(x[:5]); f = lambda t: Fr(int(mp.nint(t * mp.mpf(10) ** 40)), 10 ** 40); v = dual_vertices([f(t) for t in B], [f(t) for t in C])
    q = [t.lo for t in kkt([V(t) for t in x], False)[1]]; q = [f(t / q[0]) for t in q]; rs = f(x[7] / 1000); step = Fr(1, 10 ** 30)
    w1 = certify_design(v, q, rs - step); w2 = certify_design(v, q, rs + step); note("limit shape: edges, signs, interior margin %s. Exact rational design: radius r*-1e-30 %s, radius r*+1e-30 %s" % (ok, w1, w2))
    res[2] = ok and w1 and not w2; print("CLAIM 2: %s  every r < r* is feasible" % ("PASS" if res[2] else "FAIL"), flush=True)

    s = Fr(1 - 16) + 999 * Fr(1, 81); n = 400000; g = rng.normal(size=(3, 3, n)) * 10.0 ** rng.uniform(-1, 1, (3, 1, n)); g3 = -g.sum(0); d = lambda a, b: (a * b).sum(0)
    ba = d(g[0], g[1]) / d(g[0], g[0]); cb = d(g[1], g[2]) / d(g[1], g[1]); dc = d(g[2], g3) / d(g[2], g[2]); k = (ba > 0) & (cb > 0) & (dc > 0); val = (ba * cb * (1 + dc))[k]
    res[3] = s < 0 and val.max() < 0.125 and k.sum() > 1000; note("chain pattern: S(1,0,-8,-8) = %s, largest (c+d)/a in %d random shapes %.4f < 1/8" % (s, k.sum(), val.max()))
    print("CLAIM 3: %s  the chain pattern 0->1->2->3 is impossible for density cap 1000" % ("PASS" if res[3] else "FAIL"), flush=True)

    cnt, nodes, fail = cover_check(path, RLO); note("cover: %d boxes, leaves %s, failures %d" % (nodes, cnt, fail))
    c1 = cover_check(path, 0.99 * RLO, limit=400)[2]; note("negative control: same certificate at 0.99 r*, %d sampled leaves fail" % c1)
    res[4] = fail == 0 and mp.mpf(RLO) < a and c1 > 0; print("CLAIM 4: %s  no shape outside the small cube tolerates radius %.17g < r*" % ("PASS" if res[4] else "FAIL", RLO), flush=True)

    cube = np.load(path, allow_pickle=False)["cube"]; ins = all(cube[0][k] < box[k][0] and box[k][1] < cube[1][k] for k in range(5))
    Lam = np.array(LAM_LOCAL); good, tot = local_check(box, cube, Lam, 3); bad2 = local_check(box, cube, -4 * Lam, 3)[0]
    res[5] = ins and good == tot and bad2 < tot; note("concavity on %d of %d sub-boxes, optimum inside the cube %s. Negative control with wrong slopes: %d" % (good, tot, ins, bad2))
    print("CLAIM 5: %s  inside the cube the bound is strictly concave with maximum 0 at the optimum, so r* fails there too" % ("PASS" if res[5] else "FAIL"), flush=True)

    rr = random_designs(rng, [float(t) for t in x[:5]], [float(t) for t in q]); m = rr.max(); note("random designs: %d of %d positive, largest radius %.12f" % ((rr > 0).sum(), len(rr), m))
    res[6] = all(res[k] for k in range(1, 6)) and b < mp.mpf(1) / 2000 and (rr > 0).sum() > 1000 and m <= float(b) * (1 + 1e-9)
    print("CLAIM 6: %s  B(1000) = r* < 1/2000, the supremum is not attained, and r = 1/2000 is not feasible" % ("PASS" if res[6] else "FAIL"))
    print("total time %.0f s" % (time.time() - t0)); return 0 if all(res.values()) else 1


# slopes of the weights used in claim 5, rows la_1, la_2, la_3. Any numbers are allowed, a good choice makes the Hessian definite
LAM_LOCAL = __LAM__


if __name__ == "__main__":
    sys.exit(main())
E
cat > work2/build.py <<'E'
import sys,importlib.util,numpy as np
s=importlib.util.spec_from_file_location('mc','out/src/make_cover.py');mc=importlib.util.module_from_spec(s);s.loader.exec_module(mc)
x=np.array([float(a) for a in mc.V.solve_kkt()[2]]);L=np.round(.8*mc.slope(x[:5,None],np.array([[x[5]],[x[6]],[1-x[5]-x[6]]]),x[7]/1000)[:,:,0],3)
Lam=[[float(a) for a in L[0]],[float(round(-a-b,3)) for a,b in zip(*L)],[float(a) for a in L[1]]];print(Lam)
open('out/verify.py','w').write(''.join(open('work2/'+f).read() for f in ('v_head.py','v_poly.py','v_mid.py','v_tail.py','v_main.py')).replace('__LAM__',repr(Lam)))
E
python3 -I work2/build.py && cd out && (time timeout 115 python3 -I verify.py); echo "exit $?"; cd ..

description:
Add the design, control and claim sections, then run the full verification
````

### TOOL RESULT  2026-12-27T13:29:38

````
[[-1.52, 1.261, -0.001, 0.0, 0.034], [3.849, 12.328, -0.036, -0.001, -1.332], [-2.329, -13.589, 0.037, 0.001, 1.298]]
python 3.12.9 numpy 2.3.4 mpmath 1.4.1
   enclosure functions against 60 digit arithmetic: 0 violations  [1 s]
   Krawczyk test holds with radius 1.0e-7  [1 s]
   r* in [0.000493360699966073657959794058794716133691463364,  [1 s]
         0.000493360699966073657959794058794716133691463364]  [1 s]
      X      0.147569229869852689361616356201
      Z      0.0656135899384101766308351487309
      rho    1.42829727561189335902141854469
      kappa  8.81273392174810513559759788854
      P      0.950973393476493620515179154034
      la_1   0.221258397674605465883916048994
      la_2   0.493600854836792915805814994737
CLAIM 1: PASS  the optimality system has exactly one solution in the box, r* = 0.000493360699966073657959794058794716...
   limit shape: edges, signs, interior margin True. Exact rational design: radius r*-1e-30 True, radius r*+1e-30 False  [1 s]
CLAIM 2: PASS  every r < r* is feasible
   chain pattern: S(1,0,-8,-8) = -8/3, largest (c+d)/a in 6124 random shapes 0.1228 < 1/8  [1 s]
CLAIM 3: PASS  the chain pattern 0->1->2->3 is impossible for density cap 1000
   cover: 836897 boxes, leaves {5: 94173, 6: 177762, 7: 45500, 8: 100978, 9: 36}, failures 0  [8 s]
   negative control: same certificate at 0.99 r*, 6162 sampled leaves fail  [9 s]
CLAIM 4: PASS  no shape outside the small cube tolerates radius 0.00049336069996607 < r*
   concavity on 243 of 243 sub-boxes, optimum inside the cube True. Negative control with wrong slopes: 0  [9 s]
CLAIM 5: PASS  inside the cube the bound is strictly concave with maximum 0 at the optimum, so r* fails there too
   random designs: 169179 of 200000 positive, largest radius 0.000493360602  [9 s]
CLAIM 6: PASS  B(1000) = r* < 1/2000, the supremum is not attained, and r = 1/2000 is not feasible
total time 9 s

real	0m9.226s
user	0m9.069s
sys	0m0.151s
exit 0
````

### TOOL CALL Bash  2026-12-27T13:30:33

````
command:
date -u
python3 -I - <<'E'
s=open('work2/v_mid.py').read()
s=s.replace("    return (1 + R1 * g) * (1 - 2 * RE) - 1e-10,","    g = np.where(np.isnan(q).any(0), np.nan, g)     # an undefined argument must never give a finite bound\n    return (1 + R1 * g) * (1 - 2 * RE) - 1e-10,")
open('work2/v_mid.py','w').write(s)
E
python3 -I work2/build.py >/dev/null
cat > work2/attack.py <<'E'
import sys;sys.path.insert(0,'out')
import verify as v,numpy as np,time
from verify import mp,Fr
rng=np.random.default_rng(5)
# 1 leaf bounds against direct sampling: for random leaves, S(q) at random points and actual margin by true geometry
d=np.load('out/cert/cover.npz');code=d['code'];W=d['weights'];Sl=d['slopes'];lo=v.ROOT_LO[:,None].copy();hi=v.ROOT_HI[:,None].copy();a=iw=isl=0;viol=0;tested=0;vol=0.;mxs=-9
for n in d['sizes']:
    c=code[a:a+n];a+=n;lv=(c>=5)&(c<=8);q=np.zeros((2,n),np.uint16);q[:,lv]=W[:,iw:iw+lv.sum()];iw+=lv.sum();sc=c==8;s=np.zeros((2,5,n));s[:,:,sc]=Sl[:,:,isl:isl+sc.sum()];isl+=sc.sum()
    vol+=float(np.prod((hi-lo)[:,c>=5],0).sum())
    for kind in (5,6,7,8):
        ix=np.nonzero(c==kind)[0]
        if len(ix)>300: ix=rng.choice(ix,300,replace=False)
        if not len(ix): continue
        b=v.leaf_bound(kind,lo[:,ix],hi[:,ix],v.weights(q[:,ix]),v.slopes(s[:,:,ix]) if kind==8 else None,v.RLO)
        cc,w=v.halfwidth(lo[:,ix],hi[:,ix])
        for rep in range(6):
            x=rng.uniform(-1,1,cc.shape);x=np.where(rng.random(cc.shape)<.4,np.sign(x),x);y=np.clip(cc+w*x,lo[:,ix],hi[:,ix]);y[4]=np.minimum(y[4],1-1e-12)
            la=v.weights(q[:,ix]);la=la+(np.einsum('ekn,kn->en',v.slopes(s[:,:,ix]),y-cc) if kind==8 else 0)
            K,T=v.rchart(v.boxes(y,y),v.I(np.float64(v.RLO)),0);S=v.S_up(v.lo_hi_q(v.qvec(v.vals(K),v.vals(T),[v.I(l) for l in la]))[1])
            viol+=int((S>b+1e-9).sum());tested+=len(ix);mxs=max(mxs,np.nanmax(S))
    p=c<5;lo,hi=v.split(lo[:,p],hi[:,p],c[p].astype(int)) if p.any() else (lo[:,:0],hi[:,:0])
print('sampled S above leaf bound',viol,'of',tested,'max S',mxs);print('leaf volume/root volume',vol/np.prod(v.ROOT_HI-v.ROOT_LO))
# 2 random shapes map into the root box
s=rng.normal(size=(3,3,2000000))*10.**rng.uniform(-1.5,1.5,(3,1,2000000));g=np.concatenate([s,-s.sum(0)[None]]);dt=lambda i,j:(g[i]*g[j]).sum(0)
k=[dt(0,1)/dt(0,0),dt(1,2)/dt(1,1),dt(3,2)/dt(3,3)];o=(k[0]>1/31.63)&(k[1]>0)&(k[2]>1/31.63);g=g[:,:,o];x,t,z=[q[o] for q in k]
e=g[0]+g[1];n=np.sqrt((e**2).sum(0));u=(g[0]*e).sum(0)/n;up_=np.sqrt((g[0]**2).sum(0)-u*u);wv=-(g[3]*e).sum(0)/n;wp=np.sqrt((g[3]**2).sum(0)-wv**2);aa=u/up_;c=wv/wp
P=-(((g[0]*-g[3]).sum(0))-u*wv)/(up_*wp);P=-P if False else P
y=np.stack([x/(1+x),z/(1+z),aa/c,aa*c,P]);print('shapes',o.sum(),'P range',P.min(),P.max(),'inside root',((y>v.ROOT_LO[:,None])&(y<v.ROOT_HI[:,None])).all(0).mean());print(y.min(1),y.max(1))
K,T=v.chart(v.boxes(y,y),0);print('t formula max err',abs(K[1].v.l-t).max())
# diameters: L<=D and tau
G=g.transpose(2,0,1);V=np.linalg.inv(G[:,:3]);ve=np.concatenate([V,np.zeros((len(V),3,1))],2);D=np.sqrt(((ve[:,:,:,None]-ve[:,:,None,:])**2).sum(1).max((1,2)));L=np.sqrt(((ve[:,:,1]-ve[:,:,2])**2).sum(1))
for f,(i,j) in enumerate(((0,1),(1,2),(3,2))): cr=np.linalg.norm(np.cross(G[:,i],G[:,j]),axis=1)*L/np.linalg.norm(G[:,i],axis=1);print('tau',f,abs(T[f].v.l/cr-1).max())
# limit shape
box,_,x=v.solve_kkt();B,C=v.shape_vertices(x[:5]);w=v.dual_vertices(B,C);el={(i,j):mp.sqrt(sum((p-q)**2 for p,q in zip(w[i],w[j]))) for i in range(4) for j in range(i)};m=el[(2,1)]
print({k:mp.nstr(e/m,15) for k,e in el.items()});print('B',[mp.nstr(t,15) for t in B],'C',[mp.nstr(t,15) for t in C]);r=v.kkt([v.V(t) for t in x],False);q=[t.lo for t in r[1]];print('q',[mp.nstr(t/q[0],15) for t in q],'m',[mp.nstr(t.lo,12) for t in r[2]]);M=sum(t.lo for t in r[2]);print('p',[mp.nstr(t.lo/M,12) for t in r[2]])
E
(timeout 100 python3 -I work2/attack.py > tmp/attack.log 2>&1 &
 (cd out && timeout 100 python3 -I verify.py > ../tmp/v2.log 2>&1; echo "exit $?" >> ../tmp/v2.log) &
 for i in 2612.06550 2304.06984 2506.19244; do timeout 100 python3 -I /TOOLS/list_citing.py $i --grep tetrahedr,monostable,toleran,robust > tmp/cit_$i.log 2>&1 & done
 timeout 60 python3 -I /TOOLS/list_issues.py PC-9010659 > tmp/iss.log 2>&1 &
 timeout 60 python3 -I /TOOLS/list_issues.py --comments 10659 > tmp/issc.log 2>&1 &
 for u in Tessera868/monostable-tetrahedron-density-contrast DelicateNorman/monostable-tetrahedra; do timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/$u/commits?per_page=5" > tmp/gh_$(dirname $u).json & done; wait)
cat tmp/attack.log; tail -4 tmp/v2.log; tail -n 8 tmp/cit_*.log | cut -c1-220; tail -3 tmp/iss.log tmp/issc.log | cut -c1-300
for f in tmp/gh_*.json; do python3 -I -c "
import json,sys
for c in json.load(open(sys.argv[1])): print(c['sha'][:10],c['commit']['author']['date'],c['commit']['message'][:80])" $f; done

description:
Attack the certificate, rerun the check, and repeat the prior-work checks in parallel
````

### TOOL CALL WebSearch  2026-12-27T13:30:34

````
query:
monostable tetrahedron center of mass tolerance bounded density ratio 1000 optimal robustness simplex upper bound

mode:
extended
````

### TOOL CALL WebSearch  2026-12-27T13:30:35

````
query:
doctoral thesis monostable tetrahedron weighted inhomogeneous loading zone Almádi Domokos static equilibria

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:30:36

````
query:
github.io OR zenodo monostable tetrahedron density contrast tolerance ball centroid sharp bound certificate 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:30:36

````
query:
centroid region of a simplex with density between two bounds, moment body half-space densities, bathtub principle, minimal density ratio prescribed center of mass convex body

mode:
standard
````

### TOOL RESULT  2026-12-27T13:32:09

````
Sun Dec 27 13:30:34 UTC 2026
sampled S above leaf bound 0 of 116262 max S -2.7079359458995933e-08
leaf volume/root volume 1.0000000000000004
shapes 2940 P range 0.19496685747822523 0.99999994569222 inside root 1.0
[0.0306626  0.0306508  0.0505084  1.52367204 0.19496686] [4.39634806e-01 4.29560167e-01 1.58631588e+01 6.15486505e+02
 9.99999946e-01]
t formula max err 3.1941116418465754e-13
tau 0 5.102613620522334e-08
tau 1 5.1026133762732684e-08
tau 2 5.1026133762732684e-08
{(1, 0): '0.75282515162394', (2, 0): '0.275068847104482', (2, 1): '1.0', (3, 0): '0.261879078122824', (3, 1): '0.501719271741638', (3, 2): '0.517654892338385'}
B ['0.210306992508156', '0.22258385489777', '0.0'] C ['-0.195930697477716', '0.307833459727043', '0.100112670718197']
q ['1.0', '-2.30922725199062', '-22.3506806445669', '0.477555332210967'] m ['47.0722876403', '7.9168037763', '1.99125910764', '32.9080354131']
p ['0.523674856873', '0.0880737115674', '0.022152573849', '0.36609885771']
   random designs: 169179 of 200000 positive, largest radius 0.000493360602  [9 s]
CLAIM 6: PASS  B(1000) = r* < 1/2000, the supremum is not attained, and r = 1/2000 is not feasible
total time 9 s
exit 0
==> tmp/cit_2304.06984.log <==
== public issues that name 2304.06984: 0
== papers that cite 2304.06984: 5, 2 with tetrahedr/monostable/toleran/robust
  2026-12-03  Building monostable Platonic solids  2612.06550
  2025-06-23  Building a monostable tetrahedron  2506.19244

==> tmp/cit_2506.19244.log <==
== public issues that name 2506.19244: 0
== papers that cite 2506.19244: FAILED, use a web search for the title instead

==> tmp/cit_2612.06550.log <==
== public issues that name 2612.06550: 0
== papers that cite 2612.06550: FAILED, use a web search for the title instead
tail: option used in invalid context -- 3
4b96eda114 2026-12-27T11:41:46Z Certify tetrahedral loading thresholds and a robust monostable design
275537a317 2026-12-24T10:36:47Z Add independently audited Type II density contrast infimum
d7bbc835ea 2026-12-24T01:15:08Z Add exact barycentric monostability characterization
6e42c53e5c 2026-12-24T01:07:06Z Publish certified density bracket and robust designs
````

### TOOL RESULT  2026-12-27T13:32:13

````
Web search results for query: "doctoral thesis monostable tetrahedron weighted inhomogeneous loading zone Almádi Domokos static equilibria"

Links: [{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2506.19244"},{"title":"Building a monostable tetrahedron","url":"https://arxiv.org/html/2506.19244v1"},{"title":"On Equilibria of Tetrahedra","url":"https://www.morph.bme.hu/?p=1625"},{"title":"Building a monostable tetrahedron","url":"https://arxiv.org/pdf/2506.19244"},{"title":"Back to Search","url":"https://searchworks.jioinstitute.edu.in/articles/edsarx__edsarx.2304.06984"},{"title":"G%C3%B6mb%C3%B6c","url":"https://en.wikipedia.org/wiki/G%C3%B6mb%C3%B6c"},{"title":"s00283 023 10294 2","url":"https://link.springer.com/article/10.1007/s00283-023-10294-2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2506.19244"},{"title":"Balancing polyhedra","url":"https://arxiv.org/pdf/1810.05382"},{"title":"on equilibria of tetrahedra 8236 1533152","url":"https://arxivlens.com/PaperView/ViewPdf/on-equilibria-of-tetrahedra-8236-1533152"}]

I didn't find a doctoral thesis matching that query. The results are research papers by the same group (Almádi, Dawson, Domokos), so they may be useful background.

- **Building a monostable tetrahedron (arXiv 2506.19244, June 2025):** The authors describe what they believe is the first working physical model of a monostable tetrahedron. They split the body into a heavy and a light material with a planar interface to move the center of mass into the loading zone. Their table lists four falling patterns and the volume of each loading zone, and the set of centers of mass leading to a given falling pattern is called its loading zone; this is always a tetrahedron.
- **On equilibria of tetrahedra (2023):** This paper studies how many stable and unstable equilibria tetrahedra have under different mass distributions. It shows that monostable tetrahedra exist with a suitably chosen density distribution. A companion Springer article shows that every monostable tetrahedron is biunstable, that is, that it has equilibria on exactly two vertices.
- **Background:** Wikipedia notes that in June 2025 Domokos and co-workers announced that a monostable inhomogeneous tetrahedron has been successfully implemented.

If you need the thesis itself, try university repositories such as the BME (Budapest University of Technology and Economics) thesis database or ProQuest Dissertations, searching under Almádi's name.


````

### TOOL RESULT  2026-12-27T13:32:13

````
Web search results for query: "github.io OR zenodo monostable tetrahedron density contrast tolerance ball centroid sharp bound certificate 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2506.19244"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2506.19244"},{"title":"[Literature Review] Building a monostable tetrahedron","url":"https://www.themoonlight.io/review/building-a-monostable-tetrahedron"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2103.12769"},{"title":"The smallest mono-unstable convex polyhedron with point masses has 8 faces and 11 vertices","url":"https://arxiv.org/pdf/2302.04252"},{"title":"A New Upper Bound for the Tur\\'an Density of the Tetrahedron","url":"https://arxiv.org/pdf/2609.27495"},{"title":"Building a monostable tetrahedron","url":"https://arxiv.org/pdf/2506.19244"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10508114"},{"title":"Building monostable Platonic solids","url":"https://arxiv.org/pdf/2612.06550"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2103.12769"}]

I ran one search. It found no github.io or Zenodo pages, and nothing about a "density contrast tolerance ball centroid sharp bound certificate" from 2026. The results are about monostable tetrahedra in general.

- **Physical model (2025):** Almádi, MacG. Dawson and Domokos describe what they believe is the first working monostable tetrahedron, in an arXiv note from June 2025. Initial computations showed that with the chosen planar interface, the model still appeared functional only if the heavy part's density exceeded the light part's by at least three orders of magnitude. The heavy core was tungsten carbide and the frame was carbon-fibre tubes (arXiv:2506.19244).
- **Background:** Conway and Guy (1966) conjectured that homogeneous tetrahedra cannot be monostable. Conway later showed theoretically that a suitably shaped nonhomogeneous tetrahedron could be stable on only one face.
- **Related work:** A December 2026 arXiv preprint, "Building monostable Platonic solids" (2612.06550), studies minimal density ratios for monostability of simplices and polytopes. I did not read its full content, so I can't confirm whether it contains the tolerance-ball or centroid bound you're asking about.

Nothing I found matches the specific sharp bound or certificate. A more targeted search, such as the author names or "monostable tetrahedron Zenodo", might surface a repository record.


````

### TOOL RESULT  2026-12-27T13:32:15

````
Web search results for query: "centroid region of a simplex with density between two bounds, moment body half-space densities, bathtub principle, minimal density ratio prescribed center of mass convex body"

Links: [{"title":"Approximations of convex bodies by measure-generated sets","url":"https://ar5iv.labs.arxiv.org/html/1706.07112"},{"title":"Lattice point inequalities for centered convex bodies","url":"https://arxiv.org/pdf/1505.06444"},{"title":"Lattice point inequalities for centered convex bodies","url":"https://ar5iv.arxiv.org/html/1505.06444"},{"title":"Stability results for the volume of random simplices","url":"https://arxiv.org/pdf/1005.5024"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2407.19177"},{"title":"simplices in the euclidean ball","url":"https://cambridge.org/core/services/aop-cambridge-core/content/view/DE65A193C3EE743DF0EA834A8405026E/S0008439500021561a.pdf/simplices-in-the-euclidean-ball.pdf"},{"title":"Simplex slicing: an asymptotically-sharp lower bound","url":"https://arxiv.org/pdf/2403.13224"},{"title":"Cube slicing from within","url":"https://arxiv.org/pdf/2612.16009"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10568671"},{"title":"The minimal volume of simplices containing a convex body","url":"https://arxiv.org/pdf/1707.03246"}]

The search didn't turn up a source on the specific question: densities on a simplex bounded between two constants, a bathtub-principle argument, or the minimal density ratio for a prescribed center of mass. The closest hits are about centroids of convex bodies and half-space splits.

- **Grünbaum-type results:** A 2024 survey collects results related to Grünbaum's inequality and the Busemann-Petty centroid inequality, describes classifications of convex bodies based on equilibrium points, and investigates the location and structure of equilibrium points. That is probably the best lead for half-space and center-of-mass constraints.
- **Simplex centroid facts:** One paper notes that the barycenter of a simplex is the average of its vertices. Another treats a d-simplex S with its centroid at the origin in a lattice-point bound.
- **Second moments:** A Canadian Mathematical Bulletin paper establishes inequalities for the second moment of a convex body under various assumptions on the position of K, including comparisons with the regular simplex.
- **Density-related work:** A 2024 arXiv paper on simplex slicing involves the density at 0 of a random variable built from simplex coordinates, which is tangential to your bounds question.

Suggested follow-up searches: "Grünbaum inequality half-space centroid," "bathtub principle Lebesgue measure density bounds," and "log-concave density center of mass ratio."


````

### TOOL RESULT  2026-12-27T13:32:16

````
Web search results for query: "monostable tetrahedron center of mass tolerance bounded density ratio 1000 optimal robustness simplex upper bound"

Links: [{"title":"[Newly posed problem] How much centre-of-mass error can a monostable tetrahedron tolerate at 1000:1 density contrast? · Issue #10659 · OpenRSI-Foundation/physics-commons","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/10659"},{"title":"Weighting Convex Bodies","url":"https://arxiv.org/pdf/2612.20133"},{"title":"G%C3%B6mb%C3%B6c","url":"https://en.wikipedia.org/wiki/G%C3%B6mb%C3%B6c"},{"title":"Building a monostable tetrahedron","url":"https://arxiv.org/pdf/2506.19244"},{"title":"[Literature Review] Building a monostable tetrahedron","url":"https://www.themoonlight.io/en/review/building-a-monostable-tetrahedron"},{"title":"Building a monostable tetrahedron · Pith Review","url":"https://pith.science/paper/2506.19244"},{"title":"Building monostable Platonic solids","url":"https://arxiv.org/pdf/2612.06550"},{"title":"Monostable Tetrahedron: Construction & Theory","url":"https://www.emergentmind.com/papers/2506.19244"},{"title":"Median (geometry)","url":"https://en.wikipedia.org/wiki/Median_(geometry)"}]

The search turned up no published answer to the bounded-density tolerance question, so the main lead is an unreviewed GitHub issue.

- **Open problem:** A GitHub issue asks how much center-of-mass error a monostable tetrahedron can tolerate at 1000:1 density contrast. Its authors say they certify B(1000) > 0.00049336 by a rational tetrahedron with one planar interface, but this is posted for review, not peer-reviewed. The same issue says they found no answer to the bounded-density tolerance question in existing literature.
- **Original construction:** The physical model in "Building a monostable tetrahedron" uses a planar interface between heavy and light materials. Its authors report that the model still appeared functional when the heavy part's density exceeded the light part's by at least three orders of magnitude. A secondary review notes that the paper reports no measured center-of-mass location and no margin to the loading-zone boundaries.
- **Minimal density ratio:** The "Building monostable Platonic solids" paper gives, for a desired center-of-mass location, a binary density distribution with a planar interface that achieves the smallest possible density ratio. It also provides an algorithm to compute that minimal ratio for any convex body. Its physical model has density ratio µ⋆= 2074.3.
- **Related weighting results:** "Weighting Convex Bodies" gives specific density ratios for moving the center of mass to particular points, such as a ratio of 601 for one example point. It also studies the minimal ratio needed to place the center of mass anywhere within a given region, such as a loading zone.

Overall, the minimal-density-ratio framework in the Platonic-solids and weighting papers looks like the right tool for the tolerance question, but I found no published bound on tolerance at 1000:1 contrast for the simplex. The GitHub figure of 0.00049336 would need independent verification.


````

### TOOL CALL Bash  2026-12-27T13:33:04

````
command:
date -u; ls -la --time-sort --time-style=+%H:%M work2 tmp out/cert out/verify.py 2>/dev/null | awk '{print $6,$7}' | head -60 | tr '\n' ' '; echo; cat tmp/issc.log | head -8 | cut -c1-300; cat tmp/iss.log | tail -n 2
python3 -I /TOOLS/read_paper.py 2612.06550 --grep "minimal density" | head -20 | cut -c1-400
python3 -I /TOOLS/read_paper.py 2612.20133 --grep "Theorem 2.5" | head -12 | cut -c1-500
python3 -I /TOOLS/read_paper.py 2304.06984 --grep "Theorem 1" | head -8 | cut -c1-400
sed -n 1,25p work/opt.py

description:
Collect timestamps, issue status and source quotes
````

### TOOL RESULT  2026-12-27T13:33:04

````
Sun Dec 27 13:33:04 UTC 2026

Schuture, 2026-12-27T11:47:04Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #10659
0 issue(s) name PC-9010659
   79: Constrained topology. We regard the simplest topology, i.e. we regard a simplex: can monostability be achieved computationally and physically? What is the corresponding minimal density ratio $\mu^{\star}$?
   83: Constrained topology + constrained metric shape. We regard polytopes, defined by the smallest amount of metric information and associated with the strictest symmetry condition, flag transitivity, and we ask: Can monostability be achieved either computationally or also physically? What is the corresp
  167: In the current project we computed numerically the minimal density ratio for two regular solids: the octahedron and the icosahedron as $\mu^{\star}_{octahedron}=4128$ and $\mu^{\star}_{icosahedron}=442$. In [ 2 ] it is shown that $\mu^{\star}_{dodecahedron}=36660$ can be obtained analytically. We fo
  152: ###### Theorem 2.5 .
  229: Suppose we wish to weight the unit square $[0,1]^{2}$ to bring the center of mass to the point $p=(\frac{1}{10},\frac{1}{10})$. Then, by symmetry and Theorem 2.5 , the weighted region must be the triangle with vertices $\{(0,0),(\frac{1}{5},0),(0,\frac{1}{5})\}$, which has area $\frac{1}{50}$. It ha
  241: In [ 1 ] , we assumed the results of Theorem 2.5 and Corollary 2.8 to obtain, for a point $\vec{p}$ at a distance $h$ inside the boundary of a unit sphere,
  302: It remains only to determine which root of ( 7 ) corresponds to the unique weight guaranteed by Theorem 2.5 . The ray
  378: We first note that we cannot use Corollary 2.8 as we did in Example 2.9 : $\mathcal{D}$ has a high degree of symmetry but the point $\vec{\ell}^{\;3}$ does not share it. By Theorem 2.5 , $\mathcal{W}$ must be a homogeneous polyhedron bounded by $\mbox{bdy}\;\mathcal{D}$ and a plane through $\vec{\el
   92: ###### Theorem 1 .
  295: By Theorem 1 , we may assume that $(\mathcal{T},O)$ has an obtuse path $A-B-C-D$ and equilibrium on either $\triangle DBC$ or $\triangle ACD$. As the dihedrals on $\overline{BC}$ and $\overline{CD}$ are obtuse, the dihedral on $\overline{BD}$ must be acute. However, by hypothesis, the other two dihe
  310: We can now prove a result analogous to Theorem 1 for mono-unstable tetrahedra, which does not appear to follow from that result via polar duality. Define an obtuse cycle to be a cycle of edges on a tetrahedron $A-B-C-D-A$ such that the face angles $\angle ABC$, $\angle BCD$, and $\angle CDA$ are all
  413: If a weighted tetrahedron $(\mathcal{T},O)$ is mono-unstable with an equilibrium on vertex $A$, then $A$ has no obtuse face angles. It follows that $(\mathcal{T},O^{\prime})$ has equilibrium on $A$ for all $O^{\prime}\in\inter\mathcal{T}$; and thus (in contrast to the situation in Theorem 1.3) $\mat
import sys,time,numpy as np
from scipy.optimize import minimize
R=1000.
ARR=[(0,1),(1,2),(3,2)]
PAIRS=[(i,j) for i in range(4) for j in range(i+1,4)]
def moments(q):            # q (...,4) complex ok
    d=q[...,:,None]-q[...,None,:]
    I=np.arange(4); d[...,I,I]=1
    pos=(q.real>0)
    T=np.where(pos,q**4/np.prod(d,-1),0)
    inv=1/d; inv[...,I,I]=0
    g=T*(4/q-inv.sum(-1))
    g=g+(T[...,:,None]*inv).sum(-2)   # i!=k term: T_i/(q_i-q_k)
    return 1+(R-1)*g
def cons(z):               # z (...,10): q4, bx,by, cx,cy,cz, r
    q=z[...,:4]; m=moments(q); p=m/m.sum(-1,keepdims=True)
    bx,by,cx,cy,cz,r=[z[...,k] for k in range(4,10)]
    o=np.zeros_like(bx)
    B=np.stack([bx,by,o],-1);U=np.stack([1-bx,-by,o],-1);C=np.stack([cx,cy,cz],-1);W=np.stack([-1-cx,-cy,-cz],-1)
    G=np.stack([U,B,C],-2); det=(U*np.cross(B,C)).sum(-1)[...,None]
    v=[np.cross(B,C)/det,np
[... 187 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:33:27

````
command:
sed -i 's/else 0.01; r = /else 0.001; r = /; s/^THETA = 0.5/THETA = 0.3/' out/src/make_cover.py
sed -i 's/OUTPUT.npz \[CUBE\]  \. /OUTPUT.npz [CUBE [THETA]]. CUBE is the relative half-width of the excluded cube (0.001), THETA scales the weight slopes (0.3). /' out/src/make_cover.py
sed '1i """Symbolic derivation of the gradient and Hessian formulas of Phi used in verify.py. Prints the two functions grad_nd and hess_nd.\nEach numerator is checked to have positive coefficients only, and Phi is checked against its divided difference form. Needs sympy."""' work2/gengrad.py > out/src/derive_formulas.py
sed '1i """Local search over shape, cut and radius from random starts (evidence only, not used in the proof). Arguments: seed, number of starts, output file."""' work/opt.py > out/src/local_search.py; tail -22 work/opt.py; cat runs/opt1.log
cat > out/src/stress_test.py <<'E'
#!/usr/bin/env python3
"""Extra tests of the certificate and of the chart. Not part of the proof. Run as  python3 -I stress_test.py  (about half a minute)."""
import os, sys, importlib.util
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); _s = importlib.util.spec_from_file_location("verify", os.path.join(HERE, "..", "verify.py"))
v = importlib.util.module_from_spec(_s); _s.loader.exec_module(v)


def leaves(rng):
    """sample leaves of every kind at every level, and compare S at random points of the box with the certified bound"""
    d = np.load(os.path.join(HERE, "..", "cert", "cover.npz")); code = d["code"]; W = d["weights"]; Sl = d["slopes"]
    lo = v.ROOT_LO[:, None].copy(); hi = v.ROOT_HI[:, None].copy(); a = iw = isl = viol = tested = 0; vol = 0.0; top = -np.inf
    for n in d["sizes"]:
        c = code[a:a+n]; a += n; lv = (c >= 5) & (c <= 8); q = np.zeros((2, n), np.uint16); q[:, lv] = W[:, iw:iw+lv.sum()]; iw += lv.sum()
        sc = c == 8; s = np.zeros((2, 5, n)); s[:, :, sc] = Sl[:, :, isl:isl+sc.sum()]; isl += sc.sum(); vol += float(np.prod((hi-lo)[:, c >= 5], 0).sum())
        for kind in (5, 6, 7, 8):
            ix = np.nonzero(c == kind)[0]
            if len(ix) > 300: ix = rng.choice(ix, 300, replace=False)
            if not len(ix): continue
            L, H = lo[:, ix], hi[:, ix]; la0 = v.weights(q[:, ix]); sl = v.slopes(s[:, :, ix]); b = v.leaf_bound(kind, L, H, la0, sl, v.RLO); m, w = v.halfwidth(L, H)
            for _ in range(6):
                x = rng.uniform(-1, 1, m.shape); x = np.where(rng.random(m.shape) < .4, np.sign(x), x); y = np.clip(m+w*x, L, H); y[4] = np.minimum(y[4], 1-1e-12)
                la = la0+(np.einsum("ekn,kn->en", sl, y-m) if kind == 8 else 0); K, T = v.rchart(v.boxes(y, y), v.I(np.float64(v.RLO)), 0)
                S = v.S_up(v.lo_hi_q(v.qvec(v.vals(K), v.vals(T), [v.I(l) for l in la]))[1]); viol += int((S > b+1e-9).sum()); tested += len(ix); top = max(top, np.nanmax(S))
        p = c < 5; lo, hi = v.split(lo[:, p], hi[:, p], c[p].astype(int)) if p.any() else (lo[:, :0], hi[:, :0])
    ratio = vol/np.prod(v.ROOT_HI-v.ROOT_LO); print("leaves: %d sampled values, %d above the certified bound, largest S %.3g, leaf volume / root volume %.15f" % (tested, viol, top, ratio))
    return viol == 0 and top < 0 and abs(ratio-1) < 1e-12


def shapes(rng, n=2000000):
    """random gradient triples with the inner root pattern: the chart must reproduce slopes and tau from the vertices, inside the root box"""
    s = rng.normal(size=(3, 3, n))*10.0**rng.uniform(-1.5, 1.5, (3, 1, n)); g = np.concatenate([s, -s.sum(0)[None]]); dt = lambda i, j: (g[i]*g[j]).sum(0)
    k = [dt(0, 1)/dt(0, 0), dt(1, 2)/dt(1, 1), dt(3, 2)/dt(3, 3)]; o = (k[0] > 1000**-.5) & (k[1] > 0) & (k[2] > 1000**-.5); g = g[:, :, o]; x, t, z = [q[o] for q in k]
    e = g[0]+g[1]; ln = np.sqrt((e**2).sum(0)); u = (g[0]*e).sum(0)/ln; pu = np.sqrt((g[0]**2).sum(0)-u*u); w = -(g[3]*e).sum(0)/ln; pw = np.sqrt((g[3]**2).sum(0)-w*w)
    a = u/pu; c = w/pw; P = ((g[0]*g[3]).sum(0)+u*w)/(pu*pw); y = np.stack([x/(1+x), z/(1+z), a/c, a*c, P]); inside = ((y > v.ROOT_LO[:, None]) & (y < v.ROOT_HI[:, None])).all(0)
    K, T = v.chart(v.boxes(y, y), 0); G = g.transpose(2, 0, 1); ve = np.concatenate([np.linalg.inv(G[:, :3]), np.zeros((G.shape[0], 3, 1))], 2)
    L = np.sqrt(((ve[:, :, 1]-ve[:, :, 2])**2).sum(1)); err = abs(K[1].v.l-t).max(); good = P < 1-1e-5
    for f, (i, j) in enumerate(((0, 1), (1, 2), (3, 2))): err = max(err, abs(T[f].v.l/(np.linalg.norm(np.cross(G[:, i], G[:, j]), axis=1)*L/np.linalg.norm(G[:, i], axis=1))-1)[good].max())
    print("shapes: %d random shapes, %d inside the root box, largest error of the chart formulas %.2g" % (o.sum(), inside.sum(), err)); return inside.all() and err < 1e-7


if __name__ == "__main__":
    r = np.random.default_rng(5); A = leaves(r); B = shapes(r); print("PASS" if A and B else "FAIL"); sys.exit(0 if A and B else 1)
E
(timeout 100 python3 -I out/src/make_cover.py tmp/regen.npz > out/runs/make_cover.log 2>&1 & timeout 100 python3 -I out/src/stress_test.py > out/runs/stress_test.log 2>&1 & timeout 100 python3 -I out/src/derive_formulas.py > tmp/df.txt 2>&1 & (cd out && timeout 100 python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") & wait)
tail -3 out/runs/*.log; diff <(sed 's/^def hess_nd/\ndef hess_nd/' tmp/df.txt) work2/v_poly.py && echo formulas same
python3 -I -c "
import numpy as np
a=np.load('tmp/regen.npz');b=np.load('out/cert/cover.npz');print({k:bool((a[k]==b[k]).all()) if a[k].shape==b[k].shape else (a[k].shape,b[k].shape) for k in a})"
grep -c PASS out/check_output.txt; du -sh out; ls out

description:
Add the extra tests, regenerate the certificate and produce the final check output
````

### TOOL RESULT  2026-12-27T13:34:15

````
return minimize(lambda z:-1e3*z[9],z0,jac=lambda z:e,constraints=c,method='SLSQP',options=dict(maxiter=it,ftol=1e-13))
def start(rng):
    while 1:
        q=np.exp(rng.uniform(-4,1,4))*np.array([1,rng.choice([-1,-1,1]),-1,rng.choice([1,1,1,-1])]); q/=np.linalg.norm(q)
        bx=rng.uniform(0,1);by=rng.uniform(0.02,.6);C=np.array([rng.uniform(-1,0.1),rng.uniform(-.2,.7),np.exp(rng.uniform(-5,0))])
        z=np.r_[q,bx,by,C,0]
        c=cons(z)
        if np.isfinite(c).all():
            z[9]=min(0,c.min()/1e3)-1e-6; return z
if __name__=='__main__':
    seed=int(sys.argv[1]);T=float(sys.argv[2]);rng=np.random.default_rng(seed);t=time.time();res=[];n=0
    np.seterr(all='ignore')
    while time.time()-t<T:
        n+=1
        try:s=solve(start(rng))
        except Exception as ex: continue
        z=s.x; z=z/1; 
        try:c=cons(z).min()/1e3
        except Exception: continue
        if np.isfinite(c): res.append((z[9]+min(c,0),*z))
    res=np.array(res);res=res[np.argsort(-res[:,0])];np.save(f'runs/opt{seed}.npy',res)
    print(seed,n,len(res),'pos',(res[:,0]>1e-7).sum(),'top',res[:6,0],flush=True)
1 2301 2301 pos 52 top [0.00049336 0.00049336 0.00049336 0.00049336 0.00049336 0.00049336]
verify exit 0
tail: option used in invalid context -- 3
formulas same
{'cube': True, 'r': True, 'code': True, 'sizes': True, 'weights': True, 'slopes': True}
6
3.8M	out
__pycache__
cert
check_output.txt
log.md
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-27T13:34:18

The certificate regenerates bit for bit, and `verify.py` exits 0 with 6 of 6 claims passing. Now I'm writing the proof and the other deliverables.

### TOOL CALL Bash  2026-12-27T13:35:51

````
command:
sed -i 's/Arguments: seed, number of starts, output file\./Arguments: seed, seconds, output file./' out/src/local_search.py; sed -i "s/np.save(f'runs\/opt{seed}.npy',res)/np.save(sys.argv[3],res)/" out/src/local_search.py
cat > out/proof.md <<'E'
# The sharp centre-of-mass tolerance of a monostable tetrahedron at density contrast 1000

## 0. Statement

**Setting.** $K\subset\mathbb R^3$ is a solid nondegenerate tetrahedron with diameter $D$ (its longest edge). The density $\rho$ is measurable with $1\le\rho\le1000$ almost everywhere, and $p$ is the centre of mass. A number $r\ge0$ is *feasible* if some $K$, $\rho$ and face $F$ have this property: every $q$ with $|q-p|\le rD$ lies strictly inside $K$, its projection onto the plane of $F$ lies in the relative interior of $F$, and its projection onto each other face plane lies outside that closed triangle. $B(1000)$ is the supremum of the feasible $r$.

**Theorem.** Let $r^*$ be the last coordinate (divided by 1000) of the unique solution of the system of eight equations (5.1), (5.2) in the box of Claim 1. Then

$$B(1000)=r^*=0.000493360699966073657959794058794716\ldots$$

1. Every $r<r^*$ is feasible.
2. $r^*$ is not feasible, so the supremum is not attained. In particular $r=1/2000$ is not feasible.
3. Up to similarity and relabelling there is exactly one shape whose own supremum of tolerated radii equals $r^*$. For every other shape that supremum is smaller. The limit shape has relative edge lengths (vertices $v_0,\dots,v_3$, stable face opposite $v_2$)

| edge | $v_1v_2$ | $v_0v_1$ | $v_2v_3$ | $v_1v_3$ | $v_0v_2$ | $v_0v_3$ |
|---|---|---|---|---|---|---|
| length / $D$ | 1 | 0.752825151624 | 0.517654892338 | 0.501719271742 | 0.275068847104 | 0.261879078123 |

   The density is 1000 where $\lambda_0-2.309227252\,\lambda_1-22.350680645\,\lambda_2+0.477555332\,\lambda_3>0$ and 1 elsewhere, in barycentric coordinates $\lambda_i$. (Table and cut are rounded to the digits shown.)

The proof reduces the question to an inequality on a five dimensional box (Sections 1 to 5). That inequality is proved by a finite certificate that `verify.py` checks with outward rounding (Sections 6 and 7).

**Claims checked by `verify.py`.**

- Claim 1. The system (5.1), (5.2) has exactly one solution in a box of half-width $10^{-7}$, and $r^*$ has the value above.
- Claim 2. Every $r<r^*$ is feasible (Section 5).
- Claim 3. The chain pattern of Section 2 is impossible for density cap 1000.
- Claim 4. No shape outside a small cube $Q$ around the limit shape tolerates the radius $0.00049336069996607<r^*$ (Section 6).
- Claim 5. No shape inside $Q$ tolerates $r^*$ (Section 6.5).
- Claim 6. The theorem, which follows from Claims 1 to 5 (Section 7).

## 1. Arrows

Let $v_0,\dots,v_3$ be the vertices, $\lambda_i$ the barycentric coordinates, $g_i=\nabla\lambda_i$, and call the face opposite $v_i$ face $i$. Then $\sum g_i=0$ and any three of the $g_i$ are linearly independent. Conversely, three independent vectors $g_0,g_1,g_2$ are the gradients of a tetrahedron with $v_3=0$ and $v_0,v_1,v_2$ the dual basis. Put $k_{ij}=g_i\cdot g_j/|g_i|^2$.

For $q$ in the interior of $K$ write $q_i=\lambda_i(q)>0$. The projection of $q$ onto the plane of face $i$ is $q-q_ig_i/|g_i|^2$, and its $j$-th coordinate is $q_j-k_{ij}q_i$. So the projection is outside the closed triangle $i$ exactly when $k_{ij}q_i>q_j$ for some $j\ne i$. We then write $i\to j$ at $q$. The projection is in the relative interior of face $i$ exactly when $k_{ij}q_i<q_j$ for all $j\ne i$.

**Lemma 1.** (a) If $i\to j$ at $q$, then $g_i\cdot g_j>0$ and $q_j/|g_j|<q_i/|g_i|$. (b) Let $h\ge0$. The arrow $i\to j$ holds at every point of the closed ball of radius $h$ around $p$ if and only if
$$k_{ij}p_i-p_j>h\,\frac{|g_i\times g_j|}{|g_i|}.$$

*Proof.* (a) $0<q_j<k_{ij}q_i$ gives $g_i\cdot g_j>0$, and by Cauchy's inequality $k_{ij}q_i\le|g_j|q_i/|g_i|$. (b) The function $q\mapsto k_{ij}q_i-q_j$ is affine with gradient $k_{ij}g_i-g_j$. Its minimum on the ball is $k_{ij}p_i-p_j-h|k_{ij}g_i-g_j|$. The vector $g_j-k_{ij}g_i$ is the component of $g_j$ orthogonal to $g_i$, so its length is $|g_i\times g_j|/|g_i|$. $\square$

## 2. Two patterns, and the chain is impossible

**Lemma 2.** Let $r$ be feasible with $K,\rho,F$. After a relabelling of the vertices, one of the following two sets of three arrows holds at every point of the ball of radius $rD$ around $p$:
$$\text{(I)}\quad 0\to1,\ 1\to2,\ 3\to2,\qquad\qquad \text{(II)}\quad 0\to1,\ 1\to2,\ 2\to3 .$$

*Proof.* Let $\Gamma$ be the graph on $\{0,1,2,3\}$ with an edge $ij$ when $g_i\cdot g_j>0$. It depends on the shape only.

*Degrees.* $\sum_{j\ne i}g_i\cdot g_j=-|g_i|^2<0$, so each vertex has degree at most 2.

*No four-cycle.* If $ij,jk,kl,li$ were edges, then $(g_i+g_k)\cdot(g_j+g_l)>0$. But $g_j+g_l=-(g_i+g_k)$, a contradiction.

Fix a point $q$ of the ball. Each of the three faces $i\ne F$ has an arrow $i\to j$ at $q$, and by Lemma 1(a) it runs along an edge of $\Gamma$ and strictly decreases $q_i/|g_i|$. Two arrows cannot use the same edge in opposite directions, so $\Gamma$ has at least three edges. A graph on four vertices with at least three edges, degrees at most 2 and no four-cycle is a path or a triangle plus an isolated vertex. In the second case the isolated vertex has no arrow, so it is $F$. Then the three arrows map the triangle to itself, and following them gives a cycle with strictly decreasing values, which is impossible. So $\Gamma$ is a path with three edges, and each edge carries exactly one of the three arrows. Following arrows must end at $F$. So every edge points towards $F$. The arrows are therefore determined by $\Gamma$ and $F$, and they are the same at every $q$ of the ball. Label the path $0,1,2,3$ in order. If $F$ is an inner vertex we may take $F=2$, which is (I). If $F$ is an end vertex we may take $F=3$, which is (II). $\square$

**Lemma 3.** If the arrows (I) hold at every point of the ball of radius $rD$ around $p$ and that ball lies in the interior of $K$, then $r$ is feasible with $F=2$.

*Proof.* Faces 0, 1 and 3 are tipping faces at every $q$ of the ball. For face 2, Lemma 1(a) gives $q_2/|g_2|<q_1/|g_1|<q_0/|g_0|$ and $q_2/|g_2|<q_3/|g_3|$. So for $j\ne2$ we have $k_{2j}q_2\le|g_j|q_2/|g_2|<q_j$. Hence the projection onto face 2 is in its relative interior. $\square$

**Moments.** Let $\mathbb E$ be the uniform probability on the simplex of barycentric coordinates $\lambda=(\lambda_0,\dots,\lambda_3)$. An affine map has constant Jacobian, so with
$$m_i=4\,\mathbb E[\rho\lambda_i],\qquad M=\sum_i m_i,\qquad p_i=m_i/M,$$
the set of moment vectors $m$ does not depend on the shape. Since $\mathbb E\lambda_i=1/4$, we have $1\le m_i\le1000$.

For $q\in\mathbb R^4$ let $\Phi(q)=4\,\mathbb E[(q\cdot\lambda)_+]$ and $S(q)=\sum_iq_i+999\,\Phi(q)$. Pointwise maximization over $1\le\rho\le1000$ gives
$$q\cdot m\le S(q)\quad\text{for every admissible density},\tag{2.1}$$
with equality for the density that is 1000 where $q\cdot\lambda>0$ and 1 elsewhere.

**Lemma 4.** If exactly one entry $q_0$ of $q$ is positive, then $\Phi(q)=q_0^4/\prod_{j\ne0}(q_0-q_j)$. In particular $m_i\le\sqrt{1000}\,m_j$ for all $i\ne j$.

*Proof.* The formula is proved in Section 4. For the second part let $s=\sqrt{1000}$ and take $q$ with $q_i=1$, $q_j=-s$ and the other entries 0. Then $m_i-sm_j\le S(q)=1-s+999/(1+s)=0$. $\square$

**Lemma 5 (Claim 3).** Pattern (II) is impossible for density cap 1000.

*Proof.* Write $(a,b,c,d)=m$. At $q=p$ the arrows give $b/a<k_{01}$, $c/b<k_{12}$, $d/c<k_{23}$. Scale so that $|g_1|=1$, and let $x=|g_0|$, $z=|g_2|$. Let $\alpha,\beta,\gamma$ be the angles between $g_0,g_1$, between $g_1,g_2$ and between $g_0,g_2$. Then $\alpha,\beta<\pi/2$ by Lemma 1(a), and
$$k_{01}=\frac{\cos\alpha}{x},\qquad k_{12}=z\cos\beta,\qquad k_{23}=-\frac{x\cos\gamma+\cos\beta}{z}-1,$$
the last one because $g_3=-g_0-g_1-g_2$. Let $\Pi=\cos\alpha\cos\beta>0$. Multiplying positive quantities,
$$\frac{c+d}{a}=\frac ba\cdot\frac cb\Bigl(1+\frac dc\Bigr)<\Pi\Bigl(-\cos\gamma-\frac{\cos\beta}{x}\Bigr)<-\Pi\cos\gamma .$$
The triangle inequality for angles gives $\gamma\le\alpha+\beta<\pi$, so $-\cos\gamma\le-\cos(\alpha+\beta)=\cos(\alpha-\beta)-2\Pi\le1-2\Pi$. Hence $(c+d)/a<\Pi(1-2\Pi)\le1/8$, that is $a-8(c+d)>0$. But (2.1) with $q=(1,0,-8,-8)$ and Lemma 4 give $a-8(c+d)\le1-16+999/81=-8/3$. This is a contradiction. $\square$

The exclusion of pattern (II) at this density cap was already public (Section 9). The proof is included to keep the argument complete.

## 3. A chart for the shapes with pattern (I)

Assume pattern (I). Then $g_0\cdot g_1$, $g_1\cdot g_2$ and $g_2\cdot g_3$ are positive. The vector $g_0+g_1$ is not zero. The statement does not change under similarities, so we may assume $g_0+g_1=e=(1,0,0)$. Write $U=g_0$, $B=g_1$, $C=g_2$ and $W=g_3=-e-C$. By a rotation about $e$ and a reflection, $B=(b_x,b_y,0)$ with $b_y>0$ and $C=(c_x,c_y,c_z)$ with $c_z>0$. Define
$$x=k_{01},\quad t=k_{12},\quad z=k_{32},\qquad X=\frac x{1+x},\quad Z=\frac z{1+z}.$$
These are positive. Let $a$ be the cotangent of the angle between $U$ and $e$, let $c$ be the cotangent of the angle between $-W$ and $e$, and let $P=c_y/\sqrt{c_y^2+c_z^2}$.

*The numbers $a$ and $c$ are positive.* $U\cdot e=|U|^2+U\cdot B>0$ and $-W\cdot e=W\cdot(W+C)=|W|^2+W\cdot C>0$.

*Formulas.* From $U\cdot e=(1+x)|U|^2$ we get $|U|=(1-X)a/\sqrt{1+a^2}$. In the same way $|W|=(1-Z)c/\sqrt{1+c^2}$. Hence
$$b_x=\frac{1+Xa^2}{1+a^2},\quad b_y=\frac{(1-X)a}{1+a^2},\quad c_x=-\frac{1+Zc^2}{1+c^2},\quad c_y=\frac{(1-Z)cP}{1+c^2},\quad c_z=\frac{(1-Z)c\sqrt{1-P^2}}{1+c^2},$$
$$|B|^2=\frac{1+a^2X^2}{1+a^2},\qquad |C|^2=\frac{1+c^2Z^2}{1+c^2}.$$
The definition $t|B|^2=B\cdot C$, multiplied by $(1+a^2)(1+c^2)/(ac)$, reads
$$t\Bigl(\frac1\kappa+\frac1\varrho+X^2(\varrho+\kappa)\Bigr)=(1-X)(1-Z)P-\frac Z\varrho-X\varrho-\kappa XZ-\frac1\kappa,\qquad \varrho=\frac ac,\quad\kappa=ac.\tag{3.1}$$
So the shape is determined by $y=(X,Z,\varrho,\kappa,P)$, and $t$ is the explicit function (3.1) of $y$. Conversely every $y$ with $X,Z\in(0,1)$, $\varrho,\kappa>0$ and $P\in(-1,1)$ gives a tetrahedron through these formulas.

*An edge.* The vector $v_1-v_2$ has products $0,1,-1$ with $U,B,C$, so its product with $e$ is 1. Solving, $v_1-v_2=(1,a,-(c+aP)/\sqrt{1-P^2})$. Its length $L$ satisfies
$$L^2=1+\frac{a^2+c^2+2acP}{1-P^2}=1+\frac{\kappa(\varrho+1/\varrho+2P)}{1-P^2},\qquad L\le D.\tag{3.2}$$

*The right sides in Lemma 1(b).* Put $\tau_1=L|g_0\times g_1|/|g_0|$, $\tau_2=L|g_1\times g_2|/|g_1|$, $\tau_3=L|g_3\times g_2|/|g_3|$. Since $g_0\times g_1=U\times e$ and $g_3\times g_2=e\times W$ up to sign, and $|B\times C|^2=|B|^2|C|^2-(B\cdot C)^2$,
$$\tau_1=\frac L{\sqrt{1+a^2}},\qquad\tau_3=\frac L{\sqrt{1+c^2}},\qquad\tau_2=L\sqrt{|C|^2-t^2|B|^2}.\tag{3.3}$$

**Lemma 6.** Let $r$ be feasible with pattern (I). Then there are a point $y$ of the box
$$\mathcal R=\Bigl[\tfrac1{32.7},0.71\Bigr]^2\times\Bigl[\tfrac1{32.7},32.7\Bigr]\times[1,1070]\times[0,1]$$
with $P<1$, and a moment vector $m$ of an admissible density, with
$$xm_0-m_1>r\tau_1M,\qquad tm_1-m_2>r\tau_2M,\qquad zm_3-m_2>r\tau_3M.\tag{3.4}$$

*Proof.* Lemma 2 and Lemma 1(b) with $h=rD\ge rL$, multiplied by $M$, give (3.4). It remains to show $y\in\mathcal R$. By (3.4) and Lemma 4, $x>m_1/m_0\ge1/\sqrt{1000}$, so $X>1/(1+\sqrt{1000})>1/32.7$. In the same way $Z>1/32.7$, and $t>0$. The left side of (3.1) is positive, so $P>0$, and since $c_z>0$ we have $P<1$. So
$$X\varrho+\frac Z\varrho+\kappa XZ+\frac1\kappa<(1-X)(1-Z)<1.$$
This gives $\varrho<1/X<32.7$, $\varrho>Z>1/32.7$, $\kappa>1$ and $\kappa<1/(XZ)<1070$. Also $1-X>X\varrho+Z/\varrho\ge2\sqrt{XZ}>2\sqrt{X/32.7}$. At $X=0.71$ the left side is $0.29$ and the right side exceeds $0.294$. The left side decreases and the right side increases in $X$, so $X<0.71$. By symmetry $Z<0.71$. $\square$

## 4. The function $\Phi$

For $h(v)=v_+^4$ the Hermite-Genocchi formula for divided differences on four knots reads $h[q_0,q_1,q_2,q_3]=\frac1{3!}\mathbb E[h'''(q\cdot\lambda)]$. Since $h'''(v)=24v_+$, the right side is $4\,\mathbb E[(q\cdot\lambda)_+]=\Phi(q)$. For distinct knots this is
$$\Phi(q)=\sum_{q_i>0}\frac{q_i^4}{\prod_{j\ne i}(q_i-q_j)},\tag{4.1}$$
and repeated knots follow by continuity. The following facts are used.

- (F1) $S$ is nondecreasing in every $q_i$, because it is a maximum of the functions $q\cdot m$ with $m_i\ge1$.
- (F2) For $q\ne0$, $\Phi$ is continuously differentiable with $\partial_i\Phi=4\mathbb E[\lambda_i\mathbf 1_{q\cdot\lambda>0}]$. So $m(q):=\nabla S(q)$ is the moment vector of the density 1000 on $q\cdot\lambda>0$ and 1 elsewhere, and $S(q)=q\cdot m(q)$. The set $\{q\cdot\lambda>0\}$ grows with each $q_j$, so every $m_i(q)$ is nondecreasing in every $q_j$.
- (F3) $\Phi(q)=\sum_iq_i+\Phi(-q)$, because $v_+=v+(-v)_+$ and $4\mathbb E\lambda_i=1$. So at most two positive knots are needed in formulas.
- (F4) For knots $A,E>0$ and $-\beta,-\gamma\le0$,
$$\Phi=\frac{A^2E^2(A+E)+AE(A^2+AE+E^2)(\beta+\gamma)+(A+E)(A^2+E^2)\beta\gamma}{(A+\beta)(A+\gamma)(E+\beta)(E+\gamma)} .$$
All first and second derivatives of $\Phi$ with respect to the $q_i$ are, in this sign region, quotients of polynomials with positive coefficients in $A,E,\beta,\gamma$ by products of powers of the four factors. They are the functions `grad_nd` and `hess_nd` in `verify.py`. The script `src/derive_formulas.py` derives them symbolically and checks the positivity of the coefficients.
- (F5) $\nabla\Phi$ is homogeneous of degree 0, so $\Phi''(q)\,q=0$.

Positive coefficients matter in two ways. Rounding errors stay at the level of a few units of $2^{-53}$ relative to the result. And a quotient $n/d$ is enclosed on a box by $[n(\text{low})/d(\text{high}),\,n(\text{high})/d(\text{low})]$.

## 5. The optimality system and the lower bound

For weights $\mu=(\mu_1,\mu_2,\mu_3)$ and a radius $r$ define, with $u_i$ the unit vectors of $\mathbb R^4$ and $\mathbf1=(1,1,1,1)$,
$$q(y,\mu,r)=\mu_1(xu_0-u_1)+\mu_2(tu_1-u_2)+\mu_3(zu_3-u_2)-r(\mu_1\tau_1+\mu_2\tau_2+\mu_3\tau_3)\mathbf1 .$$
Then $q\cdot m$ is the sum of the three differences (left side minus right side) in (3.4) with weights $\mu_e$.

The unknowns are $y$, $\mu_1$, $\mu_2$ and $r$, with $\mu_3=1-\mu_1-\mu_2$. Let $q=q(y,\mu,r)$, $m=m(q)$ and $M=\sum m_i$. The system is
$$xm_0-m_1=r\tau_1M,\qquad tm_1-m_2=r\tau_2M,\qquad zm_3-m_2=r\tau_3M,\tag{5.1}$$
$$m\cdot\frac{\partial q}{\partial y_k}(y,\mu,r)=0,\qquad k=1,\dots,5.\tag{5.2}$$
By the formulas of Sections 3 and 4 these are eight equations built from rational operations and square roots, so $r^*$ is an algebraic number.

**Claim 1.** `verify.py` evaluates the system and its Jacobian in 60 digit interval arithmetic and applies the Krawczyk operator $c-Yf(c)+(I-YJ)(\mathbf u-c)$ to the box $\mathbf u$ of half-width $10^{-7}$ (in the variables $y,\mu_1,\mu_2,1000r$) around an approximate solution $c$. The image lies in the interior of $\mathbf u$. By the Krawczyk theorem $\mathbf u$ contains exactly one solution. Iteration gives the enclosure of $r^*$. The solution $(y^*,\mu^*,r^*)$ is, to 15 decimals or digits,

| $X$ | $Z$ | $\varrho$ | $\kappa$ | $P$ | $\mu_1$ | $\mu_2$ |
|---|---|---|---|---|---|---|
| 0.147569229869853 | 0.0656135899384102 | 1.42829727561189 | 8.81273392174811 | 0.950973393476494 | 0.221258397674605 | 0.493600854836793 |

**Proposition 7 (Claim 2).** Every $0\le r<r^*$ is feasible.

*Proof.* Take the tetrahedron with chart values $y^*$ and the density that is 1000 where $q^*\cdot\lambda>0$ and 1 elsewhere, where $q^*=q(y^*,\mu^*,r^*)$. Its moment vector is $m^*=m(q^*)$ by (F2). The interval check shows three things at the solution. The edge $v_1v_2$ is strictly longer than the other five edges, so $L=D$. The entries of $q^*$ have the signs $(+,-,-,+)$, so the formulas used are the right ones. And $m_i^*/M^*>r^*D|g_i|$ for all $i$, so the ball of radius $r^*D$ around the centre of mass is in the interior of $K$. By (5.1), for $r<r^*$,
$$xm_0^*-m_1^*-r\tau_1M^*=(r^*-r)\tau_1M^*>0,$$
and the other two differences are positive in the same way. By Lemma 1(b) the arrows (I) hold on the ball of radius $rD$. Lemma 3 finishes the proof. $\square$

As a separate exact test, `verify.py` rounds the shape and the cut to rational numbers with 40 decimals. It computes the moments by cutting the heavy wedge into three tetrahedra in rational arithmetic, and it checks all conditions from the vertices by comparing squares. The design passes for radius $r^*-10^{-30}$ and fails for $r^*+10^{-30}$, where $r^*$ is rounded to 40 decimals.

## 6. The upper bound

**Lemma 8 (duality).** Let $y\in\mathcal R$ with $P<1$, let $r\ge0$, and let $\mu\ge0$ be not zero. If $S(q(y,\mu,r))\le0$, then no admissible moment vector satisfies (3.4) for this $y$ and $r$.

*Proof.* Multiply (3.4) by $\mu_e\ge0$ and add. This gives $q(y,\mu,r)\cdot m>0$. By (2.1) $q\cdot m\le S(q)\le0$, a contradiction. $\square$

So it is enough to give for each $y\in\mathcal R$ one weight $\mu$ with $S(q(y,\mu,r^*))\le0$. This handles all densities at once, not only densities with two values. If (3.4) fails at some radius, it fails at every larger radius, because $\tau_e\ge0$.

Let $r_0=0.00049336069996607$ (the binary64 number). Claim 1 shows $r_0<r^*$. Let $Q$ be the cube stored in the certificate, with relative half-width $0.001$ around $y^*$ in the variables $X,Z,\varrho,\kappa,1-P$. The certificate `cert/cover.npz` is a binary tree. Its root is $\mathcal R$. Each inner node is cut in one coordinate, and both children contain the cut, so the leaves cover $\mathcal R$. The checker rebuilds all boxes from the root. A leaf either lies in $Q$ or carries weights that prove $S<0$ on the whole box at radius $r_0$ by one of the four bounds below. Any nonnegative weights are allowed, so it does not matter how they were found.

Let $\mathbf y$ be a box with centre $c$ and half-widths $w$ (rounded up).

### 6.1 Bounds with componentwise largest $q$

With fixed weights, $q_0=\mu_1x-r\sum\mu_e\tau_e$ and the other entries are nondecreasing in $x,t,z$ and nonincreasing in the $\tau_e$. By (F1), $S$ at the point formed from upper bounds of $x,t,z$ and lower bounds of $\tau_e$ is an upper bound for $S$ on the box. Two kinds of leaves use this.

- Kind 5. The bounds for $x,t,z,\tau_e$ come from interval evaluation of (3.1) to (3.3). If the box reaches $P=1$, then $1-P^2$ is replaced by $1-P^2+2^{-40}$ in (3.2). This lowers $L$ and all $\tau_e$, so the bound stays valid.
- Kind 6. These bounds are intersected with the mean value bounds $f(c)\pm\sum_kw_k\sup_{\mathbf y}|\partial_kf|$ for $f=x,t,z,r\tau_e$.

### 6.2 Mean value bound (kind 7)

With fixed weights let $F(y)=S(q(y,\mu,r))$. Then
$$F\le F(c)+\sum_kw_k\sup_{\mathbf y}\Bigl|\sum_im_i(q)\,\partial_kq_i\Bigr| .$$
The range of $q$ on the box is enclosed by the mean value form and by natural evaluation. The range of $m_i$ is $[m_i(q_{\rm low}),m_i(q_{\rm high})]$ by (F2). This holds for every sign pattern of $q$.

### 6.3 Second order bound (kind 8)

Now the weights are affine, $\mu(y)=\mu_c+\Lambda(y-c)$, and must be nonnegative on the box. Let $F(y)=S(q(y,\mu(y),r))$. The leaf is accepted only if the enclosure of $q$ has the signs $(+,-,-,+)$ on the whole box. There $\Phi$ is a smooth rational function, and Taylor's formula gives, with $y=c+w\circ\xi$ and $|\xi_k|\le1$,
$$F(y)\le F(c)+\sum_kw_k\partial_kF(c)\,\xi_k+\frac12\,\xi^TH\xi,\qquad H_{kl}=w_kw_l\,\partial_{kl}F(\eta)\ \text{for some }\eta\in\mathbf y .$$
The second derivatives are
$$\partial_{kl}F=\sum_im_i\,\partial_{kl}\bigl[q_i(y,\mu(y),r)\bigr]+999\,(J^T\Phi''J)_{kl},\qquad J_{ik}=\partial_k\bigl[q_i(y,\mu(y),r)\bigr].$$
By (F5) a multiple of $q$ may be added to each column of $J$ in the last term. This removes most of the cancellation. All factors are enclosed on the box, which gives a midpoint matrix $\bar H$ and radii $R_{kl}$. Since $|\xi_k\xi_l|\le(\xi_k^2+\xi_l^2)/2$, we have $\xi^TH\xi\le\xi^T(\bar H+\mathrm{diag}(\sum_lR_{kl}))\xi=:\xi^TH_1\xi$.

**Lemma 9.** Let $D_0\ge0$ be a diagonal matrix with $A=D_0-H_1$ positive definite. Then for every $g\in\mathbb R^5$
$$\max_{|\xi_k|\le1}\Bigl(g\cdot\xi+\tfrac12\xi^TH_1\xi\Bigr)\le\tfrac12\operatorname{tr}D_0+\tfrac12\,g^TA^{-1}g .$$

*Proof.* $\frac12\xi^TH_1\xi=\frac12\xi^TD_0\xi-\frac12\xi^TA\xi\le\frac12\operatorname{tr}D_0-\frac12\xi^TA\xi$ on the cube, and $\sup_\xi(g\cdot\xi-\frac12\xi^TA\xi)=\frac12g^TA^{-1}g$. $\square$

The checker proves $A>0$ and bounds $g^TA^{-1}g$ by an interval $LDL^T$ factorization. A short iteration in plain floating point proposes $D_0$. Any $D_0\ge0$ gives a valid bound.

### 6.4 Result (Claim 4)

The certificate has 836,897 boxes and 418,449 leaves: 94,173 of kind 5, 177,762 of kind 6, 45,500 of kind 7, 100,978 of kind 8, and 36 inside $Q$. All bounds are negative. So for every $y\in\mathcal R\setminus Q$ with $P<1$, (3.4) is impossible at radius $r_0$, and therefore at every $r\ge r_0$.

### 6.5 The cube around the optimum (Claim 5)

Let $\mu(y)=\mu^*+\Lambda(y-y^*)$ with the fixed matrix $\Lambda$ printed in `verify.py`, and let $F(y)=S(q(y,\mu(y),r^*))$ on $Q$.

*Value and gradient at $y^*$.* By (F2) $F(y^*)=q^*\cdot m^*$, which is the weighted sum of the three differences in (5.1), so $F(y^*)=0$. The derivative is
$$\partial_kF(y^*)=m^*\cdot\partial_kq(y^*,\mu^*,r^*)+\sum_e\Lambda_{ek}\,\bigl(\text{difference }e\text{ in }(5.1)\bigr)=0$$
by (5.2) and (5.1).

*Concavity.* The checker divides $Q$ into $3^5=243$ boxes. On each box it encloses the Hessian of $F$ as in Section 6.3, with intervals for $y^*,\mu^*,r^*$ from Claim 1. It shows that $q$ has the signs $(+,-,-,+)$, that $\mu(y)\ge0$, and that $-H_1$ is positive definite. So $F$ is strictly concave on the convex set $Q$. It also checks that $y^*$ is inside $Q$.

Hence $F\le0$ on $Q$ with equality only at $y^*$. By Lemma 8, (3.4) is impossible at radius $r^*$ for every $y\in Q$. ($\mu(y)$ is not zero, because $q(y,\mu(y),r^*)$ is not zero.)

## 7. Conclusion

Suppose some $r\ge r^*$ is feasible. By Lemma 2 and Lemma 5 it has pattern (I). By Lemma 6 there are $y\in\mathcal R$ and $m$ with (3.4) at $r$, hence also at $r^*$ and at $r_0<r^*$. If $y\notin Q$ this contradicts Section 6.4. If $y\in Q$ it contradicts Section 6.5. So no $r\ge r^*$ is feasible. With Proposition 7 this gives $B(1000)=r^*$, and the supremum is not attained. Since $r^*<1/2000$, the radius $1/2000$ is not feasible.

*Uniqueness of the shape.* Let a shape have chart value $y\ne y^*$. If $y\notin Q$, it tolerates no radius $r\ge r_0$, and $r_0<r^*$. If $y\in Q$, then $F(y)<0$. By continuity $S(q(y,\mu(y),r))<0$ also for $r$ slightly below $r^*$, so its supremum of tolerated radii is below $r^*$. A shape without pattern (I) for some labelling tolerates no radius at all. $\square$

## 8. Rounding

- Sums, products, quotients and square roots of intervals are rounded outward by one unit with `nextafter` after each binary64 operation. A minus sign swaps the ends.
- The positive formulas for $\Phi$, $\nabla\Phi$ and $\Phi''$ use fewer than 100 operations on nonnegative numbers, with no subtraction. Their relative error is below $100\cdot2^{-53}<1.2\cdot10^{-14}$. The program allows $10^{-13}$. The sum $\sum q_i$ in $S$ carries an extra allowance of $10^{-12}\sum|q_i|$, and moments carry $10^{-10}$.
- Matrix products are done in midpoint and radius form with an error term $2\cdot10^{-15}|A||B|$, which is above the bound for sums of at most five products.
- Constants such as $1/32.7$ and $r_0$ are the binary64 numbers. The proof of Lemma 6 has room for the rounding of the ends of $\mathcal R$.
- A result that is not a number never closes a box, because every test has the form "bound < 0".
- The enclosure functions are compared in the program with 60 digit arithmetic at random and extreme arguments, and with derivatives of formulas computed from the vertices.

## 9. Relation to earlier work, and what stays open

- **Closest earlier result.** The repository Tessera868/monostable-tetrahedron-density-contrast (24 December 2026) certifies one exact tetrahedron at density ratio 1000 with tolerance $0.00049336\,D$ and says that no optimality is claimed. The problem statement (proposal 10659 and its repository) gives the same number as a lower bound. Our evaluation of the first design gives a true tolerance of about $0.0004933606977$, which is $4.6\cdot10^{-9}$ below $r^*$ in relative terms. The lower half of the theorem is therefore a small step beyond public work.
- **New here.** The upper bound on $B(1000)$ (we found none in public), the exact value, the negative answer for $1/2000$, the uniqueness of the limit shape, and the fact that the supremum is not attained.
- **Known ingredients.** The arrow description and the two patterns are in the proposer's text, and the obtuse path behind them is Theorem 1 of arXiv 2304.06984. The exclusion of pattern (II) for density caps up to 1216 is in the proposer's text, and the first repository gives the exact threshold 3446.82 for that pattern. The first repository also uses fixed dual weights and a box cover for radius zero, where the diameter plays no role. That the best density for one prescribed centre has two values and a plane interface is Theorem 2.5 of arXiv 2612.20133.
- **What the positive radius adds.** The diameter and all five shape parameters enter, and the bound has to be sharp at an interior optimum. The chart (3.1) to (3.3), the second order box bound and the concavity argument deal with this.
- **Open.** The value $B(R)$ for other density caps $R$ is not treated. The method applies for each fixed $R$ where pattern (II) is excluded, but a new certificate would be needed. No closed form simpler than the algebraic system is given. The proof is computer assisted.
E
grep -n ";" out/proof.md | head

description:
Write the full proof document and check for semicolons
````

### TOOL RESULT  2026-12-27T13:35:51

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-27T13:36:40

````
command:
python3 -I - <<'E'
p='out/proof.md';s=open(p).read()
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r("and moments carry $10^{-10}$.","and moments carry $10^{-10}$, which also covers the subtraction in $\\partial_i\\Phi(q)=1-\\partial_i\\Phi(-q)$ for three positive knots.")
r("with relative half-width $0.001$ around $y^*$ in","with relative half-width $0.001$ around an 8 digit rounding of $y^*$ in")
r("Let a shape have chart value $y\\ne y^*$. If","Take a shape for which no labelling with pattern (I) has chart value $y^*$, and let $y$ be the value of one such labelling (there are at most two). If")
r("A shape without pattern (I) for some labelling tolerates no radius at all.","If a shape has no labelling with pattern (I), it tolerates no radius at all.")
open(p,'w').write(s)
import re
v=open('out/verify.py').read();i=v.index('def grad_nd');j=v.index('HIJ = [');print('max ops',max(len(re.findall(r'[*+/]',l)) for l in v[i:j].split('\n')))
E
cat > out/README.md <<'E'
# B(1000) = 0.000493360699966..., the sharp tolerance of a monostable tetrahedron

**Result.** A solid tetrahedron of any shape has a density between 1 and 1000. Its centre of mass may be displaced by any vector of length at most $rD$, where $D$ is the diameter, and the body must stay strictly monostable on one face. The supremum of the possible $r$ is

$$B(1000)=r^*=0.000493360699966073657959794058794716\ldots$$

Here $r^*$ is an algebraic number, given as the last coordinate of the certified unique solution of an explicit system of eight equations. The supremum is not attained, and $r=1/2000$ is not feasible. Up to similarity and relabelling exactly one limit shape reaches it, with the heavy material on one side of a plane.

**Claims.**

1. The optimality system has exactly one solution in an explicit box, and $r^*$ is enclosed to more than 40 digits (Krawczyk test).
2. Every $r<r^*$ is feasible. An exact rational design is checked from its vertices at $r^*-10^{-30}$.
3. The chain pattern $0\to1\to2\to3$ is impossible for density cap 1000.
4. No shape outside a small cube around the limit shape tolerates $0.00049336069996607<r^*$. The certificate is a cover with 836,897 boxes and dual weights that treat all densities at once.
5. Inside the cube a strictly concave function with maximum 0 at the limit shape bounds the slack at $r^*$, so $r^*$ fails there too.
6. Hence $B(1000)=r^*<1/2000$, and the supremum is not attained.

**How to reproduce.** Run `python3 -I verify.py` inside this folder. It needs numpy and mpmath and took about 10 seconds on one core. The expected output is in `check_output.txt`. The check does not search. It rebuilds the boxes from `cert/cover.npz` and tests each leaf with outward rounding. Negative controls: the same certificate fails at $0.99\,r^*$, the exact design fails at $r^*+10^{-30}$, and wrong weight slopes fail the concavity test.

**Files.**

- `proof.md`: the complete proof.
- `verify.py`, `check_output.txt`, `cert/cover.npz`: the check, its output and the certificate.
- `src/make_cover.py`: the search that produced the certificate (about one minute). `src/derive_formulas.py`: symbolic derivation of the derivative formulas. `src/stress_test.py`: extra sampling tests of the certificate and of the shape chart. `src/local_search.py`: early local search, evidence only.
- `runs/`: logs of these programs. `log.md`: the course of the work. `sources.md`: the sources.

**Earlier work.** The lower bound $B(1000)>0.00049336$ was public before (repository Tessera868/monostable-tetrahedron-density-contrast of 24 December 2026, and proposal 10659). The upper bound, the exact value, the answer for $1/2000$ and the uniqueness of the limit shape are new as far as our search shows.

**What stays open.** The value for other density caps is not treated. No closed form simpler than the algebraic system is given. The proof is computer assisted.
E
python3 -I - <<'E'
s=open('out/sources.md').read()
s+='''- https://github.com/OpenRSI-Foundation/physics-commons/issues/10659 (the proposal and its one automatic comment). The exact statement of the question and
  the lower bound B(1000) > 0.00049336.

Search at the end of the work (27 December 2026): public issues on this problem (none), papers that cite arXiv 2304.06984 (five, none on this question),
new commits in the two repositories above (none after the versions read), and web searches for the exact claim, for a doctoral thesis, for personal pages and
Zenodo records, and for a general theorem on centroids under two-sided density bounds. No upper bound on B(1000) was found. The lists of papers that cite arXiv
2612.06550 and 2506.19244 could not be loaded at the end. An earlier pass had loaded them (none and three citing papers) and found nothing on this question.
'''
open('out/sources.md','w').write(s)
l=open('out/log.md').read().rstrip()+'''
- 2026-12-27 13:08 UTC. Started the proof work. Derived the second derivatives of Phi. All numerators have positive coefficients.
- 2026-12-27 13:10 UTC. A second order box bound with affine weights replaces the mean value bound. In shape coordinates rotated at the optimum it needs
  about 54,000 boxes for a shell that took 3 million before. Far from the optimum it still needed more than 100 million boxes.
- 2026-12-27 13:15 UTC. New chart for the shapes (arrow slopes, two cotangents, cosine of the azimuth). A first version did not close. The formula for t
  had two missing terms in the denominator, found by comparison with direct geometry and corrected.
- 2026-12-27 13:18 UTC. Far boxes stayed open because the weights were tuned at the box centre. Tuning them against the worst data on the box solved this.
  The estimated size of the whole cover fell to about one million boxes.
- 2026-12-27 13:21 UTC. Wrote the rigorous version with outward rounding. The whole cover closed at 0.00049336069996607 in under one minute.
- 2026-12-27 13:26 UTC. Certified the optimality system with the Krawczyk test. The concavity test failed on a cube of relative half-width 0.01 and passes
  on 0.001. A cover around a cube of half-width 0.0002 did not finish within the time limit. The final cube has half-width 0.001.
- 2026-12-27 13:29 UTC. Added the lower bound at the limit shape, the exact rational design, the chain pattern, tests of all enclosures and controls.
  All six claims pass in about 10 seconds.
- 2026-12-27 13:30 UTC. Attacked the result. Sampled 116,262 values of S in the leaves (none above its bound), compared leaf volume with root volume (equal),
  and mapped random shapes into the root box (all inside). Added a guard for undefined numbers in the moment bounds.
- 2026-12-27 13:32 UTC. Repeated the search for prior work. No new issue, commit or paper answers the question.
- 2026-12-27 13:35 UTC. Rebuilt the certificate from scratch. It is identical in every entry. Wrote the proof and the report.
'''
open('out/log.md','w').write(l)
import json,sys
t="B(1000) = 0.000493360699966..., exact and not attained, so a centre-of-mass error of 1/2000 is impossible";assert len(t)<=110,len(t)
src=[
"Physics Commons proposal 10659, https://github.com/OpenRSI-Foundation/physics-commons/issues/10659, exact statement and lower bound 0.00049336",
"DelicateNorman/monostable-tetrahedra, commit 4b96eda114, https://github.com/DelicateNorman/monostable-tetrahedra, conventions, the two arrow patterns, exclusion of the end-root pattern up to density cap 1216, rational design near.json",
"Tessera868/monostable-tetrahedron-density-contrast, https://github.com/Tessera868/monostable-tetrahedron-density-contrast, exact design at ratio 1000 with certified tolerance 0.00049336 D without optimality claim, dual weights and box cover at radius zero, threshold 3446.82 for the chain pattern",
"Building monostable Platonic solids, arXiv 2612.06550, https://arxiv.org/abs/2612.06550, Section 1.3, the related open question on the minimal density ratio of a simplex",
"On equilibria of tetrahedra, arXiv 2304.06984, https://arxiv.org/abs/2304.06984, Theorem 1, obtuse path condition",
"Building a monostable tetrahedron, arXiv 2506.19244, https://arxiv.org/abs/2506.19244, frame model and falling patterns",
"Weighting Convex Bodies, arXiv 2612.20133, https://arxiv.org/abs/2612.20133, Theorem 2.5 and Section 4, optimal two-valued density for a prescribed centre",
"The robustness of equilibria on convex solids, arXiv 1301.4031, https://arxiv.org/abs/1301.4031, abstract and introduction, displacement of the centre with a fixed body"]
import sympy
r=dict([setup field],claim="full solution",title=t,
open_part="The whole question: the sharp supremum B(1000) of the tolerated centre-of-mass error over all tetrahedra and all densities between 1 and 1000. It also decides the intermediate target r = 1/2000 (not feasible).",
builds_on="None. The lower bound 0.00049336 in the proposal #10659 is cited for comparison and is not used in the proof.",
result="The sharp supremum is $B(1000)=r^*$ with $0.00049336069996607365<r^*<0.00049336069996607366$. The number $r^*$ is algebraic. It is the last coordinate of the certified unique solution, in an explicit box, of an explicit system of eight equations (three equal tipping margins and five stationarity conditions in the shape). Every $r<r^*$ is feasible, $r^*$ itself is not, so the supremum is not attained and $r=1/2000$ is not feasible. The upper bound covers every tetrahedron and every measurable density. For each shape, nonnegative weights combine the three tipping conditions into one linear functional of the density moments, and its maximum over all densities is an explicit rational function. A certificate with 836,897 boxes excludes all shapes outside a small cube around the limit shape, and inside the cube a strict concavity argument shows that $r^*$ is the exact limit. Up to similarity and relabelling there is exactly one limit shape, with density 1000 on one side of a plane and 1 on the other.",
checker_note="verify.py rechecks everything in about 10 seconds on one core with outward rounding and 60 digit intervals. It rebuilds the cover from the certificate without any search, checks an exact rational design at $r^*-10^{-30}$, and includes negative controls that fail as they must.",
sources=src,software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (verification), sympy %s (derivation of formulas)"%sympy.__version__,
notes=["Method: duality in the density, a five-parameter chart of the shapes, a second order interval cover, and a Krawczyk test for the optimality system.",
"Hypotheses: exactly those of the problem (any nondegenerate tetrahedron, measurable density between 1 and 1000, strict tests on the closed ball).",
"Closest earlier result: the public repository Tessera868/monostable-tetrahedron-density-contrast certifies one design with tolerance 0.00049336 D at ratio 1000 and claims no optimality. The proposal #10659 states the same lower bound.",
"New beyond it: the first upper bound we know of, the exact value, the negative answer for 1/2000, non-attainment and uniqueness of the limit shape. The lower half is only a small step beyond the public designs.",
"The exclusion of the chain pattern at this density cap was known. A short proof is included.",
"Open: other density caps R, and a closed form simpler than the algebraic system. The proof is computer assisted."],[setup field])
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
rm -rf out/__pycache__ out/src/__pycache__
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" out --include=* | head
grep -n '"""' -A6 out/verify.py out/src/*.py | grep ";" | head
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -3 check_output.txt); python3 -I /TOOLS/list_issues.py PC-9010659 | tail -1; rm -rf out/__pycache__ out/src/__pycache__; du -sh out; find out -type f | xargs ls -la | awk '{print $5,$9}'; date -u

description:
Write the report files, run the final check and re-check public issues
````

### TOOL RESULT  2026-12-27T13:36:50

````
max ops 88
out/verify.py-34-        s.l = l; s.h = l if h is None else h
out/verify.py-97-        s.v = v; s.g = g or {}; s.h = h or {}
out/verify.py-129-    g = {k: t * f1 for k, t in a.g.items()}; h = {}
out/verify.py-151-    inv = lambda a: jinv(a, order); sqr = lambda a: jsq(a, order); rt = lambda a: jsqrt(a, order)
out/verify.py-152-    X1 = jadd(jneg(X), 1.0); Z1 = jadd(jneg(Z), 1.0)
out/verify.py-153-    x = jadd(inv(X1), -1.0); z = jadd(inv(Z1), -1.0)
out/verify.py-154-    iq = inv(q); ik = inv(k); X2 = sqr(X); Z2 = sqr(Z); a2 = M(k, q); c2 = M(k, iq)
out/verify.py-201-    cnt = (q > 0).sum(0); sg = np.where(cnt == 3, -1.0, 1.0); z = q * sg; o = np.argsort(-z, axis=0, kind="stable")
out/verify.py-205-    cnt, _, z = _sorted(q); A = np.maximum(z[0], TINY); E = z[1]; B = -z[2]; c = -z[3]; s = q.sum(0)
out/verify.py-213-    cnt, o, z = _sorted(q); A = np.maximum(z[0], TINY); E = z[1]; B = -z[2]; c = -z[3]
exit 0
   random designs: 169179 of 200000 positive, largest radius 0.000493360602  [9 s]
CLAIM 6: PASS  B(1000) = r* < 1/2000, the supremum is not attained, and r = 1/2000 is not feasible
total time 9 s
0 issue(s) name PC-9010659
3.6M	out
2909 out/README.md
3594823 out/cert/cover.npz
1776 out/check_output.txt
3515 out/log.md
25846 out/proof.md
4437 out/summary.json
442 out/runs/make_cover.log
228 out/runs/stress_test.log
2482 out/sources.md
1468 out/src/derive_formulas.py
3021 out/src/local_search.py
9303 out/src/make_cover.py
3953 out/src/stress_test.py
48074 out/verify.py
Sun Dec 27 13:36:50 UTC 2026
````

### TOOL CALL Bash  2026-12-27T13:36:59

````
command:
stat -c '%y %n' work2/hessphi.py work2/bb_v1.py work2/drive.py work2/ch_v1.py work2/ch.py work2/gengrad.py work2/v_head.py tmp/c_0.01_0.3.npz work2/v_tail.py tmp/c_0.001_0.3.npz work2/v_main.py tmp/attack.log tmp/regen.npz out/proof.md | cut -c12-16,36-; grep -n "13:" out/log.md | cut -c1-60

description:
Compare log times with file times
````

### TOOL RESULT  2026-12-27T13:36:59

````
stat: cannot statx 'work2/hessphi.py': No such file or directory
13:12 work2/bb_v1.py
13:15 work2/drive.py
13:19 work2/ch_v1.py
13:19 work2/ch.py
13:21 work2/gengrad.py
13:23 work2/v_head.py
13:24 tmp/c_0.01_0.3.npz
13:25 work2/v_tail.py
13:27 tmp/c_0.001_0.3.npz
13:29 work2/v_main.py
13:30 tmp/attack.log
13:34 tmp/regen.npz
13:36 out/proof.md
14:- 2026-12-27 13:05 UTC: Prior-work search done. A public 
15:- 2026-12-27 13:08 UTC. Started the proof work. Derived t
16:- 2026-12-27 13:10 UTC. A second order box bound with aff
18:- 2026-12-27 13:15 UTC. New chart for the shapes (arrow s
20:- 2026-12-27 13:18 UTC. Far boxes stayed open because the
22:- 2026-12-27 13:21 UTC. Wrote the rigorous version with o
23:- 2026-12-27 13:26 UTC. Certified the optimality system w
25:- 2026-12-27 13:29 UTC. Added the lower bound at the limi
27:- 2026-12-27 13:30 UTC. Attacked the result. Sampled 116,
29:- 2026-12-27 13:32 UTC. Repeated the search for prior wor
30:- 2026-12-27 13:35 UTC. Rebuilt the certificate from scra
````

### TOOL CALL Bash  2026-12-27T13:37:04

````
command:
sed -i 's/13:10 UTC\. A second/13:15 UTC. A second/; s/13:15 UTC\. New chart/13:18 UTC. New chart/; s/13:18 UTC\. Far boxes/13:19 UTC. Far boxes/; s/13:21 UTC\. Wrote the rig/13:24 UTC. Wrote the rig/; s/13:26 UTC\. Cert/13:27 UTC. Cert/; s/13:35 UTC\. Rebuilt/13:36 UTC. Rebuilt/' out/log.md
echo "- 13:37 DONE: all deliverables written, verify exit 0, verdict [setup value] full solution." >> notes.md
grep -n "13:" out/log.md | cut -c1-60; cat out/runs/*.log | cut -c1-160; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']))"

description:
Correct log times and do the last sanity check
````

### TOOL RESULT  2026-12-27T13:37:04

````
14:- 2026-12-27 13:05 UTC: Prior-work search done. A public 
15:- 2026-12-27 13:08 UTC. Started the proof work. Derived t
16:- 2026-12-27 13:15 UTC. A second order box bound with aff
18:- 2026-12-27 13:18 UTC. New chart for the shapes (arrow s
20:- 2026-12-27 13:19 UTC. Far boxes stayed open because the
22:- 2026-12-27 13:24 UTC. Wrote the rigorous version with o
23:- 2026-12-27 13:27 UTC. Certified the optimality system w
25:- 2026-12-27 13:29 UTC. Added the lower bound at the limi
27:- 2026-12-27 13:30 UTC. Attacked the result. Sampled 116,
29:- 2026-12-27 13:32 UTC. Repeated the search for prior wor
30:- 2026-12-27 13:36 UTC. Rebuilt the certificate from scra
5 16 open 16 0 s
10 100 open 67 0 s
15 510 open 340 0 s
20 3610 open 2543 1 s
25 16386 open 10881 4 s
30 54134 open 33069 13 s
35 106562 open 40262 39 s
40 2010 open 712 46 s
45 508 open 182 46 s
50 242 open 105 47 s
55 146 open 62 47 s
60 56 open 26 47 s
65 80 open 36 47 s
70 50 open 29 47 s
75 4 open 0 47 s
boxes 836897 levels 75 leaves {'5': 94173, '6': 177762, '7': 45500, 'ok2': 378431, 'try2': 519426, '8': 100978} 47 s
bytes 3594823
leaves: 116262 sampled values, 0 above the certified bound, largest S -2.71e-08, leaf volume / root volume 1.000000000000000
shapes: 2939 random shapes, 2939 inside the root box, largest error of the chart formulas 1.2e-09
PASS
[setup value] full solution 105
````

## ASSISTANT  2026-12-27T13:37:06

Done.

## USER  2026-12-27T13:52:26

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T13:52:33

````
command:
date -u; ls -la --time-style=+%H:%M . out out/* | head -60; wc notes_review.md; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-9010659 | tail -3

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-27T13:52:34

````
Sun Dec 27 13:52:34 UTC 2026
-rw-rw-r-- 1 user user  2909 13:36 out/README.md
-rw-rw-r-- 1 user user  1776 13:36 out/check_output.txt
-rw-rw-r-- 1 user user  3515 13:37 out/log.md
-rw-rw-r-- 1 user user 25846 13:36 out/proof.md
-rw-rw-r-- 1 user user  4437 13:36 out/summary.json
-rw-rw-r-- 1 user user  2482 13:36 out/sources.md
-rw-rw-r-- 1 user user 48074 13:30 out/verify.py

.:
total 160
drwxrwxr-x   9 user user  4096 13:52 .
drwxrwxr-x 886 user user 36864 13:50 ..
-rw-rw-r--   1 user user  5231 12:49 notes_statement.md
-rw-rw-r--   1 user user  9128 13:01 code_search.md
drwxrwxr-x   4 user user  4096 13:03 dl
drwxrwxr-x   2 user user  4096 12:37 input
-rw-rw-r--   1 user user  2946 13:37 notes.md
drwxrwxr-x   5 user user  4096 13:37 out
-rw-rw-r--   1 user user  5285 12:49 notes_plan.md
-rw-rw-r--   1 user user  5253 13:05 notes_literature.md
-rw-rw-r--   1 user user 11744 13:52 notes_review.md
drwxrwxr-x   2 user user  4096 12:47 runs
drwxrwxr-x   2 user user  4096 13:34 tmp
drwxrwxr-x   2 user user  4096 13:08 work
drwxrwxr-x   3 user user  4096 13:30 work2

out:
total 120
drwxrwxr-x 5 user user  4096 13:37 .
drwxrwxr-x 9 user user  4096 13:52 ..
-rw-rw-r-- 1 user user  2909 13:36 README.md
drwxrwxr-x 2 user user  4096 13:29 cert
-rw-rw-r-- 1 user user  1776 13:36 check_output.txt
-rw-rw-r-- 1 user user  3515 13:37 log.md
-rw-rw-r-- 1 user user 25846 13:36 proof.md
-rw-rw-r-- 1 user user  4437 13:36 summary.json
drwxrwxr-x 2 user user  4096 13:33 runs
-rw-rw-r-- 1 user user  2482 13:36 sources.md
drwxrwxr-x 2 user user  4096 13:36 src
-rw-rw-r-- 1 user user 48074 13:30 verify.py

out/cert:
total 3520
drwxrwxr-x 2 user user    4096 13:29 .
drwxrwxr-x 5 user user    4096 13:37 ..
-rw-rw-r-- 1 user user 3594823 13:29 cover.npz

out/runs:
total 16
drwxrwxr-x 2 user user 4096 13:33 .
   94  1924 11744 notes_review.md
[setup line removed]
Closest earlier result: Lower bound only, B(1000) > 0.00049336, from one exact design (github.com/Tessera868/monostable-tetrahedron-density-contrast, ROBUST_CONSTRUCTION_REPORT.md, 2026-12-24, "no claim of optimal robustness is made", and proposal #10659). No public upper bound found.
[setup line removed]

Review run 2026-12-27, 13:37 to 13:52 UTC. All my code and logs are in `ref/`.

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Any nondegenerate solid tetrahedron, diameter D, measurable density 1 <= rho <= 1000 a.e., no point masses | not narrowed | Section 0 uses the same setting. The dual bound (2.1) covers every measurable density, not only plane cuts. D is the longest edge and only L <= D is used in the upper bound. |
| Feasible r: for every q in the closed ball, q strictly inside K, projection in the relative interior of F, projections onto the other face planes outside the closed triangles | not narrowed | Lemma 1 to Lemma 3. The upper bound drops the "inside K" test (which only helps). The lower bound checks it (margins below). |
| Determine the sharp supremum B(1000) | settled | Theorem: B(1000) = r* = 0.000493360699966073657959794058794716..., an algebraic number fixed by eight equations with a certified unique root. Lower half Prop. 7 (Claim 2), upper half Claims 
[... 10283 more characters cut ...]
````

## ASSISTANT  2026-12-27T13:52:49

The review found no fatal problems, just seven minor points. I'll fix all of them, and settle point 7 by recomputing the public designs' true tolerance with exact arithmetic.

### TOOL CALL Bash  2026-12-27T13:52:51

````
command:
sed -n 1,63p work/prior_slack.py; ls ref | head -20; grep -n "similarity\|algebraic\|10\^{-12}\|0.0004933606977\|sampl" out/README.md out/proof.md out/summary.json | cut -c1-230
for u in Tessera868/monostable-tetrahedron-density-contrast DelicateNorman/monostable-tetrahedra; do curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/$u/commits?per_page=3" | python3 -I -c "
import json,sys
for c in json.load(sys.stdin): print(c['sha'][:10],c['commit']['author']['date'],c['commit']['message'][:70])"; done

description:
Locate the text to change, read the old evaluation script, re-check both repositories
````

### TOOL RESULT  2026-12-27T13:52:52

````
# exact-data slack of the public R=1000 witness. Own code from the stated formulas.
import json,sys
from fractions import Fraction as F
from mpmath import mp,mpf,sqrt
mp.dps=40
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,p+'/'+k)
    else: print(p,str(o)[:110])
g=json.load(open(sys.argv[1])); r=json.load(open(sys.argv[2]))
if len(sys.argv)>3: walk(g); walk(r)
def fr(x):
    if isinstance(x,(list,tuple)): return F(int(x[0]),int(x[1]))
    if isinstance(x,dict): return F(int(x.get('num',x.get('numerator'))),int(x.get('den',x.get('denominator'))))
    return F(x)
Vk=[k for k in g if 'vert' in k.lower()][0]
V=[[fr(c) for c in v] for v in g[Vk]]
R=1000
def solve(A,b):
    n=len(A);M=[list(A[i])+[b[i]] for i in range(n)]
    for i in range(n):
        p=next(k for k in range(i,n) if M[k][i]!=0);M[i],M[p]=M[p],M[i]
        M[i]=[x/M[i][i] for x in M[i]]
        for k in range(n):
            if k!=i: M[k]=[a-M[k][i]*b_ for a,b_ in zip(M[k],M[i])]
    return [M[i][n] for i in range(n)]
A=[[V[j][c] for j in range(4)] for c in range(3)]+[[F(1)]*4]
inv=[solve(A,[F(int(i==k)) for i in range(4)]) for k in range(4)]
G=[[inv[c][j] for c in range(3)] for j in range(4)]   # grad lambda_j
uk=[k for k in r if k.lower() in('u','cut','plane_u','plane','u_coefficients')]
print('cut key',uk,'vertex key',Vk)
u=[fr(x) for x in r[uk[0]]]
def m(i):  # 4E[(R-1) 1_{u.l>0} l_i]+1 through d/du_i Phi, Phi=sum_+ u^4/prod
    pos=[a for a in range(4) if u[a]>0];eps=F(0)
    def term(a):
        P=F(1)
        for b in range(4):
            if b!=a:P*=u[a]-u[b]
        t=u[a]**4/P
        if i==a: return 4*u[a]**3/P - t*sum(1/(u[a]-u[b]) for b in range(4) if b!=a)
        return t/(u[a]-u[i])
    return 1+(R-1)*sum(term(a) for a in pos)
M=[m(i) for i in range(4)];s=sum(M);p=[x/s for x in M]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
D2=max(dot([a-b for a,b in zip(V[i],V[j])],[a-b for a,b in zip(V[i],V[j])]) for i in range(4) for j in range(i))
print('p',[float(x) for x in p])
q=lambda x:mpf(x.numerator)/x.denominator
root=[]
rows=[]
for i in range(4):
    out=[]
    for j in range(4):
        if i==j: continue
        k=dot(G[i],G[j])/dot(G[i],G[i]); val=p[j]-k*p[i]; w=[G[j][c]-k*G[i][c] for c in range(3)]
        out.append((q(val)/sqrt(q(dot(w,w)*D2)),j))
    rows.append(out)
h=min(q(p[i])/sqrt(q(dot(G[i],G[i])*D2)) for i in range(4))
for i,o in enumerate(rows): print(i,[(j,mp.nstr(v,14)) for v,j in o])
print('height/D',mp.nstr(h,8))
rad=[]
for o in rows:
    mn=min(v for v,j in o); rad.append(mn if mn>0 else -mn)
print('feasible radius/D of witness',mp.nstr(min(rad+[h]),18))
ls: cannot access 'ref': No such file or directory
out/README.md:7:Here $r^*$ is an algebraic number, given as the last coordinate of the certified unique solution of an explicit system of eight equations. The supremum is not attained, and $r=1/2000$ is not feasible. Up to similar
out/README.md:24:- `src/make_cover.py`: the search that produced the certificate (about one minute). `src/derive_formulas.py`: symbolic derivation of the derivative formulas. `src/stress_test.py`: extra sampling tests of the certi
out/README.md:29:**What stays open.** The value for other density caps is not treated. No closed form simpler than the algebraic system is given. The proof is computer assisted.
out/proof.md:13:3. Up to similarity and relabelling there is exactly one shape whose own supremum of tolerated radii equals $r^*$. For every other shape that supremum is smaller. The limit shape has relative edge lengths (vertices
out/proof.md:137:By the formulas of Sections 3 and 4 these are eight equations built from rational operations and square roots, so $r^*$ is an algebraic number.
out/proof.md:218:- The positive formulas for $\Phi$, $\nabla\Phi$ and $\Phi''$ use fewer than 100 operations on nonnegative numbers, with no subtraction. Their relative error is below $100\cdot2^{-53}<1.2\cdot10^{-14}$. The progra
out/proof.md:226:- **Closest earlier result.** The reposi
[... 1134 more characters cut ...]
````

## ASSISTANT  2026-12-27T13:53:27

The allowance and `inv` fixes come first. I also need to confirm that the 27 December commit was already covered, and find the files for the public design.

### TOOL CALL Bash  2026-12-27T13:53:29

````
command:
date -u; grep -n "4b96eda\|275537a\|11:41\|0.00049336069770\|prior_slack" out/*.md notes.md notes_literature.md notes_statement.md out/summary.json | cut -c1-260
find dl -name "*.json" | grep -v node_modules | head -40
grep -n "def inv" -B3 -A4 work2/v_head.py; grep -n "\.inv()\|inv(" work2/*.py | cut -c1-170 | head -50
grep -n "1e-12" work2/*.py out/src/*.py | cut -c1-160
sed -n 218,232p out/proof.md | cut -c1-1200

description:
Find witness files, inverse call sites, allowance constants and comparison text
````

### TOOL RESULT  2026-12-27T13:53:29

````
Sun Dec 27 13:53:29 UTC 2026
out/log.md:14:- 2026-12-27 13:05 UTC: Prior-work search done. A public repository of 2026-12-24 (Tessera868) already certifies radius 0.00049336 D at ratio 1000. Our evaluation of its design gives 0.000493360697701. No public upper bound was found. The journal
out/sources.md:3:- https://github.com/DelicateNorman/monostable-tetrahedra/tree/4b96eda114094cf0c48b9d723960d49b68ffc531 (proof.md, near.json, log.md). Took the
notes_literature.md:19:2. Our own evaluation of that witness (work/prior_slack.py, exact input, 40 digits): its true feasible radius is 0.000493360697701. That is 4.6e-9 relative below the planned r*. The repository states only 0.00049336.
out/summary.json:11:  "DelicateNorman/monostable-tetrahedra, commit 4b96eda114, https://github.com/DelicateNorman/monostable-tetrahedra, conventions, the two arrow patterns, exclusion of the end-root pattern up to density cap 1216, rational design near.json",
dl/prior/aixp-cz.commits.json
dl/prior/issues.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_800.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/combined_tolerance.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_700.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_1000.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_geometry_650.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_650.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/shape_tolerance.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_geometry_800.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_geometry_1000.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs/robust_geometry_700.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Barycentric_Monostability_Characterization/exact_examples.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Bracket_6068_607/construction/geometry_plane_exact.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Bracket_6068_607/construction/geometry_607.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Bracket_6068_607/construction/construction_607.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Bracket_6068_607/construction/construction_plane_exact.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Bracket_6068_607/lower/merged_6068.json
dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_TypeII_Reconstruction/witness.json
dl/prior/tess_repos.json
dl/prior/tess_issues.json
dl/prior/s_a.json
dl/prior/s_c.json
dl/prior/issues2.json
dl/prior/z14.json
dl/prior/s_b.json
dl/prior/repos.json
dl/prior/Tessera868.commits.json
dl/prior/ghsearch.json
dl/prior/commits.json
dl/prior/aixp-cz/monostable-tetrahedron-HEAD/out/pla_all6_d2.4.mesh.json
dl/prior/aixp-cz/monostable-tetrahedron-HEAD/out/cf_w_tree_L180.verify.json
dl/prior/aixp-cz/monostable-tetrahedron-HEAD/out/w_tree_d1.2_L250.verify.json
dl/prior/aixp-cz/monostable-tetrahedron-HEAD/out/cf_w_all6_L180.mesh.json
dl/prior/aixp-cz/monostable-tetrahedron-HEAD/out/cf_w_tree_L250_d0.7.verify.json
dl/prior/aixp-cz/monostable-tetrahedron-HEAD/out/c
[... 11167 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:53:30

````
command:
cat work2/v_main.py | cut -c1-220 | tail -130; cat out/README.md; tail -12 out/log.md; cat work2/build.py | head -30

description:
Show the main routine, README and last log entries
````

### TOOL RESULT  2026-12-27T13:53:30

````
def shape_vertices(y):
    """vertices from chart values, in the arithmetic of the entries (mpf or V). Returns bx,by,cx,cy,cz as well"""
    X, Z, q, k, P = y; s = lambda x: mp.sqrt(x); a = s(k * q); c = s(k / q)
    b = [(1+X*a*a)/(1+a*a), (1-X)*a/(1+a*a), mp.mpf(0)]; cc = [-(1+Z*c*c)/(1+c*c), (1-Z)*c*P/(1+c*c), (1-Z)*c*s(1-P*P)/(1+c*c)]
    return b, cc
def dual_vertices(B, C):
    """v3=0 and v0,v1,v2 dual to g0=e-B, g1=B, g2=C. Exact for rational input"""
    g = [[1 - B[0], -B[1], -B[2]], B, C]; d = dot(g[0], cross(g[1], g[2])); z = 0 * B[0]
    return [[x / d for x in cross(g[1], g[2])], [x / d for x in cross(g[2], g[0])], [x / d for x in cross(g[0], g[1])], [z, z, z]]


def lower_check(box):
    """interval check at the solution of the system: the longest edge is v1v2, q has signs (+,-,-,+), weights positive, ball inside"""
    u = [V(iv.mpf(list(b))) for b in box]; r = u[7] * V(Fr2(1, 1000)); X, Z, rho, k, P = u[:5]; one = V(1)
    a = (k * rho).sqrt(); c = (k / rho).sqrt(); da = one / (a.sq() + 1); dc = one / (c.sq() + 1)
    B = [(X * a.sq() + 1) * da, (one - X) * a * da, V(0)]; C = [-((Z * c.sq() + 1) * dc), (one - Z) * c * P * dc, (one - Z) * c * (one - P.sq()).sqrt() * dc]
    g = [[one - B[0], -B[1], V(0)], B, C]; g.append([-(one + C[0]), -C[1], -C[2]]); D = V(0) + dot_(g[0], cross_(g[1], g[2])); w = [[x / D for x in cross_(g[1], g[2])], [x / D for x in cross_(g[2], g[0])], [x / D for x i
    e2 = {(i, j): dot_([p - q for p, q in zip(w[i], w[j])], [p - q for p, q in zip(w[i], w[j])]) for i in range(4) for j in range(i)}
    ok = all((e2[(2, 1)] - v).lo > 0 for key, v in e2.items() if key != (2, 1)) and D.lo > 0
    _, q, m, la = kkt(u, False); M = m[0] + m[1] + m[2] + m[3]
    ok &= q[0].lo > 0 and q[3].lo > 0 and q[1].hi < 0 and q[2].hi < 0 and all(x.lo > 0 for x in la) and all(0 < b[0] for b in box) and box[4][1] < 1
    Lh = e2[(2, 1)].sqrt(); return ok and all((m[i] / M - r * Lh * dot_(g[i], g[i]).sqrt()).lo > 0 for i in range(4))
def dot_(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def cross_(a, b): return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


# ------------------------------------------------------------------ tests of the enclosures and of the statement
def phi_exact(q, der=()):
    """divided differences with 60 digits. der lists up to two indices, handled by duplicated knots shifted by 1e-20"""
    if not der: return sum((q[i] ** 4 / mp.fprod(q[i] - q[j] for j in range(4) if j != i) for i in range(4) if q[i] > 0), mp.mpf(0))
    h = mp.mpf(10) ** -15; k = der[0]; a = list(q); b = list(q); a[k] += h; b[k] -= h; return (phi_exact(a, der[1:]) - phi_exact(b, der[1:])) / (2 * h)
def test_enclosures(rng, n=60):
    """random and extreme arguments against 60 digit values. Returns the number of violations"""
    mp.dps = 60; bad = 0; Q = []
    for t in range(4 * n):
        s = 10.0 ** rng.uniform(-6 if t % 4 else -14, 1, 4); sg = rng.choice([-1.0, 1.0], 4); Q.append(s * sg)
    Q = np.array(Q).T; Q[3, :20] = Q[0, :20] * (1 + 1e-13); Su = S_up(Q); ml, mh = moments(Q)
    for t in range(Q.shape[1]):
        q = [mp.mpf(x) for x in Q[:, t]]; S = sum(q) + 999 * phi_exact(q); bad += not (S <= Su[t] <= S + mp.mpf(1e-9) * sum(abs(x) for x in q))
        if t < 20: continue     # nearly equal knots: the difference quotient is not usable there
        h = min(abs(x) for x in q) * mp.mpf(10) ** -12
        for i in range(4):
            a = list(q); b = list(q); a[i] += h; b[i] -= h; m = 1 + 999 * (phi_exact(a) - phi_exact(b)) / (2 * h); bad += not (ml[i, t] - 1e-9 <= m <= mh[i, t] + 1e-9 and mh[i, t] - ml[i, t] < 1e-8)
    for t in range(n):          # Hessian of Phi, signs (+,-,-,+)
        q = [mp.mpf(x) for x in 10.0 ** rng.uniform(-2, 0, 4) * np.array([1, -1, -1, 1])]; hs = hess_nd(q[0], q[3], -q[1], -q[2])
        for (i, j), (a, b) in zip(HIJ, hs): e = phi_exact(q, (i, j)); bad += not abs(a / b - e) < mp.mpf(10) ** -15 * (1 + abs(e))
    lo = np.array([rng.uniform(.05, .3, n)
[... 12963 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:53:45

````
command:
cp -r work2 work2_before_review; cp out/verify.py work2_before_review/verify_old.py
python3 -I - <<'E'
p='work2/v_mid.py'; s=open(p).read(); a="1e-12 * abs(q).sum(0) + TINY"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"1e-11 * abs(q).sum(0) + TINY"))
p='work2/v_head.py'; s=open(p).read()
a='''    def inv(a):                 # used for positive intervals only, a zero lower end gives the upper end inf
'''
assert s.count(a)==1
open(p,'w').write(s.replace(a,'''    def inv(a):
        """for quantities whose true value is positive. A zero lower end gives the upper end inf, a negative one stops the program.
        Call sites: 1-X, 1-Z, rho, kappa, the denominator of (3.1), 1-P^2, 1+a^2, 1+c^2, square roots and their arguments (jsqrt),
        pivots of the LDL test (replaced by 1 where not proven positive, and then the box is not accepted)"""
        assert not np.any(a.l < 0), "inv needs an interval without negative numbers"
'''))
E
sed -n 5,20p work2/v_mid.py; grep -n "def certify_design" -A24 work2/v_tail.py work2/v_main.py | cut -c1-230
D=dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs
for f in robust_geometry_1000 robust_1000; do python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]))
for k,v in d.items(): print(k,str(v)[:160])" $D/$f.json; done
OMP_NUM_THREADS=1 python3 -I work2/build.py | cut -c1-200; cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > ../work2/run1.txt 2>&1; echo exit $?; grep -v "^      " ../work2/run1.txt | cut -c1-200

description:
Apply both code fixes, rebuild, run the checker, inspect the public design files
````

### TOOL RESULT  2026-12-27T13:53:46

````
TINY = 1e-280


def _sorted(q):
    """reduce to one or two positive knots with Phi(q)=sum q+Phi(-q), and sort in decreasing order"""
    cnt = (q > 0).sum(0); sg = np.where(cnt == 3, -1.0, 1.0); z = q * sg; o = np.argsort(-z, axis=0, kind="stable")
    return cnt, o, np.take_along_axis(z, o, 0)
def S_up(q):
    """upper bound for S(q) = sum q_i + 999 Phi(q), array of shape (4,n)"""
    cnt, _, z = _sorted(q); A = np.maximum(z[0], TINY); E = z[1]; B = -z[2]; c = -z[3]; s = q.sum(0)
    f1 = A * (A / (A - E)) * (A / (A + B)) * (A / (A + c))
    n, d = phi_nd(A, E, B, c)
    f = np.where(z[1] <= 0, f1, n / d) * (1 + RE) + TINY
    f = np.where(cnt == 0, 0.0, np.where(cnt == 4, s, np.where(cnt == 3, f + s, f)))
    return s + R1 * f + 1e-11 * abs(q).sum(0) + TINY
def moments(q):
work2/v_main.py:25:def certify_design(v, q, r, R=1000):
work2/v_main.py-26-    """exact test that the design works for radius r with stable face 2 and arrows 0->1, 1->2, 3->2. All comparisons are rational"""
work2/v_main.py-27-    g = gradients(v); m = cut_moments(q, R); M = sum(m); p = [x / M for x in m]; D2 = max(dot(minus(a, b), minus(a, b)) for i, a in enumerate(v) for b in v[:i])
work2/v_main.py-28-    if not all(x > 0 and x * x > r * r * D2 * dot(h, h) for x, h in zip(p, g)): return False
work2/v_main.py-29-    for i, j in ((0, 1), (1, 2), (3, 2)):
work2/v_main.py-30-        k = dot(g[i], g[j]) / dot(g[i], g[i]); s = k * p[i] - p[j]; w = [k * a - b for a, b in zip(g[i], g[j])]
work2/v_main.py-31-        if not (s > 0 and s * s > r * r * D2 * dot(w, w)): return False
work2/v_main.py-32-    return True
work2/v_main.py-33-def shape_vertices(y):
work2/v_main.py-34-    """vertices from chart values, in the arithmetic of the entries (mpf or V). Returns bx,by,cx,cy,cz as well"""
work2/v_main.py-35-    X, Z, q, k, P = y; s = lambda x: mp.sqrt(x); a = s(k * q); c = s(k / q)
work2/v_main.py-36-    b = [(1+X*a*a)/(1+a*a), (1-X)*a/(1+a*a), mp.mpf(0)]; cc = [-(1+Z*c*c)/(1+c*c), (1-Z)*c*P/(1+c*c), (1-Z)*c*s(1-P*P)/(1+c*c)]
work2/v_main.py-37-    return b, cc
work2/v_main.py-38-def dual_vertices(B, C):
work2/v_main.py-39-    """v3=0 and v0,v1,v2 dual to g0=e-B, g1=B, g2=C. Exact for rational input"""
work2/v_main.py-40-    g = [[1 - B[0], -B[1], -B[2]], B, C]; d = dot(g[0], cross(g[1], g[2])); z = 0 * B[0]
work2/v_main.py-41-    return [[x / d for x in cross(g[1], g[2])], [x / d for x in cross(g[2], g[0])], [x / d for x in cross(g[0], g[1])], [z, z, z]]
work2/v_main.py-42-
work2/v_main.py-43-
work2/v_main.py-44-def lower_check(box):
work2/v_main.py-45-    """interval check at the solution of the system: the longest edge is v1v2, q has signs (+,-,-,+), weights positive, ball inside"""
work2/v_main.py-46-    u = [V(iv.mpf(list(b))) for b in box]; r = u[7] * V(Fr2(1, 1000)); X, Z, rho, k, P = u[:5]; one = V(1)
work2/v_main.py-47-    a = (k * rho).sqrt(); c = (k / rho).sqrt(); da = one / (a.sq() + 1); dc = one / (c.sq() + 1)
work2/v_main.py-48-    B = [(X * a.sq() + 1) * da, (one - X) * a * da, V(0)]; C = [-((Z * c.sq() + 1) * dc), (one - Z) * c * P * dc, (one - Z) * c * (one - P.sq()).sqrt() * dc]
work2/v_main.py-49-    g = [[one - B[0], -B[1], V(0)], B, C]; g.append([-(one + C[0]), -C[1], -C[2]]); D = V(0) + dot_(g[0], cross_(g[1], g[2])); w = [[x / D for x in cross_(g[1], g[2])], [x / D for x in cross_(g[2], g[0])], [x / 
density_ratio 1000
cartesian_vertices [['104129236846485189189077275686055573630695462535666757/1182296393595654855750587030444261383138040486759375520', '1976631412928581636046552750279780976386893
density_plane_cartesian {'constant': '-9684609769580306997690274977220102877/1280879579723256368682155112120593483', 'linear': ['19656462518493154869/5000000000', '55342702917415970261
center ['0', '0', '0']
diameter_squared 52564756633297682330315963115683279009246/1505488323721220120426393600305974033921
guaranteed_relative_radius 6167/12500000
guaranteed_world_radius_squared 999568494794795579171919022071880313217836922847/11761627529072032190831200
[... 3643 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:53:52

````
command:
cd /WORK/PC-9010659; sed -n 140,180p work2/v_head.py; grep -n "clip0" work2/v_*.py | cut -c1-200; grep -n "P^2\|1-P\|clip\|undefined\|infinite" out/proof.md | cut -c1-250

description:
Show the chart code and where intervals are cut at zero
````

### TOOL RESULT  2026-12-27T13:53:52

````
def jsq(a, order): return jfun(a, a.v.sq(), a.v * 2.0, a.v.const(2.0), order)
def jinv(a, order):
    f = a.v.inv(); f2 = f.sq(); return jfun(a, f, -f2, f2 * f * 2.0, order)
def jsqrt(a, order):
    f = a.v.sqrt()
    if order == 0: return J(f)
    i = f.inv() * 0.5; return jfun(a, f, i, -(i * (a.v.inv() * 0.5)), order)


# ------------------------------------------------------------------ the shape chart (Section 3)
def chart(v, order, eps=None):
    """v = [X, Z, rho, kappa, P]. Returns k=(x,t,z) and tau=(tau_1,tau_2,tau_3) with derivatives.
    eps >= 0 replaces 1-P^2 by 1-P^2+eps in the length L. That lowers L, so it lowers every tau_e."""
    X, Z, q, k, P = [J(v[i], {i: v[i].ones()} if order else {}) for i in range(5)]
    M = lambda a, b: jmul(a, b, order)
    inv = lambda a: jinv(a, order); sqr = lambda a: jsq(a, order); rt = lambda a: jsqrt(a, order)
    X1 = jadd(jneg(X), 1.0); Z1 = jadd(jneg(Z), 1.0)
    x = jadd(inv(X1), -1.0); z = jadd(inv(Z1), -1.0)
    iq = inv(q); ik = inv(k); X2 = sqr(X); Z2 = sqr(Z); a2 = M(k, q); c2 = M(k, iq)
    den = jadd(jadd(iq, ik), M(X2, jadd(q, k)))
    num = jsub(jsub(jsub(jsub(M(P, M(X1, Z1)), M(Z, iq)), M(X, q)), M(M(k, X), Z)), ik)
    t = M(num, inv(den))
    Q = jadd(jneg(sqr(P)), 1.0)
    if eps is not None: Q = J(Q.v.clip0() + eps, Q.g, Q.h)
    L2 = jadd(M(M(k, jadd(jadd(q, iq), jscale(P, 2.0))), inv(Q)), 1.0)
    ia = inv(jadd(a2, 1.0)); ic = inv(jadd(c2, 1.0))
    w = jsub(jadd(Z2, M(jadd(jneg(Z2), 1.0), ic)), M(sqr(t), jadd(X2, M(jadd(jneg(X2), 1.0), ia))))
    if order == 0: w = J(w.v.clip0())
    return [x, t, z], [rt(M(L2, ia)), rt(M(L2, w)), rt(M(L2, ic))]


# ------------------------------------------------------------------ Phi, its gradient and its Hessian (Section 4)
# Knots (A,E,-B,-c) with A,E > 0 and B,c >= 0. Numerators and denominators have positive terms only.
def phi_nd(A, E, B, c):
    return (A*A*E*E*(A+E) + A*E*(A*A+A*E+E*E)*(B+c) + (A+E)*(A*A+E*E)*B*c, (A+B)*(A+c)*(E+B)*(E+c))
work2/v_head.py:66:    def clip0(a): return I(np.maximum(a.l, 0.0), np.maximum(a.h, 0.0))
work2/v_head.py:89:    def clip0(s): return s
work2/v_head.py:163:    if eps is not None: Q = J(Q.v.clip0() + eps, Q.g, Q.h)
work2/v_head.py:167:    if order == 0: w = J(w.v.clip0())
91:$$b_x=\frac{1+Xa^2}{1+a^2},\quad b_y=\frac{(1-X)a}{1+a^2},\quad c_x=-\frac{1+Zc^2}{1+c^2},\quad c_y=\frac{(1-Z)cP}{1+c^2},\quad c_z=\frac{(1-Z)c\sqrt{1-P^2}}{1+c^2},$$
97:*An edge.* The vector $v_1-v_2$ has products $0,1,-1$ with $U,B,C$, so its product with $e$ is 1. Solving, $v_1-v_2=(1,a,-(c+aP)/\sqrt{1-P^2})$. Its length $L$ satisfies
98:$$L^2=1+\frac{a^2+c^2+2acP}{1-P^2}=1+\frac{\kappa(\varrho+1/\varrho+2P)}{1-P^2},\qquad L\le D.\tag{3.2}$$
161:Let $r_0=0.00049336069996607$ (the binary64 number). Claim 1 shows $r_0<r^*$. Let $Q$ be the cube stored in the certificate, with relative half-width $0.001$ around an 8 digit rounding of $y^*$ in the variables $X,Z,\varrho,\kappa,1-P$. The certi
169:- Kind 5. The bounds for $x,t,z,\tau_e$ come from interval evaluation of (3.1) to (3.3). If the box reaches $P=1$, then $1-P^2$ is replaced by $1-P^2+2^{-40}$ in (3.2). This lowers $L$ and all $\tau_e$, so the bound stays valid.
````

### TOOL CALL Bash  2026-12-27T13:54:01

````
command:
python3 -I - <<'E'
p='work2/v_head.py'; s=open(p).read()
a='''    if eps is not None: Q = J(Q.v.clip0() + eps, Q.g, Q.h)
'''
assert s.count(a)==1
open(p,'w').write(s.replace(a,'''    if eps is not None: Q = J(Q.v.clip0() + eps, Q.g, Q.h)
    Q = J(Q.v.clip0(), Q.g, Q.h)     # the true value is positive (or eps is), only rounding can put the lower end below 0
'''))
E
python3 -I work2/build.py >/dev/null
cat > work2/invlog.py <<'E'
import sys,importlib.util,numpy as np
def load(p,n):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
v=load(sys.argv[1],'v'); neg=[0,0.0,0,0]; old=v.I.inv
def inv(a):
    l=np.asarray(a.l); neg[0]+=int((l<0).sum()); neg[1]=min(neg[1],float(l.min())) if l.size else neg[1]; neg[2]+=int((l==0).sum()); neg[3]+=l.size
    return v.I(v.dn(1/a.h),np.where(a.l>0,v.up(1/a.l),np.inf))
v.I.inv=inv
print('cover',v.cover_check(sys.argv[2],v.RLO)); print('negative ends',neg[0],'min',neg[1],'zero ends',neg[2],'all',neg[3])
E
export OMP_NUM_THREADS=1
python3 -I work2/invlog.py work2_before_review/verify_old.py out/cert/cover.npz > work2/il_old.txt 2>&1 &
python3 -I work2/invlog.py out/verify.py out/cert/cover.npz > work2/il_new.txt 2>&1 &
(cd out; python3 -I verify.py > ../work2/run2.txt 2>&1; echo exit $? >> ../work2/run2.txt) & wait
tail -3 work2/il_old.txt; echo; tail -3 work2/il_new.txt; grep -v "^      " work2/run2.txt | tail -16 | cut -c1-210

description:
Cut 1-P² at zero, rebuild, count negative ends in old and new versions, rerun checker
````

### TOOL RESULT  2026-12-27T13:54:09

````
[1]   Done                    python3 -I work2/invlog.py work2_before_review/verify_old.py out/cert/cover.npz > work2/il_old.txt 2>&1
[3]+  Done                    ( cd out; python3 -I verify.py > ../work2/run2.txt 2>&1; echo exit $? >> ../work2/run2.txt )
[2]+  Done                    python3 -I work2/invlog.py out/verify.py out/cert/cover.npz > work2/il_new.txt 2>&1
cover ({5: 94173, 6: 177762, 7: 45500, 8: 100978, 9: 36}, 836897, 0)
negative ends 30 min -inf zero ends 26 all 11759090

cover ({5: 94173, 6: 177762, 7: 45500, 8: 100978, 9: 36}, 836897, 0)
negative ends 26 min -inf zero ends 30 all 11759090
  File "/WORK/PC-9010659/out/verify.py", line 554, in cover_check
    j = ix[i:i + batch]; b = leaf_bound(kind, lo[:, j], hi[:, j], weights(q[:, j]), slopes(s[:, :, j]) if kind == SECOND else None, r); fail += int((~(b < 0)).sum())
  File "/WORK/PC-9010659/out/verify.py", line 431, in leaf_bound
    Kh, Tl = improved(lo, hi, w, r, dc, rchart(boxes(lo, hi), rI, 1)); return bound_crude(Kh, Tl, la)
  File "/WORK/PC-9010659/out/verify.py", line 247, in rchart
    K, T = chart(v, order, eps); return K, [jscale(t, r) for t in T]
  File "/WORK/PC-9010659/out/verify.py", line 169, in chart
    return [x, t, z], [rt(M(L2, ia)), rt(M(L2, w)), rt(M(L2, ic))]
  File "/WORK/PC-9010659/out/verify.py", line 155, in <lambda>
    inv = lambda a: jinv(a, order); sqr = lambda a: jsq(a, order); rt = lambda a: jsqrt(a, order)
  File "/WORK/PC-9010659/out/verify.py", line 146, in jsqrt
    i = f.inv() * 0.5; return jfun(a, f, i, -(i * (a.v.inv() * 0.5)), order)
  File "/WORK/PC-9010659/out/verify.py", line 62, in inv
    assert not np.any(a.l < 0), "inv needs an interval without negative numbers"
AssertionError: inv needs an interval without negative numbers
exit 1
````

### TOOL CALL Bash  2026-12-27T13:54:21

````
command:
sed -n 222,262p out/verify.py | cut -c1-230; sed -n 405,440p out/verify.py | cut -c1-230
cat > work2/where.py <<'E'
import sys,importlib.util,traceback,collections,numpy as np
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
c=collections.Counter();store=[];lb=v.leaf_bound;cur=[None]
def inv(a):
    b=np.asarray(a.l)<0
    if b.any():
        fr=[f.name+':'+str(f.lineno) for f in traceback.extract_stack()[-7:-1]];c[' '.join(fr)]+=int(b.sum())
        ix=np.nonzero(b)[-1];store.append((cur[0][0],cur[0][1][:,ix],cur[0][2][:,ix],a.l[b],a.h[b]))
    return v.I(v.dn(1/a.h),np.where(a.l>0,v.up(1/a.l),np.inf))
v.I.inv=inv
def leaf(kind,lo,hi,*a):
    cur[0]=(kind,lo,hi);return lb(kind,lo,hi,*a)
v.leaf_bound=leaf
v.cover_check(sys.argv[2],v.RLO)
for k,n in c.items(): print(n,k)
for t in store[:6]: print(t[0],'P',t[1][4][:3],t[2][4][:3],'rho hi',t[2][2][:3],'kap',t[2][3][:3],'arg',t[3][:3],t[4][:3])
print('leaves with P hi=1 among them',sum(int((t[2][4]==1).sum()) for t in store),'of',sum(t[1].shape[1] for t in store))
E
python3 -I work2/where.py out/verify.py out/cert/cover.npz

description:
Identify the leaves and call paths that reach negative lower ends
````

### TOOL RESULT  2026-12-27T13:54:28

````
g = np.empty_like(q); np.put_along_axis(g, o, np.where(z[1] <= 0, one, two), 0)
    g = np.where(cnt == 0, 0.0, np.where(cnt == 4, 1.0, np.where(cnt == 3, 1 - g, g)))
    g = np.where(np.isnan(q).any(0), np.nan, g)     # an undefined argument must never give a finite bound
    return (1 + R1 * g) * (1 - 2 * RE) - 1e-10, (1 + R1 * g) * (1 + 2 * RE) + 1e-10


# ------------------------------------------------------------------ box tests (Section 6)
SLOT = (0, 1, 3)                # arrow e tips off face SLOT[e]


def qvec(K, T, la):
    """q = sum la_e (k_e u_i - u_j - r tau_e (1,1,1,1))"""
    t = la[0] * T[0] + la[1] * T[1] + la[2] * T[2]
    return [la[0] * K[0] - t, la[1] * K[1] - la[0] - t, -(la[1] + la[2]) - t, la[2] * K[2] - t]
def mag(x): return np.maximum(abs(x.l), abs(x.h))
def mr(x):
    m = (x.l + x.h) / 2; return m, np.maximum(x.h - m, m - x.l) * (1 + 1e-15) + 1e-300
def vals(y): return [x.v for x in y]
def lo_hi_q(q): return np.stack([x.l for x in q]), np.stack([x.h for x in q])
def bound_crude(Kh, Tl, la):
    """S at the componentwise largest q. Kh are upper bounds for k, Tl lower bounds for r tau"""
    return S_up(lo_hi_q(qvec([I(a) for a in Kh], [I(a) for a in Tl], [I(l) for l in la]))[1])
def halfwidth(lo, hi):
    c = (lo + hi) / 2; return c, np.maximum(up(hi - c), up(c - lo))
def rchart(v, r, order, eps=None):
    K, T = chart(v, order, eps); return K, [jscale(t, r) for t in T]
def boxes(lo, hi): return [I(lo[k], hi[k]) for k in range(5)]
def natural(lo, hi, r):
    """value bounds on the box, natural interval extension. Valid up to P=1"""
    eps = np.where(hi[4] >= 1, 2.0 ** -40, 0.0); K, T = rchart(boxes(lo, hi), r, 0, I(eps))
    Tl = np.stack([x.v.l for x in T]); return np.stack([x.v.h for x in K]), np.where(np.isfinite(Tl), np.maximum(Tl, 0.0), 0.0)
def meanvalue(w, dc, db):
    """value bounds from centre value and gradient range"""
    Kh = []; Tl = []
    for e in range(3):
        a = sum(mag(db[0][e].g[k]) * w[k] for k in db[0][e].g); b = sum(mag(db[1][e].g[k]) * w[k] for k in db[1][e].g)
        Kh.append(up(dc[0][e].v.h + a * (1 + 1e-14))); Tl.append(dn(dc[1][e].v.l - b * (1 + 1e-14)))
    return np.stack(Kh), np.stack(Tl)
def improved(lo, hi, w, r, dc, db):
    Kh, Tl = natural(lo, hi, r); a, b = meanvalue(w, dc, db)
    return np.fmin(Kh, a), np.maximum(np.fmax(Tl, b), 0.0)
# ------------------------------------------------------------------ the cover (Section 6.4)
ROOT_LO = np.array([1 / 32.7, 1 / 32.7, 1 / 32.7, 1.0, 0.0]); ROOT_HI = np.array([0.71, 0.71, 32.7, 1070.0, 1.0])
CRUDE, MVAL, FIRST, SECOND, CUBE = 5, 6, 7, 8, 9


def split_point(lo, hi, d):
    z = np.arange(len(d)); a = lo[d, z]; b = hi[d, z]; m = (a + b) / 2
    return np.where(((d == 2) | (d == 3)) & (b > 1.5 * a), np.sqrt(a * b), m)
def split(lo, hi, d):
    """children in the order all lower halves, then all upper halves. Both share the same cut, so they cover the parent"""
    z = np.arange(len(d)); m = split_point(lo, hi, d); a = hi.copy(); a[d, z] = m; b = lo.copy(); b[d, z] = m
    assert ((lo[d, z] < m) & (m < hi[d, z])).all()
    return np.concatenate([lo, b], 1), np.concatenate([a, hi], 1)
def weights(q):
    """stored integers to weights: la_1=q0/2^15, la_3=q1/2^15, la_2=1-la_1-la_3, exact in binary64"""
    a = q[0].astype(float) / 32768; b = q[1].astype(float) / 32768; return np.stack([a, 1 - a - b, b])
def slopes(s):
    """stored half precision slopes for la_1 and la_3. The slope of la_2 is minus their sum"""
    s = s.astype(float); return np.stack([s[0], -(s[0] + s[1]), s[1]])
def leaf_bound(kind, lo, hi, la, Lam, r):
    """upper bound for max over the box of min over weights of S(q). The box is excluded when it is negative"""
    if (la < 0).any(): return np.full(lo.shape[1], np.inf)
    if kind == CRUDE:
        Kh, Tl = natural(lo, hi, r); return bound_crude(Kh, Tl, la)
    c, w = halfwidth(lo, hi); rI = I(np.float64(r)); dc = rchart(boxes(c, c), rI, 1)
    if kind == MVAL:
        Kh, Tl = improved(lo, hi
[... 1666 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:54:38

````
command:
python3 -I - <<'E'
p='work2/v_head.py'; s=open(p).read()
a='''def jsqrt(a, order):
    f = a.v.sqrt()
    if order == 0: return J(f)
    i = f.inv() * 0.5; return jfun(a, f, i, -(i * (a.v.inv() * 0.5)), order)
'''
assert s.count(a)==1
s=s.replace(a,'''def jsqrt(a, order):
    """square root of a quantity whose true value is positive. A negative lower end is overestimation and is cut at 0.
    The derivative range is then unbounded, and the box test falls back on the value bound without derivatives"""
    f = a.v.sqrt()
    if order == 0: return J(f)
    p = a.v.clip0(); i = f.inv() * 0.5; return jfun(a, f, i, -(i * (p.inv() * 0.5)), order)
''')
open(p,'w').write(s)
E
python3 -I work2/build.py >/dev/null; grep -n "def __mul__" -A6 work2/v_head.py | head -9
M=out/src/make_cover.py; sed -n 1,16p $M; grep -n "argv\|MARG" $M out/src/stress_test.py | head
(cd out; python3 -I verify.py > ../work2/run3.txt 2>&1; echo exit $? >> ../work2/run3.txt) &
python3 -I work2/where.py out/verify.py out/cert/cover.npz > work2/w3.txt 2>&1 & wait
cat work2/w3.txt; grep -v "^      " work2/run3.txt | cut -c1-210

description:
Make the square root cut explicit, rebuild, rerun checker and the negative-end count
````

### TOOL CALL Bash  2026-12-27T13:54:44

````
command:
cat > work2/public_design.py <<'E'
# true tolerance of the public design at density cap 1000, by exact rational bisection with certify_design of verify.py
import sys,json,importlib.util,itertools
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
def fr(x):
    if isinstance(x,(list,tuple)): return F(int(x[0]),int(x[1]))
    return F(x)
g=json.load(open(sys.argv[2]));r=json.load(open(sys.argv[3]))
V=[[fr(c) for c in p] for p in g['cartesian_vertices']];P=g['density_plane_cartesian'];L=[fr(x) for x in P['linear']]
pl=[v.dot(L,p)+fr(P['constant']) for p in V];u=[fr(x) for x in r['plane_u']]
print('plane values proportional to plane_u:',len({a/b for a,b in zip(pl,u)})==1, 'sign',(pl[0]/u[0])>0)
found=0
for sg in (1,-1):
    for pm in itertools.permutations(range(4)):
        W=[V[i] for i in pm];q=[sg*u[i] for i in pm]
        if not v.certify_design(W,q,F(6167,12500000)): continue
        a,b=F(6167,12500000),F(1,1000);found+=1
        while b-a>F(1,10**18):
            m=(a+b)/2
            if v.certify_design(W,q,m): a=m
            else: b=m
        print('labelling',pm,'side',sg,'tolerance in [%.18f, %.18f]'%(a,b));rs=0.000493360699966073658;print('relative distance below r*: %.4e'%((rs-float(a))/rs))
print('labellings that pass',found)
E
D=dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs
python3 -I work2/public_design.py out/verify.py $D/robust_geometry_1000.json $D/robust_1000.json; sha256sum $D/robust_geometry_1000.json | cut -c1-16; cat dl/prior/Tessera868.commits.json | grep -m2 '"sha"'

description:
Recompute the true tolerance of the public design exactly
````

### TOOL RESULT  2026-12-27T13:54:47

````
46:    def __mul__(a, b):
47-        if isinstance(b, I):
48-            if b is a: return a.sq()
49-            p = a.l * b.l; q = a.l * b.h; r = a.h * b.l; s = a.h * b.h
50-            return I(dn(np.minimum(np.minimum(p, q), np.minimum(r, s))), up(np.maximum(np.maximum(p, q), np.maximum(r, s))))
51-        p = a.l * b; q = a.h * b
52-        return I(dn(np.minimum(p, q)), up(np.maximum(p, q)))
--
83:    def __mul__(s, b): return V(s.a * V._c(b))
#!/usr/bin/env python3
"""Search for the cover certificate. Not part of the proof: verify.py checks the result without this program.

Run as  python3 -I make_cover.py OUTPUT.npz [CUBE [THETA]]. CUBE is the relative half-width of the excluded cube (0.001), THETA scales the weight slopes (0.3). Boxes are split breadth first. For each box the program looks for weights
(plain floating point, damped Newton on a convex function) and keeps them when a bound of verify.py is negative.
"""
import os, sys, time, importlib.util
from collections import Counter
import numpy as np
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "verify.py")
_s = importlib.util.spec_from_file_location("verify", _p); V = importlib.util.module_from_spec(_s); _s.loader.exec_module(V)
R1 = 999.0


def chart0(y, r):
    X, Z, q, k, P = y; t = (P*(1-X)*(1-Z) - Z/q - X*q - k*X*Z - 1/k) / (1/q + 1/k + X*X*(q+k))
out/src/make_cover.py:68:MARG = -1e-9
out/src/make_cover.py:78:        u = np.zeros((3, n)); u[e] = 1; k = np.nonzero(open_ & (V.bound_crude(Kh, Tl, u) < MARG))[0]; Q[:, k] = [[32768*(e == 0)], [32768*(e == 2)]]; close(k, V.CRUDE)
out/src/make_cover.py:81:    lb = optla(Kh[:, k], Tl[:, k], la[:, k]); qb = qla(lb); g = V.bound_crude(Kh[:, k], Tl[:, k], V.weights(qb)) < MARG; Q[:, k[g]] = qb[:, g]; close(k[g], V.CRUDE); k = k[~g]; lb = lb[:, ~g]
out/src/make_cover.py:84:    a, b = V.improved(lo[:, k], hi[:, k], w[:, k], r, dc, db); lb = optla(a, b, lb); qb = qla(lb); g = V.bound_crude(a, b, V.weights(qb)) < MARG
out/src/make_cover.py:88:    t, sc = V.bound_first(w[:, k], lq, dc, db); g = t < MARG; fi = np.isfinite(sc).all(0); code[k[fi]] = np.argmax(sc[:, fi], 0); close(k[g], V.FIRST)
out/src/make_cover.py:93:    t, ok, sc = V.bound_second(w[:, k], lq, V.slopes(s), dc, V.rchart(V.boxes(lo[:, k], hi[:, k]), rI, 2)); g = t < MARG
out/src/make_cover.py:113:    W0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.001; r = 0.00049336069996607; cube = (Y0-W0*SC, Y0+W0*SC)
out/src/make_cover.py:114:    if len(sys.argv) > 3: THETA = float(sys.argv[3])
out/src/make_cover.py:116:    if res: np.savez_compressed(sys.argv[1], cube=np.array(cube), r=np.array(r), **res); print("bytes", os.path.getsize(sys.argv[1]))
[1]-  Done                    ( cd out; python3 -I verify.py > ../work2/run3.txt 2>&1; echo exit $? >> ../work2/run3.txt )
[2]+  Done                    python3 -I work2/where.py out/verify.py out/cert/cover.npz > work2/w3.txt 2>&1
leaves with P hi=1 among them 0 of 0
python 3.12.9 numpy 2.3.4 mpmath 1.4.1
   enclosure functions against 60 digit arithmetic: 0 violations  [1 s]
   Krawczyk test holds with radius 1.0e-7  [1 s]
   r* in [0.000493360699966073657959794058794716133691463364,  [1 s]
CLAIM 1: PASS  the optimality system has exactly one solution in the box, r* = 0.000493360699966073657959794058794716...
   limit shape: edges, signs, interior margin True. Exact rational design: radius r*-1e-30 True, radius r*+1e-30 False  [1 s]
CLAIM 2: PASS  every r < r* is feasible
   chain pattern: S(1,0,-8,-8) = -8/3, largest (c+d)/a in 6124 random shapes 0.1228 < 1/8  [1 s]
CLAIM 3: PASS  the chain pattern 0->1->2->3 is impossible for density cap 1000
   cover: 836897 boxes, leaves {5: 94173, 6: 177762, 7: 45500, 8: 100978, 9: 36}, failures 0  [8 s]
   negative control: same certificate at 0.99 r*, 6162 sampled leaves fail  [9 s]
CLAIM 4: PASS  no shape outside the small cube tolerates radius 0.00049336069996607 < r*
   concavity on 243 of 243 sub-boxes, optimum inside the cube True. Negative control with w
[... 339 more characters cut ...]
````

### TOOL RESULT  2026-12-27T13:54:48

````
plane values proportional to plane_u: True sign True
labelling (3, 1, 0, 2) side 1 tolerance in [0.000493360697700941, 0.000493360697700941]
relative distance below r*: 4.5912e-09
labelling (3, 1, 0, 2) side -1 tolerance in [0.000493360697700941, 0.000493360697700941]
relative distance below r*: 4.5912e-09
labellings that pass 2
72ebed7274c14ee9
[{"sha":"275537a317ce05e3cf32d55c4e5070dd59a52c69","node_id":"C_kwDOWfgz4NoAKDI3NTUzN2EzMTdjZTA1ZTNjZjMyZDU1YzRlNTA3MGRkNTlhNTJjNjk","commit":{"author":{"name":"Tessera868","email":"[email redacted]","date":"2026-12-24T10:36:47Z"},"committer":{"name":"GitHub","email":"[email redacted]","date":"2026-12-24T10:36:47Z"},"message":"Add independently audited Type II density contrast infimum","tree":{"sha":"88f6b242cf1397ddb44e5486f740268baf63d1dd","url":"https://api.github.com/repos/Tessera868/monostable-tetrahedron-density-contrast/git/trees/88f6b242cf1397ddb44e5486f740268baf63d1dd"},"url":"https://api.github.com/repos/Tessera868/monostable-tetrahedron-density-contrast/git/commits/275537a317ce05e3cf32d55c4e5070dd59a52c69","comment_count":0,"verification":{"verified":true,"reason":"valid","signature":"-----BEGIN PGP SIGNATURE-----\n\nwsFcBAABCAAQBQJrLPXCCRC1aQ7uu5UhlAAAlrsQACXmW8TDC1iHWKT9Z+Ae+Z7M\niUYFtZRi8PLVw0ATZo071LgYwQysMraooHKH6CN11Vwj1rXtdr8VooqigyJ6Ee2O\n2NIv8EdYYEx4Ec8HIDmnD0o1A4Sc+397USIVJcq8IviVghV5YjEuKZUxL0fsuk+s\nW2ac9WAfgBPF6FO/OAqI32uQXNVj7fTwYZaQ71RmHJCnyvxjOGf1jBjRKaPnwQoE\no6yXu3KErJw4T/CSoId4EXK53x1CFUDbwDqG8oAw3/C6FnGJeRDX2/rKngQ0t5KD\nlI02xowO6SmhKhjYOeC22aW51AFWn/8czQCCfP5SpcCalYdURYin/JthrdzTT31B\nY/toNAzrDcPE6pufuhfRhWY5B6nMn8CndT+y8rdYwk/oTTIXhZOd19a/aDHr5682\nwrXm7cNNhbYFvRF8hxpB8uBOTSabt9hD4UA6YmDzdnqQS9zcVoeEco9cSIp2IT6P\nwQntJlL6Rq8mKZHHexiWYIxpZcRQEDGFbK3Gn5JjIjpuP83YevfzMhN0gMq6n8XQ\nAOUrZAuEfpqznszUva/aNiPL3u3VzEmqope6ci16dgEy+mRt+wQBpByO3otFKlGj\nZWxZVRNIUyWt95oNgjiVjnJ/FPY8VtWxFudbGy4GwoKMbyB71tKPlH0Da+WV9bHz\nWopkGf9MPdTOXbCqSpB0\n=zmHi\n-----END PGP SIGNATURE-----\n","payload":"tree 88f6b242cf1397ddb44e5486f740268baf63d1dd\nparent d7bbc835eaf7144ca579829078936b2d55b1ffcc\nauthor Tessera868 <[email redacted]> 1798108607 +0900\ncommitter GitHub <[email redacted]> 1798108607 +0900\n\nAdd independently audited Type II density contrast infimum","verified_at":"2026-12-24T10:36:50Z"}},"url":"https://api.github.com/repos/Tessera868/monostable-tetrahedron-density-contrast/commits/275537a317ce05e3cf32d55c4e5070dd59a52c69","html_url":"https://github.com/Tessera868/monostable-tetrahedron-density-contrast/commit/275537a317ce05e3cf32d55c4e5070dd59a52c69","comments_url":"https://api.github.com/repos/Tessera868/monostable-tetrahedron-density-contrast/commits/275537a317ce05e3cf32d55c4e5070dd59a52c69/comments","author":{"login":"Tessera868","id":372927397,"node_id":"U_kgDOFjprpQ","avatar_url":"https://avatars.githubusercontent.com/u/372927397?v=4","gravatar_id":"","url":"https://api.github.com/users/Tessera868","html_url":"https://github.com/Tessera868","followers_url":"https://api.github.com/users/Tessera868/followers","following_url":"https://api.github.com/users/Tessera868/following{/other_user}","gists_url":"https://api.github.com/users/Tessera868/gists{/gist_id}","starred_url":"https://api.github.com/users/Tessera868/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/Tessera868/subscriptions","organizations_url":"https://api.github.com/users/Tessera868/orgs","repos_url":"https://api.github.com/users/Tessera868/repos","events_url":"https://api.github.com/users/Tessera868/events{/privacy}","received_events_url":"https://api.github.com/users/Tessera868/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"web-flow","id":19864447,"node_id":"MDQ6VXNlcjE5ODY0NDQ3","avatar_url":"https://avatars.githubusercontent.com/u/19864447?v=4","gravatar_id":"","url":"https://api.github.com/users/web-flow","html_url":"https://github.com/web-flow","followers_url":"https://api.github.com/users/web-flow/followers","followi
[... 9770 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:54:57

````
command:
grep -n "def cut_moments" -B2 -A16 out/verify.py | cut -c1-220
cat > work2/side.py <<'E'
import sys,importlib.util
from fractions import Fraction as F
import random
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
u=[F(-10000000000),F(-1033179676),F(213664772),F(447413634)]
for w in (u,[-x for x in u]):
    m=v.cut_moments(w,1000);M=sum(m);print('exact ',[round(float(x/M),8) for x in m])
    # independent Monte Carlo, uniform points in the simplex
    random.seed(1);t=[0.]*4;W=0
    for _ in range(400000):
        e=[random.expovariate(1) for _ in range(4)];S=sum(e);l=[a/S for a in e]
        d=1000 if sum(float(a)*b for a,b in zip(w,l))>0 else 1
        W+=d
        for i in range(4): t[i]+=d*l[i]
    print('sample',[round(a/W,4) for a in t])
E
python3 -I work2/side.py out/verify.py

description:
Test the exact moment function on both sides of the plane against sampling
````

### TOOL RESULT  2026-12-27T13:54:59

````
570-        a, b, c = [v[j] for j in range(4) if j != i]; n = cross(minus(b, a), minus(c, a)); s = dot(n, minus(v[i], a)); g.append([x / s for x in n])
571-    return g
572:def cut_moments(q, R):
573-    """moments 4E[rho lambda] for density R on q.lambda>0 and 1 elsewhere, q of signs (+,-,-,+).
574-    The heavy part is a wedge with vertices e0, e3 and the four crossing points. It is cut into three tetrahedra"""
575-    def cr(i, j):
576-        p = [Fr(0)] * 4; p[i] = -q[j] / (q[i] - q[j]); p[j] = q[i] / (q[i] - q[j]); return p
577-    e0 = [Fr(1), Fr(0), Fr(0), Fr(0)]; e3 = [Fr(0), Fr(0), Fr(0), Fr(1)]; a1, a2, b1, b2 = cr(0, 1), cr(0, 2), cr(3, 1), cr(3, 2); m = [Fr(1)] * 4
578-    def det(M):
579-        if len(M) == 1: return M[0][0]
580-        return sum((-1) ** j * M[0][j] * det([r[:j] + r[j+1:] for r in M[1:]]) for j in range(len(M)))
581-    for T in ([e0, a1, a2, e3], [a1, a2, e3, b1], [a2, e3, b1, b2]):
582-        vol = abs(det(T)); m = [m[i] + (R - 1) * vol * sum(p[i] for p in T) for i in range(4)]
583-    return m
584-def certify_design(v, q, r, R=1000):
585-    """exact test that the design works for radius r with stable face 2 and arrows 0->1, 1->2, 3->2. All comparisons are rational"""
586-    g = gradients(v); m = cut_moments(q, R); M = sum(m); p = [x / M for x in m]; D2 = max(dot(minus(a, b), minus(a, b)) for i, a in enumerate(v) for b in v[:i])
587-    if not all(x > 0 and x * x > r * r * D2 * dot(h, h) for x, h in zip(p, g)): return False
588-    for i, j in ((0, 1), (1, 2), (3, 2)):
exact  [0.21661339, 0.27888211, 0.24985782, 0.25464668]
sample [0.0221, 0.0878, 0.3631, 0.527]
exact  [0.21661339, 0.27888211, 0.24985782, 0.25464668]
sample [0.2553, 0.2537, 0.2468, 0.2442]
````

### TOOL CALL Bash  2026-12-27T13:55:13

````
command:
python3 -I - <<'E'
p='work2/v_main.py'; s=open(p).read()
a='''All comparisons are rational"""
    g = gradients(v); m = cut_moments'''
assert s.count(a)==1
s=s.replace(a,'''All comparisons are rational"""
    if not (q[0] > 0 and q[3] > 0 and q[1] < 0 and q[2] < 0): return False      # cut_moments is written for this sign pattern
    g = gradients(v); m = cut_moments''')
for a,b in (('note("chain pattern: S(1,0,-8,-8) = %s, largest (c+d)/a in %d random shapes %.4f < 1/8"','note("chain pattern, proved by hand in Lemma 5. Checked here: the number S(1,0,-8,-8) = %s, and by sampling only: largest (c+d)/a in %d random shapes %.4f < 1/8"'),
 ('note("random designs: %d of %d positive, largest radius %.12f"','note("sampling only, not part of the proof: %d of %d random designs have a positive radius, the largest is %.12f"'),
 ('the chain pattern 0->1->2->3 is impossible for density cap 1000"','the number in Lemma 5 is negative and samples agree with its inequality (proof by hand): no chain pattern 0->1->2->3 at density cap 1000"'),
 ('B(1000) = r* < 1/2000, the supremum is not attained, and r = 1/2000 is not feasible"','claims 1 to 5 hold and r* < 1/2000, so B(1000) = r*, not attained, and r = 1/2000 is not feasible"')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
p='work2/side.py'; s=open(p).read()
s=s.replace("u=[F(-10000000000),F(-1033179676),F(213664772),F(447413634)]","u=[F(447413634),F(-1033179676),F(-10000000000),F(213664772)]").replace("(u,[-x for x in u])","(u,[F(3),F(-1),F(-2),F(1)])")
open(p,'w').write(s)
E
python3 -I work2/build.py >/dev/null; python3 -I work2/side.py out/verify.py
D=dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs
python3 -I work2/public_design.py out/verify.py $D/robust_geometry_1000.json $D/robust_1000.json
mkdir -p work2/regen
(cd out; python3 -I verify.py > ../work2/run4.txt 2>&1; echo exit $? >> ../work2/run4.txt) &
python3 -I out/src/make_cover.py work2/regen/cover.npz > work2/regen/log 2>&1 &
python3 -I out/src/stress_test.py > work2/regen/stress.log 2>&1 & 
python3 -I out/src/derive_formulas.py > work2/regen/derive.log 2>&1 & wait
grep "CLAIM\|exit\|only\|design\|total\|control\|failures" work2/run4.txt | cut -c1-230
tail -4 work2/regen/log; tail -4 work2/regen/stress.log; tail -3 work2/regen/derive.log | cut -c1-200; head -3 out/runs/*.log
python3 -I -c "
import numpy as np
a=np.load('out/cert/cover.npz');b=np.load('work2/regen/cover.npz')
print({k:(a[k].shape,b[k].shape,a[k].shape==b[k].shape and np.array_equal(a[k],b[k])) for k in a.files})"

description:
Enforce the sign pattern, relabel sampled checks, rerun checker, sampling, stress test and certificate regeneration

timeout:
400000
````

### TOOL RESULT  2026-12-27T13:56:03

````
exact  [0.52367485, 0.08807372, 0.02215257, 0.36609886]
sample [0.5255, 0.0876, 0.0222, 0.3646]
exact  [0.34543713, 0.19639351, 0.15954271, 0.29862665]
sample [0.3452, 0.1956, 0.1598, 0.2994]
plane values proportional to plane_u: True sign True
labelling (3, 1, 0, 2) side 1 tolerance in [0.000493360697700941, 0.000493360697700941]
relative distance below r*: 4.5912e-09
labellings that pass 1
[1]   Done                    ( cd out; python3 -I verify.py > ../work2/run4.txt 2>&1; echo exit $? >> ../work2/run4.txt )
[3]-  Done                    python3 -I out/src/stress_test.py > work2/regen/stress.log 2>&1
[4]+  Done                    python3 -I out/src/derive_formulas.py > work2/regen/derive.log 2>&1
[2]+  Done                    python3 -I out/src/make_cover.py work2/regen/cover.npz > work2/regen/log 2>&1
CLAIM 1: PASS  the optimality system has exactly one solution in the box, r* = 0.000493360699966073657959794058794716...
   limit shape: edges, signs, interior margin True. Exact rational design: radius r*-1e-30 True, radius r*+1e-30 False  [1 s]
CLAIM 2: PASS  every r < r* is feasible
   chain pattern, proved by hand in Lemma 5. Checked here: the number S(1,0,-8,-8) = -8/3, and by sampling only: largest (c+d)/a in 6124 random shapes 0.1228 < 1/8  [1 s]
CLAIM 3: PASS  the number in Lemma 5 is negative and samples agree with its inequality (proof by hand): no chain pattern 0->1->2->3 at density cap 1000
   cover: 836897 boxes, leaves {5: 94173, 6: 177762, 7: 45500, 8: 100978, 9: 36}, failures 0  [8 s]
   negative control: same certificate at 0.99 r*, 6162 sampled leaves fail  [9 s]
CLAIM 4: PASS  no shape outside the small cube tolerates radius 0.00049336069996607 < r*
   concavity on 243 of 243 sub-boxes, optimum inside the cube True. Negative control with wrong slopes: 0  [9 s]
CLAIM 5: PASS  inside the cube the bound is strictly concave with maximum 0 at the optimum, so r* fails there too
   sampling only, not part of the proof: 169179 of 200000 random designs have a positive radius, the largest is 0.000493360602  [9 s]
CLAIM 6: PASS  claims 1 to 5 hold and r* < 1/2000, so B(1000) = r*, not attained, and r = 1/2000 is not feasible
total time 9 s
exit 0
70 50 open 29 47 s
75 4 open 0 47 s
boxes 836897 levels 75 leaves {'5': 94173, '6': 177762, '7': 45500, 'ok2': 378431, 'try2': 519426, '8': 100978} 47 s
bytes 3594823
leaves: 116262 sampled values, 0 above the certified bound, largest S -2.71e-08, leaf volume / root volume 1.000000000000000
shapes: 2939 random shapes, 2939 inside the root box, largest error of the chart formulas 1.2e-09
PASS
    o.append((A*(A*(A*(B*B*c*c + E*(B*(2*B*c + 2*c*c) + E*(B*(B + 4*c) + E*(2*B + 2*c) + c*c))) + E*(B*B*c*c + E*(B*(2*B*c + 2*c*c) + E*(B*(B + 4*c) + c*c)))) + E*E*(B*B*c*c + B*E*(2*B*c + 2*c*c))) + 
    o.append((A*(A*(A*(2*B*c*c*c + E*(6*B*c*c + E*(6*B*c + E*(2*B + 6*c) + 6*c*c) + 2*c*c*c)) + E*(2*B*c*c*c + E*(6*B*c*c + E*(6*B*c + 6*c*c) + 2*c*c*c))) + E*E*(2*B*c*c*c + E*(6*B*c*c + 2*c*c*c))) + 
    return o
==> out/runs/make_cover.log <==
5 16 open 16 0 s
10 100 open 67 0 s
15 510 open 340 0 s

==> out/runs/stress_test.log <==
leaves: 116262 sampled values, 0 above the certified bound, largest S -2.71e-08, leaf volume / root volume 1.000000000000000
shapes: 2939 random shapes, 2939 inside the root box, largest error of the chart formulas 1.2e-09
PASS
{'cube': ((2, 5), (2, 5), True), 'r': ((), (), True), 'code': ((836897,), (836897,), True), 'sizes': ((75,), (75,), True), 'weights': ((2, 418413), (2, 418413), True), 'slopes': ((2, 5, 100978), (2, 5, 100978), True)}
````

### TOOL CALL Bash  2026-12-27T13:56:07

````
command:
sed -n 7,18p out/proof.md | cut -c1-900; echo ----; grep -n "Lemma 5" out/proof.md | cut -c1-300; sed -n 128,141p out/proof.md | cut -c1-900; echo ----; grep -n "relabel\|unique\|Uniqu" out/proof.md out/README.md out/summary.json | cut -c1-330; sed -n 212,217p out/proof.md | cut -c1-500

description:
Show proof passages to edit
````

### TOOL RESULT  2026-12-27T13:56:07

````
**Theorem.** Let $r^*$ be the last coordinate (divided by 1000) of the unique solution of the system of eight equations (5.1), (5.2) in the box of Claim 1. Then

$$B(1000)=r^*=0.000493360699966073657959794058794716\ldots$$

1. Every $r<r^*$ is feasible.
2. $r^*$ is not feasible, so the supremum is not attained. In particular $r=1/2000$ is not feasible.
3. Up to similarity and relabelling there is exactly one shape whose own supremum of tolerated radii equals $r^*$. For every other shape that supremum is smaller. The limit shape has relative edge lengths (vertices $v_0,\dots,v_3$, stable face opposite $v_2$)

| edge | $v_1v_2$ | $v_0v_1$ | $v_2v_3$ | $v_1v_3$ | $v_0v_2$ | $v_0v_3$ |
|---|---|---|---|---|---|---|
| length / $D$ | 1 | 0.752825151624 | 0.517654892338 | 0.501719271742 | 0.275068847104 | 0.261879078123 |

----
72:**Lemma 5 (Claim 3).** Pattern (II) is impossible for density cap 1000.
211:Suppose some $r\ge r^*$ is feasible. By Lemma 2 and Lemma 5 it has pattern (I). By Lemma 6 there are $y\in\mathcal R$ and $m$ with (3.4) at $r$, hence also at $r^*$ and at $r_0<r^*$. If $y\notin Q$ this contradicts Section 6.4. If $y\in Q$ it contradicts Section 6.5. So no $r\ge r^*$ is feasible
## 5. The optimality system and the lower bound

For weights $\mu=(\mu_1,\mu_2,\mu_3)$ and a radius $r$ define, with $u_i$ the unit vectors of $\mathbb R^4$ and $\mathbf1=(1,1,1,1)$,
$$q(y,\mu,r)=\mu_1(xu_0-u_1)+\mu_2(tu_1-u_2)+\mu_3(zu_3-u_2)-r(\mu_1\tau_1+\mu_2\tau_2+\mu_3\tau_3)\mathbf1 .$$
Then $q\cdot m$ is the sum of the three differences (left side minus right side) in (3.4) with weights $\mu_e$.

The unknowns are $y$, $\mu_1$, $\mu_2$ and $r$, with $\mu_3=1-\mu_1-\mu_2$. Let $q=q(y,\mu,r)$, $m=m(q)$ and $M=\sum m_i$. The system is
$$xm_0-m_1=r\tau_1M,\qquad tm_1-m_2=r\tau_2M,\qquad zm_3-m_2=r\tau_3M,\tag{5.1}$$
$$m\cdot\frac{\partial q}{\partial y_k}(y,\mu,r)=0,\qquad k=1,\dots,5.\tag{5.2}$$
By the formulas of Sections 3 and 4 these are eight equations built from rational operations and square roots, so $r^*$ is an algebraic number.

**Claim 1.** `verify.py` evaluates the system and its Jacobian in 60 digit interval arithmetic and applies the Krawczyk operator $c-Yf(c)+(I-YJ)(\mathbf u-c)$ to the box $\mathbf u$ of half-width $10^{-7}$ (in the variables $y,\mu_1,\mu_2,1000r$) around an approximate solution $c$. The image lies in the interior of $\mathbf u$. By the Krawczyk theorem $\mathbf u$ contains exactly one solution. Iteration gives the enclosure of $r^*$. The solution $(y^*,\mu^*,r^*)$ is, to 15 decimals or digits,

| $X$ | $Z$ | $\varrho$ | $\kappa$ | $P$ | $\mu_1$ | $\mu_2$ |
----
out/proof.md:7:**Theorem.** Let $r^*$ be the last coordinate (divided by 1000) of the unique solution of the system of eight equations (5.1), (5.2) in the box of Claim 1. Then
out/proof.md:13:3. Up to similarity and relabelling there is exactly one shape whose own supremum of tolerated radii equals $r^*$. For every other shape that supremum is smaller. The limit shape has relative edge lengths (vertices $v_0,\dots,v_3$, stable face opposite $v_2$)
out/proof.md:45:**Lemma 2.** Let $r$ be feasible with $K,\rho,F$. After a relabelling of the vertices, one of the following two sets of three arrows holds at every point of the ball of radius $rD$ around $p$:
out/proof.md:213:*Uniqueness of the shape.* Take a shape for which no labelling with pattern (I) has chart value $y^*$, and let $y$ be the value of one such labelling (there are at most two). If $y\notin Q$, it tolerates no radius $r\ge r_0$, and $r_0<r^*$. If $y\in Q$, then $F(y)<0$. By continuity $S(q(y,\mu(y),r))<0$ also for 
out/proof.md:227:- **New here.** The upper bound on $B(1000)$ (we found none in public), the exact value, the negative answer for $1/2000$, the uniqueness of the limit shape, and the fact that the supremum is not attained.
out/README.md:7:Here $r^*$ is an algebraic number, given as the last coordinate of the certified unique solution of an explicit system of eight equations. 
[... 1730 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:56:09

````
command:
cat out/summary.json; echo; tail -n 14 out/sources.md | cut -c1-400; python3 -I - <<'E'
import re
a=open('work2/regen/derive.log').read();v=open('out/verify.py').read()
ls=[l.strip() for l in a.splitlines() if l.strip().startswith('o.append')]
print('derived lines',len(ls),'found in verify.py',sum(l in v for l in ls))
E

description:
Show summary.json and sources, confirm derived formulas match the checker
````

### TOOL RESULT  2026-12-27T13:56:09

````
{
 [setup field],
 "claim": "full solution",
 "title": "B(1000) = 0.000493360699966..., exact and not attained, so a centre-of-mass error of 1/2000 is impossible",
 "open_part": "The whole question: the sharp supremum B(1000) of the tolerated centre-of-mass error over all tetrahedra and all densities between 1 and 1000. It also decides the intermediate target r = 1/2000 (not feasible).",
 "builds_on": "None. The lower bound 0.00049336 in the proposal #10659 is cited for comparison and is not used in the proof.",
 "result": "The sharp supremum is $B(1000)=r^*$ with $0.00049336069996607365<r^*<0.00049336069996607366$. The number $r^*$ is algebraic. It is the last coordinate of the certified unique solution, in an explicit box, of an explicit system of eight equations (three equal tipping margins and five stationarity conditions in the shape). Every $r<r^*$ is feasible, $r^*$ itself is not, so the supremum is not attained and $r=1/2000$ is not feasible. The upper bound covers every tetrahedron and every measurable density. For each shape, nonnegative weights combine the three tipping conditions into one linear functional of the density moments, and its maximum over all densities is an explicit rational function. A certificate with 836,897 boxes excludes all shapes outside a small cube around the limit shape, and inside the cube a strict concavity argument shows that $r^*$ is the exact limit. Up to similarity and relabelling there is exactly one limit shape, with density 1000 on one side of a plane and 1 on the other.",
 "checker_note": "verify.py rechecks everything in about 10 seconds on one core with outward rounding and 60 digit intervals. It rebuilds the cover from the certificate without any search, checks an exact rational design at $r^*-10^{-30}$, and includes negative controls that fail as they must.",
 "sources": [
  "Physics Commons proposal 10659, https://github.com/OpenRSI-Foundation/physics-commons/issues/10659, exact statement and lower bound 0.00049336",
  "DelicateNorman/monostable-tetrahedra, commit 4b96eda114, https://github.com/DelicateNorman/monostable-tetrahedra, conventions, the two arrow patterns, exclusion of the end-root pattern up to density cap 1216, rational design near.json",
  "Tessera868/monostable-tetrahedron-density-contrast, https://github.com/Tessera868/monostable-tetrahedron-density-contrast, exact design at ratio 1000 with certified tolerance 0.00049336 D without optimality claim, dual weights and box cover at radius zero, threshold 3446.82 for the chain pattern",
  "Building monostable Platonic solids, arXiv 2612.06550, https://arxiv.org/abs/2612.06550, Section 1.3, the related open question on the minimal density ratio of a simplex",
  "On equilibria of tetrahedra, arXiv 2304.06984, https://arxiv.org/abs/2304.06984, Theorem 1, obtuse path condition",
  "Building a monostable tetrahedron, arXiv 2506.19244, https://arxiv.org/abs/2506.19244, frame model and falling patterns",
  "Weighting Convex Bodies, arXiv 2612.20133, https://arxiv.org/abs/2612.20133, Theorem 2.5 and Section 4, optimal two-valued density for a prescribed centre",
  "The robustness of equilibria on convex solids, arXiv 1301.4031, https://arxiv.org/abs/1301.4031, abstract and introduction, displacement of the centre with a fixed body"
 ],
 "software": "Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (verification), sympy 1.14.0 (derivation of formulas)",
 "notes": [
  "Method: duality in the density, a five-parameter chart of the shapes, a second order interval cover, and a Krawczyk test for the optimality system.",
  "Hypotheses: exactly those of the problem (any nondegenerate tetrahedron, measurable density between 1 and 1000, strict tests on the closed ball).",
  "Closest earlier result: the public repository Tessera868/monostable-tetrahedron-density-contrast certifies one design with tolerance 0.00049336 D at ratio 1000 and claims no optimality. The proposal #10659 states the same lower bound.",
  "New beyond it: 
[... 2093 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:56:42

````
command:
date -u +%H:%M > work2/t; cat > work2/texts.py <<'E'
import json,re,time
def sub(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/proof.md',[
("3. Up to similarity and relabelling there is exactly one shape","3. Up to similarity (reflections included) and relabelling there is exactly one shape"),
("*Uniqueness of the shape.* Take","*Uniqueness of the shape.* Shapes are compared up to similarity, reflections included, and relabelling. The chart value determines the shape in this sense, because the sign of $c_z$ is the only thing lost and it is changed by a reflection. Take"),
("so $r^*$ is an algebraic number.","with rational coefficients. After adding one variable and one equation for each square root and clearing denominators they form a polynomial system. By Claim 1 the solution is isolated and the Jacobian is invertible there. A nondegenerate isolated solution of a polynomial system with rational coefficients has algebraic coordinates, so $r^*$ is an algebraic number."),
("By the Krawczyk theorem $\\mathbf u$ contains exactly one solution.","By the Krawczyk theorem $\\mathbf u$ contains exactly one solution, and the Jacobian is invertible at it."),
("The sum $\\sum q_i$ in $S$ carries an extra allowance of $10^{-12}\\sum|q_i|$, and moments","The computed $S$ carries an extra allowance of $10^{-11}\\sum|q_i|$. The largest need arises for three positive knots, where $\\Phi(q)=\\sum q_i+\\Phi(-q)$ is used. With $u=2^{-53}$ and $0\\le\\Phi(\\pm q)\\le\\sum|q_i|$, the sum of the $q_i$ costs at most $3u\\sum|q_i|$ and its addition to $\\Phi(-q)$ at most $2u\\sum|q_i|$. Both are multiplied by 999. The product with 999 and the last addition cost at most about $999u\\sum|q_i|$ and $1000u\\sum|q_i|$. Together this is below $10^{-12}\\sum|q_i|$, so the allowance has a factor of ten in reserve. Moments"),
("- A result that is not a number never closes a box, because every test has the form \"bound < 0\".","- The reciprocal is used only for quantities whose true value is positive: $1-X$, $1-Z$, $\\varrho$, $\\kappa$, the denominator of (3.1), $1-P^2$, $1+a^2$, $1+c^2$, the square roots in (3.3) with their arguments, and the pivots of the $LDL^{\\mathsf T}$ test (a pivot that is not proven positive is replaced by 1 and the box is not accepted). The program stops if an interval with a negative lower end reaches the reciprocal. For $1-P^2$ and for the arguments of the square roots, interval arithmetic can give a negative lower end although the true value is positive. That end is cut at 0 first. The upper end of the reciprocal is then infinite, the derivative range is unbounded, and the test falls back on the bound without derivatives.\n- A result that is not a number never closes a box, because every test has the form \"bound < 0\"."),
("Our evaluation of the first design gives a true tolerance of about $0.0004933606977$, which is $4.6\\cdot10^{-9}$ below $r^*$ in relative terms.","The repository does not state the true tolerance of its design. Our own evaluation from its published vertices and density plane, by bisection with exact rational tests (`src/public_design.py`), gives $0.00049336069770094\\ldots$, which is $4.6\\cdot10^{-9}$ below $r^*$ in relative terms. This figure is used only for the comparison."),
("**Lemma 5 (Claim 3).** Pattern (II) is impossible for density cap 1000.","**Lemma 5 (Claim 3).** Pattern (II) is impossible for density cap 1000. (The proof is the argument below. The program only confirms the number $-8/3$ and samples the inequality.)"),
])
sub('out/README.md',[
("Here $r^*$ is an algebraic number, given as the last coordinate of the certified unique solution of an explicit system of eight equations.","Here $r^*$ is the last coordinate of the certified unique solution of an explicit system of eight equations. It is an algebraic number, because this solution is isolated with an invertible Jacobian (Claim 1)."),
("Up to similarity and relabelling exactly one","Up to similarity (reflections included) and relabelling exactly one"),
("impossible for density cap 1000.","impossible for density cap 1000. The proof is by hand (Lemma 5). The program only confirms the exact number $S(1,0,-8,-8)=-8/3$ and samples the inequality of the lemma."),
("6. Hence $B(1000)=r^*<1/2000$, and the supremum is not attained.","6. Hence $B(1000)=r^*<1/2000$, and the supremum is not attained. This follows from Claims 1 to 5. The random designs printed by the program are a sampling test and not part of the proof."),
("`src/local_search.py`: early local search, evidence only.","`src/local_search.py`: early local search, evidence only. `src/public_design.py`: our evaluation of the public design at ratio 1000 (its two data files are arguments)."),
("and proposal 10659). The upper","and proposal 10659). By our own exact evaluation the true tolerance of the first design is $0.0004933606977$, so the lower half is a small step. The two arrow patterns are from the text of the proposer (proposal 10659 and DelicateNorman/monostable-tetrahedra). Dual weights with a box cover were used before at radius zero in the first repository. The upper"),
])
p='out/summary.json';d=json.load(open(p))
d['builds_on']="#10659 (the proposal, with the text in DelicateNorman/monostable-tetrahedra): the exact question, the lower bound 0.00049336 and the two arrow patterns. Tessera868/monostable-tetrahedron-density-contrast (no issue number): dual weights with a box cover at radius zero, and an exact design with tolerance 0.00049336 D. The proof here is self-contained."
r=d['result']
for a,b in (("The number $r^*$ is algebraic. It is the last","The number $r^*$ is the last"),("(three equal tipping margins and five stationarity conditions in the shape).","(three equal tipping margins and five stationarity conditions in the shape). This solution is isolated with an invertible Jacobian, so $r^*$ is algebraic."),("Up to similarity and relabelling","Up to similarity (reflections included) and relabelling")):
    assert r.count(a)==1,a; r=r.replace(a,b)
# keep 3 to 8 sentences: join two pairs
a="The upper bound covers every tetrahedron and every measurable density. For each shape, nonnegative weights combine the three tipping conditions into one linear functional of the density moments, and its maximum over all densities is an explicit rational function."
assert a in r
r=r.replace(a,"The upper bound covers every tetrahedron and every measurable density: for each shape, nonnegative weights combine the three tipping conditions into one linear functional of the density moments, whose maximum over all densities is an explicit rational function.")
d['result']=r
d['checker_note']="verify.py rechecks the computer part in about 10 seconds on one core with outward rounding, exact fractions and 60 digit intervals, without any search and with negative controls. The exclusion of the chain pattern (Claim 3) is proved by hand, and there the program only confirms one exact number and samples the inequality."
n=d['notes']
n[3]=n[3].replace("The lower half is only a small step beyond the public designs.","The lower half is only a small step beyond the public designs (by our own exact evaluation the best public design tolerates 0.0004933606977).")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print('sentences',len(re.findall(r'[.](?:\s+[A-Z]|$)',r)))
sub('out/sources.md',[("\nSearch at the end of the work","\nThe files robust_geometry_1000.json and robust_1000.json of the Tessera868 repository (commit 275537a317, folder x_Tessera_Monostable_Tetrahedron_Robust_Designs)\nwere read again after the review. Our evaluation of this design with exact rational tests gives the tolerance 0.00049336069770094 D.\n\nSearch at the end of the work")])
E
python3 -I work2/texts.py
cat > work2/pd.py <<'E'
s=open('work2/public_design.py').read().split('\n',1)[1]
open('out/src/public_design.py','w').write('"""True tolerance of the public design at density cap 1000, by bisection with the exact test certify_design of verify.py.\n\nRun as  python3 -I public_design.py ../verify.py robust_geometry_1000.json robust_1000.json. The two data files are in the repository\nTessera868/monostable-tetrahedron-density-contrast, commit 275537a317, folder x_Tessera_Monostable_Tetrahedron_Robust_Designs.\nUsed only for the comparison with earlier work, not in the proof.\n"""\n'+s)
E
python3 -I work2/pd.py
D=$PWD/dl/prior/Tessera868/monostable-tetrahedron-density-contrast-HEAD/x_Tessera_Monostable_Tetrahedron_Robust_Designs
python3 -I out/src/public_design.py out/verify.py $D/robust_geometry_1000.json $D/robust_1000.json | tee out/runs/public_design.log
cp work2/regen/log out/runs/make_cover.log; cp work2/regen/stress.log out/runs/stress_test.log
grep -n "three equal\|1/2000\|algebraic" out/summary.json | cut -c1-120; cat work2/t; grep -n "Theorem 2.5" out/*.md | cut -c1-120; sed -n 72,80p out/proof.md | cut -c1-400

description:
Apply the text fixes, add the comparison script and refresh the logs
````

### TOOL RESULT  2026-12-27T13:56:42

````
sentences 7
plane values proportional to plane_u: True sign True
labelling (3, 1, 0, 2) side 1 tolerance in [0.000493360697700941, 0.000493360697700941]
relative distance below r*: 4.5912e-09
labellings that pass 1
4: "title": "B(1000) = 0.000493360699966..., exact and not attained, so a centre-of-mass error of 1/2000 is impos
5: "open_part": "The whole question: the sharp supremum B(1000) of the tolerated centre-of-mass error over all tetrahedr
7: "result": "The sharp supremum is $B(1000)=r^*$ with $0.00049336069996607365<r^*<0.00049336069996607366$. The number $
24:  "New beyond it: the first upper bound we know of, the exact value, the negative answer for 1/2000, non-attainment a
26:  "Open: other density caps R, and a closed form simpler than the algebraic system. The proof is computer assisted."
13:56
out/proof.md:229:- **Known ingredients.** The arrow description and the two patterns are in the proposer's text, and the
out/sources.md:9:- https://arxiv.org/abs/2612.20133 (Definition 2.4, Theorem 2.5). The least density ratio for a prescri
**Lemma 5 (Claim 3).** Pattern (II) is impossible for density cap 1000. (The proof is the argument below. The program only confirms the number $-8/3$ and samples the inequality.)

*Proof.* Write $(a,b,c,d)=m$. At $q=p$ the arrows give $b/a<k_{01}$, $c/b<k_{12}$, $d/c<k_{23}$. Scale so that $|g_1|=1$, and let $x=|g_0|$, $z=|g_2|$. Let $\alpha,\beta,\gamma$ be the angles between $g_0,g_1$, between $g_1,g_2$ and between $g_0,g_2$. Then $\alpha,\beta<\pi/2$ by Lemma 1(a), and
$$k_{01}=\frac{\cos\alpha}{x},\qquad k_{12}=z\cos\beta,\qquad k_{23}=-\frac{x\cos\gamma+\cos\beta}{z}-1,$$
the last one because $g_3=-g_0-g_1-g_2$. Let $\Pi=\cos\alpha\cos\beta>0$. Multiplying positive quantities,
$$\frac{c+d}{a}=\frac ba\cdot\frac cb\Bigl(1+\frac dc\Bigr)<\Pi\Bigl(-\cos\gamma-\frac{\cos\beta}{x}\Bigr)<-\Pi\cos\gamma .$$
The triangle inequality for angles gives $\gamma\le\alpha+\beta<\pi$, so $-\cos\gamma\le-\cos(\alpha+\beta)=\cos(\alpha-\beta)-2\Pi\le1-2\Pi$. Hence $(c+d)/a<\Pi(1-2\Pi)\le1/8$, that is $a-8(c+d)>0$. But (2.1) with $q=(1,0,-8,-8)$ and Lemma 4 give $a-8(c+d)\le1-16+999/81=-8/3$. This is a contradiction. $\square$

The exclusion of pattern (II) at this density cap was already public (Section 9). The proof is included to keep the argument complete.
````

## ASSISTANT  2026-12-27T13:56:46

Small completion of the algebraicity argument (the added root variables keep the Jacobian invertible), then the final checker run, log entries and hygiene checks.

### TOOL CALL Bash  2026-12-27T13:56:56

````
command:
python3 -I - <<'E'
p='out/proof.md';s=open(p).read()
a="By Claim 1 the solution is isolated and the Jacobian is invertible there."
assert s.count(a)==1
s=s.replace(a,"By Claim 1 the solution is isolated and the Jacobian is invertible there. This stays true after the added variables, because every square root has a positive argument and so depends smoothly on the old variables.")
open(p,'w').write(s)
E
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") &
python3 -I out/src/stress_test.py | tail -1 &
python3 -I /TOOLS/list_issues.py PC-9010659 2>&1 | tail -3 | cut -c1-200 & wait
T=$(date -u +%H:%M)
cat >> out/log.md <<E
- 2026-12-27 13:53 UTC. A reviewer's review found the result correct and complete and listed seven minor points. Started to fix all of them. Looked at the two public
  repositories again. No new commit.
- 2026-12-27 $T UTC. Code changes after the review. The rounding allowance for S was raised from 1e-12 to 1e-11 per unit of the sum of |q_i|. The reciprocal now stops
  the program when an interval has a negative lower end. This assertion stopped the first run: for 1-P^2 near P=1 (4 leaves) and for arguments of square roots (26 leaves)
  overestimation gave a negative lower end. The bounds had been valid, because the true values are positive. Both places now cut the interval at 0 explicitly.
- 2026-12-27 $T UTC. While recomputing the public design, noticed that the exact design test assumed the sign pattern (+,-,-,+) without checking it. It now rejects any other
  pattern. The checker had only used the right pattern, so no result changed. Compared the exact moments with random sampling for two planes (agreement).
- 2026-12-27 $T UTC. Recomputed the tolerance of the public design at ratio 1000 with exact rational tests: 0.00049336069770094, which confirms the earlier figure.
- 2026-12-27 $T UTC. Rebuilt the certificate with the new bounds (identical in every entry) and repeated the sampling tests and the derivation of the formulas (no difference).
  The checker passes all six claims. Texts updated: what is proved by hand and what is only sampled, similarity with reflections, why r* is algebraic, earlier work built on.
  Public issue search repeated.
E
rm -rf out/__pycache__ out/src/__pycache__
grep "CLAIM\|total" out/check_output.txt | cut -c1-150; tail -2 out/check_output.txt | head -1
echo "--- semicolons in prose"; grep -n ";" out/*.md out/summary.json | grep -v '\\;' | cut -c1-160
echo "--- internal names"; grep -rniE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|[setup file]|work2|user|list_citing\.py|read_paper\.py" out --include=* -I | cut -c1-160
python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),'\\\\' in d['result'])"
sed -n 3,20p out/check_output.txt | grep -c PASS; find out -type f | xargs ls -la | awk '{print $5,$9}'; ls

description:
Final checker run, stress test, issue search, log entries and hygiene checks
````

### TOOL RESULT  2026-12-27T13:57:05

````
0 issue(s) name PC-9010659
PASS
verify exit 0
[1]   Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
[2]-  Done                    python3 -I out/src/stress_test.py | tail -1
[3]+  Done                    python3 -I /TOOLS/list_issues.py PC-9010659 2>&1 | tail -3 | cut -c1-200
CLAIM 1: PASS  the optimality system has exactly one solution in the box, r* = 0.000493360699966073657959794058794716...
CLAIM 2: PASS  every r < r* is feasible
CLAIM 3: PASS  the number in Lemma 5 is negative and samples agree with its inequality (proof by hand): no chain pattern 0->1->2->3 at density cap 100
CLAIM 4: PASS  no shape outside the small cube tolerates radius 0.00049336069996607 < r*
CLAIM 5: PASS  inside the cube the bound is strictly concave with maximum 0 at the optimum, so r* fails there too
CLAIM 6: PASS  claims 1 to 5 hold and r* < 1/2000, so B(1000) = r*, not attained, and r = 1/2000 is not feasible
total time 9 s
CLAIM 6: PASS  claims 1 to 5 hold and r* < 1/2000, so B(1000) = r*, not attained, and r = 1/2000 is not feasible
--- semicolons in prose
--- internal names
[setup value] full solution 105 False
4
3697 out/README.md
3594823 out/cert/cover.npz
1988 out/check_output.txt
5100 out/log.md
28081 out/proof.md
4887 out/summary.json
442 out/runs/make_cover.log
203 out/runs/public_design.log
228 out/runs/stress_test.log
2778 out/sources.md
1468 out/src/derive_formulas.py
3021 out/src/local_search.py
9303 out/src/make_cover.py
1662 out/src/public_design.py
3953 out/src/stress_test.py
49149 out/verify.py
notes_statement.md
code_search.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
notes_review.md
runs
tmp
work
work2
work2_before_review
````

### TOOL CALL Bash  2026-12-27T13:57:09

````
command:
cat >> notes.md <<'E'

## After the review (27 Dec 2026)
All seven points fixed. Parts in work2/ are in sync with out/verify.py. Old version in work2_before_review/. Assertion in inv found two unstated clips (1-P^2, sqrt arguments), both sound, now explicit. certify_design now checks the sign pattern. Public design tolerance recomputed exactly: 0.00049336069770094.
E
python3 -I work2/build.py > /dev/null; cd out && python3 -I verify.py | grep -v "total\|\[" | diff - <(grep -v "total\|\[" check_output.txt) && echo same; rm -rf __pycache__ src/__pycache__; tail -11 log.md | cut -c1-110

description:
Record notes, confirm the rebuilt checker reproduces the saved output
````

### TOOL RESULT  2026-12-27T13:57:19

````
same
- 2026-12-27 13:53 UTC. A reviewer's review found the result correct and complete and listed seven minor points
  repositories again. No new commit.
- 2026-12-27 13:57 UTC. Code changes after the review. The rounding allowance for S was raised from 1e-12 to 1
  the program when an interval has a negative lower end. This assertion stopped the first run: for 1-P^2 near 
  overestimation gave a negative lower end. The bounds had been valid, because the true values are positive. B
- 2026-12-27 13:57 UTC. While recomputing the public design, noticed that the exact design test assumed the si
  pattern. The checker had only used the right pattern, so no result changed. Compared the exact moments with 
- 2026-12-27 13:57 UTC. Recomputed the tolerance of the public design at ratio 1000 with exact rational tests:
- 2026-12-27 13:57 UTC. Rebuilt the certificate with the new bounds (identical in every entry) and repeated th
  The checker passes all six claims. Texts updated: what is proved by hand and what is only sampled, similarit
  Public issue search repeated.
````

## ASSISTANT  2026-12-27T13:57:20

Done.
