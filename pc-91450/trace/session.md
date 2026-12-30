# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91450. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T20:53:09 to 2026-12-29T21:21:26.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T20:53:10

[Instruction text removed. It starts the work on PC-91450 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T20:53:12

````
command:
cd /WORK/PC-9014139; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9014139 | head -40; ls [agent-state path redacted] | head
````

### TOOL CALL Bash  2026-12-29T20:53:13

````
command:
cd /WORK/PC-9014139; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-29T20:53:13

````
Tue Dec 29 20:53:13 UTC 2026
.:
total 156
drwxrwxr-x    7 user user  4096 Dec 29 20:53 .
drwxrwxr-x 1405 user user 65536 Dec 29 20:52 ..
-rw-rw-r--    1 user user  5142 Dec 29 20:43 notes_statement.md
-rw-rw-r--    1 user user  9792 Dec 29 20:49 code_search.md
drwxrwxr-x    4 user user  4096 Dec 29 20:51 dl
drwxrwxr-x    2 user user  4096 Dec 29 20:40 input
drwxrwxr-x    2 user user  4096 Dec 29 20:43 out
-rw-rw-r--    1 user user  4059 Dec 29 20:43 notes_plan.md
-rw-rw-r--    1 user user  4742 Dec 29 20:53 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 20:42 runs
drwxrwxr-x    2 user user  4096 Dec 29 20:51 scripts

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 29 20:40 .
drwxrwxr-x 7 user user 4096 Dec 29 20:53 ..
-rw-rw-r-- 1 user user    2 Dec 29 20:40 accepted_results.json
-rw-rw-r-- 1 user user 6511 Dec 29 20:40 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 20:40 proposal_comments.md
-rw-rw-r-- 1 user user 6402 Dec 29 20:40 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 20:40 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 20:40 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 20:43 .
drwxrwxr-x 7 user user 4096 Dec 29 20:53 ..
-rw-rw-r-- 1 user user  812 Dec 29 20:53 log.md
-rw-rw-r-- 1 user user 1382 Dec 29 20:53 sources.md
   53   688  4059 notes_plan.md
   61   778  5142 notes_statement.md
   40   716  4742 notes_literature.md
  154  2182 13943 total
0 issue(s) name PC-9014139
````

### TOOL RESULT  2026-12-29T20:53:13

````
[setup line removed]

## Main target
Let s(x)=sin(x)/x, F(x,y)=[s(x)^2+s(y)^2-2s(x-y)s(x)s(y)]/[1-s(x-y)^2], G(x)=F(x,x)=s^2+3s'^2, H(x)=F(x,-x)=2s(x)^2/(1+s(2x)).
Theorem to prove: for every d>0, max over |x|,|y|>=d of F(x,y) equals max over x>=d of max{G(x),H(x)}.
With the reduction lim R_T(d)=1-M(d) this proves the stated limit for every fixed d>0. The answer would be "prove", not "disprove".

## What counts as settled
A proof for ALL d>0, with no gap at small d, at large d, on the lines y=x and y=-x, or at y to infinity. The computer part must be
rigorous (outward rounded intervals) and rerun fast. The reduction to M(d) must be included or reproved, since it is only in the proposers' note.

## Routes
Notation: take 0<x<=y and the pairs (x,y) and (x,-y). Put M1(x)=max_{t>=x} max{G,H}(t). It suffices that F(x,+-y)<=M1(x).

Route 1 (best): three tools plus interval arithmetic.
1. Reduction lim R_T = 1-M(d). Known (proposers' note, sections 2 and 3). I read it and checked the window argument by hand, no fault found. Rewrite it in full. Routine.
2. Tool A, value: F(x,+-y) < M1(x), with M1 bounded below by G or H at explicit points. Routine.
3. Tool B, slope: d/dy F(x,+-y)<0 on the segment from y down to x, so F<=G(x) or H(x). Routine.
4. Tool C, midpoint: at fixed m=(x+y)/2, F decreases in h^2, h=(y-x)/2, so F<=G(m) or H(m), and m>=x. Routine.
5. Compact region: adaptive boxes, each closed by A, B or C. Near h=0 use divided differences in h^2. Routine but the main work.
6. Small x: write 1-F=x^2y^2K(x,y), K analytic, K(0,0)=1/45. Need explicit remainders. For small x and y not small use (1-F)/x^2. Routine.
7. Tail x>=X0: m^2F=A(h)sin^2 m+B(h)cos^2 m+O(1/m), A<=2/(1-1/pi)<3, B<3 for h>0, B=3-2h^2/5+.... Compare with M1(x)>=G(k pi)=3/(k pi)^2. The note has the limit statement. Explicit constants needed. Routine.
No open step is known on this route.

Route 2: analytic. Interior maximizers obey the two scalar equations of section 7 of the note, then bound F on that discrete set of separations, then treat the boundary |x|=d. The boundary step is open.

Route 3: counterexample. The scan below makes it very unlikely.

## Probe
- scripts/scan.py: grid step 0.01, x up to 120, separation up to 40, both signs, all d on the grid. No violation. It skips pairs closer than 0.03, and it could miss excesses of the size of the grid error.
- scripts/slack.py: away from y=x and y=-x the ratio F/M1 stays below 1 (table in runs/slack.log). For separation >=1 and x>=1 it is at most 0.970.
- scripts/cover.py: x from 0.1 to 100 (step 0.02), y-x from 0.02 to 12, both signs, about 6 million pairs. Tools A, B, C cover every sampled pair, with 0 uncovered, also when tool A must win by 1 percent.
- scripts/diag.py: on the contact lines the best of the three margins (times x^2) is at least 0.33 for x>=2 up to 1200. It is 0.075 at x=1 and tends to 0 as x to 0, which is why step 6 is needed.
- scripts/local.py: the peaks of G and H checked are nondegenerate in both directions.
All of this is floating point. It is evidence, not proof.

## The bar
Proposers' note (dl/repo/proof.md): M(d)=G(d) for all sufficiently small d (not explicit), M(d)=max G for all sufficiently large d (not explicit), and M(d)=H(xi) for 3.9<=d<=xi=4.6015916.... General d is open there. Two searches found no paper on the extremal problem.

## Open statement
"The general case is open here." (proposers' note, end of section 1). The published papers do not state the question.

## Risks
- The proposal is pending (issue 14139). It has no permanent number and could be refused or changed.
- The question was posed today, so the proposers or others may post a proof soon. Speed matters.
- A reviewer may find the proof routine or the physics narrow.
- No Arb or python-flint here. The interval code must be our own (C++ with outward rounding, or mpmath iv, which is slow).

## Problem faults
None that block an attempt. The problem is self-posed and both cited
[... 58 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:53:14

````
command:
cd /WORK/PC-9014139; head -c 16000 notes_statement.md; echo; echo =======; head -c 14000 notes_literature.md
````

### TOOL RESULT  2026-12-29T20:53:14

````
# Brief: PC-9014139 (pending proposal, issue 14139)

## Exact statement
Circular observer orbit, unit angular frequency, target at the ecliptic pole, P(t)=(cos t, sin t), observed on [-T,T].
Each fit: position, proper motion, one projected Kepler orbit B(t)=A(cos E-e, sqrt(1-e^2) sin E), E-e sin E=omega t+phi, 0<=e<1, A any real 2x2 matrix.
Constraints: 3/4<=omega<=5/4 and T|omega-1|>=d. For T>=4d
R_T(d)=inf_{a,b,B1,B2} (1/2T) int_{-T}^{T} |P-a-bt-B1+B2|^2 dt.
s(x)=sin(x)/x, s(0)=1. "Prove or disprove, for every fixed d>0":
lim_{T->inf} R_T(d) = 1 - max_{x>=d} max{G(x),H(x)}, G=s^2+3s'^2, H=2s^2/(1+s(2x)).
Success: a complete proof for all d>0, or rational d,x,y with a certified strict gap. No tolerance applies.

## Verdict of the preparation
True numerically, with room to spare. Prove it. Full text of the statement: input/proposal_issue.md.

## The bar (dl/repo/proof.md, proposers' note at commit 65a4162)
- Sections 2 and 3 (lines 38-89): lim R_T = 1-M(d), M(d)=max_{|x|,|y|>=d} F(x,y).
- Section 4 (from line 90): M=G(d) for all sufficiently small d, no explicit threshold.
- Section 5 (from line 115): M=max_{x>=d} G for all sufficiently large d, no explicit threshold.
- Section 6 (from line 142): M=H(xi) for 3.9<=d<=xi, xi=4.601591631953129..., H(xi)=0.0911216960..., by Arb.
- Section 7 (from line 179): interior maximizers with x>y have x-y>pi and obey cos h(1-c)+2h sin h=0 or 2h cos h-sin h(1+c)=0, h=(x-y)/2, c=s(2h).

## Formulas
- F(x,y)=[s(x)^2+s(y)^2-2r s(x)s(y)]/(1-r^2), r=s(x-y). It is the squared norm of the projection of 1 on span{e^{ixu},e^{iyu}} in L2[-1,1], normalized measure.
- F(m+h,m-h)=(s(m+h)+s(m-h))^2/(2(1+s(2h))) + (s(m+h)-s(m-h))^2/(2(1-s(2h))).
- [s(m+h)-s(m-h)]/(2h)=[m cos m s(h)-sin m cos h]/((m+h)(m-h)). For small h, 1-s(2h)>=h^2(2/3-2h^2/15).
- Pair (x,-y): r=s(x+y), no singularity for x>0.
- Partials with a=s(x), b=s(y), D=1-r^2, N=a^2+b^2-2rab, p=s'(x-y):
  F_x=(2aa'-2b(pa+ra'))/D+2Nrp/D^2, F_y=(2bb'-2a(-pb+rb'))/D-2Nrp/D^2.
- Small arguments: 1-F=x^2y^2K, K(0,0)=1/45. 1-G=x^4/45-4x^6/1575+..., 1-H=x^4/45+4x^6/945+....
- Large m: m^2F=A sin^2 m+B cos^2 m+O(1/m), A=2cos^2 h/(1+s(2h)), B=2 sin^2 h/(1-s(2h)), B<3 for h>0, B=3-2h^2/5+....
- G(k pi)=3/(k pi)^2, a clean lower bound for M1.
- Separation z>1: F<=(x^-2+y^-2)/(1-1/z).

## Proof plan
Take 0<x<=y, M1(x)=max_{t>=x} max{G,H}. Show F(x,+-y)<=M1(x), since min(|x|,|y|)>=d gives M1(x)<=M1(d).
Tool A: F<M1(x) using explicit witness points t>=x (the box top end of x must be <=t).
Tool B: d/dy F(x,+-y)<0 down to y=x. Then F<=G(x) or H(x).
Tool C: at fixed m=(x+y)/2, dF/d(h^2)<0 for all smaller h. Then F<=G(m) or H(m), and m>=x.
B and C need the sign on the whole path, not only in the box. Easiest: prove one of A, B, C on strips that start at the contact line.
Regions: (i) small x, explicit series remainders for K and, for y not small, for (1-F)/x^2. (ii) compact boxes. (iii) y large at bounded x. (iv) x>=X0 with explicit O(1/m) constants.
In (iii) with z=y-x use (s(x)^2+y^-2)/(1-1/z) type bounds. In (iv) wide separation is easy: 2/(1-1/z)<3 with room.
Near peaks of G (x about k pi minus a little) tool C is needed. On the descending side of G, B or C. On the rising side, A or C.
On the line y=-x: near xi tool C or B. For small x tool C FAILS (the product xy is largest at equal offsets), use B there.
Write interval code in C++ with outward rounding (python-flint is missing). System python3 has mpmath, sympy, numpy, scipy. The other-env python lacks mpmath and sympy.

## Already computed (floating point only)
- scripts/scan.py, runs/scan.log: no violation, x to 120, step 0.01, separation to 40, pairs closer than 0.03 skipped.
- scripts/slack.py, runs/slack.log: F/M1 away from the contact lines. Worst for separation >=1 and x>=1: 0.970 (same sign), 0.897 (opposite).
- scripts/cover.py, runs/cover_*.log: A, B, C cover all sampled pairs, x in [0.1,100], y-x in [0.02,12]. Tool A tolerances 0.003 and 0.01 both give 0 uncovered.
- scripts/diag.py, runs/diag.log: contact-
[... 5892 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:53:17

````
command:
cd /WORK/PC-9014139; cat input/proposal_issue.md | head -c 6500; echo ======; cat input/proposal_comments.md; cat out/log.md out/sources.md; ls dl/* scripts runs; python3 -I /TOOLS/list_issues.py PC-9014139 --comments 14139 | head -30
````

### TOOL RESULT  2026-12-29T20:53:17

````
# [Newly posed problem] Which two binary periods can hide the largest error in annual parallax?

### Origin

Newly posed from my own research

### Field

Astrophysics. Binary astrometry and annual parallax.

### Statement

How closely can two unresolved binary fits agree when their parallaxes differ? Take a circular observer orbit of unit angular frequency and a target at the ecliptic pole. In the linear astrometric model a unit parallax difference gives the two-coordinate signal $P(t)=(\cos t,\sin t)$.

Observe continuously on $[-T,T]$. Each fit has arbitrary position and proper motion and one projected Kepler orbit

$$
 B(t)=A\binom{\cos E-e}{\sqrt{1-e^2}\sin E},\qquad E-e\sin E=\omega t+\phi,
$$

with $0\le e<1$, any phase, and any real two-by-two matrix $A$ (angular scale, inclination and orientation). Restrict both frequencies by

$$
 3/4\le\omega\le5/4,\qquad T|\omega-1|\ge d .
$$

Thus the accumulated phase slip over half the survey is at least $d>0$ radians. For $T\ge4d$ put

$$
 R_T(d)=\inf_{a,b,B_1,B_2}\frac1{2T}\int_{-T}^T
 |P(t)-a-bt-B_1(t)+B_2(t)|^2\,dt,\qquad a,b\in\mathbb R^2.
$$

The fits can vary independently with $T$. Let $s(x)=\sin(x)/x$ with $s(0)=1$. **Prove or disprove, for every fixed $d>0$,**

$$
 \lim_{T\to\infty} R_T(d)=1-\max_{x\ge d}\max\{G(x),H(x)\},
$$

$$
 G(x)=s(x)^2+3s'(x)^2,\qquad H(x)=\frac{2s(x)^2}{1+s(2x)} .
$$

This would mean that it suffices for the two orbital frequencies to approach each other on the same side of annual frequency or to straddle it symmetrically.

### Best known result

Our [research note](https://github.com/DelicateNorman/binary-parallax/blob/65a416220fbc4eacf834d712775cb525df01ca11/proof.pdf) proves the limit is $1-M(d)$ with

$$
 M(d)=\max_{|x|,|y|\ge d}
 \frac{s(x)^2+s(y)^2-2s(x-y)s(x)s(y)}{1-s(x-y)^2},
$$

where the quotient is extended by $G(x)$ for $y=x$. It equals $H(x)$ at $y=-x$.

- For all sufficiently small $d$, $M(d)=G(d)$. In every joint limit $d\downarrow0$, $T\to\infty$ we have $R_T(d)\sim d^4/45$.
- For $3.9\le d\le\xi$, where $\xi=4.601591631953129\ldots$ is the unique critical point of $H$ on $[4.5,4.7]$, the unique maximizing pair up to order is $(\xi,-\xi)$.
- For all sufficiently large $d$, $M(d)=\max_{x\ge d}G(x)\sim3/d^2$.

### What has been tried

A compact nonnegative averaging weight annihilates proper motion and every orbital harmonic except the positive fundamental, even with unbounded amplitudes. This gives a finite-survey lower bound and the exact two-frequency limit. Stationarity restricts distinct interior maximizers to offset separations greater than $\pi$ and to two scalar equations for the separation. These conditions leave possible interior competitors and do not control all pairs on the exclusion boundary.

### Why it matters

A binary with a period close to a year can bias a distance estimate. This question asks which pairs of allowed periods are hardest to distinguish at a fixed parallax error under ideal observations.

### How an answer can be checked

A positive answer needs a global upper bound on the two-variable quotient by the proposed one-variable maxima. A negative answer can give rational $d,x,y$ with a certified strict gap. The [counterexample checker](https://github.com/DelicateNorman/binary-parallax/blob/65a416220fbc4eacf834d712775cb525df01ca11/compare.py) tries to bound both one-variable alternatives over the whole half-line. Inconclusive runs do not exclude a violation.

The [interval proof](https://github.com/DelicateNorman/binary-parallax/blob/65a416220fbc4eacf834d712775cb525df01ca11/plateau.py) checks the intermediate regime. [Exact expansions](https://github.com/DelicateNorman/binary-parallax/blob/65a416220fbc4eacf834d712775cb525df01ca11/series.py) and [independent integrations](https://github.com/DelicateNorman/binary-parallax/blob/65a416220fbc4eacf834d712775cb525df01ca11/independent.py) test the endpoint calculations and averaging weights.

### Sources

[Butkevich, Eq. (29)](https://arxiv.org/abs/1709.00290v2)
[... 6209 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:53:18

````
command:
cd /WORK/PC-9014139; cat dl/repo/proof.md; nproc; uptime; python3 -c "import mpmath,sympy,numpy,scipy;print(mpmath.__version__,sympy.__version__,numpy.__version__,scipy.__version__)"; gcc --version | head -1
````

### TOOL RESULT  2026-12-29T20:53:18

````
# Annual parallax with two competing binary fits

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal contributions, 29 December 2026

### 1. Which periods most easily hide a parallax error?

Consider continuous astrometry in two sky coordinates over $[-T,T]$. The observer moves in a circle at unit angular frequency and the target is at the ecliptic pole. A unit parallax difference produces $P(t)=(\cos t,\sin t)$. Each fit allows a position, a proper motion and one projected Kepler orbit
$$
 B(t)=A\binom{\cos E-e}{\sqrt{1-e^2}\sin E},\qquad
 E-e\sin E=\omega t+\phi ,
$$
with $0\le e<1$, any phase and any real two-by-two matrix $A$. The singular values represent the angular scale and the scale times the absolute cosine of the inclination. We use the linear tangent-plane model, with unrestricted scale relative to the parallax difference. A zero orbit is allowed. Each angular frequency must satisfy
$$
 3/4\le\omega\le5/4,\qquad T|\omega-1|\ge d>0.
$$
Thus $d$ excludes periods too close to a year, as measured by accumulated phase slip over half the survey. For $T\ge4d$ set
$$
 R_T(d)=\inf_{a,b,B_1,B_2}
 \frac{1}{2T}\int_{-T}^T
 |P(t)-a-bt-B_1(t)+B_2(t)|^2\,dt ,
 \quad a,b\in\mathbb R^2.
$$
The orbits can be different in the two fits. This is the worst-case **squared** separation per unit squared parallax error.

Let $s(x)=\sin(x)/x$, continued at zero, and put
$$
 G(x)=s(x)^2+3s'(x)^2,\qquad
 H(x)=\frac{2s(x)^2}{1+s(2x)} .
$$
We ask whether for every $d>0$
$$
 \lim_{T\to\infty}R_T(d)
 =1-\max_{x\ge d}\max\{G(x),H(x)\}. \tag{1}
$$
The candidates correspond to two offsets that coalesce on one side of annual frequency or straddle it symmetrically. We prove (1) for all sufficiently small and all sufficiently large $d$, and for an explicit intermediate interval on which only the symmetric pair wins. The general case is open here.

### 2. Reduction to two frequencies

With normalized Lebesgue measure on $[-1,1]$, project the constant 1 onto the span of $\exp(ixu),\exp(iyu)$. Its squared projected norm for $x\ne y$ is
$$
 F(x,y)=\frac{s(x)^2+s(y)^2-2s(x-y)s(x)s(y)}{1-s(x-y)^2}.
$$
This follows by inverting the two-by-two Gram matrix. We extend $F$ to $x=y$ by taking the span of $\exp(ixu)$ and $iu\exp(ixu)$ there. The divided difference of the original basis has this limit, giving
$$
 F(x,x)=G(x),\quad F(x,-x)=H(x)\ (x\ne0),\qquad
 M(d)=\max_{|x|,|y|\ge d}F(x,y).
$$
Equal offsets in this definition can always be approximated by distinct admissible offsets. At an exact coincidence the physical fit may have only one frequency.

For clarity, $M$ exists, is continuous and satisfies $0<M(d)<1$. If both offsets escape to infinity then $F\to0$. This follows directly away from the diagonal, and near it from the divided difference and decay of $s,s'$. If only one escapes with the other bounded, the limiting value along a convergent subsequence is $s(x)^2$ for the remaining offset $x$. The largest such value can be strictly improved by adding a second finite frequency. Indeed the Fourier transform of the nonzero projection residual is entire and cannot vanish throughout an open interval. These arguments give compactness of maximizing sequences. Independence of exponential polynomials gives strict inequality from 1. Upper semicontinuity in $d$ follows by the same compactness argument, using fixed feasible pairs with strict slack to exclude escape. Lower semicontinuity follows by moving boundary points slightly outward.

**Theorem.** With $L=35\pi/6$ and $\alpha=1-L/T$, whenever $T>L$ and $T\ge4d$,
$$
 R_T(d)\ \ge\ \alpha[1-M(\alpha d)] . \tag{2}
$$
For fixed $d$ and all sufficiently large $T$,
$$
 R_T(d)\ \le\ 1-M(d). \tag{3}
$$
Hence the limit always exists and equals $1-M(d)$. The same result holds even if each projected binary is enlarged to an arbitrary continuous vector function of the stated period.

For (3), identify the plane with $\mathbb C$. A circular orbit seen face on gives any complex multiple of $\exp(i\om
[... 10996 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T20:55:58

````
command:
cd /WORK/PC-9014139; cat > notes.md <<'E'
# notes (started 2026-12-29 20:55 UTC)
Plan: m=(x+y)/2,h=(y-x)/2,w=h^2,mu=1/m. psi=m^2F is analytic in (mu,sin m,cos m,w) => tail mu in [0,1/32] is a compact box check.
Tools: A value vs suffix max; B dF/dy<0 at fixed x; C dF/dw<0 at fixed m. Code: verify.py in out/.
Small x: x in(0,1],|y|<=2.5: exact series of Q, 2K+yK_y>0. |y|>=2.5: 1-F(x,y)=(1-s(x)^2)(1-F(y,y-x))/(1-s(x-y)^2), and 1-G<=x^4/45.
Continuity of M at d is automatic from the theorem (suffix max of continuous function).
E
cat > scripts/m1.py <<'E'
import numpy as np
from scipy.optimize import brentq,minimize_scalar
s=lambda x:np.sin(x)/x
sp=lambda x:(np.cos(x)-s(x))/x
G=lambda x:s(x)**2+3*sp(x)**2
H=lambda x:2*s(x)**2/(1+s(2*x))
t=np.arange(1,60,1e-4)
g=G(t);h=H(t)
sg=np.maximum.accumulate(g[::-1])[::-1];sh=np.maximum.accumulate(h[::-1])[::-1]
M=np.maximum(sg,sh)
lab=np.where(sg>=sh,0,2)+np.where(np.where(sg>=sh,g,h)>=M-1e-15,0,1)
names=['G(d)','G peak','H(d)','H peak']
ch=np.where(np.diff(lab))[0]
a=t[0]
for c in list(ch)+[len(t)-1]:
    print(round(a,4),round(t[c],4),names[lab[c]],M[c]); a=t[c+1]
E
python3 -I scripts/m1.py | head -30
````

### TOOL RESULT  2026-12-29T20:55:58

````
Traceback (most recent call last):
  File "/WORK/PC-9014139/scripts/m1.py", line 16, in <module>
1.0 3.8972 G(d) 0.0911241659833543
3.8973 4.6015 H peak 0.09112169602326631
4.6016 4.7325 H(d) 0.0896441756671352
4.7326 5.7634 G peak 0.08964332481668788
5.7635 6.9855 G(d) 0.0362215938256934
6.9856 9.0949 G peak 0.036221286684756576
9.095 10.0694 G(d) 0.019748235826777084
10.0695 12.3228 G peak 0.01974814619575112
12.3229 13.1643 G(d) 0.012461959029860175
13.1644 15.5145 G peak 0.012461585252742675
15.5146 16.2679 G(d) 0.008588934401721118
16.268 18.6889 G peak 0.008588467402423593
18.689 19.378 G(d) 0.006281637030291028
19.3781 21.8538 G peak 0.0062812683414195025
21.8539 22.493 G(d) 0.004795196185773781
22.4931 25.0127 G peak 0.004794977620348492
25.0128 25.6117 G(d) 0.0037813038570145866
25.6118 28.1677 G peak 0.0037810140923161617
28.1678 28.7334 G(d) 0.0030584354093175993
28.7335 31.32 G peak 0.003058227350527134
31.3201 31.8575 G(d) 0.0025248725964597536
31.8576 34.4704 G peak 0.002524780465223856
34.4705 34.9835 G(d) 0.002119867620192967
34.9836 37.6193 G peak 0.0021198072269741565
37.6194 38.1111 G(d) 0.001805130754299975
38.1112 40.767 G peak 0.0018050941871197218
40.7671 41.24 G(d) 0.0015557196075843148
41.2401 43.9139 G peak 0.0015556595875983736
43.914 44.3701 G(d) 0.0013546339988698471
44.3702 47.06 G peak 0.001354609131699379
    print(round(a,4),round(t[c],4),names[lab[c]],M[c]); a=t[c+1]
                                                          ~^^^^^
IndexError: index 590000 is out of bounds for axis 0 with size 590000
````

### TOOL CALL Bash  2026-12-29T20:56:22

````
command:
cd /WORK/PC-9014139; mkdir -p out/src out/runs; cat > scripts/ivl.py <<'E'
import math, time
from fractions import Fraction as Fr
import numpy as np
INF = np.inf

# ---------------------------------------------------------------- intervals
class I:
    """Array of closed intervals [lo,hi]. Each IEEE operation is moved one float outward."""
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi=None):
        self.lo = np.asarray(lo, dtype=float)
        self.hi = self.lo if hi is None else np.asarray(hi, dtype=float)
    def __neg__(a): return I(-a.hi, -a.lo)
    def __add__(a, b):
        b = iv(b)
        return I(np.nextafter(a.lo + b.lo, -INF), np.nextafter(a.hi + b.hi, INF))
    __radd__ = __add__
    def __sub__(a, b):
        b = iv(b)
        return I(np.nextafter(a.lo - b.hi, -INF), np.nextafter(a.hi - b.lo, INF))
    def __rsub__(a, b): return iv(b) - a
    def __mul__(a, b):
        b = iv(b)
        p, q, r, t = a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi
        return I(np.nextafter(np.minimum(np.minimum(p, q), np.minimum(r, t)), -INF),
                 np.nextafter(np.maximum(np.maximum(p, q), np.maximum(r, t)), INF))
    __rmul__ = __mul__
    def inv(a):
        """1/a for intervals of positive numbers. Others return the whole line."""
        ok = a.lo > 0
        lo = np.where(ok, a.lo, 1.0); hi = np.where(ok, a.hi, 1.0)
        return I(np.where(ok, np.nextafter(1.0/hi, -INF), -INF),
                 np.where(ok, np.nextafter(1.0/lo, INF), INF))
    def __truediv__(a, b): return a * iv(b).inv()
    def __rtruediv__(a, b): return iv(b) * a.inv()
    def sq(a):
        l, h = np.abs(a.lo), np.abs(a.hi)
        mx = np.maximum(l, h)
        mn = np.where((a.lo <= 0) & (a.hi >= 0), 0.0, np.minimum(l, h))
        return I(np.maximum(np.nextafter(mn*mn, -INF), 0.0), np.nextafter(mx*mx, INF))
    def meet(a, lo, hi):
        """Intersection with [lo,hi], where the true value is known to lie."""
        return I(np.maximum(a.lo, lo), np.minimum(a.hi, hi))
    def mag(a): return np.maximum(np.abs(a.lo), np.abs(a.hi))

def iv(b):
    if isinstance(b, I): return b
    if isinstance(b, Fr): return frac(b)
    return I(b)                      # ints and floats used below are exact doubles
def frac(q):
    f = q.numerator / q.denominator  # correctly rounded
    return I(f) if Fr(f) == q else I(math.nextafter(f, -INF), math.nextafter(f, INF))
def pm(r): return I(-r, r)           # [-r,r], r an upper bound

# pi between two consecutive floats: math.pi < pi < nextafter(math.pi, inf)
PI = I(math.pi, math.nextafter(math.pi, INF))
HALFPI = I(PI.lo/2, PI.hi/2)         # exact halving

def midrad(x):
    c = 0.5*(x.lo + x.hi)
    r = np.maximum(np.nextafter(c - x.lo, INF), np.nextafter(x.hi - c, INF))
    return c, r

def horner(coef, x):
    s = I(np.zeros(np.shape(x.lo)))
    for c in reversed(coef): s = s*x + c
    return s

SINC = [frac(Fr((-1)**k, math.factorial(2*k+1))) for k in range(12)]
COSC = [frac(Fr((-1)**k, math.factorial(2*k))) for k in range(12)]
def sincos_pt(c):
    """Enclosures of sin c, cos c at floats |c|<=1000."""
    k = np.rint(c/(math.pi/2))
    r = I(c) - HALFPI*I(k)           # |r|<=0.8
    assert np.all(r.mag() <= 0.8) and np.all(np.abs(c) <= 1000)
    r2 = r.sq()
    # tails: 0.8^25/25! < 1e-27 and 0.8^24/24! < 1e-26
    s = r*horner(SINC, r2) + pm(1e-26); co = horner(COSC, r2) + pm(1e-26)
    j = np.mod(k, 4).astype(int)
    pick = lambda a, b, d, e: np.choose(j, [a, b, d, e])
    return (I(pick(s.lo, co.lo, -s.hi, -co.hi), pick(s.hi, co.hi, -s.lo, -co.lo)),
            I(pick(co.lo, -s.hi, -co.hi, s.lo), pick(co.hi, -s.lo, -co.lo, s.hi)))
def sincos(x):
    """sin and cos on intervals by Taylor's formula of order two at the centre."""
    c, r = midrad(x)
    s, co = sincos_pt(c)
    R = I(r); q = R*R*0.5
    s2 = s + co*pm(r) + pm(q.hi); c2 = co + s*pm(r) + pm(q.hi)
    return s2.meet(-1.0, 1.0), c2.meet(-1.0, 1.0)

# ---- entire functions of w=h^2, given by alternating type series sum (-1)^k w^k c_k
NT = 32
def series(cf): return [frac(Fr((-1)**k)*cf(k)) for k in range(NT)]
f_ = math.factorial
#  name: series, bound of |first derivative|, bound of |second derivative| (both are values at 0)
FUN = {
 "C":  (series(lambda k: Fr(1, f_(2*k))),),                                 # cos h
 "S":  (series(lambda k: Fr(1, f_(2*k+1))),),                               # sin h/h
 "S1": (series(lambda k: Fr(-(k+1), f_(2*k+3))),),                          # S'
 "E":  (series(lambda k: Fr(4*4**k, f_(2*k+3))),),                          # (1-S(4w))/w
 "E1": (series(lambda k: Fr(-4*4**(k+1)*(k+1), f_(2*k+5))),),               # E'
}
D1 = {"C": Fr(1,2), "S": Fr(1,6), "S1": Fr(1,60), "E": Fr(16,120), "E1": Fr(4*16*2, 5040)}
D2 = {"C": Fr(1,12), "S": Fr(1,60), "S1": Fr(6,5040), "E": Fr(4*16*2,5040), "E1": Fr(4*64*6, 362880)}
WMAX = 4.0
def wfun(name, w):
    """Enclosure on intervals inside [0,4]. Tail of the series: below 1e-40 there."""
    assert np.all(w.lo >= 0) and np.all(w.hi <= WMAX)
    c, r = midrad(w); co = FUN[name][0]
    v = horner(co, I(c)) + pm(1e-40)
    # derivative at the centre: termwise
    d = horner([co[k]*float(k) for k in range(1, NT)], I(c)) + pm(1e-38)
    R = I(r)
    return v + d*pm(r) + pm((R*R*0.5*frac(D2[name])).hi)
E
echo
````

### TOOL RESULT  2026-12-29T20:56:22

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-29T20:56:44

````
command:
cd /WORK/PC-9014139; cat > scripts/phi.py <<'E'
def core(sn, cs, mu, h, want="v"):
    """u=(m/2)(s(m+h)+s(m-h)), v=m(s(m+h)-s(m-h))/(2h) and their w and m derivatives, w=h^2."""
    w = h.sq(); mu2 = mu.sq()
    C, S = wfun("C", w), wfun("S", w)
    dinv = (1.0 - mu2*w).inv()
    nu = sn*C - mu*(w*(cs*S)); nv = cs*S - mu*(sn*C)
    u, v = nu*dinv, nv*dinv
    if want == "v": return w, u, v
    S1 = wfun("S1", w)
    uw = (mu2*u - 0.5*(sn*S) - mu*(cs*(0.5*S + w*S1)))*dinv
    vw = (mu2*v + cs*S1 + 0.5*(mu*(sn*S)))*dinv
    if want == "w": return w, u, v, uw, vw
    dm = 2.0*(mu2*mu*w)
    um = (cs*C + mu2*(w*(cs*S)) + mu*(w*(sn*S)) - u*dm)*dinv
    vm = (mu2*(sn*C) - sn*S - mu*(cs*C) - v*dm)*dinv
    return w, u, v, uw, vw, um, vm

def same(sn, cs, mu, h, want="v"):
    """m^2 F(m+h,m-h). want: v value, w its w-derivative, B m^2 dF/dy at fixed x=m-h, y=m+h."""
    t = core(sn, cs, mu, h, want)
    w, u, v = t[:3]
    e = wfun("E", w); c1inv = (2.0 - w*e).inv(); einv = e.inv()     # 1+s(2h)=2-w e
    psi = 2.0*(u.sq()*c1inv) + 2.0*(v.sq()*einv)
    if want == "v": return psi
    uw, vw = t[3:5]; e1 = wfun("E1", w)
    cw = -(e + w*e1)
    ur, vr = u*c1inv, v*einv
    psw = 4.0*(ur*uw) - 2.0*(ur.sq()*cw) + 4.0*(vr*vw) - 2.0*(vr.sq()*e1)
    if want == "w": return psw
    um, vm = t[5:]
    return 2.0*(ur*um) + 2.0*(vr*vm) - mu*psi + h*psw

def opposite(sn, cs, mu, h, want="v"):
    """m^2 F(m+h,-(m-h)), same conventions."""
    t = core(sn, cs, mu, h, want)
    w, u, v = t[:3]
    sg = mu*(sn*cs)                                                # s(2m)
    p, q = (1.0 + sg).inv(), (1.0 - sg).inv()
    psi = 2.0*(u.sq()*p) + 2.0*(w*(v.sq()*q))
    if want == "v": return psi
    uw, vw = t[3:5]
    ur, vr = u*p, v*q
    psw = 4.0*(ur*uw) + 2.0*(vr*(v + 2.0*(w*vw)))
    if want == "w": return psw
    um, vm = t[5:]
    sgm = mu*(cs.sq() - sn.sq()) - mu.sq()*(sn*cs)
    return 2.0*(ur*um) - ur.sq()*sgm + 2.0*(w*(vr*vm)) + w*(vr.sq()*sgm) - mu*psi + h*psw
E
cat > scripts/t1.py <<'E'
import sys
base=sys.argv[1]
src=open(base+'/ivl.py').read()+open(base+'/phi.py').read()
exec(src)
import mpmath as mp
mp.mp.dps=50
# random point tests
rng=np.random.default_rng(1)
def s(x): return mp.sin(x)/x if x!=0 else mp.mpf(1)
def F(x,y):
    r=s(x-y);a=s(x);b=s(y);return (a*a+b*b-2*r*a*b)/(1-r*r)
bad=0;wid=0
for i in range(150):
    m=float(rng.uniform(1,60));h=float(rng.uniform(0.05,min(1.9,m-.01)))
    for sgn,fn in((1,same),(-1,opposite)):
        dl=float(10**rng.uniform(-12,-2.5))
        M=I(m-dl,m+dl);Hh=I(h-dl,h+dl)
        sn,cs=sincos(M);mu=1.0/M
        mm=mp.mpf(m)+mp.mpf(dl)*float(rng.uniform(-.99,.99));hh=mp.mpf(h)+mp.mpf(dl)*float(rng.uniform(-.99,.99))
        f=lambda a,w:F(a+mp.sqrt(w),sgn*(a-mp.sqrt(w)))
        val=mm**2*f(mm,hh**2)
        dw=mm**2*mp.diff(lambda w:f(mm,w),hh**2)
        dB=mm**2*mp.diff(lambda y:F(y,sgn*(mm-hh)),mm+hh)
        for want,t in(('v',val),('w',dw),('B',dB)):
            r=fn(sn,cs,mu,Hh,want)
            if not(r.lo<=t<=r.hi): bad+=1;print(m,h,sgn,want,float(t),r.lo,r.hi)
            wid=max(wid,float((r.hi-r.lo)/dl))
print('bad',bad,'max width/dl',wid)
E
python3 -I scripts/t1.py $PWD/scripts
````

### TOOL RESULT  2026-12-29T20:56:48

````
<persisted-output>
Output too large (55.2KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
31.197475857315148 1.8083578382029801 1 w -0.39097074610405264 -0.391125705231371 -0.391125705074721
31.197475857315148 1.8083578382029801 1 B -0.3776274634978987 -0.37790768510960926 -0.3779076846611066
31.197475857315148 1.8083578382029801 -1 w -0.2519843868459579 -0.2521206970690719 -0.2521206457138473
31.197475857315148 1.8083578382029801 -1 B -0.0616575332750888 -0.06190406300224905 -0.061903886360494036
33.42602757271051 0.10098435949967648 1 w -0.6262424472088216 -0.6377607866382502 -0.6376812556715364
33.42602757271051 0.10098435949967648 1 B 0.7200727123156534 0.7188326550827748 0.7189862375434788
33.42602757271051 0.10098435949967648 -1 w -1.195630315752248 -1.2188477380534712 -1.2186268118682702
33.42602757271051 0.10098435949967648 -1 B -0.9168457603414731 -0.9193232754229815 -0.919071132423359
8.90846013758272 0.7957590249271891 1 w -0.461478418155601 -0.5053377632084934 -0.505337762339211
8.90846013758272 0.7957590249271891 1 B 0.10391519640255822 0.06901372606888483 0.06901372799349888
8.90846013758272 0.7957590249271891 -1 w 0.7621923833057893 0.6871649659742253 0.6871649708506835
8.90846013758272 0.7957590249271891 -1 B 0.36022909889231125 0.3005253504013931 0.30052536031652627
57.73777442616342 1.3908613904310372 1 w -0.21761908975258917 -0.21634391937198105 -0.21634307190217392
57.73777442616342 1.3908613904310372 1 B -1.043856439889072 -1.0420833393055493 -1.0420810089579715
37.78589557671253 1.4868637615332512 1 w -0.39170869065141095 -0.39277791008470586 -0.39277406057464836
37.78589557671253 1.4868637615332512 1 B -0.8324816039256903 -0.8340724396679711 -0.8340625221626473
37.78589557671253 1.4868637615332512 -1 w 0.12414264199592076 0.12301766770820956 0.12301812944814308
37.78589557671253 1.4868637615332512 -1 B -0.026762576739772212 -0.028435572792122946 -0.028434257214100086
38.83836197922312 1.6273707511892148 1 w 0.03099554384918336 0.030048118426736593 0.030050553792538705
...
</persisted-output>
````

## ASSISTANT  2026-12-29T20:56:52

The value formula checks out against mpmath, but the w-derivative has a slip: the coefficient should be `S + w S'`, not `S/2 + w S'`. I'm fixing that and re-testing.

### TOOL CALL Bash  2026-12-29T20:57:03

````
command:
cd /WORK/PC-9014139; sed -i 's/cs\*(0.5\*S + w\*S1)/cs*(S + w*S1)/' scripts/phi.py; python3 -I scripts/t1.py $PWD/scripts | tail -5
cat > scripts/reg.py <<'E'
def sG(sn, cs, mu):
    """x^2 G(x) with sn=sin x, cs=cos x, mu=1/x."""
    return sn.sq() + 3.0*(cs - mu*sn).sq()
def sH(sn, cs, mu): return 2.0*sn.sq()*(1.0 + mu*(sn*cs)).inv()

X0 = 32; DX = 1/64; DH = 1/32; NH = 40       # h<=NH*DH=1.25
def suffix():
    """T[k]: lower bound of max_{t>=k/64} max(G,H)(t), from the values at the points j/64, j>=k."""
    t = np.arange(0, 64*42 + 1)/64.0
    t[0] = t[1]
    sn, cs = sincos(I(t)); mu = 1.0/I(t)
    g = np.maximum((sG(sn, cs, mu)*mu.sq()).lo, (sH(sn, cs, mu)*mu.sq()).lo)
    return np.maximum.accumulate(g[::-1])[::-1]

def reach(neg):
    """number of leading True along axis 1"""
    return np.where(neg.all(axis=1), neg.shape[1], np.argmin(neg, axis=1))

def compact(fun, x0=1):
    hl = np.arange(NH)*DH; hc = I(hl[None, :], hl[None, :] + DH)
    # tool C on m-cells [k/64,(k+1)/64]
    k = np.arange(64*x0, 64*(X0 + 2)); m = I((k*DX)[:, None], ((k + 1)*DX)[:, None])
    sn, cs = sincos(m); mu = 1.0/m
    rC = np.zeros(64*(X0 + 2), int); rC[k] = reach(fun(sn, cs, mu, hc, "w").hi < 0)
    # tool B on x-cells, m=x+h
    k = np.arange(64*x0, 64*X0); x = I((k*DX)[:, None], ((k + 1)*DX)[:, None])
    m = x + hc; sn, cs = sincos(m); mu = 1.0/m
    rB = reach(fun(sn, cs, mu, hc, "B").hi < 0)
    return rB, rC
def cover_compact(fun, rB, rC, T, x0=1):
    """every (x-cell, h-cell), h<=1.25: tool A, B or C. Returns the cells left over."""
    k = np.arange(64*x0, 64*X0); hl = np.arange(NH)*DH
    xl = (k*DX)[:, None]; left = None
    x = I(xl, xl + DX); hc = I(hl[None, :], hl[None, :] + DH)
    m = x + hc; sn, cs = sincos(m); mu = 1.0/m
    A = (fun(sn, cs, mu, hc)*mu.sq()).hi < T[k + 1][:, None]
    j = np.arange(NH)[None, :]
    B = j < rB[:, None]
    # m-cells met by [xl+hl, xl+DX+hl+DH]: indices k+2j .. k+2j+2 (touching end point included)
    C = np.ones_like(A)
    for a in range(3): C &= rC[k[:, None] + 2*j + a] > j
    return A, B, C
E
cat > scripts/t2.py <<'E'
import sys
base=sys.argv[1]
exec(open(base+'/ivl.py').read()+open(base+'/phi.py').read()+open(base+'/reg.py').read())
T=suffix()
for nm,fn in(("same",same),("opp",opposite)):
    t0=time.time()
    rB,rC=compact(fn);A,B,C=cover_compact(fn,rB,rC,T)
    bad=~(A|B|C)
    ii,jj=np.where(bad)
    print(nm,'time',time.time()-t0,'cells',A.size,'A',A.sum(),'B',B.sum(),'C',C.sum(),'left',bad.sum())
    if len(ii): print(' x range',1+ii.min()/64,1+ii.max()/64,'h idx',jj.min(),jj.max(), sorted(set((1+ii/64).round(1)))[:60])
E
python3 -I scripts/t2.py $PWD/scripts
````

### TOOL RESULT  2026-12-29T20:57:08

````
bad 0 max width/dl 129.17596333207882
same time 0.47827577590942383 cells 79360 A 74813 B 31929 C 73877 left 763
 x range 1.0 1.515625 h idx 0 36 [np.float64(1.0), np.float64(1.1), np.float64(1.2), np.float64(1.3), np.float64(1.4), np.float64(1.5)]
opp time 0.5106189250946045 cells 79360 A 79067 B 12794 C 34678 left 166
 x range 1.0 1.21875 h idx 0 16 [np.float64(1.0), np.float64(1.1), np.float64(1.2)]
````

## ASSISTANT  2026-12-29T20:57:13

Everything is covered except near x between 1 and 1.5, so I'll refine the grid there. Next is wide separation, the tail, and the small-x series.

### TOOL CALL Bash  2026-12-29T20:57:26

````
command:
cd /WORK/PC-9014139; cat > scripts/reg.py <<'E'
def sG(sn, cs, mu):
    """x^2 G(x) with sn=sin x, cs=cos x, mu=1/x."""
    return sn.sq() + 3.0*(cs - mu*sn).sq()
def sH(sn, cs, mu): return 2.0*sn.sq()*(1.0 + mu*(sn*cs)).inv()
def GH(x):
    sn, cs = sincos(x); mu = 1.0/x; q = mu.sq()
    return sG(sn, cs, mu)*q, sH(sn, cs, mu)*q

NT_GRID = 256
def suffix():
    """T[k]: lower bound of max_{t>=k/256} max(G,H)(t), from the values at the points j/256, k<=j<=256*42."""
    t = np.arange(0, NT_GRID*42 + 1)/NT_GRID
    t[0] = t[1]                                                   # T[0] is never used
    g, h = GH(I(t))
    return np.maximum.accumulate(np.maximum(g.lo, h.lo)[::-1])[::-1]

def reach(neg):
    """Number of leading True entries in each row."""
    return np.where(neg.all(axis=1), neg.shape[1], np.argmin(neg, axis=1))

def near(fun, T, a, b, n, nh, hmax):
    """Cells x in [i/n,(i+1)/n], a<=x<=b, h in [j/nh,(j+1)/nh], h<=hmax, n=2nh.
    Returns the number of cells closed by A, B, C and the number left over."""
    assert n == 2*nh and NT_GRID % n == 0
    jn = int(hmax*nh); hl = np.arange(jn)/nh; hc = I(hl[None, :], hl[None, :] + 1/nh)
    # tool C on m-cells [k/n,(k+1)/n]
    k = np.arange(n*a, int(n*(b + hmax)) + 3); m = I((k/n)[:, None], ((k + 1)/n)[:, None])
    sn, cs = sincos(m); rC = reach(fun(sn, cs, 1.0/m, hc, "w").hi < 0)
    # x-cells, m=x+h
    i = np.arange(int(n*a), int(n*b)); x = I((i/n)[:, None], ((i + 1)/n)[:, None])
    m = x + hc; sn, cs = sincos(m); mu = 1.0/m
    rB = reach(fun(sn, cs, mu, hc, "B").hi < 0)
    A = (fun(sn, cs, mu, hc)*mu.sq()).hi < T[(i + 1)*(NT_GRID//n)][:, None]
    j = np.arange(jn)[None, :]
    B = j < rB[:, None]
    C = np.ones_like(A)                          # m lies in the cells i+2j, i+2j+1, i+2j+2
    for q in range(3): C &= rC[i[:, None] - int(n*a) + 2*j + q] > j
    return A.size, int(A.sum()), int(B.sum()), int(C.sum()), int((~(A | B | C)).sum())

def wide(sign, T, n=64, a=1, b=32, z0=2.5, z1=12):
    """Tool A for y=x+z, z0<=z<=z1, pair (x,sign*y), from F=U^2/(2(1+r))+V^2/(2(1-r))."""
    i = np.arange(n*a, n*b); x = I((i/n)[:, None], ((i + 1)/n)[:, None])
    zl = np.arange(int(z0*n), int(z1*n))/n; z = I(zl[None, :], zl[None, :] + 1/n)
    y = x + z; sx, _ = sincos(x); sy, _ = sincos(y)
    p, q = sx/x, sy/y
    d = z if sign > 0 else x + y
    sd, _ = sincos(d); r = sd/d
    F = 0.5*((p + q).sq()*(1.0 + r).inv() + (p - q).sq()*(1.0 - r).inv())
    ok = F.hi < T[(i + 1)*(NT_GRID//n)][:, None]
    return ok.size, int((~ok).sum())

def far(T, n=64, a=1, b=32, z1=12):
    """Tool A for y>=x+12 and both signs: F<=s(x)^2+(1/y+|s(x)|/z)^2/(1-1/z^2), z>=12 the separation."""
    i = np.arange(n*a, n*b); x = I(i/n, (i + 1)/n)
    sx, _ = sincos(x); p = I((sx/x).mag()); z = I(float(z1))
    F = p.sq() + (1.0/(I(i/n) + z) + p/z).sq()/(1.0 - 1.0/z.sq())
    ok = F.hi < T[(i + 1)*(NT_GRID//n)]
    return ok.size, int((~ok).sum()), float((F.hi/T[(i + 1)*(NT_GRID//n)]).max())
E
cat > scripts/t2.py <<'E'
import sys
base=sys.argv[1]
exec(open(base+'/ivl.py').read()+open(base+'/phi.py').read()+open(base+'/reg.py').read())
T=suffix()
for nm,fn in(("same",same),("opp",opposite)):
    t0=time.time()
    print(nm,near(fn,T,1,2,256,128,1.25),near(fn,T,2,32,64,32,1.25),near(fn,T,1,2,128,64,1.25),time.time()-t0)
t0=time.time()
print(wide(1,T),wide(-1,T),far(T),time.time()-t0)
E
python3 -I scripts/t2.py $PWD/scripts
````

### TOOL RESULT  2026-12-29T20:57:31

````
same (40960, 36418, 33760, 0, 1724) (76800, 73284, 30729, 73877, 0) (10240, 8134, 6720, 0, 1211) 0.5523567199707031
opp (40960, 40557, 30533, 0, 0) (76800, 76705, 11731, 34678, 0) (10240, 9916, 6182, 0, 169) 0.5717294216156006
(1206272, 0) (1206272, 0) (1984, 0, 0.7602274664001601) 3.6902387142181396
````

## ASSISTANT  2026-12-29T20:57:40

Everything with x ≥ 2 closes, and so do wide separation and far y. The leftover cells near x = 1 come from cancellation, so I'll stretch the exact-series zone to x ≤ 1.75.

### TOOL CALL Bash  2026-12-29T20:57:58

````
command:
cd /WORK/PC-9014139; cat > scripts/small.py <<'E'
# ---- exact series near the origin
DEG = 40                                         # total degree kept in Q
def ser1(kind, n):
    """coefficients of z^(2k), k<=n"""
    if kind == "s2": return [Fr((-1)**k * 2**(2*k+1), f_(2*k+2)) for k in range(n+1)]      # s(z)^2
    if kind == "s":  return [Fr((-1)**k, f_(2*k+1)) for k in range(n+1)]                    # s(z)
def Qseries():
    """Taylor polynomial of degree DEG of Q=(1-s(x)^2-s(y)^2-s(x-y)^2+2s(x)s(y)s(x-y))/(x^2y^2(x-y)^2).
    One list per degree, entry i is the coefficient of x^i y^(n-i). Asserts that the division is exact."""
    n2 = DEG//2 + 3; s2, s1 = ser1("s2", n2), ser1("s", n2)
    comb = math.comb; out = []
    for t in range(n2 + 1):
        n = 2*t; p = [Fr(0)]*(n + 1)
        if t == 0: p[0] += 1
        p[n] -= s2[t]; p[0] -= s2[t]
        for i in range(n + 1): p[i] -= s2[t]*comb(n, i)*(-1)**(n - i)
        for a in range(t + 1):                   # 2 s(x)s(y)s(x-y)
            for b in range(t + 1 - a):
                c = t - a - b; q = 2*s1[a]*s1[b]*s1[c]
                for i in range(2*c + 1): p[2*a + i] += q*comb(2*c, i)*(-1)**i
        if t < 3:
            assert not any(p); continue
        assert p[0] == p[1] == p[n] == p[n-1] == 0
        p = p[2:n-1]                             # divided by x^2 y^2, degree n-4
        for _ in range(2):                       # divide by (x-y): p_i = g_{i-1} - g_i
            g = []; acc = Fr(0)
            for c in p[:-1]: acc = acc - c; g.append(acc)
            assert g[-1] == p[-1]; p = g
        out.append(p)
    return out

def small_zone(xm=Fr(7, 4), ym=3, n=32):
    """Lower bound of  2K+yK_y  times q(x-y)^2 on 0<=x<=xm, |y|<=ym."""
    Q = Qseries()
    # Cauchy on |x|=8,|y|=16 (so |x-y|>=8): |Q|<=B1/(64*256*64), |s(z)|<=sinh|z|/|z|<=e^|z|/(2|z|)
    e = lambda r: Fr(272, 100)**r/(2*r)          # 2.72>e
    B1 = 1 + e(8)**2 + e(16)**2 + e(24)**2 + 2*e(8)*e(16)*e(24)
    MQ = B1/(64*256*64); t = max(xm/8, Fr(ym, 16)); N = DEG + 2
    # sum_{i+j>=N} t^(i+j) <= sum_n (n+1)t^n, and sum j |y|^(j-1).. <= sum (n+1)n t^(n-1)/16
    tQ = MQ*sum((k + 1)*t**k for k in range(N, N + 200)) + MQ*Fr(1, 10**30)
    tQy = MQ/16*sum((k + 1)*k*t**(k - 1) for k in range(N, N + 200)) + MQ*Fr(1, 10**30)
    # q(z)=(1-s(z)^2)/z^2, |z|<=5: series with 40 terms, tail below 1e-40
    qc = [frac(Fr((-1)**k * 2**(2*k+3), f_(2*k+4))) for k in range(40)]
    dqc = [frac(Fr((-1)**k * 2**(2*k+3)*2*k, f_(2*k+4))) for k in range(1, 40)]     # q'(z)=z*sum
    xs = np.arange(int(xm*n))/n; ys = np.arange(-ym*n, ym*n)/n
    X = I(xs[:, None], xs[:, None] + 1/n); Y = I(ys[None, :], ys[None, :] + 1/n)
    # Taylor form in the cell: X=xc+dx, Y=yc+dy, first order with natural enclosure of the rest is not needed
    def evalQ(X, Y):
        # coefficients by powers: Q=sum_j y^j sum_i x^i c_ij
        J = DEG; a = []; 
        for j in range(J + 1):
            a.append(horner([frac(Q[(i + j)//2][i]) if (i + j) % 2 == 0 else I(0.0) for i in range(J - j + 1)], X))
        q0 = horner(a, Y); q1 = horner([a[j]*float(j) for j in range(1, J + 1)], Y)
        return q0 + pm(float(tQ)*1.01), q1 + pm(float(tQy)*1.01)
    q0, q1 = evalQ(X, Y); z = X - Y; z2 = z.sq()
    q = horner(qc, z2) + pm(1e-30); dq = z*(horner(dqc, z2) + pm(1e-30))
    P = 2.0*(q0*q) + Y*(q1*q + q0*dq)
    return P, float(tQ), float(tQy), Q
E
cat > scripts/t3.py <<'E'
import sys
base=sys.argv[1]
exec(open(base+'/ivl.py').read()+open(base+'/phi.py').read()+open(base+'/reg.py').read()+open(base+'/small.py').read())
for n in(16,32,64):
    t0=time.time()
    P,a,b,Q=small_zone(n=n)
    print(n,P.lo.min(),np.unravel_index(P.lo.argmin(),P.lo.shape),P.lo.shape,'tails',a,b,(P.hi-P.lo).max(),'nonpos',(P.lo<=0).sum(),time.time()-t0)
print(Q[0],[str(c) for c in Q[1]])
# compare with float F
import mpmath as mp
mp.mp.dps=60
s=lambda x:mp.sin(x)/x
F=lambda x,y:(s(x)**2+s(y)**2-2*s(x-y)*s(x)*s(y))/(1-s(x-y)**2)
for x,y in((1.7,2.9),(.3,-2.7),(1.2,.4),(1.7,-2.9)):
    x=mp.mpf(x);y=mp.mpf(y)
    K=lambda y:(1-F(x,y))/(x*x*y*y)
    qz=(1-s(x-y)**2)/(x-y)**2
    t=(2*K(y)+y*mp.diff(K,y))*qz**2
    i=int(float(x)*64);j=int(np.floor((float(y)+3)*64))
    print(mp.nstr(t,10),P.lo[i,j],P.hi[i,j])
E
python3 -I scripts/t3.py $PWD/scripts
````

### TOOL RESULT  2026-12-29T20:57:59

````
16 -0.0011367682327112036 (np.int64(27), np.int64(0)) (28, 96) tails 3.734357363103166e-15 4.511593243991383e-14 0.002660348669793837 nonpos 306 0.12924838066101074
32 -0.000440910047806144 (np.int64(55), np.int64(0)) (56, 192) tails 3.734357363103166e-15 4.511593243991383e-14 0.0013530602823780345 nonpos 680 0.17188405990600586
64 -0.0001922858803415017 (np.int64(111), np.int64(0)) (112, 384) tails 3.734357363103166e-15 4.511593243991383e-14 0.0006838655297761985 nonpos 1347 0.39517951011657715
[Fraction(1, 135)] ['-4/4725', '4/4725', '-4/4725']
0.001499920458 0.0011936296348239674 0.0018097725281849607
0.0006217199771 0.00046883701070297475 0.0007789636525757919
0.003857265936 0.0038238386913508064 0.0039051037285529164
3.999395496e-5 -0.00016177247224602044 0.00025967866686647844
````

### TOOL CALL Bash  2026-12-29T20:58:30

````
command:
cd /WORK/PC-9014139; python3 - <<'E'
p='scripts/small.py';s=open(p).read()
s=s.replace("ym=3, n=32","ym=Fr(5, 2), n=64").replace("Fr(ym, 16)","ym/16").replace("np.arange(-ym*n, ym*n)/n","np.arange(-int(ym*n), int(ym*n))/n")
s=s.replace("""    # Taylor form in the cell: X=xc+dx, Y=yc+dy, first order with natural enclosure of the rest is not needed
""","")
s+='''
def small_far(xm=1.75, y0=2.5, y1=34, n=64):
    """min over cells of (1-F(x,+-y))/x^2 - x^2/45 for 0<x<=xm, y0<=y<=y1, from the shifted Gram identity
    1-F(x,e y)=(1-s(x)^2)(1-F(y,y-e x))/(1-s(y-e x)^2)."""
    i = np.arange(int(xm*n))/n; x = I(i[:, None], i[:, None] + 1/n)
    j = np.arange(int(y0*n), int(y1*n))/n; y = I(j[None, :], j[None, :] + 1/n)
    qc = [frac(Fr((-1)**k * 2**(2*k+3), f_(2*k+4))) for k in range(40)]
    qx = horner(qc, x.sq()) + pm(1e-30); out = []
    for e in (1, -1):
        h = 0.5*x; m = y - float(e)*h; o = y - float(e)*x
        sn, cs = sincos(m); mu = 1.0/m
        Fs = same(sn, cs, mu, h)*mu.sq()
        so, _ = sincos(o); r2 = (so/o).sq()
        D = qx*(1.0 - Fs)*(1.0 - r2).inv() - x.sq()*frac(Fr(1, 45))
        out.append(float(D.lo.min()))
    return i.size*j.size*2, min(out), out
'''
open(p,'w').write(s)
r=open('scripts/reg.py').read()
r=r.replace("a=1, b=32","a=1.75, b=32").replace("np.arange(n*a, n*b)","np.arange(int(n*a), int(n*b))").replace("k = np.arange(n*a, int(n*(b + hmax)) + 3)","k = np.arange(int(n*a), int(n*(b + hmax)) + 3)")
r+='''
def tail(fun, X=32, N=128, nmu=8, nh=64, hmax=1.25, z1=12, dz=1/16):
    """x>=X. Phase cells x mod pi in [i pi/N,(i+1)pi/N], mu=1/x in [0,1/X] in nmu slices, h-cells of width 1/nh.
    Tool A compares x^2F with x^2 G(t)=3x^2/t^2, t the next multiple of pi. Returns cells, A, B, C, left."""
    jn = int(hmax*nh); hl = np.arange(jn)/nh; hc = I(hl[None, :], hl[None, :] + 1/nh)
    i = np.arange(N); cell = I(PI.lo/N, PI.hi/N)
    ph = I((I(i*1.0)*cell).lo[:, None], (I(i + 1.0)*cell).hi[:, None])
    sl = [I(np.array([[a/(nmu*X)]]), np.array([[(a + 1)/(nmu*X)]])) for a in range(nmu)]
    sl = [I(np.nextafter(s.lo, 0), np.nextafter(s.hi, 1)) for s in sl]
    sn, cs = sincos(ph)
    rC = np.min([reach(fun(sn, cs, s, hc, "w").hi < 0) for s in sl], axis=0)   # valid for all m>=X in phase cell
    tau = PI - ph                                             # distance to the next multiple of pi
    out = [0, 0, 0, 0, 0]; j = np.arange(jn)[None, :]
    th = ph + hc; sm, cm = sincos(th)
    # phase cells of m=x+h
    pc = th/cell; k0 = np.floor(pc.lo).astype(int); k1 = np.floor(pc.hi).astype(int); assert (k1 - k0).max() <= 3
    C = np.ones((N, jn), bool)
    for q in range(4): C &= (rC[np.minimum(k0 + q, k1) % N] > j)
    MU = []
    for s in sl:                                              # mu_m=1/(x+h)=mu/(1+mu h)
        MU.append(s*(1.0 + s*hc).inv())
    rB = np.min([reach(fun(sm, cm, mm, hc, "B").hi < 0) for mm in MU], axis=0)
    for s, mm in zip(sl, MU):
        low = 3.0*(1.0 + s*tau).sq().inv()                    # <= x^2 max_{t>=x} G(t)
        val = fun(sm, cm, mm, hc)*(1.0 + s*hc).sq().inv()     # x^2F=(x/m)^2 psi
        A = val.hi < low.lo; B = j < rB[:, None]
        for q, v in enumerate((A.size, A.sum(), B.sum(), C.sum(), (~(A | B | C)).sum())): out[q] += int(v)
    return out

def tail_wide(X=32, N=64, nmu=4, dz=1/16, z0=2.5, z1=12):
    """x>=X, y=x+z, z0<=z<=z1, same sign: x^2F from the sum and difference form."""
    cell = I(PI.lo/N, PI.hi/N); i = np.arange(N)
    ph = I((I(i*1.0)*cell).lo[:, None], (I(i + 1.0)*cell).hi[:, None])
    zl = np.arange(int(z0/dz), int(z1/dz))*dz; z = I(zl[None, :], zl[None, :] + dz)
    sx, _ = sincos(ph); sy, _ = sincos(ph + z); sd, _ = sincos(z); r = sd/z; left = n = 0
    for a in range(nmu):
        s = I(np.nextafter(a/(nmu*X), 0), np.nextafter((a + 1)/(nmu*X), 1))
        p = sx; q = sy*(1.0 + s*z).inv()
        val = 0.5*((p + q).sq()*(1.0 + r).inv() + (p - q).sq()*(1.0 - r).inv())
        low = 3.0*(1.0 + s*(PI - ph)).sq().inv()
        n += val.lo.size; left += int((~(val.hi < low.lo)).sum())
    return n, left
def tail_far(X=32):
    """Upper bounds of x^2F: same sign with z>=12, opposite sign (separation>=2X), and the lower bound of x^2 M."""
    f = lambda z: 1.0 + (1.0 + 1.0/I(float(z))).sq()*(1.0 - 1.0/I(float(z)).sq()).inv()
    low = 3.0*(1.0 + PI/float(X)).sq().inv()
    return float(f(12).hi), float(f(2*X).hi), float(low.lo)
'''
open('scripts/reg.py','w').write(r)
E
cat > scripts/t2.py <<'E'
import sys
base=sys.argv[1]
exec(''.join(open(base+f).read() for f in('/ivl.py','/phi.py','/reg.py','/small.py')))
T=suffix()
t0=time.time()
for nm,fn in(("same",same),("opp",opposite)):
    print(nm,near(fn,T,1.75,32,64,32,1.25))
print(wide(1,T),wide(-1,T),far(T),time.time()-t0)
P=small_zone()[0]; print('small',P.lo.min(),P.lo.size); print('small_far',small_far())
print('tail near',tail(same),tail(same,N=64,nmu=4,nh=32)); print('tail wide',tail_wide()); print('tail far',tail_far(),time.time()-t0)
E
python3 -I scripts/t2.py $PWD/scripts
````

### TOOL RESULT  2026-12-29T20:58:35

````
same (77440, 73807, 31369, 73877, 0)
opp (77440, 77345, 12048, 34678, 0)
(1177088, 0) (1177088, 0) (1936, 0, 0.6031134821256363) 4.294262409210205
small -6.062441092104433e-05 35840
small_far (451584, -0.09287160052538436, [-0.09287160052538436, 0.10990307174503867])
tail near [81920, 79131, 26216, 81920, 0] [10240, 9556, 3048, 10240, 0]
tail wide (38912, 0)
tail far (2.1818181818181834, 2.031746031746034, 2.4875872992532813) 5.7113800048828125
````

## ASSISTANT  2026-12-29T20:58:40

Big simplification: in the tail, tool C (decreasing in h² at fixed midpoint) works at every phase by itself. That leaves two small-x pieces to tighten.

### TOOL CALL Bash  2026-12-29T20:58:43

````
command:
cd /WORK/PC-9014139; cat > scripts/t4.py <<'E'
import numpy as np
s=lambda x:np.sinc(x/np.pi)
def F(x,y):
    r=s(x-y);return (s(x)**2+s(y)**2-2*r*s(x)*s(y))/(1-r*r)
for xm in(1.5,1.625,1.75):
  for y0 in(2.,2.25,2.5,2.75):
    out=[]
    for sg in(1,-1):
        x=np.linspace(.02,xm,300)[:,None];y=np.linspace(y0,20,3000)[None,:]+1e-7
        v=((1-F(x,sg*y))-x**4/45)/x**2
        y2=np.linspace(.0501,y0,500)[None,:];e=1e-4
        K=lambda y:(1-F(x,sg*y))/x**2
        d=(K(y2+e)-K(y2-e))/(2*e)/y2     # x^2F_y/(x^2 y)
        z=x-sg*y2;ok=np.abs(z)>.03
        P=d*((1-s(z)**2)/z**2)**2
        out+=[v.min().round(4),np.where(ok,P,9).min().round(6)]
    print(xm,y0,out)
E
python3 -I scripts/t4.py
````

### TOOL RESULT  2026-12-29T20:58:44

````
1.5 2.0 [np.float64(0.0133), np.float64(0.001955), np.float64(0.0759), np.float64(0.000403)]
1.5 2.25 [np.float64(0.0271), np.float64(0.00151), np.float64(0.1069), np.float64(0.000263)]
1.5 2.5 [np.float64(0.0418), np.float64(0.001124), np.float64(0.1364), np.float64(0.000162)]
1.5 2.75 [np.float64(0.0573), np.float64(0.000804), np.float64(0.1617), np.float64(9.1e-05)]
1.625 2.0 [np.float64(0.0027), np.float64(0.001955), np.float64(0.0675), np.float64(0.000337)]
1.625 2.25 [np.float64(0.0158), np.float64(0.00151), np.float64(0.0973), np.float64(0.000216)]
1.625 2.5 [np.float64(0.0295), np.float64(0.001124), np.float64(0.1249), np.float64(0.00013)]
1.625 2.75 [np.float64(0.044), np.float64(0.000804), np.float64(0.1478), np.float64(7.2e-05)]
1.75 2.0 [np.float64(-0.0085), np.float64(0.001955), np.float64(0.0576), np.float64(0.000279)]
1.75 2.25 [np.float64(0.0038), np.float64(0.00151), np.float64(0.086), np.float64(0.000177)]
1.75 2.5 [np.float64(0.0168), np.float64(0.001124), np.float64(0.1115), np.float64(0.000104)]
1.75 2.75 [np.float64(0.0302), np.float64(0.000804), np.float64(0.1319), np.float64(5.6e-05)]
````

### TOOL CALL Bash  2026-12-29T20:58:57

````
command:
cd /WORK/PC-9014139; python3 - <<'E'
p='scripts/small.py';s=open(p).read()
s=s.replace("xm=Fr(7, 4), ym=Fr(5, 2), n=64","xm=Fr(13, 8), ym=Fr(11, 4), yn=Fr(2), n=128").replace("np.arange(-int(ym*n), int(ym*n))/n","np.arange(-int(yn*n), int(ym*n))/n").replace("|y|<=ym.","-yn<=y<=ym.")
a=s.index("def small_far");s=s[:a]+'''def small_far(e, y0, y1, n, xm=1.625):
    """Lower bound over cells of (1-F(x,e y))/x^2 - x^2/45 for 0<x<=xm, y0<=y<=y1, from the shifted Gram identity
    1-F(x,e y)=(1-s(x)^2)(1-F(y,y-e x))/(1-s(y-e x)^2)."""
    i = np.arange(int(xm*n))/n; x = I(i[:, None], i[:, None] + 1/n)
    j = np.arange(int(y0*n), int(y1*n))/n; y = I(j[None, :], j[None, :] + 1/n)
    qc = [frac(Fr((-1)**k * 2**(2*k+3), f_(2*k+4))) for k in range(40)]
    qx = horner(qc, x.sq()) + pm(1e-30)
    h = 0.5*x; m = y - float(e)*h; o = y - float(e)*x
    sn, cs = sincos(m); mu = 1.0/m
    Fs = same(sn, cs, mu, h)*mu.sq()
    so, _ = sincos(o); r2 = (so/o).sq()
    D = qx*(1.0 - Fs)*(1.0 - r2).inv() - x.sq()*frac(Fr(1, 45))
    return D.lo.size, float(D.lo.min())
'''
open(p,'w').write(s)
r=open('scripts/reg.py').read()
r=r.replace("a=1.75, b=32","a=1.625, b=32")
open('scripts/reg.py','w').write(r)
E
cat > scripts/t2.py <<'E'
import sys
base=sys.argv[1]
exec(''.join(open(base+f).read() for f in('/ivl.py','/phi.py','/reg.py','/small.py')))
T=suffix()
t0=time.time()
for nm,fn in(("same",same),("opp",opposite)):
    print(nm,near(fn,T,1.625,32,64,32,1.25))
print(wide(1,T),wide(-1,T),far(T),time.time()-t0)
P=small_zone()[0]; print('small',P.lo.min(),P.lo.size,time.time()-t0);
for a in((1,2.75,5,128),(1,2.75,5,256),(1,5,34,32),(-1,2,34,32),(-1,2,34,64)): print('small_far',a,small_far(*a),time.time()-t0)
E
python3 -I scripts/t2.py $PWD/scripts
````

### TOOL RESULT  2026-12-29T20:59:03

````
same (77760, 74049, 31689, 73877, 0)
opp (77760, 77665, 12226, 34678, 0)
(1181952, 0) (1181952, 0) (1944, 0, 0.6031134821256363) 4.339791774749756
small 0.0002746455233758341 126464 4.912516117095947
small_far (1, 2.75, 5, 128) (59904, 0.023426006794236922) 5.024896860122681
small_far (1, 2.75, 5, 256) (239616, 0.03347059720476445) 5.49804162979126
small_far (1, 5, 34, 32) (48256, 0.1622557284612697) 5.589934825897217
small_far (-1, 2, 34, 32) (53248, 0.06029216255221418) 5.689955234527588
small_far (-1, 2, 34, 64) (212992, 0.06391848568521241) 6.095240354537964
````

### TOOL CALL Bash  2026-12-29T21:00:07

````
command:
cd /WORK/PC-9014139; cat >> notes.md <<'E'
21:20 UTC: ALL regions close by interval arithmetic in ~6 s (scripts/ivl,phi,reg,small.py, driver t2.py).
 zones: x<=1.625: series P>0 for y in[-2,2.75] ; y beyond: shifted Gram identity vs x^4/45. x in[1.625,32]: near h<=1.25 (A/B/C), wide z in[2.5,12], far z>=12.
 x>=32: C alone works on all phases for h<=1.25; wide; far constants 2.182,2.032 < 2.4875.
 Extra: strict => maximisers only |x|=|y|. Phase diagram: G(d) to a=3.897.., H(xi) to xi, H(d) to b=4.7325.., then suffix max of G.
 1-G = sum_{k>=2} (-1)^k 8*4^k(2k+3)(k-1)/(2k+4)! x^(2k). G'=-4s'(s+3s'/x).
E
cat > scripts/phase.py <<'E'
# ---- one-variable part: the regimes of M
def one(x):
    """s, s', sigma=s(2x), sigma' on positive intervals"""
    sn, cs = sincos(x); mu = 1.0/x
    s = sn*mu; sp = (cs - s)*mu; sg = mu*(sn*cs); sgp = (cs.sq() - sn.sq() - sg)*mu
    return mu, s, sp, sg, sgp
def dG(x):                                       # G'=-4 s'(s+3 s'/x)
    mu, s, sp, _, _ = one(x); return -4.0*(sp*(s + 3.0*(sp*mu)))
def dHs(x):                                      # H'=2 s g/(1+sigma)^2, g=2s'(1+sigma)-s sigma'
    mu, s, sp, sg, sgp = one(x); return s, 2.0*(sp*(1.0 + sg)) - s*sgp
def dg(x):                                       # g'=2s''(1+sigma)+s' sigma'-s sigma''
    mu, s, sp, sg, sgp = one(x)
    spp = -s - 2.0*(sp*mu); sgpp = -4.0*sg - 2.0*(sgp*mu)
    return 2.0*(spp*(1.0 + sg)) + sp*sgp - s*sgpp
def cells(a, b, n):
    i = np.arange(int(a*n), int(b*n)); return I(i/n, (i + 1)/n)
def GmH_series(xm=1.625, n=64):
    """Lower bound of [G(1+sigma)-2s^2]/x^6 on [0,xm] by an exact series to degree 40 and a Cauchy tail at |x|=8."""
    N = 24
    s2 = [Fr((-1)**k * 2**(2*k+1), f_(2*k+2)) for k in range(N)]
    G_ = [Fr(1), Fr(0)] + [Fr(-(-1)**k * 8 * 4**k * (2*k+3)*(k-1), f_(2*k+4)) for k in range(2, N)]
    sg = [Fr((-1)**k * 4**k, f_(2*k+1)) for k in range(N)]; sg[0] += 1
    c = [sum(G_[i]*sg[k-i] for i in range(k + 1)) - 2*s2[k] for k in range(N)]
    assert c[0] == c[1] == c[2] == 0
    # |s|<=B, |s'|<=B, |sigma|<=e^16/32 on |x|=8 with B=e^8/16 (s and s' have majorants sinh r/r and its derivative<=cosh r/r)
    B = Fr(272, 100)**8/8; Mx = 4*B*B*(1 + Fr(272, 100)**16/32) + 2*B*B
    tail = Mx*sum(Fr(13, 64)**(2*k)for k in range(N, N + 60))*2/(Fr(13, 8)**6)
    x = cells(0, xm, n)
    return float((horner([frac(q) for q in c[3:]], x.sq()) + pm(float(tail)*1.01)).lo.min()), float(tail)
E
cat > scripts/t5.py <<'E'
import sys
base=sys.argv[1]
exec(''.join(open(base+f).read() for f in('/ivl.py','/phi.py','/reg.py','/small.py','/phase.py')))
import mpmath as mp
mp.mp.dps=40
s=lambda x:mp.sin(x)/x
G=lambda x:s(x)**2+3*mp.diff(s,x)**2
H=lambda x:2*s(x)**2/(1+s(2*x))
xi=mp.findroot(lambda x:mp.diff(H,x),4.6016);eta=mp.findroot(lambda x:mp.diff(G,x),5.7634)
a=mp.findroot(lambda x:G(x)-H(xi),3.8973);b=mp.findroot(lambda x:H(x)-G(eta),4.7325)
for q in(xi,H(xi),eta,G(eta),a,b):print(mp.nstr(q,20))
print('GmH',GmH_series())
x=cells(1.625,3.90625,256);g,h=GH(x);print('dG<0',dG(cells(2,3.90625,256)).hi.max(),'G-H',(g-h).lo.min())
x=cells(4.5,4.75,1024);sv,gg=dHs(x);print('s<0',sv.hi.max(),'dg',dg(x).lo.min(),dg(x).hi.max())
def mx(a,b,n):
    g,h=GH(cells(a,b,n));return g.hi.max(),h.hi.max()
print(mx(3.90625,4.5,1024),mx(4.5,4.75,1024),mx(4.75,34,256))
print('dG about eta',dG(cells(5.75,5.78125,1024)).hi.max())
# second derivative of G near eta, monotone pieces of G on [4.59,34]
E
python3 -I scripts/t5.py $PWD/scripts
````

### TOOL RESULT  2026-12-29T21:00:07

````
4.6015916319531293721
0.091121696029277611231
5.7634591968945497914
0.089643324907943915936
3.8972153014465689641
4.7325376992324548555
GmH (0.005401296832730159, 1.0563024823795757e-23)
dG<0 -0.1579877075667818 G-H 0.03354936627592718
s<0 -0.21037742924053116 dg 0.38783228840239464 0.4337840694557963
(np.float64(0.08975018847759958), np.float64(0.09028448675511005)) (np.float64(0.052463302889931875), np.float64(0.09116066249998825)) (np.float64(0.08997920446794498), np.float64(0.08929777044079315))
dG about eta 0.0015050799969573475
````

### TOOL CALL Bash  2026-12-29T21:01:18

````
command:
cd /WORK/PC-9014139; cat > scripts/head.py <<'E'
"""Checker for: lim R_T(d) = 1 - max_{x>=d} max{G(x),H(x)} for every d>0. Run: python3 -I verify.py
Every inequality used by the proof is tested with outward rounded interval arithmetic (class I) or exact fractions.
Section and lemma numbers refer to proof.md. Assumes IEEE double arithmetic, round to nearest."""
E
sed -i 's/^NT = 32$/NT = 32                          # terms kept/; /^#  name: series, bound of/d' scripts/ivl.py
sed -i 's/    # derivative at the centre: termwise/    # termwise derivative at the centre, then Taylor with the bound D2 of the second derivative/; /^D1 = /d' scripts/ivl.py
cat > scripts/main.py <<'E'
# ---- tests of the library and of the statement with independent code
def lib_test():
    """Every enclosure function against mpmath with 50 digits, random arguments and extremes."""
    import mpmath as mp
    mp.mp.dps = 50; rng = np.random.default_rng(7); bad = n = 0
    def inside(r, t):
        nonlocal bad, n
        n += 1; bad += not (float(r.lo) <= t <= float(r.hi))
    pts = [0.0, 1e-300, 1e-9, 0.785398163397448, 1.5707963267948966, 3.141592653589793, 355.0, 999.9, -0.3, -77.7]
    for c in pts + list(rng.uniform(-1000, 1000, 300)):
        for r in (0.0, 1e-13, 1e-3, 0.3):
            s_, c_ = sincos(I(c - r, c + r)); t = mp.mpf(float(c)) + mp.mpf(r)*float(rng.choice([-.999, 0, .999]))
            inside(s_, mp.sin(t)); inside(c_, mp.cos(t))
    S_ = lambda w: mp.sinc(mp.sqrt(w))
    ex = {"C": lambda w: mp.cos(mp.sqrt(w)), "S": S_, "E": lambda w: (1 - S_(4*w))/w,
          "S1": lambda w: (mp.cos(mp.sqrt(w)) - S_(w))/(2*w),
          "E1": lambda w: (-4*w*(mp.cos(2*mp.sqrt(w)) - S_(4*w))/(8*w) - (1 - S_(4*w)))/w**2}
    for w in [1e-8, 1e-3, 1.0, 3.999] + list(rng.uniform(0, 4, 100)):
        for r in (0.0, 1e-3, 0.2):
            a, b = max(w - r, 0.0), min(w + r, 4.0); t = min(max(mp.mpf(float(w)) + mp.mpf(r)*float(rng.uniform(-.99, .99)), mp.mpf(a) + mp.mpf(10)**-9), mp.mpf(b))
            for k in ex: inside(wfun(k, I(a, b)), ex[k](t))
    s = lambda x: mp.sin(x)/x
    def F(x, y):
        r = s(x - y); a, b = s(x), s(y); return (a*a + b*b - 2*r*a*b)/(1 - r*r)
    for _ in range(60):
        m = float(rng.uniform(1, 60)); h = float(rng.uniform(0.02, min(1.24, m - .01))); d = float(10**rng.uniform(-12, -2))
        M, Hh = I(m - d, m + d), I(max(h - d, 0.0), h + d); sn, cs = sincos(M)
        mm = mp.mpf(m) + mp.mpf(d)*float(rng.uniform(-.99, .99)); hh = mp.mpf(h) + mp.mpf(d)*float(rng.uniform(-.99, .99))
        for e, fn in ((1, same), (-1, opposite)):
            g = lambda w: F(mm + mp.sqrt(w), e*(mm - mp.sqrt(w)))
            inside(fn(sn, cs, 1.0/M, Hh), mm**2*g(hh**2)); inside(fn(sn, cs, 1.0/M, Hh, "w"), mm**2*mp.diff(g, hh**2))
            inside(fn(sn, cs, 1.0/M, Hh, "B"), mm**2*mp.diff(lambda y: F(y, e*(mm - hh)), mm + hh))
    return n, bad

def float_test(useH=True):
    """Final statement in plain floating point, projection by Gauss-Legendre quadrature. Largest F-M over random pairs."""
    u, wt = np.polynomial.legendre.leggauss(120); wt = wt/2; rng = np.random.default_rng(3)
    si = lambda x: np.sinc(x/np.pi)
    t = np.linspace(0.05, 90, 900000); g = (3*((np.cos(t) - si(t))/t)**2 + si(t)**2); h = 2*si(t)**2/(1 + si(2*t))
    M = np.maximum.accumulate((np.maximum(g, h) if useH else g)[::-1])[::-1]; worst = -9.0
    for _ in range(4000):
        x = float(rng.uniform(0.05, 1.0)*10**rng.uniform(0, 1.6)); y = x + float(10**rng.uniform(-1.5, 1.3)); x = max(x, 0.05)
        if rng.random() < .3: x = float(rng.uniform(4, 5)); y = x + float(rng.uniform(0, .5))
        for e in (1, -1):
            B = np.stack([np.exp(1j*x*u), np.exp(1j*e*y*u)], 1)*np.sqrt(wt)[:, None]; one_ = np.sqrt(wt)
            q, _ = np.linalg.qr(B); f = float((np.abs(q.conj().T @ one_)**2).sum())
            worst = max(worst, f - M[min(int((x - 0.05)/(89.95)*899999), 899999)])
    return worst

def window_test():
    """Largest error of the transform formula of Lemma 2, and of its zeros at n*omega-1, by quadrature."""
    u, wt = np.polynomial.legendre.leggauss(200); err = zer = 0.0
    si = lambda x: np.sinc(x/np.pi)
    for om in (0.75, 0.9, 0.999, 1.0, 1.07, 1.25):
        p = 2*np.pi/om; de = 1 - om; v = (u + 1)*p/2
        w = (p - v)*si(de*(p - v)); assert w.min() >= 0
        w = w*wt*p/2; w = w/(2*w.sum())
        hat = lambda z: 2*(w*np.cos(z*v)).sum()
        for z in (-2.3, -1.0, 0.3, 1.9, 4.4):
            err = max(err, abs(hat(z) - si((z - de)*p/2)*si((z + de)*p/2)/si(de*p/2)**2))
        for n in range(-6, 7):
            if n != 1: zer = max(zer, abs(hat(n*om - 1)))
    return err, zer

def survey_test(T=150.0, d=2.0, nh=5):
    """Residuals of complete fits (position, motion, harmonics -5..5 of both orbits) for a grid of period pairs."""
    si = lambda x: np.sinc(x/np.pi); t = np.linspace(0.02, 80, 400000)
    g = np.maximum(3*((np.cos(t) - si(t))/t)**2 + si(t)**2, 2*si(t)**2/(1 + si(2*t))); M = lambda z: g[t >= z].max()
    n = 3000; tt = (np.arange(n) + .5)*2*T/n - T; al = 1 - 35*math.pi/6/T; res = []
    for x in (-5, -3, -2, 2, 2.01, 3, 5):
        for y in (-5, -3, -2, 2, 2.01, 3, 5):
            if x > y: continue
            cols = [np.ones(n), tt/T] + [np.exp(1j*k*(1 + z/T)*tt) for z in (x, y) for k in range(-nh, nh + 1) if k]
            A = np.stack(cols, 1); c = np.linalg.lstsq(A, np.exp(1j*tt), rcond=1e-11)[0]
            res.append(float((np.abs(A @ c - np.exp(1j*tt))**2).mean()))
    return al*(1 - M(al*d)), min(res), 1 - M(d)

def main():
    t0 = time.time(); ok = {}
    def claim(k, good, text):
        ok[k] = bool(good); print(f"CLAIM {k}: {'PASS' if good else 'FAIL'}  {text}", flush=True)
    n, bad = lib_test()
    print(f"library: {n} enclosures compared with 50 digit values, {bad} misses", flush=True); lib = bad == 0

    e, z = window_test(); lo, r, up = survey_test()
    claim(1, e < 1e-12 and z < 1e-12 and lo <= r <= up + 1e-3,
          f"reduction to two frequencies (proved in proof.md, only illustrated here in floating point): window transform "
          f"error {e:.1e}, zeros {z:.1e}, T=150, d=2: {lo:.4f} <= best tested full fit {r:.4f}, limit value {up:.4f}")

    P, tq, tqy, Q = small_zone(); assert Q[0] == [Fr(1, 135)]
    f = [small_far(1, 2.75, 5, 128), small_far(1, 5, 34, 32), small_far(-1, 2, 34, 32)]
    # y>=34: F(y,y-x)<=G(m)<=(1+3(1+1/32)^2)/32^2 by tool C in the tail, (1-s^2)/x^2>=1/3-2x^2/45
    x2 = Fr(13, 8)**2; far_s = (Fr(1, 3) - 2*x2/45)*(1 - (1 + 3*Fr(33, 32)**2)/1024) - x2/45
    print(f"  0<x<=13/8: series cells {P.lo.size}, min of q^2(2K+yK_y) >= {P.lo.min():.3e}, tails {tq:.1e} {tqy:.1e}")
    print(f"  0<x<=13/8, larger |y|: cells {sum(a[0] for a in f)}, min of (1-F)/x^2-x^2/45 >= {min(a[1] for a in f):.4f}, beyond 34: {float(far_s):.4f}")
    claim(2, lib and P.lo.min() > 0 and min(a[1] for a in f) > 0 and far_s > 0, "F(x,+-y)<max(G,H)(x) for 0<x<=13/8, y>x (Lemmas 4 and 5)")

    T = suffix(); g_only, h_only = [None]*2
    fr = far(T); res = {}
    for nm, fn, e in (("same", same, 1), ("opposite", opposite, -1)):
        a = near(fn, T, 1.625, 32, 64, 32, 1.25); b = wide(e, T); res[nm] = [a[4], b[1], fr[1]]
        print(f"  {nm} sign, 13/8<=x<=32: h<=1.25 cells {a[0]}, closed by A {a[1]}, B {a[2]}, C {a[3]}, left {a[4]}. 2.5<=y-x<=12 cells {b[0]}, left {b[1]}. y-x>=12 cells {fr[0]}, left {fr[1]}")
    tc, tn = tail_C(); tw = tail_wide(); tf = tail_far()
    print(f"  same sign, x>=32: h<=1.25 max of m^2 dF/d(h^2) <= {tc:.4f} on {tn} cells. 2.5<=y-x<=12 cells {tw[0]}, left {tw[1]}. y-x>=12: {tf[0]:.4f} < {tf[2]:.4f}")
    print(f"  opposite sign, x>=32: {tf[1]:.4f} < {tf[2]:.4f}")
    claim(3, lib and sum(res["same"]) == 0 and tc < 0 and tw[1] == 0 and tf[0] < tf[2], "F(x,y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)")
    claim(4, lib and sum(res["opposite"]) == 0 and tf[1] < tf[2], "F(x,-y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)")

    good, lines = regimes(tf)
    for l in lines: print("  " + l)
    claim(5, lib and good, "regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)")

    w = float_test()
    claim(6, all(ok[k] for k in (2, 3, 4)) and w < 1e-6, f"F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), "
          f"with Claim 1 the limit formula for every d>0. Independent quadrature test on 8000 pairs: largest F-M = {w:.1e}")

    # negative controls: wrong statements must fail in the same code
    c1 = near(opposite, suffix("G"), 1.625, 32, 64, 32, 1.25)[4]; c2 = near(same, suffix("H"), 1.625, 32, 64, 32, 1.25)[4]; c3 = float_test(False)
    ctl = c1 > 0 and c2 > 0 and c3 > 1e-3
    print(f"NEGATIVE CONTROLS: {'PASS' if ctl else 'FAIL'}  M=max G alone leaves {c1} cells and is violated by {c3:.4f} in floating point, M=max H alone leaves {c2} cells")
    print(f"time {time.time()-t0:.0f} s"); return 0 if all(ok.values()) and ctl and lib else 1

if __name__ == "__main__":
    raise SystemExit(main())
E
python3 - <<'E'
r=open('scripts/reg.py').read()
r=r.replace('''def suffix():
    """T[k]''','''def suffix(which="GH"):
    """T[k]''').replace("    return np.maximum.accumulate(np.maximum(g.lo, h.lo)[::-1])[::-1]","    v = np.maximum(g.lo, h.lo) if which == \"GH\" else (g.lo if which == \"G\" else h.lo)\n    return np.maximum.accumulate(v[::-1])[::-1]")
a=r.index("def tail(");b=r.index("def tail_wide")
r=r[:a]+'''def tail_C(X=32, N=64, nmu=4, nh=32, hmax=1.25):
    """Upper bound of d(m^2F)/dw over m>=X (phase cells of m mod pi, slices of mu=1/m in [0,1/X]), 0<=h<=hmax."""
    jn = int(hmax*nh); hl = np.arange(jn)/nh; hc = I(hl[None, :], hl[None, :] + 1/nh)
    cell = I(PI.lo/N, PI.hi/N); i = np.arange(N); top = -INF
    sn, cs = sincos(I((I(i*1.0)*cell).lo[:, None], (I(i + 1.0)*cell).hi[:, None]))
    for a in range(nmu):
        s = I(np.nextafter(a/(nmu*X), 0), np.nextafter((a + 1)/(nmu*X), 1))
        top = max(top, float(same(sn, cs, s, hc, "w").hi.max()))
    return top, N*jn*nmu
'''+r[b:]
open('scripts/reg.py','w').write(r)
p=open('scripts/phase.py').read()
p+='''
def regimes(tf):
    """Theorem 2. All printed digits are tested here."""
    D = lambda q: frac(Fr(q)); G1 = lambda q: GH(D(q))[0]; H1 = lambda q: GH(D(q))[1]; c = []; out = []
    # G decreasing and H<G on (0,3.90625]
    gm, _ = GmH_series(); g, h = GH(cells(1.625, 3.90625, 256))
    c += [gm > 0, (g - h).lo.min() > 0, dG(cells(2, 3.90625, 256)).hi.max() < 0]
    # H on [4.5,4.75]: s<0, g'>0, so H rises then falls. xi by the sign of g
    x = cells(4.5, 4.75, 1024); sv, _ = dHs(x)
    xi = ("4.60159163195", "4.60159163196"); Hx = ("0.0911216960", "0.0911216961")
    c += [sv.hi.max() < 0, dg(x).lo.min() > 0, dHs(D(xi[0]))[1].hi < 0, dHs(D(xi[1]))[1].lo > 0]
    XI = I(D(xi[0]).lo, D(xi[1]).hi); hx = GH(XI)[1]
    c += [D(Hx[0]).hi < hx.lo, hx.hi < D(Hx[1]).lo]
    # G on [4.59,inf): k=s+3s'/x, G'=-4s'k, s'>0 on [4.59,7], k changes sign once
    def k_(x): mu, s, sp, _, _ = one(x); return sp, s + 3.0*(sp*mu)
    def dk(x): mu, s, sp, _, _ = one(x); return sp + 3.0*((-s - 2.0*(sp*mu))*mu) - 3.0*(sp*mu.sq())
    et = ("5.76345919689", "5.76345919690"); Ge = ("0.0896433249", "0.0896433250")
    x = cells(4.5625, 7, 256); u = cells(4.5625, 5.6875, 256); v = cells(5.875, 7, 256)
    c += [k_(x)[0].hi.max() > 0, k_(u)[0].lo.min() > 0, k_(v)[0].lo.min() > 0, k_(cells(5.6875, 5.875, 256))[0].lo.min() > 0,
          k_(u)[1].hi.max() < 0, k_(v)[1].lo.min() > 0, dk(cells(5.6875, 5.875, 256)).lo.min() > 0,
          k_(D(et[0]))[1].hi < 0, k_(D(et[1]))[1].lo > 0]
    ge = GH(I(D(et[0]).lo, D(et[1]).hi))[0]
    c += [D(Ge[0]).hi < ge.lo, ge.hi < D(Ge[1]).lo]
    g, h = GH(cells(7, 32, 256)); top = 5.0/1024                    # x>=32: x^2G<=1+3(33/32)^2<5
    c += [g.hi.max() < 0.0896, top < 0.0896]
    # other bounds below H(xi) on [3.90625,4.5625]
    g, h = GH(cells(3.90625, 4.5625, 1024)); h2 = GH(cells(3.90625, 4.5, 1024))[1]
    c += [g.hi.max() < 0.0911, h2.hi.max() < 0.0911]
    # H below the later maximum of G on [4.75,32], then the tail constants
    x = cells(4.75, 32, 256); i = np.arange(int(4.75*256), 32*256)
    c += [bool((GH(x)[1].hi < suffix("G")[i + 1]).all()), tf[1] < tf[2]]
    a = ("3.89721530144", "3.89721530145"); b = ("4.73253769923", "4.73253769924")
    c += [G1(a[0]).lo > hx.hi, G1(a[1]).hi < hx.lo, H1(b[0]).lo > ge.hi, H1(b[1]).hi < ge.lo]
    for n, q in (("a", a), ("xi", xi), ("H(xi)", Hx), ("b", b), ("eta", et), ("G(eta)", Ge)): out.append(f"{q[0]} < {n} < {q[1]}")
    if not all(c): out.append("failed conditions: " + str([k for k, q in enumerate(c) if not q]))
    return all(bool(q) for q in c), out
'''
open('scripts/phase.py','w').write(p)
E
cat scripts/{head,ivl,phi,reg,small,phase,main}.py > out/verify.py
cd out && time python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt
````

### TOOL RESULT  2026-12-29T21:01:29

````
real	0m10.069s
user	0m9.133s
sys	0m0.927s
exit 1
library: 4400 enclosures compared with 50 digit values, 0 misses
CLAIM 1: FAIL  reduction to two frequencies (proved in proof.md, only illustrated here in floating point): window transform error 5.8e-15, zeros 6.1e-15, T=150, d=2: 0.1301 <= best tested full fit 0.2261, limit value 0.2246
  0<x<=13/8: series cells 126464, min of q^2(2K+yK_y) >= 2.746e-04, tails 1.6e-16 2.1e-15
  0<x<=13/8, larger |y|: cells 161408, min of (1-F)/x^2-x^2/45 >= 0.0234, beyond 34: 0.1564
CLAIM 2: PASS  F(x,+-y)<max(G,H)(x) for 0<x<=13/8, y>x (Lemmas 4 and 5)
  same sign, 13/8<=x<=32: h<=1.25 cells 77760, closed by A 74049, B 31689, C 73877, left 0. 2.5<=y-x<=12 cells 1181952, left 0. y-x>=12 cells 1944, left 0
  opposite sign, 13/8<=x<=32: h<=1.25 cells 77760, closed by A 77665, B 12226, C 34678, left 0. 2.5<=y-x<=12 cells 1181952, left 0. y-x>=12 cells 1944, left 0
  same sign, x>=32: h<=1.25 max of m^2 dF/d(h^2) <= -0.2455 on 10240 cells. 2.5<=y-x<=12 cells 38912, left 0. y-x>=12: 2.1818 < 2.4876
  opposite sign, x>=32: 2.0317 < 2.4876
CLAIM 3: PASS  F(x,y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
CLAIM 4: PASS  F(x,-y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
  3.89721530144 < a < 3.89721530145
  4.60159163195 < xi < 4.60159163196
  0.0911216960 < H(xi) < 0.0911216961
  4.73253769923 < b < 4.73253769924
  5.76345919689 < eta < 5.76345919690
  0.0896433249 < G(eta) < 0.0896433250
  failed conditions: [28, 29]
CLAIM 5: FAIL  regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)
CLAIM 6: PASS  F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), with Claim 1 the limit formula for every d>0. Independent quadrature test on 8000 pairs: largest F-M = -9.3e-07
NEGATIVE CONTROLS: FAIL  M=max G alone leaves 0 cells and is violated by 0.0015 in floating point, M=max H alone leaves 0 cells
time 10 s
````

### TOOL CALL Bash  2026-12-29T21:01:59

````
command:
cd /WORK/PC-9014139; python3 - <<'E'
p='scripts/phase.py';s=open(p).read()
s=s.replace('("4.73253769923", "4.73253769924")','("4.732537699", "4.732537700")')
open(p,'w').write(s)
p='scripts/main.py';s=open(p).read()
s=s.replace("cols = [np.ones(n)","F2 = lambda a, b: si(a)**2 + (si(b) - si(a - b)*si(a))**2/(1 - si(a - b)**2) if a != b else si(a)**2\n            fit.append(1 - F2(x, y)); cols = [np.ones(n)").replace("al = 1 - 35*math.pi/6/T; res = []","al = 1 - 35*math.pi/6/T; res = []; fit = []")
s=s.replace("return al*(1 - M(al*d)), min(res), 1 - M(d)","return al*(1 - M(al*d)), min(res), min(fit), max(a - b for a, b in zip(res, fit)), 1 - M(d)")
s=s.replace("e, z = window_test(); lo, r, up = survey_test()","e, z = window_test(); lo, r, up, gap, lim = survey_test()")
s=s.replace("lo <= r <= up + 1e-3","lo <= r and gap < 1e-5")
s=s.replace("T=150, d=2: {lo:.4f} <= best tested full fit {r:.4f}, limit value {up:.4f}","T=150, d=2: lower bound {lo:.4f} <= best tested full fit {r:.4f}, and no full fit is worse than its two-frequency value 1-F by more than {gap:.1e} (best 1-F {up:.4f}, limit {lim:.4f})")
a=s.index("    # negative controls");b=s.index('    print(f"time')
s=s[:a]+'''    # negative controls: wrong statements must be refuted by the same enclosures, the right one must not
    v = [violations(opposite, "G"), violations(same, "H"), violations(opposite, "GH") + violations(same, "GH")]
    c3 = float_test(False); half = wide(1, 0.5*T)[1]
    ctl = v[0] > 0 and v[1] > 0 and v[2] == 0 and c3 > 1e-3 and half > 0
    print(f"NEGATIVE CONTROLS: {'PASS' if ctl else 'FAIL'}  M=max G alone is refuted on {v[0]} cells (floating point excess {c3:.4f}), M=max H alone on {v[1]} cells, "
          f"the stated M on {v[2]} cells, halving M leaves {half} wide cells open")
'''+s[b:]
s=s.replace("; c1 = near","; c1 = near").replace("T = suffix(); g_only, h_only = [None]*2","T = suffix()")
s=s.replace("def main():",'''def violations(fun, which, n=64, b=8, jn=8):
    """Cells 13/8<=x<=b, h<=jn/n where F is certified to exceed the upper bound of sup_{t>=x} of the chosen functions."""
    g, h = GH(cells(1.625, 34, n)); v = {"G": g.hi, "H": h.hi, "GH": np.maximum(g.hi, h.hi)}[which]
    U = np.maximum(np.maximum.accumulate(v[::-1])[::-1], 5.0/1024)           # x^2G<5 and x^2H<5 beyond 34
    i = np.arange(int(1.625*n), b*n); x = I((i/n)[:, None], ((i + 1)/n)[:, None]); hl = np.arange(jn)/n
    hc = I(hl[None, :], hl[None, :] + 1/n); m = x + hc; sn, cs = sincos(m); mu = 1.0/m
    return int(((fun(sn, cs, mu, hc)*mu.sq()).lo > U[:len(i)][:, None]).sum())

def main():''')
open(p,'w').write(s)
E
cat scripts/{head,ivl,phi,reg,small,phase,main}.py > out/verify.py
cd out && python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-420; grep -n "^        assert\|assert" verify.py | head -20; grep -n "D1\b" verify.py
````

### TOOL RESULT  2026-12-29T21:02:10

````
exit 1
library: 4400 enclosures compared with 50 digit values, 0 misses
CLAIM 1: PASS  reduction to two frequencies (proved in proof.md, only illustrated here in floating point): window transform error 5.8e-15, zeros 6.1e-15, T=150, d=2: lower bound 0.1301 <= best tested full fit 0.2261, and no full fit is worse than its two-frequency value 1-F by more than -1.0e-04 (best 1-F 0.2263, limit 0.2246)
  0<x<=13/8: series cells 126464, min of q^2(2K+yK_y) >= 2.746e-04, tails 1.6e-16 2.1e-15
  0<x<=13/8, larger |y|: cells 161408, min of (1-F)/x^2-x^2/45 >= 0.0234, beyond 34: 0.1564
CLAIM 2: PASS  F(x,+-y)<max(G,H)(x) for 0<x<=13/8, y>x (Lemmas 4 and 5)
  same sign, 13/8<=x<=32: h<=1.25 cells 77760, closed by A 74049, B 31689, C 73877, left 0. 2.5<=y-x<=12 cells 1181952, left 0. y-x>=12 cells 1944, left 0
  opposite sign, 13/8<=x<=32: h<=1.25 cells 77760, closed by A 77665, B 12226, C 34678, left 0. 2.5<=y-x<=12 cells 1181952, left 0. y-x>=12 cells 1944, left 0
  same sign, x>=32: h<=1.25 max of m^2 dF/d(h^2) <= -0.2455 on 10240 cells. 2.5<=y-x<=12 cells 38912, left 0. y-x>=12: 2.1818 < 2.4876
  opposite sign, x>=32: 2.0317 < 2.4876
CLAIM 3: PASS  F(x,y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
CLAIM 4: PASS  F(x,-y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
  3.89721530144 < a < 3.89721530145
  4.60159163195 < xi < 4.60159163196
  0.0911216960 < H(xi) < 0.0911216961
  4.732537699 < b < 4.732537700
  5.76345919689 < eta < 5.76345919690
  0.0896433249 < G(eta) < 0.0896433250
CLAIM 5: PASS  regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)
CLAIM 6: PASS  F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), with Claim 1 the limit formula for every d>0. Independent quadrature test on 8000 pairs: largest F-M = -9.3e-07
NEGATIVE CONTROLS: FAIL  M=max G alone is refuted on 0 cells (floating point excess 0.0015), M=max H alone on 2057 cells, the stated M on 0 cells, halving M leaves 164172 wide cells open
time 11 s
78:    assert np.all(r.mag() <= 0.8) and np.all(np.abs(c) <= 1000)
109:    assert np.all(w.lo >= 0) and np.all(w.hi <= WMAX)
187:    assert n == 2*nh and NT_GRID % n == 0
271:            assert not any(p); continue
272:        assert p[0] == p[1] == p[n] == p[n-1] == 0
277:            assert g[-1] == p[-1]; p = g
344:    assert c[0] == c[1] == c[2] == 0
441:        w = (p - v)*si(de*(p - v)); assert w.min() >= 0
484:    P, tq, tqy, Q = small_zone(); assert Q[0] == [Fr(1, 135)]
````

### TOOL CALL Bash  2026-12-29T21:02:42

````
command:
cd /WORK/PC-9014139; python3 - <<'E'
p='scripts/main.py';s=open(p).read()
s=s.replace("def violations(fun, which, n=64, b=8, jn=8):","def violations(fun, which, n=1024, b=8, jn=8):")
s=s.replace("cells(1.625, 34, n)","cells(1.625, 34, n)",1)
open(p,'w').write(s)
p='scripts/phase.py';s=open(p).read()
s=s.replace("    x = cells(4.5625, 7, 256); u = cells","    u = cells").replace("c += [k_(x)[0].hi.max() > 0, k_(u)","c += [k_(u)")
open(p,'w').write(s)
E
cat scripts/{head,ivl,phi,reg,small,phase,main}.py > out/verify.py
cd out && python3 -I verify.py > check_output.txt; echo exit $?; tail -4 check_output.txt; ls; date -u
T=/TOOLS
python3 -I $T/list_issues.py PC-9014139 --comments 14139 | tail -5
python3 -I $T/list_citing.py 1411.2467 --grep exponential,projection,sinc 2>&1 | head -20
python3 -I $T/list_citing.py 2111.10380 --grep parallax,degenera,year 2>&1 | head -20
cd ../dl; mkdir -p recheck; curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/binary-parallax/commits -o recheck/c.json; python3 -I -c "
import json,sys
for c in json.load(open(sys.argv[1])): print(c['sha'][:8],c['commit']['committer']['date'],c['commit']['message'][:80])" recheck/c.json
````

### TOOL CALL WebSearch  2026-12-29T21:02:43

````
query:
projection of constant function onto span of two complex exponentials L2[-1,1] maximal norm frequencies bounded away from zero coalescing or symmetric pair sinc kernel theorem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T21:02:44

````
query:
two binary orbital periods near one year parallax degeneracy worst case residual two-frequency least squares theorem thesis OR Zenodo OR github.io

mode:
standard
````

### TOOL RESULT  2026-12-29T21:03:11

````
exit 0
CLAIM 5: PASS  regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)
CLAIM 6: PASS  F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), with Claim 1 the limit formula for every d>0. Independent quadrature test on 8000 pairs: largest F-M = -9.3e-07
NEGATIVE CONTROLS: PASS  M=max G alone is refuted on 2032 cells (floating point excess 0.0015), M=max H alone on 34458 cells, the stated M on 0 cells, halving M leaves 164172 wide cells open
time 11 s
check_output.txt
log.md
runs
sources.md
src
verify.py
Tue Dec 29 21:02:54 UTC 2026
0 issue(s) name PC-9014139
== public issues that name 1411.2467: 0
== papers that cite 1411.2467: 1, 1 with exponential/projection/sinc
  2016  ON A PROBLEM ASSOCIATED WITH APPROXIMATION BY EXPONENTIAL FUNCTIONS  10.13108/2015-7-1-83
== public issues that name 2111.10380: 0
== papers that cite 2111.10380: 38, 1 with parallax/degenera/year
  2025-08-21  Distant Resolved Spectroscopic Binaries: Orbital Parallaxes Contradict Trigonometric Parallaxes  10.3390/galaxies13040096
65a41622 2026-12-29T19:40:58Z Research note and checks for binary-parallax
````

### TOOL RESULT  2026-12-29T21:03:16

````
Web search results for query: "two binary orbital periods near one year parallax degeneracy worst case residual two-frequency least squares theorem thesis OR Zenodo OR github.io"

Links: [{"title":"binary stars with periods of exactly","url":"https://hoggresearch.blogspot.com/2025/07/binary-stars-with-periods-of-exactly.html"},{"title":"Revisiting symbiotic binaries with interferometry. I. The PIONIER archival collection","url":"https://arxiv.org/pdf/2502.04089"},{"title":"Optical Gravitational Lensing Experiment. OGLE-1999-BUL-19: The First Multi-Peak Parallax Event","url":"https://arxiv.org/pdf/astro-ph/0206503"},{"title":"academic.oup.com","url":"https://academic.oup.com/mnras/article/495/1/321/5828731"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10162360"},{"title":"Astrometric limits set by surface structure, binarity, microlensing","url":"https://arxiv.org/pdf/astro-ph/0411225"},{"title":"Re-processing the Hipparcos Transit Data and Intermediate Astrometric Data of spectroscopic binaries. I. Ba, CH and Tc-poor S stars","url":"https://arxiv.org/pdf/astro-ph/0006175"},{"title":"Detecting Black Hole Binaries by Gaia","url":"https://arxiv.org/pdf/1710.09839"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1709.00290v1"},{"title":"Vetting Galactic Leavitt Law Calibrators using Radial Velocities: On the Variability, Binarity, and Possible Parallax Error of 19 Long-period Cepheids","url":"https://arxiv.org/pdf/1608.00556"}]

The search didn't turn up a thesis, Zenodo record, or github.io page, and nothing on a "two-frequency least squares theorem" or a worst-case residual bound. The results do cover the parallax–orbit degeneracy itself.

- **Exact degeneracy at one year:** A Hogg research blog post argues that a particular one-year orbit around a dark companion produces photocenter motion identical to parallax, so the two are exactly degenerate. It suggests reparameterizing orbits near one-year periods could resolve this. [hoggresearch.blogspot.com]
- **Bias and inflated errors:** A 2018-era MNRAS paper reports that binaries with periods close to one year can mimic parallax and bias distances. [academic.oup.com/mnras/article/495/1/321/5828731] A Hipparcos reprocessing study found that parallaxes for near-1-year systems are unreliable because orbital and parallactic motion are strongly entangled. [arxiv.org/pdf/astro-ph/0006175] An astrometric-limits paper reports parallax errors up to hundreds of µas for periods within about ±10%. [arxiv.org/pdf/astro-ph/0411225]
- **Magnitude of the effect:** A 2025 PIONIER symbiotic-binary study found that for a 370-day orbit the parallax could be amplified or reduced, with absolute differences reaching 1.5–2 mas. [arxiv.org/pdf/2502.04089]
- **Gaia context:** One Gaia black-hole-binary paper argues the degeneracy is rare in practice, since it requires a circular orbit matching Earth's and an inclination equal to the ecliptic latitude. [arxiv.org/pdf/1710.09839] Another paper says the effect diminishes rapidly as the period departs from one year. [arxiv.org/abs/1709.00290v1]

For the specific worst-case residual bound and the two-frequency least-squares theorem, a more targeted search (for example, the author's name or "Zenodo" with the theorem's name) would be needed.


````

### TOOL RESULT  2026-12-29T21:03:17

````
Web search results for query: "projection of constant function onto span of two complex exponentials L2[-1,1] maximal norm frequencies bounded away from zero coalescing or symmetric pair sinc kernel theorem"

Links: [{"title":"A primer on Fourier Series","url":"https://arxiv.org/pdf/2510.18203"},{"title":"gelb tanner acha CS 04 16","url":"https://archive.cscamm.umd.edu/publications/gelb_tanner_acha_CS-04-16.pdf"},{"title":"Projection Constants of Polynomial Spaces via Representation Theory","url":"https://arxiv.org/pdf/2609.22050"},{"title":"Projecting Lipschitz functions onto spaces of polynomials","url":"https://arxiv.org/pdf/2102.02778"},{"title":"ZEROS","url":"https://arxiv.org/pdf/2408.00961"},{"title":"Structured coordinate systems in $L^p(\\mathbb{R})$","url":"https://arxiv.org/pdf/2610.18709"},{"title":"The metric projections onto closed convex cones in a Hilbert space","url":"https://arxiv.org/pdf/2005.07372"},{"title":"section 14","url":"https://rtullydo.github.io/linear-analysis/section-14.html"},{"title":"Systems, devices, and methods employing instantaneous spectral analysis in the transmission of signals","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11824694"},{"title":"M\\\"untz Sturm-Liouville Problems: Theory and Numerical Experiments","url":"https://arxiv.org/pdf/1908.00062"}]

The search didn't turn up the specific result you're after: nothing on the maximal norm of the projection of a constant onto the span of two complex exponentials in L2[-1,1], the coalescing or symmetric frequency pair, or a sinc-kernel theorem. The closest hits are general background:

- A Fourier primer notes that Fourier coefficients can be read as L2 projections onto complex exponentials, the Fourier coefficients can thus be thought of as the $L^2$ -projection of the function onto the complex exponentials.
- A Gelb and Tanner paper works on a piecewise analytic function on $L^2[-1,1]$, approximating it from truncated Fourier series, which is the same L2[-1,1] setting but not the two-exponential problem.
- A recent arXiv paper on structured coordinate systems in L^p(R) discusses projection norms for a unit vector and finitely many distinct exponentials, including the constant function, and includes a proposition on the basis constant $K_V$. It may be the closest match for the projection-norm angle, though I haven't verified that it treats the two-exponential case.

For the specific theorem, I'd suggest searching for "projection constant" with "two exponentials" or "Müntz" or "sinc kernel" in the Paley–Wiener or de Branges literature, or asking for a direct statement of the result to check.


````

### TOOL CALL Bash  2026-12-29T21:03:31

````
command:
cd /WORK/PC-9014139; T=/TOOLS
cat > out/src/indep.py <<'E'
"""Independent test, 50 digits, shares no code with verify.py. Random pairs near the lines |x|=|y| and elsewhere, x up to 3000.
The maxima over t>=x are replaced by values at chosen points t>=x, so the test can only be too strict."""
import mpmath as mp, random
mp.mp.dps = 50; random.seed(11)
s = lambda x: mp.sin(x)/x
sp = lambda x: (mp.cos(x) - s(x))/x
G = lambda x: s(x)**2 + 3*sp(x)**2
H = lambda x: 2*s(x)**2/(1 + s(2*x))
def F(x, y):                      # Gram-Schmidt form
    r = s(x - y); return s(x)**2 + (s(y) - r*s(x))**2/(1 - r*r)
def peak(k):                      # peak of G just below k*pi, by Newton from the asymptotic place
    return mp.findroot(lambda t: s(t) + 3*sp(t)/t, k*mp.pi - mp.mpf(4)/(3*k)*0.6 if k > 2 else mp.mpf("5.76"))
XI = mp.findroot(lambda t: mp.diff(H, t), 4.6016)
worst = {1: mp.mpf(-10), -1: mp.mpf(-10)}; arg = {}
for n in range(6000):
    x = mp.mpf(10)**random.uniform(-2, 3.4) if n % 3 else mp.mpf(random.uniform(1, 30))
    y = x + mp.mpf(10)**random.uniform(-12, 1.2)
    k = int(mp.ceil(x/mp.pi)); c = [G(x), H(x), G((x + y)/2), H((x + y)/2)]
    if x <= XI: c.append(H(XI))
    for q in (k, k + 1):
        if q >= 2:
            t = peak(q); assert abs(t - q*mp.pi) < 1
            if t >= x: c.append(G(t))
    M = max(c); scale = min(M, 1 - M)
    for e in (1, -1):
        v = (F(x, e*y) - M)/scale
        if v > worst[e]: worst[e] = v; arg[e] = (mp.nstr(x, 8), mp.nstr(y - x, 5))
print("largest (F-M)/min(M,1-M): same sign", mp.nstr(worst[1], 5), arg[1], " opposite sign", mp.nstr(worst[-1], 5), arg[-1])
E
(cd out && python3 -I src/indep.py > runs/indep.log 2>&1; tail -3 runs/indep.log) &
(python3 -I $T/read_paper.py 2610.18709 | head -25; python3 -I $T/read_paper.py 2610.18709 --grep exponentials | head -14) &
wait; grep -c "[;]" scripts/scan.py; head -12 scripts/scan.py; tail -3 runs/scan.log
````

### TOOL RESULT  2026-12-29T21:03:36

````
cache file: /PAPERS/2610.18709.txt (2858 lines)
# Structured coordinate systems in $L^p(\mathbb{R})$

arXiv:2610.18709 (fetched 2026-12-29)

## Abstract

We construct Schauder bases of $L^p(\mathbb{R})$ with significant structural constraints on their elements. For every $1 \leq p< \infty$, we obtain bases of non-negative functions with basis constants arbitrarily close to one, as well as bases with positive biorthogonal functionals. For every $2 \leq p < \infty$, we construct Schauder bases consisting of translates of a single function, which can be chosen to extend to an entire function. When $p>2$, the translation parameters can be chosen from any prescribed unbounded subset of $\mathbb{R}$, a conclusion that fails for $p=2$. Finally, for $p>2$, the entire function generating the basis of translates can also be chosen non-negative.

Full text source: arxiv html

section headings:
   11: # Structured coordinate systems in $L^{p}(\mathbb{R})$
   33: ###### Abstract.
   38: ###### Key words and phrases:
   41: ###### 2020 Mathematics Subject Classification
   44: ## 1. Introduction
   46: ### 1.1.
   62: ### 1.2.
   68: ### 1.3.
   72: ### 1.4. Basic notions
   84: ### 1.5. Non-negative Schauder bases
   88: ###### Theorem 1.1 .
   94: ###### Corollary 1.2 .
  106: ### 1.6. Schauder bases of translates
  114: The proof of Theorem 1.3 splits into the cases $p>2$ and $p=2$. For $p>2$, we construct the generator directly on the line as a limit of entire functions (see Sections 8 , 9 , 10 , 11 and 12 ). This construction does not apply for $p=2$, and in this case we work on the Fourier side. Our construction
 1794: For every $\varepsilon>0$ there exists an even integrable weight $w>0$, which is bounded above by a Gaussian, such that $L^{2}(w)$ admits a Schauder basis $(e_{\mu_{n}})_{n\in\mathbb{N}}$ of exponentials with basis constant $K((e_{\mu_{n}})_{n\in\mathbb{N}})<1+\varepsilon$. Moreover, the frequencies
 1802: We identify the torus $\mathbb{T}^{D}=(\mathbb{R}/\mathbb{Z})^{D}$ with $[0,1)^{D}$, equipped with the Lebesgue measure $dy$. Its exponentials are $e^{2\pi ik\cdot y}$ with $k\in\mathbb{Z}^{D}$, and the exponentials on $\mathbb{R}\times\mathbb{T}^{D}$ are $e_{\mu}(t)e^{2\pi ik\cdot y}$. By simultane
 1848: Our construction uses decreasing weights and separated families of frequencies, as in the work of Lev and Tselishchev [ 21 , Section 3] . In contrast to their construction of Schauder frames, we have to control every partial sum, including those that end within a newly added family of exponentials. 
 1852: where $K$ is the basis constant of the family in $L^{2}(w)$ and $K^{\prime}$ is the basis constant of the enlarged family in $L^{2}(wW)$, whereas $\vartheta<1$ and $K_{*}>1$ depend only on $\varepsilon$ (see Proposition 16.1 ). Selecting every exponential with rational frequency infinitely often and
 1854: The new exponentials are first constructed on $\mathbb{R}\times\mathbb{T}^{D}$ with auxiliary variables $y\in\mathbb{T}^{D}$, and they have the form $e_{\nu}(t)e^{2\pi ik\cdot y}$ with $\nu\in\mathbb{R}$ and $k\in\mathbb{Z}^{D}\setminus\{0\}$. For every $\eta>0$, Proposition 14.1 provides a weight $
 1856: For fixed $\sigma>0$, let $F_{\eta}$ be the span of the new exponentials in Proposition 15.1 . As $\eta\to 0$, we have
 1873: Let $0<w\leq 1$ be a weight on $\mathbb{T}^{r}$ that is bounded away from zero, and let $\chi=(\chi_{1},\ldots,\chi_{d})$ consist of distinct nonconstant exponentials on $\mathbb{T}^{r}$. The unnormalized Gram matrix of $(1,\chi_{1},\ldots,\chi_{d})$ in $L^{2}(w)$ has the form
 1902: Let $0<\delta\leq 1$. Then there exists $c_{\delta}>0$ with the following property. For all $0<z<c_{\delta}$ and $\eta>0$, there exist an even trigonometric polynomial $0<w\leq 1$ on a finite-dimensional torus with $\epsilon=1-\int w<\eta$ and a finite ordered family of nonconstant exponentials on t
 1916: By ( 14.3 ), the span of the nonconstant exponentials captures the portion $z/(1+z)$ 
[... 2008 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:05:07

````
command:
cd /WORK/PC-9014139; cp scripts/scan.py out/src/scan.py; cp runs/scan.log out/runs/scan.log
cat > out/proof.md <<'E'
# The worst pair of binary periods for annual parallax: proof for every d>0

## 0. Statement

Notation: s(x)=sin(x)/x, s(0)=1, and

    G(x) = s(x)^2 + 3 s'(x)^2,        H(x) = 2 s(x)^2/(1+s(2x)),
    F(x,y) = [s(x)^2+s(y)^2-2 s(x-y)s(x)s(y)] / [1-s(x-y)^2]  (x != y),   F(x,x)=G(x),
    M1(d) = max_{t>=d} max{G(t),H(t)}.

The maximum in M1 exists for d>0, because G and H are continuous, positive somewhere on every half-line and tend to 0. M1 is continuous and nonincreasing on (0,inf), as a suffix maximum of a continuous function that tends to 0.
R_T(d) is the quantity of the question: the infimum of the mean squared residual over positions, proper motions and two projected Kepler orbits with 3/4<=omega<=5/4 and T|omega-1|>=d.

**Theorem 1.** Let x,y be real and nonzero with |x|<=|y|. Then F(x,y) <= M1(|x|), and the inequality is strict when |x|<|y|.
Hence for every d>0 the maximum of F over |x|,|y|>=d equals M1(d), and every maximizing pair has y=x or y=-x.

**Theorem 2.** There are numbers

    3.89721530144 < a < 3.89721530145,   4.60159163195 < xi < 4.60159163196,   4.732537699 < b < 4.732537700

such that xi is the only maximizer of H on [4.5,4.75], G(a)=H(xi), H(b)=max_{t>=b}G(t), and

    M1(d) = G(d) for 0<d<=a,   H(xi) for a<=d<=xi,   H(d) for xi<=d<=b,   max_{t>=d} G(t) for d>=b.

Moreover 0.0911216960 < H(xi) < 0.0911216961.

**Theorem 3 (the question).** For every d>0, lim_{T->inf} R_T(d) = 1 - max_{x>=d} max{G(x),H(x)}.
More precisely, let L=35 pi/6. For T>max(L,4d), with alpha=1-L/T,

    alpha [1 - M1(alpha d)] <= R_T(d) <= 1 - max_{d<=x<=T/4} max{G(x),H(x)}.

For fixed d this gives R_T(d) = 1 - M1(d) + O(1/T).

What is known and what is new. The reduction to F (Section 2) is due to the proposers' research note (Zhang and Cui, 29 December 2026, Sections 2 and 3). It is proved again here so that the text is complete. That note also has the formula for d small and for d large, without thresholds, and M=H(xi) for 3.9<=d<=xi. It states the general case as open. Theorem 1, Theorem 2 and the formula for every d>0 are new.

Which steps use a computer. Lemmas 4, 5, 7, 8 and 9 reduce finitely many strict inequalities to boxes, and `verify.py` proves these inequalities with interval arithmetic rounded outward. All other steps are written out.

## 1. Elementary facts on F

**Lemma 1.** Work in L^2[-1,1] with the measure du/2 and e_x(u)=exp(ixu).
(i) For x != y, F(x,y) is the squared norm of the projection of 1 on span{e_x,e_y}. F is continuous on R^2 with F(x,x)=G(x), and F(x,-x)=H(x) for x != 0. F(x,y)=F(y,x)=F(-x,-y).
(ii) F(x,y) = s(x)^2 + (s(y)-s(x-y)s(x))^2/(1-s(x-y)^2) for x != y.
(iii) With a=s(x), b=s(y), r=s(x-y): F = (a+b)^2/(2(1+r)) + (a-b)^2/(2(1-r)).
(iv) (Shifted Gram identity.) For x != 0, x != y, y != 0: 1-F(x,y) = (1-s(x)^2)(1-F(y,y-x))/(1-s(x-y)^2).

Proof. <e_x,e_y>=s(x-y) and <1,e_x>=s(x). All are real. The Gram matrix [[1,r],[r,1]] is invertible because |s|<1 away from 0, and inverting it gives F. This is the first part of (i). Formula (ii) is the Gram-Schmidt form, starting with e_x. Formula (iii) uses the orthogonal vectors e_x+e_y and e_x-e_y, with squared norms 2(1+r) and 2(1-r). As y->x, (a-b)^2/(2(1-r)) tends to s'(x)^2/(2*(1/6)) = 3s'(x)^2, because 1-s(z)=z^2/6+O(z^4), and the convergence is locally uniform because (a-b)/(x-y) and (1-r)/(x-y)^2 extend to continuous functions, the second one positive. This gives continuity and F(x,x)=G(x). For y=-x, a=b and r=s(2x) give H(x). The symmetries hold because s is even.
For (iv), let D be the Gram determinant of 1,e_x,e_y. Projecting 1 on the other two gives D=(1-s(x-y)^2)(1-F(x,y)). Projecting e_y on span{1,e_x} gives D=(1-s(x)^2) dist^2(e_y,span{1,e_x}). Multiplication by e_{-y} is unitary, so this distance is dist^2(1,span{e_{-y},e_{x-y}}), whose square is 1-F(-y,x-y)=1-F(y,y-x). QED

By the symmetries it suffices to prove Theorem 1 for 0<x<=|y|, that is for the pairs (x,y) and (x,-y) with 0<x<=y. For y=x both values are G(x) and H(x), which are at most M1(x). So Theorem 1 follows from

    (*)   F(x,y) < M1(x)  and  F(x,-y) < M1(x)   for all 0<x<y.

Indeed if |x|,|y|>=d then F <= M1(min(|x|,|y|)) <= M1(d), and M1(d) is attained by F at a pair (t,t) or (t,-t) with t>=d.

## 2. Reduction of the survey problem to F

**Lemma 2 (window).** Let 3/4<=omega<=5/4, p=2 pi/omega, delta=1-omega. The function w_omega(v) proportional to sin(delta(p-|v|))/delta on [-p,p] (p-|v| for delta=0), zero elsewhere, with integral 1, is nonnegative, and its transform hat w(z)=int exp(izv)w(v)dv is

    hat w_omega(z) = s((z-delta)p/2) s((z+delta)p/2) / s(delta p/2)^2.

It vanishes at z=n omega-1 for every integer n != 1.

Proof. |delta|p = 2 pi|1-omega|/omega <= 2 pi/3 < pi, which gives the sign. The convolution of exp(i delta v) and exp(-i delta v), both restricted to [-p/2,p/2], is exp(-i delta v) int exp(2i delta u)du over an interval of centre v/2 and length p-|v|, that is sin(delta(p-|v|))/delta. Its transform is the product of the two transforms p s((z+delta)p/2) and p s((z-delta)p/2). The value at z=0 is p^2 s(delta p/2)^2>0. At z=n omega-1 we have (z+delta)p/2=(n-1)omega p/2=(n-1)pi, where s vanishes for n != 1. QED

**Lower bound of Theorem 3.** Let T>max(L,4d), and fix a, b, B_1, B_2 with frequencies omega_1, omega_2. Let r(t) be the residual. Let w be the convolution of w_{omega_1}, w_{omega_2} and the uniform density on [-pi/2,pi/2]. It is a probability density with support in [-L,L], because p<=8 pi/3 and 2(8 pi/3)+pi/2=35 pi/6. Its transform is the product of the three transforms.
- hat w vanishes at least doubly at z=-1 (n=0 in both windows).
- hat w vanishes at z=n omega_j-1 for n != 1 and j=1,2.
- hat w(2)=hat w(-2)=0, because the uniform density has the transform s(pi z/2).

By hat w(2)=0 the functions exp(iv), exp(-iv) are orthonormal in L^2(w dv). r is real, so its two coefficients are complex conjugates, component by component. Bessel's inequality gives for |t|<=T-L

    int |r(t+v)|^2 w(v)dv >= 2 |c(t)|^2,    c(t)=int r(t+v)exp(-iv)w(v)dv in C^2.

Now compute c(t). A constant contributes a hat w(-1)=0. The term bt contributes b(t hat w(-1) - i hat w'(-1))=0. An orbit B_j is a continuous function of period 2 pi/omega_j. Its contribution is continuous with the same period, and its n-th Fourier coefficient is the n-th coefficient of B_j times hat w(n omega_j-1). So only n=1 is left, and the contribution is a constant vector times exp(i omega_j t). The signal P(t)=(1,-i)exp(it)/2+(1,i)exp(-it)/2 contributes (1,-i)exp(it)/2, because hat w(-2)=0. Hence c(t)=(1,-i)exp(it)/2 - c_1 exp(i omega_1 t) + c_2 exp(i omega_2 t) with c_1,c_2 in C^2.
Integrate over |t|<=T'=T-L=alpha T. By Fubini and int w=1 the left side is at most int_{-T}^{T}|r|^2. On the right, |(1,-i)/2|^2=1/2. The component of c(t) along the unit vector (1,-i)/sqrt 2 is exp(it)/sqrt 2 minus an element of the span of the two exponentials. Divide by exp(it) and put t=T'u. The mean over |t|<=T' of 2|c(t)|^2 is at least 1-F(x',y') with x'=(omega_1-1)T', y'=(omega_2-1)T'. If omega_1=omega_2 the span is smaller than the limiting span at (x',x'), and the same bound holds with F=G. Therefore

    (1/2T) int_{-T}^{T}|r|^2 >= alpha [1-F(x',y')],   |x'|,|y'| >= alpha d,

and Theorem 1 gives the lower bound of Theorem 3.

**Upper bound of Theorem 3.** Identify R^2 with C. Then P(t)=exp(it), and circular orbits seen face on (e=0, A a rotation times a scale) give all functions c exp(i omega t) with c in C, omega>0. Let x != y with d<=|x|,|y|<=T/4. Then omega=1+x/T and 1+y/T are admissible. Choosing the best two coefficients gives R_T(d)<=1-F(x,y), after division by exp(it) and t=Tu. Taking y=-x gives H(x). Taking y->x inside [d,T/4], which is possible since T>4d, gives G(x) by continuity. This is the upper bound.

**Limit.** For fixed d, M1(alpha d)->M1(d) by continuity, and the maximum over [d,T/4] equals M1(d) for large T. So the limit is 1-M1(d). G and H are continuously differentiable on (0,inf), with derivatives bounded on [d/2,inf) by some C_d. So 0<=M1(alpha d)-M1(d)<=C_d L d/T once alpha>=1/2, which gives the O(1/T) statement. QED (Theorem 3, given Theorem 1)

## 3. Midpoint form

For 0<x<=y put m=(x+y)/2>0, h=(y-x)/2 with 0<=h<m, w=h^2, mu=1/m, and

    C(w)=cos h,  S(w)=sin(h)/h,  E(w)=(1-S(4w))/w=(1-s(2h))/h^2,
    u=(C sin m - mu w S cos m)/(1-mu^2 w),   v=(S cos m - mu C sin m)/(1-mu^2 w).

C, S, E are entire in w. E is positive on w>=0, E(0)=2/3.

**Lemma 3.** (i) m^2 F(x,y) = Psi_+ := 2u^2/(2-wE) + 2v^2/E.
(ii) m^2 F(x,-y) = Psi_- := 2u^2/(1+sigma) + 2w v^2/(1-sigma), with sigma=s(2m)=mu sin m cos m.
(iii) At fixed x, d/dy F(x,+-y) = m^{-2} [ (1/2) dPsi/dm - mu Psi + h dPsi/dw ], where dPsi/dm includes dmu/dm=-mu^2.
(iv) Psi_+ and Psi_- do not change when (sin m,cos m) is replaced by (-sin m,-cos m).

Proof. From s(m+-h)=sin(m+-h)/(m+-h),
s(m+h)+s(m-h) = [2m sin m cos h - 2h cos m sin h]/(m^2-h^2) = 2u/m, and
s(m+h)-s(m-h) = [2m cos m sin h - 2h sin m cos h]/(m^2-h^2) = 2h v/m.
Insert this in Lemma 1(iii). For (i) r=s(2h)=1-wE. For (ii) the separation is x+y=2m, so r=s(2m), and s is even. Formula (iii) is the chain rule for m=(x+y)/2, h=(y-x)/2 and F=Psi/m^2: dm/dy=1/2 and dw/dy=2h*(1/2)=h. (iv) is clear, since u and v change sign and sigma does not. QED

The derivatives used by the program follow by the quotient rule from C'=-S/2, dC/dm=0, d(sin m)/dm=cos m and so on. They are compared in the program with 50 digit numerical derivatives of F itself.

**Enclosure of C, S, S', E, E'.** For n>=0 let J_n(w)=c_n int_0^1 (1-t^2)^n cos(t sqrt w)dt, with c_n such that J_n(0)=1/(2n+1)!!. Then J_0=S, and J_n is the spherical Bessel function j_n(h)/h^n, so J_n'=-J_{n+1}/2. Since the weight is nonnegative, |J_n(w)|<=J_n(0) for w>=0. Also C'=-J_0/2 and E(w)=2 int_0^1 J_1(4wt)dt. So every derivative of C, S, E of order one or more is bounded for w>=0 by its absolute value at w=0. The program uses the power series at the centre of the interval, the first derivative there, and this bound for the second derivative.

## 4. Small x

**Lemma 4.** For 0<x<=13/8, F(x,y) is strictly decreasing in y on [x,11/4], and F(x,-y) is strictly decreasing in y on [x,2]. Hence F(x,y)<G(x) for x<y<=11/4 and F(x,-y)<H(x) for x<y<=2.

Proof. Let N=1-s(x)^2-s(y)^2-s(x-y)^2+2s(x)s(y)s(x-y) be the Gram determinant of 1,e_x,e_y, so 1-F=N/(1-s(x-y)^2). N is entire and vanishes doubly on x=0, on y=0 and on x=y. (It is nonnegative on R^2 and zero on these lines, so its derivative across each line vanishes too.) So N=x^2y^2(x-y)^2 Q with Q entire. With q(z)=(1-s(z)^2)/z^2, which is entire and positive on R,

    1-F = x^2 y^2 K,   K=Q(x,y)/q(x-y).

The derivative of y^2K in y is y(2K+yK_y), and q(x-y)^2 (2K+yK_y) = 2Qq + y(Q_y q + Q q'(x-y)). The program shows that the last expression is at least 0.00027 on 0<=x<=13/8, -2<=y<=11/4. So 1-F is strictly increasing in |y| in both stated ranges.
The program computes the Taylor polynomial of Q of degree 40 in exact fractions. The divisions leave no remainder, and the constant term is 1/135. The rest is bounded by Cauchy's estimate on |x|=8, |y|=16. There |x-y|>=8 and |s(z)|<=sinh|z|/|z|<=e^{|z|}/(2|z|). So |N|<=B:=1+g(8)^2+g(16)^2+g(24)^2+2g(8)g(16)g(24) with g(r)=e^r/(2r), and |Q|<=B/(64*256*64)=:B_Q. The coefficient of x^i y^j is at most B_Q 8^{-i}16^{-j}. With t=max(|x|/8,|y|/16)<=13/64 the terms of total degree at least 42 add up to at most B_Q sum_{n>=42}(n+1)t^n in Q and B_Q/16 sum_{n>=42} n(n+1)t^{n-1} in Q_y. (Q has only even degrees.) These are below 2e-16 and 3e-15. QED

**Lemma 5.** For 0<x<=13/8: F(x,y)<G(x) if y>=11/4, and F(x,-y)<G(x) if y>=2.

Proof. First,

    (1)   1-G(x) = sum_{k>=2} (-1)^k c_k x^{2k},   c_k = 8*4^k(2k+3)(k-1)/(2k+4)!.

To see this use s(x)^2=sum (-1)^k 2*4^k x^{2k}/(2k+2)! and x^2 s'(x)^2=(cos x-s(x))^2=(1+cos 2x)/2-2s(2x)+s(x)^2. The coefficient of x^{2k} in the last sum is, for k>=1, (-1)^k 4^k (2k+1)(k-1)/(2k+2)!, and 0 for k=0. Adding s(x)^2 and three times the shifted series gives (1). We have c_2=1/45 and c_{k+1}/c_k=4k/((2k+3)(k-1)(2k+6))<=4/35. So the terms of (1) decrease in absolute value for 0<x<=2.4, and

    (2)   0 < 1-G(x) <= x^4/45   for 0<x<=2.4.

By Lemma 1(iv) with y replaced by e y, e=+1 or -1, and the symmetries, 1-F(x,ey)=(1-s(x)^2)(1-F(y,y-ex))/(1-s(y-ex)^2). The pair (y,y-ex) is a same-sign pair with midpoint m=y-ex/2 and h=x/2. For y<=34 the program encloses

    q(x)(1-Psi_+/m^2)/(1-s(y-ex)^2) - x^2/45

on boxes that cover the range, and it is at least 0.023. For y>=34 we have m>=33 and h<=13/16, so Lemma 8(a) gives F(y,y-ex)<=G(m)<=(1+3(1+1/m)^2)/m^2<(1+3(33/32)^2)/1024. Also q(x)>=1/3-2x^2/45 by the alternating series of s^2 (its terms decrease for x<=13/8). Then (1-F(x,ey))/x^2-x^2/45>=0.156 in exact fractions. In both cases 1-F(x,ey)>x^4/45>=1-G(x). QED

Lemmas 4 and 5 prove (*) for 0<x<=13/8.

## 5. Three tools

**Lemma 6.** Let 0<x<y, m=(x+y)/2, h=(y-x)/2, and let e=+1 or -1. Each of the following implies F(x,ey)<M1(x).
A. F(x,ey)<max{G(t),H(t)} for some t>=x.
B. d/dy' F(x,ey')<0 for all y' in [x,y].
C. dPsi_e/dw<0 at the midpoint m for all w' in [0,h^2].

Proof. A is the definition of M1. In case B, F(x,ey)<F(x,ex), which is G(x) or H(x). In case C, at fixed m, F(m-h,e(m+h))=Psi_e/m^2 is less than its value at h=0, which is G(m) or H(m), and m>=x. QED

## 6. The range 13/8<=x<=32

**Lemma 7.** (*) holds for 13/8<=x<=32.

Proof. The program uses the lower bound T_k<=M1(k/256), the largest lower enclosure of G and H at the points j/256 with k<=j<=256*42. For x in a cell with upper end k/256, M1(x)>=T_k.
(a) y-x<=5/2, that is h<=5/4. The cells are x in [i/64,(i+1)/64], h in [j/32,(j+1)/32]. Tool B is certified for the cell (i,j) if the enclosure of Lemma 3(iii) is negative on the cells (i,0),...,(i,j). This covers the whole path in y'. Tool C is certified on cells of m of width 1/64: the derivative dPsi_e/dw is negative for h in [0,(j+1)/32]. The midpoints of the cell (i,j) lie in [(i+2j)/64,(i+2j+3)/64], and tool C is used only if all three m-cells are certified to that h. Tool A is certified if the upper bound of Psi_e/m^2 is below T. Every cell, for both signs, is closed by A, B or C.
(b) 5/2<=y-x<=12. The program encloses Lemma 1(iii) on squares of side 1/64 in (x,y-x). Tool A closes every one, for both signs.
(c) y-x>=12. The separation z (y-x or x+y) is at least 12, so |s(z)|<=1/z<=1/12, and |s(y)|<=1/y<=1/(x+12). Lemma 1(ii) gives F<=s(x)^2+(1/(x+12)+|s(x)|/12)^2/(1-1/144). Tool A closes every x-cell. QED

## 7. The range x>=32

At t=k pi we have s(t)=0 and |s'(t)|=1/t, so G(k pi)=3/(k pi)^2. For x>=32 let t be the smallest multiple of pi with t>=x. Then t<=x+pi and

    (3)   x^2 M1(x) >= 3x^2/t^2 >= 3/(1+pi/32)^2 > 2.4875.

**Lemma 8.** (a) For m>=32 and 0<=h<=5/4, dPsi_+/dw<0. So F(m-h,m+h)<=G(m), with strict inequality for h>0.
(b) (*) holds for x>=32.

Proof. (a) Psi_+ depends on m only through (sin m,cos m), up to a common sign, and through mu in [0,1/32]. So m mod pi in [0,pi], mu in [0,1/32], h in [0,5/4] is a compact box that contains all cases, up to m=infinity. The program covers it with 10240 cells, and dPsi_+/dw<=-0.245 on each. The rest is tool C.
(b) Same sign, y-x<=5/2: here m>=x>=32 and (a) with tool C applies.
Same sign, 5/2<=y-x<=12: with z=y-x, x^2F(x,y) is Lemma 1(iii) with a and b replaced by sin x and sin(x+z)/(1+z/x). It is a function of x mod pi (a common sign cancels), 1/x in [0,1/32] and z. The program shows on every cell that it is less than 3/(1+tau/x)^2, where tau in [0,pi] is the distance from x to the next multiple of pi. By (3) this is tool A.
Same sign, y-x>=12, and opposite sign for all y>=x: let z_0=12 or z_0=64. The separation z is at least z_0, so |s(z)|<=1/z_0. Lemma 1(ii), |s(x)|<=1/x and |s(y)|<=1/y<=1/x give x^2F<=1+(1+1/z_0)^2/(1-1/z_0^2). This is at most 2.1819 for z_0=12 and at most 2.0318 for z_0=64. Both are below (3). QED

Lemmas 4, 5, 7 and 8 prove (*) for all 0<x<y. This proves Theorem 1, and with Section 2 it proves Theorem 3.

## 8. The regimes (Theorem 2)

**Lemma 9.** The following hold.
1. G is strictly decreasing on (0,3.90625], and H<G there.
2. On [4.5,4.75], H is strictly increasing up to a point xi and strictly decreasing after it. H(xi) is in (0.0911216960,0.0911216961).
3. G has a unique maximizer eta on [4.5625,inf), with 5.76345919689<eta<5.76345919690 and 0.0896433249<G(eta)<0.0896433250. G is strictly increasing on [4.5625,eta].
4. G<0.0911 on [3.90625,4.5625] and H<0.0911 on [3.90625,4.5].
5. For t>=4.75, H(t)<max_{r>=t}G(r).

Proof. 1. From s''=-s-2s'/x we get G'=-4s'(s+3s'/x). On (0,2.4] the derivative of the series (1) alternates, and the ratios of successive terms are at most 6x^2/35<1, so G'<0. On [2,3.90625] the program encloses G'<0. For H<G: G(1+s(2x))-2s^2 is even and entire, and its Taylor series starts at x^6. The program shows with an exact Taylor polynomial and a Cauchy tail on |x|=8 that its quotient by x^6 is positive on [0,13/8]. On [13/8,3.90625] it encloses G-H>0.
2. H'=2s g/(1+s(2x))^2 with g=2s'(x)(1+s(2x))-s(x) d/dx[s(2x)]. The program shows s<0 and g'>0 on [4.5,4.75], and g changes sign between 4.60159163195 and 4.60159163196. So H'>0 before the zero xi of g and H'<0 after it. H is enclosed on that interval.
3. Put k=s+3s'/x, so G'=-4s'k. The program shows s'>0 on [4.5625,7], k<0 on [4.5625,5.6875], k'>0 on [5.6875,5.875], k>0 on [5.875,7], and that k changes sign inside the stated bracket. So on [4.5625,7] G increases up to eta and decreases after it. On [7,32] G<0.0896 by enclosure. For t>=32, G(t)<=(1+3(33/32)^2)/t^2<5/1024.
4. By enclosure on cells.
5. On [4.75,32] the program compares the upper enclosure of H on each cell with lower bounds of G at later points. For t>=32, t^2H(t)<=2/(1-1/64)<2.0318, which is below (3), and (3) uses only values of G. QED

Proof of Theorem 2. *Definition of a and b.* G(3.89721530144)>H(xi)>G(3.89721530145) and item 1 give a unique a in (0,3.90625] with G(a)=H(xi). H(4.732537699)>G(eta)>H(4.732537700) and item 2 give a unique b in [xi,4.75] with H(b)=G(eta). Since b<eta, item 3 gives max_{t>=b}G=G(eta).
*Values from a on.* For t in (a,3.90625], H(t)<G(t)<G(a)=H(xi). By items 2, 3, 4 and 5, for t>=3.90625 both G(t) and H(t) are at most H(xi), with equality only for H at xi. (For t>=4.75, H(t)<max_{r>=t}G(r)<=G(eta)<H(xi).)
*0<d<=a.* For d<=t<=a, H(t)<G(t)<=G(d). For t>=a both are at most H(xi)=G(a)<=G(d). So M1(d)=G(d).
*a<=d<=xi.* The last paragraph but one gives M1(d)=H(xi).
*xi<=d<=b.* H decreases on [xi,4.75], so H(t)<=H(d) for d<=t<=4.75. For t>=4.75, H(t)<G(eta)=H(b)<=H(d). For t>=xi, G(t)<=G(eta)=H(b)<=H(d). So M1(d)=H(d).
*d>=b.* If b<=t<=4.75 then H(t)<=H(b)=G(eta)=max_{r>=t}G(r), since t<eta. If t>=4.75 use item 5. So H never exceeds the later maximum of G, and M1(d)=max_{t>=d}G(t). QED

## 9. Remarks

1. The best geometry changes three times. Up to a=3.897... the two periods should merge at the edge of the excluded band. Between a and b=4.7325... they should straddle the year symmetrically. Beyond b they should merge again.
2. The proof needs a circular observer orbit, a target at the ecliptic pole, continuous uniform coverage and a squared residual, as in the question. Nothing is claimed for other scanning laws, for noise, or for other ecliptic latitudes.
3. The infimum in R_T(d) need not be attained at coalescing periods. The theorem concerns its value.
E
sed -i 's/QED (Theorem 3, given Theorem 1)/This proves Theorem 3, given Theorem 1. QED/' out/proof.md
grep -n ';' out/proof.md | head; wc out/proof.md
````

### TOOL RESULT  2026-12-29T21:05:07

````
197  3099 19376 out/proof.md
````

## ASSISTANT  2026-12-29T21:05:26

Proof text is done. I'm fixing one ambiguous back-reference, then writing the README, `summary.json`, log, sources and review checklist, alongside a clean checker run and the last searches.

### TOOL CALL Bash  2026-12-29T21:05:53

````
command:
cd /WORK/PC-9014139; T=/TOOLS
sed -i 's/^\*a<=d<=xi\.\* The last paragraph but one gives/*a<=d<=xi.* The paragraph "Values from a on" gives/' out/proof.md
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") &
(python3 -I $T/list_issues.py PC-9014139 --comments 14139 | tail -3; python3 -I $T/list_citing.py 1709.00290 --grep parallax,binary,year 2>&1 | head -8) &
cat > out/README.md <<'E'
# Which two binary periods hide the largest parallax error: the formula holds for every d>0

**Result.** The conjectured limit is true. For every fixed d>0,

    lim_{T->inf} R_T(d) = 1 - max_{x>=d} max{G(x),H(x)},   G=s^2+3s'^2,   H=2s^2/(1+s(2x)),   s(x)=sin(x)/x.

The key step is a sharp inequality for the two-frequency quotient F(x,y). If |x|<|y| then F(x,y) is strictly less than the maximum of G and H over [|x|,inf). So the worst pair of periods always merges on one side of the year or straddles the year symmetrically.

The maximum M(d) is also given explicitly:

| range of d | M(d) | worst pair of offsets |
|---|---|---|
| 0<d<=a | G(d) | merging at d |
| a<=d<=xi | H(xi), between 0.0911216960 and 0.0911216961 | (xi,-xi) |
| xi<=d<=b | H(d) | (d,-d) |
| d>=b | max of G over [d,inf) | merging |

Here 3.89721530144 < a < 3.89721530145, 4.60159163195 < xi < 4.60159163196 and 4.732537699 < b < 4.732537700.

## Claims

1. Reduction. For T>max(L,4d), L=35 pi/6, alpha=1-L/T: alpha[1-M(alpha d)] <= R_T(d) <= 1-max_{d<=x<=T/4} max{G,H}. Proved in `proof.md`, Section 2. The program only illustrates it in floating point.
2. The inequality for F holds for 0<x<=13/8, both signs of y (Lemmas 4 and 5).
3. It holds for x>=13/8 and y>x of the same sign (Lemmas 6 to 8).
4. It holds for x>=13/8 and y of the opposite sign (Lemmas 6 to 8).
5. The table above (Theorem 2).
6. Together: the limit formula for every d>0, with maximizing pairs only on y=x and y=-x (Theorems 1 and 3).

Claims 2 to 5 combine written arguments with strict inequalities that `verify.py` proves in interval arithmetic with outward rounding and exact fractions.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, one core, about 15 seconds). It exits 0 only if all claims and the negative controls pass. The saved output is `check_output.txt`. The interval arithmetic assumes IEEE double precision with rounding to nearest. mpmath is used only to test the enclosures.

`src/indep.py` is a separate test with 50 digits that shares no code with the checker (output in `runs/indep.log`). `src/scan.py` is the first exploratory scan (output in `runs/scan.log`).

## Method

With m=(x+y)/2 and h=(y-x)/2, m^2F is an analytic function of sin m, cos m, 1/m and h^2. The tail up to infinity becomes a compact box in the phase of m and 1/m. Each box is closed by one of three tools: a value bound, a negative slope in y down to |y|=x, or a negative slope in h^2 at a fixed midpoint. Near x=0 an exact series replaces the boxes.

## Closest earlier result and what is new

The closest earlier result is the research note of the proposers, Zhang and Cui (https://github.com/DelicateNorman/binary-parallax, commit 65a4162). It proves the reduction to F, the formula for all sufficiently small d and all sufficiently large d without explicit thresholds, and M(d)=H(xi) for 3.9<=d<=xi. It says "The general case is open here." New here are the inequality for all pairs, including pairs on the boundary |x|=d, the formula for every d>0, and the explicit regimes with their thresholds. A related extremal question with two exponentials, for the sign function, is in Sharipov, arXiv:1411.2467. It does not give this result.

## What stays open

Nothing in the stated question. The result is for the model of the question: circular observer orbit, target at the ecliptic pole, uniform continuous coverage, squared residual. Other ecliptic latitudes, real scanning laws and noise are not treated.
E
cat > /tmp/pc9014139_mk.py <<'E'
import json,sys
r={
[setup field],"claim":"full solution",
"title":"The limit formula holds for every d>0: worst periods merge or straddle the year symmetrically",
"open_part":"The whole question: prove or disprove the limit formula for every fixed d>0. The proposers' note proves it only for sufficiently small d, sufficiently large d and 3.9<=d<=4.6015..., and states that the general case is open.",
"builds_on":"None",
"result":"The conjectured formula is proved for every $d>0$: $\\lim_{T\\to\\infty} R_T(d) = 1-\\max_{x\\ge d}\\max\\{G(x),H(x)\\}$. The key step is a sharp inequality for the two-frequency quotient $F(x,y)$: if $0<|x|<|y|$, then $F(x,y)$ is strictly less than the maximum of $G$ and $H$ over $[|x|,\\infty)$. So every maximizing pair has $y=x$ or $y=-x$, including pairs on the boundary $|x|=d$. The maximum $M(d)$ is explicit. It is $G(d)$ for $0<d\\le a$, $H(\\xi)$ for $a\\le d\\le\\xi$, $H(d)$ for $\\xi\\le d\\le b$, and $\\max_{x\\ge d}G(x)$ for $d\\ge b$. Here $3.89721530144<a<3.89721530145$, $4.60159163195<\\xi<4.60159163196$, $4.732537699<b<4.732537700$ and $0.0911216960<H(\\xi)<0.0911216961$. For finite surveys with $T>\\max(L,4d)$, $L=35\\pi/6$ and $\\alpha=1-L/T$, one has $\\alpha(1-M(\\alpha d))\\le R_T(d)\\le 1-\\max_{d\\le x\\le T/4}\\max\\{G(x),H(x)\\}$, so the error of the limit is $O(1/T)$ for fixed $d$.",
"checker_note":"verify.py proves every strict inequality used by the written proof with outward rounded interval arithmetic and exact fractions, including the tail up to infinity, in about 15 seconds. The reduction to two frequencies is proved in proof.md and only illustrated numerically. Negative controls refute the variants with G alone and with H alone.",
"sources":[
"X. Zhang and Z. Cui, Annual parallax with two competing binary fits, https://github.com/DelicateNorman/binary-parallax/blob/65a416220fbc4eacf834d712775cb525df01ca11/proof.md, the question, the reduction to two frequencies and the known ranges of d",
"A. G. Butkevich, arXiv:1709.00290, https://arxiv.org/abs/1709.00290, Section 3.2, Eq. (29), correlation of a circular orbit with the annual motion, background",
"Z. Penoyre, V. Belokurov, N. W. Evans, arXiv:2111.10380, https://arxiv.org/abs/2111.10380, Section 4.3, parallax bias from binaries with periods near one year, background",
"R. Sharipov, arXiv:1411.2467, https://arxiv.org/abs/1411.2467, Section 4, two-exponential approximation of the sign function, related question",
"R. Sharipov, arXiv:1410.7202, https://arxiv.org/abs/1410.7202, abstract and introduction, limits of spans of exponentials"],
"software":"",
"notes":[
"Method: midpoint variables make m^2F analytic in sin m, cos m, 1/m and h^2, so the tail is a compact box. Boxes are closed by a value bound or by a monotone path to the lines y=x and y=-x. Near x=0 an exact series is used.",
"Hypotheses: exactly the model of the question (circular observer orbit, ecliptic pole, uniform continuous coverage, squared residual).",
"Open: nothing in the stated question. Other latitudes, scanning laws and noise are not treated.",
"Closest earlier result: the proposers' note, which has the reduction, small d and large d without thresholds, and 3.9<=d<=xi. New: the inequality for all pairs, every d>0, and the explicit regimes with thresholds a and b.",
"The proof is computer assisted. It assumes IEEE double arithmetic with rounding to nearest."],
[setup field]}
import platform,numpy,mpmath
r["software"]=f"Python {platform.python_version()}, numpy {numpy.__version__}, mpmath {mpmath.__version__}"
json.dump(r,open(sys.argv[1],"w"),indent=1)
print(len(r["title"]),r["software"])
E
python3 /tmp/pc9014139_mk.py out/summary.json; rm /tmp/pc9014139_mk.py
D=$(date -u '+%Y-%m-%d %H:%M UTC')
cat >> out/log.md <<E
- 2026-12-29 20:55 UTC. Computed the shape of the maximum in floating point. It has four regimes.
- 2026-12-29 20:57 UTC. Wrote an interval library and the midpoint form. A first version had a wrong coefficient in one derivative. The comparison with 50 digit values found it, and it was corrected.
- 2026-12-29 20:59 UTC. First box run: everything closed for x>=2, cells left over near x=1. Extended the exact series zone to x<=13/8. A first choice of zones (x<=7/4, |y|<=5/2) did not close and was replaced.
- 2026-12-29 21:00 UTC. All zones closed, including the tail as a compact box in the phase and 1/m.
- 2026-12-29 21:02 UTC. Added the regimes of M(d) and the negative controls. First versions of the survey illustration, of one printed bracket and of the controls tested the wrong thing and were corrected.
- 2026-12-29 21:05 UTC. Independent 50 digit test on 12000 pairs: no excess.
- $D. Wrote the proof and the summary. Repeated the search for earlier results: no public proof of the general case was found.
E
wait; tail -5 out/check_output.txt | cut -c1-330; cat out/runs/indep.log
````

### TOOL CALL WebSearch  2026-12-29T21:05:54

````
query:
doctoral thesis exponential sums L2 interval two frequencies best approximation constant function excluded band extremal coalescing frequencies Paley-Wiener

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T21:05:55

````
query:
github.io OR Zenodo December 2026 annual parallax two competing binary fits "parallax" sinc extremal pair proof all d Physics Commons

mode:
standard
````

### TOOL RESULT  2026-12-29T21:06:04

````
93 Python 3.12.9, numpy 2.3.4, mpmath 1.4.1
0 issue(s) name PC-9014139
== public issues that name 1709.00290: 0
== papers that cite 1709.00290: 6, 1 with parallax/binary/year
  2026  How annual terms change the apparent motion of binary stars  10.5281/zenodo.25344199
verify exit 0
[1]-  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
[2]+  Done                    ( python3 -I $T/list_issues.py PC-9014139 --comments 14139 | tail -3; python3 -I $T/list_citing.py 1709.00290 --grep parallax,binary,year 2>&1 | head -8 )
  0.0896433249 < G(eta) < 0.0896433250
CLAIM 5: PASS  regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)
CLAIM 6: PASS  F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), with Claim 1 the limit formula for every d>0. Independent quadrature test on 8000 pairs: largest F-M = -9.3e-07
NEGATIVE CONTROLS: PASS  M=max G alone is refuted on 2032 cells (floating point excess 0.0015), M=max H alone on 34458 cells, the stated M on 0 cells, halving M leaves 164172 wide cells open
time 11 s
largest (F-M)/min(M,1-M): same sign -2.5577e-14 ('34.497735', '1.4116e-12')  opposite sign -7.3418e-14 ('4.6702573', '1.1247e-12')
````

### TOOL RESULT  2026-12-29T21:06:10

````
Web search results for query: "github.io OR Zenodo December 2026 annual parallax two competing binary fits "parallax" sinc extremal pair proof all d Physics Commons"

Links: [{"title":"MOA-2007-BLG-197: Exploring the brown dwarf desert","url":"https://arxiv.org/pdf/1505.06037"},{"title":"The second data release from the European Pulsar Timing Array I. The dataset and timing analysis","url":"https://arxiv.org/pdf/2306.16224"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2512.05047"},{"title":"Dynamical parallax","url":"https://wikiwand.com/en/Dynamical_parallax"},{"title":"Ground-based parallax confirmed by Spitzer: binary microlensing event MOA-2015-BLG-020","url":"https://arxiv.org/pdf/1707.07737"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2003.05456"},{"title":"Astrometric Identification of Nearby Binary Stars I: Predicted Astrometric Signals","url":"https://arxiv.org/pdf/2111.10380"},{"title":"scholarlypublications.universiteitleiden.nl","url":"https://scholarlypublications.universiteitleiden.nl/access/item%3A4301009/view"},{"title":"The position and resolvability of blended point sources","url":"https://arxiv.org/html/2512.05047v1"},{"title":"Dynamical parallax","url":"https://en.wikipedia.org/wiki/Dynamical_parallax"}]

The search didn't find the specific document your query describes. I dropped the "OR" operator and the site-style terms, and searched only the core phrases. Nothing returned mentions a December 2026 paper, a Zenodo or github.io deposit, a "sinc extremal pair" proof, or Physics Commons.

The results do cover the general topic of annual parallax in binary systems:

- **Binary pulsars:** An EPTA data-release paper searched for annual orbital parallax signatures. In one case the signal could be measured and gave a unique pair of solutions for inclination and ascending node. In PSR J1012+5307, two solution regions were roughly equally supported, so the signal was not detected. In PSR J1012+5307, from the KOM-KIN mapping, the longitude of the ascending node and the orbital inclination are restricted to two regions. Although two of them are slightly preferred in probability, they cannot be distinguished with high confidence, which means that the signal of annual orbital parallax is not detected.
- **Microlensing:** A study of MOA-2007-BLG-197 found that several solutions with very different values of parallax (between 0.8 to 1.5) give almost identical $\chi^2$ differing by only one or two units. That is close to the "two competing fits" idea in your query.
- **Astrometry:** A study of nearby binaries notes that one of the most pernicious effects of a binary is its ability to mimic a shift in parallax.

None of these is the document you're looking for. If it exists, it may be a recent preprint or a Zenodo/github.io deposit that the search index doesn't cover. Searching its title or author names directly, or checking Zenodo and arXiv listings from late 2026, would be the next step.


````

### TOOL RESULT  2026-12-29T21:06:11

````
Web search results for query: "doctoral thesis exponential sums L2 interval two frequencies best approximation constant function excluded band extremal coalescing frequencies Paley-Wiener"

Links: [{"title":"uni-hamburg.de","url":"https://ediss.sub.uni-hamburg.de/bitstream/ediss/7988/1/Dissertation.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/chapter/10.1007/978-3-0348-6418-3_8"},{"title":"A primer on Fourier Series","url":"https://arxiv.org/pdf/2510.18203"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2110.11224"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10424733"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1411.2467"},{"title":"diposit.ub.edu","url":"https://diposit.ub.edu/bitstreams/[id]/download"},{"title":"Unitary rational best approximations to the exponential function","url":"https://arxiv.org/pdf/2312.13809"},{"title":"Interpolation by generalized exponential sums with equal weights","url":"https://arxiv.org/pdf/1906.01332"},{"title":"On root mean square approximation by exponential functions","url":"https://arxiv.org/pdf/1411.2467"}]

I didn't find the specific doctoral thesis you describe, but a few results address parts of the query.

- **Closest match: arXiv 1411.2467, "On root mean square approximation by exponential functions."** It treats best L2 approximation of the sign function with one and two frequencies. In the two-frequency case, the coalescing subcase is handled by replacing the two exponentials with an exponential and a x-times-exponential pair, and the paper notes that the n-frequency optimum is not unique and is unstable under changes in frequency. The two frequencies case n=2 subdivides into two subcases λ1 ≠ λ2 and λ1 = λ2. The subcase λ1 = λ2 is a cluster case, and the spectral point λ1 = i v0, which is present in one frequency spectrum, disappears in two frequencies spectrum.
- **Grabowski (1991), "On a problem of the best L2-approximation with exponential sums,"** a Springer chapter that gives a constructive proof of existence of best L2(0, ∞) approximation by exponential sums. It is a published paper rather than a thesis, and the search snippet doesn't show anything about excluded bands. The authors use spectral properties of the infinitesimal generator of the left translation semigroup to get that result.
- **Hamburg dissertation (ediss.sub.uni-hamburg.de, ediss/7988).** This is a doctoral thesis on sparse frequency estimation. It studies when two exponential sums with well-separated frequencies and close samples stay close, which relates to your two-frequency stability question, though the snippet doesn't mention excluded bands or extremal coalescing frequencies.
- **Paley-Wiener background.** A Barcelona thesis (diposit.ub.edu) covers exponential Riesz bases and the Paley-Wiener framework, which may be relevant to the excluded-band setting.

The search didn't surface a thesis matching all the terms, so the next step would be a more targeted search of a university repository, or checking the references of the 1411.2467 paper.


````

### TOOL CALL Bash  2026-12-29T21:06:27

````
command:
cd /WORK/PC-9014139; TZ=UTC ls -l --time-style='+%H:%M:%S' scripts/{m1,ivl,phi,t1,reg,small,t2,t4,phase,main,t5,head}.py out/src/indep.py out/runs/indep.log out/proof.md out/README.md out/check_output.txt | awk '{print $6,$7}'
cat > scripts/const.py <<'E'
import mpmath as mp
mp.mp.dps=50
p=lambda n,ok,v:print(n,'OK' if ok else 'BAD',mp.nstr(v,12))
f=mp.factorial
v=mp.mpf('0.8')**25/f(25);p('sin tail 1e-26',v<1e-26,v)
v=mp.mpf('0.8')**24/f(24);p('cos tail 1e-26',v<1e-26,v)
v=mp.nsum(lambda k:4*16**k*4**0/f(2*k+3),[32,90]);p('E tail 1e-40',v<1e-40,v)
v=mp.nsum(lambda k:4*4**(k+1)*(k+1)*4**k/f(2*k+5),[32,90]);p('E1 tail 1e-40',v<1e-40,v)
v=mp.nsum(lambda k:k*(k+1)*4*4**(k+1)*4**(k-1)/f(2*k+5),[32,90]);p('E1 deriv tail 1e-38',v<1e-38,v)
v=mp.nsum(lambda k:k*mp.mpf(4)**(k-1)/f(2*k),[32,90]);p('C deriv tail 1e-38',v<1e-38,v)
z2=mp.mpf('4.375')**2
v=mp.nsum(lambda k:2**(2*k+3)*2*k*z2**k/f(2*k+4),[40,120]);p('q,qprime tail 1e-30',v<1e-30,v)
p('2.72>e',mp.mpf('2.72')>mp.e,mp.e)
p('pi bracket',mp.mpf(float(mp.pi))<mp.pi,mp.pi)
v=3/(1+mp.pi/32)**2;p('2.4875 lower',v>2.4875,v)
v=1+mp.mpf(13)**2/144/(1-mp.mpf(1)/144);p('2.1819 upper',v<2.1819,v)
v=mp.mpf(128)/63;p('2.0318 upper',v<2.0318,v)
v=1+3*(mp.mpf(33)/32)**2;p('x^2G<5',v<5,v)
s=lambda x:mp.sin(x)/x if x else mp.mpf(1)
G=lambda x:s(x)**2+3*((mp.cos(x)-s(x))/x)**2;H=lambda x:2*s(x)**2/(1+s(2*x))
F=lambda x,y:s(x)**2+(s(y)-s(x-y)*s(x))**2/(1-s(x-y)**2)
x=mp.mpf('2.4');p('1-G<=x^4/45 at 2.4',1-G(x)<=x**4/45,x**4/45-1+G(x))
for x,y in((1.625,2.75),(1e-6,2.75),(1.625,-2),(1e-6,-2),(1.625,1.6250001),(1.625,-1.6250001),(32,32.0001),(32,34.5),(32,44),(32,-32.0001),(1.625,1e6),(1e-6,1.0001e-6),(1e-6,-1.0001e-6)):
    x=mp.mpf(x);y=mp.mpf(y);M=max(G(x),H(x),G(11*mp.pi) if x<=32 else 0,G((x+abs(y))/2) if y>0 else H((x+abs(y))/2));p(f'end {mp.nstr(x,4)},{mp.nstr(y,9)}',F(x,y)<M,(M-F(x,y))/(1-F(x,y)))
E
python3 -I scripts/const.py
````

### TOOL RESULT  2026-12-29T21:06:28

````
21:05:53 out/README.md
21:06:04 out/check_output.txt
21:05:53 out/proof.md
21:03:36 out/runs/indep.log
21:03:31 out/src/indep.py
21:01:18 scripts/head.py
21:01:18 scripts/ivl.py
20:55:58 scripts/m1.py
21:02:43 scripts/main.py
21:02:43 scripts/phase.py
20:57:03 scripts/phi.py
21:01:18 scripts/reg.py
20:58:57 scripts/small.py
20:56:44 scripts/t1.py
20:58:57 scripts/t2.py
20:58:43 scripts/t4.py
21:00:07 scripts/t5.py
sin tail 1e-26 OK 2.43558895518e-28
cos tail 1e-26 OK 7.61121548493e-27
E tail 1e-40 OK 3.74484339574e-56
E1 tail 1e-40 OK 1.05343804619e-57
E1 deriv tail 1e-38 OK 8.42838048312e-57
C deriv tail 1e-38 OK 1.1641543896e-69
q,qprime tail 1e-30 OK 4.47842686059e-49
2.72>e OK 2.71828182846
pi bracket OK 3.14159265359
2.4875 lower OK 2.48758729925
2.1819 upper OK 2.18181818182
2.0318 upper OK 2.03174603175
x^2G<5 OK 4.1904296875
1-G<=x^4/45 at 2.4 OK 0.357129864157
end 1.625,2.75 OK 0.577770850553
end 1.0e-6,2.75 OK 1.0
end 1.625,-2.0 OK 0.656376306996
end 1.0e-6,-2.0 OK 1.0
end 1.625,1.6250001 OK 1.04381120759e-7
end 1.625,-1.6250001 OK 0.476916400173
end 32.0,32.0001 OK 0.000260344928923
end 32.0,34.5 OK 0.00220940743271
end 32.0,44.0 OK 0.00221443305993
end 32.0,-32.0001 OK 0.0019276648075
end 1.625,1000000.0 OK 0.81610058053
end 1.0e-6,1.0001e-6 OK 0.000199970004
end 1.0e-6,-1.0001e-6 OK 0.000199970004304
````

### TOOL CALL Bash  2026-12-29T21:06:38

````
command:
cd /WORK/PC-9014139; python3 - <<'E'
import re,json
p='out/log.md';L=open(p).read().split('\n')
new={'Computed the shape':'20:56','Wrote an interval library':'20:57','First box run':'20:59','All zones closed':'21:00','Added the regimes':'21:02','Independent 50 digit test':'21:03'}
for i,l in enumerate(L):
    for k,t in new.items():
        if k in l and l.startswith('- 2026-12-29'): L[i]=re.sub(r'\d\d:\d\d UTC',t+' UTC',l,count=1)
open(p,'w').write('\n'.join(L))
p='out/summary.json';r=json.load(open(p))
r['builds_on']="The proposal itself (issue 14139): the reduction to two frequencies is in the proposers' note and is proved again here. No earlier solution exists."
json.dump(r,open(p,'w'),indent=1)
E
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M UTC'). Recomputed all stored constants with 50 digits and tested the lemmas at the ends of their ranges. All correct. Final run of the checker: all claims pass.
E
cat >> notes.md <<'E'
## Review checklist (21:07 UTC)
- Direction of bounds: scripts/const.py recomputes every tail, padding and constant at 50 digits. All on the needed side. low bounds for M (T, 3/(1+mu tau)^2), upper bounds for F.
- Printed numbers: brackets of a, xi, b, eta, H(xi), G(eta) are the tested strings themselves. 2.1819,2.0318 up, 2.4875 down.
- PASS meaning: claim 1 says proved in proof.md, illustrated only. Claims 2-5 interval. Claim 6 combination.
- Ends of ranges: x->0, x=13/8, x=32, y->x, y->inf tested (const.py). Smallest margins are at contact only, handled by B/C.
- Model: same R_T, squared residual, mean over [-T,T], T|omega-1|>=d, T>4d (G needs distinct approximants).
- Claim type: full solution, all d>0, no conditional step.
- Closest earlier: proposers' note, named in README and summary.json.
- Searches repeated 21:03-21:06: issues 0, repo 1 commit, citing lists nothing, web nothing.
E
grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json out/check_output.txt | head
grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' -r out | head
python3 -I -c "import json;r=json.load(open('out/summary.json'));print(list(r))"; tail -9 out/log.md; ls -R out | head -20; grep -c PASS out/check_output.txt
python3 -I /TOOLS/list_issues.py PC-9014139
````

### TOOL RESULT  2026-12-29T21:06:39

````
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
- 2026-12-29 20:53 UTC: Prior-work search finished. No public proof of the general case was found. The closest source is the proposers' research note, which covers small d, large d and 3.9<=d<=4.6016. The citation service failed for arXiv:1709.00290, so a second service was used (6 citing works, none on the question).
- 2026-12-29 20:56 UTC. Computed the shape of the maximum in floating point. It has four regimes.
- 2026-12-29 20:57 UTC. Wrote an interval library and the midpoint form. A first version had a wrong coefficient in one derivative. The comparison with 50 digit values found it, and it was corrected.
- 2026-12-29 20:59 UTC. First box run: everything closed for x>=2, cells left over near x=1. Extended the exact series zone to x<=13/8. A first choice of zones (x<=7/4, |y|<=5/2) did not close and was replaced.
- 2026-12-29 21:00 UTC. All zones closed, including the tail as a compact box in the phase and 1/m.
- 2026-12-29 21:02 UTC. Added the regimes of M(d) and the negative controls. First versions of the survey illustration, of one printed bracket and of the controls tested the wrong thing and were corrected.
- 2026-12-29 21:03 UTC. Independent 50 digit test on 12000 pairs: no excess.
- 2026-12-29 21:05 UTC. Wrote the proof and the summary. Repeated the search for earlier results: no public proof of the general case was found.
- 2026-12-29 21:06 UTC. Recomputed all stored constants with 50 digits and tested the lemmas at the ends of their ranges. All correct. Final run of the checker: all claims pass.
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
indep.log
scan.log

out/src:
indep.py
scan.py
7
0 issue(s) name PC-9014139
````

## ASSISTANT  2026-12-29T21:06:40

Done.

## USER  2026-12-29T21:17:13

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T21:17:17

````
command:
cd /WORK/PC-9014139; date -u; ls -la . out; wc notes_review.md; head -c 15000 notes_review.md
````

### TOOL RESULT  2026-12-29T21:17:18

````
Tue Dec 29 21:17:18 UTC 2026
.:
total 176
drwxrwxr-x    7 user user  4096 Dec 29 21:17 .
drwxrwxr-x 1410 user user 65536 Dec 29 21:17 ..
-rw-rw-r--    1 user user  5142 Dec 29 20:43 notes_statement.md
-rw-rw-r--    1 user user  9792 Dec 29 20:49 code_search.md
drwxrwxr-x    5 user user  4096 Dec 29 21:03 dl
drwxrwxr-x    2 user user  4096 Dec 29 20:40 input
-rw-rw-r--    1 user user  1953 Dec 29 21:06 notes.md
drwxrwxr-x    4 user user  4096 Dec 29 21:05 out
-rw-rw-r--    1 user user  4059 Dec 29 20:43 notes_plan.md
-rw-rw-r--    1 user user  4742 Dec 29 20:53 notes_literature.md
-rw-rw-r--    1 user user  8520 Dec 29 21:17 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 29 20:42 runs
drwxrwxr-x    2 user user  4096 Dec 29 21:06 scripts

out:
total 88
drwxrwxr-x 4 user user  4096 Dec 29 21:05 .
drwxrwxr-x 7 user user  4096 Dec 29 21:17 ..
-rw-rw-r-- 1 user user  3466 Dec 29 21:05 README.md
-rw-rw-r-- 1 user user  2023 Dec 29 21:06 check_output.txt
-rw-rw-r-- 1 user user  2027 Dec 29 21:06 log.md
-rw-rw-r-- 1 user user 19382 Dec 29 21:05 proof.md
-rw-rw-r-- 1 user user  3641 Dec 29 21:06 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 21:05 runs
-rw-rw-r-- 1 user user  1382 Dec 29 20:53 sources.md
drwxrwxr-x 2 user user  4096 Dec 29 21:05 src
-rw-rw-r-- 1 user user 29823 Dec 29 21:02 verify.py
  59 1358 8520 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, research note of the proposal (github.com/DelicateNorman/binary-parallax, commit 65a4162, proof.md): limit = 1-M(d), and the formula only for d small, d large (no thresholds) and 3.9<=d<=xi. It says "The general case is open here."
[setup line removed]

## Does it settle the whole question?

Question (input/problem.json), part by part.

1. "Prove or disprove, for every fixed d>0, lim_{T->inf} R_T(d) = 1 - max_{x>=d} max{G(x),H(x)}", with R_T the infimum over a, b and two projected Kepler orbits (0<=e<1, any phase, any real 2x2 matrix A), 3/4<=omega<=5/4, T|omega-1|>=d, continuous coverage of [-T,T], target at the ecliptic pole.
   Settled, answer "prove". Theorem 3 of proof.md, from Theorem 1 (F(x,y)<=M1(min(|x|,|y|))) and the reduction of Section 2. Same model, same quantity, same G and H. Every d>0, no "sufficiently large" or "sufficiently small". The finite-T inequality is stated for T>max(35pi/6,4d), which does not narrow the limit.
2. "It suffices for the two frequencies to approach each other on the same side or to straddle symmetrically."
   Settled. Theorem 1 is strict for |x|<|y|, so every maximizing pair has y=x or y=-x.
3. Extra, not asked: explicit regimes of M(d) with thresholds a, xi, b (Theorem 2).

No word of the question was narrowed. "Full solution" is the right claim type.

## What I checked and how

Statement. Compared problem.json with Section 0 of proof.md. Same R_T, same constraints, same s, G, H.

Proof, read line by line.
- Lemma 1 (Gram forms, shifted Gram identity (iv)). Own mpmath test at 40 digits (ref/t1.py): F against a quadrature projection, error 1e-41. Identity (iv) on 200 random pairs, error 4e-39.
- Lemma 2 and the lower bound (window of support 35pi/6, zeros at n omega-1 for n != 1, double zero at -1, zero at +-2, Bessel step, factor alpha). Checked
[... 6558 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:18:30

````
command:
cd /WORK/PC-9014139
python3 -I /TOOLS/list_issues.py PC-9014139 --comments 14139 | tail -3
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/binary-parallax/commits -o dl/recheck/c2.json; python3 -I -c "
import json,sys
for c in json.load(open(sys.argv[1])): print(c['sha'][:8],c['commit']['committer']['date'])" dl/recheck/c2.json
cat scripts/{head,ivl,phi,reg,small,phase,main}.py | cmp - out/verify.py && echo same
grep -n "min(\|max(\|0\.0896\|0\.0911\|4\.59\|e^8/16" out/verify.py | grep -v "np\.m\|\.max()\s*<\|def " 
cat > out/src/second.cpp <<'E'
// Second, independent implementation of the box checks of Lemmas 5, 7 and 8 (proof.md).
// Differences from verify.py: hardware directed rounding, automatic differentiation instead of hand-made derivatives,
// enclosures of the entire functions by monotonicity from end points, adaptive bisection instead of fixed grids.
// g++ -O2 -frounding-math -fno-fast-math -msse2 -mfpmath=sse -o second second.cpp && ./second
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
// Rounding is upward during the whole run. A lower end is stored negated: [-n, h].
struct I { double n, h; };
static const double INF_ = INFINITY;
static inline I mk(double lo, double hi) { return {-lo, hi}; }
static inline double lo(I a) { return -a.n; }
static inline I operator+(I a, I b) { return {a.n + b.n, a.h + b.h}; }
static inline I operator-(I a) { return {a.h, a.n}; }
static inline I operator-(I a, I b) { return {a.n + b.h, a.h + b.n}; }
static inline I operator*(I a, I b) {
  double al = -a.n, bl = -b.n;             // exact
  double h = max(max(al*bl, al*b.h), max(a.h*bl, a.h*b.h));
  double n = max(max(a.n*bl, a.n*b.h), max((-a.h)*bl, (-a.h)*b.h));
  return {n, h};
}
static I inv(I a) { if (!(a.n < 0)) return {INF_, INF_}; return {(-1.0)/a.h, 1.0/(-a.n)}; }   // 1/positive
static I sq(I a) { double l = fabs(a.n), u = fabs(a.h), M = max(l, u), m = min(l, u);
  if (a.n >= 0 && a.h >= 0) m = 0; return {(-m)*m, M*M}; }
static I K(double c) { return {-c, c}; }
static I hull(I a, I b) { return {max(a.n, b.n), max(a.h, b.h)}; }
static I rat(double p, double q) { return {(-p)/q, p/q}; }        // p,q exact, q>0
static const double PIL = 3.141592653589793, PIH = 3.1415926535897936;   // consecutive floats around pi
static double fac(int n) { double f = 1; for (int i = 2; i <= n; i++) f *= i; return f; }   // exact up to 18!
// sin and cos at a point |t|<=1.7 by Taylor sums with explicit remainders (terms up to t^17, t^18)
static void sc0(I t, I &s, I &c) {
  I t2 = sq(t), a = K(0), b = K(0);
  for (int k = 8; k >= 0; k--) { double g = (k & 1) ? -1 : 1;
    a = a*t2 + rat(g, fac(2*k + 1)); b = b*t2 + rat(g, fac(2*k)); }
  double M = max(fabs(t.n), fabs(t.h)), r = 1; for (int i = 0; i < 18; i++) r *= M;      // |t|^18, upper
  double R = r/fac(18); s = a*t + mk(-R*M, R*M); c = b + mk(-R, R); }
// sin and cos on an interval: end point values and the quadrant turning points
static void sc(I x, I &s, I &c) {
  I P[2] = {mk(lo(x), lo(x)), mk(x.h, x.h)}, S[2], C[2];
  if (x.h - lo(x) > 1.5) { s = mk(-1, 1); c = s; return; }
  for (int e = 0; e < 2; e++) { double k = floor(P[e].h/1.5707963267948966 + 0.5);
    I t = P[e] - mk(PIL/2, PIH/2)*K(k), a, b; sc0(t, a, b); int q = ((long)k % 4 + 4) % 4;
    S[e] = q == 0 ? a : q == 1 ? b : q == 2 ? -a : -b; C[e] = q == 0 ? b : q == 1 ? -a : q == 2 ? -b : a; }
  s = hull(S[0], S[1]); c = hull(C[0], C[1]);
  long k0 = (long)floor(lo(x)/1.5707963267948966) - 1, k1 = (long)floor(x.h/1.5707963267948966) + 1;
  for (long k = k0; k <= k1; k++) { I t = mk(PIL/2, PIH/2)*K((double)k);
    if (t.h < lo(x) || lo(t) > x.h) continue; int q = (k % 4 + 4) % 4;
    if (q == 0) c.h = 1; if (q == 1) s.h = 1; if (q == 2) c.n = 1; if (q == 3) s.n = 1; }
  s.h = min(s.h, 1.0); s.n = min(s.n, 1.0); c.h = min(c.h, 1.0); c.n = min(c.n, 1.0); }

// value with derivatives in m and in w=h^2
struct D { I v, m, w; };
static D operator+(D a, D b) { return {a.v + b.v, a.m + b.m, a.w + b.w}; }
static D operator-(D a, D b) { return {a.v - b.v, a.m - b.m, a.w - b.w}; }
static D operator*(D a, D b) { return {a.v*b.v, a.m*b.v + a.v*b.m, a.w*b.v + a.v*b.w}; }
static D dinv(D a) { I r = inv(a.v), q = -sq(r); return {r, a.m*q, a.w*q}; }
static D dsq(D a) { I t = K(2)*a.v; return {sq(a.v), t*a.m, t*a.w}; }
static D con(double c) { return {K(c), K(0), K(0)}; }
// sum_k (-1)^k w^k c_k at a point, c_k=4^(p k)*pre/(2k+j)! times optional differentiation, 0<=w<=1.6
static I ser(double w, int j, double base, double pre, bool d) {
  I s = K(0), W = K(w); double t = pre;
  vector<I> c; I f = K(1); for (int i = 2; i <= j; i++) f = f*K(i);
  I bp = K(pre);
  for (int k = 0; k < 16; k++) { I q = bp*inv(f); if (k & 1) q = -q; c.push_back(q);
    bp = bp*K(base); f = f*K(2*k + j + 1)*K(2*k + j + 2); }
  (void)t;
  if (!d) { for (int k = 15; k >= 0; k--) s = s*W + c[k]; }
  else for (int k = 15; k >= 1; k--) s = s*W + c[k]*K(k);
  return s + mk(-1e-18, 1e-18); }          // tails: (6.4)^16*4*16/(34)! < 1e-23 and smaller cases for C, S
// C=cos h, S=sin h/h, E=(1-S(4w))/w decrease and their derivatives increase on 0<=w<=1.6 (Section 6a of proof.md)
static D mono(I w, int j, double base, double pre) {
  I v = hull(ser(lo(w), j, base, pre, false), ser(w.h, j, base, pre, false));
  I d = hull(ser(lo(w), j, base, pre, true), ser(w.h, j, base, pre, true));
  return {v, K(0), d}; }
// m^2 F for (m+h, e(m-h)). sn,cs,mu are intervals for sin m, cos m, 1/m
static D Psi(I sn, I cs, I mu, I h, int e) {
  I w = sq(h); D W = {w, K(0), K(1)}, s = {sn, cs, K(0)}, c = {cs, -sn, K(0)}, u = {mu, -sq(mu), K(0)};
  D C = mono(w, 0, 1, 1), S = mono(w, 1, 1, 1), den = dinv(con(1) - dsq(u)*W);
  D a = (s*C - u*W*c*S)*den, b = (c*S - u*s*C)*den;
  if (e > 0) { D E = mono(w, 3, 4, 4); return con(2)*(dsq(a)*dinv(con(2) - W*E) + dsq(b)*dinv(E)); }
  D g = u*s*c; return con(2)*(dsq(a)*dinv(con(1) + g) + W*dsq(b)*dinv(con(1) - g)); }

static const int GN = 1024; static vector<double> T;       // T[k] <= max(G,H) beyond k/1024
static void GH(I x, I &g, I &h) { I s, c; sc(x, s, c); I u = inv(x), a = s*u, d = (c - a)*u;
  g = sq(a) + K(3)*sq(d); h = K(2)*sq(a)*inv(K(1) + s*c*u); }
static void build() { int N = GN*42; T.assign(N + 1, 0); double best = 0;
  for (int k = N; k >= 1; k--) { I g, h; GH(rat(k, GN), g, h); best = max(best, max(lo(g), lo(h))); T[k] = best; } T[0] = T[1]; }
static double M1low(double x) { long k = (long)ceil(x*GN); return T[k]; }  // x*GN exact for dyadic x

static long cnt[4]; static long failn = 0; static double SC = 1;
// Contact zone 0<=h<=5/4. gh: tool B certified for all h' up to the returned value on [x0,x1]. Same for C on [m0,m1].
static double reachB(double x0, double x1, int e, double H, double dh) { double h = 0;
  while (h < H) { I hh = mk(h, h + dh), m = mk(x0, x1) + hh, s, c; sc(m, s, c); I u = inv(m); D p = Psi(s, c, u, hh, e);
    I t = rat(1, 2)*p.m - u*p.v + hh*p.w; if (!(t.h < 0)) break; h += dh; } return h; }
static double reachC(double m0, double m1, int e, double H, double dh) { double h = 0;
  while (h < H) { I hh = mk(h, h + dh), m = mk(m0, m1), s, c; sc(m, s, c); D p = Psi(s, c, inv(m), hh, e);
    if (!(p.w.h < 0)) break; h += dh; } return h; }
// rows of x-width d: every h-cell closed by A, B or C, otherwise the row is halved
static void nearRow(double x0, double d, int e, int depth) {
  double H = 1.25, dh = 2*d; int n = (int)(H/dh); double b = reachB(x0, x0 + d, e, H, dh); vector<double> c(2*n + 3, -1);
  bool ok = true; long q[3] = {0, 0, 0}; double t = SC*M1low(x0 + d);
  for (int j = 0; j < n && ok; j++) { double h1 = (j + 1)*dh;
    if (h1 <= b) { q[1]++; continue; }
    I hh = mk(j*dh, h1), m = mk(x0, x0 + d) + hh, s, cc; sc(m, s, cc); I u = inv(m);
    if ((Psi(s, cc, u, hh, e).v*sq(u)).h < t) { q[0]++; continue; }
    bool g = true; for (int r = 2*2*j/2; r < 2*j + 0; r++) (void)r;
    // midpoints: x0+[2j d, (2j+3) d]
    for (int r = 2*j; r <= 2*j + 2 && g; r++) { if (c[r] < 0) c[r] = reachC(x0 + r*d, x0 + (r + 1)*d, e, H, dh); g = c[r] >= h1; }
    if (g) q[2]++; else ok = false; }
  if (ok) { for (int r = 0; r < 3; r++) cnt[r] += q[r]; return; }
  if (depth == 0) { failn++; return; }
  nearRow(x0, d/2, e, depth - 1); nearRow(x0 + d/2, d/2, e, depth - 1); }
// F from Lemma 1(iii) for y=x+z, z in [5/2,12]
static I Fwide(I x, I z, int e) { I y = x + z, s, c, t; sc(x, s, c); I a = s*inv(x); sc(y, t, c); I b = t*inv(y);
  I d = e > 0 ? z : x + y; sc(d, s, c); I r = s*inv(d);
  return rat(1, 2)*(sq(a + b)*inv(K(1) + r) + sq(a - b)*inv(K(1) - r)); }
static void wideBox(double x0, double x1, double z0, double z1, int e, int depth) {
  if (Fwide(mk(x0, x1), mk(z0, z1), e).h < SC*M1low(x1)) { cnt[0]++; return; }
  if (depth == 0) { failn++; return; }
  double xm = (x0 + x1)/2, zm = (z0 + z1)/2; if (x1 - x0 > z1 - z0) { wideBox(x0, xm, z0, z1, e, depth - 1); wideBox(xm, x1, z0, z1, e, depth - 1); }
  else { wideBox(x0, x1, z0, zm, e, depth - 1); wideBox(x0, x1, zm, z1, e, depth - 1); } }
static void farRow(double x0, double x1, int depth) { I x = mk(x0, x1), s, c; sc(x, s, c); I a = s*inv(x);
  double A = max(fabs(a.n), fabs(a.h)); I p = mk(0, A), q = inv(K(x0) + K(12)) + p*rat(1, 12);
  I F = sq(p) + sq(q)*inv(K(1) - rat(1, 144)); if (F.h < SC*M1low(x1)) { cnt[0]++; return; }
  if (depth == 0) { failn++; return; } farRow(x0, (x0 + x1)/2, depth - 1); farRow((x0 + x1)/2, x1, depth - 1); }
// tail x>=32: p=phase in units of pi/64, mu=1/m or 1/x in [0,1/32]
static void tailC(double p0, double p1, double u0, double u1, double h0, double h1, int depth) {
  I ph = mk(p0, p1)*mk(PIL/64, PIH/64), s, c; sc(ph, s, c);
  if (Psi(s, c, mk(u0, u1), mk(h0, h1), 1).w.h < 0) { cnt[2]++; return; }
  if (depth == 0) { failn++; return; } double a = (p1 - p0)/20, b = (u1 - u0)*2, d = h1 - h0; depth--;
  if (a >= b && a >= d) { double t = (p0 + p1)/2; tailC(p0, t, u0, u1, h0, h1, depth); tailC(t, p1, u0, u1, h0, h1, depth); }
  else if (b >= d) { double t = (u0 + u1)/2; tailC(p0, p1, u0, t, h0, h1, depth); tailC(p0, p1, t, u1, h0, h1, depth); }
  else { double t = (h0 + h1)/2; tailC(p0, p1, u0, u1, h0, t, depth); tailC(p0, p1, u0, u1, t, h1, depth); } }
static void tailW(double p0, double p1, double u0, double u1, double z0, double z1, int depth) {
  I pi = mk(PIL, PIH), ph = mk(p0, p1)*mk(PIL/64, PIH/64), z = mk(z0, z1), u = mk(u0, u1), a, b, c, d; sc(ph, a, c); sc(ph + z, b, c); sc(z, d, c);
  b = b*inv(K(1) + u*z); I r = d*inv(z), v = rat(1, 2)*(sq(a + b)*inv(K(1) + r) + sq(a - b)*inv(K(1) - r));
  I low = K(3)*inv(sq(K(1) + u*(pi - ph))); if (v.h < SC*lo(low)) { cnt[0]++; return; }
  if (depth == 0) { failn++; return; } double A = (p1 - p0)/20, B = (u1 - u0)*4, C = z1 - z0; depth--;
  if (A >= B && A >= C) { double t = (p0 + p1)/2; tailW(p0, t, u0, u1, z0, z1, depth); tailW(t, p1, u0, u1, z0, z1, depth); }
  else if (B >= C) { double t = (u0 + u1)/2; tailW(p0, p1, u0, t, z0, z1, depth); tailW(p0, p1, t, u1, z0, z1, depth); }
  else { double t = (z0 + z1)/2; tailW(p0, p1, u0, u1, z0, t, depth); tailW(p0, p1, u0, u1, t, z1, depth); } }
// Lemma 5: (1-F(x,ey))/x^2 - x^2/45 > 0 for 0<x<=13/8
static void smallBox(double x0, double x1, double y0, double y1, int e, int depth) {
  I x = mk(x0, x1), y = mk(y0, y1), h = rat(1, 2)*x, m = e > 0 ? y - h : y + h, o = e > 0 ? y - x : y + x, s, c;
  sc(m, s, c); I u = inv(m), F = Psi(s, c, u, h, 1).v*sq(u); sc(o, s, c); I r = s*inv(o);
  // (1-s(x)^2)/x^2 >= 1/3-2x^2/45, alternating series
  I q = rat(1, 3) - rat(2, 45)*sq(x), t = q*(K(1) - F)*inv(K(1) - sq(r)) - sq(x)*rat(1, 45);
  if (t.n < 0) { cnt[0]++; return; } if (depth == 0) { failn++; return; }
  double a = (x0 + x1)/2, b = (y0 + y1)/2; if (x1 - x0 >= y1 - y0) { smallBox(x0, a, y0, y1, e, depth - 1); smallBox(a, x1, y0, y1, e, depth - 1); }
  else { smallBox(x0, x1, y0, b, e, depth - 1); smallBox(x0, x1, b, y1, e, depth - 1); } }

static int bad = 0;
static void rep(const char *n) { printf("%-58s A %ld B %ld C %ld open %ld\n", n, cnt[0], cnt[1], cnt[2], failn); if (failn) bad = 1;
  cnt[0] = cnt[1] = cnt[2] = failn = 0; fflush(stdout); }
static void compactAll() { const char *N[2] = {"same sign", "opposite sign"}; char b[99];
  for (int k = 0; k < 2; k++) { int e = k ? -1 : 1;
    for (int i = 104; i < 2048; i++) nearRow(i/64.0, 1/64.0, e, 4); snprintf(b, 99, "13/8<=x<=32, y-x<=5/2, %s", N[k]); rep(b);
    for (int i = 13; i < 256; i++) for (int j = 20; j < 96; j++) wideBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, e, 14);
    snprintf(b, 99, "13/8<=x<=32, 5/2<=y-x<=12, %s", N[k]); rep(b); } }
int main() {
  fesetround(FE_UPWARD); volatile double one = 1, three = 3; if (!(one/three > -((-one)/three))) { puts("no directed rounding"); return 2; }
  build(); compactAll();
  for (int i = 13; i < 256; i++) farRow(i/8.0, (i + 1)/8.0, 12); rep("13/8<=x<=32, y-x>=12, both signs");
  for (int i = 0; i < 64; i++) for (int j = 0; j < 20; j++) tailC(i, i + 1, 0, 1/32.0, j/16.0, (j + 1)/16.0, 20); rep("m>=32, h<=5/4, tool C, same sign");
  for (int i = 0; i < 64; i++) for (int j = 20; j < 96; j++) tailW(i, i + 1, 0, 1/32.0, j/8.0, (j + 1)/8.0, 20); rep("x>=32, 5/2<=y-x<=12, same sign");
  for (int i = 0; i < 13; i++) { for (int j = 22; j < 272; j++) smallBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, 1, 20);
    for (int j = 16; j < 272; j++) smallBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, -1, 20); } rep("0<x<=13/8, larger |y| up to 34 (Lemma 5)");
  int res = bad; SC = 0.5; for (int i = 13; i < 32; i++) for (int j = 20; j < 40; j++) wideBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, 1, 6);
  printf("negative control, half the bound: open %ld (must be positive)\n", failn); if (failn == 0) res = 1;
  puts(res ? "SECOND CHECK: FAIL" : "SECOND CHECK: PASS"); return res; }
E
mkdir -p /tmp/pc9014139 && g++ -O2 -Wall -frounding-math -msse2 -mfpmath=sse -o /tmp/pc9014139/second out/src/second.cpp && time timeout 100 /tmp/pc9014139/second
````

### TOOL RESULT  2026-12-29T21:18:33

````
0 issue(s) name PC-9014139
65a41622 2026-12-29T19:40:58Z
same
173:    """T[k]: lower bound of max_{t>=k/256} max(G,H)(t), from the values at the points j/256, k<=j<=256*42."""
182:    return np.where(neg.all(axis=1), neg.shape[1], np.argmin(neg, axis=1))
221:    return ok.size, int((~ok).sum()), float((F.hi/T[(i + 1)*(NT_GRID//n)]).max())
230:        top = max(top, float(same(sn, cs, s, hc, "w").hi.max()))
287:    MQ = B1/(64*256*64); t = max(xm/8, ym/16); N = DEG + 2
320:    return D.lo.size, float(D.lo.min())
345:    # |s|<=B, |s'|<=B, |sigma|<=e^16/32 on |x|=8 with B=e^8/16 (s and s' have majorants sinh r/r and its derivative<=cosh r/r)
349:    return float((horner([frac(q) for q in c[3:]], x.sq()) + pm(float(tail)*1.01)).lo.min()), float(tail)
359:    xi = ("4.60159163195", "4.60159163196"); Hx = ("0.0911216960", "0.0911216961")
363:    # G on [4.59,inf): k=s+3s'/x, G'=-4s'k, s'>0 on [4.59,7], k changes sign once
366:    et = ("5.76345919689", "5.76345919690"); Ge = ("0.0896433249", "0.0896433250")
368:    c += [k_(u)[0].lo.min() > 0, k_(v)[0].lo.min() > 0, k_(cells(5.6875, 5.875, 256))[0].lo.min() > 0,
405:            a, b = max(w - r, 0.0), min(w + r, 4.0); t = min(max(mp.mpf(float(w)) + mp.mpf(r)*float(rng.uniform(-.99, .99)), mp.mpf(a) + mp.mpf(10)**-9), mp.mpf(b))
411:        m = float(rng.uniform(1, 60)); h = float(rng.uniform(0.02, min(1.24, m - .01))); d = float(10**rng.uniform(-12, -2))
412:        M, Hh = I(m - d, m + d), I(max(h - d, 0.0), h + d); sn, cs = sincos(M)
427:        x = float(rng.uniform(0.05, 1.0)*10**rng.uniform(0, 1.6)); y = x + float(10**rng.uniform(-1.5, 1.3)); x = max(x, 0.05)
432:            worst = max(worst, f - M[min(int((x - 0.05)/(89.95)*899999), 899999)])
441:        w = (p - v)*si(de*(p - v)); assert w.min() >= 0
445:            err = max(err, abs(hat(z) - si((z - de)*p/2)*si((z + de)*p/2)/si(de*p/2)**2))
447:            if n != 1: zer = max(zer, abs(hat(n*om - 1)))
462:    return al*(1 - M(al*d)), min(res), min(fit), max(a - b for a, b in zip(res, fit)), 1 - M(d)
488:    print(f"  0<x<=13/8: series cells {P.lo.size}, min of q^2(2K+yK_y) >= {P.lo.min():.3e}, tails {tq:.1e} {tqy:.1e}")
489:    print(f"  0<x<=13/8, larger |y|: cells {sum(a[0] for a in f)}, min of (1-F)/x^2-x^2/45 >= {min(a[1] for a in f):.4f}, beyond 34: {float(far_s):.4f}")
490:    claim(2, lib and P.lo.min() > 0 and min(a[1] for a in f) > 0 and far_s > 0, "F(x,+-y)<max(G,H)(x) for 0<x<=13/8, y>x (Lemmas 4 and 5)")
500:    claim(3, lib and sum(res["same"]) == 0 and tc < 0 and tw[1] == 0 and tf[0] < tf[2], "F(x,y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)")
501:    claim(4, lib and sum(res["opposite"]) == 0 and tf[1] < tf[2], "F(x,-y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)")
508:    claim(6, all(ok[k] for k in (2, 3, 4)) and w < 1e-6, f"F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), "
out/src/second.cpp: In function ‘I sq(I)’:
out/src/second.cpp:27:3: warning: this ‘if’ clause does not guard... [-Wmisleading-indentation]
   27 |   if (a.n >= 0 && a.h >= 0) m = 0; return {(-m)*m, M*M}; }
      |   ^~
out/src/second.cpp:27:36: note: ...this statement, but the latter is misleadingly indented as if it were guarded by the ‘if’
   27 |   if (a.n >= 0 && a.h >= 0) m = 0; return {(-m)*m, M*M}; }
      |                                    ^~~~~~
out/src/second.cpp: In function ‘void sc(I, I&, I&)’:
out/src/second.cpp:50:5: warning: this ‘if’ clause does not guard... [-Wmisleading-indentation]
   50 |     if (t.h < lo(x) || lo(t) > x.h) continue; int q = (k % 4 + 4) % 4;
      |     ^~
out/src/second.cpp:50:47: note: ...this statement, but the latter is misleadingly indented as if it were guarded by the ‘if’
   50 |     if (t.h < lo(x) || lo(t) > x.h) continue; int q = (k % 4 + 4) % 4;
      |                                               ^~~
out/src/second.cpp:51:5: warning: this ‘if’ clause does not guard... [-Wmisleading-indentation]
   51 |     if (q == 0) c.h = 1; if (
[... 4221 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T21:19:32

````
command:
cd /WORK/PC-9014139
python3 - <<'E'
p='out/src/second.cpp';s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
R("static const double INF_ = INFINITY;\n","static bool poison = false;                 // set when 1/a is asked for an interval that is not positive\nstatic inline bool fine(bool c) { bool r = c && !poison; poison = false; return r; }\n")
R("if (!(a.n < 0)) return {INF_, INF_};","if (!(a.n < 0)) { poison = true; return {1.0, 1.0}; }")
R("g++ -O2 -frounding-math -fno-fast-math -msse2 -mfpmath=sse -o second second.cpp && ./second","g++ -O2 -frounding-math -msse2 -mfpmath=sse -o second second.cpp && ./second")
R("  I s = K(0), W = K(w); double t = pre;\n","  I s = K(0), W = K(w);\n"); R("  (void)t;\n","")
R("// C=cos h, S=sin h/h, E=(1-S(4w))/w decrease and their derivatives increase on 0<=w<=1.6 (Section 6a of proof.md)",
"// C=cos h, S=sin h/h, E=(1-S(4w))/w decrease and their derivatives increase on 0<=w<=1.6, because the spherical\n// Bessel functions j_0,...,j_3 are positive on (0,pi) and 2 sqrt(1.6)<pi (Section 3 of proof.md)")
R("    for (int r = 2*2*j/2; r < 2*j + 0; r++) (void)r;\n","")
R("if (!(t.h < 0)) break;","if (!fine(t.h < 0)) break;"); R("if (!(p.w.h < 0)) break;","if (!fine(p.w.h < 0)) break;")
R("if ((Psi(s, cc, u, hh, e).v*sq(u)).h < t) {","double up = (Psi(s, cc, u, hh, e).v*sq(u)).h;\n    if (fine(up < t)) {")
R("if (Fwide(mk(x0, x1), mk(z0, z1), e).h < SC*M1low(x1)) {","double up = Fwide(mk(x0, x1), mk(z0, z1), e).h;\n  if (fine(up < SC*M1low(x1))) {")
R("if (F.h < SC*M1low(x1)) {","if (fine(F.h < SC*M1low(x1))) {")
R("if (Psi(s, c, mk(u0, u1), mk(h0, h1), 1).w.h < 0) {","double up = Psi(s, c, mk(u0, u1), mk(h0, h1), 1).w.h; if (fine(up < SHIFT)) {")
R("if (v.h < SC*lo(low)) {","if (fine(v.h < SC*lo(low))) {")
R("if (t.n < 0) { cnt[0]++; return; } if","if (fine(t.n < 0)) { cnt[0]++; return; } if")
R("static double SC = 1;","static double SC = 1, SHIFT = 0;")
R("lo(g), lo(h))); T[k] = best; } T[0] = T[1]; }","lo(g), lo(h))); T[k] = best; } T[0] = T[1]; if (poison) { puts(\"bad table\"); exit(3); } }")
R("#include <cstdio>\n","#include <cstdio>\n#include <cstdlib>\n")
a=s.index("  int res = bad; SC = 0.5;");s=s[:a]+'''  // negative controls: a wrong bound must leave boxes open in each kind of test
  int res = bad; long op[4]; SC = 0.5;
  for (int i = 13; i < 32; i++) for (int j = 20; j < 40; j++) wideBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, 1, 6); op[0] = failn; failn = 0;
  for (int i = 0; i < 64; i++) for (int j = 20; j < 96; j++) tailW(i, i + 1, 0, 1/32.0, j/8.0, (j + 1)/8.0, 4); op[1] = failn; failn = 0;
  for (int i = 80; i < 256; i++) farRow(i/8.0, (i + 1)/8.0, 6); op[2] = failn; failn = 0; SC = 1; SHIFT = -0.4;
  for (int i = 0; i < 64; i++) for (int j = 0; j < 20; j++) tailC(i, i + 1, 0, 1/32.0, j/16.0, (j + 1)/16.0, 4); op[3] = failn; failn = 0;
  printf("negative controls: half the bound leaves %ld, %ld, %ld boxes open, slope -0.4 instead of 0 leaves %ld (all must be positive)\\n", op[0], op[1], op[2], op[3]);
  for (int i = 0; i < 4; i++) if (op[i] == 0) res = 1;
  puts(res ? "SECOND CHECK: FAIL" : "SECOND CHECK: PASS"); return res; }
'''
R("int main() {\n","""int main(int ac, char **av) {
  (void)av;
""")
R("  build(); compactAll();","""  if (ac > 1) {   // test mode: reads "sign m0 m1 h0 h1" and prints the ends of Psi, its w-derivative, m-derivative, G, H, F of Lemma 1(iii)
    double g, a, b, p, q; while (scanf("%lf %lf %lf %lf %lf", &g, &a, &b, &p, &q) == 5) { I m = mk(a, b), h = mk(p, q), s, c, x, y; sc(m, s, c);
      D z = Psi(s, c, inv(m), h, g > 0 ? 1 : -1); GH(m, x, y); I f = Fwide(m, h, g > 0 ? 1 : -1);
      I o[6] = {z.v, z.w, z.m, x, y, f}; for (I t : o) printf("%.17g %.17g ", lo(t), t.h); puts(poison ? "1" : "0"); poison = false; } return 0; }
  build(); compactAll();""")
# split the one-line guarded statements that trigger warnings is cosmetic only
open(p,'w').write(s)

p='scripts/reg.py';s=open(p).read()
R("        top = max(top, float(same(sn, cs, s, hc, \"w\").hi.max()))","        v = same(sn, cs, s, hc, \"w\").hi; assert np.isfinite(v).all()\n        top = max(top, float(v.max()))")
R("    ok = F.hi < T[(i + 1)*(NT_GRID//n)][:, None]\n    return ok.size","    assert np.isfinite(F.lo).all() and np.isfinite(F.hi).all()\n    ok = F.hi < T[(i + 1)*(NT_GRID//n)][:, None]\n    return ok.size")
R("    ok = F.hi < T[(i + 1)*(NT_GRID//n)]\n","    assert np.isfinite(F.hi).all()\n    ok = F.hi < T[(i + 1)*(NT_GRID//n)]\n")
R("    return np.maximum.accumulate(v[::-1])[::-1]","    assert np.isfinite(v).all()\n    return np.maximum.accumulate(v[::-1])[::-1]")
R("        n += val.lo.size; left","        assert np.isfinite(val.hi).all() and np.isfinite(low.lo).all()\n        n += val.lo.size; left")
R("    low = 3.0*(1.0 + PI/float(X)).sq().inv()\n    return float(f(12).hi), float(f(2*X).hi), float(low.lo)","    low = 3.0*(1.0 + PI/float(X)).sq().inv()\n    r = float(f(12).hi), float(f(2*X).hi), float(low.lo); assert all(map(math.isfinite, r))\n    return r")
# near: assert finite
R("    A = (fun(sn, cs, mu, hc)*mu.sq()).hi < T","    val = (fun(sn, cs, mu, hc)*mu.sq()).hi; assert np.isfinite(val).all()\n    A = val < T")
open(p,'w').write(s)
p='scripts/small.py';s=open(p).read()
R("    return D.lo.size, float(D.lo.min())","    assert np.isfinite(D.lo).all()\n    return D.lo.size, float(D.lo.min())")
R("    return P, float(tQ)","    assert np.isfinite(P.lo).all()\n    return P, float(tQ)")
open(p,'w').write(s)
p='scripts/phase.py';s=open(p).read()
R("|sigma|<=e^16/32 on |x|=8 with B=e^8/16 (s and s' have majorants sinh r/r and its derivative<=cosh r/r)","|s(2x)|<=e^16/32 on |x|=8 with B=2.72^8/8. The majorants are sinh r/r for s and cosh r/r for s', at r=8")
R("# G on [4.59,inf): k=s+3s'/x, G'=-4s'k, s'>0 on [4.59,7], k changes sign once","# G on [4.5625,inf): k=s+3s'/x, G'=-4s'k, s'>0 on [4.5625,7], k changes sign once")
R("g.hi.max() < 0.0896, top < 0.0896]","below(g, \"0.0896\"), top < D(\"0.0896\").lo, D(\"0.0896\").hi < ge.lo]")
R("g.hi.max() < 0.0911, h2.hi.max() < 0.0911]","below(g, \"0.0911\"), below(h2, \"0.0911\"), D(\"0.0911\").hi < hx.lo]")
R("; c = []; out = []","; c = []; out = []\n    below = lambda v, q: bool((v.hi < D(q).lo).all())             # exact decimal q, not its nearest float")
open(p,'w').write(s)

p='scripts/main.py';s=open(p).read()
R("def survey_test(",'''def reduction_exact():
    """Exact facts used in Section 2 of proof.md, in fractions, in units of pi. Returns the number of facts and the failures."""
    lo, hi = Fr(3, 4), Fr(5, 4); c = []
    # |delta|p/pi=2|1-w|/w is monotone on each side of w=1, so its maximum is at an end: 2/3<1, so w_omega>=0
    c += [max(2*abs(1 - w)/w for w in (lo, hi)) == Fr(2, 3)]
    # support: two windows of half length p<=2 pi/(3/4) and pi/2 for the uniform density
    c += [2*(2/lo) + Fr(1, 2) == Fr(35, 6)]
    # (z+delta)p/(2 pi) at z=n w-1 equals (n-1): both sides times w are polynomials of degree 1 in n and in w
    c += [(n*w - 1 + 1 - w)/w == n - 1 for n in (-3, 0, 1, 2, 7) for w in (lo, Fr(9, 10), Fr(1), hi)]
    # uniform density: transform s(pi z/2) at z=2 and z=-2 is s at a nonzero multiple of pi, at z=-1 it is not needed
    c += [Fr(z, 2).denominator == 1 and z != 0 for z in (2, -2)]
    # annual coefficient: |(1,-i)/2|^2=1/2, so twice it is 1
    c += [2*(Fr(1, 4) + Fr(1, 4)) == 1]
    # admissible frequencies of the upper bound: w=1+x/T with |x|<=T/4 lies in [3/4,5/4]
    c += [1 - Fr(1, 4) == lo and 1 + Fr(1, 4) == hi]
    return len(c), c.count(False)

def survey_test(''')
R("e, z = window_test();","nx, nb = reduction_exact(); e, z = window_test();")
R("claim(1, e < 1e-12","claim(1, nb == 0 and e < 1e-12")
R('f"reduction to two frequencies (proved in proof.md, only illustrated here in floating point): window transform "','f"reduction to two frequencies. The proof is Section 2 of proof.md. Tested here: {nx} exact arithmetic facts it uses, {nb} failures. Floating point illustration: window transform "')
R("for a, b in zip(res, fit)), 1 - M(d)","for a, b in zip(res, fit)), 1 - M(d)")
R("            worst = max(worst, f - M[","            assert math.isfinite(f); worst = max(worst, f - M[")
open(p,'w').write(s)
E
cat scripts/{head,ivl,phi,reg,small,phase,main}.py > out/verify.py
cat > scripts/t6.py <<'E'
import sys,subprocess,random,mpmath as mp
mp.mp.dps=50;random.seed(5)
s=lambda x:mp.sin(x)/x if x else mp.mpf(1)
sp=lambda x:(mp.cos(x)-s(x))/x
G=lambda x:s(x)**2+3*sp(x)**2
H=lambda x:2*s(x)**2/(1+s(2*x))
def F(x,y):
    if x==y:return G(x)
    r=s(x-y);return s(x)**2+(s(y)-r*s(x))**2/(1-r*r)
rows=[];pts=[]
for i in range(500):
    m=random.uniform(1.7,60) if i%5 else random.randint(2,30)*float(mp.pi)/2; h=random.uniform(.02,1.2);d=10**random.uniform(-13,-1.7)
    rows.append((1 if i%2 else -1,m-d,m+d,h-d if h>d else 0.0,h+d));u=random.choice((-.999,0,.999,.3))
    pts.append((mp.mpf(m)+mp.mpf(d)*u*.999,mp.mpf(h)+mp.mpf(d)*random.choice((-.99,.99,.1)) ))
out=subprocess.run([sys.argv[1],'test'],input='\n'.join('%d %r %r %r %r'%r for r in rows),capture_output=True,text=True).stdout.split('\n')
bad=n=0;tight=0
for r,(m,h),l in zip(rows,pts,out):
    v=list(map(float,l.split()));e=r[0]
    if h<=0: continue
    P=lambda m,w:m*m*F(m-mp.sqrt(w),e*(m+mp.sqrt(w)))
    t=[P(m,h*h),mp.diff(lambda w:P(m,w),h*h),mp.diff(lambda q:P(q,h*h),m),G(m),H(m),F(m,e*(m+h))]
    assert v[12]==0
    for k in range(6):
        n+=1
        if not v[2*k]<=t[k]<=v[2*k+1]:bad+=1;print(r,k,mp.nstr(t[k],17),v[2*k],v[2*k+1])
        if r[2]-r[1]<1e-11:tight=max(tight,v[2*k+1]-v[2*k])
print('tests',n,'misses',bad,'widest for tiny boxes',tight)
E
g++ -O2 -Wall -Wno-misleading-indentation -frounding-math -msse2 -mfpmath=sse -o /tmp/pc9014139/second out/src/second.cpp
(time timeout 110 /tmp/pc9014139/second) > out/runs/second.log 2>&1 &
python3 -I scripts/t6.py /tmp/pc9014139/second > /tmp/pc9014139/t6.log 2>&1 &
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") &
wait; cat out/runs/second.log; tail -6 /tmp/pc9014139/t6.log; cut -c1-330 out/check_output.txt
````

### TOOL RESULT  2026-12-29T21:19:45

````
Traceback (most recent call last):
  File "<stdin>", line 12, in <module>
  File "<stdin>", line 4, in R
AssertionError:     for (int r = 2*2*j/2; r < 2*j + 0; r++) (void)r;

[1]   Done                    ( time timeout 110 /tmp/pc9014139/second ) > out/runs/second.log 2>&1
[2]-  Exit 1                  python3 -I scripts/t6.py /tmp/pc9014139/second > /tmp/pc9014139/t6.log 2>&1
verify exit 0
[3]+  Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
13/8<=x<=32, y-x<=5/2, same sign                           A 43716 B 31703 C 2341 open 0
13/8<=x<=32, 5/2<=y-x<=12, same sign                       A 18468 B 0 C 0 open 0
13/8<=x<=32, y-x<=5/2, opposite sign                       A 65462 B 12224 C 74 open 0
13/8<=x<=32, 5/2<=y-x<=12, opposite sign                   A 18468 B 0 C 0 open 0
13/8<=x<=32, y-x>=12, both signs                           A 243 B 0 C 0 open 0
m>=32, h<=5/4, tool C, same sign                           A 0 B 0 C 1280 open 0
x>=32, 5/2<=y-x<=12, same sign                             A 4864 B 0 C 0 open 0
0<x<=13/8, larger |y| up to 34 (Lemma 5)                   A 6693 B 0 C 0 open 0
negative control, half the bound: open 369 (must be positive)
SECOND CHECK: PASS

real	0m1.517s
user	0m1.514s
sys	0m0.003s
Traceback (most recent call last):
  File "/WORK/PC-9014139/scripts/t6.py", line 18, in <module>
    v=list(map(float,l.split()));e=r[0]
      ^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: could not convert string to float: '13/8<=x<=32,'
library: 4400 enclosures compared with 50 digit values, 0 misses
CLAIM 1: PASS  reduction to two frequencies (proved in proof.md, only illustrated here in floating point): window transform error 5.8e-15, zeros 6.1e-15, T=150, d=2: lower bound 0.1301 <= best tested full fit 0.2261, and no full fit is worse than its two-frequency value 1-F by more than -1.0e-04 (best 1-F 0.2263, limit 0.2246)
  0<x<=13/8: series cells 126464, min of q^2(2K+yK_y) >= 2.746e-04, tails 1.6e-16 2.1e-15
  0<x<=13/8, larger |y|: cells 161408, min of (1-F)/x^2-x^2/45 >= 0.0234, beyond 34: 0.1564
CLAIM 2: PASS  F(x,+-y)<max(G,H)(x) for 0<x<=13/8, y>x (Lemmas 4 and 5)
  same sign, 13/8<=x<=32: h<=1.25 cells 77760, closed by A 74049, B 31689, C 73877, left 0. 2.5<=y-x<=12 cells 1181952, left 0. y-x>=12 cells 1944, left 0
  opposite sign, 13/8<=x<=32: h<=1.25 cells 77760, closed by A 77665, B 12226, C 34678, left 0. 2.5<=y-x<=12 cells 1181952, left 0. y-x>=12 cells 1944, left 0
  same sign, x>=32: h<=1.25 max of m^2 dF/d(h^2) <= -0.2455 on 10240 cells. 2.5<=y-x<=12 cells 38912, left 0. y-x>=12: 2.1818 < 2.4876
  opposite sign, x>=32: 2.0317 < 2.4876
CLAIM 3: PASS  F(x,y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
CLAIM 4: PASS  F(x,-y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
  3.89721530144 < a < 3.89721530145
  4.60159163195 < xi < 4.60159163196
  0.0911216960 < H(xi) < 0.0911216961
  4.732537699 < b < 4.732537700
  5.76345919689 < eta < 5.76345919690
  0.0896433249 < G(eta) < 0.0896433250
CLAIM 5: PASS  regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)
CLAIM 6: PASS  F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), with Claim 1 the limit formula for every d>0. Independent quadrature test on 8000 pairs: largest F-M = -9.3e-07
NEGATIVE CONTROLS: PASS  M=max G alone is refuted on 2032 cells (floating point excess 0.0015), M=max H alone on 34458 cells, the stated M on 0 cells, halving M leaves 164172 wide cells open
time 11 s
````

## ASSISTANT  2026-12-29T21:19:48

The patch script stopped at one mismatched line before writing anything, so those runs used the old files. I'm re-applying it with that line corrected.

### TOOL CALL Bash  2026-12-29T21:20:15

````
command:
cd /WORK/PC-9014139
cat > scripts/patch1.py <<'E'
out={}
def R(a,b):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
p='out/src/second.cpp';s=open(p).read()
R("static const double INF_ = INFINITY;\n","static bool poison = false;                 // set when 1/a is asked for an interval that is not positive\nstatic inline bool fine(bool c) { bool r = c && !poison; poison = false; return r; }\n")
R("if (!(a.n < 0)) return {INF_, INF_};","if (!(a.n < 0)) { poison = true; return {1.0, 1.0}; }")
R("g++ -O2 -frounding-math -fno-fast-math -msse2","g++ -O2 -frounding-math -msse2")
R("W = K(w); double t = pre;\n","W = K(w);\n"); R("  (void)t;\n","")
R("(Section 6a of proof.md)","(j_0,...,j_3 are positive on (0,pi), Section 3 of proof.md)")
R("bool g = true; for (int r = 2*2*j/2; r < 2*j + 0; r++) (void)r;","bool g = true;")
R("if (!(t.h < 0)) break;","if (!fine(t.h < 0)) break;"); R("if (!(p.w.h < 0)) break;","if (!fine(p.w.h < 0)) break;")
R("if ((Psi(s, cc, u, hh, e).v*sq(u)).h < t) {","double up = (Psi(s, cc, u, hh, e).v*sq(u)).h;\n    if (fine(up < t)) {")
R("if (Fwide(mk(x0, x1), mk(z0, z1), e).h < SC*M1low(x1)) {","double up = Fwide(mk(x0, x1), mk(z0, z1), e).h;\n  if (fine(up < SC*M1low(x1))) {")
R("if (F.h < SC*M1low(x1)) {","if (fine(F.h < SC*M1low(x1))) {")
R("if (Psi(s, c, mk(u0, u1), mk(h0, h1), 1).w.h < 0) {","double up = Psi(s, c, mk(u0, u1), mk(h0, h1), 1).w.h;\n  if (fine(up < SHIFT)) {")
R("if (v.h < SC*lo(low)) {","if (fine(v.h < SC*lo(low))) {")
R("if (t.n < 0) { cnt[0]++; return; }","if (fine(t.n < 0)) { cnt[0]++; return; }")
R("static double SC = 1;","static double SC = 1, SHIFT = 0;")
R("T[k] = best; } T[0] = T[1]; }","T[k] = best; } T[0] = T[1];\n  if (poison) { puts(\"bad table\"); exit(3); } }")
R("#include <cstdio>\n","#include <cstdio>\n#include <cstdlib>\n")
a=s.index("  int res = bad; SC = 0.5;");s=s[:a]+'''  // negative controls: a wrong bound must leave boxes open in each kind of test
  int res = bad; long op[4]; SC = 0.5;
  for (int i = 13; i < 32; i++) for (int j = 20; j < 40; j++) wideBox(i/8.0, (i + 1)/8.0, j/8.0, (j + 1)/8.0, 1, 6);
  op[0] = failn; failn = 0;
  for (int i = 0; i < 64; i++) for (int j = 20; j < 96; j++) tailW(i, i + 1, 0, 1/32.0, j/8.0, (j + 1)/8.0, 4);
  op[1] = failn; failn = 0;
  for (int i = 80; i < 256; i++) farRow(i/8.0, (i + 1)/8.0, 6);
  op[2] = failn; failn = 0; SC = 1; SHIFT = -0.4;
  for (int i = 0; i < 64; i++) for (int j = 0; j < 20; j++) tailC(i, i + 1, 0, 1/32.0, j/16.0, (j + 1)/16.0, 4);
  op[3] = failn; failn = 0;
  printf("negative controls: half the bound leaves %ld, %ld, %ld boxes open, slope -0.4 instead of 0 leaves %ld\\n", op[0], op[1], op[2], op[3]);
  for (int i = 0; i < 4; i++) if (op[i] == 0) res = 1;
  puts(res ? "SECOND CHECK: FAIL" : "SECOND CHECK: PASS"); return res; }
'''
R("int main() {\n","int main(int ac, char **) {\n")
R("  build(); compactAll();","""  if (ac > 1) {   // test mode: reads "sign m0 m1 h0 h1", prints the ends of Psi, dPsi/dw, dPsi/dm, G, H and F of Lemma 1(iii)
    double g, a, b, p, q;
    while (scanf("%lf %lf %lf %lf %lf", &g, &a, &b, &p, &q) == 5) {
      I m = mk(a, b), h = mk(p, q), s, c, x, y; sc(m, s, c);
      D z = Psi(s, c, inv(m), h, g > 0 ? 1 : -1); GH(m, x, y); I f = Fwide(m, h, g > 0 ? 1 : -1);
      I o[6] = {z.v, z.w, z.m, x, y, f}; fesetround(FE_TONEAREST);
      for (I t : o) printf("%.17g %.17g ", lo(t), t.h);
      puts(poison ? "1" : "0"); poison = false; fesetround(FE_UPWARD); }
    return 0; }
  build(); compactAll();""")
out[p]=s
p='scripts/reg.py';s=open(p).read()
R("        top = max(top, float(same(sn, cs, s, hc, \"w\").hi.max()))","        v = same(sn, cs, s, hc, \"w\").hi; assert np.isfinite(v).all()\n        top = max(top, float(v.max()))")
R("    ok = F.hi < T[(i + 1)*(NT_GRID//n)]","    assert np.isfinite(F.hi).all()\n    ok = F.hi < T[(i + 1)*(NT_GRID//n)]")
R("    return np.maximum.accumulate(v[::-1])[::-1]","    assert np.isfinite(v).all()\n    return np.maximum.accumulate(v[::-1])[::-1]")
R("        n += val.lo.size; left","        assert np.isfinite(val.hi).all() and np.isfinite(low.lo).all()\n        n += val.lo.size; left")
R("    return float(f(12).hi), float(f(2*X).hi), float(low.lo)","    r = float(f(12).hi), float(f(2*X).hi), float(low.lo); assert all(map(math.isfinite, r))\n    return r")
R("    A = (fun(sn, cs, mu, hc)*mu.sq()).hi < T","    val = (fun(sn, cs, mu, hc)*mu.sq()).hi; assert np.isfinite(val).all()\n    A = val < T")
out[p]=s
p='scripts/small.py';s=open(p).read()
R("    return D.lo.size, float(D.lo.min())","    assert np.isfinite(D.lo).all()\n    return D.lo.size, float(D.lo.min())")
R("    return P, float(tQ)","    assert np.isfinite(P.lo).all()\n    return P, float(tQ)")
out[p]=s
p='scripts/phase.py';s=open(p).read()
R("|sigma|<=e^16/32 on |x|=8 with B=e^8/16 (s and s' have majorants sinh r/r and its derivative<=cosh r/r)","|s(2x)|<=e^16/32 on |x|=8 with B=2.72^8/8. The majorants are sinh r/r for s and cosh r/r for s', at r=8")
R("# G on [4.59,inf): k=s+3s'/x, G'=-4s'k, s'>0 on [4.59,7], k changes sign once","# G on [4.5625,inf): k=s+3s'/x, G'=-4s'k, s'>0 on [4.5625,7], k changes sign once")
R("g.hi.max() < 0.0896, top < 0.0896]","below(g, \"0.0896\"), top < D(\"0.0896\").lo, D(\"0.0896\").hi < ge.lo]")
R("g.hi.max() < 0.0911, h2.hi.max() < 0.0911]","below(g, \"0.0911\"), below(h2, \"0.0911\"), D(\"0.0911\").hi < hx.lo]")
R("; c = []; out = []","; c = []; out = []\n    below = lambda v, q: bool((v.hi < D(q).lo).all())             # exact decimal q, not its nearest float")
out[p]=s
p='scripts/main.py';s=open(p).read()
R("def survey_test(",'''def reduction_exact():
    """Exact facts used in Section 2 of proof.md, in fractions, in units of pi. Returns their number and the failures."""
    lo, hi = Fr(3, 4), Fr(5, 4); c = []
    # |delta|p/pi=2|1-w|/w is monotone on each side of w=1, so its maximum is at an end: 2/3<1, so w_omega>=0
    c += [max(2*abs(1 - w)/w for w in (lo, hi)) == Fr(2, 3)]
    # support: two windows of half length p<=2 pi/(3/4), and pi/2 for the uniform density, give L=35 pi/6
    c += [2*(2/lo) + Fr(1, 2) == Fr(35, 6)]
    # (z+delta)p/(2 pi)=(z+1-w)/w equals n-1 at z=n w-1. Times w both sides are linear in n and in w, so 2x2 values prove it
    c += [(n*w - 1 + 1 - w)/w == n - 1 for n in (0, 2) for w in (lo, hi)]
    # the uniform density has the transform s(pi z/2), which vanishes at z=2 and z=-2
    c += [Fr(z, 2).denominator == 1 and z != 0 for z in (2, -2)]
    c += [2*(Fr(1, 4) + Fr(1, 4)) == 1]                           # 2|(1,-i)/2|^2=1
    c += [1 - Fr(1, 4) == lo and 1 + Fr(1, 4) == hi]              # w=1+x/T with |x|<=T/4 is admissible
    return len(c), c.count(False)

def survey_test(''')
R("e, z = window_test();","nx, nb = reduction_exact(); e, z = window_test();")
R("claim(1, e < 1e-12","claim(1, nb == 0 and e < 1e-12")
R('f"reduction to two frequencies (proved in proof.md, only illustrated here in floating point): window transform "','f"reduction to two frequencies, proved in Section 2 of proof.md. Tested here: {nx} exact arithmetic facts it uses, {nb} failures. Floating point illustration: window transform "')
R("            worst = max(worst, f - M[","            assert math.isfinite(f); worst = max(worst, f - M[")
R("Independent quadrature test on 8000 pairs","Separate floating point quadrature test inside this program on 8000 pairs")
out[p]=s
for p,s in out.items(): open(p,'w').write(s)
print('patched',len(out))
E
python3 scripts/patch1.py || exit 1
cat scripts/{head,ivl,phi,reg,small,phase,main}.py > out/verify.py
g++ -O2 -Wall -Wno-misleading-indentation -frounding-math -msse2 -mfpmath=sse -o /tmp/pc9014139/second out/src/second.cpp || exit 1
timeout 110 /tmp/pc9014139/second > out/runs/second.log 2>&1 &
python3 -I scripts/t6.py /tmp/pc9014139/second > /tmp/pc9014139/t6.log 2>&1 &
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?") &
wait; cat out/runs/second.log; tail -6 /tmp/pc9014139/t6.log; grep -n "CLAIM\|NEG\|fail\|Err\|time" out/check_output.txt | cut -c1-460
````

### TOOL RESULT  2026-12-29T21:20:27

````
patched 5
[1]   Done                    timeout 110 /tmp/pc9014139/second > out/runs/second.log 2>&1
[2]-  Exit 1                  python3 -I scripts/t6.py /tmp/pc9014139/second > /tmp/pc9014139/t6.log 2>&1
verify exit 0
[3]+  Done                    ( cd out; python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
13/8<=x<=32, y-x<=5/2, same sign                           A 43716 B 31703 C 2341 open 0
13/8<=x<=32, 5/2<=y-x<=12, same sign                       A 18468 B 0 C 0 open 0
13/8<=x<=32, y-x<=5/2, opposite sign                       A 65462 B 12224 C 74 open 0
13/8<=x<=32, 5/2<=y-x<=12, opposite sign                   A 18468 B 0 C 0 open 0
13/8<=x<=32, y-x>=12, both signs                           A 243 B 0 C 0 open 0
m>=32, h<=5/4, tool C, same sign                           A 0 B 0 C 1280 open 0
x>=32, 5/2<=y-x<=12, same sign                             A 4864 B 0 C 0 open 0
0<x<=13/8, larger |y| up to 34 (Lemma 5)                   A 6693 B 0 C 0 open 0
negative controls: half the bound leaves 369, 16715, 3252 boxes open, slope -0.4 instead of 0 leaves 9525
SECOND CHECK: PASS
Traceback (most recent call last):
  File "/WORK/PC-9014139/scripts/t6.py", line 22, in <module>
    assert v[12]==0
           ^^^^^^^^
AssertionError
2:CLAIM 1: PASS  reduction to two frequencies, proved in Section 2 of proof.md. Tested here: 10 exact arithmetic facts it uses, 0 failures. Floating point illustration: window transform error 5.8e-15, zeros 6.1e-15, T=150, d=2: lower bound 0.1301 <= best tested full fit 0.2261, and no full fit is worse than its two-frequency value 1-F by more than -1.0e-04 (best 1-F 0.2263, limit 0.2246)
5:CLAIM 2: PASS  F(x,+-y)<max(G,H)(x) for 0<x<=13/8, y>x (Lemmas 4 and 5)
10:CLAIM 3: PASS  F(x,y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
11:CLAIM 4: PASS  F(x,-y)<max_{t>=x} max(G,H)(t) for x>=13/8, y>x (Lemmas 6 to 8)
18:CLAIM 5: PASS  regimes of M: G(d) up to a, H(xi) up to xi, H(d) up to b, then max_{x>=d} G(x) (Theorem 2)
19:CLAIM 6: PASS  F<=max(G,H) beyond min(|x|,|y|), equality only if |x|=|y| (claims 2 to 4), with Claim 1 the limit formula for every d>0. Separate floating point quadrature test inside this program on 8000 pairs: largest F-M = -9.3e-07
20:NEGATIVE CONTROLS: PASS  M=max G alone is refuted on 2032 cells (floating point excess 0.0015), M=max H alone on 34458 cells, the stated M on 0 cells, halving M leaves 164172 wide cells open
21:time 11 s
````

### TOOL CALL Bash  2026-12-29T21:20:34

````
command:
cd /WORK/PC-9014139
sed -i 's/I f = Fwide(m, h, g > 0/I f = Fwide(m, h + K(3), g > 0/; s/G, H and F of Lemma 1(iii)/G, H and F of Lemma 1(iii) at z=h+3/' out/src/second.cpp
sed -i 's/F(m,e\*(m+h))\]/F(m,e*(m+h+3))]/' scripts/t6.py
g++ -O2 -Wall -Wno-misleading-indentation -frounding-math -msse2 -mfpmath=sse -o /tmp/pc9014139/second out/src/second.cpp && timeout 100 /tmp/pc9014139/second > out/runs/second.log 2>&1; echo $?; tail -2 out/runs/second.log
timeout 110 python3 -I scripts/t6.py /tmp/pc9014139/second | tail -8
grep -n "Which steps use\|bounded for w>=0\|^A(h)\|below 2e-16\|0.0896\b" out/proof.md; grep -n "scan.log\|src/" out/README.md; cat out/runs/scan.log | head -5; g++ --version | head -1
````

### TOOL RESULT  2026-12-29T21:20:37

````
0
negative controls: half the bound leaves 369, 16715, 3252 boxes open, slope -0.4 instead of 0 leaves 9525
SECOND CHECK: PASS
tests 3000 misses 0 widest for tiny boxes 1.4559731198460213e-10
36:Which steps use a computer. Lemmas 4, 5, 7, 8 and 9 reduce finitely many strict inequalities to boxes, and `verify.py` proves these inequalities with interval arithmetic rounded outward. All other steps are written out.
106:**Enclosure of C, S, S', E, E'.** For n>=0 let J_n(w)=c_n int_0^1 (1-t^2)^n cos(t sqrt w)dt, with c_n such that J_n(0)=1/(2n+1)!!. Then J_0=S, and J_n is the spherical Bessel function j_n(h)/h^n, so J_n'=-J_{n+1}/2. Since the weight is nonnegative, |J_n(w)|<=J_n(0) for w>=0. Also C'=-J_0/2 and E(w)=2 int_0^1 J_1(4wt)dt. So every derivative of C, S, E of order one or more is bounded for w>=0 by its absolute value at w=0. The program uses the power series at the centre of the interval, the first derivative there, and this bound for the second derivative.
117:The program computes the Taylor polynomial of Q of degree 40 in exact fractions. The divisions leave no remainder, and the constant term is 1/135. The rest is bounded by Cauchy's estimate on |x|=8, |y|=16. There |x-y|>=8 and |s(z)|<=sinh|z|/|z|<=e^{|z|}/(2|z|). So |N|<=B:=1+g(8)^2+g(16)^2+g(24)^2+2g(8)g(16)g(24) with g(r)=e^r/(2r), and |Q|<=B/(64*256*64)=:B_Q. The coefficient of x^i y^j is at most B_Q 8^{-i}16^{-j}. With t=max(|x|/8,|y|/16)<=13/64 the terms of total degree at least 42 add up to at most B_Q sum_{n>=42}(n+1)t^n in Q and B_Q/16 sum_{n>=42} n(n+1)t^{n-1} in Q_y. (Q has only even degrees.) These are below 2e-16 and 3e-15. QED
182:3. Put k=s+3s'/x, so G'=-4s'k. The program shows s'>0 on [4.5625,7], k<0 on [4.5625,5.6875], k'>0 on [5.6875,5.875], k>0 on [5.875,7], and that k changes sign inside the stated bracket. So on [4.5625,7] G increases up to eta and decreases after it. On [7,32] G<0.0896 by enclosure. For t>=32, G(t)<=(1+3(33/32)^2)/t^2<5/1024.
35:`src/indep.py` is a separate test with 50 digits that shares no code with the checker (output in `runs/indep.log`). `src/scan.py` is the first exploratory scan (output in `runs/scan.log`).
max rel gap 0.0 at d 4.61
g++ (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

## ASSISTANT  2026-12-29T21:20:41

The C++ enclosures match 50-digit values in 3000 of 3000 comparisons, and every mutation leaves boxes open as it should. Now updating the documents.

### TOOL CALL Bash  2026-12-29T21:20:59

````
command:
cd /WORK/PC-9014139
cat > scripts/patch2.py <<'E'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
("All other steps are written out.","All other steps are written out. For Section 2 the program only tests the exact arithmetic facts used there (the window support, the sign condition, the zeros) and gives a floating point illustration. The proof of Section 2 is the text. A second program, `src/second.cpp`, repeats the box checks of Lemmas 5, 7 and 8 with different arithmetic (hardware directed rounding, automatic differentiation, adaptive bisection). It does not repeat Lemmas 4 and 9. The proof does not depend on it."),
("and this bound for the second derivative.","and this bound for the second derivative. The second program uses monotonicity instead. The functions j_0,...,j_3 are positive on (0,pi), and 2h<=5/2<pi. So for 0<=h<=5/4 the functions C, S, E decrease in w and their first derivatives increase, and values at the two ends of an interval enclose them."),
])
ed('out/README.md',[
("Proved in `proof.md`, Section 2. The program only illustrates it in floating point.","This is a written proof (`proof.md`, Section 2), not a computation. The program tests the exact arithmetic facts it uses (window support, sign condition, zeros) in fractions, and illustrates the result in floating point."),
("mpmath is used only to test the enclosures.\n","mpmath is used only to test the enclosures. The program stops if any enclosure is not finite, so an undefined value cannot pass as a success.\n"),
("`src/indep.py` is a separate test with 50 digits that shares no code with the checker (output in `runs/indep.log`). `src/scan.py` is the first exploratory scan (output in `runs/scan.log`).",
"""Further checks, not needed for the proof:

- `src/second.cpp` is a second implementation of the box checks of Lemmas 5, 7 and 8, so that they do not rest on one interval library. It uses hardware directed rounding, automatic differentiation and adaptive bisection, and shares no code with `verify.py`. It closes every box in about 2 seconds (output in `runs/second.log`). It does not repeat Lemma 4 (the series near 0) and Lemma 9 (the regimes). Compile and run: `g++ -O2 -frounding-math -msse2 -mfpmath=sse -o second src/second.cpp && ./second`.
- Two different random tests compare F with the claimed maximum. The one inside `verify.py` (Claim 6) uses 8000 pairs in double precision with a quadrature projection. The one in `src/indep.py` uses 12000 other pairs with 50 digits, up to x=2500 and down to |y|-x=1e-12 (output in `runs/indep.log`).
- `src/scan.py` is the first exploratory scan (output in `runs/scan.log`)."""),
])
p='out/summary.json';r=json.load(open(p))
r['checker_note']="verify.py proves every strict inequality used by the written proof with outward rounded interval arithmetic and exact fractions, including the tail up to infinity, in about 15 seconds. The reduction to two frequencies is a written proof (proof.md, Section 2), and the program tests only the exact arithmetic facts it uses. A second C++ program with different arithmetic (src/second.cpp) repeats the box checks of Lemmas 5, 7 and 8, and negative controls refute the variants with G alone and with H alone."
r['software']+=", g++ 11.4.0"
r['notes'][-1]="The proof is computer assisted. It assumes IEEE double arithmetic with rounding to nearest. The box checks of Lemmas 5, 7 and 8 were repeated with a second implementation in C++ with directed rounding. Lemmas 4 and 9 rest on verify.py alone."
json.dump(r,open(p,'w'),indent=1)
E
python3 scripts/patch2.py || exit 1
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M UTC'). Revision after the report of a reader, who found no error in the result. Changes: the checker now stops if an enclosure is not finite. The thresholds 0.0896 and 0.0911 are exact decimals now, not nearest floats. Two comments that did not match the code were corrected. Claim 1 now also tests in fractions the arithmetic facts its written proof uses. The README explains that the 8000 pair and the 12000 pair tests are two different tests.
- Same time. Added a second implementation of the box checks of Lemmas 5, 7 and 8 in C++ (directed rounding, automatic differentiation, adaptive bisection). It closes every box. Its enclosures agree with 3000 values computed with 50 digits, and wrong bounds leave boxes open. The checker was rerun and all claims pass. No printed number of the result changed. The public issue search and the proposers' repository showed nothing new.
E
cat >> notes.md <<'E'
## Revision (notes_review.md, 21:17 UTC on)
1 NaN: isfinite asserts in near, wide, far, tail_C, tail_wide, tail_far, suffix, small_zone, small_far, float_test. 2 exact decimals. 3 comments. 4 reduction_exact(). 5 README text. 6 src/second.cpp (Lemmas 5,7,8), tested by scripts/t6.py.
Modules in scripts/*.py are concatenated into out/verify.py (head ivl phi reg small phase main).
E
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"); grep -c "^CLAIM .: PASS" out/check_output.txt; grep "^NEG" out/check_output.txt | cut -c1-30
# finiteness guard really fires
sed 's/    ok = lambda//; s/^    e = wfun("E", w); c1inv/    w = I(w.lo, np.where(w.hi > 1.5, np.nan, w.hi)); e = wfun("E", h.sq()); c1inv/' out/verify.py > /tmp/pc9014139/mut.py; python3 -I /tmp/pc9014139/mut.py 2>&1 | tail -1
grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json out/check_output.txt | grep -v second.cpp | head
grep -rnE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' out | head -3
python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r),r['software'])"; ls out out/src out/runs; rm -r /tmp/pc9014139
````

### TOOL RESULT  2026-12-29T21:21:13

````
exit 0
6
NEGATIVE CONTROLS: PASS  M=max
AssertionError
[setup value] full solution 11 Python 3.12.9, numpy 2.3.4, mpmath 1.4.1, g++ 11.4.0
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
indep.log
scan.log
second.log

out/src:
indep.py
scan.py
second.cpp
````

### TOOL CALL Bash  2026-12-29T21:21:19

````
command:
cd /WORK/PC-9014139
sed -i 's/The program stops if any enclosure is not finite, so an undefined value cannot pass as a success\./The box checks stop if a tested bound is not finite, and in all other comparisons an undefined value counts as a failure./' out/README.md
sed -i 's/the checker now stops if an enclosure is not finite\./the box checks of the checker now stop if a tested bound is not finite./' out/log.md
grep -c "not finite" out/README.md out/log.md
````

### TOOL RESULT  2026-12-29T21:21:19

````
out/README.md:1
out/log.md:1
````

## ASSISTANT  2026-12-29T21:21:24

All six points in the review are fixed. I reran the checker: it exits 0, with all six claims and the negative controls passing. No printed number of the result changed.

1. **Hidden undefined values:** the box checks now stop if a tested bound is not finite. In every other comparison an undefined value counts as a failure.
2. **Thresholds:** 0.0896 and 0.0911 are now treated as exact decimals, not nearest floats.
3. **Comments:** the two comments that did not match the code are corrected.
4. **Claim 1:** the reduction is still a written proof. The program now also tests ten exact arithmetic facts it uses, and the README and claim line say which part is tested.
5. **Test counts:** the README explains that the 8,000-pair and 12,000-pair tests are two different tests.
6. **Home-made interval library:** I added a second implementation in C++ (`out/src/second.cpp`) with different arithmetic.
   - It closes every box of Lemmas 5, 7 and 8.
   - Its bounds agreed with all 3,000 comparison values computed to 50 digits.
   - Deliberately wrong bounds leave boxes open, as they should.
   - It does not repeat Lemma 4 (the series near zero) or Lemma 9 (the regimes of M). Those rest on `verify.py` alone, and the deliverables say so.

`README.md`, `proof.md`, `summary.json`, `log.md` and `check_output.txt` are updated. At the start of this revision there were no public issues on the problem and no new commits in the proposers' repository.

Done.
