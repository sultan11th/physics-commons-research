# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-5836. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T07:08:31 to 2027-01-01T07:49:04.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T07:08:32

[Instruction text removed. It starts the work on PC-5836 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T07:08:34

````
command:
cd /WORK; date -u; ls -la . input out; wc notes_plan.md notes_statement.md notes_literature.md; head -c 7000 notes_plan.md; python3 -I /TOOLS/list_issues.py PC-5836 | head -40
````

### TOOL CALL Bash  2027-01-01T07:08:35

````
command:
cd /WORK; head -c 9000 notes_statement.md; echo; echo =======; head -c 8000 notes_literature.md
````

### TOOL RESULT  2027-01-01T07:08:35

````
Fri Jan  1 07:08:34 UTC 2027
.:
total 164
drwxrwxr-x    7 user user  4096 Jan  1 07:08 .
drwxrwxr-x 1981 user user 69632 Jan  1 07:06 ..
-rw-rw-r--    1 user user  6494 Dec 31 12:18 notes_statement.md
-rw-rw-r--    1 user user 10202 Jan  1 07:02 code_search.md
drwxrwxr-x   10 user user  4096 Jan  1 07:07 dl
drwxrwxr-x    2 user user  4096 Dec 31 12:12 input
drwxrwxr-x    2 user user  4096 Jan  1 07:08 out
-rw-rw-r--    1 user user  4879 Dec 31 12:18 notes_plan.md
-rw-rw-r--    1 user user  6650 Jan  1 07:08 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 12:16 probe
drwxrwxr-x    2 user user  4096 Jan  1 07:07 runs
-rw-rw-r--    1 user user     0 Jan  1 07:08 setup_record.json.lock

input:
total 28
drwxrwxr-x 2 user user 4096 Dec 31 12:12 .
drwxrwxr-x 7 user user 4096 Jan  1 07:08 ..
-rw-rw-r-- 1 user user    2 Dec 31 12:12 accepted_results.json
-rw-rw-r-- 1 user user 3854 Dec 31 12:12 problem.json
-rw-rw-r-- 1 user user  364 Dec 31 12:12 related_index.md
-rw-rw-r-- 1 user user 7394 Dec 31 12:12 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 07:08 .
drwxrwxr-x 7 user user 4096 Jan  1 07:08 ..
-rw-rw-r-- 1 user user 1070 Jan  1 07:08 log.md
-rw-rw-r-- 1 user user 2028 Jan  1 07:08 sources.md
   63   844  4879 notes_plan.md
   67  1182  6494 notes_statement.md
   48  1086  6650 notes_literature.md
  178  3112 18023 total
[setup line removed]

## Main target
Theorem to prove (answer "No"). Let d >= 4, Lambda > 0, Ric(g) = Lambda g, K a hypersurface-orthogonal Killing field, H a degenerate horizon
component of K with compact section (maximally symmetric if d > 4), g only C^2 across H.
(A) Local: near H, g is extremal Schwarzschild-de Sitter (SdS) or Nariai. No jet matching, no high differentiability.
(B) Global: a connected globally hyperbolic exterior region D next to H is then the exact SdS (or Nariai) outer region. Its only other horizon
boundary is the opposite end t -> -infinity of the same exact solution. K is future directed on exactly one of the two. So no second
black-hole component exists, and extremal multi-black holes are excluded already at C^2.

## What counts as settled
(A) and (B) proved for all d >= 4 with g in C^2 across the horizon. (A) for d = 4 only, or for C^3 or C^k, is partial.
The two ends of the exact solution must be discussed openly (see Risks).

## Routes
Route 1 (best): V = |K| as time function, base-level energy.
1. C^2 gives convergence of the curvature in the static frame to its Nariai value, uniformly in C^0. ROUTINE, argument found (brief, section 3).
2. Then w - sqrt(Lambda), k and grad w tend to 0 in C^0, because each is a static-frame curvature component. The slices S_t converge to the
   round metric. ROUTINE (Gauss equation, compactness).
3. d = 4: S_t is a 2-sphere, so the tracefree part of k is fixed by the momentum constraint (elliptic). The l = 1 part is quadratic by the
   Kazdan-Warner identity. What is left is one scalar quasilinear wave equation for w. Its l >= 2 modes all GROW towards the horizon.
   Energy tends to 0 and grows, so it vanishes. ONE HARD STEP, plausible, linear part checked.
4. d > 4: the same plus transverse-traceless modes. They need an energy at the level (k, grad gamma). Gap known, OPEN in detail, idea available.
5. Vanishing energy means spherical symmetry, then Birkhoff gives SdS or Nariai. KNOWN or routine.
6. Global step (B). ROUTINE once D is taken globally hy
[... 3091 more characters cut ...]
````

### TOOL RESULT  2027-01-01T07:08:35

````
# Brief for PC-5836

## 1. Statement (copied)
"In a connected d-dimensional vacuum spacetime, d >= 4, with Ric(g) = Lambda g and Lambda > 0, can a single de Sitter black-hole configuration have at
least two disconnected compact degenerate black-hole horizon components when the metric across each horizon is only assumed to be C^2? Require a common
hypersurface-orthogonal Killing field that generates the horizons with vanishing surface gravity. [...] Take the spatial cross-sections to be compact in
d = 4 and maximally symmetric and compact for d > 4. Require a regular connected region associated with the same de Sitter end for the distinct
black-hole components. [...] Construct a multihorizon example or exclude it in the class with weaker differentiability."
Success: exclusion for all d >= 4 at C^2 (target), or an explicit C^2 example. Nobody has posted an answer (only challenge #13805 on a citation).

## 2. Setup (own derivation, checked on exact solutions)
m = d-2. Near a static degenerate horizon with Lambda > 0, K is SPACELIKE on both sides. V = |K|, t = log V, horizon at t -> -infinity.
g = V^2 dx^2 - N^2 dt^2 + gamma_t on slices S_t, w = 1/N, n = w d/dt, k = (1/2N) d_t gamma, H = tr k. V as time is geometric, so no time gauge is left.
  n(w) = Lambda - w^2 - H w
  n(k^a_b) = -(H+w) k^a_b - R^a_b + w D^a D_b(1/w) + Lambda delta^a_b
  n(H) = H w - |k|^2 + w Delta(1/w)         (after the Hamiltonian constraint)
  R(gamma) = m Lambda - 2 H w - H^2 + |k|^2   (Hamiltonian)
  div k - dH = dw                             (momentum)
Nariai: w^2 = Lambda, k = 0, Ric(gamma) = Lambda gamma. Put Lambda = 1 below.

## 3. Step 1: C^2 gives C^0 convergence in the static frame (sketch, to be written out)
- K^flat is hypersurface orthogonal and nonzero on H, so dK^flat = alpha ^ K^flat with alpha in C^1. On K-perp, d log V^2 = alpha.
- On H, alpha restricted to the section is the near-horizon one-form h, which is 0 here (assumed unwarped, d = 4 by the static near-horizon
  classification cited in 2309.04238, whose C^2 validity must be checked). alpha(K) vanishes to exactly first order, by the near-horizon equation.
- So the tilt of S_t against a regular frame stays bounded. The static null frame is a regular null frame up to a boost by V.
- Curvature components with surplus transverse-null weight b are O(V^b). The reflection x -> -x equates them with those of weight -b.
  So all nonzero-weight components tend to 0 and the weight-0 ones tend to their horizon values. Only continuity of Riem is used.
- Curvature in the static frame: Riem(1,a,1,b) ~ w k_ab, Riem(1,n,1,a) ~ D_a w, Riem(1,n,1,n) ~ n(w)+w^2. Signs to be fixed.
  Hence w -> 1, k -> 0, dw -> 0 in C^0, and by Gauss Riem(gamma_t) -> round in C^0. So gamma_t is C^{1,a} close to round up to diffeomorphism.

## 4. Step 2: energy
Linear modes on the round sphere, mu = l(l+m-1)/(m-1), behaviour V^s:
  scalar s^2+s = 2-mu (l=0: 1 and -2; l=1: gauge only; l>=2: Re s < 0), TT s^2+s = -mu.
For u = l>=2 part of w: u'' + u' + (mu-2) u = 0 in t. E = u'^2 + (mu-2) u^2 + c u u' with small c > 0 satisfies dE/dt <= -c' E.
So E grows exponentially towards the horizon. But E -> 0 there by step 1. So E = 0.
Nonlinear errors must be (C^0-small) x (quantity in E). Points already seen:
- d = 4: S^2 has no TT tensors, so ||k_tracefree||_{L2} <= C(||H - mean|| + ||w - mean||) from the momentum constraint.
  Kazdan-Warner on (S^2, gamma_t): integral of X(R) = 0 for conformal Killing X. With both constraints the l = 1 parts of H and w are
  slaved with small constants. The energy uses w, dw, n(w) only, all curvature-level.
- The l = 0 part need not vanish (SdS mass, decays like V). Every nonlinear term in the nonspherical equations has a nonspherical factor.
- d > 4: l = 1 by the Pohozaev-Schoen identity (integral of X(R) against tracefree Ricci). TT part: energy at level (k, first derivatives of gamma),
  for example ||k_tracefree||^2 plus a scalar-curvature type functional, coercive near the round metric modu
[... 9125 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:08:37

````
command:
cd /WORK; cat input/problem.json | fold -w 220 | head -40; cat input/related_index.md; cat out/log.md out/sources.md; cat probe/modes.py | head -80; tail -20 runs/modes.log; sed -n 45,160p /PAPERS/2309.04238.txt
````

### TOOL RESULT  2027-01-01T07:08:37

````
{
 "id": "PC-005836",
 "no": 5836,
 "title": "Existence of non-analytic static extremal vacuum multi-black hole spacetimes in de Sitter space",
 "summary": "Can several motionless extremal black holes share an expanding empty universe if spacetime is allowed limited smoothness at their horizons?",
 "statement": "In a connected d-dimensional vacuum spacetime, d ≥ 4, with Ric(g) = Lambda g and Lambda > 0, can a single de Sitter black-hole configuration have at least two disconnected compact degenerate black-hole h
orizon components when the metric across each horizon is only assumed to be C^2? Require a common hypersurface-orthogonal Killing field that generates the horizons with vanishing surface gravity. This is the horizon stat
icity convention of Katona and Lucietti. Take the spatial cross-sections to be compact in d = 4 and maximally symmetric and compact for d > 4. Require a regular connected region associated with the same de Sitter end for
 the distinct black-hole components. For smooth round unwarped horizon data, the known local models are extremal Schwarzschild–de Sitter and Nariai. Local rigidity now also holds for sufficiently high finite metric dif
ferentiability with a smooth horizon, generator and section. Construct a multihorizon example or exclude it in the class with weaker differentiability.",
 "field": "gravitation",
 "sub": "black-holes-uniqueness-and-stability",
 "also": [
  "mathematical_physics"
 ],
 "tags": [
  "de Sitter black holes",
  "multi-black hole solutions",
  "extremal horizons",
  "horizon regularity",
  "black hole uniqueness"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2023,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "venue": "Letters in Mathematical Physics",
   "year": 2024,
   "url": "https://arxiv.org/abs/2309.04238",
   "role": "posed"
  },
  {
   "year": 2026,
   "url": "https://arxiv.org/abs/2611.11495v1",
   "role": "progress",
# Issues that name PC-5836 (full bodies in related_issues.json, read one with a short script)

- #13805 by QingyunQian, 2026-12-29T14:35, labels type:challenge,challenge-partly-upheld: [Challenge] PC-5836: unversioned settled[2] (arXiv:2611.11495) cites Corollary 4.14 and C^{K(d)+1} removed in rewritten v2 and omits v2 Theorem 1.1 lo
  Result: (no Result field)
# Log

- 2026-12-31 12:18 UTC. Read the problem entry and the public issues. No earlier answer found. Opened the four papers in the source list.
- 2026-12-31 12:18 UTC. Searched for a C^2 rigidity result for static extremal horizons with positive cosmological constant. None found.
- 2026-12-31 12:18 UTC. Derived the reduced static equations with the norm of the Killing field as time. They vanish on extremal Schwarzschild-de Sitter and Kasner-de Sitter.
- 2026-12-31 12:18 UTC. Linear scalar modes with l >= 2 all grow towards the horizon. This speaks for exclusion at C^2. The nonlinear estimate is not yet proved.
- 2027-01-01 07:08 UTC. Prior-work search. No public result at C^2 found. Closest are arXiv:2611.11495v1 Corollary 4.14 (high finite regularity) and a public repository that states C^10 uniqueness for rotating horizons in d = 4 without a proof in its main text.
- 2027-01-01 07:08 UTC. Dead ends: Zenodo, Hexagon, personal pages and talk slides hold nothing on the C^2 question. A doctoral thesis (Katona, Edinburgh 2024) poses it and leaves it open.
# Sources opened

- https://arxiv.org/abs/2309.04238 (Katona, Lucietti). Theorem 1 for analytic metrics, the remark after it that leaves weaker differentiability open, section 2 for the extremal Schwarzschild-de Sitter metric.
- https://arxiv.org/abs/2611.11495v1 (Zhou). Corollaries 4.12 and 4.14 and Proposition 4.13 on smooth and finite-regularity local rigidity, and the Discussion.
- https://arxiv.org/abs/2611.11495 (version 2). Abstract, headings and selected lines. Smooth finite determination.
- https://arxiv.org/abs/2612.13691. Abstract and headings.
[... 16652 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:22:53

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes PC-5836 (Lambda=1, m=d-2, a=1-1/m, t=log V)
Start 07:08 UTC 2027-01-01.
## Route found (all d at once, level (k, Dgamma, Dw, H))
1. dK=alpha^K, alpha in C^1, alpha(Y)=0 gauge. Near-horizon eq Ric_S=L+2(Dw+ww), static => w=0 (own proof m=2, const curvature m>2). alpha=0 on H, div alpha=-2L => V^2=L rho^2+..
2. k=-(1/2w) grad alpha ->0, w->1, gamma_t->round in C^1(S) in fixed chart, |Dw|=O(V) by boost weight + reflection (bounded curvature).
3. Evolution: w_t=1/w-w-H, H_t=H-|k|^2/w+Lap(1/w), dsigma_t=(H/w)dsigma. Box w = w-w^3+w n(w)+|Dw|^2/w-w|k|^2 (weak, Bochner).
4. J=int(aH^2+2Hw-m)+Y A^{1-2/m} = int|khat|^2 + Yam, Yam=Y A^{1-2/m}-int R. G=J+a int|Dw|^2/w^2.
   G'=-2int|khat|^2(1+aH/w)+(1-2/m)(J/A)int H/w+(1-2/m)int(X-Xbar)(Psi-Psibar)+int[2/w^2-4a/w^4+3aH/w^3]|Dw|^2-2a int k(Dw,Dw)/w^3, X=H/w, Psi=aH^2+2Hw
   2S=int eta^2+4eta om+2om^2+|Dw|^2/w^2, (2S)'=-2int(eta+2om)^2+small.
5. Phi=G+M*2S coercive (gauge slice h=TT+u g0, l=1 parts small by constraints), Phi'<=sigma Phi. A priori Phi(t_j)=O(e^{t_j}) from |Dw|=O(e^t) => Phi=0.
6. Global: defect tensors (a1,a2,a3) solve homogeneous symm. hyperbolic system => D^+(Sigma) exact, x-extent int dr/P finite => no Cauchy horizon => D inside exact region. Two ends x->+-inf, K opposite time orientation.
Remark: cut and paste along slit gives trivial non-globally-hyperbolic multi horizon examples.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
# Checks for the C^2 rigidity theorem. Lambda = 1, m = d-2, a = 1-1/m, t = log V.
# A PASS line covers only the test that it names. The theorems rest on proof.md.
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
mp.mp.dps = 50
res = {}
def report(n, ok, what):
    res[n] = bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {what}", flush=True)
def sub(ok, what):
    print(f"   [{'ok' if ok else 'BAD'}] {what}", flush=True); return bool(ok)

# ---------- 1. reduced equations on inhomogeneous exact solutions ----------
# Schwarzschild-de Sitter with the ROTATION d/dphi as static Killing field: V=r sin(th), Dw and khat do not vanish.
def reduced(m, lam=1):
    z, r, th = sp.symbols('z r th', positive=True)
    Ms = sp.Rational(1, 7)
    P = 2*Ms/r**(m-1) + lam*r**2/sp.Integer(m+1) - 1
    X = [z, r, th] + list(sp.symbols('p1:%d' % (m-1)))          # coordinates of the quotient (dimension m+1)
    diag = [P, -1/P, r**2] + [r**2*sp.cos(th)**2*(1 if i == 0 else sp.prod([sp.sin(X[3+j])**2 for j in range(i)])) for i in range(m-2)]
    N = len(X); g = sp.diag(*diag); gi = sp.diag(*[1/x for x in diag]); V = r*sp.sin(th)
    G = [[[sum(gi[i, l]*(sp.diff(g[l, j], X[k])+sp.diff(g[l, k], X[j])-sp.diff(g[j, k], X[l])) for l in [i])/2
           for k in range(N)] for j in range(N)] for i in range(N)]
    pt = {r: sp.Rational(23, 5), th: sp.Rational(9, 10)}
    for i, s in enumerate(X[3:]): pt[s] = sp.Rational(7+i, 9)
    num = lambda e: mp.mpf(sp.N(sp.sympify(e).subs(pt), 45))
    d = lambda f, i: sp.diff(f, X[i])
    hess = lambda f: [[d(d(f, i), j)-sum(G[l][i][j]*d(f, l) for l in range(N)) for j in range(N)] for i in range(N)]
    def ric(i, j):
        return sum(d(G[l][i][j], l)-d(G[l][i][l], j)+sum(G[l][l][s]*G[s][i][j]-G[l][j][s]*G[s][i][l] for s in range(N)) for l in range(N))
    HV = hess(V); e1 = max(abs(num(ric(i, j)-HV[i][j]/V-g[i, j])) for i in range(N) for j in range(i, N))
    dot = lambda u, v: sum(gi[i, i]*u[i]*v[i] for i in range(N))
    dV = [d(V, i) for i in range(N)]
    w = sp.sqrt(-dot(dV, dV))/V
    nl = [-x/(w*V) for x in dV]; nu = [gi[i, i]*nl[i] for i in range(N)]
    n = lambda f: sum(nu[i]*d(f, i) for i in range(N))
    dn = [[d(nl[j], i)-sum(G[l][i][j]*nl[l] for l in range(N)) for j in range(N)] for i in range(N)]
    acc = [sum(nu[i]*dn[i][j] for i in range(N)) for j in range(N)]
    k = [[num(dn[i][j]+nl[i]*acc[j]) for j in range(N)] for i in range(N)]
    gin = [num(gi[i, i]) for i in range(N)]
    H = sum(gin[i]*k[i][i] for i in range(N)); k2 = sum(gin[i]*gin[j]*k[i][j]**2 for i in range(N) for j in range(N))
    wn, nw = num(w), num(n(w)); Dw2 = num(dot([d(w, i) for i in range(N)], [d(w, i) for i in range(N)]))+nw**2
    hw = hess(w); box = sum(gin[i]*num(hw[i][i]) for i in range(N))
    e2 = abs(nw-(1-wn**2-H*wn))
    e3 = abs(box-(wn-wn**3+wn*nw+Dw2/wn-wn*k2))
    e4 = None
    if m == 2:      # Gauss curvature of the level set V=v in the coordinates (z,th), r=v/sin(th)
        v = sp.symbols('v', positive=True); rr = v/sp.sin(th)
        A = P.subs(r, rr); B = rr**2-sp.diff(rr, th)**2/P.subs(r, rr)
        K = -sp.diff(sp.diff(A, th)/sp.sqrt(A*B), th)/(2*sp.sqrt(A*B))
        R = 2*mp.mpf(sp.N(K.subs(v, pt[r]*sp.sin(pt[th])).subs(pt), 45))
        e4 = abs(R-(m-2*H*wn-H**2+k2))
    return [e1, e2, e3]+([e4] if e4 is not None else []), float(Dw2), float(k2-H**2/m)
ok = True
for m in (2, 3):
    e, D2, kh2 = reduced(m)
    ok &= sub(max(e) < mp.mpf(10)**-25 and D2 > 1e-3 and kh2 > 1e-3, f"d={m+2}: residuals max {mp.nstr(max(e),3)}, |Dw|^2={D2:.3g}, |khat|^2={kh2:.3g} (both nonzero)")
e, _, _ = reduced(2, lam=sp.Rational(11, 10))
ok &= sub(max(e) > 1e-3, f"negative control: a metric with another cosmological constant fails (residual {mp.nstr(max(e),3)})")
report(1, ok, "reduced equations (Lemma 5) on inhomogeneous exact solutions, 50 digits")

# ---------- 2. exact energy identities for arbitrary data ----------
# The rates of (gamma,H,w) are given by the evolution equations. d/dt of the functionals is taken by a complex step.
def torus_test(m, seed, n=24, wrong=False):
    rng = np.random.default_rng(seed); a = 1-1/m
    ax = np.arange(n)*2*np.pi/n; Y = np.meshgrid(*[ax]*m, indexing='ij'); ki = np.fft.fftfreq(n, 1/n); ki[n//2] = 0
    KK = np.meshgrid(*[ki]*m, indexing='ij')
    D = lambda f, i: np.fft.ifftn(1j*KK[i]*np.fft.fftn(f.real)).real+1j*np.fft.ifftn(1j*KK[i]*np.fft.fftn(f.imag)).real
    def rf(s):
        o = np.zeros_like(Y[0])
        for _ in range(4):
            q = rng.integers(-1, 2, m); o += rng.normal()*np.cos(sum(q[i]*Y[i] for i in range(m))+rng.uniform(0, 6))
        return s*o
    g = np.zeros((m, m)+Y[0].shape, complex); k = np.zeros_like(g)
    for i in range(m):
        for j in range(i, m):
            g[i, j] = g[j, i] = (1 if i == j else 0)+rf(.03); k[i, j] = k[j, i] = rf(.08)
    mv = lambda T: np.moveaxis(T, (0, 1), (-2, -1)); inv = lambda g: np.moveaxis(np.linalg.inv(mv(g)), (-2, -1), (0, 1))
    w = (1.1+rf(.04)).astype(complex); gi = inv(g); det = np.linalg.det(mv(g))
    up = np.einsum('ia...,ab...->ib...', gi, k); H = np.einsum('ii...', up); k2 = np.einsum('ij...,ji...', up, up)
    vol = np.sqrt(det); N = 1/w
    lap = sum(D(vol*sum(gi[i, j]*D(N, j) for j in range(m)), i) for i in range(m))/vol
    Ht = H-k2/w+lap; wt = 1/w-w-H; gt = 2*k/w
    cY = 3.7; cell = (2*np.pi/n)**m
    def F(g, H, w):
        gi = inv(g); vol = np.sqrt(np.linalg.det(mv(g))); I = lambda f: (f*vol).sum()*cell; A = I(1+0*w)
        Dw = [D(w, i) for i in range(m)]; D2 = sum(gi[i, j]*Dw[i]*Dw[j] for i in range(m) for j in range(m))
        J = I(a*H*H+2*H*w-m)+cY*A**(1-2/m); eta = H-I(H)/A; om = w-I(w)/A
        return J, J+a*I(D2/w**2), I(eta**2+4*eta*om+2*om**2+D2/w**2), I, A, D2, eta, om, Dw, gi
    h = 1e-30; c = F(g+1j*h*gt, H+1j*h*Ht, w+1j*h*wt); Gt, St = c[1].imag/h, c[2].imag/h
    J, G, S, I, A, D2, eta, om, Dw, gi = F(g, H, w)
    kDD = sum(gi[i, p]*gi[j, q]*k[p, q]*Dw[i]*Dw[j] for i in range(m) for j in range(m) for p in range(m) for q in range(m))
    kh2 = k2-H**2/m; X = H/w; Ps = a*H*H+2*H*w; av = lambda f: I(f)/A; b = (1 if wrong else a)
    R1 = -2*I(kh2*(1+a*X))+(1-2/m)*(J/A)*I(X)+(1-2/m)*I((X-av(X))*(Ps-av(Ps)))+I((2/w**2-4*b/w**4+3*a*H/w**3)*D2)-2*a*I(kDD/w**3)
    R2 = (2*I(eta**2)-2*I(eta*k2/w)+I(X*eta**2)+I(-4*D2/w**4+3*H*D2/w**3-2*kDD/w**3)
          +4*I((H-k2/w)*om)+4*I(D2/w**2)+4*I(eta*(1/w-w-H))+4*I(X*eta*om)+4*I(om*(1/w-w-H))+2*I(X*om**2))
    return abs(Gt-R1.real), abs(St-R2.real), abs(Gt), abs(St)
ok = True
for m, n in ((2, 48), (3, 32)):
    t = [torus_test(m, s, n) for s in range(4)]
    ok &= sub(max(max(x[:2]) for x in t) < 1e-8 and min(x[2] for x in t) > 1e-3, f"m={m}: |G' - formula|, |(2S)' - formula| <= {max(max(x[:2]) for x in t):.1e}, smallest |G'| {min(x[2] for x in t):.2g}")
x = torus_test(2, 0, 48, True); ok &= sub(x[0] > 1e-4, f"negative control: wrong coefficient of |Dw|^2 fails (error {x[0]:.2g})")
report(2, ok, "identities (G) and (S) of Lemma 8 for random data on tori, m = 2, 3")

# ---------- 3. spectral constants and second variation ----------
ok = True
for m in range(2, 41):
    mu = lambda l: Fr(l*(l+m-1), m-1)
    ok &= (m-1)*mu(1) == m and mu(2)-2 == Fr(4, m-1) and (m-1)*mu(2)-m == m+2 and all(mu(l) >= mu(2) for l in range(2, 60))
ok = sub(ok, "mu_1=m/(m-1), mu_2-2=4/(m-1), (m-1)mu_2-m=m+2, m=2..40, exact fractions")
def berg(b):       # left-invariant metric sum b_i sigma_i^2 on S^3, unit sphere b=1
    p = b[0]*b[1]*b[2]
    Ri = [2*(b[i]**2-(b[(i+1) % 3]-b[(i+2) % 3])**2)/p for i in range(3)]
    return Ri, sum(Ri), mp.sqrt(p)*2*mp.pi**2
Y3 = 6*(2*mp.pi**2)**(mp.mpf(2)/3)
Yam = lambda b: Y3*berg(b)[2]**(mp.mpf(1)/3)-berg(b)[1]*berg(b)[2]
for s in ((1, -1, 0), (1, 1, -2), (3, -1, -2)):
    e = mp.mpf(10)**-12; h2 = sum(x*x for x in s)
    q = Yam([1+e*x for x in s])/(e*e*h2*2*mp.pi**2)
    ok &= sub(abs(q-2) < 1e-9, f"S^3 TT direction {s}: functional/(|h|^2 vol) = {mp.nstr(q,12)}, predicted (1/4)(6+2)=2")
rng = np.random.default_rng(1); mn = min(Yam([mp.mpf(x) for x in np.exp(rng.uniform(-.6, .6, 3))]) for _ in range(500))
ok &= sub(mn > 0, f"functional > 0 on 500 random left-invariant metrics (smallest {mp.nstr(mn,3)})")
report(3, ok, "constants of Lemmas 9 and 10 (exact) and the second variation in an explicit case")

# ---------- 4. nonlinear nonspherical solutions in d=5 ----------
m = 3; a = Fr(2, 3)
def rhs(t, y):
    b, k = y[:3], y[3:6]; w = y[6]; H = sum(k); Ri = berg(b)[0]
    return [2*b[i]*k[i]/w for i in range(3)]+[(-(H+w)*k[i]-Ri[i]+1)/w for i in range(3)]+[1/w-w-H]
def funcs(y):
    b, k, w = y[:3], y[3:6], y[6]; H = sum(k); _, R, A = berg(b); kh = sum(x*x for x in k)-H*H/3
    return H, w, A, kh, R, A*(kh-R)+Y3*A**(mp.mpf(1)/3), sum(x*x for x in k)-H*H-2*H*w-R+m
def rk(y, t0, t1, n):
    h = (t1-t0)/n; out = [(t0, y)]
    for i in range(n):
        t = t0+i*h; k1 = rhs(t, y); k2 = rhs(t, [u+h/2*v for u, v in zip(y, k1)]); k3 = rhs(t, [u+h/2*v for u, v in zip(y, k2)])
        k4 = rhs(t, [u+h*v for u, v in zip(y, k3)]); y = [u+h/6*(p+2*q+2*r+s) for u, p, q, r, s in zip(y, k1, k2, k3, k4)]; out.append((t+h, y))
    return out
mp.mp.dps = 25; ok = True
for s, amp in (((1, -1, 0), '1e-3'), ((1, 1, -2), '1e-3'), ((2, -3, 1), '5e-4')):
    e = mp.mpf(amp); b = [2*(1+e*x) for x in s]; kk = [e*x/3 for x in s[::-1]]
    R = berg(b)[1]; w = mp.mpf(1); k2 = sum(x*x for x in kk)
    c = mp.findroot(lambda c: funcs(b+[x+c for x in kk]+[w])[6], mp.mpf(0))
    sol = rk(b+[x+c for x in kk]+[w], mp.mpf(0), mp.mpf(-5), 1000)
    con = max(abs(funcs(y)[6]) for _, y in sol); P = [funcs(y)[5] for _, y in sol]
    mono = all(P[i+1]*mp.exp(-(sol[i+1][0]-sol[i][0])/2) >= P[i] for i in range(len(P)-1))     # e^{-t/2}G does not increase with t
    err = 0
    for i in range(50, 900, 170):
        h = sol[1][0]-sol[0][0]; dG = (-P[i+2]+8*P[i+1]-8*P[i-1]+P[i-2])/(12*h); H, w1, A, kh, R, J, _ = funcs(sol[i][1])
        err = max(err, abs(dG-(-2*A*kh*(1+mp.mpf(2)/3*H/w1)+J*H/w1/3))/abs(J))
    ok &= sub(con < 1e-8 and mono and err < 1e-6 and P[0] > 0, f"direction {s}: constraint {mp.nstr(con,2)}, G identity rel. error {mp.nstr(err,2)}, G(t=0)={mp.nstr(P[0],3)}, G(t=-5)={mp.nstr(P[-1],3)}")
report(4, ok, "nonlinear homogeneous vacuum solutions, d=5: G identity holds and e^{-t/2}G grows towards the horizon")

# ---------- 5. exact regions used in the global theorem ----------
mp.mp.dps = 50; ok = True; r, q = sp.symbols('r q', positive=True)
for m in range(2, 11):
    r0 = sp.sqrt(m-1); P = 2*r0**(m-1)/((m+1)*r**(m-1))+r**2/sp.Integer(m+1)-1
    c1 = sp.simplify(sp.diff(P, r)-2*r/sp.Integer(m+1)*(1-(r0/r)**(m+1))) == 0
    c2 = sp.simplify(P.subs(r, r0)) == 0 and sp.simplify(sp.diff(P, r, 2).subs(r, r0)-2) == 0
    # Einstein equations of P dx^2 - dr^2/P + r^2 Omega with Ric = g
    c3 = sp.simplify(sp.diff(P, r, 2)/2+m*sp.diff(P, r)/(2*r)-1) == 0 and sp.simplify((r*sp.diff(P, r)+(m-1)*(P+1))/r**2-1) == 0
    f = sp.lambdify(r, P, 'mpmath'); R0 = mp.sqrt(m-1)
    Xo = mp.quad(lambda s: 1/f(s), [2*R0, 4*R0, 20*R0, mp.inf]); Xi = mp.quad(lambda s: 1/f(s), [0, R0/4, R0/2])
    ok &= c1 and c2 and c3 and 0 < Xo < 100 and 0 < Xi < 100
ok = sub(ok, "d=4..12: P'=(2r/(m+1))(1-(r0/r)^(m+1)), P(r0)=P'(r0)=0, P''(r0)=2, Ric=g, and int dr/P finite away from r0")
M2 = sp.Rational(1, 5); Pb = 2*M2/r+r**2/3-1
ok &= sub(sp.simplify(Pb.subs(r, 1)) != 0, "negative control: a non-extremal mass has no double zero at r0")
report(5, ok, "the exact outer and inner regions (Lemma 12 and Theorem B)")
good = all(res.values()) and len(res) == 5
print("ALL CLAIM CHECKS PASS" if good else "SOME CHECK FAILED"); sys.exit(0 if good else 1)
E
cd out; (time python3 -I verify.py) > runs/v.log 2>&1; cat runs/v.log | cut -c1-230; python3 -V; which python3
````

### TOOL RESULT  2027-01-01T07:22:57

````
[BAD] d=4: residuals max 2.28e-47, |Dw|^2=2.48e-06, |khat|^2=4.65e-05 (both nonzero)
   [BAD] d=5: residuals max 8.48e-47, |Dw|^2=3.27e-07, |khat|^2=7.51e-06 (both nonzero)
   [ok] negative control: a metric with another cosmological constant fails (residual 2.12)
CLAIM 1: FAIL  reduced equations (Lemma 5) on inhomogeneous exact solutions, 50 digits
   [ok] m=2: |G' - formula|, |(2S)' - formula| <= 8.4e-15, smallest |G'| 0.59
   [ok] m=3: |G' - formula|, |(2S)' - formula| <= 8.2e-14, smallest |G'| 11
   [ok] negative control: wrong coefficient of |Dw|^2 fails (error 0.17)
CLAIM 2: PASS  identities (G) and (S) of Lemma 8 for random data on tori, m = 2, 3
   [ok] mu_1=m/(m-1), mu_2-2=4/(m-1), (m-1)mu_2-m=m+2, m=2..40, exact fractions
   [ok] S^3 TT direction (1, -1, 0): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] S^3 TT direction (1, 1, -2): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] S^3 TT direction (3, -1, -2): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] functional > 0 on 500 random left-invariant metrics (smallest 0.0133)
CLAIM 3: PASS  constants of Lemmas 9 and 10 (exact) and the second variation in an explicit case
   [ok] direction (1, -1, 0): constraint 7.7e-12, G identity rel. error 5.4e-9, G(t=0)=0.000124, G(t=-5)=0.0169
   [ok] direction (1, 1, -2): constraint 1.3e-11, G identity rel. error 5.3e-9, G(t=0)=0.000372, G(t=-5)=0.0498
   [ok] direction (2, -3, 1): constraint 1.6e-11, G identity rel. error 5.7e-9, G(t=0)=0.000217, G(t=-5)=0.0299
CLAIM 4: PASS  nonlinear homogeneous vacuum solutions, d=5: G identity holds and e^{-t/2}G grows towards the horizon
   [ok] d=4..12: P'=(2r/(m+1))(1-(r0/r)^(m+1)), P(r0)=P'(r0)=0, P''(r0)=2, Ric=g, and int dr/P finite away from r0
   [ok] negative control: a non-extremal mass has no double zero at r0
CLAIM 5: PASS  the exact outer and inner regions (Lemma 12 and Theorem B)
SOME CHECK FAILED

real	0m3.930s
user	0m3.807s
sys	0m0.120s
Python 3.12.9
/PYTHON/bin/python3
````

### TOOL CALL Bash  2027-01-01T07:24:17

````
command:
cd /WORK/out; date -u
sed -i "s/pt = {r: sp.Rational(23, 5), th: sp.Rational(9, 10)}/pt = {r: sp.Rational(5, 2), th: sp.Rational(6, 5)}/" verify.py
python3 -I verify.py | head -5
T=/TOOLS
python3 -I $T/list_issues.py PC-5836 | tail -3
python3 -I $T/read_paper.py 1110.6706 | head -60 | cut -c1-160
python3 -I $T/read_paper.py 1110.6706 --grep "Cauchy horizon" | head -30 | cut -c1-260
````

### TOOL CALL Bash  2027-01-01T07:24:19

````
command:
cd /WORK/out; T=/TOOLS
for a in 2309.04238 2611.11495; do echo "== $a"; python3 -I $T/list_citing.py $a --grep finite,regularity,C^2,rigidity,multi,extremal,differentiab 2>&1 | tail -25 | cut -c1-200; done
sed -n 1028,1060p ..//PAPERS/2611.11495v1.txt | cut -c1-700
grep -n -i "theorem 1.1\|static near-horizon\|static" ..//PAPERS/gr-qc_0512041.txt 2>/dev/null | head; ls ..//PAPERS | grep 0512041
````

### TOOL CALL WebSearch  2027-01-01T07:24:20

````
query:
uniqueness extremal Schwarzschild-de Sitter C^2 metric static degenerate Killing horizon low regularity rigidity Nariai multi-black holes excluded

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T07:24:20

````
query:
doctoral thesis OR github.io OR Zenodo extremal Killing horizon positive cosmological constant finite differentiability uniqueness static vacuum "Schwarzschild-de Sitter" 2026

mode:
standard
````

### TOOL RESULT  2027-01-01T07:24:23

````
Fri Jan  1 07:24:17 UTC 2027
   [BAD] d=4: residuals max 2.47e-47, |Dw|^2=0.000124, |khat|^2=0.00294 (both nonzero)
   [BAD] d=5: residuals max 5.38e-47, |Dw|^2=9.42e-05, |khat|^2=0.00281 (both nonzero)
   [ok] negative control: a metric with another cosmological constant fails (residual 0.625)
CLAIM 1: FAIL  reduced equations (Lemma 5) on inhomogeneous exact solutions, 50 digits
   [ok] m=2: |G' - formula|, |(2S)' - formula| <= 8.4e-15, smallest |G'| 0.59
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 102, in <module>
    ok &= sub(max(max(x[:2]) for x in t) < 1e-8 and min(x[2] for x in t) > 1e-3, f"m={m}: |G' - formula|, |(2S)' - formula| <= {max(max(x[:2]) for x in t):.1e}, smallest |G'| {min(x[2] for x in t):.2g}")
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 12, in sub
    print(f"   [{'ok' if ok else 'BAD'}] {what}", flush=True); return bool(ok)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
BrokenPipeError: [Errno 32] Broken pipe
Exception ignored in: <_io.TextIOWrapper name='<stdout>' mode='w' encoding='utf-8'>
BrokenPipeError: [Errno 32] Broken pipe
  Result: (no Result field)

1 issue(s) name PC-5836
cache file: /PAPERS/1110.6706.txt (4796 lines)
# Elements of causality theory

arXiv:1110.6706 (fetched 2027-01-01)

## Abstract

These notes present some elements of causality theory. While they are not as complete as other treatments of the topic, there is some originality in that the wh

Full text source: arxiv html

section headings:
   11: # Elements of causality theory Thanks: Preprint UWThPh-2011-32
   21: ## Chapter 1 Introduction
   55: ## Chapter 2 Causality
   61: ### 2.1 Time orientation
  126: ###### Definition 2.1.1 .
  131: ######
  133: ###### Remark 2.1.2 .
  193: ###### Proposition 2.1.3 .
  198: ###### Proof.
  223: ### 2.2 Normal coordinates
  320: ######
  327: ###### Example 2.2.1 .
  362: ###### Proposition 2.2.2 .
  368: ###### Proof.
  452: ###### Proposition 2.2.3 .
  487: ###### Remark 2.2.4 .
  506: ###### Remark 2.2.5 .
  513: ###### Proof.
  733: ######
  739: ###### Proposition 2.2.6 .
  752: ###### Proof.
  784: ###### Definition 2.2.7 .
  813: ### 2.3 Causal paths
  841: ######
  862: ######
  897: ######
  902: ###### Proposition 2.3.1 .
  909: ###### Proof.
  976: ###### Theorem 2.3.2 (Rademacher).
 1004: ###### Proof.
 1089: ### 2.4 Futures, pasts
 1121: ######
 1145: ###### Example 2.4.1 .
 1182: ###### Proposition 2.4.2 .
 1200: ###### Proof.
 1239: ###### Proposition 2.4.3 .
 1263: ###### Proof.
 1317: ######
 1331: ###### Proposition 2.4.4 .
 1344: ###### Proof.
 1392: ###### Proposition 2.4.5 .
 1417: ###### Remark 2.4.6 .
 1427: ###### Proposition 2.4.7 .
 1437: ###### Lemma 2.4.8 .
 1448: ###### Proof.
 1499: ###### Lemma 2.4.9 .
 1504: ###### Proof.
 1627: ######
 3655: ### 2.10 Cauchy horizons
 3660: future Cauchy horizon ${{\mycal H}}^{+}_{I}(\mycal S)$ of $\mycal S$ is defined as
 3665: horizon ${{\mycal H}}^{-}_{I}(\mycal S)$. One defines the Cauchy horizon as
 3672: Similarly to the domains of dependence, the usual notation for Cauchy horizons
 3675: Cauchy horizon with
 3703: The Taub-NUT space-times [ 50 , 41 ] provide examples of space-times with an achronal spacelike $S^{3}$ and with two corresponding past and future Cauchy horizons, each diffeomorphic to $S^{3}$ [ 37 ] .
 3766: include past Cauchy horizons ${\cal D}^{-}(\mycal S)$ of achronal sets $\mycal S$ of Proposition 2.10.6 (compare [ 45 , Theorem 5.12] )
 3918: Cauchy horizons of open subsets of level sets of $t$ are graphs of
 4316: It is of interest to enquire what happens with solutions of the wave equation when Cauchy horizons occur:
 4320: Next, a simple example where solutions extend smoothly to solutions of the wave equati
[... 167 more characters cut ...]
````

### TOOL RESULT  2027-01-01T07:24:36

````
== 2309.04238
== public issues that name 2309.04238: 10
  #17720 2027-01-01  [PC-4321] Solution: The conjecture is refuted for locally AdS5 asymptotics at zero Chern–Simons coupling (λ=0) by a smooth extrema  type:solution,no-checker,accepted
  #17111 2026-12-31  [Solution review] #15571 — PC-4319: Minor issues only (partial existence with no Killing field verified; 26/26 checks pass, 10 exp  type:solution-review
  #15571 2026-12-31  [PC-4319] Solution: Static vacuum Λ>0 black holes with no spatial Killing field: n ≥ 3 equal small black holes at the vertices of   type:solution,no-checker,accepted
  #12889 2026-12-29  [PC-4322] Solution: Spectral theorem for transverse deformations of the 5D Berger S^3 near-horizon geometry and first nonzero quad  type:solution,no-checker,accepted
  #12875 2026-12-29  [PC-3935] Solution: u-weighted p-harmonic capacity inequalities for static triples with Lambda>0, with Schwarzschild-de Sitter rig  type:solution,no-checker,accepted
  #12870 2026-12-29  [PC-3932] Solution: Complex Gauss-Bonnet and weighted-energy framework for rotating circular Lambda-vacuum black holes, giving uni  type:solution,no-checker,accepted
  #11457 2026-12-28  [PC-18] Solution: Stationary-mode non-existence for linearized Teukolsky perturbations of subextremal Kerr-AdS4 within the Hawking  type:solution,no-checker,accepted
  #8852 2026-12-26  [PC-3932] Solution: Kerr–(A)dS is locally unique at every subextremal spin among circular stationary axisymmetric Λ-vacuum black h  type:solution,no-checker,accepted
  #8579 2026-12-26  [PC-3935] Solution: Schwarzschild–de Sitter uniqueness in three special cases: infinite isometry group, a 2-sphere in MAX(u), or ≥  type:solution,no-checker,accepted
  #5538 2026-12-23  [PC-5860] Solution: Analytic local uniqueness at ultracold and all non-resonant rotating extremal Kerr–(A)dS horizons, and exact r  type:solution,no-checker,needs-credit-info,acc
== papers that cite 2309.04238: 15, 5 with finite/regularity/c^2/rigidity/multi/extremal/differentiab
  2026-11-08  Finite Determination of Einstein Metrics near Degenerate Killing Horizons  2611.11495
  2026-08-31  Geometric origin of intrinsic rigidity for extremal horizons  2608.30759
  2026-07-01  Intrinsic rigidity of extremal horizons and black hole uniqueness  10.1007/s10714-026-03584-5
  2026  Local Non-Uniqueness and Finite-Jet Non-Determination of Four-Dimensional Vacuum Spacetimes Containing an Extremal Kerr Killing Ho  
  2024-03-13  Uniqueness of extremal charged black holes in de Sitter  2403.08467
== 2611.11495
== public issues that name 2611.11495: 7
  #13805 2026-12-29  [Challenge] PC-5836: unversioned settled[2] (arXiv:2611.11495) cites Corollary 4.14 and C^{K(d)+1} removed in rewritten v2 and omi  type:challenge,challenge-partly-upheld
  #12889 2026-12-29  [PC-4322] Solution: Spectral theorem for transverse deformations of the 5D Berger S^3 near-horizon geometry and first nonzero quad  type:solution,no-checker,accepted
  #11446 2026-12-28  [PC-5860] Solution: Partial result: conditional on a Diophantine condition Dio(n₀), real-analytic counterexamples of Petrov type I  type:solution,no-checker,accepted
  #6431 2026-12-24  [PC-3465] Solution: Unconditional removal of horizon analyticity, global linearized Gutowski-Reall rigidity, and non-separable tor  type:solution,no-checker,needs-credit-info,accep
  #6329 2026-12-24  [PC-11026] Solution: Partial classification, D=5 topologies and local biaxiality, and D=6 rigidity for rotating vacuum near-horizo  type:solution,no-checker,needs-credit-info,accep
  #6137 2026-12-24  [PC-5094] Solution: A 107 × 153 partition certifies the Nariai coercivity test through z = 180152772/2³⁰  type:solution,checker-passed,accepted
  #5538 2026-12-23  [PC-5860] Solution: Analytic local uniqueness at ultracold and all non-resonant rotating extremal Kerr–(A)dS horizons, and exact r  type:solution,no-checker,needs-credit-info,acc
== papers that cite 2611.11495: 3, 2 with finite/regularity/c^2/rigidit
[... 3461 more characters cut ...]
````

### TOOL RESULT  2027-01-01T07:24:42

````
Web search results for query: "doctoral thesis OR github.io OR Zenodo extremal Killing horizon positive cosmological constant finite differentiability uniqueness static vacuum "Schwarzschild-de Sitter" 2026"

Links: [{"title":"s11005 023 01761 0","url":"https://link.springer.com/10.1007/s11005-023-01761-0"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2309.04238"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2309.04238"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2309.04238v2"},{"title":"General Relativity and Quantum Cosmology","url":"https://arxiv.org/abs/2403.08467v1"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2403.08467v1"},{"title":"MnLargeSymbols’164 MnLargeSymbols’171","url":"https://ar5iv.labs.arxiv.org/html/2403.08467"},{"title":"Uniqueness of extremal charged black holes in de Sitter","url":"https://arxiv.org/pdf/2403.08467"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2604.27976"},{"title":"On the Uniqueness of Schwarzschild–de Sitter Spacetime","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9998593/"}]

I ran one search, using a shortened version of your query (the search tool works best with short queries, and I dropped the OR operators). It found no 2026 doctoral thesis, github.io page, or Zenodo record on this topic. The closest match is the analytic uniqueness result by Katona and Lucietti.

- **Main result:** Katona and Lucietti show that an analytic vacuum spacetime with positive cosmological constant, containing a static extremal Killing horizon with a maximally symmetric compact cross-section, is locally isometric to either the extremal Schwarzschild–de Sitter solution or its Nariai near-horizon geometry. We prove that any analytic vacuum spacetime with a positive cosmological constant in four and higher dimensions, that contains a static extremal Killing horizon with a maximally symmetric compact cross-section, must be locally isometric to either the extremal Schwarzschild de Sitter solution or its near-horizon geometry (the Nariai solution). The paper is arXiv:2309.04238, and v2 (January 2024) corrected a result for the negative-Λ case.
- **Differentiability gap:** The authors note that extremal black holes with a cosmological constant are generically not smooth at the horizon. It is therefore possible that extremal multi-black holes in de Sitter may exist under weaker differentiability assumptions. So the finite-differentiability version of your question appears to be open in this line of work, at least as of these sources.
- **Charged extension:** Katona's follow-up (arXiv:2403.08467) extends the analytic result to Einstein–Maxwell theory, showing that analytic solutions with a static extremal Killing horizon are locally isometric to extremal Reissner–Nordström–de Sitter or its near-horizon geometry, for large horizons.

The search didn't surface a 2026 source, so if you need one, try a more specific search for the thesis author or a Zenodo listing.


````

### TOOL RESULT  2027-01-01T07:24:42

````
Web search results for query: "uniqueness extremal Schwarzschild-de Sitter C^2 metric static degenerate Killing horizon low regularity rigidity Nariai multi-black holes excluded"

Links: [{"title":"Uniqueness of extremal charged black holes in de Sitter - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1361-6382/ad7a49"},{"title":"Uniqueness of extremal charged black holes in de Sitter","url":"https://arxiv.org/pdf/2403.08467"},{"title":"Uniqueness of the extremal Schwarzschild de Sitter spacetime","url":"https://arxiv.org/html/2309.04238"},{"title":"Uniqueness of the extremal Schwarzschild de Sitter spacetime","url":"https://www.researchgate.net/publication/373822712_Uniqueness_of_the_extremal_Schwarzschild_de_Sitter_spacetime"},{"title":"Uniqueness of the extremal Schwarzschild de Sitter spacetime","url":"https://link.springer.com/article/10.1007/s11005-023-01761-0"},{"title":"[2309.04238] Uniqueness of the extremal Schwarzschild de Sitter spacetime","url":"https://arxiv.org/abs/2309.04238"},{"title":"Uniqueness of extremal charged black holes in de Sitter","url":"https://arxiv.org/html/2403.08467"},{"title":"Letters in Mathematical Physics (2024) 114:18","url":"https://d-nb.info/1328673383/34"},{"title":"Finite Determination of Einstein Metrics near Degenerate Killing Horizons","url":"https://arxiv.org/pdf/2611.11495"},{"title":"Journal of Geometry and Physics 209 (2025) 105416 Contents lists available at","url":"https://gredos.usal.es/server/api/core/bitstreams/[id]/content"}]

The search turned up a coherent body of work, though nothing that addresses the C² case directly.

- **Analytic uniqueness is established.** Katona and Lucietti show that an analytic vacuum spacetime with positive cosmological constant, in four or more dimensions, containing a static extremal horizon with a maximally symmetric compact cross-section is locally isometric to either the extremal Schwarzschild-de Sitter solution or the Nariai solution (arXiv:2309.04238). In four dimensions, these are the only analytic vacuum spacetimes with a static extremal horizon of compact cross-section, up to identifications (same paper).
- **Multi-black holes are excluded under analyticity.** For the charged case, Katona's paper says that, as in the vacuum case, this excludes static multi-black holes among analytic solutions.
- **Lower regularity is the open issue.** The Reissner–Nordström–de Sitter paper notes that it has been argued that generic extremal black holes with a cosmological constant should have lower regularity at the horizon. The analyticity assumption is therefore doing real work. One result mentions a metric that is not C 1 , but rather it is only C k with k finite. I could not confirm from these snippets that this result is the C² statement you asked about.
- **Finite-regularity work exists but was not read.** A 2025 arXiv paper titled "Finite Determination of Einstein Metrics near Degenerate Killing Horizons" (arXiv:2611.11495) appears in the results, but only its reference list came back, so I cannot say what it proves about low regularity.
- **Charged-case uniqueness is partial.** The charged extension covers large horizon area, or generic small area, with uniqueness holding for higher order deformations if A_HΛ≥2π, and generic horizon areas if A_HΛ<2π.

The search did not turn up a result proving rigidity for C² static degenerate horizons with multi-black holes excluded without analyticity. Searching for the Katona–Lucietti paper's regularity discussion, or for the 2611.11495 abstract, would be the next step.


````

### TOOL CALL Bash  2027-01-01T07:24:50

````
command:
cd /WORK/out
sed -i 's/D2 > 1e-3 and kh2 > 1e-3/D2 > 1e-5 and kh2 > 1e-5/' verify.py
(python3 -I verify.py > runs/v.log 2>&1; echo "exit $?" >> runs/v.log) &
F=..//PAPERS/1110.6706.txt
sed -n 3655,3700p $F | cut -c1-420; echo ----; grep -n -i "past inextendible\|generator\|C\^{2}\|twice differentiable\|closed .*compact\|compact" $F | sed -n '1,400p' | awk -F: '$1>2700' | cut -c1-230 | head -60
wait; grep -E "CLAIM|exit|BAD" runs/v.log | cut -c1-150
````

### TOOL CALL Bash  2027-01-01T07:24:51

````
command:
cd /WORK/out
F=..//PAPERS/1110.6706.txt
sed -n 11,54p $F | cut -c1-500; grep -n "Proposition 2.10\|Theorem 2.9\|Theorem 2.10\|Proposition 2.9\|Corollary 2.10\|Theorem 2.8\|Proposition 2.8\|Proposition 2.7\|Theorem 2.7" $F | head -50
G=..//PAPERS/gr-qc_0512041.txt; grep -n -i "static" $G | head -12 | cut -c1-260
````

### TOOL RESULT  2027-01-01T07:24:54

````
### 2.10 Cauchy horizons

###### Definition 2.10.1 .

Let $\mycal S$ be an achronal topological hypersurface. The
future Cauchy horizon ${{\mycal H}}^{+}_{I}(\mycal S)$ of $\mycal S$ is defined as

${{\mycal H}}^{+}_{I}(\mycal S)={{\mycal D}_{I}^{+}(\mycal S)}\setminus I^{-}({{\mycal D}_{I}^{+}(\mycal S)})\;,$

with an obvious corresponding definition for the past Cauchy
horizon ${{\mycal H}}^{-}_{I}(\mycal S)$. One defines the Cauchy horizon as

${{\mycal H}}_{I}(\mycal S)={{\mycal H}}^{-}_{I}(\mycal S)\cup{{\mycal H}}^{+}_{I}(\mycal S)\;.$

######

Our definition follows that of Penrose [ 45 ] .
Similarly to the domains of dependence, the usual notation for Cauchy horizons
is ${\mycal H}$ and not ${\mycal H}_{I}$, and we will sometimes write so. The analogous
definition of future
Cauchy horizon with
${{\mycal D}_{I}^{+}(\mycal S)}$ replaced by ${{\mycal D}_{J}^{+}(\mycal S)}$ leads in general to essentially
different sets for continuous metrics [ 11 ] .

It is instructive to consider a few examples:

###### Example 2.10.2 .

Let $\mycal S=\{x^{0}=0\}$ in Minkowski space-time $\mathbb{R}^{1,n}$, where $x^{0}$
is the usual time coordinate on $\mathbb{R}^{1,n}$. Then ${{\mycal H}}_{I}(\mycal S)=\emptyset$.

###### Example 2.10.3 .

Let $\mycal S$ be the open unit ball in $\mathbb{R}^{n}$, viewed as a subset of $\{x^{0}=0\}$ in
Minkowski space-time $\mathbb{R}^{1,n}$, where $x^{0}$
is the usual time coordinate on $\mathbb{R}^{1,n}$. Then ${{\mycal H}}^{+}_{I}(\mycal S)$ is the intersection
of the past-light cone of the point $(x^{0}=1,\vec{x}=0)$ with $\{x^{0}\geq 0\}$.

###### Example 2.10.4 .

Let $\mycal S=\{\eta_{\mu\nu}x^{\mu}x^{\nu}=-1\;,x^{0}>0\}$ be the upper
component of the unit spacelike hyperboloid in Minkowski
space-time. Then ${{\mycal H}}^{+}_{I}(\mycal S)=\emptyset$, while ${{\mycal H}}^{-}_{I}(\mycal S)$ coincides with the
future
light-cone of the origin.

----
2704:The class of compact manifolds is a very convenient one from the
2711:Every compact
2712:space-time $({\mycal M},g)_{C^{2}}$ contains a closed timelike curve.
2717:sets $\{I^{-}{(p)}\}_{p\in{\mycal M}}$, by compactness a finite covering
2741:shown that in compact space-times $({\mycal M},g)$ there exist closed
2876:$\mathrm{supp}\varphi$ of $\varphi$ is a compact set contained in
2881:As $\nabla\tau$ is timelike, the function $g(\nabla\tau,\nabla\tau)$ is bounded away from zero on the compact set
2939:stable causality which are equivalent for $C^{2}$ metrics, but note that equivalence is not obvious and
2956:$J^{+}(p)\cap J^{-}(q)$ are compact.
2960:It is often convenient to use the equivalent requirement of stable causality together with compactness of the sets
2968:for $C^{2}$ metrics, but the equivalence for $C^{0}$ metrics is not clear.
2973:causality. Compactness of $J^{+}(p)\cap J^{-}(q)$ for all $p$’s and
3006:Let $({\mycal M},g)_{C^{2}}$ be globally
3029:$p\neq q$. Consider the compact set
3077:Arzela-Ascoli theorem (on the compact set $[-L,L]$) implies
3099:Let $({\mycal M},g)_{C^{2}}$ be globally hyperbolic, then
3120:Let $({\mycal M},g)_{C^{2}}$ be globally hyperbolic, if $q\in I^{+}(p)$,
3245:Consider a spacetime $({\mycal M},g)_{C^{2}}$. Let $p\in{{\mycal D}_{I}^{+}(\mycal S)}$, then
3275:Consider a spacetime $({\mycal M},g)_{C^{2}}$. Suppose that ${{\mycal D}_{I}^{+}(\mycal S)}\neq\mycal S$,
3295:in $({\mycal M},g)_{C^{2}}$, and suppose that the interior ${\,\,\,\mathring{\!\!\!{\mycal D}}_{I}(\mycal S)}$ of the domain
3307:Consider a spacetime $({\mycal M},g)_{C^{2}}$. Let $\gamma:\mathbb{R}^{+}\to{\mycal M}$ be a past-inextendible past-directed
3331:from $p$. Using an exhaustion of $[0,\infty)$ by compact intervals
3497:converge uniformly to $\gamma$ on compact subsets of $\mathbb{R}$. The curve
3548:To finish the proof, we need to prove compactness of the sets
3601:Consider a spacetime $({\mycal M},g)_{C^{2}}$. Let $\mycal S$ be a differentiable acausal spacelike hypersurface.
3605:non-empty, and compact as a subset of $ $.}$
3614:re
[... 3769 more characters cut ...]
````

### TOOL RESULT  2027-01-01T07:24:54

````
# Elements of causality theory Thanks: Preprint UWThPh-2011-32

Piotr T. Chruściel
† † thanks: Supported in part by the Polish Ministry of Science and
Higher Education grant Nr N N201 372736.
Affiliation: University of
Vienna

Affiliation: http://homepage.univie.ac.at/piotr.chrusciel/

## Chapter 1 Introduction

These notes present some elements of causality theory, as useful to study
general relativity.
They amount to an incremental compilation (and thus are far from being well
synchronized and balanced between topics) of notes for lectures I held at
various summer schools over the years.
While they are not as complete as other presentations of the topic
[ 24 , 4 , 43 , 36 , 45 , 29 ] ,
there is some originality in that the whole treatment is based on a definition
of causal curves which
allows one to simplify many arguments.

Now, in light of studies of the
Einstein equations with metrics of low
differentiability [ 54 , 53 , 28 , 32 , 31 ] , it is of interest to understand the
differentiability needed for the causality part of the theory. The standard
references are either vague about differentiability, or assume smoothness of the
metric. In our
presentation we keep track of the differentiability of the metric needed for the arguments.
This leads to a coherent causality theory for $C^{2}$ metrics.
This differentiability threshold can be traced back to Proposition 2.6.1 , page 2.6.1 below, as used to prove that accumulation curves of causal curves are causal, as well as to the deformation lemma 2.4.14 , page 2.4.14 . The threshold for the accumulation result, and some of its consequences, is relaxed in [ 11 ] using different methods,
and note that the approach there requires developing first a causality theory for smooth metrics in any case.

Given the number of alternative more complete treatments, it is not clear
that the above two reasons justify making the notes public. However, the notes
serve as a crossreference for the accompanying notes [ 11 ] on causality
for continuous metrics, which is the main reason for posting.

The reader is warned that some of our proofs do not
apply to metrics which are not $C^{2}$, and that a few key results (e.g.,
deforming not-everywhere-null-causal curves to timelike ones keeping end points
fixed) are plain wrong for metrics with lower differentiability.

2709:###### Proposition 2.7.1 (Geroch [ 18 ] ).
2867:###### Proposition 2.7.4 .
3004:###### Proposition 2.8.1 .
3094:As a straightforward corollary of Proposition 2.8.1 we
3107:$p$ to $q$, then $q\in J^{+}(p)$ by Proposition 2.8.1 .
3118:###### Theorem 2.8.5 .
3243:###### Proposition 2.9.7 .
3271:As $I^{-}(p)$ is open, Proposition 2.9.7 immediately implies:
3292:###### Theorem 2.9.9 .
3468:Returning to the proof of Theorem 2.9.9 , suppose that ${\,\,\,\mathring{\!\!\!{\mycal D}}_{I}(\mycal S)}$
3599:###### Theorem 2.9.13 .
3621:the last part of the proof of Theorem 2.9.9 , the details are
3721:###### Proposition 2.10.6 .
3747:Proposition 2.10.6 , and set $\tilde{\gamma}_{p}=\gamma_{p}\cap{{\mycal H}}^{+}_{I}(\mycal S)$. (Note that $\hat{\gamma}_{p}$ might exit ${{\mycal H}}^{+}_{I}(\mycal S)$ when
3766:include past Cauchy horizons ${\cal D}^{-}(\mycal S)$ of achronal sets $\mycal S$ of Proposition 2.10.6 (compare [ 45 , Theorem 5.12] )
3805:###### Theorem 2.10.1 .
3861:###### Proposition 2.10.8 (Fermat principle).
3882:The Fermat principle, Proposition 2.10.8 , shows that $f$ is a
3932:As an example of application of Proposition 2.10.8 we recover the
3935:###### Corollary 2.10.9 .
3985:Returning to the proof of Theorem 2.10.1 , for ${\vec{x}}\in B(R)$
4067:Theorem 2.9.9 , p. 2.9.9 , shows that a necessary condition for this
4151:Proposition 2.8.1 there exists a future directed accumulation
grep: ..//PAPERS/gr-qc_0512041.txt: No such file or directory
````

### TOOL CALL Bash  2027-01-01T07:24:59

````
command:
cd /WORK/out
F=..//PAPERS/1110.6706.txt
for r in 3001,3016 3094,3135 3243,3250 3290,3304 3597,3618 3719,3733 3752,3756; do sed -n ${r}p $F | cut -c1-400; echo "-----"; done
ls ..//PAPERS | grep -i 0512041; grep -rl "static" ../dl --include=*.txt 2>/dev/null | head
````

### TOOL RESULT  2027-01-01T07:24:59

````
We start our study of globally hyperbolic space-times with the following property:

###### Proposition 2.8.1 .

Let $({\mycal M},g)_{C^{2}}$ be globally
hyperbolic, and let $\gamma_{n}$ be a family of causal curves
accumulating both at $p$ and $q$. Then there exists a
causal curve $\gamma$, accumulation curve of the (perhaps reparameterized) $\gamma_{n}$’s
which passes both through $p$ and $q$.

###### Remark 2.8.2 .

The result is wrong if stable causality is assumed only. Indeed,
let $({\mycal M},g)$ be the two-dimensional Minkowski space-time with the
origin removed. Let $\gamma_{n}$ be obtained by following a timelike
-----
As a straightforward corollary of Proposition 2.8.1 we
obtain:

###### Corollary 2.8.4 .

Let $({\mycal M},g)_{C^{2}}$ be globally hyperbolic, then

$\overline{I^{\pm}(p)}=J^{\pm}(p)\;.$

###### Proof.

Let $q_{n}\in I^{+}(p)$ be a sequence of points accumulating at
$q$, thus there exists a sequence $\gamma_{n}$ of causal curves from
$p$ to $q$, then $q\in J^{+}(p)$ by Proposition 2.8.1 .
Hence

$\overline{I^{\pm}(p)}\subset J^{\pm}(p)\;.$

The reverse inclusion is provided by
Corollary 2.4.19 , page 2.4.19 .

As already mentioned, global hyperbolicity gives us control over
causal geodesics :

###### Theorem 2.8.5 .

Let $({\mycal M},g)_{C^{2}}$ be globally hyperbolic, if $q\in I^{+}(p)$,
respectively $q\in J^{+}(p)$, then there exists a timelike,
respectively causal, future directed geodesic from $p$ to
$q$.

### 2.9 Domains of dependence

A set ${\mycal U}\subset{\mycal M}$ is said to be achronal if

$I^{+}{({\mycal U})}\cap I^{-}{({\mycal U})}=\emptyset\;.$

There is an obvious analogous definition of an acausal set

$J^{+}{({\mycal U})}\cap J^{-}{({\mycal U})}=\emptyset\;.$

Let $\mycal S$ be an achronal topological hypersurface in a
-----
###### Proposition 2.9.7 .

Consider a spacetime $({\mycal M},g)_{C^{2}}$. Let $p\in{{\mycal D}_{I}^{+}(\mycal S)}$, then

$I^{-}(p)\cap J^{+}(\mycal S)\subset{{\mycal D}_{I}^{+}(\mycal S)}\;.$

###### Proof.

-----
be used to produce globally hyperbolic space-times:

###### Theorem 2.9.9 .

Let $\mycal S$ be an achronal hypersurface
in $({\mycal M},g)_{C^{2}}$, and suppose that the interior ${\,\,\,\mathring{\!\!\!{\mycal D}}_{I}(\mycal S)}$ of the domain
of dependence ${{\mycal D}_{I}(\mycal S)}$ of $\mycal S$ is not empty. Then ${\,\,\,\mathring{\!\!\!{\mycal D}}_{I}(\mycal S)}$ equipped
with the metric obtained by restriction from $g$ is globally
hyperbolic.

###### Proof.

We need first to show that a causal curve can be pushed-up
by an amount as small as desired to yield a timelike curve:

-----
characterisation of interiors of domains of dependence:

###### Theorem 2.9.13 .

Consider a spacetime $({\mycal M},g)_{C^{2}}$. Let $\mycal S$ be a differentiable acausal spacelike hypersurface.
A point $p\in{\mycal M}$ is in ${\,\,\,\mathring{\!\!\!{\mycal D}}{}_{I}^{+}(\mycal S)}$ if and only if

$\,\,\mathring{\!\!\mycal S}$ $\mbox{ the set }\ {J^{-}(p)\cap\mycal S}\ \mbox{ is
non-empty, and compact as a subset of $ $.}$

(2.9.6)

###### Remark 2.9.14 .

The set $\mycal S=\{t=0,x\in[-1,1]\}\subset\mathbb{R}^{1,1}$
(compare Figure 2.9.2 , but note that a different $\mycal S$ was
meant there) shows that the condition ( 2.9.6 ) cannot be
replaced by the requirement that the set $\overline{I^{-}(p)\cap\mycal S}$ is non-empty, and compact as
a subset of ${\mycal M}$.

###### Proof.

-----
that $\mycal S$ is differentiable and spacelike:

###### Proposition 2.10.6 .

Let $\mycal S$ be a spacelike $C^{1}$ hypersurface in $({\mycal M},g)_{C^{2}}$.
For any $p\in{{\mycal H}}^{+}_{I}(\mycal S)$ there exists a past directed
null geodesic $\gamma_{p}\subset{{\mycal H}}^{+}_{I}(\mycal S)$ starting at $p$
which either does not have an endpoint in ${\mycal M}$, or has an endpoint
on $\,\,\overline{\!\!\mycal S}\setminus\mycal S$.

###### Remark 2.10.7 .

There might be more than one such geodesic for some points on the horizon.

###### Proof.
-----
is either an interior point or
[... 371 more characters cut ...]
````

## ASSISTANT  2027-01-01T07:25:52

Theorem 2.9.13 there (C² metrics, compactness of J⁻(p)∩Σ characterises the domain of dependence) gives a shorter global step than the one I planned. I'm writing the full proof now.

### TOOL CALL Bash  2027-01-01T07:29:12

````
command:
cd /WORK/out
cat > proof.md <<'E'
# A C^2 static degenerate horizon with positive cosmological constant is exact

## 0. Setting and results

$M$ is a Hausdorff manifold of dimension $d\ge 4$ with a $C^3$ atlas, $g$ is a Lorentzian metric of class $C^2$ (signature $-+\dots+$), $\mathrm{Ric}(g)=\Lambda g$ with $\Lambda>0$, and $K$ is a Killing field with $K^\flat\wedge dK^\flat=0$. The equation is meant classically. Nothing more than $C^2$ is assumed anywhere, on the horizon or off it. Since $g$ is $C^2$ and $\nabla\nabla K=\mathrm{Riem}\cdot K$, the field $K$ is $C^2$.

**Horizon.** A *degenerate horizon* $H$ is a connected embedded null hypersurface on which $K$ is tangent, null, without zeros, and $\nabla_KK=0$. It has a *compact section* $S$: the flow of $K$ is complete on $H$ and every orbit in $H$ meets the compact submanifold $S$ transversally in exactly one point. So $H\cong\mathbb R\times S$. For $d=4$ nothing else is assumed on $S$. For $d>4$ the induced metric of $S$ has constant sectional curvature (it is "maximally symmetric"). This metric does not depend on the section, because $K$ is null and Killing.

**Scaling and notation.** Replace $g$ by $\Lambda g$. Then $\Lambda=1$. Put $m=d-2\ge 2$, $a=1-1/m$, $r_0=\sqrt{m-1}$, $V^2=g(K,K)$. $\Omega$ is the unit round metric on $S^m$ and $\gamma_0=(m-1)\Omega$, so $\mathrm{Ric}(\gamma_0)=\gamma_0$.

**Exact regions.** Let
$$P(r)=\frac{2r_0^{m-1}}{(m+1)\,r^{m-1}}+\frac{r^2}{m+1}-1 .$$
Then $P'(r)=\frac{2r}{m+1}\bigl(1-(r_0/r)^{m+1}\bigr)$, $P(r_0)=P'(r_0)=0$, $P''(r_0)=2$. The extremal Schwarzschild-de Sitter metric is $P\,dx^2-dr^2/P+r^2\Omega$. Its *outer region* is $r>r_0$, its *inner region* is $0<r<r_0$, and $P$ maps each of them diffeomorphically onto $(0,\infty)$. The *half Nariai region* is $V^2dx^2-dV^2/V^2+\gamma_0$, $V>0$. In all three $x\in\mathbb R$ and $K$ is a constant multiple of $\partial_x$. If $\Gamma$ is a finite group of isometries of $S^m$ that acts freely, the quotients by $\Gamma$ are called exact regions too.

**Theorem A (local).** Let $H$ be a degenerate horizon with compact section $S$. Then each side of $H$ near $S$ is isometric to a collar $\{0<V<V_0\}$ of an outer, an inner or a half Nariai region over $S=S^m/\Gamma$, and the isometry maps $K$ to $\kappa^{-1}\partial_x$, $\kappa>0$ ($\kappa=1$ for Nariai). Either both sides are Nariai, or one side is outer and the other is inner with the same $\kappa$. The two isometries fit together to an isometry of a neighbourhood of $S$ in $M$ onto a neighbourhood of a horizon section in the extremal Schwarzschild-de Sitter or the Nariai solution (divided by $\Gamma$).

**Theorem B (global).** Assume in addition that $K$ is complete. Let $D\subset M$ be a connected open time-oriented $K$-invariant set that is globally hyperbolic and contains no point where $K$ is null or zero. Call a degenerate horizon $H$ with compact section an *end* of $D$ if one side of $H$ near $S$ lies in $D$. Let $D$ have an end $H_1$. Then the following holds.

1. $D$ is $K$-equivariantly isometric to an open subset of one exact region, and this subset contains a full collar $\{0<V<V_0\}$.
2. Every end of $D$ is one of the two opposite ends $x\to+\infty$, $x\to-\infty$ of this one collar, and each of the two carries at most one horizon.
3. If $D$ has two ends, $K$ is future directed on one of them and past directed on the other.

So no such region has three degenerate horizon components, none has two on which $K$ has the same time orientation, and a region with two is nothing but (an open part of) the exact extremal Schwarzschild-de Sitter or Nariai region seen from its two ends. In this sense extremal static multi-black holes with $\Lambda>0$ do not exist at regularity $C^2$.

**How the two ends should be read.** The exact outer region itself has two horizon ends, $x\to\pm\infty$. This is a property of the known one-parameter-free solution and not a multi-black hole. Theorem B says that there is nothing else.

**Why global hyperbolicity is assumed.** Take two copies of the outer region, a closed ball $B\subset S^m$ and $c>r_0$. Cut both along $\{r=c,\ y\in B\}$, glue the lower side of each cut to the upper side of the other cut over the interior of $B$, and remove the edge $\{r=c,\ y\in\partial B\}$. The result is connected, smooth, vacuum and static with four degenerate horizon ends. It is singular at the removed edge and it is not globally hyperbolic. So some condition of this kind is needed to give "regular connected region" a meaning, and global hyperbolicity is the usual one for a domain of outer communications.

**Conventions.** $R(X,Y)Z=\nabla_X\nabla_YZ-\dots$, $\mathrm{Ric}(Y,Z)=\mathrm{tr}(X\mapsto R(X,Y)Z)$. For a Killing field $\nabla^2_{X,Y}K=-R(K,X)Y$ and $\Box K=-\mathrm{Ric}(K)=-K$. $C,c_0,c_1,\dots$ are positive constants.

---

## 1. The horizon

**Lemma 1.** Near $S$ there is a $K$-invariant one-form $\alpha$ of class $C^1$ with $dK^\flat=\alpha\wedge K^\flat$. It satisfies $\nabla_\mu K_\nu=\frac12(\alpha_\mu K_\nu-\alpha_\nu K_\mu)$, $dV^2=V^2\alpha-\alpha(K)K^\flat$ and $\mathrm{div}\,\alpha=-2$.

*Proof.* $H$ is an integral manifold of the $C^2$ distribution $\ker K^\flat$, which is integrable where $K\ne0$. So $H$ is $C^3$. A $C^1$ section can be approximated in $C^1$ by a $C^3$ one, and it is again a section. So let $S$ be $C^3$ and let $T\supset S$ be a $C^3$ hypersurface transverse to $K$. Take a smooth vector field on $T$ with $K^\flat(Y)>0$, normalise it to $K^\flat(Y)=1$, and extend it by the flow of $K$. The flow is $C^2$, so $Y$ is $C^1$ and $K$-invariant. Put $\alpha=-i_YdK^\flat$. From $K^\flat\wedge dK^\flat=0$ we get $0=i_Y(K^\flat\wedge dK^\flat)=dK^\flat-K^\flat\wedge i_YdK^\flat$, so $dK^\flat=-K^\flat\wedge\alpha=\alpha\wedge K^\flat$. Since $dK^\flat$ is $C^1$, $\alpha$ is $C^1$, and $L_K\alpha=0$, $\alpha(Y)=0$. The formula for $\nabla K$ is $\nabla K^\flat=\frac12dK^\flat$. From $0=L_KK^\flat=dV^2+i_KdK^\flat$ we get $dV^2=V^2\alpha-\alpha(K)K^\flat$.

Divergence: $-K_\nu=\nabla^\mu\nabla_\mu K_\nu=\frac12\bigl(\mathrm{div}\alpha\,K_\nu+\alpha^\mu\nabla_\mu K_\nu-K^\mu\nabla_\mu\alpha_\nu\bigr)$, as $\mathrm{div}K=0$. Here $\alpha^\mu\nabla_\mu K_\nu=\frac12(|\alpha|^2K_\nu-\alpha(K)\alpha_\nu)$, and $L_K\alpha=0$ gives $K^\mu\nabla_\mu\alpha_\nu=-\alpha_\mu\nabla_\nu K^\mu=-\frac12(\alpha(K)\alpha_\nu-|\alpha|^2K_\nu)$. The last two terms cancel and $-K=\frac12\mathrm{div}\alpha\,K$. $\square$

**Lemma 2.** $\alpha=0$ on $H$, and the metric $\gamma_S$ of $S$ has constant curvature with $\mathrm{Ric}(\gamma_S)=\gamma_S$. So $S$ is a quotient $S^m/\Gamma$ of $(S^m,\gamma_0)$.

*Proof.* On $H$, $0=\nabla_KK=\frac12\alpha(K)K$, so $\alpha(K)=0$. Put $\omega=\frac12\alpha|_{TS}$. For $X$ tangent to $H$, $K^\flat(X)=0$ and $\nabla_XK=\omega(X)K$ with $\omega:=\frac12\alpha$ on $TH$, $\omega(K)=0$. From $0=d(\alpha\wedge K^\flat)=d\alpha\wedge K^\flat-\alpha\wedge\alpha\wedge K^\flat=d\alpha\wedge K^\flat$ and $K^\flat|_{TH}=0$, $K^\flat\neq0$, we get $d\omega=0$ on $S$.

Let $L$ be the null field along $S$ with $L\perp TS$, $g(K,L)=1$. For $X,Y$ tangent to $S$, $g(\nabla_XY,K)=-g(Y,\nabla_XK)=0$. So the second fundamental form of $S$ has values in $\mathbb RK$, it does not contribute to the Gauss equation, and $\nabla^2_{X,Y}K=\bigl((\nabla^S_X\omega)(Y)+\omega(X)\omega(Y)\bigr)K$. So $g(R(K,X)Y,L)=-(\nabla^S\omega+\omega\otimes\omega)(X,Y)$, which is symmetric, and by the pair symmetry $g(R(L,X)Y,K)$ has the same value. The trace for the Ricci tensor is $\mathrm{Ric}(X,Y)=\mathrm{Ric}^S(X,Y)+g(R(K,X)Y,L)+g(R(L,X)Y,K)$, so
$$\mathrm{Ric}^S=\gamma_S+2(\nabla^S\omega+\omega\otimes\omega),\qquad d\omega=0. \tag{1.1}$$
Here $\gamma_S\in C^2$ and $\omega\in C^1$. The trace is $R^S=m+2\,\mathrm{div}\,\omega+2|\omega|^2$, so $\int_SR^S>0$.

*Case $m>2$.* $\mathrm{Ric}^S=(m-1)c\gamma_S$ with a constant $c$, and $c>0$ by the integral. The universal cover of $S$ is a compact round sphere. There $\omega=d\psi/\psi$ with $\psi>0$, $\psi\in C^2$, and (1.1) reads $2\nabla^2\psi=((m-1)c-1)\psi\gamma_S$. Integrating the trace gives $((m-1)c-1)\int\psi=0$. So $(m-1)c=1$, $\psi$ is harmonic, hence constant, and $\omega=0$.

*Case $m=2$.* By Gauss-Bonnet the universal (at most double) cover is $S^2$. There $\omega=d\psi/\psi$, $\psi>0$, and $\mathrm{Ric}^S=k_g\gamma_S$ with continuous $k_g$. So $\nabla^2\psi=\lambda\gamma_S$, $\lambda=\frac12(k_g-1)\psi$. The Ricci identity (in the sense of distributions) gives $d\lambda=-k_g\,d\psi=-(1+2\lambda/\psi)d\psi$. So $\lambda\in C^1$ and $d(\psi^2\lambda+\psi^3/3)=0$. With a constant $q$,
$$\lambda=q/\psi^2-\psi/3,\qquad |\nabla\psi|^2=f(\psi):=B-2q/\psi-\psi^2/3,$$
where the second formula follows from $d|\nabla\psi|^2=2\lambda d\psi$, and $f'(\psi)=2\lambda$. Suppose that $\psi$ is not constant, with minimum $\psi_1$ and maximum $\psi_2$. Then $f(\psi_1)=f(\psi_2)=0$. At a zero $\psi_*$ of $f$ with $f'(\psi_*)=0$ the integral $\int d\psi/\sqrt f$ diverges, so a gradient line cannot reach the level $\psi_*$ in finite length. Gradient lines from a regular point do reach the critical level at which $f$ vanishes next, within finite length because $S$ is compact and $\psi$ has unit speed rate $\sqrt f$. Hence $f>0$ on $(\psi_1,\psi_2)$ and $\lambda\ne0$ at $\psi_1,\psi_2$. (An interior zero of $f$ would be a minimum of $f\ge0$, so a double zero, and it would separate $\psi_1$ from $\psi_2$ on the connected $S$. That is impossible for the same reason.) The critical points are then nondegenerate extrema and the levels in between are circles of length $\ell$. Along the unit gradient field, $(\log\ell)'=\lambda/\sqrt f=(\log\sqrt f)'$, so $\ell/\sqrt f$ is constant. Near the extremum at $\psi_i$ it tends to $2\pi/|\lambda(\psi_i)|$. So $|\lambda(\psi_1)|=|\lambda(\psi_2)|$, that is $f'(\psi_1)=-f'(\psi_2)$. But $f'''=12q/\psi^4$. If $q\neq0$, $f'$ is strictly convex or strictly concave, and $0=\int_{\psi_1}^{\psi_2}f'$ differs from $\frac12(\psi_2-\psi_1)(f'(\psi_1)+f'(\psi_2))=0$, a contradiction. If $q=0$, $f=B-\psi^2/3$ has only one positive zero, a contradiction. So $\psi$ is constant, $\omega=0$, $k_g=1$.

In both cases $\alpha$ vanishes on $TH$. So $\alpha=fK^\flat$ on $H$, and $\alpha(Y)=0$ gives $f=0$. A $C^2$ metric of constant curvature is locally isometric to the sphere by a $C^3$ map (the first spherical harmonics solve $\nabla^2f=-\frac1{m-1}f\gamma_S$, a linear total system with $C^1$ coefficients, integrable because of the curvature). $\square$

For $d=4$ the statement $\omega=0$ is the known classification of static near-horizon geometries used by Katona and Lucietti. The proof above is included because it needs only $C^2$.

From now on everything is lifted to the universal cover of $S$ (the lift of a neighbourhood $\mathbb R\times T$ of $H$). So $S=S^m$, $\gamma_S=\gamma_0$ in $C^3$ coordinates $y$, until Section 6.

**Lemma 3.** Let $(\rho,y)$ be $C^3$ coordinates on $T$ with $S=\{\rho=0\}$, $b(y):=K^\flat(\partial_\rho)|_{\rho=0}>0$, and $\beta=\alpha(K)$. Uniformly in $y$, as $\rho\to0$:
$\beta=-2b\rho+o(\rho)$, $V^2=b^2\rho^2+o(\rho^2)$, $\alpha=O(\rho)$, $\alpha/\rho\to b\,\xi$ with a continuous one-form $\xi$ on $S$, $\xi(K)=-2$.

*Proof.* $\alpha$ is $C^1$ and vanishes on $H$, whose conormal is $K^\flat$. So $\nabla\alpha=K^\flat\otimes\xi$ on $H$, and $-2=\mathrm{div}\alpha=\xi(K)$. Along $T$, $\alpha=\rho\,b\,\xi+o(\rho)$. So $\beta=-2b\rho+o(\rho)$. Since $\partial_\rho V^2=V^2\alpha_\rho-\beta K_\rho$ and $V^2=O(\rho^2)$ ($V^2$ is $C^2$ with $dV^2=0$ on $S$), $\partial_\rho V^2=2b^2\rho+o(\rho)$. $\square$

So $K$ is spacelike on both sides of $H$. We work on $T^+=\{\rho>0\}$. The side $\rho<0$ is the same after $\rho\to-\rho$. Shrink $T$ when necessary. On $T^+$ the closed form $\theta=K^\flat/V^2$ (closed by Lemma 1) is locally $dx$, and
$$g=V^2dx^2+q,\qquad q=g-K^\flat\otimes K^\flat/V^2, \tag{1.2}$$
where $q$ is a $C^2$ Lorentzian metric on $T^+$ (the orbit space). $K$-invariant objects orthogonal to $K$ are objects on $(T^+,q)$. Put
$$t=\log V,\quad w=\sqrt{-|\nabla V|^2}/V,\quad n=-\nabla V/(wV),\quad S_t=\{V=e^t\}\subset T^+.$$
Lemma 4 shows that $\nabla V$ is timelike. Then $n$ is a unit timelike field, $n(V)=wV>0$, $n\in C^1$, $w\in C^1$. Let $\gamma=\gamma_t$ be the metric of $S_t$, $k(X,Y)=g(\nabla_Xn,Y)$, $H=\mathrm{tr}\,k$ (the letter $H$ for the horizon is not used in Sections 2 to 5), $\hat k=k-\frac Hm\gamma$, $D$ the gradient on $S_t$, $d\sigma$ the measure, $e_1=K/V$.

**Lemma 4.** As $t\to-\infty$, uniformly on $S_t$:
(a) $w\to1$. (b) $k\to0$. (c) $|Dw|\le CV=Ce^t$. (d) In the coordinates $y$, $\gamma_t\to\gamma_0$ in $C^1(S)$, and $S_t$ is the graph of a $C^2$ function $\rho=\rho_t(y)$.

*Proof.* (a) $|dV^2|^2=V^4|\alpha|^2-2V^2\beta^2+\beta^2V^2=V^4|\alpha|^2-V^2\beta^2$, so $w^2=\beta^2/(4V^2)-|\alpha|^2/4\to1$ by Lemma 3.

Next we show that unit vectors $Y$ tangent to $S_t$ (so $K^\flat(Y)=0$, $dV(Y)=0$, hence $\alpha(Y)=0$) are bounded in a fixed Riemannian metric. If not, rescaled vectors $\hat Y_j$ converge to $\hat Y\neq0$ at a point of $S$ with $K^\flat(\hat Y)=0$ and $g(\hat Y,\hat Y)=0$. So $\hat Y=cK$, $c\ne0$. But $\alpha(\hat Y_j)/\rho_j=0$ gives $\xi(cK)=0$, against $\xi(K)=-2$. So they are bounded, and their limits lie in the plane field $\Pi=\ker K^\flat\cap\ker\xi$ over $S$.

(b) $n^\flat=-dV^2/(2wV^2)=-\frac{\alpha}{2w}+\frac{\beta}{2wV^2}K^\flat$. For $X,Y$ tangent to $S_t$ all terms with derivatives of the coefficients vanish, and $(\nabla_XK^\flat)(Y)=0$. So $k(X,Y)=-\frac1{2w}(\nabla_X\alpha)(Y)$. By continuity this tends to $-\frac12K^\flat(X)\xi(Y)=0$.

(c) Let $s=\mathrm{sign}\,\beta$. From (a), $\beta/(2wV)=s\sqrt{1+|\alpha|^2/(4w^2)}=s(1+O(V^2))$. As $K=O(1)$, $e_1=O(1/V)$ and $n=-\alpha^\sharp/(2w)+\frac{\beta}{2wV}e_1$, we get $\ell:=n-se_1=O(V)$ and $\ell':=n+se_1=O(1/V)$ in a fixed Riemannian metric. For $A,B\perp K$, (1.2) gives $g(R(e_1,A)B,e_1)=-V^{-1}\nabla^2V(A,B)$, and $\nabla^2V(n,Y)=Y(nV)-(\nabla_Yn)V=V\,Y(w)$ for $Y$ tangent to $S_t$, because $\nabla_Yn$ is tangent to $S_t$. So $|Y(w)|=|\mathrm{Rm}(e_1,n,e_1,Y)|$. The reflection $x\to-x$ is a local isometry, so $\mathrm{Rm}(n,e_1,n,Y)=0$. Hence $\mathrm{Rm}(\ell,\ell',\ell,Y)=2s\,\mathrm{Rm}(n,e_1,n-se_1,Y)=-2\,\mathrm{Rm}(n,e_1,e_1,Y)$, and its modulus is $2|Y(w)|$. The curvature is continuous, so it is bounded on a compact neighbourhood of $S$, and the left side is $O(V\cdot V^{-1}\cdot V)=O(V)$.

(d) $K_a:=K^\flat(\partial_a)$ on $T$ is $C^2$, vanishes at $\rho=0$, and $dK^\flat=\alpha\wedge K^\flat=0$ there, so $K_a=O(\rho)$ and $\partial_cK_a=O(\rho)$. $V^2$ is $C^2$ with $\partial_\rho V^2>0$ for small $\rho>0$, so $S_t$ is a $C^2$ graph $\rho=\rho_t(y)$ with $\rho_t=O(e^t)$. Let $X_a=\partial_a+\rho_a\partial_\rho$ be its tangent vectors, $\rho_a=\partial_a\rho_t$. From $dV^2(X_a)=0$,
$$K^\flat(X_a)=K_a+\rho_aK_\rho=V^2\alpha(X_a)/\beta. \tag{1.3}$$
The right side is $O(\rho^2)(1+|\rho_a|)$. So $\rho_a=O(\rho)$ and $K^\flat(X_a)=O(\rho^2)$. Differentiate (1.3) along $X_c$, where $V$ is constant. The functions $\alpha_a$, $\alpha_\rho$, $\beta$ are $C^1$ and vanish on $S$, so $X_c$ of them is $o(1)$. The right side becomes $O(\rho^2)\bigl(o(1)/\rho+|\rho_{ac}|\bigr)$ and the left side is $\rho_{ac}K_\rho+O(\rho)$. So $\rho_{ac}=O(\rho)$ and $X_c(K^\flat(X_a))=o(\rho)$. Now $\gamma_t(\partial_a,\partial_b)=g(X_a,X_b)-K^\flat(X_a)K^\flat(X_b)/V^2$. The first term tends to $g_{ab}(0,y)$ in $C^1$ because $\rho_t,\rho_a,\rho_{ac}\to0$. The second is $O(\rho^2)$ with derivative $o(\rho)$. $\square$

---

## 2. Reduced equations

**Lemma 5.** On $T^+$, with $\partial_t:=w^{-1}n$ (so $\partial_t t=1$):
$$\begin{aligned}
&\text{(i)}\ \ n(w)=1-w^2-Hw, \qquad \text{(ii)}\ \ R(\gamma)=m-2Hw-aH^2+|\hat k|^2,\\
&\text{(iii)}\ \ \mathrm{div}\,k=dH+dw,\qquad \text{(iv)}\ \ \Box_qw=w-w^3+w\,n(w)+|Dw|^2/w-w|k|^2,\\
&\text{(v)}\ \ \partial_tw=\tfrac1w-w-H,\quad \partial_tH=H-\tfrac{|k|^2}w+\Delta\tfrac1w,\quad \partial_td\sigma=\tfrac Hw\,d\sigma .
\end{aligned}$$
(i) and the first and third parts of (v) are classical. (ii), (iii), (iv) and the second part of (v) hold in the sense of distributions ((ii) and (iii) on each $S_t$).

*Proof.* $\mathrm{Ric}(g)=g$ and (1.2) give $\mathrm{Ric}_q=V^{-1}\nabla^2V+q$ and $\Box_qV=-V$. We have $\nabla^2V(n,n)=n(nV)=V(n(w)+w^2)$, as $\nabla_nn\perp n$ kills $V$. Also $\nabla^2V(n,Y)=V\,Y(w)$ and $\nabla^2V(X,Y)=-(\nabla_XY)V=-wV\,k(X,Y)$ for $X,Y$ tangent to $S_t$. The trace is (i). The Gauss equation for $S_t\subset(T^+,q)$ is $R(\gamma)-|k|^2+H^2=\mathrm{Scal}_q+2\mathrm{Ric}_q(n,n)=m+2(n(w)+w^2-1)=m-2Hw$, which is (ii). The Codazzi equation is $\mathrm{div}\,k-dH=\mathrm{Ric}_q(n,\cdot)=dw$. Since $S_t$ is a $C^2$ surface in a $C^2$ metric, the two equations are obtained for smooth surfaces $S^\epsilon\to S_t$ in $C^2$ and by passage to the limit, where induced metrics converge in $C^1$ and $k$, $\mathrm{Ric}_q$ converge uniformly.

(iv) Let $f=|\nabla V|^2=-w^2V^2$. Bochner's formula $\frac12\Box f=|\nabla^2V|^2+\langle\nabla V,\nabla\Box V\rangle+\mathrm{Ric}_q(\nabla V,\nabla V)$ holds in the sense of distributions. To see this, mollify $q$ and $V$. Then $\nabla^2V$, $\mathrm{Ric}$ and $\Box V$ converge locally uniformly, $\nabla\Box V$ converges as a distribution of order one, and $\nabla V$ converges in $C^1$. Inserting $\Box V=-V$ and $\mathrm{Ric}_q$ gives
$$\Box f-V^{-1}\langle\nabla V,\nabla f\rangle=2|\nabla^2V|^2=2V^2\bigl[(n(w)+w^2)^2-2|Dw|^2+w^2|k|^2\bigr].$$
On the other side $\Box(w^2V^2)=w^2\Box V^2+V^2\Box w^2+2\langle\nabla w^2,\nabla V^2\rangle$ with $\Box V^2=-2V^2-2w^2V^2$, $\Box w^2=2w\Box w-2n(w)^2+2|Dw|^2$, $\langle\nabla w^2,\nabla V^2\rangle=-4w^2V^2n(w)$ and $V^{-1}\langle\nabla V,\nabla f\rangle=V^2(2w^2n(w)+2w^4)$. Solving for $\Box w$ gives (iv).

(v) The first formula is (i) and the third is the first variation of area. For the second, $\Box u=-n(n(u))-Hn(u)+w\,\mathrm{div}(w^{-1}Du)$ for every function $u$ ($w^{-1}$ is the lapse). Put $u=w$, insert (i) for $n(w)$ and compare with (iv). With $w\Delta(1/w)=-\mathrm{div}(w^{-1}Dw)+|Dw|^2/w^2$ this gives $n(H)=Hw-|k|^2+w\Delta(1/w)$. $\square$

**Lemma 6 (approximation).** On every compact interval $[t_1,t_2]$ there are $u_\epsilon\in C^2$, $H_\epsilon\in C^1$ with $u_\epsilon\to w$ in $C^1$, $H_\epsilon\to H$ uniformly, $\partial_tu_\epsilon=\frac1w-w-H_\epsilon$, and $\partial_tH_\epsilon+\mathrm{div}(w^{-2}Du_\epsilon)\to H-|k|^2/w$ uniformly.

*Proof.* Let $u_\epsilon$ be mollifications of $w$ in charts, glued by a partition of unity. In divergence form $\Box_qw=F\in C^0$ reads $\partial_i(a^{ij}\partial_jw)=\sqrt{|q|}F$ with $a^{ij}\in C^1$. The commutator $\partial_i[\varrho_\epsilon*(a^{ij}\partial_jw)-a^{ij}\varrho_\epsilon*\partial_jw]$ has, by Friedrichs' lemma, sup norm at most $C\|a\|_{C^1}\|\partial w\|_{C^0}$, and it tends to $0$ uniformly when $\partial w$ is smooth, so it tends to $0$ uniformly for $\partial w\in C^0$. Cut-off terms contain only $w$ and $\partial w$. So $\Box_qu_\epsilon\to\Box_qw$ uniformly. Put $H_\epsilon=(1-w^2-n(u_\epsilon))/w\in C^1$. Then $H_\epsilon\to H$, and $\partial_tu_\epsilon=w^{-1}n(u_\epsilon)=\frac1w-w-H_\epsilon$. In $\partial_tH_\epsilon$ the only second derivatives of $u_\epsilon$ occur in $-w^{-2}n(n(u_\epsilon))=w^{-2}\bigl[\Box u_\epsilon+Hn(u_\epsilon)-w\,\mathrm{div}(w^{-1}Du_\epsilon)\bigr]$, and $-w^{-1}\mathrm{div}(w^{-1}Du_\epsilon)=-\mathrm{div}(w^{-2}Du_\epsilon)-w^{-3}\langle Dw,Du_\epsilon\rangle$. All other terms converge uniformly to their values at $u=w$. By (v) the limit of $\partial_tH_\epsilon+\mathrm{div}(w^{-2}Du_\epsilon)$ is $H-|k|^2/w$. $\square$

**Lemma 7.** Let $\psi\in C^1(T^+)$. The following functions of $t$ are $C^1$, and
$$\frac d{dt}\int H\psi\,d\sigma=\int\Bigl[\bigl(H-\tfrac{|k|^2}w+\tfrac{H^2}w\bigr)\psi+H\partial_t\psi+w^{-2}\langle Dw,D\psi\rangle\Bigr]d\sigma,$$
$$\frac d{dt}\int\Bigl(H^2+\tfrac{|Dw|^2}{w^2}\Bigr)d\sigma=\int\Bigl[2H^2-\tfrac{2H|k|^2}w+\tfrac{H^3}w-\tfrac{4|Dw|^2}{w^4}+\tfrac{3H|Dw|^2}{w^3}-\tfrac{2k(Dw,Dw)}{w^3}\Bigr]d\sigma.$$

*Proof.* The first follows from Lemma 6 after integration by parts on the closed $S_t$. For the second take $H_\epsilon^2+w^{-2}|Du_\epsilon|^2$. We have $\partial_t|Du_\epsilon|^2=2\langle Du_\epsilon,D\partial_tu_\epsilon\rangle-\frac2wk(Du_\epsilon,Du_\epsilon)$ and $D\partial_tu_\epsilon=-(1+w^{-2})Dw-DH_\epsilon$. The terms with $DH_\epsilon$ are $2w^{-2}\langle DH_\epsilon,Du_\epsilon\rangle$ from $2H_\epsilon\partial_tH_\epsilon$ (by parts) and $-2w^{-2}\langle Du_\epsilon,DH_\epsilon\rangle$. They cancel exactly. Nothing else contains an unbounded derivative, so the limit exists uniformly on compact intervals. The coefficient of $|Dw|^2$ is $-2w^{-2}(1+w^{-2})-2w^{-3}(\frac1w-w-H)+w^{-3}H=-4w^{-4}+3w^{-3}H$. $\square$

---

## 3. Two exact identities

Write $A=\int d\sigma$, $\bar f=A^{-1}\int f\,d\sigma$, $\eta=H-\bar H$, $\varpi=w-\bar w$, $X=H/w$, $\Psi=aH^2+2Hw$. Let $Y_m=m\,\mathrm{vol}(\gamma_0)^{2/m}$. Define
$$\mathcal Y(\gamma)=Y_mA^{1-2/m}-\int R(\gamma)d\sigma,\quad J=\int|\hat k|^2d\sigma+\mathcal Y,\quad G=J+a\int\frac{|Dw|^2}{w^2}d\sigma,$$
$$Q=\int\Bigl[\eta^2+4\eta\varpi+2\varpi^2+\frac{|Dw|^2}{w^2}\Bigr]d\sigma .$$
By Lemma 5(ii), $J=\int(\Psi-m)d\sigma+Y_mA^{1-2/m}$. So $G$ and $Q$ contain only $w$, $Dw$, $H$, $A$, and Lemma 7 applies. $\mathcal Y$ vanishes on round metrics of every radius.

**Lemma 8.** With $c_m=1-2/m$,
$$G'=-2\int|\hat k|^2(1+aX)+c_m\bar XJ+c_m\int(X-\bar X)(\Psi-\bar\Psi)+\int\Bigl(\frac2{w^2}-\frac{4a}{w^4}+\frac{3aH}{w^3}\Bigr)|Dw|^2-2a\int\frac{k(Dw,Dw)}{w^3},$$
$$\begin{aligned}Q'=&\int\Bigl[2\eta^2-\frac{2\eta|k|^2}w+X\eta^2-\frac{4|Dw|^2}{w^4}+\frac{3H|Dw|^2}{w^3}-\frac{2k(Dw,Dw)}{w^3}\Bigr]\\&+4\int\Bigl[\bigl(H-\frac{|k|^2}w\bigr)\varpi+\frac{|Dw|^2}{w^2}+(\eta+\varpi)\bigl(\frac1w-w-H\bigr)+X\eta\varpi+\frac12X\varpi^2\Bigr].\end{aligned}$$

*Proof.* By Lemma 7 with $\psi=w$, $(\int Hw)'=\int[\frac Hw-|k|^2+\frac{|Dw|^2}{w^2}]$, where $H^2$ and $Hw$ cancel. $A'=\int X$. So
$$G'=a\int[\text{Lemma 7}]+2\int\Bigl[\frac Hw-|k|^2+\frac{|Dw|^2}{w^2}\Bigr]-m\int X+c_mY_mA^{-2/m}\int X .$$
Insert $Y_mA^{-2/m}=m+J/A-\bar\Psi$ and $|k|^2=|\hat k|^2+H^2/m$. The terms linear in $X$ have the coefficient $2-m+c_mm=0$. The terms with $H$ only are $\int[(2a-\frac2m)H^2+a(1-\frac2m)\frac{H^3}w]-c_m\bar\Psi\int X=c_m\int X\Psi-c_m\bar\Psi\int X$, because $2a-2/m=2c_m$ and $X\Psi=2H^2+aH^3/w$. This is the covariance term. The rest is as stated. For $Q$ use that for functions $f_1,f_2$ with $\partial_tf_i=\dot f_i$, $\frac d{dt}\int(f_1-\bar f_1)(f_2-\bar f_2)=\int[\dot f_1(f_2-\bar f_2)+\dot f_2(f_1-\bar f_1)+X(f_1-\bar f_1)(f_2-\bar f_2)]$, together with Lemma 7 for $\int H^2+|Dw|^2/w^2$ and for $\psi=\varpi$. $\square$

Every term in $G'$ and $Q'$ contains at least two factors that vanish on spherically symmetric solutions. This is why the mass of the exact solution, which is not small compared with the other quantities, causes no error.

---

## 4. Coercivity

Fix $p>m$, $p\ge4$. $\Lambda_1$ is the space of first spherical harmonics of $\gamma_0$. The eigenvalues of $-\Delta_{\gamma_0}$ are $\mu_l=\frac{l(l+m-1)}{m-1}$, so $\mu_1=\frac m{m-1}$, $\mu_2=\frac{2(m+1)}{m-1}=2+\frac4{m-1}$.

**Lemma 9 (gauge).** If $\gamma$ is a $C^1$ metric on $S^m$ close to $\gamma_0$ in $W^{1,p}$, there are a $W^{2,p}$ diffeomorphism $\psi$ and $c>0$ with
$$\psi_*\gamma=c(\gamma_0+h),\qquad h=h^T+u\gamma_0,\quad \mathrm{tr}_{\gamma_0}h^T=0,\ \mathrm{div}_{\gamma_0}h^T=0,\quad u\perp_{L^2(\gamma_0)}\mathbb R\oplus\Lambda_1,$$
and $c\to1$, $\|h\|_{W^{1,p}}\to0$ as $\gamma\to\gamma_0$.

*Proof.* For a small $W^{2,p}$ vector field $X$ let $\psi_X(y)=\exp_yX(y)$ and $g_X=\psi_X^*\gamma_0$. Since $\gamma_0$ is smooth and $W^{2,p}\subset C^1$, $X\mapsto g_X\in W^{1,p}$ is smooth. Pulling back by $\psi_X$, the conditions for $\psi=\psi_X$ are
$$E_1:=\mathrm{div}_{g_X}\bigl(\gamma-\tfrac1m(\mathrm{tr}_{g_X}\gamma)g_X\bigr)=0,\quad E_2(f):=\int\mathrm{tr}_{g_X}\gamma\,(f\circ\psi_X)d\sigma_{g_X}=0\ (f\in\Lambda_1),$$
and $c$ is then fixed by the mean of the trace. $(X,\gamma)\mapsto(E_1,E_2)\in L^p\times\Lambda_1^*$ is smooth near $(0,\gamma_0)$ and vanishes there. Let $\mathfrak c$ be the space of conformal Killing fields of $\gamma_0$. It is the orthogonal sum of the Killing fields and $\{\nabla f:f\in\Lambda_1\}$. Take $X=X'+\nabla f'$, $X'\in\mathfrak c^\perp$, $f'\in\Lambda_1$. The linearisation at $(0,\gamma_0)$ in $X$ is $E_1\mapsto-\mathrm{div}(L_X\gamma_0)^\circ$, which depends only on $X'$ and is an isomorphism $\mathfrak c^\perp\cap W^{2,p}\to\mathfrak c^\perp\cap L^p$ (it is elliptic and self-adjoint with kernel $\mathfrak c$), and $E_2(f)\mapsto-2\int f\,\mathrm{div}X=2\int\langle X,\nabla f\rangle=2\mu_1\int f'f$, which is an isomorphism in $f'$. So the implicit function theorem solves $\Pi_{\mathfrak c^\perp}E_1=0$, $E_2=0$ with $X\to0$ as $\gamma\to\gamma_0$. For $Z_0\in\mathfrak c$ the field $Z=\psi_X^*Z_0$ is conformal Killing for $g_X$, so $\int E_1(Z)d\sigma_{g_X}=-\frac12\int\langle\gamma^\circ,(L_Zg_X)^\circ\rangle=0$. Now $E_1\in\mathfrak c$ is orthogonal, for the metric $g_X$, to $\psi_X^*\mathfrak c$, and for small $X$ this pairing is close to the inner product of $\mathfrak c$. So $E_1=0$. $\square$

By Lemma 4(d) this applies to $\gamma_t$ for $t\le T_0$. For each $t$ separately we transport $k,H,w$ with $\psi$, and do not use any regularity of $\psi$ in $t$. All norms below are $L^2$ or $H^1$ norms for $\gamma_0$ unless the measure is written. They are equivalent to those of $\gamma_t$, uniformly. Put
$$N^2=\|\eta\|^2+\|\varpi\|^2+\|D\varpi\|^2+\|\hat k\|^2+\|h\|_{H^1}^2 .$$
$\varepsilon$ denotes functions of $t$ that tend to $0$ as $t\to-\infty$ and may change from line to line. By Lemma 4, $H$, $w-1$, $k$, $Dw$, $c-1$ and $\|h\|_{W^{1,p}}$ are $\varepsilon$.

**Lemma 10.** There are constants $c_0,c_1,C_1,C_2>0$ depending only on $m$ such that for $t\le T_0$:
(a) $|\int\eta f\,d\sigma_0|+|\int\varpi f\,d\sigma_0|\le\varepsilon N\|f\|$ for $f\in\Lambda_1$.
(b) $\|u\|_{H^1}\le C\|\eta\|+\varepsilon N$.
(c) $Q\ge c_0(\|\eta\|^2+\|\varpi\|^2+\|D\varpi\|^2)-\varepsilon N^2$.
(d) $c_1\|h\|_{H^1}^2-C_1\|\eta\|^2-\varepsilon N^2\le\mathcal Y\le CN^2$.
(e) $Q'\le\varepsilon N^2$.
(f) $G'\le C_2(\|\eta\|^2+\|D\varpi\|^2)+\varepsilon N^2$.

*Proof.* *Expansion of the scalar curvature.* $R(\gamma_0+h)=m+\mathrm{div\,div}\,h-\Delta\mathrm{tr}h-\langle\mathrm{Ric}_0,h\rangle+\mathcal Q$, where $\mathcal Q$ is a sum of terms $D(h*Dh)$, $Dh*Dh$, $h*h$ with coefficients that are smooth functions of $h$. With $h=h^T+u\gamma_0$,
$$R(\gamma_0+h)=m-(m-1)\Delta u-mu+\mathcal Q. \tag{4.1}$$
For $v\in H^1$, integration by parts, Hölder and the Sobolev embedding $H^1\subset L^{q}$, $\frac1q=\frac12-\frac1p$ (valid as $p>m$) give
$$\Bigl|\int\mathcal Qv\,d\sigma_0\Bigr|\le C\|h\|_{W^{1,p}}\|h\|_{H^1}\|v\|_{H^1}=\varepsilon N\|v\|_{H^1}. \tag{4.2}$$
Since $cR(\psi_*\gamma)=R(\gamma_0+h)$, Lemma 5(ii) says
$$c\,(m-2Hw-aH^2+|\hat k|^2)=R(\gamma_0+h). \tag{4.3}$$

(a) Multiply (4.3) by $f\in\Lambda_1$ and integrate with $d\sigma_0$. Constants drop out, and $-(m-1)\Delta f-mf=0$. So $|\int(2Hw+aH^2-|\hat k|^2)f|\le\varepsilon N\|f\|$. Here $Hw=\bar H\bar w+\bar w\eta+\bar H\varpi+\eta\varpi$, $H^2=\bar H^2+2\bar H\eta+\eta^2$ and $|\hat k|^2\le\varepsilon|\hat k|$. So $2\bar w\int\eta f=\varepsilon N\|f\|$, which is the claim for $\eta$. Next, $X_f=\nabla_{\gamma_0}f$ satisfies $L_{X_f}\gamma_0=-\frac2{m-1}f\gamma_0$. By Lemma 5(iii), with $\gamma$ for the transported metric, $\int\langle\hat k,L_{X_f}\gamma\rangle d\sigma=-2\int X_f(H+w)d\sigma-\frac2m\int H\,\mathrm{div}_\gamma X_f\,d\sigma=2\int(a\eta+\varpi)\mathrm{div}_\gamma X_f\,d\sigma$. As $\hat k$ is trace free for $\gamma=c(\gamma_0+h)$, the left side is $c\int\langle\hat k,L_{X_f}h+\frac2{m-1}fh\rangle=O(\|\hat k\|\|h\|_{H^1}\|f\|)=\varepsilon N\|f\|$. On the right, $\mathrm{div}_\gamma X_f=-\mu_1f+O(|h|+|Dh|)\|f\|$, and the error gives $\varepsilon N\|f\|$. So $\int(a\eta+\varpi)f\,d\sigma_0=\varepsilon N\|f\|$. (The fields $k\in C^0$, $H,w$ satisfy (iii) weakly against $W^{1,p}$ fields, which is all that is used after the change of coordinates $\psi$.)

(b) Test (4.3) and (4.1) with $v=u$, which is orthogonal to constants. The expansion in $l\ge2$ gives $(m-1)\|Du\|^2-m\|u\|^2\ge c\|u\|_{H^1}^2$, as $(m-1)\mu_2-m=m+2>0$. The left side of (4.3) minus a constant has $L^2$ norm at most $C\|\eta\|+\varepsilon N$. With (4.2), $c\|u\|^2_{H^1}\le(C\|\eta\|+\varepsilon N)\|u\|_{H^1}$.

(c) $Q=\int(\eta+2\varpi)^2-2\varpi^2+|D\varpi|^2/w^2$. The mean of $\varpi$ for $d\sigma_0$ is $\varepsilon\|\varpi\|$ and its $\Lambda_1$ part is $\varepsilon N$ by (a). So $2\|\varpi\|^2\le\frac2{\mu_2}\|D\varpi\|^2+\varepsilon N^2=\frac{m-1}{m+1}\|D\varpi\|^2+\varepsilon N^2$, and $Q\ge c\|\eta+2\varpi\|^2+\frac c{m+1}\|D\varpi\|^2-\varepsilon N^2$, which controls all three norms.

(d) $\mathcal Y(c\tilde\gamma)=c^{(m-2)/2}\mathcal Y(\tilde\gamma)$. After integration by parts $\int R(\gamma_0+h)d\sigma$ is the integral of a function that is smooth in $h$ and quadratic in $Dh$. So the Taylor remainder of third order of $\mathcal Y(\gamma_0+h)$ is at most $C\|h\|_{C^0}\|h\|_{H^1}^2=\varepsilon N^2$. $\mathcal Y(\gamma_0)=0$. The first variation of $\int R$ is $-\int\langle\mathrm{Ric}-\frac12R\gamma,h\rangle=\frac{m-2}2\int\mathrm{tr}h$ at $\gamma_0$, and that of $Y_mA^{1-2/m}$ is $\frac{m-2}mY_mA_0^{-2/m}\cdot\frac12\int\mathrm{tr}h$ with $Y_mA_0^{-2/m}=m$. So the first variation of $\mathcal Y$ vanishes. Second variation on $h^T$: the linearised Ricci tensor is $\frac12D^*Dh^T+h^T+\frac1{m-1}h^T$ (the curvature operator of $\gamma_0$ acts on trace-free tensors as $-\frac1{m-1}$), $\delta R=0$, $\delta d\sigma=0$. So
$$(\textstyle\int R)''=-\int\bigl[\tfrac12|Dh^T|^2+(\tfrac1{m-1}-1+\tfrac m2)|h^T|^2\bigr],\qquad A''=-\tfrac12\int|h^T|^2,$$
$$\mathcal Y''(h^T,h^T)=\frac12\int\Bigl(|Dh^T|^2+\frac2{m-1}|h^T|^2\Bigr)d\sigma_0\ge 2c\|h^T\|^2_{H^1}. \tag{4.4}$$
The mixed and the $u$ terms are bounded by $C\|h^T\|_{H^1}\|u\|_{H^1}+C\|u\|_{H^1}^2$. With Young's inequality and (b) the lower bound follows. The upper bound is clear from the same expansion. For $m=2$ there is no $h^T$, $\mathcal Y=0$ by Gauss-Bonnet, and (d) is (b).

(e) $\frac1w-w$ differs from a function of $t$ by $-2\varpi+\varepsilon|\varpi|$ pointwise. $\int\eta\cdot$(function of $t$) and $\int\varpi\cdot$(function of $t$) vanish for $d\sigma$. $\frac{H^2}w$ differs from a function of $t$ by $\varepsilon(|\eta|+|\varpi|)$, and $|\hat k|^2|\eta|+|\hat k|^2|\varpi|\le\varepsilon|\hat k|^2$. Inserting this in Lemma 8,
$$Q'=\int\bigl[2\eta^2-4|D\varpi|^2+4\eta\varpi+4|D\varpi|^2-4(\eta+\varpi)(2\varpi+\eta)\bigr]+O(\varepsilon N^2)=-2\int(\eta+2\varpi)^2+O(\varepsilon N^2).$$

(f) In Lemma 8 the first term is $\le0$ for $|aX|\le1$. $|\bar XJ|\le\varepsilon N^2$ by (d). $|X-\bar X|+|\Psi-\bar\Psi|\le C|\eta|+\varepsilon|\varpi|$ up to functions of $t$ that do not contribute, so the covariance is at most $C\|\eta\|^2+\varepsilon N^2$. The last two terms are at most $C\|D\varpi\|^2$. $\square$

---

## 5. Vanishing

**Lemma 11 (a priori decay).** There are $C$ and a sequence $t_j\to-\infty$ with $G(t_j)+|Q(t_j)|\le Ce^{t_j}$.

*Proof.* By Lemma 4(c) and the bounded diameter of $S_t$, $|\varpi|+|Dw|\le Ce^t$. The product rule in the proof of Lemma 8 with Lemma 7 gives
$$\Bigl(\int\eta\varpi\Bigr)'=\int\Bigl[\bigl(H-\tfrac{|k|^2}w\bigr)\varpi+\tfrac{|Dw|^2}{w^2}+\eta\bigl(\tfrac1w-w-H\bigr)+X\eta\varpi\Bigr]d\sigma=-\int\eta^2d\sigma+O(e^t),$$
because all other terms contain a factor $\varpi$ or $Dw$ and the rest is bounded. Integrate over $[s-1,s]$. As $|\int\eta\varpi|\le Ce^s$ there, $\int_{s-1}^s\int\eta^2d\sigma\,dt\le Ce^s$, and by summation $\int_{-\infty}^s\int\eta^2\,d\sigma\,dt\le Ce^s$. By Lemma 8, $J=G-a\int|Dw|^2/w^2$ and $A'=A\bar X$,
$$(A^{-c_m}G)'=A^{-c_m}(G'-c_m\bar XG)\le C\int\eta^2d\sigma+Ce^t .$$
As $t\to-\infty$, $A\to\mathrm{vol}(\gamma_0)>0$, $H\to0$, $Dw\to0$, so $G=\int(\Psi-m)+Y_mA^{1-2/m}+a\int|Dw|^2/w^2\to(-m+m)\mathrm{vol}(\gamma_0)=0$. Integration from $-\infty$ gives $G(t)\le Ce^t$. Finally $|Q|\le C\int\eta^2d\sigma+Ce^{2t}$, and each interval $[s-1,s]$ contains a time at which $\int\eta^2d\sigma\le Ce^s$. $\square$

**Proposition 1.** There is $T$ with $N(t)=0$ for all $t\le T$.

*Proof.* Let $\Phi=G+BQ$ with $B\ge1$. Since $G\ge\int|\hat k|^2d\sigma+\mathcal Y$, Lemma 10 gives, with $E_s=\|\eta\|^2+\|\varpi\|^2+\|D\varpi\|^2$ and a smaller $c_1\le1$,
$$\Phi\ge(Bc_0-C_1)E_s+c_1(\|\hat k\|^2+\|h\|^2_{H^1})-(1+B)\varepsilon N^2,\qquad \Phi'\le C_2E_s+(1+B)\varepsilon N^2 .$$
Choose $B$ with $\frac12(Bc_0-C_1)\ge C_2+1$, then $T$ so small that the $\varepsilon$ terms are at most $\frac14\min(1,c_1)N^2$ each for $t\le T$. Then for $t\le T$
$$\Phi'-\tfrac12\Phi\le -E_s-\tfrac{c_1}2(\|\hat k\|^2+\|h\|^2_{H^1})+\tfrac38\min(1,c_1)N^2\le0,\qquad \Phi\ge\tfrac{c_1}4N^2\ge0 .$$
So $e^{-t/2}\Phi$ does not increase with $t$. For $t\le T$ and $t_j<t$, Lemma 11 gives $e^{-t/2}\Phi(t)\le e^{-t_j/2}\Phi(t_j)\le Ce^{t_j/2}\to0$. So $\Phi(t)\le0$, hence $N(t)=0$. $\square$

The mechanism in words: nonspherical perturbations grow towards the horizon at least like $e^{-\delta |t|}$ cannot hold them small, while bounded curvature forces decay like $V$. The weight $e^{-t/2}$ separates the two.

**Lemma 12 (exact form).** On $\{V<e^T\}\subset T^+$ the metric is that of a collar in Theorem A.

*Proof.* $N=0$ means $H=H(t)$, $w=w(t)$, $k=\frac Hm\gamma$, and $\gamma_t$ is isometric to a multiple of $\Omega$. Along the flow of $\partial_t$, $\partial_t\gamma=\frac2wk=\frac{2H}{mw}\gamma$. So $\gamma_t=r(t)^2\Omega$ with a fixed unit round $\Omega$ in coordinates constant along the flow, $n(r)=rH/m$, and $r\to r_0$ by Lemma 4(d). By Lemma 5(v), $\partial_t(Hr)=Hr-\frac{H^2r}{mw}+Hr\frac H{mw}=Hr$. So $n(r)=\kappa_1V$ with a constant $\kappa_1$.

If $\kappa_1\neq0$, $r$ is a coordinate, the unit normal is $n=\kappa_1V\partial_r$, and with $P:=\kappa_1^2V^2$ the metric is $g=\kappa_1^{-2}P\,dx^2-dr^2/P+r^2\Omega$. Here $w=n(V)/V=\kappa_1V_r$ and $H=m\kappa_1V/r$, so $Hw=mP'/(2r)$, and Lemma 5(ii) with $R=m(m-1)/r^2$ becomes $rP'+(m-1)(P+1)=r^2$, that is $(r^{m-1}(P+1))'=r^m$. So $P=\mathcal M r^{1-m}+\frac{r^2}{m+1}-1$. As $V\to0$, $r\to r_0$, $P\to0$ and $|P'|=2\sqrt P\,w\to0$. So $P(r_0)=P'(r_0)=0$, which fixes $\mathcal M=2r_0^{m-1}/(m+1)$. The side is outer for $\kappa_1>0$ and inner for $\kappa_1<0$, $\kappa=|\kappa_1|$.

If $\kappa_1=0$, $H=0$, $r=r_0$, and $\partial_tw=\frac1w-w$ gives $w^2=1+c\,e^{-2t}$. As $w\to1$, $c=0$ and $g=V^2dx^2-dV^2/V^2+\gamma_0$. $\square$

*Proof of Theorem A.* On the universal cover the two sides are exact by Lemma 12. It remains to fit them together and to divide by $\Gamma$.

*One side up to the boundary.* Off $S$ let $\Pi=\ker K^\flat\cap\ker\alpha$, the tangent planes of the $S_t$. By Lemma 3, $\Pi$ extends continuously to $S$ by $\ker K^\flat\cap\ker\xi$. In the Lorentzian plane $\Pi^\perp\ni K$ there is exactly one null vector $L$ with $g(K,L)=1$ that stays bounded at $S$ (the other solution off $S$ is $2K/V^2-L$). $L$ is continuous up to $S$ and across $S$. For $\kappa_1\ne0$ put $v=x+\epsilon\kappa\int dr/P$, $\epsilon=\pm1$. The metric is $\kappa^{-2}P\,dv^2-2\epsilon\kappa^{-1}dv\,dr+r^2\Omega$. The two null vectors with $g(K,\cdot)=1$ orthogonal to the spheres are $-\epsilon\kappa\partial_r$ for the two signs, each in its own coordinates $(v,r)$, and their sum is $2K/V^2$. Exactly one is bounded as a field in $M$. Choose $\epsilon$ so that $L=-\epsilon\kappa\partial_r$. In the Nariai case put $s=-\epsilon V$, $v=x-\epsilon/V$, then $g=s^2dv^2+2dv\,ds+\gamma_0$ and $L=\partial_s$. Now $dv(K)=1$, $dv(L)=0$, $dv(\Pi)=0$, $dr(K)=0$, $dr(\Pi)=0$, $dr(L)=-\epsilon\kappa$, and $dy(K)=dy(L)=0$ while $dy$ on $\Pi$ is an isometry up to the factor $r$. Since $K,L,\Pi$ extend continuously to $S$, $(v,r,y)$ extends to a $C^1$ chart up to and including $H$ near $S$ (for the sphere variable, $dy$ restricted to $\Pi$ is equal to that of the $C^1$ convergent graphs of Lemma 4(d)). It is an isometry onto its image in the model, and the relation $\partial^2\Psi=\Gamma(g)\partial\Psi-\Gamma(\mathrm{model})\partial\Psi\,\partial\Psi$ shows that it is $C^3$ up to $H$.

*Across $H$.* Mark the two sides by $\pm$. On $H$, $dv_\pm$ are both given by $K\mapsto1$, $L\mapsto0$, $\Pi\mapsto0$. So $v_+-v_-$ is constant on $H$, and it can be made $0$ by a translation of $x$. The maps $y_\pm$ restricted to $S$ are isometries onto $S^m$ up to the factor $r_0$, so a rotation makes them equal. Let $S'=\{v=0\}\cap H$. It is a $C^3$ section with tangent planes $\Pi$. The form $\chi(Z,Z')=g(\nabla_ZZ',L)$ on $S'$ is computed from the first derivatives of the $C^2$ metric, so it is the same from both sides. In the model coordinates $g(\nabla_ZZ',\partial_r)=-r_0\Omega(Z,Z')$, so $\chi=\epsilon\kappa r_0\Omega$ for $\kappa_1\ne0$, and $\chi=0$ for Nariai. So both sides are Nariai, or $\epsilon\kappa$ agrees on the two sides. In the second case $dr(L)=-\epsilon\kappa$ is the same from both sides, $r$ is $C^1$ and strictly monotone across $H$, and one side is outer and the other inner. In both cases the differentials of the coordinates agree along $H$. The joint map is a $C^1$ isometry into the model, hence $C^3$.

*Division by $\Gamma$.* $\Gamma$ acts on the cover by isometries that preserve $K$, $H$ and $V$, and it maps the section $S$ (lifted) to itself. In the coordinates above such an isometry has the form $(v,r,y)\mapsto(v+\tau,r,Oy)$ with constants $\tau$, $O\in O(m+1)$, because it preserves $K$, $L$, $\Pi$, hence $dv$. $\Gamma$ is finite and $\gamma\mapsto\tau$ is a homomorphism to $\mathbb R$, so $\tau=0$. $\square$

---

## 6. The global theorem

Let $D$, $H_1$ be as in Theorem B. $V^2$ has no zero in the connected set $D$ and is positive near $H_1$, so $V>0$ on $D$. Let $I=(r_0,\infty)$, $(0,r_0)$ or (Nariai, with $V$ in the place of $r$) $(0,\infty)$ be the range of $r$ in the region that Theorem A gives for the side of $H_1$ in $D$. On $D$ define the function $r=(P|_I)^{-1}(\kappa^2V^2)$. It is $C^2$, as $P'\ne0$ on $I$. Put $\theta=K^\flat/V^2$, a closed form on $D$.

**Step 1 (the collar is embedded).** The flow of $K$ is complete, so Theorem A gives a $K$-equivariant local isometry $F:\mathbb R\times I_1\times S\to D$, where $I_1\subset I$ is the part near $r_0$ (near $0$ for Nariai). *$F$ is injective.* Lift to $\tilde F$ on $\mathbb R\times I_1\times S^m$. For fixed $r$ the source $\mathbb R\times S^m$ is complete and simply connected, and $\tilde F$ is a local isometry onto an open part of a leaf of $\{V=\mathrm{const}\}$, so it is a universal covering of its image. If $\tilde F(x,r,y)=\tilde F(x',r,y')$, there is a deck transformation $\delta$ that maps one point to the other. It preserves $K$, so $\delta(x,y)=(x+\tau,Oy)$ with constant $\tau$, $O$. Following integral curves of $\nabla V$ we get $\tilde F(x+\tau,r,Oy)=\tilde F(x,r,y)$ for all $r\in I_1$. In the coordinate $v$ of Theorem A let $r\to r_0$ with $v$ fixed. The limits are points of $H_1$ and we get that $(v+\tau,[Oy])$ and $(v,[y])$ are the same point of $H_1\cong\mathbb R\times S$. So $\tau=0$ and $[Oy]=[y]$. $\square$

Let $U=F(\mathbb R\times I_c\times S)$, where $I_c$ is the part of $I$ between $r_0$ and $c$ (Nariai: $(0,c)$), and $\Sigma=F(\{r=c\})\cong\mathbb R\times S$ with $c$ inside $I_1$.

**Step 2 ($\Sigma$ is closed in $D$, and $\partial U=\Sigma$ in $D$).** Let $z\in D$ be a limit of $p_j=F(x_j,r_j,y_j)$, $r_j\in I_c\cup\{c\}$, $r_j\to r_*$. If $V(p_j)\to0$, then $V(z)=0$, which is excluded. So $r_*\in I_c\cup\{c\}$. By continuity $|\nabla V|^2(z)=-w_*^2V(z)^2<0$, where $w_*$ is the model value. So $z$ has a neighbourhood $W\cong(-\delta,\delta)\times B$ in which the levels of $V$ are the connected slices and the curves $(-\delta,\delta)\times\{b\}$ are integral curves of $\nabla V$. The level of $V$ through $p_j$ in $F(\mathbb R\times\{r_j\}\times S)$ is complete in its induced metric and open in the level set $\{V=V(p_j)\}$. So for large $j$ it contains the slice of $W$ through $p_j$ within a fixed small radius, in particular the point on the integral curve through $z$. Moving along this curve by the small amount $V(z)-V(p_j)$ stays in the image of $F$. So $z\in U\cup\Sigma$. $\square$

After a change of time orientation we may assume that $V$ increases to the future on $U$ (this is a choice of orientation only, and we call $H_1$ then of *past type*, as $D$ lies to the future of $H_1$). By Step 2, $D=U\sqcup\Sigma\sqcup U'$ with $U'$ open. A future directed causal curve that meets $\Sigma$ passes from $U$ to $U'$. So a past directed causal curve from a point of $\Sigma$ enters $U$ and stays there, and $\Sigma$ is acausal. It is a closed spacelike $C^2$ hypersurface.

**Step 3 (the metric is exact on the domain of dependence).** Let $w_m(V)$, $\mathcal H(V,dV,K^\flat,g)$ and $\mathcal R(V,dV,K^\flat,g)$ be the expressions in the model for $w$, for $\nabla^2V$ and for the curvature tensor. In the model the curvature is a combination of products of the projections to $K$, to $\nabla V$ and to the spheres, with coefficients that depend on $r$ only. So these expressions are smooth in $V>0$ and polynomial in $dV,K^\flat,g$. On $D$ define
$$a_1=|\nabla V|^2+V^2w_m(V)^2,\quad a_2=\nabla^2V-\mathcal H,\quad a_3=\mathrm{Riem}-\mathcal R .$$
They are continuous and vanish on $U\cup\Sigma$. On every compact subset of $D$:

(α) $|a_2|\le C(|a_1|+|a_3|)$. Indeed $\nabla^2V(A,B)=-V\,g(R(e_1,A)B,e_1)$ for $A,B\perp K$, $\nabla^2V(K,A)=0$ and $\nabla^2V(K,K)=-(\nabla_KK)V=V|\nabla V|^2$, and the same relations hold in the model.

(β) $|\nabla a_1|\le C(|a_1|+|a_3|)$. Indeed $\nabla a_1=2\nabla^2V(\nabla V,\cdot)+(V^2w_m^2)'dV$, and the same expression is $0$ in the model. An algebraic expression in $V,dV,K^\flat,g$ that vanishes for all data with $g(K,K)=V^2$, $g(K,\nabla V)=0$, $|\nabla V|^2=-V^2w_m^2$ is $O(|a_1|)$ for data with $g(K,K)=V^2$, $g(K,\nabla V)=0$. All data of the first kind at a point are linearly isometric to data of the model.

(γ) For fixed $c,d$ consider $F_{ab}=(a_3)_{abcd}$ as a two-form. Then $|dF|+|\mathrm{div}F|\le C(|a_1|+|a_3|)$ in the sense of distributions. Indeed the second Bianchi identity and $\nabla^aR_{abcd}=\nabla_cR_{bd}-\nabla_dR_{bc}=0$ hold in the sense of distributions for a $C^2$ Einstein metric (by mollification). Furthermore $\nabla K^\flat$ is algebraic, $\nabla_\mu K_\nu=V^{-1}(\partial_\mu V\,K_\nu-\partial_\nu V\,K_\mu)$, and $\nabla dV=\mathcal H+a_2$. So $\nabla\mathcal R$ is an algebraic expression plus $O(|a_2|)$, and its antisymmetrisation and its contraction vanish in the model. Now use the principle in (β).

*Energy.* Let $\hat\delta$ be an auxiliary $C^1$ Riemannian metric, used to sum over $c,d$, and $T_{ab}=\sum\bigl(F_{ae}F_b{}^e-\frac14g_{ab}|F|^2\bigr)$, the sum of Maxwell tensors. In every dimension $T(Z,Z')\ge0$ for future causal $Z,Z'$, and $T(\hat n,\hat n)\ge c|a_3|^2$ for a unit timelike field $\hat n$. By (γ) and mollification (the system $dF$, $\mathrm{div}F$ is of first order with $C^1$ coefficients, so Friedrichs' lemma applies to the continuous $F$) the current $j^a=-T^a{}_b\hat n^b+a_1^2\hat n^a$ satisfies $|\mathrm{div}\,j|\le C(|a_1|^2+|a_3|^2)$ on compact sets. Let $p$ be an interior point of $D^+(\Sigma)$. Then $\mathcal K=J^-(p)\cap J^+(\Sigma)$ is compact. Let $\tau$ be a $C^1$ time function on $D$ with timelike gradient. Apply the divergence theorem on $\mathcal K\cap\{\tau\le s\}$. The flux through $\Sigma$ vanishes, and the flux through the achronal Lipschitz boundary of $J^-(p)$ has the good sign, because $j$ is future causal. So $e(s)=\int_{\mathcal K\cap\{\tau=s\}}(|a_1|^2+|a_3|^2)$ satisfies $e(s)\le C\int_{-\infty}^se$, and $e=0$ by Gronwall. So $a_1=a_2=a_3=0$ on the interior of $D^+(\Sigma)$. $\square$

**Step 4 ($\Sigma$ is a Cauchy surface of $D$).** We use the following facts for $C^2$ metrics from Chruściel, *Elements of causality theory*. (F1) [Prop. 2.9.7] If $p\in D^+(\Sigma)$ then $I^-(p)\cap J^+(\Sigma)\subset D^+(\Sigma)$. (F2) [Thm. 2.9.13] For $\Sigma$ acausal and spacelike, a point $p$ in the future of $\Sigma$ lies in the interior of $D^+(\Sigma)$ if and only if $J^-(p)\cap\Sigma$ is nonempty and compact. (F3) [Cor. 2.8.4] In a globally hyperbolic spacetime $J^-(p)=\overline{I^-(p)}$.

Let $\mathring D^+$ be the interior of $D^+(\Sigma)$ in $I^+(\Sigma)$. On it $w=w_m(V)>0$ by Step 3, so $\nabla V$ is timelike and $V$ increases to the future. The integral curves of $\nabla V$ run back to $\Sigma$ and define a continuous projection $\pi:\mathring D^+\to\Sigma$. Let $x$ be the coordinate on $\Sigma\cong\mathbb R\times S$. As $\theta(\nabla V)=0$ and $d\theta=0$, $\theta=d(x\circ\pi)$. Write $x$ for $x\circ\pi$.

*Bounded displacement.* For a causal vector $Z$, (1.2) gives $|\theta(Z)|\le|g(n,Z)|/V$, and $|dV(Z)|=wV|g(n,Z)|$. So along every causal curve in $\mathring D^+$ the total variation of $x$ is at most
$$X_0:=\int\frac{dV}{w_mV^2}=\kappa\int\frac{dr}{P(r)}\quad\text{over the part of } I \text{ beyond } c .$$
This is finite: $P\sim r^2/(m+1)$ as $r\to\infty$ and $P\sim\mathcal Mr^{1-m}$ as $r\to0$. For Nariai $X_0=1/c$.

*No boundary.* $O=U\cup\Sigma\cup\mathring D^+$ is open. Suppose $O\ne D$. Then there is $z\in D\cap\partial O$. By Step 2, $z\in U'$ and $z=\lim p_j$ with $p_j\in\mathring D^+$. Let $b\in I^-(z)\cap U'$. For large $j$, $p_j\in I^+(b)$. A past inextendible timelike curve from $p_j$ through $b$ meets $\Sigma$. It does so after $b$, because otherwise $b\in U$. So $b\in I^+(\Sigma)$, and $b\in D^+(\Sigma)$ by (F1). The set $I^-(z)\cap U'$ is open, so it lies in $\mathring D^+$. Choose $b_i\in I^-(z)\cap U'$ on a timelike curve that increases to $z$. Every $a\in I^-(z)\cap\Sigma$ satisfies $a\ll b_i$ for large $i$, so $|x(a)-x(b_1)|\le|x(a)-x(b_i)|+|x(b_i)-x(b_1)|\le2X_0$. So $I^-(z)\cap\Sigma$ is nonempty and contained in the compact set $C=\{|x-x(b_1)|\le2X_0\}\subset\Sigma$. If $a\in J^-(z)\cap\Sigma$ is not in $I^-(z)$, it is joined to $z$ by a null geodesic. This is not orthogonal to the spacelike $\Sigma$, so a variation with the first endpoint moving in $\Sigma$ makes it timelike, and $a$ is a limit of points of $I^-(z)\cap\Sigma$. So $J^-(z)\cap\Sigma\subset C$. By (F3) it is closed, so it is compact. By (F2), $z\in\mathring D^+\subset O$, a contradiction. So $D=O$. $\square$

**Step 5 (Part 1).** On $D=U\cup\Sigma\cup\mathring D^+$ the defects vanish. $\pi$ extends to $D$ (on $U$ follow $\nabla V$ to the future). Define $\Upsilon:D\to\mathbb R\times I\times S$, $\Upsilon(p)=(x(\pi p),r(p),y(\pi p))$. By $a_1=0$, $g=V^2\theta^2-dV^2/(w_mV)^2+\hat g$ with $\hat g$ the metric of the spheres, and $a_2=0$ determines $L_{\nabla V}\hat g$ as in the model. So $\hat g=r^2\pi^*\Omega$ and $\Upsilon$ is a local isometry into the exact region. It is injective, since $V$ is strictly monotone on the integral curves of $\nabla V$ and each curve meets $\Sigma$ once. It is $K$-equivariant, and $\Upsilon(U)$ is the full collar. This is Part 1.

**Step 6 (Parts 2 and 3).** Let $H_2$ be any end of $D$, with its collar $U_2=F_2(\mathbb R\times I'\times S_2)$ and slices $\Sigma^2_v=\{V=v\}\cap U_2$ for small $v$, by Theorem A and Step 1. $V\to0$ at $H_2$. In the exact region a level $\{V=v\}$ is one connected slice, and for $v<V_0$ this slice is $\Sigma^1_v\subset U$. So $\Sigma^2_v\subset\Sigma^1_v$. Both are connected manifolds of the same dimension, and $\Sigma_v^2$ is complete, so it is open and closed in $\Sigma^1_v$. Hence $\Sigma^2_v=\Sigma^1_v$ for small $v$, and the collars coincide.

In the collar let $T_i$ be a transversal through a section of $H_i$ with the coordinate $\rho$ of Lemma 3, so $K^\flat(\partial_\rho)\to b>0$. Then $\theta(\partial_\rho)=K^\flat(\partial_\rho)/V^2=\frac1{b\rho^2}(1+o(1))$. So on $T_i\cap D$, $x\to-\infty$ if $D$ is on the side $\rho>0$ and $x\to+\infty$ if it is on the side $\rho<0$. Since $V$ increases to the future in the common collar, $D$ lies to the future of both horizons. The null vector $L$ of Lemma 2 points to the side $\rho>0$, as $K^\flat(L)=1$. If $K$ is future directed on $H_i$, $L$ is past directed (two future null vectors have a nonpositive product), so $D$ is on the side $\rho<0$ and $x\to+\infty$ at $H_i$. If $K$ is past directed on $H_i$, $x\to-\infty$ at $H_i$.

Suppose that $H_1$ and $H_2$ belong to the same end, say $x\to+\infty$. The coordinate $v=x+\epsilon\kappa\int dr/P$ that stays finite at the horizon has the same sign $\epsilon$ for both. By Theorem A the curve $r\mapsto(v,r,y)$, $r\to r_0$ with $v,y$ fixed, converges in $M$ to the point $(v,y)$ of $H_1$ and also to the point $(v,y)$ of $H_2$. $M$ is Hausdorff, so the two points agree for all $(v,y)$, and $H_1=H_2$. So each of the two ends carries at most one horizon, and if there are two, $K$ is future directed on the one at $x\to+\infty$ and past directed on the one at $x\to-\infty$. Reversing the time orientation exchanges the two words. $\blacksquare$

## 7. What is used and what is not claimed

- The proof uses $C^2$ twice in an essential way: bounded curvature gives $|Dw|=O(V)$, and $\alpha\in C^1$ gives $w\to1$, $k\to0$. We do not claim that $C^2$ is optimal.
- For $d>4$ the assumption of constant curvature of $S$ is part of the question. Other Einstein sections are not treated.
- Theorem B needs global hyperbolicity (see the example in Section 0), completeness of $K$, and that $D$ does not cross a horizon of $K$. A region that crosses horizons is treated by applying the theorem to its parts between horizons.
- Nothing is said about $\Lambda\le0$, about charged or rotating horizons, or about non-degenerate multi-black holes, which do exist for $\Lambda>0$.
E
grep -n ';' proof.md | head; wc proof.md
````

### TOOL RESULT  2027-01-01T07:29:12

````
272  6200 49950 proof.md
````

### TOOL CALL Bash  2027-01-01T07:30:58

````
command:
cd /WORK/out
cat > ../fix.py <<'E'
import re
p='proof.md'; s=open(p).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:60]); s=s.replace(a,b)
i=s.index("Suppose that $\\psi$ is not constant, with minimum"); j=s.index("Near the extremum at $\\psi_i$ it tends")
s=s[:i]+r"""Suppose that $\psi$ is not constant, with minimum $\psi_1$ and maximum $\psi_2$. At a critical point $z$ of $\psi$ we have $\lambda(z)\neq0$. Otherwise along every unit speed geodesic from $z$ the function $\psi$ solves the ordinary differential equation $\psi''=q/\psi^2-\psi/3$ with $\psi'(0)=0$ and with right side $0$ at $\psi(z)$, so $\psi$ is constant on every geodesic from $z$, hence constant on $S^2$. So the Hessian $\lambda\gamma_S$ is definite at every critical point. All critical points are nondegenerate extrema, and on $S^2$ there are exactly two, one at $\psi_1$ and one at $\psi_2$. So $f>0$ on $(\psi_1,\psi_2)$, $f(\psi_1)=f(\psi_2)=0$, and the levels in between are circles of length $\ell$. Along the unit gradient field, $(\log\ell)'=\lambda/\sqrt f=(\log\sqrt f)'$, so $\ell/\sqrt f$ is constant. """+s[j:]
rep("on $TH$, $\\omega(K)=0$. From $0=d(","on $TH$, so $\\omega(K)=0$. From $0=d(")
rep(r"(for the sphere variable, $dy$ restricted to $\Pi$ is equal to that of the $C^1$ convergent graphs of Lemma 4(d))",
r"(For the sphere variable we argue as follows. In the coordinates $y'$ of Lemma 4(d) the map $y|_{S_t}$ is an isometry $\varphi_t$ from $\gamma_t$ to $r^2\Omega$. The metrics $\gamma_t$ converge in $C^1$, so $\partial^2\varphi_t$ is bounded by the connection formula below and $\{\varphi_t\}$ is precompact in $C^1$. The function $y$ is constant along $\partial_t$, and modulo $K$ we have $\partial_t=n/w=O(V)L=O(e^t)$, so the $\varphi_t$ converge uniformly as $t\to-\infty$. Hence they converge in $C^1$.)")
rep("The mechanism in words: nonspherical perturbations grow towards the horizon at least like $e^{-\\delta |t|}$ cannot hold them small, while bounded curvature forces decay like $V$. The weight $e^{-t/2}$ separates the two.",
"The mechanism in words. The energy $\\Phi$ of the nonspherical part cannot decay towards the horizon faster than any function that is $o(e^{t/2})$ would require, since $e^{-t/2}\\Phi$ grows in that direction. Bounded curvature forces $\\Phi=O(e^{t})$ along a sequence. Only $\\Phi=0$ satisfies both.")
rep("The energy $\\Phi$ of the nonspherical part cannot decay towards the horizon faster than any function that is $o(e^{t/2})$ would require, since $e^{-t/2}\\Phi$ grows in that direction.","Towards the horizon the quantity $e^{-t/2}\\Phi$ does not decrease.")
rep("then $T$ so small that","then $T$ so negative that")
rep("This is a property of the known one-parameter-free solution and not a multi-black hole.","This is a property of the known exact solution and not a new multi-black hole.")
rep("is the range","is the range",0) if False else None
rep("*No boundary.* $O=U\\cup\\Sigma\\cup\\mathring D^+$ is open.",
r"*No boundary.* $O=U\cup\Sigma\cup\mathring D^+$ is open. To see this near $z_0\in\Sigma$, let $p_i\to z_0$, $p_i\in U'$. If $J^-(p_i)\cap\Sigma$ were not contained in a given small compact neighbourhood $W$ of $z_0$ for large $i$, causal curves from $\Sigma\setminus W$ to $p_i$ would enter $W$ at points $e_i\in U'\cup\Sigma$ with a limit $e\in\partial W$. The causal relation is closed in a globally hyperbolic spacetime, so $e\in J^-(z_0)\setminus\{z_0\}\subset U$. This is impossible, because $U$ is open and disjoint from $U'\cup\Sigma$. So $J^-(p_i)\cap\Sigma$ is compact. It is nonempty for $p_i$ near $z_0$. By (F2) $p_i\in\mathring D^+$.")
rep("So along every causal curve in $\\mathring D^+$ the total variation","If a causal curve runs from $\\Sigma$ to a point of $\\mathring D^+$, all its points after the first lie in $\\mathring D^+$ by (F2). So along every such curve, and along every causal curve in $\\mathring D^+$, the total variation")
rep("It does so after $b$, because otherwise $b\\in U$.","The intersection point lies to the past of $b$, because otherwise $b\\in U$.")
rep("Since $g$ is $C^2$ and $\\nabla\\nabla K","Here isometries are as regular as the atlas allows. Since $g$ is $C^2$ and $\\nabla\\nabla K")
rep(" Here isometries are as regular as the atlas allows."," ") 
open(p,'w').write(s)
v=open('verify.py').read(); v=v.replace("constants of Lemmas 9 and 10 (exact)","constants of Lemma 10 (exact)")
open('verify.py','w').write(v)
E
python3 -I ../fix.py && grep -c ';' proof.md; grep -n "  Since \$g\|Towards the horizon the" proof.md | cut -c1-200
(python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; cat check_output.txt | cut -c1-210)
````

### TOOL RESULT  2027-01-01T07:31:02

````
0
5:$M$ is a Hausdorff manifold of dimension $d\ge 4$ with a $C^3$ atlas, $g$ is a Lorentzian metric of class $C^2$ (signature $-+\dots+$), $\mathrm{Ric}(g)=\Lambda g$ with $\Lambda>0$, and $K$ is a Kil
205:The mechanism in words. Towards the horizon the quantity $e^{-t/2}\Phi$ does not decrease. Bounded curvature forces $\Phi=O(e^{t})$ along a sequence. Only $\Phi=0$ satisfies both.
exit 0
   [ok] d=4: residuals max 2.47e-47, |Dw|^2=0.000124, |khat|^2=0.00294 (both nonzero)
   [ok] d=5: residuals max 5.38e-47, |Dw|^2=9.42e-05, |khat|^2=0.00281 (both nonzero)
   [ok] negative control: a metric with another cosmological constant fails (residual 0.625)
CLAIM 1: PASS  reduced equations (Lemma 5) on inhomogeneous exact solutions, 50 digits
   [ok] m=2: |G' - formula|, |(2S)' - formula| <= 8.4e-15, smallest |G'| 0.59
   [ok] m=3: |G' - formula|, |(2S)' - formula| <= 8.2e-14, smallest |G'| 11
   [ok] negative control: wrong coefficient of |Dw|^2 fails (error 0.17)
CLAIM 2: PASS  identities (G) and (S) of Lemma 8 for random data on tori, m = 2, 3
   [ok] mu_1=m/(m-1), mu_2-2=4/(m-1), (m-1)mu_2-m=m+2, m=2..40, exact fractions
   [ok] S^3 TT direction (1, -1, 0): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] S^3 TT direction (1, 1, -2): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] S^3 TT direction (3, -1, -2): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] functional > 0 on 500 random left-invariant metrics (smallest 0.0133)
CLAIM 3: PASS  constants of Lemma 10 (exact) and the second variation in an explicit case
   [ok] direction (1, -1, 0): constraint 7.7e-12, G identity rel. error 5.4e-9, G(t=0)=0.000124, G(t=-5)=0.0169
   [ok] direction (1, 1, -2): constraint 1.3e-11, G identity rel. error 5.3e-9, G(t=0)=0.000372, G(t=-5)=0.0498
   [ok] direction (2, -3, 1): constraint 1.6e-11, G identity rel. error 5.7e-9, G(t=0)=0.000217, G(t=-5)=0.0299
CLAIM 4: PASS  nonlinear homogeneous vacuum solutions, d=5: G identity holds and e^{-t/2}G grows towards the horizon
   [ok] d=4..12: P'=(2r/(m+1))(1-(r0/r)^(m+1)), P(r0)=P'(r0)=0, P''(r0)=2, Ric=g, and int dr/P finite away from r0
   [ok] negative control: a non-extremal mass has no double zero at r0
CLAIM 5: PASS  the exact outer and inner regions (Lemma 12 and Theorem B)
ALL CLAIM CHECKS PASS
````

### TOOL CALL Bash  2027-01-01T07:31:33

````
command:
cd /WORK/out
cat > ../add.py <<'E'
v=open('verify.py').read()
new = r'''
# Inhomogeneous nonlinear initial data in d=4 (m=2) that solve both constraints exactly.
# gamma=(1+u)Omega with u orthogonal to l=0,1, khat=kap(e1e1-e2e2), kap=(1-c^2)p(c), c=cos(theta). Then w=W-H/2 with
# dW/dc=kap_c+kap*u_c/(1+u)-2cp, and the Hamiltonian constraint is a quadratic equation for H.
from numpy.polynomial import legendre as Le
def data4(de, seed, c0=1.0):
    rng = np.random.default_rng(seed); n = 80; c, wt = Le.leggauss(n); s2 = 1-c*c
    der = lambda f: Le.legval(c, Le.legder(fit(f))); fit = lambda f: np.array([(2*l+1)/2*(wt*f*Le.legval(c, np.eye(l+1)[l])).sum() for l in range(60)])
    u = de*Le.legval(c, np.r_[0, 0, rng.normal(size=4)]); p = de*Le.legval(c, rng.normal(size=4)); kap = s2*p; uc = der(u)
    W = Le.legval(c, Le.legint(fit(der(kap)+kap*uc/(1+u)-2*c*p))); W = W-(wt*W).sum()/2+c0
    phi = np.log(1+u)/2; R = 2/(1+u)*(1-der(s2*der(phi)))
    H = 2*W-np.sqrt(4*W*W-2*(2+2*kap**2-R)); w = W-H/2
    I = lambda f: 2*np.pi*(wt*f*(1+u)).sum(); A = I(1+0*c); eta = H-I(H)/A; om = w-I(w)/A; D2 = s2*der(w)**2/(1+u)
    k2 = 2*kap**2+H*H/2; X = H/w; kDD = (kap+H/2)*D2
    Q = I(eta**2+4*eta*om+2*om**2+D2/w**2)
    dQ = (2*I(eta**2)-2*I(eta*k2/w)+I(X*eta**2)+I(-4*D2/w**4+3*H*D2/w**3-2*kDD/w**3)+4*I((H-k2/w)*om)+4*I(D2/w**2)
          +4*I((eta+om)*(1/w-w-H))+4*I(X*eta*om)+2*I(X*om**2))
    Es = I(eta**2+om**2+D2); N2 = Es+I(2*kap**2)+2*np.pi*(wt*(u*u+s2*uc**2)).sum()
    l1 = (abs((wt*eta*c).sum())+abs((wt*om*c).sum()))*2*np.pi
    return Q, dQ, Es, N2, l1
small = [[data4(10.0**-e, s) for s in range(40)] for e in (2, 3, 4)]
sl = [max(x[4]/x[3]**.5 for x in row) for row in small]
ok &= sub(sl[1] < sl[0]/5 and sl[2] < sl[1]/5, "d=4 exact nonlinear constraint data: l=1 part of (eta,varpi) over N = "+", ".join(f"{x:.1e}" for x in sl)+" for amplitudes 1e-2, 1e-3, 1e-4")
lo = min(x[0]/x[2] for x in small[2]); up = max((x[1]-x[0]/2)/x[2] for x in small[2])
ok &= sub(lo > 0.1 and up < -0.05, f"same data: Q/E_s >= {lo:.3f}, (Q'-Q/2)/E_s <= {up:.3f} (E_s the scalar energy)")
'''
mark='report(3, ok,'
assert v.count(mark)==1
v=v.replace(mark,new.lstrip('\n')+mark)
v=v.replace("|(2S)' - formula|","|Q' - formula|").replace("identities (G) and (S)","identities for G' and Q'")
v=v.replace("constants of Lemma 10 (exact) and the second variation in an explicit case","Lemma 10: constants (exact), second variation on S^3, and the estimates on nonlinear constraint data")
open('verify.py','w').write(v)
E
python3 -I ../add.py; (time python3 -I verify.py) > check_output.txt 2>runs/time.txt; echo "exit $?"; grep -A12 "CLAIM 2" check_output.txt | cut -c1-230; tail -1 check_output.txt; grep real runs/time.txt; rm runs/time.txt
````

### TOOL RESULT  2027-01-01T07:31:41

````
exit 0
CLAIM 2: PASS  identities for G' and Q' of Lemma 8 for random data on tori, m = 2, 3
   [ok] mu_1=m/(m-1), mu_2-2=4/(m-1), (m-1)mu_2-m=m+2, m=2..40, exact fractions
   [ok] S^3 TT direction (1, -1, 0): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] S^3 TT direction (1, 1, -2): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] S^3 TT direction (3, -1, -2): functional/(|h|^2 vol) = 2.0, predicted (1/4)(6+2)=2
   [ok] functional > 0 on 500 random left-invariant metrics (smallest 0.0133)
   [ok] d=4 exact nonlinear constraint data: l=1 part of (eta,varpi) over N = 4.2e-02, 4.0e-03, 4.1e-04 for amplitudes 1e-2, 1e-3, 1e-4
   [ok] same data: Q/E_s >= 0.606, (Q'-Q/2)/E_s <= -0.317 (E_s the scalar energy)
CLAIM 3: PASS  Lemma 10: constants (exact), second variation on S^3, and the estimates on nonlinear constraint data
   [ok] direction (1, -1, 0): constraint 7.7e-12, G identity rel. error 5.4e-9, G(t=0)=0.000124, G(t=-5)=0.0169
   [ok] direction (1, 1, -2): constraint 1.3e-11, G identity rel. error 5.3e-9, G(t=0)=0.000372, G(t=-5)=0.0498
   [ok] direction (2, -3, 1): constraint 1.6e-11, G identity rel. error 5.7e-9, G(t=0)=0.000217, G(t=-5)=0.0299
CLAIM 4: PASS  nonlinear homogeneous vacuum solutions, d=5: G identity holds and e^{-t/2}G grows towards the horizon
ALL CLAIM CHECKS PASS
real	0m8.015s
````

### TOOL CALL Bash  2027-01-01T07:32:17

````
command:
cd /WORK/out
rm -f runs/v.log; rmdir runs src 2>/dev/null
T=/TOOLS
(python3 -I $T/list_issues.py PC-5836 > ../iss.log 2>&1) & (python3 -I $T/list_citing.py 2611.11495 --grep finite,regularity,rigidity,C2 > ../cit.log 2>&1) & 
cat > README.md <<'E'
# No C^2 extremal static multi-black holes with positive cosmological constant

**Answer: no.** Let d >= 4, Lambda > 0, Ric(g) = Lambda g with g only C^2 (on and off the horizon), and let K be a hypersurface-orthogonal Killing field that generates a degenerate horizon with compact section (any compact section for d = 4, constant curvature for d > 4).

- **Theorem A (local).** Each side of the horizon is exactly extremal Schwarzschild-de Sitter or Nariai, and the two sides fit together to the exact solution. No Taylor expansion, no analyticity and no higher differentiability is used.
- **Theorem B (global).** Let D be a connected, globally hyperbolic, K-invariant region that borders such a horizon and does not cross a horizon of K (K complete). Then D is an open part of one exact outer, inner or half Nariai region. Its only possible degenerate horizon components are the two opposite ends x -> +infinity and x -> -infinity of that one exact solution, and K is future directed on one and past directed on the other. Three components, or two with the same time orientation of K, are impossible.

**How to read the two ends.** The exact extremal Schwarzschild-de Sitter outer region already has two horizon ends. That is the known solution and not a new multi-black hole. If one counts these two ends as "two components", they are the only example, and it is exact.

**Meaning of "regular connected region".** The question does not define it. We take it as globally hyperbolic. `proof.md` (Section 0) gives a simple cut-and-paste example with four horizon ends which shows that without such a condition the question is trivial. That example is singular at a removed edge.

## Idea of the proof
With V = |K| as time the horizon is at t = log V -> -infinity. A C^2 metric has bounded curvature, which forces the gradient of the lapse to be O(V). An energy Phi, built from w, H and the functional Y_m Vol^(1-2/m) - int R, controls the whole nonspherical part, including the transverse-traceless part for d > 4. Exact identities, in which all second derivatives cancel, give Phi' <= Phi/2 near the horizon. So exp(-t/2) Phi does not decrease towards the horizon, while Phi = O(exp(t)) along a sequence. Hence Phi = 0. For the global part, curvature defect tensors solve a homogeneous linear hyperbolic system, and the finite range of x along causal curves excludes a Cauchy horizon.

## Claims
All five are proved in `proof.md`. The program tests the ingredients named here. Its PASS lines are not a proof of Claims 4 and 5.

1. The reduced static equations at C^2 regularity (Lemma 5). Tested on inhomogeneous exact solutions in d = 4, 5 with 50 digits.
2. The two exact energy identities (Lemma 8). Tested on random data on tori, m = d-2 = 2, 3.
3. The coercivity and l = 1 estimates (Lemmas 9 and 10). Tested: constants in exact fractions for d = 4 to 42, the second variation on S^3, and nonlinear constraint data in d = 4.
4. Theorem A. Tested: its energy mechanism on nonlinear nonspherical vacuum solutions in d = 5.
5. Theorem B. Tested: the properties of the exact regions which it uses, d = 4 to 12.

## Reproduce
`python3 -I verify.py` (numpy, sympy, mpmath, about 10 seconds). The output is in `check_output.txt`. Each of the tests of Claims 1, 2 and 5 contains a negative control.

## Closest earlier results and what is new
- Katona and Lucietti, arXiv:2309.04238, Theorem 1: the local statement for analytic metrics. They write: "It is therefore possible that extremal multi-black holes in de Sitter may exist under weaker differentiability assumptions."
- arXiv:2611.11495v1, Corollary 4.14: the local statement for metrics of class C^K(d), K(d) = n_0(d) + floor((d-2)/2) + 26, with smooth horizon, generator and section. Its Discussion leaves the least regularity open.
- A public repository (nikkilkuang, physics-commons-solutions, folder PC-5860) states C^10 uniqueness for rotating horizons in d = 4 with 0 < z < z_*. It says that the proof is omitted, and the static case is not in its range.
- New here: C^2 for every d >= 4, no smoothness of horizon or section assumed, and the global exclusion at C^2.

## What stays open
Whether C^2 is the lowest regularity. Sections for d > 4 that do not have constant curvature. Charged and rotating horizons. Regions that are not globally hyperbolic.
E
cat > summary.json <<'E'
{
 [setup field],
 "claim": "full solution",
 "title": "No: every C^2 static extremal horizon with Λ>0 is exact Schwarzschild-de Sitter or Nariai, all d≥4",
 "open_part": "The whole question: whether two or more degenerate black-hole horizon components can exist in one regular static vacuum region with positive cosmological constant when the metric is only C^2 across the horizons, for all d at least 4.",
 "builds_on": "None",
 "result": "No multi-black hole exists in this class. Let $d \\ge 4$, $\\Lambda > 0$, $Ric(g) = \\Lambda g$ with $g$ only $C^2$, and let $K$ be a hypersurface-orthogonal Killing field that generates a degenerate horizon with compact section (of constant curvature if $d > 4$). Theorem A: near the horizon the metric is exactly extremal Schwarzschild-de Sitter or Nariai, on both sides. Theorem B: let $K$ be complete and let $D$ be a connected globally hyperbolic $K$-invariant region that borders such a horizon and contains no point where $K$ is null or zero. Then $D$ is an open part of one exact region. Its only possible degenerate horizon components are the two opposite ends of this one exact solution, and $K$ is future directed on one and past directed on the other. So three components, or two with the same time orientation of $K$, are impossible. The two ends of the exact extremal Schwarzschild-de Sitter region are the known solution and are stated openly as such. \"Regular connected region\" is read as globally hyperbolic, and a cut-and-paste example shows that some such condition is needed.",
 "checker_note": "The theorems are proved in proof.md. The program checks their ingredients: the reduced equations on inhomogeneous exact solutions (50 digits), both energy identities on random data, the coercivity estimates, the energy growth on nonlinear nonspherical solutions in d=5, and the exact regions, with negative controls.",
 "sources": [
  "Katona, Lucietti, arXiv:2309.04238, https://arxiv.org/abs/2309.04238, the question, Theorem 1 for analytic metrics, the extremal metric",
  "Zhou, arXiv:2611.11495v1, https://arxiv.org/abs/2611.11495v1, Corollaries 4.12 and 4.14 and the Discussion (closest earlier result)",
  "arXiv:2611.11495 version 2, https://arxiv.org/abs/2611.11495, abstract, headings and selected lines, smooth finite determination",
  "Chrusciel, Elements of causality theory, arXiv:1110.6706, https://arxiv.org/abs/1110.6706, Corollary 2.8.4, Proposition 2.9.7, Theorem 2.9.13 for C^2 metrics",
  "nikkilkuang, physics-commons-solutions, folder PC-5860, https://github.com/nikkilkuang/physics-commons-solutions/tree/8a3cdaff2c6a03f020543bdb9ea15b36f0404321/PC-5860, selected lines, statement of C^10 uniqueness for rotating horizons in d=4",
  "Katona, doctoral thesis, Edinburgh 2024, https://era.ed.ac.uk/server/api/core/bitstreams/[id]/content, discussion chapter, poses the finite-differentiability question",
  "arXiv:2612.13691, https://arxiv.org/abs/2612.13691, abstract and headings, non-degenerate static multi-black holes with positive cosmological constant"
 ],
 "software": "SOFT",
 "notes": [
  "Method: the norm of K as time, curvature bound gives decay O(V) of the lapse gradient, exact energy identities without derivative loss, coercivity in a slice gauge, then a hyperbolic system for curvature defects and a no-Cauchy-horizon argument.",
  "Hypotheses: g in C^2 on and off the horizon, compact section, constant curvature section for d>4. Theorem B also needs K complete and D globally hyperbolic without crossing a horizon of K.",
  "Closest earlier result: arXiv:2611.11495v1, Corollary 4.14, local, for C^K(d) metrics with K(d) at least 27 and smooth horizon and section. New: C^2 for all d, no smoothness of horizon or section, and the global exclusion.",
  "The analytic case is Theorem 1 of arXiv:2309.04238.",
  "Open: the lowest possible regularity, other sections for d>4, charged and rotating horizons, regions that are not globally hyperbolic."
 ],
 [setup field]
}
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/1110.6706 (Chrusciel, Elements of causality theory). Corollary 2.8.4, Proposition 2.9.7 and Theorem 2.9.13, all stated for C^2 metrics. Used in Step 4 of the global theorem.
- https://arxiv.org/abs/2611.11495v1, opened again. The statement and proof of Corollary 4.14, for the comparison in the README.
E
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Route found for all d at once: energy at the level of first derivatives of the slice metric, with the normalised total scalar curvature as the potential energy. Both identities confirmed on random data.
- $(date -u '+%Y-%m-%d %H:%M') UTC. First run of the checker failed in Claim 1 because the nontriviality threshold (size of the lapse gradient) was larger than its value at the test point. The residuals were below 1e-46. Point and threshold changed.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Global step: a closed acausal slice need not be a Cauchy surface. Solved with curvature defect tensors and the bounded range of x along causal curves.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Own line-by-line check of the proof. Repaired: critical points for d = 4, convergence of the sphere coordinate at the horizon, openness of the domain of dependence near the slice. Added a test with inhomogeneous nonlinear constraint data.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Repeated the public issue search, the citation search and the web search. No other answer and no C^2 result found.
E
python3 -I - <<'E'
import json,sys,numpy,sympy,mpmath
s=open('summary.json').read().replace('SOFT',f"Python {sys.version.split()[0]}, numpy {numpy.__version__}, sympy {sympy.__version__}, mpmath {mpmath.__version__}")
open('summary.json','w').write(s); d=json.loads(s); print(len(d['title']),d['software'], '\\,' in d['result'], '\\\\' in d['result'])
E
wait; tail -2 ../iss.log; tail -8 ../cit.log | cut -c1-170; grep -n ';' README.md summary.json sources.md log.md | head; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|notes\.md' *.md summary.json verify.py; ls
````

### TOOL CALL WebSearch  2027-01-01T07:32:18

````
query:
static vacuum Einstein positive cosmological constant convergence to Nariai cylinder rigidity degenerate horizon energy estimate low regularity uniqueness theorem

mode:
standard
````

### TOOL RESULT  2027-01-01T07:32:23

````
98 Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1 False False
[1]-  Done                    ( python3 -I $T/list_issues.py PC-5836 > ../iss.log 2>&1 )
[2]+  Done                    ( python3 -I $T/list_citing.py 2611.11495 --grep finite,regularity,rigidity,C2 > ../cit.log 2>&1 )

1 issue(s) name PC-5836
  #11446 2026-12-28  [PC-5860] Solution: Partial result: conditional on a Diophantine condition Dio(n₀), real-analytic counterexamples of Petrov type I  type:solution,n
  #6431 2026-12-24  [PC-3465] Solution: Unconditional removal of horizon analyticity, global linearized Gutowski-Reall rigidity, and non-separable tor  type:solution,no-c
  #6329 2026-12-24  [PC-11026] Solution: Partial classification, D=5 topologies and local biaxiality, and D=6 rigidity for rotating vacuum near-horizo  type:solution,no-c
  #6137 2026-12-24  [PC-5094] Solution: A 107 × 153 partition certifies the Nariai coercivity test through z = 180152772/2³⁰  type:solution,checker-passed,accepted
  #5538 2026-12-23  [PC-5860] Solution: Analytic local uniqueness at ultracold and all non-resonant rotating extremal Kerr–(A)dS horizons, and exact r  type:solution,no
== papers that cite 2611.11495: 3, 2 with finite/regularity/rigidity/c2
  2026  Smooth ($C^\infty$) Hawking Local Rigidity at a Rotating Mean-Degenerate Horizon in Four-Dimensional Vacuum  
  2026  Local Non-Uniqueness and Finite-Jet Non-Determination of Four-Dimensional Vacuum Spacetimes Containing an Extremal Kerr Killing Ho  
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

### TOOL RESULT  2027-01-01T07:32:29

````
Web search results for query: "static vacuum Einstein positive cosmological constant convergence to Nariai cylinder rigidity degenerate horizon energy estimate low regularity uniqueness theorem"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1711.07024"},{"title":"s00205 023 01860 1","url":"https://link.springer.com/content/pdf/10.1007/s00205-023-01860-1.pdf"},{"title":"1 Introduction","url":"https://link.springer.com/10.1007/s00205-023-01860-1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1909.05941"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1408.2713"},{"title":"On the mass of static metrics with positive cosmological constant -- II","url":"https://arxiv.org/pdf/1711.07024"},{"title":"s00205 023 01860 1","url":"https://link.springer.com/doi/10.1007/s00205-023-01860-1"},{"title":"Rigidity of marginally outer trapped 2-spheres","url":"https://arxiv.org/pdf/1506.00611"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2309.04238"},{"title":"On the uniqueness of Schwarzschild–de Sitter spacetime","url":"https://ar5iv.arxiv.org/html/1909.05941"}]

The search turned up related literature on static vacuum metrics with positive cosmological constant, but nothing that matches the full query. No result addresses low-regularity uniqueness or a degenerate-horizon energy estimate directly.

- **Borghini and Mazzieri (arXiv 1711.07024, parts I and II):** These papers study a mass notion for static metrics with positive cosmological constant. Part II proves area bounds for black-hole-type and cosmological-type horizons, along with related rigidity statements. The first part established a positive mass statement, singling out de Sitter as the only static vacuum metric with zero mass.
- **Nariai limit (Springer, Arch. Rational Mech. Anal. 247:22, 2023, DOI 10.1007/s00205-023-01860-1):** This paper classifies well-behaved static vacuum solutions with positive cosmological constant using the geometry of the lapse's maximum set. It notes that the Nariai solutions can be defined as the limit of the Birmingham-Kottler solutions as the mass parameter approaches its maximum. Its uniqueness result for Schwarzschild–de Sitter covers the mass range up to the Nariai value in dimension three.
- **Rigidity in the Nariai setting:** Part II's rigidity statement compares a boundary curvature quantity against the Nariai section, and equality forces the scalar curvature inequality to become an equality, so the solution is a generalized Nariai triple (arXiv 1711.07024, items 6-3 and 6-4).
- **Extremal horizons (arXiv 2309.04238):** This paper shows that an analytic vacuum spacetime with positive cosmological constant containing a static extremal Killing horizon with a maximally symmetric compact cross-section must be locally isometric to extremal Schwarzschild–de Sitter or its Nariai near-horizon geometry. This is the closest match to the "degenerate horizon" aspect, though it assumes analyticity, which the query's low-regularity framing does not.

For the specific combination in the query (low regularity, convergence to the Nariai cylinder, and an energy estimate at a degenerate horizon), I would suggest a follow-up search on the arXiv 1909.05941 uniqueness paper and on extremal-horizon regularity results.


````

## ASSISTANT  2027-01-01T07:32:38

No competing answer and no C² result has appeared. I'm recording the self-review checklist, correcting how the log describes its timestamps, and running the checker one last time from a clean state.

### TOOL CALL Bash  2027-01-01T07:32:43

````
command:
cd /WORK/out
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. The five entries before this one were written together at the end of the work (session start 07:08 UTC), so their common time is the time of writing. One more web search on the general theorem (convergence to the Nariai cylinder at low regularity) found nothing closer. Final run of the checker.
E
cat >> ../notes.md <<'E'
## Checklist (done)
- Bounds direction: no stored decimal enters the proof. verify thresholds are only test tolerances. Constants mu_l exact fractions.
- Printed numbers: README has none besides dimension ranges and run time.
- PASS lines: say what is tested, README states that Claims 4,5 rest on proof.md.
- Ends of ranges: m=2 (no TT, Yam=0, c_m=0) tested on T^2 and S^2 data, m=3 tested, Nariai (kappa=0) treated separately, both time orientations, Gamma nontrivial.
- Model: same K, same Lambda, C^2 on and off horizon. "Regular connected region" = globally hyperbolic, stated. Two ends of exact SdS stated openly.
- Claim type: full solution, conditional steps none. Closest earlier result named (2611.11495v1 Cor 4.14, PC-5860 repo).
- Issues and searches repeated at the end: nothing new.
E
python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep CLAIM check_output.txt | cut -c1-120; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['result']))"; grep -c ';' *.md; date -u
````

### TOOL RESULT  2027-01-01T07:32:51

````
exit 0
CLAIM 1: PASS  reduced equations (Lemma 5) on inhomogeneous exact solutions, 50 digits
CLAIM 2: PASS  identities for G' and Q' of Lemma 8 for random data on tori, m = 2, 3
CLAIM 3: PASS  Lemma 10: constants (exact), second variation on S^3, and the estimates on nonlinear constraint data
CLAIM 4: PASS  nonlinear homogeneous vacuum solutions, d=5: G identity holds and e^{-t/2}G grows towards the horizon
CLAIM 5: PASS  the exact outer and inner regions (Lemma 12 and Theorem B)
ALL CLAIM CHECKS PASS
[setup value] full solution 1092
README.md:0
log.md:0
proof.md:0
sources.md:0
Fri Jan  1 07:32:51 UTC 2027
````

## ASSISTANT  2027-01-01T07:32:52

Done.

## USER  2027-01-01T07:46:23

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T07:46:27

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; fold -s -w 240 notes_review.md | head -150; python3 -I /TOOLS/list_issues.py PC-5836 | tail -4
````

### TOOL RESULT  2027-01-01T07:46:28

````
Fri Jan  1 07:46:27 UTC 2027
.:
total 204
drwxrwxr-x    7 user user  4096 Jan  1 07:46 .
drwxrwxr-x 1991 user user 69632 Jan  1 07:44 ..
-rw-rw-r--    1 user user  2479 Jan  1 07:31 add.py
-rw-rw-r--    1 user user  6494 Dec 31 12:18 notes_statement.md
-rw-rw-r--    1 user user  1722 Jan  1 07:32 cit.log
-rw-rw-r--    1 user user 10202 Jan  1 07:02 code_search.md
drwxrwxr-x   10 user user  4096 Jan  1 07:07 dl
-rw-rw-r--    1 user user  4435 Jan  1 07:30 fix.py
drwxrwxr-x    2 user user  4096 Dec 31 12:12 input
-rw-rw-r--    1 user user   307 Jan  1 07:32 iss.log
-rw-rw-r--    1 user user  2166 Jan  1 07:32 notes.md
drwxrwxr-x    2 user user  4096 Jan  1 07:32 out
-rw-rw-r--    1 user user  4879 Dec 31 12:18 notes_plan.md
-rw-rw-r--    1 user user  6650 Jan  1 07:08 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 12:16 probe
-rw-rw-r--    1 user user 10594 Jan  1 07:46 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 07:07 runs
-rw-rw-r--    1 user user     0 Jan  1 07:46 setup_record.json.lock

out:
total 100
drwxrwxr-x 2 user user  4096 Jan  1 07:32 .
drwxrwxr-x 7 user user  4096 Jan  1 07:46 ..
-rw-rw-r-- 1 user user  4317 Jan  1 07:32 README.md
-rw-rw-r-- 1 user user  2156 Jan  1 07:32 check_output.txt
-rw-rw-r-- 1 user user  2432 Jan  1 07:32 log.md
-rw-rw-r-- 1 user user 50981 Jan  1 07:30 proof.md
-rw-rw-r-- 1 user user  4074 Jan  1 07:32 summary.json
-rw-rw-r-- 1 user user  2355 Jan  1 07:32 sources.md
-rw-rw-r-- 1 user user 13724 Jan  1 07:31 verify.py
   82  1810 10594 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2611.11495v1, Corollary 4.14 (local rigidity for C^{K(d)} metrics, K(d) = n_0(d) + floor((d-2)/2) + 26, smooth horizon, generator and section). Analytic case: Katona and Lucietti, arXiv:2309.04238, Theorem 1.
[setup line removed]

# Review report, PC-5836

Start 2027-01-01 07:32 UTC, end 07:46 UTC.

## 1. Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that settles it |
|---|---|---|
| d >= 4, Ric = Lambda g, Lambda > 0, connected spacetime | settled | Theorems A and B hold for every d >= 4 |
| metric only C^2 across each horizon | settled, with a weaker hypothesis | g is C^2 everywhere, also off the horizon. No smoothness of horizon, generator or section |
| common hypersurface-orthogonal Killing field, vanishing surface gravity (Katona-Lucietti convention) | settled | Section 0 definition: K^flat ^ dK^flat = 0, nabla_K K = 0 on H. K need not be timelike |
| sections compact in d = 4, maximally symmetric and compact in d > 4 | settled | Lemma 2 proves omega = 0 and the round metric at C^2. d = 4 needs no symmetry assumption |
| at least two disconnected compact degenerate horizon components | settled | Theorem B parts 2 and 3 |
| regular connected region for the same de Sitter end | settled under a reading | D connected, globally hyperbolic, K-invariant, no K-null point, K complete |
| construct an example or exclude it | settled
[... 9057 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:47:28

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py 1710.09669"
$P | head -40 | cut -c1-900; $P --grep timelike | head -12 | cut -c1-400; $P --grep "Theorem" | head -14 | cut -c1-200; $P --lines 125-172 | cut -c1-700
ls -la --time-style=full-iso fix.py add.py out/*.md runs | cut -c30-130
grep -n "^\*One side up\|^\*Across\|(γ)\|\*Proof.\* Let \$u_\\\\epsilon\|linearisation at\|crosses horizons\|^\*\*Why global\|Conventions" out/proof.md | cut -c1-160
````

### TOOL RESULT  2027-01-01T07:47:28

````
cache file: /PAPERS/1710.09669.txt (371 lines)
# Nonexistence of Degenerate Horizons in Static Vacua and Black Hole Uniqueness

arXiv:1710.09669 (fetched 2027-01-01)

## Abstract

We show that in any spacetime dimension $D\ge 4$, degenerate components of the event horizon do not exist in static vacuum configurations with positive cosmological constant. We also show that without a cosmological constant asymptotically flat solutions cannot possess a degenerate horizon component. Several independent proofs are presented. One proof follows easily from differential geometry in the near-horizon limit, while others use Bakry-Émery-Ricci bounds for static Einstein manifolds.

Full text source: arxiv html

section headings:
   11: # Nonexistence of Degenerate Horizons in Static Vacua and Black Hole Uniqueness
   30: ###### Abstract.
   34: ## 1. Introduction
   39: ###### Theorem 1 .
   59: ###### Theorem 2 .
  118: ### Acknowledgements
  122: ## 2. Degenerate Components of the Horizon
  124: ### 2.1. Degenerate horizons as asymptotic ends
  164: ###### Lemma 3 .
  170: ### 2.2. Near-horizon geometry
  195: ###### Proposition 4 .
  206: ### 2.3. The vanishing of $F$
  227: ###### Lemma 5 .
  231: ## 3. Application of Myers’ Theorem and the Splitting Theorem
  237: ###### Theorem 6 ( [ 13 , Theorem 5] ) .
  243: ###### Proposition 7 .
  249: ###### Theorem 8 ( [ 5 , Theorem 1.3] ) .
  255: ###### Proposition 9 .
  259: ###### Proof.
  266: ## 4. Synge Type Arguments and the Proof of Theorem 1
  326: ## References
  132: Here $V=\partial_{v}$ represents the timelike Killing field, $r=0$ coincides with the horizon, and $h_{ab}$ denotes the induced metric on $\mathcal{H}$ the horizon cross-section. The orbit space metric on a constant time slice $M^{n}$ is then given by
  138: Note that since the Killing field is timelike away from the horizon
  168: The derivation above used only ( 2.1 ) and the timelike nature of the static Killing field in the interior. The result did not require the Einstein equations to hold.
  202: may have a degenerate horizon, when this occurs the hypotheses of Proposition 4 are not satisfied. More precisely, in Schwarzschild-de Sitter $e^{-2\varphi}=1-2m/r-(\Lambda/3)r^{2}$ and the various horizons occur at the zeros of this function. In order for there to be three real roots the mass must 
  263: As a solution of the static vacuum equations with $\Lambda\geq 0$, $(M^{n},g)$ has nonnegative $(n+1)$-Bakry-Émery-Ricci curvature. The splitting theorem in [ 5 ] now applies to show that $M^{n}={\mathbb{E}}^{l}\times\mathcal{N}$ isometrically, for some $\mathcal{N}$ and $l\geq 1$. Moreover $-e^{-2\
   39: ###### Theorem 1 .
   57: An immediate consequence of part (iii) is a generalized version of the classical static black hole uniqueness result. In dimensions $D>4$ the uniqueness proofs [ 6 , 7 , 8 ] rely on the positiv
   59: ###### Theorem 2 .
  114: In particular we will exploit Bakry-Émery versions of Myers’ Theorem, the Splitting Theorem, and arguments used in the proof of Synge’s Theorem [ 12 ] .
  115: It is the purpose of this paper to introduce these techniques into the study of static black hole uniqueness, and thereby establish Theorem 1 . More precisely, Myers’ Theorem and the Splittin
  186: where $R_{ab}$ denotes the Ricci tensor associate with metric $h_{ab}$. If $\Lambda\geq 0$, then integrating the second equation in ( 2.8 ) and using the divergence theorem yields
  231: ## 3. Application of Myers’ Theorem and the Splitting Theorem
  233: In the last section, we showed how Proposition 4 (and thus much of Theorem 1 ) followed easily from the second of the two equations in ( 2.8 ). In this section, we show that parts (i) and (ii) 
  235: A classical result in Riemannian geometry asserts that a complete manifold with Ricci curvature bounded below by a uniform positive constant must have finite diameter. This is known as Myers’
  237: ###### Theorem 6 ( [ 13 , Theorem 5] ) .
  241: The sta
[... 7975 more characters cut ...]
````

## ASSISTANT  2027-01-01T07:47:37

Khuri–Woolgar is a different convention (K timelike off the horizon, smooth setting), as the reviewer says. I'll read its Theorem 1 precisely so I cite it correctly, then make all the edits.

### TOOL CALL Bash  2027-01-01T07:47:38

````
command:
cd /WORK; sed -n 34,56p /PAPERS/1710.09669.txt | cut -c1-900; sed -n 27,31p out/proof.md; sed -n 107,110p out/proof.md; sed -n 148p out/proof.md; sed -n 215,222p out/proof.md; sed -n 243,248p out/proof.md; sed -n 264,274p out/proof.md; cat out/log.md
````

### TOOL RESULT  2027-01-01T07:47:38

````
## 1. Introduction

In the classical proof of static vacuum black hole uniqueness, the last case to be considered was that in which degenerate components of the event horizon were present. As was shown in [ 3 , 4 ] , such black hole configurations
cannot occur. This result applies to the 4-dimensional setting with vanishing cosmological constant $\Lambda=0$. The authors in [ 4 ] also obtained certain restrictions in the higher dimensional setting and in the presence of a nonzero cosmological constant, but were ultimately unable to extend their result to these situations. The purpose of the present paper is to do just that for $\Lambda\geq 0$. The main result is as follows.

###### Theorem 1 .

(i)

There do not exist static vacuum black holes having a degenerate horizon component in the presence of a positive cosmological constant $\Lambda>0$ .

(ii)

A complete solution of the static vacuum equations with $\Lambda=0$ can have no more than one connected component of a degenerate horizon.

(iii)

A solution of the static vacuum equations with $\Lambda=0$ and having an asymptotically flat end 1 1
1

This refers to the standard notion of asymptotic flatness within the black hole uniqueness context, see eg. [ 7 ] .
cannot have a degenerate horizon component.

**Why global hyperbolicity is assumed.** Take two copies of the outer region, a closed ball $B\subset S^m$ and $c>r_0$. Cut both along $\{r=c,\ y\in B\}$, glue the lower side of each cut to the upper side of the other cut over the interior of $B$, and remove the edge $\{r=c,\ y\in\partial B\}$. The result is connected, smooth, vacuum and static with four degenerate horizon ends. It is singular at the removed edge and it is not globally hyperbolic. So some condition of this kind is needed to give "regular connected region" a meaning, and global hyperbolicity is the usual one for a domain of outer communications.

**Conventions.** $R(X,Y)Z=\nabla_X\nabla_YZ-\dots$, $\mathrm{Ric}(Y,Z)=\mathrm{tr}(X\mapsto R(X,Y)Z)$. For a Killing field $\nabla^2_{X,Y}K=-R(K,X)Y$ and $\Box K=-\mathrm{Ric}(K)=-K$. $C,c_0,c_1,\dots$ are positive constants.

---
**Lemma 6 (approximation).** On every compact interval $[t_1,t_2]$ there are $u_\epsilon\in C^2$, $H_\epsilon\in C^1$ with $u_\epsilon\to w$ in $C^1$, $H_\epsilon\to H$ uniformly, $\partial_tu_\epsilon=\frac1w-w-H_\epsilon$, and $\partial_tH_\epsilon+\mathrm{div}(w^{-2}Du_\epsilon)\to H-|k|^2/w$ uniformly.

*Proof.* Let $u_\epsilon$ be mollifications of $w$ in charts, glued by a partition of unity. In divergence form $\Box_qw=F\in C^0$ reads $\partial_i(a^{ij}\partial_jw)=\sqrt{|q|}F$ with $a^{ij}\in C^1$. The commutator $\partial_i[\varrho_\epsilon*(a^{ij}\partial_jw)-a^{ij}\varrho_\epsilon*\partial_jw]$ has, by Friedrichs' lemma, sup norm at most $C\|a\|_{C^1}\|\partial w\|_{C^0}$, and it tends to $0$ uniformly when $\partial w$ is smooth, so it tends to $0$ uniformly for $\partial w\in C^0$. Cut-off terms contain only $w$ and $\partial w$. So $\Box_qu_\epsilon\to\Box_qw$ uniformly. Put $H_\epsilon=(1-w^2-n(u_\epsilon))/w\in C^1$. Then $H_\epsilon\to H$, and $\partial_tu_\epsilon=w^{-1}n(u_\epsilon)=\frac1w-w-H_\epsilon$. In $\partial_tH_\epsilon$ the only second derivatives of $u_\epsilon$ occur in $-w^{-2}n(n(u_\epsilon))=w^{-2}\bigl[\Box u_\epsilon+Hn(u_\epsilon)-w\,\mathrm{div}(w^{-1}Du_\epsilon)\bigr]$, and $-w^{-1}\mathrm{div}(w^{-1}Du_\epsilon)=-\mathrm{div}(w^{-2}Du_\epsilon)-w^{-3}\langle Dw,Du_\epsilon\rangle$. All other terms converge uniformly to their values at $u=w$. By (v) the limit of $\partial_tH_\epsilon+\mathrm{div}(w^{-2}Du_\epsilon)$ is $H-|k|^2/w$. $\square$

and $c$ is then fixed by the mean of the trace. $(X,\gamma)\mapsto(E_1,E_2)\in L^p\times\Lambda_1^*$ is smooth near $(0,\gamma_0)$ and vanishes there. Let $\mathfrak c$ be the space of conformal Killing fields of $\gamma_0$. It is the orthogonal sum of the Killing fields and $\{\nabla f:f\in\Lambda_1\}$. Take $X=X'+\nabla f'$, $X'\in\mathfrak c^\perp$, $f'\in\Lam
[... 10398 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:48:30

````
command:
cd /WORK
cat > fix2.py <<'E'
import json
def edit(p,reps):
    s=open(p).read()
    for a,b in reps:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/proof.md',[
('It is singular at the removed edge and it is not globally hyperbolic. So some condition of this kind is needed to give "regular connected region" a meaning, and global hyperbolicity is the usual one for a domain of outer communications.',
 'It is singular at the removed edge and it is not globally hyperbolic. So connectedness alone is not enough, and "regular connected region" needs some further condition. We take global hyperbolicity, which is the usual one for a domain of outer communications. We do not claim that it is the weakest condition under which the theorem holds.'),
("$C,c_0,c_1,\\dots$ are positive constants.\n",
r"""$C,c_0,c_1,\dots$ are positive constants.

**Lemma 0 (regularity of isometries).** Let $\Psi$ be a $C^1$ local diffeomorphism with $\Psi^*g'=g$, where $g$ is a $C^2$ and $g'$ a smooth Lorentzian metric. Then $\Psi$ is $C^3$ and
$$\partial_i\partial_j\Psi^a=\Gamma(g)^k_{ij}\partial_k\Psi^a-\Gamma(g')^a_{bc}(\Psi)\,\partial_i\Psi^b\partial_j\Psi^c. \tag{0.1}$$
If $\Psi$ is $C^1$ up to a boundary hypersurface up to which $g$ is $C^2$, and $g'$ is smooth near the image, then $\Psi$ is $C^3$ up to this boundary.

*Proof.* $\Psi$ and its local inverse preserve the lengths of $C^1$ timelike curves. In small convex normal neighbourhoods the timelike geodesics are the unique longest causal curves between their endpoints, for $C^2$ metrics too. So $\Psi$ maps short timelike geodesics to timelike geodesics, with the affine parameter kept. Let $z$ be a point, $p$ a point in its near chronological past, and $X$ the field of unit tangents to the geodesics from $p$. The geodesic flow of a $C^2$ metric is $C^1$, so $X$ is $C^1$ near $z$, and $\nabla_XX=0$. For $u=\Psi^a$ the geodesic equation of $g'$ says that $Xu$ is differentiable along $X$ with the continuous derivative $X(Xu)=-\Gamma(g')^a_{bc}(\Psi)\,X\Psi^b\,X\Psi^c$. In the sense of distributions $X(Xu)=X^iX^j(\partial_i\partial_ju-\Gamma(g)^k_{ij}\partial_ku)$, where products of $C^1$ functions with second derivatives of $C^1$ functions are well defined. So $X^iX^jE_{ij}=0$, where $E_{ij}$ is the difference of the two sides of (0.1). The timelike vectors at $z$ form an open cone, so there are $d(d+1)/2$ choices of $p$ for which the tensors $X\otimes X$ are a basis of the symmetric tensors at $z$, and then also near $z$. The inverse of this linear system has $C^1$ coefficients. So $E_{ij}=0$. The right side of (0.1) is continuous, so $\Psi\in C^2$. As $\Gamma(g)\in C^1$, the right side is then $C^1$ and $\Psi\in C^3$. Near a boundary (0.1) holds inside, and its right side is continuous up to the boundary, so the same two steps apply. $\square$
"""),
("So $K$ is spacelike on both sides of $H$. We work on",
 "So $K$ is spacelike on both sides of $H$. In particular $K$ is not timelike on a side of a degenerate horizon of the class considered here. For $K$ timelike off the horizon, the nonexistence of degenerate horizon components in static vacua with $\\Lambda>0$ is Theorem 1(i) of Khuri and Woolgar, arXiv:1710.09669. We work on"),
(r"""The commutator $\partial_i[\varrho_\epsilon*(a^{ij}\partial_jw)-a^{ij}\varrho_\epsilon*\partial_jw]$ has, by Friedrichs' lemma, sup norm at most $C\|a\|_{C^1}\|\partial w\|_{C^0}$, and it tends to $0$ uniformly when $\partial w$ is smooth, so it tends to $0$ uniformly for $\partial w\in C^0$.""",
r"""For continuous functions $v_j$ consider $\mathcal C_\epsilon(v)=\partial_i[\varrho_\epsilon*(a^{ij}v_j)-a^{ij}\,\varrho_\epsilon*v_j]$. Explicitly
$$\mathcal C_\epsilon(v)(y)=\int\partial_i\varrho_\epsilon(y-z)\,(a^{ij}(z)-a^{ij}(y))\,v_j(z)\,dz-\partial_ia^{ij}(y)\,(\varrho_\epsilon*v_j)(y).$$
On a compact set $|a(z)-a(y)|\le C\epsilon$ on the support and $\int|\partial\varrho_\epsilon|\le C/\epsilon$, so $|\mathcal C_\epsilon(v)|\le C\|a\|_{C^1}\|v\|_{C^0}$ with $C$ independent of $\epsilon$. If $v$ is $C^1$, then $a^{ij}v_j$ and $v_j$ are $C^1$ and $\mathcal C_\epsilon(v)\to\partial_i(a^{ij}v_j)-\partial_i(a^{ij}v_j)=0$ uniformly. Since $C^1$ is dense in $C^0$, $\mathcal C_\epsilon(v)\to0$ uniformly for every continuous $v$. Take $v=\partial w$. (This is Friedrichs' lemma in the uniform norm.)"""),
(r"The linearisation at $(0,\gamma_0)$ in $X$ is $E_1\mapsto-\mathrm{div}(L_X\gamma_0)^\circ$, which depends only on $X'$ and is an isomorphism $\mathfrak c^\perp\cap W^{2,p}\to\mathfrak c^\perp\cap L^p$ (it is elliptic and self-adjoint with kernel $\mathfrak c$), and $E_2(f)\mapsto-2\int f\,\mathrm{div}X=2\int\langle X,\nabla f\rangle=2\mu_1\int f'f$, which is an isomorphism in $f'$.",
r"""We compute the derivative with respect to $X$ at $(0,\gamma_0)$. To first order $g_X=\gamma_0+L_X\gamma_0$.

For $E_1$: the trace-free part of $\gamma_0$ with respect to $g_X$ is that of $\gamma_0-g_X$, so it is $-(L_X\gamma_0)^\circ$ to first order, and the derivative of $E_1$ is $-\mathrm{div}(L_X\gamma_0)^\circ$. This operator is $\frac12\mathcal L^*\mathcal L$ up to a constant factor, where $\mathcal LX=(L_X\gamma_0)^\circ$. The symbol $\zeta\otimes X+X\otimes\zeta-\frac2m\langle\zeta,X\rangle\gamma_0$ of $\mathcal L$ is injective for real $\zeta\ne0$ and $m\ge2$, because its contraction with $\zeta\otimes X$ is $|\zeta|^2|X|^2+(1-\frac2m)\langle\zeta,X\rangle^2$. So the operator is elliptic and self-adjoint with kernel $\mathfrak c$. It depends only on $X'$ and is an isomorphism $\mathfrak c^\perp\cap W^{2,p}\to\mathfrak c^\perp\cap L^p$.

For $E_2$: $\mathrm{tr}_{g_X}\gamma_0=m-2\,\mathrm{div}X$, $f\circ\psi_X=f+X(f)$, $d\sigma_{g_X}=(1+\mathrm{div}X)d\sigma_0$ to first order, and $\int(X(f)+f\,\mathrm{div}X)d\sigma_0=0$. So the derivative of $E_2(f)$ is $-2\int f\,\mathrm{div}X=2\int\langle X,\nabla f\rangle=2\int\langle\nabla f',\nabla f\rangle=2\mu_1\int f'f$, which is an isomorphism in $f'$. The full derivative is block diagonal and invertible."""),
(r"$(v,r,y)$ extends to a $C^1$ chart up to and including $H$ near $S$ (For the sphere variable we argue as follows. In the coordinates $y'$ of Lemma 4(d) the map $y|_{S_t}$ is an isometry $\varphi_t$ from $\gamma_t$ to $r^2\Omega$. The metrics $\gamma_t$ converge in $C^1$, so $\partial^2\varphi_t$ is bounded by the connection formula below and $\{\varphi_t\}$ is precompact in $C^1$. The function $y$ is constant along $\partial_t$, and modulo $K$ we have $\partial_t=n/w=O(V)L=O(e^t)$, so the $\varphi_t$ converge uniformly as $t\to-\infty$. Hence they converge in $C^1$.). It is an isometry onto its image in the model, and the relation $\partial^2\Psi=\Gamma(g)\partial\Psi-\Gamma(\mathrm{model})\partial\Psi\,\partial\Psi$ shows that it is $C^3$ up to $H$.",
r"""the functions $v$ and $r$ have differentials that are continuous up to $H$, and the same holds for $y$ once its restriction to the spheres is controlled.

For this let $y'$ be the coordinates of Lemma 4(d) and $\varphi_t$ the map $y|_{S_t}$, an isometry from $\gamma_t$ to $r^2\Omega$. Let $f$ be a first spherical harmonic of $\Omega$. Then $F_t=f\circ\varphi_t$ solves $\Delta_{\gamma_t}F_t=-\frac m{r^2}F_t$ weakly, and $|F_t|\le|f|_\infty$. In the coordinates $y'$ this is an elliptic equation in divergence form whose coefficients converge in $C^1$ as $t\to-\infty$. So $F_t$ is bounded in $W^{2,p}$ for every $p<\infty$ and precompact in $C^1$. The first spherical harmonics are the coordinates of $S^m\subset\mathbb R^{m+1}$, so $\{\varphi_t\}$ is precompact in $C^1$. The function $y$ is constant along $\partial_t$. Modulo $K$ we have $\partial_t=w^{-1}n=w^{-1}(n-se_1)=-sw^{-1}VL$, because $-s(n-se_1)/V$ is null, orthogonal to $\Pi$, bounded, and has product $1$ with $K$. So the $y'$ coordinates of the integral curves of $\partial_t$ move with speed $O(e^t)$, and the $\varphi_t$ converge uniformly as $t\to-\infty$. With the precompactness they converge in $C^1$.

So $(v,r,y)$ is a $C^1$ chart up to and including $H$ near $S$. It is an isometry onto its image in the model, and by Lemma 0 it is $C^3$ up to $H$."""),
("The joint map is a $C^1$ isometry into the model, hence $C^3$.","The joint map is a $C^1$ isometry into the model, hence $C^3$ by Lemma 0."),
("(γ) For fixed $c,d$ consider $F_{ab}=(a_3)_{abcd}$ as a two-form. Then","(γ) Work in $C^3$ coordinates, fix the indices $c,d$ and consider $F_{ab}=(a_3)_{abcd}$ as a two-form. Then"),
("hold in the sense of distributions for a $C^2$ Einstein metric (by mollification).",
 "hold in the sense of distributions for a $C^2$ Einstein metric. To see this, mollify $g$. For the smooth metrics $g_\\epsilon$ both identities hold. $\\mathrm{Riem}(g_\\epsilon)$ and $\\mathrm{Ric}(g_\\epsilon)$ converge locally uniformly and the connections converge in $C^0$, so all terms converge as distributions, and $\\nabla\\mathrm{Ric}(g_\\epsilon)\\to\\nabla g=0$. Passing from covariant derivatives of the four-tensor to $dF$ and $\\mathrm{div}F$ for fixed $c,d$ adds terms $\\Gamma*a_3$, which are $O(|a_3|)$."),
("So $\\nabla\\mathcal R$ is an algebraic expression plus $O(|a_2|)$, and its antisymmetrisation and its contraction vanish in the model. Now use the principle in (β).",
 "$V$ is $C^2$ and $dV$, $K^\\flat$, $g$ are $C^1$, so $\\mathcal R$ is $C^1$ and the chain rule applies. So $\\nabla\\mathcal R$ is an algebraic expression $\\mathcal T(V,dV,K^\\flat,g)$ plus $O(|a_2|)$. In the model $a_2=0$ and $\\mathcal T=\\nabla\\mathrm{Riem}$, so the antisymmetrisation of $\\mathcal T$ over the derivative and the first pair, and its contraction with the first index, vanish for all data of the model. By the principle in (β) both are $O(|a_1|)$ on $D$, and (α) bounds $|a_2|$."),
("(the system $dF$, $\\mathrm{div}F$ is of first order with $C^1$ coefficients, so Friedrichs' lemma applies to the continuous $F$)",
 "(the system $dF$, $\\mathrm{div}F$ is of first order with $C^1$ coefficients, so by the commutator estimate in the proof of Lemma 6 the mollified $F_\\epsilon$ satisfy the same bounds up to an error that tends to $0$ uniformly)"),
("A region that crosses horizons is treated by applying the theorem to its parts between horizons.",
 "If a region crosses horizons, the theorem applies to those of its parts between horizons that are themselves globally hyperbolic. We do not claim that all parts are."),
])
edit('out/README.md',[
('gives a simple cut-and-paste example with four horizon ends which shows that without such a condition the question is trivial. That example is singular at a removed edge.',
 'gives a simple cut-and-paste example with four horizon ends, singular at a removed edge. It shows that connectedness alone is not enough and that some further condition is needed. We do not claim that global hyperbolicity is the weakest such condition.'),
("- New here: C^2 for every d >= 4",
 "- Khuri and Woolgar, arXiv:1710.09669, \"Nonexistence of Degenerate Horizons in Static Vacua and Black Hole Uniqueness\", Theorem 1(i): no degenerate horizon components in static vacua with Lambda > 0. There K is assumed timelike off the horizon. The question here uses the convention of Katona and Lucietti, where K is only hypersurface orthogonal and is in fact spacelike near the horizon, so that theorem does not answer it. Lemma 3 recovers its local content at C^2 for the sections considered here: K is spacelike on both sides of the horizon, so it cannot be timelike on either.\n- New here: C^2 for every d >= 4"),
("does not cross a horizon of K (K complete).","does not cross a horizon of K (K complete). A region that crosses horizons is covered only through those of its parts between horizons that are globally hyperbolic."),
])
d=json.load(open('out/summary.json'))
a='"Regular connected region" is read as globally hyperbolic, and a cut-and-paste example shows that some such condition is needed.'
assert d['result'].count(a)==1
d['result']=d['result'].replace(a,'"Regular connected region" is read as globally hyperbolic. A cut-and-paste example shows that connectedness alone is not enough.')
d['sources'].append("Khuri, Woolgar, arXiv:1710.09669, https://arxiv.org/abs/1710.09669, Theorem 1 and Section 2.1, nonexistence of degenerate horizons in static vacua with positive cosmological constant when K is timelike off the horizon")
d['notes'].insert(3,"arXiv:1710.09669 (Khuri, Woolgar) excludes degenerate horizons for K timelike off the horizon. The question uses the convention of arXiv:2309.04238, where K is spacelike there, so it is not an earlier answer.")
d['notes'][-1]=d['notes'][-1].replace("regions that are not globally hyperbolic.","regions that are not globally hyperbolic, and whether a weaker condition than global hyperbolicity is enough.")
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/sources.md','a').write("- https://arxiv.org/abs/1710.09669 (Khuri, Woolgar, Nonexistence of Degenerate Horizons in Static Vacua and Black Hole Uniqueness). Theorem 1 and Section 2.1. Assumes that the Killing field is timelike off the horizon. Used for comparison only.\n")
L=open('out/log.md').read()
for a,b in [("07:32 UTC. Route found","07:08 to 07:24 UTC. Route found"),("07:32 UTC. First run of","07:08 to 07:24 UTC. First run of"),
 ("Point and threshold changed.","Point and threshold changed at 07:24 and shortly after."),
 ("07:32 UTC. Global step","07:24 to 07:30 UTC. Global step"),("07:32 UTC. Own line","07:30 to 07:31 UTC. Own line"),
 ("07:32 UTC. Repeated the public","07:24 and 07:32 UTC. Repeated the public"),
 ("The five entries before this one were written together at the end of the work (session start 07:08 UTC), so their common time is the time of writing. ","")]:
    assert L.count(a)==1,a; L=L.replace(a,b)
open('out/log.md','w').write(L)
E
python3 -I fix2.py && grep -n "extend continuously to \$S\$, the functions" out/proof.md | cut -c1-60; grep -c ';' out/*.md
````

### TOOL RESULT  2027-01-01T07:48:30

````
Exit code 1
229:*One side up to the boundary.* Off $S$ let $\Pi=\ker K^\
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
````

## ASSISTANT  2027-01-01T07:48:39

All edits applied. The exit code 1 only means `grep -c` found zero semicolons. Next: two small wording fixes, a re-read of the changed passages, the log entry, and the checker rerun.

### TOOL CALL Bash  2027-01-01T07:48:47

````
command:
cd /WORK/out
python3 -I - <<'E'
s=open('proof.md').read()
for a,b in [("This operator is $\\frac12\\mathcal L^*\\mathcal L$ up to a constant factor, where","This operator is $\\frac12\\mathcal L^*\\mathcal L$, where"),
 ("- Theorem B needs global hyperbolicity (see the example in Section 0), completeness of $K$, and that","- Theorem B assumes global hyperbolicity (the example in Section 0 shows that connectedness alone is not enough), completeness of $K$, and that")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open('proof.md','w').write(s)
E
(python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; grep -E "CLAIM|BAD" check_output.txt | cut -c1-110)
python3 -I /TOOLS/list_issues.py PC-5836 | tail -1
cat >> log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after an independent report (no fatal problem found). Added the comparison with Khuri and Woolgar, arXiv:1710.09669, after opening it. Corrected the remark on regions that cross horizons: the theorem covers only parts that are themselves globally hyperbolic. Stated that the cut-and-paste example shows only that connectedness is not enough. Replaced the common time of the entries of 2027-01-01 by the time ranges known from file times and command output.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Wrote out the steps that the report had not derived again: the uniform commutator estimate (Lemma 6), the linearisation in the gauge lemma (Lemma 9), the fit across the horizon (Theorem A), and the system for the curvature defect (Theorem B, Step 3). The regularity of isometries was only asserted before. It is now Lemma 0 with a proof. No statement of a theorem changed. Checker rerun without changes to the program, all checks pass.
E
sed -i "s/^- Theorem B needs//" /dev/null
sed -n 31,40p proof.md | cut -c1-500; sed -n 229,236p proof.md | cut -c1-420
python3 -I - <<'E'
import json
d=json.load(open('summary.json')); t=json.dumps(d,ensure_ascii=False)
print(d['setup field'],d['claim'],len(d['title']),len(d['sources']),';' in t,'\\\\' in d['result'],d['result'][-200:])
E
grep -c ';' *.md; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md' *.md summary.json verify.py
cat >> ../notes.md <<'E'
## Revision after notes_review.md (07:46 UTC)
Items 1-4 fixed in text. Item 5: details written out, new Lemma 0 (C^1 isometry of C^2 Lorentzian metrics is C^3). Item 6: consistent, no change.
E
date -u
````

### TOOL RESULT  2027-01-01T07:48:56

````
exit 0
CLAIM 1: PASS  reduced equations (Lemma 5) on inhomogeneous exact solutions, 50 digits
CLAIM 2: PASS  identities for G' and Q' of Lemma 8 for random data on tori, m = 2, 3
CLAIM 3: PASS  Lemma 10: constants (exact), second variation on S^3, and the estimates on nonlinear constraint
CLAIM 4: PASS  nonlinear homogeneous vacuum solutions, d=5: G identity holds and e^{-t/2}G grows towards the h
CLAIM 5: PASS  the exact outer and inner regions (Lemma 12 and Theorem B)
ALL CLAIM CHECKS PASS
1 issue(s) name PC-5836
sed: couldn't edit /dev/null: not a regular file
**Lemma 0 (regularity of isometries).** Let $\Psi$ be a $C^1$ local diffeomorphism with $\Psi^*g'=g$, where $g$ is a $C^2$ and $g'$ a smooth Lorentzian metric. Then $\Psi$ is $C^3$ and
$$\partial_i\partial_j\Psi^a=\Gamma(g)^k_{ij}\partial_k\Psi^a-\Gamma(g')^a_{bc}(\Psi)\,\partial_i\Psi^b\partial_j\Psi^c. \tag{0.1}$$
If $\Psi$ is $C^1$ up to a boundary hypersurface up to which $g$ is $C^2$, and $g'$ is smooth near the image, then $\Psi$ is $C^3$ up to this boundary.

*Proof.* $\Psi$ and its local inverse preserve the lengths of $C^1$ timelike curves. In small convex normal neighbourhoods the timelike geodesics are the unique longest causal curves between their endpoints, for $C^2$ metrics too. So $\Psi$ maps short timelike geodesics to timelike geodesics, with the affine parameter kept. Let $z$ be a point, $p$ a point in its near chronological past, and $X$ the field of unit tangents to the geodesics from $p$. The geodesic flow of a $C^2$ metric is $C^1$, so

---

## 1. The horizon

*One side up to the boundary.* Off $S$ let $\Pi=\ker K^\flat\cap\ker\alpha$, the tangent planes of the $S_t$. By Lemma 3, $\Pi$ extends continuously to $S$ by $\ker K^\flat\cap\ker\xi$. In the Lorentzian plane $\Pi^\perp\ni K$ there is exactly one null vector $L$ with $g(K,L)=1$ that stays bounded at $S$ (the other solution off $S$ is $2K/V^2-L$). $L$ is continuous up to $S$ and across $S$. For $\kappa_1\ne0$ put $v=

For this let $y'$ be the coordinates of Lemma 4(d) and $\varphi_t$ the map $y|_{S_t}$, an isometry from $\gamma_t$ to $r^2\Omega$. Let $f$ be a first spherical harmonic of $\Omega$. Then $F_t=f\circ\varphi_t$ solves $\Delta_{\gamma_t}F_t=-\frac m{r^2}F_t$ weakly, and $|F_t|\le|f|_\infty$. In the coordinates $y'$ this is an elliptic equation in divergence form whose coefficients converge in $C^1$ as $t\to-\infty$. So 

So $(v,r,y)$ is a $C^1$ chart up to and including $H$ near $S$. It is an isometry onto its image in the model, and by Lemma 0 it is $C^3$ up to $H$.

*Across $H$.* Mark the two sides by $\pm$. On $H$, $dv_\pm$ are both given by $K\mapsto1$, $L\mapsto0$, $\Pi\mapsto0$. So $v_+-v_-$ is constant on $H$, and it can be made $0$ by a translation of $x$. The maps $y_\pm$ restricted to $S$ are isometries onto $S^m$ up to the factor $r_0$, so a rotation makes them equal. Let $S'=\{v=0\}\cap H$. It is a $C^3$ section with tangent planes $\Pi$. The form $\chi(Z,Z')=g(\nabla_

[setup value] full solution 98 8 False False -de Sitter region are the known solution and are stated openly as such. "Regular connected region" is read as globally hyperbolic. A cut-and-paste example shows that connectedness alone is not enough.
README.md:0
log.md:0
proof.md:0
sources.md:0
Fri Jan  1 07:48:56 UTC 2027
````

## ASSISTANT  2027-01-01T07:49:01

All the problems in `notes_review.md` are dealt with. No theorem statement changed, and the rerun checker passes all five claims (exit 0).

1. **Missing comparison:** I opened arXiv:1710.09669 (Khuri and Woolgar). It excludes degenerate horizons when K is timelike off the horizon, which is a different convention from the question. The comparison is now in the README, `proof.md` (after Lemma 3), `sources.md` and `summary.json`.
2. **Unproved sentence on regions that cross horizons:** it now covers only those parts between horizons that are themselves globally hyperbolic. The README says the same.
3. **Cut-and-paste example:** the text now says only that connectedness alone is not enough. It makes no claim that global hyperbolicity is the weakest condition.
4. **Log timestamps:** the shared time is replaced by time ranges taken from file times and command output, so they are ranges rather than exact times.
5. **Steps the reviewer did not re-derive:** I worked through all four and wrote them out.
   - **Gap found:** the draft only asserted that a C^1 isometry of C^2 Lorentzian metrics is C^3. This is now Lemma 0, with a proof.
   - **Not yet reviewed:** Lemma 0 and the other expanded passages are new since the review, so only I have checked them.
6. **Dimension range in claim 3:** the reviewer found it consistent, so I left it unchanged.

The public issue list still shows no competing answer.

Done.
