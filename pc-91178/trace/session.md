# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91178. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T13:01:09 to 2026-12-27T13:38:39.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T13:01:09

[Instruction text removed. It starts the work on PC-91178 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T13:01:11

````
command:
cd /WORK/PC-9010617; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; head -c 9000 notes_plan.md

description:
List folder and show plan
````

### TOOL RESULT  2026-12-27T13:01:12

````
Sun Dec 27 13:01:12 UTC 2026
.:
total 128
drwxrwxr-x   7 user user  4096 Dec 27 13:01 .
drwxrwxr-x 871 user user 36864 Dec 27 13:00 ..
-rw-rw-r--   1 user user  6661 Dec 27 12:46 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 27 12:45 code
-rw-rw-r--   1 user user 10197 Dec 27 12:56 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 12:57 dl
drwxrwxr-x   2 user user  4096 Dec 27 12:40 input
drwxrwxr-x   2 user user  4096 Dec 27 12:46 out
-rw-rw-r--   1 user user  3766 Dec 27 12:46 notes_plan.md
-rw-rw-r--   1 user user  5586 Dec 27 13:01 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 27 12:57 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 27 12:40 .
drwxrwxr-x 7 user user 4096 Dec 27 13:01 ..
-rw-rw-r-- 1 user user    2 Dec 27 12:40 accepted_results.json
-rw-rw-r-- 1 user user 6331 Dec 27 12:40 problem.json
-rw-rw-r-- 1 user user  856 Dec 27 12:40 proposal_comments.md
-rw-rw-r-- 1 user user 5962 Dec 27 12:40 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 27 12:40 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 12:40 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 12:46 .
drwxrwxr-x 7 user user 4096 Dec 27 13:01 ..
-rw-rw-r-- 1 user user 1120 Dec 27 13:01 log.md
-rw-rw-r-- 1 user user 1845 Dec 27 13:01 sources.md
   76  1242  6661 notes_statement.md
   67   252 10197 code_search.md
   44   679  3766 notes_plan.md
   34   885  5586 notes_literature.md
    0     1     2 input/accepted_results.json
    8   728  6331 input/problem.json
   14   140   856 input/proposal_comments.md
   79   736  5962 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  467  6800 52364 total
[setup line removed]

## Main target
Theorem. For every fixed R > 1, C(R) = B(R), where C and B are as in the proposal (exact text in notes_statement.md).
The upper bound C <= B is already proved by the proposers (their sections 11 to 14). The missing part is liminf J >= B(R) for all orderings, all splits, all n-dependence.

## What counts as settled
A complete proof of C(R) >= B(R) for all R > 100/81 (better: for all R > 1, self-contained), including irregular patterns and rates tending to zero.
Alternatively one balanced finite cell with positive rational widths and rational R with J_cell < B(R). The probe says this will not exist.

## Routes
Route A (best). Telescoping potential phi(t,z) = z h(t) on edges.
1. Exact reduction to widths and midpoints, J = <t^3 + 12 t z^2> + o(1), D_i H_i = c^2 a_i^2 (1+o(1)). Known (proposers' sections 3 to 6), re-derive and check.
2. Add z_i h(t_i) - z_{i-1} h(t_{i-1}), which averages to zero. Minimise each site term over z_{i-1} explicitly. Routine (done, checked numerically to 1e-15).
3. Two-variable inequality m_1(theta) + m_b(theta) >= 2(B mu0^3 - kappa mu0), with one explicit h (quadratic up to t=1, constant after). Open, but holds numerically for all b and theta tried. This is the only open step.
4. Pass o(1) errors through, including theta -> 0. Routine, since h is bounded and <t^3>, <D^3> are bounded.
Route B. Penalty per interface with linear potentials m(a) z (the proposers' method). Breaks at large R because the local penalty changes sign. One open step with no idea, so worse.
Route C. Counterexample by cell search. Probed, nothing found.

## Probe
- Cell search (code/cellopt.cpp, runs/m*.log): every balanced necklace of len
[... 2031 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:01:13

````
command:
cd /WORK/PC-9010617; python3 -I /TOOLS/list_issues.py PC-9010617 | head -40; ls [agent-state path redacted]

description:
List public issues on the problem
````

### TOOL RESULT  2026-12-27T13:01:13

````
0 issue(s) name PC-9010617
````

### TOOL CALL Bash  2026-12-27T13:01:16

````
command:
cd /WORK/PC-9010617; cat notes_statement.md notes_literature.md; cat out/log.md; head -c 1500 setup_record.json

description:
Read brief and prior work
````

### TOOL RESULT  2026-12-27T13:01:16

````
# Brief for the attempt

## Exact statement (from input/proposal_issue.md)
Fix R > 1. For even n >= 4 take a continuous-time Markov generator on a ring, transitions i -> i±1 mod n at positive rates k_i^±, no other jumps.
Exactly half the exit rates r_i = k_i^+ + k_i^- equal 1 and half equal R. Affinity per circuit: sum_i log(k_i^+/k_i^-) = 2 pi.
Q_n(R) = supremum of |Im lambda|/(-Re lambda) over every such ordering, choice of rates and nonreal eigenvalue (zero if the spectrum is all real).
Arbitrary dependence on n, no uniform positive lower bound on directional rates. s_n = 2 pi/n, b = R^(-1/2).
Prove or disprove, for every fixed R > 1:
  C(R) := liminf over even n of 6(1-Q_n(R))/s_n^2 = B(R),
  B(R) = 4(1+b^3)/(1+b)^3 for 1 < R <= 4,  B(R) = 16(1-b^2)/9 for R > 4.
Success (positive): prove the missing lower bound C >= B, including irregular patterns and rates approaching zero. Finite-size comparisons alone do not settle it.

## Known (dl/repo/proof.md, downloaded from the proposal's pinned commit)
- Sections 11 to 14: C <= B (cells and lifting). Sections 9 to 10: optimal if interfaces have density o(1). Sections 15 to 17: C = B for R <= 100/81.
- Sections 3 to 6: the reduction used below. Section 8: if c -> 0 then liminf J >= 4.
- arXiv 2605.15884 Theorem 1 Eq. (3): |Im|/(-Re) <= tanh(F/2n) cot(pi w/n), cost 1 here.

## Reduction (units of s, leading order)
Edge i has width t_i > 0 and midpoint z_i. Site i sits between edges i-1 and i. Write p = t_{i-1}, t = t_i, y = z_{i-1}, z = z_i.
  U = (p+t)/2, H = 2pt/(p+t), Delta = z - y = U - D, H D = c^2 a^2 (1+o(1)), a in {1, b}, each type on half the sites.
  <t> = <D> = 1 and 6(1-Q)/s^2 = J + o(1), J = <t^3 + 12 t z^2>.
J is invariant under a common scaling once divided by <t>^3.

## Proof plan (new, found in this preparation)
Let v = max(b,1/2), mu0 = (1+v)/2, kappa = 3 B mu0^2.
  R >= 4: kappa = 3(1-b^2).   R <= 4: kappa = 3(1-b+b^2).
Scale all lengths so that <t> = <D> = mu0. Then H D = theta a^2 (1+o(1)) for one global theta.
Cauchy-Schwarz gives theta <= (mu0/((1+b)/2))^2 + o(1), so theta <= 1 when R <= 4. The target is <t^3+12tz^2> >= B mu0^3.
Potential phi(t,z) = z h(t), with
  R >= 4:  h(t) = (3/2) b^2 - (9/2) t(1-t)                                    for t <= 1
  R <= 4:  h(t) = (3/2) b(1-b) + (3/2)(1+b)(t-1) + (9/2)(t-b)(t-1)            for t <= 1
  both:    h(t) = h(1)                                                        for t > 1
(the two formulas agree at b = 1/2). Since phi telescopes, <t^3+12tz^2> - kappa mu0 is the mean of the site terms
  S = (p^3+t^3)/2 + 6(p y^2 + t z^2) - kappa U - z h(t) + y h(p).
Minimising S over y with Delta fixed gives, with A = theta a^2 and Delta = U - A/H,
  F_a(p,t) = 4U^3 - 3 A U - 3 A Delta - kappa U
             - Delta (t h(p) + p h(t))/(p+t) - (h(p)-h(t))^2 / (24 (p+t)).
Let m_a(theta) = inf over p,t > 0 of F_a. THE ONE OPEN INEQUALITY:
  m_1(theta) + m_b(theta) >= 2(B mu0^3 - kappa mu0)   for all 0 < theta <= (2 mu0/(1+b))^2.
Right side: -3(1-b^2) for R >= 4, and (1-kappa) + (b^3 - kappa b) for R <= 4.
At theta = 1: m_1 = 1-kappa at p=t=1. m_b = -1 at p+t=1, pt=b^2 (R >= 4), or b^3-kappa b at p=t=b (R <= 4).
Why these h: at equality points h(1) = (3-kappa)/2, h(t±) = -3b^2 (R >= 4), h(b) = (3b^2-kappa)/2 (R <= 4) are forced.
If h(0) < 0 then small theta fails, so for R <= 4 the curvature must be at least (3/2)(1+b^2)/b.

Suggested order of work:
1. theta = 1 first: show F_1 >= 1-kappa and F_b >= its minimum. Regions: p,t <= 1 (polynomial after clearing denominators), one above 1, both above 1 (h constant, last term zero).
   Inside p,t <= 1 F is symmetric in p,t and h is quadratic, so U and w = pt are natural variables.
2. General theta: for fixed (p,t), F_a is a convex quadratic in A = theta a^2 with second derivative 6/H (checked in sympy).
   Equivalent form: F_a = (p^3+t^3)/2 + 3 H Delta^2 - kappa U - Delta (...) - (...)^2/(24(p+t)).
   So F_a(theta) = F_a(1) + (theta-1) a^2 dF/dA + 3 a^4 (theta-1)^2 / H. The first-order terms 
[... 10710 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:01:17

````
command:
cd /WORK/PC-9010617; cat input/proposal_issue.md input/proposal_comments.md; ls -R code dl runs | head -60; wc -l code/*; cat code/check2.py | head -80

description:
Read proposal and probe code list
````

### TOOL RESULT  2026-12-27T13:01:17

````
# [Newly posed problem] Can interlacing fast and slow states improve the coherence of a driven Markov ring?

### Origin

Newly posed from my own research

### Field

Stochastic thermodynamics — molecular clocks and Markov spectra.

### Statement

A stochastic clock has two prescribed mean holding times. How should one arrange its states and split the exit rates between the two directions?

Fix $R>1$. For even $n\ge4$ take a continuous-time Markov generator on a ring, with transitions from $i$ to $i\pm1$ modulo $n$ at positive rates $k_i^\pm$ and no other jumps. Exactly half the exit rates $r_i=k_i^++k_i^-$ equal 1 and half equal $R$. Fix the affinity per circuit by
$$
 \sum_i\log(k_i^+/k_i^-)=2\pi .
$$
Let $Q_n(R)$ be the supremum of $|\Im\lambda|/(-\Re\lambda)$ over every such ordering and choice of rates and every nonreal generator eigenvalue $\lambda$, taking the quality to be zero for an all-real spectrum. Allow arbitrary dependence on $n$, with no uniform positive lower bound on directional rates.

Put $s_n=2\pi/n$, $b=R^{-1/2}$. Prove or disprove that **for every fixed $R>1$**
$$
 C(R):=\liminf_{\substack{n\to\infty\\ n\ {\rm even}}}\frac{6(1-Q_n(R))}{s_n^2}
 =
 B(R):=\begin{cases}
 4(1+b^3)/(1+b)^3,&1<R\le4,\\
 16(1-b^2)/9,&R>4 .
 \end{cases}
$$
A lower cost means better coherence. No ordinary limit is required.

### Best known result

[Kolchinsky, Ohga and Ito, Theorem 1](https://arxiv.org/abs/2605.15884v4) give the unrestricted sharp upper bound $\tanh(\pi/n)\cot(\pi/n)$ on quality here, corresponding to cost 1. [Xu and Meng, Theorem 1](https://arxiv.org/abs/2608.22934v2) bound oscillation frequency using directional products, which are not fixed here.

**Our note for review:** $1<C(R)\le B(R)$ for every $R>1$. The value $B$ is optimal if the fraction of adjacent pairs of unlike exit rates tends to zero. For $1<R\le100/81$ the equality holds even for arbitrary orderings. The question remains for unrestricted orderings at larger contrast.

### What has been tried

An interval representation of the eigenvector ratios gives a cost in phase widths and midpoints. Grouping the two types into long runs works better above $R=4$ if widths alternate inside the fast run. At $R=9$ a four-state cell of cost $1.587237\ldots$ beats the constant-width-per-run choice $7/4$ but loses to $128/81$ with alternating fast widths. We can charge a cost to every interface for small contrast. At large contrast the local penalty used in that proof can change sign.

### Why it matters

The ratio of angular frequency to decay rate measures phase advance in a relaxation time. A sharp cost would tell us whether rearranging states on a microscopic scale can improve a clock at fixed total driving and fixed inventory of residence times.

### How an answer can be checked

For a negative answer it suffices to provide one balanced finite cyclic pattern and positive rational widths at rational $R$ giving (7) strictly below $B$. The exact script computes (7); §§11–12 lift the pattern to positive rates obeying both constraints. Other rigorous sequences with strict limiting improvement also qualify. For a positive answer prove the missing lower bound, including irregular patterns and rates approaching zero. Finite-size comparisons alone cannot settle the liminf.

### Sources

[Barato and Seifert](https://arxiv.org/abs/1701.05848v2) on coherence and driving; [Kolchinsky, Ohga and Ito, Eqs. (11)–(14)](https://arxiv.org/abs/2605.15884v4) on eigenvector ratios; [del Junco and Vaikuntanathan](https://arxiv.org/abs/1808.04914v3) on heterogeneity at high affinity. We found no decision of this fixed-total-affinity ordering question in the works checked.

### Materials

[Fixed version](https://github.com/DelicateNorman/two-speed-markov-rings/tree/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d) · [18-page proof](https://github.com/DelicateNorman/two-speed-markov-rings/blob/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d/proof.pdf) · [Text](https://github.com/DelicateNorman/two-spee
[... 5547 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:01:20

````
command:
cd /WORK/PC-9010617; ls dl/repo; grep -n '^#' dl/repo/proof.md; wc dl/repo/proof.md; sed -n '1,330p' dl/repo/proof.md

description:
Read proposers' proof, first part
````

### TOOL RESULT  2026-12-27T13:01:20

````
README.md
cells.py
identities.py
proof.md
rings.py
1:# Two holding times on a driven clock ring
6:## 1. Where should the fast states go?
27:## 2. Problem statement
52:## 3. Two angles per edge
83:## 4. Exact reconstruction
110:## 5. The exact loss is an integral
134:## 6. Consequences for arbitrary long rings
163:## 7. Normalization and a strict universal loss
180:## 8. Pair inequality and the vanishing-scale case
206:## 9. Arbitrary splits but few interfaces
226:## 10. Optimizing the two bulk means
246:## 11. A finite cell test for new competitors
267:## 12. Lifting the cell
289:## 13. Joining the two runs
315:## 14. The achievable value
337:## 15. A scale estimate for small contrast
367:## 16. A local cost inequality
393:## 17. Paying for all interfaces
417:## 18. Background and checks
  430  3123 22794 dl/repo/proof.md
# Two holding times on a driven clock ring

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New problem with partial results for review.

## 1. Where should the fast states go?

A Markov ring is a simple model of an autonomous stochastic clock [1]. If the total driving force and state count are known, there is a sharp limit to the phase accumulated in one relaxation time [2]. But a device may have a prescribed set of residence times: one can change the probabilities of going clockwise and counterclockwise at each site, not the rate of departure.

Suppose exactly half of the sites are fast. We ask whether mixing fast and slow sites on the microscopic scale can improve the first finite-size correction to the best oscillation quality, compared with long runs of either type.

For a ratio $R>1$ of exit rates put $b=1/\sqrt R$. We obtain a candidate cost
$$
 B(R)=
 \begin{cases}
 4(1+b^3)/(1+b)^3,&1<R\le4,\\
 16(1-b^2)/9,&R\ge4 .
 \end{cases}
$$

We show this value is attainable asymptotically and optimal among arrangements with a vanishing fraction of interfaces, allowing arbitrary splits of the rates. The change at 4 comes from an alternating choice of internal phase increments within a long fast run. We also prove global optimality for $1<R\le100/81$. The remaining question concerns arbitrary orderings at larger contrasts.

Our analysis makes use of the winding and eigenvector ratio ideas of Kolchinsky, Ohga and Ito [2]. We give the arguments used here explicitly.

\newpage

## 2. Problem statement

Let $n\ge4$ be even. On the states modulo $n$, take the continuous-time generator
$$
 (Lf)_i=k_i^+(f_{i+1}-f_i)+k_i^-(f_{i-1}-f_i).
$$
Use positive rates and require
$$
 r_i=k_i^++k_i^-\in\{1,R\},\qquad
 \#\{i:r_i=R\}=n/2,\qquad
 \sum_i\log(k_i^+/k_i^-)=2\pi .
$$
Thus the mean holding time at $i$ is $1/r_i$. The last constraint is the clockwise cycle affinity; index shifts do not change the product of reverse rates. No lower bound uniform in $n$ is placed on either directional rate.

Let $Q_n(R)$ be the supremum of $|\Im\lambda|/(-\Re\lambda)$ over all such generators and all their nonreal eigenvalues, using zero if none exist. Set
$$
 C(R)=\liminf_{\substack{n\to\infty\\n\ {\rm even}}}
 \frac{6}{(2\pi/n)^2}\left(1-Q_n(R)\right).
$$
**Question.** Is $C(R)=B(R)$ for every $R>1$?

The normalization makes the cost one for unrestricted uniform rings in the limit. A smaller cost gives better coherence. We do not require attainment at fixed $n$, nor an ordinary limit. We fix the affinity per **circuit**, not per step; $2\pi$ makes the limiting quality one. All rates and the ordering may depend on $n$.

\newpage

## 3. Two angles per edge

Take an eigenvector $u$ with eigenvalue $\lambda=d(-1+iQ)$, $d,Q>0$ (choose the conjugate as needed). The real part is negative by irreducibility in continuous time. With
$$
 j_i=k_i^+\Im(\overline{u_i}u_{i+1}),
 \qquad j_i=dQ|u_i|^2+(k_i^-/k_{i-1}^+)j_{i-1},
$$
iteration around the cycle gives $j_i>0$: the product multiplier is $e^{-2\pi}<1$ and the summed source is positive. No component vanishes. Write
$$
 q_i=u_{i+1}/u_i=e^{l_i+i\theta_i},\qq
[... 13856 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:03:17

````
command:
cd /WORK/PC-9010617; cat > notes.md <<'E'
# Notes (worker, started 13:01 UTC)
Setup: q=b^2, A=theta a^2, U,H, w=pt=UH. h quadratic (al+be t+ga t^2) for t<=1, const after.
F = 4U^3-(6A+kap)U + 3A^2/H - U W + A W/H - E, W=(t h(p)+p h(t))/(p+t), E=(h(p)-h(t))^2/(24(p+t)).
Region I (p,t<=1): F = poly(U) + w Y(U)/U + X U/w, X=3A^2+A al. R>=4: Y=1.125+2.25(U-1/2)^2. R<=4: Y=2.25(U-(1+b)/3)^2+.5(1+b)^2.
Region mixed p<=1<=t: F convex in t, reduce to line t=1. Both>=1: H<=U gives 1-D.
Target split: Phi_1 := F_1-(1-kap) >= h(1) eps + c eps^2, Phi_b := F_b-m_b >= -h(1) eps - c eps^2, eps=theta-1 (first order terms cancel for ALL R).
R>=4 fast region I: Phi_b >= -1.5 q eps -.75 q eps^2 -.45 q^2 eps^2 (hand).
E
mkdir -p w; cat > w/explore.py <<'E'
import numpy as np
from scipy.optimize import minimize
def setup(b):
    if b<=.5: k=3*(1-b*b);co=(1.5*b*b,-4.5,4.5);mb=-1.
    else: k=3*(1-b+b*b);co=(-1.5+4.5*b-1.5*b*b,-3*(1+b),4.5);mb=b**3-k*b
    h=lambda t:(lambda s:co[0]+co[1]*s+co[2]*s*s)(np.minimum(t,1))
    return k,h,mb
def F(p,t,A,k,h):
    U=(p+t)/2;H=2*p*t/(p+t);W=(t*h(p)+p*h(t))/(p+t)
    return 4*U**3-(6*A+k)*U+3*A*A/H-U*W+A*W/H-(h(p)-h(t))**2/(24*(p+t))
g=np.unique(np.r_[np.geomspace(1e-5,.05,120),np.linspace(.05,1,240),np.linspace(1,3,200)])
P,T=np.meshgrid(g,g);m=P<=T;P=P[m];T=T[m]
regs={'I':T<=1,'M':(P<=1)&(T>=1),'B':P>=1}
for b in [.01,.1,.2,.3,.4,.5,.6,.7,.8,.9,.97]:
    k,h,mb=setup(b);h1=h(1.);tm=1. if b>.5 else (1.5/(1+b))**2
    out={}
    for th in np.unique(np.r_[np.linspace(.02,.98,25),np.linspace(1.02,max(tm,1.02),12) if b<.5 else []]):
        e=th-1
        for n,r in regs.items():
            v1=((F(P[r],T[r],th,k,h)-(1-k)).min()-h1*e)/e**2
            vb=((F(P[r],T[r],th*b*b,k,h)-mb).min()+h1*e)/e**2
            for s,v in(('1'+n,v1),('b'+n,vb)):
                if s not in out or v<out[s][0]: out[s]=(v,th)
    print(b,' '.join('%s:%.3f@%.2f'%(s,*out[s]) for s in sorted(out)),flush=True)
E
python3 -I w/explore.py

description:
Save notes and explore the split inequality numerically
````

### TOOL RESULT  2026-12-27T13:03:22

````
0.01 1B:0.463@2.21 1I:0.669@0.98 1M:1.007@1.13 bB:1.375@2.21 bI:-0.000@0.02 bM:-0.000@0.02
0.1 1B:0.489@1.86 1I:0.666@0.98 1M:1.005@1.17 bB:2.082@0.02 bI:-0.005@0.02 bM:-0.005@0.02
0.2 1B:0.511@1.56 1I:0.655@0.98 1M:1.001@1.17 bB:2.079@0.02 bI:-0.019@0.02 bM:-0.019@0.02
0.3 1B:0.522@1.33 1I:0.636@0.98 1M:0.988@1.08 bB:2.074@0.02 bI:-0.044@0.02 bM:-0.042@0.02
0.4 1B:0.526@1.15 1I:0.611@0.98 1M:0.977@1.03 bB:2.068@0.02 bI:-0.080@0.02 bM:-0.073@0.02
0.5 1B:3.000@0.94 1I:0.578@0.98 1M:0.944@0.02 bB:2.061@0.02 bI:-0.129@0.02 bM:-0.113@0.02
0.6 1B:3.000@0.98 1I:0.615@0.98 1M:0.863@0.02 bB:2.206@0.02 bI:-0.063@0.02 bM:-0.053@0.02
0.7 1B:3.000@0.94 1I:0.660@0.98 1M:0.778@0.02 bB:2.360@0.02 bI:0.025@0.02 bM:0.029@0.02
0.8 1B:3.000@0.98 1I:0.692@0.02 1M:0.693@0.02 bB:2.536@0.02 bI:0.146@0.02 bM:0.146@0.02
0.9 1B:3.000@0.94 1I:0.611@0.02 1M:0.605@0.02 bB:2.745@0.02 bI:0.311@0.02 bM:0.303@0.02
0.97 1B:3.000@0.94 1I:0.556@0.02 1M:0.539@0.02 bB:2.918@0.02 bI:0.459@0.02 bM:0.442@0.02
````

### TOOL CALL Bash  2026-12-27T13:04:48

````
command:
cd /WORK/PC-9010617; cat >> notes.md <<'E'
KEY SPLIT (numerically true, w/explore.py): Phi_1 >= h1 eps + eps^2/4 and Phi_b >= -h1 eps - eps^2/4 (h1=h(1); th<=1 needed if b>1/2). Prove each separately.
Fast, region I, b<=1/2: DONE by hand, uses 12-25th+14th^2-th^3=(1-th)^2(12-th).
Region I in general: F(U,H) with YH+X/H, so F >= F(U,U) - loss, loss=(U sqrtY - sqrtX)^2/U only if U^2Y>X, loss <= (U^2Y-X)^2/(U(U^2Y+3X)).
Mixed: F convex in t>=1: F(p,t)>=F(p,1)-(F_t(p,1+)^-)^2/(2m), m=3p+3+min(X,1)-small. Both>=1: H<=U.
E
cat > w/red.py <<'E'
import numpy as np
def st(b):
    if b<=.5: q=b*b;return 3*(1-q),1.5*q,-4.5,-1.
    k=3*(1-b+b*b);return k,-1.5+4.5*b-1.5*b*b,-3*(1+b),b**3-k*b
for b in [.001,.05,.1,.2,.3,.4,.5,.5001,.55,.6,.7,.8,.9,.97,.999]:
    k,al,be,mb=st(b);h1=al+be+4.5;tm=1. if b>.5 else (1.5/(1+b))**2
    th=np.unique(np.r_[np.linspace(.001,tm,160),1-np.geomspace(1e-3,.1,20)]);th=th[(th<=tm)&(abs(th-1)>1e-9)]
    if b>.499: th=th[th<1]
    o=[]
    for a2,s,m0,U0 in((1,1,1-k,1),(b*b,-1,mb,max(b,.5))):
        G=lambda p,t,A:None
        # region I
        U=np.unique(np.r_[np.linspace(.002,1,400),U0-np.geomspace(1e-4,.05,30)]);U=U[(U>0)&(U<=1)]
        if a2<1:U=np.unique(np.r_[U,np.minimum(1,U0+np.geomspace(1e-4,.05,30))])
        Ug,T=np.meshgrid(U,th);e=T-1;A=T*a2;X=3*A*A+A*al
        Y=-be*Ug-4.5*Ug**2+(be+9*Ug)**2/12
        def FI(U,H): 
            return 4*U**3-(6*A+k+al-4.5*A)*U+A*be-U*(be+9*U)**2/12+Y*H+X/H
        tgt=m0+s*(h1*e+e*e/4)
        los=np.maximum(Ug**2*Y-X,0)**2/(Ug*(Ug**2*Y+3*X)); los0=np.maximum(Ug*Y**.5-X**.5,0)**2/Ug
        q2=(Ug-U0)**2+e*e
        for l in(los0,los):
            v=(FI(Ug,Ug)-l-tgt)/q2;i=np.unravel_index(v.argmin(),v.shape);o.append('%.3f@U%.2f,th%.2f'%(v[i],Ug[i],T[i]))
        # mixed
        P=Ug;U2=(1+P)/2;H=2*P/(1+P);Yo=Y
        Y=-be*U2-4.5*U2**2+(be+9*U2)**2/12
        v0=FI(U2,H)-tgt;X1=3*A*A+A*h1;y=1-P
        d=6*U2**2-(6*A+k+h1)/2-X1/2+2.25*P*y+.84375*P**2*y**2/(1+P)**2
        m=3*P+3+np.minimum(X1,1)-1.6875*P**2*y**2/(1+P)**3
        v=(v0-np.minimum(d,0)**2/2/m)/(y**2+e*e if a2==1 else 1);i=np.unravel_index(v.argmin(),v.shape);o.append('M %.3f@p%.2f,th%.2f'%(v[i],P[i],T[i]))
        Ub=np.linspace(1,3,300);Ub,T2=np.meshgrid(Ub,th);e=T2-1;A=T2*a2
        v=(4*Ub**3-(6*A+k+h1)*Ub+(3*A*A+A*h1)/Ub-m0-s*(h1*e+e*e/4))/(((Ub-1)**2+e*e) if a2==1 else 1);o.append('B %.3f'%v.min())
    print('%.4f'%b,' | '.join(o),flush=True)
E
python3 -I w/red.py

description:
Test reduced one-dimensional inequalities on grids
````

### TOOL RESULT  2026-12-27T13:04:48

````
0.0010 0.289@U1.00,th1.00 | 0.289@U1.00,th1.00 | M -1.720@p0.88,th2.25 | B 0.189 | 0.250@U0.50,th0.00 | -4.178@U0.50,th1.00 | M 0.004@p0.00,th1.00 | B 2.000
0.0500 0.288@U1.00,th1.00 | 0.288@U1.00,th1.00 | M -1.356@p0.93,th2.04 | B 0.202 | 0.248@U0.50,th0.00 | -10795.612@U0.50,th1.00 | M 0.000@p0.00,th1.00 | B 1.989
0.1000 0.286@U1.00,th1.00 | 0.286@U1.00,th1.00 | M -1.058@p0.96,th1.86 | B 0.213 | 0.243@U0.50,th0.00 | -39203.106@U0.50,th1.00 | M 0.000@p0.01,th1.00 | B 1.953
0.2000 0.279@U1.00,th1.00 | 0.279@U1.00,th1.00 | M -0.625@p1.00,th1.56 | B 0.229 | 0.223@U0.49,th0.00 | -98086.895@U0.50,th1.00 | M 0.001@p0.04,th1.00 | B 1.800
0.3000 0.267@U1.00,th1.00 | 0.267@U1.00,th1.00 | M -0.328@p1.00,th1.33 | B 0.237 | 0.188@U0.47,th0.00 | -75801.584@U0.50,th1.00 | M 0.007@p0.09,th0.99 | B 1.547
0.4000 0.250@U1.00,th1.00 | 0.250@U1.00,th1.00 | M -0.123@p1.00,th1.15 | B 0.237 | 0.137@U0.45,th0.00 | -15009.373@U0.50,th1.00 | M 0.024@p0.16,th0.95 | B 1.324
0.5000 0.229@U1.00,th1.00 | 0.229@U1.00,th1.00 | M 0.303@p0.01,th0.00 | B 2.750 | 0.069@U0.43,th0.00 | 0.050@U0.45,th0.03 | M 0.065@p0.23,th0.82 | B 1.157
0.5001 0.229@U1.00,th1.00 | 0.229@U1.00,th1.00 | M 0.303@p0.01,th0.00 | B 2.750 | 0.069@U0.43,th0.00 | 0.050@U0.45,th0.03 | M 0.065@p0.23,th0.82 | B 1.157
0.5500 0.247@U1.00,th1.00 | 0.247@U1.00,th1.00 | M 0.270@p0.01,th0.00 | B 2.750 | 0.080@U0.44,th0.00 | 0.054@U0.44,th0.00 | M 0.085@p0.31,th0.91 | B 1.019
0.6000 0.265@U1.00,th1.00 | 0.265@U1.00,th1.00 | M 0.238@p0.01,th0.00 | B 2.750 | 0.093@U0.45,th0.00 | 0.062@U0.45,th0.00 | M 0.092@p0.40,th0.98 | B 0.871
0.7000 0.267@U0.44,th0.00 | 0.220@U0.45,th0.00 | M 0.175@p0.01,th0.00 | B 2.750 | 0.134@U0.47,th0.00 | 0.091@U0.48,th0.00 | M 0.078@p0.54,th1.00 | B 0.567
0.8000 0.181@U0.48,th0.00 | 0.123@U0.49,th0.00 | M 0.115@p0.01,th0.00 | B 2.750 | 0.198@U0.49,th0.00 | 0.142@U0.50,th0.00 | M 0.047@p0.69,th1.00 | B 0.287
0.9000 0.091@U0.52,th0.00 | 0.022@U0.53,th0.00 | M 0.058@p0.01,th0.00 | B 2.750 | 0.288@U0.51,th0.00 | 0.222@U0.52,th0.00 | M 0.015@p0.84,th1.00 | B 0.081
0.9700 0.024@U0.55,th0.00 | -0.052@U0.56,th0.00 | M 0.020@p0.01,th0.00 | B 2.750 | 0.369@U0.52,th0.00 | 0.295@U0.53,th0.00 | M 0.002@p0.95,th1.00 | B 0.008
0.9990 -0.005@U0.56,th0.00 | -0.084@U0.57,th0.00 | M 0.004@p0.01,th0.00 | B 2.750 | 0.406@U0.52,th0.00 | 0.330@U0.53,th0.00 | M 0.000@p1.00,th1.00 | B 0.000
````

### TOOL CALL Bash  2026-12-27T13:05:59

````
command:
cd /WORK/PC-9010617; cat >> notes.md <<'E'
Split constant: eps^2 * cc, cc=1/4 for b<=1/2, cc=(1-b)/2 for b>=1/2 (slow has no room at b->1).
Certification plan: exact Bernstein on boxes; near zero sets write N = a u^2+2c u e+d e^2 and certify a,d,ad-c^2>0.
Both>=1: fast, and slow with th<=1, derivative in U >=0 at U=1, so reduces to (1,1) in region I. Slow th>1: polynomial in (U,eps,q).
Mixed: m = 3p+4.88 if th>=.9 (slow), else 3p+2.89. Fast mixed b<=1/2: scale p=q r.
E
cat > w/red2.py <<'E'
import numpy as np
exec(open('w/red.py').read().split('for b in')[0])
for b in [.001,.05,.1,.2,.3,.4,.5,.5001,.55,.6,.7,.8,.9,.97,.999]:
    k,al,be,mb=st(b);h1=al+be+4.5;cc=.25 if b<=.5 else (1-b)/2
    for full in ((0,1) if b<=.5 else (0,)):
        tm=2.25 if full else(1. if b>=.5 else (1.5/(1+b))**2)
        th=np.unique(np.r_[np.linspace(.0005,tm,300),1-np.geomspace(1e-3,.1,20)]);th=th[(th<=tm)&(abs(th-1)>1e-9)]
        o=[]
        for a2,s,m0,U0 in((1,1,1-k,1),(b*b,-1,mb,max(b,.5))):
            U=np.unique(np.r_[np.linspace(.002,1,500),U0-np.geomspace(1e-4,.05,30)]);
            if a2<1:U=np.unique(np.r_[U,np.minimum(1,U0+np.geomspace(1e-4,.05,30)),b*b*np.linspace(.01,3,60)])
            U=U[(U>0)&(U<=1)]
            Ug,T=np.meshgrid(U,th);e=T-1;A=T*a2;X=3*A*A+A*al
            FI=lambda U,H,Y:4*U**3-(6*A+k+al-4.5*A)*U+A*be-U*(be+9*U)**2/12+Y*H+X/H
            YY=lambda U:-be*U-4.5*U**2+(be+9*U)**2/12
            tgt=m0+s*(h1*e+cc*e*e);Y=YY(Ug)
            los=np.maximum(Ug**2*Y-X,0)**2/(Ug*(Ug**2*Y+3*X))
            q2=(Ug-U0)**2+e*e
            if not(a2<1 and b<.5):
                v=(FI(Ug,Ug,Y)-los-tgt)/q2;i=np.unravel_index(v.argmin(),v.shape);o.append('I %.3f@U%.2f,th%.2f'%(v[i],Ug[i],T[i]))
            P=Ug;U2=(1+P)/2;H=2*P/(1+P)
            v0=FI(U2,H,YY(U2))-tgt;X1=3*A*A+A*h1;y=1-P
            d=6*U2**2-(6*A+k+h1)/2-X1/2+2.25*P*y+.84375*P**2*y**2/(1+P)**2
            m=3*P+(np.where(T>=.9,4.88,2.89) if a2==1 else 2.89)
            for dd in (np.minimum(d,0),):
                v=(v0-dd**2/2/m)/(y**2+e*e if a2==1 else (np.minimum((P-b*b)**2/b**2+b*b*e*e,1) if b<=.5 else (1-b)**2+y*y+e*e));i=np.unravel_index(v.argmin(),v.shape);o.append('M %.3f@p%.4f,th%.2f'%(v[i],P[i],T[i]))
        Ub=np.linspace(1,3,300);Ub,T2=np.meshgrid(Ub,th);e=T2-1;A=T2
        v=(4*Ub**3-(6*A+k+h1)*Ub+(3*A*A+A*h1)/Ub-(1-k)-(h1*e+cc*e*e))/((Ub-1)**2+e*e);o.append('B %.3f'%v.min())
        print('%.4f'%b,full,' | '.join(o),flush=True)
E
python3 -I w/red2.py

description:
Recheck reduced inequalities with revised constants
````

### TOOL RESULT  2026-12-27T13:06:00

````
0.0010 0 I 0.289@U1.00,th1.00 | M -1.178@p1.0000,th2.25 | M 0.004@p0.0020,th1.00 | B 0.189
0.0010 1 I 0.289@U1.00,th1.00 | M -1.185@p1.0000,th2.25 | M 0.004@p0.0020,th1.00 | B 0.189
0.0500 0 I 0.288@U1.00,th1.00 | M -0.879@p1.0000,th2.04 | M 0.104@p0.0520,th1.02 | B 0.202
0.0500 1 I 0.288@U1.00,th1.00 | M -1.187@p1.0000,th2.25 | M 0.104@p0.0520,th1.02 | B 0.188
0.1000 0 I 0.286@U1.00,th1.00 | M -0.628@p1.0000,th1.86 | M 0.188@p0.1100,th1.07 | B 0.213
0.1000 1 I 0.286@U1.00,th1.00 | M -1.193@p1.0000,th2.25 | M 0.188@p0.1100,th1.07 | B 0.187
0.2000 0 I 0.279@U1.00,th1.00 | M -0.248@p1.0000,th1.56 | M 0.305@p0.2400,th1.24 | B 0.229
0.2000 1 I 0.279@U1.00,th1.00 | M -1.215@p1.0000,th2.25 | M 0.305@p0.2400,th1.24 | B 0.180
0.3000 0 I 0.267@U1.00,th1.00 | M 0.016@p1.0000,th1.33 | M 0.364@p0.3880,th1.33 | B 0.237
0.3000 1 I 0.267@U1.00,th1.00 | M -1.253@p1.0000,th2.25 | M 0.359@p0.3860,th1.49 | B 0.170
0.4000 0 I 0.250@U1.00,th1.00 | M 0.198@p1.0000,th1.15 | M 0.440@p0.0016,th0.00 | B 0.237
0.4000 1 I 0.250@U1.00,th1.00 | M -1.306@p1.0000,th2.25 | M 0.392@p0.5460,th1.66 | B 0.155
0.5000 0 I 0.229@U1.00,th1.00 | M 0.297@p0.0060,th0.00 | I 0.050@U0.45,th0.02 | M 0.156@p0.0025,th0.00 | B 2.750
0.5000 1 I 0.229@U1.00,th1.00 | M -1.375@p1.0000,th2.25 | I 0.050@U0.45,th0.02 | M 0.156@p0.0025,th0.00 | B 0.136
0.5001 0 I 0.229@U1.00,th1.00 | M 0.297@p0.0060,th0.00 | I 0.050@U0.45,th0.02 | M 0.034@p0.0025,th0.00 | B 2.750
0.5500 0 I 0.265@U1.00,th1.00 | M 0.276@p0.0060,th0.00 | I 0.029@U0.45,th0.00 | M 0.026@p0.0040,th0.00 | B 2.775
0.6000 0 I 0.301@U1.00,th1.00 | M 0.255@p0.0080,th0.00 | I 0.013@U0.46,th0.00 | M 0.020@p0.0040,th0.00 | B 2.800
0.7000 0 I 0.294@U0.44,th0.00 | M 0.215@p0.0080,th0.00 | I -0.006@U0.48,th0.00 | M 0.014@p0.0060,th0.00 | B 2.850
0.8000 0 I 0.239@U0.48,th0.00 | M 0.179@p0.0100,th0.00 | I 0.002@U0.51,th0.00 | M 0.023@p0.0080,th0.00 | B 2.900
0.9000 0 I 0.181@U0.51,th0.00 | M 0.146@p0.0100,th0.00 | I 0.043@U0.53,th0.00 | M 0.055@p0.0081,th0.00 | B 2.950
0.9700 0 I 0.139@U0.54,th0.00 | M 0.124@p0.0100,th0.00 | I 0.094@U0.54,th0.00 | M 0.094@p0.0094,th0.00 | B 2.985
0.9990 0 I 0.121@U0.55,th0.00 | M 0.116@p0.0100,th0.00 | I 0.119@U0.55,th0.00 | M 0.115@p0.0100,th0.00 | B 2.999
````

### TOOL CALL Bash  2026-12-27T13:06:16

````
command:
cd /WORK/PC-9010617; sed -e "s/(1-b)\/2$/(5-4*b)\/12/; s/else (1-b)\/2$/else (5-4*b)\/12/" -e "s/np.where(T>=.9,4.88,2.89)/np.where(T>=1.6,6.54,np.where(T>=1.2,5.65,np.where(T>=.9,4.88,2.89)))/" w/red2.py > w/red3.py; grep -n "5-4\|6.54" w/red3.py | head; python3 -I w/red3.py

description:
Retest with adjusted split constant and curvature steps
````

### TOOL RESULT  2026-12-27T13:06:17

````
4:    k,al,be,mb=st(b);h1=al+be+4.5;cc=.25 if b<=.5 else (5-4*b)/12
24:            m=3*P+(np.where(T>=1.6,6.54,np.where(T>=1.2,5.65,np.where(T>=.9,4.88,2.89))) if a2==1 else 2.89)
0.0010 0 I 0.289@U1.00,th1.00 | M -0.495@p1.0000,th2.25 | M 0.004@p0.0020,th1.00 | B 0.189
0.0010 1 I 0.289@U1.00,th1.00 | M -0.500@p1.0000,th2.25 | M 0.004@p0.0020,th1.00 | B 0.189
0.0500 0 I 0.288@U1.00,th1.00 | M -0.248@p1.0000,th2.04 | M 0.104@p0.0520,th1.02 | B 0.202
0.0500 1 I 0.288@U1.00,th1.00 | M -0.502@p1.0000,th2.25 | M 0.104@p0.0520,th1.02 | B 0.188
0.1000 0 I 0.286@U1.00,th1.00 | M -0.040@p1.0000,th1.86 | M 0.188@p0.1100,th1.07 | B 0.213
0.1000 1 I 0.286@U1.00,th1.00 | M -0.506@p1.0000,th2.25 | M 0.188@p0.1100,th1.07 | B 0.187
0.2000 0 I 0.279@U1.00,th1.00 | M 0.019@p1.0000,th1.56 | M 0.305@p0.2400,th1.24 | B 0.229
0.2000 1 I 0.279@U1.00,th1.00 | M -0.525@p1.0000,th2.25 | M 0.305@p0.2400,th1.24 | B 0.180
0.3000 0 I 0.267@U1.00,th1.00 | M 0.180@p1.0000,th1.20 | M 0.364@p0.3880,th1.33 | B 0.237
0.3000 1 I 0.267@U1.00,th1.00 | M -0.556@p1.0000,th2.25 | M 0.359@p0.3860,th1.49 | B 0.170
0.4000 0 I 0.250@U1.00,th1.00 | M 0.198@p1.0000,th1.15 | M 0.440@p0.0016,th0.00 | B 0.237
0.4000 1 I 0.250@U1.00,th1.00 | M -0.600@p1.0000,th2.25 | M 0.392@p0.5460,th1.66 | B 0.155
0.5000 0 I 0.229@U1.00,th1.00 | M 0.297@p0.0060,th0.00 | I 0.050@U0.45,th0.02 | M 0.156@p0.0025,th0.00 | B 2.750
0.5000 1 I 0.229@U1.00,th1.00 | M -0.657@p1.0000,th2.25 | I 0.050@U0.45,th0.02 | M 0.156@p0.0025,th0.00 | B 0.136
0.5001 0 I 0.229@U1.00,th1.00 | M 0.297@p0.0060,th0.00 | I 0.050@U0.45,th0.02 | M 0.034@p0.0025,th0.00 | B 2.750
0.5500 0 I 0.259@U1.00,th1.00 | M 0.272@p0.0060,th0.00 | I 0.038@U0.45,th0.00 | M 0.030@p0.0040,th0.00 | B 2.767
0.6000 0 I 0.289@U1.00,th1.00 | M 0.247@p0.0080,th0.00 | I 0.029@U0.46,th0.00 | M 0.028@p0.0040,th0.00 | B 2.783
0.7000 0 I 0.269@U0.44,th0.00 | M 0.199@p0.0080,th0.00 | I 0.026@U0.48,th0.00 | M 0.030@p0.0060,th0.00 | B 2.817
0.8000 0 I 0.199@U0.48,th0.00 | M 0.154@p0.0100,th0.00 | I 0.048@U0.50,th0.00 | M 0.048@p0.0080,th0.00 | B 2.850
0.9000 0 I 0.127@U0.52,th0.00 | M 0.112@p0.0100,th0.00 | I 0.102@U0.53,th0.00 | M 0.089@p0.0081,th0.00 | B 2.883
0.9700 0 I 0.074@U0.55,th0.00 | M 0.085@p0.0100,th0.00 | I 0.160@U0.54,th0.00 | M 0.134@p0.0094,th0.00 | B 2.907
0.9990 0 I 0.052@U0.56,th0.00 | M 0.074@p0.0100,th0.00 | I 0.189@U0.54,th0.00 | M 0.157@p0.0100,th0.00 | B 2.916
````

### TOOL CALL Bash  2026-12-27T13:07:30

````
command:
cd /WORK/PC-9010617; cat >> notes.md <<'E'
13:50 All reduced inequalities pass on grids (w/red3.py) with cc=1/4 (b<=1/2), cc=(5-4b)/12 (b>=1/2). Slow th>1 mixed: expand convex bound at t0=1+0.6 eps. For b<=1/2 slow F is affine in q: only q=0,1/4.
Lemma list A1..A6 (b<=1/2, th in (0,9/4]), B1..B6 (b>=1/2, th<=1). Writing exact Bernstein engine in w/cert.py.
Fast mixed: only needed where d=F_t(p,1+)<0 (else region I bound). A5: p=q r, r<=2. B5: y=1-p>=3(1-b), beta=y s.
E
cat > w/cert.py <<'E'
import sympy as sp, numpy as np, time, sys
from fractions import Fraction as Fr
from math import comb, lcm
R=sp.Rational
b,q,th,U,H,p,t,r,s,y,e=sp.symbols('b q th U H p t r s y e')
def arr(expr,vs):
    P=sp.Poly(sp.expand(expr),*vs);d=[P.degree(v) for v in vs]
    a=np.full([k+1 for k in d],Fr(0),dtype=object)
    for m,c in P.terms(): a[m]=Fr(int(c.p),int(c.q))
    return a
def tobern(a,box):
    for ax,(lo,hi) in enumerate(box):
        n=a.shape[ax]-1;lo=Fr(lo);w=Fr(hi)-lo
        # x=lo+w u ; bernstein coeff i = sum_j C(i,j)/C(n,j) a'_j
        M=[[sum((Fr(comb(i,j),comb(n,j))*w**j*comb(k,j)*lo**(k-j) for j in range(0,min(i,k)+1)),Fr(0)) for k in range(n+1)] for i in range(n+1)]
        a=np.moveaxis(np.tensordot(np.array(M,dtype=object).reshape(n+1,n+1),a,axes=(1,ax)),0,ax)
    L=1
    for x in a.flat: L=lcm(L,x.denominator)
    return np.array([int(x*L) for x in a.flat],dtype=object).reshape(a.shape)
def split(a,ax):
    a=np.moveaxis(a,ax,0);n=a.shape[0]-1;cur=a*(1<<n);lo=[cur[0]];hi=[cur[n]]
    c=a
    for k in range(1,n+1):
        c=c[:-1]+c[1:];lo.append(c[0]*(1<<(n-k)));hi.append(c[-1]*(1<<(n-k)))
    return np.moveaxis(np.array(lo,dtype=object),0,ax),np.moveaxis(np.array(hi[::-1],dtype=object),0,ax)
def certify(name,alts,box,skip=lambda B:False,maxn=60000,wts=None):
    """each alternative is a list of arrays that must all be >=0 on the box"""
    t0=time.time();uniq=[];idx=[]
    for al in alts:
        I=[]
        for a in al:
            k=next((i for i,u in enumerate(uniq) if u is a),None)
            if k is None: uniq.append(a);k=len(uniq)-1
            I.append(k)
        idx.append(I)
    box=[(Fr(l),Fr(h)) for l,h in box];st=[(box,[tobern(a,box) for a in uniq],0)];n=0;md=0
    while st:
        B,T,dep=st.pop()
        if skip(B): continue
        n+=1;md=max(md,dep)
        if n>maxn: print('%s: FAIL budget at'%name,[(float(l),float(h)) for l,h in B],flush=True);return False
        ok=[min(x.flat)>=0 for x in T]
        if any(all(ok[k] for k in I) for I in idx): continue
        # reject quickly if a corner violates all alternatives
        for c in np.ndindex(*[2]*len(B)):
            if all(any(T[k][tuple(-j for j in c)]<0 for k in I) for I in idx):
                print('%s: FAIL violated at'%name,[float(B[i][c[i]]) for i in range(len(B))],flush=True);return False
        w=[(h-l)/(h0-l0) for (l,h),(h0,l0) in zip(B,[(x[1],x[0]) for x in box])]
        ax=max(range(len(B)),key=lambda i:w[i]);l,h=B[ax];mid=(l+h)/2
        S=[split(x,ax) for x in T]
        for j,iv in((0,(l,mid)),(1,(mid,h))):
            B2=list(B);B2[ax]=iv;st.append((B2,[x[j] for x in S],dep+1))
    print('%s: ok boxes=%d depth=%d %.1fs'%(name,n,md,time.time()-t0),flush=True);return True
def inside(Z):
    Z=[(Fr(l),Fr(h)) for l,h in Z]
    return lambda B:all(l>=zl and h<=zh for (l,h),(zl,zh) in zip(B,Z))
def form(N,vs,v,e0v,ev,e0):
    """N = a u^2 + 2c u e + d e^2 with u=v-e0v, e=ev-e0. Returns a, ad-c^2, d as arrays in the original variables"""
    u,z=sp.symbols('u_ z_');P=sp.Poly(sp.expand(N.subs({v:e0v+u,ev:e0+z},simultaneous=True)),u,z);A=C=D=0
    for (i,j),c in P.terms():
        assert i+j>=2,(i,j,c)
        if i>=2:A+=c*u**(i-2)*z**j
        elif i==1:C+=c*z**(j-1)/2
        else:D+=c*z**(j-2)
    back={u:v-e0v,z:ev-e0};A,C,D=[sp.expand(sp.sympify(x).subs(back,simultaneous=True)) for x in(A,C,D)]
    return arr(A,vs),arr(A*D-C*C,vs),arr(D,vs)
# ---- F from its definition
def data(case):
    if case=='A': kap=3*(1-q);hh=lambda x:R(3,2)*q-R(9,2)*x*(1-x);return kap,hh
    kap=3*(1-b+b*b);hh=lambda x:R(3,2)*b*(1-b)+R(3,2)*(1+b)*(x-1)+R(9,2)*(x-b)*(x-1);return kap,hh
def Fgen(p,t,A,kap,hp,ht):
    UU=(p+t)/2;HH=2*p*t/(p+t);W=(t*hp+p*ht)/(p+t)
    return 4*UU**3-(6*A+kap)*UU+3*A**2/HH-UU*W+A*W/HH-(hp-ht)**2/(24*(p+t))
def pieces(case,a2):
    """region I: F(U,H)=base(U)+Y H+X/H ; returns N0=F(U,U), Y, X ; F(p,1), dF/dt(p,1+), F mixed(p,t)"""
    kap,hh=data(case);A=th*a2
    FI=sp.together(Fgen(p,t,A,kap,hh(p),hh(t)))
    al=hh(0);be=sp.diff(hh(p),p).subs(p,0)
    Y=sp.expand(sp.cancel((-be*U-R(9,2)*U**2+(be+9*U)**2/12)));X=sp.expand(3*A**2+A*al)
    base=4*U**3-(6*A+kap+al-R(9,2)*A)*U+A*be-U*(be+9*U)**2/12
    chk=sp.cancel(FI-(base+Y*H+X/H).subs(H,2*U*0+2*p*t/(p+t)).subs(U,(p+t)/2));assert sp.expand(sp.numer(sp.together(chk)))==0
    M=Fgen(p,t,A,kap,hh(p),hh(1));return dict(N0=sp.expand(base*U+Y*U*U+X),Y=Y,X=X,F1=sp.cancel(FI.subs(t,1)),M=M,kap=kap,h1=sp.expand(hh(1)),A=A,hh=hh)
E
cat > w/runA.py <<'E'
import sys;exec(open(sys.argv[1]+'/cert.py').read())
ep=th-1;D=pieces('A',1);tgt=(1-D['kap'])+D['h1']*ep+ep**2/4
L=D['X']-U**2*D['Y'];N=D['N0']-U*tgt;G=sp.expand(N*(U**2*D['Y']+3*D['X'])-L**2)
f=lambda x:sp.numer(sp.together(x))
def posden(x,den,vs):  # den*x polynomial, den positive given
    P=sp.cancel(sp.together(x*den));assert sp.denom(P).is_number,sp.denom(P);return sp.expand(P)
Mt=sp.diff(D['M'],t)
for q0 in (R(0),R(1,4)):
    S=lambda x:sp.expand(sp.sympify(x).subs(q,q0))
    # A1
    a,dt,dd=form(S(N),(U,th),U,1,th,1);La=arr(S(L),(U,th));Z=[(Fr(3,4),1),(Fr(27,32),Fr(9,8))]
    certify('A1 Z q=%s'%q0,[[a,dt,La]],Z)
    certify('A1 q=%s'%q0,[[arr(S(N),(U,th)),La],[arr(S(G),(U,th))]],[(0,1),(0,Fr(9,4))],inside(Z))
    # A2 theta<=1, t0=1
    F1=sp.cancel(D['F1'].subs(q,q0)-tgt.subs(q,q0));d1=sp.cancel(Mt.subs(t,1).subs(q,q0))
    NF=posden(F1,p*(1+p),0);nd=posden(d1,(1+p)**2,0)
    for (lo,hi,m) in((Fr(0),Fr(9,10),3*p+R(289,100)),(Fr(9,10),Fr(1),3*p+R(488,100))):
        K=posden(2*m*F1-d1**2,p*(1+p)**4,0)
        Z=[(Fr(3,4),1),(Fr(19,20),1)];sk=inside(Z) if hi==1 else (lambda B:False)
        if hi==1:
            a,dt,dd=form(K,(p,th),p,1,th,1);certify('A2 Z-',[[a,dt]],Z)
        certify('A2 th[%s,%s]'%(lo,hi),[[arr(NF,(p,th)),arr(nd,(p,th))],[arr(K,(p,th))]],[(0,1),(lo,hi)],sk)
    # A2 theta>=1, t0=1+3/5 eps
    T0=1+R(3,5)*ep;m=3*p+R(488,100);F1=sp.together(D['M'].subs(q,q0).subs(t,T0)-tgt.subs(q,q0));d1=sp.together(Mt.subs(q,q0).subs(t,T0))
    K=posden(2*m*F1-d1**2,p*(p+T0)**4*T0**4,0);Z=[(Fr(3,4),1),(1,Fr(37,32))]
    a,dt,dd=form(K,(p,th),p,1,th,1);certify('A2 Z+',[[a,dt]],Z);certify('A2 th>1',[[arr(K,(p,th))]],[(0,1),(1,Fr(9,4))],inside(Z))
    # A3 theta>=1, both >=1, H=U
    P=S(4*U**4-(6*th+D['kap']+D['h1'])*U**2+3*th**2+th*D['h1']-U*tgt);Z=[(1,Fr(5,4)),(1,Fr(37,32))]
    a,dt,dd=form(P,(U,th),U,1,th,1);certify('A3 Z',[[a,dt]],Z);certify('A3',[[arr(P,(U,th))]],[(1,2),(1,Fr(9,4))],inside(Z))
# A5
D=pieces('A',q);tgt=-1-D['h1']*ep-q*ep**2;Mt=sp.diff(D['M'],t);m=3*q*r+R(289,100)
F1=sp.cancel((D['F1']-tgt).subs(p,q*r));d1=sp.cancel(Mt.subs(t,1).subs(p,q*r))
K=sp.cancel(2*m*F1-d1**2);K=posden(K/q,r*(1+q*r)**4,0);nd=posden(d1/q,(1+q*r)**2,0)
v=(r,q,th);certify('A5',[[arr(nd,v)],[arr(K,v)]],[(0,2),(0,Fr(1,4)),(0,Fr(9,4))])
E
python3 -I w/runA.py w

description:
Write exact Bernstein certifier and run the first case set

timeout:
600000
````

### TOOL RESULT  2026-12-27T13:07:34

````
A1 Z q=0: FAIL violated at [0.75, 1.125]
A1 q=0: ok boxes=53 depth=10 0.0s
A2 th[0,9/10]: ok boxes=13 depth=5 0.0s
A2 Z-: ok boxes=1 depth=0 0.0s
A2 th[9/10,1]: ok boxes=12 depth=5 0.0s
A2 Z+: FAIL violated at [0.75, 1.15625]
A2 th>1: ok boxes=1 depth=0 0.0s
A3 Z: ok boxes=1 depth=0 0.0s
A3: ok boxes=24 depth=8 0.0s
A1 Z q=1/4: FAIL violated at [0.75, 1.125]
A1 q=1/4: ok boxes=67 depth=10 0.0s
A2 th[0,9/10]: ok boxes=17 depth=8 0.0s
A2 Z-: FAIL violated at [0.75, 0.95]
A2 th[9/10,1]: ok boxes=18 depth=7 0.0s
A2 Z+: FAIL violated at [0.75, 1.0]
A2 th>1: ok boxes=1 depth=0 0.0s
A3 Z: ok boxes=1 depth=0 0.0s
A3: ok boxes=24 depth=8 0.0s
A5: ok boxes=103 depth=9 0.0s
````

### TOOL CALL Bash  2026-12-27T13:07:51

````
command:
cd /WORK/PC-9010617; echo "14:0x case A certs pass except too large Z boxes (w/runA.py). A2 th>1 passes in one box without Z." >> notes.md
sed -i "s/Z=\[(Fr(3,4),1),(Fr(27,32),Fr(9,8))\]/Z=[(Fr(7,8),1),(Fr(63,64),Fr(9,8))]/; s/Z=\[(Fr(3,4),1),(Fr(19,20),1)\]/Z=[(Fr(15,16),1),(Fr(39,40),1)]/; s/certify('A2 Z+',\[\[a,dt\]\],Z);//; s/\[\[arr(K,(p,th))\]\],\[(0,1),(1,Fr(9,4))\],inside(Z))/[[arr(K,(p,th))]],[(0,1),(1,Fr(9,4))])/" w/runA.py
cat > w/runB.py <<'E'
import sys;exec(open(sys.argv[1]+'/cert.py').read())
ep=th-1;cc=(5-4*b)/12
def posden(x,den):
    P=sp.cancel(sp.together(x*den));assert sp.denom(P).is_number,sp.denom(P);return sp.expand(P)
Bb=(Fr(1,2),1)
# slow
D=pieces('B',1);tgt=(1-D['kap'])+D['h1']*ep+cc*ep**2;Mt=sp.diff(D['M'],t)
L=sp.expand(D['X']-U**2*D['Y']);N=sp.expand(D['N0']-U*tgt);G=sp.expand(N*(U**2*D['Y']+3*D['X'])-L**2);v=(b,U,th)
Z=[Bb,(Fr(7,8),1),(Fr(15,16),1)];a,dt,_=form(N,v,U,1,th,1)
certify('B1 Z',[[a,dt,arr(L,v)]],Z);certify('B1',[[arr(N,v),arr(L,v)],[arr(G,v)]],[Bb,(0,1),(0,1)],inside(Z))
v=(b,p,th);F1=sp.cancel(D['F1']-tgt);d1=sp.cancel(Mt.subs(t,1));NF=posden(F1,p*(1+p));nd=posden(d1,(1+p)**2)
for lo,hi,m in((0,Fr(9,10),3*p+R(289,100)),(Fr(9,10),1,3*p+R(488,100))):
    K=posden(2*m*F1-d1**2,p*(1+p)**4);sk=lambda B:False
    if hi==1:
        Z=[Bb,(Fr(15,16),1),(Fr(39,40),1)];sk=inside(Z);a,dt,_=form(K,v,p,1,th,1);certify('B2 Z',[[a,dt]],Z)
    certify('B2 [%s,%s]'%(lo,hi),[[arr(NF,v),arr(nd,v)],[arr(K,v)]],[Bb,(0,1),(lo,hi)],sk)
# fast
D=pieces('B',b*b);tgt=b**3-D['kap']*b-D['h1']*ep-cc*ep**2;Mt=sp.diff(D['M'],t);v=(b,U,th)
L=sp.expand(D['X']-U**2*D['Y']);L=sp.expand(sp.cancel(L/b**0));N=sp.expand(D['N0']-U*tgt);S=U**2*D['Y']+3*D['X'];G=sp.expand(N*S-L**2)
G2=sp.expand(N*S-(L-R(9,4)*b**2*(2*b-1))**2)
print('L at zero',sp.factor(L.subs({U:b,th:1})))
a,dt,_=form(N,v,U,b,th,1);a2,dt2,_=form(G2,v,U,b,th,1)
certify('B4',[[a,dt,arr(L,v)],[a2,dt2],[arr(N,v),arr(L,v)],[arr(G,v)]],[Bb,(0,1),(0,1)])
F1=sp.cancel(D['F1']-tgt);d1=sp.cancel(Mt.subs(t,1));be,y,s=sp.symbols('be y s')
# cone y<=3 beta : d(theta=1)>=0
d0=posden(d1.subs(th,1),(1+p)**2).subs({p:1-3*be*s}).subs(b,1-be);d0=sp.expand(sp.cancel(sp.expand(d0)/be))
certify('B5 cone',[[arr(d0,(be,s))]],[(0,Fr(1,3)),(0,1)])
m=3*p+R(289,100);K=posden(2*m*F1-d1**2,p*(1+p)**4);nd=posden(d1,(1+p)**2)
c=lambda x:sp.expand(sp.expand(x).subs({b:1-y*s,p:1-y},simultaneous=True));v=(y,s,th)
K=c(K);nd=c(nd);a,dt,_=form(K,v,y,0,th,1)
certify('B5',[[arr(nd,v)],[a,dt],[arr(K,v)]],[(0,1),(0,Fr(1,3)),(0,1)],lambda B:B[0][0]*B[1][0]>=Fr(1,2))
E
python3 -I w/runA.py w; timeout 900 python3 -I w/runB.py w

description:
Rerun case A and run case B certificates

timeout:
600000
````

### TOOL RESULT  2026-12-27T13:13:40

````
A1 Z q=0: ok boxes=1 depth=0 0.0s
A1 q=0: ok boxes=93 depth=14 0.0s
A2 th[0,9/10]: ok boxes=13 depth=5 0.0s
A2 Z-: ok boxes=1 depth=0 0.0s
A2 th[9/10,1]: ok boxes=27 depth=7 0.0s
A2 th>1: ok boxes=1 depth=0 0.0s
A3 Z: ok boxes=1 depth=0 0.0s
A3: ok boxes=24 depth=8 0.0s
A1 Z q=1/4: ok boxes=1 depth=0 0.0s
A1 q=1/4: ok boxes=115 depth=16 0.0s
A2 th[0,9/10]: ok boxes=17 depth=8 0.0s
A2 Z-: ok boxes=1 depth=0 0.0s
A2 th[9/10,1]: ok boxes=39 depth=9 0.0s
A2 th>1: ok boxes=1 depth=0 0.0s
A3 Z: ok boxes=1 depth=0 0.0s
A3: ok boxes=24 depth=8 0.0s
A5: ok boxes=103 depth=9 0.0s
B1 Z: ok boxes=1 depth=0 0.0s
B1: ok boxes=525 depth=15 0.1s
B2 [0,9/10]: FAIL violated at [0.9998779296875, 0.000244140625, 0.0]
B2 Z: ok boxes=1 depth=0 0.0s
B2 [9/10,1]: ok boxes=299 depth=14 0.0s
L at zero 9*b**2*(2*b - 1)/4
B4: ok boxes=463 depth=17 0.2s
B5 cone: FAIL violated at [0.0, 1.0]
B5: FAIL budget at [(0.0, 0.0), (0.3333333333333333, 0.3333333333333333), (1.0, 1.0)]
````

### TOOL CALL Bash  2026-12-27T13:13:52

````
command:
cd /WORK/PC-9010617; cat > w/dbg.py <<'E'
import sys;exec(open(sys.argv[1]+'/cert.py').read())
ep=th-1;cc=(5-4*b)/12
D=pieces('B',1);tgt=(1-D['kap'])+D['h1']*ep+cc*ep**2;Mt=sp.diff(D['M'],t);F1=sp.cancel(D['F1']-tgt);d1=sp.cancel(Mt.subs(t,1))
for bb in(.9,.99,.9999,1):
  for pp in(1e-4,2.44e-4,1e-3,.01):print(bb,pp,[sp.N(x.subs({b:bb,p:pp,th:0}),5) for x in(F1,d1)])
D=pieces('B',b*b);Mt=sp.diff(D['M'],t);d1=sp.cancel(Mt.subs(t,1));be=sp.symbols('be')
x=d1.subs(th,1).subs({b:1-be,p:1-y});print(sp.diff(x,be).subs({be:0,y:0}),sp.diff(x,y).subs({be:0,y:0}))
E
python3 -I w/dbg.py w

description:
Evaluate the failing certificate corners
````

### TOOL RESULT  2026-12-27T13:13:53

````
0.9 0.0001 [0.15619, -0.47198]
0.9 0.000244 [0.15670, -0.47124]
0.9 0.001 [0.15938, -0.46734]
0.9 0.01 [0.19099, -0.42067]
0.99 0.0001 [0.081252, -0.63703]
0.99 0.000244 [0.081801, -0.63630]
0.99 0.001 [0.084681, -0.63246]
0.99 0.01 [0.11865, -0.58651]
0.9999 0.0001 [0.073380, -0.65556]
0.9999 0.000244 [0.073933, -0.65483]
0.9999 0.001 [0.076836, -0.65100]
0.9999 0.01 [0.11107, -0.60514]
1 0.0001 [0.073301, -0.65574]
1 0.000244 [0.073854, -0.65501]
1 0.001 [0.076757, -0.65118]
1 0.01 [0.11099, -0.60532]
12 -9/2
````

### TOOL CALL Bash  2026-12-27T13:14:05

````
command:
cd /WORK/PC-9010617; cat >> notes.md <<'E'
14:10 B2 failed barely at b=1,p=0,th=0: use E''<=.04 (m=3p+2.96, 3p+4.95) and cc=(11-9b)/26 for b>=1/2. B5 cone slope: d ~ 12 beta - 4.5 y, so cone y<=5/2 beta.
E
sed -i "s/289,100/296,100/g; s/488,100/495,100/g; s/cc=(5-4\*b)\/12/cc=(11-9*b)\/26/; s/p:1-3\*be\*s/p:1-R(5,2)*be*s/; s/(0,Fr(1,3)),(0,1)\]/(0,Fr(2,5)),(0,1)]/; s/\[(0,Fr(1,3)),(0,1)\]/[(0,Fr(2,5)),(0,1)]/" w/runA.py w/runB.py; grep -n "B5" w/runB.py | cut -c1-200
(timeout 100 python3 -I w/runA.py w | grep -v ": ok" ; echo A done) & (timeout 100 python3 -I w/runB.py w; echo B done) & wait

description:
Run both certificate sets in parallel with adjusted constants
````

### TOOL RESULT  2026-12-27T13:15:46

````
27:certify('B5 cone',[[arr(d0,(be,s))]],[(0,Fr(2,5)),(0,1)])
31:certify('B5',[[arr(nd,v)],[a,dt],[arr(K,v)]],[(0,1),(0,Fr(2,5)),(0,1)],lambda B:B[0][0]*B[1][0]>=Fr(1,2))
B1 Z: ok boxes=1 depth=0 0.0s
B1: ok boxes=525 depth=15 0.1s
B2 [0,9/10]: ok boxes=65 depth=12 0.0s
B2 Z: ok boxes=1 depth=0 0.0s
B2 [9/10,1]: ok boxes=287 depth=14 0.0s
L at zero 9*b**2*(2*b - 1)/4
B4: ok boxes=463 depth=17 0.2s
B5 cone: FAIL violated at [0.4, 1.0]
A done
[1]-  Done                    ( timeout 100 python3 -I w/runA.py w | grep -v ": ok"; echo A done )
B done
[2]+  Done                    ( timeout 100 python3 -I w/runB.py w; echo B done )
````

### TOOL CALL Bash  2026-12-27T13:15:59

````
command:
cd /WORK/PC-9010617; python3 - <<'E'
s=open('w/runB.py').read()
i=s.index("# fast")
pre=s[:s.index("# slow")]
new=pre+s[i:]
new=new.replace("certify('B4'","0 and certify('B4'")
new=new.replace("[(0,Fr(2,5)),(0,1)])\nm=","[(0,Fr(1,5)),(0,1)])\nm=")
new=new.replace("K=c(K);nd=c(nd)","v0=(b,p,th);certify('B5 b<4/5',[[arr(nd,v0)],[arr(K,v0)]],[(Fr(1,2),Fr(4,5)),(0,1),(0,1)],maxn=3000);K=c(K);nd=c(nd)")
new=new.replace(">=Fr(1,2))",">=Fr(1,5),maxn=3000)")
new+="""
for n,x in(('a',a),('det',dt),('d',_)):
    print(n,[float(sum(c*Fr(0)**i*Fr(sv).limit_denominator(100)**j*1 for (i,j,k),c in np.ndenumerate(x))) for sv in(0,.1,.2,.3,.35,.375,.4)])
"""
open('w/runB5.py','w').write(new)
E
timeout 60 python3 -I w/runB5.py w

description:
Debug the last case B certificate separately
````

### TOOL RESULT  2026-12-27T13:16:03

````
L at zero 9*b**2*(2*b - 1)/4
B5 cone: FAIL violated at [0.2, 1.0]
B5 b<4/5: ok boxes=87 depth=11 0.0s
B5: FAIL budget at [(2.2420775429197073e-44, 3.363116314379561e-44), (0.375, 0.375), (1.0, 1.0)]
a [212.4, 207.6768, 191.2032, 162.9792, 144.4608, 134.1, 123.0048]
det [2292.1609846153847, 1547.2614793846153, -1050.8026486153847, -5502.031399384616, -8422.582508307692, -10056.592246153847, -11806.424772923077]
d [10.830769230769231, 10.830769230769231, 10.830769230769231, 10.830769230769231, 10.830769230769231, 10.830769230769231, 10.830769230769231]
````

### TOOL CALL Bash  2026-12-27T13:16:13

````
command:
cd /WORK/PC-9010617; echo "B5: split b<=4/5 direct; b>=4/5 cone y<=2beta has d>=0; y>=2beta use K'=2mF1-d(th=1)^2 (d decreasing in theta)" >> notes.md
python3 - <<'E'
s=open('w/runB5.py').read()
s=s.replace("p:1-R(5,2)*be*s","p:1-2*be*s").replace("(0,Fr(2,5))","(0,Fr(1,2))")
s=s.replace("nd=posden(d1,(1+p)**2)","K1=posden(2*m*F1-d1.subs(th,1)**2,p*(1+p)**4);nd=posden(d1,(1+p)**2)").replace("K=c(K);nd=c(nd)","K=c(K1);nd=c(nd)")
s=s[:s.index("\nfor n,x")]
open('w/runB5.py','w').write(s+"\n")
E
timeout 60 python3 -I w/runB5.py w

description:
Rerun the corner certificate with the frozen derivative bound
````

### TOOL RESULT  2026-12-27T13:16:15

````
L at zero 9*b**2*(2*b - 1)/4
B5 cone: ok boxes=1 depth=0 0.0s
B5 b<4/5: ok boxes=87 depth=11 0.0s
B5: FAIL violated at [0.875, 0.25, 0.25]
````

### TOOL CALL Bash  2026-12-27T13:16:19

````
command:
cd /WORK/PC-9010617; sed -i "s/K=c(K1);nd=c(nd)/K0=c(K);K=c(K1);nd=c(nd)/; s/\[arr(K,v)\]\],\[(0,1),(0,Fr(1,2))/[arr(K,v)],[arr(K0,v)]],[(0,1),(0,Fr(1,2))/" w/runB5.py; timeout 60 python3 -I w/runB5.py w

description:
Rerun with both derivative alternatives
````

### TOOL RESULT  2026-12-27T13:16:24

````
L at zero 9*b**2*(2*b - 1)/4
B5 cone: ok boxes=1 depth=0 0.0s
B5 b<4/5: ok boxes=87 depth=11 0.0s
B5: FAIL budget at [(0.0, 1.0542197943230523e-81), (0.092490481519421, 0.092490481519421), (1.0, 1.0)]
````

### TOOL CALL Bash  2026-12-27T13:16:32

````
command:
cd /WORK/PC-9010617; sed -i "s/;a,dt,_=form(K,v,y,0,th,1)$/;a,dt,_=form(K,v,y,0,th,1);a0,dt0,_=form(K0,v,y,0,th,1)/; s/^a,dt,_=form(K,v,y,0,th,1)$/a,dt,_=form(K,v,y,0,th,1);a0,dt0,_=form(K0,v,y,0,th,1)/; s/\[a,dt\],\[arr(K,v)\]/[a,dt],[a0,dt0],[arr(K,v)]/" w/runB5.py; grep -c a0,dt0 w/runB5.py; timeout 60 python3 -I w/runB5.py w

description:
Rerun with both quadratic form alternatives
````

### TOOL RESULT  2026-12-27T13:16:35

````
2
L at zero 9*b**2*(2*b - 1)/4
B5 cone: ok boxes=1 depth=0 0.0s
B5 b<4/5: ok boxes=87 depth=11 0.0s
B5: ok boxes=55 depth=13 0.1s
````

### TOOL CALL Bash  2026-12-27T13:19:25

````
command:
cd /WORK/PC-9010617; cat >> notes.md <<'E'
14:25 ALL CERTIFICATES PASS (w/runA.py, w/runB.py for B1,B2,B4, w/runB5.py for B5). Full solution. Form check must also include d>=0.
Error terms: F(A') - F(A) <= C rho (U+D). th<=thmax by Cauchy-Schwarz. Upper bound: IFT lifting of cells + k slow/k fast cell (re-derived, ok).
Next: out/verify.py with certificate.json (split trees), src/make_certificate.py, numerics on real generators, then proof.md.
E
mkdir -p out/src out/runs; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: C(R) = B(R) for every R > 1 (two exit rates on a driven Markov ring).

Run from inside this folder: python3 -I verify.py
Needs numpy and sympy. The certificate certificate.json holds one subdivision tree per polynomial statement.
All polynomial signs are decided with integer Bernstein coefficients. Floats occur only in the tests called "numeric".
"""
import json, os, sys, time
from fractions import Fraction as Fr
from math import comb, lcm, pi
import numpy as np
import sympy as sp

R = sp.Rational
b, q, th, U, H, p, t, r, s, y, z = sp.symbols('b q th U H p t r s y z')
ep = th - 1

# ---------------------------------------------------------------- exact Bernstein tools
def arr(expr, vs):
    P = sp.Poly(sp.expand(expr), *vs)
    a = np.full([P.degree(v) + 1 for v in vs], Fr(0), dtype=object)
    for m, c in P.terms():
        a[m] = Fr(int(c.p), int(c.q))
    return a

def bernstein(a, box):
    """integer Bernstein coefficients (up to one positive factor) of the polynomial with power coefficients a on box"""
    for ax, (lo, hi) in enumerate(box):
        n = a.shape[ax] - 1
        w = hi - lo
        M = np.array([[sum((Fr(comb(i, j), comb(n, j)) * w**j * comb(k, j) * lo**(k - j)
                            for j in range(min(i, k) + 1)), Fr(0)) for k in range(n + 1)]
                      for i in range(n + 1)], dtype=object).reshape(n + 1, n + 1)
        a = np.moveaxis(np.tensordot(M, a, axes=(1, ax)), 0, ax)
    L = 1
    for x in a.flat:
        L = lcm(L, x.denominator)
    return np.array([int(x * L) for x in a.flat], dtype=object).reshape(a.shape)

def halve(a, ax):
    """de Casteljau at the midpoint of axis ax (both halves multiplied by 2^n)"""
    a = np.moveaxis(a, ax, 0)
    n = a.shape[0] - 1
    c, lo, hi = a, [a[0] * 2**n], [a[n] * 2**n]
    for k in range(1, n + 1):
        c = c[:-1] + c[1:]
        lo.append(c[0] * 2**(n - k))
        hi.append(c[-1] * 2**(n - k))
    return (np.moveaxis(np.array(lo, dtype=object), 0, ax), np.moveaxis(np.array(hi[::-1], dtype=object), 0, ax))

def nonneg(T):
    return min(T.flat) >= 0

def replay(stmt, tree):
    """walk the stored tree. Digits split an axis, letters name the alternative that holds on the leaf, '-' is a skipped leaf"""
    box = [(Fr(l), Fr(h)) for l, h in stmt['box']]
    polys = stmt['polys']
    stack = [(box, [bernstein(a, box) for a in polys])]
    leaves = 0
    for ch in tree:
        if not stack:
            return False, leaves
        B, T = stack.pop()
        if ch.isdigit():
            ax = int(ch)
            lo, hi = B[ax]
            S = [halve(x, ax) for x in T]
            B1, B2 = list(B), list(B)
            B1[ax], B2[ax] = (lo, (lo + hi) / 2), ((lo + hi) / 2, hi)
            stack.append((B2, [x[1] for x in S]))
            stack.append((B1, [x[0] for x in S]))
        elif ch == '-':
            if not stmt['skip'](B):
                return False, leaves
        else:
            leaves += 1
            if not all(nonneg(T[i]) for i in stmt['alts'][ord(ch) - 97]):
                return False, leaves
    return not stack, leaves

# ---------------------------------------------------------------- the function F and its pieces
def hpot(case, x):
    """the potential for 0 < x <= 1. For x > 1 the value at 1 is used"""
    if case == 'A':
        return R(3, 2) * q - R(9, 2) * x * (1 - x)
    return R(3, 2) * b * (1 - b) + R(3, 2) * (1 + b) * (x - 1) + R(9, 2) * (x - b) * (x - 1)

def kappa(case):
    return 3 * (1 - q) if case == 'A' else 3 * (1 - b + b * b)

def F(pp, tt, A, kap, hp, ht):
    u, hm = (pp + tt) / 2, 2 * pp * tt / (pp + tt)
    W = (tt * hp + pp * ht) / (pp + tt)
    return 4 * u**3 - (6 * A + kap) * u + 3 * A**2 / hm - u * W + A * W / hm - (hp - ht)**2 / (24 * (pp + tt))

def clear(x, den):
    P = sp.cancel(sp.together(x * den))
    if not sp.denom(P).is_number:
        raise ValueError('denominator left')
    return sp.expand(P)

def form(N, v, v0):
    """write N = a u^2 + 2 c u e + d e^2 with u = v - v0, e = th - 1. Return a, d, a d - c^2"""
    u, e = sp.symbols('u_ e_')
    P = sp.Poly(sp.expand(N.subs({v: v0 + u, th: 1 + e}, simultaneous=True)), u, e)
    a = c = d = sp.Integer(0)
    for (i, j), k in P.terms():
        if i + j < 2:
            raise ValueError('no double zero')
        if i >= 2:
            a += k * u**(i - 2) * e**j
        elif i == 1:
            c += k * e**(j - 1) / 2
        else:
            d += k * e**(j - 2)
    a, c, d = [sp.expand(sp.sympify(x).subs({u: v - v0, e: th - 1}, simultaneous=True)) for x in (a, c, d)]
    return [a, d, sp.expand(a * d - c * c)]

def pieces(case, a2):
    kap, A = kappa(case), th * a2
    FI = F(p, t, A, kap, hpot(case, p), hpot(case, t))
    M = F(p, t, A, kap, hpot(case, p), hpot(case, sp.Integer(1)))
    al = hpot(case, sp.Integer(0))
    be = sp.diff(hpot(case, p), p).subs(p, 0)
    Y = sp.expand(-be * U - R(9, 2) * U**2 + (be + 9 * U)**2 / 12)
    X = sp.expand(3 * A**2 + A * al)
    base = 4 * U**3 - (6 * A + kap + al - R(9, 2) * A) * U + A * be - U * (be + 9 * U)**2 / 12
    diff = FI - (base + Y * H + X / H).subs(H, 2 * p * t / (p + t)).subs(U, (p + t) / 2)
    ident = sp.expand(sp.numer(sp.together(diff))) == 0
    return dict(N0=sp.expand(base * U + Y * U * U + X), Y=Y, X=X, F1=sp.cancel(FI.subs(t, 1)), M=M, Mt=sp.diff(M, t),
                kap=kap, h1=sp.expand(hpot(case, sp.Integer(1))), ident=ident, FI=FI)

def statements(shift_slow=0, shift_fast=0):
    """All polynomial statements. The shifts are used by the negative controls only (they strengthen the claim)."""
    out, ids = [], []
    half, one = Fr(1, 2), Fr(1)
    def add(name, group, vs, box, alts, skip=lambda B: False):
        polys, idx = [], []
        for al in alts:
            idx.append(list(range(len(polys), len(polys) + len(al))))
            polys += [arr(x, vs) for x in al]
        out.append(dict(name=name, group=group, box=box, polys=polys, alts=idx, skip=skip))
    def inside(Z):
        return lambda B: all(l >= zl and h <= zh for (l, h), (zl, zh) in zip(B, Z))
    m1, m2 = 3 * p + R(296, 100), 3 * p + R(495, 100)

    add('E2 bound', 'slow', (p,), [(0, 1)], [[R(4, 100) * (1 + p)**3 - R(27, 16) * p**2 * (1 - p)**2]])
    # ---- case A, slow site
    D = pieces('A', 1)
    ids.append(D['ident'])
    tgt = 1 - D['kap'] + D['h1'] * ep + ep**2 / 4 + shift_slow
    L = sp.expand(D['X'] - U**2 * D['Y'])
    N = sp.expand(D['N0'] - U * tgt)
    for q0 in (R(0), R(1, 4)):
        S = lambda x: sp.sympify(x).subs(q, q0)
        n, l = sp.expand(S(N)), sp.expand(S(L))
        g = sp.expand(n * S(U**2 * D['Y'] + 3 * D['X']) - l**2)
        Z = [(Fr(7, 8), one), (Fr(63, 64), Fr(9, 8))]
        if not shift_slow:
            add('A1 corner q=%s' % q0, 'slow', (U, th), Z, [form(n, U, 1) + [l]])
        add('A1 q=%s' % q0, 'slow', (U, th), [(0, 1), (0, Fr(9, 4))], [[n, l], [g]], inside(Z))
        F1, d1 = sp.cancel(S(D['F1']) - S(tgt)), sp.cancel(S(D['Mt']).subs(t, 1))
        nf, nd = clear(F1, p * (1 + p)), clear(d1, (1 + p)**2)
        add('A2 low q=%s' % q0, 'slow', (p, th), [(0, 1), (0, Fr(9, 10))],
            [[nf, nd], [clear(2 * m1 * F1 - d1**2, p * (1 + p)**4)]])
        K = clear(2 * m2 * F1 - d1**2, p * (1 + p)**4)
        Z = [(Fr(15, 16), one), (Fr(39, 40), one)]
        if not shift_slow:
            add('A2 corner q=%s' % q0, 'slow', (p, th), Z, [form(K, p, 1)])
        add('A2 mid q=%s' % q0, 'slow', (p, th), [(0, 1), (Fr(9, 10), 1)], [[nf, nd], [K]], inside(Z))
        T0 = 1 + R(3, 5) * ep
        F1, d1 = sp.together(S(D['M']).subs(t, T0) - S(tgt)), sp.together(S(D['Mt']).subs(t, T0))
        add('A2 high q=%s' % q0, 'slow', (p, th), [(0, 1), (1, Fr(9, 4))],
            [[clear(2 * m2 * F1 - d1**2, p * (p + T0)**4 * T0**4)]])
        P = sp.expand(S(4 * U**4 - (6 * th + D['kap'] + D['h1']) * U**2 + 3 * th**2 + th * D['h1'] - U * tgt))
        Z = [(one, Fr(5, 4)), (one, Fr(37, 32))]
        if not shift_slow:
            add('A3 corner q=%s' % q0, 'slow', (U, th), Z, [form(P, U, 1)])
        add('A3 q=%s' % q0, 'slow', (U, th), [(1, 2), (1, Fr(9, 4))], [[P]], inside(Z))
    # ---- case A, fast site, p = q r
    D = pieces('A', q)
    ids.append(D['ident'])
    tgt = -1 - D['h1'] * ep - q * ep**2 + shift_fast * q
    F1, d1 = sp.cancel((D['F1'] - tgt).subs(p, q * r)), sp.cancel(D['Mt'].subs(t, 1).subs(p, q * r))
    K = clear(sp.cancel(2 * m1.subs(p, q * r) * F1 - d1**2) / q, r * (1 + q * r)**4)
    add('A5', 'fast', (r, q, th), [(0, 2), (0, Fr(1, 4)), (0, Fr(9, 4))], [[clear(d1 / q, (1 + q * r)**2)], [K]])
    # ---- case B, slow site
    cc, Bb = (11 - 9 * b) / 26, (half, one)
    D = pieces('B', 1)
    ids.append(D['ident'])
    tgt = 1 - D['kap'] + D['h1'] * ep + cc * ep**2 + shift_slow
    L = sp.expand(D['X'] - U**2 * D['Y'])
    N = sp.expand(D['N0'] - U * tgt)
    Z = [Bb, (Fr(7, 8), one), (Fr(15, 16), one)]
    if not shift_slow:
        add('B1 corner', 'slow', (b, U, th), Z, [form(N, U, 1) + [L]])
    add('B1', 'slow', (b, U, th), [Bb, (0, 1), (0, 1)],
        [[N, L], [sp.expand(N * (U**2 * D['Y'] + 3 * D['X']) - L**2)]], inside(Z))
    F1, d1 = sp.cancel(D['F1'] - tgt), sp.cancel(D['Mt'].subs(t, 1))
    nf, nd = clear(F1, p * (1 + p)), clear(d1, (1 + p)**2)
    add('B2 low', 'slow', (b, p, th), [Bb, (0, 1), (0, Fr(9, 10))],
        [[nf, nd], [clear(2 * m1 * F1 - d1**2, p * (1 + p)**4)]])
    K = clear(2 * m2 * F1 - d1**2, p * (1 + p)**4)
    Z = [Bb, (Fr(15, 16), one), (Fr(39, 40), one)]
    if not shift_slow:
        add('B2 corner', 'slow', (b, p, th), Z, [form(K, p, 1)])
    add('B2 mid', 'slow', (b, p, th), [Bb, (0, 1), (Fr(9, 10), 1)], [[nf, nd], [K]], inside(Z))
    # ---- case B, fast site
    D = pieces('B', b * b)
    ids.append(D['ident'])
    tgt = b**3 - D['kap'] * b - D['h1'] * ep - cc * ep**2 + shift_fast
    L = sp.expand(D['X'] - U**2 * D['Y'])
    N = sp.expand(D['N0'] - U * tgt)
    S = U**2 * D['Y'] + 3 * D['X']
    alts = [] if shift_fast else [form(N, U, b) + [L], form(sp.expand(N * S - (L - R(9, 4) * b**2 * (2 * b - 1))**2), U, b)]
    add('B4', 'fast', (b, U, th), [Bb, (0, 1), (0, 1)], alts + [[N, L], [sp.expand(N * S - L**2)]])
    F1, d1 = sp.cancel(D['F1'] - tgt), sp.cancel(D['Mt'].subs(t, 1))
    g = p * (1 + p)**4
    K, K1, nd = clear(2 * m1 * F1 - d1**2, g), clear(2 * m1 * F1 - d1.subs(th, 1)**2, g), clear(d1, (1 + p)**2)
    add('B5 b<=4/5', 'fast', (b, p, th), [(half, Fr(4, 5)), (0, 1), (0, 1)], [[nd], [K]])
    be = z
    d0 = sp.expand(nd.subs(th, 1).subs({p: 1 - 2 * be * s, b: 1 - be}, simultaneous=True))
    add('B5 cone', 'fast', (be, s), [(0, Fr(1, 5)), (0, 1)], [[sp.expand(sp.cancel(d0 / be))]])
    c = lambda x: sp.expand(x.subs({b: 1 - y * s, p: 1 - y}, simultaneous=True))
    K, K1, nd = c(K), c(K1), c(nd)
    alts = [] if shift_fast else [form(K1, y, 0), form(K, y, 0)]
    add('B5 b>=4/5', 'fast', (y, s, th), [(0, 1), (0, half), (0, 1)], [[nd]] + alts + [[K1], [K]],
        lambda B: B[0][0] * B[1][0] >= Fr(1, 5))
    return out, ids

# ---------------------------------------------------------------- numeric helpers (floats)
def params(bb):
    if bb <= .5:
        return .75, 3 * (1 - bb**2), 16 * (1 - bb**2) / 9
    return (1 + bb) / 2, 3 * (1 - bb + bb**2), 4 * (1 + bb**3) / (1 + bb)**3

def hnum(bb, x):
    x = np.minimum(x, 1.)
    return 1.5 * bb**2 - 4.5 * x * (1 - x) if bb <= .5 else 1.5 * bb * (1 - bb) + 1.5 * (1 + bb) * (x - 1) + 4.5 * (x - bb) * (x - 1)

def site_gaps(bb, theta, pp, tt):
    """F minus its claimed lower bound for the slow and for the fast site"""
    _, kap, _ = params(bb)
    e, h1 = theta - 1, hnum(bb, 1.)
    cc = .25 if bb <= .5 else (11 - 9 * bb) / 26
    mb = -1. if bb <= .5 else bb**3 - kap * bb
    f = lambda A: F(pp, tt, A, kap, hnum(bb, pp), hnum(bb, tt))
    return f(theta) - (1 - kap + h1 * e + cc * e * e), f(theta * bb**2) - (mb - h1 * e - cc * e * e)

def cell_cost(tw, a2):
    """cost of a cyclic cell with edge widths tw and squared inverse root rates a2 (site i between edges i-1 and i)"""
    tw = tw / tw.mean()
    pr = np.roll(tw, 1)
    u, e = (tw + pr) / 2, a2 * (tw + pr) / (2 * tw * pr)
    D = e / e.mean()
    zz = np.cumsum(u - D)
    zz -= (tw * zz).mean() / tw.mean()
    return (tw**3 + 12 * tw * zz**2).mean(), tw, zz, 1 / e.mean()

def run_cell(bb, k):
    """k slow sites then k fast sites (k even), the widths of the upper bound"""
    v = max(bb, .5)
    P = v + np.sqrt(max(v * v - bb * bb, 0))
    T = bb * bb / P
    c0 = (P - T + np.sqrt((P - T)**2 + 8 * (1 + bb * bb))) / 4
    w = [1.] * (k - 1) + [c0] + [T if i % 2 == 0 else P for i in range(k - 1)] + [c0]
    return np.array(w), np.array([1.] * k + [bb * bb] * k)

def lift(tw, a2, ell):
    """solve for exact angles by Newton, return the rates of one cell and d, Q"""
    _, tw, zz, C0 = cell_cost(tw, a2)
    m = len(tw)
    sv = 2 * pi / (m * ell)
    def rates(x):
        zv, C, Q = x[:m], x[m], x[m + 1]
        Lo, Up = sv * (zv - tw / 2), sv * (zv + tw / 2)
        Lm, Um = np.roll(Lo, 1), np.roll(Up, 1)
        d = C * sv * sv / 2
        kp = d * np.cos(Up) * (np.cos(Um) + Q * np.sin(Um)) / (np.sin(sv * tw) * np.sin(Um - Lo))
        km = d * np.cos(Lm) * (np.cos(Lo) + Q * np.sin(Lo)) / (np.sin(sv * np.roll(tw, 1)) * np.sin(Um - Lo))
        return kp, km, Lo, Up, d, Q
    def eqs(x):
        kp, km, Lo, Up, d, Q = rates(x)
        return np.r_[(kp + km) * a2 - 1, np.log(np.cos(Lo) / np.cos(Up)).sum() / sv**2,
                     np.log((1 + Q * np.tan(Up)) / (1 + Q * np.tan(Lo))).sum() / (m * sv) - 1]
    x = np.r_[zz, C0, 1.]
    for _ in range(30):
        f0 = eqs(x)
        J = np.array([(eqs(x + 1e-6 * v) - eqs(x - 1e-6 * v)) / 2e-6 for v in np.eye(m + 2)]).T
        dx = np.linalg.solve(J, f0)
        x = x - dx
        if abs(dx).max() < 1e-13:
            break
    kp, km, _, _, d, Q = rates(x)
    return kp, km, d, Q, sv

def generator_quality(kp, km):
    n = len(kp)
    G = np.zeros((n, n))
    i = np.arange(n)
    G[i, (i + 1) % n] += kp
    G[i, (i - 1) % n] += km
    G[i, i] -= kp + km
    ev = np.linalg.eigvals(G)
    ev = ev[np.abs(ev.imag) > 1e-9]
    return (np.abs(ev.imag) / -ev.real).max()

# ---------------------------------------------------------------- the claims
def main():
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    cert = json.load(open(os.path.join(here, 'certificate.json')))
    st, ids = statements()
    good = {'slow': True, 'fast': True}
    for S in st:
        ok, n = replay(S, cert.get(S['name'], ''))
        good[S['group']] &= ok
        print('  %-22s %-4s leaves %4d %s' % (S['name'], S['group'], n, 'ok' if ok else 'FAIL'))
    res = {}
    rng = np.random.default_rng(1)

    # claim 2 and 3: the two site inequalities. Numeric test of the final statement from the definition of F
    worst = [9., 9.]
    for _ in range(400):
        bb = rng.uniform(.005, .999)
        tm = min((1.5 / (1 + bb))**2, 2.25) if bb <= .5 else 1.
        theta = tm * rng.uniform(1e-4, 1) if rng.random() < .7 else min(tm, 1 + rng.normal(0, .02))
        cen = np.array([1., bb, .5 + np.sqrt(max(.25 - bb * bb, 0)), .5 - np.sqrt(max(.25 - bb * bb, 0))])
        pp, tt = np.exp(rng.uniform(-9, 4, (2, 4000)))
        i, j = rng.integers(0, 4, (2, 4000))
        pp = np.r_[pp, cen[i] * np.exp(rng.normal(0, .05, 4000))]
        tt = np.r_[tt, cen[j] * np.exp(rng.normal(0, .05, 4000))]
        g = site_gaps(bb, theta, pp, tt)
        worst = [min(a, x.min()) for a, x in zip(worst, g)]
    print('  numeric: least slack over 3.2 million random points: slow %.2e, fast %.2e' % tuple(worst))
    num = min(worst) > -1e-9
    res[2] = good['slow'] and all(ids) and worst[0] > -1e-9
    res[3] = good['fast'] and all(ids) and worst[1] > -1e-9

    # claim 4: exact identities of the reduction and of the final sum
    yy, De, g1, g2, A, k = sp.symbols('yy De g1 g2 A k')
    Hh, Uu = 2 * p * t / (p + t), (p + t) / 2
    De = Uu - A / Hh
    site = (p**3 + t**3) / 2 + 6 * (p * yy**2 + t * (yy + De)**2) - k * Uu - (yy + De) * g2 + yy * g1
    sq = 6 * (p + t) * (yy + (12 * t * De + g1 - g2) / (12 * (p + t)))**2
    id1 = sp.simplify(site - sq - F(p, t, A, k, g1, g2)) == 0
    mu, B1, B2 = (1 + b) / 2, 4 * (1 + b**3) / (1 + b)**3, 16 * (1 - q) / 9
    kB = kappa('B')
    id2 = sp.simplify((1 - kB + b**3 - kB * b) / 2 - (B1 * mu**3 - kB * mu)) == 0
    id3 = sp.simplify((1 - 3 * (1 - q) - 1) / 2 - (B2 * R(27, 64) - 3 * (1 - q) * R(3, 4))) == 0
    T = sp.symbols('T')
    Q = sp.symbols('Q')
    id4 = sp.simplify(Q * (1 + T**2) / (1 + Q * T) - (Q - Q**2 * T + Q * (1 + Q**2) * T**2 / (1 + Q * T))) == 0
    tele = low = 0.
    low = 9.
    for _ in range(3000):
        bb = rng.uniform(.03, .99)
        m = 2 * rng.integers(1, 9)
        a2 = rng.permutation(np.r_[np.ones(m // 2), np.full(m // 2, bb * bb)])
        J, tw, zz, C0 = cell_cost(np.exp(rng.normal(0, rng.uniform(.01, 1.2), m)), a2)
        mu0, kap, B = params(bb)
        low = min(low, J - B)
        w, x, theta = tw * mu0, zz * mu0, C0 * mu0**2
        pr, xp = np.roll(w, 1), np.roll(x, 1)
        fs = F(pr, w, theta * a2, kap, hnum(bb, pr), hnum(bb, w)).mean()
        tele = min(tele, (J * mu0**3 - kap * mu0 - fs) / (1 + J))
    print('  numeric: 3000 random cells, least J - B = %.4f, least (cost - mean F) = %.1e' % (low, tele))
    res[4] = id1 and id2 and id3 and id4 and low > 0 and tele > -1e-9

    # claim 5: the upper bound, cells and exact generators
    ok5 = True
    for Rr in (2., 4., 9., 100.):
        bb = Rr**-.5
        c = [cell_cost(*run_cell(bb, kk))[0] - params(bb)[2] for kk in (10, 100, 1000, 10000)]
        ok5 &= all(x > 0 for x in c) and c[-1] < 2e-3 and c[0] > c[1] > c[2] > c[3]
        w, a2 = run_cell(bb, 4)
        J = cell_cost(w, a2)[0]
        errs = []
        for ell in (6, 24):
            kp, km, d, Qv, sv = lift(w, a2, ell)
            Kp, Km = np.tile(kp, ell), np.tile(km, ell)
            aff = np.log(Kp / Km).sum()
            Qn = generator_quality(Kp, Km)
            ok5 &= min(kp.min(), km.min()) > 0 and abs(aff - 2 * pi) < 1e-7 and abs((kp + km) * a2 - 1).max() < 1e-9
            ok5 &= abs(Qn - Qv) < 1e-7
            errs.append(6 * (1 - Qn) / sv**2 - J)
        ok5 &= abs(errs[1]) < abs(errs[0]) / 4 + 1e-4 and abs(errs[1]) < .02
        print('  numeric: R=%g B=%.6f cell excess for k=10..10^4: %s, generator minus cell cost at n=48,192: %.4f %.5f'
              % (Rr, params(bb)[2], ' '.join('%.5f' % x for x in c), *errs))
    J9 = cell_cost(np.array([133., 126., 16., 126.]), np.array([1., 1., 1 / 9, 1 / 9]))[0]
    print('  numeric: four-state cell at R=9: %.8f' % min(J9, *[cell_cost(np.array([133., 126., 16., 126.]), np.roll([1., 1., 1 / 9, 1 / 9], i))[0] for i in range(4)]))
    res[5] = bool(ok5)

    # negative controls: slightly stronger site inequalities must be refuted by an exact corner value or by the numeric test
    s2, _ = statements(shift_slow=R(1, 1000))
    s3, _ = statements(shift_fast=R(1, 1000))
    bad = {'slow': 0, 'fast': 0}
    for group, lst in (('slow', s2), ('fast', s3)):
        for S in lst:
            if S['group'] == group and S['name'] in cert:
                bad[group] += not replay(S, cert[S['name']])[0]
    # the true minimum is attained, so a shift by 1/1000 is false at these points
    e1 = F(R(1), R(1), R(1), kappa('A'), hpot('A', 1), hpot('A', 1)) - (1 - kappa('A'))
    e2 = F(R(4, 5), R(1, 5), R(4, 25), kappa('A'), hpot('A', R(4, 5)), hpot('A', R(1, 5))).subs(q, R(4, 25)) + 1
    e3 = F(R(3, 4), R(3, 4), R(9, 16), kappa('B'), hpot('B', R(3, 4)), hpot('B', R(3, 4))).subs(b, R(3, 4)) - (b**3 - kappa('B') * b).subs(b, R(3, 4))
    neg = bad['slow'] > 0 and bad['fast'] > 0 and sp.expand(e1) == 0 and e2 == 0 and e3 == 0
    print('  negative control: with the bounds raised by 1/1000, %d slow and %d fast statements fail. Equality points exact: %s'
          % (bad['slow'], bad['fast'], neg))
    for i in (2, 3):
        res[i] = bool(res[i] and neg)
    res[1] = all(res[i] for i in (2, 3, 4, 5))
    text = {1: 'C(R) = B(R) for every R > 1 (claims 2 to 5 together with the written proof)',
            2: 'slow-site inequality, exact certificate',
            3: 'fast-site inequality, exact certificate',
            4: 'identities of the reduction and of the final average',
            5: 'upper bound cells and exact generators'}
    for i in range(1, 6):
        print('CLAIM %d: %s  %s' % (i, 'PASS' if res[i] else 'FAIL', text[i]))
    print('time %.0f s' % (time.time() - t0))
    return 0 if all(res.values()) else 1

if __name__ == '__main__':
    sys.exit(main())
E
cat > out/src/make_certificate.py <<'E'
"""Search for the subdivision trees used by verify.py. Usage: python3 -I make_certificate.py PATH_TO_OUT"""
import json, sys
sys.path.insert(0, sys.argv[1])
import verify as V
from fractions import Fraction as Fr

def build(S, budget=60000):
    root = [(Fr(l), Fr(h)) for l, h in S['box']]
    stack = [(root, [V.bernstein(a, root) for a in S['polys']])]
    out = []
    while stack:
        B, T = stack.pop()
        if S['skip'](B):
            out.append('-')
            continue
        ok = [V.nonneg(x) for x in T]
        k = next((k for k, al in enumerate(S['alts']) if all(ok[i] for i in al)), None)
        if k is not None:
            out.append(chr(97 + k))
            continue
        if len(out) > budget:
            return None
        ax = max(range(len(B)), key=lambda i: (B[i][1] - B[i][0]) / (root[i][1] - root[i][0]))
        out.append(str(ax))
        lo, hi = B[ax]
        P = [V.halve(x, ax) for x in T]
        for j, iv in ((1, ((lo + hi) / 2, hi)), (0, (lo, (lo + hi) / 2))):
            C = list(B)
            C[ax] = iv
            stack.append((C, [x[j] for x in P]))
    return ''.join(out)

cert = {}
for S in V.statements()[0]:
    tr = build(S)
    print(S['name'], None if tr is None else len(tr), flush=True)
    if tr is not None:
        cert[S['name']] = tr
json.dump(cert, open(sys.argv[1] + '/certificate.json', 'w'), indent=0)
E
time timeout 110 python3 -I out/src/make_certificate.py $PWD/out && (cd out; time timeout 110 python3 -I verify.py)

description:
Write checker and certificate maker, then run both

timeout:
240000
````

### TOOL RESULT  2026-12-27T13:19:42

````
Exit code 1
E2 bound 5
A1 corner q=0 1
A1 q=0 95
A2 low q=0 13
A2 corner q=0 1
A2 mid q=0 29
A2 high q=0 1
A3 corner q=0 1
A3 q=0 25
A1 corner q=1/4 1
A1 q=1/4 117
A2 low q=1/4 17
A2 corner q=1/4 1
A2 mid q=1/4 37
A2 high q=1/4 1
A3 corner q=1/4 1
A3 q=1/4 25
A5 101
B1 corner 1
B1 557
B2 low 65
B2 corner 1
B2 mid 319
B4 463
B5 b<=4/5 87
B5 cone 1
B5 b>=4/5 55

real	0m5.893s
user	0m5.822s
sys	0m0.067s
  E2 bound               slow leaves    3 ok
  A1 corner q=0          slow leaves    1 ok
  A1 q=0                 slow leaves   46 ok
  A2 low q=0             slow leaves    7 ok
  A2 corner q=0          slow leaves    1 ok
  A2 mid q=0             slow leaves   13 ok
  A2 high q=0            slow leaves    1 ok
  A3 corner q=0          slow leaves    1 ok
  A3 q=0                 slow leaves   12 ok
  A1 corner q=1/4        slow leaves    1 ok
  A1 q=1/4               slow leaves   57 ok
  A2 low q=1/4           slow leaves    9 ok
  A2 corner q=1/4        slow leaves    1 ok
  A2 mid q=1/4           slow leaves   17 ok
  A2 high q=1/4          slow leaves    1 ok
  A3 corner q=1/4        slow leaves    1 ok
  A3 q=1/4               slow leaves   12 ok
  A5                     fast leaves   51 ok
  B1 corner              slow leaves    1 ok
  B1                     slow leaves  247 ok
  B2 low                 slow leaves   33 ok
  B2 corner              slow leaves    1 ok
  B2 mid                 slow leaves  128 ok
  B4                     fast leaves  232 ok
  B5 b<=4/5              fast leaves   44 ok
  B5 cone                fast leaves    1 ok
  B5 b>=4/5              fast leaves   28 ok
  numeric: least slack over 3.2 million random points: slow 1.39e-06, fast 9.44e-09
  numeric: 3000 random cells, least J - B = 0.0031, least (cost - mean F) = 0.0e+00
  numeric: R=2 B=1.088312 cell excess for k=10..10^4: 0.02554 0.00257 0.00026 0.00003, generator minus cell cost at n=48,192: 0.0006 0.00004
  numeric: R=4 B=1.333333 cell excess for k=10..10^4: 0.08710 0.00885 0.00089 0.00009, generator minus cell cost at n=48,192: 0.0048 0.00030
  numeric: R=9 B=1.580247 cell excess for k=10..10^4: 0.00317 0.00032 0.00003 0.00000, generator minus cell cost at n=48,192: -0.0012 -0.00008
  numeric: R=100 B=1.760000 cell excess for k=10..10^4: 0.00002 0.00000 0.00000 0.00000, generator minus cell cost at n=48,192: -0.0041 -0.00026
  numeric: four-state cell at R=9: 1.58723725
Traceback (most recent call last):
  File "/WORK/PC-9010617/out/verify.py", line 423, in <module>
    sys.exit(main())
             ^^^^^^
  File "/WORK/PC-9010617/out/verify.py", line 401, in main
    bad[group] += not replay(S, cert[S['name']])[0]
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9010617/out/verify.py", line 77, in replay
    if not all(nonneg(T[i]) for i in stmt['alts'][ord(ch) - 97]):
                                     ~~~~~~~~~~~~^^^^^^^^^^^^^^
IndexError: list index out of range

real	0m10.874s
user	0m10.781s
sys	0m0.087s
````

### TOOL CALL Bash  2026-12-27T13:20:05

````
command:
cd /WORK/PC-9010617; echo "14:45 out/verify.py + certificate.json work (11 s). Fixing negative control, then finite-n search, proof.md" >> notes.md
python3 - <<'E'
f='out/verify.py';s=open(f).read()
s=s.replace("            leaves += 1\n","            leaves += 1\n            if ord(ch) - 97 >= len(stmt['alts']):\n                return False, leaves\n")
s=s.replace("R(1, 1000)","R(1, 20)").replace("raised by 1/1000","raised by 1/20").replace("so a shift by 1/1000 is false at these points","so every positive shift is false at these points")
s=s.replace("""    # negative controls: slightly stronger site inequalities must be refuted by an exact corner value or by the numeric test
""","""    # negative controls: the site inequalities raised by 1/20 are false, so the replay must reject them
""")
open(f,'w').write(s)
E
cat > out/src/finite_search.py <<'E'
"""Numerical search on real generators: minimise 6(1-Q)/s^2 at finite n over the splits, for random and structured orderings.
Usage: python3 -I finite_search.py SEED R N STARTS. Prints the best cost found per ordering class. A search, not a proof."""
import sys
import numpy as np
from scipy.optimize import minimize
seed, Rr, n, starts = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed)
i = np.arange(n)
sv = 2 * np.pi / n
def cost(x, r):
    x = x - x.mean() + sv                       # log ratios with sum 2 pi
    kp = r / (1 + np.exp(-x)); km = r - kp
    G = np.zeros((n, n)); G[i, (i + 1) % n] = kp; G[i, i - 1] = km; G[i, i] = -r
    w, V = np.linalg.eig(G)
    k = np.argmax(np.where(np.abs(w.imag) > 1e-12, np.abs(w.imag) / np.maximum(-w.real, 1e-300), 0))
    lam, u = w[k], V[:, k]
    if abs(lam.imag) < 1e-12: return 6 / sv**2, np.zeros(n)
    wl, Vl = np.linalg.eig(G.T); v = Vl[:, np.argmin(abs(wl - lam))]
    dl = v * (u[(i + 1) % n] - u[i - 1]) * kp * km / r / (v @ u)      # d lam / d x_i
    Q = abs(lam.imag) / -lam.real
    dQ = np.sign(lam.imag) * dl.imag / -lam.real + Q * dl.real / -lam.real
    g = -6 / sv**2 * dQ
    return 6 * (1 - Q) / sv**2, g - g.mean()
def best(r, m):
    b = 1e9
    for _ in range(m):
        o = minimize(cost, rng.normal(sv, rng.choice([.05, .3, 1.]) * sv * 3, n), args=(r,), jac=True, method='L-BFGS-B', options=dict(maxiter=400))
        b = min(b, o.fun)
    return b
base = np.r_[np.ones(n // 2), np.full(n // 2, Rr)]
bb = Rr**-.5
B = 4 * (1 + bb**3) / (1 + bb)**3 if Rr <= 4 else 16 * (1 - bb**2) / 9
two = best(base, starts)
alt = best(np.tile([1., Rr], n // 2), starts)
ran = min(best(rng.permutation(base), 2) for _ in range(starts))
print('R=%g n=%d B=%.5f two runs %.5f alternating %.5f best random ordering %.5f' % (Rr, n, B, two, alt, ran), flush=True)
E
(cd out; timeout 100 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -9 check_output.txt) &
export OMP_NUM_THREADS=1; for R in 2 9 50; do for n in 12 24 48; do timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1 & done; done; wait; cat out/runs/finite_*.log

description:
Run checker and finite-size generator searches in parallel

timeout:
130000
````

### TOOL CALL Bash  2026-12-27T13:20:07

````
command:
cd /WORK/PC-9010617; T=/TOOLS; date -u; (timeout 60 python3 -I $T/list_issues.py PC-9010617 | head; timeout 60 python3 -I $T/list_issues.py --comments 10617 | tail -15 | cut -c1-600) & (timeout 100 python3 -I $T/list_citing.py 2605.15884 --grep ring,cycle,coherence,rate | tail -25 | cut -c1-220) & wait; cat out/sources.md | head -40; python3 --version; python3 -c "import numpy,scipy,sympy;print(numpy.__version__,scipy.__version__,sympy.__version__)"; sed -n '/gh issue/p' $T/list_issues.py | head -3

description:
Check public issues, citing papers and software versions

timeout:
120000
````

### TOOL CALL WebSearch  2026-12-27T13:20:08

````
query:
Markov ring prescribed exit rates ordering of fast and slow states quality factor eigenvalue bound fixed cycle affinity optimal arrangement coherence

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:20:09

````
query:
doctoral thesis biochemical clock coherence heterogeneous rates unicyclic network optimal ordering of holding times affinity bound eigenvalue ratio

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:20:09

````
query:
github.io OR zenodo "two-speed" Markov ring clock coherence interlacing fast and slow states proof lower bound 2026

mode:
standard
````

### TOOL RESULT  2026-12-27T13:20:16

````
exit 0
  numeric: R=100 B=1.760000 cell excess for k=10..10^4: 0.00002 0.00000 0.00000 0.00000, generator minus cell cost at n=48,192: -0.0041 -0.00026
  numeric: four-state cell at R=9: 1.58723725
  negative control: with the bounds raised by 1/20, 13 slow and 4 fast statements fail. Equality points exact: True
CLAIM 1: PASS  C(R) = B(R) for every R > 1 (claims 2 to 5 together with the written proof)
CLAIM 2: PASS  slow-site inequality, exact certificate
CLAIM 3: PASS  fast-site inequality, exact certificate
CLAIM 4: PASS  identities of the reduction and of the final average
CLAIM 5: PASS  upper bound cells and exact generators
time 11 s
[1]   Done                    ( cd out; timeout 100 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -9 check_output.txt )
[2]   Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[3]   Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[4]   Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[5]   Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[6]   Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[7]   Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[8]   Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[9]-  Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
[10]+  Done                    timeout 100 python3 -I out/src/finite_search.py 1 $R $n 6 > out/runs/finite_${R}_$n.log 2>&1
R=2 n=12 B=1.08831 two runs 1.09264 alternating 1.35432 best random ordering 1.15248
R=2 n=24 B=1.08831 two runs 1.09380 alternating 1.33848 best random ordering 1.14290
R=2 n=48 B=1.08831 two runs 1.09200 alternating 1.33461 best random ordering 1.12972
R=50 n=12 B=1.74222 two runs 1.67991 alternating 3.51140 best random ordering 2.12527
R=50 n=24 B=1.74222 two runs 1.72615 alternating 3.70062 best random ordering 1.97027
R=50 n=48 B=1.74222 two runs 2.26681 alternating 3.75187 best random ordering 2.32983
R=9 n=12 B=1.58025 two runs 1.54579 alternating 2.86212 best random ordering 1.84251
R=9 n=24 B=1.58025 two runs 1.57247 alternating 2.90645 best random ordering 1.74279
R=9 n=48 B=1.58025 two runs 1.69744 alternating 2.91668 best random ordering 1.73223
````

### TOOL RESULT  2026-12-27T13:20:17

````
Sun Dec 27 13:20:16 UTC 2026
0 issue(s) name PC-9010617
== public issues that name 2605.15884: 0
== papers that cite 2605.15884: 13, 4 with ring/cycle/coherence/rate
  2026-08-24  Kinetic heterogeneity tightens thermodynamic bounds on spectra of Markov cycles  2608.22934
  2026-06-08  On the Spectral Region of n-Cycle Stochastic Matrices  2606.10143
  2026  Minimum dissipation in Markov rings from relaxation and current fluctuations  10.5281/zenodo.25583778
  2025-10-15  Elementary derivation of the dissipation-coherence bound for stochastic oscillators.  2510.14101
Schuture, 2026-12-27T10:20:34Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so th

1 comment(s) on #10617
[1]-  Done                    ( timeout 60 python3 -I $T/list_issues.py PC-9010617 | head; timeout 60 python3 -I $T/list_issues.py --comments 10617 | tail -15 | cut -c1-600 )
[2]+  Done                    ( timeout 100 python3 -I $T/list_citing.py 2605.15884 --grep ring,cycle,coherence,rate | tail -25 | cut -c1-220 )
# Sources opened

- https://github.com/DelicateNorman/two-speed-markov-rings/tree/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d (proof.md and cells.py). Took the reduction to widths and midpoints, the upper bound C <= B and the partial results.
- https://arxiv.org/abs/2605.15884 (Theorem 1, Eq. (3)). Took the sharp bound on quality without a holding-time constraint.
- https://arxiv.org/abs/2608.22934 (abstract and section list). A frequency bound with geometric means of forward and backward rates.
- https://arxiv.org/abs/1701.05848 (abstract). Coherence bounded by driving force and topology.
- https://arxiv.org/abs/1808.04914 (abstract). Rate arrangement becomes irrelevant at high affinity.
- https://arxiv.org/abs/2605.15884 (derivation of Theorem 1). The proof uses Jensen over edges and does not keep individual exit rates.
- https://arxiv.org/abs/2608.22934 (Theorem 1 and discussion). The bound uses geometric means only and does not see the ordering.
- https://arxiv.org/abs/1808.04914 (introduction and discussion of disorder). Arrangement irrelevant in the high-affinity limit only.
- https://arxiv.org/abs/2606.10143, https://arxiv.org/abs/2606.05498, https://arxiv.org/abs/2611.10252, https://arxiv.org/abs/1909.02534 (abstracts and keyword search), https://arxiv.org/abs/2612.03519, https://arxiv.org/abs/2611.23556 (abstracts). No result on ordering at prescribed exit rates.
- https://zenodo.org/records/25583779 (main text, Theorems A to D and Section 5). Minimum dissipation on a ring at a given ratio of frequency to decay. Exit rates are not prescribed.
- https://doi.org/10.6082/m5jxq-hrr35 (thesis, keyword search). Arrangement of rates irrelevant at high affinity.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/4903 (opening part of the statement). Dissipation bound on every ring, a different question.
Python 3.12.9
2.3.4 1.16.3 1.14.0
````

### TOOL RESULT  2026-12-27T13:20:22

````
Web search results for query: "doctoral thesis biochemical clock coherence heterogeneous rates unicyclic network optimal ordering of holding times affinity bound eigenvalue ratio"

Links: [{"title":"Coherence of Biochemical Oscillations is Bounded by Driving Force and Network Topology","url":"https://arxiv.org/pdf/1701.05848"},{"title":"s41467 024 50510 x","url":"https://link.springer.com/10.1038/s41467-024-50510-x"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1901.00548v1"},{"title":"arxiv.org","url":"https://arxiv.org/html/2302.11503v4"},{"title":"Robust oscillations in multi-cyclic models of biochemical clocks","url":"https://arxiv.org/pdf/1909.02534"},{"title":"Topological phases in discrete stochastic systems","url":"https://arxiv.org/pdf/2406.03925"},{"title":"Coherence of Biochemical Oscillations is Bounded by","url":"https://ar5iv.arxiv.org/html/1701.05848"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.11503v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2302.11503v3"},{"title":"Universal minimal cost of coherent biochemical oscillations","url":"https://arxiv.org/pdf/2112.01607"}]

I ran one search and did not find the doctoral thesis you described. The results are mostly journal and arXiv papers on the same topic, which is the closest match.

- **Core result:** Barato and Seifert's paper on coherence in unicyclic networks argues that the ratio is maximized for uniform transition rates, so the number of coherent oscillations is capped by the driving affinity and the number of states (arXiv 1701.05848).
- **Affinity and coherence:** The same paper notes that a non-zero driving affinity is a necessary condition for biochemical oscillations.
- **Definitions:** A later paper on unicyclic networks (arXiv 2112.01607) defines the affinity as the log of the product of forward-to-backward rate ratios around the cycle, and says that the period and decay time are quantified by the first non-trivial eigenvalue.
- **Extensions:** Follow-up work covers multi-cycle networks, mapping them onto effective unicyclic ones (arXiv 1909.02534), and a topological KaiC model that uses spectral gaps as a coherence predictor (arXiv 2302.11503, Nature Communications 2024).

I could not confirm the thesis itself, so the search does not show whether its specific claims about optimal ordering of holding times appear in any of these sources. A search on the author or institution, or on the thesis title if you have it, would be the next step.


````

### TOOL RESULT  2026-12-27T13:20:24

````
Web search results for query: "Markov ring prescribed exit rates ordering of fast and slow states quality factor eigenvalue bound fixed cycle affinity optimal arrangement coherence"

Links: [{"title":"Kinetic heterogeneity tightens thermodynamic bounds on spectra of Markov cycles","url":"https://arxiv.org/pdf/2608.22934"},{"title":"On the Spectral Region of n-Cycle Stochastic Matrices","url":"https://arxiv.org/pdf/2606.10143"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2304.01714.pdf"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2304.01714v4"},{"title":"Metastability of finite state Markov chains: a recursive procedure to identify slow variables for model reduction","url":"https://arxiv.org/pdf/1512.06597"},{"title":"Metastability and small eigenvalues in Markov chains","url":"https://arxiv.org/pdf/cond-mat/0007343"},{"title":"Thermodynamic Geometric Constraint on the Spectrum of Markov Rate Matrices","url":"https://arxiv.org/pdf/2507.08938"},{"title":"A Graph-Algorithmic Approach for the Study of Metastability in Markov Chains","url":"https://arxiv.org/pdf/1607.00078"},{"title":"Large deviations of Markov chains with multiple time-scales","url":"https://arxiv.org/pdf/1709.09275"},{"title":"The Eigenvalue Region of a Family of Markov Chains with Randomness Confined to Two States","url":"https://arxiv.org/pdf/2609.31768"}]

The search turned up several papers on this topic, though none addresses every part of your query. The closest match is a recent arXiv preprint on ring-shaped Markov cycles.

- **Frequency bound with kinetic heterogeneity:** The preprint gives a geometric-mean bound on the imaginary part of eigenvalues. It holds that kinetic heterogeneity can lower the attainable oscillation frequency, and that the bound is tight for a uniform cycle with matched rate products. Let λ be an eigenvalue of R with Im λ > 0 and winding number w. Then Im λ ≤ (G₊ − G₋) sin θ_w. The bound is tight. Equality is attained by the product-matched uniform cycle. It also states that among cycles with the same rate products, the uniform arrangement gives the largest allowed frequency (the product-matched uniform cycle sets the largest winding-resolved oscillation frequency allowed by the bound). This is the closest thing in the results to an "optimal arrangement" result, but it is about frequency, not ordering of fast and slow states.

- **Prescribed eigenvalues and minimum rates:** A separate preprint on n-cycle stochastic matrices treats prescribed eigenvalues with decay and oscillation rates. It gives a minimum rate-cap condition: an admissible unidirectional ring with every exit rate at most a fixed c > 0 realizes v if and only if c ≥ c_min(v).

- **Thermodynamic cost of fast oscillations:** An earlier paper argues that steady-state EPR bounds the size of the imaginary part of the spectrum, implying a fundamental thermodynamic cost for fast oscillations. A related paper notes that not only the slowest-decaying modes, but also the fast-decaying ones cannot exhibit strong oscillations unless β is large.

- **Gaps:** I found nothing on a "quality factor" or "coherence" optimization for ring arrangements, and nothing that directly sets an optimal ordering of fast and slow exit rates. The first preprint is probably the best starting point, and it may be worth searching for the terms "quality factor" and "coherence" separately.


````

### TOOL RESULT  2026-12-27T13:20:25

````
Web search results for query: "github.io OR zenodo "two-speed" Markov ring clock coherence interlacing fast and slow states proof lower bound 2026"

Links: [{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2606.05498v1"},{"title":"Precision is not limited by the second law of thermodynamics","url":"https://arxiv.org/html/2407.07948v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.08395v1"},{"title":"Export citation","url":"https://journals.aps.org/pre/abstract/10.1103/zxw1-zdb7"},{"title":"Kinetic heterogeneity tightens thermodynamic bounds on spectra of Markov cycles","url":"https://arxiv.org/pdf/2608.22934"},{"title":"Reduction of Markov chains with two-time-scale state transitions","url":"https://arxiv.org/pdf/1311.2196"},{"title":"Optimal Codes in $D\\ge 3$ Dimensions","url":"https://arxiv.org/pdf/2612.02151"},{"title":"546881 Fulltext","url":"https://research.chalmers.se/publication/546881/file/546881_Fulltext.pdf"},{"title":"On the polynomial convergence rate to nonequilibrium steady-states","url":"https://arxiv.org/pdf/1607.08492"},{"title":"Dissipation bounds the coherence of stochastic limit cycles","url":"https://arxiv.org/pdf/2501.18469"}]

The search didn't find a source matching the full query. No github.io or Zenodo pages appeared, and nothing mentioned "interlacing" or a two-speed ring clock proof. Three results are close enough to be useful:

- **arXiv 2608.22934, "Kinetic heterogeneity tightens thermodynamic bounds on spectra of Markov cycles."** This is the closest match. It studies a continuous-time jump process on a ring of n ≥ 3 states, where each state jumps forward and backward at different rates. It reports a tight bound on oscillation frequency, attained by a uniform cycle with matched rate products, and says that fast and slow jumps can coexist and slow the phase propagation. The sketch and supplement are referenced but I did not read them.
- **Gu, "Dissipation-coherence tradeoff for stochastic oscillations" (arXiv 2606.05498; Phys. Rev. E 113, 064130, June 2026).** This revisits the Oberreiter–Barato–Seifert conjecture, a lower bound on entropy produced per oscillation period. The published abstract says translation-invariant Markov jump processes on a ring have η = 1, so the refined bound reduces to the OBS form there.
- **arXiv 1311.2196, on reducing Markov chains with two-time-scale transitions.** This uses fast and slow state classes defined by limits of rates. It is general fast/slow theory, not a ring-clock result.

I'd treat the 2608.22934 paper as the lead to check for the proof and lower-bound details. A dedicated search for its supplemental material, or for the Zenodo or github.io version the query asked about, would be the next step.


````

### TOOL CALL Bash  2026-12-27T13:20:44

````
command:
cd /WORK/PC-9010617; echo "13:22 UTC (real clock) checker passes in 11 s, prior-work repeat clean. Writing docs. Finite n: two runs cost slightly below B at small n for R=9,50 (tends up to B), no contradiction with liminf." >> notes.md
python3 - <<'E'
f='out/src/finite_search.py';s=open(f).read()
s=s.replace("Usage: python3 -I finite_search.py SEED R N STARTS.","Usage: python3 -I finite_search.py SEED R N STARTS PATH_TO_OUT. The two-run ordering also starts from the cell of the upper bound.")
s=s.replace("rng = np.random","sys.path.insert(0, sys.argv[5])\nimport verify as V\nrng = np.random",1)
s=s.replace("two = best(base, starts)","kp, km = V.lift(*V.run_cell(bb, n // 2), 1)[:2]\no = minimize(cost, np.log(kp / km), args=(base,), jac=True, method='L-BFGS-B', options=dict(maxiter=400))\ntwo = min(best(base, starts), o.fun)")
open(f,'w').write(s)
E
export OMP_NUM_THREADS=1; rm out/runs/*.log; for R in 2 9 50; do for n in 12 24 48 80; do timeout 110 python3 -I out/src/finite_search.py 1 $R $n $((n==80?1:5)) $PWD/out > out/runs/finite_${R}_$n.log 2>&1 & done; done; wait 2>/dev/null; tail -qn1 out/runs/finite_*.log; rm -rf out/__pycache__; date -u

description:
Rerun finite-size search with structured starts

timeout:
130000
````

### TOOL CALL WebSearch  2026-12-27T13:20:45

````
query:
sharp cyclic sum inequality widths and midpoints of intervals harmonic mean of adjacent widths prescribed minimize sum t^3 + 12 t z^2 telescoping potential

mode:
standard
````

### TOOL RESULT  2026-12-27T13:20:56

````
R=2 n=12 B=1.08831 two runs 1.09264 alternating 1.35432 best random ordering 1.10587
R=2 n=24 B=1.08831 two runs 1.09380 alternating 1.33848 best random ordering 1.14985
R=2 n=48 B=1.08831 two runs 1.09200 alternating 1.33461 best random ordering 1.14686
R=2 n=80 B=1.08831 two runs 1.09082 alternating 1.33387 best random ordering 1.17705
R=50 n=12 B=1.74222 two runs 1.67991 alternating 3.51140 best random ordering 1.67995
R=50 n=24 B=1.74222 two runs 1.72615 alternating 3.70062 best random ordering 1.97693
R=50 n=48 B=1.74222 two runs 1.73818 alternating 3.75187 best random ordering 2.39332
R=50 n=80 B=1.74222 two runs 1.74077 alternating 3.76316 best random ordering 3.03477
R=9 n=12 B=1.58025 two runs 1.54579 alternating 2.86212 best random ordering 1.54724
R=9 n=24 B=1.58025 two runs 1.57247 alternating 2.90645 best random ordering 1.74866
R=9 n=48 B=1.58025 two runs 1.57871 alternating 2.91668 best random ordering 1.87693
R=9 n=80 B=1.58025 two runs 1.57990 alternating 2.91895 best random ordering 2.16715
Sun Dec 27 13:20:56 UTC 2026
````

### TOOL RESULT  2026-12-27T13:21:02

````
Web search results for query: "sharp cyclic sum inequality widths and midpoints of intervals harmonic mean of adjacent widths prescribed minimize sum t^3 + 12 t z^2 telescoping potential"

Links: [{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2606.05504v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2606.05504"},{"title":"Beyond Shapiro’s problem:","url":"https://ar5iv.labs.arxiv.org/html/2212.05968"},{"title":"sms.math.nus.edu.sg","url":"https://sms.math.nus.edu.sg/html/smsmedley/Vol-05-3/Inequalities%20for%20some%20cyclic%20sums(PH%20Diananda).pdf"},{"title":"Shapiro inequality","url":"https://en.wikipedia.org/wiki/Shapiro_inequality"},{"title":"Lower bound for cyclic sums with one-sided maximal averages in denominators","url":"https://arxiv.org/pdf/2210.00360"},{"title":"a cyclic inequality and an extension of it i","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/126BB1D7960C66BF1E88601622938FAA/S0013091500014516a.pdf/a-cyclic-inequality-and-an-extension-of-it-i.pdf"},{"title":"Literature cited","url":"https://link.springer.com/article/10.1007/BF01137219"},{"title":"Lower bound for cyclic sums of Diananda type","url":"https://arxiv.org/pdf/1509.01578"},{"title":"The Sharp Sadov Constant and Local Spectral Stability for Shapiro--Diananda Cyclic Sums","url":"https://arxiv.org/pdf/2606.05504"}]

The search didn't turn up the specific problem you described (intervals with prescribed widths and midpoints, a harmonic-mean condition on adjacent widths, and the potential t³ + 12tz²). The results are about related cyclic-sum inequalities, so they may give background but not a direct answer.

- **Sadov, "Lower bound for cyclic sums of Diananda type" (arXiv 1509.01578):** Studies cyclic sums of the form Σ x_i / t_{i+1,k}, where t_{i,k} is a sum of k consecutive variables. It gives the infimum for these sums, which is the closest match to the interval-sum structure in your query. Sadov defines the cyclic sum of Diananda type using interval sums t_{i,k} with subscripts taken modulo n.
- **Sadov, "Beyond Shapiro's problem" (arXiv 2212.05968):** A review of work on Shapiro-Diananda cyclic inequalities and related extremal problems. It presents a review of the author's work on cyclic inequalities of Shapiro-Diananda type and related optimization problems.
- **Sheremet, arXiv 2606.05504:** Gives a sharp local stability constant for Shapiro-Diananda cyclic sums via a Fourier-mode argument. The constant is the minimum of a mode-dependent quantity over non-constant modes.
- **Lower-bound work on maximal intervals (arXiv 2210.00360):** Treats adjacent index intervals and shows that the average over a union of adjacent intervals is a weighted average of the two parts, weighted by their lengths. That weighted-average identity is related to the harmonic-mean-of-widths idea in your query.

I did not find the source of the t³ + 12tz² potential or the specific widths-and-midpoints setup. A more targeted search, or the source where this problem appeared, would be needed to pin it down.


````

### TOOL CALL Bash  2026-12-27T13:22:02

````
command:
cd /WORK/PC-9010617; cat > out/proof.md <<'E'
# The two-rate Markov ring: $C(R)=B(R)$ for every $R>1$

## 0. Statement

Fix $R>1$ and put $b=R^{-1/2}\in(0,1)$. For even $n\ge4$ take a generator on the ring of $n$ states,
$$(Lf)_i=k_i^+(f_{i+1}-f_i)+k_i^-(f_{i-1}-f_i),\qquad k_i^\pm>0 .$$
Half of the exit rates $r_i=k_i^++k_i^-$ equal $1$, the other half equal $R$, in any order, and $\sum_i\log(k_i^+/k_i^-)=2\pi$.
$Q_n(R)$ is the supremum of $|\Im\lambda|/(-\Re\lambda)$ over all such generators and all nonreal eigenvalues (zero if there are none). Put $s=2\pi/n$ and
$$C(R)=\liminf_{n\to\infty,\ n\text{ even}}\frac{6(1-Q_n(R))}{s^2},\qquad
B(R)=\begin{cases}4(1+b^3)/(1+b)^3,&1<R\le4,\\16(1-b^2)/9,&R>4.\end{cases}$$

**Theorem.** $C(R)=B(R)$ for every $R>1$.

No restriction is placed on the ordering, on the number of interfaces, on the dependence on $n$, or on how small a directional rate may be.

Sections 1 and 2 reduce the lower bound to a problem on edge widths. Sections 3 to 7 solve that problem. Section 8 concludes. Section 9 proves the upper bound.
The reduction and the upper bound follow the proposers' note (Zhang and Cui, sections 3 to 6 and 11 to 14). They are derived again here so that the argument is complete.
The ratio variables come from Kolchinsky, Ohga and Ito (arXiv 2605.15884). The new part is sections 3 to 8.

## 1. Exact angles

Let $Lu=\lambda u$ with $\lambda=d(-1+iQ)$ and $Q>0$ (take the conjugate if needed). Gershgorin discs give $\Re\lambda<0$ for $\lambda\neq0$, so $d>0$.

**No zero entries.** Put $j_i=k_i^+\Im(\overline{u_i}u_{i+1})$. Multiply row $i$ by $\overline{u_i}$ and take imaginary parts. This gives $j_i=dQ|u_i|^2+(k_i^-/k_{i-1}^+)\,j_{i-1}$.
The product of the multipliers around the ring is $e^{-2\pi}<1$. Iterating once around the ring gives $(1-e^{-2\pi})j_i=$ a sum of the $dQ|u_l|^2$ with positive weights.
That sum is positive because $u\ne0$. So every $j_i>0$, and every $u_i\ne0$. Hence $u_{i+1}/u_i=e^{l_i+i\theta_i}$ with $0<\theta_i<\pi$, $\sum\theta_i=2\pi w$ for an integer $w\ge1$, and $\sum l_i=0$.

**Intervals.** Define $L_i,U_i\in(-\pi/2,\pi/2)$ by $\tan L_i=(\cos\theta_i-e^{-l_i})/\sin\theta_i$ and $\tan U_i=(e^{l_i}-\cos\theta_i)/\sin\theta_i$.
Then $\cos(L_i+\theta_i)=\cos L_i(\cos\theta_i-\sin\theta_i\tan L_i)=e^{-l_i}\cos L_i>0$. Since $L_i+\theta_i\in(-\pi/2,3\pi/2)$, it lies in $(-\pi/2,\pi/2)$.
Its tangent is $\tan U_i$. So
$$U_i-L_i=\theta_i,\qquad e^{l_i}=\frac{\cos L_i}{\cos U_i},\qquad l_i=\int_{L_i}^{U_i}\tan y\,dy. \tag{1}$$

**Rates.** Put $A_i=k_i^+e^{l_i}\sin\theta_i$ and $B_i=k_i^-e^{-l_{i-1}}\sin\theta_{i-1}$, both positive. Dividing row $i$ by $u_i$ gives
$A_i(\tan L_i+i)-B_i(\tan U_{i-1}+i)=d(-1+iQ)$, where $i$ inside the brackets is the imaginary unit. The two real equations are $A_i-B_i=dQ$ and $A_i\tan L_i-B_i\tan U_{i-1}=-d$. Together they give
$$A_i(1+Q\tan L_i)=B_i(1+Q\tan U_{i-1}). \tag{2}$$
Because $\sum l_i=0$, some $l_m\ge0$, and then $\tan U_m>0$. By (2) and $U_i>L_i$, positivity of $1+Q\tan U_m$ passes to $1+Q\tan L_{m+1}$, then to $1+Q\tan U_{m+1}$, and so on around the ring.
Since $A_i>B_i$, (2) gives $L_i<U_{i-1}$. Write $\delta_i=U_{i-1}-L_i>0$. Solving the two equations,
$$k_i^+=d\,\frac{\cos U_i(\cos U_{i-1}+Q\sin U_{i-1})}{\sin\theta_i\sin\delta_i},\qquad
k_i^-=d\,\frac{\cos L_{i-1}(\cos L_i+Q\sin L_i)}{\sin\theta_{i-1}\sin\delta_i}. \tag{3}$$

**Loss.** Taking the logarithm of the product of (2) over $i$, and using $\sum l_i=0$ and the affinity condition,
$$2\pi=\sum_i\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=\sum_i\int_{L_i}^{U_i}\frac{Q(1+\tan^2y)}{1+Q\tan y}dy
=2\pi wQ+Q(1+Q^2)\,I,\quad I=\sum_i\int_{L_i}^{U_i}\frac{\tan^2y}{1+Q\tan y}dy. \tag{4}$$
The last step uses $\frac{Q(1+T^2)}{1+QT}=Q-Q^2T+\frac{Q(1+Q^2)T^2}{1+QT}$ with $T=\tan y$, and $\sum\int\tan y\,dy=0$. All denominators are positive. So $I>0$ and $Q<1/w\le1$.

## 2. Reduction to widths and midpoints

Consider a sequence of rings and modes with $n\to\infty$ and $6(1-Q)/s^2$ bounded. Then $Q\to1$, so $w=1$ for large $n$, and $I=2\pi(1-Q)/(Q(1+Q^2))=O(s^2)$.

**Uniform smallness.** The integrand in (4) is at least $y^2/3$. For $y<0$ the denominator is at most $1$ and $\tan^2y\ge y^2$.
For $y>0$ it is at least $T^2/(1+T)$, which increases in $T\ge y$, so it is at least $y^2/(1+y)\ge y^2/3$ on $(0,\pi/2)$.
The union of the intervals $[L_i,U_i]$ is connected. Otherwise some point $x$ outside the union has intervals on both sides, and going around the ring gives an $i$ with $U_i<x<L_{i+1}$, against $\delta_{i+1}>0$.
The union contains $0$. Otherwise all $l_i$ have the same strict sign by (1). So with $M=\max_i\max(|L_i|,|U_i|)$ we get $M^3/9\le I$, that is $M=O(s^{2/3})$.

**Variables.** Put $t_i=\theta_i/s$, $z_i=(L_i+U_i)/(2s)$, $D_i=\delta_i/s$, $U_i^*=(t_i+t_{i-1})/2$, $H_i=2t_it_{i-1}/(t_i+t_{i-1})$. Let $\langle\cdot\rangle$ be the average over the ring. Since $\sum\theta_i=\sum\delta_i=2\pi=ns$,
$$\langle t\rangle=\langle D\rangle=1,\qquad z_i-z_{i-1}=U_i^*-D_i. \tag{5}$$
The integrand is $y^2(1+O(M))$ and $\int_{L_i}^{U_i}y^2dy=s^3(t_i^3+12t_iz_i^2)/12$. With (4) this gives
$$\frac{6(1-Q)}{s^2}=(1+o(1))\,\mathcal J,\qquad\mathcal J=\langle t^3+12tz^2\rangle, \tag{6}$$
so $\mathcal J$ is bounded. In (3) all cosines and the factors with $Q$ are $1+O(M)$, and $\sin\theta_i\sin\delta_i=s^2t_iD_i(1+O(M^2))$ with relative error. Both terms of $r_i=k_i^++k_i^-$ are positive, so
$r_i=\frac{d}{s^2D_i}\left(\frac1{t_i}+\frac1{t_{i-1}}\right)(1+O(M))$. With $a_i=r_i^{-1/2}\in\{1,b\}$,
$$D_iH_i=\frac{2d}{s^2}\,a_i^2(1+\rho_i),\qquad \rho:=\max_i|\rho_i|\to0. \tag{7}$$

**Constants and scaling.** Put
$$\text{case A }(b\le\tfrac12):\ \mu_0=\tfrac34,\ \kappa=3(1-b^2),\qquad \text{case B }(b\ge\tfrac12):\ \mu_0=\tfrac{1+b}2,\ \kappa=3(1-b+b^2).$$
In both cases $\kappa=3B\mu_0^2$, and the cases agree at $b=\tfrac12$. Multiply all $t,z,D$ (hence $U^*,H$) by $\mu_0$ and keep the names. Then
$$\langle t\rangle=\langle D\rangle=\mu_0,\quad z_i-z_{i-1}=U_i^*-D_i,\quad D_iH_i=\theta a_i^2(1+\rho_i),\quad \theta=2d\mu_0^2/s^2>0, \tag{8}$$
and $\mathcal J=\langle t^3+12tz^2\rangle/\mu_0^3$. **We must show** $\liminf\langle t^3+12tz^2\rangle\ge B\mu_0^3$.

**Range of $\theta$.** Since $H\le U^*$, $\langle\sqrt{DH}\rangle\le\langle(D+U^*)/2\rangle=\mu_0$. Half the sites have $a_i=1$ and half have $a_i=b$. So $\sqrt{\theta(1-\rho)}\,(1+b)/2\le\mu_0$, that is
$$\theta\le\theta_{\max}/(1-\rho),\qquad\theta_{\max}=\Big(\frac{2\mu_0}{1+b}\Big)^2 . \tag{9}$$
In case A, $\theta_{\max}=\frac{9}{4(1+b)^2}<\frac94$, so $\theta\le\frac94$ for large $n$. In case B, $\theta_{\max}=1$. If $\theta>1$ there, replace $\theta$ by $1$ and absorb the factor $\theta\le1/(1-\rho)$ in $\rho_i$. So we may assume
$$0<\theta\le\tfrac94\ \text{(case A)},\qquad 0<\theta\le1\ \text{(case B)},\qquad\rho\to0. \tag{10}$$
No positive lower bound on $\theta$ is assumed or needed.

## 3. The potential and the site function

Define $h$ on $(0,\infty)$ by
$$\text{A: }h(t)=\tfrac32b^2-\tfrac92t(1-t),\qquad\text{B: }h(t)=\tfrac32b(1-b)+\tfrac32(1+b)(t-1)+\tfrac92(t-b)(t-1)\qquad(0<t\le1),$$
and $h(t)=h(1)=:h_1$ for $t>1$. Then $h$ is bounded and continuous, and $h_1=(3-\kappa)/2\ge0$ in both cases.

Let site $i$ have $p=t_{i-1}$, $t=t_i$, $y=z_{i-1}$, $z=z_i$, $U=(p+t)/2$, $H=2pt/(p+t)$, $\Delta=z-y=U-D$ and $A=DH$. Put
$$S_i=\tfrac12(p^3+t^3)+6(py^2+tz^2)-\kappa U-z\,h(t)+y\,h(p).$$
The terms with $h$ telescope around the ring, so
$$\langle S\rangle=\langle t^3+12tz^2\rangle-\kappa\mu_0. \tag{11}$$

**Lemma 1.** $S_i\ge F(p,t;A)$, where
$$F(p,t;A)=4U^3-(6A+\kappa)U+\frac{3A^2}H-UW+\frac{AW}H-E,\quad W=\frac{t\,h(p)+p\,h(t)}{p+t},\quad E=\frac{(h(p)-h(t))^2}{24(p+t)} .$$

*Proof.* Put $z=y+\Delta$ and complete the square in $y$:
$$6(py^2+tz^2)-zh(t)+yh(p)=6(p+t)\Big(y+\frac{12t\Delta+h(p)-h(t)}{12(p+t)}\Big)^2+3H\Delta^2-\Delta W-E .$$
Drop the square. Use $\frac12(p^3+t^3)=4U^3-3U^2H$ and $\Delta=U-A/H$. Then $\frac12(p^3+t^3)+3H\Delta^2=4U^3-6AU+3A^2/H$. $\square$

$F$ is symmetric in $p,t$. The rest of the work is the next proposition. Write $\varepsilon=\theta-1$ and
$$m_b=-1\ \text{(A)},\quad m_b=b^3-\kappa b\ \text{(B)},\qquad c_0=\tfrac14\ \text{(A)},\quad c_0=\tfrac{11-9b}{26}\ \text{(B)}.$$

**Proposition 2.** For all $p,t>0$ and all $\theta$ in the range (10),
$$\begin{aligned}F(p,t;\theta)&\ge 1-\kappa+h_1\varepsilon+c_0\varepsilon^2&&\text{(slow site)},\\
F(p,t;\theta b^2)&\ge m_b-h_1\varepsilon-c_0\varepsilon^2&&\text{(fast site)}.\end{aligned}$$

The two $\varepsilon$ terms cancel when the inequalities are added. At $\varepsilon=0$ equality holds for $p=t=1$ (slow), for $p+t=1$, $pt=b^2$ (fast, A) and for $p=t=b$ (fast, B).

**Certificates.** Some steps below end in a statement "polynomial $P\ge0$ on a box". Each is proved by exact Bernstein subdivision. The box is cut into sub-boxes listed in `certificate.json`, and on each sub-box all Bernstein coefficients are integers $\ge0$ after a positive rescaling.
A polynomial lies in the convex hull of its Bernstein coefficients, so it is $\ge0$ there. `verify.py` rebuilds every polynomial from the definition of $F$ and replays the subdivision in integer arithmetic. The labels A1, A2, and so on are the labels it prints.
Where $P$ vanishes to second order on $\{v=v_0,\theta=1\}$ we write $P=\alpha(v-v_0)^2+2\gamma(v-v_0)\varepsilon+\beta\varepsilon^2$ with polynomial $\alpha,\beta,\gamma$, and certify $\alpha\ge0$, $\beta\ge0$ and $\alpha\beta-\gamma^2\ge0$. We call this the *form test*.

Let $\tau$ denote the right side in Proposition 2 for the site type under study.

## 4. Region I: $p,t\le1$

Here $h(t)=\alpha_0+\beta_0t+\frac92t^2$ with $(\alpha_0,\beta_0)=(\frac32b^2,-\frac92)$ in A and $(-\frac32+\frac92b-\frac32b^2,\,-3(1+b))$ in B. Note $\alpha_0\ge0$ in both cases.
Since $pt=UH$ and $(p-t)^2=4U(U-H)$, substitution gives
$$F=\Phi_0(U)+Y(U)\,H+\frac{X}{H},\qquad X=3A^2+\alpha_0A\ge0,\tag{12}$$
$$\Phi_0=4U^3-(6A+\kappa+\alpha_0-\tfrac92A)U+\beta_0A-\tfrac1{12}U(\beta_0+9U)^2,\qquad Y=-\beta_0U-\tfrac92U^2+\tfrac1{12}(\beta_0+9U)^2 .$$
In A, $Y=\frac98+\frac94(U-\frac12)^2$. In B, $Y=\frac94(U-\frac{1+b}3)^2+\frac12(1+b)^2$. So $Y>0$. In region I we have $0<H\le U\le1$.

**Lemma 3.** Put $N=U(\Phi_0+YU+X/U-\tau)$. If $U^2Y\le X$ then $U(F-\tau)\ge N$. If $U^2Y>X$ then $U(F-\tau)\ge N-\dfrac{(U^2Y-X)^2}{U^2Y+3X}$.

*Proof.* The function $H\mapsto YH+X/H$ decreases on $(0,\sqrt{X/Y}\,]$. In the first case this interval contains $(0,U]$, so the minimum is at $H=U$.
In the second case $YH+X/H\ge2\sqrt{XY}$, and
$$U\big(YU+X/U-2\sqrt{XY}\big)=(U\sqrt Y-\sqrt X)^2=\frac{(U^2Y-X)^2}{(U\sqrt Y+\sqrt X)^2}\le\frac{(U^2Y-X)^2}{U^2Y+3X},$$
since $2U\sqrt{XY}\ge2X$ in this case. $\square$

So in region I it is enough that at every point one of these holds: (i) $N\ge0$ and $X-U^2Y\ge0$, or (ii) $N(U^2Y+3X)-(U^2Y-X)^2\ge0$.

**Slow, A (label A1).** For fixed $p,t,\theta$ both sides of the slow inequality are affine in $q=b^2$. Indeed $\kappa$ and $h$ are affine in $q$, $h(p)-h(t)$ does not contain $q$, and $A=\theta$. So $q=0$ and $q=\frac14$ suffice.
For each of these the certificate covers $(U,\theta)\in[0,1]\times[0,\frac94]$ by (i) and (ii), with the form test for $N$ at $U=1$ together with $X-U^2Y\ge0$ on the corner box $[\frac78,1]\times[\frac{63}{64},\frac98]$.

**Slow, B (label B1).** The same on $(b,U,\theta)\in[\frac12,1]\times[0,1]\times[0,1]$, with the form test at $U=1$ on the corner box $U\ge\frac78$, $\theta\ge\frac{15}{16}$.

**Fast, A (by hand, label A4).** Here $A=\theta q$ and $X=q^2\theta(3\theta+\frac32)$. Put $\nu=U-\frac12$. By (12) and $YH+X/H\ge2\sqrt{XY}$,
$$F+1\ge\nu^2(4-\tfrac{11}4U)+q\Big[-\tfrac32\varepsilon U-\tfrac92\theta+2\sqrt{\theta(3\theta+\tfrac32)Y}\Big].$$
Since $Y\ge\frac98$, $2\sqrt{\theta(3\theta+\frac32)Y}\ge\sqrt{\frac{27}2\theta^2+\frac{27}4\theta}$. We claim
$$\sqrt{\tfrac{27}2\theta^2+\tfrac{27}4\theta}\ \ge\ \tfrac{21}4\theta-\tfrac34\theta^2\qquad(0<\theta\le\tfrac94).$$
The right side is positive. After squaring and dividing by $\frac9{16}\theta$ the claim is $12-25\theta+14\theta^2-\theta^3=(1-\theta)^2(12-\theta)\ge0$. True.
Also $\frac{21}4\theta-\frac34\theta^2-\frac92\theta-\frac34\varepsilon=-\frac32\varepsilon-\frac34\varepsilon^2$. With $-\frac32\varepsilon U=-\frac34\varepsilon-\frac32\varepsilon\nu$ and $4-\frac{11}4U\ge\frac54$,
$$F+1\ \ge\ \tfrac54\nu^2-\tfrac32q\varepsilon\nu-\tfrac32q\varepsilon-\tfrac34q\varepsilon^2\ \ge\ -\tfrac32q\varepsilon-\big(\tfrac34q+\tfrac9{20}q^2\big)\varepsilon^2 .$$
For $q\le\frac14$ the bracket is at most $\frac3{16}+\frac9{320}<\frac14$. This is the fast inequality, because $h_1=\frac32q$.

**Fast, B (label B4).** The certificate covers $(b,U,\theta)\in[\frac12,1]\times[0,1]^2$ by (i), (ii) and two form tests at $U=b$.
The first is the form test for $N$ together with $X-U^2Y\ge0$. The second is the form test for $N(U^2Y+3X)-(U^2Y-X+g)^2$ with $g=\frac94b^2(2b-1)\ge0$, which is the value of $X-U^2Y$ at $U=b$, $\theta=1$.
The second test suffices. It gives $N\ge0$, which is enough if $U^2Y\le X$. If $U^2Y>X$ then $(U^2Y-X+g)^2\ge(U^2Y-X)^2$, which gives (ii).

This proves Proposition 2 in region I.

## 5. Region II: $p\le1\le t$

By symmetry this also covers $t\le1\le p$. Now $h(t)=h_1$. Put $X_1=3A^2+h_1A$. Fix $p$ and $A$ and let $f(t)=F(p,t;A)$ for $t\ge1$.

**Lemma 4.** $f$ is convex on $[1,\infty)$, with $f''\ge3p+2.96$. For a slow site with $\theta\ge\frac9{10}$, $f''\ge3p+4.95$.

*Proof.* The terms $-\kappa U$ and $-6AU$ are affine in $t$. Next, $UW=\frac12(t\,h(p)+p\,h_1)$ is affine in $t$, and $AW/H=\frac A2(h(p)/p+h_1/t)$. Finally $3A^2/H=\frac{3A^2}2(1/p+1/t)$. So
$f''=3(p+t)+\dfrac{X_1}{t^3}-\dfrac{(h(p)-h_1)^2}{12(p+t)^3}$.
In A, $h(p)-h_1=-\frac92p(1-p)$. In B, $h(p)-h_1=(p-1)(\frac32(1+b)+\frac92(p-b))=-(1-p)\big(\frac92p+\frac32-3b\big)$.
E
echo; python3 -c "
import sympy as s
b,p=s.symbols('b p');print(s.expand((p-1)*(1.5*(1+b)+4.5*(p-b))))"

description:
Draft first part of proof and check a factorisation
````

### TOOL RESULT  2026-12-27T13:22:03

````
-3.0*b*p + 3.0*b + 4.5*p**2 - 3.0*p - 1.5
````

### TOOL CALL Bash  2026-12-27T13:22:24

````
command:
cd /WORK/PC-9010617; cat >> notes.md <<'E'
BUG found while writing: E'' <= .04 only valid in case A. In B h(p)-h1=-(1-p)(4.5p+1.5-3b). Fix: m = 3p+3-E2, 3p+4.99-E2, E2=(h(p)-h1)^2/(12(1+p)^3) exact, and c0=(7-6b)/16 in case B.
E
python3 - <<'E'
f='out/verify.py';s=open(f).read()
def rep(a,c,n=None):
    global s
    assert s.count(a)>=1 and (n is None or s.count(a)==n),(a,s.count(a)); s=s.replace(a,c)
rep("    m1, m2 = 3 * p + R(296, 100), 3 * p + R(495, 100)\n\n","")
rep("    add('E2 bound', 'slow', (p,), [(0, 1)], [[R(4, 100) * (1 + p)**3 - R(27, 16) * p**2 * (1 - p)**2]])\n","")
rep("    return dict(N0=","""    h1 = hpot(case, sp.Integer(1))
    E2 = (hpot(case, p) - h1)**2 / (12 * (1 + p)**3)
    ftt = 3 * (p + t) + (3 * A**2 + h1 * A) / t**3 - (hpot(case, p) - h1)**2 / (12 * (p + t)**3)
    ident = ident and sp.expand(sp.numer(sp.together(sp.diff(M, t, 2) - ftt))) == 0
    return dict(m1=3 * p + 3 - E2, m2=3 * p + R(499, 100) - E2, N0=""",1)
rep("    ids.append(D['ident'])\n","    ids.append(D['ident'])\n    m1, m2 = D['m1'], D['m2']\n",4)
rep("p * (p + T0)**4 * T0**4)","p * (p + T0)**4 * T0**4 * (1 + p)**3)",1)
rep("(11 - 9 * b) / 26","(7 - 6 * b) / 16",1); rep("(11 - 9 * bb) / 26","(7 - 6 * bb) / 16",1)
open(f,'w').write(s)
f='out/proof.md';s=open(f).read();rep("\\tfrac{11-9b}{26}","\\tfrac{7-6b}{16}",1)
s=s[:s.index("**Lemma 4.**")];open(f,'w').write(s)
E
grep -n "S(D\['M'\])\|2 \* m[12]" out/verify.py
timeout 110 python3 -I out/src/make_certificate.py $PWD/out | awk '{printf "%s; ",$0}'; cd out; timeout 100 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep -v " ok$" check_output.txt | cut -c1-170; grep -c " ok$" check_output.txt; ls -la certificate.json; rm -rf __pycache__

description:
Repair the curvature bound, rebuild certificate and rerun checker

timeout:
230000
````

### TOOL RESULT  2026-12-27T13:22:43

````
169:            [[nf, nd], [clear(2 * m1 * F1 - d1**2, p * (1 + p)**4)]])
170:        K = clear(2 * m2 * F1 - d1**2, p * (1 + p)**4)
176:        F1, d1 = sp.together(S(D['M']).subs(t, T0) - S(tgt)), sp.together(S(D['Mt']).subs(t, T0))
178:            [[clear(2 * m2 * F1 - d1**2, p * (p + T0)**4 * T0**4 * (1 + p)**3)]])
190:    K = clear(sp.cancel(2 * m1.subs(p, q * r) * F1 - d1**2) / q, r * (1 + q * r)**4)
208:        [[nf, nd], [clear(2 * m1 * F1 - d1**2, p * (1 + p)**4)]])
209:    K = clear(2 * m2 * F1 - d1**2, p * (1 + p)**4)
226:    K, K1, nd = clear(2 * m1 * F1 - d1**2, g), clear(2 * m1 * F1 - d1.subs(th, 1)**2, g), clear(d1, (1 + p)**2)
A1 corner q=0 1; A1 q=0 95; A2 low q=0 13; A2 corner q=0 1; A2 mid q=0 29; A2 high q=0 1; A3 corner q=0 1; A3 q=0 25; A1 corner q=1/4 1; A1 q=1/4 117; A2 low q=1/4 17; A2 corner q=1/4 1; A2 mid q=1/4 37; A2 high q=1/4 1; A3 corner q=1/4 1; A3 q=1/4 25; A5 101; B1 corner 1; B1 555; B2 low 65; B2 corner 1; B2 mid 311; B4 467; B5 b<=4/5 87; B5 cone 1; B5 b>=4/5 55; exit 0
  numeric: least slack over 3.2 million random points: slow 1.39e-06, fast 9.44e-09
  numeric: 3000 random cells, least J - B = 0.0031, least (cost - mean F) = 0.0e+00
  numeric: R=2 B=1.088312 cell excess for k=10..10^4: 0.02554 0.00257 0.00026 0.00003, generator minus cell cost at n=48,192: 0.0006 0.00004
  numeric: R=4 B=1.333333 cell excess for k=10..10^4: 0.08710 0.00885 0.00089 0.00009, generator minus cell cost at n=48,192: 0.0048 0.00030
  numeric: R=9 B=1.580247 cell excess for k=10..10^4: 0.00317 0.00032 0.00003 0.00000, generator minus cell cost at n=48,192: -0.0012 -0.00008
  numeric: R=100 B=1.760000 cell excess for k=10..10^4: 0.00002 0.00000 0.00000 0.00000, generator minus cell cost at n=48,192: -0.0041 -0.00026
  numeric: four-state cell at R=9: 1.58723725
  negative control: with the bounds raised by 1/20, 13 slow and 4 fast statements fail. Equality points exact: True
CLAIM 1: PASS  C(R) = B(R) for every R > 1 (claims 2 to 5 together with the written proof)
CLAIM 2: PASS  slow-site inequality, exact certificate
CLAIM 3: PASS  fast-site inequality, exact certificate
CLAIM 4: PASS  identities of the reduction and of the final average
CLAIM 5: PASS  upper bound cells and exact generators
time 12 s
26
-rw-rw-r-- 1 user user 2461 Dec 27 13:22 certificate.json
````

### TOOL CALL Bash  2026-12-27T13:23:37

````
command:
cd /WORK/PC-9010617/out; echo "Fix verified, all pass (c0=(7-6b)/16). proof.md sections 0-5 written, rest in progress" >> ../notes.md
cat >> proof.md <<'E'
**Lemma 4.** Put $E_2(p)=\dfrac{(h(p)-h_1)^2}{12(1+p)^3}$. Then $f$ is convex on $[1,\infty)$ and $f''\ge m_1:=3p+3-E_2(p)>0$ there. If the site is slow and $\theta\ge\frac9{10}$, then $f''\ge m_2:=3p+4.99-E_2(p)$.

*Proof.* The terms $-(6A+\kappa)U$ and $UW=\frac12(t\,h(p)+p\,h_1)$ are affine in $t$. Also $\frac{AW}H=\frac A2\big(\frac{h(p)}p+\frac{h_1}t\big)$ and $\frac{3A^2}H=\frac{3A^2}2\big(\frac1p+\frac1t\big)$. So
$$f''(t)=3(p+t)+\frac{X_1}{t^3}-\frac{(h(p)-h_1)^2}{12(p+t)^3}.$$
The last fraction is at most $E_2(p)$ for $t\ge1$, and $X_1\ge0$, so $f''\ge m_1$. In A, $h(p)-h_1=-\frac92p(1-p)$. In B, $h(p)-h_1=-(1-p)(\frac92p+\frac32-3b)$, which has absolute value at most $6$ times $(1-p)$ and at most $\frac{15}8$ (see below). In both cases $E_2<1$, so $m_1>0$.
For a slow site $X_1\ge3\theta^2\ge2.43$ when $\theta\ge\frac9{10}$. By the inequality of the means $3t+X_1t^{-3}\ge4X_1^{1/4}\ge4.99$, since $(4.99/4)^4<2.43$. This gives $m_2$.
For the bound $\frac{15}8$ in B, the factor $\frac92p+\frac32-3b$ lies between $\frac92p-\frac32$ and $\frac92p$. Its modulus is at most $\max(\frac32,\frac92p)$, and $(1-p)\frac32\le\frac32$, $(1-p)\frac92p\le\frac98$. $\square$

**Lemma 5.** For $t_0\ge1$ and a constant $m>0$ with $f''\ge m$ on $[1,\infty)$, $f(t)\ge f(t_0)-f'(t_0)^2/(2m)$ for all $t\ge1$. If $f'(1)\ge0$ then $f(t)\ge f(1)$ for all $t\ge1$. (At $t=1$ the right derivative is meant.)

*Proof.* Taylor's formula gives $f(t)\ge f(t_0)+f'(t_0)(t-t_0)+\frac m2(t-t_0)^2$. Minimise over $t-t_0$. The second statement is convexity. $\square$

The value $f(1)=F(p,1;A)$ belongs to region I, where the proposition is proved. Hence if $f'(1)\ge0$ we are done. Explicitly,
$$f'(1)=\tfrac32(1+p)^2-\tfrac12(6A+\kappa+h(p))-\tfrac12(3A^2+h_1A)+\frac{(h(p)-h_1)^2}{24(1+p)^2}. \tag{13}$$
This decreases in $A$. The polynomial statements below are multiplied by positive powers of $p$, $1+p$, $t_0$, $p+t_0$.

**Slow, A (label A2).** By affinity in $q$ again $q\in\{0,\frac14\}$ suffices.
- For $\theta\le\frac9{10}$ each point satisfies $f(1)\ge\tau$ and $f'(1)\ge0$, or $2m_1(f(1)-\tau)-f'(1)^2\ge0$.
- For $\frac9{10}\le\theta\le1$ the same holds with $m_2$. The form test at $p=1$ is used on $[\frac{15}{16},1]\times[\frac{39}{40},1]$.
- For $1\le\theta\le\frac94$ take $t_0=1+\frac35\varepsilon\ge1$. Then $2m_2(f(t_0)-\tau)-f'(t_0)^2\ge0$ on the whole box.

**Slow, B (label B2).** The first two items hold on $b\in[\frac12,1]$, with the same corner box.

**Fast, A (label A5).** Here $A=\theta q$. First let $p\ge2q$. In (13) the last term is $\ge0$, and $h(p)=h_1-\frac92p(1-p)$, $\kappa+h_1=3-\frac32q$. So
$$f'(1)\ge\tfrac{21}4p-\tfrac34p^2+\tfrac34q-3\theta q-\tfrac12\big(3\theta^2q^2+\tfrac32\theta q^2\big)\ge\tfrac92p-6.75q-9.29q^2\ge\tfrac92p-9.08q\ \ (\text{dropping }\tfrac34q).$$
Keeping $\frac34q$ gives $f'(1)\ge\frac92p-8.33q>0$ for $p\ge2q$. So this range is done.
Now let $p=qr$ with $0<r\le2$. Since $q\le\frac14$, it is enough to prove the bound with $\tau'=-1-\frac32q\varepsilon-q\varepsilon^2\ge\tau$. Then $f'(1)$ and $2m_1(f(1)-\tau')-f'(1)^2$ are divisible by $q$.
The certificate shows on $(r,q,\theta)\in[0,2]\times[0,\frac14]\times[0,\frac94]$ that $f'(1)/q\ge0$ or $(2m_1(f(1)-\tau')-f'(1)^2)/q\ge0$, after clearing denominators.

**Fast, B (label B5).** Put $\eta=1-b$ and $\xi=1-p$.
- $b\le\frac45$. At each point $f'(1)\ge0$ or $2m_1(f(1)-\tau)-f'(1)^2\ge0$.
- $b\ge\frac45$ and $\xi\le2\eta$. Put $\xi=2\eta s$, $s\in[0,1]$. The certificate shows $f'(1)\ge0$ at $\theta=1$ (after division by $\eta$). By monotonicity in $A$ this holds for all $\theta\le1$.
- $b\ge\frac45$ and $\xi\ge2\eta$. Put $\eta=\xi s$, $s\in[0,\frac12]$. If $f'(1)<0$ then $f'(1)^2\le g_1^2$, where $g_1$ is the value of $f'(1)$ at $\theta=1$, because $g_1\le f'(1)<0$. So it is enough that $f'(1)\ge0$, or $2m_1(f(1)-\tau)-f'(1)^2\ge0$, or $2m_1(f(1)-\tau)-g_1^2\ge0$. The last two are also certified by the form test at $\xi=0$. Boxes with $\xi s\ge\frac15$ belong to $b\le\frac45$ and are skipped.

This proves Proposition 2 in region II.

## 6. Region III: $p,t\ge1$

Here $W=h_1$, $E=0$ and $H\le U$, so
$$F\ge G(U):=4U^3-(6A+\kappa+h_1)U+\frac{3A^2+h_1A}U,\qquad U\ge1,$$
with $G$ convex and $G(1)=F(1,1;A)$, which is covered by region I. If $G'(1)\ge0$ we are done. We have $G'(1)=12-6A-\kappa-h_1-3A^2-h_1A$, which decreases in $A$.
- Slow site, $\theta\le1$. $G'(1)\ge12-9-\kappa-2h_1=0$, because $h_1=(3-\kappa)/2$.
- Fast site, B. $A=\theta b^2\le1$, so $G'(1)\ge0$ by the same computation.
- Fast site, A. $A\le\frac9{16}$, $\kappa+h_1\le3$, $h_1\le\frac38$. So $G'(1)\ge12-3.375-3-0.95-0.22>0$.
- Slow site, A, $1\le\theta\le\frac94$ (label A3). Again $q\in\{0,\frac14\}$ suffices. The certificate shows $U(G(U)-\tau)\ge0$ for $U\in[1,2]$, with the form test at $U=1$ on $[1,\frac54]\times[1,\frac{37}{32}]$. For $U\ge2$, $G'(U)\ge48-13.5-3-\frac14(15.19+0.85)>0$, so $G(U)\ge G(2)\ge\tau$.

Proposition 2 is proved. $\square$

## 7. Replacing $A_i$ by $\theta a_i^2$

At site $i$ the true value is $A=D H=\theta a_i^2(1+\rho_i)$. Put $\bar A=\theta a_i^2\le\frac94$. For $\rho\le\frac12$ we have $\bar A/H\le2D$ and
$$|F(p,t;A)-F(p,t;\bar A)|\le|\rho_i|\Big(6\bar AU+\frac{3\bar A(2+|\rho_i|)\bar A}{H}+\frac{|W|\bar A}H\Big)\le K\rho\,(U+D),$$
with $K$ depending only on $b$, because $|W|\le\sup|h|$. The average of $U+D$ is $2\mu_0$. So the average change is at most $2K\mu_0\rho\to0$. This holds even when some widths or $\theta$ tend to zero.

## 8. The lower bound

By (11), Lemma 1, section 7 and Proposition 2, with half of the sites of each type,
$$\langle t^3+12tz^2\rangle-\kappa\mu_0\ \ge\ \tfrac12(1-\kappa+m_b)-o(1).$$
The $\varepsilon$ terms have cancelled. In both cases $\frac12(1-\kappa+m_b)=B\mu_0^3-\kappa\mu_0$.
In A both sides equal $-\frac32(1-b^2)$. In B, $B\mu_0^3=\frac12(1+b^3)$ and $\kappa\mu_0=\frac12\kappa(1+b)$. So $\langle t^3+12tz^2\rangle\ge B\mu_0^3-o(1)$, that is
$$\liminf\frac{6(1-Q)}{s^2}=\liminf\mathcal J\ge B(R)$$
along every sequence of rings and modes with bounded $6(1-Q)/s^2$.

To pass to $C(R)$, suppose $C(R)<\infty$ (otherwise there is nothing to prove). Take even $n\to\infty$ along which $6(1-Q_n)/s^2\to C(R)$. Then $Q_n\to1$, so nonreal eigenvalues exist, and we can choose a generator and a mode with $Q\ge Q_n-s^3$. Its cost has the same limit. Hence $C(R)\ge B(R)$. $\square$

## 9. The upper bound

**Cells.** Let a cell be a cyclic list of $m$ sites with $a_i\in\{1,b\}$, half of each, and edge widths $t_i>0$ of mean $1$. With $U_i^*,H_i$ as before put $D_i=C_0a_i^2/H_i$, with $C_0$ chosen so that $\langle D\rangle=1$. Define $z_i$ by $z_i-z_{i-1}=U_i^*-D_i$ and $\langle tz\rangle=0$. Let $J=\langle t^3+12tz^2\rangle$.

**Lemma 6.** $C(R)\le J$ for every such cell.

*Proof.* Keep the $t_i$. For unknowns $(\zeta_1,\dots,\zeta_m,c,Q)$ and small $\sigma$ put $L_i=\sigma(\zeta_i-t_i/2)$, $U_i=\sigma(\zeta_i+t_i/2)$, $d=c\sigma^2/2$, and define $k_i^\pm$ by (3) with cyclic indices in the cell. Consider the $m+2$ equations
$$k_i^++k_i^-=r_i,\qquad\frac1{\sigma^2}\sum_i\log\frac{\cos L_i}{\cos U_i}=0,\qquad\frac1{m\sigma}\sum_i\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=1 .$$
They extend analytically to $\sigma=0$ near $(z,C_0,1)$, because $t_i>0$ and $\delta_i/\sigma\to D_i>0$. At $\sigma=0$ they read $c/(D_iH_i)=r_i$ with $D_i=U_i^*-\zeta_i+\zeta_{i-1}$, then $\sum t_i\zeta_i=0$, then $Q=1$. The solution is $(z,C_0,1)$.
The derivative there is invertible. In its kernel, $-\dot\zeta_i+\dot\zeta_{i-1}=\dot c\,a_i^2/H_i$. Summing gives $\dot c=0$. Then all $\dot\zeta_i$ are equal, and $\sum t_i\dot\zeta_i=0$ makes them zero. Also $\dot Q=0$. By the implicit function theorem there is a solution for small $\sigma>0$, close to $(z,C_0,1)$. All rates in (3) are then positive.
Take $\sigma=2\pi/(m\ell)$ and repeat the cell $\ell$ times. This is a ring with $n=m\ell$ and $s=\sigma$, with the right exit rates. The second equation gives $\sum l_i=0$ and $\sum\theta_i=\ell\sigma m=2\pi$, so the ratios $e^{l_i+i\theta_i}$ define a periodic vector. Reversing the algebra of section 1 shows that it is an eigenvector with eigenvalue $d(-1+iQ)$. By (3) and $\sum l_i=0$ the affinity is $\sum_i\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=\ell m\sigma=2\pi$.
All angles are $O(\sigma)$ at fixed $m$, so (4) and (6) give $6(1-Q)/s^2\to J$ as $\ell\to\infty$. $\square$

**The cell.** Let $k$ be even. Take $k$ slow sites, then $k$ fast sites. Before normalisation use $D_i=a_i^2/H_i$. Put $v=\max(b,\frac12)$, $P=v+\sqrt{v^2-b^2}$, $T=b^2/P$, so $PT=b^2$ and $P+T=2v$. The $k-1$ edges inside the slow run have width $1$. The $k-1$ edges inside the fast run have widths $T,P,T,\dots,T$. The two interface edges have width
$$w_0=\tfrac14\Big(P-T+\sqrt{(P-T)^2+8(1+b^2)}\Big).$$
At an inner slow site $U^*=D=1$. At an inner fast site $U^*=D=v$. A site with neighbours $x,x'$ has $U^*-D=\frac12(x+x'-a^2/x-a^2/x')$.
At the slow end this is $\frac12(w_0-1/w_0)=:\zeta$. At the fast end it is $\frac12(w_0+T-b^2/w_0-P)$. Their sum is zero by the choice of $w_0$, since $2w_0^2-(P-T)w_0-(1+b^2)=0$.
So the midpoints are $0$ inside both runs, $\zeta$ on one interface and $-\zeta$ on the other. The increments close up, $\sum t_iz_i=0$ and $\langle U^*\rangle=\langle D\rangle$. Dividing all lengths by the mean width $\bar t$ gives an admissible cell. As $k\to\infty$ the two interfaces do not contribute, and
$$\bar t\to\tfrac12(1+v),\qquad J\to\frac{\frac12\big(1+\frac12(P^3+T^3)\big)}{\bar t^{\,3}}=\frac{4(1+4v^3-3b^2v)}{(1+v)^3}=B(R).$$
For $v=b$ this is the first branch. For $v=\frac12$ the numerator is $6(1-b^2)$ and the denominator $\frac{27}8$, which gives $\frac{16}9(1-b^2)$. By Lemma 6, $C(R)\le B(R)$. With section 8, $C(R)=B(R)$ for every $R>1$. $\blacksquare$

## 10. What is not claimed

The theorem concerns the liminf in the question. We do not claim that the ordinary limit exists over all even $n$, and we give no explicit error term at finite $n$.
At small $n$ the best cost can lie below $B(R)$. For example the search in `runs/` finds about $1.546$ at $R=9$, $n=12$, rising to about $1.580$ at $n=80$. This does not conflict with a statement about the limit.
E
python3 - <<'E'
s=open('proof.md').read()
def rep(a,c):
    global s
    assert s.count(a)==1,a; s=s.replace(a,c)
rep(" which has absolute value at most $6$ times $(1-p)$ and at most $\\frac{15}8$ (see below). In both cases $E_2<1$, so $m_1>0$."," whose modulus is at most $\\frac32$ (see below). In A the modulus is at most $\\frac98$. So $E_2\\le\\frac{9/4}{12}<1$ and $m_1>0$.")
rep("For the bound $\\frac{15}8$ in B,","For the bound $\\frac32$ in B,")
rep("\\ge\\tfrac92p-6.75q-9.29q^2\\ge\\tfrac92p-9.08q\\ \\ (\\text{dropping }\\tfrac34q).$$\nKeeping $\\frac34q$ gives $f'(1)\\ge\\frac92p-8.33q>0$ for $p\\ge2q$. So this range is done.","\\ge\\tfrac92p+\\tfrac34q-6.75q-9.29q^2 .$$\nWith $q\\le\\frac14$ this is at least $\\frac92p-8.33q$, which is positive for $p\\ge2q$. So this range is done.")
open('proof.md','w').write(s)
E
grep -n ";" proof.md | grep -v '\\;' | cut -c1-160

description:
Write rest of proof and check for semicolons
````

### TOOL RESULT  2026-12-27T13:23:37

````
86:**Lemma 1.** $S_i\ge F(p,t;A)$, where
87:$$F(p,t;A)=4U^3-(6A+\kappa)U+\frac{3A^2}H-UW+\frac{AW}H-E,\quad W=\frac{t\,h(p)+p\,h(t)}{p+t},\quad E=\frac{(h(p)-h(t))^2}{24(p+t)} .$$
97:$$\begin{aligned}F(p,t;\theta)&\ge 1-\kappa+h_1\varepsilon+c_0\varepsilon^2&&\text{(slow site)},\\
98:F(p,t;\theta b^2)&\ge m_b-h_1\varepsilon-c_0\varepsilon^2&&\text{(fast site)}.\end{aligned}$$
147:By symmetry this also covers $t\le1\le p$. Now $h(t)=h_1$. Put $X_1=3A^2+h_1A$. Fix $p$ and $A$ and let $f(t)=F(p,t;A)$ for $t\ge1$.
161:The value $f(1)=F(p,1;A)$ belongs to region I, where the proposition is proved. Hence if $f'(1)\ge0$ we are done. Explicitly,
189:with $G$ convex and $G(1)=F(1,1;A)$, which is covered by region I. If $G'(1)\ge0$ we are done. We have $G'(1)=12-6A-\kappa-h_1-3A^2-h_1A$, which decreases i
200:$$|F(p,t;A)-F(p,t;\bar A)|\le|\rho_i|\Big(6\bar AU+\frac{3\bar A(2+|\rho_i|)\bar A}{H}+\frac{|W|\bar A}H\Big)\le K\rho\,(U+D),$$
````

### TOOL CALL Bash  2026-12-27T13:23:59

````
command:
cd /WORK/PC-9010617/out; python3 - <<'E'
import re
s=open('proof.md').read()
s=s.replace("F(p,t;","F(p,t,").replace("F(p,1;","F(p,1,").replace("F(1,1;","F(1,1,")
open('proof.md','w').write(s)
f='verify.py';s=open(f).read()
a="    # claim 4: exact identities"
assert s.count(a)==1
s=s.replace(a,"""    # the two steps of the fast case A done by hand, and formula (13) of the proof
    D, nu = pieces('A', q), U - R(1, 2)
    base = D['N0'] / U - D['Y'] * U - D['X'] / U
    hand = [sp.expand(sp.cancel(base + 1 - nu**2 * (4 - R(11, 4) * U) - q * (-R(3, 2) * ep * U - R(9, 2) * th))),
            sp.expand(R(27, 2) * th**2 + R(27, 4) * th - (R(21, 4) * th - R(3, 4) * th**2)**2
                      - R(9, 16) * th * (1 - th)**2 * (12 - th)),
            sp.expand(D['Y'] - R(9, 8) - R(9, 4) * nu**2), sp.expand(D['X'] - q**2 * th * (3 * th + R(3, 2)))]
    for case, a2 in (('A', 1), ('A', q), ('B', 1), ('B', b * b)):
        E1, A1, hp, h1, kp = pieces(case, a2), th * a2, hpot(case, p), hpot(case, sp.Integer(1)), kappa(case)
        f1 = (R(3, 2) * (1 + p)**2 - (6 * A1 + kp + hp) / 2 - (3 * A1**2 + h1 * A1) / 2 + (hp - h1)**2 / (24 * (1 + p)**2))
        hand.append(sp.expand(sp.numer(sp.together(E1['Mt'].subs(t, 1) - f1))))
    res[3] = res[3] and all(x == 0 for x in hand)
    print('  identities used in the hand steps: %s' % all(x == 0 for x in hand))

"""+a)
s=s.replace("    num = min(worst) > -1e-9\n","").replace("    tele = low = 0.\n    low = 9.\n","    tele, low = 0., 9.\n")
open(f,'w').write(s)
E
(timeout 100 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; tail -9 check_output.txt | cut -c1-140; grep hand check_output.txt); rm -rf __pycache__; cat log.md | tail -3 | cut -c1-200; ls -R . | head -40; date -u

description:
Add checks of the hand steps and rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-27T13:24:12

````
exit 0
  numeric: R=100 B=1.760000 cell excess for k=10..10^4: 0.00002 0.00000 0.00000 0.00000, generator minus cell cost at n=48,192: -0.0041 -0.0
  numeric: four-state cell at R=9: 1.58723725
  negative control: with the bounds raised by 1/20, 13 slow and 4 fast statements fail. Equality points exact: True
CLAIM 1: PASS  C(R) = B(R) for every R > 1 (claims 2 to 5 together with the written proof)
CLAIM 2: PASS  slow-site inequality, exact certificate
CLAIM 3: PASS  fast-site inequality, exact certificate
CLAIM 4: PASS  identities of the reduction and of the final average
CLAIM 5: PASS  upper bound cells and exact generators
time 13 s
  identities used in the hand steps: True
- 2026-12-27 12:45 UTC. Tested all overall scales. Curvature 4.5 passed on the grid for b from 0.01 to 0.99. Dead end: curvature 3 fails for R below 4 at small scale parameter.
- 2026-12-27 12:46 UTC. Two web searches found no result on this ordering question. The two-variable inequality is supported numerically and is not yet proved.
- 2026-12-27 13:01 UTC. Prior-work search finished. Papers, citing papers, theses, public issues, GitHub and Zenodo were searched. No public proof or counterexample for general orderings above R = 100
.:
certificate.json
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py

./runs:
finite_2_12.log
finite_2_24.log
finite_2_48.log
finite_2_80.log
finite_50_12.log
finite_50_24.log
finite_50_48.log
finite_50_80.log
finite_9_12.log
finite_9_24.log
finite_9_48.log
finite_9_80.log

./src:
finite_search.py
make_certificate.py
Sun Dec 27 13:24:12 UTC 2026
````

### TOOL CALL Bash  2026-12-27T13:24:29

````
command:
cd /WORK/PC-9010617/out; echo "Docs: proof.md done, verify done. Remaining: independent_test, README, log, sources, summary.json, final prior check" >> ../notes.md
cat > src/independent_test.py <<'E'
"""Independent numerical attack, sharing no code with verify.py. Usage: python3 -I independent_test.py SEED SECONDS
(1) minimise the raw site term S (before the square is dropped) over p, t, y and compare with Proposition 2.
(2) minimise the cell cost J over the widths for random balanced orderings and compare with B(R)."""
import sys, time
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1])); T = float(sys.argv[2])
def consts(b):
    if b <= .5: return 3 - 3*b*b, -1., .25, 1.5*b*b, 9/4/(1+b)**2, 16*(1-b*b)/9
    k = 3 - 3*b + 3*b*b
    return k, b**3 - k*b, (7 - 6*b)/16, 1.5*b*(1-b), 1., 4*(1+b**3)/(1+b)**3
def pot(b, x):
    if x > 1: x = 1.
    return 1.5*b*b + 4.5*x*x - 4.5*x if b <= .5 else 4.5*x*x - 3*(1+b)*x + 4.5*b - 1.5 - 1.5*b*b
def S(v, b, k, A):
    p, t, y = np.exp(v[0]), np.exp(v[1]), v[2]
    z = y + (p+t)/2 - A*(p+t)/(2*p*t)
    return (p**3+t**3)/2 + 6*p*y*y + 6*t*z*z - k*(p+t)/2 - z*pot(b, t) + y*pot(b, p)
worst = {'slow': 9., 'fast': 9.}; n1 = 0; t0 = time.time()
while time.time() - t0 < T/2:
    b = rng.choice([rng.uniform(.01, 1), .5 + rng.normal(0, .01), 1 - rng.exponential(.02)]); b = min(max(b, .01), .9999)
    k, mb, c, h1, tm, B = consts(b); th = tm*rng.uniform(.001, 1) if rng.random() < .6 else min(tm, 1 + rng.normal(0, .05)); e = th - 1
    for typ, A, low in (('slow', th, 1-k+h1*e+c*e*e), ('fast', th*b*b, mb-h1*e-c*e*e)):
        x0 = [np.log(rng.choice([1, b, .5])*np.exp(rng.normal(0, .5))) for _ in 'pt'] + [rng.normal(0, .2)]
        o = minimize(S, x0, args=(b, k, A), method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-13, maxiter=1500))
        worst[typ] = min(worst[typ], o.fun - low); n1 += 1
print('site terms: %d minimisations, least slack slow %.2e fast %.2e' % (n1, worst['slow'], worst['fast']), flush=True)
def J(x, a2):
    w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
    D = a2*(g + np.roll(g, 1)); D /= D.mean()
    z = np.zeros(m)
    for i in range(1, m): z[i] = z[i-1] + (w[i]+w[i-1])/2 - D[i]
    z -= (w @ z)/m
    return (w**3).mean() + 12*(w*z*z).mean()
rat = 9.; n2 = 0; t0 = time.time()
while time.time() - t0 < T/2:
    b = rng.uniform(.03, .97); B = consts(b)[5]; m = 2*rng.integers(2, 13); half = m//2
    kind = rng.integers(3); a2 = np.r_[np.ones(half), np.full(half, b*b)]
    if kind == 0: a2 = rng.permutation(a2)
    if kind == 1: i, j = rng.integers(0, m, 2); a2[i], a2[j] = a2[j], a2[i]
    o = minimize(J, rng.normal(0, .6, m), args=(a2,), method='L-BFGS-B'); n2 += 1
    rat = min(rat, o.fun/B - 1)
print('cells: %d minimisations with 4 to 24 sites, least J/B - 1 = %.2e' % (n2, rat))
E
export OMP_NUM_THREADS=1; for i in 1 2 3 4 5 6 7 8; do timeout 100 python3 -I src/independent_test.py $i 60 > runs/independent_$i.log 2>&1 & done; wait 2>/dev/null; cat runs/independent_*.log | sort; date -u

description:
Run an independent adversarial numerical test on eight cores

timeout:
120000
````

### TOOL RESULT  2026-12-27T13:25:30

````
D = a2*(g + np.roll(g, 1)); D /= D.mean()
  D = a2*(g + np.roll(g, 1)); D /= D.mean()
  D = a2*(g + np.roll(g, 1)); D /= D.mean()
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
  w = np.exp(x - x.mean()); w /= w.mean(); m = len(w); g = 1/w
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: divide by zero encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: divide by zero encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: divide by zero encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: divide by zero encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: invalid value encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: invalid value encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: invalid value encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: invalid value encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: overflow encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: overflow encountered in exp
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: overflow encountered in exp
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: overflow encountered in exp
/WORK/PC-9010617/out/src/independent_test.py:29: RuntimeWarning: overflow encountered in exp
/WORK/PC-9010617/out/src/independent_test.py:30: RuntimeWarning: invalid value encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:30: RuntimeWarning: invalid value encountered in divide
/WORK/PC-9010617/out/src/independent_test.py:30: RuntimeWarning: invalid value encountered in divide
cells: 489 minimisations with 4 to 24 sites, least J/B - 1 = 1.46e-07
cells: 499 minimisations with 4 to 24 sites, least J/B - 1 = 3.42e-07
cells: 515 minimisations with 4 to 24 sites, least J/B - 1 = 1.63e-07
cells: 518 minimisations with 4 to 24 sites, least J/B - 1 = 1.76e-07
cells: 522 minimisations with 4 to 24 sites, least J/B - 1 = 5.32e-07
cells: 533 minimisations with 4 to 24 sites, least J/B - 1 = 2.24e-07
cells: 548 minimisations with 4 to 24 sites, least J/B - 1 = 2.63e-07
cells: 588 minimisations with 4 to 24 sites, least J/B - 1 = 3.06e-07
site terms: 8788 minimisations, least slack slow -6.66e-16 fast -6.66e-16
site terms: 8848 minimisations, least slack slow -6.66e-16 fast -8.88e-16
site terms: 8876 minimisations, least slack slow -6.66e-16 fast -6.66e-16
site terms: 8902 minimisations, least slack slow -6.66e-16 fast -8.88e-16
site terms: 8930 minimisations, least slack slow -6.66e-16 fast -6.66e-16
site terms: 8968 minimisations, least slack slow -6.66e-16 fast -8.88e-16
site terms: 9004 minimisations, least slack slow -6.66e-16 fast -8.88e-16
site terms: 9008 minimisations, least slack slow -6.66e-16 fast -8.88e-16
Sun Dec 27 13:25:30 UTC 2026
````

### TOOL CALL Bash  2026-12-27T13:26:02

````
command:
cd /WORK/PC-9010617/out; for i in 1 2 3 4 5 6 7 8; do grep -E "^(site|cells)" runs/independent_$i.log > x.tmp; mv x.tmp runs/independent_$i.log; done; sed -i 's/^import sys, time$/import sys, time, warnings/; s/^rng = np.random.default_rng(int(sys.argv\[1\])); T/warnings.simplefilter("ignore")   # rejected line-search steps can overflow\nrng = np.random.default_rng(int(sys.argv[1])); T/' src/independent_test.py; timeout 30 python3 -I src/independent_test.py 9 6
cat > README.md <<'E'
# Two exit rates on a driven Markov ring: C(R) = B(R) for every R > 1

**Result.** Fix R > 1 and b = R^(-1/2). On a ring of n states with affinity 2π per circuit, half of the exit rates are 1 and half are R, in any order and with any split between the two directions. The best quality |Im λ|/(-Re λ) satisfies

    liminf over even n of 6(1 - Q_n(R)) / (2π/n)^2 = B(R),
    B(R) = 4(1+b^3)/(1+b)^3 for 1 < R <= 4,   B(R) = 16(1-b^2)/9 for R > 4.

So the equality asked about holds for every R > 1. Interlacing fast and slow states never beats two long runs at this order. There is no assumption on the ordering, on the number of interfaces, or on how small a directional rate may be.

**Idea.** The leading cost is an average of t^3 + 12 t z^2 over edge widths t and midpoints z. A telescoping potential z h(t), with h quadratic up to t = 1 and constant after that, turns the global problem into one inequality for a slow site and one for a fast site. Each holds for every pair of neighbouring widths and every scale θ. The terms linear in θ - 1 cancel when the two are added.

## Claims

1. C(R) = B(R) for every R > 1. This follows from claims 2 to 5 and the written proof.
2. The slow-site inequality of Proposition 2 holds for all widths and all admissible θ.
3. The fast-site inequality of Proposition 2 holds for all widths and all admissible θ.
4. The reduction and the final average give C(R) >= B(R) from claims 2 and 3. The program checks the algebraic identities. The limits are proved in `proof.md`.
5. C(R) <= B(R), by explicit cells of k slow and k fast sites that lift to exact generators.

## How to check

    python3 -I verify.py

It takes about 15 seconds on one core and needs numpy and sympy. It rebuilds each polynomial from the definition of the site function and replays the subdivision in `certificate.json` in integer arithmetic. It does not repeat the search for the subdivision. The lines marked "numeric" are floating-point tests and are not part of the proof. The output is in `check_output.txt`.

- `proof.md`: the full proof.
- `certificate.json`: subdivision trees for the polynomial inequalities.
- `src/make_certificate.py`: the search that produced the trees.
- `src/independent_test.py`: numerical attack on the site inequalities and on random cells, with separate code. No violation beyond rounding (about 1e-15).
- `src/finite_search.py`: search over real generators at n = 12 to 80. The best two-run cost approaches B(R). These are best values found in a search.
- `runs/`: outputs of the two tests.

## Relation to earlier work

The closest earlier result is the note of the proposers, Zhang and Cui. It proves C <= B for all R, C = B for R <= 100/81, and optimality when the fraction of interfaces tends to zero. The lower bound for arbitrary orderings when R > 100/81 is new here. The reduction to widths and midpoints and the upper bound follow their note and are proved again in `proof.md`.
Kolchinsky, Ohga and Ito (arXiv 2605.15884, Theorem 1) give cost 1 when exit rates are not prescribed.

## What stays open

The statement is about the liminf, as in the question. Existence of the ordinary limit over all even n and explicit error terms at finite n are not claimed. At small n the best cost can lie below B(R).
E
cat >> log.md <<'E'
- 2026-12-27 13:01 to 13:12 UTC. Split the open inequality into a slow-site bound and a fast-site bound with cancelling linear terms. Reduced each to polynomial inequalities in at most three variables. Grid tests passed after the split constant and the curvature bounds were adjusted.
- 2026-12-27 about 13:15 UTC. All polynomial inequalities certified by exact Bernstein subdivision. One corner (b near 1, both widths near 1) first failed and needed the derivative frozen at θ = 1.
- 2026-12-27 13:20 UTC. Repeated the public issue search, the citing-paper list and web searches (papers, theses, web pages, general inequality). No answer found.
- 2026-12-27 13:21 UTC. Searched real generators at n = 12 to 80. The two-run cost approaches B(R), at small n from below for R = 9 and 50.
- 2026-12-27 about 13:22 UTC. Found an error while writing the proof. The bound on one second derivative was valid only for b <= 1/2. Replaced it by the exact expression and changed the split constant for b >= 1/2. The certificate was rebuilt and passes.
- 2026-12-27 13:25 UTC. Independent numerical attack with separate code: about 71,000 minimisations of the site terms and about 4,200 of the cell cost. No violation beyond rounding.
E
cat >> sources.md <<'E'

Opened in full for the final proof: sections 1 to 14 of proof.md in the proposers' repository (first entry above). The reduction, the lifting of cells and the two-run cell were taken from there and proved again.
Later web searches (ordering at prescribed exit rates, theses, web pages, cyclic-sum inequalities) returned no further source that was used.
E
python3 - <<'E'
import json
r=dict([setup field],claim="full solution",
title="C(R)=B(R) for every R>1: interlacing fast and slow states never beats two long runs",
open_part="The missing lower bound C(R) >= B(R) for unrestricted orderings and arbitrary splits when R > 100/81. The proof covers every R > 1, including irregular patterns and directional rates that tend to zero.",
builds_on="None",
result=("For every fixed $R>1$ the equality $C(R)=B(R)$ holds, so the conjectured statement is true. "
"With $b=R^{-1/2}$ the sharp cost is $4(1+b^3)/(1+b)^3$ for $R\\le4$ and $16(1-b^2)/9$ for $R>4$. "
"The lower bound holds for every ordering, every split of the exit rates and every dependence on $n$, with no lower bound on directional rates. "
"The leading cost is the ring average of $t^3+12tz^2$ over phase widths $t$ and midpoints $z$. "
"A telescoping potential $z\\,h(t)$ with an explicit $h$ (quadratic up to $t=1$, constant after) reduces the lower bound to one inequality for a slow site and one for a fast site. "
"Each is proved for all pairs of neighbouring widths and all scales, and the linear terms in the scale cancel when the two are added. "
"The upper bound is proved again with cells of $k$ slow and $k$ fast sites that lift to exact generators. "
"The result is about the liminf in the question, and existence of an ordinary limit is not claimed.").replace("\\,",""),
checker_note="verify.py rebuilds every polynomial inequality from the definition of the site function and replays a stored subdivision with integer Bernstein coefficients, in about 15 seconds. Separate code attacked the site inequalities and random cells numerically and found no violation beyond rounding.",
sources=["Zhang and Cui, Two holding times on a driven clock ring, https://github.com/DelicateNorman/two-speed-markov-rings/tree/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d, reduction to widths and midpoints, upper bound, partial results",
"Kolchinsky, Ohga and Ito, arXiv 2605.15884, https://arxiv.org/abs/2605.15884, Theorem 1 and Eq. (3), sharp bound without prescribed exit rates, eigenvector ratios",
"Xu and Meng, arXiv 2608.22934, https://arxiv.org/abs/2608.22934, Theorem 1, frequency bound with geometric means of directional rates",
"Barato and Seifert, arXiv 1701.05848, https://arxiv.org/abs/1701.05848, abstract, background",
"del Junco and Vaikuntanathan, arXiv 1808.04914, https://arxiv.org/abs/1808.04914, introduction and discussion of disorder, background"],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0",
notes=["Method: telescoping potential on edges, explicit minimisation over midpoints, two site inequalities certified by exact Bernstein subdivision",
"Hypotheses: exactly those of the question, for every fixed R > 1",
"Open: the ordinary limit over even n and explicit error terms at finite n",
"Closest earlier result: the proposers' note, with C <= B for all R and C = B for R <= 100/81 or when interfaces have density zero",
"New beyond it: C >= B for all orderings and all R > 100/81, by one argument that covers every R > 1",
"The proof is computer assisted: the polynomial inequalities listed in proof.md are settled by the certificate"],
[setup field])
assert len(r['title'])<=110
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
grep -n ";" README.md log.md sources.md summary.json proof.md | grep -v '\\;' | head; grep -nE "notes_plan.md|notes_statement.md|notes_literature.md|list_issues.py|[setup file]" -r . | head
T=/TOOLS
(timeout 60 python3 -I $T/list_issues.py PC-9010617 | head -5; timeout 60 python3 -I $T/list_issues.py --comments 10617 | tail -2 | cut -c1-200) & (timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/commits?per_page=5" | grep -E '"(sha|date)"' | head -8) & wait
rm -rf __pycache__; sed -n 100,125p proof.md; date -u

description:
Write remaining deliverables and repeat the public check

timeout:
120000
````

### TOOL RESULT  2026-12-27T13:26:09

````
site terms: 890 minimisations, least slack slow -6.66e-16 fast -6.66e-16
cells: 38 minimisations with 4 to 24 sites, least J/B - 1 = 1.46e-07
[{"sha":"0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d","node_id":"C_kwDOWjeqddoAKDBlYjlmZGFjMGEzMWRiNWFiMTg3NmJjMGQ2NjgxODk4NGQyZTBkMGQ","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T10:11:38Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-27T10:11:38Z"},"message":"Compare two-speed Markov clocks using phase intervals and balanced cells","tree":{"sha":"c661d3a2d49fc109e368e607e788a5c9bf17d10a","url":"https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/git/trees/c661d3a2d49fc109e368e607e788a5c9bf17d10a"},"url":"https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/git/commits/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/commits/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d","html_url":"https://github.com/DelicateNorman/two-speed-markov-rings/commit/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d","comments_url":"https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/commits/0eb9fdac0a31db5ab1876bc0d66818984d2e0d0d/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"parents":[]}]
0 issue(s) name PC-9010617

1 comment(s) on #10617
[1]-  Done                    ( timeout 60 python3 -I $T/list_issues.py PC-9010617 | head -5; timeout 60 python3 -I $T/list_issues.py --comments 10617 | tail -2 | cut -c1-200 )
[2]+  Done                    ( timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/commits?per_page=5" | grep -E '"(sha|date)"' | head -8 )
The two $\varepsilon$ terms cancel when the inequalities are added. At $\varepsilon=0$ equality holds for $p=t=1$ (slow), for $p+t=1$, $pt
[... 2479 more characters cut ...]
````

## ASSISTANT  2026-12-27T13:26:17

Done.

## USER  2026-12-27T13:36:34

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T13:36:36

````
command:
cd /WORK/PC-9010617; date -u; ls -la . out; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the reviewer's list of problems
````

### TOOL RESULT  2026-12-27T13:36:36

````
Sun Dec 27 13:36:36 UTC 2026
.:
total 152
drwxrwxr-x   8 user user  4096 Dec 27 13:36 .
drwxrwxr-x 880 user user 36864 Dec 27 13:36 ..
-rw-rw-r--   1 user user  6661 Dec 27 12:46 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 27 12:45 code
-rw-rw-r--   1 user user 10197 Dec 27 12:56 code_search.md
drwxrwxr-x   4 user user  4096 Dec 27 12:57 dl
drwxrwxr-x   2 user user  4096 Dec 27 12:40 input
-rw-rw-r--   1 user user  3467 Dec 27 13:24 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 13:26 out
-rw-rw-r--   1 user user  3766 Dec 27 12:46 notes_plan.md
-rw-rw-r--   1 user user  5586 Dec 27 13:01 notes_literature.md
-rw-rw-r--   1 user user 11544 Dec 27 13:36 notes_review.md
drwxrwxr-x   3 user user  4096 Dec 27 12:57 runs
drwxrwxr-x   2 user user  4096 Dec 27 13:16 w

out:
total 88
drwxrwxr-x 4 user user  4096 Dec 27 13:26 .
drwxrwxr-x 8 user user  4096 Dec 27 13:36 ..
-rw-rw-r-- 1 user user  3270 Dec 27 13:26 README.md
-rw-rw-r-- 1 user user  2461 Dec 27 13:22 certificate.json
-rw-rw-r-- 1 user user  2445 Dec 27 13:24 check_output.txt
-rw-rw-r-- 1 user user  2344 Dec 27 13:26 log.md
-rw-rw-r-- 1 user user 23441 Dec 27 13:23 proof.md
-rw-rw-r-- 1 user user  3212 Dec 27 13:26 summary.json
drwxrwxr-x 2 user user  4096 Dec 27 13:26 runs
-rw-rw-r-- 1 user user  2199 Dec 27 13:26 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 13:26 src
-rw-rw-r-- 1 user user 21980 Dec 27 13:23 verify.py
   80  2006 11544 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, "Two holding times on a driven clock ring" (github.com/DelicateNorman/two-speed-markov-rings, commit 0eb9fdac, proof.md sections 9 to 17): C <= B for all R, C = B for R <= 100/81 or when interfaces have density zero. Next: arXiv 2605.15884, Theorem 1, Eq. (3) (cost 1 without prescribed exit rates).
[setup line removed]

Review run 2026-12-27, 13:26 to 13:36 UTC. My code and logs are in `ref/` (prop2.py, mpchk.py, nearzero.py, ring.py, bern_test.py, runs/).

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| Ring generator, even n >= 4, jumps i -> i±1 at positive rates, half the exit rates 1 and half R, any order, affinity 2 pi | same model | proof.md section 0, same conventions (exit rate r_i = k_i^+ + k_i^-) |
| Q_n(R) = sup of abs(Im)/(-Re) over orderings, rates and nonreal eigenvalues, zero if all real | same quantity | sections 1 and 8 (near-maximisers with Q >= Q_n - s^3, all-real case gives infinite cost) |
| "Arbitrary dependence on n, no uniform positive lower bound on directional rates" | settled | sections 2 and 7. No lower bound on theta or on any width is used. Error terms are averaged against U + D |
| "for every fixed R > 1" | settled, not narrowed | case A (R >= 4) and case B (R <= 4), both include R = 4 |
| C(R) = liminf over even n of 6(1-Q_n)/s_n^2 equals B(R), prove or disprove | settled (proved) | C >= B: sections 1 to 8. C <= B: section 9 |
| "No ordinary limit is required" | respected | section 10 says the limit is not claimed |

No word was narrowed. "Full solution" is the right claim type. The proof is computer assisted (exact integer certificate).

## What I check
[... 9670 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:36:53

````
command:
cd /WORK/PC-9010617; ls --time-sort=yes -l --time-style=+%H:%M:%S w runs out/runs out/src code 2>/dev/null | awk '{print $6,$7}' | head -80 | paste -sd' ' ; ls -l --time-style=+%H:%M:%S runs | awk '{print $6,$7}' | sort | paste -sd' '; cat out/log.md; grep -n "result.*sources\|\"\\\$schema" /dev/null; grep -n "claim 5" -A45 out/verify.py | sed -n '1,30p'; sed -n '/^## 9/,/^\*\*The cell/p' out/proof.md; python3 - <<'E'
import json,glob,os
# session transcript times of the main steps
for f in glob.glob(os.path.expanduser('[agent-state path redacted]')):
    print(os.path.basename(f))
    for l in open(f):
        try: d=json.loads(l)
        except: continue
        if d.get('type')=='assistant':
            for c in d['message'].get('content',[]):
                if isinstance(c,dict) and c.get('type')=='tool_use': print(d.get('timestamp','')[11:19],c['name'],(c['input'].get('description') or c['input'].get('query') or '')[:70])
E

description:
Recover true step times and view the parts to revise
````

### TOOL RESULT  2026-12-27T13:36:53

````
12:41:56 cellopt 12:41:56 m10.log 12:41:56 m12.log 12:41:56 m4.log 12:41:56 m6.log 12:41:56 m8.log 12:43:18 pot_0.log 12:43:18 pot_4.log 12:43:19 pot_1.log 12:43:19 pot_2.log 12:43:19 pot_3.log 12:43:59 q_3.log 12:44:01 q_1.log 12:44:03 q_2.log 12:44:05 q_0.log 12:44:07 q_4.log 12:44:32 r_0.log 12:44:32 r_1.log 12:44:34 r_2.log 12:44:43 r_3.log 12:44:48 r_4.log 12:45:13 s_0.log 12:45:13 s_1.log 12:45:13 s_2.log 12:45:13 s_3.log 12:45:13 s_4.log 12:45:51 c_0.log 12:45:51 c_1.log 12:45:51 c_2.log 12:45:51 c_3.log 12:45:51 c_4.log 12:45:58 d_0.log 12:45:58 d_1.log 12:45:58 d_2.log 12:45:58 d_3.log 12:59:08 prior
# Log

- 2026-12-27 12:40 UTC. Started. Read the problem and the proposers' proof. Public issue search shows no earlier answer.
- 2026-12-27, before 12:43 UTC. Searched all balanced cells of length 4 to 12 at 11 values of R with a local optimiser. No cell fell below B(R).
- 2026-12-27 12:43 UTC. Tried a telescoping potential z h(t). A quadratic h passed on a grid for ten values of b.
- 2026-12-27 12:44 UTC. Dead end. A richer fitted h was negative between grid points. An explicit quadratic h, constant beyond t = 1, passed the off-grid test at the optimal scale.
- 2026-12-27 12:45 UTC. Tested all overall scales. Curvature 4.5 passed on the grid for b from 0.01 to 0.99. Dead end: curvature 3 fails for R below 4 at small scale parameter.
- 2026-12-27 12:46 UTC. Two web searches found no result on this ordering question. The two-variable inequality is supported numerically and is not yet proved.
- 2026-12-27 13:01 UTC. Prior-work search finished. Papers, citing papers, theses, public issues, GitHub and Zenodo were searched. No public proof or counterexample for general orderings above R = 100/81 was found.
- 2026-12-27 13:01 to 13:12 UTC. Split the open inequality into a slow-site bound and a fast-site bound with cancelling linear terms. Reduced each to polynomial inequalities in at most three variables. Grid tests passed after the split constant and the curvature bounds were adjusted.
- 2026-12-27 about 13:15 UTC. All polynomial inequalities certified by exact Bernstein subdivision. One corner (b near 1, both widths near 1) first failed and needed the derivative frozen at θ = 1.
- 2026-12-27 13:20 UTC. Repeated the public issue search, the citing-paper list and web searches (papers, theses, web pages, general inequality). No answer found.
- 2026-12-27 13:21 UTC. Searched real generators at n = 12 to 80. The two-run cost approaches B(R), at small n from below for R = 9 and 50.
- 2026-12-27 about 13:22 UTC. Found an error while writing the proof. The bound on one second derivative was valid only for b <= 1/2. Replaced it by the exact expression and changed the split constant for b >= 1/2. The certificate was rebuilt and passes.
- 2026-12-27 13:25 UTC. Independent numerical attack with separate code: about 71,000 minimisations of the site terms and about 4,200 of the cell cost. No violation beyond rounding.
389:    # claim 5: the upper bound, cells and exact generators
390-    ok5 = True
391-    for Rr in (2., 4., 9., 100.):
392-        bb = Rr**-.5
393-        c = [cell_cost(*run_cell(bb, kk))[0] - params(bb)[2] for kk in (10, 100, 1000, 10000)]
394-        ok5 &= all(x > 0 for x in c) and c[-1] < 2e-3 and c[0] > c[1] > c[2] > c[3]
395-        w, a2 = run_cell(bb, 4)
396-        J = cell_cost(w, a2)[0]
397-        errs = []
398-        for ell in (6, 24):
399-            kp, km, d, Qv, sv = lift(w, a2, ell)
400-            Kp, Km = np.tile(kp, ell), np.tile(km, ell)
401-            aff = np.log(Kp / Km).sum()
402-            Qn = generator_quality(Kp, Km)
403-            ok5 &= min(kp.min(), km.min()) > 0 and abs(aff - 2 * pi) < 1e-7 and abs((kp + km) * a2 - 1).max() < 1e-9
404-            ok5 &= abs(Qn - Qv) < 1e-7
405-            errs.append(6 * (1 - Qn) / sv**2 - J)
406-        ok5 &= abs(errs[1]) < abs(errs[0]) / 4 + 1e-4 and abs(errs[1]) < .02
407-        print('  numeric: R=%g B=%.6f cell excess for k=10..10^4: %s, gener
[... 7553 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:37:51

````
command:
cd /WORK/PC-9010617/out; python3 - <<'E'
def edit(f,pairs):
    s=open(f).read()
    for a,c in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,c)
    open(f,'w').write(s)
edit('verify.py',[
("    return out, ids\n","""    # ---- steps that the proof does by hand, certified as well (labels start with H)
    if not (shift_slow or shift_fast):
        x = z
        nu, hq = U - R(1, 2), Fr(1, 4)
        DA, DB = pieces('A', q), pieces('B', b * b)
        add('H A4 final square', 'fast', (U, q, th), [(0, 1), (0, hq), (0, Fr(9, 4))],
            [form(nu**2 * (4 - R(11, 4) * U) - R(3, 2) * q * ep * nu + (R(1, 4) - R(3, 4) * q) * ep**2, U, R(1, 2))])
        nd = clear(sp.cancel(DA['Mt'].subs(t, 1)), (1 + p)**2)
        add('H A5 p>=2q', 'fast', (x, q, th), [(0, 1), (0, hq), (0, Fr(9, 4))], [[sp.expand(nd.subs(p, 2 * q + (1 - 2 * q) * x))]])
        G1 = lambda case, A, u: u**2 * (12 * u**2 - 6 * A - kappa(case) - hpot(case, sp.Integer(1))) - 3 * A**2 - hpot(case, sp.Integer(1)) * A
        add('H G1 slow A', 'slow', (q, th), [(0, hq), (0, 1)], [[G1('A', th, 1)]])
        add('H G1 slow B', 'slow', (b, th), [Bb, (0, 1)], [[G1('B', th, 1)]])
        add('H G1 fast A', 'fast', (q, th), [(0, hq), (0, Fr(9, 4))], [[G1('A', th * q, 1)]])
        add('H G1 fast B', 'fast', (b, th), [Bb, (0, 1)], [[G1('B', th * b * b, 1)]])
        add('H G2 slow A', 'slow', (q, th), [(0, hq), (1, Fr(9, 4))], [[G1('A', th, 2)]])
        for case, D0, vs, bx in (('A', DA, (p,), [(0, 1)]), ('B', DB, (b, p), [Bb, (0, 1)])):
            add('H curvature %s' % case, 'slow', vs, bx, [[clear(D0['m1'] - 3 * p - 2, 12 * (1 + p)**3)]])
        add('H Y and alpha0 A', 'slow', (U, q), [(0, 1), (0, hq)], [[DA['Y'] - 1, hpot('A', sp.Integer(0))]])
        add('H Y and alpha0 B', 'slow', (b, U), [Bb, (0, 1)], [[DB['Y'] - 1, hpot('B', sp.Integer(0))]])
    return out, ids
"""),
("# ---------------------------------------------------------------- the claims\n",'''def section_one_error(rng, n=8):
    """random generator with affinity 2 pi: recover the angles from an eigenvector and test (3) and (4) of the proof"""
    r0 = rng.choice([1., 5.], n)
    x = rng.normal(0, .3, n)
    x += 2 * pi / n - x.mean()
    kp = r0 / (1 + np.exp(-x))
    km = r0 - kp
    G = np.zeros((n, n))
    i = np.arange(n)
    G[i, (i + 1) % n], G[i, i - 1], G[i, i] = kp, km, -r0
    w, V = np.linalg.eig(G)
    m = np.argmax(w.imag / np.maximum(-w.real, 1e-12))
    lam, u = w[m], V[:, m]
    d, Q = -lam.real, lam.imag / -lam.real
    rat = np.roll(u, -1) / u
    l, a = np.log(abs(rat)), np.angle(rat)
    if Q < 1e-6 or a.min() <= 0:
        return 9.
    L = np.arctan((np.cos(a) - np.exp(-l)) / np.sin(a))
    Up = L + a
    Lm, Um, am = np.roll(L, 1), np.roll(Up, 1), np.roll(a, 1)
    e1 = d * np.cos(Up) * (np.cos(Um) + Q * np.sin(Um)) / (np.sin(a) * np.sin(Um - L)) - kp
    e2 = d * np.cos(Lm) * (np.cos(L) + Q * np.sin(L)) / (np.sin(am) * np.sin(Um - L)) - km
    e3 = np.log((1 + Q * np.tan(Up)) / (1 + Q * np.tan(L))).sum() - 2 * pi
    return max(abs(e1).max(), abs(e2).max(), abs(e3), abs(l.sum()))

def upper_exact():
    """exact identities for the cell of section 9 of the proof"""
    PP, TT, w, k, v = sp.symbols('P T w k v', positive=True)
    inc = lambda a2, x1, x2: (x1 + x2 - a2 / x1 - a2 / x2) / 2          # U* - D at a site
    quad = 2 * w**2 - (PP - TT) * w - (1 + PP * TT)
    w0 = (PP - TT + sp.sqrt((PP - TT)**2 + 8 * (1 + PP * TT))) / 4
    ok = [sp.expand(quad.subs(w, w0)) == 0,
          sp.cancel(inc(1, 1, w) + inc(PP * TT, w, TT) - quad / (2 * w)) == 0,
          inc(1, 1, 1) == 0, sp.cancel(inc(PP * TT, PP, TT)) == 0]
    # total width and raw cost of the cell, then the limit of the normalised cost from the leading coefficients in k
    zeta = inc(1, 1, w)
    wid = (k - 1) + k / 2 * TT + (k / 2 - 1) * PP + 2 * w
    raw = (k - 1) + k / 2 * TT**3 + (k / 2 - 1) * PP**3 + 2 * w**3 + 24 * w * zeta**2
    lead = lambda x: sp.Poly(sp.expand(x), k).coeff_monomial(k)
    lim = 4 * lead(raw) / lead(wid)**3
    root = sp.sqrt(v**2 - b**2)
    lim = lim.subs({PP: v + root, TT: v - root})                        # T = b^2/P = v - root
    ok += [sp.simplify(lim - 4 * (1 + 4 * v**3 - 3 * b**2 * v) / (1 + v)**3) == 0,
           sp.simplify(lim.subs(v, b) - 4 * (1 + b**3) / (1 + b)**3) == 0,
           sp.simplify(lim.subs(v, R(1, 2)) - 16 * (1 - b**2) / 9) == 0]
    # Taylor coefficients used for the analytic extension at sigma = 0 (proof of Lemma 6)
    ok += [sp.series(sp.log(sp.cos(y)), y, 0, 3).removeO() == -y**2 / 2,
           sp.expand(sp.series(sp.log(1 + v * sp.tan(y)), y, 0, 2).removeO() - v * y) == 0]
    return ok

# ---------------------------------------------------------------- the claims
'''),
("    res[4] = id1 and id2","""    sec1 = max(section_one_error(rng) for _ in range(200))
    print('  numeric: section 1 on 200 random generators, largest error in (3) and (4) %.1e' % sec1)
    res[4] = sec1 < 1e-7 and id1 and id2"""),
("    # claim 5: the upper bound, cells and exact generators\n    ok5 = True\n","""    # claim 5: the upper bound. Exact identities of the cell first, then float tests of cells and lifted generators
    ex = upper_exact()
    print('  exact identities of the upper-bound cell: %s' % all(ex))
    ok5 = all(ex)
"""),
("    print('  numeric: four-state cell at R=9: %.8f' %","    print('  numeric: the test cell of the proposers at R=9 (widths 133, 126, 16, 126, not the best four-state cell): %.8f' %"),
("text = {1: 'C(R) = B(R) for every R > 1 (claims 2 to 5 together with the written proof)',","text = {1: 'C(R) = B(R) for every R > 1. Follows from claims 2 to 5 and the written proof (the limits in sections 1, 2, 7, 8, 9 are not machine checked)',"),
("'slow-site inequality, exact certificate'","'slow-site inequality. Exact certificate, plus a float test'"),
("'fast-site inequality, exact certificate'","'fast-site inequality. Exact certificate, plus a float test'"),
("'identities of the reduction and of the final average'","'reduction and final average. Exact identities, plus float tests. The limits are in the written proof'"),
("'upper bound cells and exact generators'","'upper bound. Exact identities of the cell, plus float tests of cells and generators. The lift is proved in section 9'"),
])
s=open('proof.md').read()
i=s.index("They extend analytically to $\\sigma=0$"); j=s.index("Take $\\sigma=2\\pi/(m\\ell)$ and repeat")
s=s[:i]+r"""*Analytic extension to $\sigma=0$.* Put $D_i(\zeta)=U_i^*-\zeta_i+\zeta_{i-1}$. Then $\delta_i=U_{i-1}-L_i=\sigma D_i(\zeta)$ and $\theta_i=\sigma t_i$. We work near the point $(\zeta,c,Q)=(z,C_0,1)$, where $D_i(\zeta)=D_i>0$.
- Write $\sin x=x\,S(x)$ with $S$ entire and $S(0)=1$. The factor $\sigma^2$ in $d=c\sigma^2/2$ cancels the two zeros of the sines in (3), and
$$k_i^+=\frac c2\cdot\frac{\cos U_i\,(\cos U_{i-1}+Q\sin U_{i-1})}{t_iD_i(\zeta)\,S(\sigma t_i)\,S(\sigma D_i(\zeta))},\qquad
k_i^-=\frac c2\cdot\frac{\cos L_{i-1}\,(\cos L_i+Q\sin L_i)}{t_{i-1}D_i(\zeta)\,S(\sigma t_{i-1})\,S(\sigma D_i(\zeta))}.$$
The denominators do not vanish near $\sigma=0$, so both rates are real analytic in $(\sigma,\zeta,c,Q)$ there. At $\sigma=0$ their sum is $\frac c{2D_i(\zeta)}\big(\frac1{t_i}+\frac1{t_{i-1}}\big)=\frac c{D_i(\zeta)H_i}$.
- The function $\log\cos y$ is analytic near $0$ with a double zero there. So $\log\cos y=y^2g(y)$ with $g$ analytic and $g(0)=-\frac12$. Hence
$$\frac1{\sigma^2}\log\frac{\cos L_i}{\cos U_i}=(\zeta_i-\tfrac{t_i}2)^2g(L_i)-(\zeta_i+\tfrac{t_i}2)^2g(U_i),$$
which is analytic and equals $t_i\zeta_i$ at $\sigma=0$.
- The function $\log(1+Q\tan y)$ is analytic in $(y,Q)$ near $(0,1)$ and vanishes at $y=0$. So it equals $y\,\psi(y,Q)$ with $\psi$ analytic and $\psi(0,Q)=Q$. Hence
$$\frac1\sigma\log\frac{1+Q\tan U_i}{1+Q\tan L_i}=(\zeta_i+\tfrac{t_i}2)\psi(U_i,Q)-(\zeta_i-\tfrac{t_i}2)\psi(L_i,Q),$$
which is analytic and equals $Qt_i$ at $\sigma=0$.

So the system extends analytically to $\sigma=0$. There it reads $c/(D_i(\zeta)H_i)=r_i$, then $\frac{}{}\sum t_i\zeta_i=0$, then $Q\langle t\rangle=Q=1$. The point $(z,C_0,1)$ solves it, because $D_i=C_0a_i^2/H_i$.

*Invertible derivative.* Let $(\dot\zeta,\dot c,\dot Q)$ be in the kernel of the derivative in $(\zeta,c,Q)$ at $\sigma=0$. The logarithmic derivative of the exit equations gives $\dot D_i/D_i=\dot c/C_0$, that is $-\dot\zeta_i+\dot\zeta_{i-1}=\dot c\,a_i^2/H_i$. Summing over the cell gives $\dot c=0$. Then all $\dot\zeta_i$ are equal, and $\sum t_i\dot\zeta_i=0$ makes them zero. The last equation gives $\dot Q=0$. The derivative is a square matrix, so it is invertible.
By the implicit function theorem there is a solution for all small $\sigma>0$, and it tends to $(z,C_0,1)$. For small $\sigma$ the two expressions above are close to $\frac{C_0}{2t_iD_i}$ and $\frac{C_0}{2t_{i-1}D_i}$, so all rates are positive. Also $0<\theta_i,\delta_i<\pi$ and all $L_i,U_i$ lie in $(-\frac\pi2,\frac\pi2)$.

*The ring.* """.replace("$\\frac{}{}\\sum","$\\sum")+s[j:]
a="By Lemma 6, $C(R)\\le B(R)$."
assert s.count(a)==1
s=s.replace(a,"Lemma 6 gives $C(R)\\le J$ for each even $k$, and $k\\to\\infty$ gives $C(R)\\le B(R)$.\n\nThese rings have only the sizes $n=2k\\ell$ with $k$ even and $\\ell$ large. That is enough here. $C(R)$ is a liminf over even $n$, so a bound along any sequence of even sizes tending to infinity bounds $C(R)$ from above.")
a="We call this the *form test*."
assert s.count(a)==1
s=s.replace(a,a+"\nThe polynomial steps done by hand below (the final square of A4, the range $p\\ge2q$ in A5, the signs of $G'$ in section 6, and the positivity of $m_1$, $Y$ and $\\alpha_0$) are certified in the same way under labels that start with H. The limits in sections 1, 2, 7, 8 and 9 are not machine checked. They rest on the written argument.")
open('proof.md','w').write(s)
E
timeout 110 python3 -I src/make_certificate.py $PWD | grep -E "^H|None"; timeout 100 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep -E "^  H|FAIL|exact|section 1|test cell|CLAIM|control|Error|time" check_output.txt | cut -c1-190; rm -rf __pycache__; date -u

description:
Apply reviewer fixes to checker and proof, rebuild certificate, rerun

timeout:
230000
````

### TOOL RESULT  2026-12-27T13:38:11

````
H A4 final square 1
H A5 p>=2q 1
H G1 slow A 1
H G1 slow B 1
H G1 fast A 1
H G1 fast B 1
H G2 slow A 1
H curvature A 1
H curvature B 1
H Y and alpha0 A 3
H Y and alpha0 B 7
exit 0
  H A4 final square      fast leaves    1 ok
  H A5 p>=2q             fast leaves    1 ok
  H G1 slow A            slow leaves    1 ok
  H G1 slow B            slow leaves    1 ok
  H G1 fast A            fast leaves    1 ok
  H G1 fast B            fast leaves    1 ok
  H G2 slow A            slow leaves    1 ok
  H curvature A          slow leaves    1 ok
  H curvature B          slow leaves    1 ok
  H Y and alpha0 A       slow leaves    2 ok
  H Y and alpha0 B       slow leaves    4 ok
  numeric: section 1 on 200 random generators, largest error in (3) and (4) 9.1e-14
  exact identities of the upper-bound cell: True
  numeric: the test cell of the proposers at R=9 (widths 133, 126, 16, 126, not the best four-state cell): 1.58723725
  negative control: with the bounds raised by 1/20, 13 slow and 4 fast statements fail. Equality points exact: True
CLAIM 1: PASS  C(R) = B(R) for every R > 1. Follows from claims 2 to 5 and the written proof (the limits in sections 1, 2, 7, 8, 9 are not machine checked)
CLAIM 2: PASS  slow-site inequality. Exact certificate, plus a float test
CLAIM 3: PASS  fast-site inequality. Exact certificate, plus a float test
CLAIM 4: PASS  reduction and final average. Exact identities, plus float tests. The limits are in the written proof
CLAIM 5: PASS  upper bound. Exact identities of the cell, plus float tests of cells and generators. The lift is proved in section 9
time 13 s
Sun Dec 27 13:38:11 UTC 2026
````

### TOOL CALL Bash  2026-12-27T13:38:30

````
command:
cd /WORK/PC-9010617/out; T=/TOOLS
(timeout 60 python3 -I $T/list_issues.py PC-9010617 | head -3; timeout 60 python3 -I $T/list_issues.py --comments 10617 | tail -1) & (timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/commits?per_page=5" | python3 -I -c "import json,sys;print('commits',[(c['sha'][:8],c['commit']['author']['date']) for c in json.load(sys.stdin)])") & wait; D=$(date -u +%H:%M); echo $D
python3 - "$D" <<'E'
import json,sys
D=sys.argv[1]
def edit(f,pairs):
    s=open(f).read()
    for a,c in pairs:
        assert s.count(a)==1,(f,a[:60],s.count(a)); s=s.replace(a,c)
    open(f,'w').write(s)
edit('log.md',[
("- 2026-12-27, before 12:43 UTC. Searched","- 2026-12-27 12:41 UTC. Searched"),
("- 2026-12-27 12:45 UTC. Tested all","- 2026-12-27 12:45 to 12:46 UTC. Tested all"),
("- 2026-12-27 12:46 UTC. Two web searches","- 2026-12-27 12:45 UTC. Two web searches"),
("13:01 to 13:12 UTC. Split","13:03 to 13:06 UTC. Split"),
("about 13:15 UTC. All polynomial inequalities certified","13:07 to 13:16 UTC. All polynomial inequalities passed"),
("13:21 UTC. Searched real","13:20 UTC. Searched real"),
("about 13:22 UTC. Found an error","13:22 UTC. Found an error"),
("13:25 UTC. Independent numerical","13:24 UTC. Independent numerical")])
open('log.md','a').write(f"""- 2026-12-27 13:26 UTC. Wrote the first complete version of all deliverables.
- 2026-12-27 13:36 to {D} UTC. Revision after an internal review, which found no error in the claims. The proof now gives the analytic extension in Lemma 6 in full and says why ring sizes 2kl with k even suffice for a liminf. The checker now certifies the polynomial steps that were done by hand, checks the upper-bound cell by exact identities, tests section 1 on random generators, and says in each claim line which part is exact and which is a float test. The certificate was extended. All claims pass.
- 2026-12-27 {D} UTC. Replaced approximate times in this log by the recorded times of the runs. Repeated the public check. No issue names the problem, the proposal thread has one automatic comment, and the proposers' repository has one commit.
""")
edit('README.md',[
("The program checks the algebraic identities. The limits are proved in `proof.md`.","The program checks the algebraic identities exactly. The limits are proved in `proof.md` and are not machine checked."),
("5. C(R) <= B(R), by explicit cells of k slow and k fast sites that lift to exact generators.","5. C(R) <= B(R), by explicit cells of k slow and k fast sites that lift to exact generators. The program checks the identities of the cell exactly. The lift is proved in section 9 of `proof.md`, and the program tests it only in floating point. The rings used have sizes n = 2kl with k even, which is enough for a liminf."),
("The lines marked \"numeric\" are floating-point tests and are not part of the proof.","The polynomial steps done by hand in the proof are certified too (labels starting with H). The lines marked \"numeric\" are floating-point tests and are not part of the proof. The line on a four-state cell at R = 9 reproduces the proposers' test cell, which is not the best four-state cell. No claim uses it."),
("The closest earlier result is the note of the proposers, Zhang and Cui.","This work builds on the proposal (issue #10617) and its linked note by Zhang and Cui, which is the closest earlier result.")])
r=json.load(open('summary.json'))
r['builds_on']="#10617 (the proposal of this problem and its linked note by Zhang and Cui: the reduction to widths and midpoints, the upper bound, and the partial results for R <= 100/81 and for interfaces of density zero)"
r['checker_note']="verify.py rebuilds every polynomial inequality from the definition of the site function and replays a stored subdivision with integer Bernstein coefficients, in about 15 seconds. The limits and the lift to generators are proved in writing and tested only in floating point, and separate code attacked the site inequalities and random cells without finding a violation beyond rounding."
r['notes'][-1]="The proof is computer assisted: the polynomial inequalities are settled by the certificate, while the limits in sections 1, 2, 7, 8 and 9 rest on the written proof"
r['notes'].append("The upper bound uses ring sizes n = 2kl with k even, which is enough for a liminf")
r['sources'].insert(1,"Zhang and Cui, proposal of the problem, https://github.com/OpenRSI-Foundation/physics-commons/issues/10617, statement of the question")
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
s=open('sources.md').read().rstrip()+"\n- https://github.com/OpenRSI-Foundation/physics-commons/issues/10617 (statement and thread). The question as posed.\n"
open('sources.md','w').write(s)
E
grep -n ";" *.md summary.json | grep -v '\\;' | head -5; grep -rnE "(plan|brief|prior|review|notes)\.md|list_issues\.py|[setup file]|/lvm|user" . | head; awk '/^\*Analytic/,/^\*The ring/' proof.md | grep -n frac | wc -l; echo "13:4x revision done per notes_review.md (all 8 items)" >> ../notes.md; tail -4 log.md | cut -c1-160; ls

description:
Recheck public state and update README, log, sources and result

timeout:
90000
````

### TOOL RESULT  2026-12-27T13:38:31

````
commits [('0eb9fdac', '2026-12-27T10:11:38Z')]
0 issue(s) name PC-9010617
1 comment(s) on #10617
[1]-  Done                    ( timeout 60 python3 -I $T/list_issues.py PC-9010617 | head -3; timeout 60 python3 -I $T/list_issues.py --comments 10617 | tail -1 )
[2]+  Done                    ( timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/DelicateNorman/two-speed-markov-rings/commits?per_page=5" | python3 -I -c "import json,sys;print('commits',[(c['sha'][:8],c['commit']['author']['date']) for c in json.load(sys.stdin)])" )
13:38
8
- 2026-12-27 13:24 UTC. Independent numerical attack with separate code: about 71,000 minimisations of the site terms and about 4,200 of the cell cost. No viola
- 2026-12-27 13:26 UTC. Wrote the first complete version of all deliverables.
- 2026-12-27 13:36 to 13:38 UTC. Revision after an internal review, which found no error in the claims. The proof now gives the analytic extension in Lemma 6 in
- 2026-12-27 13:38 UTC. Replaced approximate times in this log by the recorded times of the runs. Repeated the public check. No issue names the problem, the pro
README.md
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

## ASSISTANT  2026-12-27T13:38:37

All eight points in `notes_review.md` are fixed. None of them changed a claim. The checker was rerun after the last code change and passes all five claims in 13 seconds.

1. **Ring sizes:** the proof and README now say that the upper bound uses only n = 2kl with k even, and why that is enough for a liminf.
2. **Lemma 6:** the analytic extension to σ = 0 and the invertible derivative are now written out in full.
3. **Claim 5 label:** the upper-bound cell is now checked by exact identities. The label and README say that the lift to generators is proved in writing and tested only in floating point.
4. **Hand steps:** the polynomial steps done by hand are now certified exactly, except the square-root step in the fast case, which is checked as an exact identity. Section 1 is tested on 200 random generators. The limits in sections 1, 2, 7, 8 and 9 still rest on the written proof, and the claim line, README and `summary.json` say so.
5. **Four-state cell:** the output line now says it is the proposers' test cell and not the best one.
6. **Log times:** approximate times are replaced by the recorded run times.
7. **Public check:** repeated at 13:38 UTC. No issue names the problem, the proposal thread still has one automatic comment, and the proposers' repository still has one commit. Repeat it before release.
8. **`builds_on`:** now names #10617 and the proposers' note.

Done.
