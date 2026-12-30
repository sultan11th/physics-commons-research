# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91413. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T18:29:33 to 2026-12-29T18:54:13.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-29T18:29:33

[Instruction text removed. It starts the work on PC-91413 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T18:29:36

````
command:
cd /WORK/PC-9014025; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; cat notes_plan.md | head -150; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-29T18:29:36

````
Tue Dec 29 18:29:36 UTC 2026
.:
total 156
drwxrwxr-x    7 user user  4096 Dec 29 18:29 .
drwxrwxr-x 1368 user user 61440 Dec 29 18:28 ..
-rw-rw-r--    1 user user  5605 Dec 29 18:20 notes_statement.md
-rw-rw-r--    1 user user  9279 Dec 29 18:25 code_search.md
drwxrwxr-x    5 user user  4096 Dec 29 18:28 dl
drwxrwxr-x    2 user user  4096 Dec 29 18:15 input
drwxrwxr-x    2 user user  4096 Dec 29 18:20 out
-rw-rw-r--    1 user user  4208 Dec 29 18:20 notes_plan.md
-rw-rw-r--    1 user user  5285 Dec 29 18:29 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 18:19 probe
drwxrwxr-x    3 user user  4096 Dec 29 18:28 runs

input:
total 40
drwxrwxr-x 2 user user 4096 Dec 29 18:15 .
drwxrwxr-x 7 user user 4096 Dec 29 18:29 ..
-rw-rw-r-- 1 user user    2 Dec 29 18:15 accepted_results.json
-rw-rw-r-- 1 user user 6461 Dec 29 18:15 problem.json
-rw-rw-r-- 1 user user  856 Dec 29 18:15 proposal_comments.md
-rw-rw-r-- 1 user user 7279 Dec 29 18:15 proposal_issue.md
-rw-rw-r-- 1 user user   70 Dec 29 18:15 related_index.md
-rw-rw-r-- 1 user user    2 Dec 29 18:15 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 29 18:20 .
drwxrwxr-x 7 user user 4096 Dec 29 18:29 ..
-rw-rw-r-- 1 user user  806 Dec 29 18:29 log.md
-rw-rw-r-- 1 user user 1448 Dec 29 18:29 sources.md
   64   885  5605 notes_statement.md
   72   277  9279 code_search.md
   40   687  4208 notes_plan.md
   35   851  5285 notes_literature.md
    0     1     2 input/accepted_results.json
    8   631  6461 input/problem.json
   14   140   856 input/proposal_comments.md
   82   782  7279 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  473  6666 53596 total
[setup line removed]

## Main target
Theorem (answer YES). There are Borel probability laws mu_1, mu_2 on [1,2]x(0,1/2] such that the circular-orbit map (Q,V) with m=1 under mu_1 and with m=2 under mu_2 have the same joint law, and E V^2 > 0. In the construction mu_1 sits on ONE radius r0 (for example 1.4) with a smooth spread of inclinations down to face-on, and mu_2 has correlated radius and inclination near r0. The same argument should give every mass ratio > 1.

## What counts as settled
An explicit pair (mu_1, mu_2) with a proof that the joint laws agree exactly, that mu_2 is a positive measure, and that the support lies in [1,2]x[0,1/2]. A numerical match alone does not count.

## Routes
Route A (best): parabola superposition with an analytic series.
1. In (q,u) with u=V^2, the orbit (r,a) is the arc u = h - k(q-r)^2, u>0, with k=m/r^3 and h=m a^2/r. Uniform phase gives density proportional to sqrt(k) u^(-1/2) dq on it. So the maps agree iff two superpositions of parabolas with measure dq agree on u>0. Routine (derived here).
2. Constant-k model: a parabola of curvature k1 is a superposition of narrower ones (k2>k1) with vertices under h=H-k'(r-r0)^2, 1/k'=1/k1-1/k2. Only u>0 matters, so the support is compact. Routine.
3. True k=m/r^3: an ansatz in t=B(r)-h gives a triangular recursion with rational coefficients (up to beta factors). Routine (derived and tested).
4. Convergence of the series for small t. Known tool, to be written out: analytic symbol calculus (Boutet de Monvel-Kree, Sjostrand). NOT yet proved here. This is the only non-routine step.
5. Positivity: density = t^(alpha-1/2)(N_0(r)+O(t)) with N_0>0, so small H gi
[... 2493 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:29:37

````
command:
cd /WORK/PC-9014025; python3 -I /TOOLS/list_issues.py PC-9014025 | head -40
````

### TOOL RESULT  2026-12-29T18:29:37

````
0 issue(s) name PC-9014025
````

### TOOL CALL Bash  2026-12-29T18:29:40

````
command:
cd /WORK/PC-9014025; cat notes_statement.md notes_literature.md; cat input/proposal_comments.md; cat out/log.md out/sources.md
````

### TOOL RESULT  2026-12-29T18:29:40

````
# Brief: PC-9014025, factor-two mass ambiguity in a velocity-delay map

## Exact statement
Law of (r,a) on [1,2]x[0,1/2], Borel probability, any correlation. phi uniform on [0,2pi), independent.
Q = r(1+a cos phi), V = sqrt(m/r) a sin phi.
"Can m=1 and m=2 give identical joint laws of (Q,V) with E V^2>0?" The orbit laws may differ. Equivalently a>0 a.s. in both.
Success for YES: two probability measures plus a proof that all mixed moments (or the laws) agree. Full text: input/proposal_issue.md.

## Answer found in preparation: YES (one proof step left, step 4)

### 1. Reduction
u=V^2. Orbit: u = h - k(q-r)^2 on u>0, k=m/r^3, h=m a^2/r. Conditional density along the arc: sqrt(k)/(pi sqrt(u)) dq over both signs of V (dphi = dq/(r a |sin phi|), r a|sin phi| = sqrt(u/k)).
V is symmetric given Q, so the law of (Q,V) is fixed by that of (Q,u), and u=0 has probability 0 when a>0.
If w_m(r,h) is the orbit density and n_m = w_m sqrt(k), the maps agree iff for all q and all u>0
  int n_1(r, u+k_1(r)(q-r)^2) dr = int n_2(r, u+k_2(r)(q-r)^2) dr.
Equal densities give equal total mass, so one common normalisation works.

### 2. Mass-1 side
Scale r=r0 s (r0=1.4), h -> h/r0, V^2 -> V^2 r0. Then k_1=1/s^3, k_2=2/s^3, a^2 = h s/m. Below r means s.
mu_1 on s=1 with n_1 = (H-h)^alpha, 0<h<H. Target: G = (H-u-(q-1)^2)_+^alpha. Used alpha=3/2, beta=alpha-1/2=1.

### 3. Mass-2 side
A(r)=k_2(r)-1 (positive for r<2^(1/3)), q*(r)=(k_2 r-1)/A, B(r)=H-(k_2/A)(r-1)^2.
Identity: B(r)-u-k_2(q-r)^2 = tau - A(r)(q-q*(r))^2 with tau=H-u-(q-1)^2.
Ansatz n_2(r,h)=N(r,t), t=B(r)-h>0. For u>0 the arc has h>u>0, so h<=0 is never used.
Put x=sqrt(A)(q*(r)-q), J=dr/dx>0. Need for q near 1 and small tau:
  int J N(r(q,x), tau-x^2) dx = tau^alpha.
N = sum_j t^(beta+j) N_j(r). Order tau^(alpha+n):
  sum_{l=0..n} Beta(l+1/2, beta+n-l+1) [x^(2l)](J N_{n-l}(r(q,x))) = delta_{n0}.
l=0 gives N_n, as r(q,0) is a local analytic change of variable. N_0(r)=(dx/dr at x=0)/Beta(1/2,alpha+1/2)>0, N_0(1)=3/2.

### 4. STILL TO PROVE: convergence of N for small t, uniformly near r=1
Set N_j=M_j/Gamma(beta+j+1). The recursion becomes
  sum_l (1/(4^l l!)) d_x^(2l)[J M_{n-l}(r(q,x))]_{x=0} = delta_{n0} Gamma(alpha+1)/sqrt(pi).
Need |M_j| <= C^(j+1) j! on a fixed complex disc. This is the formal stationary-phase expansion (lambda ~ 1/t) of
  (T M)(q)=int exp(-lambda A(r)(q-q*(r))^2) M(r,lambda) dr = const lambda^(-1/2).
Trap: bounding the recursion term by term with absolute values loses a binomial per step and seems to give (n!)^2. Cancellation matters.
Suggested proof (sketch, check every line): write M=S g, with S the formal expansion of int exp(+lambda A(r)(q'-q*(r))^2) g(q',lambda) dq' along the imaginary direction. One application of S or T keeps n! growth on a smaller disc (Cauchy, l!(n-l)!<=n!).
In T S the phase is (q'-q) theta, theta=A(r)(q+q'-2q*(r)), linear in q'-q. For q'=q near 1, theta is a local coordinate in r (d theta/dr nonzero at x=0). So T S is an elliptic analytic pseudodifferential operator in q at theta=0. Formal analytic symbols form an algebra with inverses of elliptic elements (Boutet de Monvel-Kree 1967, Sjostrand 1982, neither opened yet, open before citing). So g=(TS)^(-1)const has n! growth, and M=S g.
Uniqueness of the recursion solution identifies this M with the series. Avoiding the theorem: prove the formal-norm lemma directly in one variable.
Other options: Volterra equation after a finite parametrix in a scale of analytic functions, or explicit constants at tiny H.

### 5. Finish
All constants in step 4 are independent of H. For small H: B>0 only on a short interval around r=1, 0<t<=H, and N=t^beta(N_0+O(H+|r-1|))>0. Bounded inclinations a^2=h s/2 are small. E V^2>0.
The identity holds for real q in the support by convergence. For the other q both sides vanish on u>0 (tau<=0).
Same proof for mass ratio M>1: k_2=M/s^3, A=k_2-1>0 at s=1. Worth stating as a corollary after checking.

## Numbers already obtained
- probe/series.py W alpha H...: mpmath check at 15
[... 9999 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:29:40

````
command:
cd /WORK/PC-9014025; cat input/proposal_issue.md; ls -R dl probe runs | head -50; wc probe/*; cat probe/series.py
````

### TOOL RESULT  2026-12-29T18:29:40

````
# [Newly posed problem] Can a factor of two in central mass be invisible in a complete velocity–delay map?

### Origin

Newly posed from my own research

### Field

Astrophysics. Reverberation mapping and black hole mass inference.

### Statement

A central flash is reprocessed instantaneously and isotropically by material on circular Keplerian orbits. Use length unit $R_0$, mass unit $M_0$, delay unit $R_0/c$ and line-of-sight velocity unit $\sqrt{GM_0/R_0}$. The dimensionless central mass is $m$. Assume Newtonian motion and no local line broadening.

Each model has a Borel probability law for the response-weighted pair $(r,a)$ on $[1,2]\times[0,1/2]$, where $r$ is orbital radius and $a=\sin i$ for inclination $i$. Radius and inclination may be arbitrarily correlated. Conditional on this pair, phase $\phi$ is uniform on $[0,2\pi)$. The exact velocity–delay map is the joint probability law of

$$
Q=r(1+a\cos\phi),\qquad V=\sqrt{m/r}\,a\sin\phi .
$$

**Can $m=1$ and $m=2$ give identical joint laws of $(Q,V)$ with $\mathbb E V^2>0$?**

The orbit distributions may differ. The positive width excludes a purely face-on source. Equivalently one can require $a>0$ almost surely in both models, because the part at zero velocity can be removed and the rest renormalized.

### Best known result

Our [seven-page note](https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/proof.pdf) proves that for a known mass the full map determines the joint orbit law. When each model has inclinations bounded away from face-on, even the law of $W=QV^2$ alone identifies mass. The full map also identifies mass if radius and inclination are independent in each model.

With the unrestricted correlations in the question we prove a necessary condition for a coincidence,

$$
\mathbb E[QV^2]<\frac3{40}.
$$

The elementary mass-one ceiling is $1/8$. Two exact algorithms verify our stronger bound.

### What has been tried

The positive endpoint of $W$ is one scale. A second scale comes from a negative critical value of the analytically continued density after removing its square-root singularity at zero. This argument uses a gap in inclination.

Without the gap, we construct an exact match of the entire **one-dimensional** $W$ law at masses one and two using a positive integral correction. Separately, for any finite list of polynomial moments of the **joint** map we construct smooth orbit laws of positive line width matching that list exactly. The widths can shrink as the list grows. Neither result matches the full joint law.

### Why it matters

The velocity–delay map records where in a line profile an echo arrives at each delay. A mass ambiguity even in perfect data from strictly circular orbits would quantify a limitation of mass inference before adding measurement noise, radial flows or anisotropic emission.

### How an answer can be checked

A positive answer could specify two probability measures and prove equality of all mixed moments, which suffice by compact support. A negative answer must cover arbitrarily small positive inclinations, atoms and arbitrary correlations. Equivalently, maximize the common $\mathbb E W$ over matching maps, allowing face-on mass. Compactness gives attainment, and the question is whether this maximum is positive.

The [checker](https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/certify.py) proves two strict polynomial inequalities from [these coefficients](https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/dual.txt) and rejects seven altered attempts. A [separate exact computation](https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/interpolate.py) interpolates on 1,024 boxes per mass. We also supply [finite moment pairs](https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/moments.py), [direct cubic tests](h
[... 8030 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:33:31

````
command:
cd /WORK/PC-9014025; mkdir -p scratch; cat > notes.md <<'E'
# notes
## Proof found (route A, function version, no formal symbols) 
M=mass ratio, r scaled. A=M/r^3-1, q*=(M/r^2-1)/A, t=B(r)-h, target alpha=1: tau.
S g(r,t)=A^-1/2 int g(q*+iy/sqrtA, t-y^2)dy, T N(q,tau)=int N(r,tau-A(q-q*)^2)dr. zeta=q'-q, theta=A(q+q'-2q*).
T S g = int_{|zeta|^2<tau} beta(q,zeta,-conj zeta) g(q+zeta,tau-|zeta|^2) dA (Stokes, boundary in curve tau+zeta theta=0).
beta=-2 dr/dtheta, cubic (p-2+theta)r^3+2Mr=Mp, p=q+q' ; r=(p/2)V(w), w=(p-2+theta)p^2/(8M), v+wv^3=1.
g=sum g_m t^m/m!: sum_{k+m=n}(-1)^k k! sum_{l<=k} beta_{k-l,k} g_m^(l)/l! = delta_{n0}/pi. 
Nagumo: |g_n|<=G n! (L/d)^n, d=R-|q-1|, factor f(l)=l!e^l/l^l. Positivity from Re g>0. Uniform in M>=2.
E
cat > scratch/opt.py <<'E'
from math import *
def c(n): return comb(3*n,n)/(2*n+1)
def f(l): return 1 if l==0 else factorial(l)*exp(l)/l**l
def m0def(R):
    return 3*R+12*R**2+29*R**3+30*R**4+15*R**5+3*R**6+sum((n+1)*c(n+1)*(R/2)**n*(1+R)**(2*n+3) for n in range(2,60))
def S(k,z,R):  # theta^k coefficient at zeta=z
    P=2+2*R+z; W0=(2*R+z)*P*P/16
    return P**3/8*(P*P/16)**k*sum(comb(n+k,k)*(n+k+1)*c(n+k+1)*W0**n for n in range(0,90))
best=None
for i in range(4,30):
    R=i/200
    e=m0def(R)
    P=2+3*R
    if e>=.95 or 3*R*P*P/16>.13: continue
    m=1-e
    Sk=[S(k,R,R) for k in range(0,40)]
    lam=lambda L:sum(f(k)*Sk[k]*L**-k for k in range(1,40))
    lo,hi=1,1e4
    for _ in range(80):
        mid=(lo*hi)**.5
        if lam(mid)>m: lo=mid
        else: hi=mid
    L=hi
    H=0
    for j in range(1,4000):
        h=j*1e-6; s=sqrt(2.2*h)
        if s>=R: break
        x=L*h/(R-s)
        if x<1 and x/(1-x)/m < 1/(1+m0def(s)): H=h
    print(R,round(e,3),round(L,2),H)
E
python3 scratch/opt.py; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-29T18:33:32

````
0.02 0.069 8.55 0.000138
0.025 0.09 9.43 0.000198
0.03 0.113 10.47 0.00026
0.035 0.137 11.68 0.000319
0.04 0.163 13.14 0.000372
0.045 0.191 14.89 0.000416
0.05 0.222 17.03 0.000448
0.055 0.255 19.69 0.00046499999999999997
0.06 0.291 23.04 0.000468
0.065 0.331 27.37 0.000455
0.07 0.373 33.06 0.00042699999999999997
0.075 0.42 40.79 0.000386
0.08 0.471 51.65 0.000332
0.085 0.527 67.58 0.000271
0.09 0.589 92.37 0.000205
0.095 0.657 134.07 0.00014099999999999998
0.1 0.732 213.02 8.2e-05
0.105 0.815 395.36 3.7e-05
0.11 0.907 1052.87 8e-06
2.3.4 1.4.1
````

### TOOL CALL Bash  2026-12-29T18:36:09

````
command:
cd /WORK/PC-9014025; date -u
python3 -I /TOOLS/list_issues.py --comments 14025 | tail -5
cat >> notes.md <<'E'
General conditions C1-C8 for M>=M0 (s0=1/M0) in verify.py/proof.md. M0=2: H=1/2500,R=1/20,L=18 (scratch/opt.py). E QV^2=H/6.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: central masses 1 and M >= 2 with the same velocity-delay map.

Run: python3 -I verify.py      (needs numpy and sympy)

Claims 1, 2 and 5 are exact (sympy identities, or rational arithmetic rounded outward).
Claim 3 is an exact rational power-series check up to a finite order.
Claim 4 is a floating-point test. It supports the proof but is not part of it.
The convergence and contour steps are proved in proof.md (Lemmas 4, 5 and 6).
"""
import sys
from fractions import Fraction as F
from math import comb, factorial, isqrt, pi
import numpy as np
import sympy as sp

results = {}


def claim(n, ok, text):
    results[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)


# ------------------------------------------------------------------ helpers
def c(n):
    """Coefficients of V: v + w v^3 = 1, v = sum (-1)^n c(n) w^n."""
    return F(comb(3 * n, n), 2 * n + 1)


E_UP = F(27182818285, 10**10)          # upper bound for e = 2.71828182845904...
C274 = F(27, 4)


def f_up(k):
    """Upper bound for f(k) = k! e^k / k^k."""
    return F(1) if k == 0 else factorial(k) * E_UP**k / F(k)**k


def sqrt_up(x, den=10**12):
    """Rational upper bound for sqrt(x), x a nonnegative Fraction."""
    y = x * den * den
    n = -((-y.numerator) // y.denominator)
    r = isqrt(n)
    return F(r if r * r >= n else r + 1, den)


def phi_k_up(k, W, nmax=80):
    """Upper bound for phi^(k)(W)/k!, phi(W) = sum (n+1) c(n+1) W^n, W >= 0.
    Tail: (j+1) c(j+1) <= (1/2) (27/4)^(j+1)."""
    s = sum(comb(n + k, k) * (n + k + 1) * c(n + k + 1) * W**n for n in range(nmax + 1))
    n1 = nmax + 1
    ratio = F(n1 + k + 1, n1 + 1) * C274 * W
    if ratio >= 1:
        return None
    first = comb(n1 + k, k) * F(1, 2) * C274**(n1 + k + 1) * W**n1
    return s + first / (1 - ratio)


def e_up(x, s0, nmax=60):
    """Upper bound for sup |M beta_00(q) - 1| over |q-1| <= x and all M >= 1/s0."""
    t = F(0)
    for j in range(1, 7):
        b3 = comb(3, j)
        t += x**j * max(abs(F(b3)), abs(b3 - 6 * s0 * comb(5, j - 1)))
    t += sum((n + 1) * c(n + 1) * (s0 * x)**n * (1 + x)**(2 * n + 3) for n in range(2, nmax + 1))
    ratio = C274 * s0 * x * (1 + x)**2
    if ratio >= 1:
        return None
    return t + F(1, 2) * C274 * ratio**(nmax + 1) * (1 + x)**3 / (1 - ratio)


def conditions(M0, sH, R, L, eta, rho2, K=25):
    """The conditions (C1)-(C7) of proof.md for all M >= M0. sH = sqrt(H).
    Returns (list of (name, bool)), dictionary of numbers."""
    s0 = 1 / F(M0)
    H = sH * sH
    out = []
    C1 = s0 * (1 + eta)**3 < 1 and sH < eta <= F(1, 4)
    out.append(("C1", C1))
    if not C1:
        return out, {}
    kap_eta = 1 / (1 - s0 * (1 + eta)**3)
    kap_0 = 1 / (1 - s0)
    kap_H = 1 / (1 - s0 * (1 + sH)**3)
    out.append(("C2", F(3) * (2 - sH) / (2 * (1 + eta)) > 2 and F(3, 2) * (2 - kap_0 * eta - sH) > 2))
    out.append(("C3", eta - sH > sH * sqrt_up(kap_eta - 1)))
    rho = sqrt_up(max(F(2), kap_H)) * sH
    out.append(("C4", rho + L * H < R))
    cH = 1 / (1 - sH)**3
    Wst = (s0 * (sH + rho) + sH * sqrt_up(s0 * cH)) * (2 + sH + rho)**2 / 8
    out.append(("C5", Wst < F(1, 10) and sH + rho < F(1, 4) and (3 * sH + rho) / (2 - sH - rho) < F(1, 2)
                and s0 * 4 * sH * (2 + 3 * sH)**2 / 8 < F(4, 27)))
    P = 2 + 3 * R
    W0 = 3 * R * P * P * s0 / 8
    W2 = (3 * R + rho2) * P * P * s0 / 8
    eR, er = e_up(R, s0), e_up(rho, s0)
    ph2 = phi_k_up(0, W2) if W2 < F(4, 27) else None
    ok6 = eR is not None and eR < 1 and ph2 is not None and rho2 * L > 1
    Lam = None
    if ok6:
        Lam = F(0)
        for k in range(1, K + 1):
            Lam += f_up(k) * P**3 / 8 * (s0 * P * P / 8)**k * phi_k_up(k, W0) / L**k
        z = 1 / (rho2 * L)               # tail: f(k) <= e k, Cauchy bound at radius rho2
        a = K + 1
        tail = z**a * (a + z / (1 - z)) / (1 - z)      # = sum_{k >= a} k z^k
        Lam += E_UP * P**3 / 8 * ph2 * tail
        ok6 = Lam <= 1 - eR
    out.append(("C6", ok6))
    x = L * H / (R - rho) if rho < R else F(2)
    out.append(("C7", ok6 and x < 1 and x / (1 - x) / (1 - eR) < 1 / (1 + er)))
    num = dict(kappa_H=kap_H, rho=rho, W=Wst, e_R=eR, e_rho=er, Lambda=Lam, x=x)
    return out, num


# ------------------------------------------------------------------ Claim 1
def claim1():
    M, r, q, u, H, x, y, a, h, q2, th, p, v = sp.symbols("M r q u H x y a h q2 theta p v")
    k = M / r**3
    A = k - 1
    qs = (k * r - 1) / A
    kap = k / A
    z = lambda ex: sp.simplify(sp.together(ex)) == 0
    checks = []
    B = H - kap * (r - 1)**2
    tau = H - u - (q - 1)**2
    checks.append(("square", z(B - (u + k * (q - r)**2) - (tau - A * (q - qs)**2))))
    checks.append(("vertex", z(qs - 1 - kap * (r - 1))))
    # d/dr of sqrt(A)(q* - q) = (k/sqrt A) ( 3(q*+q)/(2r) - 2 ), multiplied by sqrt(A)
    lhs = sp.diff(A, r) / 2 * (qs - q) + A * sp.diff(qs, r)
    checks.append(("monotone", z(lhs - k * (3 * (qs + q) / (2 * r) - 2))))
    # theta zeta = -(x^2+y^2) in the coordinates x = a(q*-q), y = -i a(q'-q*)
    theta = A * (q + q2 - 2 * qs)
    checks.append(("phase", z(theta * (q2 - q) - (A * (q2 - qs)**2 - A * (q - qs)**2))))
    cubic = (p - 2 + th) * r**3 + 2 * M * r - M * p
    checks.append(("cubic", z(cubic.subs(th, A * p - 2 * (k * r - 1)))))
    w = (p - 2 + th) * p**2 / (8 * M)
    checks.append(("scaled cubic", z(cubic.subs(r, p * v / 2) - M * p * (v + w * v**3 - 1))))
    # orbit arc: u = h sin^2, q = r + r a cos, h = M a^2 / r
    cs = sp.symbols("cs")
    checks.append(("orbit", z(M * a**2 / r * (1 - cs**2) - (M * a**2 / r - k * (r * a * cs)**2))))
    # series of V up to order 12
    W = sp.symbols("W")
    N = 12
    V = sum((-1)**n * sp.Rational(c(n).numerator, c(n).denominator) * W**n for n in range(N + 1))
    rem = sp.Poly(sp.expand(V + W * V**3 - 1), W)
    checks.append(("V series", all(rem.coeff_monomial(W**i) == 0 for i in range(N + 1))))
    # negative control: a wrong vertex curve must fail
    bad = z((H - kap * (r - 1)**2 / 2) - (u + k * (q - r)**2) - (tau - A * (q - qs)**2))
    for n, o in checks:
        print("   identity %-13s %s" % (n, o))
    print("   control: wrong vertex curve accepted:", bad)
    claim(1, all(o for _, o in checks) and not bad,
          "exact identities of the reduction to parabolas and of the change of variables")


# ------------------------------------------------------------------ Claim 2
MAIN = dict(M0=F(2), sH=F(1, 50), R=F(1, 20), L=F(18), eta=F(1, 10), rho2=F(1, 4))
OTHER = [dict(M0=F(3, 2), sH=F(1, 80), R=F(1, 25), L=F(20), eta=F(1, 20), rho2=F(1, 5)),
         dict(M0=F(11, 10), sH=F(1, 200), R=F(1, 40), L=F(20), eta=F(1, 50), rho2=F(1, 5))]


def up(x, d=6):
    return "%.*f" % (d, -((-x * 10**d).__floor__()) / 10**d)


def claim2():
    res, num = conditions(**MAIN)
    ok = all(o for _, o in res)
    print("   M0=2, H=1/2500, R=1/20, L=18:", " ".join("%s=%s" % t for t in res))
    print("   upper bounds:", ", ".join("%s<=%s" % (k, up(v)) for k, v in num.items()))
    printed = (num["kappa_H"] <= F("2.1305") and num["rho"] <= F("0.0292") and num["W"] <= F("0.0205")
               and num["e_R"] <= F("0.2220") and num["e_rho"] <= F("0.1100") and num["Lambda"] <= F("0.7281")
               and num["x"] <= F("0.3462"))
    print("   printed bounds of proof.md hold:", printed)
    ok2 = True
    for o in OTHER:
        r2, _ = conditions(**o)
        g = all(b for _, b in r2)
        ok2 &= g
        print("   M0=%s, H=(%s)^2, R=%s, L=%s: %s" % (o["M0"], o["sH"], o["R"], o["L"], " ".join("%s=%s" % t for t in r2)))
    bad = dict(MAIN)
    bad["sH"] = F(1, 25)
    rb, _ = conditions(**bad)
    ctrl = all(b for _, b in rb)
    print("   control: H=1/625 accepted:", ctrl)
    claim(2, ok and printed and ok2 and not ctrl,
          "conditions (C1)-(C7) hold in rational arithmetic, for all M>=2 with H=1/2500 (also M>=3/2 and M>=11/10)")
    return num


# ------------------------------------------------------------------ series tools
def g_series(M, W, sign=-1):
    """pi*g_m(1+d) = sum_i G[m][i] d^i for i + 2m <= W, from the recursion of Lemma 4."""
    s = 1 / F(M)

    def mul3(a, b):
        o = {}
        for (i, j, k), v in a.items():
            for (i2, j2, k2), w in b.items():
                if i + i2 + j + j2 + k + k2 <= W:
                    key = (i + i2, j + j2, k + k2)
                    o[key] = o.get(key, 0) + v * w
        return o
    p = {(0, 0, 0): F(2), (1, 0, 0): F(2), (0, 1, 0): F(1)}
    p2 = mul3(p, p)
    p3 = mul3(p2, p)
    w = {k: v * s / 8 for k, v in mul3({(1, 0, 0): F(2), (0, 1, 0): F(1), (0, 0, 1): F(1)}, p2).items()}
    pw = {(0, 0, 0): F(1)}
    ph = {}
    for n in range(W + 1):
        for k, v in pw.items():
            ph[k] = ph.get(k, 0) + v * (n + 1) * c(n + 1) * (-1)**n
        pw = mul3(pw, w)
    beta = {k: v * s / 8 for k, v in mul3(p3, ph).items()}
    b0 = [beta.get((i, 0, 0), F(0)) for i in range(W + 1)]
    G = []
    for n in range(W // 2 + 1):
        D = W - 2 * n
        rhs = [F(0)] * (D + 1)
        if n == 0:
            rhs[0] = F(1)
        for k in range(1, n + 1):
            gm = G[n - k]
            for l in range(k + 1):
                fac = -F(sign)**k * factorial(k)
                for a in range(D + 1):
                    bb = beta.get((a, k - l, k), 0)
                    if bb:
                        for b in range(D - a + 1):
                            if b + l < len(gm):
                                rhs[a + b] += fac * bb * gm[b + l] * comb(b + l, l)
        g = []
        for i in range(D + 1):
            g.append((rhs[i] - sum(b0[j] * g[i - j] for j in range(1, i + 1))) / b0[0])
        G.append(g)
    return G


def beta_half(i, j):
    """Beta(i+1/2, j+1), rational."""
    v = F(1)
    for t in range(j + 1):
        v *= F(t if t else 1) / (F(2 * i + 1, 2) + t)
    return v


def gam_half(n):
    """Gamma(n+1/2)/sqrt(pi)."""
    return F(factorial(2 * n), 4**n * factorial(n))


def smul(a, b, D):
    o = [F(0)] * (D + 1)
    for i, x in enumerate(a[:D + 1]):
        if x:
            for j, y in enumerate(b[:D + 1 - i]):
                o[i + j] += x * y
    return o


def sinv(a, D):
    o = [1 / a[0]]
    for i in range(1, D + 1):
        o.append(-sum(a[j] * o[i - j] for j in range(1, i + 1) if j < len(a)) / a[0])
    return o


def ssqrt(a, a0, D):
    o = [F(a0)]
    for i in range(1, D + 1):
        o.append((a[i] - sum(o[j] * o[i - j] for j in range(1, i))) / (2 * o[0]))
    return o


def N_series(M, rootA, W, sign=-1):
    """pi*N(1+d,t) = sum_n t^(n+1/2) sum_i C[n][i] d^i, from N = S g. rootA = sqrt(M-1)."""
    G = g_series(M, W, sign)
    kk = [F(M) * (-1)**i * comb(i + 2, 2) for i in range(W + 2)]
    A = kk[:]
    A[0] -= 1
    iA = sinv(A, W + 1)
    iS = sinv(ssqrt(A, rootA, W + 1), W + 1)
    kap = smul(kk, iA, W)
    qd = [F(0)] + kap[:W]                 # q*(r) - 1 = kappa(r)(r-1)
    qp = [[F(1)] + [F(0)] * W]
    for _ in range(W):
        qp.append(smul(qp[-1], qd, W))
    C = [[F(0)] * (W - 2 * n + 1) for n in range(W // 2 + 1)]
    for m, gm in enumerate(G):
        iAp = iS[:]
        for i in range((W - 2 * m) // 2 + 1):
            n = m + i
            D = W - 2 * n
            ser = [F(0)] * (D + 1)
            for b in range(D + 1):
                co = gm[b + 2 * i] * comb(b + 2 * i, 2 * i)
                for d in range(D + 1):
                    ser[d] += co * qp[b][d]
            ser = smul(ser, iAp, D)
            fac = F((-1)**i, factorial(m)) * beta_half(i, m)
            for d in range(D + 1):
                C[n][d] += fac * ser[d]
            iAp = smul(iAp, iA, W)
    return G, C


def T_check(M, rootA, W, C):
    """Coefficients of T N - tau, computed directly from T in the variable x (Claim 3).
    Only the definition of T is used, not the kernel beta."""
    kk = [F(M) * (-1)**i * comb(i + 2, 2) for i in range(W + 2)]
    A = kk[:]
    A[0] -= 1
    sA = ssqrt(A, rootA, W + 1)
    iS = sinv(sA, W + 1)
    kS = smul(kk, iS, W + 1)              # x = kS(rho) rho - sA(rho) d,  rho = r-1, d = q-1

    def mul2(a, b, D):
        o = {}
        for (i, j), v in a.items():
            for (i2, j2), w in b.items():
                if i + i2 + j + j2 <= D:
                    o[i + i2, j + j2] = o.get((i + i2, j + j2), 0) + v * w
        return o
    D = W + 1
    rho = {}
    for _ in range(D):
        new = {(0, 1): F(1)}
        pw = {(0, 0): F(1)}
        for n in range(D + 1):
            for (i, j), v in pw.items():
                if i + j + 1 <= D:
                    new[i + 1, j] = new.get((i + 1, j), 0) + sA[n] * v
            pw = mul2(pw, rho, D)
            if n >= 1:
                for key, v in pw.items():
                    new[key] = new.get(key, 0) - kS[n] * v
        rho = {k: v / kS[0] for k, v in new.items() if v}
    pows = [{(0, 0): F(1)}]
    for _ in range(W + 1):
        pows.append(mul2(pows[-1], rho, D))
    err = 0
    count = 0
    tot = {}
    for n, cn in enumerate(C):
        for i, v in enumerate(cn):        # int rho^i J (tau-x^2)^(n+1/2) dx, J rho^i = d/dx rho^(i+1)/(i+1)
            for (a, j), w in pows[i + 1].items():
                if j % 2 == 1:
                    l = (j - 1) // 2
                    if a + 2 * l + 2 * n <= W:
                        # Beta(l+1/2, n+3/2) = pi * gam_half(l) gam_half(n+1) / (n+l+1)!
                        b = gam_half(l) * gam_half(n + 1) / factorial(n + l + 1)
                        key = (a, n + l)
                        tot[key] = tot.get(key, 0) + v * w * F(j, i + 1) * b
    for a in range(W + 1):
        for n in range((W - a) // 2 + 1):
            want = 1 if (a, n) == (0, 0) else 0
            count += 1
            if tot.get((a, n), 0) != want:
                err += 1
    return err, count


def claim3():
    ok = True
    for M, ra in ((F(2), 1), (F(5), 2), (F(10), 3), (F(5, 4), F(1, 2))):
        G, C = N_series(M, ra, 10)
        err, cnt = T_check(M, F(ra), 10, C)
        print("   M=%s: %d of %d coefficients of T(Sg)-tau are nonzero" % (M, err, cnt))
        ok &= err == 0
    G, C = N_series(F(2), 1, 10, sign=1)
    err, cnt = T_check(F(2), F(1), 10, C)
    print("   control: wrong sign in the recursion gives %d nonzero coefficients" % err)
    # coefficient bound of Lemma 4 at q=1, for the computed terms
    G, _ = N_series(F(2), 1, 16)
    s0, R, L = F(1, 2), MAIN["R"], MAIN["L"]
    Gc = 2 / (1 - e_up(R, s0))
    bd = all(abs(G[m][0]) <= Gc * factorial(m) * (L / R)**m for m in range(len(G)))
    print("   Lemma 4 bound holds for the computed g_m(1), m<=%d: %s" % (len(G) - 1, bd))
    claim(3, ok and err > 0 and bd,
          "exact series: N=Sg solves the matching equation through weight 10, for M=2, 5, 10, 5/4")


# ------------------------------------------------------------------ Claim 4
def law(M, rootA, sH, W=14, nw=64, nz=16):
    """Quadrature nodes (r, a, weight) of the scaled law of mass M (r near 1), from N = S g."""
    H = sH**2
    _, C = N_series(F(M), F(rootA), W)
    M = float(M)
    om = -np.pi / 2 + np.pi * (np.arange(nw) + 0.5) / nw
    y = np.sin(om) * sH                    # sqrt(kappa)(r-1) = y, B = H cos^2
    d = y.copy()
    fun = lambda d: d / np.sqrt(1 - (1 + d)**3 / M)
    dfun = lambda d: (1 - (1 + d)**3 / M)**-0.5 + d * 1.5 * (1 + d)**2 / M * (1 - (1 + d)**3 / M)**-1.5
    for _ in range(60):
        d = d - (fun(d) - y) / dfun(d)
    drdw = np.cos(om) * sH / dfun(d) * np.pi / nw
    B = H * np.cos(om)**2
    z, wz = np.polynomial.legendre.leggauss(nz)
    z = (z + 1) / 2
    wz = wz / 2
    r = (1 + d)[:, None] * np.ones(nz)
    t = B[:, None] * z**2
    dt = 2 * B[:, None] * z * wz
    poly = np.zeros_like(t)
    for n in range(len(C) - 1, -1, -1):
        cn = np.zeros_like(d)
        for v in reversed(C[n]):
            cn = cn * d + float(v)
        poly = poly * t + cn[:, None]
    dens = 2 / H**2 * np.sqrt(t) * poly / np.pi / np.sqrt(M / r**3)
    h = B[:, None] - t
    a = np.sqrt(h * r / M)
    return r.ravel(), a.ravel(), (dens * dt * drdw[:, None]).ravel(), poly.min() / np.pi


def law1(sH, nz=40):
    H = sH**2
    z, wz = np.polynomial.legendre.leggauss(nz)
    h = H * (z + 1) / 2
    return np.ones(nz), np.sqrt(h), wz * H / 2 * 2 / H**2 * (H - h)


def moments(m, r, a, w, sH, imax=8, jmax=5, nphi=64):
    """E[((Q-1)/sqrt H)^i (V^2/H)^j] from the definition of the map (r0 = 1)."""
    ph = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    X = ((r - 1)[:, None] + (r * a)[:, None] * np.cos(ph)) / sH
    Y = (np.sqrt(m / r) * a)[:, None]**2 * np.sin(ph)**2 / sH**2
    return np.array([[np.sum(w * np.mean(X**i * Y**j, axis=1)) for j in range(jmax + 1)] for i in range(imax + 1)])


def claim4():
    sH = 0.02
    ref = moments(1.0, *law1(sH), sH)
    ok = True
    for M, ra in ((2, 1), (5, 2), (10, 3), (101, 10)):
        r, a, w, pmin = law(M, ra, sH)
        gap = np.abs(moments(float(M), r, a, w, sH) - ref).max()
        print("   M=%d: total mass-1 = %.1e, largest gap of 54 scaled moments %.1e, min N/sqrt(t) on nodes %.3f"
              % (M, w.sum() - 1, gap, pmin))
        ok &= gap < 1e-11 and pmin > 0
    r, a, w, _ = law(2, 1, sH)
    bad = np.abs(moments(2.02, r, a, w, sH) - ref).max()
    print("   control: the mass-2 orbit law used with mass 2.02 gives gap %.1e" % bad)
    claim(4, ok and bad > 1e-4,
          "floating-point test in (r,a,phi): 54 scaled mixed moments agree within 1e-11 for M=2, 5, 10, 101")


# ------------------------------------------------------------------ Claim 5
def claim5():
    H, r0, sH = F(1, 2500), F(7, 5), F(1, 50)
    rlo, rhi = r0 * (1 - sH), r0 * (1 + sH)
    a1sq, aMsq = H, H * (1 + sH) / 2
    # E V^2 = E[h]/2 / r0 with E h = H/3, and E[Q V^2] = H/6
    h = sp.symbols("h")
    HH = sp.Rational(1, 2500)
    Eh = sp.integrate(2 / HH**2 * (HH - h) * h, (h, 0, HH))
    EV2 = F(int(Eh.p), int(Eh.q)) / 2 / r0
    EW = F(int(Eh.p), int(Eh.q)) / 2
    print("   radii in [%s, %s], a^2 <= %s (mass 1), a^2 <= %s (mass M>=2)" % (rlo, rhi, a1sq, aMsq))
    print("   E V^2 = %s, E Q V^2 = %s" % (EV2, EW))
    ok = 1 <= rlo and rhi <= 2 and max(a1sq, aMsq) <= F(1, 4) and EV2 == F(1, 21000) and EW == F(1, 15000) and EW < F(3, 40)
    claim(5, ok, "all orbits lie in [1,2]x(0,1/2], E V^2 = 1/21000 > 0 and E QV^2 = 1/15000 < 3/40 (exact)")


if __name__ == "__main__":
    claim1()
    claim2()
    claim3()
    claim4()
    claim5()
    good = len(results) == 5 and all(results.values())
    print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
    sys.exit(0 if good else 1)
E
cd out; time python3 -I verify.py
````

### TOOL RESULT  2026-12-29T18:36:13

````
Exit code 1
Tue Dec 29 18:36:09 UTC 2026
Schuture, 2026-12-29T17:46:03Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread. <sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub> 

1 comment(s) on #14025
   identity square        True
   identity vertex        True
   identity monotone      True
   identity phase         True
   identity cubic         True
   identity scaled cubic  True
   identity orbit         True
   identity V series      True
   control: wrong vertex curve accepted: False
CLAIM 1: PASS  exact identities of the reduction to parabolas and of the change of variables
   M0=2, H=1/2500, R=1/20, L=18: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
   upper bounds: kappa_H<=2.130398, rho<=0.029192, W<=0.020562, e_R<=0.221913, e_rho<=0.108906, Lambda<=0.727317, x<=0.346017
   printed bounds of proof.md hold: False
   M0=3/2, H=(1/80)^2, R=1/25, L=20: C1=True C2=True C3=True C4=True C5=True C6=False C7=False
   M0=11/10, H=(1/200)^2, R=1/40, L=20: C1=True C2=True C3=False C4=True C5=True C6=False C7=False
   control: H=1/625 accepted: False
CLAIM 2: FAIL  conditions (C1)-(C7) hold in rational arithmetic, for all M>=2 with H=1/2500 (also M>=3/2 and M>=11/10)
   M=2: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=5: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=10: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=5/4: 0 of 36 coefficients of T(Sg)-tau are nonzero
   control: wrong sign in the recursion gives 25 nonzero coefficients
   Lemma 4 bound holds for the computed g_m(1), m<=8: True
CLAIM 3: PASS  exact series: N=Sg solves the matching equation through weight 10, for M=2, 5, 10, 5/4
   M=2: total mass-1 = 0.0e+00, largest gap of 54 scaled moments 6.7e-16, min N/sqrt(t) on nodes 1.223
   M=5: total mass-1 = -2.2e-16, largest gap of 54 scaled moments 6.7e-16, min N/sqrt(t) on nodes 1.583
   M=10: total mass-1 = 0.0e+00, largest gap of 54 scaled moments 8.9e-16, min N/sqrt(t) on nodes 2.084
   M=101: total mass-1 = -2.2e-16, largest gap of 54 scaled moments 6.1e-16, min N/sqrt(t) on nodes 6.248
   control: the mass-2 orbit law used with mass 2.02 gives gap 1.7e-03
CLAIM 4: PASS  floating-point test in (r,a,phi): 54 scaled mixed moments agree within 1e-11 for M=2, 5, 10, 101
   radii in [343/250, 357/250], a^2 <= 1/2500 (mass 1), a^2 <= 51/250000 (mass M>=2)
   E V^2 = 1/21000, E Q V^2 = 1/15000
CLAIM 5: PASS  all orbits lie in [1,2]x(0,1/2], E V^2 = 1/21000 > 0 and E QV^2 = 1/15000 < 3/40 (exact)
SOME CLAIM FAILED

real	0m2.708s
user	0m2.586s
sys	0m0.120s
````

### TOOL CALL Bash  2026-12-29T18:36:21

````
command:
cd /WORK/PC-9014025; date -u
cat > scratch/s.py <<'E'
import sys; sys.path.insert(0,'out')
import verify as v
from fractions import Fraction as F
for M0,etas in ((F(3,2),(F(1,20),F(1,12))),(F(11,10),(F(1,50),F(1,60)))):
  best=None
  for Ri in (15,20,25,30,40,50,60):
    for L in (15,20,25,30,40,60):
      for sh in (60,80,100,150,200,300,400,600,800):
        for eta in etas:
          if best and sh>=best[0]: break
          r,_=v.conditions(M0,F(1,sh),F(1,Ri),F(L),eta,F(1,8))
          if all(b for _,b in r): best=(sh,Ri,L,eta); break
  print(M0,best,flush=True)
E
python3 scratch/s.py
````

### TOOL CALL WebSearch  2026-12-29T18:36:22

````
query:
velocity-delay map circular Keplerian orbits black hole mass exact degeneracy identical transfer function different masses inclination distribution non-uniqueness proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:36:23

````
query:
superposition of parabolas different curvature equal densities generalized Abel Radon transform analytic inversion Volterra "abstract Cauchy-Kovalevskaya" integral geometry family of parabolas

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T18:36:24

````
query:
doctoral thesis reverberation mapping velocity-delay map black hole mass non-uniqueness inclination distribution same map two masses github.io OR zenodo 2026

mode:
standard
````

### TOOL RESULT  2026-12-29T18:36:42

````
Tue Dec 29 18:36:21 UTC 2026
3/2 (80, 20, 40, Fraction(1, 20))
11/10 (400, 25, 60, Fraction(1, 50))
````

### TOOL RESULT  2026-12-29T18:36:46

````
Web search results for query: "doctoral thesis reverberation mapping velocity-delay map black hole mass non-uniqueness inclination distribution same map two masses github.io OR zenodo 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2512.24433v1"},{"title":"skip to main content","url":"https://par.nsf.gov/biblio/10644401"},{"title":"TLDR: Time Lag/Delay Reconstructor","url":"https://arxiv.org/pdf/2106.08456"},{"title":"dur.ac.uk","url":"https://dro.dur.ac.uk/33412"},{"title":"doi.org","url":"https://www.doi.org/10.1086/420755"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2106.08456"},{"title":"skip to main content","url":"https://par.nsf.gov/biblio/10498569"},{"title":"Reverberation Mapping of Active Galactic Nuclei","url":"https://arxiv.org/pdf/astro-ph/0407538"},{"title":"The Structure of the Broad Line Region in AGN: I. Reconstructed Velocity-Delay Maps","url":"https://arxiv.org/pdf/1210.2397"},{"title":"Diverse Broad Line Region Kinematic Signatures From Reverberation Mapping","url":"https://arxiv.org/pdf/0908.0327"}]

I ran one search and did not find the doctoral thesis you described. Nothing in the results came from a github.io or Zenodo page, and none addressed a velocity-delay map that fits two different black hole masses.

The results did cover related work on velocity-delay maps:

- **Horne et al. (2021), STORM IX:** The line-center delay τ =(R/c)(1-sin i) ≈ 5 days gives the inclination i ≈ 45°. This is the inclination-dependence relation that underlies the mass degeneracy you asked about.
- **Long et al. (arXiv 2512.24433):** Presents a convolutional neural network for recovering velocity-delay maps from velocity-resolved reverberation data.
- **Anderson et al. (TLDR, arXiv 2106.08456):** Describes an algorithm for reconstructing velocity-delay maps in a Maximum A Posteriori framework.
- **Horne et al. (2004) review:** Notes that even the best reverberation data obtained to date have not been up to the task of yielding a high-fidelity velocity-delay map.

To find the thesis, I would try searching for the author's name with "dissertation" or "PhD thesis," or check the ADS or Zenodo directly.


````

### TOOL RESULT  2026-12-29T18:36:48

````
Web search results for query: "superposition of parabolas different curvature equal densities generalized Abel Radon transform analytic inversion Volterra "abstract Cauchy-Kovalevskaya" integral geometry family of parabolas"

Links: [{"title":"Generalized Abel equations and applications to translation invariant Radon transforms","url":"https://ar5iv.arxiv.org/html/2306.08180"},{"title":"Generalized Abel equations and applications to translation invariant Radon transforms","url":"https://ar5iv.labs.arxiv.org/html/2306.08180"},{"title":"Abel transform","url":"https://Www.Wikipedia.org/wiki/Abel_transform"},{"title":"The Radon Transform over Cones with Vertices on the Sphere and Orthogonal Axes","url":"https://arxiv.org/pdf/1606.03486"},{"title":"proceedings.spiedigitallibrary.org","url":"https://proceedings.spiedigitallibrary.org/conference-proceedings-of-spie/413/0000/Inversion-Of-The-Generalized-Radon-Transform/10.1117/12.935833.full"},{"title":"Inversion of seismic-type Radon transforms on the plane","url":"https://arxiv.org/pdf/1910.02645"},{"title":"Characterization and inversion theorems for a generalized Radon transform","url":"https://arxiv.org/pdf/1403.7931"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1910.09081?context=cs"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1910.06505v4"},{"title":"Generalized Abel equations and applications to translation invariant Radon transforms","url":"https://arxiv.org/pdf/2306.08180"}]

The search didn't turn up a paper matching the full description. It found no mention of superposing parabolas with different curvatures at equal densities, and nothing on an abstract Cauchy-Kovalevskaya approach. What it did find is adjacent work.

- **Generalized Abel equations for Radon transforms:** A 2023 arXiv paper on generalized Abel equations, a class of Volterra equations, uses them to invert translation-invariant Radon transforms. It proves injectivity and gives a Neumann-series inversion method for ellipsoid and hyperboloid transforms. After Fourier decomposition, the authors reduce these Radon transforms to a set of generalized Abel operators. (arXiv:2306.08180)
- **Conical Radon transform:** A separate arXiv paper (1606.03486) derives a decomposition of a conical Radon transform into one-dimensional operators, using spherical harmonics. It also proves uniqueness for the resulting generalized Abel equations, which gives invertibility.
- **Parabolic Radon transform:** In seismology, Hampton introduced the parabolic Radon transform in 1986 as an alternative to hyperbolic transforms. A later arXiv paper (1910.02645) gives inversion formulas for generalized parabolic and hyperbolic transforms. It reduces them to the X-ray transform through change of variables, under vanishing conditions on the function.
- **Generalized Radon transform:** Beylkin's 1983 SPIE paper shows that inverting a generalized Radon transform (integrals over hypersurfaces) can be reduced to solving a Fredholm integral equation. It also treats the hyperbolic Radon transform as an example.

For the specific superposition-of-parabolas setup, try searching for "parabolic Radon transform inversion" or "Volterra equation Radon transform family of curves" directly. Those are the terms the closest sources use.


````

### TOOL RESULT  2026-12-29T18:36:49

````
Web search results for query: "velocity-delay map circular Keplerian orbits black hole mass exact degeneracy identical transfer function different masses inclination distribution non-uniqueness proof"

Links: [{"title":"Do Reverberation Mapping Analyses Provide an Accurate Picture of the Broad Line Region?","url":"https://arxiv.org/pdf/1906.11272"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2305.01431"},{"title":"Supermassive Black Holes in Galactic Nuclei: Past, Present and Future Research","url":"https://arxiv.org/pdf/astro-ph/0411247"},{"title":"The Lick AGN Monitoring Project: Broad-Line Region Radii and Black Hole Masses from Reverberation Mapping of Hbeta","url":"https://arxiv.org/pdf/0908.0003"},{"title":"Cosmology using Strong Gravitational Lensing","url":"https://arxiv.org/pdf/2405.03397"},{"title":"Non-Axisymmetric Pillar Structures due to Embedded Stars in AGN Accretion Discs","url":"https://arxiv.org/pdf/2610.31751"},{"title":"Next Contents Previous","url":"https://ned.ipac.caltech.edu/level5/March10/Peterson/Peterson2.html"},{"title":"Estimating Black Hole Masses in Hundreds of Quasars","url":"https://arxiv.org/pdf/1412.6531"},{"title":"Reverberation Mapping of Active Galactic Nuclei","url":"https://arxiv.org/pdf/astro-ph/0407538"},{"title":"An Alternative Approach To Measuring Reverberation Lags in Active Galactic Nuclei","url":"https://arxiv.org/pdf/1008.0641"}]

The search didn't turn up a paper that proves the specific non-uniqueness claim, but it did surface the relevant setup.

- **Mass and inclination appear only as a combination.** One source gives the inclined circular Keplerian relations and reports that the constrained quantity is the black hole mass times sin²i, roughly 5×10⁷ solar masses in its case (For an inclined circular Keplerian orbit, with τ = (R/c)(1+sin i cosθ) and V = V_Kep sin i sinθ, the implied black hole mass is M_BH sin²i ∼ 5×10⁷ M⊙.). This points to a mass–inclination degeneracy, not a mass-only one.
- **Mass alone changes the map.** From the standard relations in another source, the velocity scale goes as the square root of the mass over radius, while the delay scales with radius (Inner orbits have a larger velocity range (V ∝ r^-1/2) and shorter range of time delay (τmax = 2r/c)). My own reading of these relations, not stated in the sources, is that changing M at fixed inclination does not leave the velocity-delay map unchanged. Rescaling M is only compensated by changing r or sin i, and I did not find a source that proves this.
- **Background.** The velocity-delay map is the BLR responsivity mapped into line-of-sight velocity/time-delay space, and the shape of the Keplerian map is documented, for example, as a "taper" in the velocity-delay map with increasing time delay.

For a rigorous non-uniqueness proof, I'd look at the reverberation-mapping literature on mass–inclination degeneracy, or derive it directly from the two sets of relations above.


````

### TOOL CALL Bash  2026-12-29T18:36:58

````
command:
cd /WORK/PC-9014025/out; date -u
python3 -I - verify.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
s=s.replace('F("0.0205")','F("0.0206")')
s=s.replace('sH=F(1, 80), R=F(1, 25), L=F(20), eta=F(1, 20), rho2=F(1, 5)','sH=F(1, 80), R=F(1, 20), L=F(40), eta=F(1, 20), rho2=F(1, 8)')
s=s.replace('sH=F(1, 200), R=F(1, 40), L=F(20), eta=F(1, 50), rho2=F(1, 5)','sH=F(1, 400), R=F(1, 25), L=F(60), eta=F(1, 50), rho2=F(1, 8)')
open(p,'w').write(s)
E
(time python3 -I verify.py) > /tmp/pc_v.log 2>&1; grep -n "CLAIM\|M0\|printed\|real\|upper" /tmp/pc_v.log
````

### TOOL RESULT  2026-12-29T18:37:01

````
Tue Dec 29 18:36:58 UTC 2026
10:CLAIM 1: PASS  exact identities of the reduction to parabolas and of the change of variables
11:   M0=2, H=1/2500, R=1/20, L=18: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
12:   upper bounds: kappa_H<=2.130398, rho<=0.029192, W<=0.020562, e_R<=0.221913, e_rho<=0.108906, Lambda<=0.727317, x<=0.346017
13:   printed bounds of proof.md hold: True
14:   M0=3/2, H=(1/80)^2, R=1/20, L=40: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
15:   M0=11/10, H=(1/400)^2, R=1/25, L=60: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
17:CLAIM 2: PASS  conditions (C1)-(C7) hold in rational arithmetic, for all M>=2 with H=1/2500 (also M>=3/2 and M>=11/10)
24:CLAIM 3: PASS  exact series: N=Sg solves the matching equation through weight 10, for M=2, 5, 10, 5/4
30:CLAIM 4: PASS  floating-point test in (r,a,phi): 54 scaled mixed moments agree within 1e-11 for M=2, 5, 10, 101
33:CLAIM 5: PASS  all orbits lie in [1,2]x(0,1/2], E V^2 = 1/21000 > 0 and E QV^2 = 1/15000 < 3/40 (exact)
34:ALL CLAIMS PASS
36:real	0m2.725s
````

### TOOL CALL Bash  2026-12-29T18:37:01

````
command:
cd /WORK/PC-9014025; T=/TOOLS
(timeout 60 python3 -I $T/list_issues.py PC-9014025 | tail -3) &
(timeout 60 python3 -I $T/list_citing.py astro-ph/0407538 --grep degenera,unique,ambigu 2>&1 | tail -8 | cut -c1-200) &
(timeout 60 python3 -I $T/list_citing.py 1910.02645 --grep parabol,Abel,famil 2>&1 | tail -8 | cut -c1-200) &
(timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/kepler-echo-mass/commits | grep -E '"sha"|"date"|"message"' | head -8) &
(timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=%22velocity-delay%22+mass&size=5&sort=mostrecent" | grep -o '"title": *"[^"]*"' | head -6) &
(timeout 60 python3 -I $T/read_paper.py 2306.08180 --grep Volterra | head -6 | cut -c1-200) &
wait
````

### TOOL CALL WebSearch  2026-12-29T18:37:02

````
query:
formal analytic pseudodifferential symbols factorial growth elliptic inverse Boutet de Monvel Kree; transform integrating over family of curves analytic inversion near caustic

mode:
standard
````

### TOOL RESULT  2026-12-29T18:38:00

````
31: In this paper, we present novel injectivity results and inversion methods for a class of generalized Abel operators, which have important applications in URT, and to Radon transforms which are 
   33: In [ 16 ] , the authors consider a circular Radon transform, $R$, which has applications in Thermoacoustic Tomography (TAT) and Photo Acoustic Tomography (PAT). Using classical Volterra integra
   35: In [ 4 ] , the authors apply general theory on weakly singular Volterra equations to invert a class of rotation invariant Radon transforms in $n$-dimensions. They authors consider generalized A
   47: The remainder of this paper is organized as follows. In section 2 , we state some preliminary results which will be used in our theorems. In section 3 , we review weakly singular Volterra equat
   52: In this section, we state some preliminary results that will be used in our theorems. First, we state a classical result on the solution of Volterra equations of the second kind.
   56: Set $j=0$ or $j=1$. Let $f\in L^{2}([a,b])$, where $-\infty<a<b<\infty$, and let $K\in L^{2}(T_{j})$, where $T_{j}=\{(p,\omega)\in\mathbb{R}^{2}:a\leq p\leq b,a+j(p-a)\leq\omega\leq p+j(b-p)\}$
0 issue(s) name PC-9014025
[1]   Done                    ( timeout 60 python3 -I $T/list_issues.py PC-9014025 | tail -3 )
[6]+  Done                    ( timeout 60 python3 -I $T/read_paper.py 2306.08180 --grep Volterra | head -6 | cut -c1-200 )
[{"sha":"1535ab89a99054ad7917923ec6e2e5bb6a673f67","node_id":"C_kwDOWmsd4NoAKDE1MzVhYjg5YTk5MDU0YWQ3OTE3OTIzZWM2ZTJlNWJiNmE2NzNmNjc","commit":{"author":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T17:25:09Z"},"committer":{"name":"DelicateNorman","email":"[email redacted]","date":"2026-12-29T17:25:09Z"},"message":"Research note and checks for kepler-echo-mass","tree":{"sha":"f0f9b1135d126473741ed5bf41c91f8eed53e377","url":"https://api.github.com/repos/DelicateNorman/kepler-echo-mass/git/trees/f0f9b1135d126473741ed5bf41c91f8eed53e377"},"url":"https://api.github.com/repos/DelicateNorman/kepler-echo-mass/git/commits/1535ab89a99054ad7917923ec6e2e5bb6a673f67","comment_count":0,"verification":{"verified":false,"reason":"unsigned","signature":null,"payload":null,"verified_at":null}},"url":"https://api.github.com/repos/DelicateNorman/kepler-echo-mass/commits/1535ab89a99054ad7917923ec6e2e5bb6a673f67","html_url":"https://github.com/DelicateNorman/kepler-echo-mass/commit/1535ab89a99054ad7917923ec6e2e5bb6a673f67","comments_url":"https://api.github.com/repos/DelicateNorman/kepler-echo-mass/commits/1535ab89a99054ad7917923ec6e2e5bb6a673f67/comments","author":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/DelicateNorman/following{/other_user}","gists_url":"https://api.github.com/users/DelicateNorman/gists{/gist_id}","starred_url":"https://api.github.com/users/DelicateNorman/starred{/owner}{/repo}","subscriptions_url":"https://api.github.com/users/DelicateNorman/subscriptions","organizations_url":"https://api.github.com/users/DelicateNorman/orgs","repos_url":"https://api.github.com/users/DelicateNorman/repos","events_url":"https://api.github.com/users/DelicateNorman/events{/privacy}","received_events_url":"https://api.github.com/users/DelicateNorman/received_events","type":"User","user_view_type":"public","site_admin":false},"committer":{"login":"DelicateNorman","id":176324334,"node_id":"U_kgDOCoJ-7g","avatar_url":"https://avatars.githubusercontent.com/u/176324334?v=4","gravatar_id":"","url":"https://api.github.com/users/DelicateNorman","html_url":"https://github.com/DelicateNorman","followers_url":"https://api.github.com/users/DelicateNorman/followers","following_url":"https://api.github.com/users/Delicate
[... 2305 more characters cut ...]
````

### TOOL RESULT  2026-12-29T18:38:06

````
Web search results for query: "formal analytic pseudodifferential symbols factorial growth elliptic inverse Boutet de Monvel Kree; transform integrating over family of curves analytic inversion near caustic"

Links: [{"title":"aif.centre-mersenne.org","url":"https://aif.centre-mersenne.org/item/10.5802/aif.258.pdf"},{"title":"aif.centre-mersenne.org","url":"https://aif.centre-mersenne.org/item/10.5802/aif.429.pdf"},{"title":"Two minicourses on analytic microlocal analysis","url":"https://arxiv.org/pdf/1508.00649"},{"title":"www.numdam.org","url":"https://www.numdam.org/item/10.5802/aif.429.pdf"},{"title":"License: CC BY-NC-SA 4.0","url":"https://arxiv.org/html/2603.07693v1"},{"title":"Non-selfadjoint perturbations of selfadjoint operators in 2 dimensions IIIa. One branching point","url":"https://arxiv.org/pdf/math/0506244"},{"title":"link.springer.com","url":"https://link.springer.com/chapter/10.1007/978-3-319-27909-1_5"},{"title":"Foundation of Symbol Theory for Analytic Pseudodifferential Operators. I","url":"https://arxiv.org/pdf/1308.4325"},{"title":"Opérateurs pseudo-différentiels analytiques et opérateurs d'ordre infini","url":"https://www.numdam.org/articles/10.5802/aif.429/"},{"title":"Traces and Quasi-traces on the Boutet de Monvel Algebra","url":"https://arxiv.org/pdf/math/0311001"}]

The search turned up good sources on the first half of your query, but nothing on the second half (integral transforms over families of curves and analytic inversion near caustics).

**Boutet de Monvel–Krée foundations.** Their 1967 paper treats pseudodifferential operators in Gevrey classes, and it includes an analytic case with more precise results. It also shows that compositions, adjoints, and parametrices of elliptic operators keep the same symbol properties, with an application to elliptic equations with Gevrey coefficients (the composed of two such operators, their adjoints, and their parametrix (when they are elliptic) have the same properties. An easy application to elliptic equations with coefficients in a Gevrey class is made.). Boutet de Monvel's 1972 follow-up extends that analytic theory to operators of infinite order (it completes and generalizes the analytic part of the 1967 work. Its theory includes operators of infinite order.).

**Factorial growth.** In the analytic setting, the classical definition requires holomorphic coefficients $a_k$ with bounds of the form $C^{k+1}k^k$ on compact sets, which is the factorial growth you asked about. One source describes this as the formal asymptotic expansion in powers of $h$ (Krée-style notation). A more recent arXiv paper (2026) builds parametrices for elliptic Gevrey operators by putting norms on formal Gevrey symbols, and contrasts this with the analytic case, where the symbol class satisfies factorial bounds, and the parametrix construction yields much stronger control.

**Not covered.** None of the results address transforms integrating over families of curves or analytic inversion near caustics. For that half, a search on Radon-type or Penrose-type transforms with caustics, or on FBI/Gevrey microlocal methods near caustics, would be a better starting point.


````

### TOOL CALL Bash  2026-12-29T18:38:44

````
command:
cd /WORK/PC-9014025; date -u
cat > scratch/attack.py <<'E'
# independent attack: random M, points; no series shared with verify except for constants under test
import sys, random
sys.path.insert(0,'out')
import verify as v
from fractions import Fraction as F
from mpmath import mp, mpf, mpc, sqrt, polyroots, quad, pi, e, factorial, nsum, inf, binomial
mp.dps=50
random.seed(5)
assert mpf(v.E_UP.numerator)/v.E_UP.denominator>e
fr=lambda x:mpf(x.numerator)/x.denominator
for W in (F(1,20),F(1,10),F(1,8)):
    for k in (0,1,3,10):
        ex=nsum(lambda n:binomial(n+k,k)*(n+k+1)*binomial(3*(n+k+1),n+k+1)/(2*(n+k+1)+1)*fr(W)**n,[0,inf],method='d') if W<F(1,9) else None
        if ex: assert 0<=fr(v.phi_k_up(k,W))/ex-1<mpf(10)**-6,(W,k)
mp.dps=25
H=mpf(1)/2500; sH=mpf(1)/50; R=mpf(1)/20
def root(p,th,M): # root of cubic nearest p/2
    rs=polyroots([p-2+th,0,2*M,-M*p],maxsteps=200,extraprec=200) if p-2+th!=0 else [p/2]
    return min(rs,key=lambda z:abs(z-p/2))
def beta(q,z,th,M):
    p=2*q+z; r=root(p,th,M); return 2*r**4/(M*(3*p-4*r))
mx=dict(e=0,rho=0,W=0,er=0); mono=9
for _ in range(1500):
    M=mpf(2) if random.random()<.4 else 2*mpf(10)**random.uniform(0,3)
    d=R*mp.expjpi(random.uniform(0,2)); mx['e']=max(mx['e'],abs(M*beta(1+d,0,0,M)-1))
    d=mpf('.0292')*mp.expjpi(random.uniform(0,2)); mx['er']=max(mx['er'],abs(M*beta(1+d,0,0,M)-1))
    r=1+mpf(random.uniform(-.1,.1)); q=1+sH*mpf(random.uniform(-1,1)); A=M/r**3-1; qs=(M/r**2-1)/A
    mono=min(mono,1.5/r*(qs+q)-2)
    r=1+sH*mpf(random.uniform(-1,1)); A=M/r**3-1; kap=(M/r**3)/A; B=H-kap*(r-1)**2
    if B>0:
        qs=1+kap*(r-1); mx['rho']=max(mx['rho'],abs(qs-1+1j*sqrt(B/A)))
        tau=(H-(q-1)**2)*random.random(); 
        X=sqrt(tau)*mp.expjpi(random.uniform(0,2))
        a=sqrt(A)+(1-sqrt(A))*random.random()
        z=X/a; th=-a*mp.conj(X); p=2*q+z; mx['W']=max(mx['W'],abs((p-2+th)*p*p/(8*M))); mx['rho']=max(mx['rho'],abs(q+z-1))
print({k:mp.nstr(x,6) for k,x in mx.items()},'min monotone',mp.nstr(mono,5))
# contour lemma pointwise, with arbitrary analytic g (not the solution)
mp.dps=15
g=lambda q,t: mp.exp(3*q)*(1+40*t)+q*q*mp.cos(5*(q-1)+30*t)
for M in (mpf(2),mpf(7),mpf(60)):
    q=mpf('1.011'); tau=mpf('0.0002')
    Af=lambda r:M/r**3-1; qsf=lambda r:(M/r**2-1)/Af(r); xf=lambda r:sqrt(Af(r))*(qsf(r)-q)
    lo=mp.findroot(lambda r:xf(r)+sqrt(tau),1.0); hi=mp.findroot(lambda r:xf(r)-sqrt(tau),1.0)
    def S(r,t):
        if t<=0: return mpf(0)
        A=Af(r); st=sqrt(t)
        return quad(lambda w:mp.re(g(qsf(r)+1j*st*mp.sin(w)/sqrt(A),t*mp.cos(w)**2))*st*mp.cos(w),[-pi/2,pi/2],maxdegree=4)/sqrt(A)
    c,m=(lo+hi)/2,(hi-lo)/2
    L=quad(lambda w:S(c+m*mp.sin(w),tau-xf(c+m*mp.sin(w))**2)*m*mp.cos(w),[-pi/2,pi/2],maxdegree=4)
    n=24
    P=quad(lambda s:mp.re(sum(beta(q,sqrt(s)*mp.expjpi(2*mpf(j)/n),-sqrt(s)*mp.expjpi(-2*mpf(j)/n),M)*g(q+sqrt(s)*mp.expjpi(2*mpf(j)/n),tau-s) for j in range(n))/n)*pi,[0,tau],maxdegree=3)
    print('M',M,'TSg',mp.nstr(L,13),'P g',mp.nstr(P,13),'rel',mp.nstr(L/P-1,3))
E
(time timeout 110 python3 scratch/attack.py) 2>&1 | grep -v "^$\|user\|sys" &
(timeout 60 python3 -I /TOOLS/read_paper.py 1508.00649 --grep "elliptic" | head -8 | cut -c1-260) &
(timeout 60 python3 -I /TOOLS/read_paper.py 1508.00649 | head -5 | cut -c1-300) &
(grep -n -i "gap\|independent\|unresolved" dl/repo/proof.md | head -14 | cut -c1-260) &
wait
````

### TOOL RESULT  2026-12-29T18:38:45

````
Tue Dec 29 18:38:44 UTC 2026
3:Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST). Equal contributions.
23:1. For known mass the full map determines the joint orbit law. With unknown mass, a positive gap from face-on in both models suffices for uniqueness, even using only the distribution of $W=QV^2$ to recover mass.
24:2. Without the gap, the distribution of $W$ alone allows an exact factor-two ambiguity. Also, any finite collection of joint polynomial moments admits a factor-two match with smooth orbit densities supported away from face-on.
81:## 3. Recovering an unknown mass with an inclination gap
106:### An independent special case
108:If $r$ and $a$ are independent, a gap is unnecessary provided the width is positive. For $B_{\rm top}=\sup\operatorname{supp}W$, conditioning on $W>B_{\rm top}-\epsilon$ forces $(a,z)$ toward $(a_*,t(a_*))$ as $\epsilon\downarrow0$ by compactness and the u
226:Fix an integer $N\ge1$. Choose independent grids of $N+1$ distinct $r$ and $b$ values in $(1,2)$. For either mass put $a^2=r b\epsilon/m$ with $\epsilon>0$ small. All inclinations are positive and allowed. For $0\le j,k\le N$ the scaled moments are
276:## 7. What is unresolved
278:For known mass, Abel inversion recovers all radius moments as measures over the upper endpoint of the product. With unknown mass the resulting candidate moments must belong to a **common positive law** over radius and inclination. Inverting only the unweig
Traceback (most recent call last):
  File "/WORK/PC-9014025/scratch/attack.py", line 14, in <module>
    if ex: assert 0<=fr(v.phi_k_up(k,W))/ex-1<mpf(10)**-6,(W,k)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: (Fraction(1, 10), 10)
real	0m0.481s
[1]   Done                    ( time timeout 110 python3 scratch/attack.py ) 2>&1 | grep -v "^$\|user\|sys"
[4]+  Done                    ( grep -n -i "gap\|independent\|unresolved" dl/repo/proof.md | head -14 | cut -c1-260 )
 1034: acquires some improved properties, such as the invertibility, ellipticity, normality, etc. We refer to the works [ 3 ] , [ 5 ] , [ 6 ] ,
 1037: limiting Carleman weights for second order elliptic differential operators, see [ 12 ] .
 1398: Let $p$ be an elliptic classical analytic symbol ($p_{0}\neq 0$) on a neighborhood of
 1938: Let $a(x,y;h)$ be an elliptic classical analytic symbol defined near
 2064: where $b$ is an elliptic classical analytic symbol of order 0, defined
 2078: where $c$ is an elliptic classical analytic symbol of order $0$,
 2081: $c$ by $\widetilde{c}(x,\theta;h)$, independent of $y$ and still elliptic
 2234: ### 2.7 Egorov’s theorem and elliptic regularity.
cache file: /PAPERS/1508.00649.txt (3043 lines)
# Two minicourses on analytic microlocal analysis

arXiv:1508.00649 (fetched 2026-12-29)

[2]-  Done                    ( timeout 60 python3 -I /TOOLS/read_paper.py 1508.00649 --grep "elliptic" | head -8 | cut -c1-260 )
[3]+  Done                    ( timeout 60 python3 -I /TOOLS/read_paper.py 1508.00649 | head -5 | cut -c1-300 )
````

### TOOL CALL Bash  2026-12-29T18:38:52

````
command:
cd /WORK/PC-9014025
python3 -I - scratch/attack.py <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
a=s.index("for W in (F(1,20)"); b=s.index("mp.dps=25\nH=")
s=s[:a]+'''for W in (F(1,50),F(1,20),F(1,10),F(1,8)):
    for k in (0,1,3,10,25):
        T=sum(binomial(n+k,k)*(n+k+1)*binomial(3*(n+k+1),n+k+1)/(2*(n+k+1)+1)*fr(W)**n for n in range(1500))
        u=v.phi_k_up(k,W)
        rel=None if u is None else fr(u)/T-1
        print('phi bound W',W,'k',k,'rel excess',None if rel is None else mp.nstr(rel,3))
        assert rel is None or rel>=0
'''+s[b:]
open(p,'w').write(s)
E
(time timeout 110 python3 scratch/attack.py) 2>&1 | grep -v "^$\|user\|sys"; sed -n 1390,1412p /PAPERS/1508.00649.txt
````

### TOOL RESULT  2026-12-29T18:38:53

````
phi bound W 1/50 k 0 rel excess 0.0
phi bound W 1/50 k 1 rel excess -1.34e-51
Traceback (most recent call last):
  File "/WORK/PC-9014025/scratch/attack.py", line 17, in <module>
    assert rel is None or rel>=0
           ^^^^^^^^^^^^^^^^^^^^^
AssertionError
real	0m0.560s
is a classical analytic symbol then there exists $\rho>0$ such that $\|p\|_{\rho}<\infty$
and similarly for $q$ corresponding to $B$. Since $p\#q$ corresponds
to $A\circ B$, we obtain $\|p\#q\|_{\rho}\leq\|p\|_{\rho}\|q\|_{\rho}$
and we conclude that $p\#q$ is a classical analytic symbol in $\Omega_{t_{0}}$. Next we give a semi-classical formulation of a fundamental
result of L. Boutet de Monvel, P. Krée [ 3 ] :

###### Theorem 2.2.3

Let $p$ be an elliptic classical analytic symbol ($p_{0}\neq 0$) on a neighborhood of
$\overline{\Omega}_{t_{0}}$ and let $q$ be the classical symbol given by
$p\#q=1$. Then $q$ is a classical analytic symbol in $\Omega_{t_{0}}$.

Proof:
Let $q_{0}=1/p_{0}$, so that $q_{0}$ is a classical analytic symbol. Then $p\#q_{0}=1-r$
where $r$ is a classical analytic symbol of order $-1$ in the sense that its asymptotic
expansion starts with a term in $h$. Consequently $\|r\|_{\rho}<1/2$ if $\rho>0$ is small enough. We have

$q=q_{0}\#(1+r+r\#r+...),$

so that

$\|q\|_{\rho}\leq\|q_{0}\|_{\rho}(1+\|r\|_{\rho}+\|r\|_{\rho}^{2}+...)\leq 2\|q_{0}\|_{\rho}<\infty.$
````

### TOOL CALL Bash  2026-12-29T18:38:57

````
command:
cd /WORK/PC-9014025
sed -i 's/rel is None or rel>=0/rel is None or rel>=-mpf(10)**-45/' scratch/attack.py
(time timeout 110 python3 scratch/attack.py) 2>&1 | grep -v "^$\|user\|sys"
````

### TOOL RESULT  2026-12-29T18:39:10

````
phi bound W 1/50 k 0 rel excess 0.0
phi bound W 1/50 k 1 rel excess -1.34e-51
phi bound W 1/50 k 3 rel excess -1.34e-51
phi bound W 1/50 k 10 rel excess 2.67e-51
phi bound W 1/50 k 25 rel excess 1.4e-47
phi bound W 1/20 k 0 rel excess 2.08e-38
phi bound W 1/20 k 1 rel excess 1.34e-36
phi bound W 1/20 k 3 rel excess 8.97e-34
phi bound W 1/20 k 10 rel excess 5.6e-27
phi bound W 1/20 k 25 rel excess 3.89e-18
phi bound W 1/10 k 0 rel excess 5.74e-14
phi bound W 1/10 k 1 rel excess 2.01e-12
phi bound W 1/10 k 3 rel excess 3.59e-10
phi bound W 1/10 k 10 rel excess 1.9e-5
phi bound W 1/10 k 25 rel excess 0.569
phi bound W 1/8 k 0 rel excess 4.89e-6
phi bound W 1/8 k 1 rel excess 9.32e-5
phi bound W 1/8 k 3 rel excess 0.00448
phi bound W 1/8 k 10 rel excess 2.79
phi bound W 1/8 k 25 rel excess None
{'e': '0.157361', 'rho': '0.0288741', 'W': '0.0104036', 'er': '0.0900196'} min monotone 0.84356
M 2.0 TSg 0.006868411517727 P g 0.006868411517727 rel 0.0
M 7.0 TSg 0.00200891717729 P g 0.00200891717729 rel 0.0
M 60.0 TSg 0.000236326657287 P g 0.000236326657287 rel 0.0
real	0m13.106s
````

### TOOL CALL Bash  2026-12-29T18:40:52

````
command:
cd /WORK/PC-9014025/out; mkdir -p src
cat > proof.md <<'E'
# One velocity-delay map for mass 1 and for every mass M >= 2

## 0. Statement

An orbit law is a Borel probability law of $(r,a)$ on $[1,2]\times[0,1/2]$. The phase $\phi$ is uniform on $[0,2\pi)$ and independent. The map of mass $m$ is the joint law of
$$Q=r(1+a\cos\phi),\qquad V=\sqrt{m/r}\;a\sin\phi .$$

**Theorem 1.** Put $r_0=7/5$ and $H=1/2500$. Let $\mu_1$ be the law of $(r_0,\sqrt h)$, where $h$ has density $2(H-h)/H^2$ on $(0,H)$. For every real $M\ge2$ there is a law $\mu_M$ on $[1,2]\times(0,1/2]$ such that the map of mass $M$ under $\mu_M$ is identical to the map of mass 1 under $\mu_1$. This common map has $E V^2=1/21000$ and $E[QV^2]=1/15000$.

The case $M=2$ answers the question: yes, $m=1$ and $m=2$ can give identical joint laws with $E V^2>0$.

**Theorem 2.** For every $M_0>1$ there is $H>0$ such that the same statement holds for all $M\ge M_0$, with this $H$ in $\mu_1$ (and $EV^2=H/(6r_0)$). Consequently any two different masses $m_1<m_2$ can give identical maps with $EV^2>0$.

The last sentence follows from the first because $V$ is proportional to $\sqrt m$. Dividing $V$ by $\sqrt{m_1}$ turns the masses $m_1,m_2$ into $1,m_2/m_1$ and does not change the orbit laws.

What rests on what. Sections 1 to 7 are the proof. The program verify.py checks the algebraic identities exactly (Claim 1) and the numerical conditions (C1) to (C7) in rational arithmetic (Claim 2). Claims 3 and 4 are extra tests and are not used in the proof.

**Notation.** $M\ge M_0>1$, $s=1/M\in(0,s_0]$, $s_0=1/M_0$. For real $r$ near 1 put
$$k(r)=\frac M{r^3},\quad A(r)=k(r)-1,\quad \kappa(r)=\frac{k(r)}{A(r)}=\frac1{1-sr^3},\quad q_*(r)=\frac{rk(r)-1}{A(r)}=1+\kappa(r)(r-1),\quad B(r)=H-\kappa(r)(r-1)^2 .$$
Note $1/A=\kappa-1$, and $\kappa>1$ wherever $A>0$. The function $\kappa$ increases in $r$ and in $s$.

## 1. Orbits are parabolas

Scale lengths by $r_0$. Write $r=r_0\hat r$, $Q=r_0\hat Q$, $V=\hat V/\sqrt{r_0}$. Then $\hat Q=\hat r(1+a\cos\phi)$ and $\hat V=\sqrt{m/\hat r}\,a\sin\phi$. So two maps agree if and only if the scaled maps agree. From here on all quantities are scaled and the hats are dropped. Radii are now near 1.

**Lemma 1.** Let $k_m(r)=m/r^3$. Let the scaled orbit law have the property that $a>0$ and that $(r,h)$ with $h=ma^2/r$ has density $w(r,h)$ in $dr\,dh$. Put $n=w\sqrt{k_m}$ and $u=V^2$. Then $(Q,u)$ has density
$$\frac1{\pi\sqrt u}\int n\big(r,\,u+k_m(r)(q-r)^2\big)\,dr\qquad(q\in\mathbb R,\ u>0),$$
and $(Q,V)$ is determined by this density. If instead $r=1$ almost surely, $m=1$, and $h$ has density $w(h)$, the density is $w(u+(q-1)^2)/(\pi\sqrt u)$.

*Proof.* We have $u=h\sin^2\phi$ and $k_m(q-r)^2=(m/r^3)r^2a^2\cos^2\phi=h\cos^2\phi$. Hence $u=h-k_m(q-r)^2$. The variable $q=r+ra\cos\phi$ has density $1/(\pi\sqrt{r^2a^2-(q-r)^2})$, and $r^2a^2=h/k_m$, so this equals $\sqrt{k_m}/(\pi\sqrt u)$. For a test function $f\ge0$ the expectation of $f(Q,u)$ is the integral of $w(r,h)\sqrt{k_m}\,f(q,h-k_m(q-r)^2)/(\pi\sqrt{h-k_m(q-r)^2})$ over $r,h,q$ with positive root argument. At fixed $(q,r)$ substitute $h=u+k_m(q-r)^2$. This gives the formula. The replacement $\phi\to-\phi$ keeps $Q$ and changes the sign of $V$, so given $(Q,u)$ the two signs of $V=\pm\sqrt u$ have probability $1/2$ each. Also $u>0$ almost surely. So the law of $(Q,u)$ determines that of $(Q,V)$. The case of one radius is the same computation without the integral over $r$. $\square$

For $\mu_1$ we have $w(h)=2(H-h)/H^2$ on $(0,H)$. So its map has density $\frac{2}{H^2}\,\frac{\tau_+}{\pi\sqrt u}$ with
$$\tau=\tau(q,u)=H-u-(q-1)^2 .$$

**Lemma 2.** If $A(r)\neq0$, then for all $q,u$
$$B(r)-u-k(r)(q-r)^2=\tau(q,u)-A(r)\,(q-q_*(r))^2 .$$

*Proof.* Expand: $k(q-r)^2-(q-1)^2=Aq^2-2q(kr-1)+kr^2-1=A(q-q_*)^2+kr^2-1-(kr-1)^2/A$. Further $(kr^2-1)(k-1)-(kr-1)^2=-k(r-1)^2$. So $k(q-r)^2-(q-1)^2=A(q-q_*)^2-\kappa(r-1)^2$. Insert this in the left side. $\square$

**Reduction.** Let $I$ be an open set of radii near 1 on which $B>0$. We look for a function $N(r,t)>0$, defined for $r\in I$, $0<t<B(r)$, such that for all real $q$ and all $u>0$
$$\int_{\{r\in I:\ t(r)>0\}}N(r,t(r))\,dr=\tau_+,\qquad t(r)=\tau-A(r)(q-q_*(r))^2. \tag{1}$$
Given such $N$, put $n_M(r,h)=\frac2{H^2}N(r,B(r)-h)$ for $r\in I$, $0<h<B(r)$, and zero otherwise. Put $w_M=n_M/\sqrt{k}$ and $a^2=hr/M$. In Lemma 1 the argument is $h=u+k(q-r)^2$, which is positive because $u>0$. By Lemma 2, $B(r)-h=t(r)$. So (1) says that the density of Lemma 1 for $(M,w_M)$ equals that of $\mu_1$. Both are nonnegative and have the same total mass, so $w_M$ is a probability density. Only (1) and the positivity of $N$ remain.

## 2. The conditions

Let $R,L,\eta>0$ and let $\sqrt H$ be small. Put
$$\kappa_x=\frac1{1-s_0(1+x)^3},\quad \rho=\sqrt{\max(2,\kappa_{\sqrt H})\,H},\quad c_H=(1-\sqrt H)^{-3},\quad J=[1-\eta,1+\eta],\quad f(k)=k!\,e^k/k^k,\ f(0)=1 .$$
Let $c_n=\binom{3n}n/(2n+1)$ and $\varphi(W)=\sum_{n\ge0}(n+1)c_{n+1}W^n$. Since $\binom{3n}n\le(27/4)^n$, this series converges for $|W|<4/27$. Put
$$F(z,\vartheta)=\frac{P^3}8\,\varphi\Big(\frac{s_0(2R+z+\vartheta)P^2}8\Big),\ P=2+2R+z,\qquad \Lambda=\sum_{k\ge1}f(k)L^{-k}\,[\vartheta^k]F(R,\vartheta),$$
$$e(x)=\sum_{j=1}^{6}x^j\max\Big(\tbinom3j,\ \big|\tbinom3j-6s_0\tbinom5{j-1}\big|\Big)+\sum_{n\ge2}(n+1)c_{n+1}(s_0x)^n(1+x)^{2n+3}.$$

- (C1) $s_0(1+\eta)^3<1$ and $\sqrt H<\eta\le1/4$.
- (C2) $\frac{3(2-\sqrt H)}{2(1+\eta)}>2$ and $\frac32(2-\kappa_0\eta-\sqrt H)>2$.
- (C3) $\eta-\sqrt H>\sqrt{H(\kappa_\eta-1)}$.
- (C4) $\rho+LH<R$.
- (C5) $\big[s_0(\sqrt H+\rho)+\sqrt{H s_0c_H}\big]\frac{(2+\sqrt H+\rho)^2}8<\frac1{10}$, $\ \sqrt H+\rho<\frac14$, $\ \frac{3\sqrt H+\rho}{2-\sqrt H-\rho}<\frac12$, $\ s_0\cdot4\sqrt H\,\frac{(2+3\sqrt H)^2}8<\frac4{27}$.
- (C6) $\frac{3Rs_0(2+3R)^2}8<\frac4{27}$, $e(R)<1$ and $\Lambda\le1-e(R)$.
- (C7) With $x=LH/(R-\rho)$: $x<1$ and $\frac{x}{1-x}\cdot\frac1{1-e(R)}<\frac1{1+e(\rho)}$.

**Lemma 3.** (a) For $M_0=2$ the conditions hold with $H=1/2500$, $R=1/20$, $L=18$, $\eta=1/10$. (b) For every $M_0>1$ they hold for suitable $\eta,R,L$ and all sufficiently small $H>0$.

*Proof.* (a) This is a finite computation in rational numbers, done by verify.py (Claim 2). Upper bounds are used for $\kappa_{\sqrt H}$, $\rho$, $e(R)$, $e(\rho)$ and $\Lambda$, and each of them enters the conditions in the direction where an upper bound is needed. The bounds found are $\kappa_{\sqrt H}\le2.1305$, $\rho\le0.0292$, $e(R)\le0.2220$, $e(\rho)\le0.1100$, $\Lambda\le0.7281$, $x\le0.3462$. The first quantity in (C5) is at most $0.0206$. The infinite sums are bounded as follows.

- Coefficients. $(j+1)c_{j+1}\le\frac12(27/4)^{j+1}$ because $(j+1)/(2j+3)\le1/2$.
- $\varphi^{(k)}(W)/k!=\sum_n\binom{n+k}k(n+k+1)c_{n+k+1}W^n$. After the terms $n\le80$ the rest is at most the sum of $\binom{n+k}k\frac12(27/4)^{n+k+1}W^n$. The ratio of consecutive terms is $\frac{n+k+1}{n+1}\cdot\frac{27W}4$ and decreases in $n$. So the rest is at most its first term divided by one minus its first ratio.
- The sum in $e(x)$ after $n=60$ is at most a geometric series with ratio $\frac{27}4s_0x(1+x)^2$.
- $\Lambda$ after $k=25$. All coefficients of $F$ are nonnegative, so $[\vartheta^k]F(R,\vartheta)\le F(R,\rho_2)\rho_2^{-k}$ with $\rho_2=1/4$. Also $f(k)\le ek$. Indeed $f(k)/\sqrt k$ decreases, since $\ln$ of the ratio of consecutive terms is $1-(k+\frac12)\ln(1+\frac1k)<0$, and it equals $e$ at $k=1$. The rest is at most $eF(R,\rho_2)\sum_{k\ge26}kz^k$ with $z=1/(\rho_2L)$, and $\sum_{k\ge a}kz^k=\frac{z^a}{1-z}\big(a+\frac z{1-z}\big)$.
- $e$ is replaced by $2.7182818285>e$.

(b) Choose $\eta$ with $s_0(1+\eta)^3<1$, $\eta\le1/4$, $\kappa_0\eta<2/3$. Then (C1), (C2) and (C3) hold for small $H$, because at $H=0$ they read $\eta>0$, $3/(1+\eta)>2$, $\frac32(2-\kappa_0\eta)>2$ and $\eta>0$. As $R\to0$ we have $e(R)\to0$. Choose $R$ with $e(R)<1/2$ and with the first inequality of (C6). The power series $F(R,\vartheta)$ in $\vartheta$ has a positive radius of convergence and $f(k)\le ek$, so $\Lambda\to0$ as $L\to\infty$. Choose $L$ with $\Lambda\le1/2$. With $\eta,R,L$ fixed let $H\to0$. Then $\kappa_{\sqrt H}\to\kappa_0$, $\rho\to0$, $x\to0$, and (C4), (C5), (C7) hold. $\square$

From now on the conditions are assumed, and $M\ge M_0$ is arbitrary.

**Lemma 4 (geometry).** Let $|q-1|<\sqrt H$. Put $x_q(r)=\sqrt{A(r)}\,(q_*(r)-q)$.

(a) $A>0$ on $J$. The function $x_q$ is strictly increasing on $J$, with nonzero derivative, and $x_q(1-\eta)<-\sqrt H$, $x_q(1+\eta)>\sqrt H$.

(b) Let $I=\{r\in J:B(r)>0\}$. Then $|r-1|<\sqrt H$ on $I$, so $I$ lies inside $J$.

(c) If $r\in I$ and $y$ is real with $y^2\le B(r)$, then $q'=q_*(r)+iy/\sqrt{A(r)}$ satisfies $|q'-1|\le\rho$.

(d) If $0<\tau$, $(q-1)^2+\tau<H$, $|\zeta|\le\sqrt\tau/\min(1,\sqrt{A(r)})$ and $r\in I$, then $|q-1|+|\zeta|<\rho$.

*Proof.* (a) $A>0$ follows from (C1). From $A'=-3k/r$ and $(rk)'=-2k$ one gets
$$x_q'(r)=\frac{k}{\sqrt A}\Big(\frac{3(q_*(r)+q)}{2r}-2\Big).$$
For $r\ge1$ we have $q_*\ge1$ and $q>1-\sqrt H$, and the bracket is positive by the first part of (C2). For $r\le1$ we have $\kappa(r)\le\kappa_0$, so $q_*\ge1-\kappa_0\eta$ and $1/r\ge1$, and the bracket is positive by the second part of (C2). At $r=1+\eta$ we have $q_*-q>\kappa\eta-\sqrt H\ge\eta-\sqrt H$ and $\sqrt A\ge(\kappa_\eta-1)^{-1/2}$. So $x_q>\sqrt H$ by (C3). At $r=1-\eta$ in the same way $q-q_*>\eta-\sqrt H$ and $x_q<-\sqrt H$.

(b) $B>0$ gives $(r-1)^2<H/\kappa<H$, and $\sqrt H<\eta$ by (C1).

(c) $|q'-1|^2=\kappa^2(r-1)^2+y^2/A\le\kappa(H-B)+(\kappa-1)B\le\kappa H\le\rho^2$, since $\kappa(r)\le\kappa_{\sqrt H}$ by (b).

(d) By the Cauchy-Schwarz inequality $|q-1|+|\zeta|\le\sqrt{(q-1)^2+\tau}\,\sqrt{1+\max(1,1/A)}<\sqrt H\sqrt{\max(2,\kappa(r))}\le\rho$. $\square$

## 3. The kernel

For complex $q,\zeta,\theta$ put $p=2q+\zeta$. (Below $\zeta=q'-q$ and $p=q+q'$.) Put
$$w=\frac{s(p-2+\theta)p^2}8,\qquad \mathcal V(w)=\sum_{n\ge0}(-1)^nc_nw^n,\qquad \mathcal R(p,\theta)=\frac p2\mathcal V(w),\qquad \beta(q,\zeta,\theta)=-2\,\partial_\theta\mathcal R .$$

**Lemma 5.** (a) For $|w|<4/27$ we have $\mathcal V+w\mathcal V^3=1$. For $|w|<1/10$ the value $\mathcal V(w)$ is the only solution $v$ of $v+wv^3=1$ with $|v-1|\le1/2$.

(b) Let $q,r$ be real with $|q-1|<\sqrt H$, $r\in I$. Let $\zeta$ be complex with $|q-1|+|\zeta|\le\rho$ and $q'=q+\zeta$. Suppose that $\theta=A(r)(q+q'-2q_*(r))$ and $|w|<1/10$. Then $r=\mathcal R(p,\theta)$.

(c) $\beta=\frac{sp^3}8\sum_{n\ge0}(n+1)c_{n+1}(-w)^n$ for $|w|<4/27$. For $|q-1|\le R$ expand $\beta=\sum_{j,k}\beta_{jk}(q)\zeta^j\theta^k$. The $\beta_{jk}$ are holomorphic in $q$ and real for real $q$. They satisfy $M|\beta_{jk}(q)|\le[z^j\vartheta^k]F$, and $|M\beta_{00}(q)-1|\le e(|q-1|)$.

*Proof.* (a) By Lagrange inversion the solution of $v=1-wv^3$ that equals 1 at $w=0$ has coefficients $(-1)^n\frac1n[z^{n-1}](1+z)^{3n}=(-1)^n\frac1n\binom{3n}{n-1}=(-1)^nc_n$ for $n\ge1$. The series converges for $|w|<4/27$, so the equation holds there. Let $|w|<1/10$. Using $c_n\le(27/4)^n/(2n+1)$ for $n\ge3$ and $c_1=1$, $c_2=3$, we get $|\mathcal V-1|\le0.1+0.03+\frac17\cdot\frac{0.675^3}{1-0.675}<0.27$. If $v_1\ne v_2$ both solve the equation with $|v_i-1|\le1/2$, then $1+w(v_1^2+v_1v_2+v_2^2)=0$, so $1\le\frac1{10}\cdot3\cdot\frac94=0.675$, a contradiction.

(b) We have $q_*A=rk-1$. So $\theta=(Mr^{-3}-1)p-2(Mr^{-2}-1)$, that is $(p-2+\theta)r^3+2Mr=Mp$. With $r=pv/2$ this reads $v+wv^3=1$. Further $|p-2|\le|q-1|+|q-1|+|\zeta|\le\sqrt H+\rho$ and $|2r-p|\le2|r-1|+|p-2|\le3\sqrt H+\rho$. By (C5) $|v-1|=|2r-p|/|p|<1/2$. Now use (a).

(c) $\partial_\theta\mathcal R=\frac p2\mathcal V'(w)\frac{sp^2}8$ and $-\mathcal V'(w)=\sum_{n\ge0}(n+1)c_{n+1}(-w)^n$. This gives the formula. With $\delta=q-1$ we have $p=2+2\delta+\zeta$ and $w=s(2\delta+\zeta+\theta)p^2/8$. The coefficients of $M\beta$ as a series in $(\delta,\zeta,\theta)$ are bounded in modulus by those of $\frac{p^3}8\varphi\big(\frac{s_0(2\delta+\zeta+\theta)p^2}8\big)$, which are nonnegative. Set $|\delta|\le R$. This gives the bound by $F$, and with it the convergence for $|q-1|\le R$ and small $\zeta,\theta$, by the first inequality of (C6). At $\zeta=\theta=0$ we have $w=s\delta(1+\delta)^2$ and
$$M\beta_{00}=(1+\delta)^3-6s\delta(1+\delta)^5+\sum_{n\ge2}(n+1)c_{n+1}(-s\delta)^n(1+\delta)^{2n+3}.$$
In the first two terms the coefficient of $\delta^j$, $j\ge1$, is $\binom3j-6s\binom5{j-1}$. It is linear in $s\in[0,s_0]$, so its modulus is at most the maximum of the moduli at the two ends. The other terms are bounded by their moduli. $\square$

## 4. The auxiliary function g

**Lemma 6.** There are functions $g_m(q)$, holomorphic in $|q-1|<R$ and real for real $q$, with
$$\pi\sum_{k+m=n}(-1)^kk!\sum_{l=0}^k\beta_{k-l,k}(q)\,\frac{g_m^{(l)}(q)}{l!}=\delta_{n0}\qquad(n\ge0). \tag{2}$$
With $d=R-|q-1|$ and $G=\frac{M}{\pi(1-e(R))}$ they satisfy
$$|g_n(q)|\le G\,n!\,(L/d)^n . \tag{3}$$

*Proof.* By Lemma 5(c) and $e(R)<1$, $\beta_{00}$ has no zero in $|q-1|\le R$ and $1/|\beta_{00}|\le M/(1-e(R))$. So (2) determines $g_0=1/(\pi\beta_{00})$ and then $g_n$ for $n\ge1$ from $g_0,\dots,g_{n-1}$. Holomorphy and reality are clear, and (3) holds for $n=0$.

Let $n\ge1$ and suppose that (3) holds for all smaller indices. Let $j<n$ and $l\ge0$. Cauchy's estimate on the circle of radius $\lambda d$ around $q$, $0<\lambda<1$, gives
$$\frac{|g_j^{(l)}(q)|}{l!}\le\frac{G\,j!\,L^j}{(1-\lambda)^{j}d^{j}\,(\lambda d)^{l}} .$$
Choose $\lambda=l/(j+l)$ if $j,l\ge1$, let $\lambda\to1$ if $j=0$, and use (3) itself if $l=0$. With $0^0=1$ this gives
$$\frac{|g_j^{(l)}(q)|}{l!}\le G\,j!\,L^j\,\frac{(j+l)^{j+l}}{j^j\,l^l}\,d^{-(j+l)} .$$
Now let $j=n-k$, $1\le k\le n$, $0\le l\le k$. We claim
$$k!\,j!\,\frac{(j+l)^{j+l}}{j^jl^l}\le n!\,f(l) .$$
Indeed the left side is $k!\,j!\cdot\frac{(j+l)!}{j!\,l!}\cdot\frac{f(j)f(l)}{f(j+l)}$. The sequence $f$ is nondecreasing, because $f(1)/f(0)=e$ and $f(i+1)/f(i)=e(1+1/i)^{-i}>1$. So $f(j)/f(j+l)\le1$. Also $k!/l!\le(j+k)!/(j+l)!$, since $(j+i)\ge i$ for each factor $i=l+1,\dots,k$. The product of these bounds is $n!f(l)$.

Since $d\le R$, $d^{-(j+l)}=d^{-n}d^{k-l}\le d^{-n}R^{k-l}$. Also $f(l)\le f(k)$. From (2) for $n$, solved for $\beta_{00}g_n$, and from Lemma 5(c),
$$|g_n(q)|\le\frac{G\,n!\,L^n}{d^n(1-e(R))}\sum_{k=1}^nL^{-k}f(k)\sum_{l=0}^{k}R^{k-l}\,[z^{k-l}\vartheta^k]F .$$
The inner sum is at most $[\vartheta^k]F(R,\vartheta)$. So the double sum is at most $\Lambda\le1-e(R)$ by (C6). $\square$

**Definition of g.** Put $g(q,t)=\sum_{m\ge0}g_m(q)\,t^m/m!$. By (3) it is holomorphic in $D=\{(q,t):|q-1|+L|t|<R\}$, and $\overline{g(\bar q,\bar t)}=g(q,t)$.

**Lemma 7.** If $|q'-1|\le\rho$ and $0\le t\le H$, then $(q',t)\in D$ and $\mathrm{Re}\,g(q',t)>0$.

*Proof.* $(q',t)\in D$ by (C4). By (3), $|g-g_0|\le G\sum_{m\ge1}x^m=Gx/(1-x)$ with $x=LH/(R-\rho)$. By Lemma 5(c), $z=M\beta_{00}(q')$ satisfies $|z-1|\le e(\rho)<1$. The map $z\mapsto1/z$ sends the disc $|z-1|\le e$ to the disc with real diameter $[1/(1+e),1/(1-e)]$. So $\mathrm{Re}\,g_0\ge\frac M{\pi(1+e(\rho))}$. Now use (C7). Here $e(\rho)\le e(R)<1$ since $\rho<R$. $\square$

## 5. The function N and the composition formula

For $r\in I$ and $0\le t\le B(r)$ put
$$N(r,t)=\frac1{\sqrt{A(r)}}\int_{-\sqrt t}^{\sqrt t}g\Big(q_*(r)+\frac{iy}{\sqrt{A(r)}},\ t-y^2\Big)dy .$$
By Lemma 4(c) and Lemma 7 the integrand is defined, and $N$ is continuous. The points $y$ and $-y$ give complex conjugate values, so $N$ is real and equals the integral of the real part. By Lemma 7, $N(r,t)>0$ for $t>0$.

**Lemma 8.** Let $q$ be real, $\tau>0$ and $(q-1)^2+\tau<H$. Then
$$\int_{\{r\in J:\ x_q(r)^2<\tau\}}N\big(r,\tau-x_q(r)^2\big)dr=\iint_{|\zeta|^2<\tau}\beta(q,\zeta,-\bar\zeta)\,g(q+\zeta,\tau-|\zeta|^2)\,dA(\zeta), \tag{4}$$
where $dA$ is the area measure, provided that $B(r)\ge\tau-x_q(r)^2$ and $B(r)>0$ for all $r$ with $x_q(r)^2\le\tau$.

*Proof.* The proviso and Lemma 4(c) make the left side well defined, including at the ends of the interval. By Lemma 4(a) $x=x_q(r)$ maps the domain on the left bijectively and smoothly to $(-\sqrt\tau,\sqrt\tau)$. Let $r(x)$ be the inverse. By Fubini's theorem the left side is
$$\iint_{x^2+y^2<\tau}g\Big(q_*(r)+\frac{iy}{\sqrt A},\ \tau-x^2-y^2\Big)\frac{r'(x)}{\sqrt A}\,dx\,dy,\qquad r=r(x),\ A=A(r(x)).$$
Put $q'=q_*(r)+iy/\sqrt A$, $\zeta=q'-q$ and $\theta=A(q+q'-2q_*(r))$. Since $q_*(r)-q=x/\sqrt A$,
$$\zeta=\frac{x+iy}{\sqrt A},\qquad \theta=-\sqrt A\,(x-iy),\qquad \zeta\theta=-(x^2+y^2). \tag{5}$$
Also $dr\wedge dq'=r'(x)\frac{i}{\sqrt A}\,dx\wedge dy$. Hence the left side of (4) is $\frac1i\int_{\Gamma_0}g(q+\zeta,\tau+\zeta\theta)\,dr\wedge dq'$, where $\Gamma_0$ is the image of the closed disc $\bar D_\tau=\{x^2+y^2\le\tau\}$ under (5), with the orientation $dx\wedge dy$.

*Homotopy.* For $\sigma\in[0,1]$ put $a_\sigma=(1-\sigma)\sqrt{A(r(x))}+\sigma$ and
$$\Gamma_\sigma:\ \zeta=\frac{x+iy}{a_\sigma},\quad \theta=-a_\sigma(x-iy),\quad(x,y)\in\bar D_\tau .$$
Then $\zeta\theta=-(x^2+y^2)$ for all $\sigma$. The number $a_\sigma$ lies between $1$ and $\sqrt{A(r)}$ with $r\in I$. By Lemma 4(d) $|q-1|+|\zeta|<\rho$. So $(q+\zeta,\tau+\zeta\theta)\in D$ by (C4). Next, $|p-2|\le|q-1|+(|q-1|+|\zeta|)\le\sqrt H+\rho$. Also $A(r)<Mc_H$ by Lemma 4(b), so $s|\theta|\le\sqrt H\max(s,\sqrt{sc_H})\le\sqrt{Hs_0c_H}$. By (C5) $|w|<1/10$ on the whole homotopy. So $\mathcal R$ and $\beta$ are holomorphic near its image, and by Lemma 5(b) $r=\mathcal R(2q+\zeta,\theta)$ on $\Gamma_0$. At fixed $q$ this gives $dr\wedge dq'=\partial_\theta\mathcal R\,d\theta\wedge d\zeta=-\frac12\beta\,d\theta\wedge d\zeta$ on $\Gamma_0$.

*Stokes.* The form $\omega=\beta(q,\zeta,\theta)\,g(q+\zeta,\tau+\zeta\theta)\,d\theta\wedge d\zeta$ is a holomorphic 2-form in two complex variables, so it is closed. By Stokes' theorem $\int_{\Gamma_1}\omega-\int_{\Gamma_0}\omega$ is, up to sign, the integral of $\omega$ over the image of $[0,1]\times\partial D_\tau$. This image lies in the set $\zeta\theta=-\tau$, which is a smooth complex curve because $\tau\neq0$. A holomorphic 2-form restricted to a complex curve is zero. So $\int_{\Gamma_0}\omega=\int_{\Gamma_1}\omega$.

*Evaluation.* On $\Gamma_1$ we have $\zeta=x+iy$, $\theta=-\bar\zeta$ and $d\theta\wedge d\zeta=-(dx-i\,dy)\wedge(dx+i\,dy)=-2i\,dx\wedge dy$. The left side of (4) is therefore $\frac1i\cdot(-\frac12)\cdot(-2i)\iint\beta(q,\zeta,-\bar\zeta)\,g(q+\zeta,\tau-|\zeta|^2)\,dA$, and the constant is 1. $\square$

**Lemma 9.** For $q$ and $\tau$ as in Lemma 8 (without the proviso) the right side of (4) equals $\tau$.

*Proof.* Expand $\beta(q,\zeta,-\bar\zeta)=\sum\beta_{jk}(q)\zeta^j(-\bar\zeta)^k$ and $g(q+\zeta,t)=\sum_{m,l}\frac{g_m^{(l)}(q)}{l!}\zeta^l\frac{t^m}{m!}$. The first series converges absolutely and uniformly for $|\zeta|\le\sqrt\tau$. Indeed $|\zeta|,|\theta|,|\delta|\le\sqrt H$, and its majorant is a convergent series by the last part of (C5). For the second, $|q-1|+\sqrt\tau\le\sqrt{2H}\le\rho$ and $\rho+LH<R$. Choose $d''$ with $\sqrt\tau<d''$ and $|q-1|+d''+LH<R$. By (3), $|g_m|\le G\,m!\,(L/(R-|q-1|-d''))^m$ on the circle of radius $d''$ around $q$. Cauchy's estimate bounds the terms by $G(\sqrt\tau/d'')^l\,(LH/(R-|q-1|-d''))^m$, a convergent double geometric series. So we may integrate term by term. In polar coordinates
$$\iint_{|\zeta|^2<\tau}\zeta^{j+l}(-\bar\zeta)^k\frac{(\tau-|\zeta|^2)^m}{m!}dA=\delta_{j+l,k}\,(-1)^k\pi\int_0^\tau\sigma^k\frac{(\tau-\sigma)^m}{m!}d\sigma=\delta_{j+l,k}\,(-1)^k\pi\,k!\,\frac{\tau^{k+m+1}}{(k+m+1)!} .$$
The sum is $\sum_{n\ge0}\frac{\tau^{n+1}}{(n+1)!}$ times the left side of (2), which is $\tau$. $\square$

## 6. End of the proof of Theorems 1 and 2

*Equation (1).* Let $q$ be real, $u>0$, $\tau=H-u-(q-1)^2$ and $t(r)=\tau-A(r)(q-q_*(r))^2=\tau-x_q(r)^2$. If $\tau\le0$, then $t(r)\le0$ for all $r\in I$ and both sides of (1) are zero. Let $\tau>0$. Then $(q-1)^2+\tau=H-u<H$. By Lemma 2, $B(r)=t(r)+u+k(r)(q-r)^2$. So $x_q(r)^2\le\tau$ implies $B(r)\ge t(r)+u>0$. This is the proviso of Lemma 8, and it shows $\{r\in I:t(r)>0\}=\{r\in J:x_q(r)^2<\tau\}$. Lemmas 8 and 9 give (1).

*Positivity.* $N>0$ was shown in Section 5. By the Reduction in Section 1, $w_M$ is a probability density and the two scaled maps are identical.

*Allowed orbits.* On the support of $\mu_M$ we have $|r-1|<\sqrt H$ in scaled units and $0<a^2=hr/M<H(1+\sqrt H)$. For $\mu_1$ we have $r=1$ and $0<a^2=h<H$. For $H=1/2500$ and $r_0=7/5$ the radii in original units lie in $[1.372,1.428]\subset[1,2]$, and $0<a\le1/2$. In Theorem 2 take $H$ small enough that $r_0(1-\sqrt H)\ge1$, $r_0(1+\sqrt H)\le2$ and $H(1+\sqrt H)\le1/4$.

*Width.* For $\mu_1$, $E h=\frac2{H^2}\int_0^H(H-h)h\,dh=H/3$. So $E V^2=\frac1{r_0}E h\,E\sin^2\phi=\frac H{6r_0}$, which is $1/21000$ for $H=1/2500$. Since $E[\cos\phi\sin^2\phi]=0$, $E[QV^2]=r_0E V^2=H/6=1/15000$. $\blacksquare$

## 7. Remarks

1. *The law $\mu_M$ is explicit.* $g$ is given by the recursion (2) with the kernel of Lemma 5, $N$ by an integral of $g$, and $\mu_M$ by the Reduction. The first terms for $M=2$ at $r=1$ are printed by src/example.py.
2. *Consistency with the known uniqueness results.* The proposers' note proves uniqueness of the mass when inclinations have a gap from face-on, and when $r$ and $a$ are independent in each model. Here the inclinations in both models reach down to zero (without an atom at zero), and $r$ and $a$ are dependent under $\mu_M$. The note also proves $E[QV^2]<3/40$ for any coincidence, and here the value is $1/15000$.
3. *The maximum in the question.* The proposers ask whether the largest common value of $E[QV^2]$ for masses 1 and 2 is positive. It is, and it is at least $1/15000$. Its exact value stays open.
4. *Relation to known theory.* Lemma 6 is an elementary, quantitative relative of the theorem that an elliptic classical analytic symbol has an inverse of the same type (Boutet de Monvel and Krée, as stated in Theorem 2.2.3 of Hitrik and Sjöstrand, arXiv:1508.00649). That theorem is not used here.
E
cat > src/example.py <<'E'
"""First coefficients of the mass-2 law. Run from out/: python3 -I src/example.py
N(1+d,t) = (sqrt(t)/pi) sum_n t^n sum_i C[n][i] d^i, with r in units of r0."""
import importlib.util
import os
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("verify", os.path.join(here, "..", "verify.py"))
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)
G, C = v.N_series(2, 1, 8)
print("pi g_m(1):", [str(g[0]) for g in G])
for n, cn in enumerate(C):
    print("n=%d:" % n, [str(x) for x in cn])
E
python3 -I src/example.py | cut -c1-200; python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-180; grep -n ';' *.md verify.py src/*.py | head; date -u; python3 -V; python3 -c "import numpy,sympy;print(numpy.__version__,sympy.__version__)"
````

### TOOL RESULT  2026-12-29T18:40:55

````
pi g_m(1): ['2', '3/2', '-279/32', '6027/64', '-1342071/1024']
n=0: ['4', '12', '78', '318', '2811/2', '11781/2', '98147/4', '403695/4', '13185171/32']
n=1: ['-2', '10', '9', '-63', '-387/4', '987/4', '4597/8']
n=2: ['18/5', '54/5', '-1341/5', '-297/5', '19863/4']
n=3: ['45/7', '-1566/7', '1674/7']
n=4: ['-396/7']
exit 0
   identity square        True
   identity vertex        True
   identity monotone      True
   identity phase         True
   identity cubic         True
   identity scaled cubic  True
   identity orbit         True
   identity V series      True
   control: wrong vertex curve accepted: False
CLAIM 1: PASS  exact identities of the reduction to parabolas and of the change of variables
   M0=2, H=1/2500, R=1/20, L=18: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
   upper bounds: kappa_H<=2.130398, rho<=0.029192, W<=0.020562, e_R<=0.221913, e_rho<=0.108906, Lambda<=0.727317, x<=0.346017
   printed bounds of proof.md hold: True
   M0=3/2, H=(1/80)^2, R=1/20, L=40: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
   M0=11/10, H=(1/400)^2, R=1/25, L=60: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
   control: H=1/625 accepted: False
CLAIM 2: PASS  conditions (C1)-(C7) hold in rational arithmetic, for all M>=2 with H=1/2500 (also M>=3/2 and M>=11/10)
   M=2: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=5: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=10: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=5/4: 0 of 36 coefficients of T(Sg)-tau are nonzero
   control: wrong sign in the recursion gives 25 nonzero coefficients
   Lemma 4 bound holds for the computed g_m(1), m<=8: True
CLAIM 3: PASS  exact series: N=Sg solves the matching equation through weight 10, for M=2, 5, 10, 5/4
   M=2: total mass-1 = 0.0e+00, largest gap of 54 scaled moments 6.7e-16, min N/sqrt(t) on nodes 1.223
   M=5: total mass-1 = -2.2e-16, largest gap of 54 scaled moments 6.7e-16, min N/sqrt(t) on nodes 1.583
   M=10: total mass-1 = 0.0e+00, largest gap of 54 scaled moments 8.9e-16, min N/sqrt(t) on nodes 2.084
   M=101: total mass-1 = -2.2e-16, largest gap of 54 scaled moments 6.1e-16, min N/sqrt(t) on nodes 6.248
   control: the mass-2 orbit law used with mass 2.02 gives gap 1.7e-03
CLAIM 4: PASS  floating-point test in (r,a,phi): 54 scaled mixed moments agree within 1e-11 for M=2, 5, 10, 101
   radii in [343/250, 357/250], a^2 <= 1/2500 (mass 1), a^2 <= 51/250000 (mass M>=2)
   E V^2 = 1/21000, E Q V^2 = 1/15000
CLAIM 5: PASS  all orbits lie in [1,2]x(0,1/2], E V^2 = 1/21000 > 0 and E QV^2 = 1/15000 < 3/40 (exact)
ALL CLAIMS PASS
proof.md:6:$$Q=r(1+a\cos\phi),\qquad V=\sqrt{m/r}\;a\sin\phi .$$
Tue Dec 29 18:40:55 UTC 2026
Python 3.12.9
2.3.4 1.14.0
````

### TOOL CALL Bash  2026-12-29T18:41:43

````
command:
cd /WORK/PC-9014025/out; mkdir -p runs
sed -i 's/\\sqrt{m\/r}\\;a/\\sqrt{m\/r}\\,a/' proof.md
sed -i 's/(Lemmas 4, 5 and 6)/(Lemmas 6 to 9)/; s/from the recursion of Lemma 4/from the recursion (2) of Lemma 6/; s/coefficient bound of Lemma 4/coefficient bound (3) of Lemma 6/; s/Lemma 4 bound holds/Lemma 6 bound holds/' verify.py
{ echo '"""Extra tests with random parameters (floating point). Run from out/: python3 -I src/extra_checks.py
1. phi_k_up is an upper bound (50 digits). 2. The bounds e(R), rho, W, e(rho) of proof.md against random M >= 2.
3. Lemma 8 pointwise for a test function g that is not the solution."""'; sed "s#sys.path.insert(0,'out')#sys.path.insert(0,'.')#; /^# independent attack/d" ../scratch/attack.py; } > src/extra_checks.py
cat >> src/extra_checks.py <<'E'
assert mx['e']<=0.2220 and mx['er']<=0.1100 and mx['rho']<=0.0292 and mx['W']<=0.0206 and mono>0
print('ALL EXTRA CHECKS PASS')
E
cat > README.md <<'E'
# Masses 1 and 2 can give exactly the same velocity-delay map

**Answer: yes.** Take all mass-1 orbits at one radius $r_0=7/5$, with $a^2=h$ of density $2(H-h)/H^2$ on $(0,H)$ and $H=1/2500$. For every mass $M\ge2$ there is a probability law of $(r,a)$ on $[1,2]\times(0,1/2]$ whose map at mass $M$ is identical to this one, with $E V^2=1/21000>0$. The case $M=2$ answers the question. For every pair of different masses there are such laws (with a smaller $H$ if the ratio is below 2).

## Idea

In delay $q$ and squared velocity $u=V^2$ an orbit is an arc of the parabola $u=h-k(q-r)^2$ with $k=m/r^3$. The claim says that one family of wide parabolas is a positive superposition of narrower ones on $u>0$. The mass-$M$ density is written as $N=Sg$, an integral of an unknown analytic function $g$ over imaginary shifts of $q$. A contour argument (Stokes) turns the matching condition into a Volterra type recursion for $g$ with an explicit kernel, which comes from the cubic $v+wv^3=1$. A Cauchy estimate proves convergence with explicit constants, and the leading term gives positivity.

## Claims

1. The reduction to parabolas and the changes of variables are exact identities (symbolic check).
2. The conditions (C1) to (C7) of proof.md hold for all $M\ge2$ with $H=1/2500$, $R=1/20$, $L=18$ (rational arithmetic, rounded outward). With the written proof this gives convergence, positivity and equality of the maps. Side cases with other constants: $M\ge3/2$ and $M\ge11/10$.
3. The series solution satisfies the matching equation exactly in rational arithmetic through weight 10 for $M=2,5,10,5/4$. This check does not use the contour lemma. It is a finite-order check.
4. In the original variables $(r,a,\phi)$, 54 scaled mixed moments agree within $10^{-11}$ for $M=2,5,10,101$ (floating point, a test and not a proof).
5. The orbits are allowed: radii in $[1.372,1.428]$ and $0<a\le1/50$. The width is $E V^2=1/21000$ and $E[QV^2]=1/15000$ (exact).

Negative controls: a wrong vertex curve, a too large $H$, a wrong sign in the recursion, and mass 2.02 in place of 2 are all rejected.

## Reproduce

`python3 -I verify.py` (needs numpy and sympy, runs in seconds). Its output is in check_output.txt. Optional: `python3 -I src/extra_checks.py` (needs mpmath too) tests the bounds at random parameters and the contour lemma pointwise. `python3 -I src/example.py` prints the first coefficients of the mass-2 law.

## Closest earlier result and what is new

The closest earlier result is the proposers' note (DelicateNorman/kepler-echo-mass, commit 1535ab8, proof.md). It matches the law of $W=QV^2$ alone at masses 1 and 2, and any finite list of joint moments. It leaves the full joint law open in its section 7. New here: equality of the full joint law, for every mass $M\ge2$ at once, with explicit constants. The result agrees with the uniqueness theorems of that note, because the inclinations reach down to face-on and radius and inclination are dependent in the mass-$M$ law.

## What stays open

The largest common value of $E[QV^2]$ for masses 1 and 2 is not found. It is at least $1/15000$ by this construction and below $3/40$ by the proposers' note. The construction has narrow lines and a narrow range of radii. Nothing is claimed about wide lines, noise, or non-circular orbits.
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/1508.00649 : Hitrik and Sjostrand, Two minicourses on analytic microlocal analysis, Theorem 2.2.3. Statement that an elliptic classical analytic symbol has an inverse of the same type (after Boutet de Monvel and Kree). Context only, not used in the proof.
- https://github.com/DelicateNorman/kepler-echo-mass (commit list) : still one commit (2026-12-29 17:25 UTC) at the final check.
- https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/proof.md : also the headings of sections 3 and 5 and the special case of independent radius and inclination.
E
cat > summary.json <<'E'
{
 [setup field],
 "claim": "full solution",
 "title": "Yes: masses 1 and 2 (indeed 1 and every M >= 2) can give the same velocity-delay map with E V^2 > 0",
 "open_part": "The whole question: can m=1 and m=2 give identical joint laws of (Q,V) with E V^2 > 0? The proposers' note leaves the full joint law open and matches only the law of QV^2 or finitely many moments.",
 "builds_on": "None",
 "result": "Yes. Put all mass-1 orbits at radius 7/5 and let $a^2=h$ have density $2(H-h)/H^2$ on $(0,H)$ with $H=1/2500$. For every real $M\\ge 2$ there is a probability law of $(r,a)$ on $[1,2]\\times(0,1/2]$ whose mass-$M$ map has exactly the same joint law of $(Q,V)$, and $M=2$ answers the question. The common map has $E V^2=1/21000$ and $E[QV^2]=1/15000$, so the maximum asked about in the problem is positive. In delay and squared velocity the orbits are parabolas, and the proof writes a wide parabola family as a positive superposition of narrower ones. The density comes from a convergent recursion with an explicit kernel, and convergence and positivity are proved with explicit constants. For every pair of different masses the same argument gives identical maps with positive width.",
 "checker_note": "verify.py checks the identities symbolically, the convergence and positivity conditions in outward-rounded rational arithmetic, and the matching equation in exact series to finite order. It also compares 54 mixed moments in floating point for M = 2, 5, 10, 101, and the contour and convergence lemmas are proved in proof.md.",
 "sources": [
  "X. Zhang and Z. Cui, kepler-echo-mass, proof.md at commit 1535ab8, https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/proof.md, the question, uniqueness results, partial matches and the open point in section 7",
  "B. M. Peterson and K. Horne, arXiv:astro-ph/0407538, https://arxiv.org/abs/astro-ph/0407538, circular orbit in the velocity-delay plane (abstract and one passage)",
  "Inversion of seismic-type Radon transforms on the plane, arXiv:1910.02645, https://arxiv.org/abs/1910.02645, Definition 1 and Theorem 2, parabolic Radon transforms for one family with a fixed axis",
  "Generalized Abel equations and applications to translation invariant Radon transforms, arXiv:2306.08180, https://arxiv.org/abs/2306.08180, Theorems 3.1 and 3.2, related Volterra equations",
  "M. Hitrik and J. Sjostrand, Two minicourses on analytic microlocal analysis, arXiv:1508.00649, https://arxiv.org/abs/1508.00649, Theorem 2.2.3, context for the convergence lemma"
 ],
 "software": "Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1 (extra checks only)",
 "notes": [
  "Method: orbits as parabolas, ansatz N = S g, contour deformation to a Volterra type recursion, Cauchy estimates, positivity from the leading term.",
  "Hypotheses: exactly the model of the question (circular orbits, uniform phase, any correlation of radius and inclination). No numerical or heuristic step enters the proof except finite rational arithmetic.",
  "Closest earlier result: the proposers' note, sections 4 and 5, matches the law of QV^2 alone or finitely many joint moments. New: the full joint law, for all M >= 2 at once.",
  "Consistent with the uniqueness results of that note: inclinations reach down to face-on, and radius and inclination are dependent in the mass-M law.",
  "Open: the largest common E[QV^2] for masses 1 and 2, which is at least 1/15000 here and below 3/40 by the note."
 ],
 [setup field]
}
E
(python3 -I verify.py > check_output.txt; echo verify exit $?; tail -1 check_output.txt; grep "Lemma 6" check_output.txt) &
(python3 -I src/extra_checks.py > runs/extra_checks.log 2>&1; echo extra exit $?; tail -5 runs/extra_checks.log) &
(timeout 60 python3 -I /TOOLS/list_issues.py PC-9014025 | tail -2; timeout 60 python3 -I /TOOLS/list_issues.py --comments 14025 | tail -1) &
wait
D=$(date -u +"%Y-%m-%d %H:%M UTC")
cat >> log.md <<E
- 2026-12-29 18:36 UTC. Found a complete proof. The density is an integral transform of an analytic function g, and a contour argument gives a recursion with an explicit kernel. Convergence follows from Cauchy estimates. First run of the checker: exact series and moments agree for all masses tried. One printed bound was rounded too tightly and two side cases had unsuitable constants, both repaired.
- 2026-12-29 18:36 UTC. Repeated the web searches (map degeneracy, parabola superpositions, theses and personal pages, analytic symbols), Zenodo and the proposers' repository. No earlier answer. The list of papers citing 1910.02645 could not be loaded this time.
- 2026-12-29 18:38 UTC. Attacked the proof with separate code: random masses against each stated bound, upper bounds at 50 digits, contour lemma pointwise for a test function that is not the solution. No fault found. An assertion of the test first failed because its tolerance ignored rounding in the 50-digit reference and one tail bound is loose. The direction of the bound is right.
- $D. Wrote the proof, the checker output and the summary files. Repeated the public issue search. No other answer is listed.
E
python3 -I - <<'E'
import json
d=json.load(open('summary.json')); print(len(d['title']), d['setup field'])
E
grep -n ';' README.md proof.md log.md sources.md summary.json check_output.txt runs/*.log; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|list_issues.py" *.md; ls -R . | head -30
cat >> ../notes.md <<'E'
## Checklist (step 3)
- Direction of bounds: kappa,rho,W,e,Lambda,x all upper bounds, all needed as upper (1-e lower ok, 1/(1+e) lower ok). e rounded up. phi_k_up >= true at 50 digits (extra_checks).
- Printed numbers: 2.1305 .0292 .0206 .2220 .1100 .7281 .3462 tested in claim 2 PASS condition.
- PASS meaning: claim 3 finite order, claim 4 floating, stated so. Contour + convergence rest on proof.md.
- Ends: tau<=0, tau->0 (curve smooth needs tau!=0), M=M0, M->inf (A~M, theta scaled by s), j=0,l=0 in Cauchy estimate: done.
- Model: same Q,V as question, radii/a in range, a>0. Claim type full solution. Closest earlier: proposers' note.
E
````

### TOOL RESULT  2026-12-29T18:41:56

````
0 issue(s) name PC-9014025
1 comment(s) on #14025
verify exit 0
ALL CLAIMS PASS
   Lemma 6 bound holds for the computed g_m(1), m<=8: True
[1]   Done                    ( python3 -I verify.py > check_output.txt; echo verify exit $?; tail -1 check_output.txt; grep "Lemma 6" check_output.txt )
[3]+  Done                    ( timeout 60 python3 -I /TOOLS/list_issues.py PC-9014025 | tail -2; timeout 60 python3 -I /TOOLS/list_issues.py --comments 14025 | tail -1 )
extra exit 0
{'e': '0.157361', 'rho': '0.0288741', 'W': '0.0104036', 'er': '0.0900196'} min monotone 0.84356
M 2.0 TSg 0.006868411517727 P g 0.006868411517727 rel 0.0
M 7.0 TSg 0.00200891717729 P g 0.00200891717729 rel 0.0
M 60.0 TSg 0.000236326657287 P g 0.000236326657287 rel 0.0
ALL EXTRA CHECKS PASS
[2]+  Done                    ( python3 -I src/extra_checks.py > runs/extra_checks.log 2>&1; echo extra exit $?; tail -5 runs/extra_checks.log )
99 [setup value]
.:
README.md
__pycache__
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./__pycache__:
verify.cpython-312.pyc

./runs:
extra_checks.log

./src:
example.py
extra_checks.py
````

### TOOL CALL Bash  2026-12-29T18:42:00

````
command:
cd /WORK/PC-9014025/out; rm -r __pycache__; ls; tail -c 300 log.md; du -sh .
````

### TOOL RESULT  2026-12-29T18:42:00

````
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
of the test first failed because its tolerance ignored rounding in the 50-digit reference and one tail bound is loose. The direction of the bound is right.
- 2026-12-29 18:41 UTC. Wrote the proof, the checker output and the summary files. Repeated the public issue search. No other answer is listed.
88K	.
````

## ASSISTANT  2026-12-29T18:42:02

Done.

## USER  2026-12-29T18:52:52

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T18:52:54

````
command:
cd /WORK/PC-9014025; date -u; ls -la . out | head -50; wc notes_review.md; head -c 14000 notes_review.md
````

### TOOL RESULT  2026-12-29T18:52:54

````
Tue Dec 29 18:52:54 UTC 2026
.:
total 184
drwxrwxr-x    8 user user  4096 Dec 29 18:52 .
drwxrwxr-x 1373 user user 65536 Dec 29 18:52 ..
-rw-rw-r--    1 user user  5605 Dec 29 18:20 notes_statement.md
-rw-rw-r--    1 user user  9279 Dec 29 18:25 code_search.md
drwxrwxr-x    5 user user  4096 Dec 29 18:28 dl
drwxrwxr-x    2 user user  4096 Dec 29 18:15 input
-rw-rw-r--    1 user user  1454 Dec 29 18:41 notes.md
drwxrwxr-x    4 user user  4096 Dec 29 18:42 out
-rw-rw-r--    1 user user  4208 Dec 29 18:20 notes_plan.md
-rw-rw-r--    1 user user  5285 Dec 29 18:29 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 18:19 probe
-rw-rw-r--    1 user user  8362 Dec 29 18:52 notes_review.md
drwxrwxr-x    3 user user  4096 Dec 29 18:28 runs
drwxrwxr-x    2 user user  4096 Dec 29 18:38 scratch

out:
total 80
drwxrwxr-x 4 user user  4096 Dec 29 18:42 .
drwxrwxr-x 8 user user  4096 Dec 29 18:52 ..
-rw-rw-r-- 1 user user  3301 Dec 29 18:41 README.md
-rw-rw-r-- 1 user user  2281 Dec 29 18:41 check_output.txt
-rw-rw-r-- 1 user user  2001 Dec 29 18:41 log.md
-rw-rw-r-- 1 user user 22012 Dec 29 18:41 proof.md
-rw-rw-r-- 1 user user  3518 Dec 29 18:41 summary.json
drwxrwxr-x 2 user user  4096 Dec 29 18:41 runs
-rw-rw-r-- 1 user user  2065 Dec 29 18:41 sources.md
drwxrwxr-x 2 user user  4096 Dec 29 18:41 src
-rw-rw-r-- 1 user user 18572 Dec 29 18:41 verify.py
  66 1312 8362 notes_review.md
[setup line removed]
Closest earlier result: Zhang and Cui, kepler-echo-mass proof.md (commit 1535ab8, 2026-12-29), sections 4 and 5: exact match of the law of W=QV^2 alone, and of any finite list of joint moments. Section 7 leaves the full joint law open.
[setup line removed]

# Review report, PC-9014025 (2026-12-29, 18:42 to 18:53 UTC)

## Does it settle the whole question?

The question has one part: "Can m=1 and m=2 give identical joint laws of (Q,V) with E V^2>0?", for Borel probability laws of (r,a) on [1,2]x[0,1/2], any correlation, uniform phase, Q=r(1+a cos phi), V=sqrt(m/r) a sin phi.

- Settled, answer yes. Theorem 1 of proof.md with M=2: mu_1 on the single radius 7/5 with a^2 of density 2(H-h)/H^2 on (0,H), H=1/2500, and a law mu_2 on [1.372,1.428]x(0,0.0143] with the same joint law of (Q,V). E V^2=1/21000.
- Nothing narrowed. Same model, same box, same quantities. Both laws have a>0 almost surely, which the proposal says is equivalent. The proposal's own check criterion ("specify two probability measures and prove equality") is met by a density given through a convergent recursion plus a proof of equality of the densities of (Q,V^2).
- The result gives more than asked (every M>=2 with one mu_1, every mass ratio >1 with smaller H, E[QV^2]=1/15000 so the maximum in the proposal is positive).

## What I checked and how

1. Statement. Model and conventions agree with input/problem.json and the proposal. Claim type "full solution" is right.

2. Proof, line by line (all nine lemmas redone by hand).
   - Lemma 1 (arc density sqrt(k)/(pi sqrt(u))), Lemma 2 (completing the square), the Reduction, scaling by r_0: correct.
   - Lemma 4: derivative formula x_q' = (k/sqrt A)(3(q*+q)/(2r)-2) rederived. (c) and (d) rederived.
   - Lemma 5: Lagrange coefficients c_n=binom(3n,n)/(2n+1) correct, cubic (p-2+theta)r^3+2Mr=Mp rederived, uniquene
[... 6455 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T18:52:55

````
command:
timeout 60 python3 -I /TOOLS/list_issues.py PC-9014025 | tail -5; timeout 60 python3 -I /TOOLS/list_issues.py --comments 14025 | tail -4 | cut -c1-600
````

### TOOL RESULT  2026-12-29T18:52:57

````
0 issue(s) name PC-9014025
Schuture, 2026-12-29T17:46:03Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so th

1 comment(s) on #14025
````

### TOOL CALL Bash  2026-12-29T18:53:37

````
command:
cd /WORK/PC-9014025/out
python3 -I - <<'E'
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:60]); return s.replace(a,b)
s=open('verify.py').read()
s=rep(s,"Wst < F(1, 10) and sH + rho < F(1, 4) and (3 * sH","Wst < F(1, 10) and (3 * sH")
s=rep(s,"""    ok6 = eR is not None and eR < 1 and ph2 is not None and rho2 * L > 1
    Lam = None
""","""    c6a = W0 < F(4, 27)                   # first inequality of (C6), tested on its own
    pks = [phi_k_up(k, W0) for k in range(1, K + 1)] if c6a else [None]
    ok6 = (c6a and eR is not None and eR < 1 and ph2 is not None and rho2 * L > 1
           and all(t is not None for t in pks))
    Lam = None
""")
s=rep(s,"(s0 * P * P / 8)**k * phi_k_up(k, W0) / L**k","(s0 * P * P / 8)**k * pks[k - 1] / L**k")
s=rep(s,"x < 1 and x / (1 - x) / (1 - eR) < 1 / (1 + er)))","er is not None and x < 1 and x / (1 - x) / (1 - eR) < 1 / (1 + er)))")
s=rep(s,"num = dict(kappa_H=kap_H, rho=rho, W=Wst,","num = dict(kappa_H=kap_H, rho=rho, W=Wst, W0=W0,")
s=rep(s,"""               and num["x"] <= F("0.3462"))""","""               and num["x"] <= F("0.3462") and num["W0"] <= F("0.0434"))""")
s=rep(s,"""    claim(2, ok and printed and ok2 and not ctrl,""","""    big = dict(MAIN)
    big["R"] = F(1, 4)
    rg, _ = conditions(**big)
    ctrl2 = dict(rg)["C6"]
    print("   control: R=1/4 (first part of C6 violated) accepted:", ctrl2)
    claim(2, ok and printed and ok2 and not ctrl and not ctrl2,""")
# Lemma 6 inequality, exact
s=rep(s,"def claim3():\n","""def lemma6_inequality(nmax=40):
    \"\"\"k! j! (j+l)^(j+l) / (j^j l^l) <= (j+k)! l! e^l / l^l for 0 <= l <= k, tested with e rounded down.\"\"\"
    e_low = F(27182818284, 10**10)
    for k in range(1, nmax + 1):
        for j in range(nmax + 1):
            for l in range(k + 1):
                lhs = factorial(k) * factorial(j) * F((j + l)**(j + l), j**j)
                if lhs > factorial(j + k) * factorial(l) * e_low**l:
                    return False
    return True


def claim3():
""")
s=rep(s,"""    claim(3, ok and err > 0 and bd,""","""    ineq = lemma6_inequality()
    print("   combinatorial inequality in Lemma 6 for all 1<=k<=40, 0<=j<=40, 0<=l<=k:", ineq)
    claim(3, ok and err > 0 and bd and ineq,""")
a=s.index("def claim5():"); b=s.index('if __name__ == "__main__":')
s=s[:a]+'''def claim5():
    H, r0, sH, eta = F(1, 2500), F(7, 5), MAIN["sH"], MAIN["eta"]
    # Support of mu_M, derived here for all s = 1/M in (0, 1/2] and |r-1| <= eta:
    # 0 < s r^3 <= (1+eta)^3/2 < 1, so kappa = 1/(1 - s r^3) > 1 and B(r) = H - kappa (r-1)^2 <= H - (r-1)^2.
    # Hence B(r) > 0 forces |r-1| < sqrt(H), and 0 < h < B(r) <= H gives a^2 = h r/M < H (1+sqrt H)/2.
    top = (1 + eta)**3 / 2
    kap_low = F(1)                         # infimum of kappa, reached as s -> 0
    derived = top < 1 and sH * sH == H and sH < eta and H - kap_low * sH**2 <= 0
    print("   s r^3 <= %s < 1 on |r-1| <= %s, so kappa > 1 and B <= 0 for |r-1| >= %s: %s" % (top, eta, sH, derived))
    # spot check of the same fact at exact points
    spot = True
    for M in (F(2), F(5, 2), F(7), F(1000)):
        for i in range(81):
            d = sH + (eta - sH) * F(i, 80)
            for r in (1 + d, 1 - d):
                spot &= H - (r - 1)**2 / (1 - r**3 / M) < 0
    print("   B < 0 at 648 exact points with %s <= |r-1| <= %s: %s" % (sH, eta, spot))
    # nodes of the independent quadrature of Claim 4 (floating point)
    nodes = True
    for M, ra in ((2, 1), (5, 2), (10, 3), (101, 10)):
        r, a, w, _ = law(M, ra, float(sH))
        nodes &= bool(np.all(np.abs(r - 1) < float(sH)) and np.all(a > 0)
                      and np.all(a**2 < float(H * (1 + sH) / 2)))
    print("   quadrature nodes for M=2, 5, 10, 101 lie inside these bounds:", nodes)
    rlo, rhi = r0 * (1 - sH), r0 * (1 + sH)
    a1sq, aMsq = H, H * (1 + sH) / 2
    # E V^2 = E[h]/2 / r0 with E h = H/3, and E[Q V^2] = H/6
    h = sp.symbols("h")
    HH = sp.Rational(1, 2500)
    Eh = sp.integrate(2 / HH**2 * (HH - h) * h, (h, 0, HH))
    EV2 = F(int(Eh.p), int(Eh.q)) / 2 / r0
    EW = F(int(Eh.p), int(Eh.q)) / 2
    print("   radii in [%s, %s], a^2 <= %s (mass 1), a^2 <= %s (mass M>=2)" % (rlo, rhi, a1sq, aMsq))
    print("   E V^2 = %s, E Q V^2 = %s" % (EV2, EW))
    ok = (derived and spot and nodes and 1 <= rlo and rhi <= 2 and max(a1sq, aMsq) <= F(1, 2500)
          and EV2 == F(1, 21000) and EW == F(1, 15000) and EW < F(3, 40))
    claim(5, ok, "all orbits lie in [1,2]x(0,1/2] with a <= 1/50, E V^2 = 1/21000 > 0 and E QV^2 = 1/15000 < 3/40")


'''+s[b:]
s=rep(s,"Claims 1, 2 and 5 are exact (sympy identities, or rational arithmetic rounded outward).","Claims 1, 2 and 5 are exact (sympy identities, or rational arithmetic rounded outward),\napart from one floating-point cross-check that is printed inside Claim 5.")
open('verify.py','w').write(s)

p=open('proof.md').read()
p=rep(p,r"<\frac1{10}$, $\ \sqrt H+\rho<\frac14$, $\ \frac{3",r"<\frac1{10}$, $\ \frac{3")
p=rep(p,r"- (C6) $\frac{3Rs_0(2+3R)^2}8<\frac4{27}$, $e(R)<1$ and $\Lambda\le1-e(R)$.",r"""- (C6) $\frac{3Rs_0(2+3R)^2}8<\frac4{27}$, $e(R)<1$ and $\Lambda\le1-e(R)$.
  The first term of $e(R)$ is at least $3R$, so $e(R)<1$ gives $R<1/3$. With (C1) and (C4), $\sqrt H+\rho<\frac14+\frac13<1$. So the denominator in (C5) is positive.""")
p=rep(p,r"The first quantity in (C5) is at most $0.0206$.",r"The first quantity in (C5) is at most $0.0206$, and the first quantity in (C6) is at most $0.0434$, while $4/27>0.148$.")
p=rep(p,r"Both are nonnegative and have the same total mass, so $w_M$ is a probability density.",r"""It remains to see that $w_M$ has total mass 1. The computation in the proof of Lemma 1 holds for every nonnegative measurable $w$, by Tonelli's theorem. With the test function $f=1$ it says that the integral of $w$ over $(r,h)$ equals the integral over $(q,u)$ of the density of Lemma 1, because each arc carries total mass 1. For $w_M$ this density is that of the map of $\mu_1$, whose integral is 1. So $w_M\ge0$ is a probability density.""")
# Lemma 6 / Lemma 8: more detail
p=rep(p,r"Indeed the left side is $k!\,j!\cdot",r"(All quantities are taken with $0^0=0!=1$.) Indeed $i^i=i!\,e^i/f(i)$ for all $i\ge0$, so the left side is $k!\,j!\cdot")
p=rep(p,r"By Stokes' theorem $\int_{\Gamma_1}\omega-\int_{\Gamma_0}\omega$ is, up to sign,",r"The homotopy is a smooth map of $[0,1]\times\bar D_\tau$ into the open set where $\omega$ is holomorphic, because $r(x)$ and $\sqrt{A(r(x))}>0$ are smooth on a neighbourhood of $|x|\le\sqrt\tau$ by Lemma 4(a). By Stokes' theorem for the pullback of $\omega$ to $[0,1]\times\bar D_\tau$, the difference $\int_{\Gamma_1}\omega-\int_{\Gamma_0}\omega$ is, up to sign,")
p=rep(p,r"A holomorphic 2-form restricted to a complex curve is zero.",r"A holomorphic 2-form restricted to a complex curve is zero, since in a local coordinate $\xi$ of the curve it is a multiple of $d\xi\wedge d\xi=0$.")
p=rep(p,"That theorem is not used here.\n",r"""That theorem is not used here.
5. *Tests of the two main lemmas.* These are tests and not part of the proof. The combinatorial inequality in Lemma 6 is checked exactly for $1\le k\le40$, $0\le j\le40$, $0\le l\le k$ in Claim 3. Lemma 8 is checked pointwise in src/extra_checks.py for three masses, with a test function $g$ that does not solve (2).
""")
p=rep(p,"Claims 3 and 4 are extra tests and are not used in the proof.","Claims 3 and 4 are extra tests and are not used in the proof. Claim 5 repeats the support bounds and the widths of Section 6.")
open('proof.md','w').write(p)
E
(python3 -I verify.py > check_output.txt 2>&1; echo verify $?; sed -n '10,19p;20,45p' check_output.txt | cut -c1-190) &
(python3 -I src/extra_checks.py > runs/extra_checks.log 2>&1; echo extra $?; tail -1 runs/extra_checks.log) &
(timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/kepler-echo-mass/commits | grep -o '"date":"[^"]*"' | sort -u) &
wait
````

### TOOL RESULT  2026-12-29T18:53:51

````
"date":"2026-12-29T17:25:09Z"
verify 0
CLAIM 1: PASS  exact identities of the reduction to parabolas and of the change of variables
   M0=2, H=1/2500, R=1/20, L=18: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
   upper bounds: kappa_H<=2.130398, rho<=0.029192, W<=0.020562, W0<=0.043336, e_R<=0.221913, e_rho<=0.108906, Lambda<=0.727317, x<=0.346017
   printed bounds of proof.md hold: True
   M0=3/2, H=(1/80)^2, R=1/20, L=40: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
   M0=11/10, H=(1/400)^2, R=1/25, L=60: C1=True C2=True C3=True C4=True C5=True C6=True C7=True
   control: H=1/625 accepted: False
   control: R=1/4 (first part of C6 violated) accepted: False
CLAIM 2: PASS  conditions (C1)-(C7) hold in rational arithmetic, for all M>=2 with H=1/2500 (also M>=3/2 and M>=11/10)
   M=2: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=5: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=10: 0 of 36 coefficients of T(Sg)-tau are nonzero
   M=5/4: 0 of 36 coefficients of T(Sg)-tau are nonzero
   control: wrong sign in the recursion gives 25 nonzero coefficients
   Lemma 6 bound holds for the computed g_m(1), m<=8: True
   combinatorial inequality in Lemma 6 for all 1<=k<=40, 0<=j<=40, 0<=l<=k: True
CLAIM 3: PASS  exact series: N=Sg solves the matching equation through weight 10, for M=2, 5, 10, 5/4
   M=2: total mass-1 = 0.0e+00, largest gap of 54 scaled moments 6.7e-16, min N/sqrt(t) on nodes 1.223
   M=5: total mass-1 = -2.2e-16, largest gap of 54 scaled moments 6.7e-16, min N/sqrt(t) on nodes 1.583
   M=10: total mass-1 = 0.0e+00, largest gap of 54 scaled moments 8.9e-16, min N/sqrt(t) on nodes 2.084
   M=101: total mass-1 = -2.2e-16, largest gap of 54 scaled moments 6.1e-16, min N/sqrt(t) on nodes 6.248
   control: the mass-2 orbit law used with mass 2.02 gives gap 1.7e-03
CLAIM 4: PASS  floating-point test in (r,a,phi): 54 scaled mixed moments agree within 1e-11 for M=2, 5, 10, 101
   s r^3 <= 1331/2000 < 1 on |r-1| <= 1/10, so kappa > 1 and B <= 0 for |r-1| >= 1/50: True
   B < 0 at 648 exact points with 1/50 <= |r-1| <= 1/10: True
   quadrature nodes for M=2, 5, 10, 101 lie inside these bounds: True
   radii in [343/250, 357/250], a^2 <= 1/2500 (mass 1), a^2 <= 51/250000 (mass M>=2)
   E V^2 = 1/21000, E Q V^2 = 1/15000
CLAIM 5: PASS  all orbits lie in [1,2]x(0,1/2] with a <= 1/50, E V^2 = 1/21000 > 0 and E QV^2 = 1/15000 < 3/40
ALL CLAIMS PASS
[1]   Done                    ( python3 -I verify.py > check_output.txt 2>&1; echo verify $?; sed -n '10,19p;20,45p' check_output.txt | cut -c1-190 )
[3]+  Done                    ( timeout 40 curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/DelicateNorman/kepler-echo-mass/commits | grep -o '"date":"[^"]*"' | sort -u )
extra 0
ALL EXTRA CHECKS PASS
[2]+  Done                    ( python3 -I src/extra_checks.py > runs/extra_checks.log 2>&1; echo extra $?; tail -1 runs/extra_checks.log )
````

## ASSISTANT  2026-12-29T18:53:56

All five claims pass with the new tests. The issue thread and the proposers' repository are unchanged. Now I'm updating the README, `summary.json`, the sources and the log.

### TOOL CALL Bash  2026-12-29T18:54:05

````
command:
cd /WORK/PC-9014025/out
python3 -I - <<'E'
import json
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:50]); return s.replace(a,b)
s=open('README.md').read()
s=rep(s,"This check does not use the contour lemma. It is a finite-order check.","This check does not use the contour lemma. It is a finite-order check. The combinatorial inequality behind the convergence proof (Lemma 6) is also tested exactly on a finite range.")
s=rep(s,"5. The orbits are allowed: radii in $[1.372,1.428]$ and $0<a\\le1/50$.","5. The orbits are allowed: radii in $[1.372,1.428]$ and $0<a\\le1/50$. The checker derives these bounds from the formula for the support and compares them with the quadrature nodes of claim 4.")
s=rep(s,"a too large $H$, a wrong sign","a too large $H$, a too large $R$, a wrong sign")
open('README.md','w').write(s)
d=json.load(open('summary.json'))
d['checker_note']="verify.py checks the identities symbolically, the convergence and positivity conditions and the support bounds in rational arithmetic (rounded outward), the matching equation in exact series to finite order, and 54 mixed moments in floating point for M = 2, 5, 10, 101. The contour and convergence lemmas are proved in proof.md, and src/extra_checks.py tests the contour lemma pointwise."
d['notes'][1]="Hypotheses: exactly the model of the question (circular orbits, uniform phase, any correlation of radius and inclination). The only computation the proof uses is finite rational arithmetic (Claim 2)."
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False); open('summary.json','a').write('\n')
E
sed -i 's/still one commit (2026-12-29 17:25 UTC) at the final check\./still one commit (2026-12-29 17:25 UTC) at the final checks, also after the revision./' sources.md
cat >> log.md <<E
- $(date -u +"%Y-%m-%d %H:%M UTC"). Revision after an independent report. It found no error in the claims and listed minor points. Changes: the first inequality of (C6) is now tested on its own and a violation prints False, with a new control. An unused inequality was removed from (C5) and the sign of the denominator there is now justified. Claim 5 derives the support bounds. The proof says why the mass-M density has total mass 1. More detail in Lemmas 6 and 8, and an exact finite test of the inequality in Lemma 6. All claims pass again. Public issue search and the proposers' repository checked again, nothing new. The proposal is still pending, so both should be checked once more at release.
E
echo "Revision done: all minor points of notes_review.md fixed (C6 test, C5 unused, claim 5 support, mass 1, lemmas 6/8 detail)." >> ../notes.md
python3 -I verify.py | diff - check_output.txt && echo same; echo ${PIPESTATUS[0]}
python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']))"
grep -n ';' *.md summary.json check_output.txt; grep -n -i 'notes_plan\.md\|brief\|notes_literature\.md\|notes_review\.md\|list_issues\.py' -r .; grep -n 'frac14' proof.md | cut -c1-160; rm -rf __pycache__; ls; tail -2 sources.md | cut -c1-200
````

### TOOL RESULT  2026-12-29T18:54:09

````
same
0
[setup value] full solution 99
58:  The first term of $e(R)$ is at least $3R$, so $e(R)<1$ gives $R<1/3$. With (C1) and (C4), $\sqrt H+\rho<\frac14+\frac13<1$. So the denominator in (C5) is p
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
- https://github.com/DelicateNorman/kepler-echo-mass (commit list) : still one commit (2026-12-29 17:25 UTC) at the final checks, also after the revision.
- https://github.com/DelicateNorman/kepler-echo-mass/blob/1535ab89a99054ad7917923ec6e2e5bb6a673f67/proof.md : also the headings of sections 3 and 5 and the special case of independent radius and incli
````

## ASSISTANT  2026-12-29T18:54:11

Done.
