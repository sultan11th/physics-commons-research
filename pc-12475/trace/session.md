# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-12475. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T17:21:03 to 2026-12-25T17:52:29.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T17:21:03

[Instruction text removed. It starts the work on PC-12475 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T17:21:05

````
command:
cd /WORK; date -u; ls -la . input out 2>&1 | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-12475 | head -30; cat notes_plan.md | head -150

description:
List folder, check public issues, and show plan
````

### TOOL CALL Bash  2026-12-25T17:21:06

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md

description:
Show brief and prior-work notes
````

### TOOL RESULT  2026-12-25T17:21:08

````
Fri Dec 25 17:21:05 UTC 2026
.:
total 112
drwxrwxr-x   6 user user  4096 Dec 25 17:21 .
drwxrwxr-x 549 user user 24576 Dec 25 17:21 ..
-rw-rw-r--   1 user user  4715 Dec 25 07:26 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 13:52 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 13:53 out
-rw-rw-r--   1 user user  7039 Dec 25 07:26 notes_plan.md
-rw-rw-r--   1 user user  6908 Dec 25 13:53 notes_literature.md
-rw-rw-r--   1 user user  3529 Dec 25 07:23 probe1.py
-rw-rw-r--   1 user user  2633 Dec 25 07:24 probe2.py
-rw-rw-r--   1 user user   714 Dec 25 07:25 probe3.py
drwxrwxr-x   2 user user  4096 Dec 25 13:52 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 6 user user 4096 Dec 25 17:21 ..
-rw-rw-r-- 1 user user    2 Dec 25 12:57 accepted_results.json
-rw-rw-r-- 1 user user 3345 Dec 25 12:57 problem.json
-rw-rw-r-- 1 user user  102 Dec 25 12:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 12:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 13:53 .
drwxrwxr-x 6 user user 4096 Dec 25 17:21 ..
-rw-rw-r-- 1 user user 1058 Dec 25 13:53 log.md
-rw-rw-r-- 1 user user 1759 Dec 25 13:53 sources.md
   96  1310  7039 notes_plan.md
   58   864  4715 notes_statement.md
   67  1165  6908 notes_literature.md
  221  3339 18662 total
0 issue(s) name PC-12475
[setup line removed]

## Main target

The answer to the question as stated is NO. Target theorem:

Let M > 8 and h_eps(psi) = sqrt(1 + M eps cos 2 psi). This is a family of ellipses. It is real-analytic, deg h_k <= 2k, so n = 2, and
h_eps(psi+pi) = h_eps(psi), so only even q are allowed and chi = q/2. Take p = 1. Then there is eps_1 > 0 such that for EVERY fixed eps
with 0 < |eps| < eps_1,

    sup_t |E_eps^{[1/q]}(t)| >= c q^{-K} (M/8)^{q/2} |eps|^{q/2},   q even, q -> infinity,

with c > 0 and K independent of q (c may depend on eps). Hence sup|E| is not O(exp(-q log(1/|eps|)/n)).

Reason in one line: the proposed bound has no constant inside the exponent, so it is not invariant under eps -> M eps, while all the
hypotheses are. The residual coefficients grow or decay only geometrically in q, so a large M breaks the bound.

Variants to include:
- every n >= 2 with the same family (chi = ceil(q/n), use the mode 2(chi-2)). For n = 1 use M eps^2 in place of M eps.
- p free: for M = 1 and p = q/2 - 1 the ratio already blows up numerically (see Probe). This needs no scaling.
- a family that is not made of ellipses, for example h = 1 + M eps cos 3 psi (numerical, or by a proof for the leading coefficient).

## What counts as settled

A proof that one admissible family violates the bound for arbitrarily small fixed eps settles the yes/no question. The proof must work at
fixed eps with q -> infinity. A statement about the leading coefficient E_chi alone (eps -> 0 at fixed q) is not enough.
Good to add, not needed: the corrected statement sup|E| <= (C|eps|)^{q/n} with C = C(Gamma), for p = 1 or p/q in a good set.

## Routes

Route A (preferred), exact ellipse solution. x = t - omega/2, a = M eps.
1. Exact lift Phi(t) = x + sum_{m>=1} 2Q^m/(m(1+Q^{2m})) sin 2mx, with Q the nome of the caustic. KNOWN (elliptic billiard, Poncelet).
   Checked to 1e-67 or better.
2. a = (dn^2 - k'^2)/(dn^2 + k'^2) at u = omega K/pi. So Q(a) = Q1 a (1 + b(a)), Q1 = 1/(8 cos^2(omega/2)) >= 1/8, b = O(a^2), and Q is odd
   in a. Analytic 
[... 4942 more characters cut ...]
````

### TOOL RESULT  2026-12-25T17:21:08

````
# Brief for PC-12475

## Statement (from input/problem.json)
Support function h_eps(psi) = 1 + sum_{k>=1} eps^k h_k(psi), 2pi-periodic, real-analytic, convergent on a complex neighbourhood of
(R/2piZ) x {0}, deg h_k <= n k for a fixed positive integer n. gcd(p,q) = 1, 0 < p/q < 1/2, omega = 2 pi p/q. Odd q is excluded when
h_eps(psi+pi) = h_eps(psi).
Lift: phi(t) = t - omega/2 + sum_{k=1}^{chi-1} eps^k phi_k(t), from cancelling the Taylor coefficients of E through order chi-1, all
qZ-modes of phi_k and theta_k set to zero.
psi(t) = (phi(t+omega)+phi(t))/2, theta(t) = (phi(t+omega)-phi(t))/2, A = h'(psi) sin theta, B = h(psi) cos theta,
E(t) = A(t+omega) + A(t) - B(t+omega) + B(t).
chi = 1 + 2 ceil((q-n)/2n) for odd q and chi = 2 ceil(q/2n) for even q when h_eps(psi+pi) = h_{-eps}(psi). chi = ceil(q/n) otherwise.
Question: for each fixed sufficiently small nonzero eps, is sup_t |E(t)| = O(exp(-q log(1/|eps|)/n)) as q -> infinity?
Success: a proved yes or no. The plan is NO, with a family that fails for every small fixed eps.

## Counterexample
h_eps = sqrt(1 + M eps cos 2 psi), M > 8, n = 2, p = 1, q even, chi = q/2. Write a = M eps, x = t - omega/2.
- Order by order: s delta^2 phi_k = -2 E_k with s = sin(omega/2), delta f = f(t+omega) - f(t). Here E_k is the order-k residual with phi_k = 0.
- Exact lift: Phi(t) = am(2Kx/pi, k) = x + sum_m 2 Q^m/(m(1+Q^{2m})) sin 2mx, Q the nome of k.
- Derivation: outer ellipse A^2 cos^2 + B^2 sin^2, confocal caustic with squared axes A^2-lam, B^2-lam, k^2 = (A^2-B^2)/(A^2-lam),
  sn^2(omega K/pi) = lam/B^2, B^2/A^2 = k'^2/dn^2(omega K/pi). So a = (dn^2-k'^2)/(dn^2+k'^2).
- Q(a) is odd. Q1 = 1/(8 cos^2(omega/2)), Q3/Q1 -> 5/16 as omega -> 0 (numerical, 0.3125 at q = 72. Derive it).
- Truncated lift = Taylor truncation of Phi in a at order chi-1.
- D = Phi - truncated lift. sin 2mx coefficient at m = chi-2 is about (2/m)(Q^m - (Q1 a)^m) >= const (Q1|a|)^chi.
- Residual: E[Phi] = 0. With D = Phi' v the linear part is delta(A delta v)/Phi'(t+omega), sign to fix. Invert on orbits with loss about q^3.
  The orbit average of v has qZ-modes only. Exclude it with the q-4 mode (factor O(eps^4)) and D_0 = 0.
- Conclusion: sup|E| >= c q^{-K} (Q1 M |eps|)^{q/2}. Since Q1 M > 1 the bound fails.
- Sharper threshold: at omega -> 0 the series Q(a) has radius 1 and its first eight odd coefficients are positive, so M > 1 should be enough by
  using a low mode of D. Not proved.
- Other n: same family for n >= 2 with chi = ceil(q/n) and the mode 2(chi-2). For n = 1 use a = M eps^2.

## Numbers in hand
- M = 16, p = 1, eps = 0.005: sup|E|/eps^{q/2} = 5.2e6, 7.8e10, 4.9e19, 5.9e28, 9.6e37 for q = 16, 24, 40, 56, 72.
- h = 1 + eps cos 3 psi (n = 3), p = 1, eps = 0.02: (sup|E|/eps^chi)^(1/chi) = 2.45, 2.83, 3.35, 3.78, 4.14, 4.69 for q = 9, 12, 18, 24, 30, 42.
- Ellipse with M = 1, p = q/2-1, eps = 0.02: 13.7, 20.9, 40.0, 51.6 for q = 20, 24, 32, 40.
Suprema are maxima over sample points, so they are lower bounds up to rounding at 60 or 80 digits.

## The bar
- arXiv 2503.07488 Theorem 2 (cache lines 265-290): O(eps^chi) at fixed q only. Section 6.3 (lines 1899-1957): the open question.
- arXiv 1504.08243 Numerical Results 5 and 6 (Section 6, from line 1509): r = |log eps|/n + chi_n + o(1), numerical.
- arXiv 1410.1623 abstract: exponentially small upper bound for differences of (1,q) lengths.
- No earlier issue on the problem. No later paper found in three searches.

## Source notes
- 2503.07488: recursion in Lemma 7 and Prop. 8 (lines 1369-1547), degree argument in Theorem 9 (line 1699), ellipse support function in
  Example 2 (line 789, formulas omitted there). It gives no bound uniform in q.
- 1504.08243: high-precision numerics for x^2+y^2+eps y^n = 1. It gives no proof of the exponent.
- 1410.1623: only the abstract was read. It treats actions, not the residual of the truncated lift.
- Cache path: /PAPERS/ID.txt. Use /TOOLS/read_paper.py.

## Files
- probe1.py KIND N P/Q,...: recursion from the
[... 7604 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:22:16

````
command:
cd /WORK; cat input/problem.json; cat out/log.md out/sources.md; cp notes_plan.md /dev/null; P=/PAPERS/2503.07488.txt; ls -la $P; sed -n '1890,1962p' $P | cut -c1-900

description:
Read problem statement and source section 6.3
````

### TOOL RESULT  2026-12-25T17:22:16

````
{
 "id": "PC-012475",
 "no": 12475,
 "title": "Large-period reflection residuals of approximate caustics near a circle",
 "summary": "For nearly circular billiard tables, does the error in approximate families of periodic paths shrink exponentially as the number of bounces grows?",
 "statement": "Consider a planar specular billiard inside a strictly convex real-analytic deformation Γ_ε of the unit circle whose 2π-periodic support function h_ε(ψ) = 1 + Σ_{k≥1} ε^k h_k(ψ), giving the distance from the origin to the tangent line with outward normal angle ψ, converges on a complex neighborhood of (R/2πZ) × {0} and satisfies deg(h_k) ≤ nk as a trigonometric polynomial for every k ≥ 1 and a fixed positive integer n. Fix coprime integers p and q with 0 < p/q < 1/2, excluding odd q when h_ε(ψ+π) = h_ε(ψ), and put ω = 2πp/q. Let φ_ε^{[p/q]}(t) = t − ω/2 + Σ_{k=1}^{χ−1} ε^k φ_k(t) be the degree-(χ−1) perturbative side-angle lift obtained by recursively cancelling the ε-Taylor coefficients of the reflection residual E_ε^{[p/q]}(t) = A(t+ω)+A(t)−B(t+ω)+B(t) through order χ−1 with all qZ-Fourier modes of φ_k and θ_k set to zero, where ψ(t) = (φ_ε^{[p/q]}(t+ω)+φ_ε^{[p/q]}(t))/2, θ(t) = (φ_ε^{[p/q]}(t+ω)−φ_ε^{[p/q]}(t))/2, A(t) = h'_ε(ψ(t)) sin θ(t), B(t) = h_ε(ψ(t)) cos θ(t), and χ = 1 + 2⌈(q−n)/2n⌉ for odd q when h_ε(ψ+π) = h_{−ε}(ψ), χ = 2⌈q/2n⌉ for even q when h_ε(ψ+π) = h_{−ε}(ψ), and χ = ⌈q/n⌉ otherwise, so χ = q/n + O(1). For each fixed sufficiently small nonzero ε, does sup_{t∈R} |E_ε^{[p/q]}(t)| satisfy O(exp(−q log(1/|ε|) / n)) as q → +∞?",
 "field": "nonlinear_dynamics",
 "sub": "billiards",
 "also": [
  "mathematical_physics"
 ],
 "tags": [
  "convex billiards",
  "resonant caustics",
  "twist maps",
  "perturbation theory",
  "exponential asymptotics"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2025,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-05",
 "sources": [
  {
   "venue": "Ergodic Theory Dynam. Systems",
   "year": 2025,
   "url": "https://arxiv.org/abs/2503.07488",
   "role": "posed"
  },
  {
   "title": "On the length and area spectrum of analytic convex domains",
   "venue": "Nonlinearity 29:198-231, 2016",
   "year": 2016,
   "url": "https://arxiv.org/abs/1410.1623",
   "role": "progress"
  },
  {
   "venue": "Ergodic Theory Dynam. Systems",
   "year": 2025,
   "url": "https://arxiv.org/abs/2503.07488",
   "role": "progress"
  },
  {
   "title": "Integrable Billiards and Related Topics",
   "venue": "Proceedings of the International Congress of Mathematicians 2026",
   "year": 2026,
   "url": "https://doi.org/10.1137/25m1804078",
   "role": "survey"
  }
 ],
 "verification": "expert",
 "still_open": "For each fixed sufficiently small nonzero ε, does sup_{t∈R} |E_ε^{[p/q]}(t)| satisfy O(exp(−q log(1/|ε|) / n)) as q → +∞?",
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Track how the coefficients of the perturbative series grow with period for a single-harmonic deformation and compare with the proposed bound.",
 "importance_why": "The bound would control how closely near-circular billiards imitate regular motion at long periods and support exponentially small estimates for length differences."
}# Log
- 2026-12-25 07:21 UTC. Read the problem entry. No earlier issue names it. Opened the source paper, Section 6.3.
- 2026-12-25 07:23 UTC. First probe run failed (mpmath missing in one interpreter). Rerun with the system python3.
- 2026-12-25 07:23 UTC. Taylor recursion for ellipses and for 1 + eps cos 3 psi. The residual coefficients change geometrically with q, so the bound is not stable under rescaling eps.
- 2026-12-25 07:24 UTC. Closed form for ellipses checked. With h = sqrt(1 + 16 eps cos 2 psi), p = 1, eps = 0.005, the ratio to the proposed bound is 9.6e37 at q = 72.
- 2026-12-25 07:25 UTC. Mode comparison for the proof sketch holds at q = 40, 200, 1000. Three web searches found no later work.
- 2026-12-25 07:26 UTC. Wrote the plan: attempt a disproof with
[... 5326 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:22:17

````
command:
cd /WORK; P=/PAPERS/2503.07488.txt; sed -n '225,295p' $P | cut -c1-1200; echo ------; sed -n '1369,1550p' $P | cut -c1-1200

description:
Read theorem 2 and the recursion section
````

### TOOL RESULT  2026-12-25T17:22:17

````
c)

It $\mathop{\rm O}\nolimits(\epsilon^{m})$ -persists for some $m\geq 3$ if and only if
it $\mathop{\rm O}\nolimits(\epsilon^{m-1})$ -persists and
$\mu_{q\mathbb{Z}^{\star}}\{h_{m}+\zeta_{m}\}=0$ ,
where $\zeta_{m}$ is a smooth $2\pi$ -periodic function,
only depending on $h_{1},\ldots,h_{m-1}$ ,
that can be explicitly computed from recurrences given
along the paper.

The $\mathop{\rm O}\nolimits(\epsilon)$-persistence result in Theorem 1
is just a reformulation of the main theorem in [ 41 ] .
Condition $\mu_{q\mathbb{Z}^{\star}}\{h_{m}+\zeta_{m}\}=0$
is equivalent to $\mu_{q\mathbb{Z}}\{h^{\prime}_{m}+\zeta^{\prime}_{m}\}=0$.
In particular,
condition $\mu_{q\mathbb{Z}^{\star}}\{h_{2}+\theta_{1}^{2}/2\}$
is equivalent to $\mu_{q\mathbb{Z}}\{h^{\prime}_{2}+\theta_{1}\theta^{\prime}_{1}\}=0$.

Let $T_{n}[\psi]$ be the space of $2\pi$-periodic real
trigonometric polynomials of degree $\leq n$ in $\psi$.

###### Definition 1 .

We say that a deformation $\Gamma_{\epsilon}$ of the unit circle
with support function ( 1 ) is
polynomial of degree $\leq n$ when

(3)

$h_{k}(\psi)\in T_{nk}[\psi],\quad\forall k\geq 1,$

and is centrally or
anti-centrally symmetric when
$h_{\epsilon}(\psi+\pi)=h_{\epsilon}(\psi)$
or $h_{\epsilon}(\psi+\pi)=h_{-\epsilon}(\psi)$.

Being centrally symmetric is a property of single curves.
Being anti-centrally symmetric is a property of deformations.

###### Theorem 2 .

Let $\lceil x\rceil=\min\{k\in\mathbb{Z}:k\geq x\}$
be the ceil function.
If $\rho=p/q\in(0,1/2)$ is a rational rotation number such that
$\gcd(p,q)=1$ and $\Gamma_{\epsilon}$ is a polynomial deformation
of the unit circle of degree $\leq n$,
then the $p/q$-resonant caustic $\mathop{\rm O}\nolimits(\epsilon^{\chi-1})$-persists
under $\Gamma_{\epsilon}$, where

$\Gamma_{\epsilon}$ $q$ $\Gamma_{\epsilon}$ $q$ $\Gamma_{\epsilon}$ $q$ $\chi=\chi(\Gamma_{\epsilon},q)=\begin{cases}1+2\left\lceil(q-n)/2n\right\rceil,&\text{for anti-centrally symmetric $ $ and odd $ $,}\\
2\lceil q/2n\rceil,&\mbox{for anti-centrally symmetric $ $ and even $ $},\\
\lceil 2q/n\rceil,&\mbox{for centrally symmetric $ $ and odd $ $},\\
\lceil q/n\rceil,&\mbox{otherwise.}\end{cases}$

The idea behind this theorem is quite simple.
For non-symmetric deformations,
it suffices to check that $\zeta_{m}(t)\in T_{nm}[t]$ for
$m=1,\ldots,\chi-1$, where $\zeta_{m}(t)$ are the functions
introduced in Theorem 1 .
Symmetric deformations require to check that, in addition,
those polynomials $\zeta_{m}(t)$ are
$\pi$-periodic or $\pi$-antiperiodic.

Polynomial deformations of the unit circle of degree $\leq n$
can be defined without mentioning support functions.
For instance, we can define them in Cartesian coordinates $(x,y)$ as

(4)

$\Gamma_{\epsilon}=\big\{(x,y)\in\mathbb{R}^{2}:x^{2}+y^{2}=P(x,y;\epsilon)\big\},$
------
###### Lemma 7 .

Set $c=\cos(\omega/2)$ and $s=\sin(\omega/2)$.
The coefficients of the asymptotic expansions

$\mathcal{R}=h\circ\psi\cdot\cos\theta\asymp c+\sum_{k\geq 1}\mathcal{R}_{k}\epsilon^{k},\quad\mathcal{Q}=h^{\prime}\circ\psi\cdot\sin\theta\asymp\sum_{k\geq 1}\mathcal{Q}_{k}\epsilon^{k}$

have the form

$\displaystyle\mathcal{Q}_{k}$
$\displaystyle=\mathcal{Q}_{k}[\![h^{\prime}_{\leq k},\psi_{<k},\theta_{<k}]\!]=sh^{\prime}_{k}+\tilde{\mathcal{Q}}_{k}[\![h^{\prime}_{<k},\psi_{<k},\theta_{<k}]\!],$

$\displaystyle\mathcal{R}_{k}$
$\displaystyle=\mathcal{R}_{k}[\![h_{\leq k},\psi_{<k},\theta_{\leq k}]\!]=\tilde{\mathcal{R}}_{k}[\![h_{\leq k},\psi_{<k},\theta_{<k}]\!]-s\theta_{k}.$

Besides,
$\tilde{\mathcal{Q}}_{1}=0$,
$\tilde{\mathcal{R}}_{1}=ch_{1}$,
$\tilde{\mathcal{Q}}_{2}=sh^{\prime\prime}_{1}\psi_{1}+ch^{\prime}_{1}\theta_{1}$ and
$\tilde{\mathcal{R}}_{2}=ch_{2}+ch^{\prime}_{1}\psi_{1}-sh_{1}\theta_{1}-c\theta^{2}_{1}/2$.

The proof of Lemma 7 is postponed to Appendix B .
The first coefficients are obtained from the
explicit recurrences for $\tilde{\mathcal{Q}}_{k}$ and $\tilde{\mathcal{R}}_{k}$
given in Lemma 15 .

Once we know that $\mathcal{Q}_
[... 5439 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:27:45

````
command:
cd /WORK; cat > notes.md <<'EOF'
# Notes (working memory)
Start 17:21 UTC 2026-12-25. Results planned:
T1 (typical failure): any base family + sum c_k eps^k cos(nk psi), c_k iid uniform [-M^k,M^k], M>1, p=1, q in 2nZ. phi does not depend on c_chi, so E is affine
 in c_chi: E=E_rest+c_chi eps^chi W, |W(t*)|>=4 at t* with q*phi(t*+w)=pi/2 mod 2pi. Borel-Cantelli => sup|E|>=4 q^-2 (M|eps|)^{q/n} a.s. for a.e. eps.
T2 (ellipse, EVERY small eps): h=sqrt(1+a cos2psi). Exact lift, D=Phi-trunc, D=Phi'v, delta(b delta v)=f, mode 2(N-2). sup|E|>=c q^-3 (|a|/(8cos^2(pi p/q)))^N.
 beta=(1+3c+c^2)/(4(1+c)^2), c=cos w, vanishes at p/q=0.3119 (exclude). M=1 fails for p/q->rho>0.38497. p=1 needs M>8.
 Translation h+eps cos psi leaves E unchanged (gives non-symmetric class, all q).
T3 (corrected bound, all families, p fixed): sup|E|<=C1 w^2 (|eps|/r)^chi. Key identity: E=int_{-th0}^{th1} R(z+s) sin s ds, z=phi(t+w), R=h+h''.
 delta Y = 2E + 2 int_{-th0}^{th1} R'(z+s)(1-cos s) ds, Y=2R(psi)(1-cos theta). P=w*delta^{-1} has norm <= pi p/2 off qZ. Majorant => sum r^k||w_k||<=W*. Schwarz.
EOF
cat dl/* 2>/dev/null | head -3; ls dl runs; for P in python3 /OTHER_ENV/bin/python3; do $P -I -c "
import sys;print(sys.version.split()[0])
for m in ('numpy','mpmath','gmpy2','sympy','scipy'):
  try: print(m,__import__(m).__version__ if m!='gmpy2' else __import__(m).version())
  except Exception as e: print(m,'NO')"; done; nproc

description:
Save working notes and check Python packages
````

### TOOL RESULT  2026-12-25T17:27:46

````
dl:
gh_billiard

runs:
cos3_mid.log
cos3_p1.log
ell_half.log
ell_mid.log
ell_p1.log
gh.py
probe2.log
zen.py
3.12.9
numpy 2.3.4
mpmath 1.4.1
gmpy2 2.3.1
sympy 1.14.0
scipy 1.16.3
3.12.9
numpy 2.5.5
mpmath NO
gmpy2 NO
sympy NO
scipy 1.18.1
1
````

### TOOL CALL Bash  2026-12-25T17:29:31

````
command:
cd /WORK/out; mkdir -p src runs; cat > verify.py <<'EOF'
#!/usr/bin/env python3
"""Checks for the large-period residual of truncated caustic lifts near a circle.
Run:  python3 -I verify.py      (needs mpmath and numpy, one core, a few minutes)

The theorems are proved in proof.md. This program tests every identity and inequality used there, with 60 digits,
and evaluates the residual directly from its definition for families where the proposed bound fails.
Nothing here is used as a step of a proof.
"""
import random
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 60
mpf = mp.mpf
PI = mp.pi
vsin = np.vectorize(mp.sin, otypes=[object])
vcos = np.vectorize(mp.cos, otypes=[object])
OK = {}


def check(claim, name, cond, info=""):
    OK.setdefault(claim, []).append(bool(cond))
    print("   [%s] %s %s" % ("ok" if cond else "BAD", name, info), flush=True)


def f(x, d=4):
    return mp.nstr(x, d)


# ---------------------------------------------------------------- power series in eps, one row per order
def s_mul(a, b):
    K = len(a)
    out = np.empty_like(a)
    for k in range(K):
        out[k] = sum(a[j] * b[k - j] for j in range(k + 1))
    return out


def s_cos_sin(v):
    """cos and sin of a series v (rows are orders, columns are points of the orbit)."""
    K = len(v)
    c, s = np.empty_like(v), np.empty_like(v)
    c[0], s[0] = vcos(v[0]), vsin(v[0])
    for k in range(1, K):
        c[k] = -sum(j * v[j] * s[k - j] for j in range(1, k + 1)) / k
        s[k] = sum(j * v[j] * c[k - j] for j in range(1, k + 1)) / k
    return c, s


def s_sqrt(a):
    K = len(a)
    r = np.empty_like(a)
    r[0] = np.array([mp.sqrt(z) for z in a[0]], dtype=object)
    for k in range(1, K):
        r[k] = (a[k] - sum(r[j] * r[k - j] for j in range(1, k))) / (2 * r[0])
    return r


def s_div(a, b):
    K = len(a)
    r = np.empty_like(a)
    for k in range(K):
        r[k] = (a[k] - sum(r[j] * b[k - j] for j in range(k))) / b[0]
    return r


class Ellipse:
    """h = sqrt(1 + M eps cos 2 psi)"""

    def __init__(self, M):
        self.M = mpf(M)

    def series(self, psi):
        c, s = s_cos_sin(2 * psi)
        g = np.empty_like(c)
        g[0] = c[0] * 0 + 1
        g[1:] = self.M * c[:-1]
        h = s_sqrt(g)
        num = np.empty_like(c)
        num[0] = c[0] * 0
        num[1:] = -self.M * s[:-1]
        return h, s_div(num, h)

    def value(self, psi, eps):
        a = self.M * eps
        h = mp.sqrt(1 + a * mp.cos(2 * psi))
        return h, -a * mp.sin(2 * psi) / h

    def curv(self, psi, eps):
        a = self.M * eps
        return (1 - a * a) / (1 + a * mp.cos(2 * psi)) ** mpf(1.5)


class Harmonics:
    """h = 1 + sum_k eps^k (sum over (l, A, B) in terms[k] of A cos(l psi) + B sin(l psi))"""

    def __init__(self, terms):
        self.terms = terms

    def series(self, psi):
        K = len(psi)
        h, dh = psi * 0, psi * 0
        h[0] = h[0] + 1
        cache = {}
        for k, lst in self.terms.items():
            if k >= K:
                continue
            for l, A, B in lst:
                if l not in cache:
                    cache[l] = s_cos_sin(l * psi)
                c, s = cache[l]
                h[k:] += (A * c + B * s)[:K - k]
                dh[k:] += (l * (B * c - A * s))[:K - k]
        return h, dh

    def value(self, psi, eps):
        h, dh = mpf(1), mpf(0)
        for k, lst in self.terms.items():
            for l, A, B in lst:
                c, s = mp.cos(l * psi), mp.sin(l * psi)
                h += eps ** k * (A * c + B * s)
                dh += eps ** k * l * (B * c - A * s)
        return h, dh


# ---------------------------------------------------------------- the truncated lift from its definition
def lift_coeffs(fam, p, q, chi, t0):
    """phi_k on the orbit t0 + j omega, j = 0..q-1, for k < chi.
    Zero qZ-modes means zero average over each orbit, so the recursion closes on one orbit.
    Returns the array and the largest orbit sum of E_k (it must vanish, this is solvability)."""
    om = 2 * PI * p / q
    s = mp.sin(om / 2)
    t = np.array([t0 + j * om for j in range(q)], dtype=object)
    phi = np.empty((chi, q), dtype=object)
    phi[:] = mpf(0)
    phi[0] = t - om / 2
    worst = mpf(0)
    for k in range(1, chi):
        ph = phi[:k + 1]
        nx = np.roll(ph, -1, axis=1).copy()
        nx[0] = ph[0] + om
        psi, th = (nx + ph) / 2, (nx - ph) / 2
        h, dh = fam.series(psi)
        ct, st = s_cos_sin(th)
        A = sum(dh[j] * st[k - j] for j in range(k + 1))
        B = sum(h[j] * ct[k - j] for j in range(k + 1))
        E = np.roll(A, -1) + A - np.roll(B, -1) + B
        worst = max(worst, abs(sum(E)) / (1 + max(abs(E))))
        # (s/2) delta^2 phi_k = -E_k
        g = -2 * E / s
        for _ in range(2):
            acc = [mpf(0)]
            for z in g[:-1]:
                acc.append(acc[-1] + z)
            g = np.array(acc, dtype=object)
            g = g - sum(g) / q
        phi[k] = g
    return phi, worst


def residual(fam, eps, om, ph):
    """max |E| over the orbit, straight from A and B. ph holds phi(t0 + j omega)."""
    q = len(ph)
    A, B = [], []
    for j in range(q):
        a, b = ph[j], ph[(j + 1) % q] + (2 * PI * round(om * q / (2 * PI)) if j == q - 1 else 0)
        psi, th = (a + b) / 2, (b - a) / 2
        h, dh = fam.value(psi, eps)
        A.append(dh * mp.sin(th))
        B.append(h * mp.cos(th))
    return [A[(j + 1) % q] + A[j] - B[(j + 1) % q] + B[j] for j in range(q)]


def sup_from_definition(fam, p, q, chi, eps, starts=3):
    om = 2 * PI * p / q
    best, solv = mpf(0), mpf(0)
    for i in range(starts):
        t0 = 2 * PI * (i + mpf(1) / 3) / (q * starts)
        phi, w = lift_coeffs(fam, p, q, chi, t0)
        val = [sum(phi[k][j] * eps ** k for k in range(chi)) for j in range(q)]
        best = max(best, max(abs(e) for e in residual(fam, eps, om, val)))
        solv = max(solv, w)
    return best, solv


# ---------------------------------------------------------------- ellipse in closed form
def a_of_Q(Q, om):
    def P(Q):
        z = om / 2
        t0 = 1 + 2 * sum(Q ** (j * j) for j in range(1, 14))
        tz = 1 + 2 * sum(Q ** (j * j) * mp.cos(2 * j * z) for j in range(1, 14))
        return (t0 * tz) ** 2
    u, v = P(Q), P(-Q)
    return (u - v) / (u + v)


def nome(a, om):
    Q1 = 1 / (8 * mp.cos(om / 2) ** 2)
    return mp.findroot(lambda Q: a_of_Q(Q, om) - a, (Q1 * a, Q1 * a * mpf("1.01")), tol=mpf(10) ** (-110),
                       maxsteps=60)


def mode_series(m, om, N):
    """Taylor coefficients in a, orders < N, of 2Q^m/(m(1+Q^{2m})), from the inverse series of a(Q)."""
    return MODES[(m, N, mp.nstr(om, 30))]


MODES = {}


def prepare_modes(om, N):
    """Truncated power series arithmetic: a(Q), its inverse Q(a), and all modes m < N."""
    key = mp.nstr(om, 30)
    if (1, N, key) in MODES:
        return

    def mul(x, y):
        z = [mpf(0)] * N
        for i, xi in enumerate(x):
            if xi:
                for j in range(N - i):
                    if y[j]:
                        z[i + j] += xi * y[j]
        return z
    c = [mp.cos(j * om) for j in range(N + 1)]
    t0, tz = [mpf(0)] * N, [mpf(0)] * N
    t0[0] = tz[0] = mpf(1)
    j = 1
    while j * j < N:
        t0[j * j], tz[j * j] = mpf(2), 2 * c[j]
        j += 1
    P = mul(t0, tz)
    P = mul(P, P)
    odd = [P[i] if i % 2 else mpf(0) for i in range(N)]
    even = [P[i] if i % 2 == 0 else mpf(0) for i in range(N)]
    inv = [mpf(0)] * N
    inv[0] = 1 / even[0]
    for k in range(1, N):
        inv[k] = -sum(even[i] * inv[k - i] for i in range(1, k + 1)) * inv[0]
    a = mul(odd, inv)                      # a = a1 Q + a3 Q^3 + ...
    # Lagrange inversion: [a^k] Q^m = (m/k) [Q^(k-m)] (Q/a(Q))^k
    b = a[1:] + [mpf(0)]
    rec = [mpf(0)] * N
    rec[0] = 1 / b[0]
    for k in range(1, N):
        rec[k] = -sum(b[i] * rec[k - i] for i in range(1, k + 1)) * rec[0]
    Qpow = [[mpf(0)] * N for _ in range(N)]
    pw = [mpf(1)] + [mpf(0)] * (N - 1)
    for k in range(1, N):
        pw = mul(pw, rec)
        for m in range(1, k + 1):
            Qpow[m][k] = pw[k - m] * m / k
    for m in range(1, N):
        co = [mpf(0)] * N
        r = 0
        while m * (2 * r + 1) < N:
            for k in range(N):
                co[k] += (-1) ** r * Qpow[m * (2 * r + 1)][k]
            r += 1
        MODES[(m, N, key)] = [2 * z / m for z in co]


def ellipse_lift(a, om, x, N=None):
    """Exact lift Phi (N None) or its Taylor truncation at order N-1 in a, at the point x = t - omega/2."""
    if N is None:
        Q = nome(a, om)
        M = 1
        while abs(Q) ** M > mpf(10) ** (-mp.mp.dps - 5):
            M += 1
        return x + sum(2 * Q ** m / (m * (1 + Q ** (2 * m))) * mp.sin(2 * m * x) for m in range(1, M))
    prepare_modes(om, N)
    out = x
    for m in range(1, N):
        co = mode_series(m, om, N)
        out += sum(co[k] * a ** k for k in range(m, N)) * mp.sin(2 * m * x)
    return out


def ellipse_sup(a, p, q, N, starts=2):
    om = 2 * PI * p / q
    E = Ellipse(1)
    best = mpf(0)
    for i in range(starts):
        t0 = 2 * PI * (i + mpf(1) / 3) / (q * starts)
        ph = [ellipse_lift(a, om, t0 + j * om - om / 2, N) for j in range(q)]
        best = max(best, max(abs(e) for e in residual(E, a, om, ph)))
    return best


def Q1(p, q):
    return 1 / (8 * mp.cos(PI * p / q) ** 2)


# ================================================================ CLAIM 1
def claim1(rng):
    print("CLAIM 1 tests: typical families, every degree n")
    # (a) the lower bound |W| >= 4 on the box of the proof
    worst = mpf(100)
    for q in list(range(3, 40)) + [100, 1000, 10 ** 5]:
        for w0 in (-1, 0, 1):
            for w1 in (-1, 0, 1):
                a, b = mpf(w0) / 40, mpf(w1) / 40
                om = 2 * PI / q
                t0, t1 = om * (mpf(1) / 2 + a), om * (mpf(1) / 2 + b)
                z = PI / 2 / q
                W = 0
                for (ps, th, sg) in ((z - t0, t0, 1), (z + t1, t1, -1)):
                    W += -q * mp.sin(q * ps) * mp.sin(th) + sg * mp.cos(q * ps) * mp.cos(th)
                worst = min(worst, W)
    check(1, "W(t*) >= 4 at the corners and centre of the box |w| <= 1/40", worst >= 4, "min %s" % f(worst))
    # (b) E is affine in the coefficient of order chi, with slope eps^chi W, for random families
    for n in (1, 2, 3):
        q = 6 * n if n < 3 else 12
        chi = q // n
        M = 2
        terms = {k: [(n * k, mpf(rng.uniform(-1, 1)) * M ** k, mpf(0))] for k in range(1, chi)}
        if n > 1:
            terms[1].append((1, mpf(rng.uniform(-1, 1)), mpf(rng.uniform(-1, 1))))
        eps, t0, om = mpf("0.004"), mpf("0.123"), 2 * PI / q
        phi, solv = lift_coeffs(Harmonics(terms), 1, q, chi, t0)
        val = [sum(phi[k][j] * eps ** k for k in range(chi)) for j in range(q)]
        res = []
        for c in (0, 1, 5):
            tt = dict(terms)
            tt[chi] = [(q, mpf(c), mpf(0))]
            res.append(residual(Harmonics(tt), eps, om, val))
        W = [(res[1][j] - res[0][j]) / eps ** chi for j in range(q)]
        aff = max(abs(res[2][j] - res[0][j] - 5 * eps ** chi * W[j]) / eps ** chi for j in range(q))
        # W from the formula of the proof
        d = mpf(0)
        for j in range(q):
            v = [val[j], val[(j + 1) % q] + (2 * PI if j + 1 >= q else 0), val[(j + 2) % q] + (2 * PI if j + 2 >= q else 0)]
            w = 0
            for (x, y, sg) in ((v[0], v[1], 1), (v[1], v[2], -1)):
                ps, th = (x + y) / 2, (y - x) / 2
                w += -q * mp.sin(q * ps) * mp.sin(th) + sg * mp.cos(q * ps) * mp.cos(th)
            d = max(d, abs(w - W[j]))
        check(1, "n=%d q=%d: E affine in c_chi with slope eps^chi W" % (n, q), aff < 1e-30 and d < 1e-30 and solv < 1e-40,
              "errors %s %s" % (f(aff), f(d)))
    # (c) samples: random families with |c_k| <= M^k, M = 3, compared with the proposed bound |eps|^{q/n}
    eps = mpf("0.002")
    for n, qs in ((2, (12, 20, 28)), (3, (12, 24, 36))):
        rat = []
        for q in qs:
            chi = q // n
            terms = {k: [(n * k, mpf(rng.uniform(-1, 1)) * 3 ** k, mpf(0))] for k in range(1, chi + 6)}
            sup, _ = sup_from_definition(Harmonics(terms), 1, q, chi, eps, 4)
            rat.append((sup / eps ** (mpf(q) / n), 4 * mpf(3) ** chi / q ** 2))
        check(1, "n=%d random sample, M=3, q=%s: sup|E|/eps^(q/n) exceeds 4 M^(q/n)/q^2" % (n, qs),
              all(x > y for x, y in rat), " ".join(f(x) for x, _ in rat))


# ================================================================ CLAIM 2
def claim2():
    print("CLAIM 2 tests: ellipse family sqrt(1+16 eps cos 2 psi), p=1")
    for eps in (mpf("0.005"), mpf("-0.001")):
        rows = []
        for q in (16, 24, 32, 40, 48, 56, 64, 72):
            sup = ellipse_sup(16 * eps, 1, q, q // 2)
            rows.append((q, sup / abs(eps) ** (q // 2), sup * mpf(q) ** 3 / (Q1(1, q) * 16 * abs(eps)) ** (q // 2)))
        check(2, "eps=%s: ratio sup|E|/|eps|^(q/2) grows" % f(eps), all(rows[i + 1][1] > 100 * rows[i][1] for i in range(7)),
              " ".join("q=%d:%s" % (q, f(r)) for q, r, _ in rows))
        check(2, "eps=%s: q^3 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1" % f(eps), min(r[2] for r in rows) > 1,
              "min %s" % f(min(r[2] for r in rows)))
    for q in (16, 24, 32):
        d, solv = sup_from_definition(Ellipse(16), 1, q, q // 2, mpf("0.005"), 2)
        c = ellipse_sup(mpf("0.08"), 1, q, q // 2)
        check(2, "q=%d: recursion from the definition agrees with the closed form" % q, abs(d / c - 1) < 1e-20,
              "sup %s, relative difference %s" % (f(d), f(abs(d / c - 1))))
    # n = 3 for the same family: chi = ceil(q/3)
    r = []
    for q in (24, 48, 72):
        N = -(-q // 3)
        r.append(ellipse_sup(mpf("0.08"), 1, q, N) / mpf("0.005") ** N)
    check(2, "same family with n=3, eps=0.005, q=24,48,72: ratio grows", r[0] > 100 and r[1] > 100 * r[0] and r[2] > 100 * r[1],
          " ".join(f(x) for x in r))
    # negative control: M = 1, p = 1 must not be flagged
    r = [ellipse_sup(mpf("0.02"), 1, q, q // 2) / mpf("0.02") ** (q // 2) for q in (16, 32, 48)]
    check(2, "negative control: M=1, p=1 shows no violation", max(r) < 1, " ".join(f(x) for x in r))
    # translated ellipse, odd q allowed
    class Tr(Ellipse):
        def series(self, psi):
            h, dh = Ellipse.series(self, psi)
            c, s = s_cos_sin(psi)
            h[1:] = h[1:] + c[:-1]
            dh[1:] = dh[1:] - s[:-1]
            return h, dh

        def value(self, psi, eps):
            h, dh = Ellipse.value(self, psi, eps)
            return h + eps * mp.cos(psi), dh - eps * mp.sin(psi)
    for q in (15, 17, 20):
        chi = (q + 1) // 2
        d, solv = sup_from_definition(Tr(16), 1, q, chi, mpf("0.005"), 2)
        c = ellipse_sup(mpf("0.08"), 1, q, chi)
        check(2, "q=%d translated ellipse (no central symmetry): same residual" % q, abs(d / c - 1) < 1e-20,
              "ratio to eps^(q/2): %s" % f(d / mpf("0.005") ** (mpf(q) / 2)))


# ================================================================ CLAIM 3
def claim3():
    print("CLAIM 3 tests: unscaled ellipse sqrt(1+eps cos 2 psi), rotation numbers near 1/2")
    eps = mpf("0.002")
    for pq in (((7, 16), (11, 26), (17, 40), (27, 64)), ((9, 20), (13, 28), (19, 42), (29, 64))):
        rat, low = [], []
        for p, q in pq:
            sup = ellipse_sup(eps, p, q, q // 2)
            rat.append(sup / eps ** (q // 2))
            low.append(sup * mpf(q) ** 3 / (Q1(p, q) * eps) ** (q // 2))
        check(3, "p/q in %s: lower bound of the theorem with constant 1" % (["%d/%d" % x for x in pq],), min(low) > 1,
              "ratios " + " ".join(f(x) for x in rat))
    check(3, "ratio at 29/64 is above 1e20 with M=1", rat[-1] > mpf(10) ** 20, f(rat[-1]))
    d, _ = sup_from_definition(Ellipse(1), 11, 26, 13, eps, 2)
    c = ellipse_sup(eps, 11, 26, 13)
    check(3, "11/26: recursion from the definition agrees with the closed form", abs(d / c - 1) < 1e-20, f(abs(d / c - 1)))
    check(3, "threshold 8 cos^2(pi rho) = 1 lies in (0.3849, 0.3850)",
          8 * mp.cos(PI * mpf("0.3849")) ** 2 > 1 > 8 * mp.cos(PI * mpf("0.3850")) ** 2)


# ================================================================ CLAIM 4
def majorant(D, n, p, W, r):
    """The function F(r, W) of the proof. D[k] bounds the l1 norm of h_k + h_k''."""
    e1 = sum(d * r ** k * mp.exp(n * k * PI * p * W) for k, d in D.items())
    e2 = sum(n * k * d * r ** k * mp.exp(n * k * PI * (p + 1) * W) for k, d in D.items())
    H = mpf(1) / 2 + W
    G = 2 * H ** 3 * mp.cosh(PI * H) * e2
    C = H ** 2 * mp.cosh(PI * H)
    return PI / 2 * (PI * p / 2 * G + e1 * C + W ** 2 * mp.exp(PI * W))


def claim4(rng):
    print("CLAIM 4 tests: corrected bound C1 omega^2 (|eps|/r)^chi")
    W = mpf(1) / 40
    fams = [("cos 3 psi", 3, {1: [(3, mpf(1), mpf(0))]}),
            ("random, n=2", 2, {k: [(l, mpf(rng.uniform(-1, 1)), mpf(rng.uniform(-1, 1))) for l in range(1, 2 * k + 1)]
                                for k in range(1, 4)})]
    for name, n, terms in fams:
        D = {k: sum(abs(1 - l * l) * mp.sqrt(A * A + B * B) for l, A, B in lst) for k, lst in terms.items()}
        for p in (1, 2):
            r = mpf(1)
            while majorant(D, n, p, W, r) > W:
                r *= mpf("0.9")
            H = mpf(1) / 2 + W
            C1 = (1 + sum(d * r ** k * mp.exp(n * k * PI * (p + 1) * W) for k, d in D.items())) * H ** 2 * mp.cosh(PI * H)
            good, wm = True, mpf(0)
            for q in (9, 15, 21, 27):
                om = 2 * PI * p / q
                chi = -(-q // n)
                phi, solv = lift_coeffs(Harmonics(terms), p, q, chi, mpf("0.1"))
                w = (np.roll(phi[1:], -1, axis=1) - phi[1:]) / (2 * om)
                tot = max(sum(abs(w[k - 1][j]) * r ** k for k in range(1, chi)) for j in range(q))
                wm = max(wm, tot)
                good &= tot <= W and solv < 1e-40
                for eps in (r / 2, -r / 3):
                    val = [sum(phi[k][j] * eps ** k for k in range(chi)) for j in range(q)]
                    sup = max(abs(e) for e in residual(Harmonics(terms), eps, om, val))
                    good &= sup <= C1 * om ** 2 * (abs(eps) / r) ** chi
            check(4, "%s, p=%d: explicit r=%s, C1=%s, bound holds for q=9..27" % (name, p, f(r), f(C1)), good,
                  "sum r^k|w_k| <= %s (allowed 0.025)" % f(wm))
    # norm of P = omega/delta outside qZ
    ok = True
    for q in range(3, 80):
        for p in range(1, (q + 1) // 2):
            if mp.libmp.gcd(p, q) == 1:
                m = max(float(PI * p / q) / abs(np.sin(np.pi * ((p * l) % q) / q)) for l in range(1, q))
                ok &= m <= np.pi * p / 2 + 1e-9
    check(4, "omega/|exp(i l omega)-1| <= pi p/2 for q < 80, all p, all l", ok)


# ================================================================ CLAIM 5
def claim5(rng):
    print("CLAIM 5 tests: exact identities")
    # E = int R(z+s) sin s ds and delta Y = 2E + 2 int R'(z+s)(1-cos s) ds for arbitrary three angles
    w1 = w2 = mpf(0)
    for _ in range(12):
        T = [(l, mpf(rng.uniform(-.1, .1)), mpf(rng.uniform(-.1, .1))) for l in range(1, 6)]
        H = Harmonics({1: T})
        R = lambda x: 1 + sum((1 - l * l) * (A * mp.cos(l * x) + B * mp.sin(l * x)) for l, A, B in T)
        dR = lambda x: sum((1 - l * l) * l * (B * mp.cos(l * x) - A * mp.sin(l * x)) for l, A, B in T)
        t0, t1, z = [mpf(rng.uniform(0.1, 1.4)) for _ in range(2)] + [mpf(rng.uniform(0, 6))]
        (h0, d0), (h1, d1) = H.value(z - t0, mpf(1)), H.value(z + t1, mpf(1))
        E = d1 * mp.sin(t1) + d0 * mp.sin(t0) - h1 * mp.cos(t1) + h0 * mp.cos(t0)
        I1 = mp.quad(lambda s: R(z + s) * mp.sin(s), [-t0, 0, t1])
        I2 = mp.quad(lambda s: dR(z + s) * (1 - mp.cos(s)), [-t0, 0, t1])
        dY = 2 * R(z + t1) * (1 - mp.cos(t1)) - 2 * R(z - t0) * (1 - mp.cos(t0))
        w1, w2 = max(w1, abs(E - I1)), max(w2, abs(dY - 2 * E - 2 * I2))
    check(5, "E = int R sin and delta Y identity, random data", w1 < 1e-40 and w2 < 1e-40, "%s %s" % (f(w1), f(w2)))
    # exact ellipse lift
    E = Ellipse(1)
    w = mpf(0)
    for a, p, q in ((mpf("0.1"), 1, 7), (mpf("-0.2"), 1, 30), (mpf("0.05"), 2, 5), (mpf("0.01"), 9, 20), (mpf("0.3"), 1, 9)):
        om = 2 * PI * p / q
        w = max(w, max(abs(e) for e in residual(E, a, om, [ellipse_lift(a, om, mpf("0.3") + j * om) for j in range(q)])))
    check(5, "exact ellipse lift has zero residual", w < 1e-50, f(w))
    a, om = mpf("0.1"), 2 * PI / 7
    Q = nome(a, om) * mpf("1.001")
    ph = [x + sum(2 * Q ** m / (m * (1 + Q ** (2 * m))) * mp.sin(2 * m * x) for m in range(1, 60))
          for x in [mpf("0.3") + j * om for j in range(7)]]
    bad = max(abs(e) for e in residual(E, a, om, ph))
    check(5, "negative control: nome changed by 0.1 percent gives a residual", bad > 1e-7, f(bad))
    # Q = Q1 a (1 + beta a^2 + O(a^4))
    ok = True
    for x in (mpf("0.01"), mpf("0.1"), mpf("0.2"), mpf("0.3"), mpf("0.35"), mpf("0.42"), mpf("0.45")):
        om = 2 * PI * x
        c = mp.cos(om)
        beta = (1 + 3 * c + c * c) / (4 * (1 + c) ** 2)
        a = mpf("1e-5")
        b = (nome(a, om) / (a / (8 * mp.cos(om / 2) ** 2)) - 1) / a ** 2
        ok &= abs(b - beta) < 1e-5
    check(5, "Q/(Q1 a) = 1 + beta a^2 + ..., beta = (1+3c+c^2)/(4(1+c)^2)", ok)
    # L D formula: Phi' solves the linearised equation, S_12 = R sin(theta)/2
    x0, x1 = mpf("0.4"), mpf("1.1")
    S = lambda x, y: 2 * E.value((x + y) / 2, a)[0] * mp.sin((y - x) / 2)
    a = mpf("0.1")
    lhs = mp.diff(S, (x0, x1), (1, 1))
    rhs = E.curv((x0 + x1) / 2, a) * mp.sin((x1 - x0) / 2) / 2
    check(5, "S_12 = R(psi) sin(theta)/2", abs(lhs - rhs) < 1e-15, f(abs(lhs - rhs)))


def main():
    rng = random.Random(12475)
    print("python %s, numpy %s, mpmath %s, %d digits" % (sys.version.split()[0], np.__version__, mp.__version__, mp.mp.dps))
    claim1(rng)
    claim2()
    claim3()
    claim4(rng)
    claim5(rng)
    text = {1: "typical families of every degree n violate the bound (tests of the proof of Theorem 1)",
            2: "ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate it at every small eps (Theorem 2)",
            3: "the unscaled ellipse violates it for p/q near 1/2, no constant is uniform in p (Theorem 2)",
            4: "the corrected bound C1 omega^2 (|eps|/r)^chi holds for every family at fixed p (Theorem 3)",
            5: "the exact identities behind the three theorems"}
    good = True
    for c in sorted(text):
        res = all(OK[c])
        good &= res
        print("CLAIM %d: %s  %s [%d checks]" % (c, "PASS" if res else "FAIL", text[c], len(OK[c])))
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
EOF
time python3 -I verify.py > runs/v1.log 2>&1; tail -60 runs/v1.log | cut -c1-330

description:
Write and run the verification program

timeout:
600000
````

### TOOL RESULT  2026-12-25T17:29:58

````
real	0m27.669s
user	0m27.619s
sys	0m0.032s
python 3.12.9, numpy 2.3.4, mpmath 1.4.1, 60 digits
CLAIM 1 tests: typical families, every degree n
   [ok] W(t*) >= 4 at the corners and centre of the box |w| <= 1/40 min 5.138
   [ok] n=1 q=6: E affine in c_chi with slope eps^chi W errors 7.596e-47 1.926e-47
   [ok] n=2 q=12: E affine in c_chi with slope eps^chi W errors 1.329e-46 3.521e-47
   [ok] n=3 q=12: E affine in c_chi with slope eps^chi W errors 2.431e-51 4.392e-52
   [ok] n=2 random sample, M=3, q=(12, 20, 28): sup|E|/eps^(q/n) exceeds 4 M^(q/n)/q^2 7148.0 4.648e+7 6.868e+10
   [ok] n=3 random sample, M=3, q=(12, 24, 36): sup|E|/eps^(q/n) exceeds 4 M^(q/n)/q^2 1.778e+4 4.811e+8 1.422e+12
CLAIM 2 tests: ellipse family sqrt(1+16 eps cos 2 psi), p=1
   [ok] eps=0.005: ratio sup|E|/|eps|^(q/2) grows q=16:5.084e+6 q=24:7.773e+10 q=32:1.747e+15 q=40:4.938e+19 q=48:1.618e+24 q=56:5.873e+28 q=64:2.311e+33 q=72:9.627e+37
   [ok] eps=0.005: q^3 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1 min 5.964e+7
   [ok] eps=-0.001: ratio sup|E|/|eps|^(q/2) grows q=16:5.099e+6 q=24:7.783e+10 q=32:1.744e+15 q=40:4.903e+19 q=48:1.608e+24 q=56:5.838e+28 q=64:1.556e+35 q=72:3.112e+47
   [ok] eps=-0.001: q^3 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1 min 5.981e+7
   [ok] q=16: recursion from the definition agrees with the closed form sup 1.986e-12, relative difference 1.567e-49
   [ok] q=24: recursion from the definition agrees with the closed form sup 1.898e-17, relative difference 0.0
   [ok] q=32: recursion from the definition agrees with the closed form sup 2.666e-22, relative difference 2.918e-40
   [ok] same family with n=3, eps=0.005, q=24,48,72: ratio grows 1.662e+6 5.327e+14 4.861e+23
   [ok] negative control: M=1, p=1 shows no violation 0.001187 9.458e-5 2.03e-5
   [ok] q=15 translated ellipse (no central symmetry): same residual ratio to eps^(q/2): 4.329e+5
   [ok] q=17 translated ellipse (no central symmetry): same residual ratio to eps^(q/2): 4.811e+6
   [ok] q=20 translated ellipse (no central symmetry): same residual ratio to eps^(q/2): 5.941e+8
CLAIM 3 tests: unscaled ellipse sqrt(1+eps cos 2 psi), rotation numbers near 1/2
   [ok] p/q in ['7/16', '11/26', '17/40', '27/64']: lower bound of the theorem with constant 1 ratios 1.698e+7 6.301e+10 5.214e+17 4.523e+28
   [ok] p/q in ['9/20', '13/28', '19/42', '29/64']: lower bound of the theorem with constant 1 ratios 1.909e+11 3.086e+20 1.273e+27 5.436e+42
   [ok] ratio at 29/64 is above 1e20 with M=1 5.436e+42
   [ok] 11/26: recursion from the definition agrees with the closed form 4.709e-36
   [ok] threshold 8 cos^2(pi rho) = 1 lies in (0.3849, 0.3850) 
CLAIM 4 tests: corrected bound C1 omega^2 (|eps|/r)^chi
   [ok] cos 3 psi, p=1: explicit r=0.0002697, C1=0.7462, bound holds for q=9..27 sum r^k|w_k| <= 0.0003752 (allowed 0.025)
   [ok] cos 3 psi, p=2: explicit r=0.0001161, C1=0.745, bound holds for q=9..27 sum r^k|w_k| <= 0.0002323 (allowed 0.025)
   [ok] random, n=2, p=1: explicit r=0.001456, C1=0.747, bound holds for q=9..27 sum r^k|w_k| <= 0.0005608 (allowed 0.025)
   [ok] random, n=2, p=2: explicit r=0.0006962, C1=0.7455, bound holds for q=9..27 sum r^k|w_k| <= 0.0003089 (allowed 0.025)
   [ok] omega/|exp(i l omega)-1| <= pi p/2 for q < 80, all p, all l 
CLAIM 5 tests: exact identities
   [ok] E = int R sin and delta Y identity, random data 3.112e-61 7.001e-61
   [ok] exact ellipse lift has zero residual 3.656e-60
   [ok] negative control: nome changed by 0.1 percent gives a residual 1.61e-5
   [ok] Q/(Q1 a) = 1 + beta a^2 + ..., beta = (1+3c+c^2)/(4(1+c)^2) 
   [ok] S_12 = R(psi) sin(theta)/2 0.0
CLAIM 1: PASS  typical families of every degree n violate the bound (tests of the proof of Theorem 1) [6 checks]
CLAIM 2: PASS  ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate it at every small eps (Theorem 2) [12 checks]
CLAIM 3: PASS  the unscaled ellipse violates it for p/q near 1/2, no constant is uniform in p (Theorem 2) [5 checks]
CLAIM 4: PASS  the corrected boun
[... 156 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:30:15

````
command:
cd /WORK/out; cat > ../patch.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
r('mp.mp.dps = 60','mp.mp.dps = 130')
r('with 60 digits,','with 130 digits,')
r('tol=mpf(10) ** (-110),','tol=mpf(10) ** (-2 * mp.mp.dps + 20),')
r('maxsteps=60)','maxsteps=80)')
r('for j in range(1, 14))\n        tz','for j in range(1, 24))\n        tz')
r('for j in range(1, 14))\n        return','for j in range(1, 24))\n        return')
r('''        best = max(best, max(abs(e) for e in residual(E, a, om, ph)))
    return best''','''        best = max(best, max(abs(e) for e in residual(E, a, om, ph)))
    assert best > mpf(10) ** (25 - mp.mp.dps), "residual is at the rounding level, raise the precision"
    return best''')
r('''        solv = max(solv, w)
    return best, solv''','''        solv = max(solv, w)
    assert best > mpf(10) ** (25 - mp.mp.dps), "residual is at the rounding level, raise the precision"
    return best, solv''')
r('''all(rows[i + 1][1] > 100 * rows[i][1] for i in range(7)),''','''all(100 * rows[i][1] < rows[i + 1][1] < 10 ** 6 * rows[i][1] for i in range(7)),''')
r('''"errors %s %s" % (f(aff), f(d)))''','''"errors %s %s" % (f(aff), f(d)))''')
r('''Run:  python3 -I verify.py      (needs mpmath and numpy, one core, a few minutes)''','''Run:  python3 -I verify.py        (needs mpmath and numpy, one core, about a minute)
      python3 -I verify.py 2 4    (only the listed claims)''')
r('''    claim1(rng)
    claim2()
    claim3()
    claim4(rng)
    claim5(rng)
''','''    want = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]
    for c, fun in ((1, claim1), (2, claim2), (3, claim3), (4, claim4), (5, claim5)):
        if c in want:
            fun(random.Random(12475 + c))
''')
r('    rng = random.Random(12475)\n','')
r('def claim2():','def claim2(_rng):'); r('def claim3():','def claim3(_rng):')
r('    for c in sorted(text):','    for c in want:')
open(p,'w').write(s)
EOF
python3 -I ../patch.py verify.py; date -u
for i in 1 2 3 4 5; do ( /usr/bin/time -f "%es" timeout 550 python3 -I verify.py $i > runs/c$i.log 2>&1 ) & done; wait
for i in 1 2 3 4 5; do grep -v '^python\|tests:' runs/c$i.log | cut -c1-330; done

description:
Raise precision, add rounding guard, run claims in parallel

timeout:
600000
````

### TOOL RESULT  2026-12-25T17:30:30

````
Fri Dec 25 17:30:15 UTC 2026
[1]   Done                    ( /usr/bin/time -f "%es" timeout 550 python3 -I verify.py $i > runs/c$i.log 2>&1 )
[2]   Done                    ( /usr/bin/time -f "%es" timeout 550 python3 -I verify.py $i > runs/c$i.log 2>&1 )
[3]   Done                    ( /usr/bin/time -f "%es" timeout 550 python3 -I verify.py $i > runs/c$i.log 2>&1 )
[4]-  Done                    ( /usr/bin/time -f "%es" timeout 550 python3 -I verify.py $i > runs/c$i.log 2>&1 )
[5]+  Done                    ( /usr/bin/time -f "%es" timeout 550 python3 -I verify.py $i > runs/c$i.log 2>&1 )
   [ok] W(t*) >= 4 at the corners and centre of the box |w| <= 1/40 min 5.138
   [ok] n=1 q=6: E affine in c_chi with slope eps^chi W errors 1.376e-116 3.488e-117
   [ok] n=2 q=12: E affine in c_chi with slope eps^chi W errors 2.752e-116 5.688e-117
   [ok] n=3 q=12: E affine in c_chi with slope eps^chi W errors 3.522e-121 7.006e-122
   [ok] n=2 random sample, M=3, q=(12, 20, 28): sup|E|/eps^(q/n) exceeds 4 M^(q/n)/q^2 9.289e+4 8.011e+8 1.479e+14
   [ok] n=3 random sample, M=3, q=(12, 24, 36): sup|E|/eps^(q/n) exceeds 4 M^(q/n)/q^2 5265.0 5.791e+6 1.884e+13
CLAIM 1: PASS  typical families of every degree n violate the bound (tests of the proof of Theorem 1) [6 checks]
14.73s
   [ok] eps=0.005: ratio sup|E|/|eps|^(q/2) grows q=16:5.084e+6 q=24:7.773e+10 q=32:1.747e+15 q=40:4.938e+19 q=48:1.618e+24 q=56:5.873e+28 q=64:2.311e+33 q=72:9.627e+37
   [ok] eps=0.005: q^3 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1 min 5.964e+7
   [ok] eps=-0.001: ratio sup|E|/|eps|^(q/2) grows q=16:5.099e+6 q=24:7.783e+10 q=32:1.744e+15 q=40:4.903e+19 q=48:1.608e+24 q=56:5.838e+28 q=64:2.292e+33 q=72:9.546e+37
   [ok] eps=-0.001: q^3 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1 min 5.981e+7
   [ok] q=16: recursion from the definition agrees with the closed form sup 1.986e-12, relative difference 5.675e-120
   [ok] q=24: recursion from the definition agrees with the closed form sup 1.898e-17, relative difference 0.0
   [ok] q=32: recursion from the definition agrees with the closed form sup 2.666e-22, relative difference 4.228e-110
   [ok] same family with n=3, eps=0.005, q=24,48,72: ratio grows 1.662e+6 5.327e+14 4.861e+23
   [ok] negative control: M=1, p=1 shows no violation 0.001187 9.458e-5 2.03e-5
   [ok] q=15 translated ellipse (no central symmetry): same residual ratio to eps^(q/2): 4.329e+5
   [ok] q=17 translated ellipse (no central symmetry): same residual ratio to eps^(q/2): 4.811e+6
   [ok] q=20 translated ellipse (no central symmetry): same residual ratio to eps^(q/2): 5.941e+8
CLAIM 2: PASS  ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate it at every small eps (Theorem 2) [12 checks]
5.71s
   [ok] p/q in ['7/16', '11/26', '17/40', '27/64']: lower bound of the theorem with constant 1 ratios 1.698e+7 6.301e+10 5.214e+17 3.492e+28
   [ok] p/q in ['9/20', '13/28', '19/42', '29/64']: lower bound of the theorem with constant 1 ratios 1.909e+11 3.086e+20 1.273e+27 5.436e+42
   [ok] ratio at 29/64 is above 1e20 with M=1 5.436e+42
   [ok] 11/26: recursion from the definition agrees with the closed form 3.401e-105
   [ok] threshold 8 cos^2(pi rho) = 1 lies in (0.3849, 0.3850) 
CLAIM 3: PASS  the unscaled ellipse violates it for p/q near 1/2, no constant is uniform in p (Theorem 2) [5 checks]
1.69s
   [ok] cos 3 psi, p=1: explicit r=0.0002697, C1=0.7462, bound holds for q=9..27 sum r^k|w_k| <= 0.0003752 (allowed 0.025)
   [ok] cos 3 psi, p=2: explicit r=0.0001161, C1=0.745, bound holds for q=9..27 sum r^k|w_k| <= 0.0002323 (allowed 0.025)
   [ok] random, n=2, p=1: explicit r=0.003381, C1=0.7467, bound holds for q=9..27 sum r^k|w_k| <= 0.0004991 (allowed 0.025)
   [ok] random, n=2, p=2: explicit r=0.001797, C1=0.7455, bound holds for q=9..27 sum r^k|w_k| <= 0.0003043 (allowed 0.025)
   [ok] omega/|exp(i l omega)-1| <= pi p/2 for q < 80, all p, all l 
CLAIM 4: PASS  the corrected bound C1 omega^2 (|eps|/r)^chi holds for every family at fixed p (Theore
[... 428 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T17:31:38

````
query:
resonant caustics billiard deformation of circle exponentially small residual large period q counterexample O(epsilon^{q/n}) bound uniform in q

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T17:31:39

````
query:
github.io OR zenodo note billiards nearly circular "resonant caustics" persistence exponentially small error period q→∞ polynomial deformation 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T17:31:39

````
query:
Lindstedt series at resonance truncated order q/n remainder bound uniform in period twist map (C epsilon)^{q/n} splitting of resonant tori trigonometric polynomial perturbation

mode:
standard
````

### TOOL CALL Bash  2026-12-25T17:31:41

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-12475 | head -5; sed -n '610,672p' /PAPERS/1410.1623.txt | cut -c1-500; python3 -c "
import math;print(math.acos((math.sqrt(5)-3)/2)/2/math.pi, math.acos(8**-.5)/math.pi)"

description:
Check public issues, read Theorem 6 of the length-spectrum paper, compute thresholds
````

### TOOL RESULT  2026-12-25T17:31:44

````
Web search results for query: "resonant caustics billiard deformation of circle exponentially small residual large period q counterexample O(epsilon^{q/n}) bound uniform in q"

Links: [{"title":"High-order persistence of resonant caustics in perturbed circular billiards","url":"https://arxiv.org/pdf/2503.07488"},{"title":"(PDF) High-order persistence of resonant caustics in perturbed circular billiards","url":"https://www.researchgate.net/publication/389748167_High-order_persistence_of_resonant_caustics_in_perturbed_circular_billiards"},{"title":"High-order persistence of resonant caustics in perturbed circular billiards","url":"https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/highorder-persistence-of-resonant-caustics-in-perturbed-circular-billiards/B4470663ABCF007954C499D182C62173"},{"title":"[2503.07488] High-order persistence of resonant caustics in perturbed circular billiards","url":"https://arxiv.org/abs/2503.07488"},{"title":"High-order persistence of resonant caustics in perturbed circular billiards","url":"https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/highorder-persistence-of-resonant-caustics-in-perturbed-circular-billiards/B4470663ABCF007954C499D182C62173"},{"title":"High-order persistence of resonant caustics in perturbed circular ...","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B4470663ABCF007954C499D182C62173/S0143385725102484a.pdf/highorder_persistence_of_resonant_caustics_in_perturbed_circular_billiards.pdf"},{"title":"High-order persistence of resonant caustics in perturbed circular billiards","url":"https://arxiv.org/html/2503.07488"},{"title":"Lecture Notes on Birkhoff Billiards: Dynamics, Integrability and Spectral Rigidity","url":"https://www.researchgate.net/publication/384577714_Lecture_Notes_on_Birkhoff_Billiards_Dynamics_Integrability_and_Spectral_Rigidity"},{"title":"Break-up of resonant invariant curves in billiards and dual billiards associated to perturbed circular tables","url":"https://www.researchgate.net/publication/222684367_Break-up_of_resonant_invariant_curves_in_billiards_and_dual_billiards_associated_to_perturbed_circular_tables"},{"title":"Nearly circular domains which are integrable close to the boundary are ellipses","url":"https://arxiv.org/pdf/1705.10601"}]

I ran one search. It found the main persistence result this query refers to, but nothing specific about an exponentially small residual, a counterexample, or a bound uniform in q.

- **The O(ε^{q/n}) bound:** The relevant paper is "High-order persistence of resonant caustics in perturbed circular billiards" (arXiv 2503.07488, published in *Ergodic Theory and Dynamical Systems*). Its main result is that resonant caustics of period q keep persisting to an order of roughly ⌈q/n⌉−1 under any polynomial deformation of degree n (arXiv abstract). The result is stated as an order of persistence, not as a residual bound of the form ε^{q/n}.
- **Method:** The authors use a perturbation theory based on the Bialy-Mironov generating function for convex billiards.
- **Exponentially small phenomena:** The paper lists the asymptotic measure of some exponentially small phenomena as the period q grows among its open problems. So the uniform-in-q exponentially small question appears to be unresolved there, which suggests the counterexample you are looking for is not in this paper.
- **Not found:** The search returned no explicit counterexample and no uniform-in-q estimate for the exponentially small residual. A follow-up search on the paper's open problems or on "exponentially small splitting" in billiards would be the next step.


````

### TOOL RESULT  2026-12-25T17:31:44

````
Web search results for query: "github.io OR zenodo note billiards nearly circular "resonant caustics" persistence exponentially small error period q→∞ polynomial deformation 2026"

Links: [{"title":"High-order persistence of resonant caustics in perturbed circular billiards","url":"https://arxiv.org/html/2503.07488v1"},{"title":"High-order persistence of resonant caustics in perturbed circular billiards","url":"https://arxiv.org/html/2503.07488v2"},{"title":"Mathematics > Dynamical Systems","url":"https://pdf.arxiv.org/abs/2503.07488"},{"title":"resolve-he.cambridge.org","url":"https://resolve-he.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/abs/highorder-persistence-of-resonant-caustics-in-perturbed-circular-billiards/B4470663ABCF007954C499D182C62173"},{"title":"web.mat.upc.edu","url":"https://web.mat.upc.edu/rafael.ramirez/res/pdf/persistence.pdf"},{"title":"1 Introduction","url":"https://www.cambridge.org/core/product/B4470663ABCF007954C499D182C62173/core-reader"},{"title":"Billiards, Caustics, Invariant curves, Melnikov method","url":"https://www.ma.utexas.edu/mp_arc/e/11-118.pdf.mime"},{"title":"Nonpersistence of resonant caustics in perturbed elliptic billiards","url":"https://arxiv.org/pdf/1108.5582"},{"title":"Interior caustics and rigidity near noncircular ellipses","url":"https://arxiv.org/pdf/2610.24848"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/prepub/2011/hdl_2072_182291/Pr1041.pdf"}]

The main papers on this topic turned up, but nothing matched the "exponentially small error" angle or any github.io or Zenodo source.

- **Core result:** Koudjinan and Ramírez-Ros (arXiv 2503.07488) give necessary and sufficient conditions for high-order persistence of resonant caustics in perturbed circular billiards. Their main tool is a perturbation theory built on the Bialy-Mironov generating function. Their headline statement is that caustics of period q keep persisting to order ⌈q/n⌉−1 under any polynomial deformation of degree n. This is the closest match to your "q→∞ polynomial deformation" wording, though it is a polynomial order-of-persistence result, not an exponentially small error bound.
- **Publication status:** A revised version is dated September 2025 and was listed as forthcoming in Ergodic Theory & Dynamical Systems. A later reference list cites it as ETDS 46 (2026), no. 2, 514–542, DOI 10.1017/etds.2025.10248.
- **First-order background:** Earlier work by Ramírez-Ros and by Pinto-de-Carvalho and Ramírez-Ros covers first-order persistence and break-up of resonant caustics. These are the standard references the new paper builds on.

I did not find any 2026 github.io or Zenodo note with the exponentially small error estimate, so that specific claim remains unverified. A follow-up search on the exponentially small error or the Zenodo record would be needed to check it.


````

### TOOL RESULT  2026-12-25T17:31:46

````
Web search results for query: "Lindstedt series at resonance truncated order q/n remainder bound uniform in period twist map (C epsilon)^{q/n} splitting of resonant tori trigonometric polynomial perturbation"

Links: [{"title":"Methods for the analysis of the Lindstedt series for KAM tori and renormalizability in classical mechanics","url":"https://arxiv.org/pdf/chao-dyn/9506004"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0601032"},{"title":"ddd.uab.cat","url":"https://ddd.uab.cat/pub/prepub/2012/hdl_2072_206093/Pr1132.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0107012"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/chao-dyn/9812004"},{"title":"Lindstedt series, ultraviolet divergences and Moser's theorem","url":"https://arxiv.org/pdf/chao-dyn/9511009"},{"title":"KAM theory in configuration space and cancellations in the Lindstedt series","url":"https://arxiv.org/pdf/0912.2836"},{"title":"Lindstedt series for periodic solutions of beam equations with quadratic and velocity dependent nonlinearities","url":"https://arxiv.org/pdf/math/0505283"},{"title":"Lindstedt series and Kolmogorov theorem","url":"https://arxiv.org/pdf/chao-dyn/9503007"},{"title":"Resonances and Phase Locking Phenomena for Foliation Preserving Torus Maps","url":"https://arxiv.org/pdf/2203.09146"}]

The single search didn't turn up a source that matches your exact setup, which combines a truncated Lindstedt series at resonance, a q/n remainder bound, a twist map, and trigonometric polynomial perturbations. The closest material is in these results:

- **Resonant-tori Lindstedt series with a bound on the perturbation.** Gallavotti and Gentile study hyperbolic tori at resonance via the Lindstedt series, and report a remainder controlled by a power of the perturbation parameter times a power of the order factorial ([arXiv math-ph/0107012](https://arxiv.org/pdf/math-ph/0107012)). Their result is for divergent series summed by renormalization-group methods, not a truncation estimate.
- **Resonant normal forms with small remainder.** Bounemoura gives resonant normal forms with a small remainder for near-integrable Hamiltonians at quasi-periodic frequencies, and applies them to exponentially small splitting of invariant manifolds for hyperbolic tori ([CRM preprint 1132](https://ddd.uab.cat/pub/prepub/2012/hdl_2072_206093/Pr1132.pdf)). This is the closest match to the splitting part of your query, though the setting is Gevrey Hamiltonians rather than twist maps.
- **Resonance-based tree bounds.** Gentile's work on Lindstedt series for KAM tori treats resonant lines in tree expansions and bounds them ([arXiv chao-dyn/9506004](https://arxiv.org/pdf/chao-dyn/9506004)). Related work on cancellations in the series is in [arXiv 0912.2836](https://arxiv.org/pdf/0912.2836).
- **Twist/torus maps.** A 2022 paper on foliation-preserving torus maps formulates a Lindstedt series for the invariant surface generated by a resonance ([arXiv 2203.09146](https://arxiv.org/pdf/2203.09146)). It is the only result here about twist-type maps, but it gives no (Cε)^{q/n} bound.

I did not find a source that states a truncation at order q/n with a (Cε)^{q/n} remainder for twist maps with trigonometric polynomial perturbations. The search would need to be repeated with terms like "twist map Lindstedt" or "Moser twist theorem resonance" to look for it, or the snippets above would need to be checked against the full papers.


````

### TOOL RESULT  2026-12-25T17:31:47

````
Fri Dec 25 17:31:46 UTC 2026
0 issue(s) name PC-12475
perturbation in $y$ of the integrable twist map ( 9 ).
The final result is stated in the following theorem.

###### Theorem 3 .

Let $f:\mathbb{T}\times I\to\mathbb{T}\times I$ be an analytic map with
a $(a_{*},b_{*})$-analytic RIC $C$ of fixed points such that
$C\subset\mathbb{T}\times I$,
$C=\mathbb{T}\times\{r_{-}\}$ for a finite $r_{-}$,
or $C=\mathbb{T}\times\{r_{+}\}$ for a finite $r_{+}$.
Let $m\geq 2$ be an arbitrary order.
Let $\alpha\in(0,a_{*})$.
There exist constants $K>0$ and $b^{\prime}_{*}\in(0,b_{*})$ such that,
if $b\in(0,b^{\prime}_{*})$, then there exists an analytic change of variables
$(x,y)=\Phi(\xi,\eta)$ such that:

1.

It is uniformly (with respect to $b$ ) close to the identity on
$\mathbb{T}\times(-b,b)$ . That is,

$x=\xi+\Or(\eta),\qquad y=\eta+\Or(\eta^{2}),\qquad\det[{\rm D}\Phi(\xi,\eta)]=1+\Or(\eta),$

for all $(\xi,\eta)\in\mathbb{T}\times(-b,b)$ ,
where the $\Or(\eta)$ and $\Or(\eta^{2})$ terms are uniform in $b$ ; and

2.

The transformed map $(\xi,\eta)\mapsto(\xi_{1},\eta_{1})$ is real analytic
and has the intersection property on the cylinder $\mathbb{T}\times(-b,b)$ .
Besides, it has the form

$\xi_{1}=\xi+\eta+\eta^{m}g_{1}(\xi,\eta),\qquad\eta_{1}=\eta+\eta^{m+1}g_{2}(\xi,\eta),$

(10)

where $|g_{j}(\xi,\eta)|\leq K\rme^{-2\pi\alpha/b}$
and $|\partial_{i}g_{j}(\xi,\eta)|\leq Kb^{-2}$
for all $(\xi,\eta)\in\mathbb{T}\times(-b,b)$ .

The proof can be found in Section 5 .

Consider a perturbed Hamiltonian system which is close to an integrable system.
It is known that, under the appropriate nondegeneracy conditions,
the measure of the set of tori which decompose under the perturbation
can be bounded from above by a quantity of order $\sqrt{\epsilon}$,
$\epsilon$ being the perturbation parameter [ 28 , 31 ] .
Neishtadt [ 28 ] also considered a context where the perturbation
becomes exponentially small in some parameter $\epsilon$ and hence
the measure of the complementary set
which is cut out from phase space by the invariant tori is of order
$\rme^{-c/\epsilon}$, $c$ being a positive constant.
This argument could be applied to our context.
First, any neighbourhood of an analytic resonant RIC (or resonant boundary)
of an analytic exact twist map contains infinitely many RICs.
Second, the area of the complementary of the RICs in any of such neighbourhoods
is exponentially small in the size of the neighbourhood.
Third, the gaps between the RICs are exponentially small in their distance
to the resonant RIC.
The first result follows from the classical Moser twist theorem [ 33 ] .
The others follow from the ideas explained above.

### 2.2 Difference of periodic actions
0.3123764311071713 0.3849732719186921
````

### TOOL CALL Bash  2026-12-25T17:32:11

````
command:
cd /WORK; cat >> notes.md <<'EOF'
17:35 verify.py passes at 130 digits (60 was too few for eps=-0.001,q>=64). Searches repeated, nothing found. T2 constant is q^-4 in the proof, rho*=0.31238. Now writing out/proof.md etc.
EOF
cat > patch2.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('''sup * mpf(q) ** 3 / (Q1(1, q) * 16 * abs(eps)) ** (q // 2)))''','''sup * mpf(q) ** 4 / (Q1(1, q) * 16 * abs(eps)) ** (q // 2)))''')
r('eps=%s: q^3 sup|E|','eps=%s: q^4 sup|E|')
r('low.append(sup * mpf(q) ** 3','low.append(sup * mpf(q) ** 4')
r('''    # n = 3 for the same family: chi = ceil(q/3)
''','''    # the mode 2m, m = N-2, of Phi minus its truncation: |d_m| >= |beta| a^2 y^m / (4m), y = max(|Q|, Q1|a|)
    ok = True
    for a in (mpf("0.08"), mpf("-0.03"), mpf("0.01")):
        for p, q in ((1, 12), (1, 40), (1, 200), (1, 1000), (2, 51), (9, 20), (21, 50), (171, 400)):
            N = (q + 1) // 2
            m, om = N - 2, 2 * PI * p / q
            c, Q, q1 = mp.cos(om), nome(a / 4, om), Q1(p, q)
            aa = a / 4
            beta = (1 + 3 * c + c * c) / (4 * (1 + c) ** 2)
            d = 2 * (Q ** m / (1 + Q ** (2 * m)) - (q1 * aa) ** m) / m
            ok &= abs(d) >= abs(beta) * aa ** 2 / (4 * m) * max(abs(Q), q1 * abs(aa)) ** m
    check(2, "mode inequality of the proof, q up to 1000", ok)
    # n = 3 for the same family: chi = ceil(q/3)
''')
r('''    # L D formula: Phi' solves the linearised equation, S_12 = R sin(theta)/2
''','''    # linear part of the residual: Phi'(t+w) L[Phi' v] = delta(b delta v), b = S_12 Phi'(t) Phi'(t+w)
    a, om, x = mpf("0.1"), 2 * PI / 9, mpf("0.7")
    ex = lambda z: ellipse_lift(a, om, z)
    X = [ex(x + j * om) for j in range(3)]
    dX = [mp.diff(ex, x + j * om) for j in range(3)]
    v = [mpf("0.3"), mpf("-0.8"), mpf("0.45")]

    def EE(h):
        Y = [X[j] + h * dX[j] * v[j] for j in range(3)]
        out = 0
        for (u0, u1, sg) in ((Y[0], Y[1], 1), (Y[1], Y[2], -1)):
            hh, dh = E.value((u0 + u1) / 2, a)
            out += dh * mp.sin((u1 - u0) / 2) + sg * hh * mp.cos((u1 - u0) / 2)
        return out
    b = [E.curv((X[j] + X[j + 1]) / 2, a) * mp.sin((X[j + 1] - X[j]) / 2) / 2 * dX[j] * dX[j + 1] for j in (0, 1)]
    err = abs(dX[1] * mp.diff(EE, 0) - (b[1] * (v[2] - v[1]) - b[0] * (v[1] - v[0])))
    check(5, "linear part in divergence form", err < 1e-30, f(err))
''')
open(p,'w').write(s)
EOF
python3 -I patch2.py out/verify.py; cd out
for i in 2 3 5; do ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1 ) & done; wait; for i in 2 3 5; do grep 'mode ineq\|linear part\|q^4\|constant 1\|BAD\|Error\|CLAIM . *: ' runs/c$i.log|cut -c1-200; done

description:
Add proof-step checks and rerun affected claims in parallel

timeout:
400000
````

### TOOL RESULT  2026-12-25T17:32:17

````
[1]   Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1 )
[2]-  Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1 )
[3]+  Done                    ( timeout 300 python3 -I verify.py $i > runs/c$i.log 2>&1 )
   [ok] eps=0.005: q^4 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1 min 9.543e+8
   [ok] eps=-0.001: q^4 sup|E| / (2|eps|/cos^2(pi/q))^(q/2) stays above 1 min 9.57e+8
   [ok] mode inequality of the proof, q up to 1000 
CLAIM 2: PASS  ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate it at every small eps (Theorem 2) [13 checks]
   [ok] p/q in ['7/16', '11/26', '17/40', '27/64']: lower bound of the theorem with constant 1 ratios 1.698e+7 6.301e+10 5.214e+17 3.492e+28
   [ok] p/q in ['9/20', '13/28', '19/42', '29/64']: lower bound of the theorem with constant 1 ratios 1.909e+11 3.086e+20 1.273e+27 5.436e+42
CLAIM 3: PASS  the unscaled ellipse violates it for p/q near 1/2, no constant is uniform in p (Theorem 2) [5 checks]
   [ok] linear part in divergence form 5.635e-132
CLAIM 5: PASS  the exact identities behind the three theorems [6 checks]
````

### TOOL CALL Bash  2026-12-25T17:34:08

````
command:
cd /WORK/out; cat > proof.md <<'EOF'
# Large-period residuals of truncated caustic lifts near a circle

## 0. Setting, results, relation to earlier work

**Family.** `h_ε(ψ) = 1 + Σ_{k≥1} ε^k h_k(ψ)` is real-analytic, converges near `(R/2πZ) × {0}`, and `h_k` is a trigonometric polynomial of degree at most `nk`. Write `ω = 2πp/q` with `gcd(p,q) = 1` and `0 < p/q < 1/2`. For a function `f(t)` put `τf(t) = f(t+ω)` and `δf = τf − f`. Let `μ` be the projection of a `2π`-periodic function to its `qZ`-modes. It is the average over the orbit `t, t+ω, …, t+(q−1)ω`. So `μδ = 0`.

For a lift `φ` put `ψ = (τφ+φ)/2`, `θ = (τφ−φ)/2`, `A = h'_ε(ψ) sin θ`, `B = h_ε(ψ) cos θ` and

    E[φ](t) = A(t+ω) + A(t) − B(t+ω) + B(t).

The truncated lift is `φ(t) = t − ω/2 + Σ_{k<χ} ε^k φ_k(t)`. Its coefficients are determined order by order by the conditions that the Taylor coefficients of `E[φ]` of order below `χ` vanish and that `μφ_k = 0`. It exists by Theorem 2 of Koudjinan and Ramírez-Ros (arXiv 2503.07488). Uniqueness is recalled in 1.4. In all cases of the definition, `χ ≥ q/n`.

**Question** (Section 6.3 of that paper). For each fixed small `ε ≠ 0`, is `sup_t |E(t)| = O(exp(−q log(1/|ε|)/n)) = O(|ε|^{q/n})` as `q → ∞`?

**Answer.** No. We prove three theorems.

**Theorem 1 (failure is typical, every n).** Let `n ≥ 1`, `M > 1`, `p = 1`. Let `h⁰_ε` be any family as above. Let `c_1, c_2, …` be independent random numbers, `c_k` uniform on `[−M^k, M^k]`, and let

    h_ε(ψ) = h⁰_ε(ψ) + Σ_{k≥1} c_k ε^k cos(nkψ).

There is `ε_1 > 0`, which depends only on `h⁰`, `M` and `n`, with the following property. For every fixed `ε` with `0 < |ε| ≤ ε_1`, almost surely

    sup_t |E_ε^{[1/q]}(t)| ≥ 4 q^{−2} M^{q/n} |ε|^{q/n}    for all large q in 2nZ.

By Fubini, almost surely this holds for almost every `ε` in `[−ε_1, ε_1]`. So the proposed bound fails.

**Theorem 2 (ellipses, every small ε).** Let `n ≥ 2` and `0 < η < 1/4`. Let `ρ* = 0.31237…` be the solution of `cos 2πρ* = (√5−3)/2` in `(0,1/2)`. Consider `h = (1 + a cos 2ψ)^{1/2}`, truncate its lift at order `N − 1` in `a` with `N = ⌈q/n⌉`, and call the residual `E`. There are positive `a_1, c, q_0`, which depend only on `n` and `η`, such that for all `0 < |a| ≤ a_1`, all `q ≥ q_0` and all `p` coprime to `q` with `0 < p/q ≤ 1/2 − η` and `|p/q − ρ*| ≥ η`,

    sup_t |E(t)| ≥ c q^{−4} ( |a| / (8 cos²(πp/q)) )^N.

Consequences.

- (i) *`p = 1`, every small `ε`.* For `h_ε = (1 + Mε cos 2ψ)^{1/2}` with `M > 8` and every fixed `ε` with `0 < |ε| ≤ a_1/M`, the quotient `sup|E_ε^{[1/q]}| / |ε|^{q/n}` is at least `c |ε| q^{−4} (M/8)^{q/n}` for `q ≥ q_0`, `q` even. It tends to infinity.
- (ii) *No rescaling.* For `n = 2` and `h_ε = (1 + ε cos 2ψ)^{1/2}` the bound fails for every fixed small `ε ≠ 0` along every sequence `p/q → ρ` with `q` even, `8 cos²(πρ) < 1` and `ρ < 1/2`, that is `0.38497… < ρ < 1/2`.
- (iii) *No constant uniform in `p`.* For every `C` there is `ρ < 1/2` such that for the family in (ii), every small `ε ≠ 0` and `p/q → ρ` with `q` even, `sup|E| / (C|ε|)^{q/2} → ∞`.
- (iv) *No symmetry needed.* The same holds for `h_ε + ε cos ψ`. This family has neither of the two symmetries in the definition of `χ`, so odd `q` are allowed too.
- (v) *`n = 1`.* Use `a = Mε²`. For `q` even, `p = 1`, `M > 8`, the quotient `sup|E|/|ε|^q` tends to infinity for every small `ε ≠ 0`.

**Theorem 3 (the corrected bound, every family).** Let `h_ε` be any family as above and let `p ≥ 1` be fixed. There are `r > 0` and `C_1`, which depend only on `n`, `p` and constants `C_0, M_0` with `‖h_k‖ ≤ C_0 M_0^k`, such that for all `q > 2p` coprime to `p` (and not excluded by symmetry) and all `|ε| ≤ r`

    sup_t |E_ε^{[p/q]}(t)| ≤ C_1 ω² (|ε|/r)^χ ≤ C_1 ω² exp(−q log(r/|ε|)/n).

An explicit admissible `r` is given in (2.6). So the exponent `log(1/|ε|)/n` is correct up to an additive constant that depends on the family and on `p`. Theorems 1 and 2 show that this constant cannot be dropped, and Theorem 2 (iii) shows that it cannot be uniform in `p`.

**Earlier work.** The closest earlier result is arXiv 2503.07488. Its Theorem 2 gives `E = O(ε^χ)` as `ε → 0` for fixed `q`. Section 6.3 asks the question, calls it a hard problem, and reports from numerics the size `q^{−3} exp(−q[|log ε|/n + ξ(Γ_ε)])` for some deformations. The numerics are in arXiv 1504.08243, Numerical Result 6. They concern length differences and already contain an additive constant in the exponent. So the idea that such a constant matters is not new. New here are the proofs that the bound without a constant fails, that this failure is typical, that it occurs without any rescaling for `p/q` near `1/2`, and that the bound with a constant holds for every family at fixed `p`. Theorem 6 of arXiv 1410.1623 is an exponentially small upper bound for length differences. It does not treat the truncated lift. The exact lift in Section 4 is the classical parametrization of Poncelet polygons by the Jacobi amplitude and is not new.

**Remark on ellipses.** All resonant caustics of an ellipse (except the 2-periodic case) exist, so its exact lift has residual zero. The question is about the truncated lift. The truncated lift of an ellipse has a nonzero residual, and Theorem 2 bounds it from below. Theorem 1 does not use ellipses.

## 1. Identities

Let `R_ε = h_ε + h''_ε` (radius of curvature). Put `ζ(t) = φ(t+ω)`, `θ_0 = θ(t)`, `θ_1 = θ(t+ω)`, `ψ_0 = ψ(t) = ζ − θ_0`, `ψ_1 = ψ(t+ω) = ζ + θ_1`.

**Lemma 1.** For every lift `φ`,

    (1.1)  E[φ](t) = ∫_{−θ_0}^{θ_1} R(ζ+s) sin s ds,
    (1.2)  δY = 2E + 2 ∫_{−θ_0}^{θ_1} R'(ζ+s)(1−cos s) ds,   Y = 2R(ψ)(1−cos θ).

*Proof.* The derivative of `h'(ζ+s) sin s − h(ζ+s) cos s` in `s` is `(h''+h)(ζ+s) sin s`. So the integral in (1.1) is `h'(ψ_1) sin θ_1 − h(ψ_1) cos θ_1 + h'(ψ_0) sin θ_0 + h(ψ_0) cos θ_0`, which is `E`. The derivative of `2R(ζ+s)(1−cos s)` in `s` is `2R'(ζ+s)(1−cos s) + 2R(ζ+s) sin s`. Its integral over `[−θ_0, θ_1]` is `Y(t+ω) − Y(t)`. This gives (1.2). ∎

**1.3 Generating function.** Put `S(x,y) = 2h((x+y)/2) sin((y−x)/2)`. Then `∂_2 S = h'(ψ) sin θ + h(ψ) cos θ` and `∂_1 S = h'(ψ) sin θ − h(ψ) cos θ` with `ψ = (x+y)/2`, `θ = (y−x)/2`. So

    E[φ](t) = ∂_2 S(φ(t), φ(t+ω)) + ∂_1 S(φ(t+ω), φ(t+2ω)).

Since `∂_1∂_2 = (∂_ψ² − ∂_θ²)/4`, we get `S_12 = R(ψ) sin θ / 2`.

*Geometric meaning.* Let `X(ψ) = h n(ψ) + h' n'(ψ)` be the boundary point with outward normal `n(ψ) = (cos ψ, sin ψ)`. Then `X(ψ)·n(ψ+θ) = h cos θ + h' sin θ = ∂_2 S` and `X(ψ)·n(ψ−θ) = h cos θ − h' sin θ = −∂_1 S`.

**1.4 The recursion.** For the circle, `E[φ] = −δ cos θ`. Its derivative at the unperturbed lift in the direction `u` is `s δ(δu/2) = (s/2) δ²u` with `s = sin(ω/2) > 0`. So the order-`k` coefficient of `E[φ]` is `(s/2) δ²φ_k` plus a term that depends only on `h_j`, `j ≤ k`, and `φ_j`, `j < k`. The kernel of `δ²` on periodic functions consists of the `qZ`-modes, because the symbol of `δ` on `e^{ilt}` is `e^{ilω} − 1`. Hence `φ_k` with `μφ_k = 0` is unique, and it depends only on `h_j` with `j ≤ k`.

**1.5 Translations.** Replace `h` by `h + b cos ψ`. The function `cos ψ` has `R = 0`. By (1.1) the residual `E[φ]` does not change for any `φ`. So the truncated lift does not change either.

## 2. Proof of Theorem 3

**Norms.** For a `2π`-periodic `f` let `‖f‖ = Σ_l |f̂_l|`. This norm is submultiplicative, `|f| ≤ ‖f‖` on the real line, `τ` is an isometry, and `‖μ‖ ≤ 1`, `‖1−μ‖ ≤ 1`. For a polynomial or series `f = Σ ε^k f_k(t)` put `|f|_r = Σ_k r^k ‖f_k‖`. It is submultiplicative too, also after truncation at a fixed order.

**Constants.** Since `h_ε` is bounded for complex `|ε| ≤ ε_*` and `deg h_k ≤ nk`, Cauchy's estimate gives `‖h_k‖ ≤ C_0 M_0^k`. So `‖h_k + h''_k‖ ≤ D_k := (1+n²k²) C_0 M_0^k`.

**Lemma 2.** Let `P = ω δ^{−1}` on functions without `qZ`-modes. Then `‖Pf‖ ≤ (πp/2) ‖f‖`.

*Proof.* On the mode `l` outside `qZ` the symbol has modulus `ω / (2|sin(πpl/q)|)`. Since `pl` is not a multiple of `q`, `|sin(πpl/q)| ≥ sin(π/q) ≥ 2/q`. So the modulus is at most `(2πp/q)(q/4) = πp/2`. ∎

**The equation for the lift.** Write `φ = t − ω/2 + u`, `u = Σ_{1≤k<χ} ε^k u_k`, `μu = 0`, and define `w` by `θ = ω(1/2 + w)`, so `w = δu/(2ω)`. Then `μw = 0`, `u = 2Pw`, `ψ = t + v` with `v = (u+τu)/2`, and `ζ = t + ω/2 + τu`. Put `R = 1 + ρ`, `ρ = Σ ε^k (h_k + h''_k)`, and

    C(w) = 2(1 − cos(ω(1/2+w)))/ω² = κ_0 + κ_1 w + w² C_2(w),   κ_1 = sin(ω/2)/(ω/2).

Since `0 < ω < π`, `2/π ≤ κ_1 ≤ 1`. By (1.2) and `E = O(ε^χ)`, the coefficients of `δY` of order `k < χ` are those of `ω³ G`, where

    (2.1)  G = 2ω^{−3} ∫_{−θ_0}^{θ_1} ρ'(ζ+s)(1−cos s) ds.

Here `ρ' = ∂_ψ ρ`. So for `k < χ` the function `G_k = ω^{−3} δY_k` has no `qZ`-modes, and `(1−μ)Y_k = ω² (PG)_k`. On the other hand `Y = ω² (1+ρ(ψ)) C(w)`. Apply `1−μ` and use `(1−μ)w = w`, `(1−μ)κ_0 = 0`. For all orders `k < χ`

    (2.2)  κ_1 w = PG − (1−μ)[ ρ(ψ) C(w) + w² C_2(w) ].

The unknown `qZ`-part of `Y` has disappeared. No division by a small number is left, since `P` is bounded uniformly in `q`.

**Majorants.** Let `W ≥ 0`, `H = 1/2 + W`, and define

    e_1(r,W) = Σ_k D_k r^k exp(nkπpW),
    e_2(r,W) = Σ_k nk D_k r^k exp(nkπ(p+1)W),
    (2.3)  F(r,W) = (π/2) [ (πp/2) · 2H³ cosh(πH) e_2 + H² cosh(πH) e_1 + W² e^{πW} ].

**Lemma 3.** Let `W_K = Σ_{1≤k≤K} r^k ‖w_k‖`. Then `W_0 = 0` and `W_K ≤ F(r, W_{K−1})` for `1 ≤ K < χ`.

*Proof.* Let `W = W_{K−1}`. All terms on the right of (2.2) at order `k ≤ K` involve only `w_j` with `j ≤ k−1`: `ρ` and `ρ'` start at order 1, and `w²` is quadratic with `w_0 = 0`. The same holds for `u = 2Pw`. By Lemma 2 the partial sum of `u` has norm at most `πpW`, and so has that of `v`.

(a) `ρ(t+v)`: if `h_k + h''_k = Σ_l b_l e^{ilψ}` then `|l| ≤ nk`, and `e^{il(t+v)}` has norm at most `exp(nkπpW)`. So `ρ(ψ)` has norm at most `e_1`.

(b) `C(w)`: `2(1−cos ωx)/ω² = Σ_{j≥1} (−1)^{j+1} 2ω^{2j−2} x^{2j}/(2j)!`. Since `2/(2j)! ≤ 1/(2j−2)!` and `ω < π`, it is majorized by `x² cosh(πx)`. With `x = 1/2 + w` this gives the norm bound `H² cosh(πH)`.

(c) `w² C_2(w)`: for `j ≥ 2` the `j`-th derivative of `C` at 0 is at most `2ω^{j−2}` in modulus. So the norm is at most `Σ_{j≥2} 2π^{j−2} W^j/j! ≤ W² e^{πW}`.

(d) `G`: substitute `s = ωλ(1/2 + τw)`, `0 ≤ λ ≤ 1`, in the part of (2.1) from 0 to `θ_1`. This part equals

    2 ∫_0^1 (1/2+τw) ρ'(ζ + ωλ(1/2+τw)) · (1−cos(ωλ(1/2+τw)))/ω² dλ.

As in (b), the last quotient has norm at most `H² cosh(πH)/2`. The argument of `ρ'` is `t`, plus a real constant, plus `τu + ωλτw`, whose norm is at most `πpW + πW`. A real constant shift changes no norm. So `ρ'` has norm at most `e_2`. The part has norm at most `H³ cosh(πH) e_2`. The part from `−θ_0` to 0 is treated in the same way with `w` in place of `τw`. So `G` has norm at most `2H³ cosh(πH) e_2`, and `PG` at most `πp/2` times that.

Divide (2.2) by `κ_1 ≥ 2/π` and sum the orders up to `K`. ∎

**Choice of r.** `F(0,W) = (π/2) W² e^{πW}`. For `W_* = 1/40` this is below `0.0011 < W_*`. `F` is continuous and increasing in `r` near 0. So there is `r > 0`, which depends only on `n, p, C_0, M_0`, with

    (2.6)  F(r, W_*) ≤ W_* = 1/40.

`F` is increasing in `W`, so Lemma 3 and induction give `W_K ≤ W_*` for all `K < χ`:

    (2.7)  Σ_{1≤k<χ} r^k ‖w_k‖ ≤ 1/40,    Σ_{1≤k<χ} r^k ‖u_k‖ ≤ πp/40,    for every q.

**End of the proof.** Let `t` be real and `ε` complex, `|ε| ≤ r`. By (2.7), `|w| ≤ W_*` and `|u| ≤ πpW_*`. The series of `R` at the points `ζ + ωλ(1/2+w)` converges, with `|R| ≤ 1 + e_2(r,W_*)` (note `D_k ≤ nkD_k`). So `E(t,ε)` is analytic in `|ε| < r` and continuous on `|ε| ≤ r`. In (1.1) substitute `s = ωσ`. Each of the two parts is at most `ω² H_*² cosh(πH_*)(1+e_2)/2`, where `H_* = 1/2 + W_*`, because `|sin(ωσ)/ω| ≤ |σ| cosh(π|σ|)`. So `|E(t,ε)| ≤ C_1 ω²` with `C_1 = (1+e_2(r,W_*)) H_*² cosh(πH_*)`. The Taylor coefficients of `E` in `ε` of order below `χ` vanish. The maximum principle for `E/ε^χ` gives `|E(t,ε)| ≤ C_1 ω² (|ε|/r)^χ`. Finally `χ ≥ q/n`. ∎

## 3. Proof of Theorem 1

Here `p = 1` and `ω = 2π/q`. All families in the theorem satisfy `‖h_k‖ ≤ (C_0+1) M_1^k` with `M_1 = max(M_0, M)`. So one `r` in (2.6) serves all of them. Let `ε_1 = r`. Fix `ε` with `0 < |ε| ≤ ε_1` and let `q` be in `2nZ`, `q ≥ 4`.

**Order.** `q/n` is an even integer. So `χ = q/n` in each case of the definition: `⌈q/n⌉ = q/n` and `2⌈q/2n⌉ = q/n`. Even `q` is never excluded.

**Dependence on `c_χ`.** By 1.4 the truncated lift `φ` depends only on `h_k` with `k < χ`. So it does not depend on `c_χ`. For a given lift, `E` is linear in `h`. Hence, exactly and at the fixed value `ε`,

    (3.1)  E(t) = E_rest(t) + c_χ ε^χ V(t),

where neither `E_rest` nor `V` depends on `c_χ`, and `V` is the residual expression with `h` replaced by `cos(qψ)`:

    V = −q sin(qψ_0) sin θ_0 − q sin(qψ_1) sin θ_1 + cos(qψ_0) cos θ_0 − cos(qψ_1) cos θ_1.

**Lemma 4.** There is `t_*` which does not depend on `c_χ` with `V(t_*) ≥ 4`.

*Proof.* The function `ζ(t) = t + ω/2 + τu(t)` is real and continuous with `ζ(t+2π) = ζ(t) + 2π`. So there is a smallest `t_* ≥ 0` with `qζ(t_*) ≡ π/2 (mod 2π)`. Write `θ_i = ω(1/2 + w_i)` with `|w_i| ≤ 1/40`, by (2.7). Then `qθ_i = π + 2πw_i`, so modulo `2π`

    qψ_0 = π/2 − π − 2πw_0,   qψ_1 = π/2 + π + 2πw_1.

This gives `sin(qψ_i) = −cos(2πw_i)`, `cos(qψ_0) = −sin(2πw_0)`, `cos(qψ_1) = sin(2πw_1)`. Therefore

    V(t_*) = Σ_{i=0,1} [ q sin θ_i cos(2πw_i) − sin(2πw_i) cos θ_i ].

Since `q ≥ 3`, `0 < θ_i ≤ (2π/3)(0.525) < 1.1`, so `sin θ_i ≥ (sin 1.1/1.1) θ_i ≥ 0.81 θ_i`. Also `qθ_i ≥ 2π(0.475) ≥ 2.98`. So `q sin θ_i ≥ 2.41`. Further `cos(2πw_i) ≥ cos(π/20) ≥ 0.987` and `|sin(2πw_i)| ≤ sin(π/20) ≤ 0.157`. Each summand is at least `2.41 · 0.987 − 0.157 > 2.2`. ∎

**Conclusion.** Condition on all `c_k` with `k ≠ χ`. By (3.1) and Lemma 4, `|E(t_*)| < 4q^{−2} M^χ |ε|^χ` forces `c_χ` into an interval of length at most `2 q^{−2} M^χ`. Since `c_χ` is uniform on an interval of length `2M^χ`, this has probability at most `q^{−2}`. The sum over `q` converges. By the Borel–Cantelli lemma, almost surely `sup|E| ≥ 4q^{−2} M^{q/n} |ε|^{q/n}` for all large `q` in `2nZ`. Since `M > 1`, `sup|E|/|ε|^{q/n}` is unbounded. The set of pairs (coefficients, `ε`) for which the inequality holds for all large `q` is measurable, so Fubini's theorem gives the statement for almost every `ε`. ∎

## 4. The exact lift of an ellipse

Let `x = t − ω/2`. For a nome `Q` define

    (4.1)  Φ(t) = x + Σ_{m≥1} (2Q^m / (m(1+Q^{2m}))) sin 2mx.

**Lemma 5.** Let `k ∈ (0,1)`, `k'² = 1−k²`, let `K` be the complete elliptic integral, `Q` the nome of `k`, `0 < ω < π`, `W = Kω/π`, and `a = (dn²W − k'²)/(dn²W + k'²)`. Then `E[Φ] = 0` for `h = (1 + a cos 2ψ)^{1/2}`.

*Proof.* The classical Fourier series of the amplitude (DLMF 22.16.9) says `Φ(t) = am(2Kx/π, k)`. Let `U` be the value of the argument for which `φ(t) = am(U−W)` and `φ(t+ω) = am(U+W)`. Write `s, c, d` for `sn, cn, dn` at `U` and `s_1, c_1, d_1` at `W`. Let `𝒩² = 1 − k² s² s_1²`. Define angles by

    cos ψ = c/𝒩,  sin ψ = d_1 s/𝒩,  cos θ = c_1/𝒩,  sin θ = s_1 d/𝒩.

This is consistent, since `c² + d_1² s² = 1 − k² s_1² s² = c_1² + s_1² d²`. The addition theorems give `cos(ψ+θ) = (c c_1 − s s_1 d d_1)/𝒩² = cn(U+W)` and `sin(ψ+θ) = (s c_1 d_1 + c d s_1)/𝒩² = sn(U+W)`. With `W` replaced by `−W` they give the same for `ψ−θ` and `U−W`. By continuity from `W = 0`, where `ψ = am U` and `θ = 0`, we get `ψ ± θ = am(U±W)`. So these are the angles `ψ(t)`, `θ(t)` of the lift.

Put `A² = 1+a`, `B² = 1−a`, `A, B > 0`. Then `h² = A² cos²ψ + B² sin²ψ` and, by the choice of `a`, `B²/A² = k'²/d_1²`. So `h² 𝒩² = A²c² + B² d_1² s² = A²(c² + k'² s²) = A² d²`, that is `h = Ad/𝒩`. The boundary point with normal `ψ` is `X = (A² cos ψ, B² sin ψ)/h`. So

    X·n(ψ+θ) = [A² c (c c_1 − s s_1 d d_1) + B² d_1 s (s c_1 d_1 + c d s_1)] / (𝒩³ h)
             = [c_1 A² d² − s c s_1 d d_1 (A²−B²)] / (𝒩² A d)
             = [A c_1 d − s c s_1 d_1 (A²−B²)/A] / 𝒩².

The addition theorem for `dn` is `dn(U+W) = (d d_1 − k² s c s_1 c_1)/𝒩²`. Since `d_1² − k'² = k² c_1²`, we have `(A²−B²) d_1²/A² = d_1² − k'² = k² c_1²`. Therefore `X·n(ψ+θ) = (A c_1/d_1) dn(U+W)`. With `−W` in place of `W` (`s_1` changes sign), `X·n(ψ−θ) = (A c_1/d_1) dn(U−W)`. Put `J(φ) = (A c_1/d_1)(1−k² sin²φ)^{1/2}`. By 1.3, `∂_2 S(φ(t),φ(t+ω)) = J(φ(t+ω))` and `∂_1 S(φ(t+ω),φ(t+2ω)) = −J(φ(t+ω))`. The sum is zero. ∎

**Lemma 6.** Let `0 < η < 1/4` and `I = [0, π − 2πη]`. There are `r > 0` and `C` such that for `ω ∈ I` the relation between `a` and `Q` inverts to an analytic odd function `Q(a) = Q(a,ω)` on `|a| < 2r`, jointly analytic in `(a, ω)`, with `|Q| ≤ C|a|`, `|Q| ≤ 1/2` and

    (4.2)  Q(a) = Q_1 a (1 + βa² + O(a⁴)),   Q_1 = 1/(8cos²(ω/2)),   β = (1+3c+c²)/(4(1+c)²),   c = cos ω,

uniformly in `ω ∈ I`. For `|a| < 2r` real, (4.1) with `Q = Q(a)` satisfies `E[Φ] = 0`.

*Proof.* With `ϑ_3(z) = 1 + 2ΣQ^{j²} cos 2jz` and `ϑ_4(z) = 1 + 2Σ(−1)^j Q^{j²} cos 2jz` one has `k' = ϑ_4(0)²/ϑ_3(0)²` and `dn(2Kz/π) = k'^{1/2} ϑ_3(z)/ϑ_4(z)`. Take `z = ω/2` and put `T(Q) = ϑ_3(0) ϑ_3(z)`. Changing the sign of `Q` exchanges `ϑ_3` and `ϑ_4`. So

    a = (T(Q)² − T(−Q)²)/(T(Q)² + T(−Q)²) = 2T_e T_o/(T_e² + T_o²),

where `T_e = 1 + 4cQ² + O(Q⁴)` and `T_o = 2(1+c)Q + O(Q⁵)` are the even and odd parts of `T`. This is analytic near `Q = 0`, uniformly for `ω ∈ I`, odd in `Q`, and

    a = 4(1+c) Q [1 + 4cQ² − 8cQ² − 4(1+c)²Q² + O(Q⁴)] = 4(1+c) Q [1 − 4(c+(1+c)²)Q² + O(Q⁴)].

On `I`, `4(1+c) = 8cos²(ω/2)` is bounded below by a positive constant. The inverse function theorem with parameters in a compact set gives `Q(a)`. Inversion gives `Q = Q_1 a(1 + 4(1+3c+c²)Q_1² a² + O(a⁴))`, and `Q_1 = 1/(4(1+c))` gives `β`.

For small `a > 0` the number `Q(a)` lies in `(0,1)`, so it is the nome of some `k ∈ (0,1)`, and Lemma 5 applies for `ω > 0`. For fixed `t` the function `a ↦ E[Φ](t)` is real-analytic on `(−2r, 2r)` after decreasing `r`. It vanishes for small `a > 0`. So it vanishes identically. ∎

**The truncated lift.** The coefficient of `a^k` in `Φ` is a combination of `sin 2mx` with `1 ≤ m ≤ k` and `m ≡ k (mod 2)`. For `k ≤ N−1` with `N ≤ ⌈q/2⌉` we have `0 < 2m ≤ 2(N−1) < q`. So these coefficients have no `qZ`-modes. By `E[Φ] = 0` and uniqueness in 1.4, the truncated lift `φ` of order `N−1` is the Taylor polynomial of `Φ` in `a` of degree `N−1`.

## 5. Proof of Theorem 2

`C` and `c_0 > 0` denote constants which depend only on `n` and `η` and may change from line to line. All `a` are real, `0 < |a| ≤ a_1`, with `a_1` small, chosen in terms of `n, η` only. Let `D = Φ − φ`, `d = sup_t|D|`, `s_* = sup_t|E[φ]|`, `N = ⌈q/n⌉ ≤ ⌈q/2⌉` and `m = N − 2`. Take `q_0` so large that `m ≥ 2`.

**Step 1 (size of D).** By Lemma 6, `Φ − x` is bounded by `C` for real `t` and complex `|a| ≤ r`. Cauchy's estimate for the Taylor remainder gives `d ≤ C(|a|/r)^N` for `|a| ≤ r/2`.

**Step 2 (linear equation).** By 1.3, `E` is a function of three values of the lift, and the third derivatives of `S` are bounded on the real line. Since `φ = Φ − D` and `E[Φ] = 0`,

    E[φ] = −L D + O(d²),   LD = S_12(0,1) D_0 + (S_22(0,1) + S_11(1,2)) D_1 + S_12(1,2) D_2,

where `D_j = D(t+jω)` and `(i,j)` means the point `(Φ(t+iω), Φ(t+jω))`. Differentiating `E[Φ] = 0` in `t` gives `LΦ' = 0`. For small `a_1`, `|Φ' − 1| ≤ 1/2`. Put `D = Φ' v`. Eliminate the middle coefficient by `LΦ' = 0`. The result is

    (5.1)  Φ'(t+ω) · LD (t) = δ(b δv)(t),   b(t) = S_12(Φ(t),Φ(t+ω)) Φ'(t) Φ'(t+ω).

So `δ(bδv) = f` with `|f| ≤ C(s_* + d²)`.

*Lower bound of b.* The angle of `Φ` is `θ = ω/2 + δ(Φ−x)/2`. Since `|δ sin 2mx| ≤ 2|sin mω| ≤ 2mω`, we have `|θ − ω/2| ≤ C|a|ω`. For small `a_1` this gives `ω/4 ≤ θ ≤ π/2`, so `sin θ ≥ c_0 ω ≥ c_0/q`. Also `R ≥ 1/2`. So `b ≥ c_0/q`.

**Step 3 (inversion on orbits).** Let `g = bδv`. On an orbit of `q` points, `Σ g/b = Σ δv = 0`. So `g` is not of one strict sign on the orbit. Since `|δg| = |f|`, we get `|g| ≤ q sup|f|`. So `|δv| ≤ Cq² sup|f|`, and `v` differs from its orbit average `v̄ = μv` by at most `Cq³ sup|f|`. Write `v = v̄ + e`. Then

    (5.2)  e_* := sup|e| ≤ Cq³ (s_* + d²),    sup|v̄| ≤ sup|v| ≤ 2d.

**Step 4 (Fourier modes).** Use Fourier coefficients in the variable `x`. Let `F_l` be those of `Φ'`. By (4.1), `F_0 = 1`, `F_l = 0` for odd `l`, and `|F_l| ≤ 2|Q|^{|l|/2}` for `l ≠ 0`. The function `v̄` has only modes `qj`, with coefficients `v̂_{qj}`, `|v̂_{qj}| ≤ 2d`. So

    (5.3)  D̂_l = Σ_j v̂_{qj} F_{l−qj} + O*(2e_*),

where `O*(z)` is a quantity of modulus at most `z`. Take `a_1` so small that `|Q| ≤ 1/4`. Then sums of `|F_i|` over indices `i` in one residue class modulo `q` with `|i| ≥ q` are at most `8|Q|^{q/2}`.

*Mode 0.* `D̂_0 = 0`, because `Φ − x` has zero mean and so have its Taylor coefficients. So `|v̂_0| ≤ 2e_* + 16d|Q|^{q/2}`.

*Mode q, for q even.* The truncated lift has no such mode. So `|D̂_q| ≤ (2/q)|Q|^{q/2}` by (4.1) with index `q/2`. The term `j = 1` in (5.3) is `v̂_q`. So `|v̂_q| ≤ (2/q)|Q|^{q/2} + 2e_* + 16d|Q|^{q/2}`.

*Mode l = 2m.* Here `0 < l = 2N−4 ≤ q−3`, and `l ≤ q−4` for `q` even. In (5.3) the term `j = 0` is at most `|v̂_0|`. The term `j = 1` is zero for odd `q` and at most `2|Q|²|v̂_q|` for even `q`. The terms with other `j` have indices of modulus at least `q`, and contribute at most `16d|Q|^{q/2}`. Let `d_m` be the coefficient of `sin 2mx` in `D`. Then `|D̂_l| = |d_m|/2`, and

    (5.4)  |d_m|/2 ≤ 5e_* + 40 d |Q|^{q/2} + [q even] (4/q) |Q|^{q/2+2}.

**Step 5 (lower bound of d_m).** `Q^m/(1+Q^{2m})` has only the orders `m, m+2, …` in `a`, and `N−1 = m+1 < 3m`. So its Taylor polynomial of degree `N−1` is `(Q_1 a)^m`, and

    d_m = (2/m) [ Q^m/(1+Q^{2m}) − (Q_1 a)^m ].

On the set of `ω` in the theorem, `|β|` is bounded below, since `1+3c+c²` vanishes for `|c| ≤ 1` only at `c = (√5−3)/2`, that is at `p/q = ρ*`. Let `β' > 0` be a quarter of this lower bound. Let `y` be the larger and `z` the smaller of `|Q|` and `Q_1|a|`. By (4.2), `z/y ≤ 1 − β'a²` for small `a_1`. So `y^m − z^m ≥ β'a² y^m`. Replacing `Q^m` by `Q^m/(1+Q^{2m})` changes the bracket by at most `y^{3m} ≤ y^m y⁴ ≤ Ca⁴ y^m`. So for small `a_1`

    (5.5)  |d_m| ≥ (β'/m) a² y^m.

**Step 6 (conclusion).** For `q` even, `q/2 ≥ N = m+2` and `4/q ≤ 4/m`. So the last term in (5.4) is at most `(4/m) y^{m+4} ≤ (C/m) a⁴ y^m`. For every `q`, `q/2 ≥ N − 1/2 ≥ m+1`. So by Step 1 the middle term is at most `C(|a|/r)^{m+2} y^{m+1} ≤ C|a|(|a|/r)^{m+2} y^m`. For `m ≥ 2` and small `a_1` both are at most `(β'/8m) a² y^m`, because `m(|a|/r)^{m+1} ≤ C(|a|/r)²` for `|a| ≤ r/2`. With (5.5), (5.4) becomes

    e_* ≥ (c_0/m) a² y^m.

By (5.2), `Cq³(s_* + d²) ≥ (c_0/m) a² y^m`. The term with `d²` is negligible: `d² ≤ C(|a|/r)^{2m+4}` and `y ≥ Q_1|a| ≥ |a|/8`, so

    q³ d² / ((1/m) a² y^m) ≤ C q³ m (8|a|/r²)^m a² / r⁴ ≤ C q³ m 2^{−m}    for |a| ≤ min(r²/16, 1),

with a new `C`. Since `m ≥ q/n − 2`, this tends to zero as `q → ∞`, uniformly in `a` and `p`. So for `q ≥ q_0`

    s_* ≥ (c_0/(m q³)) a² (Q_1|a|)^m ≥ c q^{−4} (Q_1|a|)^N,

because `Q_1` is bounded above on `I`. This is the claim. ∎

**Consequences.** The family `h_ε = (1+Mε cos 2ψ)^{1/2}` has `deg h_k ≤ 2k ≤ nk` for `n ≥ 2`. It is invariant under `ψ → ψ+π`, so `q` must be even. It does not satisfy `h_ε(ψ+π) = h_{−ε}(ψ)`, so `χ = ⌈q/n⌉ = N`. Truncation in `ε` at order `χ−1` is truncation in `a = Mε` at the same order, so the theorem applies.

(i) Here `Q_1 ≥ 1/8`, and `p/q = 1/q` is far from `ρ*` for large `q`. So `sup|E| ≥ c q^{−4} (M|ε|/8)^N`. Since `q/n ≤ N < q/n + 1`, `|ε|^N ≥ |ε|·|ε|^{q/n}` and `(M/8)^N ≥ (M/8)^{q/n}`.

(ii), (iii) Here `M = 1`, `n = 2`, `N = q/2`. Apply the theorem with `η` so small that `ρ < 1/2 − 2η` and `|ρ − ρ*| > 2η`. The quotient by `(C|ε|)^{q/2}` is at least `c q^{−4}(8C cos²(πp/q))^{−q/2}`. It tends to infinity when `8C cos²(πρ) < 1`. For `C = 1` this is `ρ > arccos(8^{−1/2})/π = 0.38497…`. For general `C` it holds for all `ρ` close to `1/2`.

(iv) By 1.5 the residual and the truncated lift do not change. The family `(1+Mε cos 2ψ)^{1/2} + ε cos ψ` still has `deg h_k ≤ 2k`. The term `ε cos ψ` changes sign under `ψ → ψ+π`, so the first symmetry fails. The term `Mε cos(2ψ)/2` in `h_1` is `π`-periodic and nonzero, so the second fails. So `χ = ⌈q/n⌉ = N` for all `q`, and the theorem includes odd `q`.

(v) For `a = Mε²` the coefficient of `ε^k` vanishes for odd `k` and has degree at most `k` for even `k`. For even `q`, `χ = q` in every case of the definition. Truncation at order `q−1` in `ε` is truncation at order `q/2 − 1` in `a`. The theorem with `n = 2` gives `sup|E| ≥ c q^{−4}(Mε²/8)^{q/2} = c q^{−4} (M/8)^{q/2} |ε|^q`. ∎

## 6. What is not claimed

- The constant 8 in (i) is not claimed to be sharp. For `M = 1` and `p = 1` the ellipse shows no violation in the computed range `q ≤ 48`. The theorem says nothing about that case.
- For a prescribed single family that is not an ellipse, for example `1 + ε cos 3ψ`, Theorem 3 applies, but no lower bound is proved.
- Theorem 1 gives almost every `ε`. Theorem 2 gives every small `ε`.
- The asymptotic formula suggested by numerics in arXiv 2503.07488 (prefactor `q^{−3}` and a limit constant) is not addressed.
- In Theorem 3 the constant depends on `p`. Theorem 2 (iii) shows that some dependence is unavoidable, but the optimal dependence is not found.
EOF
grep -n ';' proof.md | head; date -u

description:
Write the full proof document
````

### TOOL RESULT  2026-12-25T17:34:08

````
Fri Dec 25 17:34:08 UTC 2026
````

## ASSISTANT  2026-12-25T17:34:39

Re-deriving each inequality in the proof turned up no gap. Before citing them, I'll open the two sources I relied on second-hand, then write the remaining deliverables.

### TOOL CALL Bash  2026-12-25T17:34:42

````
command:
cd /WORK; mkdir -p dl/dlmf; curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" https://dlmf.nist.gov/22.16 -o dl/dlmf/22_16.html; ls -l dl/dlmf; python3 -I - <<'EOF'
import re
s=open('dl/dlmf/22_16.html',errors='ignore').read()
i=s.find('22.16.9'); print(len(s),i)
for m in re.findall(r'alttext="([^"]*am[^"]*)"',s)[:40]:
    if 'sum' in m or 'frac{\\pi}' in m: print(m[:300])
EOF
grep -n "Numerical Result 6" -A 22 /PAPERS/1504.08243.txt | cut -c1-300 | head -40; grep -n "Theorem 6" -A 22 /PAPERS/1410.1623.txt | cut -c1-260 | head -34

description:
Open the DLMF section and check cited statements in cached papers
````

### TOOL RESULT  2026-12-25T17:34:43

````
total 308
-rw-rw-r-- 1 user user 313269 Dec 25 17:34 22_16.html
307614 77076
\operatorname{am}\left(x,k\right)=\frac{\pi}{2K}x+2\sum_{n=1}^{\infty}\frac{q^%
{n}\sin\left(2n\zeta\right)}{n(1+q^{2n})}.
1559:###### Numerical Result 6 .
1560-
1561-Fix $n\geq 3$. Let $I_{n}$ be the maximal interval defined
1562-in ( 15 ).
1563-If $\epsilon\in I_{n}$, then the Borel transform ( 4 )
1564-has a radius of convergence $\rho\in(0,+\infty)$ .
1565-Set $r=\rho/2$.
1566-There exist two non-zero quasiperiodic functions
1567-$A(q)$ and $B(q)$ such that
1568-
1569-$n$ $q$ $D_{q}\asymp\begin{cases}B(q)q^{-2}{\rm e}^{-2rq},&\mbox{for even $ $ and odd $ $},\\
1570-A(q)q^{-3}{\rm e}^{-rq},&\mbox{otherwise},\end{cases}$
1571-
1572-as $q\to+\infty$.
1573-Besides, there exists $\chi_{n}\in\mathbb{R}$ such that
1574-
1575-$r=\frac{|\log\epsilon|}{n}+\chi_{n}+\mathop{\rm o}\nolimits(1)$
1576-
1577-(27)
1578-
1579-as $\epsilon\to 0$.
1580-Finally, there exist a partition
1581-$I_{n}=C_{n}\cup P_{n}\cup R_{n}$
130:A more precise statement is given in Theorem 6 .
131-
132-Similar exponentially small upper bounds hold in other billiard problems.
133-We mention two examples.
134-First, for $(p,q)$-periodic billiard trajectories inside
135-strictly convex analytic tables of constant width when $p/q\to 1/2$.
136-Second, for $(p,q)$-periodic billiard trajectories inside strictly convex
137-analytic tables in surfaces of constant curvature when $p/q\to 0$.
138-
139-The billiard dynamics close to the boundary has also been studied
140-from the point of view of KAM theory.
141-Lazutkin [ 21 ] proved that there are infinitely many
142-caustics inside any $C^{555}$ strictly convex table.
143-These caustics accumulate at the boundary of the table,
144-and have Diophantine rotation numbers.
145-Douady [ 11 ] improved the result to $C^{7}$ billiard tables.
146-
147-A special remark on the relevance of these results is the following.
148-Kac [ 17 ] formulated the inverse spectral problem for planar domains.
149-That is, to study how much geometric information about $\Omega$
150-can be obtained from the Laplacian spectrum with homogeneous Dirichlet
151-conditions on $\Gamma$.
152-Andersson and Melrose [ 1 ] gave an explicit
--
967:###### Theorem 6 .
968-
969-Let $\Gamma$ be an analytic strictly convex curve in the Euclidean plane.
970-Let $a_{*}>0$ be the analyticity strip width of the lower boundary $C_{-}$.
971-Let $\alpha\in(0,a_{*})$ and $L\geq 1$.
972-There exist a constant $K>0$ and a period $q_{*}\geq 1$ such that
973-
974-$\mathcal{L}^{(p,q)}\leq K\rme^{-2\pi\alpha q/p},$
975-
976-for all relatively prime integers $p$ and $q$ with $q\geq q_{*}$ and $0<p\leq L$.
````

### TOOL CALL Bash  2026-12-25T17:35:17

````
command:
cd /WORK/out; rmdir src; 
python3 -I - <<'EOF'
s=open('proof.md').read()
a="every small `ε ≠ 0` and `p/q → ρ` with `q` even, `sup|E| / (C|ε|)^{q/2} → ∞`."
assert s.count(a)==1
s=s.replace(a,a+" How small `ε` must be depends on `ρ`, hence on `C`.")
open('proof.md','w').write(s)
import json
json.dump({
[setup field],
"claim":"full solution",
"title":"The bound O(|eps|^{q/n}) for the caustic residual is false, and (C|eps|)^{q/n} holds at fixed p",
"open_part":"The yes/no question of Section 6.3 of arXiv 2503.07488: for fixed small nonzero eps, is the residual of the truncated p/q lift O(exp(-q log(1/|eps|)/n)) as q tends to infinity? The answer is no, with a proof.",
"builds_on":"None",
"result":"The answer is no. (1) Failure is typical for every degree $n$: add $\\sum_k c_k \\epsilon^k \\cos(nk\\psi)$ to any admissible family, with $c_k$ independent and uniform on $[-M^k, M^k]$ and $M > 1$. For every fixed small nonzero $\\epsilon$ and $p = 1$, almost surely $\\sup|E| \\ge 4 q^{-2} (M|\\epsilon|)^{q/n}$ for all large $q$ in $2n\\mathbb{Z}$. (2) For ellipses $h = (1 + a \\cos 2\\psi)^{1/2}$ and every small nonzero $a$, $\\sup|E| \\ge c q^{-4} (|a| / (8 \\cos^2(\\pi p/q)))^{\\chi}$, uniformly for $p/q$ away from $1/2$ and from one exceptional value near 0.3124. So the bound fails at every small $\\epsilon$ for $a = M\\epsilon$, $M > 8$, $p = 1$. It also fails without any rescaling ($a = \\epsilon$, $n = 2$) when $p/q$ tends to a limit between 0.38498 and 0.5. (3) The corrected bound is true: for every admissible family and every fixed $p$ there are $C_1$ and $r > 0$, independent of $q$, with $\\sup|E| \\le C_1 \\omega^2 (|\\epsilon|/r)^{\\chi}$ and $\\chi \\ge q/n$. Hence the exponent $\\log(1/|\\epsilon|)/n$ is right up to an additive constant, which cannot be dropped and cannot be uniform in $p$.",
"checker_note":"verify.py computes the residual from its definition with 130 digits, by a recursion and by an independent closed form for ellipses, tests every identity and key inequality of the proof, and includes two negative controls. The theorems themselves are proved in proof.md and do not depend on the numerics.",
"sources":[
"C. E. Koudjinan and R. Ramirez-Ros, High-order persistence of resonant caustics in perturbed circular billiards, https://arxiv.org/abs/2503.07488, Theorem 2, Lemma 7, Proposition 8, Section 6.3 (the question, the recursion, existence of the truncated lift)",
"On the length and area spectrum of analytic convex domains, https://arxiv.org/abs/1410.1623, Theorems 3 and 6 (exponentially small upper bound for length differences)",
"arXiv 1504.08243, https://arxiv.org/abs/1504.08243, Numerical Result 6 and eq. (27) (numerical exponent with an additive constant)",
"NIST Digital Library of Mathematical Functions, Section 22.16, https://dlmf.nist.gov/22.16, eq. 22.16.9 (Fourier series of the amplitude)",
"arXiv 2103.11260, https://arxiv.org/abs/2103.11260, Section 2 (Jacobi amplitude parametrization of Poncelet polygons)"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1 (gmpy2 2.3.1 backend)",
"notes":[
"Method: the residual equals an integral of the curvature radius against sin s. This turns the recursion into an equation whose only inverse operator, omega times the inverse difference, is bounded by pi p/2 uniformly in q. A majorant argument and the Schwarz lemma give the upper bound.",
"Method for failure: the truncated lift does not depend on the coefficient of order chi, so the residual is affine in it with a slope bounded below. For ellipses the exact lift is explicit and one nonresonant Fourier mode of the truncation error is bounded below.",
"Hypotheses: Theorem 1 has p = 1, q in 2nZ, and holds almost surely at each fixed eps (hence for almost every eps). Theorem 2 holds at every small eps. Theorem 3 has p fixed and constants that depend on the family and on p.",
"Ellipses keep their resonant caustics, so their exact lift has zero residual. The question concerns the truncated lift, which has a nonzero one. Theorem 1 does not use ellipses.",
"Closest earlier result: arXiv 2503.07488, Theorem 2 (order eps^chi at fixed q) and Section 6.3 (question, and a numerical size with an additive constant in the exponent). New: proofs that the bound without the constant fails, that failure is typical, that it occurs without rescaling near p/q = 1/2, and that the bound with a constant holds for every family at fixed p.",
"Open: a lower bound for a prescribed non-elliptic family such as 1 + eps cos 3 psi, the sharp constant (M > 8 is not claimed sharp), the optimal dependence on p, and the precise asymptotic formula."],
[setup field]},open('summary.json','w'),indent=1)
EOF
cat > README.md <<'EOF'
# Large-period reflection residuals of approximate caustics near a circle

**Question.** For a polynomial deformation of the unit circle of degree at most `n`, let `E` be the reflection residual of the truncated `p/q`-lift. For fixed small `ε ≠ 0`, is `sup|E| = O(exp(−q log(1/|ε|)/n)) = O(|ε|^{q/n})` as `q → ∞`? (arXiv 2503.07488, Section 6.3.)

**Answer: no.** The corrected bound `(C|ε|)^{q/n}`, with `C` depending on the family and on `p`, is true.

## Claims

1. **Failure is typical, for every degree n (Theorem 1).** Add `Σ c_k ε^k cos(nkψ)` to any admissible family, with `c_k` independent and uniform on `[−M^k, M^k]`, `M > 1`. For `p = 1` and every fixed small `ε ≠ 0`, almost surely `sup|E| ≥ 4 q^{−2} (M|ε|)^{q/n}` for all large `q` in `2nZ`.
2. **Ellipses fail at every small ε (Theorem 2).** For `h = (1 + a cos 2ψ)^{1/2}` and every small `a ≠ 0`, `sup|E| ≥ c q^{−4} (|a|/(8cos²(πp/q)))^χ`. With `a = Mε`, `M > 8`, `p = 1`, the bound fails for every small `ε ≠ 0`. Adding `ε cos ψ` removes all symmetry and changes nothing.
3. **No rescaling is needed, and no constant is uniform in p (Theorem 2, consequences).** For `h = (1 + ε cos 2ψ)^{1/2}` the bound fails when `p/q` tends to a limit in `(0.38498, 0.5)`. For every `C` the bound `(C|ε|)^{q/2}` fails for limits close to `1/2`.
4. **Corrected bound (Theorem 3).** For every admissible family and fixed `p` there are `C_1` and `r > 0`, independent of `q`, with `sup|E| ≤ C_1 ω² (|ε|/r)^χ`, and `χ ≥ q/n`. An admissible `r` is explicit.
5. **Exact identities.** `E(t) = ∫ R(ζ+s) sin s ds` over `[−θ(t), θ(t+ω)]` with `R = h + h''`, its companion for `2R(ψ)(1−cos θ)`, the exact lift of an ellipse, and the expansion of its nome.

All claims are proved in `proof.md`. The numerics are not used in the proofs.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, one core, under a minute here). It prints `CLAIM n: PASS` for each claim and exits 0 only if all pass. `python3 -I verify.py 2 4` runs only the listed claims. The saved output is `check_output.txt`.

Sample, `h = (1 + 16ε cos 2ψ)^{1/2}`, `ε = 0.005`, `p = 1`, largest value on sample orbits: `sup|E|/ε^{q/2}` is at least about `5.0e6`, `4.9e19`, `9.6e37` for `q = 16, 40, 72`.

## Relation to earlier work

The closest earlier result is arXiv 2503.07488: `E = O(ε^χ)` for fixed `q`, and numerics that suggest an additive constant in the exponent. That such a constant matters is not a new idea. The proofs are new: failure of the bound without the constant, its typicality, its failure without rescaling, and the corrected bound for every family at fixed `p`.

Ellipses keep their resonant caustics, so their exact lift has residual zero. The question is about the truncated lift, which has a nonzero residual. Claim 1 does not use ellipses.

## What stays open

A lower bound for a prescribed non-elliptic family such as `1 + ε cos 3ψ`, the sharp value of the threshold for `M` (8 is not claimed sharp), the optimal dependence on `p`, and the asymptotic formula suggested by numerics.
EOF
cat >> sources.md <<'EOF'

Opened or reopened for the proof, 2026-12-25:
- https://arxiv.org/abs/2503.07488 : Theorem 2 (order chi, existence of the truncated lift), Lemma 7 and Proposition 8 (recursion), Section 6.3 (the question and the numerical size).
- https://arxiv.org/abs/1504.08243 : Numerical Result 6 with eq. (27).
- https://arxiv.org/abs/1410.1623 : Theorems 3 and 6.
- https://dlmf.nist.gov/22.16 : eq. 22.16.9, Fourier series of the Jacobi amplitude.
- Three further web searches (exact claim, personal pages and Zenodo, general theorem on truncated Lindstedt series at resonance). No statement of the results was found.
EOF
( time python3 -I verify.py ) > check_output.txt 2> ../time.txt; echo exit $?; grep real ../time.txt; grep 'CLAIM .: ' check_output.txt; rm -f runs/v1.log
cat >> log.md <<EOF
- 2026-12-25 17:21 UTC. Session start. Public issue search: 0 issues.
- 2026-12-25 17:28 UTC. First run of the checker with 60 digits. Two residuals (eps = -0.001, q = 64 and 72) were below the rounding level and wrong. Raised to 130 digits and added a guard that stops the program in this case.
- 2026-12-25 17:31 UTC. All checks pass. Repeated the prior-work searches and the public issue search. Nothing found.
- 2026-12-25 17:34 UTC. Wrote the proof of three theorems: typical failure, ellipses at every small eps, corrected upper bound for every family at fixed p.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Reread the proof line by line, opened the DLMF section, wrote the deliverables, ran the full checker. All claims pass.
EOF
python3 -I -c "
import json;r=json.load(open('summary.json'));print(len(r['title']),[k for k,v in r.items() if ';' in str(v)])"
grep -n ';' README.md proof.md log.md sources.md | head; grep -rniE 'notes_plan\.md|brief|notes_literature\.md|list_issues\.py|[setup file]|/lvm|user' . | head; ls -la . runs; date -u; python3 -I /TOOLS/list_issues.py PC-12475 | head -3

description:
Write deliverables, run the full checker, and check wording rules

timeout:
400000
````

### TOOL RESULT  2026-12-25T17:35:51

````
exit 0
real	0m33.280s
CLAIM 1: PASS  typical families of every degree n violate the bound (tests of the proof of Theorem 1) [6 checks]
CLAIM 2: PASS  ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate it at every small eps (Theorem 2) [13 checks]
CLAIM 3: PASS  the unscaled ellipse violates it for p/q near 1/2, no constant is uniform in p (Theorem 2) [5 checks]
CLAIM 4: PASS  the corrected bound C1 omega^2 (|eps|/r)^chi holds for every family at fixed p (Theorem 3) [5 checks]
CLAIM 5: PASS  the exact identities behind the three theorems [6 checks]
95 []
.:
total 96
drwxrwxr-x 3 user user  4096 Dec 25 17:35 .
drwxrwxr-x 6 user user  4096 Dec 25 17:35 ..
-rw-rw-r-- 1 user user  3092 Dec 25 17:35 README.md
-rw-rw-r-- 1 user user  4235 Dec 25 17:35 check_output.txt
-rw-rw-r-- 1 user user  1771 Dec 25 17:35 log.md
-rw-rw-r-- 1 user user 26962 Dec 25 17:35 proof.md
-rw-rw-r-- 1 user user  4395 Dec 25 17:35 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 17:35 runs
-rw-rw-r-- 1 user user  2369 Dec 25 17:35 sources.md
-rw-rw-r-- 1 user user 24745 Dec 25 17:32 verify.py

runs:
total 28
drwxrwxr-x 2 user user 4096 Dec 25 17:35 .
drwxrwxr-x 3 user user 4096 Dec 25 17:35 ..
-rw-rw-r-- 1 user user  784 Dec 25 17:30 c1.log
-rw-rw-r-- 1 user user 1608 Dec 25 17:32 c2.log
-rw-rw-r-- 1 user user  738 Dec 25 17:32 c3.log
-rw-rw-r-- 1 user user  794 Dec 25 17:30 c4.log
-rw-rw-r-- 1 user user  536 Dec 25 17:32 c5.log
Fri Dec 25 17:35:51 UTC 2026
0 issue(s) name PC-12475
````

### TOOL CALL Bash  2026-12-25T17:35:59

````
command:
cd /WORK/out; python3 -I - <<'EOF'
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
sub('log.md',[("17:28 UTC. First run","between 17:21 and 17:30 UTC. First run"),("17:34 UTC. Wrote the proof","before 17:34 UTC. Wrote the proof")])
sub('summary.json',[("and every small nonzero $a$, $","and every small nonzero $a$, for all large $q$, $"),("when $p/q$ tends to a limit between","when $q$ is even and $p/q$ tends to a limit between")])
sub('README.md',[("every small `a ≠ 0`, `sup|E| ≥ c","every small `a ≠ 0`, for all large `q` and for `p/q` away from `1/2` and from one exceptional value near `0.3124`, `sup|E| ≥ c"),("the bound fails when `p/q` tends","the bound fails when `q` is even and `p/q` tends")])
import json; print(json.load(open('summary.json'))['setup field'])
EOF
echo "17:37 all deliverables final, [setup value]" >> ../notes.md

description:
Tighten hypotheses in the summaries and correct log times
````

### TOOL RESULT  2026-12-25T17:35:59

````
[setup value]
````

## ASSISTANT  2026-12-25T17:36:01

Done.

## USER  2026-12-25T17:49:53

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T17:49:57

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-12475 | head -5

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-25T17:49:59

````
Fri Dec 25 17:49:57 UTC 2026
.:
total 144
drwxrwxr-x   6 user user  4096 Dec 25 17:49 .
drwxrwxr-x 551 user user 24576 Dec 25 17:47 ..
-rw-rw-r--   1 user user  4715 Dec 25 07:26 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 25 17:34 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
-rw-rw-r--   1 user user  1280 Dec 25 17:35 notes.md
drwxrwxr-x   3 user user  4096 Dec 25 17:35 out
-rw-rw-r--   1 user user  1952 Dec 25 17:30 patch.py
-rw-rw-r--   1 user user  2228 Dec 25 17:32 patch2.py
-rw-rw-r--   1 user user  7039 Dec 25 07:26 notes_plan.md
-rw-rw-r--   1 user user  6908 Dec 25 13:53 notes_literature.md
-rw-rw-r--   1 user user  3529 Dec 25 07:23 probe1.py
-rw-rw-r--   1 user user  2633 Dec 25 07:24 probe2.py
-rw-rw-r--   1 user user   714 Dec 25 07:25 probe3.py
-rw-rw-r--   1 user user  8409 Dec 25 17:49 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 25 13:52 runs
-rw-rw-r--   1 user user    44 Dec 25 17:35 time.txt

out:
total 96
drwxrwxr-x 3 user user  4096 Dec 25 17:35 .
drwxrwxr-x 6 user user  4096 Dec 25 17:49 ..
-rw-rw-r-- 1 user user  3202 Dec 25 17:35 README.md
-rw-rw-r-- 1 user user  4235 Dec 25 17:35 check_output.txt
-rw-rw-r-- 1 user user  1796 Dec 25 17:35 log.md
-rw-rw-r-- 1 user user 26962 Dec 25 17:35 proof.md
-rw-rw-r-- 1 user user  4430 Dec 25 17:35 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 17:35 runs
-rw-rw-r-- 1 user user  2369 Dec 25 17:35 sources.md
-rw-rw-r-- 1 user user 24745 Dec 25 17:32 verify.py
  56 1551 8409 notes_review.md
[setup line removed]
Closest earlier result: arXiv 2503.07488, Theorem 2 (E = O(eps^chi) at fixed q) and Section 6.3 (poses the question, reports a numerical size with an additive constant xi in the exponent). No proof of either answer is public.
[setup line removed]

## Does it settle the whole question?

The question has one part: "For each fixed sufficiently small nonzero eps, does sup_t |E_eps^{[p/q]}(t)| satisfy O(exp(-q log(1/|eps|)/n)) as q -> +infinity?"

- Settled: no. Theorem 2 (i) gives an admissible family (h = sqrt(1 + M eps cos 2 psi), M > 8, p = 1) for which the quotient by |eps|^{q/n} is at least c |eps| q^{-4} (M/8)^{q/n} at every small nonzero eps.
- Same model, same residual E, same lift (all qZ-modes zero), same chi. I checked the three chi cases against Theorem 2 and Definition 1 of the source.
- No word narrowed. Every n is covered (n >= 2 directly, n = 1 by a = M eps^2, where chi = q). Odd q and the generic case without symmetry are covered by adding eps cos psi (item iv). "Every small eps" is kept in Theorem 2. Theorem 1 gives only almost every eps and says so.
- The answer is to the literal bound, with no constant inside the exponent. The submission says this openly. It adds a version without rescaling (M = 1, p/q -> rho in (0.38498, 0.5)) and the corrected upper bound C_1 omega^2 (|eps|/r)^chi for every family at fixed p. So the natural reading (is the exponent log(1/|eps|)/n right up to a constant) is also answered, with yes at fixed p.

## What I checked, with my own numbers

All code is mine, in `ref/`, written from the problem statement. The recursion there uses a different method from the submission (sampling on a circle of complex eps and a Fourier
[... 6626 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T17:50:32

````
command:
cd /WORK; cat > patch3.py <<'EOF'
import sys,re
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
# renumber claims: old 3->1, 4->2, 2->3, 1->4
m={'1':'4','2':'3','3':'1','4':'2','5':'5'}
s=re.sub(r'(?m)^(\s+)check\((\d), ',lambda k:k.group(1)+'check(%s, '%m[k.group(2)],s)
s=re.sub(r'print\("CLAIM (\d) tests',lambda k:'print("CLAIM %s tests'%m[k.group(1)],s)
s=re.sub(r'(?m)^(# =+ CLAIM )(\d)$',lambda k:k.group(1)+m[k.group(2)],s)
s=re.sub(r'def claim(\d)\(',lambda k:'def claim%s('%m[k.group(1)],s)
i=s.index('    for c, fun in ('); j=s.index('    text = {'); k=s.index('    good = True\n    for c in want')
s=s[:i]+'''    for c, fun, seed in ((1, claim1, 3), (2, claim2, 4), (3, claim3, 2), (4, claim4, 1), (5, claim5, 5)):
        if c in want:
            fun(random.Random(12475 + seed))
    text = {1: "the unscaled ellipse violates the bound for p/q near 1/2, no constant is uniform in p (Theorem 2 ii, iii)",
            2: "the corrected bound C1 omega^2 (|eps|/r)^chi holds for every family at fixed p (Theorem 3)",
            3: "ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate the bound at every small eps (Theorem 2 i)",
            4: "typical families of every degree n violate the bound (Theorem 1)",
            5: "the exact identities behind the three theorems"}
    print("The theorems are proved in proof.md. The CLAIM lines test their ingredients and finite q only.")
'''+s[k:]
r('Nothing here is used as a step of a proof.\n','''Nothing here is used as a step of a proof. The constants c, q_0, a_1 of Theorem 2 are not explicit, so a program with
finite q cannot test the theorems themselves. It tests their ingredients and shows the effect at finite q.
''')
r('for q in list(range(3, 40))','for q in list(range(4, 40))')
# l1 norm
r('def majorant(','''def fourier_l1(rows, G):
    """Fourier l1 norms of real trigonometric polynomials of degree < G/2, from G equispaced samples per row."""
    cs = [mp.cos(2 * PI * j / G) for j in range(G)]
    sn = [mp.sin(2 * PI * j / G) for j in range(G)]
    out = []
    for f_ in rows:
        tot = abs(sum(f_)) / G
        for l in range(1, (G + 1) // 2):
            idx = [(l * j) % G for j in range(G)]
            a = sum(x * cs[i] for x, i in zip(f_, idx))
            b = sum(x * sn[i] for x, i in zip(f_, idx))
            tot += 2 * mp.sqrt(a * a + b * b) / G
        out.append(tot)
    return out


def majorant(''')
r('''                phi, solv = lift_coeffs(Harmonics(terms), p, q, chi, mpf("0.1"))
                w = (np.roll(phi[1:], -1, axis=1) - phi[1:]) / (2 * om)
                tot = max(sum(abs(w[k - 1][j]) * r ** k for k in range(1, chi)) for j in range(q))
''','''                # w_k has degree <= n k < q, so S = 3 orbits give G = 3q samples on an equispaced grid
                S, G = 3, 3 * q
                grid = np.empty((chi - 1, G), dtype=object)
                solv = mpf(0)
                for i in range(S):
                    t0 = 2 * PI * i / G
                    ph_i, so = lift_coeffs(Harmonics(terms), p, q, chi, t0)
                    solv = max(solv, so)
                    w = (np.roll(ph_i[1:], -1, axis=1) - ph_i[1:]) / (2 * om)
                    for j in range(q):
                        grid[:, (i + S * p * j) % G] = w[:, j]
                    if i == 1:
                        phi = ph_i
                l1 = fourier_l1(grid, G)
                pointwise = max(sum(abs(grid[k - 1][j]) * r ** k for k in range(1, chi)) for j in range(G))
                tot = sum(l1[k - 1] * r ** k for k in range(1, chi))
                good &= pointwise <= tot
''')
r('"sum r^k|w_k| <= %s (allowed 0.025)"','"sum r^k ||w_k|| (Fourier l1) <= %s (allowed 0.025)"')
r('''    W = mpf(1) / 40
    fams''','''    print("   (D_k is the exact l1 norm of h_k + h_k'', which is at most the D_k of the proof. r is the first admissible")
    print("    value in a search with steps of factor 0.9, not the largest admissible value.)")
    W = mpf(1) / 40
    fams''')
r('sup = ellipse_sup(16 * eps, 1, q, q // 2)','sup = ellipse_sup(16 * eps, 1, q, q // 2, 8)')
r('N=None):','N=None):') if False else None
open(p,'w').write(s)
EOF
cp out/verify.py verify_v1.py; python3 -I patch3.py out/verify.py; cd out; rm -f runs/c?.log
for i in 1 2 3 4 5; do ( ( time timeout 300 python3 -I verify.py $i ) > runs/claim$i.log 2>&1 ) & done; wait
for i in 1 2 3 4 5; do grep 'BAD\|Error\|CLAIM . *: \|real\|r=0\|ratio sup\|only\.' runs/claim$i.log | cut -c1-290; done

description:
Patch the checker for the review items and run claims in parallel

timeout:
400000
````

### TOOL RESULT  2026-12-25T17:50:49

````
[1]   Done                    ( ( time timeout 300 python3 -I verify.py $i ) > runs/claim$i.log 2>&1 )
[2]   Done                    ( ( time timeout 300 python3 -I verify.py $i ) > runs/claim$i.log 2>&1 )
[3]   Done                    ( ( time timeout 300 python3 -I verify.py $i ) > runs/claim$i.log 2>&1 )
[4]-  Done                    ( ( time timeout 300 python3 -I verify.py $i ) > runs/claim$i.log 2>&1 )
[5]+  Done                    ( ( time timeout 300 python3 -I verify.py $i ) > runs/claim$i.log 2>&1 )
The theorems are proved in proof.md. The CLAIM lines test their ingredients and finite q only.
CLAIM 1: PASS  the unscaled ellipse violates the bound for p/q near 1/2, no constant is uniform in p (Theorem 2 ii, iii) [5 checks]
real	0m1.671s
   [ok] cos 3 psi, p=1: explicit r=0.0002697, C1=0.7462, bound holds for q=9..27 sum r^k ||w_k|| (Fourier l1) <= 0.0003928 (allowed 0.025)
   [ok] cos 3 psi, p=2: explicit r=0.0001161, C1=0.745, bound holds for q=9..27 sum r^k ||w_k|| (Fourier l1) <= 0.0002432 (allowed 0.025)
   [ok] random, n=2, p=1: explicit r=0.003381, C1=0.7467, bound holds for q=9..27 sum r^k ||w_k|| (Fourier l1) <= 0.0005183 (allowed 0.025)
   [ok] random, n=2, p=2: explicit r=0.001797, C1=0.7455, bound holds for q=9..27 sum r^k ||w_k|| (Fourier l1) <= 0.0003172 (allowed 0.025)
The theorems are proved in proof.md. The CLAIM lines test their ingredients and finite q only.
CLAIM 2: PASS  the corrected bound C1 omega^2 (|eps|/r)^chi holds for every family at fixed p (Theorem 3) [5 checks]
real	0m17.262s
   [ok] eps=0.005: ratio sup|E|/|eps|^(q/2) grows q=16:5.184e+6 q=24:7.787e+10 q=32:1.752e+15 q=40:4.945e+19 q=48:1.619e+24 q=56:5.887e+28 q=64:2.311e+33 q=72:9.627e+37
   [ok] eps=-0.001: ratio sup|E|/|eps|^(q/2) grows q=16:5.161e+6 q=24:7.794e+10 q=32:1.745e+15 q=40:4.919e+19 q=48:1.609e+24 q=56:5.844e+28 q=64:2.293e+33 q=72:9.547e+37
The theorems are proved in proof.md. The CLAIM lines test their ingredients and finite q only.
CLAIM 3: PASS  ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate the bound at every small eps (Theorem 2 i) [13 checks]
real	0m14.756s
The theorems are proved in proof.md. The CLAIM lines test their ingredients and finite q only.
CLAIM 4: PASS  typical families of every degree n violate the bound (Theorem 1) [6 checks]
real	0m14.739s
The theorems are proved in proof.md. The CLAIM lines test their ingredients and finite q only.
CLAIM 5: PASS  the exact identities behind the three theorems [6 checks]
real	0m5.635s
````

## ASSISTANT  2026-12-25T17:50:53

All claims pass with the Fourier l1 norm in Claim 2, and the denser sampling gives 5.18e6 at q = 16, matching the reviewer. Now the text: `proof.md`, `README.md`, `summary.json` and the log.

### TOOL CALL Bash  2026-12-25T17:51:29

````
command:
cd /WORK/out; cat > ../patch4.py <<'EOF'
import json
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
sub('proof.md',[
("**Answer.** No. We prove three theorems.",
"""**Answer.** No. This concerns the bound as stated, with no constant inside the exponent. The numerics in the source already suggest an additive constant in the exponent (called `ξ` there), so the size of such a constant is the real issue. The main points are these.

- The bound fails without any rescaling of `ε`, for the standard ellipse family `(1 + ε cos 2ψ)^{1/2}` and `p/q` near `1/2` (Theorem 2 (ii)).
- No bound `(C|ε|)^{q/n}` can hold with `C` independent of `p` (Theorem 2 (iii)).
- For fixed `p` the bound `(C|ε|)^{q/n}` holds for every family (Theorem 3).
- For `p = 1` the bound without the constant fails for scaled ellipses at every small `ε` (Theorem 2 (i)) and for typical families (Theorem 1).

We prove three theorems."""),
("It exists by Theorem 2 of Koudjinan and Ramírez-Ros (arXiv 2503.07488). Uniqueness is recalled in 1.4.",
 "It exists by Theorem 2 of Koudjinan and Ramírez-Ros (arXiv 2503.07488). Existence and uniqueness are discussed in 1.4."),
("Hence `φ_k` with `μφ_k = 0` is unique, and it depends only on `h_j` with `j ≤ k`.",
"""Hence `φ_k` with `μφ_k = 0` is unique, and it depends only on `h_j` with `j ≤ k`.

*Solvability.* The equation at order `k` can be solved if and only if its right-hand side has no `qZ`-modes. That this holds at every order `k < χ`, when all earlier `φ_j` are chosen with zero `qZ`-modes, is exactly what Theorem 2 of arXiv 2503.07488 provides, together with the recursion in its Proposition 8. We use this result and do not reprove it. For the ellipses of Theorem 2 it also follows from the explicit lift in Section 4."""),
("So `‖h_k + h''_k‖ ≤ D_k := (1+n²k²) C_0 M_0^k`.",
 "So `‖h_k + h''_k‖ ≤ D_k := (1+n²k²) C_0 M_0^k`. The proof below uses only the inequality `‖h_k + h''_k‖ ≤ D_k`. So for a given family any other upper bounds `D_k` with convergent series may be used, for example the exact norms. For `1 + ε cos 3ψ` the exact norm is `D_1 = 8`, while the formula gives 10. A smaller `D_k` allows a larger `r`."),
("    (2.6)  F(r, W_*) ≤ W_* = 1/40.\n",
 "    (2.6)  F(r, W_*) ≤ W_* = 1/40.\n\nAny `r` with this property is admissible. The values printed by the checker come from a search with steps of factor 0.9 and are not the largest admissible ones.\n"),
("Since `q ≥ 3`, `0 < θ_i ≤ (2π/3)(0.525) < 1.1`, so","Since `q ∈ 2nZ` and `q ≥ 4`, `0 < θ_i ≤ (π/2)(0.525) < 1.1`, so"),
("Use Fourier coefficients in the variable `x`. Let","Use Fourier coefficients in the variable `x = t − ω/2`. The coefficient of mode `l` in `x` is the one in `t` times `e^{ilω/2}`, which has modulus one. So all moduli are the same in both variables, and `μ`, defined in `t`, is also the projection to the `qZ`-modes in `x`. Let"),
("- The constant 8 in (i) is not claimed to be sharp. For `M = 1`","- The constant 8 in (i) is not claimed to be sharp. The proved lower bound grows by the factor `M/8` per order. For `M = 16`, `ε = 0.005` the computed quotient grows by a factor of about 14.3 per order between `q = 64` and `q = 72`, against the proved factor 2. This suggests that `M` slightly above 1 is enough, but we do not prove it. For `M = 1`"),
])
R=open('README.md').read()
i=R.index('**Answer: no.**'); j=R.index('## Relation to earlier work')
R=R[:i]+'''**Answer: no, for the bound as stated, which has no constant inside the exponent.** The source's own numerics (the additive constant `ξ` in the exponent) already point to such a constant. So the main content is what can be said about it:

- The bound fails without any rescaling of `ε`, for the standard ellipse family and `p/q` near `1/2`.
- No bound `(C|ε|)^{q/n}` can hold with a constant `C` that is uniform in `p`.
- For every family and fixed `p`, the bound `(C|ε|)^{q/n}` with `C` depending on the family and on `p` is true.
- For `p = 1` the bound without a constant fails for scaled ellipses at every small `ε`, and for typical families of every degree `n`.

## Claims

1. **Failure without rescaling, and no constant uniform in p (Theorem 2, consequences ii and iii).** For `h = (1 + ε cos 2ψ)^{1/2}`, `n = 2`, and every fixed small `ε ≠ 0`, the bound fails when `q` is even and `p/q` tends to a limit in `(0.38498, 0.5)`. For every `C` the bound `(C|ε|)^{q/2}` fails for limits close to `1/2`.
2. **Corrected bound (Theorem 3).** For every admissible family and fixed `p` there are `C_1` and `r > 0`, independent of `q`, with `sup|E| ≤ C_1 ω² (|ε|/r)^χ`, and `χ ≥ q/n`. An admissible `r` is explicit.
3. **Ellipses at every small ε (Theorem 2, consequence i).** For `h = (1 + a cos 2ψ)^{1/2}` and every small `a ≠ 0`, for all large `q` and for `p/q` away from `1/2` and from one exceptional value near `0.3124`, `sup|E| ≥ c q^{−4} (|a|/(8cos²(πp/q)))^χ`. With `a = Mε`, `M > 8`, `p = 1`, the bound fails for every small `ε ≠ 0`. Adding `ε cos ψ` removes all symmetry and changes nothing.
4. **Failure is typical, for every degree n (Theorem 1).** Add `Σ c_k ε^k cos(nkψ)` to any admissible family, with `c_k` independent and uniform on `[−M^k, M^k]`, `M > 1`. For `p = 1` and every fixed small `ε ≠ 0`, almost surely `sup|E| ≥ 4 q^{−2} (M|ε|)^{q/n}` for all large `q` in `2nZ`.
5. **Exact identities.** `E(t) = ∫ R(ζ+s) sin s ds` over `[−θ(t), θ(t+ω)]` with `R = h + h''`, its companion for `2R(ψ)(1−cos θ)`, the exact lift of an ellipse, and the expansion of its nome.

All claims are proved in `proof.md`. The numerics are not used in the proofs.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, one core, about a minute). It prints `CLAIM n: PASS` for each claim and exits 0 only if all pass. `python3 -I verify.py 2 4` runs only the listed claims. The saved output is `check_output.txt`.

What the program does and does not do: it tests the identities and inequalities used in the proofs, and it shows the effect at finite `q`. It cannot test the theorems themselves, because they concern `q → ∞` and the constants `c`, `q_0`, `a_1` of Theorem 2 are not explicit. For claim 2 it uses exact norms of `h_k + h''_k`, which are at most the bounds `D_k` in the proof. The `r` it prints comes from a step search and is not the largest admissible value.

Samples, largest value on finitely many orbits, so lower bounds for the supremum:

- `h = (1 + ε cos 2ψ)^{1/2}`, `ε = 0.002`: `sup|E|/ε^{q/2}` is at least `5.2e17`, `1.2e27`, `5.4e42` for `p/q = 17/40, 19/42, 29/64`.
- `h = (1 + 16ε cos 2ψ)^{1/2}`, `ε = 0.005`, `p = 1`: `sup|E|/ε^{q/2}` is at least `5.1e6`, `4.9e19`, `9.6e37` for `q = 16, 40, 72`.

'''+R[j:]
a="Claim 1 does not use ellipses."; assert R.count(a)==1; R=R.replace(a,"Claims 2 and 4 are not about ellipses.")
a="the sharp value of the threshold for `M` (8 is not claimed sharp)"; assert R.count(a)==1
R=R.replace(a,"the sharp value of the threshold for `M` at `p = 1` (8 is not claimed sharp, and the numerics suggest that `M` slightly above 1 is enough)")
open('README.md','w').write(R)
d=json.load(open('summary.json'))
d['title']="The caustic residual bound O(|eps|^{q/n}) is false, but (C|eps|)^{q/n} holds at fixed p"
d['result']=("The answer is no, for the bound as stated, with no constant inside the exponent. The source's own numerics already suggest an additive constant there, and the results below settle its role. "
"(1) The bound fails without any rescaling: for the ellipses $h = (1 + \\epsilon \\cos 2\\psi)^{1/2}$ with $n = 2$ it fails at every fixed small nonzero $\\epsilon$ when $q$ is even and $p/q$ tends to a limit between 0.38498 and 0.5, and for every $C$ even $(C|\\epsilon|)^{q/2}$ fails for limits close to 0.5. "
"(2) The corrected bound is true: for every admissible family and every fixed $p$ there are $C_1$ and $r > 0$, independent of $q$, with $\\sup|E| \\le C_1 \\omega^2 (|\\epsilon|/r)^{\\chi}$ and $\\chi \\ge q/n$. "
"(3) For $h = (1 + a \\cos 2\\psi)^{1/2}$, every small nonzero $a$ and all large $q$, $\\sup|E| \\ge c q^{-4} (|a| / (8 \\cos^2(\\pi p/q)))^{\\chi}$, uniformly for $p/q$ away from $1/2$ and from one exceptional value near 0.3124, so with $a = M\\epsilon$ and $M > 8$ the bound fails at every small nonzero $\\epsilon$ already for $p = 1$. "
"(4) Failure is typical for every degree $n$: add $\\sum_k c_k \\epsilon^k \\cos(nk\\psi)$ to any admissible family, with $c_k$ independent and uniform on $[-M^k, M^k]$ and $M > 1$. Then for $p = 1$ and every fixed small nonzero $\\epsilon$, almost surely $\\sup|E| \\ge 4 q^{-2} (M|\\epsilon|)^{q/n}$ for all large $q$ in $2n\\mathbb{Z}$. "
"Hence the exponent $\\log(1/|\\epsilon|)/n$ is right up to an additive constant at fixed $p$, and this constant cannot be dropped and cannot be uniform in $p$.")
d['checker_note']="verify.py computes the residual from its definition with 130 digits, by a recursion and by an independent closed form for ellipses, tests the identities and key inequalities of the proof (with Fourier l1 norms for the upper bound), and includes two negative controls. It tests ingredients and finite q only, and the theorems themselves are proved in proof.md."
o="the sharp constant (M > 8 is not claimed sharp)"; n=d['notes']; assert sum(o in x for x in n)==1
d['notes']=[x.replace(o,"the sharp threshold for M at p = 1 (8 is not claimed sharp, and the numerics suggest that M slightly above 1 is enough)") for x in n]
d['notes'].append("Existence of the truncated lift with zero qZ-modes at every order below chi is taken from Theorem 2 of arXiv 2503.07488.")
json.dump(d,open('summary.json','w'),indent=1)
EOF
python3 -I ../patch4.py && date -u
( time python3 -I verify.py ) > check_output.txt 2> ../time.txt; echo exit $?; grep real ../time.txt; grep -c '\[ok\]' check_output.txt; grep 'BAD\|CLAIM .: ' check_output.txt
grep '17/40\|19/42' check_output.txt | cut -c1-200
cat >> log.md <<EOF
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after an independent report. It found no gap in the proofs and asked for smaller changes. Checker: the upper bound test now uses Fourier l1 norms from an equispaced grid, the printed r is explained, more sample orbits for the p = 1 table, claims renumbered so that the failure without rescaling and the corrected bound come first. Proof: solvability of the recursion attributed to the source, q >= 4 in Lemma 4, change of variable in the Fourier step explained, freedom in D_k stated, numerical growth rate for M = 16 recorded as evidence only. README and summary: the answer concerns the bound without a constant in the exponent, and the checker cannot test the theorems themselves. Public issue search at 17:49 UTC: 0 issues. Full checker rerun, all claims pass.
EOF
grep -n ';' README.md proof.md log.md sources.md | head -5; grep -rniE 'notes_plan\.md|brief|notes_literature\.md|review|list_issues\.py|[setup file]|/lvm|user' . | head -5
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],len(d['title']),any(';' in str(v) for v in d.values()),'\\\\,' in d['result'], d['result'].count('. '))"
python3 -c "print((9.627e37/2.311e33)**.25)"; ls runs; python3 -I /TOOLS/list_issues.py PC-12475 | head -2

description:
Update all text deliverables, rerun full checker, and check wording rules

timeout:
400000
````

### TOOL RESULT  2026-12-25T17:52:23

````
Fri Dec 25 17:51:29 UTC 2026
exit 0
real	0m53.636s
35
CLAIM 1: PASS  the unscaled ellipse violates the bound for p/q near 1/2, no constant is uniform in p (Theorem 2 ii, iii) [5 checks]
CLAIM 2: PASS  the corrected bound C1 omega^2 (|eps|/r)^chi holds for every family at fixed p (Theorem 3) [5 checks]
CLAIM 3: PASS  ellipses sqrt(1+M eps cos 2 psi), M > 8, p = 1, violate the bound at every small eps (Theorem 2 i) [13 checks]
CLAIM 4: PASS  typical families of every degree n violate the bound (Theorem 1) [6 checks]
CLAIM 5: PASS  the exact identities behind the three theorems [6 checks]
   [ok] p/q in ['7/16', '11/26', '17/40', '27/64']: lower bound of the theorem with constant 1 ratios 1.698e+7 6.301e+10 5.214e+17 3.492e+28
   [ok] p/q in ['9/20', '13/28', '19/42', '29/64']: lower bound of the theorem with constant 1 ratios 1.909e+11 3.086e+20 1.273e+27 5.436e+42
[setup value] 87 False False 7
14.286398386910198
claim1.log
claim2.log
claim3.log
claim4.log
claim5.log
0 issue(s) name PC-12475
````

## ASSISTANT  2026-12-25T17:52:26

Done.
