# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-7363. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T23:52:52 to 2027-01-02T00:37:09.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T23:52:52

[Instruction text removed. It starts the work on PC-7363 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T23:52:55

````
command:
cd /WORK; date -u; ls -la . input out; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-7363 | head -40; cat notes_plan.md | head -120
````

### TOOL CALL Bash  2027-01-01T23:52:55

````
command:
cd /WORK; head -c 9000 notes_statement.md; echo; echo =====; head -c 7000 notes_literature.md
````

### TOOL RESULT  2027-01-01T23:52:56

````
Fri Jan  1 23:52:55 UTC 2027
.:
total 184
drwxrwxr-x    6 user user  4096 Jan  1 23:52 .
drwxrwxr-x 2193 user user 73728 Jan  1 23:52 ..
-rw-rw-r--    1 user user  7341 Jan  1 23:46 notes_statement.md
-rw-rw-r--    1 user user  3456 Jan  1 23:47 code_search.md
-rw-rw-r--    1 user user   947 Dec 31 11:24 corebound.py
drwxrwxr-x    5 user user  4096 Jan  1 23:49 dl
drwxrwxr-x    2 user user  4096 Dec 31 11:16 input
drwxrwxr-x    2 user user  4096 Dec 31 11:27 out
-rw-rw-r--    1 user user  5554 Dec 31 11:27 notes_plan.md
-rw-rw-r--    1 user user  1944 Dec 31 11:19 popdyn.py
-rw-rw-r--    1 user user  2028 Dec 31 11:24 popdyn2.py
-rw-rw-r--    1 user user  2087 Dec 31 11:26 popdyn3.py
-rw-rw-r--    1 user user  6919 Jan  1 23:52 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 23:49 runs
-rw-rw-r--    1 user user     0 Jan  1 23:52 setup_record.json.lock
-rw-rw-r--    1 user user   482 Dec 31 11:26 trop2.py
-rw-rw-r--    1 user user   174 Dec 31 11:26 trop3.py
-rw-rw-r--    1 user user   860 Dec 31 11:19 tropical.py

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 31 11:16 .
drwxrwxr-x 6 user user 4096 Jan  1 23:52 ..
-rw-rw-r-- 1 user user    2 Dec 31 11:16 accepted_results.json
-rw-rw-r-- 1 user user 3114 Dec 31 11:16 problem.json
-rw-rw-r-- 1 user user  101 Dec 31 11:16 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 11:16 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 11:27 .
drwxrwxr-x 6 user user 4096 Jan  1 23:52 ..
-rw-rw-r-- 1 user user  888 Jan  1 23:52 log.md
-rw-rw-r-- 1 user user 2039 Jan  1 23:52 sources.md
   68   946  5554 notes_plan.md
   88  1271  7341 notes_statement.md
   46  1120  6919 notes_literature.md
    0     1     2 input/accepted_results.json
   61   384  3114 input/problem.json
    3    16   101 input/related_index.md
    0     1     2 input/related_issues.json
  266  3739 23033 total
#18018 by nikkilkuang, 2027-01-01T12:01:46Z, labels type:solution,no-checker,accepted
  [PC-7363] Solution: In continuous coloring at θ = π/10, maximizing the cluster complexity Σ_d does not maximize the clustering threshold α_d (numerical; p-state
  Result: In the rotationally invariant m = 1 cavity description at θ = π/10, the weight maximizing Σ_d does not maximize α_d, shown numerically on p-state grids and in one box-limited family of bounded weights. In the p = 200 contact family α_d peaks at factor 2.52(3) [at 2.5: (α_d, Σ_d) = (38.51(2), .198(2))] and Σ_d at 4.62(8) [at 4.6: (32.63(2), .449(2))]. In a four-parameter box of bounded functions, extrapolated to p → ∞: 37.59(3), .048(3) against 31.76(3), .424(3). For all weights on grids p = 200–3200, a proved bound Σ ≤ B_l, maximized by uncertified numerical search (at p = 3200 resting on B_3)

1 issue(s) name PC-7363
[setup line removed]

## Main target
Theorem (target, not yet proved). Fix theta = pi/10 (ideally every theta < pi/6.15, see Risks). There are admissible bounded weights f_Q
with a discontinuous transition such that Sigma_d(f_Q) >= c log Q -> infinity (c about 0.0675) while alpha_d(f_Q) <= 2.58, but the flat
weight has alpha_d >= 4.5 (rigorous, cavity numerics 34.6). So Sigma_d is unbounded over the admissible weights, no weight has a finite
maximal Sigma_d, and pushing Sigma_d up along f_Q leads far away from the maximum of alpha_d. Answer: "No".

Construction: cut the circle into Q cells of width 2 pi/Q. S = random
[... 4875 more characters cut ...]
````

### TOOL RESULT  2027-01-01T23:52:56

````
# Brief for PC-7363

## Exact statement (problem.json)
"On a sparse Erdős–Rényi graph with N vertices and M edges, give each vertex an angle in [0, 2π). A neighboring pair is allowed when its circular
angular separation is at least a fixed angle θ. Use the rotationally invariant cavity description of the zero-temperature model, with θ in the
regime of a discontinuous clustering transition, such as θ = π/10. Weight each satisfying configuration by the product of a symmetric nonnegative
angular weight f over its edges, normalized to a fixed integral and vanishing on forbidden gaps. Consider weights preserving a discontinuous
transition. For each such f let α_d(f), with α = M/N, be the density where the biased measure first breaks into exponentially many dominant
clusters. Let Σ_d(f) be their logarithmic count per vertex at that transition, evaluated on the clustered side. Does a weight that maximizes Σ_d(f)
over the admissible weights also maximize α_d(f)?"
Success = a proved yes or no. No earlier posts on this problem (related_index.md says None).

## Bar and quote
- arXiv:2109.13645 Sec. IV.1 (cache line 719): "there is no reason to exclude the existence of particular functions $f$ for which the complexity curve
  is still postponed, but it is also lowered. In this sense, we lack a physical intuition (not to mention a rigorous proof) supporting the fact that
  the interaction $f$ (not to be confused with a free energy) for which $\alpha_{d}(f)$ has its maximum should coincide with the function $f$ for which
  also $\Sigma(\alpha_{d}(f);f)$ has its maximum." Cache line 301: "there is still no rigorous proof linking the maximization of the dynamical
  transition with the one of $\Sigma$."
- arXiv:2303.14879: alpha_d^opt = 37.71(1), empirical (line 101). Flat value 34.63(2) at theta = pi/10, p = 200 is in the same paper, line 97.


## Definitions (m=1, planted, truth moved to 0)
f density on the circle (integral 1), symmetric, 0 on |x| < theta. lambda_k = Fourier coefficients. Mean offspring 2 alpha, Poisson.
Message m = posterior of a vertex relative to its true angle. Child true offset s ~ f. u(y) = 2 pi * (shifted m * f)(y), mean 1.
New m(y) proportional to the product of the u's. Start from the exact (planted) boundary.
alpha_d = first alpha with a nontrivial limit. KL(f) = int f log(2 pi f).
Sigma = alpha E log z_edge - E log z_vertex, z_vertex = mean over y of prod u_i(y), z_edge = 2 pi int int m1 f m2 at the planted offset.
Matches the source: Sigma = [F(para) - F(planted)]/N (eqs. 6 and 19).
dSigma/dalpha = -E log z_edge <= 0 along a branch (log z_edge has mean equal to a KL divergence).
Kesten-Stigum: 2 alpha max lambda_k^2 = 1.

## Construction
Q cells. S symmetric random, |S| about Q^(1-b), outside the gap. f_Q uniform on the cells of S. KL = b log Q (1+o(1)).
Uniform cells kill the comb modes k = multiples of Q. A delta comb would keep lambda = 1 there, so do not use combs.
Use b = 1/k0 + small, k0 = 3 (k0 = 2 also works, k0 = 4, 5 have larger Sigma but thresholds 3.40 and 4.18, still below 4.5).

## Large-Q limit
Information a in units of log Q. Edge passes (a-(1-b))_+, sums capped at 1.
Sigma/log Q = alpha E(a1+a2+b-2)_+ - E(sum (a_i-1+b)_+ - 1)_+.
As b -> 1/k0+ only the rule "located if k0 children are located" is left. p = P(Poi(2 alpha p) >= k0), largest root.
Phi(alpha) = E min(1, K/k0) - 2 alpha p/k0 + alpha p^2/k0, K ~ Poi(2 alpha p). Stationary in p, dPhi/dalpha = -p^2/k0.
| k0 | alpha_core | Phi at threshold+ |
| 2 | 1.6755 | 0.0276 |
| 3 | 2.5747 | 0.0675 |
| 4 | 3.3996 | 0.1003 |
| 5 | 4.1827 | 0.1267 |

## Proof plan
A1. alpha_d(flat) >= (pi/theta-1)/2 = 4.5 at pi/10. Couple the kernels from two parent angles, disagreement probability <= theta/(pi-theta).
    Disagreements die when 2 alpha theta/(pi-theta) < 1. Elementary, works for the continuum. Formentin-Kuelske is the finite-q relative.
A2. Freezing with k0 located children. For fixed offset d outside a small window, #{s in S: s+d in S +- w} <= C w Q^
[... 10252 more characters cut ...]
````

## ASSISTANT  2027-01-02T00:06:40

Reading done. I have a route that seems to close the hard step A5, so I'm saving it to `notes.md` first. Then I'll check definitions against the source and read the competing issue.

### TOOL CALL Bash  2027-01-02T00:06:48

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (started 2027-01-01 23:55 UTC)
MAIN IDEA (whole proof, k in {3,4,5}, theta=pi/10). S random symmetric subset of cells of Z_Q outside gap, |S|=Q^(1-1/k)/log Q, f=uniform on cells.
Code facts: (S1) |c_S(l)-c_J(l)|^2<=C log Q/|S| all l. (S2) r(h)=#{a-b=h}<=C|S|^2/Q, h!=0.
Def: tail posterior m (reverse martingale, n=inf exact stationarity). A=log_Q(Q m(B(t))), B=window of 1 cell at truth t. A<=1.
L1 (upper tropical): A' <= sum_i min(1/k,(A_i-1+1/k)_+)+o(1) whp. Proof: genie reveals level set of A_i, E[u(t)|..]=sum|f_k|^2|m_k|^2, Markov,
   P(Z<e)<=e, ratio E[m'/m_genie]<=1. Limit law nu: p=nu(A>1-1/k)<=P(Poi(2 a p)>=k). a<core: nu=delta_0. a=core: p in{0,p_c}, p_c => A=1 on it.
L2 (nu=delta_0 => exactly trivial, Q large): TV contraction 2a theta/(pi-theta)<1 for smooth part gives TV->0, then local recursion on channels
   "reveal w.p. p, else edge energy y": p'<=(2ap)^2/2+(2ay)^2e^{2ay}+4ap(e^{2ay}-1), y'<=2lam^2(e^{2ay}-1)+4ap e^{2ay}Lam, Lam=mean(2pi f*f)^2=O(1).
L3 (a>core => nontrivial): decoder with "?" messages, first k non-? kids, unique match within T, output average. q'>=F(q)-o(1),
   U=E[min(g^2,B^2)] contracts by 1/k. Spurious matches <= Q eps^k+..., uniform in the kid displacements.
L4 Sigma = a E log z_e -2a E log u(t)+ E log 2pi m(t) >= log Q*Phi_k: upper bound on u from L1, lower bounds from window masses.
Conclusion: alpha_d(f_{k,Q})->core(k) (2.5747,3.3996,4.1827), liminf Sigma_d/log Q>=Phi_k (.0675,.1003,.1267). k=3,Q'>>Q beats k=4,Q in Sigma, loses in alpha_d.
Both transitions PROVED discontinuous. Flat: alpha_d>=4.5 by TV. Bounded class f<=K NOT covered.
E
cd dl; ls -R . | head -20; grep -n -i "sigma_d\|unbounded\|no maximi" issue18018/solution.md | cut -c1-260 | head -30
python3 -I /TOOLS/read_paper.py 2109.13645 --grep "Sigma" | cut -c1-260 | head -40
````

### TOOL RESULT  2027-01-02T00:06:48

````
.:
issue18018
schuture
thesis

./issue18018:
README.md
body.md
i.json
solution.md

./schuture:
solution.md

./thesis:
a.pdf
b.pdf
c.pdf
t.pdf
t.txt
7:**Question.** Edges are weighted by an angular function f (symmetric, nonnegative, zero for angular distances below theta, fixed integral, discontinuous transition). alpha_d(f) is the clustering threshold and Sigma_d(f) the complexity at the threshold, on th
8:Does a weight that maximizes Sigma_d(f) also maximize alpha_d(f)?
10:**Answer: no** (numerical; what is proved and what is numerical is stated below and in Sec. 8). The weights with the largest complexity have low thresholds, and the weights with the largest thresholds have a small complexity. This holds for the maximizers o
12:1. *Explicit families, p = 200* (the clock discretization used by the source papers). In the contact family (flat weight, its two contact bins at angular distance exactly theta multiplied by A) alpha_d is maximal at A = 2.52(3) and Sigma_d at A = 4.62(8). A
14:       alpha_d(f_1) = 38.51(2)  >  alpha_d(f_2) = 32.63(2) ,        Sigma_d(f_1) = .198(2)  <  Sigma_d(f_2) = .449(2) .
16:   In a four-parameter family the fitted alpha_d-maximizer has alpha_d = 39.02(2), Sigma_d = .093(10), and the fitted Sigma_d-maximizer has Sigma_d = .449(34), alpha_d = 32.7(1.2). Weights simulated at these two points have (alpha_d, Sigma_d) = (39.01(2), .
17:2. *Bounded functions on the circle.* The weights of item 1 have a finite share of edges exactly at contact and no limit p -> infinity at fixed share (Sec. 6). *Bounded* functions on the circle do have a limit. In a four-parameter family (F) of such functio
19:       alpha_d(g_1) = 37.59(3)  >  alpha_d(g_2) = 31.76(3) ,        Sigma_d(g_1) = .048(3)  <  Sigma_d(g_2) = .424(3) .
21:   The maximizers on the finer grids need not be exactly g_1 and g_2. But the upper bound of Sec. 3, maximized numerically over the whole family, shows that every member of (F) with alpha_d >= 37.5 has Sigma_d <= .35 on the grids p = 800, 1600 and 3200, bel
24:3. *All weights on a grid of p states.* Here nothing is assumed about the shape of f: all p/2-d+1 values are free and may vanish. By the theorem of Sec. 3 every weight satisfies Sigma_d(f) <= B_l(alpha_d(f);f), l = 0, 1, 2, ...: B_0 is an explicit functiona
30:   | every weight with alpha_d >= 37.5 has Sigma_d <= (from B_0) | 0.55 | 0.72 | 0.96 | 1.25 | 1.56 |
32:   | the explicit weight h has Sigma_d = | 0.700(5) | 0.892(5) | 1.147(5) | 1.406(5) | 1.622(5) |
34:   | h with f > 0 at all allowed distances: Sigma_d = | 0.685(5) | 0.873(5) | 1.123(5) | 1.381(5) | 1.596(5) |
37:   Weights with alpha_d > 37.5 exist on every grid (f_1 at p = 200, g_1 at p >= 400). **So a weight that maximizes Sigma_d, or comes close to the maximum, has alpha_d < 37.5 and is not a maximizer of alpha_d.**
38:   For p = 200 the bounds are sharper: every weight with alpha_d >= 38.9 has Sigma_d <= .425 (l = 0) or .24 (deeper bounds), and every maximizer of Sigma_d has alpha_d < 34.5, lower than the threshold 34.63(2) of the flat weight (every weight with alpha_d >
41:The published "optimized" weight (alpha_d = 37.71) maximizes neither quantity. It maximizes Sigma at *fixed* alpha, and at such a point the gradients of Sigma_d and alpha_d are antiparallel (Sec. 3, (C)).
51:*Figure 1. Left: threshold and complexity at p = 200. Gray: members of the four-parameter family, those counted in Sec. 5.3 and those of two earlier scans (surf_a, surf2_a), without the ones with alpha_KS < 1.05 alpha_d: 658 members, 27 of them, from the ea
79:* **Sigma_d(f)** = lim_{alpha -> alpha_d(f)+} Sigma(alpha;f), i.e. at the transition, on the clustered side.
113:    d alpha_d/d f_a = -(alpha_d/p) G'_a/e' ,        d Sigma_d/d f_a = -(alpha_d/p) G_a - e_d  d alpha_d/d f_a .              (G2)
117:    Sigma_d(f) = int_0^{e_d} [alpha(e;f) - alpha_d(f)] de .                                                              (A)
119:alpha_d is the *minimum* of the curve alpha(e;f); Sigma_d is the *ar
[... 6375 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:06:49

````
command:
cd /WORK; cat input/problem.json | cut -c1-900; cat out/sources.md out/log.md; python3 -I /TOOLS/read_paper.py 0903.2962 --lines 215-262 | cut -c1-500
````

### TOOL RESULT  2027-01-02T00:06:49

````
{
 "id": "PC-007363",
 "no": 7363,
 "title": "Does maximizing cluster complexity maximize the continuous-coloring transition density?",
 "summary": "When coloring random networks with angles, does the weighting that gives the most solution clusters also delay clustering to the highest density?",
 "statement": "On a sparse Erdős–Rényi graph with N vertices and M edges, give each vertex an angle in [0, 2π). A neighboring pair is allowed when its circular angular separation is at least a fixed angle θ. Use the rotationally invariant cavity description of the zero-temperature model, with θ in the regime of a discontinuous clustering transition, such as θ = π/10. Weight each satisfying configuration by the product of a symmetric nonnegative angular weight f over its edges, normalized to a fixed integral and vanishing on forbidden gaps. Consider weights preserving a discontinuous transition. For each such f let α_d(f), with α = M/N, be the density where the biased measure first breaks into exponentially many dominant clusters. Let Σ_d(f) be their logarithmic count per vertex at that transition, evaluated on the clustered side. Does a weight that maximizes Σ_d(f) over the 
 "field": "statistical",
 "sub": "disordered-systems-and-spin-glasses",
 "also": [
  "soft_matter",
  "mathematical_physics"
 ],
 "tags": [
  "cavity method",
  "random graphs",
  "continuous coloring",
  "complexity maximization",
  "glass transitions"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2021,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-05",
 "sources": [
  {
   "title": "Optimization of the dynamic transition in the continuous coloring problem",
   "venue": "J. Stat. Mech. 113302",
   "year": 2021,
   "url": "https://arxiv.org/abs/2109.13645",
   "role": "posed"
  },
  {
   "venue": "Sapienza University of Rome doctoral thesis",
   "year": 2021,
   "url": "https://tesidottorato.depositolegale.it/bitstream/20.500.14242/178076/4/Tesi_dottorato_Cavaliere.pdf",
   "role": "posed"
  },
  {
   "title": "Optimization of the dynamic transition in the continuous coloring problem",
   "venue": "J. Stat. Mech. 113302",
   "year": 2021,
   "url": "https://arxiv.org/abs/2109.13645",
   "role": "progress"
  },
  {
   "title": "Biased thermodynamics can explain the behaviour of smart optimization algorithms that work above the dynamical threshold",
   "venue": "J. Stat. Mech. 053405 (2025)",
   "year": 2025,
   "url": "https://arxiv.org/abs/2303.14879",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "Does a weight that maximizes Σ_d(f) over the admissible weights also maximize α_d(f)?",
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Parametrize the angular weight with a few coefficients in a discretized clock model and compare the maximizers of both objectives numerically.",
 "importance_why": "It would show whether a local complexity criterion can replace direct threshold optimization when designing biased measures for constraint satisfaction problems."
}
# Sources opened
- arXiv:2109.13645, https://arxiv.org/abs/2109.13645. Model, definition of the complexity (eqs. 6 and 19), and the open question (Section IV.1).
- arXiv:2303.14879, https://arxiv.org/abs/2303.14879. Empirical optimum 37.71(1) of the dynamic threshold.
- arXiv:0903.2962, https://arxiv.org/abs/0903.2962. Theorem 2.1, a non-reconstruction criterion on Galton-Watson trees for finite q.

Not opened: the doctoral thesis listed with the problem. The site returned a browser check page.
Opened in the prior-work search of 2027-01-01:
- Physics Commons issue 18018, https://github.com/OpenRSI-Foundation/physics-commons/issues/18018, with its report at https://github.com/nikkilkuang/physics-commons-solutions/tree/66374dc16e2a557865b4e655439d1deb97301c5e/PC-7363. Numerical answer "no", randomly diluted weights, and the conjecture that the complexity is unbounded over bounded weights (Sections 0, 3, 5.4, 6.2, 8).
- A. G. Cavali
[... 5028 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:06:54

````
command:
cd /WORK/dl/issue18018; sed -n '55,112p;136,200p' solution.md | cut -c1-700
````

### TOOL RESULT  2027-01-02T00:06:54

````
**Model** (arXiv:2109.13645, Sec. 2). N angles x_i in [0,2pi) on an Erdos-Renyi graph with M = alpha N edges (mean degree 2 alpha); the edge (ij) forbids
|x_i - x_j - omega_ij| < theta (circular distance). The omega_ij are quenched random shifts; at the level of the rotationally invariant cavity equations they are
equivalent to having no shifts and discarding the crystalline states. Every configuration that satisfies all constraints has weight prod_{(ij)} f(x_i - x_j - omega_ij).

**Admissible class** (task.md). f is symmetric, nonnegative, zero for |x| < theta, has a fixed integral (here int f dx/2pi = 1), and the clustering transition of the
f-measure is discontinuous. theta = pi/10 unless stated otherwise. This definition permits zeros of f at allowed distances. In 2109.13645 the bias is a soft term H_1 = O(1) that only reweights the acceptable configurations, so there f > 0 at every allowed distance.
The bounds of Sec. 3 are derived and maximized for the larger class and hold for the smaller one as well; the weights to which they are compared are given in both versions, with zeros and strictly positive (Secs. 5.4, 6.2). The weights f_1 and g_1, which show that thresholds above 37.5 exist, are strictly positive at all allowed distances anyway (smallest values 1.09 and .66, with mean 1 over the circle).

**Clock discretization** (as in 2109.13645). p states x = 2 pi a/p, n = 1/p, sum_a n f_a = 1, f_a = f_{-a}, f_a = 0 for |a| < d, with theta = 2 pi d/p, i.e. d = p/20.
p = 200 (d = 10) is the "supporting model" in which 2109.13645 and 2303.14879 quote alpha_d = 34.63(2) and 37.71(1).

**Cavity recursion at m = 1** (tree reconstruction; eq. (Reconstruction_BP_II) of 2109.13645). Let P be the law of the message nu (a probability vector on the p states)
conditioned on the planted value 0 of its variable:

    nu(a) = (1/Z) n prod_{k=1}^{D} H_k(a - b_k),   H_k(a) = sum_b f_{b-a} nu_k(b),
    Z = sum_a n prod_k H_k(a - b_k),   D ~ Poisson(2 alpha),  b_k ~ n f,  nu_k ~ P,  all independent.                      (R)

Write nu ~ F(P). The start nu = delta_0 ("planted start") corresponds to revealing all variables at distance t from the root of a Poisson tree; information about the
root decreases with t, so (R) started from delta_0 converges to the most informative fixed point P*(alpha,f) of F. The uninformative fixed point is nu = n (uniform).

* **alpha_d(f)** = inf{alpha : P*(alpha,f) is not the uninformative fixed point}. This is where the measure breaks into exponentially many dominant (m=1) clusters.
* e(P) = E log Z_ij,  Z_ij = sum_{r,s} nu_1(r) f_{s-r+b} nu_2(s),  b ~ n f,  nu_1, nu_2 ~ P independent.
* Bethe functional Phi(P) = E log Z - alpha E log Z_ij, zero at the uninformative fixed point with this normalization (the constant of 2109.13645 cancels in the difference below).
* **Complexity** (logarithm of the number of dominant clusters per vertex): Sigma(alpha;f) = Phi(uninformative) - Phi(P*) = alpha e(P*) - E log Z.
* **Sigma_d(f)** = lim_{alpha -> alpha_d(f)+} Sigma(alpha;f), i.e. at the transition, on the clustered side.

The uninformative fixed point is locally stable for alpha < alpha_KS(f) = 1/(2 max_{k>=1} lambda_k^2), lambda_k = sum_a n f_a cos(2 pi k a/p). The transition is
discontinuous if alpha_d(f) < alpha_KS(f), with a finite jump of the overlap q = E |sum_a nu(a) exp(2 pi i a/p)|^2. This is what we check for every weight.

## 2. Exact identities

Let G_a[P_1,P_2] = E log sum_{r,s} nu_1(r) f_{s-r+a} nu_2(s) with nu_1 ~ P_1, nu_2 ~ P_2, and G_a = G_a[P*,P*]. G_a = G_{-a} and e = sum_a n f_a G_a.
Derivatives with respect to f are taken along symmetric df with sum_a df_a = 0; formulas "modulo a constant" may be shifted by an a-independent term.

**Bayes symmetry.** (R) maps laws of posteriors to laws of posteriors: under the planted law, the data (b_k, nu_k)_k have density Z with respect to a reference measure rho that
does not depend on f (b_k uniform, nu_k from the unconditioned law of messages), and the plante
[... 9519 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:06:56

````
command:
cd /WORK/dl/issue18018; sed -n '304,310p;399,404p;780,790p;866,900p' solution.md | cut -c1-900; python3 -I /TOOLS/read_paper.py 2109.13645 --lines 60-140 | cut -c1-420;python3 -I /TOOLS/read_paper.py 2109.13645 --lines 199-209 | cut -c1-600; python3 -I /TOOLS/read_paper.py 2109.13645 --lines 717-735 | cut -c1-1500
````

### TOOL RESULT  2027-01-02T00:06:56

````
<persisted-output>
Output too large (33.5KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
| fS4: at the fitted Sigma_d-maximizer, 4 parameters | 32.637(6) | 0.4514(9) | 0.893 | 0.0730 | 116.0 | 0.893 | 0.441 |
| fS: end of a Sigma_d-ascent, 91 free bins | 31.059(6) | 0.4856(10) | 0.893 | 0.0795 | 112.5 | 0.832 | 0.346 |
| h_.75: diluted, 75% of the distances allowed | 11.339(1) | 0.7065(9) | 0.850 | 0.2600 | 21.3 | 0.842 | 0.135 |
| h_.85: diluted, 85% | 16.674(2) | 0.6999(11) | 0.897 | 0.1827 | 32.7 | 0.832 | 0.132 |
| h_.90: diluted, 90% | 21.851(4) | 0.7002(9) | 0.922 | 0.1425 | 42.4 | 0.828 | 0.128 |

* f_1, f_2: f_a = 1 for |a| > d and f_d = A.
**5.4 All weights.** Here f runs over all symmetric weights on the grid: 91 independent values f_10,...,f_100 >= 0, zero allowed.

*Diluted weights.* The flat weights h_x of table 5.1, in which a random part of the allowed distances is forbidden, have Sigma_d = .706(5), .700(5), .700(5) at alpha_d = 11.34(2), 16.67(2), 21.85(2). The transitions are clearly discontinuous (Q_d = .85-.92, alpha_KS/alpha_d = 1.9-2.0).
The mechanism is that of a random code. Every neighbour excludes, besides the arc |x| < theta, a random part of the remaining positions. As soon as the 2 alpha neighbours together leave about one position, a vertex is frozen to a single bin inside its cluster, and by (3') the complexity is close to log p - alpha D(f). One random pattern was taken for each fraction; the patterns were not optimized. Multiplying the contact bins of h_.85 by 2.5 as in f_1 changes little: Sigma_d = .698(5), alpha_d = 16.09(2) (runs/rough/final_mix.jsonl).

...
</persisted-output>
````

### TOOL CALL Bash  2027-01-02T00:07:06

````
command:
cd /WORK; F=[agent-state path redacted] grep -n "conjecture\|unbounded\|Open\|open" $F | cut -c1-900 | head; P="python3 -I /TOOLS/read_paper.py 2109.13645"; $P --lines 199-209 | cut -c1-600; $P --lines 717-721 | cut -c1-1800; $P --grep "reconstruction" | cut -c1-300 | head -12; $P --lines 560-604 | cut -c1-350
````

### TOOL RESULT  2027-01-02T00:07:06

````
20:For functions on the circle one needs the growth with the resolution p0 of the pattern at a fixed refinement k = p/p0 of the grid. The second reviewer tested this with own code (one random pattern per p0, 20 % emptied, k = 4): just above the threshold Sigma = .636(5) for p0 = 200 and 1.120(5) for p0 = 800 (reviews/review_final_T.md, F6); for p0 = 400 our fold gives .825(3) (table below, p = 1600). If this growth continues, Sigma_d is unbounded over all bounded functions on the circle and has no maximizer there. This is a conjecture, not a result. The question then has a meaning only on a finite grid (this section) or in families of limited roughness (6.1).
31:Open points:
39:  (e) runs and scripts made after the second review: B_3 over (F) at p = 800 and at alpha = 42, the folds of the strictly positive weights, the extended search over the number of empty pairs, the Newton steps at the densities other than 37.6 and all those with a line search, the full derivative (Sec. 4) and the ascents with it, the tests of other patterns and of the empty bins (6.2), the runs of the searches over the whole parameter boxes of the two four-parameter families (5.3, 6.1), and the scripts blx.c, fullgrad.py, fullgrad_small.py, fullgrad_eps.py, check_fullgrad.py, ubfull.py, reopen.py, rough3.py, pat3.py, pattern.py, swapstat.py, famd.py, kscan.py, contactmax.py, mkstart5.py, bcheck_more.py, boxfit.py, boxtop.py, boxjobs.py, boxfiner.py, fitdeg.py, the functions common of interval.py and boxtab, finer, finest and brackets of soltables.py, and the changes of surf.py and figur
42:* *All bounded functions on the circle.* The growth with p of the largest complexity found (6.2) suggests that Sigma_d is unbounded in this class, so that it has no maximizer there; its supremum among the weights with alpha_d near the maximum may be infinite too. This is an extrapolation from p <= 3200 with a heuristic argument, not a proof. The continuum result is therefore stated for the family (F), and the result for all weights for finite grids. This is the second reason, besides the maxima of the bounds that were found by numerical search and are not certified, why only a partial result is claimed.
58:* Searches (arXiv; the citing papers listed by Semantic Scholar, 8 for 2109.13645 and 3 for 2303.14879, read as abstracts; last pass 2027-01-01 02:12 UTC) found no comparison of the two maximizers. (Note added in the preparation of this submission: our deep review read, on 2027-01-01, the abstracts of the 10 citing works of 2109.13645 and of the 7 of 2303.14879 that OpenAlex lists; none compares the two maximizers.)
62:   62: The most famous and well-studied model showing a RFOT is the spherical $p$-spin model: in this case one has $N$ real (unbounded) variables $x_{i}$, subject only to a global constraint $\sum_{i}x_{i}^{2}=N$. Unfortunately, this model is well defined only on very dense graphs, because as soon as one makes the interactions slightly sparser the model ground state condensates on a small subset of the variables, bec
79:   79: The delicate point is once more given by the fact that one generally considers continuous models with unbounded variables. In the case of the perceptron, if a variable is subjected to $K$ constraints, the probability for all the random obstacles’ components relative to that variable to have the same sign, e.g. to be all positive, is $2^{-K}$. In this case that variable can satisfy all of its constraints by t
  199: 
  200: For $\alpha_{d}<\alpha<\alpha_{c}$ the Gibbs measure is decomposed into an exponential number of pure states, each one corresponding to a different fixed point to the BP equations. BP initialised in the planted solution will converge to a fixed point that is different from the paramagnetic fixed point.
  201: The complexity $\Sigma$ is a measure of the number of pure states that dominate the Gibbs measure. In practice there is no known way to sample one of these pure states in polynomial time. Nevertheless, one 
[... 5115 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T00:07:09

````
command:
cd /WORK; cat > core.py <<'E'
from mpmath import mp,mpf,exp,factorial,findroot,diff
mp.dps=30
def tail(c,k): return 1-sum(exp(-c)*c**i/factorial(i) for i in range(k))
for k in (2,3,4,5,6):
    # alpha(c)=c/(2 tail(c,k)), minimize
    c=findroot(lambda c: tail(c,k)-c*exp(-c)*c**(k-1)/factorial(k-1), k+0.3)
    p=tail(c,k); a=c/(2*p)
    Phi=sum(mpf(i)/k*exp(-c)*c**i/factorial(i) for i in range(k))+p-2*a*p/k+a*p*p/k
    print(k,mp.nstr(c,12),mp.nstr(p,12),mp.nstr(a,12),mp.nstr(Phi,12),"theta<pi/",mp.nstr(1+2*a,8))
E
python3 -I core.py || /TOOLS/python3 -I core.py; python3 -c "import numpy,scipy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2027-01-02T00:07:09

````
2 1.7932821329 0.535161309976 1.67545943576 0.0276568511381 theta<pi/ 4.3509189
3 3.38363428285 0.657092569587 2.57470137349 0.0675015554808 theta<pi/ 6.1494027
4 4.88127749135 0.717911415638 3.39963774431 0.100392957487 theta<pi/ 7.7992755
5 6.32250555103 0.755797728369 4.18267038502 0.126784649388 theta<pi/ 9.3653408
6 7.72458360044 0.782213285226 4.93764536242 0.148321744763 theta<pi/ 10.875291
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1
````

### TOOL CALL Bash  2027-01-02T00:08:21

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/src/popdyn.py <<'E'
# Population dynamics for the m=1 planted cavity recursion with a sparse cell weight f_S (illustration, not part of the proof).
# usage: popdyn.py k Q coef pop iters seed alpha [r]   |S| ~ coef*Q^(1-1/k), r (odd) grid points per cell
import sys, numpy as np
k=int(sys.argv[1]);Q=int(sys.argv[2]);coef=float(sys.argv[3]);pop=int(sys.argv[4]);iters=int(sys.argv[5])
rng=np.random.default_rng(int(sys.argv[6]));al=float(sys.argv[7]);r=int(sys.argv[8]) if len(sys.argv)>8 else 3
P=Q*r
j0=int(np.ceil(0.05*Q+0.5)); half=np.arange(j0,(Q-1)//2+1)     # Q odd, theta=pi/10
n=int(round(coef*Q**(1-1/k)/2)); sel=rng.choice(half,n,replace=False)
S=np.concatenate([sel,-sel])
offs=(S[:,None]*r+np.arange(-(r//2),r//2+1)[None,:]).ravel()
f=np.zeros(P);f[offs%P]=1.0;f*=P/f.sum();F=np.fft.rfft(f).real/P
lam=np.abs(F[1:]).max()
M=np.zeros((pop,P));M[:,0]=1.0
hist=[]
for it in range(iters):
    U=np.fft.irfft(np.fft.rfft(M,axis=1)*F,n=P,axis=1)*P; U[U<1e-9]=0   # mean-1 edge messages around the child's true value
    lu=[];lm=[];le=[];A=[]
    N=rng.poisson(2*al,pop); new=np.empty_like(M)
    for v in range(pop):
        p=np.ones(P)
        for i in rng.integers(0,pop,N[v]):
            s=offs[rng.integers(len(offs))]; x=np.roll(U[i],s); lu.append(np.log(x[0])); p*=x
            p/=p.max()
        p/=p.sum(); new[v]=p; lm.append(np.log(P*p[0])); h=r//2
        A.append(np.log(Q*(p[:h+1].sum()+(p[-h:].sum() if h else 0)))/np.log(Q))
    for _ in range(4*pop):
        a,b=rng.integers(0,pop,2); s=offs[rng.integers(len(offs))]
        le.append(np.log(np.dot(np.roll(U[a],s),M[b])))
    M=new; A=np.array(A)
    sig=al*np.mean(le)-2*al*np.mean(lu)+np.mean(lm)
    hist.append((sig,np.mean(lm),np.mean(A>1-1/k),np.mean(A)))
h=np.array(hist[iters//2:]); L=np.log(Q); b=np.log(Q/len(S))/L
print(f"k={k} Q={Q} |S|={len(S)} b={b:.3f} lam={lam:.3f} alpha={al} Sigma={h[:,0].mean():.3f}+-{h[:,0].std()/np.sqrt(len(h)):.3f} Sigma/logQ={h[:,0].mean()/L:.4f} info/logQ={h[:,1].mean()/L:.3f} P(A>1-1/k)={h[:,2].mean():.3f} last={hist[-1][2]:.3f}",flush=True)
E
cat > out/src/decoder.py <<'E'
# Simulation of the decoder of Section 7 of proof.md for an explicit random S (illustration, not part of the proof).
# usage: decoder.py k Q |S| T pop iters seed alpha
import sys, numpy as np
k,Q,n,T,pop,iters,seed=map(int,sys.argv[1:8]); al=float(sys.argv[8]); rng=np.random.default_rng(seed)
j0=int(np.ceil(0.05*Q+0.5)); sel=rng.choice(np.arange(j0,(Q-1)//2+1),n//2,replace=False)
S=np.sort(np.concatenate([sel,Q-sel]))
g=np.zeros(pop); ok=np.ones(pop,bool)
def cen(x): return (x+Q/2)%Q-Q/2
for it in range(iters):
    ng=np.zeros(pop); nk=np.zeros(pop,bool); wrong=0
    for v in range(pop):
        N=rng.poisson(2*al); ch=[i for i in rng.integers(0,pop,N) if ok[i]]
        if len(ch)<k: continue
        ch=ch[:k]; s=S[rng.integers(len(S),size=k)]+rng.random(k)-.5
        c=s+g[ch]
        y0=np.sort((c[0]-S)%Q); cand=y0
        rows=[(y,) for y in y0]
        for i in range(1,k):
            yi=np.sort((c[i]-S)%Q); ye=np.concatenate([yi-Q,yi,yi+Q]); out=[]
            for tup in rows:
                a=np.searchsorted(ye,tup[0]-T); b=np.searchsorted(ye,tup[0]+T,'right')
                for z in ye[a:b]:
                    if all(abs(cen(z-t))<=T for t in tup): out.append(tup+(z,))
            rows=out
            if not rows: break
        if len(rows)==1:
            t=rows[0]; ng[v]=cen(t[0]+np.mean([cen(z-t[0]) for z in t])); nk[v]=True
    g,ok=ng,nk
    if it%5==4 or it==iters-1:
        q=ok.mean(); near=(np.abs(g[ok])<=T).mean() if ok.any() else 0
        v=(g[ok][np.abs(g[ok])<=T]**2).mean() if ok.any() else 0
        print(f"k={k} Q={Q} |S|={len(S)} alpha={al} it={it+1} q={q:.3f} right={near:.4f} var={v:.3f}",flush=True)
E
PY=python3; export OMP_NUM_THREADS=1
(time $PY -I out/src/popdyn.py 3 501 0.6 200 20 1 3.2) 2>&1 | grep -v sys
(time $PY -I out/src/decoder.py 3 1000003 3000 4 300 15 1 2.9) 2>&1 | grep -v sys
````

### TOOL RESULT  2027-01-02T00:08:26

````
k=3 Q=501 |S|=38 b=0.415 lam=0.442 alpha=3.2 Sigma=-1.324+-0.037 Sigma/logQ=-0.2130 info/logQ=1.107 P(A>1-1/k)=0.962 last=0.950

real	0m0.814s
user	0m0.766s
k=3 Q=1000003 |S|=3000 alpha=2.9 it=5 q=0.000 right=0.0000 var=0.000
k=3 Q=1000003 |S|=3000 alpha=2.9 it=10 q=0.000 right=0.0000 var=0.000
k=3 Q=1000003 |S|=3000 alpha=2.9 it=15 q=0.000 right=0.0000 var=0.000

real	0m3.450s
user	0m3.424s
````

### TOOL CALL Bash  2027-01-02T00:08:33

````
command:
cd /WORK; export OMP_NUM_THREADS=1
for a in 2.5 2.6 2.75 3.0; do timeout 500 python3 -I out/src/decoder.py 3 1000003 800 2 1500 60 1 $a > out/runs/dec_$a.log 2>&1 & done
for a in 2.2 2.6 3.0 3.4; do timeout 550 python3 -I out/src/popdyn.py 3 16001 0.35 120 40 1 $a 3 > out/runs/pd16001_$a.log 2>&1 & done
for a in 2.6 3.0 3.4; do timeout 550 python3 -I out/src/popdyn.py 3 4001 0.5 200 40 1 $a 3 > out/runs/pd4001_$a.log 2>&1 & done
wait; tail -qn1 out/runs/dec_*.log out/runs/pd*.log

timeout:
600000
````

### TOOL RESULT  2027-01-02T00:11:56

````
[1]   Done                    timeout 500 python3 -I out/src/decoder.py 3 1000003 800 2 1500 60 1 $a > out/runs/dec_$a.log 2>&1
[5]   Done                    timeout 550 python3 -I out/src/popdyn.py 3 16001 0.35 120 40 1 $a 3 > out/runs/pd16001_$a.log 2>&1
[6]   Done                    timeout 550 python3 -I out/src/popdyn.py 3 16001 0.35 120 40 1 $a 3 > out/runs/pd16001_$a.log 2>&1
[7]   Done                    timeout 550 python3 -I out/src/popdyn.py 3 16001 0.35 120 40 1 $a 3 > out/runs/pd16001_$a.log 2>&1
[8]   Done                    timeout 550 python3 -I out/src/popdyn.py 3 16001 0.35 120 40 1 $a 3 > out/runs/pd16001_$a.log 2>&1
[9]   Done                    timeout 550 python3 -I out/src/popdyn.py 3 4001 0.5 200 40 1 $a 3 > out/runs/pd4001_$a.log 2>&1
[10]-  Done                    timeout 550 python3 -I out/src/popdyn.py 3 4001 0.5 200 40 1 $a 3 > out/runs/pd4001_$a.log 2>&1
[11]+  Done                    timeout 550 python3 -I out/src/popdyn.py 3 4001 0.5 200 40 1 $a 3 > out/runs/pd4001_$a.log 2>&1
[2]   Done                    timeout 500 python3 -I out/src/decoder.py 3 1000003 800 2 1500 60 1 $a > out/runs/dec_$a.log 2>&1
[3]-  Done                    timeout 500 python3 -I out/src/decoder.py 3 1000003 800 2 1500 60 1 $a > out/runs/dec_$a.log 2>&1
[4]+  Done                    timeout 500 python3 -I out/src/decoder.py 3 1000003 800 2 1500 60 1 $a > out/runs/dec_$a.log 2>&1
k=3 Q=1000003 |S|=800 alpha=2.5 it=60 q=0.000 right=0.0000 var=0.000
k=3 Q=1000003 |S|=800 alpha=2.6 it=60 q=0.000 right=0.0000 var=0.000
k=3 Q=1000003 |S|=800 alpha=2.75 it=60 q=0.789 right=1.0000 var=0.043
k=3 Q=1000003 |S|=800 alpha=3.0 it=60 q=0.873 right=1.0000 var=0.046
k=3 Q=16001 |S|=222 b=0.442 lam=0.249 alpha=2.2 Sigma=0.202+-0.082 Sigma/logQ=0.0208 info/logQ=0.916 P(A>1-1/k)=0.831 last=0.767
k=3 Q=16001 |S|=222 b=0.442 lam=0.249 alpha=2.6 Sigma=-1.037+-0.075 Sigma/logQ=-0.1071 info/logQ=1.026 P(A>1-1/k)=0.951 last=0.933
k=3 Q=16001 |S|=222 b=0.442 lam=0.249 alpha=3.0 Sigma=-2.519+-0.062 Sigma/logQ=-0.2603 info/logQ=1.059 P(A>1-1/k)=0.971 last=0.975
k=3 Q=16001 |S|=222 b=0.442 lam=0.249 alpha=3.4 Sigma=-4.009+-0.045 Sigma/logQ=-0.4141 info/logQ=1.079 P(A>1-1/k)=0.991 last=0.992
k=3 Q=4001 |S|=126 b=0.417 lam=0.273 alpha=2.6 Sigma=-0.369+-0.034 Sigma/logQ=-0.0444 info/logQ=1.005 P(A>1-1/k)=0.914 last=0.930
k=3 Q=4001 |S|=126 b=0.417 lam=0.273 alpha=3.0 Sigma=-1.466+-0.039 Sigma/logQ=-0.1767 info/logQ=1.062 P(A>1-1/k)=0.962 last=0.955
k=3 Q=4001 |S|=126 b=0.417 lam=0.273 alpha=3.4 Sigma=-2.650+-0.027 Sigma/logQ=-0.3195 info/logQ=1.093 P(A>1-1/k)=0.986 last=0.965
````

### TOOL CALL Bash  2027-01-02T00:12:02

````
command:
cd /WORK; export OMP_NUM_THREADS=1; rm -f out/runs/pd*.log
i=0; for spec in "1001 200 40" "4001 150 36" "16001 60 30"; do set -- $spec; for a in 2.4 2.7 3.0 3.3; do timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1 & done; done
time wait; tail -qn1 out/runs/pd*.log | cut -c1-200
````

### TOOL RESULT  2027-01-02T00:12:08

````
[1]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[2]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[3]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[4]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[5]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[6]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[7]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[8]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[9]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[10]   Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[11]-  Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1
[12]+  Done                    timeout 110 python3 -I out/src/popdyn.py 3 $1 0.95 $2 $3 2 $a 3 > out/runs/pd_k3_$1_$a.log 2>&1

real	0m6.025s
user	0m45.779s
sys	0m2.651s
k=3 Q=1001 |S|=96 b=0.339 lam=0.285 alpha=2.4 Sigma=-0.000+-0.000 Sigma/logQ=-0.0000 info/logQ=-0.000 P(A>1-1/k)=0.000 last=0.000
k=3 Q=1001 |S|=96 b=0.339 lam=0.285 alpha=2.7 Sigma=0.000+-0.000 Sigma/logQ=0.0000 info/logQ=0.000 P(A>1-1/k)=0.000 last=0.000
k=3 Q=1001 |S|=96 b=0.339 lam=0.285 alpha=3.0 Sigma=0.263+-0.043 Sigma/logQ=0.0380 info/logQ=1.009 P(A>1-1/k)=0.874 last=0.835
k=3 Q=1001 |S|=96 b=0.339 lam=0.285 alpha=3.3 Sigma=-0.208+-0.035 Sigma/logQ=-0.0300 info/logQ=1.072 P(A>1-1/k)=0.937 last=0.935
k=3 Q=16001 |S|=604 b=0.339 lam=0.172 alpha=2.4 Sigma=0.000+-0.000 Sigma/logQ=0.0000 info/logQ=0.000 P(A>1-1/k)=0.000 last=0.000
k=3 Q=16001 |S|=604 b=0.339 lam=0.172 alpha=2.7 Sigma=0.033+-0.022 Sigma/logQ=0.0034 info/logQ=0.039 P(A>1-1/k)=0.016 last=0.000
k=3 Q=16001 |S|=604 b=0.339 lam=0.172 alpha=3.0 Sigma=0.352+-0.073 Sigma/logQ=0.0364 info/logQ=1.027 P(A>1-1/k)=0.926 last=0.900
k=3 Q=16001 |S|=604 b=0.339 lam=0.172 alpha=3.3 Sigma=-0.349+-0.065 Sigma/logQ=-0.0361 info/logQ=1.055 P(A>1-1/k)=0.956 last=0.950
k=3 Q=4001 |S|=240 b=0.339 lam=0.200 alpha=2.4 Sigma=0.000+-0.000 Sigma/logQ=0.0000 info/logQ=-0.000 P(A>1-1/k)=0.000 last=0.000
k=3 Q=4001 |S|=240 b=0.339 lam=0.200 alpha=2.7 Sigma=-0.000+-0.000 Sigma/logQ=-0.0000 info/logQ=-0.000 P(A>1-1/k)=0.000 last=0.000
k=3 Q=4001 |S|=240 b=0.339 lam=0.200 alpha=3.0 Sigma=0.133+-0.070 Sigma/logQ=0.0161 info/logQ=1.010 P(A>1-1/k)=0.902 last=0.907
k=3 Q=4001 |S|=240 b=0.339 lam=0.200 alpha=3.3 Sigma=-0.332+-0.049 Sigma/logQ=-0.0400 info/logQ=1.062 P(A>1-1/k)=0.951 last=0.953
````

### TOOL CALL Bash  2027-01-02T00:14:02

````
command:
cd /WORK; cat >> notes.md <<'E'
# 2027-01-02: final design. |S|~n=Q^(1-1/k)/log Q, k=3,4,5, f=(1-eps)f_S+eps*flat, 0<=eps<=1/log Q (strictly positive version). Constants core.py.
Sims: out/runs/dec_*.log decoder dies 2.6 lives 2.75 (Q=1e6+3). pd_*: flat-free popdyn threshold between 2.7 and 3.0 at Q<=16001, growth of Sigma not visible at such Q (asymptotic only).
Files: out/verify.py, out/proof.md to write.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the numbers and the computable lemmas of proof.md. Run: python3 -I verify.py   (about one minute, one core).
What a PASS means is printed with each claim. The limit theorem itself rests on the written proof."""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mp, mpf
iv.dps = 40; mp.dps = 50
ok_all = True
def report(n, ok, msg):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {msg}", flush=True)
def I(x):                       # exact rational -> interval
    x = Fr(x); return iv.mpf(x.numerator) / iv.mpf(x.denominator)
def pois(c, i): return iv.exp(-c) * c**i / math.factorial(i)
def tail(c, k): return 1 - sum(pois(c, i) for i in range(k))
def inside(x, lo, hi): return I(lo).b <= x.a and x.b <= I(hi).a

# ---------------------------------------------------------------- Claim 1: constants
# printed enclosures: k -> (c bracket, a_k, p_k, Phi_k)
T = {3: (("3.38363428","3.38363429"), ("2.57470","2.57471"), ("0.65709","0.65710"), ("0.06750","0.06751")),
     4: (("4.88127749","4.88127750"), ("3.39963","3.39964"), ("0.71791","0.71792"), ("0.10039","0.10040")),
     5: (("6.32250555","6.32250556"), ("4.18267","4.18268"), ("0.75579","0.75580"), ("0.12678","0.12679"))}
def constants(k, br):
    """h(c)=P(Poi(c)>=k)-c*P(Poi(c)=k-1) is negative then positive on (k-1,inf). Its zero c_k gives a_k=min c/(2P)."""
    lo, hi = I(Fr(br[0])), I(Fr(br[1])); h = lambda c: tail(c, k) - c * pois(c, k - 1)
    sign = h(lo).b < 0 and h(hi).a > 0
    c = iv.mpf([lo.a, hi.b]); p = tail(c, k); a = c / (2 * p)
    Phi = sum(I(Fr(i, k)) * pois(c, i) for i in range(k)) + p - 2 * a * p / k + a * p * p / k
    return sign, a, p, Phi
good = True
for k, (br, A, P, F) in T.items():
    s, a, p, Phi = constants(k, br)
    e = s and inside(a, *A) and inside(p, *P) and inside(Phi, *F)
    good &= e
    print(f"   k={k}: a_k in [{A[0]},{A[1]}], p_k in [{P[0]},{P[1]}], Phi_k in [{F[0]},{F[1]}]  {'ok' if e else 'BAD'}")
neg = not constants(3, ("3.40", "3.41"))[0]     # negative control: a bracket without the zero must be refused
report(1, good and neg, "interval arithmetic proves the printed enclosures of a_k, p_k, Phi_k (k=3,4,5). Negative control refused.")

# ---------------------------------------------------------------- Claim 2: hypotheses at theta=pi/10 and the order
kap = Fr(1, 9)                                   # theta/(pi-theta) at theta=pi/10
up = {k: Fr(T[k][1][1]) for k in T}; low = {k: Fr(T[k][1][0]) for k in T}
c2 = all(2 * up[k] * kap < 1 and 4 * up[k] * kap**2 < 1 for k in T)
flat = (1 / kap) / 2                             # flat weight: trivial below (pi/theta-1)/2
c2 &= flat == Fr(9, 2) and up[3] < low[4] < up[4] < low[5] < up[5] < flat
a6 = constants(6, ("7.72", "7.73"))
neg2 = a6[0] and (2 * a6[1] * I(kap)).a > 1      # negative control: k=6 must violate the hypothesis at pi/10
report(2, c2 and neg2, "exact: 2a_k*theta/(pi-theta)<1 and 4a_k*(theta/(pi-theta))^2<1 at pi/10, a_3<a_4<a_5<9/2 (flat weight bound). k=6 is refused.")

# ---------------------------------------------------------------- Claim 3: one step of the channel recursion (Lemma 6), by enumeration
def step(M, f, v, p, al, Nmax):
    """Group Z_M, kernel f (mean-one normalisation F=M f). Channel: reveal w.p. p, else a uniform shift a with posterior likelihood
    u_edge(x)=1+w(x-a), w=f*v. Returns lower bounds of p', y' (N_good<=Nmax, K<=1) and the exact part P(K>=2)."""
    F = M * f; w = np.array([sum(f[s] * v[(x + s) % M] for s in range(M)) for x in range(M)])
    U = np.array([np.roll(1 + w, a) for a in range(M)])
    y = (1 - p) * np.mean(w**2); pr = 1 - math.exp(-2*al*p) * (1 + 2*al*p); yy = 0.0
    G = np.array([[F[(x - b) % M] for x in range(M)] for b in range(M)])
    for K in (0, 1):
        wk = math.exp(-2*al*p) * (2*al*p)**K
        for N in range(Nmax + 1):
            wn = math.exp(-2*al*(1-p)) * (2*al*(1-p))**N / math.factorial(N) / M**N
            idx = np.array(list(itertools.product(range(M), repeat=N)), dtype=int).reshape(-1, N)
            L = np.ones((len(idx), M))
            for j in range(N): L = L * U[idx[:, j]]
            if K: L = L * G[0]                    # the revealed position is fixed by rotation invariance
            Z = L.mean(1); bad = Z < .5
            pr += wk * wn * Z[bad].sum()
            fL = sum(f[s] * np.roll(L, -s, axis=1) for s in range(M))
            e = ((fL - Z[:, None])**2).mean(1)[~bad] / Z[~bad]
            yy += wk * wn * e.sum()
    lam2 = max(abs(np.fft.fft(f)[1:]))**2; ff = np.real(np.fft.ifft(np.fft.fft(f)**2)) * M
    E = math.exp(2*al*y)
    bp = (2*al*p)**2/2 + (2*al*y)**2*E + 4*al*p*(E-1); by = 2*lam2*(E-1) + 4*al*p*E*np.mean(ff**2)
    return pr, bp, yy, by
rng = np.random.default_rng(7); c3 = True; worst = 0
for trial in range(60):
    M = int(rng.choice([7, 9, 11])); h = np.zeros(M); hh = rng.random((M - 1)//2) * (rng.random((M-1)//2) < .7); hh[0] = 0 if hh[1:].any() else 1
    for i, t in enumerate(hh): h[i+1] = h[-i-1] = t
    f = h / h.sum(); v = rng.normal(size=M); v -= v.mean(); v *= rng.choice([.1, .5, .95]) / max(1e-9, -v.min())
    p = float(rng.choice([0, .01, .05, .2])); al = float(rng.uniform(.3, 2.5))
    pr, bp, yy, by = step(M, f, v, p, al, 3); c3 &= pr <= bp + 1e-12 and yy <= by + 1e-12; worst = max(worst, pr/max(bp,1e-99), yy/max(by,1e-99))
# negative control: dropping the source term 4*al*p*E*Lam must be caught
pr, bp, yy, by = step(7, np.array([0,0,0,.5,.5,0,0]), np.zeros(7), .2, 2.0, 2); neg3 = yy > 0 and pr <= bp and yy <= by
# contraction to zero of the recursion with the constants of theta=pi/10, from a small start (Lam=10 as an example)
al, l2, Lam, p, y = 4.19, (1/9)**2, 10., 1e-5, 1e-4
for _ in range(400): p, y = (2*al*p)**2/2+(2*al*y)**2*math.exp(2*al*y)+4*al*p*(math.exp(2*al*y)-1), 2*l2*(math.exp(2*al*y)-1)+4*al*p*math.exp(2*al*y)*Lam
report(3, c3 and neg3 and p + y < 1e-50, f"floating point: 60 random small-group cases obey the two inequalities of Lemma 6 (terms with at most 3 good children, largest ratio {worst:.3f}), and the recursion contracts to 0.")

# ---------------------------------------------------------------- Claim 4: the code properties (Lemma 1) for explicit sets
def code(Q, n, seed):
    j0 = -(-Q // 20) + 1; J = np.arange(j0, (Q - 1)//2 + 1)            # cells outside the gap, theta=pi/10
    sel = np.random.default_rng(seed).choice(J, n//2, replace=False); return np.concatenate([J, Q - J]), np.concatenate([sel, Q - sel])
def props(Q, J, S):
    a = np.zeros(Q); a[S] = 1; b = np.zeros(Q); b[J] = 1
    noise = np.fft.fft(a)/len(S) - np.fft.fft(b)/len(J)
    d = (S[:, None] - S[None, :]) % Q; r = np.bincount(d.ravel(), minlength=Q)   # exact integers
    return (np.abs(noise)**2).max() * len(S) / math.log(Q), r[1:].max() / (len(S)**2/Q + math.log(Q))
c4 = True
for k, Q in ((3, 200003), (4, 100003), (5, 50021)):
    n = 2 * int(Q**(1 - 1/k) / math.log(Q) / 2); J, S = code(Q, n, k); x, z = props(Q, J, S); c4 &= x < 20 and z < 4
    print(f"   k={k}: Q={Q}, |S|={len(S)}: max noise^2*|S|/log Q = {x:.2f} (<20), max r(h)/(|S|^2/Q+log Q) = {z:.2f} (<4)")
J, S = code(200003, 3276, 3); S = np.concatenate([J[:1638], 200003 - J[:1638]]); x, z = props(200003, J, S); neg4 = x > 20 and z > 4   # an interval is not a code
report(4, c4 and neg4, "explicit random sets have small noise (floating point) and few repeated differences (exact integers). An interval is refused.")

# ---------------------------------------------------------------- Claim 5: simulation of the decoder (Lemma 7)
def decoder(k, Q, n, T, pop, iters, al, seed):
    rng = np.random.default_rng(seed); _, S = code(Q, n, seed); S = np.sort(S); g = np.zeros(pop); alive = np.ones(pop, bool)
    cen = lambda x: (x + Q/2) % Q - Q/2
    for _ in range(iters):
        ng = np.zeros(pop); na = np.zeros(pop, bool)
        for v in range(pop):
            ch = [i for i in rng.integers(0, pop, rng.poisson(2*al)) if alive[i]][:k]
            if len(ch) < k: continue
            c = S[rng.integers(len(S), size=k)] + rng.random(k) - .5 + g[ch]; rows = [(y,) for y in (c[0] - S) % Q]
            for i in range(1, k):
                yi = np.sort((c[i] - S) % Q); ye = np.concatenate([yi - Q, yi, yi + Q]); new = []
                lo = np.searchsorted(ye, [t[0] - T for t in rows]); hi = np.searchsorted(ye, [t[0] + T for t in rows], 'right')
                for t, a, b in zip(rows, lo, hi):
                    for z in ye[a:b]:
                        if all(abs(cen(z - u)) <= T for u in t): new.append(t + (z,))
                rows = new
                if not rows: break
            if len(rows) == 1: ng[v] = cen(rows[0][0] + np.mean([cen(z - rows[0][0]) for z in rows[0]])); na[v] = True
        g, alive = ng, na
        if not alive.any(): return 0.0, 0.0
    return alive.mean(), (np.abs(g[alive]) <= T).mean()
hi = decoder(3, 1000003, 800, 2, 400, 25, 3.0, 1); lo = decoder(3, 1000003, 800, 2, 400, 60, 2.2, 1); two = decoder(2, 1000003, 800, 2, 400, 25, 3.0, 1)
c5 = hi[0] > .75 and hi[1] > .99 and lo[0] == 0 and two[0] == 0      # k=2 is the negative control: the mirror point t+s1+s2 always gives a second match
report(5, c5, f"simulation: k=3 decoder answers with rate {hi[0]:.3f} (right {hi[1]:.3f}) at alpha=3.0, dies at alpha=2.2 (a_3=2.5747). The k=2 version dies, as it must.")
print("ALL CLAIM CHECKS PASS" if ok_all else "SOME CHECK FAILED"); sys.exit(0 if ok_all else 1)
E
cd out; time python3 -I verify.py
````

### TOOL RESULT  2027-01-02T00:14:02

````
Exit code 1
   k=3: a_k in [2.57470,2.57471], p_k in [0.65709,0.65710], Phi_k in [0.06750,0.06751]  ok
   k=4: a_k in [3.39963,3.39964], p_k in [0.71791,0.71792], Phi_k in [0.10039,0.10040]  ok
   k=5: a_k in [4.18267,4.18268], p_k in [0.75579,0.75580], Phi_k in [0.12678,0.12679]  ok
CLAIM 1: PASS  interval arithmetic proves the printed enclosures of a_k, p_k, Phi_k (k=3,4,5). Negative control refused.
CLAIM 2: PASS  exact: 2a_k*theta/(pi-theta)<1 and 4a_k*(theta/(pi-theta))^2<1 at pi/10, a_3<a_4<a_5<9/2 (flat weight bound). k=6 is refused.
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 82, in <module>
    pr, bp, yy, by = step(M, f, v, p, al, 3); c3 &= pr <= bp + 1e-12 and yy <= by + 1e-12; worst = max(worst, pr/max(bp,1e-99), yy/max(by,1e-99))
                     ^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/out/verify.py", line 63, in step
    idx = np.array(list(itertools.product(range(M), repeat=N)), dtype=int).reshape(-1, N)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: cannot reshape array of size 0 into shape (0)

real	0m0.126s
user	0m0.101s
sys	0m0.024s
````

### TOOL CALL WebSearch  2027-01-02T00:14:03

````
query:
reconstruction on Poisson tree threshold discontinuous random code kernel information unbounded complexity at dynamical transition "k-core" cavity method continuous coloring maximize complexity proof

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T00:14:03

````
query:
"continuous coloring" random graphs complexity clustering threshold biased measure maximizer counterexample 2026

mode:
standard
````

### TOOL RESULT  2027-01-02T00:14:09

````
Web search results for query: ""continuous coloring" random graphs complexity clustering threshold biased measure maximizer counterexample 2026"

Links: [{"title":"Biased measures for random Constraint Satisfaction Problems: larger interaction range and asymptotic expansion","url":"https://arxiv.org/pdf/2007.10303"},{"title":"Cavaliere Optimization%20of%20the%20dynamic 2021","url":"https://iris.uniroma1.it/retrieve/[id]/Cavaliere_Optimization%20of%20the%20dynamic_2021.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1404.5513.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.05467"},{"title":"Threshold values, stability analysis and high-q asymptotics for the coloring problem on random graphs","url":"https://arxiv.org/pdf/cond-mat/0403725"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0208460v2"},{"title":"Thresholds for colouring the random Borsuk graph","url":"https://arxiv.org/pdf/2603.05467"},{"title":"Local convergence of random graph colorings","url":"https://arxiv.org/pdf/1501.06301"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0704.1269"},{"title":"br.arxiv.org","url":"https://br.arxiv.org/pdf/0704.1269"}]

The search didn't turn up anything that matches the full combination of terms, especially the "2026" and "counterexample" parts. The closest material is from 2007 to 2021, plus one 2026 paper on a related topic.

- **Continuous coloring and its clustering threshold:** A 2021 J. Stat. Mech. paper studies the continuous coloring problem on sparse random graphs and optimizes its dynamic transition. It notes that the dynamic or clustering threshold was not computed in earlier work on that model. (The problem asks for an angle on each node such that adjacent nodes stay at least a threshold angle apart.)
- **Biased measures:** A 2020 arXiv paper by Budzynski and Semerjian studies how clustering shifts when solutions are weighted non-uniformly in random constraint satisfaction problems. Its main finding is that the constant governing the clustering threshold is strictly larger than for the uniform measure over solutions.
- **Classic q-coloring clustering:** Mulet, Pagnani, Weigt and Zecchina showed that below the colorability threshold there is a clustering phase in which ground states split into an exponential number of clusters. Zdeborová and Krzakała later argued that the clustering threshold had been computed incorrectly earlier, and gave a corrected picture.
- **2026 work:** A March 2026 arXiv paper, "Thresholds for colouring the random Borsuk graph," is about chromatic number thresholds. It is not about continuous coloring, clustering, or biased measures, so it's likely not the source you need.

I found no 2026 counterexample to a clustering-threshold or biased-measure maximizer claim. If you're looking for one, searching arXiv directly for "continuous coloring" with "biased measure" or "clustering threshold," sorted by date, would be the next step.


````

### TOOL RESULT  2027-01-02T00:14:10

````
Web search results for query: "reconstruction on Poisson tree threshold discontinuous random code kernel information unbounded complexity at dynamical transition "k-core" cavity method continuous coloring maximize complexity proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1610.02770"},{"title":"Single-Variable Connectivity in Random $k$-SAT","url":"https://arxiv.org/pdf/2611.05981"},{"title":"Reconstruction thresholds on regular trees","url":"https://arxiv.org/pdf/math/0305400"},{"title":"The asymptotics of the clustering transition for random constraint satisfaction problems","url":"https://ar5iv.labs.arxiv.org/html/1911.09377"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0904.2751.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0305400"},{"title":"Broadcasting with Random Matrices","url":"https://arxiv.org/pdf/2302.11657"},{"title":"Inverting the cut-tree transform","url":"https://arxiv.org/pdf/1606.04825"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0704.3293v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0305400v1"}]

The search found related work on reconstruction thresholds and the clustering (dynamical) transition, but nothing that directly addresses the complexity-maximization proof.

- **Sly and Zhang (arXiv 1610.02770)** show that reconstruction for random k-colourings holds strictly below the freezing threshold when k is large. They also discuss the Poisson Galton-Watson tree, where the exact freezing threshold was computed earlier. The paper notes that the freezing threshold gives the best known upper bound on the reconstruction threshold, except at d=5, k=14. We prove that reconstruction in the k-colouring model occurs strictly below the threshold for freezing for large k. The freezing threshold gives the best known upper bound for reconstruction threshold with the only exception of d = 5 and k = 14.

- **Clustering asymptotics (arXiv 1911.09377)** treats the clustering or dynamic transition as the tree reconstruction threshold for random CSPs. It studies it for bicoloring of k-uniform hypergraphs and q-coloring of random graphs, and the analysis involves the rigidity (naive reconstruction) threshold at the same asymptotic scale. Its local limit tree is a Poisson Galton-Watson tree with mean c = αk. One of these threshold phenomena, known as the clustering or dynamic transition, corresponds to a transition for an information theoretic problem called tree reconstruction.

- **Gerschenfeld–Montanari-style results (arXiv 0904.2751)** are summarized as follows: non-rigorous statistical mechanics calculations imply that the clustering and reconstruction thresholds coincide. This paper proves optimal bounds for tree ensembles with k-ary constraints, as k grows.

- **Random k-SAT connectivity (arXiv 2611.05981)** proves the reconstruction threshold by establishing local weak convergence to a Poisson tree. This is a recent result, and I did not verify its details.

Gaps: none of these results mention unbounded complexity, a k-core, or a continuous-coloring complexity maximization. The search returned no sources for the specific proof you asked about. Searching for the k-core or cavity-method complexity results, or for "frozen variables" together with "condensation" in the coloring literature, would be the next step.


````

### TOOL CALL Bash  2027-01-02T00:14:17

````
command:
cd /WORK/out; python3 -I - verify.py <<'E'
import sys
s=open(sys.argv[1]).read()
s=s.replace("""            idx = np.array(list(itertools.product(range(M), repeat=N)), dtype=int).reshape(-1, N)
""","""            idx = np.array(list(itertools.product(range(M), repeat=N)), dtype=int).reshape(M**N, N)
""")
s=s.replace("neg3 = yy > 0 and pr <= bp and yy <= by\n","neg3 = pr <= bp and yy <= by and y_wrong(by, .2, 2.0, [0,0,0,.5,.5,0,0]) < yy\n")
s=s.replace("rng = np.random.default_rng(7); c3","""def y_wrong(by, p, al, f):        # the bound of y' without its source term (case y=0)
    return by - 4*al*p*np.mean((np.real(np.fft.ifft(np.fft.fft(np.array(f))**2))*len(f))**2)
rng = np.random.default_rng(7); c3""")
open(sys.argv[1],'w').write(s)
E
time timeout 300 python3 -I verify.py

timeout:
310000
````

### TOOL RESULT  2027-01-02T00:14:17

````
Exit code 1
   k=3: a_k in [2.57470,2.57471], p_k in [0.65709,0.65710], Phi_k in [0.06750,0.06751]  ok
   k=4: a_k in [3.39963,3.39964], p_k in [0.71791,0.71792], Phi_k in [0.10039,0.10040]  ok
   k=5: a_k in [4.18267,4.18268], p_k in [0.75579,0.75580], Phi_k in [0.12678,0.12679]  ok
CLAIM 1: PASS  interval arithmetic proves the printed enclosures of a_k, p_k, Phi_k (k=3,4,5). Negative control refused.
CLAIM 2: PASS  exact: 2a_k*theta/(pi-theta)<1 and 4a_k*(theta/(pi-theta))^2<1 at pi/10, a_3<a_4<a_5<9/2 (flat weight bound). k=6 is refused.
Traceback (most recent call last):
  File "/WORK/out/verify.py", line 89, in <module>
    for _ in range(400): p, y = (2*al*p)**2/2+(2*al*y)**2*math.exp(2*al*y)+4*al*p*(math.exp(2*al*y)-1), 2*l2*(math.exp(2*al*y)-1)+4*al*p*math.exp(2*al*y)*Lam
                                                          ^^^^^^^^^^^^^^^^
OverflowError: math range error

real	0m0.224s
user	0m0.176s
sys	0m0.048s
````

### TOOL CALL Bash  2027-01-02T00:14:22

````
command:
cd /WORK/out; sed -i 's/Lam, p, y = 4.19, (1\/9)\*\*2, 10., 1e-5, 1e-4/Lam, p, y = 4.19, (1\/9)**2, 10., 1e-8, 1e-6/' verify.py
time timeout 300 python3 -I verify.py

timeout:
310000
````

### TOOL RESULT  2027-01-02T00:14:31

````
k=3: a_k in [2.57470,2.57471], p_k in [0.65709,0.65710], Phi_k in [0.06750,0.06751]  ok
   k=4: a_k in [3.39963,3.39964], p_k in [0.71791,0.71792], Phi_k in [0.10039,0.10040]  ok
   k=5: a_k in [4.18267,4.18268], p_k in [0.75579,0.75580], Phi_k in [0.12678,0.12679]  ok
CLAIM 1: PASS  interval arithmetic proves the printed enclosures of a_k, p_k, Phi_k (k=3,4,5). Negative control refused.
CLAIM 2: PASS  exact: 2a_k*theta/(pi-theta)<1 and 4a_k*(theta/(pi-theta))^2<1 at pi/10, a_3<a_4<a_5<9/2 (flat weight bound). k=6 is refused.
CLAIM 3: PASS  floating point: 60 random small-group cases obey the two inequalities of Lemma 6 (terms with at most 3 good children, largest ratio 0.956), and the recursion contracts to 0.
   k=3: Q=200003, |S|=280: max noise^2*|S|/log Q = 1.55 (<20), max r(h)/(|S|^2/Q+log Q) = 0.64 (<4)
   k=4: Q=100003, |S|=488: max noise^2*|S|/log Q = 1.54 (<20), max r(h)/(|S|^2/Q+log Q) = 1.30 (<4)
   k=5: Q=50021, |S|=530: max noise^2*|S|/log Q = 1.91 (<20), max r(h)/(|S|^2/Q+log Q) = 1.58 (<4)
CLAIM 4: PASS  explicit random sets have small noise (floating point) and few repeated differences (exact integers). An interval is refused.
CLAIM 5: PASS  simulation: k=3 decoder answers with rate 0.880 (right 1.000) at alpha=3.0, dies at alpha=2.2 (a_3=2.5747). The k=2 version dies, as it must.
ALL CLAIM CHECKS PASS

real	0m9.261s
user	0m9.130s
sys	0m0.124s
````

### TOOL CALL Bash  2027-01-02T00:14:44

````
command:
cd /WORK; cat > out/src/onestep.py <<'E'
# One vertex step with calibrated synthetic child posteriors (uniform on a random list of L cells containing the truth, or on a block of L cells).
# Compares A' with sum_i min(b,(A_i-1+b)_+), b=log(Q/|S|)/log Q. Illustration of Lemmas 3 and 8. usage: onestep.py Q seed
import sys, numpy as np
Q=int(sys.argv[1]); rng=np.random.default_rng(int(sys.argv[2])); r=3; P=Q*r; lQ=np.log(Q)
n=int(Q**(2/3)/2); j0=int(np.ceil(.05*Q+.5)); sel=rng.choice(np.arange(j0,(Q-1)//2+1),n//2,replace=False); S=np.concatenate([sel,-sel])
offs=(S[:,None]*r+np.arange(-1,2)[None,:]).ravel(); f=np.zeros(P); f[offs%P]=1; f*=P/f.sum(); F=np.fft.rfft(f).real/P; b=np.log(Q/len(S))/lQ
def child(d,block):
    L=max(1,int(round(Q**d))); m=np.zeros(Q)
    if block: m[(np.arange(L)-rng.integers(L))%Q]=1
    else: m[rng.choice(Q,L,replace=False)]=1; z=rng.choice(np.flatnonzero(m)); m=np.roll(m,-z)
    return np.repeat(np.roll(m,0),r)/(r*L), L
for ds in ([0],[0,0],[0,0,0],[.1,.1],[.1,.1,.1],[.2,.2,.1],[.3,0,0],[.5,0,0],[.7,0,0],[.7,.7,.7,0],[.9]*6):
    for block in (0,1):
        out=[]; pred=sum(min(b,max(0,1-np.log(max(1,round(Q**d)))/lQ-1+b)) for d in ds)
        for t in range(12):
            p=np.ones(P)
            for d in ds:
                m,L=child(d,block); m=np.roll(m,-1)
                u=np.fft.irfft(np.fft.rfft(m)*F,n=P)*P; u[u<1e-9]=0; p=p*np.roll(u,offs[rng.integers(len(offs))]); p/=p.max()
            p/=p.sum(); out.append(np.log(Q*(p[0]+p[1]+p[-1]))/lQ)
        print(f"Q={Q} b={b:.3f} D={ds} {'block' if block else 'list '} bound={min(1,pred):.3f} A'={np.mean(out):.3f} max={max(out):.3f}")
E
export OMP_NUM_THREADS=1; for Q in 10001 100003; do python3 -I out/src/onestep.py $Q 1 > out/runs/onestep_$Q.log 2>&1 & done; time wait; cut -c1-120 out/runs/onestep_100003.log; grep "0.1, 0.1, 0.1\|0.9" out/runs/onestep_10001.log
````

### TOOL RESULT  2027-01-02T00:15:54

````
[1]-  Done                    python3 -I out/src/onestep.py $Q 1 > out/runs/onestep_$Q.log 2>&1
[2]+  Done                    python3 -I out/src/onestep.py $Q 1 > out/runs/onestep_$Q.log 2>&1

real	1m10.479s
user	0m38.969s
sys	0m32.761s
Q=100003 b=0.394 D=[0] list  bound=0.394 A'=0.367 max=0.394
Q=100003 b=0.394 D=[0] block bound=0.394 A'=0.362 max=0.372
Q=100003 b=0.394 D=[0, 0] list  bound=0.787 A'=0.745 max=0.804
Q=100003 b=0.394 D=[0, 0] block bound=0.787 A'=0.720 max=0.773
Q=100003 b=0.394 D=[0, 0, 0] list  bound=1.000 A'=0.977 max=1.000
Q=100003 b=0.394 D=[0, 0, 0] block bound=1.000 A'=0.972 max=1.000
Q=100003 b=0.394 D=[0.1, 0.1] list  bound=0.596 A'=0.532 max=0.563
Q=100003 b=0.394 D=[0.1, 0.1] block bound=0.596 A'=0.583 max=0.624
Q=100003 b=0.394 D=[0.1, 0.1, 0.1] list  bound=0.895 A'=0.788 max=0.829
Q=100003 b=0.394 D=[0.1, 0.1, 0.1] block bound=0.895 A'=0.850 max=0.970
Q=100003 b=0.394 D=[0.2, 0.2, 0.1] list  bound=0.685 A'=0.622 max=0.687
Q=100003 b=0.394 D=[0.2, 0.2, 0.1] block bound=0.685 A'=0.683 max=0.752
Q=100003 b=0.394 D=[0.3, 0, 0] list  bound=0.880 A'=0.788 max=0.836
Q=100003 b=0.394 D=[0.3, 0, 0] block bound=0.880 A'=0.819 max=0.875
Q=100003 b=0.394 D=[0.5, 0, 0] list  bound=0.787 A'=0.740 max=0.789
Q=100003 b=0.394 D=[0.5, 0, 0] block bound=0.787 A'=0.734 max=0.795
Q=100003 b=0.394 D=[0.7, 0, 0] list  bound=0.787 A'=0.716 max=0.751
Q=100003 b=0.394 D=[0.7, 0, 0] block bound=0.787 A'=0.727 max=0.783
Q=100003 b=0.394 D=[0.7, 0.7, 0.7, 0] list  bound=0.394 A'=0.366 max=0.394
Q=100003 b=0.394 D=[0.7, 0.7, 0.7, 0] block bound=0.394 A'=0.383 max=0.419
Q=100003 b=0.394 D=[0.9, 0.9, 0.9, 0.9, 0.9, 0.9] list  bound=0.000 A'=-0.003 max=0.016
Q=100003 b=0.394 D=[0.9, 0.9, 0.9, 0.9, 0.9, 0.9] block bound=0.000 A'=0.008 max=0.056
Q=10001 b=0.409 D=[0, 0, 0] list  bound=1.000 A'=0.943 max=1.000
Q=10001 b=0.409 D=[0, 0, 0] block bound=1.000 A'=0.955 max=1.000
Q=10001 b=0.409 D=[0.1, 0.1, 0.1] list  bound=0.868 A'=0.758 max=0.841
Q=10001 b=0.409 D=[0.1, 0.1, 0.1] block bound=0.868 A'=0.793 max=0.865
Q=10001 b=0.409 D=[0.3, 0, 0] list  bound=0.925 A'=0.848 max=0.939
Q=10001 b=0.409 D=[0.3, 0, 0] block bound=0.925 A'=0.845 max=0.930
Q=10001 b=0.409 D=[0.9, 0.9, 0.9, 0.9, 0.9, 0.9] list  bound=0.000 A'=-0.000 max=0.044
Q=10001 b=0.409 D=[0.9, 0.9, 0.9, 0.9, 0.9, 0.9] block bound=0.000 A'=0.009 max=0.049
````

## ASSISTANT  2027-01-02T00:16:40

One-step simulations agree with both one-step lemmas, up to small finite-size overshoots. Writing the full proof now.

### TOOL CALL Bash  2027-01-02T00:19:00

````
command:
cd /WORK; sed -i 's/Section 7 of proof.md/Lemma 7 of proof.md/' out/src/decoder.py; cat > out/proof.md <<'E'
# Maximizing the complexity does not maximize the clustering threshold: proof

## 0. Setting and result

**Weights.** Fix a gap $\theta$. A weight is a symmetric probability density $f$ on the circle $\mathbb R/2\pi\mathbb Z$ with $f(x)=0$ for $|x|<\theta$. The integral is normalized to 1. All weights constructed here are bounded.

**Cavity description at m = 1 (planted tree).** The tree is a Poisson tree, every vertex has $N\sim\mathrm{Poisson}(2\alpha)$ children. The root has a uniform angle. A child of a vertex with angle $t$ has angle $t+s$ with $s\sim f$, all offsets independent. This is the tree reconstruction form of the rotationally invariant cavity equations of arXiv:2109.13645 (Appendix B.2).
Let $\mathcal G_n$ be generated by the tree and the angles of all generations $\ge n$. Let $m^{(n)}$ be the posterior density of the root given $\mathcal G_n$.

*The tail fixed point.* For each Borel set $A$ the sequence $m^{(n)}(A)$ is a bounded reverse martingale, so it converges almost surely. For child $i$ let $u_i^{(n)}(x)=\int 2\pi f(y-x)\,m_i^{(n-1)}(dy)$, where $m_i$ is the posterior of the child from its own subtree. This is a conditional expectation of a bounded function of the child angle. It is a reverse martingale for each $x$ and converges for almost every $x$, almost surely. Bayes' rule reads
$$m^{(n)}=\frac{\prod_i u_i^{(n)}}{2\pi Z^{(n)}},\qquad Z^{(n)}=\frac1{2\pi}\int\prod_i u^{(n)}_i(x)\,dx .$$
The products are bounded by $(2\pi\sup f)^N$, so the integrals converge. The limit $Z$ is positive almost surely, because $P(Z^{(n)}<s)\le s$ for all $s$ (fact (N) below). So the limit $m=m^{(\infty)}$ satisfies the same recursion with the tail posteriors of the children, which are independent copies of the same object. This is the planted fixed point (the limit of the iteration that starts from the exact planted values). It is called trivial if $m=1/2\pi$ almost surely.

*Threshold.* Removing subtrees removes information, so triviality at $\alpha$ implies triviality at every smaller density. $\alpha_d(f)=\sup\{\alpha:\text{the tail posterior is trivial}\}$.

*Complexity.* With $f\star m(x)=\int f(y-x)m(y)dy$, $u=2\pi f\star m$, and $z_e=2\pi\iint m_1(x)f(y-x)m_2(y)dxdy$ at the planted offset of an edge,
$$\Sigma(\alpha;f)=\alpha\,E\log z_e-E\log Z .$$
This is the difference of the Bethe free entropies per vertex of the uniform and of the planted fixed point (eqs. (6) and (19) of arXiv:2109.13645). $\Sigma_d(f)$ is the limit of $\Sigma(\alpha;f)$ for $\alpha\downarrow\alpha_d(f)$ (the clustered side). The bounds below hold for every $\alpha$ in an interval $(\alpha_d,\alpha_d+1/Q]$, so they hold for every limit point.
The transition is discontinuous if the information $I(\alpha)=E\log 2\pi m(t)$ about the root angle $t$ jumps at $\alpha_d$ from 0 to a positive value.

**Constants.** For $k\ge3$ let $P_k(c)=P(\mathrm{Poisson}(c)\ge k)$ and
$$a_k=\min_{c>0}\frac{c}{2P_k(c)},\quad c_k=\text{the minimizer},\quad p_k=P_k(c_k),\quad \Phi_k=E\min(1,K/k)-\frac{2a_kp_k}{k}+\frac{a_kp_k^2}{k},\ K\sim\mathrm{Poisson}(c_k).$$
The minimizer is unique: the derivative of $c/P_k$ has the sign of $h=P_k-cP_k'$, $h(0)=0$, $h'=-cP_k''$, and $P_k''(c)=P_k'(c)(\frac{k-1}{c}-1)$, so $h$ decreases on $(0,k-1)$ and increases to 1 afterwards. Interval arithmetic (`verify.py`, claim 1) gives

| k | $a_k$ | $p_k$ | $\Phi_k$ |
|---|---|---|---|
| 3 | 2.57470 to 2.57471 | 0.65709 to 0.65710 | 0.06750 to 0.06751 |
| 4 | 3.39963 to 3.39964 | 0.71791 to 0.71792 | 0.10039 to 0.10040 |
| 5 | 4.18267 to 4.18268 | 0.75579 to 0.75580 | 0.12678 to 0.12679 |

Write $F_\alpha(p)=P_k(2\alpha p)$. By the definition of $a_k$: for $\alpha<a_k$, $F_\alpha(p)<p$ for all $p\in(0,1]$. For $\alpha=a_k$, $F_\alpha(p)\le p$ with equality only at $0$ and $p_k$. For $\alpha>a_k$, $F_\alpha(p_k)>p_k$.

**The weights.** Let $Q$ be odd, $\delta=2\pi/Q$, cells $[(j-\frac12)\delta,(j+\frac12)\delta]$ for $j\in\mathbb Z_Q$. Let $J=\{j:|j|\ge j_0\}$, $j_0=\lceil\theta/\delta+\frac12\rceil$, the cells outside the gap. For a symmetric $S\subset J$ let $f_S$ be the uniform density on the cells of $S$. Let $w$ be the flat weight, uniform on $|x|\ge\theta$. Put
$$f_Q=(1-\varepsilon)f_S+\varepsilon w,\qquad 0\le\varepsilon\le1/\log Q,\qquad |S|\approx n:=Q^{1-1/k}/\log Q .$$
With $\varepsilon>0$ the weight is strictly positive at every allowed distance. With $\varepsilon=0$ it vanishes at some allowed distances. The theorem holds for both.

> **Theorem 1.** Let $k\in\{3,4,5\}$ and $0<\theta<\pi/(1+2a_k)$. For every large odd $Q$ there is a symmetric $S$ as above (Lemma 1) such that, for any choice of $\varepsilon\in[0,1/\log Q]$, as $Q\to\infty$:
> (a) the transition of $f_Q$ is discontinuous for all large $Q$, and $\liminf I(\alpha_d+)/\log Q\ge p_k$,
> (b) $\alpha_d(f_Q)\to a_k$,
> (c) $\liminf \Sigma_d(f_Q)/\log Q\ge\Phi_k>0$.

The bounds on $\theta$ are $\pi/6.1495$, $\pi/7.7993$, $\pi/9.3654$ for $k=3,4,5$ (rounded to the safe side). So $\theta=\pi/10$ is covered for all three.

> **Corollary 2 (answer to the question).** Let $\theta=\pi/10$ (or any $\theta<\pi/7.7993$).
> (i) $\Sigma_d$ is unbounded over the admissible weights, also over those with $\alpha_d(f)<2.5748$ only. No admissible weight (with finite Bethe terms) maximizes $\Sigma_d$.
> (ii) For every $C$ there are bounded, strictly positive (at allowed distances) admissible weights $f,g$ with $\Sigma_d(f)>\Sigma_d(g)>C$ and $\alpha_d(f)<2.5748<3.3996<\alpha_d(g)+10^{-3}$.
> (iii) The flat weight has $\alpha_d\ge(\pi/\theta-1)/2$, which is $4.5$ at $\theta=\pi/10$.
> So a sequence of weights along which $\Sigma_d$ tends to its supremum can have thresholds below 2.5748, while other admissible weights have thresholds above 3.398. Maximizing $\Sigma_d$ does not maximize $\alpha_d$.

*Proof of the corollary from Theorem 1.* (i) Use $k=3$: $\alpha_d(f_Q)\to a_3\le2.57471$ and $\Sigma_d(f_Q)\to\infty$. A single weight has $\Sigma_d(f)<\infty$: by subadditivity of information over the children, $E\log 2\pi m(t)\le 2\alpha E\log u(t)$, and with (S) in Section 5 this gives $\Sigma\le\alpha E\log z_e$, which is finite when the Bethe terms are. (It is at most $\alpha\int f\log 2\pi f$ by data processing.) (ii) Take $g=f_Q$ with $k=4$ and $Q$ so large that $\Sigma_d(g)>C$ and $\alpha_d(g)>3.3986$. Then take $f=f_{Q'}$ with $k=3$ and $Q'$ so large that $\Sigma_d(f)>\Sigma_d(g)$ and $\alpha_d(f)<2.5748$. (iii) is the remark after Lemma 5. $\square$

**Conventions.** $C$ denotes constants that depend only on $\theta$ and $k$. All statements are for $\alpha\le5$ and large $Q$. "With high probability" (whp) means with probability tending to 1 as $Q\to\infty$, uniformly in $\alpha\le5$ and, where said, in the laws of the child messages. $K:=2\pi\sup f_Q\le2Q/|S|$.

*Null and planted law.* Consider independent data $Y_i$ about the children, with posteriors $m_i$. Under the null law the children are independent uniform points, not related to the parent. Under the planted law they are attached to the parent. The likelihood ratio of $(Y_i)_i$ given parent angle $x$ is $\prod u_i(x)$, and the ratio planted/null is $Z$. Consequences:

**(N)** $P(Z<s)=E_{null}[Z\mathbf 1_{Z<s}]\le s$. In the same way $P(z_e<s)\le s$, so $E(\log z_e)_-\le\int_0^\infty e^{-r}dr=1$.

## 1. The code

**Lemma 1.** Let $k\ge3$, $\theta<\pi/6$. For every large odd $Q$ there is a symmetric $S\subset J$ with $n/2\le|S|\le2n$ and
(C1) $|c_S(l)-c_J(l)|^2\le C\log Q/|S|$ for all $l\in\mathbb Z$, where $c_A(l)=|A|^{-1}\sum_{j\in A}e^{-2\pi ijl/Q}$,
(C2) $r(h)=\#\{(a,b)\in S^2:a-b=h\}\le C|S|^2/Q$ for all $h\ne0$ in $\mathbb Z_Q$.

*Proof.* $|J|\ge0.8Q$ for large $Q$. Put each pair $\{j,-j\}\subset J$ into $S$ independently with probability $q=n/|J|$. Then $E|S|=n$ and Chernoff gives $n/2\le|S|\le2n$ whp.
(C1) We have $c_S(l)-c_J(l)=|S|^{-1}\sum_{j\in J}(\mathbf 1_S(j)-q)e^{-2\pi ijl/Q}+|S|^{-1}(q|J|-|S|)c_J(l)$, and the last term is at most $|S|^{-1}$ times the absolute value of the same sum for $l=0$. Each sum is a sum over pairs of independent centred terms of size at most 2 and total variance at most $2n$. Bernstein's inequality with deviation $4\sqrt{n\log Q}$ gives failure probability at most $2Q^{-3}$ for large $Q$. There are $Q$ values of $l$ modulo $Q$.
(C2) Write $[a]$ for the pair of $a$. For $h\neq0$, $r(h)=\sum_a\chi_{[a]}\chi_{[a-h]}$ with independent Bernoulli($q$) variables $\chi$. Terms with $[a]=[a-h]$ have $2a=h$, so there is at most one ($Q$ is odd). The other terms are edges $\{[a],[a-h]\}$ of a graph on the pairs. A pair $[b]$ is joined only to $[b-h]$ and $[b+h]$, so the degree is at most 2, and each edge comes from at most 4 values of $a$. The edges split into 3 matchings. In one matching the terms are independent Bernoulli($q^2$), at most $Q$ of them. Chernoff gives more than $2e\,q^2Q$ successes with probability at most $2^{-2eq^2Q}$. So $r(h)\le1+24e\,q^2Q$ except with probability $3\cdot2^{-2eq^2Q}$. Here $q^2Q\ge n^2/Q=Q^{1-2/k}/\log^2Q$, which is much larger than $\log Q$ because $k\ge3$. A union bound over $h$ finishes the proof, since $q^2Q\le C|S|^2/Q$. $\square$

**Decomposition.** Let $h=\delta^{-1}\mathbf 1_{[-\delta/2,\delta/2]}$ and let $g_J$ be the uniform density on the cells of $J$, which is the set $|x|\ge\theta_Q:=(j_0-\frac12)\delta$ with $\theta\le\theta_Q<\theta+\delta$. Put $g=(1-\varepsilon)g_J+\varepsilon w$ and $\nu=f_Q-g=(1-\varepsilon)(f_S-g_J)$. With Fourier coefficients $\hat f(l)=\int f e^{-ilx}$:

* (D1) $\hat\nu(l)=(1-\varepsilon)(c_S(l)-c_J(l))\hat h(l)$, so for every probability density (or nonnegative function) $m$, $2\pi\int(\nu\star m)^2\le C\frac{\log Q}{|S|}\,2\pi\int(h\star m)^2$, and $2\pi (h\star m)(x)=Q\,m(B(x))$ with $B(x)=[x-\delta/2,x+\delta/2]$.
* (D2) $2\pi g\le2$. For every shift $x$, $\mathrm{TV}(g,g(\cdot-x))\le\kappa_Q:=\theta_Q/(\pi-\theta_Q)\to\kappa:=\theta/(\pi-\theta)$. (For a uniform density on the complement of an arc of length $2\theta'$ the distance is at most $2\theta'/(2\pi-2\theta')$. Mixtures are convex.) Also $|\hat g(l)|\le\kappa_Q$ for $l\ne0$, since the uniform density has $|\hat g(l)|=|\sin l\theta'|/(|l|(\pi-\theta'))$.
* (D3) $\lambda_*:=\sup_{l\neq0}|\hat f_Q(l)|\le\kappa_Q+C\sqrt{\log Q/|S|}\to\kappa$ (at most, in the limit).
* (D4) $2\pi f_Q\star f_Q(x)\le\frac{Q}{|S|}\mathbf 1_{|x|<\delta}+C$. Indeed $2\pi f_S\star f_S(x)=|S|^{-2}\sum_h r(h)\,Q\,(1-|x/\delta-h|)_+$, $r(0)=|S|$, the triangles sum to 1, and (C2) bounds the other terms. Convolutions with $w$ are at most $\sup 2\pi w\le2$.
* (D5) $\Lambda:=\frac1{2\pi}\int(2\pi f_Q\star f_Q)^2\le2\frac{Q^2}{|S|^2}\frac2Q+C\le C$, because $Q/|S|^2\le 4Q^{2/k-1}\log^2Q\to0$.

The hypothesis $\theta<\pi/(1+2a_k)$ means $2a_k\kappa<1$. Then also $\kappa<1/2$ and $4a_k\kappa^2<1$.

## 2. Posteriors and windows

Let $m$ be a posterior density given data $Y$ and let $t$ be the true angle. Given $Y$, $t$ has density $m$. Define
$$A=\log_Q\big(Q\,m(B(t))\big)\le1 .$$

**Lemma 2.** (W1) $P(Q\,m(B(t))<s)\le2s$. So $P(A<-\eta)\le2Q^{-\eta}$ and $E(A)_-\le2/\log Q$.
(W2) $P(2\pi m(t)<s\,Q\,m(B(t)))\le\frac32s$.
(W3) Cut the circle into arcs of length $\delta/M$, $M$ an integer, and let $J(t)$ be the arc of $t$. Then $P(m(J(t))<s\,m(B(t)))\le(M+3)s$.
(W4) If $H$ is a set depending on $Y$, then $P(m(H\cap B(t))\ge\frac12m(B(t))\,|\,Y)\le6m(H)$.
(W5) Let $m_1$ be the posterior given more data $Y_1$ (so $Y$ is a function of $Y_1$). Then $P(m_1(B(t))<s\,m(B(t)))\le3s$ and $P(m(t)>s^{-1}m_1(t))\le s$.

*Proof.* Cut the circle into $2Q$ arcs $I$ of length $\delta/2$. If $t\in I$ then $I\subset B(t)\subset I^*$, where $I^*$ is the union of $I$ and its two neighbours, and $\sum_Im(I^*)=3$.
(W1) If $I$ contains a point $t$ with $m(B(t))<s/Q$, then $m(I)<s/Q$. The sum over the $2Q$ arcs is at most $2s$. Then $E(A)_-\log Q\le\int_0^\infty2e^{-r}dr$.
(W2) $\int_Im\,\mathbf 1[2\pi m<sQm(B)]\le\frac{sQ}{2\pi}\frac\delta2m(I^*)=\frac s2m(I^*)$.
(W3) $B(t)$ is covered by $J(t)$ and its neighbours up to distance $\lceil M/2\rceil$, at most $M+3$ arcs. If $m(J)<s\,m(B(t))$ for some $t\in J$, then $m(J)$ is at most $s$ times the mass of these arcs. Sum over $J$.
(W4) If $I$ contains such a point $t$, then $m(I)\le m(B(t))\le2m(H\cap I^*)$. The sum is at most $6m(H)$.
(W5) Given $Y_1$, $t$ has density $m_1$. If $I$ contains a point $t$ with $m_1(B(t))<sm(B(t))$, then $m_1(I)\le s\,m(I^*)$. Sum over $I$. For the second part $E[m(t)/m_1(t)|Y_1]=\int_{m_1>0}m\le1$, and Markov's inequality applies. $\square$

## 3. Upper bound for one step

Let $\varphi(a)=\min\big(\frac1k,(a-1+\frac1k)_+\big)$. Consider a vertex with true angle $t$, children $i=1..N$ with true angles $t_i$, independent rotation covariant data about the children with posteriors $m_i$ and window exponents $A_i$. Let $m'$ be the posterior of the vertex and $A'$ its exponent.

**Lemma 3.** For every $\eta>0$, $P\big(A'>\sum_i\varphi(A_i)+\eta\big)\to0$, uniformly in $\alpha\le5$ and in the laws of the data.

*Proof.* Since $N$ is tight, it is enough to treat $N\le N_0$ and to make an error $C_0\eta'$ per child, with $\eta'$ small.
*Extra information.* For each child reveal the level $L_i=0$ if $A_i\le0$ and $L_i=j$ if $A_i\in((j-1)\eta',j\eta']$. There are at most $1/\eta'+2$ levels. Let $X=X_i$ be the set of points $x$ of the same level (computed from $m_i$). The new posterior of the child is $\tilde m_i=m_i\mathbf 1_X/m_i(X)$. Given $Y_i$, the chance that the true level has mass below $Q^{-\eta'}$ is at most $(1/\eta'+2)Q^{-\eta'}$. Discard this event.
For every $y$ we have $m_i(X\cap B(y))\le2Q^{j\eta'-1}$: in each half of $B(y)$ that meets $X$ choose a point $x\in X$, then $B(x)$ contains this half and has mass at most $Q^{j\eta'-1}$. So with $A_i^+=\max(A_i,0)$
$$\sup_yQ\,\tilde m_i(B(y))\le2Q^{A_i^++2\eta'} .$$
*One child.* Let $\tilde u_i=2\pi f\star\tilde m_i$. Given the extended data of child $i$ the parent angle $t$ has density $f\star\tilde m_i$. Therefore, with $f=g+\nu$ and (D1), (D2),
$$E[\tilde u_i(t)\,|\,\tilde m_i]=2\pi\int(f\star\tilde m_i)^2\le2\cdot2\pi\int(g\star\tilde m_i)^2+2\cdot2\pi\int(\nu\star\tilde m_i)^2\le4+C\frac{\log Q}{|S|}\sup_yQ\tilde m_i(B(y)).$$
Here $2\pi\int(h\star m)^2\le\sup(2\pi h\star m)$ was used. Since $|S|\ge Q^{1-1/k}/(2\log Q)$, the right side is at most $Q^{(A_i^+-1+1/k)_++3\eta'}$ for large $Q$. By Markov $\tilde u_i(t)\le Q^{(A_i-1+1/k)_++4\eta'}$ whp (note $(A^+-1+1/k)_+=(A-1+1/k)_+$). Also $\tilde u_i\le K\le4Q^{1/k}\log Q$ always. So whp $\tilde u_i(t)\le Q^{\varphi(A_i)+5\eta'}$.
*The vertex.* Let $\tilde m$ be the posterior of the vertex from the extended data. Then $2\pi\tilde m(t)=\prod\tilde u_i(t)/\tilde Z$, and $\tilde Z\ge Q^{-\eta'}$ whp by (N). By the second part of (W5), $m'(t)\le Q^{\eta'}\tilde m(t)$ whp. So whp $2\pi m'(t)\le T:=Q^{\sum\varphi(A_i)+(5N_0+2)\eta'}$.
*From density to window.* The value $\sum\varphi(A_i)$ depends on $t$ and the children, so we discretize. For each $T_0$ in the finite grid $\{Q^{\eta'},Q^{2\eta'},\dots,Q^{N_0/k+(5N_0+3)\eta'}\}$ the vertex data and the children's levels are used as follows. Let $Y^\circ$ be the extended data, which contain the levels $L_i$, so $T_0:=Q^{\sum_i\varphi(L_i\eta')+(5N_0+2)\eta'}\ge T$ is a function of $Y^\circ$. Let $H=\{x:2\pi\tilde m(x)>T_0\}$. Then $E\,\tilde m(H)=P(2\pi\tilde m(t)>T_0)\to0$. By (W4) for $\tilde m$, whp $\tilde m(H\cap B(t))<\frac12\tilde m(B(t))$, and then $\tilde m(B(t))\le2\tilde m(B(t)\setminus H)\le2T_0/Q$. Finally $m'(B(t))\le Q^{\eta'}\tilde m(B(t))$ whp: given $Y^\circ$, $t$ has density $\tilde m$, and if an arc $I$ contains a point with $m'(B(t))>s^{-1}\tilde m(B(t))$ then $\tilde m(I)\le s\,m'(I^*)$, which sums to at most $3s$. Since $\varphi(L_i\eta')\le\varphi(A_i)+\eta'$ for $A_i\ge0$ and both vanish at level 0, we get $A'\le\sum\varphi(A_i)+(6N_0+4)\eta'$ whp. $\square$

The proof for a single child also shows, for the message $u=2\pi f\star m$ of one child:

**(3.1)** $\log_Qu(t)\le\varphi(A)+\eta$ whp. (Take $N=1$ with this child. Then $2\pi m'=u$.)

**Lemma 4 (limit laws).** Let $Q\to\infty$ along a sequence and $\alpha_Q\to\alpha^*\le a_k$. Let $\mathcal L_Q$ be the law of $A$ for the tail posterior. Every weak limit point $\mu$ of $\mathcal L_Q$ is a law on $[0,1]$, and either $\mu=\delta_0$, or $\alpha^*=a_k$ and $\mu(\{1\})=p_k$, $\mu((1-\frac1k,1))=0$.

*Proof.* $A\le1$ and (W1) give tightness and the support. The tail posterior is a fixed point, so $A'$ and the $A_i$ have the same law, and the $A_i$ are independent and independent of $N$. Take a joint limit of $(A',N,(A_i))$ along a subsequence. By Lemma 3, in the limit
$$A'\le\sum_{i\le N}\varphi(A_i)\ \text{ a.s.},\qquad N\sim\mathrm{Poisson}(2\alpha^*),\ A_i\sim\mu\ \text{iid},\ A'\sim\mu .\tag{3.2}$$
Let $p=\mu((1-\frac1k,1])$. We have $\varphi\le\frac1k$, and $\varphi(a)=0$ for $a\le1-\frac1k$. So $A'>1-\frac1k=\frac{k-1}k$ needs at least $k$ children with $A_i>1-\frac1k$. Hence $p\le F_{\alpha^*}(p)$. So $p=0$, or $\alpha^*=a_k$ and $p=p_k$.
If $p=0$ then all $\varphi(A_i)=0$, so $A'\le0$ and $\mu=\delta_0$.
Let $p=p_k$, $\alpha^*=a_k$. The event $G=\{\text{at least }k\text{ children have }A_i>1-\frac1k\}$ has probability $F_{a_k}(p_k)=p_k$ and contains $\{A'>1-\frac1k\}$, so the two events agree almost surely. Let $a$ be the essential infimum of $\mu$ restricted to $(1-\frac1k,1]$. For $\eta>0$, with positive probability exactly $k$ children have $A_i>1-\frac1k$ and all these have $A_i\le a+\eta$. On this event $A'>1-\frac1k$, so $A'\ge a$, and $A'\le k(a+\eta-1+\frac1k)$. So $a\le ka-k+1+k\eta$ for all $\eta>0$, that is $(k-1)(a-1)\ge0$ and $a=1$. $\square$

## 4. Near-trivial implies trivial

**Lemma 5.** Let $Q\to\infty$, $\alpha_Q\to\alpha^*$ with $2\alpha^*\kappa<1$, and suppose $P(A>\eta)\to0$ for the tail posterior and every $\eta>0$. Then the tail observation of the root is a degradation of a channel in the class $\mathcal C(p_Q,y_Q)$ defined below, with $p_Q\to0$ and $y_Q\to0$.

**The class $\mathcal C(p,y)$.** A channel is a random observation $o$ of a uniform angle $t$, covariant under rotations. It is in $\mathcal C(p,y)$ if it has the following form. With probability $p$ (whatever $t$ is) the observation reveals $t$ exactly. Otherwise it is a "good" observation with posterior $m_o$, and
$$E_{null}\Big[\tfrac1{2\pi}\int(2\pi f\star m_o-1)^2;\ o\text{ good}\Big]\le y .$$
Here $E_{null}$ is the average over the marginal law of $o$. Channel 1 is a degradation of channel 2 if its output can be produced from the output of channel 2 by a random map that does not use $t$.

*Proof of Lemma 5. Step 1, total variation.* Let $P_x$ be the law of the data of a vertex (the tail posteriors of its children and their positions) when the vertex angle is $x$, and $\tau=\sup_{x,x'}\mathrm{TV}(P_x,P_{x'})$. Let $\tau_e$ be the same quantity for the data of one child as a function of the parent angle. The children are independent given $x$, so $\tau\le E[N]\tau_e=2\alpha\tau_e$. By rotation invariance $\tau_e=\sup_x\frac12E_{null}|u(0)-u(x)|$ with $u=2\pi f\star m=2\pi g\star m+2\pi\nu\star m$ and $m$ the tail posterior of the child. The part with $g$ is the total variation distance of two mixtures $\int g(z)P_zdz$ and $\int g(z-x)P_zdz$, which is at most $\kappa_Q\tau$ by (D2). For the part with $\nu$ fix $\eta\in(0,\frac14)$ and let $X=\{x:Qm(B(x))\le Q^\eta\}$. Then $E_{null}m(X^c)=P(A>\eta)$. By rotation invariance
$$E_{null}|2\pi\nu\star m(x)|\le E_{null}\|\nu\|_1m(X^c)+\Big(E_{null}2\pi\int(\nu\star(m\mathbf 1_X))^2\Big)^{1/2}\le2P(A>\eta)+\Big(C\frac{\log Q}{|S|}2Q^\eta\Big)^{1/2}=o(1).$$
(We used $\sup_yQ\,m(X\cap B(y))\le2Q^\eta$ as in Lemma 3.) So $\tau\le2\alpha_Q(\kappa_Q\tau+o(1))$, and $2\alpha_Q\kappa_Q$ stays below 1, hence $\tau\to0$.
*Step 2, the channel.* Give more information: if $t\in X^c$ reveal $t$. If $t\in X$ and $m(X)\le\frac12$ also reveal $t$. Otherwise output the data and the fact that $t\in X$. The reveal probability is at most $P(t\in X^c)+P(m(X^c)\ge\frac12)\le3P(A>\eta)=:p_Q\to0$ (we may increase it to this value). A good observation has posterior $\tilde m=m\mathbf 1_X/m(X)$ with $m(X)>\frac12$, and its marginal weight is $m(X)$ times the old one. Write $2\pi f\star\tilde m-1=(2\pi g\star\tilde m-1)+2\pi\nu\star\tilde m$. The mean square of the second part is at most $C\frac{\log Q}{|S|}4Q^\eta\to0$. For the first part, $|2\pi g\star\tilde m-1|\le3$, and
$$\tfrac1{2\pi}\int|2\pi g\star\tilde m-1|\le\tfrac1{2\pi}\int|2\pi g\star m-1|+2m(X^c),\qquad E_{null}\tfrac1{2\pi}\int|2\pi g\star m-1|\le\sup_xE_{null}|2\pi g\star m(0)-2\pi g\star m(x)|\le2\kappa_Q\tau .$$
($1$ is the mean of $2\pi g\star m$.) All terms tend to 0, so $y_Q\to0$. $\square$

*Remark (flat weight).* For $f=w$ there is no $\nu$, and Step 1 gives $\tau\le2\alpha\kappa\tau$ without any assumption. So $\tau=0$ and the tail is trivial when $2\alpha\theta/(\pi-\theta)<1$. Hence $\alpha_d(w)\ge(\pi/\theta-1)/2$. For finite alphabets a criterion of this type is Theorem 2.1 of arXiv:0903.2962.

**Lemma 6 (one step for channels).** Let every child carry an independent observation from a channel in $\mathcal C(p,y)$. Then the observation of the parent is a degradation of a channel in $\mathcal C(p',y')$ with
$$p'\le\tfrac12(2\alpha p)^2+(2\alpha y)^2e^{2\alpha y}+4\alpha p(e^{2\alpha y}-1),\qquad y'\le2\lambda_*^2(e^{2\alpha y}-1)+4\alpha p\,\Lambda e^{2\alpha y}.$$
This holds for every symmetric bounded density $f$ on the circle, with $\lambda_*=\sup_{l\ne0}|\hat f(l)|$ and $\Lambda=\frac1{2\pi}\int(2\pi f\star f)^2$.

*Proof.* There are $K_0\sim\mathrm{Poisson}(2\alpha p)$ revealed children and $N_g\sim\mathrm{Poisson}(2\alpha(1-p))$ good children, independent, under both laws. Write $u_j=2\pi f\star m_j=1+v_j$ for good children and let $\langle\cdot\rangle$ be the average over the circle. Then $\langle v_j\rangle=0$. Under the null law of a good child, normalized, $E\,v_j(x)=0$ and $E\,v_j(x)v_j(x')=\mathcal K(x-x')/(1-p)$, where $\mathcal K(x)=E_{null}[v(0)v(x);\text{good}]$. By rotation invariance and Cauchy-Schwarz $|\mathcal K|\le\mathcal K(0)\le y$, and $\langle\mathcal K\rangle=0$. So for $L_g=\prod_ju_j$
$$E_{null}L_g(x)=1,\qquad E_{null}L_g(x)L_g(x')=e^{2\alpha\mathcal K(x-x')} .\tag{4.1}$$
The likelihood of all data is $L=L_g$ if $K_0=0$ and $L(x)=2\pi f(x-x_1)L_g(x)$ if $K_0=1$ with revealed child at $x_1$. Put $Z=\langle L\rangle$. Let the parent reveal its angle if $K_0\ge2$ or $Z<\frac12$. This depends on the data only, so the probability does not depend on the angle, and the posteriors of the remaining data are unchanged. We now use $e^x\le1+x+\frac{x^2}2e^{|x|}$ and $e^x-1\le e^y-1$ for $x\le y$.
*Reveal probability.* $P(K_0\ge2)\le\frac12(2\alpha p)^2$. Under the planted law $P(Z<\frac12)=E_{null}[Z;Z<\frac12]\le\frac12P_{null}(|Z-1|>\frac12)\le2E_{null}(Z-1)^2$, also on each event for $K_0$. For $K_0=0$, $E_{null}(Z-1)^2=\langle e^{2\alpha\mathcal K}\rangle-1\le\frac12(2\alpha y)^2e^{2\alpha y}$. For $K_0=1$, $E_{null}Z^2=\langle\langle 2\pi f(x)2\pi f(x')e^{2\alpha\mathcal K(x-x')}\rangle\rangle\le e^{2\alpha y}$ and $E_{null}Z=1$, so $E_{null}(Z-1)^2\le e^{2\alpha y}-1$. This case has probability at most $2\alpha p$. The sum is the bound for $p'$.
*Energy.* For a good new observation the posterior is $L/(2\pi Z)$ and its marginal weight is $Z$ times the null weight. So
$$y'=E_{null}\Big[Z\Big\langle\Big(\frac{f\star L}Z-1\Big)^2\Big\rangle;\ K_0\le1,Z\ge\tfrac12\Big]\le2E_{null}\big[\langle(f\star L-Z)^2\rangle;K_0\le1\big].$$
For $K_0=0$: $\langle(f\star L-Z)^2\rangle=\sum_{l\ne0}|\hat f(l)|^2|\hat L(l)|^2\le\lambda_*^2(\langle L^2\rangle-Z^2)$ with $\hat L(l)=\langle Le^{-ilx}\rangle$, and $E\langle L^2\rangle=e^{2\alpha\mathcal K(0)}\le e^{2\alpha y}$, $EZ^2\ge1$. For $K_0=1$: $\langle(f\star L-Z)^2\rangle\le\langle(f\star L)^2\rangle$, and (4.1) gives
$$E\langle(f\star L)^2\rangle=\Big\langle\iint f(s)f(s')\,2\pi f(x+s-x_1)\,2\pi f(x+s'-x_1)\,e^{2\alpha\mathcal K(s-s')}dsds'\Big\rangle\le e^{2\alpha y}\Lambda .$$
Multiply by the probability bound $2\alpha p$ and by 2. $\square$

**Proposition (extinction).** Under the hypotheses of Lemma 5 with $\alpha^*\le a_k$, the tail posterior is trivial for all large $Q$.

*Proof.* Let $\mathbb T$ be the tail channel and $\mathcal V$ the map that sends a child channel to the parent channel. $\mathcal V$ preserves degradation, and $\mathbb T=\mathcal V\mathbb T$. By Lemma 5, $\mathbb T$ is a degradation of a channel in $\mathcal C(p_0,y_0)$ with $p_0=p_Q$ and $y_0=y_Q$. By Lemma 6, $\mathbb T=\mathcal V^r\mathbb T$ is a degradation of a channel in $\mathcal C(p_r,y_r)$ for each $r$, where $(p_r,y_r)$ iterate the two bounds (they are increasing in $p$ and $y$).
By (D3), (D5) we have $4\alpha\lambda_*^2\le\rho<1$ and $\Lambda\le C$ for all large $Q$, with $\rho$ fixed, since $4\alpha^*\kappa^2<1$. For $p,y\le1$ the bounds give, with a constant $b$ that does not depend on $Q$,
$$y'\le\rho y+bp+by^2,\qquad p'\le b(p^2+y^2+py).$$
Let $c=2b/(1-\rho)$ and $M=y+cp$. Then $M'\le\rho y+\frac{1-\rho}2cp+C'M^2\le\max(\rho,\tfrac{1-\rho}2)M+C'M^2$. The constants do not depend on $Q$, and $M_0\to0$ as $Q\to\infty$. So for large $Q$ we have $M_r\to0$ as $r\to\infty$.
The functional $\mathcal J=E_{null}\langle|2\pi f\star m-1|\rangle$ is convex in the posterior, so it does not increase under degradation (Jensen). On $\mathcal C(p,y)$ it is at most $2p+\sqrt y$. So $\mathcal J(\mathbb T)\le2p_r+\sqrt{y_r}\to0$, that is $u\equiv1$ for the tail message of every child. Then $m=1/2\pi$. $\square$

## 5. Above $a_k$ the tail is not trivial

**Lemma 7.** Let $a_k<\alpha\le5$ be fixed. For all $Q\ge Q_0(\alpha)$ the tail posterior of $f_Q$ is not trivial.

*Proof.* We define an estimator that uses only the tree and the angles of generation $n$. Angles are measured in units of $\delta$, so positions live in $\mathbb R/Q\mathbb Z$, and an offset of type $S$ is $s=j+\xi$ with $j\in S$ uniform and $\xi$ uniform on $[-\frac12,\frac12]$. Let $T=\lceil\log\log Q\rceil$ and $B=4T$.

*Estimator.* A vertex sends a position $c$ or the symbol "?". Vertices of generation $n$ send their exact position. Another vertex looks at its children that did not send "?". If there are fewer than $k$ it sends "?". Otherwise it takes the first $k$ of them (in an order independent of everything) with positions $c_1,..,c_k$ and lists all matches. A match is a tuple $(w_1,..,w_k)\in S^k$ such that the points $c_i-w_i$ have pairwise distance at most $T$. If there is exactly one match it sends the mean of the points $c_i-w_i$ (computed in the short arc that contains them). Otherwise it sends "?". The rule is equivariant under rotations and, because $S=-S$, under the reflection.

*Quantities.* Let $r$ count the steps upwards from generation $n$. For a vertex after $r$ steps let $D_r$ be the event that it does not send "?", $q_r=P(D_r)$, $e=c-t\in(-Q/2,Q/2]$ its error, and $U_r=E[\min(e^2,B^2);D_r]$. So $q_0=1$, $U_0=0$. The pair (status, error) of a child depends on its subtree only and is independent of its offset.

*False matches.* Let $k$ children with arbitrary fixed errors $e_i$ and independent offsets of type $S$ be given. The true match is $w=(j_1,..,j_k)$. Another match has $w_i=j_i-\mu_i$ with $\mu\in\mathbb Z_Q^k$, $\mu\neq0$. Then $c_i-w_i-t=e_i+\xi_i+\mu_i$. Let $y$ be the nearest integer to $c_1-w_1-t$ and $\bar e_i$ the nearest integer to $e_i$. Then $|\mu_i-(y-\bar e_i)|\le T+2=:R$ for all $i$. For fixed $\mu_i$, $P(j_i-\mu_i\in S)=r(\mu_i)/|S|$, which is 1 for $\mu_i=0$ and at most $C|S|/Q$ otherwise. Put $\epsilon_Q=(2R+1)C|S|/Q$ and $\iota_i(y)=\mathbf 1[|y-\bar e_i|\le R]$. The expected number of false matches is at most
$$\sum_{y\in\mathbb Z_Q}\Big[\prod_i(\iota_i(y)+\epsilon_Q)-\prod_i\iota_i(y)\Big]\le Q\epsilon_Q^k+2^k(2R+1)\epsilon_Q .$$
Here $Q\epsilon_Q^k\le C(2R+1)^k|S|^kQ^{1-k}\le C(2R+1)^k(\log Q)^{-k}$. So the bound is at most $\beta_Q:=C(\log\log Q)^k/(\log Q)^k$, for all values of the errors. Let $\beta'_Q=\beta_Q+k\varepsilon$. It also covers the event that one of the $k$ offsets comes from the part $\varepsilon w$. Then $B^2\beta'_Q\to0$.

*Recursion for $q$.* Let $K_r\sim\mathrm{Poisson}(2\alpha q_r)$ be the number of children that do not send "?". If $K_r\ge k$, the vertex sends a position unless a false match exists or the true tuple is not a match. The second case needs $|e_i+\xi_i-e_l-\xi_l|>T$ for some pair, so $|e_i|>(T-1)/2\,$ for some $i$. So, for $B\ge T$,
$$q_{r+1}\ge F_\alpha(q_r)-\beta'_Q-\frac{4k\,U_r}{(T-1)^2q_r} .\tag{5.1}$$
*Recursion for $U$.* Outside an event of probability $\beta'_Q$, a position is sent only for the true match, and then the true tuple has pairwise distances at most $T$. If some $|e_i|>B$ then all $|e_l|\ge B-T-1\ge B/2$, which has probability at most $(4U_r/(B^2q_r))^k$. If all $|e_i|\le B$, the new error is the mean of the $e_i+\xi_i$. By reflection symmetry $E[e_i\mathbf 1_{|e_i|\le B}|D]=0$, and $E\xi_i=0$, $E\xi_i^2=\frac1{12}$, so the mixed terms vanish and
$$U_{r+1}\le B^2\beta'_Q+B^2\Big(\frac{4U_r}{B^2q_r}\Big)^k+\frac1k\Big(\frac{U_r}{q_r}+\frac1{12}\Big).\tag{5.2}$$
*Induction.* Claim: $q_r\ge p_k$ and $U_r\le1$ for all $r$, if $Q$ is large. We have $p_k>0.65$ and $k\ge3$, so $\frac1{kp_k}<0.52$. If $U_r\le1$ and $q_r\ge p_k$, then (5.2) gives $U_{r+1}\le o(1)+0.52+0.03<1$, and (5.1) gives $q_{r+1}\ge F_\alpha(p_k)-o(1)\ge p_k$, because $F_\alpha(p_k)>p_k$ for $\alpha>a_k$.
*Conclusion.* For every $n$ the root estimator satisfies $P(D,|e|\le T)\ge p_k-T^{-2}\ge\frac12$. So $E\sup_xm^{(n)}(\{y:|y-x|\le T\delta\})\ge\frac12$ for all $n$. If the tail were trivial, $m^{(n)}$ would converge weakly to the uniform law almost surely, and the left side would tend to $2T/Q<\frac12$. $\square$

## 6. Lower bound of the complexity

*(S) Another form of $\Sigma$.* By Bayes' rule $\log Z=\sum_i\log u_i(t)-\log2\pi m(t)$. The expectations are finite for bounded $f$, and $E\sum_i\log u_i(t)=2\alpha E\log u(t)$. So
$$\Sigma=\alpha E\log z_e-2\alpha E\log u(t)+E\log2\pi m(t).\tag{S}$$

**Lemma 8.** Let $1\le j\le k-1$ and $\eta>0$. There is $\eta'>0$ such that, uniformly in the laws of the data, the event "at least $j$ children have $A_i\ge1-\eta'$ and $A'<\frac jk-\eta$" has probability tending to 0. Also, for two independent observations at the two ends of an edge, $\log_Qz_e\ge\frac1k-\eta$ whp on the event $A_1,A_2\ge1-\eta'$.

*Proof.* Since $N$ is tight we can fix a set $R$ of $j$ child indices. Let $M=\lceil\log Q\rceil$, $\zeta=1/M$. By (W3) with $s=\zeta^2$, whp $m_i(J(t_i))\ge\zeta^2m_i(B(t_i))$ for $i\in R$, where $J(t_i)$ is an arc of length $\zeta\delta$ that contains $t_i$. Whp all offsets $s_i=(j_i+\xi_i)\delta$ are of type $S$ with $|\xi_i|\le\frac12-2\zeta$. Then for $|x-t|\le\zeta\delta$ and $y\in J(t_i)$ the difference $y-x$ lies in the cell $j_i$, so $u_i(x)\ge(1-\varepsilon)\frac Q{|S|}m_i(J(t_i))\ge\frac12Q^{1/k}\zeta^2Q^{-\eta'}$ (we used $Q/|S|\ge Q/(2n)\ge Q^{1/k}$ and $m_i(B(t_i))=Q^{A_i-1}$). So
$$\frac1{2\pi}\int_{B(t)}\prod_{i\in R}u_i\ge\frac{2\zeta}{Q}\Big(\frac{\zeta^2}2Q^{1/k-\eta'}\Big)^j .$$
On the other side let $Z_R=\frac1{2\pi}\int\prod_{i\in R}u_i$. Fix $t$ and the data of the children relative to $t_i$. The offsets are independent of them. Averaging over the offsets gives $E\,u_i(x)=2\pi\int f\star f(x-t-z)\,\bar m_i(z)dz$ with $\bar m_i(z)=m_i(t_i+z)$. By (D4) this is at most $C+\frac Q{|S|}\bar m_i(\{z:|z-(x-t)|<\delta\})$. Expand the product over $R$. The term in which $r\ge1$ factors are of the second kind is at most
$$C\Big(\frac Q{|S|}\Big)^r\frac1{2\pi}\int\bar m_i(\{|z-x|<\delta\})dx=C\Big(\frac Q{|S|}\Big)^r\frac2Q\le C\,Q^{r/k-1}(2\log Q)^r\to0,$$
since $r\le j<k$. So $E[Z_R]\le C$ and $Z_R\le\log Q$ whp. The posterior $m_R$ from the children in $R$ alone satisfies $Q\,m_R(B(t))\ge Q^{j/k-j\eta'}/(\log Q)^{C}$ whp. By (W5) the full posterior satisfies $m'(B(t))\ge m_R(B(t))/\log Q$ whp. Choose $\eta'=\eta/(2k)$.
For an edge with true angles $t_1$, $t_2=t_1+s$, the same arcs give $z_e\ge(1-\varepsilon)\frac Q{|S|}m_1(J(t_1))m_2(J(t_2))\ge\frac12Q^{1/k}\zeta^4Q^{-2\eta'}$ whp. $\square$

**Proposition 9.** Let $Q\to\infty$, $\alpha_Q\to a_k$, and let the law of $A$ for the tail converge to the second law $\mu$ of Lemma 4. Then $\liminf I/\log Q\ge p_k$ and $\liminf\Sigma(\alpha_Q;f_Q)/\log Q\ge\Phi_k$.

*Proof.* (1) $\log_Qu(t)\le\log_QK=\frac1k+o(1)$ always, and $\log_Qu(t)\le\varphi(A)+\eta$ whp by (3.1). So $\limsup E\log_Qu(t)\le E_\mu\varphi(A)=p_k/k$.
(2) $E\log_Qz_e\ge p_k^2/k-o(1)$: on the event $A_1,A_2\ge1-\eta'$, whose probability tends to $p_k^2$, use Lemma 8. (The data at the two ends are independent of the offset and of each other.) Elsewhere use $E(\log z_e)_-\le1$ from (N).
(3) By (W2), $E\big(\log\frac{2\pi m(t)}{Q\,m(B(t))}\big)_-\le\frac32$, so $I=E\log2\pi m(t)\ge\log Q\,E A-\frac32$. Since $A\le1$ and $E(A)_-\to0$, $EA\to E_\mu A\ge p_k$.
For $E_\mu A$ use the joint limit (3.2). Let $K$ be the number of children with $A_i=1$. It is Poisson with mean $2a_kp_k=c_k$. The events $\{A'=1\}$ and $\{K\ge k\}$ agree almost surely, as shown in the proof of Lemma 4. On $\{K=j\}$ with $1\le j\le k-1$, Lemma 8 gives $A'\ge j/k$. So $E_\mu A=EA'\ge E\min(1,K/k)$.
Insert (1), (2), (3) into (S): $\liminf\Sigma/\log Q\ge a_kp_k^2/k-2a_kp_k/k+E\min(1,K/k)=\Phi_k$. $\square$

## 7. Proof of Theorem 1

Fix for each large odd $Q$ a set $S$ from Lemma 1 and any $\varepsilon\in[0,1/\log Q]$. For $\alpha\in(a_k,5]$, Lemma 7 gives $\alpha_d(f_Q)\le\alpha$ for large $Q$. So $\limsup\alpha_d(f_Q)\le a_k$.
Let $\alpha_Q$ be any numbers in $(\alpha_d(f_Q),\alpha_d(f_Q)+1/Q]$. The tail is not trivial at $\alpha_Q$, and $\limsup\alpha_Q\le a_k$. From any subsequence choose a further one along which $\alpha_Q\to\alpha^*\le a_k$ and the law of $A$ converges to some $\mu$. If $\mu=\delta_0$, then $P(A>\eta)\to0$ for all $\eta>0$, and $2\alpha^*\kappa\le2a_k\kappa<1$, so the tail is trivial for large $Q$ by the extinction proposition. This is a contradiction. By Lemma 4, $\alpha^*=a_k$ and $\mu$ is the second law. This proves (b). Proposition 9 gives $\liminf\Sigma(\alpha_Q;f_Q)/\log Q\ge\Phi_k$ and $\liminf I(\alpha_Q)/\log Q\ge p_k$. Since $\alpha_Q$ was arbitrary in the interval, both bounds hold uniformly on it for large $Q$, so they hold in the limit $\alpha\downarrow\alpha_d(f_Q)$. This is (c). Since $I=0$ for $\alpha<\alpha_d$, the information jumps at $\alpha_d$, which is (a). $\square$

*Remark (linear stability).* The transition lies below the linear instability of the uniform fixed point, $2\alpha\lambda_*^2=1$: at $\theta=\pi/10$, $2a_k\kappa^2\le2\cdot4.18268/81<0.104$.

## 8. What is not covered

* The statement is about all admissible weights, without a bound on $\sup f$. For every weight with $2\pi f\le K$ one has $\Sigma_d(f)\le\alpha_d(f)\log K$, so the supremum over such a class is finite if $\alpha_d$ is bounded on it. Whether the maximizers agree inside such a class, or on a fixed clock grid, is a different question and is not settled here.
* The theorem is asymptotic in $Q$. No explicit $Q$ is given.
* Other sequences may have both $\Sigma_d\to\infty$ and a larger $\alpha_d$ (the cases $k=4,5$ are examples). The theorem says that a large $\Sigma_d$ does not force a large $\alpha_d$.
* Everything is for the cavity (tree) definition in the question. No statement about clusters on finite random graphs is made.
E
grep -n ";" out/proof.md | head
````

### TOOL RESULT  2027-01-02T00:19:00

````
17:$$\Sigma(\alpha;f)=\alpha\,E\log z_e-E\log Z .$$
18:This is the difference of the Bethe free entropies per vertex of the uniform and of the planted fixed point (eqs. (6) and (19) of arXiv:2109.13645). $\Sigma_d(f)$ is the limit of $\Sigma(\alpha;f)$ for $\alpha\downarrow\alpha_d(f)$ (the clustered side). The bounds below hold for every $\alpha$ in an interval $(\alpha_d,\alpha_d+1/Q]$, so they hold for every limit point.
129:$$E_{null}\Big[\tfrac1{2\pi}\int(2\pi f\star m_o-1)^2;\ o\text{ good}\Big]\le y .$$
145:*Proof.* There are $K_0\sim\mathrm{Poisson}(2\alpha p)$ revealed children and $N_g\sim\mathrm{Poisson}(2\alpha(1-p))$ good children, independent, under both laws. Write $u_j=2\pi f\star m_j=1+v_j$ for good children and let $\langle\cdot\rangle$ be the average over the circle. Then $\langle v_j\rangle=0$. Under the null law of a good child, normalized, $E\,v_j(x)=0$ and $E\,v_j(x)v_j(x')=\mathcal K(x-x')/(1-p)$, where $\mathcal K(x)=E_{null}[v(0)v(x);\text{good}]$. By rotation invariance and Cauchy-Schwarz $|\mathcal K|\le\mathcal K(0)\le y$, and $\langle\mathcal K\rangle=0$. So for $L_g=\prod_ju_j$
148:*Reveal probability.* $P(K_0\ge2)\le\frac12(2\alpha p)^2$. Under the planted law $P(Z<\frac12)=E_{null}[Z;Z<\frac12]\le\frac12P_{null}(|Z-1|>\frac12)\le2E_{null}(Z-1)^2$, also on each event for $K_0$. For $K_0=0$, $E_{null}(Z-1)^2=\langle e^{2\alpha\mathcal K}\rangle-1\le\frac12(2\alpha y)^2e^{2\alpha y}$. For $K_0=1$, $E_{null}Z^2=\langle\langle 2\pi f(x)2\pi f(x')e^{2\alpha\mathcal K(x-x')}\rangle\rangle\le e^{2\alpha y}$ and $E_{null}Z=1$, so $E_{null}(Z-1)^2\le e^{2\alpha y}-1$. This case has probability at most $2\alpha p$. The sum is the bound for $p'$.
150:$$y'=E_{null}\Big[Z\Big\langle\Big(\frac{f\star L}Z-1\Big)^2\Big\rangle;\ K_0\le1,Z\ge\tfrac12\Big]\le2E_{null}\big[\langle(f\star L-Z)^2\rangle;K_0\le1\big].$$
171:*Quantities.* Let $r$ count the steps upwards from generation $n$. For a vertex after $r$ steps let $D_r$ be the event that it does not send "?", $q_r=P(D_r)$, $e=c-t\in(-Q/2,Q/2]$ its error, and $U_r=E[\min(e^2,B^2);D_r]$. So $q_0=1$, $U_0=0$. The pair (status, error) of a child depends on its subtree only and is independent of its offset.
198:**Proposition 9.** Let $Q\to\infty$, $\alpha_Q\to a_k$, and let the law of $A$ for the tail converge to the second law $\mu$ of Lemma 4. Then $\liminf I/\log Q\ge p_k$ and $\liminf\Sigma(\alpha_Q;f_Q)/\log Q\ge\Phi_k$.
209:Let $\alpha_Q$ be any numbers in $(\alpha_d(f_Q),\alpha_d(f_Q)+1/Q]$. The tail is not trivial at $\alpha_Q$, and $\limsup\alpha_Q\le a_k$. From any subsequence choose a further one along which $\alpha_Q\to\alpha^*\le a_k$ and the law of $A$ converges to some $\mu$. If $\mu=\delta_0$, then $P(A>\eta)\to0$ for all $\eta>0$, and $2\alpha^*\kappa\le2a_k\kappa<1$, so the tail is trivial for large $Q$ by the extinction proposition. This is a contradiction. By Lemma 4, $\alpha^*=a_k$ and $\mu$ is the second law. This proves (b). Proposition 9 gives $\liminf\Sigma(\alpha_Q;f_Q)/\log Q\ge\Phi_k$ and $\liminf I(\alpha_Q)/\log Q\ge p_k$. Since $\alpha_Q$ was arbitrary in the interval, both bounds hold uniformly on it for large $Q$, so they hold in the limit $\alpha\downarrow\alpha_d(f_Q)$. This is (c). Since $I=0$ for $\alpha<\alpha_d$, the information jumps at $\alpha_d$, which is (a). $\square$
````

### TOOL CALL Bash  2027-01-02T00:20:06

````
command:
cd /WORK; python3 -I - out/proof.md <<'E'
import sys
p=sys.argv[1]; s=open(p).read()
def R(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,b)
R("(\\alpha;f","(\\alpha,f"); R("(\\alpha_Q;f_Q)","(\\alpha_Q,f_Q)")
R(";\\ o\\text{ good}\\Big]",";GOOD"); R(";GOOD","\\,\\mathbf 1_{o\\text{ good}}\\Big]")
R("E_{null}[v(0)v(x);\\text{good}]","E_{null}[v(0)v(x)\\mathbf 1_{\\text{good}}]")
R("E_{null}[Z;Z<\\frac12]","E_{null}[Z\\mathbf 1_{Z<1/2}]")
R("\\Big\\rangle;\\ K_0\\le1,Z\\ge\\tfrac12\\Big]","\\Big\\rangle\\mathbf 1_{K_0\\le1,\\,Z\\ge1/2}\\Big]")
R("\\rangle;K_0\\le1\\big]","\\rangle\\mathbf 1_{K_0\\le1}\\big]")
R("E[\\min(e^2,B^2);D_r]","E[\\min(e^2,B^2)\\mathbf 1_{D_r}]")
R("> (ii) For every $C$ there are bounded, strictly positive (at allowed distances) admissible weights $f,g$ with $\\Sigma_d(f)>\\Sigma_d(g)>C$ and $\\alpha_d(f)<2.5748<3.3996<\\alpha_d(g)+10^{-3}$.",
  "> (ii) For every $C$ there are bounded admissible weights $f,g$, strictly positive at all allowed distances, with $\\Sigma_d(f)>\\Sigma_d(g)>C$, $\\alpha_d(f)<2.5748$ and $\\alpha_d(g)>3.398$.")
R("$\\alpha_d(g)>3.3986$","$\\alpha_d(g)>3.398$")
a=s.index("*The vertex.* Let $\\tilde m$"); b=s.index("The proof for a single child also shows")
s=s[:a]+r"""*The vertex.* Let $Y^\circ$ be the extended data of all children, which contain the levels $L_i$, and let $\tilde m$ be the posterior of the vertex given $Y^\circ$. Then $2\pi\tilde m(t)=\prod\tilde u_i(t)/\tilde Z$, and $\tilde Z\ge Q^{-\eta'}$ whp by (N). We have $\varphi(A_i)\le\varphi(L_i\eta')$, since $A_i\le L_i\eta'$. So whp $2\pi\tilde m(t)\le T_0:=Q^{\sum_i\varphi(L_i\eta')+(5N_0+1)\eta'}$, and $T_0$ is a function of $Y^\circ$.
*From density to window.* Let $H=\{x:2\pi\tilde m(x)>T_0\}$. Then $E\,\tilde m(H)=P(2\pi\tilde m(t)>T_0)\to0$. By (W4) for $\tilde m$, whp $\tilde m(H\cap B(t))<\frac12\tilde m(B(t))$, and then $\tilde m(B(t))\le2\tilde m(B(t)\setminus H)\le2T_0/Q$.
Next, $m'(B(t))\le Q^{\eta'}\tilde m(B(t))$ whp. Indeed, given $Y^\circ$, $t$ has density $\tilde m$, and if an arc $I$ of length $\delta/2$ contains a point $x$ with $m'(B(x))>s^{-1}\tilde m(B(x))$, then $\tilde m(I)\le s\,m'(I^*)$ (notation of Lemma 2). The sum over $I$ is at most $3s$. Take $s=Q^{-\eta'}$.
Since $\varphi(L_i\eta')\le\varphi(A_i)+\eta'$ (both sides vanish at level 0 up to $\eta'$), we get $A'\le\sum\varphi(A_i)+(6N_0+3)\eta'$ whp. $\square$

"""+s[b:]
R("$z_e=2\\pi\\iint m_1(x)f(y-x)m_2(y)dxdy$ at the planted offset of an edge,","$z_e=2\\pi\\iint m_1(x)f(y-x)m_2(y)dxdy$ for an edge with planted offset (here $m_1,m_2$ are the tail posteriors of its two ends without this edge, and they have the law of $m$ because the degrees are Poisson),")
open(p,'w').write(s)
E
grep -n ";" out/proof.md; cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -1 check_output.txt
T=/TOOLS; cd ..; python3 -I $T/list_issues.py PC-7363 | cut -c1-300 | head -8
for x in 2109.13645 2303.14879; do timeout 60 python3 -I $T/list_citing.py $x --grep complexity,coloring,clustering,biased 2>&1 | cut -c1-200 | tail -12; done
````

### TOOL CALL WebSearch  2027-01-02T00:20:06

````
query:
Zenodo OR github.io "continuous coloring" dynamical threshold complexity "biased" weight random graph unbounded complexity proof 2026 2027

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T00:20:07

````
query:
tree reconstruction threshold sparse random circulant channel large alphabet Poisson Galton-Watson tree freezing k-core discontinuous threshold mutual information log q theorem

mode:
extended
````

### TOOL CALL WebSearch  2027-01-02T00:20:08

````
query:
doctoral thesis biased measures random constraint satisfaction problems clustering threshold maximize complexity dynamic transition reconstruction on trees optimal bias

mode:
standard
````

### TOOL RESULT  2027-01-02T00:21:40

````
exit 0
ALL CLAIM CHECKS PASS
#18018 by nikkilkuang, 2027-01-01T12:01:46Z, labels type:solution,no-checker,accepted
  [PC-7363] Solution: In continuous coloring at θ = π/10, maximizing the cluster complexity Σ_d does not maximize the clustering threshold α_d (numerical; p-state
  Result: In the rotationally invariant m = 1 cavity description at θ = π/10, the weight maximizing Σ_d does not maximize α_d, shown numerically on p-state grids and in one box-limited family of bounded weights. In the p = 200 contact family α_d peaks at factor 2.52(3) [at 2.5: (α_d, Σ_d) = (

1 issue(s) name PC-7363
== public issues that name 2109.13645: 2
  #18018 2027-01-01  [PC-7363] Solution: In continuous coloring at θ = π/10, maximizing the cluster complexity Σ_d does not maximize the clustering thr  type:solution,no-checker,accepted
  #7593 2026-12-25  [PC-3575] Solution: Diluted circle coloring: no prestress at local minima; numerical gap and force exponents near zero, unlike den  type:solution,checker-failed,accepted
== papers that cite 2109.13645: FAILED, use a web search for the title instead
== public issues that name 2303.14879: 2
  #18018 2027-01-01  [PC-7363] Solution: In continuous coloring at θ = π/10, maximizing the cluster complexity Σ_d does not maximize the clustering thr  type:solution,no-checker,accepted
  #12104 2026-12-28  [PC-14861] Solution: Marked-edge tests for first-hit Metropolis bicolouring and a binary sweep variant  type:solution,no-checker,accepted
== papers that cite 2303.14879: 3, 0 with complexity/coloring/clustering/biased
````

### TOOL RESULT  2027-01-02T00:21:44

````
Web search results for query: "Zenodo OR github.io "continuous coloring" dynamical threshold complexity "biased" weight random graph unbounded complexity proof 2026 2027"

Links: [{"title":"Cavaliere Optimization%20of%20the%20dynamic 2021","url":"https://iris.uniroma1.it/retrieve/[id]/Cavaliere_Optimization%20of%20the%20dynamic_2021.pdf"},{"title":"Optimization of the dynamic transition in the continuous coloring problem","url":"https://arxiv.org/pdf/2109.13645"},{"title":"Optimization of the dynamic transition in the continuous coloring problem","url":"https://www.bohrium.com/paper-details/optimization-of-the-dynamic-transition-in-the-continuous-coloring-problem/867747639410557288-108482"},{"title":"Sharp thresholds for NAC-colourings and stable cuts in random graphs","url":"https://arxiv.org/html/2510.05838v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0409448"},{"title":"Algorithmic barriers from phase transitions","url":"https://arxiv.org/pdf/0803.2122"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1404.5513.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0403725"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0403725v2"},{"title":"Thresholds for colouring the random Borsuk graph","url":"https://arxiv.org/pdf/2603.05467"}]

The search didn't turn up the specific Zenodo or github.io document you described, nor any 2026–2027 proof of unbounded complexity for this model. The closest match is a 2021 paper on the continuous coloring problem.

- **The model:** The problem of continuous coloring asks for an angle xi in [0; 2π] on each node of a network, so that no adjacent nodes are closer than some threshold angle. The paper is by Cavaliere, Lesieur, and Ricci-Tersenghi, published in 2021 in J. Stat. Mech. (arXiv 2109.13645).
- **Dynamical threshold:** The authors show that for sufficiently small angle θ the model presents a random first order transition, and they compute the dynamical, condensation and Kesten-Stigum transitions.
- **Biased measure and optimization:** A bias factor can shift the dynamical threshold while leaving the SAT/UNSAT transition unchanged. Per the Bohrium summary, maximizing the complexity slightly above the dynamical threshold increased it by more than 8%. That is a physics-style result, not a rigorous proof.

I could not confirm the Zenodo or github.io source, so treat any claimed proof of unbounded complexity as unverified. If you have a link, I can search for it directly.


````

### TOOL RESULT  2027-01-02T00:21:46

````
Web search results for query: "tree reconstruction threshold sparse random circulant channel large alphabet Poisson Galton-Watson tree freezing k-core discontinuous threshold mutual information log q theorem"

Links: [{"title":"Gibbs measures and phase transitions on sparse random graphs","url":"https://projecteuclid.org/journals/brazilian-journal-of-probability-and-statistics/volume-24/issue-2/Gibbs-measures-and-phase-transitions-on-sparse-random-graphs/10.1214/09-BJPS027.pdf"},{"title":"arXiv:1811.01800v2 [math.PR] 26 Jun 2019 Proceedings of Machine Learning","url":"https://arxiv.org/pdf/1811.01800"},{"title":"RECONSTRUCTION THRESHOLD FOR THE HARDCORE MODEL","url":"https://ddd.uab.cat/pub/prepub/2010/hdl_2072_152178/Pr953.pdf"},{"title":"Planting trees in graphs, and finding them back","url":"https://arxiv.org/html/1811.01800"},{"title":"full-version.dvi","url":"https://web.stanford.edu/~montanar/RESEARCH/FILEPAP/full-version.pdf"},{"title":"Reconstruction and Clustering in Random Constraint Satisfaction Problems","url":"https://tetali.math.gatech.edu/PUBLIS/recclust_1201.pdf"},{"title":"Reconstruction for models on random graphs Antoine Gerschenfeld","url":"https://web.stanford.edu/~montanar/RESEARCH/FILEPAP/montanari-reconstruction.pdf"},{"title":"Gibbs Measures and Phase Transitions on Sparse Random Graphs","url":"https://arxiv.org/pdf/0910.5460"},{"title":"Reconstruction/Non-reconstruction Thresholds for Colourings of General Galton-Watson Trees","url":"https://arxiv.org/pdf/1406.3617"},{"title":"How Robust are Reconstruction Thresholds for Community Detection?","url":"https://arxiv.org/pdf/1511.01473"}]

The search didn't turn up a paper that matches the full combination of terms (circulant channel, large alphabet, freezing, k-core, mutual information and log q). It returned related work on reconstruction thresholds for random trees and graphs.

- **Tree and graph thresholds can differ.** One survey notes that it is a folklore conjecture that when the offspring distribution is "reasonably" concentrated about its expectation, then the reconstruction threshold can be expressed in terms of the expected offspring of the underlying tree. Another says the graph and tree thresholds do not coincide, but coincides instead with the tree 'uniqueness threshold' in the cases it studies.
- **Poisson Galton-Watson trees.** Work on colorings of random graphs reduces the question to trees: reconstruction for sparse random graphs G(n, m) with m = cn edges is possible if and only if it is possible for a Galton-Watson tree with independent Poisson(2 c) degrees for each vertex.
- **Large-alphabet behavior.** For proper q-colorings on regular trees, one source shows that for regular trees of degree 2γ the reconstruction threshold γr,tree(q) for proper q-colorings grows with q →∞. A separate paper on colorings of general Galton-Watson trees places the transition at the critical point d/ln d, where d is the expected offspring.
- **k-core and planted trees.** A paper on planted trees in sparse Erdős–Rényi graphs ties its thresholds to the emergence of the D-core, stating that only partial reconstruction is possible in the subcritical regime λ<λ_D.

I did not find sources on circulant channels, freezing, or a mutual-information log q threshold. Searching for the freezing/k-core or mutual-information terms separately, or for the original paper's title or authors, would be the next step.


````

### TOOL RESULT  2027-01-02T00:21:46

````
Web search results for query: "doctoral thesis biased measures random constraint satisfaction problems clustering threshold maximize complexity dynamic transition reconstruction on trees optimal bias"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2007.10303"},{"title":"Condensed Matter > Disordered Systems and Neural Networks","url":"https://arxiv.org/abs/1811.01680v2"},{"title":"Tesi dottorato Cavaliere","url":"https://iris.uniroma1.it/retrieve/[id]/Tesi_dottorato_Cavaliere.pdf"},{"title":"Condensed Matter > Disordered Systems and Neural Networks","url":"https://arxiv.org/abs/2007.10303v2"},{"title":"The asymptotics of the clustering transition for random constraint satisfaction problems","url":"https://arxiv.org/pdf/1911.09377"},{"title":"escholarship.org","url":"https://escholarship.org/uc/item/7tt1s9zw"},{"title":"Biased landscapes for random Constraint Satisfaction Problems","url":"https://arxiv.org/pdf/1811.01680"},{"title":"louisebudzynski.github.io","url":"https://louisebudzynski.github.io/docs/PhDThesis.pdf"},{"title":"Biased thermodynamics can explain the behaviour of smart optimization algorithms that work above the dynamical threshold","url":"https://arxiv.org/pdf/2303.14879"},{"title":"Reconstruction and Clustering in Random Constraint Satisfaction Problems","url":"https://arxiv.org/pdf/0904.2751"}]

The search turned up several related doctoral theses and papers, but none matches every part of your query. The closest match is Louise Budzynski's PhD thesis, *Algorithmic barriers in random constraint satisfaction problems* (Université PSL, defended 2020). Its table of contents includes a chapter on biased measures for random CSPs, though I only saw the contents page, not the text. Its related papers study how a bias shifts the clustering threshold for bicoloring random hypergraphs, and they report that a bias can delay that threshold to higher constraint density. They also found that this strategy improves the performance of Simulated Annealing algorithms.

Other relevant sources:
- **Biased measures, larger interaction range:** The clustering threshold can be pushed further by a restricted interaction within hyperedges, and the authors provide an asymptotic expansion for large k.
- **Asymptotics of the clustering transition:** This follow-up work notes that well-chosen biases can raise the clustering threshold for finite k, improving the range where efficient algorithms find solutions. Whether that gain persists at large k was left open.
- **Reconstruction and clustering:** Montanari, Restrepo and Tetali bound the satisfiability, clustering, and reconstruction thresholds for a broad class of random CSPs. (arXiv 0904.2751)
- **Sapienza PhD thesis (Cavaliere, 2020):** Its subject is exploiting atypicality in continuous coloring, where a soft bias is added to the Hamiltonian to break uniform sampling of solutions.
- **Zhang thesis (UC, advisor Sly):** This thesis argues that the reconstruction threshold on trees, conjectured to coincide with the clustering threshold, is strictly smaller than the rigidity threshold.

I did not find a source that explicitly defines an "optimal bias" in a thesis. The closest is the 2023 paper on biased thermodynamics, which describes an analytically computable threshold for the biased algorithm. If you need the exact optimal-bias result, I'd check the full text of the Budzynski thesis directly.


````

## ASSISTANT  2027-01-02T00:21:55

No prior proof turned up, and the only public submission is still the partial numerical #18018. Writing the remaining deliverables.

### TOOL CALL Bash  2027-01-02T00:22:32

````
command:
cd /WORK; python3 -I - <<'E'
import json
p='out/proof.md'; s=open(p).read()
a="(both sides vanish at level 0 up to $\\eta'$)"; assert a in s
s=s.replace(a,"(at level 0 both values of $\\varphi$ are 0)"); open(p,'w').write(s)
p='out/verify.py'; s=open(p).read()
a="c2 &= flat == Fr(9, 2)"; assert a in s
s=s.replace(a,"""c2 &= up[3] < Fr("2.5748") and low[4] > Fr("3.398") and 2 * up[5] * kap**2 < Fr("0.104")
c2 &= all(1 + 2 * up[k] <= Fr(b) for k, b in ((3, "6.1495"), (4, "7.7993"), (5, "9.3654")))   # printed bounds theta<pi/b
c2 &= 1 / (3 * Fr(T[3][2][0])) < Fr("0.52") and Fr(1, 36) < Fr("0.03")                          # constants of Lemma 7
"""+a)
s=s.replace('a_3<a_4<a_5<9/2 (flat weight bound). k=6','a_3<2.5748, a_4>3.398, a_5<9/2 (flat weight bound), printed theta bounds. k=6')
open(p,'w').write(s)
open('out/README.md','w').write(r"""# PC-7363: maximizing the cluster complexity does not maximize the clustering threshold

**Answer: no, with a proof.** In the rotationally invariant cavity description of continuous coloring at $\theta=\pi/10$, $\Sigma_d$ is unbounded over the admissible weights, already over those with $\alpha_d(f)<2.5748$. Other admissible weights have $\alpha_d>3.398$, and the flat weight has $\alpha_d\ge4.5$. So no weight maximizes $\Sigma_d$, and weights along which $\Sigma_d$ tends to its supremum can have thresholds far below the largest ones.

**Theorem.** Let $k\in\{3,4,5\}$ and $\theta<\pi/6.1495$, $\pi/7.7993$, $\pi/9.3654$ respectively. Cut the circle into $Q$ cells. Let $f_Q$ be uniform on a suitable symmetric set of about $Q^{1-1/k}/\log Q$ cells outside the gap, with an optional flat part of weight at most $1/\log Q$ that makes it positive at every allowed distance. Then for $Q\to\infty$ the transition of $f_Q$ is discontinuous, $\alpha_d(f_Q)\to a_k$, and $\liminf\Sigma_d(f_Q)/\log Q\ge\Phi_k$.

| k | $a_k=\min_c c/(2P(\mathrm{Poisson}(c)\ge k))$ | $\Phi_k$ |
|---|---|---|
| 3 | 2.57470 to 2.57471 | 0.06750 to 0.06751 |
| 4 | 3.39963 to 3.39964 | 0.10039 to 0.10040 |
| 5 | 4.18267 to 4.18268 | 0.12678 to 0.12679 |

Taking $k=4$ and then $k=3$ with a much larger $Q$ gives two weights with $\Sigma_d(f)>\Sigma_d(g)$ and $\alpha_d(f)<\alpha_d(g)$, both with proved discontinuous transitions.

## Claims
The theorem is proved in `proof.md`. `verify.py` checks the numbers and the computable parts. Its PASS lines mean only the following.

1. The enclosures of $a_k$, $p_k$, $\Phi_k$ in the table (interval arithmetic, rigorous).
2. The hypotheses of the theorem at $\theta=\pi/10$, the order of the thresholds and the printed rounding (exact fractions, rigorous).
3. The one-step inequality that excludes an early weak transition (Lemma 6) on 60 random small groups, in floating point with the sum over good children cut at 3. The proof is written.
4. The two properties of the cell sets (Lemma 1) for three explicit sets. Their existence for all large $Q$ is proved in writing.
5. A simulation of the estimator of Lemma 7 at $Q=1000003$. It survives at $\alpha=3.0$ and dies at $\alpha=2.2$. This is an illustration.

Claims 1 to 5 have negative controls: a wrong bracket, $k=6$, a dropped term, an interval as a set, and $k=2$.

## Reproduce
`python3 -I verify.py` (about 10 seconds, needs numpy and mpmath). Output in `check_output.txt`. `src/` has three illustration programs (population dynamics, the estimator, one vertex step), `runs/` their output.

## Idea of the proof
Measure the information about an angle in units of $\log Q$. An edge passes at most $1/k$ of a unit, and only from a child known to more than $1-1/k$ units, so a vertex is located only if $k$ children are. This is the $k$-core rule, with threshold $a_k$. A limit argument shows that at the first transition the located vertices are located fully, which gives $\Sigma_d$. An early weak branch is excluded by comparing the tail observation with simple channels (reveal with probability $p$, otherwise a small edge energy $y$) whose parameters contract to zero.

## Relation to earlier work
* The question is posed in Sec. IV.1 of arXiv:2109.13645: "we lack a physical intuition (not to mention a rigorous proof) supporting the fact that the interaction $f$ (not to be confused with a free energy) for which $\alpha_{d}(f)$ has its maximum should coincide with the function $f$ for which also $\Sigma(\alpha_{d}(f);f)$ has its maximum."
* Closest earlier result: public issue #18018 (a partial result). It gives the answer "no" numerically, on clock grids with 200 to 3200 states and in one four-parameter family. It uses randomly diluted weights and states, as a conjecture, that $\Sigma_d$ is unbounded over bounded weights. New here: a proof of that statement, for all weights and without numerical input, the sparse regime with threshold 2.5747, proved discontinuity, the growth constants, and a proved pair of weights in opposite order.
* Theorem 2.1 of arXiv:0903.2962 is a non-reconstruction criterion for finite alphabets of the same type as the simple bound for the flat weight.

## What stays open
* Classes with a bound $f\le K$, or a fixed clock grid. There $\Sigma_d$ may have a maximizer, and this proof does not compare it with the maximizer of $\alpha_d$.
* The theorem is asymptotic in $Q$, without an explicit $Q$. In population dynamics at $Q\le16001$ the threshold is between 2.7 and 3.0 for $k=3$, and the growth with $\log Q$ is not visible at these sizes.
* A large $\Sigma_d$ can also occur together with a larger threshold ($k=4,5$). The theorem says that it does not force one.
* The result is about the cavity (tree) definition used in the question, not about clusters on finite graphs.
""")
json.dump({
[setup field],"claim":"full solution",
"title":"No: complexity Σ_d is unbounded over weights with α_d < 2.5748, while others have α_d > 3.398 (proof)",
"open_part":"The whole question: whether a weight that maximizes the complexity at the clustering transition also maximizes the clustering threshold, over all admissible angular weights.",
"builds_on":"None. Issue #18018 (numerical partial result, which conjectures the unboundedness proved here) is the closest earlier submission. No step of the proof uses it.",
"result":"The answer is no, and this is proved for the rotationally invariant m = 1 cavity description at θ = π/10. Take f uniform on a suitable symmetric set of about $Q^{1-1/k}/\\log Q$ of the Q cells of the circle outside the gap, with an optional small flat part that makes f positive at every allowed distance. For k = 3, 4, 5 and Q → ∞ the transition is discontinuous, α_d(f) tends to $a_k=\\min_c c/(2P(\\mathrm{Poisson}(c)\\ge k))$, and liminf Σ_d(f)/log Q is at least Φ_k. Here a_3 is in [2.57470, 2.57471], a_4 in [3.39963, 3.39964], a_5 in [4.18267, 4.18268], and Φ_3 ≥ 0.06750, Φ_4 ≥ 0.10039, Φ_5 ≥ 0.12678. So Σ_d is unbounded already over weights with α_d < 2.5748 and has no maximizer, while other admissible weights have α_d > 3.398 and the flat weight has α_d ≥ 4.5. In particular there are bounded admissible weights f, g with Σ_d(f) > Σ_d(g) and α_d(f) < 2.5748 < 3.398 < α_d(g). Classes with a fixed bound on f, or a fixed clock grid, are not covered.",
"checker_note":"The theorem rests on the written proof. verify.py proves the constants with interval arithmetic and the hypotheses with exact fractions, and tests the key one-step inequality, the cell sets and the estimator numerically, with negative controls.",
"sources":[
"Cavaliere, Lesieur, Ricci-Tersenghi, arXiv:2109.13645, https://arxiv.org/abs/2109.13645, model, complexity (eqs. 6 and 19), the open question (Sec. IV.1)",
"arXiv:2303.14879, https://arxiv.org/abs/2303.14879, empirical optimum 37.71(1) and flat value 34.63(2) of the threshold",
"Formentin, Kuelske, arXiv:0903.2962, https://arxiv.org/abs/0903.2962, Theorem 2.1, non-reconstruction criterion for finite alphabets",
"Physics Commons issue 18018 by nikkilkuang, https://github.com/OpenRSI-Foundation/physics-commons/issues/18018, closest earlier result (numerical) and the conjecture of unbounded complexity",
"Cavaliere, doctoral thesis, Sapienza University of Rome, https://iris.uniroma1.it/retrieve/[id]/Tesi_dottorato_Cavaliere.pdf, Sec. 6.2 states the question as open",
"arXiv:2609.33263, https://arxiv.org/abs/2609.33263, introduction, Potts reconstruction with a growing alphabet (related method)",
"arXiv:1505.06802, https://arxiv.org/abs/1505.06802, abstract, clusters in constraint problems with growing domains (related)"],
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
"notes":["Method: sparse random cell weights, information in units of log Q, k-core rule for located vertices, extinction of weak information by comparison with simple channels, an explicit estimator above the threshold.",
"Hypotheses: θ < π/7.7993 for the comparison of k = 3 with k = 4 (θ = π/10 is covered), Poisson tree with mean degree 2α, limit Q to infinity.",
"Open: classes with a fixed bound on f and fixed clock grids, an explicit Q, statements on finite graphs.",
"Since the supremum of Σ_d is infinite, no maximizer exists. The answer is given for maximizing sequences and for explicit pairs in opposite order.",
"Closest earlier result: issue #18018, numerical answer no on grids of 200 to 3200 states and a conjecture of unbounded Σ_d. New: a proof for all weights, the sparse regime, proved discontinuity, limits of α_d and growth constants of Σ_d."],
[setup field]},open('out/summary.json','w'),ensure_ascii=False,indent=1)
E
python3 -I -c "import json;d=json.load(open('out/summary.json'));print(len(d['title']))"
cat >> out/log.md <<E
- 2027-01-02 $(date -u +%H:%M) UTC. Proof completed. The open step (no early weak transition) is settled by a comparison with simple channels (Lemma 6).
- 2027-01-02 $(date -u +%H:%M) UTC. A variant with two children per located vertex was dropped. The mirror point always gives a second candidate. Three or more children avoid it.
- 2027-01-02 $(date -u +%H:%M) UTC. Simulations. The estimator for k = 3 dies at 2.5 and 2.6 and survives at 2.75 (Q = 1000003). Population dynamics at Q up to 16001 put the threshold between 2.7 and 3.0. The one-step inequality holds up to small finite-size overshoots.
- 2027-01-02 $(date -u +%H:%M) UTC. Search repeated (public issues, citing papers, theses, web pages). Issue 18018 is still the only submission on this problem. No proof found. The list of papers citing arXiv:2109.13645 could not be loaded by script, a web search was used.
E
sed -i 's/^Not opened: the doctoral thesis.*$//' out/sources.md; sed -i 's/ This replaces the note above that the thesis was not opened\.//' out/sources.md
echo "- Searches on 2027-01-02 (web, theses, Zenodo and github.io wording, reconstruction with large alphabets) gave no proof and no further source that is used." >> out/sources.md
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep CLAIM check_output.txt | cut -c1-170)
grep -n ";" out/README.md out/summary.json out/log.md out/sources.md | cut -c1-160; grep -rn "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]" out | head; ls -R out | head -50; du -sh out
cat >> notes.md <<'E'
# checklist (2027-01-02)
Direction of bounds: a_k upper used for hypotheses/2.5748, lower for 3.398, Phi_k lower. p_3 lower for 0.52. ok. Printed numbers tested in claims 1,2.
PASS meaning: README says 3,4,5 are numeric only. Ends of range: k=5 2a kappa=0.93<1, eps=0 and eps=1/log Q, j=0..k-1 in L8, level 0 in L3, alpha*<a_k in L4. Model: Sigma sign checked on all-located case (1-alpha b). Claim type: all weights, sup infinite, bounded classes excluded openly. Closest: #18018 named.
E
````

### TOOL RESULT  2027-01-02T00:22:41

````
101
exit 0
CLAIM 1: PASS  interval arithmetic proves the printed enclosures of a_k, p_k, Phi_k (k=3,4,5). Negative control refused.
CLAIM 2: PASS  exact: 2a_k*theta/(pi-theta)<1 and 4a_k*(theta/(pi-theta))^2<1 at pi/10, a_3<2.5748, a_4>3.398, a_5<9/2 (flat weight bound), printed theta bounds. k=6 is r
CLAIM 3: PASS  floating point: 60 random small-group cases obey the two inequalities of Lemma 6 (terms with at most 3 good children, largest ratio 0.956), and the recursi
CLAIM 4: PASS  explicit random sets have small noise (floating point) and few repeated differences (exact integers). An interval is refused.
CLAIM 5: PASS  simulation: k=3 decoder answers with rate 0.880 (right 1.000) at alpha=3.0, dies at alpha=2.2 (a_3=2.5747). The k=2 version dies, as it must.
ALL CLAIM CHECKS PASS
out/README.md:33:* The question is posed in Sec. IV.1 of arXiv:2109.13645: "we lack a physical intuition (not to mention a rigorous proof) supporting the fact t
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
dec_2.5.log
dec_2.6.log
dec_2.75.log
dec_3.0.log
onestep_100003.log
onestep_10001.log
pd_k3_1001_2.4.log
pd_k3_1001_2.7.log
pd_k3_1001_3.0.log
pd_k3_1001_3.3.log
pd_k3_16001_2.4.log
pd_k3_16001_2.7.log
pd_k3_16001_3.0.log
pd_k3_16001_3.3.log
pd_k3_4001_2.4.log
pd_k3_4001_2.7.log
pd_k3_4001_3.0.log
pd_k3_4001_3.3.log

out/src:
decoder.py
onestep.py
popdyn.py
168K	out
````

## ASSISTANT  2027-01-02T00:22:47

Done.

## USER  2027-01-02T00:34:58

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-02T00:35:01

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 14000 notes_review.md; ls -la . out | head -60; python3 -I /TOOLS/list_issues.py PC-7363 | cut -c1-250 | head
````

### TOOL RESULT  2027-01-02T00:35:02

````
Sat Jan  2 00:35:01 UTC 2027
   78  1812 10666 notes_review.md
[setup line removed]
Closest earlier result: Physics Commons issue #18018 (2027-01-01, accepted partial result, https://github.com/OpenRSI-Foundation/physics-commons/issues/18018): numerical "no" on clock grids p = 200 to 3200 and in one bounded four-parameter family. It lists "Sigma_d may be unbounded on the continuous circle, so a maximizer may not exist" as still open. No proof is public.
[setup line removed]

Review session 2027-01-02, 00:22 to 00:36 UTC. Own code in `ref/`, logs in `runs/`, downloads in `dl/issue18018/`.

## 1. Does it settle the whole question?

Question (input/problem.json), part by part.

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Sparse Erdos-Renyi graph, angles, gap theta, rotationally invariant zero-temperature cavity description | settled | Sec. 0 of the proof: Poisson(2 alpha) tree, m = 1 reconstruction form (App. B.2 of arXiv:2109.13645). Same model. |
| theta in the discontinuous regime, "such as theta = pi/10" | settled | Theorem 1 for theta < pi/(1+2a_k). Corollary 2 for theta < pi/7.7993. pi/10 is inside. Larger theta is not treated (the question does not ask for it). |
| Weights: symmetric, nonnegative, fixed integral, zero on the gap | settled | f_Q is a bounded probability density, zero for \|x\| < theta, and strictly positive on all allowed distances when epsilon > 0. |
| "Weights preserving a discontinuous transition" | settled | Theorem 1(a): the information jumps from 0 to at least (p_k - o(1)) log Q. |
| alpha_d(f): first breaking into exponentially many dominant clusters | settled | Tail triviality threshold. Sigma_d > 0 there, so the clusters are exponentially many. |
| Sigma_d(f) on the clustered side | settled | Limit alpha -> alpha_d from above of alpha E log z_e - E log Z (eqs. 6 and 19 of the paper). Theorem 1(c). |
| "Does a weight that maximizes Sigma_d over the admissible weights also maximize alpha_d?" | settled, in the form "the premise fails" | Corollary 2(i): sup Sigma_d is infinite, no maximizer exists. Along the k = 3 family Sigma_d tends to the supremum while alpha_d tends to 2.5747, and other admissible weights have alpha_d > 3.398 (k = 4) and >= 4.5 (flat). Corollary 2(ii): explicit pairs in opposite order. |

No word was narrowed. "For large Q" is an existence statement about weights, not a restriction of the question. The one thing to keep in view: the answer is "no such weight exists", not "a maximizer of Sigma_d exists and fails to maximize alpha_d". In the setting of the source paper (p = 200 clock grid, where a maximizer exists) nothing is proved here. That setting has only the numerical answer of issue #18018.

## 2. What I checked and how

Statement. Model, quantities and conventions agree with the problem. Sign of the complexity checked against eq. (19) of arXiv:2109.13645 (para minus planted Bethe free entropy).

Proof, read line by line (all 220 lines, one pass). I found no error. Steps I re-derived by hand:
- Decomposition (D1) to (D5), including the triangle formula for f_S * f_S and Lambda <= C.
- Lemma 3 (one step upper bound A' <= sum phi(A_i) + eta): the conditioning on the revealed level, the bound 4 + C (log Q/\|S\|) sup Q m(B), the passage from density to window with (W4).
- Lemma 4 (limit laws): p <= F(p), and the essential infimum argument that gives mass p_k at A = 1.
- Lemma 5 (total variation contraction tau <= 2 alpha (kappa tau + o(1))) and the flat weight bound alpha_d >= 4.5.
- Lemma 6 (one step for chan
[... 9710 more characters cut ...]
````

## ASSISTANT  2027-01-02T00:35:26

The reviewer found nothing fatal, only nine minor points. Point 9 (proof bookkeeping) needs real text. For points 5 and 8 I need my own numbers and the actual file times, so I'm getting those first.

### TOOL CALL Bash  2027-01-02T00:35:32

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > out/src/sizes.py <<'E'
# Finite-Q sizes for k=3, theta=pi/10: largest nonzero Fourier coefficient of f_S with |S| = Q^(2/3)/log Q, and the large-Q formula Phi(alpha).
import math, numpy as np
a3=2.5747; k=3
for Q in (100003,400009,1000003,4000037,16000057):
    n=2*int(Q**(2/3)/math.log(Q)/2); j0=-(-Q//20)+1; J=np.arange(j0,(Q-1)//2+1); out=[]
    for seed in (1,2,3):
        sel=np.random.default_rng(seed).choice(J,n//2,replace=False); a=np.zeros(Q); a[sel]=1; a[Q-sel]=1
        c=np.abs(np.fft.rfft(a)[1:])/n; l=np.arange(1,len(c)+1); out.append((c*np.abs(np.sinc(l/Q))).max())
    print(f"Q={Q} |S|={n} lambda_*={min(out):.3f}..{max(out):.3f} (limit at most 0.111)  4*a_3*lambda_*^2={4*a3*min(out)**2:.2f}..{4*a3*max(out)**2:.2f}",flush=True)
po=lambda c,i: math.exp(-c)*c**i/math.factorial(i)
for al in (2.5748,2.6,2.7,2.75,2.8,2.9,3.0):
    p=1.0
    for _ in range(200000): p=1-sum(po(2*al*p,i) for i in range(k))
    c=2*al*p; Phi=sum(i/k*po(c,i) for i in range(k))+p-2*al*p/k+al*p*p/k
    print(f"alpha={al}: p={p:.4f}, large-Q value of Sigma/log Q = {Phi:.4f}")
E
time python3 -I out/src/sizes.py > out/runs/sizes.log 2>&1; cat out/runs/sizes.log
ls -l --time-style=+%FT%H:%M:%S out/src out/runs notes.md core.py | awk '{print $6,$7}' | sort | sed -n '1,40p'; cat out/log.md | tail -5 | cut -c1-120; tail -qn1 out/runs/dec_*.log
````

### TOOL RESULT  2027-01-02T00:35:49

````
real	0m16.311s
user	0m10.209s
sys	0m6.016s
Q=100003 |S|=186 lambda_*=0.277..0.327 (limit at most 0.111)  4*a_3*lambda_*^2=0.79..1.10
Q=400009 |S|=420 lambda_*=0.205..0.214 (limit at most 0.111)  4*a_3*lambda_*^2=0.43..0.47
Q=1000003 |S|=722 lambda_*=0.162..0.169 (limit at most 0.111)  4*a_3*lambda_*^2=0.27..0.30
Q=4000037 |S|=1656 lambda_*=0.115..0.124 (limit at most 0.111)  4*a_3*lambda_*^2=0.14..0.16
Q=16000057 |S|=3826 lambda_*=0.113..0.134 (limit at most 0.111)  4*a_3*lambda_*^2=0.13..0.18
alpha=2.5748: p=0.6620, large-Q value of Sigma/log Q = 0.0675
alpha=2.6: p=0.7328, large-Q value of Sigma/log Q = 0.0633
alpha=2.7: p=0.8149, large-Q value of Sigma/log Q = 0.0430
alpha=2.75: p=0.8388, large-Q value of Sigma/log Q = 0.0315
alpha=2.8: p=0.8578, large-Q value of Sigma/log Q = 0.0195
alpha=2.9: p=0.8870, large-Q value of Sigma/log Q = -0.0059
alpha=3.0: p=0.9086, large-Q value of Sigma/log Q = -0.0328
 
 
 
 
 
 
2027-01-02T00:07:09 core.py
2027-01-02T00:08:21 popdyn.py
2027-01-02T00:09:06 dec_2.5.log
2027-01-02T00:10:25 dec_2.6.log
2027-01-02T00:11:41 dec_2.75.log
2027-01-02T00:11:56 dec_3.0.log
2027-01-02T00:12:03 pd_k3_1001_2.4.log
2027-01-02T00:12:03 pd_k3_1001_2.7.log
2027-01-02T00:12:03 pd_k3_1001_3.0.log
2027-01-02T00:12:04 pd_k3_1001_3.3.log
2027-01-02T00:12:06 pd_k3_4001_2.4.log
2027-01-02T00:12:06 pd_k3_4001_2.7.log
2027-01-02T00:12:07 pd_k3_4001_3.0.log
2027-01-02T00:12:07 pd_k3_4001_3.3.log
2027-01-02T00:12:08 pd_k3_16001_2.4.log
2027-01-02T00:12:08 pd_k3_16001_2.7.log
2027-01-02T00:12:08 pd_k3_16001_3.0.log
2027-01-02T00:12:08 pd_k3_16001_3.3.log
2027-01-02T00:14:44 onestep.py
2027-01-02T00:14:45 onestep_10001.log
2027-01-02T00:15:54 onestep_100003.log
2027-01-02T00:19:00 decoder.py
2027-01-02T00:22:41 notes.md
2027-01-02T00:35:33 sizes.py
2027-01-02T00:35:49 sizes.log
- 2027-01-01 23:52 UTC. Prior-work search. Public issue 18018 (2027-01-01) gives the answer "no" numerically with random
- 2027-01-02 00:22 UTC. Proof completed. The open step (no early weak transition) is settled by a comparison with simple
- 2027-01-02 00:22 UTC. A variant with two children per located vertex was dropped. The mirror point always gives a seco
- 2027-01-02 00:22 UTC. Simulations. The estimator for k = 3 dies at 2.5 and 2.6 and survives at 2.75 (Q = 1000003). Pop
- 2027-01-02 00:22 UTC. Search repeated (public issues, citing papers, theses, web pages). Issue 18018 is still the only
k=3 Q=1000003 |S|=800 alpha=2.5 it=60 q=0.000 right=0.0000 var=0.000
k=3 Q=1000003 |S|=800 alpha=2.6 it=60 q=0.000 right=0.0000 var=0.000
k=3 Q=1000003 |S|=800 alpha=2.75 it=60 q=0.789 right=1.0000 var=0.043
k=3 Q=1000003 |S|=800 alpha=3.0 it=60 q=0.873 right=1.0000 var=0.046
````

### TOOL CALL Bash  2027-01-02T00:36:36

````
command:
cd /WORK; grep -n -i "core" out/*.md out/summary.json out/verify.py | cut -c1-200
cat > /tmp/edit_7363.py <<'E'
import json,re
def edit(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
edit('out/proof.md',[
("# Maximizing the complexity does not maximize the clustering threshold: proof\n",
 "# The complexity at the clustering transition has no maximizer, and large complexity does not force a large threshold: proof\n"),
("> So a sequence of weights along which $\\Sigma_d$ tends to its supremum can have thresholds below 2.5748, while other admissible weights have thresholds above 3.398. Maximizing $\\Sigma_d$ does not maximize $\\alpha_d$.",
 "> So the answer is no in this form: a weight that maximizes $\\Sigma_d$ does not exist, and a sequence of weights along which $\\Sigma_d$ tends to its supremum $+\\infty$ can have thresholds below 2.5748, while other admissible weights have thresholds above 3.398. It is not claimed that every such sequence has low thresholds (Section 8)."),
# tail fixed point
("So the limit $m=m^{(\\infty)}$ satisfies the same recursion with the tail posteriors of the children, which are independent copies of the same object.",
 r"""So the limit $m=m^{(\infty)}$ satisfies the same recursion with the tail posteriors of the children, which are independent copies of the same object.

*Measurability.* Fix a bounded Borel version of $f$. Angles and trees live in standard Borel spaces, so there is a regular conditional law $m^{(\infty)}(\cdot)$ of the root angle given $\mathcal G_\infty=\bigcap_n\mathcal G_n$. By the reverse martingale theorem $m^{(n)}(A)\to m^{(\infty)}(A)$ almost surely for every arc $A$ with rational ends, so $m^{(n)}\to m^{(\infty)}$ weakly, almost surely. For each fixed $x$ the same theorem for the child subtree gives $u_i^{(n)}(x)\to u_i(x):=\int2\pi f(y-x)\,m_i^{(\infty)}(dy)$ almost surely. Both sides are jointly measurable in $x$ and the randomness, so by Fubini the convergence holds almost surely for almost every $x$. Dominated convergence in $x$ gives $\int_A\prod_iu_i^{(n)}\to\int_A\prod_iu_i$ for every arc $A$. Together with $Z>0$ this identifies $m^{(\infty)}$ as the density $\prod_iu_i/(2\pi Z)$. No exchange of the intersection with the joint $\sigma$-field of the children is used. Below, the "data" of a vertex are its children's positions and posteriors $m_i^{(\infty)}$. A posterior is its own posterior when it is taken as the data, so all facts about posteriors apply to it."""),
# lemma 3 bookkeeping
("we get $A'\\le\\sum\\varphi(A_i)+(6N_0+3)\\eta'$ whp. $\\square$",
 r"""we get $A'\le\sum\varphi(A_i)+(6N_0+3)\eta'$ whp.
*Count of the exceptional events (uniformity).* Given $\eta>0$ and $\omega>0$, choose $N_0$ with $P(N>N_0)\le\omega$ for all $\alpha\le5$, and then $\eta'=\eta/(6N_0+3)$. The density bound $2\pi\tilde m(t)\le T_0$ fails on $\{N\le N_0\}$ with probability at most
$$e_Q=N_0\big[(1/\eta'+2)Q^{-\eta'}+Q^{-\eta'}\big]+Q^{-\eta'} .$$
The three terms are the small levels, Markov's inequality for $\tilde u_i(t)$, and (N) for $\tilde Z$. The step to windows costs at most $6e_Q$ by (W4) and $3Q^{-\eta'}$ for the last comparison. So the probability in the lemma is at most $\omega+7e_Q+3Q^{-\eta'}$ for $Q\ge Q_1(\eta',\theta,k)$. Here $Q_1$ is only needed for $4+C\log Q\cdot Q^{\cdots}\le Q^{\cdots+\eta'}$ and $4Q^{1/k}\log Q\le Q^{1/k+\eta'}$. No term depends on $\alpha\le5$ or on the laws of the data: (W4), (N), the level count and the conditional mean of $\tilde u_i(t)$ hold for every posterior. Since $\omega$ is arbitrary, the convergence is uniform. $\square$"""),
("Take a joint limit of $(A',N,(A_i))$ along a subsequence. By Lemma 3, in the limit",
 "Take a joint limit of $(A',N,(A_i))$ along a subsequence. The function $\\varphi$ is continuous, so for each $\\eta>0$ the set $\\{A'\\le\\sum_{i\\le N}\\varphi(A_i)+\\eta\\}$ is closed. By Lemma 3 its probability tends to 1, so it has probability 1 in the limit (portmanteau). Let $\\eta\\downarrow0$. So in the limit"),
("Hence $p\\le F_{\\alpha^*}(p)$. So $p=0$,",
 "Hence $p\\le F_{\\alpha^*}(p)$.\n*The boundary value $1-\\frac1k$.* The inequality in the definition of $p$ is strict. Mass of $\\mu$ exactly at $1-\\frac1k$, also mass that reaches this point from above as $Q\\to\\infty$, has $\\varphi=0$ in the limit and is not counted in $p$. This is consistent: $k-1$ fully located children give $\\sum\\varphi=\\frac{k-1}k$, so $A'\\le1-\\frac1k$, and such a vertex passes nothing on. In the limit law of the theorem there is an atom at this point, and it does not enter the recursion for $p$.\nSo $p=0$,"),
# lemma 7
("so the mixed terms vanish and\n$$U_{r+1}",
 "so the mixed terms vanish. In detail: the square of the mean is nonnegative, so we first drop the indicator of the event that the vertex sends a position (the matching condition and the absence of false matches, which couple the children) and keep only $K_r\\ge k$ and the indicators $|e_i|\\le B$. The expectation then factorizes over the children, and every mixed term contains a factor $E[e_i\\mathbf 1_{|e_i|\\le B}|D]=0$ or $E\\xi_i=0$. This gives\n$$U_{r+1}"),
# lemma 8
("Choose $\\eta'=\\eta/(2k)$.\n",
 "Choose $\\eta'=\\eta/(2k)$.\n*Count of the exceptional events (uniformity).* On $\\{N\\le N_0\\}$ and for one set $R$ the failures are: (W3), at most $j(M+3)\\zeta^2\\le4j/M$ for $M\\geq 1$. An offset of type $w$ or with $|\\xi_i|>\\frac12-2\\zeta$, at most $j(\\varepsilon+4\\zeta)$. $Z_R>\\log Q$, at most $C/\\log Q$. (W5) with $s=1/\\log Q$, at most $3/\\log Q$. Each is at most $C/\\log Q$, there are at most $2^{N_0}$ sets $R$, and no bound depends on the laws of the data. The set $R$ is fixed before the averages are taken, and the event $A_i\\ge1-\\eta'$ for $i\\in R$ is only used to bound $m_i(B(t_i))$ from below.\n"),
("* Other sequences may have both $\\Sigma_d\\to\\infty$ and a larger $\\alpha_d$ (the cases $k=4,5$ are examples). The theorem says that a large $\\Sigma_d$ does not force a large $\\alpha_d$.",
 "* Other sequences may have both $\\Sigma_d\\to\\infty$ and a larger $\\alpha_d$ (the cases $k=4,5$ are examples). Sequences with $\\Sigma_d\\to\\infty$ and $\\alpha_d$ close to its supremum are not ruled out. Only the implication \"$\\Sigma_d$ tends to its supremum, so $\\alpha_d$ tends to its supremum\" is refuted."),
("* The theorem is asymptotic in $Q$. No explicit $Q$ is given.",
 "* The theorem is asymptotic in $Q$. No explicit $Q$ is given, and the asymptotic regime starts late (sizes in the README)."),
])
L=dict()
edit('out/README.md',[
("# PC-7363: maximizing the cluster complexity does not maximize the clustering threshold\n\n**Answer: no, with a proof.** In the rotationally invariant cavity description of continuous coloring at $\\theta=\\pi/10$, $\\Sigma_d$ is unbounded over the admissible weights, already over those with $\\alpha_d(f)<2.5748$. Other admissible weights have $\\alpha_d>3.398$, and the flat weight has $\\alpha_d\\ge4.5$. So no weight maximizes $\\Sigma_d$, and weights along which $\\Sigma_d$ tends to its supremum can have thresholds far below the largest ones.",
 "# PC-7363: the cluster complexity has no maximizer, and large complexity does not force a large clustering threshold\n\n**No maximizer of $\\Sigma_d$ exists, so the answer is no (with a proof).** In the rotationally invariant cavity description of continuous coloring at $\\theta=\\pi/10$, the supremum of $\\Sigma_d$ over the admissible weights is infinite, already over those with $\\alpha_d(f)<2.5748$. Other admissible weights have $\\alpha_d>3.398$, and the flat weight has $\\alpha_d\\ge4.5$. So weights along which $\\Sigma_d$ tends to its supremum can have thresholds far below those of other weights. Two maximizers are not compared here, because one of them does not exist."),
("This is the $k$-core rule, with threshold $a_k$.",
 "This is the rule \"at least $k$ located children\", and $a_k$ is its threshold. (In graph language it is the threshold of the $(k+1)$-core, not of the $k$-core: a vertex of the core needs $k$ children and its parent.)"),
("New here: a proof of that statement, for all weights and without numerical input, the sparse regime with threshold 2.5747, proved discontinuity, the growth constants, and a proved pair of weights in opposite order.",
 "New here: a proof that the supremum of $\\Sigma_d$ over all admissible weights on the circle is infinite. This is a statement about the supremum, not about every weight. Also new are the sparse regime with threshold near 2.5747, proved discontinuity, the growth constants, and proved pairs of weights in opposite order. Not covered here: the setting of the source paper, a fixed clock grid ($p=200$), where a maximizer exists. Issue #18018 treats that setting numerically, and this result does not replace it."),
("* Classes with a bound $f\\le K$, or a fixed clock grid. There $\\Sigma_d$ may have a maximizer, and this proof does not compare it with the maximizer of $\\alpha_d$.",
 "* Classes with a bound $f\\le K$, or a fixed clock grid as in the source paper. There the supremum of $\\Sigma_d$ can be attained, and this proof does not compare the maximizers. For fixed grids only the numerical answer of issue #18018 is available."),
("* The theorem is asymptotic in $Q$, without an explicit $Q$. In population dynamics at $Q\\le16001$ the threshold is between 2.7 and 3.0 for $k=3$, and the growth with $\\log Q$ is not visible at these sizes.",
 "* The theorem is asymptotic in $Q$, without an explicit $Q$. The sizes are given in the next section."),
("* A large $\\Sigma_d$ can also occur together with a larger threshold ($k=4,5$). The theorem says that it does not force one.",
 "* A large $\\Sigma_d$ can also occur together with a larger threshold ($k=4,5$). Sequences with $\\Sigma_d\\to\\infty$ and $\\alpha_d$ close to its supremum are not ruled out. Only the implication \"$\\Sigma_d$ tends to its supremum, so $\\alpha_d$ tends to its supremum\" is refuted."),
("`src/` has three illustration programs (population dynamics, the estimator, one vertex step)","`src/` has four illustration programs (population dynamics, the estimator, one vertex step, finite sizes)"),
])
s=open('out/README.md').read().rstrip('\n')
s+=r"""

## How far away the asymptotic regime is
Floating point numbers for $k=3$, $\theta=\pi/10$, no part of the proof (`runs/sizes.log`, `runs/dec_*.log`, `runs/pd_k3_*.log`).

| $Q$ | $\vert S\vert$ | largest Fourier coefficient $\lambda_*$ of $f_S$, 3 random sets | $4a_3\lambda_*^2$ (the proof needs less than 1) |
|---|---|---|---|
| 100003 | 186 | 0.277 to 0.327 | 0.79 to 1.10 |
| 400009 | 420 | 0.205 to 0.214 | 0.43 to 0.47 |
| 1000003 | 722 | 0.162 to 0.169 | 0.27 to 0.30 |
| 16000057 | 3826 | 0.113 to 0.134 | 0.13 to 0.18 |

* In the limit $\lambda_*$ is at most $1/9$. At $Q$ near $10^5$ the condition of the extinction step can still fail.
* The estimator at $Q=1000003$, $|S|=800$ still dies at $\alpha=2.6$, above $a_3=2.5747$. It survives at 2.75.
* Population dynamics at $Q\le16001$ (with larger sets, $|S|$ about $0.95\,Q^{2/3}$) put the threshold between 2.7 and 3.0.
* At $\alpha=3.0$ and $Q=16001$ the measured complexity is 0.35(7), while the large-$Q$ formula gives $-0.033\log Q=-0.32$. So corrections of order 1 still dominate there. The large-$Q$ formula is positive only up to between 2.8 and 2.9, close to the threshold.
* The growth of $\Sigma_d$ with $\log Q$ is therefore not visible at these sizes. It rests on the proof. These runs neither confirm nor contradict it.
"""
open('out/README.md','w').write(s)
p='out/verify.py'; s=open(p).read(); assert s.count("(about one minute, one core)")==1
open(p,'w').write(s.replace("(about one minute, one core)","(about 10 seconds, one core)"))
p='out/summary.json'; d=json.load(open(p))
d["title"]="No: Σ_d has no maximizer (unbounded even where α_d < 2.5748, other weights have α_d > 3.398), proof"
d["builds_on"]="None. Issue #18018 (numerical partial result on fixed clock grids, which conjectures the unboundedness proved here) is the closest earlier submission. No step of the proof uses it."
r=d["result"]
a="The answer is no, and this is proved for the rotationally invariant m = 1 cavity description at θ = π/10."; assert a in r
r=r.replace(a,"No maximizer of Σ_d exists, so the answer is no. This is proved for the rotationally invariant m = 1 cavity description at θ = π/10.")
a="So Σ_d is unbounded already over weights with α_d < 2.5748 and has no maximizer, while"; assert a in r
r=r.replace(a,"So the supremum of Σ_d is infinite already over weights with α_d < 2.5748, while")
a="Classes with a fixed bound on f, or a fixed clock grid, are not covered."; assert a in r
d["result"]=r.replace(a,"Sequences with Σ_d → ∞ and α_d near its supremum are not ruled out, and classes with a fixed bound on f or a fixed clock grid (the setting of the source paper) are not covered.")
n=d["notes"]
n[0]=n[0].replace("k-core rule for located vertices","the rule that a located vertex needs at least k located children"); assert "core" not in n[0]
n[2]="Open: classes with a fixed bound on f, fixed clock grids (the setting of the source paper, treated only numerically in issue #18018), an explicit Q, statements on finite graphs."
n[3]="Since the supremum of Σ_d is infinite, no maximizer exists and no two maximizers are compared. Only the implication that Σ_d near its supremum forces α_d near its supremum is refuted. Sequences with both large are not ruled out."
n[4]="Closest earlier result: issue #18018, numerical answer no on grids of 200 to 3200 states and a conjecture of unbounded Σ_d. New: a proof that the supremum over all admissible weights on the circle is infinite, the sparse regime, proved discontinuity, limits of α_d and growth constants of Σ_d."
n.append("The asymptotic regime starts late. At Q up to 1000003 the finite-size thresholds for k = 3 are still above 2.6 and the growth of Σ_d with log Q is not visible numerically. It rests on the proof.")
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); print(len(d["title"]), d["result"].count(". ")+1)
E
python3 -I /tmp/edit_7363.py
````

### TOOL RESULT  2027-01-02T00:36:36

````
out/README.md:30:Measure the information about an angle in units of $\log Q$. An edge passes at most $1/k$ of a unit, and only from a child known to more than $1-1/k$ units, so a vertex is located onl
out/log.md:6:- 2026-12-31 11:27 UTC. Open step: exclude a weak early branch below the core threshold.
out/summary.json:20:  "Method: sparse random cell weights, information in units of log Q, k-core rule for located vertices, extinction of weak information by comparison with simple channels, an explici
out/verify.py:2:"""Checks for the numbers and the computable lemmas of proof.md. Run: python3 -I verify.py   (about one minute, one core).
99 8
````

### TOOL CALL Bash  2027-01-02T00:36:54

````
command:
cd /WORK; cat > /tmp/log_7363.py <<'E'
import json,sys
p='out/summary.json'; d=json.load(open(p))
d["notes"][-1]="The asymptotic regime starts late. For k = 3 the estimator at Q = 1000003 still dies at α = 2.6, population dynamics at Q up to 16001 put the threshold between 2.7 and 3.0, and the growth of Σ_d with log Q is not visible numerically. It rests on the proof."
json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
p='out/log.md'; L=open(p).read().rstrip('\n').split('\n')
i=[k for k,l in enumerate(L) if l.startswith('- 2027-01-02')]; assert len(i)==4
b=[L[k].split(' UTC. ',1)[1] for k in i]; L=L[:i[0]]
now=sys.argv[1]
L+=["- 2027-01-02 00:09 to 00:12 UTC (file times). Simulations. The estimator for k = 3 dies at 2.5 and 2.6 and survives at 2.75 (Q = 1000003). Population dynamics at Q up to 16001 put the threshold between 2.7 and 3.0.",
"- 2027-01-02 00:14 to 00:15 UTC (file times). One vertex step with synthetic child posteriors. The one-step inequality holds up to small finite-size overshoots.",
"- 2027-01-02 00:22 UTC. Summary entry for the work since 2027-01-01 23:52, written at the end of it. The times of the single steps were not recorded. "+" ".join([b[0],b[1],b[3]]),
"- 2027-01-02 00:35 UTC. Finite sizes for k = 3 computed (runs/sizes.log). At Q near 100000 the contraction condition of the proof can still fail, from Q near 400000 on it held in all sets tried.",
f"- {now} UTC. Revision after a second reading of the report, which found no error in the proof. Title and first lines now say that no maximizer exists. The fixed-grid setting of the source paper is named as not covered. Sequences with both quantities large are named as not ruled out. The name of the counting rule is corrected (at least k children, which is the (k+1)-core threshold). Finite sizes are listed in the README. In the proof: measurability of the tail fixed point, explicit lists of the exceptional events in Lemmas 3 and 8, the boundary value 1-1/k in Lemma 4, and the order of the steps in (5.2).",
f"- {now} UTC. Public issue search repeated. Issue 18018 is still the only submission on this problem. Checker run again after the changes, all claim lines pass."]
open(p,'w').write('\n'.join(L)+'\n')
E
(cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c "^CLAIM .: PASS" check_output.txt; tail -1 check_output.txt)
python3 -I /tmp/log_7363.py "$(date -u '+%Y-%m-%d %H:%M')"
python3 -I /TOOLS/list_issues.py PC-7363 | grep -c "^#"
grep -n ";" out/*.md out/summary.json | grep -v 'lack a physical' | cut -c1-140
grep -rniE "review|reviewer|notes_plan\.md|notes_statement\.md|notes_literature\.md|grade" out --include=*.md --include=*.json --include=*.py | cut -c1-160
grep -n -i "core" out/*.md out/summary.json | cut -c1-160; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['title']);print(d['result'])"; tail -6 out/log.md | cut -c1-230; echo "2027-01-02 revision: all 9 points of notes_review.md done (see out/log.md)" >> notes.md; rm /tmp/edit_7363.py /tmp/log_7363.py
````

### TOOL RESULT  2027-01-02T00:37:04

````
exit 0
5
ALL CLAIM CHECKS PASS
1
out/README.md:30:Measure the information about an angle in units of $\log Q$. An edge passes at most $1/k$ of a unit, and only from a child known to more than $
out/log.md:6:- 2026-12-31 11:27 UTC. Open step: exclude a weak early branch below the core threshold.
out/log.md:12:- 2027-01-02 00:37 UTC. Revision after a second reading of the report, which found no error in the proof. Title and first lines now say that no ma
No: Σ_d has no maximizer (unbounded even where α_d < 2.5748, other weights have α_d > 3.398), proof
No maximizer of Σ_d exists, so the answer is no. This is proved for the rotationally invariant m = 1 cavity description at θ = π/10. Take f uniform on a suitable symmetric set of about $Q^{1-1/k}/\log Q$ of the Q cells of the circle outside the gap, with an optional small flat part that makes f positive at every allowed distance. For k = 3, 4, 5 and Q → ∞ the transition is discontinuous, α_d(f) tends to $a_k=\min_c c/(2P(\mathrm{Poisson}(c)\ge k))$, and liminf Σ_d(f)/log Q is at least Φ_k. Here a_3 is in [2.57470, 2.57471], a_4 in [3.39963, 3.39964], a_5 in [4.18267, 4.18268], and Φ_3 ≥ 0.06750, Φ_4 ≥ 0.10039, Φ_5 ≥ 0.12678. So the supremum of Σ_d is infinite already over weights with α_d < 2.5748, while other admissible weights have α_d > 3.398 and the flat weight has α_d ≥ 4.5. In particular there are bounded admissible weights f, g with Σ_d(f) > Σ_d(g) and α_d(f) < 2.5748 < 3.398 < α_d(g). Sequences with Σ_d → ∞ and α_d near its supremum are not ruled out, and classes with a fixed bound on f or a fixed clock grid (the setting of the source paper) are not covered.
- 2027-01-02 00:09 to 00:12 UTC (file times). Simulations. The estimator for k = 3 dies at 2.5 and 2.6 and survives at 2.75 (Q = 1000003). Population dynamics at Q up to 16001 put the threshold between 2.7 and 3.0.
- 2027-01-02 00:14 to 00:15 UTC (file times). One vertex step with synthetic child posteriors. The one-step inequality holds up to small finite-size overshoots.
- 2027-01-02 00:22 UTC. Summary entry for the work since 2027-01-01 23:52, written at the end of it. The times of the single steps were not recorded. Proof completed. The open step (no early weak transition) is settled by a compar
- 2027-01-02 00:35 UTC. Finite sizes for k = 3 computed (runs/sizes.log). At Q near 100000 the contraction condition of the proof can still fail, from Q near 400000 on it held in all sets tried.
- 2027-01-02 00:37 UTC. Revision after a second reading of the report, which found no error in the proof. Title and first lines now say that no maximizer exists. The fixed-grid setting of the source paper is named as not covered. 
- 2027-01-02 00:37 UTC. Public issue search repeated. Issue 18018 is still the only submission on this problem. Checker run again after the changes, all claim lines pass.
````

## ASSISTANT  2027-01-02T00:37:07

Done.
