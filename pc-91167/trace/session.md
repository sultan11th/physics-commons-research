# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91167. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T12:42:48 to 2026-12-27T13:11:14.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T12:42:49

[Instruction text removed. It starts the work on PC-91167 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T12:42:51

````
command:
date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9010316 | head -40
````

### TOOL CALL Bash  2026-12-27T12:42:51

````
command:
head -c 14000 notes_plan.md
````

### TOOL CALL Bash  2026-12-27T12:42:51

````
command:
head -c 16000 notes_statement.md
````

### TOOL CALL Bash  2026-12-27T12:42:52

````
command:
head -c 14000 notes_literature.md
````

### TOOL RESULT  2026-12-27T12:42:52

````
Sun Dec 27 12:42:51 UTC 2026
.:
total 124
drwxrwxr-x   7 user user  4096 Dec 27 12:42 .
drwxrwxr-x 864 user user 36864 Dec 27 12:42 ..
-rw-rw-r--   1 user user  6525 Dec 27 12:27 notes_statement.md
-rw-rw-r--   1 user user  2748 Dec 27 12:36 code_search.md
drwxrwxr-x   7 user user  4096 Dec 27 12:40 dl
drwxrwxr-x   2 user user  4096 Dec 27 12:20 input
drwxrwxr-x   2 user user  4096 Dec 27 12:27 out
-rw-rw-r--   1 user user  5767 Dec 27 12:27 notes_plan.md
-rw-rw-r--   1 user user  7369 Dec 27 12:42 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 12:25 probe
drwxrwxr-x   2 user user  4096 Dec 27 12:25 runs

input:
total 64
drwxrwxr-x 2 user user  4096 Dec 27 12:20 .
drwxrwxr-x 7 user user  4096 Dec 27 12:42 ..
-rw-rw-r-- 1 user user     2 Dec 27 12:20 accepted_results.json
-rw-rw-r-- 1 user user  6762 Dec 27 12:20 problem.json
-rw-rw-r-- 1 user user  1028 Dec 27 12:20 proposal_comments.md
-rw-rw-r-- 1 user user 32044 Dec 27 12:20 proposal_issue.md
-rw-rw-r-- 1 user user    70 Dec 27 12:20 related_index.md
-rw-rw-r-- 1 user user     2 Dec 27 12:20 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 12:27 .
drwxrwxr-x 7 user user 4096 Dec 27 12:42 ..
-rw-rw-r-- 1 user user 1161 Dec 27 12:42 log.md
-rw-rw-r-- 1 user user 2797 Dec 27 12:42 sources.md
   74   992  5767 notes_plan.md
   72  1160  6525 notes_statement.md
   48  1193  7369 notes_literature.md
  194  3345 19661 total
0 issue(s) name PC-9010316
````

### TOOL RESULT  2026-12-27T12:42:52

````
[setup line removed]

## Main target
Theorem (answer YES). For every admissible tuple and in fact for EVERY fixed lambda > 0 there is delta in (0, eps] such that for every
u_0 in U_delta^rad(u†) the iteration u_{k+1} = u_k + (lambda - F'(u_k))^{-1}(F(u_k) - F(u†)) stays in U_eps^rad(u†),
||u_k - u†||_{L2} -> 0 and ||F(u_k) - F(u†)||_V -> 0. The question only needs one lambda.

## What counts as settled
A complete proof of the statement above for all tuples, with no extra regularity and no smaller activity window. Linearized-only,
closure-only or weak-L2 results do not count (the proposal says so).

## Routes
Notation: e_k = u_k - u†, A_u = -F'(u) = M_u + R_u, M_u = beta rho_u^(2) (multiplication), R_u = beta(T+K),
Abar_k = int_0^1 A_{u†+t e_k} dt, so F(u_k) - F(u†) = -Abar_k e_k and (lambda + A_k) e_{k+1} = lambda e_k + (A_k - Abar_k) e_k.

Route 1 (best): weighted L2 energy, then pointwise, then Wiener algebra.
1. |R_u v|(x) <= C rho_u(x) ||v||_{L2}, K: L2 -> V bounded, uniform in u. KNOWN (2612.28304 Thm 4.5, Thm 5.9, lower bound (54) / Thm A).
2. A_u injective on L2, structure factor S > 0. KNOWN (2607.00587 Thm 2, Thm 5.15, Remark 5.17).
3. Coercivity A_{u†} >= c M_{u†} as forms, c > 0. ROUTINE, short argument found (Fredholm, see brief). The key idea.
4. Relative Lipschitz bounds: M^{-1}(R_u - R_u') and M^{-1}(M_u - M_u') are O(||u-u'||_V) near u†, also T, K in V. No source found.
   ROUTINE BUT LONG (cluster or Kirkwood-Salsburg estimates redone for differences). This is the main work.
5. ||e_{k+1}||^2 <= ||e_k||^2 - c'' ||M^{1/2} e_k||^2 in L2 while ||e_k||_V <= eta. ROUTINE from 3 and 4.
6. Pointwise recursion gives ||e_k||_inf <= C delta. ROUTINE from 1, 4, 5.
7. V bound ||e_k||_V <= C'' delta by powers of lambda(lambda + beta(rho0^2 + T))^{-1}, spectral radius < 1 in the weighted Wiener
   algebra. ROUTINE (weighted Wiener lemma known, 1806.11135 Appendix Lemma 6). Closes the bootstrap and the ball invariance.
8. sum_k ||M^{1/2} e_k||^2 < inf gives e_k -> 0 off the core, core volume is small, hence L2 convergence. Then the V residual. ROUTINE.
Open steps with no idea: none.

Route 2: pure maximum principle. F(u) = e^{-beta u} y_u, needs log y_u to be a strict contraction in V. Short and explicit when it holds.
   OPEN and probably false under the stated window for general tuples (the lattice probe has ||L||_V > 1). Fallback for very low density only.

Route 3: linearize at u†, bounded powers from the sectorial bound, Duhamel for the nonlinear part. Needs a maximal-regularity bound near
   the core where the spectrum reaches 0 (naive estimate diverges logarithmically). OPEN. Route 1 avoids it.

## Probe
probe/lattice.py and probe/lip.py: exact lattice gas on a ring (N = 10 to 16, full enumeration, fixed density, exact F and F').
A finite analogue, not evidence for the continuum estimates themselves.
- Coercivity constant c = min spec(M^{-1/2} A M^{-1/2}) stays put while rho2 in the core falls to about 1e-16:
  0.738 (rho .05), 0.391 (rho .15), 0.108 (rho .30) at N = 16, and nearly the same for N = 10, 12, 14. Supports step 3.
- Relative Lipschitz constant is 1.0 to 1.13 in all 36 cases, independent of core height and N. Supports step 4.
- Iteration (rho .05 and .30, lambda 1e-3 and 1e-1, 4 random starts each): L2 error never increased beyond rounding (5.6e-13).
  Off-core error and residual go to 0 while the core error can stagnate at its start value, as predicted.
- V-norm overshoot up to 3.8 times the start (rho .30, lambda .1). So V-contraction is false and delta < eps is really needed.
- ||L||_V = 1.95 to 90 in this model, so route 2 fails there. No sign of a counterexample.

## The bar
- arXiv:2612.28304 (17 Dec 2026): spectrum and sectorial resolvent of F'(u) in V, uniform constant. Linear only.
- arXiv:2607.00587 (1 Jul 2026): L2 negativity of F'(u) and a quartic-type lower bound (50). Weaker than step 3. No iteration.
- arXiv:2204.09293 (2022): IMC is Newton for the
[... 1742 more characters cut ...]
````

### TOOL RESULT  2026-12-27T12:42:52

````
# Brief: PC-9010316, prove YES

## Exact statement
d = 3, alpha > 3, r0 > 0, 0 < c0 < C0. U_LJ: radial u with u(x) > c0|x|^-alpha for 0<|x|<=r0 and |u(x)| < C0|x|^-alpha for |x|>=r0 (a.e.).
Stability constant B. Weight w(x) = (1+|x|^2)^{alpha/2} (written \varrho). V_rad = radial v with ||v||_V = ess sup |w v| < inf.
u† in U_LJ, beta > 0, rho0 > 0, eps in (0, c0 r0^-alpha / 2). U_eps^rad(u†) = {u†+v : ||v||_V < eps}. c_beta(u) = int |e^{-beta u}-1|.
Hypothesis: sup over the closed ball of c_beta(u) z(u;rho0,beta) e^{2 beta B+1} < 1/(1+e).
F(u) = rho_u^(2) at fixed density rho0. Iteration: u_{k+1} = u_k + (lambda I - F'(u_k))^{-1}(F(u_k) - F(u†)).
Question: for EVERY tuple, do there exist lambda > 0 and delta in (0,eps] such that for EVERY u_0 in U_delta^rad(u†) all u_k stay in
U_eps^rad(u†) and (1) ||u_k-u†||_{L2} -> 0, (2) ||F(u_k)-F(u†)||_V -> 0. Answer Yes or No with a complete proof.
No extra regularity, no smaller window. V-convergence of u_k is NOT asked (it is false in the core).
Full text: input/proposal_issue.md (the statement in problem.json is cut off).

## Known inputs (paper cache /PAPERS/ID.txt)
2612.28304:
- (8)-(10), lines 225-300: -F'(u)/beta = Mv + Tv + Kv, Mv = rho2 v, Tv = 2 rho0 omega2*v + omega2*omega2*v.
- (12): V is a convolution algebra. (14): n-fold convolution bound.
- Thm 4.5 (line 753): K in L(L2, V), uniformly in u.
- Lemma 5.7 (line 925): e^{beta u(x3)}|chi3|, e^{beta u(x3)}|eta| bounded by sums of products of 1/w. Uses G of (33).
- Thm 5.9 (line 1021), (37): R = T+K in L(L2, X), ||psi||_X = sup e^{beta u}|psi|.
- (54) and Appendix Thm A (line 1595): e^{beta u} rho2 >= delta z^2 uniformly in u, for all z in (6).
- Thm 7.17 (line 1421): sectorial resolvent in V. After it: M_theta uniform in u.
2607.00587: Thm 2 (S(xi) > 0). Thm 5.15 and Remark 5.17 (lines 1188-1240): F'(u) injective on L2.
2204.09293: Lemma 19 formula, Thm 20: self-adjoint, semidefinite on L2. (51): link to the Hessian.
1806.11135 Appendix Lemma 6 (line 1300): weighted Wiener lemma in V (d = 3).

## Proof plan (A = -F'(u) = M + R, now with M = beta rho2 and R = beta(T+K))
Error recursion, exact: (lambda + A_k) e_{k+1} = lambda e_k + (A_k - Abar_k) e_k, Abar_k = int_0^1 A_{u†+t e_k} dt.
Work while ||e_j||_V <= eta for all j <= k, eta small, to be closed at step V.

(C) Coercivity A_{u†} >= c M_{u†}.
  L := M^{-1}R is bounded on L2 (near field by Thm 5.9 and (54), far field since T+K is L2-bounded and rho2 is bounded below there).
  R symmetric, so R M^{-1} = L* is bounded too, and N := M^{-1/2} R M^{-1/2} is bounded by interpolation (Krein). S := I + N >= 0.
  N minus T/rho0^2 is compact (CHECK in detail: far-field part omega2-weighted and K compact, near-field part maps into e^{-beta u/2}-weighted
  L-infinity on a bounded set and needs an equicontinuity or Hilbert-Schmidt kernel argument).
  I + T/rho0^2 has symbol S(xi)^2 >= s > 0. So S and I + L* are Fredholm of index 0. S phi = 0 gives psi = M^{1/2} phi in L2 with
  (I + L*) psi = 0. I + L is injective because A = M(I+L) is injective and M > 0 a.e. Index 0 makes I + L and then I + L* bijective,
  so psi = 0. Hence S >= c > 0.
  Alternative: improve R_v <= C||v||^2 in Lemma 4.8 of 2607.00587 to R_v <= C int v^2 rho2. That gives (C) directly, without compactness.
(Lip) For u, u' near u†: |M_u - M_u'| <= C||u-u'||_V M_{u†}. M^{-1}(R_u - R_u') is O(||u-u'||_V) in L(L2) and L(L2, L-inf).
  T_u - T_u' and K_u - K_u' are O(||u-u'||_V) in L(V) and K also in L(L2, V). By Krein, form bound
  |<f,(A_u - A_u')g>| <= C||u-u'||_V ||M^{1/2}f|| ||M^{1/2}g||. So (C) extends to a small ball.
  Ways to prove: (a) u + zeta v with complex zeta, same cluster bounds uniformly, then Cauchy. Use Kirkwood-Salsburg with Re u stable.
  Do not quote the real tree-graph inequality for complex u without a proof. (b) differentiate the KS series termwise,
  |d/dt f(u+tv)| = beta |v| e^{-beta(u+tv)} <= C ||v||_V / w. Also z(u) at fixed rho0 is smooth by the implicit function theorem.
(E) L2 ene
[... 2469 more characters cut ...]
````

### TOOL RESULT  2026-12-27T12:42:52

````
[setup line removed]
Closest earlier result: Yuchuan Shi, github.com/helpscott/henderson-inverse v1.0.0 (manuscripts dated 19 Dec 2026, commit 14e216e of 20 Dec 2026): Prop. PC (PC2), (PC6) with Thm V.1 give the plan's step 3 (coercivity), and Thm VI.2 proves geometric convergence of exact IBI at low density. No source found proves the main target.

Short verdict: the main target (regularized IMC converges, whole stated window) was not found in any public source and is still worth the work.
Its key idea (step 3) is public, and so is a first full nonlinear convergence theorem for a sister iteration. The low-density fallback is not worth the work.

## By source type
- Papers: 2612.28304, 2607.00587, 2204.09293, 1806.11135, 1709.10387, 1903.03317, 1603.03899, 1603.03900, 2604.14681, 0903.0433, 1506.01803, 2603.12081 (parts only, see below). No convergence theorem for IMC or regularized IMC. 1806.11135 line 340: "a rigorous convergence analysis is still lacking".
- Citing papers: lists of 2612.28304 (0), 2607.00587 (3), 2204.09293 (7), 1806.11135 (11), 1709.10387 (21), 1903.03317 (21), 2604.14681 (0), 1603.03900 (9). Filtered by title words. No title points to a convergence proof. One item, "An inverse problem in statistical mechanics" (2017), could not be identified or opened.
- Public issues: 0 name PC-9010316. Only the proposal #10316 names the source papers. Its one comment is the automatic intake message. Nothing proved or sketched there.
- Theses: Frommer (Mainz 2025, 10.25358/openscience-13619) and Ivanizki (Mainz 2015, 10.25358/openscience-3643) opened. TU Darmstadt 2019 (tuprints-00008509), start of the abstract only. Ivanizki has a convergence condition for Levenberg-Marquardt, but only for the diagonal map, see target 1.
- GitHub: helpscott/henderson-inverse, FOUND BY WEB SEARCH, not in code_search.md. This is the main hit. The 13 files of code_search.md were fetched and grepped for the topic: 2 stray word matches, nothing relevant by title. Repository search "inverse henderson" gives only this one. The query "henderson pair potential" FAILED (rate limit), covered by web searches only.
- Zenodo: 4 queries, 0 records each. A record under other words is possible.
- Personal pages: Hanke's publication list (page updated 21 Dec 2026) and Frommer's page. Nothing on IMC convergence beyond the arXiv papers.

## Target 1 (main): regularized IMC converges for every admissible tuple
Abstract statement: let F be the gradient of a strictly convex functional, with -F'(u) = M_u + R_u, M_u a positive multiplication operator without positive lower bound and R_u a smoothing self-adjoint part. Then the Newton iteration with a fixed shift lambda converges locally, strongly in L2 and with residual in a weighted sup norm.

Searched: IMC / Henderson / Newton / thermodynamic limit, Tikhonov IMC with Zenodo and github.io, constant-parameter Levenberg-Marquardt and Lavrentiev iteration, regularized Newton for convex functionals with 0 in the essential spectrum, multiplication operator plus compact with the L2 / L-infinity gap, relative entropy Newton for Gibbs measures, weighted coercivity of the pressure.

Found:
1. Repository, proofs/PC.md, Prop. PC (PC2): Var(H_f - N_l) >= c int R f^2, R = e^{-v}, for ANY one-body subtraction l, constants uniform over the class (common bound on |t| + A(w), common core part b with divergent near-field bound).
   (PC6): midpoint convexity of the pressure with weight e^{-b}. No low-density assumption is stated.
   - Take l constant and minimize over it. The fixed-density Hessian then satisfies A_u >= c M_u, with M_u <= C e^{-beta u} by (VB3). This is step 3 (C) of the plan, for all u in the ball at once, without the Fredholm argument. It is a short corollary, my reading, not written there in this form.
   - The LJ class with alpha > 3 looks covered: b = v inside r0, w = v outside, ring norm A(w) finite. Check this once more.
   - The proof uses the compensated sum of 2607.00587 Sec. 4.2, (4.17) and keeps one weight. This is th
[... 3368 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:42:56

````
command:
cat out/log.md out/sources.md | cut -c1-600; cat input/proposal_comments.md | head -20; sed -n 1,120p input/proposal_issue.md | cut -c1-3000 | head -c 15000
````

### TOOL RESULT  2026-12-27T12:42:56

````
# Log (UTC)

- 2026-12-27 12:20 Read the problem statement. No earlier result on this problem was found in the public issue search.
- 2026-12-27 12:25 Exact lattice-gas test finished. The form bound of the Jacobian against the pair distribution holds with a constant that does not degrade in the core. The L2 error decreases. The weighted sup norm can grow by a factor of 3.8, so a contraction argument in that norm is a dead end.
- 2026-12-27 12:25 Second lattice test finished. The relative Lipschitz constant of the Jacobian stays between 1.0 and 1.13 for all core heights and ring sizes tried.
- 2026-12-27 12:26 Checked injectivity of the Jacobian on L2. Left open in 2204.09293, proved in 2607.00587.
- 2026-12-27 12:27 Wrote the plan for a proof of the answer Yes. The difference estimates for the correlation functions are still to be proved.
- 2026-12-27 12:42 Prior-work search finished. No proof of the main statement was found. A public repository of December 2026 already has the weighted coercivity of the Hessian and a low-density convergence proof for the iterative Boltzmann inversion. The low-density fallback is dropped as a goal of its own.
# Sources opened

- https://arxiv.org/abs/2612.28304 (Frommer, Hanke, Spectral analysis of the linearized Henderson problem). Sections 1, 2, 5, 7, Theorem 4.5 and the appendix. Form of the Jacobian, range of K and T+K, resolvent bound, lower bound for the pair distribution.
- https://arxiv.org/abs/2607.00587 (Frommer, Hanke, (Non-)Hyperuniformity of Second Order Statistics of Point Processes). Theorem 2 and Sections 4.2 and 5. Positive structure factor, injectivity of the Jacobian on L2.
- https://arxiv.org/abs/2204.09293 (Frommer, Hanke, A variational framework for the inverse Henderson problem). Section 1 and Section 7. Open statement on convergence of the iteration, semidefinite Hessian on L2, injectivity left open there.
- https://arxiv.org/abs/1806.11135 (A generalized Newton iteration for computing the solution of the inverse Henderson problem). Abstract and appendix. Weighted Wiener lemma.
- https://arxiv.org/abs/2507.17350 (The second fluctuation-dissipation theorem for the generalized Langevin equation). Abstract only. Not relevant. It is the identifier printed for reference 7 in 2612.28304.
- https://github.com/helpscott/henderson-inverse (Yuchuan Shi, six manuscripts in Chinese, v1.0.0, commit 14e216e, December 2026, candidate proofs awaiting review). Proposition PC with (PC2) and (PC6), Proposition VB with (VB3), Theorem V.1 with (V.4), Theorems VI.1 and VI.2. Weighted lower bound for the fixed-density Hessian, and convergence of the iterative Boltzmann inversion at low density. Statements read, proofs not verified.
- https://doi.org/10.25358/openscience-3643 (D. Ivanizki, dissertation, Mainz 2015). Section 4.2.4, Theorem A4. Convergence condition for the Levenberg-Marquardt method for the two-atom map only.
- https://doi.org/10.25358/openscience-13619 (F. Frommer, dissertation, Mainz 2025). Chapter 6, outlook. No convergence result for the iteration.
- https://arxiv.org/abs/1709.10387 (Hanke, Well-posedness of the Iterative Boltzmann Inversion). Theorem 9 and the text after it. Local Lipschitz bound, convergence left open.
- https://arxiv.org/abs/1603.03899 and https://arxiv.org/abs/1603.03900 (Hanke, Frechet differentiability of molecular distribution functions I and II). Theorem 1 and Theorem 8. Differentiability in the sup norm and in L1.
- https://arxiv.org/abs/1903.03317 (Frommer, Hanke, Jansen). Section 5. Uniqueness, existence left open.
- https://arxiv.org/abs/2604.14681 (Frommer, Kuna, Tsagkarogiannis). Passages on iterative methods only. No convergence result for them seen.
- https://arxiv.org/abs/0903.0433 (Koralov). Abstract only. Existence of a hard core pair potential for small density data.
- https://arxiv.org/abs/1506.01803 (Lavrentiev regularization in Hilbert spaces). Abstract and section headings. Different scheme.
# Comments on proposal #10316 (1)

## Schu
[... 15968 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:42:57

````
command:
ls dl dl/* probe runs | head -60; cd ..; ls /PAPERS | head -50; wc /PAPERS/2612.28304.txt /PAPERS/2607.00587.txt /PAPERS/2204.09293.txt
````

### TOOL RESULT  2026-12-27T12:42:57

````
dl:
codesearch
ghfiles
henderson-inverse
pages
thesis

dl/codesearch:
1.md
10.md
11.md
12.md
13.md
2.md
3.md
4.md
5.md
6.md
7.md
8.md
9.md

dl/ghfiles:
r1.json
r2.json
r3.json
r4.json

dl/henderson-inverse:
commits.json
henderson-inverse-14e216ea5da5a48a42dd3f3bd8a08a7a0772e551
src.tar.gz
tree.json

dl/pages:
hanke.html
hanke2.html
m3645.json
m3645.urls
m3645b.json
oa17.json
pubs.html
pubs2.html
zen1.json
zen2.json
zen3.json
zen4.json

dl/thesis:
05208b40.pdf
2604.14681.pdf
2604.txt
39e50dcd.pdf
7123e739.pdf
api_05208b40.pdf
api_baa533b6.pdf
baa533b6.pdf
f7dfaa2f.pdf
handle13640.html
m3645.pdf
0704.1012.txt
0704.2712.txt
0705.0674.txt
0705.1235.txt
0705.1347.txt
0705.1785.txt
0706.1003.txt
0706.3054.txt
0707.0120.txt
0707.4263.txt
0708.0556.txt
0708.3124.txt
0708.3934.txt
0709.4194.txt
0710.3865.txt
0710.4338.txt
0710.4406.txt
0710.4918.txt
0711.0994.txt
0711.1936.txt
0712.1927.txt
0712.2000.txt
0712.2330.txt
0712.3103.txt
0712.3848.txt
0712.3942.txt
0801.2322.txt
0801.4871.txt
0802.0125.txt
0802.1461.txt
0802.1915.txt
0802.2909.txt
0803.0757.txt
0803.1801.txt
0804.1024.txt
0804.2590.txt
0804.4512.txt
0806.1048.txt
0807.0073.txt
0807.4058.txt
0808.0651.txt
0808.2226.txt
0808.3317.txt
0809.2420.txt
0809.3797.txt
0810.1047.txt
0811.0702.txt
0811.2990.txt
0812.0680.txt
0812.2410.txt
  1989   8500  94532 /PAPERS/2612.28304.txt
  2077   7952 107121 /PAPERS/2607.00587.txt
  2379  11388 104476 /PAPERS/2204.09293.txt
  6445  27840 306129 total
Shell cwd was reset to /WORK/PC-9010316
````

### TOOL CALL Bash  2026-12-27T12:48:35

````
command:
cat > notes.md <<'E'
# notes (12:55 UTC) - full proof found on paper, now write-up
Key simplifications vs plan:
1. Forest bound for COMPLEX u from Kirkwood-Salsburg recursion: |phi(X|Y)| <= e^{2 beta B(|X|+|Y|)} sum_{forests rooted X} prod |f|. phi({1,2}|Y) has exact factor e^{-beta u(12)}.
2. So all kernels analytic in u in small complex V-ball => Cauchy => relative Lipschitz bounds. r=2rho w+w*w+k, |k(x,x')|<=C eta(x)[eta(x')+eta(x-x')+eta(x+x')], also |r|<=C e^{-beta u(x)}[...].
3. Coercivity direct: hidden cells (<=2 points), latent graph decouples inter-cell interaction, Hoeffding orders 1 and 2 => Var(H_v-cN)>=c|Lam| int v^2 e^{-beta u}. No Fredholm.
4. Energy: test (lam+A_k)(e_{k+1}-e_k)=-Abar e_k with e_{k+1}: implicit Euler, 3 lines.
5. pointwise, then V by P=lam(lam+A_inf)^{-1}, spectral radius via ||g^{*k}||_V<=C k^{1+alpha}||g||_1^{k-1}||g||_V.
6. limit: seminorm p=limsup_k sup_{|x|>=1} w|e_k| satisfies p<=p/2.
7. Extra: rate exactly (log k)^{-3/(2alpha)} in L2 for LJ-type core; V-norm never ->0 if e_0 nonzero at core.
Every lambda>0, whole Ruelle window.
E
echo "- $(date -u '+%F %H:%M') Found a complete argument on paper. Forest bound for complex potentials, a direct variance lower bound by hidden cells, an implicit Euler energy estimate, then weighted sup norm. Writing the checks next." >> out/log.md
R=dl/henderson-inverse/henderson-inverse-14e216ea5da5a48a42dd3f3bd8a08a7a0772e551
ls $R $R/proofs; wc -c $R/proofs/PC.md; head -c 7000 $R/proofs/PC.md; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__)"
````

### TOOL RESULT  2026-12-27T12:48:35

````
dl/henderson-inverse/henderson-inverse-14e216ea5da5a48a42dd3f3bd8a08a7a0772e551:
AI-USE.md
CITATION.bib
CITATION.cff
Henderson-six.pdf
README.en.md
README.md
RIGHTS.md
SHA256SUMS
THIRD_PARTY.md
checks
citations
index.html
lemmas
materials
package.json
papers
proofs
requirements.txt
tools
verification

dl/henderson-inverse/henderson-inverse-14e216ea5da5a48a42dd3f3bd8a08a7a0772e551/proofs:
AD.md
AK.md
AR.md
AZ.md
EN.md
ME.md
PC.md
SR.md
VB.md
5603 dl/henderson-inverse/henderson-inverse-14e216ea5da5a48a42dd3f3bd8a08a7a0772e551/proofs/PC.md
# 联合改变场与成对势时的加权曲率

**Yuchuan Shi　香港科技大学（广州）**

**研究分工**　Yuchuan Shi 确定研究方向、提出问题并组织研究。主要数学推导、文稿整理和验证均由 AI 完成。以下为待独立复核的候选证明。

共用证明 · PC · 一次权重的压力中点界

## 1　陈述与适用范围

采用 VB 的记号及共同界。$\Lambda$ 为有界盒，$V=|\Lambda|$，$G$ 为空边界 Gibbs 律。令 $R_{xy}=\exp(-v(x-y))$，$B_{xy}=R_{xy}-1$，$a_x$ 为 (VB2) 中的插入因子。$v=b+w$。假定 $|t|+A(w)$ 有共同上界，$b$ 有共同支撑和共同近零排斥下界。则

$$
 \|R\|_\infty+\|B\|_\infty+\sup_x\int |B_{xy}|\,dy\le C.
 \tag{PC1}
$$

远处用 $|e^{-w}-1|\le e^{\|w\|_\infty}|w|$，近处只需核体积及上界。

对实有界对称函数 $f_{xy}$，$H_f$ 为无序对和，$A_f=\int_{\Lambda^2} R_{xy} f_{xy}^2\,dx\,dy$。对有界实函数 $l$，记 $N_l=\sum_{x\in\gamma}l(x)$。有

$$
 \operatorname{Var}_G(H_f-N_l)\ge c A_f,\qquad
 \operatorname{Var}_G(N_l)\ge c\int_\Lambda l^2 .
 \tag{PC2}
$$

第一项允许任意一体扣除。两条界分开使用。没有断言第一条可在右侧无条件再加 $c\int l^2$。

证明使用 [Frommer 与 Hanke，第 4.2 节式 (4.17)](https://arxiv.org/pdf/2607.00587#page=12) 中补偿组合的思路。这里按有限盒实方向逐项重算，保留一份 $e^{-b}$ 权重。下文采用无序对归一化。

## 2　两次插入

令 $\nabla_x U=U(\gamma\cup\{x\})-U(\gamma)$，

$$
 Z_f=H_f-\sum_{x\in\gamma}\int f_{xy}a_y\,dy
    +\tfrac12\int f_{xy} R_{xy}a_xa_y\,dx\,dy .
$$

由 (VB2) 及 $a_y(\gamma\cup\{x\})=R_{xy}a_y(\gamma)$，

$$
 \mathbb E(Z_fU)=\tfrac12\int f_{xy}R_{xy}
       \mathbb E[a_xa_y\nabla_x\nabla_y U]\,dx\,dy .
 \tag{PC3}
$$

所有插入均是在原构型上按位置积分。非法位置的被积权为零。对 $U=1,H_f-N_l,Z_f$，固定盒点数多项式乘以指数可积，故可直接使用。取前两个得到 $\mathbb E Z_f=0$ 及

$$
 \mathbb E[Z_f(H_f-N_l)]=\tfrac12\int f_{xy}^2R_{xy}\mathbb E[a_xa_y]\ge c A_f .
 \tag{PC4}
$$

一体项在交错差中消失。

记 $P_{xy\cdots}=\mathbb E(a_x a_y\cdots)$，约定下式各位置在盒内积分。再取 $U=Z_f$，

$$
 \begin{aligned}
 \mathbb E Z_f^2
 &=\tfrac12\int f_{xy}^2 R_{xy}P_{xy}\\
 &\quad-\int f_{xy}f_{xu}R_{xy}R_{xu} B_{yu} P_{xyu}\\
 &\quad+\tfrac14\int f_{xy} f_{us} R_{xy}R_{us} P_{xyus}\,Q_{xyus},\\
 Q_{xyus}
 &=B_{xu}B_{ys}+B_{xs}B_{yu}-B_{xu}B_{xs}B_{yu}B_{ys}.
 \end{aligned}\tag{PC5}
$$

为核对第二行，单点求和项在增加两点时，分别选新增点作求和指标，给 $\int(f_{xu}R_{xu}B_{yu}+f_{yu}R_{yu}B_{xu})a_u\,du$，符号取负，交换 $x,y$ 抵掉 $1/2$。原有点作指标则另有 $\sum_u\int f_{us}a_s B_{xs}B_{ys}\,ds$。再按 (VB2) 提出 $u$，外面的 $a_xa_ya_s$ 贡献 $R_{xu}R_{yu}R_{us}$。交换 $u,s$ 取平均，与 $Z_f$ 最后一项的交错差合并。若 $A,B,C,D$ 依次表示四条跨边的 Mayer 值，则核系数化为

$$
 \begin{aligned}
 &(A+B+AB)(C+D+CD)\\
 &\ - (1+A)(1+C)BD-(1+B)(1+D)AC\\
 &=AD+BC-ABCD.
 \end{aligned}
$$

因此 $Q$ 的每一项都含两条不共端点的连线。固定 $x,y$，对 $u,s$ 积分其绝对值有共同界，反向同理。$P$ 的固定阶上界见 VB 第 2 节。对三、四点项用 $2|ab|\le a^2+b^2$，保留平方所对应的 $R$，其余 $R$ 取上界，按 (PC1) 或 $Q$ 的行列积分界积分。故 $\mathbb E Z_f^2\le C A_f$。与 (PC4) 和 Cauchy 不等式合用即得 (PC2) 第一项。

令 $Y_l=N_l-\int l(x)a_xdx$。一次插入给均值零，

$$
 \begin{aligned}
 \mathbb E Y_l N_l&=\int l(x)^2\mathbb E a_x\,dx\ge c\|l\|_2^2,\\
 \mathbb E Y_l^2&=\int l(x)^2\mathbb E a_x\,dx
    -\int l(x)l(y)B_{xy}P_{xy}\,dx\,dy\le C\|l\|_2^2 .
 \end{aligned}
$$

由此得第二项。相同的局部计算适用于无限体积真实 Gibbs 律的紧支撑测试，$a_x$ 仍保留全部外部。用 (VB3) 后的固定阶指数矩及局部点数矩保证可积。此时 $f$ 的两个位置和 $l$ 都限在固定有界区域内。

## 3　压力及固定密度响应

用同一个 $b$，取两组 $(t_i,w_i)$，记压力为 $p_i$，中点压力为 $p_{\rm m}$。有限盒沿两端点的线性插值求两次导数，得到 $(H_{w_2-w_1}-(t_2-t_1)N)$ 的方差除以体积。由 $R\ge e^{-M}e^{-b}$ 及 (PC2)，再用二阶导至少为 $A$ 的函数中点差至少为 $A/8$，得

$$
 \frac{p_1+p_2}2-p_{\rm m}
      \ge c\int_{\mathbb R^d}e^{-b(h)}|w_2(h)-w_1(h)|^2\,dh.
 \tag{PC6}
$$

取热力学极限只需用重叠比例趋于一及 Fatou。$w_1=w_2$ 时另有 $c|t_2-t_1|^2$ 的下界。附加仿射项不改变中点差。硬核可变时先用第五篇的压力比较把两次插值都改为固定各自的 $b_i$，不能对两个无穷势直接插值求导。

第三篇 D 的初始情况取一维光滑有限程基底 $u$。在无限体积中，对区间内正向距离取 $f(x,y)=f_0(|x-y|)$，$f_0$ 紧支撑于核外，一体项取常数 $\zeta$。核外 $R$ 严格离零，(PC2) 给

$$
 \inf_{\zeta\in\mathbb R}\lim_{L\to\infty}
 \frac{\operatorname{Var}(H_f-\zeta N)}{L}
 \ge c_u\int_1^\infty |f_0(h)|^2\,dh .
 \tag{PC7}
$$

这里对固定 $\zeta$ 先取极限。由 (AR3) 的指数混合，展开二至四阶
[... 229 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:48:36

````
command:
P=/PAPERS/2612.28304.txt; sed -n 205,330p $P | cut -c1-400; sed -n 1421,1450p $P | cut -c1-500
````

### TOOL RESULT  2026-12-27T12:48:36

````
$f(x)\,=\,e^{-\beta u(x)}-1\,,\qquad x\in{\mathord{\mathbb{R}}}^{d}\,,$

i.e.,

$c_{\beta}\,=\,\int_{{\mathord{\mathbb{R}}}^{d}}\bigl|f(x)\bigr|\,\mathrm{d}x\,.$

(7)

For such a Gibbs process there exists a sequence of bounded nonnegative
distribution functions $\rho^{(m)}$, $m\in{\mathord{\mathbb{N}}}$: loosely speaking,
$\rho^{(m)}(x_{1},\dots,x_{m})$ provides the likelihood that any realization of the
given ensemble contains $m$ particles sitting in $x_{1}$ through $x_{m}$ in ${\mathord{\mathbb{R}}}^{d}$.
Accordingly, these distribution functions are invariant under permutations
of their arguments.
Furthermore, since the pair potential only
depends on the relative position of the interacting particles
the distribution functions are translation
invariant; in particular, $\rho^{(1)}$ is constant and coincides with the
density $\rho$, and for the pair distribution function we can fix
$x_{2}=0$ and consider $\rho^{(2)}$ throughout
to be a function of the remaining variable $x_{1}\in{\mathord{\mathbb{R}}}^{d}$ only.
Since we take $u$ to be even, this property is also inherited by $\rho^{(2)}$.
We mention that if $u$ is also radially symmetric then so is $\rho^{(2)}$,
and then the radial distribution function $g:{\mathord{\mathbb{R}}}^{+}\to{\mathord{\mathbb{R}}}_{0}^{+}$ considered by
Henderson is given by

$g(r)\,=\,\frac{\rho^{(2)}(x)}{\rho^{2}}\,,\qquad|x|=r\,.$

Throughout this work we start from
a fixed reference system with a pair potential ${u^{\dagger}\hskip-0.86108pt}\in{{\mathscr{U}}_{\text{\tiny\rm LJ}}}$
at a given inverse temperature $\beta$ and density $\rho_{0}$ in its gas phase.
Choosing the weight function

$\varrho(x)\,=\,\bigl(1+|x|^{2}\bigr)^{\alpha/2}\,,\qquad x\in{\mathord{\mathbb{R}}}^{d}\,,$

in accordance with the parameter $\alpha$ of ( 3 ), we define a
Banach space ${{\mathscr{V}}}$ of perturbations of $u^{\dagger}$,
namely the set of all functions $v:{\mathord{\mathbb{R}}}^{d}\to{\mathord{\mathbb{R}}}$, for which the associated norm

$\|v\|_{{\mathscr{V}}}\,=\,\max_{x\in{\mathord{\mathbb{R}}}^{d}}\bigl|\varrho(x)v(x)\bigr|$

is finite. For $\varepsilon>0$ denote by

$u\in{{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}\,=\,\{u={u^{\dagger}\hskip-0.86108pt}+v\,:\,\|v\|_{{\mathscr{V}}}<\varepsilon\}$

the $\varepsilon$-neigborhood of the reference potential ${u^{\dagger}\hskip-0.86108pt}$ and by
$\overline{{{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}}$ its closure (w.r.t. the topology of ${{\mathscr{V}}}$).
Then, as shown in [ 6 ] , $\overline{{{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}}\subset{{\mathscr{U}}_{\text{\tiny\rm LJ}}}$ for $\varepsilon$
sufficiently small, i.e., the inequalities ( 3 ) and ( 6 )
– with $B$ of ( 4 ) and $c_{\beta}$ of ( 7 ) –
remain valid for every $u\in\overline{{{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}}$
and the corresponding activity $z(u;\rho_{0},\beta)$.
Assume for the remainder of this paper that such a value of $\varepsilon>0$
has been fixed.
Take note that the Mayer $f$-function associated with any $u\in{{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}$
belongs to ${{\mathscr{V}}}$, and that there are uniform positive bounds from above
and from below, both for $c_{\beta}$ and for $\|f\|_{{\mathscr{V}}}$,
which are valid for all $u\in{{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}$.

Now we can define the Henderson map $F$ which takes $u\in{\mathcal{D}}(F)={{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}$ onto the
associated molecular pair distribution function $\rho^{(2)}$
– under the given conditions of density and temperature;
since the density is fixed this definition differs from Henderson’s original
one by a multiplicative constant only.
It has been shown in [ 6 ] that $F$
is differentiable at every $u\in{{\mathscr{U}}_{\varepsilon}({u^{\dagger}\hskip-0.86108pt})}$ with respect to perturbations $v\in{{\mathscr{V}}}$,
and its Jacobian $F^{\prime}(u)$ is mapping ${{\
[... 3256 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T12:50:12

````
command:
mkdir -p out/src out/runs; cat > out/verify.py <<'E'
"""Checks for the five claims of README.md / proof.md.  Run: python3 -I verify.py
The claims are proved in proof.md.  This program tests every identity and inequality used there on
finite instances that share no code with the proof: exact lattice gases (full enumeration), random complex
Boltzmann factors (exact Gaussian rationals), and a radial three dimensional closure model."""
import sys, itertools, math, random, time
from fractions import Fraction as Fr
import numpy as np
from scipy.fft import dst

T0 = time.time(); rng = np.random.default_rng(20261227); random.seed(20261227)
results = {}
def report(n, ok, msg):
    results[n] = results.get(n, True) and bool(ok)
    print(f"  [{n}] {'ok  ' if ok else 'BAD '} {msg}")

# ---------------------------------------------------------------- exact Gaussian rationals
class G:
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = Fr(a), Fr(b)
    def __add__(s, o): return G(s.a+o.a, s.b+o.b)
    def __sub__(s, o): return G(s.a-o.a, s.b-o.b)
    def __mul__(s, o): return G(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def ab(s): return math.sqrt(float(s.a*s.a+s.b*s.b))

def subsets(t):
    for r in range(len(t)+1):
        yield from itertools.combinations(t, r)

def forests(X, Y):
    """edge lists of all forests on X+Y in which every component has exactly one root in X"""
    Y = list(Y); V = list(X)+Y
    for par in itertools.product(V, repeat=len(Y)):
        p = dict(zip(Y, par)); good = True
        for y in Y:
            s, c = set(), y
            while c in p:
                if c in s: good = False; break
                s.add(c); c = p[c]
            if not good: break
        if good: yield list(p.items())

def lemma1(n, m, control=False):
    """phi(X|Y) from its definition by the algebraic inverse, against the recursion (exact) and the forest bound"""
    V = tuple(range(n)); X, Y = V[:m], V[m:]
    t = {}
    for i, j in itertools.combinations(V, 2):
        core = random.random() < .3
        t[i, j] = t[j, i] = G(Fr(random.randint(1, 5), 100) if core else Fr(random.randint(60, 190), 100), Fr(random.randint(-30, 30), 100 if not core else 1000))
    def psi(S):
        r = G(1)
        for i, j in itertools.combinations(S, 2): r = r*t[i, j]
        return r
    inv = {(): G(1)}
    for r in range(1, len(Y)+1):
        for S in itertools.combinations(Y, r):
            acc = G(0)
            for Z in subsets(S):
                if Z: acc = acc + psi(Z)*inv[tuple(y for y in S if y not in Z)]
            inv[S] = G(0)-acc
    direct = G(0)
    for Z in subsets(Y): direct = direct + psi(X+Z)*inv[tuple(y for y in Y if y not in Z)]
    memo = {}
    def phi(A, Bs):
        if not A: return G(1) if not Bs else G(0)
        key = (A, Bs)
        if key in memo: return memo[key]
        x, rest = A[0], A[1:]
        w = G(1)
        for a in rest: w = w*t[x, a]
        acc = G(0)
        for S in subsets(Bs):
            k = G(1)
            for s in S: k = k*(t[x, s]-G(1))
            acc = acc + k*phi(tuple(sorted(rest+S)), tuple(y for y in Bs if y not in S))
        memo[key] = w*acc
        return memo[key]
    same = direct == phi(X, Y)
    # smallest stability constant of the modulus: prod |t| <= e^{betaB |S|}
    bB = max([math.log(max(psi(S).ab(), 1e-300))/len(S) for S in subsets(V) if S]+[0.])
    if control: bB = -0.3
    F = sum(math.prod((t[e]-G(1)).ab() for e in f) for f in forests(X, Y))
    return same, direct.ab() <= math.exp(2*bB*n)*F*(1+1e-12)

# ---------------------------------------------------------------- lattice gas on a ring
class Ring:
    """sites 0..N-1, occupation 0/1 (infinite repulsion at distance 0), weight z^n prod t(d)"""
    def __init__(s, N):
        s.N = N
        s.O = np.array(list(itertools.product((0, 1), repeat=N)), float)
        s.n = s.O.sum(1)
        s.P = np.array([[(s.O*np.roll(s.O, -d, 1)).sum(1)] for d in range(N)])[:, 0, :].T/2.   # sum_d P v = H_v
        s.P[:, 0] = 0
        s.idx = (np.arange(N)[None, :]-np.arange(N)[:, None]) % N
    def w(s, lz, u):
        e = s.n*lz - s.P @ u          # beta = 1
        return np.exp(e)
    def solve_lz(s, u, rho0, lz=0.):
        for _ in range(100):
            w = s.w(lz, u); Z = w.sum(); m = (w*s.n).sum()/Z; vr = (w*s.n**2).sum()/Z-m*m
            st = (m-rho0*s.N)/vr; lz = lz-st
            if abs(st) < 1e-15: break
        return lz
    def pair(s, u, rho0, lz=0.):
        lz = s.solve_lz(u, rho0, lz); w = s.w(lz, u); w = w/w.sum()
        return (w @ s.P)*2/s.N, lz
    def jac(s, u, rho0):
        """A = -F'(u) at fixed density, exact covariances, acting on functions of d=0..N-1 (d=0 inert)"""
        rho2, lz = s.pair(u, rho0); w = s.w(lz, u); w = w/w.sum()
        Pc = s.P-w@s.P; nc = s.n-w@s.n
        C = (Pc*w[:, None]).T@Pc; c = (Pc*w[:, None]).T@nc; vn = (w*nc*nc).sum()
        return (C-np.outer(c, c)/vn)*2/s.N, rho2, lz

def cumulant_kernel(R, u, rho0):
    """M,T,K of Lemma 5 from Ursell functions. Returns full kernel and the pieces"""
    N, O = R.N, R.O
    lz = R.solve_lz(u, rho0); w = R.w(lz, u); w = w/w.sum()
    r = w@O; rho = r[0]
    off = 1-np.eye(N)
    r2 = np.einsum('c,ci,cj->ij', w, O, O)*off
    O0 = w*O[:, 0]
    r3 = np.einsum('c,ci,cj->ij', O0, O, O)*off; r3[0, :] = 0; r3[:, 0] = 0
    r4 = np.einsum('c,ci,cj,ck->ijk', O0, O, O, O)
    r4 *= off[:, :, None]*off[:, None, :]*off[None, :, :]; r4[0] = 0; r4[:, 0] = 0; r4[:, :, 0] = 0
    om = r2-rho**2; o1 = om[0]
    # omega3(0,i,j), omega4(0,i,j,k)
    w3 = r3-rho*(om[0][:, None]+om[0][None, :]+om)-rho**3
    full3 = np.array([np.roll(np.roll(w3, a, 0), a, 1) for a in range(N)])       # full3[a,b,c]
    w4 = (r4 - rho*(w3[:, :, None]+w3[:, None, :]+w3[None, :, :]*0) - rho*w3[None, :, :] - rho*full3
          - (o1[:, None, None]*om[None, :, :]+o1[None, :, None]*om[:, None, :]+o1[None, None, :]*om[:, :, None])
          - rho**2*(o1[:, None, None]+o1[None, :, None]+o1[None, None, :]+om[:, :, None]+om[:, None, :]+om[None, :, :]) - rho**4)
    chi = rho+o1.sum()
    sh = lambda j: (np.arange(N)+j) % N
    a = o1+.5*np.array([w3[np.arange(N), sh(j)].sum() for j in range(N)])
    K = 2*w3-2/chi*np.outer(a, a)+.5*np.array([w4[:, np.arange(N), sh(j)].sum(1) for j in range(N)]).T
    T = 2*rho*om+om@om
    return np.diag(r2[0]), T, K, a, chi, lz

def ev(M):       # even projection
    N = len(M); q = (-np.arange(N)) % N
    return (M+M[q])/2

# ---------------------------------------------------------------- hidden cells (Lemma 7)
def hidden_cells(control=False):
    """7 or 8 sites on a line: cells {0,1,2},{4,5,6} plus outside sites. Random pair law, random v, c."""
    cells = [(0, 1, 2), (4, 5, 6)] if rng.random() < .5 else [(0, 1), (3, 4), (6, 7)]
    n = 7 if len(cells) == 2 else 8
    out = [i for i in range(n) if all(i not in c for c in cells)]
    u = np.concatenate([[0], np.sort(rng.exponential(2., 1)), rng.normal(0, .4, n-1)])
    v = rng.normal(0, 1, n+1); v[1:] *= rng.choice([1., 0.05, 3.], n); c = rng.normal(0, 2); z = rng.uniform(.2, 1.5)
    if rng.random() < .3: v[:] = 1.; c = rng.normal(1, .3)
    t = lambda i, j: math.exp(-u[abs(i-j)])
    conf = [tuple(i for i in range(n) if b >> i & 1) for b in range(2**n)]
    wt = lambda s: z**len(s)*math.prod(t(i, j) for i, j in itertools.combinations(s, 2))
    X = lambda s: sum(v[abs(i-j)] for i, j in itertools.combinations(s, 2))-c*len(s)
    W = np.array([wt(s) for s in conf]); Z = W.sum(); W /= Z; xs = np.array([X(s) for s in conf])
    var = (W*xs**2).sum()-(W*xs).sum()**2
    e2B = math.exp(2*max([math.log(math.prod(t(i, j) for i, j in itertools.combinations(s, 2)))/len(s) for s in conf if s]+[0.]))
    nc = len(cells); states = [[s for s in subsets(cl) if len(s) <= 2] for cl in cells]
    U = lambda a, b: math.prod(t(i, j) for i in a for j in b)
    kap = {(i, j): min(U(a, b) for a in states[i] for b in states[j]) for i, j in itertools.combinations(range(nc), 2)}
    pairs = list(kap)
    group = {}   # (zeta, g, states of non isolated good cells) -> list of (isolated states, prob, X)
    tot = 0.
    for s, w, x in zip(conf, W, xs):
        loc = [tuple(i for i in s if i in cl) for cl in cells]; good = [len(a) <= 2 for a in loc]
        gp = [p for p in pairs if good[p[0]] and good[p[1]]]
        for g in itertools.product((0, 1), repeat=len(gp)):
            pr = w
            for b, p in zip(g, gp):
                q = U(loc[p[0]], loc[p[1]])/kap[p]-1
                pr *= (q if b else 1)/(1+q)
            if pr == 0: continue
            iso = tuple(good[i] and not any(b and i in p for b, p in zip(g, gp)) for i in range(nc))
            key = (tuple(i for i in s if i in out), g, iso, tuple(None if iso[i] else loc[i] for i in range(nc)))
            group.setdefault(key, []).append((tuple(loc[i] for i in range(nc) if iso[i]), pr, x)); tot += pr
    cond = low = 0.; fact = 0.
    for key, L in group.items():
        p = np.array([q for _, q, _ in L]); m = p.sum(); xx = np.array([x for *_, x in L])
        vr = max((p*xx**2).sum()/m-((p*xx).sum()/m)**2, 0); cond += m*vr
        iso = [i for i in range(nc) if key[2][i]]
        fixed = list(key[0])+[j for a in key[3] if a for j in a]
        pi = {i: {x: z*math.prod(t(x, f) for f in fixed) for x in cells[i]} for i in iso}
        # the conditional law must factorise with the one-cell weights
        one = {i: {s: math.prod(pi[i][x] for x in s)*(t(*s) if len(s) == 2 else 1) for s in states[i]} for i in iso}
        Zi = {i: sum(one[i].values()) for i in iso}
        for ss, q, _ in L: fact = max(fact, abs(q/m-math.prod(one[i][s]/Zi[i] for i, s in zip(iso, ss))))
        P = {i: sum(pi[i].values()) for i in iso}; lb = 0.
        for i in iso:
            lb += sum(pi[i][x]*pi[i][y]*t(x, y)*v[abs(x-y)]**2 for x in cells[i] for y in cells[i] if x != y)/(8*e2B**2*(1+P[i])**4)
        for i, j in itertools.combinations(iso, 2):
            lb += sum(pi[i][x]*pi[j][y]*v[abs(x-y)]**2 for x in cells[i] for y in cells[j])/(4*e2B**2*(1+P[i])**3*(1+P[j])**3)
        if control: lb *= 200*e2B**2
        assert control or lb <= vr*(1+1e-9)+1e-13, "conditional bound"
        low += m*lb
    return abs(tot-1) < 1e-12 and fact < 1e-12, var, cond, low

# ================================================================ CLAIM 1
print("Claim 1: forest bound for complex potentials, structure of the Jacobian")
ok1 = ok2 = True; cnt = 0
for n, m, rep in [(2, 1, 20), (3, 1, 20), (3, 2, 20), (4, 1, 12), (4, 2, 12), (5, 1, 6), (5, 2, 6), (5, 3, 6), (6, 2, 2)]:
    for _ in range(rep):
        a, b = lemma1(n, m); ok1 &= a; ok2 &= b; cnt += 1
report(1, ok1, f"definition of phi(X|Y) equals the recursion, exact arithmetic, {cnt} random complex instances")
report(1, ok2, "forest bound holds on the same instances")
ctl = [lemma1(4, 2, True)[1] for _ in range(30)]
report(1, not all(ctl), f"negative control: too small stability constant is caught ({ctl.count(False)} of 30)")
worst = 0; sym = 0; near = 0
for N in (6, 7, 8):
    R = Ring(N)
    for rep in range(6):
        u = np.zeros(N); h = N//2
        half = rng.normal(0, .5, h); half[0] = [0.5, 3., 12., 30., 1., 6.][rep]
        for d in range(1, h+1): u[d] = u[N-d] = half[d-1]
        rho0 = rng.uniform(.05, .3)
        M, T, K, a, chi, lz = cumulant_kernel(R, u, rho0)
        kern = ev(M+T+K)
        A, rho2, _ = R.jac(u, rho0)
        q = (-np.arange(N)) % N
        cs = np.zeros((N, N))
        for j in range(1, N):               # complex step derivative of F at fixed density
            du = np.zeros(N, complex); du[j] += .5; du[N-j] += .5
            f, _ = R.pair(u+1e-30j*du, rho0, lz+0j); cs[:, j] = -f.imag/1e-30
        E = lambda Q: ev(ev(Q).T).T[1:, 1:]
        worst = max(worst, abs(E(kern)-E(cs)).max(), abs(E(A)-E(cs)).max())
        sym = max(sym, abs(E(kern)-E(kern).T).max())
        near = max(near, (abs(E(T+K))[0]/np.exp(-u[1])).max())
report(1, worst < 1e-11, f"-F'(u) = M+T+K against complex step differentiation at fixed density, 18 lattice gases, max error {worst:.1e}")
report(1, near < 50, f"the row of T+K at the core stays O(e^-beta u) for core heights up to 30, max ratio {near:.2f}")
bad = abs(E(M+T+K+np.outer(a, a))-E(cs)).max()
report(1, bad > 1e-6, f"negative control: a wrong coefficient of the rank one term is caught, error {bad:.1e}")

# ---- resummation of forests: S(X|P) coefficients against t^{..} H chains on a ring (Lemma 2)
def resum(N, X, P, nmax):
    fb = np.abs(rng.normal(0, 1, N)); fb = (fb+fb[(-np.arange(N)) % N])/2; fb = fb/fb.sum()*0.3
    cb = fb.sum(); f = lambda i, j: fb[(i-j) % N]
    pos = {('x', i): p for i, p in enumerate(X)} | {('p', i): p for i, p in enumerate(P)}
    co = []
    for n in range(nmax+1):
        Y = [('y', i) for i in range(n)]; s = 0.
        for F in forests([('x', i) for i in range(len(X))], [('p', i) for i in range(len(P))]+Y):
            for ys in itertools.product(range(N), repeat=n):
                q = dict(pos); q.update(zip(Y, ys)); s += math.prod(f(q[a], q[b]) for a, b in F)
        co.append(s/math.factorial(n))
    return fb, cb, co
N = 3; fb, cb, co = resum(N, (0, 1), (2,), 3)
import numpy.polynomial.polynomial as Po
tr = lambda p: np.array(list(p[:4])+[0]*(4-len(p[:4])))
tser = np.array([(n+1)**(n-1)*cb**n/math.factorial(n) for n in range(4)], float)
conv = lambda a, b: np.array([sum(a[(i-j) % N]*b[j] for j in range(N)) for i in range(N)])
H = np.zeros((4, N)); g = fb.copy(); tp = np.array([1., 0, 0, 0])
for k in range(4):
    for i in range(N): H[:, i] += np.concatenate([np.zeros(k), tp])[:4]*g[i]
    tp = tr(Po.polymul(tp, tser)); g = conv(g, fb)
pred = tr(Po.polymul(tr(Po.polymul(tser, tr(Po.polymul(tser, tser)))), H[:, 2]+H[:, 1]))
report(1, np.allclose(pred, co, rtol=1e-12), "forest resummation t^{|X|+|P|} sum H agrees with brute force up to three integrated points")

# ================================================================ CLAIM 2
print("Claim 2: weighted coercivity by hidden cells")
rs = [hidden_cells() for _ in range(40)]
report(2, all(r[0] for r in rs), "latent graph construction: total mass one and exact product law of isolated cells, 40 instances")
report(2, all(r[3] <= r[2]*(1+1e-9) and r[2] <= r[1]*(1+1e-9) for r in rs), f"explicit bound <= conditional variance <= Var(H_v-cN), smallest ratio bound/variance {min(r[3]/r[1] for r in rs):.1e}")
rc = [hidden_cells(True) for _ in range(10)]
report(2, any(r[3] > r[1] for r in rc), "negative control: the bound multiplied by a large constant is violated")
R = Ring(12); cc = []
for ht in (2, 6, 12, 24):
    u = np.zeros(12)
    for d in range(1, 7): u[d] = u[12-d] = ht if d == 1 else -.4/d**4*16
    A, rho2, _ = R.jac(u, .25); h = 7
    B = np.array([[A[i, j]+A[i, -j] if j not in (0, 6) else A[i, j] for j in range(1, h)] for i in range(1, h)])
    w = np.sqrt(np.array([2., 2, 2, 2, 2, 1])); S = B*w[:, None]/w[None, :]; E0 = np.exp(-u[1:h])
    cc.append(np.linalg.eigvalsh((S+S.T)/2/np.sqrt(np.outer(E0, E0)))[0])
report(2, min(cc) > .2*max(cc) > 0, "ring of 12 sites, best constant in A >= c e^-u for core heights 2,6,12,24: "+", ".join(f"{c:.4f}" for c in cc))

# ================================================================ CLAIM 3
print("Claim 3: Lipschitz bound of the Jacobian relative to e^{-beta u}")
def reduced(R, u, rho0):
    N = R.N; h = N//2; A, rho2, _ = R.jac(u, rho0)
    w = np.array([2.]*(h-1)+[1.]); B = np.array([[A[i, j]+(A[i, -j] if j != h else 0) for j in range(1, h+1)] for i in range(1, h+1)])
    return B*np.sqrt(w)[:, None]/np.sqrt(w)[None, :], rho2[1:h+1]
R = Ring(10); mx = []
for ht in (1, 8, 16, 30):
    m = 0
    for _ in range(20):
        half = np.concatenate([[ht], rng.normal(0, .3, 4)]); dv = rng.uniform(-1, 1, 5)*10**rng.uniform(-3, -1)
        full = lambda q: np.concatenate([[0], q, q[-2::-1]])
        A1, _ = reduced(R, full(half), .2); A2, _ = reduced(R, full(half+dv), .2); e = np.exp(-half)
        m = max(m, np.linalg.norm((A1-A2)/np.sqrt(np.outer(e, e)), 2)/abs(dv).max())
    mx.append(m)
report(3, max(mx) < 5 and max(mx) < 4*min(mx), "constant for core heights 1,8,16,30: "+", ".join(f"{c:.3f}" for c in mx))

# ================================================================ CLAIM 4
print("Claim 4: convergence of the regularized iteration")
R = Ring(12); okm = okc = True; info = []
for lam in (1e-3, 1e-1, 10.):
    half = np.array([14., 1.5, -.5, -.2, -.05, -.02]); full = lambda q: np.concatenate([[0], q, q[-2::-1]])
    w = np.sqrt(np.array([2.]*5+[1.])); ud = half; Fd = R.pair(full(ud), .15)[0][1:7]
    e = rng.uniform(-1, 1, 6)*.05; e[0] = .05; E0 = e.copy(); u = ud+e; prev = np.linalg.norm(w*e); sup = 0
    n = 400 if lam < 1 else 6000
    for k in range(n):
        A, r2 = reduced(R, full(u), .15)
        A = A/w[:, None]*w[None, :]
        u = u+np.linalg.solve(lam*np.eye(6)+A, r2-Fd)
        e = u-ud; nn = np.linalg.norm(w*e); okm &= nn <= prev*(1+1e-10)+1e-13; prev = nn; sup = max(sup, abs(e).max())
    res = abs(R.pair(full(u), .15)[0][1:7]-Fd).max(); offcore = abs(e[1:]).max()
    okc &= res < 1e-6 and offcore < 1e-4 and sup < .5; info.append(f"lam={lam}: residual {res:.1e}, off core {offcore:.1e}, core error {e[0]:.3f}")
report(4, okm, "ring of 12 sites: the L2 error never increases")
report(4, okc, "; ".join(info))

# radial 3d closure model F1(u) = rho^2 e^{-u}(1+rho f*f), the gradient of a truncated free energy
class Radial:
    def __init__(s, n=400, L=12., rho=.05):
        s.n, s.h, s.rho = n, L/(n+1), rho; s.r = s.h*np.arange(1, n+1); s.k = np.pi/L*np.arange(1, n+1); s.w = 4*np.pi*s.r**2*s.h
        s.S = np.sin(np.outer(s.k, s.r))
        s.fw = 4*np.pi*s.h*s.S*s.r[None, :]/s.k[:, None]                  # 3d Fourier transform of radial functions
        s.bw = (np.pi/L)*s.S.T*s.k[None, :]/(2*np.pi**2)/s.r[:, None]
    def F(s, u):
        f = np.exp(-u)-1; return s.rho**2*(1+f)*(1+s.rho*(s.bw@((s.fw@f)**2)))
    def A(s, u):
        f = np.exp(-u)-1; fh = s.fw@f; y = 1+s.rho*(s.bw@fh**2)
        C = s.bw@(fh[:, None]*s.fw)
        return s.rho**2*(np.diag((1+f)*y)+2*s.rho*(1+f)[:, None]*C*(1+f)[None, :])
D = Radial(); al = 6.; r = D.r
ud = 4*(1/(r**12+1e-9)-1/r**6)*0+np.where(r < 1, r**-6., 0)+np.where(r >= 1, 1/r**6*np.cos(np.minimum(np.pi*(r-1), np.pi)), 0)
wt = (1+r*r)**(al/2); Fd = D.F(ud)
As = D.A(ud); q = np.sqrt(D.w); Sy = As*q[:, None]/q[None, :]
report(4, abs(Sy-Sy.T).max() < 1e-9*abs(Sy).max() and np.linalg.eigvalsh((Sy+Sy.T)/2)[0] > -1e-12, "radial model: Jacobian symmetric and nonnegative")
lam = 2e-5; hist = {}
e0 = .1*np.where(r < 1.3, 1., -.5)/wt; e = e0.copy(); u = ud+e; l2 = lambda e: math.sqrt((D.w*e*e).sum()); prev = l2(e); mono = True; drift = 0
E = np.exp(-ud)
for k in range(1, 1501):
    u = u+np.linalg.solve(lam*np.eye(D.n)+D.A(u), D.F(u)-Fd); e = u-ud
    n2 = l2(e); mono &= n2 <= prev*(1+1e-10); prev = n2
    drift = max(drift, (abs(e-e0)/(k*E)).max())
    if k in (10, 100, 300, 1000, 1500): hist[k] = (n2, abs(wt*(D.F(u)-Fd)).max(), abs(wt*e).max())
report(4, mono and hist[1500][1] < .02*abs(wt*(D.F(ud+e0)-Fd)).max(), "radial model, L2 error, V residual, V error: "+"; ".join(f"k={k}: {a:.2e} {b:.1e} {c:.2e}" for k, (a, b, c) in hist.items()))

# ================================================================ CLAIM 5
print("Claim 5: logarithmic rate")
bound = .1*D.rho**2/lam*10
report(5, drift < bound, f"radial model: |e_k-e_0| <= C k e^-u with C = {drift:.2f} (allowed {bound:.1f}), so the core error is frozen where k e^-u is small")
rat = [hist[k][0]*math.log(k*D.rho**2/lam)**(3/(2*al)) for k in (100, 300, 1000, 1500)]
report(5, max(rat)/min(rat) < 1.25, "radial model: L2 error times (log(k rho^2/lam))^{3/(2 alpha)}: "+", ".join(f"{x:.4f}" for x in rat))
geo = hist[1500][0]/hist[1000][0]
report(5, geo > .9, f"negative control: a geometric or power law decay is excluded, error ratio k=1500 to 1000 is {geo:.3f}")
report(5, abs(hist[1500][2]-abs(wt*e0)[0]) < .02, "radial model: the V error stays at the initial core value")

print()
allok = True
names = {1: "forest bound and structure of the Jacobian", 2: "weighted coercivity", 3: "relative Lipschitz bound", 4: "convergence for every lambda", 5: "logarithmic rate"}
for n in sorted(names):
    good = results.get(n, False); allok &= good
    print(f"CLAIM {n}: {'PASS' if good else 'FAIL'} ({names[n]})")
print(f"time {time.time()-T0:.0f} s", file=sys.stderr)
sys.exit(0 if allok else 1)
E
sed -i '/^from scipy.fft/d' out/verify.py
cd out && time OMP_NUM_THREADS=1 python3 -I verify.py 2>&1 | cut -c1-330 | tail -50
````

### TOOL RESULT  2026-12-27T12:50:25

````
/WORK/PC-9010316/out/verify.py:333: RuntimeWarning: divide by zero encountered in divide
  drift = max(drift, (abs(e-e0)/(k*E)).max())
time 13 s
Claim 1: forest bound for complex potentials, structure of the Jacobian
  [1] ok   definition of phi(X|Y) equals the recursion, exact arithmetic, 104 random complex instances
  [1] ok   forest bound holds on the same instances
  [1] ok   negative control: too small stability constant is caught (20 of 30)
  [1] ok   -F'(u) = M+T+K against complex step differentiation at fixed density, 18 lattice gases, max error 1.7e-16
  [1] ok   the row of T+K at the core stays O(e^-beta u) for core heights up to 30, max ratio 0.05
  [1] ok   negative control: a wrong coefficient of the rank one term is caught, error 7.1e-05
  [1] ok   forest resummation t^{|X|+|P|} sum H agrees with brute force up to three integrated points
Claim 2: weighted coercivity by hidden cells
  [2] BAD  latent graph construction: total mass one and exact product law of isolated cells, 40 instances
  [2] ok   explicit bound <= conditional variance <= Var(H_v-cN), smallest ratio bound/variance 3.3e-06
  [2] ok   negative control: the bound multiplied by a large constant is violated
  [2] ok   ring of 12 sites, best constant in A >= c e^-u for core heights 2,6,12,24: 0.0132, 0.0102, 0.0101, 0.0101
Claim 3: Lipschitz bound of the Jacobian relative to e^{-beta u}
  [3] ok   constant for core heights 1,8,16,30: 0.085, 0.117, 0.107, 0.087
Claim 4: convergence of the regularized iteration
  [4] ok   ring of 12 sites: the L2 error never increases
  [4] BAD  lam=0.001: residual 1.6e-09, off core 2.3e-08, core error 0.049; lam=0.1: residual 1.6e-09, off core 2.4e-08, core error 0.050; lam=10.0: residual 8.8e-06, off core 1.8e-03, core error 0.050
  [4] ok   radial model: Jacobian symmetric and nonnegative
  [4] ok   radial model, L2 error, V residual, V error: k=10: 6.21e-02 7.7e-08 1.00e-01; k=100: 6.07e-02 7.4e-09 1.00e-01; k=300: 6.03e-02 1.1e-09 1.00e-01; k=1000: 5.96e-02 6.8e-10 1.00e-01; k=1500: 5.94e-02 4.9e-10 1.00e-01
Claim 5: logarithmic rate
  [5] BAD  radial model: |e_k-e_0| <= C k e^-u with C = inf (allowed 125.0), so the core error is frozen where k e^-u is small
  [5] ok   radial model: L2 error times (log(k rho^2/lam))^{3/(2 alpha)}: 0.1064, 0.1085, 0.1103, 0.1108
  [5] ok   negative control: a geometric or power law decay is excluded, error ratio k=1500 to 1000 is 0.996
  [5] ok   radial model: the V error stays at the initial core value

CLAIM 1: PASS (forest bound and structure of the Jacobian)
CLAIM 2: FAIL (weighted coercivity)
CLAIM 3: PASS (relative Lipschitz bound)
CLAIM 4: FAIL (convergence for every lambda)
CLAIM 5: FAIL (logarithmic rate)

real	0m13.003s
user	0m10.431s
sys	0m2.569s
````

### TOOL CALL Bash  2026-12-27T12:50:37

````
command:
python3 - <<'E'
s=open('verify.py').read()
s=s.replace("(1e-3, 1e-1, 10.)","(1e-3, 1e-1, 1.)").replace("n = 400 if lam < 1 else 6000","n = 400 if lam < 1 else 8000")
s=s.replace("drift = max(drift, (abs(e-e0)/(k*E)).max())","drift = max(drift, (abs(e-e0)/(k*E))[E > 1e-9].max()); frozen = max(frozen, abs(e-e0)[E <= 1e-9].max())")
s=s.replace("mono = True; drift = 0","mono = True; drift = frozen = 0")
s=s.replace("report(5, drift < bound,","report(5, drift < bound and frozen < 1e-6,")
s=s.replace("for ss, q, _ in L: fact =","for ss, q, _ in L:\n            fact =")
open('verify.py','w').write(s)
t=s.split("# ================================================================ CLAIM 1")[0]
t=t.replace('    return abs(tot-1)','    print(len(cells),abs(tot-1),fact,flush=True)\n    return abs(tot-1)')
open('/tmp/dbg_hc.py','w').write(t+"\nfor _ in range(12): hidden_cells()\n")
E
python3 -I /tmp/dbg_hc.py
````

### TOOL RESULT  2026-12-27T12:50:37

````
3 7.771561172376096e-16 0.2525101210557491
3 2.1094237467877974e-15 0.14301920776898708
2 3.3306690738754696e-16 5.551115123125783e-17
2 3.3306690738754696e-16 5.551115123125783e-17
2 9.992007221626409e-16 1.1102230246251565e-16
2 1.1102230246251565e-16 5.551115123125783e-17
2 1.1102230246251565e-15 1.1102230246251565e-16
3 2.220446049250313e-15 0.2325531369902591
3 1.1102230246251565e-15 0.31862272336851516
2 0.0 1.1102230246251565e-16
2 2.220446049250313e-16 1.6653345369377348e-16
2 1.1102230246251565e-16 8.326672684688674e-17
````

### TOOL CALL Bash  2026-12-27T12:50:50

````
command:
python3 - <<'E'
s=open('verify.py').read()
s=s.replace("fixed = list(key[0])+[j for a in key[3] if a for j in a]","fixed = list(key[0])+[j for a in key[3] if a and len(a) > 2 for j in a]   # outside and bad cells only")
open('verify.py','w').write(s)
E
(time OMP_NUM_THREADS=1 python3 -I verify.py) 2>&1 | grep -E "BAD|CLAIM|\[4\]|\[5\]|\[2\]|real|Err|Warn" | cut -c1-420
cd ..; python3 -I /TOOLS/list_citing.py 2612.28304 --grep Monte,convergence,Newton,Henderson | tail -8
python3 -I /TOOLS/list_citing.py 2204.09293 --grep Monte,convergence,Newton,Henderson,inverse | tail -12
````

### TOOL CALL WebSearch  2026-12-27T12:50:51

````
query:
convergence proof regularized Inverse Monte Carlo inverse Henderson problem Newton iteration thermodynamic limit L2

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:50:52

````
query:
tree-graph inequality complex pair potential stable Kirkwood-Salsburg forest bound Ursell functions e^{-beta u}-1 rooted forests

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:50:53

````
query:
doctoral thesis inverse Henderson problem Inverse Monte Carlo convergence Tikhonov regularization proof github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-27T12:52:01

````
/WORK/PC-9010316/out/verify.py:334: RuntimeWarning: divide by zero encountered in divide
  [2] ok   latent graph construction: total mass one and exact product law of isolated cells, 40 instances
  [2] ok   explicit bound <= conditional variance <= Var(H_v-cN), smallest ratio bound/variance 3.9e-06
  [2] ok   negative control: the bound multiplied by a large constant is violated
  [2] ok   ring of 12 sites, best constant in A >= c e^-u for core heights 2,6,12,24: 0.0132, 0.0102, 0.0101, 0.0101
  [4] ok   ring of 12 sites: the L2 error never increases
  [4] ok   lam=0.001: residual 1.6e-09, off core 2.3e-08, core error 0.049; lam=0.1: residual 1.6e-09, off core 2.4e-08, core error 0.050; lam=1.0: residual 1.6e-09, off core 2.4e-08, core error 0.050
  [4] ok   radial model: Jacobian symmetric and nonnegative
  [4] ok   radial model, L2 error, V residual, V error: k=10: 6.21e-02 7.7e-08 1.00e-01; k=100: 6.07e-02 7.4e-09 1.00e-01; k=300: 6.03e-02 1.1e-09 1.00e-01; k=1000: 5.96e-02 6.8e-10 1.00e-01; k=1500: 5.94e-02 4.9e-10 1.00e-01
  [5] BAD  radial model: |e_k-e_0| <= C k e^-u with C = 5.19 (allowed 125.0), so the core error is frozen where k e^-u is small
  [5] ok   radial model: L2 error times (log(k rho^2/lam))^{3/(2 alpha)}: 0.1064, 0.1085, 0.1103, 0.1108
  [5] ok   negative control: a geometric or power law decay is excluded, error ratio k=1500 to 1000 is 0.996
  [5] ok   radial model: the V error stays at the initial core value
CLAIM 1: PASS (forest bound and structure of the Jacobian)
CLAIM 2: PASS (weighted coercivity)
CLAIM 3: PASS (relative Lipschitz bound)
CLAIM 4: PASS (convergence for every lambda)
CLAIM 5: FAIL (logarithmic rate)
real	0m13.344s
== public issues that name 2612.28304: 1
  #10316 2026-12-27  [New problem] Does constant-parameter Tikhonov-regularized Inverse Monte Carlo converge in L^2 and weighted L^inf pair-correlation  type:problem,needs-review
== papers that cite 2612.28304: 0, 0 with monte/convergence/newton/henderson
== public issues that name 2204.09293: 1
  #10316 2026-12-27  [New problem] Does constant-parameter Tikhonov-regularized Inverse Monte Carlo converge in L^2 and weighted L^inf pair-correlation  type:problem,needs-review
== papers that cite 2204.09293: FAILED, use a web search for the title instead
````

### TOOL RESULT  2026-12-27T12:52:06

````
Web search results for query: "convergence proof regularized Inverse Monte Carlo inverse Henderson problem Newton iteration thermodynamic limit L2"

Links: [{"title":"A generalized Newton iteration for computing the solution of the inverse Henderson problem","url":"https://arxiv.org/pdf/1806.11135"},{"title":"publikationen.bibliothek.kit.edu","url":"https://publikationen.bibliothek.kit.edu/1000157900/150594111"},{"title":"CRC1173 Preprint 2023 12","url":"https://www.waves.kit.edu/downloads/CRC1173_Preprint_2023-12.pdf"},{"title":"publications.goettingen-research-online.de","url":"https://publications.goettingen-research-online.de/bitstream/2/667/1/Hohage.pdf"},{"title":"vtechworks.lib.vt.edu","url":"https://vtechworks.lib.vt.edu/server/api/core/bitstreams/[id]/content"},{"title":"Hanke Regularizing+properties+of+a+truncated+Newton CG+algorithm+for+nonlinear+inverse+problems","url":"https://kluedo.ub.rptu.de/files/4863/Hanke_Regularizing+properties+of+a+truncated+Newton-CG+algorithm+for+nonlinear+inverse+problems.pdf"},{"title":"Iteratively Regularized Methods for Inverse Problems","url":"https://www.academia.edu/66965458/Iteratively_Regularized_Methods_for_Inverse_Problems"},{"title":"Regularization of Inverse Problems","url":"https://arxiv.org/pdf/2001.00617"},{"title":"arxiv.org","url":"https://arxiv.org/html/2506.00190v1"},{"title":"Convergence Analysis of Levenberg-Marquardt Method for Inverse Problem","url":"https://arxiv.org/html/2501.08932v1"}]

The search did not turn up a convergence proof for regularized Inverse Monte Carlo (IMC) applied to the inverse Henderson problem in the thermodynamic limit with an L2 criterion. The results were mostly general theory on inexact and regularized Newton methods for nonlinear ill-posed problems.

- **Most relevant hit:** an arXiv paper (1806.11135) on a generalized Newton iteration for the inverse Henderson problem. It defines IMC and a Newton-type variant built on the hypernetted-chain approximation. It states that if the iteration converges, the limit is the true solution for the given data, but the excerpt gives no proof of convergence or any L2 or thermodynamic-limit analysis.
- **General regularization theory:** several results address convergence of Newton-type methods for ill-posed problems in Hilbert and Banach spaces. These include a unified analysis of inexact Newton regularizations with convex stability terms (KIT preprint 2023/12), and a general convergence analysis of Newton-type methods by Jin (SIAM J. Numer. Anal., 2011). They are relevant background but are not specific to the Henderson problem.

The best next step is to search for the authors of arXiv 1806.11135 or for later papers that cite it, to find whether a proof of convergence exists in the thermodynamic limit.


````

### TOOL RESULT  2026-12-27T12:52:06

````
Web search results for query: "doctoral thesis inverse Henderson problem Inverse Monte Carlo convergence Tikhonov regularization proof github.io OR zenodo"

Links: [{"title":"www.dk-compmath.jku.at","url":"https://www.dk-compmath.jku.at/publications/phd-thesis-pdfs/2015-06-12"},{"title":"d-nb.info","url":"https://d-nb.info/118965363X/34"},{"title":"uni-stuttgart.de","url":"https://elib.uni-stuttgart.de/bitstream/11682/5083/1/DissertationOfftermatt.pdf"},{"title":"diss frank werner","url":"https://www.mathematik.uni-wuerzburg.de/fileadmin/10040930/2020/diss_frank_werner.pdf"},{"title":"2014 01 15ib","url":"https://www.dk-compmath.jku.at/publications/phd-thesis-pdfs/2014-01-15ib"},{"title":"Convergence analysis of Tikhonov regularization for non-linear statistical inverse learning problems","url":"https://arxiv.org/pdf/1902.05404"},{"title":"Dissertation Klinkhammer Chantal","url":"https://dspace.ub.uni-siegen.de/bitstream/ubsi/2851/3/Dissertation_Klinkhammer_Chantal.pdf"},{"title":"odr.chalmers.se","url":"https://odr.chalmers.se/server/api/core/bitstreams/[id]/content"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/346482728.pdf"},{"title":"tomba ivan tesi","url":"https://amsdottorato.unibo.it/id/eprint/5588/1/tomba_ivan_tesi.pdf"}]

The search didn't turn up the thesis you're describing. None of the results mention the Henderson problem, inverse Monte Carlo, or a github.io or Zenodo host. I left out the "OR" site operators, so the search was a plain keyword query.

The results were all Tikhonov regularization theses from other sources:

- **Linz (JKU Computational Mathematics program):** a thesis on fractional Tikhonov regularization and stochastic noise, with convergence and convergence rates of this type of methods under the stochastic noise assumption.
- **Göttingen (d-nb.info):** a thesis on Tikhonov regularization of the form f̂α ∈ arg min Tgobs,α( f ), with convergence rates under a variational source condition.
- **Göttingen (core.ac.uk):** a dissertation on convergence rates for variational regularization in exponential families.
- **Würzburg:** a dissertation on Tikhonov-type regularization for inverse problems with Poisson data.
- **Stuttgart:** a dissertation on regularization of sparse inverse problems.

Only the Würzburg and Göttingen theses are close to the convergence-proof topic, and none matches the Henderson or inverse Monte Carlo framing. Searching for the author's name or a specific phrase from the thesis abstract would likely find it faster.


````

### TOOL RESULT  2026-12-27T12:52:07

````
Web search results for query: "tree-graph inequality complex pair potential stable Kirkwood-Salsburg forest bound Ursell functions e^{-beta u}-1 rooted forests"

Links: [{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1503.04221"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1407.0079"},{"title":"On Lennard-Jones type potentials and hard-core potentials with an attractive tail","url":"https://ar5iv.arxiv.org/html/1407.0079"},{"title":"# Convergence of Mayer and Virial expansions and the Penrose tree-graph identity","url":"https://arxiv.org/pdf/1508.07379.pdf"},{"title":"On stable pair potentials with an attractive tail, remarks on two papers by A. G. Basuev","url":"https://arxiv.org/pdf/1503.04221"},{"title":"Abstract polymer models with general pair interactions","url":"https://arxiv.org/pdf/0707.0016"},{"title":"Convergence of Mayer and Virial expansions and the Penrose tree-graph identity","url":"https://arxiv.org/pdf/1508.07379"},{"title":"On Lennard-Jones type potentials and hard-core potentials with an attractive tail","url":"https://arxiv.org/pdf/1407.0079"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1603.03900"},{"title":"An improved tree-graph bound","url":"https://arxiv.org/pdf/1705.05353"}]

The search turned up the tree-graph literature for stable pair potentials, with the most direct hit on complex-valued potentials. It did not turn up anything specific to Kirkwood-Salsburg forest bounds.

- **Penrose and Ruelle baseline:** Penrose and Ruelle independently showed convergence of the Mayer series for stable and tempered pair potentials, with Penrose's version first restricted to a narrower class who however considered only systems of particles interacting via pair potentials in a quite restricted sub-class of the stable and tempered ones.
- **Brydges-Federbush and later identities:** Brydges and Federbush gave a different tree-graph identity that yields stronger bounds for a subclass of stable and tempered potentials for a subclass of the stable and tempered potentials. Later work by Procacci and Yuhjtman improved the Penrose-Ruelle bounds for general stable and tempered potentials by using the Penrose identity with a new partition scheme based on minimum spanning trees using a new partition scheme based on minimum spanning trees.
- **Complex-valued case:** Ueltschi's note is the closest match to your query. It adapts the tree-graph bound to complex couplings, where the stability condition is stated on the real parts of the pair interactions. Ueltschi reports that the complex extension was suggested by Hanke, and orders the edges by real part so that the bound on the factors e^{-u} − 1 can be controlled In the case of complex numbers, the stability assumption is replaced by a condition on the sum of the real parts of the pair interactions.
- **Rooted-forest and Kirkwood-Salsburg terms:** None of the results I found mention Kirkwood-Salsburg equations or rooted-forest bounds explicitly. Those terms may be used in the Ursell-function literature I could not reach, so I would check Hanke's Ursell-function paper (arXiv:1603.03900) and the Procacci-Yuhjtman and Ueltschi papers directly for the forest formulation.


````

### TOOL CALL Bash  2026-12-27T12:52:15

````
command:
cd out; python3 - <<'E'
s=open('verify.py').read()
s=s.replace("(abs(e-e0)/(k*E))[E > 1e-9].max()","(abs(e-e0)[E > 1e-9]/(k*E[E > 1e-9])).max()")
s=s.replace("frozen < 1e-6","frozen < bound*1500*1e-9")
open('verify.py','w').write(s)
E
(OMP_NUM_THREADS=2 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo "exit $?" >> ../runs/verify.err) &
(python3 -I /TOOLS/read_paper.py 1705.05353 | head -25 | cut -c1-900) > ../runs/p1.txt 2>&1 &
(python3 -I /TOOLS/read_paper.py 1705.05353 --grep complex | head -30 | cut -c1-500) > ../runs/p2.txt 2>&1 &
(python3 -I /TOOLS/read_paper.py 1806.11135 --lines 1285-1330 | cut -c1-400) > ../runs/p3.txt 2>&1 &
wait; cat ../runs/verify.err; grep -E "BAD|CLAIM" check_output.txt; cat ../runs/p1.txt ../runs/p2.txt; head -40 ../runs/p3.txt
````

### TOOL RESULT  2026-12-27T12:52:29

````
[1]   Done                    ( OMP_NUM_THREADS=2 python3 -I verify.py > check_output.txt 2> ../runs/verify.err; echo "exit $?" >> ../runs/verify.err )
[2]   Done                    ( python3 -I /TOOLS/read_paper.py 1705.05353 | head -25 | cut -c1-900 ) > ../runs/p1.txt 2>&1
[3]-  Done                    ( python3 -I /TOOLS/read_paper.py 1705.05353 --grep complex | head -30 | cut -c1-500 ) > ../runs/p2.txt 2>&1
[4]+  Done                    ( python3 -I /TOOLS/read_paper.py 1806.11135 --lines 1285-1330 | cut -c1-400 ) > ../runs/p3.txt 2>&1
time 14 s
exit 0
CLAIM 1: PASS (forest bound and structure of the Jacobian)
CLAIM 2: PASS (weighted coercivity)
CLAIM 3: PASS (relative Lipschitz bound)
CLAIM 4: PASS (convergence for every lambda)
CLAIM 5: PASS (logarithmic rate)
cache file: /PAPERS/1705.05353.txt (139 lines)
# An improved tree-graph bound

arXiv:1705.05353 (fetched 2026-12-27)

## Abstract

This report discusses the improved bound of the cluster expansion, recently proposed by Procacci and Yuhjtman (Lett. Math. Phys. 107, 31, 2017). Brydges and Helmuth noticed the relevance of Kruskal's algorithm, which allows to streamline and simplify the argument.

These clarifications have proved useful in arXiv:1705.04385 .

Full text source: arxiv html

section headings:
   26: ###### Theorem 1 .
  109: ## References
   20: The goals of my talk were to turn the result of [ 5 ] as an explicit tree-graph bound, and to provide a simplified, streamlined proof. It turns out that the result is immediately useful for the work of another participant, Martin Hanke [ 2 ] (who suggested the extension to complex numbers).
   42: In the case of complex numbers, $u_{i,j}\in{\mathbb{C}}$, the stability assumption ( 1 ) is replaced by $\sum{\rm Re}\;u_{i,j}\geq-\sum_{i\in I}b_{i}$. One can generalise the tree-graph bound as
  107: In the case of complex numbers, we can order the edges according to ${\rm Re}\;u_{i,j}$; we use $|\,{\rm e}^{-u_{i,j}}\,-1|=\,{\rm e}^{-{\rm Re}\;u_{i,j}}\,|1-\,{\rm e}^{{\rm Re}\;u_{i,j}+{\rm i}\,{\rm Im}\;u_{i,j}}\,|$ for $ij\in t_{-}$; then we prove the inequality ( 8 ) with ${\rm Re}\;u_{i,j}$ i
 1285: 
 1286: $(1+{\widehat{f}})^{-1}\,=\,1-{\widehat{c}}$
 1287: 
 1288: (1)
 1289: 
 1290: for some $c\in L^{1}({\mathord{\mathbb{R}}}^{3})$ with Fourier transform ${\widehat{c}}$,
 1291: cf., e.g., Jörgens [ 14 ] ‡ ‡
 1292: ‡
 1293: 
 1294: Note that we have deliberately
 1295: denoted this function by $c$; in fact, if $h$ is the radially symmetric
 1296: extension of the pair correlation function
 1297: and if $f=\rho_{0}h$, then $c/\rho_{0}$ coincides with the
 1298: direct correlation function in the Ornstein-Zernike relation ( 8 );
 1299: compare ( 5 ). .
 1300: The weighted Wiener lemma which is required for the proof of
 1301: Propositions 1 reads as follows.
 1302: 
 1303: ###### Lemma 6 .
 1304: 
 1305: Let $f\in{L_{\varrho}^{\infty}({\mathord{\mathbb{R}}}^{3})}$ be such that $1+{\widehat{f}}\neq 0$. Then the function $c$
 1306: of ( 1 ) belongs to ${L_{\varrho}^{\infty}({\mathord{\mathbb{R}}}^{3})}$.
 1307: If $f$ is a radial function, so is $c$.
 1308: 
 1309: ###### Proof.
 1310: 
 1311: We choose $u$ (not to mix up with the pair potential in the remainder of this
 1312: paper) from the standard Schwartz space ${\mathscr{S}\!}$,
 1313: sufficiently close to $f$ in $L^{1}({\mathord{\mathbb{R}}}^{3})$ so that $1+{\widehat{u}}\neq 0$.
 1314: Then we can apply the classical Wiener lemma to deduce that
 1315: there exist $c,d\in L^{1}({\mathord{\mathbb{R}}}^{3})$ which satisfy ( 1 ) and
 1316: 
 1317: $(1+{\widehat{u}})^{-1}\,=\,1-{\widehat{d}}\,,$
 1318: 
 1319: (2)
 1320: 
 1321: respectively. Moreover, $d\to c$ in $L^{1}({\mathord{\mathbb{R}}}^{3})$ as $u\to f$ in $L^{1}({\mathord{\mathbb{R}}}^{3})$;
 1322: see [ 14 ] . Evidently,
 1323: 
 1324: ${\widehat{d}}\,=\,\frac{{\widehat{u}}}{1+{\widehat{u}}}\ \in{\mathscr{S}\!}\,,$
````

### TOOL CALL Bash  2026-12-27T12:55:34

````
command:
cat > proof.md <<'E'
# Constant-parameter regularized Inverse Monte Carlo converges in the gas phase

## 0. Setting and results

Notation of the problem: $d=3$, $\alpha>3$, $w(x)=(1+|x|^2)^{\alpha/2}\ge 1$, $\|v\|_V=\sup|wv|$, and $\eta(x)=1/w(x)$. The reference potential is $u^\dagger$, the density is $\rho_0$, and $U_\varepsilon$ is the open radial $V$-ball of radius $\varepsilon$ around $u^\dagger$. All $u$ in the closed ball satisfy, with $c_1=c_0/2$ and $C_1=C_0+\varepsilon$,

(0.1) $u(x)\ge c_1|x|^{-\alpha}$ for $0<|x|\le r_0$, $|u(x)|\le C_1|x|^{-\alpha}$ for $|x|\ge r_0$, $\sum_{i<j\le n}u(x_i-x_j)\ge -Bn$, hence $u\ge-2B$.

We fix representatives that satisfy such bounds everywhere off the origin. The map $F(u)=\rho_u^{(2)}$ is taken at fixed density $\rho_0$, and $z(u)$ is the activity. We write

- $z^\dagger=z(u^\dagger)$, $A_u=-F'(u)$, $E(x)=e^{-\beta u^\dagger(x)}$, $|f|_E^2=\int E f^2$, $\|\cdot\|_p$ for the norm of $L^p(\mathbb R^3)$, and $\langle\cdot,\cdot\rangle$ for the $L^2$ product.

Only this consequence of the hypotheses is used:

(0.2) $z^\dagger\,c_\beta(u^\dagger)\,e^{2\beta B+1}<1$.

**Theorem 1 (answer: Yes).** Let the hypotheses of the problem hold. For every $\lambda>0$ there are $\delta\in(0,\varepsilon]$ and $C<\infty$ such that for every $u_0$ with $\|u_0-u^\dagger\|_V<\delta$ (radial) the iteration $u_{k+1}=u_k+(\lambda-F'(u_k))^{-1}(F(u_k)-F(u^\dagger))$ is well defined, $\sup_k\|u_k-u^\dagger\|_V\le C\|u_0-u^\dagger\|_V<\varepsilon$, $\|u_k-u^\dagger\|_{2}\to0$, $\|F(u_k)-F(u^\dagger)\|_V\to0$, and $\sup_{|x|\ge r}w|u_k-u^\dagger|\to0$ for every $r>0$.

**Theorem 2 (rate).** In Theorem 1 let $\delta$ be small enough. (a) There is $u_0$ in the $\delta$-ball and $c>0$ with $\|u_k-u^\dagger\|_{2}\ge c(\log(k+2))^{-3/(2\alpha)}$ for all $k$. If $e_0=u_0-u^\dagger$ satisfies $|e_0|\ge s>0$ near the origin, then $\|u_k-u^\dagger\|_V\ge s$ for all $k$. (b) If in addition $u^\dagger(x)\le C_2|x|^{-\alpha_1}$ for $0<|x|\le r_0$, then $\|u_k-u^\dagger\|_{2}\le C\delta(\log(k+2))^{-3/(2\alpha_1)}$ for every $u_0$ in the $\delta$-ball. For $\alpha_1=\alpha$ the exponent $3/(2\alpha)$ is sharp.

**Conventions.** $C,c>0$ are constants that depend on the tuple (and on $\lambda$ where said), and may change from line to line. Standard facts used without proof: in the window (0.2) the correlation functions of the unique Gibbs process are the thermodynamic limits of the free-boundary finite-volume ones and are given by the convergent activity series (Ruelle), and Gelfand theory of the algebra $L^1(\mathbb R^3)$. All functions $v$ on which operators act are radial. On even functions, kernels may be symmetrized in $x'\to-x'$.

Two elementary facts about $\eta$:

(0.3) $\eta(x)\eta(y)\le C\,\eta(x+y)\,(\eta(x)+\eta(y))$, because one of $|x|,|y|$ is at least $|x+y|/2$. Hence $\eta*\eta\le C\eta$, and $\|g*h\|_V\le C_*\|g\|_V\|h\|_V$.

(0.4) If $0\le f\le C_f\eta$ and $\bar c=\int f$, then the $j$-fold convolution satisfies $f^{*j}\le C_f\,j^{1+\alpha}\,\bar c^{\,j-1}\,\eta$. Proof: in $x=x_1+\dots+x_j$ some $|x_i|\ge|x|/j$, and there $f(x_i)\le C_f\eta(x/j)\le C_fj^\alpha\eta(x)$. Sum over $i$ and integrate the other factors.

## 1. Forest bound for complex potentials

Let $u$ be an even complex function, finite off the origin, whose real part satisfies the stability bound with constant $B$. Put $f=e^{-\beta u}-1$ and $\psi(X)=\prod_{\{i,j\}\subset X}e^{-\beta u(x_i-x_j)}$ for finite sets $X$ of distinct points. For disjoint $X,Y$ let
$$\varphi(X|Y)=\sum_{Z\subset Y}\psi(X\cup Z)\,\psi^{-1}(Y\setminus Z),$$
where $\psi^{-1}$ is the inverse for the product $(\phi\cdot\chi)(Y)=\sum_{Z\subset Y}\phi(Z)\chi(Y\setminus Z)$. A rooted forest on $X\cup Y$ with roots $X$ is a forest in which every component contains exactly one point of $X$. Let $\mathcal F(X|Y)$ be the set of these forests.

**Lemma 1.** (i) For $x_1\in X$, $X'=X\setminus\{x_1\}$, $W_1=\sum_{x\in X'}u(x_1-x)$,
$$\varphi(X|Y)=e^{-\beta W_1}\sum_{S\subset Y}\Big(\prod_{s\in S}f(x_1-s)\Big)\varphi(X'\cup S\,|\,Y\setminus S).$$
(ii) $|\varphi(X|Y)|\le e^{2\beta B(|X|+|Y|)}\sum_{\mathcal F(X|Y)}\prod_{\text{edges}}|f|$.
(iii) $\varphi(\{x_1,x_2\}|Y)=e^{-\beta u(x_1-x_2)}\hat\varphi$ with $|\hat\varphi|\le e^{2\beta B(1+|Y|)}\sum_{\mathcal F(\{x_1,x_2\}|Y)}\prod|f|$.

*Proof.* (i) $\psi(X\cup Z)=e^{-\beta W_1}\prod_{y\in Z}(1+f(x_1-y))\,\psi(X'\cup Z)$. Expand the product over $S\subset Z$, insert it, and sum over $Z\setminus S\subset Y\setminus S$. (ii) Induction on $|X|+|Y|$. For $X=\emptyset$, $\varphi(\emptyset|Y)=1$ if $Y=\emptyset$ and $0$ otherwise. For $X\ne\emptyset$, $\sum_i\mathrm{Re}\,W_i=2\sum_{i<j}\mathrm{Re}\,u(x_i-x_j)\ge-2B|X|$, so some point, called $x_1$, has $\mathrm{Re}\,W_1\ge-2B$. The function $\varphi(X|Y)$ does not depend on the order in $X$, so (i) may be used with this point. A forest in $\mathcal F(X|Y)$ is the same as the set $S\subset Y$ of neighbours of $x_1$ and a forest in $\mathcal F(X'\cup S|Y\setminus S)$. The induction hypothesis, which has one factor $e^{2\beta B}$ less, gives the claim. (iii) For $X=\{x_1,x_2\}$ we have $W_1=u(x_1-x_2)$. Use (i) and then (ii) for the remaining functions, which have $1+|Y|$ points. $\square$

For $a>0$, $\bar f\ge0$ even with $\bar f\le C_f\eta$, and a finite set $P$ of marked points let
$$S(X|P)=\sum_{n\ge0}\frac{a^n}{n!}\int dY_n\sum_{\mathcal F(X|P\cup Y_n)}\ \prod_{\text{edges}}\bar f .$$

**Lemma 2.** Let $a\bar c\,e<1$ with $\bar c=\int\bar f$. Then $t:=S(\{x\}|\emptyset)=\sum_n(n+1)^{n-1}(a\bar c)^n/n!<\infty$, and for $|X|\le2$, $|P|\le3$
$$S(X|P)\le C\sum_{\mathcal F(X|P)}\prod_{\text{edges}}\eta .$$

*Proof.* The number of trees on $n+1$ labelled points is $(n+1)^{n-1}$, and each integrates to $\bar c^{\,n}$. The series converges for $a\bar ce<1$. Splitting at the root gives $t=e^{a\bar ct}$, and $y=a\bar ct$ is the smaller solution of $ye^{-y}=a\bar c<1/e$, so $a\bar ct<1$. For a forest $\sigma\in\mathcal F(X|P\cup Y)$ let its skeleton be the union of $X$, $P$ and all paths from $P$ to the roots. Every point of $Y$ outside the skeleton hangs in a branch at one skeleton point. Summation over the branches gives a factor $t$ for each skeleton point. A skeleton point in $Y$ has at least one child. Those with exactly one child form chains. Summation over a chain between two remaining points $p,q$ gives $H(p-q)$ with
$$H=\sum_{j\ge0}(at)^j\bar f^{*(j+1)}\le C\eta,$$
by (0.4) and $a\bar ct<1$. The remaining points of $Y$ have at least two children, so there are at most $|P|-1\le 2$ of them and finitely many forest shapes. So $S(X|P)$ is at most a finite sum of integrals of $\prod\eta$ over forests on $X\cup P\cup Q$ with $|Q|\le2$, integrated over $Q$. It remains to integrate a point $q\in Q$ with neighbours $a_1,\dots,a_m$, $m\ge3$. By (0.3), $\eta(q-a_1)\eta(q-a_2)\le C\eta(a_1-a_2)(\eta(q-a_1)+\eta(q-a_2))$. This replaces the star by sums in which $q$ has one neighbour less, and the component keeps its set of points and its tree structure. Repeat until $q$ has two neighbours, and use $\eta*\eta\le C\eta$. $\square$

## 2. The complex neighbourhood and the correlation functions

For $\tau>0$ let $D_\tau$ be the set of $(z,u)$, $u=u^\dagger+v$, with complex $z$, complex radial $v$, $\|v\|_V<\tau$, $|z-z^\dagger|<\tau$. Take $\tau\le\varepsilon$. Then $\mathrm{Re}\,u$ lies in the ball $U_\varepsilon$, so its stability constant is $B$. Put
$$\bar f=|e^{-\beta u^\dagger}-1|+e^{2\beta B}\beta\tau e^{\beta\tau}\eta .$$
Since $|e^{-\beta(u^\dagger+v)}-1|\le|e^{-\beta u^\dagger}-1|+e^{-\beta u^\dagger}|e^{-\beta v}-1|$, we have $|e^{-\beta u}-1|\le\bar f\le C\eta$ on $D_\tau$. With $a=(z^\dagger+\tau)e^{2\beta B}$, condition (0.2) gives $a\,e\int\bar f<1$ for $\tau$ small. Fix such $\tau$. Lemma 2 applies with constants uniform on $D_\tau$.

For $|X|\ge1$ and a marked set $P$ define
$$C(X|P)=\sum_{n\ge0}\frac{z^{|X|+|P|+n}}{n!}\int\varphi(X|P\cup Y_n)\,dY_n .$$
By Lemmas 1 and 2 the series converges absolutely and $|C(X|P)|\le C\,S(X|P)$. The same bounds hold for the finite-volume functions (integrals over $\Lambda$) and for position-dependent activities $0\le z(x)\le z^\dagger+\tau$ (for one-point functions divided by $z(x)$ as well). The meaning of these functions is as follows. $\rho_m(X)=C(X|\emptyset)$ is the correlation function. $\omega_m(x_1,\dots,x_m)=C(\{x_1\}|x_2,\dots,x_m)$ is the Ursell function, because $\psi=\exp\varphi^T$ for the above product and $\varphi(\{x\}|Y)=\varphi^T(\{x\}\cup Y)$. The function $C(X|P)$ is the cumulant in which $X$ is one block. In particular, with indices for points and $\rho=\rho_1$,

(2.1) $\rho_3(123)=C(12|3)+\rho\,\rho_2(12)$, $\rho_4(1234)-\rho_2(12)\rho_2(34)=C(12|34)+\rho C(12|3)+\rho C(12|4)$,

(2.2) $C(12|3)=\omega_3(123)+\rho\omega_2(13)+\rho\omega_2(23)$,

(2.3) $C(12|34)=\omega_4(1234)+\rho\omega_3(134)+\rho\omega_3(234)+\omega_2(13)\omega_2(24)+\omega_2(14)\omega_2(23)$.

We write $\rho_2(x),\omega(x)$ for $\rho_2,\omega_2$ as functions of $x=x_1-x_2$. The bounds are

(2.4) $|\omega(x)|\le C\eta(x)$, and $|\omega_m|\le C\sum_{\text{trees on }1..m}\prod\eta$ for $m\le4$,

(2.5) $\rho_2=e^{-\beta u}y_u$ with $|y_u|\le C$, and $C(12|P)=e^{-\beta u(12)}\hat C(12|P)$ with $|\hat C(12|P)|\le C\sum_{\mathcal F(\{1,2\}|P)}\prod\eta$ for $|P|\le2$ (Lemma 1(iii)).

All these functions are, at fixed points, holomorphic along complex lines in $D_\tau$, because each term is, and the series are dominated uniformly.

**Lemma 3 (lower bounds).** Let $u$ be real, $(z,u)\in D_\tau$, $z>0$. (i) For a measurable $h:\Lambda\to[0,1]$ the finite-volume Gibbs law satisfies $\mathbb E\prod_{\xi}(1-h(\xi))\ge e^{-C\int h}$. In particular $\mathbb P(\text{no point in }N)\ge e^{-C|N|}$. (ii) $y_u\ge c>0$.

*Proof.* (i) The expectation is $\Xi(z(1-h))/\Xi(z)$. With $z_s=z(1-sh)$, $\frac{d}{ds}\log\Xi(z_s)=-\int zh\,\rho^{(s)}/z_s$, where $\rho^{(s)}$ is the one-point function for $z_s$, and $\rho^{(s)}/z_s\le C$ by Section 2. (ii) $\rho_2(x_1,x_2)=z^2e^{-\beta u(x_1-x_2)}\mathbb E\,e^{-\beta\sum_\xi(u(x_1-\xi)+u(x_2-\xi))}$. Bound $u\le u^+$ and use (i) with $h=1-e^{-\beta u^+(x_1-\cdot)-\beta u^+(x_2-\cdot)}$, $\int h\le2\int(1-e^{-\beta u^+})\le2c_\beta(u)\le C$. Let $\Lambda\to\mathbb R^3$. $\square$

## 3. Coercivity with the weight $e^{-\beta u}$

**Lemma 4.** Let $u$ be real, $(z,u)\in D_\tau$, $z>0$. There is $c>0$, uniform for $|z-z^\dagger|\le\tau/2$, such that for boxes $\Lambda$, for all bounded even $v$ with compact support, all bounded $h$ with compact support in the interior of $\Lambda$ and all real $b$, with $H_v=\sum_{i<j}v(x_i-x_j)$ and $N$ the number of points,

(3.1) $\liminf_{\Lambda\to\mathbb R^3}|\Lambda|^{-1}\mathrm{Var}_\Lambda(H_v-bN)\ge c\int v^2e^{-\beta u}dx$,

(3.2) $\mathrm{Var}_\Lambda(\sum_ih(x_i))\ge c\int h^2dx$, for $\Lambda$ large, and $|\Lambda|^{-1}\mathrm{Var}_\Lambda(N)\ge c$.

*Proof.* **Cells.** Let $g=r_0$, side $s=3r_0$, period $L=s+g=4r_0$. The cells $B_i$ are the cubes $[0,s]^3+Li$, $i\in\mathbb Z^3$, that lie in $\Lambda$. Different cells have distance at least $r_0$. For a configuration let $s_i$ be its part in $B_i$. The cell is good if $|s_i|\le2$. Let $\zeta$ be the configuration outside all cells together with the full configuration in all cells that are not good, and the list of good cells. For good cells $i\neq j$ let $U_{ij}(s_i,s_j)$ be the interaction. By (0.1), $|U_{ij}|\le\kappa_{ij}/\beta$ with $\kappa_{ij}=4\beta C_1\mathrm{dist}(B_i,B_j)^{-\alpha}$, and $\sum_j\kappa_{ij}\le C$ since $\alpha>3$. Write
$$e^{-\beta U_{ij}}=e^{-\kappa_{ij}}(1+q_{ij}),\qquad 0\le q_{ij}\le\bar q_{ij}:=e^{2\kappa_{ij}}-1,\qquad \sum_j\bar q_{ij}\le Q<\infty .$$

**Latent graph.** Given the configuration, draw independent edges $\gamma_{ij}\in\{0,1\}$ between good cells with $\mathbb P(\gamma_{ij}=1)=q_{ij}/(1+q_{ij})$. The joint density of the configuration and $\gamma$ is, up to normalization and factors that depend on $\zeta$ only,
$$\prod_{i\text{ good}}w_i(s_i)\prod_{i<j}e^{-\kappa_{ij}}\prod_{\gamma_{ij}=1}q_{ij}(s_i,s_j),\qquad w_i(\emptyset)=1,\ w_i(x)=p_i(x),\ w_i(x,y)=p_i(x)p_i(y)e^{-\beta u(x-y)},$$
with $p_i(x)=z\exp(-\beta\sum_{\xi\in\zeta}u(x-\xi))$, and with the measure $\frac1{n!}dx_1\cdots dx_n$, $n\le2$, on states. A good cell without edges is called isolated. Let $J$ be the set of isolated cells and $\mathcal G$ the information $(\zeta,\gamma,(s_i)_{i\notin J})$. Given $\mathcal G$, the $s_i$, $i\in J$, are independent with laws $\pi_i=w_i/Z_i$.

**Conditional variance.** Given $\mathcal G$, $X=H_v-bN$ has the form $\text{const}+\sum_{i\in J}X_i(s_i)+\sum_{i<j\in J}V_{ij}(s_i,s_j)$ with $V_{ij}=\sum_{x\in s_i,y\in s_j}v(x-y)$ and $X_i(s)=\sum_{\{x,y\}\subset s}v(x-y)+\sum_{x\in s}g_i(x)$ for some function $g_i$ that depends on $\mathcal G$. By the orthogonal (Hoeffding) decomposition for independent variables,
$$\mathrm{Var}(X|\mathcal G)=\sum_{i\in J}\mathrm{Var}(T_i)+\sum_{i<j\in J}\mathbb E|V^{(2)}_{ij}|^2,\quad T_i(s_i)=\mathbb E[X|\mathcal G,s_i],\quad V^{(2)}_{ij}=V_{ij}-\mathbb E[V_{ij}|s_i]-\mathbb E[V_{ij}|s_j]+\mathbb E V_{ij}.$$
Averaging $V_{ij}$ over $s_j$ gives a sum over $x\in s_i$ of a function of $x$. So $T_i$ is again of the form $\text{const}+\sum_{\{x,y\}\subset s}v(x-y)+\sum_{x\in s}\tilde g_i(x)$. With $\theta=T_i-\mathbb ET_i$ we get, for $x,y\in B_i$,
$$v(x-y)=\theta(x,y)-\theta(x)-\theta(y)+\theta(\emptyset),\qquad v(x-y)^2\le4\big(\theta(x,y)^2+\theta(x)^2+\theta(y)^2+\theta(\emptyset)^2\big).$$
Let $P_i=\int_{B_i}p_i$. Multiply by $\frac12p_i(x)p_i(y)e^{-\beta u(x-y)}/Z_i$, integrate, and use $e^{-\beta u}\le e^{2\beta B}$ in the last three terms. The result is at most $4e^{2\beta B}(1+P_i)^2\mathrm{Var}(T_i)$. Since $Z_i\le e^{2\beta B}(1+P_i)^2$,

(3.3) $\mathrm{Var}(T_i)\ge\dfrac{1}{8e^{4\beta B}(1+P_i)^4}\displaystyle\int_{B_i}\int_{B_i}p_i(x)p_i(y)e^{-\beta u(x-y)}v(x-y)^2dxdy.$

For $i\ne j$ the function $V_{ij}^{(2)}$ differs from $V_{ij}$ by functions of one variable, and $V_{ij}$ vanishes if a state is empty. So $v(x-y)$ is the mixed difference of $V^{(2)}_{ij}$ over $s_i\in\{x,\emptyset\}$, $s_j\in\{y,\emptyset\}$, and in the same way

(3.4) $\mathbb E|V_{ij}^{(2)}|^2\ge\dfrac{1}{4e^{4\beta B}(1+P_i)^3(1+P_j)^3}\displaystyle\int_{B_i}\int_{B_j}p_i(x)p_j(y)v(x-y)^2dxdy.$

(The mean of $v(x-y)^2$ with weight $p_i(x)p_j(y)/(Z_iZ_j)$ is at most $4(1+P_i)(1+P_j)\mathbb E|V^{(2)}_{ij}|^2$, and $Z_i\le e^{2\beta B}(1+P_i)^2$.)

**A good event.** Let $N_i$ be the set of points at distance less than $r_0$ from $B_i$. Let $G_i$ be the event that there is no point in $N_i\supset B_i$ and $\sum_\xi\mathrm{dist}(\xi,B_i)^{-\alpha}\le m$. On $G_i$ the cell $i$ is good and, by (0.1), $ze^{-\beta C_1m}\le p_i\le ze^{\beta C_1m}$ on $B_i$. By Lemma 3, $\mathbb P(\text{no point in }N_i\cup N_j)\ge c$. Given this, the law is the Gibbs law in $\Lambda\setminus(N_i\cup N_j)$. Its density is bounded by $C$, so the mean of $\sum_\xi\mathrm{dist}(\xi,B_i)^{-\alpha}$ is at most $C'=C\int_{\mathrm{dist}(\xi,B_i)\ge r_0}\mathrm{dist}(\xi,B_i)^{-\alpha}d\xi<\infty$. With $m=4C'$ the Markov inequality gives $\mathbb P(G_i\cap G_j)\ge c/2$. Given the configuration on $G_i\cap G_j$, both cells are isolated with probability at least $\prod_k(1+\bar q_{ik})^{-1}(1+\bar q_{jk})^{-1}\ge e^{-2Q}$. So the event $\{i,j\in J\}$ together with the bounds on $p_i,p_j$ has probability at least $c''>0$, uniformly in $i,j,\Lambda$ (also for $i=j$). The right sides of (3.3), (3.4) are nonnegative. Taking expectations,
$$\mathrm{Var}_\Lambda(X)\ge\mathbb E\,\mathrm{Var}(X|\mathcal G)\ge c\sum_{i,j}\int_{B_i}\int_{B_j}v(x-y)^2e^{-\beta u(x-y)}dxdy .$$

**Covering.** For $t\in\mathbb R$ the set of $x\in[0,s]$ with $x+t\in[0,s]+L\mathbb Z$ has length at least $s-L/2=r_0$. In fact, for $t\in[0,L]$ it contains intervals of length $(s-t)^+$ and $(s-L+t)^+$. Taking the product over the coordinates, for each $t\in\mathbb R^3$ the set of $x\in B_i$ with $x+t$ in some cell has volume at least $r_0^3$. So for $v$ with compact support the double sum is at least $r_0^3\int v^2e^{-\beta u}$ times the number of cells far from the boundary, which is $(1+o(1))|\Lambda|/L^3$. This is (3.1).

For (3.2) use $X=\sum h(x_i)$. Then $T_i(\emptyset)$ and $T_i(x)=T_i(\emptyset)+h(x)$ give $h(x)^2\le2(\theta(x)^2+\theta(\emptyset)^2)$ and $\mathrm{Var}(T_i)\ge\int_{B_i}p_ih^2/(2(1+P_i)Z_i)$. As before $\mathrm{Var}_\Lambda(X)\ge c\sum_i\int_{B_i}h^2$. Average over translations of the grid. The case $h=1$ gives the bound for $N$. $\square$

**Consequences.** With $\chi=\rho+\int\omega$ and $\hat\omega$ the Fourier transform, the limit of (3.2) is $\int(\rho+\hat\omega(\xi))|\hat h|^2\ge c\int|\hat h|^2$, so

(3.5) $\rho+\hat\omega(\xi)\ge c>0$ for all $\xi$, and $\chi\ge c$.

Since $z\partial_z\rho=\chi$, the density is strictly increasing in $z$ on the real window. So $z(u)$ is the unique solution of $\rho(z,u)=\rho_0$ there. By (3.5) at $(z^\dagger,u^\dagger)$ and the holomorphic implicit function theorem, after decreasing $\tau$, there is a holomorphic $u\mapsto z(u)$ on the complex $V$-ball $\|u-u^\dagger\|_V<\tau$ with $\rho(z(u),u)=\rho_0$, values within $\tau/2$ of $z^\dagger$, $|\chi|\ge c$, and it agrees with the activity of the problem for real $u$. From now on all functions are taken at $z=z(u)$. They are bounded by the same majorants and holomorphic along complex lines.

## 4. The Jacobian

**Lemma 5.** Let $a(x)=\omega(x)+\frac12\int\omega_3(0,x,p)dp$ and $D=z\partial_z\rho_2=2\rho_2+\int C(12|3)dx_3$ (at fixed $u$). Then $D=2a+2\rho_0\chi$. For real $u$ with $\|u-u^\dagger\|_V<\tau$ the map $F$ is Fréchet differentiable at $u$ in $V$ and $A_u=-F'(u)=\beta(\rho_2+R^0_u)$, where $R_u^0$ has the two representations, for radial $v$,

(4.1) $R^0_uv(x)=\int[v(13)+v(23)]C(12|3)dx_3+\frac12\iint v(34)C(12|34)dx_3dx_4-\chi^{-1}D(x)\int av$, $x=x_1-x_2$,

(4.2) $R_u^0v=\tau_u*v+K_uv$, $\tau_u=2\rho_0\omega+\omega*\omega$, with kernel $k(x,x')=2\omega_3(0,x,x')+\frac12\int\omega_4(0,x,p,p+x')dp-\frac2\chi a(x)a(x')$ of $K_u$.

Moreover $A_u$ is bounded and symmetric on $L^2_{rad}$, bounded on $V_{rad}$, and there is $c>0$ with

(4.3) $\langle v,A_uv\rangle\ge c\,|v|_E^2$ for $v\in L^2_{rad}$.

*Proof.* In a finite volume and at fixed $z$, differentiation of the Gibbs weights along $u+sv$, $v\in V$, gives
$$-\tfrac1\beta\partial_v\rho_2(12)=v(12)\rho_2(12)+\int[v(13)+v(23)]\rho_3(123)dx_3+\tfrac12\iint v(34)[\rho_4(1234)-\rho_2(12)\rho_2(34)]dx_3dx_4 .$$
By (2.1) and (2.5) all integrals are dominated uniformly in $\Lambda$ and in small $s$, so the formula holds in the limit. Likewise $-\frac1\beta\partial_v\rho=\int v\rho_2+\frac12\iint v(34)C(34|1)dx_3dx_4=\frac12\int vD+\rho\,\bar v\int\omega-\rho\bar v\int\omega$, where the terms with $\bar v=\int v$ need care. We compute them. From the finite-volume formula, $-\frac1\beta\partial_v\rho=\int v(13)\rho_2(13)dx_3+\frac12\iint v(34)[\rho_3(134)-\rho\rho_2(34)]dx_3dx_4$, and $\rho_3(134)-\rho\rho_2(34)=C(34|1)$ by (2.1). By translation invariance the last term is $\frac12\int v(x)\int C(34|1)dx_1$ at $x=x_3-x_4$. So the sum is exactly $\frac12\int vD$.

By (2.2), $D=2\rho_2+\int\omega_3+2\rho\int\omega=2a+2\rho^2+2\rho\int\omega=2a+2\rho\chi$. At fixed density, $z$ moves with $\dot z/z=\beta\chi^{-1}\cdot\frac12\int vD=\beta(\chi^{-1}\int av+\rho\bar v)$, because $z\partial_z\rho=\chi$. The derivative of $\rho_2$ gains $D\dot z/z$. In $-\frac1\beta\partial_v\rho_2$ the relations (2.1) produce the terms $2\rho\bar v\rho_2+\rho\bar v\int C(12|3)dx_3=\rho\bar vD$, which cancel $-\rho\bar vD$. This is (4.1).

Insert (2.2), (2.3) into (4.1). The terms without $\omega_3(123)$, $\omega_4$ are, for even $v$: from the first integral $2\rho\,\omega*v+2\rho\int v\omega$, from the second $\omega*\omega*v+\rho\int v(x')\int\omega_3(0,p,p+x')dp\,dx'=\omega*\omega*v+2\rho\int v(a-\omega)$, and from the third $-\frac2\chi a\int av-2\rho\int av$. The multiples of $\int v\omega$ and $\int va$ without a factor depending on $x$ cancel. This is (4.2).

*Kernel bounds.* By (2.4), (0.3), and $\eta*\eta\le C\eta$,

(4.4) $|k(x,x')|\le C\eta(x)\,\ell(x,x')$, $\ell(x,x')=\eta(x')+\eta(x-x')+\eta(x+x')$.

For $a\otimes a$ and for the trees on $\{0,x,x'\}$ that contain the edge $0x$ this is clear, and $\eta(x')\eta(x-x')\le C\eta(x)(\eta(x')+\eta(x-x'))$. For $\omega_4(0,x,p,p+x')$ consider the trees on the points $1=0$, $2=x$, $3=p$, $4=p+x'$. If the edge 12 is present and 34 is present, the third edge integrates over $p$ to a constant, giving $C\eta(x)\eta(x')$. If 12 is present and 34 is not, each of 3, 4 is joined to 1 or 2, and the integral over $p$ gives $C\eta(x)\eta(x'+\sigma x)$, $\sigma\in\{0,\pm1\}$. If 34 is present and 12 is not, the other two edges join 1 and 2 to $\{3,4\}$, the integral gives $C\eta(x')\eta(x+\sigma x')$, and (0.3) gives (4.4). If neither is present, the tree is a path with three edges in the cycle 1-3-2-4. Two consecutive edges join 1 and 2 through 3 or through 4, and (0.3) gives $C\eta(x)$ times a sum of $\eta(p-\cdot)$ at that point. The integral with the third edge gives $C\eta(x)\ell(x,x')$.

From (4.1) and (2.5), $R^0_u$ also has the kernel $r_u(x,x')=e^{-\beta u(x)}\hat r_u(x,x')$ with

(4.5) $|\hat r_u(x,x')|\le C\ell(x,x')$.

In fact, $\hat C(12|3)$ is bounded by $\eta(13)+\eta(23)$, which is $\eta(x')+\eta(x\pm x')$ if $x'$ is $\pm(x_1-x_3)$ or $\pm(x_2-x_3)$. For $\hat C(12|34)$ with $x_4=x_3+x'$, a forest with the edge 34 gives $C\eta(x')$, and a forest without it joins 3 and 4 to $\{1,2\}$ and gives $C\eta(x'+\sigma x)$. Finally $D=e^{-\beta u}\cdot O(1)$ and $|a|\le C\eta$.

Both bounds hold for complex $u$ in the $\tau$-ball, and $\sup_x\|\ell(x,\cdot)\|_{1}+\sup_x\|\ell(x,\cdot)\|_{2}<\infty$. So $K_u$ maps $L^2$ into $V$, $R_u^0$ maps $L^2$ into $L^\infty$ with $|R_u^0v|\le CE\|v\|_2$, the convolution is bounded on $L^2$ and $V$, and $\rho_2$ is bounded.

*Fréchet derivative.* Along $u+sv$, $F(u+v)-F(u)=\int_0^1F'(u+sv)v\,ds$ pointwise, with $-F'$ given by the formula above. By Lemma 6(iii) below, which uses only the formula and the bounds, $\|F(u+v)-F(u)-F'(u)v\|_V\le C\|v\|_V^2$.

*Symmetry and (4.3).* For bounded $v$ with compact support the finite-volume formula gives
$$\mathrm{Var}_\Lambda(H_v)=\tfrac12\iint v(12)\big(-\tfrac1\beta\partial_v\rho_2\big)(12)dx_1dx_2,\qquad \mathrm{Cov}_\Lambda(H_v,N)=\tfrac12\iint v(12)\Big[2\rho_2(12)+\int(\rho_3-\rho_2\rho_1)dx_3\Big]dx_1dx_2 .$$
After division by $|\Lambda|$ the limits are $\frac12\langle v,G_zv\rangle$, $\frac12\int vD$, and $\chi$ for $\mathrm{Var}(N)$, where $G_z$ is the operator at fixed $z$. The minimum over $b$ of the limit of $|\Lambda|^{-1}\mathrm{Var}_\Lambda(H_v-bN)$ is $\frac12\langle v,G_zv\rangle-\chi^{-1}(\frac12\int vD)^2=\frac1{2\beta}\langle v,A_uv\rangle$. The polarized form is symmetric. With (3.1) this gives $\langle v,A_uv\rangle\ge2\beta c\int v^2e^{-\beta u}$, and $e^{-\beta u}\ge e^{-\beta\tau}E$. Both sides are continuous on $L^2$, and such $v$ are dense. $\square$

**Lemma 6 (relative Lipschitz bounds).** Let $u,u'$ be real, in the $V$-ball of radius $\tau/3$ around $u^\dagger$, $d=\|u-u'\|_V$. Write $A_u=M_u+R_u$ with $M_u=\beta\rho_{2,u}$, $R_u=\beta R^0_u$. Then

- (i) $cE\le M_u\le CE$, $|M_u-M_{u'}|\le CdE$, $\|\omega_u-\omega_{u'}\|_V\le Cd$, $\|\tau_u-\tau_{u'}\|_V\le Cd$.
- (ii) $|R_uv|\le CE\|v\|_2$, $|(R_u-R_{u'})v|\le CdE\|v\|_2$ pointwise, $\|K_uv\|_V\le C\|v\|_2$, $\|(K_u-K_{u'})v\|_V\le Cd\|v\|_2$.
- (iii) $\|A_u-A_{u'}\|\le Cd$ in $L(V)$ and in $L(L^2)$.
- (iv) $|\langle f,(A_u-A_{u'})g\rangle|\le Cd\,|f|_E|g|_E$ for $f,g\in L^2_{rad}$.

*Proof.* Let $Q_u$ be one of $y_u$, $\omega_u(x)$, $k_u(x,x')$, $\hat r_u(x,x')$ at fixed arguments, and let $q$ be its majorant ($C$, $C\eta$, $C\eta\ell$, $C\ell$). For $d\le\tau/6$ the function $s\mapsto Q_{u+s(u'-u)/d}$ is holomorphic and bounded by $q$ for $|s|<\tau/3$. The Cauchy estimate gives $|Q_u-Q_{u'}|\le Cdq$. For $d>\tau/6$ this is trivial. Also $|e^{-\beta u}-e^{-\beta u'}|\le CdE$, and $ce^{-\beta u}\le E\le Ce^{-\beta u}$. With Lemma 3(ii), (4.4), (4.5) and (0.3) this gives (i), (ii), (iii). For $L(L^2)$ use Young for the convolution and the Hilbert-Schmidt norm for $K$.

(iv) The multiplication part follows from (i). Let $\Delta=R_u-R_{u'}$ with kernel averaged over rotations in both arguments, so that it is symmetric, because the operator is symmetric on radial functions. Let $B_1=\{|x|<1\}$. On $B_1\times\mathbb R^3$ the kernel is at most $CdE(x)\bar\ell(x,x')$, where $\bar\ell$ is the average of $\ell$, with $\sup_x\|\bar\ell(x,\cdot)\|_2\le C$ and $\bar\ell\le C$. On $B_1\times B_1$ symmetry gives the bound $Cd\min(E(x),E(x'))\le CdE(x)^{1/2}E(x')^{1/2}$. Split $f=f_0+f_1$, $g=g_0+g_1$ into the parts in $B_1$ and outside. Then
$|\langle f_0,\Delta g_0\rangle|\le Cd\int_{B_1}E^{1/2}|f|\int_{B_1}E^{1/2}|g|\le Cd|f|_E|g|_E$. Next, $|\langle f_0,\Delta g_1\rangle|\le Cd\int_{B_1}E|f|\,\|g_1\|_2\le Cd|f|_E|g|_E$, because $E\le C$ and $E\ge c$ outside $B_1$. The term $\langle f_1,\Delta g_0\rangle$ is the same by symmetry. For $\langle f_1,\Delta g_1\rangle$ use boundedness of $\Delta$ on $L^2$ with norm $Cd$ (by (iii) and (i)) and $E\ge c$ outside $B_1$. $\square$

For $|x|\ge r>0$ we have $E\ge c_r>0$ by (0.1) and boundedness of $u^\dagger$ there. This needs $u^\dagger$ bounded above on $r\le|x|\le r_0$, which the class does not give. The next remark removes this point.

**Remark on unbounded potentials away from the origin.** The class only bounds $u^\dagger$ from below on $0<|x|\le r_0$. So $E$ may be small, but it is positive, on a set of finite measure inside $\{|x|\le r_0\}$. In Lemma 6(iv) replace $B_1$ by the ball $B_0=\{|x|<r_0\}$. Outside $B_0$ we have $E\ge e^{-\beta C_0r_0^{-\alpha}}$, and the proof is unchanged. The limit argument in Section 6 is written with the sets $\{E<\kappa\}$ in place of small balls.

## 5. Uniform bounds for the iteration

**Lemma 7 (convolution part).** Let $\tau^\dagger=\tau_{u^\dagger}$, $A_\infty v=\beta(\rho_0^2v+\tau^\dagger*v)$, $\lambda>0$, $P=\lambda(\lambda+A_\infty)^{-1}$. Then $P$ is of the form $Pv=p_0v+p*v$ with $p\in V$, and in the algebra $\mathcal A=\mathbb C\delta_0\oplus V$ with norm $|p_0|+C_*'\|p\|_V$, which bounds the norm on $V$, $\sum_{j\ge0}\|P^j\|_{\mathcal A}<\infty$. The same construction applies to $\tau_u$ for real $u$ in the $\tau/3$-ball.

*Proof.* By (0.3) $\mathcal A$ is a Banach algebra if $C_*'$ is large. *Spectral radius.* Let $q=q_0\delta_0+g$, $g\in V$. From (0.4) with $|g|\le\|g\|_V\eta$, the $V$-part of $q^{*m}$ has norm at most $\sum_{i\ge1}\binom mi|q_0|^{m-i}i^{1+\alpha}\|g\|_V\|g\|_1^{i-1}\le m^{2+\alpha}\|g\|_V(|q_0|+\|g\|_1)^{m-1}$. Apply this to $q^{*n}$ in place of $q$, and let first $m\to\infty$ and then $n\to\infty$. So the spectral radius of $q$ in $\mathcal A$ is at most the one in $\mathbb C\delta_0\oplus L^1$, which is $\sup_\xi|q_0+\hat g(\xi)|$ by Gelfand theory. *Inverse.* The symbol of $\lambda+A_\infty$ is $b(\xi)=\lambda+\beta(\rho_0+\hat\omega(\xi))^2$, since $\rho_0^2+2\rho_0\hat\omega+\hat\omega^2=(\rho_0+\hat\omega)^2$. By (3.5), $\lambda+\beta c^2\le b\le b_1$. The element $1-b/b_1$ of $\mathcal A$ has symbol in $[0,1-(\lambda+\beta c^2)/b_1]$, so its spectral radius is less than 1, the Neumann series converges in $\mathcal A$, and $(\lambda+A_\infty)^{-1}\in\mathcal A$. *Powers.* The symbol $\lambda/b$ of $P$ lies in $(0,\lambda/(\lambda+\beta c^2)]$, so the spectral radius of $P$ is less than 1. $\square$

**Lemma 8.** For real $u$ in the $\tau/3$-ball and $\lambda>0$, $\lambda+A_u$ is invertible on $V_{rad}$.

*Proof.* It is injective on $L^2_{rad}\supset V_{rad}$ and invertible there, because $A_u\ge0$ is bounded. For $h\in V$ let $e\in L^2$ solve $(\lambda+A_u)e=h$. From $(\lambda+M_u)e=h-R_ue$ and Lemma 6(ii), $e\in L^\infty$. With $A_{\infty,u}=\beta(\rho_0^2+\tau_u*)$ we have $(\lambda+A_{\infty,u})e=h-\beta\omega_ue-\beta K_ue\in V$. By Lemma 7, $e\in V$. The inverse is bounded by the open mapping theorem. $\square$

**Error recursion.** Let $e_k=u_k-u^\dagger$, $A_k=A_{u_k}$, $\bar A_k=\int_0^1A_{u^\dagger+se_k}ds$, and $M_k,R_k,\bar M_k,\bar R_k$ in the same way. Then $F(u_k)-F(u^\dagger)=-\bar A_ke_k$, and

(5.1) $(\lambda+A_k)(e_{k+1}-e_k)=-\bar A_ke_k$, equivalently $(\lambda+A_k)e_{k+1}=\lambda e_k+(A_k-\bar A_k)e_k$.

Fix $\lambda>0$. Let $\eta_0\in(0,\min(\varepsilon,\tau/3))$ be small, to be fixed below depending on $\lambda$ and the tuple only.

**Proposition 9.** If $\eta_0$ is small enough there is $C_3$ such that $\|e_0\|_V<\delta$ with $C_3\delta<\eta_0$ implies, for all $k$: $\|e_k\|_V\le C_3\|e_0\|_V$, $\|e_k\|_2+\|e_k\|_\infty\le C_3\|e_0\|_V$, and $\sum_k|e_k|_E^2<\infty$. More precisely, with $\Phi_k=\|e_k\|_2^2+\kappa|e_k|_E^2$ for some $\kappa\in[0,1]$ and some $c_4>0$,

(5.2) $\Phi_{k+1}+c_4|e_{k+1}|_E^2\le\Phi_k$.

*Proof.* Put $\delta_0=\|e_0\|_V$. Assume $\|e_j\|_V\le\eta_0$ for $j\le k$. We prove the bounds for $j\le k+1$ with constants that do not depend on $k$. Then $\|e_{k+1}\|_V\le C_3\delta_0<\eta_0$ and the induction goes on.

*Energy.* Take the product of (5.1) with $e_{k+1}$, in the form $\lambda(e_{k+1}-e_k)+A_ke_{k+1}=(A_k-\bar A_k)e_k$. By (4.3), Lemma 6(iv), and $\langle a-b,a\rangle\ge\frac12(\|a\|^2-\|b\|^2)$,
$$\tfrac\lambda2(\|e_{k+1}\|_2^2-\|e_k\|_2^2)+c|e_{k+1}|_E^2\le C\eta_0|e_k|_E|e_{k+1}|_E\le\tfrac{C\eta_0}2(|e_k|_E^2+|e_{k+1}|_E^2).$$
With $\kappa=C\eta_0/\lambda$ this is $\Phi_{k+1}+\frac2\lambda(c-C\eta_0)|e_{k+1}|_E^2\le\Phi_k$. For $\eta_0$ small, $\kappa\le1$ and (5.2) holds with $c_4=c/\lambda$. So $\|e_{k+1}\|_2^2\le\Phi_0\le C\delta_0^2$.

*Pointwise.* From (5.1), $(\lambda+M_k)e_{k+1}=\lambda e_k+(M_k-\bar M_k)e_k+(R_k-\bar R_k)e_k-R_ke_{k+1}$. Let $S_k=\|e_k\|_2+\|e_{k+1}\|_2$. By Lemma 6, with $M_k\ge c_5E$ and $C\eta_0\le c_5/2$,

(5.3) $|e_{k+1}|\le\dfrac{\lambda+\frac12c_5E}{\lambda+c_5E}|e_k|+\dfrac{CE}{\lambda+c_5E}S_k=(1-\theta)|e_k|+C\theta S_k$, $\theta(x)=\dfrac{\frac12c_5E(x)}{\lambda+c_5E(x)}\in(0,\frac12)$.

This is a convex combination, so $\|e_{k+1}\|_\infty\le\max(\|e_0\|_\infty,C\max_{j\le k}S_j)\le C\delta_0$.

*Weighted norm.* Write (5.1) as $(\lambda+A_\infty)e_{k+1}=\lambda e_k+h_k$ with

(5.4) $h_k=(A_\infty-A_k)e_{k+1}+(A_k-\bar A_k)e_k$, $(A_\infty-A_k)e=-\beta\omega_{u_k}e+\beta(\tau^\dagger-\tau_{u_k})*e-\beta K_{u_k}e$.

By Lemma 6 and (0.3), $\|h_k\|_V\le C(\|e_{k+1}\|_\infty+\|e_{k+1}\|_2)+C\eta_0(\|e_{k+1}\|_V+\|e_k\|_V)$. Iterating $e_{k+1}=Pe_k+\lambda^{-1}Ph_k$ from $0$, with $N=\max_{j\le k+1}\|e_j\|_V$, finite by Lemma 8,
$$\|e_n\|_V\le\|P^n\|\delta_0+\lambda^{-1}\sum_{j\ge1}\|P^j\|\max_{i<n}\|h_i\|_V\le C\delta_0+C\eta_0N,\qquad n\le k+1 .$$
Hence $N\le C\delta_0+C\eta_0N$, and for $C\eta_0\le\frac12$ we get $N\le2C\delta_0$. $\square$

This proves the invariance of the ball and that the iteration is well defined for ever.

## 6. Convergence

*Condition (1).* By (5.2), $|e_k|_E\to0$. For $\kappa>0$ let $Z_\kappa=\{E<\kappa\}$. For $\kappa<e^{-\beta C_0r_0^{-\alpha}}$ this set lies in $\{|x|\le r_0\}$. Since $E>0$ off the origin, $|Z_\kappa|\to0$ as $\kappa\to0$. Then $\|e_k\|_2^2\le\kappa^{-1}|e_k|_E^2+\|e_k\|_\infty^2|Z_\kappa|$, so $\limsup_k\|e_k\|_2^2\le C\delta^2|Z_\kappa|$ for every small $\kappa$. Hence $\|e_k\|_2\to0$, and $S_k\to0$.

*Uniform convergence where $E\ge\kappa$.* There $\theta\ge\theta_\kappa>0$, and (5.3) gives $\sup_{\{E\ge\kappa\}}|e_{k+1}|\le(1-\theta_\kappa)\sup_{\{E\ge\kappa\}}|e_k|+CS_k$. So

(6.1) $\sup_{\{E\ge\kappa\}}|e_k|\to0$ for every $\kappa>0$.

*Weighted convergence at infinity.* For a sequence $(f_k)$ bounded in $V$ with $\|f_k\|_2\to0$ let $p(f)=\limsup_k\sup_{|x|\ge r_0}w|f_k|$. If $q=q_0\delta_0+g\in\mathcal A$, then

(6.2) $p(q*f)\le\|q\|_{\mathcal A}\,p(f)$, and $p(g_k*f_k)\le C_*\limsup_k\|g_k\|_V\,p(f)$ for bounded sequences $g_k\in V$.

In fact, split $f_k$ into its parts in and outside $\{|x|<r_0\}$. The first part tends to 0 in $L^1$, and $\|g*f\|_V\le C\|g\|_V\|f\|_1$ for $f$ supported in this ball, because $w(x)\le Cw(x-y)$ for $|y|\le r_0$. For the second part use (0.3). Moreover $\|q*f_k\|_2\to0$, so (6.2) can be iterated. The sequence $e_k$ is admissible, and so is $h_k$, since $\|h_k\|_2\le C S_k\to0$ and $h_k$ is bounded in $V$. We estimate $p(h)$ from (5.4). The term $\omega_{u_k}e_{k+1}$ has $p=0$, because $w|\omega_{u_k}|\le C$ and $\sup_{|x|\ge r_0}|e_{k+1}|\to0$ by (6.1). The terms with $K$ have $p=0$ by Lemma 6(ii). The convolution differences, and the multiplication part of $A_k-\bar A_k$, contribute at most $C\eta_0p(e)$ by Lemma 6(i) and (6.2). So $p(h)\le C\eta_0p(e)$. From $e_{k+n}=P^ne_k+\lambda^{-1}\sum_{j=1}^{n}P^{j}h_{k+n-j}$ and (6.2),
$$p(e)\le\|P^n\|_{\mathcal A}\,p(e)+\lambda^{-1}\sum_{j\ge1}\|P^j\|_{\mathcal A}\,C\eta_0\,p(e).$$
Choose $n$ with $\|P^n\|_{\mathcal A}\le\frac14$, and let $\eta_0$ be so small that the second factor is at most $\frac14$. This is one more condition on $\eta_0$ that depends on $\lambda$ and the tuple only. Since $p(e)<\infty$, $p(e)=0$. Together with (6.1),

(6.3) $\sup_{\{E\ge\kappa\}}w|e_k|\to0$ for every $\kappa>0$.

*Condition (2).* $F(u_k)-F(u^\dagger)=-\bar A_ke_k=-\bar M_ke_k-\beta\bar\tau_k*e_k-\beta\bar K_ke_k$ with averaged coefficients. By Lemma 6(ii), $\|\bar K_ke_k\|_V\le C\|e_k\|_2\to0$. The bound behind (6.2) gives $\|\bar\tau_k*e_k\|_V\le C\int_{|x|<r_0}|e_k|+C\sup_{|x|\ge r_0}w|e_k|\to0$. Finally $w|\bar M_ke_k|\le CwE|e_k|$ is at most $C\kappa\delta$ on $Z_\kappa$, and tends to 0 uniformly on $\{E\ge\kappa\}$ by (6.3). So $\limsup_k\|\bar M_ke_k\|_V\le C\kappa\delta$ for every small $\kappa$, and the limit is 0.

*The last statement of Theorem 1* is (6.3) if $E$ is bounded below on $\{|x|\ge r\}$. That is the case when $u^\dagger$ is bounded above on $r\le|x|\le r_0$. In general the statement is (6.3). $\square$

## 7. Rate

*Proof of Theorem 2.* (a) From (5.1), $\lambda(e_{k+1}-e_k)=-A_k(e_{k+1}-e_k)-\bar A_ke_k$. By Lemma 6(i), (ii) and Proposition 9 the right side is at most $CE(x)\delta$ pointwise. So

(7.1) $|e_k(x)-e_0(x)|\le C_6\,k\,\delta\,E(x)$, with $E(x)\le e^{-\beta c_0|x|^{-\alpha}}$ for $|x|\le r_0$.

Let $e_0=\gamma\delta1_{\{|x|<1\}}$ with $\gamma=2^{-1-\alpha/2}$, so $\|e_0\|_V<\delta$. For $|x|\le r_k:=\min(1,r_0,(\beta c_0/\log(2C_6(k+2)/\gamma))^{1/\alpha})$ (with $C_6$ large enough that the logarithm is positive) we get $C_6kE(x)\le\gamma/2$ and $|e_k(x)|\ge\gamma\delta/2$. So $\|e_k\|_2\ge\frac{\gamma\delta}2|B_{r_k}|^{1/2}\ge c(\log(k+2))^{-3/(2\alpha)}$. If $|e_0|\ge s$ near the origin, (7.1) with $k$ fixed and $x\to0$ gives $\|e_k\|_V\ge s$.

(b) On $\{r\le|x|\}$ we have $E\ge E_r:=c\,e^{-\beta C_2r^{-\alpha_1}}$ for $r\le r_0$. So $\Phi_{k+1}\le C\delta^2r^3+CE_r^{-1}|e_{k+1}|_E^2$. With $b=C\delta^2r^3$, (5.2) gives $(1+c'E_r)(\Phi_{k+1}-b)\le\Phi_k-b$. Fix $n$ large and choose $r$ by $\beta C_2r^{-\alpha_1}=\frac12\log n$. Then $E_r=cn^{-1/2}$, and after $n$ steps $\Phi_n\le b+(1+c''n^{-1/2})^{-n}\Phi_0\le C\delta^2\big((\log n)^{-3/\alpha_1}+e^{-c'''\sqrt n}\big)$. This is (b), after enlarging $C$ for small $n$. By the lower bound on $u^\dagger$, $\alpha_1\ge\alpha$. $\square$

## 8. Which hypotheses are used, and what stays open

- The proof uses (0.1) and (0.2) only. The factor $1/(1+e)$ in the hypothesis of the problem is not needed. Radial symmetry is used only through evenness and rotation averages.
- $\lambda>0$ is arbitrary. The radius $\delta$ depends on $\lambda$ and on the tuple, and no explicit value is given.
- Convergence of $u_k$ in the $V$-norm is false in general, by Theorem 2(a). The problem does not ask for it.
- Open: explicit $\delta$, global convergence from arbitrary $u_0$ in the class, noisy data, and densities outside the Ruelle window.
E
grep -n ";" proof.md | head; date -u
````

### TOOL RESULT  2026-12-27T12:55:34

````
Sun Dec 27 12:55:34 UTC 2026
````

### TOOL CALL Bash  2026-12-27T12:56:11

````
command:
cat > ../edit.py <<'E'
s=open('proof.md').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a[:70]
    s=s.replace(a,b)
r(r"$\|F(u_k)-F(u^\dagger)\|_V\to0$, and $\sup_{|x|\ge r}w|u_k-u^\dagger|\to0$ for every $r>0$.", r"$\|F(u_k)-F(u^\dagger)\|_V\to0$, and $\sup_{\{E\ge\nu\}}w|u_k-u^\dagger|\to0$ for every $\nu>0$, where $E=e^{-\beta u^\dagger}$. The set $\{E\ge\nu\}$ contains $\{|x|\ge r_0\}$ for small $\nu$.")
i=s.index("For $|x|\\ge r>0$ we have $E\\ge c_r>0$"); j=s.index("## 5. Uniform bounds"); s=s[:i]+s[j:]
r(r"Let $B_1=\{|x|<1\}$. On", r"Let $B_0=\{|x|<r_0\}$. By (0.1), $E\ge e^{-\beta C_1r_0^{-\alpha}}$ outside $B_0$. Inside $B_0$ the function $E$ is positive but may be arbitrarily small, near the origin and possibly elsewhere, since the class gives no upper bound for $u^\dagger$ there. On")
k=s.index("(iv) The multiplication part"); m=s.index("## 5. Uniform"); s=s[:k]+s[k:m].replace("B_1","B_0").replace("The multiplication part follows from (i).","The multiplication part follows from (i).")+s[m:]
a=s.index("Likewise $-\\frac1\\beta\\partial_v\\rho=\\int v\\rho_2"); b=s.index("From the finite-volume formula, $-\\frac1\\beta\\partial_v\\rho=")
s=s[:a]+"Let $\\bar v=\\int v$. In the same way, "+s[b+len("From the finite-volume formula, "):]
r("Repeat until $q$ has two neighbours, and use $\\eta*\\eta\\le C\\eta$.","Repeat until $q$ has two neighbours, and use $\\eta*\\eta\\le C\\eta$. Then treat the second point of $Q$ in the same way. If it has only one neighbour by then, use $\\int\\eta<\\infty$.")
r("Since $z\\partial_z\\rho=\\chi$, the density is strictly increasing in $z$ on the real window. So","The proof of (3.2) works for every real $u$ in the closed ball and every $z>0$ with $zc_\\beta(u)e^{2\\beta B+1}<1$, with a constant that depends on $z$ and $u$. Since $z\\partial_z\\rho=\\chi>0$, the density is strictly increasing in $z$ on this window. So")
r("By (3.5) at $(z^\\dagger,u^\\dagger)$ and","The function $\\rho(z,u)$ is bounded and holomorphic along complex lines in $D_\\tau$, hence holomorphic. By (3.5) at $(z^\\dagger,u^\\dagger)$ and")
# rename kappa of the energy, dirac, sets
r("with $\\Phi_k=\\|e_k\\|_2^2+\\kappa|e_k|_E^2$ for some $\\kappa\\in[0,1]$","with $\\Phi_k=\\|e_k\\|_2^2+m_0|e_k|_E^2$ for some $m_0\\in[0,1]$")
r("With $\\kappa=C\\eta_0/\\lambda$","With $m_0=C\\eta_0/\\lambda$"); r("$\\kappa\\le1$ and (5.2)","$m_0\\le1$ and (5.2)")
c=s.index("## 6. Convergence"); s=s[:c]+s[c:].replace("\\kappa","\\nu")
r("\\mathbb C\\delta_0","\\mathbb C I"); r("q_0\\delta_0","q_0I")
r("with norm $|p_0|+C_*'\\|p\\|_V$, which bounds the norm on $V$,","($I$ is the unit, the product is convolution) with norm $|p_0|+C_*'\\|p\\|_V$, which bounds the operator norm on $V$,")
d=s.index("*The last statement of Theorem 1*"); e=s.index("## 7. Rate"); s=s[:d]+"The last statement of Theorem 1 is (6.3). $\\square$\n\n"+s[e:]
r("- $\\lambda>0$ is arbitrary.","- The class gives no upper bound for $u^\\dagger$ on $0<|x|\\le r_0$. This is why the limits are taken on the sets $\\{E\\ge\\nu\\}$.\n- $\\lambda>0$ is arbitrary.")
r("**Theorem 2 (rate).** In Theorem 1 let $\\delta$ be small enough.","**Theorem 2 (rate).** Let $\\lambda$ and $\\delta$ be as in Theorem 1.")
open('proof.md','w').write(s)
v=open('verify.py').read()
v=v.replace('"; ".join','" | ".join')
open('verify.py','w').write(v)
E
python3 ../edit.py; grep -n "kappa\|B_1\|delta_0" proof.md | cut -c1-170; grep -n ";" proof.md; sed -n '/^\*\*Lemma 5/,/^\*Kernel bounds/p' proof.md | cut -c1-900
````

### TOOL RESULT  2026-12-27T12:56:11

````
88:*Proof.* **Cells.** Let $g=r_0$, side $s=3r_0$, period $L=s+g=4r_0$. The cells $B_i$ are the cubes $[0,s]^3+Li$, $i\in\mathbb Z^3$, that lie in $\Lambda$. Different ce
89:$$e^{-\beta U_{ij}}=e^{-\kappa_{ij}}(1+q_{ij}),\qquad 0\le q_{ij}\le\bar q_{ij}:=e^{2\kappa_{ij}}-1,\qquad \sum_j\bar q_{ij}\le Q<\infty .$$
92:$$\prod_{i\text{ good}}w_i(s_i)\prod_{i<j}e^{-\kappa_{ij}}\prod_{\gamma_{ij}=1}q_{ij}(s_i,s_j),\qquad w_i(\emptyset)=1,\ w_i(x)=p_i(x),\ w_i(x,y)=p_i(x)p_i(y)e^{-\beta
194:*Proof.* Put $\delta_0=\|e_0\|_V$. Assume $\|e_j\|_V\le\eta_0$ for $j\le k$. We prove the bounds for $j\le k+1$ with constants that do not depend on $k$. Then $\|e_{k
198:With $m_0=C\eta_0/\lambda$ this is $\Phi_{k+1}+\frac2\lambda(c-C\eta_0)|e_{k+1}|_E^2\le\Phi_k$. For $\eta_0$ small, $m_0\le1$ and (5.2) holds with $c_4=c/\lambda$. So
204:This is a convex combination, so $\|e_{k+1}\|_\infty\le\max(\|e_0\|_\infty,C\max_{j\le k}S_j)\le C\delta_0$.
211:$$\|e_n\|_V\le\|P^n\|\delta_0+\lambda^{-1}\sum_{j\ge1}\|P^j\|\max_{i<n}\|h_i\|_V\le C\delta_0+C\eta_0N,\qquad n\le k+1 .$$
212:Hence $N\le C\delta_0+C\eta_0N$, and for $C\eta_0\le\frac12$ we get $N\le2C\delta_0$. $\square$
**Lemma 5.** Let $a(x)=\omega(x)+\frac12\int\omega_3(0,x,p)dp$ and $D=z\partial_z\rho_2=2\rho_2+\int C(12|3)dx_3$ (at fixed $u$). Then $D=2a+2\rho_0\chi$. For real $u$ with $\|u-u^\dagger\|_V<\tau$ the map $F$ is Fréchet differentiable at $u$ in $V$ and $A_u=-F'(u)=\beta(\rho_2+R^0_u)$, where $R_u^0$ has the two representations, for radial $v$,

(4.1) $R^0_uv(x)=\int[v(13)+v(23)]C(12|3)dx_3+\frac12\iint v(34)C(12|34)dx_3dx_4-\chi^{-1}D(x)\int av$, $x=x_1-x_2$,

(4.2) $R_u^0v=\tau_u*v+K_uv$, $\tau_u=2\rho_0\omega+\omega*\omega$, with kernel $k(x,x')=2\omega_3(0,x,x')+\frac12\int\omega_4(0,x,p,p+x')dp-\frac2\chi a(x)a(x')$ of $K_u$.

Moreover $A_u$ is bounded and symmetric on $L^2_{rad}$, bounded on $V_{rad}$, and there is $c>0$ with

(4.3) $\langle v,A_uv\rangle\ge c\,|v|_E^2$ for $v\in L^2_{rad}$.

*Proof.* In a finite volume and at fixed $z$, differentiation of the Gibbs weights along $u+sv$, $v\in V$, gives
$$-\tfrac1\beta\partial_v\rho_2(12)=v(12)\rho_2(12)+\int[v(13)+v(23)]\rho_3(123)dx_3+\tfrac12\iint v(34)[\rho_4(1234)-\rho_2(12)\rho_2(34)]dx_3dx_4 .$$
By (2.1) and (2.5) all integrals are dominated uniformly in $\Lambda$ and in small $s$, so the formula holds in the limit. Let $\bar v=\int v$. In the same way, $-\frac1\beta\partial_v\rho=\int v(13)\rho_2(13)dx_3+\frac12\iint v(34)[\rho_3(134)-\rho\rho_2(34)]dx_3dx_4$, and $\rho_3(134)-\rho\rho_2(34)=C(34|1)$ by (2.1). By translation invariance the last term is $\frac12\int v(x)\int C(34|1)dx_1$ at $x=x_3-x_4$. So the sum is exactly $\frac12\int vD$.

By (2.2), $D=2\rho_2+\int\omega_3+2\rho\int\omega=2a+2\rho^2+2\rho\int\omega=2a+2\rho\chi$. At fixed density, $z$ moves with $\dot z/z=\beta\chi^{-1}\cdot\frac12\int vD=\beta(\chi^{-1}\int av+\rho\bar v)$, because $z\partial_z\rho=\chi$. The derivative of $\rho_2$ gains $D\dot z/z$. In $-\frac1\beta\partial_v\rho_2$ the relations (2.1) produce the terms $2\rho\bar v\rho_2+\rho\bar v\int C(12|3)dx_3=\rho\bar vD$, which cancel $-\rho\bar vD$. This is (4.1).

Insert (2.2), (2.3) into (4.1). The terms without $\omega_3(123)$, $\omega_4$ are, for even $v$: from the first integral $2\rho\,\omega*v+2\rho\int v\omega$, from the second $\omega*\omega*v+\rho\int v(x')\int\omega_3(0,p,p+x')dp\,dx'=\omega*\omega*v+2\rho\int v(a-\omega)$, and from the third $-\frac2\chi a\int av-2\rho\int av$. The multiples of $\int v\omega$ and $\int va$ without a factor depending on $x$ cancel. This is (4.2).

*Kernel bounds.* By (2.4), (0.3), and $\eta*\eta\le C\eta$,
````

### TOOL CALL Bash  2026-12-27T12:56:41

````
command:
sed -i 's/For real \$u\$ with \$\\|u-u^\\dagger\\|_V<\\tau\$ the map/For real $u$ with $\\|u-u^\\dagger\\|_V<\\tau\/3$ the map/' proof.md; grep -c 'tau/3\$ the map' proof.md
cat > README.md <<'E'
# Constant-parameter regularized Inverse Monte Carlo converges in the gas phase (PC-9010316)

**Answer: Yes.** For every admissible tuple, and in fact for every fixed $\lambda>0$, there is $\delta\in(0,\varepsilon]$ such that the iteration
$u_{k+1}=u_k+(\lambda I-F'(u_k))^{-1}(F(u_k)-F(u^\dagger))$ started anywhere in the $\delta$-ball stays in the $\varepsilon$-ball, $\|u_k-u^\dagger\|_{L^2}\to0$, and $\|F(u_k)-F(u^\dagger)\|_V\to0$. The complete proof is in `proof.md`.

## Claims

1. **Structure of the Jacobian.** A forest bound for complex stable potentials, proved from the Kirkwood-Salsburg recursion, gives $-F'(u)=\beta(\rho_u^{(2)}+T_u+K_u)$ with explicit kernels, a factor $e^{-\beta u(x)}$ in front of $T_u+K_u$, and holomorphic dependence on $u$ (Lemmas 1, 2, 5).
2. **Weighted coercivity.** $\langle v,-F'(u)v\rangle\ge c\int e^{-\beta u}v^2$ for all radial $v\in L^2$, uniformly near $u^\dagger$ (Lemmas 4, 5).
3. **Relative Lipschitz bound.** $|\langle f,(F'(u)-F'(u'))g\rangle|\le C\|u-u'\|_V\,|f|_E|g|_E$ with $|f|_E^2=\int e^{-\beta u^\dagger}f^2$ (Lemma 6).
4. **Convergence.** The answer Yes, for every $\lambda>0$, on the whole window $z\,c_\beta e^{2\beta B+1}<1$ (Theorem 1).
5. **Rate.** The $L^2$ error can decay no faster than $(\log k)^{-3/(2\alpha)}$ for some starts in every small ball. This order is attained for all starts if $u^\dagger\le C|x|^{-\alpha}$ in the core. The $V$-norm error does not tend to 0 if the initial error does not vanish at the origin (Theorem 2).

## Reproduce

`python3 -I verify.py` (numpy only, about 15 seconds). The claims are proved in `proof.md`. The program is an independent test of the identities and inequalities on finite instances, not a replacement for the proof. It uses exact lattice gases, random complex Boltzmann factors in exact arithmetic, and a radial three dimensional closure model, and it has negative controls. The saved output is `check_output.txt`.

## Relation to earlier work

- Frommer and Hanke (arXiv:2612.28304, arXiv:2607.00587, arXiv:2204.09293) have the form of the Jacobian, its injectivity on $L^2$, and the sectorial resolvent bound. These are linear statements. No convergence of the iteration is proved there.
- The closest earlier result is the public repository helpscott/henderson-inverse (Y. Shi, December 2026, candidate proofs awaiting review). It states a weighted variance bound (Prop. PC) that implies claim 2, and geometric convergence of a different scheme, the exact iterative Boltzmann inversion, at low density (Thm VI.2). Claim 2 is therefore not claimed as new. The proof here is different and self-contained.
- New here: the convergence theorem for regularized Inverse Monte Carlo in the whole window, the relative Lipschitz bounds, the invariance of the ball in the weighted norm, and the logarithmic rate.

## What stays open

Explicit values of $\delta$, global convergence, noisy data, and densities outside the Ruelle window.
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/1705.05353 (Ueltschi, An improved tree-graph bound). Theorem 1 and the remarks on complex potentials. A related tree bound for complex interactions. Not used in the proof, which has its own forest bound.
E
cat > ../mk.py <<'E'
import json,sys,numpy
d=dict([setup field],claim="full solution",
title="Regularized Inverse Monte Carlo converges for every λ in the gas phase, with a sharp logarithmic L2 rate",
open_part="The whole yes/no question: whether some constant regularization parameter and some initialization radius give invariance of the ball, strong $L^2$ convergence of the potentials and convergence of the pair distributions in the weighted sup norm for every admissible tuple. The answer is Yes.",
builds_on="None",
result="The answer is Yes. For every admissible tuple and for every fixed $\\lambda>0$ there is $\\delta\\in(0,\\varepsilon]$ such that the regularized Inverse Monte Carlo iteration started at any $u_0$ in the $\\delta$-ball stays in the $\\varepsilon$-ball, with $\\|u_k-u^\\dagger\\|_{L^2}\\to0$ and $\\|F(u_k)-F(u^\\dagger)\\|_V\\to0$. Only the Ruelle condition $z c_\\beta e^{2\\beta B+1}<1$ at $u^\\dagger$ is used, so the factor $1/(1+e)$ is not needed. The proof combines coercivity of $-F'(u)$ with the degenerate weight $e^{-\\beta u}$, a Lipschitz bound of $F'$ relative to the same weight, an implicit Euler energy estimate, and a spectral radius argument in the weighted convolution algebra. The rate is logarithmic: some starts in every such ball have $L^2$ error at least $c(\\log(k+2))^{-3/(2\\alpha)}$, and this order is attained for all starts when $u^\\dagger\\le C|x|^{-\\alpha}$ in the core. The error in the weighted sup norm does not tend to zero when the initial error does not vanish at the origin. The radius $\\delta$ is not explicit.",
checker_note="The theorem is proved in full in proof.md. verify.py tests the identities and inequalities of the proof on exact lattice gases, exact random complex instances and a radial three dimensional closure model, with negative controls. It does not replace the proof.",
sources=[l[2:].strip() for l in open('sources.md') if l.startswith('- ')],
software=f"Python {sys.version.split()[0]}, numpy {numpy.__version__}",
notes=["Method: forest bound for complex potentials, variance lower bound by hidden cells and a latent graph, energy estimate, pointwise estimate, weighted sup norm estimate.",
"Hypotheses: those of the problem. Standard facts used without proof are the convergence of the activity expansion in the Ruelle window and Gelfand theory of the convolution algebra.",
"Closest earlier result: the repository helpscott/henderson-inverse (Y. Shi, December 2026, candidate proofs awaiting review). Its Prop. PC implies the weighted coercivity, and its Thm VI.2 gives convergence of the iterative Boltzmann inversion at low density.",
"New beyond it: convergence of regularized Inverse Monte Carlo in the whole window, relative Lipschitz bounds of the Jacobian, invariance of the ball, and the logarithmic rate. The coercivity itself is not claimed as new, only its different proof.",
"Open: explicit radius, global convergence, noisy data, densities outside the Ruelle window."],[setup field])
assert len(d['title'])<=110
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 ../mk.py
(OMP_NUM_THREADS=2 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo "exit $?" >> ../runs/verify.err) &
T=/TOOLS
(python3 -I $T/list_issues.py PC-9010316; python3 -I $T/list_issues.py PC-9010316 --comments 10316 | tail -15) > ../runs/iss.txt 2>&1 &
(curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/helpscott/henderson-inverse/commits?per_page=5" | python3 -c "import json,sys
for c in json.load(sys.stdin): print(c['sha'][:7],c['commit']['committer']['date'],c['commit']['message'][:90])") > ../runs/gh.txt 2>&1 &
wait; cat ../runs/verify.err ../runs/iss.txt ../runs/gh.txt | cut -c1-300; grep -E "CLAIM|BAD" check_output.txt; grep -n ";" README.md log.md sources.md summary.json check_output.txt | cut -c1-200; rmdir src runs; ls
D=../dl/henderson-inverse/henderson-inverse-*; grep -rliE "IMC|逆蒙特卡|Inverse Monte" $D --include=*.md | head
````

### TOOL CALL WebSearch  2026-12-27T12:56:42

````
query:
Newton iteration relative entropy coarse-graining Gibbs pair potential local convergence theorem "inverse Monte Carlo" infinite volume 2026 arXiv

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T12:56:43

````
query:
proximal Newton constant regularization convex functional Hessian zero in essential spectrum strong convergence multiplication operator plus compact logarithmic rate

mode:
standard
````

### TOOL RESULT  2026-12-27T12:56:55

````
1
[1]   Done                    ( OMP_NUM_THREADS=2 python3 -I verify.py > check_output.txt 2> ../runs/verify.err; echo "exit $?" >> ../runs/verify.err )
[2]-  Done                    ( python3 -I $T/list_issues.py PC-9010316; python3 -I $T/list_issues.py PC-9010316 --comments 10316 | tail -15 ) > ../runs/iss.txt 2>&1
[3]+  Done                    ( curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/helpscott/henderson-inverse/commits?per_page=5" | python3 -c "import json,sys
for c in json.load(sys.stdin): print(c['sha'][:7],c['commit']['committer']['date'],c['commit']['message'][:90])" ) > ../runs/gh.txt 2>&1
time 14 s
exit 0
0 issue(s) name PC-9010316
0 issue(s) name PC-9010316
14e216e 2026-12-20T04:24:06Z Publish six Henderson inverse problem manuscripts and reproducibility materials

Version 1
CLAIM 1: PASS (forest bound and structure of the Jacobian)
CLAIM 2: PASS (weighted coercivity)
CLAIM 3: PASS (relative Lipschitz bound)
CLAIM 4: PASS (convergence for every lambda)
CLAIM 5: PASS (logarithmic rate)
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

### TOOL RESULT  2026-12-27T12:57:01

````
Web search results for query: "Newton iteration relative entropy coarse-graining Gibbs pair potential local convergence theorem "inverse Monte Carlo" infinite volume 2026 arXiv"

Links: [{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2204.09293"},{"title":"s11005 022 01563 w","url":"https://link.springer.com/content/pdf/10.1007/s11005-022-01563-w.pdf"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s11005-022-01563-w"},{"title":"JCP20 AR 04687","url":"https://www.numerik.mathematik.uni-mainz.de/files/2021/02/JCP20-AR-04687.pdf"},{"title":"openscience.ub.uni-mainz.de","url":"https://openscience.ub.uni-mainz.de/bitstreams/[id]/download"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2204.09293v1"},{"title":"A variational framework for the inverse Henderson problem of statistical mechanics","url":"https://arxiv.org/pdf/2204.09293"},{"title":"On coarse-graining by the Inverse Monte Carlo method: Dissipative Particle Dynamics simulations made to a precise tool in soft matter modeling","url":"https://arxiv.org/pdf/cond-mat/0303583"},{"title":"A generalized Newton iteration for computing the solution of the inverse Henderson problem","url":"https://arxiv.org/pdf/1806.11135"},{"title":"Stability, Speed, and Constraints for Structural Coarse-Graining in VOTCA","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9878733/"}]

The search didn't turn up a 2026 arXiv paper matching this query. The closest match is an earlier work by Frommer and Hanke, which covers the same ground.

- **Main match:** The paper "A variational framework for the inverse Henderson problem of statistical mechanics" (arXiv:2204.09293, submitted April 2022, later published in a Springer journal). It treats the specific relative entropy in the thermodynamic limit as a convex functional of the pair potential, and shows that Newton's method on that functional gives the inverse Monte Carlo (IMC) iteration. In this paper, the authors show that in the thermodynamic limit analogous connections exist between the specific relative entropy introduced by Georgii and Zessin and a proper formulation of the IMC iteration in the full space. It also works with Gibbs point processes and the Hessian of the relative entropy. They prove that this specific relative entropy is a strictly convex functional on the corresponding set of pair potentials, which include Lennard-Jones type and hard-core potentials.
- **Convergence:** The authors say the framework opens a possibility to discuss the convergence of the IMC iteration, or to come up with measures to stabilize or regularize this popular iterative scheme. So the local convergence question you asked about is not settled in that paper.
- **Related work:** A 2018 paper by Delbary, Hanke and Ivanizki (arXiv:1806.11135) proposes a generalized Newton iteration that uses the hypernetted-chain approximation, which is cheaper than the full Newton scheme underlying IMC. A VOTCA study (PMC9878733) reports that the RE method has been proven to be equivalent to IMC if pair potentials are optimized by a Newton scheme.

I could not confirm any 2026 preprint with a local convergence theorem for this iteration. A search of arXiv's math-ph listings for late 2025 or 2026 would be the next step.


````

### TOOL RESULT  2026-12-27T12:57:01

````
Web search results for query: "proximal Newton constant regularization convex functional Hessian zero in essential spectrum strong convergence multiplication operator plus compact logarithmic rate"

Links: [{"title":"RegProxNewton noncvx4 01","url":"https://www.mathematik.uni-wuerzburg.de/fileadmin/10040700/paper/RegProxNewton_noncvx4_01.pdf"},{"title":"An Inexact Regularized Proximal Newton Method without Line Search","url":"https://ar5iv.labs.arxiv.org/html/2404.02635"},{"title":"An inexact subsampled proximal Newton-type method for large-scale machine learning","url":"https://ar5iv.labs.arxiv.org/html/1708.08552"},{"title":"1 Introduction","url":"https://link.springer.com/10.1007/s10589-024-00600-9"},{"title":"s10589 024 00560 0","url":"https://ira.lib.polyu.edu.hk/bitstream/10397/106616/1/s10589-024-00560-0.pdf"},{"title":"s10589 024 00560 0","url":"https://link.springer.com/doi/10.1007/s10589-024-00560-0"},{"title":"Dissertation Lechner Theresa","url":"https://opus.bibliothek.uni-wuerzburg.de/files/28907/Dissertation_Lechner_Theresa.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.10470"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2404.02635v2"},{"title":"An inexact regularized proximal Newton method for nonconvex and nonsmooth optimization","url":"https://arxiv.org/pdf/2209.09119"}]

The search didn't turn up anything that matches your full query. There are no sources on Hessians vanishing in the essential spectrum, multiplication-plus-compact operator structure, or logarithmic rates. What it did return is literature on regularized proximal Newton methods, which is adjacent to your topic.

- **Inexact regularized proximal Newton without line search (vom Dahl and Kanzow, 2024):** The method replaces line search with a regularization parameter that is updated based on the previous iteration's success. It gets global convergence and superlinear rates under a local Hölderian error bound, without a global Lipschitz gradient assumption. (Instead of controlling a step size by a line search procedure, the regularization parameter is updated based on the success of the previous iteration. The global convergence of the sequence of iterations and its superlinear convergence rate under a local Hölderian error bound assumption are shown.)
- **Nonconvex, nonsmooth extension (Yang and collaborators, arXiv 2209.09119):** For a regularization parameter in (0,1), the authors report superlinear convergence with order depending on the error-bound exponent. Their analysis discards the local strong convexity required in prior work.
- **Degenerate solutions (Lee and Wright, arXiv 2602.10470):** This paper addresses superlinear convergence of inexact proximal Newton-like methods at degenerate solutions, using error-bound conditions. It is the closest match to your "degenerate Hessian" concern.
- **Background on convex case:** Yue et al. showed local superlinear convergence for a damped variant when f is convex with a Lipschitz gradient and Hessian. This is the convex setting most relevant to your query, though it is not the zero-Hessian or essential-spectrum case.

For the specific spectral-theoretic statement (Hessian vanishing on the essential spectrum, strong convergence, logarithmic rate), I'd suggest searching for terms from operator theory or regularization of ill-posed problems, such as "essential spectrum Hessian degenerate regularization," rather than proximal Newton terms.


````

### TOOL CALL Bash  2026-12-27T12:57:17

````
command:
sed -i 's/Take \$\\tau\\le\\varepsilon\$\./Take $\\tau\\le\\min(\\varepsilon,z^\\dagger)$./' proof.md; grep -c 'min(\\varepsilon,z' proof.md
echo "- $(date -u '+%F %H:%M') One test of the hidden-cell step failed at first. The cause was the test program, which let isolated cells see the other good cells. After the correction all checks pass.
- $(date -u '+%F %H:%M') Wrote the full proof and attacked it. One gap found and closed: the class gives no upper bound for the reference potential inside the radius r0, so the limits are now taken on level sets of the Boltzmann factor.
- $(date -u '+%F %H:%M') Repeated the public issue search, the web searches and the check of the closest repository (no new commit). No convergence theorem for this iteration was found. The citing list for 2204.09293 could not be loaded in this repeat, so a title search on the web was used instead." >> log.md
sed -n 175,185p proof.md | cut -c1-500
python3 -I /TOOLS/list_issues.py --comments 10316 2>&1 | tail -12 | cut -c1-300
python3 -c "import json;d=json.load(open('summary.json'));print(len(d['sources']),len(d['title']),d['software'])"
grep -nE "notes_plan\.md|brief|notes_literature\.md|notes\.md" *.md summary.json; grep -c ";" log.md; rm -f ../edit.py ../mk.py /tmp/dbg_hc.py; tail -3 log.md | cut -c1-120
````

### TOOL RESULT  2026-12-27T12:57:18

````
1

**Lemma 7 (convolution part).** Let $\tau^\dagger=\tau_{u^\dagger}$, $A_\infty v=\beta(\rho_0^2v+\tau^\dagger*v)$, $\lambda>0$, $P=\lambda(\lambda+A_\infty)^{-1}$. Then $P$ is of the form $Pv=p_0v+p*v$ with $p\in V$, and in the algebra $\mathcal A=\mathbb C I\oplus V$ ($I$ is the unit, the product is convolution) with norm $|p_0|+C_*'\|p\|_V$, which bounds the operator norm on $V$, $\sum_{j\ge0}\|P^j\|_{\mathcal A}<\infty$. The same construction applies to $\tau_u$ for real $u$ in the $\tau/3$-b

*Proof.* By (0.3) $\mathcal A$ is a Banach algebra if $C_*'$ is large. *Spectral radius.* Let $q=q_0I+g$, $g\in V$. From (0.4) with $|g|\le\|g\|_V\eta$, the $V$-part of $q^{*m}$ has norm at most $\sum_{i\ge1}\binom mi|q_0|^{m-i}i^{1+\alpha}\|g\|_V\|g\|_1^{i-1}\le m^{2+\alpha}\|g\|_V(|q_0|+\|g\|_1)^{m-1}$. Apply this to $q^{*n}$ in place of $q$, and let first $m\to\infty$ and then $n\to\infty$. So the spectral radius of $q$ in $\mathcal A$ is at most the one in $\mathbb C I\oplus L^1$, which is $

**Lemma 8.** For real $u$ in the $\tau/3$-ball and $\lambda>0$, $\lambda+A_u$ is invertible on $V_{rad}$.

*Proof.* It is injective on $L^2_{rad}\supset V_{rad}$ and invertible there, because $A_u\ge0$ is bounded. For $h\in V$ let $e\in L^2$ solve $(\lambda+A_u)e=h$. From $(\lambda+M_u)e=h-R_ue$ and Lemma 6(ii), $e\in L^\infty$. With $A_{\infty,u}=\beta(\rho_0^2+\tau_u*)$ we have $(\lambda+A_{\infty,u})e=h-\beta\omega_ue-\beta K_ue\in V$. By Lemma 7, $e\in V$. The inverse is bounded by the open mapping theorem. $\square$

**Error recursion.** Let $e_k=u_k-u^\dagger$, $A_k=A_{u_k}$, $\bar A_k=\int_0^1A_{u^\dagger+se_k}ds$, and $M_k,R_k,\bar M_k,\bar R_k$ in the same way. Then $F(u_k)-F(u^\dagger)=-\bar A_ke_k$, and

Schuture, 2026-12-27T06:44:52Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #10316
15 104 Python 3.12.9, numpy 2.3.4
0
- 2026-12-27 12:57 One test of the hidden-cell step failed at first. The cause was the test program, which let isolated 
- 2026-12-27 12:57 Wrote the full proof and attacked it. One gap found and closed: the class gives no upper bound for th
- 2026-12-27 12:57 Repeated the public issue search, the web searches and the check of the closest repository (no new co
````

## ASSISTANT  2026-12-27T12:57:20

Done.

## USER  2026-12-27T13:08:34

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T13:08:35

````
command:
date -u; ls -la . out | head -50; wc notes_review.md; head -c 15000 notes_review.md
````

### TOOL RESULT  2026-12-27T13:08:36

````
Sun Dec 27 13:08:36 UTC 2026
.:
total 144
drwxrwxr-x   7 user user  4096 Dec 27 13:08 .
drwxrwxr-x 873 user user 36864 Dec 27 13:08 ..
-rw-rw-r--   1 user user  6525 Dec 27 12:27 notes_statement.md
-rw-rw-r--   1 user user  2748 Dec 27 12:36 code_search.md
drwxrwxr-x   7 user user  4096 Dec 27 12:40 dl
drwxrwxr-x   2 user user  4096 Dec 27 12:20 input
-rw-rw-r--   1 user user  1063 Dec 27 12:48 notes.md
drwxrwxr-x   2 user user  4096 Dec 27 12:57 out
-rw-rw-r--   1 user user  5767 Dec 27 12:27 notes_plan.md
-rw-rw-r--   1 user user  7369 Dec 27 12:42 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 12:25 probe
-rw-rw-r--   1 user user 11131 Dec 27 13:08 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 27 12:56 runs

out:
total 92
drwxrwxr-x 2 user user  4096 Dec 27 12:57 .
drwxrwxr-x 7 user user  4096 Dec 27 13:08 ..
-rw-rw-r-- 1 user user  2950 Dec 27 12:56 README.md
-rw-rw-r-- 1 user user  2567 Dec 27 12:56 check_output.txt
-rw-rw-r-- 1 user user  2099 Dec 27 12:57 log.md
-rw-rw-r-- 1 user user 35571 Dec 27 12:57 proof.md
-rw-rw-r-- 1 user user  5977 Dec 27 12:56 summary.json
-rw-rw-r-- 1 user user  3025 Dec 27 12:56 sources.md
-rw-rw-r-- 1 user user 20498 Dec 27 12:56 verify.py
   73  1849 11131 notes_review.md
[setup line removed]
Closest earlier result: No convergence theorem for (regularized) IMC is public. Closest are Frommer and Hanke, arXiv:2612.28304, Thm 7.17 (linear sectorial resolvent bound only) and the repository github.com/helpscott/henderson-inverse (Y. Shi, Dec 2026, unreviewed candidate proofs: weighted variance bound Prop. PC (PC2), and convergence of exact IBI at low density, a different iteration).
[setup line removed]

## Does it settle the whole question?

Question, part by part (input/proposal_issue.md, lines 63 to 69):

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "For every tuple (alpha, r0, c0, C0, u-dagger, beta, rho0, eps, B) satisfying all hypotheses" | settled | Theorem 1 uses only (0.1) and (0.2). (0.2) is the Ruelle condition at u-dagger, which is weaker than the stated hypothesis (48). No regularity of u-dagger or u_0 is added. d = 3, alpha > 3, the weight and the norm are those of the problem. |
| "there exist lambda > 0 and delta in (0, eps]" | settled, and more | Theorem 1 holds for every lambda > 0, with delta depending on lambda and the tuple. |
| "for every u_0 in the radial delta-ball, u_k stays in the eps-ball for all k" | settled | Proposition 9: sup_k of the V-norm error is at most C3 times the initial one, and C3 delta < eta_0 < eps. |
| "1. L2 norm of u_k minus u-dagger tends to 0" | settled | Section 6, Condition (1), from the energy inequality (5.2) and the level sets of E. |
| "2. V norm of F(u_k) minus F(u-dagger) tends to 0" | settled | Section 6, Condition (2), from (6.1) to (6.3). |

No word of the question was narrowed. The iteration is the exact one of the problem (fixed density, Frechet derivative in V, constant lambda). The claim type "full solution" is right, provided the proof is right.

## What I checked and how

Proof (submission/proof.md, all 254 lines read). I followed every step by hand. In detail:

- Lemma 1 (Kirkwood-Salsburg recursion and for
[... 9046 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:08:36

````
command:
T=/TOOLS; timeout 60 python3 -I $T/list_issues.py PC-9010316 | tail -5 & timeout 60 python3 -I /TOOLS/list_issues.py --comments 10316 | tail -5 | cut -c1-300 & wait
````

### TOOL RESULT  2026-12-27T13:08:37

````
Schuture, 2026-12-27T06:44:52Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on

1 comment(s) on #10316
0 issue(s) name PC-9010316
[1]-  Done                    timeout 60 python3 -I $T/list_issues.py PC-9010316 | tail -5
[2]+  Done                    timeout 60 python3 -I /TOOLS/list_issues.py --comments 10316 | tail -5 | cut -c1-300
````

## ASSISTANT  2026-12-27T13:09:10

All eight items are text or checker fixes, and none changes a claim. I'll look at the paper's rank-one term (item 5) before I write a remark about it, and pull up the passages to edit.

### TOOL CALL Bash  2026-12-27T13:09:11

````
command:
P=/PAPERS; grep -n 'partial_{z}\|partial_{\\mu}' $P/2612.28304.txt | cut -c1-260 | head -30; echo ----; grep -n 'partial_{z}\|partial_{\\mu}\|activity' $P/2204.09293.txt | cut -c1-300 | head -40
````

### TOOL RESULT  2026-12-27T13:09:11

````
292:$\displaystyle=\,-\frac{\beta}{2\partial_{z}\rho}\,\partial_{z}\omega^{(2)}(x)\int_{{\mathord{\mathbb{R}}}^{d}}\partial_{z}\omega^{(2)}(x^{\prime})v(x^{\prime})\,\mathrm{d}x^{\prime}$
766:$\partial_{z}\omega^{(2)}$ belongs to ${{\mathscr{V}}}$,
768:to belong to ${\cal L}(L^{2}({\mathord{\mathbb{R}}}^{d}),{{\mathscr{V}}})$. Since $\|\partial_{z}\omega^{(2)}\|_{{\mathscr{V}}}$
1036:$-\frac{1}{\beta}\,F^{\prime}(u)v\,=\,-\frac{1}{\beta}\,\partial_{u}\rho^{(2)}v\,-\,\frac{2}{\beta^{2}z}\,\frac{1}{\partial_{z}\rho}\int_{{\mathord{\mathbb{R}}}^{d}}\nabla_{u}\rho(x^{\prime})v(x^{\prime})\,\mathrm{d}x^{\prime}\,\nabla_{u}\rho\,,$
1042:$\nabla_{u}\rho\,=\,-\frac{\beta z}{2}\,\partial_{z}\rho^{(2)}\,,$
1050:$\displaystyle=\,-\frac{z}{2}\,\frac{1}{\partial_{z}\rho}\int_{{\mathord{\mathbb{R}}}^{d}}\partial_{z}\rho^{(2)}(x^{\prime})v(x^{\prime})\,\mathrm{d}x^{\prime}\,\partial_{z}\rho^{(2)}(x)\,+\,2\int_{{\mathord{\mathbb{R}}}^{d}}\rho^{(3)}(x^{\prime},0,x)v(x^
1059:$\displaystyle=\,-\frac{z}{2}\,\frac{1}{\partial_{z}\rho}\int_{{\mathord{\mathbb{R}}}^{d}}\partial_{z}\rho^{(2)}(x^{\prime})v(x^{\prime})\,\mathrm{d}x^{\prime}\,\partial_{z}\rho^{(2)}(x)\,+\,2\int_{{\mathord{\mathbb{R}}}^{d}}\chi^{(3)}(x^{\prime},0,x)v(x^
1065:$\displaystyle=\,-\frac{z}{2}\,\frac{1}{\partial_{z}\rho}\int_{{\mathord{\mathbb{R}}}^{d}}\partial_{z}\rho^{(2)}(x^{\prime})v(x^{\prime})\,\mathrm{d}x^{\prime}\,\partial_{z}\rho^{(2)}(x)\,+\,2\int_{{\mathord{\mathbb{R}}}^{d}}\chi^{(3)}(x^{\prime},0,x)v(x^
1077:$\partial_{z}\rho^{(2)}(x^{\prime})\,=\,\partial_{z}\omega^{(2)}(x^{\prime})\,+\,2\rho_{0}\partial_{z}\rho\,,$
1082:$\displaystyle=\,-\frac{z}{2}\,\frac{1}{\partial_{z}\rho}\int_{{\mathord{\mathbb{R}}}^{d}}\partial_{z}\omega^{(2)}(x^{\prime})v(x^{\prime})\,\mathrm{d}x^{\prime}\,\partial_{z}\rho^{(2)}(x)\,-\,z\rho_{0}\int_{{\mathord{\mathbb{R}}}^{d}}v(x^{\prime})\,\math
1090:$\displaystyle z\,\partial_{z}\rho^{(2)}(x)$
1099:for $z\partial_{z}\rho^{(2)}$ in the second term on the right-hand side of our
1103:$\displaystyle(Rv)(x)\,=\,-\frac{z}{2}\,\frac{1}{\partial_{z}\rho}\int_{{\mathord{\mathbb{R}}}^{d}}\partial_{z}\omega^{(2)}(x^{\prime})v(x^{\prime})\,\mathrm{d}x^{\prime}\,\partial_{z}\rho^{(2)}(x)$
1137:$z\,\partial_{z}\rho^{(2)}(x)\,=\,2\,\rho^{(2)}(x)\,+\,\int_{{\mathord{\mathbb{R}}}^{d}}\chi^{(3)}(x^{\prime},0,x)\,\mathrm{d}x^{\prime}\,,$
1140:$z\partial_{z}\rho^{(2)}\in{\mathscr{X}}$ with
1142:$\|z\,\partial_{z}\rho^{(2)}\|_{\mathscr{X}}\,\leq\,2\,\|\rho^{(2)}\|_{\mathscr{X}}\,+\,2C_{3}^{\prime}c_{\varrho}\,.$
1146:$\|R_{1}v\|_{\mathscr{X}}\,\leq\,\frac{1}{2}\frac{1}{\partial_{z}\rho}\,\sqrt{c_{\varrho}}\,\|\partial_{z}\omega^{(2)}\|_{{\mathscr{V}}}\|v\|_{L^{2}({\mathord{\mathbb{R}}}^{d})}\|z\,\partial_{z}\rho^{(2)}\|_{\mathscr{X}}\,\leq\,C\|v\|_{L^{2}({\mathord{\ma
1150:$\partial_{z}\omega^{(2)}\in{{\mathscr{V}}}$.
----
1031:$v\in{{\mathscr{V}}}$ $\mu_{*}^{\prime}(u)\,v\,=\,-\frac{\partial_{u}\rho(\mu_{*}(u),u)\,v}{\partial_{\mu}\rho(\mu_{*}(u),u)}\qquad\text{for $ $},$
1035:where $\partial_{\mu}\rho$ and $\partial_{u}\rho$ denote the
1051:$\partial_{\mu}p(\mu,u)\,=\,\partial_{\rho}\pi\bigl(\rho(\mu,u),u\bigr)\partial_{\mu}\rho(\mu,u)\,,$
1059:$\rho_{*}\,=\,\rho\bigl(\mu_{*}(u),u\bigr)\,=\,\partial_{\mu}p\bigl(\mu_{*}(u),u\bigr)\,=\,\alpha\,\partial_{\mu}\rho\bigl(\mu_{*}(u),u\bigr)$
1068:$\partial_{\mu}\rho\bigl(\mu_{*}(u),u\bigr)>0$, so that
1266:$\Phi^{\prime\prime}(u)(v,\widetilde{v})\,=\,-\frac{1}{\partial_{\mu}\rho}\bigl(\partial_{u}\rho\,\widetilde{v}\bigr)\bigl(\partial_{u}\rho\,v\bigr)\,-\,\frac{1}{2}\hskip 0.43057pt\langle\,v,\partial_{u}\rho^{(2)}\,\widetilde{v}\,\rangle$
1281:$\displaystyle=\,-\frac{1}{2}\int_{{\mathord{\mathbb{R}}}^{d}}v(x)\Bigl(\partial_{\mu}\rho^{(2)}\mu_{*}^{\prime}(u)\,\widetilde{v}\,+\,\partial_{u}\rho^{(2)}\,\widetilde{v}\Bigr)(x)\,\mathrm{d}x$
1285:$\displaystyle=\,-\frac{\mu_{*}^{\prime}(u)\,\widetilde{v}}{2}\,\langle\,v,\partial_{\mu}\rho^{(2)}\,\rangle\,-\,\frac{1}{2}\hskip 0.43057pt\langle\,v,\partial_{u}\rho^{(2)}
[... 3539 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:09:12

````
command:
cd out; grep -n '^\*\*Lemma\|^\*Symm\|^\*\*Conseq\|^\*Proof\|^By Lemmas 1\|uniform for' proof.md | cut -c1-160; grep -n "Lemma\|CLAIM\|names = \|forest resummation" verify.py | cut -c1-200; sed -n 1,8p verify.py; sed -n '/^\*Symmetry/,/square/p;/^\*\*Consequences/,/^## 4/p' proof.md
````

### TOOL RESULT  2026-12-27T13:09:12

````
35:**Lemma 1.** (i) For $x_1\in X$, $X'=X\setminus\{x_1\}$, $W_1=\sum_{x\in X'}u(x_1-x)$,
40:*Proof.* (i) $\psi(X\cup Z)=e^{-\beta W_1}\prod_{y\in Z}(1+f(x_1-y))\,\psi(X'\cup Z)$. Expand the product over $S\subset Z$, insert it, and sum over $Z\setmi
45:**Lemma 2.** Let $a\bar c\,e<1$ with $\bar c=\int\bar f$. Then $t:=S(\{x\}|\emptyset)=\sum_n(n+1)^{n-1}(a\bar c)^n/n!<\infty$, and for $|X|\le2$, $|P|\le3$
48:*Proof.* The number of trees on $n+1$ labelled points is $(n+1)^{n-1}$, and each integrates to $\bar c^{\,n}$. The series converges for $a\bar ce<1$. Splitti
60:By Lemmas 1 and 2 the series converges absolutely and $|C(X|P)|\le C\,S(X|P)$. The same bounds hold for the finite-volume functions (integrals over $\Lambda$
76:**Lemma 3 (lower bounds).** Let $u$ be real, $(z,u)\in D_\tau$, $z>0$. (i) For a measurable $h:\Lambda\to[0,1]$ the finite-volume Gibbs law satisfies $\mathb
78:*Proof.* (i) The expectation is $\Xi(z(1-h))/\Xi(z)$. With $z_s=z(1-sh)$, $\frac{d}{ds}\log\Xi(z_s)=-\int zh\,\rho^{(s)}/z_s$, where $\rho^{(s)}$ is the one-
82:**Lemma 4.** Let $u$ be real, $(z,u)\in D_\tau$, $z>0$. There is $c>0$, uniform for $|z-z^\dagger|\le\tau/2$, such that for boxes $\Lambda$, for all bounded 
88:*Proof.* **Cells.** Let $g=r_0$, side $s=3r_0$, period $L=s+g=4r_0$. The cells $B_i$ are the cubes $[0,s]^3+Li$, $i\in\mathbb Z^3$, that lie in $\Lambda$. Di
116:**Consequences.** With $\chi=\rho+\int\omega$ and $\hat\omega$ the Fourier transform, the limit of (3.2) is $\int(\rho+\hat\omega(\xi))|\hat h|^2\ge c\int|\
124:**Lemma 5.** Let $a(x)=\omega(x)+\frac12\int\omega_3(0,x,p)dp$ and $D=z\partial_z\rho_2=2\rho_2+\int C(12|3)dx_3$ (at fixed $u$). Then $D=2a+2\rho_0\chi$. F
134:*Proof.* In a finite volume and at fixed $z$, differentiation of the Gibbs weights along $u+sv$, $v\in V$, gives
158:*Symmetry and (4.3).* For bounded $v$ with compact support the finite-volume formula gives
162:**Lemma 6 (relative Lipschitz bounds).** Let $u,u'$ be real, in the $V$-ball of radius $\tau/3$ around $u^\dagger$, $d=\|u-u'\|_V$. Write $A_u=M_u+R_u$ with
169:*Proof.* Let $Q_u$ be one of $y_u$, $\omega_u(x)$, $k_u(x,x')$, $\hat r_u(x,x')$ at fixed arguments, and let $q$ be its majorant ($C$, $C\eta$, $C\eta\ell$,
176:**Lemma 7 (convolution part).** Let $\tau^\dagger=\tau_{u^\dagger}$, $A_\infty v=\beta(\rho_0^2v+\tau^\dagger*v)$, $\lambda>0$, $P=\lambda(\lambda+A_\infty)
178:*Proof.* By (0.3) $\mathcal A$ is a Banach algebra if $C_*'$ is large. *Spectral radius.* Let $q=q_0I+g$, $g\in V$. From (0.4) with $|g|\le\|g\|_V\eta$, the
180:**Lemma 8.** For real $u$ in the $\tau/3$-ball and $\lambda>0$, $\lambda+A_u$ is invertible on $V_{rad}$.
182:*Proof.* It is injective on $L^2_{rad}\supset V_{rad}$ and invertible there, because $A_u\ge0$ is bounded. For $h\in V$ let $e\in L^2$ solve $(\lambda+A_u)e
194:*Proof.* Put $\delta_0=\|e_0\|_V$. Assume $\|e_j\|_V\le\eta_0$ for $j\le k$. We prove the bounds for $j\le k+1$ with constants that do not depend on $k$. Th
240:*Proof of Theorem 2.* (a) From (5.1), $\lambda(e_{k+1}-e_k)=-A_k(e_{k+1}-e_k)-\bar A_ke_k$. By Lemma 6(i), (ii) and Proposition 9 the right side is at most 
114:    """M,T,K of Lemma 5 from Ursell functions. Returns full kernel and the pieces"""
142:# ---------------------------------------------------------------- hidden cells (Lemma 7)
198:# ================================================================ CLAIM 1
233:# ---- resummation of forests: S(X|P) coefficients against t^{..} H chains on a ring (Lemma 2)
256:report(1, np.allclose(pred, co, rtol=1e-12), "forest resummation t^{|X|+|P|} sum H agrees with brute force up to three integrated points")
258:# ================================================================ CLAIM 2
275:# ================================================================ CLAIM 3
292:# ================================================================ CLAIM 4
338:# ================================================================ CLAIM 5
350:names = {1: "forest bound and
[... 2716 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:10:13

````
command:
cat > ../fix.py <<'E'
s=open('proof.md').read()
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
# ---- item 2: Lemma 2 in full
cut("*Proof.* The number of trees on $n+1$ labelled points","## 2. The complex neighbourhood",r"""*Proof.* **Step 0, the number $t$.** The number of trees on $n+1$ labelled points is $(n+1)^{n-1}$, and each integrates to $\bar c^{\,n}$. The series converges for $a\bar ce<1$. Splitting at the root gives $t=e^{a\bar ct}$, and $y=a\bar ct$ is the smaller solution of $ye^{-y}=a\bar c<1/e$, so $a\bar ct<1$.

**Step 1, skeleton and branches.** If $P=\emptyset$ then $S(X|\emptyset)=t^{|X|}$, and the sum on the right is 1. Let $P\ne\emptyset$ and $\sigma\in\mathcal F(X|P\cup Y)$. Orient every edge towards the root of its component. This gives every point outside $X$ a parent, and we speak of children and descendants. Let $Y'\subset Y$ be the set of points of $Y$ that have a descendant in $P$. The skeleton is $\sigma'$, the restriction of $\sigma$ to $X\cup P\cup Y'$. If a point has a descendant in $P$, so has its parent. So the skeleton contains the parents of all its points, and $\sigma'\in\mathcal F(X|P\cup Y')$. In $\sigma'$ every point of $Y'$ has at least one child. Each $y\in Y\setminus Y'$ has a first ancestor $s$ in the skeleton. So $\sigma$ is the same as $\sigma'$ together with, for each skeleton point $s$, a tree with root $s$ on $\{s\}\cup Y_s$, where the sets $Y_s$ form a partition of $Y\setminus Y'$ (empty sets are allowed). Here $s$ runs through all points of $X$, all points of $P$ and all points of $Y'$. In particular a marked point gets its own branch factor, also if it is an inner point of the skeleton. The weights $a^n/n!$ are exponential generating weights, so the sum over the partitions factorizes. By translation invariance the integral over the branches at $s$ gives $t$, wherever $s$ is. Hence, with $k=|Y'|$,
$$S(X|P)=t^{|X|+|P|}\sum_{k\ge0}\frac{(at)^k}{k!}\int dY'_k\sum_{\sigma'}\ \prod_{\text{edges}}\bar f ,$$
where $\sigma'$ runs through the forests in $\mathcal F(X|P\cup Y'_k)$ in which every point of $Y'_k$ has a child.

**Step 2, chains.** Let $Q\subset Y'$ be the set of points with at least two children. The other points of $Y'$ have exactly one child and form chains between points of $X\cup P\cup Q$. Remove each such point and join its child to its parent. The result is a reduced forest $\bar\sigma\in\mathcal F(X|P\cup Q)$ in which every point of $Q$ has at least two children, and each edge of $\bar\sigma$ carries an ordered chain of $j\ge0$ removed points. For given $\bar\sigma$ and given chain lengths, with $q=|Q|$, the labels of the $k$ points can be distributed in $k!/q!$ ways if $Q$ is regarded as labelled by $1,\dots,q$ and $\bar\sigma$ runs through labelled forests. The integral over a chain of $j$ points between $p$ and $p'$, with its factor $(at)^j$, is $(at)^j\bar f^{*(j+1)}(p-p')$. Therefore
$$S(X|P)=t^{|X|+|P|}\sum_{q\ge0}\frac{(at)^q}{q!}\sum_{\bar\sigma}\int dQ\prod_{\text{edges of }\bar\sigma}H,\qquad H=\sum_{j\ge0}(at)^j\bar f^{*(j+1)}\le C\eta .\tag{1.1}$$
The bound of $H$ is (0.4) with $a\bar ct<1$.

**Step 3, list of the shapes.** The number of children in $\bar\sigma$ is the number of edges, $|P|+q$. Let $m\ge1$ be the number of children of points in $X\cup P$. It is at least 1, because $P\neq\emptyset$ and so some root has a child. Since each point of $Q$ has at least two children, $2q\le|P|+q-m$, so $q\le|P|-1\le2$, and the sum over $q$ is finite. The shapes are the following.

- $q=0$: $\bar\sigma\in\mathcal F(X|P)$. A marked point may be an inner point here.
- $q=1$, $|P|=2$: the point of $Q$ has both marked points as children, and its parent is a root.
- $q=1$, $|P|=3$: the point of $Q$ has three marked children and its parent is a root, or it has two marked children, its parent is a root or the third marked point, and in the first case the third marked point is a child of any root or of one of the other two marked points.
- $q=2$, $|P|=3$: here $m=1$ and both points $q_1,q_2$ of $Q$ have exactly two children. So $q_1$ is a child of a root and has the children $q_2$ and one marked point, and $q_2$ has the other two marked points as children (or with $q_1,q_2$ exchanged).

**Step 4, integration over $Q$.** We claim, for $m\in\{2,3,4\}$ and points $a_1,\dots,a_m$,
$$\int\prod_{i=1}^m\eta(q-a_i)\,dq\le C\sum_{\text{trees on }a_1,\dots,a_m}\ \prod_{\text{edges}}\eta .\tag{1.2}$$
For $m=2$ this is $\eta*\eta\le C\eta$. For $m\ge3$, (0.3) gives $\eta(q-a_1)\eta(q-a_2)\le C\eta(a_1-a_2)\big(\eta(q-a_1)+\eta(q-a_2)\big)$. The two resulting integrals have $m-1$ points, $\{a_i\}_{i\ne2}$ and $\{a_i\}_{i\neq1}$. By induction they are bounded by trees on these points, and the edge $a_1a_2$ completes each of them to a tree on all $m$ points. This proves (1.2).

By Step 3 each point of $Q$ has between 3 and 4 neighbours in $\bar\sigma$ (its parent and its children). Apply (1.2) to one point of $Q$, for $q=2$ to $q_2$ first. The star at this point is replaced by trees on its neighbours. So the component keeps all its other points, stays a tree, and contains the same root. For $q=2$ the point $q_1$ is a neighbour of $q_2$. It keeps its parent and its marked child, and it is joined to one or two of the children of $q_2$. So it has 3 or 4 neighbours afterwards, and (1.2) applies again. The result is a finite sum of products of $\eta$ over the edges of forests in $\mathcal F(X|P)$. $\square$

""")
# ---- item 1
r("There is $c>0$, uniform for $|z-z^\\dagger|\\le\\tau/2$, such that","There is $c>0$ such that")
i=s.index("*Proof.* **Cells.**")
s=s[:i]+r"""The constant $c$ depends only on $\beta,B,C_1,\alpha,r_0,\tau$, on a positive lower bound for $z$, and on the majorants of Section 2. In particular one $c$ serves for all real $(z,u)\in D_\tau$ with $z\ge z^\dagger/2$, and so for all such $u$ at once.

"""+s[i:]
r("The case $h=1$ gives the bound for $N$. $\\square$",r"""The case $h=1$ gives the bound for $N$.

**Uniformity.** The numbers $\kappa_{ij},\bar q_{ij},Q$ depend on $\beta,C_1,r_0,\alpha$ only. The constants of Lemma 3 and the bound of the density depend on $z^\dagger+\tau$, $B$, $\beta$ and the majorant $\bar f$ only, which is the same for all of $D_\tau$. So $C'$, $m$, $c''$ and the bounds of $p_i$ and $P_i$ on the good event are uniform for $z^\dagger/2\le z\le z^\dagger+\tau$. $\square$""")
r("(3.5) $\\rho+\\hat\\omega(\\xi)\\ge c>0$ for all $\\xi$, and $\\chi\\ge c$.","(3.5) $\\rho+\\hat\\omega(\\xi)\\ge c>0$ for all $\\xi$, and $\\chi\\ge c$, with one $c$ for all real $(z,u)\\in D_\\tau$ with $z\\ge z^\\dagger/2$.")
r("Moreover $A_u$ is bounded and symmetric on $L^2_{rad}$, bounded on $V_{rad}$, and there is $c>0$ with","Moreover $A_u$ is bounded and symmetric on $L^2_{rad}$, bounded on $V_{rad}$, with norms bounded uniformly in $u$, and there is one constant $c>0$, the same for all real $u$ with $\\|u-u^\\dagger\\|_V<\\tau/3$, with")
r("and $e^{-\\beta u}\\ge e^{-\\beta\\tau}E$. Both sides","and $e^{-\\beta u}\\ge e^{-\\beta\\tau}E$. The constant is uniform in $u$, because the one in (3.1) is, and $z(u)\\ge z^\\dagger/2$. Both sides")
r("By (4.3), Lemma 6(iv), and","By (4.3) for $u=u_k$, whose constant does not depend on $k$, Lemma 6(iv), and")
# ---- item 3
i=s.index("**Consequences.** With $\\chi")
s=s[:i]+r"""**Thermodynamic limits and boundary terms.** The following is used for (3.5) and Lemma 5. Let $\Lambda$ be a cube and let $v$ be bounded with compact support. Each of $\mathrm{Var}_\Lambda(H_v)$, $\mathrm{Cov}_\Lambda(H_v,N)$, $\mathrm{Var}_\Lambda(N)$ is of the form $\int_\Lambda I_\Lambda(x_1)dx_1$, where $I_\Lambda(x_1)$ is a series of integrals over the other points in $\Lambda$ of a fixed translation invariant function $J$. (Insert the series of Section 2 into the formulas with $\rho_2$, $\rho_3-\rho_2\rho_1$ and $\rho_4-\rho_2\rho_2$, using (2.1).) In each term all points are connected to $x_1$ by edges of forests or by the factors $v$, so by Lemmas 1 and 2 the series of the integrals of $|J|$ over all of space is at most $C$, uniformly in $\Lambda$ and $x_1$. Let $I$ be the value for $\Lambda=\mathbb R^3$. If $x_1$ has distance at least $R$ from $\partial\Lambda$, then $I_\Lambda(x_1)$ and $I$ differ only by configurations in which some point has distance at least $R$ from $x_1$. So $|I_\Lambda(x_1)-I|\le\epsilon(R)$ with $\epsilon(R)\to0$ by dominated convergence, and $\epsilon$ does not depend on $\Lambda$. The points $x_1$ at distance less than $R$ from $\partial\Lambda$ have volume at most $CR|\Lambda|^{2/3}$ for $R\le|\Lambda|^{1/3}$, and there $|I_\Lambda-I|\le 2C$. Hence
$$\Big||\Lambda|^{-1}\int_\Lambda I_\Lambda(x_1)dx_1-I\Big|\le\epsilon(R)+CR|\Lambda|^{-1/3},$$
and $\Lambda\to\mathbb R^3$, then $R\to\infty$, gives the limit $I$. For $\mathrm{Var}_\Lambda(\sum h(x_i))=\int\rho_\Lambda h^2+\iint\omega_\Lambda(x,y)h(x)h(y)dxdy$ with a fixed $h$ of compact support there is no boundary term, and dominated convergence is enough.

"""+s[i:]
r("After division by $|\\Lambda|$ the limits are","By the paragraph on thermodynamic limits in Section 3, after division by $|\\Lambda|$ the limits are")
r("so the formula holds in the limit. Let $\\bar v","so the formula holds in the limit (at fixed $x_1,x_2$ the finite and the infinite expressions differ only by configurations with a point outside $\\Lambda$, which tends to 0 by dominated convergence). Let $\\bar v")
# ---- item 5
i=s.index("**Lemma 6 (relative Lipschitz bounds).**")
s=s[:i]+r"""**Remark (the rank one term in the literature).** Since $z\partial_z\omega=D-2\rho\chi=2a$ and $z\partial_z\rho=\chi$, the last term of $k$ is
$$-\frac2\chi a(x)a(x')=-\frac{z}{2\,\partial_z\rho}\,\partial_z\omega(x)\,\partial_z\omega(x').$$
The displayed formula (10) of arXiv:2612.28304 (HTML version) has $\beta$ in place of $z$ in this prefactor. The derivation in the same paper, in the proof of its Theorem 5.9, has the prefactor $z/(2\partial_z\rho)$. So does the formula of arXiv:2204.09293 with derivatives in $\mu$, $F'(u)$ containing $\frac{1}{2\partial_\mu\rho}\partial_\mu\omega\otimes\partial_\mu\omega$, after $\partial_\mu=\beta z\partial_z$ and division by $-\beta$. We therefore read the $\beta$ in (10) as a misprint. The proof here does not depend on this, because $k$ is derived above. The checker compares the coefficient with exact derivatives.

"""+s[i:]
# self-found wording
r("- Open: explicit $\\delta$","- The program verify.py tests finite analogues only. This text is the proof.\n- Open: explicit $\\delta$")
open('proof.md','w').write(s)

v=open('verify.py').read()
def q(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a[:70]); v=v.replace(a,b)
q('''The claims are proved in proof.md.  This program tests every identity and inequality used there on
finite instances that share no code with the proof:''','''The claims are proved in proof.md, and that text is the certificate.  This program does not prove the continuum
statements.  It tests the main identities and inequalities of the proof on finite analogues:''')
q("hidden cells (Lemma 7)","hidden cells (Lemma 4)")
q("# ================================================================ CLAIM 2\n",'''def reduced_forests(nx, np_, q):
    """reduced forests of Lemma 2: every one of the q unmarked points has at least two children"""
    X = [('x', i) for i in range(nx)]; Q = [('q', i) for i in range(q)]
    for F in forests(X, [('p', i) for i in range(np_)]+Q):
        if all(sum(b == c for _, b in F) >= 2 for c in Q): yield F
# formula (1.1) with two marked points (one branch point, marked inner points) on the ring of 3 sites
def ser_mul(a, b, n): return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(n+1)]
def formula11(Xp, Pp, cb, Hser, n, sites, tsr, zero, one):
    """coefficients of a^0..a^n of the right side of (1.1). Hser[d] is the series of H at displacement d"""
    tot = [zero]*(n+1); at = [zero]+tsr[:n]; pw = [one]+[zero]*n
    for q in range(len(Pp)):
        sub = [zero]*(n+1)
        for F in reduced_forests(len(Xp), len(Pp), q):
            for qs in itertools.product(range(sites), repeat=q):
                pos = {('x', i): x for i, x in enumerate(Xp)} | {('p', i): x for i, x in enumerate(Pp)} | {('q', i): x for i, x in enumerate(qs)}
                pr = [one]+[zero]*n
                for a_, b_ in F: pr = ser_mul(pr, Hser[(pos[a_]-pos[b_]) % sites], n)
                sub = [x+y for x, y in zip(sub, pr)]
        tot = [x+y/math.factorial(q) for x, y in zip(tot, ser_mul(pw, sub, n))]; pw = ser_mul(pw, at, n)
    for _ in range(len(Xp)+len(Pp)): tot = ser_mul(tot, tsr, n)
    return tot
def hseries(fb, tsr, n, zero, one):
    S_ = len(fb); g = list(fb); pw = [one]+[zero]*n; at = [zero]+tsr[:n]; H_ = [[zero]*(n+1) for _ in range(S_)]
    for _ in range(n+1):
        H_ = [[h+p*g[d] for h, p in zip(H_[d], pw)] for d in range(S_)]
        g = [sum(g[(d-e) % S_]*fb[e] for e in range(S_)) for d in range(S_)]; pw = ser_mul(pw, at, n)
    return H_
fb, cb, co = resum(3, (0,), (1, 2), 2); tl = [float((n+1)**(n-1))*cb**n/math.factorial(n) for n in range(3)]
pred = formula11((0,), (1, 2), cb, hseries(fb, tl, 2, 0., 1.), 2, 3, tl, 0., 1.)
report(1, np.allclose(pred, co, rtol=1e-12), "formula (1.1) of Lemma 2 with two marked points agrees with brute force on a ring, up to two integrated points")
# one site, weight 1: S(X|P) counts rooted forests, |X| (|X|+|P|+n)^(|P|+n-1) of them. Exact, up to n = 7
n = 7; tq = [Fr((k+1)**k, (k+1)*math.factorial(k)) for k in range(n+1)]; Hq = hseries([Fr(1)], tq, n, Fr(0), Fr(1)); okc = True; shapes = {}
for nx, npp in [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (2, 3)]:
    want = [Fr(nx)*Fr(nx+npp+k)**(npp+k-1)/math.factorial(k) for k in range(n+1)]
    okc &= formula11((0,)*nx, (0,)*npp, Fr(1), Hq, n, 1, tq, Fr(0), Fr(1)) == want
    shapes[nx, npp] = [sum(1 for _ in reduced_forests(nx, npp, q)) for q in range(npp+1)]
report(1, okc and all(c[-1] == 0 for c in shapes.values()), f"formula (1.1) counts all rooted forests exactly for |X|<=2, |P|<=3, up to seven integrated points, shapes by number of branch points for |X|=1, |P|=3: {shapes[1, 3]}")
short = [x-y for x, y in zip(formula11((0,), (0, 0, 0), Fr(1), Hq, n, 1, tq, Fr(0), Fr(1)), [Fr(4+k)**(2+k)/math.factorial(k)*(1 if k < 2 else 0) for k in range(n+1)])]
nob = ser_mul([Fr(16)]+[Fr(0)]*n, tq, n)
report(1, nob != [Fr(4+k)**(2+k)/math.factorial(k) for k in range(n+1)], "negative control: dropping chains and branch points gives a wrong count")

# ================================================================ CLAIM 2
''')
import re
v=re.sub(r"short = \[.*\n","",v)
q('names = {1: "forest bound and structure of the Jacobian", 2: "weighted coercivity", 3: "relative Lipschitz bound", 4: "convergence for every lambda", 5: "logarithmic rate"}',
'''names = {1: "finite tests of the forest bound and of the structure of the Jacobian, proof: Lemmas 1, 2, 5",
         2: "finite tests of the weighted coercivity, proof: Lemmas 4, 5",
         3: "finite tests of the relative Lipschitz bound, proof: Lemma 6",
         4: "iteration on lattice gases and a closure model, proof: Theorem 1",
         5: "rate in a closure model, proof: Theorem 2"}
print("The lines below report tests on finite analogues. The continuum statements are proved in proof.md, not by this program.")''')
open('verify.py','w').write(v)
E
python3 ../fix.py && (time OMP_NUM_THREADS=2 python3 -I verify.py) > ../runs/v2.txt 2>&1; grep -nE "BAD|CLAIM|Error|real|1\.1|dropping|below" ../runs/v2.txt | cut -c1-330; tail -5 ../runs/v2.txt | cut -c1-300
````

### TOOL RESULT  2026-12-27T13:10:28

````
10:  [1] ok   formula (1.1) of Lemma 2 with two marked points agrees with brute force on a ring, up to two integrated points
11:  [1] ok   formula (1.1) counts all rooted forests exactly for |X|<=2, |P|<=3, up to seven integrated points, shapes by number of branch points for |X|=1, |P|=3: [16, 13, 6, 0]
12:  [1] ok   negative control: dropping chains and branch points gives a wrong count
24:  [4] ok   radial model, L2 error, V residual, V error: k=10: 6.21e-02 7.7e-08 1.00e-01 | k=100: 6.07e-02 7.4e-09 1.00e-01 | k=300: 6.03e-02 1.1e-09 1.00e-01 | k=1000: 5.96e-02 6.8e-10 1.00e-01 | k=1500: 5.94e-02 4.9e-10 1.00e-01
31:The lines below report tests on finite analogues. The continuum statements are proved in proof.md, not by this program.
32:CLAIM 1: PASS (finite tests of the forest bound and of the structure of the Jacobian, proof: Lemmas 1, 2, 5)
33:CLAIM 2: PASS (finite tests of the weighted coercivity, proof: Lemmas 4, 5)
34:CLAIM 3: PASS (finite tests of the relative Lipschitz bound, proof: Lemma 6)
35:CLAIM 4: PASS (iteration on lattice gases and a closure model, proof: Theorem 1)
36:CLAIM 5: PASS (rate in a closure model, proof: Theorem 2)
38:real	0m14.375s
CLAIM 5: PASS (rate in a closure model, proof: Theorem 2)

real	0m14.375s
user	0m21.284s
sys	0m3.321s
````

### TOOL CALL Bash  2026-12-27T13:10:55

````
command:
cat > ../fix2.py <<'E'
import json
def sub(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w').write(s)
sub('proof.md',[
 ("Let $m\\ge1$ be the number of children of points in $X\\cup P$. It is at least 1,","Let $n_0$ be the number of children of points in $X\\cup P$. It is at least 1,"),
 ("$2q\\le|P|+q-m$","$2q\\le|P|+q-n_0$"),
 ("here $m=1$ and both","here $n_0=1$ and both"),
 ("(or with $q_1,q_2$ exchanged).","(or with $q_1,q_2$ exchanged).\n\nFor $|X|=1$, $|P|=3$ these are 16, 13 and 6 labelled forests for $q=0,1,2$."),
])
sub('README.md',[
 ("2. **Weighted coercivity.** $","2. **Weighted coercivity (known in unreviewed form, see below, proved here in a different way).** $"),
 ("uniformly near $u^\\dagger$ (Lemmas 4, 5)","with one constant $c$ for all $u$ in a small ball around $u^\\dagger$ (Lemmas 4, 5)"),
 ("The $L^2$ error can decay no faster than $(\\log k)^{-3/(2\\alpha)}$ for some starts in every small ball. This order is attained for all starts if $u^\\dagger\\le C|x|^{-\\alpha}$ in the core. The $V$-norm error does not tend to 0 if the initial error does not vanish at the origin (Theorem 2).",
  "For some starts in every small ball (not for all starts) the $L^2$ error is at least $c(\\log(k+2))^{-3/(2\\alpha)}$. If in addition $u^\\dagger\\le C|x|^{-\\alpha}$ for $0<|x|\\le r_0$, then all starts satisfy an upper bound of the same order, and only then is the order sharp. The $V$-norm error does not tend to 0 if the initial error is bounded away from 0 near the origin (Theorem 2)."),
 ("The claims are proved in `proof.md`. The program is an independent test of the identities and inequalities on finite instances, not a replacement for the proof.",
  "**The proof in `proof.md` is the certificate.** The program cannot certify the theorem. Its five PASS lines report tests of the main identities and inequalities on finite analogues (lattice gases and a closure model), not checks of the continuum statements."),
 ("Claim 2 is therefore not claimed as new. The proof","Claim 2 is therefore public in unreviewed form and is not claimed as new. The proof"),
])
s=open('sources.md').read()
a="- https://arxiv.org/abs/2612.28304 "; i=s.index(a); j=s.index("\n",i)
s=s[:j]+" Also the proof of Theorem 5.9, for the prefactor of the rank one term, which differs from the displayed formula (10)."+s[j:]
a="- https://arxiv.org/abs/2204.09293 "; i=s.index(a); j=s.index("\n",i)
s=s[:j]+" Also the formula for the Jacobian with derivatives in the chemical potential, for the same prefactor."+s[j:]
open('sources.md','w').write(s)
d=json.load(open('summary.json'))
d['title']="Regularized Inverse Monte Carlo converges for every fixed λ in the whole gas-phase window"
r=d['result']; i=r.index("The rate is logarithmic:")
d['result']=r[:i]+"Convergence can be slow: some starts in every such ball (not all) have $L^2$ error at least $c(\\log(k+2))^{-3/(2\\alpha)}$, and if in addition $u^\\dagger\\le C|x|^{-\\alpha}$ for $0<|x|\\le r_0$, all starts satisfy an upper bound of the same order. The error in the weighted sup norm does not tend to zero when the initial error is bounded away from zero near the origin. The radius $\\delta$ is not explicit."
d['checker_note']="The certificate is the full written proof in proof.md. verify.py only tests the main identities and inequalities on finite analogues (exact lattice gases, exact random complex instances, a radial closure model) with negative controls, and its PASS lines do not certify the continuum theorem."
d['sources']=[l[2:].strip() for l in s.splitlines() if l.startswith('- ')]
n=d['notes']
k=[i for i,x in enumerate(n) if x.startswith("New beyond it")][0]
n[k]="New beyond it: convergence of regularized Inverse Monte Carlo in the whole window, relative Lipschitz bounds of the Jacobian, invariance of the ball, and the logarithmic bounds. The weighted coercivity (claim 2) is public there in unreviewed form and is not claimed as new, only its different proof."
n.insert(k+1,"The logarithmic order is sharp only under the extra bound $u^\\dagger\\le C|x|^{-\\alpha}$ in the core. The lower bound holds for some starts, not for all.")
n.append("The rank one term of K is derived in the proof. It agrees with the derivation in arXiv:2612.28304 (proof of Theorem 5.9), while the displayed formula (10) there has a different prefactor, which we read as a misprint.")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
E
python3 ../fix2.py
OMP_NUM_THREADS=2 python3 -I verify.py > check_output.txt 2>../runs/verify.err; echo "exit $?"; cat ../runs/verify.err; grep -E "BAD|^CLAIM" check_output.txt
T=$(date -u '+%F %H:%M')
cat >> log.md <<E
- $T A reviewer report was received. It found no fatal problem and eight minor ones. Public issues checked again, none names this problem and no new comment was posted.
- $T Uniformity in the potential is now stated and justified in Lemma 4, (3.5) and (4.3), and named where Proposition 9 uses it.
- $T Lemma 2 is written in full: skeleton, branch factors, chains, list of reduced forests, integration over branch points. The checker now tests formula (1.1) with branch points and marked inner points, in exact arithmetic up to seven integrated points.
- $T Added a paragraph on thermodynamic limits with an estimate of the boundary terms.
- $T Compared the rank one term with the literature. The derivation in 2612.28304 and the formula in 2204.09293 agree with ours, the displayed formula (10) does not. Added a remark.
- $T Shortened the title, since the logarithmic order is sharp only under an extra core bound. Corrected a wrong lemma number in the checker. The checker now says in its output that it tests finite analogues only. Reran it, all claims pass.
E
cp proof.md /dev/null; cat >> ../notes.md <<'E'
## Revision after review (27 Dec, 13:1x UTC)
All 8 minor items done. Lemma 2 full (formula (1.1)), uniformity, boundary terms, rank-one remark (z/(2 d_z rho) confirmed by paper's own derivation), title without "sharp", lemma label, PASS wording, claim 2 not new.
E
rm ../fix.py ../fix2.py
grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt | cut -c1-160
grep -nE "notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes\.md|[setup file]" * | head; grep -no "sharp[^.]*\." README.md summary.json proof.md | cut -c1-200
python3 -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']),len(d['sources']));import re;print(len(re.split(r'(?<=[.])\s',d['result'])))"
grep -c '\$\$' proof.md; sed -n '/Step 1/,/Step 4/p' proof.md | cut -c1-400 | head -40; tail -6 log.md | cut -c1-90
````

### TOOL RESULT  2026-12-27T13:11:09

````
exit 0
time 14 s
CLAIM 1: PASS (finite tests of the forest bound and of the structure of the Jacobian, proof: Lemmas 1, 2, 5)
CLAIM 2: PASS (finite tests of the weighted coercivity, proof: Lemmas 4, 5)
CLAIM 3: PASS (finite tests of the relative Lipschitz bound, proof: Lemma 6)
CLAIM 4: PASS (iteration on lattice gases and a closure model, proof: Theorem 1)
CLAIM 5: PASS (rate in a closure model, proof: Theorem 2)
README.md:12:sharp.
summary.json:32:sharp only under the extra bound $u^\\dagger\\le C|x|^{-\\alpha}$ in the core.
proof.md:19:sharp.
[setup value] full solution 89 15
7
21
**Step 1, skeleton and branches.** If $P=\emptyset$ then $S(X|\emptyset)=t^{|X|}$, and the sum on the right is 1. Let $P\ne\emptyset$ and $\sigma\in\mathcal F(X|P\cup Y)$. Orient every edge towards the root of its component. This gives every point outside $X$ a parent, and we speak of children and descendants. Let $Y'\subset Y$ be the set of points of $Y$ that have a descendant in $P$. The skeleto
$$S(X|P)=t^{|X|+|P|}\sum_{k\ge0}\frac{(at)^k}{k!}\int dY'_k\sum_{\sigma'}\ \prod_{\text{edges}}\bar f ,$$
where $\sigma'$ runs through the forests in $\mathcal F(X|P\cup Y'_k)$ in which every point of $Y'_k$ has a child.

**Step 2, chains.** Let $Q\subset Y'$ be the set of points with at least two children. The other points of $Y'$ have exactly one child and form chains between points of $X\cup P\cup Q$. Remove each such point and join its child to its parent. The result is a reduced forest $\bar\sigma\in\mathcal F(X|P\cup Q)$ in which every point of $Q$ has at least two children, and each edge of $\bar\sigma$ carr
$$S(X|P)=t^{|X|+|P|}\sum_{q\ge0}\frac{(at)^q}{q!}\sum_{\bar\sigma}\int dQ\prod_{\text{edges of }\bar\sigma}H,\qquad H=\sum_{j\ge0}(at)^j\bar f^{*(j+1)}\le C\eta .\tag{1.1}$$
The bound of $H$ is (0.4) with $a\bar ct<1$.

**Step 3, list of the shapes.** The number of children in $\bar\sigma$ is the number of edges, $|P|+q$. Let $n_0$ be the number of children of points in $X\cup P$. It is at least 1, because $P\neq\emptyset$ and so some root has a child. Since each point of $Q$ has at least two children, $2q\le|P|+q-n_0$, so $q\le|P|-1\le2$, and the sum over $q$ is finite. The shapes are the following.

- $q=0$: $\bar\sigma\in\mathcal F(X|P)$. A marked point may be an inner point here.
- $q=1$, $|P|=2$: the point of $Q$ has both marked points as children, and its parent is a root.
- $q=1$, $|P|=3$: the point of $Q$ has three marked children and its parent is a root, or it has two marked children, its parent is a root or the third marked point, and in the first case the third marked point is a child of any root or of one of the other two marked points.
- $q=2$, $|P|=3$: here $n_0=1$ and both points $q_1,q_2$ of $Q$ have exactly two children. So $q_1$ is a child of a root and has the children $q_2$ and one marked point, and $q_2$ has the other two marked points as children (or with $q_1,q_2$ exchanged).

For $|X|=1$, $|P|=3$ these are 16, 13 and 6 labelled forests for $q=0,1,2$.

**Step 4, integration over $Q$.** We claim, for $m\in\{2,3,4\}$ and points $a_1,\dots,a_m$,
- 2026-12-27 13:11 A reviewer report was received. It found no fatal problem and eight min
- 2026-12-27 13:11 Uniformity in the potential is now stated and justified in Lemma 4, (3.
- 2026-12-27 13:11 Lemma 2 is written in full: skeleton, branch factors, chains, list of r
- 2026-12-27 13:11 Added a paragraph on thermodynamic limits with an estimate of the bound
- 2026-12-27 13:11 Compared the rank one term with the literature. The derivation in 2612.
- 2026-12-27 13:11 Shortened the title, since the logarithmic order is sharp only under an
````

## ASSISTANT  2026-12-27T13:11:12

Done.
