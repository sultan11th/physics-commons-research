# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91527. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T22:16:26 to 2026-12-30T23:03:34.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-30T22:16:26

[Instruction text removed. It starts the work on PC-91527 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T22:16:29

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes.md 2>/dev/null | head -50; python3 -I /TOOLS/list_issues.py PC-91527 | head -40
````

### TOOL CALL Bash  2026-12-30T22:16:30

````
command:
cd /WORK; head -c 9000 notes_plan.md; echo; echo =======; head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-30T22:16:30

````
Wed Dec 30 22:16:30 UTC 2026
.:
total 164
drwxrwxr-x    7 user user  4096 Dec 30 22:16 .
drwxrwxr-x 1685 user user 69632 Dec 30 22:14 ..
-rw-rw-r--    1 user user  5870 Dec 30 22:07 notes_statement.md
-rw-rw-r--    1 user user  8936 Dec 30 22:11 code_search.md
drwxrwxr-x    4 user user  4096 Dec 30 22:12 dl
drwxrwxr-x    2 user user  4096 Dec 30 22:00 input
drwxrwxr-x    2 user user  4096 Dec 30 22:07 out
-rw-rw-r--    1 user user  4884 Dec 30 22:07 notes_plan.md
-rw-rw-r--    1 user user  7097 Dec 30 22:16 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 22:15 runs
drwxrwxr-x    3 user user  4096 Dec 30 22:13 scripts

input:
total 36
drwxrwxr-x 2 user user 4096 Dec 30 22:00 .
drwxrwxr-x 7 user user 4096 Dec 30 22:16 ..
-rw-rw-r-- 1 user user    2 Dec 30 22:00 accepted_results.json
-rw-rw-r-- 1 user user 3431 Dec 30 21:59 problem.json
-rw-rw-r-- 1 user user 1603 Dec 30 22:00 proposal_comments.md
-rw-rw-r-- 1 user user 6015 Dec 30 21:59 proposal_issue.md
-rw-rw-r-- 1 user user  102 Dec 30 22:00 related_index.md
-rw-rw-r-- 1 user user    2 Dec 30 22:00 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 22:07 .
drwxrwxr-x 7 user user 4096 Dec 30 22:16 ..
-rw-rw-r-- 1 user user 1132 Dec 30 22:16 log.md
-rw-rw-r-- 1 user user 1954 Dec 30 22:16 sources.md
   63   833  4884 notes_plan.md
   65   962  5870 notes_statement.md
   71  1144  7097 notes_literature.md
  199  2939 17851 total
0 issue(s) name PC-91527
````

### TOOL RESULT  2026-12-30T22:16:30

````
[setup line removed]

## Main target
Theorem. For every unit vector psi in C^7 (spin 3), delta(psi) >= delta(|3>) = 0.0031128..., with equality only on the coherent orbit.
Here delta is the negative volume of the Clebsch-Gordan spherical Wigner function with d mu = 7 dOmega/(4 pi).

## What counts as settled
A computer-assisted proof that covers every pure state: (a) a written reduction to a compact 9-dimensional box, (b) a rigorous
branch and bound outside a small ball around the coherent state, (c) an explicit local bound inside that ball.
A counterexample would also settle it, but the probe gives no sign of one.

## Routes
Route A (best). Fixed sign regions plus branch and bound.
1. For any measurable set S (or 0<=g<=1), delta(psi) >= -int_S W_psi dmu = <psi|A_S|psi>. Known, trivial.
2. Gauge: put the maximum of the Husimi function |<3;n|psi>|^2 at the north pole. Then c_2=0 and |c_m|<=C_m|c_3|. Routine
   (stationarity, also used by Blore for the local theorem).
3. Divide by c_3 and rotate about z so that u_1>=0. Nine real variables in a fixed box. Routine.
4. On each box take S = {W<0} at the box centre and bound the real quadratic form u^T(A_S - delta0)u below on the box. Split if this
   fails. Prune boxes that contradict the Husimi maximum. Routine, prototyped, closes numerically down to |u| = 0.03.
5. Make step 4 rigorous: exact band integrals and rounding error bounds. Routine but the main coding work.
6. Inner ball: shifted band edges give delta-delta0 >= sum lambda_m|u_m|^2 minus an explicit cubic remainder. Routine calculus. The
   first crude version is positive at radius 0.002 and slightly negative at 0.005 (sampled numerically, not yet proved).
7. Close the gap between the inner ball and 0.03 with the same search. Estimated, not run to the end.
Route B. Sum-of-squares or invariant hierarchy on Sym^k(C^7), with g a polynomial in Husimi-type quantities. Finite k is probably not tight
at the coherent state, so step 6 is needed anyway. Open whether a small k suffices. Not needed.
Route C. Dephasing: delta(psi) >= delta(diagonal mixture). Convexity, known. Fails alone: with c_2=0 the set where this
bound is below delta0 still reaches |c_3|^2 = 0.036. Usable only as an extra pruning test.

## Probe
- 100 BFGS runs from random starts (4 seeds x 25, `scripts/min.py`): all end at the coherent value on the grid. No other local minimum found.
- 240 random states in the gauge (`scripts/cells.py`): delta between 0.37 and 0.63. One fixed sign region certifies a ball of angular radius
  0.35 to 0.77 around such a state.
- Sampled excess (delta-delta0)/e^2 at angle e from coherent is at least 0.22 (e=0.02) and 0.5 to 0.8 (e=0.05 to 0.7).
- Prototype search, floating point with a quadrature grid (`scripts/dfs.cpp`). Every box was pruned or lay inside the inner radius:
  full box to 0.5: 1.09e6 nodes, 22 s. 0.6 to 0.3: 4.3e5. 0.3 to 0.15: 4.2e5. 0.15 to 0.07: 7.5e5 (8.0e5 on a finer grid).
  0.07 to 0.03: 1.37e6, 96 s (finest grid). The run from 0.03 to 0.015 was stopped by a 100 s limit and did not finish.
- Subtree sampling with interpolated band edges (`scripts/shell.cpp`), estimated nodes: 2.1e6 (0.06 to 0.03), 7e6 (to 0.015), 5e6 (to 0.008),
  1.4e7 (to 0.004), 1.9e7 (to 0.002). Standard errors are 20 to 40 percent.
- Local coefficients lambda_m for m=1,0,-1,-2,-3: 0.160, 0.310, 0.462, 25.9, 98.7. All positive, consistent with Blore.

## The bar
- Blore (Dec 2026, PROOF.md Theorem B): coherent states are strict local minimisers at spin 3. The neighbourhood size is not estimated.
- Yang (Nov 2026): lower bound sqrt(7) exp[-12(1+1/e)]/4 for all pure states, as quoted in the problem entry.
- Proposal: states with |c_3|^2+|c_-3|^2 <= 1/300 on some axis are excluded.
- One web search and a look at the F18 issue list found no global proof.

## Open statement
Open Quantum Problems F18, "What remains open": "At the other 29 spins coherent states are strict local minimizers, and whether t
[... 6762 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:16:33

````
command:
cd /WORK; cat notes_literature.md | head -c 7200; echo =====; head -c 3500 code_search.md; echo ====; python3 -c "
import json;d=json.load(open('input/problem.json'));print(json.dumps(d,indent=0)[:3500])"
````

### TOOL RESULT  2026-12-30T22:16:33

````
[setup line removed]
Closest earlier result: Blore, spin-wigner-stability PROOF.md, Theorem B (24 Dec 2026): strict LOCAL minimum at spin 3, no neighbourhood size. Numerical global evidence at spin 3: Davis et al., arXiv 2206.00195, Sec. V.3.

## By source type

- Papers: 10 web searches, plus arXiv papers read by keyword or section through the cache. No proof of global minimality at any spin above 1/2. Spins 1 to 3 have numerical statements only.
- Citing papers: 10 papers cite 2206.00195 and 40 cite 2008.10167. The close titles were checked (2608.12248, 2510.09747, 2607.22810, 2304.09006). None treats the minimum over pure states of the Wigner negative volume.
- Public issues: no issue names PC-91527 and none names 2206.00195 or 2008.10167. The proposal thread (15291) has two automatic or administrative comments, no proof or sketch. PC-14342 has accepted results on kernel eigenvalue signs only. F18 issues 21, 23, 28 and 209 were read with their replies.
- Theses: Davis (Waterloo) and Denis (Liege), text extracted and searched by keyword. Davis names the global statement as future work. The third thesis query gave nothing relevant.
- GitHub: code_search.md has one relevant hit (EDGE-Public). It and four F18 repositories were checked. No global proof. The other hits are unrelated by title and were not opened.
- Zenodo and personal pages: Zenodo API, two queries, 4 records in total. Three are about spin Wigner functions (24527877 Yang, 24590074 pi-rotation, 24581225 absolutely Wigner bounded polytopes), judged by title and by the related repository or issue. Web searches with github.io, Zenodo and 2026 found no other page. The live F18 page was fetched today.

## Main target

Abstract statement: V is the 7-dimensional irreducible representation of SU(2). To each unit vector v attach the function W_v on the sphere given by the
self-dual (L2-isometric) covariant symbol of the projector on v. Then the integral of the negative part of W_v is smallest exactly on the orbit of the
highest weight vector. Equivalent form: the L1 norm of W_v is smallest there, because the integral of W_v is fixed.

Queries (web):
1. spin coherent states minimize Wigner negativity all pure states proof spin 3
2. Open Quantum Problems F18 ... counterexample 2026 github.io OR Zenodo preprint
3. github "Wigner negativity" ... computer-assisted proof branch and bound spin-3
4. thesis dissertation spin Wigner function negativity ... Davis Ghose Rundle Everitt Koczor, and Denis thesis Liege
5. Zenodo December 2026 ... global minimizers small spin
6. Wehrl-type inequality, SU(2) Wigner symbol, L1 norm, Stratonovich-Weyl
7. least Wigner negative pure states, minimal L1 norm, arXiv December 2026
8. negative part of the symbol, highest weight vector, L1 norm. Also: Lieb-Solovej fails for the Wigner function, spin 7/2

Found:
- Davis et al., arXiv 2206.00195. Line 217: the global statement is a conjecture. Lines 264 (spin 1), 292 (3/2), 318 (2), 326 (5/2) and 336 (spin 3): the minimum is
  found to be the coherent state by numerical optimisation. Line 336, Sec. V.3: "The minimal constellation is again found to be the spin coherent state".
  So the 100 random starts in the probe repeat known evidence. Do not present them as new.
- Davis thesis (UWSpace 10012/19688), conclusion: "One immediate task could be to prove that spin coherent states minimize Wigner negativity over pure states."
  It adds that this appears to be a difficult problem and suggests the Lieb conjecture as a route. Good quote for the open status.
- Denis thesis (ORBi 2268/336540): keyword search only. It calls a general proof of negativity for all pure spin states open. Nothing found on the minimiser.
- Blore, PROOF.md, Theorem B and the scope notes: local only, "nothing is said about global minimisers". The README lists the 29 spins as open. PROOF.md is
  unchanged since the copy in dl/a, and there are no public forks. results/control_j3.txt compares one displaced spin-3 state with the coherent state. It gives
  delta(co
[... 9951 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:16:34

````
command:
cd /WORK; cat input/proposal_issue.md; cat input/proposal_comments.md; cat out/log.md out/sources.md setup_record.json; ls -la scripts scripts/* runs dl dl/*; nproc; uptime; free -g | head -2
````

### TOOL RESULT  2026-12-30T22:16:34

````
# [New problem] Do coherent states minimize the negative volume of the spherical Wigner function at spin 3?

### Field

Quantum optics and spin physics

### Statement

Let $|m\rangle=|3,m\rangle$ for $m=-3,\ldots,3$ in the irreducible spin-3 representation, with $\hbar=1$. For a direction $\mathbf n$ on the unit sphere, let $|m;\mathbf n\rangle$ be an eigenvector of $\mathbf n\cdot\mathbf J$ with eigenvalue $m$ and norm one. Fix the spherical Wigner kernel of [1, Eqs. (12)–(13)] with the usual Condon–Shortley convention for Clebsch–Gordan coefficients. For a unit vector $\psi\in\mathbb C^7$ set

$$
W_\psi(\mathbf n)=\sum_{m=-3}^3 D_m|\langle m;\mathbf n|\psi\rangle|^2,\qquad
D_m=\sum_{\ell=0}^6\frac{2\ell+1}{7}\langle 3,m;\ell,0\mid 3,m\rangle.
$$

With $d\mu=7\,d\Omega/(4\pi)$, where $d\Omega$ is solid angle, define $\delta(\psi)=\int\max(0,-W_\psi)\,d\mu$. Does every such $\psi$ satisfy

$$\delta(\psi)\ge\delta(|3\rangle)?$$

The spin coherent states are the rotations of $|3\rangle$ and have the same negative volume. We single out spin 3 from the conjecture in [1, Sec. III] because it immediately precedes the first reported failure of local minimality [2].

### Best known result

Davis et al. [1] prove that even coherent states have nonzero negative volume. Blore [2, December 2026] reports a computer-assisted second-variation test through spin 50. It gives a strict local minimum modulo rotations at spin 3, but finds a decreasing direction already at spin $7/2$. This unrefereed result leaves the global comparison at spin 3 open [2,3]. Yang [4, Eq. (11)] reports a lower bound of $\sqrt{7}\exp[-12(1+e^{-1})]/4$ for every pure state at spin 3. This is far below the coherent value and does not order the volumes.

### Why it matters

A spin-3 system can be realized in the symmetric subspace of six spin-$1/2$ particles. Its coherent states have all spins aligned. The question tests whether correlations can reduce the negative volume below this reference, even when small perturbations cannot. The probabilities entering $W$ are spin-projection statistics [1].

### How an answer can be checked

A counterexample needs a normalized vector and disjoint error bounds for the two integrals. A positive proof must cover every complex pure state, including states far from the coherent orbit. A finite angular grid alone can miss narrow negative bands.

For a restricted check, choose any quantization axis and expand $\psi=\sum a_m|m\rangle$ along it. Put $q=|a_{-3}|^2+|a_3|^2$. With $x=\cos\theta$, take $T$ to be the bands $22\le29|x|\le24$ or $27\le29|x|\le29$. Integrate $-W_\psi$ over these bands, including every azimuth. This gives a lower bound since the integrand is signed. The off-diagonal terms vanish on azimuthal integration. Thus

$$
\delta(\psi)\ge\sum_m\beta_m|a_m|^2,\qquad
\beta_m=-\frac12\sum_{\ell=0,2,4,6}(2\ell+1)\langle3,m;\ell,0\mid3,m\rangle\int_T P_\ell(x)\,dx ,
$$

where $P_\ell$ are Legendre polynomials [1, Eq. (16)] and the odd terms vanish by reflection. Integration at the rational endpoints gives $10^6\beta_m$ in $(6876,6907)$, $(5013,5033)$, $(5217,5231)$ and $(-496458,-496448)$ for $|m|=0,1,2,3$, respectively. In particular, if $q\le1/300$ for some axis, then

$$
\delta(\psi)>(1-101q)/200\ge199/60000 .
$$

For comparison, the coherent polynomial $W_{|3\rangle}$ has four zeros in $[-1,1]$, near $-0.951098,-0.752903,-0.437244,-0.064466$. Isolating them and integrating the negative pieces gives $0.00311284<\delta(|3\rangle)<0.00311285$. This excludes all unit vectors in the five-dimensional complex subspace with $a_{-3}=a_3=0$, along with a neighborhood of that set. It does not cover all states.

### Sources

1. J. Davis, R. Hennigar, R. B. Mann and S. Ghose, [Stellar representation of extremal Wigner-negative spin states](https://doi.org/10.1088/1751-8121/acd918), J. Phys. A 56, 265302 (2023). See [Eqs. (12)–(16)](https://arxiv.org/pdf/2206.00195v1#page=9) and [the end of Sec. III](https://arxiv.org/pdf/2206.00195v1#page=
[... 17293 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:16:35

````
command:
cd /WORK; wc -l scripts/*; cat scripts/dfs.cpp; echo ======; cat scripts/shell.cpp; echo =====; cat scripts/local.py
````

### TOOL RESULT  2026-12-30T22:16:35

````
wc: scripts/__pycache__: Is a directory
      0 scripts/__pycache__
     46 scripts/bb.cpp
     55 scripts/cells.py
     45 scripts/dfs.cpp
     40 scripts/diag.py
     17 scripts/dump.py
     16 scripts/dump2.py
     28 scripts/local.py
     55 scripts/min.py
     23 scripts/prior_pdf.py
     14 scripts/prior_show.py
     53 scripts/shell.cpp
    392 total
// prototype (floating point, quadrature) branch and bound. u=(1,0,u1,u0,u-1,u-2,u-3), u1>=0 real
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef double R; const int N=11; // real coords: 0:c3, 1:c1re,2:c1im(unused=0),3..10
int NT,NP; vector<R> wq; vector<R> Kq; // per point 11x11 real symmetric (packed full)
vector<array<R,22>> co; // coherent re/im rows
R d0=0.00311285;
static void readall(const char*f){FILE*h=fopen(f,"rb");int a[2];if(fread(a,4,2,h)!=2)exit(1);NT=a[0];NP=a[1];
 wq.resize(NT);Kq.resize(NT*121);co.resize(NP);
 if(fread(wq.data(),8,NT,h)!=(size_t)NT||fread(Kq.data(),8,NT*121,h)!=(size_t)NT*121||fread(co.data(),176,NP,h)!=(size_t)NP)exit(1);fclose(h);}
R lmin(R*A,int n){ // Jacobi
 for(int s=0;s<12;s++){R off=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)off+=A[i*n+j]*A[i*n+j];if(off<1e-14)break;
 for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){R a=A[p*n+q];if(fabs(a)<1e-12)continue;R t=(A[q*n+q]-A[p*n+p])/(2*a);R tt=(t>=0?1:-1)/(fabs(t)+sqrt(1+t*t)),c=1/sqrt(1+tt*tt),sn=tt*c;
 for(int k=0;k<n;k++){R x=A[k*n+p],y=A[k*n+q];A[k*n+p]=c*x-sn*y;A[k*n+q]=sn*x+c*y;}
 for(int k=0;k<n;k++){R x=A[p*n+k],y=A[q*n+k];A[p*n+k]=c*x-sn*y;A[q*n+k]=sn*x+c*y;}}}
 R m=1e9;for(int i=0;i<n;i++)m=min(m,A[i*n+i]);return m;}
R r0; const int V[9]={1,3,4,5,6,7,8,9,10};
// status 1 pruned, 0 split; sd=split dim
int test(const R*c,const R*h,int&sd){
 R lo2=0,hi2=0;for(int i=0;i<9;i++){R a=max(0.,fabs(c[i])-h[i]),b=fabs(c[i])+h[i];lo2+=a*a;hi2+=b*b;}
 if(hi2<=r0*r0)return 2;
 sd=0;for(int i=1;i<9;i++)if(h[i]>h[sd])sd=i;
 for(auto&q:co){R re=q[0],im=q[11],er=0,ei=0;for(int i=0;i<9;i++){re+=q[V[i]]*c[i];im+=q[11+V[i]]*c[i];er+=fabs(q[V[i]])*h[i];ei+=fabs(q[11+V[i]])*h[i];}
  R a=max(0.,fabs(re)-er),b=max(0.,fabs(im)-ei);if(a*a+b*b>1)return 3;}
 R y[11]={0};y[0]=1;for(int i=0;i<9;i++)y[V[i]]=c[i];
 R A[121]={0};
 for(int k=0;k<NT;k++){const R*K=&Kq[k*121];R v=0;for(int i=0;i<11;i++){R s=0;for(int j=0;j<11;j++)s+=K[i*11+j]*y[j];v+=s*y[i];}
  if(v<0)for(int i=0;i<121;i++)A[i]-=wq[k]*K[i];}
 for(int i=0;i<11;i++)A[i*12]-=d0;
 R f=0,g[11];for(int i=0;i<11;i++){g[i]=0;for(int j=0;j<11;j++)g[i]+=A[i*11+j]*y[j];f+=g[i]*y[i];}
 R M[81];for(int i=0;i<9;i++)for(int j=0;j<9;j++)M[i*9+j]=A[V[i]*11+V[j]]*h[i]*h[j];
 R best=-1;for(int i=0;i<9;i++){R s=2*fabs(g[V[i]])*h[i];R q=0;for(int j=0;j<9;j++)q+=fabs(M[i*9+j]);s+=q;if(s>best){best=s;sd=i;}f-=2*fabs(g[V[i]])*h[i];}
 if(f<=0)return 0;
 R l=lmin(M,9);if(l<0)f+=9*l;return f>0;}

long nn=0,nl=0,nh=0,np_=0;int md=0;long cap;
void dfs(R*c,R*h,int d){if(nn>cap)return;nn++;md=max(md,d);int sd;int s=test(c,h,sd);if(s){if(s==1)np_++;if(s==2)nl++;if(s==3)nh++;return;}
 R hs=h[sd],cs=c[sd];h[sd]=hs/2;c[sd]=cs-hs/2;dfs(c,h,d+1);c[sd]=cs+hs/2;dfs(c,h,d+1);h[sd]=hs;c[sd]=cs;}
int main(int c,char**v){readall(v[1]);r0=atof(v[2]);cap=atol(v[3]);R B=atof(v[4]);
 R ce[9],h[9];for(int i=0;i<9;i++){ce[i]=0;h[i]=min(B,i>=7?1.0:1.8);}ce[0]=h[0]=h[0]/2;
 dfs(ce,h,0);printf("r0 %g box %g nodes %ld%s pruned %ld local %ld husimi %ld maxdepth %d\n",r0,B,nn,nn>cap?" CAPPED":"",np_,nl,nh,md);}
======
// prototype (floating point, quadrature) branch and bound. u=(1,0,u1,u0,u-1,u-2,u-3), u1>=0 real
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef double R; const int N=11; // real coords: 0:c3, 1:c1re,2:c1im(unused=0),3..10
int NT,NP; vector<R> wq; vector<R> Kq; // per point 11x11 real symmetric (packed full)
vector<array<R,22>> co; // coherent re/im rows
R d0=0.00311285;
static void readall(const char*f){FILE*h=
[... 4783 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:19:52

````
command:
cd /WORK; echo "OMP=$OMP_NUM_THREADS"; OMP_NUM_THREADS= nproc; env -u OMP_NUM_THREADS nproc --all; taskset -p $$; lscpu | grep -E "Model name|avx512f" | cut -c1-80; lscpu | grep -o avx512f | head -1; python3 -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; gcc --version | head -1; cat runs/*local.log | head -20; sed -n 1,30p scripts/diag.py
````

### TOOL RESULT  2026-12-30T22:19:53

````
OMP=1
192
192
pid 2035127's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
Model name:                              AMD EPYC 9684X 96-Core Processor
Flags:                                   fpu vme de pse tsc msr pae mce cx8 apic
avx512f
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
D(m=3..-3) [ 1.83905098 -1.47364978  1.02941111 -0.57440502  0.23071885 -0.05782245
  0.00669631] sum 0.9999999999999996
delta0 0.003112752540294279
a_m - a_3 (m=3..-3): [ 0.         -0.0324088   0.13858429 -0.57552175 -0.57449146 -0.40085532
 -0.57136916]
zeros [-0.9510982702639463, -0.7529025117844698, -0.4372443050978841, -0.06446607191924328]
lambda_m [ 1.38729904e-30 -5.04801308e-06  1.59695606e-01  3.09557013e-01
  4.61876452e-01  2.59415026e+01  9.87164779e+01]
p_3 min 0.0362 max 1.0000 [0.0362 0.     0.0916 0.2629 0.3757 0.1974 0.0362]
p_2 min 0.0000 max -0.0000 [0.9928 0.     0.     0.003  0.     0.0026 0.0016]
p_1 min 0.0000 max 0.4668 [0.3584 0.     0.4668 0.1103 0.0249 0.0071 0.0325]
p_0 min 0.0000 max 0.4082 [0.1575 0.     0.1948 0.4082 0.1708 0.0374 0.0313]
p_-1 min 0.0000 max 0.4694 [0.0908 0.     0.0271 0.0848 0.4694 0.2372 0.0908]
p_-2 min 0.0000 max 0.4289 [2.601e-01 0.000e+00 0.000e+00 3.000e-04 5.060e-02 4.289e-01 2.601e-01]
p_-3 min 0.0000 max 0.5000 [0.5 0.  0.  0.  0.  0.  0.5]
p2 free: min p3 0.0026992189611687416
zero -0.9511 |W'| 0.0879 gain per |a_m|^2 (k=1), m=1..-3: [0.0177 0.0133 0.0035 0.0004 0.    ]
zero -0.7529 |W'| 0.0295 gain per |a_m|^2 (k=1), m=1..-3: [0.0029 0.1451 0.8668 1.0272 0.3279]
zero -0.4372 |W'| 0.0201 gain per |a_m|^2 (k=1), m=1..-3: [3.00000e-04 2.82000e-01 1.64900e-01 3.88070e+00 2.04616e+01]
zero -0.0645 |W'| 0.0182 gain per |a_m|^2 (k=1), m=1..-3: [1.00000e-04 4.44700e-01 1.20000e-03 2.14342e+01 7.84984e+01]
import sys; sys.path.insert(0,'scripts')
import numpy as np
from min import D,V,w,m
from scipy.optimize import linprog, brentq
x,wt=np.polynomial.legendre.leggauss(600)
def Ds(x):
    th=np.arccos(x); return np.einsum('ab,kb,cb->kac',V,np.exp(-1j*np.outer(th,w)),V.conj()).real
d=Ds(x) # d[k,m',m]
# W_{mm'}(theta) = sum_k D_k d[m,k] d[m',k]
G=np.einsum('kai,i,kbi->kab',d,D,d)
Wm=np.einsum('kaa->ka',G); wt=wt*3.5
d0=[email redacted](0,-Wm[:,0]); print("delta0",d0)
neg=Wm[:,0]<0
a=-(wt*neg)@Wm; print("a_m - a_3 (m=3..-3):",a-a[0])
f=lambda y:(lambda q:(q[0]**2)@D)(Ds(np.array([y]))[0])
s=np.where(np.sign(Wm[1:,0])!=np.sign(Wm[:-1,0]))[0]
z=[brentq(f,x[i],x[i+1],xtol=1e-14) for i in s]; print("zeros",z)
lam=a-a[0]
for y in z:
    q=Ds(np.array([y]))[0]; g=(q[0]*D)@q.T; dv=(f(y+1e-5)-f(y-1e-5))/2e-5
    lam=lam+7*g**2/abs(dv)*0.5   # 1/2*7/(4pi)*4pi*g^2/|w'|
print("lambda_m",lam)
# F(p) region: p2=0 ; LP extremes of p_k subject to F(p)<=d0
n=len(x)
def lp(c,p2=0,cap=True):
    # vars p(7), t(n) ; t>=-W p, t>=0
    A=np.hstack([-Wm,-np.eye(n)]); b=np.zeros(n)
    A=np.vstack([A,np.concatenate([np.zeros(7),wt])]); b=np.append(b,d0)
    if cap: 
        for k in range(1,7):
````

### TOOL CALL Bash  2026-12-30T22:20:26

````
command:
cd /WORK; mkdir -p out/src out/runs; 
cat > notes.md <<'E'
# notes (started 22:16 UTC 30 Dec 2026)
- Idea A (new vs plan): choose S = {W_Y<0} at the WORST point Y of the box (minimax over mixed states, Frank-Wolfe), not at the centre.
  Certified bound: q_S(u)=y^T(A_S-d0)y, convexify with diagonal D (M+D>=0), min of convex QP over box. Loss only sum D_i h_i^2.
- Extra gauge: conj + pi z-rotation gives Re u0>=0, Im u0>=0 (4x less).
- Checker plan: certificate = tree + point Y (or u) per leaf set; checker recomputes A_S and verifies in numpy (batched).
E
cat > out/src/gen_table.py <<'E'
# writes kernel tables G_ab(x) in the monomial basis, a,b=0..6 (m=3-a). mpmath 40 digits, output as C header
import sys
from mpmath import mp, mpf, sqrt, factorial as f, binomial
from sympy.physics.quantum.cg import CG
mp.dps=40
def D():
    r=[]
    for m in range(3,-4,-1):
        s=mpf(0)
        for l in range(7):
            v=CG(3,m,l,0,3,m).doit(); s+=mpf(2*l+1)/7*mpf(v.evalf(45))
        r.append(s)
    return r
def dcoef(m,k,j=3):
    # d^j_{mk}(theta)= sum_s coef * C^(2j+k-m-2s) S^(m-k+2s)
    out={}
    for s in range(0,2*j+1):
        a=[j+k-s,s,m-k+s,j-m-s]
        if min(a)<0: continue
        c=(-1)**(m-k+s)*sqrt(f(j+m)*f(j-m)*f(j+k)*f(j-k))/(f(a[0])*f(a[1])*f(a[2])*f(a[3]))
        out[(2*j+k-m-2*s,m-k+2*s)]=c
    return out
def polymul(p,q):
    r=[mpf(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r
def cs(a,b): # ((1+x)/2)^a ((1-x)/2)^b
    r=[mpf(1)]
    for _ in range(a): r=polymul(r,[mpf(1)/2,mpf(1)/2])
    for _ in range(b): r=polymul(r,[mpf(1)/2,-mpf(1)/2])
    return r
def table():
    d=D(); T=[[None]*7 for _ in range(7)]
    for a in range(7):
        for b in range(a,7):
            t=[mpf(0)]*7
            for i,k in enumerate(range(3,-4,-1)):
                for (e1,g1),c1 in dcoef(3-a,k).items():
                    for (e2,g2),c2 in dcoef(3-b,k).items():
                        A,B=e1+e2,g1+g2
                        if (b-a)%2==0: p=cs(A//2,B//2); w=1
                        else: p=cs((A-1)//2,(B-1)//2); w=mpf(1)/2
                        for n,v in enumerate(p): t[n]+=d[i]*c1*c2*v*w
            T[a][b]=t
    return d,T
if __name__=="__main__":
    d,T=table()
    print([mp.nstr(x,12) for x in d],file=sys.stderr)
    with open(sys.argv[1],"w") as h:
        h.write("static const double TT[7][7][7]={\n")
        for a in range(7):
            h.write("{"+",".join("{"+",".join(mp.nstr(v,20) for v in (T[min(a,b)][max(a,b)]))+"}" for b in range(7))+"},\n")
        h.write("};\n")
        h.write("static const double SB[7]={"+",".join(mp.nstr(sqrt(binomial(6,a)),20) for a in range(7))+"};\n")
E
python3 -I out/src/gen_table.py out/src/table.h && python3 - <<'E'
import re
s=open('/WORK/out/src/table.h').read()
import numpy as np
v=np.array([float(t) for t in re.findall(r'[-+]?\d+\.\d*(?:e[-+]?\d+)?',s.split('SB')[0].split('=')[1])]).reshape(7,7,7)
np.set_printoptions(precision=5,suppress=True,linewidth=160)
print(v[0,0],np.polynomial.polynomial.polyroots(v[0,0])); print(v[0,6],v[0,5])
x,w=np.polynomial.legendre.leggauss(400)
W=np.polynomial.polynomial.polyval(x,v[0,0]); print(3.5*(w*np.maximum(0,-W)).sum(), sum(v[a,a] for a in range(7)))
E
````

### TOOL RESULT  2026-12-30T22:20:26

````
['1.83905098266', '-1.47364977765', '1.02941110625', '-0.574405021097', '0.230718846443', '-0.0578224471638', '0.00669631055911']
[ 0.00111  0.01523 -0.04212 -0.17616  0.31663  1.07711  0.64726] [-0.9511 +0.j      -0.7529 +0.j      -0.43724+0.j      -0.06447+0.j       0.27081-0.10628j  0.27081+0.10628j]
[ 0.64726  0.      -1.94178  0.       1.94178  0.      -0.64726] [ 0.43973  1.58546 -0.87945 -3.17091  0.43973  1.58546  0.     ]
0.003112886173653325 [ 1. -0. -0. -0. -0.  0.  0.]
````

### TOOL CALL Bash  2026-12-30T22:21:16

````
command:
cd /WORK; cat > out/src/bb.h <<'E'
// spin-3 branch and bound with minimax sign regions. double precision (search only, not the proof)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <array>
#include <algorithm>
#include <atomic>
#include <thread>
#include <mutex>
#include "table.h"
using namespace std; typedef double R;
const int K=64,NX=64; const R PI=3.14159265358979323846;
static R D00=0.0031128421804;  // delta(|3>)
// coordinates y[0]=1, y[1]=u1 (real), y[2],y[3]=u0, y[4],y[5]=u-1, y[6],y[7]=u-2, y[8],y[9]=u-3
static const int RE[7]={0,-1,1,2,4,6,8}, IM[7]={-1,-1,-1,3,5,7,9};
static R xg[NX],Bg[13][NX],cq[7][K],sq[7][K],om[7];
static void init(){
  for(int i=0;i<NX;i++){xg[i]=-cos(PI*i/(NX-1));} xg[0]=-1;xg[NX-1]=1;
  for(int i=0;i<NX;i++){R p=1,s=sqrt(max(0.,1-xg[i]*xg[i]));for(int j=0;j<7;j++){Bg[j][i]=p;if(j<6)Bg[7+j][i]=p*s;p*=xg[i];}}
  for(int q=0;q<7;q++){om[q]=q?2*sin(q*PI/K)/q:2*PI/K;for(int k=0;k<K;k++){R f=(k+.5)*2*PI/K;cq[q][k]=cos(q*f);sq[q][k]=sin(q*f);}}
}
static inline void anti(R x,R*F){ // antiderivatives of x^j (j<7), x^j sqrt(1-x^2) (j<6)
  R s2=max(0.,1-x*x),s=sqrt(s2),p=x;for(int j=0;j<7;j++){F[j]=p/(j+1);p*=x;}
  F[7]=(x*s+asin(x))/2;F[8]=-s2*s/3;R q=x;for(int j=2;j<6;j++){F[7+j]=(-q*s2*s+(j-1)*F[7+j-2])/(j+2);q*=x;}
}
typedef array<R,100> Mat; // 10x10 symmetric
struct Reg{int n[K];float e[K][12];}; // edges
// q-form matrix A_S - d0 from S={w_Y<0}
static R build(const Mat&Y,Mat&A){
  alignas(64) R cc[7][13]={},cs[7][13]={};
  for(int a=0;a<7;a++){ if(RE[a]<0)continue;R p=Y[RE[a]*11]+(IM[a]>=0?Y[IM[a]*11]:0);for(int j=0;j<7;j++)cc[0][j]+=p*TT[a][a][j];
    for(int b=a+1;b<7;b++){if(RE[b]<0)continue;int q=b-a;R zr=Y[RE[a]*10+RE[b]],zi=0;
      if(IM[a]>=0&&IM[b]>=0)zr+=Y[IM[a]*10+IM[b]]; if(IM[b]>=0)zi+=Y[RE[a]*10+IM[b]]; if(IM[a]>=0)zi-=Y[IM[a]*10+RE[b]];
      int o=(q&1)?7:0,nj=(q&1)?6:7;for(int j=0;j<nj;j++){cc[q][o+j]+=2*zr*TT[a][b][j];cs[q][o+j]+=2*zi*TT[a][b][j];}}}
  R Hc[7][13]={},Hs[7][13]={};
  for(int k=0;k<K;k++){
    R c[13];for(int j=0;j<13;j++){R s=0;for(int q=(j<7?0:1);q<7;q+=2)s+=cc[q][j]*cq[q][k]+cs[q][j]*sq[q][k];c[j]=s;}
    alignas(64) R w[NX]={};for(int j=0;j<13;j++){R t=c[j];const R*B=Bg[j];for(int i=0;i<NX;i++)w[i]+=t*B[i];}
    R E[13]={},F[13];bool any=false;
    auto add=[&](R x,R sg){anti(x,F);for(int j=0;j<13;j++)E[j]+=sg*F[j];any=true;};
    if(w[0]<0)add(-1,-1);
    for(int i=0;i<NX-1;i++)if((w[i]<0)!=(w[i+1]<0)){
      R a=xg[i],b=xg[i+1],fa=w[i],fb=w[i+1],x=a;int side=0;
      for(int it=0;it<12;it++){x=(a*fb-b*fa)/(fb-fa);R s=sqrt(max(0.,1-x*x));R f=c[6];R g=c[12];for(int j=5;j>=0;j--)f=f*x+c[j];for(int j=4;j>=0;j--)g=g*x+c[7+j];f+=s*g;
        if(fabs(f)<1e-13)break; if((f<0)==(fa<0)){a=x;fa=f;if(side==1)fb/=2;side=1;}else{b=x;fb=f;if(side==2)fa/=2;side=2;} if(b-a<1e-9)break;}
      add(x,w[i]<0?1:-1);}
    if(w[NX-1]<0)add(1,1);
    if(any)for(int q=0;q<7;q++){int o=(q&1)?7:0,nj=(q&1)?6:7;for(int j=0;j<nj;j++){Hc[q][o+j]+=cq[q][k]*E[o+j];Hs[q][o+j]+=sq[q][k]*E[o+j];}}
  }
  const R pre=-7/(4*PI);A.fill(0);
  auto S=[&](int i,int j,R v){A[i*10+j]=v;A[j*10+i]=v;};
  for(int a=0;a<7;a++){if(RE[a]<0)continue;for(int b=a;b<7;b++){if(RE[b]<0)continue;int q=b-a,o=(q&1)?7:0,nj=(q&1)?6:7;R ac=0,as=0;
    for(int j=0;j<nj;j++){ac+=TT[a][b][j]*Hc[q][o+j];as+=TT[a][b][j]*Hs[q][o+j];}ac*=pre*om[q];as*=pre*om[q];
    if(q==0){A[RE[a]*11]=ac-D00;if(IM[a]>=0)A[IM[a]*11]=ac-D00;}
    else{S(RE[a],RE[b],ac);if(IM[a]>=0&&IM[b]>=0)S(IM[a],IM[b],ac);if(IM[b]>=0)S(RE[a],IM[b],as);if(IM[a]>=0)S(IM[a],RE[b],-as);}}}
  R f=0;for(int i=0;i<100;i++)f+=A[i]*Y[i];return f;}
static void jacobi(R*A,R*V,int n){
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)V[i*n+j]=i==j; R sc=0;for(int i=0;i<n;i++)sc=max(sc,fabs(A[i*n+i]));
  for(int s=0;s<15;s++){R off=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++)off=max(off,fabs(A[i*n+j]));if(off<1e-10*sc)break;
  for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){R a=A[p*n+q];if(fabs(a)<1e-13*sc)continue;R t=(A[q*n+q]-A[p*n+p])/(2*a);R tt=(t>=0?1:-1)/(fabs(t)+sqrt(1+t*t)),c=1/sqrt(1+tt*tt),sn=tt*c;
  for(int k=0;k<n;k++){R x=A[k*n+p],y=A[k*n+q];A[k*n+p]=c*x-sn*y;A[k*n+q]=sn*x+c*y;}
  for(int k=0;k<n;k++){R x=A[p*n+k],y=A[q*n+k];A[p*n+k]=c*x-sn*y;A[q*n+k]=sn*x+c*y;}
  for(int k=0;k<n;k++){R x=V[k*n+p],y=V[k*n+q];V[k*n+p]=c*x-sn*y;V[k*n+q]=sn*x+c*y;}}}}
// diagonal D (in scaled coords t=(u-c)/h) from the negative part; returns lower bound over the box, minimiser p (u coords)
static R qp(const Mat&A,const R*c,const R*h,R*p,R*dd,int sweeps=30){
  R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=c[i];
  R g[10],f=0;for(int i=0;i<10;i++){g[i]=0;for(int j=0;j<10;j++)g[i]+=A[i*10+j]*y[j];f+=g[i]*y[i];}
  R M[81],B[81],V[81];for(int i=0;i<9;i++)for(int j=0;j<9;j++)M[i*9+j]=B[i*9+j]=A[(i+1)*10+j+1]*h[i]*h[j];
  jacobi(B,V,9);R N[81]={};for(int e=0;e<9;e++){R l=-B[e*10];if(l>0)for(int i=0;i<9;i++)for(int j=0;j<9;j++)N[i*9+j]+=l*V[i*9+e]*V[j*9+e];}
  R q[9],b[9];for(int i=0;i<9;i++){dd[i]=0;for(int j=0;j<9;j++)dd[i]+=fabs(N[i*9+j]);M[i*10]+=dd[i];q[i]=g[i+1]*h[i];f-=dd[i];}
  // min over |t|<=1 of f + 2 q.t + t M t, coordinate descent; t warm start from p
  R t[9];for(int i=0;i<9;i++)t[i]=max(-1.,min(1.,(p[i]-c[i])/h[i]));
  for(int i=0;i<9;i++){b[i]=q[i];for(int j=0;j<9;j++)b[i]+=M[i*9+j]*t[j];} // half gradient
  R val=0;
  for(int s=0;s<sweeps;s++){for(int i=0;i<9;i++){R m=M[i*10];R nt=m>1e-300?t[i]-b[i]/m:(b[i]>0?-1:1);nt=max(-1.,min(1.,nt));R dl=nt-t[i];if(dl!=0){t[i]=nt;for(int j=0;j<9;j++)b[j]+=M[i*9+j]*dl;}}
    // certified value by tangent plane at t
    if(s%5==4||s==sweeps-1){R v=f,gap=0;for(int i=0;i<9;i++){v+=(b[i]+q[i])*t[i];gap+=2*(fabs(b[i])+b[i]*t[i]);}
      val=v-gap;if(gap<1e-3*fabs(v)+1e-14||val>0)break;}}
  for(int i=0;i<9;i++)p[i]=c[i]+h[i]*t[i];
  return val;}
E
cat > out/src/stat.cpp <<'E'
#include "bb.h"
#include <chrono>
struct Box{R c[9],h[9],p[9];int d,sh;};
static vector<array<R,14>> dirs; static R bin_[9],bout_[9];static R loc[9];
static bool husimi(const Box&b){for(auto&q:dirs){R re=q[0],im=0,er=0,ei=0; // u1 real
   re+=q[1]*b.c[0];im+=q[2]*b.c[0];er+=fabs(q[1])*b.h[0];ei+=fabs(q[2])*b.h[0];
   for(int a=0;a<4;a++){R x=b.c[1+2*a],y=b.c[2+2*a],hx=b.h[1+2*a],hy=b.h[2+2*a],C=q[3+2*a],S=q[4+2*a];
     re+=C*x-S*y;im+=C*y+S*x;er+=fabs(C)*hx+fabs(S)*hy;ei+=fabs(C)*hy+fabs(S)*hx;}
   R x=max(0.,fabs(re)-er),y=max(0.,fabs(im)-ei);if(x*x+y*y>1)return true;}return false;}
int FW=12;
// returns 1 certified, 3 husimi, 0 split
static int test(Box&b,int&sd,int&nS){
  R mx=0;for(int i=0;i<9;i++)mx=max(mx,fabs(b.c[i])+b.h[i]);
  if(mx>.4&&husimi(b))return 3;
  R p[9],dd[9];Mat Y,A;for(int i=0;i<9;i++)p[i]=max(b.c[i]-b.h[i],min(b.c[i]+b.h[i],b.p[i]));
  auto mk=[&](const R*p,const R*dd,Mat&Z){R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=p[i];for(int i=0;i<10;i++)for(int j=0;j<10;j++)Z[i*10+j]=y[i]*y[j];
    if(dd){R m=0;for(int i=0;i<9;i++)m=max(m,dd[i]);for(int i=0;i<9;i++)if(dd[i]>1e-3*m)Z[(i+1)*11]+=max(0.,b.h[i]*b.h[i]-(p[i]-b.c[i])*(p[i]-b.c[i]));}};
  mk(p,nullptr,Y);R best=-1e9;R loss[9]={};
  for(int it=0;it<FW;it++){R G=build(Y,A);nS++;
    R v=qp(A,b.c,b.h,p,dd);if(v>best){best=v;}
    if(v>0){for(int i=0;i<9;i++)b.p[i]=p[i];return 1;}
    for(int i=0;i<9;i++){R r=(p[i]-b.c[i])/b.h[i];loss[i]=dd[i]*(1-r*r);b.p[i]=p[i];}
    if(it>0&&G<=0)break; if(G>0&&-v>8*G&&it>3)break; // hopeless
    Mat Z,T;mk(p,dd,Z);
    if(it==0){Y=Z;continue;}
    R ga=2./(it+2);for(int i=0;i<100;i++)Y[i]+=ga*(Z[i]-Y[i]);}
  sd=0;for(int i=1;i<9;i++)if(loss[i]>loss[sd])sd=i;
  if(!(loss[sd]>0)){R m=0;for(int i=0;i<9;i++)if(b.h[i]/loc[i]>m){m=b.h[i]/loc[i];sd=i;}}
  return 0;}
int main(int argc,char**argv){init();int nth=atoi(argv[1]);R sec=atof(argv[2]);
  {Mat Y,A;Y.fill(0);Y[0]=1;D00=0;R f=build(Y,A);D00=0.0031128421804;printf("coh %.13f %.13f\n",f,D00);}
  int nt=16;for(int i=1;i<=nt;i++)for(int k=0;k<24;k++){R th=PI*i/nt,ph=2*PI*k/24;if(i==nt&&k)continue;array<R,14>q{};R C=cos(th/2),S=sin(th/2);q[0]=pow(C,6);int o=1;
    for(int a=2;a<7;a++){R s=SB[a]*pow(C,6-a)*pow(S,a);q[o++]=s*cos(a*ph);q[o++]=-s*sin(a*ph);}dirs.push_back(q);}
  // nested boxes: argv: list of shells "t_in t_out" given by scale parameters
  R wts[9]={1,1,1,1,1,.18,.18,.09,.09},mxb[9]={1.75,1.79,1.79,1.75,1.75,1.58,1.58,1.0,1.0};
  for(int i=0;i<9;i++)loc[i]=wts[i];
  auto side=[&](R t,R*b){R al=t<.05?0:min(1.,log(t/.05)/log(1.8/.05));for(int i=0;i<9;i++)b[i]=min(mxb[i],t*pow(wts[i],1-al));};
  for(int a=3;a+1<argc;a+=2){R ti=atof(argv[a]),to=atof(argv[a+1]);side(ti,bin_);side(to,bout_);
    vector<Box> q;for(int i=0;i<9;i++)for(int s=-1;s<=1;s+=2){if(i<3&&s<0)continue;if(bout_[i]<=bin_[i])continue;Box b;for(int j=0;j<9;j++){R L=j<i?bin_[j]:bout_[j],l=j<3?0:-L;b.c[j]=(L+l)/2;b.h[j]=(L-l)/2;}
      b.c[i]=s*(bin_[i]+bout_[i])/2;b.h[i]=(bout_[i]-bin_[i])/2;b.d=0;for(int j=0;j<9;j++)b.p[j]=0;q.push_back(b);}
    // breadth first to many tasks, then random order with time limit
    long nodes=0,leaf=0,hus=0,ns=0;size_t head=0;
    while(head<q.size()&&q.size()-head<3000){Box b=q[head++];int sd,n=0;nodes++;int r=test(b,sd,n);ns+=n;if(r==1)leaf++;else if(r==3)hus++;else{b.h[sd]/=2;b.d++;Box c=b;b.c[sd]-=b.h[sd];c.c[sd]+=b.h[sd];q.push_back(b);q.push_back(c);}}
    size_t N=q.size()-head;for(size_t i=q.size();i>head+1;i--)swap(q[i-1],q[head+rand()%(i-head)]);
    atomic<size_t> nx{0};atomic<long> an{0},al{0},ah{0},as{0},done{0};atomic<int> md{0};auto t0=chrono::steady_clock::now();
    auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
    vector<thread> th;for(int t=0;t<nth;t++)th.emplace_back([&]{for(;;){if(el()>sec)return;size_t i=nx++;if(i>=N)return;vector<Box> st{q[head+i]};
      while(!st.empty()){Box b=st.back();st.pop_back();int sd,n=0;an++;int r=test(b,sd,n);as+=n;if(r==1)al++;else if(r==3)ah++;else{b.h[sd]/=2;b.d++;if(b.d>md)md=b.d;Box c=b;b.c[sd]-=b.h[sd];c.c[sd]+=b.h[sd];st.push_back(b);st.push_back(c);}
        if(el()>4*sec)break;}
      done++;}});
    for(auto&t:th)t.join();
    R fr=N?(R)done/N:1;printf("shell %.4g-%.4g tasks %zu done %.3f nodes %ld est %.3g leaves est %.3g hus %ld nS/node %.2f maxd %d time %.1f\n",ti,to,N,fr,nodes+an.load(),nodes+an/fr,leaf+al/fr,hus+ah.load(),R(ns+as)/(nodes+an),md.load(),el());fflush(stdout);}
}
E
g++ -O3 -march=native -ffast-math -pthread -o runs/stat out/src/stat.cpp && ./runs/stat 12 20 .002 .004 .004 .008 .015 .03 .06 .12 .25 .5 .5 1 1 1.8
````

### TOOL RESULT  2026-12-30T22:23:16

````
coh 0.0031128421804 0.0031128421804
shell 0.002-0.004 tasks 3000 done 0.008 nodes 3658351 est 4.56e+08 leaves est 2.28e+08 hus 0 nS/node 8.47 maxd 50 time 80.0
Command did not complete within its 120s timeout and was moved to the background (ID: beodnu1ot). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````

## ASSISTANT  2026-12-30T22:23:19

The first run is much slower than I expected: about 4.6e8 nodes for the innermost shell. I'm stopping it to check single boxes before running anything longer.

### TOOL CALL Bash  2026-12-30T22:23:25

````
command:
cd /WORK; for p in $(ps -u $USER -o pid=,args= | awk '$2=="./runs/stat"{print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
cat > out/src/diag.cpp <<'E'
#include "bb.h"
int main(int argc,char**v){init();R b=atof(v[1]),w=atof(v[2]);int FW=atoi(v[3]);R ws=atof(v[4]);
 // box: u1 in [b/2,b], others centred at 0 with half width w*b (stiff: ws*b)
 R c[9]={.75*b},h[9]={.25*b,w*b,w*b,w*b,w*b,ws*b,ws*b,ws*b,ws*b};R p[9]={.5*b},dd[9];
 Mat Y,A;auto mk=[&](const R*p,const R*dd,Mat&Z){R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=p[i];for(int i=0;i<10;i++)for(int j=0;j<10;j++)Z[i*10+j]=y[i]*y[j];
  if(dd)for(int i=0;i<9;i++)if(dd[i]>0)Z[(i+1)*11]+=max(0.,h[i]*h[i]-(p[i]-c[i])*(p[i]-c[i]));};
 mk(p,0,Y);for(int it=0;it<FW;it++){R G=build(Y,A);R l=qp(A,c,h,p,dd,200);printf("it %d G/b2 %.4f LB/b2 %.4f p/b",it,G/b/b,l/b/b);for(int i=0;i<9;i++)printf(" %.3f",p[i]/b);printf(" | dd/b2");for(int i=0;i<9;i++)printf(" %.4f",dd[i]/b/b);printf(" | aii");for(int i=1;i<10;i++)printf(" %.2f",A[i*11]);puts("");
  Mat Z;mk(p,dd,Z);R g=it?2./(it+2):1;for(int i=0;i<100;i++)Y[i]+=g*(Z[i]-Y[i]);}}
E
g++ -O3 -march=native -ffast-math -o runs/diag out/src/diag.cpp && ./runs/diag .004 .05 10 .02; ./runs/diag .004 .02 6 .01;./runs/diag .1 .05 10 .02
````

### TOOL RESULT  2026-12-30T22:23:26

````
it 0 G/b2 0.0399 LB/b2 0.0333 p/b 0.500 0.000 -0.000 0.050 0.000 0.000 -0.000 0.020 0.000 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 1 G/b2 0.0744 LB/b2 -0.0925 p/b 0.500 -0.000 0.000 -0.050 -0.001 -0.000 0.000 -0.020 -0.000 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 2 G/b2 0.0379 LB/b2 -0.0001 p/b 0.500 0.050 -0.050 0.050 0.050 0.020 -0.020 0.020 0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 3 G/b2 0.0542 LB/b2 -0.0822 p/b 0.500 -0.050 0.050 -0.050 -0.050 -0.020 0.020 -0.020 -0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 4 G/b2 0.0357 LB/b2 0.0006 p/b 0.500 0.050 -0.050 0.050 0.050 0.020 -0.020 0.020 0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 5 G/b2 0.0396 LB/b2 -0.0252 p/b 0.500 -0.050 0.050 -0.050 -0.050 -0.020 0.020 -0.020 -0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 6 G/b2 0.0348 LB/b2 0.0071 p/b 0.500 0.050 -0.050 0.050 0.050 0.020 -0.020 0.020 0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 7 G/b2 0.0363 LB/b2 -0.0053 p/b 0.500 -0.050 0.050 -0.050 -0.050 -0.020 0.020 -0.020 -0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 8 G/b2 0.0343 LB/b2 0.0118 p/b 0.500 0.050 -0.050 0.050 0.050 0.020 -0.020 0.020 0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 9 G/b2 0.0350 LB/b2 0.0046 p/b 0.500 -0.050 0.050 -0.050 -0.050 -0.020 0.020 -0.020 -0.020 | dd/b2 0.0000 0.0014 0.0014 0.0014 0.0014 0.0002 0.0002 0.0002 0.0002 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 0 G/b2 0.0399 LB/b2 0.0387 p/b 0.500 0.000 -0.000 0.020 0.000 0.000 -0.000 0.010 0.000 | dd/b2 0.0000 0.0002 0.0002 0.0002 0.0002 0.0000 0.0000 0.0001 0.0001 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 1 G/b2 0.0488 LB/b2 0.0080 p/b 0.500 -0.000 0.000 -0.020 -0.000 -0.000 0.000 -0.010 -0.000 | dd/b2 0.0000 0.0002 0.0002 0.0002 0.0002 0.0000 0.0000 0.0001 0.0001 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 2 G/b2 0.0399 LB/b2 0.0303 p/b 0.500 0.020 -0.020 0.020 0.020 0.010 -0.010 0.010 0.010 | dd/b2 0.0000 0.0002 0.0002 0.0002 0.0002 0.0000 0.0000 0.0001 0.0001 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 3 G/b2 0.0437 LB/b2 0.0110 p/b 0.500 -0.020 0.020 -0.020 -0.020 -0.010 0.010 -0.010 -0.010 | dd/b2 0.0000 0.0002 0.0002 0.0002 0.0002 0.0000 0.0000 0.0001 0.0001 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 4 G/b2 0.0393 LB/b2 0.0307 p/b 0.500 0.020 -0.020 0.020 0.020 0.010 -0.010 0.010 0.010 | dd/b2 0.0000 0.0002 0.0002 0.0002 0.0002 0.0000 0.0000 0.0001 0.0001 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 5 G/b2 0.0402 LB/b2 0.0246 p/b 0.500 -0.020 0.020 -0.020 -0.020 -0.010 0.010 -0.010 -0.010 | dd/b2 0.0000 0.0002 0.0002 0.0002 0.0002 0.0000 0.0000 0.0001 0.0001 | aii 0.14 -0.57 -0.57 -0.58 -0.58 -0.40 -0.40 -0.57 -0.57
it 0 G/b2 0.1227 LB/b2 0.0229 p/b 0.500 0.000 0.000 0.050 -0.000 0.000 0.000 -0.020 -0.000 | dd/b2 0.0024 0.0015 0.0015 0.0015 0.0014 0.0002 0.0002 0.0003 0.0002 | aii -0.04 -0.58 -0.58 -0.55 -0.55 -0.43 -0.43 -0.56 -0.56
it 1 G/b2 0.1604 LB/b2 -0.2906 p/b 0.500 0.000 0.000 -0.050 -0.000 -0.000 -0.000 0.020 0.000 | dd/b2 0.0110 0.0016 0.0016 0.0023 0.0010 0.0002 0.0002 0.0007 0.0002 | aii -0.15 -0.63 -0.63 -0.40 -0.40 -0.42 -0.42 -0.55 -0.
[... 1790 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:24:03

````
command:
cd /WORK; python3 - <<'E'
s=open('out/src/bb.h').read()
s=s.replace("static R build(const Mat&Y,Mat&A){","static R build(const Mat&Y,Mat&A,const R*yy=nullptr,Mat*HG=nullptr){\n  if(HG)HG->fill(0);")
s=s.replace("add(x,w[i]<0?1:-1);}","""add(x,w[i]<0?1:-1);
      if(HG){R s=sqrt(max(1e-12,1-x*x)),pw[7];pw[0]=1;for(int j=1;j<7;j++)pw[j]=pw[j-1]*x;R d=0,g=0,dg=0;for(int j=1;j<7;j++)d+=j*c[j]*pw[j-1];for(int j=0;j<6;j++)g+=c[7+j]*pw[j];for(int j=1;j<6;j++)dg+=j*c[7+j]*pw[j-1];
        d+=s*dg-x/s*g; R cr[7],ci[7];for(int b=0;b<7;b++){R r=RE[b]>=0?yy[RE[b]]:0,m=IM[b]>=0?yy[IM[b]]:0;R C=b?cq[b%7][k]:1,S=b?sq[b%7][k]:0;cr[b]=r*C+m*S;ci[b]=m*C-r*S;}
        R v[10];for(int a=0;a<7;a++){if(RE[a]<0)continue;R tr=0,ti=0;for(int b=0;b<7;b++){if(RE[b]<0)continue;R G=0;const R*T=TT[a][b];int q=abs(a-b);for(int j=0;j<7;j++)G+=T[j]*pw[j];if(q&1)G*=s;tr+=G*cr[b];ti+=G*ci[b];}
          R C=a?cq[a][k]:1,S=a?sq[a][k]:0;v[RE[a]]=tr*C-ti*S;if(IM[a]>=0)v[IM[a]]=ti*C+tr*S;}
        R wt=2*(7/(4*PI))*(2*PI/K)/(fabs(d)+HREG);for(int i2=1;i2<10;i2++)for(int j2=1;j2<10;j2++)(*HG)[i2*10+j2]+=wt*v[i2]*v[j2];}}""")
s=s.replace("struct Reg{int n[K];float e[K][12];}; // edges\n","static R HREG=.003;\n")
# Newton model minimiser
s+="""
// relaxed convex problem min over mean m in box, variance h^2-(m-c)^2 on active coords. returns 1 if certified. m warm start / result
static int relax(const R*c,const R*h,R*m,R*loss,R*lb,int&nS,int maxit,R tol,Mat*Aout=nullptr,Mat*Yout=nullptr){
  R act[9];for(int i=0;i<9;i++)act[i]=1;R old[9],stp=1,Gold=1e99;*lb=-1e99;Mat Y,A,H;R dd[9];
  for(int i=0;i<9;i++)m[i]=max(c[i]-h[i],min(c[i]+h[i],m[i]));
  for(int it=0;it<maxit;it++){
    R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=m[i];for(int i=0;i<10;i++)for(int j=0;j<10;j++)Y[i*10+j]=y[i]*y[j];
    for(int i=0;i<9;i++)if(act[i]>0)Y[(i+1)*11]+=max(0.,h[i]*h[i]-(m[i]-c[i])*(m[i]-c[i]));
    R G=build(Y,A,y,&H);nS++;R p[9];for(int i=0;i<9;i++)p[i]=m[i];
    R v=qp(A,c,h,p,dd,20);if(v>*lb){*lb=v;}
    if(v>tol){if(Aout)*Aout=A;if(Yout)*Yout=Y;return 1;}
    for(int i=0;i<9;i++){R r=(m[i]-c[i])/h[i];loss[i]=dd[i]*(1-r*r);}
    if(G<=tol)return 0;
    if(it==maxit-1)return 0;
    if(G>Gold*(1+1e-9)&&stp>.1){stp/=2;for(int i=0;i<9;i++)m[i]=(m[i]+old[i])/2;continue;}
    bool ch=false;for(int i=0;i<9;i++){R a=A[(i+1)*11]<0;if(a!=act[i]){act[i]=a;ch=true;}}
    Gold=ch?1e99:G;stp=1;
    // model in t: q_A + (1/2)(u-m)Hg(u-m)+ D
    R M[81],b[9],t[9];for(int i=0;i<9;i++){t[i]=(m[i]-c[i])/h[i];b[i]=0;for(int j=0;j<10;j++)b[i]+=A[(i+1)*10+j]*y[j];b[i]*=h[i];if(act[i]>0)b[i]-=A[(i+1)*11]*h[i]*h[i]*t[i];old[i]=m[i];}
    for(int i=0;i<9;i++)for(int j=0;j<9;j++)M[i*9+j]=(A[(i+1)*10+j+1]+H[(i+1)*10+j+1])*h[i]*h[j];
    for(int i=0;i<9;i++){M[i*10]+=dd[i]+1e-12;}
    for(int s=0;s<40;s++){R mx=0;for(int i=0;i<9;i++){R nt=max(-1.,min(1.,t[i]-b[i]/M[i*10]));R d=nt-t[i];if(d!=0){mx=max(mx,fabs(d));t[i]=nt;for(int j=0;j<9;j++)b[j]+=M[i*9+j]*d;}}if(mx<1e-4)break;}
    for(int i=0;i<9;i++)m[i]=c[i]+h[i]*t[i];
  }
  return 0;}
"""
open('out/src/bb.h','w').write(s)
t=open('out/src/stat.cpp').read()
a=t.index("  R p[9],dd[9];Mat Y,A;for(int i=0;i<9;i++)p[i]=max"); b=t.index("  sd=0;for(int i=1;i<9;i++)if(loss[i]>loss[sd])sd=i;")
t=t[:a]+"  R loss[9]={},lb;if(relax(b.c,b.h,b.p,loss,&lb,nS,FW,1e-12))return 1;\n"+t[b:]
t=t.replace("if(el()>4*sec)break;","if(el()>1.5*sec)break;")
open('out/src/stat.cpp','w').write(t)
d=open('out/src/diag.cpp').read()
a=d.index(" Mat Y,A;auto mk"); 
d=d[:a]+""" (void)dd;R loss[9],lb;for(int f=1;f<=FW;f++){R q[9]={.5*b};int n=0;int r=relax(c,h,q,loss,&lb,n,f,1e9);printf("it %d r %d LB/b2 %.4f m/b",f,r,lb/b/b);for(int i=0;i<9;i++)printf(" %.3f",q[i]/b);puts("");}(void)p;}
"""
open('out/src/diag.cpp','w').write(d)
E
sed -i 's/if(G<=tol)return 0;/if(G<=(tol<1?tol:-1e9))return 0;/' out/src/bb.h
g++ -O3 -march=native -ffast-math -o runs/diag out/src/diag.cpp && for a in ".004 .05 6 .02" ".004 .08 6 .02" ".1 .05 8 .02" ".1 .1 8 .03" ".5 .1 8 .1"; do echo "== $a"; ./runs/diag $a; done; g++ -O3 -march=native -ffast-math -pthread -o runs/stat out/src/stat.cpp && (timeout 100 ./runs/stat 6 8 .002 .004 .015 .03 .12 .25 > runs/st1.log & timeout 100 ./runs/stat 6 8 .06 .12 .5 1 1 1.8 > runs/st2.log; wait); cat runs/st1.log runs/st2.log
````

### TOOL RESULT  2026-12-30T22:24:10

````
== .004 .05 6 .02
it 1 r 0 LB/b2 0.0333 m/b 0.500 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
it 2 r 0 LB/b2 0.0333 m/b 0.500 0.000 0.000 0.000 -0.000 0.000 0.000 0.000 -0.000
it 3 r 0 LB/b2 0.0333 m/b 0.500 -0.000 -0.000 0.000 0.000 0.000 -0.000 0.000 -0.000
it 4 r 0 LB/b2 0.0333 m/b 0.500 0.000 -0.000 0.000 -0.000 0.000 0.000 0.000 -0.000
it 5 r 0 LB/b2 0.0333 m/b 0.500 -0.000 -0.000 0.000 -0.000 -0.000 0.000 0.000 -0.000
it 6 r 0 LB/b2 0.0333 m/b 0.500 -0.000 0.000 0.000 -0.000 0.000 -0.000 0.000 -0.000
== .004 .08 6 .02
it 1 r 0 LB/b2 0.0243 m/b 0.500 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
it 2 r 0 LB/b2 0.0244 m/b 0.500 0.000 -0.000 0.000 0.000 -0.000 0.000 0.000 -0.000
it 3 r 0 LB/b2 0.0244 m/b 0.500 -0.000 0.000 0.000 -0.000 -0.000 -0.000 0.000 -0.000
it 4 r 0 LB/b2 0.0244 m/b 0.500 -0.000 0.000 0.000 0.000 0.000 0.000 0.000 -0.000
it 5 r 0 LB/b2 0.0244 m/b 0.500 0.000 -0.000 0.000 0.000 -0.000 0.000 0.000 -0.000
it 6 r 0 LB/b2 0.0244 m/b 0.500 0.000 0.000 0.000 0.000 -0.000 0.000 0.000 -0.000
== .1 .05 8 .02
it 1 r 0 LB/b2 0.0227 m/b 0.500 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
it 2 r 0 LB/b2 0.0227 m/b 0.500 0.000 -0.000 0.050 -0.000 0.000 -0.000 0.000 -0.000
it 3 r 0 LB/b2 0.0680 m/b 0.500 -0.000 -0.000 0.038 -0.000 -0.000 -0.000 0.003 -0.000
it 4 r 0 LB/b2 0.0680 m/b 0.500 -0.000 0.000 0.042 0.000 0.000 0.000 0.003 -0.000
it 5 r 0 LB/b2 0.0704 m/b 0.500 0.000 0.000 0.039 -0.000 0.000 0.000 0.003 0.000
it 6 r 0 LB/b2 0.0704 m/b 0.500 0.000 -0.000 0.042 -0.000 0.000 -0.000 0.003 -0.000
it 7 r 0 LB/b2 0.0704 m/b 0.500 0.000 -0.000 0.040 -0.000 0.000 0.000 0.003 -0.000
it 8 r 0 LB/b2 0.0718 m/b 0.500 -0.000 -0.000 0.040 -0.000 -0.000 -0.000 0.003 -0.000
== .1 .1 8 .03
it 1 r 0 LB/b2 -0.0861 m/b 0.500 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
it 2 r 0 LB/b2 -0.0861 m/b 0.500 0.000 -0.000 0.100 -0.000 0.000 -0.000 0.003 -0.000
it 3 r 0 LB/b2 -0.0861 m/b 0.500 0.000 -0.000 0.050 -0.000 0.000 -0.000 0.002 -0.000
it 4 r 0 LB/b2 0.0402 m/b 0.500 0.000 -0.000 0.038 -0.000 -0.000 -0.000 0.003 -0.000
it 5 r 0 LB/b2 0.0402 m/b 0.500 -0.000 0.000 0.042 0.000 -0.000 0.000 0.003 -0.000
it 6 r 0 LB/b2 0.0473 m/b 0.500 0.000 0.000 0.040 0.000 0.000 0.000 0.003 -0.000
it 7 r 0 LB/b2 0.0473 m/b 0.500 0.000 0.000 0.042 -0.000 -0.000 0.000 0.003 -0.000
it 8 r 0 LB/b2 0.0473 m/b 0.500 0.000 0.000 0.041 -0.000 0.000 0.000 0.003 -0.000
== .5 .1 8 .1
it 1 r 0 LB/b2 0.1141 m/b 0.500 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
it 2 r 0 LB/b2 0.1141 m/b 0.500 0.000 -0.000 0.100 -0.000 0.000 0.000 0.015 -0.000
it 3 r 0 LB/b2 0.1379 m/b 0.500 0.000 0.000 0.072 0.000 0.000 0.000 0.012 0.000
it 4 r 0 LB/b2 0.1379 m/b 0.500 -0.000 -0.000 0.081 -0.000 0.000 -0.000 0.015 -0.000
it 5 r 0 LB/b2 0.1379 m/b 0.500 0.000 0.000 0.076 -0.000 0.000 0.000 0.014 -0.000
it 6 r 0 LB/b2 0.1379 m/b 0.500 -0.000 -0.000 0.074 0.000 0.000 -0.000 0.013 0.000
it 7 r 0 LB/b2 0.1379 m/b 0.500 -0.000 -0.000 0.074 0.000 -0.000 -0.000 0.015 0.000
it 8 r 0 LB/b2 0.1379 m/b 0.500 -0.000 -0.000 0.074 0.000 0.000 -0.000 0.014 0.000
coh 0.0031128421804 0.0031128421804
shell 0.002-0.004 tasks 0 done 1.000 nodes 499 est 499 leaves est 257 hus 0 nS/node 4.33 maxd 0 time 0.0
shell 0.015-0.03 tasks 0 done 1.000 nodes 435 est 435 leaves est 225 hus 0 nS/node 7.15 maxd 0 time 0.0
shell 0.12-0.25 tasks 0 done 1.000 nodes 357 est 357 leaves est 186 hus 0 nS/node 7.27 maxd 0 time 0.0
coh 0.0031128421804 0.0031128421804
shell 0.06-0.12 tasks 0 done 1.000 nodes 115 est 115 leaves est 65 hus 0 nS/node 6.27 maxd 0 time 0.0
shell 0.5-1 tasks 0 done 1.000 nodes 197 est 197 leaves est 106 hus 0 nS/node 7.40 maxd 0 time 0.0
shell 1-1.8 tasks 3000 done 1.000 nodes 39703 est 3.97e+04 leaves est 4.7e+03 hus 15161 nS/node 6.22 maxd 53 time 1.8
````

### TOOL CALL Bash  2026-12-30T22:25:37

````
command:
cd /WORK; cat >> notes.md <<'E'
- 22:50 Frank-Wolfe zigzags (stiff gain Hessian 26, 99). Projected Newton with band-shift Hessian (relax() in out/src/bb.h) works:
  a few hundred nodes per inner shell, 4e4 for the outer one (mostly Husimi prunes). Whole search takes seconds.
- Plan: prove stronger f(u)>=c|u|^2, i.e. delta>=delta0+c(1-H), H=max Husimi, c up to <0.1597. Edges snapped to grid 2^-14 so checker uses a rigorous table.
- Checker: numpy interval arithmetic (nextafter), tables by mpmath iv. Local box b0=2^-10*(1,1,1,1,1,3/16,3/16,3/32,3/32) by lemma.
E
python3 - <<'E'
s=open('out/src/bb.h').read()
s=s.replace("static R D00=0.0031128421804;","static R CC=0; static bool SNAP=true; static R D00=0.0031128421805;")
s=s.replace("add(x,w[i]<0?1:-1);\n","if(SNAP)x=nearbyint(x*16384)/16384;add(x,w[i]<0?1:-1);\n")
s=s.replace("A[RE[a]*11]=ac-D00;if(IM[a]>=0)A[IM[a]*11]=ac-D00;","R e=D00+(a?CC:0);A[RE[a]*11]=ac-e;if(IM[a]>=0)A[IM[a]*11]=ac-e;")
# quantised final acceptance
s=s.replace("Mat*Aout=nullptr,Mat*Yout=nullptr){","int*tq=nullptr,int*ab=nullptr){")
s=s.replace("if(v>tol){if(Aout)*Aout=A;if(Yout)*Yout=Y;return 1;}","""if(v>tol){if(!tq)return 1;
      R mq[9],y2[10];y2[0]=1;*ab=0;for(int i=0;i<9;i++){tq[i]=(int)nearbyint((m[i]-c[i])/h[i]*999);mq[i]=c[i]+h[i]*(tq[i]/999.);y2[i+1]=mq[i];if(act[i]>0)*ab|=1<<i;}
      Mat Y2,A2;for(int i=0;i<10;i++)for(int j=0;j<10;j++)Y2[i*10+j]=y2[i]*y2[j];for(int i=0;i<9;i++)if(act[i]>0)Y2[(i+1)*11]+=max(0.,h[i]*h[i]-(mq[i]-c[i])*(mq[i]-c[i]));
      build(Y2,A2);nS++;if(qp(A2,c,h,mq,dd,200)>tol)return 1;}""")
open('out/src/bb.h','w').write(s)
t=open('out/src/stat.cpp').read()
hus=t[t.index("static bool husimi"):t.index("int FW=12;")].replace("static bool husimi(const Box&b){for(auto&q:dirs){","static int husimi(const Box&b){for(size_t di=0;di<dirs.size();di++){auto&q=dirs[di];").replace("return true;}return false;}","return di;}return -1;}")
o='''// search for the certificate. usage: search OUTFILE C NTHREADS NODECAP_PER_PIECE
#include "bb.h"
#include <string>
#include <random>
struct Box{R c[9],h[9],p[9];};
static vector<array<R,14>> dirs; static R TOL=1e-10;
'''+hus+'''
static R TV(const R*u){ // direct quadrature of the excess, independent of build()
  static const int Nx=1500,Np=256;static vector<R> G;if(G.empty()){G.resize(Nx*49);for(int i=0;i<Nx;i++){R x=-1+(i+.5)*2/Nx;for(int a=0;a<7;a++)for(int b=0;b<7;b++){R g=0;for(int j=6;j>=0;j--)g=g*x+TT[a][b][j];if((a-b)&1)g*=sqrt(1-x*x);G[i*49+a*7+b]=g;}}}
  R re[7]={1,0,u[0],u[1],u[3],u[5],u[7]},im[7]={0,0,0,u[2],u[4],u[6],u[8]},s=0,n=0;for(int a=0;a<7;a++)n+=re[a]*re[a]+im[a]*im[a];
  for(int k=0;k<Np;k++){R f=2*PI*k/Np,cr[7],ci[7];for(int a=0;a<7;a++){R C=cos(a*f),S=sin(a*f);cr[a]=re[a]*C+im[a]*S;ci[a]=im[a]*C-re[a]*S;}
    for(int i=0;i<Nx;i++){R w=0;const R*g=&G[i*49];for(int a=0;a<7;a++)for(int b=0;b<7;b++)w+=g[a*7+b]*(cr[a]*cr[b]+ci[a]*ci[b]);if(w<0)s-=w;}}
  return s*3.5*2/Nx/Np-D00*n-CC*(n-1);}
struct Stat{long n=0,l=0,h=0,s=0;int md=0;R worst=1e9;bool cap=false;};
static void dfs(Box b,int d,string&o,Stat&S,long cap,const R*loc,mt19937_64&rg){
  if(S.n>cap){S.cap=true;return;}
  S.n++;S.md=max(S.md,d);R mx=0;for(int i=0;i<9;i++)mx=max(mx,fabs(b.c[i])+b.h[i]);
  if(mx>.4){int k=husimi(b);if(k>=0){S.h++;o+="H"+to_string(k)+" ";return;}}
  R loss[9]={},lb;int n=0,tq[9],ab;int r=relax(b.c,b.h,b.p,loss,&lb,n,14,TOL,tq,&ab);S.s+=n;
  if(r){S.l++;o+="C"+to_string(ab);for(int i=0;i<9;i++)o+=","+to_string(tq[i]);o+=" ";
    if(rg()%64==0){R u[9];for(int i=0;i<9;i++){R t=(rg()%2001)/1000.-1;if(rg()%3==0)t=b.h[i]>0?(b.p[i]-b.c[i])/b.h[i]:0;u[i]=b.c[i]+b.h[i]*t;}R f=TV(u);S.worst=min(S.worst,(f-lb)/(fabs(lb)+1e-7));}
    return;}
  int sd=0;for(int i=1;i<9;i++)if(loss[i]>loss[sd])sd=i;
  if(!(loss[sd]>0)){R m=0;for(int i=0;i<9;i++)if(b.h[i]/loc[i]>m){m=b.h[i]/loc[i];sd=i;}}
  o+=to_string(sd)+" ";b.h[sd]/=2;Box c=b;b.c[sd]-=b.h[sd];c.c[sd]+=b.h[sd];dfs(b,d+1,o,S,cap,loc,rg);dfs(c,d+1,o,S,cap,loc,rg);}
int main(int argc,char**v){init();CC=atof(v[2]);int nth=atoi(v[3]);long cap=atol(v[4]);
  const int nt=16;for(int i=1;i<=nt;i++)for(int k=0;k<24;k++){if(i==nt&&k)continue;R th=PI*i/nt,ph=2*PI*k/24;array<R,14>q{};R C=cos(th/2),S=sin(th/2);q[0]=pow(C,6);int o=1;
    for(int a=2;a<7;a++){R s=SB[a]*pow(C,6-a)*pow(S,a);q[o++]=s*cos(a*ph);q[o++]=-s*sin(a*ph);}dirs.push_back(q);}
  // nested boxes, all sides dyadic
  vector<array<R,9>> B;const R w[9]={1,1,1,1,1,3/16.,3/16.,3/32.,3/32.};
  for(int k=-10;k<=-4;k++){array<R,9>b;for(int i=0;i<9;i++)b[i]=ldexp(w[i],k);B.push_back(b);}
  B.push_back({.125,.125,.125,.125,.125,.03125,.03125,.015625,.015625});
  B.push_back({.25,.25,.25,.25,.25,.09375,.09375,.0625,.0625});
  B.push_back({.5,.5,.5,.5,.5,.3125,.3125,.1875,.1875});
  B.push_back({1,1,1,1,1,.75,.75,.5,.5});
  B.push_back({1.75,1.7890625,1.7890625,1.75,1.75,1.578125,1.578125,1,1});
  struct P{Box b;int sh;string o;Stat s;};vector<P> ps;
  for(size_t s=0;s+1<B.size();s++)for(int i=0;i<9;i++)for(int g=1;g>=-1;g-=2){if(i<3&&g<0)continue;P p;p.sh=s;for(int j=0;j<9;j++){R L=j<i?B[s][j]:B[s+1][j],l=j<3?0:-L;p.b.c[j]=(L+l)/2;p.b.h[j]=(L-l)/2;p.b.p[j]=0;}
     p.b.c[i]=g*(B[s][i]+B[s+1][i])/2;p.b.h[i]=(B[s+1][i]-B[s][i])/2;ps.push_back(p);}
  atomic<size_t> nx{0};vector<thread> th;for(int t=0;t<nth;t++)th.emplace_back([&]{for(;;){size_t i=nx++;if(i>=ps.size())return;size_t j=ps.size()-1-i;mt19937_64 rg(j);dfs(ps[j].b,0,ps[j].o,ps[j].s,cap,w,rg);}});
  for(auto&t:th)t.join();
  vector<Stat> T(B.size());for(auto&p:ps){Stat&s=T[p.sh];s.n+=p.s.n;s.l+=p.s.l;s.h+=p.s.h;s.s+=p.s.s;s.md=max(s.md,p.s.md);s.worst=min(s.worst,p.s.worst);s.cap|=p.s.cap;}
  long tn=0;bool ok=true;for(size_t s=0;s+1<B.size();s++){printf("shell %g..%g nodes %ld cert %ld husimi %ld evals %ld depth %d sampled (f-LB)/LB min %.3g%s\\n",B[s][0],B[s+1][0],T[s].n,T[s].l,T[s].h,T[s].s,T[s].md,T[s].worst,T[s].cap?" CAPPED":"");tn+=T[s].n;ok&=!T[s].cap;}
  printf("C %g total nodes %ld %s\\n",CC,tn,ok?"COMPLETE":"INCOMPLETE");
  if(ok){FILE*f=fopen(v[1],"w");fprintf(f,"%zu %zu\\n",B.size(),ps.size());for(auto&b:B){for(R x:b)fprintf(f,"%.17g ",x);fputs("\\n",f);}for(auto&p:ps)fprintf(f,"%s\\n",p.o.c_str());fclose(f);}
}
'''
open('out/src/search.cpp','w').write(o)
E
g++ -O3 -march=native -ffast-math -pthread -o runs/search out/src/search.cpp && for c in 0 .1 .15; do timeout 60 ./runs/search runs/cert_$c.txt $c 12 200000 > runs/se_$c.log; echo "rc $?"; cat runs/se_$c.log; done; ls -la runs/cert*
````

### TOOL RESULT  2026-12-30T22:27:37

````
rc 124
Command did not complete within its 120s timeout and was moved to the background (ID: b94pm3kxe). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-30T22:27:42

````
command:
cd /WORK; for p in $(ps -u $USER -o pid=,args= | awk '$2~/runs\/search$/ || $3~/runs\/search$/ || $4~/runs\/search$/{print $1}'); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done; sleep 1
for a in "0 3000" "0.1 3000"; do set -- $a; timeout 40 ./runs/search runs/cert_$1.txt $1 6 $2 > runs/se_$1.log & done; wait; tail -n 14 runs/se_0.log runs/se_0.1.log
````

### TOOL RESULT  2026-12-30T22:27:45

````
[1]-  Done                    timeout 40 ./runs/search runs/cert_$1.txt $1 6 $2 > runs/se_$1.log
[2]+  Done                    timeout 40 ./runs/search runs/cert_$1.txt $1 6 $2 > runs/se_$1.log
==> runs/se_0.log <==
shell 0.000976562..0.00195312 nodes 377 cert 196 husimi 0 evals 826 depth 12 sampled (f-LB)/LB min 20.7
shell 0.00195312..0.00390625 nodes 449 cert 232 husimi 0 evals 2114 depth 12 sampled (f-LB)/LB min 2.67
shell 0.00390625..0.0078125 nodes 351 cert 183 husimi 0 evals 2005 depth 12 sampled (f-LB)/LB min 349
shell 0.0078125..0.015625 nodes 531 cert 273 husimi 0 evals 4242 depth 16 sampled (f-LB)/LB min 1.77
shell 0.015625..0.03125 nodes 557 cert 286 husimi 0 evals 4718 depth 18 sampled (f-LB)/LB min 0.388
shell 0.03125..0.0625 nodes 667 cert 341 husimi 0 evals 3720 depth 35 sampled (f-LB)/LB min 8.65
shell 0.0625..0.125 nodes 59 cert 37 husimi 0 evals 447 depth 6 sampled (f-LB)/LB min 1e+09
shell 0.125..0.25 nodes 171 cert 93 husimi 0 evals 1371 depth 11 sampled (f-LB)/LB min 3.29
shell 0.25..0.5 nodes 493 cert 254 husimi 0 evals 4378 depth 17 sampled (f-LB)/LB min 5.23
shell 0.5..1 nodes 3021 cert 612 husimi 592 evals 27939 depth 656 sampled (f-LB)/LB min 0.481 CAPPED
shell 1..1.75 nodes 467 cert 168 husimi 73 evals 3948 depth 27 sampled (f-LB)/LB min 3.42
C 0 total nodes 7143 INCOMPLETE

==> runs/se_0.1.log <==
shell 0.000976562..0.00195312 nodes 2103 cert 1059 husimi 0 evals 5808 depth 17 sampled (f-LB)/LB min 3.66
shell 0.00195312..0.00390625 nodes 2135 cert 1075 husimi 0 evals 9510 depth 17 sampled (f-LB)/LB min 11.8
shell 0.00390625..0.0078125 nodes 2071 cert 1043 husimi 0 evals 13071 depth 21 sampled (f-LB)/LB min 3.95
shell 0.0078125..0.015625 nodes 3537 cert 1763 husimi 0 evals 28752 depth 60 sampled (f-LB)/LB min 0.799 CAPPED
shell 0.015625..0.03125 nodes 1845 cert 930 husimi 0 evals 14735 depth 30 sampled (f-LB)/LB min 0.924
shell 0.03125..0.0625 nodes 585 cert 300 husimi 0 evals 2578 depth 15 sampled (f-LB)/LB min 40.7
shell 0.0625..0.125 nodes 107 cert 61 husimi 0 evals 773 depth 8 sampled (f-LB)/LB min 4.03
shell 0.125..0.25 nodes 225 cert 120 husimi 0 evals 1858 depth 11 sampled (f-LB)/LB min 163
shell 0.25..0.5 nodes 689 cert 352 husimi 0 evals 6119 depth 18 sampled (f-LB)/LB min 6.17
shell 0.5..1 nodes 3191 cert 1582 husimi 0 evals 28767 depth 65 sampled (f-LB)/LB min 1.11 CAPPED
shell 1..1.75 nodes 7851 cert 2616 husimi 1055 evals 66678 depth 528 sampled (f-LB)/LB min 1.44 CAPPED
C 0.1 total nodes 24339 INCOMPLETE
````

## ASSISTANT  2026-12-30T22:27:49

Every sampled leaf respects its bound, and most shells complete even with c = 0.1. A few boxes recurse forever, with depth over 500, so I'm looking at one of those.

### TOOL CALL Bash  2026-12-30T22:27:54

````
command:
cd /WORK; python3 - <<'E'
t=open('out/src/search.cpp').read()
t=t.replace("  o+=to_string(sd)+\" \";b.h[sd]/=2;","""  if(getenv("DBG")&&d==60){static mutex mu;lock_guard<mutex> g(mu);static int cnt=0;if(cnt++<3){R lb2;int n2=0;R q[9];printf("STUCK\\n c");for(R x:b.c)printf(" %.5g",x);printf("\\n h");for(R x:b.h)printf(" %.3g",x);printf("\\n loss");for(R x:loss)printf(" %.3g",x);
    for(int f=1;f<=14;f++){for(int i=0;i<9;i++)q[i]=b.c[i];R l2[9];Mat Y,A;relax(b.c,b.h,q,l2,&lb2,n2,f,TOL);R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=q[i];for(int i=0;i<100;i++)Y[i]=y[i/10]*y[i%10];R G=build(Y,A);printf("\\n it%d lb %.4g Gpure %.4g t",f,lb2,G);for(int i=0;i<9;i++)printf(" %.3f",(q[i]-b.c[i])/b.h[i]);}puts("");}}
  o+=to_string(sd)+" ";b.h[sd]/=2;""")
open('out/src/search.cpp','w').write(t)
E
g++ -O3 -march=native -ffast-math -pthread -o runs/search out/src/search.cpp && DBG=1 timeout 30 ./runs/search /dev/null 0 12 3000 | head -40 | cut -c1-170;  DBG=1 timeout 30 ./runs/search /dev/null 0.1 12 3000 | head -20 | cut -c1-170
````

### TOOL RESULT  2026-12-30T22:27:58

````
shell 0.000976562..0.00195312 nodes 377 cert 196 husimi 0 evals 826 depth 12 sampled (f-LB)/LB min 20.7
shell 0.00195312..0.00390625 nodes 449 cert 232 husimi 0 evals 2114 depth 12 sampled (f-LB)/LB min 2.67
shell 0.00390625..0.0078125 nodes 351 cert 183 husimi 0 evals 2005 depth 12 sampled (f-LB)/LB min 349
shell 0.0078125..0.015625 nodes 531 cert 273 husimi 0 evals 4242 depth 16 sampled (f-LB)/LB min 1.77
shell 0.015625..0.03125 nodes 557 cert 286 husimi 0 evals 4718 depth 18 sampled (f-LB)/LB min 0.388
shell 0.03125..0.0625 nodes 667 cert 341 husimi 0 evals 3720 depth 35 sampled (f-LB)/LB min 8.65
shell 0.0625..0.125 nodes 59 cert 37 husimi 0 evals 447 depth 6 sampled (f-LB)/LB min 1e+09
shell 0.125..0.25 nodes 171 cert 93 husimi 0 evals 1371 depth 11 sampled (f-LB)/LB min 3.29
shell 0.25..0.5 nodes 495 cert 255 husimi 0 evals 4390 depth 18 sampled (f-LB)/LB min 5.23
shell 0.5..1 nodes 3021 cert 1499 husimi 2 evals 25511 depth 50 sampled (f-LB)/LB min 0.505 CAPPED
shell 1..1.75 nodes 473 cert 171 husimi 73 evals 3998 depth 26 sampled (f-LB)/LB min 3.42
C 0 total nodes 7151 INCOMPLETE
STUCK
 c 0.53125 0.125 0.375 -0.5 0.5 -0.48047 -0.09375 -0.085938 -0.375
 h 0.0312 0.125 0.125 0.5 0.5 6.82e-13 0.0938 0.00781 0.125
 loss 0 0 0 0 0 1.01e-15 0 0 0
 it1 lb -0.1017 Gpure 0.8698 t 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
 it2 lb -0.1017 Gpure 0.8207 t -0.818 1.000 1.000 1.000 -0.872 0.170 -0.503 1.000 1.000
 it3 lb -0.1017 Gpure 0.9075 t 0.057 -0.216 1.000 -0.205 0.141 0.522 1.000 1.000 0.802
 it4 lb -0.1017 Gpure 0.8462 t 0.160 1.000 1.000 1.000 -0.793 0.715 -0.891 1.000 0.750
 it5 lb -0.1017 Gpure 1.119 t 1.000 -0.293 0.933 -0.311 0.573 0.944 0.906 1.000 1.000
 it6 lb -0.1017 Gpure 0.8719 t 0.180 1.000 1.000 1.000 -1.000 0.951 -1.000 1.000 1.000
 it7 lb -0.1017 Gpure 1.487 t 1.000 -0.042 1.000 -0.778 0.901 1.000 0.941 1.000 0.890
 it8 lb -0.1017 Gpure 0.8669 t -0.342 1.000 1.000 1.000 -1.000 0.997 -1.000 0.859 1.000
 it9 lb -0.1017 Gpure 1.471 t 0.674 0.011 1.000 -0.757 0.910 1.000 0.939 1.000 0.983
 it10 lb -0.1017 Gpure 0.8613 t -0.887 1.000 1.000 1.000 -1.000 0.979 -1.000 1.000 1.000
 it11 lb -0.1017 Gpure 1.416 t 0.114 0.101 1.000 -0.710 0.872 1.000 0.918 1.000 1.000
 it12 lb -0.1017 Gpure 0.8603 t -1.000 1.000 1.000 1.000 -1.000 0.981 -1.000 1.000 1.000
 it13 lb -0.1017 Gpure 1.393 t -0.118 0.165 1.000 -0.695 0.853 1.000 0.891 1.000 1.000
 it14 lb -0.1017 Gpure 0.8603 t -1.000 1.000 1.000 1.000 -1.000 0.993 -1.000 1.000 1.000
STUCK
 c 0.5625 0.25 1.0832 -0.54688 0.875 -0.39453 -0.2959 -0.375 0.125
````

## ASSISTANT  2026-12-30T22:28:03

Split choice is the problem: when all the active coordinates sit on the box edge, the loss score drops to zero and one coordinate gets halved forever. I'll score with the gradient gap as well.

### TOOL CALL Bash  2026-12-30T22:28:06

````
command:
cd /WORK; python3 - <<'E'
s=open('out/src/bb.h').read()
s=s.replace("for(int i=0;i<9;i++){R r=(m[i]-c[i])/h[i];loss[i]=dd[i]*(1-r*r);}","for(int i=0;i<9;i++){R r=(m[i]-c[i])/h[i],g=0;for(int j=0;j<10;j++)g+=A[(i+1)*10+j]*y[j];g*=h[i];if(act[i]>0)g-=A[(i+1)*11]*h[i]*h[i]*r;loss[i]=dd[i]*(1-.9*r*r)+2*(fabs(g)+g*r);}")
open('out/src/bb.h','w').write(s)
E
g++ -O3 -march=native -ffast-math -pthread -o runs/search out/src/search.cpp
for a in "0 5000" "0.1 5000" "0.15 5000"; do set -- $a; timeout 50 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log & done; wait; tail -n 14 runs/se_0.log runs/se_0.1.log runs/se_0.15.log | cut -c1-150
````

### TOOL RESULT  2026-12-30T22:28:11

````
[1]   Done                    timeout 50 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
[2]-  Done                    timeout 50 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
[3]+  Done                    timeout 50 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
==> runs/se_0.log <==
shell 0.000976562..0.00195312 nodes 585 cert 300 husimi 0 evals 1360 depth 14 sampled (f-LB)/LB min 6.31
shell 0.00195312..0.00390625 nodes 651 cert 333 husimi 0 evals 2848 depth 14 sampled (f-LB)/LB min 20.4
shell 0.00390625..0.0078125 nodes 639 cert 327 husimi 0 evals 3247 depth 14 sampled (f-LB)/LB min 12.5
shell 0.0078125..0.015625 nodes 485 cert 250 husimi 0 evals 2754 depth 19 sampled (f-LB)/LB min 7.9
shell 0.015625..0.03125 nodes 193 cert 104 husimi 0 evals 1174 depth 16 sampled (f-LB)/LB min 778
shell 0.03125..0.0625 nodes 85 cert 50 husimi 0 evals 396 depth 11 sampled (f-LB)/LB min 22.3
shell 0.0625..0.125 nodes 65 cert 40 husimi 0 evals 500 depth 7 sampled (f-LB)/LB min 1e+09
shell 0.125..0.25 nodes 121 cert 68 husimi 0 evals 961 depth 10 sampled (f-LB)/LB min 1e+09
shell 0.25..0.5 nodes 179 cert 97 husimi 0 evals 1493 depth 14 sampled (f-LB)/LB min 5.23
shell 0.5..1 nodes 59 cert 37 husimi 0 evals 471 depth 6 sampled (f-LB)/LB min 1e+09
shell 1..1.75 nodes 83 cert 46 husimi 3 evals 672 depth 7 sampled (f-LB)/LB min 3.13
C 0 total nodes 3145 COMPLETE

==> runs/se_0.1.log <==
shell 0.000976562..0.00195312 nodes 2655 cert 1335 husimi 0 evals 6620 depth 18 sampled (f-LB)/LB min 1.92
shell 0.00195312..0.00390625 nodes 3107 cert 1561 husimi 0 evals 11773 depth 18 sampled (f-LB)/LB min 3.45
shell 0.00390625..0.0078125 nodes 2283 cert 1149 husimi 0 evals 12189 depth 21 sampled (f-LB)/LB min 11.6
shell 0.0078125..0.015625 nodes 1337 cert 676 husimi 0 evals 9113 depth 27 sampled (f-LB)/LB min 4.34
shell 0.015625..0.03125 nodes 973 cert 494 husimi 0 evals 7204 depth 28 sampled (f-LB)/LB min 1.88
shell 0.03125..0.0625 nodes 5015 cert 2460 husimi 0 evals 9975 depth 189 sampled (f-LB)/LB min 0.185 CAPPED
shell 0.0625..0.125 nodes 113 cert 64 husimi 0 evals 720 depth 9 sampled (f-LB)/LB min 5
shell 0.125..0.25 nodes 211 cert 113 husimi 0 evals 1719 depth 10 sampled (f-LB)/LB min 3.29
shell 0.25..0.5 nodes 351 cert 183 husimi 0 evals 2956 depth 12 sampled (f-LB)/LB min 15.9
shell 0.5..1 nodes 743 cert 379 husimi 0 evals 6263 depth 16 sampled (f-LB)/LB min 3.73
shell 1..1.75 nodes 2141 cert 1023 husimi 55 evals 15860 depth 14 sampled (f-LB)/LB min 6.68
C 0.1 total nodes 18929 INCOMPLETE

==> runs/se_0.15.log <==
shell 0.000976562..0.00195312 nodes 6319 cert 3159 husimi 0 evals 14433 depth 26 sampled (f-LB)/LB min 0.447 CAPPED
shell 0.00195312..0.00390625 nodes 6513 cert 3257 husimi 0 evals 18446 depth 26 sampled (f-LB)/LB min 0.725 CAPPED
shell 0.00390625..0.0078125 nodes 5625 cert 2812 husimi 0 evals 16416 depth 27 sampled (f-LB)/LB min 1.5 CAPPED
shell 0.0078125..0.015625 nodes 5139 cert 2570 husimi 0 evals 20397 depth 32 sampled (f-LB)/LB min 2.66 CAPPED
shell 0.015625..0.03125 nodes 2415 cert 1215 husimi 0 evals 14540 depth 39 sampled (f-LB)/LB min 1.99
shell 0.03125..0.0625 nodes 5017 cert 2435 husimi 0 evals 10007 depth 218 sampled (f-LB)/LB min 0.356 CAPPED
shell 0.0625..0.125 nodes 165 cert 90 husimi 0 evals 935 depth 10 sampled (f-LB)/LB min 21
shell 0.125..0.25 nodes 237 cert 126 husimi 0 evals 1826 depth 11 sampled (f-LB)/LB min 508
shell 0.25..0.5 nodes 581 cert 298 husimi 0 evals 4564 depth 14 sampled (f-LB)/LB min 8.48
shell 0.5..1 nodes 1659 cert 837 husimi 0 evals 12592 depth 16 sampled (f-LB)/LB min 8.52
shell 1..1.75 nodes 10713 cert 4596 husimi 768 evals 79952 depth 19 sampled (f-LB)/LB min 2.3
C 0.15 total nodes 44383 INCOMPLETE
````

### TOOL CALL Bash  2026-12-30T22:28:19

````
command:
cd /WORK; python3 - <<'E'
t=open('out/src/search.cpp').read()
t=t.replace("  int sd=0;for(int i=1;i<9;i++)if(loss[i]>loss[sd])sd=i;\n","  R gm=0;for(int i=0;i<9;i++)gm=max(gm,b.h[i]/loc[i]);for(int i=0;i<9;i++)if(b.h[i]/loc[i]<gm/100)loss[i]=0;\n  int sd=0;for(int i=1;i<9;i++)if(loss[i]>loss[sd])sd=i;\n")
open('out/src/search.cpp','w').write(t)
E
g++ -O3 -march=native -ffast-math -pthread -o runs/search out/src/search.cpp
for a in "0 5000" "0.1 50000" "0.15 100000"; do set -- $a; timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log & done; wait; tail -n 14 runs/se_0.1.log runs/se_0.15.log | cut -c1-150; ls -la runs/cert*; tail -1 runs/se_0.log
cat >> notes.md <<'E'
- 23:05 search COMPLETE for c=0 with 3145 nodes (1652 certified leaves). Split score = dual loss + gradient gap (else stuck boxes). Now c=0.1, 0.15.
E
````

### TOOL RESULT  2026-12-30T22:28:35

````
[1]   Done                    timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
[2]-  Done                    timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
[3]+  Done                    timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
==> runs/se_0.1.log <==
shell 0.000976562..0.00195312 nodes 2655 cert 1335 husimi 0 evals 6620 depth 18 sampled (f-LB)/LB min 1.92
shell 0.00195312..0.00390625 nodes 3107 cert 1561 husimi 0 evals 11773 depth 18 sampled (f-LB)/LB min 3.45
shell 0.00390625..0.0078125 nodes 2283 cert 1149 husimi 0 evals 12189 depth 21 sampled (f-LB)/LB min 11.6
shell 0.0078125..0.015625 nodes 1337 cert 676 husimi 0 evals 9113 depth 27 sampled (f-LB)/LB min 4.34
shell 0.015625..0.03125 nodes 973 cert 494 husimi 0 evals 7204 depth 28 sampled (f-LB)/LB min 1.88
shell 0.03125..0.0625 nodes 50015 cert 25003 husimi 0 evals 101667 depth 53 sampled (f-LB)/LB min 0.0515 CAPPED
shell 0.0625..0.125 nodes 113 cert 64 husimi 0 evals 720 depth 9 sampled (f-LB)/LB min 5
shell 0.125..0.25 nodes 211 cert 113 husimi 0 evals 1719 depth 10 sampled (f-LB)/LB min 3.29
shell 0.25..0.5 nodes 351 cert 183 husimi 0 evals 2956 depth 12 sampled (f-LB)/LB min 15.9
shell 0.5..1 nodes 743 cert 379 husimi 0 evals 6263 depth 16 sampled (f-LB)/LB min 3.73
shell 1..1.75 nodes 2141 cert 1023 husimi 55 evals 15860 depth 14 sampled (f-LB)/LB min 6.68
C 0.1 total nodes 63929 INCOMPLETE

==> runs/se_0.15.log <==
shell 0.000976562..0.00195312 nodes 16441 cert 8228 husimi 0 evals 37717 depth 26 sampled (f-LB)/LB min 0.447
shell 0.00195312..0.00390625 nodes 16999 cert 8507 husimi 0 evals 44918 depth 26 sampled (f-LB)/LB min 0.725
shell 0.00390625..0.0078125 nodes 15009 cert 7512 husimi 0 evals 44212 depth 27 sampled (f-LB)/LB min 0.742
shell 0.0078125..0.015625 nodes 8219 cert 4117 husimi 0 evals 33400 depth 32 sampled (f-LB)/LB min 2.66
shell 0.015625..0.03125 nodes 2415 cert 1215 husimi 0 evals 14540 depth 39 sampled (f-LB)/LB min 1.99
shell 0.03125..0.0625 nodes 100017 cert 49999 husimi 0 evals 203182 depth 54 sampled (f-LB)/LB min 0.102 CAPPED
shell 0.0625..0.125 nodes 165 cert 90 husimi 0 evals 935 depth 10 sampled (f-LB)/LB min 21
shell 0.125..0.25 nodes 237 cert 126 husimi 0 evals 1826 depth 11 sampled (f-LB)/LB min 508
shell 0.25..0.5 nodes 581 cert 298 husimi 0 evals 4564 depth 14 sampled (f-LB)/LB min 8.48
shell 0.5..1 nodes 1659 cert 837 husimi 0 evals 12592 depth 16 sampled (f-LB)/LB min 8.52
shell 1..1.75 nodes 10713 cert 4596 husimi 768 evals 79952 depth 19 sampled (f-LB)/LB min 2.3
C 0.15 total nodes 172455 INCOMPLETE
-rw-rw-r-- 1 user user 72185 Dec 30 22:28 runs/cert_0.txt
C 0 total nodes 3145 COMPLETE
````

### TOOL CALL Bash  2026-12-30T22:28:39

````
command:
cd /WORK; sed -i 's/d==60/d==atoi(getenv("DBG"))/' out/src/search.cpp; sed -i 's/relax(b.c,b.h,q,l2,&lb2,n2,f,TOL)/relax(b.c,b.h,q,l2,\&lb2,n2,f,1e3)/' out/src/search.cpp; g++ -O3 -march=native -ffast-math -pthread -o runs/search out/src/search.cpp; DBG=40 timeout 50 ./runs/search /dev/null 0.1 12 1000 | grep -A17 -m1 STUCK | cut -c1-150
````

### TOOL RESULT  2026-12-30T22:28:41

````
STUCK
 c 0.031738 0.00048828 0.00048828 -0.015625 0 -0.00018311 -0.00054932 -0.0010986 -0.00018311
 h 0.000488 0.000488 0.000488 0.0156 0.0625 0.000183 0.000183 0.000366 0.000183
 loss 0 0 0 8.6e-08 2.88e-08 7.12e-08 2.57e-09 1.51e-08 9.71e-08
 it1 lb -0.003228 Gpure 0.005331 t 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
 it2 lb -0.002638 Gpure 0.0002468 t -1.000 -1.000 -1.000 1.000 0.006 1.000 1.000 1.000 1.000
 it3 lb -0.001358 Gpure 0.000242 t -1.000 -1.000 -1.000 1.000 -0.002 1.000 1.000 1.000 0.991
 it4 lb -0.001358 Gpure 0.0002416 t -1.000 -0.947 -1.000 1.000 0.000 1.000 1.000 1.000 1.000
 it5 lb -0.00103 Gpure 0.0002416 t -1.000 -1.000 -1.000 1.000 -0.000 1.000 1.000 1.000 0.985
 it6 lb -0.00103 Gpure 0.0002416 t -1.000 -0.947 -1.000 1.000 0.000 1.000 1.000 1.000 1.000
 it7 lb -0.0009684 Gpure 0.0002416 t -1.000 -0.944 -1.000 1.000 -0.000 1.000 1.000 1.000 0.989
 it8 lb -0.0009684 Gpure 0.0002416 t -1.000 -0.952 -1.000 1.000 0.000 1.000 1.000 1.000 0.999
 it9 lb -0.000966 Gpure 0.0002416 t -1.000 -0.940 -1.000 1.000 -0.000 1.000 1.000 1.000 0.989
 it10 lb -0.000966 Gpure 0.0002416 t -1.000 -0.952 -1.000 1.000 0.000 1.000 1.000 1.000 0.999
 it11 lb -0.0009658 Gpure 0.0002416 t -1.000 -0.940 -1.000 1.000 -0.000 1.000 1.000 1.000 0.989
 it12 lb -0.0009658 Gpure 0.0002416 t -1.000 -0.952 -1.000 1.000 0.000 1.000 1.000 1.000 0.999
 it13 lb -0.0009658 Gpure 0.0002416 t -1.000 -0.940 -1.000 1.000 -0.000 1.000 1.000 1.000 0.989
 it14 lb -0.0009658 Gpure 0.0002416 t -1.000 -0.953 -1.000 1.000 0.000 1.000 1.000 1.000 0.999
````

### TOOL CALL Bash  2026-12-30T22:28:50

````
command:
cd /WORK; cat > out/src/diag.cpp <<'E'
#include "bb.h"
int main(){init();CC=.1;R c[9]={0.031738,0.00048828,0.00048828,-0.015625,0,-0.00018311,-0.00054932,-0.0010986,-0.00018311},h[9]={0.000488,0.000488,0.000488,0.0156,0.0625,0.000183,0.000183,0.000366,0.000183};
 for(int f=1;f<5;f++){R q[9],l[9],lb;int n=0;for(int i=0;i<9;i++)q[i]=0;int r=relax(c,h,q,l,&lb,n,f,1e-10);R y[10];y[0]=1;for(int i=0;i<9;i++)y[i+1]=q[i];Mat Y,A;for(int i=0;i<100;i++)Y[i]=y[i/10]*y[i%10];for(int i=0;i<9;i++)Y[(i+1)*11]+=h[i]*h[i]-(q[i]-c[i])*(q[i]-c[i]);R G=build(Y,A),p[9],dd[9];for(int i=0;i<9;i++)p[i]=q[i];R v=qp(A,c,h,p,dd,20);
 printf("f%d r%d n%d lb %.3g G %.4g qp %.4g\n t",f,r,n,lb,G,v);for(int i=0;i<9;i++)printf(" %.3f",(q[i]-c[i])/h[i]);printf("\n loss");for(R x:l)printf(" %.3g",x);printf("\n dd");for(R x:dd)printf(" %.3g",x);printf("\n Aii");for(int i=1;i<10;i++)printf(" %.3g",A[i*11]);puts("");}}
E
g++ -O3 -march=native -ffast-math -o runs/diag out/src/diag.cpp && ./runs/diag
````

### TOOL RESULT  2026-12-30T22:28:51

````
f1 r0 n1 lb -0.000919 G -0.0009173 qp -0.0009193
 t -1.000 -1.000 -1.000 1.000 0.000 1.000 1.000 1.000 1.000
 loss 8.79e-08 4e-07 1.39e-08 8.34e-08 1.62e-07 5.57e-08 2.57e-09 1.5e-08 8.31e-08
 dd 8.79e-07 1.38e-07 1.39e-07 8.34e-07 1.67e-08 2.59e-08 2.57e-08 1.5e-07 4.71e-08
 Aii -0.148 -0.419 -0.419 0.000301 0.000301 -0.512 -0.512 -0.68 -0.68
f2 r0 n1 lb -0.000919 G -0.0009173 qp -0.0009193
 t -1.000 -1.000 -1.000 1.000 0.000 1.000 1.000 1.000 1.000
 loss 8.79e-08 4e-07 1.39e-08 8.34e-08 1.62e-07 5.57e-08 2.57e-09 1.5e-08 8.31e-08
 dd 8.79e-07 1.38e-07 1.39e-07 8.34e-07 1.67e-08 2.59e-08 2.57e-08 1.5e-07 4.71e-08
 Aii -0.148 -0.419 -0.419 0.000301 0.000301 -0.512 -0.512 -0.68 -0.68
f3 r0 n1 lb -0.000919 G -0.0009173 qp -0.0009193
 t -1.000 -1.000 -1.000 1.000 0.000 1.000 1.000 1.000 1.000
 loss 8.79e-08 4e-07 1.39e-08 8.34e-08 1.62e-07 5.57e-08 2.57e-09 1.5e-08 8.31e-08
 dd 8.79e-07 1.38e-07 1.39e-07 8.34e-07 1.67e-08 2.59e-08 2.57e-08 1.5e-07 4.71e-08
 Aii -0.148 -0.419 -0.419 0.000301 0.000301 -0.512 -0.512 -0.68 -0.68
f4 r0 n1 lb -0.000919 G -0.0009173 qp -0.0009193
 t -1.000 -1.000 -1.000 1.000 0.000 1.000 1.000 1.000 1.000
 loss 8.79e-08 4e-07 1.39e-08 8.34e-08 1.62e-07 5.57e-08 2.57e-09 1.5e-08 8.31e-08
 dd 8.79e-07 1.38e-07 1.39e-07 8.34e-07 1.67e-08 2.59e-08 2.57e-08 1.5e-07 4.71e-08
 Aii -0.148 -0.419 -0.419 0.000301 0.000301 -0.512 -0.512 -0.68 -0.68
````

### TOOL CALL Bash  2026-12-30T22:28:59

````
command:
cd /WORK; sed -i 's/loss\[i\]=dd\[i\]\*(1-.9\*r\*r)+2\*(fabs(g)+g\*r);/loss[i]=max(dd[i],.4*h[i]*h[i])*(1-.9*r*r)+2*(fabs(g)+g*r);/' out/src/bb.h; grep -c "max(dd\[i\],.4" out/src/bb.h
g++ -O3 -march=native -ffast-math -pthread -o runs/search out/src/search.cpp
for a in "0 50000" "0.15 100000" "0.155 100000"; do set -- $a; timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log & done; wait; tail -n 14 runs/se_0.log runs/se_0.15.log runs/se_0.155.log| cut -c1-150; ls -la runs/cert*
````

### TOOL RESULT  2026-12-30T22:29:08

````
1
[1]   Done                    timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
[2]-  Done                    timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
[3]+  Done                    timeout 55 ./runs/search runs/cert_$1.txt $1 4 $2 > runs/se_$1.log
==> runs/se_0.log <==
shell 0.000976562..0.00195312 nodes 585 cert 300 husimi 0 evals 1360 depth 14 sampled (f-LB)/LB min 6.31
shell 0.00195312..0.00390625 nodes 651 cert 333 husimi 0 evals 2848 depth 14 sampled (f-LB)/LB min 20.4
shell 0.00390625..0.0078125 nodes 639 cert 327 husimi 0 evals 3247 depth 14 sampled (f-LB)/LB min 12.5
shell 0.0078125..0.015625 nodes 485 cert 250 husimi 0 evals 2754 depth 19 sampled (f-LB)/LB min 7.9
shell 0.015625..0.03125 nodes 193 cert 104 husimi 0 evals 1174 depth 16 sampled (f-LB)/LB min 778
shell 0.03125..0.0625 nodes 85 cert 50 husimi 0 evals 396 depth 11 sampled (f-LB)/LB min 22.3
shell 0.0625..0.125 nodes 61 cert 38 husimi 0 evals 475 depth 6 sampled (f-LB)/LB min 1e+09
shell 0.125..0.25 nodes 131 cert 73 husimi 0 evals 1044 depth 10 sampled (f-LB)/LB min 637
shell 0.25..0.5 nodes 215 cert 115 husimi 0 evals 1826 depth 13 sampled (f-LB)/LB min 5.23
shell 0.5..1 nodes 67 cert 41 husimi 0 evals 560 depth 8 sampled (f-LB)/LB min 1e+09
shell 1..1.75 nodes 71 cert 42 husimi 1 evals 571 depth 7 sampled (f-LB)/LB min 8.43
C 0 total nodes 3183 COMPLETE

==> runs/se_0.15.log <==
shell 0.000976562..0.00195312 nodes 16707 cert 8361 husimi 0 evals 39401 depth 28 sampled (f-LB)/LB min 0.423
shell 0.00195312..0.00390625 nodes 17123 cert 8569 husimi 0 evals 45923 depth 27 sampled (f-LB)/LB min 0.705
shell 0.00390625..0.0078125 nodes 15197 cert 7606 husimi 0 evals 46488 depth 27 sampled (f-LB)/LB min 0.904
shell 0.0078125..0.015625 nodes 8367 cert 4191 husimi 0 evals 35259 depth 32 sampled (f-LB)/LB min 1.28
shell 0.015625..0.03125 nodes 2629 cert 1322 husimi 0 evals 16586 depth 37 sampled (f-LB)/LB min 0.887
shell 0.03125..0.0625 nodes 821 cert 418 husimi 0 evals 3228 depth 34 sampled (f-LB)/LB min 0.823
shell 0.0625..0.125 nodes 159 cert 87 husimi 0 evals 770 depth 12 sampled (f-LB)/LB min 6.8
shell 0.125..0.25 nodes 245 cert 130 husimi 0 evals 1892 depth 10 sampled (f-LB)/LB min 4.26
shell 0.25..0.5 nodes 501 cert 258 husimi 0 evals 4157 depth 12 sampled (f-LB)/LB min 29
shell 0.5..1 nodes 1397 cert 706 husimi 0 evals 11133 depth 16 sampled (f-LB)/LB min 5.23
shell 1..1.75 nodes 10227 cert 4240 husimi 881 evals 78389 depth 16 sampled (f-LB)/LB min 1.71
C 0.15 total nodes 73373 COMPLETE

==> runs/se_0.155.log <==
shell 0.000976562..0.00195312 nodes 27267 cert 13641 husimi 0 evals 74528 depth 35 sampled (f-LB)/LB min 0.199
shell 0.00195312..0.00390625 nodes 28415 cert 14215 husimi 0 evals 81086 depth 34 sampled (f-LB)/LB min 0.187
shell 0.00390625..0.0078125 nodes 26091 cert 13053 husimi 0 evals 95167 depth 33 sampled (f-LB)/LB min 0.182
shell 0.0078125..0.015625 nodes 15869 cert 7942 husimi 0 evals 84793 depth 34 sampled (f-LB)/LB min 0.284
shell 0.015625..0.03125 nodes 6373 cert 3194 husimi 0 evals 40345 depth 43 sampled (f-LB)/LB min 1.18
shell 0.03125..0.0625 nodes 957 cert 486 husimi 0 evals 4406 depth 41 sampled (f-LB)/LB min 0.457
shell 0.0625..0.125 nodes 161 cert 88 husimi 0 evals 787 depth 12 sampled (f-LB)/LB min 2.79
shell 0.125..0.25 nodes 203 cert 109 husimi 0 evals 1514 depth 11 sampled (f-LB)/LB min 22.7
shell 0.25..0.5 nodes 545 cert 280 husimi 0 evals 4537 depth 12 sampled (f-LB)/LB min 62.4
shell 0.5..1 nodes 1563 cert 789 husimi 0 evals 12316 depth 15 sampled (f-LB)/LB min 5.01
shell 1..1.75 nodes 11269 cert 4642 husimi 1000 evals 85681 depth 16 sampled (f-LB)/LB min 4.15
C 0.155 total nodes 118713 COMPLETE
-rw-rw-r-- 1 user user 1674343 Dec 30 22:29 runs/cert_0.15.txt
-rw-rw-r-- 1 user user 2756695 Dec 30 22:29 runs/cert_0.155.txt
-rw-rw-r-- 1 user user   73283 Dec 30 22:29 runs/cert_0.txt
````

### TOOL CALL Bash  2026-12-30T22:32:11

````
command:
cd /WORK; date -u; cp runs/cert_0.txt out/cert_c0.txt; cp runs/cert_0.15.txt out/cert_c015.txt
cat >> notes.md <<'E'
- (true clock: 22:30 UTC, times above were guesses) search COMPLETE: c=0 3183 nodes, c=0.15 73373 nodes, c=0.155 118713 nodes. Certificates out/cert_c0.txt, out/cert_c015.txt.
- Target theorem: delta(psi) >= delta0 + (3/20)(1-H(psi)), H = max_n |<3;n|psi>|^2. Equality delta=delta0 iff coherent.
- Local lemma (box B0, b=2^-10): shift edges s_i=-L(x_i,phi)/W'(x_i) (kappa=1). Exact quadratic part lambda_m, cubic part = resonance sum
  (triples u1u1u-1, u1u0u-2, u1u-1u-3, u0u0u-3), quartic remainder by sup norms. 5x5 matrix PSD check in |u_m|.
- verify.py: mid-rad arithmetic (Rump), tables from mpmath.iv, edges on grid 2^-14 with integer antiderivative table.
- Optional: constant cannot be 0.16: psi=(1,0,u1): w affine in cos 2phi, delta convex in it, chord upper bound.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: every unit vector psi of spin 3 has delta(psi) >= delta(|3>) + (3/20)(1 - H(psi)).
Usage: python3 -I verify.py            (from inside the folder that holds the two certificate files)
All bounds are rigorous: tables come from mpmath interval arithmetic, array work uses midpoint-radius arithmetic
with the rounding bounds of Section 7 of proof.md. The search program is not used."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[_v] = "1"
import sys, time
from fractions import Fraction as Fr
from math import factorial, comb
import numpy as np
from mpmath import iv, mp
T0 = time.time()
iv.dps = 40; mp.dps = 50
HERE = os.path.dirname(os.path.abspath(__file__))
def ivf(q): q = Fr(q); return iv.mpf(q.numerator) / q.denominator
def ivsqrt(q): return iv.sqrt(ivf(q))
def lo(x): return mp.mpf(x.a)
def hi(x): return mp.mpf(x.b)

# ------------------------------------------------------------------ midpoint-radius arrays
UU = 2.0**-53; INF1 = 1 + 1e-12; TINY = 1e-290
class MR:
    """array of intervals [m-r, m+r]"""
    __slots__ = ("m", "r")
    def __init__(s, m, r=None):
        s.m = np.asarray(m, float); s.r = np.zeros_like(s.m) if r is None else np.asarray(r, float)
    def __getitem__(s, k): return MR(s.m[k], s.r[k])
    def __add__(s, o):
        o = o if isinstance(o, MR) else MR(o); m = s.m + o.m
        return MR(m, (s.r + o.r + 2*UU*np.abs(m))*INF1 + TINY)
    def __neg__(s): return MR(-s.m, s.r)
    def __sub__(s, o): return s + (-(o if isinstance(o, MR) else MR(o)))
    def __mul__(s, o):
        o = o if isinstance(o, MR) else MR(o); m = s.m*o.m
        return MR(m, (2*UU*np.abs(m) + s.r*(np.abs(o.m) + o.r) + np.abs(s.m)*o.r)*INF1 + TINY)
    def lower(s): return s.m - s.r - 4*UU*(np.abs(s.m) + s.r) - TINY
    def upper(s): return s.m + s.r + 4*UU*(np.abs(s.m) + s.r) + TINY
def mm(A, B):
    """matrix product with the dot product bound |fl(x.y)-x.y| <= n u/(1-n u) |x|.|y| (any order of summation)"""
    A = A if isinstance(A, MR) else MR(A); B = B if isinstance(B, MR) else MR(B)
    n = A.m.shape[-1]; a, b = np.abs(A.m), np.abs(B.m)
    r = (a @ b)*((n + 4)*2*UU) + A.r @ (b + B.r) + a @ B.r
    return MR(A.m @ B.m, r*INF1 + TINY)
def msum(A):
    """sum over the last axis"""
    return mm(A, np.ones((A.m.shape[-1], 1)))[..., 0]
def from_iv(L, shape):
    """list of mpmath intervals -> MR"""
    m = np.empty(len(L)); r = np.empty(len(L))
    for i, x in enumerate(L):
        a, b = lo(x), hi(x); c = float((a + b)/2); m[i] = c
        r[i] = float(max(b - mp.mpf(c), mp.mpf(c) - a))*(1 + 1e-10) + 1e-300
    return MR(m.reshape(shape), r.reshape(shape))

# ------------------------------------------------------------------ the kernel, exact up to square roots
def cg(m, l):
    """<3,m;l,0|3,m>, Racah's formula, Condon-Shortley phase"""
    f = factorial; j = 3
    pre = Fr((2*j+1)*f(l)*f(l)*f(2*j-l), f(2*j+l+1))
    s = Fr(0)
    for k in range(0, 2*l+1):
        d = [k, l-k, j-m-k, l-k, j-l+m+k, k]
        if min(d) < 0: continue
        p = 1
        for t in d: p *= f(t)
        s += Fr((-1)**k, p)
    return ivsqrt(pre)*f(j+m)*f(j-m)*f(l)*ivf(s)
MS = [3-a for a in range(7)]
DM = [sum((ivf(Fr(2*l+1, 7))*cg(m, l) for l in range(7)), iv.mpf(0)) for m in MS]
def dterms(m, k):
    """d^3_{mk}(theta) = sqrt((3+m)!(3-m)!(3+k)!(3-k)!) * sum of c * cos(theta/2)^e sin(theta/2)^g"""
    out = []; f = factorial
    for s in range(7):
        a = [3+k-s, s, m-k+s, 3-m-s]
        if min(a) < 0: continue
        out.append((Fr((-1)**(m-k+s), f(a[0])*f(a[1])*f(a[2])*f(a[3])), 6+k-m-2*s, m-k+2*s))
    return out
def pmul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] += x*y
    return r
def halfpow(a, b):
    r = [Fr(1)]
    for _ in range(a): r = pmul(r, [Fr(1, 2), Fr(1, 2)])
    for _ in range(b): r = pmul(r, [Fr(1, 2), Fr(-1, 2)])
    return r
def kernel_coeffs():
    """G[a][b][j]: G_ab(x)=sum_k D_k d_{a k} d_{b k} = sum_j G[a][b][j] x^j, times sqrt(1-x^2) when a-b is odd"""
    f = factorial; G = [[None]*7 for _ in range(7)]
    for a in range(7):
        for b in range(a, 7):
            odd = (b-a) % 2; tot = [iv.mpf(0)]*7
            for i, k in enumerate(MS):
                p = [Fr(0)]*7
                for c1, e1, g1 in dterms(MS[a], k):
                    for c2, e2, g2 in dterms(MS[b], k):
                        q = halfpow((e1+e2-odd)//2, (g1+g2-odd)//2)
                        for n, v in enumerate(q): p[n] += c1*c2*v*(Fr(1, 2) if odd else 1)
                w = DM[i]*(f(3+k)*f(3-k))
                tot = [t + w*ivf(v) for t, v in zip(tot, p)]
            s = ivsqrt(f(3+MS[a])*f(3-MS[a])*f(3+MS[b])*f(3-MS[b]))
            G[a][b] = G[b][a] = [s*t for t in tot]
    return G
G = kernel_coeffs()
def polyval(c, x):
    r = iv.mpf(0)
    for t in reversed(c): r = r*x + t
    return r
def pder(c): return [c[j]*j for j in range(1, len(c))]
W0 = G[0][0]; dW0 = pder(W0)
# ------------------------------------------------------------------ zeros of W_coh and delta0
def zeros():
    """isolates all sign changes of W0 on [-1,1] by bisection and proves the sign on the rest"""
    N = 4096; zs = []; sg = []
    def sign(c, x):
        v = polyval(c, x); return 1 if lo(v) > 0 else (-1 if hi(v) < 0 else 0)
    def cell(a, b, depth=0):
        X = iv.mpf([lo(ivf(a)), hi(ivf(b))]); s = sign(W0, X)
        if s: sg.append((a, b, s)); return
        if sign(dW0, X) and sign(W0, ivf(a))*sign(W0, ivf(b)) != 0:
            s1, s2 = sign(W0, ivf(a)), sign(W0, ivf(b))
            if s1 == s2: sg.append((a, b, s1)); return      # monotone, same signs
            p, q = a, b
            while q-p > Fr(1, 2**100):
                c = (p+q)/2; s = sign(W0, ivf(c))
                if s == s1: p = c
                elif s == s2: q = c
                else: break
            zs.append((iv.mpf([lo(ivf(p)), hi(ivf(q))]), s2)); sg.append((a, b, 0)); return
        if depth > 40: raise ValueError("zero isolation failed")
        c = (a+b)/2; cell(a, c, depth+1); cell(c, b, depth+1)
    for i in range(64): cell(Fr(i-32, 32), Fr(i-31, 32))
    return zs, sg
ZS, SG = zeros()
def antider(c, x): return x*polyval([t/(j+1) for j, t in enumerate(c)], x)
def intneg(c):
    """integral of the polynomial c over the set W0<0, which is (x1,x2) u (x3,x4)"""
    z = [t[0] for t in ZS]
    return antider(c, z[1])-antider(c, z[0])+antider(c, z[3])-antider(c, z[2])
AM = [-ivf(Fr(7, 2))*intneg(G[a][a]) for a in range(7)]     # a_m = -(7/2) int_{W0<0} G_mm dx
DEL0 = AM[0]

# ------------------------------------------------------------------ Claim 2: the local box
B0 = [Fr(1, 1024)]*5 + [Fr(3, 16384)]*2 + [Fr(3, 32768)]*2
def G_der(a, b, X):
    """enclosures of G_ab, G_ab', G_ab'' over the interval X inside (-1,1)"""
    c = G[a][b]; p, p1, p2 = polyval(c, X), polyval(pder(c), X), polyval(pder(pder(c)), X)
    if (a-b) % 2 == 0: return p, p1, p2
    s = iv.sqrt(1-X*X)
    return s*p, s*p1-X*p/s, s*p2-2*X*p1/s-p/(s*s*s)
def ab(x): return iv.mpf([max(mp.mpf(0), lo(x), -hi(x)), max(abs(lo(x)), abs(hi(x)))])
def up(x): return iv.mpf(hi(x))
def psd_rational(M):
    """exact LDL^T test, M symmetric matrix of Fractions, True iff positive definite"""
    n = len(M); A = [r[:] for r in M]
    for k in range(n):
        if A[k][k] <= 0: return False
        for i in range(k+1, n):
            f = A[i][k]/A[k][k]
            for j in range(k, n): A[i][j] -= f*A[k][j]
    return True
def tofr(x): # exact value of an mpf
    s, man, ex, _ = mp.mpf(x)._mpf_; v = Fr(int(man))*(Fr(2)**ex); return -v if s else v
IDX = [2, 3, 4, 5, 6]                                        # a = 3-m for m = 1,0,-1,-2,-3, frequency q = a
def local_matrix(c, B=B0):
    """lower bound matrix E with f_c(u) >= r^T E r for r=(|u_1|,|u_0|,|u_-1|,|u_-2|,|u_-3|), u in the box B"""
    B = [ivf(t) for t in B]
    rad = {2: B[0], 3: iv.sqrt(B[1]**2+B[2]**2), 4: iv.sqrt(B[3]**2+B[4]**2), 5: iv.sqrt(B[5]**2+B[6]**2), 6: iv.sqrt(B[7]**2+B[8]**2)}
    diag = {a: AM[a]-DEL0-ivf(c) for a in IDX}
    quart = {(a, b): iv.mpf(0) for a in IDX for b in IDX}
    tri = {}                                                 # cubic coefficients, key = sorted triple
    def addtri(k, v): k = tuple(sorted(k)); tri[k] = tri.get(k, iv.mpf(0)) + v
    ends = []; lam_gain = []
    for (z, sgn) in ZS:
        w1 = ab(polyval(dW0, z)); w2 = ab(polyval(pder(dW0), z))
        g = {a: ab(G_der(0, a, z)[0]) for a in IDX}; g1 = {a: ab(G_der(0, a, z)[1]) for a in IDX}
        sb = up(sum((2*rad[a]*g[a] for a in IDX), iv.mpf(0))/w1)      # |s| <= sb
        X = iv.mpf([lo(z-sb), hi(z+sb)]); ends.append((lo(X), hi(X)))
        w3 = ab(polyval(pder(pder(dW0)), X)); L2 = {a: ab(G_der(0, a, X)[2]) for a in IDX}
        h = ivf(Fr(7, 2)); sig = {a: g[a]/w1 for a in IDX}            # amplitude of s per |u_a|
        for a in IDX: diag[a] += h*g[a]**2/w1
        # cubic part: mean of  w2 s^3/6 + L' s^2/2 + Q s   (resonances a+b=c)
        for a in IDX:
            for b in IDX:
                e = a+b
                if e > 6: continue
                addtri((a, b, e), h*w2/6*6*sig[a]*sig[b]*sig[e])
                addtri((a, b, e), h/2*(2*sig[a]*sig[b]*g1[e] + 4*sig[a]*sig[e]*g1[b]))
        for a in IDX:
            for b in IDX:
                if b-a in IDX: addtri((b-a, a, b), h*2*sig[b-a]*ab(G_der(a, b, z)[0]))
        # quartic part: mean of  w3 s^4/24 + |L''| |s|^3/6 + |Q'| s^2/2
        L2max = up(sum((2*rad[a]*L2[a] for a in IDX), iv.mpf(0)))
        for a in IDX:
            quart[a, a] += h*(w3*sb**2/24 + L2max*sb/6)*2*sig[a]**2
            for b in IDX: quart[a, b] += h*sb**2/2*ab(G_der(a, b, X)[1])
    # linearise each triple a<=b<=c with one factor replaced by its maximum
    E = {(a, b): -quart[a, b] for a in IDX for b in IDX}
    for a in IDX: E[a, a] += diag[a]
    for k, v in tri.items():
        a, b, e = k; t = v*rad[a]/2; E[b, e] -= t; E[e, b] -= t
    ok = all(ends[i][1] < ends[i+1][0] for i in range(3)) and ends[0][0] > -1 and ends[3][1] < 1
    M = [[tofr(min(lo(E[a, b]), lo(E[b, a]))) for b in IDX] for a in IDX]
    return M, ok, diag

# ------------------------------------------------------------------ tables for the branch and bound certificates
K = 64; NG = 2**14; SC = 2.0**50
def anti_table():
    """integers F[i][j] with |F_j(x)*2^50 - F| <= 1, x=(i-NG)/NG, F_j antiderivative of x^j (j<7), x^(j-7) sqrt(1-x^2) (j>=7)"""
    F = np.zeros((2*NG+1, 13), dtype=np.int64); two50 = 2**50; e60 = mp.mpf(10)**-35
    for i in range(NG+1):
        x = iv.mpf(i)/NG; s2 = 1-x*x; s = iv.sqrt(s2) if i < NG else iv.mpf(0)
        if i == NG: As = iv.pi/2
        elif i == 0: As = iv.mpf(0)
        else:
            y = mp.asin(mp.mpf(i)/NG); As = iv.mpf([y-e60, y+e60])
            if not (hi(iv.sin(iv.mpf(y-e60))) < lo(x) and lo(iv.sin(iv.mpf(y+e60))) > hi(x)): raise ValueError("asin")
        v = []; p = x
        for j in range(7): v.append(p/(j+1)); p = p*x
        v.append((x*s+As)/2); v.append(-s2*s/3); q = x
        for j in range(2, 6): v.append((-q*s2*s+(j-1)*v[7+j-2])/(j+2)); q = q*x
        for j, t in enumerate(v):
            t = t*two50; n = int(mp.nint((lo(t)+hi(t))/2))
            if not (lo(t) >= n-1 and hi(t) <= n+1): raise ValueError("table")
            F[NG+i, j] = n
            power = j if j < 7 else j-7                      # integrand even -> antiderivative odd
            F[NG-i, j] = -n if power % 2 == 0 else n
    return F
RE = [0, None, 1, 2, 4, 6, 8]; IM = [None, None, None, 3, 5, 7, 9]
def form_tensors():
    """W(x,phi) = sum_ij Y_ij sum_{q,j} (KC[ij][q,j] cos q phi + KS[ij][q,j] sin q phi) basis_j(x), Y=yy^T"""
    Z = iv.mpf(0); KC = [Z]*(100*7*13); KS = [Z]*(100*7*13)
    def put(T, i, j, q, n, v): T[((i*10+j)*7+q)*13+n] = v
    for a in range(7):
        if RE[a] is None: continue
        for b in range(7):
            if RE[b] is None: continue
            # term conj(c_a) c_b e^{-i(b-a)phi} G_ab for all ordered pairs, real part
            q = abs(b-a); o = 7 if q % 2 else 0; sg = 1 if b > a else -1
            for n in range(6 if q % 2 else 7):
                v = G[a][b][n]
                put(KC, RE[a], RE[b], q, o+n, v)
                if IM[a] is not None and IM[b] is not None: put(KC, IM[a], IM[b], q, o+n, v)
                if q:
                    if IM[b] is not None: put(KS, RE[a], IM[b], q, o+n, v*sg)
                    if IM[a] is not None: put(KS, IM[a], RE[b], q, o+n, v*(-sg))
    return from_iv(KC, (100, 91)), from_iv(KS, (100, 91))
def trig_tables():
    c, s, w = [], [], []
    for q in range(7):
        w.append(2*iv.pi/K if q == 0 else 2*iv.sin(q*iv.pi/K)/q)
        for k in range(K):
            t = iv.pi*(q*(2*k+1))/K; c.append(iv.cos(t)); s.append(iv.sin(t))
    return from_iv(c, (7, K)), from_iv(s, (7, K)), from_iv(w, (7,))
def husimi_table():
    """rows: coefficients of Re and Im of <3;n|y> in y (10 real coordinates), n = (pi i/16, 2 pi k/24)"""
    R, I = [], []
    for i in range(1, 17):
        for k in range(24):
            if i == 16 and k: continue
            C, S = iv.cos(iv.pi*i/32), iv.sin(iv.pi*i/32); r = [iv.mpf(0)]*10; m = [iv.mpf(0)]*10
            if i == 16: C, S = iv.mpf(0), iv.mpf(1)
            for a in range(7):
                if RE[a] is None: continue
                v = ivsqrt(comb(6, a))*C**(6-a)*S**a if a not in (0, 6) else (C**6 if a == 0 else S**6)
                t = 2*iv.pi*(k*a)/24; ct, st = v*iv.cos(t), v*iv.sin(t)     # factor e^{-i a phi}
                r[RE[a]] = ct; m[RE[a]] = -st
                if IM[a] is not None: r[IM[a]] = st; m[IM[a]] = ct
            R += r; I += m
    return from_iv(R, (-1, 10)), from_iv(I, (-1, 10))
class Tables: pass
def make_tables():
    t = Tables(); t.F = anti_table(); t.KC, t.KS = form_tensors(); t.cos, t.sin, t.om = trig_tables(); t.HR, t.HI = husimi_table()
    N = 96; x = -np.cos(np.pi*np.arange(N)/(N-1)); x[0] = -1; x[-1] = 1; t.x = x
    s = np.sqrt(np.maximum(0, 1-x*x)); t.basis = np.stack([x**j for j in range(7)]+[s*x**j for j in range(6)])
    t.pref = from_iv([-7/(4*iv.pi)], ())
    t.del0 = float(hi(DEL0)); t.del0 += 1e-16                 # upper bound of delta0
    return t
def sector_edges(t, Y):
    """floating point only: a sign region {W_Y<0}, returned as signed edges on the grid 2^-14. Any output is admissible."""
    n = len(Y); y = Y.reshape(n, 100); cc = (y @ t.KC.m).reshape(n, 7, 13); cs = (y @ t.KS.m).reshape(n, 7, 13)
    C = np.einsum('nqj,qk->nkj', cc, t.cos.m) + np.einsum('nqj,qk->nkj', cs, t.sin.m)
    neg = (C @ t.basis) < 0; w = C @ t.basis
    I, k, i = np.nonzero(neg[:, :, :-1] != neg[:, :, 1:])
    a, b, fa, fb = t.x[i].copy(), t.x[i+1].copy(), w[I, k, i], w[I, k, i+1]; c = C[I, k]
    for _ in range(9):
        x = (a*fb-b*fa)/(fb-fa); s = np.sqrt(np.maximum(0, 1-x*x)); p = c[:, 6]; q = c[:, 12]
        for j in range(5, -1, -1): p = p*x+c[:, j]
        for j in range(4, -1, -1): q = q*x+c[:, 7+j]
        f = p+s*q; left = (f < 0) == (fa < 0)
        a, fa, fb, b = np.where(left, x, a), np.where(left, f, fa/2), np.where(left, fb/2, f), np.where(left, b, x)
    x = np.clip(np.rint(np.where(np.isfinite(x), x, t.x[i])*NG), -NG, NG).astype(np.int64)
    sg = np.where(neg[I, k, i], 1, -1)
    L = np.nonzero(neg[:, :, 0]); Rr = np.nonzero(neg[:, :, -1])
    I = np.concatenate([I, L[0], Rr[0]]); k = np.concatenate([k, L[1], Rr[1]])
    e = np.concatenate([x, np.full(len(L[0]), -NG), np.full(len(Rr[0]), NG)]); sg = np.concatenate([sg, np.full(len(L[0]), -1), np.full(len(Rr[0]), 1)])
    return I, k, e, sg
def check_region(n, I, k, e, sg):
    """in every sector the edges must alternate left end, right end, with increasing positions. Then S is a union of intervals."""
    o = np.lexsort((sg == -1, e, k, I)); I, k, e, sg = I[o], k[o], e[o], sg[o]
    # ties: zero-length pieces are allowed, the running count must stay in {0,1} at every distinct position
    key = I*K+k; cs = np.cumsum(sg); new = np.r_[True, key[1:] != key[:-1]]; start = np.r_[0, cs[:-1]][new]
    run = -(cs - np.repeat(start, np.diff(np.r_[np.nonzero(new)[0], len(key)])))
    last = np.r_[key[1:] != key[:-1], True]; distinct = last | np.r_[e[1:] != e[:-1], True]
    return bool(np.all(run[last] == 0) and np.all((run[distinct] >= 0) & (run[distinct] <= 1)))
def region_form(t, n, edges, c):
    """MR enclosure of the 10x10 matrix A_S - (delta0+c) on u, A_S - delta0 on the first coordinate"""
    I, k, e, sg = edges
    E = np.zeros((n*K, 13), dtype=np.int64); cnt = np.zeros(n*K, dtype=np.int64)
    np.add.at(E, I*K+k, t.F[e]*sg[:, None]); np.add.at(cnt, I*K+k, 1)
    if np.abs(E).max() >= 2**53: raise ValueError("overflow")
    E = MR((E/SC).reshape(n, K, 13).transpose(0, 2, 1), np.broadcast_to((cnt/SC).reshape(n, 1, K), (n, 13, K)))
    Hc = mm(E, MR(t.cos.m.T, t.cos.r.T)); Hs = mm(E, MR(t.sin.m.T, t.sin.r.T))      # n,13,7
    om = MR(t.om.m[None, None], t.om.r[None, None]); Hc = Hc*om; Hs = Hs*om
    v = lambda H: MR(H.m.transpose(0, 2, 1).reshape(n, 91), H.r.transpose(0, 2, 1).reshape(n, 91))
    A = mm(v(Hc), MR(t.KC.m.T, t.KC.r.T)) + mm(v(Hs), MR(t.KS.m.T, t.KS.r.T))
    A = A*t.pref; A = MR(A.m.reshape(n, 10, 10), A.r.reshape(n, 10, 10))
    d = np.diag([t.del0]+[0]*9); dc = np.diag([0]+[t.del0+c]*9) if c else np.diag([0]+[t.del0]*9)
    return A - MR(d+dc, np.diag([1e-18]*10))
def box_bound(A, c, h):
    """rigorous lower bound of y^T A y, y=(1,u), over |u-c|<=h, for every symmetric matrix in the enclosure A"""
    n = len(c); y = np.concatenate([np.ones((n, 1)), c], 1)
    g = mm(A, y[:, :, None])[:, :, 0]; f = msum(g*y)
    hh = MR(h[:, :, None])*h[:, None, :]; M = A[:, 1:, 1:]*hh; q = g[:, 1:]*h
    w, V = np.linalg.eigh((M.m+M.m.transpose(0, 2, 1))/2)
    N = np.einsum('nie,ne,nje->nij', V, np.maximum(0, -w), V)
    dd = np.abs(N).sum(2) + 1e-9*np.abs(M.m).max((1, 2))[:, None]
    P = M + MR(np.einsum('ni,ij->nij', dd, np.eye(9)))
    B = mm(mm(V.transpose(0, 2, 1), P), V)                    # congruence, then strict diagonal dominance
    off = np.abs(B.m)+B.r; di = np.einsum('nii->ni', off).copy(); dl = np.einsum('nii->ni', B.m)-np.einsum('nii->ni', B.r)
    psd = np.all(dl*(1-1e-12) > (off.sum(2)-di)*(1+1e-12)+1e-15*di, axis=1)
    t = np.clip(-np.einsum('nij,nj->ni', np.linalg.inv(P.m), q.m), -1, 1); b = q.m+np.einsum('nij,nj->ni', P.m, t)
    pd = np.einsum('nii->ni', P.m)
    for s in range(150):
        for i in range(9):
            nt = np.clip(t[:, i]-b[:, i]/pd[:, i], -1, 1); dt = nt-t[:, i]; t[:, i] = nt; b += P.m[:, :, i]*dt[:, None]
    b = q + mm(P, t[:, :, None])[:, :, 0]                     # half gradient of the convex form at t
    val = f - msum(MR(dd)) + msum((b+q)*t)
    gap = msum(MR(np.abs(b.m), b.r) + b*t)
    L = val - gap*2.0
    return np.where(psd, L.lower(), -np.inf)
def husimi_excluded(t, idx, c, h):
    y = np.concatenate([np.ones((len(c), 1)), c], 1); H = np.concatenate([np.zeros((len(c), 1)), h], 1)
    tot = MR(np.zeros(len(c)))
    for T in (t.HR, t.HI):
        R = T[idx]; v = msum(R*y); e = msum(MR(np.abs(R.m), R.r)*H); l = np.maximum(0, np.maximum(v.lower(), (-v).lower())-e.upper()*(1+1e-15))
        l = l*(1-1e-15); tot = tot + MR(l)*l
    return tot.lower() > 1
def read_certificate(path):
    """returns nested boxes and leaves. The tree is rebuilt here: each split halves the box, so the leaves cover the piece."""
    L = open(path).read().split("\n"); nb, npc = map(int, L[0].split())
    B = [[Fr(float(v)) for v in L[1+i].split()] for i in range(nb)]
    if B[0] != B0: raise ValueError("inner box")
    if any(len(b) != 9 for b in B) or any(B[s][i] > B[s+1][i] for s in range(nb-1) for i in range(9)): raise ValueError("nesting")
    pieces = []
    for s in range(nb-1):
        for i in range(9):
            for g in ((1,) if i < 3 else (1, -1)):
                lohi = []
                for j in range(9):
                    m = float(B[s][j] if j < i else B[s+1][j]); lohi.append((0.0 if j < 3 else -m, m))
                p, q = float(B[s][i]), float(B[s+1][i]); lohi[i] = (p, q) if g == 1 else (-q, -p)
                pieces.append(lohi)
    if len(pieces) != npc or len(L) < 1+nb+npc: raise ValueError("pieces")
    C, H, act, tq, HC, HH, HI, nodes = [], [], [], [], [], [], [], 0
    for ln, lohi in zip(L[1+nb:1+nb+npc], pieces):
        stack = [([(a+b)/2 for a, b in lohi], [(b-a)/2 for a, b in lohi])]
        for tok in ln.split():
            c, h = stack.pop(); nodes += 1
            if tok[0] == 'C':
                v = tok[1:].split(','); act.append(int(v[0])); tq.append([int(x) for x in v[1:]]); C.append(c); H.append(h)
            elif tok[0] == 'H': HI.append(int(tok[1:])); HC.append(c); HH.append(h)
            else:
                i = int(tok); h1 = h[:]; h1[i] = h[i]/2; c1 = c[:]; c2 = c[:]; c1[i] -= h1[i]; c2[i] += h1[i]
                stack.append((c2, h1)); stack.append((c1, h1))
        if stack: raise ValueError("tree not finished")
    r = [np.array(v, float).reshape(-1, 9) for v in (C, H, tq, HC, HH)]
    for v in (r[0], r[1], r[3], r[4]):                         # all centres and widths are multiples of 2^-50: no rounding above
        if np.any(v*SC != np.floor(v*SC)) or np.any(np.abs(v) > 2): raise ValueError("not dyadic")
    return B, nodes, r[0], r[1], np.array(act), r[2], r[3], r[4], np.array(HI, int)
def y_moment(c, h, act, tq):
    m = c+h*tq/999.0; y = np.concatenate([np.ones((len(c), 1)), m], 1); Y = y[:, :, None]*y[:, None, :]
    v = np.maximum(0, h*h-(m-c)**2)*((act[:, None] >> np.arange(9)) & 1)
    Y[:, np.arange(1, 10), np.arange(1, 10)] += v; return Y
def leaf_bounds(t, c, h, act, tq, cc, chunk=400):
    out = np.empty(len(c))
    for s in range(0, len(c), chunk):
        z = slice(s, s+chunk); n = len(c[z]); ed = sector_edges(t, y_moment(c[z], h[z], act[z], tq[z]))
        if not check_region(n, *ed): raise ValueError("region")
        out[z] = box_bound(region_form(t, n, ed, cc), c[z], h[z])
    return out
def run_certificate(t, name, cc):
    B, nodes, C, H, act, tq, HC, HH, HI = read_certificate(os.path.join(HERE, name))
    # outer box must contain the domain: |u_m|^2 <= 1/(binom(6,a) (1-a/6)^(6-a) (a/6)^a), exact
    ok = True
    for a, j in ((2, 0), (3, 1), (3, 2), (4, 3), (4, 4), (5, 5), (5, 6), (6, 7), (6, 8)):
        v = comb(6, a)*Fr(6-a, 6)**(6-a)*Fr(a, 6)**a; ok &= B[-1][j]**2*v >= 1
    lb = leaf_bounds(t, C, H, act, tq, cc); hx = husimi_excluded(t, HI, HC, HH) if len(HI) else np.array([True])
    return dict(ok=bool(ok and np.all(lb > 0) and np.all(hx)), box=ok, nodes=nodes, cert=len(C), bad=int(np.sum(~(lb > 0))), minlb=float(lb.min()),
                minrel=float((lb/np.sum((np.abs(C)+H)**2, 1)).min()), hus=len(HI), husbad=int(np.sum(~hx)), data=(C, H, act, tq, lb))
E
cat > scripts/t1.py <<'E'
import sys,time; sys.path.insert(0,'out')
import numpy as np, verify as V
from mpmath import mp
t=time.time()
print("D",[mp.nstr(V.lo(x),10) for x in V.DM]); print("d0",V.DEL0); print("zeros",[(mp.nstr(V.lo(z),12),s) for z,s in V.ZS])
for c in ("0","0.15","0.155","0.16"):
    M,ok,d=V.local_matrix(V.Fr(c)); print(c,ok,V.psd_rational(M)); 
    if c=="0": print(np.array(M,float).round(4)); print([mp.nstr(V.lo(d[a]),8) for a in V.IDX])
print(time.time()-t); T=V.make_tables(); print("tables",time.time()-t)
r=V.run_certificate(T,"cert_c0.txt",0.0); r.pop('data'); print(r,time.time()-t)
E
python3 -I -c "import sys;sys.argv=['x'];exec(open('scripts/t1.py').read())"
````

### TOOL RESULT  2026-12-30T22:32:19

````
Wed Dec 30 22:32:11 UTC 2026
D ['1.839050983', '-1.473649778', '1.029411106', '-0.5744050211', '0.2307188464', '-0.05782244716', '0.006696310559']
d0 [0.00311284218044605547840593701260971909836368088, 0.00311284218044605547840593701334306353203563545]
zeros [('-0.951098270264', -1), ('-0.752902511784', 1), ('-0.437244305098', -1), ('-0.0644660719192', 1)]
0 True True
[[ 1.56100e-01 -4.50000e-03 -5.30000e-03 -4.80000e-03 -3.60000e-03]
 [-4.50000e-03  2.98700e-01 -5.90000e-03 -5.70000e-02 -4.81000e-02]
 [-5.30000e-03 -5.90000e-03  4.44000e-01 -4.60000e-03 -4.12000e-02]
 [-4.80000e-03 -5.70000e-02 -4.60000e-03  2.54696e+01 -2.00000e-03]
 [-3.60000e-03 -4.81000e-02 -4.12000e-02 -2.00000e-03  9.69727e+01]]
['0.15948967', '0.31564111', '0.45690628', '25.938645', '98.714285']
0.15 True True
0.155 True True
0.16 True False
0.12833261489868164
tables 6.801688194274902
{'ok': False, 'box': True, 'nodes': 3183, 'cert': 1673, 'bad': 1673, 'minlb': -inf, 'minrel': -inf, 'hus': 1, 'husbad': 0} 7.216473579406738
````

### TOOL CALL Bash  2026-12-30T22:32:27

````
command:
cd /WORK; cat > scripts/t2.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V, pickle
np.set_printoptions(linewidth=170,precision=3)
T=V.make_tables(); pickle.dump({k:getattr(T,k) if not isinstance(getattr(T,k),V.MR) else (getattr(T,k).m,getattr(T,k).r) for k in T.__dict__},open('runs/T.pkl','wb'))
B,nodes,C,H,act,tq,HC,HH,HI=V.read_certificate('out/cert_c0.txt')
c,h=C[:4],H[:4]; ed=V.sector_edges(T,V.y_moment(c,h,act[:4],tq[:4])); print(len(ed[0]),V.check_region(4,*ed)); A=V.region_form(T,4,ed,0.)
print(A.m[0]); print("r",A.r.max(), T.F[-1]/V.SC, [ (k,getattr(T,k).r.max()) for k in ('KC','KS','cos','sin','om','pref')])
hh=V.MR(h[:, :, None])*h[:, None, :]; M=A[:, 1:, 1:]*hh; print("M",np.abs(M.m[0]).max(),M.r[0].max()); print(h[0])
E
python3 -I -c "exec(open('scripts/t2.py').read())"
````

### TOOL RESULT  2026-12-30T22:32:34

````
1024 True
[[-6.317e-01 -1.744e-05  9.961e-04  1.006e-03 -1.042e-03 -1.051e-03 -5.495e-06 -4.160e-06 -2.747e-05 -2.768e-05]
 [-1.744e-05 -1.099e-01 -1.974e-04 -6.938e-06  2.056e-04 -9.796e-05 -5.761e-04 -5.765e-04  1.159e-03  1.159e-03]
 [ 9.961e-04 -1.974e-04 -4.672e-01 -0.000e+00  1.091e-04 -1.295e-06  1.474e-04  3.032e-05  1.723e-04  1.723e-04]
 [ 1.006e-03 -6.938e-06 -0.000e+00 -4.672e-01  1.295e-06  1.091e-04 -3.032e-05  1.474e-04 -1.723e-04  1.723e-04]
 [-1.042e-03  2.056e-04  1.091e-04  1.295e-06  5.864e-02 -0.000e+00 -3.284e-05 -4.847e-08 -2.745e-05 -6.119e-06]
 [-1.051e-03 -9.796e-05 -1.295e-06  1.091e-04 -0.000e+00  5.864e-02  4.847e-08 -3.284e-05  6.119e-06 -2.745e-05]
 [-5.495e-06 -5.761e-04  1.474e-04 -3.032e-05 -3.284e-05  4.847e-08 -1.283e-02 -0.000e+00  5.304e-06  2.119e-08]
 [-4.160e-06 -5.765e-04  3.032e-05  1.474e-04 -4.847e-08 -3.284e-05 -0.000e+00 -1.283e-02 -2.119e-08  5.304e-06]
 [-2.747e-05  1.159e-03  1.723e-04 -1.723e-04 -2.745e-05  6.119e-06  5.304e-06 -2.119e-08 -2.160e-03 -0.000e+00]
 [-2.768e-05  1.159e-03  1.723e-04  1.723e-04 -6.119e-06 -2.745e-05  2.119e-08  5.304e-06 -0.000e+00 -2.160e-03]]
r 1.3056725690773243e-12 [1.    0.5   0.333 0.25  0.2   0.167 0.143 0.785 0.    0.196 0.    0.098 0.   ] [('KC', np.float64(1.0459237150385672e-15)), ('KS', np.float64(1.0459237150385672e-15)), ('cos', np.float64(4.8183447941154964e-17)), ('sin', np.float64(4.8183447941154964e-17)), ('om', np.float64(3.99553953463042e-18)), ('pref', np.float64(3.495125486099806e-17))]
M 1.1137733194024973e-07 3.11334203464713e-19
[0. 0. 0. 0. 0. 0. 0. 0. 0.]
````

### TOOL CALL Bash  2026-12-30T22:32:42

````
command:
cd /WORK; sed -i 's/t\.F\[e\]\*sg/t.F[e+NG]*sg/' out/verify.py; cat > scripts/t3.py <<'E'
import sys,time,cProfile; sys.path.insert(0,'out')
import numpy as np, verify as V
T=V.make_tables(); t=time.time()
r=V.run_certificate(T,"cert_c0.txt",0.0); d=r.pop('data'); print(r,time.time()-t)
t=time.time(); r=V.run_certificate(T,"cert_c015.txt",0.15); d=r.pop('data'); print(r,time.time()-t); np.save('runs/lb015.npy',d[4])
E
time python3 -I -c "exec(open('scripts/t3.py').read())"
````

### TOOL RESULT  2026-12-30T22:32:57

````
{'ok': False, 'box': True, 'nodes': 3183, 'cert': 1673, 'bad': 1655, 'minlb': -inf, 'minrel': -inf, 'hus': 1, 'husbad': 0} 0.412952184677124
{'ok': False, 'box': True, 'nodes': 73373, 'cert': 35888, 'bad': 35546, 'minlb': -inf, 'minrel': -inf, 'hus': 881, 'husbad': 0} 8.289089441299438

real	0m15.492s
user	0m15.391s
sys	0m0.088s
````

## ASSISTANT  2026-12-30T22:33:00

The whole certificate checks in about 8 seconds. The remaining failure is my bug: the congruence should use the eigenvectors of the shifted matrix, not those of the original.

### TOOL CALL Bash  2026-12-30T22:33:02

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("    B = mm(mm(V.transpose(0, 2, 1), P), V)  ","    V = np.linalg.eigh((P.m+P.m.transpose(0, 2, 1))/2)[1]\n    B = mm(mm(V.transpose(0, 2, 1), P), V)  ")
open('out/verify.py','w').write(s)
E
python3 -I -c "exec(open('scripts/t3.py').read())"
````

### TOOL RESULT  2026-12-30T22:33:17

````
{'ok': False, 'box': True, 'nodes': 3183, 'cert': 1673, 'bad': 121, 'minlb': -0.00015899929715978956, 'minrel': -0.16464727449112768, 'hus': 1, 'husbad': 0} 0.4286839962005615
{'ok': False, 'box': True, 'nodes': 73373, 'cert': 35888, 'bad': 1312, 'minlb': -0.001273563140844732, 'minrel': -0.15339097137150617, 'hus': 881, 'husbad': 0} 8.539676427841187
````

### TOOL CALL Bash  2026-12-30T22:33:23

````
command:
cd /WORK; cat > scripts/t4.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V
np.set_printoptions(linewidth=170,precision=4)
T=V.make_tables()
B,nodes,C,H,act,tq,HC,HH,HI=V.read_certificate('out/cert_c0.txt')
lb=V.leaf_bounds(T,C,H,act,tq,0.); b=np.nonzero(~(lb>0))[0]; print(len(b), np.bincount(act[b]>=0), np.unique(act[b],return_counts=True)); 
for i in b[:3]:
    print(i,lb[i],"act",bin(act[i]),"\n c",C[i],"\n h",H[i],"\n t",tq[i]/999)
    Y=V.y_moment(C[i:i+1],H[i:i+1],act[i:i+1],tq[i:i+1]); ed=V.sector_edges(T,Y); A=V.region_form(T,1,ed,0.)
    print(" G",(A.m[0]*Y[0]).sum(), "nedges",len(ed[0]))
    # brute-force float region
    import numpy as np
    xs=np.linspace(-1,1,20001); 
E
python3 -I -c "exec(open('scripts/t4.py').read())"
````

### TOOL RESULT  2026-12-30T22:33:30

````
121 [  0 121] (array([510, 511]), array([112,   9]))
301 -2.0126802959883458e-07 act 0b111111110 
 c [ 0.0029  0.001   0.001  -0.0029 -0.002  -0.0002  0.      0.      0.    ] 
 h [0.001  0.001  0.001  0.001  0.002  0.0002 0.0007 0.0004 0.0004] 
 t [-1.     -0.7257 -0.8068  1.      0.8248  0.9049  0.0541 -0.1251 -0.023 ]
 G 2.1543199951410755e-06 nedges 266
304 -3.064576996506642e-06 act 0b111111111 
 c [ 0.0029  0.001   0.001  -0.0029  0.002  -0.0004  0.      0.      0.    ] 
 h [0.001  0.001  0.001  0.001  0.002  0.0004 0.0007 0.0004 0.0004] 
 t [-1.     -0.6787 -0.8318  1.     -0.8478  1.      0.0661 -0.1271  0.03  ]
 G 2.104385308804733e-06 nedges 266
306 -3.599306337642186e-06 act 0b111111110 
 c [ 0.0029  0.001   0.001  -0.001  -0.0029  0.     -0.0004  0.      0.    ] 
 h [0.001  0.001  0.001  0.001  0.001  0.0007 0.0004 0.0004 0.0004] 
 t [-1.     -0.8048 -0.6236  0.8739  1.      0.033   0.953   0.0531 -0.0671]
 G 2.0453000759608683e-06 nedges 266
````

### TOOL CALL Bash  2026-12-30T22:33:36

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("    for _ in range(9):\n        x = (a*fb-b*fa)/(fb-fa)","    side = np.zeros(len(a), int)\n    for _ in range(12):\n        x = np.where(fb == fa, a, (a*fb-b*fa)/np.where(fb == fa, 1, fb-fa))")
s=s.replace("        a, fa, fb, b = np.where(left, x, a), np.where(left, f, fa/2), np.where(left, fb/2, f), np.where(left, b, x)\n",
"""        fa, fb = np.where(left, f, np.where(side == 2, fa/2, fa)), np.where(left, np.where(side == 1, fb/2, fb), f)
        a, b = np.where(left, x, a), np.where(left, b, x); side = np.where(left, 1, 2)
""")
open('out/verify.py','w').write(s)
E
python3 -I -c "exec(open('scripts/t3.py').read())"
````

### TOOL RESULT  2026-12-30T22:33:55

````
{'ok': False, 'box': True, 'nodes': 3183, 'cert': 1673, 'bad': 119, 'minlb': -0.00015806958388590612, 'minrel': -0.16442212154329752, 'hus': 1, 'husbad': 0} 0.5392205715179443
{'ok': False, 'box': True, 'nodes': 73373, 'cert': 35888, 'bad': 1256, 'minlb': -0.001276526366254709, 'minrel': -0.15369048831467844, 'hus': 881, 'husbad': 0} 10.87287425994873
````

### TOOL CALL Bash  2026-12-30T22:34:04

````
command:
cd /WORK; cat > scripts/leaf.cpp <<'E'
#include "../out/src/bb.h"
int main(){init();R c[9],h[9],t[9];int ab;if(scanf("%d",&ab)!=1)return 1;for(R&x:c)if(scanf("%lf",&x)!=1)return 1;for(R&x:h)if(scanf("%lf",&x)!=1)return 1;for(R&x:t)if(scanf("%lf",&x)!=1)return 1;
 R y[10];y[0]=1;R m[9];for(int i=0;i<9;i++)y[i+1]=m[i]=c[i]+h[i]*t[i]/999;Mat Y,A;for(int i=0;i<100;i++)Y[i]=y[i/10]*y[i%10];for(int i=0;i<9;i++)if(ab>>i&1)Y[(i+1)*11]+=max(0.,h[i]*h[i]-(m[i]-c[i])*(m[i]-c[i]));
 R G=build(Y,A),dd[9];R v=qp(A,c,h,m,dd,200);printf("G %.6g v %.6g\n",G,v);for(int i=0;i<100;i++)printf("%.17g ",A[i]);puts("");for(R x:dd)printf("%.4g ",x);puts("");}
E
g++ -O3 -march=native -ffast-math -o runs/leaf scripts/leaf.cpp
cat > scripts/t5.py <<'E'
import sys,subprocess; sys.path.insert(0,'out')
import numpy as np, verify as V
np.set_printoptions(linewidth=170,precision=4)
T=V.make_tables()
B,nodes,C,H,act,tq,HC,HH,HI=V.read_certificate('out/cert_c0.txt')
lb=V.leaf_bounds(T,C,H,act,tq,0.); b=np.nonzero(~(lb>0))[0]
for i in list(b[:2])+[int(np.argmin(lb))]:
    r=subprocess.run(['runs/leaf'],input=' '.join(map(repr,[int(act[i])]+[float(x) for v in (C[i],H[i],tq[i]) for x in v])),capture_output=True,text=True).stdout.split('\n')
    A=np.array(r[1].split(),float).reshape(10,10); Y=V.y_moment(C[i:i+1],H[i:i+1],act[i:i+1],tq[i:i+1]); ed=V.sector_edges(T,Y); A2=V.region_form(T,1,ed,0.)
    print(i,r[0],"py lb",lb[i],"py on C++ A:",V.box_bound(V.MR(A[None]),C[i:i+1],H[i:i+1]),"maxdiff A",np.abs(A-A2.m[0]).max(), r[2])
E
python3 -I -c "exec(open('scripts/t5.py').read())"
````

### TOOL RESULT  2026-12-30T22:34:12

````
301 G 2.04278e-06 v 2.1445e-07 py lb -1.961790293710148e-07 py on C++ A: [2.1445e-07] maxdiff A 0.0020161936050690893 3.645e-09 5.484e-07 5.491e-07 5.529e-07 2.202e-06 1.389e-08 2.183e-07 7.722e-08 7.723e-08 
304 G 2.04869e-06 v 3.09157e-07 py lb -3.064042162415424e-06 py on C++ A: [3.0916e-07] maxdiff A 0.0019387542255715575 4.202e-09 5.493e-07 5.5e-07 5.533e-07 2.202e-06 5.5e-08 2.184e-07 7.721e-08 7.723e-08 
1331 G 6.47783e-05 v 3.89099e-05 py lb -0.00015806958388590612 py on C++ A: [3.891e-05] maxdiff A 0.0050340036226626805 1.432e-05 0.0005683 3.594e-05 0.0001432 8.927e-06 1.544e-05 1.447e-05 2.001e-05 1.954e-05
````

### TOOL CALL Bash  2026-12-30T22:34:18

````
command:
cd /WORK; sed -i 's/    N = 96; x = -np.cos/    N = 64; x = -np.cos/' out/verify.py; python3 -I -c "exec(open('scripts/t3.py').read())"
````

### TOOL RESULT  2026-12-30T22:34:36

````
{'ok': True, 'box': True, 'nodes': 3183, 'cert': 1673, 'bad': 0, 'minlb': 3.1031181061677935e-10, 'minrel': 6.874399812699606e-06, 'hus': 1, 'husbad': 0} 0.5183713436126709
{'ok': True, 'box': True, 'nodes': 73373, 'cert': 35888, 'bad': 0, 'minlb': 1.0200015197163919e-10, 'minrel': 1.0575660226589396e-06, 'hus': 881, 'husbad': 0} 10.408662557601929
````

### TOOL CALL Bash  2026-12-30T22:36:21

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
- 22:37 UTC: verify.py functions pass: both certificates (c=0: 1673 cert+1 husimi, c=0.15: 35888+881), local lemma PD at c=0.15 (even 0.155), exact lambda_1=0.15949 (brief's .1597 was quadrature error).
  Checker x-grid must equal the search grid (64 Chebyshev nodes), otherwise near-tangent slivers change S and some leaves fail.
- Todo: claim 5 (constant 4/25 fails, u1=1/100), controls, independent random test, proof.md.
E
python3 - <<'E'
s=open('out/verify.py').read()
# strict dominance: off-diagonal sum computed without cancellation
s=s.replace("""    off = np.abs(B.m)+B.r; di = np.einsum('nii->ni', off).copy(); dl = np.einsum('nii->ni', B.m)-np.einsum('nii->ni', B.r)
    psd = np.all(dl*(1-1e-12) > (off.sum(2)-di)*(1+1e-12)+1e-15*di, axis=1)
""","""    dl = np.einsum('nii->ni', B.lower()); off = (np.abs(B.m)+B.r)*(1-np.eye(9))
    psd = np.all(dl > off.sum(2)*(1+1e-12), axis=1)
""")
# generic zero isolation
s=s.replace('''def zeros():
    """isolates all sign changes of W0 on [-1,1] by bisection and proves the sign on the rest"""
    N = 4096; zs = []; sg = []''','''def zeros(W0):
    """isolates all sign changes of the polynomial W0 on [-1,1] by bisection and proves the sign on the rest"""
    dW0 = pder(W0); zs = []; sg = []''')
s=s.replace("ZS, SG = zeros()","ZS, SG = zeros(W0)")
s=s.replace('''def intneg(c):
    """integral of the polynomial c over the set W0<0, which is (x1,x2) u (x3,x4)"""
    z = [t[0] for t in ZS]
''','''def intneg(c, Z=None):
    """integral of the polynomial c over the set (x1,x2) u (x3,x4), x_i the four zeros"""
    z = [t[0] for t in (Z or ZS)]
''')
s+='''
# ------------------------------------------------------------------ Claim 5: the constant cannot be 4/25
def ratio_upper(u, M):
    """upper bound of (delta-delta0)/(1-H) for psi ~ |3> + u|1>. w = G_00 + 2 u tau G_02 + u^2 G_22, tau = cos 2 phi.
    j(tau) = int (w)_- dx is convex in tau, so it lies below its chords between the nodes tau_i = cos(pi i/M)."""
    u = ivf(u); th = [iv.pi*i/M for i in range(M+1)]; ta = [iv.cos(t) for t in th]; js = []
    for t in ta:
        c = [a+2*u*t*b+u*u*d for a, b, d in zip(G[0][0], G[0][2], G[2][2])]
        Z, S = zeros(c)
        if [z[1] for z in Z] != [-1, 1, -1, 1]: raise ValueError("sign pattern")
        js.append(-intneg(c, Z))
    tot = iv.mpf(0)
    for i in range(M):
        sl = (js[i+1]-js[i])/(ta[i+1]-ta[i]); tot += (js[i]-sl*ta[i])*(th[i+1]-th[i]) + sl*(iv.sin(th[i+1])-iv.sin(th[i]))
    J = ivf(Fr(7, 2))*tot/iv.pi
    return (J-DEL0*(1+u*u))/(u*u)

# ------------------------------------------------------------------ Claim 6: definition, arithmetic, random states (tests, not proof)
def spin_ops():
    m = np.array(MS, float); Jz = np.diag(m); Jp = np.zeros((7, 7))
    for i in range(1, 7): Jp[i-1, i] = np.sqrt(12-m[i]*(m[i]+1))
    return (Jp+Jp.T)/2, (Jp-Jp.T)/2j, Jz
def def_test(t, rng):
    """W from the definition (eigenvectors of n.J) against the kernel tables, and the matrix A_S against direct quadrature"""
    Jx, Jy, Jz = spin_ops(); D = np.array([float(lo(x)) for x in DM]); worst = 0.0
    for _ in range(200):
        c = rng.normal(size=7)+1j*rng.normal(size=7); c[1] = 0; c[0] = abs(c[0]); c[2] = abs(c[2]); th, ph = np.arccos(rng.uniform(-1, 1)), rng.uniform(0, 2*np.pi)
        w, V = np.linalg.eigh(np.sin(th)*np.cos(ph)*Jx+np.sin(th)*np.sin(ph)*Jy+np.cos(th)*Jz)
        Wd = (np.abs(V.conj().T @ c)**2) @ D[::-1]
        y = np.array([c[0].real, c[2].real, c[3].real, c[3].imag, c[4].real, c[4].imag, c[5].real, c[5].imag, c[6].real, c[6].imag])
        x = np.cos(th); b = np.array([x**j for j in range(7)]+[np.sin(th)*x**j for j in range(6)]); Y = np.outer(y, y).ravel()
        q = np.arange(7)*ph; W2 = (Y @ t.KC.m).reshape(7, 13) @ b @ np.cos(q) + (Y @ t.KS.m).reshape(7, 13) @ b @ np.sin(q)
        worst = max(worst, abs(Wd-W2))
    return worst
def arith_test(rng):
    """containment of exact results (rational arithmetic) in midpoint-radius results, including huge and tiny arguments"""
    for sc in (1.0, 1e-9, 1e9, 1e-140, 1e140, 1e-160):
        for _ in range(60):
            a = rng.normal(size=(1, 9))*sc*10.0**rng.integers(-6, 7, (1, 9)); b = rng.normal(size=(9, 1)); ra = np.abs(a)*1e-10; rb = np.abs(b)*1e-7
            P = mm(MR(a, ra), MR(b, rb)); s = rng.choice([-1, 0, 1], 9); e = rng.choice([-1, 0, 1], 9)
            x = [Fr(float(a[0, i]))+int(s[i])*Fr(float(ra[0, i])) for i in range(9)]; y = [Fr(float(b[i, 0]))+int(e[i])*Fr(float(rb[i, 0])) for i in range(9)]
            ex = sum(p*q for p, q in zip(x, y)); L, U = P.lower()[0, 0], P.upper()[0, 0]
            if not (Fr(float(L)) <= ex <= Fr(float(U))): return False
            S = MR(a, ra)+MR(b.T, rb.T); T = MR(a, ra)*MR(b.T, rb.T)
            for i in range(9):
                if not (Fr(float(S.lower()[0, i])) <= x[i]+y[i] <= Fr(float(S.upper()[0, i]))): return False
                if not (Fr(float(T.lower()[0, i])) <= x[i]*y[i] <= Fr(float(T.upper()[0, i]))): return False
    return True
def table_test(t, rng):
    """antiderivative table against mpmath quadrature at random grid points and at both ends"""
    for i in [0, 1, 2*NG-1, 2*NG]+[int(v) for v in rng.integers(0, 2*NG+1, 12)]:
        x = mp.mpf(i-NG)/NG
        for j in range(13):
            f = (lambda s: s**j) if j < 7 else (lambda s: s**(j-7)*mp.sqrt(1-s*s)); sub = mp.quad(lambda a: f(mp.sin(a))*mp.cos(a), [0, mp.asin(x)/2, mp.asin(x)])
            e = (mp.mpf(int(t.F[i, j]))-mp.mpf(int(t.F[NG, j])))/2**50
            if abs(e-sub) > 2.001*mp.mpf(2)**-50: return False
    return True

# ------------------------------------------------------------------ main
def main():
    res = []
    def claim(n, ok, txt): res.append(bool(ok)); print("CLAIM %d: %s  %s  [%.0f s]" % (n, "PASS" if ok else "FAIL", txt, time.time()-T0), flush=True)
    D0L, D0U = mp.mpf("0.003112842180446"), mp.mpf("0.003112842180447")
    pat = [z[1] for z in ZS] == [-1, 1, -1, 1]; cover = SG[0][0] == -1 and SG[-1][1] == 1 and all(SG[i][1] == SG[i+1][0] for i in range(len(SG)-1))
    claim(1, pat and cover and D0L < lo(DEL0) and hi(DEL0) < D0U, "W_coh has exactly four zeros, 0.003112842180446 < delta(|3>) < 0.003112842180447")
    c = Fr(3, 20); M, ends, dg = local_matrix(c)
    claim(2, pat and ends and psd_rational(M), "local box: f_c(u) >= r^T E r with E positive definite, c = 3/20 (Lemma 5)")
    t = make_tables(); r0 = run_certificate(t, "cert_c0.txt", 0.0)
    claim(3, r0["ok"] and ends and pat and psd_rational(local_matrix(Fr(0))[0]), "c = 0, all of the domain outside the local box: %d nodes, %d sign-region leaves (%d fail), %d Husimi leaves (%d fail), smallest certified bound %.1e"
          % (r0["nodes"], r0["cert"], r0["bad"], r0["hus"], r0["husbad"], r0["minlb"]))
    cf = 0.15                                                  # double nearest to 3/20, checked to be >= 3/20 or corrected upward
    if Fr(cf) < c: cf = float(np.nextafter(cf, 1))
    r1 = run_certificate(t, "cert_c015.txt", cf)
    claim(4, r1["ok"] and res[1] and Fr(cf) >= c, "c = 3/20, same domain: %d nodes, %d sign-region leaves (%d fail), %d Husimi leaves (%d fail), smallest certified bound %.1e"
          % (r1["nodes"], r1["cert"], r1["bad"], r1["hus"], r1["husbad"], r1["minlb"]))
    q = ratio_upper(Fr(1, 100), 24)
    claim(5, hi(q) < mp.mpf("0.1596"), "psi ~ |3> + |1>/100 has (delta-delta0)/(1-H) < 0.1596, so 3/20 cannot be replaced by 4/25")
    rng = np.random.default_rng(1); w = def_test(t, rng)
    # negative controls
    C, H, act, tq, lb = r0["data"]; n1 = leaf_bounds(t, C[:300], H[:300], act[:300], tq[:300], 0.17)
    keep = t.del0; t.del0 = keep*1.01; n2 = leaf_bounds(t, C[:300], H[:300], act[:300], tq[:300], 0.0); t.del0 = keep
    n3 = psd_rational(local_matrix(Fr(4, 25))[0]); n4 = husimi_excluded(t, np.array([5]), np.zeros((1, 9)), np.full((1, 9), .01))[0]
    I = np.zeros(2, int); n5 = check_region(1, I, I, np.array([5, 9]), np.array([1, -1]))
    try:
        txt = open(os.path.join(HERE, "cert_c0.txt")).read().split("\\n"); import tempfile
        i = next(i for i in range(20, len(txt)) if len(txt[i].split()) > 3); txt[i] = " ".join(txt[i].split()[:-1])
        with tempfile.NamedTemporaryFile("w", delete=False) as h: h.write("\\n".join(txt))
        read_certificate(h.name); n6 = True
    except ValueError: n6 = False
    finally: os.unlink(h.name)
    ctrl = [bool(np.all(n1 > 0)), bool(np.all(n2 > 0)), n3, bool(n4), n5, n6]
    claim(6, w < 1e-12 and arith_test(rng) and table_test(t, rng) and not any(ctrl), "tests: kernel against the definition (largest difference below 1e-12), arithmetic, tables. "
          "Six wrong inputs rejected (c=0.17, delta0+1%, local c=4/25, false Husimi leaf, reversed region, truncated tree)")
    print("ALL CLAIMS PASS" if all(res) else "SOME CLAIM FAILS"); return 0 if all(res) else 1
if __name__ == "__main__": sys.exit(main())
'''
open('out/verify.py','w').write(s)
E
cat > out/src/random_test.py <<'E'
# Independent floating-point test of delta(psi) >= delta0 + (3/20)(1-H(psi)). Shares no code with verify.py or the search.
# W is evaluated from the definition: D_m from sympy Clebsch-Gordan coefficients, rotated states from exponentials of J_y.
import sys, numpy as np
from scipy.optimize import minimize
from sympy.physics.quantum.cg import CG
m = np.arange(3, -4, -1); D = np.array([sum((2*l+1)/7*float(CG(3, k, l, 0, 3, k).doit()) for l in range(7)) for k in m.tolist()])
Jp = np.diag(np.sqrt(12-m[1:]*(m[1:]+1.0)), 1); Jy = (Jp-Jp.T)/2j; w, V = np.linalg.eigh(Jy)
NX, NP = 400, 96; x, wx = np.polynomial.legendre.leggauss(NX); ph = 2*np.pi*np.arange(NP)/NP
d = np.einsum('ab,kb,cb->kac', V, np.exp(-1j*np.outer(np.arccos(x), w)), V.conj()).real; e = np.exp(1j*np.outer(ph, m))
def W(c): a = np.einsum('pa,a,kab->pkb', e, c, d); return (np.abs(a)**2), np.abs(a[:, :, 0])**2
def delta(c): p, h = W(c/np.linalg.norm(c)); return (np.maximum(0, -(p @ D)) @ wx).mean()*3.5
def H(c):
    c = c/np.linalg.norm(c); p, h = W(c); i, k = np.unravel_index(h.argmax(), h.shape)
    b = np.sqrt([1, 6, 15, 20, 15, 6, 1]); f = lambda t: -abs(sum(b[a]*np.cos(t[0]/2)**(6-a)*np.sin(t[0]/2)**a*np.exp(-1j*a*t[1])*c[a] for a in range(7)))**2
    return -minimize(f, [np.arccos(x[k]), ph[i]], method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-14)).fun
rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); d0 = delta(np.eye(7)[0].astype(complex)); worst = [9, 9]
def R(c): return (delta(c)-d0)/max(1e-300, 1-H(c))
for i in range(n):
    c = rng.normal(size=7)+1j*rng.normal(size=7)
    if i % 2: c = c*10**rng.uniform(-3, 0, 7)*10**rng.uniform(-2, 0); c[0] = 1
    if 1-H(c) > 1e-3: worst[i % 2] = min(worst[i % 2], R(c))
print("delta0 (quadrature) %.7f  smallest ratio (delta-delta0)/(1-H): random %.4f, near coherent %.4f" % (d0, *worst))
best = 9
for k in range(3):
    c = rng.normal(size=7)+1j*rng.normal(size=7); c[0] += 3
    r = minimize(lambda v: R(v[:7]+1j*v[7:]) if 1-H(v[:7]+1j*v[7:]) > 3e-3 else 9, np.r_[c.real, c.imag], method='Powell', options=dict(maxfev=2500)); best = min(best, r.fun)
print("smallest ratio found by minimisation (1-H > 0.003): %.4f" % best)
E
(cd out && time python3 -I verify.py > check_output.txt; echo rc $?; cat check_output.txt) & (OMP_NUM_THREADS=1 timeout 100 python3 -I out/src/random_test.py 1 400 > out/runs/random_test1.txt; cat out/runs/random_test1.txt) & (timeout 100 python3 -I out/src/random_test.py 2 400 > out/runs/random_test2.txt; cat out/runs/random_test2.txt) & wait
````

### TOOL RESULT  2026-12-30T22:38:01

````
Wed Dec 30 22:36:21 UTC 2026

real	0m20.243s
user	0m20.105s
sys	0m0.124s
rc 1
CLAIM 1: PASS  W_coh has exactly four zeros, 0.003112842180446 < delta(|3>) < 0.003112842180447  [0 s]
CLAIM 2: PASS  local box: f_c(u) >= r^T E r with E positive definite, c = 3/20 (Lemma 5)  [0 s]
CLAIM 3: PASS  c = 0, all of the domain outside the local box: 3183 nodes, 1673 sign-region leaves (0 fail), 1 Husimi leaves (0 fail), smallest certified bound 3.1e-10  [7 s]
CLAIM 4: PASS  c = 3/20, same domain: 73373 nodes, 35888 sign-region leaves (0 fail), 881 Husimi leaves (0 fail), smallest certified bound 1.0e-10  [18 s]
CLAIM 5: FAIL  psi ~ |3> + |1>/100 has (delta-delta0)/(1-H) < 0.1596, so 3/20 cannot be replaced by 4/25  [18 s]
CLAIM 6: PASS  tests: kernel against the definition (largest difference below 1e-12), arithmetic, tables. Six wrong inputs rejected (c=0.17, delta0+1%, local c=4/25, false Husimi leaf, reversed region, truncated tree)  [20 s]
SOME CLAIM FAILS
[1]   Done                    ( cd out && time python3 -I verify.py > check_output.txt; echo rc $?; cat check_output.txt )
[2]-  Done                    ( OMP_NUM_THREADS=1 timeout 100 python3 -I out/src/random_test.py 1 400 > out/runs/random_test1.txt; cat out/runs/random_test1.txt )
[3]+  Done                    ( timeout 100 python3 -I out/src/random_test.py 2 400 > out/runs/random_test2.txt; cat out/runs/random_test2.txt )
````

## ASSISTANT  2026-12-30T22:38:04

Claims 1–4 and 6 pass. Claim 5, the near-sharpness remark, fails its threshold, and my random test timed out with no output. Checking both.

### TOOL CALL Bash  2026-12-30T22:38:08

````
command:
cd /WORK; cat > scripts/t6.py <<'E'
import sys; sys.path.insert(0,'out')
import verify as V
from mpmath import mp
for u,M in ((100,24),(100,96),(1000,48),(1000,96),(30,48)):
    q=V.ratio_upper(V.Fr(1,u),M); print(u,M,mp.nstr(V.lo(q),9),mp.nstr(V.hi(q),9))
E
python3 - <<'E'
s=open('out/src/random_test.py').read()
s=s.replace("NX, NP = 400, 96","NX, NP = 240, 60").replace("def W(c): a = np.einsum('pa,a,kab->pkb', e, c, d)","dd = d.transpose(1, 0, 2).reshape(7, -1)\ndef W(c): a = ((e*c) @ dd).reshape(NP, NX, 7)")
s=s.replace("for k in range(3)","for k in range(2)").replace("maxfev=2500","maxfev=1200")
open('out/src/random_test.py','w').write(s)
E
(time python3 -I -c "exec(open('scripts/t6.py').read())") 2>&1 | grep -v sys & for i in 1 2 3; do (timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1; echo "rc $?"; cat out/runs/random_test$i.txt) & done; wait
````

### TOOL RESULT  2026-12-30T22:38:30

````
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "<string>", line 5, in <module>
  File "/WORK/out/verify.py", line 415, in ratio_upper
    if [z[1] for z in Z] != [-1, 1, -1, 1]: raise ValueError("sign pattern")
                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: sign pattern
100 24 0.159639869 0.159639869
100 96 0.159582922 0.159582922
1000 48 0.159505629 0.159505629
1000 96 0.159494333 0.159494333

real	0m7.682s
user	0m7.646s
[1]   Done                    ( time python3 -I -c "exec(open('scripts/t6.py').read())" ) 2>&1 | grep -v sys
rc 0
delta0 (quadrature) 0.0031132  smallest ratio (delta-delta0)/(1-H): random 0.8237, near coherent 0.8166
smallest ratio found by minimisation (1-H > 0.003): 0.6502
[2]   Done                    ( timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1; echo "rc $?"; cat out/runs/random_test$i.txt )
rc 0
delta0 (quadrature) 0.0031132  smallest ratio (delta-delta0)/(1-H): random 0.8302, near coherent 0.4391
smallest ratio found by minimisation (1-H > 0.003): 0.6849
[3]-  Done                    ( timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1; echo "rc $?"; cat out/runs/random_test$i.txt )
rc 0
delta0 (quadrature) 0.0031132  smallest ratio (delta-delta0)/(1-H): random 0.7613, near coherent 0.7473
smallest ratio found by minimisation (1-H > 0.003): 0.8408
[4]+  Done                    ( timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1; echo "rc $?"; cat out/runs/random_test$i.txt )
````

### TOOL CALL Bash  2026-12-30T22:39:02

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("np.diag([1e-18]*10))","np.diag([1e-16]*10))")
s=s.replace('q = ratio_upper(Fr(1, 100), 24)\n    claim(5, hi(q) < mp.mpf("0.1596"), "psi ~ |3> + |1>/100 has (delta-delta0)/(1-H) < 0.1596, so 3/20 cannot be replaced by 4/25")',
 'q = ratio_upper(Fr(1, 1000), 96)\n    claim(5, hi(q) < mp.mpf("0.1595"), "psi ~ |3> + |1>/1000 has (delta-delta0)/(1-H) < 0.1595, so 3/20 cannot be replaced by 0.1595")')
s=s.replace('''def arith_test(rng):''','''def full(y): return np.array([y[0], 0, y[1], y[2]+1j*y[3], y[4]+1j*y[5], y[6]+1j*y[7], y[8]+1j*y[9]])
def W_def(c, x, ph):
    """W_c(x,phi) on a product grid, from |<m;n|c>|^2 with rotation matrices exp(-i theta J_y)"""
    Jy = spin_ops()[1]; w, V = np.linalg.eigh(Jy); D = np.array([float(lo(v)) for v in DM])
    d = np.einsum('ab,kb,cb->kac', V, np.exp(-1j*np.outer(np.arccos(x), w)), V.conj()).real
    a = np.einsum('pa,kab->pkb', np.exp(1j*np.outer(ph, MS))*c, d); return (np.abs(a)**2) @ D
def region_test(t, data, rng):
    """y^T A_S y against direct Gauss quadrature of -W over the region S, W from the definition"""
    C, H, act, tq, lb = data; gx, wx = np.polynomial.legendre.leggauss(16); gp, wp = np.polynomial.legendre.leggauss(6); worst = 0.0
    for i in rng.integers(0, len(C), 3):
        z = slice(i, i+1); I, k, e, sg = ed = sector_edges(t, y_moment(C[z], H[z], act[z], tq[z])); A = region_form(t, 1, ed, 0.0).m[0]
        y = np.r_[1.0, C[i]+H[i]*rng.uniform(-1, 1, 9)]; tot = 0.0
        for s in range(K):
            p = np.sort(e[k == s])/NG
            for a, b in zip(p[::2], p[1::2]):
                a1, b1 = np.arccos(b), np.arccos(a); th = (a1+b1)/2+(b1-a1)/2*gx; ph = (2*s+1+gp)*np.pi/K
                tot -= wp @ W_def(full(y), np.cos(th), ph) @ (wx*np.sin(th))*(b1-a1)/2*np.pi/K
        worst = max(worst, abs(tot*7/(4*np.pi)-float(hi(DEL0))*(y @ y)-y @ A @ y))
    return worst
def leaf_test(data, rng):
    """smallest value of (excess at a random point of a leaf, by quadrature from the definition) - (certified bound), c = 3/20"""
    C, H, act, tq, lb = data; x, wx = np.polynomial.legendre.leggauss(300); ph = 2*np.pi*np.arange(64)/64; worst = 9.0
    for i in rng.integers(0, len(C), 60):
        u = C[i]+H[i]*rng.uniform(-1, 1, 9); W = W_def(full(np.r_[1.0, u]), x, ph)
        worst = min(worst, 3.5*(np.maximum(0, -W) @ wx).mean()-float(lo(DEL0))*(1+u @ u)-0.15*(u @ u)-lb[i])
    return worst
def arith_test(rng):''')
s=s.replace("w = def_test(t, rng)\n","w = def_test(t, rng); w2 = region_test(t, r0['data'], rng); w3 = leaf_test(r1['data'], rng)\n")
s=s.replace("claim(6, w < 1e-12 and","claim(6, w < 1e-12 and w2 < 1e-11 and w3 > -2e-6 and")
s=s.replace("tests: kernel against the definition (largest difference below 1e-12), arithmetic, tables. ","tests: kernel against the definition (difference below 1e-12), sign-region matrices against direct quadrature (below 1e-11), 60 leaf bounds against sampled values, arithmetic, tables. ")
open('out/verify.py','w').write(s)
r=open('out/src/random_test.py').read()
r+='''for u in (0.05, 0.1, 0.3, 1.0):
    c = np.eye(7)[0]+u*np.eye(7)[2]+0j; print("psi ~ |3>+%.2f|1>: ratio %.4f" % (u, R(c)))
'''
open('out/src/random_test.py','w').write(r)
E
cat > scripts/t7.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V
T=V.make_tables(); rng=np.random.default_rng(5)
for nm,c in (("cert_c0.txt",0.),("cert_c015.txt",.15)):
    B,nodes,C,H,act,tq,HC,HH,HI=V.read_certificate('out/'+nm); old=V.y_moment
    for eps in (1e-15,1e-13):
        V.y_moment=lambda *a:(lambda Y:Y*(1+eps*rng.normal(size=Y.shape)))(old(*a))
        lb=V.leaf_bounds(T,C,H,act,tq,c); print(nm,eps,(~(lb>0)).sum(),lb.min(),flush=True)
    V.y_moment=old
E
(cd out && time python3 -I verify.py > check_output.txt; echo rc $?; cat check_output.txt) & (python3 -I -c "exec(open('scripts/t7.py').read())") & for i in 1 2 3; do (timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1) & done; wait; cat out/runs/random_test*.txt
````

### TOOL RESULT  2026-12-30T22:39:31

````
cert_c0.txt 1e-15 0 3.1031171160895915e-10
cert_c0.txt 1e-13 0 3.1031171160895915e-10
cert_c015.txt 1e-15 0 1.0200005297075479e-10

real	0m22.544s
user	0m22.386s
sys	0m0.136s
rc 0
CLAIM 1: PASS  W_coh has exactly four zeros, 0.003112842180446 < delta(|3>) < 0.003112842180447  [0 s]
CLAIM 2: PASS  local box: f_c(u) >= r^T E r with E positive definite, c = 3/20 (Lemma 5)  [0 s]
CLAIM 3: PASS  c = 0, all of the domain outside the local box: 3183 nodes, 1673 sign-region leaves (0 fail), 1 Husimi leaves (0 fail), smallest certified bound 3.1e-10  [7 s]
CLAIM 4: PASS  c = 3/20, same domain: 73373 nodes, 35888 sign-region leaves (0 fail), 881 Husimi leaves (0 fail), smallest certified bound 1.0e-10  [18 s]
CLAIM 5: PASS  psi ~ |3> + |1>/1000 has (delta-delta0)/(1-H) < 0.1595, so 3/20 cannot be replaced by 0.1595  [20 s]
CLAIM 6: PASS  tests: kernel against the definition (difference below 1e-12), sign-region matrices against direct quadrature (below 1e-11), 60 leaf bounds against sampled values, arithmetic, tables. Six wrong inputs rejected (c=0.17, delta0+1%, local c=4/25, false Husimi leaf, reversed region, truncated tree)  [22 s]
ALL CLAIMS PASS
[1]   Done                    ( cd out && time python3 -I verify.py > check_output.txt; echo rc $?; cat check_output.txt )
[3]   Done                    ( timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1 )
[4]-  Done                    ( timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1 )
[5]+  Done                    ( timeout 110 python3 -I out/src/random_test.py $i 300 > out/runs/random_test$i.txt 2>&1 )
cert_c015.txt 1e-13 0 1.0200005297075479e-10
[2]+  Done                    ( python3 -I -c "exec(open('scripts/t7.py').read())" )
delta0 (quadrature) 0.0031132  smallest ratio (delta-delta0)/(1-H): random 0.8237, near coherent 0.8166
smallest ratio found by minimisation (1-H > 0.003): 0.6502
psi ~ |3>+0.05|1>: ratio 0.4924
psi ~ |3>+0.10|1>: ratio 0.7041
psi ~ |3>+0.30|1>: ratio 0.8159
psi ~ |3>+1.00|1>: ratio 0.7096
delta0 (quadrature) 0.0031132  smallest ratio (delta-delta0)/(1-H): random 0.8302, near coherent 0.4391
smallest ratio found by minimisation (1-H > 0.003): 0.6849
psi ~ |3>+0.05|1>: ratio 0.4924
psi ~ |3>+0.10|1>: ratio 0.7041
psi ~ |3>+0.30|1>: ratio 0.8159
psi ~ |3>+1.00|1>: ratio 0.7096
delta0 (quadrature) 0.0031132  smallest ratio (delta-delta0)/(1-H): random 0.7613, near coherent 0.7473
smallest ratio found by minimisation (1-H > 0.003): 0.8408
psi ~ |3>+0.05|1>: ratio 0.4924
psi ~ |3>+0.10|1>: ratio 0.7041
psi ~ |3>+0.30|1>: ratio 0.8159
psi ~ |3>+1.00|1>: ratio 0.7096
````

### TOOL CALL Bash  2026-12-30T22:39:42

````
command:
cd /WORK; date -u; T=/TOOLS; python3 -I $T/list_issues.py PC-91527 | head -5; python3 -I $T/list_issues.py PC-91527 --comments 15291 2>&1 | tail -n 5 | cut -c1-300; python3 -I $T/list_citing.py 2206.00195 --grep negativ,Wigner,coherent 2>&1 | head -25 | cut -c1-200
for u in "https://api.github.com/repos/jpbruneton/open_quantum_problems/issues?state=all&per_page=100&sort=created&direction=desc" "https://api.github.com/repos/zblore/spin-wigner-stability/commits?per_page=3" "https://api.github.com/search/repositories?q=spin+wigner+negativity&sort=updated&per_page=15" "https://zenodo.org/api/records?q=%22Wigner%20negativity%22%20spin&sort=mostrecent&size=8"; do curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "$u" > dl/_last.json; python3 -I - dl/_last.json <<'E'
import json,sys
try: d=json.load(open(sys.argv[1]))
except Exception as e: print("ERR",e); sys.exit()
if isinstance(d,list):
    for x in d:
        if 'title' in x:
            if 'F18' in x['title'] or 'igner' in x['title'] or 'coherent' in x['title'].lower(): print(x['number'],x['created_at'],x['title'][:110])
        elif 'commit' in x: print(x['commit']['author']['date'],x['commit']['message'][:90].replace("\n"," "))
elif 'items' in d:
    for x in d['items']: print(x['full_name'],x['updated_at'],(x['description'] or '')[:100])
elif 'hits' in d:
    for x in d['hits']['hits']: print(x['id'],x['metadata']['publication_date'],x['metadata']['title'][:110])
else: print(str(d)[:200])
E
echo --; done; grep -n "Theorem B" -A6 dl/a/PROOF.md | head -20; grep -n -i "scope\|global" dl/a/PROOF.md | head
````

### TOOL CALL WebSearch  2026-12-30T22:39:42

````
query:
spin coherent states globally minimize Wigner negativity pure states spin 3 proof computer-assisted 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-30T22:39:43

````
query:
doctoral thesis spherical Wigner function negativity spin coherent states minimal negativity conjecture pure states

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T22:39:44

````
query:
Wehrl-type inequality L1 norm SU(2) Stratonovich-Weyl Wigner symbol highest weight vector minimizer theorem github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-30T22:40:15

````
Wed Dec 30 22:39:42 UTC 2026
0 issue(s) name PC-91527
0 issue(s) name PC-91527
== public issues that name 2206.00195: 0
== papers that cite 2206.00195: 10, 3 with negativ/wigner/coherent
  2024-11-01  A frame approach to generalized Wigner quasi-probability functions for finite systems  10.1088/1742-6596/2883/1/012006
  2023-04-18  Polytopes of Absolutely Wigner Bounded Spin States  2304.09006
  2023  Polytopes of Absolutely Wigner Positive Spin States  
220 2026-12-25T17:41:12Z [F17]: Fock-bounded beam-splitter states need not be extreme Wigner-positive states: a Lean 4 proof of The Ome
209 2026-12-24T08:30:33Z F18: spin coherent states do not minimise Wigner negativity at 71 of the 100 spins up to 50
183 2026-12-22T12:53:38Z [F19]: Sharp uniform near-coherent Wigner–Husimi slope at fixed mode number (partial progress)
167 2026-12-19T22:39:45Z [F16] Refutation of Beam-Splitter Wigner–Rényi Conjecture for All 0 < α < 1/2 and Lieb's Radar-Ambiguity L^p E
--
2026-12-24T00:09:09Z Replace iv.atan2 by a series with a proved error bound, print outward-rounded intervals
2026-12-23T23:25:21Z Fix the j = 4 interval, widen iv.atan2, test the formula for lambda_m directly
2026-12-23T22:35:23Z Stability of spin coherent states for Wigner negativity, for every spin up to 50
--
zblore/spin-wigner-stability 2026-12-25T22:09:47Z For every spin from 1/2 to 50, decides whether spin coherent states are local minimisers of Wigner n
vexpaer/su2-wigner-negativity 2026-11-26T14:49:54Z Proof, Lean 4 formalization, and numerical verification of universal Wigner negativity for all spin-
HandsomeSteven666/spherical-wigner-negativity-for-all-pure-spin-states 2026-11-25T11:23:11Z 
--
25811843 2026-12-30 Continuous Phase Transition Proven for Classical XY and Heisenberg Magnets in 3D and Higher
25781977 2026-12-30 One light cone for light and charged matter from lattice quantum electrodynamics
25809857 2026-12-30 Opposite-Helicity Toponium-Immune Top Coherence, the Exact (3 - 2*sqrt(2)) Spin-1 Qutrit Corridor, and the Fin
25810639 2026-12-30 Plaquette terms alone: one thermal state for string nets of rank at most three
25808950 2026-12-30 Nonsplit idempotents in Fukaya categories of flat Calabi–Yau manifolds
25808083 2026-12-30 Thermal states of string-net models and the Ising model
25807525 2026-12-30 cepgen/cepgen: v1.4.0
25803474 2026-12-30 Ground states of the toric code in a magnetic field, and static charges
--
73:**Theorem B.** Assume (H) and λ_m > 0 for every m ≤ j − 2. Then O has a neighbourhood N in projective space such that δ(ψ) > δ(c) for every ψ in N that is not in O.
74-
75-*Proof.* For j = 1/2 every pure state is coherent, so there is nothing to prove. Let j ≥ 1.
76-
77-1. O is compact. Given ψ, choose a rotation U_g that maximises |⟨U_g c|ψ⟩|. Let ψ' = U_g† ψ, with its phase fixed so that ⟨c|ψ'⟩ > 0. (This is possible when ψ is close to O.) Then ψ' = ψ_a for some a orthogonal to c, and |a| → 0 as ψ approaches O.
78-2. The maximum gives stationarity of |⟨e^{−itX} c|ψ'⟩|² at t = 0 for X = J_x and X = J_y, which means Im⟨Xc|ψ'⟩ = 0. The components of J_x c and J_y c along |j,j−1⟩ are √(2j)/2 and i√(2j)/2, and they have no others. So Im a_{j−1} = 0 and Re a_{j−1} = 0, and a_{j−1} = 0.
79-3. By Lemma 2, δ(ψ) = δ(ψ') ≥ δ(c) + λ |a|² − C'|a|³, where λ > 0 is the smallest λ_m with m ≤ j − 2. This is larger than δ(c) when 0 < |a| < min(r, λ/C'), and a = 0 exactly when ψ is in O. ∎
--
84:- For j = 1/2 every pure state is coherent, O is the whole space, and Theorem B is empty.
85:- Theorem B is local. The size of N is not estimated, and nothing is said about global minimisers.
86-
87-## 4. What `lam_cert.py` certifies
88-
89-For each value of 2j on the command line, the program does the following in interval arithmetic with directed rounding (mpmath `iv`).
90-
91-**(H), the poles.** W_c(±1) are certified nonzero.
--
101:**Verdict.** FAIL means that some λ_m with m ≤ j − 2 is certified negative, so Theorem A applies. PASS means that they are all certi
[... 561 more characters cut ...]
````

### TOOL RESULT  2026-12-30T22:40:21

````
Web search results for query: "Wehrl-type inequality L1 norm SU(2) Stratonovich-Weyl Wigner symbol highest weight vector minimizer theorem github.io OR zenodo"

Links: [{"title":"An elementary approach to Wehrl-type entropy bounds in quantitative form","url":"https://arxiv.org/html/2512.04245v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2512.04245v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2412.10940v2"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math-ph/9902017"},{"title":"A conjecture on a tight norm inequality in the finite-dimensional l_p","url":"https://arxiv.org/pdf/2603.24017"},{"title":"Sharp inequalities for coherent states and their optimizers","url":"https://arxiv.org/pdf/2210.14798"},{"title":"An elementary approach to Wehrl-type entropy bounds in quantitative form","url":"https://arxiv.org/pdf/2512.04245"},{"title":"SU(2)-equivariant quantum channels: semiclassical analysis","url":"https://arxiv.org/pdf/2404.04133"},{"title":"Wehrl-type coherent state entropy inequalities for $SU(1,1)$ and its $AX+B$ subgroup","url":"https://arxiv.org/pdf/1906.00223"},{"title":"A lower bound for the Wehrl entropy of quantum spin with sharp high-spin asymptotics","url":"https://arxiv.org/pdf/math-ph/0307061"}]

The search didn't turn up any github.io or Zenodo pages, so the results are arXiv papers. They cover the SU(2) Wehrl-type inequality and its minimizers, but not a specific L1-norm Stratonovich-Weyl result.

- **Lieb–Solovej SU(2) result:** The inequality was settled for SU(2) coherent states by Lieb and Solovej, and the stability of that inequality was treated in later work. This conjecture was settled by Lieb in the case of the Heisenberg group and then by Lieb and Solovej for SU(2) and by Kulikov for SU(1,1) and the affine group.
- **Equality cases:** A key caveat is that the original proof does not characterize equality. Because of the limiting process, it does not provide a characterization of the cases of equality. The arXiv paper 2412.10940 addresses the symmetric SU(N) case, showing that symmetric coherent states are the only minimizers (its abstract is the main source for this point).
- **Stratonovich-Weyl setting:** arXiv 2404.04133 defines a Stratonovich-Weyl correspondence as an SU(2)-equivariant map to functions on the sphere, and notes that the distinguished choice comes from Várilly and Gracia-Bondía. For every J there exist 2^{2J} Stratonovich-Weyl correspondences σ_J.
- **Highest weight vector:** The older paper math-ph/9902017 treats spin states, where the extremal state for each spin is the highest weight vector |j, j⟩, and it gives explicit Wehrl entropy computations for spins 1, 3/2 and 2.
- **Most recent work:** arXiv 2512.04245 (Dec 2025, Nicola, Riccardi, Tilli) proves a quantitative stability version with an elementary method, but its abstract is about SU(N) coherent states.

I did not find a source that states an L1-norm version tied to the Stratonovich-Weyl symbol and highest weight minimizers together. A search restricted to arXiv or to specific terms such as "Lieb–Solovej SU(2) stability" may locate the exact statement.


````

### TOOL RESULT  2026-12-30T22:40:22

````
Web search results for query: "doctoral thesis spherical Wigner function negativity spin coherent states minimal negativity conjecture pure states"

Links: [{"title":"Wigner negativity in spin-j𝑗j systems","url":"https://ar5iv.labs.arxiv.org/html/2008.10167"},{"title":"Stellar representation of extremal Wigner-negative spin states","url":"https://arxiv.org/pdf/2206.00195"},{"title":"Davis Jack","url":"https://uwspace.uwaterloo.ca/bitstream/handle/10012/19688/Davis_Jack.pdf?sequence=3"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2206.00195v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2008.10167"},{"title":"Polytopes of Absolutely Wigner Bounded Spin States","url":"https://ar5iv.labs.arxiv.org/html/2304.09006"},{"title":"Spin coherence scale: operator-ordering sensitivity beyond the Heisenberg-Weyl group","url":"https://arxiv.org/pdf/2510.09747"},{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2024-12-04-1550/pdf/"},{"title":"Wigner negativity in spin-$j$ systems","url":"https://arxiv.org/pdf/2008.10167"},{"title":"Wigner negativity costs phase-space area: A conjectured refinement of the Lieb--Solovej inequality at R\\'enyi order one half","url":"https://arxiv.org/pdf/2611.30969"}]

The search turned up one thesis and several papers that bear on the spin-coherent-state negativity question.

- **The thesis:** A University of Waterloo thesis (the file is named "Davis_Jack") studies Wigner negativity in spin-j systems using the spherical Wigner function. Spin coherent states are shown to never have vanishing Wigner negativity. It also has a chapter on pure states that maximize negativity. I only saw the table of contents, not the full text, so I can't confirm its treatment of the minimal-negativity conjecture.

- **The conjecture:** A stellar-representation paper proves that all spin coherent states of arbitrary dimension have non-zero Wigner negativity. It treats the conjecture that coherent states minimize SU(2)-covariant negativity as open. If that holds, all pure spin states would be nonclassical in some sense (the conjecture that spin coherent states also minimize SU(2)-covariant Wigner negativity, would imply that all pure spin states are nonclassical in some sense).

- **Supporting evidence:** A separate paper reports that evidence suggests that no pure spin state is completely Wigner-positive. For the spin-1/2 coherent state, one paper gives a negativity of 1/2 - 1/√3 ≈ 0.077, and notes that its numerics show the negativity rapidly approaches zero, although it does not vanish for the finite j considered (j < 80).

- **Caveat:** The search results do not establish that coherent states are the minimizers. The conjecture remains open in these sources, and the spin-j paper also disproves a related conjecture about the roots of Dicke-state Wigner functions.


````

### TOOL RESULT  2026-12-30T22:40:23

````
Web search results for query: "spin coherent states globally minimize Wigner negativity pure states spin 3 proof computer-assisted 2026"

Links: [{"title":"Stellar representation of extremal Wigner-negative spin states - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1751-8121/acd918"},{"title":"PHYSICAL REVIEW RESEARCH 3, 033134 (2021) Wigner negativity in spin-j systems","url":"https://link.aps.org/pdf/10.1103/PhysRevResearch.3.033134"},{"title":"Wigner negativity in spin- systems","url":"https://doi.org/10.1103/PhysRevResearch.3.033134"},{"title":"[New problem] Do coherent states minimize the negative volume of the spherical Wigner function at spin 3? · Issue #15291 · OpenRSI-Foundation/physics-commons","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/15291"},{"title":"(PDF) Wigner negativity in spin-$j$ systems","url":"https://www.researchgate.net/publication/343849159_Wigner_negativity_in_spin-j_systems"},{"title":"Stellar representation of extremal Wigner-negative spin states","url":"https://arxiv.org/pdf/2206.00195"},{"title":"Wigner negativity in spin-j systems Jack Davis,1, 2 Meenu Kumari,3 Robert B.","url":"https://arxiv.org/pdf/2008.10167"},{"title":"Wigner negativity on the sphere","url":"https://uwspace.uwaterloo.ca/handle/10012/19688"},{"title":"Using an SU(3)/U(2) Wigner Function to Represent Noisy Spin Ensembles","url":"https://arxiv.org/pdf/2603.15387"}]

I found no verified computer-assisted proof that spin coherent states globally minimize Wigner negativity for pure spin-3 states. The evidence I found is a conjecture, partial results, and some unvetted 2026 preprints.

- **The conjecture:** A 2021 Physical Review Research paper conjectures that the spin coherent state minimizes Wigner negativity over pure states. The authors say it is not known if there exists a class of pure spin states with vanishing Wigner negativity.
- **What is proven:** Ghose et al. (J. Phys. A, 2023) prove that all spin coherent states of arbitrary dimension must take negative values in their Wigner function. That shows coherent states are never Wigner-positive, but it does not show they are the least negative.
- **Numerical evidence:** The same paper confirmed numerically that the spin coherent state is indeed the state of minimal Wigner negativity for spin 5/2. The 2021 paper reports that negativity of spin coherent states rapidly approaches zero as spin grows, though it does not vanish for the finite j considered (j < 80).
- **Local result:** A GitHub repository by Blore claims local minimality of spin coherent states for Wigner negativity. "Local" means it covers only nearby states, not all pure states.
- **Recent, unverified claims:** A GitHub issue (dated today) poses exactly your spin-3 question as an open problem and notes that the spin coherent states are the rotations of |3⟩ and have the same negative volume. The same issue cites a November 2026 preprint by Yang titled "Spherical Wigner Negativity of Pure Spin States," which I could not verify and which is hosted on a personal GitHub account. I could not confirm whether it is peer-reviewed or what its proof method is.

Bottom line: global minimality for spin 3 appears to remain open or at best has a recent unreviewed claim. If you need a reliable answer, check the arXiv listings directly for a peer-reviewed or computer-assisted proof posted in 2026.


````

## ASSISTANT  2026-12-30T22:40:25

Nobody has posted a global proof. One paper wasn't in the earlier search (arXiv 2611.30969), so I'll check it and pull the exact quotes I need for the citations.

### TOOL CALL Bash  2026-12-30T22:40:28

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2611.30969 | head -30 | cut -c1-900; $P 2611.30969 --grep "spin|SU(2)|sphere" 2>/dev/null | head -12 | cut -c1-300; echo ======; $P 2206.00195 --lines 215-219 | cut -c1-900; $P 2206.00195 --lines 335-337 | cut -c1-700; python3 -I - dl/a/oqp.html <<'E'
import re,sys
s=re.sub(r'<[^>]+>',' ',open(sys.argv[1]).read()); s=re.sub(r'\s+',' ',s)
for m in re.finditer(r'At the other 29 spins',s): print(s[max(0,m.start()-300):m.end()+300]); break
E
cat dl/prior/control_j3.txt | head -8
````

### TOOL RESULT  2026-12-30T22:40:28

````
cache file: /PAPERS/2611.30969.txt (767 lines)
# Wigner negativity costs phase-space area: A conjectured refinement of the Lieb--Solovej inequality at R\'enyi order one half

arXiv:2611.30969 (fetched 2026-12-30)

## Abstract

We conjecture that the Wigner logarithmic negativity of any single-mode state is bounded by the amount by which the Rényi-$1/2$ entropy of its Husimi function exceeds the coherent-state value, with equality only for coherent states. If true, this refines the Lieb--Solovej (generalized Wehrl) inequality with a remainder term that is a resource monotone, and it implies that heterodyne statistics alone certify an upper bound on the classical-simulation cost of a state. We show that it suffices to prove the conjecture for pure states, since the negativity is convex and the squared $L^{1/2}$ norm of the Husimi function is concave. We prove the conjecture up to an additive constant $\ln 2$ for all states, and identify where the factor of two is lost: For pure states the Wigner function is the wavefunction of a two-mode state obtained by passive operations, and over generic two-mode wavefuncti

Full text source: arxiv html

section headings:
   19: ###### Abstract
   23: ## I Introduction
   47: ## II Setting and the conjecture
   85: ###### Conjecture 1 .
   98: ###### Remark .
  102: ## III Pure states suffice
  104: ###### Proposition 1 .
  108: ###### Proof.
  142: ## IV Numerical Evaluations
  170: ## V A weaker version of the conjecture
  172: ###### Proposition 2 .
  181: ###### Proof.
  206: ### V.1 How the factor of two is lost
  244: ## VI The conjecture is not a majorization statement
  285: ## VII Conclusions
  293: ## Acknowledgments
  297: ## Appendix A The phase in the parity representation and the vacuum example
  313: ###### Lemma 1 (Explicit form of Eq. ( 13 )) .
======
  215: It was pointed out in Ref. [ 52 ] that there is no clear relationship between the spin $j$ and the number of distinct roots in the Dicke state Wigner functions . So any two such polynomials are supported on $[0,\pi]$ up to some finite set of points (i.e. measure zero), implying that they will always overlap for finite $j$. Traciality ( 17 ) then forces at least one of the two Wigner functions to take negative values somewhere. This implies that either the North pole or South pole spin coherent state is negative somewhere. But since any two spin coherent states are connected through a rigid rotation, which preserves negativity, all spin coherent states must then also take negative values.
  216: 
  217: The above result, together with the conjecture that spin coherent states also minimize SU(2)-covariant Wigner negativity, would imply that all pure spin states are nonclassical in some sense. This likely non-existence of Gaussian/stabilizer analogues may then reflect the nonclassicality of spin symmetry itself, and so offer some intuition for why quantum mechanical spin has no classical analogue.
  218: 
  219: ## IV Small spins
  335: 
  336: Spin systems with $j=3$ are characterized by six-star constellations. The minimal constellation is again found to be the spin coherent state, and the maximal constellation is shown in Fig. 6 . It is characterized by four co-planar points that together form a rectangle, along with the star at the North pole and another displaced along the arc $\varphi=0$. The case of spin 3 is notable because a different state, $\frac{1}{\sqrt{2}}({|{3,2}\rangle}+{|{3,-2}\rangle})$, simultaneously maximizes the alternative measures. This is the so-called octahedron state, and is characterized by a constellation with stars along the vertices of an embedded octahedron. With an a priori presumption that n
  337: 
47 j ). Davis et al. conjectured that spin coherent states are the minimizers. Blore&#x27;s computer-assisted result (issue #209) refutes this at 71 of the 100 spins j ≤ 50 j\le50 j ≤ 50 , from j = 7 2 j=\tfrac72 j = 2 7 ​ on, so the coherent-state value is there only an upper b
[... 871 more characters cut ...]
````

## ASSISTANT  2026-12-30T22:40:41

The new paper is about a single bosonic mode and doesn't bear on this question. The result is still new, so I'm collecting the remaining numbers and writing the deliverables.

### TOOL CALL Bash  2026-12-30T22:40:46

````
command:
cd /WORK; date -u; rm -f out/src/stat.cpp out/src/diag.cpp; ls out out/src out/runs; cat > scripts/t8.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V
from mpmath import mp
np.set_printoptions(linewidth=150,precision=6,suppress=True)
M,ok,d=V.local_matrix(V.Fr(3,20)); A=np.array(M,float); print(A, np.linalg.eigvalsh(A)[0])
print("lam",[(mp.nstr(V.lo(d[a]+V.ivf(V.Fr(3,20))),10),mp.nstr(V.hi(d[a]+V.ivf(V.Fr(3,20))),10)) for a in V.IDX])
B=[V.ivf(t) for t in V.B0]; rad={2:B[0],3:V.iv.sqrt(2)*B[1],4:V.iv.sqrt(2)*B[3],5:V.iv.sqrt(2)*B[5],6:V.iv.sqrt(2)*B[7]}
for z,s in V.ZS:
    w1=V.ab(V.polyval(V.dW0,z)); print(mp.nstr(V.lo(z),12),s,"W'",mp.nstr(V.hi(w1),6),"sbar",mp.nstr(V.hi(sum((2*rad[a]*V.ab(V.G_der(0,a,z)[0]) for a in V.IDX),V.iv.mpf(0))/w1),5))
q=V.ratio_upper(V.Fr(1,1000),96); print("q",V.lo(q),V.hi(q))
E
python3 -I -c "exec(open('scripts/t8.py').read())"; for c in 0 0.15; do timeout 60 ./runs/search runs/re_$c.txt $c 12 200000 > out/runs/search_c$c.log; tail -1 out/runs/search_c$c.log; done; cmp runs/re_0.txt out/cert_c0.txt && cmp runs/re_0.15.txt out/cert_c015.txt && echo "certificates reproduced"; wc -c out/cert*
````

### TOOL RESULT  2026-12-30T22:40:51

````
Wed Dec 30 22:40:46 UTC 2026
out:
__pycache__
cert_c0.txt
cert_c015.txt
check_output.txt
log.md
runs
sources.md
src
verify.py

out/runs:
random_test1.txt
random_test2.txt
random_test3.txt

out/src:
bb.h
gen_table.py
random_test.py
search.cpp
table.h
[[ 0.006072 -0.004498 -0.005306 -0.004797 -0.003606]
 [-0.004498  0.148726 -0.005863 -0.057036 -0.048068]
 [-0.005306 -0.005863  0.294019 -0.00464  -0.041215]
 [-0.004797 -0.057036 -0.00464  25.319556 -0.001955]
 [-0.003606 -0.048068 -0.041215 -0.001955 96.822662]] 0.005823653418091511
lam [('0.1594896715', '0.1594896715'), ('0.3156411147', '0.3156411147'), ('0.4569062801', '0.4569062801'), ('25.93864538', '25.93864538'), ('98.71428522', '98.71428522')]
-0.951098270264 -1 W' 0.0879231 sbar 0.0013563
-0.752902511784 1 W' 0.0295299 sbar 0.013695
-0.437244305098 -1 W' 0.0200627 sbar 0.018172
-0.0644660719192 1 W' 0.0182185 sbar 0.026335
q 0.15949433281698289540632268701983168646724503677022 0.15949433281698289540663132879295584857279225529519
C 0 total nodes 3183 COMPLETE
C 0.15 total nodes 73373 COMPLETE
certificates reproduced
  73283 out/cert_c0.txt
1674343 out/cert_c015.txt
1747626 total
````

### TOOL CALL Bash  2026-12-30T22:42:05

````
command:
cd /WORK; rm -rf out/__pycache__; cat > out/proof.md <<'E'
# Spin coherent states minimise the negative volume of the spherical Wigner function at spin 3

## 1. Statement

Notation is that of the problem. For a unit vector $\psi\in\mathbb C^7$ let
$H(\psi)=\max_{\mathbf n}|\langle 3;\mathbf n|\psi\rangle|^2$ be the maximum of its Husimi function. Thus $0<H\le 1$, and $H(\psi)=1$
exactly when $\psi$ is a spin coherent state. Write $\delta_0=\delta(|3\rangle)$.

**Theorem.** For every unit vector $\psi\in\mathbb C^7$

$$\delta(\psi)\ \ge\ \delta_0+\tfrac{3}{20}\,\bigl(1-H(\psi)\bigr),\qquad 0.003112842180446<\delta_0<0.003112842180447 .$$

In particular $\delta(\psi)\ge\delta(|3\rangle)$ for every pure state, with equality if and only if $\psi$ is a spin coherent state.
The constant $3/20$ cannot be replaced by $0.1595$.

The proof is computer-assisted. Sections 2 to 6 reduce the theorem to finitely many inequalities. The program `verify.py` proves these
with rigorous error bounds (Section 7). Its floating-point choices (which region, which point) never need to be trusted, only its final inequalities.

## 2. The kernel

Index the basis by $a=3-m\in\{0,\dots,6\}$ and write $\psi=\sum_a c_a|3-a\rangle$. Let $x=\cos\theta$, $C=\cos(\theta/2)$, $S=\sin(\theta/2)$. With
$|k;\mathbf n\rangle=e^{-i\varphi J_z}e^{-i\theta J_y}|k\rangle$ we have $\langle 3-a|k;\mathbf n\rangle=e^{-i(3-a)\varphi}d_{ak}(\theta)$ with real $d_{ak}$. Hence

$$W_\psi(x,\varphi)=\sum_{a,b}\overline{c_a}c_b\,e^{-i(b-a)\varphi}G_{ab}(x),\qquad G_{ab}=\sum_k D_k\,d_{ak}d_{bk}. \tag{1}$$

Each $d_{ak}$ is a sum of terms $C^eS^g$ with $e+g=6$ and $g\equiv a+3-k \pmod 2$. So for $b-a$ even, $G_{ab}$ is a polynomial in $x$ of degree at most 6.
For $b-a$ odd it is $\sqrt{1-x^2}$ times a polynomial of degree at most 5 (use $C^2=(1+x)/2$, $S^2=(1-x)/2$, $CS=\sqrt{1-x^2}/2$). The coefficients are
finite sums of products of rationals and square roots of rationals, by Racah's formula for the Clebsch-Gordan coefficients and Wigner's formula for $d$.
`verify.py` encloses them in intervals. The measure is $d\mu=\frac{7}{4\pi}\,dx\,d\varphi$.

For a vector $c$, not necessarily normalised, $W_c$ is defined by (1). It is homogeneous of degree 2, and so is $\int\max(0,-W_c)\,d\mu$.

**Lemma 1 (signed regions).** For every measurable $S\subset S^2$ and every $c$, $\int\max(0,-W_c)\,d\mu\ \ge\ -\int_S W_c\,d\mu$.

*Proof.* On $S$ we have $\max(0,-W_c)\ge -W_c$. Off $S$ we have $\max(0,-W_c)\ge0$. ∎

The region $S$ may depend on $c$ in any way. This is why regions chosen in floating point give valid bounds.

## 3. Normal form

**Lemma 2.** Let $\psi$ be a unit vector. After a rotation, a phase and possibly a complex conjugation of the coefficients, none of which changes $\delta$
or $H$, we have $\psi=c_0\,(1,0,v_2,v_3,v_4,v_5,v_6)$ with $c_0>0$ and

(i) $c_0^2=H(\psi)$, and $|\langle3;\mathbf n|(1,0,v)\rangle|^2\le1$ for every $\mathbf n$,
(ii) $v_2$ real and $v_2\ge0$, $\operatorname{Re}v_3\ge0$, $\operatorname{Im}v_3\ge0$,
(iii) $|v_a|^2\le\left[\binom6a(1-\tfrac a6)^{6-a}(\tfrac a6)^a\right]^{-1}$ for $a=2,\dots,6$ (with $0^0=1$).

*Proof.* Rotations act on $\mathbf n$ and preserve $d\mu$, so $\delta$ and $H$ are invariant. Rotate so that the maximum of the Husimi function is at the north pole.
Then $|c_0|^2=H(\psi)$. This is positive, because the coherent states span $\mathbb C^7$. Choose the phase with $c_0>0$. We have

$$\langle3;\mathbf n|\psi\rangle=\sum_a\tbinom6a^{1/2}C^{6-a}S^a e^{i(3-a)\varphi}c_a. \tag{2}$$

For small $\theta$ its squared modulus is $c_0^2+\sqrt6\,\theta\,c_0\operatorname{Re}(c_1e^{-i\varphi})+O(\theta^2)$. The value at $\theta=0$ is a maximum, so the linear
term vanishes for every $\varphi$, and $c_1=0$. Put $v_a=c_a/c_0$. Maximality is (i).

A rotation about the $z$ axis by $\alpha$ followed by a phase multiplies $v_a$ by $e^{ia\alpha}$. Choose $\alpha$ so that $v_2\ge0$. The rotation with $\alpha=\pi$ keeps $v_2$
and changes the sign of $v_3$. Complex conjugation of all $v_a$ replaces $W(x,\varphi)$ by $W(x,-\varphi)$ by (1), and the Husimi function likewise by (2). It
preserves $\delta$, $H$, the position of the maximum and $v_2$, and it conjugates $v_3$. With these two operations $v_3$ can be moved to the closed first quadrant. This is (ii).

For (iii) average (i) over $\varphi$. All cross terms vanish, and $\sum_a\binom6aC^{12-2a}S^{2a}|v_a|^2\le1$ with $v_0=1$, $v_1=0$. Keep one term and take $S^2=a/6$. ∎

We use nine real coordinates $u=(v_2,\operatorname{Re}v_3,\operatorname{Im}v_3,\dots,\operatorname{Re}v_6,\operatorname{Im}v_6)$, and $y=(1,u)\in\mathbb R^{10}$. Let $|u|^2=\sum_a|v_a|^2$ and

$$f_c(u)=\int\max(0,-W_{(1,0,v)})\,d\mu-\delta_0(1+|u|^2)-c|u|^2 . \tag{3}$$

**Lemma 3.** If $f_c(u)\ge0$ for every $u$ that satisfies (i) to (iii), then $\delta(\psi)\ge\delta_0+c(1-H(\psi))$ for every unit $\psi$. If moreover $c>0$, then $\delta(\psi)=\delta_0$ only for
coherent states.

*Proof.* Normalisation gives $c_0^2(1+|u|^2)=1$, so $H=1/(1+|u|^2)$ and $1-H=|u|^2/(1+|u|^2)$. Homogeneity gives $f_c(u)=(1+|u|^2)\,[\delta(\psi)-\delta_0-c(1-H)]$.
If $\delta(\psi)=\delta_0$ and $c>0$, then $H=1$. By the equality case of the Cauchy-Schwarz inequality $\psi$ is a coherent state up to a phase. ∎

By (iii), $|v_2|,|v_4|\le1.75$, $|v_3|\le 229/128$, $|v_5|\le 101/64$, $|v_6|\le1$ (exact rational comparison in `verify.py`). So $u$ lies in the box
$B_{out}$ with these half-widths, restricted by the signs in (ii). Let $b=2^{-10}$ and let $B_0$ be the box

$$|v_2|\le b,\quad |\operatorname{Re}v_a|,|\operatorname{Im}v_a|\le b\ (a=3,4),\quad \le\tfrac{3}{16}b\ (a=5),\quad\le\tfrac3{32}b\ (a=6).$$

Section 4 treats $B_0$ by calculus. Sections 5 and 6 treat the rest of $B_{out}$ by a finite cover.

## 4. The local box

$W_0:=G_{00}$ is the coherent Wigner function, a polynomial in $x$. Interval bisection proves that it has exactly four zeros in $[-1,1]$, all simple,

$$x_1\approx-0.951098,\quad x_2\approx-0.752903,\quad x_3\approx-0.437244,\quad x_4\approx-0.064466,$$

and that $W_0<0$ exactly on $S_0=(x_1,x_2)\cup(x_3,x_4)$. So $W_0'(x_i)$ has the signs $-,+,-,+$. The absolute values are about $0.0879,0.0295,0.0201,0.0182$. Put
$\alpha_a=-\frac72\int_{S_0}G_{aa}\,dx$. Then $\delta_0=\alpha_0$. This gives the enclosure of $\delta_0$ in the theorem (Claim 1).

For $c=(1,0,v)$ split $W_c=W_0+L+Q$ with

$$L=2\operatorname{Re}\sum_{a=2}^6v_ae^{-ia\varphi}G_{0a}(x),\qquad Q=\sum_{a,b\ge2}\overline{v_a}v_be^{-i(b-a)\varphi}G_{ab}(x).$$

Define $s_i(\varphi)=-L(x_i,\varphi)/W_0'(x_i)$. Let $S_u$ be the region whose section at azimuth $\varphi$ is $(x_1+s_1,x_2+s_2)\cup(x_3+s_3,x_4+s_4)$. Let $r_a=|v_a|$ and let $\bar r_a$ be the maximum
of $r_a$ on $B_0$. Then $|s_i|\le\bar s_i:=2\sum_a\bar r_a|G_{0a}(x_i)|/|W_0'(x_i)|$. The values are $\bar s\le(0.00136,0.0137,0.0182,0.0264)$. The intervals
$[x_i-\bar s_i,x_i+\bar s_i]$ are disjoint, ordered and contained in $(-1,1)$. So $S_u$ is a union of two intervals for each $\varphi$. Lemma 1 with $S=S_u$ gives

$$f_c(u)\ \ge\ -\int_{S_0}W_c\,d\mu-\delta_0(1+|u|^2)-c|u|^2\ -\ \sum_i\varepsilon_i\frac{7}{4\pi}\int_0^{2\pi}\!\!\int_0^{s_i}W_c(x_i+t,\varphi)\,dt\,d\varphi, \tag{4}$$

where $\varepsilon_i=\operatorname{sign}W_0'(x_i)$ ($+1$ for a right end, $-1$ for a left end). Let $\langle\cdot\rangle$ be the mean over $\varphi$. Then $\frac7{4\pi}\int d\varphi=\frac72\langle\cdot\rangle$.

**First part of (4).** Terms with a factor $e^{\pm iq\varphi}$, $q\ne0$, average to zero, since $S_0$ does not depend on $\varphi$. So the first three terms of (4) are $\sum_a(\alpha_a-\delta_0-c)r_a^2$.

**Edge terms.** Fix $i$, drop it from the notation, and write $z=x_i$, $w_1=W_0'(z)$. By Taylor's formula

- $W_0(z+t)=w_1t+\frac12W_0''(z)t^2+\rho_1$, $|\rho_1|\le\frac16A_3|t|^3$, $A_3=\sup|W_0'''|$,
- $L(z+t)=L(z)+L'(z)t+\rho_2$, $|\rho_2|\le\frac12A_2t^2$, $A_2=2\sum_a\bar r_a\sup|G_{0a}''|$,
- $Q(z+t)=Q(z)+\rho_3$, $|\rho_3|\le|t|\sum_{a,b}r_ar_b\sup|G_{ab}'|$,

with suprema over $|x-z|\le\bar s$. Integrate over $0<t<s$ and use $s=-L(z)/w_1$.

*Quadratic part.* $-\varepsilon(\frac12w_1s^2+L(z)s)=\frac{L(z)^2}{2|w_1|}$. Since $\langle L(z)^2\rangle=2\sum_ar_a^2G_{0a}(z)^2$, the contribution to (4) is $\frac72\sum_ar_a^2G_{0a}(z)^2/|w_1|$.

*Cubic part.* This is $-\varepsilon\frac72\langle\frac16W_0''(z)s^3+\frac12L'(z)s^2+Q(z)s\rangle$. Write $s=\zeta+\bar\zeta$, $L'(z)=\eta+\bar\eta$ with
$\zeta=\sum_a\zeta_ae^{-ia\varphi}$, $|\zeta_a|=\sigma_ar_a$, $\sigma_a=|G_{0a}(z)/w_1|$, and $\eta=\sum_a\eta_ae^{-ia\varphi}$, $|\eta_a|=r_a|G_{0a}'(z)|$. Only products with total frequency zero survive the mean:

- $\langle s^3\rangle=6\operatorname{Re}\langle\zeta^2\bar\zeta\rangle$, so $|\langle s^3\rangle|\le6\sum_{a+b=e}\sigma_a\sigma_b\sigma_e\,r_ar_br_e$,
- $\langle s^2L'\rangle=2\operatorname{Re}\langle\zeta^2\bar\eta\rangle+4\operatorname{Re}\langle\zeta\bar\zeta\eta\rangle$, so $|\langle s^2L'\rangle|\le\sum_{a+b=e}\bigl(2\sigma_a\sigma_b|G_{0e}'|+4\sigma_a\sigma_e|G_{0b}'|\bigr)r_ar_br_e$,
- the diagonal part of $Q(z)$ does not depend on $\varphi$ and $\langle s\rangle=0$, so $|\langle sQ\rangle|\le2\sum_{a<b,\ b-a\ge2}\sigma_{b-a}|G_{ab}(z)|\,r_{b-a}r_ar_b$.

The sums run over ordered pairs $(a,b)$ with $a,b\ge2$ and $e=a+b\le6$. In each product $r_ar_br_e$ sort the indices and replace the factor of smallest index by its maximum $\bar r$.
This gives an off-diagonal or diagonal quadratic term in the other two.

*Quartic part.* Since $\langle s^2\rangle=2\sum_a\sigma_a^2r_a^2$ and $|s|\le\bar s$, the three remainders contribute at most

$$\tfrac72\left[\left(\tfrac{A_3\bar s^2}{24}+\tfrac{A_2\bar s}{6}\right)2\sum_a\sigma_a^2r_a^2+\tfrac{\bar s^2}{2}\sum_{a,b}r_ar_b\sup|G_{ab}'|\right].$$

**Lemma 4.** For $u\in B_0$, $f_c(u)\ge r^TE_cr$ with $r=(r_2,\dots,r_6)\ge0$ and the explicit symmetric matrix $E_c$ collected above. For $c=0$ and for $c=3/20$ it dominates entrywise a rational
matrix that is positive definite. Hence $f_c(u)>0$ on $B_0\setminus\{0\}$.

*Proof.* The bound is the sum of the parts above. `verify.py` evaluates all entries in interval arithmetic, takes lower ends and runs an exact rational $LDL^T$ elimination (Claim 2).
Since $r\ge0$, an entrywise lower bound of $E_c$ gives a lower bound of the form. ∎

The quadratic coefficients $\lambda_a=\alpha_a-\delta_0+\frac72\sum_iG_{0a}(x_i)^2/|W_0'(x_i)|$ are $\lambda_2\in(0.15948,0.15949)$, $\lambda_3\in(0.31564,0.31565)$, $\lambda_4\in(0.45690,0.45691)$,
$\lambda_5\in(25.938,25.939)$, $\lambda_6\in(98.714,98.715)$. Blore's Lemma 2 has the same second-order structure, without an explicit remainder.

## 5. Certified boxes

Divide the azimuth into 64 equal sectors with centres $\varphi_k=2\pi(k+\frac12)/64$. Let $S$ be a union of cells (sector $k$) $\times$ ($x\in[p,q]$) with
$p,q\in2^{-14}\mathbb Z\cap[-1,1]$. For such $S$

$$\int_{\text{sector }k}\cos q\varphi\,d\varphi=\omega_q\cos q\varphi_k,\quad\int_{\text{sector }k}\sin q\varphi\,d\varphi=\omega_q\sin q\varphi_k,\quad\omega_q=\tfrac2q\sin\tfrac{q\pi}{64},\ \omega_0=\tfrac{2\pi}{64}.$$

The $x$ integrals of $x^j$ and $x^j\sqrt{1-x^2}$ have the elementary antiderivatives

$$\tfrac{x^{j+1}}{j+1},\qquad I_0=\tfrac12\bigl(x\sqrt{1-x^2}+\arcsin x\bigr),\quad I_1=-\tfrac13(1-x^2)^{3/2},\quad I_j=\tfrac{-x^{j-1}(1-x^2)^{3/2}+(j-1)I_{j-2}}{j+2}.$$

So $-\int_SW_c\,d\mu-\delta_0(1+|u|^2)-c|u|^2=y^TA\,y$ with an explicit real symmetric $10\times10$ matrix $A=A(S,c)$. By Lemma 1, $f_c(u)\ge y^TAy$ for every $u$.

**Lemma 5 (quadratic form on a box).** Let $R=\{|u_i-\mathsf c_i|\le h_i\}$, $u=\mathsf c+ht$ with $|t_i|\le1$. Let $f_*=y_*^TAy_*$ with $y_*=(1,\mathsf c)$, $q_i=h_i(Ay_*)_i$ and $M_{ij}=h_ih_jA_{ij}$ ($i,j=1,\dots,9$).
Let $\Delta\ge0$ be diagonal with $P=M+\Delta$ positive definite. Then for every $\tau\in[-1,1]^9$, with $\beta=q+P\tau$,

$$\min_{R}y^TAy\ \ge\ f_*-\operatorname{tr}\Delta+(\beta+q)\cdot\tau-2\sum_i(|\beta_i|+\beta_i\tau_i).$$

*Proof.* $y^TAy=f_*+2q\cdot t+t^TMt\ge F(t):=f_*-\operatorname{tr}\Delta+2q\cdot t+t^TPt$, because $\sum\Delta_i(1-t_i^2)\ge0$. $F$ is convex, so $F(t)\ge F(\tau)+2\beta\cdot(t-\tau)$. Here
$F(\tau)=f_*-\operatorname{tr}\Delta+(\beta+q)\cdot\tau$, and $\min_t2\beta\cdot(t-\tau)=-2\sum(|\beta_i|+\beta_i\tau_i)$. ∎

Positive definiteness of $P$ is proved as follows. For any real matrix $V$, if the symmetric matrix $V^TPV$ is strictly diagonally dominant with positive diagonal, it is positive definite. Then $V$ is invertible and $P$ is
positive definite. The program takes for $V$ approximate eigenvectors and evaluates $V^TPV$ with error bounds.

A *sign-region leaf* of the certificate is a box $R$ and a short description of $S$, for which Lemma 5 gives a strictly positive lower bound. Then $f_c>0$ on $R$.
$S$ is recomputed from a stored matrix $Y$, as an approximation of $\{\sum_{ij}K_{ij}Y_{ij}<0\}$, where $W_c=\sum_{ij}K_{ij}y_iy_j$. The choice $Y=yy^T+\mathrm{diag}(0,h_i^2-(u_i-\mathsf c_i)^2)$ at the
approximate minimiser of the resulting convex function of $u$ is close to the best region for the whole box. This is the reason for the small number of boxes. The proof does not depend on it.

**Lemma 6 (Husimi leaves).** By (2), $\langle3;\mathbf n|(1,0,v)\rangle e^{-3i\varphi}$ is affine in $u$ with real part $\ell_1(u)$ and imaginary part $\ell_2(u)$. If for one direction $\mathbf n$
$\sum_{k=1,2}\max(0,|\ell_k(\mathsf c)|-\sum_ih_i|\partial_i\ell_k|)^2>1$, then no point of $R$ satisfies (i).

*Proof.* The left side is a lower bound of $|\langle3;\mathbf n|(1,0,v)\rangle|^2$ on $R$. ∎

## 6. The cover

A certificate file lists nested boxes $B_0\subset B_1\subset\dots\subset B_{11}=B_{out}$, all centred at 0 with dyadic half-widths $B_s[i]$. For $s=0,\dots,10$, $i=1,\dots,9$ and a sign, the *piece* $(s,i,\pm)$ is

$$\pm u_i\in[B_s[i],B_{s+1}[i]],\qquad |u_j|\le B_s[j]\ (j<i),\qquad|u_j|\le B_{s+1}[j]\ (j>i),$$

with $u_1,u_2,u_3\ge0$ and only the sign $+$ for $i\le3$.

**Lemma 7.** The pieces cover $\{u\in B_{out}:u_1,u_2,u_3\ge0\}\setminus B_0$.

*Proof.* Let $s$ be the largest index with $u\notin B_s$. Then $u\in B_{s+1}$. Let $i$ be the first index with $|u_i|>B_s[i]$. Then $u$ lies in the piece $(s,i,\operatorname{sign}u_i)$. ∎

For each piece the file gives a binary tree in preorder. An inner node names a coordinate and halves the box in it. Each child is closed, so the leaves cover the piece. `verify.py` rebuilds all boxes from the tree. All centres and
half-widths are integer multiples of $2^{-50}$ of size at most 2. This is checked, and it makes the box arithmetic exact. Every leaf is a sign-region leaf or a Husimi leaf.

| file | $c$ | nodes | sign-region leaves | Husimi leaves | smallest certified bound |
|---|---|---|---|---|---|
| `cert_c0.txt` | 0 | 3183 | 1673 | 1 | above $3.1\cdot10^{-10}$ |
| `cert_c015.txt` | 3/20 | 73373 | 35888 | 881 | above $1.0\cdot10^{-10}$ |

The bounds are absolute values of $f_c$. They are small where $u$ is small, since $f_c$ is of order $|u|^2$.

**Proof of the theorem.** Let $u$ satisfy (i) to (iii). If $u\in B_0$, Lemma 4 gives $f_c(u)\ge0$. Otherwise $u$ lies in a leaf by Lemma 7. A Husimi leaf is impossible by (i). On a sign-region leaf $f_c(u)>0$.
So $f_c\ge0$ on the whole domain for $c=3/20$, and Lemma 3 gives the inequality and the equality case. ∎

The certificate with $c=0$ alone, with Lemma 4 for $c=0$, proves $\delta(\psi)\ge\delta_0$ with equality only for coherent states. In that case $f_0(u)>0$ unless $u=0$. It is a second, shorter proof of the answer to the question.

**The constant.** Let $\psi$ be proportional to $|3\rangle+u|1\rangle$ with $u=1/1000$. By (2), $|\langle3;\mathbf n|(1,0,u,0,\dots)\rangle|\le C^6+\sqrt{15}\,uC^4S^2=(1-S^2)^2(1-S^2+\sqrt{15}\,uS^2)\le1$, so $H(\psi)=1/(1+u^2)$. Here
$W=G_{00}+2u\tau G_{02}+u^2G_{22}$ with $\tau=\cos2\varphi$. The function $j(\tau)=\int_{-1}^1\max(0,-W)\,dx$ is convex in $\tau$, since $W$ is affine in $\tau$. So $j$ lies below its chords between the nodes
$\tau_i=\cos(\pi i/96)$. The mean of the chord function over $\varphi$ is elementary (put $\tau=\cos\vartheta$, which is uniformly distributed in $\vartheta\in[0,\pi]$). The values $j(\tau_i)$ are enclosed with isolated zeros as for $\delta_0$. The result is
$(\delta(\psi)-\delta_0)/(1-H(\psi))<0.1595$ (Claim 5).

## 7. Error control in `verify.py`

1. Constants ($D_k$, coefficients of $G_{ab}$, zeros, $\delta_0$, Lemma 4, Claim 5, sines and cosines, Husimi coefficients) are intervals of `mpmath.iv` with 40 digits. Each arcsine value is confirmed by enclosing the sine on both sides. The matrix of Lemma 4 is tested in rational arithmetic.
2. The antiderivatives at the $2^{15}+1$ grid points are stored as integers $N$ with $|2^{50}F-N|\le1$, which is checked. Sums over edges are exact in 64-bit integers, and a sum with $n$ edges has error at most $n2^{-50}$. The program checks that the edges
   in each sector alternate, so that $S$ really is a union of cells.
3. All later array operations use pairs (midpoint, radius) in double precision. Let $\mathsf u=2^{-53}$. One operation has relative error at most $\mathsf u$. A dot product of length $n$ has error at most
   $\frac{n\mathsf u}{1-n\mathsf u}\sum|x_i||y_i|$ in any order of summation, with or without fused operations. The program uses $2(n+4)\mathsf u$, adds the propagated radii, multiplies the computed radius by $1+10^{-12}$ to cover its own rounding, and adds
   $10^{-290}$ for underflow. Lower and upper ends are moved outward by $4\mathsf u$ times the size.
4. $\delta_0$ enters $A$ with a minus sign, so an upper bound of it is used, namely the upper end of its enclosure plus $10^{-16}$. The diagonal of $A$ gets an extra radius $10^{-16}$ for the rounding of $\delta_0+c$. For $c=3/20$ the program uses the next double above $3/20$. In Lemma 4 the
   enclosures of $\alpha_a-\delta_0$ are two-sided.
5. The eigenvectors, the vector $\tau$, the diagonal $\Delta$ and the region $S$ are floating-point choices. Lemmas 1 and 5 hold for every choice.

## 8. Scope

The theorem is for pure states at spin 3, with the kernel fixed in the problem. It is not claimed for mixed states, for other kernels or for other spins. For spin $7/2$ the corresponding statement is false by Blore's result.
E
python3 - <<'E'
import re
s=open('/WORK/out/proof.md').read(); print(s.count(';'), [s[m.start()-15:m.start()+8] for m in re.finditer(';',s) if s[m.start()-1] not in '3k'][:10])
E
````

### TOOL RESULT  2026-12-30T22:42:05

````
8 []
````

## ASSISTANT  2026-12-30T22:42:14

Proof drafted. I'm now making the PASS conditions test exactly the digits quoted in the proof, then writing the remaining files.

### TOOL CALL Bash  2026-12-30T22:42:40

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("    ends = []; lam_gain = []\n","    ends = []; sbar = []\n").replace("ends.append((lo(X), hi(X)))","ends.append((lo(X), hi(X))); sbar.append(hi(sb))")
s=s.replace("    return M, ok, diag\n","    ok = ok and all(v <= mp.mpf(w) for v, w in zip(sbar, SBAR)) if B is not None else ok\n    return M, ok, diag\n")
s=s.replace(" if B is not None else ok\n","\n")
s=s.replace("IDX = [2, 3, 4, 5, 6] ","SBAR = (\"0.00136\", \"0.0137\", \"0.0182\", \"0.0264\")                 # printed upper bounds of the edge shifts\nLAM = ((\"0.15948\", \"0.15949\"), (\"0.31564\", \"0.31565\"), (\"0.45690\", \"0.45691\"), (\"25.938\", \"25.939\"), (\"98.714\", \"98.715\"))\nIDX = [2, 3, 4, 5, 6] ")
s=s.replace("claim(2, pat and ends and psd_rational(M), \"local box: f_c(u) >= r^T E r with E positive definite, c = 3/20 (Lemma 5)\")",
"lam = [local_matrix(Fr(0))[2][a] for a in IDX]; lamok = all(mp.mpf(p) < lo(v) and hi(v) < mp.mpf(q) for v, (p, q) in zip(lam, LAM))\n    claim(2, pat and ends and lamok and psd_rational(M), \"local box: the matrix of Lemma 4 is positive definite for c = 3/20, printed coefficients lambda_a and shifts confirmed\")")
s=s.replace('claim(3, r0["ok"] and','claim(3, r0["ok"] and r0["minlb"] > 3.1e-10 and').replace('claim(4, r1["ok"] and','claim(4, r1["ok"] and r1["minlb"] > 1.0e-10 and')
s=s.replace("smallest certified bound %.1e\"\n          % (r0","certified bounds above 3.1e-10\"\n          % (r0").replace("smallest certified bound %.1e\"\n          % (r1","certified bounds above 1.0e-10\"\n          % (r1")
s=s.replace('r0["husbad"], r0["minlb"]))','r0["husbad"]))').replace('r1["husbad"], r1["minlb"]))','r1["husbad"]))')
s=s.replace("cf = 0.15                                                  # double nearest to 3/20, checked to be >= 3/20 or corrected upward","cf = 0.15                                                  # must be an upper bound of 3/20: next double if needed")
open('out/verify.py','w').write(s)
E
cat > out/README.md <<'E'
# Spin coherent states minimise the spherical Wigner negativity at spin 3

**Answer to the question: yes.** For every unit vector $\psi\in\mathbb C^7$

$$\delta(\psi)\ \ge\ \delta(|3\rangle)+\tfrac{3}{20}\,(1-H(\psi)),\qquad H(\psi)=\max_{\mathbf n}|\langle3;\mathbf n|\psi\rangle|^2,$$

so $\delta(\psi)\ge\delta(|3\rangle)$, with equality only for spin coherent states. Here $0.003112842180446<\delta(|3\rangle)<0.003112842180447$.
The constant $3/20$ cannot be replaced by $0.1595$.

The proof is computer-assisted. The written part is `proof.md`. The finite part is a certificate that `verify.py` checks with rigorous error bounds.

## Idea

1. For any region $S$ of directions, $\delta(\psi)\ge-\int_SW_\psi\,d\mu$, and the right side is a quadratic form in $\psi$.
2. Put the maximum of the Husimi function at the north pole. Then the coefficient of $|2\rangle$ vanishes, and the states form a bounded domain with nine real parameters.
3. Near the coherent state, shift the zeros of the Wigner function to first order and bound the remainder explicitly. This covers a small box.
4. Cover the rest by boxes. For each box one region $S$, adapted to the worst mixture of states in the box, gives a positive quadratic form. A few boxes are excluded because
   their Husimi maximum is not at the pole.

## Claims

1. $W_{|3\rangle}$ has exactly four zeros in $x=\cos\theta$, and $\delta(|3\rangle)$ lies in the interval above. Checked by interval arithmetic.
2. The inequality with constant $3/20$ holds in an explicit box around the coherent state (Lemma 4). The analysis is in `proof.md`, the final matrix inequality is checked by the program.
3. $\delta(\psi)\ge\delta(|3\rangle)$ for all states outside this box, by a certificate with 3183 nodes (`cert_c0.txt`). With claim 2 this answers the question.
4. The inequality with constant $3/20$ holds outside the box, by a certificate with 73373 nodes (`cert_c015.txt`). With claim 2 this gives the theorem.
5. For $\psi\propto|3\rangle+|1\rangle/1000$ the ratio $(\delta(\psi)-\delta(|3\rangle))/(1-H(\psi))$ is below $0.1595$.
6. Tests that are not part of the proof: the kernel against its definition, the region matrices against direct quadrature, leaf bounds against sampled values, the arithmetic against rational
   numbers, and six wrong inputs that must be rejected.

The passage from these checks to the statement for all states (normal form, Lemmas 1 to 7) is proved in `proof.md`.

## Reproduce

`python3 -I verify.py` runs in about 25 seconds on one core and needs numpy and mpmath. It does not use the search program. Its output is in `check_output.txt`.

The certificates come from `src/search.cpp`. To rebuild them, run
`g++ -O3 -march=native -ffast-math -pthread -o search src/search.cpp` and then `./search cert_c0.txt 0 12 200000` and `./search cert_c015.txt 0.15 12 200000` (under a minute each on 12 threads).
Rebuilding is not needed for the check. `src/random_test.py SEED COUNT` is an independent floating-point test of the inequality on random states. Its output is in `runs/`.

## Relation to earlier work

- Davis, Hennigar, Mann and Ghose (arXiv 2206.00195) state the conjecture and find the coherent state as the minimum numerically for spins up to 3 (Sec. V.3 for spin 3). They prove no lower bound.
- Closest earlier result: Blore (spin-wigner-stability, December 2026, unrefereed), Theorem B. It says that coherent states are strict local minimisers at spin 3 and gives no size of the neighbourhood.
  It says that "nothing is said about global minimisers". The normal form with vanishing $|2\rangle$ coefficient and the second-order coefficients also appear there.
- Yang (November 2026, unrefereed) gives a positive lower bound for all pure states that is far below the coherent value.
- The problem proposal excludes states with small weight on $|\pm3\rangle$ along some axis, by a fixed band region.

New here: the global inequality for every pure state, the equality case, and the quantitative version with a constant that is optimal up to 6 percent.

## Open

Other spins are not treated. According to the Open Quantum Problems page F18, the global question is open at the other spins where the coherent states are local minimisers, except spin 1/2. The exact best constant, between $0.15$ and $0.1595$, is not determined.
E
cat >> out/sources.md <<'E'
- Open Quantum Problems F18 (text read again): "At the other 29 spins coherent states are strict local minimizers, and whether they are global ones is open except at j = 1/2".
- https://arxiv.org/abs/2611.30969 (abstract and headings). Conjecture for one bosonic mode, no statement on spin. Not used.
- Physics Commons issue 15291, https://github.com/OpenRSI-Foundation/physics-commons/issues/15291. The problem proposal and its band certificate.
E
cat >> out/log.md <<'E'
- 2026-12-30 22:22 UTC. Dead end: a Frank-Wolfe solver for the best region of a box zigzags and gives poor bounds.
- 2026-12-30 22:26 UTC. A projected Newton solver with the exact band-shift Hessian works. Regions adapted to the worst mixture in a box cut the number of nodes from millions to hundreds per shell.
- 2026-12-30 22:29 UTC. After a fix of the splitting rule the search closes for constant 0 (3183 nodes) and constant 3/20 (73373 nodes).
- 2026-12-30 22:32 UTC. Wrote the checker. First runs failed: wrong table offset, wrong congruence matrix, and a root grid different from the search. All three were fixed in the checker.
- 2026-12-30 22:36 UTC. Both certificates and the local lemma pass with rigorous error bounds.
- 2026-12-30 22:39 UTC. Added an upper bound for the constant, direct quadrature tests, sampled leaves and six negative controls. Independent random-state tests agree with the theorem.
- 2026-12-30 22:40 UTC. Repeated the prior-work search (public issues, citing papers, F18 issues, GitHub, Zenodo, web, theses). No global result at spin 3 found. Certificates rebuilt from the source are identical.
E
(cd out && time python3 -I verify.py > check_output.txt; echo rc $?; cat check_output.txt; rm -rf __pycache__)
````

### TOOL RESULT  2026-12-30T22:43:02

````
real	0m22.580s
user	0m22.431s
sys	0m0.136s
rc 0
CLAIM 1: PASS  W_coh has exactly four zeros, 0.003112842180446 < delta(|3>) < 0.003112842180447  [0 s]
CLAIM 2: PASS  local box: the matrix of Lemma 4 is positive definite for c = 3/20, printed coefficients lambda_a and shifts confirmed  [0 s]
CLAIM 3: PASS  c = 0, all of the domain outside the local box: 3183 nodes, 1673 sign-region leaves (0 fail), 1 Husimi leaves (0 fail), certified bounds above 3.1e-10  [7 s]
CLAIM 4: PASS  c = 3/20, same domain: 73373 nodes, 35888 sign-region leaves (0 fail), 881 Husimi leaves (0 fail), certified bounds above 1.0e-10  [18 s]
CLAIM 5: PASS  psi ~ |3> + |1>/1000 has (delta-delta0)/(1-H) < 0.1595, so 3/20 cannot be replaced by 0.1595  [20 s]
CLAIM 6: PASS  tests: kernel against the definition (difference below 1e-12), sign-region matrices against direct quadrature (below 1e-11), 60 leaf bounds against sampled values, arithmetic, tables. Six wrong inputs rejected (c=0.17, delta0+1%, local c=4/25, false Husimi leaf, reversed region, truncated tree)  [22 s]
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-30T22:43:09

All claims pass with the tightened conditions. Last pieces: `summary.json`, the self-review checklist, one extra random test of the box-bound lemma, and a final check for competing posts.

### TOOL CALL Bash  2026-12-30T22:43:29

````
command:
cd /WORK; sed -i 's/optimal up to 6 percent/optimal up to 7 percent/; s/They prove no lower bound\./They do not prove it./' out/README.md
cat > scripts/res.py <<'E'
import json
r=dict([setup field],claim="full solution",
title="Yes: at spin 3 coherent states are the only minimisers of negative volume, with a stability bound",
open_part="The whole question: whether every pure spin-3 state has at least the negative volume of the coherent state |3>. The answer is yes, with the equality case and a quantitative gap.",
builds_on="None",
result="Every unit vector $\\psi$ of spin 3 satisfies $\\delta(\\psi) \\ge \\delta(|3\\rangle) + (3/20)(1-H(\\psi))$, where $H(\\psi)$ is the maximum over $\\mathbf n$ of $|\\langle 3;\\mathbf n|\\psi\\rangle|^2$. So $\\delta(\\psi) \\ge \\delta(|3\\rangle)$ for all pure states, with equality only for spin coherent states. The coherent value satisfies $0.003112842180446 < \\delta(|3\\rangle) < 0.003112842180447$. The constant 3/20 cannot be replaced by 0.1595. The proof is computer-assisted. A normal form reduces the states to a bounded domain with nine real parameters. An explicit local estimate covers a small box around the coherent state, and a certificate of boxes covers the rest. For each box one fixed region of directions gives a positive quadratic lower bound. The plain inequality needs 3183 nodes and the version with 3/20 needs 73373 nodes.",
checker_note="verify.py rebuilds the cover from the certificate and proves every box inequality with interval tables and midpoint-radius arithmetic in about 25 seconds, without the search program. It also compares the kernel and the region matrices with direct quadrature from the definition and rejects six wrong inputs.",
sources=[
"Davis, Hennigar, Mann, Ghose, Stellar representation of extremal Wigner-negative spin states, arXiv 2206.00195, https://arxiv.org/abs/2206.00195, kernel (Eqs. 12, 13, 16), the conjecture (end of Sec. III), numerical minimum at spin 3 (Sec. V.3)",
"Blore, Local minimality of spin coherent states for Wigner negativity, https://raw.githubusercontent.com/zblore/spin-wigner-stability/a5dcdc2e81926a1ec39dd0a77e4d5e3518cfc5d5/PROOF.md, Lemma 2 and Theorem B (local minimum at spin 3), and results/control_j3.txt (interval for the coherent value)",
"Open Quantum Problems F18, https://openquantumproblems.com/p/F18, statement that the global question is open at the surviving spins",
"F18 issue 209 with maintainer reply, https://github.com/jpbruneton/open_quantum_problems/issues/209, same statement",
"Yang, Spherical Wigner Negativity of Pure Spin States, https://github.com/HandsomeSteven666/spherical-wigner-negativity-for-all-pure-spin-states, F18_en.tex, lower bound for all pure states",
"Physics Commons issue 15291, https://github.com/OpenRSI-Foundation/physics-commons/issues/15291, the problem proposal and its band certificate",
"Davis, doctoral thesis, https://uwspace.uwaterloo.ca/handle/10012/19688, conclusion (the minimality proof named as an open task), keyword search only",
"EDGE-Public, spin-wigner-uniform-negativity, https://github.com/LUOLINGc325/EDGE-Public, uniform lower bound and exact minimum for qubits with a product kernel, keyword search only"],
software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (checker). scipy 1.16.3, sympy 1.14.0, g++ 11.4.0 (search and tests)",
notes=["Method: signed-region lower bounds, normal form at the Husimi maximum, explicit local estimate, certified cover by boxes",
"Hypotheses: pure states, spin 3, the kernel fixed in the problem. Nothing is claimed for mixed states or other spins",
"Stays open: the best constant between 0.15 and 0.1595, and the global question at other spins",
"Closest earlier result: Blore, Theorem B (December 2026, unrefereed), a strict local minimum at spin 3 with no neighbourhood size. New here: all pure states, the equality case and a quantitative bound",
"Numerical evidence for the minimum at spin 3 was already in Davis et al., Sec. V.3",
"What rests on the written proof: Lemmas 1 to 7 of proof.md. What rests on the program: the enclosures, the matrix of Lemma 4 and all leaf inequalities"],
[setup field])
assert len(r["title"])<=110, len(r["title"])
json.dump(r,open("out/summary.json","w"),indent=1); print(len(r["title"]), sum(v.count(";") for v in [json.dumps(r)]))
E
python3 scripts/res.py
cat > scripts/t9.py <<'E'
import sys; sys.path.insert(0,'out')
import numpy as np, verify as V
rng=np.random.default_rng(3); n=3000; A=rng.normal(size=(n,10,10)); A=A+A.transpose(0,2,1); c=rng.normal(size=(n,9)); h=10.0**rng.uniform(-6,1,(n,9))
A[:n//3]=A[:n//3]@A[:n//3]; L=V.box_bound(V.MR(A),c,h); m=np.full(n,np.inf)
for k in range(400):
    t=rng.uniform(-1,1,(n,9)); t=np.sign(t) if k%2 else t; y=np.concatenate([np.ones((n,1)),c+h*t],1); m=np.minimum(m,np.einsum('ni,nij,nj->n',y,A,y))
print("violations",int((L>m+1e-9*np.abs(m)).sum()),"finite",int(np.isfinite(L).sum()),"of",n,"median rel gap",np.median((m-L)/np.abs(m)))
E
python3 -I -c "exec(open('scripts/t9.py').read())"; rm -rf out/__pycache__
cat >> notes.md <<'E'
## Self-review list (22:45 UTC)
- Direction: delta0 enters with minus, upper end used + 1e-16. c=3/20 next double up. SBAR upper, LAM two-sided, local E lower ends. Checked in code.
- Printed numbers: delta0, lambda_a, sbar, 3.1e-10, 1.0e-10, 0.1595 all tested by the PASS conditions.
- PASS meaning: README says written proof covers Lemmas 1-7, claim 6 are tests.
- Lemma ends: (iii) at a=6 uses 0^0=1 (S=1), v2=0 allowed, u=0 only zero of f_c, ties in edges allowed, theta=pi direction handled.
- Model: same kernel, measure, delta as problem, checked against eigenvectors of n.J. delta0 agrees with Blore's interval.
- Claim type: full solution (whole question). Closest: Blore Theorem B named.
- box_bound tested on 3000 random indefinite matrices.
E
grep -n -i "notes_plan\.md\|brief\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|notes\.md\|/lvm\|user" -r out --include=*.md --include=*.py --include=*.json --include=*.cpp --include=*.h --include=*.txt | cut -c1-160 | head; grep -c ";" out/README.md out/log.md out/sources.md
python3 -I /TOOLS/list_issues.py PC-91527 | tail -2; python3 -I /TOOLS/list_issues.py PC-91527 --comments 15291 | tail -2 | cut -c1-200; du -sh out; ls out out/runs out/src; date -u
````

### TOOL RESULT  2026-12-30T22:43:31

````
97 1
violations 0 finite 3000 of 3000 median rel gap 0.006870072959658417
out/README.md:1
out/log.md:0
out/sources.md:0
0 issue(s) name PC-91527
0 issue(s) name PC-91527
1.9M	out
out:
README.md
cert_c0.txt
cert_c015.txt
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
random_test1.txt
random_test2.txt
random_test3.txt
search_c0.15.log
search_c0.log

out/src:
bb.h
gen_table.py
random_test.py
search.cpp
table.h
Wed Dec 30 22:43:31 UTC 2026
````

### TOOL CALL Bash  2026-12-30T22:43:36

````
command:
cd /WORK; cat >> out/log.md <<'E'
- 2026-12-30 22:43 UTC. Self-review of bounds, printed digits and lemma ranges. The box bound was tested on 3000 random indefinite forms without a violation. Final public issue search: no other answer. Deliverables complete.
E
python3 -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'])"; tail -1 out/check_output.txt; ls job.* wait.json 2>/dev/null
````

### TOOL RESULT  2026-12-30T22:43:36

````
Exit code 2
[setup value] full solution
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-30T22:43:37

Done.

## USER  2026-12-30T23:02:00

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T23:02:05

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md | head -c 14000; python3 -I /TOOLS/list_issues.py PC-91527 | tail -3; ls -la out
````

### TOOL RESULT  2026-12-30T23:02:06

````
Wed Dec 30 23:02:05 UTC 2026
  83 1461 9250 notes_review.md
[setup line removed]
Closest earlier result: Blore, spin-wigner-stability PROOF.md (commit a5dcdc2, 24 Dec 2026, unrefereed), Theorem B with the README list of 29 spins: strict LOCAL minimum at spin 3, "The size of N is not estimated", "nothing is said about global minimisers". Numerical global evidence only: Davis et al., arXiv 2206.00195, Sec. V.3.
[setup line removed]

Review run 2026-12-30, 22:43 to 23:05 UTC. Six web searches used.

## Does it settle the whole question?

The question has one part: "Does every such psi satisfy delta(psi) >= delta(|3>)?" for every unit psi in C^7, kernel D_m as in the problem, d mu = 7 dOmega/(4 pi).

- Settled. Claim: Theorem of proof.md, delta(psi) >= delta0 + (3/20)(1 - H(psi)) for every unit psi, hence delta(psi) >= delta0, equality only for coherent states.
- No narrowing found. Same kernel (I rebuilt D_m from sympy Clebsch-Gordan coefficients: 1.83905098 -1.47364978 1.02941111 -0.57440502 0.23071885 -0.05782245 0.00669631, sum 1). Same measure. All pure states, no "for large", no added hypothesis. The normal form (Lemma 2) loses no state.
- The c = 0 certificate plus Lemma 4 at c = 0 is a second, shorter proof of the plain question (Claim 3). The 3/20 version is an extra.

## What I checked and how

1. Statement. Matches problem.json. "Full solution" is the right type.

2. Proof, read line by line, each formula redone by hand.
   - Lemma 1 (any region S gives a lower bound): correct.
   - Lemma 2 (normal form): linear term sqrt(6) theta c_0 Re(c_1 e^{-i phi}) checked, rotation by pi flips v_3 and keeps v_2, conjugation maps W(x,phi) to W(x,-phi). Bounds (iii): 1.7428, 1.78885, 1.7428, 1.5774, 1 against box 1.75, 229/128, 1.75, 101/64, 1. Correct.
   - Lemma 3 (homogeneity, H = 1/(1+|u|^2)): correct.
   - Lemma 4 (local box): edge sign convention, quadratic part L^2/(2|w_1|), the three cubic means (6 Re<zeta^2 zeta-bar>, 2 Re<zeta^2 eta-bar> + 4 Re<zeta zeta-bar eta>, the Q s term with b-a >= 2) and the quartic remainders all rederived. They match local_matrix() term by term. Numerical test with my own quadrature at 60 points of B_0 for each c: min (f_c - r^T E r)/|u|^2 = +4.1e-3 (c = 0) and +3.4e-3 (c = 3/20). Min f_c/|u|^2 = 0.00949 at c = 3/20, consistent with lambda_2 - 0.15.
   - Lemma 5 (convex bound on a box), the congruence test for positive definiteness, Lemma 6 (Husimi leaves), Lemma 7 (cover): correct.
   - Claim 5 argument (convexity in tau, chords): correct. The Husimi maximum is at the pole for u = 1/1000 (needs sqrt(15) u <= 3).

3. Checker. `python3 -I verify.py` in ref/run: ALL CLAIMS PASS in 23 s. Output identical to check_output.txt apart from timings.
   Independent numbers (ref/indep.py, ref/extra.py, ref/local.py, ref/encl.py, logs in runs/):
   - delta0 = 0.00311284218044605548 (mpmath, 50 digits). Inside the stated interval. Zeros -0.951098270264, -0.752902511784, -0.437244305098, -0.0644660719192. |W'| = 0.0879231, 0.0295299, 0.0200627, 0.0182185.
   - lambda_a = 0.15949, 0.31564, 0.45691, 25.93865, 98.71429. Agree with the stated intervals. They also agree with Blore's formula for lambda_m (his Lemma 2, read today).
   - Ratio at psi ~ |3> + |1>/1000: 0.159491 < 0.1595 (Claim 5).
   - Certificates, own parser: 3183 and 73373 nodes, leaves 1673+1 and 35888+881. My boxes equal the checker's boxes exactly. Sum of leaf volumes equals volume of the domain minus the inner box, exactly in rational arithmetic, for both files. 3878 + 3896 random points outside B_0: none outside a leaf. All B rows are multiples of 2^-50.
   - Region matrices: y^T A y against my own quadrature of -int_S W over the edge list, 15 leaves per file: max difference 1.6e-15.
   - Leaf bounds: my own minimisation of y^T A y over each box (coordinate descent from 300 corners) minus the certified bound, divided by |c|^2: between 5e-11 and 1.3e-3, never negative. So Lemma 5 as coded is a tru
[... 6075 more characters cut ...]
````

## ASSISTANT  2026-12-30T23:02:12

The review found nothing fatal, just six minor points. I'll fix each one. For point 1, I'm first checking Blore's own files for the exact spin-3 wording instead of relying on the review's paraphrase.

### TOOL CALL Bash  2026-12-30T23:02:14

````
command:
cd /WORK; grep -n "29\|global\|local minim" dl/prior/readme_spin-wigner-stability.md | cut -c1-420; mkdir -p dl/blore; for f in results/stability_map.txt README.md; do curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://raw.githubusercontent.com/zblore/spin-wigner-stability/a5dcdc2e81926a1ec39dd0a77e4d5e3518cfc5d5/$f" -o dl/blore/$(basename $f); done; head -9 dl/blore/stability_map.txt | cut -c1-300; cmp dl/blore/README.md dl/prior/readme_spin-wigner-stability.md && echo same
echo ---; grep -n "4/25\|minlb\|D0L\|D0U\|00311284\|not dyadic" out/verify.py | cut -c1-210; echo ---; grep -n "00311284\|Theorem B\|3\.1\|1\.0\\\\\|random_test\|Blore" out/README.md out/proof.md out/summary.json out/sources.md | cut -c1-260
````

### TOOL RESULT  2026-12-30T23:02:31

````
1:# Are spin coherent states local minimisers of Wigner negativity?
7:> **Result.** At 71 of these 100 spins, spin coherent states are not local minimisers of δ among pure states, so the conjecture is false there. The smallest is j = 7/2. At the other 29 they are strict local minimisers up to rotation. That does not settle the conjecture there, except at j = 1/2, where every pure state is coherent.
11:**The 29 spins where they are local minimisers:** 1/2, 1, 3/2, 2, 5/2, 3, 9/2, 5, 11/2, 6, 15/2, 8, 17/2, 21/2, 11, 27/2, 14, 33/2, 39/2, 45/2, 51/2, 57/2, 63/2, 69/2, 75/2, 81/2, 87/2, 93/2, 99/2. (At j = 1/2 this is empty, since every pure state is coherent.) They fail at every other spin up to 50, including every integer spin from 15 to 50.
21:- If some λ_m < 0, spin coherent states are not local minimisers.
22:- If λ_m > 0 for every m ≤ j − 2, they are strict local minimisers up to rotation.
31:| 4 | \|4, 4⟩ + (6/1000)\|4, 1⟩ | in [−8.6129e-6, −8.6043e-6] | about 0.0009266 |
37:- Whether spin coherent states are global minimisers at the 29 spins, other than j = 1/2.
68:The arguments of `lam_cert.py` and `independent_check.py` are values of 2j. `PASS` means local minimiser and `FAIL` means not.
j=1/2 PASS (no transverse directions): nodal circles=1 (simple, certified), root width<= 8.52E-109, delta_c in [0.0773502691, 0.077350270], min lambda in -, zero mode contains 0: True (width <= 2.13E-108), negative: none, undecided: none, sum D in [0.999999, 1.000001], sum D^2 in [1.99999, 2.000001]
j=2/2 PASS: nodal circles=2 (simple, certified), root width<= 2.13E-109, delta_c in [0.0590239479, 0.0590239480], min lambda in [1.36395, 1.36396], zero mode contains 0: True (width <= 2.91E-108), negative: none, undecided: none, sum D in [0.999999, 1.000001], sum D^2 in [2.999999, 3.000001], 0s
j=3/2 PASS: nodal circles=3 (simple, certified), root width<= 4.26E-109, delta_c in [0.031410732, 0.0314107321], min lambda in [1.72051, 1.72052], zero mode contains 0: True (width <= 9.0E-108), negative: none, undecided: none, sum D in [0.999999, 1.000001], sum D^2 in [3.99999, 4.00001], 0s
j=4/2 PASS: nodal circles=4 (simple, certified), root width<= 4.26E-109, delta_c in [0.0133680267, 0.0133680268], min lambda in [1.7627, 1.76271], zero mode contains 0: True (width <= 1.10E-107), negative: none, undecided: none, sum D in [0.999999, 1.000001], sum D^2 in [4.99999, 5.000001], 0s
j=5/2 PASS: nodal circles=5 (simple, certified), root width<= 2.13E-109, delta_c in [0.00535778113, 0.0053577812], min lambda in [2.27391, 2.2740], zero mode contains 0: True (width <= 2.5E-107), negative: none, undecided: none, sum D in [0.999999, 1.000001], sum D^2 in [5.99999, 6.00001], 0s
j=6/2 PASS: nodal circles=4 (simple, certified), root width<= 1.07E-109, delta_c in [0.00311284218, 0.00311284219], min lambda in [0.159489, 0.159490], zero mode contains 0: True (width <= 3.35E-107), negative: none, undecided: none, sum D in [0.999999, 1.000001], sum D^2 in [6.99999, 7.00001], 0s
j=7/2 FAIL: nodal circles=5 (simple, certified), root width<= 2.13E-109, delta_c in [0.00173541409, 0.00173541410], min lambda in [-0.141381, -0.141380], zero mode contains 0: True (width <= 9.7E-107), negative: {'1/2': '[-0.14139, -0.14138]'}, undecided: none, sum D in [0.999999, 1.000001], sum D^2
j=8/2 FAIL: nodal circles=6 (simple, certified), root width<= 2.13E-109, delta_c in [0.00092655098, 0.00092655099], min lambda in [-0.273938, -0.273937], zero mode contains 0: True (width <= 2.8E-106), negative: {'2/2': '[-0.27394, -0.27393]'}, undecided: none, sum D in [0.999999, 1.000001], sum D^2
j=9/2 PASS: nodal circles=7 (simple, certified), root width<= 1.07E-109, delta_c in [0.000459076808, 0.000459076809], min lambda in [0.0404070, 0.040408], zero mode contains 0: True (width <= 7.9E-106), negative: none, undecided: none, sum D in [0.999999, 1.000001], sum D^2 in [9.99999, 10.00001], 0
same
---
387:        if np.any(v*SC != np.floor(v*SC)) or np.any(np.abs(v) > 2): raise ValueError("not d
[... 3609 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:02:52

````
command:
cd /WORK; cat > scripts/fix.py <<'E'
import json
def sub(fn, prs):
    s=open(fn).read()
    for a,b in prs:
        assert a in s,(fn,a); s=s.replace(a,b)
    open(fn,'w').write(s)
O,N1,N2=("0.003112842180446","0.003112842180447"),"0.00311284218044","0.00311284218045"
sub('out/verify.py',[
 (O[0],N1),(O[1],N2),
 ("Claim 5: the constant cannot be 4/25","Claim 5: the constant cannot be 0.1595"),
 (' and r0["minlb"] > 3.1e-10',''),(' and r1["minlb"] > 1.0e-10',''),
 ('certified bounds above 3.1e-10"','smallest certified bound %s > 0"'),('certified bounds above 1.0e-10"','smallest certified bound %s > 0"'),
 ('r0["husbad"]))','r0["husbad"], down(r0["minlb"])))'),('r1["husbad"]))','r1["husbad"], down(r1["minlb"])))'),
 ('def main():\n','def down(x):\n    """three significant digits, rounded toward minus infinity (exact decimal value of the double)"""\n    return "%.2e" % Decimal(float(x)).normalize(Context(prec=3, rounding=ROUND_FLOOR)) if np.isfinite(x) else str(x)\ndef main():\n'),
 ("from fractions import Fraction as Fr\n","from fractions import Fraction as Fr\nfrom decimal import Decimal, Context, ROUND_FLOOR\n"),
 ('    pieces = []\n    for s in range(nb-1):','    if any((v*2**50).denominator != 1 or not 0 < v <= 2 for b in B for v in b): raise ValueError("box sides not dyadic")\n    pieces = []\n    for s in range(nb-1):'),
])
sub('out/README.md',[(O[0],N1),(O[1],N2),
 ("Theorem B. It says that coherent states are strict local minimisers at spin 3 and gives no size of the neighbourhood.\n  It says that \"nothing is said about global minimisers\".",
  "Theorem B together with the certified list of 29 spins in the README.\n  Theorem B is conditional: if all second-order coefficients are positive, coherent states are strict local minimisers up to rotation. The program output `results/stability_map.txt` certifies the condition at spin 3,\n  with smallest coefficient in $[0.159489,0.159490]$. No size of the neighbourhood is given. PROOF.md says that \"nothing is said about global minimisers\", and the README lists the global question at these spins as open."),
 ("`src/random_test.py SEED COUNT` is an independent floating-point test of the inequality on random states. Its output is in `runs/`.",
  "`src/random_test.py SEED COUNT` evaluates the inequality on random states in floating point, with separate code. Its output for three seeds is in `runs/`. These files are illustrations only and no part of the proof."),
 ("   numbers, and six wrong","   numbers, and six wrong")])
sub('out/proof.md',[(O[0],N1),(O[1],N2),
 ("| above $3.1\\cdot10^{-10}$ |","| $3.10\\cdot10^{-10}$ |"),("| above $1.0\\cdot10^{-10}$ |","| $1.02\\cdot10^{-10}$ |"),
 ("The bounds are absolute values of $f_c$. They are small where $u$ is small, since $f_c$ is of order $|u|^2$.",
  "The last column is the value measured in our run, rounded down. The proof needs only that every bound is positive, and this is what the program tests. The regions and eigenvectors are computed in floating point, so the last digits may differ on another machine.\nThe bounds are lower bounds of $f_c$ itself. They are small where $u$ is small, since $f_c$ is of order $|u|^2$."),
 ("Each child is closed, so the leaves cover the piece. `verify.py` rebuilds all boxes from the tree. All centres and\nhalf-widths are","Each child is closed, so the leaves cover the piece. `verify.py` rebuilds all boxes from the tree. The half-widths $B_s[i]$, all centres and all\nleaf half-widths are"),
 ("Blore's Lemma 2 has the same second-order structure, without an explicit remainder.","Blore's Lemma 2 has the same second-order structure, without an explicit remainder. Blore's certified interval $[0.159489,0.159490]$ for the smallest coefficient at spin 3 agrees with $\\lambda_2$.")])
sub('out/sources.md',[("(README and results/control_j3.txt). Open spins and an interval for the spin-3 coherent value.",
 "(README, results/control_j3.txt and results/stability_map.txt). The list of 29 spins with strict local minimality (spin 3 is on it), the global question listed as open, an interval for the spin-3 coherent value, and the smallest second-order coefficient at spin 3 in [0.159489, 0.159490]."),
 ("Second-order expansion and local minimality (Lemma 2, Theorem B).","Second-order expansion (Lemma 2) and local minimality under the condition that all second-order coefficients are positive (Theorem B). The file does not name spin 3.")])
r=json.load(open('out/summary.json'))
r["result"]=r["result"].replace(*[O[0],N1]).replace(O[1],N2)
i=next(i for i,v in enumerate(r["sources"]) if v.startswith("Blore"))
r["sources"][i]="Blore, Local minimality of spin coherent states for Wigner negativity, https://raw.githubusercontent.com/zblore/spin-wigner-stability/a5dcdc2e81926a1ec39dd0a77e4d5e3518cfc5d5/PROOF.md, Lemma 2 and Theorem B (conditional local minimality)"
r["sources"].insert(i+1,"Blore, spin-wigner-stability repository, https://github.com/zblore/spin-wigner-stability, README (list of 29 spins including spin 3, global question listed as open), results/stability_map.txt (spin 3 certified) and results/control_j3.txt (interval for the coherent value)")
j=next(i for i,v in enumerate(r["notes"]) if v.startswith("Closest"))
r["notes"][j]="Closest earlier result: Blore, Theorem B together with the certified list of 29 spins in the README (December 2026, unrefereed), a strict local minimum at spin 3 with no neighbourhood size. New here: all pure states, the equality case and a quantitative bound"
json.dump(r,open('out/summary.json','w'),indent=1)
E
python3 scripts/fix.py && (cd out && python3 -I verify.py > check_output.txt; echo rc $?; cut -c1-215 check_output.txt)
````

### TOOL RESULT  2026-12-30T23:03:15

````
rc 0
CLAIM 1: PASS  W_coh has exactly four zeros, 0.00311284218044 < delta(|3>) < 0.00311284218045  [0 s]
CLAIM 2: PASS  local box: the matrix of Lemma 4 is positive definite for c = 3/20, printed coefficients lambda_a and shifts confirmed  [0 s]
CLAIM 3: PASS  c = 0, all of the domain outside the local box: 3183 nodes, 1673 sign-region leaves (0 fail), 1 Husimi leaves (0 fail), smallest certified bound 3.10e-10 > 0  [7 s]
CLAIM 4: PASS  c = 3/20, same domain: 73373 nodes, 35888 sign-region leaves (0 fail), 881 Husimi leaves (0 fail), smallest certified bound 1.02e-10 > 0  [18 s]
CLAIM 5: PASS  psi ~ |3> + |1>/1000 has (delta-delta0)/(1-H) < 0.1595, so 3/20 cannot be replaced by 0.1595  [20 s]
CLAIM 6: PASS  tests: kernel against the definition (difference below 1e-12), sign-region matrices against direct quadrature (below 1e-11), 60 leaf bounds against sampled values, arithmetic, tables. Six wrong inputs
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-30T23:03:17

All six claims pass. Now I'll confirm the new box-side check really rejects bad input, scan for leftovers of the old wording, and close the log.

### TOOL CALL Bash  2026-12-30T23:03:24

````
command:
cd /WORK; cat > scripts/t10.py <<'E'
import sys; sys.path.insert(0,'out')
import verify as V
L=open('out/cert_c0.txt').read().split("\n"); v=L[5].split(); v[2]=repr(float(v[2])*(1+2**-50)); L[5]=" ".join(v); open('runs/bad.txt','w').write("\n".join(L))
try: V.read_certificate('runs/bad.txt'); print("ACCEPTED (bad)")
except ValueError as e: print("rejected:",e)
print(V.down(3.1031e-10),V.down(1.0299e-10),V.down(-1.0201e-10),V.down(float('-inf')))
E
python3 -I -c "exec(open('scripts/t10.py').read())"; rm -rf out/__pycache__
cat >> out/log.md <<'E'
- 2026-12-30 23:05 UTC. Revision after an independent report, which found no error in the proof or the program and listed six minor points. (1) The credit to Blore now separates the conditional Theorem B from the certified list of 29 spins, checked again in the source files. (2) A stale comment in the checker is corrected. (3) Claims 3 and 4 now test positivity of the certified bounds and print the measured minimum, rounded down. (4) The checker also tests that the sides of the nested boxes are dyadic, and a perturbed file is rejected. (5) The interval for the coherent value is printed with one digit fewer. (6) The random-state files are labelled as illustrations. All claims pass. No other answer in the public issue search.
E
cat >> notes.md <<'E'
- 23:05 UTC: notes_review.md points 1 to 6 fixed (scripts/fix.py), checker rerun, all PASS.
E
grep -rn "0000446\|042180446\|042180447\|above \$3\|notes_review\.md\|notes_plan\.md\|notes\.md\|4/25" out --include=*.md --include=*.py --include=*.json --include=*.txt | cut -c1-170; grep -n ";" out/log.md out/sources.md; python3 -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],'|',d['claim'],'|',len(d['title']));print(d['result'][330:520])"; sed -n 41,50p out/README.md; date -u
````

### TOOL RESULT  2026-12-30T23:03:24

````
rejected: box sides not dyadic
3.10e-10 1.02e-10 -1.03e-10 -inf
out/check_output.txt:6:CLAIM 6: PASS  tests: kernel against the definition (difference below 1e-12), sign-region matrices against direct quadrature (below 1e-11), 60 leaf
out/verify.py:533:          "Six wrong inputs rejected (c=0.17, delta0+1%, local c=4/25, false Husimi leaf, reversed region, truncated tree)")
out/proof.md:209:4. $\delta_0$ enters $A$ with a minus sign, so an upper bound of it is used, namely the upper end of its enclosure plus $10^{-16}$. The diagonal of $A$ g
[setup value] | full solution | 97
.00311284218044 < \delta(|3\rangle) < 0.00311284218045$. The constant 3/20 cannot be replaced by 0.1595. The proof is computer-assisted. A normal form reduces the states to a bounded domain 

- Davis, Hennigar, Mann and Ghose (arXiv 2206.00195) state the conjecture and find the coherent state as the minimum numerically for spins up to 3 (Sec. V.3 for spin 3). They do not prove it.
- Closest earlier result: Blore (spin-wigner-stability, December 2026, unrefereed), Theorem B together with the certified list of 29 spins in the README.
  Theorem B is conditional: if all second-order coefficients are positive, coherent states are strict local minimisers up to rotation. The program output `results/stability_map.txt` certifies the condition at spin 3,
  with smallest coefficient in $[0.159489,0.159490]$. No size of the neighbourhood is given. PROOF.md says that "nothing is said about global minimisers", and the README lists the global question at these spins as open. The normal form with vanishing $|2\rangle$ coefficient and the second-order coefficients also appear there.
- Yang (November 2026, unrefereed) gives a positive lower bound for all pure states that is far below the coherent value.
- The problem proposal excludes states with small weight on $|\pm3\rangle$ along some axis, by a fixed band region.

New here: the global inequality for every pure state, the equality case, and the quantitative version with a constant that is optimal up to 7 percent.

Wed Dec 30 23:03:24 UTC 2026
````

### TOOL CALL Bash  2026-12-30T23:03:28

````
command:
cd /WORK; sed -i 's/2026-12-30 23:05 UTC\. Revision/2026-12-30 23:03 UTC. Revision/' out/log.md; sed -i 's/^- 23:05 UTC: review/- 23:03 UTC: review/' notes.md; tail -1 out/log.md | cut -c1-90; tail -1 out/check_output.txt
````

### TOOL RESULT  2026-12-30T23:03:28

````
- 2026-12-30 23:03 UTC. Revision after an independent report, which found no error in the 
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-30T23:03:32

The reviewer found no errors in the proof or the checker, only six minor points. I made changes for all six and reran the checker: all six claims pass.

1. **Credit to Blore:** Theorem B is conditional and never names spin 3. The deliverables now cite it together with the certified list of 29 spins, which I confirmed in Blore's own files.
2. **Stale comment:** the comment in `verify.py` now gives the constant actually claimed, 0.1595.
3. **Tight pass conditions:** claims 3 and 4 now only require every certified bound to be positive. They print the measured minimum, rounded down (3.10e-10 and 1.02e-10), so a different maths library shouldn't cause a false FAIL.
4. **Box sides:** the checker now also tests that the sides of the nested boxes are dyadic. I confirmed that it rejects a slightly altered certificate.
5. **Coherent value:** the interval is printed with one digit fewer, 0.00311284218044 < δ(|3⟩) < 0.00311284218045.
6. **Random-state files:** the reviewer asked for no change here, but the README now says these files are illustrations, not part of the proof.

The theorem and both certificates are unchanged. I updated `README.md`, `proof.md`, `sources.md`, `summary.json`, `check_output.txt` and `log.md` to match. The public issue search still shows no other answer to this problem.

Done.
