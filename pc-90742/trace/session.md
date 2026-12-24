# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90742. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T22:02:32 to 2026-12-23T22:40:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T22:02:33

[Instruction text removed. It starts the work on PC-90742 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T22:02:36

````
command:
cd /WORK/PC-9005749; date -u; ls -la . input out dl 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-9005749 | head -30; ls [agent-state path redacted] | head
````

### TOOL CALL Bash  2026-12-23T22:02:36

````
command:
cd /WORK/PC-9005749; cat notes_plan.md; echo ------; cat notes_statement.md | head -150
````

### TOOL RESULT  2026-12-23T22:02:36

````
Wed Dec 23 22:02:36 UTC 2026
.:
total 88
drwxrwxr-x   7 user user  4096 Dec 23 22:02 .
drwxrwxr-x 271 user user 12288 Dec 23 19:27 ..
-rw-rw-r--   1 user user  7670 Dec 23 19:22 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 22:00 dl
drwxrwxr-x   2 user user  4096 Dec 23 19:14 input
drwxrwxr-x   2 user user  4096 Dec 23 19:22 out
-rw-rw-r--   1 user user  6136 Dec 23 19:22 notes_plan.md
-rw-rw-r--   1 user user  7904 Dec 23 22:02 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 23 19:20 runs
drwxrwxr-x   2 user user  4096 Dec 23 22:01 scripts

dl:
total 12
drwxrwxr-x 3 user user 4096 Dec 23 22:00 .
drwxrwxr-x 7 user user 4096 Dec 23 22:02 ..
drwxrwxr-x 2 user user 4096 Dec 23 22:01 pages

input:
total 56
drwxrwxr-x 2 user user  4096 Dec 23 19:14 .
drwxrwxr-x 7 user user  4096 Dec 23 22:02 ..
-rw-rw-r-- 1 user user     2 Dec 23 19:14 accepted_results.json
-rw-rw-r-- 1 user user  6704 Dec 23 19:14 problem.json
-rw-rw-r-- 1 user user  1422 Dec 23 19:14 proposal_comments.md
-rw-rw-r-- 1 user user 21257 Dec 23 19:14 proposal_issue.md
-rw-rw-r-- 1 user user    69 Dec 23 19:14 related_index.md
-rw-rw-r-- 1 user user     2 Dec 23 19:14 related_issues.json

out:
total 16
   79  1028  6136 notes_plan.md
   87  1481  7670 notes_statement.md
   81  1278  7904 notes_literature.md
  247  3787 21710 total
0 issue(s) name PC-9005749
````

### TOOL RESULT  2026-12-23T22:02:36

````
[setup line removed]

## Main target
Theorem. For every subextremal Kerr-de Sitter triple (Lambda, m, a) with a != 0 there is a scalar quasinormal mode sigma with
-kappa_-/2 < Im sigma < 0. The expected answer is "prove". In fact there should be infinitely many such modes, with azimuthal number
k to infinity and -Im sigma tending to lambda/2, where lambda < kappa_- is the Lyapunov exponent of the co-rotating equatorial photon orbit.

## What counts as settled
- Every subextremal triple with a != 0 is covered, including triples near r^C = r^e. No uniformity in the parameters is required.
- The mode is an exact mode, smooth across r^e and r^c in the (t_*, phi_*) coordinates. A quasimode is not enough.
- kappa_- has the stated normalisation (with the factor b).
- A numerical or eikonal statement without error control does not count.

## Routes
Key remark: the parameters are fixed, so k may go to infinity first. The O(1/k) error then beats the fixed gap kappa_- - lambda > 0.

Route A (best): separated equations.
1. Reduction to lambda < kappa_-. Routine once steps 2 to 5 are done.
2. Existence of the co-rotating orbit for every triple, and the factorisation of the radial function. Done here (short algebra).
3. The inequality lambda < kappa_-. Done here by hand algebra plus sign checks of explicit one-variable polynomials (see Probe).
4. Angular eigenvalue K(omega, k), holomorphic for omega = k/L + O(1): nondegenerate well at the equator. Routine (harmonic
   approximation with holomorphic perturbation). To be written in full.
5. Radial quantisation at a nondegenerate barrier top, with both horizons classically allowed, and an exact zero by Rouche. Known in
   method (Dyatlov arXiv:1101.1260, Prop. 1.5 and Section 4, for small a). The needed facts hold for all subextremal triples here, but the
   proof must be rewritten without the small-a assumption. Routine to moderate. This is the main writing task.

Route B: check that the hypotheses of the Radial and Angular Lemmas of arXiv:1101.1260 are used only through the sign of V_0 at the
   horizons and a unique nondegenerate maximum, then restrict to l = k. Steps: known plus a careful audit. Our step 2 gives both facts.

Route C: fix k, treat the reduced operator in (r, theta) as a semiclassical operator with one nondegenerate critical point (hyperbolic in
   r, elliptic in theta), and use the general theory of resonances generated by such a point. I did not open a source for that theorem.

No step is without an idea. The pinching condition that stops the Weyl-law route near extremality is not needed, because only
equatorial modes are used.

## Probe
- Closed form of lambda/kappa_- in two variables, and a proof of lambda/kappa_- < 1 (written out in the brief). It rests on two sign
  checks for w in (2 - sqrt 3, 1). One is an exact factorisation. The other uses exact real-root counts (`scripts/cert.py`, `scripts/exact.py`).
- 4000 random subextremal triples in 60 digits, with re/rC - 1 down to 1e-10: no violation of the inequality or of any intermediate
  claim. The largest ratio was 1 - 1.2e-10. Identities hold to 1e-51 (`runs/exact.log`).
- True modes from the separated equations (`scripts/qnm2.py`, `runs/qnm2.log`), six geometries, k from 1 to 40. In four geometries beta
  agrees across grids 30, 45, 60 to about 7 digits and beta - lambda/(2 kappa_-) behaves like C/k^2. Example: (rC, re, rc) = (1, 1.05, 2)
  gives beta = 0.4511983 at k = 40 against 0.4511964.
- Weak spot of the numerics: for (1, 1.02, 30) and (1, 1.002, 5) small k does not converge, and larger k gives about 3 digits only.
- Two earlier solvers (`scripts/qnm.py`, `scripts/qnm_mp.py`) returned growing modes at larger k. The values moved with the grid
  even in 50 digits, and they vanish for the four converged geometries in the better solver. They are under-resolution, not physics.
- No sign of a counterexample.

## The bar
- Dias, Eperon, Reall, Santos, arXiv:1801.09694, Sec
[... 9812 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:02:37

````
command:
cd /WORK/PC-9005749; head -c 14000 notes_literature.md
````

### TOOL RESULT  2026-12-23T22:02:37

````
[setup line removed]
Closest earlier result: Dias, Eperon, Reall, Santos, arXiv:1801.09694, Section IV.2, eqs. (4.40)-(4.41) and Fig. 3 (same claim and same mechanism, by WKB and a plot, with no proof)

CLEAR refers to the theorem. The answer ("yes, by co-rotating equatorial photon-orbit modes") has been public since 2018 at the
physics level of rigour. What was not found anywhere is a proof of either half: the inequality, or the exact modes.
This is a search of about ten minutes, not a guarantee. The topic is active on Zenodo (see target 1, item 4), so repeat that search before release.

## Main target
Abstract statement, in three parts.
- T (full claim). A meromorphic family of non-self-adjoint operators, depending on three parameters, has for every parameter value with
  a != 0 a pole in the strip -kappa_-/2 < Im sigma < 0.
- T1 (inequality). For a quartic mu with four distinct real roots, of Kerr-de Sitter form, the expansion rate lambda of the double root of
  X^2 - l^2 mu outside the second positive root is less than the normalised slope kappa_- of mu at the first positive root.
- T2 (existence). A separated two-parameter spectral problem with a nondegenerate barrier top in r and a nondegenerate well in theta has
  exact poles at k/L - i lambda/2 + (real constant) + O(1/k), without a smallness assumption on a.

### What was searched
1. Physics literature (web search): "quasinormal modes Kerr-de Sitter full subextremal range equatorial photon orbit ... proof",
   "high-frequency quasinormal modes along equatorial null geodesic ... theorem existence infinitely many modes",
   "linear instability Cauchy horizon Kerr-de Sitter shallow resonances", "Lyapunov exponent of equatorial photon orbit less than
   Cauchy horizon surface gravity Kerr-de Sitter all subextremal parameters".
2. Mathematics literature (web search): "resonances generated by nondegenerate critical point barrier top ...", "semiclassical resonances
   ... Sjostrand Kaidi Kerdelhue Briet Combes Duclos", "equatorial quasinormal modes Kerr-de Sitter rigorous semiclassical".
3. Papers cited in the problem, by section (line ranges below are in the paper cache).
4. Unpublished work: web searches with "github.io", "Zenodo", "preprint", "2026". Zenodo API with quoted phrases ("Kerr-de Sitter" with
   quasinormal, resonances, Lyapunov, Cauchy horizon, and "strong cosmic censorship", newest first). GitHub repository search for
   "kerr-de-sitter" and "cosmic censorship". Home pages of Hintz (sites.psu.edu/phintz), Dyatlov and Vasy.
5. Public issues: none names this problem. The proposal thread has one automatic comment and no proof, sketch or removal of a target.

### What was found
- arXiv:1801.09694, lines 385-409. Formula for lambda, WKB frequencies, and "For all the range ... we find that beta_WKB <= 1/2, with
  beta_WKB = 1/2 saturated only at extremality". Read from a plot. It also says the corrections are of order 1/|m| for a fixed background, so
  the idea "fix the parameters, send k to infinity" is theirs. The write-up must credit it. It proves neither T1 nor T2.
- arXiv:1803.05443 (Hod), abstract and lines 140-160. Eikonal formula with Im omega = kappa_+ (n+1/2) near extremality above a threshold in a.
  Restricted range, eikonal level only.
- arXiv:2404.03724, abstract and lines 382-464. Eikonal and numerical scan of the charged family. Not a proof.
- arXiv:1101.1260, lines 286-306 and 510-555. This is T2 for small a. Dyatlov says it "would be interesting to see whether our statements still
  hold ... if one drops the assumption of smallness of a". The stated obstacle is that the values omega_+- must be nonzero, "which might not be
  true for large a". The plan's step 2 (P != 0 at both horizons on the equatorial orbit) removes that obstacle for these modes. Good quote to use.
- arXiv:1305.1723, Theorem 3 (lines 232-300), and arXiv:1301.5633, Theorem 2 (lines 150-182). Weyl law for a band of exact modes, near a = 0 or
  small Lambda M a, and under nu_max < 2 nu_min. This gives T on
[... 3903 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:02:40

````
command:
cd /WORK/PC-9005749; head -c 13000 input/proposal_issue.md; echo; cat input/proposal_comments.md | head -30
````

### TOOL RESULT  2026-12-23T22:02:40

````
# [New problem] Strong cosmic censorship for Kerr–de Sitter black holes: does every subextremal Kerr–de Sitter black hole have a scalar quasinormal mode decaying slower than exp(−κ₋t/2)?

### Field
General relativity and mathematical physics; black-hole perturbation theory (quasinormal modes of Kerr–de Sitter black holes, strong cosmic censorship, scattering resonances)

### Statement

**Model.** We use the conventions of Hintz [2, Section 1] and [3, Section 1]. Fix $`\Lambda > 0`$ (cosmological constant), $`m > 0`$ (black-hole mass) and $`a \in \mathbb{R}`$ (specific angular momentum), and let

```math
\mu(r) = (r^2 + a^2)\Bigl(1 - \frac{\Lambda r^2}{3}\Bigr) - 2mr .
```

The triple $`(\Lambda, m, a)`$ is *subextremal* if $`\mu`$ has four distinct real roots $`r^- < r^C < r^e < r^c`$ (Cauchy, event and cosmological horizons) [2, Section 1; 3, Eq. (1.2)]. We assume $`a \neq 0`$; then $`\mu(0) = a^2 > 0`$ and $`r^- < 0 < r^C`$. On $`\mathbb{R}_t \times (r^e, r^c)_r \times S^2_{\theta,\varphi}`$ the Kerr–de Sitter metric is [2, Eqs. (1.3)–(1.4)]

```math
g = -\frac{\mu(r)}{b^2\varrho^2}\bigl(dt - a\sin^2\theta\, d\varphi\bigr)^2 + \varrho^2\Bigl(\frac{dr^2}{\mu(r)} + \frac{d\theta^2}{c(\theta)}\Bigr) + \frac{c(\theta)\sin^2\theta}{b^2\varrho^2}\bigl((r^2+a^2)\,d\varphi - a\,dt\bigr)^2,
```

with $`b = 1 + \Lambda a^2/3`$, $`c(\theta) = 1 + (\Lambda a^2/3)\cos^2\theta`$, $`\varrho^2 = r^2 + a^2\cos^2\theta`$. Let $`J(r) = 2(r - r^e)/(r^c - r^e) - 1`$ and define $`t_* = t - T(r)`$, $`\varphi_* = \varphi - \Phi(r)`$ with $`T'(r) = (r^2+a^2)\, bJ(r)/\mu(r)`$, $`\Phi'(r) = a\, bJ(r)/\mu(r)`$; in the coordinates $`(t_*, r, \theta, \varphi_*)`$ the metric extends analytically across $`r = r^e`$ and $`r = r^c`$ [3, Eq. (1.4)].

*Quasinormal modes* [3, Definition 1.3]. A number $`\sigma \in \mathbb{C}`$ is a quasinormal mode, $`\sigma \in \mathrm{QNM}(\Lambda, m, a)`$, if for some $`\delta > 0`$ with $`r^e - \delta > r^C`$ there is a function $`u \neq 0`$ in $`C^\infty([r^e - \delta, r^c + \delta] \times S^2)`$ such that $`\Box_g\bigl(e^{-i\sigma t_*} u(r, \theta, \varphi_*)\bigr) = 0`$ (the "for some $`\delta`$" is ours; [3] fixes one $`\delta`$). In the full subextremal range these are the poles of the meromorphic continuation of the inverse of the spectral family of $`\Box_g`$ and form a discrete subset of $`\mathbb{C}`$ [4, 5]; $`\sigma = 0`$ is a quasinormal mode (constants). Since $`t_* - t`$ depends only on $`r`$, $`\sigma`$ is the frequency $`\omega`$ of the mode $`e^{-i\omega t}`$ in [1].

*Surface gravity of the Cauchy horizon.*

```math
\kappa_- = \frac{|\mu'(r^C)|}{2\, b\, \bigl((r^C)^2 + a^2\bigr)} > 0 .
```

This is the $`\kappa_j`$ of [11, Section II] with $`j = -`$ and charge $`Q = 0`$, and it is the $`\kappa_-`$ of [1, Eq. (4.19b)]: the two Frobenius exponents of the separated radial equation [1, Eq. (4.42b)] at $`r = r^C`$ are $`\pm i(\omega - m_\varphi\Omega_-)/(2\kappa_-)`$, with $`m_\varphi`$ the azimuthal number and $`\Omega_- = a/((r^C)^2 + a^2)`$ (we checked this).

*The ratio* (ours, following [1, Eq. (4.20)] and [11, Section I])

```math
\beta(\Lambda, m, a) = \inf\Bigl\{ \frac{-\operatorname{Im}\sigma}{\kappa_-} \;:\; \sigma \in \mathrm{QNM}(\Lambda, m, a),\ \operatorname{Im}\sigma < 0 \Bigr\}, \qquad \inf\emptyset = +\infty .
```

By scaling, $`\beta`$ depends only on $`\Lambda m^2`$ and $`|a|/m`$.

**Task.** Prove or disprove: for every subextremal triple $`(\Lambda, m, a)`$ with $`\Lambda > 0`$, $`m > 0`$, $`a \neq 0`$ there is a quasinormal mode $`\sigma \in \mathrm{QNM}(\Lambda, m, a)`$ with

```math
-\frac{\kappa_-}{2} < \operatorname{Im}\sigma < 0 ,
```

equivalently $`\beta(\Lambda, m, a) < 1/2`$. A disproof is one subextremal triple with $`a \neq 0`$ for which no quasinormal mode lies in the strip $`-\kappa_-/2 < \operatorname{Im}\sigma < 0`$ (including the case that no quasinormal mode has $`\operatorname{Im}\sigma < 0`$).

The condition $`\operatorname{Im}\sigma < 0`$ excludes $`\sigma = 0`$; by the 
[... 10355 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:02:41

````
command:
cd /WORK/PC-9005749; tail -c 8300 input/proposal_issue.md; cat scripts/qnm2.py; tail -40 runs/qnm2.log; ls scripts; which python3; python3 -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-23T22:02:42

````
black-hole interior. Hintz [3] settles the scalar analogue of mode stability. It does not settle PC-5857, which is about the linearized Einstein equation: [3, p. 2], "The analogue of Theorem 1.2 for the Teukolsky equation with nonzero integer spin s (the cases s = ±2 being of primary relevance for the Einstein equation) remains open."

### Why it matters
Strong cosmic censorship asks whether general relativity is deterministic: whether the Cauchy horizon inside a charged or rotating black hole is generically destroyed by perturbations. For $`\Lambda > 0`$ the answer turns on a competition between the exponential decay of perturbations outside the black hole and the blue shift at the Cauchy horizon, and at the linear level it is decided by the number $`\beta`$ [1, 10, 14]. For near-extremal charged black holes in de Sitter space all evidence says $`\beta > 1/2`$, which suggests a violation of Christodoulou's formulation [14, 11, 13]. For rotating uncharged black holes the 2018 analysis of [1] says $`\beta < 1/2`$ everywhere. This is the case that matters astrophysically, and the contrast between the two cases is what the survey [15] calls surprising. Proving the inequality would turn this heuristic conclusion into a theorem on the full two-parameter family; a counterexample would show that rotating black holes in de Sitter space can also violate the conjecture at the linear level. The mathematical content is the location of decaying resonances of the Kerr–de Sitter wave operator, about which almost nothing is known rigorously outside perturbative regimes [3, 10].

### How an answer can be checked
An answer is a proof about $`\mathrm{QNM}(\Lambda, m, a)`$ as defined above. A checker should verify
- for a proof: that every subextremal triple with $`a \neq 0`$ is covered, in particular triples close to the extremal curve $`r^C = r^e`$, where $`1/2 - \beta`$ is expected to tend to 0; no uniformity in the parameters is required;
- that the exhibited mode is a quasinormal mode in the sense above (smooth across both horizons), not an approximate mode or a quasimode; a separated-variables construction must be shown to give such a mode (see [2, Section 1] for references on the equivalence);
- that it satisfies $`-\kappa_-/2 < \operatorname{Im}\sigma < 0`$ with $`\kappa_-`$ normalized as above;
- for a disproof: one explicit subextremal triple with $`a \neq 0`$ and a proof that no quasinormal mode lies in that strip.

Numerical evidence and eikonal formulas without error control are not answers.

### Sources
1. Ó. J. C. Dias, F. C. Eperon, H. S. Reall and J. E. Santos, "Strong cosmic censorship in de Sitter space", Phys. Rev. D 97, 104060 (2018), doi:10.1103/PhysRevD.97.104060, arXiv:1801.09694v1. Read: abstract, Sections I, III A, IV A–C (pp. 1–18).
2. P. Hintz, "Mode stability and shallow quasinormal modes of Kerr–de Sitter black holes away from extremality", J. Eur. Math. Soc. 27, 4891–4996 (2025), doi:10.4171/jems/1463, arXiv:2112.14431v1. Read: abstract, Section 1 up to Corollary 1.2.
3. P. Hintz, "Mode stability for the Klein–Gordon equation on subextremal Kerr–de Sitter spacetimes", arXiv:2608.25868v2 (2026), preprint. Read: abstract, Section 1.
4. A. Vasy, "Microlocal analysis of asymptotically hyperbolic and Kerr-de Sitter spaces (with an appendix by Semyon Dyatlov)", Invent. Math. 194, 381–513 (2013), doi:10.1007/s00222-012-0446-8, arXiv:1012.4391. Abstract read.
5. O. Petersen and A. Vasy, "Wave equations in the Kerr–de Sitter spacetime: the full subextremal range", J. Eur. Math. Soc. 27, 3497–3526 (2025), doi:10.4171/jems/1448, arXiv:2112.01355v3. Read: abstract, Section 1 (beginning).
6. S. Dyatlov, "Asymptotic distribution of quasi-normal modes for Kerr–de Sitter black holes", Ann. Henri Poincaré 13, 1101–1166 (2012), doi:10.1007/s00023-012-0159-y, arXiv:1101.1260v2. Read: introduction, Theorems 1 and 2.
7. A. Sá Barreto and M. Zworski, "Distribution of resonances for spherical black holes", Math. Res. Lett. 4, 103–121 (199
[... 11976 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:08:09

````
command:
cd /WORK/PC-9005749; date -u; mkdir -p out/src out/runs runs
cat > notes.md <<'E'
# Notes (worker session started 2026-12-23 22:02 UTC)
KEY ROUTE (replaces Weber/WKB matching). omega=k/L+delta, K=k^2 b^2 l^2/L^2 + k tau, h=1/k.
Radial R=exp(i int (kV+V1)/mu) v, V=(b/L) sqrtF signed=(b/L)(r-r0)sqrt(A r(r+2r0)), V1=b delta (r^2+a^2) J.
Angular y=cos th, S=exp(-k int V_a/(cq)) v, V_a=(b/L) y sqrt(L^2-(a^2+alpha l^2)q). Both become
  L v = z v' + e v + h( -(zeta/2) m v'' + B v' + G v ), zeta=i (radial), 1 (angular), z linearises V, after conjugation by transport solution.
Condition (C): 2m - z m' > 0 on I, equivalent to V^2/mu monotone away from r0. Proof: F-c mu would have 4 positive roots, but no r^3 term.
Take n derivatives, weight rho=m^(n-1)exp(-2 int B_i/m): coercive for n large. Solve L v = q (poly deg<n) given Taylor poly p.
Matrix p->q = diag(e+j)+O(h). Dimension count n by Frobenius at both ends. Brouwer in (delta,tau). 
Result: sigma = k/L + lambda[(j'+1/2) - i(j+1/2)] + O(1/k) (vertical frequency equals lambda since l^2(1-alpha)+2al=3A r0^2).
E
P=/TOOLS/read_paper.py
python3 -I $P 1801.09694 --lines 385-409 | cut -c1-700; echo ==; python3 -I $P 1101.1260 --lines 286-306 | cut -c1-600; echo ==; python3 -I $P 1101.1260 --grep "smallness of" | head -8 | cut -c1-600
````

### TOOL RESULT  2026-12-23T22:08:09

````
Wed Dec 23 22:08:09 UTC 2026
  385: 
  386: (4.39)
  387: 
  388: where $C_{\pm}$ are integration constants. The largest Lyapunov exponent is simply given by
  389: 
  390: $\lambda^{\pm}=\left|\frac{\sqrt{3}}{\Xi}\,\beta_{s}^{\pm}\,\frac{a^{2}-a\,b_{s}^{\pm}+(r_{s}^{\pm})^{2}}{(b_{s}^{\pm}-a)\,b_{s}^{\pm}\,r_{s}^{\pm}}\right|\,.$
  391: 
  392: (4.40)
  393: 
  394: One reconstructs the approximate spectrum of the photon sphere family of quasinormal modes with $\ell=|m|\gg 1$ using [ 25 , 26 , 27 , 28 , 29 , 30 , 31 , 32 , 33 ]
  395: 
  396: $\omega^{\pm}_{\mathrm{WKB}}\approx m\,\Omega_{c}^{\pm}-i\left(n+\frac{1}{2}\right)\lambda^{\pm}\,,$
  397: 
  398: (4.41)
  399: 
  400: where $n=0,1,2,\ldots$ is the radial overtone.
  401: 
  402: In Fig. 3 we plot $\beta_{\mathrm{WKB}}\equiv-{\rm Im}(\omega^{+}_{\mathrm{WKB}})/\kappa_{-}$ for $n=0$. For all the range of $(y_{+},|\alpha|)$ we find that $\beta_{\mathrm{WKB}}\leq 1/2$, with $\beta_{\mathrm{WKB}}=1/2$ saturated only at extremality (represented by the dashed ‘diagonal’ black line in Fig. 3 ). This shows that scalar field perturbations of any non-extremal Kerr-de Sitter black hole respect the strong cosmic censorship conjecture.
  403: 
  404: Of course this calculation was based on approximate (geometric optics/WKB) methods and so one could ask whether corrections to these results might push the true value of $\beta$ above $1/2$, especially near extremality. However, the corrections to ${\rm Im}(\omega)$ are of order $1/|m|$ so, for any fixed background, the corrections can be made arbitrarily small by taking $|m|$ large enough. 5 5
  405: 5
  406: 
  407: In fact for vanishing $\Lambda$ the corrections to ${\rm Im}(\omega)$ are ${\cal O}(1/m^{2})$ [ 32 ] and we expect that the same is true with $\Lambda>0$. So the WKB results should be reliable for sufficiently large $|m|$. In the next section we will determine the quasinormal frequencies numerically and find that, for large enough $|m|$, the WKB result is always in excellent agreement with the exact result.
  408: 
  409: Figure 3: $\beta$ computed in the WKB approximation (using co-rotating photon sphere geodesics) for all values of $(y_{+},\alpha)$. $\beta=1/2$ is saturated at extremality, but is otherwise smaller than $1/2$. The extremal curve is represented here by the dashed black line.
==
  286: infinity; however, the construction is somewhat simplified compared
  287: to [ Ra , Sections 2 and 3] using the special form of the
  288: potential.
  289: 
  290: It would be interesting to see whether our statements still hold if
  291: one perturbs the metric, or if one drops the assumption of smallness
  292: of $a$. Near the event horizons, we rely on [ Dy1 , Section 6] ,
  293: which uses a perturbation argument (thus smallness of $a$) and
  294: analyticity of the metric near the event horizons. Same applies to
  295: Section 4.2 of the present paper; the exact WKB
  296: construction there requires analyticity and
  297: Proposition 4.2 uses that the values $\omega_{\pm}$ defined
  298: in ( 4.9 ) are nonzero, which might not be true for large
  299: $a$. However, it is very possible that the construction of the
  300: scattering resolvent of [ Va ] can be used instead. The methods
  301: of [ Va ] are stable under rather general perturbations,
  302: see [ Va , Section 2.7] , and apply in particular to Kerr–de Sitter
  303: black holes with $a$ satisfying [ Va , (6.12)] .
  304: 
  305: A more serious problem is the fact that
  306: Theorem 1 is a quantization condition, and
==
  293: which uses a perturbation argument (thus smallness of $a$) and
  617: The smallness of $a$ is implied in
````

### TOOL CALL Bash  2026-12-23T22:08:11

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 2608.25868 --grep "no information" | head -5 | cut -c1-900; python3 -I $P 2608.25868 --lines 60-100 | cut -c1-500 | head -40; echo ==; python3 -I $P 1305.1723 --lines 268-280 | cut -c1-600; echo ==; python3 -I $P 2112.14431 | head -12 | cut -c1-900; echo ==; python3 -I $P 1512.08004 --lines 74-78 | cut -c1-1200; echo ==; python3 -I $P 2602.15764 --lines 2859-2870 | cut -c1-600
````

### TOOL RESULT  2026-12-23T22:08:11

````
130: See also [ Zwo17 , §3.3 (and Conjecture 4)] . For small black holes, the optimal value of $\epsilon$ is computed in [ Hin25 ] to be $\sqrt{\Lambda/3}+o(1)$ as $\Lambda M^{2}\to 0$ when $\nu=0$, with $|a/M|<1$ bounded away from $1$; and in this case [ Hin25 ] obtains precise information even about QN
   60: on a subextremal KdS spacetime, and the more general Klein–Gordon operator
   61: 
   62: $\Box_{g}+\lambda\nu$
   63: 
   64: for a range of scalar field masses $\lambda\nu$. Our main result is:
   65: 
   66: ###### Theorem 1.1 (Mode stability, I: massless scalar waves) .
   67: 
   68: Mode stability holds for $\Box_{g}$ for all subextremal KdS spacetimes. More precisely, there do not exist (purely oscillatory or exponentially growing) nontrivial outgoing mode solutions $e^{-i\sigma t}u(r,\theta,\phi)$, $u\neq 0$, at frequencies $\sigma\in\mathbb{C}$ with $\operatorname{Im}\sigma\geq 0$, $\sigma\neq 0$; and the space of generalized outgoing mode solutions at frequency $0$ is spanned by the constant function $1$.
   69: 
   70: ###### Theorem 1.2 (Mode stability, II: massive scalar waves) .
   71: 
   72: For all $0<\nu\leq 3\sqrt{2}$ (equivalently, $0<\frac{m_{\rm KG}^{2}}{\Lambda}\leq\sqrt{2}$), mode stability holds for $\Box_{g}+\lambda\nu$ (equivalently, $\Box_{g}+m_{\rm KG}^{2}$) in the closed upper half plane, including at frequency $0$. In particular, mode stability holds for the Teukolsky equation with spin $\mathfrak{s}=0$ (which is the special case $\nu=2$).
   73: 
   74: The upper bound on $\nu$ is not sharp (for example, mode stability holds for $\nu>0$ when $a=0$); but since it suffices to include the Teukolsky $\mathfrak{s}=0$ case, we do not try to optimize it. The analogue of Theorem 1.2 for the Teukolsky equation with nonzero integer spin $\mathfrak{s}$ (the cases $\mathfrak{s}=\pm 2$ being of primary relevance for the Einstein equation) remains open. Prior to the present work, mode stability for the wave equation on KdS spacetimes was rigorously kn
   75: 
   76: •
   77: 
   78: Dyatlov [ Dya11 ] proved mode stability in the slowly rotating regime and for arbitrary $\nu\geq 0$ (i.e., $|a/M|\ll 1$, with the required smallness depending on the dimensionless quantities $\Lambda M^{2}$ and $\nu$) via perturbation theory from the (simple) Schwarzschild–de Sitter case $a=0$. Vasy’s approach [ Vas13 ] to the meromorphic continuation of the inverse of the spectral family $\widehat{\Box_{g}}(\sigma)+\lambda\nu$ of $\Box_{g}+\lambda\nu$ via robust Fredholm theory yield
   79: 
   80: •
   81: 
   82: The author [ Hin25 ] treated the case of very light black holes (i.e., $\Lambda M^{2}\ll 1$, with the required smallness depending on $|a/M|$ and $\nu$) via perturbation theory off the known mode stability for the (massless) scalar wave equation on asymptotically flat Kerr black holes, which for real $\sigma$ is a celebrated result by Whiting [ Whi89 ] as well as Shlapentokh-Rothman [ SR15 ] and Andersson–Ma–Paganini–Whiting [ AMPW17 ] . 1 1
   83: 1
   84: 
   85: Mode stability in $\operatorname{Im}\sigma>0$, for unseparated modes, is then a consequence of the main theorem of [ DRSR16 ] (which proves decay for arbitrary solutions of the wave equation on subextremal Kerr). Another proof via a direct continuity argument on the spectral side is given in [ Hin25 , §3.9] . See Casals–Teixeira da Costa [ CTdC22 ] (building on Hatsuda [ Hat21 ] and Aminov–Grassi–Hatsuda [ AGH22 ] ) and Hollands–Ishibashi–Zahn [ HIZ26 ] for interpretations of t
   86: 
   87: For general subextremal KdS parameters, [ CTdC22 ] obtained a partial mode stability result for the Teukolsky equation that covered part, but not all, of the superradiant frequency range (where standard Wronskian arguments fail). As of yet, no generalization of Whiting’s transformation has been found that would yield full mode stability in the KdS setting (see [ Ume00 , STU98 ] ); mode stability for (most of) the superradiant frequency range (see § 3 , and also [
[... 7118 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-23T22:08:12

````
query:
proof existence quasinormal modes Kerr-de Sitter full subextremal range Cauchy horizon surface gravity Im sigma > -kappa/2 strong cosmic censorship theorem equatorial

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T22:08:12

````
query:
resonances quasimode transport operator singular perturbation outgoing normal form polynomial eigenfunctions barrier top exact resonances energy estimate derivatives quasinormal modes extremal photon sphere Gevrey

mode:
standard
````

### TOOL RESULT  2026-12-23T22:08:18

````
Web search results for query: "resonances quasimode transport operator singular perturbation outgoing normal form polynomial eigenfunctions barrier top exact resonances energy estimate derivatives quasinormal modes extremal photon sphere Gevrey"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1910.08479.pdf"},{"title":"# Quasinormal Modes in Extremal Reissner-Nordström Spacetimes","url":"https://core.ac.uk/download/475647444.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1910.08481.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1910.08479v2"},{"title":"Quasinormal modes in extremal Reissner-Nordstr\\\"om spacetimes","url":"https://arxiv.org/pdf/1910.08479"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1910.08481"},{"title":"A model problem for quasinormal ringdown on asymptotically flat or extremal black holes","url":"https://arxiv.org/pdf/1910.08481"},{"title":"Strong cosmic censorship: taking the rough with the smooth","url":"https://arxiv.org/pdf/1808.02895"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10296285"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2305.11216"}]

The search returned mostly work on quasinormal modes (QNMs) and Gevrey-class methods for extremal black holes. It did not return anything on the other specific terms in your query, such as barrier-top exact resonances, polynomial eigenfunctions, or singular-perturbation transport operators.

- **Gajic and Warnick, extremal Reissner–Nordström:** They build QNMs rigorously on extremal Reissner–Nordström spacetimes, and they treat QNMs as eigenfunctions of a generator on Gevrey-regular function spaces at infinity and at the horizon. Their results also relate these modes to scattering resonances, with scattering resonances forming a subset of the regularity QNFs. (The paper presents a framework for characterizing QNMs for the wave equation on asymptotically flat spacetimes, applied to extremal Reissner-Nordström black holes. By Theorem 2, scattering resonances form a subset of the set of regularity QNFs.)
- **Companion model problem:** A related paper uses a wave equation with a potential on the half-line as a model for the extremal horizon or the asymptotically flat end. It proposes QNFs as eigenvalues of the generator of time translations for a null foliation, acting on a Gevrey-based Hilbert space.
- **Galkowski and Zworski:** They work with Gevrey-2 regularity at infinity. They show that standard methods based on complex scaling apply to a larger class of potentials and provide a definition of resonances in wider angles.
- **Photon sphere modes:** One paper gives a geometric-optics expression for photon sphere QNMs in the large-ℓ limit, with the frequency approximated by ω_WKB ≈ ℓ Ω_c − i(n + 1/2) λ_L, where Ω_c is the orbital frequency and λ_L the Lyapunov exponent. This is from a strong cosmic censorship paper, not the Gevrey literature.

For the barrier-top, polynomial-eigenfunction, and transport-operator aspects, a separate search would be needed.


````

### TOOL RESULT  2026-12-23T22:08:19

````
Web search results for query: "proof existence quasinormal modes Kerr-de Sitter full subextremal range Cauchy horizon surface gravity Im sigma > -kappa/2 strong cosmic censorship theorem equatorial"

Links: [{"title":"Strong cosmic censorship in de Sitter space","url":"https://ar5iv.arxiv.org/html/1801.09694"},{"title":"Strong cosmic censorship in de Sitter space","url":"https://ar5iv.labs.arxiv.org/html/1801.09694"},{"title":"eprints.soton.ac.uk","url":"https://eprints.soton.ac.uk/422313/1/1801.09694.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1801.09694"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2006.06483"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2006.06483v1"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2006.06483"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.03724v1"},{"title":"Strong cosmic censorship in de Sitter space","url":"https://arxiv.org/pdf/1801.09694"},{"title":"Quasinormal modes of Kerr-Newman-de Sitter black holes: Linear stability and strong cosmic censorship conjecture","url":"https://arxiv.org/pdf/2611.09606"}]

The search didn't turn up a proof that matches your query exactly. Nothing I found addresses the equatorial case or the precise bound Im σ > -κ/2 over the full subextremal range. The closest work is Dias, Reall, and Santos (arXiv:1801.09694), "Strong cosmic censorship in de Sitter space."

- **Their main claim:** They study linear scalar and gravitational perturbations of non-extremal Kerr-de Sitter black holes. They argue that for any non-extremal parameter choice there are slowly decaying modes, so strong cosmic censorship holds for linearized gravitational perturbations there. They conclude that for any non-extremal Kerr-de Sitter black hole, there are gravitational quasinormal modes with β < 1/2. Hence linearized gravitational perturbations of any non-extremal Kerr-de Sitter black hole respect the strong cosmic censorship conjecture.
- **Method:** Their argument relies on geometric optics plus numerics. They use geometric optics and numerics to show that there always exist "photon sphere" quasinormal modes whose decay is slow enough that, when continued inside the black hole, they do not belong to H1loc at the Cauchy horizon. The paper also treats the high-ℓ = |m| regime, where the subleading corrections can be made small.
- **Criterion:** β is defined as β ≡ -Im(ω)/κ₋, and the threshold is β = 1/2. Note that this is a threshold on β, not the bound Im σ > -κ/2 you wrote, so the two may be equivalent only up to normalization conventions. I did not verify that.
- **Follow-up work:** Davey, Dias, and Sola Gil (arXiv:2404.03724) state that Christodoulou's formulation of Strong Cosmic Censorship (SCC) holds true for Kerr-de Sitter black holes. Casals and Marinho (arXiv:2006.06483) report evidence of a violation in the nearly-extremal Kerr-Newman-de Sitter regime, which is a different regime from the one you asked about.

To pin down the exact statement you need (equatorial restriction, full subextremal range, and the κ/2 bound), I'd look at the Dias–Reall–Santos paper directly, or search for Hintz's work on Kerr-de Sitter quasinormal modes and the Cauchy horizon, which the Dias et al. and Davey et al. papers both cite.


````

### TOOL CALL Bash  2026-12-23T22:10:04

````
command:
cd /WORK/PC-9005749; date -u
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for: every subextremal Kerr-de Sitter black hole with a != 0 has a scalar
quasinormal mode with -kappa_-/2 < Im sigma < 0.   Run:  python3 -I verify.py
Exact parts: integers, fractions, Sturm sequences, sympy identities.
Numerical parts (marked 'numerical') illustrate the theorems. They are not part of the proof."""
import os, sys, time, random
os.environ.setdefault("OMP_NUM_THREADS", "1")
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.integrate import solve_ivp

T0 = time.time(); random.seed(20261223); mp.mp.dps = 60
RESULT = {}
def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f}s]", flush=True)
def info(s): print("   ", s, flush=True)

# ---------------------------------------------------------------- exact polynomial tools
# polynomials are lists of Fractions, lowest degree first
def trim(p):
    p = list(p)
    while p and p[-1] == 0: p.pop()
    return p
def ev(p, x):
    s = Fr(0)
    for c in reversed(p): s = s*x + c
    return s
def der(p): return [i*c for i, c in enumerate(p)][1:]
def mul(p, q):
    r = [Fr(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q): r[i+j] += a*b
    return r
def add(p, q, s=1):
    n = max(len(p), len(q)); p = p+[Fr(0)]*(n-len(p)); q = q+[Fr(0)]*(n-len(q))
    return [a+s*b for a, b in zip(p, q)]
def divmod_(p, q):
    p = trim(p); q = trim(q); out = [Fr(0)]*max(1, len(p)-len(q)+1)
    while len(p) >= len(q) and p:
        c = p[-1]/q[-1]; d = len(p)-len(q); out[d] = c
        p = trim(add(p, [Fr(0)]*d+[c*t for t in q], -1))
    return out, p
def sturm(p):
    s = [trim(p), trim(der(p))]
    while s[-1]:
        r = divmod_(s[-2], s[-1])[1]; s.append([-c for c in r])
    s.pop(); return s
def nroots(p, lo, hi):
    """number of distinct real roots in (lo, hi], p(lo), p(hi) nonzero required"""
    assert ev(p, lo) != 0 and ev(p, hi) != 0
    s = sturm(p)
    def var(x):
        v = [t for t in (ev(q, x) for q in s) if t != 0]
        return sum((a > 0) != (b > 0) for a, b in zip(v, v[1:]))
    return var(lo)-var(hi)
def isolate(p, lo, hi, width):
    """disjoint rational intervals of length <= width, one simple root each"""
    out, st = [], [(lo, hi)]
    while st:
        u, v = st.pop(); n = nroots(p, u, v)
        if n == 0: continue
        if n == 1 and v-u <= width: out.append((u, v)); continue
        w = (u+v)/2
        while ev(p, w) == 0: w += (v-u)/97
        st += [(u, w), (w, v)]
    return sorted(out)

# ---------------------------------------------------------------- claim 1: geometry
def rational_family(a, l):
    """all triples with orbit radius r0 = 1 and given a, l > 0 (rational)"""
    Lam = (2*a*l+l*l-3)/(l*l*(1+a*a/3)); A = 1+Lam*l*l/3; m = A/(l*l)
    al = Lam*a*a/3
    mu = [a*a, -2*m, 1-al, Fr(0), -Lam/3]
    return Lam, m, A, al, mu
def claim1():
    r, a, l, Lam, q = sp.symbols('r a l Lam q')
    A = 1+Lam*l**2/3; al = Lam*a**2/3; b = 1+al; L = l+a
    m = A/l**2                                              # r0 = 1
    mu = (r**2+a**2)*(1-Lam*r**2/3)-2*m*r
    F = (r**2-a*l)**2-l**2*mu
    lam_sol = sp.solve(sp.Eq(3*A, 2*a*l+(1-al)*l**2), Lam)[0]
    ok = sp.simplify((F-A*r*(r+2)*(r-1)**2).subs(Lam, lam_sol)) == 0
    # angular factorisation: (L-aq)^2 - l^2 q (b-al q) = (1-q)(L^2-(a^2+al l^2) q)
    ok &= sp.expand((L-a*q)**2-l**2*q*(b-al*q)-(1-q)*(L**2-(a**2+al*l**2)*q)) == 0
    # vertical frequency: L^2-a^2-al l^2 = 2 a l + (1-al) l^2 (= 3 A r0^2)
    ok &= sp.expand(L**2-a**2-al*l**2-(2*a*l+(1-al)*l**2)) == 0
    # Theta = (r0^2+a^2) l^2/X0 + a l = l r0^2 L/X0
    r0 = sp.symbols('r0'); X0 = r0**2-a*l
    ok &= sp.simplify((r0**2+a**2)*l**2/X0+a*l-l*r0**2*L/X0) == 0
    info(f"symbolic identities (factorisations, frequencies): {ok}")
    # exact test of the geometric statements and of condition (C) on random rational triples
    cnt = tried = 0
    while cnt < 150:
        tried += 1
        a_ = Fr(random.randint(1, 1200), 1000)
        if random.random() < .3: a_ = Fr(random.randint(970, 1010), 1000)
        l_ = Fr(random.randint(1, 4000), 1000)
        Lam_, m_, A_, al_, mu_ = rational_family(a_, l_)
        if Lam_ <= 0 or a_*l_ >= 1 or ev(mu_, Fr(1)) <= 0: continue
        B = 2+2*max(abs(c/mu_[-1]) for c in mu_)
        if any(ev(mu_, x) == 0 for x in (-B, Fr(0), B)) or nroots(mu_, -B, B) != 4: continue
        iv = isolate(mu_, Fr(0), B, Fr(1, 10**9))
        assert len(iv) == 3
        (c1, c2), (e1, e2), (k1, k2) = iv
        if not (e2 < 1 < k1): continue
        cnt += 1
        X = [-a_*l_, Fr(0), Fr(1)]
        F_ = add(mul(X, X), [l_*l_*c for c in mu_], -1)
        ok &= trim(F_) == trim(mul([Fr(0), 2*A_, A_], [Fr(1), Fr(-2), Fr(1)]))
        ok &= ev(X, c2) < 0 < ev(X, e1)                       # X(rC) < 0 < X(re)
        N = add(mul(der(F_), mu_), mul(F_, der(mu_)), -1)     # numerator of (F/mu)'
        q2, rem = divmod_(N, [Fr(-1), Fr(1)])
        ok &= not trim(rem) and nroots(q2, e2, k1) == 0 and ev(q2, Fr(1)) > 0
        ok &= 0 < al_ < 1
        # angular (C): (L-aq)^2/(q(b-al q)) strictly decreasing on (0,1]
        L_ = a_+l_; b_ = 1+al_
        n = [L_, -a_]; d = [Fr(0), b_, -al_]
        num = add(mul([2*c for c in der(n)], d), mul(n, der(d)), -1)
        ok &= nroots(num, Fr(1, 10**12), Fr(1)) == 0 and ev(num, Fr(1)) < 0
    info(f"exact Sturm tests on {cnt} random rational subextremal triples ({tried} tried): {ok}")
    # negative control: a potential with two extra critical points must be caught by the same test
    mu_bad = mul(mul([Fr(-1, 5), Fr(1)], [Fr(3), Fr(-1)]), mul([Fr(102, 100), Fr(-2), Fr(1)], [Fr(1), Fr(0), Fr(1)]))
    mu_bad = mul(mu_bad, [Fr(401, 100), Fr(-4), Fr(1)])
    F_bad = mul([Fr(0), Fr(2), Fr(1)], [Fr(1), Fr(-2), Fr(1)])
    N = add(mul(der(F_bad), mu_bad), mul(F_bad, der(mu_bad)), -1)
    q2 = divmod_(N, [Fr(-1), Fr(1)])[0]
    bad = nroots(q2, Fr(21, 100), Fr(299, 100)) > 0
    info(f"negative control (artificial mu with a second barrier is detected): {bad}")
    return ok and bad

# ---------------------------------------------------------------- claim 2: inequality
def triple_from_roots(rC, re, rc):
    rm = -(rC+re+rc); R = [rm, rC, re, rc]
    e2 = sum(R[i]*R[j] for i in range(4) for j in range(i)); e4 = rm*rC*re*rc
    e3 = sum(e4/t for t in R)
    L3 = (-e2-mp.sqrt(e2*e2-4*e4))/(2*e4)          # positive root of e4 L^2 + e2 L + 1 = 0
    if L3 < 0: L3 = (-e2+mp.sqrt(e2*e2-4*e4))/(2*e4)
    return 3*L3, -L3*e3/2, mp.sqrt(-L3*e4)
def orbit(Lam, m, a, re, rc):
    mu = lambda r: (r*r+a*a)*(1-Lam*r*r/3)-2*m*r
    dmu = lambda r: 2*r*(1-Lam*a*a/3)-4*Lam*r**3/3-2*m
    f = lambda r: 4*mu(r)*(a+mp.sqrt(mu(r)))-r*mp.sqrt(mu(r))*dmu(r)     # sign of l'(r)
    lo, hi = re, rc
    lo += (rc-re)*mp.mpf(10)**-40; hi -= (rc-re)*mp.mpf(10)**-40
    assert f(lo) < 0 < f(hi)
    for _ in range(190):
        c = (lo+hi)/2
        if f(c) < 0: lo = c
        else: hi = c
    r0 = (lo+hi)/2; l = r0*r0/(a+mp.sqrt(mu(r0)))
    return r0, l, mu, dmu
def exponents(rC, re, rc):
    Lam, m, a = triple_from_roots(rC, re, rc)
    r0, l, mu, dmu = orbit(Lam, m, a, re, rc)
    b = 1+Lam*a*a/3; L = l+a; A = 1+Lam*l*l/3
    lam = mp.sqrt(3*A)*(r0*r0-a*l)/(b*r0*l*L)
    kap = abs(dmu(rC))/(2*b*(rC*rC+a*a))
    return dict(Lam=Lam, m=m, a=a, r0=r0, l=l, L=L, A=A, b=b, lam=lam, kap=kap, mu=mu, dmu=dmu)
def claim2():
    w, v, q, x = sp.symbols('w v q x'); r3 = sp.sqrt(3)
    c = (w+1/w)/2; s = (1/w-w)/2; D = 2-c
    ok = sp.simplify(c**2-s**2-1) == 0
    # G(v) = (s/D)(W - sqrt3 (1-y) y) with y = 1 - D v, v = c - q s, x = c-1
    xx = c-1; g = (1-xx)*s; qq = (c-v)/s
    W = 2*xx*g+qq*(1-xx)*(1-2*xx-2*xx**2); y = xx**2+qq*g
    ok &= sp.simplify(y-(1-D*v)) == 0
    G = D+v*(2*c**2-2*c-1)-r3*s*v*(1-D*v)
    ok &= sp.simplify(s/D*(W-r3*(1-y)*y)-G) == 0
    E = -sp.diff(G, v).subs(v, w)
    A1 = -w**4+2*w**3+2*w-1; B1 = -w*(w-1)*(w+1)*(w**2-4*w+2)
    ok &= sp.simplify(2*w**2*E-(A1+r3*B1)) == 0
    P8 = 3*w**8-12*w**7+2*w**6+24*w**5-15*w**4-8*w**3+9*w**2-1
    ok &= sp.expand(A1**2-3*B1**2+(w**2-4*w+1)*P8) == 0
    A2 = 2*(w-2)*(w-1)*(w+1); B2 = (w-3)*(w-1)**2*(w+1)
    ok &= sp.simplify(4*G.subs(v, w)-(A2+r3*B2)) == 0
    ok &= sp.expand(A2**2-3*B2**2+(w-1)**2*(w+1)**2*(w**2-4*w+1)*(3*w**2-12*w+11)) == 0
    info(f"polynomial identities of Section 3: {ok}")
    P = lambda e: [Fr(int(t)) for t in reversed(sp.Poly(sp.expand(e), w).all_coeffs())]
    a1, p8 = P(A1), P(P8); lo, hi = Fr(267, 1000), Fr(1)      # 2-sqrt3 = 0.26795 > lo
    ok &= nroots(a1, lo, hi) == 1 and ev(a1, Fr(43, 100)) < 0 < ev(a1, Fr(44, 100))
    ok &= nroots(p8, lo, hi) == 1 and ev(p8, Fr(49, 100)) < 0 < ev(p8, Fr(1, 2))
    ok &= ev(a1, hi) > 0 and ev(p8, hi) > 0 and ev(a1, lo) < 0 and ev(p8, lo) < 0
    info(f"Sturm root counts for A1 and P8 on [0.267, 1]: {ok}")
    worst = mp.mpf(0); worst_bad = mp.mpf(0); N = 1500
    for i in range(N):
        e1 = mp.mpf(10)**(-random.uniform(-1.5, 9)); e2 = mp.mpf(10)**(-random.uniform(-2, 6))
        d = exponents(mp.mpf(1), 1+e1, 1+e1+e2)
        ratio = d['lam']/d['kap']; worst = max(worst, ratio)
        worst_bad = max(worst_bad, ratio/mp.mpf('0.999'))
        ok &= d['m'] > 0 and d['lam'] > 0 and ratio < 1
    info(f"{N} random triples, 60 digits: max lambda/kappa_- = 1 - {mp.nstr(1-worst, 3)}")
    bad = worst_bad > 1
    info(f"negative control (lambda < 0.999 kappa_- is violated): {bad}")
    return ok and bad

# ---------------------------------------------------------------- claim 3: separation and conjugation
def claim3():
    t, r, y, p, a, Lam, m, om, k = sp.symbols('t r y p a Lam m omega k')
    R0, R1, R2, S0, S1, S2 = sp.symbols('R0 R1 R2 S0 S1 S2')
    b = 1+Lam*a**2/3; c = 1+Lam*a**2*y**2/3; q = 1-y**2; rho2 = r**2+a**2*y**2
    mu = (r**2+a**2)*(1-Lam*r**2/3)-2*m*r
    e1 = sp.Matrix([1, 0, 0, -a*q]); e2 = sp.Matrix([-a, 0, 0, r**2+a**2])      # dt - a q dphi, ...
    gm = -mu/(b**2*rho2)*e1*e1.T+c*q/(b**2*rho2)*e2*e2.T
    gm[1, 1] += rho2/mu; gm[2, 2] += rho2/(c*q)
    # claimed inverse
    v1 = sp.Matrix([r**2+a**2, 0, 0, a]); v2 = sp.Matrix([a*q, 0, 0, 1])
    gi = -b**2/(mu*rho2)*v1*v1.T+b**2/(c*q*rho2)*v2*v2.T
    gi[1, 1] += mu/rho2; gi[2, 2] += c*q/rho2
    ok = sp.simplify(gm*gi-sp.eye(4)) == sp.zeros(4, 4)
    ok &= sp.simplify(gm.det()+rho2**2/b**4) == 0
    # rho2 Box psi / (e^{..}) for psi = exp(-i om t + i k phi) R(r) S(y), sqrt|g| = rho2/b^2
    xi = sp.Matrix([-sp.I*om, 0, 0, sp.I*k])
    ang_rad = sp.simplify(rho2*(xi.T*gi*xi)[0])
    PP = (r**2+a**2)*om-a*k
    ok &= sp.simplify(ang_rad-(b**2*PP**2/mu-b**2*(k-a*om*q)**2/(c*q))) == 0
    info(f"metric inverse, determinant and separated potentials (symbolic): {ok}")
    # conjugated equations at random points with random jets, 60 digits
    good = True; ctrl = False
    for it in range(20):
        e1_ = mp.mpf(10)**(-random.uniform(0, 3)); e2_ = mp.mpf(10)**(-random.uniform(-1, 2))
        d = exponents(mp.mpf(1), 1+e1_, 1+e1_+e2_); re, rc = 1+e1_, 1+e1_+e2_
        a_, l, L, A, b_, r0, Lm = (d[n] for n in ('a', 'l', 'L', 'A', 'b', 'r0', 'Lam')); al = Lm*a_*a_/3
        kk = mp.mpf(random.randint(1, 50)); de = mp.mpc(random.gauss(0, 1), random.gauss(0, 1)); ta = mp.mpc(random.gauss(0, 1), random.gauss(0, 1))
        om_ = kk/L+de; K = kk**2*b_**2*l**2/L**2+kk*ta
        x = re+(rc-re)*mp.mpf(random.random()); mu_, dm = d['mu'](x), d['dmu'](x)
        J = 2*(x-re)/(rc-re)-1; h2 = x*x+a_*a_; X = x*x-a_*l
        sF = (x-r0)*mp.sqrt(A*x*(x+2*r0)); F1 = A*((2*x+2*r0)*(x-r0)**2+2*x*(x+2*r0)*(x-r0)); dsF = F1/(2*sF)
        Q = kk*b_/L*sF+b_*de*h2*J; dQ = kk*b_/L*dsF+b_*de*(2*x*J+2*h2/(rc-re))
        v0, v1_, v2_ = (mp.mpc(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(3))
        # R = e^{i psi} v, psi' = Q/mu
        ps1 = Q/mu_; ps2 = dQ/mu_-Q*dm/mu_**2
        Rr1 = v1_+1j*ps1*v0; Rr2 = v2_+2j*ps1*v1_+(1j*ps2-ps1**2)*v0
        P = h2*om_-a_*kk
        lhs = mu_*Rr2+dm*Rr1+(b_**2*P**2/mu_-K)*v0
        E = (b_/L*dsF/2-1j*b_**2*de*h2*(X-sF*J)/(L*mu_)+1j*ta/2)
        G0 = b_*de*(2*x*J+2*h2/(rc-re))/2-0.5j*b_**2*de**2*h2**2*(1-J*J)/mu_
        rhs = 2j*kk*(b_/L*sF*v1_+E*v0+(-0.5j*(mu_*v2_+dm*v1_)+b_*de*h2*J*v1_+G0*v0)/kk)
        good &= abs(lhs-rhs) < mp.mpf(10)**-35*(1+abs(lhs)+kk**2*abs(b_**2*P**2/mu_)+abs(K))
        ctrl |= abs(lhs-rhs+2j*kk*v0*0.01) > mp.mpf(10)**-35*(1+abs(lhs)+kk**2*abs(b_**2*P**2/mu_)+abs(K))
        # angular
        yy = mp.mpf(random.uniform(-1, 1)); q_ = 1-yy*yy; c_ = 1+al*yy*yy
        B2 = L*L-(a_*a_+al*l*l)*q_; Va = b_/L*yy*mp.sqrt(B2)
        dVa = b_/L*(mp.sqrt(B2)+yy*(a_*a_+al*l*l)*yy/mp.sqrt(B2)); cq = c_*q_; dcq = 2*al*yy*q_-2*yy*c_
        f1 = -kk*Va/cq; f2 = -kk*(dVa/cq-Va*dcq/cq**2)
        Sy1 = v1_+f1*v0; Sy2 = v2_+2*f1*v1_+(f2+f1*f1)*v0
        lhs = cq*Sy2+dcq*Sy1-b_**2*(kk-a_*om_*q_)**2/cq*v0+K*v0
        Ea = dVa/2-b_**2*a_*de*(1-a_*q_/L)/c_-ta/2
        rhs = -2*kk*(Va*v1_+Ea*v0+(-0.5*(cq*v2_+dcq*v1_)+0.5*b_**2*a_**2*de**2*q_/c_*v0)/kk)
        good &= abs(lhs-rhs) < mp.mpf(10)**-35*(1+abs(lhs)+kk**2*100/cq+abs(K))
        # the two symbols at the equatorial orbit vanish exactly at the predicted frequency
        la0 = b_/L*mp.sqrt(3*A)*r0; X0 = r0*r0-a_*l; mu0 = d['mu'](r0)
        for j in range(3):
            for i in range(3):
                de0 = d['lam']*((i+mp.mpf(1)/2)-1j*(j+mp.mpf(1)/2)); ta0 = la0*(1+2*i)-2*a_*b_**2*l*de0/L
                er = (la0/2-1j*b_**2*de0*(r0*r0+a_*a_)*X0/(L*mu0)+1j*ta0/2)/la0
                ea = (la0/2-b_**2*a_*de0*l/L-ta0/2)/la0
                good &= abs(er+j) < mp.mpf(10)**-30 and abs(ea+i) < mp.mpf(10)**-30
    info(f"conjugated radial and angular equations, symbols e_r, e_a (60 digits, 20 random cases): {good}")
    info(f"negative control (shifted zeroth order term is detected): {ctrl}")
    return ok and good and ctrl

# ---------------------------------------------------------------- collocation tools (numerical)
def cheb(N):
    """second kind nodes on [-1,1], differentiation matrix"""
    j = np.arange(N); x = -np.cos(np.pi*j/(N-1)); w = (-1.)**j; w[0] *= .5; w[-1] *= .5
    dX = x[:, None]-x[None, :]+np.eye(N); Dm = (w[None, :]/w[:, None])/dX
    Dm -= np.diag(np.diag(Dm)); Dm -= np.diag(Dm.sum(1)); return x, Dm
def interp_row(x, x0):
    N = len(x); w = (-1.)**np.arange(N); w[0] *= .5; w[-1] *= .5
    t = w/(x0-x); return t/t.sum()

# ---------------------------------------------------------------- claim 4: the transport theorem on model data
def claim4():
    z0, z1, N, n = -.8, 1.1, 90, 4
    x, D = cheb(N); z = z0+(z1-z0)*(x+1)/2; D = D*2/(z1-z0); I = np.eye(N)
    m = (z-z0)*(z1-z)*(1+.3*z); dm = (z1-z)*(1+.3*z)-(z-z0)*(1+.3*z)+.3*(z-z0)*(z1-z)
    okC = np.all(2*m-z*dm > 0)
    T = [interp_row(z, 1e-9)]
    for i in range(1, n): T.append(T[-1]@D/i)               # Taylor coefficients at 0
    T = np.array(T); ok = okC; ctrl = False
    for zeta, Bf in ((1j, (1.2-1.7j)*np.cos(z)+.4j*z), (1., .7*np.exp(z)+(.5+1j)*m)):
        for e in (0., .13-.21j):
            errs = []
            for h in (1/40, 1/80, 1/160, 1/320):
                Lm = np.diag(z+h*Bf)@D+e*I+h*(-(zeta/2)*np.diag(m)@D@D+np.diag((.3+.8j)*np.sin(2*z)))
                V = np.vander(z, n, increasing=True)
                big = np.block([[Lm, -V], [T, np.zeros((n, n))]]).astype(complex)
                rhs = np.vstack([np.zeros((N, n)), np.eye(n)])
                M = np.linalg.solve(big, rhs)[N:]             # Taylor polynomial p -> q
                errs.append(np.abs(M-np.diag(e+np.arange(n))).max()/h)
                ctrl |= np.abs(M-np.diag(e+.1+np.arange(n))).max()/h > 20
            ok &= max(errs) < 20 and abs(errs[-1]/errs[-2]-1) < .2
            info(f"zeta={zeta}, e={e}: |M_h - diag(e+j)|/h = {['%.3f' % t for t in errs]} for h = 1/40 .. 1/320")
    info(f"negative control (shifted diagonal is rejected): {ctrl}")
    return ok and ctrl

# ---------------------------------------------------------------- claims 5, 6: exact modes (numerical)
def fl(d): return {k_: (float(v) if not callable(v) else v) for k_, v in d.items()}
class Modes:
    """bordered-determinant Newton for the two conjugated equations, unknowns (delta, tau)"""
    def __init__(s, rC, re, rc, N):
        d = exponents(mp.mpf(rC), mp.mpf(re), mp.mpf(rc)); f = fl({k_: v for k_, v in d.items() if k_ not in ('mu', 'dmu')})
        s.__dict__.update(f); s.rC, s.re, s.rc = map(float, (rC, re, rc)); s.al = s.Lam*s.a**2/3
        a, l, L, A, b, r0 = s.a, s.l, s.L, s.A, s.b, s.r0
        x, D = cheb(N); TT = (s.rc-s.re)/(s.rc-s.rC); t = TT*(1+x)/2      # Moebius map, resolves r = re
        r = (s.re-t*s.rC)/(1-t); s.Dr = np.diag((s.re-s.rC)/(r-s.rC)**2*2/TT)@D
        rm = -(s.rC+s.re+s.rc); s.r = r
        s.mu_ = -(s.Lam/3)*(r-rm)*(r-s.rC)*(r-s.re)*(r-s.rc)
        s.dmu_ = 2*r*(1-s.al)-4*s.Lam*r**3/3-2*s.m
        S = np.sqrt(A*r*(r+2*r0)); s.sF = (r-r0)*S; s.dsF = S+(r-r0)*A*(r+r0)/S
        s.J = 2*(r-s.re)/(s.rc-s.re)-1; s.h2 = r*r+a*a; X = r*r-a*l
        with np.errstate(all='ignore'):
            s.w1 = s.h2*(X-s.sF*s.J)/s.mu_; s.w2 = s.h2**2*(1-s.J**2)/s.mu_
        for i, rr, x_ in ((0, s.re, -1), (-1, s.rc, 1)):       # l'Hospital at the horizons
            dm = 2*rr*(1-s.al)-4*s.Lam*rr**3/3-2*s.m; H = rr*rr+a*a; dJ = 2/(s.rc-s.re)
            s.w1[i] = H*(2*rr-s.dsF[i]*s.J[i]-s.sF[i]*dJ)/dm; s.w2[i] = H*H*(-2*s.J[i]*dJ)/dm
        y, Dy = cheb(N); s.y, s.Dy = y, Dy; q = 1-y*y; c = 1+s.al*y*y; s.cq = c*q
        s.dcq = 2*s.al*y*q-2*y*c; kap = a*a+s.al*l*l; B = np.sqrt(L*L-kap*q)
        s.Va = b/L*y*B; s.dVa = b/L*(B+kap*y*y/B); s.fa = b*b*a*(1-a*q/L)/c; s.ga = .5*b*b*a*a*q/c
        s.la0 = b/L*np.sqrt(3*A)*r0; s.N = N
    def ops(s, k, de, ta):
        b, L = s.b, s.L; I = np.eye(s.N)
        Q1 = b*s.h2*s.J; dQ1 = b*(2*s.r*s.J+2*s.h2/(s.rc-s.re))
        E = .5*b/L*s.dsF-1j*b*b*de*s.w1/L+.5j*ta; G = .5*de*dQ1-.5j*b*b*de*de*s.w2
        Rm = np.diag(b/L*s.sF+de*Q1/k)@s.Dr+np.diag(E+G/k)-.5j/k*(np.diag(s.mu_)@[email redacted]+np.diag(s.dmu_)@s.Dr)
        Am = np.diag(s.Va)@s.Dy+np.diag(.5*s.dVa-de*s.fa-ta/2+s.ga*de*de/k)-.5/k*(np.diag(s.cq)@[email redacted]+np.diag(s.dcq)@s.Dy)
        return Rm/s.la0, Am/s.la0
    def solve(s, k, j=0, i=0):
        de = s.lam*((i+.5)-1j*(j+.5)); ta = s.la0*(1+2*i)-2*s.a*s.b**2*s.l*de/s.L
        near = lambda M: (lambda e: e[np.argmin(abs(e))])(np.linalg.eigvals(M))
        f = lambda z: np.array([near(M) for M in s.ops(k, z[0], z[1])])
        u = np.array([de, ta], complex); res = 1
        for _ in range(12):
            F0 = f(u); res = abs(F0).max()
            if res < 1e-12: break
            J = np.zeros((2, 2), complex)
            for c_ in range(2):
                st = 1e-6*(s.lam if c_ == 0 else s.la0); up = u.copy(); up[c_] += st; J[:, c_] = (f(up)-F0)/st
            du = np.linalg.solve(J, F0); u = u-du
            if abs(du).max() < 1e-13*abs(u).max(): break
        return u[0], u[1], res
def direct_mismatch(M, k, om, K):
    """independent test: integrates the ORIGINAL separated equations from Frobenius data at the four
    singular points and returns the normalised Wronskians (radial in the t_*, phi_* gauge, angular)"""
    a, b, Lam, m, re, rc = M.a, M.b, M.Lam, M.m, M.re, M.rc
    mu = lambda r: (r*r+a*a)*(1-Lam*r*r/3)-2*m*r; dmu = lambda r: 2*r*(1-M.al)-4*Lam*r**3/3-2*m
    J = lambda r: 2*(r-re)/(rc-re)-1; dJ = 2/(rc-re); P = lambda r: (r*r+a*a)*om-a*k
    Q = lambda r: b*J(r)*P(r); dQ = lambda r: b*(dJ*P(r)+J(r)*2*r*om)
    def rad(r, u):   # (mu u')' + 2iQu' + iQ'u + b^2P^2(1-J^2)/mu u - K u = 0
        return [u[1], -((dmu(r)+2j*Q(r))*u[1]+(1j*dQ(r)+b*b*P(r)**2*(1-J(r)**2)/mu(r)-K)*u[0])/mu(r)]
    out = []; ends = []
    for r_, sg in ((re, 1), (rc, -1)):
        ep = sg*1e-7*(rc-re); w = -2*J(r_)*dJ/dmu(r_)
        u1 = -(1j*dQ(r_)+b*b*P(r_)**2*w-K)/(dmu(r_)+2j*Q(r_))
        s_ = solve_ivp(rad, (r_+ep, M.r0), [1+u1*ep+0j, u1+0j], method='DOP853', rtol=1e-12, atol=1e-14); ends.append(s_.y[:, -1])
    (p, dp), (g, dg) = ends; sc = (rc-re)/np.sqrt(k)
    out.append(abs(p*dg-g*dp)*sc/(np.hypot(abs(p), sc*abs(dp))*np.hypot(abs(g), sc*abs(dg))))
    al = M.al                                    # angular, x = 1 - y, S = (1-y^2)^{k/2} T, S even
    def ang(y, T):
        q = 1-y*y; c = 1+al*y*y; p2 = q*c; dp2 = -2*y*c+2*al*y*q
        pot = K-b*b*(k-a*om*q)**2/(c*q)
        lnp = -k*y/q; lnpp = -k*(1+y*y)/q**2+k*k*y*y/q**2     # S = q^{k/2} T
        return [T[1], -((dp2+2*p2*lnp)*T[1]+(p2*lnpp+dp2*lnp+pot)*T[0])/p2]
    ep = 1e-6; y1 = 1-ep
    # regular solution at y = 1: coefficient balance of the equation there
    q = 1-y1*y1; c = 1+al*y1*y1; p2 = q*c; dp2 = -2*y1*c+2*al*y1*q
    lnp = -k*y1/q; lnpp = -k*(1+y1*y1)/q**2+k*k*y1*y1/q**2
    T1 = -(p2*lnpp+dp2*lnp+K-b*b*(k-a*om*q)**2/(c*q))/(dp2+2*p2*lnp)
    s_ = solve_ivp(ang, (y1, 0), [1+0j, T1+0j], method='DOP853', rtol=1e-12, atol=1e-14); T, dT = s_.y[:, -1]
    out.append(abs(dT)/np.sqrt(k)/np.hypot(abs(T), abs(dT)/np.sqrt(k)))
    return out
def claim5():
    ok = True
    for tr in ((1, 2, 6), (1, 1.2, 3), (1, 1.05, 2)):
        M = Modes(*tr, 60)
        for (j, i) in ((0, 0), (0, 1), (1, 0), (2, 1)):
            row = []
            for k in (20, 40, 80, 160):
                de, ta, res = M.solve(k, j, i)
                row.append(k*abs(de/M.lam-((i+.5)-1j*(j+.5)))); ok &= res < 1e-7
            ok &= max(row) < 30 and row[-1] < 1.2*row[-2]
            info(f"(rC,re,rc)={tr} (j,j')=({j},{i}): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = {['%.3f' % t for t in row]} for k=20..160")
    M = Modes(1, 1.2, 3, 60); k = 6; de, ta, _ = M.solve(k); om = k/M.L+de; K = k*k*(M.b*M.l/M.L)**2+k*ta
    good = direct_mismatch(M, k, om, K); bad = direct_mismatch(M, k, om+.3*M.lam, K)
    info(f"direct integration of the original equations at k=6: Wronskians {good[0]:.1e}, {good[1]:.1e}, control at a wrong frequency {bad[0]:.1e}, {bad[1]:.1e}")
    return ok and max(good) < 1e-5 and min(bad) > 1e-3
def claim6():
    ok = True; worst = 0; rows = 0; tight = None
    lst = [(1, 1+10**random.uniform(-1.7, .8), None) for _ in range(12)]+[(1, 1.02, 30), (1, 1.01, 1.02), (1, 1.05, 200)]
    for rC, re, rc in lst:
        if rc is None: rc = re*(1+10**random.uniform(-1, 1.2))
        ex = exponents(mp.mpf(rC), mp.mpf(re), mp.mpf(rc)); gap = float(1-ex['lam']/ex['kap'])
        found = None
        for k in (40, 80, 160):
            be = []
            for N in (70, 90):
                M = Modes(rC, re, rc, N); de, ta, res = M.solve(k); be.append(-de.imag/M.kap)
            if abs(be[0]-be[1]) < .05*gap and 0 < be[1] < .5: found = (k, be); break
        rows += 1; ok &= found is not None
        if found is None: info(f"no resolved mode for {(rC, re, rc)}: {be}, gap {gap:.2e}"); continue
        if found[1][1] > worst: worst = found[1][1]; tight = (re, rc, found[0])
        info(f"re/rC={re:.4f} rc/rC={rc:.3f} Lambda m^2={float(ex['Lam']*ex['m']**2):.4f} a/m={float(ex['a']/ex['m']):.4f} k={found[0]}: "
             f"-Im sigma/kappa_- = {found[1][1]:.7f} (eikonal {float(ex['lam']/ex['kap'])/2:.7f})")
    info(f"{rows} geometries, largest ratio found {worst:.6f} < 1/2 at (re, rc, k) = {tight}")
    # negative control: the overtone j = 1 near extremality is not in the strip
    M = Modes(1, 1.05, 2, 60); de, _, _ = M.solve(40, 1, 0); bad = -de.imag/M.kap > .5
    info(f"negative control (first overtone at (1,1.05,2) lies outside the strip): {bad}")
    return ok and bad

if __name__ == "__main__":
    print("python", sys.version.split()[0], "numpy", np.__version__, "sympy", sp.__version__, "mpmath", mp.__version__)
    report(1, claim1(), "equatorial orbit, factorised potentials, single-barrier condition (C)")
    report(2, claim2(), "lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)")
    report(3, claim3(), "separation, conjugated equations, symbols e_r and e_a")
    report(4, claim4(), "transport theorem on model data (numerical illustration of a proved theorem)")
    report(5, claim5(), "lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)")
    report(6, claim6(), "a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)")
    allok = all(RESULT.values()); print("ALL CLAIMS PASS" if allok else "SOME CLAIM FAILED"); sys.exit(0 if allok else 1)
E
cd out && time python3 -I verify.py > check_output.txt 2>&1; tail -75 check_output.txt | cut -c1-230
````

### TOOL RESULT  2026-12-23T22:10:23

````
Wed Dec 23 22:10:04 UTC 2026

real	0m19.436s
user	0m19.205s
sys	0m0.200s
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
    symbolic identities (factorisations, frequencies): True
    exact Sturm tests on 150 random rational subextremal triples (1017 tried): True
    negative control (artificial mu with a second barrier is detected): True
CLAIM 1: PASS  equatorial orbit, factorised potentials, single-barrier condition (C)  [6s]
    polynomial identities of Section 3: True
    Sturm root counts for A1 and P8 on [0.267, 1]: True
Traceback (most recent call last):
  File "/WORK/PC-9005749/out/verify.py", line 414, in <module>
    report(2, claim2(), "lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)")
              ^^^^^^^^
  File "/WORK/PC-9005749/out/verify.py", line 188, in claim2
    d = exponents(mp.mpf(1), 1+e1, 1+e1+e2)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9005749/out/verify.py", line 155, in exponents
    r0, l, mu, dmu = orbit(Lam, m, a, re, rc)
                     ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-9005749/out/verify.py", line 146, in orbit
    assert f(lo) < 0 < f(hi)
           ^^^^^^^^^^^^^^^^^
TypeError: '<' not supported between instances of 'mpc' and 'int'
````

### TOOL CALL Bash  2026-12-23T22:10:39

````
command:
cd /WORK/PC-9005749/out
cat > ../scripts/patch1.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep("def orbit(Lam, m, a, re, rc):\n    mu = lambda r: (r*r+a*a)*(1-Lam*r*r/3)-2*m*r\n    dmu = lambda r: 2*r*(1-Lam*a*a/3)-4*Lam*r**3/3-2*m\n",
"""def orbit(Lam, m, a, rC, re, rc):
    # factorised form of mu, no cancellation near the roots
    rm = -(rC+re+rc); R = (rm, rC, re, rc)
    mu = lambda r: -Lam/3*(r-rm)*(r-rC)*(r-re)*(r-rc)
    dmu = lambda r: -Lam/3*sum(mp.fprod(r-R[j] for j in range(4) if j != i) for i in range(4))
""")
rep("orbit(Lam, m, a, re, rc)\n    b =","orbit(Lam, m, a, rC, re, rc)\n    b =")
i=t.index('if __name__ == "__main__":')
t=t[:i]+'''CLAIMS = {1: (claim1, "equatorial orbit, factorised potentials, single-barrier condition (C)"),
          2: (claim2, "lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)"),
          3: (claim3, "separation, conjugated equations, symbols e_r and e_a"),
          4: (claim4, "transport theorem on model data (numerical illustration of a proved theorem)"),
          5: (claim5, "lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)"),
          6: (claim6, "a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)")}

if __name__ == "__main__":
    # without arguments every claim is checked. "verify.py 2 5" checks only claims 2 and 5.
    which = [int(s) for s in sys.argv[1:]] or sorted(CLAIMS)
    print("python", sys.version.split()[0], "numpy", np.__version__, "sympy", sp.__version__, "mpmath", mp.__version__)
    for n in which:
        random.seed(20261223+n)
        report(n, CLAIMS[n][0](), CLAIMS[n][1])
    allok = all(RESULT.values())
    print(("ALL CLAIMS PASS" if len(which) == len(CLAIMS) else "SELECTED CLAIMS PASS") if allok else "SOME CLAIM FAILED")
    sys.exit(0 if allok else 1)
'''
open(p,'w').write(t)
E
python3 -I ../scripts/patch1.py verify.py
for c in 2 3 4 5 6; do OMP_NUM_THREADS=1 timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1 & done; time wait
for c in 2 3 4 5 6; do echo "== $c"; tail -22 ../runs/c$c.log | cut -c1-250; done
````

### TOOL RESULT  2026-12-23T22:11:46

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1
[5]+  Exit 1                  OMP_NUM_THREADS=1 timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1

real	1m7.134s
user	1m39.063s
sys	0m0.776s
== 2
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
    polynomial identities of Section 3: True
    Sturm root counts for A1 and P8 on [0.267, 1]: True
    1500 random triples, 60 digits: max lambda/kappa_- = 1 - 1.35e-9
    negative control (lambda < 0.999 kappa_- is violated): True
CLAIM 2: PASS  lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)  [24s]
SELECTED CLAIMS PASS
== 3
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
    metric inverse, determinant and separated potentials (symbolic): True
    conjugated radial and angular equations, symbols e_r, e_a (60 digits, 20 random cases): True
    negative control (shifted zeroth order term is detected): True
CLAIM 3: PASS  separation, conjugated equations, symbols e_r and e_a  [4s]
SELECTED CLAIMS PASS
== 4
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
    zeta=1j, e=0.0: |M_h - diag(e+j)|/h = ['7.637', '7.664', '7.676', '7.682'] for h = 1/40 .. 1/320
    zeta=1j, e=(0.13-0.21j): |M_h - diag(e+j)|/h = ['7.647', '7.669', '7.678', '7.683'] for h = 1/40 .. 1/320
    zeta=1.0, e=0.0: |M_h - diag(e+j)|/h = ['5.872', '5.897', '5.910', '5.916'] for h = 1/40 .. 1/320
    zeta=1.0, e=(0.13-0.21j): |M_h - diag(e+j)|/h = ['5.875', '5.898', '5.911', '5.917'] for h = 1/40 .. 1/320
    negative control (shifted diagonal is rejected): True
CLAIM 4: PASS  transport theorem on model data (numerical illustration of a proved theorem)  [0s]
SELECTED CLAIMS PASS
== 5
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
    (rC,re,rc)=(1, 2, 6) (j,j')=(0,0): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['0.123', '0.125', '0.126', '0.127'] for k=20..160
    (rC,re,rc)=(1, 2, 6) (j,j')=(0,1): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['1.099', '1.120', '1.131', '1.136'] for k=20..160
    (rC,re,rc)=(1, 2, 6) (j,j')=(1,0): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['0.109', '0.111', '0.112', '0.112'] for k=20..160
    (rC,re,rc)=(1, 2, 6) (j,j')=(2,1): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['1.056', '1.077', '1.088', '1.094'] for k=20..160
    (rC,re,rc)=(1, 1.2, 3) (j,j')=(0,0): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['0.195', '0.198', '0.199', '0.200'] for k=20..160
    (rC,re,rc)=(1, 1.2, 3) (j,j')=(0,1): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['1.861', '1.859', '1.860', '1.860'] for k=20..160
    (rC,re,rc)=(1, 1.2, 3) (j,j')=(1,0): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['0.195', '0.197', '0.198', '0.199'] for k=20..160
    (rC,re,rc)=(1, 1.2, 3) (j,j')=(2,1): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['1.858', '1.856', '1.857', '1.858'] for k=20..160
    (rC,re,rc)=(1, 1.05, 2) (j,j')=(0,0): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['0.175', '0.177', '0.179', '0.179'] for k=20..160
    (rC,re,rc)=(1, 1.05, 2) (j,j')=(0,1): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['1.855', '1.850', '1.849', '1.849'] for k=20..160
    (rC,re,rc)=(1, 1.05, 2) (j,j')=(1,0): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['0.175', '0.177', '0.179', '0.179'] for k=20..160
    (rC,re,rc)=(1, 1.05, 2) (j,j')=(2,1): k*|(sigma-k/L)/lambda - (j'+1/2) + i(j+1/2)| = ['1.855', '1.850', '1.849', '1.849'] for k=20..160
    direct integration of the original equations at k=6: Wronskians 9.5e-10, 1.4e-14, control at a wrong frequency 8.8e-03, 7.6e-03
CLAIM 5: PASS  lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)  [
[... 2095 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:11:56

````
command:
cd /WORK/PC-9005749/out
cat > ../scripts/probe200.py <<'E'
import sys, importlib.util
s=importlib.util.spec_from_file_location("v",sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
rc=float(sys.argv[2])
for k in (10,20,40,80):
    o=[]
    for N in (50,70,90,120):
        M=v.Modes(1,1.05,rc,N); de,ta,res=M.solve(k); o.append('%.6f(%.0e)'%(-de.imag/M.kap,res))
    print(rc,k,*o,'eik %.6f'%(M.lam/2/M.kap))
E
for rc in 40 100 200; do OMP_NUM_THREADS=1 timeout 60 python3 -I ../scripts/probe200.py verify.py $rc > ../runs/p$rc.log 2>&1 & done; wait; cat ../runs/p{40,100,200}.log
````

### TOOL RESULT  2026-12-23T22:11:59

````
[1]   Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I ../scripts/probe200.py verify.py $rc > ../runs/p$rc.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I ../scripts/probe200.py verify.py $rc > ../runs/p$rc.log 2>&1
[3]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I ../scripts/probe200.py verify.py $rc > ../runs/p$rc.log 2>&1
40.0 10 0.474028(5e-14) 0.473278(6e-14) 0.473385(7e-14) 0.473320(4e-13) eik 0.473208
40.0 20 0.472750(1e-14) 0.473378(2e-14) 0.473285(9e-14) 0.473230(1e-13) eik 0.473208
40.0 40 0.472906(5e-14) 0.473156(4e-14) 0.473226(1e-13) 0.473219(2e-13) eik 0.473208
40.0 80 0.473546(7e-14) 0.473227(2e-14) 0.473234(3e-14) 0.473207(7e-14) eik 0.473208
100.0 10 0.482436(1e-14) 0.474753(7e-14) 0.476439(1e-13) 0.472657(2e-13) eik 0.473273
100.0 20 0.467909(9e-15) 0.477070(4e-14) 0.474873(5e-14) 0.472538(6e-14) eik 0.473273
100.0 40 0.471879(3e-14) 0.470951(3e-13) 0.474484(5e-14) 0.473566(1e-13) eik 0.473273
100.0 80 0.476963(1e-13) 0.472239(4e-14) 0.474012(6e-14) 0.473242(3e-14) eik 0.473273
200.0 10 0.493022(3e-14) 0.444518(9e-14) 0.489333(2e-13) 0.449297(1e-13) eik 0.473283
200.0 20 0.450972(6e-15) 0.500875(6e-14) 0.515919(2e-13) 0.455863(9e-14) eik 0.473283
200.0 40 0.456038(3e-14) 0.455976(2e-14) 0.482328(2e-13) 0.484871(1e-13) eik 0.473283
200.0 80 0.495000(9e-14) 0.468209(2e-14) 0.492496(4e-14) 0.468166(6e-14) eik 0.473283
````

### TOOL CALL Bash  2026-12-23T22:13:01

````
command:
cd /WORK/PC-9005749/out
cat > ../scripts/patch2.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
rep("(1, 1.05, 200)]","(1, 1.05, 40)]   # rc/rC = 200 is not resolved in double precision")
rep("M = Modes(*tr, 60)","M = Modes(*tr, 50)")
rep("for k in (20, 40, 80, 160):\n                de","for k in (20, 40, 80):\n                de")
rep("for k=20..160","for k=20,40,80")
rep("    z0, z1, N, n = -.8, 1.1, 90, 4\n","    # here m(z) is the elliptic coefficient called w(z) in proof.md, Section 2\n    z0, z1, N, n = -.8, 1.1, 90, 4\n")
open(p,'w').write(t)
E
python3 -I ../scripts/patch2.py verify.py
for c in 1 2 3 4 5 6; do echo $c; done | OMP_NUM_THREADS=1 xargs -P5 -I{} sh -c 'python3 -I verify.py {} > ../runs/c{}.log 2>&1'
grep -h CLAIM ../runs/c?.log; tail -9 ../runs/c6.log | cut -c1-200
P=/TOOLS/read_paper.py
python3 -I $P 1306.5760 > ../runs/w.txt 2>&1; head -c 2200 ../runs/w.txt
python3 -I $P 1610.06384 --lines 60-80 | cut -c1-500 | head -20
````

### TOOL CALL WebSearch  2026-12-23T22:13:02

````
query:
Zenodo OR github.io 2026 Kerr-de Sitter strong cosmic censorship proof slowly decaying quasinormal mode every subextremal rotating black hole Lyapunov exponent less than surface gravity Cauchy horizon

mode:
standard
````

### TOOL CALL WebSearch  2026-12-23T22:13:02

````
query:
Kerr-de Sitter equatorial photon orbit rigorous high frequency quasinormal modes existence theorem semiclassical nondegenerate critical point arXiv 2026

mode:
standard
````

### TOOL RESULT  2026-12-23T22:14:10

````
CLAIM 1: PASS  equatorial orbit, factorised potentials, single-barrier condition (C)  [6s]
SELECTED CLAIMS PASS
CLAIM 2: PASS  lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)  [24s]
SELECTED CLAIMS PASS
CLAIM 3: PASS  separation, conjugated equations, symbols e_r and e_a  [4s]
SELECTED CLAIMS PASS
CLAIM 4: PASS  transport theorem on model data (numerical illustration of a proved theorem)  [0s]
SELECTED CLAIMS PASS
CLAIM 5: PASS  lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)  [65s]
SELECTED CLAIMS PASS
CLAIM 6: PASS  a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)  [2s]
SELECTED CLAIMS PASS
    re/rC=1.4077 rc/rC=1.613 Lambda m^2=0.1710 a/m=1.0857 k=40: -Im sigma/kappa_- = 0.1162214 (eikonal 0.1162208)
    re/rC=1.0556 rc/rC=3.348 Lambda m^2=0.1073 a/m=1.0445 k=40: -Im sigma/kappa_- = 0.4615804 (eikonal 0.4615764)
    re/rC=1.0200 rc/rC=30.000 Lambda m^2=0.0032 a/m=1.0010 k=40: -Im sigma/kappa_- = 0.4889617 (eikonal 0.4889241)
    re/rC=1.0100 rc/rC=1.020 Lambda m^2=0.1777 a/m=1.1009 k=40: -Im sigma/kappa_- = 0.2472446 (eikonal 0.2472446)
    re/rC=1.0500 rc/rC=40.000 Lambda m^2=0.0019 a/m=1.0003 k=40: -Im sigma/kappa_- = 0.4732259 (eikonal 0.4732081)
    15 geometries, largest ratio found 0.488962 < 1/2 at (re, rc, k) = (1.02, 30, 40)
    negative control (first overtone at (1,1.05,2) lies outside the strip): True
CLAIM 6: PASS  a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)  [2s]
SELECTED CLAIMS PASS
cache file: /PAPERS/1306.5760.txt (3856 lines)
# On quasinormal modes of asymptotically anti-de Sitter black holes

arXiv:1306.5760 (fetched 2026-12-23)

## Abstract

We consider the problem of quasinormal modes (QNM) for strongly hyperbolic systems on stationary, asymptotically anti-de Sitter black holes, with very general boundary conditions at infinity. We argue that for a time slicing regular at the horizon the QNM should be identified with certain H^k eigenvalues of the infinitesimal generator of the solution semigroup. Using this definition we are able to prove directly that the quasinormal frequencies form a discrete, countable subset of the complex plane, which in the globally stationary case accumulates only at infinity. We avoid any need for meromorphic extension, and the quasinormal modes are honest eigenfunctions of an operator on a Hilbert space. Our results apply to any of the linear fields usually considered (Klein-Gordon, Maxwell, Dirac etc.) on a stationary black hole background, and do not rely on any separability or analyticity properties of the metric. Our methods and results largely extend to the locally stationary case. We provide a counter-example to the conjecture that quasinormal modes are complete. We relate our approach directly to the approach via meromorphic continuation.

Full text source: arxiv html

section headings:
   11: # On quasinormal modes of asymptotically anti-de Sitter black holes Thanks: [email redacted]
   18: ###### Abstract.
   24: ## 1. Introduction
   40: ### 1.1. Relation to previous works
   50: ### A note on frequency conventions
   54: ### 1.2. The traditional approach
  140: ### 1.3. Observations on the traditional approach
  182: ### 1.4. The regular slicing approach
  212: ###### Lemma 1.1 .
  228: ###### Proof.
  371: ### 1.5. The general case
  468: ###### Definition 3.19 .
  486: ###### Theorem 4.1 .
  529: ### 1.6. Advantages of the regularity approach
  563: ###### Corollary 1.2 (adapted from [ 35 ] Theorem 1.1) .
  576: ###### Corollary 1.3 .
  594: ###### Corollary 1.4 (adapted from [ 36 ] Propositions 3.3, 3.7) .
  608: ### 1.7. Outline of the paper
  61   60: We are interested in resonances of $P$ generated by a unique non-degenerate global maximum of $V$. We can suppose that it is at $0$ and that
   61: 
   62: (1.2)
   63: 
   64: $V(x)=E_{0}-\sum_{j=1}^{n}\frac{\lambda_{j}^{2}}{4}x_{j}^{2}+\m
[... 2343 more characters cut ...]
````

### TOOL RESULT  2026-12-23T22:14:15

````
Web search results for query: "Kerr-de Sitter equatorial photon orbit rigorous high frequency quasinormal modes existence theorem semiclassical nondegenerate critical point arXiv 2026"

Links: [{"title":"Quantitative local recovery of Kerr–de Sitter parameters from high-frequency equatorial quasinormal modes","url":"https://arxiv.org/html/2602.15764v1"},{"title":"Quantitative local recovery of Kerr–de Sitter parameters from high-frequency equatorial quasinormal modes","url":"https://arxiv.org/html/2602.15764"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.15764"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2602.16691"},{"title":"Strong cosmic censorship in de Sitter space","url":"https://arxiv.org/pdf/1801.09694"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2212.10492v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2006.06483"},{"title":"Two-mode dominance and deterministic parameter bias bounds for equatorial Kerr–de Sitter ringdown","url":"https://arxiv.org/html/2602.16691v1"},{"title":"eprints.soton.ac.uk","url":"https://eprints.soton.ac.uk/422313/1/1801.09694.pdf"},{"title":"Strong Cosmic Censorship in Kerr-Newman-de Sitter","url":"https://arxiv.org/pdf/2404.03724"}]

The search didn't turn up a paper that matches your query exactly. The closest hits are a pair of February 2026 papers by Ruiliang Li, both on equatorial high-frequency quasinormal modes (QNMs) of Kerr–de Sitter black holes.

- **Quantitative local recovery (arXiv:2602.15764):** This work treats the semiclassical limit at fixed overtone index, with the equatorial azimuthal sectors k = ±ℓ. Its abstract says that in a compact subextremal slow-rotation regime and at a fixed overtone index, high-frequency quasinormal modes admit semiclassical quantization and a real-analytic labeling by angular momentum indices. It also computes explicit second-order (in a) corrections to the equatorial photon-orbit invariants which control the leading real and imaginary parts of the quasinormal modes. This is the most relevant match to your "photon orbit" and "semiclassical" terms.
- **Two-mode dominance (arXiv:2602.16691):** This companion paper builds on that quantization and proves a quantitative two-mode dominance result for the equatorial high-frequency package, with explicit parameter bias bounds.

Neither abstract I saw mentions a "nondegenerate critical point" or a standalone existence theorem in those words. Those phrases may appear in the full texts, which I didn't open. Searching arXiv directly for the critical-point terminology would be the next step if you need that specific framing.


````

### TOOL RESULT  2026-12-23T22:14:16

````
Web search results for query: "Zenodo OR github.io 2026 Kerr-de Sitter strong cosmic censorship proof slowly decaying quasinormal mode every subextremal rotating black hole Lyapunov exponent less than surface gravity Cauchy horizon"

Links: [{"title":"The University of Southampton","url":"https://eprints.soton.ac.uk/id/eprint/497429/"},{"title":"Strong cosmic censorship in de Sitter space","url":"https://arxiv.org/pdf/1801.09694"},{"title":"link.springer.com","url":"https://link.springer.com/10.1007/JHEP07(2024)113"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2404.03724"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2605.02523"},{"title":"Strong cosmic censorship in de Sitter space","url":"https://www.repository.cam.ac.uk/handle/1810/275566"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1801.09694"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.05656v2"},{"title":"Strong Cosmic Censorship and the Universal Relaxation Bound","url":"https://arxiv.org/pdf/1910.09564"},{"title":"Journal of High Energy Physics (Jul 2024)","url":"https://doaj.org/article/6d17db46fa124fb4aa199faa3e26d23b"}]

I ran one search and did not find a 2026 proof matching your description. The results are mostly earlier work on Kerr-de Sitter strong cosmic censorship (SCC):

- **Dias, Eperon, Reall, Santos (2018):** For any non-extremal value of the black hole parameters, there are quasinormal modes which decay sufficiently slowly to ensure that strong cosmic censorship is respected. The analysis covers scalar and linearized gravitational perturbations (Our analysis covers both scalar field and linearized gravitational perturbations.).
- **Davey, Dias, Sola Gil (2024, JHEP):** Kerr-Newman-de Sitter black holes are studied between the Kerr-de Sitter and Reissner-Nordström-de Sitter limits. The paper reports that outside of this region, including the Kerr-de Sitter limit, we identify perturbation modes that decay slow enough to enforce SCC.
- **Anand and Dey (arXiv:2605.02523, May 2026):** This is a 2026 paper, but it tests weak cosmic censorship for a quantum Kerr-de Sitter black hole using a test-particle approach. It is not a proof of SCC for all subextremal rotating black holes.
- **Easson (arXiv:2511.05656):** This paper argues that the trace anomaly of quantum field theory is sufficient to enforce strong cosmic censorship in any stationary spacetime with an inner horizon of nonzero surface gravity. It is a quantum-effects argument, not the classical quasinormal-mode proof you described.

The search did not return a Zenodo or github.io document, so I could not confirm the specific claim about a Lyapunov exponent bounded by surface gravity. A search on the source's title or author names, or on the arXiv listing, would be the next step.


````

### TOOL CALL Bash  2026-12-23T22:14:26

````
command:
cd /WORK/PC-9005749/out
cat > ../scripts/prof.py <<'E'
import sys, importlib.util, time
s=importlib.util.spec_from_file_location("v",sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
t=time.time(); M=v.Modes(1,1.2,3,50); k=6; de,ta,_=M.solve(k); print('solve',time.time()-t)
om=k/M.L+de; K=k*k*(M.b*M.l/M.L)**2+k*ta
real=v.solve_ivp
def wrap(f,span,y0,**kw):
    t=time.time(); kw['method']=sys.argv[2]; r=real(f,span,y0,**kw); print(span,r.nfev,'%.1fs'%(time.time()-t),r.status,flush=True); return r
v.solve_ivp=wrap
print(v.direct_mismatch(M,k,om,K))
E
for me in DOP853 Radau; do timeout 90 python3 -I ../scripts/prof.py verify.py $me > ../runs/prof$me.log 2>&1 & done; wait; tail -n 8 ../runs/profDOP853.log ../runs/profRadau.log
````

### TOOL RESULT  2026-12-23T22:14:57

````
[1]-  Done                    timeout 90 python3 -I ../scripts/prof.py verify.py $me > ../runs/prof$me.log 2>&1
[2]+  Exit 1                  timeout 90 python3 -I ../scripts/prof.py verify.py $me > ../runs/prof$me.log 2>&1
==> ../runs/profDOP853.log <==
solve 0.04078173637390137
(1.20000018, 1.2122329642955672) 6770 0.1s 0
(2.99999982, 1.2122329642955672) 2393126 27.8s 0
(0.999999, 0) 372026 3.3s 0
[np.float64(9.479165656082537e-10), np.float64(1.7445173702745998e-14)]

==> ../runs/profRadau.log <==
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/radau.py", line 299, in __init__
    super().__init__(fun, t0, y0, t_bound, vectorized)
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/base.py", line 135, in __init__
    self._fun, self.y = check_arguments(fun, y0, support_complex)
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/scipy/integrate/_ivp/base.py", line 9, in check_arguments
    raise ValueError("`y0` is complex, but the chosen solver does "
ValueError: `y0` is complex, but the chosen solver does not support integration in a complex domain.
````

### TOOL CALL Bash  2026-12-23T22:15:05

````
command:
cd /WORK/PC-9005749/out
cat > ../scripts/patch3.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
rep("    out = []; ends = []\n","""    def logint(f, x0, ep, x1, y0):   # variable s = log|x - x0|, removes the stiffness at the singular point
        g = lambda s, u: [np.sign(ep)*np.exp(s)*w for w in f(x0+np.sign(ep)*np.exp(s), u)]
        return solve_ivp(g, (np.log(abs(ep)), np.log(abs(x1-x0))), y0, method='DOP853', rtol=1e-12, atol=1e-14).y[:, -1]
    out = []; ends = []
""")
rep("s_ = solve_ivp(rad, (r_+ep, M.r0), [1+u1*ep+0j, u1+0j], method='DOP853', rtol=1e-12, atol=1e-14); ends.append(s_.y[:, -1])",
    "ends.append(logint(rad, r_, ep, M.r0, [1+u1*ep+0j, u1+0j]))")
rep("s_ = solve_ivp(ang, (y1, 0), [1+0j, T1+0j], method='DOP853', rtol=1e-12, atol=1e-14); T, dT = s_.y[:, -1]",
    "T, dT = logint(ang, 1, -ep, 0, [1+0j, T1+0j])")
open(p,'w').write(t)
E
python3 -I ../scripts/patch3.py verify.py
time python3 -I verify.py > check_output.txt 2>&1; grep -E "CLAIM|ALL|direct" check_output.txt; tail -5 /dev/null; date -u
````

### TOOL RESULT  2026-12-23T22:17:05

````
Command did not complete within its 120s timeout and was moved to the background (ID: br47185vw). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-9005749/out; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-23T22:17:11

````
command:
cd /WORK/PC-9005749/out; grep -E "CLAIM|ALL|direct" check_output.txt
sed 's/M = Modes(1, 1.2, 3, 60)/M=0/' /dev/null
cat > ../scripts/prof2.py <<'E'
import sys, importlib.util, time
s=importlib.util.spec_from_file_location("v",sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
M=v.Modes(1,1.2,3,50); k=6; de,ta,_=M.solve(k)
om=k/M.L+de; K=k*k*(M.b*M.l/M.L)**2+k*ta
real=v.solve_ivp
def wrap(f,span,y0,**kw):
    kw['rtol']=float(sys.argv[2]); kw['atol']=float(sys.argv[3])
    t=time.time(); n=[0]
    def g(s,u):
        n[0]+=1
        if n[0]==40000: print('slow at',s,u,flush=True); raise SystemExit
        return f(s,u)
    r=real(g,span,y0,**kw); print(span,r.nfev,'%.1fs'%(time.time()-t),abs(r.y[:,-1]),flush=True); return r
v.solve_ivp=wrap
print(v.direct_mismatch(M,k,om,K))
E
for a in "1e-12 1e-14" "1e-10 1e-10" "1e-9 1e-7"; do echo "== $a"; timeout 30 python3 -I ../scripts/prof2.py verify.py $a; done
````

### TOOL RESULT  2026-12-23T22:17:14

````
CLAIM 1: PASS  equatorial orbit, factorised potentials, single-barrier condition (C)  [6s]
CLAIM 2: PASS  lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)  [31s]
CLAIM 3: PASS  separation, conjugated equations, symbols e_r and e_a  [34s]
CLAIM 4: PASS  transport theorem on model data (numerical illustration of a proved theorem)  [34s]
== 1e-12 1e-14
(np.float64(-15.5303089860562), np.float64(-4.403620979619631)) 5858 0.1s [ 0.9723226  92.92213805]
slow at -15.513815450183706 [ 1.00000006-2.64864753e-06j -0.31831925+1.44739859e+01j]
== 1e-10 1e-10
(np.float64(-15.5303089860562), np.float64(-4.403620979619631)) 446 0.0s [ 0.9723226  92.92213804]
(np.float64(-15.5303089860562), np.float64(0.5809673750322392)) 29174 0.5s [  3.43506473 328.27949463]
(np.float64(-13.815510557964274), np.float64(0.0)) 1514 0.0s [9.20015872e-01 8.28052089e-13]
[np.float64(9.48039492247046e-10), np.float64(3.674402367502682e-13)]
== 1e-9 1e-7
(np.float64(-15.5303089860562), np.float64(-4.403620979619631)) 326 0.0s [ 0.9723226  92.92213795]
(np.float64(-15.5303089860562), np.float64(0.5809673750322392)) 3950 0.1s [  3.43506495 328.2795136 ]
(np.float64(-13.815510557964274), np.float64(0.0)) 422 0.0s [9.20015871e-01 2.09933108e-09]
[np.float64(1.485931408928184e-09), np.float64(9.315581943919848e-10)]
````

### TOOL CALL Bash  2026-12-23T22:17:21

````
command:
cd /WORK/PC-9005749/out
for p in $(pgrep -u $USER -f "python3 -I verify.py$"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p && echo killed $p; done
sed -i "s/method='DOP853', rtol=1e-12, atol=1e-14).y\[:, -1\]/method='DOP853', rtol=1e-10, atol=1e-9).y[:, -1]/" verify.py; grep -c "atol=1e-9" verify.py
sed -i 's/    mu = lambda r: (r\*r+a\*a)\*(1-Lam\*r\*r\/3)-2\*m\*r; dmu = lambda r: 2\*r\*(1-M.al)-4\*Lam\*r\*\*3\/3-2\*m/    mu = lambda r: -Lam\/3*(r+M.rC+re+rc)*(r-M.rC)*(r-re)*(r-rc); dmu = lambda r: 2*r*(1-M.al)-4*Lam*r**3\/3-2*m/' verify.py; grep -n "mu = lambda" verify.py
for c in 5 6; do OMP_NUM_THREADS=1 timeout 60 python3 -I verify.py $c > ../runs/c$c.log 2>&1 & done
(timeout 110 python3 -I verify.py > check_output.txt 2>&1; echo exit $? ) ; wait; grep -hE "CLAIM|direct" ../runs/c5.log ../runs/c6.log; grep -E "CLAIM|ALL|direct" check_output.txt; date -u
````

### TOOL RESULT  2026-12-23T22:18:00

````
1
143:    mu = lambda r: -Lam/3*(r-rm)*(r-rC)*(r-re)*(r-rc)
144:    dmu = lambda r: -Lam/3*sum(mp.fprod(r-R[j] for j in range(4) if j != i) for i in range(4))
350:    mu = lambda r: -Lam/3*(r+M.rC+re+rc)*(r-M.rC)*(r-re)*(r-rc); dmu = lambda r: 2*r*(1-M.al)-4*Lam*r**3/3-2*m
exit 0
[1]-  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I verify.py $c > ../runs/c$c.log 2>&1
[2]+  Done                    OMP_NUM_THREADS=1 timeout 60 python3 -I verify.py $c > ../runs/c$c.log 2>&1
    direct integration of the original equations at k=6: Wronskians 9.5e-10, 2.9e-12, control at a wrong frequency 8.8e-03, 7.6e-03
CLAIM 5: PASS  lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)  [2s]
SELECTED CLAIMS PASS
CLAIM 6: PASS  a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)  [2s]
SELECTED CLAIMS PASS
CLAIM 1: PASS  equatorial orbit, factorised potentials, single-barrier condition (C)  [6s]
CLAIM 2: PASS  lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)  [31s]
CLAIM 3: PASS  separation, conjugated equations, symbols e_r and e_a  [34s]
CLAIM 4: PASS  transport theorem on model data (numerical illustration of a proved theorem)  [34s]
    direct integration of the original equations at k=6: Wronskians 9.5e-10, 2.9e-12, control at a wrong frequency 8.8e-03, 7.6e-03
CLAIM 5: PASS  lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)  [36s]
CLAIM 6: PASS  a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)  [38s]
ALL CLAIMS PASS
Wed Dec 23 22:18:00 UTC 2026
````

## ASSISTANT  2026-12-23T22:18:04

The checker now passes in full in 38 seconds. Next is the complete proof write-up.

### TOOL CALL Bash  2026-12-23T22:19:54

````
command:
cd /WORK/PC-9005749/out
cat > proof.md <<'E'
# Every subextremal Kerr-de Sitter black hole with a != 0 has a scalar mode with -kappa_-/2 < Im sigma < 0

## 0. Setting and results

**Notation.** Lambda > 0, m > 0, a != 0, and mu(r) = (r^2+a^2)(1 - Lambda r^2/3) - 2mr has four distinct real roots
r^- < 0 < rC < re < rc. We write alpha = Lambda a^2/3 and b = 1 + alpha. For the polar angle theta put y = cos(theta), q = 1 - y^2 and
c = 1 + alpha y^2 = b - alpha q. J(r) = 2(r-re)/(rc-re) - 1, so J(re) = -1 and J(rc) = 1. The star coordinates are t_* = t - T(r) and
phi_* = phi - Phi(r) with T' = (r^2+a^2) b J/mu and Phi' = a b J/mu. A number sigma is a quasinormal mode if Box_g(e^{-i sigma t_*} u) = 0 for some
nonzero u(r, theta, phi_*) that is smooth on [re-eps, rc+eps] x S^2 for some eps > 0 with re - eps > rC. The surface gravity of the Cauchy horizon is
kappa_- = |mu'(rC)|/(2b(rC^2+a^2)).

The reflection (a, phi) -> (-a, -phi) is an isometry which maps modes to modes and leaves kappa_- unchanged. So we assume **a > 0**.

mu has no r^3 term, so its roots have sum zero, and the second elementary symmetric function of the roots is -(1/2)(sum of squares) < 0. This
function equals -(1-alpha)·3/Lambda. Hence **0 < alpha < 1**.

**Theorem 1 (equatorial orbit).** There are r0 in (re, rc) and l > 0 such that, with L = l + a, A = 1 + Lambda l^2/3 and X(r) = r^2 - a l,

    F(r) := X(r)^2 - l^2 mu(r) = A r (r + 2 r0)(r - r0)^2.                                          (0.1)

Moreover X(rC) < 0, X(re) > 0, X(r0) > 0, X(rc) > 0. The quantity

    lambda = sqrt(3A) (r0^2 - a l)/(b r0 l L)                                                         (0.2)

is positive. (It is the Lyapunov exponent of the co-rotating equatorial photon orbit, formula (4.40) of Dias, Eperon, Reall and Santos.)

**Theorem 2 (inequality).** lambda < kappa_- for every subextremal triple with a != 0.

**Theorem 3 (transport theorem).** This is a statement on a class of singularly perturbed transport operators. See Section 3.

**Theorem 4 (exact modes).** Fix a subextremal triple with a > 0 and integers j, j' >= 0. There are k0 and C such that for every integer k >= k0 there is
a quasinormal mode sigma_k with azimuthal number k and

    | sigma_k - k/L - lambda ( (j' + 1/2) - i (j + 1/2) ) | <= C/k.

**Theorem 5 (answer to the question).** For every subextremal triple (Lambda, m, a) with Lambda > 0, m > 0, a != 0 there are infinitely many quasinormal modes sigma
with -kappa_-/2 < Im sigma < 0.

*Proof of Theorem 5 from Theorems 2 and 4.* Take j = j' = 0. Then Im sigma_k -> -lambda/2 as k -> infinity, and -kappa_-/2 < -lambda/2 < 0. So
sigma_k lies in the open strip for all large k. The real parts tend to infinity because L > 0, so infinitely many of these modes are distinct. []

The parameters are fixed throughout. The constants k0 and C depend on them, and no uniformity near extremality is claimed or needed.

## 1. The equatorial orbit (proof of Theorem 1) and two monotonicity lemmas

**Existence.** On [re, rc] let l(r) = r^2/(a + sqrt(mu(r))). Near re and rc the function sqrt(mu) behaves like a positive constant times the square
root of the distance to the end. So l'(r) -> -infinity as r -> re and l'(r) -> +infinity as r -> rc. Hence the minimum of l over [re, rc] is attained at an
interior point r0. Put l = l(r0) > 0. Then

    X - l sqrt(mu) = r^2 - l (a + sqrt(mu)) = (a + sqrt(mu)) (l(r) - l) >= 0 on [re, rc], with equality at r0.

So X(r0) = l sqrt(mu(r0)) > 0, and X - l sqrt(mu), which is smooth near r0, has a zero of order at least 2 at r0. The other factor X + l sqrt(mu) is positive at r0.
Hence F has a zero of order at least 2 at r0.

**Factorisation.** F is a quartic with leading coefficient A = 1 + Lambda l^2/3 and without r^3 term, and F(0) = a^2 l^2 - l^2 a^2 = 0. Its roots are 0, r0, r0
and a fourth root, and their sum is 0. So the fourth root is -2 r0. This is (0.1). Comparing the coefficients of r^2 gives

    3 A r0^2 = 2 a l + (1 - alpha) l^2.                                                                (1.1)

**Signs.** F > 0 on (0, infinity) except at r0. At a positive zero of X we have l^2 mu = -F <= 0. The only positive zero of X is sqrt(a l), and
X(r0) > 0 gives sqrt(a l) < r0 < rc. So F(sqrt(al)) > 0 and mu(sqrt(al)) < 0. The set where mu < 0 in (0, rc) is (rC, re). Hence rC < sqrt(a l) < re < r0.
X is increasing on (0, infinity), so X(rC) < 0 and X > 0 on [re, infinity). In particular lambda > 0. Theorem 1 is proved. []

**Lemma 1.1.** On (re, r0) the function F/mu has negative derivative, and on (r0, rc) it has positive derivative.

*Proof.* F/mu >= 0 on (re, rc), it vanishes only at r0, and it tends to +infinity at both ends, since F(re), F(rc) > 0. Suppose (F/mu)'(r1) = 0 with r1 != r0 and let
kap = F(r1)/mu(r1) > 0. The quartic F_1 = F - kap mu has a zero of order at least 2 at r1. It is positive at re and rc, and F_1(r0) = -kap mu(r0) < 0. So the
number of its zeros with multiplicity is odd in (re, r0) and odd in (r0, rc). One of these intervals contains r1, so it contains at least 3 zeros. In total F_1 has at least 4 zeros in
(re, rc), all positive. F_1 has leading coefficient A + kap Lambda/3 > 0, so it is a quartic with exactly these zeros. It has no r^3 term, so the zeros have sum 0. This is a contradiction. So (F/mu)' has no zero in (re, rc)
other than r0, and the signs follow from the behaviour at the ends. []

**Lemma 1.2.** For all q,

    (L - a q)^2 - l^2 q (b - alpha q) = (1 - q)(L^2 - (a^2 + alpha l^2) q),                            (1.2)

one has L^2 - a^2 - alpha l^2 = 3 A r0^2 > 0, and (L - a q)^2/(q (b - alpha q)) has negative derivative on (0, 1].

*Proof.* Both sides of (1.2) are polynomials in q. The constant terms are L^2, the coefficients of q^2 are a^2 + alpha l^2, and both sides vanish at q = 1 because
L - a = l and b - alpha = 1. So they agree. Next, L^2 - a^2 - alpha l^2 = 2 a l + (1-alpha) l^2, which is 3 A r0^2 by (1.1). The logarithmic derivative of the last function is
-2a/(L - a q) - 1/q + alpha/(b - alpha q). On (0,1] we have L - a q >= l > 0, b - alpha q >= 1 and alpha < 1 <= 1/q, so it is negative. []

## 2. The inequality lambda < kappa_- (proof of Theorem 2)

**Reduction to two variables.** Under r -> r/r0 with a, m, l scaled in the same way and Lambda r0^2 fixed, lambda and kappa_- scale by the same factor. So let r0 = 1. Put

    x = rC in (0,1),   qq = sqrt(A) > 1,   s = sqrt(x(x+2)),   g = (1-x) s,   Y = a l.

By (0.1), F(x) = A g^2, and X(x) = x^2 - Y < 0, so X(x) = -qq g and Y = x^2 + qq g. By Theorem 1, sqrt(Y) < re < 1, so x^2 < Y < 1.
Differentiate l^2 mu = X^2 - F at x. With g g' = (1-x)(1 - 2x - 2x^2) this gives l^2 mu'(x) = 2 X(x) 2x - 2 A g g' = -2 qq g (2x + qq g'). Since mu'(rC) < 0,

    b kappa_- = qq g (2x + qq g')/(l^2 (x^2 + a^2)),    b lambda = sqrt3 qq (1 - Y)/(l L).

Multiply lambda < kappa_- by the positive number a b l^2 (x^2+a^2) L/qq and use a l = Y and a L = a^2 + Y. The claim is equivalent to

    sqrt3 (1-Y) Y (x^2 + a^2) < (a^2 + Y) W,    W = 2xg + qq (1-x)(1 - 2x - 2x^2),

that is, to a^2 [W - sqrt3 (1-Y) Y] + Y [W - sqrt3 (1-Y) x^2] > 0. Since 0 < x^2 < Y < 1, the second bracket is at least the first. So it is enough to show

    W > sqrt3 (1-Y) Y.                                                                                  (2.1)

**New variables.** Let c = 1 + x in (1,2), so s = sqrt(c^2-1), and D = 2 - c = 1 - x in (0,1). Put v = c - qq s. Then Y = x^2 + D(c - v) = 1 - D v, because x^2 + (1-x)(1+x) = 1.
From Y < 1 we get v > 0, and from qq > 1 we get v < w := c - s. The number w = 1/(c+s) decreases from 1 to 2 - sqrt3 as c goes from 1 to 2. So w is in (2 - sqrt3, 1), and
c = (w + 1/w)/2, s = (1/w - w)/2. Substituting qq = (c-v)/s gives the identity

    (s/D) (W - sqrt3 (1-Y) Y) = G(v) := D + v (2c^2 - 2c - 1) - sqrt3 s v (1 - D v).

Indeed (s/D) W = 2x s^2 + (c-v)(1 + 2c - 2c^2), and 2(c-1)(c^2-1) + c(1 + 2c - 2c^2) = 2 - c = D. The identity is also checked symbolically by the program.
We show G(v) > 0 for 0 <= v <= w in two steps.

**Step (a): G' < 0 on [0, w].** G'(v) = 2c^2 - 2c - 1 - sqrt3 s (1 - 2Dv) is increasing in v. So it is enough that E := -G'(w) > 0. In terms of w,

    2 w^2 E = A1 + sqrt3 B1,   A1 = -w^4 + 2w^3 + 2w - 1,   B1 = -w(w-1)(w+1)(w^2 - 4w + 2),
    A1^2 - 3 B1^2 = -(w^2 - 4w + 1) P8,
    P8 = 3w^8 - 12w^7 + 2w^6 + 24w^5 - 15w^4 - 8w^3 + 9w^2 - 1.

On (2 - sqrt3, 1) the factor -(w^2 - 4w + 1) is positive, since its roots are 2 +- sqrt3. Exact Sturm counts on [0.267, 1] (a larger interval) give the following.
A1 has exactly one root w1 there, it lies in (0.43, 0.44), and A1 < 0 before and A1 > 0 after it. P8 has exactly one root w2 there, it lies in (0.49, 0.50), and P8 < 0 before and P8 > 0
after it. The sign of B1 on (0,1) is the sign of w^2 - 4w + 2, which is positive for w < 2 - sqrt2 = 0.5857.. and negative for 2 - sqrt2 < w < 1.
- If w < w1, then A1 < 0, B1 > 0 and P8 < 0, so 3 B1^2 > A1^2. Hence sqrt3 B1 > |A1| and E > 0.
- If w1 <= w <= 2 - sqrt2, then A1 >= 0 and B1 >= 0. They do not vanish together, since w1 < 0.44 < 2 - sqrt2. Hence E > 0.
- If 2 - sqrt2 < w < 1, then A1 > 0 and P8 > 0, so A1^2 > 3 B1^2. Hence A1 > sqrt3 |B1| and E > 0.

**Step (b): G(w) > 0.** One has 4 G(w) = A2 + sqrt3 B2 with A2 = 2(w-2)(w-1)(w+1) > 0, B2 = (w-3)(w-1)^2(w+1) < 0 and

    A2^2 - 3 B2^2 = -(w-1)^2 (w+1)^2 (w^2 - 4w + 1)(3w^2 - 12w + 11).

The last factor is decreasing for w < 2 and equals 2 at w = 1, so it is positive on (0,1). So A2^2 > 3 B2^2 and G(w) > 0.

By (a) and (b), G(v) > G(w) > 0 for 0 < v < w. This proves (2.1) and Theorem 2. []

## 3. The transport theorem

**Hypotheses.** Let I = [z_-, z_+] with z_- < 0 < z_+, and let U be a complex neighbourhood of I.
- w is holomorphic in U, real on U ∩ R, positive on (z_-, z_+), with w(z_±) = 0, w'(z_-) > 0 > w'(z_+).
- **(C)** 2w - z w' > 0 on I.
- P is a compact set in some C^N (the parameters), and e: P -> C is continuous.
- B and G are continuous on U x P x [0,1] and holomorphic in z. They depend on (z, x, h).
- zeta is 1 or i. If zeta = 1, assume in addition Im B = w beta on I with a bounded function beta.

For x in P and h in (0,1] let

    T v = z v' + e v + h ( -(zeta/2) w v'' + B v' + G v ).

Let Pol_n be the space of polynomials in z of degree less than n, with the norm |p| given by the coefficients.

**Theorem 3.** For every integer n0 there are n >= n0, h0 > 0 and C such that for all h in (0, h0] and x in P the following holds.
1. For each p in Pol_n there is exactly one pair (v, Q) with v analytic in a neighbourhood of I, Q in Pol_n, T v = Q, and v - p = O(z^n) at z = 0.
2. The map M = M(x, h): Pol_n -> Pol_n, p -> Q, is linear. For fixed h it is continuous in x. In the basis 1, z, ..., z^{n-1} it satisfies |M - diag(e + i)_{0 <= i < n}| <= C h.
3. If det M(x, h) = 0, there is an analytic v != 0 on a neighbourhood of I with T v = 0.

*Remark.* The limit operator z d/dz + e has the eigenfunctions z^i. The second order term is a singular perturbation. The idea is to apply n derivatives. They remove z^0, ..., z^{n-1} and
turn the horizon weight into an integrable one. After this the operator is coercive.

**Proof.** C, C1, ... denote constants independent of h, x (and C' is independent of n as well).

*Step 1. The differentiated equation.* Let v be analytic near I and y = v^{(n)}. By the Leibniz rule (z v')^{(n)} = z y' + n y, (w v'')^{(n)} = w y'' + n w' y' + (derivatives of v of order <= n),
(B v')^{(n)} = B y' + (order <= n), (G v)^{(n)} = (order <= n). So if T v = Q in Pol_n, then

    0 = (z + hB) y' + (n + e) y - (zeta h/2)(w y'' + n w' y') + h sum_{i=0}^{n} g_i v^{(i)},   |g_i| <= C on I.       (3.1)

*Step 2. The weight.* On (z_-, z_+) let rho = w^{n-1} exp(-2 int_0^z Im B/w) if zeta = i, and rho = w^{n-1} if zeta = 1. The function Im B/w has at most simple poles at z_±, so near z_± the weight rho is
|z - z_±|^{n-1-nu} times a continuous positive function, with nu = 2 Im B(z_±)/w'(z_±) in the case zeta = i and nu = 0 in the case zeta = 1. The numbers nu are bounded uniformly. We take n so large that all exponents
are at least 2. If zeta = i, then (rho w)'/rho = n w' - 2 Im B, so

    -(ih/2)(w y'' + n w' y') + i h (Im B) y' = -(ih/2) rho^{-1} (rho w y')'.                                (3.2)

If zeta = 1, then -(h/2)(w y'' + n w' y') = -(h/2) rho^{-1}(rho w y')'.

*Step 3. The energy identity.* Multiply (3.1) by rho times the complex conjugate of y, integrate over I and take real parts. All boundary terms vanish, since rho and rho w vanish at z_± and y is analytic there.
Put B^ = z + h Re B. The first order term gives -(1/2) int (rho B^)' |y|^2. The term (3.2) gives Re( (ih/2) int rho w |y'|^2 ) = 0. In the case zeta = 1 the second order term gives
+(h/2) int rho w |y'|^2, and the remaining term is h Re int rho i (Im B) y' y*, which is at most (h/2) int rho w |y'|^2 + (h/2) int rho w beta^2 |y|^2 in absolute value. So in both cases

    int K rho |y|^2 <= h C ||y|| sum_{i=0}^{n} ||v^{(i)}||,    ||f||^2 := int_I rho |f|^2,                   (3.3)

    K = n + Re e - B^'/2 - B^ rho'/(2 rho) - (h/2) w beta^2 [zeta = 1]
      = (n-1)(2w - B^ w')/(2w) + 1/2 + Re e - h Re B'/2 + ( B^ Im B/w [zeta = i], or -(h/2) w beta^2 [zeta = 1] ).

Here we used rho'/rho = ((n-1) w' - 2 Im B)/w for zeta = i and (n-1) w'/w for zeta = 1. Let c0 > 0 be the minimum of 2w - z w' on I. For h <= h1, with h1 independent of n, 2w - B^ w' >= c0/2. Since w is bounded above,
all terms after the first are at least -C'/w with C' independent of n. So K >= ((n-1) c0/4 - C')/w. We fix n >= n0 so large that K >= 1 on (z_-, z_+), and that the condition of Step 2 and the one of Step 4 hold.

*Step 4. A weighted Hardy bound.* Let (S f)(z) = int_0^z f. We claim ||S f|| <= C ||f||. Near z_+ we have w' <= -c1 < 0. If (n-1) c1 > 2 sup |Im B|, then rho'/rho < 0 there, and in the same way rho'/rho > 0 near z_-. On the
remaining compact part of (z_-, z_+), rho'/rho is bounded. So rho(z) <= C rho(t) whenever t lies between 0 and z. By Cauchy-Schwarz

    rho(z) |S f(z)|^2 <= |z| | int_0^z rho(z) |f(t)|^2 dt | <= C |z| int_I rho |f|^2,

and integration in z gives the claim. The same bound rho(z) <= C rho(0) shows ||p|| <= C |p| for polynomials p.

*Step 5. A priori bound.* Let v be analytic near I with T v = Q in Pol_n and Taylor polynomial p in Pol_n at 0. Then v^{(i)} = p^{(i)} + S^{n-i} y for 0 <= i <= n. So (3.3) and Step 4 give ||y||^2 <= h C (||y|| + |p|) ||y||. For h <= h0 this gives

    ||v^{(n)}|| <= C2 h |p|.                                                                                 (3.4)

In particular p = 0 implies y = 0, hence v = 0 and Q = 0.

*Step 6. Local solutions at the ends.* We show: for every Q in Pol_n and v_0 in C there is exactly one analytic v near z_+ with T v = Q and v(z_+) = v_0, and v converges in a disc whose radius is independent of x, and it depends continuously on x. The same
holds at z_-. Put t = z - z_+, v = sum v_i t^i. The coefficient of t^i in T v = Q reads

    (i+1) a_i v_{i+1} = Q_i - R_i(v_0, ..., v_i),    a_i = z_+ + h B(z_+) - (zeta h/2) w'(z_+) i,

where R_i is linear. With w = sum_{s>=1} w_s t^s, z + hB = sum b_s t^s and e + hG = sum e_s t^s, it is

    R_i = -(zeta h/2) sum_{s>=2} w_s (i+2-s)(i+1-s) v_{i+2-s} + sum_{s>=1} b_s (i+1-s) v_{i+1-s} + sum_{s>=0} e_s v_{i-s}.

Since -w'(z_+) > 0, the real part of a_i is at least z_+ - h sup|B| >= z_+/2 for both values of zeta if h0 is small. So a_i != 0 and the v_i are determined uniquely. For fixed h we also have |a_i| >= c (1+i) with c > 0 independent of i and x, because
|a_i| >= z_+/2 for all i and |a_i| grows linearly in i. The coefficients satisfy |w_s|, |b_s|, |e_s| <= C r^{-s} for some r > 0. Suppose |v_u| <= N H^u for u <= i with H >= 2/r. Then
|R_i| <= C N [ i^2 r^{-2} H^{i} + i r^{-1} H^{i} + H^i ] with a new constant C, and dividing by (i+1)|a_i| >= c (1+i)^2 gives |R_i|/((i+1)|a_i|) <= C3 N H^i. For H >= 2 C3 this is at most N H^{i+1}/2. The term Q_i is nonzero only for i < n, and it is at most
c(1+i)^2 N H^{i+1}/2 if N is at least a constant times |v_0| + |Q|. So |v_i| <= N H^i for all i. The series converges for |t| < 1/H, uniformly in x on smaller discs, and each v_i is continuous in x. At z_- the argument is the same after z -> -z, because z_- < 0 < w'(z_-).

*Step 7. Dimension count.* Let V be the space of pairs (v, Q) with Q in Pol_n and v analytic on (z_-, z_+) with T v = Q. The coefficient of v'' does not vanish there, so dim V = n + 2. Let V_± be the subspace of pairs for which v extends analytically to a neighbourhood
of z_±. By Step 6, dim V_± = n + 1. So dim(V_+ ∩ V_-) >= 2(n+1) - (n+2) = n. By Step 5 the map V_+ ∩ V_- -> Pol_n, (v, Q) -> p, is injective. So it is bijective and dim(V_+ ∩ V_-) = n. This proves part 1 and shows that M is well defined and linear.
Part 3 follows: if M p = 0 with p != 0, then the solution v has T v = 0 and v != 0.

*Step 8. Continuity.* Fix h. A pair in V is determined by (v(0), v'(0), Q) in C^{n+2}, through an ordinary differential equation with coefficients continuous in x and with nonvanishing leading coefficient near 0. For (v_0, Q) let E_±(v_0, Q) in C^{n+2} be the data at 0 of the solution of
Step 6 at z_±. By Step 6 and by continuous dependence for ordinary differential equations on compact subintervals of (z_-, z_+), E_± is continuous in x. The map (f, f') -> E_+ f - E_- f' from C^{2n+2} to C^{n+2} has kernel isomorphic to V_+ ∩ V_-, of dimension n. So it is onto for every x in P, and its kernel has a basis that is locally
continuous in x (Cramer's rule). The Taylor polynomial p at the ordinary point 0 is a continuous function of these data and of x. So both (v,Q) -> p and (v,Q) -> Q are given by matrices continuous in x, the first one is invertible, and M is continuous.

*Step 9. The size of M.* Choose real functions chi_0, ..., chi_{n-1} in C_c^infinity((z_-, z_+)) with int chi_i z^u dz = 1 if i = u and 0 otherwise (u < n). They exist because 1, z, ..., z^{n-1} are linearly independent on any interval. The coefficient of z^i in Q is int chi_i Q = int chi_i T v. Write v = p + f with f = S^n y. On the
union of the supports of the chi_i the weight rho is bounded below, so Step 4 and (3.4) give an L^2 norm of f there of at most C h |p|. Now T v = (z d/dz + e) p + (z d/dz + e) f + h(-(zeta/2) w d^2/dz^2 + B d/dz + G)(p + f). We integrate against chi_i and move all derivatives of f to chi_i and to the coefficients. The f terms and the h terms contribute at most C h |p|. The first term is the polynomial
(z d/dz + e) p, whose i-th coefficient is (i + e) p_i. This proves part 2. []

## 4. Separation and reduction to the transport theorem

**Separation.** For psi = e^{-i omega t + i k phi} R(r) S(y) a direct computation with the metric gives

    rho^2 Box_g psi/psi = [ (mu R')' + b^2 P^2 R/mu ]/R + [ (c q S')' - b^2 (k - a omega q)^2 S/(c q) ]/S,   P = (r^2+a^2) omega - a k,

with rho^2 = r^2 + a^2 y^2, where the primes are derivatives in r and y. (The program checks the inverse metric, the determinant and the potentials symbolically.) So Box_g psi = 0 on (re, rc) x S^2 if for some constant K

    (mu R')' + (b^2 P^2/mu - K) R = 0,                                                                (4.1)
    (c q S')' - b^2 (k - a omega q)^2 S/(c q) + K S = 0.                                              (4.2)

**Scaling.** Let k >= 1 be an integer, h = 1/k, and let x = (delta, tau) in C^2 be the unknowns, with

    omega = k/L + delta,    K = k^2 b^2 l^2/L^2 + k tau.                                              (4.3)

Let V(r) = (b/L)(r - r0) sqrt(A r (r + 2 r0)). This is analytic for r > 0, and V^2 = (b/L)^2 F. Let V_a(y) = (b/L) y sqrt(L^2 - (a^2 + alpha l^2) q). By Lemma 1.2 it is analytic near [-1,1], and by (1.2)
V_a^2 = (b/L)^2 [ (L - a q)^2 - l^2 q c ]. The derivatives at r0 and at y = 0 are equal, by Lemma 1.2:

    V'(r0) = V_a'(0) = lambda_0 := (b/L) sqrt(3A) r0.                                                 (4.4)

**Radial equation.** Let V_1 = b delta (r^2+a^2) J and put R = exp( i int_{r0}^r (kV + V_1)/mu ) v. Then (4.1) becomes

    (mu v')' + 2i (kV + V_1) v' + [ i (kV + V_1)' + (b^2 P^2 - (kV+V_1)^2)/mu - K ] v = 0.

We have P = (k/L) X + delta (r^2+a^2) and b^2 (k/L)^2 (X^2 - F)/mu = k^2 b^2 l^2/L^2, which cancels the leading part of K. After division by 2ik the equation reads

    V v' + E v + h ( -(i/2)(mu v')' + V_1 v' + G_0 v ) = 0,                                           (4.5)
    E = V'/2 - i b^2 delta (r^2+a^2) (X - (L/b) V J)/(L mu) + i tau/2,
    G_0 = V_1'/2 - (i/2) b^2 delta^2 (r^2+a^2)^2 (1 - J^2)/mu.

E and G_0 are analytic near [re, rc]. Indeed (L/b) V = sqrt(F) = |X| = X at rc and (L/b) V = -sqrt(F) = -X at re, because mu = 0 there and X > 0. So X - (L/b) V J vanishes at both horizons, and 1 - J^2 does too, while mu has simple zeros.

**Angular equation.** Put S = exp( -k int_0^y V_a/(c q) ) v. Then (4.2) becomes (c q v')' - 2k V_a v' + [ -k V_a' + k^2 V_a^2/(c q) - b^2 (k - a omega q)^2/(c q) + K ] v = 0. Since k - a omega q = (k/L)(L - a q) - a delta q, the terms of order k^2 cancel.
After division by -2k the equation reads

    V_a v' + E_a v + h ( -(1/2)(c q v')' + G_a v ) = 0,                                               (4.6)
    E_a = V_a'/2 - b^2 a delta (1 - a q/L)/c - tau/2,    G_a = b^2 a^2 delta^2 q/(2c).

**Linearising coordinates.** For r near [re, rc] let z(r) = (r - r0) exp int_{r0}^r ( lambda_0/V(s) - 1/(s - r0) ) ds. The integrand is analytic, z is analytic and real, and V dz/dr = lambda_0 z. Since V/(r - r0) > 0 and z/(r - r0) > 0, dz/dr > 0. So z is an analytic coordinate near
[re, rc], it maps this interval onto some [z_-, z_+] with z_- < 0 < z_+, and V d/dr = lambda_0 z d/dz. In the same way V_a gives a coordinate z near [-1, 1].

We divide (4.5) and (4.6) by lambda_0 and use z. The second order terms become

    w v_zz + w~ v_z   with   w = mu (dz/dr)^2/lambda_0   (radial),   w = c q (dz/dy)^2/lambda_0   (angular),

and with real analytic functions w~. Here w > 0 inside and w has simple zeros at the ends with the required signs, since mu'(re) > 0 > mu'(rc), and c q = c (1 - y^2) has the same property.

*Condition (C).* In the radial case w/z^2 = lambda_0 mu/V^2 = lambda_0 (L/b)^2 mu/F for z != 0. We have 2w - z w' = -z^3 d(w/z^2)/dz. By Lemma 1.1 the derivative of mu/F has the sign opposite to that of r - r0, hence to that of z. So 2w - z w' > 0 at interior points z != 0. At z = 0 its value is 2w(0) > 0, and
at the ends it is -z_± w'(z_±) > 0. In the angular case w/z^2 = lambda_0 c q/V_a^2, and V_a^2/(c q) = (b/L)^2 [ (L - a q)^2/(q c) - l^2 ]. By Lemma 1.2 this has negative derivative in q. Since dq/dy = -2y, V_a^2/(cq) has a y-derivative with the sign of y for 0 < |y| < 1. So (C) holds in the same way.

*Constant zeroth order term.* Let E^ be E/lambda_0 or E_a/lambda_0 as a function of z, and e = E^(0). Put v = v_0 f with v_0(z) = exp( - int_0^z (E^(s) - E^(0))/s ds ). This is analytic without zeros near the interval, and continuous in (delta, tau). Then z v' + E^ v = v_0 (z f' + e f), and
w v'' + w~ v' = v_0 [ w f'' + (w~ + 2w v_0'/v_0) f' + (w v_0''/v_0 + w~ v_0'/v_0) f ]. So after division by v_0 both equations have the form T f = 0 of Section 3, with

    radial:   zeta = i,  B = -(i/2)(w~ + 2w v_0'/v_0) + V_1 (dz/dr)/lambda_0,
    angular:  zeta = 1,  B = -(1/2)(w~ + 2w v_0'/v_0),  so Im B = -w Im(v_0'/v_0).

The functions G are analytic in z and polynomial or exponential expressions in (delta, tau), so they are continuous. All hypotheses of Theorem 3 hold for (delta, tau) in any compact set P.

**The symbols.** Let e_r and e_a be the constants e of the two problems. Write Y0 = (r0^2+a^2) l^2/X(r0). At r0 we have V = 0 and X(r0)/mu(r0) = l^2/X(r0). At y = 0 we have q = c = 1 and 1 - a/L = l/L. So

    e_r = 1/2 - i b^2 Y0 delta/(lambda_0 L) + i tau/(2 lambda_0),
    e_a = 1/2 - b^2 a l delta/(lambda_0 L) - tau/(2 lambda_0).                                        (4.7)

**Lemma 4.1.** The map (delta, tau) -> (e_r, e_a) is an affine bijection of C^2. The equations e_r = -j, e_a = -j' have the unique solution with

    delta = lambda ( (j' + 1/2) - i (j + 1/2) ).

*Proof.* The determinant of the linear part is i b^2 (Y0 + a l)/(2 lambda_0^2 L), which is not zero because Y0, a, l > 0. From e_a = -j' we get tau = lambda_0 (2j'+1) - 2 b^2 a l delta/L. Inserting this into e_r = -j gives
i b^2 (Y0 + a l) delta/(lambda_0 L) = (j + 1/2) + i (j' + 1/2), so delta = (lambda_0 L/(b^2 (Y0 + a l))) ( (j' + 1/2) - i (j + 1/2) ). Moreover

    (Y0 + a l) X(r0) = (r0^2 + a^2) l^2 + a l (r0^2 - a l) = l r0^2 (l + a) = l r0^2 L,

so lambda_0 L/(b^2 (Y0 + a l)) = sqrt(3A) r0 X(r0)/(b l r0^2 L) = lambda by (0.2). []

## 5. Exact modes (proof of Theorem 4)

Fix j, j' >= 0. Let x0 = (delta_0, tau_0) be the solution of Lemma 4.1. Let P be a closed ball around x0 so small that |e_r + j| <= 1/2 and |e_a + j'| <= 1/2 on P. Apply Theorem 3 to the radial and to the angular problem with this P and with n > max(j, j') (n may differ in the two problems). Let M_r and M_a be the two matrices. By part 2

    det M_r = prod_{i<n} (e_r + i) + O(h),    det M_a = prod_{i<n} (e_a + i) + O(h),   uniformly on P,

and both are continuous on P for fixed h. On P we have |e_r + i| >= 1/2 for i != j and |e_a + i| >= 1/2 for i != j'. So

    D_r := det M_r/prod_{i != j}(e_r + i) = (e_r + j) + s_r,    D_a := det M_a/prod_{i != j'}(e_a + i) = (e_a + j') + s_a,

with continuous functions s_r, s_a on P bounded by C h. Let Z be the linear part of the affine map (4.7), so (e_r + j, e_a + j') = Z (x - x0). The equations D_r = D_a = 0 are equivalent to x = x0 - Z^{-1}(s_r(x), s_a(x)). For h small the right side is a continuous map of the closed ball of radius C4 h around x0, contained in P, into itself. By
Brouwer's fixed point theorem there is a solution x_k = (delta_k, tau_k) with |x_k - x0| <= C4/k. This holds for every integer k >= k0.

At x_k both determinants vanish. By part 3 of Theorem 3 there are nonzero solutions f_r and f_a, analytic near the closed intervals. So with omega = k/L + delta_k and K = k^2 b^2 l^2/L^2 + k tau_k we get nonzero solutions R of (4.1) on (re, rc) and S of (4.2) on (-1,1) of the form

    R = exp( i int_{r0}^r (kV + V_1)/mu ) v_r,    S = exp( -k int_0^y V_a/(c q) ) v_a,

with v_r analytic near [re, rc] and v_a analytic near [-1,1].

**Regularity on the sphere.** At y = ±1 we have q = 0, V_a = ±b and c = b, so V_a/c = y there. Hence V_a/(c q) - y/(1-y^2) is analytic near [-1,1], and S = (1-y^2)^{k/2} S_1(y) with S_1 analytic near [-1,1]. So S e^{ik phi} = (sin(theta) e^{i phi})^k S_1(cos(theta)) is a smooth function on S^2.

**Regularity at the horizons.** On (re, rc) we have t = t_* + T and phi = phi_* + Phi, so e^{-i omega t + i k phi} R = e^{-i omega t_*} e^{i k phi_*} u_1(r) with u_1 = exp( -i omega T + i k Phi ) R. Since omega T' - k Phi' = b J P/mu,

    u_1 = const · exp( i int_{r0}^r (kV + V_1 - b J P)/mu ) v_r,    kV + V_1 - b J P = (k b/L) ( (L/b) V - J X ).

The last bracket vanishes at re and rc, as shown after (4.5). So the integrand is analytic near [re, rc], and u_1 extends to a nonzero analytic function on [re - eps, rc + eps] for some eps > 0 with re - eps > rC.

**Conclusion.** Let u(r, theta, phi_*) = u_1(r) S(cos(theta)) e^{i k phi_*}. It is nonzero and smooth on [re - eps, rc + eps] x S^2. In the coordinates (t_*, r, theta, phi_*) the metric is analytic across the horizons, so Box_g( e^{-i omega t_*} u ) is analytic in r on [re - eps, rc + eps] for each fixed theta in (0, pi). It vanishes for r in (re, rc), hence for all r, and by continuity
also at the poles. So sigma_k = omega is a quasinormal mode in the sense of Section 0, and |sigma_k - k/L - delta_0| <= C4/k. This is Theorem 4. []

## 6. Remarks

1. **What is used.** Theorem 5 needs only j = j' = 0. No numerical computation enters the proof except the two exact Sturm counts in Section 2, step (a), which use integer arithmetic. No result from the literature is used except Brouwer's theorem and textbook facts on linear ordinary differential equations.
2. **Consequence for beta.** With beta = inf{ -Im sigma/kappa_- : sigma a quasinormal mode, Im sigma < 0 }, Theorems 2 and 4 give beta <= lambda/(2 kappa_-) < 1/2 for every subextremal triple with a != 0.
3. **Known heuristics.** Dias, Eperon, Reall and Santos (arXiv:1801.09694, Section IV.2) gave the formula for lambda, the WKB frequencies, a plot which shows lambda/(2 kappa_-) <= 1/2, and the remark that corrections are small for large azimuthal number at fixed parameters. The idea to fix the background and let k tend to infinity is theirs. The proofs of
the inequality and of the existence of exact modes are what is new here.
4. **Relation to rigorous work.** Dyatlov (arXiv:1101.1260) proved a quantisation condition for small a. He names as an obstacle for large a that the values omega_± in his Proposition 4.2 must be nonzero. For the equatorial modes used here Theorem 1 shows X(re), X(rc) > 0, which gives P != 0 at both horizons. Dyatlov (arXiv:1305.1723) proved a Weyl law under a pinching condition, which fails near extremality for small Lambda.
5. **What stays open.** Uniformity near extremality, gravitational perturbations, and generic blow-up in H^1_loc at the Cauchy horizon for nonlinear or linear waves are not treated.
E
grep -n ";" proof.md | head; date -u
````

### TOOL RESULT  2026-12-23T22:19:54

````
Wed Dec 23 22:19:54 UTC 2026
````

## ASSISTANT  2026-12-23T22:20:19

Re-reading the proof line by line turned up no gaps, only two symbols used twice, which I'll rename. After that come the remaining deliverables and the repeat issue check.

### TOOL CALL Bash  2026-12-23T22:20:27

````
command:
cd /WORK/PC-9005749/out
cat > ../scripts/ren.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
R=[("- P is a compact set in some C^N (the parameters), and e: P -> C","- Omega is a compact set in some C^d (the parameters), and e: Omega -> C"),
("continuous on U x P x [0,1]","continuous on U x Omega x [0,1]"),
("For x in P and h in (0,1] let","For x in Omega and h in (0,1] let"),
("h in (0, h0] and x in P the","h in (0, h0] and x in Omega the"),
("So it is onto for every x in P,","So it is onto for every x in Omega,"),
("    rho^2 Box_g psi/psi =","    Sigma Box_g psi/psi ="),
("with rho^2 = r^2 + a^2 y^2,","with Sigma = r^2 + a^2 y^2,"),
("for (delta, tau) in any compact set P.","for (delta, tau) in any compact set Omega."),
("Let P be a closed ball around x0 so small that |e_r + j| <= 1/2 and |e_a + j'| <= 1/2 on P.","Let Omega be a closed ball around x0 so small that |e_r + j| <= 1/2 and |e_a + j'| <= 1/2 on Omega."),
("with this P and with n >","with this Omega and with n >"),("uniformly on P,","uniformly on Omega,"),
("both are continuous on P for fixed h. On P we have","both are continuous on Omega for fixed h. On Omega we have"),
("s_r, s_a on P bounded","s_r, s_a on Omega bounded"),("contained in P, into","contained in Omega, into")]
for a,b in R:
    assert t.count(a)==1,(a,t.count(a)); t=t.replace(a,b)
open(p,'w').write(t)
E
python3 -I ../scripts/ren.py proof.md; grep -nE "\bP\b" proof.md | cut -c1-140; grep -nE "brief|notes_plan\.md|prior" proof.md
python3 -I /TOOLS/list_issues.py PC-9005749; python3 -c "
import json;d=json.load(open('../input/problem.json'));print({k:str(v)[:80] for k,v in d.items()})"
python3 -I /TOOLS/list_issues.py PC-9005749 --comments 5749 | cut -c1-300 | tail -8
P=/TOOLS/read_paper.py
python3 -I $P 1801.09694 --lines 340-384 | cut -c1-300 | grep -v ": $" | head -30; python3 -I $P 2602.16691 | sed -n 5,12p | cut -c1-900
````

### TOOL CALL Bash  2026-12-23T22:20:28

````
command:
curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=%22Kerr-de+Sitter%22+AND+(quasinormal+OR+censorship)&sort=mostrecent&size=15" -o /tmp/z.json; python3 -I -c "
import json;d=json.load(open('/tmp/z.json'))
for h in d['hits']['hits']: print(h['id'],h['created'][:10],h['metadata']['title'][:130])"
````

### TOOL RESULT  2026-12-23T22:20:28

````
224:    Sigma Box_g psi/psi = [ (mu R')' + b^2 P^2 R/mu ]/R + [ (c q S')' - b^2 (k - a omega q)^2 S/(c q) ]/S,   P = (r^2+a^2) omega - a k,
228:    (mu R')' + (b^2 P^2/mu - K) R = 0,                                                                (4.1)
242:    (mu v')' + 2i (kV + V_1) v' + [ i (kV + V_1)' + (b^2 P^2 - (kV+V_1)^2)/mu - K ] v = 0.
244:We have P = (k/L) X + delta (r^2+a^2) and b^2 (k/L)^2 (X^2 - F)/mu = k^2 b^2 l^2/L^2, which cancels the leading part of K. After divisio
315:**Regularity at the horizons.** On (re, rc) we have t = t_* + T and phi = phi_* + Phi, so e^{-i omega t + i k phi} R = e^{-i omega t_*} 
317:    u_1 = const · exp( i int_{r0}^r (kV + V_1 - b J P)/mu ) v_r,    kV + V_1 - b J P = (k b/L) ( (L/b) V - J X ).
330:4. **Relation to rigorous work.** Dyatlov (arXiv:1101.1260) proved a quantisation condition for small a. He names as an obstacle for lar
188:*Step 5. A priori bound.* Let v be analytic near I with T v = Q in Pol_n and Taylor polynomial p in Pol_n at 0. Then v^{(i)} = p^{(i)} + S^{n-i} y for 0 <= i <= n. So (3.3) and Step 4 give ||y||^2 <= h C (||y|| + |p|) ||y||. For h <= h0 this gives
0 issue(s) name PC-9005749
{'no': '9005749', 'id': 'PC-9005749', 'title': '[New problem] Strong cosmic censorship for Kerr–de Sitter black holes: does ever', 'type': 'pending proposal', 'proposal_issue': '5749', 'note': 'Not yet accepted. The statement is the proposal issue itself (input/proposal_iss', 'statement': '### Field\nGeneral relativity and mathematical physics; black-hole perturbation t'}
0 issue(s) name PC-9005749
  340: (4.32)
  342: The two relevant real roots, i.e. those that satisfy $r_{+}\leq r_{s}^{\pm}\leq r_{c}$, can be written as
  344: $r_{s}^{\pm}=\frac{2M}{\Xi^{2}}\left\{\gamma^{-}+\gamma\cos\left[\frac{2}{3}\arccos\left(\mp\sqrt{\frac{1}{2}-\frac{\gamma^{-}\gamma^{+}}{2\gamma^{3}}+\frac{a^{2}\Xi^{4}}{M^{2}\gamma^{3}}}\right)\right]\right\}$
  346: (4.33)
  348: where
  350: $\gamma\equiv\sqrt{1-\frac{14a^{2}}{L^{2}}+\frac{a^{4}}{L^{4}}}\,,\quad\gamma^{+}\equiv 1+\frac{34a^{2}}{L^{2}}+\frac{a^{4}}{L^{4}}\quad\text{and}\quad\gamma^{-}\equiv 1-\frac{a^{2}}{L^{2}}\,.$
  352: (4.34)
  354: At first glance, it might appear that the argument of the square root appearing as the argument of the $\arccos$ in Eq. ( 4.33 ), as well as the definitions above, might become negative. However, we have explicitly checked that this is not the case whenever the line element ( 3.4 ) describes 
  356: We can now compute the orbital angular velocity (aka Kepler frequency) of our null circular photon orbit, which is simply given by
  358: $\Omega_{c}^{\pm}\equiv\frac{\dot{\phi}}{\dot{t}}=\frac{1}{b_{s}^{\pm}}\,,$
  360: (4.35)
  362: where in the second equality we have used Eq. ( 4.25 ) and took $r=r_{s}^{\pm}$ and $b=b_{s}^{\pm}$.
  364: On an orbit with impact parameter $b=b_{s}^{\pm}$, the radial potential ( 4.29 ) simplifies considerably,
  366: $V(r;b_{s}^{\pm})=\frac{j^{2}\,\Xi^{2}}{(b_{s}^{\pm})^{2}}\,(\beta_{s}^{\pm})^{2}\left(1-\frac{r_{s}^{\pm}}{r}\right)^{2}\left(1+\frac{2\,r^{\pm}_{s}}{r}\right)\,,$
  368: (4.36)
  370: where we defined
  372: $(\beta_{s}^{\pm})^{2}=1+\frac{\left(a-b_{s}^{\pm}\right)^{2}}{L^{2}}\,.$
  374: (4.37)
  376: The final step in our calculation is to compute the largest Lyapunov exponent $\lambda$, measured in units of $t$, associated with infinitesimal fluctuations around photon orbits with $r(\tau)=r_{s}^{\pm}$. This can be readily done by perturbing the geodesic equation ( 4.28 ) with the simplif
  378: $\delta r(t)=\mathrm{exp}\left[+\frac{\sqrt{3}}{\Xi}\,\beta_{s}^{\pm}\,\frac{a^{2}-a\,b_{s}^{\pm}+(r_{s}^{\pm})^{2}}{(b_{s}^{\pm}-a)\,b_{s}^{\pm}\,r_{s}^{\pm}}\,t\right]+C_{+}\,,$
  380: (4.38)
  382: and
  384: $\delta r(t)=\mathrm{exp}\left[-\frac{\sqrt{3}}{\Xi}\,\beta_{s}^{\pm}\,\frac{a^{2}-a\,b_{s}^{\pm}+(r_{s}^{\pm})^{2}}{(b_{s}^{\pm}-a)\,b_{s}^{\pm}\,r_{s}^{\pm}}\,t\right]+C_{-}\,,$

## Abstract

We study scalar waves on subextremal Kerr-de Sitter spacetimes in a
[... 882 more characters cut ...]
````

### TOOL RESULT  2026-12-23T22:20:33

````
24649339 2026-11-29 Postmodern Physics of Hamzah Information.(420)
17567860 2025-11-10 Master-Scale Unification in Black Hole Scattering: From Ringdown Resonances to Entropy Production
17539180 2025-11-06 ΘTHEORY: THE COMPLETE UNCENSORED SCIENTIFIC VALIDATION
16085297 2025-07-18 Python code for a numerical survey on the stability of Kerr-de Sitter space-times
22726470 2026-09-12 When three horizons meet in Kerr–Newman–de Sitter: synchronization obstruction, spectral escape and corotation layers
````

### TOOL CALL Bash  2026-12-23T22:20:56

````
command:
cd /WORK/PC-9005749/out
python3 -I /TOOLS/list_issues.py --comments 5749 | cut -c1-200 | tail -5
python3 -I - proof.md <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
a="formula (4.40) of Dias, Eperon, Reall and Santos.)"
assert t.count(a)==1
t=t.replace(a,"formula (4.40) of Dias, Eperon, Reall and Santos, arXiv:1801.09694, who also have the factorisation (0.1) as their (4.36).)")
open(p,'w').write(t)
E
cat > README.md <<'E'
# A slowly decaying scalar mode for every rotating subextremal Kerr-de Sitter black hole

**Result.** The answer to the question is yes. For every subextremal triple (Lambda, m, a) with Lambda > 0, m > 0 and a != 0 there are infinitely many scalar quasinormal modes
sigma with -kappa_-/2 < Im sigma < 0. So beta < 1/2 on the whole parameter region. The modes are exact and smooth across the event and the cosmological horizon. The full proof is in `proof.md`.

## Claims
1. **Geometry (proved, Section 1).** The co-rotating equatorial photon orbit r0 exists for every triple. The radial potential of the orbit factorises as A r (r + 2 r0)(r - r0)^2, and both the radial and the
   angular problem have a single barrier or well in a strong monotone sense (condition (C)).
2. **Inequality (proved, Section 2).** The Lyapunov exponent lambda of this orbit satisfies lambda < kappa_- for every subextremal triple with a != 0. The proof uses hand algebra and two exact Sturm root counts.
3. **Separation (proved, Section 4).** With omega = k/L + delta and K = k^2 b^2 l^2/L^2 + k tau, the separated equations become transport equations with a second order perturbation of size 1/k. Their symbols are affine in (delta, tau).
4. **Transport theorem (proved, Section 3).** For operators z d/dz + e + h(-(zeta/2) w d^2/dz^2 + ...), zeta = i or 1, on an interval that ends at horizons, the exact smooth solutions are governed by an n x n matrix diag(e + j) + O(h).
5. **Exact modes (proved, Section 5).** For all integers j, j' >= 0 and all large k there is an exact mode sigma = k/L + lambda((j' + 1/2) - i(j + 1/2)) + O(1/k).
6. **Answer (proved).** Claims 2 and 5 with j = j' = 0 give infinitely many modes in the strip -kappa_-/2 < Im sigma < 0.

## How to reproduce
`python3 -I verify.py` runs in about 40 seconds on one core and exits with 0 only if all claims pass. `python3 -I verify.py 2 5` runs only the claims 2 and 5. The saved output is `check_output.txt`.
- Exact and part of the proof: the polynomial identities and the Sturm counts under claim 2.
- Exact tests of proved statements: claim 1 (150 random rational triples with Sturm sequences) and the symbolic part of claim 3.
- Numerical illustrations of proved statements: the 60-digit tests in claims 2 and 3, and claims 4, 5 and 6. They are not used in the proof. Claim 5 includes a direct integration of the original separated equations, which shares no formula with the conjugated form.
- Each claim has a negative control.

Limits of the numerics. The mode solver works in double precision. It resolves rc/rC up to 40 in the tests here. At (rC, re, rc) = (1, 1.05, 200) its values change with the grid between 0.44 and 0.52, so this geometry is not used as evidence. The proof covers it.

## Closest earlier result
Dias, Eperon, Reall and Santos, arXiv:1801.09694, Section IV.2, give the formula for lambda, the WKB frequencies, and a plot with lambda/(2 kappa_-) <= 1/2. They also remark that corrections are of order 1/|m| at a fixed background.
New here are a proof of the inequality on the whole region and a proof that exact modes exist, with an error bound, for every subextremal triple. Dyatlov, arXiv:1101.1260, proved a quantisation condition for small a only.

## What stays open
- No uniformity in the parameters. The smallest admissible k is not estimated and may grow near extremality or for small Lambda m^2.
- Gravitational perturbations.
- Generic blow-up in H^1_loc at the Cauchy horizon. This also needs that a mode is excited and that its singular branch is present.
E
cat > sources.md <<'E'
# Sources opened
- O. J. C. Dias, F. C. Eperon, H. S. Reall, J. E. Santos, Strong cosmic censorship in de Sitter space, https://arxiv.org/abs/1801.09694, Section IV.2. Factorised potential (4.36), exponent (4.40), WKB frequencies (4.41), the plot statement beta_WKB <= 1/2 and the remark on 1/|m| corrections. Closest earlier result.
- S. Dyatlov, Asymptotic distribution of quasi-normal modes for Kerr-de Sitter black holes, https://arxiv.org/abs/1101.1260, introduction. Smallness of a, and the remark that the values omega_± must be nonzero.
- S. Dyatlov, Asymptotics of linear waves and resonances with applications to black holes, https://arxiv.org/abs/1305.1723, introduction. The pinching condition and its failure near extremality for small Lambda.
- P. Hintz, Mode stability for the Klein-Gordon equation on subextremal Kerr-de Sitter spacetimes, https://arxiv.org/abs/2608.25868, Section 1. Definition of modes, star coordinates, Theorem 1.1 (Im sigma >= 0 only).
- P. Hintz, Mode stability and shallow quasinormal modes of Kerr-de Sitter black holes away from extremality, https://arxiv.org/abs/2112.14431, abstract. Regime of small Lambda m^2.
- P. Hintz, A. Vasy, Analysis of linear waves near the Cauchy horizon of cosmological black holes, https://arxiv.org/abs/1512.08004, introduction. The role of shallow resonances, left there to future work.
- R. Li, Quantitative local recovery of Kerr-de Sitter parameters from high-frequency equatorial quasinormal modes, https://arxiv.org/abs/2602.15764, outlook section. Equatorial modes for slow rotation, full range not carried out.
- R. Li, Two-mode dominance and deterministic parameter bias bounds for equatorial Kerr-de Sitter ringdown, https://arxiv.org/abs/2602.16691, abstract. Slow rotation.
- J.-F. Bony, S. Fujiie, T. Ramond, M. Zerzeri, https://arxiv.org/abs/1610.06384, introduction. States the known theorems on resonances of Schrodinger operators generated by a nondegenerate maximum. Not used in the proof.
- C. Warnick, On quasinormal modes of asymptotically anti-de Sitter black holes, https://arxiv.org/abs/1306.5760, abstract. Quasinormal modes as H^k eigenvalues in horizon-regular slicings, a relative of the use of derivatives here. Not used in the proof.
- The problem statement, with its definitions of modes, kappa_- and beta.
E
grep -m3 -n -iE "bony|ramond|title|^# " /PAPERS/1610.06384.txt | cut -c1-200; grep -n ";" README.md sources.md proof.md | head
````

### TOOL RESULT  2026-12-23T22:20:56

````
Schuture, 2026-12-23T18:55:45Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not 

1 comment(s) on #5749
1:# Barrier-top resonances for non globally analytic potentials
11:# Barrier-top resonances for non globally analytic potentials Thanks: Acknowledgments: The second author was partially supported by the JSPS KAKENHI Grant 15K04971.
13:Jean-François Bony
````

### TOOL CALL Bash  2026-12-23T22:21:19

````
command:
cd /WORK/PC-9005749/out
sed -n 11,30p /PAPERS/1610.06384.txt | cut -c1-160 | grep .
NOW=$(date -u +%H:%M)
cat > log.md <<E
# Log (UTC)
- 2026-12-23 22:02. Start. Public issue search: no issue names this problem. Read the statement, the plan and the prior-work search.
- 2026-12-23 22:08. New route for the exact modes. Both separated equations are written as transport equations with a second order term of size 1/k. Applying n derivatives and a horizon weight gives a coercive operator, so no matching with special functions is needed. Opened the closest papers. One web search for prior proofs: none found.
- 2026-12-23 22:10. First version of the checker. Claim 2 stopped with a type error, because mu was evaluated in expanded form next to its roots. Fixed with the factorised form.
- 2026-12-23 22:10 to 22:18. The numerics agree with the predicted lattice of modes. The error times k is stable for k = 20 to 160. The real shift equals lambda/2 for j' = 0, which led to the identity lambda_0 = V_a'(0) in the proof.
- Dead end in the numerics: the geometry (rC, re, rc) = (1, 1.05, 200) is not resolved in double precision. Its values change between 0.44 and 0.52 with the grid (50 to 120 nodes). It was replaced by rc/rC = 40, which converges.
- The direct integration of the original equations was very slow because of stiffness at the horizons and a too small absolute tolerance. It now uses a logarithmic variable. The two Wronskians at k = 6 are about 1e-9 and 1e-11 or smaller.
- 2026-12-23 22:18. Full checker run: all claims pass, 38 seconds.
- 2026-12-23 22:19. Proof written. Reread line by line: boundary terms, uniformity of constants, the case zeta = 1, dimension count, continuity in the parameters, the sign of condition (C) at the ends, a = 0 excluded.
- 2026-12-23 $NOW. Repeated the public issue search (none), two web searches and one Zenodo query. No proof of the statement found. Deliverables written.
E
cat > /tmp/mk.py <<'E'
import json,sys
src=[l[2:].strip() for l in open('sources.md') if l.startswith('- ')][:-1]
d=dict([setup field],claim="full solution",
title="Yes: every subextremal Kerr-de Sitter black hole with a≠0 has scalar modes with -κ₋/2 < Im σ < 0",
open_part="The whole Task: prove or disprove that every subextremal triple with a nonzero has a scalar quasinormal mode with imaginary part strictly between -kappa_-/2 and 0. It is proved, including all triples near extremality.",
builds_on="None",
result=("For every subextremal Kerr-de Sitter triple with $a \\neq 0$ there are infinitely many exact scalar quasinormal modes with $-\\kappa_-/2 < \\mathrm{Im}\\,\\sigma < 0$, so $\\beta < 1/2$ on the whole parameter region. "
"The first step is a proof that the Lyapunov exponent $\\lambda$ of the co-rotating equatorial photon orbit satisfies $\\lambda < \\kappa_-$ for every such triple. "
"The second step is an existence theorem: for all integers $j, j' \\ge 0$ and all large azimuthal numbers $k$ there is an exact mode $\\sigma = k/L + \\lambda((j'+1/2) - i(j+1/2)) + O(1/k)$, where $L$ is the impact parameter of the orbit. "
"The proof writes both separated equations as transport equations with a second order term of size $1/k$, applies $n$ derivatives, and uses a weighted energy identity that is coercive up to the horizons. "
"This reduces the problem to the zeros of two finite determinants, which are found with Brouwer's theorem. "
"The modes are smooth across the event and the cosmological horizon. "
"No smallness of $a$ or $\\Lambda m^2$ is assumed, and no uniformity in the parameters is claimed.").replace("\\,",""),
checker_note="The program checks the polynomial identities and Sturm root counts exactly, tests the geometric lemmas on 150 random rational triples, and compares computed modes with the theorem, including a direct integration of the original separated equations. Each claim has a negative control.",
sources=src,
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
notes=["Method: conjugated separated equations, n-fold differentiation, weighted energy identity, dimension count at the horizons, Brouwer fixed point.",
"Hypotheses: Lambda > 0, m > 0, a nonzero, four distinct real roots of mu. Nothing else.",
"Computer algebra enters the proof only through polynomial identities and two exact Sturm root counts. The computed modes are illustrations.",
"Closest earlier result: Dias, Eperon, Reall, Santos, arXiv:1801.09694, Section IV.2 (formula for lambda, WKB frequencies, a plot of lambda/(2 kappa_-), and the idea of large azimuthal number at a fixed background). New: a proof of the inequality on the whole region and of exact modes with an error bound.",
"Closest rigorous result on exact modes: Dyatlov, arXiv:1101.1260, a quantisation condition for small a. Here a is arbitrary in the subextremal range, for equatorial modes.",
"Open: uniformity near extremality and an explicit smallest k, gravitational perturbations, generic blow-up at the Cauchy horizon."],
[setup field])
assert len(d['title'])<=110,len(d['title'])
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
print(len(d['title']),len(src))
E
python3 -I /tmp/mk.py; grep -c "\\\\\\\\," summary.json; rmdir src runs 2>/dev/null; mkdir -p src runs; cp ../runs/p40.log runs/modes_rc40.log; cp ../runs/p200.log runs/modes_rc200_unresolved.log; cp ../scripts/probe200.py src/grid_test.py
grep -rnE ";|notes_statement\.md|notes_plan\.md|notes_literature\.md|list_issues\.py|user|/lvm" README.md log.md sources.md proof.md summary.json src runs verify.py check_output.txt| grep -v "verify.py\|grid_test" | head; grep -nE "user|/lvm|@" verify.py src/* | grep -v "@s\|@D\|@" | head; ls -R . | head -30
````

### TOOL RESULT  2026-12-23T22:21:19

````
# Barrier-top resonances for non globally analytic potentials Thanks: Acknowledgments: The second author was partially supported by the JSPS KAKENHI Grant 15K04
Jean-François Bony
Address: Jean-François Bony, IMB, CNRS (UMR 5251), Université de Bordeaux, 33405 Talence, France
Email address: [email redacted]
,
Setsuro Fujiié
Address: Setsuro Fujiié, Department of Mathematical Sciences, Ritsumeikan University, 1-1-1 Noji-Higashi, Kusatsu, 525-8577 Japan
Email address: [email redacted]
,
Thierry Ramond
Address: Thierry Ramond, Laboratoire de Mathématiques d’Orsay, Univ. Paris-Sud, CNRS, Université Paris-Saclay, 91405 Orsay, France
96 10
0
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
modes_rc200_unresolved.log
modes_rc40.log

./src:
grid_test.py
````

### TOOL CALL Bash  2026-12-23T22:21:27

````
command:
cd /WORK/PC-9005749/out
grep -m1 -n "Zerzeri" /PAPERS/1610.06384.txt | cut -c1-80
sed -i 's/Zerzeri, https:\/\/arxiv.org\/abs\/1610.06384/Zerzeri, Barrier-top resonances for non globally analytic potentials, https:\/\/arxiv.org\/abs\/1610.06384/' sources.md; python3 -I /tmp/mk.py
rm -r __pycache__; echo "- \`src/grid_test.py\` with \`runs/\`: grid dependence of the mode solver (\`python3 -I src/grid_test.py verify.py 40\`)." > /tmp/l; python3 -I -c "
t=open('README.md').read(); l=open('/tmp/l').read(); a='- Each claim has a negative control.\n'; assert a in t; open('README.md','w').write(t.replace(a,a+l))"
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['title']);print(d['result'])"
echo "Status: full proof done, all deliverables in out/. Verdict [setup value]." >> ../notes.md
python3 -I verify.py > check_output.txt; echo exit $?; grep -E "CLAIM|ALL" check_output.txt; rm -rf __pycache__; ls
````

### TOOL RESULT  2026-12-23T22:22:06

````
34:Maher Zerzeri
96 10
Yes: every subextremal Kerr-de Sitter black hole with a≠0 has scalar modes with -κ₋/2 < Im σ < 0
For every subextremal Kerr-de Sitter triple with $a \neq 0$ there are infinitely many exact scalar quasinormal modes with $-\kappa_-/2 < \mathrm{Im}\sigma < 0$, so $\beta < 1/2$ on the whole parameter region. The first step is a proof that the Lyapunov exponent $\lambda$ of the co-rotating equatorial photon orbit satisfies $\lambda < \kappa_-$ for every such triple. The second step is an existence theorem: for all integers $j, j' \ge 0$ and all large azimuthal numbers $k$ there is an exact mode $\sigma = k/L + \lambda((j'+1/2) - i(j+1/2)) + O(1/k)$, where $L$ is the impact parameter of the orbit. The proof writes both separated equations as transport equations with a second order term of size $1/k$, applies $n$ derivatives, and uses a weighted energy identity that is coercive up to the horizons. This reduces the problem to the zeros of two finite determinants, which are found with Brouwer's theorem. The modes are smooth across the event and the cosmological horizon. No smallness of $a$ or $\Lambda m^2$ is assumed, and no uniformity in the parameters is claimed.
exit 0
CLAIM 1: PASS  equatorial orbit, factorised potentials, single-barrier condition (C)  [6s]
CLAIM 2: PASS  lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)  [31s]
CLAIM 3: PASS  separation, conjugated equations, symbols e_r and e_a  [34s]
CLAIM 4: PASS  transport theorem on model data (numerical illustration of a proved theorem)  [34s]
CLAIM 5: PASS  lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)  [36s]
CLAIM 6: PASS  a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)  [38s]
ALL CLAIMS PASS
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-23T22:22:07

Done.

## USER  2026-12-23T22:36:59

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T22:37:02

````
command:
cd /WORK/PC-9005749; date -u; wc notes_review.md; cat notes_review.md | head -c 16000; ls -la out; python3 -I /TOOLS/list_issues.py PC-9005749 | tail -5
````

### TOOL RESULT  2026-12-23T22:37:02

````
Wed Dec 23 22:37:02 UTC 2026
  109  2222 12092 notes_review.md
[setup line removed]
Closest earlier result: Dias, Eperon, Reall, Santos, arXiv:1801.09694, Section IV.2, eqs. (4.40)-(4.41) and Fig. 3: the same co-rotating photon-orbit modes and the same conclusion beta < 1/2, by WKB and a plot, with no proof. Closest rigorous result: Dyatlov, arXiv:1101.1260 (quantisation condition, small a only).
[setup line removed]

# Review report, PC-9005749

## Does it settle the whole question?

The question has one part.

- "Prove or disprove: for every subextremal triple (Lambda, m, a) with Lambda > 0, m > 0, a != 0 there is a quasinormal mode sigma with -kappa_-/2 < Im sigma < 0, equivalently beta < 1/2."
  Settled. Theorem 5 of the proof gives infinitely many such modes for every triple. It follows from Theorem 2 (lambda < kappa_-) and Theorem 4 (exact modes at k/L + lambda(1/2 - i/2) + O(1/k)).

Narrowing check. Nothing was narrowed.
- Parameters: all subextremal triples with a != 0. The case a < 0 is reduced to a > 0 by the reflection (a, phi) -> (-a, -phi), which I checked keeps t_*, maps phi_* to -phi_* and keeps kappa_-.
- Modes: exact modes, smooth on [re - eps, rc + eps] x S^2 in the (t_*, phi_*) coordinates, as in the stated definition. Not quasimodes.
- kappa_-: the stated normalisation |mu'(rC)| / (2 b (rC^2 + a^2)) is used.
- "For every" is not turned into "for large" in the parameters. Only the azimuthal number k is taken large, at fixed parameters, and that is allowed because the question asks for one mode.
- The milestone list of the problem names the Task as milestone 3. Milestones 1 and 2 are special cases of it. Milestone 4 (gravitational perturbations, generic blow-up) is outside the Task and the submission says it stays open.

So the claim type "full solution" is right.

## What I checked and how

### 1. Statement
Same model, same quantity, same conventions as the problem. The separated equations (4.1), (4.2) are the standard Carter equations for the massless minimally coupled field with Xi = b. They reduce to the Schwarzschild-de Sitter equations for a = 0 and K = l(l+1) (my check on the angular operator: s = 1 gives K = k(k+1)).

### 2. Proof, read line by line

Sections 0 to 2 (geometry and the inequality). I redid every step by hand and with my own code (`ref/alg.py`, log `runs/alg.log`).
- The six polynomial identities of Section 2 (G against W, 2w^2 E = A1 + sqrt3 B1, A1^2 - 3 B1^2, 4 G(w) = A2 + sqrt3 B2, A2^2 - 3 B2^2) all reduce to 0 in sympy, written from the proof text.
- Root counts with sympy `count_roots` on [267/1000, 1]: A1 has 1 root, 0.43542054. P8 has 1 root, 0.49479430. Signs at the two ends are (-, +) for both. This agrees with the proof and with the Sturm code of the checker.
- The three-case sign argument for E and the argument for G(w) are correct as written. The reduction from lambda < kappa_- to (2.1) is correct (I rederived b kappa_-, b lambda, W, Y = 1 - D v and the range of v and w).
- 2500 random triples at 60 digits, with re/rC - 1 down to 1e-12, rc/re - 1 between 1e-10 and 1e5 and re/rC up to 1e8. The orbit r0 was found by my own bisection on the sign of l'(r). Result: 0 failures of any claim of Theorem 1 (factorisation error at most 1.5e-37, the order rC < sqrt(al) < re < r0 < rc, the signs of X, alpha < 1), 0 failures of Lemma 1.1 on 40-point grids, and the largest lambda/kappa_- was 1 - 1.13e-12.
- Lemma 1.1 (zero counting for F - kap mu) and Lemma 1.2 are correct.

Section 3 (transport theorem). This is the new analytic core, so I went through each step.
- (3.1): the Leibniz count is right. The constants g_i depend on n, and h0 is chosen after n, which is consistent.
- (3.2) and the weight rho: I recomputed (rho w)'/rho = n w' - 2 Im B.
- Energy identity: I recomputed K = (n-1)(2w - B^ w')/(2w) + 1/2 + Re e - h Re B'/2 + B^ Im B/w. The boundary terms vanish because the exponent of rho at the end
[... 8781 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:37:12

````
command:
cd /WORK/PC-9005749
C=/PAPERS/1610.06384.txt
sed -n '36,60p;74,76p' $C | cut -c1-900 | grep .; grep -nE "Sj.strand|Kaidi|Briet|Hitrik|Ramond.*Semiclassical" $C | tail -14 | cut -c1-260
grep -n "Section 3\|Step 4\|^\*\*Proof\|^4\. \*\*Rel\|^\*Step 3" out/proof.md out/verify.py | cut -c1-200; grep -n "def claim4" -A 32 out/verify.py
````

### TOOL RESULT  2026-12-23T22:37:12

````
Address: Maher Zerzeri, Université Paris 13, Sorbonne Paris Cité, LAGA, CNRS (UMR 7539), 93430 Villetaneuse, France
Email address: [email redacted]
###### Abstract.
We give the semiclassical asymptotic of barrier-top resonances for Schrödinger operators on ${\mathbb{R}}^{n}$, $n\geq 1$, whose potential is $C^{\infty}$ everywhere and analytic at infinity. In the globally analytic setting, this has already been obtained in [ 6 , 24 ] . Our proof is based on a propagation of singularities theorem at a hyperbolic fixed point that we establish here. This last result refines a theorem of [ 3 ] , and its proof follows another approach.
###### Key words and phrases:
Resonances, semiclassical asymptotics, microlocal analysis, hyperbolic fixed point, propagation of singularities, Schrödinger operators
###### 2010 Mathematics Subject Classification
35B34, 81Q20, 37C25, 35J10, 35P20, 35S10
## 1. Introduction
In this paper, we consider mainly Schrödinger operators $P$ on $L^{2}({\mathbb{R}}^{n})$, $n\geq 1$,
(1.1)
$P=-h^{2}\Delta+V(x),$
where $V$ is a real-valued smooth function, which is supposed to be analytic outside of a compact set and to vanish at infinity. The resonances of $P$ near the real axis are thus well-defined through the analytic distortion method due to Aguilar and Combes [ 1 ] and Hunziker [ 17 ] , and we denote $\mathop{\rm Res}\nolimits(P)$ their set.
We are interested in resonances of $P$ generated by a unique non-degenerate global maximum of $V$. We can suppose that it is at $0$ and that
is what we call the set of pseudo-resonances. They obtained further a full asymptotic expansion for isolated resonances. Then, under the assumption that the $\lambda_{j}$’s are ${\mathbb{Z}}$-independent, Kaidi and Kerdelhué [ 18 ] have extended this result to disks of size $h^{\delta}$ for any $\delta\in]0,1]$. Eventually, Hitrik, Sjöstrand and Vũ Ngọc [ 15 ] have obtained a similar result in dimension 2 for disks of size $1$. This kind of resonances appears naturally in the context of general relativity, in particular for the study of black holes as in Sá Barreto and Zworski [ 23 ] .
In all these works, the potential was supposed to be analytic in a whole neighborhood of ${\mathbb{R}}^{n}$. We obtain here the same kind of result, with the weaker assumption that $V$ is $C^{\infty}$ everywhere and analytic at infinity. Our approach also provides a polynomial estimate for the cut-off resolvent away from the resonances, and we are able to describe the resonant states. However, we do not control the multiplicity of the resonances. The precise statements are given in Section 2.1 . Note that, for shape resonances, Lahmar-Benbernou, Martinez and the second author [ 10 ] have already proved that one can relax the analyticity hypothesis in the work of Helffer and Sjöstrand [ 14 ] . Concerning the study of the scattering amplitude at a barrier-top, the analyticity of the potential is not necessary (see e.g. [ 2 , 7 ] ).
221:Note that the “black box” framework of Sjöstrand and Zworski [ 25 ] allows to define the resonances for a large class of operators.
223:Theorem 2.1 provides the asymptotic of the resonances modulo $o(h)$. Under certain circumstances, it is possible to prove that they have an asymptotic expansion in powers of $h$. In this direction, we state the following result which is similar to Proposit
949:It is diagonalizable and has eigenvalues $-\lambda_{n},\dots,-\lambda_{1},\lambda_{1},\dots,\lambda_{n}$. We denote by $\Pi_{\lambda}$ the spectral projection on the eigenspace of $F_{p}$ associated to $-\lambda$. From Section 3 of Helffer and Sjöstrand [
1202:The only aim of this appendix is to fix the terminology we use in the paper. Details can be found for example in the textbooks of Dimassi and Sjöstrand [ 8 ] , Martinez [ 19 ] , Robert [ 22 ] and Zworski [ 26 ] .
1238:I. Alexandrova, J.-F. Bony, and T. Ramond, Semiclassical scattering
1261:P. Briet, J.-M. Combes, and P. Duclos, On the location of resonances for
1274:M. Dimassi a
[... 4496 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T22:37:59

````
command:
cd /WORK/PC-9005749
cat > scripts/patch4.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep("polynomial identities of Section 3:","polynomial identities of proof Section 2:")
rep("called w(z) in proof.md, Section 2","called w(z) in proof.md, Section 3")
rep("# ---------------------------------------------------------------- claim 4: the transport theorem on model data\n",'''# ---------------------------------------------------------------- claim 4: the transport theorem
def claim4_algebra():
    """symbolic check of the identities (3.1), (3.2), the energy identity with K, and the end recursion"""
    z, h, e1, e2, nn = sp.symbols('z h e1 e2 n', real=True); ok = True; ctrl = True
    f = lambda s: sp.Function(s, real=True)(z)
    w, Br, Bi, G = f('w'), f('Br'), f('Bi'), sp.Function('G')(z); v = sp.Function('v')(z); e = e1+sp.I*e2; B = Br+sp.I*Bi
    for zeta in (sp.I, sp.Integer(1)):
        # (3.1): the remainder is h times a combination of v, ..., v^(n) with coefficients free of v
        T = z*v.diff(z)+e*v+h*(-zeta/2*w*v.diff(z, 2)+B*v.diff(z)+G*v)
        for n in (2, 3, 5):
            y = v.diff(z, n)
            rest = sp.expand((T.diff(z, n)-((z+h*B)*y.diff(z)+(n+e)*y-zeta*h/2*(w*y.diff(z, 2)+n*w.diff(z)*y.diff(z)))).doit())
            ok &= rest.coeff(v.diff(z, n+1)) == 0 and rest.coeff(v.diff(z, n+2)) == 0 and sp.expand(rest.subs(h, 0)) == 0
        # energy identity as an exact pointwise statement: Re(rho y* [..]) = K rho |y|^2 + good terms + d/dz(flux)
        y1, y2, rho = f('y1'), f('y2'), f('rho'); y = y1+sp.I*y2; yc = y1-sp.I*y2; d = lambda u: sp.diff(u, z)
        lr = ((nn-1)*d(w)-(2*Bi if zeta == sp.I else 0))/w                # rho'/rho
        Bh = z+h*Br
        expr = sp.expand(yc*((z+h*B)*d(y)+(nn+e)*y-zeta*h/2*(w*d(d(y))+nn*d(w)*d(y))))
        im = y1*d(y2)-y2*d(y1); re_ = y1*d(y1)+y2*d(y2)                  # Im(y' y*), Re(y' y*)
        flux = Bh*(y1**2+y2**2)/2+(h/2*w*im if zeta == sp.I else -h/2*w*re_)
        K = (nn-1)*(2*w-Bh*d(w))/(2*w)+sp.Rational(1, 2)+e1-h*d(Br)/2+(Bh*Bi/w if zeta == sp.I else 0)
        good = 0 if zeta == sp.I else h/2*w*(d(y1)**2+d(y2)**2)-h*Bi*im
        def defect(KK): return sp.simplify(sp.expand(sp.re(expr)-KK*(y1**2+y2**2)-good-d(flux)-lr*flux))
        ok &= defect(K) == 0; ctrl &= defect(K+h*d(Br)) != 0
        # end recursion of Step 6, with t = z - zp and generic polynomial data
        t, zp = sp.symbols('t zp'); ws = sp.symbols('w1:5'); bs = sp.symbols('b0:4'); gs = sp.symbols('g0:4'); vs = sp.symbols('v0:7')
        W = sum(c*t**(i+1) for i, c in enumerate(ws)); BB = sum(c*t**i for i, c in enumerate(bs)); EE = sum(c*t**i for i, c in enumerate(gs))
        Vs = sum(c*t**i for i, c in enumerate(vs)); ser = sp.Poly(sp.expand(-zeta*h/2*W*Vs.diff(t, 2)+BB*Vs.diff(t)+EE*Vs), t)
        for i in range(5):
            a_i = bs[0]-zeta*h/2*ws[0]*i
            R = -zeta*h/2*sum(ws[s-1]*(i+2-s)*(i+1-s)*vs[i+2-s] for s in range(2, min(4, i+2)+1)) \\
                + sum(bs[s]*(i+1-s)*vs[i+1-s] for s in range(1, min(3, i+1)+1))+sum(gs[s]*vs[i-s] for s in range(0, min(3, i)+1))
            ok &= sp.expand(ser.coeff_monomial(t**i)-(i+1)*a_i*vs[i+1]-R) == 0
    info(f"symbolic: (3.1), (3.2) with the energy identity for K, and the recursion of Step 6: {ok}")
    info(f"negative control (wrong K is rejected): {ctrl}")
    return ok and ctrl
def claim4_apriori():
    """numerical test of the key bound (3.4): ||v^(n)||_rho <= C h |p|, for an n with K >= 1 (40 digits)"""
    from scipy.integrate import quad
    ok = True; N = 40; z0, z1 = mp.mpf(-8)/10, mp.mpf(11)/10; old = mp.mp.dps; mp.mp.dps = 40
    w = lambda z: (z-z0)*(z1-z)*(1+z*3/10); dw = lambda z: mp.diff(w, z)
    x = [-mp.cos(mp.pi*j/(N-1)) for j in range(N)]; zz = [z0+(z1-z0)*(t+1)/2 for t in x]
    cw = [mp.mpf((-1)**j)*(mp.mpf(1)/2 if j in (0, N-1) else 1) for j in range(N)]
    D = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            if i != j: D[i, j] = cw[j]/cw[i]/(zz[i]-zz[j])
        D[i, i] = -mp.fsum(D[i, j] for j in range(N) if j != i)
    D2 = D*D; xi, wt = np.polynomial.legendre.leggauss(60); zq = [z0+(z1-z0)*(mp.mpf(float(t))+1)/2 for t in xi]
    bary = []
    for q in zq:
        c = [cw[j]/(q-zz[j]) for j in range(N)]; s = mp.fsum(c); bary.append([t/s for t in c])
    row0 = [cw[j]/(-zz[j]) for j in range(N)]; s0 = mp.fsum(row0); row0 = mp.matrix([[t/s0 for t in row0]])
    cases = ((mp.mpc(0, 1), lambda z: mp.mpc(1.2, -1.7)*mp.cos(z)+mp.mpc(0, .4)*z), (mp.mpf(1), lambda z: .7*mp.exp(z)+mp.mpc(.5, 1)*w(z)))
    for zeta, B in cases:
        isi = zeta != 1; ee = mp.mpc(.13, -.21); hs = (mp.mpf(1)/20, mp.mpf(1)/40, mp.mpf(1)/80)
        def K(z, n, h):
            Bh = z+h*mp.re(B(z)); k_ = (n-1)*(2*w(z)-Bh*dw(z))/(2*w(z))+.5+mp.re(ee)-h*mp.diff(lambda s: mp.re(B(s)), z)/2
            return k_+(Bh*mp.im(B(z))/w(z) if isi else -h/2*w(z)*(mp.im(B(z))/w(z))**2)
        n = next(n for n in range(2, 30) if min(K(q, n, hs[0]) for q in zq) >= 1 and
                 all(n-1-(2*mp.im(B(q))/dw(q) if isi else 0) >= 2 for q in (z0, z1)))
        kmin = min(K(q, n, h) for q in zq for h in hs)
        rho = [w(q)**(n-1)*(mp.mpf(np.exp(-2*quad(lambda s: float(mp.im(B(s))/w(s)), 0, float(q))[0])) if isi else 1) for q in zq]
        Tay = [row0]
        for i in range(1, n): Tay.append(Tay[-1]*D/i)
        out = []
        for h in hs:
            M = mp.matrix(N+n, N+n)
            for i in range(N):
                for j in range(N): M[i, j] = (zz[i]+h*B(zz[i]))*D[i, j]-zeta*h/2*w(zz[i])*D2[i, j]
                M[i, i] += ee+h*mp.mpc(.3, .8)*mp.sin(2*zz[i])
                for u in range(n): M[i, N+u] = -zz[i]**u
            for u in range(n):
                for j in range(N): M[N+u, j] = Tay[u][0, j]
            r = mp.matrix(N+n, 1)
            for u in range(n): r[N+u] = 1                                  # p = 1 + z + ... + z^(n-1)
            y = mp.lu_solve(M, r)[:N]; y = mp.matrix(y)
            for _ in range(n): y = D*y
            val = [mp.fsum(b_*y[j] for j, b_ in enumerate(b)) for b in bary]
            out.append(mp.sqrt(mp.fsum(mp.mpf(float(c))*rr*abs(t)**2 for c, rr, t in zip(wt, rho, val))*(z1-z0)/2)/h)
        ok &= kmin >= 1 and abs(out[-1]/out[-2]-1) < .2
        info(f"zeta={'i' if isi else 1}: n={n}, min K = {mp.nstr(kmin, 4)}, ||v^(n)||_rho/h = {[mp.nstr(t, 5) for t in out]} for h = 1/20, 1/40, 1/80")
    mp.mp.dps = old; return ok
''')
rep("    return ok and ctrl\n\n# ---------------------------------------------------------------- claims 5, 6","    alg = claim4_algebra(); return claim4_apriori() and alg and ok and ctrl\n\n# ---------------------------------------------------------------- claims 5, 6")
rep('"transport theorem on model data (numerical illustration of a proved theorem)"','"transport theorem: symbolic check of its identities, numerical illustration on model data"')
open(p,'w').write(t)
E
python3 -I scripts/patch4.py out/verify.py; cd out; for c in 4 2; do timeout 110 python3 -I verify.py $c > ../runs/c$c.log 2>&1 & done; wait; tail -22 ../runs/c4.log | cut -c1-220; grep -E "Section|CLAIM" ../runs/c2.log
````

### TOOL RESULT  2026-12-23T22:38:24

````
[1]-  Exit 1                  timeout 110 python3 -I verify.py $c > ../runs/c$c.log 2>&1
[2]+  Done                    timeout 110 python3 -I verify.py $c > ../runs/c$c.log 2>&1
python 3.12.9 numpy 2.3.4 sympy 1.14.0 mpmath 1.4.1
    zeta=1j, e=0.0: |M_h - diag(e+j)|/h = ['7.637', '7.664', '7.676', '7.682'] for h = 1/40 .. 1/320
    zeta=1j, e=(0.13-0.21j): |M_h - diag(e+j)|/h = ['7.647', '7.669', '7.678', '7.683'] for h = 1/40 .. 1/320
    zeta=1.0, e=0.0: |M_h - diag(e+j)|/h = ['5.872', '5.897', '5.910', '5.916'] for h = 1/40 .. 1/320
    zeta=1.0, e=(0.13-0.21j): |M_h - diag(e+j)|/h = ['5.875', '5.898', '5.911', '5.917'] for h = 1/40 .. 1/320
    negative control (shifted diagonal is rejected): True
    symbolic: (3.1), (3.2) with the energy identity for K, and the recursion of Step 6: False
    negative control (wrong K is rejected): True
    zeta=i: n=4, min K = 3.112, ||v^(n)||_rho/h = ['23.587', '24.487', '24.871'] for h = 1/20, 1/40, 1/80
    zeta=1: n=3, min K = 2.518, ||v^(n)||_rho/h = ['6.2473', '6.6341', '6.8495'] for h = 1/20, 1/40, 1/80
CLAIM 4: FAIL  transport theorem: symbolic check of its identities, numerical illustration on model data  [4s]
SOME CLAIM FAILED
    polynomial identities of proof Section 2: True
CLAIM 2: PASS  lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)  [25s]
SELECTED CLAIMS PASS
````

## ASSISTANT  2026-12-23T22:38:29

The new numerical test of the key bound holds, but one of the new symbolic checks fails. I need to know whether that's a bug in the check or an error in the proof, so I'm isolating it.

### TOOL CALL Bash  2026-12-23T22:38:31

````
command:
cd /WORK/PC-9005749
cat > scripts/dbg.py <<'E'
import sys
t=open(sys.argv[1]).read(); i=t.index("def claim4_algebra"); j=t.index("def claim4_apriori"); s=t[i:j]
import sympy as sp
def info(x): print(x)
s=s.replace("            ok &= rest.coeff(","            print(zeta,n,'31',rest.coeff(v.diff(z,n+1)),rest.coeff(v.diff(z,n+2)),sp.expand(rest.subs(h,0)))\n            ok &= rest.coeff(")
s=s.replace("        ok &= defect(K) == 0;","        print(zeta,'K',defect(K))\n        ok &= defect(K) == 0;")
s=s.replace("            ok &= sp.expand(ser","            print(zeta,i,'rec',sp.expand(ser.coeff_monomial(t**i)-(i+1)*a_i*vs[i+1]-R))\n            ok &= sp.expand(ser")
exec(s); claim4_algebra()
E
python3 -I scripts/dbg.py out/verify.py | cut -c1-400
````

### TOOL RESULT  2026-12-23T22:38:33

````
I 2 31 0 0 0
I 3 31 0 0 0
I 5 31 0 0 0
I K h*n*y1(z)*re(Derivative(w(z), z)*Derivative(y2(z), z))/2 + h*n*y1(z)*im(Derivative(w(z), z)*Derivative(y1(z), z))/2 - h*n*y1(z)*Derivative(w(z), z)*Derivative(y2(z), z)/2 - h*n*y2(z)*re(Derivative(w(z), z)*Derivative(y1(z), z))/2 + h*n*y2(z)*im(Derivative(w(z), z)*Derivative(y2(z), z))/2 + h*n*y2(z)*Derivative(w(z), z)*Derivative(y1(z), z)/2 - h*Bi(z)*y1(z)*re(Derivative(y2(z), z)) - h*Bi(z)*y
I 0 rec 0
I 1 rec 0
I 2 rec 0
I 3 rec 0
I 4 rec 0
1 2 31 0 0 0
1 3 31 0 0 0
1 5 31 0 0 0
1 K -h*n*y1(z)*re(Derivative(w(z), z)*Derivative(y1(z), z))/2 + h*n*y1(z)*im(Derivative(w(z), z)*Derivative(y2(z), z))/2 + h*n*y1(z)*Derivative(w(z), z)*Derivative(y1(z), z)/2 - h*n*y2(z)*re(Derivative(w(z), z)*Derivative(y2(z), z))/2 - h*n*y2(z)*im(Derivative(w(z), z)*Derivative(y1(z), z))/2 + h*n*y2(z)*Derivative(w(z), z)*Derivative(y2(z), z)/2 - h*Bi(z)*y1(z)*re(Derivative(y2(z), z)) - h*Bi(z)*
1 0 rec 0
1 1 rec 0
1 2 rec 0
1 3 rec 0
1 4 rec 0
symbolic: (3.1), (3.2) with the energy identity for K, and the recursion of Step 6: False
negative control (wrong K is rejected): True
````

### TOOL CALL Bash  2026-12-23T22:38:46

````
command:
cd /WORK/PC-9005749
cat > scripts/patch5.py <<'E'
import sys
p=sys.argv[1]; t=open(p).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rep("        def defect(KK): return sp.simplify(sp.expand(sp.re(expr)-","        real = sp.expand((expr+expr.subs(sp.I, -sp.I))/2)                # every symbol is real, so this is Re\n        def defect(KK): return sp.simplify(sp.expand(real-")
open(p,'w').write(t)

q=sys.argv[2]; t=open(q).read()
rep("**Proof.** C, C1, ... denote constants independent of h, x (and C' is independent of n as well).",
"""**Proof.** *Order of the choices.* The constants are chosen in this order.
1. The set Omega is given first, with the data w, e, B, G. This fixes sup |B|, sup |B'|, sup |e|, sup |beta| over I x Omega x [0,1], the number c0 = min_I (2w - z w') > 0, and a number c1 > 0 with |w'| >= c1 near both ends.
2. Then a bound h1 for h is fixed (Step 3). It depends only on the data of item 1.
3. Then n >= n0 is fixed, large compared with the data of item 1 (Steps 2, 3 and 4). It does not depend on h in (0, h1] or on x in Omega.
4. Then h0 <= h1 is fixed (Steps 5 and 6). It may depend on n.

C, C1, ... denote constants independent of h and x. They may depend on n. The constant C' in Step 3 is independent of n as well.""")
rep("4. **Relation to rigorous work.**","""4. **Classical theorems of the same type.** Theorem 4 has the form known for Schroedinger operators -h^2 Delta + V(x) near a nondegenerate critical point of V. There the resonances form a lattice E_0 - ih sum_j lambda_j (1/2 + alpha_j) up to o(h). According to the introduction of Bony, Fujiie, Ramond and Zerzeri (arXiv:1610.06384), this was proved for globally analytic
V by Sjoestrand for a general nondegenerate critical point and by Briet, Combes and Duclos under a virial condition, and it was extended to larger discs by Kaidi and Kerdelhue. We know these older papers only through that description. These theorems do not apply directly here, for three reasons. They concern operators on R^n whose
resonances are defined by analytic distortion at infinity, while here the ends are horizons and the condition is smoothness across them. Their spectral parameter enters linearly, while omega enters (4.1) and (4.2) quadratically and through k. The problem here consists of two equations coupled by the separation constant K. Theorem 3 is a self-contained replacement.
5. **Relation to rigorous work on black holes.**""")
rep("5. **What stays open.**","6. **What stays open.**")
open(q,'w').write(t)
E
python3 -I scripts/patch5.py out/verify.py out/proof.md
cd out; for c in 4 1; do timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1 & done; wait; tail -7 ../runs/c4.log | cut -c1-200; grep CLAIM ../runs/c1.log; sed -n 1361,1366p /PAPERS/1610.06384.txt; rm -rf __pycache__; ls
````

### TOOL RESULT  2026-12-23T22:38:53

````
[1]-  Done                    timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1
[2]+  Done                    timeout 100 python3 -I verify.py $c > ../runs/c$c.log 2>&1
    negative control (shifted diagonal is rejected): True
    symbolic: (3.1), (3.2) with the energy identity for K, and the recursion of Step 6: True
    negative control (wrong K is rejected): True
    zeta=i: n=4, min K = 3.112, ||v^(n)||_rho/h = ['23.587', '24.487', '24.871'] for h = 1/20, 1/40, 1/80
    zeta=1: n=3, min K = 2.518, ||v^(n)||_rho/h = ['6.2473', '6.6341', '6.8495'] for h = 1/20, 1/40, 1/80
CLAIM 4: PASS  transport theorem: symbolic check of its identities, numerical illustration on model data  [4s]
SELECTED CLAIMS PASS
CLAIM 1: PASS  equatorial orbit, factorised potentials, single-barrier condition (C)  [6s]
SELECTED CLAIMS PASS
J. Sjöstrand, Semiclassical resonances generated by nondegenerate
critical points , Pseudodifferential operators (Oberwolfach, 1986), Lecture
Notes in Math., vol. 1256, Springer, 1987, pp. 402–429.

[25]

README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-23T22:38:56

Claim 4 now passes, with a meaningful control. The proof itself needed no correction. I'm updating the remaining deliverables and doing the full rerun.

### TOOL CALL Bash  2026-12-23T22:39:10

````
command:
cd /WORK/PC-9005749
(cd out && timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?) &
cat > scripts/patch6.py <<'E'
import json,sys
def edit(p,R):
    t=open(p).read()
    for a,b in R:
        assert t.count(a)==1,(p,t.count(a),a); t=t.replace(a,b)
    open(p,'w').write(t)
now=sys.argv[1]
edit('out/README.md',[
("- Numerical illustrations of proved statements: the 60-digit tests in claims 2 and 3, and claims 4, 5 and 6.",
"- Symbolic checks for claim 4: the differentiated equation (3.1), the energy identity with its coefficient K, and the recursion at the horizons.\n- Numerical illustrations of proved statements: the 60-digit tests in claims 2 and 3, the model computations in claim 4 (the matrix M and the key bound (3.4)), and claims 5 and 6."),
("Limits of the numerics.","What is not machine checked. Sections 3 to 5 of the proof are a written analytic argument. The program checks their algebra, but not the estimates, the limits or the continuity arguments. These need a human reader. Section 3 is the part to read first.\n\nLimits of the numerics."),
("The mode solver works in double precision. It resolves rc/rC up to 40 in the tests here.","The mode solver works in double precision. The largest rc/rC that it resolved in the tests here is 40. This is a limit of the solver, not of the theorem."),
("proved a quantisation condition for small a only.","proved a quantisation condition for small a only.\nThe lattice form of the modes is classical for Schroedinger operators near a nondegenerate critical point of the potential (see Remark 4 in Section 6 of the proof, which also says why those theorems do not apply directly)."),
("may grow near extremality or for small Lambda m^2.","may grow near extremality or for small Lambda m^2. The question does not ask for uniformity."),
])
edit('out/sources.md',[("States the known theorems on resonances of Schrodinger operators generated by a nondegenerate maximum. Not used in the proof.",
"Describes the classical theorems of Sjoestrand, of Briet, Combes and Duclos, and of Kaidi and Kerdelhue on resonances generated by a nondegenerate critical point. Those older papers were not opened and are mentioned only through this description. Used for Remark 4 in Section 6 of the proof, not used in the proof itself.")])
L=open('out/log.md').read().rstrip()+f"""
- 2026-12-23 22:37. Read a review report on this folder. No fatal problem, six minor points. Public issue search repeated: no issue names this problem.
- 2026-12-23 {now}. Changes after the report. (1) The checker label for claim 2 named the wrong section of the proof. Corrected to Section 2. A comment in claim 4 had the same kind of error and is corrected to Section 3. (2) Section 3 was not machine checked. The checker now verifies (3.1), the energy identity with K and the end recursion symbolically, and tests the bound (3.4) numerically in 40 digits. The estimates remain a written proof, and the README says so. (3) The order in which the constants are chosen is stated at the start of the proof of Theorem 3. (4) A remark on the classical critical point theorems and why they do not apply directly was added. (5) and (6) The README states more clearly the limit of the solver and that uniformity is not claimed.
- The first version of the new symbolic check failed. The cause was the check, not the proof: sympy does not know that derivatives of real functions are real, so real parts were left unevaluated. With explicit conjugation the identity holds and a wrong K is rejected.
- No statement of a theorem changed. Full checker run after the changes: all claims pass.
"""
open('out/log.md','w').write(L)
s=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')][:-1]
d=json.load(open('out/summary.json')); d['sources']=s
d['checker_note']="The program checks the polynomial identities and Sturm root counts exactly, checks the algebra of the transport theorem symbolically, tests the geometric lemmas on 150 random rational triples, and compares computed modes with the theorem, including a direct integration of the original separated equations. The analytic estimates are proved in writing and are not machine checked."
d['notes'].insert(5,"The lattice form is classical for Schroedinger operators near a nondegenerate critical point. Those theorems do not apply directly, because the ends are horizons, omega enters nonlinearly, and two equations are coupled by the separation constant.")
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I scripts/patch6.py "$(date -u +%H:%M)"; wait
cd out; rm -rf __pycache__; grep -E "CLAIM|ALL|control" check_output.txt | cut -c1-150
grep -nE ";|notes_statement\.md|notes_plan\.md|notes_literature\.md|notes_review\.md|list_issues\.py|/lvm|user" README.md log.md sources.md proof.md summary.json check_output.txt | head
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']),len(d['sources']),len(d['notes']))"
echo "Review points fixed, checker extended (claim 4 symbolic + bound 3.4). [setup value]." >> ../notes.md
````

### TOOL RESULT  2026-12-23T22:39:52

````
exit 0
[1]+  Done                    ( cd out && timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $? )
    negative control (artificial mu with a second barrier is detected): True
CLAIM 1: PASS  equatorial orbit, factorised potentials, single-barrier condition (C)  [6s]
    negative control (lambda < 0.999 kappa_- is violated): True
CLAIM 2: PASS  lambda < kappa_- on the whole subextremal region (exact identities and Sturm counts)  [30s]
    negative control (shifted zeroth order term is detected): True
CLAIM 3: PASS  separation, conjugated equations, symbols e_r and e_a  [34s]
    negative control (shifted diagonal is rejected): True
    negative control (wrong K is rejected): True
CLAIM 4: PASS  transport theorem: symbolic check of its identities, numerical illustration on model data  [37s]
    direct integration of the original equations at k=6: Wronskians 9.5e-10, 2.9e-12, control at a wrong frequency 8.8e-03, 7.6e-03
CLAIM 5: PASS  lattice sigma = k/L + lambda((j'+1/2) - i(j+1/2)) + O(1/k) (numerical illustration)  [39s]
    negative control (first overtone at (1,1.05,2) lies outside the strip): True
CLAIM 6: PASS  a mode with -kappa_-/2 < Im sigma < 0 for every tested geometry (numerical illustration)  [42s]
ALL CLAIMS PASS
[setup value] full solution 96 10 7
````

## ASSISTANT  2026-12-23T22:39:57

I've dealt with all six points in the review. The full checker run passes all six claims in 42 seconds. No theorem or claim changed.

1. **Wrong section label:** the claim 2 output now names Section 2 of the proof. A comment in claim 4 had the same kind of mistake, and I fixed that too.
2. **Section 3 not machine checked:** the checker now verifies the algebra of Section 3 symbolically and tests its key bound numerically in 40 digits. The analytic estimates are still only a written proof, so an expert should read Section 3. The README and `summary.json` now say this.
3. **Order of constants:** this is now stated at the start of the proof of Theorem 3.
4. **Classical theorems:** a new remark names the earlier critical-point resonance theorems and explains why they don't apply directly. I haven't opened those older papers, so the text says they are described through arXiv:1610.06384.
5. **Solver limit:** the README now says that rc/rC = 40 is a limit of the double-precision solver, not of the theorem.
6. **Uniformity:** the README now says that uniformity in the parameters is not claimed and that the question does not ask for it.

My first version of the new symbolic check failed. The fault was in how the check took real parts, not in the proof, and `log.md` records it.

Done.
