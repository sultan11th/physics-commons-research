# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-7150. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T11:23:12 to 2027-01-01T11:55:36.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T11:23:13

[Instruction text removed. It starts the work on PC-7150 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T11:23:15

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-7150 | head -40; cat notes_plan.md | head -150
````

### TOOL CALL Bash  2027-01-01T11:23:16

````
command:
cd /WORK; head -c 9000 notes_statement.md; echo; echo ======; head -c 9000 notes_literature.md
````

### TOOL RESULT  2027-01-01T11:23:16

````
Fri Jan  1 11:23:15 UTC 2027
.:
total 148
drwxrwxr-x    6 user user  4096 Jan  1 11:23 .
drwxrwxr-x 2075 user user 69632 Jan  1 11:23 ..
-rw-rw-r--    1 user user  5789 Jan  1 11:23 notes_statement.md
drwxrwxr-x    2 user user  4096 Jan  1 11:19 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:19 input
drwxrwxr-x    2 user user  4096 Jan  1 11:23 out
-rw-rw-r--    1 user user  5092 Jan  1 11:23 notes_plan.md
-rw-rw-r--    1 user user   547 Jan  1 11:23 notes_literature.md
-rw-rw-r--    1 user user  3194 Jan  1 11:21 probe.py
-rw-rw-r--    1 user user   858 Jan  1 11:22 probe2.py
drwxrwxr-x    2 user user  4096 Jan  1 11:22 runs
-rw-rw-r--    1 user user     0 Jan  1 11:23 setup_record.json.lock

input:
total 28
drwxrwxr-x 2 user user 4096 Jan  1 11:19 .
drwxrwxr-x 6 user user 4096 Jan  1 11:23 ..
-rw-rw-r-- 1 user user    2 Jan  1 11:19 accepted_results.json
-rw-rw-r-- 1 user user 4759 Jan  1 11:19 problem.json
-rw-rw-r-- 1 user user  101 Jan  1 11:19 related_index.md
-rw-rw-r-- 1 user user    2 Jan  1 11:19 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 11:23 .
drwxrwxr-x 6 user user 4096 Jan  1 11:23 ..
-rw-rw-r-- 1 user user  434 Jan  1 11:23 log.md
-rw-rw-r-- 1 user user  769 Jan  1 11:23 sources.md
   63   905  5092 notes_plan.md
   60  1057  5789 notes_statement.md
    5   105   547 notes_literature.md
  128  2067 11428 total
0 issue(s) name PC-7150
[setup line removed]

# Main target
Theorem to prove. The answer is No. For every n >= 1 there is a Boothby-Wang manifold M^{2n+1} satisfying (H2) (first M over T^{2n},
and for n = 1 over every closed surface of genus >= 1) and a C^infinity contact form alpha supporting xi, such that every closed Reeb
orbit gamma in the fibre class a satisfies mu_CZ^+(gamma) <= mu_RS(phi) + n, and none of them is elliptic. For n = 1 all of them are hyperbolic.
So the non-trivial symmetry group in Theorem A of Abreu and Macarini cannot be dropped.

# What counts as settled
The problem asks whether alpha, under "either (H1) or (H2)", must have an elliptic orbit in class a. One smooth form under (H2) refutes that.
The conclusion concerns class a only. Elliptic orbits in class 2a do not matter, and they do occur here.
The report must say openly that (H1) is not decided. (H1) contains the smooth convex hypersurface conjecture and the Finsler corollary.

# Routes
Route A (best), period doubling in class a under (H2).
1. Class a is central of infinite order in pi_1(M), since omega vanishes on pi_2(N). So ka = a only for k = 1. Known (homotopy sequence).
2. Start from alpha_0 = beta/(1 + eps H) with H Morse. Class-a orbits are the fibres over Crit(H), with index in [-n, n]. Routine.
   Long orbits: the class is k = K T - area(disc), and |area| <= C eps T on T^{2n} with split H, or on surfaces. So k = 1 forces T <= 2, and then
   the orbit is constant downstairs because non-constant orbits have period >= c/eps. Routine.
3. Near each extremum-type critical point add G(I_1) chi(I_2 + ... + I_n). This raises the rotation per fibre turn in plane 1 from eps to pi and keeps it
   inside (0, 2 pi). All other rotations stay non-zero when delta is much smaller than eps Delta. No new class-a orbit appears. Routine.
4. Add the resonant term eta chi Re(e^{-2 pi i theta} z_1^2). The multipliers -1, -1 become -s, -1/s. No fixed point is born, because
   P - id is invertible at the centre and bounded below elsewhere. The index is unchanged. Routine.
5. Critical points with a saddle plane already have real multipliers off the unit circle. Routine.
N
[... 2892 more characters cut ...]
````

### TOOL RESULT  2027-01-01T11:23:16

````
# Brief for PC-7150

## Exact statement
(M^{2n+1}, xi) closed Boothby-Wang over closed symplectic (N^{2n}, omega), c_1(TN) = lambda omega. beta generates the free circle action, phi is a simple
orbit of R_beta, a its free homotopy class. Assume either (H1) N has a Morse function with only even indices, a = 0, lambda > 1, or
(H2) omega vanishes on pi_2(N) and pi_1(N) is torsion-free. alpha is C^infinity, supports xi, and every closed orbit gamma in class a satisfies
mu_CZ^-(gamma) >= mu_RS(phi) - n in case (H1), or mu_CZ^+(gamma) <= mu_RS(phi) + n in case (H2).
Question: must alpha have an elliptic closed orbit in class a (all multipliers on the unit circle) without any symmetry assumption?
Success: a rigorous proof that the answer is No, by a smooth counterexample under (H2), for every n >= 1.

## The bar
- arXiv:1411.2543 (cache `/PAPERS/1411.2543.txt`). Theorem A lines 97-108, Remark 2.3 (why torsion-free) line 118,
  Theorem B line 149, quote "probably just technical" line 177, index definitions from line 248, proof of ellipticity lines 1030-1060.
- arXiv:2612.21436 and arXiv:2612.27827: C^2 examples on spheres, abstracts.

## Construction (fibre length 1)
Tube D x R/Z, beta = dtheta + (1/2) sum (x_j dy_j - y_j dx_j), I_j = |z_j|^2/2. alpha = beta/K with K > 0 smooth.
For n = 1 let e1 = d_x + (y/2) d_theta, e2 = d_y - (x/2) d_theta. Then R = K d_theta - (e2 K) e1 + (e1 K) e2.
(From i_X dbeta = -dK on xi. Recheck by hand.) In general R = K R_beta + X with X horizontal and i_X dbeta = -dK on xi.
If K = 1 + F(I), then z_j turns by w_j / (1 + F - sum w_i I_i) per fibre turn, with w_j = dF/dI_j.

1. N = T^{2n} with split H = sum_j h(x_j, y_j), h Morse on T^2. Choose h equal to const +- I in round Darboux discs at its extrema. K_0 = 1 + eps H.
2. At critical points where every plane is an extremum, set F = s_1 (eps I_1 + G(I_1) chi(I_2 + ... + I_n)) + sum_{j>1} s_j eps I_j + const, s_j = +-1.
   G has support in I_1 <= delta, G' >= 0, G <= 0, and the turn at 0 is exactly pi. |G| <= about pi delta and |chi'| <= C/Delta. So delta much smaller
   than eps Delta keeps w_j non-zero for j > 1, and w_1 stays strictly between 0 and 2 pi in absolute value. For n = 1 drop chi.
   Constants are to be absorbed so that K stays equal to K_0 outside the tube.
3. Add eta chi(I) Re(e^{-s_1 2 pi i theta} z_1^2) with small support and eta small. In the frame turning by s_1 pi theta this is an autonomous
   quadratic saddle at the centre, so the return map in plane 1 is -exp(saddle), with multipliers -s and -1/s.
4. Class-a orbits in the tube have theta-winding 1, so they are the fixed points of the return map. The centre is the only one: invertibility of P - id at 0
   gives a neighbourhood that is uniform in small eta, and compactness covers the rest.
5. Class-a orbits outside the tubes: the tubes are invariant. Winding k = K T - integral over the capping disc of omega. For split H the disc area is at most
   C eps T (each factor turns with period >= c/eps and encloses area at most the area of T^2). k = 1 gives T <= 2, hence constant projection, hence a critical point.
   For a surface of genus >= 1 and n = 1 the same argument works with contractible level circles.
6. Critical points with a saddle factor have multipliers exp(+-c eps), not on the unit circle. Nothing needs changing there.
7. Index, in the trivialization invariant under the circle action, where mu_RS(phi) = 0. Extremum planes give +1 or -1 (rotation in (0, 2 pi) in absolute value,
   unchanged by step 3), saddle planes give 0. So every class-a orbit is non-degenerate with index in [-n, n], and mu_CZ^+ = mu_CZ <= n.

## Checks the report needs
- a has infinite order: omega on pi_2(N) is the boundary map pi_2(N) -> pi_1(S^1). The fibre class is central, so free homotopy to a means equal to a.
- (H2) for T^{2n}: pi_2 = 0, pi_1 = Z^{2n}, c_1 = 0, lambda = 0. [omega] must be integral.
- alpha supports xi since K > 0. All cut-offs are smooth.
- Consistency with Theorem A:
[... 2316 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:23:19

````
command:
cd /WORK; python3 -I - <<'E'
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:2500])
E
cat input/related_index.md; cat out/log.md out/sources.md; P=/PAPERS/1411.2543.txt; sed -n '60,185p' $P | cut -c1-1500
````

### TOOL RESULT  2027-01-01T11:23:20

````
id : PC-007150
no : 7150
title : Existence of elliptic closed Reeb orbits on dynamically convex Boothby-Wang contact manifolds without finite symmetry
summary : Must certain smooth Hamiltonian-type flows always have a periodic orbit that is linearly stable, even without any assumed symmetry?
statement : Let (M^{2n+1}, ξ) be a closed Boothby–Wang contact manifold over a closed symplectic manifold (N^{2n}, ω) with c_1(TN) = λω for a real constant λ. Let β be a contact form for ξ whose Reeb flow generates the free circle action, φ a simple orbit of R_β, and a its free homotopy class. Assume either (H1) N admits a Morse function all of whose critical points have even index, a = 0 and λ > 1; or (H2) ω vanishes on π_2(N) and π_1(N) is torsion-free. Let α be a C^∞ contact form supporting ξ such that every closed Reeb orbit γ of α in class a satisfies μ_CZ^-(γ) ≥ μ_RS(φ) − n in case (H1), or μ_CZ^+(γ) ≤ μ_RS(φ) + n in case (H2), where μ_CZ^- and μ_CZ^+ are the lower and upper semicontinuous extensions of the Conley–Zehnder index and μ_RS is the Robbin–Salamon index. Abreu and Macarini proved that α has an elliptic closed orbit in class a (all multipliers of the linearized return map on the unit circle) if it is also invariant under a non-trivial finite subgroup of the circle action. Must α have such an orbit without any symmetry assumption? The smoothness requirement matters: December 2026 preprints construct strictly convex hypersurfaces of class only C² in R^{2n+2}, for every n ≥ 1, whose closed Reeb orbits are all hyperbolic, so the corresponding statement for C² forms on the standard contact spheres is reported to fail. For smooth forms on the standard spheres the answer is yes when there are finitely many simple closed orbits. A positive answer would also give an elliptic closed geodesic on every smooth Finsler sphere S^{n+1}, n ≥ 2, with reversibility r and flag curvature (r/(r+1))² < K ≤ 1.
field : nonlinear_dynamics
sub : hamiltonian-systems-and-kam
also : ['mathematical_physics']
tags : ['Reeb flows', 'Boothby-Wang contact manifolds', 'dynamical convexity', 'elliptic periodic orbits', 'Finsler closed geodesics', 'Conley-Zehnder index']
type : conjecture
status : partially_resolved
recently_solved : False
year : 2014
evidence : E2
tier : research_frontier
checked : 2026-12-01
sources : [{'venue': 'Compositio Mathematica', 'year': 2017, 'url': 'https://arxiv.org/abs/1411.2543', 'role': 'posed'}, {'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2611.17542', 'role': 'progress'}, {'title': 'A strictly convex $C^2$ energy hypersurface in $\\mathbb{R}^4$ without elliptic Reeb orbits', 'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2612.21436', 'role': 'progress'}, {'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2612.27827', 'role': 'progress'}, {'title': 'Dynamical implications of convexity beyond dynamical convexity', 'venue': 'Calculus of Variations and Partial Differential Equations', 'year': 2022, 'url': 'https://arxiv.org/abs/2106.10245', 'role': 'restated as open'}]
verification : expert
still_open : Must α have such an orbit without any symmetry assumption?
still_open_source : {'url': 'https://arxiv.org/abs/2106.10245', 'locator': 'Sec. 1.1, Introduction'}
settled : [{'text': 'Proves that any (r/(r+1))^2-pinched Finsler sphere S^n with only finitely many closed geodesics carries at least two irrationally elliptic closed geodesics, leaving the infinitely-many-orbits case open.', 'url': 'https://arxiv.org/abs/1504.00245', 'locator': ''}, {'text': 'Establishes multiplicity lower bounds for closed Reeb orbits on prequantization (Boothby-Wang) bundles without finite symmetry, under non-degeneracy/index assumptions, without proving ellipticity in general.', 'url': 'https://arxiv.org/abs/1703.04054', 'locator': ''}, {'text': 'Proves that dynamically convex non-degenerate Reeb pseudo-rotations (finitely many prime closed orbits) on S^{2n-1} without symmetry carry 
[... 21856 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:23:20

````
command:
cd /WORK; P=/PAPERS/1411.2543.txt; sed -n '245,330p' $P | cut -c1-1200; sed -n '1020,1065p' $P | cut -c1-1500; cat probe.py; tail -30 runs/probe.log
````

### TOOL RESULT  2027-01-01T11:23:20

````
Organization of the paper. In Section 3 we introduce the basic material and give some estimates for the indexes of periodic orbits used throughout this work. In Section 4 we review the background concerning almost complex structures and holomorphic curves necessary for the proofs of Theorems A and B, established in Section 5 . The applications are proved in Section 6 . Finally, Sections 7 and 8 are devoted to introduce the basic material about toric contact manifolds and prove Theorem 2.19 respectively.

## 3. The Conley-Zehnder index

### 3.1. The Conley-Zehnder index for paths of symplectic matrices

Let ${\mathcal{P}}(2n)$ be the set of paths of symplectic matrices $\Gamma:[0,1]\to Sp(2n)$ such that $\Gamma(0)=\text{Id}$, endowed with the $C^{1}$-topology. Consider the subset ${\mathcal{P}}^{*}(2n)\subset{\mathcal{P}}(2n)$ given by the non-degenerate paths, that is, paths $\Gamma\in{\mathcal{P}}(2n)$ satisfying the additional property that $\Gamma(1)$ does not have $1$ as an eigenvalue. Following [ 48 ] , one can associate to $\Gamma\in{\mathcal{P}}^{*}(2n)$ its Conley-Zehnder index ${\mu_{\text{CZ}}}(\Gamma)\in\mathbb{Z}$ uniquely characterized by the following properties:

•

Homotopy: If $\Gamma_{s}$ is a homotopy of arcs in ${\mathcal{P}}^{*}(2n)$ then ${\mu_{\text{CZ}}}(\Gamma_{s})$ is constant.

•

Loop: If $\phi:\mathbb{R}/\mathbb{Z}\rightarrow Sp(2n)$ is a loop at the identity and $\Gamma\in{\mathcal{P}}^{*}(2n)$ then ${\mu_{\text{CZ}}}(\phi\Gamma)={\mu_{\text{CZ}}}(\Gamma)+2{\mu_{\text{Maslov}}}(\phi)$, where ${\mu_{\text{Maslov}}}(\phi)$ is the Maslov index of $\phi$.

•

Signature: If $A\in\mathbb{R}^{2n\times 2n}$ is a symmetric non-degenerate matrix with all eigenvalues of absolute value less than $2\pi$ and $\Gamma(t)=\exp(J_{0}At)$, where $J_{0}$ is the canonical complex structure in $\mathbb{R}^{2n}$, then ${\mu_{\text{CZ}}}(\Gamma)=\frac{1}{2}\text{Sign}(A)$.

There are different extensions of ${\mu_{\text{CZ}}}:{\mathcal{P}}^{*}(2n)\to\mathbb{Z}$ to degenerate paths in the literature. In this work we will use the Robbin-Salamon index ${\mu_{\text{RS}}}:{\mathcal{P}}(2n)\to\frac{1}{2}\mathbb{Z}$ defined in [ 47 ] and lower and upper semicontinuous extensions denoted by ${\mu^{-}_{\text{CZ}}}$ and ${\mu^{+}_{\text{CZ}}}$ respectively. The later are defined in the following way: given $\Gamma\in{\mathcal{P}}(2n)$ we set

(3.1)

${\mu^{-}_{\text{CZ}}}(\Gamma)=\sup_{U}\inf\{{\mu_{\text{CZ}}}(\Gamma^{\prime})\mid\Gamma^{\prime}\in U\cap{\mathcal{P}}^{*}(2n)\}$

and

(3.2)

${\mu^{+}_{\text{CZ}}}(\Gamma)=\inf_{U}\sup\{{\mu_{\text{CZ}}}(\Gamma^{\prime})\mid\Gamma^{\prime}\in U\cap{\mathcal{P}}^{*}(2n)\},$

where $U$ runs over the set of neighborhoods of $\Gamma$. The index ${\mu^{-}_{\text{CZ}}}$ coincides with [ 38 , Definition 6.1.10] . We have the relation

(3.3)

${\mu^{-}_{\text{CZ}}}(\Gamma^{-1})=-{\mu^{+}_{\text{CZ}}}(\Gamma).$

for every $\Gamma\in{\mathcal{P}}(2n)$. This follows immediately from the fact that if $\Gamma\in{\mathcal{P}}^{*}(2n)$ then ${\mu_{\text{CZ}}}(\Gamma^{-1})=-{\mu_{\text{CZ}}}(\Gamma)$.

### 3.2. An analytical definition of ${\mu^{-}_{\text{CZ}}}$

Following [ 28 ] , we will give an alternative analytical definition of ${\mu^{-}_{\text{CZ}}}$ which will be useful for us later. Denote by ${\mathcal{S}}$ the set of continuous paths of symmetric matrices $A(t)$ in $\mathbb{R}^{2n\times 2n}$, $0\leq t\leq 1$, equipped with the metric $d(A,B)=\int_{0}^{1}\|A(t)-B(t)\|\,dt$. Associated to a path $A\in{\mathcal{S}}$ we have the symplectic path $\Gamma\in{\mathcal{P}}(2n)$ given by the solution of the initial value problem

(3.4)

$\dot{\Gamma}(t)=J_{0}A(t)\Gamma(t),\ \Gamma(0)=\text{Id},\ 0\leq t\leq 1.$

Conversely, every symplectic path $\Gamma\in{\mathcal{P}}(2n)$ is associated to a unique path of symmetric matrices $A$ satisfying the previous equation. Consider the self-adjoint operator $L_{A}:H^{1}(S^{1},\mathbb{R}^{2n})\to L^{2}([0,1],\mathbb{R}^{2n})$ given by

$L_{A}(v)=-J_{0}\dot{
[... 8999 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:27:54

````
command:
cd /WORK; date -u; head -c 7000 notes_literature.md
cat > notes.md <<'E'
# Notes (PC-7150)
Target: No, by C^inf counterexamples under (H2). Sharper than the plan:
- Thm (i): N under (H2) with bounded primitive of omega on universal cover (e.g. Sigma_g^n, g>=2): ALL class-a orbits hyperbolic, every n.
- Thm (ii): linear T^{2n}: none elliptic (hyperbolic if n=1). (i)+(ii) give every N with n=1 under (H2).
Key trick: no compactness. Exact identities in the tube for any K:  D=theta'=K-(1/2)sum z_j.grad_jK,
 angular speed of z_j = z_j.grad_jK/|z_j|^2,  (x_j y_j)' = x K_x - y K_y + x_j y_j K_theta.
K = 1+eps H + g sum_E s_j G_delta(I_j) b(rho_j/rho) + eta b(sum I/rho) sum_E Re(e^{-2 pi i s_j th} z_j^2)
E planes: total angle over winding 1 strictly in s_j(0,2pi) => z_j=0. S planes: x_jy_j strictly increasing => z_j=0.
Conditions: (S1) eps(h0+9rho+1)<=1/100, (S2) delta<=min(rho,1/(800n),eps rho/(8nB)), (S3) eta(2+2B+2pi rho)<=eps/4, B=11, g<=4.
Morse critical points index k: use min(k,2n-k) saddle planes, rest same-sign elliptic planes, all doubled.
Obstacle for arbitrary N under (H2): area of long contractible orbits is not O(period). Needs Dehn-function type control.
(H1): all iterates of contractible orbits are in class a, doubling creates elliptic 2-periodic ones. Not decided.
E
````

### TOOL RESULT  2027-01-01T11:27:54

````
Fri Jan  1 11:27:54 UTC 2027
The search for earlier work is still running (started 2027-01-01 11:23 UTC).
````

### TOOL CALL Bash  2027-01-01T11:29:44

````
command:
cd /WORK; PY=/TOOLS/python3; python3 -I -c "import numpy,sympy,sys;print(sys.version,numpy.__version__,sympy.__version__)" || $PY -I -c "import numpy,sympy,sys;print(sys.version,numpy.__version__,sympy.__version__)"
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the smooth counterexamples on Boothby-Wang manifolds under (H2).
Run: python3 -I verify.py   (needs numpy and sympy, about one minute)

What is exact here: claim 1 (polynomial identities, sympy) and the inequalities of claim 2 (rational
arithmetic, pi enclosed in rationals). What is numerical: orbits of a Reeb field that is computed straight from
alpha and d(alpha) by automatic differentiation and a linear solve, without the formulas of proof.md.
The theorems themselves rest on the written proof in proof.md. Every CLAIM line says what was tested."""
import sys, itertools
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

OK = {}
def claim(n, ok, text):
    OK[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)
def info(*a): print("   ", *a, flush=True)

PI_LO, PI_HI = Fr(314159265, 10**8), Fr(314159266, 10**8)
B = Fr(11)                     # upper bound for |b'|, proved in proof.md, Lemma 1

# ---------------------------------------------------------------- claim 1: exact identities
def identities(n):
    x = sp.symbols('x1:%d' % (n+1), real=True); y = sp.symbols('y1:%d' % (n+1), real=True)
    th = sp.Symbol('theta', real=True)
    q = [v for p in zip(x, y) for v in p] + [th]
    K = sp.Function('K')(*q)
    beta = [e for j in range(n) for e in (-y[j]/2, x[j]/2)] + [sp.Integer(1)]
    al = [c/K for c in beta]
    Kt = sp.diff(K, th); R = []; thdot = K
    for j in range(n):
        ex = sp.diff(K, x[j]) + y[j]/2*Kt; ey = sp.diff(K, y[j]) - x[j]/2*Kt
        R += [-ey, ex]
        thdot -= (x[j]*sp.diff(K, x[j]) + y[j]*sp.diff(K, y[j]))/2
    R.append(thdot)
    bad = [sp.simplify(sum(a*r for a, r in zip(al, R)) - 1)]
    for i in range(len(q)):
        bad.append(sp.simplify(sum((sp.diff(al[i], q[k]) - sp.diff(al[k], q[i]))*R[k] for k in range(len(q)))))
    for j in range(n):
        X, Y, a, c = x[j], y[j], R[2*j], R[2*j+1]
        bad.append(sp.simplify(X*c - Y*a - (X*sp.diff(K, X) + Y*sp.diff(K, Y))))
        bad.append(sp.simplify(Y*a + X*c - (X*sp.diff(K, X) - Y*sp.diff(K, Y) + X*Y*Kt)))
    return all(v == 0 for v in bad), len(bad)

def claim1():
    r = [identities(n) for n in (1, 2, 3)]
    # resonant plane in the turning frame: z = exp(i pi s tau) u, u' = i c conj(u)
    t, c = sp.symbols('tau c', real=True); good = True
    for s in (1, -1):
        rot = lambda w: sp.Matrix([[sp.cos(w), -sp.sin(w)], [sp.sin(w), sp.cos(w)]])
        M = rot(sp.pi*s*t)*sp.Matrix([[sp.cosh(c*t), sp.sinh(c*t)], [sp.sinh(c*t), sp.cosh(c*t)]])
        J = sp.Matrix([[0, -1], [1, 0]])
        co, si = sp.cos(2*sp.pi*s*t), sp.sin(2*sp.pi*s*t)
        # Hessian of pi s |z|^2/2 + (c/2) Re(exp(-2 pi i s tau) z^2)
        A = sp.pi*s*sp.eye(2) + c*sp.Matrix([[co, si], [si, -co]])
        good &= sp.simplify((sp.diff(M, t) - J*A*M).rewrite(sp.exp)).expand() == sp.zeros(2, 2)
        P = M.subs(t, 1)
        good &= sp.simplify(P.trace() + 2*sp.cosh(c)) == 0 and sp.simplify(P.det()) == 1
    claim(1, all(a for a, _ in r) and good,
          "exact identities: Reeb field of beta/K for an arbitrary function K, n=1,2,3 (%s expressions vanish), "
          "angular speed and saddle identities, doubled return map has trace -2cosh(c)" % "+".join(str(m) for _, m in r))

# ---------------------------------------------------------------- parameters
def params(n, h0=Fr(1, 10), rho=Fr(1, 200)):
    eps = min(Fr(1, 200), Fr(1, 100)/(h0 + 9*rho + 1))
    delta = min(rho, Fr(1, 800*n), eps*rho/(8*n*B))
    eta = eps/(4*(2 + 2*B + 2*PI_HI*rho))
    return dict(n=n, h0=h0, rho=rho, eps=eps, delta=delta, eta=eta)

def tube_bounds(p, sigma, k0):
    """Rational enclosure of every quantity of the tube lemma. sigma = sum of the signs, k0 = K_0(p)."""
    n, rho, eps, de, eta, h0 = (p[k] for k in ('n', 'rho', 'eps', 'delta', 'eta', 'h0'))
    # m = integral of b lies in [1/4, 1]. g = (pi k0 - eps)/(1 + pi delta m sigma)
    dens = [1 + a*de*m*sigma for a in (PI_LO, PI_HI) for m in (Fr(1, 4), Fr(1))]
    glo, ghi = (PI_LO*k0 - eps)/max(dens), (PI_HI*k0 - eps)/min(dens)
    err_w = ghi*n*de*B/rho                  # cross terms of the cut-offs, upper bound
    err_q = eta*(2 + 2*B)                   # resonant term, upper bound
    lo = eps - err_w - err_q; hi = eps + ghi + err_w + err_q
    devD = eps*h0 + 2*ghi*n*de + 2*rho*eta + 4*rho*(eps + err_w + err_q)
    sad = eps - err_w - 2*B*eta - 2*PI_HI*eta*rho
    return dict(glo=glo, ghi=ghi, lo=lo/(1+devD), hi=hi/(1-devD), devD=devD, sad=sad, err_w=err_w, err_q=err_q)

# ---------------------------------------------------------------- automatic differentiation (batched)
class AD:
    __slots__ = ('v', 'g')
    def __init__(s, v, g): s.v, s.g = v, g
    def _c(s, o): return o if isinstance(o, AD) else AD(np.zeros_like(s.v) + o, np.zeros_like(s.g))
    def __add__(s, o): o = s._c(o); return AD(s.v+o.v, s.g+o.g)
    __radd__ = __add__
    def __neg__(s): return AD(-s.v, -s.g)
    def __sub__(s, o): return s + (-s._c(o))
    def __rsub__(s, o): return s._c(o) + (-s)
    def __mul__(s, o): o = s._c(o); return AD(s.v*o.v, s.g*o.v[:, None] + o.g*s.v[:, None])
    __rmul__ = __mul__
    def fn(s, f, d): return AD(f, d[:, None]*s.g)
    def inv(s): return s.fn(1/s.v, -1/s.v**2)
def cosA(a): return a.fn(np.cos(a.v), -np.sin(a.v))
def sinA(a): return a.fn(np.sin(a.v), np.cos(a.v))

def b_val(s):
    """b and b' as floats. b = 1 on [0,1/4], 0 on [1,inf)."""
    u = (np.asarray(s, float) - .25)/.75
    f = np.where(u <= 0, 1., 0.); d = np.zeros_like(u); k = (u > 2e-3) & (u < 1-2e-3); w = u[k]
    h = np.clip(1/(1-w) - 1/w, -700, 700); S = 1/(1+np.exp(h)); f[k] = S
    d[k] = -(1/(1-w)**2 + 1/w**2)*S*(1-S)/.75
    f[(u > 0) & (u <= 2e-3)] = 1.
    return f, d
_gx, _gw = np.polynomial.legendre.leggauss(60)
def tail(s):
    """int_s^inf b."""
    s = np.maximum(np.asarray(s, float), 0.); a = np.clip(s, .25, 1.)
    t = a[:, None] + (1-a)[:, None]*(_gx+1)/2
    return np.maximum(.25-s, 0) + ((1-a)/2)*(b_val(t)[0] @ _gw)
M_B = float(tail(np.array([0.]))[0])
def bA(a): f, d = b_val(a.v); return a.fn(f, d)
def GA(I, de): return I.fn(-de*tail(I.v/de), b_val(I.v/de)[0])     # G_delta, derivative b(I/delta)

def reeb(alpha_fn, q):
    """Reeb field from alpha only. alpha_fn maps a list of AD variables to the list of components of alpha."""
    N, d = q.shape
    V = [AD(q[:, i], np.tile(np.eye(d)[i], (N, 1))) for i in range(d)]
    al = alpha_fn(V)
    a = np.stack([c.v for c in al], 1); D = np.stack([c.g for c in al], 1)        # D[i,j] = d_j alpha_i
    dal = np.transpose(D, (0, 2, 1)) - D                                          # (d alpha)_ij = d_i a_j - d_j a_i
    # alpha(R) = 1 and i_R d alpha = 0. The matrix dal + a a^T is invertible and sends R to a.
    return np.linalg.solve(dal + a[:, :, None]*a[:, None, :], a[:, :, None])[:, :, 0]

def tube_alpha(p, typ, k0, mode='normal', etaf=1.0):
    """typ: list with +1, -1 (elliptic plane with sign) or 0 (saddle plane)."""
    n = len(typ); eps, de, rho, eta = (float(p[k]) for k in ('eps', 'delta', 'rho', 'eta')); eta *= etaf
    sig = sum(typ); rot = np.pi*(2.4 if mode == 'fast' else 1.0)
    g = (rot*k0 - eps)/(1 + rot*de*M_B*sig); harm = 2 if mode == 'Z2' else 1
    def al(V):
        z = [(V[2*j], V[2*j+1]) for j in range(n)]; th = V[-1]
        I = [(x*x + y*y)*.5 for x, y in z]; tot = sum(I[1:], I[0])
        K = k0 + 0.*th
        for j, t in enumerate(typ):
            if t == 0: K = K + .5*eps*(z[j][0]*z[j][0] - z[j][1]*z[j][1]); continue
            K = K + t*eps*I[j]
            G = GA(I[j], de)
            if n > 1: G = G*bA((tot - I[j])*(1/rho))
            K = K + t*g*G
            x, y = z[j]; c, s = cosA(2*np.pi*harm*t*th), sinA(2*np.pi*harm*t*th)
            K = K + eta*bA(tot*(1/rho))*(c*(x*x - y*y) + s*(2.*x*y))
        iK = K.inv()
        return [e for x, y in z for e in (-.5*y*iK, .5*x*iK)] + [iK]
    kap = k0 - g*de*M_B*sig
    return al, kap

def flow(al, q0, steps=48, turns=1):
    """RK4 with theta as time. Returns the end point, accumulated plane angles and min of d(theta)/dt."""
    q = q0.copy(); n = (q.shape[1]-1)//2; ang = np.zeros((len(q), n)); h = 1./steps; dmin = np.inf; dmax = 0.
    def f(u):
        nonlocal dmin, dmax
        R = reeb(al, u); dmin = min(dmin, R[:, -1].min()); dmax = max(dmax, R[:, -1].max()); return R/R[:, -1:]
    for _ in range(steps*turns):
        k1 = f(q); k2 = f(q+h/2*k1); k3 = f(q+h/2*k2); k4 = f(q+h*k3); new = q + h/6*(k1+2*k2+2*k3+k4)
        z0 = q[:, :-1:2] + 1j*q[:, 1::2]; z1 = new[:, :-1:2] + 1j*new[:, 1::2]
        with np.errstate(all='ignore'): ang += np.where(abs(z0) > 0, np.angle(z1/np.where(z0 == 0, 1, z0)), 0)
        q = new
    return q, ang, dmin, dmax

def claim2(rng):
    exact = True; lo = hi = None; dv = Fr(0); sd = None
    for n in range(1, 9):
        p = params(n)
        for sigma in range(-n, n+1):
            for k0 in (1 - p['eps']*p['h0'], Fr(1), 1 + p['eps']*p['h0']):
                t = tube_bounds(p, sigma, k0)
                exact &= t['ghi'] <= 4 and t['err_w'] <= p['eps']/2 and t['err_q'] <= p['eps']/4 and t['devD'] <= Fr(1, 50)
                exact &= t['lo'] >= p['eps']/5 and t['hi'] <= Fr(17, 5) and t['hi'] < 2*PI_LO and t['sad'] >= p['eps']/4
                lo = min(lo or 9, t['lo']/p['eps']); hi = max(hi or 0, t['hi']); dv = max(dv, t['devD'])
                sd = min(sd or 9, t['sad']/p['eps'])
    info("rational bounds, n=1..8: angle per fibre turn in [%.3f eps, %.3f], |theta'-1| <= %.4f, saddle rate >= %.3f eps"
         % (float(lo)-5e-4, float(hi)+5e-4, float(dv)+5e-5, float(sd)-5e-4))
    num = True; cnt = 0; amin, amax = 9, 0
    pats = [(1,), (-1,), (1, 1), (1, -1), (-1, -1), (0, 1), (0, -1), (1, 1, -1), (0, 1, 1), (0, 0, -1), (-1, -1, -1)]
    for typ in pats:
        n = len(typ); p = params(n); de, rho, eps = float(p['delta']), float(p['rho']), float(p['eps'])
        k0 = 1 + eps*.1*rng.uniform(-1, 1); al, _ = tube_alpha(p, typ, k0)
        m = 160; I = np.exp(rng.uniform(np.log(1e-3*de), np.log(1.2*rho), (m, n)))
        I[:40] = de*rng.uniform(0, 1.3, (40, n)); I[rng.random((m, n)) < .25] = 0
        I[I.sum(1) == 0] = de/3; ph = rng.uniform(0, 2*np.pi, (m, n)); r = np.sqrt(2*I)
        q0 = np.zeros((m, 2*n+1)); q0[:, :-1:2] = r*np.cos(ph); q0[:, 1:-1:2] = r*np.sin(ph)
        q, ang, dmin, dmax = flow(al, q0); num &= dmin > .97 and dmax < 1.03
        for j, t in enumerate(typ):
            k = I[:, j] > 0
            if t:
                a = t*ang[k, j]; num &= a.min() > eps/5 and a.max() < 3.4; amin = min(amin, a.min()/eps); amax = max(amax, a.max())
            else:
                inc = (q[k, 2*j]*q[k, 2*j+1] - q0[k, 2*j]*q0[k, 2*j+1])/(2*I[k, j]); num &= inc.min() > .2*eps
            num &= np.abs(q[~k, 2*j:2*j+2]).max(initial=0) == 0
        cnt += m
    info("numerical orbits over one fibre turn: %d starts, %d sign patterns, observed angle in [%.3f eps, %.3f]" % (cnt, len(pats), amin, amax))
    s = np.linspace(0, 1.1, 200001); num &= np.abs(b_val(s)[1]).max() < 11
    # negative control: centre turned by more than 2 pi. Then a circle of fixed points appears.
    p = params(1); de = float(p['delta']); al, _ = tube_alpha(p, (1,), 1., 'fast', 0.)
    rr = np.sqrt(2*de*np.linspace(.02, 1, 200)); q0 = np.stack([rr, 0*rr, 0*rr], 1)
    a = flow(al, q0)[1][:, 0]; neg = a.max() > 2*np.pi > a.min()
    info("negative control (centre turned by 2.4 pi): extra closed orbits found =", bool(neg))
    claim(2, exact and num and neg, "tube lemma: all inequalities hold in rational arithmetic for n=1..8 with explicit parameters, "
          "numerical orbits agree, the control with too much rotation fails as it must")

# ---------------------------------------------------------------- claim 3: multipliers and index
def centre(typ, mode='normal', etaf=1.0, k0=1.0003):
    """Return map derivative and index at the centre. Both come from the numerical Reeb field only."""
    n = len(typ); p = params(n); al, kap = tube_alpha(p, typ, k0, mode, etaf); h = 1e-3*np.sqrt(float(p['delta'])); d = 2*n
    q0 = np.zeros((2*d, d+1)); q0[range(d), range(d)] = h; q0[range(d, 2*d), range(d)] = -h
    q = flow(al, q0, 200)[0]; P = ((q[:d] - q[d:])/(2*h))[:, :d].T
    J = np.kron(np.eye(n), np.array([[0., -1.], [1., 0.]])); Nf, Nt = 3, 24
    L = np.zeros(((2*Nf+1)*d,)*2, complex)
    for t in np.arange(Nt)/Nt:
        w = q0.copy(); w[:, -1] = t; R = reeb(al, w); DX = ((R[:d] - R[d:])/(2*h))[:, :d].T/kap
        A = -J @ DX; A = (A + A.T)/2
        e = np.exp(2j*np.pi*t*np.arange(-Nf, Nf+1)); L -= np.kron(np.outer(e.conj(), e), A)/Nt
    for a, k in enumerate(range(-Nf, Nf+1)): L[a*d:(a+1)*d, a*d:(a+1)*d] += -J*(2j*np.pi*k)
    ev = np.linalg.eigvalsh(L); gap = np.abs(ev).min(); cz = ((ev < 0).sum() - (ev > 0).sum())/2
    return P, cz, gap, kap, float(p['eta'])*etaf, float(p['eps'])

def claim3():
    ok = True; worst = 0
    for n in (1, 2, 3):
        for typ in itertools.combinations_with_replacement((1, -1, 0), n):
            P, cz, gap, kap, eta, eps = centre(typ); mu = np.sort(np.linalg.eigvals(P).real)
            want = np.sort([v for t in typ for v in ((-np.exp(2*eta/kap), -np.exp(-2*eta/kap)) if t else (np.exp(eps/kap), np.exp(-eps/kap)))])
            # double eigenvalues lose half of the digits, so compare characteristic polynomials and the modulus
            worst = max(worst, np.abs(np.poly(P) - np.poly(want)).max())
            ok &= cz == sum(typ) and abs(cz) <= n and gap > 1e-4
            ok &= np.abs(np.linalg.det(P) - 1) < 1e-8
            if n == 1: ok &= abs(mu[0]*mu[1]-1) < 1e-8 and min(abs(abs(mu)-1)) > 5e-5
    ok &= worst < 1e-7
    info("19 sign patterns: index = sum of signs, characteristic polynomial error <= %.1e" % worst)
    unit = lambda P: bool(np.abs(np.abs(np.linalg.eigvals(P)) - 1).max() < 1e-6)
    c0 = unit(centre((1,), etaf=0.)[0]); P2 = centre((1,), mode='Z2')[0]; c2 = abs(np.trace(P2)) <= 2 + 1e-9
    c1 = np.trace(centre((1,))[0]) < -2 - 5e-9
    info("n=1 centre is hyperbolic:", bool(c1), "| controls: without resonant term elliptic:", c0, "| with a Z_2-invariant term elliptic:", bool(c2))
    claim(3, ok and c0 and c1 and c2, "return map at each centre has multipliers -exp(+-2 eta/kappa) in elliptic planes and exp(+-eps/kappa) in "
          "saddle planes, index in [-n,n] by a spectral count, both controls (eta=0, symmetric term) come out elliptic")

# ---------------------------------------------------------------- claim 4: bounded primitive
def claim4():
    ok = True
    for n in range(1, 13):
        for k in range(2*n+1):
            s = min(k, 2*n-k); e = n - s; sign = 1 if k <= n else -1
            ok &= s + (2*e if sign < 0 else 0) == k and e >= 0 and (s > 0 or k in (0, 2*n)) and abs(sign*e) <= n and sign*e == n-k
    x, y = sp.symbols('x y', positive=True)
    ok &= sp.simplify(sp.diff(0, x) - sp.diff(1/y, y) - 1/y**2) == 0            # d(dx/y) = dx^dy/y^2
    ok &= sp.simplify(sp.sqrt(y**2*(1/y)**2)) == 1                              # |dx/y| = 1
    # T <= 2 from 1 >= (3/4) T - C mu T with C mu <= 1/4
    ok &= 1/(Fr(3, 4) - Fr(1, 4)) == 2
    claim(4, ok, "Theorem 1 (bounded primitive, all orbits hyperbolic) is proved in proof.md. Tested here: normal forms of all Morse "
          "indices for n<=12 (index of the fibre orbit = n-k), bounded primitive of the hyperbolic area form, the constant in T<=2")

# ---------------------------------------------------------------- claim 5: torus, global simulation
def h_torus(x, y):
    """(cos 2 pi x + cos 2 pi y)/(4 pi^2), replaced near its two extrema by const -+ I. AD input, centred representatives."""
    w = 4*np.pi**2; h = (cosA(2*np.pi*x) + cosA(2*np.pi*y))*(1/w); rho = .005
    for c, s in ((0., -1.), (.5, 1.)):
        X, Y = x - c, y - c; I = (X*X + Y*Y)*.5
        h = h + bA(I*(1/(8*rho)))*((-s*2/w + s*I) - h)   # equals const + s I for I <= 2 rho
    return h

def torus_alpha(p):
    eps, de, rho, eta = (float(p[k]) for k in ('eps', 'delta', 'rho', 'eta'))
    def al(V):
        x, y, th = V; K = 1 + eps*h_torus(x, y)
        for c, s in ((0., -1), (.5, 1)):
            k0 = 1 - s*eps*2/(4*np.pi**2); g = (np.pi*k0 - eps)/(1 + np.pi*de*M_B*s)
            X, Y = x - c, y - c; I = (X*X + Y*Y)*.5; tl = th + .5*X*Y + c*Y        # dth + x dy = dtl + (X dY - Y dX)/2
            K = K + s*g*GA(I, de) + eta*bA(I*(1/rho))*(cosA(2*np.pi*s*tl)*(X*X-Y*Y) + sinA(2*np.pi*s*tl)*(2.*X*Y))
        iK = K.inv(); return [0.*iK, x*iK, iK]                                    # alpha = (dth + x dy)/K
    return al

def claim5(rng):
    p = params(1); eps, de = float(p['eps']), float(p['delta']); al = torus_alpha(p)
    crit = np.array([(0, 0), (.5, .5), (0, .5), (.5, 0)])
    g = (np.arange(60)+.37)/60 - .25; X, Y = np.meshgrid(g, g); pts = [np.stack([X.ravel(), Y.ravel()], 1)]
    for c in crit:
        r = np.sqrt(2*de)*np.exp(rng.uniform(-4, np.log(.15/np.sqrt(2*de)), 250)); a = rng.uniform(0, 2*np.pi, 250)
        pts.append(c + np.stack([r*np.cos(a), r*np.sin(a)], 1))
    z = np.concatenate(pts); q0 = np.concatenate([z, rng.uniform(0, 1, (len(z), 1))], 1)
    q = flow(al, q0, 40)[0]; dist = np.min(np.linalg.norm(z[:, None] - crit[None], axis=2), 1)
    ratio = (np.linalg.norm(q[:, :2] - z, axis=1)/dist).min()
    info("M over T^2, %d starts: displacement over one turn / distance to the critical points >= %.2f eps" % (len(z), ratio/eps - .005))
    ok = ratio > .2*eps
    # long orbits on invariant level curves: action K T - A must exceed 1
    m = 40; s = np.linspace(.03, .47, m); z0 = np.concatenate([np.stack([s, s*0], 1), np.stack([.5+s, .5+0*s], 1)])
    def vf(u):
        V = [AD(u[:, i], np.tile(np.eye(2)[i], (len(u), 1))) for i in (0, 1)]; h = h_torus(*V); return np.stack([-h.g[:, 1], h.g[:, 0]], 1), h.v
    z0 = z0[np.abs(vf(z0)[1]) > 2e-3]; u = z0.copy(); c0 = np.repeat([[0., 0.], [.5, .5]], [(z0[:, 0] < .5).sum(), (z0[:, 0] >= .5).sum()], 0)
    ang = np.zeros(len(u)); area = np.zeros(len(u)); per = np.full(len(u), np.nan); ar = per.copy(); dt = .02
    for i in range(3000):
        k1 = vf(u)[0]; k2 = vf(u+dt/2*k1)[0]; k3 = vf(u+dt/2*k2)[0]; k4 = vf(u+dt*k3)[0]; nu = u + dt/6*(k1+2*k2+2*k3+k4)
        a, c = u - c0, nu - c0; cr = a[:, 0]*c[:, 1] - a[:, 1]*c[:, 0]; da = np.arctan2(cr, (a*c).sum(1))
        hit = np.isnan(per) & (np.abs(ang+da) >= 2*np.pi); fr = (2*np.pi-np.abs(ang[hit]))/np.abs(da[hit])
        per[hit] = (i+fr)*dt; ar[hit] = np.abs(area[hit]+fr*cr[hit]/2); ang += da; area += cr/2; u = nu
    done = ~np.isnan(per); act = (1-.06*eps)*per/eps - ar
    info("level curves: %d of %d closed, areas in [%.3f, %.3f], least period %.2f/eps, least action %.0f (must exceed 1)"
         % (done.sum(), len(per), ar.min(), ar.max(), per.min()-.005, act.min()-1))
    ok &= done.all() and act.min() > 100 and ar.max() < 1
    claim(5, ok, "Theorem 2 (linear tori, no elliptic orbit) is proved in proof.md. Tested here: a global simulation over T^2 finds no further "
          "orbit in the fibre class, long level orbits have action far above 1")

if __name__ == "__main__":
    rng = np.random.default_rng(7150)
    claim1(); claim2(rng); claim3(); claim4(); claim5(rng)
    good = len(OK) == 5 and all(OK.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
E
cd out; export OMP_NUM_THREADS=1; (command time -v python3 -I verify.py || true) > ../runs/v1.log 2>&1; grep -vE "^\s+(Page|Aver|Sig|Sock|File|Swap|Maj|Min|Inv|Vol|Exit|Perc|Sys)" ../runs/v1.log | tail -40; head -c 300 ../notes_literature.md
````

### TOOL RESULT  2027-01-01T11:29:45

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.14.0
Traceback (most recent call last):
    claim1(); claim2(rng); claim3(); claim4(); claim5(rng)
    ^^^^^^^^
    good &= sp.simplify((sp.diff(M, t) - J*A*M).rewrite(sp.exp)).expand() == sp.zeros(2, 2)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'MutableDenseMatrix' object has no attribute 'rewrite'
Command exited with non-zero status 1
	Command being timed: "python3 -I verify.py"
	User time (seconds): 1.07
	Elapsed (wall clock) time (h:mm:ss or m:ss): 0:01.14
	Maximum resident set size (kbytes): 83236
The search for earlier work is still running. It started at the same time as this session (2027-01-01 11:23 UTC) and takes 5 to 10 minutes.

This file is replaced by its report as soon as it ends. Until then start with the main route of the plan, and do not wait for it.
Read this file again after ab
````

### TOOL CALL Bash  2027-01-01T11:29:50

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace("sp.simplify((sp.diff(M, t) - J*A*M).rewrite(sp.exp)).expand() == sp.zeros(2, 2)","all(sp.simplify(sp.expand(v.rewrite(sp.exp))) == 0 for v in sp.diff(M, t) - J*A*M)")
open('verify.py','w').write(s)
E
(time python3 -I verify.py) > ../runs/v1.log 2>&1; tail -40 ../runs/v1.log; head -c 300 ../notes_literature.md
````

### TOOL RESULT  2027-01-01T11:30:06

````
CLAIM 1: PASS  exact identities: Reeb field of beta/K for an arbitrary function K, n=1,2,3 (6+10+14 expressions vanish), angular speed and saddle identities, doubled return map has trace -2cosh(c)
    rational bounds, n=1..8: angle per fibre turn in [0.357 eps, 3.149], |theta'-1| <= 0.0007, saddle rate >= 0.378 eps
    numerical orbits over one fibre turn: 1760 starts, 11 sign patterns, observed angle in [0.980 eps, 3.142]
    negative control (centre turned by 2.4 pi): extra closed orbits found = True
CLAIM 2: PASS  tube lemma: all inequalities hold in rational arithmetic for n=1..8 with explicit parameters, numerical orbits agree, the control with too much rotation fails as it must
    19 sign patterns: index = sum of signs, characteristic polynomial error <= 1.3e-09
    n=1 centre is hyperbolic: True | controls: without resonant term elliptic: True | with a Z_2-invariant term elliptic: True
CLAIM 3: PASS  return map at each centre has multipliers -exp(+-2 eta/kappa) in elliptic planes and exp(+-eps/kappa) in saddle planes, index in [-n,n] by a spectral count, both controls (eta=0, symmetric term) come out elliptic
CLAIM 4: PASS  Theorem 1 (bounded primitive, all orbits hyperbolic) is proved in proof.md. Tested here: normal forms of all Morse indices for n<=12 (index of the fibre orbit = n-k), bounded primitive of the hyperbolic area form, the constant in T<=2
    M over T^2, 4600 starts: displacement over one turn / distance to the critical points >= 0.41 eps
    level curves: 74 of 74 closed, areas in [0.003, 0.455], least period 6.28/eps, least action 1255 (must exceed 1)
CLAIM 5: PASS  Theorem 2 (linear tori, no elliptic orbit) is proved in proof.md. Tested here: a global simulation over T^2 finds no further orbit in the fibre class, long level orbits have action far above 1
ALL CLAIMS PASS

real	0m16.328s
user	0m15.264s
sys	0m1.047s
The search for earlier work is still running. It started at the same time as this session (2027-01-01 11:23 UTC) and takes 5 to 10 minutes.

This file is replaced by its report as soon as it ends. Until then start with the main route of the plan, and do not wait for it.
Read this file again after ab
````

### TOOL CALL Bash  2027-01-01T11:32:25

````
command:
cd /WORK/out; cat > proof.md <<'E'
# Smooth contact forms under (H2) without elliptic orbits in the fibre class

## 1. Statement

Conventions. $(M^{2n+1},\xi)$ is Boothby-Wang over the closed connected symplectic manifold $(N^{2n},\omega)$, with projection $\pi$. The form $\beta$ has Reeb flow $R_\beta$ generating the free circle action. We scale $\beta$ and $\omega$ so that simple orbits of $R_\beta$ have period 1. Then $d\beta=\pi^*\omega$ and $[\omega]$ is integral. The fibre class is $a$ and $\varphi$ is a fibre. "Elliptic" means that all multipliers of the linearized return map on $\xi$ lie on the unit circle. "Hyperbolic" means that none does. (H2) says: $\omega$ vanishes on $\pi_2(N)$ and $\pi_1(N)$ is torsion-free. The base satisfies $c_1(TN)=\lambda\omega$.

We say that $\omega$ has a *bounded primitive* if its lift to the universal cover of $N$ equals $d\tilde\sigma$ with $\sup|\tilde\sigma|<\infty$ for the lifted metric.

**Theorem 1.** Assume (H2), $c_1(TN)=\lambda\omega$, and that $\omega$ has a bounded primitive. Then $\xi$ is supported by a $C^\infty$ contact form $\alpha$ with these properties. It has finitely many closed orbits in class $a$. All of them are non-degenerate and hyperbolic. Each of them satisfies $|\mu_{CZ}(\gamma)-\mu_{RS}(\varphi)|\le n$.

**Theorem 2.** Let $N=T^{2n}$ with a symplectic form that is linear in suitable coordinates. Then $\xi$ is supported by a $C^\infty$ contact form $\alpha$ with these properties. It has finitely many closed orbits in class $a$. All of them are non-degenerate and none is elliptic. Each of them satisfies $|\mu_{CZ}(\gamma)-\mu_{RS}(\varphi)|\le n$. For $n=1$ all of them are hyperbolic.

**Corollary 3.** (a) For every $n\ge1$ there are Boothby-Wang manifolds of dimension $2n+1$ with (H2) to which Theorem 1 applies. (b) For $n=1$ every Boothby-Wang manifold with (H2) carries a smooth supporting form that satisfies the index hypothesis and whose closed orbits in class $a$ are all hyperbolic.

For a non-degenerate orbit $\mu_{CZ}^+=\mu_{CZ}$. So every form above satisfies the hypothesis $\mu_{CZ}^+(\gamma)\le\mu_{RS}(\varphi)+n$ of case (H2), and it has no elliptic closed orbit in class $a$. The question "must $\alpha$ have such an orbit" under "either (H1) or (H2)" therefore has the answer **No**. Nothing is claimed about case (H1).

*Proof of Corollary 3 from the theorems.* (a) Let $\Sigma$ be a closed surface of genus $h\ge2$, with an area form $\omega_0$ of total area $2h-2$, and $N=\Sigma^n$ with the sum $\omega$ of the pulled back forms. Then $[\omega]$ is integral, so a circle bundle with a connection form $\beta$, $d\beta=\pi^*\omega$, exists. We have $c_1(TN)=-[\omega]$, so $\lambda=-1$. The universal cover is contractible, so $\pi_2(N)=0$, and $\pi_1(N)$ is torsion-free. The form $\omega_0$ equals $c\,\omega_{hyp}+d\sigma_0$ with a constant $c$ and a 1-form $\sigma_0$ on $\Sigma$, because $H^2(\Sigma;\mathbb R)$ is one-dimensional. On the upper half plane $\omega_{hyp}=dx\wedge dy/y^2=d(dx/y)$ and $|dx/y|=1$. So $c\,dx/y+\tilde\sigma_0$ is a bounded primitive of $\tilde\omega_0$. Sums of such primitives are bounded on the product.
(b) For $n=1$ the base is a closed oriented surface. The sphere violates (H2), since $\omega$ is non-zero on $\pi_2(S^2)$. For genus at least 2 the argument in (a) gives a bounded primitive for every area form, and Theorem 1 applies. For genus 1, Moser's theorem gives coordinates in which the area form is linear, and Theorem 2 applies. $\square$

## 2. Preliminaries

**Lemma 0 (the class $a$).** Under (H2) the class $a$ is central of infinite order in $\pi_1(M)$. A closed curve $\gamma$ freely homotopic to $\varphi^k$ is in class $a$ only if $k=1$. If $\gamma$ is in class $a$, then $\bar\gamma=\pi\circ\gamma$ is contractible, and for every disc $D\to N$ bounding $\bar\gamma$
$$\int_\gamma\beta-\int_D\omega=1.\qquad(1)$$

*Proof.* In the homotopy sequence $\pi_2(N)\to\pi_1(S^1)=\mathbb Z\to\pi_1(M)\to\pi_1(N)$ the first map is, up to sign, the integral of $\omega$. It is zero, so $a$ has infinite order. The circle action makes $a$ commute with every loop, so $a$ is central and its conjugacy class is $\{a\}$. If $a^k$ is conjugate to $a$ then $a^{k-1}=1$ and $k=1$. The projection of $\varphi$ is a constant, so $\bar\gamma$ is contractible. Over $D$ the pulled back bundle is trivial, $\beta=d\theta+\tau$ with $d\tau=\omega$. So $\int_\gamma\beta-\int_D\omega=\int_\gamma d\theta=k$, where $\gamma$ is homotopic to $\varphi^k$. Hence $k=1$. $\square$

**The cut-off.** Let $f(t)=e^{-1/t}$ for $t>0$ and $f(t)=0$ for $t\le0$. Put $u=(s-\frac14)/\frac34$ and $b(s)=f(1-u)/(f(u)+f(1-u))$. Then $b$ is smooth and non-increasing on $[0,\infty)$, $b=1$ on $[0,\frac14]$ and $b=0$ on $[1,\infty)$.

**Lemma 1.** $|b'|\le B:=11$.

*Proof.* For $0<u<1$ we have $b=1/(1+e^{h})$ with $h=\frac1{1-u}-\frac1u$. So $|db/du|=h'\,b(1-b)\le h'e^{-|h|}$ with $h'=\frac1{(1-u)^2}+\frac1{u^2}$. By the symmetry $u\mapsto1-u$ let $u\le\frac12$ and $v=1/u\ge2$. Then $|h|\ge v-2$ and $h'\le v^2+4$. The function $(v^2+4)e^{2-v}$ has derivative $(2v-v^2-4)e^{2-v}<0$, so it is at most its value 8 at $v=2$. Hence $|b'|\le\frac43\cdot8<11$. $\square$

Put $m=\int_0^\infty b\in[\frac14,1]$ and $G_\delta(I)=-\delta\int_{I/\delta}^\infty b(s)\,ds$ for $\delta>0$. Then $G_\delta'=b(I/\delta)$, $-\delta\le-\delta m\le G_\delta\le0$, $G_\delta=0$ for $I\ge\delta$, and $G_\delta(I)=I-\delta m$ for $I\le\delta/4$.

**Reeb fields.** For a smooth $K>0$ on $M$ let $\alpha=\beta/K$. It supports $\xi$.

**Lemma 2.** (a) $R_\alpha=K R_\beta+X$, where $X\in\xi$ and $i_Xd\beta=-dK$ on $\xi$.
(b) Let $\beta=d\theta+\frac12\sum_j(x_jdy_j-y_jdx_j)$ on (ball)$\times\mathbb R/\mathbb Z$. Write $z_j=(x_j,y_j)$, $I_j=|z_j|^2/2$, and $\nabla_j$ for the gradient in $z_j$. Along the flow
$$\dot\theta=K-\tfrac12\textstyle\sum_jz_j\cdot\nabla_jK,\qquad x_j\dot y_j-y_j\dot x_j=z_j\cdot\nabla_jK,\qquad \frac{d}{dt}(x_jy_j)=x_j\partial_{x_j}K-y_j\partial_{y_j}K+x_jy_j\,\partial_\theta K.$$

*Proof.* (a) Let $R$ be the right side. Then $\alpha(R)=1$. On all vectors $i_Xd\beta=-dK+dK(R_\beta)\beta$. From $d\alpha=K^{-1}d\beta-K^{-2}dK\wedge\beta$ we get $i_Rd\alpha=K^{-1}(i_Xd\beta+dK)-K^{-2}dK(R)\beta=K^{-1}dK(R_\beta)\beta-K^{-2}dK(R)\beta$. Also $dK(R)=K\,dK(R_\beta)+dK(X)$, and $dK(X)=-d\beta(X,X)+dK(R_\beta)\beta(X)=0$. So $i_Rd\alpha=0$.
(b) The fields $e_{x_j}=\partial_{x_j}+\frac{y_j}2\partial_\theta$ and $e_{y_j}=\partial_{y_j}-\frac{x_j}2\partial_\theta$ span $\xi$ and $d\beta=\sum dx_j\wedge dy_j$. So $X=\sum(-e_{y_j}K)e_{x_j}+(e_{x_j}K)e_{y_j}$. Hence $\dot x_j=-\partial_{y_j}K+\frac{x_j}2\partial_\theta K$ and $\dot y_j=\partial_{x_j}K+\frac{y_j}2\partial_\theta K$. Also $\dot\theta=K+\sum\frac12(y_j\dot x_j-x_j\dot y_j)$. Inserting gives the three formulas. $\square$

**Lemma 3 (short periods).** Let $Y$ be a smooth vector field on a closed manifold $N$. There is $L<\infty$ such that for every $\varepsilon>0$ each non-constant periodic orbit of $\varepsilon Y$ has period at least $2\pi/(\varepsilon L)$.

*Proof.* Embed $N$ in some $\mathbb R^m$ and let $L>0$ be an upper bound of the norm of the derivative of $Y:N\to\mathbb R^m$ on unit tangent vectors. Let $u$ be a non-constant orbit of $\varepsilon Y$ with period $\tau$, and $v=\dot u$. Then $v$ has mean zero and $|\dot v|\le\varepsilon L|v|$. Wirtinger's inequality gives $\int_0^\tau|v|^2\le(\tau/2\pi)^2\int_0^\tau|\dot v|^2\le(\tau\varepsilon L/2\pi)^2\int_0^\tau|v|^2$. Since $v\ne0$, $\tau\ge2\pi/(\varepsilon L)$. $\square$

**Lemma 4 (normal form).** Let $H$ be a Morse function on $N$ and $p$ a critical point of index $k$. Fix a Darboux chart centred at $p$, a quadratic form $Q$ of index $k$ that is non-degenerate, and a neighbourhood $W$ of $p$. There is a Morse function that equals $H$ outside $W$, has the same critical points with the same values, and equals $H(p)+Q$ near $p$ in the chart.

*Proof.* By the Morse lemma and a linear change there is a chart $\psi$ at $p$ with $H=H(p)+Q\circ\psi$ near $p$. A reflection in $O(Q)$ has determinant $-1$, so we may take $\psi$ with the same orientation as the Darboux chart $\phi$. By the uniqueness of embedded discs up to isotopy there is a diffeomorphism $\Psi$ of $N$, supported in $W$, with $\Psi(p)=p$ and $\psi\circ\Psi=\phi$ near $p$. Take $H\circ\Psi$. $\square$

## 3. The tube

Let $E\sqcup S=\{1,\dots,n\}$ be a partition with $E\neq\emptyset$ or $E=\emptyset$, and let $s_j\in\{1,-1\}$ for $j\in E$. Fix $\rho>0$. Let $V=\{\sum I_j\le4\rho\}$ and $U=\{\sum I_j\le2\rho\}$ in $\mathbb R^{2n}$. On $V\times\mathbb R/\mathbb Z$ with the form $\beta$ of Lemma 2(b) let
$$K_0=\kappa_0+\varepsilon\Big(\sum_{j\in E}s_jI_j+\sum_{j\in S}Q_j\Big),\qquad Q_j=\tfrac12(x_j^2-y_j^2),$$
where $\kappa_0=1+\varepsilon c$ and $|c|\le h_0$. Put $\rho_j=\sum_{i\ne j}I_i$, $\sigma=\sum_{j\in E}s_j$ and
$$K=K_0+g\sum_{j\in E}s_jG_\delta(I_j)\,b(\rho_j/\rho)+\eta\,b\Big(\frac{\sum_iI_i}\rho\Big)\sum_{j\in E}\mathrm{Re}\big(e^{-2\pi is_j\theta}z_j^2\big),\qquad g=\frac{\pi\kappa_0-\varepsilon}{1+\pi\delta m\sigma}.$$
In the last sum $z_j=x_j+iy_j$. The function $K$ is smooth. For $n=1$ we have $\rho_1=0$ and $b(\rho_1/\rho)=1$. The parameters are restricted by

- (S1) $\varepsilon(h_0+9\rho+1)\le\frac1{100}$,
- (S2) $\delta\le\min\{\rho/2,\ \frac1{800n},\ \frac{\varepsilon\rho}{8nB}\}$,
- (S3) $0<\eta(2+2B+2\pi\rho)\le\varepsilon/4$.

The perturbation $K-K_0$ vanishes outside $\{\sum I_j\le\rho+\delta\}\subset\{\sum I_j\le\frac32\rho\}$. Indeed $G_\delta(I_j)b(\rho_j/\rho)\neq0$ forces $I_j<\delta$ and $\rho_j<\rho$.

**Lemma 5.** Under (S1) to (S3) the following holds on $V\times\mathbb R/\mathbb Z$.
(a) $0<g\le4$, $|K-1|\le\frac1{50}$ and $|\dot\theta-1|\le\frac1{50}$.
(b) For $j\in E$ and $z_j\ne0$ the angular speed $\omega_j$ of $z_j$ satisfies $\frac\varepsilon4\le s_j\omega_j\le\frac72\varepsilon+g$, and $0<s_j\omega_j/\dot\theta<2\pi$.
(c) For $j\in S$ we have $\frac d{dt}(x_jy_j)\ge\frac\varepsilon4|z_j|^2$.
(d) The set $\{z_j=0\}$ is invariant for every $j$.
(e) The only closed orbit that stays in $V\times\mathbb R/\mathbb Z$ and winds once in the $\theta$-direction is the central fibre $\{z=0\}$.

*Proof.* First bound of $g$. By (S1), $0.99\le\kappa_0\le1.01$ and $\varepsilon\le0.01$. By (S2), $\pi\delta m|\sigma|\le\pi/800<0.01$. So $0<g\le1.01\pi/0.99<4$.

Derivatives in an elliptic plane. Let $j\in E$. Apart from the $\eta$-term, $K$ depends on $z_j$ only through $I_j$, and its derivative in $I_j$ is
$$w_j=s_j\big(\varepsilon+g\,b(I_j/\delta)b(\rho_j/\rho)\big)+r_j,\qquad r_j=\frac g\rho\sum_{i\in E,i\ne j}s_iG_\delta(I_i)b'(\rho_i/\rho).$$
Here $|r_j|\le4n\delta B/\rho\le\varepsilon/2$ by (S2). For $j\in S$ the same terms give $\nabla_jK=\varepsilon(x_j,-y_j)+r_jz_j$ plus the $\eta$-term, with the same bound for $r_j$.

The $\eta$-term. Let $q$ denote it. On its support $\sum I_i\le\rho$, so $|\sum_{E}\mathrm{Re}(\cdot)|\le\sum|z_i|^2\le2\rho$ and $|q|\le2\rho\eta$. For $j\in E$,
$$|z_j\cdot\nabla_jq|\le2\eta|z_j|^2+\eta\frac B\rho|z_j|^2\cdot2\rho=\eta(2+2B)|z_j|^2\le\tfrac\varepsilon4|z_j|^2 .$$
For $j\in S$ only the cut-off depends on $z_j$. So $|x_j\partial_{x_j}q-y_j\partial_{y_j}q|$ and $|z_j\cdot\nabla_jq|$ are at most $2B\eta|z_j|^2$. Finally $|\partial_\theta K|=|\partial_\theta q|\le2\pi\eta\cdot2\rho$.

(b), first part. By Lemma 2 the angular speed is $\omega_j=z_j\cdot\nabla_jK/|z_j|^2=w_j+z_j\cdot\nabla_jq/|z_j|^2$. So $s_j\omega_j\ge\varepsilon-\frac\varepsilon2-\frac\varepsilon4$ and $s_j\omega_j\le\varepsilon+g+\frac\varepsilon2+\frac\varepsilon4$.

(a) We have $|K-1|\le\varepsilon|c|+4\rho\varepsilon+g n\delta+2\rho\eta$. This uses $|K_0-\kappa_0|\le\varepsilon\sum I_j\le4\rho\varepsilon$. By Lemma 2, $\dot\theta=K-\frac12\sum z_j\cdot\nabla_jK$. For $j\in E$ the bound above gives $\frac12|z_j\cdot\nabla_jK|\le I_j\big(\frac74\varepsilon\big)+gI_jb(I_j/\delta)\le\frac74\varepsilon I_j+4\delta$. For $j\in S$ it gives $\frac12|z_j\cdot\nabla_jK|\le\frac74\varepsilon I_j$. The terms with $\kappa_0$ and $K_0-\kappa_0$ and the sum over $j$ add up to
$$|\dot\theta-1|\le\varepsilon h_0+4\rho\varepsilon+4n\delta+2\rho\eta+7\rho\varepsilon+4n\delta .$$
Here $8n\delta\le\frac1{100}$. By (S3) $2\rho\eta\le\frac{2\rho\varepsilon}{4\cdot24}\le\rho\varepsilon$. So the right side is at most $\varepsilon(h_0+12\rho)+\frac1{100}$, and $\varepsilon(h_0+12\rho)\le\frac43\varepsilon(h_0+9\rho)\le\frac4{300}$. This gives $\frac{7}{300}$, slightly more than $\frac1{50}$, so we use a better count. The linear terms of $K_0$ cancel in part: $K_0-\frac12\sum z_j\cdot\nabla_jK_0=\kappa_0$, because $K_0-\kappa_0$ is homogeneous of degree 2. The remaining part of $\frac12\sum z_j\cdot\nabla_jK$ is at most $\sum_jI_j(\frac\varepsilon2+\frac\varepsilon4)+4n\delta\le3\rho\varepsilon+4n\delta$. So
$$|\dot\theta-1|\le\varepsilon h_0+4n\delta+2\rho\eta+3\rho\varepsilon+4n\delta\le\varepsilon(h_0+4\rho)+8n\delta\le\tfrac1{50}.$$
In the same way $|K-1|\le\varepsilon(h_0+5\rho)+4n\delta\le\frac1{50}$.

(b), second part. $s_j\omega_j/\dot\theta\le(\frac72\cdot0.01+1.01\pi/0.99)/0.98<3.4<2\pi$, and it is positive.

(c) By Lemma 2, $\frac d{dt}(x_jy_j)=\varepsilon(x_j^2+y_j^2)+r_j(x_j^2-y_j^2)+(x_j\partial_{x_j}q-y_j\partial_{y_j}q)+x_jy_j\partial_\theta q$. With $|x_jy_j|\le\frac12|z_j|^2$ this is at least $(\varepsilon-\frac\varepsilon2-2B\eta-2\pi\eta\rho)|z_j|^2\ge\frac\varepsilon4|z_j|^2$.

(d) Where $z_j=0$ we have $\nabla_jK=0$, because $K$ is a smooth function of $I_j$, $Q_j$ and $\mathrm{Re}(e^{-2\pi is_j\theta}z_j^2)$ and of the other variables. So $\dot z_j=0$ there by the formulas in the proof of Lemma 2(b).

(e) The central fibre is an orbit by (d). Let $\gamma$ be a closed orbit as in (e) with $z_j\not\equiv0$ for some $j$. By (d) $z_j$ never vanishes. If $j\in S$, then $x_jy_j$ is periodic and strictly increasing by (c), a contradiction. If $j\in E$, then the total angle of $z_j$ along $\gamma$ is a multiple of $2\pi$. It equals $\int_0^1(\omega_j/\dot\theta)\,d\theta$, whose absolute value lies strictly between 0 and $2\pi$ by (b), a contradiction. $\square$

**Lemma 6 (the centre).** Let $\kappa=K|_{z=0}$. The linearized return map of the central fibre is a direct sum over the planes. In a plane $j\in E$ its eigenvalues are $-e^{2\eta/\kappa}$ and $-e^{-2\eta/\kappa}$. In a plane $j\in S$ they are $e^{\varepsilon/\kappa}$ and $e^{-\varepsilon/\kappa}$. So the central fibre is hyperbolic and non-degenerate. In the circle-invariant trivialization of $\xi$ its index is $\mu_{CZ}=\sigma=\sum_{j\in E}s_j\in[-n,n]$.

*Proof.* Near $z=0$ all cut-offs are 1 and $G_\delta(I)=I-\delta m$. So $\kappa=\kappa_0-g\delta m\sigma$, and by the choice of $g$
$$\varepsilon+g=\pi\kappa .$$
Hence near 0 we have $K=\kappa+\pi\kappa\sum_Es_jI_j+\varepsilon\sum_SQ_j+\eta\sum_E\mathrm{Re}(e^{-2\pi is_j\theta}z_j^2)$. To first order in $z$ we have $\dot\theta=\kappa$ and $\dot z_j=i\nabla_jK$. With $\theta\in[0,1]$ as the time this reads
$$\frac{dz_j}{d\theta}=i\pi s_jz_j+i\frac{2\eta}\kappa e^{2\pi is_j\theta}\bar z_j\quad(j\in E),\qquad \frac{dz_j}{d\theta}=\frac{i\varepsilon}\kappa\bar z_j\quad(j\in S).$$
For $j\in E$ put $z_j=e^{i\pi s_j\theta}u$. Then $u'=ic\bar u$ with $c=2\eta/\kappa$, that is, $u_1'=cu_2$ and $u_2'=cu_1$. So $z_j(1)=-u(1)$, and the return map is $-\begin{pmatrix}\cosh c&\sinh c\\ \sinh c&\cosh c\end{pmatrix}$, with eigenvalues $-e^{\pm c}$. For $j\in S$ the same computation without rotation gives $e^{\pm\varepsilon/\kappa}$.

On the central fibre $K=\kappa$ is constant and $dK=0$. So $d\alpha=d\beta/\kappa$ on $\xi$ there, and the linear flow is a path $\Gamma$ of symplectic matrices for $\sum dx_j\wedge dy_j$. It is generated by $J_0A(\theta)$ with the symmetric matrix $A$ given by the quadratic part of $K/\kappa$. Replace $c$ by $c'\in[0,c]$ in all planes $j\in E$. The end points keep the eigenvalues $-e^{\pm c'}\ne1$, so the path stays non-degenerate and the index does not change. At $c'=0$ the matrix $A$ is constant, with eigenvalues $\pi s_j$ (twice) for $j\in E$ and $\pm\varepsilon/\kappa$ for $j\in S$. All of them are non-zero and smaller than $2\pi$ in absolute value. By the signature property $\mu_{CZ}=\frac12\mathrm{Sign}(A)=\sum_Es_j$. (With the opposite sign convention for $J_0$ the index changes sign. The bound $|\mu_{CZ}|\le n$ is the same.) $\square$

**Index of the fibre.** In the circle-invariant trivialization of $\xi$ over a fibre the linearized flow of $R_\beta$ is the identity. So $\mu_{RS}(\varphi)=0$. Fibres over different points are homotopic through fibres, and the invariant trivializations correspond under this homotopy. So all indices of fibres over critical points may be computed in the invariant trivialization and compared with $\mu_{RS}(\varphi)=0$.

## 4. Proof of Theorem 1

*Choice of $H$.* Let $H$ be a Morse function on $N$. Let $p$ be a critical point of index $k$. Put $|S_p|=\min(k,2n-k)$. Let the other $n-|S_p|$ planes form $E_p$, with all $s_j=1$ if $k\le n$ and all $s_j=-1$ if $k>n$. The form $\sum_{E_p}s_jI_j+\sum_{S_p}Q_j$ has index $k$: for $k\le n$ there are $k$ saddle planes with one negative direction each, and for $k>n$ the index is $(2n-k)+2(k-n)=k$. By Lemma 4 we may assume that $H$ has this form, plus the constant $H(p)$, in a Darboux chart at each critical point $p$. Choose $\rho>0$ so small that the sets $V_p=\{\sum I_j\le4\rho\}$ are disjoint and lie in these charts. Let $U_p=\{\sum I_j\le2\rho\}$. Let $h_0=\max|H|$. Over $V_p$ the bundle is trivial, and the fibre coordinate can be chosen with $\beta=d\theta+\frac12\sum(x_jdy_j-y_jdx_j)$, since both sides differ by a closed form on a ball.

*Definition of $\alpha$.* Let $K=1+\varepsilon H$ outside $\bigcup\pi^{-1}(V_p)$ and let $K$ be given by Section 3 in each $\pi^{-1}(V_p)$, with the same $\varepsilon,\delta,\eta$. The perturbations vanish near the boundary of $\pi^{-1}(U_p)$ and outside it, so $K$ is smooth. Let $\alpha=\beta/K$.

*Choice of parameters.* Fix a metric on $N$. Let $\bar X$ be the projection of $X$ to $TN$ and $\mu=\sup|\bar X|$. By Lemma 2(a), $\mu\le C\sup|dK|_\xi|$ with $C=C(N,\omega)$. In $V_p$, with Euclidean norms, $K-1-\varepsilon H$ has these horizontal derivatives. The $g$-terms contribute at most $4n\big(\sqrt{2\delta}+\delta B\sqrt{2/\rho}\big)$, since $|\nabla I_j|=|z_j|\le\sqrt{2\delta}$ where $G_\delta'(I_j)\ne0$, and $|\nabla\rho_j|\le\sqrt{2\rho}$ where $b'(\rho_j/\rho)\neq0$. The $\eta$-term contributes at most $\eta\sqrt{2\rho}\,(2+2B+2\pi\rho)$, where the last summand comes from $\frac12|z|\,|\partial_\theta K|$. So for fixed $\rho$ we have $\mu\to0$ as $\varepsilon,\delta,\eta\to0$. Let $d_0>0$ be smaller than the distance from $U_p$ to the complement of $V_p$, for all $p$. Let $L$ be the constant of Lemma 3 for the Hamiltonian field $Y$ of $H$, and let $C_\sigma=\sup|\tilde\sigma|$. Choose first $\varepsilon$, then $\delta$, then $\eta$ so small that (S1) to (S3) hold and
$$C_\sigma\mu\le\tfrac14,\qquad 2\mu<d_0,\qquad \varepsilon L<\pi .$$

*Orbits in class $a$ are short.* Let $\gamma$ be a closed orbit of $\alpha$ in class $a$ with period $T$. Here $\int_\gamma\beta=\int_0^TK\,dt\ge\frac34T$, by Lemma 5(a) in the tubes and by (S1) outside. By Lemma 0 $\bar\gamma$ bounds a disc $D$. It lifts to the universal cover, and $|\int_D\omega|=|\int_{\tilde\gamma}\tilde\sigma|\le C_\sigma\mu T\le\frac14T$. So (1) gives $1\ge\frac12T$, that is, $T\le2$. The length of $\bar\gamma$ is at most $2\mu<d_0$.

*Case 1: $\bar\gamma$ meets some $U_p$.* Then $\bar\gamma\subset V_p$. In $\pi^{-1}(V_p)$ the curve $\gamma$ is homotopic to $\varphi^k$, where $k$ is its winding number in $\theta$. By Lemma 0, $k=1$. By Lemma 5(e), $\gamma$ is the fibre over $p$.

*Case 2: $\bar\gamma$ meets no $U_p$.* Then $K=1+\varepsilon H$ along $\gamma$, and $\bar\gamma$ is an orbit of $\varepsilon Y$ of period $T\le2<2\pi/(\varepsilon L)$. By Lemma 3 it is constant. So it is a critical point of $H$ and lies in some $U_p$, a contradiction.

So the closed orbits in class $a$ are exactly the fibres over the critical points of $H$. By Lemma 6 each is non-degenerate and hyperbolic, with $|\mu_{CZ}-\mu_{RS}(\varphi)|\le n$. $\square$

The index at $p$ is $n-k$, where $k$ is the Morse index of $p$: it is $n-|S_p|=n-k$ for $k\le n$ and $-(n-(2n-k))=n-k$ for $k>n$.

## 5. Proof of Theorem 2

*Choice of $H$.* The class of a linear form $\omega$ on $T^{2n}$ is integral. So there is an integral basis in which $\omega=\sum_jd_j\,dx_j\wedge dy_j$ with positive integers $d_j$. Thus $T^{2n}$ is the symplectic product of tori $T^2_j$ with area $d_j$. On $T^2_j$ take a Morse function $h_j$. By Lemma 4 we may assume that $h_j=\mathrm{const}+I$ near each minimum and $h_j=\mathrm{const}-I$ near each maximum, in a Darboux chart. The other critical points are saddles. Let $H=\sum_jh_j$. Its critical points are the points $p=(p_1,\dots,p_n)$ with $p_j$ critical for $h_j$. Let $P_E$ be the set of those $p$ for which every $p_j$ is an extremum. Near $p\in P_E$ we have $H=H(p)+\sum_js_jI_j$ with signs $s_j$. Choose $\rho$ such that the sets $V_p$, $p\in P_E$, are disjoint and lie in these product charts, and contain no other critical point. Let $h_0=\max|H|$.

*Definition of $\alpha$.* Let $K$ be given by Section 3 in $\pi^{-1}(V_p)$ for $p\in P_E$, with $S=\emptyset$, and let $K=1+\varepsilon H$ elsewhere. Let $\alpha=\beta/K$. Let $L$ be a constant that works in Lemma 3 for the Hamiltonian fields of all $h_j$. Let $\varepsilon$ satisfy (S1), $\varepsilon L<\pi$, $\varepsilon L\sum_jd_j\le\frac\pi2$, and $\frac{\varepsilon}{0.99}\|D^2h_j(p_j)\|<2\pi$ for all critical points $p_j$ and all $j$ (Hessian in a symplectic basis). Then choose $\delta$ and $\eta$ with (S2) and (S3).

*The tubes are invariant.* Near the boundary $\{\sum I_j=2\rho\}$ of $\pi^{-1}(U_p)$ we have $K=\kappa_0+\varepsilon\sum s_jI_j$. By Lemma 2(b) each $z_j$ moves on a circle there, so $\sum I_j$ is conserved. So $\pi^{-1}(U_p)$ and its complement are invariant.

*Orbits in a tube.* Let $\gamma$ be a closed orbit in class $a$ in $\pi^{-1}(U_p)$. Its winding number in $\theta$ is 1 by Lemma 0. By Lemma 5(e) it is the fibre over $p$.

*Orbits outside the tubes.* Let $\gamma$ be a closed orbit in class $a$ with period $T$ outside all $\pi^{-1}(U_p)$. There $K=1+\varepsilon H$, and it is constant along $\gamma$ and at least $\frac34$. The projection $\bar\gamma$ is contractible. Its component $\bar\gamma_j$ in $T^2_j$ is a contractible closed orbit of $\varepsilon Y_j$ with period $T$, where $Y_j$ is the Hamiltonian field of $h_j$. If it is not constant, it runs $m_j\ge1$ times through an embedded circle $C_j$, with $T=m_j\tau_j$ and $\tau_j\ge2\pi/(\varepsilon L)$. The $m_j$-fold multiple of $C_j$ is contractible and $\pi_1(T^2)$ is torsion-free, so $C_j$ is contractible. An embedded contractible circle in $T^2$ bounds an embedded disc, whose area is at most $d_j$. So the area $A_j$ of a disc that bounds $\bar\gamma_j$ satisfies $|A_j|\le m_jd_j\le d_jT\varepsilon L/(2\pi)$. This also holds for constant components, where $A_j=0$. The value does not depend on the disc, since $\pi_2=0$. So (1) gives
$$1=KT-\sum_jA_j\ge\tfrac34T-\frac{\varepsilon L\sum d_j}{2\pi}T\ge\tfrac12T .$$
Hence $T\le2<2\pi/(\varepsilon L)$. By Lemma 3 every component is constant. So $\gamma$ is the fibre over a critical point $p$ of $H$, traversed once, and $p\notin P_E$.

*Multipliers and indices.* At $p\in P_E$ Lemma 6 applies. The fibre has the multipliers $-e^{\pm2\eta/\kappa}$ in every plane, so it is hyperbolic. At $p\notin P_E$ the linear flow over one turn is $\exp(\frac\varepsilon\kappa J_0A\,\theta)$, $\theta\in[0,1]$, with $\kappa=1+\varepsilon H(p)$ and $A=\bigoplus_jD^2h_j(p_j)$. All eigenvalues of $\frac\varepsilon\kappa A$ are non-zero and smaller than $2\pi$ in absolute value. So the index is $\frac12\mathrm{Sign}(A)\in[-n,n]$. An eigenvalue 1 of the return map would need an eigenvalue of $\frac\varepsilon\kappa J_0A$ in $2\pi i\mathbb Z$. Zero is excluded because $A$ is invertible, and the others are excluded by the norm. So the orbit is non-degenerate. Some $p_j$ is a saddle of $h_j$. In this plane $\det D^2h_j(p_j)=-\nu^2<0$, so the eigenvalues of $J_0D^2h_j(p_j)$ are $\pm\nu$, and $e^{\pm\varepsilon\nu/\kappa}$ are multipliers off the unit circle. So the fibre is not elliptic. For $n=1$ these are all multipliers, and the fibre is hyperbolic. $\square$

## 6. Consistency with the theorems of Abreu and Macarini

*Theorem A* (arXiv:1411.2543, Section 2.2) gives an elliptic orbit in class $a$ if $\alpha$ is invariant under a non-trivial finite subgroup of the circle. The forms above are not invariant under any such subgroup. The factor $e^{-2\pi is_j\theta}$ changes under every shift $\theta\mapsto\theta+t_0$ with $0<t_0<1$. This is necessary: under a symmetry of order $m$ the return map at the centre would be an $m$-th power of a symplectic map, and for $m=2$, $n=1$ a matrix with eigenvalues $-e^{\pm c}$, $c>0$, has no real square root.

*Theorem B* (same section) has no symmetry hypothesis, but it assumes $\mu_{CZ}^+(\gamma^k)\le k\mu_{RS}(\varphi)+n$ for some $k>1$ and all $\gamma$ in class $a$. The forms of Theorem 1 violate this for every $k>1$. At a minimum of $H$ every plane has the index $+1$ with eigenvalues $-e^{\pm c}$. The $k$-th iterate of a negative hyperbolic plane with index 1 has index $k$. So $\mu_{CZ}(\gamma^k)=kn>n$.

## 7. What stays open

Case (H1) is not touched. In that case every closed orbit lies in class $a=0$, also every iterate. The perturbation in Section 3 creates elliptic orbits in class $2a$, which is harmless here and not harmless there. So the question for convex or dynamically convex smooth hypersurfaces and for pinched Finsler spheres remains open. Under (H2) with $n\ge2$ the theorems cover bases with a bounded primitive and linear tori. For other bases we have no bound for the area of long contractible Hamiltonian orbits by a multiple of their period, and we claim nothing.
E
head -c 6000 ../notes_literature.md
````

### TOOL RESULT  2027-01-01T11:32:25

````
[setup line removed]
Closest earlier result: Colin-Ghiggini-Honda, arXiv:1208.1074, Lemma 2.5.4 and Theorem 2.5.2 (restated as Theorem 2.0.2 of Bao-Honda, arXiv:1412.0276). Smooth C^1-small change of any contact form on a 3-manifold that makes all orbits of action < L hyperbolic.

# By source type
- Papers: the plan's local construction is published (see CLOSEST, Shibata 2612.21436 Lemma 4.1, Wang 2612.27827 Prop. 2.8). No paper found states the answer to PC-7150 for smooth forms.
- Citing papers: list_citing.py on 1411.2543 (33), 2106.10245 (10), 1412.0276 (26), 2612.21436 (0), 2612.27827 (0). For 2611.17542 the citing list FAILED. Web and OpenAlex searches were used instead. Nothing states the target.
- Public issues: none names PC-7150 or 1411.2543. #17840 (PC-1607) names 2612.21436, but by title it is about C^2 convex hypersurfaces. I read only its two comments, not its body.
- Theses: list_citing.py --thesis with four wordings (one returned 0), two web searches. Opened by word search: UFRJ thesis 2013 on magnetic trajectories (non-hyperbolic under pinching, the opposite direction). Seen by title only, not opened: Cambridge 2015 "The contact property for magnetic flows on surfaces", the Shon thesis on prequantization bundles (the search tool reported only its abstract readable), "The ECH of nontrivial circle bundles over Riemann surfaces" (2011).
- GitHub: three files of code_search.md opened (TianyuCodings PC-000701, SauersML claim page on Shibata, Grassmannian-Equidistribution 04-homoclinics). They only cite the C^2 papers or treat other problems. The remaining matches look unrelated by name and were not opened. One web search with "github" and a repository search: nothing.
- Zenodo and personal pages: four Zenodo API queries plus web searches with github.io, Zenodo, preprint, 2026. Nothing on the target. Record 25672319 is about existence of closed orbits, not ellipticity.
- NOT FOUND, IMPORTANT: Y. Wang, "Hyperbolic closed Reeb orbits on prequantization bundles", cited as "companion manuscript" [PB] in 2612.27827. Searched on the web, OpenAlex and Zenodo. Its Theorem A is announced in public (below). It may appear any day.

# Main target
Abstract statement: on a circle bundle over an aspherical-type base there is a smooth contact form, close to the connection form, whose closed
orbits that wind once around the fibre all have index in [-n, n] and none has all multipliers on the unit circle.
Local form: a smooth Hamiltonian on T x D, equal to a rotation near the boundary, whose time-one map has the centre as only fixed point, with multipliers -s, -1/s.

## What is public
1. 1208.1074 Sec. 2.5 (cache lines 425-580). Lemma 2.5.4 is steps 3 and 4 of Route A for n = 1: raise the rotation to pi near the core, add a small
   quadratic saddle, and no extra orbit with intersection number 1 appears. The proof and the remark after it (elliptic orbits appear only with number > 1)
   match the plan. Theorem 2.5.2 removes all elliptic orbits up to intersection number m. The function is smooth and C^1-close to 1.
2. 1412.0276 Theorem 2.0.2 (lines 263-325): the same on any closed 3-manifold, for all orbits of action < L. Lines 245-257 give the index:
   an elliptic orbit and its negative hyperbolic replacement both have index 2k+1.
   Consequence for n = 1 (my reading, not stated there and not proved here): apply it to beta/(1 + eps H) with L > 2. If class-a orbits stay short
   after the change, all of them are hyperbolic. What is left is the winding estimate (step 5) and the index count.
3. 2612.21436 Lemma 4.1, Steps 1-3 (lines 920-1055): smooth Hamiltonian, unique fixed point, multipliers -exp(+-sqrt(eta b)), by the rotating frame
   (w -> -phi^1(w)). Same trick as the plan. The boundary rotation there is a special irrational number, so small eps needs a check.
4. 2612.27827 Prop. 2.8 (lines 1144-1353): the same in every dimension 2d, smooth, one fixed point, hyperbolic in every plane.
   Stated for boundary frequencies in (3/4, 4/3), not for small eps. Thi
[... 2000 more characters cut ...]
````

### TOOL CALL WebSearch  2027-01-01T11:32:26

````
query:
counterexample elliptic closed Reeb orbit prequantization bundle symplectically aspherical no elliptic orbit dynamically convex smooth contact form symmetry assumption Abreu Macarini

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T11:32:27

````
query:
thesis OR Zenodo OR github.io "Boothby-Wang" Reeb flow "elliptic" closed orbit fibre class hyperbolic period doubling contact form surface higher genus example

mode:
standard
````

### TOOL CALL Bash  2027-01-01T11:32:29

````
command:
cd /WORK; T=/TOOLS; (timeout 110 python3 -I $T/list_citing.py 1411.2543 --grep elliptic,prequanti,Boothby,hyperbolic 2>&1 | cut -c1-220 | head -60) & (timeout 110 python3 -I $T/list_citing.py 2612.21436 --grep elliptic,hyperbolic,smooth 2>&1 | cut -c1-220 | head -20 > runs/cit2.log) & wait; cat runs/cit2.log; python3 -I $T/list_issues.py PC-7150 | head
````

### TOOL RESULT  2027-01-01T11:32:32

````
Web search results for query: "counterexample elliptic closed Reeb orbit prequantization bundle symplectically aspherical no elliptic orbit dynamically convex smooth contact form symmetry assumption Abreu Macarini"

Links: [{"title":"Two irrationally elliptic closed orbits of Reeb flows on the boundary of star-shaped domain in $\\mathbb{R}^{2n}$","url":"https://arxiv.org/pdf/2510.06597"},{"title":"Multiplicity of Closed Reeb Orbits on Prequantization Bundles","url":"https://arxiv.org/pdf/1703.04054"},{"title":"Linearized contact homology and closed Reeb orbits on prequantization bundles","url":"https://arxiv.org/pdf/2611.13119"},{"title":"Linearized contact homology and closed Reeb orbits on prequantization bundles","url":"https://arxiv.org/html/2611.13119v1"},{"title":"Multiplicity of closed Reeb orbits on prequantization bundles","url":"https://link.springer.com/content/pdf/10.1007/s11856-018-1769-y.pdf"},{"title":"Multiplicity of closed Reeb orbits on contact manifolds with periodic equivariant symplectic homology","url":"https://arxiv.org/pdf/2607.01219"},{"title":"Periodic orbits of non-degenerate lacunarycontact forms on prequantization bundles","url":"https://arxiv.org/html/2406.08462"},{"title":"Multiplicity Bounds for Contractible Closed Reeb Orbits on Prequantization Bundles","url":"https://arxiv.org/pdf/2610.24557"},{"title":"Periodic orbits of non-degenerate lacunary contact forms on prequantization bundles","url":"https://link.springer.com/article/10.1007/s00029-026-01169-3"},{"title":"Periodic orbits of non-degenerate lacunary contact forms on prequantization bundles","url":"https://www.researchgate.net/publication/381372983_Periodic_orbits_of_non-degenerate_lacunary_contact_forms_on_prequantization_bundles"}]

The search didn't turn up a source that directly states a counterexample of the kind you describe (a symplectically aspherical prequantization bundle with a smooth contact form, no elliptic closed Reeb orbit, and a symmetry assumption). The results do cover the surrounding literature.

- **Abreu–Macarini on dynamical convexity:** Their 2017 Math. Ann. paper is the source of the dynamical-convexity framework for elliptic orbits. Abreu-Macarini in [AM17] of 2017 investigated dynamically convex contact forms, yielding various multiplicity results.
- **Ginzburg–Gürel–Macarini on prequantization bundles:** Ginzburg, Gürel, and Macarini [26] proved that, under suitable topological and filling assumptions, every non-degenerate supporting contact form on a prequantization circle bundle carries at least two geometrically distinct contractible closed Reeb orbits.
- **Lacunary forms:** Abreu and Macarini show that every non-degenerate lacunary contact form on a suitable prequantization of a closed symplectic manifold B has precisely r_B contractible closed orbits, where r_B=dim H_*(B;ℚ).
- **Elliptic orbits in the literature:** A 2026 preprint notes that the construction in the proof of [AbM26b, Proposition 5] gives arbitrarily small nondegenerate perturbations whose simple closed Reeb orbits are precisely the fibers over B^(S^1) and all of whose closed orbits are elliptic. This concerns perturbations with elliptic orbits, so it is not a counterexample to elliptic-orbit existence.
- **Open gap:** One multiplicity paper states that for n ≥ 2, without imposing any non-degeneracy or index or action conditions, it is not even known whether there must exist more than one simple closed Reeb orbit.

Useful next steps: the 2017 Abreu–Macarini paper (arXiv:1411.2543) for the dynamical-convexity hypotheses, and the 2026 Abreu–Macarini preprint on equivariant symplectic homology (arXiv:2607.01219) for recent symmetry-based results. Neither was opened in this search, so I can't confirm from these results whether either contains the specific counterexample.


````

### TOOL RESULT  2027-01-01T11:32:33

````
Web search results for query: "thesis OR Zenodo OR github.io "Boothby-Wang" Reeb flow "elliptic" closed orbit fibre class hyperbolic period doubling contact form surface higher genus example"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2003.10155v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2003.10155.pdf"},{"title":"epub.ub.uni-muenchen.de","url":"https://epub.ub.uni-muenchen.de/75739/1/75739.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1407.1773v1"},{"title":"K-contact manifolds with minimal closed Reeb orbits","url":"https://arxiv.org/html/2406.10866v3"},{"title":"Rigid constellations of closed Reeb orbits","url":"https://arxiv.org/pdf/1612.01073"},{"title":"Reeb dynamics inspired by Katok's example in Finsler geometry","url":"https://arxiv.org/pdf/1705.08126"},{"title":"K-contact manifolds with minimal closed Reeb orbits","url":"https://arxiv.org/pdf/2406.10866"},{"title":"Lectures on controlled Reeb dynamics","url":"https://arxiv.org/pdf/1809.03293"},{"title":"Two closed orbits for non-degenerate Reeb flows","url":"https://arxiv.org/pdf/1903.06523"}]

My single search didn't turn up the specific thesis, Zenodo record, or github.io page you described, and nothing in the results addresses elliptic or hyperbolic closed orbits, period doubling, or higher-genus surface examples. The results do cover the general Boothby–Wang setting.

- **Kegel and Lange, "A Boothby–Wang theorem for Besse contact manifolds"** (arXiv 2003.10155, also in Arnold Mathematical Journal): This is the most relevant hit. It studies Besse contact forms, where every Reeb orbit is periodic, and uses an orbifold version of the Boothby–Wang correspondence to classify closed Besse 3-manifolds. By results of Sullivan and Wadsley, the Reeb flow of a Besse contact manifold is actually periodic itself.
- **Boothby–Wang fibres as orbits:** A lecture-notes result notes that the orbit starting at a lift of such a fixed point is simply a fibre of the Boothby–Wang bundle, usually multiply covered. This is the closest match to your "fibre class" wording, but it comes from a Hamiltonian-lifting context, not a higher-genus example.
- **Higher-genus example:** The only higher-genus result is Lange/related work on the twisted geodesic flow, which for a surface of genus at least two with a non-vanishing magnetic field, the twisted geodesic flow has infinitely many periodic orbits on every low energy level. It does not discuss elliptic or hyperbolic orbit types or period doubling.

If you need the thesis or the github.io/Zenodo material, a more targeted search (for example, by author name or a known title) would be the next step.


````

### TOOL RESULT  2027-01-01T11:32:39

````
== public issues that name 1411.2543: 0
== papers that cite 1411.2543: 33, 10 with elliptic/prequanti/boothby/hyperbolic
  2026-12-14  A strictly convex $C^2$ energy hypersurface in $\mathbb{R}^4$ without elliptic Reeb orbits  2612.21436
  2025-10-08  Two irrationally elliptic closed orbits of Reeb flows on the boundary of star-shaped domain in $\mathbb{R}^{2n}$  2510.06597
  2024-06-12  Periodic orbits of non-degenerate lacunary contact forms on prequantization bundles  2406.08462
  2023-09-17  Elliptic bindings and the first ECH spectrum for convex Reeb flows on lens spaces  2309.09133
  2023-05-10  Elliptic Reeb orbit on some real projective three-spaces via ECH  2305.06257
  2022-04-04  Existence of a positive hyperbolic orbit in the presence of an elliptic orbit in three-dimensional Reeb flows  2204.01277
  2022-01-01  Irrationally elliptic closed characteristics on compact convex hypersurfaces in R2  10.1016/j.jfa.2021.109269
  2018-08-09  Multiplicity of closed Reeb orbits on prequantization bundles  10.1007/s11856-018-1769-y
  2017-03-12  Multiplicity of closed Reeb orbits on prequantization bundles  1703.04054
  2015-05-11  Elliptic bindings for dynamically convex Reeb flows on the real projective three-space  1505.02713
[1]-  Done                    ( timeout 110 python3 -I $T/list_citing.py 1411.2543 --grep elliptic,prequanti,Boothby,hyperbolic 2>&1 | cut -c1-220 | head -60 )
[2]+  Done                    ( timeout 110 python3 -I $T/list_citing.py 2612.21436 --grep elliptic,hyperbolic,smooth 2>&1 | cut -c1-220 | head -20 > runs/cit2.log )
== public issues that name 2612.21436: 1
  #17840 2027-01-01  [PC-1607] Solution: Yes: the orbit carrying the min-max level c_N is irrationally elliptic (Assumption A, C^2 convex, n>=3)  type:solution,no-checker,accepted
== papers that cite 2612.21436: 0, 0 with elliptic/hyperbolic/smooth
0 issue(s) name PC-7150
````

### TOOL CALL Bash  2027-01-01T11:33:49

````
command:
cd /WORK; tail -c +6000 notes_literature.md | head -c 2500; T=/TOOLS; P=/PAPERS; ls $P | grep -E "1208.1074|1412.0276|2612.2"; for i in 1208.1074 1412.0276 2612.27827 2612.21436; do python3 -I $T/read_paper.py $i 2>/dev/null | head -4 | cut -c1-300; done; sed -n '500,582p' $P/1208.1074.txt | cut -c1-700
````

### TOOL RESULT  2027-01-01T11:33:49

````
ult better from [PB].
Risks: a reviewer may call the local step known, [PB] may become public, and (H1) stays open.
Search for [PB] again just before release.

# Process notes
- One slip: the abstract page of 2612.27827 was fetched from arxiv.org directly instead of through the paper cache (one request, for the author name).
- 2612.21428 ("Hyperbolic to infinitely many geodesics on spheres") could not be loaded by read_paper.py. Only its title was seen.
- Nothing was proved or computed here. The claim that n = 1 is close to a corollary is a reading of the cited theorems, not a checked proof.
1208.1074.txt
1412.0276.txt
2612.20133.txt
2612.20193.txt
2612.20601.txt
2612.20617.txt
2612.20770.txt
2612.20822.txt
2612.20911.txt
2612.21148.txt
2612.21428.pdf
2612.21436.txt
2612.21655.txt
2612.21879.txt
2612.22089.txt
2612.22142.txt
2612.22150.txt
2612.22151.txt
2612.22234.txt
2612.22293.txt
2612.22316.txt
2612.22317.txt
2612.22534.txt
2612.22596.txt
2612.22621.txt
2612.22737.txt
2612.22763.txt
2612.22877.txt
2612.22884.txt
2612.22949.txt
2612.23286.txt
2612.23365.pdf
2612.23487.txt
2612.23527.txt
2612.23592.txt
2612.23769.txt
2612.24117.txt
2612.24674.txt
2612.24724.txt
2612.24918.txt
2612.24922.txt
2612.24938.txt
2612.24949.txt
2612.24996.txt
2612.25013.txt
2612.25027.pdf
2612.25308.txt
2612.25533.txt
2612.25571.txt
2612.25647.txt
2612.25851.txt
2612.26557.txt
2612.26587.txt
2612.26626.txt
2612.26655.txt
2612.26677.txt
2612.26791.txt
2612.26834.txt
2612.27027.txt
2612.27138.txt
2612.27157.txt
2612.27180.txt
2612.27182.txt
2612.27193.txt
2612.27348.txt
2612.27482.txt
2612.27602.txt
2612.27808.txt
2612.27827.txt
2612.27862.txt
2612.27931.txt
2612.28015.txt
2612.28027.txt
2612.28059.txt
2612.28073.txt
2612.28149.txt
2612.28187.txt
2612.28216.txt
2612.28230.txt
2612.28304.txt
2612.28854.txt
2612.29297.txt
2612.29484.txt
2612.29500.txt
2612.29505.txt
2612.29569.txt
2612.29932.txt
cache file: /PAPERS/1208.1074.txt (8670 lines)
# The equivalence of Heegaard Floer homology and embedded contact homology via open book decompositions I

arXiv:1208.1074 (fetched 2027-01-01)
cache file: /PAPERS/1412.0276.txt (2923 lines)
# Definition of Cylindrical Contact Homology in dimension three

arXiv:1412.0276 (fetched 2027-01-01)
cache file: /PAPERS/2612.27827.txt (5083 lines)
# Hyperbolic periodic orbits and homoclinic dynamics on contact and Finsler spheres

arXiv:2612.27827 (fetched 2027-01-01)
cache file: /PAPERS/2612.21436.txt (1374 lines)
# A strictly convex $C^2$ energy hypersurface in $\mathbb{R}^4$ without elliptic Reeb orbits

arXiv:2612.21436 (fetched 2027-01-01)
$C_{\delta^{\prime}}(r)=\phi_{0}$ on $[\delta^{\prime},\delta]$.

Let $f_{1}:[0,\delta]\rightarrow(0,+\infty)$ be the smooth function

$f_{1}(r)=\exp\left(-\int_{\delta}^{r}{2sC_{\delta^{\prime}}(s)\over 1+C_{\delta^{\prime}}(s)s^{2}}ds\right).$

The function $f_{1}$ satisfies the following:

(1)

$f_{1}=f_{0}$ and $R_{f_{1}\alpha_{0}}=R_{f_{0}\alpha_{0}}$ for $r\in[\delta^{\prime},\delta]$;

(2)

$R_{f_{1}\alpha_{0}}\pitchfork D_{z}$ for all $z\in S^{1}$;

(3)

$\phi_{f_{1}\alpha_{0}}(r)=C_{\delta^{\prime}}(r)$ for all $r\in[0,\delta]$.

We compute that

(2.5.4)

${f_{1}(r)\over f_{0}(r)}=\exp\left(\int_{\delta}^{r}\left({2s\phi_{0}\over 1+\phi_{0}s^{2}}-{2sC_{\delta^{\prime}}(s)\over 1+C_{\delta^{\prime}}(s)s^{2}}\right)ds\right).$

By taking $\delta^{\prime}>0$ to be arbitrarily small, the absolute value of the integrand of Equation ( 2.5.4 ) can be made arbitrarily small. Hence $f_{1}(r)\approx f_{0}(r)$ for all $r\in[0,\delta]$, in view of (1). (Here $f\approx g$ means $|f-g|$ is bounded above by a continuous function of $\delta^{\prime}$ which approaches $0$ as $\delta^{\prime}\to 0$.)

Next we consider $\partial_{x}f_{i}={xf_{i}^{\prime}(r)\over r}$ and $\partial_{y}f_{i}={yf^{\prime}_{i}(r)\over r}$, where $r=\sqrt{x^{2}+y^{2}}$. We appeal to Equation ( 2.5.3 ) and write

$f_{1}^{\prime}(r)={2rf_{1}(r)\over 1+C_{\d
[... 4355 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:33:50

````
command:
cd /WORK; P=/PAPERS; sed -n '240,300p' $P/1412.0276.txt | cut -c1-700; echo =======; sed -n '180,292p' $P/2612.27827.txt | cut -c1-900; echo ====; sed -n '1144,1175p' $P/2612.27827.txt | cut -c1-700
````

### TOOL RESULT  2027-01-01T11:33:50

````
In this paper an “orbit” or “Reeb orbit” is a closed Reeb orbit, unless stated otherwise. Also, a Reeb orbit may be a multiple cover of a simple orbit.

In what follows, $M$ is a closed oriented $3$-manifold. Given a contact form $\alpha$ on $M$, we denote its Reeb vector field by $R_{\alpha}$. The $\alpha$ -action of an orbit $\gamma$ is given by $\mathcal{A}_{\alpha}(\gamma)=\int_{\gamma}\alpha$.

We first review the Conley-Zehnder index and the classification of Reeb orbits into three types: positive hyperbolic, negative hyperbolic, and elliptic. Let $\gamma$ be an orbit of $R_{\alpha}$ with $\alpha$-action $\ell$ and $\tau$ be a framing for $\xi$ along $\gamma$. The Conley-Zehnder index $\mu_{\tau}(\gamma)$ of $\gamma$ with respect to $\tau$ is given as follows: Let $\phi_{t}$, $t\in[0,\ell]$, be the time-$t$ flow of $R_{\alpha}$ and let $p$ be a point on $\gamma$. We consider the path $d\phi_{t}(p):\xi_{p}\stackrel{{\scriptstyle\sim}}{{\to}}\xi_{\phi_{t}(p)}$, $t\in[0,\ell]$, of $d\alpha$-symplectic linear maps and in particular the first return map $d\phi_{\ell}(p):\xi_{p}\stackre

(1)

If the eigenvalues of $d\phi_{\ell}(p)$ are positive real numbers and $d\phi_{t}(v)$ winds $k$ times around the origin with respect to $\tau$, where $v\not=0\in\xi_{p}$ is an eigenvector of $d\phi_{\ell}(p)$, then $\mu_{\tau}(\gamma)=2k$. Such an orbit $\gamma$ is positive hyperbolic .

(2)

If the eigenvalues are negative real numbers and $d\phi_{t}(v)$ winds $k$ and a half times around the origin with respect to $\tau$, where $v\not=0\in\xi_{p}$ is an eigenvector of $d\phi_{\ell}(p)$, then $\mu_{\tau}(\gamma)=2k+1$. Such an orbit $\gamma$ is negative hyperbolic .

(3)

If the eigenvalues are not real and $d\phi_{t}(w)$ winds between $k$ and $k+1$ times around the origin with respect to $\tau$ for any $w\not=0\in\xi_{p}$, then $\mu_{\tau}(\gamma)=2k+1$. Such an orbit $\gamma$ is elliptic .

The definition of $\mu_{\tau}(\gamma)$ is independent of the choice of $p$.

The starting point of the work is the following theorem:

###### Theorem 2.0.2 (Elimination of elliptic orbits) .

Let $\alpha$ be a nondegenerate contact form for $(M,\xi)$. Then for any finite $L>0$ and $\varepsilon>0$ there exists a smooth function $\varphi:M\rightarrow\mathbb{R}^{+}$ such that:

(1)

$\varphi$ is $\varepsilon$ -close to $1$ with respect to a fixed $C^{1}$ -norm;

(2)

all the orbits of $R_{\varphi\alpha}$ of $\varphi\alpha$ -action less than $L$ are hyperbolic;

(3)

each positive hyperbolic orbit $\gamma$ of $\varphi\alpha$ -action less than $L$ has a neighborhood $(\mathbb{R}/\mathbb{Z})\times D^{2}_{\delta_{0}}$ with coordinates $t,x,y$ such that

(a)

$D^{2}_{\delta_{0}}=\{x^{2}+y^{2}\leq\delta_{0}\}$ , $\delta_{0}>0$ small,

(b)

$\varphi\alpha=Hdt+\beta$ ,

(c)

$H=c(\gamma)-\varepsilon xy$ with $c(\gamma),\varepsilon>0$ and $c(\gamma)\gg\varepsilon$ ,

(d)

$\beta=2xdy+ydx$ , and

(e)

$\gamma=\{x=y=0\}$ ; and

(4)

=======
regularity it exhibits the alternative of infinitely many orbits.
Our argument makes no assertion at $C^{3}$ regularity. In our
examples all closed characteristics are
hyperbolic and the second fundamental form is positively definite.
Thus the theorem of Long and Zhu forces infinitely many geometrically
distinct closed characteristics. Recent results of Çineli, Ginzburg,
Gürel and Mazzucchelli [ CGGM ] for dynamically convex Reeb flows
also relate the presence of a hyperbolic closed orbit to infinite
multiplicity under their hypotheses. Here the construction controls the
linearized return at every closed orbit and supplies transverse homoclinic
orbits and quantitative growth. Moreover, Theorem B
gives an exponential lower bound for their number as a function of the
period. Theorem A (ii) gives a parallel
construction on the unit cotangent bundle of $S^{n}$. In both settings
every closed orbit has a transverse homoclinic orbit.

### 1.3. Transversality, entropy and the main existence theorem

For submanifolds $A,B\subset M$ we wr
[... 5808 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T11:33:51

````
command:
cd /WORK; P=/PAPERS; sed -n '915,960p' $P/2612.21436.txt | cut -c1-600; grep -n "dynamically convex\|smooth\|C\^{\\\\infty}" $P/2612.21436.txt | head -12 | cut -c1-300; grep -n "companion" -A2 $P/2612.27827.txt | cut -c1-400 | head -30
````

### TOOL RESULT  2027-01-01T11:33:51

````
( 3.6 ) sum to $2\pi$. This estimate does not give the
required lower bound. We therefore treat periods one and two
separately and start the induction with $Q=3$. The sum is then
$2\pi/3$.

### 4.1 The fixed point and the orbit of period two

###### Lemma 4.1 .

For each $\beta\in\{\alpha,\alpha^{-1}\}$, there exists a smooth
Hamiltonian $H^{(0)}\colon\mathbb{T}\times D\to\mathbb{R}$ such that

$H^{(0)}(t,w)=\pi\beta|w|^{2}\quad\text{for }|w|\geq 4/5,\qquad D_{w}^{2}H^{(0)}(t,w)\geq\frac{19\pi}{20}\mathrm{Id}\quad\text{on }\mathbb{T}\times D.$

(4.1)

The time-one map $f_{H^{(0)}}$ has exactly one fixed point, namely
the origin, and exactly one orbit of least period two.
Both orbits are negative hyperbolic.

###### Proof of Lemma 4.1 .

Depending on $\beta$, we set

$(c,\sigma)=\begin{cases}(1/2,1)&\text{if }\beta=\alpha,\\
(3/2,-1)&\text{if }\beta=1/\alpha.\end{cases}$

(4.2)

In coordinates rotating at speed $2\pi c$, we use an autonomous
Hamiltonian with a saddle at the origin and two other critical points
$v$ and $-v$. Since $R_{2\pi c}=-\mathrm{Id}$, these two points are interchanged
by the time-one map in the original coordinates. We then apply
Lemma 3.2 only to this orbit of period two.

Step 1.
Let $b=2\pi|\beta-c|$ and $\eta=\pi/100$. By our choice of $c$
and $\sigma$, we have $2\pi c+\sigma b=2\pi\beta$ and $\eta<b<\pi$.
Fix $0<r_{0}<1/4$ and let $\xi$ be the function in ( 3.7 )
with $r=r_{0}$. For $w=(x,y)$ and $s=|w|$, we define

$a(s)=(b+\eta)\xi(s),\qquad K(x,y)=\tfrac{1}{2}b|w|^{2}-\tfrac{1}{2}a(s)x^{2}.$

Then $K=\tfrac{1}{2}(-\eta x^{2}+by^{2})$ near the origin and
$K=\tfrac{1}{2}b|w|^{2}$ for $s\geq r_{0}$. By the same calculation as in
( 3.10 ), we have $D^{2}K=\operatorname{diag}(b-a(s),b)+O(1/L)$. Since
58:[ Li12 , LLL ] . For related results on dynamically convex Reeb flows
67:Every smooth compact star-shaped hypersurface in $\mathbb{R}^{4}$ carries either
208:Let $\psi\colon[0,\infty)\to[0,1]$ be a smooth function supported in
357:In this section, let $H$ be a smooth Hamiltonian on $\mathbb{T}\times D$
386:For a smooth $q$-periodic family $A(t)$ of symmetric $2\times 2$
403:smooth map $B\colon\mathbb{R}\to\mathbb{R}^{2\times 2}$ with $B(t)^{\mathsf{T}}=B(t)$ and
466:cannot vanish. Thus $\theta(s)$ is smooth and stays in either
543:To realize $M_{s_{*}}e^{L}$ as the return matrix, choose a smooth
570:therefore extends smoothly with period $q$.
622:Let $V=\sup|\nabla_{w}H|$. For any $\varepsilon>0$ there is a smooth function
670:Let $\chi\colon\mathbb{R}\to[0,1]$ be a smooth function equal to one on
832:are hyperbolic. There exists a smooth Hamiltonian $\widehat{H}$
274:construction in the companion manuscript [ PB ] . Let
275-$\pi\colon P\to(B^{2d},\omega)$ be a prequantization circle bundle
276-over a closed connected integral symplectic manifold, $d\geq 1$,
--
5038:bundles , companion manuscript.
5039-
5040-[Ro]
````

### TOOL CALL WebSearch  2027-01-01T11:33:52

````
query:
Wang "Hyperbolic closed Reeb orbits on prequantization bundles" arXiv

mode:
extended
````

### TOOL RESULT  2027-01-01T11:33:56

````
Web search results for query: "Wang "Hyperbolic closed Reeb orbits on prequantization bundles" arXiv"

Links: [{"title":"Hyperbolic periodic orbits and homoclinic dynamics on contact and Finsler spheres","url":"https://arxiv.org/pdf/2612.27827"},{"title":"Hyperbolic periodic orbits and homoclinic dynamicson contact and Finsler spheres","url":"https://arxiv.org/html/2612.27827"},{"title":"Periodic orbits of non-degenerate lacunary contact forms on prequantization bundles","url":"https://arxiv.org/pdf/2406.08462"},{"title":"[1703.04054] Multiplicity of Closed Reeb Orbits on Prequantization Bundles","url":"https://arxiv.org/abs/1703.04054"},{"title":"MULTIPLICITY OF CLOSED REEB ORBITS ON PREQUANTIZATION BUNDLES VIKTOR L.","url":"https://arxiv.org/pdf/1703.04054"},{"title":"Linearized contact homology and closed Reeb orbits on prequantization bundles","url":"https://arxiv.org/html/2611.13119"},{"title":"Multiplicity of brake Reeb orbits on real prequantization bundles","url":"https://arxiv.org/pdf/2610.29917"},{"title":"Multiplicity Bounds for Contractible Closed Reeb Orbits on Prequantization Bundles","url":"https://arxiv.org/pdf/2610.24557"},{"title":"[1703.04054] Multiplicity of closed Reeb orbits on prequantization bundles","url":"https://ar5iv.labs.arxiv.org/html/1703.04054"}]

I couldn't find an arXiv listing for "Hyperbolic closed Reeb orbits on prequantization bundles" by Y. Wang. The only mentions come from other papers that cite it as a "companion manuscript," which suggests it may not be posted yet or may be under a different title. I didn't find an arXiv ID or abstract.

Related results that did come up:

- **arXiv:2611.13119**, "Linearized contact homology and closed Reeb orbits on prequantization bundles," studies closed Reeb orbits on prequantization S^1-bundles and includes multiplicity and non-hyperbolicity bounds.
- **arXiv:2610.24557**, "Multiplicity Bounds for Contractible Closed Reeb Orbits on Prequantization Bundles," covers the multiplicity problem for these bundles.
- **arXiv:1703.04054**, by Ginzburg, Gürel, and Macarini, "Multiplicity of Closed Reeb Orbits on Prequantization Bundles," is an earlier foundational paper on the topic.

If you need the Wang paper itself, try searching arXiv directly for the author name with "prequantization" or check the reference list of arXiv:2612.27827, which cites it.


````

### TOOL CALL Bash  2027-01-01T11:34:36

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('proof.md').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
i=s.index("The terms with $\\kappa_0$ and $K_0-\\kappa_0$ and the sum"); j=s.index("In the same way $|K-1|")
s=s[:i]+"@@"+s[j:]
i=s.index("(a) We have $|K-1|\\le\\varepsilon|c|"); j=s.index("@@")
s=s[:i]+r"""(a) The function $K_0-\kappa_0$ is homogeneous of degree 2 in $z$, so $K_0-\frac12\sum z_j\cdot\nabla_jK_0=\kappa_0$. By Lemma 2, $\dot\theta-\kappa_0$ is therefore $(K-K_0)-\frac12\sum z_j\cdot\nabla_j(K-K_0)$. Here $|K-K_0|\le gn\delta+2\rho\eta\le4n\delta+2\rho\eta$. For $j\in E$ the bounds above give $\frac12|z_j\cdot\nabla_j(K-K_0)|\le gI_jb(I_j/\delta)+\frac\varepsilon2I_j+\frac\varepsilon4I_j\le4\delta+\frac34\varepsilon I_j$, since $I_jb(I_j/\delta)\le\delta$. For $j\in S$ they give at most $\frac34\varepsilon I_j$. With $\sum I_j\le4\rho$ we get
$$|\dot\theta-1|\le\varepsilon h_0+4n\delta+2\rho\eta+4n\delta+3\rho\varepsilon\le\varepsilon(h_0+4\rho)+8n\delta\le\tfrac1{50}.$$
We used $2\rho\eta\le\rho\varepsilon$ from (S3), $8n\delta\le\frac1{100}$ from (S2), and (S1). """+s[j+2:]
rep("In the same way $|K-1|\\le\\varepsilon(h_0+5\\rho)+4n\\delta\\le\\frac1{50}$.","Since $|K_0-\\kappa_0|\\le\\varepsilon\\sum I_j\\le4\\rho\\varepsilon$, also $|K-1|\\le\\varepsilon(h_0+5\\rho)+4n\\delta\\le\\frac1{50}$.")
rep("Let $E\\sqcup S=\\{1,\\dots,n\\}$ be a partition with $E\\neq\\emptyset$ or $E=\\emptyset$, and let","Let $E\\sqcup S=\\{1,\\dots,n\\}$ be a partition, where $E$ or $S$ may be empty, and let")
rep("By the uniqueness of embedded discs up to isotopy there is","The germ $\\psi^{-1}\\circ\\phi$ fixes $p$ and preserves the orientation. Such a germ is isotopic to the identity through germs that fix $p$: first scale it to its linear part, then use that $GL^+(2n,\\mathbb R)$ is connected. By isotopy extension there is")
rep("The perturbation in Section 3 creates elliptic orbits in class $2a$, which is harmless here and not harmless there.","The perturbation in Section 3 can create elliptic orbits in class $2a$ (compare Remark 2.5.5 of arXiv:1208.1074). That is harmless here and not harmless there.")
rep("## 2. Preliminaries",r"""**What was known.** The local step of Section 3 for $n=1$ is not new. Colin, Ghiggini and Honda (arXiv:1208.1074, Lemma 2.5.4) raise the rotation at an elliptic orbit to a half turn and add a small quadratic saddle. The orbit becomes negative hyperbolic and no other orbit with intersection number 1 appears. Bao and Honda (arXiv:1412.0276, Theorem 2.0.2) state the resulting theorem: on a closed 3-manifold a $C^1$-small smooth change of a non-degenerate contact form makes all orbits of action less than a given $L$ hyperbolic. Shibata (arXiv:2612.21436, Lemma 4.1) and Wang (arXiv:2612.27827, Proposition 2.8) use smooth doublings with one fixed point in dimension 2 and in every even dimension, as the first step of $C^2$ constructions. Wang's Remark 1.1 announces, from a companion manuscript that we could not find, a $C^2$ form without any non-hyperbolic closed orbit on every prequantization bundle. None of these sources treats the class $a$ for $C^\infty$ forms, the index hypothesis, or the hypothesis (H2).

What is new here: the reduction that only orbits of winding number one matter and that they are short (Sections 4 and 5), which allows $C^\infty$, the tube lemma with explicit inequalities for small boundary rotation and with saddle planes in every dimension (Lemma 5), the index bound, and the resulting answer to the question.

## 2. Preliminaries""")
open('proof.md','w').write(s)
v=open('verify.py').read()
v=v.replace("delta = min(rho, Fr(1, 800*n)","delta = min(rho/2, Fr(1, 800*n)")
v=v.replace('''saddle rate >= %.3f eps"
''','''saddle rate >= %.3f eps (tested: [eps/5, 3.4], 1/50, eps/4)"
''')
open('verify.py','w').write(v)
E
grep -n ";" proof.md | head; python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-170 check_output.txt; sed -n '/^(b), first/,/^(e)/p' proof.md | head -30
````

### TOOL CALL Bash  2027-01-01T11:34:48

````
command:
cd /WORK; cat > runs/indep.py <<'E'
# independent tests: constants with mpmath at 50 digits, B, Lemma 5 with random ADMISSIBLE parameters near the limits of S1-S3
import mpmath as mp, random
mp.mp.dps=50
f=lambda t: mp.e**(-1/t) if t>0 else mp.mpf(0)
def b(s):
    u=(mp.mpf(s)-mp.mpf(1)/4)/(mp.mpf(3)/4)
    return mp.mpf(1) if u<=0 else mp.mpf(0) if u>=1 else f(1-u)/(f(u)+f(1-u))
print("max|b'| approx",max(abs(mp.diff(b,mp.mpf(k)/400)) for k in range(104,397,3)), "m",mp.quad(b,[0,.25,.6,1]))
print("pi encl", mp.mpf('3.14159265')<mp.pi<mp.mpf('3.14159266'))
random.seed(5); bad=0; lo=9; hi=0; sd=9; Dm=0
for _ in range(1500):
    n=random.randint(1,4); rho=mp.mpf(10)**random.uniform(-6,1); h0=mp.mpf(10)**random.uniform(-3,2)
    eps=1/(100*(h0+9*rho+1)); d=min(rho/2,mp.mpf(1)/(800*n),eps*rho/(88*n)); eta=eps/(4*(24+2*mp.pi*rho))
    typ=[random.choice((1,-1,0)) for _ in range(n)]; k0=1+eps*h0*random.choice((-1,1,0)); sg=sum(typ)
    m=mp.mpf('0.625'); g=(mp.pi*k0-eps)/(1+mp.pi*d*m*sg)
    G=lambda I: mp.mpf(0) if I>=d else -d*mp.quad(b,[I/d,max(I/d,mp.mpf(1)/4),1])
    th=random.random()
    def K(z):
        I=[(x*x+y*y)/2 for x,y in z]; t=sum(I); r=mp.mpf(k0)
        for j,s in enumerate(typ):
            if s==0: r+=eps*(z[j][0]**2-z[j][1]**2)/2
            else: r+=s*eps*I[j]+(s*g*G(I[j])*b((t-I[j])/rho) if I[j]<d else 0)+eta*b(t/rho)*mp.re(mp.expjpi(-2*s*th)*mp.mpc(*z[j])**2)
        return r
    w=[random.random()**random.choice((1,8)) for _ in range(n)]; tot=sum(w); R=rho*random.choice((.3,.7,1,1.5,4))
    I=[R*x/tot for x in w]
    for j in range(n):
        if random.random()<.5: I[j]=d*random.random()
    z=[]
    for x in I:
        a=random.uniform(0,6.2832); z.append((mp.sqrt(2*x)*mp.cos(a),mp.sqrt(2*x)*mp.sin(a)))
    D=K(z); rates=[]
    for j in range(n):
        h=mp.mpf(10)**-18*mp.sqrt(I[j])
        def part(k,s): y=[list(q) for q in z]; y[j][k]+=s*h; return K(y)
        kx,ky=[(part(k,1)-part(k,-1))/(2*h) for k in (0,1)]; x,y=z[j]; D-=(x*kx+y*ky)/2
        h2=mp.mpf(10)**-18; t0=th; th=t0+h2; kp=K(z); th=t0-h2; km=K(z); th=t0; kt=(kp-km)/(2*h2)
        rates.append((typ[j],(typ[j]*(x*kx+y*ky) if typ[j] else x*kx-y*ky+x*y*kt)/(2*I[j])))
    Dm=max(Dm,abs(D-1))
    for s,r in rates:
        if s: lo=min(lo,r/eps); hi=max(hi,r/D); bad+=not(r>=eps/4 and r/D<3.4)
        else: sd=min(sd,r/eps); bad+=not r>=eps/4
    bad+=Dm>.02
print("violations",bad,"min ell rate/eps",mp.nstr(lo,5),"max angle",mp.nstr(hi,5),"min saddle/eps",mp.nstr(sd,5),"max|D-1|",mp.nstr(Dm,5))
E
timeout 100 python3 -I runs/indep.py
````

### TOOL RESULT  2027-01-01T11:34:53

````
17:*Proof of Corollary 3 from the theorems.* (a) Let $\Sigma$ be a closed surface of genus $h\ge2$, with an area form $\omega_0$ of total area $2h-2$, and $N=\Sigma^n$ with the sum $\omega$ of the pulled back forms. Then $[\omega]$ is integral, so a circle bundle with a connection form $\beta$, $d\beta=\pi^*\omega$, exists. We have $c_1(TN)=-[\omega]$, so $\lambda=-1$. The universal cover is contractible, so $\pi_2(N)=0$, and $\pi_1(N)$ is torsion-free. The form $\omega_0$ equals $c\,\omega_{hyp}+d\sigma_0$ with a constant $c$ and a 1-form $\sigma_0$ on $\Sigma$, because $H^2(\Sigma;\mathbb R)$ is one-dimensional. On the upper half plane $\omega_{hyp}=dx\wedge dy/y^2=d(dx/y)$ and $|dx/y|=1$. So $c\,dx/y+\tilde\sigma_0$ is a bounded primitive of $\tilde\omega_0$. Sums of such primitives are bounded on the product.
exit 0
CLAIM 1: PASS  exact identities: Reeb field of beta/K for an arbitrary function K, n=1,2,3 (6+10+14 expressions vanish), angular speed and saddle identities, doubled retu
    rational bounds, n=1..8: angle per fibre turn in [0.357 eps, 3.149], |theta'-1| <= 0.0007, saddle rate >= 0.378 eps (tested: [eps/5, 3.4], 1/50, eps/4)
    numerical orbits over one fibre turn: 1760 starts, 11 sign patterns, observed angle in [0.980 eps, 3.142]
    negative control (centre turned by 2.4 pi): extra closed orbits found = True
CLAIM 2: PASS  tube lemma: all inequalities hold in rational arithmetic for n=1..8 with explicit parameters, numerical orbits agree, the control with too much rotation fa
    19 sign patterns: index = sum of signs, characteristic polynomial error <= 1.3e-09
    n=1 centre is hyperbolic: True | controls: without resonant term elliptic: True | with a Z_2-invariant term elliptic: True
CLAIM 3: PASS  return map at each centre has multipliers -exp(+-2 eta/kappa) in elliptic planes and exp(+-eps/kappa) in saddle planes, index in [-n,n] by a spectral count
CLAIM 4: PASS  Theorem 1 (bounded primitive, all orbits hyperbolic) is proved in proof.md. Tested here: normal forms of all Morse indices for n<=12 (index of the fibre or
    M over T^2, 4600 starts: displacement over one turn / distance to the critical points >= 0.41 eps
    level curves: 74 of 74 closed, areas in [0.003, 0.455], least period 6.28/eps, least action 1255 (must exceed 1)
CLAIM 5: PASS  Theorem 2 (linear tori, no elliptic orbit) is proved in proof.md. Tested here: a global simulation over T^2 finds no further orbit in the fibre class, long
ALL CLAIMS PASS
(b), first part. By Lemma 2 the angular speed is $\omega_j=z_j\cdot\nabla_jK/|z_j|^2=w_j+z_j\cdot\nabla_jq/|z_j|^2$. So $s_j\omega_j\ge\varepsilon-\frac\varepsilon2-\frac\varepsilon4$ and $s_j\omega_j\le\varepsilon+g+\frac\varepsilon2+\frac\varepsilon4$.

(a) The function $K_0-\kappa_0$ is homogeneous of degree 2 in $z$, so $K_0-\frac12\sum z_j\cdot\nabla_jK_0=\kappa_0$. By Lemma 2, $\dot\theta-\kappa_0$ is therefore $(K-K_0)-\frac12\sum z_j\cdot\nabla_j(K-K_0)$. Here $|K-K_0|\le gn\delta+2\rho\eta\le4n\delta+2\rho\eta$. For $j\in E$ the bounds above give $\frac12|z_j\cdot\nabla_j(K-K_0)|\le gI_jb(I_j/\delta)+\frac\varepsilon2I_j+\frac\varepsilon4I_j\le4\delta+\frac34\varepsilon I_j$, since $I_jb(I_j/\delta)\le\delta$. For $j\in S$ they give at most $\frac34\varepsilon I_j$. With $\sum I_j\le4\rho$ we get
$$|\dot\theta-1|\le\varepsilon h_0+4n\delta+2\rho\eta+4n\delta+3\rho\varepsilon\le\varepsilon(h_0+4\rho)+8n\delta\le\tfrac1{50}.$$
We used $2\rho\eta\le\rho\varepsilon$ from (S3), $8n\delta\le\frac1{100}$ from (S2), and (S1). Since $|K_0-\kappa_0|\le\varepsilon\sum I_j\le4\rho\varepsilon$, also $|K-1|\le\varepsilon(h_0+5\rho)+4n\delta\le\frac1{50}$.

(b), second part. $s_j\omega_j/\dot\theta\le(\frac72\cdot0.01+1.01\pi/0.99)/0.98<3.4<2\pi$, and it is positive.

(c) By Lemma 2, $\frac d{dt}(x_jy_j)=\varepsilon(x_j^2+y_j^2)+r_j(x_j^2-y_j^2)+(x_j\partial_{x_j}q-y_j\partial_{y_j}q)+x_jy_j\partial_\theta q$. With $|x_jy_j|\le\frac12|z_j|^2$ this is at least $(\varepsilon-\frac\varepsilon2-2B\eta-
[... 742 more characters cut ...]
````

### TOOL RESULT  2027-01-01T11:36:33

````
Exit code 124
````

### TOOL CALL Bash  2027-01-01T11:36:40

````
command:
cd /WORK; python3 -I - <<'E'
s=open('runs/indep.py').read()
s=s.replace("import mpmath as mp, random","import mpmath as mp, random, sys, time\nT0=time.time(); seed=int(sys.argv[1]); cnt=0")
s=s.replace('print("max|b','if seed==0: print("max|b').replace('random.seed(5)','random.seed(seed); mp.mp.dps=40')
s=s.replace("for _ in range(1500):","while time.time()-T0<45:\n    cnt+=1")
s=s.replace('print("violations",bad','print("trials",cnt,"violations",bad')
open('runs/indep.py','w').write(s)
E
for i in $(seq 0 11); do timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1 & done; wait; cat runs/indep?.log runs/indep1?.log
````

### TOOL RESULT  2027-01-01T11:37:27

````
[1]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[2]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[3]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[4]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[5]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[6]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[8]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[10]   Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[11]-  Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[12]+  Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[7]-  Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
[9]+  Done                    timeout 80 python3 -I runs/indep.py $i > runs/indep$i.log 2>&1
max|b'| approx 2.6665481253227080630222061426854501242676202723341 m 0.625
pi encl True
trials 146 violations 1 min ell rate/eps 0.0 max angle 3.1417 min saddle/eps 0.99064 max|D-1| 0.0098811
pi encl True
trials 141 violations 0 min ell rate/eps 0.97372 max angle 3.1418 min saddle/eps 0.97197 max|D-1| 0.0098911
pi encl True
trials 147 violations 0 min ell rate/eps 0.97531 max angle 3.1417 min saddle/eps 0.97954 max|D-1| 0.0098926
pi encl True
trials 116 violations 0 min ell rate/eps 0.97133 max angle 3.1753 min saddle/eps 0.9699 max|D-1| 0.0098446
pi encl True
trials 144 violations 0 min ell rate/eps 0.97042 max angle 3.1418 min saddle/eps 0.96122 max|D-1| 0.0098752
pi encl True
trials 140 violations 0 min ell rate/eps 0.97309 max angle 3.1418 min saddle/eps 0.97051 max|D-1| 0.0098905
pi encl True
trials 150 violations 0 min ell rate/eps 0.96669 max angle 3.1425 min saddle/eps 0.96967 max|D-1| 0.009849
pi encl True
trials 100 violations 0 min ell rate/eps 0.97771 max angle 3.1417 min saddle/eps 0.98619 max|D-1| 0.0098781
pi encl True
trials 124 violations 0 min ell rate/eps 0.97839 max angle 3.1418 min saddle/eps 0.97629 max|D-1| 0.0098806
pi encl True
trials 147 violations 0 min ell rate/eps 0.974 max angle 3.1418 min saddle/eps 0.98056 max|D-1| 0.009816
pi encl True
trials 127 violations 0 min ell rate/eps 0.96925 max angle 3.1418 min saddle/eps 0.98598 max|D-1| 0.0098743
pi encl True
trials 148 violations 1 min ell rate/eps 0.95967 max angle 3.1422 min saddle/eps 6.5257e-14 max|D-1| 0.009874
````

## ASSISTANT  2027-01-01T11:37:31

Two violations out of about 1,600 trials need an explanation. They look like precision loss at tiny amplitudes, so I'm re-running exactly those two seeds at 90 digits.

### TOOL CALL Bash  2027-01-01T11:37:33

````
command:
cd /WORK; sed -e 's/mp.mp.dps=40/mp.mp.dps=90/' -e "s/        if s: lo=min/        if r<eps\/4: print('BAD',s,mp.nstr(r\/eps,5),[mp.nstr(q,4) for q in I])\n        if s: lo=min/" -e 's/while time.time()-T0<45/while cnt<150/' runs/indep.py > runs/indep90.py
sed -e 's/mp.mp.dps=90/mp.mp.dps=40/' runs/indep90.py > runs/indep40.py
for p in 90 40; do for s in 0 11; do timeout 115 python3 -I runs/indep$p.py $s > runs/chk_${p}_$s.log 2>&1 & done; done; wait 2>/dev/null; tail -n 4 runs/chk_*.log
````

### TOOL RESULT  2027-01-01T11:39:28

````
==> runs/chk_40_0.log <==
max|b'| approx 2.6665481253227080630222061426854501242676202723341 m 0.625
pi encl True
BAD -1 0.0 ['1.336e-23', '0.08044']
trials 150 violations 1 min ell rate/eps 0.0 max angle 3.1417 min saddle/eps 0.99064 max|D-1| 0.0098811

==> runs/chk_40_11.log <==
pi encl True
BAD 0 6.5257e-14 ['3.593e-11', '1.81e-11', '1.253e-23']
trials 150 violations 1 min ell rate/eps 0.95967 max angle 3.1422 min saddle/eps 6.5257e-14 max|D-1| 0.009874

==> runs/chk_90_0.log <==

==> runs/chk_90_11.log <==
````

### TOOL CALL Bash  2027-01-01T11:39:35

````
command:
cd /WORK; python3 -I - <<'E'
s=open('runs/indep90.py').read()
s=s.replace("    D=K(z); rates=[]","    if min(I)>1e-19: continue\n    done=globals().get('done',0)+1\n    D=K(z); rates=[]").replace('print("trials",cnt','print("tiny trials evaluated",globals().get("done",0),"of",cnt')
s=s.replace("if seed==0: print","if seed==-1: print")
open('runs/indep90b.py','w').write(s)
E
for s in $(seq 0 11); do timeout 90 python3 -I runs/indep90b.py $s > runs/chkb_$s.log 2>&1 & done; wait 2>/dev/null; cat runs/chkb_*.log | grep -v encl; date -u; python3 -I /TOOLS/list_issues.py PC-7150 | head -3
````

### TOOL RESULT  2027-01-01T11:39:38

````
tiny trials evaluated 1 of 150 violations 0 min ell rate/eps 1.0 max angle 0.0055238 min saddle/eps 9 max|D-1| 0.0017953
tiny trials evaluated 1 of 150 violations 0 min ell rate/eps 9 max angle 3.1416 min saddle/eps 1.0 max|D-1| 0.00032472
tiny trials evaluated 0 of 150 violations 0 min ell rate/eps 9 max angle 0 min saddle/eps 9 max|D-1| 0
tiny trials evaluated 2 of 150 violations 0 min ell rate/eps 9 max angle 3.1414 min saddle/eps 1.0 max|D-1| 9.0099e-9
tiny trials evaluated 0 of 150 violations 0 min ell rate/eps 9 max angle 0 min saddle/eps 9 max|D-1| 0
tiny trials evaluated 2 of 150 violations 0 min ell rate/eps 0.98136 max angle 3.1417 min saddle/eps 1.0 max|D-1| 0.0059328
tiny trials evaluated 2 of 150 violations 0 min ell rate/eps 1.0 max angle 2.7979 min saddle/eps 0.99481 max|D-1| 0.0097754
tiny trials evaluated 0 of 150 violations 0 min ell rate/eps 9 max angle 0 min saddle/eps 9 max|D-1| 0
tiny trials evaluated 1 of 150 violations 0 min ell rate/eps 9 max angle 3.1417 min saddle/eps 1.0 max|D-1| 0.0020192
tiny trials evaluated 0 of 150 violations 0 min ell rate/eps 9 max angle 0 min saddle/eps 9 max|D-1| 0
tiny trials evaluated 0 of 150 violations 0 min ell rate/eps 9 max angle 0 min saddle/eps 9 max|D-1| 0
tiny trials evaluated 0 of 150 violations 0 min ell rate/eps 9 max angle 0 min saddle/eps 9 max|D-1| 0
Fri Jan  1 11:39:37 UTC 2027
0 issue(s) name PC-7150
````

### TOOL CALL Bash  2027-01-01T11:40:16

````
command:
cd /WORK; mkdir -p out/src out/runs; python3 -I - <<'E'
s=open('runs/indep.py').read()
s=s.replace("# independent tests: constants with mpmath at 50 digits, B, Lemma 5 with random ADMISSIBLE parameters near the limits of S1-S3",
"# Random test of Lemma 5 (a), (b), (c) at the limits of (S1) to (S3), finite differences of K in mpmath.\n# Usage: python3 -I lemma5_random.py SEED   (stops after about 45 s)\n# 40 digits, and 90 digits when an amplitude is below 1e-15, where 40 digits lose the finite difference.")
s=s.replace("    z=[]\n","    mp.mp.dps=90 if min(I)<1e-15 else 40\n    z=[]\n")
open('out/src/lemma5_random.py','w').write(s)
E
for s in $(seq 0 11); do timeout 85 python3 -I out/src/lemma5_random.py $s > runs/f_$s.log 2>&1 & done; wait 2>/dev/null
for s in $(seq 0 11); do echo "seed $s: $(grep trials runs/f_$s.log)"; done > out/runs/lemma5_random.log; cat out/runs/lemma5_random.log | cut -c1-150; awk '{t+=$4;v+=$6}END{print t,v}' out/runs/lemma5_random.log
cat > out/README.md <<'E'
# No: smooth contact forms under (H2) need not have an elliptic orbit in the fibre class

**Question (PC-7150).** Let $\alpha$ be a $C^\infty$ contact form on a Boothby-Wang manifold that satisfies (H1) or (H2) and the index hypothesis of Abreu and Macarini. Must $\alpha$ have an elliptic closed orbit in the fibre class $a$ without a symmetry assumption?

**Answer.** No. There are smooth counterexamples under (H2) in every dimension $2n+1\ge3$. So the non-trivial symmetry group in Theorem A of arXiv:1411.2543 cannot be dropped. Section 2.3 of that paper says: "The hypothesis of non-triviality of G in Theorem A is probably just technical, but it is crucial in our argument." In case (H2) it is not just technical.

**Case (H1) is not decided here.** It contains the questions on smooth dynamically convex hypersurfaces and pinched Finsler spheres. The counterexample settles the question as it is stated, for a form under "either (H1) or (H2)".

## Claims

1. Exact formulas for the Reeb field of $\beta/K$ in a tube around a fibre, and the multipliers $-e^{\pm c}$ of the doubled fibre. (Proof: Lemmas 2 and 6. Check: exact, symbolic, $n=1,2,3$.)
2. Tube lemma. With parameters that satisfy the explicit inequalities (S1) to (S3), the centre is the only closed orbit in the tube that winds once. Per fibre turn each elliptic plane turns by an angle between $\varepsilon/5$ and 3.4 in absolute value, which is less than $2\pi$. (Proof: Lemma 5. Check: rational arithmetic for $n\le8$, numerical orbits.)
3. The centre has index in $[-n,n]$ relative to the fibre, and it is hyperbolic. (Proof: Lemma 6. Check: numerical, 19 sign patterns, $n\le3$.)
4. Theorem 1. If (H2) holds, $c_1(TN)=\lambda\omega$, and $\omega$ has a bounded primitive on the universal cover, then $\xi$ is supported by a smooth form with finitely many closed orbits in class $a$, all non-degenerate and hyperbolic, with index at most $\mu_{RS}(\varphi)+n$. This applies to $N=\Sigma^n$ for every $n\ge1$, where $\Sigma$ is a closed surface of genus at least 2. (Proof: proof.md, Section 4. The check covers only finite ingredients.)
5. Theorem 2. For linear symplectic tori $T^{2n}$ there is such a form whose closed orbits in class $a$ are all non-degenerate and not elliptic. With Theorem 1 this covers every base with (H2) when $n=1$, and there all these orbits are hyperbolic. (Proof: proof.md, Section 5. The check is a simulation over $T^2$.)

## Idea

Under (H2) the class $a$ is central of infinite order, so only closed orbits that wind once count. Take $K=1+\varepsilon H$ with a Morse function $H$. Near its critical points raise the rotation in the elliptic planes to a half turn per fibre and add a small resonant term. The multipliers become $-e^{\pm c}$. New elliptic orbits can only appear in multiples of $a$. Long orbits in class $a$ are excluded by an area estimate.

## What was known

- Abreu and Macarini, arXiv:1411.2543, Theorem A (elliptic orbit under a symmetry) and Theorem B (an index bound on an iterate instead).
- The closest earlier results for the local step: Colin, Ghiggini and Honda, arXiv:1208.1074, Lemma 2.5.4, and Bao and Honda, arXiv:1412.0276, Theorem 2.0.2 (dimension 3, all orbits below an action bound are made hyperbolic by a smooth change). The case $n=1$ here is close to these results.
- Shibata, arXiv:2612.21436, and Wang, arXiv:2612.27827: $C^2$ forms on spheres with all closed orbits hyperbolic, with smooth doublings as a first step. Remark 1.1 of the second paper announces a $C^2$ version on all prequantization bundles, from a companion manuscript that we did not find.

New here: a $C^\infty$ answer to the question in all dimensions, with the index hypothesis, the area estimate that removes long orbits in class $a$, and the tube lemma with explicit inequalities for small boundary rotation and with saddle planes.

## What stays open

- Case (H1).
- Bases with (H2) and $n\ge2$ that are neither linear tori nor have a bounded primitive. Other examples are not needed for the answer.
- For tori with $n\ge2$ we prove "not elliptic" and not "hyperbolic".

## Reproduce

`python3 -I verify.py` (numpy and sympy, about 20 seconds). The output is in `check_output.txt`. A PASS of claims 4 and 5 means that the listed finite checks pass. The theorems rest on `proof.md`. `src/lemma5_random.py` is a second test of the tube lemma at the limits of the parameters, with its output in `runs/`.
E
cat > out/sources.md <<'E'
# Sources opened

- https://arxiv.org/abs/1411.2543 : Abreu and Macarini. Theorem A, Theorem B, Remarks 2.1 to 2.6, the opening sentence of Section 2.3, the index definitions in Section 3, the end of the proof of ellipticity in Section 5.
- https://arxiv.org/abs/1208.1074 : Colin, Ghiggini, Honda. Section 2.5, Lemma 2.5.4 with proof, Remark 2.5.5, proof of Theorem 2.5.2. Local doubling of an elliptic orbit in dimension 3.
- https://arxiv.org/abs/1412.0276 : Bao and Honda. Section 2, index of the three orbit types and Theorem 2.0.2 (elimination of elliptic orbits below an action bound).
- https://arxiv.org/abs/2612.21436 : Shibata. Abstract, Lemma 4.1 and the start of its proof. C^2 strictly convex hypersurface in R^4 with all closed orbits hyperbolic.
- https://arxiv.org/abs/2612.27827 : Wang. Theorem A, Remark 1.1, the statement of Proposition 2.8 and the start of its proof. C^2 examples in higher dimension and for Finsler spheres.
- https://arxiv.org/abs/2106.10245 : abstract and introduction, status of the elliptic orbit conjecture on spheres.
- https://arxiv.org/abs/2611.17542 : abstract, elliptic orbits when there are finitely many closed orbits.
- https://arxiv.org/abs/2611.13119 and https://arxiv.org/abs/2610.24557 : abstracts, multiplicity results for closed Reeb orbits on prequantization bundles.

Searched without a result: the companion manuscript "Hyperbolic closed Reeb orbits on prequantization bundles" cited in arXiv:2612.27827.
E
cat >> out/log.md <<'E'
- 2027-01-01 11:27 UTC. Found exact identities for the angular speed and for the saddle planes. They replace the planned compactness argument by explicit inequalities.
- 2027-01-01 11:27 UTC. Result sharpened: with a bounded primitive of the symplectic form all orbits in the fibre class can be made hyperbolic in every dimension. Linear tori are treated separately.
- 2027-01-01 11:29 UTC. First complete run of the checker, all claims pass.
- 2027-01-01 11:30 UTC. Proof written. The prior-work search reports that the local doubling step is published (arXiv:1208.1074, 1412.0276, 2612.21436, 2612.27827). Read these passages and credited them.
- Dead end: an arbitrary base under (H2). The area of a long contractible Hamiltonian orbit need not be bounded by a multiple of its period. No way around this was found.
- Dead end: case (H1). Every iterate of a contractible orbit is again in the class, so the doubling can create new elliptic orbits in the same class.
- 2027-01-01 11:38 UTC. Random test of the tube lemma at the limits of the parameters. Two trials failed at 40 digits with amplitudes near 1e-23. At 90 digits they pass, so the failures were rounding errors of the finite differences. The test now uses 90 digits for tiny amplitudes.
E
echo "- $(date -u '+%F %H:%M') UTC. Random test repeated with 12 seeds without a violation. Deliverables written. Public issue search repeated, no issue on this problem." >> out/log.md
sed -n '1,60p' /PAPERS/2612.27827.txt | grep -iE "author|wang" | head -3; sed -n '1,30p' /PAPERS/2612.21436.txt | grep -iE "author|shibata" | head
````

### TOOL RESULT  2027-01-01T11:41:02

````
seed 0: trials 146 violations 0 min ell rate/eps 0.97355 max angle 3.1417 min saddle/eps 0.99064 max|D-1| 0.0098811
seed 1: trials 137 violations 0 min ell rate/eps 0.97372 max angle 3.1418 min saddle/eps 0.97197 max|D-1| 0.0098911
seed 2: trials 144 violations 0 min ell rate/eps 0.97531 max angle 3.1417 min saddle/eps 0.97954 max|D-1| 0.0098926
seed 3: trials 109 violations 0 min ell rate/eps 0.97133 max angle 3.1418 min saddle/eps 0.9699 max|D-1| 0.0098446
seed 4: trials 127 violations 0 min ell rate/eps 0.97042 max angle 3.1418 min saddle/eps 0.96122 max|D-1| 0.0098752
seed 5: trials 133 violations 0 min ell rate/eps 0.97309 max angle 3.1418 min saddle/eps 0.97051 max|D-1| 0.0098905
seed 6: trials 148 violations 0 min ell rate/eps 0.96669 max angle 3.1417 min saddle/eps 0.96967 max|D-1| 0.009849
seed 7: trials 100 violations 0 min ell rate/eps 0.97771 max angle 3.1417 min saddle/eps 0.98619 max|D-1| 0.0098781
seed 8: trials 111 violations 0 min ell rate/eps 0.97839 max angle 3.1418 min saddle/eps 0.97629 max|D-1| 0.0098806
seed 9: trials 143 violations 0 min ell rate/eps 0.974 max angle 3.1418 min saddle/eps 0.98056 max|D-1| 0.009816
seed 10: trials 116 violations 0 min ell rate/eps 0.97295 max angle 3.1418 min saddle/eps 0.98813 max|D-1| 0.0098743
seed 11: trials 134 violations 0 min ell rate/eps 0.95967 max angle 3.1418 min saddle/eps 0.96839 max|D-1| 0.009874
1548 0
Yuchen Wang
Email address: [email redacted]
Taisuke SHIBATA
````

### TOOL CALL Bash  2027-01-01T11:41:27

````
command:
cd /WORK; cat > runs/mk.py <<'E'
import json
r={
[setup field],"claim":"negative result",
"title":"No: under (H2), smooth forms in every dimension 2n+1 can have only hyperbolic fibre-class orbits",
"open_part":"Whether a smooth contact form under (H1) or (H2) with the index hypothesis must have an elliptic closed orbit in the fibre class without a symmetry assumption. The answer is no, by smooth counterexamples under (H2). Case (H1) alone is not decided.",
"builds_on":"None",
"result":"The answer to the question as stated is no. If (H2) holds, $c_1(TN)=\\lambda\\omega$ and $\\omega$ has a bounded primitive on the universal cover of $N$, then $\\xi$ is supported by a $C^\\infty$ contact form with finitely many closed orbits in the fibre class $a$, all non-degenerate and hyperbolic, with $|\\mu_{CZ}(\\gamma)-\\mu_{RS}(\\varphi)|\\le n$. This applies for every $n\\ge1$, for example to $N=\\Sigma^n$ with a closed surface $\\Sigma$ of genus at least 2. For linear symplectic tori $T^{2n}$ there is such a form with no elliptic orbit in class $a$. Together these cover every base with (H2) when $n=1$, and there all orbits in class $a$ are hyperbolic. So the non-trivial symmetry group in Theorem A of Abreu and Macarini (arXiv:1411.2543) cannot be dropped in case (H2). Case (H1), which contains the questions on convex hypersurfaces and pinched Finsler spheres, stays open.",
"checker_note":"The theorems rest on the written proof in proof.md. verify.py checks the Reeb field identities symbolically, the tube inequalities in rational arithmetic for n up to 8, and multipliers, indices and orbits numerically from alpha and its differential, with negative controls.",
"sources":[
"Abreu and Macarini, arXiv:1411.2543, https://arxiv.org/abs/1411.2543, Theorems A and B, Section 2.3 first sentence, index definitions, end of the ellipticity proof",
"Colin, Ghiggini and Honda, arXiv:1208.1074, https://arxiv.org/abs/1208.1074, Lemma 2.5.4, Remark 2.5.5 and proof of Theorem 2.5.2, local doubling in dimension 3",
"Bao and Honda, arXiv:1412.0276, https://arxiv.org/abs/1412.0276, Theorem 2.0.2, elimination of elliptic orbits below an action bound",
"Shibata, arXiv:2612.21436, https://arxiv.org/abs/2612.21436, abstract and Lemma 4.1, C^2 example in R^4",
"Wang, arXiv:2612.27827, https://arxiv.org/abs/2612.27827, Theorem A, Remark 1.1, Proposition 2.8, C^2 examples in higher dimension",
"arXiv:2106.10245, https://arxiv.org/abs/2106.10245, abstract and introduction, status of the question on spheres",
"arXiv:2611.17542, https://arxiv.org/abs/2611.17542, abstract, finitely many closed orbits",
"arXiv:2611.13119, https://arxiv.org/abs/2611.13119, abstract, closed orbits on prequantization bundles",
"arXiv:2610.24557, https://arxiv.org/abs/2610.24557, abstract, closed orbits on prequantization bundles"],
"software":"Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath (second test only)",
"notes":[
"Method: perturb the connection form by a Morse function, raise the rotation at its critical points to a half turn per fibre, add a resonant saddle term, and exclude long orbits in the primitive class a by an area estimate.",
"Hypotheses: (H2), c_1(TN) = lambda omega, and either a bounded primitive of omega on the universal cover or a linear symplectic torus.",
"Open: case (H1), and for n >= 2 the bases under (H2) outside the two families. For tori with n >= 2 the proof gives not elliptic, not hyperbolic.",
"Closest earlier results: Colin-Ghiggini-Honda Lemma 2.5.4 and Bao-Honda Theorem 2.0.2 (local doubling and action-bounded elimination in dimension 3), and the C^2 constructions of Shibata and Wang. Wang's Remark 1.1 announces a C^2 result on all prequantization bundles from a companion manuscript that was not found.",
"New beyond them: the smooth answer to the question in all dimensions with the index hypothesis, the reduction to short orbits of winding number one, and a tube lemma with explicit inequalities for small boundary rotation and saddle planes."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I runs/mk.py
cat >> notes.md <<'E'
## Self-check list (11:42 UTC)
- Bound directions: B=11 upper (true max 2.667, mpmath 50 digits), pi enclosed both sides, g upper used in err_w/hi, lower only for glo. m in [1/4,1] both ends used in g.
- Printed numbers: README quotes tested thresholds eps/5 and 3.4. Info lines rounded outward.
- PASS meaning: claims 4,5 say that the theorem rests on proof.md.
- Ends of range: n=1 (rho_1=0), E empty (k=n), S empty (k=0,2n), random test at the limits of S1-S3 (1548 trials, 0 violations).
- Model: same M, xi, class a, mu^+ = CZ for non-degenerate orbits. alpha smooth.
- Claim type: negative result, (H1) declared open everywhere.
- Closest results named: 1208.1074, 1412.0276, 2612.21436, 2612.27827.
E
cd out; grep -n ";" README.md log.md sources.md proof.md summary.json | grep -v '\$[^$]*;' | head; grep -niE "notes_statement\.md|notes_plan\.md|notes_literature\.md|list_issues\.py|[setup file]|probe" *.md summary.json verify.py src/* | head; python3 -I verify.py > check_output.txt; echo exit $?; grep -c PASS check_output.txt; ls -R . | head -30; rm -rf __pycache__; python3 -I /TOOLS/list_issues.py PC-7150 | head -3
````

### TOOL CALL WebSearch  2027-01-01T11:41:28

````
query:
January 2027 arXiv smooth contact form prequantization bundle all closed Reeb orbits in fiber class hyperbolic, symmetry hypothesis elliptic orbit cannot be removed

mode:
standard
````

### TOOL RESULT  2027-01-01T11:41:44

````
log.md:3:- 2027-01-01 11:22 UTC. Numerical probe of a period-doubled tube (n = 1) and of the rotation ranges for n = 2. The first run stopped because the root finder left the tube. After a clamp the run finished. All orbits found in the fibre class are hyperbolic for n = 1.
exit 0
6
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
lemma5_random.log

./src:
lemma5_random.py
0 issue(s) name PC-7150
````

### TOOL RESULT  2027-01-01T11:41:51

````
Web search results for query: "January 2027 arXiv smooth contact form prequantization bundle all closed Reeb orbits in fiber class hyperbolic, symmetry hypothesis elliptic orbit cannot be removed"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2406.08462"},{"title":"Torus knotted Reeb dynamics and the Calabi invariant","url":"https://arxiv.org/pdf/2310.18307"},{"title":"Cylindrical contact homology of 3-dimensional Brieskorn manifolds","url":"https://arxiv.org/pdf/1910.07114"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1612.02205"},{"title":"arxiv.org","url":"https://arxiv.org/html/2412.20491v1"},{"title":"Linearized contact homology and closed Reeb orbits on prequantization bundles","url":"https://arxiv.org/pdf/2611.13119"},{"title":"On the Filtered Symplectic Homology of Prequantization Bundles","url":"https://arxiv.org/pdf/1806.05705"},{"title":"Automatic transversality in contact homology II: filtrations and computations","url":"https://arxiv.org/pdf/1708.07220"},{"title":"On the Conley Conjecture for Reeb Flows","url":"https://arxiv.org/pdf/1407.1773"},{"title":"The Conley Conjecture and Beyond","url":"https://arxiv.org/pdf/1411.7723"}]

I didn't find the specific January 2027 arXiv paper you described, and nothing in the results addresses a symmetry hypothesis or whether an elliptic orbit can be removed. The closest related work is below, and I haven't verified any of it against the full texts.

- **Closed orbits on prequantization bundles:** A 2026 paper on linearized contact homology and closed Reeb orbits on prequantization bundles is the closest topical match. It notes that the contact form is nondegenerate if every closed Reeb orbit, including all its iterates, is nondegenerate. It also says that a closed Reeb orbit whose image is a fiber is called a fiber orbit.
- **Fiber orbits and hyperbolicity:** A study of Morse-perturbed prequantization forms says the Reeb orbits of the contact form on a prequantization bundle are exactly the circle fibers, and in particular all are degenerate. In that setting, the only hyperbolic orbits are those corresponding to the saddles, which are positive hyperbolic.
- **Elliptic orbits:** A paper on torus-knotted Reeb dynamics describes an elliptic embedded orbit alongside a positive hyperbolic one, but in a different setting from your query.
- **Lacunary forms:** Abreu and Macarini show that every non-degenerate lacunary contact form on a suitable prequantization of a closed symplectic manifold B has precisely r_B contractible closed orbits, where r_B is the rational homology dimension of B.

If you can give a title, author, or arXiv number for the January 2027 paper, I can search for that directly.


````

## ASSISTANT  2027-01-01T11:41:53

Done.

## USER  2027-01-01T11:54:29

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T11:54:33

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 14000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-7150 | head -5
````

### TOOL RESULT  2027-01-01T11:54:34

````
Fri Jan  1 11:54:33 UTC 2027
.:
total 180
drwxrwxr-x    6 user user  4096 Jan  1 11:54 .
drwxrwxr-x 2104 user user 69632 Jan  1 11:54 ..
-rw-rw-r--    1 user user  5789 Jan  1 11:23 notes_statement.md
-rw-rw-r--    1 user user  5535 Jan  1 11:24 code_search.md
drwxrwxr-x    2 user user  4096 Jan  1 11:19 dl
drwxrwxr-x    2 user user  4096 Jan  1 11:19 input
-rw-rw-r--    1 user user  1927 Jan  1 11:41 notes.md
drwxrwxr-x    4 user user  4096 Jan  1 11:41 out
-rw-rw-r--    1 user user  5092 Jan  1 11:23 notes_plan.md
-rw-rw-r--    1 user user  6593 Jan  1 11:31 notes_literature.md
-rw-rw-r--    1 user user  3194 Jan  1 11:21 probe.py
-rw-rw-r--    1 user user   858 Jan  1 11:22 probe2.py
-rw-rw-r--    1 user user 10270 Jan  1 11:54 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 11:41 runs
-rw-rw-r--    1 user user     0 Jan  1 11:54 setup_record.json.lock

out:
total 88
drwxrwxr-x 4 user user  4096 Jan  1 11:41 .
drwxrwxr-x 6 user user  4096 Jan  1 11:54 ..
-rw-rw-r-- 1 user user  4424 Jan  1 11:41 README.md
-rw-rw-r-- 1 user user  1864 Jan  1 11:41 check_output.txt
-rw-rw-r-- 1 user user  1843 Jan  1 11:41 log.md
-rw-rw-r-- 1 user user 27081 Jan  1 11:34 proof.md
-rw-rw-r-- 1 user user  4030 Jan  1 11:41 summary.json
drwxrwxr-x 2 user user  4096 Jan  1 11:41 runs
-rw-rw-r-- 1 user user  1466 Jan  1 11:41 sources.md
drwxrwxr-x 2 user user  4096 Jan  1 11:40 src
-rw-rw-r-- 1 user user 19349 Jan  1 11:34 verify.py
   68  1719 10270 notes_review.md
[setup line removed]
Closest earlier result: Colin-Ghiggini-Honda arXiv:1208.1074 Lemma 2.5.4 and Bao-Honda arXiv:1412.0276 Theorem 2.0.2 (dimension 3, smooth C^1-small change makes all orbits of action < L hyperbolic). For n >= 2 the local model is Wang arXiv:2612.27827 Prop. 2.8. None treats the fibre class, the index hypothesis or (H2).
[setup line removed]

Review report for PC-7150, written 2027-01-01 11:54 UTC.

# Does it settle the whole question

Question, part by part (from the problem entry):
- Setting: closed Boothby-Wang (M, xi) over (N, omega), c_1(TN) = lambda omega, fibre class a. Same in the submission.
- "Assume either (H1) ... or (H2)": the submission works under (H2) only. (H1): not touched. (H2): settled, answer No.
- "alpha a C^infinity contact form supporting xi": kept. The examples are C^infinity (beta/K, K smooth and positive). Not narrowed to C^2.
- Index hypothesis "mu_CZ^+(gamma) <= mu_RS(phi) + n for every closed orbit in class a": kept and verified for all orbits in class a (all non-degenerate, index in [-n, n] relative to the fibre).
- "Must alpha have an elliptic closed orbit in class a without symmetry": settled as No. Theorem 1 (bases with a bounded primitive, all n >= 1, for example products of surfaces of genus >= 2) and Theorem 2 (linear tori).
- Range: every n >= 1. For n = 1 every base with (H2).

My reading: the question is one universal statement over "(H1) or (H2)". One counterexample inside the hypotheses refutes it, so the literal question is settled. No hypothesis of the problem was weakened
[... 8333 more characters cut ...]
````

## ASSISTANT  2027-01-01T11:54:41

The reviewer found nothing fatal, only seven minor points. I'll check the exact index definition in the source for point 3, and search again for the companion manuscript for point 6.

### TOOL CALL Bash  2027-01-01T11:54:43

````
command:
cd /WORK; P=/PAPERS/1411.2543.txt; grep -n "3.10\|reference loop\|closed curve representing\|free homotopy class" $P | cut -c1-260 | head -20; n=$(grep -n "(3.10)" $P | head -1 | cut -d: -f1); sed -n "$((n-22)),$((n+6))p" $P | cut -c1-700; grep -n "Lemma 4\|Index of the fibre\|torsion-free" out/proof.md | cut -c1-200; sed -n '40,75p' /PAPERS/2106.10245.txt | cut -c1-350
````

### TOOL RESULT  2027-01-01T11:54:43

````
83:In Theorem 2.19 we show that this is a particular instance of a much more general phenomenon for toric contact manifolds. Based on this variational property, we introduce the following definition of dynamical convexity. In order to deal with contact manifol
87:Let $k_{-}=\inf\{k\in\mathbb{Z};HC_{k}(\xi)\neq 0\}$ and $k_{+}=\sup\{k\in\mathbb{Z};HC_{k}(\xi)\neq 0\}$. A contact form $\alpha$ is positively (resp. negatively) dynamically convex if $k_{-}$ is an integer and ${\mu^{-}_{\text{CZ}}}(\gamma)\geq k_{-}$ (re
98:Let $(M^{2n+1},\xi)$ be a Boothby-Wang contact manifold over a closed symplectic manifold $(N,\omega)$ such that $c_{1}(TN)=\lambda\omega$ for some constant $\lambda\in\mathbb{R}$. Let $\varphi$ be a simple orbit of $R_{\beta}$ and denote by $a$ the free ho
108:Let $G$ be a finite subgroup of $S^{1}$ and $\alpha$ a $G$-invariant contact form supporting $\xi$. Then $\alpha$ carries a $G$-symmetric closed orbit $\tilde{\gamma}$ with free homotopy class $a$. Moreover, if $G$ is non-trivial and every periodic orbit $
118:The hypothesis that $c_{1}(TN)=\lambda\omega$ for some constant $\lambda\in\mathbb{R}$ is equivalent to the condition that $c_{1}(\xi)|_{H_{2}(M,\mathbb{Z})}=0$; see Section 5 . The hypothesis that $\pi_{1}(N)$ is torsion free is used only to ensure that, 
122:As usual, the indexes of $\gamma$ and $\varphi$ are computed using a trivialization of $\xi$ over a closed curve representing the free homotopy class $a$ (see Section 3 ). It is easy to see that the assumptions on $\alpha$ do not depend on the choice of th
149:Let $(M^{2n+1},\xi)$ be a contact manifold satisfying the hypotheses of Theorem A and $\alpha$ a contact form supporting $\xi$. Suppose that there exists an integer $k>1$ such that every periodic orbit $\gamma$ of $\alpha$ with free homotopy class $a$ sati
207:In other words, the magnetic flow on a sufficiently small energy level has a lift to a $|\chi(N)|$-covering that is positively dynamically convex if ${\mathfrak{g}}=0$ and $a$-negatively dynamically convex if ${\mathfrak{g}}>1$, where $a$ is the free homot
350:Let $a$ be a free homotopy class of a contact manifold $M^{2n+1}$. Fix a closed curve $\varphi$ representing the free homotopy class $a$ and let $\Phi_{t}:\xi(\varphi(t))\to\mathbb{R}^{2n}$ be a symplectic trivialization of $\xi$ over $\varphi$. Given a pe
376:(3.10)
604:where $m(\gamma)$ is the multiplicity of $\gamma$, $\text{sign}(F)$ is the sign of $F$ determined by a coherent orientation of ${\mathcal{M}}(\gamma,\bar{\gamma})$ [ 13 ] and $m(F)$ is the cardinality of the group of automorphisms of $F$ [ 11 ] . Suppose t
606:Under suitable transversality assumptions, it can be proved that $\partial$ is well defined and $\partial^{2}=0$ if $\alpha$ does not have contractible periodic orbits with reduced Conley-Zehnder index $1$. Although in general these transversality issues s
612:Consider the quotient ${\widebar{M}}=M/G$ and let $\tau:M\to{\widebar{M}}$ be the projection. Denote the cardinality of $G$ by $m$ so that $G\simeq\mathbb{Z}_{m}$. By the $G$-invariance of $\alpha$, it induces a contact form ${\bar{\alpha}}$ on ${\widebar{
614:Now, choose a simple orbit ${\bar{\varphi}}$ of $R_{\bar{\beta}}$ as a reference loop for the homotopy class ${\widebar{a}}$. It corresponds to a fiber of the circle bundle ${\bar{\pi}}:{\widebar{M}}\to N$ over some point $q\in N:=M/S^{1}$. Take the pullba
616:Similarly, choose a simple orbit $\varphi$ of $R_{\beta}$ as a reference loop for the free homotopy class $a$. Since the conditions on $\alpha$ in Theorems A and B do not depend on the choice of the trivialization of $\xi$ over $\varphi$ (see Remark 2.4 ),
620:Under the assumptions of Theorem A, there is in case (H1) a periodic orbit $\gamma_{\text{min}}$ of ${\bar{\alpha}}$ with free homotopy class ${\widebar{a}}$ such that if every contractible periodic orbit $\gamma$ of $\alpha$ satisfies ${\mu^{-}_{\text{CZ}
693:As usual, the indexes of $\gamma_{p}^{k}$ and ${\bar{\varphi}}^{k}$ ar
[... 9223 more characters cut ...]
````

### TOOL CALL WebSearch  2027-01-01T11:54:43

````
query:
"Hyperbolic closed Reeb orbits on prequantization bundles"

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T11:54:44

````
query:
Yuchen Wang Nankai prequantization circle bundle Kupka-Smale Reeb flow C^2 positive function hyperbolic closed orbits companion manuscript 2026 2027

mode:
extended
````

### TOOL RESULT  2027-01-01T11:54:50

````
Web search results for query: ""Hyperbolic closed Reeb orbits on prequantization bundles""

Links: [{"title":"Linearized contact homology and closed Reeb orbits on prequantization bundles","url":"https://arxiv.org/pdf/2611.13119"},{"title":"Multiplicity Bounds for Contractible Closed Reeb Orbits on Prequantization Bundles","url":"https://arxiv.org/pdf/2610.24557"},{"title":"Multiplicity of Closed Reeb Orbits on Prequantization Bundles","url":"https://arxiv.org/pdf/1703.04054"},{"title":"On the Conley Conjecture for Reeb Flows","url":"https://arxiv.org/pdf/1407.1773"},{"title":"Periodic Reeb orbits on prequantization bundles","url":"https://arxiv.org/pdf/1612.02205"},{"title":"Equivariant symplectic homology and multiple closed Reeb orbits","url":"https://arxiv.org/pdf/1305.1245"},{"title":"Multiplicity of brake Reeb orbits on real prequantization bundles","url":"https://arxiv.org/pdf/2610.29917"},{"title":"Two closed orbits for non-degenerate Reeb flows","url":"https://arxiv.org/pdf/1903.06523"},{"title":"Periodic orbits of non-degenerate lacunary contact forms on prequantization bundles","url":"https://arxiv.org/pdf/2406.08462"},{"title":"Clifford Taubes","url":"https://en.wikipedia.org/wiki/Clifford_Taubes"}]

The search didn't turn up a paper focused specifically on hyperbolic closed Reeb orbits on prequantization bundles. The closest results concern multiplicity of closed orbits in general, and a few touch on hyperbolicity indirectly:

- **Contractible orbits:** A 2026 preprint on multiplicity bounds for contractible closed Reeb orbits on prequantization bundles treats the homologically bounded case, which it calls the most technically subtle setting. (Consequently, the most interesting and technically subtle situation is the homologically bounded case.) It also states a conjecture on the number of simple closed orbits. (arXiv 2610.24557)
- **Non-hyperbolic orbits:** A 2017 paper shows that, under its hypotheses and with finitely many contractible closed orbits, the contact form must carry a certain number of contractible non-hyperbolic orbits. (Then α carries at least r_B^{non-hyp} geometrically distinct contractible non-hyperbolic periodic orbits.) This is the closest counterpart to the hyperbolic case. (arXiv 1703.04054)
- **Linearized contact homology:** A recent paper studies linearized contact homology and the multiplicity of closed orbits on prequantization S¹-bundles. Its examples, such as irrational ellipsoids, have only elliptic orbits. (arXiv 2611.13119)
- **Lacunary case:** A 2024 paper addresses non-degenerate lacunary contact forms on prequantization bundles, where the base has Betti numbers vanishing in odd degrees. (arXiv 2406.08462)

If you need results specifically on hyperbolic orbits, the next step would be to search for the 2610.24557 preprint's full text, or for terms like "hyperbolic Reeb orbits" together with "Conley–Zehnder index."


````

### TOOL RESULT  2027-01-01T11:54:50

````
Web search results for query: "Yuchen Wang Nankai prequantization circle bundle Kupka-Smale Reeb flow C^2 positive function hyperbolic closed orbits companion manuscript 2026 2027"

Links: [{"title":"Hyperbolic periodic orbits and homoclinic dynamics on contact and Finsler spheres","url":"https://arxiv.org/pdf/2612.27827"},{"title":"Hyperbolic periodic orbits and homoclinic dynamicson contact and Finsler spheres","url":"https://arxiv.org/html/2612.27827"},{"title":"Hyperbolic periodic orbits and homoclinic dynamics on contact and Finsler spheres","url":"https://arcxiv.org/abs/2612.27827"},{"title":"Existence of Birkhoff sections for Kupka-Smale Reeb flows of closed contact 3-manifolds","url":"https://arxiv.org/pdf/2110.07491"},{"title":"Hyperbolic periodic orbits and homoclinic dynamics on contact and Finsler spheres — Draconitic Research","url":"https://research.draconitic.com/paper/e65x13qbw0yge"},{"title":"On the Hofer-Zehnder conjecture for Reeb flows without symmetry","url":"https://arxiv.org/pdf/2611.17542"},{"title":"Yuchen WANG","url":"https://www.researchgate.net/profile/Yuchen-Wang-16"},{"title":"Multiplicity Bounds for Contractible Closed Reeb Orbits on Prequantization Bundles","url":"https://arxiv.org/pdf/2610.24557"},{"title":"Hyperbolic periodic orbits and homoclinic dynamics on...","url":"https://arxivlens.com/paperview/details/hyperbolic-periodic-orbits-and-homoclinic-dynamics-on-contact-and-finsler-spheres-6ba5b8212103a788"}]

The search did not turn up the companion manuscript itself. It only found a reference to it. The closest match is Yuchen Wang's arXiv paper 2612.27827, "Hyperbolic periodic orbits and homoclinic dynamics on contact and Finsler spheres," which cites "Hyperbolic closed Reeb orbits on prequantization bundles" as a companion manuscript.

- **Main paper:** It builds a strictly convex C^2 hypersurface in R^{2n} and a nonreversible Finsler metric on S^n. Its Reeb and geodesic flows are Kupka–Smale, and every closed orbit has a transverse homoclinic orbit (index 2-5 to 2-7). The paper says this disproves the original stability conjecture in even dimensions at least six (index 2-3).
- **Positive C^2 function:** The paper relies on a result from [PB, Theorem A]. It gives a positive C^2 function g such that the Reeb flow of λ/g is Kupka–Smale, has positive entropy, and has a transverse homoclinic orbit at every closed orbit (index 2-10). This is the closest match to the positive-function part of your query.
- **Companion manuscript:** The only mention is the citation itself (index 2-16). I found no arXiv listing, abstract, or date for it, so I can't confirm that it covers prequantization bundles with the same result.
- **Background:** Contreras and Mazzucchelli show that Kupka–Smale Reeb flows on closed 3-manifolds admit Birkhoff sections (index 4-3). This is related background, not the companion paper.

The arXiv listing shows a December 2026 date, and the search results describe it as about two weeks old, so the paper is recent.


````

### TOOL CALL Bash  2027-01-01T11:55:10

````
command:
cd /WORK; awk 'NR<350&&/^###? /{h=$0}END{print h}' /PAPERS/1411.2543.txt; cat > runs/rev.py <<'E'
import json
def edit(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:60]); s=s.replace(a,b)
    open(f,'w').write(s)
edit('out/proof.md',[
("and a neighbourhood $W$ of $p$. There is a Morse function","and a neighbourhood $W$ of $p$ that contains no other critical point of $H$. There is a Morse function"),
("Take $H\\circ\\Psi$. $\\square$","Take $H\\circ\\Psi$. It equals $H$ outside $W$. Its critical points are the points $\\Psi^{-1}(x)$ with $x$ critical for $H$. Since $\\Psi(p)=p$ and $\\Psi$ is the identity at all other critical points, the critical points and their values do not change. $\\square$"),
("**Index of the fibre.** In","**Index of the fibre.** The index in arXiv:1411.2543 (Section 3, the text before formula (3.10)) is defined as follows. One fixes a closed curve $\\varphi$ in class $a$ and a symplectic trivialization of $\\xi$ over it, and transports the trivialization to the other closed orbits in class $a$ along homotopies. Since $c_1(TN)=\\lambda\\omega$, the class $c_1(\\xi)$ vanishes on $H_2(M;\\mathbb Z)$ (Remark 2.3 there), so the result does not depend on the homotopy. By formula (3.10) and Remark 2.4 there, another trivialization over $\\varphi$ shifts all these indices by the same number, so the difference $\\mu_{CZ}^{\\pm}(\\gamma)-\\mu_{RS}(\\varphi)$ does not depend on the choice. We take a fibre as $\\varphi$, with the circle-invariant trivialization. In"),
("and we claim nothing.","and we claim nothing.\n\nRemark on the hypotheses. The proof of Theorem 1 uses from (H2) only that $\\omega$ vanishes on $\\pi_2(N)$. That $\\pi_1(N)$ is torsion-free is not used there. It is kept in the statement because (H2) is the hypothesis of the question."),
])
edit('out/README.md',[
("So the non-trivial symmetry group in Theorem A of arXiv:1411.2543 cannot be dropped.","So the non-trivial symmetry group in Theorem A of arXiv:1411.2543 cannot be dropped in case (H2)."),
("It contains the questions on smooth dynamically convex hypersurfaces and pinched Finsler spheres.","It contains the questions on smooth dynamically convex hypersurfaces and pinched Finsler spheres. The passage in arXiv:2106.10245, Section 1.1, that the problem entry gives for the open status is about spheres, so it belongs to case (H1). The sentence that matches the result here is the one quoted above from arXiv:1411.2543."),
("The case $n=1$ here is close to these results.","The case $n=1$ here is close to a corollary of the second result together with the estimate that orbits in class $a$ are short. It is not the main novelty."),
("from a companion manuscript that we did not find.","from a companion manuscript (\"Hyperbolic closed Reeb orbits on prequantization bundles\") that we did not find in repeated searches. The announcement has no statement for $C^\\infty$ forms and none on the index."),
("A PASS of claims 4 and 5 means that the listed finite checks pass. The theorems rest on `proof.md`.","Claims 4 and 5 are not machine-verified theorems. Their PASS means only that the listed finite or numerical checks pass. The theorems rest on `proof.md`. Theorem 1 does not use that $\\pi_1(N)$ is torsion-free."),
])
edit('out/verify.py',[
('"Theorem 1 (bounded primitive, all orbits hyperbolic) is proved in proof.md. Tested here: normal','"finite checks only, not a machine proof of Theorem 1 (bounded primitive, all orbits hyperbolic, proved in proof.md): normal'),
('"Theorem 2 (linear tori, no elliptic orbit) is proved in proof.md. Tested here: a global','"numerical checks only, not a machine proof of Theorem 2 (linear tori, no elliptic orbit, proved in proof.md): a global'),
])
edit('out/sources.md',[("the index definitions in Section 3,","the index definitions in Section 3 with the reference loop and formula (3.10),"),
("cited in arXiv:2612.27827.","cited in arXiv:2612.27827. The title search was repeated on 2027-01-01 at 11:55 UTC, again without a result.")])
r=json.load(open('out/summary.json'))
r["checker_note"]="The theorems rest on the written proof in proof.md and are not machine-verified. verify.py checks the Reeb field identities symbolically, the tube inequalities in rational arithmetic for n up to 8, and multipliers, indices and orbits numerically from alpha and its differential, with negative controls."
n=r["notes"]
n[1]+=" The proof for a bounded primitive does not use that pi_1(N) is torsion-free."
n[3]+=" For n = 1 the result is close to a corollary of Bao-Honda together with the shortness of orbits in class a."
n.append("Problem entry: the locator for the open status (arXiv:2106.10245, Section 1.1) points to the conjecture on spheres, which is of type (H1). The matching sentence for this result is the first sentence of Section 2.3 of arXiv:1411.2543, which calls the symmetry hypothesis \"probably just technical\".")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I runs/rev.py; cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -E "CLAIM|ALL" check_output.txt | cut -c1-150
cat >> log.md <<E
- $(date -u '+%F %H:%M') UTC. Revision after an independent reading, which found no fatal problem. Lemma 4 now requires that the neighbourhood contains no other critical point, and its proof says why the critical set is unchanged. The index paragraph now gives the definition with a reference loop and its source. The README limits the statement on Theorem A to case (H2). The checker lines of claims 4 and 5 say that they are not machine proofs. Noted that torsion-freeness is not used for Theorem 1, and that the open-status passage of the problem entry concerns case (H1). Title search for the companion manuscript of arXiv:2612.27827 and public issue search repeated, nothing found. Checker rerun, all claims pass.
E
python3 -c "import json;print(list(json.load(open('summary.json'))))"; grep -n ";" README.md log.md sources.md summary.json | head -4; grep -nE "notes_review\.md|notes_plan\.md|notes_statement\.md" *.md summary.json; grep -n "^\*\*Lemma 4" -A3 proof.md | cut -c1-1500; rm -rf __pycache__
````

### TOOL RESULT  2027-01-01T11:55:27

````
### 3.3. The Conley-Zehnder index of periodic Reeb orbits
exit 0
CLAIM 1: PASS  exact identities: Reeb field of beta/K for an arbitrary function K, n=1,2,3 (6+10+14 expressions vanish), angular speed and saddle iden
CLAIM 2: PASS  tube lemma: all inequalities hold in rational arithmetic for n=1..8 with explicit parameters, numerical orbits agree, the control with 
CLAIM 3: PASS  return map at each centre has multipliers -exp(+-2 eta/kappa) in elliptic planes and exp(+-eps/kappa) in saddle planes, index in [-n,n]
CLAIM 4: PASS  finite checks only, not a machine proof of Theorem 1 (bounded primitive, all orbits hyperbolic, proved in proof.md): normal forms of al
CLAIM 5: PASS  numerical checks only, not a machine proof of Theorem 2 (linear tori, no elliptic orbit, proved in proof.md): a global simulation over 
ALL CLAIMS PASS
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
52:**Lemma 4 (normal form).** Let $H$ be a Morse function on $N$ and $p$ a critical point of index $k$. Fix a Darboux chart centred at $p$, a quadratic form $Q$ of index $k$ that is non-degenerate, and a neighbourhood $W$ of $p$ that contains no other critical point of $H$. There is a Morse function that equals $H$ outside $W$, has the same critical points with the same values, and equals $H(p)+Q$ near $p$ in the chart.
53-
54-*Proof.* By the Morse lemma and a linear change there is a chart $\psi$ at $p$ with $H=H(p)+Q\circ\psi$ near $p$. A reflection in $O(Q)$ has determinant $-1$, so we may take $\psi$ with the same orientation as the Darboux chart $\phi$. The germ $\psi^{-1}\circ\phi$ fixes $p$ and preserves the orientation. Such a germ is isotopic to the identity through germs that fix $p$: first scale it to its linear part, then use that $GL^+(2n,\mathbb R)$ is connected. By isotopy extension there is a diffeomorphism $\Psi$ of $N$, supported in $W$, with $\Psi(p)=p$ and $\psi\circ\Psi=\phi$ near $p$. Take $H\circ\Psi$. It equals $H$ outside $W$. Its critical points are the points $\Psi^{-1}(x)$ with $x$ critical for $H$. Since $\Psi(p)=p$ and $\Psi$ is the identity at all other critical points, the critical points and their values do not change. $\square$
55-
````

## ASSISTANT  2027-01-01T11:55:34

All seven points in `notes_review.md` are fixed or addressed. I reran the checker on the revised files, and it exits 0 with all five claims passing.

1. **Lemma 4:** it now requires a neighbourhood that contains no other critical point, and the proof explains why the critical set does not change.
2. **README answer:** the statement about Theorem A now says "cannot be dropped in case (H2)".
3. **Index definition:** `proof.md` now gives the definition through a reference loop and cites Section 3, formula (3.10) and Remarks 2.3 and 2.4 of arXiv:1411.2543.
4. **Torsion-free hypothesis:** the files now say that Theorem 1 does not use it.
5. **Claims 4 and 5:** the checker lines, the README and `summary.json` now say that these theorems are proved in writing and are not machine-verified.
6. **Novelty risk:** the README and `summary.json` now say that the case n = 1 is close to a corollary of Bao-Honda. I searched again for the companion manuscript of arXiv:2612.27827 and did not find it. No public issue names PC-7150.
7. **Fault in the problem entry:** the README and `summary.json` now say that the cited passage on open status concerns spheres, which is case (H1). They also name the sentence that matches our result.

The result itself is unchanged: the answer is No, by smooth counterexamples under (H2) in every dimension. Case (H1) stays open, and a reader who takes (H1) to be the real question may call this a partial result.

Done.
