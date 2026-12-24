# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90745. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T23:22:54 to 2026-12-24T00:00:37.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T23:22:54

[Instruction text removed. It starts the work on PC-90745 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T23:22:57

````
command:
cd /WORK/PC-9005756; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9005756 | head -30; cat notes_plan.md

description:
Look at the folder, check public issues, read the plan
````

### TOOL RESULT  2026-12-23T23:22:57

````
Wed Dec 23 23:22:57 UTC 2026
.:
total 92
drwxrwxr-x   6 user user  4096 Dec 23 23:22 .
drwxrwxr-x 285 user user 12288 Dec 23 23:11 ..
-rw-rw-r--   1 user user  7872 Dec 23 22:48 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 23:21 dl
drwxrwxr-x   2 user user  4096 Dec 23 22:38 input
drwxrwxr-x   2 user user  4096 Dec 23 22:48 out
-rw-rw-r--   1 user user  6016 Dec 23 22:48 notes_plan.md
-rw-rw-r--   1 user user  5129 Dec 23 23:22 notes_literature.md
-rw-rw-r--   1 user user  1539 Dec 23 22:46 probe_logconcave.py
-rw-rw-r--   1 user user  2374 Dec 23 22:46 probe_soft.py
drwxrwxr-x   2 user user  4096 Dec 23 22:46 runs

input:
total 56
drwxrwxr-x 2 user user  4096 Dec 23 22:38 .
drwxrwxr-x 6 user user  4096 Dec 23 23:22 ..
-rw-rw-r-- 1 user user     2 Dec 23 22:38 accepted_results.json
-rw-rw-r-- 1 user user  6679 Dec 23 22:38 problem.json
-rw-rw-r-- 1 user user  1396 Dec 23 22:38 proposal_comments.md
-rw-rw-r-- 1 user user 22117 Dec 23 22:38 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 23 22:38 related_index.md
-rw-rw-r-- 1 user user     2 Dec 23 22:38 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 22:48 .
drwxrwxr-x 6 user user 4096 Dec 23 23:22 ..
-rw-rw-r-- 1 user user 1002 Dec 23 23:22 log.md
-rw-rw-r-- 1 user user 1442 Dec 23 23:22 sources.md
   72  1064  6016 notes_plan.md
   87  1452  7872 notes_statement.md
   60   842  5129 notes_literature.md
  219  3358 19017 total
0 issue(s) name PC-9005756
[setup line removed]

## Main target
Theorem to prove, alternative (No): for every W_0 there is W >= W_0 with liminf_{eps->0} eps^{-3} N_lower(eps, W) = 0.
The aim is the stronger bound N_upper(eps, W) = o(eps^3) at large W. One sequence of eps for each of arbitrarily large W is enough.

## What counts as settled
A written proof for the model as stated (torus, tin-foil Ewald potential, uniform disorder, true ground state, L -> infinity first).
No independence or mean-field assumption is allowed. A proof of a milestone alone does not settle the question.

## Routes
**Route A (best): polarization stability plus log-concavity in the disorder.**
1. Partner site. If some site i lies in the band, the sample has an occupied and an empty site within eps of mu_L. Moving the electron
   between i and its partner j costs at most 2 eps. The partner is at distance at least 1/(3 eps). Routine.
2. Stability with dipoles. For every neutral rearrangement n' in the ball of radius rho = c eps^{-1/2} around i, the cost E(n') is at
   least its energy gain in the field of a unit charge at i, minus 3 eps. Call this event A_i. Routine.
3. A_i does not depend on phi_i when n is the ground state with n_i held fixed. The band event then costs a factor O(eps/W).
   So N <= C (eps/W) P(A_i), and P(A_i) = o(eps^2) is enough. Routine (uses the resampling argument in the proposal).
4. For fixed n the set P_n of phi with ground state n is a convex polytope. Let K be the convex set of allowed shifts, which absorbs the
   unknown partner j and the 2 eps error. The volume of P_n and (P_n - tK) in the cube is log-concave in t. Hence
   P(A_i | n) <= exp(-Phi_n), where Phi_n is the outflow rate at t = 0 through the walls of P_n. Known tool (Brunn-Minkowski), looks routine.
5. Key lemma: P(Phi_n <= C log(1/eps)) = o(eps^2). OPEN. Sub-steps:
   a. Write G for the energy gain of a wall. The wall average of G+ equals half of (average |G| plus net flux). Known (div
[... 4013 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:22:57

````
command:
cd /WORK/PC-9005756; cat notes_statement.md notes_literature.md | cut -c1-2500 | head -250

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2026-12-23T23:22:57

````
# Brief: PC-9005756, dipole depletion of the 3D Coulomb gap

## Exact statement
- Torus Lambda_L = (Z/LZ)^3, L even, N = L^3. Occupations n in {0,1}, sum n = N/2.
- V_L(r) = sum_m erfc(eta|r+Lm|)/|r+Lm| + (4 pi/L^3) sum_{k != 0} exp(-k^2/(4 eta^2))/k^2 cos(k.r) - pi/(eta^2 L^3). Independent of eta.
- phi_i i.i.d. uniform on [-W, W]. H(n) = sum phi_i n_i + (1/2) sum_{i != j} V_L(i-j)(n_i - 1/2)(n_j - 1/2). n* is the a.s. unique minimiser.
- eps_i = phi_i + sum_{j != i} V_L(i-j)(n*_j - 1/2). mu_L = (max occupied eps + min empty eps)/2. teps_i = eps_i - mu_L.
- N_L(eps, W) = L^{-3} E #{i : |teps_i| <= eps}. N_lower and N_upper are liminf and limsup over even L.
- (Yes): there is W_0 such that for all W >= W_0, 0 < liminf N_lower/eps^3 <= limsup N_upper/eps^3 < infinity as eps -> 0+.
- (No): for every W_0 there is W >= W_0 with liminf N_lower/eps^3 = 0 or limsup N_upper/eps^3 = infinity.
- Success: a full proof of one of them. L -> infinity first. True global minimiser. No mean-field or independence assumption.
- Target: (No), through N_upper = o(eps^3). It is enough to have it along one sequence eps -> 0 for arbitrarily large W.

## Bar
- N_L <= 4 eps/W (input/proposal_issue.md, "Rigorous results"). Proof there: with phi_k fixed for k != i, n* takes two values as phi_i varies,
  n^(1) for phi_i < t and n^(0) for phi_i > t. On each branch teps_i has slope at least 1/2 in phi_i, so the band has measure at most 4 eps.
- V_L(r) = 1/|r| - M_0/L + O(r^2/L^3), M_0 = 2.8372974795. min V_L = -0.80194/L (same file).
- Heuristics: arXiv:1105.1712 Sec. III, Eq. (8) (one dipole, exponent (Delta/eps)^{1/2} with logs) and Eq. (9) (clouds, exponent Delta/eps with logs).
  Cache lines 320-371.

## Route A in formulas
Notation: tau_k = +1 if k is empty, -1 if occupied. "Up" means raising phi on empty sites and lowering it on occupied sites.
Up moves keep n* the ground state.

1. Let i be occupied in the band and let j be the lowest empty site. Then eps_j - eps_i <= 2 eps, and V_ij <= 2 eps, so |i-j| >= 1/(3 eps) for
   large L. For any n' that agrees with n* at i and j,
   H(n') - H(n*) >= sum_k (n'_k - n*_k)(V_ik - V_jk) - 2 eps - O(1/L).
   If n' differs from n* only in the ball |k-i| <= rho and is neutral there, the V_jk part is O(rho eps^2) per hop, which is negligible against
   1/r^2 for r <= rho = c eps^{-1/2}. The case of an empty i has the opposite sign.
2. Work on the branch where n_i is fixed. Let n be the constrained ground state, a function of phi_k with k != i only.
   P_n = {phi : H(n') >= H(n) for all n' with n'_i = n_i}. The band condition on phi_i costs at most 4 eps/(2W). So N <= C (eps/W) P(A_i).
   Goal: P(A_i) = o(eps^2) = o(rho^{-4}).
3. K = convex hull of the shifts v_ij (v_k = V_jk - V_ik for i occupied) over allowed j, plus 2 eps tau, plus the cone of up shifts at sites
   outside the ball (this cone also frees the occupation of j). A_i implies phi in P_n and in (P_n - K).
   The set {(phi, t) : phi in Q and P_n, phi in P_n - tK} is convex, so its section volume a_n(t) is log-concave (check K contains what is needed).
   Hence a_n(1)/a_n(0) <= exp(-Phi_n) with Phi_n = -a_n'(0)/a_n(0).
4. Phi_n >= E_w[inf over v in K of (v.nu)^+], where E_w is the integral over walls of P_n inside the cube Q, divided by the volume of P_n in Q,
   and nu is proportional to -(n' - n). For walls supported in the ball this is (G - 3 eps |flip|)^+ with
   G = gain of the wall move in the field of the charge at i.
5. Constant field v_k = -1/r_k and the divergence theorem on P_n in Q give
   E_w[G] = sum_k (1/r_k)(p_k(W) - p_k(-W)), where p_k is the conditional density of phi_k given n. Also E_w[G^+] = (E_w|G| + E_w[G])/2.
   On average over n the net term is zero, because phi_k is uniform.
6. Down field X_k = -tau_k (W^2 - phi_k^2) on sites of a ball gives
   E_w[sum over flipped k of (W^2 - phi_k^2)] = 2 E[sum tau_k phi_k | n] exactly (no flux through the cube faces).
   The right side should be at least c W rho^3 with overwhelming probability 
[... 9000 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:23:00

````
command:
cd /WORK/PC-9005756; cat out/log.md out/sources.md; fold -w 220 -s input/proposal_issue.md | sed -n '1,170p'; cat input/proposal_comments.md

description:
Read the log, sources and the proposal text
````

### TOOL RESULT  2026-12-23T23:23:00

````
- 2026-12-23T22:45:32Z Read the problem entry and the thread. No earlier solution. Started source check.
- 2026-12-23T22:48:19Z Three web searches found no rigorous proof or disproof. Opened four sources in part (see sources.md).
- 2026-12-23T22:48:19Z Exact enumeration on 12 sites agrees with the log-concavity bound. Hop-stable states at L = 10 and 12 show that the chance of no favourable soft hop within R falls about exponentially in R.
- 2026-12-23T22:48:19Z Dead ends: plain translation of the disorder, second moments alone, union bound over boundary potentials.
- 2026-12-23T22:48:19Z Preparation finished. Decision: attempt a proof of the depletion alternative. The edge-threshold estimate is the main open step.
- 2026-12-23T23:22:52Z Prior-work search finished. The depletion is a known heuristic prediction (arXiv:1105.1712, Sec. III). No proof was found in the web searches, on Zenodo, on hexagonmath.org or in an index of the OpenAI preprints. Two older papers (1976, 1980) were not opened.
# Sources opened
- https://arxiv.org/abs/1105.1712 (Efros, Skinner, Shklovskii). Sec. III, Eqs. (8) and (9): heuristic survival probability with dipoles.
- https://arxiv.org/abs/cond-mat/0611021 (Mueller, Pankov). Sec. I: saturation of the bound is difficult to argue rigorously.
- https://arxiv.org/abs/0810.1047 (Goethe, Palassini). First page: delta = 2 in d = 3 not firmly established.
- https://arxiv.org/abs/2403.19793 (Shklovskii). Passage on simulations that did not find the exponential depletion.
All were read in part, through a local text cache.

Added in the prior-work search (read in part, through a local text cache unless a site is named):
- https://arxiv.org/abs/2301.04112 (Chatterjee). Theorem 6, Corollaries 3 and 4: lower bounds on critical droplets in the Edwards-Anderson model.
- https://arxiv.org/abs/1605.01822 (self-generated Coulomb glasses). Abstract only: exponentially soft gap without quenched disorder.
- https://arxiv.org/abs/2105.00449 (stability of Ising ground states). Abstract only: sufficient conditions and Gaussian estimates.
- https://arxiv.org/abs/1406.7669 (marginal stability in glasses). Abstract only: background.
- https://arxiv.org/abs/2606.02999 (2D random site Coulomb glass). Abstract only: relaxation dynamics, not relevant.
- https://zenodo.org/api/records, https://hexagonmath.org/search, https://kisonecat.github.io/openai-math/mathematical-physics.html: searched, no relevant entry.
# [New problem] Saturation or exponential depletion of the Efros–Shklovskii Coulomb gap in the 3D lattice Coulomb glass

### Field
Condensed matter physics, statistical mechanics and mathematical physics; disordered insulators and the classical Coulomb glass (Efros–Shklovskii Coulomb gap)

### Statement

**Model.** This is the three-dimensional classical lattice Coulomb glass at half filling, in units $`e = \kappa = a = 1`$ (charge, dielectric constant, lattice spacing). It is the Hamiltonian of Efros, Skinner and 
Shklovskii [10, Sec. II, Eq. (4)], who state it with uniform disorder on a cubic lattice. Placing it on a torus with the zero-mean (tin-foil) Ewald potential is our formalisation.

For each even integer $`L \ge 2`$, let $`\Lambda_L := (\mathbb{Z}/L\mathbb{Z})^3`$ and $`N := L^3`$. The neutral occupation space is

```math
\Omega_L := \Bigl\{n \in \{0, 1\}^{\Lambda_L} : \sum_{i \in \Lambda_L} n_i = \frac{N}{2}\Bigr\}.
```

For $`r \in \Lambda_L \setminus \{0\}`$, let $`V_L(r)`$ be the zero-mean periodic Coulomb (Ewald) potential on the torus $`(\mathbb{R}/L\mathbb{Z})^3`$:

```math
V_L(r) := \sum_{m \in \mathbb{Z}^3} \frac{\operatorname{erfc}(\eta |r + Lm|)}{|r + Lm|} + \frac{4\pi}{L^3} \sum_{k \in \frac{2\pi}{L}\mathbb{Z}^3 \setminus \{0\}} \frac{e^{-|k|^2/(4\eta^2)}}{|k|^2} \cos(k \cdot r) - 
\frac{\pi}{\eta^2 L^3}.
```

It does not depend on the splitting parameter $`\eta > 0`$.

Given a disorder strength $`W > 0`$, draw i.i.d. on-site energies $`\varphi_i \sim \mathrm{Unif}[-W, W]`$ for $`i \in \Lambda_L`$. The Hamilt
[... 16155 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:32:44

````
command:
cd /WORK/PC-9005756; date -u
cat > notes.md <<'E'
# Notes (session of 2026-12-23/24)
## Status: no complete proof. Everything below was worked out by hand unless a check is named.
Useful new lever: (Yes) may be ASSUMED for a contradiction, so c e^3 <= N <= C e^3 is available for every W >= W_0 (C, c depend on W, no uniformity).

### Route A (stability + log-concavity)
- Steps 1-4 of the plan stand (Lemmas 1-3 in out/proof.md).
- Step 5c, net flux: with a cutoff field v_k chi(phi_k), chi = 0 at +-W, the edge flux disappears and the net flux is E[sum v_k chi'(phi_k) | n].
  This is an average of independent mean-zero terms, so an n-measurable event of probability e^-h can bias it by at most sqrt(2 h sum v_k^2)/eta (Lemma 4).
- Step 5d does not vanish. It moves to walls that flip a site within eta of the edge. Still needs a count of sites with T_k near the edge, with probability 1-o(eps^2).
- Step 5b: gain of a compact wall is E.P with P an integer vector, so only P = 0 or non-compact walls can cancel. Dipole-dipole relaxation is marginal in d = 3
  (order one event per e-fold of distance), so a union bound over scales fails beyond a fixed scale. P = 0 is absorbing. Not controlled.
### Route B (blocks, large deviations)
- n-type density events could have cost exp(-c s^3) against a union over boundary data exp(C s^2 log s), but the survival factor is only exp(-c s) and cannot be unioned.
- Using the global cell P_n instead needs faces of P_n that are local. That is again locality of relaxation.
### Route C (contradiction from (Yes) by fractional charges)
- Outside radius R a dipole field is about 1/R times an average of unit-charge fields. Log-concavity then turns polynomial survival of charges into survival r^{-O(1/R)}
  of dipoles, and surviving dipoles would destroy the charge. Heuristically this closes the contradiction.
- Fails because P(stiff) >= c eps^2 can come from an atypical set of n of probability eps^2 (Jensen goes the wrong way), and only the field of i itself, one sign, is controlled there.
  Passing from that set of n to typical n needs the response to be a local function of phi.
### Common obstacle
A decay bound for P(the excitation at threshold T_k reaches beyond distance l). It would follow from a gap bound for relaxed (polaron) charges.
(Yes) bounds only unrelaxed energies. For relaxed ones only the linear bound is known.
E
cat > out/verify.py <<'E'
"""Checks of Lemmas 1-5 of proof.md on the L = 2 torus (8 sites, 70 states), by full enumeration.
These are numerical checks of proved lemmas. They do not settle the problem."""
import itertools, math, sys
import numpy as np
from math import erfc, pi, sqrt
L, N, W = 2, 8, 2.0
def ewald(r, eta):
    s = -pi/(eta**2*L**3)
    for m in itertools.product(range(-6, 7), repeat=3):
        d = sqrt(sum((r[a]+L*m[a])**2 for a in range(3)))
        s += erfc(eta*d)/d
        if any(m):
            k2 = sum((2*pi*c/L)**2 for c in m)
            s += 4*pi/L**3*math.exp(-k2/(4*eta**2))/k2*math.cos(sum(2*pi*m[a]/L*r[a] for a in range(3)))
    return s
S = list(itertools.product(range(L), repeat=3))
V = np.zeros((N, N)); gap = 0
for a in range(N):
    for b in range(N):
        if a != b:
            r = [(S[a][c]-S[b][c]) % L for c in range(3)]
            V[a, b] = ewald(r, 1.0)
            if a == 0: gap = max(gap, abs(V[a, b]-ewald(r, 1.4)))
assert gap < 1e-10
mL = max(0.0, -V[~np.eye(N, dtype=bool)].min())
ST = np.array([[1 if i in c else 0 for i in range(N)] for c in itertools.combinations(range(N), N//2)])
U = 0.5*np.einsum('si,ij,sj->s', ST-.5, V, ST-.5)
rng = np.random.default_rng(1)
def H(phi): return phi @ ST.T + U
def teps(phi, n):
    e = phi + V @ (n-.5)
    return e - (e[n == 1].max()+e[n == 0].min())/2
ok = {}
# 1: branch lemma
bad = tested = 0
for _ in range(4000):
    phi = rng.uniform(-W, W, N); i = 0; phi[i] = 0; e = rng.uniform(.02, .6); h = H(phi)
    one = np.where(ST[:, i] == 1)[0]; zero = np.where(ST[:, i] == 0)[0]
    s1 = one[h[one].argmin()]; t = h[zero].min()-h[one].min()
    f = lambda x: teps(np.where(np.arange(N) == i, x, phi), ST[s1])[i]
    b = f(t); bad += b > mL/2+1e-9
    xs = np.linspace(-W, min(W, t), 200) if t > -W else []
    inb = [x for x in xs if abs(f(x)) <= e]
    if inb:
        tested += 1
        bad += b < -e-1e-9 or min(inb) < t-2*e-mL-1e-9
    if t > -W and t < W and b >= -e and b <= e:
        lo = max(-W, t-(b+e)); bad += f(lo) < -e-1e-9
ok[1] = (bad == 0 and tested > 100, f"branch bound, {tested} samples with a band site, violations {bad}")
# samples for 2-4
v = V[0].copy(); M = 1500000
phi = rng.uniform(-W, W, (M, N))
def gs(p): return np.concatenate([H(q).argmin(1) for q in np.array_split(p, 30)])
g0 = gs(phi); cnt = np.bincount(g0, minlength=70)
stay = {t: np.bincount(g0[gs(phi-t*v) == g0], minlength=70)/cnt for t in (.25, .5, 1.)}
sd = 5*np.sqrt(1/cnt)
v2 = int((stay[.5] < np.sqrt(stay[1.])-sd).sum()+(stay[1.] > stay[.25]**4+4*sd).sum())
ctl2 = int((stay[.5] > np.sqrt(stay[1.])+sd).sum())
ok[2] = (v2 == 0 and ctl2 > 0, f"log-concavity in the shift, 70 states, violations {v2}, reversed inequality rejected for {ctl2} states")
# 3: cutoff identity, per state and site
eta = .5
chi = lambda x: np.minimum(1, (W-np.abs(x))/eta)
dchi = lambda x: np.where(np.abs(x) > W-eta, -np.sign(x)/eta, 0)
worst = ctl3 = 0
hall = np.concatenate([H(q) for q in np.array_split(phi[:300000], 10)]); g3 = g0[:300000]
for k in range(N):
    hk = hall-phi[:300000, k:k+1]*ST[:, k]; o = ST[:, k] == 1
    E1, E0 = hk[:, o], hk[:, ~o]; T = E0.min(1)-E1.min(1)
    s1, s0 = np.where(o)[0][E1.argmin(1)], np.where(~o)[0][E0.argmin(1)]
    ins = np.abs(T) < W; fl = np.where(ins, chi(np.clip(T, -W, W)), 0)/(2*W)
    A = np.bincount(g3, dchi(phi[:300000, k]), 70)
    B = np.bincount(s1, fl, 70)-np.bincount(s0, fl, 70)
    err = 6*np.sqrt((np.bincount(g3, minlength=70)+np.bincount(s1, minlength=70)+np.bincount(s0, minlength=70)+9))/eta
    worst = max(worst, (np.abs(A-B)/err).max()); ctl3 = max(ctl3, (np.abs(A+B)/err).max())
ok[3] = (worst < 1 and ctl3 > 1, f"cutoff flux identity, worst error/tolerance {worst:.2f}, with the wrong sign {ctl3:.2f}")
# 4: entropy bound for state-measurable events (worst events: top states by conditional mean)
Sx = dchi(phi) @ v; mean = np.bincount(g0, Sx, 70)/cnt; order = np.argsort(-mean); r4 = 0
for m in range(1, 70):
    c = cnt[order[:m]].sum(); val = (mean[order[:m]]*cnt[order[:m]]).sum()/c
    r4 = max(r4, val/(math.sqrt(2*math.log(M/c)*(v@v))/eta))
ok[4] = (r4 < 1, f"entropy bound, largest ratio to the bound {r4:.3f}")
# 5: ties
bad = sub = multi = 0
idx = {tuple(s): a for a, s in enumerate(ST)}
for _ in range(20000):
    p = rng.uniform(-W, W, N); p[0] = 0; h = H(p); o = ST[:, 0] == 1
    t = h[~o].min()-h[o].min()
    if abs(t) > W: continue
    p[0] = t; h = H(p); a = np.where(o)[0][h[o].argmin()]; b = np.where(~o)[0][h[~o].argmin()]
    nu = ST[b]-ST[a]; C = np.where(nu)[0]
    if len(C) < 4: continue
    multi += 1
    for x in C[nu[C] > 0]:
        for y in C[nu[C] < 0]:
            m1 = np.zeros(N, int); m1[[x, y]] = nu[[x, y]]; m2 = nu-m1
            cost = h[idx[tuple(ST[a]+m1)]]-h[a]; I = m1@V@m2; sub += 1
            bad += cost < -1e-9 or cost > -I+1e-9
ok[5] = (bad == 0 and multi > 50, f"tie lemma, {multi} walls with at least 4 flips, {sub} neutral pairs, violations {bad}")
for c in ok: print(f"CLAIM {c}: {'PASS' if ok[c][0] else 'FAIL'} {ok[c][1]}")
sys.exit(0 if all(x[0] for x in ok.values()) else 1)
E
PY=python3; python3 -I -c "import numpy" 2>/dev/null || PY=/TOOLS/python3
echo $PY; $PY -V; $PY -I -c "import numpy;print(numpy.__version__)"; cd out; time OMP_NUM_THREADS=1 $PY -I verify.py > check_output.txt 2>../runs/verify.err; echo rc $?; cat check_output.txt; tail -5 ../runs/verify.err

description:
Write notes and a checker for the proved lemmas, then run it

timeout:
600000
````

### TOOL CALL WebSearch  2026-12-23T23:32:45

````
query:
rigorous proof Coulomb gap Efros-Shklovskii lattice Coulomb glass ground state density of states dipole depletion theorem 2026

mode:
standard
````

### TOOL RESULT  2026-12-23T23:32:58

````
Wed Dec 23 23:32:44 UTC 2026
python3
Python 3.12.9
2.3.4

real	0m13.663s
user	0m12.587s
sys	0m1.032s
rc 1
CLAIM 1: PASS branch bound, 3960 samples with a band site, violations 0
CLAIM 2: FAIL log-concavity in the shift, 70 states, violations 0, reversed inequality rejected for 0 states
CLAIM 3: PASS cutoff flux identity, worst error/tolerance 0.15, with the wrong sign 4.44
CLAIM 4: PASS entropy bound, largest ratio to the bound 0.154
CLAIM 5: PASS tie lemma, 689 walls with at least 4 flips, 2791 neutral pairs, violations 0
````

### TOOL RESULT  2026-12-23T23:33:03

````
Web search results for query: "rigorous proof Coulomb gap Efros-Shklovskii lattice Coulomb glass ground state density of states dipole depletion theorem 2026"

Links: [{"title":"Coulomb gap in the one-particle density of states in three-dimensional systems with localized electrons","url":"https://ar5iv.labs.arxiv.org/html/1105.1712"},{"title":"Coulomb gap in the one-particle density of states in three-dimensional systems with localized electrons","url":"https://arxiv.org/pdf/1105.1712"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1105.1712"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1105.1712v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0004327"},{"title":"Comment on \"Density of States and Critical Behavior of the Coulomb Glass\"","url":"https://arxiv.org/pdf/0908.3092"},{"title":"Thermodynamics and transport properties of interacting systems with localized electrons","url":"https://arxiv.org/pdf/cond-mat/0011093"},{"title":"Density of States and Critical Behavior of the Coulomb Glass","url":"https://arxiv.org/pdf/0805.4640"},{"title":"Coulomb gap","url":"https://en.wikipedia.org/wiki/Coulomb_gap"},{"title":"Structural Relaxation and Aging Scaling in the Coulomb and Bose Glass Models","url":"https://arxiv.org/pdf/1606.02971"}]

I found no rigorous proof of the Coulomb gap or the dipole depletion result from 2026. The results are classical physics papers and a Wikipedia entry, and they say the theory is still largely heuristic.

- **Origin and stability argument:** Efros and Shklovskii's gap comes from stability criteria on the ground state. The simplest one uses an electron-hole excitonic interaction and yields a quadratic gap in 3D. Derivation of the Coulomb gap uses stability criteria of the ground state. The simplest criterion is based on the excitonic interaction of an electron and a hole and leads to the Coulomb gap, which is quadratic in the three-dimensional case.
- **Depletion and excitonic compensation:** Higher-order criteria, involving two or more electrons, were predicted to deplete the density of states exponentially near the Fermi level. A 2011 paper by Efros, Skinner and Shklovskii argues that this depletion is strongly compensated by the excitonic interaction between single-particle excitations, so that the crossover from quadratic to exponential behavior of the 1P-DOS is retarded. That paper is the closest match to the "dipole depletion" part of your query, but it is a physics derivation, not a rigorous mathematical proof.
- **Numerical support:** Zero-temperature simulations by Surer et al. report that results in three dimensions are consistent with the Efros and Shklovskii prediction for the density of states. A comment on that work disputes some of the conclusions, arguing that this statement has no relevance concerning the problem of the asymptotic behavior in the Coulomb gap since it is based on unjustified assumptions.
- **Rigor gap:** Wikipedia notes that no rigorous derivation of the Efros–Shklovskii conductivity formula has been put forth. That refers to the conductivity formula, not the density of states, but it signals the state of the field.

The search did not surface any 2026 paper on a rigorous proof, a lattice Coulomb glass ground-state theorem, or a dipole depletion theorem. A follow-up search targeting arXiv listings for 2025–2026 on "Coulomb glass rigorous" or "ground state density of states theorem" would be the next step.


````

## ASSISTANT  2026-12-23T23:34:27

Claim 2 failed only because its negative control had no power at this small shift. I'll test it at larger shifts, log that change, and record the later analysis.

### TOOL CALL Bash  2026-12-23T23:34:35

````
command:
cd /WORK/PC-9005756
sed -i 's/^v = V\[0\].copy(); M = 1500000/v = V[0].copy(); M = 1500000; F = 4.0  # F: strength of the test field in check 2/; s/gs(phi-t\*v) == g0/gs(phi-t*F*v) == g0/' out/verify.py
cat >> notes.md <<'E'
### Later analysis: scale-by-scale inequality for the main term (not proved)
- mu(s) = rate of walls whose flips within distance s carry a non-zero dipole moment. A soft cluster C at distance s from B is needed to cancel it.
  Its cost must be below |P_B||P_C|/s^3. Each site lies in an excitation of cost <= d with probability O(d/W), so the loss per e-fold is at most about E|P_C|/W.
- If E|P_C| = O(W^{1-c}) this gives mu(r) >= r^{-small}, which is far more than the r^{-1+c} needed.
- E|P_C| finite needs P(reach >= l) <= l^{-1-c}. Expected truth l^{-2}. Nothing beyond tightness-type information is available, and even that is unproved.
- Tried to get it from the charging energy of a ball of radius l (at most O(1) electrons added per potential step 1/l). The two-minimiser inequality only gives
  Q^2/(2l) <= x Q + const * (number of flips), so the short-range correlation energy spoils it.
- Uniform-in-boundary block events (cost exp(-c s^3) against exp(C s^2 log s)) are independent between blocks. They control densities, not excitations as soft as r^{-2}.
### Checker
First run: check 2 failed because its negative control had no power at shift 1 (0 violations of the lemma itself). Test field raised to strength 4.
E
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo rc $?; cat check_output.txt; tail -3 ../runs/verify.err; gcc --version | head -1; date -u
python3 -I /TOOLS/list_issues.py PC-9005756 | head
python3 -I /TOOLS/list_issues.py PC-9005756 --comments 5756 | cut -c1-200 | head -20

description:
Fix the control's test field, rerun the checker, recheck public issues

timeout:
600000
````

### TOOL RESULT  2026-12-23T23:34:50

````
rc 0
CLAIM 1: PASS branch bound, 3960 samples with a band site, violations 0
CLAIM 2: PASS log-concavity in the shift, 70 states, violations 0, reversed inequality rejected for 60 states
CLAIM 3: PASS cutoff flux identity, worst error/tolerance 0.15, with the wrong sign 4.44
CLAIM 4: PASS entropy bound, largest ratio to the bound 0.154
CLAIM 5: PASS tie lemma, 689 walls with at least 4 flips, 2791 neutral pairs, violations 0
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Wed Dec 23 23:34:49 UTC 2026
0 issue(s) name PC-9005756
0 issue(s) name PC-9005756
````

### TOOL CALL Bash  2026-12-23T23:35:40

````
command:
cd /WORK/PC-9005756/out
cat > proof.md <<'E'
# Auxiliary lemmas for the 3D Coulomb gap problem (the question itself stays open)

The question (is $N \asymp \varepsilon^3$ at large $W$, yes or no) is **not settled here**. This file holds five proved lemmas and a list of the missing steps.

Notation. $Q=[-W,W]^{\Lambda_L}$, $H(\varphi,n)$ is the energy, $V=V_L$, $m_L=\max(0,-\min V_L)$, which is $O(1/L)$.
$P_n=\{\varphi: H(\varphi,n')\ge H(\varphi,n)\ \forall n'\in\Omega_L\}$. This is a closed convex polyhedron.
For a site $k$ and fixed $\varphi_l$, $l\ne k$, let $n^{(1)},n^{(0)}$ be the minimisers with $n_k=1,0$, and $T_k$ the threshold: the ground state is
$n^{(1)}$ for $\varphi_k<T_k$ and $n^{(0)}$ for $\varphi_k>T_k$. Almost surely all minimisers are unique.

## Lemma 1 (one factor of epsilon)
Fix $i$ and the other $\varphi_k$. Let $f(\varphi_i)$ be $\tilde\varepsilon_i$ computed with $n^{(1)}$, and $b=f(T_i)$. Then
$P(|\tilde\varepsilon_i|\le\varepsilon,\ n_i=1)\le \frac{2\varepsilon+m_L}{2W}\,P(b\ge-\varepsilon)$.
Conversely, if $m_L\le 2\varepsilon$, then
$P(|\tilde\varepsilon_i|\le\varepsilon,\ n_i=1)\ge\frac{\varepsilon}{4W}\,P(b\ge-\varepsilon/2,\ |T_i|\le W-\varepsilon)$.

Proof. With $n^{(1)}$ fixed, $\varepsilon_i$ has slope 1 in $\varphi_i$ and all other $\varepsilon_k$ are constant. So $\mu_L$ is continuous and piecewise affine with slope 0 or 1/2,
and $f$ is continuous with slope in $\{1/2,1\}$. For $\varphi_i<T_i$ the state $n^{(1)}$ is the ground state. Stability under a hop from the highest occupied to the lowest empty
site gives $\max_{occ}\varepsilon-\min_{emp}\varepsilon\le m_L$, hence $f\le m_L/2$ there, and $b\le m_L/2$ by continuity. (This holds for every real $\varphi_i$, so it does not matter whether $T_i\in[-W,W]$.)
If $f(\varphi_i)\ge-\varepsilon$ for some $\varphi_i<T_i$, then $b\ge-\varepsilon$, and $T_i-\varphi_i\le 2(b+\varepsilon)\le 2\varepsilon+m_L$. Integrate over $\varphi_i$ with density $1/(2W)$. The variable $b$ does not depend on $\varphi_i$.
For the converse take $\varphi_i\in[T_i-\varepsilon/2,T_i)$, which lies in $[-W,W]$. There $f\ge b-\varepsilon/2\ge-\varepsilon$ and $f\le m_L/2\le\varepsilon$. $\square$

Consequence. If $\overline N(\varepsilon)\le C\varepsilon^3$, then for all large $L$ (depending on $\varepsilon$) $P(b\ge-\varepsilon/2,|T_i|\le W-\varepsilon)\le 8WC\varepsilon^2$.

## Lemma 2 (log-concavity in the shift)
Let $v$ be a fixed vector and $a(t)=\mathrm{vol}\{\varphi\in Q\cap P_n:\varphi-tv\in P_n\}$, with $a(0)>0$. Then $a$ is log-concave on $[0,\infty)$, and $a(1)/a(0)\le(a(s)/a(0))^{1/s}$ for $0<s\le1$.

Proof. The set $\{(\varphi,t):t\ge0,\ \varphi\in Q\cap P_n,\ \varphi-tv\in P_n\}$ is convex, since each condition is a set of affine inequalities in $(\varphi,t)$.
By the Brunn-Minkowski inequality the volumes of its sections at fixed $t$ are log-concave. The second statement is $a(s)\ge a(0)^{1-s}a(1)^s$. $\square$

## Lemma 3 (net flux without edge terms)
Let $\chi$ be Lipschitz on $[-W,W]$ with $\chi(\pm W)=0$. For every state $n$ and site $k$,
$E[\chi'(\varphi_k)\,1\{n^*=n\}]=\frac{1}{2W}E\big[\chi(T_k)1\{|T_k|<W\}(1\{n=n^{(1)}\}-1\{n=n^{(0)}\})\big]$.

Proof. Fix the other coordinates. If $n=n^{(1)}$, the set of $\varphi_k\in[-W,W]$ with $n^*=n$ is, up to a null set, $\{\varphi_k<T_k\}$. The integral of $\chi'$ over it is $\chi(T_k)$ if $|T_k|<W$.
It is 0 if $T_k\le-W$ (empty set) and 0 if $T_k\ge W$ (since $\chi(W)=\chi(-W)$). If $n=n^{(0)}$ the set is $\{\varphi_k>T_k\}$ and the integral is $-\chi(T_k)$ or 0 in the same way. Otherwise the set is null. Average over the other coordinates. $\square$

Multiplying by $v_k$ and summing over $k$ gives the net flux of the field $v_k\chi(\varphi_k)$ through the interior walls of $P_n$. The faces of the cube do not contribute.

## Lemma 4 (atypical states cannot bias the net flux much)
Let $\chi(x)=\min(1,(W-|x|)/\eta)$ with $0<\eta\le W$, and $S=\sum_k v_k\chi'(\varphi_k)$. For every event $B$ with $P(B)\ge e^{-h}$, $h>0$: $|E[S\mid B]|\le\eta^{-1}\sqrt{2h\sum_k v_k^2}$.

Proof. The terms are independent, have mean 0 and lie in $[-|v_k|/\eta,|v_k|/\eta]$. Hoeffding's lemma gives $E e^{\lambda S}\le\exp(\lambda^2\sum v_k^2/(2\eta^2))$. By Jensen,
$\lambda E[S|B]\le\log E[e^{\lambda S}|B]\le h+\lambda^2\sum v_k^2/(2\eta^2)$. Optimise over $\lambda>0$, and apply the same to $-S$. If $v=0$ the claim is trivial. $\square$

For a Coulomb field cut off at radius $r$, $\sum v_k^2=O(r)$. So the bias is $O(\sqrt{rh})$, against an expected total flux of order $r$.

## Lemma 5 (ties)
Let $n,n'$ both be minimisers of $H(\varphi,\cdot)$, and $n'-n=\nu_1+\nu_2$ with disjoint supports and both parts neutral. Then $0\le H(n+\nu_1)-H(n)\le-\nu_1^TV\nu_2$.

Proof. Put $c_a=H(n+\nu_a)-H(n)\ge0$. Since $H$ is quadratic, $0=H(n')-H(n)=c_1+c_2+\nu_1^TV\nu_2$. So $c_1=-\nu_1^TV\nu_2-c_2\le-\nu_1^TV\nu_2$. $\square$

## What is missing for an answer
1. **Reach of excitations.** Needed: a bound such as $P(\text{the flips at threshold }T_k\text{ reach beyond }\ell)\le\ell^{-1-c}$. It would control how distant dipoles relax when a nearby pair hops.
   This relaxation is marginal in three dimensions: by power counting, every factor $e$ in distance contributes the same order. A gap bound for relaxed charges would give it. Only the linear bound is known.
2. **Walls near the cube edge.** Lemma 3 removes the edge flux but leaves walls that flip a site with $\varphi_k$ within $\eta$ of $\pm W$. Their number must be small with probability $1-o(\varepsilon^2)$.
3. **Atypical states.** The hypothesis $P(b\ge-\varepsilon)\ge c\,\varepsilon^2$ may be carried by a set of states of probability of order $\varepsilon^2$. Statements about typical states then do not contradict it unless the response is local in $\varphi$.
E
cat > README.md <<'E'
# 3D Coulomb gap, quadratic law or depletion: HOLD
The question is **not settled**. No proof of either alternative was found. This folder keeps five proved auxiliary lemmas and the exact obstacles.

Claims (proofs in `proof.md`, numerical checks in `verify.py` on the 8-site torus):
1. A site in the band costs one factor of order epsilon/W, times the probability of a stability event that does not depend on its own disorder.
2. For a fixed ground state, the volume that survives a shift of the disorder is log-concave in the shift.
3. With a cutoff at the cube edges, the net flux through the walls of a ground-state cell is an average of a local function.
4. An event of probability e^-h can bias this net flux by at most sqrt(2 h sum v^2)/eta.
5. When two ground states tie, each neutral part of the difference costs at most its attraction to the rest.

These are standard tools applied to this model. They do not answer the question. The depletion itself is a known heuristic prediction (Efros, Skinner, Shklovskii, arXiv:1105.1712, Sec. III).

Reproduce: `python3 -I verify.py` (needs numpy, well under a minute). The checks are sampling checks with tolerances, not part of the proofs. Checks 2 and 3 contain negative controls.

Open: everything asked. The main missing estimate is a bound on how far an excitation at a threshold reaches.
E
cat >> sources.md <<'E'

Added in the proof session: one web search for a rigorous proof (23 December 2026). It showed no such proof. No new source was opened.
E
cat >> log.md <<'E'
- 2026-12-23T23:22:57Z Proof session started. Public issue search: no issue on this problem.
- 2026-12-23T23:32:44Z Three routes worked through on paper: stability with log-concavity, block large deviations, and a contradiction from the quadratic law through fractional charges. All need a bound on the reach of excitations. First checker run: check 2 failed because its negative control could not reject the reversed inequality at shift 1. The lemma itself had no violation.
- 2026-12-23T23:34:49Z Test field in check 2 raised to strength 4. All five checks pass. A scale-by-scale inequality for the dipole walls was tried and needs the same missing bound. One fresh web search found no rigorous proof. Public issue search: still none.
E
python3 -I - <<'E'
import json
json.dump({[setup field],"claim":"partial result",
"title":"No answer yet: auxiliary lemmas for dipole depletion of the 3D Coulomb gap, and the missing estimate",
"open_part":"The whole question stays open: whether the integrated density of states is of order epsilon^3 at strong disorder.",
"builds_on":"None",
"result":"The question is not settled. Five auxiliary lemmas are proved for the model as stated. They reduce a band site to a stability event at the cost of one factor of order epsilon/W, give log-concavity of the surviving disorder volume under shifts, and control the net flux through the walls of a ground-state cell. They do not give a bound better than linear in epsilon. The missing step is a bound on how far an excitation at a threshold reaches.",
"checker_note":"The five lemmas were checked by full enumeration of the 70 states of the 8-site torus on random disorder, with negative controls in two checks. These are sampling checks, not certificates.",
"sources":["Efros, Skinner, Shklovskii, arXiv:1105.1712, https://arxiv.org/abs/1105.1712, heuristic dipole depletion (Sec. III)","Mueller, Pankov, cond-mat/0611021, https://arxiv.org/abs/cond-mat/0611021, statement that saturation is hard to argue rigorously (Sec. I)","Goethe, Palassini, arXiv:0810.1047, https://arxiv.org/abs/0810.1047, status of the exponent in three dimensions (first page)","Shklovskii, arXiv:2403.19793, https://arxiv.org/abs/2403.19793, simulations did not find the depletion"],
"software":"Python 3.12.9, numpy 2.3.4",
"notes":["Method: convexity of ground-state cells in disorder space, divergence identity, entropy bound","The lemmas are standard tools applied to this model and are not claimed as an answer","Open: the whole question, and also any bound better than linear in epsilon","Closest earlier result: the heuristic argument of arXiv:1105.1712, Sec. III"],
[setup field]},open("summary.json","w"),indent=1)
E
python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],len(d['title']))"
grep -n ';' README.md proof.md log.md sources.md summary.json | head; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|[setup file]' * | head
python3 -I /TOOLS/list_issues.py --comments 5756 2>&1 | cut -c1-200 | head -8; ls; date -u

description:
Write the deliverables and check their format and the proposal thread
````

### TOOL RESULT  2026-12-23T23:35:41

````
HOLD 100
Schuture, 2026-12-23T18:56:22Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not 

1 comment(s) on #5756
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Wed Dec 23 23:35:41 UTC 2026
````

### TOOL CALL Bash  2026-12-23T23:44:34

````
command:
cd /WORK/PC-9005756
cp out/verify.py verify_old_lemmas.py; cp out/proof.md proof_old_lemmas.md
cat >> notes.md <<'E'
## NEW (23:50 UTC): power-law gap for smooth disorder, N <= C e^{8/7} (milestone 1 analogue). NOT for the uniform law.
Chain: (a) band => b_k >= -e, cost rho(T_k)*O(e). (b) if a site a within l is filled at the flip of k, resample phi_a: measure 2e+m. Sum l^3 e.
(c) else all flips within l of k have the same sign ("isolated"). #isolated <= C sum (g*nu)^2, and E over walls of sum (g*nu)^2 = E sum (g*s)(g*q), s = rho'/rho.
(d) g*q = l^{-1/2} times the smoothed potential, bounded by a maximum principle. So the isolated rate is O(l^{-1/2}). Take l = e^{-2/7}.
Uniform law: s has edge atoms. The walls that flip a site near +-W (T_k near W) leave a floor that does not decay in l. Unsolved.
Old lemmas kept in proof_old_lemmas.md, verify_old_lemmas.py.
E
cat > out/verify.py <<'E'
"""Numerical checks of the lemmas in proof.md (power-law Coulomb gap for disorder with finite Fisher information).
The theorem is proved in proof.md. These checks test each lemma on random instances."""
import itertools, math, sys
import numpy as np
rng = np.random.default_rng(7); res = {}
erfc = np.vectorize(math.erfc)
def ewald(R, L, a=2.5):
    """V_L at the rows of R (no lattice image of 0 allowed)."""
    e = a/L; R = np.asarray(R, float); s = np.full(len(R), -math.pi/(e*e*L**3))
    for m in itertools.product(range(-3, 4), repeat=3):
        d = np.sqrt(((R+L*np.array(m))**2).sum(1)); s += erfc(e*d)/d
    for m in itertools.product(range(-6, 7), repeat=3):
        k = 2*math.pi*np.array(m)/L; k2 = k@k
        if k2 > 0: s += 4*math.pi/L**3*math.exp(-k2/(4*e*e))/k2*np.cos(R@k)
    return s
# --- small torus, full enumeration ---
N = 8; S = np.array(list(itertools.product(range(2), repeat=3)))
D = (S[:, None]-S[None]) % 2; V = np.zeros((N, N)); off = ~np.eye(N, dtype=bool)
V[off] = ewald(D[off], 2); mL = max(0, -V[off].min())
assert abs(ewald([[1, 1, 1]], 2, 2.5)-ewald([[1, 1, 1]], 2, 2.0))[0] < 1e-8 and abs(2*V[0, 7]+0.80194) < 1e-4
ST = np.array([[i in c for i in range(N)] for c in itertools.combinations(range(N), 4)]).astype(int)
U0 = .5*np.einsum('si,ij,sj->s', ST-.5, V, ST-.5)
W = 2.; sg = 1.2
laws = {'gauss': (lambda n: rng.normal(0, sg, n), lambda x: np.exp(-x*x/2/sg**2)/sg/math.sqrt(2*math.pi), lambda x: -x/sg**2)}
def rc(n):
    x = rng.uniform(-W, W, (4*n[0], n[1])); y = rng.random(x.shape) < (1+np.cos(np.pi*x/W))/2
    return np.stack([x[y[:, j], j][:n[0]] for j in range(n[1])], 1)
laws['cosine'] = (rc, lambda x: np.where(np.abs(x) < W, (1+np.cos(np.pi*x/W))/2/W, 0), lambda x: -np.pi/W*np.tan(np.pi*x/2/W))
def branches(phi, k):
    h = phi@ST.T+U0-phi[:, k:k+1]*ST[:, k]; o = np.where(ST[:, k] == 1)[0]; z = np.where(ST[:, k] == 0)[0]
    return o[h[:, o].argmin(1)], z[h[:, z].argmin(1)], h[:, z].min(1)-h[:, o].min(1)
# CLAIM 1: response identity E[s(phi_k) n_a] = -E[rho(T_k) nu_a], and equal wall measure for all flipped sites
z1 = zc = zf = 0; M = 150000
for draw, rho, score in laws.values():
    phi = draw((M, N)); n = ST[(phi@ST.T+U0).argmin(1)]; face = []
    for k in range(3):
        s1, s0, T = branches(phi, k); r = rho(T)[:, None]; nu = ST[s0]-ST[s1]
        A = score(phi[:, k])[:, None]*(n-.5); B = -r*nu; d = A-B
        z1 = max(z1, np.abs(d.mean(0)/(d.std(0)/math.sqrt(M))).max())
        d = A+B; zc = max(zc, np.abs(d.mean(0)/(d.std(0)/math.sqrt(M))).max())
        key = np.minimum(s1, s0)*70+np.maximum(s1, s0)
        face.append((np.bincount(key, r[:, 0], 4900)/M, np.bincount(key, r[:, 0]**2, 4900)/M**2))
    for i, j in ((0, 1), (0, 2), (1, 2)):
        both = [a*70+b for a in range(70) for b in range(a+1, 70) if ST[a][i] != ST[b][i] and ST[a][j] != ST[b][j]]
        x, y = face[i], face[j]; ok = [q for q in both if x[0][q] > 1e-3]
        zf = max(zf, max(abs(x[0][q]-y[0][q])/math.sqrt(x[1][q]+y[1][q]) for q in ok))
res[1] = (z1 < 5 and zf < 5 and zc > 20, f"response identity z={z1:.1f}, wall measure z={zf:.1f}, wrong sign z={zc:.0f} (control)")
# CLAIM 2: two-site resampling, length of {phi_a : b_k >= -eps, a filled when k empties} <= 2 eps + m_L
worst = 0; hits = 0; grid = np.linspace(-6, 6, 6001); dx = grid[1]-grid[0]
for _ in range(500):
    p = rng.normal(0, sg, N); k = 0; a = int(rng.choice([1, 2, 4])); eps = rng.uniform(.02, V[0, 1]/2*.95)
    P = np.tile(p, (len(grid), 1)); P[:, a] = grid; s1, s0, T = branches(P, k); P[:, k] = T
    n1 = ST[s1]; e = P+(n1-.5)@V
    mu = (np.where(n1 == 1, e, -9e9).max(1)+np.where(n1 == 0, e, 9e9).min(1))/2; b = e[:, k]-mu
    c = ((b >= -eps) & (n1[:, a] == 0) & (ST[s0][:, a] == 1)).sum(); hits += c > 0
    worst = max(worst, ((c-1)*dx)/(2*eps+mL)); assert b.max() <= mL/2+1e-9
res[2] = (worst <= 1 and hits > 50, f"two-site resampling, {hits} non-empty cases, largest length/bound {worst:.3f}")
# CLAIM 3: number of isolated flips <= C * sum (g*nu)^2, on random neutral flip sets
l = 8; ax = np.arange(-4, 5); X = np.stack(np.meshgrid(ax, ax, ax, indexing='ij'), -1); r = np.sqrt((X**2).sum(-1))
g = np.where(r < l/2, 1-(r/(l/2))**2, 0); c0 = (.75**2)*(r <= l/4).sum(); worst = 0; ncase = 0; B = 32
G = np.zeros((B,)*3)
for x, v in zip(X.reshape(-1, 3), g.ravel()): G[tuple(x % B)] = v
FG = np.fft.rfftn(G)
for t in range(300):
    m = int(rng.integers(1, 12)); pts = np.unique(rng.integers(0, B if t % 2 else 12, (2*m, 3)), axis=0); sgn = rng.permutation(np.resize([1, -1], len(pts)))
    nu = np.zeros((B,)*3); nu[tuple(pts.T)] = sgn
    d = np.abs(pts[:, None]-pts[None]); d = np.minimum(d, B-d); near = (d**2).sum(-1) < l*l
    iso = (~(near & (sgn[:, None] != sgn[None])).any(1)).sum()
    y = (np.fft.irfftn(np.fft.rfftn(nu)*FG, s=(B,)*3)**2).sum(); ncase += iso > 0; worst = max(worst, iso*c0/y if y > 1e-9 else 9*(iso > 0))
res[3] = (worst <= 1+1e-9 and ncase > 50, f"isolated flips, {ncase} cases, largest ratio to the bound {worst:.3f}")
# CLAIM 4: potential bound for hop-stable states on L = 8
L = 8; Q = np.array(list(itertools.product(range(L), repeat=3))); n3 = L**3
v0 = np.zeros(n3); v0[1:] = ewald(Q[1:], L); idx = lambda d: (d % L)@np.array([L*L, L, 1])
VV = v0[idx(Q[:, None]-Q[None])]; vc = ewald(Q+.5, L); VC = vc[idx(Q[:, None]-Q[None])]
def excess(phi, n):
    q = n-.5; u = VV@q; e = phi+u; mu = (e[n == 1].max()+e[n == 0].min())/2
    return max(np.abs(u-mu).max(), np.abs(VC@q-mu).max())-np.abs(phi).max()
ex = []; stable = 0
for t in range(8):
    phi = rng.uniform(-1, 1, n3) if t % 2 else rng.normal(0, 1, n3)
    n = np.zeros(n3, int); n[rng.permutation(n3)[:n3//2]] = 1; e = phi+VV@(n-.5)
    for it in range(20000):
        o = np.where(n == 1)[0]; z = np.where(n == 0)[0]; w = e[z][None]-e[o][:, None]-VV[np.ix_(o, z)]
        j = w.argmin(); a, b = o[j//len(z)], z[j % len(z)]
        if w.flat[j] > -1e-10: stable += 1; break
        n[a], n[b] = 0, 1; e += VV[:, b]-VV[:, a]
    ex.append(excess(phi, n))
slab = excess(rng.uniform(-1, 1, n3), (Q[:, 0] < L//2).astype(int))
res[4] = (stable == 8 and max(ex) < 3 and slab > 3, f"potential bound, {stable} hop-stable states, max(|U-mu|) - max|phi| <= {max(ex):.2f}, slab state {slab:.2f} (control)")
# CLAIM 5: density comparison and the exponent
bad = 0
for (draw, rho, score), I in zip(laws.values(), (1/sg**2, (np.pi/W)**2)):
    x = rng.uniform(-5, 5, 200000); d = rng.uniform(0, 1, 200000); bad += (rho(x-d) > 2*rho(x)+I*d/2+1e-12).sum()
from fractions import Fraction as Fr
al = lambda p: 1+min(1-3*p, p/2); best = max((al(Fr(i, 700)), Fr(i, 700)) for i in range(1, 233))
res[5] = (bad == 0 and best == (Fr(8, 7), Fr(2, 7)), f"density comparison, violations {bad}, exponent {best[0]} at l = eps^-({best[1]})")
for c in res: print(f"CLAIM {c}: {'PASS' if res[c][0] else 'FAIL'} {res[c][1]}")
sys.exit(0 if all(x[0] for x in res.values()) else 1)
E
cd out; time OMP_NUM_THREADS=4 timeout 300 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo rc $?; cat check_output.txt; tail -4 ../runs/verify.err; date -u

description:
Test the lemmas of the new power-law gap theorem numerically

timeout:
320000
````

### TOOL CALL WebSearch  2026-12-23T23:44:35

````
query:
rigorous upper bound density of states vanishes at chemical potential Coulomb glass Gaussian disorder ground state proof power law Coulomb gap mathematical physics

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T23:44:36

````
query:
random field lattice Coulomb gas ground state local field distribution rigorous Fisher information integration by parts screening hyperuniformity github.io OR Zenodo Coulomb gap proof

mode:
standard
````

### TOOL RESULT  2026-12-23T23:44:36

````
real	0m1.674s
user	0m3.769s
sys	0m0.499s
rc 1
  File "numpy/random/_generator.pyx", line 1098, in numpy.random._generator.Generator.uniform
  File "numpy/random/_common.pyx", line 635, in numpy.random._common.cont
  File "numpy/random/_common.pyx", line 433, in numpy.random._common.check_constraint
ValueError: high - low < 0
Wed Dec 23 23:44:36 UTC 2026
````

### TOOL RESULT  2026-12-23T23:44:42

````
Web search results for query: "rigorous upper bound density of states vanishes at chemical potential Coulomb glass Gaussian disorder ground state proof power law Coulomb gap mathematical physics"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1605.01822"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/cond-mat/9601080"},{"title":"Fogler ElectronGlass KITP","url":"https://www.on.kitp.ucsb.edu/online/electroglass10/fogler/pdf/Fogler_ElectronGlass_KITP.pdf"},{"title":"Suppressed Density of States in Self-Generated Coulomb Glasses","url":"https://ar5iv.arxiv.org/html/1605.01822"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0004327"},{"title":"Coulomb gap in the one-particle density of states in three-dimensional systems with localized electrons","url":"https://ar5iv.labs.arxiv.org/html/1105.1712"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/cond-mat/0011093"},{"title":"1/f Noise in a Coulomb Glass","url":"https://arxiv.org/pdf/cond-mat/0007085"},{"title":"Density of States and Critical Behavior of the Coulomb Glass","url":"https://arxiv.org/pdf/0805.4640"},{"title":"Thermodynamics and transport properties of interacting systems with localized electrons","url":"https://arxiv.org/pdf/cond-mat/0011093"}]

The search didn't turn up a rigorous mathematical-physics proof of the Coulomb gap for Gaussian disorder. The results are mostly physics papers and talks, with a few relevant pointers.

- **Efros–Shklovskii background:** The standard result is a soft gap that depends only on dimension. One source describes the gap as a consequence of stability of the ground state, which is derived from stability criteria rather than a full theorem. Derivation of the Coulomb gap uses stability criteria of the ground state.
- **Closest to a controlled derivation:** Fogler's KITP slides state the aim to derive the 1D Coulomb gap rigorously, and report that the classical 1D problem has been solved in a 
controlled way. The slides say the result agrees with Efros 1976 rather than a later revision. This is the strongest candidate for your 1D case, though it is slides, not a peer-reviewed paper I could verify here.
- **Numerics in 3D:** Surer et al. report that results in three dimensions are consistent with the Efros and Shklovskii prediction. This is numerical evidence, not proof.
- **Renormalization-group and ε-expansion approaches:** Johnson and Khmelnitskii derive the standard result in the critical dimension d=1 using leading-order logarithmic corrections, which is a perturbative argument. an ǫ-expansion with ǫ = D − 1. reproduces the ES power law in another treatment.
- **Ground-state vanishing:** A 2D study notes that for Coulomb interactions the tunneling density of states turns to zero as a power law in the vicinity of the Fermi level, as argued by Efros and Shklovskii, which is again an argument rather than a theorem.

For a true rigorous upper bound on the density of states at the chemical potential under Gaussian disorder, I'd suggest searching for mathematical-physics work on the Coulomb glass or on the Efros–Shklovskii stability argument, possibly in the math-ph arXiv listing or in Fogler's published 1D paper.


````

### TOOL RESULT  2026-12-23T23:44:43

````
Web search results for query: "random field lattice Coulomb gas ground state local field distribution rigorous Fisher information integration by parts screening hyperuniformity github.io OR Zenodo Coulomb gap proof"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1904.05321v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1904.05321v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1904.05321"},{"title":"Ground States And Hyperuniformity Of The Hierarchical Coulomb Gas In All Dimensions","url":"https://arxiv.org/pdf/1904.05321"},{"title":"Ground states and hyperuniformity of the hierarchical Coulomb gas in all dimensions","url":"https://academicnewsletter.sufe.edu.cn/info/429969"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1707.04328"},{"title":"Rigidity of the three-dimensional hierarchical Coulomb gas","url":"https://arxiv.org/pdf/1708.01965"},{"title":"Hyperuniform random measures, transport and rigidity","url":"https://arxiv.org/pdf/2510.18392"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.18588v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.18588v1"}]

The single search didn't turn up a paper matching the full combination you described: random-field lattice Coulomb gas, ground-state local field distribution, Fisher information, integration by parts. It also didn't return anything from GitHub Pages or Zenodo. The closest material is the Coulomb gas hyperuniformity literature.

- **Hierarchical Coulomb gas, ground states and hyperuniformity (Ganguly and Sarkar, arXiv:1904.05321):** This paper studies ground-state configurations of the hierarchical model and uses them to prove a fluctuation result in any dimension. Its proof relies on an energy-entropy comparison.
- **Chatterjee, "Rigidity of the three-dimensional hierarchical Coulomb gas" (arXiv:1708.01965):** This is the first proof of hyperuniformity for a Coulomb-type system in dimension three, with fluctuations of cube-root order, matching a known prediction for the 3D Coulomb gas.
- **Recent 2D Coulomb gas results (arXiv:2510.18392 and arXiv:2404.18588):** The first reports on hyperuniform random measures, transport and rigidity. It covers 2D and 3D Coulomb gas hyperuniformity and notes the 2D Coulomb gas can be represented as a 2-perturbed lattice. The second links finite regularized Coulomb energy to finite 2-Wasserstein distance and hyperuniformity in 2D, using a screening construction.

For the specific lattice, random-field, local-field-distribution and Fisher-information angle, a follow-up search with different terms (for example "random field Ising model Coulomb ground state" or "Fisher information local field lattice") would be the next step. I can run one if you want.


````

### TOOL CALL Bash  2026-12-23T23:44:53

````
command:
cd /WORK/PC-9005756/out
python3 -I - <<'E'
p='verify.py'; s=open(p).read()
s=s.replace("def branches(phi, k):\n    h = phi@ST.T+U0","def branches(phi, k, U0=U0):\n    h = phi@ST.T+U0")
s=s.replace("worst = 0; hits = 0; grid","# (the lemma holds for any symmetric interaction, here plain 1/r on the open cube, since V_2 < 0 violates V > 2 eps)\nr1 = np.sqrt(((S[:, None]-S[None])**2).sum(-1)); Vo = np.zeros((N, N)); Vo[off] = 1/r1[off]; Uo = .5*np.einsum('si,ij,sj->s', ST-.5, Vo, ST-.5)\nworst = 0; hits = 0; grid")
s=s.replace("a = int(rng.choice([1, 2, 4])); eps = rng.uniform(.02, V[0, 1]/2*.95)","a = int(rng.integers(1, 8)); eps = rng.uniform(.02, Vo[0, a]/2*.95)")
s=s.replace("s1, s0, T = branches(P, k); P[:, k] = T","s1, s0, T = branches(P, k, Uo); P[:, k] = T").replace("(n1-.5)@V\n","(n1-.5)@Vo\n")
s=s.replace("((c-1)*dx)/(2*eps+mL)); assert b.max() <= mL/2+1e-9","((c-1)*dx)/(2*eps)); assert b.max() <= 1e-9").replace("<= 2 eps + m_L\n","<= 2 eps + m, m = max(0, -min V)\n")
open(p,'w').write(s)
E
time OMP_NUM_THREADS=4 timeout 300 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo rc $?; cat check_output.txt; tail -4 ../runs/verify.err; date -u

description:
Correct the setting of check 2 and rerun the checker

timeout:
320000
````

### TOOL RESULT  2026-12-23T23:44:58

````
real	0m4.391s
user	0m12.130s
sys	0m0.535s
rc 1
CLAIM 1: PASS response identity z=3.3, wall measure z=2.6, wrong sign z=772 (control)
CLAIM 2: FAIL two-site resampling, 34 non-empty cases, largest length/bound 0.378
CLAIM 3: PASS isolated flips, 206 cases, largest ratio to the bound 0.302
CLAIM 4: PASS potential bound, 8 hop-stable states, max(|U-mu|) - max|phi| <= 0.49, slab state 11.44 (control)
CLAIM 5: PASS density comparison, violations 0, exponent 8/7 at l = eps^-(2/7)
/WORK/PC-9005756/out/verify.py:71: DeprecationWarning: `axes` should not be `None` if `s` is not `None` (Deprecated in NumPy 2.0). In a future version of NumPy, this will raise an error and `s[i]` will correspond to the size along the transformed axis specified by `axes[i]`. To retain current behaviour, pass a sequence [0, ..., k-1] to `axes` for an array of dimension k.
  y = (np.fft.irfftn(np.fft.rfftn(nu)*FG, s=(B,)*3)**2).sum(); ncase += iso > 0; worst = max(worst, iso*c0/y if y > 1e-9 else 9*(iso > 0))
Wed Dec 23 23:44:58 UTC 2026
````

### TOOL CALL Bash  2026-12-23T23:46:08

````
command:
cd /WORK/PC-9005756/out
python3 -I - <<'E'
p='verify.py'; s=open(p).read()
s=s.replace("M = 150000","M = 500000").replace("range(500)","range(2500)")
s=s.replace("s=(B,)*3)**2","s=(B,)*3, axes=(0, 1, 2))**2")
open(p,'w').write(s)
E
cat > proof.md <<'E'
# A power-law Coulomb gap for disorder with finite Fisher information

## 0. Statement
Model: the lattice Coulomb glass of the problem (torus $\Lambda_L$, half filling, Ewald potential $V=V_L$, true ground state $n^*$, $\varepsilon_i$, $\mu=\mu_L$, $\tilde\varepsilon_i=\varepsilon_i-\mu$), with **one change**.
The $\varphi_i$ are i.i.d. with a density $\rho$ on $\mathbb R$ such that $\rho$ is locally absolutely continuous,
$I=\int\rho'^2/\rho<\infty$ and $A=E\varphi^4<\infty$. ($\rho'/\rho$ is set to 0 where $\rho=0$.)

**Theorem.** There is $C=C(I,A)<\infty$ with $\limsup_{L\to\infty}N_L(\varepsilon)\le C\,\varepsilon^{8/7}$ for all $0<\varepsilon\le 1$.

The class contains every centred Gaussian, and the uniform density on $[-W,W]$ with its two edges smoothed over any fixed width, for every $W>0$.
**It does not contain the uniform density itself**, which jumps at $\pm W$, so $I=\infty$. The question of the problem, posed for the uniform density, is not settled by this theorem (Section 7).
The exponent $8/7$ is above the exponent 1 of the resampling bound and below the predicted 3.

Conventions. $C,c$ are positive constants that depend only on $I,A$. "Absolute" ones depend on nothing. $q_a=n_a-\frac12$, so $\sum q_a=0$. $m=\max(0,-\min V)=O(1/L)$.
$V(r)\ge 1/|r|-C/L$ for $|r|\le L/4$. Since $\rho(x)\le\frac12\int|\rho'|\le\frac12\sqrt I$, $\rho$ is bounded. All minimisers below are a.s. unique.

**Branches.** Fix $k$ and all $\varphi_a$, $a\ne k$. Let $R(n)=H(n)-\varphi_kn_k$, let $n^{(1)},n^{(0)}$ minimise $R$ over $n_k=1$, $n_k=0$, and $T_k=R(n^{(0)})-R(n^{(1)})$.
The ground state is $n^{(1)}$ for $\varphi_k<T_k$ and $n^{(0)}$ for $\varphi_k>T_k$. Put $\nu=n^{(0)}-n^{(1)}$, so $\nu_k=-1$ and $\sum\nu_a=0$.
Let $b_k$ be the value of $\tilde\varepsilon_k$ computed with $n^{(1)}$ at $\varphi_k=T_k$. $T_k,b_k,\nu$ do not depend on $\varphi_k$.

## 1. A site in the band
**Lemma 1.** With $\delta=2\varepsilon+m$: $P(|\tilde\varepsilon_k|\le\varepsilon,n^*_k=1)\le 2\delta\,E[\rho(T_k)1\{b_k\ge-\varepsilon\}]+I\delta^2/2$. Also $b_k\le m/2$.

Proof. On the branch $n^{(1)}$, $\varepsilon_k$ has slope 1 in $\varphi_k$ and the other $\varepsilon_a$ are constant, so $\mu$ has slope 0 or 1/2 and $\tilde\varepsilon_k$ has slope at least 1/2.
Stability under one hop gives $\max_{occ}\varepsilon-\min_{emp}\varepsilon\le m$ whenever $n^{(1)}$ is the ground state, so $\tilde\varepsilon_k\le m/2$ there. By continuity $b_k\le m/2$.
If the site is occupied and in the band, then $b_k\ge-\varepsilon$ and $0\le T_k-\varphi_k\le2(b_k+\varepsilon)\le\delta$.
For $0\le d\le\delta$, $|\sqrt{\rho(T-d)}-\sqrt{\rho(T)}|\le\int_{T-d}^{T}\frac{|\rho'|}{2\sqrt\rho}\le\frac12\sqrt{I\delta}$, so $\rho(T-d)\le2\rho(T)+I\delta/2$. Integrate over $d\in[0,\delta]$. $\square$

## 2. If a nearby site is filled when $k$ empties
**Lemma 2.** Let $a\ne k$ and $V(a-k)>2\varepsilon$. Then $E[\rho(T_k)1\{b_k\ge-\varepsilon,\ \nu_a=+1\}]\le(\sup\rho)^2(2\varepsilon+m)$.

Proof. Fix all $\varphi_c$, $c\ne k,a$. As $\varphi_a$ grows, $n^{(1)}_a$ switches once from 1 to 0 at some $t_1$, and $n^{(0)}_a$ at some $t_0$. So $\nu_a=+1$ exactly for $t_1<\varphi_a<t_0$, and there both states are constant.
On this interval $T_k$ has slope $n^{(0)}_a-n^{(1)}_a=1$. At $\varphi_k=T_k$, computed with $n^{(1)}$, $\varepsilon_k$ and $\varepsilon_a$ both have slope 1 in $\varphi_a$, and all other $\varepsilon_c$ are constant.
Here $k$ is occupied and $a$ is empty. So $\max_{occ}\varepsilon$ and $\min_{emp}\varepsilon$ each have slope 0 or 1, $\mu$ has slope in $\{0,\frac12,1\}$, and $b_k$ has slope in $\{0,\frac12,1\}$.
Slope 0 needs $k$ to be the highest occupied and $a$ the lowest empty site. Then $b_k=(\varepsilon_k-\varepsilon_a)/2\le-V(a-k)/2<-\varepsilon$, by stability of $n^{(1)}$ under the hop $k\to a$.
So $b_k$ is nondecreasing, and where $b_k\ge-\varepsilon$ its slope is at least 1/2. Since $b_k\le m/2$, the set $\{b_k\ge-\varepsilon\}$ in the interval has length at most $2(\varepsilon+m/2)$. $\square$

For $1\le l\le1/(3\varepsilon)$ and $L$ large, $V(r)>2\varepsilon$ for $0<|r|<l$. Let $F_l(k)$ be the event that no $a$ with $|a-k|<l$ has $\nu_a=+1$. Summing over $O(l^3)$ sites,
$$E[\rho(T_k)1\{b_k\ge-\varepsilon\}]\le C\,l^3(2\varepsilon+m)+E[\rho(T_k)1_{F_l(k)}].\qquad(1)$$

## 3. The wall measure and a response identity
The set of $\varphi$ where two given states $n,n'$ are both ground states lies in the hyperplane $\sum_a\nu_a\varphi_a=\mathrm{const}$ with $\nu=n'-n\in\{-1,0,1\}^{\Lambda_L}$.
For $k$ with $\nu_k\ne0$ parametrise this wall by $(\varphi_a)_{a\ne k}$. The measure $\mathbf m=\prod_a\rho(\varphi_a)\prod_{a\ne k}d\varphi_a$ on it does not depend on the choice of $k$, because the change from $k$ to $k'$ has Jacobian $|\nu_k/\nu_{k'}|=1$.
Hence, for functions $\Psi_k\ge0$ (or integrable) of the wall point that are even in $\nu$,
$$\sum_kE[\rho(T_k)\Psi_k]=\sum_{walls}\int\sum_{k:\nu_k\ne0}\Psi_k\,d\mathbf m.\qquad(2)$$

**Lemma 3.** Let $g$ be an even function on $\Lambda_L$, $\theta=g*g$, $(g*f)(y)=\sum_ag(y-a)f_a$, $s_k=\rho'(\varphi_k)/\rho(\varphi_k)$. Then
$$\sum_{walls}\int\sum_y(g*\nu)(y)^2d\mathbf m=E\sum_y(g*s)(y)\,(g*q)(y)\le\Big(NI\sum_xg(x)^2\Big)^{1/2}\Big(E\sum_y(g*q)(y)^2\Big)^{1/2}.$$

Proof. $\sum_y(g*\nu)^2=\sum_k\nu_k(\theta*\nu)_k$ is even in $\nu$. By (2) (with $\Psi_k=\nu_k(\theta*\nu)_k$, bounded for fixed $L$) the left side is $-\sum_kE[\rho(T_k)(\theta*\nu)_k]$, with $\nu=n^{(0)}-n^{(1)}$.
Let $Q_k=(\theta*q)_k$. As a function of $\varphi_k$ it equals $Q^{(1)}$ below $T_k$ and $Q^{(0)}$ above. Since $\rho$ vanishes at $\pm\infty$ and $\rho'$ is integrable,
$\int\rho'(\varphi_k)Q_k\,d\varphi_k=\rho(T_k)(Q^{(1)}-Q^{(0)})=-\rho(T_k)(\theta*\nu)_k$. So the left side is $\sum_kE[s_kQ_k]=E\sum_y(g*s)(g*q)$. Now use the Cauchy-Schwarz inequality.
The $s_k$ are independent with mean 0 and variance $I$, so $E\sum_y(g*s)^2=NI\sum g^2$. $\square$

## 4. Isolated flips
Take $l\ge4$, $L>4l$. Let $\eta_0$ be a smooth radial probability density supported in the ball of radius $1/4$, $G$ smooth, radial, $0\le G\le1$, $G=1$ for $|x|\le5/16$, $G=0$ for $|x|\ge3/8$,
$g_1(x)=l^{-3/2}G(x/l)$ and $g=g_1*\eta_0$. Then $g\ge0$, $g=l^{-3/2}$ for $|x|\le l/4$, $g=0$ for $|x|\ge l/2$, and $\sum_xg(x)^2\le C$.

**Lemma 4.** Call $k$ with $\nu_k\ne0$ isolated if no $a$ with $|a-k|<l$ has $\nu_a=-\nu_k$. Then $\#\{\text{isolated }k\}\le C\sum_y(g*\nu)(y)^2$ with an absolute $C$.

Proof. Let $M_y$ be the number of isolated $k$ with $|y-k|\le l/4$, and suppose $M_y\ge1$. If $|y-a|<l/2$ then $|a-k|<3l/4<l$ for each such $k$. So all $\nu_a\neq0$ with $g(y-a)\ne0$ have the same sign.
Therefore $|(g*\nu)(y)|\ge l^{-3/2}M_y$, and the square is at least $l^{-3}M_y$. Sum over $y$. Each isolated $k$ is counted at least $c\,l^3$ times. $\square$

For $\nu=n^{(0)}-n^{(1)}$, $\nu_k=-1$, $F_l(k)$ says that $k$ is isolated. By (2), Lemmas 3 and 4 and translation invariance,
$$E[\rho(T_k)1_{F_l(k)}]\le C\Big(\frac1NE\sum_y(g*q)(y)^2\Big)^{1/2}.\qquad(3)$$

## 5. The potential is bounded
Let $U(x)=\sum_aq_aV(x-a)$ on the continuous torus and $\tilde U=U*\eta_0$. By neutrality $-\Delta\tilde U=4\pi\varrho$, $\varrho(x)=\sum_aq_a\eta_0(x-a)$, a bounded smooth function.

**Lemma 5.** There are absolute $c,C>0$ such that for $L$ large, all $\varphi$ and all $x$: $|\tilde U(x)-\mu|\le C+\sup_{k\in\mathbb Z^3}(|\varphi_k|-c|k-x|^2)^+$, with $\varphi$ and $n^*$ extended periodically.

Proof. *(a) Self term.* Let $u_k=\sum_{a\ne k}q_aV(k-a)=\varepsilon_k-\varphi_k$. Near 0, $V(x)=1/|x|+\psi(x)$ with $\psi$ smooth, $\Delta\psi=4\pi/L^3$, $|\psi(0)|\le C/L$. Away from lattice images of 0, $\Delta V=4\pi/L^3$.
By the mean value property $(V*\eta_0)(k-a)-V(k-a)=\kappa_L=O(L^{-3})$, the same for all $a\ne k$. So $\tilde U(k)-u_k=-q_k\kappa_L+q_k(V*\eta_0)(0)$, and $|\tilde U(k)-u_k|\le C$.

*(b) Upper bound.* Fix $x$ and let $\Psi(z)=\tilde U(z)-c|z-x|^2$ on $\mathbb R^3$. Since $\tilde U$ is bounded and continuous, $\Psi$ has a global maximum at some $z^*$.
Case A: no occupied site within distance 2 of $z^*$. In the ball $B_1(z^*)$ we have $\Delta\Psi=2\pi\sum_a\eta_0(z-a)-6c$. With $\Gamma(z)=\frac1{4\pi}(\frac1{|z-z^*|}-1)$,
$\int_{B_1(z^*)}\Delta\Psi\,\Gamma$ is the mean of $\Psi$ over the unit sphere around $z^*$ minus $\Psi(z^*)$, so it is at most 0. But some lattice point is within $\sqrt3/2<1$ of $z^*$, so $\int_{B_1(z^*)}2\pi\sum_a\eta_0(z-a)\Gamma\ge\kappa_0>0$,
with $\kappa_0$ absolute by continuity and periodicity in $z^*$. And $\int_{B_1(z^*)}6c\,\Gamma=c$. For $c<\kappa_0$ this is a contradiction.
Case B: there is an occupied $k$ with $|k-z^*|\le2$. Let $w=\Psi(z^*)-\Psi\ge0$. Then $w(z^*)=0$ and $|\Delta w|\le K$ with $K$ absolute. For such functions the mean over a ball of radius $r$ differs from the value at the centre by at most $Kr^2/10$.
So $w(k)\le\mathrm{mean}_{B_3(k)}w+\frac{9K}{10}\le(5/3)^3\,\mathrm{mean}_{B_5(z^*)}w+\frac{9K}{10}\le(5/3)^3\frac{25K}{10}+\frac{9K}{10}\le C$. Hence
$\tilde U(x)=\Psi(x)\le\Psi(z^*)\le\Psi(k)+C=\tilde U(k)-c|k-x|^2+C\le u_k-c|k-x|^2+C$. Since $k$ is occupied, $u_k=\varepsilon_k-\varphi_k\le\mu+m/2-\varphi_k$. This is the upper bound.

*(c) Lower bound.* Apply (b) after the exchange $n\to1-n$, $\varphi\to-\varphi$, which maps ground states to ground states and $(U,\mu)$ to $(-U,-\mu)$. $\square$

**Consequence.** $E|\tilde U(x)-\mu|^2\le C$, uniformly in $x$ and $L$, because $E\sup_k((|\varphi_k|-c|k-x|^2)^+)^2\le\sum_{k}\min\{E\varphi^2,\ A\,(c|k-x|^2)^{-2}\}\le C$. Here $E(|\varphi|-t)_+^2\le E|\varphi|^4t^{-2}$ was used, and the sum converges in three dimensions.

**Lemma 6.** $E(g*q)(y)^2\le C/l$ for every $y$.

Proof. $(g*q)(y)=\int g_1(y-x)\varrho(x)dx=-\frac1{4\pi}\int\Delta g_1(y-x)\,(\tilde U(x)-\mu)\,dx$, since $\int\Delta g_1=0$. And $\int|\Delta g_1|\le C\,l^{-3/2-2+3}=Cl^{-1/2}$. Use the Cauchy-Schwarz inequality and the consequence above. $\square$

## 6. End of the proof
(3) and Lemma 6 give $E[\rho(T_k)1_{F_l(k)}]\le Cl^{-1/2}$. With (1), Lemma 1 and $m\to0$,
$$\limsup_LP(|\tilde\varepsilon_k|\le\varepsilon,n^*_k=1)\le C\varepsilon\,(l^3\varepsilon+l^{-1/2})+C\varepsilon^2,\qquad4\le l\le1/(3\varepsilon).$$
Take $l=4\varepsilon^{-2/7}$, which is allowed for small $\varepsilon$. Both terms in the bracket are of order $\varepsilon^{1/7}$. Empty sites follow from the exchange $n\to1-n$, $\varphi\to-\varphi$, since $\rho(-\cdot)$ has the same $I$ and $A$.
For $\varepsilon$ bounded below the bound holds trivially with a larger $C$, since $N_L\le1$. $\blacksquare$

## 7. What this does not give
- **The uniform density.** Lemma 3 then has extra terms $E[Q_k\mid\varphi_k=\pm W]$. They come from walls where a site flips with $\varphi_k$ next to $\pm W$. No decay in $l$ was found for them.
  Smoothing the edges over a width $\eta$ gives the theorem with a constant that grows at least like $\eta^{-1/2}$, and this constant prevents a limit $\eta\to0$.
- **The exponent 3, and the choice between a quadratic law and depletion**, for any disorder. An upper bound with exponent $8/7$ is compatible with both.
- **Lower bounds on $N$.** None is proved.
E
time OMP_NUM_THREADS=4 timeout 300 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo rc $?; cat check_output.txt; tail -4 ../runs/verify.err; date -u

description:
Write the full proof and rerun the checker with more samples

timeout:
320000
````

### TOOL RESULT  2026-12-23T23:46:24

````
real	0m15.516s
user	0m45.669s
sys	0m1.253s
rc 0
CLAIM 1: PASS response identity z=2.6, wall measure z=2.7, wrong sign z=1409 (control)
CLAIM 2: PASS two-site resampling, 194 non-empty cases, largest length/bound 0.389
CLAIM 3: PASS isolated flips, 206 cases, largest ratio to the bound 0.302
CLAIM 4: PASS potential bound, 8 hop-stable states, max(|U-mu|) - max|phi| <= 0.49, slab state 11.43 (control)
CLAIM 5: PASS density comparison, violations 0, exponent 8/7 at l = eps^-(2/7)
Wed Dec 23 23:46:24 UTC 2026
````

## ASSISTANT  2026-12-23T23:46:37

The proof survives my re-check and all five checks pass. I'll write the deliverables now, stating up front that the theorem doesn't cover the uniform law the question asks about.

### TOOL CALL Bash  2026-12-23T23:46:56

````
command:
cd /WORK/PC-9005756/out
cat > README.md <<'E'
# A proved power-law Coulomb gap in 3D for smooth disorder (partial result)
**Result.** Take the 3D lattice Coulomb glass of the problem, but draw the on-site energies from a density with finite Fisher information and finite fourth moment. Examples are every centred Gaussian, or the uniform law with edges smoothed over any fixed width.
Then the integrated density of states of the true ground state satisfies limsup_L N_L(eps) <= C eps^(8/7). No smallness or largeness of the disorder is assumed.

**What stays open.** The question itself. It is posed for the uniform law on [-W, W], and that law is **not covered**, because its density jumps at the edges. The theorem also does not decide between the quadratic law and depletion, for any disorder, and it gives no lower bound.

Closest earlier results: the linear bound 4 eps/W in the problem statement, and the heuristic arguments for exponent 3 or exponential depletion (Efros, Skinner, Shklovskii, arXiv:1105.1712). New here: a proof with an exponent above 1.

Claims (proofs in `proof.md`, tests in `verify.py`):
1. The averaged response of the ground state to the disorder equals an average with the score rho'/rho, and one wall measure serves all sites that flip together (Section 3).
2. If a site at distance below l is filled when site k empties, the stability event of k costs a second factor of order eps (Lemma 2).
3. The number of flips with no opposite flip within l is at most C times the squared smoothed charge of the flip (Lemma 4).
4. The smoothed potential minus mu is bounded by a local maximum of the disorder plus a constant (Lemma 5).
5. Together: N <= C eps (l^3 eps + l^(-1/2)) + C eps^2, and l = eps^(-2/7) gives the exponent 8/7 (Sections 1 and 6).

Reproduce: `python3 -I verify.py` (needs numpy, under a minute). It tests each lemma on random instances. It is not a substitute for the proof. Checks 1 and 4 contain negative controls.
E
sed -i 's/It showed no such proof. No new source was opened./It showed no such proof.\nLater the same day: two more web searches (Gaussian disorder, and screening or hyperuniformity with github.io and Zenodo). No proof of a gap in three dimensions was listed. One hit, slides by Fogler, concerns the one-dimensional gap. The hits were read as search results only and are not used./' sources.md
cat >> log.md <<'E'
- 2026-12-23T23:44:36Z New idea: write the averaged response of the ground state through the score of the disorder density and the bounded electrostatic potential. This bounds the reach of excitations by l^(-1/2) when the density has finite Fisher information. First checker run for the new lemmas stopped with an error: the two-site check used the 2x2x2 torus, where the potential is negative and the hypothesis of the lemma cannot hold.
- 2026-12-23T23:44:58Z Two-site check moved to the open cube with 1/r. It ran below the required number of cases (34 of 50), with no violation. Number of trials raised. Two more web searches found no proof of a gap in three dimensions.
- 2026-12-23T23:46:24Z Full proof written: N <= C eps^(8/7) for disorder with finite Fisher information. All five checks pass. The earlier auxiliary lemmas were replaced by this theorem.
- 2026-12-23T23:46:24Z Dead end: the uniform law. Walls that flip a site next to the edge of the disorder range leave a term with no proved decay.
E
python3 -I - <<'E'
import json
json.dump({[setup field],"claim":"partial result",
"title":"Proved Coulomb gap N <= C eps^(8/7) for Gaussian or smooth disorder (uniform disorder stays open)",
"open_part":"The question (quadratic law or not, for uniform disorder at large W) is not settled. The result proves the analogue of the first milestone, a power-law gap with exponent above 1, for a different class of disorder laws.",
"builds_on":"None",
"result":"Consider the 3D lattice Coulomb glass of the problem with one change: the on-site energies have a density with finite Fisher information and finite fourth moment. Then the integrated density of states of the true ground state satisfies $\\limsup_L N_L(\\varepsilon) \\le C \\varepsilon^{8/7}$. This covers every centred Gaussian and every uniform law with smoothed edges, at any disorder strength. The uniform law of the problem is not covered, because its density jumps at the edges. The proof bounds how often a site can empty with no site filled within distance $l$, by a rate of order $l^{-1/2}$. It uses an integration by parts in the disorder and a maximum principle for the potential. The result does not decide between the quadratic law and exponential depletion.",
"checker_note":"The theorem is proved in proof.md. The program tests each lemma on random instances (full enumeration on 8 sites, hop-stable states on 512 sites), with negative controls in two checks. The proof was checked by its author only.",
"sources":["Efros, Skinner, Shklovskii, arXiv:1105.1712, https://arxiv.org/abs/1105.1712, model and heuristic dipole depletion (Sec. III)","Mueller, Pankov, cond-mat/0611021, https://arxiv.org/abs/cond-mat/0611021, statement that saturation is hard to argue rigorously (Sec. I)","Goethe, Palassini, arXiv:0810.1047, https://arxiv.org/abs/0810.1047, status of the exponent in three dimensions (first page)","Shklovskii, arXiv:2403.19793, https://arxiv.org/abs/2403.19793, simulations did not find the depletion"],
"software":"Python 3.12.9, numpy 2.3.4",
"notes":["Method: resampling of two sites, integration by parts in the disorder, maximum principle for the smoothed potential","Hypotheses: i.i.d. disorder, density with finite Fisher information and finite fourth moment, half filling, L to infinity before epsilon to 0","Open: the uniform law, the exponent 3, any lower bound, and the choice between the two alternatives of the question","Closest earlier result: the linear bound 4 epsilon/W in the problem statement. New: an exponent above 1, for a different class of disorder laws","No earlier proof of a power-law gap in three dimensions was found in web searches"],
[setup field]},open("summary.json","w"),indent=1)
d=json.load(open("summary.json"));print(d['setup field'],len(d["title"]))
E
echo '- 23:50 UTC deliverables written as [setup value], partial result. Uniform law not covered, said in every file.' >> ../notes.md
grep -n ';' README.md proof.md log.md sources.md summary.json | cut -c1-160; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' * ; 
python3 -I /TOOLS/list_issues.py PC-9005756; python3 -I /TOOLS/list_issues.py --comments 5756 2>&1 | tail -1; ls; date -u

description:
Write the deliverables, check style rules, recheck public issues
````

### TOOL RESULT  2026-12-23T23:46:58

````
[setup value] 97
0 issue(s) name PC-9005756
1 comment(s) on #5756
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Wed Dec 23 23:46:58 UTC 2026
````

## ASSISTANT  2026-12-23T23:46:59

Done.

## USER  2026-12-23T23:57:36

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T23:57:40

````
command:
cd /WORK/PC-9005756; date -u; ls -la . out; wc notes_review.md; cut -c1-3000 notes_review.md | head -150

description:
Read the reviewer's list of problems
````

### TOOL RESULT  2026-12-23T23:57:41

````
Wed Dec 23 23:57:41 UTC 2026
.:
total 136
drwxrwxr-x   6 user user  4096 Dec 23 23:57 .
drwxrwxr-x 289 user user 16384 Dec 23 23:48 ..
-rw-rw-r--   1 user user  7872 Dec 23 22:48 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 23:21 dl
drwxrwxr-x   2 user user  4096 Dec 23 22:38 input
-rw-rw-r--   1 user user  4420 Dec 23 23:46 notes.md
drwxrwxr-x   2 user user  4096 Dec 23 23:46 out
-rw-rw-r--   1 user user  6016 Dec 23 22:48 notes_plan.md
-rw-rw-r--   1 user user  5129 Dec 23 23:22 notes_literature.md
-rw-rw-r--   1 user user  1539 Dec 23 22:46 probe_logconcave.py
-rw-rw-r--   1 user user  2374 Dec 23 22:46 probe_soft.py
-rw-rw-r--   1 user user  5751 Dec 23 23:44 proof_old_lemmas.md
-rw-rw-r--   1 user user  8354 Dec 23 23:57 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 23 23:32 runs
-rw-rw-r--   1 user user  5105 Dec 23 23:44 verify_old_lemmas.py

out:
total 48
drwxrwxr-x 2 user user  4096 Dec 23 23:46 .
drwxrwxr-x 6 user user  4096 Dec 23 23:57 ..
-rw-rw-r-- 1 user user  1916 Dec 23 23:46 README.md
-rw-rw-r-- 1 user user   434 Dec 23 23:46 check_output.txt
-rw-rw-r-- 1 user user  2748 Dec 23 23:46 log.md
-rw-rw-r-- 1 user user 11143 Dec 23 23:46 proof.md
-rw-rw-r-- 1 user user  2696 Dec 23 23:46 summary.json
-rw-rw-r-- 1 user user  1846 Dec 23 23:46 sources.md
-rw-rw-r-- 1 user user  7172 Dec 23 23:46 verify.py
  51 1473 8354 notes_review.md
[setup line removed]
Closest earlier result: the resampling bound N_L <= 8 eps sup(rho) (4 eps/W for the uniform law), written out in the proposal issue #5756 under "Rigorous results". The eps^3 bound of Efros, Skinner, Shklovskii (arXiv:1105.1712, p. 2) is a heuristic, not a proof.
[setup line removed]

## Does it settle the whole question?

| Part of the question | Status | Why |
|---|---|---|
| Model: torus, tin-foil Ewald potential, half filling, true ground state, L to infinity first | kept | proof.md Section 0 uses the same model and limits |
| Disorder: i.i.d. uniform on [-W, W] | **changed** | replaced by a density with finite Fisher information and finite fourth moment. The uniform law has infinite Fisher information and is excluded (stated in proof.md Sections 0 and 7) |
| (Yes): 0 < liminf N/eps^3 <= limsup N/eps^3 < infinity for all large W | not touched | no lower bound, exponent 8/7 instead of 3 |
| (No): for arbitrarily large W, liminf N/eps^3 = 0 or limsup N/eps^3 = infinity | not touched | an upper bound with exponent 8/7 is compatible with both alternatives |
| Milestone 1 (any exponent above 1, for the model as stated) | analogue only | proved for smooth disorder at every strength, not for the uniform law |
| Milestones 2, 3, 4 | not touched | |

The submission says all of this itself and calls the result a "partial result". That label is right. It is not a full solution and does not claim to be one.

## What I checked and how

**Statement.** Same Hamiltonian, same N_L (two-sided, per site), same order of limits. One hypothesis changed (the diso
[... 6416 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T23:57:42

````
command:
python3 -I /TOOLS/list_issues.py PC-9005756; python3 -I /TOOLS/list_issues.py --comments 5756 2>&1 | tail -3 | cut -c1-600

description:
Recheck public issues and the proposal thread
````

### TOOL RESULT  2026-12-23T23:57:43

````
0 issue(s) name PC-9005756
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you. 3. We post the outcome and any questions in this thread. Please answer questions here. This first reply is automatic. The literature check and review are done by people, so th

1 comment(s) on #5756
````

### TOOL CALL Bash  2026-12-23T23:58:52

````
command:
cd /WORK/PC-9005756; cp out/verify.py runs/verify_before_review.py
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
i=s.index("# CLAIM 3:"); head=s[:i]
head=head.replace("def branches(phi, k, U0=U0):\n    h = phi@ST.T+U0-phi[:, k:k+1]*ST[:, k]; o","def branches(phi, k, U0=U0, ST=ST):\n    h = phi@ST.T+U0-phi[:, k:k+1]*ST[:, k]; o")
tail = r'''
# --- the kernels of Section 4 ---
def eta0_un(r): return np.where(r < .25, np.exp(-1/np.maximum(1-(4*r)**2, 1e-9)), 0)
t = (np.arange(4000)+.5)/16000; eZ = (4*np.pi*t*t*eta0_un(t)).sum()/16000; e_inv = (4*np.pi*t*eta0_un(t)).sum()/16000/eZ
qa = (np.arange(13)-6)/24.; QP = np.stack(np.meshgrid(qa, qa, qa, indexing='ij'), -1).reshape(-1, 3)
qw = eta0_un(np.sqrt((QP**2).sum(1))); QP = QP[qw > 0]; qw = qw[qw > 0]/qw.sum()
def fs(t): return np.where(t > 0, np.exp(-1/np.maximum(t, 1e-9)), 0)
def Gr(r): t = (3/8-r)*16; return fs(t)/(fs(t)+fs(1-t))
def kernel(l):
    """g = g_1 * eta_0 on lattice points, by quadrature"""
    R = int(l/2)+1; ax = np.arange(-R, R+1); X = np.stack(np.meshgrid(ax, ax, ax, indexing='ij'), -1).reshape(-1, 3)
    return X, l**-1.5*sum(w*Gr(np.sqrt(((X-p)**2).sum(1))/l) for w, p in zip(qw, QP))
def on_torus(X, g, B):
    G = np.zeros((B,)*3); np.add.at(G, tuple((X % B).T), g); return np.fft.rfftn(G)
def conv(f, FG): return np.fft.irfftn(np.fft.rfftn(f)*FG, s=f.shape, axes=(0, 1, 2))
# CLAIM 3 (Lemma 4): number of isolated flips <= C sum (g*nu)^2 with the kernel g of Section 4, C = l^3/#{|y| <= l/4}
worst = 0; ncase = 0; B = 32; shape = True
for l in (4, 8, 12):
    X, g = kernel(l); r = np.sqrt((X**2).sum(1)); shape &= np.allclose(g[r <= l/4], l**-1.5) and np.all(g[r >= l/2] == 0) and g.min() >= 0
    c0 = (r <= l/4).sum()/l**3; FG = on_torus(X, g, B)
    for t in range(200):
        m = int(rng.integers(1, 12)); pts = np.unique(rng.integers(0, B if t % 2 else 12, (2*m, 3)), axis=0); sgn = rng.permutation(np.resize([1, -1], len(pts)))
        nu = np.zeros((B,)*3); nu[tuple(pts.T)] = sgn
        d = np.abs(pts[:, None]-pts[None]); d = np.minimum(d, B-d); near = (d**2).sum(-1) < l*l
        iso = (~(near & (sgn[:, None] != sgn[None])).any(1)).sum()
        y = (conv(nu, FG)**2).sum(); ncase += iso > 0; worst = max(worst, iso*c0/y if y > 1e-9 else 9*(iso > 0))
res[3] = (shape and worst <= 1+1e-9 and ncase > 50, f"Lemma 4 with the kernel g, {ncase} cases, largest ratio to the bound {worst:.3f}")
# CLAIM 4 (Lemmas 5 and 6): smoothed potential against the LOCAL supremum of the disorder, and the smoothed charge
zs = np.array(list(itertools.product(np.linspace(0, .5, 6), repeat=3))); la = np.array(list(itertools.product(range(-2, 4), repeat=3))); kap = 9
for z in zs:
    d = np.sqrt(((la[:, None]+QP[None]-z)**2).sum(-1)); kap = min(kap, (2*np.pi*qw*np.where(d < 1, (1/np.maximum(d, .02)-1)/4/np.pi, 0)).sum())
cc = kap/2
class Torus:
    def __init__(s, L):
        s.L = L; s.Q = np.array(list(itertools.product(range(L), repeat=3))); v0 = np.zeros(L**3); v0[1:] = ewald(s.Q[1:], L)
        s.v = v0; s.F = np.fft.rfftn(v0.reshape((L,)*3)); s.sh = [(.5, .5, .5), (.5, 0, 0), (.5, .5, 0)]
        s.FF = [np.fft.rfftn(ewald(s.Q+np.array(h), L).reshape((L,)*3)) for h in s.sh]
        s.self0 = e_inv-2.8372974795/L; ax = np.minimum(np.arange(L), L-np.arange(L)); s.ax = ax
    def u(s, n): return conv((n-.5).reshape((s.L,)*3), s.F).ravel()
    def row(s, a): return s.v[((s.Q-s.Q[a]) % s.L)@np.array([s.L**2, s.L, 1])]
    def stable(s, phi):
        n = np.zeros(len(phi), int); n[np.argsort(phi)[:len(phi)//2]] = 1; e = phi+s.u(n)
        VV = s.v[((s.Q[:, None]-s.Q[None]) % s.L)@np.array([s.L**2, s.L, 1])]
        for it in range(20000):
            o = np.where(n == 1)[0]; z = np.where(n == 0)[0]; o = o[np.argsort(-e[o])]; z = z[np.argsort(e[z])]; o1, z1 = o[:150], z[:150]
            w = e[z1][None]-e[o1][:, None]-VV[np.ix_(o1, z1)]
            if w.min() > -1e-10: o1, z1 = o, z; w = e[z1][None]-e[o1][:, None]-VV[np.ix_(o1, z1)]
            j = w.argmin()
            if w.flat[j] > -1e-10: return n, True
            a, b = o1[j//len(z1)], z1[j % len(z1)]; n[a], n[b] = 0, 1; e += VV[:, b]-VV[:, a]
        return n, False
    def smooth(s, phi, n):
        """sup |U~ - mu|, and the excess over the local supremum, at sites and at three kinds of half-integer points"""
        q = (n-.5).reshape((s.L,)*3); u = s.u(n); e = phi+u; mu = (e[n == 1].max()+e[n == 0].min())/2; top = ex = 0
        for h, Ut in [((0, 0, 0), u+q.ravel()*s.self0)]+[(h, conv(q, F).ravel()) for h, F in zip(s.sh, s.FF)]:
            loc = np.full(len(phi), 0.); L = s.L; f = np.abs(phi)
            for k in range(len(phi)):
                d = np.abs(s.Q+np.array(h)-s.Q[k]); d = np.minimum(d, L-d); loc = np.maximum(loc, f[k]-cc*(d*d).sum(1))
            A = np.abs(Ut-mu); top = max(top, A.max()); ex = max(ex, (A-loc).max())
        return top, ex
rr = (np.arange(40000)+.5)/80000; hh = rr[1]-rr[0]; dG = np.gradient(Gr(rr), hh)
KG = np.abs(np.gradient(rr**2*dG, hh)).sum()*hh   # (1/4pi) int |Laplace G|
ex = []; stab = 0; r6 = 0; T8 = Torus(8); T12 = Torus(12); lm = {l: [] for l in (4, 8, 12)}; lr = {l: [] for l in (4, 8, 12)}
for t in range(8):
    T = T12 if t < 3 else T8; n3 = T.L**3; phi = [rng.normal(0, 1, n3), rng.normal(0, 3, n3), rc((n3, 1))[:, 0]][t % 3]
    n, ok = T.stable(phi); stab += ok; top, x = T.smooth(phi, n); ex.append(x)
    if T is T12:
        rnd = np.zeros(n3); rnd[rng.permutation(n3)[:n3//2]] = 1
        for l in lm:
            FG = on_torus(*kernel(l), 12); y = conv((n-.5).reshape((12,)*3), FG); r6 = max(r6, np.abs(y).max()*math.sqrt(l)/(KG*top))
            lm[l].append(l*(y**2).mean()); lr[l].append(l*(conv((rnd-.5).reshape((12,)*3), FG)**2).mean())
slab = T8.smooth(rng.uniform(-1, 1, 512), (T8.Q[:, 0] < 4).astype(int))[1]
a, b = ([float(np.mean(z[l])) for l in z] for z in (lm, lr))
res[4] = (stab == 8 and max(ex) < 3 and slab > 3 and r6 <= 1 and max(a) < .5*max(b),
  f"Lemma 5, {stab} hop-stable states, c={cc:.3f}, excess over the local supremum <= {max(ex):.2f}, slab state {slab:.2f} (control). "
  f"Lemma 6, largest ratio {r6:.4f}, l*mean (g*q)^2 for l=4,8,12: " + ' '.join(f'{x:.3f}' for x in a) + ', random states ' + ' '.join(f'{x:.3f}' for x in b) + ' (control)')
# CLAIM 5: Lemma 1, the assembled bound with explicit constants on an open chain, density comparison, exponent
from fractions import Fraction as Fr
bad = 0; r1 = rc5 = 0
for (draw, rho, score), I in zip(laws.values(), (1/sg**2, (np.pi/W)**2)):
    x = rng.uniform(-5, 5, 200000); d = rng.uniform(0, 1, 200000); bad += (rho(x-d) > 2*rho(x)+I*d/2+1e-12).sum()
    M1 = 100000; phi = draw((M1, N)); n = ST[(phi@ST.T+U0).argmin(1)]; e = phi+(n-.5)@V
    te = e[:, 0]-(np.where(n == 1, e, -9e9).max(1)+np.where(n == 0, e, 9e9).min(1))/2
    s1, s0, T = branches(phi, 0); p2 = phi.copy(); p2[:, 0] = T; n1 = ST[s1]; e = p2+(n1-.5)@V
    b = e[:, 0]-(np.where(n1 == 1, e, -9e9).max(1)+np.where(n1 == 0, e, 9e9).min(1))/2; bad += (b > mL/2+1e-9).sum()
    for ep in (.02, .05, .15):
        dl = 2*ep+mL; lhs = ((np.abs(te) <= ep) & (n[:, 0] == 1)).mean(); r1 = max(r1, lhs/(2*dl*(rho(T)*(b >= -ep)).mean()+I*dl**2/2))
    # chain of 10 sites, 1/r, spacing 1: here l = 3, g = 1 on |x| <= 1, C = 1/3, V > 2 eps for |x| < 3 when eps < 1/4, and m = 0
    m = 10; SC = np.array([[i in c for i in range(m)] for c in itertools.combinations(range(m), 5)]).astype(int)
    dd = np.abs(np.subtract.outer(np.arange(m), np.arange(m))); VC = np.where(dd > 0, 1/np.maximum(dd, 1), 0); UC = .5*np.einsum('si,ij,sj->s', SC-.5, VC, SC-.5)
    phi = draw((M1, m)); n = SC[(phi@SC.T+UC).argmin(1)]; e = phi+(n-.5)@VC
    te = e-((np.where(n == 1, e, -9e9).max(1)+np.where(n == 0, e, 9e9).min(1))/2)[:, None]
    pad = np.pad(n-.5, ((0, 0), (2, 2))); gq = pad[:, :-2]+pad[:, 1:-1]+pad[:, 2:]; iso = math.sqrt(m*I*3)*math.sqrt((gq**2).sum(1).mean())/3
    pairs = ((dd > 0) & (dd < 3)).sum(); sup = rho(np.zeros(1))[0]
    for ep in (.02, .05, .15, .24):
        lhs = ((np.abs(te) <= ep) & (n == 1)).sum(1).mean(); rhs = 2*(2*ep)*(sup**2*pairs*2*ep+iso)+m*I*(2*ep)**2/2; rc5 = max(rc5, lhs/rhs)
al = lambda p: 1+min(1-3*p, p/2); best = max((al(Fr(i, 700)), Fr(i, 700)) for i in range(1, 233))
res[5] = (bad == 0 and 0 < r1 <= 1 and 0 < rc5 <= 1 and best == (Fr(8, 7), Fr(2, 7)),
  f"Lemma 1 largest ratio {r1:.3f}, assembled bound on a 10-site chain largest ratio {rc5:.3f}, pointwise violations {bad}, exponent {best[0]} at l = eps^-({best[1]})")
for c in res: print(f"CLAIM {c}: {'PASS' if res[c][0] else 'FAIL'} {res[c][1]}")
sys.exit(0 if all(x[0] for x in res.values()) else 1)
'''
open(p,'w').write(head+tail.lstrip('\n'))
E
cd out; time OMP_NUM_THREADS=4 timeout 300 python3 -I verify.py > ../runs/check_new.txt 2>../runs/verify.err; echo rc $?; cat ../runs/check_new.txt; tail -5 ../runs/verify.err; date -u

description:
Extend the checker to cover the gaps the reviewer listed, then run it

timeout:
320000
````

### TOOL RESULT  2026-12-23T23:59:14

````
real	0m22.048s
user	0m54.798s
sys	0m1.385s
rc 1
CLAIM 1: PASS response identity z=2.6, wall measure z=2.7, wrong sign z=1409 (control)
CLAIM 2: PASS two-site resampling, 194 non-empty cases, largest length/bound 0.389
CLAIM 3: PASS Lemma 4 with the kernel g, 425 cases, largest ratio to the bound 0.845
CLAIM 4: FAIL Lemma 5, 8 hop-stable states, c=0.312, excess over the local supremum <= 3.85, slab state 14.59 (control). Lemma 6, largest ratio 0.0233, l*mean (g*q)^2 for l=4,8,12: 0.052 0.065 0.051, random states 0.127 0.308 0.371 (control)
CLAIM 5: PASS Lemma 1 largest ratio 0.184, assembled bound on a 10-site chain largest ratio 0.051, pointwise violations 0, exponent 8/7 at l = eps^-(2/7)
Wed Dec 23 23:59:14 UTC 2026
````

### TOOL CALL Bash  2026-12-23T23:59:40

````
command:
cd /WORK/PC-9005756/out
python3 -I - <<'E'
import json
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('verify.py',[
("ex = max(ex, (A-loc).max())","ex = max(ex, (A-loc).max()-(e_inv/2 if h == (0, 0, 0) else 0))  # at a site: minus the self term of Lemma 5(a)"),
("excess over the local supremum <= {max(ex):.2f}, slab","excess over the local supremum (after the site self term {e_inv/2:.2f}) <= {max(ex):.2f}, slab")])
sub('proof.md',[
("# A power-law Coulomb gap for disorder with finite Fisher information","# A power-law Coulomb gap for a variant of the model: disorder with finite Fisher information"),
("The class contains every centred Gaussian, and the uniform density on $[-W,W]$ with its two edges smoothed over any fixed width, for every $W>0$.",
"The class contains every centred Gaussian. It also contains the uniform density on $[-W,W]$ with its edges smoothed so that $I$ is finite, for example by $\\cos^2$ ramps of any fixed width $\\eta$, for every $W>0$.\nContinuity at the edge is not enough. A linear ramp has $\\rho'^2/\\rho$ proportional to $1/x$ at distance $x$ from the end of the support, so $I=\\infty$ and the theorem does not apply."),
("The exponent $8/7$ is above the exponent 1 of the resampling bound and below the predicted 3.",
"The exponent $8/7$ is above the exponent 1 of the resampling bound $N_L\\le8\\varepsilon\\sup\\rho$ (written out in the problem proposal, issue #5756) and below the predicted 3.\nThe theorem is qualitative: $C(I,A)$ and the constants $c,C$ in the lemmas below are not computed."),
("$V(r)\\ge 1/|r|-C/L$ for $|r|\\le L/4$.",
"By scaling, $V_L(r)=V_1(r/L)/L$, where $V_1$ is the potential of the unit torus. $V_1(x)-1/|x|$ extends to a smooth function on $|x|\\le1/2$, so it is bounded there. Hence $|V(r)-1/|r||\\le C/L$ for $0<|r|\\le L/2$. The same scaling gives $m=O(1/L)$."),
("So $\\nu_a=+1$ exactly for $t_1<\\varphi_a<t_0$, and there both states are constant.",
"So $\\nu_a=+1$ exactly for $t_1<\\varphi_a<t_0$, and there both states are constant. If $t_1\\ge t_0$ this interval is empty and there is nothing to prove."),
("Let $\\eta_0$ be a smooth radial probability density supported in the ball of radius $1/4$,",
"Let $\\eta_0$ be a smooth radial probability density, positive on the open ball of radius $1/4$ and zero outside it,"),
("But some lattice point is within $\\sqrt3/2<1$ of $z^*$, so $\\int","But some lattice point $a$ is within $\\sqrt3/2<1$ of $z^*$. Near $a$ both $\\eta_0(\\cdot-a)$ and $\\Gamma$ are positive, and $\\Gamma\\ge0$ on the whole ball. So $\\int"),
("Smoothing the edges over a width $\\eta$ gives the theorem with a constant that grows at least like $\\eta^{-1/2}$, and this constant prevents a limit $\\eta\\to0$.",
"For $\\cos^2$ ramps of width $\\eta$, $I$ is of order $1/(\\eta W)$. The constant of this proof contains a factor $\\sqrt I$, so it diverges as $\\eta\\to0$ and the uniform law is not reached as a limit."),
("- **The exponent 3, and","- **The milestones of the problem.** They are stated for the uniform law, so none of them is reached. The theorem is only an analogue of the first one, for other laws.\n- **The exponent 3, and"),
])
sub('README.md',[
("# A proved power-law Coulomb gap in 3D for smooth disorder (partial result)","# Variant model, smooth disorder: a proved power-law Coulomb gap in 3D (partial result)"),
("Examples are every centred Gaussian, or the uniform law with edges smoothed over any fixed width.","Examples are every centred Gaussian, or the uniform law with edges smoothed so that the Fisher information is finite, for example by a cos^2 ramp of any fixed width. A linear ramp is not smooth enough."),
("No smallness or largeness of the disorder is assumed.","No smallness or largeness of the disorder is assumed. The theorem is qualitative: the constant C depends on the two moments above and is not computed."),
("because its density jumps at the edges. The theorem","because its density jumps at the edges. So no milestone of the stated model is reached, including the first one (any exponent above 1). The theorem"),
("Closest earlier results: the linear bound 4 eps/W in the problem statement, and","Closest earlier results: the linear bound N_L <= 8 eps sup(rho) for a general density rho, written out in the problem proposal (issue #5756, where it reads 4 eps/W for the uniform law), and"),
("It tests each lemma on random instances. It is not a substitute for the proof. Checks 1 and 4 contain negative controls.",
"It tests each lemma on random instances. It is not a substitute for the proof. Checks 1 and 4 contain negative controls.\nCheck 3 uses the kernel of Section 4. Check 4 compares the smoothed potential with the local supremum of Lemma 5 and tests Lemma 6. Check 5 tests Lemma 1 and the assembled bound, with explicit constants, on a 10-site chain. The asymptotic exponent on large systems is not tested numerically.\n\nReview status: the proof was written in one short session. One separate review pass read every line and found no error. Lemma 5 and equation (2) carry the argument and deserve a further independent check."),
])
s=open('README.md').read().replace("depends on the two moments above","depends on the Fisher information and the fourth moment"); open('README.md','w').write(s)
d=json.load(open('summary.json'))
d["title"]="Variant model, smooth disorder: Coulomb gap N <= C eps^(8/7) proved (uniform disorder stays open)"
d["open_part"]="The question (quadratic law or not, for uniform disorder at large W) is not settled, and no milestone of the stated model is reached. The result proves the analogue of the first milestone, a power-law gap with exponent above 1, for a different class of disorder laws."
r=d["result"]; a="every uniform law with smoothed edges, at any disorder strength."; assert a in r
d["result"]=r.replace(a,"the uniform law with edges smoothed so that the Fisher information is finite (for example by a cos^2 ramp), at any disorder strength. The constant is not computed.")
d["checker_note"]="The theorem is proved in proof.md. The program tests each lemma on random instances (full enumeration on 8 and 10 sites, hop-stable states on up to 1728 sites), with negative controls in two checks. One separate review pass read the proof and found no error, and it recommends a further check of Lemma 5 and equation (2)."
n=d["notes"]; i=[k for k,x in enumerate(n) if x.startswith("Closest")][0]
n[i]="Closest earlier result: the linear bound 8 epsilon sup(rho) in the problem proposal (4 epsilon/W for the uniform law). New: an exponent above 1, for a different class of disorder laws"
n.append("Qualitative theorem: the constant C is not computed"); json.dump(d,open('summary.json','w'),indent=1); print(len(d["title"]), d["result"])
E
sed -i 's/^- https:\/\/arxiv.org\/abs\/1105.1712 .*/&\n- Problem proposal, public issue #5756, section on rigorous results: the resampling bound 8 eps sup(rho), which is 4 eps\/W for the uniform law./' sources.md
time OMP_NUM_THREADS=4 timeout 300 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo rc $?; cat check_output.txt; tail -3 ../runs/verify.err; date -u

description:
Apply the reviewer's text fixes, correct check 4, rerun the checker

timeout:
320000
````

### TOOL RESULT  2026-12-24T00:00:02

````
97 Consider the 3D lattice Coulomb glass of the problem with one change: the on-site energies have a density with finite Fisher information and finite fourth moment. Then the integrated density of states of the true ground state satisfies $\limsup_L N_L(\varepsilon) \le C \varepsilon^{8/7}$. This covers every centred Gaussian and the uniform law with edges smoothed so that the Fisher information is finite (for example by a cos^2 ramp), at any disorder strength. The constant is not computed. The uniform law of the problem is not covered, because its density jumps at the edges. The proof bounds how often a site can empty with no site filled within distance $l$, by a rate of order $l^{-1/2}$. It uses an integration by parts in the disorder and a maximum principle for the potential. The result does not decide between the quadratic law and exponential depletion.

real	0m22.210s
user	0m54.957s
sys	0m1.363s
rc 0
CLAIM 1: PASS response identity z=2.6, wall measure z=2.7, wrong sign z=1409 (control)
CLAIM 2: PASS two-site resampling, 194 non-empty cases, largest length/bound 0.389
CLAIM 3: PASS Lemma 4 with the kernel g, 425 cases, largest ratio to the bound 0.845
CLAIM 4: PASS Lemma 5, 8 hop-stable states, c=0.312, excess over the local supremum (after the site self term 4.23) <= 1.04, slab state 12.49 (control). Lemma 6, largest ratio 0.0233, l*mean (g*q)^2 for l=4,8,12: 0.052 0.065 0.051, random states 0.127 0.308 0.371 (control)
CLAIM 5: PASS Lemma 1 largest ratio 0.184, assembled bound on a 10-site chain largest ratio 0.051, pointwise violations 0, exponent 8/7 at l = eps^-(2/7)
Thu Dec 24 00:00:02 UTC 2026
````

### TOOL CALL Bash  2026-12-24T00:00:12

````
command:
cd /WORK/PC-9005756/out
cat >> log.md <<'E'
- 2026-12-23T23:57:41Z Revision after a separate review pass (no error found in the proof, seven minor points). Public issue search: still none.
- 2026-12-23T23:59:14Z Checker extended: the kernel of Section 4 in check 3, smoothed potential against the local supremum and Lemma 6 in check 4, Lemma 1 and the assembled bound on a 10-site chain in check 5. Check 4 failed at first (excess 3.85, threshold 3). The threshold had ignored the self term of Lemma 5(a) at lattice sites, which is 4.23. The threshold stays at 3 and the self term is now subtracted and printed.
- 2026-12-24T00:00:02Z All five checks pass. Text corrected: which smoothed edges are allowed, the general form of the earlier bound, constants not computed, the scaling bound for the potential, two small gaps in Lemmas 2 and 5, title names the variant model, no milestone of the stated model is reached.
E
echo '- 2026-12-24 00:01 UTC revision after review done: all 7 points handled, checker extended.' >> ../notes.md
(time OMP_NUM_THREADS=1 taskset -c 0 timeout 500 python3 -I verify.py > ../runs/one_core.txt; echo rc $?) 2>&1 | grep -E 'real|rc'; diff ../runs/one_core.txt check_output.txt && echo same
grep -n 'any fixed width\|4 eps/W\|4 epsilon/W\|author only' *.md summary.json | cut -c1-220; grep -n ';' *.md summary.json | head -5; grep -nE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]' *; grep -n '5756' sources.md; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'])"; ls; date -u

description:
Log the revision, confirm the single-core run, check the deliverables

timeout:
520000
````

### TOOL RESULT  2026-12-24T00:00:33

````
real	0m20.923s
rc 0
same
README.md:2:**Result.** Take the 3D lattice Coulomb glass of the problem, but draw the on-site energies from a density with finite Fisher information and finite fourth moment. Examples are every centred Gaussian, or the 
README.md:7:Closest earlier results: the linear bound N_L <= 8 eps sup(rho) for a general density rho, written out in the problem proposal (issue #5756, where it reads 4 eps/W for the uniform law), and the heuristic argu
proof.md:10:The class contains every centred Gaussian. It also contains the uniform density on $[-W,W]$ with its edges smoothed so that $I$ is finite, for example by $\cos^2$ ramps of any fixed width $\eta$, for every $W
sources.md:3:- Problem proposal, public issue #5756, section on rigorous results: the resampling bound 8 eps sup(rho), which is 4 eps/W for the uniform law.
summary.json:20:  "Closest earlier result: the linear bound 8 epsilon sup(rho) in the problem proposal (4 epsilon/W for the uniform law). New: an exponent above 1, for a different class of disorder laws",
3:- Problem proposal, public issue #5756, section on rigorous results: the resampling bound 8 eps sup(rho), which is 4 eps/W for the uniform law.
[setup value] partial result
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Thu Dec 24 00:00:33 UTC 2026
````

## ASSISTANT  2026-12-24T00:00:34

Done.
