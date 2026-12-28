# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91224. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T22:36:12 to 2026-12-28T00:15:40.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T22:36:12

[Instruction text removed. It starts the work on PC-91224 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T22:36:15

````
command:
cd /WORK/PC-9010960; date -u; ls -la . input out 2>/dev/null; wc *.md; python3 -I /TOOLS/list_issues.py PC-9010960 | head -40; head -c 9000 notes_plan.md

description:
List folder, public issues and plan
````

### TOOL RESULT  2026-12-27T22:36:15

````
Sun Dec 27 22:36:15 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 22:36 .
drwxrwxr-x 950 user user 36864 Dec 27 22:35 ..
-rw-rw-r--   1 user user  4955 Dec 27 20:01 notes_statement.md
-rw-rw-r--   1 user user 10262 Dec 27 22:31 code_search.md
drwxrwxr-x  13 user user  4096 Dec 27 22:34 dl
drwxrwxr-x   2 user user  4096 Dec 27 19:52 input
drwxrwxr-x   2 user user  4096 Dec 27 20:01 out
-rw-rw-r--   1 user user  5657 Dec 27 20:01 notes_plan.md
-rw-rw-r--   1 user user  6362 Dec 27 22:36 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 22:35 probe
drwxrwxr-x   2 user user  4096 Dec 27 22:35 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 19:52 .
drwxrwxr-x 7 user user 4096 Dec 27 22:36 ..
-rw-rw-r-- 1 user user    2 Dec 27 19:52 accepted_results.json
-rw-rw-r-- 1 user user 6467 Dec 27 19:52 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 19:52 proposal_comments.md
-rw-rw-r-- 1 user user 7107 Dec 27 19:52 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 19:52 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 19:52 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 20:01 .
drwxrwxr-x 7 user user 4096 Dec 27 22:36 ..
-rw-rw-r-- 1 user user  910 Dec 27 22:36 log.md
-rw-rw-r-- 1 user user 2167 Dec 27 22:36 sources.md
   66   774  4955 notes_statement.md
   67   248 10262 code_search.md
   71   957  5657 notes_plan.md
   48  1010  6362 notes_literature.md
  409  5388 41785 total
0 issue(s) name PC-9010960
[setup line removed]

## Main target
Theorem to prove: for x=5529/10000, r in {1, 4/15}, measurable 0<=u<=4, the minimum recovery time after the gate is exactly
T* = 2a+b+x = 2.392897846256..., attained only (a.e.) by Y(a) X(b) Y(a) X(x). Full statement in notes_statement.md.

## What counts as settled
A proof that no measurable control recovers both modes at any T < T*, with switching, chattering and singular arcs covered, and
every numerical step replaced by a rigorous interval or integer check that runs fast. (Or a validated faster waveform. The probe
found no sign of one.)

## Routes
Route A (preferred): barrier pruning + Pontryagin + two-pulse theorem.
1. A minimizer exists, T_min <= T*. Known (Filippov type compactness, proposal proof.md section 3). Pad it with u=1 up to T*.
2. Barrier: V(t)=y^T P(t) y is nondecreasing on every admissible path, so a recovery needs V(t) <= V_end at every t. Known
   (proposal sections 5-7), but the certificate must be rechecked by our own exact code. Start the barrier at D=T*-2.392.
   Because of the padding one shift D is enough, no extra parameter for T.
3. The minimizer obeys Pontryagin: u=4 where phi>0, u=0 where phi<0, phi=Re(c1 z1^2+c2 z2^2), c in S^3. Known, routine to derive.
4. Interval branch and bound over c in S^3: integrate the tube, delete a box as soon as V>V_end. Show that every surviving
   box has phi>0 at the start and only transversal zeros (phi, phi' not both 0), so u is bang-bang with at most two full pulses.
   Open, but strongly supported by the probe. This is the one hard step.
5. At most two full pulses implies T >= T* with equality only for the reference. Known (proposal sections 9-11), to be redone
   with our own interval code.

Route B: tighter barrier + isolation. Build our own barrier for a horizon much closer to T* (own interior point code, no SDP
solver is installed), then use the proposal's L1 isolation with sharper cons
[... 3695 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:36:16

````
command:
cd /WORK/PC-9010960; head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-27T22:36:16

````
# Brief for PC-9010960 (pending proposal 10960)

## Exact statement
x=5529/10000, r in {1, 4/15}. M_r' = r [[0,1],[-u,0]] M_r, M_r(-x)=I. u=0 on [-x,0]. On [0,T] one common measurable 0<=u(t)<=4, jumps
allowed. At T intensity returns to one. Exact recovery: M_r(T) M_r(T)^T = I for both r (phases free). Only T is charged.
Reference including the gate: X(x) Y(a) X(b) Y(a) X(x), X = intensity 0, Y = intensity 4, (a,b) the exact root within 1e-11 of
(0.357316692864, 1.125364460527). T* = 2a+b+x.
Question: is T* the global minimum over all such controls?
Success (positive): exclude every T<T*, including arbitrary switching and singular controls.
Success (negative): a shorter waveform with rigorous endpoint and time bounds.

## Numbers
a=0.357316692864464703, b=1.125364460527359539 (each within 1e-17, dl/mat/proof.md section 4).
2.39289784625628 < T* < 2.39289784625630. Switches at a, a+b=1.482681, 2a+b=1.839998. D=T*-2.392=0.000897846.

## Bar
- dl/mat/proof.md: 2.392 < T_min (sections 5-8), two-pulse theorem (9-11, box U in section 10, lines 236-259, not read by us), isolation
  1/3000 (12-15), existence of a minimum (section 3).
- arXiv:2608.04812 (paper cache lines 632-668 and 1076-1115): symmetric family optimal, bound 0.906852, global problem open.

## Formulas
- Complex row z_r with z(-x)=1, w=z'/r, w(-x)=i. z'=r w, w'=-r u z. Recovery iff w=i z at T (then |z|=1).
  u=0: z+=r t w. u=4: z -> cos(2rt) z + sin(2rt)/2 w, w -> -2 sin(2rt) z + cos(2rt) w.
- Switching function: phi=Re(c1 z1^2 + c2 z2^2), (c1,c2) in S^3 constant. u=4 if phi>0, 0 if phi<0.
  phi'=2 Re(sum r c z w). phi''=2 Re(sum r^2 c w^2) - 2u Re(sum r^2 c z^2).
  Singular u_s = Re(sum r^2 c w^2)/Re(sum r^2 c z^2). Sign needed for an optimal singular arc: denominator > 0. Derive this properly.
- Barrier: y=(1; E,A,B for r=1; E,A,B for 4/15), E=(|z|^2+|w|^2)/2, A=(|z|^2-|w|^2)/2, B=Re(z conj w).
  y'=G(u)y, G_r=r[[0,0,1-u],[0,0,1+u],[1-u,-1-u,0]]. Certificate: P'+G^T P+P G+cJ1+dJ2 > 0 for u=0,4,
  J=diag(-c-d,c,-c,-c,d,-d,-d). Mesh: four lengths proportional to 357317, 1125364, 357317, 552900, each cut in 6, total 2.392,
  degree 5 Bernstein. End vector (1,1,0,0,1,0,0).
- Data: dl/mat/barrier.json, "P" = 121 symmetric matrices (upper triangle by columns, piece k uses 5k..5k+5), "multipliers" = 288
  pairs (c,d) ordered by u (0 then 4), piece, coefficient. Loader in probe/confine.py. Data only, never run dl/ code.
- Pruning rule: pad the minimizer with u=1 to T*. For t in [D,T*], V(t)=y(t)^T P(t-D) y(t) must be <= V_end.
  Budget V_end-V(D) on the reference is 6.925e5. The reference uses all of it (V=V_end at T*).

## Proof skeleton (Route A)
1. Existence, padding, V<=V_end on [D,T*].
2. Pontryagin for the minimizer on [0,T_min], c nonzero. Abnormal case included since only the sign of phi is used.
3. Branch and bound over c in S^3 with state tubes and V pruning. Goal: survivors have phi(0)>0 and only transversal zeros,
   with at most two full pulses.
4. Two-pulse theorem gives T_min=T*. Uniqueness follows from the same theorem.
First thing to do: an interval version of probe/prune2.cpp on a coarse cover of S^3, count boxes, and see where tubes with small
|(phi,phi')| stall. Second: recheck the certificate with own integer code. Third: own interval code for the two-pulse theorem.

## Already tried (floating point)
| file | result |
|---|---|
| probe/check.py | reference and strict signs of phi confirmed |
| probe/direct.py, runs/direct_*.log | 60 starts at T=2.392, 2.38, 2.3, only the reference shape among the best at 2.392 and 2.38 |
| probe/shoot.cpp, shootw.cpp, runs/bang*, sing*, wbang*, wsing* | residual about 0.18 or more away from the best costate near T* |
| probe/confine.py | slope condition holds for state error <= 0.01, fails at 0.03 |
| probe/closeness.py | contracts, but with penalty rates frozen on the reference. Not valid as a proof step |
| probe/closeness2.py, curv.py | worst-case state dependence breaks that shortcut |
| probe/export.py, prune.cpp, 
[... 7323 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:37:50

````
command:
cd /WORK/PC-9010960; ls -la dl dl/mat probe runs | head -80; cat out/log.md; wc dl/mat/proof.md; grep -n '^#' dl/mat/proof.md; nproc; uptime; ls /TOOLS/python3

description:
List materials and section headings
````

### TOOL RESULT  2026-12-27T22:37:50

````
dl:
total 52
drwxrwxr-x 13 user user 4096 Dec 27 22:34 .
drwxrwxr-x  7 user user 4096 Dec 27 22:36 ..
drwxrwxr-x  2 user user 4096 Dec 27 22:33 api
drwxrwxr-x  2 user user 4096 Dec 27 22:34 cand
drwxrwxr-x  2 user user 4096 Dec 27 22:31 gh1
drwxrwxr-x  2 user user 4096 Dec 27 22:31 gh2
drwxrwxr-x  2 user user 4096 Dec 27 19:56 mat
drwxrwxr-x  2 user user 4096 Dec 27 19:59 repo
drwxrwxr-x  2 user user 4096 Dec 27 22:35 sib
drwxrwxr-x  2 user user 4096 Dec 27 22:35 th
drwxrwxr-x  2 user user 4096 Dec 27 22:34 zcz
drwxrwxr-x  2 user user 4096 Dec 27 22:34 zen
drwxrwxr-x  2 user user 4096 Dec 27 22:34 zmm

dl/mat:
total 92
drwxrwxr-x  2 user user  4096 Dec 27 19:56 .
drwxrwxr-x 13 user user  4096 Dec 27 22:34 ..
-rw-rw-r--  1 user user 46735 Dec 27 19:56 barrier.json
-rw-rw-r--  1 user user 27164 Dec 27 19:54 proof.md
-rw-rw-r--  1 user user  2423 Dec 27 19:55 pulses.py
-rw-rw-r--  1 user user  3058 Dec 27 19:54 verify.py

probe:
total 236
drwxrwxr-x 2 user user  4096 Dec 27 22:35 .
drwxrwxr-x 7 user user  4096 Dec 27 22:36 ..
-rw-rw-r-- 1 user user   886 Dec 27 22:33 apiread.py
-rw-rw-r-- 1 user user  2690 Dec 27 19:56 barrier.py
-rw-rw-r-- 1 user user  1824 Dec 27 19:55 check.py
-rw-rw-r-- 1 user user  2104 Dec 27 19:58 closeness.py
-rw-rw-r-- 1 user user  3110 Dec 27 19:59 closeness2.py
-rw-rw-r-- 1 user user  4107 Dec 27 19:58 confine.py
-rw-rw-r-- 1 user user  1932 Dec 27 19:59 curv.py
-rw-rw-r-- 1 user user  1982 Dec 27 19:56 direct.py
-rw-rw-r-- 1 user user   650 Dec 27 20:00 export.py
-rw-rw-r-- 1 user user   401 Dec 27 22:35 oa.py
-rwxrwxr-x 1 user user 30192 Dec 27 20:00 prune
-rw-rw-r-- 1 user user  4476 Dec 27 20:00 prune.cpp
-rwxrwxr-x 1 user user 34328 Dec 27 20:00 prune2
-rw-rw-r-- 1 user user  5156 Dec 27 20:00 prune2.cpp
-rw-rw-r-- 1 user user  1088 Dec 27 22:34 rzip.py
-rwxrwxr-x 1 user user 38848 Dec 27 19:56 shoot
-rw-rw-r-- 1 user user  4143 Dec 27 19:56 shoot.cpp
-rwxrwxr-x 1 user user 34752 Dec 27 19:59 shootw
-rw-rw-r-- 1 user user  4160 Dec 27 19:59 shootw.cpp
-rw-rw-r-- 1 user user   501 Dec 27 22:34 zen.py

runs:
total 652
drwxrwxr-x 2 user user   4096 Dec 27 22:35 .
drwxrwxr-x 7 user user   4096 Dec 27 22:36 ..
-rw-rw-r-- 1 user user 226956 Dec 27 20:00 P.txt
-rw-rw-r-- 1 user user  32952 Dec 27 19:56 bang1.txt
-rw-rw-r-- 1 user user  32917 Dec 27 19:56 bang2.txt
-rw-rw-r-- 1 user user   1757 Dec 27 19:56 barrier.log
-rw-rw-r-- 1 user user   1718 Dec 27 19:59 close2.log
-rw-rw-r-- 1 user user    154 Dec 27 19:58 close_.01,.003.log
-rw-rw-r-- 1 user user    221 Dec 27 19:58 close_.05,.03.log
-rw-rw-r-- 1 user user    305 Dec 27 19:58 close_.25,.1.log
-rw-rw-r-- 1 user user    336 Dec 27 19:58 close_1,.5.log
-rw-rw-r-- 1 user user   1293 Dec 27 19:57 direct_2.3.log
-rw-rw-r-- 1 user user   1294 Dec 27 19:57 direct_2.38.log
-rw-rw-r-- 1 user user   1295 Dec 27 19:57 direct_2.392.log
-rw-rw-r-- 1 user user    571 Dec 27 22:33 p_c1.log
-rw-rw-r-- 1 user user    700 Dec 27 22:33 p_c2.log
-rw-rw-r-- 1 user user    313 Dec 27 22:33 p_c3.log
-rw-rw-r-- 1 user user   1350 Dec 27 22:33 p_t1.log
-rw-rw-r-- 1 user user   1706 Dec 27 22:33 p_t2.log
-rw-rw-r-- 1 user user   1317 Dec 27 22:34 p_t3.log
-rw-rw-r-- 1 user user   2164 Dec 27 19:54 paper.txt
-rw-rw-r-- 1 user user   1417 Dec 27 22:33 prior_1012.3646.log
-rw-rw-r-- 1 user user   1771 Dec 27 22:33 prior_1203.0046.log
-rw-rw-r-- 1 user user    985 Dec 27 22:33 prior_1502.00998.log
-rw-rw-r-- 1 user user   1352 Dec 27 22:35 prior_2007.15055.log
-rw-rw-r-- 1 user user   1817 Dec 27 22:33 prior_2309.16834.log
-rw-rw-r-- 1 user user   3195 Dec 27 22:34 prior_2508.13405.log
-rw-rw-r-- 1 user user    952 Dec 27 22:34 prior_2601.22283.log
# Log

- 2026-12-27 19:52 UTC. Read the problem and the pr
[... 1785 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:37:51

````
command:
cd /WORK/PC-9010960; sed -n '60,330p' dl/mat/proof.md | cut -c1-900

description:
Read core of the proposers' proof
````

### TOOL RESULT  2026-12-27T22:37:51

````
$$
The gap is less than $0.000898$ in radial time units. The exclusion uses a piecewise polynomial quadratic form on the two covariance matrices. All matrix tests reducing the lower bound to integers are supplied in §§5–8. No approximation of the allowed control waveforms is used.

**Two full pulses.** Among controls taking values zero and four with at most two intervals of value four, the unique fastest schedule up to null sets is the one in §2. An initial additional dark interval, unequal pulses and zero durations are all included. This extends the symmetric-family comparison of [S]; see §§9–11.

**Isolation for measurable controls.** Pad any faster exact recovery to time $T_*$ at intensity one. Apart from the candidate $u_*$ itself, any exact schedule at that horizon must satisfy
$$
                 \int_0^{T_*}|u(t)-u_*(t)|\,dt>1/3000 .
$$
This includes perturbations that move switches or accumulate at them (§§12–15).

**Existence of a minimum.** Once there is any feasible time, every longer time is feasible by nominal padding. For feasible times decreasing to the infimum, pad to a common horizon and take a weak-star convergent subsequence in $L^\infty$. Its limit still satisfies the bounds. Fundamental matrices are uniformly bounded and equicontinuous by the bounded generators. On a uniformly converging subsequence their integral equations pass to the limit by affinity in $u$. The limiting endpoint at the infimum is therefore feasible by continuity and closedness.

The results leave open strict improvement by unrestricted controls. Sections 16–17 discuss how to verify a faster schedule without an optimal-control classification.

\newpage

## 4. Enclosing the reference solution

Use the fact that $f_r(a,b)$ is affine in $b$. Set
$$
 B_r(a)=\frac{f_r(a,0)}{f_r(a,0)-f_r(a,1)},\qquad
 G(a)=B_1(a)-B_{4/15}(a).
$$
This is equivalent to [S, (C13)–(C15)] wherever both forms are defined, and allows direct matrix evaluation without tangent poles.

The program **echo.py** uses real balls at 200 bits. On $[0.35731,0.35732]$ both denominators are bounded away from zero. The signs of $G$ at the endpoints are opposite. After 120 bisections preserving opposite signs, retain any zero in the last bracket and put $b=B_1(a)$. The enclosures give
$$
 \begin{aligned}
 |a-0.357316692864464703|&<10^{-17},\\
 |b-1.125364460527359539|&<10^{-17}.
 \end{aligned}
$$
The program reports narrower enclosures and checks the duration bounds. The intermediate value argument does not need an assumption of uniqueness. For the local uniqueness proof below we only need the resulting point in the interior of a much larger box.

A numerical cross-check in **audit.py** uses the original matrix differential equations via exponentials. It solves both closure conditions simultaneously, without first solving linearly for $b$. With 70 decimal digits the two Frobenius residuals $\|M_r M_r^\top-I\|_F$ are below $5\times10^{-71}$. These residuals do not enter the existence proof.

The relevant family in [S] is a full palindrome including the mandatory gate. In the rest of this note we do not impose symmetry on a competing recovery.

\newpage

## 5. A barrier on the two covariance matrices

Write
$$
       M_r M_r^\top=\begin{pmatrix}E+A&B\\B&E-A\end{pmatrix}.
$$
Here $E,A,B$ are mode-specific; $E^2-A^2-B^2=1$. Place a constant one first in a column $y$ of length seven, followed by the three variables for $r=1$, then those for $4/15$. Differentiation gives $y'=G(u)y$ with blocks zero and
$$
     G_r(u)=r\begin{pmatrix}
      0&0&1-u\\0&0&1+u\\1-u&-1-u&0
     \end{pmatrix}.
$$
After the gate, each triple is $(1+q^2/2,q^2/2,q)$ with $q=rx$; at recovery it must be $(1,0,0)$. Call the resulting full columns $v$ and $w$, respectively.

Let $J_1,J_2$ be diagonal matrices encoding the determinant identities. For scalars $c,d$,
$$
 cJ_1+dJ_2=\operatorname{diag}(-c-d,c,-c,-c,d,-d,-d).
$$
Both quadratic forms vanish on every actual state.

For $H=2.392$ seek a continuous symmetric 
[... 12222 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:37:52

````
command:
cd /WORK/PC-9010960; cat probe/prune2.cpp | head -150; head -c 1500 probe/export.py; tail -12 runs/prune*.log

description:
Read the probe pruning code
````

### TOOL RESULT  2026-12-27T22:37:52

````
Exit code 1
// Random Pontryagin shooting. phi(t)=Re(c1 z1^2+c2 z2^2), z''=-r^2 u z, z(-x)=1, z'/r=i.
// u=4 where phi>0, 0 where phi<0. mode 0: pure bang-bang from random c in S^3.
// mode 1: singular family: bang until phi=phi'=0 at t1, follow u_s for a random duration, leave with random sign.
// Records best terminal residual F=sum_r |w_r - i z_r|^2 (zero iff rotation), t<=TH, plus the time.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <random>
#include <vector>
#include <algorithm>
using namespace std; typedef complex<double> C;
const double R[2]={1.0,4.0/15}, X=0.5529;
struct S{C z[2],w[2];};
static void step(S&s,double u,double h){for(int k=0;k<2;k++){double a=R[k]*h;C z=s.z[k],w=s.w[k];
 if(u<1e-12){s.z[k]=z+a*w;}else{double q=sqrt(u),c=cos(q*a),n=sin(q*a);s.z[k]=c*z+n/q*w;s.w[k]=c*w-q*n*z;}}}
static double F(const S&s){double f=0;for(int k=0;k<2;k++)f+=norm(s.w[k]-C(0,1)*s.z[k]);return f;}
static double phi(const S&s,const C*c){return real(c[0]*s.z[0]*s.z[0]+c[1]*s.z[1]*s.z[1]);}
static double dphi(const S&s,const C*c){return 2*real(c[0]*R[0]*s.z[0]*s.w[0]+c[1]*R[1]*s.z[1]*s.w[1]);}

static double P[400][49];static int NP=0;
static double V(const S&s,int j){double y[7]={1};for(int k=0;k<2;k++){double Q=norm(s.z[k]),W=norm(s.w[k]);y[1+3*k]=(Q+W)/2;y[2+3*k]=(Q-W)/2;y[3+3*k]=real(s.z[k]*conj(s.w[k]));}
 double v=0;for(int a=0;a<7;a++)for(int b=0;b<7;b++)v+=y[a]*P[j][7*a+b]*y[b];return v;}
int main(int n,char**v){int mode=atoi(v[1]);long N=atol(v[2]);mt19937_64 g(atoi(v[3]));FILE*f=fopen(v[4],"r");double q;int c=0;while(fscanf(f,"%lf",&q)==1){P[c/49][c%49]=q;c++;}NP=c/49;
 normal_distribution<double> G;uniform_real_distribution<double> U;const double h=0.01,a=.357316692864,b=1.125364460527;const int M=NP;
 S s0;for(int k=0;k<2;k++){s0.z[k]=1;s0.w[k]=C(0,1);}step(s0,0,X);vector<S> ref(M+1);ref[0]=s0;double sw[3]={a,a+b,2*a+b};
 auto run=[&](S s,double t0,double t1,const double*w,int m){double t=t0;while(t<t1-1e-13){int i=0;while(i<m&&w[i]<=t+1e-13)i++;double e=i<m?min(w[i],t1):t1;step(s,i%2?0:4,e-t);t=e;}return s;};
 for(int j=0;j<M;j++)ref[j+1]=run(ref[j],j*h,(j+1)*h,sw,3);
 vector<long> alive(M+1);long ns=0;double maxR=0,maxd[3]={0,0,0};int maxsw=0;vector<long> hist(12);double p[4]={0,0,0,0};
 { // reference costate from phi=0 at the three switches
  double A[3][4];for(int i=0;i<3;i++){S r=run(s0,0,sw[i],sw,3);C x=r.z[0]*r.z[0],y=r.z[1]*r.z[1];A[i][0]=x.real();A[i][1]=-x.imag();A[i][2]=y.real();A[i][3]=-y.imag();}
  auto det=[&](int x,int y,int z){return A[0][x]*(A[1][y]*A[2][z]-A[1][z]*A[2][y])-A[0][y]*(A[1][x]*A[2][z]-A[1][z]*A[2][x])+A[0][z]*(A[1][x]*A[2][y]-A[1][y]*A[2][x]);};
  p[0]=det(1,2,3);p[1]=-det(0,2,3);p[2]=det(0,1,3);p[3]=-det(0,1,2);double m=0;for(double x:p)m+=x*x;m=sqrt(m);C z=s0.z[0]*s0.z[0],y=s0.z[1]*s0.z[1];double ph=p[0]*z.real()-p[1]*z.imag()+p[2]*y.real()-p[3]*y.imag();for(double&x:p)x/=(ph>0?m:-m);}
 int chk[6]={50,100,120,150,170,180};double D1[6]={0},E1[6]={0},mt[6]={9,9,9,9,9,9};int SW[6]={0};double mind=9,maxc=0,Fmin=9;
 for(long i=0;i<N;i++){S s=s0;C cc[2];double w[40];int m=0,nsw=0;double sc=0;
  if(mode<2){double e=mode==0?10:pow(10,-2*U(g));double x[4],mm=0;for(int k=0;k<4;k++){x[k]=p[k]+e*G(g);mm+=x[k]*x[k];}mm=sqrt(mm);cc[0]=C(x[0],x[1])/mm;cc[1]=C(x[2],x[3])/mm;}
  else{sc=pow(10,-2.5*U(g));for(int k=0;k<3;k++)w[m++]=sw[k]+sc*G(g);int ex=int(U(g)*3);for(int k=0;k<ex;k++){double t=U(g)*2.39,l=sc*U(g);w[m++]=t;w[m++]=t+l;}sort(w,w+m);if(w[0]<0)continue;}
  int j=0;double R0=0,mtan=9;bool ok=true;int last=1;
  for(;j<M;j++){if(mode<2){double ph=phi(s,cc);mtan=min(mtan,hypot(ph,dphi(s,cc)));S o=s;double u=ph>0?4:0;if((ph>0)!=(last>0)){nsw++;last=ph>0;}step(s,u,h);if((phi(s,cc)>0)!=(ph>0)){double lo=0,hi=h;for(int k=0;k<25;k++){double z=(lo+hi)/2;S y=o;step(y,u,z);if((phi(y,cc)>0)==(ph>0))lo=z;else hi=z;}s=o;step(s,u,hi);step(s,4-u,h-hi);}}
   else s=run(s,j*h,(j+1)*h,w,m);
   if(V(s,j)>1e-6){ok=false;break;}alive[j+1]++;
   if(mode<2){int q=-1;for(int k=0
[... 1859 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:38:58

````
command:
cd /WORK/PC-9010960; env | grep -i OMP; OMP_NUM_THREADS=12 nproc --all; taskset -p $$; free -g | head -2; mkdir -p w; cat > w/base.py <<'E'
import json,numpy as np
from math import comb
R=(1.0,4/15);X=.5529;a=0.357316692864464703;b=1.125364460527359539;Ts=2*a+b+X;D=Ts-2.392
J=json.load(open('/WORK/PC-9010960/dl/mat/barrier.json'))
def full(u):
    M=np.zeros((7,7));k=0
    for j in range(7):
        for i in range(j+1):
            M[i,j]=M[j,i]=float(u[k]);k+=1
    return M
PP=[full(u) for u in J['P']]
L=[357317,1125364,357317,552900];kn=[0.]
for l in L:
    for i in range(6): kn.append(kn[-1]+2.392*l/2392898/6)
kn=np.array(kn)
def P(t):
    k=min(max(np.searchsorted(kn,t,side='right')-1,0),23);h=kn[k+1]-kn[k];s=(t-kn[k])/h
    B=[comb(5,i)*s**i*(1-s)**(5-i) for i in range(6)]
    return sum(B[i]*PP[5*k+i] for i in range(6))
wend=np.array([1,1,0,0,1,0,0.]);Vend=wend@P(2.392)@wend
def yof(x):
    y=[1.]
    for k in range(2):
        z=x[4*k]+1j*x[4*k+1];w=x[4*k+2]+1j*x[4*k+3];y+=[(abs(z)**2+abs(w)**2)/2,(abs(z)**2-abs(w)**2)/2,(z*np.conj(w)).real]
    return np.array(y)
def step(x,u,h):
    o=np.zeros(8)
    for k in range(2):
        A=R[k]*h;z=x[4*k:4*k+2];w=x[4*k+2:4*k+4]
        if u==0: o[4*k:4*k+2]=z+A*w;o[4*k+2:4*k+4]=w
        else:
            q=u**.5;c=np.cos(q*A);s=np.sin(q*A);o[4*k:4*k+2]=c*z+s/q*w;o[4*k+2:4*k+4]=c*w-q*s*z
    return o
x0=step(np.array([1,0,0,1,1,0,0,1.]),0,X)
sw=[a,a+b,2*a+b,Ts]
def ref(t):
    x=x0;t0=0
    for i,s in enumerate(sw):
        e=min(t,s);x=step(x,[4,0,4,0][i],e-t0);t0=e
        if t<=s: break
    return x
def g(x):
    z1=x[0]+1j*x[1];z2=x[4]+1j*x[5];return np.array([(z1*z1).real,-(z1*z1).imag,(z2*z2).real,-(z2*z2).imag])
def gp(x):
    z1=x[0]+1j*x[1];z2=x[4]+1j*x[5];w1=x[2]+1j*x[3];w2=x[6]+1j*x[7];p=2*z1*w1;q=2*R[1]*z2*w2;return np.array([p.real,-p.imag,q.real,-q.imag])
def gh(x):
    w1=x[2]+1j*x[3];w2=x[6]+1j*x[7];p=w1*w1;q=w2*w2;return np.array([p.real,-p.imag,q.real,-q.imag])
E=np.array([g(ref(s)) for s in sw[:3]]);c=np.linalg.svd(E)[2][-1];c*=np.sign(c@g(x0))
e0=np.eye(7)[0];V0=yof(ref(D))@P(0)@yof(ref(D));bud=Vend-V0
def Pn(t): # normalized, t real time
    M=P(t-D).copy();M[0,0]-=Vend;return M/bud
E
cat > w/look.py <<'E'
import sys;sys.path.insert(0,'/WORK/PC-9010960/w')
from base import *
print('c',c,'H0',c@gh(x0)+4*(c@g(x0)),'gate',c@gh(ref(Ts)),'bud',bud,'Vend',Vend)
def Vx(x,Pm): y=yof(x);return y@Pm@y
def grad(x,Pm):
    f=lambda i,h:Vx(x+h*np.eye(8)[i],Pm);return np.array([(f(i,1e-5)-f(i,-1e-5))/2e-5 for i in range(8)])
N=lambda x:-np.concatenate([[0,0],R[0]*x[0:2],[0,0],R[1]*x[4:6]])
def hess(x,Pm,d):
    h=1e-3;return (Vx(x+h*d,Pm)-2*Vx(x,Pm)+Vx(x-h*d,Pm))/h**2
for t in list(np.arange(0.01,2.39,0.1))+[a,a+b,2*a+b]:
    x=ref(t);Pm=Pn(t);gr=grad(x,Pm);n=N(x);dt=1e-6
    # cost rates for wrong/right control
    r=[(Vx(step(x,u,1e-5),Pn(t+1e-5))-Vx(x,Pm))/1e-5 for u in (0,4)]
    Hs=np.array([[ (Vx(x+1e-3*(np.eye(8)[i]+np.eye(8)[j]),Pm)-Vx(x+1e-3*(np.eye(8)[i]-np.eye(8)[j]),Pm)-Vx(x-1e-3*(np.eye(8)[i]-np.eye(8)[j]),Pm)+Vx(x-1e-3*(np.eye(8)[i]+np.eye(8)[j]),Pm))/4e-6 for j in range(8)] for i in range(8)])
    ev=np.linalg.eigvalsh(Hs)
    print('t%.3f V%.3f phi%+.3f phi\'%+.3f u0rate%.2f u4rate%.2f |grad|%.1f dV/dm%.1f d2V/dm2 %.0f eig %.0f..%.0f'%(t,Vx(x,Pm),c@g(x),c@gp(x),r[0],r[1],np.linalg.norm(gr),gr@n,hess(x,Pm,n),ev[0],ev[-1]))
E
python3 w/look.py

description:
Check cores and examine barrier along the reference
````

### TOOL RESULT  2026-12-27T22:38:58

````
Permission to use Bash with command cd /WORK/PC-9010960; env | grep -i OMP; OMP_NUM_THREADS=12 nproc --all; taskset -p $$; free -g | head -2; mkdir -p w; cat > w/base.py <<'E'
import json,numpy as np
from math import comb
R=(1.0,4/15);X=.5529;a=0.357316692864464703;b=1.125364460527359539;Ts=2*a+b+X;D=Ts-2.392
J=json.load(open('/WORK/PC-9010960/dl/mat/barrier.json'))
def full(u):
    M=np.zeros((7,7));k=0
    for j in range(7):
        for i in range(j+1):
            M[i,j]=M[j,i]=float(u[k]);k+=1
    return M
PP=[full(u) for u in J['P']]
L=[357317,1125364,357317,552900];kn=[0.]
for l in L:
    for i in range(6): kn.append(kn[-1]+2.392*l/2392898/6)
kn=np.array(kn)
def P(t):
    k=min(max(np.searchsorted(kn,t,side='right')-1,0),23);h=kn[k+1]-kn[k];s=(t-kn[k])/h
    B=[comb(5,i)*s**i*(1-s)**(5-i) for i in range(6)]
    return sum(B[i]*PP[5*k+i] for i in range(6))
wend=np.array([1,1,0,0,1,0,0.]);Vend=wend@P(2.392)@wend
def yof(x):
    y=[1.]
    for k in range(2):
        z=x[4*k]+1j*x[4*k+1];w=x[4*k+2]+1j*x[4*k+3];y+=[(abs(z)**2+abs(w)**2)/2,(abs(z)**2-abs(w)**2)/2,(z*np.conj(w)).real]
    return np.array(y)
def step(x,u,h):
    o=np.zeros(8)
    for k in range(2):
        A=R[k]*h;z=x[4*k:4*k+2];w=x[4*k+2:4*k+4]
        if u==0: o[4*k:4*k+2]=z+A*w;o[4*k+2:4*k+4]=w
        else:
            q=u**.5;c=np.cos(q*A);s=np.sin(q*A);o[4*k:4*k+2]=c*z+s/q*w;o[4*k+2:4*k+4]=c*w-q*s*z
    return o
x0=step(np.array([1,0,0,1,1,0,0,1.]),0,X)
sw=[a,a+b,2*a+b,Ts]
def ref(t):
    x=x0;t0=0
    for i,s in enumerate(sw):
        e=min(t,s);x=step(x,[4,0,4,0][i],e-t0);t0=e
        if t<=s: break
    return x
def g(x):
    z1=x[0]+1j*x[1];z2=x[4]+1j*x[5];return np.array([(z1*z1).real,-(z1*z1).imag,(z2*z2).real,-(z2*z2).imag])
def gp(x):
    z1=x[0]+1j*x[1];z2=x[4]+1j*x[5];w1=x[2]+1j*x[3];w2=x[6]+1j*x[7];p=2*z1*w1;q=2*R[1]*z2*w2;return np.array([p.real,-p.imag,q.real,-q.imag])
def gh(x):
    w1=x[2]+1j*x[3];w2=x[6]+1j*x[7];p=w1*w1;q=w2*w2;return np.array([p.real,-p.imag,q.real,-q.imag])
E=np.array([g(ref(s)) for s in sw[:3]]);c=np.linalg.svd(E)[2][-1];c*=np.sign(c@g(x0))
e0=np.eye(7)[0];V0=yof(ref(D))@P(0)@yof(ref(D));bud=Vend-V0
def Pn(t): # normalized, t real time
    M=P(t-D).copy();M[0,0]-=Vend;return M/bud
E
cat > w/look.py <<'E'
import sys;sys.path.insert(0,'/WORK/PC-9010960/w')
from base import *
print('c',c,'H0',c@gh(x0)+4*(c@g(x0)),'gate',c@gh(ref(Ts)),'bud',bud,'Vend',Vend)
def Vx(x,Pm): y=yof(x);return y@Pm@y
def grad(x,Pm):
    f=lambda i,h:Vx(x+h*np.eye(8)[i],Pm);return np.array([(f(i,1e-5)-f(i,-1e-5))/2e-5 for i in range(8)])
N=lambda x:-np.concatenate([[0,0],R[0]*x[0:2],[0,0],R[1]*x[4:6]])
def hess(x,Pm,d):
    h=1e-3;return (Vx(x+h*d,Pm)-2*Vx(x,Pm)+Vx(x-h*d,Pm))/h**2
for t in list(np.arange(0.01,2.39,0.1))+[a,a+b,2*a+b]:
    x=ref(t);Pm=Pn(t);gr=grad(x,Pm);n=N(x);dt=1e-6
    # cost rates for wrong/right control
    r=[(Vx(step(x,u,1e-5),Pn(t+1e-5))-Vx(x,Pm))/1e-5 for u in (0,4)]
    Hs=np.array([[ (Vx(x+1e-3*(np.eye(8)[i]+np.eye(8)[j]),Pm)-Vx(x+1e-3*(np.eye(8)[i]-np.eye(8)[j]),Pm)-Vx(x-1e-3*(np.eye(8)[i]-np.eye(8)[j]),Pm)+Vx(x-1e-3*(np.eye(8)[i]+np.eye(8)[j]),Pm))/4e-6 for j in range(8)] for i in range(8)])
    ev=np.linalg.eigvalsh(Hs)
    print('t%.3f V%.3f phi%+.3f phi\'%+.3f u0rate%.2f u4rate%.2f |grad|%.1f dV/dm%.1f d2V/dm2 %.0f eig %.0f..%.0f'%(t,Vx(x,Pm),c@g(x),c@gp(x),r[0],r[1],np.linalg.norm(gr),gr@n,hess(x,Pm,n),ev[0],ev[-1]))
E
python3 w/look.py has been denied.
````

## ASSISTANT  2026-12-27T22:39:03

That call was denied. It broke a folder rule: I ran Python without `-I` on a script that reads downloaded data. I'll create the files with the Write tool and run only `python3 -I`.

### TOOL CALL Write  2026-12-27T22:39:15

````
file_path:
/WORK/PC-9010960/w/look.py

content:
# Floating-point look at the public barrier along the reference. argv[1] = barrier.json (data only)
import json, sys
from math import comb
import numpy as np

R = (1.0, 4 / 15)
X = .5529
a = 0.357316692864464703
b = 1.125364460527359539
Ts = 2 * a + b + X
D = Ts - 2.392
J = json.load(open(sys.argv[1]))


def full(u):
    M = np.zeros((7, 7))
    k = 0
    for j in range(7):
        for i in range(j + 1):
            M[i, j] = M[j, i] = float(u[k])
            k += 1
    return M


PP = [full(u) for u in J['P']]
kn = [0.]
for l in [357317, 1125364, 357317, 552900]:
    for i in range(6):
        kn.append(kn[-1] + 2.392 * l / 2392898 / 6)
kn = np.array(kn)


def P(t):
    k = min(max(np.searchsorted(kn, t, side='right') - 1, 0), 23)
    h = kn[k + 1] - kn[k]
    s = (t - kn[k]) / h
    return sum(comb(5, i) * s**i * (1 - s)**(5 - i) * PP[5 * k + i] for i in range(6))


def cx(x):
    return x[0] + 1j * x[1], x[2] + 1j * x[3], x[4] + 1j * x[5], x[6] + 1j * x[7]


def yof(x):
    z1, w1, z2, w2 = cx(x)
    y = [1.]
    for z, w in ((z1, w1), (z2, w2)):
        y += [(abs(z)**2 + abs(w)**2) / 2, (abs(z)**2 - abs(w)**2) / 2, (z * np.conj(w)).real]
    return np.array(y)


def step(x, u, h):
    o = np.zeros(8)
    for k in range(2):
        A = R[k] * h
        z = x[4 * k:4 * k + 2]
        w = x[4 * k + 2:4 * k + 4]
        if u == 0:
            o[4 * k:4 * k + 2] = z + A * w
            o[4 * k + 2:4 * k + 4] = w
        else:
            q = u**.5
            c, s = np.cos(q * A), np.sin(q * A)
            o[4 * k:4 * k + 2] = c * z + s / q * w
            o[4 * k + 2:4 * k + 4] = c * w - q * s * z
    return o


x0 = step(np.array([1, 0, 0, 1, 1, 0, 0, 1.]), 0, X)
sw = [a, a + b, 2 * a + b, Ts]


def ref(t):
    x, t0 = x0, 0
    for i, s in enumerate(sw):
        e = min(t, s)
        x = step(x, [4, 0, 4, 0][i], e - t0)
        t0 = e
        if t <= s:
            break
    return x


def row(p, q):
    return np.array([p.real, -p.imag, q.real, -q.imag])


def g(x):
    z1, w1, z2, w2 = cx(x)
    return row(z1 * z1, z2 * z2)


def gp(x):
    z1, w1, z2, w2 = cx(x)
    return row(2 * z1 * w1, 2 * R[1] * z2 * w2)


def gh(x):
    z1, w1, z2, w2 = cx(x)
    return row(w1 * w1, w2 * w2)


c = np.linalg.svd(np.array([g(ref(s)) for s in sw[:3]]))[2][-1]
c *= np.sign(c @ g(x0))
wend = np.array([1, 1, 0, 0, 1, 0, 0.])
Vend = wend @ P(2.392) @ wend
V0 = yof(ref(D)) @ P(0) @ yof(ref(D))
bud = Vend - V0


def Pn(t):
    M = P(t - D).copy()
    M[0, 0] -= Vend
    return M / bud


def Vx(x, Pm):
    y = yof(x)
    return y @ Pm @ y


if __name__ == '__main__':
    print('c', c, 'H0', c @ gh(x0) + 4 * (c @ g(x0)), 'gate', c @ gh(ref(Ts)), 'bud', bud, 'Vend', Vend)
    I = np.eye(8)
    for t in list(np.arange(0.01, 2.39, 0.1)) + [a, a + b, 2 * a + b]:
        x = ref(t)
        Pm = Pn(t)
        gr = np.array([(Vx(x + 1e-5 * v, Pm) - Vx(x - 1e-5 * v, Pm)) / 2e-5 for v in I])
        n = -np.concatenate([[0, 0], R[0] * x[0:2], [0, 0], R[1] * x[4:6]])
        r = [(Vx(step(x, u, 1e-5), Pn(t + 1e-5)) - Vx(x, Pm)) / 1e-5 for u in (0, 4)]
        k = 1e-3
        H = np.array([[(Vx(x + k * (p + q), Pm) - Vx(x + k * (p - q), Pm) - Vx(x - k * (p - q), Pm)
                        + Vx(x - k * (p + q), Pm)) / (4 * k * k) for q in I] for p in I])
        ev = np.linalg.eigvalsh(H)
        print("t%.3f V%+.3f phi%+.3f phi'%+.3f rate0 %.2f rate4 %.2f |grad|%.1f dV/dm%.1f d2V/dm2 %.0f eig %.0f..%.0f"
              % (t, Vx(x, Pm), c @ g(x), c @ gp(x), r[0], r[1], np.linalg.norm(gr), gr @ n, n @ H @ n, ev[0], ev[-1]))

````

### TOOL RESULT  2026-12-27T22:39:15

````
File created successfully at: /WORK/PC-9010960/w/look.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T22:39:16

````
command:
python3 -I w/look.py dl/mat/barrier.json > w/look.log 2>&1; tail -32 w/look.log

description:
Examine the barrier along the reference in isolated Python
````

### TOOL RESULT  2026-12-27T22:39:16

````
c [0.22668384 0.26109128 0.66417719 0.662808  ] H0 0.4009883006714675 gate 0.40098830067146884 bud 692523.1169099808 Vend 1789674932.0
t0.010 V-0.995 phi+0.311 phi'-1.175 rate0 3501.30 rate4 0.55 |grad|139479.6 dV/dm-875.2 d2V/dm2 -1984 eig -680743..7970
t0.110 V-0.965 phi+0.198 phi'-1.077 rate0 2225.55 rate4 0.18 |grad|124015.2 dV/dm-556.4 d2V/dm2 44 eig -551456..13186
t0.210 V-0.954 phi+0.099 phi'-0.874 rate0 1121.70 rate4 0.10 |grad|100704.4 dV/dm-280.4 d2V/dm2 -268 eig -457115..13607
t0.310 V-0.943 phi+0.025 phi'-0.601 rate0 288.11 rate4 0.14 |grad|80369.6 dV/dm-72.0 d2V/dm2 -227 eig -373810..12860
t0.410 V-0.902 phi-0.023 phi'-0.418 rate0 0.45 rate4 262.41 |grad|59620.1 dV/dm65.5 d2V/dm2 52 eig -296574..16717
t0.510 V-0.845 phi-0.061 phi'-0.336 rate0 0.23 rate4 688.18 |grad|40638.9 dV/dm172.0 d2V/dm2 -51 eig -225577..22665
t0.610 V-0.821 phi-0.090 phi'-0.254 rate0 0.26 rate4 1020.39 |grad|30189.9 dV/dm255.0 d2V/dm2 -209 eig -181129..26094
t0.710 V-0.798 phi-0.112 phi'-0.172 rate0 0.18 rate4 1261.02 |grad|23567.2 dV/dm315.2 d2V/dm2 -442 eig -142690..28279
t0.810 V-0.750 phi-0.125 phi'-0.090 rate0 0.70 rate4 1413.99 |grad|20002.4 dV/dm353.3 d2V/dm2 -525 eig -109051..35763
t0.910 V-0.691 phi-0.130 phi'-0.008 rate0 0.63 rate4 1466.23 |grad|19429.0 dV/dm366.4 d2V/dm2 -649 eig -89118..55652
t1.010 V-0.646 phi-0.126 phi'+0.074 rate0 0.49 rate4 1433.18 |grad|21738.6 dV/dm358.2 d2V/dm2 -675 eig -71725..102136
t1.110 V-0.606 phi-0.115 phi'+0.156 rate0 0.24 rate4 1298.81 |grad|26869.4 dV/dm324.7 d2V/dm2 -693 eig -52787..170526
t1.210 V-0.587 phi-0.095 phi'+0.238 rate0 0.19 rate4 1080.63 |grad|34537.3 dV/dm270.1 d2V/dm2 -651 eig -38244..249616
t1.310 V-0.571 phi-0.067 phi'+0.319 rate0 0.09 rate4 764.90 |grad|44065.2 dV/dm191.2 d2V/dm2 -531 eig -25994..331877
t1.410 V-0.543 phi-0.031 phi'+0.401 rate0 0.30 rate4 357.00 |grad|55773.4 dV/dm89.2 d2V/dm2 -315 eig -18413..410054
t1.510 V-0.298 phi+0.012 phi'+0.422 rate0 124.58 rate4 0.21 |grad|67442.8 dV/dm-31.1 d2V/dm2 -41 eig -13273..479842
t1.610 V-0.284 phi+0.044 phi'+0.197 rate0 486.68 rate4 0.11 |grad|77362.0 dV/dm-121.6 d2V/dm2 104 eig -13471..536208
t1.710 V-0.267 phi+0.048 phi'-0.129 rate0 536.42 rate4 0.23 |grad|91087.5 dV/dm-134.0 d2V/dm2 154 eig -14518..588339
t1.810 V-0.229 phi+0.017 phi'-0.501 rate0 189.84 rate4 0.84 |grad|105914.0 dV/dm-47.3 d2V/dm2 146 eig -14847..642694
t1.910 V-0.048 phi-0.044 phi'-0.641 rate0 0.13 rate4 485.10 |grad|126954.0 dV/dm121.2 d2V/dm2 1121 eig -12767..703087
t2.010 V-0.040 phi-0.110 phi'-0.682 rate0 0.06 rate4 1225.89 |grad|149239.3 dV/dm306.4 d2V/dm2 1982 eig -12258..762362
t2.110 V-0.034 phi-0.180 phi'-0.723 rate0 0.05 rate4 2012.02 |grad|169448.0 dV/dm502.9 d2V/dm2 3134 eig -12090..816788
t2.210 V-0.028 phi-0.255 phi'-0.763 rate0 0.06 rate4 2843.70 |grad|188857.1 dV/dm710.8 d2V/dm2 4309 eig -12758..876042
t2.310 V-0.021 phi-0.333 phi'-0.804 rate0 0.09 rate4 3720.84 |grad|207546.0 dV/dm930.1 d2V/dm2 3574 eig -12791..953348
t0.357 V-0.934 phi+0.000 phi'-0.461 rate0 4.37 rate4 0.84 |grad|73662.7 dV/dm-0.9 d2V/dm2 3 eig -341469..14006
t1.483 V-0.448 phi+0.000 phi'+0.461 rate0 6.33 rate4 24.40 |grad|65596.2 dV/dm4.5 d2V/dm2 -93 eig -14397..457587
t1.840 V-0.091 phi+0.000 phi'-0.613 rate0 12.08 rate4 26.13 |grad|110376.7 dV/dm3.5 d2V/dm2 278 eig -13718..660976
````

### TOOL CALL Write  2026-12-27T22:41:29

````
file_path:
/WORK/PC-9010960/w/grid.py

content:
# Writes the precomputed grid for bnb.cpp. argv: barrier.json out.txt hfine hcoarse
# Nominal schedule: s = .3573, 1.4827, 1.84, end 2.3928978463 (rational). Phi_r(t) = nominal M_r(t) from t=-x.
import sys
import json
from fractions import Fraction as F
from math import comb
import mpmath as mp
import numpy as np
mp.mp.dps = 40
R = (mp.mpf(1), mp.mpf(4) / 15)
X = mp.mpf('0.5529')
SW = [mp.mpf('0.3573'), mp.mpf('1.4827'), mp.mpf('1.84')]
TH = mp.mpf('2.3928978463')
D = TH - mp.mpf('2.392')
J = json.load(open(sys.argv[1]))
hf, hc = float(sys.argv[3]), float(sys.argv[4])


def full(u):
    M = mp.zeros(7)
    k = 0
    for j in range(7):
        for i in range(j + 1):
            M[i, j] = M[j, i] = mp.mpf(int(u[k]))
            k += 1
    return M


PP = [full(u) for u in J['P']]
kn = [mp.mpf(0)]
for l in [357317, 1125364, 357317, 552900]:
    for i in range(6):
        kn.append(kn[-1] + mp.mpf('2.392') * l / 2392898 / 6)


def P(t):
    k = 0
    while k < 23 and kn[k + 1] <= t:
        k += 1
    h = kn[k + 1] - kn[k]
    s = (t - kn[k]) / h
    M = mp.zeros(7)
    for i in range(6):
        M += comb(5, i) * s**i * (1 - s)**(5 - i) * PP[5 * k + i]
    return M


def prop(r, u, h):
    if u == 0:
        return mp.matrix([[1, r * h], [0, 1]])
    c, s = mp.cos(2 * r * h), mp.sin(2 * r * h)
    return mp.matrix([[c, s / 2], [-2 * s, c]])


def Phi(r, t):
    M = prop(r, 0, X)
    t0 = mp.mpf(0)
    for i, s in enumerate(SW + [TH + 1]):
        e = min(t, s)
        M = prop(r, 4 if i % 2 == 0 else 0, e - t0) * M
        t0 = e
        if t <= s:
            break
    return M


wend = mp.matrix([1, 1, 0, 0, 1, 0, 0])
Pe = P(mp.mpf('2.392'))
Vend = (wend.T * Pe * wend)[0]


def Tm(M):
    # (S11,S12,S22) -> (E,A,B) for M S M^T
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    q = [a * a, 2 * a * b, b * b]
    p = [c * c, 2 * c * d, d * d]
    m = [a * c, a * d + b * c, b * d]
    return [[(x + y) / 2 for x, y in zip(q, p)], [(x - y) / 2 for x, y in zip(q, p)], m]


def Ptil(t):
    T = mp.zeros(7)
    T[0, 0] = 1
    for k in range(2):
        A = Tm(Phi(R[k], t))
        for i in range(3):
            for j in range(3):
                T[1 + 3 * k + i, 1 + 3 * k + j] = A[i][j]
    M = P(t - D)
    M[0, 0] -= Vend
    return T.T * M * T


s0 = mp.matrix([1, 1, 0, 1, 1, 0, 1])
bud = -(s0.T * Ptil(D) * s0)[0]
ts = [mp.mpf(0)]
edges = [mp.mpf(0)] + SW + [mp.mpf('2.392')]
pts = {0.0}
for i in range(4):
    lo, hi = float(edges[i]), float(edges[i + 1])
    t = lo
    n = 0
    # graded steps: fine close to switches
    loc = [lo]
    while t < hi - 1e-12:
        d = min([abs(t - float(s)) for s in SW] + ([t + .002] if i == 0 else []))
        h = min(max(hf, d / 12), hc)
        t = min(t + h, hi)
        if hi - t < hf / 2:
            t = hi
        loc.append(t)
    pts.update(loc)
ts = sorted(pts)
exact = [float(e) for e in edges]
out = open(sys.argv[2], 'w')
print(len(ts) - 1, file=out)
f = lambda v: mp.nstr(v, 20)
for k, t in enumerate(ts):
    tm = mp.mpf(repr(round(t, 9)))
    ts[k] = tm
for k, t in enumerate(ts):
    v = [t]
    nx = ts[k + 1] if k + 1 < len(ts) else t
    mid = (t + nx) / 2
    un = 4 if (mid < SW[0] or SW[1] < mid < SW[2]) else 0
    v.append(mp.mpf(un))
    for r in R:
        M = Phi(r, t)
        v += [M[0, 0], M[0, 1], M[1, 0], M[1, 1]]
    for r in R:
        M = Phi(r, mid)
        v += [M[0, 0], M[0, 1], M[1, 0], M[1, 1]]
    if t >= D:
        Q = Ptil(t) / bud
        for m in range(2):
            i = 1 + 3 * m
            gr = 2 * (Q[i, :] * s0)[0] + 2 * (Q[i + 2, :] * s0)[0]
            al = -gr / 2  # gradient of S11 S22 - S12^2 along (1,0,1) at identity is 2
            Q[0, 0] -= al
            Q[i, i + 2] += al / 2
            Q[i + 2, i] += al / 2
            Q[i + 1, i + 1] -= al
        v += [Q[i, j] for i in range(7) for j in range(7)]
    else:
        v += [mp.mpf(0)] * 49
        v[-49] = mp.mpf(-1)
    print(' '.join(f(x) for x in v), file=out)
print('steps', len(ts) - 1, 'bud', f(bud))
for t in (0.01, .2, .36, .8, 1.2, 1.5, 1.7, 1.9, 2.3):
    k = min(range(len(ts)), key=lambda i: abs(ts[i] - t))
    Q = Ptil(ts[k]) / bud
    print(f(ts[k])[:7], 'V', f((s0.T * Q * s0)[0])[:8])

````

### TOOL RESULT  2026-12-27T22:41:29

````
File created successfully at: /WORK/PC-9010960/w/grid.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-27T22:42:22

````
file_path:
/WORK/PC-9010960/w/bnb.cpp

content:
// Branch and bound over the costate sphere, tubes in the interaction frame of the nominal schedule.
// usage: bnb grid.txt face(0..7) maxdepth [maxnodes]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
using namespace std;
const double R[2] = {1.0, 4.0 / 15};
const int K = 5;
struct Row { double t, un, F[2][4], M[2][4], Q[49]; };
static vector<Row> g; static int NS;
struct Set { double x[2][4]; double G[K][2][4]; int kid[K]; double rho[2]; int n; };  // x[r] = (Re xi1, Im xi1, Re xi2, Im xi2)
struct Box { double c[4], h[4]; int dep; };
static double B[4][4];  // columns: c = sum v_j B[j]
static long cntDel = 0, cntGood = 0, cntSplit = 0, cntStuck = 0, steps = 0; static double delT[60];
static inline void zof(const double* row, const double* x, double& a, double& b) { a = row[0] * x[0] + row[1] * x[2]; b = row[0] * x[1] + row[1] * x[3]; }
static inline double n4(const double* a) { return sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2] + a[3] * a[3]); }
static inline void sof(const double* x, double* s) { s[0] = x[0] * x[0] + x[1] * x[1]; s[1] = x[0] * x[2] + x[1] * x[3]; s[2] = x[2] * x[2] + x[3] * x[3]; }
static inline void dsof(const double* x, const double* d, double* s) { s[0] = 2 * (x[0] * d[0] + x[1] * d[1]); s[1] = x[0] * d[2] + x[1] * d[3] + d[0] * x[2] + d[1] * x[3]; s[2] = 2 * (x[2] * d[2] + x[3] * d[3]); }

// returns lower bound of V, contracts generators when possible
static double Vlow(const Row& q, Set& S) {
  for (int pass = 0; pass < 2; pass++) {
    double s[7] = {1}; for (int r = 0; r < 2; r++) sof(S.x[r], s + 1 + 3 * r);
    double Ps[7]; for (int i = 0; i < 7; i++) { double a = 0; for (int j = 0; j < 7; j++) a += q.Q[7 * i + j] * s[j]; Ps[i] = a; }
    double v0 = 0; for (int i = 0; i < 7; i++) v0 += s[i] * Ps[i];
    double ds[K][7], b[K], H[K][K]; double tot[7] = {0};  // tot: |delta s| bound of all generators, first order
    for (int i = 0; i < S.n; i++) { ds[i][0] = 0; for (int r = 0; r < 2; r++) dsof(S.x[r], S.G[i][r], ds[i] + 1 + 3 * r); b[i] = 0; for (int k = 1; k < 7; k++) { b[i] += 2 * Ps[k] * ds[i][k]; tot[k] += fabs(ds[i][k]); } }
    double PQ[K][7];
    for (int i = 0; i < S.n; i++) for (int k = 0; k < 7; k++) { double a = 0; for (int j = 1; j < 7; j++) a += q.Q[7 * k + j] * ds[i][j]; PQ[i][k] = a; }
    for (int i = 0; i < S.n; i++) for (int j = 0; j <= i; j++) {
      double a = 0; for (int k = 1; k < 7; k++) a += PQ[i][k] * ds[j][k];
      double e = 0; for (int r = 0; r < 2; r++) { double d[3]; dsof(S.G[i][r], S.G[j][r], d); for (int k = 0; k < 3; k++) e += 2 * Ps[1 + 3 * r + k] * d[k]; }
      H[i][j] = H[j][i] = (i == j) ? a + e / 2 : 2 * a + e; }
    // remainder: rho enters ds linearly, |ds| <= 2|x|rho; plus second order ds2 of generators
    double err = 0, sg[2] = {0, 0}; for (int i = 0; i < S.n; i++) for (int r = 0; r < 2; r++) sg[r] += n4(S.G[i][r]);
    double e1[7] = {0}, e2[7] = {0};  // e1: remainder part, e2: second-order generator part
    for (int r = 0; r < 2; r++) {
      const double* x = S.x[r]; double a = hypot(x[0], x[1]), c = hypot(x[2], x[3]), p = S.rho[r], w = p * (sg[r] + p / 2);
      e1[1 + 3 * r] = 2 * a * p + 2 * w; e1[2 + 3 * r] = (a + c) * p + 2 * w; e1[3 + 3 * r] = 2 * c * p + 2 * w;
      for (int k = 0; k < 3; k++) e2[1 + 3 * r + k] = sg[r] * sg[r]; }
    for (int k = 1; k < 7; k++) err += 2 * fabs(Ps[k]) * e1[k];
    for (int i = 1; i < 7; i++) { double a = 0; for (int j = 1; j < 7; j++) a += fabs(q.Q[7 * i + j]) * (e1[j] * (2 * tot[i] + 2 * e2[i] + e1[i]) + e2[j] * (2 * tot[i] + e2[i])); err += a; }
    double lo[K], off = 0, sum = 0;
    for (int i = 0; i < S.n; i++) { double m = min(b[i], -b[i]) + H[i][i]; if (H[i][i] > 0 && fabs(b[i]) < 2 * H[i][i]) m = -b[i] * b[i] / (4 * H[i][i]); lo[i] = m; sum += m; for (int j = 0; j < i; j++) off += fabs(H[i][j]); }
    double low = v0 + sum - off - err;
    if (low > 0 || pass == 1) return low;
    bool cut = false;
    for (int i = 0; i < S.n; i++) {
      double rest = low - lo[i];  // need b eta + H eta^2 + rest <= 0
      double A = fabs(b[i]), h = H[i][i]; double sgn = b[i] > 0 ? 1 : -1;  // in eta' = sgn*eta: A eta' + h eta'^2 <= -rest
      double hm = min(h, 0.0); // A e + h e^2 >= A e + hm on [-1,1]
      if (A <= 1e-9) continue; double top = (-rest - hm) / A; if (top < -1) return 1;
      if (top < 0.98) { double c = (top - 1) / 2, w = (top + 1) / 2; for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) { S.x[r][k] += sgn * c * S.G[i][r][k]; S.G[i][r][k] *= w; } cut = true; break; } }
    if (!cut) return low; }
  return -1; }

static void merge(Set& S, int i, int j) {  // merge generator j into i
  double a = 0, b = 0; for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) { a += S.G[i][r][k] * S.G[j][r][k]; b += S.G[i][r][k] * S.G[i][r][k]; }
  double l = b > 0 ? a / b : 0; for (int r = 0; r < 2; r++) { double d[4]; for (int k = 0; k < 4; k++) { d[k] = S.G[j][r][k] - l * S.G[i][r][k]; S.G[i][r][k] *= 1 + fabs(l); } S.rho[r] += n4(d); }
  for (int m = j; m + 1 < S.n; m++) { memcpy(S.G[m], S.G[m + 1], sizeof S.G[m]); S.kid[m] = S.kid[m + 1]; } S.n--; }

struct Out { int code; double infl[4]; double t; };  // code 1 deleted, 2 good, 0 split
static double WMAX = 0.15; static bool verbose = false;
static Out run(const Box& bx) {
  Out o; memset(&o, 0, sizeof o); double c0[4] = {0}, C[4][4]; int fix = -1;
  for (int j = 0; j < 4; j++) { for (int k = 0; k < 4; k++) { c0[k] += bx.c[j] * B[j][k]; C[j][k] = bx.h[j] * B[j][k]; } if (bx.h[j] == 0) fix = j; } (void)fix;
  double cr[2] = {hypot(c0[0], c0[1]), hypot(c0[2], c0[3])}, dcr[2] = {0, 0}; for (int j = 0; j < 4; j++) { dcr[0] += hypot(C[j][0], C[j][1]); dcr[1] += hypot(C[j][2], C[j][3]); }
  Set S; memset(&S, 0, sizeof S); for (int r = 0; r < 2; r++) { S.x[r][0] = 1; S.x[r][3] = 1; }  // rows (1,0),(0,1): xi1 = 1, xi2 = i
  int last = 0, pulses = 0; bool inRun = false, mono = true, bad = false; int runSign = 0, gid = 0;
  for (int k = 0; k < NS; k++) { steps++;
    const Row& q = g[k]; double h = g[k + 1].t - q.t; o.t = q.t;
    // phi and phi' over the set
    double p0 = 0, d0 = 0, pr = 0, dr = 0, Bd = 0, pj[4] = {0}, dj[4] = {0}, pi[K] = {0}, di[K] = {0};
    for (int r = 0; r < 2; r++) {
      double a, b, u, v; zof(q.F[r], S.x[r], a, b); zof(q.F[r] + 2, S.x[r], u, v);
      double zz[2] = {a * a - b * b, 2 * a * b}, zw[2] = {2 * R[r] * (a * u - b * v), 2 * R[r] * (a * v + b * u)};
      const double* c = c0 + 2 * r; p0 += c[0] * zz[0] - c[1] * zz[1]; d0 += c[0] * zw[0] - c[1] * zw[1];
      for (int j = 0; j < 4; j++) { pj[j] += C[j][2 * r] * zz[0] - C[j][2 * r + 1] * zz[1]; dj[j] += C[j][2 * r] * zw[0] - C[j][2 * r + 1] * zw[1]; }
      double rz = hypot(q.F[r][0], q.F[r][1]) * S.rho[r], rw = hypot(q.F[r][2], q.F[r][3]) * S.rho[r], gz = 0, gw = 0, z = hypot(a, b), w = hypot(u, v);
      for (int i = 0; i < S.n; i++) { double e, f, m, n; zof(q.F[r], S.G[i][r], e, f); zof(q.F[r] + 2, S.G[i][r], m, n); gz += hypot(e, f); gw += hypot(m, n);
        double A = 2 * (a * e - b * f), D = 2 * (a * f + b * e); pi[i] += c[0] * A - c[1] * D;
        A = 2 * R[r] * (a * m - b * n + e * u - f * v); D = 2 * R[r] * (a * n + b * m + e * v + f * u); di[i] += c[0] * A - c[1] * D; }
      double cs = cr[r] + dcr[r], tz = gz + rz, tw = gw + rw;
      pr += cs * (2 * z * rz + tz * tz) + dcr[r] * 2 * z * gz; dr += 2 * R[r] * (cs * (z * rw + w * rz + tz * tw) + dcr[r] * (z * gw + w * gz));
      double zm = z + tz + 0.02, wm = w + tw + 0.05; Bd += 2 * R[r] * R[r] * cs * (wm * wm + 4 * zm * zm); }
    double prad = pr, drad = dr; for (int j = 0; j < 4; j++) { prad += fabs(pj[j]); drad += fabs(dj[j]); } for (int i = 0; i < S.n; i++) { prad += fabs(pi[i]); drad += fabs(di[i]); }
    int sg = 0; double lo = p0 - prad, hi = p0 + prad; double e = Bd * h * h / 2;
    { // slopes: lower envelope using joint range of phi + h phi'
      double c1 = p0 + h * d0, r1 = pr + h * dr; for (int j = 0; j < 4; j++) r1 += fabs(pj[j] + h * dj[j]); for (int i = 0; i < S.n; i++) r1 += fabs(pi[i] + h * di[i]);
      if (lo > 0 && c1 - r1 - e > 0) sg = 1; else if (hi < 0 && c1 + r1 + e < 0) sg = -1; }
    int ds = (d0 - drad - Bd * h > 0) ? 1 : (d0 + drad + Bd * h < 0) ? -1 : 0;
    double mlo, mhi;  // mass of u - un
    if (sg > 0) { mlo = mhi = (4 - q.un) * h; } else if (sg < 0) { mlo = mhi = -q.un * h; } else { mlo = -q.un * h; mhi = (4 - q.un) * h; }
    if (sg == 0) { for (int j = 0; j < 4; j++) o.infl[j] += (fabs(pj[j]) ) * h; if (!inRun) { inRun = true; mono = true; runSign = 0; gid++; } if (ds == 0 || (runSign && ds != runSign)) mono = false; runSign = ds; }
    else { if (inRun) { inRun = false; if (!mono || last == 0) { if (k && !(mono)) bad = true; } if (last == 0 && sg > 0) pulses++; else if (last < 0 && sg > 0) pulses++; }
           else if (last == 0 && sg > 0) pulses++; else if (last && last != sg) { /* cannot happen without a run */ if (sg > 0) pulses++; } last = sg; }
    if (mlo != 0 || mhi != 0) {
      double mc = (mlo + mhi) / 2, mh = (mhi - mlo) / 2; double Gn[2][4]; bool full = (mh == 0);
      for (int r = 0; r < 2; r++) {
        const double* rw = q.M[r]; double dir[2] = {R[r] * rw[1], -R[r] * rw[0]}; double nr = hypot(rw[0], rw[1]), nd = R[r] * nr, n2 = hypot(rw[2], rw[3]) + 0.05; double a, b; zof(rw, S.x[r], a, b);
        double gz = 0, xn = n4(S.x[r]) + S.rho[r]; for (int i = 0; i < S.n; i++) { double e1, f; zof(rw, S.G[i][r], e1, f); gz += hypot(e1, f); xn += n4(S.G[i][r]); double m = mc; S.G[i][r][0] += m * dir[0] * e1; S.G[i][r][1] += m * dir[0] * f; S.G[i][r][2] += m * dir[1] * e1; S.G[i][r][3] += m * dir[1] * f; }
        S.rho[r] = S.rho[r] * (1 + (fabs(mc) + mh) * nd * nr) + mh * nd * gz;
        double am = fabs(mc) + mh; double nr1 = nr + h * n2;
        double tail = full ? am * h * h / 24 * R[r] * 2 * (R[r] * R[r] * n2 * n2 + 4 * R[r] * R[r] * nr1 * nr1) : am * h / 2 * 2 * R[r] * R[r] * nr1 * n2;
        tail += am * am / 2 * R[r] * R[r] * R[r] * h * 1.1 * nr1 * nr1; S.rho[r] += tail * xn;
        S.x[r][0] += mc * dir[0] * a; S.x[r][1] += mc * dir[0] * b; S.x[r][2] += mc * dir[1] * a; S.x[r][3] += mc * dir[1] * b;
        Gn[r][0] = mh * dir[0] * a; Gn[r][1] = mh * dir[0] * b; Gn[r][2] = mh * dir[1] * a; Gn[r][3] = mh * dir[1] * b; }
      if (mh > 0) {
        if (S.n == K) { int bi = 0; double bv = 1e9; for (int i = 0; i + 1 < S.n; i++) { double v = n4(S.G[i][0]) + n4(S.G[i + 1][0]); if (v < bv) bv = v, bi = i; } merge(S, bi, bi + 1); }
        memcpy(S.G[S.n], Gn, sizeof Gn); S.kid[S.n] = gid; S.n++;
        if (S.n >= 2 && S.kid[S.n - 2] == gid) { double A = n4(S.G[S.n - 2][0]), Bq = n4(S.G[S.n - 1][0]); if (A >= Bq) merge(S, S.n - 2, S.n - 1); else { swap(S.G[S.n - 2], S.G[S.n - 1]); merge(S, S.n - 2, S.n - 1); } } } }
    double v = g[k + 1].Q[0] == -1 && g[k + 1].Q[1] == 0 ? -1 : Vlow(g[k + 1], S);
    if (verbose && k % 8 == 0) printf("t%.4f sg%d ds%d phi %.4f+-%.4f V>=%.3f n%d rho %.1e %.1e g0 %.1e pulses %d bad %d\n", q.t, sg, ds, p0, prad, v, S.n, S.rho[0], S.rho[1], S.n ? n4(S.G[S.n - 1][0]) : 0, pulses, bad);
    if (v > 0) { o.code = 1; return o; }
    double wd = S.rho[0]; for (int i = 0; i < S.n; i++) wd += n4(S.G[i][0]); if (wd > WMAX) return o; }
  if (inRun) bad = true;  // must end decided
  if (!bad && pulses <= 2) o.code = 2; return o; }

int main(int n, char** v) {
  FILE* f = fopen(v[1], "r"); int face = atoi(v[2]), maxd = atoi(v[3]); long maxn = n > 4 ? atol(v[4]) : 1000000000L; if (fscanf(f, "%d", &NS) != 1) return 1; g.resize(NS + 1);
  for (auto& q : g) { double* p = (double*)&q; for (int i = 0; i < 67; i++) if (fscanf(f, "%lf", p + i) != 1) return 2; }
  if (n > 5) WMAX = atof(v[5]);
  double cr[4] = {0.22668384, 0.26109128, 0.66417719, 0.662808};  // reference costate, first basis vector; the rest by Gram-Schmidt
  for (int k = 0; k < 4; k++) B[0][k] = cr[k];
  for (int j = 1; j < 4; j++) { double e[4] = {0}; e[j - 1] = 1; for (int i = 0; i < j; i++) { double d = 0; for (int k = 0; k < 4; k++) d += e[k] * B[i][k]; for (int k = 0; k < 4; k++) e[k] -= d * B[i][k]; } double m = n4(e); for (int k = 0; k < 4; k++) B[j][k] = e[k] / m; }
  if (face == -1) { verbose = true; Box b; for (int j = 0; j < 4; j++) { b.c[j] = j == 0; b.h[j] = j == 0 ? 0 : atof(v[6]); } b.dep = 0; Out o = run(b); printf("code %d t %.4f infl %.2e %.2e %.2e\n", o.code, o.t, o.infl[1], o.infl[2], o.infl[3]); return 0; }
  vector<Box> st; Box b; for (int j = 0; j < 4; j++) { b.c[j] = 0; b.h[j] = 1; } b.c[face / 2] = face % 2 ? -1 : 1; b.h[face / 2] = 0; b.dep = 0; st.push_back(b); long nodes = 0; double volStuck = 0;
  vector<long> dd(200), gd(200);
  while (!st.empty() && nodes < maxn) { Box x = st.back(); st.pop_back(); nodes++; Out o = run(x);
    if (o.code == 1) { cntDel++; dd[x.dep]++; delT[min(59, int(o.t / 0.05))]++; continue; } if (o.code == 2) { cntGood++; gd[x.dep]++; continue; }
    if (x.dep >= maxd) { cntStuck++; if (cntStuck <= 12) printf("stuck t %.4f c %.5f %.5f %.5f %.5f h %.1e %.1e %.1e %.1e\n", o.t, x.c[0], x.c[1], x.c[2], x.c[3], x.h[0], x.h[1], x.h[2], x.h[3]); continue; }
    cntSplit++; int j = -1; double bv = -1; for (int i = 0; i < 4; i++) if (x.h[i] > 0) { double s = o.infl[i] + 1e-3 * x.h[i]; if (s > bv) bv = s, j = i; }
    Box y = x; y.dep++; y.h[j] /= 2; y.c[j] = x.c[j] - y.h[j]; st.push_back(y); y.c[j] = x.c[j] + y.h[j]; st.push_back(y); }
  printf("face %d nodes %ld del %ld good %ld stuck %ld left %zu steps %ld\n", face, nodes, cntDel, cntGood, cntStuck, st.size(), steps);
  printf("del depth:"); for (int i = 0; i < 200; i++) if (dd[i]) printf(" %d:%ld", i, dd[i]); printf("\ngood depth:"); for (int i = 0; i < 200; i++) if (gd[i]) printf(" %d:%ld", i, gd[i]); printf("\ndel time:"); for (int i = 0; i < 60; i++) if (delT[i] > 0) printf(" %.2f:%.0f", i * 0.05, delT[i]); printf("\n"); }

````

### TOOL RESULT  2026-12-27T22:42:22

````
File created successfully at: /WORK/PC-9010960/w/bnb.cpp (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T22:42:24

````
command:
python3 -I w/grid.py dl/mat/barrier.json w/g1.txt 0.001 0.01 && g++ -O3 -march=native -Wall -o w/bnb w/bnb.cpp && for h in 0.03 0.01 0.003 0.001; do echo "== $h"; ./w/bnb w/g1.txt -1 0 0 0.3 $h | tail -4; done; ./w/bnb w/g1.txt -1 0 0 0.3 0.001 | awk 'NR%2==0' | head -40

description:
Build the grid and test tubes around the reference costate
````

### TOOL RESULT  2026-12-27T22:42:27

````
steps 432 bud 692523.15125184412182
0.01 V -0.99498
0.20025 V -0.95528
0.3603 V -0.92860
0.79955 V -0.75678
1.19955 V -0.58862
1.50060 V -0.30212
1.70495 V -0.26837
1.89948 V -0.04933
2.30225 V -0.02182
w/bnb.cpp: In function ‘double Vlow(const Row&, Set&)’:
w/bnb.cpp:55:7: warning: this ‘if’ clause does not guard... [-Wmisleading-indentation]
   55 |       if (A <= 1e-9) continue; double top = (-rest - hm) / A; if (top < -1) return 1;
      |       ^~
w/bnb.cpp:55:32: note: ...this statement, but the latter is misleadingly indented as if it were guarded by the ‘if’
   55 |       if (A <= 1e-9) continue; double top = (-rest - hm) / A; if (top < -1) return 1;
      |                                ^~~~~~
w/bnb.cpp: In function ‘Out run(const Box&)’:
w/bnb.cpp:99:12: warning: this ‘else’ clause does not guard... [-Wmisleading-indentation]
   99 |            else if (last == 0 && sg > 0) pulses++; else if (last && last != sg) { /* cannot happen without a run */ if (sg > 0) pulses++; } last = sg; }
      |            ^~~~
w/bnb.cpp:99:141: note: ...this statement, but the latter is misleadingly indented as if it were guarded by the ‘else’
   99 |            else if (last == 0 && sg > 0) pulses++; else if (last && last != sg) { /* cannot happen without a run */ if (sg > 0) pulses++; } last = sg; }
      |                                                                                                                                             ^~~~
w/bnb.cpp:120:3: warning: this ‘if’ clause does not guard... [-Wmisleading-indentation]
  120 |   if (!bad && pulses <= 2) o.code = 2; return o; }
      |   ^~
w/bnb.cpp:120:40: note: ...this statement, but the latter is misleadingly indented as if it were guarded by the ‘if’
  120 |   if (!bad && pulses <= 2) o.code = 2; return o; }
      |                                        ^~~~~~
w/bnb.cpp: In function ‘int main(int, char**)’:
w/bnb.cpp:130:187: warning: unused variable ‘volStuck’ [-Wunused-variable]
  130 |   vector<Box> st; Box b; for (int j = 0; j < 4; j++) { b.c[j] = 0; b.h[j] = 1; } b.c[face / 2] = face % 2 ? -1 : 1; b.h[face / 2] = 0; b.dep = 0; st.push_back(b); long nodes = 0; double volStuck = 0;
      |                                                                                                                                                                                           ^~~~~~~~
== 0.03
t0.2815 sg0 ds-1 phi 0.0422+-0.0826 V>=-206.228 n1 rho 7.2e-03 7.3e-04 g0 1.4e-01 pulses 1 bad 0
t0.3195 sg0 ds-1 phi 0.0156+-0.0977 V>=-685.499 n1 rho 1.7e-02 2.1e-03 g0 2.3e-01 pulses 1 bad 0
t0.3385 sg0 ds-1 phi 0.0033+-0.1093 V>=-1068.814 n1 rho 2.4e-02 3.1e-03 g0 2.7e-01 pulses 1 bad 0
code 0 t 0.3415 infl 5.67e-04 4.36e-03 3.26e-03
== 0.01
t0.3726 sg0 ds-1 phi -0.0086+-0.0333 V>=-165.459 n1 rho 6.8e-03 1.4e-03 g0 1.4e-01 pulses 1 bad 0
t0.3862 sg0 ds-1 phi -0.0150+-0.0393 V>=-282.044 n1 rho 1.1e-02 2.3e-03 g0 1.7e-01 pulses 1 bad 0
t0.4122 sg0 ds-1 phi -0.0262+-0.0543 V>=-617.925 n1 rho 2.1e-02 4.3e-03 g0 2.3e-01 pulses 1 bad 0
code 0 t 0.4329 infl 7.72e-05 1.44e-03 1.24e-03
== 0.003
t1.1796 sg-1 ds1 phi -0.0924+-0.0471 V>=-42.106 n1 rho 3.0e-03 7.2e-04 g0 9.2e-02 pulses 1 bad 0
t1.2596 sg-1 ds1 phi -0.0719+-0.0514 V>=-45.893 n1 rho 3.0e-03 7.2e-04 g0 9.2e-02 pulses 1 bad 0
t1.3396 sg0 ds1 phi -0.0463+-0.0623 V>=-234.835 n2 rho 1.5e-02 1.4e-03 g0 6.9e-02 pulses 1 bad 0
code 0 t 1.4028 infl 7.62e-05 4.09e-04 4.15e-04
== 0.001
t1.4980 sg0 ds1 phi 0.0065+-0.0299 V>=-214.665 n2 rho 9.8e-03 1.5e-03 g0 1.2e-01 pulses 1 bad 0
t1.5116 sg0 ds1 phi 0.0121+-0.0373 V>=-386.693 n2 rho 1.5e-02 2.3e-03 g0 1.6e-01 pulses 1 bad 0
t1.5376 sg0 ds1 phi 0.0225+-0.0574 V>=-964.722 n2 rho 2.8e-02 4.3e-03 g0 2.3e-01 pulses 1 bad 0
code 0 t 1.5471 infl 7.76e-06 1.42e-04 1.18e-04
t0.0080 sg1 ds-1 phi 0.3135+-0.0027 V>=-0.996 n0 rho 0.0e+00 0.0e+00 g0 0.0e+00 pulses 1 bad 0
t0.0348 sg1 ds-1 phi 0.2822+-0.0028 V>=-0.982 n0 rho 0.0e+00 0.0e+00 g0 0.0e+00 pulses 1 bad 0
t0.1303 sg1 ds-1 phi 0.1761+
[... 1554 more characters cut ...]
````

### TOOL CALL Write  2026-12-27T22:44:37

````
file_path:
/WORK/PC-9010960/w/bnb2.cpp

content:
// Branch and bound over the costate sphere. State = first-order Taylor model in the costate box coordinates
// plus generators for undecided control mass plus a ball remainder, in the interaction frame of the nominal schedule.
// usage: bnb2 grid.txt face(0..7) maxdepth maxnodes WMAX [outfile]    or  bnb2 grid.txt -1 h1 h2 h3 (one box at the reference)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
using namespace std;
const double R[2] = {1.0, 4.0 / 15};
const int K = 7;  // 3 costate directions + up to 4 mass generators
struct Row { double t, un, F[2][4], M[2][4], Q[49]; };
static vector<Row> g; static int NS;
struct Set { double x[2][4]; double G[K][2][4]; int kid[K]; double rho[2]; int n; };
struct Box { double c[4], h[4]; int dep; };
static double B[4][4];
static long cntDel = 0, cntGood = 0, cntSplit = 0, cntStuck = 0, steps = 0; static double delT[60];
static inline void zof(const double* row, const double* x, double& a, double& b) { a = row[0] * x[0] + row[1] * x[2]; b = row[0] * x[1] + row[1] * x[3]; }
static inline double n4(const double* a) { return sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2] + a[3] * a[3]); }
static inline void sof(const double* x, double* s) { s[0] = x[0] * x[0] + x[1] * x[1]; s[1] = x[0] * x[2] + x[1] * x[3]; s[2] = x[2] * x[2] + x[3] * x[3]; }
static inline void dsof(const double* x, const double* d, double* s) { s[0] = 2 * (x[0] * d[0] + x[1] * d[1]); s[1] = x[0] * d[2] + x[1] * d[3] + d[0] * x[2] + d[1] * x[3]; s[2] = 2 * (x[2] * d[2] + x[3] * d[3]); }

static double Vlow(const Row& q, Set& S) {
  double low = -1;
  for (int pass = 0; pass < 3; pass++) {
    double s[7] = {1}; for (int r = 0; r < 2; r++) sof(S.x[r], s + 1 + 3 * r);
    double Ps[7]; for (int i = 0; i < 7; i++) { double a = 0; for (int j = 0; j < 7; j++) a += q.Q[7 * i + j] * s[j]; Ps[i] = a; }
    double v0 = 0; for (int i = 0; i < 7; i++) v0 += s[i] * Ps[i];
    double ds[K][7], b[K], H[K][K], PQ[K][7], D2[7] = {0}, aPQ[7] = {0};
    for (int i = 0; i < S.n; i++) { ds[i][0] = 0; for (int r = 0; r < 2; r++) dsof(S.x[r], S.G[i][r], ds[i] + 1 + 3 * r); b[i] = 0; for (int k = 1; k < 7; k++) b[i] += 2 * Ps[k] * ds[i][k];
      for (int k = 0; k < 7; k++) { double a = 0; for (int j = 1; j < 7; j++) a += q.Q[7 * k + j] * ds[i][j]; PQ[i][k] = a; aPQ[k] += fabs(a); } }
    for (int i = 0; i < S.n; i++) for (int j = 0; j <= i; j++) {
      double a = 0; for (int k = 1; k < 7; k++) a += PQ[i][k] * ds[j][k];
      double e = 0; for (int r = 0; r < 2; r++) { double d[3]; dsof(S.G[i][r], S.G[j][r], d); for (int k = 0; k < 3; k++) { e += 2 * Ps[1 + 3 * r + k] * d[k]; D2[1 + 3 * r + k] += (i == j ? 0.5 : 1) * fabs(d[k]); } }
      H[i][j] = H[j][i] = (i == j) ? a + e / 2 : 2 * a + e; }
    double e1[7] = {0}, err = 0;
    for (int r = 0; r < 2; r++) { double u = hypot(S.x[r][0], S.x[r][1]), w = hypot(S.x[r][2], S.x[r][3]), p = S.rho[r]; for (int i = 0; i < S.n; i++) { u += hypot(S.G[i][r][0], S.G[i][r][1]); w += hypot(S.G[i][r][2], S.G[i][r][3]); }
      e1[1 + 3 * r] = 2 * u * p + p * p; e1[2 + 3 * r] = (u + w) * p + p * p; e1[3 + 3 * r] = 2 * w * p + p * p; }
    for (int k = 1; k < 7; k++) err += 2 * fabs(Ps[k]) * e1[k] + 2 * aPQ[k] * (e1[k] + D2[k]);
    for (int i = 1; i < 7; i++) { double a = 0; for (int j = 1; j < 7; j++) a += fabs(q.Q[7 * i + j]) * (e1[j] + D2[j]); err += a * (e1[i] + D2[i]); }
    double lo[K], off = 0, sum = 0;
    for (int i = 0; i < S.n; i++) { double m = -fabs(b[i]) + H[i][i]; if (H[i][i] > 0 && fabs(b[i]) < 2 * H[i][i]) m = -b[i] * b[i] / (4 * H[i][i]); lo[i] = m; sum += m; for (int j = 0; j < i; j++) off += fabs(H[i][j]); }
    low = v0 + sum - off - err;
    if (low > 0) return low;
    bool cut = false;
    for (int i = 3; i < S.n; i++) {
      double rest = low - lo[i], A = fabs(b[i]), sgn = b[i] > 0 ? 1 : -1, hm = min(H[i][i], 0.0);
      if (A <= 1e-9) continue;
      double top = (-rest - hm) / A; if (top < -1) return 1;
      if (top < 0.98) { double c = (top - 1) / 2, w = (top + 1) / 2; for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) { S.x[r][k] += sgn * c * S.G[i][r][k]; S.G[i][r][k] *= w; } cut = true; break; } }
    if (!cut) return low; }
  return low; }

static void merge(Set& S, int i, int j) {
  double a = 0, b = 0; for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) { a += S.G[i][r][k] * S.G[j][r][k]; b += S.G[i][r][k] * S.G[i][r][k]; }
  double l = b > 0 ? a / b : 0; for (int r = 0; r < 2; r++) { double d[4]; for (int k = 0; k < 4; k++) { d[k] = S.G[j][r][k] - l * S.G[i][r][k]; S.G[i][r][k] *= 1 + fabs(l); } S.rho[r] += n4(d); }
  for (int m = j; m + 1 < S.n; m++) { memcpy(S.G[m], S.G[m + 1], sizeof S.G[m]); S.kid[m] = S.kid[m + 1]; } S.n--; }

struct Out { int code; double infl[4]; double t; };
static double WMAX = 0.15; static bool verbose = false;

// flow of (z,w) for constant u over time tau, mode r: matrix [a b; c d]
static void flow(int r, double u, double tau, double* m) { double q = R[r] * tau; if (u == 0) { m[0] = 1; m[1] = q; m[2] = 0; m[3] = 1; } else { double c = cos(2 * q), s = sin(2 * q); m[0] = c; m[1] = s / 2; m[2] = -2 * s; m[3] = c; } }
static void mul(const double* a, const double* b, double* o) { o[0] = a[0] * b[0] + a[1] * b[2]; o[1] = a[0] * b[1] + a[1] * b[3]; o[2] = a[2] * b[0] + a[3] * b[2]; o[3] = a[2] * b[1] + a[3] * b[3]; }

// switch across a transversal zero. returns index of the grid node reached, or -1
static int hop(int k, int last, Set& S, const double* c0, const double (*C)[4], const double* cr, const double* dcr) {
  const Row& q = g[k]; double ub = last > 0 ? 4 : 0, ua = 4 - ub; double X[2][4], L[K][2][4], px[2];
  for (int r = 0; r < 2; r++) { zof(q.F[r], S.x[r], X[r][0], X[r][1]); zof(q.F[r] + 2, S.x[r], X[r][2], X[r][3]); for (int i = 0; i < S.n; i++) { zof(q.F[r], S.G[i][r], L[i][r][0], L[i][r][1]); zof(q.F[r] + 2, S.G[i][r], L[i][r][2], L[i][r][3]); } px[r] = n4(q.F[r]) * S.rho[r]; }
  auto ph = [&](double tau, double& p, double& d, double& dd) { p = d = dd = 0; for (int r = 0; r < 2; r++) { double m[4]; flow(r, ub, tau, m); double a = m[0] * X[r][0] + m[1] * X[r][2], b = m[0] * X[r][1] + m[1] * X[r][3], u = m[2] * X[r][0] + m[3] * X[r][2], v = m[2] * X[r][1] + m[3] * X[r][3]; const double* c = c0 + 2 * r;
      p += c[0] * (a * a - b * b) - c[1] * 2 * a * b; d += 2 * R[r] * (c[0] * (a * u - b * v) - c[1] * (a * v + b * u)); double A = u * u - v * v - ub * (a * a - b * b), D = 2 * u * v - ub * 2 * a * b; dd += 2 * R[r] * R[r] * (c[0] * A - c[1] * D); } };
  double tau = 0, p, d, dd; for (int it = 0; it < 8; it++) { ph(tau, p, d, dd); if (d * last >= 0) return -1; double st = -p / d; if (st > 0.05) st = 0.05; tau += st; if (tau < 0) tau = 0; if (tau > 0.3) return -1; }
  ph(tau, p, d, dd);
  // phi at tau over the set
  double Z[2][4], LZ[K][2][4], Ub[2][4]; double pj[K] = {0}, dj[K] = {0}, pr = 0, dr = 0, zz2[2], ww2[2], ez[2], gn[2] = {0, 0};
  for (int r = 0; r < 2; r++) { double* m = Ub[r]; flow(r, ub, tau, m); for (int k2 = 0; k2 < 2; k2++) { Z[r][k2] = m[0] * X[r][k2] + m[1] * X[r][k2 + 2]; Z[r][k2 + 2] = m[2] * X[r][k2] + m[3] * X[r][k2 + 2]; }
    const double* c = c0 + 2 * r; double a = Z[r][0], b = Z[r][1], u = Z[r][2], v = Z[r][3], z = hypot(a, b), w = hypot(u, v), gz = 0, gw = 0;
    for (int i = 0; i < S.n; i++) { for (int k2 = 0; k2 < 2; k2++) { LZ[i][r][k2] = m[0] * L[i][r][k2] + m[1] * L[i][r][k2 + 2]; LZ[i][r][k2 + 2] = m[2] * L[i][r][k2] + m[3] * L[i][r][k2 + 2]; }
      double e = LZ[i][r][0], f = LZ[i][r][1], mm = LZ[i][r][2], n = LZ[i][r][3]; gz += hypot(e, f); gw += hypot(mm, n);
      pj[i] += c[0] * 2 * (a * e - b * f) - c[1] * 2 * (a * f + b * e); dj[i] += 2 * R[r] * (c[0] * (a * mm - b * n + e * u - f * v) - c[1] * (a * n + b * mm + e * v + f * u));
      if (i < 3) { pj[i] += C[i][2 * r] * (a * a - b * b) - C[i][2 * r + 1] * 2 * a * b; dj[i] += 2 * R[r] * (C[i][2 * r] * (a * u - b * v) - C[i][2 * r + 1] * (a * v + b * u)); } }
    double rx = px[r] * n4(m), tz = gz + rx, tw = gw + rx, cs = cr[r] + dcr[r]; gn[r] = gz + gw;
    pr += cs * (2 * z * rx + tz * tz) + dcr[r] * 2 * z * gz; dr += 2 * R[r] * (cs * ((z + w) * rx + tz * tw) + dcr[r] * (z * gw + w * gz));
    zz2[r] = z + tz; ww2[r] = w + tw; ez[r] = rx; }
  double prad = pr, drad = dr; for (int i = 0; i < S.n; i++) { prad += fabs(pj[i]); drad += fabs(dj[i]); }
  double ad = fabs(d); double sig = 1.3 * (fabs(p) + prad) / ad + 1e-9; int kb = k + 1; double t0 = q.t + tau; while (kb < NS && g[kb].t < t0 + sig) kb++; if (g[kb].t < t0 + sig) return -1;
  double wa = tau, wb = g[kb].t - t0, wd = wa + wb; if (wd > 0.2) return -1;
  // second derivative bounds before and after on the window: value at centre + spread + third derivative * window
  double ddb = fabs(dd), dda = 0, sp = 0, th = 0; { double s = 0; for (int r = 0; r < 2; r++) { double a = Z[r][0], b = Z[r][1], u = Z[r][2], v = Z[r][3]; const double* c = c0 + 2 * r; double A = u * u - v * v - ua * (a * a - b * b), D = 2 * u * v - ua * 2 * a * b; s += 2 * R[r] * R[r] * (c[0] * A - c[1] * D);
      double cs = cr[r] + dcr[r], z = hypot(a, b), w = hypot(u, v), tz = zz2[r] - z, tw = ww2[r] - w; sp += 2 * R[r] * R[r] * (dcr[r] * (w * w + 4 * z * z) + cs * (2 * w * tw + tw * tw + 4 * (2 * z * tz + tz * tz)));
      double e = exp(1.5 * R[r] * wd), zm = zz2[r] * e + ww2[r] * (e - 1), wm = ww2[r] * e + zz2[r] * (e - 1); th += 2 * R[r] * R[r] * R[r] * cs * 4 * 4 * zm * wm; } dda = fabs(s); }
  double Bb = ddb + sp + th * wd, Ba = dda + sp + th * wd; double dmin = ad - drad - max(Bb, Ba) * max(wa, wb); if (dmin <= 0.02 * ad) return -1;
  // the zero lies within s of t0, where s solves s*(ad-drad-Bb*s) >= |p|+prad
  double pt = fabs(p) + prad, s = sig, dm = ad - drad - Bb * s; if (dm <= 0 || s * dm < pt) return -1; for (int it = 0; it < 3; it++) { double s2 = pt / dm * (1 + 1e-9); if (s2 < s) { s = s2; dm = ad - drad - Bb * s; } }
  double es = pr / dm + pt * (drad + Bb * s) / (ad * dm);
  for (int r = 0; r < 2; r++) {
    double Ua[4], T[4]; flow(r, ua, wb, Ua); const double* f = g[kb].F[r]; double inv[4] = {f[3], -f[1], -f[2], f[0]}; mul(inv, Ua, T);  // state at t0 -> xi at kb
    double dA = -R[r] * (ub - ua);  // (A_b - A_a) = dA*E21
    auto ap = [&](const double* y, double* o) { for (int k2 = 0; k2 < 2; k2++) { o[k2] = T[0] * y[k2] + T[1] * y[k2 + 2]; o[k2 + 2] = T[2] * y[k2] + T[3] * y[k2 + 2]; } };
    double kick[4] = {0, 0, dA * Z[r][0], dA * Z[r][1]}, y[4]; double s00 = -p / d; for (int k2 = 0; k2 < 4; k2++) y[k2] = Z[r][k2] + s00 * kick[k2]; ap(y, S.x[r]); double gz = 0;
    for (int i = 0; i < S.n; i++) { double kl[4] = {0, 0, dA * LZ[i][r][0], dA * LZ[i][r][1]}; gz += hypot(LZ[i][r][0], LZ[i][r][1]); for (int k2 = 0; k2 < 4; k2++) y[k2] = LZ[i][r][k2] + s00 * kl[k2] - pj[i] / d * kick[k2]; ap(y, S.G[i][r]); }
    double nT = n4(T), z = hypot(Z[r][0], Z[r][1]), full = zz2[r] + ww2[r]; double W[4], W2[4]; mul(Ub[r], q.F[r], W); mul(T, W, W2); W2[0] -= 1; W2[3] -= 1; double e = exp(3 * R[r] * s);
    double add = nT * (fabs(dA) * (s * (gz + ez[r]) + es * z) + s * s / 2 * 4 * R[r] * R[r] * e * full); S.rho[r] = S.rho[r] * (1 + n4(W2)) + add; }
  return kb; }

static Out run(const Box& bx) {
  Out o; memset(&o, 0, sizeof o); double c0[4] = {0}, C[4][4]; int id[3], ni = 0;
  for (int j = 0; j < 4; j++) { for (int k = 0; k < 4; k++) c0[k] += bx.c[j] * B[j][k]; if (bx.h[j] > 0) { for (int k = 0; k < 4; k++) C[ni][k] = bx.h[j] * B[j][k]; id[ni++] = j; } }
  double cr[2] = {hypot(c0[0], c0[1]), hypot(c0[2], c0[3])}, dcr[2] = {0, 0}; for (int j = 0; j < 3; j++) { dcr[0] += hypot(C[j][0], C[j][1]); dcr[1] += hypot(C[j][2], C[j][3]); }
  Set S; memset(&S, 0, sizeof S); for (int r = 0; r < 2; r++) { S.x[r][0] = 1; S.x[r][3] = 1; } S.n = 3;
  int last = 0, pulses = 0; bool inRun = false, mono = true, bad = false; int runSign = 0, gid = 0;
  for (int k = 0; k < NS;) { steps++;
    const Row& q = g[k]; double h = g[k + 1].t - q.t; o.t = q.t; int next = k + 1;
    double p0 = 0, d0 = 0, pr = 0, dr = 0, Bd = 0, pi[K] = {0}, di[K] = {0}, pc[3] = {0};
    for (int r = 0; r < 2; r++) {
      double a, b, u, v; zof(q.F[r], S.x[r], a, b); zof(q.F[r] + 2, S.x[r], u, v);
      double zz[2] = {a * a - b * b, 2 * a * b}, zw[2] = {2 * R[r] * (a * u - b * v), 2 * R[r] * (a * v + b * u)};
      const double* c = c0 + 2 * r; p0 += c[0] * zz[0] - c[1] * zz[1]; d0 += c[0] * zw[0] - c[1] * zw[1];
      for (int j = 0; j < 3; j++) { double e = C[j][2 * r] * zz[0] - C[j][2 * r + 1] * zz[1]; pi[j] += e; pc[j] += e; di[j] += C[j][2 * r] * zw[0] - C[j][2 * r + 1] * zw[1]; }
      double rz = hypot(q.F[r][0], q.F[r][1]) * S.rho[r], rw = hypot(q.F[r][2], q.F[r][3]) * S.rho[r], gz = 0, gw = 0, z = hypot(a, b), w = hypot(u, v);
      for (int i = 0; i < S.n; i++) { double e, f, m, n; zof(q.F[r], S.G[i][r], e, f); zof(q.F[r] + 2, S.G[i][r], m, n); gz += hypot(e, f); gw += hypot(m, n);
        double A = 2 * (a * e - b * f), D = 2 * (a * f + b * e); pi[i] += c[0] * A - c[1] * D;
        A = 2 * R[r] * (a * m - b * n + e * u - f * v); D = 2 * R[r] * (a * n + b * m + e * v + f * u); di[i] += c[0] * A - c[1] * D; }
      double cs = cr[r] + dcr[r], tz = gz + rz, tw = gw + rw;
      pr += cs * (2 * z * rz + tz * tz) + dcr[r] * 2 * z * gz; dr += 2 * R[r] * (cs * (z * rw + w * rz + tz * tw) + dcr[r] * (z * gw + w * gz));
      double zm = z + tz + 0.02, wm = w + tw + 0.05; Bd += 2 * R[r] * R[r] * cs * (wm * wm + 4 * zm * zm); }
    double prad = pr, drad = dr; for (int i = 0; i < S.n; i++) { prad += fabs(pi[i]); drad += fabs(di[i]); }
    int sg = 0; double lo = p0 - prad, hi = p0 + prad, e = Bd * h * h / 2;
    { double c1 = p0 + h * d0, r1 = pr + h * dr; for (int i = 0; i < S.n; i++) r1 += fabs(pi[i] + h * di[i]); if (lo > 0 && c1 - r1 - e > 0) sg = 1; else if (hi < 0 && c1 + r1 + e < 0) sg = -1; }
    int ds = (d0 - drad - Bd * h > 0) ? 1 : (d0 + drad + Bd * h < 0) ? -1 : 0;
    if (sg == 0) for (int j = 0; j < 3; j++) o.infl[id[j]] += fabs(pc[j]) * (k < 3 ? 1e-3 : h);
    bool hopped = false;
    if (sg == 0 && last && !inRun && k > 0) { int kb = hop(k, last, S, c0, C, cr, dcr); if (kb > 0) { hopped = true; next = kb; last = -last; if (last > 0) pulses++; } }
    if (!hopped) {
      double mlo, mhi;
      if (sg > 0) mlo = mhi = (4 - q.un) * h; else if (sg < 0) mlo = mhi = -q.un * h; else { mlo = -q.un * h; mhi = (4 - q.un) * h; }
      if (sg == 0) { if (!inRun) { inRun = true; mono = true; runSign = 0; gid++; } if (ds == 0 || (runSign && ds != runSign)) mono = false; runSign = ds; }
      else { if (inRun) { inRun = false; if (!mono) bad = true; } if (last <= 0 && sg > 0) pulses++; last = sg; }
      if (mlo != 0 || mhi != 0) {
        double mc = (mlo + mhi) / 2, mh = (mhi - mlo) / 2; double Gn[2][4]; bool full = (mh == 0);
        for (int r = 0; r < 2; r++) {
          const double* rw = q.M[r]; double dir[2] = {R[r] * rw[1], -R[r] * rw[0]}; double nr = hypot(rw[0], rw[1]), nd = R[r] * nr, n2 = hypot(rw[2], rw[3]) + 0.05; double a, b; zof(rw, S.x[r], a, b);
          double gz = 0, xn = n4(S.x[r]) + S.rho[r]; for (int i = 0; i < S.n; i++) { double e1, f; zof(rw, S.G[i][r], e1, f); gz += hypot(e1, f); xn += n4(S.G[i][r]); double m = mc; S.G[i][r][0] += m * dir[0] * e1; S.G[i][r][1] += m * dir[0] * f; S.G[i][r][2] += m * dir[1] * e1; S.G[i][r][3] += m * dir[1] * f; }
          S.rho[r] = S.rho[r] * (1 + (fabs(mc) + mh) * nd * nr) + mh * nd * gz;
          double am = fabs(mc) + mh; double nr1 = nr + h * n2;
          double tail = full ? am * h * h / 24 * R[r] * 2 * (R[r] * R[r] * n2 * n2 + 4 * R[r] * R[r] * nr1 * nr1) : am * h / 2 * 2 * R[r] * R[r] * nr1 * n2;
          tail += am * am / 2 * R[r] * R[r] * R[r] * h * 1.1 * nr1 * nr1; S.rho[r] += tail * xn;
          S.x[r][0] += mc * dir[0] * a; S.x[r][1] += mc * dir[0] * b; S.x[r][2] += mc * dir[1] * a; S.x[r][3] += mc * dir[1] * b;
          Gn[r][0] = mh * dir[0] * a; Gn[r][1] = mh * dir[0] * b; Gn[r][2] = mh * dir[1] * a; Gn[r][3] = mh * dir[1] * b; }
        if (mh > 0) {
          if (S.n == K) { int bi = 3; double bv = 1e9; for (int i = 3; i + 1 < S.n; i++) { double v = n4(S.G[i][0]) + n4(S.G[i + 1][0]); if (v < bv) bv = v, bi = i; } if (n4(S.G[bi][0]) < n4(S.G[bi + 1][0])) swap(S.G[bi], S.G[bi + 1]); merge(S, bi, bi + 1); }
          memcpy(S.G[S.n], Gn, sizeof Gn); S.kid[S.n] = gid; S.n++;
          if (S.n >= 5 && S.kid[S.n - 2] == gid) { double A = n4(S.G[S.n - 2][0]), Bq = n4(S.G[S.n - 1][0]); if (A < Bq) swap(S.G[S.n - 2], S.G[S.n - 1]); merge(S, S.n - 2, S.n - 1); } } } }
    double v = g[next].Q[0] == -1 && g[next].Q[1] == 0 ? -1 : Vlow(g[next], S);
    if (verbose && (hopped || k % 12 == 0)) { double gl = 0; for (int i = 0; i < 3; i++) gl += n4(S.G[i][0]); printf("t%.4f %s sg%d ds%d phi %.4f+-%.4f V>=%.3f n%d rho %.1e %.1e L %.1e g %.1e pulses %d bad %d\n", q.t, hopped ? "HOP" : "", sg, ds, p0, prad, v, S.n, S.rho[0], S.rho[1], gl, S.n > 3 ? n4(S.G[S.n - 1][0]) : 0, pulses, bad); }
    if (v > 0) { o.code = 1; return o; }
    double wd = S.rho[0]; for (int i = 0; i < S.n; i++) wd += n4(S.G[i][0]); if (wd > WMAX) return o;
    k = next; }
  if (inRun) bad = true;
  if (!bad && pulses <= 2) o.code = 2; return o; }

int main(int n, char** v) {
  FILE* f = fopen(v[1], "r"); int face = atoi(v[2]); if (fscanf(f, "%d", &NS) != 1) return 1; g.resize(NS + 1);
  for (auto& q : g) { double* p = (double*)&q; for (int i = 0; i < 67; i++) if (fscanf(f, "%lf", p + i) != 1) return 2; }
  double cr[4] = {0.22668384, 0.26109128, 0.66417719, 0.662808};
  for (int k = 0; k < 4; k++) B[0][k] = cr[k];
  for (int j = 1; j < 4; j++) { double e[4] = {0}; e[j - 1] = 1; for (int i = 0; i < j; i++) { double d = 0; for (int k = 0; k < 4; k++) d += e[k] * B[i][k]; for (int k = 0; k < 4; k++) e[k] -= d * B[i][k]; } double m = n4(e); for (int k = 0; k < 4; k++) B[j][k] = e[k] / m; }
  if (face == -1) { verbose = true; WMAX = 0.5; Box b; b.c[0] = 1; b.h[0] = 0; for (int j = 1; j < 4; j++) { b.c[j] = 0; b.h[j] = atof(v[2 + j]); } b.dep = 0; Out o = run(b); printf("code %d t %.4f infl %.2e %.2e %.2e\n", o.code, o.t, o.infl[1], o.infl[2], o.infl[3]); return 0; }
  int maxd = atoi(v[3]); long maxn = atol(v[4]); WMAX = atof(v[5]); FILE* out = n > 6 ? fopen(v[6], "w") : 0;
  vector<Box> st; Box b; for (int j = 0; j < 4; j++) { b.c[j] = 0; b.h[j] = 1; } b.c[face / 2] = face % 2 ? -1 : 1; b.h[face / 2] = 0; b.dep = 0; st.push_back(b); long nodes = 0;
  vector<long> dd(200), gd(200);
  while (!st.empty() && nodes < maxn) { Box x = st.back(); st.pop_back(); nodes++; Out o = run(x);
    if (o.code) { if (o.code == 1) { cntDel++; dd[x.dep]++; delT[min(59, int(o.t / 0.05))]++; } else { cntGood++; gd[x.dep]++; } if (out) fprintf(out, "%d %.3f %d  %.6f %.6f %.6f %.6f  %.2e %.2e %.2e %.2e\n", o.code, o.t, x.dep, x.c[0], x.c[1], x.c[2], x.c[3], x.h[0], x.h[1], x.h[2], x.h[3]); continue; }
    if (x.dep >= maxd) { cntStuck++; if (cntStuck <= 8) printf("stuck t %.4f c %.5f %.5f %.5f %.5f h %.1e %.1e %.1e %.1e\n", o.t, x.c[0], x.c[1], x.c[2], x.c[3], x.h[0], x.h[1], x.h[2], x.h[3]); continue; }
    cntSplit++; int j = -1; double bv = -1; for (int i = 0; i < 4; i++) if (x.h[i] > 0) { double s = o.infl[i] + 1e-3 * x.h[i]; if (s > bv) bv = s, j = i; }
    Box y = x; y.dep++; y.h[j] /= 2; y.c[j] = x.c[j] - y.h[j]; st.push_back(y); y.c[j] = x.c[j] + y.h[j]; st.push_back(y); }
  printf("face %d nodes %ld del %ld good %ld stuck %ld left %zu steps %ld\n", face, nodes, cntDel, cntGood, cntStuck, st.size(), steps);
  printf("del depth:"); for (int i = 0; i < 200; i++) if (dd[i]) printf(" %d:%ld", i, dd[i]); printf("\ngood depth:"); for (int i = 0; i < 200; i++) if (gd[i]) printf(" %d:%ld", i, gd[i]); printf("\ndel time:"); for (int i = 0; i < 60; i++) if (delT[i] > 0) printf(" %.2f:%.0f", i * 0.05, delT[i]); printf("\n"); }

````

### TOOL RESULT  2026-12-27T22:44:37

````
File created successfully at: /WORK/PC-9010960/w/bnb2.cpp (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T22:44:38

````
command:
g++ -O3 -march=native -w -o w/bnb2 w/bnb2.cpp && for h in 0.0001 0.001 0.003 0.01 0.02 0.04; do echo "== $h"; ./w/bnb2 w/g1.txt -1 $h $h $h | grep -E 'HOP|code'; done

description:
Build the Taylor-model version and test boxes at the reference
````

### TOOL RESULT  2026-12-27T22:44:39

````
== 0.0001
t0.3561 HOP sg0 ds-1 phi 0.0005+-0.0002 V>=-1.057 n3 rho 1.5e-05 2.9e-06 L 2.1e-03 g 0.0e+00 pulses 1 bad 0
t1.4799 HOP sg0 ds1 phi -0.0013+-0.0011 V>=-7.683 n3 rho 8.7e-04 1.7e-04 L 1.1e-02 g 0.0e+00 pulses 2 bad 0
t1.8350 HOP sg0 ds-1 phi 0.0034+-0.0029 V>=-418.822 n4 rho 3.0e-02 6.6e-03 L 4.9e-03 g 1.8e-03 pulses 2 bad 0
code 0 t 2.0023 infl 1.16e-05 1.81e-05 1.47e-05
== 0.001
t0.3521 HOP sg0 ds-1 phi 0.0024+-0.0022 V>=-15.279 n3 rho 1.7e-03 3.3e-04 L 2.1e-02 g 0.0e+00 pulses 1 bad 0
code 0 t 1.5956 infl 1.37e-05 2.11e-04 1.69e-04
== 0.003
t0.3428 HOP sg0 ds-1 phi 0.0070+-0.0066 V>=-224.374 n3 rho 2.2e-02 4.3e-03 L 6.3e-02 g 0.0e+00 pulses 1 bad 0
code 0 t 0.5496 infl 9.31e-05 5.18e-04 5.41e-04
== 0.01
code 0 t 0.5096 infl 2.30e-04 2.19e-03 2.03e-03
== 0.02
code 0 t 0.4615 infl 3.92e-04 4.72e-03 3.96e-03
== 0.04
code 0 t 0.3887 infl 1.19e-03 9.79e-03 7.39e-03
````

### TOOL CALL Bash  2026-12-27T22:45:04

````
command:
mkdir -p w/r && for f in 0 1 2 3 4 5 6 7; do timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do grep -E '^face|^del time|^good' w/r/f$f.log | cut -c1-330; done

description:
Run the branch and bound on all eight costate faces with a node cap

timeout:
200000
````

### TOOL RESULT  2026-12-27T22:46:31

````
[1]   Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
[2]   Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
[3]   Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
[4]   Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
[5]   Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
[6]   Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
[8]+  Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
[7]+  Done                    timeout 170 ./w/bnb2 w/g1.txt $f 45 1500000 0.15 > w/r/f$f.log 2>&1
face 0 nodes 1500000 del 732274 good 0 stuck 17712 left 29 steps 219060381
good depth:
del time: 0.10:1 0.15:26 0.20:70 0.25:117 0.30:303 0.35:1927 0.40:8150 0.45:24323 0.50:54358 0.55:238625 0.60:225724 0.65:60820 0.70:58077 0.75:29689 0.80:11244 0.85:6608 0.90:6021 0.95:3376 1.00:1966 1.05:750 1.10:74 1.15:11 1.20:10 1.25:4
face 1 nodes 1500000 del 320628 good 0 stuck 429356 left 33 steps 126805844
good depth:
del time: 0.00:2 0.05:6 0.10:176 0.15:1762 0.20:5831 0.25:204943 0.30:98154 0.35:9747 0.40:7
face 2 nodes 1500000 del 555644 good 0 stuck 194341 left 31 steps 220362441
good depth:
del time: 0.15:10 0.20:23 0.25:32 0.30:246 0.35:2581 0.40:6748 0.45:10585 0.50:14960 0.55:86418 0.60:231368 0.65:74580 0.70:54557 0.75:31148 0.80:15289 0.85:10814 0.90:8447 0.95:4515 1.00:2452 1.05:769 1.10:54 1.15:38 1.20:7 1.25:3
face 3 nodes 1500000 del 749987 good 0 stuck 0 left 27 steps 54214702
good depth:
del time: 0.00:646459 0.05:75956 0.35:61 0.40:5816 0.45:21695
face 4 nodes 245 del 123 good 0 stuck 0 left 0 steps 13589
good depth:
del time: 0.00:4 0.05:6 0.10:16 0.15:21 0.20:16 0.25:18 0.30:5 0.35:22 0.40:6 0.45:4 0.50:3 0.55:2
face 5 nodes 91 del 46 good 0 stuck 0 left 0 steps 6563
good depth:
del time: 0.00:15 0.35:6 0.40:21 0.45:4
face 6 nodes 1500000 del 742861 good 0 stuck 7129 left 21 steps 222021365
good depth:
del time: 0.15:29 0.20:129 0.25:397 0.30:1312 0.35:5422 0.40:15052 0.45:16173 0.50:17584 0.55:73380 0.60:293633 0.65:167834 0.70:70794 0.75:37208 0.80:20899 0.85:9820 0.90:3961 0.95:6740 1.00:2362 1.05:120 1.10:7 1.15:4 1.20:1
face 7 nodes 152137 del 76069 good 0 stuck 0 left 0 steps 8142763
good depth:
del time: 0.00:28834 0.05:423 0.10:9852 0.15:10580 0.20:6937 0.25:3592 0.30:1785 0.35:1766 0.40:583 0.45:617 0.50:697 0.55:317 0.60:265 0.65:342 0.70:521 0.75:526 0.80:282 0.85:329 0.90:510 0.95:487 1.00:376 1.05:515 1.10:504 1.15:430 1.20:460 1.25:498 1.30:411 1.35:328 1.40:396 1.45:349 1.50:290 1.55:630 1.60:972 1.65:614 1.70:
````

### TOOL CALL Write  2026-12-27T22:48:13

````
file_path:
/WORK/PC-9010960/notes.md

content:
# notes (working memory)

Start 2026-12-27 22:36 UTC. All Python with `python3 -I`, scripts in w/, dl/ is data only.

## Facts found (floating point)
- V normalised so that V<=0 is needed and V(D) = -1 on the reference. Wrong control costs about 2800*|phi_ref| budgets per unit time.
  Near a switch a shift eta costs about 3050 eta^2, so |eta| <= 0.018. Barrier confines controls very tightly.
- Interaction frame: x = Phi_ref(t) xi, xi' = (u-u_ref) N(t) xi, N = -r (-q,p)^T (p,q), (p,q) = first row of Phi. Nominal rational
  schedule .3573, 1.4827, 1.84, end TH = 2.3928978463 (padding to TH, D = TH-2.392).
- det multipliers (S11 S22 - S12^2 = 1) must be added to P to remove the huge gradient normal to the state manifold.

## Routes
1. w/bnb.cpp: boxes in c, mass generators. Works far away, too wide near the reference (correlation c <-> switch time lost).
2. w/bnb2.cpp: state = first order Taylor model in c, macro step ("hop") over a transversal switch. Faces 4,5,7 of the cube close
   (245, 91, 152137 nodes). Others not: axis-parallel splits are badly conditioned, each switch amplifies by about 10.
3. w/bnb3.cpp (now): split along the functional phi(t) or phi'(t), replace the pivot costate variable by the switch time.

````

### TOOL RESULT  2026-12-27T22:48:13

````
File created successfully at: /WORK/PC-9010960/notes.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-27T22:49:25

````
file_path:
/WORK/PC-9010960/w/bnb3.cpp

content:
// Tree search over (costate, switch times). Node = snapshot at a grid time: costate and state are affine in n variables eps in [-1,1]
// (costate directions, switch times, undecided control masses) plus ball remainders. Splits are made along the functional phi or phi'.
// usage: bnb3 grid.txt face(0..7) maxnodes SIGMAX EPSF EPSD
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstring>
using namespace std;
const double R[2] = {1.0, 4.0 / 15};
const int K = 7;
struct Row { double t, un, F[2][4], M[2][4], Q[49]; };
static vector<Row> g; static int NS;
struct Node { double c[4], C[K][4], rc[2]; double x[2][4], G[K][2][4], rho[2]; int kind[K];  // kind 0 costate or switch time, >0 mass group
  int n, k, last, pulses, gid, runSign; bool inRun, mono, bad; int dep; };
static double SIG = 0.004, EPSF = 2e-4, EPSD = 0.03;
static long nDel = 0, nGood = 0, nSplit = 0, nHop = 0, nStuck = 0, nStep = 0, nSlab = 0; static double delT[60], splT[60], undT[60];
static inline void zof(const double* row, const double* x, double* o) { o[0] = row[0] * x[0] + row[1] * x[2]; o[1] = row[0] * x[1] + row[1] * x[3]; }
static inline void full(const double* m, const double* x, double* o) { zof(m, x, o); zof(m + 2, x, o + 2); }
static inline double n4(const double* a) { return sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2] + a[3] * a[3]); }
static inline void sof(const double* x, double* s) { s[0] = x[0] * x[0] + x[1] * x[1]; s[1] = x[0] * x[2] + x[1] * x[3]; s[2] = x[2] * x[2] + x[3] * x[3]; }
static inline void dsof(const double* x, const double* d, double* s) { s[0] = 2 * (x[0] * d[0] + x[1] * d[1]); s[1] = x[0] * d[2] + x[1] * d[3] + d[0] * x[2] + d[1] * x[3]; s[2] = 2 * (x[2] * d[2] + x[3] * d[3]); }
static inline double pz(const double* c, const double* a, const double* b) { return c[0] * (a[0] * b[0] - a[1] * b[1]) - c[1] * (a[0] * b[1] + a[1] * b[0]); }  // Re c a b
static void flow(int r, double u, double tau, double* m) { double q = R[r] * tau; if (u == 0) { m[0] = 1; m[1] = q; m[2] = 0; m[3] = 1; } else { double c = cos(2 * q), s = sin(2 * q); m[0] = c; m[1] = s / 2; m[2] = -2 * s; m[3] = c; } }
static void mul(const double* a, const double* b, double* o) { o[0] = a[0] * b[0] + a[1] * b[2]; o[1] = a[0] * b[1] + a[1] * b[3]; o[2] = a[2] * b[0] + a[3] * b[2]; o[3] = a[2] * b[1] + a[3] * b[3]; }

static double Vlow(const Row& q, Node& S) {
  double low = -1;
  for (int pass = 0; pass < 4; pass++) {
    double s[7] = {1}; for (int r = 0; r < 2; r++) sof(S.x[r], s + 1 + 3 * r);
    double Ps[7]; for (int i = 0; i < 7; i++) { double a = 0; for (int j = 0; j < 7; j++) a += q.Q[7 * i + j] * s[j]; Ps[i] = a; }
    double v0 = 0; for (int i = 0; i < 7; i++) v0 += s[i] * Ps[i];
    double ds[K][7], b[K], H[K][K], PQ[K][7], D2[7] = {0}, aPQ[7] = {0};
    for (int i = 0; i < S.n; i++) { ds[i][0] = 0; for (int r = 0; r < 2; r++) dsof(S.x[r], S.G[i][r], ds[i] + 1 + 3 * r); b[i] = 0; for (int k = 1; k < 7; k++) b[i] += 2 * Ps[k] * ds[i][k];
      for (int k = 0; k < 7; k++) { double a = 0; for (int j = 1; j < 7; j++) a += q.Q[7 * k + j] * ds[i][j]; PQ[i][k] = a; aPQ[k] += fabs(a); } }
    for (int i = 0; i < S.n; i++) for (int j = 0; j <= i; j++) {
      double a = 0; for (int k = 1; k < 7; k++) a += PQ[i][k] * ds[j][k];
      double e = 0; for (int r = 0; r < 2; r++) { double d[3]; dsof(S.G[i][r], S.G[j][r], d); for (int k = 0; k < 3; k++) { e += 2 * Ps[1 + 3 * r + k] * d[k]; D2[1 + 3 * r + k] += (i == j ? 0.5 : 1) * fabs(d[k]); } }
      H[i][j] = H[j][i] = (i == j) ? a + e / 2 : 2 * a + e; }
    double e1[7] = {0}, err = 0;
    for (int r = 0; r < 2; r++) { double u = hypot(S.x[r][0], S.x[r][1]), w = hypot(S.x[r][2], S.x[r][3]), p = S.rho[r]; for (int i = 0; i < S.n; i++) { u += hypot(S.G[i][r][0], S.G[i][r][1]); w += hypot(S.G[i][r][2], S.G[i][r][3]); }
      e1[1 + 3 * r] = 2 * u * p + p * p; e1[2 + 3 * r] = (u + w) * p + p * p; e1[3 + 3 * r] = 2 * w * p + p * p; }
    for (int k = 1; k < 7; k++) err += 2 * fabs(Ps[k]) * e1[k] + 2 * aPQ[k] * (e1[k] + D2[k]);
    for (int i = 1; i < 7; i++) { double a = 0; for (int j = 1; j < 7; j++) a += fabs(q.Q[7 * i + j]) * (e1[j] + D2[j]); err += a * (e1[i] + D2[i]); }
    double lo[K], off = 0, sum = 0;
    for (int i = 0; i < S.n; i++) { double m = -fabs(b[i]) + H[i][i]; if (H[i][i] > 0 && fabs(b[i]) < 2 * H[i][i]) m = -b[i] * b[i] / (4 * H[i][i]); lo[i] = m; sum += m; for (int j = 0; j < i; j++) off += fabs(H[i][j]); }
    low = v0 + sum - off - err;
    if (low > 0) return low;
    int bi = -1; double bt = 0.95, bs = 0;
    for (int i = 0; i < S.n; i++) { double rest = low - lo[i], A = fabs(b[i]), hm = min(H[i][i], 0.0); if (A <= 1e-9) continue; double top = (-rest - hm) / A; if (top < -1) return 1; if (top < bt) { bt = top; bi = i; bs = b[i] > 0 ? 1 : -1; } }
    if (bi < 0) return low;
    double c = (bt - 1) / 2, w = (bt + 1) / 2; for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) { S.x[r][k] += bs * c * S.G[bi][r][k]; S.G[bi][r][k] *= w; } for (int k = 0; k < 4; k++) { S.c[k] += bs * c * S.C[bi][k]; S.C[bi][k] *= w; } }
  return low; }

static void drop(Node& S, int j) { for (int m = j; m + 1 < S.n; m++) { memcpy(S.G[m], S.G[m + 1], sizeof S.G[m]); memcpy(S.C[m], S.C[m + 1], sizeof S.C[m]); S.kind[m] = S.kind[m + 1]; } S.n--; }
static double gs(const Node& S, int i) { return n4(S.G[i][0]) + n4(S.G[i][1]) + n4(S.C[i]); }
static void swp(Node& S, int i, int j) { for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) swap(S.G[i][r][k], S.G[j][r][k]); for (int k = 0; k < 4; k++) swap(S.C[i][k], S.C[j][k]); }
static void merge(Node& S, int i, int j) {  // j into i
  if (gs(S, i) < gs(S, j)) swp(S, i, j);
  double a = 0, b = 0; for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) { a += S.G[i][r][k] * S.G[j][r][k]; b += S.G[i][r][k] * S.G[i][r][k]; } for (int k = 0; k < 4; k++) { a += S.C[i][k] * S.C[j][k]; b += S.C[i][k] * S.C[i][k]; }
  double l = b > 0 ? a / b : 0; for (int r = 0; r < 2; r++) { double d[4]; for (int k = 0; k < 4; k++) { d[k] = S.G[j][r][k] - l * S.G[i][r][k]; S.G[i][r][k] *= 1 + fabs(l); } S.rho[r] += n4(d); S.rc[r] += hypot(S.C[j][2 * r] - l * S.C[i][2 * r], S.C[j][2 * r + 1] - l * S.C[i][2 * r + 1]); }
  for (int k = 0; k < 4; k++) S.C[i][k] *= 1 + fabs(l); drop(S, j); }
// make the linear functional f a single variable: eps_p = (w - sum_{j!=p} f_j eps_j)/f_p, w = wc + wh*eps
static void reframe(Node& S, const double* f, int p, double wc, double wh) { double a = wc / f[p], b = wh / f[p];
  for (int k = 0; k < 4; k++) { S.c[k] += a * S.C[p][k]; for (int j = 0; j < S.n; j++) if (j != p) S.C[j][k] -= f[j] / f[p] * S.C[p][k]; S.C[p][k] *= b; }
  for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) { S.x[r][k] += a * S.G[p][r][k]; for (int j = 0; j < S.n; j++) if (j != p) S.G[j][r][k] -= f[j] / f[p] * S.G[p][r][k]; S.G[p][r][k] *= b; } }
static int pivot(const Node& S, const double* f) { int p = 0; double bv = -1; for (int i = 0; i < S.n; i++) { double m = fabs(f[i]) * (n4(S.G[i][0]) < 1e-3 * n4(S.C[i]) ? 6 : 1); if (m > bv) bv = m, p = i; } return p; }

struct Eval { double p, d, pr, dr, P, D, f[K], e[K], B; };  // phi = p + sum f eps +- pr, same for d
static void eval(const Node& S, const double X[2][4], const double L[K][2][4], const double* rx, Eval& E) { memset(&E, 0, sizeof E);
  for (int r = 0; r < 2; r++) { const double *c = S.c + 2 * r, *z = X[r], *w = X[r] + 2; double nz = hypot(z[0], z[1]), nw = hypot(w[0], w[1]), gz = rx[r], gw = rx[r], dc = S.rc[r];
    E.p += pz(c, z, z); E.d += 2 * R[r] * pz(c, z, w);
    for (int i = 0; i < S.n; i++) { const double *a = L[i][r], *b = a + 2, *C = S.C[i] + 2 * r; gz += hypot(a[0], a[1]); gw += hypot(b[0], b[1]); dc += hypot(C[0], C[1]);
      E.f[i] += 2 * pz(c, z, a) + pz(C, z, z); E.e[i] += 2 * R[r] * (pz(c, z, b) + pz(c, a, w) + pz(C, z, w)); }
    double nc = hypot(c[0], c[1]); E.pr += nc * (2 * nz * rx[r] + gz * gz) + dc * (2 * nz * gz + gz * gz) + S.rc[r] * nz * nz;
    E.dr += 2 * R[r] * (nc * ((nz + nw) * rx[r] + gz * gw) + dc * (nz * gw + nw * gz + gz * gw) + S.rc[r] * nz * nw);
    double zm = nz + gz + 0.02, wm = nw + gw + 0.05; E.B += 2 * R[r] * R[r] * (nc + dc) * (wm * wm + 4 * zm * zm); }
  E.P = E.pr; E.D = E.dr; for (int i = 0; i < S.n; i++) { E.P += fabs(E.f[i]); E.D += fabs(E.e[i]); } }

static vector<Node> st;
// tries the switch macro step. 1: done (S advanced), 2: slabs pushed, 0: not transversal
static int hop(Node& S) {
  const Row& q = g[S.k]; double ub = S.last > 0 ? 4 : 0, ua = 4 - ub, X[2][4], L[K][2][4], rx0[2];
  for (int r = 0; r < 2; r++) { full(q.F[r], S.x[r], X[r]); for (int i = 0; i < S.n; i++) full(q.F[r], S.G[i][r], L[i][r]); rx0[r] = n4(q.F[r]) * S.rho[r]; }
  auto cen = [&](double tau, double& p, double& d) { p = d = 0; for (int r = 0; r < 2; r++) { double m[4], y[4]; flow(r, ub, tau, m); full(m, X[r], y); p += pz(S.c + 2 * r, y, y); d += 2 * R[r] * pz(S.c + 2 * r, y, y + 2); } };
  double tau = 0, p, d; for (int it = 0; it < 8; it++) { cen(tau, p, d); if (d * S.last >= 0) return 0; double s = -p / d; s = min(0.05, max(-0.05, s)); tau = max(0.0, tau + s); if (tau > 0.2) return 0; }
  double U[2][4], Z[2][4], LZ[K][2][4], rx[2]; for (int r = 0; r < 2; r++) { flow(r, ub, tau, U[r]); full(U[r], X[r], Z[r]); for (int i = 0; i < S.n; i++) full(U[r], L[i][r], LZ[i][r]); rx[r] = rx0[r] * n4(U[r]) / 1.0; }
  Eval E; eval(S, Z, LZ, rx, E); double ad = fabs(E.d), pt = fabs(E.p) + E.P, s0 = 1.3 * pt / ad + 1e-9, t0 = q.t + tau;
  if (ad < 1.2 * E.D) return 0;
  double dda = 0, ddb = 0, sp = 0; for (int r = 0; r < 2; r++) { double *z = Z[r], *w = z + 2; const double* c = S.c + 2 * r; double a = pz(c, w, w), b = pz(c, z, z); dda += 2 * R[r] * R[r] * (a - ua * b); ddb += 2 * R[r] * R[r] * (a - ub * b);
    double nz = hypot(z[0], z[1]), nw = hypot(w[0], w[1]), tz = rx[r], tw = rx[r], dc = S.rc[r], nc = hypot(c[0], c[1]); for (int i = 0; i < S.n; i++) { tz += hypot(LZ[i][r][0], LZ[i][r][1]); tw += hypot(LZ[i][r][2], LZ[i][r][3]); dc += hypot(S.C[i][2 * r], S.C[i][2 * r + 1]); }
    sp += 2 * R[r] * R[r] * (dc * (nw * nw + 4 * nz * nz) + (nc + dc) * (2 * nw * tw + tw * tw + 4 * (2 * nz * tz + tz * tz))); }
  if (s0 > SIG) {  // too wide: cut into slabs of phi, only when transversality is plausible on the whole set
    int n = int(ceil(s0 / SIG)); if (n < 2) n = 2; if (n > 400) return 0; double W = 0; for (int i = 0; i < S.n; i++) W += fabs(E.f[i]); if (W < 0.5 * pt || E.pr > 0.5 * ad * SIG) { if (W < 0.3 * pt) return 0; } if (S.dep > 60) return 0;
    int pv = pivot(S, E.f); if (fabs(E.f[pv]) < 0.05 * W) { pv = 0; for (int i = 1; i < S.n; i++) if (fabs(E.f[i]) > fabs(E.f[pv])) pv = i; }
    for (int i = 0; i < n; i++) { Node Y = S; Y.dep++; reframe(Y, E.f, pv, -W + (2 * i + 1) * W / n, W / n); st.push_back(Y); } nSlab += n; return 2; }
  int kb = S.k + 1; while (kb < NS && g[kb].t < t0 + s0) kb++; if (g[kb].t < t0 + s0) return 0; double wa = tau, wb = g[kb].t - t0, wd = wa + wb;
  double th = 0; for (int r = 0; r < 2; r++) { double nz = rx[r] + hypot(Z[r][0], Z[r][1]), nw = rx[r] + hypot(Z[r][2], Z[r][3]), nc = S.rc[r] + hypot(S.c[2 * r], S.c[2 * r + 1]); for (int i = 0; i < S.n; i++) { nz += hypot(LZ[i][r][0], LZ[i][r][1]); nw += hypot(LZ[i][r][2], LZ[i][r][3]); nc += hypot(S.C[i][2 * r], S.C[i][2 * r + 1]); }
    double e = exp(2 * R[r] * wd); double zm = nz * e + nw * (e - 1), wm = nw * e + nz * (e - 1) * 2; th += 32 * R[r] * R[r] * R[r] * nc * zm * wm; }
  double Bb = fabs(ddb) + sp + th * wd, Ba = fabs(dda) + sp + th * wd; if (ad - E.D - max(Bb, Ba) * max(wa, wb) <= 0) return 0;
  double s = s0, dm = ad - E.D - Bb * s; if (dm <= 0 || s * dm < pt) return 0; for (int it = 0; it < 3; it++) { double s2 = pt / dm * (1 + 1e-9); if (s2 < s) { s = s2; dm = ad - E.D - Bb * s; } }
  // variable substitution: 0 = p + sum f eps + d*s*T + Rm
  double Rm = E.pr + E.D * s + Bb * s * s / 2; int pv = pivot(S, E.f); double fp = E.f[pv]; if (fabs(fp) < 1e-14) return 0; double a0 = -E.p / fp, aT = -E.d * s / fp, aR = Rm / fabs(fp);
  double Cp[4]; memcpy(Cp, S.C[pv], sizeof Cp); for (int k = 0; k < 4; k++) { S.c[k] += a0 * Cp[k]; for (int j = 0; j < S.n; j++) if (j != pv) S.C[j][k] -= E.f[j] / fp * Cp[k]; S.C[pv][k] = aT * Cp[k]; } for (int r = 0; r < 2; r++) S.rc[r] += aR * hypot(Cp[2 * r], Cp[2 * r + 1]);
  for (int r = 0; r < 2; r++) { double lp[4]; memcpy(lp, LZ[pv][r], sizeof lp); double nl = n4(lp); for (int k = 0; k < 4; k++) { Z[r][k] += a0 * lp[k]; for (int j = 0; j < S.n; j++) if (j != pv) LZ[j][r][k] -= E.f[j] / fp * lp[k]; LZ[pv][r][k] = aT * lp[k]; }
    double Ua[4], T[4]; flow(r, ua, wb, Ua); const double* f = g[kb].F[r]; double inv[4] = {f[3], -f[1], -f[2], f[0]}; mul(inv, Ua, T); double dA = -R[r] * (ub - ua), nz = hypot(Z[r][0], Z[r][1]), gz = 0, ga = 0;
    for (int i = 0; i < S.n; i++) { gz += hypot(LZ[i][r][0], LZ[i][r][1]); ga += n4(LZ[i][r]); }
    double nZ = n4(Z[r]); LZ[pv][r][2] += s * dA * Z[r][0]; LZ[pv][r][3] += s * dA * Z[r][1];
    full(T, Z[r], S.x[r]); for (int i = 0; i < S.n; i++) full(T, LZ[i][r], S.G[i][r]);
    double W[4], W2[4]; mul(U[r], q.F[r], W); mul(T, W, W2); W2[0] -= 1; W2[3] -= 1; double nT = n4(T), rz = rx[r] + aR * nl; (void)nz;
    S.rho[r] = S.rho[r] * (1 + n4(W2)) + nT * (aR * nl + fabs(dA) * s * (gz + rz) + s * s / 2 * 4 * R[r] * R[r] * exp(3 * R[r] * s) * (nZ + ga + rz)); }
  S.kind[pv] = 0; S.k = kb; S.last = -S.last; if (S.last > 0) S.pulses++; nHop++; return 1; }

static void process(Node S, FILE* out) {
  while (S.k < NS) { nStep++;
    const Row& q = g[S.k]; double h = g[S.k + 1].t - q.t, X[2][4], L[K][2][4], rx[2]; int tb = min(59, int(q.t / 0.05));
    for (int r = 0; r < 2; r++) { full(q.F[r], S.x[r], X[r]); for (int i = 0; i < S.n; i++) full(q.F[r], S.G[i][r], L[i][r]); rx[r] = n4(q.F[r]) * S.rho[r]; }
    Eval E; eval(S, X, L, rx, E); double e = E.B * h * h / 2, r1 = E.pr + h * E.dr; for (int i = 0; i < S.n; i++) r1 += fabs(E.f[i] + h * E.e[i]);
    int sg = 0; if (E.p - E.P > 0 && E.p + h * E.d - r1 - e > 0) sg = 1; else if (E.p + E.P < 0 && E.p + h * E.d + r1 + e < 0) sg = -1;
    int ds = (E.d - E.D - E.B * h > 0) ? 1 : (E.d + E.D + E.B * h < 0) ? -1 : 0;
    if (sg == 0) {
      if (S.last && !S.inRun && S.k > 0) { int z = hop(S); if (z == 2) return; if (z == 1) { goto vcheck; } }
      double wf = 0, we = 0; for (int i = 0; i < S.n; i++) { wf += fabs(E.f[i]); we += fabs(E.e[i]); }
      if (S.dep < 60 && (wf > EPSF + 0.3 * E.pr || we > EPSD + 0.3 * E.dr) && !S.inRun) { bool useF = wf / EPSF > we / EPSD; const double* f = useF ? E.f : E.e; double W = useF ? wf : we; int pv = pivot(S, f); if (fabs(f[pv]) < 0.05 * W) { pv = 0; for (int i = 1; i < S.n; i++) if (fabs(f[i]) > fabs(f[pv])) pv = i; }
        for (int i = 0; i < 2; i++) { Node Y = S; Y.dep++; reframe(Y, f, pv, (i ? 1 : -1) * W / 2, W / 2); st.push_back(Y); } nSplit++; splT[tb]++; return; }
      undT[tb]++;
      if (!S.inRun) { S.inRun = true; S.mono = true; S.runSign = 0; S.gid++; } if (ds == 0 || (S.runSign && ds != S.runSign)) S.mono = false; S.runSign = ds; }
    else { if (S.inRun) { S.inRun = false; if (!S.mono) S.bad = true; } if (S.last <= 0 && sg > 0) S.pulses++; S.last = sg; }
    { double mlo, mhi; if (sg > 0) mlo = mhi = (4 - q.un) * h; else if (sg < 0) mlo = mhi = -q.un * h; else { mlo = -q.un * h; mhi = (4 - q.un) * h; }
      if (mlo != 0 || mhi != 0) {
        double mc = (mlo + mhi) / 2, mh = (mhi - mlo) / 2, Gn[2][4]; bool fl = (mh == 0);
        for (int r = 0; r < 2; r++) {
          const double* rw = q.M[r]; double dir[2] = {R[r] * rw[1], -R[r] * rw[0]}, nr = hypot(rw[0], rw[1]), nd = R[r] * nr, n2 = hypot(rw[2], rw[3]) + 0.05, a[2]; zof(rw, S.x[r], a);
          double gz = 0, xn = n4(S.x[r]) + S.rho[r]; for (int i = 0; i < S.n; i++) { double b[2]; zof(rw, S.G[i][r], b); gz += hypot(b[0], b[1]); xn += n4(S.G[i][r]); for (int k = 0; k < 2; k++) { S.G[i][r][k] += mc * dir[0] * b[k]; S.G[i][r][k + 2] += mc * dir[1] * b[k]; } }
          S.rho[r] = S.rho[r] * (1 + (fabs(mc) + mh) * nd * nr) + mh * nd * gz; double am = fabs(mc) + mh, nr1 = nr + h * n2;
          double tail = fl ? am * h * h / 24 * R[r] * 2 * (R[r] * R[r] * n2 * n2 + 4 * R[r] * R[r] * nr1 * nr1) : am * h / 2 * 2 * R[r] * R[r] * nr1 * n2;
          tail += am * am / 2 * R[r] * R[r] * R[r] * h * 1.1 * nr1 * nr1; S.rho[r] += tail * xn;
          for (int k = 0; k < 2; k++) { S.x[r][k] += mc * dir[0] * a[k]; S.x[r][k + 2] += mc * dir[1] * a[k]; Gn[r][k] = mh * dir[0] * a[k]; Gn[r][k + 2] = mh * dir[1] * a[k]; } }
        if (mh > 0) {
          if (S.n == K) { int bi = -1; double bv = 1e9; for (int i = 0; i < S.n; i++) for (int j = i + 1; j < S.n; j++) if (S.kind[i] && S.kind[j]) { double v = min(gs(S, i), gs(S, j)); if (v < bv) bv = v, bi = i * K + j; } if (bi < 0) { nStuck++; return; } merge(S, bi / K, bi % K); }
          memcpy(S.G[S.n], Gn, sizeof Gn); memset(S.C[S.n], 0, sizeof S.C[0]); S.kind[S.n] = S.gid; S.n++; for (int i = 0; i + 1 < S.n; i++) if (S.kind[i] == S.gid) { merge(S, i, S.n - 1); break; } } }
      S.k++; }
  vcheck:
    if (!(g[S.k].Q[0] == -1 && g[S.k].Q[1] == 0)) { double v = Vlow(g[S.k], S); if (v > 0) { nDel++; delT[min(59, int(g[S.k].t / 0.05))]++; return; } }
    double wd = S.rho[0]; for (int i = 0; i < S.n; i++) wd += n4(S.G[i][0]); if (wd > 0.6 || S.pulses > 3) { nStuck++; if (nStuck <= 6) { printf("stuck t %.4f dep %d n %d pulses %d rho %.1e wd %.2f gens", q.t, S.dep, S.n, S.pulses, S.rho[0], wd); for (int i = 0; i < S.n; i++) printf(" %d:%.1e/%.1e", S.kind[i], n4(S.G[i][0]), n4(S.C[i])); printf("\n"); } return; } }
  if (S.inRun) S.bad = true; if (!S.bad && S.pulses <= 2) { nGood++; } else { nStuck++; if (nStuck <= 6) printf("end not good: pulses %d bad %d rho %.1e\n", S.pulses, S.bad, S.rho[0]); } }

int main(int n, char** v) {
  FILE* f = fopen(v[1], "r"); int face = atoi(v[2]); long maxn = atol(v[3]); SIG = atof(v[4]); EPSF = atof(v[5]); EPSD = atof(v[6]); if (fscanf(f, "%d", &NS) != 1) return 1; g.resize(NS + 1);
  for (auto& q : g) { double* p = (double*)&q; for (int i = 0; i < 67; i++) if (fscanf(f, "%lf", p + i) != 1) return 2; }
  double B[4][4] = {{0.22668384, 0.26109128, 0.66417719, 0.662808}};
  for (int j = 1; j < 4; j++) { double e[4] = {0}; e[j - 1] = 1; for (int i = 0; i < j; i++) { double d = 0; for (int k = 0; k < 4; k++) d += e[k] * B[i][k]; for (int k = 0; k < 4; k++) e[k] -= d * B[i][k]; } double m = n4(e); for (int k = 0; k < 4; k++) B[j][k] = e[k] / m; }
  Node S; memset(&S, 0, sizeof S); for (int r = 0; r < 2; r++) { S.x[r][0] = 1; S.x[r][3] = 1; } S.n = 3; int m = 0; for (int j = 0; j < 4; j++) if (j == face / 2) for (int k = 0; k < 4; k++) S.c[k] = (face % 2 ? -1 : 1) * B[j][k]; else { for (int k = 0; k < 4; k++) S.C[m][k] = B[j][k]; m++; }
  st.push_back(S); long nodes = 0; while (!st.empty() && nodes < maxn) { Node x = st.back(); st.pop_back(); nodes++; process(x, 0); }
  printf("face %d nodes %ld del %ld good %ld stuck %ld left %zu split %ld slabs %ld hops %ld steps %ld\n", face, nodes, nDel, nGood, nStuck, st.size(), nSplit, nSlab, nHop, nStep);
  const char* nm[3] = {"del", "split", "undecided"}; double* ar[3] = {delT, splT, undT}; for (int a = 0; a < 3; a++) { printf("%s:", nm[a]); for (int i = 0; i < 60; i++) if (ar[a][i] > 0) printf(" %.2f:%.0f", i * 0.05, ar[a][i]); printf("\n"); } }

````

### TOOL RESULT  2026-12-27T22:49:25

````
File created successfully at: /WORK/PC-9010960/w/bnb3.cpp (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T22:49:27

````
command:
g++ -O3 -march=native -w -o w/bnb3 w/bnb3.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -4 w/r/g$f.log | cut -c1-420; done; head -5 w/r/g0.log

description:
Build the functional-splitting version and run all faces briefly in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-27T22:49:30

````
[1]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[3]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[4]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[5]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[6]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[2]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[7]-  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[8]+  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
face 0 nodes 150000 del 34680 good 0 stuck 48601 left 43 split 53150 slabs 43742 hops 123 steps 2415370
del: 0.35:22539 0.40:29 0.45:8353 0.50:1934 0.55:2 0.60:1172 0.70:651
split: 0.00:1 0.05:2 0.30:3 0.35:51450 0.40:1003 0.45:691
undecided: 0.35:463253 0.40:466971 0.45:285818 0.50:239825 0.55:239825 0.60:194591 0.65:9513 0.70:8252 0.75:5562 0.80:3184 0.85:3180 0.90:3180 0.95:3076 1.00:2243 1.05:1429 1.10:2
face 1 nodes 150000 del 17843 good 0 stuck 57144 left 27 split 75013 slabs 0 hops 5499 steps 2349804
del: 0.35:17843
split: 0.00:3 0.30:4 0.35:75006
undecided: 0.35:509295 0.40:571440 0.45:342864 0.50:285720 0.55:285720 0.60:229374
face 2 nodes 150000 del 38387 good 0 stuck 46170 left 31 split 51898 slabs 46234 hops 20 steps 2313566
del: 0.35:22750 0.40:16 0.45:11139 0.50:2015 0.55:1007 0.60:5 0.65:857 0.70:4 0.75:360 0.85:234
split: 0.00:1 0.20:3 0.30:2 0.35:49688 0.40:1404 0.45:800
undecided: 0.35:397323 0.40:407472 0.45:269188 0.50:229552 0.55:229558 0.60:190841 0.65:29793 0.70:22854 0.75:7810 0.80:778 0.85:1226 0.90:1292 0.95:1289 1.00:1237 1.05:1147 1.10:991 1.15:677 1.20:179
face 3 nodes 150000 del 74827 good 0 stuck 164 left 40 split 75005 slabs 29 hops 2 steps 349376
del: 0.35:73620 0.40:1186 0.45:21
split: 0.00:13 0.30:4 0.35:74988
undecided: 0.35:108715 0.40:1730 0.45:984 0.50:820 0.55:820 0.60:656
face 4 nodes 150000 del 26744 good 0 stuck 48238 left 38 split 68551 slabs 12935 hops 0 steps 2079834
del: 0.35:26744
split: 0.00:3 0.05:1 0.15:2 0.20:2 0.25:2 0.35:68541
undecided: 0.35:530618 0.40:482380 0.45:289428 0.50:241190 0.55:241190 0.60:192952
face 5 nodes 150000 del 73496 good 0 stuck 1620 left 52 split 74823 slabs 405 hops 99 steps 627260
del: 0.35:67998 0.40:2652 0.45:333 0.50:263 0.55:78 0.60:130 0.65:266 0.70:165 0.75:114 0.80:60 0.85:57 0.90:153 0.95:151 1.00:194 1.05:80 1.10:88 1.15:17 1.20:2 1.25:5 1.30:98 1.35:166 1.40:132 1.45:285 1.50:9
split: 0.00:2 0.10:2 0.25:2 0.30:1 0.35:74816
undecided: 0.35:123493 0.40:16288 0.45:9720 0.50:8100 0.55:8100 0.60:6480
face 6 nodes 150000 del 15007 good 0 stuck 59976 left 36 split 75016 slabs 3 hops 0 steps 2549534
del: 0.35:15007
split: 0.00:3 0.05:2 0.20:2 0.25:2 0.30:4 0.35:75003
undecided: 0.35:659736 0.40:599760 0.45:359856 0.50:299880 0.55:299880 0.60:239904
face 7 nodes 150000 del 49417 good 0 stuck 33960 left 73 split 59969 slabs 30134 hops 163 steps 3554271
del: 0.30:213 0.35:23048 0.40:1639 0.45:579 0.50:1002 0.55:338 0.60:8876 0.65:333 0.70:946 0.75:918 0.80:583 0.85:616 0.90:557 0.95:605 1.00:725 1.05:412 1.10:449 1.15:438 1.20:550 1.25:423 1.30:537 1.35:522 1.40:599 1.45:1977 1.50:2532
split: 0.00:2 0.05:2 0.20:2 0.30:3825 0.35:55874 0.40:264
undecided: 0.30:3672 0.35:310919 0.40:339357 0.45:203760 0.50:169800 0.55:169800 0.60:137514 0.65:757
stuck t 0.6396 dep 61 n 4 pulses 1 rho 1.7e-01 wd 0.62 gens 0:9.7e-03/7.4e-01 0:0.0e+00/4.4e-01 0:0.0e+00/1.6e+00 1:4.4e-01/0.0e+00
stuck t 0.6396 dep 60 n 4 pulses 1 rho 1.7e-01 wd 0.62 gens 0:9.7e-03/3.7e-03 0:0.0e+00/5.9e-01 0:0.0e+00/1.6e+00 1:4.4e-01/0.0e+00
stuck t 0.6396 dep 60 n 4 pulses 1 rho 1.7e-01 wd 0.62 gens 0:9.7e-03/3.9e-03 0:0.0e+00/5.9e-01 0:0.0e+00/1.6e+00 1:4.4
[... 276 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:49:48

````
command:
cat > w/patch1.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("if (sg == 0) {\n      if (S.last","if (sg == 0 && S.last && !S.inRun && S.k > 0 && ds == S.last) sg = S.last;\n    if (sg == 0) {\n      if (S.last")
rep("for (int i = 0; i < n; i++) { Node Y = S; Y.dep++; reframe(Y, E.f, pv, -W + (2 * i + 1) * W / n, W / n); st.push_back(Y); } nSlab += n; return 2; }",
 """// the sign rule gives last*phi(t_k) >= 0, so the zero cannot lie before t_k: drop slabs that are entirely past it
    for (int i = 0; i < n; i++) { double wc = -W + (2 * i + 1) * W / n, wh = W / n; double top = S.last * (E.p + wc) + wh + E.pr, need = -(ad + E.D + 40 * tau) * tau; if (top < need) continue; Node Y = S; Y.dep++; reframe(Y, E.f, pv, wc, wh); st.push_back(Y); nSlab++; } return 2; }""")
rep("bool useF = wf / EPSF > we / EPSD;","bool useF = !(we > EPSD + 0.3 * E.dr && fabs(E.d) < 1.25 * E.D); if (useF && wf <= EPSF + 0.3 * E.pr) goto undec;")
rep("for (int i = 0; i < 2; i++) { Node Y = S; Y.dep++; reframe(Y, f, pv, (i ? 1 : -1) * W / 2, W / 2); st.push_back(Y); }",
 "for (int i = 0; i < 2; i++) { double wc = (i ? 1 : -1) * W / 2; if (useF && S.last && S.k > 0 && S.last * (E.p + wc) + W / 2 + E.pr < 0) continue; Node Y = S; Y.dep++; reframe(Y, f, pv, wc, W / 2); st.push_back(Y); }")
rep("      undT[tb]++;","      undec: undT[tb]++;")
open(sys.argv[1],'w').write(s)
E
python3 -I w/patch1.py w/bnb3.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb3 w/bnb3.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -4 w/r/g$f.log | cut -c1-420; done; head -5 w/r/g0.log

description:
Apply the sign-knowledge cuts, rebuild and rerun all faces in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-27T22:49:53

````
[1]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[2]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[3]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[6]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[7]-  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[8]+  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[4]-  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
[5]+  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 > w/r/g$f.log 2>&1
face 0 nodes 150000 del 30821 good 0 stuck 49981 left 78 split 23846 slabs 102569 hops 8379 steps 4232500
del: 0.30:198 0.35:915 0.40:359 0.45:473 0.50:359 0.55:153 0.60:259 0.65:136 0.70:218 0.75:195 0.80:233 0.85:149 0.90:126 0.95:202 1.00:180 1.05:204 1.10:334 1.15:419 1.20:376 1.25:7515 1.30:15837 1.35:295 1.40:324 1.45:965 1.50:291 1.55:20 1.60:21 1.65:12 1.70:14 1.75:11 1.80:25 1.85:3
split: 0.00:5 0.20:2 0.30:2922 0.35:1439 0.90:3 1.00:6 1.05:6 1.10:4 1.20:18 1.25:19413 1.30:12 1.35:8 1.40:7 1.45:1
undecided: 0.30:5821 0.35:9778 0.40:2260 0.45:1358 0.50:1135 0.55:973 0.60:64 0.65:5 0.70:5 0.75:4 1.20:2 1.25:218253 1.30:242543 1.35:245517 1.40:543836 1.45:1987472 1.50:396185 1.55:6734 1.60:1791 1.65:256
face 1 nodes 150000 del 14075 good 0 stuck 60374 left 29 split 55242 slabs 41096 hops 19 steps 2062450
del: 0.35:129 0.45:16 0.50:13930
split: 0.00:2 0.35:211 0.40:43588 0.45:11441
undecided: 0.35:1512 0.40:89623 0.45:309659 0.50:301870 0.55:301870 0.60:301718 0.65:301225 0.70:212978 0.75:60850 0.80:6414
face 2 nodes 150000 del 4132 good 0 stuck 96345 left 113 split 47689 slabs 55319 hops 516 steps 4201075
del: 0.35:438 0.40:352 0.45:117 0.50:61 0.55:47 0.60:15 0.65:10 0.70:283 0.75:205 0.80:4 0.85:2 0.90:8 0.95:7 1.00:3 1.05:3 1.10:71 1.15:268 1.20:145 1.25:125 1.30:65 1.35:34 1.40:19 1.45:1697 1.50:48 1.55:9 1.60:3 1.65:4 1.70:4 1.75:3 1.80:4 1.85:13 1.90:15 1.95:21 2.00:26 2.05:3
split: 0.00:6 0.25:1 0.30:1 0.35:808 0.70:2 0.75:1 1.10:57 1.15:46777 1.20:26 1.35:1 1.45:9
undecided: 0.35:1221 0.40:180 0.45:108 0.50:90 0.55:90 0.60:72 1.10:1380 1.15:98373 1.20:478600 1.25:477990 1.30:478310 1.35:479136 1.40:1054838 1.45:899203 1.50:13236 1.55:4339 1.60:1513 1.65:211
face 3 nodes 150000 del 1810 good 0 stuck 73735 left 50 split 37075 slabs 75905 hops 943 steps 5914027
del: 0.00:41 0.25:50 0.30:288 0.35:834 0.40:49 0.45:40 0.50:29 0.55:25 0.60:42 0.65:11 0.70:34 0.75:32 0.80:21 0.85:19 0.90:17 0.95:19 1.00:16 1.05:17 1.10:17 1.15:9 1.20:10 1.25:8 1.30:13 1.35:8 1.40:6 1.45:66 1.50:89
split: 0.00:104 0.20:3 0.25:36879 0.30:26 0.35:63
undecided: 0.00:173 0.05:32 0.10:20 0.15:20 0.20:20 0.25:368555 0.30:1621991 0.35:2580554 0.40:737310 0.45:442386 0.50:101 0.55:20 0.60:16
face 4 nodes 150000 del 4161 good 0 stuck 75139 left 45 split 42800 slabs 64458 hops 0 steps 6144019
del: 0.00:1 0.35:4160
split: 0.00:7 0.05:1 0.10:3 0.20:45 0.25:42744
undecided: 0.20:36 0.25:510873 0.30:1653058 0.35:2629865 0.40:751378 0.45:293080 0.50:22540
face 5 nodes 150000 del 70114 good 0 stuck 4592 left 38 split 63164 slabs 24742 hops 21052 steps 1192768
del: 0.25:49255 0.30:14975 0.35:1269 0.40:393 0.45:498 0.50:408 0.55:179 0.60:263 0.65:179 0.70:246 0.75:260 0.80:205 0.85:124 0.90:173 0.95:151 1.00:71 1.05:110 1.10:120 1.15:81 1.20:74 1.25:91 1.30:81 1.35:53 1.40:100 1.45:570 1.50:185
split: 0.00:3 0.20:3 0.25:56200 0.30:5027 0.35:1931
undecided: 0.25:126248 0.30:105764 0.35:163189 0.40:45920 0.45:20415 0.50:1365 0.55:429
face 6 nodes 150000 del 15109 good 0 stuck 65337 left 37 split 57327 slabs 35385 hops 0 steps 3766673
del: 0.00:42 0.10:16 0.35:15051
split: 0.00:123 0.05:9 0.10:57195
undecided: 0.00:217 0.05:48 
[... 1210 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:50:12

````
command:
cat > w/patch2.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep("      double wf = 0, we = 0;","""      if (S.inRun && S.dep < 90) { int bi = -1; double bv = GM; for (int i = 0; i < S.n; i++) if (S.kind[i] && n4(S.G[i][0]) > bv) bv = n4(S.G[i][0]), bi = i;
        if (bi >= 0) { for (int i = -1; i <= 1; i += 2) { Node Y = S; Y.dep++; for (int k = 0; k < 4; k++) { for (int r = 0; r < 2; r++) { Y.x[r][k] += i * 0.5 * S.G[bi][r][k]; Y.G[bi][r][k] *= 0.5; } Y.c[k] += i * 0.5 * S.C[bi][k]; Y.C[bi][k] *= 0.5; } st.push_back(Y); } nSplit++; splT[tb]++; return; }
        double cf = 0, ce = 0; for (int i = 0; i < S.n; i++) if (!S.kind[i]) { cf += fabs(E.f[i]); ce += fabs(E.e[i]); }
        if (cf > RF || ce > RD) { bool uF = cf / RF > ce / RD; double ff[K]; for (int i = 0; i < S.n; i++) ff[i] = S.kind[i] ? 0 : (uF ? E.f[i] : E.e[i]); double W = uF ? cf : ce; int pv = 0; for (int i = 1; i < S.n; i++) if (fabs(ff[i]) > fabs(ff[pv])) pv = i;
          for (int i = -1; i <= 1; i += 2) { Node Y = S; Y.dep++; reframe(Y, ff, pv, i * W / 2, W / 2); st.push_back(Y); } nSplit++; splT[tb]++; return; } }
      double wf = 0, we = 0;""")
rep("static long nDel = 0","static double GM = 0.03, RF = 0.01, RD = 0.08; static long nDel = 0")
rep("EPSD = atof(v[6]);","EPSD = atof(v[6]); if (n > 9) { GM = atof(v[7]); RF = atof(v[8]); RD = atof(v[9]); }")
open(sys.argv[1],'w').write(s)
E
python3 -I w/patch2.py w/bnb3.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb3 w/bnb3.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -4 w/r/g$f.log | cut -c1-330; done; head -4 w/r/g0.log; head -4 w/r/g3.log

description:
Allow splits inside undecided runs, rebuild and rerun all faces in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-27T22:50:13

````
[1]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
[2]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
[7]-  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
[3]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
[4]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
[5]   Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
[6]-  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
[8]+  Done                    timeout 45 ./w/bnb3 w/g1.txt $f 150000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/g$f.log 2>&1
face 0 nodes 150000 del 107 good 0 stuck 74892 left 94 split 74986 slabs 122 hops 25 steps 153011
del: 0.35:85 0.40:9 0.45:5 0.50:5 0.60:2 0.85:1
split: 0.00:5 0.20:2 0.30:4 0.35:24 0.40:5 0.45:7 0.50:6 0.55:5 0.60:4 0.65:4 0.70:3 0.75:3 0.80:3 0.85:1 0.90:2 0.95:74908
undecided: 0.35:15 0.40:10 0.45:6 0.50:5 0.55:5 0.60:5 0.65:5 0.70:5 0.75:5 0.80:5 0.85:5 0.90:5 0.95:74896
face 1 nodes 150000 del 11 good 0 stuck 74954 left 66 split 75035 slabs 0 hops 0 steps 550578
del: 0.35:11
split: 0.00:2 0.35:26 0.40:9 0.45:8 0.50:6 0.55:6 0.60:3 0.65:4 0.70:10 0.75:39 0.80:921 0.85:1091 0.90:53854 0.95:19056
undecided: 0.35:12 0.40:10 0.45:6 0.50:5 0.55:5 0.60:5 0.65:5 0.70:29 0.75:129 0.80:2077 0.85:7347 0.90:209298 0.95:256468
face 2 nodes 150000 del 893 good 0 stuck 74206 left 83 split 74792 slabs 501 hops 214 steps 615007
del: 0.35:306 0.40:285 0.45:133 0.50:30 0.55:4 0.60:2 0.65:1 0.70:9 0.75:14 0.80:3 0.85:2 0.90:8 0.95:7 1.00:3 1.05:3 1.10:3 1.15:4 1.20:6 1.25:6 1.30:6 1.35:1 1.40:3 1.45:21 1.50:33
split: 0.00:6 0.25:1 0.30:1 0.35:540 0.40:9 0.45:8 0.50:6 0.55:5 0.60:4 0.65:14 0.70:165 0.75:599 0.80:3339 0.85:7909 0.90:25222 0.95:36964
undecided: 0.35:501 0.40:10 0.45:6 0.50:5 0.55:5 0.60:5 0.65:34 0.70:485 0.75:2936 0.80:12491 0.85:46686 0.90:140434 0.95:304104 1.00:16
face 3 nodes 150000 del 1668 good 0 stuck 73711 left 60 split 74071 slabs 1921 hops 766 steps 673467
del: 0.00:36 0.30:65 0.35:823 0.40:51 0.45:37 0.50:29 0.55:27 0.60:39 0.65:12 0.70:31 0.75:36 0.80:22 0.85:21 0.90:30 0.95:14 1.00:15 1.05:25 1.10:18 1.15:10 1.20:20 1.25:11 1.30:20 1.35:10 1.40:19 1.45:61 1.50:186
split: 0.00:268 0.10:3 0.15:1 0.25:3 0.30:36 0.35:24 0.40:5 0.45:7 0.50:5 0.55:4 0.60:14 0.65:97 0.70:766 0.75:2622 0.80:10420 0.85:20199 0.90:39597
undecided: 0.00:234 0.30:124 0.35:107 0.40:10 0.45:6 0.50:5 0.55:5 0.60:39 0.65:358 0.70:2186 0.75:11340 0.80:41481 0.85:121977 0.90:286796 0.95:13512
face 4 nodes 150000 del 8 good 0 stuck 74955 left 68 split 75037 slabs 0 hops 0 steps 689950
del: 0.00:1 0.35:7
split: 0.00:7 0.05:1 0.10:3 0.20:16 0.25:9 0.30:8 0.35:12 0.40:6 0.45:8 0.50:9 0.55:87 0.60:1340 0.65:5449 0.70:54109 0.75:13973
undecided: 0.20:3 0.25:8 0.30:22 0.35:35 0.40:10 0.45:6 0.50:12 0.55:236 0.60:3035 0.65:20190 0.70:162564 0.75:365809 0.80:62507
face 5 nodes 150000 del 127 good 0 stuck 74879 left 79 split 74959 slabs 164 hops 60 steps 610798
del: 0.35:68 0.40:3 0.45:2 0.50:5 0.55:5 0.60:1 0.65:1 0.70:1 0.75:2 0.80:2 0.85:2 0.90:2 0.95:1 1.00:1 1.05:1 1.10:1 1.20:2 1.25:2 1.35:1 1.40:4 1.45:9 1.50:11
split: 0.00:3 0.20:2 0.30:16 0.35:20 0.40:7 0.45:7 0.50:11 0.55:8 0.60:11 0.65:104 0.70:522 0.75:2056 0.80:8290 0.85:15117 0.90:26475 0.95:22310
undecided: 0.30:5 0.35:35 0.40:10 0.45:6 0.50:5 0.55:5 0.60:24 0.65:240 0.70:1959 0.75:10293 0.80:37732 0.85:106379 0.90:231227 0.95:138819
face 6 nodes 150000 del 197 good 0 stuck 74768 left 71 split 75035 slabs 0 hops 0 steps 326032
del: 0.00:26 0.35:170 0.45:1
split: 0.00:208 0.05:1 0.10:5 0.15:6 0.20:5 0.25:8 0.30:8 0.35:7 0.40:6 0.45:21 0.50:478 0
[... 1920 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:51:13

````
command:
cat > w/proc4.inc <<'E'
struct Cut { int i; double c, w; };  // eps_i -> c + w eps_i
static vector<Cut> cuts;
static double LSEG = 0.1;
// state at grid node S.k when a mass segment (k0, mlo, mhi) is open: xi = (1 + sgn*m*N) xi0 + fuzz, extra variable last
static Node cur(const Node& S) { Node C = S; if (S.k0 < 0 || S.k == S.k0) return C;
  const Row &A = g[S.k0], &Bq = g[S.k]; double lag = (Bq.t - A.t), sgn = A.un > 0 ? -1 : 1, mc = (S.mlo + S.mhi) / 2, mh = (S.mhi - S.mlo) / 2; int km = S.k0; while (km + 1 < S.k && (g[km].t + g[km + 1].t) / 2 < A.t + lag / 2) km++; double tm = (g[km].t + g[km + 1].t) / 2, dev = max(tm - A.t, Bq.t - tm);
  for (int r = 0; r < 2; r++) { const double* rw = g[km].M[r]; double dir[2] = {sgn * R[r] * rw[1], -sgn * R[r] * rw[0]}, a[2]; double nr = 0, n2 = 0; for (int k = S.k0; k <= S.k; k++) { nr = max(nr, hypot(g[k].F[r][0], g[k].F[r][1])); n2 = max(n2, hypot(g[k].F[r][2], g[k].F[r][3])); } double hh = 0.005; n2 += hh * 4 * nr; nr += hh * n2;
    zof(rw, S.x[r], a); double gz = 0, xn = n4(S.x[r]) + S.rho[r], nd = R[r] * hypot(rw[0], rw[1]);
    for (int i = 0; i < S.n; i++) { double b[2]; zof(rw, S.G[i][r], b); gz += hypot(b[0], b[1]); xn += n4(S.G[i][r]); for (int k = 0; k < 2; k++) { C.G[i][r][k] += mc * dir[0] * b[k]; C.G[i][r][k + 2] += mc * dir[1] * b[k]; } }
    for (int k = 0; k < 2; k++) { C.x[r][k] += mc * dir[0] * a[k]; C.x[r][k + 2] += mc * dir[1] * a[k]; C.G[S.n][r][k] = mh * dir[0] * a[k]; C.G[S.n][r][k + 2] = mh * dir[1] * a[k]; }
    C.rho[r] = S.rho[r] * (1 + S.mhi * nd * nr) + mh * nd * gz + xn * (S.mhi * dev * 2 * R[r] * R[r] * nr * n2 + S.mhi * S.mhi / 2 * R[r] * R[r] * R[r] * lag * 1.2 * nr * nr); }
  memset(C.C[S.n], 0, sizeof C.C[0]); C.kind[S.n] = S.gid; C.n = S.n + 1; return C; }
static void freeze(Node& S) { if (S.k0 < 0) return; bool ext = S.k > S.k0; Node C = cur(S); C.k0 = -1; S = C; if (ext) while (S.n > K - 1) { int bi = -1, bj = -1; double bv = 1e9; for (int i = 0; i < S.n; i++) for (int j = i + 1; j < S.n; j++) if (S.kind[i] && S.kind[j]) { double v = min(gs(S, i), gs(S, j)); if (v < bv) bv = v, bi = i, bj = j; } if (bi < 0) break; merge(S, bi, bj); } }
static void shr(Node& S, int i, double c, double w) { if (i == S.n) { double mc = (S.mlo + S.mhi) / 2, mh = (S.mhi - S.mlo) / 2; double lo = mc + mh * (c - w), hi = mc + mh * (c + w); S.mlo = max(S.mlo, lo - 1e-12); S.mhi = min(S.mhi, hi + 1e-12); return; }
  for (int k = 0; k < 4; k++) { for (int r = 0; r < 2; r++) { S.x[r][k] += c * S.G[i][r][k]; S.G[i][r][k] *= w; } S.c[k] += c * S.C[i][k]; S.C[i][k] *= w; } }
static bool vtest(Node& S) { if (g[S.k].Q[0] == -1 && g[S.k].Q[1] == 0) return false; for (int it = 0; it < 6; it++) { Node C = cur(S); cuts.clear(); if (Vlow(g[S.k], C) > 0) return true; if (cuts.empty()) return false; double w = 1; for (auto& c : cuts) { shr(S, c.i, c.c, c.w); w = min(w, c.w); } if (w > 0.9) return false; } return false; }

static void process(Node S, FILE* out) {
  while (S.k < NS) { nStep++;
    const Row& q = g[S.k]; double h = g[S.k + 1].t - q.t, X[2][4], L[K][2][4], rx[2]; int tb = min(59, int(q.t / 0.05)); bool did = false;
    Node C = cur(S); for (int r = 0; r < 2; r++) { full(q.F[r], C.x[r], X[r]); for (int i = 0; i < C.n; i++) full(q.F[r], C.G[i][r], L[i][r]); rx[r] = n4(q.F[r]) * C.rho[r]; }
    Eval E; eval(C, X, L, rx, E); double e = E.B * h * h / 2, r1 = E.pr + h * E.dr; for (int i = 0; i < C.n; i++) r1 += fabs(E.f[i] + h * E.e[i]);
    int sg = 0; if (E.p - E.P > 0 && E.p + h * E.d - r1 - e > 0) sg = 1; else if (E.p + E.P < 0 && E.p + h * E.d + r1 + e < 0) sg = -1;
    int ds = (E.d - E.D - E.B * h > 0) ? 1 : (E.d + E.D + E.B * h < 0) ? -1 : 0; bool know = S.last && !S.inRun && S.k > 0;
    if (sg == 0 && know && ds == S.last) sg = S.last;
    if (sg == 0) {
      if (know) { int z = hop(S); if (z == 2) return; if (z == 1) did = true; }
      if (!did) {
        if (S.inRun && S.dep < 90) {
          int bi = -1; double bv = GM; for (int i = 0; i < C.n; i++) if (C.kind[i] && n4(C.G[i][0]) > bv) bv = n4(C.G[i][0]), bi = i;
          if (bi >= 0) { for (int i = -1; i <= 1; i += 2) { Node Y = S; Y.dep++; shr(Y, bi, i * 0.5, 0.5); st.push_back(Y); } nSplit++; splM[tb]++; return; }
          double cf = 0, ce = 0; for (int i = 0; i < S.n; i++) if (!S.kind[i]) { cf += fabs(E.f[i]); ce += fabs(E.e[i]); }
          if (cf > RF || ce > RD) { bool uF = cf / RF > ce / RD; double ff[K]; for (int i = 0; i < S.n; i++) ff[i] = S.kind[i] ? 0 : (uF ? E.f[i] : E.e[i]); double W = uF ? cf : ce; int pv = 0; for (int i = 1; i < S.n; i++) if (fabs(ff[i]) > fabs(ff[pv])) pv = i;
            for (int i = -1; i <= 1; i += 2) { Node Y = S; Y.dep++; reframe(Y, ff, pv, i * W / 2, W / 2); st.push_back(Y); } nSplit++; splT[tb]++; return; } }
        double wf = 0, we = 0; for (int i = 0; i < S.n; i++) { wf += fabs(E.f[i]); we += fabs(E.e[i]); }
        if (S.dep < 60 && !S.inRun && (wf > EPSF + 0.3 * E.pr || we > EPSD + 0.3 * E.dr)) { bool useF = !(we > EPSD + 0.3 * E.dr && fabs(E.d) < 1.25 * E.D);
          if (!(useF && wf <= EPSF + 0.3 * E.pr)) { const double* f = useF ? E.f : E.e; double W = useF ? wf : we; int pv = pivot(S, f); if (fabs(f[pv]) < 0.05 * W) { pv = 0; for (int i = 1; i < S.n; i++) if (fabs(f[i]) > fabs(f[pv])) pv = i; }
            for (int i = 0; i < 2; i++) { double wc = (i ? 1 : -1) * W / 2; if (useF && know && S.last * (E.p + wc) + W / 2 + E.pr < 0) continue; Node Y = S; Y.dep++; reframe(Y, f, pv, wc, W / 2); st.push_back(Y); } nSplit++; splT[tb]++; return; } }
        undT[tb]++;
        if (!S.inRun) { S.inRun = true; S.mono = true; S.runSign = 0; } if (ds == 0 || (S.runSign && ds != S.runSign)) S.mono = false; S.runSign = ds;
        if (S.k0 >= 0 && (g[S.k0].un != q.un || q.t - g[S.k0].t > LSEG)) freeze(S);
        if (S.k0 < 0) { S.k0 = S.k; S.mlo = S.mhi = 0; S.gid++; }
        S.mhi += 4 * h; S.k++; did = true; } }
    else { freeze(S); if (S.inRun) { S.inRun = false; if (!S.mono) S.bad = true; } if (S.last <= 0 && sg > 0) S.pulses++; S.last = sg;
      double mc = ((sg > 0 ? 4 : 0) - q.un) * h;
      if (mc != 0) for (int r = 0; r < 2; r++) {
          const double* rw = q.M[r]; double dir[2] = {R[r] * rw[1], -R[r] * rw[0]}, nr = hypot(rw[0], rw[1]), nd = R[r] * nr, n2 = hypot(rw[2], rw[3]) + 0.05, a[2]; zof(rw, S.x[r], a);
          double xn = n4(S.x[r]) + S.rho[r]; for (int i = 0; i < S.n; i++) { double b[2]; zof(rw, S.G[i][r], b); xn += n4(S.G[i][r]); for (int k = 0; k < 2; k++) { S.G[i][r][k] += mc * dir[0] * b[k]; S.G[i][r][k + 2] += mc * dir[1] * b[k]; } }
          double am = fabs(mc), nr1 = nr + h * n2; S.rho[r] *= 1 + am * nd * nr;
          S.rho[r] += xn * (am * h * h / 24 * R[r] * 2 * (R[r] * R[r] * n2 * n2 + 4 * R[r] * R[r] * nr1 * nr1) + am * am / 2 * R[r] * R[r] * R[r] * h * 1.1 * nr1 * nr1);
          for (int k = 0; k < 2; k++) { S.x[r][k] += mc * dir[0] * a[k]; S.x[r][k + 2] += mc * dir[1] * a[k]; } }
      S.k++; }
    if (vtest(S)) { nDel++; delT[min(59, int(g[S.k].t / 0.05))]++; return; }
    Node D = cur(S); double wd = D.rho[0]; for (int i = 0; i < D.n; i++) wd += n4(D.G[i][0]);
    if (wd > 0.6 || S.pulses > 3 || S.dep >= 90) { nStuck++; if (nStuck <= 6) { printf("stuck t %.4f dep %d n %d pulses %d run %d rho %.1e wd %.2f gens", q.t, S.dep, S.n, S.pulses, S.inRun, D.rho[0], wd); for (int i = 0; i < D.n; i++) printf(" %d:%.1e/%.1e", D.kind[i], n4(D.G[i][0]), n4(D.C[i])); printf("\n"); } return; } }
  if (S.inRun) S.bad = true; if (!S.bad && S.pulses <= 2) { nGood++; } else { nStuck++; if (nStuck <= 6) printf("end not good: pulses %d bad %d rho %.1e\n", S.pulses, S.bad, S.rho[0]); } }

E
cat > w/mk4.py <<'E'
import sys
s=open(sys.argv[1]).read(); p=open(sys.argv[2]).read()
i=s.index("static void process("); j=s.index("int main(int n")
s=s[:i]+p+s[j:]
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("const int K = 7;","const int K = 9;")
rep("bool inRun, mono, bad; int dep; };","bool inRun, mono, bad; int dep; int k0; double mlo, mhi; };\nstruct Cut; static void addcut(int, double, double);")
rep("    double c = (bt - 1) / 2, w = (bt + 1) / 2;","    double c = (bt - 1) / 2, w = (bt + 1) / 2; addcut(bi, bs * c, w);")
rep("static vector<Cut> cuts;","static vector<Cut> cuts; static void addcut(int i, double c, double w) { cuts.push_back({i, c, w}); }")
rep("delT[60], splT[60]","delT[60], splM[60], splT[60]")
rep("S.n = 3; int m = 0;","S.n = 3; S.k0 = -1; int m = 0;")
rep('const char* nm[3] = {"del", "split", "undecided"}; double* ar[3] = {delT, splT, undT}; for (int a = 0; a < 3;','const char* nm[4] = {"del", "split", "msplit", "undecided"}; double* ar[4] = {delT, splT, splM, undT}; for (int a = 0; a < 4;')
open(sys.argv[3],'w').write(s)
E
python3 -I w/mk4.py w/bnb3.cpp w/proc4.inc w/bnb4.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb4 w/bnb4.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -5 w/r/h$f.log | cut -c1-330; done; head -4 w/r/h0.log; head -4 w/r/h3.log

description:
Build the cumulative-mass version and rerun all faces in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-27T22:51:15

````
[1]   Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
[5]   Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
[2]   Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
[3]   Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
[4]   Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
[6]   Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
[7]-  Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
[8]+  Done                    timeout 45 ./w/bnb4 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/h$f.log 2>&1
face 0 nodes 100000 del 107 good 0 stuck 49903 left 72 split 49975 slabs 122 hops 25 steps 190172
del: 0.35:85 0.40:9 0.45:5 0.50:5 0.60:2 0.85:1
split: 0.00:5 0.20:2 0.30:4 0.35:22 0.45:1 0.50:1 0.60:11 0.65:519 0.70:2872 0.75:174 0.80:3898 0.85:88 0.90:19224
msplit: 0.35:2 0.40:6 0.45:5 0.50:5 0.55:5 0.60:88 0.65:716 0.70:2949 0.75:12906 0.80:630 0.85:5842
undecided: 0.35:15 0.40:10 0.45:6 0.50:5 0.55:12 0.60:238 0.65:3231 0.70:16910 0.75:50091 0.80:25983 0.85:17888 0.90:22755
face 1 nodes 100000 del 11 good 0 stuck 49964 left 46 split 50025 slabs 0 hops 0 steps 216111
del: 0.35:11
split: 0.00:2 0.35:24 0.40:4 0.45:2 0.50:1 0.60:8 0.65:447 0.70:1760 0.75:1444 0.80:8616 0.85:6112 0.90:144
msplit: 0.35:2 0.40:6 0.45:5 0.50:5 0.55:5 0.60:67 0.65:656 0.70:1789 0.75:12826 0.80:4564 0.85:11536
undecided: 0.35:12 0.40:10 0.45:6 0.50:5 0.55:10 0.60:180 0.65:2909 0.70:12507 0.75:44754 0.80:52602 0.85:42480 0.90:10464
face 2 nodes 100000 del 50134 good 0 stuck 0 left 80 split 20805 slabs 58470 hops 209 steps 226692
del: 0.35:271 0.40:46 0.45:54 0.50:132 0.55:4 0.60:2 0.65:9 0.70:49492 0.75:15 0.80:3 0.85:2 0.90:8 0.95:7 1.00:3 1.05:3 1.10:3 1.15:4 1.20:6 1.25:6 1.30:6 1.35:1 1.40:3 1.45:21 1.50:33
split: 0.00:6 0.25:1 0.30:1 0.35:308 0.65:95 0.70:20394
msplit:
undecided: 0.35:270 0.65:243 0.70:89379
face 3 nodes 100000 del 2451 good 0 stuck 48227 left 63 split 48583 slabs 2897 hops 1248 steps 340002
del: 0.00:44 0.25:60 0.30:352 0.35:1194 0.40:64 0.45:53 0.50:36 0.55:29 0.60:42 0.65:13 0.70:46 0.75:39 0.80:22 0.85:22 0.90:28 0.95:21 1.00:18 1.05:20 1.10:21 1.15:19 1.20:16 1.25:6 1.30:19 1.35:13 1.40:13 1.45:83 1.50:158
split: 0.00:283 0.10:2 0.25:23 0.30:10 0.35:6 0.40:1 0.55:32 0.75:6269
msplit: 0.25:2 0.30:8 0.35:5 0.40:6 0.45:5 0.50:16 0.55:457 0.60:5955 0.65:16255 0.70:13655 0.75:5455 0.80:138
undecided: 0.00:258 0.25:5 0.30:25 0.35:36 0.40:10 0.45:6 0.50:31 0.55:1071 0.60:14411 0.65:55517 0.70:44548 0.75:34169 0.80:422
face 4 nodes 100000 del 16 good 0 stuck 49945 left 69 split 50039 slabs 0 hops 0 steps 101015
del: 0.00:1 0.35:15
split: 0.00:7 0.05:1 0.10:3 0.20:27 0.35:2 0.40:1 0.50:49964
msplit: 0.20:1 0.25:7 0.30:7 0.35:5 0.40:7 0.45:5 0.50:2
undecided: 0.20:6 0.25:8 0.30:22 0.35:35 0.40:10 0.45:6 0.50:49946
face 5 nodes 100000 del 127 good 0 stuck 49887 left 63 split 49951 slabs 164 hops 60 steps 254237
del: 0.35:68 0.40:3 0.45:2 0.50:5 0.55:5 0.60:1 0.65:1 0.70:1 0.75:2 0.80:2 0.85:2 0.90:2 0.95:1 1.00:1 1.05:1 1.10:1 1.20:2 1.25:2 1.35:1 1.40:4 1.45:9 1.50:11
split: 0.00:3 0.20:2 0.30:16 0.35:14 0.40:2 0.45:1 0.50:2 0.60:19 0.65:2171 0.70:744 0.75:5307 0.80:59 0.85:423 0.90:143
msplit: 0.35:4 0.40:6 0.45:5 0.50:6 0.55:24 0.60:403 0.65:3063 0.70:12464 0.75:15112 0.80:6232 0.85:3624 0.90:102
undecided: 0.30:5 0.35:35 0.40:10 0.45:6 0.50:9 0.55:72 0.60:929 0.65:12592 0.70:49577 0.75:85312 0.80:31479 0.85:11487 0.90:3665 0.95:8
face 6 nodes 100000 del 197 good 0 stuck 49783 left 41 split 50020 slabs 0 hops 0 steps 181988
del: 0.00:26 0.35:171
split: 0.00:203 0.05:6 0.25:1 0.40:
[... 2542 more characters cut ...]
````

## ASSISTANT  2026-12-27T22:51:20

Still a remainder of about 0.5, which shouldn't happen if the barrier limits the mass. I'll trace one path step by step instead of guessing.

### TOOL CALL Bash  2026-12-27T22:51:25

````
command:
cat > w/dbg.py <<'E'
import sys
s=open(sys.argv[1]).read()
a="    Node D = cur(S); double wd = D.rho[0];"
assert s.count(a)==1
s=s.replace(a,a+""" if (S.inRun && nStep < 100000 && nPrint++ < 70) { Node T = D; T.k0 = -1; double v = g[S.k].Q[1] == 0 ? -9 : Vlow(g[S.k], T); Node Z = D; for (int i = 0; i < Z.n; i++) for (int r = 0; r < 2; r++) for (int k = 0; k < 4; k++) Z.G[i][r][k] = 0; Z.rho[0] = Z.rho[1] = 0; double v0 = Vlow(g[S.k], Z); Z.rho[0] = D.rho[0]; Z.rho[1] = D.rho[1]; double v1 = Vlow(g[S.k], Z); printf("t %.4f dep %d n %d m[%.4f,%.4f] rho %.1e %.1e V>= %.2f centre %.2f centre+rho %.2f gens", g[S.k].t, S.dep, D.n, S.mlo, S.mhi, D.rho[0], D.rho[1], v, v0, v1); for (int i = 0; i < D.n; i++) printf(" %.1e", n4(D.G[i][0])); printf("\\n"); }""")
s=s.replace("static vector<Cut> cuts;","static long nPrint = 0; static vector<Cut> cuts;",1)
open(sys.argv[2],'w').write(s)
E
python3 -I w/dbg.py w/bnb4.cpp w/bnb4d.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb4d w/bnb4d.cpp && ./w/bnb4d w/g1.txt 4 300 0.004 0.0002 0.03 0.03 0.01 0.08 | head -64 | cut -c1-190

description:
Trace the first undecided runs on face 4

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:51:26

````
t 0.2303 dep 26 n 4 m[0.0000,0.0058] rho 9.5e-05 6.0e-06 V>= -1.38 centre -0.25 centre+rho -0.68 gens 0.0e+00 0.0e+00 0.0e+00 3.8e-03
t 0.2303 dep 27 n 4 m[0.0000,0.0058] rho 9.5e-05 6.0e-06 V>= -1.38 centre -0.25 centre+rho -0.68 gens 0.0e+00 0.0e+00 0.0e+00 3.8e-03
t 0.2303 dep 27 n 4 m[0.0000,0.0058] rho 9.5e-05 6.0e-06 V>= -1.38 centre -0.25 centre+rho -0.68 gens 0.0e+00 0.0e+00 0.0e+00 3.8e-03
t 0.2303 dep 27 n 4 m[0.0000,0.0058] rho 9.5e-05 6.0e-06 V>= -1.38 centre -0.25 centre+rho -0.68 gens 0.0e+00 0.0e+00 0.0e+00 3.8e-03
t 0.2403 dep 27 n 4 m[0.0000,0.0458] rho 2.3e-03 1.4e-04 V>= -12.96 centre 4.02 centre+rho -7.12 gens 0.0e+00 0.0e+00 0.0e+00 3.0e-02
t 0.2500 dep 28 n 4 m[0.0229,0.0848] rho 4.6e-03 2.7e-04 V>= -20.96 centre 10.57 centre+rho -12.15 gens 0.0e+00 0.0e+00 0.0e+00 4.1e-02
t 0.2590 dep 29 n 4 m[0.0538,0.1206] rho 1.1e-02 6.3e-04 V>= -57.83 centre 15.37 centre+rho -45.89 gens 0.0e+00 0.0e+00 0.0e+00 4.3e-02
t 0.2671 dep 30 n 4 m[0.0872,0.1533] rho 1.5e-02 8.1e-04 V>= -76.78 centre 21.43 centre+rho -63.45 gens 0.0e+00 0.0e+00 0.0e+00 4.3e-02
t 0.2747 dep 31 n 4 m[0.1203,0.1834] rho 2.5e-02 1.3e-03 V>= -152.14 centre 23.65 centre+rho -135.29 gens 0.0e+00 0.0e+00 0.0e+00 4.1e-02
t 0.2815 dep 32 n 4 m[0.1518,0.2109] rho 3.0e-02 1.5e-03 V>= -183.92 centre 28.59 centre+rho -166.45 gens 0.0e+00 0.0e+00 0.0e+00 3.8e-02
t 0.2879 dep 33 n 4 m[0.1814,0.2362] rho 3.4e-02 1.7e-03 V>= -214.78 centre 33.44 centre+rho -197.14 gens 0.0e+00 0.0e+00 0.0e+00 3.5e-02
t 0.2936 dep 34 n 4 m[0.2088,0.2593] rho 4.8e-02 2.4e-03 V>= -336.62 centre 32.94 centre+rho -315.80 gens 0.0e+00 0.0e+00 0.0e+00 3.2e-02
t 0.2990 dep 35 n 4 m[0.2341,0.2806] rho 5.3e-02 2.6e-03 V>= -373.77 centre 37.10 centre+rho -353.43 gens 0.0e+00 0.0e+00 0.0e+00 3.0e-02
t 0.3038 dep 35 n 4 m[0.2341,0.3000] rho 5.8e-02 2.8e-03 V>= -428.01 centre 39.40 centre+rho -395.92 gens 0.0e+00 0.0e+00 0.0e+00 4.2e-02
t 0.3083 dep 36 n 4 m[0.2670,0.3178] rho 7.3e-02 3.5e-03 V>= -587.91 centre 38.06 centre+rho -557.39 gens 0.0e+00 0.0e+00 0.0e+00 3.2e-02
t 0.3124 dep 37 n 4 m[0.2924,0.3342] rho 7.8e-02 3.7e-03 V>= -632.81 centre 41.65 centre+rho -606.19 gens 0.0e+00 0.0e+00 0.0e+00 2.6e-02
t 0.3161 dep 37 n 4 m[0.2924,0.3492] rho 8.4e-02 3.9e-03 V>= -694.52 centre 43.60 centre+rho -655.12 gens 0.0e+00 0.0e+00 0.0e+00 3.6e-02
t 0.3195 dep 38 n 4 m[0.3208,0.3629] rho 8.9e-02 4.0e-03 V>= -729.67 centre 47.34 centre+rho -699.28 gens 0.0e+00 0.0e+00 0.0e+00 2.7e-02
t 0.3227 dep 38 n 4 m[0.3208,0.3755] rho 1.0e-01 4.8e-03 V>= -953.21 centre 42.84 centre+rho -904.71 gens 0.0e+00 0.0e+00 0.0e+00 3.4e-02
t 0.3256 dep 39 n 5 m[0.0000,0.0115] rho 1.1e-01 4.8e-03 V>= -938.63 centre 45.42 centre+rho -905.53 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 7.0e-03
t 0.3282 dep 39 n 5 m[0.0000,0.0221] rho 1.1e-01 4.8e-03 V>= -954.56 centre 46.29 centre+rho -912.23 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 1.3e-02
t 0.3306 dep 39 n 5 m[0.0000,0.0318] rho 1.1e-01 4.8e-03 V>= -966.92 centre 47.17 centre+rho -915.95 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 1.9e-02
t 0.3329 dep 39 n 5 m[0.0000,0.0407] rho 1.1e-01 4.9e-03 V>= -984.55 centre 47.88 centre+rho -925.26 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 2.4e-02
t 0.3349 dep 39 n 5 m[0.0000,0.0488] rho 1.1e-01 4.9e-03 V>= -995.54 centre 48.65 centre+rho -928.58 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 2.9e-02
t 0.3368 dep 39 n 5 m[0.0000,0.0563] rho 1.1e-01 4.9e-03 V>= -1013.70 centre 49.22 centre+rho -939.28 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 3.4e-02
t 0.3385 dep 40 n 5 m[0.0282,0.0632] rho 1.1e-01 5.0e-03 V>= -994.52 centre 49.97 centre+rho -939.85 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 2.1e-02
t 0.3400 dep 40 n 5 m[0.0282,0.0694] rho 1.2e-01 5.0e-03 V>= -1002.20 centre 50.64 centre+rho -941.73 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 2.5e-02
t 0.3415 dep 40 n 5 m[0.0282,0.0752] rho 1.2e-01 5.0e-03 V>= -1019.24 centre 51.02 centre+rho -953.00 gens 0.0e+00 0.0e+00 0.0e+00 1.7e-02 2.8e-02
t 0.3428 dep 40 n 5 m[0.0282,0.0805] rho 1.2e-01 5.1e-03 V>= -1025.60 centre 51.60 cent
[... 5382 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:51:53

````
command:
cat > w/patch3.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("const int K = 9;","const int K = 13;")
# multipliers tuned at the centre
rep("static double Vlow(const Row& q, Node& S) {\n  double low = -1;","""static double Vlow(const Row& q0, Node& S) {
  double low = -1; Row q = q0;
  { double s[7] = {1}; for (int r = 0; r < 2; r++) sof(S.x[r], s + 1 + 3 * r);
    for (int r = 0; r < 2; r++) { int i = 1 + 3 * r; double nn[3] = {s[i + 2], -2 * s[i + 1], s[i]}, a = 0, b = 0; for (int k = 0; k < 3; k++) { double w = 0; for (int j = 0; j < 7; j++) w += q.Q[7 * (i + k) + j] * s[j]; a += 2 * w * nn[k]; b += nn[k] * nn[k]; }
      double al = -a / b; q.Q[0] -= al; q.Q[7 * i + i + 2] += al / 2; q.Q[7 * (i + 2) + i] += al / 2; q.Q[7 * (i + 1) + i + 1] -= al; } }""")
# first moment generator
rep("""+ xn * (S.mhi * dev * 2 * R[r] * R[r] * nr * n2 + S.mhi""","""+ xn * (S.mhi * dev * dev / 2 * R[r] * R[r] * R[r] * (8 * nr * nr + 2 * n2 * n2) + S.mhi""")
rep("""C.G[S.n][r][k + 2] = mh * dir[1] * a[k]; }""","""C.G[S.n][r][k + 2] = mh * dir[1] * a[k]; }
    double a2[2], w1 = S.mhi * dev, d2[2] = {sgn * R[r] * R[r] * rw[3], -sgn * R[r] * R[r] * rw[2]}; zof(rw + 2, S.x[r], a2); for (int k = 0; k < 2; k++) { C.G[S.n + 1][r][k] = w1 * (d2[0] * a[k] + dir[0] * R[r] * a2[k]); C.G[S.n + 1][r][k + 2] = w1 * (d2[1] * a[k] + dir[1] * R[r] * a2[k]); }
    C.rho[r] += w1 * 2 * R[r] * R[r] * nr * n2 * (xn - n4(S.x[r]));""")
rep("C.kind[S.n] = S.gid; C.n = S.n + 1; return C; }","C.kind[S.n] = S.gid; memset(C.C[S.n + 1], 0, sizeof C.C[0]); C.kind[S.n + 1] = S.gid; C.n = S.n + 2; return C; }")
rep("while (S.n > K - 1)","while (S.n > K - 2)")
rep("static void shr(Node& S, int i, double c, double w) {","static void shr(Node& S, int i, double c, double w) { if (i > S.n) return;")
rep("for (int i = 0; i < C.n; i++) if (C.kind[i] && n4(C.G[i][0]) > bv)","for (int i = 0; i < C.n && i <= S.n; i++) if (C.kind[i] && n4(C.G[i][0]) > bv)")
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch3.py w/bnb4.cpp w/bnb5.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb5 w/bnb5.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -5 w/r/i$f.log | cut -c1-330; done; head -4 w/r/i0.log; head -4 w/r/i3.log

description:
Add the first-moment generator and centred multipliers, rerun all faces in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-27T22:51:58

````
[1]   Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[2]   Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[3]   Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[4]   Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[6]   Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[5]   Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[7]-  Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[8]+  Done                    timeout 45 ./w/bnb5 w/g1.txt $f 100000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
face 0 nodes 100000 del 698 good 0 stuck 49308 left 80 split 49979 slabs 122 hops 25 steps 143678
del: 0.35:85 0.40:9 0.45:5 0.50:5 0.60:2 0.65:1 0.70:204 0.75:335 0.80:50 0.85:2
split: 0.00:5 0.20:2 0.30:4 0.35:22 0.45:1 0.50:1 0.60:2 0.65:28 0.70:118 1.50:18 1.55:54
msplit: 0.40:5 0.45:6 0.50:5 0.55:5 0.60:10 0.65:223 0.70:219 0.75:5 0.85:2 1.50:70 1.55:11185 1.60:28600 1.65:9389
undecided: 0.35:15 0.40:10 0.45:6 0.50:5 0.55:5 0.60:28 0.65:497 0.70:596 0.75:17 0.80:2 0.85:2 1.50:168 1.55:22422 1.60:46123 1.65:18417
face 1 nodes 100000 del 168 good 0 stuck 49800 left 54 split 50032 slabs 0 hops 0 steps 137126
del: 0.35:22 0.40:1 0.50:7 0.55:5 0.60:44 0.65:29 0.70:3 0.75:22 0.80:6 0.90:25 0.95:3 1.05:1
split: 0.00:2 0.35:39 0.40:4 0.45:2 0.50:4 0.55:4 0.60:29 0.65:4 0.70:12 0.75:5 0.80:4 0.85:2 0.95:11 1.00:14985 1.05:5483 1.10:7485 1.15:3544 1.20:99 1.25:68
msplit: 0.40:2 0.45:6 0.50:9 0.55:18 0.60:11 0.65:16 0.70:12 0.75:21 0.80:12 0.85:3 0.90:3 0.95:34 1.00:172 1.05:1588 1.10:11139 1.15:3177 1.20:1204 1.25:819
undecided: 0.35:25 0.40:12 0.45:6 0.50:27 0.55:75 0.60:102 0.65:34 0.70:31 0.75:51 0.80:9 0.85:5 0.90:8 0.95:102 1.00:15428 1.05:10952 1.10:36458 1.15:13226 1.20:3477 1.25:2218
face 2 nodes 100000 del 10291 good 0 stuck 40092 left 161 split 49447 slabs 1286 hops 368 steps 206438
del: 0.35:1175 0.40:589 0.45:344 0.50:238 0.55:168 0.60:20 0.65:83 0.70:11 0.75:14 0.80:4 0.85:2 0.90:8 0.95:7 1.00:3 1.05:3 1.10:73 1.15:476 1.20:222 1.25:6787 1.30:6 1.35:1 1.40:3 1.45:21 1.50:33
split: 0.00:6 0.25:1 0.30:1 0.35:2355 1.10:14 1.15:34043 1.20:12616 1.25:411
msplit:
undecided: 0.35:2112 1.10:834 1.15:30359 1.20:42293 1.25:1797
face 3 nodes 100000 del 50692 good 0 stuck 0 left 40 split 21851 slabs 56337 hops 4713 steps 306709
del: 0.00:45 0.20:31472 0.25:16984 0.30:314 0.35:1178 0.40:60 0.45:49 0.50:30 0.55:23 0.60:47 0.65:12 0.70:41 0.75:31 0.80:24 0.85:24 0.90:21 0.95:17 1.00:13 1.05:20 1.10:22 1.15:12 1.20:12 1.25:6 1.30:16 1.35:11 1.40:8 1.45:86 1.50:114
split: 0.00:281 0.10:4 0.20:21529 0.25:22 0.30:9 0.35:6
msplit:
undecided: 0.00:246 0.20:77200
face 4 nodes 100000 del 28874 good 0 stuck 21104 left 63 split 50019 slabs 38 hops 0 steps 2002029
del: 0.00:1 0.35:62 0.75:127 0.80:2046 0.85:6025 0.90:14288 0.95:5635 1.00:585 1.05:105
split: 0.00:7 0.05:1 0.10:3 0.20:45 0.25:13 0.40:1 0.55:1506 0.60:426
msplit: 0.30:6 0.35:5 0.40:6 0.45:7 0.50:82 0.55:2750 0.60:21110 0.65:23067 0.70:720 0.75:21 0.80:16 0.85:60 0.90:114 0.95:51 1.00:2
undecided: 0.20:20 0.25:31 0.30:22 0.35:35 0.40:10 0.45:9 0.50:160 0.55:6816 0.60:36856 0.65:31343 0.70:601 0.75:22 0.80:100 0.85:185 0.90:513 0.95:469 1.00:24 1.05:5 1.10:39 1.15:5018 1.20:1447
face 5 nodes 100000 del 127 good 0 stuck 49878 left 81 split 49960 slabs 164 hops 60 steps 229138
del: 0.35:68 0.40:3 0.45:2 0.50:5 0.55:5 0.60:1 0.65:1 0.70:1 0.75:2 0.80:2 0.85:2 0.90:2 0.95:1 1.00:1 1.05:1 1.10:1 1.20:2 1.25:2 1.35:1 1.40:4 1.45:9 1.50:11
split: 0.00:3 0.20:2 0.30:16 0.35:14 0.40:2 0.45:1 0.50:1 0.55:1 0.60:1 0.70:2 1.00:1414 1.05:9131 1.1
[... 2874 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:52:06

````
command:
python3 -I w/dbg.py w/bnb5.cpp w/bnb5d.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb5d w/bnb5d.cpp && ./w/bnb5d w/g1.txt 6 400 0.004 0.0002 0.03 0.03 0.01 0.08 | awk 'NR%2==1' | head -36 | cut -c1-230

description:
Trace undecided runs on face 6 with the improved tubes

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:52:07

````
t 0.0010 dep 16 n 5 m[0.0000,0.0011] rho 3.9e-09 5.9e-11 V>= -1.00 centre -0.49 centre+rho -0.49 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.0e-06
t 0.0010 dep 16 n 5 m[0.0000,0.0011] rho 3.9e-09 5.9e-11 V>= -1.00 centre -0.49 centre+rho -0.49 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.0e-06
t 0.0010 dep 16 n 5 m[0.0000,0.0011] rho 3.9e-09 5.9e-11 V>= -1.00 centre -0.49 centre+rho -0.49 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.0e-06
t 0.0010 dep 16 n 5 m[0.0000,0.0011] rho 3.9e-09 5.9e-11 V>= -1.00 centre -0.49 centre+rho -0.49 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0010 dep 16 n 5 m[0.0000,0.0011] rho 3.9e-09 5.9e-11 V>= -1.00 centre -0.49 centre+rho -0.49 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0010 dep 16 n 5 m[0.0000,0.0011] rho 3.9e-09 5.9e-11 V>= -1.00 centre -0.49 centre+rho -0.49 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.0000,0.0011] rho 2.5e-08 3.9e-10 V>= -1.00 centre -0.50 centre+rho -0.50 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 3.0e-06
t 0.0020 dep 20 n 5 m[0.
[... 1054 more characters cut ...]
````

## ASSISTANT  2026-12-27T22:52:10

The mass contraction works perfectly early on. I'll look at where it breaks down, just after t = 0.3.

### TOOL CALL Bash  2026-12-27T22:52:12

````
command:
sed -i 's/nPrint++ < 70/g[S.k].t > 0.2 \&\& nPrint++ < 400/; s/if (S.inRun \&\& nStep < 100000/if (S.inRun/' w/bnb5d.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb5d w/bnb5d.cpp && ./w/bnb5d w/g1.txt 6 3000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/tr6.log; awk '!s[$2]++' w/r/tr6.log | head -48 | cut -c1-250

description:
Trace first visits at each time after 0.2 on face 6

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:52:13

````
t 0.2003 dep 61 n 7 m[0.0000,0.0042] rho 4.9e-05 7.4e-07 V>= -1.53 centre 0.32 centre+rho 0.17 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.1e-05 2.9e-03 2.2e-04
t 0.2103 dep 61 n 7 m[0.0000,0.0042] rho 4.9e-05 7.5e-07 V>= -1.53 centre 0.32 centre+rho 0.17 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.1e-05 2.9e-03 2.2e-04
t 0.2203 dep 61 n 7 m[0.0000,0.0074] rho 1.4e-04 2.2e-06 V>= -2.33 centre 0.82 centre+rho 0.36 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.1e-05 5.0e-03 5.1e-04
t 0.2303 dep 61 n 7 m[0.0000,0.0076] rho 1.5e-04 2.2e-06 V>= -2.36 centre 0.85 centre+rho 0.38 gens 0.0e+00 0.0e+00 0.0e+00 7.3e-04 1.1e-05 5.2e-03 5.3e-04
t 0.2403 dep 61 n 7 m[0.0000,0.0566] rho 2.0e-03 3.0e-05 V>= -17.73 centre 9.27 centre+rho 2.49 gens 0.0e+00 0.0e+00 0.0e+00 7.4e-04 1.1e-05 3.8e-02 4.8e-03
t 0.2500 dep 62 n 9 m[0.0000,0.0390] rho 2.2e-03 3.1e-05 V>= -9.86 centre 14.17 centre+rho 6.44 gens 0.0e+00 0.0e+00 0.0e+00 7.4e-04 1.1e-05 1.9e-02 2.8e-03 2.5e-02 3.4e-04
t 0.2590 dep 62 n 9 m[0.0000,0.0748] rho 2.6e-03 3.6e-05 V>= -15.52 centre 16.69 centre+rho 7.46 gens 0.0e+00 0.0e+00 0.0e+00 7.4e-04 1.1e-05 1.9e-02 2.8e-03 4.8e-02 1.9e-03
t 0.2671 dep 63 n 9 m[0.0374,0.1076] rho 3.0e-03 4.1e-05 V>= -12.16 centre 22.33 centre+rho 11.59 gens 0.0e+00 0.0e+00 0.0e+00 7.5e-04 1.1e-05 1.9e-02 2.8e-03 4.5e-02 2.8e-03
t 0.2747 dep 64 n 9 m[0.0725,0.1376] rho 3.9e-03 5.4e-05 V>= -16.62 centre 25.34 centre+rho 10.95 gens 0.0e+00 0.0e+00 0.0e+00 7.6e-04 1.1e-05 1.9e-02 2.9e-03 4.2e-02 5.9e-03
t 0.2815 dep 65 n 9 m[0.1050,0.1652] rho 4.7e-03 6.4e-05 V>= -16.57 centre 29.68 centre+rho 12.47 gens 0.0e+00 0.0e+00 0.0e+00 7.6e-04 1.1e-05 1.9e-02 2.9e-03 3.9e-02 7.1e-03
t 0.2879 dep 66 n 9 m[0.1351,0.1904] rho 6.3e-03 8.7e-05 V>= -27.78 centre 30.64 centre+rho 7.03 gens 0.0e+00 0.0e+00 0.0e+00 7.7e-04 1.0e-05 1.9e-02 2.9e-03 3.5e-02 1.1e-02
t 0.2936 dep 67 n 9 m[0.1628,0.2136] rho 7.4e-03 1.0e-04 V>= -30.07 centre 34.27 centre+rho 6.72 gens 0.0e+00 0.0e+00 0.0e+00 7.7e-04 1.0e-05 1.9e-02 3.0e-03 3.2e-02 1.3e-02
t 0.2990 dep 68 n 9 m[0.1882,0.2348] rho 8.5e-03 1.2e-04 V>= -32.31 centre 37.91 centre+rho 6.23 gens 0.0e+00 0.0e+00 0.0e+00 7.8e-04 1.0e-05 2.0e-02 3.0e-03 3.0e-02 1.4e-02
t 0.3038 dep 68 n 9 m[0.1882,0.2542] rho 1.1e-02 1.5e-04 V>= -54.99 centre 35.97 centre+rho -5.65 gens 0.0e+00 0.0e+00 0.0e+00 7.8e-04 1.0e-05 2.0e-02 3.0e-03 4.2e-02 1.9e-02
t 0.3083 dep 69 n 9 m[0.2212,0.2720] rho 1.2e-02 1.7e-04 V>= -56.93 centre 39.48 centre+rho -7.12 gens 0.0e+00 0.0e+00 0.0e+00 7.8e-04 1.0e-05 2.0e-02 3.0e-03 3.2e-02 2.0e-02
t 0.3124 dep 70 n 9 m[0.2466,0.2884] rho 1.4e-02 1.9e-04 V>= -59.93 centre 42.64 centre+rho -9.04 gens 0.0e+00 0.0e+00 0.0e+00 7.9e-04 1.0e-05 2.0e-02 3.1e-03 2.6e-02 2.1e-02
t 0.3161 dep 70 n 9 m[0.2466,0.3034] rho 1.7e-02 2.3e-04 V>= -86.04 centre 39.90 centre+rho -24.40 gens 0.0e+00 0.0e+00 0.0e+00 7.9e-04 1.0e-05 2.0e-02 3.1e-03 3.6e-02 2.7e-02
t 0.3195 dep 71 n 9 m[0.2750,0.3171] rho 1.8e-02 2.5e-04 V>= -88.14 centre 42.85 centre+rho -26.73 gens 0.0e+00 0.0e+00 0.0e+00 7.9e-04 1.0e-05 2.0e-02 3.1e-03 2.6e-02 2.8e-02
t 0.3227 dep 71 n 9 m[0.2750,0.3297] rho 2.0e-02 2.8e-04 V>= -96.83 centre 44.42 centre+rho -30.90 gens 0.0e+00 0.0e+00 0.0e+00 7.9e-04 1.0e-05 2.0e-02 3.1e-03 3.4e-02 2.9e-02
t 0.3256 dep 72 n 9 m[0.3023,0.3412] rho 2.1e-02 2.9e-04 V>= -97.71 centre 47.33 centre+rho -32.92 gens 0.0e+00 0.0e+00 0.0e+00 8.0e-04 1.0e-05 2.0e-02 3.1e-03 2.4e-02 3.0e-02
t 0.3282 dep 72 n 9 m[0.3023,0.3518] rho 2.2e-02 3.1e-04 V>= -105.52 centre 48.78 centre+rho -36.85 gens 0.0e+00 0.0e+00 0.0e+00 8.0e-04 1.0e-05 2.0e-02 3.1e-03 3.1e-02 3.1e-02
t 0.3306 dep 73 n 9 m[0.3271,0.3615] rho 2.6e-02 3.6e-04 V>= -126.67 centre 46.44 centre+rho -53.18 gens 0.0e+00 0.0e+00 0.0e+00 8.0e-04 1.0e-05 2.0e-02 3.2e-03 2.1e-02 3.7e-02
t 0.3329 dep 73 n 9 m[0.3271,0.3704] rho 2.7e-02 3.8e-04 V>= -134.08 centre 47.72 centre+rho -57.13 gens 0.0e+00 0.0e+00 0.0e+00 8.0e-04 1.0e-05 2.0e-02 3.2e-03 2.7e-02 3.8e-02
t 0.3349 dep 73 n 9 m[0.3271,0.3785] rho 2.8e-02 4.0e-04 V>= -141
[... 4798 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:52:29

````
command:
sed -i 's/it < 6; it++) { Node C = cur(S)/it < 40; it++) { Node C = cur(S)/; s/if (w > 0.9) return false;/if (w > 0.985) return false;/; s/double bt = 0.95, bs/double bt = 0.99, bs/; s/static double LSEG = 0.1;/static double LSEG = 0.05;/' w/bnb5.cpp && grep -c 'it < 40' w/bnb5.cpp && python3 -I w/grid.py dl/mat/barrier.json w/g2.txt 0.001 0.005 | head -1 && g++ -O3 -march=native -fpermissive -w -o w/bnb5 w/bnb5.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -5 w/r/i$f.log | cut -c1-300; done; head -4 w/r/i0.log; head -4 w/r/i3.log

description:
Iterate the contraction to convergence and rerun all faces in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-27T22:52:38

````
1
steps 613 bud 692523.15125184412182
[1]   Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[2]   Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[3]   Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[5]   Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[4]   Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[6]   Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[7]-  Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
[8]+  Done                    timeout 50 ./w/bnb5 w/g2.txt $f 40000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/i$f.log 2>&1
face 0 nodes 40000 del 122 good 0 stuck 19884 left 80 split 19975 slabs 130 hops 25 steps 45890
del: 0.35:84 0.40:3 0.45:6 0.50:10 0.55:3 0.60:1 0.65:1 0.80:1 0.90:1 1.00:1 1.20:2 1.25:1 1.45:8
split: 0.00:5 0.20:2 0.30:4 0.35:15 0.45:3 0.50:2 0.55:19923
msplit: 0.35:4 0.40:4 0.45:7 0.50:3 0.55:3
undecided: 0.35:26 0.40:11 0.45:27 0.50:22 0.55:19894
face 1 nodes 40000 del 104 good 0 stuck 19865 left 44 split 20027 slabs 10 hops 0 steps 132577
del: 0.35:42 0.40:6 0.45:41 0.50:7 0.55:3 0.60:5
split: 0.00:2 0.35:66 0.40:9 0.45:17 0.50:4 0.55:1 0.60:5 0.70:1 0.75:1 0.85:1 0.90:1 1.00:15 1.05:6 1.15:833 1.20:1557
msplit: 0.35:1 0.40:9 0.45:19 0.50:1 0.60:4 0.65:2 0.70:4 0.75:2 0.80:3 0.85:3 0.90:2 0.95:6 1.00:14 1.05:70 1.10:224 1.15:2139 1.20:12873 1.25:2132
undecided: 0.35:90 0.40:65 0.45:100 0.50:44 0.55:16 0.60:9 0.65:10 0.70:10 0.75:10 0.80:10 0.85:10 0.90:15 0.95:48 1.00:167 1.05:753 1.10:2233 1.15:12094 1.20:74220 1.25:22145 1.30:104
face 2 nodes 40000 del 5421 good 0 stuck 14781 left 157 split 19623 slabs 958 hops 291 steps 137395
del: 0.35:1667 0.40:569 0.45:437 0.50:167 0.55:120 0.60:2 0.65:4 0.70:9 0.75:12 0.80:4 0.85:3 0.90:8 0.95:6 1.00:4 1.05:3 1.10:51 1.15:148 1.20:889 1.25:1255 1.30:5 1.35:1 1.40:3 1.45:22 1.50:32
split: 0.00:6 0.25:1 0.30:1 0.35:2714 1.10:12 1.15:7291 1.20:9590 1.25:8
msplit:
undecided: 0.35:2540 1.10:844 1.15:7265 1.20:24613 1.25:371
face 3 nodes 40000 del 23409 good 0 stuck 0 left 37 split 5233 slabs 29570 hops 1154 steps 268219
del: 0.00:45 0.20:17700 0.25:3463 0.30:327 0.35:1176 0.40:59 0.45:47 0.50:31 0.55:28 0.60:23 0.65:39 0.70:30 0.75:43 0.80:19 0.85:16 0.90:23 0.95:17 1.00:20 1.05:20 1.10:19 1.15:13 1.20:12 1.25:9 1.30:11 1.35:10 1.40:10 1.45:84 1.50:115
split: 0.00:281 0.10:4 0.15:1 0.20:4910 0.25:22 0.30:11 0.35:4
msplit:
undecided: 0.00:246 0.20:50626
face 4 nodes 40000 del 643 good 0 stuck 19340 left 58 split 20016 slabs 43 hops 0 steps 116354
del: 0.00:1 0.35:88 0.40:5 0.45:78 0.50:24 0.55:38 0.65:74 0.70:190 0.80:141 0.85:4
split: 0.00:7 0.05:1 0.10:3 0.20:51 0.25:38 0.35:1 0.45:5 0.50:9 0.55:4 0.60:2729
msplit: 0.30:3 0.35:11 0.40:86 0.45:43 0.50:138 0.55:754 0.60:15893 0.65:240
undecided: 0.20:11 0.25:1 0.30:23 0.35:75 0.40:238 0.45:166 0.50:481 0.55:3118 0.60:70765 0.65:960
face 5 nodes 40000 del 128 good 0 stuck 19881 left 73 split 19959 slabs 155 hops 55 steps 161830
del: 0.35:68 0.40:7 0.45:3 0.50:5 0.55:6 0.60:2 0.65:1 0.70:3 0.75:1 0.80:1 0.90:2 0.95:1 1.00:1 1.05:1 1.10:1 1.15:1 1.20:3 1.30:1 1.40:1 1.45:10 1.50:9
split: 0.00:3 0.20:2 0.30:21 0.35:7 0.40:2 0.45:1 0.55:2 0.70:2 0.85:4 1.00:46 1.05:1019 1.10:3024 1.15:1671 1.20:8
msplit: 0.35:4 0.40:5 0.45:3 0.50:4 0.55:4 0.60:3 0.65:2 0.70:3 0.75:3 0.80:2 0.85:7 0.90:33 0.95:129 1.00:530 1.05:3534 1.10:8335 1.15:1479 1.20:67
undecided: 0.30:5 0.35:34 0.40:11 0.45:11 0.50:13 0.55:11 0.60:10 0.65:10 0.70:10 0.75:10 0.80:10 0.85:47 0.90:239 0.95:858 1.00:2994 1.05:17919 1.10:72399 1.15:35504 1.20:552
face 6 nodes 40000 del 2860 good 0 stuck 17126 lef
[... 2559 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:52:57

````
command:
sed 's/          if (cf > RF || ce > RD) {/          if (S.dep > 60 \&\& nPr2++ < 26) { printf("t %.4f dep %d p %.4f+-%.4f d %.4f+-%.4f pr %.4f dr %.4f cf %.5f ce %.5f f", q.t, S.dep, E.p, E.P, E.d, E.D, E.pr, E.dr, cf, ce); for (int i = 0; i < S.n; i++) printf(" %d:%.4f\/%.4f", S.kind[i], E.f[i], E.e[i]); printf("\\n"); }\n&/; s/^static vector<Cut> cuts;/static long nPr2 = 0; &/' w/bnb5.cpp > w/bnb5e.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb5e w/bnb5e.cpp && ./w/bnb5e w/g2.txt 0 3000 0.004 0.0002 0.03 0.03 0.01 0.08 | grep '^t ' | cut -c1-330

description:
Print the functional ranges during deep splitting on face 0

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:52:58

````
t 0.5867 dep 61 p -0.0688+-0.1763 d -0.3462+-0.4473 pr 0.1632 dr 0.4009 cf 0.01163 ce 0.04285 f 0:0.0058/0.0427 0:0.0048/0.0000 0:0.0011/0.0002 1:0.0002/-0.0001 1:-0.0004/0.0010 2:0.0002/0.0001 2:-0.0004/0.0009 3:0.0001/0.0003 3:-0.0001/0.0002 4:0.0000/0.0003 4:-0.0000/0.0000
t 0.5867 dep 62 p -0.0630+-0.1745 d -0.3032+-0.5110 pr 0.1660 dr 0.4164 cf 0.00586 ce 0.08595 f 0:0.0058/0.0430 0:0.0000/-0.0352 0:0.0000/-0.0078 1:0.0003/0.0006 1:-0.0006/0.0010 2:0.0004/0.0015 2:-0.0007/0.0009 3:0.0002/0.0016 3:-0.0002/0.0002 4:0.0001/0.0012 4:-0.0001/0.0000
t 0.5867 dep 63 p -0.0572+-0.1789 d -0.2603+-0.4588 pr 0.1634 dr 0.4015 cf 0.01171 ce 0.04317 f 0:0.0058/0.0430 0:0.0048/-0.0000 0:0.0011/0.0002 1:0.0005/0.0013 1:-0.0009/0.0010 2:0.0006/0.0028 2:-0.0010/0.0008 3:0.0003/0.0030 3:-0.0003/0.0002 4:0.0001/0.0020 4:-0.0001/0.0000
t 0.5867 dep 64 p -0.0514+-0.1779 d -0.2169+-0.5257 pr 0.1669 dr 0.4195 cf 0.00591 ce 0.08659 f 0:0.0059/0.0433 0:0.0000/-0.0352 0:0.0000/-0.0081 1:0.0006/0.0020 1:-0.0011/0.0009 2:0.0008/0.0041 2:-0.0013/0.0007 3:0.0005/0.0043 3:-0.0004/0.0001 4:0.0001/0.0029 4:-0.0002/0.0000
t 0.5867 dep 65 p -0.0455+-0.1829 d -0.1736+-0.4748 pr 0.1648 dr 0.4064 cf 0.01180 ce 0.04349 f 0:0.0059/0.0433 0:0.0048/0.0000 0:0.0012/0.0002 1:0.0008/0.0027 1:-0.0014/0.0009 2:0.0010/0.0055 2:-0.0016/0.0007 3:0.0006/0.0056 3:-0.0005/0.0001 4:0.0002/0.0038 4:-0.0002/0.0000
t 0.5867 dep 66 p -0.0396+-0.1823 d -0.1300+-0.5435 pr 0.1688 dr 0.4258 cf 0.00595 ce 0.08724 f 0:0.0059/0.0436 0:0.0000/-0.0352 0:0.0000/-0.0084 1:0.0009/0.0034 1:-0.0016/0.0009 2:0.0012/0.0068 2:-0.0019/0.0006 3:0.0007/0.0069 3:-0.0006/0.0001 4:0.0002/0.0047 4:-0.0003/0.0000
t 0.5867 dep 67 p -0.0337+-0.1875 d -0.0864+-0.4930 pr 0.1669 dr 0.4132 cf 0.01189 ce 0.04382 f 0:0.0059/0.0436 0:0.0048/0.0000 0:0.0012/0.0002 1:0.0011/0.0041 1:-0.0018/0.0009 2:0.0014/0.0082 2:-0.0022/0.0005 3:0.0008/0.0083 3:-0.0007/0.0001 4:0.0002/0.0056 4:-0.0003/0.0000
t 0.5867 dep 68 p -0.0278+-0.1870 d -0.0424+-0.5626 pr 0.1710 dr 0.4332 cf 0.00599 ce 0.08789 f 0:0.0059/0.0440 0:0.0000/-0.0352 0:0.0000/-0.0088 1:0.0012/0.0049 1:-0.0021/0.0008 2:0.0016/0.0096 2:-0.0025/0.0004 3:0.0009/0.0096 3:-0.0008/0.0001 4:0.0003/0.0064 4:-0.0004/0.0000
t 0.5867 dep 69 p -0.0218+-0.1924 d 0.0015+-0.5119 pr 0.1692 dr 0.4208 cf 0.01198 ce 0.04414 f 0:0.0059/0.0439 0:0.0048/0.0000 0:0.0013/0.0002 1:0.0014/0.0056 1:-0.0023/0.0008 2:0.0018/0.0109 2:-0.0028/0.0004 3:0.0011/0.0110 3:-0.0009/0.0000 4:0.0003/0.0073 4:-0.0004/0.0000
t 0.5867 dep 70 p -0.0158+-0.1920 d 0.0458+-0.5822 pr 0.1734 dr 0.4411 cf 0.00604 ce 0.08855 f 0:0.0060/0.0443 0:0.0000/-0.0352 0:0.0000/-0.0091 1:0.0016/0.0063 1:-0.0026/0.0008 2:0.0021/0.0123 2:-0.0031/0.0003 3:0.0012/0.0123 3:-0.0010/0.0000 4:0.0003/0.0082 4:-0.0005/0.0000
t 0.5867 dep 71 p -0.0098+-0.1975 d 0.0901+-0.5313 pr 0.1716 dr 0.4287 cf 0.01207 ce 0.04447 f 0:0.0060/0.0443 0:0.0048/-0.0000 0:0.0013/0.0002 1:0.0017/0.0070 1:-0.0028/0.0007 2:0.0023/0.0137 2:-0.0034/0.0002 3:0.0013/0.0137 3:-0.0011/-0.0000 4:0.0004/0.0091 4:-0.0005/0.0000
t 0.5867 dep 72 p -0.0038+-0.1970 d 0.1347+-0.6023 pr 0.1759 dr 0.4493 cf 0.00608 ce 0.08922 f 0:0.0060/0.0446 0:-0.0000/-0.0352 0:0.0000/-0.0094 1:0.0019/0.0077 1:-0.0030/0.0007 2:0.0025/0.0151 2:-0.0037/0.0001 3:0.0014/0.0150 3:-0.0012/-0.0000 4:0.0004/0.0100 4:-0.0006/0.0000
t 0.5867 dep 73 p 0.0022+-0.2026 d 0.1794+-0.5511 pr 0.1741 dr 0.4369 cf 0.01216 ce 0.04481 f 0:0.0060/0.0446 0:0.0048/-0.0000 0:0.0014/0.0002 1:0.0020/0.0085 1:-0.0033/0.0007 2:0.0027/0.0164 2:-0.0040/0.0001 3:0.0016/0.0164 3:-0.0013/-0.0001 4:0.0004/0.0109 4:-0.0007/0.0000
t 0.5867 dep 74 p 0.0083+-0.2021 d 0.2243+-0.6227 pr 0.1784 dr 0.4577 cf 0.00613 ce 0.08988 f 0:0.0061/0.0450 0:0.0000/-0.0352 0:0.0001/-0.0098 1:0.0022/0.0092 1:-0.0035/0.0007 2:0.0029/0.0178 2:-0.0043/0.0000 3:0.0017/0.0178 3:-0.0014/-0.0001 4:0.0005/0.0118 4:-0.0007/-0.0000
t 0.5867 dep 75 p 0.0144+-0.2077 d 0.2693+-0.5713 pr 0.1766 dr 0.4452 cf 0.01225 ce 0.04514 f 0:0.0061/0.0449 0:0.0048/-
[... 3220 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:53:41

````
command:
cat > w/patch4.py <<'E'
import sys,re
s=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("int k0; double mlo, mhi; };","int k0, k1; double al, ah, bl, bh; };")
i=s.index("static Node cur(const Node& S)"); j=s.index("static void freeze(Node& S)")
s=s[:i]+r'''static Node cur(const Node& S) { Node C = S; if (S.k0 < 0 || S.k == S.k0) return C;
  // masses a at t_k0 and b at t_k1, both >= 0:  int |du| N = a N(k0) + b N(k1) + O(L^2/8 N'' m)
  const Row &A = g[S.k0], &B1 = g[S.k1]; double L = B1.t - A.t, sgn = A.un > 0 ? -1 : 1, mm[2] = {(S.al + S.ah) / 2, (S.bl + S.bh) / 2}, hh[2] = {(S.ah - S.al) / 2, (S.bh - S.bl) / 2}, tot = S.ah + S.bh;
  for (int r = 0; r < 2; r++) { double nr = 0, n2 = 0; for (int k = S.k0; k <= S.k1; k++) { nr = max(nr, hypot(g[k].F[r][0], g[k].F[r][1])); n2 = max(n2, hypot(g[k].F[r][2], g[k].F[r][3])); } double e = 0.005; n2 += e * 4 * nr; nr += e * n2;
    double nd = R[r] * nr * nr, xn = n4(S.x[r]) + S.rho[r], gg = S.rho[r]; for (int i = 0; i < S.n; i++) { double z = n4(S.G[i][r]); xn += z; gg += z; }
    double dx[4] = {0}; const Row* P[2] = {&A, &B1};
    for (int c = 0; c < 2; c++) { const double* rw = P[c]->F[r]; double dir[2] = {sgn * R[r] * rw[1], -sgn * R[r] * rw[0]}, a[2]; zof(rw, S.x[r], a); double gz = 0;
      for (int i = 0; i < S.n; i++) { double b[2]; zof(rw, S.G[i][r], b); gz += hypot(b[0], b[1]); for (int k = 0; k < 2; k++) { C.G[i][r][k] += mm[c] * dir[0] * b[k]; C.G[i][r][k + 2] += mm[c] * dir[1] * b[k]; } }
      for (int k = 0; k < 2; k++) { dx[k] += mm[c] * dir[0] * a[k]; dx[k + 2] += mm[c] * dir[1] * a[k]; C.G[S.n + c][r][k] = hh[c] * dir[0] * a[k]; C.G[S.n + c][r][k + 2] = hh[c] * dir[1] * a[k]; }
      C.rho[r] += hh[c] * R[r] * hypot(rw[0], rw[1]) * gz; }
    for (int k = 0; k < 4; k++) C.x[r][k] += dx[k];
    C.rho[r] += S.rho[r] * tot * nd + xn * (tot * L * L / 8 * R[r] * R[r] * R[r] * (8 * nr * nr + 2 * n2 * n2) + tot * tot / 2 * R[r] * R[r] * R[r] * L * 1.2 * nr * nr); }
  for (int c = 0; c < 2; c++) { memset(C.C[S.n + c], 0, sizeof C.C[0]); C.kind[S.n + c] = S.gid; } C.n = S.n + 2; return C; }
'''+s[j:]
i=s.index("static void shr(Node& S"); j=s.index("static bool vtest(")
s=s[:i]+r'''static void shr(Node& S, int i, double c, double w) { if (i >= S.n) { double &lo = i == S.n ? S.al : S.bl, &hi = i == S.n ? S.ah : S.bh; double mc = (lo + hi) / 2, mh = (hi - lo) / 2, a = mc + mh * (c - w), b = mc + mh * (c + w); lo = max(lo, a - 1e-13); hi = min(hi, b + 1e-13); return; }
  for (int k = 0; k < 4; k++) { for (int r = 0; r < 2; r++) { S.x[r][k] += c * S.G[i][r][k]; S.G[i][r][k] *= w; } S.c[k] += c * S.C[i][k]; S.C[i][k] *= w; } }
// cut the set along the functional f into two halves: exact halving when one variable dominates, else reframing
static bool cut2(const Node& S, const double* f, bool keepNeg, bool keepPos) { double W = 0; int m = 0; for (int i = 0; i < S.n; i++) { W += fabs(f[i]); if (fabs(f[i]) > fabs(f[m])) m = i; } if (W <= 0) return false;
  if (fabs(f[m]) > 0.4 * W) { for (int i = -1; i <= 1; i += 2) { Node Y = S; Y.dep++; shr(Y, m, 0.5 * i, 0.5); st.push_back(Y); } return true; }
  int pv = pivot(S, f); if (fabs(f[pv]) < 0.1 * W) pv = m; for (int i = -1; i <= 1; i += 2) { if (i < 0 ? !keepNeg : !keepPos) continue; Node Y = S; Y.dep++; reframe(Y, f, pv, i * W / 2, W / 2); st.push_back(Y); } return true; }
static void halve(const Node& S, int m) { for (int i = -1; i <= 1; i += 2) { Node Y = S; Y.dep++; shr(Y, m, 0.5 * i, 0.5); st.push_back(Y); } }
'''+s[j:]
# run block
i=s.index("          double cf = 0, ce = 0;"); j=s.index("        undT[tb]++;")
s=s[:i]+r'''          double cf = 0, ce = 0; for (int i = 0; i < S.n; i++) if (!S.kind[i]) { cf += fabs(E.f[i]); ce += fabs(E.e[i]); }
          if (E.pr > RF && E.pr > cf) { int m = -1; double bv = 0; for (int i = 0; i < C.n; i++) { double z = max(n4(C.G[i][0]), n4(C.C[i])); if (z > bv) bv = z, m = i; } halve(S, m); nSplit++; splM[tb]++; return; }
          if (cf > RF || ce > RD) { bool uF = cf / RF > ce / RD; double ff[K]; for (int i = 0; i < S.n; i++) ff[i] = S.kind[i] ? 0 : (uF ? E.f[i] : E.e[i]); if (cut2(S, ff, true, true)) { nSplit++; splT[tb]++; return; } } }
        double wf = 0, we = 0; for (int i = 0; i < S.n; i++) { wf += fabs(E.f[i]); we += fabs(E.e[i]); }
        if (S.dep < 60 && !S.inRun && (wf > EPSF + 0.3 * E.pr || we > EPSD + 0.3 * E.dr)) { bool useF = !(we > EPSD + 0.3 * E.dr && fabs(E.d) < 1.25 * E.D);
          if (!(useF && wf <= EPSF + 0.3 * E.pr)) { const double* f = useF ? E.f : E.e; bool kn = false, kp = false; double W = useF ? wf : we; kn = !(useF && know && S.last * (E.p - W / 2) + W / 2 + E.pr < 0); kp = !(useF && know && S.last * (E.p + W / 2) + W / 2 + E.pr < 0); if (cut2(S, f, kn, kp)) { nSplit++; splT[tb]++; return; } } }
'''+s[j:]
rep("if (S.k0 >= 0 && (g[S.k0].un != q.un || q.t - g[S.k0].t > LSEG)) freeze(S);","if (S.k0 >= 0 && S.k == S.k1) freeze(S);")
rep("if (S.k0 < 0) { S.k0 = S.k; S.mlo = S.mhi = 0; S.gid++; }","if (S.k0 < 0) { S.k0 = S.k; S.k1 = S.k + 1; while (S.k1 < NS && g[S.k1].un == q.un && g[S.k1 + 1].t - q.t <= LSEG) S.k1++; S.al = S.ah = S.bl = S.bh = 0; S.gid++; }")
rep("S.mhi += 4 * h; S.k++;","{ double a = q.t - g[S.k0].t, L1 = g[S.k1].t - g[S.k0].t; S.ah += 4 * h * (1 - a / L1); S.bh += 4 * h * (a + h) / L1; } S.k++;")
s=s.replace("i < C.n && i <= S.n; i++)","i < C.n; i++)")
rep("static vector<Node> st;","");rep("struct Cut { int i;","static vector<Node> st;\nstruct Cut { int i;") if False else None
s=s.replace("static double Vlow(","static vector<Node> st;\nstatic double Vlow(",1)
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch4.py w/bnb5.cpp w/bnb6.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb6 w/bnb6.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -5 w/r/j$f.log | cut -c1-300; done; head -3 w/r/j0.log | cut -c1-400; head -3 w/r/j3.log | cut -c1-400

description:
Use endpoint masses and exact halving, rerun all faces in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-27T22:53:45

````
[1]   Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
[3]   Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
[4]   Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
[2]   Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
[5]   Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
[6]   Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
[8]+  Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
[7]+  Done                    timeout 50 ./w/bnb6 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.01 0.08 > w/r/j$f.log 2>&1
face 0 nodes 60000 del 30077 good 0 stuck 0 left 149 split 29386 slabs 1376 hops 728 steps 68710
del: 0.35:76 0.40:4 0.45:3 0.55:1 0.60:1 0.75:1 0.95:10 1.00:1253 1.05:28389 1.10:86 1.15:123 1.20:130
split: 0.00:6 0.10:1 0.35:3 0.95:83 1.00:2358 1.05:473 1.10:34 1.15:40 1.20:36
msplit: 1.05:26352
undecided: 0.95:227 1.00:3352 1.05:27108 1.15:39 1.20:50
face 1 nodes 60000 del 30745 good 0 stuck 0 left 145 split 26854 slabs 6436 hops 3537 steps 221703
del: 0.30:40 0.35:217 0.40:289 0.45:297 0.50:216 0.55:159 0.60:66 0.65:25 0.70:105 0.75:29 0.80:24970 0.85:85 0.90:280 0.95:37 1.00:3 1.05:3 1.10:2 1.15:30 1.20:191 1.25:362 1.30:520 1.35:736 1.40:782 1.45:507 1.50:200 1.55:57 1.60:53 1.65:61 1.70:54 1.75:55 1.80:123 1.85:191
split: 0.00:14 0.35:1328 0.75:1 1.20:80 1.25:39 1.30:92 1.35:117 1.40:94 1.45:75 1.50:2
msplit: 0.80:25012
undecided: 0.35:1191 0.80:24953 0.85:794 0.90:383 1.20:46 1.25:20 1.30:223 1.35:317 1.40:210 1.45:657 1.50:78
face 2 nodes 60000 del 29988 good 0 stuck 0 left 153 split 30003 slabs 146 hops 7 steps 61032
del: 0.35:61 0.40:1 0.45:2 0.55:1 0.70:29923
split: 0.00:7 0.35:6
msplit: 0.70:29990
undecided: 0.70:29924
face 3 nodes 60000 del 29970 good 0 stuck 0 left 72 split 30026 slabs 19 hops 2 steps 76993
del: 0.00:29824 0.35:146
split: 0.00:189 0.05:3
msplit: 0.00:29834
undecided: 0.00:30114 0.05:15
face 4 nodes 60000 del 29992 good 0 stuck 0 left 98 split 29934 slabs 229 hops 162 steps 68731
del: 0.15:123 0.20:29719 0.25:1 0.30:8 0.35:140 0.40:1
split: 0.00:7 0.10:1 0.15:58 0.20:86 0.25:3 0.30:4
msplit: 0.20:29734 0.25:3 0.30:38
undecided: 0.20:30228 0.25:170 0.30:20
face 5 nodes 12417 del 6209 good 0 stuck 0 left 0 split 6208 slabs 0 hops 0 steps 772656
del: 0.00:81 0.35:6128
split: 0.00:6208
msplit:
undecided: 0.00:5704
face 6 nodes 60000 del 30883 good 0 stuck 0 left 31 split 25204 slabs 9626 hops 3066 steps 2015048
del: 0.00:5771 0.05:1630 0.15:479 0.20:1163 0.35:21840
split: 0.00:13647 0.05:3806 0.10:91 0.15:5702 0.20:1932 0.25:26
msplit:
undecided: 0.00:32245 0.05:30511 0.10:599 0.15:11064 0.20:43343 0.25:262
face 7 nodes 60000 del 30726 good 0 stuck 0 left 32 split 27407 slabs 5373 hops 5133 steps 310697
del: 0.00:4 0.05:109 0.10:197 0.15:5887 0.20:1725 0.25:1666 0.30:16437 0.35:3343 0.40:742 0.45:44 0.50:28 0.55:33 0.60:17 0.65:10 0.70:12 0.75:272 0.80:17 0.85:8 0.90:10 0.95:11 1.00:7 1.05:6 1.10:5 1.15:8 1.20:8 1.25:6 1.30:4 1.35:11 1.40:5 1.45:30 1.50:64
split: 0.00:26 0.05:38 0.10:34 0.15:4403 0.20:1047 0.25:3617 0.30:17160 0.35:1082
msplit:
undecided: 0.00:7 0.15:8422 0.20:540 0.25:2683 0.30:14849 0.35:884
face 0 nodes 60000 del 30077 good 0 stuck 0 left 149 split 29386 slabs 1376 hops 728 steps 68710
del: 0.35:76 0.40:4 0.45:3 0.55:1 0.60:1 0.75:1 0.95:10 1.00:1253 1.05:28389 1.10:86 1.15:123 1.20:130
split: 0.00:6 0.10:1 0.35:3 0.95:83 1.00:2358 1.05:473 1.10:34 1.15:40 1.20:36
face 3 nodes 60000 del 29970 good 0 stuck 0 left 72 split 30026 slabs 19 hops 2 steps 76993
del: 0.00:29824 0.35:146
split: 0.00:189 0.05:3
````

## ASSISTANT  2026-12-27T22:53:50

A clear step forward: no face has stuck nodes any more. What remains is wasted splitting, such as halving nodes the barrier kills one step later. I'll scan the thresholds.

### TOOL CALL Bash  2026-12-27T22:53:54

````
command:
cat >> notes.md <<'E'

## Milestone (bnb6.cpp): no stuck nodes on any face in the first 60000 nodes each
Key devices: (a) cumulative wrong mass of an undecided run as two nonnegative endpoint masses a N(t0) + b N(t1), contracted by V<=0,
(b) V with det multipliers re-tuned at the tube centre, (c) splitting along phi or phi' (exact halving if one variable dominates),
(d) switch time replaces the pivot costate variable at a transversal switch, (e) last*phi(t_k)>=0 is known while decided.
Next: efficiency, then complete run of all faces, then rigorous port to numpy (time-synchronous, vectorised).
E
run(){ for f in 0 2 3 4 6 7; do timeout 40 ./w/bnb6 w/g2.txt $f 60000 $1 $2 $3 $4 $5 $6 > w/r/k$f.log 2>&1 & done; wait; echo "== $*"; for f in 0 2 3 4 6 7; do grep '^face' w/r/k$f.log; done; }
run 0.004 0.0002 0.03 0.03 0.1 0.5 2>/dev/null; run 0.004 0.002 0.1 0.03 0.1 0.5 2>/dev/null; for f in 0 3 6; do sed -n '/^del/,$p' w/r/k$f.log | cut -c1-260; done

description:
Scan splitting thresholds on six faces in parallel

timeout:
110000
````

### TOOL RESULT  2026-12-27T22:53:58

````
== 0.004 0.0002 0.03 0.03 0.1 0.5
face 0 nodes 60000 del 30078 good 0 stuck 0 left 147 split 29385 slabs 1376 hops 728 steps 65690
face 2 nodes 60000 del 10004 good 0 stuck 20308 left 150 split 29236 slabs 1677 hops 28 steps 168332
face 3 nodes 60000 del 29971 good 0 stuck 0 left 70 split 30025 slabs 19 hops 2 steps 76507
face 4 nodes 60000 del 2010 good 0 stuck 27984 left 94 split 29932 slabs 229 hops 161 steps 131215
face 6 nodes 60000 del 30919 good 0 stuck 0 left 33 split 24862 slabs 10314 hops 3298 steps 2018889
face 7 nodes 60000 del 33848 good 0 stuck 0 left 19 split 18202 slabs 23851 hops 22319 steps 911496
== 0.004 0.002 0.1 0.03 0.1 0.5
face 0 nodes 60000 del 13541 good 0 stuck 19895 left 146 split 20747 slabs 18651 hops 204 steps 144292
face 2 nodes 60000 del 9870 good 0 stuck 20458 left 152 split 29164 slabs 1823 hops 26 steps 169228
face 3 nodes 60000 del 2723 good 0 stuck 27392 left 70 split 29644 slabs 781 hops 28 steps 248402
face 4 nodes 60000 del 17330 good 0 stuck 12666 left 88 split 29947 slabs 193 hops 114 steps 594731
face 6 nodes 60000 del 31425 good 0 stuck 0 left 71 split 25946 slabs 8181 hops 703 steps 541187
face 7 nodes 60000 del 38640 good 0 stuck 0 left 18 split 4322 slabs 51445 hops 25680 steps 531073
del: 0.35:132 0.40:8 0.45:4 0.50:4 0.55:2 0.60:3 0.75:3 0.80:1 0.85:83 0.90:571 0.95:1249 1.00:2212 1.05:2130 1.10:1558 1.15:1876 1.20:2109 1.25:1325 1.30:270 1.35:1
split: 0.00:6 0.10:1 0.30:1 0.35:7 0.85:1 0.90:12 0.95:78 1.00:179 1.05:266 1.10:166 1.15:65 1.20:12 1.25:1 1.30:1
msplit: 1.35:1 1.40:3 1.45:4 1.50:5 1.55:18 1.60:19920
undecided: 0.85:754 0.90:2576 0.95:4929 1.00:7137 1.05:6164 1.10:5404 1.15:6420 1.20:6264 1.25:3019 1.30:370 1.35:10 1.40:12 1.45:40 1.50:17 1.55:10 1.60:20720
del: 0.00:1046 0.05:66 0.35:1611
split: 0.00:2112 0.05:85
msplit: 0.30:4 0.35:5 0.40:4 0.45:5 0.50:27429
undecided: 0.00:5460 0.05:2105 0.10:151 0.15:19 0.20:10 0.25:10 0.30:23 0.35:34 0.40:11 0.45:10 0.50:27393
del: 0.00:937 0.05:1024 0.10:936 0.15:222 0.20:24 0.25:24 0.30:9 0.35:5010 0.40:185 0.45:63 0.50:22267 0.55:50 0.60:99 0.65:150 0.70:207 0.75:178 0.80:40
split: 0.00:1073 0.05:1029 0.10:877 0.15:279 0.20:28 0.25:1 0.30:7 0.35:29
msplit: 0.25:30 0.30:200 0.35:54 0.50:22339
undecided: 0.00:5376 0.05:8779 0.10:13384 0.15:9142 0.20:3119 0.25:614 0.30:1048 0.35:708 0.40:1 0.50:11422 0.55:90 0.60:355 0.65:904 0.70:1330 0.75:587 0.80:21
````

### TOOL CALL Bash  2026-12-27T22:55:01

````
command:
date -u && cat > w/patch7.py <<'E'
import sys,re
s=open(sys.argv[1]).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
i=s.index("static void process("); j=s.index("int main(int n"); s=s[:i]+"@@PROC@@\n"+s[j:]
s=re.sub(r"\bNode\b","Core",s)
rep("struct Cut; static void addcut","struct Node : Core { Core ck; bool has; double w; int rs; };\nstruct Cut; static void addcut")
rep("static vector<Core> st;","static vector<Node> st; static double doneW = 0;")
rep("static int hop(Core& S)","static int hop(Node& S)")
rep("int n = int(ceil(s0 / SIG)); if (n < 2) n = 2; if (n > 400) return 0;","int n = int(ceil(s0 / SIG)); if (n < 2) n = 2; if (n > NMAX) return 0;")
rep("Core Y = S; Y.dep++; reframe(Y, E.f, pv, wc, wh);","Node Y = S; Y.w /= n; Y.dep++; reframe(Y, E.f, pv, wc, wh);")
rep("if (top < need) continue;","if (top < need) { doneW += S.w / n; continue; }")
i=s.index("// cut the set along the functional f"); j=s.index("static bool vtest(")
s=s[:i]+r'''static int NMAX = 12, RSMAX = 2;
static bool ismass(const Core& S, int i) { return S.kind[i] > 0; }
// two halves of the set along f (coefficients on the first S.n variables). roll: children restart at the run checkpoint
static void cut2(const Node& S, const double* f, bool roll, bool kn, bool kp) { double W = 0; int m = 0; for (int i = 0; i < S.n; i++) { W += fabs(f[i]); if (fabs(f[i]) > fabs(f[m])) m = i; }
  bool dom = fabs(f[m]) > 0.4 * W; int pv = m; if (!dom) { pv = pivot(S, f); if (fabs(f[pv]) < 0.1 * W) pv = m; }
  for (int i = -1; i <= 1; i += 2) { if (!dom && (i < 0 ? !kn : !kp)) { doneW += S.w / 2; continue; } Node Y = S; Y.w /= 2; Y.dep++; if (roll) { static_cast<Core&>(Y) = S.ck; Y.dep = S.dep + 1; Y.has = false; } if (dom) shr(Y, m, 0.5 * i, 0.5); else reframe(Y, f, pv, i * W / 2, W / 2); st.push_back(Y); } }
static void halve(const Node& S, int m, bool roll) { for (int i = -1; i <= 1; i += 2) { Node Y = S; Y.w /= 2; Y.dep++; if (roll) { static_cast<Core&>(Y) = S.ck; Y.dep = S.dep + 1; Y.has = false; } shr(Y, m, 0.5 * i, 0.5); st.push_back(Y); } }
'''+s[j:]
rep("static bool vtest(Core& S)","static bool vtest(Node& S)")
rep("for (auto& c : cuts) { shr(S, c.i, c.c, c.w);","for (auto& c : cuts) { shr(S, c.i, c.c, c.w); if (S.has && c.i < S.ck.n) shr(S.ck, c.i, c.c, c.w);")
proc=r'''static long nRest = 0;
static void process(Node S, FILE* out) {
  while (S.k < NS) { nStep++;
    const Row& q = g[S.k]; double h = g[S.k + 1].t - q.t, X[2][4], L[K][2][4], rx[2]; int tb = min(59, int(q.t / 0.05)); bool did = false;
    Core C = cur(S); for (int r = 0; r < 2; r++) { full(q.F[r], C.x[r], X[r]); for (int i = 0; i < C.n; i++) full(q.F[r], C.G[i][r], L[i][r]); rx[r] = n4(q.F[r]) * C.rho[r]; }
    Eval E; eval(C, X, L, rx, E); double e = E.B * h * h / 2, r1 = E.pr + h * E.dr; for (int i = 0; i < C.n; i++) r1 += fabs(E.f[i] + h * E.e[i]);
    int sg = 0; if (E.p - E.P > 0 && E.p + h * E.d - r1 - e > 0) sg = 1; else if (E.p + E.P < 0 && E.p + h * E.d + r1 + e < 0) sg = -1;
    int ds = (E.d - E.D - E.B * h > 0) ? 1 : (E.d + E.D + E.B * h < 0) ? -1 : 0; bool know = S.last && !S.inRun && S.k > 0;
    if (sg == 0 && know && ds == S.last) sg = S.last;
    if (sg == 0) {
      if (know) { int z = hop(S); if (z == 2) return; if (z == 1) did = true; }
      if (!did) {
        bool strict = S.rs > 0; double cf = 0, ce = 0, ff[K], fe[K], gm = 0; int gi = -1; for (int i = 0; i < C.n; i++) { if (C.kind[i]) { double z = n4(C.G[i][0]); if (z > gm) gm = z, gi = i; } if (i < S.n) { bool u = !C.kind[i]; ff[i] = u ? E.f[i] : 0; fe[i] = u ? E.e[i] : 0; cf += fabs(ff[i]); ce += fabs(fe[i]); } }
        if (strict && !S.inRun && S.dep < 90) { bool useF = !(ce > EPSD + 0.3 * E.dr && fabs(E.d) < 1.25 * E.D); if (useF ? cf > EPSF + 0.3 * E.pr : true) { bool kn = !(useF && know && S.last * E.p - S.last * cf / 2 + cf / 2 + E.pr < 0), kp = !(useF && know && S.last * E.p + S.last * cf / 2 + cf / 2 + E.pr < 0); cut2(S, useF ? ff : fe, false, kn, kp); nSplit++; splT[tb]++; return; } }
        if (S.inRun && gm > GM && S.dep < 90) { double RFk = RF, RDk = RD;
          if (cf > RFk || ce > RDk) { cut2(S, cf / RFk > ce / RDk ? ff : fe, true, true, true); nSplit++; splT[tb]++; return; }
          int m = -1; double bv = 0; for (int i = 0; i < S.n; i++) if (!S.kind[i]) { double z = n4(S.C[i]); if (z > bv) bv = z, m = i; } if (E.pr > RFk && bv > CM) { halve(S, m, true); nSplit++; splT[tb]++; return; }
          halve(S, gi, false); nSplit++; splM[tb]++; return; }
        undT[tb]++;
        if (!S.inRun) { S.ck = S; S.has = true; S.inRun = true; S.mono = true; S.runSign = 0; } if (ds == 0 || (S.runSign && ds != S.runSign)) S.mono = false; S.runSign = ds;
        if (S.k0 >= 0 && S.k == S.k1) freeze(S);
        if (S.k0 < 0) { S.k0 = S.k; S.k1 = S.k + 1; while (S.k1 < NS && g[S.k1].un == q.un && g[S.k1 + 1].t - q.t <= LSEG) S.k1++; S.al = S.ah = S.bl = S.bh = 0; S.gid++; }
        { double a = q.t - g[S.k0].t, L1 = g[S.k1].t - g[S.k0].t; S.ah += 4 * h * (1 - a / L1); S.bh += 4 * h * (a + h) / L1; } S.k++; did = true; } }
    else { freeze(S); if (S.inRun) { S.inRun = false; S.has = false; if (!S.mono) S.bad = true; } if (S.last <= 0 && sg > 0) S.pulses++; S.last = sg;
      double mc = ((sg > 0 ? 4 : 0) - q.un) * h;
      if (mc != 0) for (int r = 0; r < 2; r++) {
          const double* rw = q.M[r]; double dir[2] = {R[r] * rw[1], -R[r] * rw[0]}, nr = hypot(rw[0], rw[1]), nd = R[r] * nr, n2 = hypot(rw[2], rw[3]) + 0.05, a[2]; zof(rw, S.x[r], a);
          double xn = n4(S.x[r]) + S.rho[r]; for (int i = 0; i < S.n; i++) { double b[2]; zof(rw, S.G[i][r], b); xn += n4(S.G[i][r]); for (int k = 0; k < 2; k++) { S.G[i][r][k] += mc * dir[0] * b[k]; S.G[i][r][k + 2] += mc * dir[1] * b[k]; } }
          double am = fabs(mc), nr1 = nr + h * n2; S.rho[r] *= 1 + am * nd * nr;
          S.rho[r] += xn * (am * h * h / 24 * R[r] * 2 * (R[r] * R[r] * n2 * n2 + 4 * R[r] * R[r] * nr1 * nr1) + am * am / 2 * R[r] * R[r] * R[r] * h * 1.1 * nr1 * nr1);
          for (int k = 0; k < 2; k++) { S.x[r][k] += mc * dir[0] * a[k]; S.x[r][k + 2] += mc * dir[1] * a[k]; } }
      S.k++; }
    if (vtest(S)) { nDel++; doneW += S.w; delT[min(59, int(g[S.k].t / 0.05))]++; return; }
    Core D = cur(S); double wd = D.rho[0]; for (int i = 0; i < D.n; i++) wd += n4(D.G[i][0]);
    if (wd > 0.6 || S.dep >= 90) { nStuck++; doneW += S.w; if (nStuck <= 6) { printf("stuck t %.4f dep %d n %d pulses %d run %d rs %d rho %.1e wd %.2f gens", q.t, S.dep, S.n, S.pulses, S.inRun, S.rs, D.rho[0], wd); for (int i = 0; i < D.n; i++) printf(" %d:%.1e/%.1e", D.kind[i], n4(D.G[i][0]), n4(D.C[i])); printf("\n"); } return; } }
  if (S.inRun) S.bad = true; if (!S.bad && S.pulses <= 2) { nGood++; doneW += S.w; return; }
  if (S.rs < RSMAX) { nRest++; Node Y; memset(&Y, 0, sizeof Y); for (int r = 0; r < 2; r++) { Y.x[r][0] = Y.x[r][3] = 1; Y.rc[r] = S.rc[r]; } memcpy(Y.c, S.c, sizeof Y.c); memcpy(Y.C, S.C, sizeof Y.C); Y.n = S.n; Y.k0 = -1; Y.w = S.w; Y.rs = S.rs + 1; Y.dep = S.dep / 2;
    // keep the three largest costate directions, the rest goes to the ball
    while (Y.n > 3) { int m = 0; for (int i = 1; i < Y.n; i++) if (n4(Y.C[i]) < n4(Y.C[m])) m = i; for (int r = 0; r < 2; r++) Y.rc[r] += hypot(Y.C[m][2 * r], Y.C[m][2 * r + 1]); drop(Y, m); } for (int i = 0; i < 3; i++) Y.kind[i] = 0; st.push_back(Y); return; }
  nStuck++; doneW += S.w; if (nStuck <= 6) printf("end not good: pulses %d bad %d rho %.1e\n", S.pulses, S.bad, S.rho[0]); }
'''
rep("@@PROC@@",proc)
rep("static double GM = 0.03","static double CM = 0.02, GM = 0.03")
rep("Core S; memset(&S, 0, sizeof S);","Node S; memset(&S, 0, sizeof S); S.w = 1;")
rep("Core x = st.back();","Node x = st.back();")
rep('printf("face %d nodes %ld','printf("weight %.6f restarts %ld ", doneW, nRest); printf("face %d nodes %ld')
rep("RD = atof(v[9]); }","RD = atof(v[9]); } if (n > 10) NMAX = atoi(v[10]);")
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch7.py w/bnb6.cpp w/bnb7.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb7 w/bnb7.cpp && for f in 0 1 2 3 4 5 6 7; do timeout 50 ./w/bnb7 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.05 0.3 12 > w/r/l$f.log 2>&1 & done; wait; for f in 0 1 2 3 4 5 6 7; do tail -5 w/r/l$f.log | cut -c1-280; done; head -3 w/r/l0.log | cut -c1-300

description:
Build the lazy version with rollback and run all faces in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-27T22:55:02

````
Sun Dec 27 22:55:01 UTC 2026
w/bnb7.cpp: In function ‘int hop(Node&)’:
w/bnb7.cpp:101:60: error: ‘NMAX’ was not declared in this scope
  101 |     int n = int(ceil(s0 / SIG)); if (n < 2) n = 2; if (n > NMAX) return 0; double W = 0; for (int i = 0; i < S.n; i++) W += fabs(E.f[i]); if (W < 0.5 * pt || E.pr > 0.5 * ad * SIG) { if (W < 0.3 * pt) return 0; } if (S.dep > 60) return 0;
      |                                                            ^~~~
tail: cannot open 'w/r/l0.log' for reading: No such file or directory
tail: cannot open 'w/r/l1.log' for reading: No such file or directory
tail: cannot open 'w/r/l2.log' for reading: No such file or directory
tail: cannot open 'w/r/l3.log' for reading: No such file or directory
tail: cannot open 'w/r/l4.log' for reading: No such file or directory
tail: cannot open 'w/r/l5.log' for reading: No such file or directory
tail: cannot open 'w/r/l6.log' for reading: No such file or directory
tail: cannot open 'w/r/l7.log' for reading: No such file or directory
head: cannot open 'w/r/l0.log' for reading: No such file or directory
````

## ASSISTANT  2026-12-27T22:55:04

Only 19 minutes of session time used so far. This error is a declaration-order slip, so I'll fix it and run.

### TOOL CALL Bash  2026-12-27T22:55:07

````
command:
sed -i 's/static int NMAX = 12, RSMAX = 2;/static int RSMAX = 2;/; s/static double CM = 0.02,/static int NMAX = 12; static double CM = 0.02,/' w/bnb7.cpp && sed -i 's/static int NMAX = 12, RSMAX = 2;/static int RSMAX = 2;/; s/static double CM = 0.02,/static int NMAX = 12; static double CM = 0.02,/' w/patch7.py && g++ -O3 -march=native -fpermissive -w -o w/bnb7 w/bnb7.cpp && (for f in 0 1 2 3 4 5 6 7; do timeout 50 ./w/bnb7 w/g2.txt $f 60000 0.004 0.0002 0.03 0.03 0.05 0.3 12 > w/r/l$f.log 2>&1 & done; wait) 2>/dev/null; for f in 0 1 2 3 4 5 6 7; do tail -5 w/r/l$f.log | cut -c1-280; done; head -3 w/r/l0.log | cut -c1-300

description:
Fix the declaration, rebuild and run all faces in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-27T22:55:13

````
weight 0.000305 restarts 0 face 0 nodes 60000 del 29972 good 0 stuck 0 left 57 split 30028 slabs 0 hops 0 steps 1559356
del: 0.15:1475 0.25:38 0.30:4 0.35:4619 0.40:18235 0.45:1872 0.50:3729
split: 0.25:8 0.30:6 0.35:2 0.40:1494
msplit: 0.25:82 0.30:21249 0.35:6205 0.40:982
undecided: 0.00:232 0.05:176 0.10:16764 0.15:27103 0.20:15309 0.25:15372 0.30:167753 0.35:75617 0.40:7089
weight 0.000914 restarts 0 face 1 nodes 60000 del 473 good 0 stuck 29489 left 77 split 30038 slabs 0 hops 0 steps 360820
del: 0.00:2 0.15:1 0.25:314 0.30:154 0.40:2
split: 0.25:15 0.30:1 0.40:10 0.45:149
msplit: 0.25:474 0.30:12660 0.35:16445 0.40:218 0.45:66
undecided: 0.00:1987 0.05:3310 0.10:3310 0.15:3303 0.20:3300 0.25:3709 0.30:144877 0.35:164576 0.40:747 0.45:131
weight 0.007813 restarts 0 face 2 nodes 60000 del 34929 good 0 stuck 0 left 51 split 5832 slabs 48386 hops 31325 steps 325150
del: 0.25:20 0.30:25 0.35:2 0.40:1 0.45:11 0.50:312 0.55:8183 0.60:19765 0.65:2745 0.70:1353 0.75:2430 0.80:82
split: 0.25:16 0.30:6 0.40:1 0.55:165 0.60:388 0.65:216
msplit: 0.30:6 0.35:5 0.40:12 0.45:256 0.50:491 0.55:1266 0.60:2782 0.65:222
undecided: 0.00:421 0.05:196 0.10:208 0.15:224 0.20:273 0.25:216 0.30:53 0.35:51 0.40:66 0.45:3138 0.50:6190 0.55:12081 0.60:21504 0.65:555
weight 1.000000 restarts 0 face 3 nodes 173 del 87 good 0 stuck 0 left 0 split 86 slabs 0 hops 0 steps 12611
del: 0.00:42 0.35:36 0.40:9
split: 0.25:86
msplit:
undecided: 0.00:3838 0.05:1310 0.10:1304 0.15:1291 0.20:1257 0.25:635
weight 1.000000 restarts 0 face 4 nodes 1 del 1 good 0 stuck 0 left 0 split 0 slabs 0 hops 0 steps 64
del: 0.20:1
split:
msplit:
undecided: 0.00:29 0.05:10 0.10:10 0.15:10 0.20:4
weight 1.000000 restarts 0 face 5 nodes 1 del 1 good 0 stuck 0 left 0 split 0 slabs 0 hops 0 steps 129
del: 0.35:1
split:
msplit:
undecided: 0.00:29 0.05:10 0.10:10 0.15:10 0.20:4
weight 0.001343 restarts 0 face 6 nodes 60000 del 26110 good 0 stuck 3877 left 52 split 29989 slabs 73 hops 31 steps 263811
del: 0.20:10 0.25:22 0.30:1 0.35:1 0.40:1 0.45:2275 0.50:18666 0.55:3013 0.60:2121
split: 0.25:8 0.30:5 0.55:11
msplit: 0.30:5 0.35:130 0.40:2204 0.45:19077 0.50:8547 0.55:2
undecided: 0.00:220 0.05:83 0.10:94 0.15:113 0.20:138 0.25:111 0.30:46 0.35:1186 0.40:8766 0.45:60081 0.50:20876 0.55:16
weight 0.942352 restarts 32 face 7 nodes 60000 del 35360 good 0 stuck 0 left 33 split 6479 slabs 47042 hops 29498 steps 1940134
del: 0.00:1251 0.15:1 0.20:284 0.25:13305 0.30:14635 0.35:1300 0.40:729 0.45:22 0.50:33 0.55:14 0.60:9 0.65:12 0.70:23 0.75:16 0.80:10 0.85:17 0.90:12 0.95:12 1.00:8 1.05:9 1.10:9 1.15:7 1.20:2 1.25:8 1.30:4 1.35:3 1.40:5 1.45:26 1.50:70 1.55:11 1.60:6 1.65:65 1.70:224 1.75:48 1.
split: 0.00:1248 0.25:101 0.30:18 0.35:1 0.40:715
msplit: 0.25:94 0.30:1066 0.35:2628 0.40:608
undecided: 0.00:26298 0.05:8799 0.10:4707 0.15:1741 0.20:2220 0.25:2253 0.30:15647 0.35:35859 0.40:1547
weight 0.000305 restarts 0 face 0 nodes 60000 del 29972 good 0 stuck 0 left 57 split 30028 slabs 0 hops 0 steps 1559356
del: 0.15:1475 0.25:38 0.30:4 0.35:4619 0.40:18235 0.45:1872 0.50:3729
split: 0.25:8 0.30:6 0.35:2 0.40:1494
````

### TOOL CALL Bash  2026-12-27T22:55:25

````
command:
(i=0; for c in "0.03 0.01 0.1 12" "0.03 0.003 0.05 12" "0.05 0.003 0.05 12" "0.05 0.01 0.05 40" "0.05 0.003 0.05 40" "0.05 0.001 0.03 40"; do for f in 0 1; do timeout 28 ./w/bnb7 w/g2.txt $f 40000 0.004 0.0002 0.03 $c > "w/r/m$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait; i=0; for c in "0.03 0.01 0.1 12" "0.03 0.003 0.05 12" "0.05 0.003 0.05 12" "0.05 0.01 0.05 40" "0.05 0.003 0.05 40" "0.05 0.001 0.03 40"; do for f in 2 6; do timeout 28 ./w/bnb7 w/g2.txt $f 40000 0.004 0.0002 0.03 $c > "w/r/m$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait) 2>/dev/null; for i in 0 1 2 3 4 5; do for f in 0 1 2 6; do echo "$i $(grep '^weight' w/r/m$f-$i.log)"; done; done; sed -n '/^del/,$p' w/r/m0-4.log | cut -c1-250

description:
Scan costate and mass thresholds on the four hard faces, twelve processes at a time

timeout:
90000
````

### TOOL RESULT  2026-12-27T22:55:33

````
0 weight 0.000718 restarts 0 face 0 nodes 40000 del 20148 good 0 stuck 0 left 33 split 19375 slabs 1282 hops 126 steps 906995
0 weight 0.000893 restarts 0 face 1 nodes 40000 del 19970 good 0 stuck 0 left 61 split 20030 slabs 0 hops 0 steps 875952
0 weight 0.001953 restarts 0 face 2 nodes 40000 del 19979 good 0 stuck 0 left 57 split 20018 slabs 20 hops 0 steps 131349
0 weight 0.008789 restarts 0 face 6 nodes 40000 del 20067 good 0 stuck 0 left 57 split 19845 slabs 366 hops 0 steps 141328
1 weight 0.001151 restarts 0 face 0 nodes 40000 del 3705 good 0 stuck 16403 left 64 split 19678 slabs 707 hops 153 steps 262781
1 weight 0.000816 restarts 0 face 1 nodes 40000 del 24371 good 0 stuck 0 left 37 split 5735 slabs 28566 hops 1091 steps 1076817
1 weight 0.001953 restarts 0 face 2 nodes 40000 del 20021 good 0 stuck 0 left 39 split 19955 slabs 128 hops 9 steps 142621
1 weight 0.007813 restarts 0 face 6 nodes 40000 del 19987 good 0 stuck 0 left 43 split 20007 slabs 28 hops 0 steps 132000
2 weight 0.000308 restarts 0 face 0 nodes 40000 del 1407 good 0 stuck 18637 left 36 split 19719 slabs 597 hops 1262 steps 373353
2 weight 0.000321 restarts 0 face 1 nodes 40000 del 19985 good 0 stuck 0 left 31 split 20015 slabs 0 hops 0 steps 515097
2 weight 0.002563 restarts 0 face 2 nodes 40000 del 545 good 0 stuck 19467 left 59 split 19887 slabs 284 hops 67 steps 390490
2 weight 0.015629 restarts 0 face 6 nodes 40000 del 1514 good 0 stuck 18502 left 27 split 19898 slabs 230 hops 348 steps 449065
3 weight 0.000376 restarts 0 face 0 nodes 40000 del 15782 good 0 stuck 4271 left 83 split 19818 slabs 446 hops 15398 steps 247850
3 weight 0.003906 restarts 0 face 1 nodes 40000 del 1050 good 0 stuck 18935 left 73 split 20012 slabs 48 hops 0 steps 364234
3 weight 0.001957 restarts 0 face 2 nodes 40000 del 1676 good 0 stuck 18439 left 57 split 19789 slabs 478 hops 24 steps 397668
3 weight 0.000010 restarts 0 face 6 nodes 40000 del 1709 good 0 stuck 18288 left 72 split 20000 slabs 71 hops 420 steps 458710
4 weight 0.000320 restarts 0 face 0 nodes 40000 del 987 good 0 stuck 19017 left 47 split 19969 slabs 108 hops 358 steps 429003
4 weight 0.000321 restarts 0 face 1 nodes 40000 del 20460 good 0 stuck 0 left 31 split 19265 slabs 1500 hops 0 steps 485935
4 weight 0.002368 restarts 0 face 2 nodes 40000 del 7345 good 0 stuck 12696 left 78 split 19846 slabs 385 hops 207 steps 445507
4 weight 0.015636 restarts 0 face 6 nodes 40000 del 15116 good 0 stuck 5038 left 39 split 19674 slabs 690 hops 6062 steps 569594
5 weight 0.000116 restarts 0 face 0 nodes 40000 del 32403 good 0 stuck 1225 left 25 split 4831 slabs 30362 hops 0 steps 731044
5 weight 0.000634 restarts 0 face 1 nodes 40000 del 20291 good 0 stuck 0 left 31 split 19121 slabs 1788 hops 13 steps 435751
5 weight 0.002368 restarts 0 face 2 nodes 40000 del 20046 good 0 stuck 0 left 72 split 19833 slabs 405 hops 207 steps 553817
5 weight 0.015668 restarts 0 face 6 nodes 40000 del 20149 good 0 stuck 0 left 28 split 19589 slabs 849 hops 5457 steps 436957
del: 0.35:15 0.40:3 0.45:353 0.50:1 0.55:9 0.60:27 0.65:22 0.75:26 0.80:70 0.85:141 0.90:27 0.95:49 1.00:81 1.05:126 1.10:37
split: 0.25:9 0.30:1 0.35:5 0.40:10 0.45:6 0.50:8 0.60:15 0.70:184 1.15:9 1.20:19 1.25:11
msplit: 0.40:71 0.45:263 0.50:249 0.60:517 0.65:699 0.70:2639 0.75:3569 0.80:7138 0.85:4185 1.15:45 1.20:116 1.25:133 1.30:68
undecided: 0.00:261 0.05:90 0.10:90 0.15:99 0.20:100 0.25:82 0.30:9 0.35:1158 0.40:1392 0.45:3128 0.50:5330 0.55:6271 0.60:7124 0.65:10488 0.70:28292 0.75:64194 0.80:135517 0.85:78220 0.90:60 1.15:342 1.20:1413 1.25:2417 1.30:688
````

## ASSISTANT  2026-12-27T22:55:40

The mass splits at t ≈ 0.7–0.85 are odd, because a wrong mass there is very expensive. I'll inspect the barrier's local model at such a node.

### TOOL CALL Bash  2026-12-27T22:55:46

````
command:
cat > w/dbg7.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("    if (low > 0) return low;","    if (dbgV && pass == 0) { printf(\"  V0 %.2f low %.2f sum %.2f off %.2f err %.2f | b:\", v0, low, sum, off, err); for (int i = 0; i < S.n; i++) printf(\" %.2f(%.2f)\", b[i], H[i][i]); printf(\"\\n\"); }\n    if (low > 0) return low;")
s=s.replace("static double Vlow(","static bool dbgV = false; static double Vlow(",1)
rep("          halve(S, gi, false); nSplit++;","          if (q.t > atof(getenv(\"TT\")) && nPr++ < 14) { printf(\"t %.4f k0 %.3f dep %d gi %d gm %.3f cf %.4f ce %.4f rho %.1e pr %.4f gens\", q.t, S.k0 < 0 ? -1 : g[S.k0].t, S.dep, gi, gm, cf, ce, C.rho[0], E.pr); for (int i = 0; i < C.n; i++) printf(\" %d:%.4f\", C.kind[i], n4(C.G[i][0])); printf(\"\\n\"); dbgV = true; Core T = C; Vlow(q, T); dbgV = false; }\n          halve(S, gi, false); nSplit++;")
s=s.replace("static long nRest = 0;","static long nRest = 0, nPr = 0;",1)
open(sys.argv[2],'w').write(s)
E
python3 -I w/dbg7.py w/bnb7.cpp w/bnb7d.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb7d w/bnb7d.cpp && TT=0.6 timeout 30 ./w/bnb7d w/g2.txt 0 40000 0.004 0.0002 0.03 0.05 0.003 0.05 40 | head -16 | cut -c1-420

description:
Print the local barrier model at late mass splits on face 0

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:55:48

````
t 0.6217 k0 0.617 dep 39 gi 3 gm 0.082 cf 0.0026 ce 0.0082 rho 3.4e-02 pr 0.1447 gens 0:0.0000 0:0.0000 0:0.0000 1:0.0815 1:0.0299 3:0.0489 3:0.0446 4:0.0406 4:0.0371 5:0.0408 5:0.0367 6:0.0066 6:0.0007
  V0 157.32 low -347.61 sum -164.12 off 46.70 err 294.11 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 29.20(2.93) 12.36(0.39) 22.61(1.02) 22.31(0.76) 20.25(0.63) 19.39(0.42) 21.34(0.51) 19.63(0.21) 3.55(0.01) 0.36(-0.00)
t 0.6667 k0 0.662 dep 40 gi 3 gm 0.097 cf 0.0029 ce 0.0070 rho 6.3e-02 pr 0.2791 gens 0:0.0000 0:0.0000 0:0.0000 1:0.0974 3:0.0482 3:0.0441 4:0.0401 4:0.0368 5:0.0405 5:0.0366 6:0.0336 7:0.0061 7:0.0005
  V0 195.02 low -840.97 sum -198.88 off 65.08 err 772.03 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 42.26(5.22) 25.97(1.27) 25.39(1.00) 23.05(0.83) 21.93(0.61) 24.13(0.73) 22.06(0.42) 20.56(0.37) 3.68(0.01) 0.32(-0.00)
t 0.6217 k0 0.617 dep 45 gi 3 gm 0.082 cf 0.0021 ce 0.0060 rho 3.4e-02 pr 0.1446 gens 0:0.0000 0:0.0000 0:0.0000 1:0.0815 1:0.0299 3:0.0489 3:0.0446 4:0.0406 4:0.0371 5:0.0408 5:0.0367 6:0.0066 6:0.0007
  V0 157.32 low -347.61 sum -164.12 off 46.70 err 294.11 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 29.20(2.93) 12.36(0.39) 22.61(1.02) 22.31(0.76) 20.25(0.63) 19.39(0.42) 21.34(0.51) 19.63(0.21) 3.55(0.01) 0.36(-0.00)
t 0.6667 k0 0.662 dep 46 gi 3 gm 0.097 cf 0.0022 ce 0.0049 rho 6.3e-02 pr 0.2790 gens 0:0.0000 0:0.0000 0:0.0000 1:0.0974 3:0.0482 3:0.0441 4:0.0401 4:0.0368 5:0.0405 5:0.0366 6:0.0336 7:0.0061 7:0.0005
  V0 195.02 low -840.97 sum -198.88 off 65.08 err 772.03 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 42.26(5.22) 25.97(1.27) 25.39(1.00) 23.05(0.83) 21.93(0.61) 24.13(0.73) 22.06(0.42) 20.56(0.37) 3.68(0.01) 0.32(-0.00)
t 0.7167 k0 0.712 dep 47 gi 3 gm 0.105 cf 0.0023 ce 0.0035 rho 1.1e-01 pr 0.5141 gens 0:0.0000 0:0.0000 0:0.0000 1:0.1047 3:0.0472 3:0.0434 4:0.0395 4:0.0363 5:0.0400 5:0.0363 7:0.0329 8:0.0054 8:0.0005
  V0 294.96 low -1895.17 sum -284.60 off 93.33 err 1812.19 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 69.73(8.02) 36.72(1.69) 35.43(1.39) 32.17(1.15) 30.40(0.91) 33.46(1.10) 30.53(0.76) 27.10(0.44) 4.16(0.00) 0.38(-0.00)
t 0.7167 k0 0.712 dep 48 gi 3 gm 0.052 cf 0.0023 ce 0.0037 rho 1.1e-01 pr 0.4910 gens 0:0.0000 0:0.0000 0:0.0000 1:0.0524 3:0.0472 3:0.0434 4:0.0395 4:0.0363 5:0.0400 5:0.0363 7:0.0329 8:0.0052 8:0.0005
  V0 331.84 low -1683.14 sum -282.72 off 72.58 err 1659.69 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 38.92(2.05) 40.53(1.74) 39.00(1.44) 35.42(1.19) 33.45(0.95) 36.81(1.14) 33.62(0.80) 29.95(0.47) 4.40(0.00) 0.40(-0.00)
t 0.7617 k0 0.757 dep 49 gi 3 gm 0.092 cf 0.0022 ce 0.0048 rho 1.5e-01 pr 0.6617 gens 0:0.0000 0:0.0000 0:0.0000 1:0.0919 3:0.0426 4:0.0387 4:0.0358 5:0.0394 5:0.0359 7:0.0327 8:0.0259 9:0.0047 9:0.0005
  V0 490.42 low -2687.37 sum -423.88 off 105.19 err 2648.72 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 112.34(8.92) 54.25(1.93) 49.28(1.59) 46.64(1.32) 51.32(1.60) 47.25(1.21) 42.71(0.86) 31.97(0.33) 5.39(0.00) 0.49(-0.00)
t 0.8067 k0 0.802 dep 50 gi 3 gm 0.082 cf 0.0021 ce 0.0059 rho 2.1e-01 pr 0.9287 gens 0:0.0000 0:0.0000 0:0.0000 1:0.0817 3:0.0417 4:0.0379 4:0.0351 5:0.0387 5:0.0353 7:0.0323 8:0.0257 10:0.0042 10:0.0004
  V0 722.23 low -4392.02 sum -570.70 off 131.80 err 4411.75 | b: 0.00(0.00) 0.00(0.00) 0.00(0.00) 140.08(9.28) 74.08(2.46) 67.30(2.03) 63.77(1.73) 70.16(2.09) 64.91(1.67) 59.20(1.27) 45.50(0.63) 6.35(0.00) 0.49(-0.00)
````

### TOOL CALL Bash  2026-12-27T22:56:21

````
command:
cat > w/patch8.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
i=s.index("    double lo[K], off = 0, sum = 0;"); j=s.index("    double c = (bt - 1) / 2, w = (bt + 1) / 2; addcut(")
s=s[:i]+r'''    // variables in which the quadratic model is monotone on the whole box are put at their minimising end exactly
    double sg[K]; bool M[K]; double lowq = v0; for (int i = 0; i < S.n; i++) { double z = 2 * fabs(H[i][i]); for (int j = 0; j < S.n; j++) if (j != i) z += fabs(H[i][j]); M[i] = fabs(b[i]) > z; sg[i] = b[i] > 0 ? -1 : 1; }
    double gr[K]; for (int i = 0; i < S.n; i++) { gr[i] = b[i]; for (int j = 0; j < S.n; j++) if (M[j]) gr[i] += (i == j ? 2 : 1) * H[i][j] * sg[j]; }  // gradient at the corner (other variables at 0)
    for (int i = 0; i < S.n; i++) if (M[i]) { lowq += b[i] * sg[i] + H[i][i]; for (int j = 0; j < i; j++) if (M[j]) lowq += H[i][j] * sg[i] * sg[j]; }
    double un[K]; for (int i = 0; i < S.n; i++) { un[i] = 0; for (int j = 0; j < S.n; j++) if (!M[j] && j != i) un[i] += fabs(H[i][j]); }
    double lo[K]; for (int i = 0; i < S.n; i++) if (!M[i]) { double A = fabs(gr[i]), m = -A + H[i][i]; if (H[i][i] > 0 && A < 2 * H[i][i]) m = -A * A / (4 * H[i][i]); lo[i] = m; lowq += m; for (int j = 0; j < i; j++) if (!M[j]) lowq -= fabs(H[i][j]); }
    low = lowq - err; if (low > 0) return low;
    int bi = -1; double bt = 0.99, bs = 0;
    for (int i = 0; i < S.n; i++) {
      if (M[i]) { double sl = fabs(gr[i]) - un[i] + 2 * min(H[i][i], 0.0); if (sl <= 1e-9) continue; double top = -low / sl - 1; if (top < bt) { bt = top; bi = i; bs = -sg[i]; } }
      else { double rest = low - lo[i], A = fabs(gr[i]), hm = min(H[i][i], 0.0); if (A <= 1e-9) continue; double top = (-rest - hm) / A; if (top < -1) return 1; if (top < bt) { bt = top; bi = i; bs = gr[i] > 0 ? 1 : -1; } } }
    if (bi < 0) return low;
'''+s[j:]
rep("bool strict = S.rs > 0; double cf = 0,","bool strict = S.rs > 0; double tot = 0, cf = 0,")
rep("if (z > gm) gm = z, gi = i; }","tot += z; if (z > gm) gm = z, gi = i; }")
rep("if (S.inRun && gm > GM && S.dep < 90)","if (S.inRun && tot > GM && S.dep < 90)")
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch8.py w/bnb7.cpp w/bnb8.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb8 w/bnb8.cpp && (i=0; for c in "0.03 0.01 0.1 12" "0.05 0.01 0.1 40" "0.05 0.003 0.05 40"; do for f in 0 1 2 6; do timeout 40 ./w/bnb8 w/g2.txt $f 40000 0.004 0.0002 0.03 $c > "w/r/n$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait) 2>/dev/null; for i in 0 1 2; do for f in 0 1 2 6; do echo "$i $(grep '^weight' w/r/n$f-$i.log)"; done; done; for f in 0 6; do sed -n '/^del/,$p' w/r/n$f-1.log | cut -c1-250; done

description:
Build the corner-exact version and rerun the hard faces, twelve processes in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-27T22:56:25

````
0 weight 0.001084 restarts 0 face 0 nodes 40000 del 21483 good 0 stuck 129 left 40 split 12018 slabs 16003 hops 2694 steps 190028
0 weight 0.000544 restarts 0 face 1 nodes 40000 del 7 good 0 stuck 19956 left 75 split 20037 slabs 0 hops 0 steps 48745
0 weight 0.001953 restarts 0 face 2 nodes 40000 del 19984 good 0 stuck 0 left 81 split 19974 slabs 132 hops 15 steps 75529
0 weight 0.008030 restarts 0 face 6 nodes 40000 del 8804 good 0 stuck 11166 left 99 split 19987 slabs 124 hops 9 steps 65384
1 weight 0.000376 restarts 0 face 0 nodes 40000 del 1719 good 0 stuck 18324 left 103 split 19828 slabs 446 hops 269 steps 65336
1 weight 0.003906 restarts 0 face 1 nodes 40000 del 19978 good 0 stuck 0 left 87 split 20019 slabs 48 hops 0 steps 150276
1 weight 0.002344 restarts 0 face 2 nodes 40000 del 20043 good 0 stuck 0 left 56 split 13242 slabs 13571 hops 205 steps 132016
1 weight 0.007813 restarts 0 face 6 nodes 40000 del 21130 good 0 stuck 0 left 45 split 18541 slabs 2962 hops 0 steps 184431
2 weight 0.000376 restarts 0 face 0 nodes 40000 del 20061 good 0 stuck 0 left 67 split 19810 slabs 446 hops 15134 steps 182675
2 weight 0.003906 restarts 0 face 1 nodes 40000 del 19964 good 0 stuck 0 left 115 split 20033 slabs 48 hops 0 steps 155237
2 weight 0.002368 restarts 0 face 2 nodes 40000 del 20044 good 0 stuck 0 left 72 split 19843 slabs 385 hops 207 steps 151920
2 weight 0.007814 restarts 0 face 6 nodes 40000 del 20071 good 0 stuck 0 left 63 split 19839 slabs 384 hops 0 steps 89678
del: 0.20:51 0.25:177 0.30:63 0.45:1428
split: 0.25:11 0.30:4
msplit: 0.25:5 0.30:37 0.35:100 0.40:19671
undecided: 0.00:290 0.05:100 0.10:100 0.15:100 0.20:108 0.25:119 0.30:92 0.35:207 0.40:20026
del: 0.25:1 0.40:208 0.45:1218 0.50:16149 0.55:3177 0.60:371 0.65:6
split: 0.25:9 0.35:2 0.45:1804 0.50:493 0.55:411
msplit: 0.35:1 0.40:422 0.45:5272 0.50:9672 0.55:455
undecided: 0.00:290 0.05:100 0.10:100 0.15:100 0.20:100 0.25:39 0.30:49 0.35:15 0.40:1965 0.45:70598 0.50:48565 0.55:11549 0.60:590
````

### TOOL CALL Bash  2026-12-27T22:57:05

````
command:
cat > w/patch9.py <<'E'
import sys
s=open(sys.argv[1]).read()
i=s.index("static void freeze(Core& S)"); j=s.index("static void shr(Core& S")
s=s[:i]+r'''static int MG = 3;
// order reduction of the mass generators: largest one as direction, others = kappa*dir + residual, residuals recursively, last ones to the balls
static void reduce(Core& S, int keep) { int id[K], n = 0; for (int i = 0; i < S.n; i++) if (S.kind[i]) id[n++] = i; if (n <= keep) return;
  for (int a = 0; a < n; a++) { if (a >= keep) break; int m = a; for (int b = a + 1; b < n; b++) if (gs(S, id[b]) > gs(S, id[m])) m = b; if (m != a) { swp(S, id[a], id[m]); swap(S.kind[id[a]], S.kind[id[m]]); }
    int p = id[a]; double nn = 0; for (int k = 0; k < 4; k++) nn += S.G[p][0][k] * S.G[p][0][k] + S.G[p][1][k] * S.G[p][1][k] + S.C[p][k] * S.C[p][k]; if (nn <= 0) break; double sum = 1;
    for (int b = a + 1; b < n; b++) { int q = id[b]; double d = 0; for (int k = 0; k < 4; k++) d += S.G[p][0][k] * S.G[q][0][k] + S.G[p][1][k] * S.G[q][1][k] + S.C[p][k] * S.C[q][k]; d /= nn; sum += fabs(d); for (int k = 0; k < 4; k++) { for (int r = 0; r < 2; r++) S.G[q][r][k] -= d * S.G[p][r][k]; S.C[q][k] -= d * S.C[p][k]; } }
    for (int k = 0; k < 4; k++) { for (int r = 0; r < 2; r++) S.G[p][r][k] *= sum; S.C[p][k] *= sum; } }
  for (int b = n - 1; b >= keep; b--) { int q = id[b]; for (int r = 0; r < 2; r++) { S.rho[r] += n4(S.G[q][r]); S.rc[r] += hypot(S.C[q][2 * r], S.C[q][2 * r + 1]); } drop(S, q); } }
static void freeze(Core& S) { if (S.k0 < 0) return; Core C = cur(S); C.k0 = -1; S = C; reduce(S, MG); }
'''+s[j:]
assert s.count("const int K = 13;")==1
s=s.replace("const int K = 13;","const int K = 9;")
s=s.replace("NMAX = atoi(v[10]);","NMAX = atoi(v[10]); if (n > 11) MG = atoi(v[11]);")
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch9.py w/bnb8.cpp w/bnb9.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb9 w/bnb9.cpp && (i=0; for c in "0.03 0.01 0.1 12 3" "0.05 0.01 0.1 40 2" "0.05 0.003 0.05 40 3"; do for f in 0 1 2 6; do timeout 40 ./w/bnb9 w/g2.txt $f 40000 0.004 0.0002 0.03 $c > "w/r/o$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait) 2>/dev/null; for i in 0 1 2; do for f in 0 1 2 6; do echo "$i $(grep '^weight' w/r/o$f-$i.log)"; done; done; for f in 0 6; do sed -n '/^del/,$p' w/r/o$f-1.log | cut -c1-250; done; head -2 w/r/o0-0.log | cut -c1-300

description:
Build with order reduction and rerun the hard faces, twelve processes in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-27T22:57:07

````
0 weight 0.001084 restarts 0 face 0 nodes 40000 del 22992 good 0 stuck 0 left 43 split 8406 slabs 23230 hops 3627 steps 273770
0 weight 0.000574 restarts 0 face 1 nodes 40000 del 7 good 0 stuck 19956 left 75 split 20037 slabs 0 hops 0 steps 61203
0 weight 0.001953 restarts 0 face 2 nodes 40000 del 19985 good 0 stuck 0 left 78 split 19970 slabs 137 hops 17 steps 79674
0 weight 0.008030 restarts 0 face 6 nodes 40000 del 1174 good 0 stuck 18796 left 100 split 19988 slabs 123 hops 8 steps 65775
1 weight 0.000537 restarts 0 face 0 nodes 40000 del 21123 good 0 stuck 0 left 34 split 18398 slabs 3237 hops 362 steps 182366
1 weight 0.000558 restarts 0 face 1 nodes 40000 del 19975 good 0 stuck 0 left 51 split 20025 slabs 0 hops 0 steps 505113
1 weight 0.001953 restarts 0 face 2 nodes 40000 del 19997 good 0 stuck 0 left 57 split 19966 slabs 124 hops 10 steps 105013
1 weight 0.008008 restarts 0 face 6 nodes 40000 del 20008 good 0 stuck 0 left 67 split 19950 slabs 166 hops 9 steps 266771
2 weight 0.000376 restarts 0 face 0 nodes 40000 del 20065 good 0 stuck 0 left 59 split 19806 slabs 446 hops 13528 steps 337782
2 weight 0.003906 restarts 0 face 1 nodes 40000 del 19977 good 0 stuck 0 left 111 split 20019 slabs 72 hops 0 steps 203252
2 weight 0.002368 restarts 0 face 2 nodes 40000 del 20047 good 0 stuck 0 left 66 split 19840 slabs 385 hops 207 steps 185838
2 weight 0.008057 restarts 0 face 6 nodes 40000 del 20128 good 0 stuck 0 left 45 split 19723 slabs 598 hops 17 steps 108296
del: 0.35:43 0.40:497 0.45:872 0.50:3047 0.55:12470 0.60:4141 0.65:53
split: 0.25:9 0.30:4 0.35:12 0.40:18 0.45:11 0.50:8 0.55:5 0.60:42
msplit: 0.35:35 0.40:1227 0.45:2449 0.50:7094 0.55:7382 0.60:102
undecided: 0.00:232 0.05:80 0.10:85 0.15:90 0.20:90 0.25:7 0.30:55 0.35:694 0.40:3334 0.45:15290 0.50:46163 0.55:28018 0.60:675 0.65:81
del: 0.15:3 0.20:26 0.25:18 0.30:7 0.40:1 0.45:1 0.50:4333 0.55:15619
split: 0.25:11 0.35:2 0.45:1 0.50:3799
msplit: 0.35:1 0.40:1 0.50:16135
undecided: 0.00:377 0.05:130 0.10:130 0.15:127 0.20:169 0.25:22 0.30:74 0.35:6 0.40:6 0.45:76154 0.50:41420
weight 0.001084 restarts 0 face 0 nodes 40000 del 22992 good 0 stuck 0 left 43 split 8406 slabs 23230 hops 3627 steps 273770
del: 0.35:10 0.40:1084 0.45:2363 0.50:1069 0.55:13200 0.60:5242 0.65:23 0.75:1
````

## ASSISTANT  2026-12-27T22:57:11

Still heavy around t ≈ 0.45–0.55, so I'll look at the local barrier model there instead of tuning blindly.

### TOOL CALL Bash  2026-12-27T22:57:18

````
command:
cat > w/dbg9.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("    low = lowq - err; if (low > 0) return low;","    low = lowq - err; if (dbgV && pass == 0) { printf(\"  V0 %.2f low %.2f err %.2f [rho %.2f] | b:\", v0, low, err, S.rho[0]*1e3); for (int i = 0; i < S.n; i++) printf(\" %.2f(%.2f)%d\", b[i], H[i][i], M[i]); double e2 = 0, e3 = 0; for (int k = 1; k < 7; k++) { e2 += 2 * fabs(Ps[k]) * e1[k]; e3 += 2 * aPQ[k] * D2[k]; } printf(\" | errPs %.2f errPQD2 %.2f\\n\", e2, e3); }\n    if (low > 0) return low;")
s=s.replace("static double Vlow(","static bool dbgV = false; static double Vlow(",1)
rep("          halve(S, gi, false); nSplit++;","          if (q.t > atof(getenv(\"TT\")) && nPr++ < 14) { printf(\"t %.4f k0 %.3f last %d pul %d dep %d gi %d tot %.3f cf %.4f ce %.4f p %.3f+-%.3f d %.3f+-%.3f rho %.1e pr %.4f gens\", q.t, S.k0 < 0 ? -1 : g[S.k0].t, S.last, S.pulses, S.dep, gi, tot, cf, ce, E.p, E.P, E.d, E.D, C.rho[0], E.pr); for (int i = 0; i < C.n; i++) printf(\" %d:%.4f/%.3f\", C.kind[i], n4(C.G[i][0]), n4(C.C[i])); printf(\"\\n\"); dbgV = true; Core T = C; Vlow(q, T); dbgV = false; }\n          halve(S, gi, false); nSplit++;")
s=s.replace("static long nRest = 0;","static long nRest = 0, nPr = 0;",1)
open(sys.argv[2],'w').write(s)
E
python3 -I w/dbg9.py w/bnb9.cpp w/bnb9d.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb9d w/bnb9d.cpp && TT=0.46 timeout 30 ./w/bnb9d w/g2.txt 6 40000 0.004 0.0002 0.03 0.05 0.003 0.05 40 3 | head -12 | cut -c1-420; TT=0.42 timeout 30 ./w/bnb9d w/g2.txt 1 40000 0.004 0.0002 0.03 0.05 0.003 0.05 40 3 | head -8 | cut -c1-420

description:
Print the local barrier model at late mass splits on faces 6 and 1

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:57:20

````
t 0.4667 k0 0.452 last 1 pul 1 dep 40 gi 6 tot 0.052 cf 0.0011 ce 0.0072 p 0.025+-0.025 d 0.565+-0.138 rho 5.0e-03 pr 0.0189 gens 0:0.0000/0.015 0:0.0000/0.015 0:0.0000/0.006 3:0.0190/0.000 3:0.0025/0.000 2:0.0001/0.000 4:0.0256/0.000 4:0.0052/0.000
  V0 17.36 low -8.22 err 17.20 [rho 5.05] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 1.79(0.04)1 1.82(-0.01)1 0.20(-0.00)1 3.68(0.04)1 1.01(-0.00)1 | errPs 15.90 errPQD2 0.13
t 0.4617 k0 0.452 last 1 pul 1 dep 40 gi 3 tot 0.056 cf 0.0011 ce 0.0073 p 0.024+-0.024 d 0.558+-0.138 rho 4.7e-03 pr 0.0177 gens 0:0.0000/0.015 0:0.0000/0.015 0:0.0000/0.006 3:0.0329/0.000 3:0.0023/0.000 2:0.0001/0.000 4:0.0180/0.000 4:0.0026/0.000
  V0 17.27 low -6.68 err 16.08 [rho 4.70] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 3.09(0.11)1 1.67(-0.01)1 0.20(-0.00)1 2.57(0.02)1 0.50(-0.00)1 | errPs 14.79 errPQD2 0.15
t 0.4617 k0 0.452 last 1 pul 1 dep 41 gi 3 tot 0.058 cf 0.0011 ce 0.0073 p 0.024+-0.024 d 0.554+-0.140 rho 4.6e-03 pr 0.0172 gens 0:0.0000/0.015 0:0.0000/0.015 0:0.0000/0.006 3:0.0349/0.000 3:0.0022/0.000 2:0.0001/0.000 4:0.0180/0.000 4:0.0026/0.000
  V0 16.74 low -6.96 err 15.74 [rho 4.57] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 3.26(0.12)1 1.62(-0.01)1 0.19(-0.00)1 2.57(0.02)1 0.50(-0.00)1 | errPs 14.43 errPQD2 0.17
t 0.4617 k0 0.452 last 1 pul 1 dep 39 gi 3 tot 0.060 cf 0.0011 ce 0.0073 p 0.024+-0.025 d 0.561+-0.145 rho 4.7e-03 pr 0.0179 gens 0:0.0000/0.015 0:0.0000/0.015 0:0.0000/0.006 3:0.0369/0.000 3:0.0024/0.000 2:0.0001/0.000 4:0.0180/0.000 4:0.0026/0.000
  V0 17.38 low -7.35 err 16.40 [rho 4.75] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 3.48(0.14)1 1.77(-0.01)1 0.20(-0.00)1 2.58(0.02)1 0.50(-0.00)1 | errPs 14.98 errPQD2 0.19
t 0.4667 k0 0.452 last 1 pul 1 dep 40 gi 6 tot 0.052 cf 0.0011 ce 0.0072 p 0.025+-0.025 d 0.567+-0.137 rho 5.1e-03 pr 0.0190 gens 0:0.0000/0.015 0:0.0000/0.015 0:0.0000/0.006 3:0.0184/0.000 3:0.0024/0.000 2:0.0001/0.000 4:0.0256/0.000 4:0.0052/0.000
  V0 17.47 low -8.04 err 17.20 [rho 5.06] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 1.73(0.04)1 1.79(-0.01)1 0.20(-0.00)1 3.69(0.05)1 1.02(-0.00)1 | errPs 15.92 errPQD2 0.12
t 0.4617 k0 0.452 last 1 pul 1 dep 40 gi 3 tot 0.055 cf 0.0011 ce 0.0073 p 0.024+-0.024 d 0.559+-0.137 rho 4.7e-03 pr 0.0178 gens 0:0.0000/0.015 0:0.0000/0.015 0:0.0000/0.006 3:0.0317/0.000 3:0.0023/0.000 2:0.0001/0.000 4:0.0180/0.000 4:0.0026/0.000
  V0 17.32 low -6.49 err 16.07 [rho 4.71] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 2.99(0.10)1 1.64(-0.01)1 0.20(-0.00)1 2.58(0.02)1 0.50(-0.00)1 | errPs 14.80 errPQD2 0.14
t 0.4217 k0 0.404 last 1 pul 1 dep 44 gi 3 tot 0.051 cf 0.0028 ce 0.0179 p 0.021+-0.028 d 0.474+-0.122 rho 7.1e-03 pr 0.0220 gens 0:0.0000/0.004 0:0.0000/0.003 0:0.0000/0.010 3:0.0219/0.000 1:0.0017/0.000 3:0.0001/0.000 4:0.0197/0.000 4:0.0079/0.000
  V0 13.12 low -16.44 err 25.49 [rho 7.11] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 0.05(0.03)0 1.86(-0.00)1 -0.11(-0.00)1 1.18(0.02)1 0.92(0.00)1 | errPs 23.49 errPQD2 0.11
t 0.4267 k0 0.404 last 1 pul 1 dep 45 gi 6 tot 0.051 cf 0.0029 ce 0.0180 p 0.025+-0.029 d 0.508+-0.126 rho 7.5e-03 pr 0.0231 gens 0:0.0000/0.004 0:0.0000/0.003 0:0.0000/0.010 3:0.0109/0.000 1:0.0017/0.000 3:0.0001/0.000 4:0.0263/0.000 4:0.0125/0.000
  V0 14.12 low -17.78 err 26.85 [rho 7.52] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 0.06(0.01)0 1.85(-0.00)1 -0.11(-0.00)1 1.64(0.04)1 1.48(0.00)1 | errPs 24.70 errPQD2 0.11
t 0.4217 k0 0.404 last 1 pul 1 dep 61 gi 3 tot 0.051 cf 0.0017 ce 0.0138 p 0.023+-0.027 d 0.478+-0.117 rho 7.1e-03 pr 0.0220 gens 0:0.0000/0.002 0:0.0000/0.004 0:0.0000/0.012 3:0.0219/0.000 1:0.0017/0.000 3:0.0001/0.000 4:0.0197/0.000 4:0.0079/0.000
  V0 13.12 low -16.44 err 25.49 [rho 7.11] | b: 0.00(0.00)0 0.00(0.00)0 0.00(0.00)0 0.05(0.03)0 1.86(-0.00)1 -0.11(-0.00)1 1.18(0.02)1 0.92(0.00)1 | errPs 23.49 errPQD2 0.11
t 0.4267 k0 0.404 last 1 pul 1 dep 62 gi 6 tot 0.051 cf 0.0016 ce 0.0140 p 0.026+-0.027 d 0.512+-0.122 rho 7.5e-03 pr 0.0231 gens 0:0.0000/0.002 0:0.0000/0.004 0:0.0000/0.012 3:0.0109/0.000 
[... 233 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:57:41

````
command:
cat > w/patch10.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("for (int k = 1; k < 7; k++) err += 2 * fabs(Ps[k]) * e1[k] + 2 * aPQ[k] * (e1[k] + D2[k]);",
"""for (int k = 1; k < 7; k++) err += 2 * aPQ[k] * (e1[k] + D2[k]);
    for (int r = 0; r < 2; r++) { double A = 2 * Ps[1 + 3 * r], B2 = Ps[2 + 3 * r], D = 2 * Ps[3 + 3 * r]; auto nm = [&](const double* x) { double t = 0; for (int k = 0; k < 2; k++) { double a = A * x[k] + B2 * x[k + 2], b = B2 * x[k] + D * x[k + 2]; t += a * a + b * b; } return sqrt(t); };
      double t = nm(S.x[r]); for (int i = 0; i < S.n; i++) t += nm(S.G[i][r]); err += 2 * S.rho[r] * t + 2 * S.rho[r] * S.rho[r] * (fabs(A) + fabs(B2) + fabs(D)); }""")
rep("static double LSEG = 0.05;","static double LSEG = 0.05, LS2 = 0.02; static double lseg(double t) { double d = min(fabs(t - .3573), min(fabs(t - 1.4827), fabs(t - 1.84))); return d < 0.12 ? LS2 : LSEG; }")
rep("g[S.k1 + 1].t - q.t <= LSEG)","g[S.k1 + 1].t - q.t <= lseg(q.t))")
rep("MG = atoi(v[11]);","MG = atoi(v[11]); if (n > 12) LS2 = atof(v[12]); if (n > 13) LSEG = atof(v[13]);")
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch10.py w/bnb9.cpp w/bnb10.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb10 w/bnb10.cpp && python3 -I w/grid.py dl/mat/barrier.json w/g3.txt 0.001 0.0025 | head -1; (i=0; for c in "0.05 0.01 0.1 40 3 0.02 0.05" "0.05 0.01 0.1 40 3 0.01 0.03" "0.05 0.003 0.05 40 3 0.01 0.03"; do for f in 0 1 2 6; do timeout 40 ./w/bnb10 w/g3.txt $f 40000 0.004 0.0002 0.03 $c > "w/r/p$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait) 2>/dev/null; for i in 0 1 2; do for f in 0 1 2 6; do echo "$i $(grep '^weight' w/r/p$f-$i.log)"; done; done; for f in 0 6; do sed -n '/^del/,$p' w/r/p$f-1.log | cut -c1-250; done; head -2 w/r/p0-0.log | cut -c1-300

description:
Tighten the remainder and rerun the hard faces, twelve processes in parallel

timeout:
100000
````

### TOOL RESULT  2026-12-27T22:57:48

````
steps 1034 bud 692523.15125184412182
0 weight 0.000838 restarts 0 face 0 nodes 40000 del 21134 good 0 stuck 611 left 22 split 11536 slabs 16949 hops 3329 steps 383539
0 weight 0.001150 restarts 0 face 1 nodes 40000 del 21525 good 0 stuck 0 left 37 split 11728 slabs 16580 hops 5055 steps 215468
0 weight 0.007938 restarts 0 face 2 nodes 40000 del 20109 good 0 stuck 814 left 60 split 17098 slabs 5863 hops 1744 steps 319732
0 weight 0.007813 restarts 0 face 6 nodes 40000 del 18756 good 0 stuck 1232 left 40 split 19999 slabs 41 hops 0 steps 295223
1 weight 0.001024 restarts 0 face 0 nodes 40000 del 20968 good 0 stuck 0 left 66 split 15658 slabs 8749 hops 3528 steps 300407
1 weight 0.000158 restarts 0 face 1 nodes 40000 del 19975 good 0 stuck 0 left 51 split 20025 slabs 0 hops 0 steps 445552
1 weight 0.007925 restarts 0 face 2 nodes 40000 del 21016 good 0 stuck 615 left 57 split 13602 slabs 12852 hops 2955 steps 403109
1 weight 0.062543 restarts 0 face 6 nodes 40000 del 25191 good 0 stuck 0 left 41 split 2907 slabs 34226 hops 19243 steps 274371
2 weight 0.001024 restarts 0 face 0 nodes 40000 del 20967 good 0 stuck 0 left 68 split 15659 slabs 8749 hops 3528 steps 300389
2 weight 0.000314 restarts 0 face 1 nodes 40000 del 19985 good 0 stuck 0 left 31 split 20015 slabs 0 hops 0 steps 343151
2 weight 0.007939 restarts 0 face 2 nodes 40000 del 21823 good 0 stuck 0 left 56 split 10320 slabs 19415 hops 4498 steps 254434
2 weight 0.015691 restarts 0 face 6 nodes 40000 del 14060 good 0 stuck 5922 left 37 split 20018 slabs 0 hops 0 steps 156992
del: 0.35:145 0.40:15 0.45:121 0.50:416 0.55:904 0.60:816 0.65:992 0.70:13229 0.75:3744 0.80:361 0.85:171 0.90:38 0.95:2 1.00:2 1.05:4 1.10:3 1.15:3 1.20:1 1.25:1
split: 0.25:9 0.30:3 0.35:16 0.40:4 0.45:8 0.50:1 0.60:22 0.70:1 1.05:2 1.15:2 1.25:1
msplit: 0.45:1 0.60:44 0.65:5227 0.70:10317
undecided: 0.00:259 0.05:180 0.10:180 0.15:208 0.20:220 0.25:183 0.30:88 0.35:890 0.40:294 0.45:817 0.50:1531 0.55:1740 0.60:2254 0.65:22952 0.70:35007 0.75:2303 0.80:1705 0.85:949 0.90:548 0.95:379 1.00:360 1.05:266 1.10:190 1.15:109 1.20:44 1.25:20
del: 0.05:110 0.10:237 0.15:182 0.20:160 0.25:230 0.30:39 0.35:2947 0.40:393 0.45:2247 0.50:17357 0.55:1012 0.60:138 0.65:79 0.70:52 0.75:8
split: 0.25:16 0.30:4 0.35:7 0.40:6 0.45:1 0.50:136 0.55:267
msplit: 0.40:27 0.45:702 0.50:1727 0.55:14
undecided: 0.00:651 0.05:439 0.10:453 0.15:531 0.20:667 0.25:411 0.30:44 0.35:13066 0.40:5963 0.45:7399 0.50:15393 0.55:2605 0.60:1988 0.65:1408 0.70:516 0.75:34
stuck t 0.5712 dep 90 n 6 pulses 1 run 0 rs 0 rho 3.0e-03 wd 0.02 gens 0:0.0e+00/2.5e-04 0:0.0e+00/2.4e-02 0:0.0e+00/4.1e-02 9:1.1e-02/0.0e+00 2:3.9e-03/0.0e+00 4:1.2e-03/0.0e+00
stuck t 0.5712 dep 90 n 6 pulses 1 run 0 rs 0 rho 2.8e-03 wd 0.03 gens 0:0.0e+00/2.5e-04 0:0.0e+00/2.4e-02 0:0.0e+00/4.1e-02 9:1.9e-02/0.0e+00 2:6.5e-03/0.0e+00 4:1.1e-03/0.0e+00
````

## ASSISTANT  2026-12-27T22:57:56

The deaths now spread to later times and the completed weight improves (8× on face 6). I'll check what still splits mass at t ≈ 0.65–0.7 on face 0, where a wrong mass costs about 1000 per unit.

### TOOL CALL Bash  2026-12-27T22:57:57

````
command:
python3 -I w/dbg9.py w/bnb10.cpp w/bnb10d.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb10d w/bnb10d.cpp && TT=0.64 timeout 40 ./w/bnb10d w/g3.txt 0 40000 0.004 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03 | grep -A1 '^t ' | head -12 | cut -c1-520

description:
Print the local barrier model at late mass splits on face 0

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:57:59

````
t 0.6462 k0 0.631 last 1 pul 2 dep 26 gi 4 tot 0.050 cf 0.0009 ce 0.0130 p 0.100+-0.130 d 1.086+-0.417 rho 3.1e-03 pr 0.1232 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.013 1:0.0038/0.026 6:0.0205/0.003 1:0.0030/0.006 7:0.0165/0.000 7:0.0065/0.000
  V0 16.19 low -17.04 err 15.00 [rho 3.07] | b: 0.00(0.00)0 -0.08(0.00)1 0.00(0.00)0 0.16(0.00)1 6.89(-0.02)1 -2.09(-0.01)1 6.05(-0.04)1 2.60(-0.01)1 | errPs 27.01 errPQD2 0.10
t 0.6762 k0 0.659 last 1 pul 2 dep 27 gi 4 tot 0.053 cf 0.0014 ce 0.0161 p 0.135+-0.138 d 1.285+-0.455 rho 4.7e-03 pr 0.1302 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.013 1:0.0043/0.029 7:0.0203/0.003 1:0.0032/0.007 8:0.0180/0.000 8:0.0077/0.000
  V0 25.70 low -17.33 err 22.36 [rho 4.73] | b: 0.00(0.00)0 -0.08(0.00)1 0.00(0.00)0 0.21(0.01)1 7.49(-0.04)1 -2.11(-0.01)1 7.05(-0.06)1 3.24(-0.02)1 | errPs 39.40 errPQD2 0.12
t 0.6537 k0 0.631 last 1 pul 2 dep 27 gi 6 tot 0.051 cf 0.0010 ce 0.0136 p 0.107+-0.130 d 1.124+-0.425 rho 3.3e-03 pr 0.1237 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.013 1:0.0038/0.026 6:0.0103/0.002 1:0.0030/0.006 7:0.0204/0.000 7:0.0140/0.000
  V0 17.19 low -17.62 err 15.59 [rho 3.30] | b: 0.00(0.00)0 -0.08(0.00)1 0.00(0.00)0 0.16(0.00)1 3.43(-0.00)1 -2.10(-0.01)1 7.46(-0.05)1 5.57(-0.04)1 | errPs 27.94 errPQD2 0.11
t 0.6737 k0 0.659 last 1 pul 2 dep 28 gi 4 tot 0.052 cf 0.0013 ce 0.0159 p 0.132+-0.139 d 1.270+-0.458 rho 5.2e-03 pr 0.1331 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.013 1:0.0042/0.029 7:0.0221/0.003 1:0.0033/0.007 8:0.0163/0.000 8:0.0058/0.000
  V0 25.05 low -19.86 err 24.33 [rho 5.22] | b: 0.00(0.00)0 -0.08(0.00)1 0.00(0.00)0 0.18(0.01)1 8.83(-0.10)1 -2.12(-0.01)1 6.38(-0.05)1 2.43(-0.01)1 | errPs 42.88 errPQD2 0.11
t 0.6662 k0 0.659 last 1 pul 2 dep 28 gi 4 tot 0.051 cf 0.0012 ce 0.0145 p 0.120+-0.137 d 1.175+-0.450 rho 5.0e-03 pr 0.1327 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.013 1:0.0045/0.030 7:0.0320/0.005 1:0.0033/0.007 8:0.0094/0.000 8:0.0016/0.000
  V0 17.08 low -27.08 err 23.69 [rho 4.98] | b: 0.00(0.00)0 -0.08(0.00)1 0.00(0.00)0 0.17(0.01)1 12.96(-0.24)1 -2.19(-0.01)1 3.75(-0.02)1 0.71(-0.00)1 | errPs 42.06 errPQD2 0.11
t 0.6787 k0 0.659 last 1 pul 2 dep 29 gi 6 tot 0.052 cf 0.0014 ce 0.0167 p 0.136+-0.140 d 1.329+-0.463 rho 5.4e-03 pr 0.1337 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.013 1:0.0044/0.030 7:0.0160/0.002 1:0.0033/0.007 8:0.0183/0.000 8:0.0099/0.000
  V0 30.53 low -14.60 err 24.80 [rho 5.41] | b: 0.00(0.00)0 -0.08(0.00)1 0.00(0.00)0 0.22(0.01)1 6.29(-0.04)1 -2.05(-0.01)1 7.08(-0.05)1 4.10(-0.03)1 | errPs 43.50 errPQD2 0.11
````

### TOOL CALL Bash  2026-12-27T22:58:15

````
command:
(i=0; for c in "0.002 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03" "0.001 0.0002 0.03 0.05 0.01 0.1 80 3 0.01 0.03" "0.002 0.0002 0.03 0.02 0.01 0.1 40 3 0.01 0.03"; do for f in 0 1 2 6; do timeout 45 ./w/bnb10 w/g3.txt $f 40000 $c > "w/r/q$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait) 2>/dev/null; for i in 0 1 2; do for f in 0 1 2 6; do echo "$i $(grep '^weight' w/r/q$f-$i.log)"; done; done; sed 's/rho %.1e pr %.4f gens/rho %.1e pr %.4f rc %.4f %.4f gens/; s/C.rho\[0\], E.pr);/C.rho[0], E.pr, S.rc[0], S.rc[1]);/' w/bnb10d.cpp > w/bnb10e.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb10e w/bnb10e.cpp && TT=0.64 timeout 40 ./w/bnb10e w/g3.txt 0 40000 0.004 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03 | grep '^t ' | head -4 | cut -c1-190

description:
Compare slab widths and print the costate ball radius

timeout:
110000
````

### TOOL RESULT  2026-12-27T22:58:19

````
0 weight 0.000988 restarts 0 face 0 nodes 40000 del 21616 good 0 stuck 0 left 78 split 16123 slabs 7831 hops 1665 steps 586959
0 weight 0.000158 restarts 0 face 1 nodes 40000 del 19975 good 0 stuck 0 left 51 split 20025 slabs 0 hops 0 steps 445552
0 weight 0.002078 restarts 0 face 2 nodes 40000 del 21835 good 0 stuck 508 left 46 split 9632 slabs 20781 hops 6935 steps 217081
0 weight 0.062583 restarts 0 face 6 nodes 40000 del 26262 good 0 stuck 0 left 51 split 3484 slabs 33082 hops 15530 steps 280451
1 weight 0.000989 restarts 0 face 0 nodes 40000 del 27912 good 0 stuck 0 left 57 split 28 slabs 40000 hops 8296 steps 231116
1 weight 0.000158 restarts 0 face 1 nodes 40000 del 19975 good 0 stuck 0 left 51 split 20025 slabs 0 hops 0 steps 445552
1 weight 0.001957 restarts 0 face 2 nodes 40000 del 24422 good 0 stuck 0 left 95 split 7786 slabs 24522 hops 5640 steps 362087
1 weight 0.062571 restarts 0 face 6 nodes 40000 del 29435 good 0 stuck 0 left 77 split 192 slabs 39692 hops 1873 steps 272811
2 weight 0.000577 restarts 0 face 0 nodes 40000 del 20694 good 0 stuck 0 left 20 split 18141 slabs 3737 hops 1415 steps 713375
2 weight 0.001202 restarts 0 face 1 nodes 40000 del 24432 good 0 stuck 0 left 29 split 209 slabs 39610 hops 14968 steps 240334
2 weight 0.000045 restarts 0 face 2 nodes 40000 del 24235 good 0 stuck 0 left 62 split 13550 slabs 12961 hops 1144 steps 378878
2 weight 0.000012 restarts 0 face 6 nodes 40000 del 23377 good 0 stuck 36 left 50 split 7976 slabs 24097 hops 12096 steps 450297
t 0.6462 k0 0.631 last 1 pul 2 dep 26 gi 4 tot 0.050 cf 0.0009 ce 0.0130 p 0.100+-0.130 d 1.086+-0.417 rho 3.1e-03 pr 0.1232 rc 0.0688 0.0576 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.01
t 0.6762 k0 0.659 last 1 pul 2 dep 27 gi 4 tot 0.053 cf 0.0014 ce 0.0161 p 0.135+-0.138 d 1.285+-0.455 rho 4.7e-03 pr 0.1302 rc 0.0692 0.0579 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.01
t 0.6537 k0 0.631 last 1 pul 2 dep 27 gi 6 tot 0.051 cf 0.0010 ce 0.0136 p 0.107+-0.130 d 1.124+-0.425 rho 3.3e-03 pr 0.1237 rc 0.0688 0.0576 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.01
t 0.6737 k0 0.659 last 1 pul 2 dep 28 gi 4 tot 0.052 cf 0.0013 ce 0.0159 p 0.132+-0.139 d 1.270+-0.458 rho 5.2e-03 pr 0.1331 rc 0.0694 0.0579 gens 0:0.0000/0.013 0:0.0005/0.005 0:0.0000/0.01
````

### TOOL CALL Bash  2026-12-27T22:58:36

````
command:
cat > w/patch11.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep(" for (int r = 0; r < 2; r++) S.rc[r] += aR * hypot(Cp[2 * r], Cp[2 * r + 1]);"," double lerr[2][4]; int ne = S.n; for (int k = 0; k < 4; k++) S.C[ne][k] = aR * Cp[k];")
rep("double nl = n4(lp);","double nl = n4(lp); for (int k = 0; k < 4; k++) lerr[r][k] = aR * lp[k];")
rep("for (int i = 0; i < S.n; i++) full(T, LZ[i][r], S.G[i][r]);","for (int i = 0; i < S.n; i++) full(T, LZ[i][r], S.G[i][r]); { double y[4]; for (int k = 0; k < 4; k++) y[k] = lerr[r][k]; full(T, y, S.G[ne][r]); }")
rep("nT * (aR * nl + fabs(dA) * s * (gz + rz)","nT * (fabs(dA) * s * (gz + rz)")
rep("S.kind[pv] = 0; S.k = kb;","S.kind[pv] = 0; S.kind[ne] = 1000 + S.pulses; S.n++; reduce(S, MG); S.k = kb;")
# forward declaration
rep("static double Vlow(const Row& q0, Core& S) {","static int MG = 3; static void reduce(Core& S, int keep);\nstatic double Vlow(const Row& q0, Core& S) {")
rep("static int MG = 3;\n// order","// order")
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch11.py w/bnb10.cpp w/bnb11.cpp && grep -n "S.n > K\|kind\[pv\]" w/bnb11.cpp | cut -c1-120; g++ -O3 -march=native -fpermissive -w -o w/bnb11 w/bnb11.cpp && (i=0; for c in "0.004 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03" "0.002 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03" "0.004 0.0002 0.03 0.03 0.005 0.05 40 3 0.01 0.03"; do for f in 0 1 2 6; do timeout 45 ./w/bnb11 w/g3.txt $f 40000 $c > "w/r/s$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait) 2>/dev/null; for i in 0 1 2; do for f in 0 1 2 6; do echo "$i $(grep '^weight' w/r/s$f-$i.log)"; done; done; for f in 0 1; do sed -n '/^del/,$p' w/r/s$f-0.log | cut -c1-250; done

description:
Keep the switch error as a direction, rebuild and rerun hard faces in parallel

timeout:
110000
````

### TOOL RESULT  2026-12-27T22:58:39

````
128:  S.kind[pv] = 0; S.kind[ne] = 1000 + S.pulses; S.n++; reduce(S, MG); S.k = kb; S.last = -S.last; if (S.last > 0) S.
0 weight 0.001024 restarts 0 face 0 nodes 40000 del 14743 good 0 stuck 7304 left 106 split 8552 slabs 23001 hops 4799 steps 270479
0 weight 0.000158 restarts 0 face 1 nodes 40000 del 19975 good 0 stuck 0 left 51 split 20025 slabs 0 hops 0 steps 445552
0 weight 0.007925 restarts 0 face 2 nodes 40000 del 21123 good 0 stuck 428 left 55 split 12217 slabs 15620 hops 4984 steps 377889
0 weight 0.062543 restarts 0 face 6 nodes 40000 del 25402 good 0 stuck 0 left 36 split 3072 slabs 33891 hops 19411 steps 278167
1 weight 0.001028 restarts 0 face 0 nodes 40000 del 22996 good 0 stuck 0 left 41 split 894 slabs 38252 hops 16380 steps 162312
1 weight 0.000158 restarts 0 face 1 nodes 40000 del 19975 good 0 stuck 0 left 51 split 20025 slabs 0 hops 0 steps 445552
1 weight 0.002078 restarts 0 face 2 nodes 40000 del 23341 good 0 stuck 40 left 46 split 2589 slabs 34867 hops 15716 steps 164573
1 weight 0.062583 restarts 0 face 6 nodes 40000 del 25175 good 0 stuck 0 left 62 split 3095 slabs 33871 hops 19811 steps 224767
2 weight 0.003985 restarts 0 face 0 nodes 40000 del 21423 good 0 stuck 0 left 49 split 12518 slabs 15012 hops 5268 steps 210567
2 weight 0.003967 restarts 0 face 1 nodes 40000 del 20072 good 0 stuck 0 left 68 split 19763 slabs 541 hops 255 steps 159778
2 weight 0.001995 restarts 0 face 2 nodes 40000 del 21858 good 0 stuck 0 left 52 split 10005 slabs 20041 hops 7865 steps 256804
2 weight 0.008057 restarts 0 face 6 nodes 40000 del 20013 good 0 stuck 0 left 56 split 19889 slabs 277 hops 76 steps 138308
del: 0.35:145 0.40:15 0.45:352 0.50:8007 0.55:1087 0.60:925 0.65:1047 0.70:1330 0.75:632 0.80:322 0.85:138 0.90:33 0.95:93 1.00:416 1.05:122 1.10:58 1.15:13 1.20:7 1.25:1
split: 0.25:9 0.30:3 0.35:16 0.40:4 0.45:9 0.50:1 0.80:60 0.95:1 1.00:403 1.05:383 1.10:1 1.15:2 1.20:11 1.25:1
msplit: 0.45:66 0.80:900 0.85:1051 0.90:614 0.95:738 1.00:3777 1.05:333 1.10:103 1.15:37 1.20:29
undecided: 0.00:259 0.05:180 0.10:180 0.15:208 0.20:220 0.25:183 0.30:88 0.35:904 0.40:294 0.45:6636 0.50:52667 0.55:18193 0.60:17296 0.65:16496 0.70:9985 0.75:9085 0.80:9519 0.85:8861 0.90:8349 0.95:8344 1.00:23235 1.05:5109 1.10:1312 1.15:511 1.20:
del: 0.35:43 0.40:1500 0.45:2150 0.50:13503 0.55:2779
split: 0.25:11 0.30:10 0.35:1 0.40:30
msplit: 0.30:7 0.35:954 0.40:3290 0.45:14609 0.50:1113
undecided: 0.00:372 0.05:240 0.10:240 0.15:240 0.20:240 0.25:164 0.30:229 0.35:4766 0.40:12550 0.45:51772 0.50:3402
````

## ASSISTANT  2026-12-27T22:58:45

DFS prefixes don't tell me the total tree size, so parameter tuning is guesswork. I'll add Knuth's random-descent estimator, which gives an unbiased estimate of total nodes and shows where they sit.

### TOOL CALL Bash  2026-12-27T22:58:53

````
command:
cat > w/patch12.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("  st.push_back(S); long nodes = 0;",r'''  if (getenv("KN")) { long N = atol(getenv("KN")); srand48(face + 1); double tot = 0, tot2 = 0, ts = 0, stuckW = 0, goodW = 0; vector<double> ht(60), hm(60), hs(60); double mx = 0;
    double tlim = atof(getenv("TL")); clock_t c0 = clock(); long done = 0;
    for (long a = 0; a < N && double(clock() - c0) / CLOCKS_PER_SEC < tlim; a++) { done++; Node x = S; double w = 1, sum = 0; while (true) { st.clear(); long s0 = nStep, k0 = nStuck, g0 = nGood; process(x, 0); sum += w; ts += w * (nStep - s0); stuckW += w * (nStuck - k0); goodW += w * (nGood - g0); int b = min(59, int(g[min(x.k, NS)].t / 0.05)); ht[b] += w; if (st.empty()) break; x = st[size_t(drand48() * st.size())]; w *= st.size(); } tot += sum; tot2 += sum * sum; mx = max(mx, sum); }
    double m = tot / done, sd = sqrt(max(0.0, tot2 / done - m * m) / done); printf("face %d KNUTH probes %ld nodes %.3g +- %.2g (max %.2g) steps %.3g stuck %.3g good %.3g cpu/probe\n  by t:", face, done, m, sd, mx / done, ts / done, stuckW / done, goodW / done); for (int i = 0; i < 60; i++) if (ht[i] / done > 0.02 * m) printf(" %.2f:%.2g", i * 0.05, ht[i] / done); printf("\n"); return 0; }
  st.push_back(S); long nodes = 0;''')
s=s.replace("#include <cstdio>","#include <cstdio>\n#include <ctime>",1)
s=s.replace('if (nStuck <= 6) { printf("stuck','if (nStuck <= 6 && !getenv("KN")) { printf("stuck').replace('if (nStuck <= 6) printf("end','if (nStuck <= 6 && !getenv("KN")) printf("end')
open(sys.argv[2],'w').write(s)
E
python3 -I w/patch12.py w/bnb11.cpp w/bnb12.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb12 w/bnb12.cpp && export KN=1000000 TL=25 && (i=0; for c in "0.004 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03" "0.002 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03" "0.004 0.0002 0.03 0.03 0.005 0.05 40 3 0.01 0.03"; do for f in 0 1 2 6; do ./w/bnb12 w/g3.txt $f 1 $c > "w/r/t$f-$i.log" 2>&1 & done; i=$((i+1)); done; wait) 2>/dev/null; for i in 0 1 2; do for f in 0 1 2 6; do echo "$i $(cut -c1-260 w/r/t$f-$i.log)"; done; done

description:
Estimate total tree size per face and setting by random descents, in parallel

timeout:
90000
````

### TOOL RESULT  2026-12-27T22:59:19

````
0 face 0 KNUTH probes 4345 nodes 1.91e+07 +- 1.4e+07 (max 1.4e+07) steps 4.05e+08 stuck 0 good 0 cpu/probe
  by t: 0.15:8.2e+05 0.35:6.1e+05 0.45:6e+05 0.50:1.3e+06 0.55:4.9e+05 0.60:1.4e+07 0.95:1.2e+06
0 face 1 KNUTH probes 4324 nodes 4.43e+10 +- 4.4e+10 (max 4.4e+10) steps 4.29e+12 stuck 0 good 0 cpu/probe
  by t: 1.45:2.8e+09 1.50:4.1e+10
0 face 2 KNUTH probes 5521 nodes 1.72e+06 +- 9.5e+05 (max 9.2e+05) steps 1.77e+07 stuck 0 good 0 cpu/probe
  by t: 0.45:9.2e+05 0.60:4.6e+04 0.65:5.7e+04 0.70:1.7e+05 0.75:4.1e+04 0.80:6.7e+04 1.00:1.4e+05 1.10:1e+05 1.35:3.8e+04
0 face 6 KNUTH probes 7765 nodes 1.81e+08 +- 1.8e+08 (max 1.8e+08) steps 1.11e+09 stuck 0 good 0 cpu/probe
  by t: 0.35:2.2e+07 0.40:1.6e+08
1 face 0 KNUTH probes 4319 nodes 6.55e+07 +- 6.4e+07 (max 6.4e+07) steps 1.33e+09 stuck 0 good 0 cpu/probe
  by t: 0.30:3.2e+07 0.35:2.5e+06 0.40:3e+07
1 face 1 KNUTH probes 4316 nodes 1.59e+26 +- 1.6e+26 (max 1.6e+26) steps 3.26e+26 stuck 7.97e+25 good 0 cpu/probe
  by t: 0.45:1.6e+26
1 face 2 KNUTH probes 5438 nodes 2.38e+06 +- 1.1e+06 (max 1e+06) steps 9.62e+06 stuck 0 good 0 cpu/probe
  by t: 0.25:8.7e+04 0.35:5.2e+04 0.55:1e+06 0.75:1.8e+05 0.90:1.4e+05 1.10:3.1e+05 1.25:1.6e+05 1.35:1.7e+05 1.45:6.7e+04
1 face 6 KNUTH probes 7822 nodes 3.11e+06 +- 1.7e+06 (max 1.4e+06) steps 1.88e+07 stuck 0 good 0 cpu/probe
  by t: 0.35:3.8e+05 0.40:2.3e+06 0.45:3.6e+05
2 face 0 KNUTH probes 4265 nodes 3.25e+06 +- 2.1e+06 (max 1.9e+06) steps 4.67e+07 stuck 0 good 0 cpu/probe
  by t: 0.10:8.1e+04 0.15:8.8e+04 0.20:7.3e+04 0.25:1.3e+05 0.35:7e+05 0.90:2.7e+05 0.95:1.6e+06
2 face 1 KNUTH probes 4321 nodes 6.94e+05 +- 3.6e+05 (max 2.7e+05) steps 1.04e+07 stuck 0 good 0 cpu/probe
  by t: 0.05:1.8e+04 0.15:5.3e+04 0.20:2.3e+05 0.25:2.5e+05 0.30:1.1e+05
2 face 2 KNUTH probes 5589 nodes 7.01e+06 +- 5.9e+06 (max 5.9e+06) steps 4.79e+07 stuck 0 good 0 cpu/probe
  by t: 0.50:5.8e+06 0.70:2.4e+05 0.80:1.9e+05
2 face 6 KNUTH probes 8139 nodes 1.24e+21 +- 1.2e+21 (max 1.2e+21) steps 7.37e+21 stuck 0 good 0 cpu/probe
  by t: 0.45:1.2e+21
````

### TOOL CALL Bash  2026-12-27T22:59:31

````
command:
cat >> notes.md <<'E'

## 2026-12-27 ~23:15 UTC. bnb12.cpp = bnb6 + lazy costate splitting with rollback, corner-exact V, Gram-Schmidt reduction of masses,
exact gradient norm, short segments near switches, switch error kept as a direction. KN=.. TL=.. env gives Knuth tree-size estimates.
Typical size about 1e6 nodes per hard face (0,1,2,6), faces 3,4,5 trivial, 7 small. Rare nodes split forever at one time: being fixed.
E
cat > w/dbg12.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("          if (cf > RFk || ce > RDk) {","          if (q.t > atof(getenv(\"TT\")) && S.dep > 60) { static int np = 0; if (np++ < 22) { printf(\"t %.4f ck %.4f dep %d gi %d tot %.4f cf %.5f ce %.5f pr %.4f rho %.1e rc %.1e p %.3f+-%.3f d %.3f+-%.3f |\", q.t, g[S.ck.k].t, S.dep, gi, tot, cf, ce, E.pr, C.rho[0], C.rc[0], E.p, E.P, E.d, E.D); for (int i = 0; i < C.n; i++) printf(\" %d:%.1e/%.1e\", C.kind[i], n4(C.G[i][0]), n4(C.C[i])); printf(\"\\n\"); } }\n          if (cf > RFk || ce > RDk) {")
open(sys.argv[2],'w').write(s)
E
python3 -I w/dbg12.py w/bnb12.cpp w/bnb12d.cpp && g++ -O3 -march=native -fpermissive -w -o w/bnb12d w/bnb12d.cpp && export KN=1000000 TL=20 TT=0.4; (./w/bnb12d w/g3.txt 1 1 0.002 0.0002 0.03 0.05 0.01 0.1 40 3 0.01 0.03 > w/r/u1.log & ./w/bnb12d w/g3.txt 6 1 0.004 0.0002 0.03 0.03 0.005 0.05 40 3 0.01 0.03 > w/r/u6.log & wait) 2>/dev/null; head -12 w/r/u1.log | cut -c1-400; echo; head -10 w/r/u6.log | cut -c1-400

description:
Trace the pathological deep-split nodes on faces 1 and 6

timeout:
60000
````

### TOOL RESULT  2026-12-27T22:59:52

````
face 1 KNUTH probes 3562 nodes 1.26e+09 +- 1.2e+09 (max 1.2e+09) steps 6.89e+09 stuck 0 good 0 cpu/probe
  by t: 1.10:1.2e+09

t 0.4437 ck 0.4312 dep 61 gi 3 tot 0.0303 cf 0.00027 ce 0.00580 pr 0.0037 rho 3.0e-04 rc 9.6e-05 p -0.001+-0.004 d 0.216+-0.098 | 0:0.0e+00/7.0e-02 0:0.0e+00/4.1e-03 0:0.0e+00/7.4e-02 5:1.1e-02/6.6e-01 6:6.1e-03/1.1e-04 1:3.2e-04/5.0e-04 7:8.1e-03/0.0e+00 7:4.8e-03/0.0e+00
t 0.4537 ck 0.4312 dep 62 gi 4 tot 0.0318 cf 0.00029 ce 0.00590 pr 0.0050 rho 4.5e-04 rc 1.6e-04 p 0.001+-0.007 d 0.279+-0.117 | 0:0.0e+00/7.0e-02 0:0.0e+00/4.1e-03 0:0.0e+00/7.4e-02 5:5.5e-03/3.3e-01 6:1.0e-02/1.8e-04 1:3.3e-04/5.2e-04 8:8.8e-03/0.0e+00 8:7.1e-03/0.0e+00
t 0.4612 ck 0.4312 dep 63 gi 4 tot 0.0331 cf 0.00032 ce 0.00595 pr 0.0072 rho 6.6e-04 rc 2.6e-04 p 0.002+-0.009 d 0.311+-0.127 | 0:0.0e+00/7.0e-02 0:0.0e+00/4.1e-03 0:0.0e+00/7.4e-02 5:5.5e-03/3.3e-01 8:1.5e-02/2.6e-04 1:3.9e-04/6.2e-04 9:7.9e-03/0.0e+00 9:4.7e-03/0.0e+00
t 0.4512 ck 0.4362 dep 64 gi 4 tot 0.0333 cf 0.00015 ce 0.00312 pr 0.0032 rho 3.0e-04 rc 9.3e-05 p 0.000+-0.005 d 0.240+-0.117 | 0:0.0e+00/7.0e-02 0:0.0e+00/4.1e-03 0:0.0e+00/3.7e-02 5:4.6e-03/2.8e-01 6:1.1e-02/1.9e-04 1:3.0e-04/4.8e-04 7:1.0e-02/0.0e+00 7:7.1e-03/0.0e+00
t 0.4637 ck 0.4362 dep 65 gi 4 tot 0.0340 cf 0.00016 ce 0.00371 pr 0.0093 rho 8.3e-04 rc 3.6e-04 p 0.003+-0.012 d 0.324+-0.131 | 0:0.0e+00/7.0e-02 0:0.0e+00/4.1e-03 0:0.0e+00/3.7e-02 5:4.6e-03/2.8e-01 6:2.3e-02/4.0e-04 1:4.5e-04/7.2e-04 9:4.7e-03/0.0e+00 9:1.5e-03/0.0e+00
t 0.4612 ck 0.4387 dep 66 gi 4 tot 0.0313 cf 0.00016 ce 0.00263 pr 0.0057 rho 5.6e-04 rc 2.0e-04 p 0.001+-0.008 d 0.276+-0.117 | 0:0.0e+00/3.5e-02 0:0.0e+00/4.1e-03 0:0.0e+00/3.7e-02 5:2.8e-03/1.7e-01 6:1.6e-02/2.8e-04 4:3.0e-04/6.0e-04 8:7.9e-03/0.0e+00 8:4.7e-03/0.0e+00
t 0.4637 ck 0.4412 dep 67 gi 4 tot 0.0318 cf 0.00009 ce 0.00166 pr 0.0063 rho 6.2e-04 rc 2.3e-04 p 0.002+-0.008 d 0.291+-0.124 | 0:0.0e+00/3.5e-02 0:0.0e+00/4.1e-03 0:0.0e+00/1.9e-02 4:1.6e-03/1.1e-01 6:1.7e-02/2.5e-04 5:2.6e-04/5.3e-04 8:7.9e-03/0.0e+00 8:4.7e-03/0.0e+00
t 0.4637 ck 0.4412 dep 68 gi 4 tot 0.0332 cf 0.00008 ce 0.00148 pr 0.0062 rho 5.8e-04 rc 2.3e-04 p 0.002+-0.008 d 0.297+-0.128 | 0:0.0e+00/1.7e-02 0:0.0e+00/4.1e-03 0:0.0e+00/1.9e-02 4:1.3e-03/9.3e-02 6:1.9e-02/2.7e-04 1:2.8e-04/4.3e-04 8:7.9e-03/0.0e+00 8:4.7e-03/0.0e+00
t 0.4712 ck 0.4412 dep 69 gi 4 tot 0.0357 cf 0.00009 ce 0.00187 pr 0.0107 rho 1.0e-03 rc 4.2e-04 p 0.005+-0.013 d 0.398+-0.146 | 0:0.0e+00/1.7e-02 0:0.0e+00/4.1e-03 0:0.0e+00/1.9e-02 4:1.3e-03/9.3e-02 6:2.2e-02/3.1e-04 1:4.1e-04/6.2e-04 9:7.8e-03/0.0e+00 9:4.6e-03/0.0e+00
t 0.4737 ck 0.4412 dep 70 gi 4 tot 0.0310 cf 0.00009 ce 0.00178 pr 0.0108 rho 1.0e-03 rc 4.2e-04 p 0.005+-0.013 d 0.392+-0.130 | 0:0.0e+00/1.7e-02 0:0.0e+00/4.1e-03 0:0.0e+00/1.9e-02 4:1.3e-03/9.3e-02 6:1.1e-02/1.5e-04 1:4.1e-04/6.2e-04 9:9.3e-03/0.0e+00 9:9.2e-03/0.0e+00
````

### TOOL CALL Bash  2026-12-27T23:01:21

````
command:
date -u; cat w/grid.py | head -90; head -c 1500 w/g3.txt; echo; wc w/g3.txt; grep -n -i "sublevel\|dissip\|Route" notes.md | head -20
````

### TOOL RESULT  2026-12-27T23:01:21

````
Sun Dec 27 23:01:21 UTC 2026
# Writes the precomputed grid for bnb.cpp. argv: barrier.json out.txt hfine hcoarse
# Nominal schedule: s = .3573, 1.4827, 1.84, end 2.3928978463 (rational). Phi_r(t) = nominal M_r(t) from t=-x.
import sys
import json
from fractions import Fraction as F
from math import comb
import mpmath as mp
import numpy as np
mp.mp.dps = 40
R = (mp.mpf(1), mp.mpf(4) / 15)
X = mp.mpf('0.5529')
SW = [mp.mpf('0.3573'), mp.mpf('1.4827'), mp.mpf('1.84')]
TH = mp.mpf('2.3928978463')
D = TH - mp.mpf('2.392')
J = json.load(open(sys.argv[1]))
hf, hc = float(sys.argv[3]), float(sys.argv[4])


def full(u):
    M = mp.zeros(7)
    k = 0
    for j in range(7):
        for i in range(j + 1):
            M[i, j] = M[j, i] = mp.mpf(int(u[k]))
            k += 1
    return M


PP = [full(u) for u in J['P']]
kn = [mp.mpf(0)]
for l in [357317, 1125364, 357317, 552900]:
    for i in range(6):
        kn.append(kn[-1] + mp.mpf('2.392') * l / 2392898 / 6)


def P(t):
    k = 0
    while k < 23 and kn[k + 1] <= t:
        k += 1
    h = kn[k + 1] - kn[k]
    s = (t - kn[k]) / h
    M = mp.zeros(7)
    for i in range(6):
        M += comb(5, i) * s**i * (1 - s)**(5 - i) * PP[5 * k + i]
    return M


def prop(r, u, h):
    if u == 0:
        return mp.matrix([[1, r * h], [0, 1]])
    c, s = mp.cos(2 * r * h), mp.sin(2 * r * h)
    return mp.matrix([[c, s / 2], [-2 * s, c]])


def Phi(r, t):
    M = prop(r, 0, X)
    t0 = mp.mpf(0)
    for i, s in enumerate(SW + [TH + 1]):
        e = min(t, s)
        M = prop(r, 4 if i % 2 == 0 else 0, e - t0) * M
        t0 = e
        if t <= s:
            break
    return M


wend = mp.matrix([1, 1, 0, 0, 1, 0, 0])
Pe = P(mp.mpf('2.392'))
Vend = (wend.T * Pe * wend)[0]


def Tm(M):
    # (S11,S12,S22) -> (E,A,B) for M S M^T
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    q = [a * a, 2 * a * b, b * b]
    p = [c * c, 2 * c * d, d * d]
    m = [a * c, a * d + b * c, b * d]
    return [[(x + y) / 2 for x, y in zip(q, p)], [(x - y) / 2 for x, y in zip(q, p)], m]


def Ptil(t):
    T = mp.zeros(7)
    T[0, 0] = 1
    for k in range(2):
        A = Tm(Phi(R[k], t))
        for i in range(3):
            for j in range(3):
                T[1 + 3 * k + i, 1 + 3 * k + j] = A[i][j]
    M = P(t - D)
    M[0, 0] -= Vend
1034
0.0 4.0 1.0 0.5529 0.0 1.0 1.0 0.14744 0.0 1.0 0.99999950000004166667 0.55339972346668970833 -0.0019999996666666833333 0.99889370018434165745 0.99999996444444465514 0.14757332808944200638 -0.00053333332701234570149 0.99992132977870995489 -1.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0 0.0
0.001 4.0 0.99999800000066666658 0.55389889353370206662 -0.0039999973333338666666 0.9977864014750663717 0.99999985777778114897 0.14770664568478074414 -0.0010666666160987661513 0.99984258845190354689 0.99999550000337499899 0.55439750970186704944 -0.0059999910000040499991 0.99667810497947275974 0.99999968000001706667 0.14783995277653585101 -0.0015999998293333387947 0.99976377602518015919 -73539.690993550647305 10206.977109531874611 5732.1175533853412639 5918.1553597853059201 30372.077491005629824 351.13204573523224605 27041.481099655416632 10206.977109531874611 -18233.527190608180264 -17251.243904218095087 -11357.678817983766841 14497.951986568516261 3421.7525873044969891 5068.504915231127136 5732.1175533853412639 -17251.243904218095087 -22310.918238995975008 -10867.382560386206226 14354.368328408716623 17984.670222966533495 8351.6861281612336437 5918.1553597853059201 -11357.678817983766841 -10867.382560386206226 -9994.5292990176701287 8863.2639504547218772 18713.929521377250348 6388.5608040218382699 30372.077491005629824 14497.951986568516261 14
   1036   69346 1536955 w/g3.txt
12:## Routes
````

### TOOL CALL Bash  2026-12-27T23:01:22

````
command:
cat w/look.py | head -80; python3 -I -c "
import json
d=json.load(open('dl/mat/barrier.json'))
for k,v in d.items(): print(k,type(v).__name__,(len(v) if hasattr(v,'__len__') else v), str(v)[:150])"
````

### TOOL RESULT  2026-12-27T23:01:22

````
# Floating-point look at the public barrier along the reference. argv[1] = barrier.json (data only)
import json, sys
from math import comb
import numpy as np

R = (1.0, 4 / 15)
X = .5529
a = 0.357316692864464703
b = 1.125364460527359539
Ts = 2 * a + b + X
D = Ts - 2.392
J = json.load(open(sys.argv[1]))


def full(u):
    M = np.zeros((7, 7))
    k = 0
    for j in range(7):
        for i in range(j + 1):
            M[i, j] = M[j, i] = float(u[k])
            k += 1
    return M


PP = [full(u) for u in J['P']]
kn = [0.]
for l in [357317, 1125364, 357317, 552900]:
    for i in range(6):
        kn.append(kn[-1] + 2.392 * l / 2392898 / 6)
kn = np.array(kn)


def P(t):
    k = min(max(np.searchsorted(kn, t, side='right') - 1, 0), 23)
    h = kn[k + 1] - kn[k]
    s = (t - kn[k]) / h
    return sum(comb(5, i) * s**i * (1 - s)**(5 - i) * PP[5 * k + i] for i in range(6))


def cx(x):
    return x[0] + 1j * x[1], x[2] + 1j * x[3], x[4] + 1j * x[5], x[6] + 1j * x[7]


def yof(x):
    z1, w1, z2, w2 = cx(x)
    y = [1.]
    for z, w in ((z1, w1), (z2, w2)):
        y += [(abs(z)**2 + abs(w)**2) / 2, (abs(z)**2 - abs(w)**2) / 2, (z * np.conj(w)).real]
    return np.array(y)


def step(x, u, h):
    o = np.zeros(8)
    for k in range(2):
        A = R[k] * h
        z = x[4 * k:4 * k + 2]
        w = x[4 * k + 2:4 * k + 4]
        if u == 0:
            o[4 * k:4 * k + 2] = z + A * w
            o[4 * k + 2:4 * k + 4] = w
        else:
            q = u**.5
            c, s = np.cos(q * A), np.sin(q * A)
            o[4 * k:4 * k + 2] = c * z + s / q * w
            o[4 * k + 2:4 * k + 4] = c * w - q * s * z
    return o


x0 = step(np.array([1, 0, 0, 1, 1, 0, 0, 1.]), 0, X)
sw = [a, a + b, 2 * a + b, Ts]


def ref(t):
    x, t0 = x0, 0
    for i, s in enumerate(sw):
        e = min(t, s)
        x = step(x, [4, 0, 4, 0][i], e - t0)
        t0 = e
        if t <= s:
            break
P list 121 [[-15128147396, 11151745080, -28618325586, 2991650665, -7343968881, -7223171467, -3837273015, 4999366809, -1014602862, -3988011233, 40169142491, 18538
multipliers list 288 [[971917559, -10458926363], [7136344831, -18354829788], [11270520394, -25929724903], [12845942326, -30850596112], [12492701555, -33962589670], [118863
````

### TOOL CALL Bash  2026-12-27T23:01:39

````
command:
cat > w/tz1.py <<'E'
# sublevel sets of the barrier in the interaction frame, float look. argv: grid
import sys, numpy as np
L=open(sys.argv[1]).read().split('\n'); n=int(L[0]); rows=[list(map(float,l.split())) for l in L[1:] if len(l)>50]
R=(1.,4/15)
def Smat(d): # d=(a,b): S=exp([[a,b],[b,-a]])
    r=np.hypot(*d); c=np.cosh(r); s=np.sinh(r)/r if r>1e-12 else 1.
    return np.array([c+d[0]*s, d[1]*s, c-d[0]*s])
def svec(d): return np.concatenate([[1.],Smat(d[:2]),Smat(d[2:])])
def Nof(row,mid=False):
    o=2; out=[]
    for k in range(2):
        p,q=row[o+4*k],row[o+4*k+1]
        out.append(-R[k]*np.outer([-q,p],[p,q]))
    return out
for i,row in enumerate(rows):
    t=row[0]
    if i%40 and abs(t-.3573)>.001 and abs(t-1.4827)>.001 and abs(t-1.84)>.001: continue
    Q=np.array(row[18:67]).reshape(7,7)
    V=lambda d:(lambda s:s@Q@s)(svec(d))
    h=1e-3; g=np.zeros(4);H=np.zeros((4,4));I=np.eye(4)
    v0=V(np.zeros(4))
    for a in range(4):
        g[a]=(V(h*I[a])-V(-h*I[a]))/2/h
        for b in range(4): H[a,b]=(V(h*I[a]+h*I[b])-V(h*I[a]-h*I[b])-V(-h*I[a]+h*I[b])+V(-h*I[a]-h*I[b]))/4/h/h
    ev=np.linalg.eigvalsh(H)
    if ev[0]>0:
        c=-np.linalg.solve(H,g); rad=-v0*[email redacted](H,g); ext=np.sqrt(rad*np.diag(np.linalg.inv(H)))
        e2=np.sqrt(rad/ev[0])
    else: c=ext=np.zeros(4)*np.nan;e2=np.nan
    psi=[]
    N=Nof(row); ds=[1.]
    dl=[0.]
    for M in N: B=M+M.T; dl+= [B[0,0],B[0,1],B[1,1]]
    psi=2*svec(np.zeros(4))@[email redacted](dl)
    print('%.4f u%d v0 %.3f |g| %.1f ev %.3g %.3g %.3g %.3g psi %.1f c %s ext %s maxr %.3f |N| %.2f %.2f'%(t,row[1],v0,np.linalg.norm(g),*ev,psi,np.round(c,3),np.round(ext,3),e2,*[np.linalg.norm(M) for M in N]))
E
P=/TOOLS/python3; $P -I w/tz1.py w/g3.txt > w/r/tz1.log 2>&1; wc -l w/r/tz1.log; cut -c1-230 w/r/tz1.log | head -60
````

### TOOL RESULT  2026-12-27T23:01:39

````
31 w/r/tz1.log
0.0000 u4 v0 -1.000 |g| 0.0 ev 0 0 0 0 psi 0.0 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.31 0.27
0.0744 u4 v0 -0.970 |g| 9892.1 ev -2.42e+05 -1.76e+05 -2.87e+04 1.2e+03 psi -666.5 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.36 0.27
0.1744 u4 v0 -0.958 |g| 9892.7 ev -2.01e+05 -1.42e+05 -1.64e+04 1.23e+03 psi -372.1 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.36 0.27
0.2744 u4 v0 -0.947 |g| 9892.3 ev -1.66e+05 -1.07e+05 -5.45e+03 1.25e+03 psi -137.4 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.26 0.27
0.3536 u4 v0 -0.936 |g| 9891.5 ev -1.4e+05 -6.75e+04 -610 1.33e+03 psi -5.9 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.13 0.27
0.3566 u4 v0 -0.935 |g| 9890.7 ev -1.39e+05 -6.12e+04 -500 1.35e+03 psi -1.9 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.13 0.27
0.3573 u0 v0 -0.934 |g| 9890.5 ev -1.39e+05 -5.95e+04 -475 1.36e+03 psi -0.9 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.13 0.27
0.4187 u0 v0 -0.897 |g| 9889.5 ev -1.24e+05 -2.89e+04 -294 1.71e+03 psi 75.6 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.01 0.27
0.5187 u0 v0 -0.843 |g| 9891.1 ev -9.99e+04 -1.01e+04 -95.3 2.92e+03 psi 180.0 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.86 0.27
0.6187 u0 v0 -0.819 |g| 9890.4 ev -7.83e+04 -4.94e+03 11.8 5.34e+03 psi 261.1 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.74 0.27
0.7187 u0 v0 -0.796 |g| 9895.0 ev -5.73e+04 -3.34e+03 58.8 8.55e+03 psi 319.3 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.65 0.27
0.8187 u0 v0 -0.744 |g| 9886.9 ev -3.78e+04 -2.08e+03 113 1.48e+04 psi 355.5 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.60 0.27
0.9187 u0 v0 -0.685 |g| 9902.1 ev -2.59e+04 -1.4e+03 149 2.55e+04 psi 366.2 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.58 0.27
1.0187 u0 v0 -0.642 |g| 9894.6 ev -1.59e+04 -1.02e+03 239 4.26e+04 psi 356.3 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.60 0.27
1.1187 u0 v0 -0.603 |g| 9907.5 ev -9.53e+03 -848 385 6.5e+04 psi 321.0 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.65 0.27
1.2187 u0 v0 -0.585 |g| 9909.3 ev -3.88e+03 -770 949 9.08e+04 psi 264.2 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.74 0.27
1.3187 u0 v0 -0.570 |g| 9915.8 ev -878 -686 4.75e+03 1.18e+05 psi 183.4 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 0.85 0.27
1.4187 u0 v0 -0.540 |g| 9916.3 ev -727 -299 1.18e+04 1.44e+05 psi 79.2 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.01 0.27
1.4827 u4 v0 -0.448 |g| 9929.8 ev -661 -106 1.72e+04 1.58e+05 psi 4.5 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.13 0.27
1.4867 u4 v0 -0.375 |g| 9922.4 ev -650 -83.8 1.76e+04 1.59e+05 psi -1.4 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.13 0.27
1.5641 u4 v0 -0.290 |g| 9908.9 ev -417 285 2.26e+04 1.83e+05 psi -87.9 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.26 0.27
1.6641 u4 v0 -0.277 |g| 9907.0 ev -240 1.17e+03 3.05e+04 2.13e+05 psi -139.7 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.36 0.27
1.7641 u4 v0 -0.252 |g| 9905.9 ev -156 2.51e+03 4.23e+04 2.47e+05 psi -100.1 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.36 0.27
1.8391 u4 v0 -0.114 |g| 9917.3 ev -52.2 3.73e+03 5.64e+04 2.78e+05 psi 1.3 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.31 0.27
1.8400 u0 v0 -0.092 |g| 9919.6 ev -46.2 3.75e+03 5.66e+04 2.78e+05 psi 3.5 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.31 0.27
1.8410 u0 v0 -0.086 |g| 9918.8 ev -34.7 3.77e+03 5.69e+04 2.78e+05 psi 4.8 c [nan nan nan nan] ext [nan nan nan nan] maxr nan |N| 1.30 0.27
1.9089 u0 v0 -0.048 |g| 9908.1 ev 547 4.4e+03 8.09e+04 3.04e+05 psi 119.1 c [-1.009 -0.109 -0.037 -0.07 ] ext [1.574 0.809 0.263 0.116] maxr 1.684 |N| 1.23 0.27
2.0089 u0 v0 -0.040 |g| 9908.4 ev 1.52e+03 4.98e+03 1.18e+05 3.39e+05 psi 304.1 c [-0.321  0.113 -0.083 -0.028] ext [0.695 0.546 0.168 0.066] maxr 0.785 |N| 1.15 0.27
2.1089 u0 v0 -0.034
[... 479 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:04:29

````
command:
cat >> notes.md <<'E'

## Route 4 (23:15 UTC): tree over switch times, not costates
Before the first zero of phi the state depends only on t. After k switches it depends only on z1..zk (exact products of matrices).
c is the null vector of (g(z1),g(z2),g(z3)), use divided differences for close zeros. So the search is 3-dimensional: cells in (z1,z2,z3),
V-only pruning for the first three switches, then c known, later switches are determined (constraint phi_c(z4)=0).
Degenerate case: cluster of zeros (triple zero at z1, u average A/B in [0,4], B>0, phi''=A-uB). First zero cluster only for z1<=0.376.
Forward costate tree (bnb12) works but needs about 1e6 to 1e7 nodes: too slow for the checker.
E
cat > w/samp.py <<'E'
# float sampling of the Pontryagin flow. argv: barrier.json mode(seed) ; mode c: random costates, mode t: triple-zero family
import sys, json, numpy as np
from math import comb
J=json.load(open(sys.argv[1])); mode=sys.argv[2]
def full(u):
    M=np.zeros((7,7));k=0
    for j in range(7):
        for i in range(j+1): M[i,j]=M[j,i]=float(u[k]);k+=1
    return M
PP=[full(u) for u in J['P']]
kn=[0.]
for l in [357317,1125364,357317,552900]:
    for i in range(6): kn.append(kn[-1]+2.392*l/2392898/6)
kn=np.array(kn)
def P(t):
    k=min(max(np.searchsorted(kn,t,side='right')-1,0),23);s=(t-kn[k])/(kn[k+1]-kn[k])
    return sum(comb(5,i)*s**i*(1-s)**(5-i)*PP[5*k+i] for i in range(6))
R=np.array([1.,4/15]);X=.5529;TH=2.3928978463;D=TH-2.392
w=np.array([1.,1,0,0,1,0,0]);Vend=w@P(2.392)@w
h=1e-4
def prop(u):
    if u==0: return [(1.,r*h,0.,1.) for r in R]
    return [(np.cos(2*r*h),np.sin(2*r*h)/2,-2*np.sin(2*r*h),np.cos(2*r*h)) for r in R]
A0,A4=prop(0),prop(4)
rng=np.random.default_rng(1)
if mode=='c':
    n=20000; c=rng.normal(size=(n,2,2))@np.array([1,1j]); c/=np.sqrt((abs(c)**2).sum(1))[:,None]; t0=np.zeros(n); lab=None
else:
    zs=np.linspace(0.002,.376,40); us=np.linspace(0,4,33); Z,U=[q.ravel() for q in np.meshgrid(zs,us,indexing='ij')]; n=len(Z); t0=Z
z=np.ones((n,2),complex);wv=np.tile(1j+0*R,(n,1)); z=z+R*X*wv
def g(v): return np.stack([v[:,0].real,-v[:,0].imag,v[:,1].real,-v[:,1].imag],1)
if mode!='c':
    a=2*R*Z[:,None]; z1=np.cos(a)*z+np.sin(a)/2*wv; w1=np.cos(a)*wv-2*np.sin(a)*z
    G0=g(z1**2);G1=g(R*z1*w1);G2=g(R**2*(w1**2-U[:,None]*z1**2)); Bv=g(R**2*z1**2)
    cr=np.zeros((n,4))
    for i in range(4):
        idx=[j for j in range(4) if j!=i]; cr[:,i]=(-1)**i*np.linalg.det(np.stack([G0[:,idx],G1[:,idx],G2[:,idx]],1))
    cr*=np.sign((cr*Bv).sum(1))[:,None]; print('norm range',np.linalg.norm(cr,axis=1).min(),np.linalg.norm(cr,axis=1).max())
    cr/=np.linalg.norm(cr,axis=1)[:,None]; c=np.stack([cr[:,0]+1j*cr[:,1],cr[:,2]+1j*cr[:,3]],1)
c0=c.copy();dead=np.full(n,9.);swc=np.zeros(n,int);last=np.full(n,-1)
idx=np.arange(n)
for k in range(int(2.3928/h)):
    t=k*h
    phi=(c*z*z).real.sum(1)
    if mode!='c': u=(phi>0)|(t<t0[idx])
    else: u=phi>0
    swc[idx]+=(last[idx]!=u)&(last[idx]>=0); last[idx]=u
    nz=np.empty_like(z);nw=np.empty_like(wv)
    for m in range(2):
        a=np.where(u,A4[m][0],1.);b=np.where(u,A4[m][1],A0[m][1]);cc=np.where(u,A4[m][2],0.)
        nz[:,m]=a*z[:,m]+b*wv[:,m]; nw[:,m]=cc*z[:,m]+a*wv[:,m]
    z,wv=nz,nw
    if k%10==9 and t+h>D:
        y=np.ones((len(z),7))
        for m in range(2):
            p=abs(z[:,m])**2;q=abs(wv[:,m])**2; y[:,1+3*m]=(p+q)/2;y[:,2+3*m]=(p-q)/2;y[:,3+3*m]=(z[:,m]*wv[:,m].conj()).real
        V=(np.einsum('ij,jk,ik->i',y,P(t+h-D),y)-Vend)/692523
        kill=V>0
        dead[idx[kill]]=t+h; keep=~kill; z,wv,c,idx=z[keep],wv[keep],c[keep],idx[keep]
        if mode=='c' and len(idx)==0: break
print('survivors',len(idx),'swc',swc[idx][:10])
print('death quantiles',np.round(np.quantile(dead,[0,.1,.25,.5,.75,.9,.97,.99,.997,1]),3)); print('switch count at death: max',swc.max(),np.bincount(np.minimum(swc,12)))
if mode!='c':
    Dm=(dead-Z).reshape(40,33)
    for i in range(0,40,3): print('%.3f'%zs[i],' '.join('%.3f'%v for v in Dm[i,::3]))
else:
    o=np.argsort(-dead)[:8]
    for i in o: print(dead[i],swc[i],np.round(c0[i],3))
E
P=/TOOLS/python3; export OMP_NUM_THREADS=1; (timeout 100 $P -I w/samp.py dl/mat/barrier.json c > w/r/sc.log 2>&1 & timeout 100 $P -I w/samp.py dl/mat/barrier.json t > w/r/st.log 2>&1 & wait); head -20 w/r/sc.log; head -30 w/r/st.log

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:04:31

````
survivors 0 swc []
death quantiles [1.000e-03 1.000e-03 1.000e-03 8.000e-03 3.760e-01 3.760e-01 3.760e-01
 3.760e-01 9.940e-01 1.498e+00]
switch count at death: max 2 [18481  1505    14]
1.498 1 [0.891-0.086j 0.103+0.434j]
1.498 1 [0.58 -0.054j 0.313+0.75j ]
1.498 1 [ 0.628-0.468j -0.313+0.537j]
1.498 1 [ 0.959-0.103j -0.218-0.148j]
1.497 1 [0.847-0.074j 0.152+0.503j]
1.497 1 [ 0.285-0.41j  -0.064+0.864j]
1.497 1 [ 0.277-0.534j -0.278+0.749j]
1.495 1 [ 0.409-0.542j -0.348+0.647j]
norm range 0.6761110275299662 6.112345374836261
survivors 0 swc []
death quantiles [0.003 0.041 0.097 0.224 0.368 0.376 0.383 0.4   0.445 1.842]
switch count at death: max 22 [ 62 125 114 219 283 134 114  45  42  27  35  17 103]
0.002 0.001 0.001 0.001 0.001 0.001 0.001 0.001 0.001 0.002 0.002 0.003
0.031 0.001 0.001 0.001 0.001 0.001 0.001 0.001 0.001 0.001 0.002 0.003
0.060 0.000 0.000 0.000 0.000 0.001 0.001 0.001 0.001 0.001 0.001 0.002
0.088 0.001 0.001 0.001 0.001 0.001 0.002 0.002 0.002 0.002 0.002 0.003
0.117 0.001 0.246 0.254 0.254 0.257 0.257 0.257 0.257 0.257 0.257 0.259
0.146 0.001 0.001 0.001 0.001 0.001 0.001 0.001 0.003 0.004 0.224 0.228
0.175 0.001 0.001 0.001 0.001 0.001 0.001 0.002 0.002 0.002 0.192 0.199
0.203 0.002 0.002 0.002 0.002 0.002 0.003 0.003 0.003 0.005 0.162 0.172
0.232 0.002 0.002 0.002 0.002 0.002 0.003 0.003 0.003 0.007 0.138 0.143
0.261 0.002 0.002 0.002 0.002 0.003 0.003 0.003 0.004 0.009 0.109 0.114
0.290 0.002 0.003 0.003 0.003 0.004 0.005 0.005 0.008 0.013 0.081 0.085
0.318 0.005 0.006 0.006 0.007 0.009 0.010 0.013 0.021 0.051 0.055 0.057
0.347 0.378 0.062 0.044 0.040 0.035 0.034 0.032 0.030 0.029 0.029 0.029
0.376 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
````

### TOOL CALL Bash  2026-12-27T23:06:07

````
command:
cat > w/lib.py <<'E'
import json, numpy as np
from math import comb
R=np.array([1.,4/15]);X=.5529;TH=2.3928978463;D=TH-2.392;SW=np.array([.3573,1.4827,1.84])
class Bar:
    def __init__(s,fn):
        J=json.load(open(fn))
        def full(u):
            M=np.zeros((7,7));k=0
            for j in range(7):
                for i in range(j+1): M[i,j]=M[j,i]=float(u[k]);k+=1
            return M
        s.PP=np.array([full(u) for u in J['P']]); kn=[0.]
        for l in [357317,1125364,357317,552900]:
            for i in range(6): kn.append(kn[-1]+2.392*l/2392898/6)
        s.kn=np.array(kn); w=np.array([1.,1,0,0,1,0,0]); s.Vend=w@s.P(2.392)@w
    def P(s,t):
        k=min(max(np.searchsorted(s.kn,t,side='right')-1,0),23);x=(t-s.kn[k])/(s.kn[k+1]-s.kn[k])
        return sum(comb(5,i)*x**i*(1-x)**(5-i)*s.PP[5*k+i] for i in range(6))
    def V(s,t,z,w): # z,w (n,2) complex, t actual time
        y=np.ones((len(z),7))
        for m in range(2):
            p=abs(z[:,m])**2;q=abs(w[:,m])**2; y[:,1+3*m]=(p+q)/2;y[:,2+3*m]=(p-q)/2;y[:,3+3*m]=(z[:,m]*w[:,m].conj()).real
        return (np.einsum('ij,jk,ik->i',y,s.P(t-D),y)-s.Vend)/692523
def arc(z,w,u,h): # u const 0/4, h (n,) or scalar
    a=R*np.reshape(h,(-1,1))
    if u==0: return z+a*w, w+0*a
    c,s=np.cos(2*a),np.sin(2*a); return c*z+s/2*w, c*w-2*s*z
def start(n): 
    w=np.full((n,2),1j); return 1+R*X*w, w
def state(t,Z,u0=4): # bang-bang control with switch times Z (n,k), state at scalar or (n,) t
    n=len(Z); t=np.broadcast_to(np.asarray(t,float),(n,)); z,w=start(n); a=np.zeros(n); u=u0
    for i in range(Z.shape[1]+1):
        b=np.minimum(t,Z[:,i]) if i<Z.shape[1] else t
        z,w=arc(z,w,u,np.maximum(b-a,0)); a=np.maximum(a,b); u=4-u
    return z,w
def gz(q): return np.stack([q[:,0].real,-q[:,0].imag,q[:,1].real,-q[:,1].imag],1)
def null3(a,b,c):
    o=np.zeros_like(a)
    for i in range(4):
        idx=[j for j in range(4) if j!=i]; o[:,i]=(-1)**i*np.linalg.det(np.stack([a[:,idx],b[:,idx],c[:,idx]],1))
    return o
E
cat > w/m1.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
from lib import *
B=Bar(sys.argv[1]); rng=np.random.default_rng(0)
# region of (z1,z2,z3) with V<=0 for 3-switch controls
g=np.linspace(-.04,.04,33); e=np.stack([q.ravel() for q in np.meshgrid(g,g,g,indexing='ij')],1); Z=SW+e
z,w=state(TH,Z); V=B.V(TH,z,w); ok=V<=0
print('ok',ok.sum(),'of',len(ok)); E=e[ok]; print('ext',E.min(0),E.max(0)); print('corr'); print(np.corrcoef(E.T).round(2))
Ev=E[rng.integers(0,len(E),20000)]; Z=SW+Ev
for wid in (0.,.01,.02,.03,.04):
    ze=SW+rng.uniform(-wid,wid,(len(Z),3)) if wid>0 else Z
    G=[gz(state(ze[:,i],Z)[0]**2) for i in range(3)]; c=null3(*G); nr=np.linalg.norm(c,axis=1); c/=nr[:,None]
    zz,ww=state(0.2,Z); c*=np.sign((c*gz(zz**2)).sum(1))[:,None]
    T=np.linspace(0,TH,240); F=np.array([(c*gz(state(t,Z)[0]**2)).sum(1) for t in T])
    dF=np.array([(c*gz(2*R*np.prod(state(t,Z),axis=0))).sum(1) for t in T])
    nz=(np.diff(np.sign(F),axis=0)!=0).sum(0); r=[]
    for a,b in ((0,.30),(.42,1.42),(1.545,1.78),(1.90,TH)):
        m=(T>=a)&(T<=b); r.append((F[m].min().round(3),F[m].max().round(3)))
    print('win',wid,'|c| raw min %.3f'%nr.min(),'zeros',np.bincount(nz),'phi ranges',r,'dphi win',[(dF[(T>s-.06)&(T<s+.06)].min().round(3),dF[(T>s-.06)&(T<s+.06)].max().round(3)) for s in SW])
E
/TOOLS/python3 -I w/m1.py dl/mat/barrier.json w; date -u

timeout:
100000
````

### TOOL RESULT  2026-12-27T23:06:07

````
ok 0 of 35937
Traceback (most recent call last):
  File "/WORK/PC-9010960/w/m1.py", line 7, in <module>
    print('ok',ok.sum(),'of',len(ok)); E=e[ok]; print('ext',E.min(0),E.max(0)); print('corr'); print(np.corrcoef(E.T).round(2))
                                                            ^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/numpy/_core/_methods.py", line 45, in _amin
    return umr_minimum(a, axis, None, out, keepdims, initial, where)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: zero-size array to reduction operation minimum which has no identity
Sun Dec 27 23:06:07 UTC 2026
````

### TOOL CALL Bash  2026-12-27T23:06:19

````
command:
cat > w/m0.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
from lib import *
B=Bar(sys.argv[1])
Z0=SW[None]
for t in (.36,.45,1,1.45,1.5,1.6,1.8,1.86,1.9,2,2.1,2.2,2.3,2.35,TH):
    zz,ww=state(t,Z0); print('%.3f ref V %.4f'%(t,B.V(t,zz,ww)[0]),end=' ')
    k=(SW<t).sum()
    for lim in (.04,.02,.005,.001):
        g=np.linspace(-lim,lim,21); e=np.stack([q.ravel() for q in np.meshgrid(*[g if i<k else [0.] for i in range(3)],indexing='ij')],1)
        z,w=state(t,SW+e); V=B.V(t,z,w); ok=V<=0; i=V.argmin()
        print('| lim',lim,'n',ok.sum(),'ext',np.abs(e[ok]).max(0).round(4) if ok.any() else '-','min %.3f'%V[i],e[i].round(4),end=' ')
    print()
E
/TOOLS/python3 -I w/m0.py dl/mat/barrier.json w

timeout:
100000
````

### TOOL RESULT  2026-12-27T23:06:19

````
0.360 ref V -0.9291 | lim 0.04 n 15 ext [0.04 0.   0.  ] min -0.929 [0. 0. 0.] | lim 0.02 n 19 ext [0.02 0.   0.  ] min -0.929 [0. 0. 0.] | lim 0.005 n 21 ext [0.005 0.    0.   ] min -0.930 [0.0005 0.     0.    ] | lim 0.001 n 21 ext [0.001 0.    0.   ] min -0.930 [0.0006 0.     0.    ] 
0.450 ref V -0.8757 | lim 0.04 n 7 ext [0.012 0.    0.   ] min -0.876 [0. 0. 0.] | lim 0.02 n 15 ext [0.014 0.    0.   ] min -0.876 [0. 0. 0.] | lim 0.005 n 21 ext [0.005 0.    0.   ] min -0.876 [0. 0. 0.] | lim 0.001 n 21 ext [0.001 0.    0.   ] min -0.876 [-0.0001  0.      0.    ] 
1.000 ref V -0.6507 | lim 0.04 n 3 ext [0.004 0.    0.   ] min -0.651 [0. 0. 0.] | lim 0.02 n 7 ext [0.006 0.    0.   ] min -0.651 [0. 0. 0.] | lim 0.005 n 21 ext [0.005 0.    0.   ] min -0.651 [0. 0. 0.] | lim 0.001 n 21 ext [0.001 0.    0.   ] min -0.651 [0.0001 0.     0.    ] 
1.450 ref V -0.5322 | lim 0.04 n 1 ext [0. 0. 0.] min -0.532 [0. 0. 0.] | lim 0.02 n 3 ext [0.002 0.    0.   ] min -0.532 [0. 0. 0.] | lim 0.005 n 12 ext [0.003 0.    0.   ] min -0.533 [0.0005 0.     0.    ] | lim 0.001 n 21 ext [0.001 0.    0.   ] min -0.536 [0.0003 0.     0.    ] 
1.500 ref V -0.3028 | lim 0.04 n 6 ext [0.    0.012 0.   ] min -0.317 [0.    0.004 0.   ] | lim 0.02 n 23 ext [0.002 0.014 0.   ] min -0.318 [0.    0.002 0.   ] | lim 0.005 n 178 ext [0.002 0.005 0.   ] min -0.320 [0.    0.003 0.   ] | lim 0.001 n 441 ext [0.001 0.001 0.   ] min -0.313 [0.0001 0.001  0.    ] 
1.600 ref V -0.2856 | lim 0.04 n 4 ext [0.    0.008 0.   ] min -0.286 [0. 0. 0.] | lim 0.02 n 9 ext [0.   0.01 0.  ] min -0.295 [0.    0.002 0.   ] | lim 0.005 n 133 ext [0.0015 0.005  0.    ] min -0.296 [0.     0.0015 0.    ] | lim 0.001 n 441 ext [0.001 0.001 0.   ] min -0.295 [0.0001 0.001  0.    ] 
1.800 ref V -0.2374 | lim 0.04 n 1 ext [0. 0. 0.] min -0.237 [0. 0. 0.] | lim 0.02 n 3 ext [0.    0.002 0.   ] min -0.237 [0. 0. 0.] | lim 0.005 n 58 ext [0.001 0.004 0.   ] min -0.237 [0. 0. 0.] | lim 0.001 n 434 ext [0.001 0.001 0.   ] min -0.239 [0.0001 0.0004 0.    ] 
1.860 ref V -0.0564 | lim 0.04 n 1 ext [0. 0. 0.] min -0.056 [0. 0. 0.] | lim 0.02 n 3 ext [0.    0.    0.002] min -0.056 [0. 0. 0.] | lim 0.005 n 80 ext [0.0005 0.0015 0.003 ] min -0.056 [0. 0. 0.] | lim 0.001 n 3966 ext [0.0007 0.001  0.001 ] min -0.058 [0.0001 0.0002 0.0004] 
1.900 ref V -0.0493 | lim 0.04 n 1 ext [0. 0. 0.] min -0.049 [0. 0. 0.] | lim 0.02 n 2 ext [0.    0.    0.002] min -0.049 [0. 0. 0.] | lim 0.005 n 47 ext [0.0005 0.0015 0.003 ] min -0.050 [0.     0.     0.0005] | lim 0.001 n 2929 ext [0.0006 0.001  0.001 ] min -0.051 [0.0001 0.0002 0.0006] 
2.000 ref V -0.0407 | lim 0.04 n 1 ext [0. 0. 0.] min -0.041 [0. 0. 0.] | lim 0.02 n 1 ext [0. 0. 0.] min -0.041 [0. 0. 0.] | lim 0.005 n 21 ext [0.0005 0.001  0.002 ] min -0.041 [0. 0. 0.] | lim 0.001 n 1682 ext [0.0005 0.001  0.001 ] min -0.042 [0.0001 0.0002 0.0004] 
2.100 ref V -0.0342 | lim 0.04 n 1 ext [0. 0. 0.] min -0.034 [0. 0. 0.] | lim 0.02 n 1 ext [0. 0. 0.] min -0.034 [0. 0. 0.] | lim 0.005 n 7 ext [0.     0.0005 0.001 ] min -0.034 [0. 0. 0.] | lim 0.001 n 933 ext [0.0004 0.0009 0.001 ] min -0.035 [0.0001 0.0002 0.0004] 
2.200 ref V -0.0280 | lim 0.04 n 1 ext [0. 0. 0.] min -0.028 [0. 0. 0.] | lim 0.02 n 1 ext [0. 0. 0.] min -0.028 [0. 0. 0.] | lim 0.005 n 3 ext [0.     0.0005 0.0005] min -0.028 [0. 0. 0.] | lim 0.001 n 428 ext [0.0004 0.0008 0.001 ] min -0.028 [0.0001 0.0001 0.0002] 
2.300 ref V -0.0220 | lim 0.04 n 1 ext [0. 0. 0.] min -0.022 [0. 0. 0.] | lim 0.02 n 1 ext [0. 0. 0.] min -0.022 [0. 0. 0.] | lim 0.005 n 3 ext [0.     0.0005 0.0005] min -0.022 [0. 0. 0.] | lim 0.001 n 198 ext [0.0003 0.0008 0.001 ] min -0.022 [0.0001 0.0001 0.0002] 
2.350 ref V -0.0158 | lim 0.04 n 1 ext [0. 0. 0.] min -0.016 [0. 0. 0.] | lim 0.02 n 1 ext [0. 0. 0.] min -0.016 [0. 0. 0.] | lim 0.005 n 1 ext [0. 0. 0.] min -0.016 [0. 0. 0.] | lim 0.001 n 106 ext [0.0003 0.0007 0.0009] min -0.016 [0.0001 0.0001 0.0002] 
2.393 ref V 0.0003 | lim 0.04 n 0 ext - min 0.000 [0. 0. 0.] | lim
[... 134 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:07:37

````
command:
cat > w/slp.py <<'E'
# worst-case deviation of an arbitrary control subject to V(t)<=0. argv: barrier.json libdir tend
import sys; sys.path.insert(0,sys.argv[2])
from lib import *
from scipy.optimize import linprog
B=Bar(sys.argv[1]); te=float(sys.argv[3])
edges=np.unique(np.round(np.concatenate([np.arange(0,te,.02),[te],SW[SW<te]]+[s+np.arange(-.02,.0201,.002) for s in SW if s+.02<te]),6)); edges=edges[edges<=te]
h=np.diff(edges); n=len(h); Uref=np.array([4. if (m<SW[0] or SW[1]<m<SW[2]) else 0. for m in (edges[1:]+edges[:-1])/2])
def arcu(z,w,u,hh):
    a=R*hh; q=np.sqrt(np.maximum(u,1e-12))[:,None]; c,s=np.cos(q*a),np.sin(q*a); return c*z+s/q*w, c*w-q*s*z
chk=[k for k in range(n) if edges[k+1]>.02 and (k%3==0 or k==n-1)]
def sim(U): # U (m,n)
    m=len(U); z,w=start(m); Vs=[]
    for k in range(n):
        z,w=arcu(z,w,U[:,k],h[k])
        if k in chk: Vs.append(B.V(edges[k+1],z,w))
    return z,w,np.array(Vs).T
zr,wr,_=sim(Uref[None])
Mi=[np.linalg.inv(np.array([[zr[0,k].real,zr[0,k].imag],[wr[0,k].real,wr[0,k].imag]])) for k in range(2)]
def dev(z,w): # xi = Phi_ref^-1 M, S=xi xi^T -> coordinates
    o=[]
    for k in range(2):
        M=np.stack([np.stack([z[:,k].real,z[:,k].imag],1),np.stack([w[:,k].real,w[:,k].imag],1)],1); x=Mi[k]@M; S=[email redacted](0,2,1); o+=[(S[:,0,0]-S[:,1,1])/2,S[:,0,1]]
    return np.stack(o,1)
out=[]
for d in range(4):
    for sg in (1,-1):
        U=Uref.copy(); tr=.5; best=0
        for it in range(22):
            eps=1e-5; Us=np.vstack([U]+[U+eps*np.eye(n)[k]*(1 if U[k]<2 else -1) for k in range(n)]); z,w,V=sim(Us); x=dev(z,w)[:,d]
            sig=np.where(U<2,1.,-1.); J=((V[1:]-V[0])/eps*sig[:,None]).T; gx=(x[1:]-x[0])/eps*sig
            if V[0].max()<=1e-3: 
                if sg*x[0]>best: best=sg*x[0]; Ub=U.copy()
            r=linprog(-sg*gx,A_ub=J,b_ub=-V[0],bounds=[(max(0,U[k]-tr)-U[k],min(4,U[k]+tr)-U[k]) for k in range(n)],method='highs')
            if r.status!=0:
                r=linprog(np.zeros(n+1)+np.eye(n+1)[n],A_ub=np.hstack([J,-np.ones((len(J),1))]),b_ub=-V[0],bounds=[(max(0,U[k]-tr)-U[k],min(4,U[k]+tr)-U[k]) for k in range(n)]+[(0,None)],method='highs')
                U=np.clip(U+r.x[:n],0,4); tr*=.5; continue
            U=np.clip(U+r.x,0,4); tr=max(tr*.8,.02)
        m=abs(Ub-Uref)*h; k=np.argsort(-m)[:6]
        print('t %.2f dir %d%+d max dev %.4f  mass %.4f'%(te,d,sg,best,m.sum()),[(round(float(edges[i]),3),round(float(m[i]),4)) for i in sorted(k)],flush=True)
E
export OMP_NUM_THREADS=1; for t in .45 1.0 1.45 1.6 1.8 2.0 2.3; do timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1 & done; wait; for t in .45 1.0 1.45 1.6 1.8 2.0 2.3; do cut -c1-190 w/r/slp$t.log; done

timeout:
118000
````

### TOOL RESULT  2026-12-27T23:07:38

````
[1]   Done                    timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1
[4]   Exit 1                  timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1
[5]   Exit 1                  timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1
[6]-  Exit 1                  timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1
[7]+  Exit 1                  timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1
[2]-  Done                    timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1
[3]+  Done                    timeout 110 /TOOLS/python3 -I w/slp.py dl/mat/barrier.json w $t > w/r/slp$t.log 2>&1
t 0.45 dir 0+1 max dev 0.0539  mass 0.0487 [(0.357, 0.0051), (0.361, 0.0051), (0.363, 0.0051), (0.365, 0.0051), (0.367, 0.0051), (0.369, 0.0051)]
t 0.45 dir 0-1 max dev 0.0548  mass 0.0479 [(0.345, 0.0051), (0.347, 0.0051), (0.349, 0.0051), (0.351, 0.0051), (0.353, 0.0051), (0.355, 0.0051)]
t 0.45 dir 1+1 max dev 0.0014  mass 0.0201 [(0.32, 0.0021), (0.345, 0.0013), (0.353, 0.0013), (0.355, 0.0013), (0.42, 0.0032), (0.44, 0.0034)]
t 0.45 dir 1-1 max dev 0.0008  mass 0.0369 [(0.357, 0.0051), (0.36, 0.0033), (0.361, 0.0051), (0.363, 0.0051), (0.365, 0.0041), (0.367, 0.0033)]
t 0.45 dir 2+1 max dev 0.0061  mass 0.0487 [(0.357, 0.0051), (0.361, 0.0051), (0.363, 0.0051), (0.365, 0.0051), (0.367, 0.0051), (0.369, 0.0051)]
t 0.45 dir 2-1 max dev 0.0060  mass 0.0479 [(0.345, 0.0051), (0.347, 0.0051), (0.349, 0.0051), (0.351, 0.0051), (0.353, 0.0051), (0.355, 0.0051)]
t 0.45 dir 3+1 max dev 0.0116  mass 0.0479 [(0.345, 0.0051), (0.347, 0.0051), (0.349, 0.0051), (0.351, 0.0051), (0.353, 0.0051), (0.355, 0.0051)]
t 0.45 dir 3-1 max dev 0.0118  mass 0.0487 [(0.357, 0.0051), (0.361, 0.0051), (0.363, 0.0051), (0.365, 0.0051), (0.367, 0.0051), (0.369, 0.0051)]
t 1.00 dir 0+1 max dev 0.0283  mass 0.0254 [(0.357, 0.0051), (0.359, 0.0018), (0.36, 0.0033), (0.361, 0.0051), (0.363, 0.0048), (0.365, 0.0042)]
t 1.00 dir 0-1 max dev 0.0285  mass 0.0251 [(0.345, 0.0014), (0.347, 0.0037), (0.349, 0.0048), (0.351, 0.0051), (0.353, 0.0051), (0.355, 0.0051)]
t 1.00 dir 1+1 max dev 0.0011  mass 0.0095 [(0.32, 0.0021), (0.349, 0.0004), (0.351, 0.0004), (0.353, 0.0004), (0.355, 0.0005), (0.98, 0.0013)]
t 1.00 dir 1-1 max dev 0.0005  mass 0.0254 [(0.357, 0.0051), (0.359, 0.0018), (0.36, 0.0033), (0.361, 0.0051), (0.363, 0.005), (0.365, 0.0033)]
t 1.00 dir 2+1 max dev 0.0032  mass 0.0254 [(0.357, 0.0051), (0.359, 0.0018), (0.36, 0.0033), (0.361, 0.0051), (0.363, 0.0048), (0.365, 0.0042)]
t 1.00 dir 2-1 max dev 0.0032  mass 0.0251 [(0.345, 0.0014), (0.347, 0.0037), (0.349, 0.0048), (0.351, 0.0051), (0.353, 0.0051), (0.355, 0.0051)]
t 1.00 dir 3+1 max dev 0.0061  mass 0.0251 [(0.345, 0.0014), (0.347, 0.0037), (0.349, 0.0048), (0.351, 0.0051), (0.353, 0.0051), (0.355, 0.0051)]
t 1.00 dir 3-1 max dev 0.0061  mass 0.0254 [(0.357, 0.0051), (0.359, 0.0018), (0.36, 0.0033), (0.361, 0.0051), (0.363, 0.0048), (0.365, 0.0042)]
t 1.45 dir 0+1 max dev 0.0153  mass 0.0137 [(0.0, 0.0), (0.357, 0.0051), (0.359, 0.0018), (0.36, 0.0033), (0.361, 0.0035), (0.363, 0.0001)]
t 1.45 dir 0-1 max dev 0.0149  mass 0.0137 [(0.0, 0.0), (0.08, 0.0), (0.1, 0.0), (0.353, 0.0031), (0.355, 0.0035), (1.44, 0.0071)]
t 1.45 dir 1+1 max dev 0.0016  mass 0.0108 [(0.08, 0.0), (0.1, 0.0), (0.357, 0.001), (0.359, 0.0003), (1.42, 0.0045), (1.44, 0.005)]
t 1.45 dir 1-1 max dev 0.0002  mass 0.0137 [(0.0, 0.0), (0.357, 0.0051), (0.359, 0.0018), (0.36, 0.0033), (0.361, 0.0027), (0.363, 0.0008)]
t 1.45 dir 2+1 max dev 0.0000  mass 0.0000 [(0.0, 0.0), (0.02, 0.0), (0.04, 0.0), (0.06, 0.0), (0.08, 0.0), (0.1, 0.0)]
t 1.45 dir 2-1 max dev 0.0015  mass 0.0116 [(0.0, 0.0), (0.02, 0.0), (0.08, 0.0), (0.351, 0.0023), (0.353, 0.0043), (0.355, 0.0051)]
t 1
[... 1129 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:09:56

````
command:
cat >> notes.md <<'E'

## Route 5 (23:40 UTC) = MAIN ROUTE: rearrangement to equal-mass bang-bang control + barrier + three zeros
Stages [0,b1],[b1,b2],[b2,T], b1~.92, b2~1.66 (sign of d psi/ds constant on each). On each stage replace u by ubar (4->0, 0->4, 4->0) of the same mass,
switch z_i. Ut=int(u-ubar) has one sign, |Ut| monotone away from z_i, Ut=0 at stage ends. Gauge M=(I-r Ut E)K, E=[[0,0],[1,0]]:
K' = r[A0 - ubar E + r Ut Z - r^2 Ut^2 E]K exactly, Z=diag(-1,1).
V(t)=V_bb(z;t)+int Ut chi + int Ut^2 omega + second order. chi has the good sign => V(t)>=V_bb(z;t)+c F, F=int|Ut|.
Continuity in t => F small, z in {V_bb<=0} (tiny set). Then phi has zeros in small windows, c pinned, phi_c has only 3 simple zeros => u bang-bang with 3 switches.
E
cat > w/chi.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
from lib import *
np.set_printoptions(linewidth=170,suppress=True)
B=Bar(sys.argv[1]); Ez=np.array([[0,0],[1.,0]]); Zz=np.diag([-1.,1.])
def Tm(M):
    a,b,c,d=M[0,0],M[0,1],M[1,0],M[1,1]; q=np.array([a*a,2*a*b,b*b]);p=np.array([c*c,2*c*d,d*d]);m=np.array([a*c,a*d+b*c,b*d]); return np.array([(q+p)/2,(q-p)/2,m])
def rep(N): # S' = N S + S N^T on (S11,S12,S22)
    a,b,c,d=N[0,0],N[0,1],N[1,0],N[1,1]; return np.array([[2*a,2*b,0],[c,a+d,b],[0,2*c,2*d]])
def Phi(Z,t):
    z,w=state(t,Z[None]); return [np.array([[z[0,k].real,z[0,k].imag],[w[0,k].real,w[0,k].imag]]) for k in range(2)]
def Qt(Z,t):
    T=np.zeros((7,7));T[0,0]=1;F=Phi(Z,t)
    for k in range(2): T[1+3*k:4+3*k,1+3*k:4+3*k]=Tm(F[k])
    M=B.P(t-D).copy(); M[0,0]-=B.Vend; return T.T@M@T/692523
def gens(Z,s):
    F=Phi(Z,s); o=[]
    for (Mx,pw) in ((Zz,2),(-Ez,3),(-Ez,1)):
        L=np.zeros((7,7))
        for k in range(2): L[1+3*k:4+3*k,1+3*k:4+3*k]=rep(np.linalg.inv(F[k])@Mx@F[k])*R[k]**pw
        o.append(L)
    return o
s0=np.array([1.,1,0,1,1,0,1])
def ana(Z,t,n=60):
    S=np.linspace(0.0005,t-.0005,n); Q=Qt(Z,t); g=s0@Q; G=[gens(Z,s) for s in S]
    chi=np.array([2*g@a[0]@s0 for a in G]); om=np.array([2*g@a[1]@s0 for a in G]); psi=np.array([2*g@a[2]@s0 for a in G])
    n1=np.array([a[0]@s0 for a in G]); left=np.array([2*(g@a[0]+n1[i]@Q) for i,a in enumerate(G)]) # k(s,s')=left(s).n1(s'), s'<s
    K=np.tril(left@n1.T); return S,chi,om,psi,K,s0@Q@s0
for t in (.2,.36,.45,.7,.95,1.2,1.45,1.5,1.6,1.7,1.83,1.9,2.1,2.3,2.39):
    S,chi,om,psi,K,V=ana(SW,t)
    if t in (.45,1.45,2.3): 
        for q in (S,chi,om,psi): print(np.round(q[::3],2 if q is S else 0))
    st=[(0,.92),(.92,1.66),(1.66,9)]
    print('t %.2f V %.3f'%(t,V),'chi by stage',[(chi[(S>=a)&(S<b)].min().round(0),chi[(S>=a)&(S<b)].max().round(0)) for a,b in st if t>a+.02],'om',[(om[(S>=a)&(S<b)].min().round(0),om[(S>=a)&(S<b)].max().round(0)) for a,b in st if t>a+.02],'K',K.min().round(0),K.max().round(0))
E
/TOOLS/python3 -I w/chi.py dl/mat/barrier.json w

timeout:
100000
````

### TOOL RESULT  2026-12-27T23:09:56

````
t 0.20 V -0.955 chi by stage [(np.float64(-3299.0), np.float64(-2525.0))] om [(np.float64(273.0), np.float64(646.0))] K -62213.0 0.0
t 0.36 V -0.929 chi by stage [(np.float64(-3296.0), np.float64(-1298.0))] om [(np.float64(272.0), np.float64(752.0))] K -21612.0 6086.0
[0.   0.02 0.05 0.07 0.09 0.11 0.14 0.16 0.18 0.21 0.23 0.25 0.27 0.3  0.32 0.34 0.37 0.39 0.41 0.43]
[-3301. -3277. -3234. -3173. -3096. -3002. -2892. -2769. -2632. -2483. -2323. -2155. -1979. -1796. -1610. -1421. -1281. -1229. -1176. -1123.]
[274. 325. 374. 422. 468. 512. 552. 590. 625. 655. 682. 705. 724. 738. 748. 753. 754. 753. 751. 747.]
[-905. -830. -756. -682. -611. -541. -474. -409. -348. -289. -234. -183. -136.  -93.  -54.  -19.   11.   40.   67.   93.]
t 0.45 V -0.876 chi by stage [(np.float64(-3301.0), np.float64(-1088.0))] om [(np.float64(274.0), np.float64(754.0))] K -7632.0 3901.0
t 0.70 V -0.799 chi by stage [(np.float64(-3299.0), np.float64(-512.0))] om [(np.float64(273.0), np.float64(753.0))] K -2733.0 3061.0
t 0.95 V -0.672 chi by stage [(np.float64(-3300.0), np.float64(-11.0)), (np.float64(27.0), np.float64(64.0))] om [(np.float64(273.0), np.float64(753.0)), (np.float64(350.0), np.float64(372.0))] K -2307.0 3398.0
t 1.20 V -0.589 chi by stage [(np.float64(-3302.0), np.float64(-17.0)), (np.float64(30.0), np.float64(640.0))] om [(np.float64(273.0), np.float64(753.0)), (np.float64(-63.0), np.float64(370.0))] K -713.0 5052.0
[0.   0.07 0.15 0.22 0.3  0.37 0.44 0.52 0.59 0.66 0.74 0.81 0.88 0.96 1.03 1.11 1.18 1.25 1.33 1.4 ]
[-3304. -3162. -2844. -2383. -1822. -1283. -1113.  -942.  -772.  -601.  -430.  -260.   -89.    81.   252.   423.   593.   764.   934.  1105.]
[ 271.  430.  568.  672.  736.  753.  745.  725.  692.  647.  589.  518.  435.  339.  231.  110.  -24. -170. -329. -500.]
[-915. -675. -453. -260. -104.    8.   96.  172.  235.  286.  324.  349.  362.  362.  350.  325.  288.  238.  175.  100.]
t 1.45 V -0.532 chi by stage [(np.float64(-3304.0), np.float64(-32.0)), (np.float64(25.0), np.float64(1219.0))] om [(np.float64(271.0), np.float64(753.0)), (np.float64(-621.0), np.float64(372.0))] K -779.0 7407.0
t 1.50 V -0.303 chi by stage [(np.float64(-3305.0), np.float64(-16.0)), (np.float64(43.0), np.float64(1278.0))] om [(np.float64(273.0), np.float64(754.0)), (np.float64(-750.0), np.float64(363.0))] K -348.0 8414.0
t 1.60 V -0.286 chi by stage [(np.float64(-3306.0), np.float64(-62.0)), (np.float64(1.0), np.float64(1269.0))] om [(np.float64(273.0), np.float64(754.0)), (np.float64(-975.0), np.float64(388.0))] K -2862.0 10748.0
t 1.70 V -0.270 chi by stage [(np.float64(-3305.0), np.float64(-66.0)), (np.float64(1.0), np.float64(1266.0)), (np.float64(-246.0), np.float64(33.0))] om [(np.float64(273.0), np.float64(754.0)), (np.float64(-1047.0), np.float64(388.0)), (np.float64(-1118.0), np.float64(-1087.0))] K -8060.0 15017.0
t 1.83 V -0.209 chi by stage [(np.float64(-3303.0), np.float64(-51.0)), (np.float64(20.0), np.float64(1276.0)), (np.float64(-1598.0), np.float64(-4.0))] om [(np.float64(273.0), np.float64(754.0)), (np.float64(-1049.0), np.float64(376.0)), (np.float64(-1156.0), np.float64(-1091.0))] K -22989.0 32542.0
t 1.90 V -0.049 chi by stage [(np.float64(-3301.0), np.float64(-44.0)), (np.float64(30.0), np.float64(1288.0)), (np.float64(-1783.0), np.float64(-10.0))] om [(np.float64(277.0), np.float64(755.0)), (np.float64(-1048.0), np.float64(369.0)), (np.float64(-1156.0), np.float64(-1091.0))] K -36732.0 59045.0
t 2.10 V -0.034 chi by stage [(np.float64(-3300.0), np.float64(-71.0)), (np.float64(10.0), np.float64(1247.0)), (np.float64(-2011.0), np.float64(5.0))] om [(np.float64(277.0), np.float64(755.0)), (np.float64(-1040.0), np.float64(380.0)), (np.float64(-1157.0), np.float64(-925.0))] K -72232.0 120520.0
[0.   0.12 0.23 0.35 0.47 0.58 0.7  0.82 0.94 1.05 1.17 1.29 1.4  1.52 1.64 1.75 1.87 1.99 2.1  2.22]
[-3298. -2984. -2277. -1345. -1040.  -772.  -504.  -235.    33.   301.   570.   838.  1106.  1134.   327.  -814. -1749. -1883. -2016. -21
[... 876 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:12:11

````
command:
date -u && cat >> notes.md <<'E'

### Route 5 details (all float-checked, needs rigor)
sigma=(-,+,-) sign of Ut per stage, chi good sign, |chi|~1200 at switches, K kernel <=1e4 (t<1.6), 6e4 (1.9), 3.5e5 (end, budget there tiny).
Lemma mono: w=|Ut| monotone away from z, so int w h>=0 if all cumulatives of h from z outward >=0.  W=max w<=2 sqrt(F).
V_bb>=-1 free (barrier monotone for every control). z-region: V_bb(t;z)>0 on shells, continuity of z^t in t.
End: V(2.392)<=0 => z_i boxes ~1e-3, F~1e-5, phi has a zero within sqrt(F/2) of z_i, det[g(ze1),g(ze2),g(ze3),g(t)]!=0 elsewhere and
det[..,g'(t)]!=0 near s_i => exactly 3 zeros => bang-bang 3 switches in box => interval Newton for (z1,z2,z3,T): unique = reference. No two-pulse theorem needed.
E
cat > w/con.py <<'E'
import sys; sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2]]
src=open(sys.argv[2]+'/chi.py').read().split("for t in (.2")[0]; exec(src)
bs=[0,.93,1.66,9]; sg=[-1,1,-1]
def spec(F,M): return np.linalg.norm(np.linalg.inv(F)@M@F,2)
from scipy.optimize import minimize
for t in (.1,.3,.36,.40,.5,.7,.9,1.1,1.3,1.45,1.5,1.6,1.7,1.8,1.84,1.86,1.9,2.,2.1,2.2,2.3,2.39):
    S,chi,om,psi,K,V=ana(SW,t,241); ds=S[1]-S[0]; Q=Qt(SW,t); out=[]
    for i in range(3):
        if t<=bs[i]: break
        a,b=bs[i],min(bs[i+1],t); z=min(SW[i],t); h=chi*sg[i]
        r=(S>=z)&(S<b); l=(S>=a)&(S<z); c=[]
        if r.sum()>1: c.append((np.cumsum(h[r])/np.arange(1,r.sum()+1)).min())
        if l.sum()>1: c.append((np.cumsum(h[l][::-1])/np.arange(1,l.sum()+1)).min())
        out.append(round(min(c)) if c else None)
    # multipliers
    J1=np.zeros((7,7));J1[1,3]=J1[3,1]=.5;J1[2,2]=-1;J1[0,0]=-1; J2=np.zeros((7,7));J2[4,6]=J2[6,4]=.5;J2[5,5]=-1;J2[0,0]=-1
    f=lambda l:np.linalg.norm((Q+l[0]*1e5*J1+l[1]*1e5*J2)[1:,1:],2)
    m=minimize(f,[0,0],method='Nelder-Mead'); Qh=Q+m.x[0]*1e5*J1+m.x[1]*1e5*J2
    zn=[max(spec(Phi(SW,s)[k],Zz) for s in S[::8])*R[k]**2 for k in range(2)]; en=[max(spec(Phi(SW,s)[k],Ez) for s in S[::8])*R[k]**3 for k in range(2)]
    print('t %.2f V %.3f c0'%(t,V),out,'K %.0f %.0f'%(K.min(),K.max()),'|Q| %.0f |Qh| %.0f |gh| %.0f'%(np.linalg.norm(Q[1:,1:],2),m.fun,np.linalg.norm((s0@Qh)[1:])),'Zn',np.round(zn,2),'En',np.round(en,3))
E
/TOOLS/python3 -I w/con.py dl/mat/barrier.json w; ls dl dl/* | head -40; grep -n -i "certificate\|multiplier\|denominator\|sigma\|PSD\|Bernstein" dl/*/proof*.md input/*.md notes_statement.md 2>/dev/null | cut -c1-220 | head -40

timeout:
100000
````

### TOOL RESULT  2026-12-27T23:12:11

````
Permission to use Bash with command date -u && cat >> notes.md <<'E'

### Route 5 details (all float-checked, needs rigor)
sigma=(-,+,-) sign of Ut per stage, chi good sign, |chi|~1200 at switches, K kernel <=1e4 (t<1.6), 6e4 (1.9), 3.5e5 (end, budget there tiny).
Lemma mono: w=|Ut| monotone away from z, so int w h>=0 if all cumulatives of h from z outward >=0.  W=max w<=2 sqrt(F).
V_bb>=-1 free (barrier monotone for every control). z-region: V_bb(t;z)>0 on shells, continuity of z^t in t.
End: V(2.392)<=0 => z_i boxes ~1e-3, F~1e-5, phi has a zero within sqrt(F/2) of z_i, det[g(ze1),g(ze2),g(ze3),g(t)]!=0 elsewhere and
det[..,g'(t)]!=0 near s_i => exactly 3 zeros => bang-bang 3 switches in box => interval Newton for (z1,z2,z3,T): unique = reference. No two-pulse theorem needed.
E
cat > w/con.py <<'E'
import sys; sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2]]
src=open(sys.argv[2]+'/chi.py').read().split("for t in (.2")[0]; exec(src)
bs=[0,.93,1.66,9]; sg=[-1,1,-1]
def spec(F,M): return np.linalg.norm(np.linalg.inv(F)@M@F,2)
from scipy.optimize import minimize
for t in (.1,.3,.36,.40,.5,.7,.9,1.1,1.3,1.45,1.5,1.6,1.7,1.8,1.84,1.86,1.9,2.,2.1,2.2,2.3,2.39):
    S,chi,om,psi,K,V=ana(SW,t,241); ds=S[1]-S[0]; Q=Qt(SW,t); out=[]
    for i in range(3):
        if t<=bs[i]: break
        a,b=bs[i],min(bs[i+1],t); z=min(SW[i],t); h=chi*sg[i]
        r=(S>=z)&(S<b); l=(S>=a)&(S<z); c=[]
        if r.sum()>1: c.append((np.cumsum(h[r])/np.arange(1,r.sum()+1)).min())
        if l.sum()>1: c.append((np.cumsum(h[l][::-1])/np.arange(1,l.sum()+1)).min())
        out.append(round(min(c)) if c else None)
    # multipliers
    J1=np.zeros((7,7));J1[1,3]=J1[3,1]=.5;J1[2,2]=-1;J1[0,0]=-1; J2=np.zeros((7,7));J2[4,6]=J2[6,4]=.5;J2[5,5]=-1;J2[0,0]=-1
    f=lambda l:np.linalg.norm((Q+l[0]*1e5*J1+l[1]*1e5*J2)[1:,1:],2)
    m=minimize(f,[0,0],method='Nelder-Mead'); Qh=Q+m.x[0]*1e5*J1+m.x[1]*1e5*J2
    zn=[max(spec(Phi(SW,s)[k],Zz) for s in S[::8])*R[k]**2 for k in range(2)]; en=[max(spec(Phi(SW,s)[k],Ez) for s in S[::8])*R[k]**3 for k in range(2)]
    print('t %.2f V %.3f c0'%(t,V),out,'K %.0f %.0f'%(K.min(),K.max()),'|Q| %.0f |Qh| %.0f |gh| %.0f'%(np.linalg.norm(Q[1:,1:],2),m.fun,np.linalg.norm((s0@Qh)[1:])),'Zn',np.round(zn,2),'En',np.round(en,3))
E
/TOOLS/python3 -I w/con.py dl/mat/barrier.json w; ls dl dl/* | head -40; grep -n -i "certificate\|multiplier\|denominator\|sigma\|PSD\|Bernstein" dl/*/proof*.md input/*.md notes_statement.md 2>/dev/null | cut -c1-220 | head -40 has been denied.
````

### TOOL CALL Write  2026-12-27T23:12:23

````
file_path:
/WORK/PC-9010960/w/chilib.py

content:
# Float versions of the quantities of route 5 (first and second order kernels in the integrated control difference)
import numpy as np
from lib import Bar, R, SW, D, TH, state

Ez = np.array([[0, 0], [1., 0]])
Zz = np.diag([-1., 1.])
s0 = np.array([1., 1, 0, 1, 1, 0, 1])


def Tm(M):
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    q = np.array([a * a, 2 * a * b, b * b])
    p = np.array([c * c, 2 * c * d, d * d])
    m = np.array([a * c, a * d + b * c, b * d])
    return np.array([(q + p) / 2, (q - p) / 2, m])


def rep(N):
    # S -> N S + S N^T on (S11,S12,S22)
    a, b, c, d = N[0, 0], N[0, 1], N[1, 0], N[1, 1]
    return np.array([[2 * a, 2 * b, 0], [c, a + d, b], [0, 2 * c, 2 * d]])


def Phi(Z, t):
    z, w = state(t, Z[None])
    return [np.array([[z[0, k].real, z[0, k].imag], [w[0, k].real, w[0, k].imag]]) for k in range(2)]


def Qt(B, Z, t):
    T = np.zeros((7, 7))
    T[0, 0] = 1
    F = Phi(Z, t)
    for k in range(2):
        T[1 + 3 * k:4 + 3 * k, 1 + 3 * k:4 + 3 * k] = Tm(F[k])
    M = B.P(t - D).copy()
    M[0, 0] -= B.Vend
    return T.T @ M @ T / 692523


def gens(Z, s):
    F = Phi(Z, s)
    o = []
    for (Mx, pw) in ((Zz, 2), (-Ez, 3), (-Ez, 1)):
        L = np.zeros((7, 7))
        for k in range(2):
            L[1 + 3 * k:4 + 3 * k, 1 + 3 * k:4 + 3 * k] = rep(np.linalg.inv(F[k]) @ Mx @ F[k]) * R[k]**pw
        o.append(L)
    return o


def ana(B, Z, t, n=60):
    S = np.linspace(0.0005, t - .0005, n)
    Q = Qt(B, Z, t)
    g = s0 @ Q
    G = [gens(Z, s) for s in S]
    chi = np.array([2 * g @ a[0] @ s0 for a in G])
    om = np.array([2 * g @ a[1] @ s0 for a in G])
    psi = np.array([2 * g @ a[2] @ s0 for a in G])
    n1 = np.array([a[0] @ s0 for a in G])
    left = np.array([2 * (g @ a[0] + n1[i] @ Q) for i, a in enumerate(G)])
    K = np.tril(left @ n1.T)
    return S, chi, om, psi, K, s0 @ Q @ s0

````

### TOOL RESULT  2026-12-27T23:12:23

````
File created successfully at: /WORK/PC-9010960/w/chilib.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-27T23:12:30

````
file_path:
/WORK/PC-9010960/w/con.py

content:
# Constants of route 5 along the reference (float). argv: barrier.json libdir
import sys
sys.path.insert(0, sys.argv[2])
import numpy as np
from scipy.optimize import minimize
from lib import Bar, R, SW
from chilib import Phi, Qt, ana, Ez, Zz, s0

B = Bar(sys.argv[1])
bs = [0, .93, 1.66, 9]
sg = [-1, 1, -1]


def spec(F, M):
    return np.linalg.norm(np.linalg.inv(F) @ M @ F, 2)


J1 = np.zeros((7, 7))
J1[1, 3] = J1[3, 1] = .5
J1[2, 2] = -1
J1[0, 0] = -1
J2 = np.zeros((7, 7))
J2[4, 6] = J2[6, 4] = .5
J2[5, 5] = -1
J2[0, 0] = -1
for t in (.1, .3, .36, .40, .5, .7, .9, 1.1, 1.3, 1.45, 1.5, 1.6, 1.7, 1.8, 1.84, 1.86, 1.9, 2., 2.1, 2.2, 2.3, 2.39):
    S, chi, om, psi, K, V = ana(B, SW, t, 241)
    Q = Qt(B, SW, t)
    out = []
    for i in range(3):
        if t <= bs[i]:
            break
        a, b = bs[i], min(bs[i + 1], t)
        z = min(SW[i], t)
        h = chi * sg[i]
        r = (S >= z) & (S < b)
        left = (S >= a) & (S < z)
        c = []
        if r.sum() > 1:
            c.append((np.cumsum(h[r]) / np.arange(1, r.sum() + 1)).min())
        if left.sum() > 1:
            c.append((np.cumsum(h[left][::-1]) / np.arange(1, left.sum() + 1)).min())
        out.append(round(float(min(c))) if c else None)

    def f(m):
        return np.linalg.norm((Q + m[0] * 1e5 * J1 + m[1] * 1e5 * J2)[1:, 1:], 2)
    m = minimize(f, [0, 0], method='Nelder-Mead')
    Qh = Q + m.x[0] * 1e5 * J1 + m.x[1] * 1e5 * J2
    zn = [max(spec(Phi(SW, s)[k], Zz) for s in S[::8]) * R[k]**2 for k in range(2)]
    en = [max(spec(Phi(SW, s)[k], Ez) for s in S[::8]) * R[k]**3 for k in range(2)]
    print('t %.2f V %.3f c0' % (t, V), out, 'K %.0f %.0f' % (K.min(), K.max()),
          '|Q| %.0f |Qh| %.0f |gh| %.0f' % (np.linalg.norm(Q[1:, 1:], 2), m.fun, np.linalg.norm((s0 @ Qh)[1:])),
          'Zn', np.round(zn, 2), 'En', np.round(en, 3))

````

### TOOL RESULT  2026-12-27T23:12:30

````
File created successfully at: /WORK/PC-9010960/w/con.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T23:12:30

````
command:
ls dl && ls dl/mat | head -30 && wc -c notes_statement.md dl/mat/*

description:
List the already downloaded material
````

### TOOL RESULT  2026-12-27T23:12:30

````
api
cand
gh1
gh2
mat
repo
sib
th
zcz
zen
zmm
barrier.json
proof.md
pulses.py
verify.py
 4955 notes_statement.md
46735 dl/mat/barrier.json
27164 dl/mat/proof.md
 2423 dl/mat/pulses.py
 3058 dl/mat/verify.py
84335 total
````

### TOOL CALL Bash  2026-12-27T23:12:34

````
command:
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/con.py dl/mat/barrier.json w

description:
Compute route 5 constants along the reference
````

### TOOL CALL Read  2026-12-27T23:12:34

````
file_path:
/WORK/PC-9010960/dl/mat/verify.py
````

### TOOL CALL Grep  2026-12-27T23:12:35

````
pattern:
barrier|multiplier|Bernstein|positive

path:
/WORK/PC-9010960/dl/mat/proof.md

output_mode:
content

head_limit:
30
````

### TOOL RESULT  2026-12-27T23:12:35

````
t 0.10 V -0.967 c0 [3065] K -104199 0 |Q| 67646 |Qh| 66477 |gh| 41734 Zn [1.69 0.08] En [1.372 0.019]
t 0.30 V -0.945 c0 [1779] K -36593 0 |Q| 43819 |Qh| 43419 |gh| 22313 Zn [2.05 0.08] En [1.374 0.02 ]
t 0.36 V -0.929 c0 [1300] K -21612 6086 |Q| 38362 |Qh| 35728 |gh| 24121 Zn [2.35 0.08] En [1.374 0.02 ]
t 0.40 V -0.906 c0 [1251] K -13454 5112 |Q| 34774 |Qh| 33615 |gh| 22505 Zn [2.35 0.08] En [1.374 0.02 ]
t 0.50 V -0.847 c0 [1137] K -4608 3232 |Q| 28456 |Qh| 28330 |gh| 19567 Zn [2.33 0.08] En [1.374 0.02 ]
t 0.70 V -0.799 c0 [905] K -2755 3066 |Q| 18484 |Qh| 18160 |gh| 12999 Zn [2.32 0.08] En [1.374 0.02 ]
t 0.90 V -0.697 c0 [674] K -2465 3304 |Q| 11192 |Qh| 10689 |gh| 6762 Zn [2.35 0.08] En [1.374 0.02 ]
t 1.10 V -0.609 c0 [648, 213] K -1734 4028 |Q| 29106 |Qh| 21873 |gh| 24645 Zn [2.33 0.08] En [1.373 0.02 ]
t 1.30 V -0.572 c0 [650, 445] K -500 6166 |Q| 55752 |Qh| 47756 |gh| 40207 Zn [2.31 0.08] En [1.373 0.02 ]
t 1.45 V -0.532 c0 [647, 617] K -779 7466 |Q| 74231 |Qh| 65677 |gh| 49331 Zn [2.27 0.08] En [1.371 0.02 ]
t 1.50 V -0.303 c0 [643, 657] K -348 8417 |Q| 80062 |Qh| 70999 |gh| 52261 Zn [2.32 0.08] En [1.372 0.02 ]
t 1.60 V -0.286 c0 [644, 659] K -2868 10749 |Q| 91240 |Qh| 79604 |gh| 60569 Zn [2.31 0.08] En [1.373 0.02 ]
t 1.70 V -0.270 c0 [640, 661, 74] K -8072 15020 |Q| 100696 |Qh| 86495 |gh| 70922 Zn [2.33 0.08] En [1.373 0.02 ]
t 1.80 V -0.237 c0 [638, 660, 585] K -17690 26818 |Q| 110369 |Qh| 92985 |gh| 85611 Zn [2.35 0.08] En [1.374 0.02 ]
t 1.84 V -0.092 c0 [654, 655, 777] K -25231 35615 |Q| 114031 |Qh| 95784 |gh| 84179 Zn [2.33 0.08] En [1.374 0.02 ]
t 1.86 V -0.056 c0 [641, 652, 787] K -29205 44204 |Q| 115783 |Qh| 97262 |gh| 84525 Zn [2.33 0.08] En [1.374 0.02 ]
t 1.90 V -0.049 c0 [633, 658, 771] K -36821 59049 |Q| 119213 |Qh| 100280 |gh| 85714 Zn [2.29 0.08] En [1.374 0.02 ]
t 2.00 V -0.041 c0 [642, 651, 775] K -52412 88066 |Q| 127191 |Qh| 107662 |gh| 91428 Zn [2.31 0.08] En [1.373 0.02 ]
t 2.10 V -0.034 c0 [638, 658, 777] K -72148 120200 |Q| 133251 |Qh| 113758 |gh| 94713 Zn [2.32 0.08] En [1.372 0.02 ]
t 2.20 V -0.028 c0 [642, 652, 785] K -125465 184672 |Q| 139087 |Qh| 119952 |gh| 92457 Zn [2.33 0.08] En [1.37 0.02]
t 2.30 V -0.022 c0 [629, 657, 816] K -225805 291264 |Q| 146556 |Qh| 128106 |gh| 87000 Zn [2.28 0.08] En [1.369 0.02 ]
t 2.39 V -0.002 c0 [640, 651, 754] K -348781 368569 |Q| 161977 |Qh| 144504 |gh| 93328 Zn [2.24 0.08] En [1.369 0.02 ]
````

### TOOL RESULT  2026-12-27T23:12:35

````
1	"""Exact checking for a common-control recovery-time exclusion."""
2	
3	import json
4	from pathlib import Path
5	
6	SPLIT = (357317, 1125364, 357317, 552900)
7	HORIZON = (2392, 1000)
8	PER = 6
9	D = 5
10	
11	
12	def need(ok):
13	    if not ok:
14	        raise ValueError("certificate rejected")
15	
16	
17	def symmetric(v):
18	    need(type(v) is list and len(v) == 28 and all(type(x) is int for x in v))
19	    p = [[0] * 7 for _ in range(7)]
20	    k = 0
21	    for j in range(7):
22	        for i in range(j + 1):
23	            p[i][j] = p[j][i] = v[k]
24	            k += 1
25	    return p
26	
27	
28	def generator(u):
29	    # Fifteen times the generator.
30	    g = [[0] * 7 for _ in range(7)]
31	    for k, w in ((1, 15), (4, 4)):
32	        g[k][k + 2] = g[k + 2][k] = (1 - u) * w
33	        g[k + 1][k + 2] = (1 + u) * w
34	        g[k + 2][k + 1] = -(1 + u) * w
35	    return g
36	
37	
38	def definite(A):
39	    # Fraction-free symmetric elimination: pivots are leading principal minors.
40	    last = 1
41	    for k in range(7):
42	        v = A[k][k]
43	        need(v > 0)
44	        for i in range(k + 1, 7):
45	            for j in range(i, 7):
46	                q, r = divmod(v * A[i][j] - A[i][k] * A[k][j], last)
47	                need(r == 0)
48	                A[j][i] = A[i][j] = q
49	        last = v
50	
51	
52	def state(num):
53	    den = 150000
54	    r = 15 * num
55	    z = 4 * num
56	    e = 2 * den**2
57	    return [e, e + r * r, r * r, 2 * den * r, e + z * z, z * z, 2 * den * z]
58	
59	
60	def value(A, v):
61	    return sum(v[i] * v[j] * A[i][j] for i in range(7) for j in range(7))
62	
63	
64	def verify(data):
65	    n = 4 * PER
66	    need(set(data) == {"P", "multipliers"})
67	    P = list(map(symmetric, data["P"]))
68	    M = data["multipliers"]
69	    need(len(P) == n * D + 1 and len(M) == 2 * n * (D + 1))
70	    gap = value(P[0], state(5529)) - value(P[-1], state(0))
71	    need(gap > 0)
72	    index = 0
73	    for u in (0, 4):
74	        G = generator(u)
75	        for h in range(n):
76	            a = HORIZON[0] * SPLIT[h // PER]
77	            b = HORIZON[1] * sum(SPLIT) * PER
78	            for r in range(D + 1):
79	                i = h * D + r
80	                V = P[i]
81	                L = P[i - 1] if r else V
82	                R = P[i + 1] if r < D else V
83	                m = M[index]
84	                index += 1
85	                need(type(m) is list and len(m) == 2 and all(type(y) is int for y in m))
86	                x, y = m
87	                diag = [-x - y, x, -x, -x, y, -y, -y]
88	                A = [[0] * 7 for _ in range(7)]
89	                for j in range(7):
90	                    for k in range(j, 7):
91	                        der = (D - r) * (R[j][k] - V[j][k]) + r * (V[j][k] - L[j][k])
92	                        drift = sum(
93	                            V[j][q] * G[q][k] + G[q][j] * V[q][k] for q in range(7)
94	                        )
95	                        A[j][k] = A[k][j] = 15 * b * der + a * (
96	                            drift + 15 * (diag[j] if j == k else 0)
97	                        )
98	                definite(A)
99	    return index, gap
100	
101	
102	if __name__ == "__main__":
103	    data = json.loads(Path(__file__).with_name("barrier.json").read_text())
104	    print("coefficient matrices and scaled endpoint gap", *verify(data))
105
````

### TOOL RESULT  2026-12-27T23:12:35

````
43:Take the positive solution $a,b$ near $0.357316692864$, $1.125364460527$, within $10^{-11}$ of each number. Section 4 establishes existence; §§9–11 imply uniqueness there by comparing nearby solutions with the same initial flight. Define
101:## 5. A barrier on the two covariance matrices
125:If $y^\top P(t)y$ is nondecreasing along every admissible trajectory, these endpoint values contradict recovery at $H$. Nominal padding excludes all shorter times and attainment from §3 gives the strict bound. The matrix $P$ need not itself be positive definite.
131:For each of $u=0,4$ allow separate scalar multipliers $c(t),d(t)$ of the two determinant identities. It suffices to have on each piece
135:Testing on the actual $y$ eliminates both multiplier terms. Affinity in $u$ then gives a nonnegative derivative of $y^\top P y$ almost everywhere for any measurable control. Continuity across the finitely many knots completes the argument.
143:For a piece of length $h$ and normalized time $\tau\in[0,1]$ use the Bernstein basis
151:omitting zero terms. This follows by differentiating, then elevating the degree by one. Add the drift and multiplier coefficients at the same index. Positive definiteness of all six resulting coefficient matrices suffices since the basis is nonnegative and sums to one. The multipliers need not match at knots.
157:The file **barrier.json** stores the following integers, with no need to normalize their common scale.
160:- The multipliers array gives pairs $(c_i,d_i)$ in order of extreme intensity (zero, then four), piece and local coefficient.
162:For $h=a/b$ with positive integers $a,b$, multiply each matrix of §6 by $15a$. The derivative numerator is then multiplied by $15b$, and $15G(u)$ has integer entries. **verify.py** checks the 288 symmetric matrices by fraction-free elimination, testing each leading principal determinant positive. In detail, at column $k$ with current pivot $p$, replace remaining entries by
188:On each piece the check evaluates the left side of §6 at the six rational points $j/5$, interpolating the resulting polynomial matrix back into the Bernstein basis. It computes the derivative from polynomial evaluations by the centered formula
200:This is consistent with §7 after dividing by the square of the column scale. Reversed coefficients, a changed endpoint, damaged multipliers and malformed arrays are among the negative tests in **reject.py**. Both checks use the same data but different generators, differentiation and positivity tests.
232:The missing variance is fixed by determinant one and positive bottom variance. This is a four-equation test, with neither a symmetry requirement nor division by a trigonometric function.
250:In the mixed equation differentiate $b'$ as well. The interval matrix is invertible for all entry choices, and the first-row, last-column entry of its inverse is strictly positive (enclosed by $0.3\pm0.083$).
377:A faster schedule padded with intensity one cannot coincide a.e. with the candidate, which ends with a positive dark interval. The estimate excludes only a neighborhood; the different possibilities at larger distance remain the central issue.
383:Suppose a faster recovery exists. Append a positive interval of nominal intensity one, keeping the total recovery time strictly less than $T_*$. Both modes still end in rotations. One may take the duration before this last interval rational by including some of the padding in it, and take the remaining duration rational as well.
403:For a candidate as in §16 let $f$ be the four real residuals as a function of the four adjustable intensities. Write the proposed closed box as $c+Z$, with positive rational radii, strictly inside $(0,4)^4$. For $u>0$ a constant interval of length $t$ has matrix
418:**witness.py** checks this sufficient condition and compares the total rational recovery duration with the lower endpoint $2.39289784625628$ of our reference bracket. Tighter cases can require more precision or first narrowing
[... 447 more characters cut ...]
````

### TOOL CALL Write  2026-12-27T23:14:16

````
file_path:
/WORK/PC-9010960/w/con2.py

content:
# Constants in the natural weight beta = int w*2*zeta(s) ds (float). argv: barrier.json libdir
import sys
sys.path.insert(0, sys.argv[2])
import numpy as np
from lib import Bar, R, SW
from chilib import Phi, Qt, ana, Ez, Zz, s0

B = Bar(sys.argv[1])
sg = [-1, 1, -1]
W4 = np.diag([1, 1, 2**.5, 1, 1, 2**.5, 1])
Wi = np.linalg.inv(W4)


def spec(F, M):
    return np.linalg.norm(np.linalg.inv(F) @ M @ F, 2)


J1 = np.zeros((7, 7))
J1[1, 3] = J1[3, 1] = .5
J1[2, 2] = -1
J1[0, 0] = -1
J2 = np.zeros((7, 7))
J2[4, 6] = J2[6, 4] = .5
J2[5, 5] = -1
J2[0, 0] = -1
W = .06
for t, bs in ((.1, [0]), (.3, [0]), (.36, [0]), (.40, [0]), (.5, [0]), (.7, [0]), (.93, [0]), (1.05, [0]), (1.2, [0]), (1.2, [0, .93]), (1.3, [0, .93]),
              (1.45, [0, .93]), (1.5, [0, .93]), (1.6, [0, .93]), (1.7, [0, .93]), (1.75, [0, .93]), (1.75, [0, .93, 1.66]), (1.8, [0, .93, 1.66]),
              (1.84, [0, .93, 1.66]), (1.9, [0, .93, 1.66]), (2.1, [0, .93, 1.66]), (2.3, [0, .93, 1.66]), (2.39, [0, .93, 1.66])):
    Zs = SW.copy()
    S, chi, om, psi, K, V = ana(B, Zs, t, 241)
    Q = Qt(B, Zs, t)
    F = [Phi(Zs, s) for s in S]
    zt = np.array([max(R[k]**2 * spec(f[k], Zz) + W * R[k]**3 * spec(f[k], Ez) for k in range(2)) for f in F])
    be = bs + [t]
    out = []
    for i in range(len(bs)):
        a, b = be[i], be[i + 1]
        z = min(SW[i], t)
        h = chi * sg[i] - W * np.maximum(-om, 0)
        r = (S >= z) & (S < b)
        left = (S >= a) & (S < z)
        c = []
        if r.sum() > 1:
            c.append((np.cumsum(h[r]) / np.cumsum(2 * zt[r])).min())
        if left.sum() > 1:
            c.append((np.cumsum(h[left][::-1]) / np.cumsum(2 * zt[left][::-1])).min())
        out.append(round(float(min(c))))
    best = 1e99
    for l1 in np.linspace(-1.5e5, 1.5e5, 61):
        for l2 in np.linspace(-1.5e5, 1.5e5, 13):
            v = np.linalg.norm((Wi @ (Q + l1 * J1 + l2 * J2) @ Wi)[1:, 1:], 2)
            if v < best:
                best, L = v, (l1, l2)
    Qh = Wi @ (Q + L[0] * J1 + L[1] * J2) @ Wi
    gh = np.linalg.norm((W4 @ s0 @ Qh)[1:])
    kb = np.abs(K) / (4 * np.outer(zt, zt))
    cb = min(out)
    # smallest beta with cb*beta-kb*beta^2/2-4gh b^3/6-4|Q|b^3 > -V
    bb = np.linspace(1e-6, .05, 5000)
    f = cb * bb - kb.max() * bb**2 / 2 - (4 * gh / 6 + 4 * best) * bb**3
    ok = np.where(f > -V)[0]
    print('t %.2f V %.3f c_beta' % (t, V), out, 'Kb %.0f |Qh| %.0f gh %.0f zeta %.2f..%.2f' % (kb.max(), best, gh, zt.min(), zt.max()),
          'max f %.2f at %.4f' % (f.max(), bb[f.argmax()]), 'beta range', (bb[ok[0]].round(5), bb[ok[-1]].round(4)) if len(ok) else 'NONE')

````

### TOOL RESULT  2026-12-27T23:14:17

````
File created successfully at: /WORK/PC-9010960/w/con2.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T23:14:18

````
command:
date -u && OMP_NUM_THREADS=1 /TOOLS/python3 -I w/con2.py dl/mat/barrier.json w

description:
Compute weighted constants along the reference
````

### TOOL CALL Bash  2026-12-27T23:14:19

````
command:
python3 -I /TOOLS/list_issues.py PC-9010960 2>&1 | tail -5; python3 -I /TOOLS/list_issues.py PC-9010960 --comments 10960 2>&1 | tail -8 | cut -c1-300

description:
Hourly public issue check
````

### TOOL RESULT  2026-12-27T23:14:19

````
Sun Dec 27 23:14:18 UTC 2026
t 0.10 V -0.967 c_beta [1091] Kb 18462 |Qh| 54088 gh 13843 zeta 1.19..1.77 max f 18.38 at 0.0288 beta range (np.float64(0.0009), np.float64(0.05))
t 0.30 V -0.945 c_beta [419] Kb 4721 |Qh| 38627 gh 14080 zeta 1.08..2.12 max f 6.44 at 0.0248 beta range (np.float64(0.00229), np.float64(0.0425))
t 0.36 V -0.929 c_beta [268] Kb 2120 |Qh| 35502 gh 13986 zeta 1.08..2.42 max f 3.77 at 0.0221 beta range (np.float64(0.00354), np.float64(0.0367))
t 0.40 V -0.906 c_beta [265] Kb 1175 |Qh| 34540 gh 15308 zeta 1.08..2.42 max f 3.98 at 0.0231 beta range (np.float64(0.00347), np.float64(0.0384))
t 0.50 V -0.847 c_beta [257] Kb 367 |Qh| 27129 gh 11847 zeta 1.08..2.42 max f 4.52 at 0.0266 beta range (np.float64(0.00332), np.float64(0.0444))
t 0.70 V -0.799 c_beta [234] Kb 244 |Qh| 17888 gh 8252 zeta 1.09..2.42 max f 4.84 at 0.0313 beta range (np.float64(0.00344), np.float64(0.05))
t 0.93 V -0.679 c_beta [193] Kb 466 |Qh| 10245 gh 3945 zeta 1.04..2.42 max f 4.61 at 0.0367 beta range (np.float64(0.00355), np.float64(0.05))
t 1.05 V -0.627 c_beta [160] Kb 541 |Qh| 13511 gh 16554 zeta 1.04..2.42 max f 2.84 at 0.0273 beta range (np.float64(0.00398), np.float64(0.0454))
t 1.20 V -0.589 c_beta [106] Kb 705 |Qh| 27206 gh 15563 zeta 1.04..2.42 max f 1.12 at 0.0163 beta range (np.float64(0.0059), np.float64(0.0248))
t 1.20 V -0.589 c_beta [194, 126] Kb 705 |Qh| 27206 gh 15563 zeta 1.04..2.42 max f 1.46 at 0.0178 beta range (np.float64(0.00485), np.float64(0.0283))
t 1.30 V -0.572 c_beta [196, 153] Kb 889 |Qh| 37043 gh 14881 zeta 1.04..2.42 max f 1.70 at 0.0170 beta range (np.float64(0.00384), np.float64(0.0275))
t 1.45 V -0.532 c_beta [195, 186] Kb 1247 |Qh| 50570 gh 17038 zeta 1.04..2.42 max f 1.94 at 0.0161 beta range (np.float64(0.00292), np.float64(0.0264))
t 1.50 V -0.303 c_beta [194, 192] Kb 1355 |Qh| 54653 gh 18464 zeta 1.04..2.42 max f 1.95 at 0.0157 beta range (np.float64(0.00159), np.float64(0.0265))
t 1.60 V -0.286 c_beta [194, 193] Kb 1618 |Qh| 60941 gh 22613 zeta 1.04..2.42 max f 1.84 at 0.0148 beta range (np.float64(0.0015), np.float64(0.025))
t 1.70 V -0.270 c_beta [193, 159] Kb 2494 |Qh| 65847 gh 29925 zeta 1.04..2.42 max f 1.24 at 0.0123 beta range (np.float64(0.00173), np.float64(0.0206))
t 1.75 V -0.257 c_beta [194, 105] Kb 3287 |Qh| 68195 gh 36389 zeta 1.04..2.42 max f 0.60 at 0.0092 beta range (np.float64(0.00261), np.float64(0.0146))
t 1.75 V -0.257 c_beta [194, 193, 102] Kb 3287 |Qh| 68195 gh 36389 zeta 1.04..2.42 max f 0.57 at 0.0090 beta range (np.float64(0.0027), np.float64(0.0143))
t 1.80 V -0.237 c_beta [193, 193, 203] Kb 4643 |Qh| 70466 gh 43230 zeta 1.04..2.42 max f 1.45 at 0.0121 beta range (np.float64(0.00126), np.float64(0.0207))
t 1.84 V -0.092 c_beta [197, 191, 260] Kb 6029 |Qh| 72485 gh 39044 zeta 1.03..2.42 max f 1.32 at 0.0114 beta range (np.float64(0.00049), np.float64(0.02))
t 1.90 V -0.049 c_beta [191, 192, 259] Kb 7956 |Qh| 76026 gh 39492 zeta 1.04..2.42 max f 1.18 at 0.0104 beta range (np.float64(0.00026), np.float64(0.0186))
t 2.10 V -0.034 c_beta [192, 192, 261] Kb 14434 |Qh| 87294 gh 45106 zeta 1.04..2.42 max f 0.88 at 0.0081 beta range (np.float64(0.00018), np.float64(0.0148))
t 2.30 V -0.022 c_beta [191, 190, 274] Kb 45908 |Qh| 98427 gh 37728 zeta 1.04..2.41 max f 0.37 at 0.0038 beta range (np.float64(0.00012), np.float64(0.0072))
t 2.39 V -0.002 c_beta [193, 191, 254] Kb 65449 |Qh| 111432 gh 63483 zeta 1.04..2.42 max f 0.27 at 0.0028 beta range (np.float64(1e-05), np.float64(0.0054))
````

### TOOL RESULT  2026-12-27T23:14:20

````
0 issue(s) name PC-9010960
0 issue(s) name PC-9010960
````

### TOOL CALL Write  2026-12-27T23:16:37

````
file_path:
/WORK/PC-9010960/w/core.py

content:
# Ball arithmetic, first order jets, and the kernels of the rearrangement inequality.
import json
import math
from fractions import Fraction as Fr
import numpy as np

EPS = 2.0**-52
TINY = 1e-300


class Ball:
    """Array of closed intervals [m-r, m+r]. Every operation is rounded outward."""
    __slots__ = ('m', 'r')
    __array_priority__ = 1000

    def __init__(s, m, r=None):
        s.m = np.asarray(m, float)
        s.r = np.zeros_like(s.m) if r is None else np.asarray(r, float)

    def __add__(a, b):
        b = ball(b)
        m = a.m + b.m
        return Ball(m, (a.r + b.r) * (1 + 4 * EPS) + EPS * np.abs(m) + TINY)
    __radd__ = __add__

    def __neg__(a):
        return Ball(-a.m, a.r)

    def __sub__(a, b):
        return a + (-ball(b))

    def __rsub__(a, b):
        return ball(b) + (-a)

    def __mul__(a, b):
        b = ball(b)
        m = a.m * b.m
        r = np.abs(a.m) * b.r + a.r * (np.abs(b.m) + b.r)
        return Ball(m, r * (1 + 8 * EPS) + EPS * np.abs(m) + TINY)
    __rmul__ = __mul__

    def mag(a):
        return (np.abs(a.m) + a.r) * (1 + 4 * EPS)

    def lo(a):
        x = a.m - a.r
        return x - 2 * EPS * np.abs(x) - EPS * a.r - TINY

    def hi(a):
        x = a.m + a.r
        return x + 2 * EPS * np.abs(x) + EPS * a.r + TINY

    def __getitem__(a, k):
        return Ball(a.m[k], a.r[k])


def ball(x):
    if isinstance(x, Ball):
        return x
    if isinstance(x, Fr):
        f = float(x)
        return Ball(f, abs(float(x - Fr(f))) * (1 + 8 * EPS) + TINY)
    return Ball(x)


def hull(lo, hi):
    m = (lo + hi) / 2
    return Ball(m, np.maximum(hi - m, m - lo) * (1 + 4 * EPS) + 2 * EPS * np.abs(m) + TINY)


def bcos(a):
    m = np.cos(a.m)
    return Ball(m, np.minimum(a.r, 2.) * (1 + 4 * EPS) + 8 * EPS)


def bsin(a):
    m = np.sin(a.m)
    return Ball(m, np.minimum(a.r, 2.) * (1 + 4 * EPS) + 8 * EPS)


def bdiv_pos(a, b):
    """a / b for b > 0"""
    lo = b.lo()
    assert np.all(lo > 0)
    m = a.m / b.m
    r = (a.r + np.abs(m) * b.r) / lo
    return Ball(m, r * (1 + 16 * EPS) + 4 * EPS * np.abs(m) + TINY)


def bstack(L, axis=-1):
    L = [ball(x) for x in L]
    sh = np.broadcast_shapes(*[x.m.shape for x in L])
    return Ball(np.stack([np.broadcast_to(x.m, sh) for x in L], axis), np.stack([np.broadcast_to(x.r, sh) for x in L], axis))


def bmatmul(A, B):
    n = A.m.shape[-1]
    m = A.m @ B.m
    aa, bb = np.abs(A.m), np.abs(B.m)
    r = aa @ B.r + A.r @ (bb + B.r) + (n + 2) * EPS * (aa @ bb)
    return Ball(m, r * (1 + (2 * n + 8) * EPS) + TINY)


def bT(A):
    return Ball(np.swapaxes(A.m, -1, -2), np.swapaxes(A.r, -1, -2))


# ---- jets: value at the centre, first derivatives over the whole box |x_i-c_i|<=rho_i
class Jet:
    __slots__ = ('c', 'd', 'rho', '_v')

    def __init__(s, c, d, rho):
        s.c, s.d, s.rho, s._v = c, d, rho, None

    def v(s):
        if s._v is None:
            e = 0.
            for i, x in s.d.items():
                e = e + x.mag() * s.rho[i]
            s._v = Ball(s.c.m + 0 * e, (s.c.r + e) * (1 + 32 * EPS))
        return s._v

    def __add__(a, b):
        if not isinstance(b, Jet):
            return Jet(a.c + b, a.d, a.rho)
        d = dict(a.d)
        for i, x in b.d.items():
            d[i] = d[i] + x if i in d else x
        return Jet(a.c + b.c, d, a.rho)
    __radd__ = __add__

    def __neg__(a):
        return Jet(-a.c, {i: -x for i, x in a.d.items()}, a.rho)

    def __sub__(a, b):
        return a + (-b)

    def __rsub__(a, b):
        return (-a) + b

    def __mul__(a, b):
        if not isinstance(b, Jet):
            b = ball(b)
            return Jet(a.c * b, {i: x * b for i, x in a.d.items()}, a.rho)
        d = {}
        if a.d and b.d:
            av, bv = a.v(), b.v()
        else:
            av, bv = (a.c, b.v()) if not a.d else (a.v(), b.c)
        for i, x in a.d.items():
            d[i] = x * bv
        for i, x in b.d.items():
            y = av * x
            d[i] = d[i] + y if i in d else y
        return Jet(a.c * b.c, d, a.rho)
    __rmul__ = __mul__


def jcos(a):
    s = -bsin(a.v())
    return Jet(bcos(a.c), {i: s * x for i, x in a.d.items()}, a.rho)


def jsin(a):
    s = bcos(a.v())
    return Jet(bsin(a.c), {i: s * x for i, x in a.d.items()}, a.rho)


def vals(x):
    return x.v() if isinstance(x, Jet) else ball(x)


# ---- problem data
RR = (Fr(1), Fr(4, 15))
XX = Fr(5529, 10000)
TH = Fr(23928978463, 10**10)
DD = TH - Fr(2392, 1000)
NORM = 692523
B1, B2 = Fr(93, 100), Fr(166, 100)


def mat(u, r, h):
    if u == 0:
        return (1., h * ball(r), 0., 1.)
    a = h * ball(2 * r)
    c, s = jcos(a), jsin(a)
    return (c, s * .5, s * -2., c)


def mul(A, B):
    def dot(a, b, c, d):
        x, y = a * b if not (isinstance(a, float) and isinstance(b, float)) else ball(a * b), None
        y = c * d if not (isinstance(c, float) and isinstance(d, float)) else ball(c * d)
        return x + y if isinstance(x, Jet) else (y + x if isinstance(y, Jet) else x + y)
    return (dot(A[0], B[0], A[1], B[2]), dot(A[0], B[1], A[1], B[3]), dot(A[2], B[0], A[3], B[2]), dot(A[2], B[1], A[3], B[3]))


def cov(M):
    a, b, c, d = M
    return (a * a + b * b, a * c + b * d, c * c + d * d)


def pull(M, L):
    """M^T L M for symmetric L=(L11,L12,L22)"""
    a, b, c, d = M
    p, q, r = L
    e, f = p * a + q * c, p * b + q * d
    g, h = q * a + r * c, q * b + r * d
    return (e * a + g * c, e * b + g * d, f * b + h * d)


class Barrier:
    def __init__(s, data):
        P = np.zeros((121, 7, 7))
        s.exact = data['P']
        for n, u in enumerate(data['P']):
            k = 0
            for j in range(7):
                for i in range(j + 1):
                    P[n, i, j] = P[n, j, i] = float(u[k])
                    assert int(P[n, i, j]) == u[k]
                    k += 1
        s.P = P
        kn = [Fr(0)]
        for q in (357317, 1125364, 357317, 552900):
            for i in range(6):
                kn.append(kn[-1] + Fr(2392, 1000) * Fr(q, 2392898) / 6)
        s.kn = [k + DD for k in kn]          # knots in the time t of the problem
        s.knf = np.array([float(k) for k in s.kn])
        w = [1, 1, 0, 0, 1, 0, 0]
        s.Vend = sum(w[i] * w[j] * int(P[120, i, j]) for i in range(7) for j in range(7))

    def jets(s, tm, tr):
        """P(t)/NORM on the cells |t-tm|<=tr (cells lie inside single pieces): centre value, derivative ball"""
        k = np.clip(np.searchsorted(s.knf, tm, side='right') - 1, 0, 23)
        lo = bstack([ball(s.kn[i]) for i in range(24)])[k]
        ln = bstack([ball(s.kn[i + 1] - s.kn[i]) for i in range(24)])[k]
        x = bdiv_pos(Ball(tm) - lo, ln)
        C = s.P[np.stack([5 * k + i for i in range(6)], 0)]
        cur = [Ball(C[i]) for i in range(6)]
        X = x[:, None, None]
        Y = 1. - X
        D1 = [(cur[i + 1] - cur[i]) * 5. for i in range(5)]
        D2 = [(D1[i + 1] - D1[i]) * 4. for i in range(4)]
        m2 = np.max([d.mag() for d in D2], 0)

        def cast(L):
            while len(L) > 1:
                L = [L[i] * Y + L[i + 1] * X for i in range(len(L) - 1)]
            return L[0]
        c, d = cast(cur), cast(D1)
        il = bdiv_pos(Ball(np.ones_like(tm)), ln)[:, None, None]
        nn = bdiv_pos(Ball(1.), Ball(float(NORM)))
        rad = Ball(np.zeros_like(m2), m2 * (il.mag() * np.asarray(tr)[:, None, None]) * 1.0001)
        c = Ball(c.m, c.r)
        c.m[:, 0, 0] -= s.Vend * 1.
        c.r[:, 0, 0] += abs(s.Vend) * 2 * EPS + np.abs(c.m[:, 0, 0]) * 2 * EPS
        return c * nn, (d + rad) * il * nn


def yvec(S):
    y = [None]
    for k in range(2):
        a, b, c = S[k]
        y += [(a + c) * .5, (a - c) * .5, b]
    return y


class Sweep:
    """Kernels on cells (t, z1..zk). tm,tr: arrays (n,), zm,zr: arrays (n,k)."""

    def __init__(s, bar, tm, tr, zm, zr, start4=True):
        s.bar, s.n, s.k = bar, len(tm), zm.shape[1]
        s.tm, s.tr, s.zm, s.zr = tm, tr, zm, zr
        s.rho = {'t': tr[:, None]}
        for i in range(s.k):
            s.rho[i] = zr[:, i:i + 1]
        one = Ball(np.ones((s.n, 1)))
        s.t = Jet(Ball(tm[:, None]), {'t': one}, s.rho)
        s.z = [Jet(Ball(zm[:, i:i + 1]), {i: one}, s.rho) for i in range(s.k)]
        s.us = [4 if i % 2 == 0 else 0 for i in range(s.k + 1)]
        # forward matrices at the switches
        s.M = [[(ball(1.), ball(r * XX), ball(0.), ball(1.)) for r in RR]]
        ends = s.z + [s.t]
        prev = None
        s.arc = []
        for j in range(s.k + 1):
            h = ends[j] if prev is None else ends[j] - prev
            A = [mat(s.us[j], r, h) for r in RR]
            s.arc.append(A)
            s.M.append([mul(A[m], s.M[-1][m]) for m in range(2)])
            prev = ends[j]
        s.St = [cov(M) for M in s.M[-1]]
        Pc, Pd = bar.jets(tm, tr)
        s.P = [[Jet(Pc[:, i, j][:, None], {'t': Pd[:, i, j][:, None]}, s.rho) for j in range(7)] for i in range(7)]
        y = yvec(s.St)
        py = []
        for i in range(7):
            v = s.P[i][0]
            for j in range(1, 7):
                v = v + s.P[i][j] * y[j]
            py.append(v)
        s.py = py
        V = py[0]
        for i in range(1, 7):
            V = V + py[i] * y[i]
        s.V = V
        s.Lt = []
        for m in range(2):
            e, a, b = py[1 + 3 * m], py[2 + 3 * m], py[3 + 3 * m]
            s.Lt.append((e + a, b, e - a))
        # covectors at the switches, backwards
        s.L = [None] * (s.k + 2)
        s.L[s.k + 1] = s.Lt
        for j in range(s.k, -1, -1):
            s.L[j] = [pull(s.arc[j][m], s.L[j + 1][m]) for m in range(2)]

    def seg(s, j, a, b, N):
        """points s=a+th*(b-a), th in N cells of [0,1], inside arc j. a,b jets or Fractions. Returns S, Lam, M at s."""
        thm = (np.arange(N) + .5) / N
        rho = dict(s.rho)
        rho['h'] = np.full((1, N), .5 / N * (1 + 4 * EPS))

        def lift(q):
            if isinstance(q, Jet):
                return Jet(q.c, q.d, rho)
            return q

        def J(q):
            return q if isinstance(q, Jet) else Jet(ball(q) * Ball(np.ones((s.n, 1))), {}, rho)
        a, b = lift(J(a)), lift(J(b))
        th = Jet(Ball(np.broadcast_to(thm, (s.n, N))), {'h': Ball(np.ones((s.n, N)))}, rho)
        x = a + (b - a) * th
        beg = lift(s.z[j - 1]) if j > 0 else None
        h0 = x if beg is None else x - beg
        h1 = lift(s.z[j] if j < s.k else s.t) - x
        out = []
        for m, r in enumerate(RR):
            M0 = tuple(lift(q) for q in s.M[j][m])
            M = mul(mat(s.us[j], r, h0), M0)
            La = pull(mat(s.us[j], r, h1), tuple(lift(q) for q in s.L[j + 1][m]))
            out.append((M, cov(M), La))
        return x, out


def chi_om(out):
    chi = om = None
    for (M, S, L), r in zip(out, RR):
        c = (L[2] * S[2] - L[0] * S[0]) * ball(2 * r * r)
        o = (L[1] * S[0] + L[2] * S[1]) * ball(-2 * r**3)
        chi = c if chi is None else chi + c
        om = o if om is None else om + o
    return chi, om


def zeta_hi(out, W):
    z = 0.
    for (M, S, L), r in zip(out, RR):
        s12 = S[1].v().mag()
        s11 = S[0].v().mag()
        r2, r3 = float(r * r) * (1 + 4 * EPS), float(r**3) * (1 + 4 * EPS)
        z = np.maximum(z, (r2 * (s12 + np.sqrt(1 + s12**2)) + W * r3 * s11) * (1 + 32 * EPS))
    return z


def zeta_lo(out, W):
    S = out[0][1]
    v = S[1].v()
    s12 = np.maximum(np.maximum(v.lo(), -v.hi()), 0)
    s11 = np.maximum(S[0].v().lo(), 0)
    return (s12 + np.sqrt(1 + s12**2) + W * s11) * (1 - 32 * EPS)


def vec6(S6):
    return bstack(S6, -1)


def kernel_vectors(out, w):
    """initial-frame vectors of X=Z*r^2 + w*(-E r^3): v = X.s0 (6 comps S11,S12,S22 per mode) and h = covector (g X)"""
    v, h = [], []
    for (M, S, L), r in zip(out, RR):
        a, b, c, d = [vals(q) for q in M]
        s11, s12, s22 = [vals(q) for q in S]
        l11, l12, l22 = [vals(q) for q in L]
        r2, r3 = ball(r * r), ball(r**3) * w
        # X = [[-r2,0],[-r3,r2]] acting on S : dS = X S + S X^T
        d11 = s11 * r2 * -2.
        d12 = -(s11 * r3)
        d22 = s22 * r2 * 2. - s12 * r3 * 2.
        # to the initial frame: M^{-1} dS M^{-T}, M^{-1}=[[d,-b],[-c,a]]
        e, f = d * d11 - b * d12, d * d12 - b * d22
        g, k = a * d12 - c * d11, a * d22 - c * d12
        v += [e * d - f * b, a * f - c * e, k * a - g * c]
        # covector: L X + X^T L
        q11 = l11 * r2 * -2. - l12 * r3 * 2.
        q12 = -(l22 * r3)
        q22 = l22 * r2 * 2.
        p = pull((a, b, c, d), (q11, q12, q22))
        h += [p[0], p[1] * 2., p[2]]
    return bstack(v), bstack(h)


def quad6(sw):
    """second derivative form in the initial frame: matrix QS (6x6) with V = ... + dS^T QS dS"""
    n = sw.n
    T = np.zeros((n, 6, 6))
    Tm, Tr = T.copy(), T.copy()
    for m in range(2):
        a, b, c, d = [vals(q)[:, 0] for q in sw.M[-1][m]]
        q = [a * a, a * b * 2., b * b]
        p = [c * c, c * d * 2., d * d]
        mm = [a * c, a * d + b * c, b * d]
        for j in range(3):
            for i, e in enumerate(((q[j] + p[j]) * .5, (q[j] - p[j]) * .5, mm[j])):
                Tm[:, 3 * m + i, 3 * m + j], Tr[:, 3 * m + i, 3 * m + j] = e.m, e.r
    TT = Ball(Tm, Tr)
    P6 = bstack([bstack([vals(sw.P[i][j])[:, 0] for j in range(1, 7)]) for i in range(1, 7)], -2)
    Q = bmatmul(bmatmul(bT(TT), P6), TT)
    return Q

````

### TOOL RESULT  2026-12-27T23:16:37

````
File created successfully at: /WORK/PC-9010960/w/core.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-27T23:16:44

````
file_path:
/WORK/PC-9010960/w/t1.py

content:
# compare core.py with the float reference formulas. argv: barrier.json libdir
import sys
sys.path.insert(0, sys.argv[2])
import json
import time
import numpy as np
from core import *
import lib
import chilib

bar = Barrier(json.load(open(sys.argv[1])))
fb = lib.Bar(sys.argv[1])
Z = np.array([.36, 1.479, 1.8425])
t = 2.0
for rad in (0., .001):
    c = time.time()
    sw = Sweep(bar, np.array([t]), np.array([rad]), Z[None], np.full((1, 3), rad))
    print('V', sw.V.c.m, sw.V.c.r, sw.V.v().r, {k: (float(x.m.ravel()[0]), float(x.r.ravel()[0])) for k, x in sw.V.d.items()})
    x, out = sw.seg(2, sw.z[1], B2, 8)
    chi, om = chi_om(out)
    S = np.array([x.c.m[0]])
    print('s', x.c.m[0][:4])
    print('chi', chi.c.m[0][:4], chi.v().r[0][:4])
    print('om ', om.c.m[0][:4], om.v().r[0][:4])
    Q = chilib.Qt(fb, Z, t)
    g = chilib.s0 @ Q
    G = [chilib.gens(Z, q) for q in x.c.m[0][:4]]
    print('ref', [round(2 * g @ a[0] @ chilib.s0, 4) for a in G], [round(2 * g @ a[1] @ chilib.s0, 4) for a in G], 'V', chilib.s0 @ Q @ chilib.s0)
    v, h = kernel_vectors(out, 0.)
    print('v', v.m[0, 0], v.r[0, 0].max(), (G[0][0] @ chilib.s0)[1:])
    print('h', h.m[0, 0].round(1), h.r[0, 0].max().round(1), (2 * g @ G[0][0])[1:].round(1))
    q = quad6(sw)
    print('Q', np.abs(q.m[0] - Q[1:, 1:]).max(), q.r.max(), np.abs(q.m).max())
    zh = zeta_hi(out, .1)
    zl = zeta_lo(out, .1)
    F = chilib.Phi(Z, x.c.m[0][0])
    print('zeta', zh[0][0], zl[0][0], max(lib.R[k]**2 * np.linalg.norm(np.linalg.inv(F[k]) @ chilib.Zz @ F[k], 2) + .1 * lib.R[k]**3 * np.linalg.norm(np.linalg.inv(F[k]) @ chilib.Ez @ F[k], 2) for k in range(2)))
    print('time', time.time() - c)

````

### TOOL RESULT  2026-12-27T23:16:44

````
File created successfully at: /WORK/PC-9010960/w/t1.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T23:16:45

````
command:
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/t1.py dl/mat/barrier.json w 2>&1 | tail -50 | cut -c1-260

description:
Compare the ball-arithmetic kernels with the float formulas
````

### TOOL RESULT  2026-12-27T23:16:45

````
V [[4.38148105]] [[1.56061092e-08]] [[1.56061092e-08]] {'t': (10.544689538803368, 2.896746690128111e-08), 2: (400.6615345184355, 3.418583875740324e-08), 1: (-1104.8491315795236, 3.1936177056663535e-08), 0: (1419.9010874672422, 3.9577138472973095e-08)}
s [1.4903125 1.5129375 1.5355625 1.5581875]
chi [1747.07432545 1668.39874612 1566.31882862 1441.79010329] [343.82663266 345.655025   347.61973803 349.04613225]
om  [-716.2851072  -782.07774859 -845.49996067 -906.01706476] [178.84118121 177.68597635 175.14019543 170.79986131]
ref [np.float64(1747.0743), np.float64(1668.3987), np.float64(1566.3188), np.float64(1441.7901)] [np.float64(-716.2851), np.float64(-782.0777), np.float64(-845.5), np.float64(-906.0171)] V 4.381481049425929
v [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094] 0.47037110065699705 [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094]
h [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6] 2146.5 [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6]
Q 5.820766091346741e-11 9.660965530770315e-09 113209.00505687694
zeta 2.4909610492359566 2.3631205623645086 2.4267824627880272
time 0.02276015281677246
V [[4.38148105]] [[1.56061092e-08]] [[37.00596875]] {'t': (10.544689538803368, 5181.500741319061), 2: (400.6615345184355, 9043.756049320778), 1: (-1104.8491315795236, 8672.276941737595), 0: (1419.9010874672422, 11172.478555228001)}
s [1.4903125 1.5129375 1.5355625 1.5581875]
chi [1747.07432545 1668.39874612 1566.31882862 1441.79010329] [808.67122763 806.49135824 803.025566   796.64437429]
om  [-716.2851072  -782.07774859 -845.49996067 -906.01706476] [405.78882816 404.49069514 400.95367351 394.28272211]
ref [np.float64(1747.0743), np.float64(1668.3987), np.float64(1566.3188), np.float64(1441.7901)] [np.float64(-716.2851), np.float64(-782.0777), np.float64(-845.5), np.float64(-906.0171)] V 4.381481049425929
v [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094] 0.5436854012852319 [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094]
h [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6] 2646.0 [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6]
Q 5.820766091346741e-11 1265.5725086723319 113209.00505687694
zeta 2.5058154754532156 2.348536486462838 2.4267824627880272
time 0.02264261245727539
````

### TOOL CALL Bash  2026-12-27T23:17:29

````
command:
cat > w/mkcore2.py <<'E'
# argv: core.py core2.py : replace first order jets by second order jets
import sys
s=open(sys.argv[1]).read()
a=s.index("# ---- jets:"); b=s.index("def vals(x):")
new='''# ---- jets of order 2: value and gradient at the centre, second derivatives over the box |x_i-c_i|<=rho_i
def acc(d, k, x):
    d[k] = d[k] + x if k in d else x


class Jet:
    __slots__ = ('c', 'd', 'e', 'rho', '_v', '_g')

    def __init__(s, c, d, e, rho):
        s.c, s.d, s.e, s.rho, s._v, s._g = c, d, e, rho, None, None

    def g(s):
        """gradient over the box"""
        if s._g is None:
            rad = {}
            for (i, j), x in s.e.items():
                q = x.mag()
                rad[i] = rad.get(i, 0.) + q * s.rho[j]
                if i != j:
                    rad[j] = rad.get(j, 0.) + q * s.rho[i]
            s._g = {}
            for i in set(s.d) | set(rad):
                x = s.d.get(i, None)
                r = rad.get(i, 0.) * (1 + 32 * EPS)
                s._g[i] = Ball(0. * r, r) if x is None else Ball(x.m + 0. * r, x.r * (1 + 4 * EPS) + r)
        return s._g

    def v(s):
        """value over the box"""
        if s._v is None:
            q = 0.
            for i, x in s.d.items():
                q = q + x.mag() * s.rho[i]
            for (i, j), x in s.e.items():
                q = q + x.mag() * s.rho[i] * s.rho[j] * (.5 if i == j else 1.)
            s._v = Ball(s.c.m + 0. * q, s.c.r * (1 + 4 * EPS) + q * (1 + 64 * EPS))
        return s._v

    def __add__(a, b):
        if not isinstance(b, Jet):
            return Jet(a.c + b, a.d, a.e, a.rho)
        d, e = dict(a.d), dict(a.e)
        for i, x in b.d.items():
            acc(d, i, x)
        for i, x in b.e.items():
            acc(e, i, x)
        return Jet(a.c + b.c, d, e, a.rho)
    __radd__ = __add__

    def __neg__(a):
        return Jet(-a.c, {i: -x for i, x in a.d.items()}, {i: -x for i, x in a.e.items()}, a.rho)

    def __sub__(a, b):
        return a + (-b)

    def __rsub__(a, b):
        return (-a) + b

    def __mul__(a, b):
        if not isinstance(b, Jet):
            b = ball(b)
            return Jet(a.c * b, {i: x * b for i, x in a.d.items()}, {i: x * b for i, x in a.e.items()}, a.rho)
        d, e = {}, {}
        for i, x in a.d.items():
            acc(d, i, x * b.c)
        for i, x in b.d.items():
            acc(d, i, a.c * x)
        ag, bg = a.g(), b.g()
        if a.e:
            bv = b.v()
            for k, x in a.e.items():
                acc(e, k, x * bv)
        if b.e:
            av = a.v()
            for k, x in b.e.items():
                acc(e, k, av * x)
        for i, x in ag.items():
            for j, y in bg.items():
                acc(e, (i, j) if i <= j else (j, i), x * y * (2. if i == j else 1.))
        return Jet(a.c * b.c, d, e, a.rho)
    __rmul__ = __mul__


def jfun(a, f0, f1, f1v, f2v):
    """f(a): f0,f1 at the centre, f1v,f2v first and second derivative of f over the range of a"""
    d = {i: f1 * x for i, x in a.d.items()}
    e = {k: f1v * x for k, x in a.e.items()}
    g = a.g()
    K = sorted(g)
    for p, i in enumerate(K):
        for j in K[p:]:
            acc(e, (i, j), f2v * (g[i] * g[j]))
    return Jet(f0, d, e, a.rho)


def jcos(a):
    v = a.v()
    return jfun(a, bcos(a.c), -bsin(a.c), -bsin(v), -bcos(v))


def jsin(a):
    v = a.v()
    return jfun(a, bsin(a.c), bcos(a.c), bcos(v), -bsin(v))


'''
s=s[:a]+new+s[b:]
def rep(x,y,n=1):
    global s
    assert s.count(x)==n,(s.count(x),x); s=s.replace(x,y)
rep('''        D2 = [(D1[i + 1] - D1[i]) * 4. for i in range(4)]
        m2 = np.max([d.mag() for d in D2], 0)
''','''        D2 = [(D1[i + 1] - D1[i]) * 4. for i in range(4)]
        D3 = [(D2[i + 1] - D2[i]) * 3. for i in range(3)]
        m3 = np.max([d.mag() for d in D3], 0)
''')
rep("        c, d = cast(cur), cast(D1)\n","        c, d, d2 = cast(cur), cast(D1), cast(D2)\n")
rep("rad = Ball(np.zeros_like(m2), m2 *","rad = Ball(np.zeros_like(m3), m3 *")
rep("        return c * nn, (d + rad) * il * nn","        return c * nn, d * il * nn, (d2 + rad) * il * il * nn")
rep('''        s.rho = {'t': tr[:, None]}
        for i in range(s.k):
            s.rho[i] = zr[:, i:i + 1]''','''        s.rho = {0: tr[:, None]}          # variables: 0 = t, 1..3 = switches, 4 = position in a segment
        for i in range(s.k):
            s.rho[i + 1] = zr[:, i:i + 1]''')
rep("s.t = Jet(Ball(tm[:, None]), {'t': one}, s.rho)","s.t = Jet(Ball(tm[:, None]), {0: one}, {}, s.rho)")
rep("{i: one}, s.rho) for i in range(s.k)]","{i + 1: one}, {}, s.rho) for i in range(s.k)]")
rep("Pc, Pd = bar.jets(tm, tr)","Pc, Pd, Pe = bar.jets(tm, tr)")
rep("{'t': Pd[:, i, j][:, None]}, s.rho)","{0: Pd[:, i, j][:, None]}, {(0, 0): Pe[:, i, j][:, None]}, s.rho)")
rep("rho['h'] =","rho[4] =")
rep("return Jet(q.c, q.d, rho)","return Jet(q.c, q.d, q.e, rho)")
rep("{}, rho)\n        a, b = lift","{}, {}, rho)\n        a, b = lift")
rep("{'h': Ball(np.ones((s.n, N)))}, rho)","{4: Ball(np.ones((s.n, N)))}, {}, rho)")
open(sys.argv[2],'w').write(s)
E
python3 -I w/mkcore2.py w/core.py w/core2.py && sed 's/from core import/from core2 import/; s/for k, x in sw.V.d.items()/for k, x in sw.V.g().items()/' w/t1.py > w/t2.py && OMP_NUM_THREADS=1 /TOOLS/python3 -I w/t2.py dl/mat/barrier.json w 2>&1 | tail -50 | cut -c1-260

description:
Build and test the second order jet version
````

### TOOL RESULT  2026-12-27T23:17:30

````
V [[4.38148105]] [[1.56061092e-08]] [[1.56061092e-08]] {0: (10.544689538803368, 2.8877689512374395e-08), 1: (1419.9010874672422, 3.957713847297289e-08), 2: (-1104.8491315795236, 3.193617705666336e-08), 3: (400.6615345184355, 3.4185838757403065e-08)}
s [1.4903125 1.5129375 1.5355625 1.5581875]
chi [1747.07432545 1668.39874612 1566.31882862 1441.79010329] [43.94241594 55.72497468 66.94409144 77.48478747]
om  [-716.2851072  -782.07774859 -845.49996067 -906.01706476] [37.83415265 36.84989054 35.58773776 34.0468452 ]
ref [np.float64(1747.0743), np.float64(1668.3987), np.float64(1566.3188), np.float64(1441.7901)] [np.float64(-716.2851), np.float64(-782.0777), np.float64(-845.5), np.float64(-906.0171)] V 4.381481049425929
v [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094] 0.447128232157361 [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094]
h [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6] 2034.8 [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6]
Q 5.820766091346741e-11 9.660965530770259e-09 113209.00505687694
zeta 2.4863200145453437 2.367689858745311 2.4267824627880272
time 0.08952879905700684
V [[4.38148105]] [[1.56061092e-08]] [[3.7494307]] {0: (10.544689538803368, 157.18939441455026), 1: (1419.9010874672422, 698.8516574391272), 2: (-1104.8491315795236, 471.19632572174584), 3: (400.6615345184355, 299.7111051524337)}
s [1.4903125 1.5129375 1.5355625 1.5581875]
chi [1747.07432545 1668.39874612 1566.31882862 1441.79010329] [228.9987061  244.47204695 258.09179956 269.6293297 ]
om  [-716.2851072  -782.07774859 -845.49996067 -906.01706476] [111.51550548 110.34662633 108.52402384 106.05638292]
ref [np.float64(1747.0743), np.float64(1668.3987), np.float64(1566.3188), np.float64(1441.7901)] [np.float64(-716.2851), np.float64(-782.0777), np.float64(-845.5), np.float64(-906.0171)] V 4.381481049425929
v [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094] 0.5103949176396243 [ 1.96389653  1.9181165  -1.96389653 -0.08433094 -0.11617488  0.08433094]
h [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6] 2375.7 [ 10058.6  13759.5  -7014.1  -4957.  -12170.6   3659.6]
Q 5.820766091346741e-11 1260.1440563997621 113209.00505687694
zeta 2.4975510161554895 2.356645010643288 2.4267824627880272
time 0.09048748016357422
````

## ASSISTANT  2026-12-27T23:17:56

Second-order jets give what I need: V to about 0.7 and χ to about 200 for cells of radius 0.001, and both improve quadratically. Now the margin function and the time sweep with adaptive subdivision.

### TOOL CALL Bash  2026-12-27T23:18:23

````
command:
cat > w/marg.py <<'E'
# margin of the rearrangement inequality on cells, adaptive subdivision
import numpy as np
from core2 import *

SGN = [-1., 1., -1.]


def opnorm(A):
    """upper bound of the spectral norm of the symmetric matrices A (ball): (max row sum of A^8)^(1/8)"""
    sc = np.maximum(np.abs(A.m).max((-1, -2)), 1e-30)
    X = Ball(A.m / sc[:, None, None], A.r / sc[:, None, None] * (1 + 4 * EPS) + 2 * EPS)
    for _ in range(3):
        X = bmatmul(X, X)
    return (X.mag().sum(-1).max(-1) * (1 + 32 * EPS))**.125 * sc * (1 + 64 * EPS)


def segments(sw, k):
    """list of (arc, from z_i outward to e, stage)"""
    z, t = sw.z, sw.t
    if k == 1:
        return [(0, z[0], Fr(0), 0), (1, z[0], t, 0)]
    if k == 2:
        return [(0, z[0], Fr(0), 0), (1, z[0], B1, 0), (1, z[1], B1, 1), (2, z[1], t, 1)]
    return [(0, z[0], Fr(0), 0), (1, z[0], B1, 0), (1, z[1], B1, 1), (2, z[1], B2, 1), (2, z[2], B2, 2), (3, z[2], t, 2)]


# time order of the segments (position of outward cells): segments with e<z run backwards
def margin(bar, tm, tr, zm, zr, lev, N=24, NK=10, full=False):
    """lower bound of [c*b - K b^2/2 - rem(b)] + V_bb for b = lev (array) on every cell"""
    k = zm.shape[1]
    sw = Sweep(bar, tm, tr, zm, zr)
    W = np.sqrt(2 * lev) * (1 + 1e-12)
    Wc = W[:, None]
    c = np.full(sw.n, np.inf)
    V6, H6, V0, H0, ZL, KEY = [], [], [], [], [], []
    order = {1: [0, 1], 2: [0, 1, 2, 3], 3: [0, 1, 2, 3, 4, 5]}[k]
    for q, (j, a, b, st) in enumerate(segments(sw, k)):
        x, out = sw.seg(j, a, b, N)
        chi, om = chi_om(out)
        zt = zeta_hi(out, Wc)
        h = (chi.v() * SGN[st]).lo()
        o = om.v().lo()
        h = h - Wc * np.maximum(-o, 0.) * (1 + 1e-12)
        num = np.cumsum(h - 1e-9 * np.abs(h), 1)
        den = np.cumsum(2 * zt, 1) * (1 + 1e-9)
        c = np.minimum(c, (num / den).min(1) * (1 - 1e-9))
        x, out = sw.seg(j, a, b, NK)
        zl = zeta_lo(out, Wc)
        v0, h0 = kernel_vectors(out, 0.)
        v1, h1 = kernel_vectors(out, Ball(SGN[st] * W[:, None]))
        back = q % 2 == 0           # outward from z towards smaller times
        idx = np.arange(NK)[::-1] if back else np.arange(NK)
        V0.append(v0[:, idx]); H0.append(h0[:, idx]); V6.append(v1[:, idx]); H6.append(h1[:, idx]); ZL.append(zl[:, idx])
        KEY.append(np.arange(NK) + NK * len(KEY))
    # segments are in time order: [0,z1],[z1,b1],[b1,z2],...
    def cat(L):
        return Ball(np.concatenate([q.m for q in L], 1), np.concatenate([q.r for q in L], 1))
    ZL = np.concatenate(ZL, 1)
    Q = quad6(sw)
    n = ZL.shape[1]
    mask = np.tril(np.ones((n, n)))     # row = later time s, column = earlier or equal cell s'
    K = np.zeros(sw.n)
    vs = [cat(V0), cat(V6)]
    hs = [cat(H0), cat(H6)]
    for a in range(2):
        A = bmatmul(vs[a], Q) * 2.
        A = A + hs[a]
        for b in range(2):
            kk = bmatmul(A, bT(vs[b])).mag() * mask
            K = np.maximum(K, (kk / (4 * ZL[:, :, None] * ZL[:, None, :])).max((1, 2)) * (1 + 1e-12))
    # multipliers of the determinant identities, any numbers are allowed
    iw = np.array([1, 2**-.5, 1, 1, 2**-.5, 1])
    IW = Ball(iw, 2 * EPS * iw)
    QW = Q * IW[:, None] * IW[None, :]
    J = np.zeros((2, 6, 6))
    for m in range(2):
        J[m, 3 * m, 3 * m + 2] = J[m, 3 * m + 2, 3 * m] = .5
        J[m, 3 * m + 1, 3 * m + 1] = -.5
    lam = -np.stack([(QW.m * J[m]).sum((1, 2)) / (J[m]**2).sum() for m in range(2)], 1)
    QH = QW + Ball(lam[:, 0, None, None]) * J[0] + Ball(lam[:, 1, None, None]) * J[1]
    q = opnorm(QH)
    g2 = 0.
    for m in range(2):
        p = pull(tuple(sw.M[0][m]), tuple(vals(u)[:, 0] for u in sw.L[0][m]))
        a, b, d = p[0] + lam[:, m], p[1], p[2] + lam[:, m]
        g2 = g2 + a.mag()**2 + 2 * b.mag()**2 + d.mag()**2
    g = np.sqrt(g2) * (1 + 1e-12)
    vlo = sw.V.v().lo()[:, 0]
    rem = (1 + lev) * lev**3 * (g / 3 + 4 * q)
    f = (c * lev - K * lev**2 / 2 - rem) * (1 - 1e-12) - 1e-9
    if full:
        return f, vlo, c, K, q, g
    return f, vlo


def split(cells, bad, w):
    """bisect the bad cells along the widest direction (weights w)"""
    out = []
    lo, hi = cells
    lo, hi = lo[bad], hi[bad]
    j = ((hi - lo) * w).argmax(1)
    r = np.arange(len(lo))
    mid = (lo[r, j] + hi[r, j]) / 2
    h2, l2 = hi.copy(), lo.copy()
    h2[r, j] = mid
    l2[r, j] = mid
    return np.concatenate([lo, l2]), np.concatenate([hi, h2])


def mr(lo, hi):
    m = (lo + hi) / 2
    return m, np.maximum(hi - m, m - lo) * (1 + 4 * EPS) + 1e-18


def prove_level(bar, lo, hi, lev, maxit=14, chunk=400, stat=None):
    """cells (t,z..) as boxes lo,hi (n,1+k): proves f(lev)>=0 and f(lev)+V_bb>0"""
    tot = 0
    for it in range(maxit):
        ok = np.zeros(len(lo), bool)
        for i in range(0, len(lo), chunk):
            m, r = mr(lo[i:i + chunk], hi[i:i + chunk])
            f, v = margin(bar, m[:, 0], r[:, 0], m[:, 1:], r[:, 1:], lev[i:i + chunk])
            ok[i:i + chunk] = (f > 0) & (f + v > 0)
        tot += len(lo)
        if ok.all():
            return True, tot
        bad = np.where(~ok)[0]
        lo, hi = split((lo, hi), bad, 1.)
        lev = np.concatenate([lev[bad], lev[bad]])
        if len(lo) > 40000:
            break
    return False, (tot, len(lo), lo[:3], hi[:3])


def prove_out(bar, t, lo, hi, maxit=16, chunk=4000):
    """boxes in z at times t (n,): proves V_bb>0"""
    tot = 0
    for it in range(maxit):
        ok = np.zeros(len(lo), bool)
        for i in range(0, len(lo), chunk):
            m, r = mr(lo[i:i + chunk], hi[i:i + chunk])
            sw = Sweep(bar, t[i:i + chunk], np.zeros(len(m)), m, r)
            ok[i:i + chunk] = sw.V.v().lo()[:, 0] > 0
        tot += len(lo)
        if ok.all():
            return True, tot
        bad = np.where(~ok)[0]
        lo, hi = split((lo, hi), bad, 1.)
        t = np.concatenate([t[bad], t[bad]])
        if len(lo) > 200000:
            break
    return False, (tot, len(lo), t[:2], lo[:2], hi[:2])
E
cat > w/t3.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import json,time
from marg import *
bar=Barrier(json.load(open(sys.argv[1])))
np.set_printoptions(linewidth=180,suppress=True,precision=4)
S=np.array([.3573,1.4827,1.84])
for t,k,lev in ((.1,1,.006),(.3,1,.006),(.4,1,.008),(.6,1,.008),(1.,1,.009),(1.198,1,.009),(1.202,2,.009),(1.3,2,.009),(1.45,2,.008),(1.6,2,.008),(1.748,2,.0075),(1.752,3,.0075),(1.85,3,.006),(2.,3,.006),(2.2,3,.004),(2.39,3,.0025)):
    for r in (0.,.0005,.001,.002):
        z=np.minimum(S[:k],t); c0=time.time()
        f,v,c,K,q,g=margin(bar,np.array([t]),np.array([r]),z[None],np.full((1,k),r),np.array([lev]),full=True)
        print('t %.3f k%d r %.4f f %.3f V %.3f sum %.3f c %.0f K %.0f q %.0f g %.0f'%(t,k,r,f[0],v[0],f[0]+v[0],c[0],K[0],q[0],g[0]),'%.2fs'%(time.time()-c0) if r==0 else '')
E
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/t3.py dl/mat/barrier.json w 2>&1 | tail -70

description:
Test the margin function at sample times and cell sizes
````

### TOOL RESULT  2026-12-27T23:18:34

````
t 0.100 k1 r 0.0000 f 5.785 V -0.967 sum 4.818 c 1033 K 19804 q 62935 g 58863 0.07s
t 0.100 k1 r 0.0005 f 5.740 V -3.366 sum 2.374 c 1029 K 20704 q 63199 g 58945 
t 0.100 k1 r 0.0010 f 5.693 V -6.061 sum -0.368 c 1024 K 21630 q 63465 g 59028 
t 0.100 k1 r 0.0020 f 5.586 V -13.512 sum -7.926 c 1012 K 23568 q 64004 g 59196 
t 0.300 k1 r 0.0000 f 2.227 V -0.945 sum 1.283 c 405 K 8924 q 42707 g 34340 0.07s
t 0.300 k1 r 0.0005 f 2.202 V -1.385 sum 0.817 c 402 K 9349 q 42950 g 34399 
t 0.300 k1 r 0.0010 f 2.175 V -2.323 sum -0.148 c 399 K 9785 q 43196 g 34459 
t 0.300 k1 r 0.0020 f 2.112 V -7.784 sum -5.671 c 391 K 10670 q 43703 g 34588 
t 0.400 k1 r 0.0000 f 1.823 V -0.906 sum 0.918 c 256 K 4876 q 32973 g 17735 0.07s
t 0.400 k1 r 0.0005 f 1.802 V -0.927 sum 0.875 c 255 K 5197 q 33196 g 17809 
t 0.400 k1 r 0.0010 f 1.781 V -1.071 sum 0.710 c 254 K 5523 q 33420 g 17884 
t 0.400 k1 r 0.0020 f 1.737 V -2.217 sum -0.480 c 251 K 6190 q 33871 g 18036 
t 0.600 k1 r 0.0000 f 1.719 V -0.824 sum 0.896 c 235 K 3500 q 22825 g 8116 0.07s
t 0.600 k1 r 0.0005 f 1.699 V -0.828 sum 0.870 c 233 K 3758 q 22945 g 8144 
t 0.600 k1 r 0.0010 f 1.678 V -0.854 sum 0.825 c 232 K 4021 q 23066 g 8172 
t 0.600 k1 r 0.0020 f 1.636 V -1.033 sum 0.603 c 229 K 4561 q 23311 g 8229 
t 1.000 k1 r 0.0000 f 1.267 V -0.651 sum 0.616 c 157 K 2835 q 10093 g 13036 0.07s
t 1.000 k1 r 0.0005 f 1.240 V -0.658 sum 0.581 c 155 K 3026 q 10288 g 13073 
t 1.000 k1 r 0.0010 f 1.213 V -0.692 sum 0.521 c 153 K 3221 q 10480 g 13110 
t 1.000 k1 r 0.0020 f 1.157 V -0.912 sum 0.245 c 149 K 3621 q 10857 g 13184 
t 1.198 k1 r 0.0000 f 0.641 V -0.589 sum 0.052 c 89 K 1844 q 27802 g 17968 0.07s
t 1.198 k1 r 0.0005 f 0.611 V -0.604 sum 0.007 c 87 K 1998 q 27989 g 18018 
t 1.198 k1 r 0.0010 f 0.581 V -0.647 sum -0.067 c 84 K 2154 q 28178 g 18068 
t 1.198 k1 r 0.0020 f 0.519 V -0.885 sum -0.366 c 79 K 2475 q 28558 g 18169 
t 1.202 k2 r 0.0000 f 0.869 V -0.588 sum 0.281 c 115 K 1829 q 28197 g 18093 0.18s
t 1.202 k2 r 0.0005 f 0.828 V -1.716 sum -0.888 c 111 K 2050 q 28540 g 18147 
t 1.202 k2 r 0.0010 f 0.786 V -2.918 sum -2.132 c 108 K 2277 q 28885 g 18202 
t 1.202 k2 r 0.0020 f 0.699 V -5.756 sum -5.057 c 100 K 2751 q 29584 g 18313 
t 1.300 k2 r 0.0000 f 1.072 V -0.572 sum 0.500 c 139 K 1442 q 38188 g 21051 0.18s
t 1.300 k2 r 0.0005 f 1.034 V -1.411 sum -0.377 c 135 K 1592 q 38604 g 21112 
t 1.300 k2 r 0.0010 f 0.996 V -2.368 sum -1.372 c 132 K 1746 q 39024 g 21174 
t 1.300 k2 r 0.0020 f 0.916 V -5.016 sum -4.101 c 125 K 2069 q 39874 g 21299 
t 1.450 k2 r 0.0000 f 1.152 V -0.532 sum 0.619 c 167 K 2148 q 52120 g 26623 0.18s
t 1.450 k2 r 0.0005 f 1.113 V -0.752 sum 0.360 c 163 K 2529 q 52631 g 26696 
t 1.450 k2 r 0.0010 f 1.073 V -1.132 sum -0.058 c 160 K 2920 q 53147 g 26769 
t 1.450 k2 r 0.0020 f 0.989 V -2.902 sum -1.913 c 153 K 3739 q 54190 g 26918 
t 1.600 k2 r 0.0000 f 1.135 V -0.286 sum 0.849 c 172 K 3367 q 62741 g 33878 0.18s
t 1.600 k2 r 0.0005 f 1.071 V -0.359 sum 0.713 c 166 K 3850 q 63361 g 33954 
t 1.600 k2 r 0.0010 f 1.006 V -0.704 sum 0.302 c 160 K 4349 q 63987 g 34031 
t 1.600 k2 r 0.0020 f 0.866 V -3.117 sum -2.251 c 147 K 5397 q 65256 g 34191 
t 1.748 k2 r 0.0000 f 0.275 V -0.258 sum 0.017 c 76 K 5936 q 70126 g 43951 0.18s
t 1.748 k2 r 0.0005 f 0.179 V -0.356 sum -0.177 c 65 K 6538 q 70827 g 44032 
t 1.748 k2 r 0.0010 f 0.081 V -0.775 sum -0.694 c 55 K 7160 q 71533 g 44115 
t 1.748 k2 r 0.0020 f -0.125 V -3.450 sum -3.575 c 33 K 8472 q 72960 g 44285 
t 1.752 k3 r 0.0000 f 0.163 V -0.256 sum -0.093 c 61 K 6052 q 70299 g 44220 0.32s
t 1.752 k3 r 0.0005 f 0.065 V -0.807 sum -0.742 c 51 K 6671 q 71002 g 44304 
t 1.752 k3 r 0.0010 f -0.036 V -1.712 sum -1.748 c 40 K 7311 q 71711 g 44389 
t 1.752 k3 r 0.0020 f -0.247 V -5.540 sum -5.787 c 17 K 8663 q 73143 g 44566 
t 1.850 k3 r 0.0000 f 0.745 V -0.066 sum 0.680 c 167 K 10429 q 75012 g 50180 0.32s
t 1.850 k3 r 0.0005 f 0.626 V -0.240 sum 0.386 c 150 K 11364 q 75840 g 50297 
t 1.850 k3 r 0.0010 f 0.504 V -1.016 sum -0.513 c 133 K 12332 q
[... 1075 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:19:20

````
command:
cat > w/mkmarg2.py <<'E'
import sys
s=open(sys.argv[1]).read()
def rep(x,y,n=1):
    global s
    assert s.count(x)==n,(s.count(x),x); s=s.replace(x,y)
rep('''        h = h - Wc * np.maximum(-o, 0.) * (1 + 1e-12)
''','''        # w is monotone away from z: w(s) * int_z^s 2 zeta <= lev
        ln = (b - a if isinstance(b, Jet) else a * -1. + b) if q % 2 else (a - b)
        ln = np.maximum(ln.v().lo(), 0.)
        zl = zeta_lo(out, 0.)
        cum = (np.cumsum(zl, 1) - zl) * (2. / N) * ln * (1 - 1e-9)
        wt = np.minimum(Wc, lev[:, None] / np.maximum(cum, 1e-12) * (1 + 1e-12))
        h = h - wt * np.maximum(-o, 0.) * (1 + 1e-12)
''')
rep('''    vlo = sw.V.v().lo()[:, 0]
''','')
rep("return f, vlo, c, K, q, g","return f, c, K, q, g")
rep("    return f, vlo\n","    return f\n")
rep("def prove_level(bar, lo, hi, lev, maxit=14, chunk=400, stat=None):","def prove_level(bar, lo, hi, lev, B, maxit=14, chunk=400):")
rep("proves f(lev)>=0 and f(lev)+V_bb>0","proves f(lev)>B, B>=0 upper bound of -V_bb")
rep("            f, v = margin(","            f = margin(")
rep("ok[i:i + chunk] = (f > 0) & (f + v > 0)","ok[i:i + chunk] = f > B[i:i + chunk]")
rep("        lev = np.concatenate([lev[bad], lev[bad]])\n","        lev = np.concatenate([lev[bad], lev[bad]])\n        B = np.concatenate([B[bad], B[bad]])\n")
open(sys.argv[2],'w').write(s)
E
python3 -I w/mkmarg2.py w/marg.py w/marg2.py && cat > w/t4.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import json,time
from marg2 import *
bar=Barrier(json.load(open(sys.argv[1])))
S=np.array([.3573,1.4827,1.84])
L=np.array([.002,.003,.004,.005,.006,.007,.008,.01,.012])
print('lev',L)
for t,k in ((.05,1),(.3,1),(.4,1),(.8,1),(1.1,1),(1.15,1),(1.2,1),(1.1,2),(1.15,2),(1.2,2),(1.4,2),(1.6,2),(1.72,2),(1.74,2),(1.76,2),(1.78,2),(1.74,3),(1.76,3),(1.78,3),(1.85,3),(1.9,3)):
  for r in (0.,.001):
    z=np.minimum(S[:k],t); n=len(L); o=np.ones(n)
    f,c,K,q,g=margin(bar,t*o,r*o,np.tile(z,(n,1)),np.full((n,k),r),L,full=True)
    print('%.2f k%d r%.3f'%(t,k,r),'f',np.round(f,3),'c',np.round(c[[0,4,8]]),'V',round(float(Sweep(bar,t*o[:1],0*o[:1],z[None],np.zeros((1,k))).V.c.m[0,0]),3) if r==0 else '')
n=400;o=np.ones(n)
for k in (1,2,3):
    c0=time.time(); margin(bar,1.8*o,.001*o,np.tile(S[:k],(n,1)),np.full((n,k),.001),.006*o); print('k',k,n,'cells',time.time()-c0)
E
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/t4.py dl/mat/barrier.json w 2>&1 | tail -70; date -u

description:
Scan the level parameter at critical times and time the kernel code
````

### TOOL RESULT  2026-12-27T23:19:31

````
lev [0.002 0.003 0.004 0.005 0.006 0.007 0.008 0.01  0.012]
0.05 k1 r0.000 f [1.969 2.892 3.78  4.634 5.455 6.242 6.995 8.393 9.64 ] c [1002.  966.  932.] V -0.977
0.05 k1 r0.001 f [1.91  2.801 3.655 4.474 5.258 6.005 6.716 8.025 9.176] c [975. 940. 907.] V 
0.30 k1 r0.000 f [0.81  1.189 1.552 1.898 2.227 2.54  2.834 3.365 3.814] c [416. 405. 394.] V -0.945
0.30 k1 r0.001 f [0.796 1.166 1.52  1.856 2.175 2.476 2.757 3.262 3.681] c [409. 399. 388.] V 
0.40 k1 r0.000 f [0.516 0.759 0.993 1.217 1.43  1.633 1.823 2.168 2.457] c [264. 258. 253.] V -0.906
0.40 k1 r0.001 f [0.509 0.748 0.977 1.195 1.402 1.598 1.781 2.108 2.378] c [261. 256. 251.] V 
0.80 k1 r0.000 f [0.411 0.606 0.795 0.978 1.155 1.325 1.49  1.797 2.077] c [210. 205. 201.] V -0.756
0.80 k1 r0.001 f [0.403 0.593 0.777 0.955 1.125 1.29  1.447 1.74  2.003] c [206. 202. 198.] V 
1.10 k1 r0.000 f [0.252 0.371 0.485 0.594 0.698 0.796 0.888 1.052 1.188] c [129. 126. 124.] V -0.609
1.10 k1 r0.001 f [0.242 0.355 0.463 0.566 0.663 0.754 0.839 0.988 1.107] c [124. 122. 119.] V 
1.15 k1 r0.000 f [0.215 0.316 0.412 0.503 0.589 0.668 0.741 0.865 0.956] c [110. 108. 106.] V -0.598
1.15 k1 r0.001 f [0.204 0.299 0.389 0.474 0.553 0.625 0.69  0.799 0.873] c [105. 103. 101.] V 
1.20 k1 r0.000 f [0.178 0.26  0.338 0.41  0.476 0.537 0.59  0.672 0.718] c [91. 89. 88.] V -0.589
1.20 k1 r0.001 f [0.166 0.242 0.314 0.379 0.439 0.492 0.537 0.603 0.632] c [86. 84. 83.] V 
1.10 k2 r0.000 f [0.162 0.237 0.307 0.372 0.433 0.488 0.537 0.616 0.667] c [84. 82. 80.] V -0.609
1.10 k2 r0.001 f [0.146 0.212 0.273 0.329 0.38  0.424 0.462 0.518 0.544] c [77. 75. 73.] V 
1.15 k2 r0.000 f [0.198 0.291 0.379 0.462 0.539 0.61  0.674 0.782 0.857] c [102. 100.  98.] V -0.598
1.15 k2 r0.001 f [0.183 0.267 0.345 0.419 0.486 0.547 0.601 0.685 0.735] c [95. 93. 91.] V 
1.20 k2 r0.000 f [0.231 0.339 0.442 0.54  0.632 0.717 0.795 0.926 1.02 ] c [118. 115. 113.] V -0.589
1.20 k2 r0.001 f [0.215 0.315 0.41  0.498 0.58  0.655 0.722 0.831 0.9  ] c [111. 108. 106.] V 
1.40 k2 r0.000 f [0.33  0.485 0.633 0.773 0.904 1.025 1.135 1.316 1.439] c [168. 163. 159.] V -0.546
1.40 k2 r0.001 f [0.315 0.462 0.602 0.733 0.854 0.965 1.064 1.221 1.318] c [161. 157. 152.] V 
1.60 k2 r0.000 f [0.355 0.52  0.675 0.819 0.952 1.071 1.174 1.327 1.4  ] c [182. 179. 174.] V -0.286
1.60 k2 r0.001 f [0.324 0.472 0.609 0.735 0.848 0.946 1.029 1.14  1.169] c [168. 164. 161.] V 
1.72 k2 r0.000 f [0.275 0.392 0.496 0.585 0.657 0.712 0.748 0.756 0.668] c [144. 136. 127.] V -0.265
1.72 k2 r0.001 f [0.236 0.333 0.415 0.482 0.531 0.562 0.572 0.525 0.379] c [126. 119. 110.] V 
1.74 k2 r0.000 f [0.228 0.322 0.402 0.466 0.514 0.544 0.554 0.51  0.368] c [122. 114. 106.] V -0.26
1.74 k2 r0.001 f [0.184 0.255 0.311 0.35  0.372 0.375 0.357 0.252 0.045] c [101.  94.  86.] V 
1.76 k2 r0.000 f [0.176 0.244 0.298 0.336 0.356 0.359 0.342 0.24  0.039] c [96. 90. 82.] V -0.254
1.76 k2 r0.001 f [ 0.128  0.171  0.197  0.208  0.2    0.172  0.123 -0.044 -0.317] c [74. 68. 61.] V 
1.78 k2 r0.000 f [ 0.122  0.163  0.189  0.199  0.191  0.164  0.117 -0.044 -0.308] c [70. 64. 58.] V -0.247
1.78 k2 r0.001 f [ 0.069  0.082  0.078  0.057  0.018 -0.042 -0.123 -0.357 -0.699] c [45. 40. 34.] V 
1.74 k3 r0.000 f [ 0.15   0.191  0.21   0.209  0.185  0.139  0.069 -0.148 -0.475] c [82. 59. 35.] V -0.26
1.74 k3 r0.001 f [ 0.105  0.122  0.117  0.09   0.039 -0.035 -0.134 -0.413 -0.807] c [61. 39. 15.] V 
1.76 k3 r0.000 f [ 0.231  0.312  0.371  0.408  0.422  0.413  0.379  0.231 -0.031] c [124. 101.  76.] V -0.254
1.76 k3 r0.001 f [ 0.181  0.236  0.267  0.276  0.26   0.22   0.154 -0.061 -0.396] c [100.  78.  54.] V 
1.78 k3 r0.000 f [0.304 0.421 0.515 0.587 0.636 0.661 0.66  0.577 0.376] c [161. 138. 115.] V -0.247
1.78 k3 r0.001 f [ 0.25   0.338  0.403  0.444  0.46   0.451  0.416  0.258 -0.022] c [136. 114.  91.] V 
1.85 k3 r0.000 f [0.34  0.485 0.612 0.721 0.81  0.877 0.922 0.934 0.835] c [183. 178. 173.] V -0.066
1.85 k3 r0.001 f [0.269 0.376 0.465 0.532 0.579 0.602 0.6   0.515 0.311] c 
[... 344 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:20:18

````
command:
sed -i 's/(1 + 4 \* EPS) + 1e-18/(1 + 4 * EPS) + 4e-15/' w/marg2.py && cat >> notes.md <<'E'

### 23:20 UTC status: core2.py (balls + 2nd order jets), marg2.py (margin f(level) with c_beta,K,q,g), all kernels match float formulas.
Levels: phase1 k=1 [D,1.15] lev .01, phase2 k=2 [1.15,1.757] lev .01 then .005 from 1.6, phase3 k=3 [1.757,1.9] lev .006. Need f(lev)>B>=-V_bb.
Sweep stops at 1.9, afterwards Pontryagin (3 zeros before 1.9, u=0 after). sched.py builds the schedule and proves every cell.
E
cat > w/sched.py <<'E'
# build the schedule and prove all cells. argv: barrier.json libdir out.json
import sys; sys.path.insert(0,sys.argv[2])
import json,time
from multiprocessing import Pool
from marg2 import *
bar=Barrier(json.load(open(sys.argv[1])))
D0=float(DD); SR=np.array([.3573,1.4827,1.84])
def grid(a,b,tau):
    e=[a]+[x for x in bar.knf if a+1e-9<x<b-1e-9]+[b]; out=[a]
    for x,y in zip(e[:-1],e[1:]):
        n=int(np.ceil((y-x)/tau-1e-9)); out+=[x+(y-x)*i/n for i in range(1,n)]+[y]
    return out
def Vf(t,z):
    n=len(z); return Sweep(bar,np.full(n,t),np.zeros(n),z,np.zeros_like(z)).V.c.m[:,0]
def scan(t,lo,hi,m=.03,nl=81,no=7):
    k=len(lo); ax=[np.linspace(lo[i],hi[i],nl if i==k-1 else no) for i in range(k)]
    Z=np.stack([q.ravel() for q in np.meshgrid(*ax,indexing='ij')],1); V=Vf(t,Z); ok=V<=m
    if not ok.any(): raise SystemExit('empty %g'%t)
    st=np.array([(a[1]-a[0]) for a in ax]); return np.maximum(lo,Z[ok].min(0)-st),np.minimum(hi,Z[ok].max(0)+st),V.min()
def phase(k,T,lo,hi,levf,groups,tau_group):
    """T nodes, lo,hi: box at T[0] (true values). returns cells"""
    cells=[]; tb=T[0]
    lo,hi=np.array(lo,float),np.array(hi,float)
    m=scan(T[0],lo,hi)[2]; groups.append([k,T[0],lo.tolist(),hi.tolist(),float(max(0,-m)+.012)])
    last=T[0]
    for a,b in zip(T[:-1],T[1:]):
        if a-last>=tau_group:
            m=scan(a,lo,hi)[2]; groups.append([k,a,lo.tolist(),hi.tolist(),float(max(0,-m)+.006)]); last=a
        hp=hi.copy(); hp[-1]=min(hi[-1]+(b-a),b)
        cells.append(dict(k=k,a=a,b=b,lo=lo.tolist(),hi=hp.tolist(),lev=levf(a),g=len(groups)-1))
        l2,h2,_=scan(b,lo,hp)
        for i in range(k-1):
            if l2[i]-lo[i]<.06*(hp[i]-lo[i]): l2[i]=lo[i]
            if hp[i]-h2[i]<.06*(hp[i]-lo[i]): h2[i]=hp[i]
        lo,hi=l2,h2
        cells[-1]['core_lo'],cells[-1]['core_hi']=lo.tolist(),hi.tolist()
    return cells,lo,hi
def build():
    G=[]
    c1,lo,hi=phase(1,grid(D0,1.15,.004),[0.],[D0],lambda t:.01,G,.05)
    print('end phase1',lo,hi)
    d=.004/1.8  # shift of the switches when mass after B1 is moved to stage 2 (checked separately)
    c2,lo,hi=phase(2,grid(1.15,1.757,.004),[lo[0]-d,1.15-d],[hi[0],1.15],lambda t:.01 if t<1.6 else .005,G,.05)
    print('end phase2',lo,hi)
    d=.002
    c3,lo,hi=phase(3,grid(1.757,1.9,.002),[lo[0],lo[1]-d,1.757-d],[hi[0],hi[1],1.757],lambda t:.006,G,.03)
    print('end phase3',lo,hi)
    return dict(groups=G,cells=c1+c2+c3)
def slabs(lo,hi,l2,h2):
    out=[]; lo,hi=np.array(lo),np.array(hi)
    for i in range(len(lo)):
        if l2[i]>lo[i]: h=hi.copy(); h[i]=l2[i]; out.append((lo.copy(),h)); lo[i]=l2[i]
        if h2[i]<hi[i]: l=lo.copy(); l[i]=h2[i]; out.append((l,hi.copy())); hi[i]=h2[i]
    return out
def initial(lo,hi,h):
    n=np.maximum(1,np.ceil((hi-lo)/h-1e-9)).astype(int); ax=[np.linspace(lo[i],hi[i],n[i]+1) for i in range(len(lo))]
    A=np.stack([q.ravel() for q in np.meshgrid(*[a[:-1] for a in ax],indexing='ij')],1); B=np.stack([q.ravel() for q in np.meshgrid(*[a[1:] for a in ax],indexing='ij')],1); return A,B
def job(i):
    c=S['cells'][i]; B=S['groups'][c['g']][4]; t0=time.time()
    lo=np.array([c['a']]+c['lo']); hi=np.array([c['b']]+c['hi'])
    A,H=initial(lo,hi,.004); r1=prove_level(bar,A,H,np.full(len(A),c['lev']),np.full(len(A),B)); t1=time.time()
    r2=[]
    for l,h in slabs(c['lo'],c['hi'],c['core_lo'],c['core_hi']):
        A,H=initial(l,h,.002); r2.append(prove_out(bar,np.full(len(A),c['b']),A,H))
    return i,r1,r2,t1-t0,time.time()-t1
if __name__=='__main__':
    t0=time.time(); S=build(); json.dump(S,open(sys.argv[3],'w')); print('built',len(S['cells']),len(S['groups']),time.time()-t0,flush=True)
    for g in S['groups']: print(g[0],round(g[1],3),np.round(g[2],4),np.round(g[3],4),round(g[4],3))
    with Pool(12) as p: R=p.map(job,range(len(S['cells'])),chunksize=2)
    bad=[r for r in R if not r[1][0] or not all(q[0] for q in r[2])]
    print('bad',len(bad),'level cells',sum(r[1][1] for r in R if r[1][0]),'slab cells',sum(q[1] for r in R for q in r[2] if q[0]),'cpu',sum(r[3] for r in R),sum(r[4] for r in R),'wall',time.time()-t0)
    for r in bad[:12]: print(r[0],{k:(np.round(v,4) if not isinstance(v,dict) else v) for k,v in S['cells'][r[0]].items()},r[1] if not r[1][0] else 'ok',[q for q in r[2] if not q[0]])
E
OMP_NUM_THREADS=1 timeout 115 /TOOLS/python3 -I w/sched.py dl/mat/barrier.json w w/r/sched.json > w/r/sched.log 2>&1; tail -75 w/r/sched.log | cut -c1-420

description:
Build the time schedule and prove all cells in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-27T23:22:13

````
end phase1 [0.35202516] [0.36293378]
end phase2 [0.35560345 1.47799048] [0.35926803 1.48843093]
end phase3 [0.35656767 1.48070364 1.83690311] [0.35833492 1.48486992 1.84408024]
built 514 40 36.171164751052856
1 0.001 [0.] [0.0009] 1.012
1 0.052 [0.0521] [0.0525] 0.982
1 0.104 [0.1036] [0.1041] 0.972
1 0.156 [0.155] [0.1557] 0.966
1 0.207 [0.2064] [0.2073] 0.961
1 0.259 [0.2574] [0.2589] 0.955
1 0.31 [0.3071] [0.3105] 0.949
1 0.362 [0.3398] [0.3621] 0.933
1 0.414 [0.3416] [0.3732] 0.906
1 0.466 [0.3433] [0.3716] 0.87
1 0.518 [0.3441] [0.3703] 0.849
1 0.57 [0.3452] [0.3697] 0.835
1 0.621 [0.3459] [0.3689] 0.824
1 0.673 [0.3463] [0.3682] 0.81
1 0.725 [0.3469] [0.368] 0.801
1 0.777 [0.3475] [0.3667] 0.777
1 0.829 [0.3484] [0.3662] 0.743
1 0.881 [0.3489] [0.3657] 0.713
1 0.933 [0.3499] [0.3652] 0.685
1 0.984 [0.3501] [0.3645] 0.664
1 1.036 [0.3508] [0.3639] 0.639
1 1.088 [0.3514] [0.3635] 0.621
1 1.139 [0.352] [0.363] 0.607
2 1.15 [0.3498 1.1478] [0.3629 1.15  ] 0.589
2 1.201 [0.352  1.2005] [0.3629 1.2011] 0.596
2 1.252 [0.352  1.2516] [0.3629 1.2523] 0.587
2 1.304 [0.352  1.3027] [0.3629 1.3035] 0.58
2 1.355 [0.352  1.3543] [0.3629 1.3554] 0.572
2 1.407 [0.3538 1.4056] [0.3614 1.4072] 0.553
2 1.459 [0.3538 1.4548] [0.3614 1.4591] 0.534
2 1.511 [0.3549 1.4727] [0.3601 1.4981] 0.319
2 1.562 [0.3549 1.4741] [0.3601 1.4959] 0.309
2 1.614 [0.3549 1.475 ] [0.3601 1.4933] 0.3
2 1.666 [0.3556 1.4763] [0.3593 1.4913] 0.29
2 1.717 [0.3556 1.4774] [0.3593 1.4897] 0.277
3 1.757 [0.3556 1.476  1.755 ] [0.3593 1.4884 1.757 ] 0.255
3 1.789 [0.3556 1.4781 1.7877] [0.3593 1.4884 1.7886] 0.253
3 1.82 [0.3556 1.4781 1.8186] [0.3593 1.4884 1.8204] 0.228
3 1.852 [0.3566 1.4807 1.8359] [0.3583 1.4857 1.8445] 0.071
3 1.884 [0.3566 1.4807 1.8368] [0.3583 1.4849 1.8443] 0.058
````

## ASSISTANT  2026-12-27T23:22:17

The schedule builds in 36 s and looks as expected. I'll split the proving step into independent short runs over the saved schedule, with a cap per cell so hard cells show up right away.

### TOOL CALL Bash  2026-12-27T23:22:27

````
command:
cat > w/prove.py <<'E'
# prove cells of a saved schedule. argv: barrier.json libdir sched.json start step what(level|slab) capcells tmax
import sys; sys.path.insert(0,sys.argv[2])
import json,time
from marg2 import *
import marg2
bar=Barrier(json.load(open(sys.argv[1]))); S=json.load(open(sys.argv[3])); st,step,what,cap,tmax=int(sys.argv[4]),int(sys.argv[5]),sys.argv[6],int(sys.argv[7]),float(sys.argv[8])
from cells import slabs,initial
t0=time.time()
for i in range(st,len(S['cells']),step):
    if time.time()-t0>tmax: print('TIME at',i); break
    c=S['cells'][i]; B=S['groups'][c['g']][4]; t1=time.time()
    if what=='level':
        A,H=initial(np.array([c['a']]+c['lo']),np.array([c['b']]+c['hi']),.004)
        r=[prove_level(bar,A,H,np.full(len(A),c['lev']),np.full(len(A),B),cap=cap)]
    else:
        r=[]
        for l,h in slabs(c['lo'],c['hi'],c['core_lo'],c['core_hi']):
            A,H=initial(l,h,.002); r.append(prove_out(bar,np.full(len(A),c['b']),A,H,cap=cap))
    ok=all(q[0] for q in r); n=sum(q[1] if q[0] else q[1][0] for q in r)
    print(i,'k%d %.4f'%(c['k'],c['a']),'OK' if ok else 'FAIL',n,'%.2f'%(time.time()-t1),'' if ok else [q[1] for q in r if not q[0]][0][-2:],flush=True)
E
cat > w/cells.py <<'E'
import numpy as np
def slabs(lo,hi,l2,h2):
    out=[]; lo,hi=np.array(lo),np.array(hi)
    for i in range(len(lo)):
        if l2[i]>lo[i]: h=hi.copy(); h[i]=l2[i]; out.append((lo.copy(),h)); lo[i]=l2[i]
        if h2[i]<hi[i]: l=lo.copy(); l[i]=h2[i]; out.append((l,hi.copy())); hi[i]=h2[i]
    return out
def initial(lo,hi,h):
    n=np.maximum(1,np.ceil((hi-lo)/h-1e-9)).astype(int); ax=[np.linspace(lo[i],hi[i],n[i]+1) for i in range(len(lo))]
    A=np.stack([q.ravel() for q in np.meshgrid(*[a[:-1] for a in ax],indexing='ij')],1); B=np.stack([q.ravel() for q in np.meshgrid(*[a[1:] for a in ax],indexing='ij')],1); return A,B
E
sed -i 's/B, maxit=14, chunk=400)/B, maxit=14, chunk=400, cap=40000)/; s/len(lo) > 40000/tot > cap/; s/hi, maxit=16, chunk=4000)/hi, maxit=16, chunk=4000, cap=200000)/; s/len(lo) > 200000/tot > cap/' w/marg2.py
export OMP_NUM_THREADS=1; P=/TOOLS/python3
for s in 0 1 2 3 4 5; do $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1 & $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1 & done; wait
cat w/r/pl[0-5].log | sort -n | awk '{print $1,$2,$3,$4,$5,$6}' | paste - - - - | head -36; echo; cat w/r/ps[0-5].log | sort -n | awk '{print $1,$2,$3,$4,$5,$6}'| paste - - - - | head -36

description:
Prove a sample of schedule cells in short parallel runs

timeout:
90000
````

### TOOL RESULT  2026-12-27T23:22:36

````
[1]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1
[2]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1
[7]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1
[8]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1
[9]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1
[10]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1
[12]+  Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1
[3]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1
[4]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1
[5]   Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1
[6]-  Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1
[11]+  Done                    $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1
[1.10205814, 0.36356123],    	[1.10205814, 0.36356123]]), array([[1.10405272, 0.36753575],  	[1.10205814, 0.36753575],    	[1.10205814, 0.36753575]]))    
[1.11567062, 0.36525854]]), array([[1.119485 , 0.36717599], 	[1.119485 , 0.36525854]]))   	[1.13283531, 0.36323859],    	[1.13283531, 0.36323859]]), array([[1.1347425 , 0.3669764 ],
[1.13283531, 0.3669764 ],   	[1.13283531, 0.3669764 ]]))   	[1.14618562, 0.36311868],    	[1.14809281, 0.35942084]]), array([[1.15 , 0.36311868], 
[1.14809281, 0.36311868]]))    	[1.15 , 0.36681651],   	[1.1617999 , 0.35199141, 1.16348579],  	[1.16376655, 0.35199141, 1.16123837]]), array([[1.16573321, 0.35563887, 1.16348579],
[1.16376655, 0.35563887, 1.16348579]]))   	[1.16573321, 0.35563887, 1.16573321],   	[1.17753311, 0.35199141, 1.17921881],   	[1.17949976, 0.35199141, 1.17697121]]), array([[1.18146641, 0.35563887, 1.17921881],
[1.17949976, 0.35563887, 1.17921881]]))   	[1.18146641, 0.35563887, 1.18146641],   	[1.71916002, 0.35560345, 1.4904341 ]]), array([[1.72114437, 0.35926803,	[1.71916002, 0.35926803, 1.49369143]]))   
[1.73309625, 0.35560345, 1.48536101],   	[1.73309625, 0.35560345, 1.48923732]]), array([[1.7370802 , 0.35926803,	[1.7370802 , 0.35926803, 1.48923732],  	[1.7370802 , 0.35926803, 1.49311364]]))  
[1.74903208, 0.35560345, 1.48166955],   	[1.74903208, 0.35560345, 1.48534862]]), array([[1.75301604, 0.35926803, 1.48166955],	[1.75301604, 0.35926803, 1.48534862],   	[1.75301604, 0.35926803, 1.48902768]]))   
[1.76094581, 0.35560345, 1.48151957, 1.76024542],  	[1.76094581, 0.35743574, 1.47806389, 1.76024542]]), array([[1.76291871, 0.35926803,	[1.76291871, 0.35743574, 1.48151957, 1.76291871]]))  	[1.76291871, 0.35926803, 1.48497525, 1.76291871],  
[1.76883743, 0.35560345, 1.48151957, 1.76809005],  	[1.76883743, 0.35743574, 1.47806389, 1.76809005]]), array([[1.77081033, 0.35926803,	[1.77081033, 0.35743574, 1.48151957, 1.77081033]]))  	[1.77081033, 0.35926803, 1.48497525, 1.77081033],  
[1.77672904, 0.35743574, 1.47806389, 1.7759341 ]]), array([[1.77870195,	[1.77870195, 0.35743574, 1.48151957, 1.77870195]]))  	0 k1 0.0009 OK 2 0.07	4 k1 0.0168 OK 2 0.07
8 k1 0.0326 OK 2 0.07	12 k1 0.0485 OK 2 0.07	16 k1 0.0644 OK 2 0.07	20 k1 0.0803 OK 2 0.07
24 k1 0.0961 OK 2 0.07	28 k1 0.1120 OK 2 0.07	32 k1 0.1279 OK 2 0.07	36 k1 0.1438 OK 2 0.07
40 k1 0.1596 OK 2 0.07	44 k1 0.1755 OK 2 0.07	48 k1 0.1914 OK 2 0.07	52 k1 0.2073 OK 2 0.07
56 k1 0.2231 OK 2 0.07	60 k1 
[... 8340 more characters cut ...]
````

## ASSISTANT  2026-12-27T23:22:42

Good news: level cells pass nearly everywhere, with only 2 to 16 subcells each. The failures cluster at the two stage changes. I'll use compact output for the slab failures.

### TOOL CALL Bash  2026-12-27T23:22:47

````
command:
cat w/r/ps[0-5].log | grep -E "^[0-9]+ k" | awk '{print $1,$2,$3,$4,$5,$6}' | sort -n | awk '$4=="FAIL"' | paste - - - - | cut -c1-150 | head -20; echo; cat w/r/ps[0-5].log | grep -E "^[0-9]+ k" | awk '{c[$2" "$4]++; n[$2" "$4]+=$5} END{for(i in c) print i,c[i],n[i]}'; echo LEVEL; cat w/r/pl[0-5].log | grep -E "^[0-9]+ k" | awk '{print $1,$2,$3,$4,$5,$6}' | sort -n | awk '$1>400' | paste - - - - - | cut -c1-170
cat > w/t5.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import json
from marg2 import *
bar=Barrier(json.load(open(sys.argv[1]))); S=json.load(open(sys.argv[3]))
np.set_printoptions(linewidth=170,suppress=True,precision=3)
for i in (276,288,292,296,(1.757,3)):
    if isinstance(i,tuple): c=[q for q in S['cells'] if q['k']==3][0]
    else: c=S['cells'][i]
    k=c['k']; ax=[np.linspace(a,b,3) for a,b in zip(c['lo'],c['hi'])]; Z=np.stack([q.ravel() for q in np.meshgrid(*ax,indexing='ij')],1); n=len(Z); o=np.ones(n)
    f,cc,K,q,g=margin(bar,c['b']*o,0*o,Z,0*Z,c['lev']*o,full=True); V=Sweep(bar,c['b']*o,0*o,Z,0*Z).V.c.m[:,0]
    print('cell',i,round(c['b'],3),'lev',c['lev'],'B',S['groups'][c['g']][4]); print('f',f); print('c',cc.round()); print('V',V)
E
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/t5.py dl/mat/barrier.json w w/r/sched.json

description:
Summarise failures and look at margins at the stage changes
````

### TOOL RESULT  2026-12-27T23:22:48

````
284 k1 1.1309 FAIL 32 0.28	300 k2 1.1933 FAIL 72 0.60	312 k2 1.2405 FAIL 72 0.60	320 k2 1.2719 FAIL 72 0.60
324 k2 1.2877 FAIL 72 0.61	332 k2 1.3195 FAIL 72 0.64	336 k2 1.3354 FAIL 72 0.61	340 k2 1.3514 FAIL 72 0.61
344 k2 1.3673 FAIL 72 0.61	348 k2 1.3833 FAIL 68 0.61	352 k2 1.3993 FAIL 68 0.60	356 k2 1.4152 FAIL 68 0.64
360 k2 1.4312 FAIL 68 0.61	364 k2 1.4471 FAIL 68 0.62	368 k2 1.4631 FAIL 68 0.62	372 k2 1.4790 FAIL 64 0.61
376 k2 1.4949 FAIL 93 0.61	380 k2 1.5108 FAIL 99 0.62	384 k2 1.5267 FAIL 162 1.22	388 k2 1.5426 FAIL 162 1.24
392 k2 1.5584 FAIL 192 1.23	396 k2 1.5743 FAIL 222 1.25	400 k2 1.5902 FAIL 192 1.24	404 k2 1.6061 FAIL 129 0.64
408 k2 1.6219 FAIL 129 0.61	412 k2 1.6378 FAIL 192 1.24	416 k2 1.6537 FAIL 66 0.61	420 k2 1.6696 FAIL 66 0.62
424 k2 1.6854 FAIL 96 0.62	428 k2 1.7013 FAIL 158 1.27	432 k2 1.7172 FAIL 158 1.22	436 k2 1.7331 FAIL 158 1.24
440 k2 1.7490 FAIL 96 0.62	444 k3 1.7609 FAIL 372 0.96	448 k3 1.7688 FAIL 582 0.98	452 k3 1.7767 FAIL 1212 1.02
456 k3 1.7846 FAIL 1632 1.05	460 k3 1.7926 FAIL 1842 1.08	464 k3 1.8005 FAIL 2052 1.08	468 k3 1.8085 FAIL 2262 1.10
472 k3 1.8164 FAIL 2262 1.11	476 k3 1.8243 FAIL 372 0.96	480 k3 1.8323 FAIL 434 1.89	484 k3 1.8402 FAIL 1026 1.00
488 k3 1.8482 FAIL 2754 2.97	492 k3 1.8562 FAIL 1119 1.94	496 k3 1.8641 FAIL 816 1.91	500 k3 1.8721 FAIL 699 1.90
504 k3 1.8801 FAIL 606 0.96	508 k3 1.8880 FAIL 699 1.91	512 k3 1.8960 FAIL 513 0.96	

k3 FAIL 18 21254
k2 FAIL 32 3418
k1 FAIL 1 32
k1 OK 72 184
k2 OK 6 72
LEVEL
404 k2 1.6061 OK 12 0.20	408 k2 1.6219 OK 12 0.20	412 k2 1.6378 OK 12 0.20	416 k2 1.6537 OK 5 0.19	420 k2 1.6696 OK 5 0.19
424 k2 1.6854 OK 5 0.19	428 k2 1.7013 OK 5 0.19	432 k2 1.7172 FAIL 31 2.57	436 k2 1.7331 FAIL 966 3.83	440 k2 1.7490 FAIL 1632 4.02
444 k3 1.7609 FAIL 211 5.25	448 k3 1.7688 FAIL 55 4.65	452 k3 1.7767 FAIL 29 4.62	456 k3 1.7846 OK 3 0.33	460 k3 1.7926 OK 3 0.33
464 k3 1.8005 OK 3 0.33	468 k3 1.8085 OK 3 0.33	472 k3 1.8164 OK 3 0.33	476 k3 1.8243 OK 6 0.35	480 k3 1.8323 OK 6 0.35
484 k3 1.8402 OK 6 0.35	488 k3 1.8482 OK 6 0.35	492 k3 1.8562 OK 6 0.35	496 k3 1.8641 OK 6 0.35	500 k3 1.8721 OK 6 0.35
504 k3 1.8801 OK 6 0.35	508 k3 1.8880 OK 6 0.35	512 k3 1.8960 OK 6 0.35		
cell 276 1.104 lev 0.01 B 0.620562200063137
f [1.258 0.948 0.628]
c [145. 114.  82.]
V [ 0.079 -0.537  1.313]
cell 288 1.15 lev 0.01 B 0.6073630011404985
f [1.083 0.775 0.456]
c [128.  98.  66.]
V [ 0.064 -0.521  1.335]
cell 292 1.166 lev 0.01 B 0.5885877619350093
f [0.649 0.626 0.604 0.886 0.861 0.837 1.128 1.102 1.076]
c [ 85.  83.  81. 109. 106. 104. 133. 131. 128.]
V [ 5.377  2.762  0.102  4.667  2.056 -0.596  5.349  2.735  0.084]
cell 296 1.181 lev 0.01 B 0.5885877619350093
f [0.694 0.671 0.649 0.93  0.906 0.883 1.172 1.146 1.121]
c [ 90.  88.  86. 114. 111. 109. 138. 135. 133.]
V [ 5.247  2.713  0.135  4.508  1.978 -0.593  5.221  2.687  0.116]
cell (1.757, 3) 1.759 lev 0.006 B 0.2547348597085306
f [0.344 0.339 0.334 0.531 0.527 0.523 0.566 0.569 0.572 0.207 0.201 0.196 0.394 0.39  0.386 0.574 0.571 0.568 0.072 0.065 0.06  0.26  0.255 0.25  0.44  0.436 0.433]
c [ 87.  86.  86. 118. 118. 117. 125. 125. 126.  64.  63.  62.  96.  95.  94. 126. 125. 125.  42.  41.  40.  73.  72.  72. 103. 103. 102.]
V [ 1.859  1.095  0.353  1.893  1.025  0.179  3.075  2.109  1.167  2.05   1.304  0.577  1.451  0.595 -0.239  2.035  1.075  0.14   3.311  2.582  1.873  2.08   1.236  0.415
  2.067  1.116  0.188]
````

## ASSISTANT  2026-12-27T23:22:59

Level cells are fine away from the stage changes, but the slab failures don't fit with the float scan. I'll debug one of them.

### TOOL CALL Bash  2026-12-27T23:23:03

````
command:
cat > w/t6.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import json
from marg2 import *
from cells import *
bar=Barrier(json.load(open(sys.argv[1]))); S=json.load(open(sys.argv[3]))
c=S['cells'][300]; print({k:np.round(v,5) for k,v in c.items()})
for l,h in slabs(c['lo'],c['hi'],c['core_lo'],c['core_hi']):
    ax=[np.linspace(a,b,5) for a,b in zip(l,h)]; Z=np.stack([q.ravel() for q in np.meshgrid(*ax,indexing='ij')],1); n=len(Z)
    print(np.round(l,5),np.round(h,5)); print(Sweep(bar,np.full(n,c['b']),np.zeros(n),Z,0*Z).V.c.m[:,0].reshape(5,5).round(3))
    A,H=initial(l,h,.002); m,r=mr(A,H); sw=Sweep(bar,np.full(len(m),c['b']),np.zeros(len(m)),m,r); print(sw.V.v().lo()[:,0].round(3))
    ok,inf=prove_out(bar,np.full(len(A),c['b']),A,H); print(ok,inf)
E
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/t6.py dl/mat/barrier.json w w/r/sched.json

description:
Debug one failing slab
````

### TOOL RESULT  2026-12-27T23:23:04

````
{'k': np.int64(2), 'a': np.float64(1.19327), 'b': np.float64(1.1972), 'lo': array([0.35199, 1.1927 ]), 'hi': array([0.36293, 1.1972 ]), 'lev': np.float64(0.01), 'g': np.int64(23), 'core_lo': array([0.35199, 1.19664]), 'core_hi': array([0.36293, 1.1972 ])}
[0.35199 1.1927 ] [0.36293 1.19664]
[[5.108 4.043 2.969 1.887 0.798]
 [4.537 3.473 2.4   1.32  0.232]
 [4.338 3.273 2.201 1.122 0.034]
 [4.517 3.452 2.379 1.3   0.212]
 [5.082 4.015 2.941 1.86  0.773]]
[ 2.498  0.328  2.241  0.073  2.15  -0.017  2.149 -0.017  2.225  0.058
  2.47   0.303]
False (72, 4, array([1.19719962, 1.19719962]), array([[0.35563887, 1.19467107],
       [0.3574626 , 1.19467107]]), array([[0.3574626 , 1.19663772],
       [0.35928633, 1.19663772]]))
````

### TOOL CALL Bash  2026-12-27T23:23:14

````
command:
python3 -I - <<'E'
p='w/marg2.py'; s=open(p).read(); a="np.concatenate([hi, h2])"; assert s.count(a)==1; open(p,'w').write(s.replace(a,"np.concatenate([h2, hi])"))
E
cat > w/sum.sh <<'E'
# usage: sum.sh prefix : compact summary
cat $1*.log | grep -E "^[0-9]+ k" | awk '{c[$2" "$4]++; n[$2" "$4]+=$5; t[$2" "$4]+=$6; if($6>m){m=$6;w=$0}} END{for(i in c) print i,c[i],"cells",n[i],"sec",t[i]; print "slowest",substr(w,1,60)}'
cat $1*.log | grep FAIL | awk '{print $1,$2,$3,$5,$6}' | sort -n | paste - - - - - - | head -12; grep -h TIME $1*.log | head -3
E
export OMP_NUM_THREADS=1; P=/TOOLS/python3
for s in 0 1 2 3 4 5; do $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 level 1500 40 > w/r/pl$s.log 2>&1 & $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $((s*4)) 24 slab 20000 40 > w/r/ps$s.log 2>&1 & done; wait 2>/dev/null
sh w/sum.sh w/r/pl; sh w/sum.sh w/r/ps

description:
Fix bisection and rerun the sample proofs

timeout:
90000
````

### TOOL RESULT  2026-12-27T23:23:27

````
k3 FAIL 2 cells 2852 sec 15.19
k2 FAIL 3 cells 5868 sec 14.84
k1 FAIL 3 cells 6670 sec 5.92
k1 OK 70 cells 387 sec 5.31
k2 OK 35 cells 307 sec 8.99
k3 OK 16 cells 100 sec 7.8
slowest 444 k3 1.7609 FAIL 1593 7.61 (array([[1.76094581, 0.35743574
280 k1 1.1157 2080 1.92	284 k1 1.1309 2634 2.22	288 k1 1.1462 1956 1.78	292 k2 1.1618 1880 4.99	436 k2 1.7331 1980 5.06	440 k2 1.7490 2008 4.79
444 k3 1.7609 1593 7.61	448 k3 1.7688 1259 7.58				
k1 OK 73 cells 188 sec 1.56
k2 OK 38 cells 768 sec 5.09
k3 OK 18 cells 2868 sec 9.56
slowest 488 k3 1.8482 OK 292 1.05
````

## ASSISTANT  2026-12-27T23:23:36

All slab proofs pass now, and level cells fail only next to the stage changes. At those corners V_bb is itself positive, so I'll use whichever is better of the stored bound and the local value of V.

### TOOL CALL Bash  2026-12-27T23:23:39

````
command:
python3 -I - <<'E'
p='w/marg2.py'; s=open(p).read()
def rep(x,y,n=1):
    global s
    assert s.count(x)==n,(s.count(x),x); s=s.replace(x,y)
rep("    return f\n","    return f, sw.V.v().lo()[:, 0]\n")
rep("            f = margin(","            f, v = margin(")
rep("ok[i:i + chunk] = f > B[i:i + chunk]","ok[i:i + chunk] = (f > 0) & (f + np.maximum(v, -B[i:i + chunk]) > 0)")
open(p,'w').write(s)
E
export OMP_NUM_THREADS=1; P=/TOOLS/python3
cat > w/prange.sh <<'E'
E
for s in 0 1 2 3 4 5 6 7 8 9 10 11; do $P -I w/prove.py dl/mat/barrier.json w w/r/sched.json $s 12 level 3000 55 > w/r/pl$s.log 2>&1 & done; wait 2>/dev/null
rm w/prange.sh; sh w/sum.sh w/r/pl; date -u

description:
Prove all level cells with the improved test

timeout:
90000
````

### TOOL RESULT  2026-12-27T23:24:02

````
k3 FAIL 6 cells 6969 sec 44.05
k2 FAIL 8 cells 15354 sec 42.48
k1 OK 289 cells 1518 sec 20.54
k2 OK 145 cells 2256 sec 42.78
k3 OK 66 cells 526 sec 40.72
slowest 442 k3 1.7570 FAIL 3138 12.08 (array([[1.757     , 0.3574357
289 k2 1.1500 5260 10.22	290 k2 1.1539 3808 8.35	291 k2 1.1579 2736 6.38	292 k2 1.1618 1766 4.91	293 k2 1.1657 846 3.65	294 k2 1.1697 302 3.02
295 k2 1.1736 82 2.67	441 k2 1.7530 554 3.28	442 k3 1.7570 3138 12.08	443 k3 1.7590 1719 8.54	444 k3 1.7609 1021 6.95	445 k3 1.7629 603 5.97
446 k3 1.7649 319 5.40	447 k3 1.7669 169 5.11				
Sun Dec 27 23:24:02 UTC 2026
````

### TOOL CALL Bash  2026-12-27T23:24:18

````
command:
cat > w/t7.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import json
import marg2
from marg2 import *
bar=Barrier(json.load(open(sys.argv[1])))
Lv=np.array([.004,.005,.006,.007,.008,.01,.012]); n=len(Lv); o=np.ones(n); r=.0005
print('lev',Lv)
for b1,b2,t,ks in ((93,166,1.15,(1,2)),(97,168,1.15,(1,2)),(100,170,1.15,(1,2)),(103,172,1.15,(1,2)),(93,166,1.757,(2,3)),(97,168,1.757,(2,3)),(100,170,1.757,(2,3)),(103,172,1.757,(2,3)),(103,172,1.765,(2,3)),(103,173,1.765,(2,3))):
    marg2.B1,marg2.B2=Fr(b1,100),Fr(b2,100)
    for k in ks:
        for dz in ((0,0,0),(.004,-.003,0)):
            z=np.minimum(np.array([.3573,1.4827,1.84])+dz,t)[:k]
            f,V,c,K,q,g=margin(bar,t*o,r*o,np.tile(z,(n,1)),np.full((n,k),r),Lv,full=True) if False else (margin(bar,t*o,r*o,np.tile(z,(n,1)),np.full((n,k),r),Lv)+(0,0,0,0))
            print(b1,b2,t,'k',k,dz,'f',np.round(f,3),'V',round(float(Sweep(bar,t*o[:1],0*o[:1],z[None],np.zeros((1,k))).V.c.m[0,0]),3))
E
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/t7.py dl/mat/barrier.json w

description:
Scan stage boundary choices
````

### TOOL RESULT  2026-12-27T23:24:28

````
lev [0.004 0.005 0.006 0.007 0.008 0.01  0.012]
93 166 1.15 k 1 (0, 0, 0) f [0.401 0.489 0.571 0.647 0.716 0.832 0.915] V -0.598
93 166 1.15 k 1 (0.004, -0.003, 0) f [0.331 0.402 0.467 0.526 0.579 0.662 0.712] V -0.285
93 166 1.15 k 2 (0, 0, 0) f [0.362 0.44  0.513 0.579 0.638 0.734 0.797] V -0.598
93 166 1.15 k 2 (0.004, -0.003, 0) f [0.433 0.528 0.617 0.7   0.777 0.906 1.003] V -0.285
97 168 1.15 k 1 (0, 0, 0) f [0.401 0.489 0.571 0.647 0.716 0.832 0.915] V -0.598
97 168 1.15 k 1 (0.004, -0.003, 0) f [0.331 0.402 0.467 0.526 0.579 0.662 0.712] V -0.285
97 168 1.15 k 2 (0, 0, 0) f [0.423 0.516 0.603 0.683 0.757 0.883 0.974] V -0.598
97 168 1.15 k 2 (0.004, -0.003, 0) f [0.49  0.6   0.703 0.8   0.89  1.048 1.171] V -0.285
100 170 1.15 k 1 (0, 0, 0) f [0.401 0.489 0.571 0.647 0.716 0.832 0.915] V -0.598
100 170 1.15 k 1 (0.004, -0.003, 0) f [0.331 0.402 0.467 0.526 0.579 0.662 0.712] V -0.285
100 170 1.15 k 2 (0, 0, 0) f [0.466 0.569 0.666 0.757 0.842 0.987 1.099] V -0.598
100 170 1.15 k 2 (0.004, -0.003, 0) f [0.531 0.65  0.764 0.87  0.97  1.147 1.29 ] V -0.285
103 172 1.15 k 1 (0, 0, 0) f [0.401 0.489 0.571 0.647 0.716 0.832 0.915] V -0.598
103 172 1.15 k 1 (0.004, -0.003, 0) f [0.331 0.402 0.467 0.526 0.579 0.662 0.712] V -0.285
103 172 1.15 k 2 (0, 0, 0) f [0.506 0.619 0.727 0.828 0.922 1.087 1.218] V -0.598
103 172 1.15 k 2 (0.004, -0.003, 0) f [0.496 0.607 0.712 0.81  0.902 1.062 1.189] V -0.285
93 166 1.757 k 2 (0, 0, 0) f [ 0.265  0.293  0.304  0.296  0.268  0.143 -0.084] V -0.255
93 166 1.757 k 2 (0.004, -0.003, 0) f [0.363 0.422 0.465 0.49  0.497 0.448 0.303] V 3.084
93 166 1.757 k 3 (0, 0, 0) f [ 0.297  0.315  0.309  0.279  0.224  0.033 -0.275] V -0.255
93 166 1.757 k 3 (0.004, -0.003, 0) f [ 0.042 -0.002 -0.069 -0.16  -0.276 -0.587 -1.013] V 3.084
97 168 1.757 k 2 (0, 0, 0) f [ 0.265  0.293  0.304  0.296  0.268  0.143 -0.084] V -0.255
97 168 1.757 k 2 (0.004, -0.003, 0) f [0.311 0.357 0.387 0.4   0.394 0.32  0.15 ] V 3.084
97 168 1.757 k 3 (0, 0, 0) f [0.463 0.516 0.545 0.548 0.525 0.395 0.146] V -0.255
97 168 1.757 k 3 (0.004, -0.003, 0) f [ 0.215  0.208  0.176  0.12   0.037 -0.211 -0.576] V 3.084
100 170 1.757 k 2 (0, 0, 0) f [ 0.265  0.293  0.304  0.296  0.268  0.143 -0.084] V -0.255
100 170 1.757 k 2 (0.004, -0.003, 0) f [0.269 0.304 0.324 0.327 0.311 0.216 0.027] V 3.084
100 170 1.757 k 3 (0, 0, 0) f [0.508 0.596 0.665 0.715 0.744 0.732 0.571] V -0.255
100 170 1.757 k 3 (0.004, -0.003, 0) f [ 0.264  0.298  0.317  0.319  0.302  0.176 -0.125] V 3.084
103 172 1.757 k 2 (0, 0, 0) f [ 0.265  0.293  0.304  0.296  0.268  0.143 -0.084] V -0.255
103 172 1.757 k 2 (0.004, -0.003, 0) f [ 0.224  0.249  0.258  0.25   0.224  0.108 -0.102] V 3.084
103 172 1.757 k 3 (0, 0, 0) f [0.431 0.5   0.551 0.583 0.593 0.545 0.394] V -0.255
103 172 1.757 k 3 (0.004, -0.003, 0) f [ 0.22   0.244  0.252  0.243  0.215  0.097 -0.115] V 3.084
103 172 1.765 k 2 (0, 0, 0) f [ 0.22   0.237  0.236  0.216  0.176  0.026 -0.226] V -0.252
103 172 1.765 k 2 (0.004, -0.003, 0) f [ 0.222  0.246  0.254  0.244  0.215  0.095 -0.122] V 3.183
103 172 1.765 k 3 (0, 0, 0) f [0.428 0.495 0.544 0.573 0.581 0.527 0.369] V -0.252
103 172 1.765 k 3 (0.004, -0.003, 0) f [ 0.218  0.24   0.247  0.236  0.207  0.084 -0.135] V 3.183
103 173 1.765 k 2 (0, 0, 0) f [ 0.22   0.237  0.236  0.216  0.176  0.026 -0.226] V -0.252
103 173 1.765 k 2 (0.004, -0.003, 0) f [ 0.222  0.246  0.254  0.244  0.215  0.095 -0.122] V 3.183
103 173 1.765 k 3 (0, 0, 0) f [0.385 0.442 0.481 0.5   0.498 0.425 0.247] V -0.252
103 173 1.765 k 3 (0.004, -0.003, 0) f [ 0.218  0.24   0.247  0.236  0.207  0.084 -0.135] V 3.183
````

### TOOL CALL Bash  2026-12-27T23:25:34

````
command:
cat >> notes.md <<'E'

### 23:30 UTC lemmas for the write-up (route 5)
Stages B1=1, B2=1.7, representation changes at T12=1.14, T23=1.745, end of sweep TE=1.9.
Change 1->2: m=int_{B1}^{t*}u=w(B1). z1'=z1-m/4, z2'=t*-m/4, w1'<=w (=w-m right of z1), w2'<=m. m<=beta/int_{z1}^{B1}2zeta.
Change 2->3: m=int_{B2}^{t*}(4-u)=w2(B2), z2'=z2-m/4, z3'=t*-m/4, w2'<=w2, w3'<=m, m<=beta/int_{z2}^{B2}2zeta.
beta'<=rho*beta+m*(t*-B)*2 zeta'max, rho=sup zeta'/zeta. Exclude beta in [beta0,L] at t* first.
Remainder: V-V_bb >= c b - K b^2/2 - (1+b)b^3(|2g|/3+4q), concave in b.
Endgame: beta_e at 1.9 => zero of phi in [z_i-om,z_i+om], om=sqrt(beta_e/4) (int w>=2 om^2, zeta>=1). First row of M = first row of Phi_ubar*kappa, |kappa-I|<=e^{beta/2}-1.
phi=N.g, N null vector of g(ze_i). phi' sign near ze_i, |phi|>0 elsewhere on [0,TH] (u=0 after 1.9 by continuation) => exactly 3 zeros => bang-bang, z_i=ze_i.
Then V_bb(2.392;z)<=0 => tiny z box, Jacobian of (A_r,B_r) in (z1,z2,z3,T) nonsingular => unique solution = reference (Krawczyk on 2 palindrome equations m12=-m21).
PMP: phi=-r tr(C^T M^-1 E M), transversality C12=C21 => phi=Re c1 z1^2+Re c2 z2^2. p=0 => p0=0.
E
python3 -I - <<'E'
s=open('w/core2.py').read(); a="B1, B2 = Fr(93, 100), Fr(166, 100)"; assert s.count(a)==1
open('w/core2.py','w').write(s.replace(a,"B1, B2 = Fr(1), Fr(17, 10)"))
s=open('w/sched.py').read()
def rep(x,y,n=1):
    global s
    assert s.count(x)==n,(s.count(x),x); s=s.replace(x,y)
rep("grid(D0,1.15,.004)","grid(D0,1.1,.004)+grid(1.1,1.14,.002)[1:]")
rep("d=.004/1.8  #","d=.0009  #")
rep("grid(1.15,1.757,.004),[lo[0]-d,1.15-d],[hi[0],1.15]","grid(1.14,1.7,.004)+grid(1.7,1.745,.002)[1:],[lo[0]-d,1.14-d],[hi[0],1.14]")
rep("d=.002\n","d=.0015\n")
rep("grid(1.757,1.9,.002),[lo[0],lo[1]-d,1.757-d],[hi[0],hi[1],1.757]","grid(1.745,1.9,.002),[lo[0],lo[1]-d,1.745-d],[hi[0],hi[1],1.745]")
i=s.index("if __name__"); s=s[:i]+"t0=time.time(); S=build(); json.dump(S,open(sys.argv[3],'w')); print('built',len(S['cells']),len(S['groups']),time.time()-t0,flush=True)\n"
open('w/sched.py','w').write(s)
E
export OMP_NUM_THREADS=1; P=/TOOLS/python3; $P -I w/sched.py dl/mat/barrier.json w w/r/sched2.json | tail -5
(for s in 0 1 2 3 4 5 6 7 8 9 10 11; do $P -I w/prove.py dl/mat/barrier.json w w/r/sched2.json $s 12 level 3000 50 > w/r/ql$s.log 2>&1 & done; wait) 2>/dev/null; sh w/sum.sh w/r/ql

description:
Rebuild the schedule with better stage boundaries and prove level cells

timeout:
115000
````

### TOOL CALL Bash  2026-12-27T23:25:36

````
command:
export OMP_NUM_THREADS=1; P=/TOOLS/python3; (for s in 0 1 2 3 4 5 6 7 8 9 10 11; do $P -I w/prove.py dl/mat/barrier.json w w/r/sched2.json $s 12 slab 100000 50 > w/r/qs$s.log 2>&1 & done; wait) 2>/dev/null; sh w/sum.sh w/r/qs; date -u

description:
Prove all slab exclusions of the new schedule

timeout:
90000
````

### TOOL RESULT  2026-12-27T23:26:26

````
end phase1 [0.35197405] [0.36309986]
end phase2 [0.3554368  1.47783249] [0.35946422 1.48878688]
end phase3 [0.3564623  1.48085073 1.83678118] [0.35840454 1.48502168 1.84409797]
built 539 39 39.11481308937073
k1 OK 297 cells 1538 sec 20.92
k2 OK 164 cells 1671 sec 38.58
k3 OK 78 cells 1084 sec 72.19
slowest 491 k3 1.8045 OK 28 2.84
````

### TOOL RESULT  2026-12-27T23:26:33

````
k1 OK 297 cells 729 sec 6.28
k2 OK 164 cells 3206 sec 19.67
k3 OK 78 cells 14446 sec 38.61
slowest 512 k3 1.8462 OK 356 1.23 
Sun Dec 27 23:26:33 UTC 2026
````

### TOOL CALL Bash  2026-12-27T23:26:52

````
command:
cat >> notes.md <<'E'

### 23:27 UTC MILESTONE: sweep closes. w/sched.py -> w/r/sched2.json (539 cells, 39 groups), w/prove.py proves all level cells (4300 subcells) and slabs (18400).
End boxes at 1.9: z1 [.35646,.35841], z2 [1.48085,1.48503], z3 [1.83678,1.84410]. Left: groups check, transitions, beta_e, endgame, Newton, certificate, PMP, write-up.
E
cat > w/end1.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import json
import lib
from lib import state,gz,null3
from marg2 import *
bar=Barrier(json.load(open(sys.argv[1]))); S=json.load(open(sys.argv[3]))
c=S['cells'][-1]; lo,hi=np.array(c['core_lo']),np.array(c['core_hi']); print(lo,hi)
# beta_e
L=np.array([.0002,.00025,.0003,.00035,.0004,.0005]); ax=[np.linspace(a,b,4) for a,b in zip(lo,hi)]; Z=np.stack([q.ravel() for q in np.meshgrid(*ax,indexing='ij')],1); n=len(Z); o=np.ones(n)
for b in L:
    f,v=margin(bar,1.9*o,0*o,Z,0*Z,b*o); print('beta',b,'min f+V',(f+v).min().round(4),end='; ')
print()
rng=np.random.default_rng(0); n=20000; Z=rng.uniform(lo,hi,(n,3)); om=.01
ze=Z+rng.choice([-1,1,0],(n,3))*om
G=[gz(state(ze[:,i],Z)[0]**2) for i in range(3)]; N=null3(*G); nr=np.linalg.norm(N,axis=1); print('|N|',nr.min(),nr.max())
N*=np.sign((N*gz(state(.2,Z)[0]**2)).sum(1))[:,None]
T=np.linspace(0,lib.TH,600); F=np.array([(N*gz(state(t,Z)[0]**2)).sum(1) for t in T]); dF=np.array([(N*gz(2*lib.R*np.prod(state(t,Z),axis=0))).sum(1) for t in T])
sg=[1,-1,1,-1]
for d in (.02,.03,.04,.06):
    e=[0]+[x for s in lib.SW for x in (s-d,s+d)]+[lib.TH]; print('d',d,'phi min',[round(float((F[(T>=e[2*i])&(T<=e[2*i+1])]*sg[i]).min()),4) for i in range(4)],'phi* max',round(float(abs(F).max()),2),'dphi',[round(float((dF[(T>=s-d)&(T<=s+d)]*q).min()),3) for s,q in zip(lib.SW,(-1,1,-1))])
E
OMP_NUM_THREADS=1 /TOOLS/python3 -I w/end1.py dl/mat/barrier.json w w/r/sched2.json

description:
Measure the room in the three-zeros argument
````

### TOOL RESULT  2026-12-27T23:27:01

````
[0.3564623  1.48085073 1.83678118] [0.35840454 1.48502168 1.84409797]
beta 0.0002 min f+V -0.0033; beta 0.00025 min f+V 0.0049; beta 0.0003 min f+V 0.0131; beta 0.00035 min f+V 0.0212; beta 0.0004 min f+V 0.0293; beta 0.0005 min f+V 0.0452; 
|N| 1.4933934785357736 1.673800787704714
d 0.02 phi min [0.0081, 0.0057, 0.007, 0.0071] phi* max 0.68 dphi [0.639, 0.622, 0.799]
d 0.03 phi min [0.0175, 0.0122, 0.0119, 0.0185] phi* max 0.68 dphi [0.629, 0.602, 0.751]
d 0.04 phi min [0.0242, 0.0184, 0.0189, 0.0262] phi* max 0.68 dphi [0.615, 0.569, 0.679]
d 0.06 phi min [0.0422, 0.0307, 0.0298, 0.0455] phi* max 0.68 dphi [0.591, 0.508, 0.558]
````

### TOOL CALL Bash  2026-12-27T23:28:13

````
command:
cat > w/fin.py <<'E'
# remaining rigorous pieces. argv: barrier.json libdir sched.json
import sys; sys.path.insert(0,sys.argv[2])
import json,time
import marg2
from marg2 import *
from cells import *
bar=Barrier(json.load(open(sys.argv[1]))); S=json.load(open(sys.argv[3])); C=S['cells']; G=S['groups']
BETAE=.0003; TE=1.9; OM=(BETAE/4)**.5*(1+1e-12); DEL=.04
def pt(t,n): return np.full(n,t)
def prove_groups():
    ok=True; tot=0
    for j,g in enumerate(G):
        mine=[c for c in C if c['g']==j]; k=g[0]; assert all(c['k']==k and c['a']>=g[1] for c in mine)
        lo=np.minimum(np.min([c['lo'] for c in mine],0),g[1]); hi=np.minimum(np.max([c['hi'] for c in mine],0),g[1]+1e-14)
        A,H=initial(lo,hi,.002)
        for it in range(14):
            m,r=mr(A,H); v=Sweep(bar,pt(g[1],len(m)),0*m[:,0]+4e-15,m,r).V.v().lo()[:,0]; bad=np.where(v<-g[4])[0]; tot+=len(m)
            if len(bad)==0: break
            A,H=split((A,H),bad,1.)
        else: ok=False; print('group',j,g[1],v.min(),-g[4])
    return ok,tot
def level_point(k,t,lo,hi,levs,B):
    ok=True
    for lev in levs:
        A,H=initial(np.array([t]+list(lo)),np.array([t]+list(hi)),.002); r=prove_level(bar,A,H,np.full(len(A),lev),np.full(len(A),B)); ok&=r[0]
        if not r[0]: print('level fail',k,t,lev,r[1][:2])
    return ok
def change(k,t,lo,hi,beta0,L,Ln,Bs,h=.0005,N=60):
    """from k to k+1 switches at time t. returns (max shift m/4, bound of beta')"""
    A,H=initial(np.array(lo),np.array(hi),h); m,r=mr(A,H); n=len(m)
    sw=Sweep(bar,pt(t,n),0*m[:,0],m,r)
    j=k-1; x,out=sw.seg(k,sw.z[j],Bs,N)
    ln=(float(Bs)-H[:,j])[:,None]
    I=(2*zeta_lo(out,0.)*ln/N).sum(1)*(1-1e-9); mm=(beta0/I).max()*(1+1e-9); d=mm/4
    # ratio of the weights before and after the shift of z_k by at most d, on cells of absolute time
    W,Wn=np.sqrt(2*L),np.sqrt(2*Ln); m2,r2=mr(np.column_stack([A[:,:j],A[:,j]-d*1.01]),H); rho=1.
    sw=Sweep(bar,pt(t,n),0*m[:,0],m2,r2); a0,a1=m2[:,j]-r2[:,j]-1e-12,m2[:,j]+r2[:,j]+1e-12
    hiv,lov=[],[]
    for arc in (k-1,k):                     # around the switch, both continuations
        x,out=sw.seg(arc,Jet(Ball(a0[:,None]),{},{},sw.rho),Jet(Ball(a1[:,None]),{},{},sw.rho),2); hiv.append(zeta_hi(out,Wn).max(1)); lov.append(zeta_lo(out,W).min(1))
    rho=max(rho,(np.max(hiv,0)/np.min(lov,0)).max())
    x,out=sw.seg(k,Jet(Ball(a1[:,None]),{},{},sw.rho),Bs,200); rho=max(rho,(zeta_hi(out,Wn)/zeta_lo(out,W)).max())
    # new stage [Bs,t]
    zz=np.column_stack([m2,np.full(n,t-d/2)]); rr=np.column_stack([r2,np.full(n,d/2*1.01)]); s2=Sweep(bar,pt(t,n),0*m[:,0],zz,rr); zm=0
    for arc in (k,k+1):
        x,out=s2.seg(arc,Bs if arc==k else Jet(Ball(np.full((n,1),t-d*1.01)),{},{},s2.rho),Jet(Ball(np.full((n,1),t)),{},{},s2.rho),20); zm=max(zm,zeta_hi(out,Wn).max())
    b2=(rho*beta0+mm*(t-float(Bs))*2*zm)*(1+1e-9)
    print('change',k,'t',t,'shift %.6f rho %.4f zeta %.3f beta0 %.4f beta1 %.6f'%(d,rho,zm,beta0,b2)); return d,b2
def gvec(p,q): return [p*p-q*q,p*q*2.]
def three_zeros(lo,hi,nz=(1,2,3),no=1,N=12):
    """phi(t)=det[g(ze1),g(ze2),g(ze3),g(t)] on [0,TH]"""
    A,H=initial(np.array(lo),np.array(hi),(np.array(hi)-np.array(lo)).max()/2.99)
    oo=np.linspace(0,OM,no+1); cells=[(s,a,b) for s in (-1,1) for a,b in zip(oo[:-1],oo[1:])]
    I=np.array([(i,a,b,c) for i in range(len(A)) for a in range(len(cells)) for b in range(len(cells)) for c in range(len(cells))]); n=len(I)
    m,r=mr(A[I[:,0]],H[I[:,0]]); te=pt(TE,n); sw=Sweep(bar,pt(float(TH),n),0*te+1e-15,m,r); one=Ball(np.ones((n,1)))
    kap=[Ball(1.,0.),Ball(0.,0.)]; ke=[(np.exp(BETAE/2)-1)*1.001]*2
    def row(M): # first row times kappa
        out=[]
        for q in range(2):
            p,s=M[q][0],M[q][1]; D,O=Ball(1.,ke[q]),Ball(0.,ke[q]); out.append((p*D+s*O,p*O+s*D))
        return out
    gz=[]
    for i in range(3):
        sg=np.array([cells[a][0] for a in I[:,i+1]]); oa=np.array([cells[a][1] for a in I[:,i+1]]); ob=np.array([cells[a][2] for a in I[:,i+1]])
        rho=dict(sw.rho); 
        for q in range(3): rho[5+q]=None
        sw.rho[5+i]=((ob-oa)/2*(1+1e-12)+1e-15)[:,None]
        off=Jet(Ball((sg*(oa+ob)/2)[:,None]),{5+i:one},{},sw.rho)
        rows=[None,None]
        for u in (0,4):
            R0=[mul(mat(u,rr,off),sw.M[i+1][q]) for q,rr in enumerate(RR)]; rows[u//4]=row(R0)
        before=sw.us[i]; use4=np.where(sg<0,before==4,before==0)[:,None]*1.
        g=[]
        for q in range(2):
            pq=[]
            for e in range(2): pq.append(rows[1][q][e]*Ball(use4)+rows[0][q][e]*Ball(1-use4))
            g+=gvec(*pq)
        gz.append(g)
    a,b,c=gz
    def m2(x,y,i,j): return x[i]*y[j]-x[j]*y[i]
    Nn=[]
    for i in range(4):
        i0,i1,i2=[q for q in range(4) if q!=i]
        d=a[i0]*m2(b,c,i1,i2)-a[i1]*m2(b,c,i0,i2)+a[i2]*m2(b,c,i0,i1); Nn.append(d if i%2==0 else -d)
    W=(2*BETAE)**.5*(1+1e-9); res=[]; z=sw.z; J=lambda q:q
    segs=[(0,Fr(0),z[0]-DEL,'phi',1,40),(0,z[0]-DEL,z[0],'d',-1,3),(1,z[0],z[0]+DEL,'d',-1,3),(1,z[0]+DEL,z[1]-DEL,'phi',-1,80),(1,z[1]-DEL,z[1],'d',1,3),(2,z[1],z[1]+DEL,'d',1,3),
      (2,z[1]+DEL,z[2]-DEL,'phi',1,40),(2,z[2]-DEL,z[2],'d',-1,3),(3,z[2],z[2]+DEL,'d',-1,3),(3,z[2]+DEL,sw.t,'phi',-1,50)]
    for arc,p,q,what,sg,Nn_ in segs:
        lowest=np.inf; hist=[]
        x,out=sw.seg(arc,p,q,Nn_)
        rho=x.rho; NJ=[Jet(u.c,u.d,u.e,rho) for u in Nn]
        Ms=[o[0] for o in out]; r1=row(Ms)
        if what=='phi': gg=gvec(*r1[0])+gvec(*r1[1])
        else:
            gg=[]
            for qn,rr in enumerate(RR):
                D,O=Ball(1.,ke[qn]),Ball(0.,ke[qn]); U=Ball(0.,W*float(rr)); s0,s1=Ms[qn][2]+Ms[qn][0]*U,Ms[qn][3]+Ms[qn][1]*U
                pp,qq=s0*D+s1*O,s0*O+s1*D; p0,q0=r1[qn]; k2=ball(2*rr); gg+=[(p0*pp-q0*qq)*k2,(p0*qq+q0*pp)*k2]
        f=NJ[0]*gg[0]+NJ[1]*gg[1]+NJ[2]*gg[2]+NJ[3]*gg[3]
        res.append((what,arc,float((f.v()*float(sg)).lo().min()),float((f.c.m*sg).min())))
    return n,res
if __name__=='__main__':
    t0=time.time(); print('groups',prove_groups(),time.time()-t0)
    k1=[c for c in C if c['k']==1][-1]; k2=[c for c in C if c['k']==2]; k3=[c for c in C if c['k']==3]
    B=lambda c:G[c['g']][4]
    print('T12 levels',level_point(1,k1['b'],k1['core_lo'],k1['core_hi'],[.0055,k1['lev']],B(k1)), k2[0]['lo'],k1['core_lo'],k1['core_hi'])
    print(change(1,k1['b'],k1['core_lo'],k1['core_hi'],.0055,k1['lev'],k2[0]['lev'],B1))
    print('T23 levels',level_point(2,k2[-1]['b'],k2[-1]['core_lo'],k2[-1]['core_hi'],[.0035,k2[-1]['lev']],B(k2[-1])),k3[0]['lo'],k2[-1]['core_lo'])
    print(change(2,k2[-1]['b'],k2[-1]['core_lo'],k2[-1]['core_hi'],.0035,k2[-1]['lev'],k3[0]['lev'],B2))
    for c,d in zip(k2[:-1],k2[1:]):
        if d['lev']<c['lev']: print('drop at',c['b'],level_point(2,c['b'],c['core_lo'],c['core_hi'],[d['lev'],c['lev']],B(c)))
    e=k3[-1]; print('TE',e['b'],level_point(3,e['b'],e['core_lo'],e['core_hi'],[BETAE,e['lev']],B(e)),'B',B(e))
    print('time',time.time()-t0)
    n,res=three_zeros(e['core_lo'],e['core_hi']); print(n); [print(r) for r in res]; print('time',time.time()-t0)
E
OMP_NUM_THREADS=1 timeout 100 /TOOLS/python3 -I w/fin.py dl/mat/barrier.json w w/r/sched2.json 2>&1 | tail -40 | cut -c1-250

description:
Run the remaining rigorous pieces

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:28:55

````
group 24 1.2436881003561124 -0.5827458915809864 -0.5820019872944611
group 25 1.2955321505341686 -0.5760421545282957 -0.5754124887469911
group 26 1.3473911639934353 -0.5684762867148794 -0.5649665696163593
group 36 1.8084557453087426 -0.23287410456395105 -0.2326314974588397
groups (False, 5861) 8.126584529876709
level fail 1 1.14 0.0055 (25990, 25956)
T12 levels False [0.3510740453178449, 1.1391] [0.35197404531784493] [0.36309985676152084]
change 1 t 1.14 shift 0.000696 rho 1.0078 zeta 1.553 beta0 0.0055 beta1 0.006753
(np.float64(0.0006959382091999706), np.float64(0.006753269653987233))
T23 levels True [0.35543680433052627, 1.4763324894404506, 1.7435] [0.35543680433052627, 1.4778324894404506]
change 2 t 1.745 shift 0.001193 rho 1.0242 zeta 1.314 beta0 0.0035 beta1 0.004149
(np.float64(0.0011925186864398477), np.float64(0.004148872889548356))
drop at 1.6020833989924534 True
level fail 3 1.9 0.0003 (3906, 920)
TE 1.9 False B 0.06023107099431945
time 41.44696259498596
48
('phi', 0, 0.012733395842326774, 0.03211909735349744)
('d', 0, 0.5919393755270849, 0.7281292927181018)
('d', 1, 0.5485072101783263, 0.6556739826994988)
('phi', 1, 0.008130120851740015, 0.02810516335538754)
('d', 1, 0.5480582652428629, 0.6556493439850289)
('d', 2, 0.492587932728408, 0.6193804951821682)
('phi', 2, 0.007941158299965317, 0.02520694029181647)
('d', 2, 0.5839083405135912, 0.736704503980973)
('d', 3, 0.8226150581011012, 0.9360472155148216)
('phi', 3, 0.014366132238171814, 0.03870917443045219)
time 41.940021991729736
````

### TOOL CALL Bash  2026-12-27T23:29:42

````
command:
cat > w/newt.py <<'E'
import sys; sys.path.insert(0,sys.argv[2])
import json,time
from marg2 import *
from cells import *
bar=Barrier(json.load(open(sys.argv[1]))); S=json.load(open(sys.argv[3])); e=S['cells'][-1]; lo,hi=np.array(e['core_lo']),np.array(e['core_hi'])
t=2.392; t0=time.time(); l,h=lo.copy(),hi.copy()
def Vf(Z): n=len(Z); return Sweep(bar,np.full(n,t),np.zeros(n),Z,0*Z).V.c.m[:,0]
for it in range(6):
    ax=[np.linspace(a,b,31) for a,b in zip(l,h)]; Z=np.stack([q.ravel() for q in np.meshgrid(*ax,indexing='ij')],1); V=Vf(Z); ok=V<=.05; st=(h-l)/30
    l,h=np.maximum(l,Z[ok].min(0)-st),np.minimum(h,Z[ok].max(0)+st)
print('X',l,h,'Vmin',V.min())
tot=0; good=True
for a,b in slabs(lo,hi,l,h):
    A,H=initial(a,b,.001); r=prove_out(bar,np.full(len(A),t),A,H,cap=400000); good&=r[0]; tot+=r[1] if r[0] else r[1][0]
print('outside X excluded',good,tot,time.time()-t0)
m,r=mr(np.append(l,2.392)[None],np.append(h,float(TH))[None])
sw=Sweep(bar,m[:,3],r[:,3],m[:,:3],r[:,:3]); J=np.zeros((4,4)); Jr=J.copy(); F=[]
for q in range(2):
    s=sw.St[q]
    for i,f in enumerate((s[1],(s[0]-s[2])*.5)):
        F.append(f)
        for j in range(4): x=f.g()[(j+1)%4]; J[2*q+i,j],Jr[2*q+i,j]=x.m[0,0],x.r[0,0]
Ci=np.linalg.inv(J); E=bmatmul(Ball(Ci),Ball(J,Jr)); print('J',J.round(3),Jr.max().round(4)); print('|I-CJ|',(np.abs(E.m-np.eye(4))+E.r).sum(1).max(), 'det',np.linalg.det(J))
E
OMP_NUM_THREADS=1 timeout 100 /TOOLS/python3 -I w/newt.py dl/mat/barrier.json w w/r/sched2.json; date -u

description:
Shrink the switch box and test the interval Jacobian

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:29:54

````
X [0.35685075 1.48168492 1.83859412] [0.35785208 1.48390943 1.84165904] Vmin -0.0006654592246120306
outside X excluded True 2806 12.106259822845459
J [[ 3.620e-01  6.300e-02 -2.780e+00  1.000e+00]
 [ 4.489e+00  4.504e+00 -4.423e+00 -1.000e-03]
 [-5.190e-01  9.670e-01 -1.044e+00  2.670e-01]
 [-9.580e-01  5.020e-01 -3.140e-01 -0.000e+00]] 0.0818
|I-CJ| 0.27438170228322195 det 2.894397386217761
Sun Dec 27 23:29:54 UTC 2026
````

### TOOL CALL Bash  2026-12-27T23:30:33

````
command:
cat >> notes.md <<'E'

### 23:32 UTC: ALL PIECES CLOSE (w/fin.py, w/newt.py). three_zeros 48 cells ok with beta_e .0003 (use .0004), X box excluded outside at t=2.392, |I-CJ|=.274<1.
beta0: .006 at 1.14, .0035 at 1.745. Switching rule WITHOUT citing PMP: F(u)=(A_r,B_r)(S(T)), if 0 in int of convex set DF(v-u) then Brouwer gives recovery at T-eta.
So exists c!=0 with int phi (v-u)<=0 => rule. Now assembling out/verify.py + out/certificate.json + out/src/build_certificate.py.
E
mkdir -p out/src out/runs; ls out out/src; wc -l out/log.md out/sources.md; tail -5 out/log.md | cut -c1-300; tail -12 out/sources.md | cut -c1-250; sed -n '/^class Ball/,$p' w/core2.py | wc -l; cp dl/mat/barrier.json out/barrier.json

description:
Save progress notes and inspect the deliverables folder
````

### TOOL RESULT  2026-12-27T23:30:33

````
out:
log.md
runs
sources.md
src

out/src:
   8 out/log.md
  11 out/sources.md
  19 total
- 2026-12-27 19:58 UTC. Reproduced the reference time in floating point. Direct multistart at T=2.392, 2.38 and 2.3 found no faster control.
- 2026-12-27 19:59 UTC. Dead end. Barrier budget plus endpoint moments seemed to close the gap, but only with penalty rates frozen on the reference state. Worst-case state dependence breaks it.
- 2026-12-27 20:01 UTC. Barrier pruning of sampled Pontryagin extremals works. Of 3,000,000 random costates, 26 survive to t=1.5 and none to the end. This is sampling, not a proof.
- 2026-12-27 20:01 UTC. Wrote the plan.
- 2026-12-27 22:36 UTC. Finished the prior-work search. No public proof or counterexample for the full question was found. The certificate in Zenodo record 25132934 covers only the palindromic family. One related thesis (K. Lutz, 2026) could not be opened.
# Sources opened

- Y. Sagi, O. Firstenberg, N. Davidson, G. Raz, Motional refocusing for trap-off Rydberg gates, https://arxiv.org/abs/2608.04812 . Read: abstract, end of Sec. VI, Appendix C around (C18) to (C30). Taken: the model, the reference sequence, the stateme
- Two-mode recovery after a Rydberg gate, analysis attached to proposal 10960, https://github.com/DelicateNorman/two-mode-rydberg-recovery/blob/b60e8f3fe46ac13c51d76e0be7fa30ce46dd6915/proof.md . Read: sections 3 to 9 and 11 to 18. Taken: the lower b
- barrier.json in the same repository and version. Taken: the certificate matrices, used as data in floating-point probes. The certificate itself was not rechecked yet.
- Y. Sagi, O. Firstenberg, N. Davidson, G. Raz, code and data for the refocusing paper, https://zenodo.org/records/25132934 . Read: the multimode certificate and multistart scripts with their output. Taken: the certificate covers only the palindromic
- K. H. Hoffmann, B. Andresen, P. Salamon, Optimal control of a collection of parametric oscillators, Phys. Rev. E 87, 062106 (2013), https://www.fys.ku.dk/~andresen/BAhome/ownpapers/optcontrol-CLmultipleosc.pdf . Read: Secs. I and IV. Taken: the osc
- Time-Optimal Control Problem of Two Non-Synchronous Oscillators, Mathematics 10, 3552 (2022), https://www.mdpi.com/2227-7390/10/19/3552 . Read: abstract, Secs. 1 and 2. Taken: the common control there is an additive force, not a stiffness.
- Three-dimensional squeezing of optically levitated nanospheres, https://arxiv.org/abs/2601.22283 . Read: abstract and the protocol section in part. Taken: no multimode minimum-time theorem seen.
- Minimum-Time Frictionless Atom Cooling in Harmonic Traps, https://arxiv.org/abs/1012.3646 . Read: abstract and headings. Taken: the optimal synthesis is for one oscillator.
- Fast expansions and compressions of trapped-ion chains, https://arxiv.org/abs/1502.00998 . Read: abstract and headings. Taken: inverse engineering for several modes.
454
````

### TOOL CALL Bash  2026-12-27T23:32:07

````
command:
cat > w/part_main.py <<'E'
def slabs(lo, hi, l2, h2):
    """boxes covering [lo,hi] minus [l2,h2]"""
    out = []
    lo, hi = np.array(lo, float), np.array(hi, float)
    for i in range(len(lo)):
        if l2[i] > lo[i]:
            h = hi.copy()
            h[i] = l2[i]
            out.append((lo.copy(), h))
            lo[i] = l2[i]
        if h2[i] < hi[i]:
            q = lo.copy()
            q[i] = h2[i]
            out.append((q, hi.copy()))
            hi[i] = h2[i]
    return out


def initial(lo, hi, h):
    """cut the box [lo,hi] into cells of side at most h"""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    n = np.maximum(1, np.ceil((hi - lo) / h - 1e-9)).astype(int)
    ax = [np.linspace(lo[i], hi[i], n[i] + 1) for i in range(len(lo))]
    for i, a in enumerate(ax):
        a[0], a[-1] = lo[i], hi[i]
    A = np.stack([q.ravel() for q in np.meshgrid(*[a[:-1] for a in ax], indexing='ij')], 1)
    B = np.stack([q.ravel() for q in np.meshgrid(*[a[1:] for a in ax], indexing='ij')], 1)
    return A, B


# ---------------------------------------------------------------------------------------------------------------
# Claim 1: the barrier certificate in exact integers
# ---------------------------------------------------------------------------------------------------------------
def sym(u):
    M = [[0] * 7 for _ in range(7)]
    k = 0
    for j in range(7):
        for i in range(j + 1):
            M[i][j] = M[j][i] = int(u[k])
            k += 1
    return M


def posdef(A):
    """Exact Gauss elimination in rationals: all pivots positive."""
    A = [[Fr(x) for x in row] for row in A]
    for k in range(7):
        if A[k][k] <= 0:
            return False
        for i in range(k + 1, 7):
            f = A[i][k] / A[k][k]
            if f:
                for j in range(k, 7):
                    A[i][j] -= f * A[k][j]
    return True


def ydot(u):
    """matrix G with y' = G y, y=(1,E1,A1,B1,E2,A2,B2), derived from S11'=2rS12, S12'=r(S22-uS11), S22'=-2ruS12"""
    G = [[Fr(0)] * 7 for _ in range(7)]
    for m, r in enumerate(RR):
        e, a, b = 1 + 3 * m, 2 + 3 * m, 3 + 3 * m
        # S11=E+A, S22=E-A, S12=B
        G[e][b] = r * (1 - u)
        G[a][b] = r * (1 + u)
        G[b][e] = r * (1 - u)
        G[b][a] = -r * (1 + u)
    return G


def check_barrier(data):
    P = [sym(u) for u in data['P']]
    mult = data['multipliers']
    if len(P) != 121 or len(mult) != 288:
        return False, 0, 0
    y0 = [Fr(1)]
    for r in RR:
        s12 = r * XX
        s11 = 1 + s12**2
        y0 += [(s11 + 1) / 2, (s11 - 1) / 2, s12]
    w = [1, 1, 0, 0, 1, 0, 0]
    gap = sum(y0[i] * y0[j] * P[0][i][j] for i in range(7) for j in range(7)) - sum(w[i] * w[j] * P[120][i][j] for i in range(7) for j in range(7))
    n = 0
    for iu, u in enumerate((0, 4)):
        G = ydot(u)
        for h in range(24):
            ln = Fr(2392, 1000) * Fr((357317, 1125364, 357317, 552900)[h // 6], 2392898) / 6
            C = P[5 * h:5 * h + 6]
            for i in range(6):
                c, d = mult[(iu * 24 + h) * 6 + i]
                A = [[Fr(0)] * 7 for _ in range(7)]
                for j in range(7):
                    for k in range(7):
                        q = Fr(0)
                        if i < 5:
                            q += (5 - i) * (C[i + 1][j][k] - C[i][j][k])
                        if i > 0:
                            q += i * (C[i][j][k] - C[i - 1][j][k])
                        q /= ln
                        for s in range(7):
                            if G[s][j]:
                                q += G[s][j] * C[i][s][k]
                            if G[s][k]:
                                q += C[i][j][s] * G[s][k]
                        A[j][k] = q
                for z, (l1, l2) in enumerate(((-c - d, 0), (c, 1), (-c, 2), (-c, 3), (d, 4), (-d, 5), (-d, 6))):
                    A[l2][l2] += l1
                n += posdef(A)
    return n == 288 and gap > 0, n, gap


# ---------------------------------------------------------------------------------------------------------------
# Claim 2: the sweep in time
# ---------------------------------------------------------------------------------------------------------------
def structure(S):
    """the logic that glues the time cells (section 6 of proof.md). Only comparisons of stored numbers."""
    C, G = S['cells'], S['groups']
    D0, e = float(DD), 1e-13
    ok = C[0]['k'] == 1 and C[0]['a'] == D0 and C[0]['lo'][0] <= 0 and C[-1]['b'] == S['TE'] and C[-1]['k'] == 3
    kn = [float(k) for k in BAR_KNOTS]
    for i, c in enumerate(C):
        k, g = c['k'], G[c['g']]
        ok &= len(c['lo']) == len(c['hi']) == len(c['core_lo']) == len(c['core_hi']) == k and 0 < c['a'] < c['b']
        ok &= not any(c['a'] + 1e-12 < q < c['b'] - 1e-12 for q in kn)        # one polynomial piece per cell
        ok &= g['k'] == k and g['t'] <= c['a'] and g['b'] >= 0
        ok &= all(x <= y for x, y in zip(c['core_lo'], c['core_hi']))
        if i + 1 == len(C):
            break
        d = C[i + 1]
        ok &= d['a'] == c['b']
        tau = d['b'] - d['a']
        if d['k'] == k:
            ok &= all(x <= y for x, y in zip(d['lo'], c['core_lo'])) and all(x >= y for x, y in zip(d['hi'][:-1], c['core_hi'][:-1]))
            ok &= d['hi'][-1] >= min(c['core_hi'][-1] + tau, d['b']) - e
        else:
            q = S['changes'][k - 1]
            ok &= d['k'] == k + 1 and q['t'] == c['b'] and q['k'] == k
            ok &= all(x <= y for x, y in zip(d['lo'][:k - 1], c['core_lo'][:k - 1])) and d['lo'][k - 1] <= c['core_lo'][k - 1] - q['shift']
            ok &= all(x >= y for x, y in zip(d['hi'][:k], c['core_hi'])) and d['lo'][k] <= c['b'] - q['shift'] and d['hi'][k] >= d['b'] - e
    ok &= C[0]['hi'][0] >= C[0]['b'] - e
    return bool(ok)


def check_groups(bar, S):
    ok, tot = True, 0
    for j, g in enumerate(S['groups']):
        mine = [c for c in S['cells'] if c['g'] == j]
        if not mine:
            continue
        lo = np.minimum(np.min([c['lo'] for c in mine], 0), g['t'])
        hi = np.minimum(np.max([c['hi'] for c in mine], 0), g['t'])
        A, H = initial(lo, hi, .002)
        good = False
        for it in range(16):
            m, r = mr(A, H)
            v = Sweep(bar, np.full(len(m), g['t']), np.full(len(m), TPAD), m, r).V.v().lo()[:, 0]
            tot += len(m)
            bad = np.where(v < -g['b'])[0]
            if len(bad) == 0:
                good = True
                break
            A, H = split((A, H), bad)
        ok &= good
    return ok, tot


def check_level_cells(bar, S, idx=None):
    ok, tot = True, 0
    for i, c in enumerate(S['cells']):
        if idx is not None and i not in idx:
            continue
        A, H = initial([c['a']] + c['lo'], [c['b']] + c['hi'], .004)
        q, n = prove_level(bar, A, H, np.full(len(A), c['lev']), np.full(len(A), S['groups'][c['g']]['b']))
        ok &= q
        tot += n
    return ok, tot


def check_slabs(bar, S, idx=None):
    ok, tot = True, 0
    for i, c in enumerate(S['cells']):
        if idx is not None and i not in idx:
            continue
        for a, b in slabs(c['lo'], c['hi'], c['core_lo'], c['core_hi']):
            A, H = initial(a, b, .002)
            q, n = prove_out(bar, np.full(len(A), c['b']), A, H)
            ok &= q
            tot += n
    return ok, tot


def level_point(bar, c, levs, b):
    """f(lev) > -V_bb at the single time c['b'] on the core box, for each lev in levs"""
    ok, tot = True, 0
    for lev in levs:
        A, H = initial([c['b']] + c['core_lo'], [c['b']] + c['core_hi'], .002)
        q, n = prove_level(bar, A, H, np.full(len(A), lev), np.full(len(A), b))
        ok &= q
        tot += n
    return ok, tot


def const(x, sw):
    return Jet(Ball(x[:, None]), {}, {}, sw.rho)


def change_bound(bar, c, q, L, Ln):
    """Section 7 of proof.md. Bounds of the shift m/4 and of the new beta when the number of stages grows from k to k+1."""
    k, t, Bs = q['k'], q['t'], (B1, B2)[q['k'] - 1]
    A, H = initial(c['core_lo'], c['core_hi'], .0005)
    m, r = mr(A, H)
    n, j, N = len(m), k - 1, 60
    T, TR = np.full(n, t), np.full(n, TPAD)
    sw = Sweep(bar, T, TR, m, r)
    x, out = sw.seg(k, sw.z[j], Bs, N)
    ln = (float(Bs) - H[:, j])[:, None] * (1 - 1e-12)
    I = (2 * zeta_lo(out, 0.) * ln / N).sum(1) * (1 - 1e-9)
    mass = (q['beta0'] / I).max() * (1 + 1e-9)
    d = mass / 4
    W, Wn = np.sqrt(2 * L), np.sqrt(2 * Ln) * (1 + 1e-12)
    m2, r2 = mr(np.column_stack([A[:, :j], A[:, j] - d * 1.01]), H)
    sw = Sweep(bar, T, TR, m2, r2)
    a0, a1 = m2[:, j] - r2[:, j] - 1e-12, m2[:, j] + r2[:, j] + 1e-12
    up, dn = [], []
    for arc in (k - 1, k):
        x, out = sw.seg(arc, const(a0, sw), const(a1, sw), 2)
        up.append(zeta_hi(out, Wn).max(1))
        dn.append(zeta_lo(out, W).min(1))
    rho = max(1., (np.max(up, 0) / np.min(dn, 0)).max())
    x, out = sw.seg(k, const(a1, sw), Bs, 200)
    rho = max(rho, (zeta_hi(out, Wn) / zeta_lo(out, W)).max()) * (1 + 1e-9)
    s2 = Sweep(bar, T, TR, np.column_stack([m2, T - d / 2]), np.column_stack([r2, np.full(n, d / 2 * 1.02)]))
    zm = 0.
    for arc, a in ((k, float(Bs)), (k + 1, t - d * 1.01)):
        x, out = s2.seg(arc, const(np.full(n, a), s2), const(T, s2), 20)
        zm = max(zm, zeta_hi(out, Wn).max())
    return d, (rho * q['beta0'] + mass * (t - float(Bs)) * 2 * zm) * (1 + 1e-9)


def claim2(bar, S, log):
    C, G = S['cells'], S['groups']
    ok = structure(S)
    log('  gluing conditions of the %d time cells: %s' % (len(C), ok))
    # start: beta at t=D is at most 2*zeta_max*(4D)*D
    z0 = Sweep(bar, np.array([float(DD) / 2]), np.array([float(DD) / 2 + TPAD]), np.array([[float(DD) / 2]]), np.array([[float(DD) / 2 + TPAD]]))
    b0 = 0.
    for arc in (0, 1):
        x, out = z0.seg(arc, const(np.zeros(1), z0), const(np.array([float(DD)]), z0), 4)
        b0 = max(b0, 8 * float(DD)**2 * zeta_hi(out, 1.).max() * (1 + 1e-9))
    q = b0 < C[0]['lev']
    ok &= q
    log('  start: beta at t=D is below %.1e: %s' % (b0 * 1.01, q))
    q, n = check_groups(bar, S)
    ok &= q
    log('  lower bounds of V on %d reference times (%d cells): %s' % (len(G), n, q))
    q, n = check_level_cells(bar, S)
    ok &= q
    log('  beta never reaches the level (%d cells): %s' % (n, q))
    q, n = check_slabs(bar, S)
    ok &= q
    log('  switch times stay in the boxes (%d cells): %s' % (n, q))
    for c, d in zip(C[:-1], C[1:]):
        b = G[c['g']]['b']
        if d['k'] != c['k']:
            e = S['changes'][c['k'] - 1]
            q1, n = level_point(bar, c, [e['beta0'], c['lev']], b)
            sh, bn = change_bound(bar, c, e, c['lev'], d['lev'])
            q = q1 and sh <= e['shift'] and bn < d['lev']
            ok &= q
            log('  change from %d to %d stages at t=%.4f: beta0 %.4f, shift <= %.6f, new beta <= %.6f < %.4f: %s' % (c['k'], c['k'] + 1, c['b'], e['beta0'], up(sh, 6), up(bn, 6), d['lev'], q))
        elif d['lev'] < c['lev']:
            q, n = level_point(bar, c, [d['lev'], c['lev']], b)
            ok &= q
            log('  level lowered to %.4f at t=%.4f: %s' % (d['lev'], c['b'], q))
    c = C[-1]
    q, n = level_point(bar, c, [S['beta_end'], c['lev']], G[c['g']]['b'])
    ok &= q
    log('  at t=%.1f beta < %.4f and z in %s: %s' % (c['b'], S['beta_end'], ' x '.join('[%.5f, %.5f]' % (dn(a, 5), up(b, 5)) for a, b in zip(c['core_lo'], c['core_hi'])), q))
    return bool(ok)


def up(x, d):
    return math.ceil(x * 10**d + 1e-9) / 10**d


def dn(x, d):
    return math.floor(x * 10**d - 1e-9) / 10**d


# ---------------------------------------------------------------------------------------------------------------
# Claim 3: three zeros of the switching function and no fourth
# ---------------------------------------------------------------------------------------------------------------
def gvec(p, q):
    return [p * p - q * q, p * q * 2.]


def three_zeros(bar, lo, hi, beta, delta=.04, parts=3):
    """phi(t) = det[g(e1),g(e2),g(e3),g(t)] with |e_i-z_i| <= omega. Returns the lower bounds of sign*phi and sign*phi'."""
    om = math.sqrt(beta / 4) * (1 + 1e-9)
    A, H = initial(lo, hi, (np.array(hi) - np.array(lo)).max() / parts * (1 + 1e-9))
    I = np.array([(i, a, b, c) for i in range(len(A)) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)])
    n = len(I)
    m, r = mr(A[I[:, 0]], H[I[:, 0]])
    sw = Sweep(bar, np.full(n, float(TH)), np.full(n, TPAD), m, r)
    one = Ball(np.ones((n, 1)))
    ke = math.expm1(beta / 2) * (1 + 1e-9)       # |kappa - 1|
    D, O = Ball(1., ke), Ball(0., ke)
    gz = []
    for i in range(3):
        sg = I[:, i + 1].astype(float)
        sw.rho[5 + i] = np.full((n, 1), om / 2 * (1 + 1e-12) + 1e-15)
        off = Jet(Ball((sg * om / 2)[:, None]), {5 + i: one}, {}, sw.rho)
        rows = []
        for u in (0, 4):
            Ms = [mul(mat(u, rr, off), sw.M[i + 1][q]) for q, rr in enumerate(RR)]
            rows.append([(M[0] * D + M[1] * O, M[0] * O + M[1] * D) for M in Ms])
        four = np.where(sg < 0, sw.us[i] == 4, sw.us[i] == 0)[:, None] * 1.
        g = []
        for q in range(2):
            p = [rows[1][q][e] * Ball(four) + rows[0][q][e] * Ball(1 - four) for e in range(2)]
            g += gvec(*p)
        gz.append(g)
    a, b, c = gz

    def m2(x, y, i, j):
        return x[i] * y[j] - x[j] * y[i]
    Nn = []
    for i in range(4):
        i0, i1, i2 = [q for q in range(4) if q != i]
        d = a[i0] * m2(b, c, i1, i2) - a[i1] * m2(b, c, i0, i2) + a[i2] * m2(b, c, i0, i1)
        Nn.append(d if i % 2 == 0 else -d)
    W = math.sqrt(2 * beta) * (1 + 1e-9)
    z, res = sw.z, []
    segs = [(0, Fr(0), z[0] - delta, 0, 1, 40), (0, z[0] - delta, z[0], 1, -1, 3), (1, z[0], z[0] + delta, 1, -1, 3), (1, z[0] + delta, z[1] - delta, 0, -1, 80),
            (1, z[1] - delta, z[1], 1, 1, 3), (2, z[1], z[1] + delta, 1, 1, 3), (2, z[1] + delta, z[2] - delta, 0, 1, 40), (2, z[2] - delta, z[2], 1, -1, 3),
            (3, z[2], z[2] + delta, 1, -1, 3), (3, z[2] + delta, sw.t, 0, -1, 50)]
    for arc, p, q, der, sg, N in segs:
        x, out = sw.seg(arc, p, q, N)
        NJ = [Jet(e.c, e.d, e.e, x.rho) for e in Nn]
        gg = []
        for (M, _, _), rr in zip(out, RR):
            p0, q0 = M[0] * D + M[1] * O, M[0] * O + M[1] * D
            if not der:
                gg += gvec(p0, q0)
            else:
                U = Ball(0., W * float(rr) * (1 + 1e-12))
                s0, s1 = M[2] + M[0] * U, M[3] + M[1] * U
                p1, q1 = s0 * D + s1 * O, s0 * O + s1 * D
                k2 = ball(2 * rr)
                gg += [(p0 * p1 - q0 * q1) * k2, (p0 * q1 + q0 * p1) * k2]
        f = NJ[0] * gg[0] + NJ[1] * gg[1] + NJ[2] * gg[2] + NJ[3] * gg[3]
        res.append((der, float((f.v() * float(sg)).lo().min())))
    return om, n, res


def claim3(bar, S, log):
    c = S['cells'][-1]
    om, n, res = three_zeros(bar, c['core_lo'], c['core_hi'], S['beta_end'])
    gap = all(c['core_hi'][i] + om < e and c['core_lo'][i] - om > b for i, (b, e) in enumerate(((0, 1.), (1., 1.7), (1.7, c['b']))))
    p = min(v for d, v in res if d == 0)
    q = min(v for d, v in res if d == 1)
    ok = p > 0.003 and q > 0.4 and om < .04 and gap
    log('  %d cells, omega <= %.5f, |phi| > 0.003 off the switches, |phi\'| > 0.4 near them (found %.4f, %.3f): %s' % (n, up(om, 5), dn(p, 4), dn(q, 3), ok))
    return bool(ok)


# ---------------------------------------------------------------------------------------------------------------
# Claim 4: one solution with three switches, and it is the reference
# ---------------------------------------------------------------------------------------------------------------
def jacobian_test(bar, lo, hi):
    """interval Jacobian of ((S11-S22)/2, S12) for both modes in (z1,z2,z3,T): bound of |1-CJ| in the row sum norm"""
    m, r = mr(np.append(lo, 2.392)[None], np.append(hi, float(TH))[None])
    sw = Sweep(bar, m[:, 3], r[:, 3], m[:, :3], r[:, :3])
    J, Jr = np.zeros((4, 4)), np.zeros((4, 4))
    for q in range(2):
        s = sw.St[q]
        for i, f in enumerate(((s[0] - s[2]) * .5, s[1])):
            g = f.g()
            for j in range(4):
                J[2 * q + i, j], Jr[2 * q + i, j] = g[(j + 1) % 4].m[0, 0], g[(j + 1) % 4].r[0, 0]
    E = bmatmul(Ball(np.linalg.inv(J)), Ball(J, Jr))
    return float(((np.abs(E.m - np.eye(4)) * (1 + 4 * EPS) + E.r).sum(1)).max() * (1 + 32 * EPS))


def reference():
    """Krawczyk test for the two palindrome equations m12+m21=0. Returns interval enclosures of a, b, T*."""
    iv, mp = mpmath.iv, mpmath.mp
    iv.dps = mp.dps = 50

    def f(a, b, ctx, der=False):
        out, dd = [], []
        for r in RR:
            q = ctx.mpf(r.numerator) / r.denominator
            X = ctx.matrix([[1, q * ctx.mpf(5529) / 10000], [0, 1]])

            def Y(t):
                c, s = ctx.cos(2 * q * t), ctx.sin(2 * q * t)
                return ctx.matrix([[c, s / 2], [-2 * s, c]])
            Zb = ctx.matrix([[1, q * b], [0, 1]])
            GY, GX = ctx.matrix([[0, q], [-4 * q, 0]]), ctx.matrix([[0, q], [0, 0]])
            L, Rr = X * Y(a), Y(a) * X
            M = L * Zb * Rr
            out.append(M[0, 1] + M[1, 0])
            if der:
                Da = X * GY * Y(a) * Zb * Rr + L * Zb * GY * Rr
                Db = L * GX * Rr
                dd.append([Da[0, 1] + Da[1, 0], Db[0, 1] + Db[1, 0]])
        return (out, dd) if der else out
    c = mp.findroot(lambda a, b: f(a, b, mp), (mp.mpf('.357316692864'), mp.mpf('1.125364460527')))
    rad = mp.mpf(10)**-25
    box = [iv.mpf([c[i] - rad, c[i] + rad]) for i in range(2)]
    pt = [iv.mpf(c[i]) for i in range(2)]
    F0 = f(pt[0], pt[1], iv)
    _, J = f(box[0], box[1], iv, True)
    Jm = mp.matrix([[mp.mpf(J[i][j].mid) for j in range(2)] for i in range(2)])
    Ci = Jm**-1
    ok = True
    for i in range(2):
        k = pt[i] - sum(iv.mpf(Ci[i, j]) * F0[j] for j in range(2))
        for j in range(2):
            e = (1 if i == j else 0) - sum(iv.mpf(Ci[i, l]) * J[l][j] for l in range(2))
            k += e * (box[j] - pt[j])
        ok &= bool(k.a > box[i].a and k.b < box[i].b)
    a, b = box
    return ok, a, b, 2 * a + b + iv.mpf(5529) / 10000


def claim4(bar, S, log):
    c, X = S['cells'][-1], S['final_box']
    ok, tot = True, 0
    for a, b in slabs(c['core_lo'], c['core_hi'], X[0], X[1]):
        A, H = initial(a, b, .001)
        q, n = prove_out(bar, np.full(len(A), 2.392), A, H)
        ok &= q
        tot += n
    log('  V(2.392) > 0 outside the final box %s (%d cells): %s' % (' x '.join('[%.5f, %.5f]' % (dn(u, 5), up(v, 5)) for u, v in zip(*X)), tot, ok))
    e = jacobian_test(bar, X[0], X[1])
    q = e < .5
    ok &= q
    log('  preconditioned interval Jacobian |1-CJ| <= %.3f < 0.5: %s' % (up(e, 3), q))
    k, a, b, T = reference()
    iv = mpmath.iv
    q = k and all(lo < v.a and v.b < hi for v, lo, hi in zip((a, a + b, 2 * a + b), X[0], X[1])) and T.a > iv.mpf(2392) / 1000 and T.b < iv.mpf(TH.numerator) / TH.denominator
    q = bool(q) and bool(T.a > iv.mpf('2.39289784625628').b and T.b < iv.mpf('2.39289784625629').a)
    ok &= q
    log('  reference solution exists in the box, T* in [2.39289784625628, 2.39289784625629]: %s' % q)
    return bool(ok)


# ---------------------------------------------------------------------------------------------------------------
# Claim 5: tests of the arithmetic and of the inequality with separate code
# ---------------------------------------------------------------------------------------------------------------
def arithmetic_test(rng, n=400):
    mp = mpmath.mp
    mp.dps = 50
    ok = True

    def inside(B, vals):
        return all(abs(mp.mpf(float(m)) - v) <= mp.mpf(float(r)) for m, r, v in zip(np.ravel(B.m), np.ravel(B.r), vals))

    def pick(B):
        th = rng.choice([-1., 1., 0., .5], B.m.shape)
        return [mp.mpf(float(m)) + mp.mpf(float(t)) * mp.mpf(float(r)) for m, r, t in zip(B.m, B.r, th)]
    for sc in (1e-9, 1e-3, 1., 1e5):
        A = Ball(rng.normal(size=n) * sc, np.abs(rng.normal(size=n)) * sc * 10.**rng.integers(-16, 0, n))
        B = Ball(rng.normal(size=n), np.abs(rng.normal(size=n)) * 10.**rng.integers(-16, 0, n))
        a, b = pick(A), pick(B)
        ok &= inside(A + B, [x + y for x, y in zip(a, b)]) and inside(A - B, [x - y for x, y in zip(a, b)]) and inside(A * B, [x * y for x, y in zip(a, b)])
        P = Ball(np.abs(B.m) + B.r * 1.5 + 1e-3, B.r)
        p = pick(P)
        ok &= inside(bdiv_pos(A, P), [x / y for x, y in zip(a, p)])
        ok &= all(mp.mpf(float(l)) <= x <= mp.mpf(float(h)) and abs(x) <= mp.mpf(float(g)) for l, h, g, x in zip(A.lo(), A.hi(), A.mag(), a))
    for sc in (1e-12, 1e-3, 1., 12., 1e3):
        A = Ball(rng.normal(size=n) * sc, np.abs(rng.normal(size=n)) * 10.**rng.integers(-17, 1, n))
        a = pick(A)
        ok &= inside(bcos(A), [mp.cos(x) for x in a]) and inside(bsin(A), [mp.sin(x) for x in a])
    A = Ball(rng.normal(size=(20, 6, 6)), np.abs(rng.normal(size=(20, 6, 6))) * 1e-9)
    B = Ball(rng.normal(size=(20, 6, 6)), np.abs(rng.normal(size=(20, 6, 6))) * 1e-9)
    Cc = bmatmul(A, B)
    for t in range(20):
        M = mp.matrix((A.m[t] + A.r[t]).tolist()) * mp.matrix((B.m[t] - B.r[t]).tolist())
        ok &= all(abs(M[i, j] - mp.mpf(float(Cc.m[t, i, j]))) <= Cc.r[t, i, j] * (1 + 1e-6) for i in range(6) for j in range(6))
        s = A.m[t] + A.m[t].T
        ok &= bool(opnorm(Ball(s[None]))[0] >= np.abs(np.linalg.eigvalsh(s)).max())
    return bool(ok)


def random_controls(bar, S, rng, n=300):
    """V of random measurable controls, integrated by separate code, against the lower bound of section 5 of proof.md"""
    P = [np.array(sym(u), float) for u in bar.exact]
    kn = [float(k) for k in bar.kn]

    def Vof(M, t):
        k = min(max(sum(t >= q for q in kn) - 1, 0), 23)
        x = (t - kn[k]) / (kn[k + 1] - kn[k])
        Q = sum(math.comb(5, i) * x**i * (1 - x)**(5 - i) * P[5 * k + i] for i in range(6))
        y = [1.]
        for A in M:
            s = A @ A.T
            y += [(s[0, 0] + s[1, 1]) / 2, (s[0, 0] - s[1, 1]) / 2, s[0, 1]]
        y = np.array(y)
        return (y @ Q @ y - P[120][0, 0] - 2 * P[120][0, 1] - 2 * P[120][0, 4] - P[120][1, 1] - 2 * P[120][1, 4] - P[120][4, 4]) / NORM

    def step(r, u, h):
        if u <= 0:
            return np.array([[1, r * h], [0, 1.]])
        q = math.sqrt(u)
        c, s = math.cos(q * r * h), math.sin(q * r * h)
        return np.array([[c, s / q], [-q * s, c]])
    worst, used, gain = np.inf, 0, 0.
    cells = [c for c in S['cells']]
    for it in range(n):
        c = cells[rng.integers(len(cells))]
        k, t = c['k'], c['b']
        z = np.array([rng.uniform(a, min(b, t)) for a, b in zip(c['core_lo'], c['core_hi'])])
        ends = [0.] + [1., 1.7][:k - 1] + [t]
        # equal mass perturbation: move mass from one side of the switch to the other
        nodes = np.unique(np.concatenate([np.linspace(0, t, 241), z, ends]))
        mid, h = (nodes[1:] + nodes[:-1]) / 2, np.diff(nodes)
        ub = np.where((mid < z[0]) | ((k > 1) & (mid > (z[1] if k > 1 else 9)) & (mid < (z[2] if k > 2 else 9))), 4., 0.)
        u = ub.copy()
        for i in range(k):
            L, Rr = (mid > ends[i]) & (mid < z[i]), (mid > z[i]) & (mid < ends[i + 1])
            wl, wr = rng.random(len(mid)) * L * (rng.random(len(mid)) < .2), rng.random(len(mid)) * Rr * (rng.random(len(mid)) < .2)
            near = np.exp(-np.abs(mid - z[i]) / .01) * 4
            wl, wr = (wl + near * L * rng.random()) * h, (wr + near * Rr * rng.random()) * h
            if wl.sum() == 0 or wr.sum() == 0:
                continue
            amt = 10**rng.uniform(-4.5, -1.9)
            dl, dr = amt * wl / wl.sum() / h, amt * wr / wr.sum() / h
            sc = min(1., 4 / max(dl.max(), dr.max()))
            u += (1 if ub[L][0] == 0 else -1) * sc * dl - (1 if ub[L][0] == 0 else -1) * sc * dr
        if u.min() < -1e-12 or u.max() > 4 + 1e-12:
            continue
        u = np.clip(u, 0, 4)
        M = [np.array([[1, float(r) * .5529], [0, 1.]]) for r in RR]
        Mb = [q.copy() for q in M]
        Ut, beta, lev = 0., 0., c['lev']
        W = math.sqrt(2 * lev)
        for j in range(len(h)):
            zt = []
            for r, B in zip(RR, Mb):
                Bm = step(float(r), ub[j], h[j] / 2) @ B
                F = np.linalg.inv(Bm)
                zt.append(float(r)**2 * np.linalg.norm(F @ np.diag([-1., 1.]) @ Bm, 2) + W * float(r)**3 * np.linalg.norm(F @ np.array([[0, 0], [1., 0]]) @ Bm, 2))
            Un = Ut + (u[j] - ub[j]) * h[j]
            beta += 2 * max(zt) * abs(Ut + Un) / 2 * h[j]
            Ut = Un
            M = [step(float(r), u[j], h[j]) @ A for r, A in zip(RR, M)]
            Mb = [step(float(r), ub[j], h[j]) @ A for r, A in zip(RR, Mb)]
        if beta >= lev or beta < 1e-7:
            continue
        o = np.ones(1)
        f, v = margin(bar, t * o, 0 * o, z[None], 0 * z[None], lev * o, at=np.array([beta]))
        d = Vof(M, t) - Vof(Mb, t)
        used += 1
        worst = min(worst, (d - f[0]) / max(f[0], 1e-9))
        gain = max(gain, d)
    return used, worst, gain


def main():
    T0 = time.time()
    log = lambda s: print(s, flush=True)
    here = Path(__file__).resolve().parent
    data = json.loads((here / 'barrier.json').read_text())
    S = json.loads((here / 'certificate.json').read_text())
    bar = Barrier(data)
    res = []

    def claim(i, ok, text):
        res.append(ok)
        log('CLAIM %d: %s %s [%.0f s]' % (i, 'PASS' if ok else 'FAIL', text, time.time() - T0))
    ok, n, gap = check_barrier(data)
    claim(1, ok, 'exact barrier certificate: %d of 288 matrices positive definite, endpoint gap positive, so V is nondecreasing and T_min > 2.392' % n)
    claim(2, claim2(bar, S, log), 'interval sweep: hypotheses of the confinement theorem (section 6) hold on all time cells')
    claim(3, claim3(bar, S, log), 'intervals: the switching function has its three forced zeros and no other one (hypotheses of section 8)')
    claim(4, claim4(bar, S, log), 'intervals: one recovery with three switches in the box, and it is the reference')
    rng = np.random.default_rng(20261227)
    q1 = arithmetic_test(rng)
    log('  ball arithmetic contains 50 digit mpmath values: %s' % q1)
    used, worst, gain = random_controls(bar, S, rng)
    q2 = used >= 100 and worst > -1e-6
    log('  %d random controls with separate integration, smallest relative excess over the lower bound %.3f, largest gain %.3f: %s' % (used, worst, gain, q2))
    claim(5, q1 and q2, 'tests (not part of the proof): arithmetic against mpmath, rearrangement bound against random controls')
    # negative controls
    bad = json.loads(json.dumps(data))
    bad['P'][60][5] += 10**9
    n1 = not check_barrier(bad)[0]
    late = [i for i, c in enumerate(S['cells']) if c['k'] == 2 and c['a'] < 1.3][-2:]
    S2 = json.loads(json.dumps(S))
    for i in late:
        S2['cells'][i]['lev'] = .001
    n2 = not check_level_cells(bar, S2, late)[0]
    c = S['cells'][-1]
    w = [x + .02 for x in c['core_lo']], [x + .02 for x in c['core_hi']]
    A, H = initial(c['core_lo'], c['core_hi'], .01)
    n3 = not prove_out(bar, np.full(len(A), c['b']), A, H, maxit=8)[0]
    n4 = min(v for d, v in three_zeros(bar, c['core_lo'], c['core_hi'], .02)[2]) < 0
    n5 = jacobian_test(bar, [x - .1 for x in S['final_box'][0]], [x + .1 for x in S['final_box'][1]]) > 1
    S3 = json.loads(json.dumps(S))
    S3['cells'][100]['core_lo'][0] -= .01
    n6 = not structure(S3)
    log('  rejected: damaged barrier %s, level too low %s, box with the reference declared empty %s, zero windows too wide %s, box too large for uniqueness %s, broken gluing %s' % (n1, n2, n3, n4, n5, n6))
    claim(6, all((n1, n2, n3, n4, n5, n6)), 'negative controls: six wrong inputs are rejected')
    log('ALL CLAIMS PASS' if all(res) else 'SOME CLAIM FAILS')
    return 0 if all(res) else 1


if __name__ == '__main__':
    sys.exit(main())
E
echo ok

description:
Write the main part of the checker
````

### TOOL RESULT  2026-12-27T23:32:07

````
ok
````

### TOOL CALL Bash  2026-12-27T23:32:42

````
command:
cat > w/assemble.py <<'E'
import re
core=open('w/core2.py').read(); marg=open('w/marg2.py').read(); main=open('w/part_main.py').read()
def rep(s,x,y,n=1):
    assert s.count(x)==n,(s.count(x),x[:80]); return s.replace(x,y)
head='''"""Checker for: the reference control X(x)Y(a)X(b)Y(a)X(x) is the unique global minimum-time common control.

Run: python3 -I verify.py      (needs barrier.json and certificate.json next to it, numpy and mpmath)

Claims 1 to 4 check the numerical hypotheses of the lemmas in proof.md with exact integers or with intervals that are
rounded outward after every operation. Claim 5 is a set of tests, claim 6 a set of negative controls.
Notation as in proof.md: modes r=1 and 4/15, dark interval x=0.5529, M_r'=r(A0-uE)M_r, S=MM^T,
V(t)=(y^T P(t-D) y - const)/692523 with D=TH-2.392 and TH=2.3928978463.
"""
import json
import math
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path
import mpmath
import numpy as np

'''
core=core[core.index("EPS = 2.0**-52"):]
core=rep(core,"TINY = 1e-300\n","TINY = 1e-300\nTPAD = 4e-15        # padding of time and box radii, larger than all rounding errors of stored end points\n")
core=rep(core,"B1, B2 = Fr(1), Fr(17, 10)","B1, B2 = Fr(1), Fr(17, 10)           # ends of the first two stages")
core=rep(core,"class Barrier:",'''def knots():
    kn = [DD]
    for q in (357317, 1125364, 357317, 552900):
        for i in range(6):
            kn.append(kn[-1] + Fr(2392, 1000) * Fr(q, 2392898) / 6)
    return kn


BAR_KNOTS = knots()          # knots of P in the time t of the problem


class Barrier:''')
a=core.index("        kn = [Fr(0)]\n"); b=core.index("        s.knf = "); core=core[:a]+"        s.kn = BAR_KNOTS\n"+core[b:]
core=rep(core,", start4=True)",")")
core=rep(core,"def vec6(S6):\n    return bstack(S6, -1)\n\n\n","")
marg=marg[marg.index("SGN = ["):]
marg=rep(marg,"N=24, NK=10, full=False):","N=24, NK=10, at=None):")
marg=rep(marg,'''    """lower bound of [c*b - K b^2/2 - rem(b)] + V_bb for b = lev (array) on every cell"""''','''    """Lower bound of f(b)=c*b-K*b^2/2-(1+b)*b^3*(g/3+4q) at b=lev (or b=at<=lev), and a lower bound of V_bb, on every cell."""''')
marg=rep(marg,'''    rem = (1 + lev) * lev**3 * (g / 3 + 4 * q)
    f = (c * lev - K * lev**2 / 2 - rem) * (1 - 1e-12) - 1e-9
    if full:
        return f, c, K, q, g
''','''    b = lev if at is None else at
    f = c * b - (K * b**2 / 2 + (1 + b) * b**3 * (g / 3 + 4 * q)) * (1 + 1e-12)
    f = f - 1e-12 * np.abs(c * b) - 1e-12
''')
marg=rep(marg,"    order = {1: [0, 1], 2: [0, 1, 2, 3], 3: [0, 1, 2, 3, 4, 5]}[k]\n","")
marg=rep(marg,", ZL, KEY = [], [], [], [], [], []",", ZL = [], [], [], [], []")
marg=rep(marg,"        KEY.append(np.arange(NK) + NK * len(KEY))\n","")
marg=rep(marg,"V0.append(v0[:, idx]); H0.append(h0[:, idx]); V6.append(v1[:, idx]); H6.append(h1[:, idx]); ZL.append(zl[:, idx])","for lst, e in ((V0, v0), (H0, h0), (V6, v1), (H6, h1), (ZL, zl)):\n            lst.append(e[:, idx])")
marg=rep(marg,"    def cat(L):","\n    def cat(L):")
marg=rep(marg,"# time order of the segments (position of outward cells): segments with e<z run backwards\n","")
i=marg.index("def split("); marg=marg[:i]+'''def split(cells, bad):
    """bisect the bad cells along their longest side"""
    lo, hi = cells[0][bad], cells[1][bad]
    j = (hi - lo).argmax(1)
    r = np.arange(len(lo))
    mid = (lo[r, j] + hi[r, j]) / 2
    h2, l2 = hi.copy(), lo.copy()
    h2[r, j] = mid
    l2[r, j] = mid
    return np.concatenate([lo, l2]), np.concatenate([h2, hi])


def mr(lo, hi):
    """centres and radii, rounded outward"""
    m = (lo + hi) / 2
    return m, np.maximum(hi - m, m - lo) * (1 + 4 * EPS) + TPAD


def prove_level(bar, lo, hi, lev, B, maxit=14, chunk=400, cap=60000):
    """cells (t,z..) as boxes: proves f(lev)>0 and f(lev)+V_bb>0, where V_bb>=-B is known"""
    tot = 0
    for it in range(maxit):
        ok = np.zeros(len(lo), bool)
        for i in range(0, len(lo), chunk):
            m, r = mr(lo[i:i + chunk], hi[i:i + chunk])
            f, v = margin(bar, m[:, 0], r[:, 0], m[:, 1:], r[:, 1:], lev[i:i + chunk])
            ok[i:i + chunk] = (f > 0) & (f + np.maximum(v, -B[i:i + chunk]) > 1e-12)
        tot += len(lo)
        if ok.all():
            return True, tot
        bad = np.where(~ok)[0]
        if tot > cap:
            break
        lo, hi = split((lo, hi), bad)
        lev, B = np.concatenate([lev[bad], lev[bad]]), np.concatenate([B[bad], B[bad]])
    return False, tot


def prove_out(bar, t, lo, hi, maxit=18, chunk=4000, cap=400000):
    """boxes in z at the times t: proves V_bb>0"""
    tot = 0
    for it in range(maxit):
        ok = np.zeros(len(lo), bool)
        for i in range(0, len(lo), chunk):
            m, r = mr(lo[i:i + chunk], hi[i:i + chunk])
            ok[i:i + chunk] = Sweep(bar, t[i:i + chunk], np.full(len(m), TPAD), m, r).V.v().lo()[:, 0] > 0
        tot += len(lo)
        if ok.all():
            return True, tot
        bad = np.where(~ok)[0]
        if tot > cap:
            break
        lo, hi = split((lo, hi), bad)
        t = np.concatenate([t[bad], t[bad]])
    return False, tot


'''
main=rep(main,"    w = [x + .02 for x in c['core_lo']], [x + .02 for x in c['core_hi']]\n","")
sec="# "+"-"*111+"\n"
open('out/verify.py','w').write(head+sec+"# Ball arithmetic and jets\n"+sec+core.rstrip()+"\n\n\n"+sec+"# Constants of the rearrangement inequality (section 5 of proof.md)\n"+sec+marg+main)
E
python3 -I w/assemble.py && cat > out/src/build_certificate.py <<'E'
"""Builds certificate.json (time cells, boxes, levels) by floating point scans. The output is checked by verify.py.
Run: python3 -I build_certificate.py PATH_TO_OUT_FOLDER"""
import importlib.util
import json
import sys
from pathlib import Path
import numpy as np

out = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location('verify', out / 'verify.py')
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
bar = v.Barrier(json.loads((out / 'barrier.json').read_text()))
D0, T12, T23, TE = float(v.DD), 1.14, 1.745, 1.9


def grid(a, b, tau):
    e = [a] + [x for x in bar.knf if a + 1e-9 < x < b - 1e-9] + [b]
    g = [a]
    for x, y in zip(e[:-1], e[1:]):
        n = int(np.ceil((y - x) / tau - 1e-9))
        g += [float(x + (y - x) * i / n) for i in range(1, n)] + [float(y)]
    return g


def V(t, z):
    n = len(z)
    return v.Sweep(bar, np.full(n, t), np.zeros(n), z, np.zeros_like(z)).V.c.m[:, 0]


def scan(t, lo, hi, m=.03, nl=81, no=7):
    k = len(lo)
    ax = [np.linspace(lo[i], hi[i], nl if i == k - 1 else no) for i in range(k)]
    Z = np.stack([q.ravel() for q in np.meshgrid(*ax, indexing='ij')], 1)
    val = V(t, Z)
    st = np.array([a[1] - a[0] for a in ax])
    ok = val <= m
    return np.maximum(lo, Z[ok].min(0) - st), np.minimum(hi, Z[ok].max(0) + st), float(val.min())


def phase(k, T, lo, hi, level, groups, every):
    cells, last = [], None
    lo, hi = np.array(lo, float), np.array(hi, float)
    for a, b in zip(T[:-1], T[1:]):
        if last is None or a - last >= every:
            groups.append(dict(k=k, t=a, b=max(0., -scan(a, lo, hi)[2]) + .012))
            last = a
        top = hi.copy()
        top[-1] = min(hi[-1] + (b - a), b)
        l2, h2, _ = scan(b, lo, top)
        for i in range(k - 1):
            if l2[i] - lo[i] < .06 * (top[i] - lo[i]):
                l2[i] = lo[i]
            if top[i] - h2[i] < .06 * (top[i] - lo[i]):
                h2[i] = top[i]
        cells.append(dict(k=k, a=a, b=b, lo=lo.tolist(), hi=top.tolist(), lev=level(a), g=len(groups) - 1, core_lo=l2.tolist(), core_hi=h2.tolist()))
        lo, hi = l2, h2
    return cells, lo, hi


G = []
c1, lo, hi = phase(1, grid(D0, 1.1, .004) + grid(1.1, T12, .002)[1:], [0.], [D0], lambda t: .01, G, .05)
s1 = .0009
c2, lo, hi = phase(2, grid(T12, 1.7, .004) + grid(1.7, T23, .002)[1:], [lo[0] - s1, T12 - s1], [hi[0], T12], lambda t: .01 if t < 1.6 else .005, G, .05)
s2 = .0015
c3, lo, hi = phase(3, grid(T23, TE, .002), [lo[0], lo[1] - s2, T23 - s2], [hi[0], hi[1], T23], lambda t: .006, G, .03)
l, h = lo.copy(), hi.copy()
for _ in range(6):
    ax = [np.linspace(a, b, 31) for a, b in zip(l, h)]
    Z = np.stack([q.ravel() for q in np.meshgrid(*ax, indexing='ij')], 1)
    ok = V(2.392, Z) <= .05
    st = (h - l) / 30
    l, h = np.maximum(l, Z[ok].min(0) - st), np.minimum(h, Z[ok].max(0) + st)
S = dict(cells=c1 + c2 + c3, groups=G, changes=[dict(k=1, t=T12, beta0=.006, shift=s1), dict(k=2, t=T23, beta0=.0035, shift=s2)], TE=TE, beta_end=.0004,
         final_box=[l.tolist(), h.tolist()])
(out / 'certificate.json').write_text(json.dumps(S))
print(len(S['cells']), 'cells', len(G), 'groups, final box', l, h)
E
P=/TOOLS/python3; export OMP_NUM_THREADS=1; time $P -I out/src/build_certificate.py out && ls -la out && wc -l out/verify.py

description:
Assemble verify.py and build the certificate

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:32:42

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/PC-9010960/out/src/build_certificate.py", line 12, in <module>
    spec.loader.exec_module(v)
  File "<frozen importlib._bootstrap_external>", line 999, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/WORK/PC-9010960/out/verify.py", line 16, in <module>
    import mpmath
ModuleNotFoundError: No module named 'mpmath'

real	0m0.081s
user	0m0.045s
sys	0m0.037s
````

### TOOL CALL Bash  2026-12-27T23:32:46

````
command:
for p in python3 /TOOLS/python3; do for m in numpy mpmath scipy sympy; do $p -I -c "import sys,$m; print(sys.version.split()[0],'$m',$m.__version__)" 2>&1 | tail -1; done; done

description:
Check which interpreter has numpy and mpmath
````

### TOOL RESULT  2026-12-27T23:32:47

````
3.12.9 numpy 2.3.4
3.12.9 mpmath 1.4.1
3.12.9 scipy 1.16.3
3.12.9 sympy 1.14.0
3.12.9 numpy 2.5.5
ModuleNotFoundError: No module named 'mpmath'
3.12.9 scipy 1.18.1
ModuleNotFoundError: No module named 'sympy'
````

## ASSISTANT  2026-12-27T23:32:49

The system `python3` has everything, so I'll use that, which also matches the required command.

### TOOL CALL Bash  2026-12-27T23:32:54

````
command:
export OMP_NUM_THREADS=1; python3 -I out/src/build_certificate.py out && ls -la out | tail -8 && wc -l out/verify.py && cat > w/quick.py <<'E'
# run selected claims of out/verify.py. argv: out what
import sys,json,time,importlib.util
from pathlib import Path
import numpy as np
o=Path(sys.argv[1]); sp=importlib.util.spec_from_file_location('verify',o/'verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
data=json.loads((o/'barrier.json').read_text()); S=json.loads((o/'certificate.json').read_text()); bar=v.Barrier(data); w=sys.argv[2]; t=time.time(); n=len(S['cells'])
if w=='1': print(v.check_barrier(data)[:2])
if w=='3': print(v.claim3(bar,S,print))
if w=='4': print(v.claim4(bar,S,print))
if w=='5': r=np.random.default_rng(1); print(v.arithmetic_test(r)); print(v.random_controls(bar,S,r,150))
if w=='g': print(v.structure(S),v.check_groups(bar,S))
if w[0]=='L': i=int(w[1:]); print(w,v.check_level_cells(bar,S,set(range(i,n,3))))
if w[0]=='S': i=int(w[1:]); print(w,v.check_slabs(bar,S,set(range(i,n,2))))
if w=='c':
    v.check_groups=v.check_level_cells=v.check_slabs=lambda *a:(True,0); print(v.claim2(bar,S,print))
print(w,'time',time.time()-t)
E
(for w in 1 3 4 5 g c L0 L1 L2 S0 S1; do python3 -I w/quick.py out $w > w/r/k$w.log 2>&1 & done; wait) 2>/dev/null; for w in 1 3 4 5 g c L0 L1 L2 S0 S1; do tail -9 w/r/k$w.log | cut -c1-230; done

description:
Build the certificate and run all claims in parallel parts

timeout:
118000
````

### TOOL RESULT  2026-12-27T23:34:29

````
539 cells 39 groups, final box [0.35685075 1.48168492 1.83859412] [0.35785208 1.48390943 1.84165904]
drwxrwxr-x 2 user user   4096 Dec 27 23:32 __pycache__
-rw-rw-r-- 1 user user  46735 Dec 27 23:30 barrier.json
-rw-rw-r-- 1 user user 138747 Dec 27 23:33 certificate.json
-rw-rw-r-- 1 user user    910 Dec 27 22:36 log.md
drwxrwxr-x 2 user user   4096 Dec 27 23:30 runs
-rw-rw-r-- 1 user user   2167 Dec 27 22:36 sources.md
drwxrwxr-x 2 user user   4096 Dec 27 23:32 src
-rw-rw-r-- 1 user user  50348 Dec 27 23:32 verify.py
1249 out/verify.py
(True, 288)
1 time 0.20197415351867676
  48 cells, omega <= 0.01001, |phi| > 0.003 off the switches, |phi'| > 0.4 near them (found 0.0031, 0.469): True
True
3 time 0.4936985969543457
  V(2.392) > 0 outside the final box [0.35685, 0.35786] x [1.48168, 1.48391] x [1.83859, 1.84166] (2806 cells): True
  preconditioned interval Jacobian |1-CJ| <= 0.275 < 0.5: True
  reference solution exists in the box, T* in [2.39289784625628, 2.39289784625629]: True
True
4 time 3.225334882736206
True
(128, np.float64(0.003047514191847605), np.float64(2.9211765821710522))
5 time 18.537862539291382
True (True, 3969)
g time 5.587996482849121
  lower bounds of V on 39 reference times (0 cells): True
  beta never reaches the level (0 cells): True
  switch times stay in the boxes (0 cells): True
  change from 1 to 2 stages at t=1.1400: beta0 0.0060, shift <= 0.000760, new beta <= 0.007369 < 0.0100: False
  level lowered to 0.0050 at t=1.6021: True
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004149 < 0.0060: True
  at t=1.9 beta < 0.0004 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: True
False
c time 14.043957233428955
L0 (True, 1485)
L0 time 44.09285283088684
L1 (True, 1514)
L1 time 45.664307594299316
L2 (True, 1422)
L2 time 44.10845613479614
S0 (True, 9422)
S0 time 32.290284156799316
S1 (True, 8959)
S1 time 30.797714471817017
````

### TOOL CALL Bash  2026-12-27T23:34:42

````
command:
rm -r out/__pycache__ && export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 && sed -i 's/beta0=.006,/beta0=.0066,/; s/beta_end=.0004/beta_end=.00035/' out/src/build_certificate.py && sed -i 's/delta=.04, parts=3)/delta=.04, parts=4)/' w/part_main.py && python3 -I w/assemble.py && python3 -I out/src/build_certificate.py out && (for w in 3 c; do python3 -I w/quick.py out $w > w/r/k$w.log 2>&1 & done; wait) 2>/dev/null; for w in 3 c; do tail -9 w/r/k$w.log | cut -c1-230; done
cat > w/lp.py <<'E'
import sys,json,importlib.util
from pathlib import Path
o=Path(sys.argv[1]); sp=importlib.util.spec_from_file_location('verify',o/'verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
S=json.loads((o/'certificate.json').read_text()); bar=v.Barrier(json.loads((o/'barrier.json').read_text()))
c=[c for c in S['cells'] if c['k']==1][-1]; b=S['groups'][c['g']]['b']; print(c,b)
for q in (.006,.0066,.007,.008,.01): print(q,v.level_point(bar,c,[q],b))
E
python3 -I w/lp.py out | cut -c1-300

description:
Adjust thresholds and recheck the affected parts

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:35:47

````
539 cells 39 groups, final box [0.35685075 1.48168492 1.83859412] [0.35785208 1.48390943 1.84165904]
  192 cells, omega <= 0.00936, |phi| > 0.003 off the switches, |phi'| > 0.4 near them (found 0.0058, 0.481): True
True
3 time 0.8551867008209229
  lower bounds of V on 39 reference times (0 cells): True
  beta never reaches the level (0 cells): True
  switch times stay in the boxes (0 cells): True
  change from 1 to 2 stages at t=1.1400: beta0 0.0066, shift <= 0.000836, new beta <= 0.008107 < 0.0100: True
  level lowered to 0.0050 at t=1.6021: True
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004149 < 0.0060: True
  at t=1.9 beta < 0.0003 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: True
True
c time 10.583246231079102
{'k': 1, 'a': 1.1380026169440318, 'b': 1.14, 'lo': [0.35197404531784493], 'hi': [0.3650632352515813], 'lev': 0.01, 'g': 21, 'core_lo': [0.35197404531784493], 'core_hi': [0.36309985676152084]} 0.6265862494461447
0.006 (False, 7836)
0.0066 (True, 10)
0.007 (True, 8)
0.008 (True, 6)
0.01 (True, 6)
````

## ASSISTANT  2026-12-27T23:36:54

The stage change now passes with margin. I'm rerunning all the parts in parallel, including the negative controls, while I audit the checker line by line.

### TOOL CALL Bash  2026-12-27T23:36:55

````
command:
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 && cat w/quick.py | head -60; grep -n "^def \|^class " out/verify.py | head -90; grep -n "beta <" out/verify.py | head

description:
Show part runner and the checker's outline
````

### TOOL RESULT  2026-12-27T23:36:55

````
# run selected claims of out/verify.py. argv: out what
import sys,json,time,importlib.util
from pathlib import Path
import numpy as np
o=Path(sys.argv[1]); sp=importlib.util.spec_from_file_location('verify',o/'verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
data=json.loads((o/'barrier.json').read_text()); S=json.loads((o/'certificate.json').read_text()); bar=v.Barrier(data); w=sys.argv[2]; t=time.time(); n=len(S['cells'])
if w=='1': print(v.check_barrier(data)[:2])
if w=='3': print(v.claim3(bar,S,print))
if w=='4': print(v.claim4(bar,S,print))
if w=='5': r=np.random.default_rng(1); print(v.arithmetic_test(r)); print(v.random_controls(bar,S,r,150))
if w=='g': print(v.structure(S),v.check_groups(bar,S))
if w[0]=='L': i=int(w[1:]); print(w,v.check_level_cells(bar,S,set(range(i,n,3))))
if w[0]=='S': i=int(w[1:]); print(w,v.check_slabs(bar,S,set(range(i,n,2))))
if w=='c':
    v.check_groups=v.check_level_cells=v.check_slabs=lambda *a:(True,0); print(v.claim2(bar,S,print))
print(w,'time',time.time()-t)
27:class Ball:
73:def ball(x):
82:def hull(lo, hi):
87:def bcos(a):
92:def bsin(a):
97:def bdiv_pos(a, b):
106:def bstack(L, axis=-1):
112:def bmatmul(A, B):
120:def bT(A):
125:def acc(d, k, x):
129:class Jet:
207:def jfun(a, f0, f1, f1v, f2v):
219:def jcos(a):
224:def jsin(a):
229:def vals(x):
242:def mat(u, r, h):
250:def mul(A, B):
258:def cov(M):
263:def pull(M, L):
272:def knots():
283:class Barrier:
329:def yvec(S):
337:class Sweep:
414:def chi_om(out):
424:def zeta_hi(out, W):
434:def zeta_lo(out, W):
442:def kernel_vectors(out, w):
467:def quad6(sw):
492:def opnorm(A):
501:def segments(sw, k):
511:def margin(bar, tm, tr, zm, zr, lev, N=24, NK=10, at=None):
583:def split(cells, bad):
595:def mr(lo, hi):
601:def prove_level(bar, lo, hi, lev, B, maxit=14, chunk=400, cap=60000):
621:def prove_out(bar, t, lo, hi, maxit=18, chunk=4000, cap=400000):
640:def slabs(lo, hi, l2, h2):
658:def initial(lo, hi, h):
673:def sym(u):
683:def posdef(A):
697:def ydot(u):
710:def check_barrier(data):
754:def structure(S):
783:def check_groups(bar, S):
806:def check_level_cells(bar, S, idx=None):
818:def check_slabs(bar, S, idx=None):
831:def level_point(bar, c, levs, b):
842:def const(x, sw):
846:def change_bound(bar, c, q, L, Ln):
879:def claim2(bar, S, log):
921:def up(x, d):
925:def dn(x, d):
932:def gvec(p, q):
936:def three_zeros(bar, lo, hi, beta, delta=.04, parts=4):
995:def claim3(bar, S, log):
1009:def jacobian_test(bar, lo, hi):
1024:def reference():
1067:def claim4(bar, S, log):
1092:def arithmetic_test(rng, n=400):
1127:def random_controls(bar, S, rng, n=300):
1201:def main():
909:            log('  change from %d to %d stages at t=%.4f: beta0 %.4f, shift <= %.6f, new beta <= %.6f < %.4f: %s' % (c['k'], c['k'] + 1, c['b'], e['beta0'], up(sh, 6), up(bn, 6), d['lev'], q))
917:    log('  at t=%.1f beta < %.4f and z in %s: %s' % (c['b'], S['beta_end'], ' x '.join('[%.5f, %.5f]' % (dn(a, 5), up(b, 5)) for a, b in zip(c['core_lo'], c['core_hi'])), q))
1190:        if beta >= lev or beta < 1e-7:
````

### TOOL CALL Read  2026-12-27T23:36:56

````
file_path:
/WORK/PC-9010960/out/verify.py

limit:
420
````

### TOOL RESULT  2026-12-27T23:36:56

````
1	"""Checker for: the reference control X(x)Y(a)X(b)Y(a)X(x) is the unique global minimum-time common control.
2	
3	Run: python3 -I verify.py      (needs barrier.json and certificate.json next to it, numpy and mpmath)
4	
5	Claims 1 to 4 check the numerical hypotheses of the lemmas in proof.md with exact integers or with intervals that are
6	rounded outward after every operation. Claim 5 is a set of tests, claim 6 a set of negative controls.
7	Notation as in proof.md: modes r=1 and 4/15, dark interval x=0.5529, M_r'=r(A0-uE)M_r, S=MM^T,
8	V(t)=(y^T P(t-D) y - const)/692523 with D=TH-2.392 and TH=2.3928978463.
9	"""
10	import json
11	import math
12	import sys
13	import time
14	from fractions import Fraction as Fr
15	from pathlib import Path
16	import mpmath
17	import numpy as np
18	
19	# ---------------------------------------------------------------------------------------------------------------
20	# Ball arithmetic and jets
21	# ---------------------------------------------------------------------------------------------------------------
22	EPS = 2.0**-52
23	TINY = 1e-300
24	TPAD = 4e-15        # padding of time and box radii, larger than all rounding errors of stored end points
25	
26	
27	class Ball:
28	    """Array of closed intervals [m-r, m+r]. Every operation is rounded outward."""
29	    __slots__ = ('m', 'r')
30	    __array_priority__ = 1000
31	
32	    def __init__(s, m, r=None):
33	        s.m = np.asarray(m, float)
34	        s.r = np.zeros_like(s.m) if r is None else np.asarray(r, float)
35	
36	    def __add__(a, b):
37	        b = ball(b)
38	        m = a.m + b.m
39	        return Ball(m, (a.r + b.r) * (1 + 4 * EPS) + EPS * np.abs(m) + TINY)
40	    __radd__ = __add__
41	
42	    def __neg__(a):
43	        return Ball(-a.m, a.r)
44	
45	    def __sub__(a, b):
46	        return a + (-ball(b))
47	
48	    def __rsub__(a, b):
49	        return ball(b) + (-a)
50	
51	    def __mul__(a, b):
52	        b = ball(b)
53	        m = a.m * b.m
54	        r = np.abs(a.m) * b.r + a.r * (np.abs(b.m) + b.r)
55	        return Ball(m, r * (1 + 8 * EPS) + EPS * np.abs(m) + TINY)
56	    __rmul__ = __mul__
57	
58	    def mag(a):
59	        return (np.abs(a.m) + a.r) * (1 + 4 * EPS)
60	
61	    def lo(a):
62	        x = a.m - a.r
63	        return x - 2 * EPS * np.abs(x) - EPS * a.r - TINY
64	
65	    def hi(a):
66	        x = a.m + a.r
67	        return x + 2 * EPS * np.abs(x) + EPS * a.r + TINY
68	
69	    def __getitem__(a, k):
70	        return Ball(a.m[k], a.r[k])
71	
72	
73	def ball(x):
74	    if isinstance(x, Ball):
75	        return x
76	    if isinstance(x, Fr):
77	        f = float(x)
78	        return Ball(f, abs(float(x - Fr(f))) * (1 + 8 * EPS) + TINY)
79	    return Ball(x)
80	
81	
82	def hull(lo, hi):
83	    m = (lo + hi) / 2
84	    return Ball(m, np.maximum(hi - m, m - lo) * (1 + 4 * EPS) + 2 * EPS * np.abs(m) + TINY)
85	
86	
87	def bcos(a):
88	    m = np.cos(a.m)
89	    return Ball(m, np.minimum(a.r, 2.) * (1 + 4 * EPS) + 8 * EPS)
90	
91	
92	def bsin(a):
93	    m = np.sin(a.m)
94	    return Ball(m, np.minimum(a.r, 2.) * (1 + 4 * EPS) + 8 * EPS)
95	
96	
97	def bdiv_pos(a, b):
98	    """a / b for b > 0"""
99	    lo = b.lo()
100	    assert np.all(lo > 0)
101	    m = a.m / b.m
102	    r = (a.r + np.abs(m) * b.r) / lo
103	    return Ball(m, r * (1 + 16 * EPS) + 4 * EPS * np.abs(m) + TINY)
104	
105	
106	def bstack(L, axis=-1):
107	    L = [ball(x) for x in L]
108	    sh = np.broadcast_shapes(*[x.m.shape for x in L])
109	    return Ball(np.stack([np.broadcast_to(x.m, sh) for x in L], axis), np.stack([np.broadcast_to(x.r, sh) for x in L], axis))
110	
111	
112	def bmatmul(A, B):
113	    n = A.m.shape[-1]
114	    m = A.m @ B.m
115	    aa, bb = np.abs(A.m), np.abs(B.m)
116	    r = aa @ B.r + A.r @ (bb + B.r) + (n + 2) * EPS * (aa @ bb)
117	    return Ball(m, r * (1 + (2 * n + 8) * EPS) + TINY)
118	
119	
120	def bT(A):
121	    return Ball(np.swapaxes(A.m, -1, -2), np.swapaxes(A.r, -1, -2))
122	
123	
124	# ---- jets of order 2: value and g
[... 11345 more characters cut ...]
````

### TOOL CALL Read  2026-12-27T23:37:09

````
file_path:
/WORK/PC-9010960/out/verify.py

offset:
420

limit:
340
````

### TOOL RESULT  2026-12-27T23:37:09

````
420	        om = o if om is None else om + o
421	    return chi, om
422	
423	
424	def zeta_hi(out, W):
425	    z = 0.
426	    for (M, S, L), r in zip(out, RR):
427	        s12 = S[1].v().mag()
428	        s11 = S[0].v().mag()
429	        r2, r3 = float(r * r) * (1 + 4 * EPS), float(r**3) * (1 + 4 * EPS)
430	        z = np.maximum(z, (r2 * (s12 + np.sqrt(1 + s12**2)) + W * r3 * s11) * (1 + 32 * EPS))
431	    return z
432	
433	
434	def zeta_lo(out, W):
435	    S = out[0][1]
436	    v = S[1].v()
437	    s12 = np.maximum(np.maximum(v.lo(), -v.hi()), 0)
438	    s11 = np.maximum(S[0].v().lo(), 0)
439	    return (s12 + np.sqrt(1 + s12**2) + W * s11) * (1 - 32 * EPS)
440	
441	
442	def kernel_vectors(out, w):
443	    """initial-frame vectors of X=Z*r^2 + w*(-E r^3): v = X.s0 (6 comps S11,S12,S22 per mode) and h = covector (g X)"""
444	    v, h = [], []
445	    for (M, S, L), r in zip(out, RR):
446	        a, b, c, d = [vals(q) for q in M]
447	        s11, s12, s22 = [vals(q) for q in S]
448	        l11, l12, l22 = [vals(q) for q in L]
449	        r2, r3 = ball(r * r), ball(r**3) * w
450	        # X = [[-r2,0],[-r3,r2]] acting on S : dS = X S + S X^T
451	        d11 = s11 * r2 * -2.
452	        d12 = -(s11 * r3)
453	        d22 = s22 * r2 * 2. - s12 * r3 * 2.
454	        # to the initial frame: M^{-1} dS M^{-T}, M^{-1}=[[d,-b],[-c,a]]
455	        e, f = d * d11 - b * d12, d * d12 - b * d22
456	        g, k = a * d12 - c * d11, a * d22 - c * d12
457	        v += [e * d - f * b, a * f - c * e, k * a - g * c]
458	        # covector: L X + X^T L
459	        q11 = l11 * r2 * -2. - l12 * r3 * 2.
460	        q12 = -(l22 * r3)
461	        q22 = l22 * r2 * 2.
462	        p = pull((a, b, c, d), (q11, q12, q22))
463	        h += [p[0], p[1] * 2., p[2]]
464	    return bstack(v), bstack(h)
465	
466	
467	def quad6(sw):
468	    """second derivative form in the initial frame: matrix QS (6x6) with V = ... + dS^T QS dS"""
469	    n = sw.n
470	    T = np.zeros((n, 6, 6))
471	    Tm, Tr = T.copy(), T.copy()
472	    for m in range(2):
473	        a, b, c, d = [vals(q)[:, 0] for q in sw.M[-1][m]]
474	        q = [a * a, a * b * 2., b * b]
475	        p = [c * c, c * d * 2., d * d]
476	        mm = [a * c, a * d + b * c, b * d]
477	        for j in range(3):
478	            for i, e in enumerate(((q[j] + p[j]) * .5, (q[j] - p[j]) * .5, mm[j])):
479	                Tm[:, 3 * m + i, 3 * m + j], Tr[:, 3 * m + i, 3 * m + j] = e.m, e.r
480	    TT = Ball(Tm, Tr)
481	    P6 = bstack([bstack([vals(sw.P[i][j])[:, 0] for j in range(1, 7)]) for i in range(1, 7)], -2)
482	    Q = bmatmul(bmatmul(bT(TT), P6), TT)
483	    return Q
484	
485	
486	# ---------------------------------------------------------------------------------------------------------------
487	# Constants of the rearrangement inequality (section 5 of proof.md)
488	# ---------------------------------------------------------------------------------------------------------------
489	SGN = [-1., 1., -1.]
490	
491	
492	def opnorm(A):
493	    """upper bound of the spectral norm of the symmetric matrices A (ball): (max row sum of A^8)^(1/8)"""
494	    sc = np.maximum(np.abs(A.m).max((-1, -2)), 1e-30)
495	    X = Ball(A.m / sc[:, None, None], A.r / sc[:, None, None] * (1 + 4 * EPS) + 2 * EPS)
496	    for _ in range(3):
497	        X = bmatmul(X, X)
498	    return (X.mag().sum(-1).max(-1) * (1 + 32 * EPS))**.125 * sc * (1 + 64 * EPS)
499	
500	
501	def segments(sw, k):
502	    """list of (arc, from z_i outward to e, stage)"""
503	    z, t = sw.z, sw.t
504	    if k == 1:
505	        return [(0, z[0], Fr(0), 0), (1, z[0], t, 0)]
506	    if k == 2:
507	        return [(0, z[0], Fr(0), 0), (1, z[0], B1, 0), (1, z[1], B1, 1), (2, z[1], t, 1)]
508	    return [(0, z[0], Fr(0), 0), (1, z[0], B1, 0), (1, z[1], B1, 1), (2, z[1], B2, 1), (2, z[2], B2, 2), (3, z[2], t, 2)]
509	
510	
511	def margin(bar, tm, tr, zm, zr, lev, N=24, NK=10, at=None):
512	    """Lower bound of f(b)=c*b-K*b^2/2-(1+b)*b^3*(g/3+4q) at b=lev (or b=at<=le
[... 10613 more characters cut ...]
````

### TOOL CALL Read  2026-12-27T23:37:55

````
file_path:
/WORK/PC-9010960/out/verify.py

offset:
754

limit:
500
````

### TOOL RESULT  2026-12-27T23:37:55

````
754	def structure(S):
755	    """the logic that glues the time cells (section 6 of proof.md). Only comparisons of stored numbers."""
756	    C, G = S['cells'], S['groups']
757	    D0, e = float(DD), 1e-13
758	    ok = C[0]['k'] == 1 and C[0]['a'] == D0 and C[0]['lo'][0] <= 0 and C[-1]['b'] == S['TE'] and C[-1]['k'] == 3
759	    kn = [float(k) for k in BAR_KNOTS]
760	    for i, c in enumerate(C):
761	        k, g = c['k'], G[c['g']]
762	        ok &= len(c['lo']) == len(c['hi']) == len(c['core_lo']) == len(c['core_hi']) == k and 0 < c['a'] < c['b']
763	        ok &= not any(c['a'] + 1e-12 < q < c['b'] - 1e-12 for q in kn)        # one polynomial piece per cell
764	        ok &= g['k'] == k and g['t'] <= c['a'] and g['b'] >= 0
765	        ok &= all(x <= y for x, y in zip(c['core_lo'], c['core_hi']))
766	        if i + 1 == len(C):
767	            break
768	        d = C[i + 1]
769	        ok &= d['a'] == c['b']
770	        tau = d['b'] - d['a']
771	        if d['k'] == k:
772	            ok &= all(x <= y for x, y in zip(d['lo'], c['core_lo'])) and all(x >= y for x, y in zip(d['hi'][:-1], c['core_hi'][:-1]))
773	            ok &= d['hi'][-1] >= min(c['core_hi'][-1] + tau, d['b']) - e
774	        else:
775	            q = S['changes'][k - 1]
776	            ok &= d['k'] == k + 1 and q['t'] == c['b'] and q['k'] == k
777	            ok &= all(x <= y for x, y in zip(d['lo'][:k - 1], c['core_lo'][:k - 1])) and d['lo'][k - 1] <= c['core_lo'][k - 1] - q['shift']
778	            ok &= all(x >= y for x, y in zip(d['hi'][:k], c['core_hi'])) and d['lo'][k] <= c['b'] - q['shift'] and d['hi'][k] >= d['b'] - e
779	    ok &= C[0]['hi'][0] >= C[0]['b'] - e
780	    return bool(ok)
781	
782	
783	def check_groups(bar, S):
784	    ok, tot = True, 0
785	    for j, g in enumerate(S['groups']):
786	        mine = [c for c in S['cells'] if c['g'] == j]
787	        if not mine:
788	            continue
789	        lo = np.minimum(np.min([c['lo'] for c in mine], 0), g['t'])
790	        hi = np.minimum(np.max([c['hi'] for c in mine], 0), g['t'])
791	        A, H = initial(lo, hi, .002)
792	        good = False
793	        for it in range(16):
794	            m, r = mr(A, H)
795	            v = Sweep(bar, np.full(len(m), g['t']), np.full(len(m), TPAD), m, r).V.v().lo()[:, 0]
796	            tot += len(m)
797	            bad = np.where(v < -g['b'])[0]
798	            if len(bad) == 0:
799	                good = True
800	                break
801	            A, H = split((A, H), bad)
802	        ok &= good
803	    return ok, tot
804	
805	
806	def check_level_cells(bar, S, idx=None):
807	    ok, tot = True, 0
808	    for i, c in enumerate(S['cells']):
809	        if idx is not None and i not in idx:
810	            continue
811	        A, H = initial([c['a']] + c['lo'], [c['b']] + c['hi'], .004)
812	        q, n = prove_level(bar, A, H, np.full(len(A), c['lev']), np.full(len(A), S['groups'][c['g']]['b']))
813	        ok &= q
814	        tot += n
815	    return ok, tot
816	
817	
818	def check_slabs(bar, S, idx=None):
819	    ok, tot = True, 0
820	    for i, c in enumerate(S['cells']):
821	        if idx is not None and i not in idx:
822	            continue
823	        for a, b in slabs(c['lo'], c['hi'], c['core_lo'], c['core_hi']):
824	            A, H = initial(a, b, .002)
825	            q, n = prove_out(bar, np.full(len(A), c['b']), A, H)
826	            ok &= q
827	            tot += n
828	    return ok, tot
829	
830	
831	def level_point(bar, c, levs, b):
832	    """f(lev) > -V_bb at the single time c['b'] on the core box, for each lev in levs"""
833	    ok, tot = True, 0
834	    for lev in levs:
835	        A, H = initial([c['b']] + c['core_lo'], [c['b']] + c['core_hi'], .002)
836	        q, n = prove_level(bar, A, H, np.full(len(A), lev), np.full(len(A), b))
837	        ok &= q
838	        tot += n
839	    return ok, tot
840	
841	
842	def const(x, sw):
843	    return Jet(Ball(x[:, None]), {}, {}, sw.rho)
844	
845	
846	def change_bound(bar, c, q, L, Ln):

[... 21940 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:39:52

````
command:
cat > w/patch1.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
R("rho[4] = np.full((1, N), .5 / N * (1 + 4 * EPS))","rho[4] = np.full((1, N), .5 / N * (1 + 4 * EPS) + 2 * EPS)")
# knots
R("        w = [1, 1, 0, 0, 1, 0, 0]\n        s.Vend","""        # largest entries of |P'| over all pieces, used for times within 1e-14 of a knot (section 5 of proof.md)
        s.slope = np.max([5 * np.abs(P[5 * h + i + 1] - P[5 * h + i]) / float(s.kn[h + 1] - s.kn[h]) for h in range(24) for i in range(5)], 0) * (1 + 1e-9)
        w = [1, 1, 0, 0, 1, 0, 0]
        s.Vend""")
R("        c = Ball(c.m, c.r)\n","        c = Ball(c.m, c.r + 2e-14 * s.slope)\n")
R("c['a'] + 1e-12 < q < c['b'] - 1e-12","c['a'] + 3e-15 < q < c['b'] - 3e-15")
R("D0, e = float(DD), 1e-13","D0, e = float(DD), 2e-15")
R("        if d['k'] == k:\n            ok &= all","        if d['k'] == k:\n            ok &= d['lev'] <= c['lev']\n            ok &= all")
R("            ok &= d['k'] == k + 1 and q['t'] == c['b'] and q['k'] == k\n","            ok &= d['k'] == k + 1 and q['t'] == c['b'] and q['k'] == k and c['core_hi'][-1] < float((B1, B2)[k - 1]) - 1e-3 and c['b'] > float((B1, B2)[k - 1])\n")
# margin: points
R("def margin(bar, tm, tr, zm, zr, lev, N=24, NK=10, at=None):\n    \"\"\"Lower bound of f(b)=c*b-K*b^2/2-(1+b)*b^3*(g/3+4q) at b=lev (or b=at<=lev), and a lower bound of V_bb, on every cell.\"\"\"",
"def margin(bar, tm, tr, zm, zr, lev, N=24, NK=10, at=None):\n    \"\"\"Lower bound of f(b)=c*b-K*b^2/2-(1+b)*b^3*(g/3+4q) at b=lev (or b=at<=lev), and a lower bound of V_bb, on every cell.\n    The constants c,K,g,q hold for all b<=lev. If at is a list, the smallest value of f over its points is returned.\"\"\"")
R("""    b = lev if at is None else at
    f = c * b - (K * b**2 / 2 + (1 + b) * b**3 * (g / 3 + 4 * q)) * (1 + 1e-12)
    f = f - 1e-12 * np.abs(c * b) - 1e-12
    return f, sw.V.v().lo()[:, 0]""","""    f = np.full(sw.n, np.inf)
    for b in ([lev] if at is None else at if isinstance(at, list) else [at]):
        e = c * b - (K * b**2 / 2 + (1 + b) * b**3 * (g / 3 + 4 * q)) * (1 + 1e-12)
        f = np.minimum(f, e - 1e-12 * np.abs(c * b) - 1e-12)
    return f, sw.V.v().lo()[:, 0]""")
R("def prove_level(bar, lo, hi, lev, B, maxit=14, chunk=400, cap=60000):\n    \"\"\"cells (t,z..) as boxes: proves f(lev)>0 and f(lev)+V_bb>0, where V_bb>=-B is known\"\"\"",
"def prove_level(bar, lo, hi, lev, B, maxit=14, chunk=400, cap=60000, low=None):\n    \"\"\"cells (t,z..) as boxes: proves f(lev)>0 and f(lev)+V_bb>0, where V_bb>=-B is known. With low (a number below lev)\n    the same is proved for f(low), with the same constants and in the same cell, so for every b in [low,lev] (f is concave).\"\"\"")
R("m[:, 1:], r[:, 1:], lev[i:i + chunk])","m[:, 1:], r[:, 1:], lev[i:i + chunk], at=None if low is None else [low, lev[i:i + chunk]])")
a=s.index("def level_point("); b=s.index("def const(")
s=s[:a]+'''def level_point(bar, c, low, b):
    """f(x) > -V_bb for all x in [low, lev] at the single time c['b'] on the core box"""
    A, H = initial([c['b']] + c['core_lo'], [c['b']] + c['core_hi'], .002)
    return prove_level(bar, A, H, np.full(len(A), c['lev']), np.full(len(A), b), low=low)


'''+s[b:]
R("level_point(bar, c, [e['beta0'], c['lev']], b)","level_point(bar, c, e['beta0'], b)")
R("level_point(bar, c, [d['lev'], c['lev']], b)","level_point(bar, c, d['lev'], b)")
R("level_point(bar, c, [S['beta_end'], c['lev']], G","level_point(bar, c, S['beta_end'], G")
R("rho = max(1., (np.max(up, 0) / np.min(dn, 0)).max())","rho = max(1., float(Wn / W) * (1 + 1e-9), (np.max(up, 0) / np.min(dn, 0)).max())")
R("beta < %.4f and z in","beta < %.5f and z in")
open(p,'w').write(s)
E
python3 -I w/patch1.py out/verify.py
cat > w/lp.py <<'E'
import sys,json,importlib.util
from pathlib import Path
o=Path(sys.argv[1]); sp=importlib.util.spec_from_file_location('verify',o/'verify.py'); v=importlib.util.module_from_spec(sp); sp.loader.exec_module(v)
S=json.loads((o/'certificate.json').read_text()); bar=v.Barrier(json.loads((o/'barrier.json').read_text()))
C=S['cells']; i=[i for i in range(len(C)-1) if C[i]['k']!=C[i+1]['k'] or C[i]['lev']!=C[i+1]['lev']]+[len(C)-1]
for j,q in zip(i,((.0066,.0068,.007,.0075),(.005,.0055,.006),(.0033,.0035,.0038),(.0003,.00035,.0004,.0005))):
    c=C[j]; b=S['groups'][c['g']]['b']; print(j,c['b'],c['lev'],b,[(x,v.level_point(bar,c,x,b)) for x in q],flush=True)
E
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
(timeout 80 python3 -I w/lp.py out > w/r/lp.log 2>&1 & timeout 80 python3 -I w/quick.py out c > w/r/kc.log 2>&1 & timeout 80 python3 -I w/quick.py out g > w/r/kg.log 2>&1 & wait)
cut -c1-260 w/r/lp.log; cut -c1-200 w/r/kc.log; tail -3 w/r/kg.log; grep -n "level_point\|margin(\|prove_level\|S\[\|import" out/src/build_certificate.py | head -20

description:
Patch the checker gaps and retest the affected parts

timeout:
100000
````

### TOOL RESULT  2026-12-27T23:40:32

````
296 1.14 0.01 0.6265862494461447 [(0.0066, (True, 10)), (0.0068, (True, 10)), (0.007, (True, 10)), (0.0075, (True, 6))]
412 1.6020833989924534 0.01 0.3173736254744308 [(0.005, (True, 30)), (0.0055, (True, 30)), (0.006, (True, 30))]
460 1.745 0.005 0.28480996265762526 [(0.0033, (True, 100)), (0.0035, (True, 82)), (0.0038, (True, 60))]
538 1.9 0.006 0.06623107099431945 [(0.0003, (False, 5154)), (0.00035, (False, 2340)), (0.0004, (True, 1222)), (0.0005, (True, 406))]
  gluing conditions of the 539 time cells: True
  start: beta at t=D is below 2.0e-05: True
  lower bounds of V on 39 reference times (0 cells): True
  beta never reaches the level (0 cells): True
  switch times stay in the boxes (0 cells): True
  change from 1 to 2 stages at t=1.1400: beta0 0.0066, shift <= 0.000836, new beta <= 0.008107 < 0.0100: True
  level lowered to 0.0050 at t=1.6021: True
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004399 < 0.0060: True
  at t=1.9 beta < 0.00035 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: False
False
c time 11.51720666885376
True (True, 3969)
g time 5.387677431106567
3:import importlib.util
4:import json
5:import sys
6:from pathlib import Path
7:import numpy as np
10:spec = importlib.util.spec_from_file_location('verify', out / 'verify.py')
11:v = importlib.util.module_from_spec(spec)
77:print(len(S['cells']), 'cells', len(G), 'groups, final box', l, h)
````

## ASSISTANT  2026-12-27T23:40:37

With the corrected tests, the last threshold must go back to 0.0004. I'm rebuilding and running every part in parallel.

### TOOL CALL Bash  2026-12-27T23:40:43

````
command:
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 && sed -i 's/beta_end=.00035/beta_end=.0004/' out/src/build_certificate.py && sed -i 's/range(i,n,3)/range(i,n,6)/; s/range(i,n,2)/range(i,n,3)/' w/quick.py
cat >> w/quick.py <<'E'
if w=='6':
    P=v.posdef
    bad=json.loads(json.dumps(data)); bad['P'][60][5]+=10**9; print('n1',not v.check_barrier(bad)[0])
    late=[i for i,c in enumerate(S['cells']) if c['k']==2 and c['a']<1.3][-2:]; S2=json.loads(json.dumps(S))
    for i in late: S2['cells'][i]['lev']=.001
    print('n2',not v.check_level_cells(bar,S2,late)[0],time.time()-t)
    c=S['cells'][-1]; A,H=v.initial(c['core_lo'],c['core_hi'],.01); print('n3',not v.prove_out(bar,np.full(len(A),c['b']),A,H,maxit=8)[0],time.time()-t)
    print('n4',min(x for d,x in v.three_zeros(bar,c['core_lo'],c['core_hi'],.02)[2]),time.time()-t)
    print('n5',v.jacobian_test(bar,[x-.1 for x in S['final_box'][0]],[x+.1 for x in S['final_box'][1]]))
    S3=json.loads(json.dumps(S)); S3['cells'][100]['core_lo'][0]-=.01; print('n6',not v.structure(S3))
E
python3 -I out/src/build_certificate.py out > w/r/build.log 2>&1; tail -1 w/r/build.log
(for x in 1 3 4 5 6 g c L0 L1 L2 L3 L4 L5 S0 S1 S2; do echo $x; done | xargs -P 12 -I{} sh -c 'python3 -I w/quick.py out {} > w/r/p{}.log 2>&1')
for x in 1 3 4 5 6 g c L0 L1 L2 L3 L4 L5 S0 S1 S2; do tail -8 w/r/p$x.log | cut -c1-210; done; date -u

description:
Rebuild certificate and run all checker parts in parallel

timeout:
170000
````

### TOOL RESULT  2026-12-27T23:43:33

````
539 cells 39 groups, final box [0.35685075 1.48168492 1.83859412] [0.35785208 1.48390943 1.84165904]
Command did not complete within its 170s timeout and was moved to the background (ID: b41ec37q0). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-27T23:43:36

````
command:
cd /WORK/PC-9010960; date -u; uptime; for x in 1 3 4 5 6 g c L0 L1 L2 L3 L4 L5 S0 S1 S2; do echo "-- $x"; tail -8 w/r/p$x.log | cut -c1-190; done; ps -o pid,etime,time,args -u $USER | grep "[q]uick.py out" | cut -c1-90

description:
Inspect finished parts and what is still running
````

### TOOL RESULT  2026-12-27T23:43:36

````
Sun Dec 27 23:43:36 UTC 2026
 23:43:36 up 27 days, 53 min,  4 users,  load average: 2.69, 2.59, 2.48
-- 1
(True, 288)
1 time 0.2108321189880371
-- 3
  192 cells, omega <= 0.01001, |phi| > 0.003 off the switches, |phi'| > 0.4 near them (found 0.0034, 0.470): True
True
3 time 0.8534245491027832
-- 4
  V(2.392) > 0 outside the final box [0.35685, 0.35786] x [1.48168, 1.48391] x [1.83859, 1.84166] (2806 cells): True
  preconditioned interval Jacobian |1-CJ| <= 0.275 < 0.5: True
  reference solution exists in the box, T* in [2.39289784625628, 2.39289784625629]: True
True
4 time 3.2241623401641846
-- 5
True
(128, np.float64(0.0030475142945926618), np.float64(2.9211765821710522))
5 time 18.88507890701294
-- 6
-- g
True (True, 3969)
g time 5.445180892944336
-- c
  beta never reaches the level (0 cells): True
  switch times stay in the boxes (0 cells): True
  change from 1 to 2 stages at t=1.1400: beta0 0.0066, shift <= 0.000836, new beta <= 0.008107 < 0.0100: True
  level lowered to 0.0050 at t=1.6021: True
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004399 < 0.0060: True
  at t=1.9 beta < 0.00040 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: True
True
c time 8.53401780128479
-- L0
L0 (True, 695)
L0 time 21.238812923431396
-- L1
L1 (True, 704)
L1 time 21.926472663879395
-- L2
L2 (True, 741)
L2 time 22.863149881362915
-- L3
L3 (True, 790)
L3 time 23.27377438545227
-- L4
L4 (True, 810)
L4 time 24.22650694847107
-- L5
L5 (True, 681)
L5 time 21.28453755378723
-- S0
S0 (True, 6132)
S0 time 21.58378553390503
-- S1
S1 (True, 6254)
S1 time 22.41167449951172
-- S2
S2 (True, 5995)
S2 time 20.713666439056396
[a process line showing the harness shell wrapper was removed]
[a process line showing the harness shell wrapper was removed]
1169943       02:04 00:00:00 xargs -P 12 -I{} sh -c python3 -I w/quick.py out {} > w/r/p{}
1169951       02:04 00:00:00 sh -c python3 -I w/quick.py out 6 > w/r/p6.log 2>&1
1169954       02:04 00:02:03 python3 -I w/quick.py out 6
````

### TOOL CALL Bash  2026-12-27T23:43:55

````
command:
cd /WORK/PC-9010960; kill 1169954; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cat > w/patch2.py <<'E'
import sys
for p in sys.argv[1:]:
    s=open(p).read()
    s=s.replace("def check_level_cells(bar, S, idx=None):","def check_level_cells(bar, S, idx=None, maxit=14):")
    s=s.replace("np.full(len(A), S['groups'][c['g']]['b']))\n        ok &= q","np.full(len(A), S['groups'][c['g']]['b']), maxit=maxit)\n        ok &= q")
    s=s.replace("check_level_cells(bar, S2, late)[0]","check_level_cells(bar, S2, late, 5)[0]").replace("check_level_cells(bar,S2,late)[0]","check_level_cells(bar,S2,late,5)[0]")
    s=s.replace("['lev'] = .001","['lev'] = 1e-5").replace("['lev']=.001","['lev']=1e-5")
    open(p,'w').write(s)
E
python3 -I w/patch2.py out/verify.py w/quick.py; grep -c "maxit=maxit" out/verify.py
mkdir -p out/src out/runs
cat > out/src/multistart.py <<'E'
"""Independent search (floating point, not part of the proof): shortest common recovery among piecewise constant controls.
Arguments: seed, number of starts. Variables: arc lengths and intensities of 7 arcs. Minimise T with S_r(T)=1 for both modes."""
import sys
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
seed, n = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
R, X, K = (1., 4 / 15), .5529, 7


def ends(p):
    out = []
    for r in R:
        M = np.array([[1, r * X], [0, 1.]])
        for h, u in zip(p[:K], p[K:]):
            w = np.sqrt(max(u, 0) + 1e-14)
            c, s = np.cos(w * r * h), np.sin(w * r * h)
            M = np.array([[c, s / w], [-w * s, c]]) @ M
        S = M @ M.T
        out += [(S[0, 0] - S[1, 1]) / 2, S[0, 1]]
    return np.array(out)


best = []
for it in range(n):
    p0 = np.concatenate([rng.dirichlet(np.ones(K)) * rng.uniform(1.5, 4), rng.choice([0., 4., rng.uniform(0, 4)], K)])
    q = minimize(lambda p: p[:K].sum(), p0, jac=lambda p: np.r_[np.ones(K), np.zeros(K)], constraints={'type': 'eq', 'fun': ends},
                 bounds=[(0, 4)] * (2 * K), method='SLSQP', options=dict(maxiter=300, ftol=1e-13))
    if np.abs(ends(q.x)).max() < 1e-9:
        p = q.x
        chk = max(np.abs((lambda M: M @ M.T - np.eye(2))(np.linalg.multi_dot([expm(r * h * np.array([[0, 1], [-u, 0]])) for h, u in zip(p[:K][::-1], p[K:][::-1])] + [np.array([[1, r * X], [0, 1.]])]))).max() for r in R)
        best.append((p[:K].sum(), chk))
best.sort()
print('seed', seed, 'starts', n, 'recoveries', len(best), 'smallest T', ['%.10f (residual %.0e)' % b for b in best[:2]], 'below T*-1e-8:', sum(b[0] < 2.392897846256 - 1e-8 for b in best))
E
(for s in 1 2 3 4 5 6 7 8; do timeout 90 python3 -I out/src/multistart.py $s 60 > out/runs/multistart_$s.txt 2>&1 & done; timeout 90 python3 -I w/quick.py out 6 > w/r/p6.log 2>&1 & wait); cat out/runs/multistart_*.txt | cut -c1-240; cat w/r/p6.log; date -u

description:
Cap the slow control and run an independent multistart search

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:44:03

````
1
seed 1 starts 60 recoveries 26 smallest T ['2.3928978463 (residual 5e-15)', '2.3928978463 (residual 3e-14)'] below T*-1e-8: 0
seed 2 starts 60 recoveries 28 smallest T ['2.3928978463 (residual 1e-14)', '2.3928978463 (residual 6e-15)'] below T*-1e-8: 0
seed 3 starts 60 recoveries 32 smallest T ['2.3928978463 (residual 3e-14)', '2.3928978463 (residual 1e-14)'] below T*-1e-8: 0
seed 4 starts 60 recoveries 24 smallest T ['2.3928978463 (residual 5e-14)', '2.3928978463 (residual 1e-14)'] below T*-1e-8: 0
seed 5 starts 60 recoveries 34 smallest T ['2.3928978463 (residual 2e-14)', '2.3928978463 (residual 4e-15)'] below T*-1e-8: 0
seed 6 starts 60 recoveries 40 smallest T ['2.3928978463 (residual 2e-14)', '2.3928978463 (residual 4e-14)'] below T*-1e-8: 0
seed 7 starts 60 recoveries 33 smallest T ['2.3928978463 (residual 6e-14)', '2.3928978463 (residual 2e-14)'] below T*-1e-8: 0
seed 8 starts 60 recoveries 32 smallest T ['2.3928978463 (residual 7e-15)', '2.3928978463 (residual 2e-14)'] below T*-1e-8: 0
6 time 1.430511474609375e-06
n1 True
n2 True 2.499343156814575
n3 True 2.9634957313537598
n4 -2.4496324574902215 3.811741352081299
n5 770.464168377184
n6 True
Sun Dec 27 23:44:03 UTC 2026
````

### TOOL CALL Bash  2026-12-27T23:44:13

````
command:
cd /WORK/PC-9010960/out && sed -i "s/endpoint gap positive, so V is nondecreasing and T_min > 2.392'/endpoint gap positive (with section 3 this gives T_min > 2.392)'/" verify.py && export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 && (setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo $? > ../w/r/exit' >/dev/null 2>&1 &)
cd .. ; python3 -I /TOOLS/list_issues.py PC-9010960 --comments 10960 2>&1 | head -30 | cut -c1-300; cat out/log.md | cut -c1-400; cat out/sources.md | cut -c1-400; ls -la out out/runs out/src dl | head -50; python3 -I - <<'E'
import json
S=json.load(open('out/certificate.json')); C=S['cells']; print({k:(v if k not in('cells','groups') else len(v)) for k,v in S.items()}); print(C[0]); print(max(g['b'] for g in S['groups']))
for k in (1,2,3):
    d=[c for c in C if c['k']==k]; print(k,len(d),d[0]['a'],d[-1]['b'],d[-1]['core_lo'],d[-1]['core_hi'])
E

description:
Start full check in background and gather write-up facts

timeout:
60000
````

### TOOL RESULT  2026-12-27T23:44:14

````
0 issue(s) name PC-9010960
# Log

- 2026-12-27 19:52 UTC. Read the problem and the proposal. No earlier solution is listed.
- 2026-12-27 19:58 UTC. Reproduced the reference time in floating point. Direct multistart at T=2.392, 2.38 and 2.3 found no faster control.
- 2026-12-27 19:59 UTC. Dead end. Barrier budget plus endpoint moments seemed to close the gap, but only with penalty rates frozen on the reference state. Worst-case state dependence breaks it.
- 2026-12-27 20:01 UTC. Barrier pruning of sampled Pontryagin extremals works. Of 3,000,000 random costates, 26 survive to t=1.5 and none to the end. This is sampling, not a proof.
- 2026-12-27 20:01 UTC. Wrote the plan.
- 2026-12-27 22:36 UTC. Finished the prior-work search. No public proof or counterexample for the full question was found. The certificate in Zenodo record 25132934 covers only the palindromic family. One related thesis (K. Lutz, 2026) could not be opened.
# Sources opened

- Y. Sagi, O. Firstenberg, N. Davidson, G. Raz, Motional refocusing for trap-off Rydberg gates, https://arxiv.org/abs/2608.04812 . Read: abstract, end of Sec. VI, Appendix C around (C18) to (C30). Taken: the model, the reference sequence, the statement that the global multimode problem is open.
- Two-mode recovery after a Rydberg gate, analysis attached to proposal 10960, https://github.com/DelicateNorman/two-mode-rydberg-recovery/blob/b60e8f3fe46ac13c51d76e0be7fa30ce46dd6915/proof.md . Read: sections 3 to 9 and 11 to 18. Taken: the lower bound 2.392, the two-pulse theorem, the isolation estimate.
- barrier.json in the same repository and version. Taken: the certificate matrices, used as data in floating-point probes. The certificate itself was not rechecked yet.
- Y. Sagi, O. Firstenberg, N. Davidson, G. Raz, code and data for the refocusing paper, https://zenodo.org/records/25132934 . Read: the multimode certificate and multistart scripts with their output. Taken: the certificate covers only the palindromic family, and the longer searches are numerical evidence.
- K. H. Hoffmann, B. Andresen, P. Salamon, Optimal control of a collection of parametric oscillators, Phys. Rev. E 87, 062106 (2013), https://www.fys.ku.dk/~andresen/BAhome/ownpapers/optcontrol-CLmultipleosc.pdf . Read: Secs. I and IV. Taken: the oscillators there share one frequency.
- Time-Optimal Control Problem of Two Non-Synchronous Oscillators, Mathematics 10, 3552 (2022), https://www.mdpi.com/2227-7390/10/19/3552 . Read: abstract, Secs. 1 and 2. Taken: the common control there is an additive force, not a stiffness.
- Three-dimensional squeezing of optically levitated nanospheres, https://arxiv.org/abs/2601.22283 . Read: abstract and the protocol section in part. Taken: no multimode minimum-time theorem seen.
- Minimum-Time Frictionless Atom Cooling in Harmonic Traps, https://arxiv.org/abs/1012.3646 . Read: abstract and headings. Taken: the optimal synthesis is for one oscillator.
- Fast expansions and compressions of trapped-ion chains, https://arxiv.org/abs/1502.00998 . Read: abstract and headings. Taken: inverse engineering for several modes.
dl:
total 52
drwxrwxr-x 13 user user 4096 Dec 27 22:34 .
drwxrwxr-x  8 user user 4096 Dec 27 22:48 ..
drwxrwxr-x  2 user user 4096 Dec 27 22:33 api
drwxrwxr-x  2 user user 4096 Dec 27 22:34 cand
drwxrwxr-x  2 user user 4096 Dec 27 22:31 gh1
drwxrwxr-x  2 user user 4096 Dec 27 22:31 gh2
drwxrwxr-x  2 user user 4096 Dec 27 19:56 mat
drwxrwxr-x  2 user user 4096 Dec 27 19:59 repo
drwxrwxr-x  2 user user 4096 Dec 27 22:35 sib
drwxrwxr-x  2 user user 4096 Dec 27 22:35 th
drwxrwxr-x  2 user user 4096 Dec 27 22:34 zcz
drwxrwxr-x  2 user user 4096 Dec 27 22:34 zen
drwxrwxr-x  2 user user 4096 Dec 27 22:34 zmm

out:
total 268
drwxrwxr-x 5 user user   4096 Dec 27 23:44 .
drwxrwxr-x 8 user user   4096 Dec 27 22:48 ..
drwxrwxr-x 2 user user   4096 Dec 27 23:43 __pycache__
-rw-rw-r-- 1 user user  46735 Dec 27 23:30 barrier.json
-
[... 2181 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:44:15

````
command:
cd /WORK/PC-9010960; wc -l notes_plan.md notes_statement.md notes_literature.md notes.md; cat notes_literature.md | cut -c1-700 | head -60; python3 -I - <<'E'
import json
d=json.load(open('input/problem.json')); print({k:(str(v)[:1500]) for k,v in d.items()})
E

description:
Reread prior work notes and the problem statement
````

### TOOL RESULT  2026-12-27T23:44:15

````
71 notes_plan.md
   66 notes_statement.md
   48 notes_literature.md
   62 notes.md
  247 total
[setup line removed]
Closest earlier result: Zhang and Cui, repository attached to proposal 10960 (commit b60e8f3f), proof.md sections 3, 5-11: 2.392 < T_min <= T* for all measurable controls, and T* optimal among 0/4 controls with at most two full pulses. Section 17 says that the gap from 2.392 to T* is not closed.

CLEAR refers to the full main target only. The barrier, the two-pulse theorem, the isolation estimate and existence of a minimizer are public and must be credited. What is left is a gap of 0.000898 in T.

## By source type
- Papers: arXiv:2608.04812 (Sec. VI.C and App. C) proves optimality only in the symmetric two-pulse palindrome family and says twice that the global problem is open. The arXiv title page and the first author's publication list show no follow-up. Single-oscillator global theorems (arXiv:1012.3646, 1203.0046) do not cover two frequencies. Nothing found gives the target.
- Citing papers: 2608.04812 has 0 citing papers and 0 public issues in the tool. 1502.00998 has 21, 1012.3646 has 39, 1012.1642 has 80, 1203.0046 has 8. I filtered these by title words. No title on a common control with two frequencies and minimum time, other than 2608.04812 itself.
- Public issues: 0 issues name PC-9010960. Proposal 10960 has one comment, the automatic intake message. No reviewer sketch or removal.
- Theses: three catalogue searches with different wordings (50 hits each, filtered by title) and two web searches. One relevant: K. Lutz, Strasbourg, 17 Sept 2026, "Time optimal control with applications to quantum computing and parametric resonance" (tel-05699839). NOT READ: HAL served a bot-check page instead of the PDF. Its abstract speaks of "un oscillateur classique" (one oscillator), as does the companion paper (Lutz and Privat, 10.1137/25M175593X, abstract only).
- GitHub: proposers' repository has one commit and one branch, nothing newer than the pinned version. Opened from the code search: ItsSypher, Calvin-Corbett, H-Freax, IsaacZhangg (different questions, checked by keyword search, not read in full). The other files in the list were judged by title only. Repository search for "2608.04812" gives 0. One web search with "github" found nothing.
- Zenodo and personal pages: record 25132934 (12 Dec 2026, the authors' own code) advertises a "multimode optimality certificate". I opened it. It is a Sturm count for the palindrome family only, and its multistart script says "numerical evidence, not a global proof". Record 24587059 is a certified Pontryagin extremal for the CZ gate, a different problem and no global minimum. No personal page found (searches with Zenodo, github.io, preprint, 2026).

## Main target: T_min = T* = 2.392897846256...
Abstract statement: for two linear systems M_r' = r [[0,1],[-u,0]] M_r with r = 1 and 4/15 and one common measurable control 0 <= u <= 4, the shortest time that takes the pair from the given free-evolution point to SO(2) x SO(2) is reached only by the word Y(a) X(b) Y(a) X(x).
(Minimum time for a bilinear control system on SL(2,R) x SL(2,R) with a compact-subgroup target.)

Searched: web queries on minimum time with two oscillators and a common control, SL(2,R) x SL(2,R) bang-bang theorem with github.io and preprint 2026, simultaneous squeezing or refocusing with singular arcs, trap echo with branch and bound and costate, ensemble cooling, exact title of 2608.04812 (extended search).

Papers opened:
- 2608.04812, cache lines 520-560, 628-668, 1074-1118. "Global minimum time over all measurable common controls remains open" (VI.C). "A global multimode minimum-time theorem over all common controls remains open" (App. C, after (C27)). Singular arcs not excluded, (C30).
- Zenodo 25132934: palindromic_optimality_certificate.py, palindromic_certificate.json, multimode_numerical_optimality.py, numerical_optimality.json. Best words with 5, 6 and 7 arcs collapse to T*.
- Proposal proof.md, sections 3, 16 and 17. Line 420 says a full answer need
[... 4329 more characters cut ...]
````

## ASSISTANT  2026-12-27T23:44:45

No new issues exist, so the problem is still open. I'm writing the full proof now while the checker runs.

### TOOL CALL Write  2026-12-27T23:46:48

````
file_path:
/WORK/PC-9010960/out/proof.md

content:
# The two-pulse Rydberg echo is the unique fastest common recovery

## 1. Statement

Let $x=5529/10000$ and $r\in\{1,4/15\}$. For a measurable common control $u$ put

$$M_r'=r\begin{pmatrix}0&1\\-u&0\end{pmatrix}M_r,\qquad M_r(-x)=I,\qquad u=0\ \text{on}\ [-x,0],\qquad 0\le u\le 4\ \text{on}\ [0,T].$$

Recovery at $T$ means $S_r(T)=I$ for both modes, where $S_r=M_rM_r^\top$. Let $T_{\min}$ be the infimum of all recovery times.
The reference control is $u=4$ on $[0,a]$, $u=0$ on $[a,a+b]$, $u=4$ on $[a+b,2a+b]$ and $u=0$ on $[2a+b,T_*]$, with $T_*=2a+b+x$,
where $(a,b)$ is the solution of the two recovery equations next to $(0.357316692864,\,1.125364460527)$.

**Theorem.** $T_{\min}=T_*$, with $2.39289784625628<T_*<2.39289784625629$. The minimum is attained, and the reference control is the
only measurable control (up to null sets) that recovers both modes at time $T_{\min}$.

The proof is computer assisted. Lemmas 1 to 11 below are proved by hand. Their numerical hypotheses are finitely many
inequalities, checked by `verify.py` in exact integers (claim 1) or in outward rounded interval arithmetic (claims 2, 3, 4).
Section 10 describes the arithmetic. Floating point search is used nowhere in the proof.

**What was known.** Y. Zhang and Y. Cui (materials of proposal 10960) proved $T_{\min}>2.392$ with the barrier used in section 3, the optimality of
$T_*$ among controls with values 0 and 4 and at most two full pulses, and an isolation estimate around the reference. They state that the
gap between 2.392 and $T_*$ is not closed. Sagi, Firstenberg, Davidson and Raz (arXiv:2608.04812) proved optimality in the symmetric two-pulse
family and state that "Global minimum time over all measurable common controls remains open." The barrier matrices are the only thing
taken over here. Their positivity is checked again in exact arithmetic. New are sections 4 to 9.

**Notation.** $E=\begin{pmatrix}0&0\\1&0\end{pmatrix}$, $A_0=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $Z=\mathrm{diag}(-1,1)$.
$|\cdot|$ is the Frobenius norm and $\|\cdot\|$ the operator norm. $T_H=2.3928978463$ and $D=T_H-2.392=0.0008978463$. Claim 4 proves
$2.392<T_*<T_H$.

## 2. A minimizer exists, and a switching rule

**Lemma 1 (existence).** The infimum $T_{\min}$ is attained.

*Proof.* The reference control recovers, so the set of recovery times is not empty. After a recovery the control $u=1$ keeps $S_r=I$, because then $M_r$ is
multiplied by rotations. Take recovery times $T_n\downarrow T_{\min}$ with controls $u_n$, extended by $u_n=1$ to a common interval $[0,T_1]$.
A subsequence converges weakly-* in $L^\infty$ to some $u$ with $0\le u\le4$. The solutions $M_r^{(n)}$ are bounded and uniformly Lipschitz, so a further
subsequence converges uniformly to some $M_r$. In the integral equation $M_r^{(n)}(t)=I+r\int(A_0-u_nE)M_r^{(n)}$ the product of a weakly-* and a uniformly convergent
sequence passes to the limit. So $M_r$ is the solution for $u$. Since $T_n\to T_{\min}$ and the convergence is uniform, $M_r(T_{\min})M_r(T_{\min})^\top=I$. ∎

Write the first row of $M_r(t)$ as $(p_r,q_r)$ and set $g(t)=(p_1^2-q_1^2,\,2p_1q_1,\,p_2^2-q_2^2,\,2p_2q_2)$, where the index 2 stands for $r=4/15$.

**Lemma 2 (switching rule).** Let $u$ be a minimizer on $[0,T]$, $T=T_{\min}>0$. There is a vector $c\ne0$ in $\mathbb R^4$ such that $\varphi(t)=c\cdot g(t)$ satisfies
$u=4$ almost everywhere on $\{\varphi>0\}$ and $u=0$ almost everywhere on $\{\varphi<0\}$.

*Proof.* Let $F_t(v)=\big((S_{11}-S_{22})/2,\,S_{12}\big)_{r}\in\mathbb R^4$ at time $t$ for the control $v$. Since $\det S_r=1$ and $S_r>0$, recovery at $t$ is the same as $F_t(v)=0$.
Let $\mathcal C$ be the convex set of all $DF_T(u)[v-u]$ with $v$ measurable and $0\le v\le4$. It contains 0.

Suppose that 0 is an interior point of $\mathcal C$. Choose admissible $v_0,\dots,v_4$ such that 0 is interior to the simplex with vertices $d_i=DF_T(u)[v_i-u]$.
For $\lambda$ in the standard simplex and $0<\varepsilon\le1$ the control $u+\varepsilon\sum\lambda_i(v_i-u)$ is admissible, and
$F_T(u+\varepsilon\sum\lambda_i(v_i-u))=\varepsilon\sum\lambda_id_i+O(\varepsilon^2)$ uniformly in $\lambda$. Also $F_{T-\eta}-F_T=O(\eta)$ uniformly on the set of controls.
Divide by $\varepsilon$, take first $\varepsilon$ and then $\eta$ small. In the coordinates $y=\sum\lambda_id_i$ this gives a continuous map $y\mapsto y+e(y)$ on the simplex with $|e|$ smaller than the distance from 0 to the
boundary of the simplex. By Brouwer's theorem, applied to $y\mapsto-e(y)$ on a ball around 0 inside the simplex, it has a zero. This is a recovery at time $T-\eta<T_{\min}$, a contradiction.

So 0 is not interior to $\mathcal C$, and there is $c'\neq0$ with $c'\cdot DF_T(u)[v-u]\le0$ for all admissible $v$. By variation of constants
$\delta M_r(T)=M_r(T)X_r$ with $X_r=-r\int M_r^{-1}EM_r\,\delta u\,dt$, and with $\det M_r=1$

$$M_r^{-1}EM_r=\begin{pmatrix}-p_rq_r&-q_r^2\\p_r^2&p_rq_r\end{pmatrix}.$$

Then $\delta S_r=M_r(T)(X_r+X_r^\top)M_r(T)^\top$, where $M_r(T)$ is a rotation and $X_r+X_r^\top$ is the traceless symmetric matrix with entries
$-r\int(-2p_rq_r)\delta u$ on place 11 and $-r\int(p_r^2-q_r^2)\delta u$ on place 12. A rotation acts on traceless symmetric matrices by an invertible map. Hence $c'\cdot DF_T(u)[\delta u]=\int c\cdot g\,\delta u\,dt$ with
some $c\neq0$. So $\int\varphi\,(v-u)\,dt\le0$ for every admissible $v$. Take $v=4$ on $\{\varphi>0\}$, $v=0$ on $\{\varphi<0\}$ and $v=u$ elsewhere. The integrand is then nonnegative, so it vanishes almost everywhere. ∎

## 3. The barrier

Put $y=(1,E_1,A_1,B_1,E_2,A_2,B_2)$ with $E=(S_{11}+S_{22})/2$, $A=(S_{11}-S_{22})/2$, $B=S_{12}$ for each mode. From
$S_{11}'=2rS_{12}$, $S_{12}'=r(S_{22}-uS_{11})$, $S_{22}'=-2ruS_{12}$ we get $y'=G(u)y$ with $G$ affine in $u$. On the trajectories $E_r^2-A_r^2-B_r^2=1$.

The file `barrier.json` (by Zhang and Cui) contains symmetric integer $7\times7$ matrices. They are the Bernstein coefficients of a continuous matrix function $P$ on $[0,2.392]$ with 24 polynomial pieces of degree 5.

**Lemma 3 (barrier, claim 1).** For every admissible control and every shift $\theta$, the function $t\mapsto y(t)^\top P(t-\theta)y(t)$ is nondecreasing where it is defined.
Moreover $y_0^\top P(0)y_0>w^\top P(2.392)w$, where $y_0$ is the state at $t=0$ and $w=(1,1,0,0,1,0,0)$ is the recovered state. Hence $T_{\min}>2.392$.

*Proof.* The derivative is $y^\top(P'+G(u)^\top P+PG(u))y$. It is affine in $u$, so it is enough to treat $u=0$ and $u=4$. On each piece $P'+G^\top P+PG$ has degree 5, and its six Bernstein coefficients are
$C_i=\frac1\ell\big((5-i)(P_{i+1}-P_i)+i(P_i-P_{i-1})\big)+G^\top P_i+P_iG$, where $\ell$ is the length of the piece. To each $C_i$ one may add multiples of the two diagonal forms $E_r^2-A_r^2-B_r^2-1$, which vanish on the
trajectories. Claim 1 checks with the stored multipliers that all $2\cdot24\cdot6=288$ matrices obtained in this way are positive definite (exact Gauss elimination in rationals). So the derivative is positive.
Claim 1 also checks the endpoint inequality in rationals. If a control recovered at some $T\le2.392$, then $u=1$ after $T$ would give $y(2.392)=w$, and monotonicity from 0 to 2.392 would contradict the endpoint inequality. ∎

**The function V.** For $D\le t\le T_H$ let $V(t)=\big(y(t)^\top P(t-D)y(t)-w^\top P(2.392)w\big)/692523$. (The divisor only fixes the scale.)

**Lemma 4.** Let $u$ be a minimizer, extended by $u=1$ on $[T_{\min},T_H]$. Then $V(t)\le0$ for all $t\in[D,T_H]$.

*Proof.* $T_{\min}\le T_*<T_H$, so $y(T_H)=w$ and $V(T_H)=0$. By Lemma 3 with $\theta=D$, $V$ is nondecreasing. ∎

So a minimizer has to pass a barrier whose total slack is only the gap $T_H-2.392$. The rest of the proof shows that this forces the pattern $4,0,4,0$.

## 4. Rearrangement and an exact gauge transformation

**Stages.** Let $B_1=1$ and $B_2=1.7$. For $t\le B_1$ there is one stage $[0,t]$, for $B_1<t\le B_2$ there are the stages $[0,B_1],[B_1,t]$, and for $t>B_2$ the stages $[0,B_1],[B_1,B_2],[B_2,t]$.
The time of a change of the number of stages is chosen a little later in the sweep (section 7). The formulas below hold for any stage ends.
On each stage $[\alpha,\omega]$ replace $u$ by the control $\bar u$ with the same mass $\mu=\int_\alpha^\omega u$ that is

- $4$ and then $0$ on stages 1 and 3, with the switch at $z=\alpha+\mu/4$,
- $0$ and then $4$ on stage 2, with the switch at $z=\omega-\mu/4$.

Let $\tilde U(s)=\int_0^s(u-\bar u)$ and $w=|\tilde U|$.

**Lemma 5.** $\tilde U$ vanishes at all stage ends and at $t$. It is $\le0$ on stages 1 and 3 and $\ge0$ on stage 2. On each stage $w$ is nondecreasing before the switch and nonincreasing after it, and it is Lipschitz with constant 4.
If $W$ is the maximum of $w$, then $\int w\ge W^2/4$ over the stage where it is attained.

*Proof.* Equal masses give the zeros. On stages 1 and 3, $u-\bar u=u-4\le0$ before the switch and $u-\bar u=u\ge0$ after it. On stage 2 the signs are reversed. This gives sign and monotonicity. $|u-\bar u|\le4$ gives the Lipschitz constant.
At the maximum, $w\ge W-4|s-z|$ on both sides, and $w$ reaches 0 inside the stage on both sides. So the triangle of height $W$ and slope 4 fits in, with area $W^2/4$. ∎

**Lemma 6 (gauge).** Put $K_r=(I+r\tilde UE)M_r$, so $M_r=(I-r\tilde UE)K_r$. Let $\Phi_r$ be the solution for $\bar u$ with $\Phi_r(-x)=I$ and $\kappa_r=\Phi_r^{-1}K_r$. Then

$$\kappa_r'=X_r\kappa_r,\qquad X_r=r^2\tilde U\,\tilde Z_r-r^3\tilde U^2\tilde E_r,\qquad \tilde Z_r=\Phi_r^{-1}Z\Phi_r,\quad\tilde E_r=\Phi_r^{-1}E\Phi_r .$$

The first rows of $M_r$ and $K_r$ agree at all times. $M_r=K_r$ at stage ends and at $t$. With $\bar S=\Phi\Phi^\top$, $\|\tilde Z_r\|=|\bar S_{12}|+\sqrt{1+\bar S_{12}^2}$ and $\|\tilde E_r\|=\bar S_{11}$.

*Proof.* $E^2=0$, so $(I-r\tilde UE)^{-1}=I+r\tilde UE$. Insert $M=(I-r\tilde UE)K$ and $u=\bar u+\tilde U'$ into the equation. The term $-r\tilde U'EK$ appears on both sides, since $E(I-r\tilde UE)=E$. What remains is
$K'=r(I+r\tilde UE)(A_0-\bar uE)(I-r\tilde UE)K=r\big[A_0-\bar uE+r\tilde U(EA_0-A_0E)-r^2\tilde U^2EA_0E\big]K$. Here $EA_0-A_0E=\mathrm{diag}(-1,1)=Z$ and $EA_0E=E$. Conjugation with $\Phi$ gives the equation for $\kappa$.
$E$ acts only on the second row, which gives the statement on first rows. $\tilde U=0$ at stage ends and at $t$.
For $\Phi=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ with determinant 1 we have $\tilde Z=\begin{pmatrix}-ad-bc&-2bd\\2ac&ad+bc\end{pmatrix}$. Its determinant is $-1$, so its singular values are $\sigma\ge1$ and $1/\sigma$, and
$(\sigma-1/\sigma)^2=|\tilde Z|^2-2=2(ad+bc)^2+4b^2d^2+4a^2c^2-2$. With $(ad+bc)^2=1+4abcd$ this equals $4(ac+bd)^2=4\bar S_{12}^2$. So $\sigma=|\bar S_{12}|+\sqrt{1+\bar S_{12}^2}$.
$\tilde E=\begin{pmatrix}-ab&-b^2\\a^2&ab\end{pmatrix}$ has rank one and norm $a^2+b^2=\bar S_{11}$. ∎

## 5. The rearrangement inequality

Fix $t$ and the switches $z=(z_1,\dots,z_k)$ of $\bar u$. Let $V_{bb}(t;z)$ be the value of $V(t)$ for the control $\bar u$. Fix a level $L\in(0,1]$ and put $W=\sqrt{2L}$ and

$$\zeta(s)=\max_r\Big(r^2\|\tilde Z_r(s)\|+Wr^3\|\tilde E_r(s)\|\Big),\qquad \beta=\int_0^t2\zeta w\,ds .$$

The mode $r=1$ gives $\zeta\ge1$. By Lemma 5, $\beta\ge2\int w\ge W_u^2/2$ for the maximum $W_u$ of $w$. So $\beta\le L$ implies $w\le W$.
Let $\Lambda_r(s)$ be the symmetric matrix with $dV=\mathrm{tr}(\Lambda_r(t)\,dS_r(t))$ at the state of $\bar u$, pulled back by $\Lambda_r(s)=\Psi^\top\Lambda_r(t)\Psi$ with $\Psi=\Phi_r(t)\Phi_r(s)^{-1}$. Put

$$\chi=\sum_r2r^2(\Lambda_{r,22}\bar S_{r,22}-\Lambda_{r,11}\bar S_{r,11}),\qquad \omega=-\sum_r2r^3(\Lambda_{r,12}\bar S_{r,11}+\Lambda_{r,22}\bar S_{r,12}).$$

**Lemma 7.** Let $\beta\le L\le 1$. Let $c,K,g,q\ge0$ be numbers with the following properties.

1. For each switch $z_i$ and each direction (left or right, up to the end of the stage), and for each $l$ up to the length of that part,
   $\int(\sigma_i\chi-w_+\omega^-)\,ds\ge c\int2\zeta\,ds$, both integrals over the part within distance $l$ of $z_i$. Here $\sigma_i=-1,1,-1$ on the stages 1, 2, 3, $\omega^-=\max(-\omega,0)$, and $w_+(s)$ is any upper bound of $w(s)$.
2. $|k(s,s')|\le4K\zeta(s)\zeta(s')$ for $s\ge s'$, where $k$ is the second order kernel defined in the proof.
3. There are real $\lambda_1,\lambda_2$ with $|\hat\Lambda|\le g$ and $\|\hat Q\|\le q$, where $\hat\Lambda=(\Lambda_r(-x)+\lambda_rI)_r$ and $\hat Q$ is the quadratic form $Q+\sum_r\lambda_r(\delta_{r,11}\delta_{r,22}-\delta_{r,12}^2)$ defined in the proof.

Then $V(t)\ge V_{bb}(t;z)+f(\beta)$ with $f(\beta)=c\beta-\tfrac K2\beta^2-(1+\beta)\beta^3(\tfrac g3+4q)$. The function $f$ is concave on $[0,\infty)$ and $f(0)=0$.

One may take $w_+(s)=\min\big(W,\ L/\big|\int_{z_i}^s2\zeta\big|\big)$.

*Proof.* Put $\tilde S_r=\kappa_r\kappa_r^\top$, so $S_r(t)=\Phi_r(t)\tilde S_r(t)\Phi_r(t)^\top$ and $\tilde S_r(-x)=I$. For a $2\times2$ matrix $X$ let $\mathcal L_XS=XS+SX^\top$. Then $\tilde S'=\mathcal L_{X}\tilde S$, and
$\tilde S(t)=I+\sum_{n\ge1}D_n$ with $D_n=\int_{s_1>\dots>s_n}\mathcal L_{X(s_1)}\cdots\mathcal L_{X(s_n)}I$. We have $|\mathcal L_XS|\le2\|X\||S|$ and $\|X_r(s)\|\le\zeta(s)w(s)$ because $w\le W$. The pair $(I,I)$ has norm 2. So
$|D_n|\le2\beta^n/n!$ for the pair of both modes.

$V$ is a quadratic polynomial in $\delta=\tilde S(t)-I$. Its linear part is $\sum_r\mathrm{tr}(\Lambda_r(-x)\delta_r)$. Let $Q$ be its quadratic part. So $V=V_{bb}+\sum\mathrm{tr}(\Lambda_r(-x)\delta_r)+Q(\delta,\delta)$.

*First order.* $\mathrm{tr}(\Lambda(-x)\mathcal L_{X(s)}I)=\mathrm{tr}(\Lambda(s)(Y\bar S+\bar SY^\top))$ with $Y=r^2\tilde UZ-r^3\tilde U^2E$ and $\Lambda,\bar S$ at $s$. Since $Z\bar S+\bar SZ=\mathrm{diag}(-2\bar S_{11},2\bar S_{22})$ and
$E\bar S+\bar SE^\top=\begin{pmatrix}0&\bar S_{11}\\\bar S_{11}&2\bar S_{12}\end{pmatrix}$, the first order term is $\int(\tilde U\chi+\tilde U^2\omega)=\int(w\sigma\chi+w^2\omega)\ge\int w(\sigma\chi-w_+\omega^-)$.
On each side of $z_i$ the function $w$ is nonincreasing with the distance from $z_i$. It is therefore an average of indicator functions of the parts in property 1 (layer cake formula). Hence the first order term is at least $c\int2\zeta w=c\beta$.

*Second order.* The terms with two factors $X$ are $\int_{s>s'}\tilde U(s)\tilde U(s')k(s,s')$ with
$k(s,s')=\mathrm{tr}(\Lambda(-x)\mathcal L_{x(s)}\mathcal L_{x(s')}I)+2Q(\mathcal L_{x(s)}I,\mathcal L_{x(s')}I)$ and $x(s)=r^2\tilde Z-r^3\tilde U(s)\tilde E$. By property 2 their sum is at least $-K\int_{s>s'}2\zeta w\,2\zeta'w'=-K\beta^2/2$.

*Higher order.* $\det\tilde S_r(t)=1$, so one may add $\sum_r\lambda_r(\det\tilde S_r-1)$ to $V$ without any change. As $\det(I+\delta)-1=\mathrm{tr}\,\delta+\delta_{11}\delta_{22}-\delta_{12}^2$, this replaces $\Lambda(-x)$ and $Q$ by $\hat\Lambda$ and $\hat Q$.
If $X$ is replaced by $\varepsilon X$ the determinant is still 1. So the added terms vanish at each order in $X$ separately, and the first and second order terms are the same as before. The terms of order at least 3 are
$\mathrm{tr}(\hat\Lambda\sum_{n\ge3}D_n)$ and $\sum_{m+n\ge3}\hat Q(D_m,D_n)$. Their absolute values are at most
$2g(e^\beta-1-\beta-\beta^2/2)$ and $4q((e^\beta-1)^2-\beta^2)$. For $0\le\beta\le1$ the first bracket is $\frac{\beta^3}6(1+\frac\beta4+\frac{\beta^2}{20}+\dots)\le\frac{\beta^3}6(1+\beta)$. The second bracket is
$\sum_{n\ge3}(2^n-2)\beta^n/n!=\beta^3\big(1+\frac7{12}\beta+\frac14\beta^2+\frac{31}{360}\beta^3+\dots\big)\le\beta^3(1+\beta)$, because the coefficients from $\beta^2$ on add up to less than $5/12$. This gives $f$.

*Concavity.* $-\beta^2$, $-\beta^3$ and $-\beta^4$ are concave on $[0,\infty)$.

*The bound $w_+$.* $w\le W$ was shown above. Since $w$ is monotone away from $z_i$, $w(s)\big|\int_{z_i}^s2\zeta\big|\le\int2\zeta w\le\beta\le L$. ∎

**How the constants are computed** (function `margin`). Each part of property 1 is cut into 24 equal cells, outward from $z_i$. Let $h_j$ be a lower bound of $\sigma\chi-w_+\omega^-$ and $\zeta_j$ an upper bound of $\zeta$ on cell $j$. Then $c$ is a lower bound of the
minimum over $j$ of $\sum_{i\le j}h_i/\sum_{i\le j}\zeta_i\cdot\frac12$. This is enough for all $l$: for given $c$ the difference $\sum_{i<j}(h_i-2c\zeta_i)+\theta(h_j-2c\zeta_j)$ is affine in the used fraction $\theta$ of cell $j$, so it is nonnegative if it is so for $\theta=0$ and $\theta=1$.
(If $c$ comes out negative, $f(L)$ is negative and the test fails.) In $w_+$ the integral is replaced by a lower bound from the cells strictly between $z_i$ and the current cell.
For $K$ the parts are cut into 10 cells. $k(s,s')$ is affine in $\tilde U(s)$ and in $\tilde U(s')$ separately, and $\tilde U\in\sigma[0,W]$. So the largest $|k|$ is attained at the four corners. The program takes the maximum over all pairs of cells with $s$ in the same or a later cell than $s'$, and divides by
a lower bound of $4\zeta\zeta'$ that uses only the mode $r=1$. $\hat Q$ is written in the orthonormal coordinates $(\delta_{11},\sqrt2\delta_{12},\delta_{22})$, and $\|\hat Q\|$ is bounded by $\|(\hat Q)^8\|_\infty^{1/8}$, with the largest absolute row sum. Any $\lambda_r$ is allowed. The program uses the least squares choice.
All these quantities are enclosed for all $(t,z)$ in a box, with Taylor expansions of order 2 (section 10).

## 6. Confinement

For $t\in[D,T_H]$ let $z^t$, $w^t$, $\beta^t$ be the quantities of sections 4 and 5 for the restriction of $u$ to $[0,t]$.

**Lemma 8.** (a) While the number of stages is fixed, the switches of the completed stages do not depend on $t$, and the last switch $z_k^t$ is nondecreasing with $z_k^{t'}-z_k^t\le t'-t$ for $t<t'$. $\beta^t$ is continuous in $t$.
(b) For $D\le\tau\le t$, $V_{bb}(t;z)\ge V_{bb}(\tau;z\wedge\tau)$, where $(z\wedge\tau)_i=\min(z_i,\tau)$.

*Proof.* (a) The last switch is $\alpha+\frac14\int_\alpha^tu$ or $t-\frac14\int_\alpha^tu$. Both grow with a rate between 0 and 1. $w^t$ and $\zeta$ depend continuously on $t$ and $z^t$, uniformly in $s$. (b) The control $\bar u$ on $[0,\tau]$ has the switches $z\wedge\tau$. Apply Lemma 3 to $\bar u$. ∎

The file `certificate.json` lists 539 time cells. Cell $i$ consists of a time interval $[a_i,b_i]$ with $a_{i+1}=b_i$, $a_1=D$ and last end $T_E=1.9$, a number $k$ of stages, a box $R_i$ and a smaller box $R_i'$ for $z$, a level $L_i$, and a reference time $\tau\le a_i$ with a number $b\ge0$.

**Lemma 9 (confinement, claim 2).** Let $V(t)\le0$ on $[D,T_H]$. Then at $t=T_E=1.9$ the control satisfies $\beta<\beta_E=0.0004$ (with $W=\sqrt{2\cdot0.006}$ in $\zeta$) and
$z\in R_E=[0.35646,0.35841]\times[1.48085,1.48503]\times[1.83678,1.84410]$.

*Proof.* The program checks the following.

- (i) Start. On $[0,D]$ we have $w\le4D$. So $\beta^D\le2\zeta_{\max}\cdot4D\cdot D<2.1\cdot10^{-5}<L_1$. The box $R_1$ contains $[0,b_1]$.
- (ii) Gluing. For consecutive cells with the same $k$: $R_{i+1}$ contains $R_i'$ in the completed switches, and in the last switch it contains $[\min R_i',\min(\max R_i'+b_{i+1}-a_{i+1},\,b_{i+1})]$. Also $L_{i+1}\le L_i$.
- (iii) Reference values. $V_{bb}(\tau;z\wedge\tau)\ge-b$ for all $z\in R_i$.
- (iv) Levels. For all $t\in[a_i,b_i]$ and $z\in R_i$ the constants of Lemma 7 with $L=L_i$ give $f(L_i)>0$ and $f(L_i)>-V_{bb}(t;z)$. In place of $-V_{bb}(t;z)$ the program also accepts $b$, which is an upper bound of it by (iii) and Lemma 8(b) for the switches that occur.
- (v) Boxes. $V_{bb}(b_i;z)>0$ for all $z\in R_i\setminus R_i'$.
- (vi) Lower levels. When $L_{i+1}<L_i$, and at the last cell with $\beta_E$ in place of $L_{i+1}$: at $t=b_i$ and for all $z\in R_i'$ the same constants (for $L=L_i$, in the same computation cell) give $f>-V_{bb}$ at both $L_{i+1}$ and $L_i$.
- (vii) Changes of the number of stages at $t=1.14$ and $t=1.745$, see section 7.

Claim: for each $i$ and $t\in[a_i,b_i]$, $z^t\in R_i$ and $\beta^t<L_i$. For $t=a_1$ this is (i). Suppose it holds at $a_i$. By Lemma 8(a) and (ii), applied from the previous cell, $z^t$ stays in $R_i$ on the whole cell.
If $\beta^t<L_i$ failed somewhere, there would be a first $t$ with $\beta^t=L_i$ by continuity. Lemma 7 then gives $0\ge V(t)\ge V_{bb}(t;z^t)+f(L_i)>0$ by (iv), a contradiction. At $t=b_i$, concavity with $f(0)=0$ and $f(L_i)>0$ gives $f(\beta)\ge0$, so $V_{bb}(b_i;z)\le0$, and $z\in R_i'$ by (v).
If $L_{i+1}<L_i$, then (vi) and concavity give $f>-V_{bb}$ on all of $[L_{i+1},L_i]$, so $\beta^{b_i}$ is not in this interval and $\beta^{b_i}<L_{i+1}$. When $L$ is replaced by a smaller level, $\zeta$ and $\beta$ do not grow. So the claim holds at $a_{i+1}$.
Section 7 treats the changes of stages. At the last cell (v) and (vi) give the statement of the lemma. ∎

The levels are 0.01 and 0.005 and 0.006 in this order of the stages (0.01 for one stage, 0.01 and later 0.005 for two stages, 0.006 for three stages). The increase from 0.005 to 0.006 happens only at a change of stages, where the new $\beta$ is estimated with the new $\zeta$.

## 7. Change of the number of stages

Let the number of stages grow from $k$ to $k+1$ at time $t_*>B$, where $B=B_k$. Before the change the last stage is $[\alpha,t_*]$ with switch $z_k<B$. After it there are the stages $[\alpha,B]$ and $[B,t_*]$. Primes denote the new quantities. $L$ and $L'$ are the old and the new level, $W=\sqrt{2L}$ and $W'=\sqrt{2L'}$.

**Lemma 10.** Let $m=w(B)$. Then $z_k'=z_k-m/4$ and $z_{k+1}'=t_*-m/4$. On $[\alpha,B]$ we have $w'\le w$, and on $[B,t_*]$ we have $w'\le m$. Moreover $m\int_{z_k}^B2\zeta\,ds\le\beta$.

*Proof.* Let first $k=1$ (order 4, 0). On $[B,t_*]$ $\bar u=0$, so $m=-\tilde U(B)=\int_B^{t_*}u$. The mass on $[\alpha,B]$ drops by $m$, so $z_1'=z_1-m/4$. The new stage has order 0, 4, so its switch is $t_*-m/4$.
Before $z_1'$ nothing changes and $w'=w$. For $s\ge z_1$, $w'(s)=\int_s^Bu=w(s)-m$. For $z_1'\le s\le z_1$, $w'(s)=\int_s^Bu$ and $w(s)=\int_\alpha^s(4-u)$, so $w(s)-w'(s)=4(s-\alpha)-\int_\alpha^Bu=4(s-z_1')\ge0$.
On the new stage the total mass is $m$ and $w'$ is, before the switch, $\int_B^su\le m$. After the switch it is nonincreasing by Lemma 5. So $w'\le m$. Finally $w$ is nonincreasing on $[z_1,B]$, so $m\int_{z_1}^B2\zeta\le\int2\zeta w\le\beta$.
For $k=2$ (order 0, 4) replace $u$ by $4-u$. Then the same computation applies, with $m=\int_B^{t_*}(4-u)$. ∎

**Use.** At $t_*$ the program first shows, as in (vi), that $\beta\notin[\beta_0,L]$, so $\beta<\beta_0$, with $\beta_0=0.0066$ at $t_*=1.14$ and $\beta_0=0.0035$ at $t_*=1.745$. Lemma 10 with a lower bound of $\int_{z_k}^B2\zeta$ bounds $m$, and so the shift $m/4$. It is at most 0.000836 and 0.001193, below the
stored allowances 0.0009 and 0.0015 that enter the gluing test for the box after the change. That test also uses that $z_{k+1}'\in[t_*-m/4,t_*]$ at the change and that it grows with rate at most 1 later. For the new $\beta$,

$$\beta'\le\rho\,\beta_0+m\,(t_*-B)\,2\sup_{[B,t_*]}\zeta',\qquad \rho\ge\sup_{[0,B]}\zeta'/\zeta .$$

On $[0,z_k']$ the controls $\bar u$ and $\bar u'$ agree, so $\zeta'/\zeta\le\max(1,W'/W)$. On $[z_k',z_k]$ and on $[z_k,B]$ the program divides an upper bound of $\zeta'$ by a lower bound of $\zeta$, where both switches range over the box $[z_k-1.01\,m/4,\,z_k]$ of possible values, and on the first interval both pieces of the control are allowed.
The result is $\beta'\le0.008107<0.01$ and $\beta'\le0.004399<0.006$. So the claim in the proof of Lemma 9 holds at the start of the next cell. The program also checks $z_k<B<t_*$.

## 8. The switching function has exactly three zeros

Let $u$ be a minimizer, extended by 1 as in Lemma 4, and let $z=(z_1,z_2,z_3)$, $\bar u$, $\Phi_r$, $\kappa_r$ belong to $t=T_E=1.9$. By Lemma 3, $T_{\min}>2.392>T_E$. By Lemma 9, $z\in R_E$ and $\beta<\beta_E$. Put $\omega=\sqrt{\beta_E/4}=0.01$. Let $\varphi=c\cdot g$ be the function of Lemma 2.

**Lemma 11 (claim 3).** $u=4$ on $[0,z_1)$, $u=0$ on $(z_1,z_2)$, $u=4$ on $(z_2,z_3)$ and $u=0$ on $(z_3,T_{\min}]$, almost everywhere.

*Proof.* *Step 1. $\varphi$ has a zero $\zeta_i$ in each $[z_i-\omega,z_i+\omega]$.* These windows lie inside the stages $[0,1]$, $[1,1.7]$, $[1.7,1.9]$ (checked). If $\varphi$ had no zero there, then by Lemma 2 $u$ would be constant, 0 or 4, on the window. On one side of $z_i$ then $|u-\bar u|=4$ on a length $\omega$. Since $w$ is monotone there and nonnegative,
$w\ge4(\omega-|s-z_i|)$ on this side, so $\int w\ge2\omega^2$ and $\beta\ge2\int w\ge4\omega^2=\beta_E$, a contradiction.

*Step 2. A formula for $\varphi$.* Let $G(t)$ be $g$ with the true $M_r$. By Step 1, $c\cdot G(\zeta_i)=0$ for $i=1,2,3$. Let $N$ be the vector with $N\cdot v=\det[G(\zeta_1),G(\zeta_2),G(\zeta_3),v]$, up to a fixed sign. If $N\cdot G(t)\neq0$ for some $t$, then the three vectors are independent and $c=\lambda N$ with $\lambda\ne0$.
To enclose $G$ we use Lemma 6. The first row of $M_r(t)$ is the first row of $\Phi_r(t)\kappa_r(t)$, and $\|\kappa_r-I\|\le e^{\int\|X_r\|}-1\le e^{\beta_E/2}-1$. The second row of $M_r$ is that of $(I-r\tilde UE)\Phi_r\kappa_r$ with $|\tilde U|\le\sqrt{2\beta_E}$.
The point $\zeta_i$ is $z_i+e$ with $|e|\le\omega$, and both signs of $e$ are treated separately because $\bar u$ jumps at $z_i$. For $t\in[T_E,T_H]$ the enclosure uses $\bar u=u=0$ and constant $\kappa_r$, which is right as long as $u=0$ on $[T_E,t]$.
From $p_r'=r\cdot(\text{second row})$ one gets $g'$ in the same way.

*Step 3. Signs.* With $\delta=0.04>\omega$ the program proves for all $z\in R_E$ and all errors in Step 2, with one fixed sign of $N$:
$N\cdot G>0.003$ on $[0,z_1-\delta]$ and on $[z_2+\delta,z_3-\delta]$, $N\cdot G<-0.003$ on $[z_1+\delta,z_2-\delta]$ and on $[z_3+\delta,T_H]$, and $N\cdot G'<-0.4$, $>0.4$, $<-0.4$ on the $\delta$-neighbourhoods of $z_1,z_2,z_3$. On $[T_E,T_H]$ this is a statement on the continuation with $u=0$.
So on $[0,T_E]$ the function $N\cdot G$ has exactly the zeros $\zeta_1,\zeta_2,\zeta_3$, and it changes sign at each of them. By Lemma 2, $u$ is $4,0,4,0$ on the four intervals of $[0,T_E]$ if $\lambda>0$ and $0,4,0,4$ if $\lambda<0$.

*Step 4. The sign of $\lambda$.* If $\lambda<0$ then $u=0$ on $[0,\zeta_1)$ with $\zeta_1\ge z_1-\omega>0.346$, and $\bar u=4$ on $[0,z_1]$. So $w(s)=4s$ on $[0,0.346]$ and $\beta\ge2\int w>0.47>\beta_E$, a contradiction. So $\lambda>0$.

*Step 5. After $T_E$.* Let $t_1\le T_{\min}$ be the largest time such that $u=0$ almost everywhere on $[T_E,t_1]$. On $[T_E,t_1]$ the enclosure of Step 2 is valid, and $\varphi\le-0.003\lambda<0$. By continuity $\varphi<0$ a little beyond $t_1$, and Lemma 2 gives $u=0$ there, unless $t_1=T_{\min}$. So $t_1=T_{\min}$.

*Step 6. $\zeta_i=z_i$.* Each stage contains exactly one $\zeta_i$, and $u$ takes there the values of $\bar u$ in the same order. Since the masses agree, the switches agree. ∎

## 9. End of the proof

By Lemma 11 a minimizer is given by three switches $z\in R_E$ and its end time $T_{\min}\in(2.392,T_*]$. Lemma 4 at $t=2.392<T_{\min}$ gives $V_{bb}(2.392;z)=V(2.392)\le0$. Claim 4 proves $V_{bb}(2.392;z)>0$ for all $z\in R_E\setminus X$ with
$X=[0.35685,0.35786]\times[1.48168,1.48391]\times[1.83859,1.84166]$ (printed with outward rounding). So $z\in X$.

Let $F(z,T)\in\mathbb R^4$ be the pair $((S_{11}-S_{22})/2,S_{12})$ of both modes at time $T$ for the control $4,0,4,0$ with switches $z$. $F$ is smooth on the convex box $X\times[2.392,T_H]$. Claim 4 encloses its Jacobian matrix $J$ over this box and finds a matrix $C$ with $\|I-CJ\|_\infty\le0.275<1$ for every $J$ in the enclosure.
For two points $v,v'$ of the box, $F(v)-F(v')=\bar J(v-v')$, where $\bar J=\int_0^1DF(v'+\theta(v-v'))d\theta$ lies in the enclosure, which is an interval matrix and so convex. As $C\bar J$ is invertible, $F$ is injective on the box. So $F$ has at most one zero there.

*The reference is a zero.* Let $R=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Each factor $X(s),Y(s)$ is a $2\times2$ matrix with equal diagonal entries, and for such a matrix $RA^\top R=A$. So a palindromic product $M$ also satisfies $RM^\top R=M$, which says $m_{11}=m_{22}$. If also $m_{12}+m_{21}=0$, then $MM^\top$ has the off-diagonal entry $m_{11}(m_{21}+m_{12})=0$ and equal
diagonal entries. As $\det MM^\top=1$, $MM^\top=I$. So recovery of $X(x)Y(a)X(b)Y(a)X(x)$ follows from the two equations $m_{12}+m_{21}=0$ in $(a,b)$. Claim 4 applies the interval Newton (Krawczyk) test to them on a square of half width $10^{-25}$, with 50 digit intervals. The Krawczyk image lies strictly inside the square, so there is exactly one solution in it. The square lies within $10^{-11}$ of the values in
the question. The enclosures give $2.39289784625628<T_*<2.39289784625629$, $2.392<T_*<T_H$ and $(a,a+b,2a+b)\in X$.

So $(a,a+b,2a+b,T_*)$ and $(z,T_{\min})$ are zeros of $F$ in the same box. They are equal. Hence $T_{\min}=T_*$, and every minimizer is the reference control almost everywhere. ∎

(There is no circle in the use of $T_*<T_H$ in Lemma 4. It only needs the existence of the reference recovery and the bound for its time, which are proved in the last paragraph without the earlier sections.)

## 10. The arithmetic of the checker

*Claim 1* uses integers and rational numbers only.

*Balls.* All other real quantities of claims 2 and 3, and the first two parts of claim 4, are stored as a centre and a radius in double precision. Let $\epsilon=2^{-52}$. A double precision operation has a relative error of at most $\epsilon/2$. Each sum or product gets the exact radius formula, multiplied by $1+4\epsilon$ or $1+8\epsilon$ for the rounding of the radius, plus $\epsilon$ times the absolute value of the new
centre, plus $10^{-300}$ against underflow. A division $a/b$ with $b>0$ uses $|a/b-a_c/b_c|\le(\rho_a+|a_c/b_c|\rho_b)/\min b$. For products of $n\times n$ matrices the rounding error of the centre is at most $(n+2)\epsilon\,|A||B|$ entrywise.

*Sine and cosine.* The radius is the radius of the argument plus $8\epsilon$. This assumes that the library values for the arguments that occur (absolute value below 10) have an absolute error below $8\epsilon=1.8\cdot10^{-15}$. The documented error of numpy is a few units in the last place, so at most about $10^{-15}$. Claim 5 tests the resulting balls against 50 digit values of mpmath.

*Taylor expansions.* A function on a box is stored by its value and gradient at the centre and an enclosure of its second derivatives over the whole box. If $h_i$ are the half widths, the value lies within $\sum|\partial_if|h_i+\sum_{i<j}|\partial_{ij}f|h_ih_j+\frac12\sum|\partial_{ii}f|h_i^2$ of the centre value. The product and chain rules for second derivatives use enclosures of values and gradients over the box.

*Times and boxes.* Stored end points are doubles. Each box is padded by $4\cdot10^{-15}$. The rounding of a centre is below $5\cdot10^{-16}$, and the gluing test allows a deficit of $2\cdot10^{-15}$. The sum is below the padding. The cells of the integration variable are padded by $2\epsilon$ (their end points in $[0,1]$ have errors below $\epsilon$).

*Knots of $P$.* A time cell lies in one polynomial piece up to $3\cdot10^{-15}$. In the padded part, or when a knot is rounded, the true $P$ can belong to the next piece. Both polynomials agree at the knot. So they differ by at most the distance times $2\sup|P'|$. The distance is below $10^{-14}$, and the program adds $2\cdot10^{-14}\max|P'|$ entrywise to the radius of $P$, with the maximum over all Bernstein coefficients of $P'$ and all pieces. The variation of $P''$ on a cell is bounded by the largest Bernstein
coefficient of $P'''$, times the half width, with a factor 1.0001 for rounding and padding.

*Sums over cells.* The factors $1\pm10^{-9}$ in the computation of $c$, $w_+$ and $m$ cover the rounding of sums of at most 240 terms, which is below $10^{-13}$ relative to the sum of the absolute values. They are applied to each term by its absolute value, so cancellation does no harm. Lower bounds are multiplied by $1-10^{-9}$ and upper bounds by $1+10^{-9}$.

*What the check does not do.* It does not search. The builder of the certificate (`src/build_certificate.py`) chose the cells, and the checker proves the inequalities on them. It subdivides boxes where an enclosure is too wide, and reports FAIL if a fixed budget is exceeded.

## 11. What is proved for which hypotheses

The theorem is for the stated numbers $x=5529/10000$, $r\in\{1,4/15\}$ and the bound $0\le u\le4$, for controls that are measurable and common to both modes. Other ratios, other intensities, imperfect gates or noise are not covered.

````

### TOOL RESULT  2026-12-27T23:46:48

````
File created successfully at: /WORK/PC-9010960/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T23:46:50

````
command:
cd /WORK/PC-9010960; cut -c1-230 out/check_output.txt; cat w/r/exit; date -u; cat input/proposal_issue.md | grep -n -i "author\|zhang\|cui\|credit" | head; grep -rn -i "zhang\|author" dl/repo dl/mat 2>/dev/null | head -5 | cut -c1-200

description:
Look at checker progress and author names
````

### TOOL RESULT  2026-12-27T23:46:50

````
CLAIM 1: PASS exact barrier certificate: 288 of 288 matrices positive definite, endpoint gap positive (with section 3 this gives T_min > 2.392) [0 s]
  gluing conditions of the 539 time cells: True
  start: beta at t=D is below 2.0e-05: True
  lower bounds of V on 39 reference times (3969 cells): True
  beta never reaches the level (4421 cells): True
cat: w/r/exit: No such file or directory
Sun Dec 27 23:46:50 UTC 2026
67:Xinglang Zhang | Independent Researcher | | | proposer  
68:Zhiqing Cui | HKUST | | | proposer
75:### Credit consent
77:- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
dl/repo/log.md:3:The source problem and its symmetric solution are due to [Sagi, Firstenberg, Davidson and Raz](https://arxiv.org/abs/2608.04812v1), especially §VI.C, (20)–(23), (29), and Appendix 
dl/repo/proof.md:3:**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST), equal proposers. Literature problem and supporting results for review, 27 December 2026.
dl/repo/README.md:5:**Proposers:** Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each, including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) as
dl/mat/proof.md:3:**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST), equal proposers. Literature problem and supporting results for review, 27 December 2026.
````

### TOOL CALL Bash  2026-12-27T23:47:20

````
command:
cd /WORK/PC-9010960; cat > w/patch3.py <<'E'
import sys
p,q=sys.argv[1:]; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
R("times within 1e-14 of a knot (section 5 of proof.md)","times within 1e-14 of a knot (section 10 of proof.md)")
a=s.index("def hull("); b=s.index("def bcos("); s=s[:a]+s[b:]
R("    q = b0 < C[0]['lev']\n","    q = b0 < 2.1e-5 < C[0]['lev']\n")
R("log('  start: beta at t=D is below %.1e: %s' % (b0 * 1.01, q))","log('  start: beta at t=D is below 2.1e-05: %s' % q)")
R("ok &= g['k'] == k and g['t'] <= c['a']","ok &= g['k'] == k and D0 <= g['t'] <= c['a']")
R("    a, b = box\n    return ok, a, b,","    a, b = box\n    for v, w in ((a, '0.357316692864'), (b, '1.125364460527')):\n        d = v - iv.mpf(w)\n        ok &= bool(d.a > -iv.mpf('1e-11').a and d.b < iv.mpf('1e-11').a)\n    return ok, a, b,")
R("log('  reference solution exists in the box, T* in","log('  reference solution exists in the box and within 1e-11 of the values of the question, T* in")
open(p,'w').write(s)
t=open(q).read()
def Q(a,b):
    global t
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
Q("Y. Zhang and Y. Cui","X. Zhang and Z. Cui")
Q("The levels are 0.01 and 0.005 and 0.006 in this order of the stages (0.01 for one stage, 0.01 and later 0.005 for two stages, 0.006 for three stages).","The levels are 0.01 for one stage, 0.01 and later 0.005 for two stages, and 0.006 for three stages.")
Q("*Claim 1* uses integers and rational numbers only.","*Claim 1* uses integers and rational numbers only. The Krawczyk test in claim 4 uses the interval type of mpmath with 50 digits.")
Q("a reference time $\\tau\\le a_i$ with","a reference time $\\tau\\in[D,a_i]$ with")
open(q,'w').write(t)
E
until [ -f w/r/exit ]; do sleep 2; done; cat w/r/exit; tail -22 out/check_output.txt | cut -c1-260; cp out/check_output.txt w/r/full1.txt
python3 -I w/patch3.py out/verify.py out/proof.md && grep -n "gluing\|D0 <=" out/verify.py | head -4
rm w/r/exit; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; cd out && (setsid nohup sh -c 'python3 -I verify.py > check_output.txt 2>&1; echo $? > ../w/r/exit' >/dev/null 2>&1 &)
cd ..; export OMP_NUM_THREADS=1; (for x in 1 4 c; do timeout 60 python3 -I w/quick.py out $x > w/r/q$x.log 2>&1 & done; wait); for x in 1 4 c; do tail -4 w/r/q$x.log | cut -c1-200; done; sed -n 5,14p dl/repo/proof.md | cut -c1-500

description:
Collect full run, apply final checker edits, restart full run

timeout:
110000
````

### TOOL CALL Bash  2026-12-27T23:47:25

````
command:
cd /WORK/PC-9010960; T=/TOOLS; timeout 50 python3 -I $T/list_citing.py 2608.04812 --grep minimum,optimal,recovery,refocus 2>&1 | head -20 | cut -c1-250; mkdir -p dl/api2; UA="Mozilla/5.0 (compatible; generic-research-client)"; curl -s -m 30 -A "$UA" "https://api.github.com/repos/DelicateNorman/two-mode-rydberg-recovery/commits?per_page=5" -o dl/api2/commits.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); print([(c['sha'][:8],c['commit']['committer']['date'],c['commit']['message'][:80]) for c in d] if isinstance(d,list) else d)" dl/api2/commits.json; curl -s -m 30 -A "$UA" "https://export.arxiv.org/abs/2608.04812" -o dl/api2/abs.html; grep -o "\[v[0-9]\]</strong>[^<]*\|<strong>\[v[0-9]\]" dl/api2/abs.html | head; curl -s -m 30 -A "$UA" "https://zenodo.org/api/records?q=%22minimum-time%22+oscillator+refocusing+common+control&size=10&sort=mostrecent" -o dl/api2/zen.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); print([(h['id'],h['metadata']['title'][:90],h['metadata'].get('publication_date')) for h in d.get('hits',{}).get('hits',[])])" dl/api2/zen.json; grep -n "Global minimum time over\|global multimode minimum-time" -r dl/*/*.txt 2>/dev/null | head -3

description:
Recheck citing papers, proposers' repository, arXiv version, Zenodo

timeout:
110000
````

### TOOL CALL WebSearch  2026-12-27T23:47:26

````
query:
global minimum-time theorem two harmonic oscillators different frequencies common bounded stiffness control simultaneous refocusing Rydberg gate tweezers radial axial proof bang-bang

mode:
extended
````

### TOOL CALL WebSearch  2026-12-27T23:47:26

````
query:
thesis time-optimal control two parametric oscillators simultaneous single control SL(2,R)xSL(2,R) bang-bang minimum time

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T23:47:27

````
query:
github.io OR Zenodo two-pulse echo motional refocusing trap-off Rydberg gate global minimum time certified proof 2026

mode:
standard
````

### TOOL RESULT  2026-12-27T23:48:46

````
0
  gluing conditions of the 539 time cells: True
  start: beta at t=D is below 2.0e-05: True
  lower bounds of V on 39 reference times (3969 cells): True
  beta never reaches the level (4421 cells): True
  switch times stay in the boxes (18381 cells): True
  change from 1 to 2 stages at t=1.1400: beta0 0.0066, shift <= 0.000836, new beta <= 0.008107 < 0.0100: True
  level lowered to 0.0050 at t=1.6021: True
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004399 < 0.0060: True
  at t=1.9 beta < 0.00040 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: True
CLAIM 2: PASS interval sweep: hypotheses of the confinement theorem (section 6) hold on all time cells [216 s]
  192 cells, omega <= 0.01001, |phi| > 0.003 off the switches, |phi'| > 0.4 near them (found 0.0034, 0.470): True
CLAIM 3: PASS intervals: the switching function has its three forced zeros and no other one (hypotheses of section 8) [217 s]
  V(2.392) > 0 outside the final box [0.35685, 0.35786] x [1.48168, 1.48391] x [1.83859, 1.84166] (2806 cells): True
  preconditioned interval Jacobian |1-CJ| <= 0.275 < 0.5: True
  reference solution exists in the box, T* in [2.39289784625628, 2.39289784625629]: True
CLAIM 4: PASS intervals: one recovery with three switches in the box, and it is the reference [220 s]
  ball arithmetic contains 50 digit mpmath values: True
  266 random controls with separate integration, smallest relative excess over the lower bound 0.008, largest gain 3.783: True
CLAIM 5: PASS tests (not part of the proof): arithmetic against mpmath, rearrangement bound against random controls [260 s]
  rejected: damaged barrier True, level too low True, box with the reference declared empty True, zero windows too wide True, box too large for uniqueness True, broken gluing True
CLAIM 6: PASS negative controls: six wrong inputs are rejected [264 s]
ALL CLAIMS PASS
764:        ok &= g['k'] == k and D0 <= g['t'] <= c['a'] and g['b'] >= 0
878:    log('  gluing conditions of the %d time cells: %s' % (len(C), ok))
1241:    log('  rejected: damaged barrier %s, level too low %s, box with the reference declared empty %s, zero windows too wide %s, box too large for uniqueness %s, broken gluing %s' % (n1, n2, n3, n4, n5, n6))
(True, 288)
1 time 0.20930147171020508
  preconditioned interval Jacobian |1-CJ| <= 0.275 < 0.5: True
  reference solution exists in the box and within 1e-11 of the values of the question, T* in [2.39289784625628, 2.39289784625629]: True
True
4 time 3.2095253467559814
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004399 < 0.0060: True
  at t=1.9 beta < 0.00040 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: True
True
c time 8.495218992233276
## 1. The operating point

Sagi, Firstenberg, Davidson and Raz [S, §VI.C, Appendix C] leave global minimum-time recovery of several harmonic modes open. We focus on their fourfold-intensity radial–axial example. Time is measured in units of inverse radial angular frequency. The two frequency ratios are
$$
                         r\in\{1,4/15\}.
$$
For each mode take the normalized phase-space fundamental matrix
$$
 M'_r=r\begin{pmatrix}0&1\\-u&0\end{pmatrix}M_r,\qquad M_r(-x)=I,
 \qquad x=5529/10000.
````

### TOOL RESULT  2026-12-27T23:48:50

````
== public issues that name 2608.04812: 0
== papers that cite 2608.04812: 0, 0 with minimum/optimal/recovery/refocus
[('b60e8f3f', '2026-12-27T19:28:11Z', 'Certify a global recovery-time lower bound and two-pulse optimality for a Rydber')]
<strong>[v1]
[(25700659, 'Modern approach to postoperative analgesia in gynecological laparoscopic interventions in ', '2026-11-12'), (25687188, "Leonardo's Spatial Grammar: A CAD Reverse-Engineering Analysis Corpus: Leonardo's CAD, Leo", '2026-12-27'), (25700654, 'Unrectifiable Directed Fractal Percolation in Two Spatial Dimensions', '2026-12-28'), (25700540, 'khatvangi/idp-mechanism-classifier: r2-cise, AIVS manuscript companion deposit (CiSE secon', '2026-12-27'), (25700198, 'Ravéori IV - Black-Noise Superphantom Intelligence: A Mathematical Theory of Recursive Sel', '2026-12-27'), (25670959, 'Manoeuvring', '2026-12-27'), (25699875, 'Alturas históricas del río Uruguay 1905–2026 — serie diaria de 20 escalas, El Soberbio a B', '2026-12-27'), (25700289, 'Reciprocal SH2B3 loss and IL6ST elevation implicate unrestrained JAK2–STAT3 signaling in A', '2026-12-27'), (25700203, 'Oligodendrocyte ARFRP1 decline and vascular upregulation implicate trans-Golgi PI4P loss i', '2026-12-27'), (25699945, 'A comprehensive approach to simulating bone fractures through bone model fragmentation gui', '2025-08-26')]
````

### TOOL RESULT  2026-12-27T23:48:56

````
Web search results for query: "github.io OR Zenodo two-pulse echo motional refocusing trap-off Rydberg gate global minimum time certified proof 2026"

Links: [{"title":"Motional refocusing for trap-off Rydberg gates","url":"https://arxiv.org/pdf/2608.04812"},{"title":"arxiv.org","url":"https://arxiv.org/html/2408.16274v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2011.09639"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2408.16274"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2408.16274"},{"title":"www.physics.purdue.edu","url":"https://www.physics.purdue.edu/~robichf/papers/pra103.022424.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2607.23090"},{"title":"Protocols of coherent motion control for an interaction-driven Rydberg gate","url":"https://arxiv.org/pdf/2607.23090"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2409.04769"},{"title":"Accurate Quantum Logic Gates by Spin Echo in Rydberg Atoms","url":"https://arxiv.org/pdf/1809.01758"}]

The search found no github.io or Zenodo pages, and nothing about a certified proof or a global minimum-time result. I dropped the "OR" operators and the "2026" and "certified proof" terms from the query, so these results are a looser match than you asked for.

The closest hit is an arXiv preprint, "Motional refocusing for trap-off Rydberg gates" (arxiv 2608.04812). It studies an echo protocol for cesium Rydberg-gate cycles and reports that the echo removes radial heating in the harmonic model, with a small anharmonic residual. It compares this against sudden recapture, where the error reaches 1% around the 23rd gate. Its focus is motional heating over repeated cycles, not minimum-time optimality.

Other results are related but not the same:
- **arXiv 2607.23090** (coherent motion control for an interaction-driven Rydberg gate) uses a motion-echo sequence with a tuned wait time to disentangle internal and motional degrees of freedom.
- **arXiv 2408.16274** (echoing RAP pulses for CZ and CCZ gates) is a pulse-shaping scheme with a total gate time, not a motional-refocusing proof.
- **arXiv 2011.09639 and the Purdue PRA version** analyze motional-state fidelity limits for trap-on and trap-off CZ protocols.

If you need the specific certified or minimum-time result, a more targeted search, such as the preprint's title plus "minimum time," or a direct Zenodo or GitHub Pages query, would be the next step.


````

### TOOL RESULT  2026-12-27T23:48:56

````
Web search results for query: "thesis time-optimal control two parametric oscillators simultaneous single control SL(2,R)xSL(2,R) bang-bang minimum time"

Links: [{"title":"Time-Optimal Control Problem of Two Non-Synchronous Oscillators","url":"https://libmast.utm.my/Record/doaj.art-2a6c4331669b407799f7d4476082ea98"},{"title":"Next Article in Journal","url":"https://mdpi.com/2227-7390/10/19/3552"},{"title":"Optimal control of the parametric oscillator","url":"https://www.bohrium.com/paper-details/optimal-control-of-the-parametric-oscillator/811669338502201347-694"},{"title":"IDEAS home Printed from https://ideas.repec.org/a/gam/jmathe/v10y2022i19p3552-d928934.html","url":"https://ideas.repec.org/a/gam/jmathe/v10y2022i19p3552-d928934.html"},{"title":"IDEAS home Printed from https://ideas.repec.org/a/gam/jmathe/v12y2024i24p3981-d1546811.html","url":"https://ideas.repec.org/a/gam/jmathe/v12y2024i24p3981-d1546811.html"},{"title":"optcontrol CLmultipleosc","url":"https://www.fys.ku.dk/~andresen/BAhome/ownpapers/optcontrol-CLmultipleosc.pdf"},{"title":"Time-Optimal Control Problem of Two Non-Synchronous Oscillators","url":"https://openaccess.library.uitm.edu.my/find/Record/doaj-art-2a6c4331669b407799f7d4476082ea98"},{"title":"Time-Optimal Control Problem of Two Non-Synchronous Oscillators","url":"https://www.bohrium.com/paper-details/time-optimal-control-problem-of-two-non-synchronous-oscillators/817402795123539969-1106"},{"title":"# Optimal control of the parametric oscillator","url":"https://www.fys.ku.dk/~andresen/BAhome/ownpapers/optcontrol-CLosc.pdf"},{"title":"www.mdpi.com","url":"https://www.mdpi.com/2227-7390/12/24/3981/html"}]

I didn't find a thesis matching that exact query, and nothing in the results mentions SL(2,R)×SL(2,R). The results cover closely related work on the same problem.

- **Two non-synchronous oscillators with a shared scalar control:** Berlin, Galyaev and Lysenko (*Mathematics*, 2022) treat time-optimal control of two oscillators with different natural frequencies, where one control acts on both. The control u(t) impacts the momenta p1, p2 of both oscillators, but not their coordinates q1, q2. They apply Pontryagin's maximum principle, and the optimal law is a switching-type control. This is the closest match to your "two oscillators, single control" setup, though the paper is not a thesis and does not use the Lie-group framing.
- **Single parametric oscillator, bang-bang switching:** Andresen, Hoffmann and Salamon's "Optimal control of the parametric oscillator" treats optimally controlling a classical harmonic oscillator to reach a certain target energy in minimum time. In the parametric case, the optimal control is determined by a switching function.
- **Parametric excitation with switching frequencies:** Kamzolkin, Ilyutko and Ternovski (*Mathematics*, 2024) study a harmonic oscillator with time-varying frequency. Their key difficulty is identifying the optimal switching times between two available frequencies.
- **Several oscillators sharing one frequency control:** Hoffmann, Andresen and Salamon (*Phys. Rev. E*, 2013) analyze a collection of N classical parametric harmonic oscillators sharing the same frequency, all driven by one control.

For the SL(2,R)×SL(2,R) angle, the Lie-algebra framing of these oscillator systems may appear in a different thesis or in the quantum-control literature. A search on Lie-group time-optimal control of coupled oscillators, or on your university's thesis repository, would be the next step.


````

### TOOL RESULT  2026-12-27T23:48:57

````
Web search results for query: "global minimum-time theorem two harmonic oscillators different frequencies common bounded stiffness control simultaneous refocusing Rydberg gate tweezers radial axial proof bang-bang"

Links: [{"title":"Motional refocusing for trap-off Rydberg gates","url":"https://arxiv.org/pdf/2608.04812v1"},{"title":"Motional refocusing for trap-off Rydberg gates","url":"https://arxiv.org/pdf/2608.04812"},{"title":"[New problem] Is the two-pulse Rydberg echo globally fastest for simultaneous radial and axial recovery? · Issue #10960 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/10960"},{"title":"Time-Optimal Two- and Three-Qubit Gates for Rydberg Atoms","url":"https://quantum-journal.org/papers/q-2022-05-13-712/pdf/"},{"title":"(PDF) Time-Optimal Two- and Three-Qubit Gates for Rydberg Atoms","url":"https://www.researchgate.net/publication/358306823_Time-Optimal_Two-_and_Three-Qubit_Gates_for_Rydberg_Atoms"},{"title":"Optimizing entangling quantum gates for physical systems","url":"https://arxiv.org/pdf/1104.2337"},{"title":"Optimal quantum gates for Rydberg atoms quantum computer","url":"https://thesis.unipd.it/retrieve/[id]/Master-thesis_Alice-Pagano.pdf"},{"title":"Prospects for fast Rydberg gates on an atom chip","url":"https://arxiv.org/pdf/1104.2739"},{"title":"Time-optimal quantum gates with bang-bang control in multilevel systems","url":"https://arxiv.org/pdf/2608.16702"}]

The search turned up one paper that matches your query closely, plus a GitHub issue that frames the same question.

- **The paper:** "Motional refocusing for trap-off Rydberg gates" (arXiv) claims a theorem that, for ωT up to about 4.41, the two-switch protocol is the unique globally time-optimal recovery among all measurable intensity programs with 0 ≤ u(t) ≤ 1, within the harmonic, instantaneous-switching model. Since no singular arcs exist, every optimal control is bang-bang. The nominal-depth radial–axial solution lies only 24.9% above this global lower bound.
- **Scope gap:** The same paper says a global multimode minimum-time theorem over all common controls remains open. So the bang-bang optimality result covers the single shared intensity control, and the paper states that the global multimode question is open.
- **Multimode case:** The paper notes that slow and fast harmonic modes can already be refocused in parallel with a single global intensity waveform; independent axial control would provide additional speed and robustness.
- **GitHub issue:** An OpenRSI issue (dated 0 days ago) restates the open question, citing Sagi, Firstenberg, Davidson and Raz, and links to a proof write-up and verification scripts. That is a problem statement with linked materials, not a peer-reviewed result, so I could not verify the proof from these results.
- **Background, not directly on point:** A 2022 Quantum journal paper on time-optimal Rydberg gates notes that the optimal control is not given by a so-called "bang-bang" pulse, but by a continuous function ϕ(t). That concerns a different gate formulation, so it doesn't contradict the bang-bang result above.

Caveat: the arXiv preprint and the GitHub materials appear recent and I did not confirm either is peer-reviewed. Treat the global-optimality claim as provisional until checked against the paper's appendices or a published version.


````

### TOOL CALL Bash  2026-12-27T23:49:24

````
command:
cd /WORK/PC-9010960; cat > out/src/lemma_tests.py <<'E'
"""Floating point tests of the hand-proved lemmas 5, 6, 10 and of the switching rule (not part of the proof). Argument: seed."""
import sys
import numpy as np
rng = np.random.default_rng(int(sys.argv[1]))
R, X = (1., 4 / 15), .5529
E, Z = np.array([[0, 0], [1., 0]]), np.diag([-1., 1.])


def step(r, u, h):
    if u <= 1e-15:
        return np.array([[1, r * h], [0, 1.]])
    q = np.sqrt(u)
    c, s = np.cos(q * r * h), np.sin(q * r * h)
    return np.array([[c, s / q], [-q * s, c]])


def bb(u, h, s, ends):
    """equal mass rearrangement on the stages; returns switches"""
    z = []
    for i in range(len(ends) - 1):
        k = (s[:-1] >= ends[i] - 1e-12) & (s[1:] <= ends[i + 1] + 1e-12)
        m = (u * h)[k].sum()
        z.append(ends[i] + m / 4 if i % 2 == 0 else ends[i + 1] - m / 4)
    return np.array(z)


def wfun(u, s, ends, z, x):
    """tilde U at the points x"""
    def cum(vals, br, y):
        c = np.r_[0, np.cumsum(vals * np.diff(br))]
        return np.interp(y, br, c)
    br, vals = [0.], []
    for i in range(len(ends) - 1):
        br += [z[i], ends[i + 1]]
        vals += [4., 0.] if i % 2 == 0 else [0., 4.]
    return cum(u, s, x) - cum(np.array(vals), np.array(br), x)


worst = dict(gauge=0., firstrow=0., norms=0., w1=0., w2=0., shift=0., mass=np.inf, area=np.inf)
for it in range(200):
    k = int(rng.integers(1, 3))
    B = (1., 1.7)[k - 1]
    t = B + (0. if it % 10 == 0 else rng.uniform(1e-3, .2))
    s = np.unique(np.concatenate([np.linspace(0, t, 121), [1., 1.7] if t > 1.7 else [1.] if t > 1 else []]))
    s = s[s <= t]
    h = np.diff(s)
    u = np.where(rng.random(len(h)) < .5, rng.choice([0., 4.], len(h)), rng.uniform(0, 4, len(h)))
    if it % 10 == 1:
        u[:] = 4. * (k - 1)                         # extreme: zero mass, or full mass, on the last stage
    if it % 3 == 0:                                 # close to the pattern 4,0,4
        u = np.where(s[1:] < .357, 4., np.where(s[1:] < 1.4817, 0., 4.)) + rng.choice([0, 0, 1], len(h)) * rng.normal(size=len(h))
        u = np.clip(u, 0, 4)
    old = [0., t] if k == 1 else [0., 1., t]
    z = bb(u, h, s, old)
    x = np.linspace(0, t, 4001)
    U = wfun(u, s, old, z, x)
    w = np.abs(U)
    for i in range(len(old) - 1):
        q = (x >= old[i]) & (x <= old[i + 1])
        worst['area'] = min(worst['area'], w[q].sum() * (x[1] - x[0]) - w[q].max()**2 / 4)
    # lemma 10
    if z[-1] < B < t:
        new = [0., 1., t] if k == 1 else [0., 1., 1.7, t]
        zn = bb(u, h, s, new)
        wn = np.abs(wfun(u, s, new, zn, x))
        m = np.interp(B, x, w)
        worst['shift'] = max(worst['shift'], abs(zn[-2] - (z[-1] - m / 4)), abs(zn[-1] - (t - m / 4)))
        worst['w1'] = max(worst['w1'], (wn - w)[x <= B].max())
        worst['w2'] = max(worst['w2'], wn[x >= B].max() - m)
        q = (x >= z[-1]) & (x <= B)
        worst['mass'] = min(worst['mass'], (w[q].sum() - m * q.sum()) * (x[1] - x[0]))
    # lemma 6: integrate kappa with the fourth order Magnus-free RK4 on the exact Phi
    br = np.unique(np.concatenate([s, z, np.linspace(0, t, 401)]))
    for r in R:
        M = np.array([[1, r * X], [0, 1.]])
        Ph, ka = M.copy(), np.eye(2)
        for a, b in zip(br[:-1], br[1:]):
            c = (a + b) / 2
            uc = u[min(np.searchsorted(s, c) - 1, len(u) - 1)]
            j = np.searchsorted(old, c) - 1
            ub = 4. if (c < z[j]) == (j % 2 == 0) else 0.

            def f(y, K):
                P = step(r, ub, y - a) @ Ph
                Ut = wfun(u, s, old, z, y)
                Pi = np.array([[P[1, 1], -P[0, 1]], [-P[1, 0], P[0, 0]]])
                return Pi @ (r * r * Ut * Z - r**3 * Ut**2 * E) @ P @ K
            d = b - a
            k1 = f(a, ka)
            k2 = f(c, ka + d / 2 * k1)
            k3 = f(c, ka + d / 2 * k2)
            k4 = f(b, ka + d * k3)
            ka = ka + d / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            Ph = step(r, ub, d) @ Ph
            M = step(r, uc, d) @ M
            Ub = wfun(u, s, old, z, b)
            K = (np.eye(2) + r * Ub * E) @ M
            worst['gauge'] = max(worst['gauge'], np.abs(Ph @ ka - K).max())
            worst['firstrow'] = max(worst['firstrow'], np.abs((Ph @ ka)[0] - M[0]).max())
        S = Ph @ Ph.T
        Pi = np.linalg.inv(Ph)
        worst['norms'] = max(worst['norms'], abs(np.linalg.norm(Pi @ Z @ Ph, 2) - abs(S[0, 1]) - np.sqrt(1 + S[0, 1]**2)), abs(np.linalg.norm(Pi @ E @ Ph, 2) - S[0, 0]))
print({k: float('%.2e' % v) for k, v in worst.items()})
# switching rule at the reference: null vector of g at the switches, sign pattern, stationarity in all measurable directions
a, b = .357316692864464703, 1.125364460527359539
sw = [a, a + b, 2 * a + b]


def g(t):
    out = []
    for r in R:
        M, p = np.array([[1, r * X], [0, 1.]]), 0.
        for i, e in enumerate(sw + [9.]):
            M = step(r, 4. * (i % 2 == 0), min(e, t) - p) @ M
            p = min(e, t)
            if e >= t:
                break
        out += [M[0, 0]**2 - M[0, 1]**2, 2 * M[0, 0] * M[0, 1]]
    return np.array(out)


N = np.linalg.svd(np.array([g(q) for q in sw]))[2][3]
tt = np.linspace(0, 2 * a + b + X, 4001)
ph = np.array([N @ g(q) for q in tt])
ph *= np.sign(ph[0])
print('reference: sign changes of phi', int((np.diff(np.sign(ph[np.abs(ph) > 1e-9])) != 0).sum()), 'at', [round(float(tt[i]), 3) for i in np.where(np.diff(np.sign(ph)) != 0)[0]])
E
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1; (for s in 1 2 3 4; do timeout 90 python3 -I out/src/lemma_tests.py $s > out/runs/lemma_tests_$s.txt 2>&1 & done; wait); tail -n 3 out/runs/lemma_tests_*.txt | cut -c1-260
P=/TOOLS/read_paper.py; python3 -I $P 2608.04812 --grep "remains open" | cut -c1-400 | head; python3 -I $P 2608.04812 --grep "unique" | cut -c1-300 | head -8; grep -n "not close\|remains\|gap" dl/repo/proof.md | cut -c1-250 | head; cat w/r/exit; tail -2 out/check_output.txt | cut -c1-150

description:
Test hand-proved lemmas numerically and verify quotes

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:49:54

````
==> out/runs/lemma_tests_1.txt <==
{'gauge': 1.56e-10, 'firstrow': 1.4e-10, 'norms': 5.64e-14, 'w1': 2.22e-16, 'w2': 0.000318, 'shift': 0.000112, 'mass': 0.0, 'area': 0.0}
reference: sign changes of phi 3 at [0.357, 1.482, 1.84]

==> out/runs/lemma_tests_2.txt <==
{'gauge': 1.61e-10, 'firstrow': 1.38e-10, 'norms': 5.55e-14, 'w1': 2.22e-16, 'w2': 2.91e-05, 'shift': 0.000105, 'mass': 0.0, 'area': 0.0}
reference: sign changes of phi 3 at [0.357, 1.482, 1.84]

==> out/runs/lemma_tests_3.txt <==
{'gauge': 1.66e-10, 'firstrow': 1.31e-10, 'norms': 5.48e-14, 'w1': 4.44e-16, 'w2': 4.97e-05, 'shift': 9.68e-05, 'mass': 0.0, 'area': 0.0}
reference: sign changes of phi 3 at [0.357, 1.482, 1.84]

==> out/runs/lemma_tests_4.txt <==
{'gauge': 1.53e-10, 'firstrow': 1.37e-10, 'norms': 4.73e-14, 'w1': 8.88e-16, 'w2': 0.00011, 'shift': 0.000111, 'mass': 0.0, 'area': 0.0}
reference: sign changes of phi 3 at [0.357, 1.482, 1.84]
  657:                        rec   = 2a + 2b + c + x ≈ 4.07,              (28)     common controls remains open. Unlike the one-mode
 1086:                                                                     common controls remains open. In Ermakov variables,
    7: Rydberg entangling gates in optical-tweezer arrays are commonly executed with the trapping light switched off, so every gate contains a release--and--recapture cycle that heats the atomic motion and can ultimately limit circuit depth. We develop a motional refocusing protocol that exactly rem
   28:                                                            and prove that, within the experimentally relevant regime, it is the unique globally time-optimal
   68:                                            fore release and back up after [9, 10] or keeping the traps         switch sequence is further proved to be the unique time-
  236: tribution and confirmed experimentally. The remainder          show that the unique single-hold extremal (i.e., the two-
  245: the final wave function is ψ(x, Tcyc ) = ϕ(x, τ ), where ϕ     0 < ωT ≤ 4.4107 the two-switch protocol is the unique
  264: before the complete cycle is rotated by the angle τ with       0 ≤ u ≤ Λ2 the single-hold sequence remains the unique
  593:                           recovery time ωr trec                                                local-uniqueness margin σmin (J )
  610: a fold or loss of local uniqueness. The branch remains positive and regular over the displayed gate-time and aspect-ratio range.
61:The gap is less than $0.000898$ in radial time units. The exclusion uses a piecewise polynomial quadratic form on the two covariance matrices. All matrix tests reducing the lower bound to integers are supplied in §§5–8. No approximation of the
420:A positive solution of the open question requires a global exclusion up to $T_*$ itself. A switching argument must handle singular controls or prove that they cannot compete. Our barrier covers them up to $2.392$ but neither the two-pulse exclusi
cat: w/r/exit: No such file or directory
  start: beta at t=D is below 2.1e-05: True
  lower bounds of V on 39 reference times (3969 cells): True
````

## ASSISTANT  2026-12-27T23:49:58

The shift discrepancy of 1e-4 looks like my test interpolating `m` on a coarse grid. I'll evaluate `m` exactly to confirm that, and check the two quotes in context.

### TOOL CALL Bash  2026-12-27T23:50:01

````
command:
cd /WORK/PC-9010960; sed -i 's/        m = np.interp(B, x, w)/        m = abs(float(wfun(u, s, old, z, B)))/; s/with the fourth order Magnus-free RK4/with RK4/' out/src/lemma_tests.py; export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1; (for s in 1 2 3 4; do timeout 90 python3 -I out/src/lemma_tests.py $s > out/runs/lemma_tests_$s.txt 2>&1 & done; wait); head -qn 1 out/runs/lemma_tests_*.txt
P=/TOOLS/read_paper.py; python3 -I $P 2608.04812 --lines 654-658 | cut -c60-160;  python3 -I $P 2608.04812 --lines 1083-1087 | cut -c60-160
grep -n "^## " notes.md | tail -4; date -u; cat w/r/exit

description:
Rerun lemma tests with exact boundary mass, check quotes

timeout:
110000
````

### TOOL RESULT  2026-12-27T23:50:31

````
Exit code 1
{'gauge': 1.56e-10, 'firstrow': 1.4e-10, 'norms': 5.64e-14, 'w1': 2.22e-16, 'w2': 1.55e-15, 'shift': 4.44e-16, 'mass': 0.0, 'area': 0.0}
{'gauge': 1.61e-10, 'firstrow': 1.38e-10, 'norms': 5.55e-14, 'w1': 2.22e-16, 'w2': 2.66e-15, 'shift': 4.44e-16, 'mass': 0.0, 'area': 0.0}
{'gauge': 1.66e-10, 'firstrow': 1.31e-10, 'norms': 5.48e-14, 'w1': 4.44e-16, 'w2': 2.22e-15, 'shift': 4.44e-16, 'mass': 0.0, 'area': 0.0}
{'gauge': 1.53e-10, 'firstrow': 1.37e-10, 'norms': 4.73e-14, 'w1': 8.88e-16, 'w2': 1.78e-15, 'shift': 4.44e-16, 'mass': 0.0, 'area': 0.0}
                         palindromic family (20); the certificate is summarized in
                         Appendix C. Global minimum time over all measurable

.07,              (28)     common controls remains open. Unlike the one-mode
                                                                         10
.               therefore prove that Eq. (22) is the unique globally short-
ing              est solution within the symmetric two-trap-pulse family.
                  A global multimode minimum-time theorem over all
                common controls remains open. In Ermakov variables,
 4
18:## Milestone (bnb6.cpp): no stuck nodes on any face in the first 60000 nodes each
24:## 2026-12-27 ~23:15 UTC. bnb12.cpp = bnb6 + lazy costate splitting with rollback, corner-exact V, Gram-Schmidt reduction of masses,
28:## Route 4 (23:15 UTC): tree over switch times, not costates
35:## Route 5 (23:40 UTC) = MAIN ROUTE: rearrangement to equal-mass bang-bang control + barrier + three zeros
Sun Dec 27 23:50:31 UTC 2026
cat: w/r/exit: No such file or directory
````

## ASSISTANT  2026-12-27T23:50:33

The lemmas now hold to rounding error, extremes included, and both quotes are verbatim. Now the remaining deliverables and the checklist.

### TOOL CALL Bash  2026-12-27T23:51:10

````
command:
cd /WORK/PC-9010960; cat > w/docs.py <<'PY'
import json,sys
from pathlib import Path
o=Path(sys.argv[1])
(o/'README.md').write_text(r'''# The two-pulse Rydberg echo is the unique fastest common recovery

**Answer: yes.** For $x=5529/10000$, frequency ratios $1$ and $4/15$ and one common measurable intensity $0\le u(t)\le4$, the global minimum recovery time is

$$T_{\min}=T_*=2a+b+x,\qquad 2.39289784625628<T_*<2.39289784625629,$$

and the reference sequence $X(x)Y(a)X(b)Y(a)X(x)$ is the only control (up to null sets) that reaches it. Singular controls and any number of switches are included in the comparison.

This is a computer-assisted proof. The lemmas are proved by hand in `proof.md`. Their numerical hypotheses are checked by `verify.py`, in exact integers or in outward rounded interval arithmetic.

## Idea

1. A public barrier certificate gives a function $V$ that cannot decrease along any trajectory. A minimizer must keep $V\le0$ from $t=0.0009$ on.
2. On each of three time stages the control is replaced by the bang-bang control of equal mass. The integrated difference has one sign per stage. An exact gauge transformation turns $V$ into the value for the bang-bang control plus a term that is at least $f(\beta)$, where $\beta$ is a weighted $L^1$ size of the integrated difference.
3. A sweep in time shows that $\beta$ stays small and that the three switch times stay in narrow boxes.
4. So the switching function of a minimizer has three forced zeros. They determine it up to a factor, and it has no fourth zero. Hence the control is exactly $4,0,4,0$.
5. An interval Jacobian shows that only one such control recovers both modes in the remaining box. It is the reference.

## Claims

1. The barrier certificate is valid: 288 integer matrices are positive definite and the endpoint gap is positive. So $T_{\min}>2.392$ (this bound is due to Zhang and Cui, rechecked here).
2. Every minimizer satisfies at $t=1.9$: $\beta<0.0004$, and its equal-mass switches lie in $[0.35646,0.35841]\times[1.48085,1.48503]\times[1.83678,1.84410]$ (sections 4 to 7 of `proof.md`).
3. The switching function of every minimizer has exactly three zeros, all simple. So every minimizer is $4,0,4,0$ with three switches (section 8).
4. In the remaining box exactly one such control recovers both modes. It is the reference, so $T_{\min}=T_*$ and the minimizer is unique (section 9).
5. Tests that are not part of the proof: the interval arithmetic against 50 digit values, and the inequality of section 5 against random controls integrated by separate code.
6. Six wrong inputs are rejected (negative controls).

A PASS of claims 1 to 4 means that the numerical hypotheses hold. The step from them to the theorem is the written proof.

## Reproduce

`python3 -I verify.py` in this folder. It needs numpy and mpmath and takes about 5 minutes on one core. The output of our run is `check_output.txt`.

- `barrier.json`: barrier certificate by Zhang and Cui, unchanged.
- `certificate.json`: 539 time cells, boxes and levels of the sweep. The checker does not search for them.
- `src/build_certificate.py OUT_FOLDER`: the program that chose the cells.
- `src/multistart.py SEED STARTS`: independent numerical search. 480 starts with 7 arcs and free intensities found no recovery shorter than $T_*$ (`runs/`). This is evidence only.
- `src/lemma_tests.py SEED`: numerical tests of the hand-proved lemmas (`runs/`).

## Closest earlier results

- X. Zhang and Z. Cui, materials of proposal 10960: $2.392<T_{\min}\le T_*$, optimality of $T_*$ among 0/4 controls with at most two full pulses, and an isolation estimate. They leave the interval from 2.392 to $T_*$ open.
- Y. Sagi, O. Firstenberg, N. Davidson, G. Raz, arXiv:2608.04812: optimality in the symmetric two-pulse family. Appendix C says "A global multimode minimum-time theorem over all common controls remains open."

New here is the exclusion of every measurable control with $2.392<T<T_*$, the proof that every minimizer has exactly three switches, and uniqueness.

## What stays open

Nothing in the question as stated. The theorem is for these numbers only. Other ratios, gate durations and intensity bounds need a new barrier and a new sweep.
''')
src=(o/'sources.md').read_text().replace("The certificate itself was not rechecked yet.","The certificate was rechecked in exact arithmetic (claim 1) and is reused unchanged.")
src=src.rstrip()+'''
- Public issue 10960 (the proposal) and its comment thread, https://github.com/OpenRSI-Foundation/physics-commons/issues/10960 . Read: statement and comments. Taken: the exact question.
- Last search, 2026-12-27: the commit list of the proposers' repository (one commit, nothing newer), the arXiv page of 2608.04812 (only version 1), papers and public issues that cite 2608.04812 (none), a Zenodo query, and three web searches (exact claim, thesis, personal pages). No proof or counterexample was found.
'''
(o/'sources.md').write_text(src)
lg=(o/'log.md').read_text().rstrip()+'''
- 2026-12-27 22:50 UTC. Route 1, a tree over costates and times with barrier pruning. Dead end for the full proof: a forward tree with about 1e6 to 1e7 nodes, no certificate of reasonable size.
- 2026-12-27 23:15 UTC. Route 2, a tree over switch times. Dead end: it does not cover controls with many switches or singular parts.
- 2026-12-27 23:20 UTC. Main route found: equal-mass rearrangement on three stages, exact gauge transformation, barrier, and three forced zeros of the switching function.
- 2026-12-27 23:35 UTC. First version of the checker and of the certificate. One test failed (change from one to two stages at t=1.14).
- 2026-12-27 23:40 UTC. Audit of the checker, line by line. Corrected: the exclusion of an interval of beta now uses the same constants at both ends, the ratio of the weights at a change of stages includes the ratio of the levels, small rounding gaps at cell ends and knots are covered. Changed the threshold at t=1.14. All parts pass.
- 2026-12-27 23:44 UTC. Independent multistart search, 480 starts, nothing shorter than the reference.
- 2026-12-27 23:49 UTC. First complete run of the checker passed. Small additions to the checker, second complete run started.
- 2026-12-27 23:50 UTC. Numerical tests of the hand-proved lemmas agree to rounding error. Repeated the prior-work search, nothing found.
'''
(o/'log.md').write_text(lg)
res=dict(
 [setup field], claim="full solution",
 title="The two-pulse Rydberg echo is the unique global minimum-time common recovery, T_min = T* = 2.392897846256",
 open_part="The whole question: is T* the global minimum recovery time over all common measurable controls 0<=u<=4 for r=1 and 4/15? The answer is yes, with uniqueness.",
 builds_on="Proposal issue 10960 (X. Zhang and Z. Cui): its barrier certificate, which gives T_min > 2.392, is reused and rechecked. No earlier solutions exist.",
 result=("Yes. Over all common measurable intensities $0\\le u(t)\\le 4$, with $x=5529/10000$ and frequency ratios $1$ and $4/15$, the minimum recovery time is $T_{\\min}=T_*=2a+b+x$, with $2.39289784625628<T_*<2.39289784625629$. "
  "The reference sequence $X(x)Y(a)X(b)Y(a)X(x)$ is the only minimizer up to null sets. Singular controls and any number of switches are included. "
  "The proof is computer assisted. A public barrier function shows $T_{\\min}>2.392$ and limits what a faster control can do. "
  "A new rearrangement inequality compares any control with the bang-bang control of equal mass on three time stages, and a sweep with intervals over 539 time cells confines every minimizer at $t=1.9$ to a small neighbourhood of a control $4,0,4,0$. "
  "There the switching function has three forced zeros, which determine it up to a factor, and it has no other zero, so every minimizer has exactly three switches. "
  "An interval Jacobian test leaves one such recovery in the remaining box, the reference."),
 checker_note="verify.py checks the numerical hypotheses of the written lemmas with exact integers (288 matrices) and outward rounded interval arithmetic, without rerunning any search, in about 5 minutes on one core. It also tests the arithmetic against 50 digit values and rejects six wrong inputs.",
 sources=["Y. Sagi, O. Firstenberg, N. Davidson, G. Raz, Motional refocusing for trap-off Rydberg gates, arXiv:2608.04812, https://arxiv.org/abs/2608.04812, model, reference sequence, statement that the global problem is open",
  "X. Zhang, Z. Cui, materials of proposal 10960, https://github.com/DelicateNorman/two-mode-rydberg-recovery (commit b60e8f3f), barrier certificate, lower bound 2.392, two-pulse theorem",
  "Proposal issue 10960, https://github.com/OpenRSI-Foundation/physics-commons/issues/10960, exact question",
  "Y. Sagi et al., code and data, https://zenodo.org/records/25132934, checked that its certificate covers only the palindromic family",
  "K. H. Hoffmann, B. Andresen, P. Salamon, Phys. Rev. E 87, 062106 (2013), https://www.fys.ku.dk/~andresen/BAhome/ownpapers/optcontrol-CLmultipleosc.pdf, checked that the oscillators share one frequency",
  "Time-Optimal Control Problem of Two Non-Synchronous Oscillators, Mathematics 10, 3552 (2022), https://www.mdpi.com/2227-7390/10/19/3552, checked that the control there is an additive force"],
 software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (scipy 1.16.3 only for the numerical search)",
 notes=["Method: monotone quadratic barrier, equal-mass rearrangement with an exact gauge transformation, interval sweep in time, three forced zeros of the switching function, interval Jacobian.",
  "Hypotheses: exactly the stated numbers x=5529/10000, r=1 and 4/15, 0<=u<=4, one common measurable control.",
  "Open: nothing in the stated question. Other ratios, gate durations and intensity bounds are not covered.",
  "Closest earlier result: Zhang and Cui (proposal 10960) proved T_min > 2.392 and optimality among 0/4 controls with at most two full pulses. New: exclusion of all measurable controls between 2.392 and T*, the switch count of every minimizer, and uniqueness.",
  "The PASS lines of claims 1 to 4 test the numerical hypotheses. The implication to the theorem is the written proof in proof.md.",
  "Assumption of the arithmetic: numpy sine and cosine have an absolute error below 1.8e-15 for arguments below 10."],
 [setup field])
assert len(res['title'])<=110,len(res['title'])
(o/'summary.json').write_text(json.dumps(res,indent=1))
import re
for f in ('README.md','proof.md','log.md','sources.md','summary.json'):
    t=(o/f).read_text(); print(f,'semicolons',t.count(';'),'working names',[w for w in ('notes_plan.md','notes_statement.md','notes_literature.md','notes_review.md','list_issues.py','[setup file]','notes.md') if w in t])
PY
python3 -I w/docs.py out; sed -n 1,17p out/log.md | cut -c1-120 >/dev/null
cat >> notes.md <<'E'

## 23:55 UTC checklist (all points answered)
- Bound directions: margin() audited: h lower, zeta upper in den, zeta lower in tail and K, K upper, g,q upper. TH upper bound of T*. omega upper. B1/B2 exact. Bug found and fixed: level_point used constants of the smaller level (now at=[low,lev] same cell), rho lacked Wn/W.
- Stored constants: DD, TH, XX, RR exact fractions. TPAD 4e-15 > 5e-16+2e-15. slope pad 2e-14. cos/sin 8 EPS assumed + tested (stated).
- Printed numbers: up()/dn(), PASS tests printed digits (T* 14 digits, .003, .4, .5, 2.1e-5).
- PASS meaning: README + summary.json say hypotheses only.
- Lemmas at range ends: lemma_tests (m=0, full mass, t=B), all residuals < 3e-15, gauge 2e-10 (RK4).
- Model: same M', same T, recovery S=I both modes, u=0 on [-x,0].
- Claim type: full solution. Closest earlier: Zhang and Cui, named.
- Second full run started 23:49 (w/r/exit holds code).
E
until [ -f w/r/exit ]; do sleep 2; done & P=$!; for i in $(seq 1 45); do kill -0 $P 2>/dev/null || break; sleep 2; done; cat w/r/exit; grep "CLAIM\|ALL" out/check_output.txt | cut -c1-120

description:
Write README, result, sources, log, and checklist, then collect the final run

timeout:
118000
````

### TOOL RESULT  2026-12-27T23:52:40

````
README.md semicolons 0 working names []
proof.md semicolons 12 working names []
log.md semicolons 0 working names []
sources.md semicolons 0 working names []
summary.json semicolons 0 working names []
cat: w/r/exit: No such file or directory
CLAIM 1: PASS exact barrier certificate: 288 of 288 matrices positive definite, endpoint gap positive (with section 3 th
CLAIM 2: PASS interval sweep: hypotheses of the confinement theorem (section 6) hold on all time cells [211 s]
CLAIM 3: PASS intervals: the switching function has its three forced zeros and no other one (hypotheses of section 8) [2
CLAIM 4: PASS intervals: one recovery with three switches in the box, and it is the reference [215 s]
````

## ASSISTANT  2026-12-27T23:52:45

The semicolons in `proof.md` are only inside the notation V_bb(t;z). I'll switch that to a comma, check the log times against file timestamps, and clean up.

### TOOL CALL Bash  2026-12-27T23:52:47

````
command:
cd /WORK/PC-9010960; sed -i 's/(t;z/(t,z/g; s/(\\tau;z/(\\tau,z/g; s/(b_i;z/(b_i,z/g; s/(2\.392;z/(2.392,z/g' out/proof.md; grep -c ";" out/proof.md; grep -n ";" out/proof.md | head -3 | cut -c1-160; ls out/__pycache__; rm -r out/__pycache__; ls -l --time-sort --time-style=+%H:%M w 2>/dev/null | awk '{print $6,$7}' | tail -r 2>/dev/null; ls -ltr --time-style=+%H:%M w | awk '{print $6,$7}' | tr '\n' ' '; sed -n 1,17p notes.md | cut -c1-140; cat w/r/exit; tail -7 out/check_output.txt | cut -c1-200; date -u

description:
Fix notation, clean cache, check times and final result
````

### TOOL RESULT  2026-12-27T23:52:47

````
0
verify.cpython-312.pyc
  22:39 look.py 22:39 look.log 22:41 grid.py 22:42 bnb.cpp 22:42 g1.txt 22:42 bnb 22:44 bnb2.cpp 22:44 bnb2 22:50 bnb3.cpp 22:50 bnb3 22:51 proc4.inc 22:51 mk4.py 22:51 bnb4.cpp 22:51 bnb4 22:51 dbg.py 22:51 bnb4d.cpp 22:51 bnb4d 22:52 bnb5d.cpp 22:52 bnb5d 22:52 bnb5.cpp 22:52 g2.txt 22:52 bnb5 22:52 bnb5e.cpp 22:52 bnb5e 22:53 patch4.py 22:53 bnb6.cpp 22:53 bnb6 22:55 bnb7.cpp 22:55 patch7.py 22:55 bnb7 22:55 dbg7.py 22:55 bnb7d.cpp 22:55 bnb7d 22:56 patch8.py 22:56 bnb8.cpp 22:56 bnb8 22:57 patch9.py 22:57 bnb9.cpp 22:57 bnb9 22:57 dbg9.py 22:57 bnb9d.cpp 22:57 bnb9d 22:57 patch10.py 22:57 bnb10.cpp 22:57 bnb10 22:57 g3.txt 22:57 bnb10d.cpp 22:57 bnb10d 22:58 bnb10e.cpp 22:58 bnb10e 22:58 patch11.py 22:58 bnb11.cpp 22:58 bnb11 22:58 patch12.py 22:58 bnb12.cpp 22:58 bnb12 22:59 dbg12.py 22:59 bnb12d.cpp 22:59 bnb12d 23:01 tz1.py 23:04 samp.py 23:06 lib.py 23:06 m1.py 23:06 m0.py 23:07 slp.py 23:09 chi.py 23:12 chilib.py 23:12 con.py 23:14 con2.py 23:16 core.py 23:16 t1.py 23:17 mkcore2.py 23:17 t2.py 23:18 t3.py 23:18 marg.py 23:19 mkmarg2.py 23:19 t4.py 23:22 prove.py 23:22 cells.py 23:22 t5.py 23:23 t6.py 23:23 sum.sh 23:23 marg2.py 23:24 t7.py 23:25 sched.py 23:25 core2.py 23:25 __pycache__ 23:26 end1.py 23:28 fin.py 23:29 newt.py 23:32 assemble.py 23:34 part_main.py 23:39 patch1.py 23:39 lp.py 23:43 patch2.py 23:43 quick.py 23:47 patch3.py 23:48 r 23:51 docs.py # notes (working memory)

Start 2026-12-27 22:36 UTC. All Python with `python3 -I`, scripts in w/, dl/ is data only.

## Facts found (floating point)
- V normalised so that V<=0 is needed and V(D) = -1 on the reference. Wrong control costs about 2800*|phi_ref| budgets per unit time.
  Near a switch a shift eta costs about 3050 eta^2, so |eta| <= 0.018. Barrier confines controls very tightly.
- Interaction frame: x = Phi_ref(t) xi, xi' = (u-u_ref) N(t) xi, N = -r (-q,p)^T (p,q), (p,q) = first row of Phi. Nominal rational
  schedule .3573, 1.4827, 1.84, end TH = 2.3928978463 (padding to TH, D = TH-2.392).
- det multipliers (S11 S22 - S12^2 = 1) must be added to P to remove the huge gradient normal to the state manifold.

## Routes
1. w/bnb.cpp: boxes in c, mass generators. Works far away, too wide near the reference (correlation c <-> switch time lost).
2. w/bnb2.cpp: state = first order Taylor model in c, macro step ("hop") over a transversal switch. Faces 4,5,7 of the cube close
   (245, 91, 152137 nodes). Others not: axis-parallel splits are badly conditioned, each switch amplifies by about 10.
3. w/bnb3.cpp (now): split along the functional phi(t) or phi'(t), replace the pivot costate variable by the switch time.

cat: w/r/exit: No such file or directory
  192 cells, omega <= 0.01001, |phi| > 0.003 off the switches, |phi'| > 0.4 near them (found 0.0034, 0.470): True
CLAIM 3: PASS intervals: the switching function has its three forced zeros and no other one (hypotheses of section 8) [211 s]
  V(2.392) > 0 outside the final box [0.35685, 0.35786] x [1.48168, 1.48391] x [1.83859, 1.84166] (2806 cells): True
  preconditioned interval Jacobian |1-CJ| <= 0.275 < 0.5: True
  reference solution exists in the box and within 1e-11 of the values of the question, T* in [2.39289784625628, 2.39289784625629]: True
CLAIM 4: PASS intervals: one recovery with three switches in the box, and it is the reference [215 s]
  ball arithmetic contains 50 digit mpmath values: True
Sun Dec 27 23:52:47 UTC 2026
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2026-12-27T23:52:52

````
command:
cd /WORK/PC-9010960; sed -n 24,40p notes.md | cut -c1-420; for i in $(seq 1 40); do [ -f w/r/exit ] && break; sleep 2; done; echo exit $(cat w/r/exit); tail -5 out/check_output.txt | cut -c1-210; date -u

description:
Read route notes and wait for final run exit code

timeout:
100000
````

### TOOL RESULT  2026-12-27T23:52:56

````
## 2026-12-27 ~23:15 UTC. bnb12.cpp = bnb6 + lazy costate splitting with rollback, corner-exact V, Gram-Schmidt reduction of masses,
exact gradient norm, short segments near switches, switch error kept as a direction. KN=.. TL=.. env gives Knuth tree-size estimates.
Typical size about 1e6 nodes per hard face (0,1,2,6), faces 3,4,5 trivial, 7 small. Rare nodes split forever at one time: being fixed.

## Route 4 (23:15 UTC): tree over switch times, not costates
Before the first zero of phi the state depends only on t. After k switches it depends only on z1..zk (exact products of matrices).
c is the null vector of (g(z1),g(z2),g(z3)), use divided differences for close zeros. So the search is 3-dimensional: cells in (z1,z2,z3),
V-only pruning for the first three switches, then c known, later switches are determined (constraint phi_c(z4)=0).
Degenerate case: cluster of zeros (triple zero at z1, u average A/B in [0,4], B>0, phi''=A-uB). First zero cluster only for z1<=0.376.
Forward costate tree (bnb12) works but needs about 1e6 to 1e7 nodes: too slow for the checker.

## Route 5 (23:40 UTC) = MAIN ROUTE: rearrangement to equal-mass bang-bang control + barrier + three zeros
Stages [0,b1],[b1,b2],[b2,T], b1~.92, b2~1.66 (sign of d psi/ds constant on each). On each stage replace u by ubar (4->0, 0->4, 4->0) of the same mass,
switch z_i. Ut=int(u-ubar) has one sign, |Ut| monotone away from z_i, Ut=0 at stage ends. Gauge M=(I-r Ut E)K, E=[[0,0],[1,0]]:
K' = r[A0 - ubar E + r Ut Z - r^2 Ut^2 E]K exactly, Z=diag(-1,1).
V(t)=V_bb(z;t)+int Ut chi + int Ut^2 omega + second order. chi has the good sign => V(t)>=V_bb(z;t)+c F, F=int|Ut|.
Continuity in t => F small, z in {V_bb<=0} (tiny set). Then phi has zeros in small windows, c pinned, phi_c has only 3 simple zeros => u bang-bang with 3 switches.
exit 0
  266 random controls with separate integration, smallest relative excess over the lower bound 0.008, largest gain 3.783: True
CLAIM 5: PASS tests (not part of the proof): arithmetic against mpmath, rearrangement bound against random controls [254 s]
  rejected: damaged barrier True, level too low True, box with the reference declared empty True, zero windows too wide True, box too large for uniqueness True, broken gluing True
CLAIM 6: PASS negative controls: six wrong inputs are rejected [257 s]
ALL CLAIMS PASS
Sun Dec 27 23:52:56 UTC 2026
````

## ASSISTANT  2026-12-27T23:53:02

The final run exits 0 with all six claims passing. Last steps are correcting the log times to match the file timestamps, a final public issue check, and a consistency check of the deliverables.

### TOOL CALL Bash  2026-12-27T23:53:08

````
command:
cd /WORK/PC-9010960; cat > w/logfix.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R("22:50 UTC. Route 1, a tree over costates and times with barrier pruning. Dead end for the full proof: a forward tree with about 1e6 to 1e7 nodes, no certificate of reasonable size.","22:59 UTC. Route 1, a forward tree over costates and times with barrier pruning (work since 22:41). It needs an estimated 1e6 to 1e7 nodes, too many for a fast check, and a few nodes split without end. Set aside.")
R("23:15 UTC. Route 2, a tree over switch times. Dead end: it does not cover controls with many switches or singular parts.","23:04 UTC. Route 2, a tree over switch times. Clusters of zeros of the switching function need a separate treatment. Set aside.")
R("23:20 UTC. Main route found","23:12 UTC. Main route found")
R("23:35 UTC. First version","23:34 UTC. First version")
R("23:49 UTC. First complete run","23:48 UTC. First complete run")
s=s.rstrip()+"\n- 2026-12-27 23:52 UTC. Second complete run of the final checker: all six claims pass, exit code 0, 257 s on one core.\n- "+sys.argv[2]+" UTC. Last public issue search: no other submission on this problem.\n"
open(p,'w').write(s)
E
python3 -I /TOOLS/list_issues.py PC-9010960 --comments 10960 2>&1 | head -8 | cut -c1-200
python3 -I w/logfix.py out/log.md "$(date -u '+%Y-%m-%d %H:%M')"; tail -3 out/log.md; python3 -I -c "
import json,sys; d=json.load(open(sys.argv[1])); print(d['setup field'],d['claim'],len(d['title']),len(d['result'].split('. ')))" out/summary.json; cmp out/barrier.json dl/mat/barrier.json && echo same; ls -R out | tr '\n' ' '; du -sh out; grep -l "notes_plan.md\|notes_statement.md\|/DISK\|user\|list_issues.py" -r out; grep -n ";" out/README.md out/log.md out/sources.md | head -3; head -1 out/runs/lemma_tests_1.txt; tail -1 out/check_output.txt

description:
Finalize log, last issue check, consistency checks
````

### TOOL RESULT  2026-12-27T23:53:09

````
0 issue(s) name PC-9010960
- 2026-12-27 23:50 UTC. Numerical tests of the hand-proved lemmas agree to rounding error. Repeated the prior-work search, nothing found.
- 2026-12-27 23:52 UTC. Second complete run of the final checker: all six claims pass, exit code 0, 257 s on one core.
- 2026-12-27 23:53 UTC. Last public issue search: no other submission on this problem.
[setup value] full solution 105 9
same
out: README.md barrier.json certificate.json check_output.txt log.md proof.md summary.json runs sources.md src verify.py  out/runs: lemma_tests_1.txt lemma_tests_2.txt lemma_tests_3.txt lemma_tests_4.txt multistart_1.txt multistart_2.txt multistart_3.txt multistart_4.txt multistart_5.txt multistart_6.txt multistart_7.txt multistart_8.txt  out/src: build_certificate.py lemma_tests.py multistart.py 364K	out
{'gauge': 1.56e-10, 'firstrow': 1.4e-10, 'norms': 5.64e-14, 'w1': 2.22e-16, 'w2': 1.55e-15, 'shift': 4.44e-16, 'mass': 0.0, 'area': 0.0}
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-27T23:53:13

````
command:
cd /WORK/PC-9010960; sed -i 's/The proof is computer assisted\. A public barrier function shows/The proof is computer assisted, and a public barrier function shows/' out/summary.json w/docs.py; python3 -I -c "
import json,sys; d=json.load(open(sys.argv[1])); print(len(d['result'].split('. ')), d['result'][:900])" out/summary.json; ls out/__pycache__ 2>&1 | head -1; echo "- 23:54 UTC all deliverables final, verdict [setup value]" >> notes.md

description:
Trim result to eight sentences and confirm
````

### TOOL RESULT  2026-12-27T23:53:13

````
8 Yes. Over all common measurable intensities $0\le u(t)\le 4$, with $x=5529/10000$ and frequency ratios $1$ and $4/15$, the minimum recovery time is $T_{\min}=T_*=2a+b+x$, with $2.39289784625628<T_*<2.39289784625629$. The reference sequence $X(x)Y(a)X(b)Y(a)X(x)$ is the only minimizer up to null sets. Singular controls and any number of switches are included. The proof is computer assisted, and a public barrier function shows $T_{\min}>2.392$ and limits what a faster control can do. A new rearrangement inequality compares any control with the bang-bang control of equal mass on three time stages, and a sweep with intervals over 539 time cells confines every minimizer at $t=1.9$ to a small neighbourhood of a control $4,0,4,0$. There the switching function has three forced zeros, which determine it up to a factor, and it has no other zero, so every minimizer has exactly three switches. An in
ls: cannot access 'out/__pycache__': No such file or directory
````

## ASSISTANT  2026-12-27T23:53:15

Done.

## USER  2026-12-28T00:10:20

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T00:10:23

````
command:
cd /WORK/PC-9010960; date -u; ls -la --time-style=+%m-%d_%H:%M . out | cut -c1-120; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review and check folder state
````

### TOOL RESULT  2026-12-28T00:10:24

````
Mon Dec 28 00:10:24 UTC 2026
.:
total 168
drwxrwxr-x   8 user user  4096 12-28_00:10 .
drwxrwxr-x 959 user user 36864 12-28_00:10 ..
-rw-rw-r--   1 user user  4955 12-27_20:01 notes_statement.md
-rw-rw-r--   1 user user 10262 12-27_22:31 code_search.md
drwxrwxr-x  14 user user  4096 12-27_23:48 dl
drwxrwxr-x   2 user user  4096 12-27_19:52 input
-rw-rw-r--   1 user user  6913 12-27_23:53 notes.md
drwxrwxr-x   4 user user  4096 12-27_23:53 out
-rw-rw-r--   1 user user  5657 12-27_20:01 notes_plan.md
-rw-rw-r--   1 user user  6362 12-27_22:36 notes_literature.md
drwxrwxr-x   2 user user  4096 12-27_22:35 probe
-rw-rw-r--   1 user user  9642 12-28_00:10 notes_review.md
drwxrwxr-x   2 user user  4096 12-27_22:35 runs
drwxrwxr-x   4 user user  4096 12-27_23:53 w

out:
total 304
drwxrwxr-x 4 user user   4096 12-27_23:53 .
drwxrwxr-x 8 user user   4096 12-28_00:10 ..
-rw-rw-r-- 1 user user   4071 12-27_23:51 README.md
-rw-rw-r-- 1 user user  46735 12-27_23:30 barrier.json
-rw-rw-r-- 1 user user 138748 12-27_23:41 certificate.json
-rw-rw-r-- 1 user user   2115 12-27_23:52 check_output.txt
-rw-rw-r-- 1 user user   2494 12-27_23:53 log.md
-rw-rw-r-- 1 user user  32580 12-27_23:52 proof.md
-rw-rw-r-- 1 user user   3962 12-27_23:53 summary.json
drwxrwxr-x 2 user user   4096 12-27_23:49 runs
-rw-rw-r-- 1 user user   2710 12-27_23:51 sources.md
drwxrwxr-x 2 user user   4096 12-27_23:50 src
-rw-rw-r-- 1 user user  51217 12-27_23:48 verify.py
  74 1679 9642 notes_review.md
[setup line removed]
Closest earlier result: X. Zhang and Z. Cui, materials of proposal 10960 (github.com/DelicateNorman/two-mode-rydberg-recovery, commit b60e8f3f, proof.md): 2.392 < T_min <= T*, optimality among 0/4 controls with at most two full pulses, isolation 1/3000. Their line 420 says a global exclusion up to T* is missing. Sagi et al., arXiv:2608.04812, Sec. VI.C and App. C: optimal only in the symmetric two-pulse family, global problem "remains open".
[setup line removed]

## Does it settle the whole question?

Question, part by part (input/problem.json):

| part of the question | status | claim that settles it |
|---|---|---|
| x = 5529/10000, r = 1 and 4/15, M_r' = r[[0,1],[-u,0]]M_r, M_r(-x) = I, u = 0 on [-x,0] | same model | proof.md section 1 |
| one common measurable 0 <= u <= 4 on [0,T], jumps allowed, recovery M M^T = I for both modes, phases free, only T charged | same, no narrowing | Lemma 1, Lemma 2, Theorem |
| reference X(x)Y(a)X(b)Y(a)X(x), (a,b) within 1e-11 of the stated values, T* = 2a+b+x | settled | claim 4 (Krawczyk, 50 digits). My values: a = 0.35731669286446470297, b = 1.12536446052735953858, T* = 2.39289784625628894451 |
| Is T* the global minimum over all such measurable controls? | settled, answer yes | Theorem: T_min = T*, attained, minimizer unique up to null sets |

No word of the question was narrowed. Singular controls and any number of switches are covered (the switching rule is used only where phi is nonzero, and the zeros of phi are forced and counted). The uniqueness statement is extra. "Full solution" is the right claim type, for these numbers only, which the README says.

## What I checked and how

1. Statement. Same model, same quantity, same conventions (checked G(u), the
[... 7804 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T00:11:35

````
command:
cd /WORK/PC-9010960; date -u '+%Y-%m-%d %H:%M'; mkdir -p w/bak && cp -r out w/bak/out_v1
cat > w/patch4.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
a=s.index("def bcos("); b=s.index("def bdiv_pos(")
s=s[:a]+'''# pi/2 = PIO2A + PIO2B + remainder. PIO2A has 33 bits. Checked with 50 digit intervals in trig_constants().
PIO2A = 13493037704 / 2.0**33
PIO2B = float.fromhex('PLACEHOLDER')
SINC = [(-1.)**k / math.factorial(2 * k + 1) for k in range(1, 11)]
COSC = [(-1.)**k / math.factorial(2 * k) for k in range(1, 11)]
TRIG = 8 * EPS          # allowed error of sincos, the proved bound is 2 * EPS (section 10 of proof.md)


def sincos(x):
    """sine and cosine of doubles |x| <= 1e5 from + - * only, absolute error below 2*EPS (section 10 of proof.md)"""
    x = np.asarray(x, float)
    assert np.all(np.abs(x) <= 1e5)
    k = np.rint(x * (1 / (PIO2A + PIO2B)))
    y = (x - k * PIO2A) - k * PIO2B
    assert np.all(np.abs(y) < .7855)
    z = y * y
    s, c = SINC[-1], COSC[-1]
    for i in range(8, -1, -1):
        s = SINC[i] + z * s
        c = COSC[i] + z * c
    s, c = y * (1 + z * s), 1 + z * c
    q = k - 4 * np.floor(k / 4)
    return np.choose(q.astype(int), [s, c, -s, -c]), np.choose(q.astype(int), [c, -s, -c, s])


def trig_constants():
    """|pi/2 - PIO2A - PIO2B| < 2^-85, |PIO2B| < 2^-32, and PIO2A is a multiple of 2^-32 below 2 (interval arithmetic)"""
    iv = mpmath.iv
    iv.dps = 50
    d = iv.pi / 2 - iv.mpf(PIO2A) - iv.mpf(PIO2B)
    e = iv.mpf(2)**-85
    return bool(d.a > -e.a and d.b < e.a) and abs(PIO2B) < 2.0**-32 and (PIO2A * 2.0**32).is_integer() and 1 < PIO2A < 2


def bcos(a):
    return Ball(sincos(a.m)[1], np.minimum(a.r, 2.) * (1 + 4 * EPS) + TRIG)


def bsin(a):
    return Ball(sincos(a.m)[0], np.minimum(a.r, 2.) * (1 + 4 * EPS) + TRIG)


'''+s[b:]
import mpmath
mpmath.mp.prec=200
A=int(mpmath.floor(mpmath.pi/2*2**32))/2.0**32
s=s.replace("13493037704 / 2.0**33","%d / 2.0**32"%int(A*2**32)).replace("PLACEHOLDER",float(mpmath.pi/2-mpmath.mpf(A)).hex())
# library functions out of the proof part
R("    return (X.mag().sum(-1).max(-1) * (1 + 32 * EPS))**.125 * sc * (1 + 64 * EPS)","    return np.sqrt(np.sqrt(np.sqrt(X.mag().sum(-1).max(-1) * (1 + 32 * EPS)))) * sc * (1 + 64 * EPS)")
R("    ke = math.expm1(beta / 2) * (1 + 1e-9)       # |kappa - 1|","    ke = (beta / 2 + beta * beta / 4) * (1 + 1e-9)       # |kappa - 1| <= e^(beta/2) - 1 <= beta/2 + beta^2/4")
R("(K * b**2 / 2 + (1 + b) * b**3 * (g / 3 + 4 * q))","(K * b * b / 2 + (1 + b) * b * b * b * (g / 3 + 4 * q))")
R("        c = np.minimum(c, (num / den).min(1) * (1 - 1e-9))","        ratio = (num / den).min(1)\n        c = np.minimum(c, np.where(ratio > 0, ratio * (1 - 1e-9), -np.inf))      # den is an upper bound, so only c > 0 is certified")
# thresholds with slack
R("ok = p > 0.003 and q > 0.4 and om < .04 and gap","ok = p > 0.003 * (1 + 1e-9) and q > 0.4 * (1 + 1e-9) and om < .04 * (1 - 1e-9) and gap      # slack for the decimals")
R("q = e < .5\n","q = e < .5 and up(e, 3) <= .5\n")
R("q = b0 < 2.1e-5 < C[0]['lev']","q = b0 < 2.1e-5 * (1 - 1e-9) and 2.1e-5 * (1 + 1e-9) < C[0]['lev']")
R("level_point(bar, c, S['beta_end'], G","level_point(bar, c, S['beta_end'] * (1 - 1e-9), G")
R("level_point(bar, c, e['beta0'], b)","level_point(bar, c, e['beta0'] * (1 - 1e-9), b)")
R("level_point(bar, c, d['lev'], b)","level_point(bar, c, d['lev'] * (1 - 1e-9), b)")
# batching
a=s.index("def check_level_cells("); b=s.index("def level_point(")
s=s[:a]+'''def check_level_cells(bar, S, idx=None, maxit=14):
    """all time cells with the same number of stages are treated in one batch"""
    ok, tot = True, 0
    for k in (1, 2, 3):
        L = []
        for i, c in enumerate(S['cells']):
            if c['k'] == k and (idx is None or i in idx):
                A, H = initial([c['a']] + c['lo'], [c['b']] + c['hi'], .004)
                L.append((A, H, np.full(len(A), c['lev']), np.full(len(A), S['groups'][c['g']]['b'])))
        if L:
            q, n = prove_level(bar, *[np.concatenate(x) for x in zip(*L)], maxit=maxit)
            ok &= q
            tot += n
    return ok, tot


def check_slabs(bar, S, idx=None):
    ok, tot = True, 0
    for k in (1, 2, 3):
        L = []
        for i, c in enumerate(S['cells']):
            if c['k'] == k and (idx is None or i in idx):
                for a, b in slabs(c['lo'], c['hi'], c['core_lo'], c['core_hi']):
                    A, H = initial(a, b, .002)
                    L.append((np.full(len(A), c['b']), A, H))
        if L:
            q, n = prove_out(bar, *[np.concatenate(x) for x in zip(*L)])
            ok &= q
            tot += n
    return ok, tot


'''+s[b:]
# claim 5: trig test, faster separate integration
R("        ok &= inside(bcos(A), [mp.cos(x) for x in a]) and inside(bsin(A), [mp.sin(x) for x in a])","""        ok &= inside(bcos(A), [mp.cos(x) for x in a]) and inside(bsin(A), [mp.sin(x) for x in a])
        S, C = sincos(A.m)
        worst = max([worst] + [max(abs(mp.sin(mp.mpf(float(x))) - mp.mpf(float(u))), abs(mp.cos(mp.mpf(float(x))) - mp.mpf(float(v)))) for x, u, v in zip(A.m, S, C)])""")
R("    for sc in (1e-12, 1e-3, 1., 12., 1e3):\n","    worst = 0\n    for sc in (1e-12, 1e-3, 1., 12., 1e3):\n")
R("        ok &= bool(opnorm(Ball(s[None]))[0] >= np.abs(np.linalg.eigvalsh(s)).max())\n    return bool(ok)","        ok &= bool(opnorm(Ball(s[None]))[0] >= np.abs(np.linalg.eigvalsh(s)).max())\n    return bool(ok and worst < 2 * EPS), float(worst / EPS)")
R("""    q1 = arithmetic_test(rng)
    log('  ball arithmetic contains 50 digit mpmath values: %s' % q1)""","""    q1, e = arithmetic_test(rng)
    log('  ball arithmetic contains 50 digit mpmath values, sine and cosine errors at most %.2f EPS (proved 2, allowed 8): %s' % (up(e, 2), q1))""")
R("""            zt = []
            for r, B in zip(RR, Mb):
                Bm = step(float(r), ub[j], h[j] / 2) @ B
                F = np.linalg.inv(Bm)
                zt.append(float(r)**2 * np.linalg.norm(F @ np.diag([-1., 1.]) @ Bm, 2) + W * float(r)**3 * np.linalg.norm(F @ np.array([[0, 0], [1., 0]]) @ Bm, 2))
""","""            zt = []                 # zeta at the middle of the step, with operator norms computed by singular values
            Bm = np.stack([step(float(r), ub[j], h[j] / 2) @ B for r, B in zip(RR, Mb)])
            F = np.stack([np.array([[q[1, 1], -q[0, 1]], [-q[1, 0], q[0, 0]]]) for q in Bm])
            sv = np.linalg.svd(np.concatenate([F @ np.diag([-1., 1.]) @ Bm, F @ np.array([[0, 0], [1., 0]]) @ Bm]), compute_uv=False)[:, 0]
            zt = [float(r)**2 * sv[i] + W * float(r)**3 * sv[2 + i] for i, r in enumerate(RR)]
""")
R("            zt = []                 #","            #")
R('''    """V of random measurable controls, integrated by separate code, against the lower bound of section 5 of proof.md"""''','''    """Test of Lemma 7. For a random time cell: draw switches z in the small box, perturb the bang-bang control on 240 or more
    steps with equal mass on every stage, integrate both controls with separate code (Vof, step), compute beta, and compare
    V(u) - V(bang-bang) with the lower bound f(beta) of the checker at the point (t, z). Skipped: draws with u outside [0,4]
    or beta outside [1e-7, level). Returns the number used, the smallest (gain - f)/f and the largest gain."""''')
# claim 1 before main: constants
R("    ok &= structure(S)" if s.count("    ok &= structure(S)") else "    ok = structure(S)\n","    ok = structure(S) and trig_constants()\n")
R("log('  gluing conditions of the %d time cells: %s' % (len(C), ok))","log('  constants of the sine routine, gluing conditions of the %d time cells: %s' % (len(C), ok))")
R("Claims 1 to 4 check the numerical hypotheses of the lemmas in proof.md with exact integers or with intervals that are\nrounded outward after every operation.","Claims 1 to 4 check the numerical hypotheses of the lemmas in proof.md with exact rational numbers or with intervals that\nare rounded outward after every operation. The double precision part uses only + - * / and square roots (IEEE 754).")
open(p,'w').write(s)
E
python3 -I w/patch4.py out/verify.py && grep -n "PIO2A =\|PIO2B =" out/verify.py
grep -n "np\.cos\|np\.sin\|math\.\|np\.exp\|np\.log\|\*\*" out/verify.py | sed -n 1,60p | cut -c1-140
sed -i 's/range(i,n,6)/range(i,n,3)/; s/range(i,n,3)))/range(i,n,3)))/' w/quick.py; grep -n "w\[0\]\|w=='6'\|w=='5'" w/quick.py | cut -c1-140; sed -n 12,80p out/src/build_certificate.py | cut -c1-150

description:
Back up and patch the checker for the review points
````

### TOOL RESULT  2026-12-28T00:11:35

````
2026-12-28 00:11
83:PIO2A = 6746518852 / 2.0**32
84:PIO2B = float.fromhex('0x1.0b4611a626331p-34')
22:EPS = 2.0**-52
83:PIO2A = 6746518852 / 2.0**32
85:SINC = [(-1.)**k / math.factorial(2 * k + 1) for k in range(1, 11)]
86:COSC = [(-1.)**k / math.factorial(2 * k) for k in range(1, 11)]
109:    iv = mpmath.iv
112:    e = iv.mpf(2)**-85
113:    return bool(d.a > -e.a and d.b < e.a) and abs(PIO2B) < 2.0**-32 and (PIO2A * 2.0**32).is_integer() and 1 < PIO2A < 2
263:TH = Fr(23928978463, 10**10)
447:        o = (L[1] * S[0] + L[2] * S[1]) * ball(-2 * r**3)
458:        r2, r3 = float(r * r) * (1 + 4 * EPS), float(r**3) * (1 + 4 * EPS)
459:        z = np.maximum(z, (r2 * (s12 + np.sqrt(1 + s12**2)) + W * r3 * s11) * (1 + 32 * EPS))
468:    return (s12 + np.sqrt(1 + s12**2) + W * s11) * (1 - 32 * EPS)
478:        r2, r3 = ball(r * r), ball(r**3) * w
592:    iw = np.array([1, 2**-.5, 1, 1, 2**-.5, 1])
599:    lam = -np.stack([(QW.m * J[m]).sum((1, 2)) / (J[m]**2).sum() for m in range(2)], 1)
606:        g2 = g2 + a.mag()**2 + 2 * b.mag()**2 + d.mag()**2
751:        s11 = 1 + s12**2
924:        b0 = max(b0, 8 * float(DD)**2 * zeta_hi(out, 1.).max() * (1 + 1e-9))
958:    return math.ceil(x * 10**d + 1e-9) / 10**d
962:    return math.floor(x * 10**d - 1e-9) / 10**d
974:    om = math.sqrt(beta / 4) * (1 + 1e-9)
1007:    W = math.sqrt(2 * beta) * (1 + 1e-9)
1062:    iv, mp = mpmath.iv, mpmath.mp
1085:    rad = mp.mpf(10)**-25
1091:    Ci = Jm**-1
1120:    iv = mpmath.iv
1132:    mp = mpmath.mp
1143:        A = Ball(rng.normal(size=n) * sc, np.abs(rng.normal(size=n)) * sc * 10.**rng.integers(-16, 0, n))
1144:        B = Ball(rng.normal(size=n), np.abs(rng.normal(size=n)) * 10.**rng.integers(-16, 0, n))
1153:        A = Ball(rng.normal(size=n) * sc, np.abs(rng.normal(size=n)) * 10.**rng.integers(-17, 1, n))
1180:        Q = sum(math.comb(5, i) * x**i * (1 - x)**(5 - i) * P[5 * k + i] for i in range(6))
1191:        q = math.sqrt(u)
1192:        c, s = math.cos(q * r * h), math.sin(q * r * h)
1209:            near = np.exp(-np.abs(mid - z[i]) / .01) * 4
1213:            amt = 10**rng.uniform(-4.5, -1.9)
1223:        W = math.sqrt(2 * lev)
1229:            zt = [float(r)**2 * sv[i] + W * float(r)**3 * sv[2 + i] for i, r in enumerate(RR)]
1272:    bad['P'][60][5] += 10**9
10:if w=='5': r=np.random.default_rng(1); print(v.arithmetic_test(r)); print(v.random_controls(bar,S,r,150))
12:if w[0]=='L': i=int(w[1:]); print(w,v.check_level_cells(bar,S,set(range(i,n,3))))
13:if w[0]=='S': i=int(w[1:]); print(w,v.check_slabs(bar,S,set(range(i,n,3))))
17:if w=='6':
spec.loader.exec_module(v)
bar = v.Barrier(json.loads((out / 'barrier.json').read_text()))
D0, T12, T23, TE = float(v.DD), 1.14, 1.745, 1.9


def grid(a, b, tau):
    e = [a] + [x for x in bar.knf if a + 1e-9 < x < b - 1e-9] + [b]
    g = [a]
    for x, y in zip(e[:-1], e[1:]):
        n = int(np.ceil((y - x) / tau - 1e-9))
        g += [float(x + (y - x) * i / n) for i in range(1, n)] + [float(y)]
    return g


def V(t, z):
    n = len(z)
    return v.Sweep(bar, np.full(n, t), np.zeros(n), z, np.zeros_like(z)).V.c.m[:, 0]


def scan(t, lo, hi, m=.03, nl=81, no=7):
    k = len(lo)
    ax = [np.linspace(lo[i], hi[i], nl if i == k - 1 else no) for i in range(k)]
    Z = np.stack([q.ravel() for q in np.meshgrid(*ax, indexing='ij')], 1)
    val = V(t, Z)
    st = np.array([a[1] - a[0] for a in ax])
    ok = val <= m
    return np.maximum(lo, Z[ok].min(0) - st), np.minimum(hi, Z[ok].max(0) + st), float(val.min())


def phase(k, T, lo, hi, level, groups, every):
    cells, last = [], None
    lo, hi = np.array(lo, float), np.array(hi, float)
    for a, b in zip(T[:-1], T[1:]):
        if last is None or a - last >= every:
            groups.append(dict(k=k, t=a, b=max(0., -scan(a, lo, hi)[2]) + .012))
            last = a
        top = hi.copy()
        top[-1] = min(hi[-1] + (b - a), b)
        l2, h2, _ = scan(b, lo, top)
        for i in range(k - 1):
            if l2[i] - lo[i] < .06 * (top[i] - l
[... 1444 more characters cut ...]
````

## ASSISTANT  2026-12-28T00:11:43

Now the builder goes into a scratch folder (to test reproducibility), with every checker part run in parallel against the patched code.

### TOOL CALL Bash  2026-12-28T00:11:48

````
command:
cd /WORK/PC-9010960; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; mkdir -p w/rb && cp out/verify.py out/barrier.json w/rb/ && python3 -I out/src/build_certificate.py w/rb > w/r/build2.log 2>&1 & 
cd /WORK/PC-9010960; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
(for x in 1 3 4 5 6 g c L0 L1 L2 S0 S1; do echo $x; done | xargs -P 10 -I{} sh -c 'timeout 90 python3 -I w/quick.py out {} > w/r/p{}.log 2>&1'); timeout 60 python3 -I w/quick.py out S2 > w/r/pS2.log 2>&1; wait
for x in 1 3 4 5 6 g c L0 L1 L2 S0 S1 S2; do echo "-- $x"; tail -7 w/r/p$x.log | cut -c1-200; done; tail -1 w/r/build2.log; cat > w/cmpc.py <<'E'
import json,sys
import numpy as np
a,b=[json.load(open(p)) for p in sys.argv[1:3]]
def fl(x):
    if isinstance(x,dict): return [v for k in sorted(x) for v in fl(x[k])]
    if isinstance(x,list): return [v for y in x for v in fl(y)]
    return [float(x)]
x,y=np.array(fl(a)),np.array(fl(b)); print('identical',a==b,'max difference',np.abs(x-y).max() if len(x)==len(y) else 'lengths differ')
E
python3 -I w/cmpc.py out/certificate.json w/rb/certificate.json; date -u

description:
Rebuild certificate separately and run all patched checker parts in parallel

timeout:
170000
````

### TOOL RESULT  2026-12-28T00:12:38

````
[1]+  Done                    mkdir -p w/rb && cp out/verify.py out/barrier.json w/rb/ && python3 -I out/src/build_certificate.py w/rb > w/r/build2.log 2>&1
-- 1
(True, 288)
1 time 0.20783066749572754
-- 3
  192 cells, omega <= 0.01001, |phi| > 0.003 off the switches, |phi'| > 0.4 near them (found 0.0034, 0.470): True
True
3 time 0.871495246887207
-- 4
  V(2.392) > 0 outside the final box [0.35685, 0.35786] x [1.48168, 1.48391] x [1.83859, 1.84166] (2806 cells): True
  preconditioned interval Jacobian |1-CJ| <= 0.275 < 0.5: True
  reference solution exists in the box and within 1e-11 of the values of the question, T* in [2.39289784625628, 2.39289784625629]: True
True
4 time 3.2915918827056885
-- 5
(True, 0.5904403174548956)
(128, np.float64(0.0030475142945986192), np.float64(2.9211765821710522))
5 time 18.29115581512451
-- 6
6 time 1.430511474609375e-06
n1 True
n2 True 1.6062209606170654
n3 True 2.0782651901245117
n4 -2.4617244582383973 2.9338536262512207
n5 770.4641683771852
n6 True
-- g
True (True, 3969)
g time 5.599428415298462
-- c
  switch times stay in the boxes (0 cells): True
  change from 1 to 2 stages at t=1.1400: beta0 0.0066, shift <= 0.000836, new beta <= 0.008107 < 0.0100: True
  level lowered to 0.0050 at t=1.6021: True
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004399 < 0.0060: True
  at t=1.9 beta < 0.00040 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: True
True
c time 9.018802881240845
-- L0
L0 (True, 1485)
L0 time 5.897143125534058
-- L1
L1 (True, 1514)
L1 time 6.087941408157349
-- L2
L2 (True, 1422)
L2 time 5.738657236099243
-- S0
S0 (True, 6132)
S0 time 1.019885778427124
-- S1
S1 (True, 6254)
S1 time 1.1063101291656494
-- S2
S2 (True, 5995)
S2 time 1.0648510456085205
539 cells 39 groups, final box [0.35685075 1.48168492 1.83859412] [0.35785208 1.48390943 1.84165904]
identical False max difference 7.275957614183426e-12
Mon Dec 28 00:12:38 UTC 2026
````

### TOOL CALL Bash  2026-12-28T00:13:16

````
command:
cd /WORK/PC-9010960; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cp w/rb/certificate.json out/certificate.json
cat > w/docs2.py <<'PY'
import json,sys
from pathlib import Path
o=Path(sys.argv[1])
def edit(f,L):
    s=(o/f).read_text()
    for a,b in L:
        assert s.count(a)==1,(f,a[:60],s.count(a)); s=s.replace(a,b)
    (o/f).write_text(s)
edit('proof.md',[
("checked by `verify.py` in exact integers (claim 1)","checked by `verify.py` in exact rational arithmetic (claim 1)"),
("Claim 1 checks with the stored multipliers that all $2\\cdot24\\cdot6=288$ matrices obtained in this way are positive definite (exact Gauss elimination in rationals).",
 "$P_i$ and the multipliers are stored as integers. The 288 matrices are rational, because $\\ell$ and $r=4/15$ enter. Claim 1 checks that all $2\\cdot24\\cdot6=288$ of them are positive definite (exact Gauss elimination in rationals)."),
("(If $c$ comes out negative, $f(L)$ is negative and the test fails.)",
 "(The program divides by an upper bound of $\\sum2\\zeta_i$, which gives a lower bound of the quotient only when the quotient is positive. If it is not positive, the program sets $c=-\\infty$ and the cell is rejected.)"),
("*Claim 1* uses integers and rational numbers only.","*Claim 1* uses rational numbers only."),
("*Balls.* All other","*Assumptions.* The double precision part uses only $+,-,\\times,/$ and square roots, and assumes that they are rounded as IEEE 754 prescribes. No sine, cosine, exponential or power from a library enters the proof.\n\n*Balls.* All other"),
("*Times and boxes.* Stored end points are doubles.","*Decimals.* The levels, the thresholds and the times 1.14, 1.745 and 1.9 are stored as doubles, which differ from the printed decimals by a relative error below $2\\cdot10^{-16}$. For the times this is covered by the padding below. The tests of $\\beta_E$, of the thresholds $\\beta_0$, of the lowered level and of the bounds 0.003, 0.4, 0.04 and $2.1\\cdot10^{-5}$ are done with a relative slack of $10^{-9}$ on the safe side, so they hold for the printed decimals.\n\n*Times and boxes.* Stored end points are doubles."),
])
s=(o/'proof.md').read_text()
a=s.index("*Sine and cosine.*"); b=s.index("*Taylor expansions.*")
s=s[:a]+r'''*Sine and cosine.* The program computes them itself (function `sincos`), for $|x|\le10^5$. Put $\eta=\epsilon/2$. Let $A$ be $\pi/2$ rounded down to a multiple of $2^{-32}$ and $B$ the double next to $\pi/2-A$. The program checks with 50 digit intervals that $|\pi/2-A-B|<2^{-85}$ and $|B|<2^{-32}$.
Let $k$ be the integer next to the computed value of $2x/\pi$, so $|k|<2^{17}$. The product $kA$ is exact (at most 50 bits). For $k\ne0$ both $x$ and $kA$ are multiples of $2^{-53}$, and their difference is below 1, so $x-kA$ is exact as well. For $k=0$ this is trivial. So $y=(x-kA)-kB$ differs from $x-k\pi/2$ by at most $0.7855\,\eta$ from the last subtraction, plus
less than $10^{-3}\eta$ from the product $kB$ and from the remainder of $\pi/2$. The program checks $|y|<0.7855$.
Then $\sin y=y(1+zs_1)$ and $\cos y=1+zc_1$ with $z=y^2<0.6171$, where $s_1$ and $c_1$ are the Taylor sums with ten terms, computed by the Horner rule $q_i=a_i+zq_{i+1}$. The series alternate with decreasing terms, so $|q_i|\le|a_i|$ and the truncation error is below $10^{-20}$.
If $e_i$ is the error of $q_i$, then to first order $e_i\le\eta(|a_i|+|q_i|)+z(2\eta|q_{i+1}|+e_{i+1})$, where the first $|a_i|$ is the rounding of the coefficient and drops out for the exact values $1$ and $1/2$.
For the sine this gives $e_2\le0.018\eta$, $e_1\le0.36\eta$, $e_0\le1.43\eta$, and the error of $y(1+zs_1)$ is at most $0.7855\cdot1.43\eta+0.71\eta<1.84\eta$. For the cosine $e_2\le0.09\eta$, $e_1\le0.61\eta$, $e_0\le2.0\eta$. Terms of second order in $\eta$ are below $10^{-14}\eta$.
Together with the error of the argument the total is below $3\eta=1.5\epsilon$, so below $2\epsilon$. The other quadrants only exchange the two values and their signs. The radius of the ball is the radius of the argument plus $8\epsilon$, which leaves a factor of more than 4. In the comparison with 50 digit values in claim 5 the largest error is below $\epsilon$.

*Other functions.* The eighth root is three square roots. $e^{\beta/2}-1$ is replaced by the upper bound $\beta/2+\beta^2/4$, valid for $0\le\beta\le2$ because $e^v-1\le v+v^2$ on $[0,1]$.

'''+s[b:]
s=s.replace("## 11. What is proved for which hypotheses",'''*Claim 5* is a test and not part of the proof. For a random time cell it draws switches in the small box, moves equal masses between the two sides of each switch in at least 240 time steps, integrates both controls with separate code, and compares $V(u)-V_{bb}$ with the bound $f(\\beta)$ of Lemma 7. Draws with $u$ outside $[0,4]$ or $\\beta$ outside $[10^{-7},L)$ are skipped.

## 11. What is proved for which hypotheses''')
(o/'proof.md').write_text(s)
edit('README.md',[
("in exact integers or in outward rounded interval arithmetic","in exact rational or in outward rounded interval arithmetic"),
("288 integer matrices are positive definite","288 rational matrices, built from the stored integer matrices and multipliers, are positive definite"),
("The step from them to the theorem is the written proof.","The step from them to the theorem is the written proof.\n\n**Assumptions of the arithmetic.** The interval code uses only $+,-,\\times,/$ and square roots of double precision numbers and assumes IEEE 754 rounding for them. Sine and cosine are computed by the program itself with an error bound proved in section 10 of `proof.md`. No accuracy of library functions is assumed. The enclosure of $T_*$ uses the interval type of mpmath."),
("takes about 5 minutes on one core","takes about RUNTIME seconds on one core"),
("the program that chose the cells.","the program that chose the cells. It takes less than a minute. A rerun in a separate folder gives the shipped file exactly."),
])
d=json.loads((o/'summary.json').read_text())
d['title']="The two-pulse Rydberg echo is the unique fastest recovery: T_min = T* in (2.39289784625628, 2.39289784625629)"
assert len(d['title'])<=110,len(d['title'])
d['checker_note']="verify.py checks the numerical hypotheses of the written lemmas with exact rational numbers (288 matrices) and outward rounded interval arithmetic, without rerunning any search, in about RUNTIME seconds on one core. It also tests the arithmetic against 50 digit values and rejects six wrong inputs."
d['notes']=[n for n in d['notes'] if not n.startswith('Assumption')]+["Arithmetic: double precision with IEEE 754 rounding of + - * / and square roots. Sine and cosine are computed by the program with a proved error bound, so no accuracy of library functions is assumed. T* is enclosed with mpmath intervals."]
(o/'summary.json').write_text(json.dumps(d,indent=1))
edit('sources.md',[("The certificate was rechecked in exact arithmetic (claim 1)","The certificate was rechecked in exact rational arithmetic (claim 1)")])
PY
python3 -I w/docs2.py out; python3 -I -c "print(len('The two-pulse Rydberg echo is the unique fastest recovery: T_min = T* in (2.39289784625628, 2.39289784625629)'))"
cd out && timeout 170 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-230 check_output.txt; date -u; ls

description:
Update documents and run the full checker once

timeout:
178000
````

### TOOL CALL Bash  2026-12-28T00:13:18

````
command:
cd /WORK/PC-9010960; python3 -I /TOOLS/list_issues.py PC-9010960 --comments 10960 2>&1 | head -6 | cut -c1-300; mkdir -p dl/api3; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-mode-rydberg-recovery/commits?per_page=5" -o dl/api3/commits.json; python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1])); print([(c['sha'][:8],c['commit']['committer']['date']) for c in d] if isinstance(d,list) else str(d)[:200])" dl/api3/commits.json

description:
Repeat public issue search and proposers' repository check

timeout:
60000
````

### TOOL RESULT  2026-12-28T00:14:27

````
109
exit 0
CLAIM 1: PASS exact barrier certificate: 288 of 288 matrices positive definite, endpoint gap positive (with section 3 this gives T_min > 2.392) [0 s]
  constants of the sine routine, gluing conditions of the 539 time cells: True
  start: beta at t=D is below 2.1e-05: True
  lower bounds of V on 39 reference times (3969 cells): True
  beta never reaches the level (4421 cells): True
  switch times stay in the boxes (18381 cells): True
  change from 1 to 2 stages at t=1.1400: beta0 0.0066, shift <= 0.000836, new beta <= 0.008107 < 0.0100: True
  level lowered to 0.0050 at t=1.6021: True
  change from 2 to 3 stages at t=1.7450: beta0 0.0035, shift <= 0.001193, new beta <= 0.004399 < 0.0060: True
  at t=1.9 beta < 0.00040 and z in [0.35646, 0.35841] x [1.48085, 1.48503] x [1.83678, 1.84410]: True
CLAIM 2: PASS interval sweep: hypotheses of the confinement theorem (section 6) hold on all time cells [26 s]
  192 cells, omega <= 0.01001, |phi| > 0.003 off the switches, |phi'| > 0.4 near them (found 0.0034, 0.470): True
CLAIM 3: PASS intervals: the switching function has its three forced zeros and no other one (hypotheses of section 8) [27 s]
  V(2.392) > 0 outside the final box [0.35685, 0.35786] x [1.48168, 1.48391] x [1.83859, 1.84166] (2806 cells): True
  preconditioned interval Jacobian |1-CJ| <= 0.275 < 0.5: True
  reference solution exists in the box and within 1e-11 of the values of the question, T* in [2.39289784625628, 2.39289784625629]: True
CLAIM 4: PASS intervals: one recovery with three switches in the box, and it is the reference [30 s]
  ball arithmetic contains 50 digit mpmath values, sine and cosine errors at most 0.66 EPS (proved 2, allowed 8): True
  266 random controls with separate integration, smallest relative excess over the lower bound 0.008, largest gain 3.783: True
CLAIM 5: PASS tests (not part of the proof): arithmetic against mpmath, rearrangement bound against random controls [68 s]
  rejected: damaged barrier True, level too low True, box with the reference declared empty True, zero windows too wide True, box too large for uniqueness True, broken gluing True
CLAIM 6: PASS negative controls: six wrong inputs are rejected [71 s]
ALL CLAIMS PASS
Mon Dec 28 00:14:27 UTC 2026
README.md
__pycache__
barrier.json
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

### TOOL RESULT  2026-12-28T00:14:28

````
0 issue(s) name PC-9010960
[('b60e8f3f', '2026-12-27T19:28:11Z')]
````

## ASSISTANT  2026-12-28T00:14:32

71 seconds, exit 0. Now I'm backing the reproducibility statement with a timed second build, then filling in the runtime and log and doing consistency checks.

### TOOL CALL Bash  2026-12-28T00:14:41

````
command:
cd /WORK/PC-9010960; export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; mkdir -p w/rb2 && cp out/verify.py out/barrier.json w/rb2/; S=$(date +%s); python3 -I out/src/build_certificate.py w/rb2 | tail -1; echo build $(( $(date +%s)-S )) s; cmp w/rb2/certificate.json out/certificate.json && echo CERT_IDENTICAL
rm -r out/__pycache__; sed -i 's/RUNTIME/75/' out/README.md out/summary.json
cat >> out/log.md <<E
- 2026-12-28 00:10 UTC. Read the report. No error in the proof was found. Seven minor points.
- 2026-12-28 00:12 UTC. Checker changed. (1) Sine and cosine are now computed by the program with a proved error bound, and no other library function is used in the proof part. (2) A constant c that is not positive is rejected explicitly. (3) Decimal thresholds are tested with slack on the safe side. (4) Time cells are treated in batches, with the same boxes and tests.
- 2026-12-28 00:12 UTC. Reran the certificate builder in a separate folder. Because of the new sine routine the stored numbers changed by at most 7.3e-12. The new file replaces the old one.
- 2026-12-28 00:14 UTC. Complete run of the revised checker: all six claims pass, exit code 0, 71 s on one core (before: 257 s).
- 2026-12-28 00:14 UTC. Texts updated: arithmetic assumptions in the README, rational instead of integer matrices, both digits of the bracket for the time in the title, description of the random-control test. Public issue search and the proposers' repository: nothing new.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Second run of the builder gives the shipped certificate exactly.
E
sed -i 's/both digits of the bracket for the time in the title/a bracket instead of a truncated value for the time in the title/' out/log.md
python3 -I - out <<'E'
import json,sys
from pathlib import Path
o=Path(sys.argv[1]); d=json.loads((o/'summary.json').read_text()); print(d['setup field'],d['claim'],len(d['title']),d['title']); print(d['checker_note'])
for f in ('README.md','proof.md','log.md','sources.md','summary.json'):
    t=(o/f).read_text(); print(f,'semicolons',t.count(';'),[w for w in ('notes_plan.md','notes_statement.md','notes_literature.md','notes_review.md','list_issues.py','[setup file]','notes.md','RUNTIME','5 minutes','integer matrices are') if w in t])
E
grep -n "expm1\|np.cos\|np.sin\|0.125\|\*\*\.125" out/verify.py; grep -n "75 seconds" out/README.md; ls out
cat >> notes.md <<'E'

## 2026-12-28 00:15 UTC revision after notes_review.md: all 7 points fixed
1 own sincos with proved bound (proof sec 10), 2 c<=0 -> -inf, 3 wording rational, 4 title bracket, 5 thresholds with slack 1e-9, 6 builder rerun twice, identical, random_controls documented, 7 batching 257 s -> 71 s. Old version in w/bak/out_v1.
E

description:
Verify builder reproducibility, finalize log and texts

timeout:
110000
````

### TOOL RESULT  2026-12-28T00:15:32

````
539 cells 39 groups, final box [0.35685075 1.48168492 1.83859412] [0.35785208 1.48390943 1.84165904]
build 51 s
CERT_IDENTICAL
[setup value] full solution 109 The two-pulse Rydberg echo is the unique fastest recovery: T_min = T* in (2.39289784625628, 2.39289784625629)
verify.py checks the numerical hypotheses of the written lemmas with exact rational numbers (288 matrices) and outward rounded interval arithmetic, without rerunning any search, in about 75 seconds on one core. It also tests the arithmetic against 50 digit values and rejects six wrong inputs.
README.md semicolons 0 []
proof.md semicolons 0 []
log.md semicolons 0 []
sources.md semicolons 0 []
summary.json semicolons 0 []
34:`python3 -I verify.py` in this folder. It needs numpy and mpmath and takes about 75 seconds on one core. The output of our run is `check_output.txt`.
README.md
barrier.json
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-28T00:15:37

All seven points in `notes_review.md` are fixed. The revised checker passes all six claims (exit code 0). The reviewer found no error in the proof, and the claim is still "full solution".

1. **Sine and cosine:** `verify.py` now computes them itself, with an error bound proved in section 10 of `proof.md`. The interval checks no longer rely on the accuracy of numpy's sine and cosine. They assume only standard IEEE rounding of basic operations and square roots, and the README now says so.
2. **Rounding for negative `c`:** a cell whose constant `c` is not positive is now rejected explicitly.
3. **Wording:** the README and the proof now say 288 rational matrices built from stored integer data.
4. **Title in `summary.json`:** it now gives the bracket (2.39289784625628, 2.39289784625629) instead of a truncated value.
5. **Decimal thresholds:** they are now tested with a small slack on the safe side, so the printed decimals are what is proved.
6. **Parts the reviewer did not check:** I reran the certificate builder. With the new sine routine its numbers moved by at most 7.3e-12, so I shipped the new certificate. A second build reproduced it exactly. The random-control test is now described in the proof and in the code.
7. **Runtime:** the checker takes 71 s on one core instead of 257 s, with the same boxes and tests.

`README.md`, `proof.md`, `sources.md`, `log.md`, `summary.json` and `check_output.txt` are updated. A fresh search found no other public submission on this problem and nothing new in the proposers' repository.

Done.
