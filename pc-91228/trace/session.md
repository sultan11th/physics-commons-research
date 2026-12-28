# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91228. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T22:50:14 to 2026-12-27T23:10:04.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T22:50:14

[Instruction text removed. It starts the work on PC-91228 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T22:50:17

````
command:
cd /WORK/PC-9010979; date -u; ls -la . input out 2>/dev/null; wc *.md input/*; cat notes_plan.md; ls notes.md
````

### TOOL RESULT  2026-12-27T22:50:17

````
Exit code 2
Sun Dec 27 22:50:17 UTC 2026
.:
total 124
drwxrwxr-x   6 user user  4096 Dec 27 22:50 .
drwxrwxr-x 950 user user 36864 Dec 27 22:48 ..
-rw-rw-r--   1 user user  6394 Dec 27 20:46 notes_statement.md
-rw-rw-r--   1 user user  2833 Dec 27 22:43 code_search.md
drwxrwxr-x   3 user user  4096 Dec 27 22:45 dl
drwxrwxr-x   2 user user  4096 Dec 27 20:40 input
drwxrwxr-x   2 user user  4096 Dec 27 20:46 out
-rw-rw-r--   1 user user  3942 Dec 27 20:46 notes_plan.md
-rw-rw-r--   1 user user  7359 Dec 27 22:50 notes_literature.md
-rw-rw-r--   1 user user  2883 Dec 27 20:44 probe_norms.py
-rw-rw-r--   1 user user  2932 Dec 27 20:44 probe_weight.py
drwxrwxr-x   2 user user  4096 Dec 27 22:48 runs

input:
total 68
drwxrwxr-x 2 user user  4096 Dec 27 20:40 .
drwxrwxr-x 6 user user  4096 Dec 27 22:50 ..
-rw-rw-r-- 1 user user     2 Dec 27 20:40 accepted_results.json
-rw-rw-r-- 1 user user  6751 Dec 27 20:40 problem.json
-rw-rw-r-- 1 user user  1410 Dec 27 20:40 proposal_comments.md
-rw-rw-r-- 1 user user 36198 Dec 27 20:40 proposal_issue.md
-rw-rw-r-- 1 user user    70 Dec 27 20:40 related_index.md
-rw-rw-r-- 1 user user     2 Dec 27 20:40 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 20:46 .
drwxrwxr-x 6 user user 4096 Dec 27 22:50 ..
-rw-rw-r-- 1 user user  856 Dec 27 22:50 log.md
-rw-rw-r-- 1 user user 2813 Dec 27 22:50 sources.md
   66  1095  6394 notes_statement.md
   19   104  2833 code_search.md
   50   636  3942 notes_plan.md
   46  1115  7359 notes_literature.md
    0     1     2 input/accepted_results.json
    8   670  6751 input/problem.json
   20   235  1410 input/proposal_comments.md
  161  4497 36198 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  528 10765 79510 total
[setup line removed]

## Main target
Theorem (answer YES). For every theta = (r_min, sigma_min, sigma_max, eta_min, eta_max) there is an explicit C(theta) < infinity with
||G||_{inf->inf} <= C(theta) for all N >= 2 and all configurations in C_N(theta), where G = (PAP)^+, A = diag(eta) + J.

## What counts as settled
A complete proof for every theta, every N, every admissible configuration, with the neutrality correction included.
The proposal asks to "exhibit" C(theta), so the constants should be made explicit. No periodicity, density or parameter restriction.

## Routes
Route A (best, every step known or routine, full write-up in notes_statement.md):
1. Rewrite the neutral problem as a PDE for psi = lambda + Coulomb potential, a nonlocal Schroedinger equation. Routine.
2. Take a positive weight Gamma solving a LOCAL Schroedinger equation with small coupling kappa and zero total flux. Known (max principle, Newton potentials).
3. |grad log Gamma| <= C sqrt(kappa). Known (Harnack and gradient estimate for positive solutions with bounded potential). An elementary proof is sketched.
4. Test the psi equation with Gamma psi. All bad terms are O(sqrt(kappa)) times good terms. Routine (Gaussian Poincare, Cauchy-Schwarz).
5. The right side is finite uniformly because sum_i Gamma_i/eta_i = |B_ell|/(4 pi) exactly. Routine. This is the key point.
6. Local L2 bound on psi at every centre gives |psibar_i| <= C ||f||, hence |q_i| <= C ||f||. Routine.
Route B: compactness and multi-scale amplification factors 1 + C R^(-delta). Several open steps. Not needed.
Route C (answer NO): nested shells o
[... 2355 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:50:17

````
command:
cd /WORK/PC-9010979; python3 -I /TOOLS/list_issues.py PC-9010979 | head -40; cat notes_statement.md notes_literature.md | head -c 30000
````

### TOOL RESULT  2026-12-27T22:50:18

````
0 issue(s) name PC-9010979
# Brief: PC-9010979, prove YES

## Exact statement
Atoms r_i in R^3, |r_i - r_j| >= r_min, sigma_i in [sigma_min, sigma_max], eta_i in [eta_min, eta_max], all bounds positive and finite.
g_i = (2 pi sigma_i^2)^(-3/2) exp(-|x-r_i|^2/(2 sigma_i^2)). J_ij = double integral g_i(x) g_j(y)/|x-y|, that is J_ii = 1/(sigma_i sqrt(pi)),
J_ij = erf(r_ij/(sqrt2 gamma_ij))/r_ij, gamma_ij^2 = sigma_i^2+sigma_j^2. A = diag(eta)+J, P = I - 11^T/N,
G = A^-1 - (A^-1 1)(A^-1 1)^T/(1^T A^-1 1) = (PAP)^+.
Question: for EVERY theta is there C(theta), independent of N >= 2 and the configuration, with max_i sum_j |G_ij| <= C(theta)?
Success = full proof with an explicit C(theta), covering G itself (not only A^-1), no extra assumptions.
Full text: input/proposal_issue.md (sections Statement, How an answer can be checked).

## Proof (worked out at preparation, recheck every line)
Notation: ubar_i = int g_i u. C = constants depending on theta only. f = -chi, |f_i| <= F.
1. PDE. q = G f solves eta_i q_i + (Jq)_i + lambda = f_i, sum q_i = 0. Put psi(x) = lambda + int sum_j q_j g_j(y)/|x-y| dy.
   Then psibar_i = lambda + (Jq)_i = f_i - eta_i q_i, and
   -Lap psi + 4 pi sum_i eta_i^-1 psibar_i g_i = 4 pi sum_i eta_i^-1 f_i g_i.
   At infinity psi = lambda + O(r^-2), grad psi = O(r^-3) because the total charge is zero.
2. Weight. V = 4 pi sum_i g_i/eta_i. Hard core gives 0 < V <= V_*(theta). Fix x0, small kappa, ell = kappa^(-1/2), s = indicator of B(x0,ell).
   Want Gamma > 0 with -Lap Gamma + kappa V Gamma = kappa s and zero flux at infinity.
   Gamma = Gamma0 + c w. Gamma0 = decaying solution (>= 0). w solves -Lap w + kappa V w = 0, w -> 1, 0 < w <= 1.
   Outward flux of -grad Gamma0 is Phi0 = kappa int s - kappa int V Gamma0 >= 0. Outward flux of grad w is kappa int V w > 0. Take c = Phi0/(kappa int V w).
   c may be huge for few atoms. This is harmless, since only the next line is used. Integrating:
   int V Gamma = int s = |B_ell|, so sum_i Gammabar_i/eta_i = |B_ell|/(4 pi). (KEY)
3. Log-gradient. On B(x0,ell), Gamma >= c0(V_*) > 0 by comparison with the Dirichlet solution on B(x0,2 ell) with constant potential kappa V_*.
   So s <= b Gamma with b <= 1/c0 and Gamma solves Lap Gamma = U Gamma with |U| <= C kappa. Harnack plus the interior gradient estimate at
   scale ell give |grad Gamma| <= L Gamma, L = C sqrt(kappa). Hence Gamma(x) <= Gamma(y) exp(L|x-y|).
   Elementary explicit Harnack: if |U| <= u0 then Gamma(x) cosh(sqrt(u0) t) is subharmonic and Gamma(x) cos(sqrt(u0) t) is superharmonic in (x,t) in R^4
   (|t| < pi/(2 sqrt(u0))). Use the mean value property for both.
4. Test with Gamma psi. Boundary terms vanish (Gamma -> c, grad Gamma = O(r^-3), zero flux). Exact identity:
   int Gamma |grad psi|^2 + (kappa/2) int s psi^2 + 4 pi sum_i eta_i^-1 psibar_i int g_i Gamma psi
     = (kappa/2) int V Gamma psi^2 + 4 pi sum_i eta_i^-1 f_i int g_i Gamma psi.
   Good quantity: E = int Gamma |grad psi|^2 + 4 pi sum_i eta_i^-1 Gammabar_i psibar_i^2.
5. Bad terms.
   (a) int g_i Gamma psi = Gammabar_i psibar_i + Cov_i, |Cov_i| <= (Var_i Gamma)^(1/2) (Var_i psi)^(1/2) (variances under g_i).
       Gaussian Poincare: Var_i psi <= sigma_i^2 int g_i |grad psi|^2, Var_i Gamma <= C kappa Gammabar_i^2 (log-Lipschitz).
       Gammabar_i g_i(x) <= C Gamma(x) exp(L|x-r_i|) g_i(x), and sum_i exp(L|x-r_i|) g_i(x) <= C by hard core.
       So 4 pi sum eta_i^-1 |psibar_i Cov_i| <= C sqrt(kappa) E.
   (b) int g_i Gamma psi^2 <= 2 psibar_i^2 int g_i Gamma + 2 int g_i Gamma |psi - psibar_i|^2. The last factor needs Gamma pulled out of the integral:
       Gamma <= C Gamma(r_i) exp(L|x-r_i|), and exp(L|x-r_i|) g_i needs a weighted Poincare inequality. Clean way: exp(L|y|) g_i <= C times a Gaussian
       of width 2 sigma_i. Use Poincare for the wider Gaussian g~_i, and compare the two means by |psibar_i - mean~|^2 <= C Var~.
       Result: (kappa/2) int V Gamma psi^2 <= C kappa E.
   (c) Source: <= E/4 + C F^2 sum_i Gammabar_i/eta_i = E/4 + C F^2 |B_ell|
[... 9742 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:50:20

````
command:
cd /WORK/PC-9010979; cat input/proposal_comments.md; fold -s -w 220 input/proposal_issue.md | head -c 24000
````

### TOOL RESULT  2026-12-27T22:50:20

````
# Comments on proposal #10979 (1)

## Schuture, 2026-12-27T19:40:36Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

An automatic text comparison found listed problems that may be related (this is only a hint; a maintainer will check whether they overlap):
- issue #10970: Assuming TC^0 != NC^2, can DLOGTIME-uniform TC^0 circuits approximate solvated periodic QEq energies within 2^{-4}?, similarity 0.34
If your problem is a variant or refinement of one of these, it helps to say how it differs.

If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.</sub>
# [New problem] Is the l_inf non-local charge-transfer susceptibility of 3D Gaussian-charge QEq uniformly bounded in system size?

### Field

Machine learning force fields and mathematical computational chemistry; fourth-generation electrostatic potentials (Gaussian-charge equilibration, 4G-HDNNP, ACKS2, and self-consistent MLIPs), non-local charge 
redistribution, and stability of long-range electrostatics in biomolecular and enzymatic catalysis modeling

### Statement

**Variational Gaussian-charge equilibration (QEq) in fourth-generation MLFFs.** In fourth-generation machine learning force fields such as 4G-HDNNP (Ko, Finkler, Goedecker, and Behler 2021, Eqs. (1)–(8); Gubler et al. 
2024; Kocer et al. 2025), atomic electronegativities $\chi_i = \chi_{\mathrm{NN}}(\mathcal{D}_i^{[r_c, T]})$ are predicted by a local (depth-$T$, cutoff-$r_c$) invariant or equivariant neural network, while the atomic 
partial charges $\mathbf{q} = (q_1, \dots, q_N)^\top \in \mathbb{R}^N$ are determined globally by minimizing a quadratic Gaussian-charge equilibration energy under a fixed total charge $Q_{\mathrm{tot}} \in \mathbb{R}$. 
Working in atomic units ($4\pi\varepsilon_0 = 1$, $e = 1$), consider $N \ge 2$ atoms with Cartesian positions $\mathbf{r}_1, \dots, \mathbf{r}_N \in \mathbb{R}^3$, Gaussian charge widths $\sigma_1, \dots, \sigma_N > 0$ 
(representing normalized isotropic densities $g_i(\mathbf{r}) = (2\pi\sigma_i^2)^{-3/2} \exp(-|\mathbf{r} - \mathbf{r}_i|^2 / (2\sigma_i^2))$), and positive atomic chemical hardnesses $\eta_1, \dots, \eta_N > 0$ 
(denoted $J_i$ in Ko et al. 2021, Eq. (2)). The QEq energy functional (Ko et al. 2021, Eqs. (2)–(4)) is

```math
E_{\mathrm{QEq}}(\mathbf{q}; \boldsymbol{\chi}) := \frac{1}{2}\,\mathbf{q}^\top A\,\mathbf{q} + \boldsymbol{\chi}^\top \mathbf{q}, \qquad A := K + J,
```

where $K := \operatorname{diag}(\eta_1, \dots, \eta_N)$ and the Gaussian-charge Coulomb matrix $J \in \mathbb{R}^{N \times N}$ has entries (Ko et al. 2021, Eq. (6); Erhard et al. 2026, Eq. (2))

```math
J_{ij} := \begin{cases} \dfrac{1}{\sigma_i\sqrt{\pi}}, & i = j, \\[10pt] \dfrac{\operatorname{erf}\!\bigl(r_{ij}/(\sqrt{2}\,\gamma_{ij})\bigr)}{r_{ij}}, & i \neq j, \end{cases} \qquad r_{ij} := |\mathbf{r}_i - 
\mathbf{r}_j|, \quad \gamma_{ij} := \sqrt{\sigma_i^2 + \sigma_j^2}.
```

(The off-diagonal expression matches $\frac{2}{\pi}\int_0^\infty \frac{\sin(kr_{ij})}{kr_{ij}} e^{-\gamma_{ij}^2 k^2/2}\,\mathrm{d}k$, whose $r_{ij} \to 0^+$ limit is $\frac{\sqrt{2}}{\gamma_{ii}\sqrt{\pi}} = 
\frac{1}{\sigma_i\sqrt{\pi}}$.) Since $J$ is the Gram mat
[... 21355 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:50:21

````
command:
cd /WORK/PC-9010979; cat out/log.md out/sources.md; python3 -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:1500])"; cat runs/norms.log | tail -40; ls runs; python3 -V; python3 -c "import numpy,scipy,mpmath;print(numpy.__version__,scipy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-27T22:50:22

````
# Log

- 2026-12-27 20:46 UTC. Read the statement and the source equations. Four public searches found no proof or refutation of the uniform bound.
- 2026-12-27 20:46 UTC. Tested balls, shells, random dilutions, Cantor dust and dyadic clusters up to 4096 atoms. No divergence of the response norm was seen.
- 2026-12-27 20:46 UTC. Found a proof route for the answer Yes. It is an energy estimate weighted by a positive solution of a local Schrödinger equation with zero flux. A grid test confirmed the weighted identity. The proof still needs explicit constants and a second check.

- 2026-12-27 22:50 UTC. Prior-work search finished. No public proof or refutation of the uniform bound was found. The closest results are screening theorems for grounded balls, which need a periodic lattice or a lower bound on the density. Two theses could not be opened.
# Sources opened

- https://arxiv.org/abs/2009.06484 (Ko et al.). Read Eqs. (2) to (6). Taken: the charge equilibration energy and the matrix A.
- https://arxiv.org/abs/2612.30432 (Erhard et al.). Read the abstract and the formula for J_ij. Taken: the same Gaussian Coulomb matrix.
- https://arxiv.org/abs/2403.02155 (Gubler et al.). Read one passage. Taken: the remark that conjugate gradient iterations increase slightly with the number of particles.
- https://arxiv.org/abs/2603.14700 (Baldwin et al.). Read the abstract. Taken: the remark that fundamental limitations are not yet well understood.
- https://arxiv.org/abs/2406.10915 (Thomas, Baldwin, Csányi, Ortner). Read Section 3.1 with Theorem 4. Taken: locality of electronic-structure terms with the Coulomb energy kept explicit. It gives no bound on the charge equilibration response.
- https://arxiv.org/abs/1509.06753 (locality of the Thomas-Fermi-von Weizsäcker equations). Read the abstract. Taken: a pointwise stability estimate for a different model.
- https://arxiv.org/abs/1603.06750 (Höfer and Velázquez). Read Section 1.4, Corollary 4.2, Lemma 4.13, Remark 4.14 and Section 6. Taken: exponential screening by an energy argument for a periodic lattice of grounded balls.
- https://www.wias-berlin.de/people/koenig/www/FG/NV2.pdf (Niethammer and Velázquez, Screening in Interacting Particle Systems, published version doi 10.1007/s00205-005-0401-6). Read the preprint copy in full. Taken: Theorem 3.2, its density hypothesis (H4) and the clustered counterexample of Section 3.3.
- https://arxiv.org/abs/1509.06753 (Nazar and Ortner). Now also read Theorem 5, Corollary 8 and the statements of Lemmas 14 to 16. Taken: weighted energy estimates with slowly varying weights for a different model.
- https://arxiv.org/abs/2406.10915. Now also read Section 3.3 with Theorem 8 and Remark 11. Taken: the remark that the dependence on system size is a weakness of their results.
- https://arxiv.org/abs/1810.03342 (reduced Hartree-Fock screening). Read Remarks 1.4 and 1.6. Taken: exponential decay of the screened response for periodic crystals at positive temperature.
- https://arxiv.org/abs/0911.1815 (penalized Lebesgue constant). Read Section 5 up to Theorem 5.1. Taken: stability of surface splines under a local density condition.
- https://arxiv.org/abs/1807.09575 (greedy regularized kernel interpolation). Read Remark 11. Taken: a Lebesgue constant bound with a factor sqrt(n).
- https://arxiv.org/abs/2611.03687 (samQEq). Read Section 6.1. Taken: only positive definiteness and diagonal dominance conditions are given.
- https://arxiv.org/abs/2611.06575 (periodic electrostatics for latent charges). Read parts of Section III and Section VI with Proposition 7. Taken: a small wave number screening statement, with no finite size bound.
no : 9010979
id : PC-9010979
title : [New problem] Is the l_inf non-local charge-transfer susceptibility of 3D Gaussian-charge QEq uniformly bounded in system size?
type : pending proposal
proposal_issue : 10979
note : Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeh
[... 3345 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:53:45

````
command:
cd /WORK/PC-9010979; grep -n "^#" input/proposal_issue.md; awk '/How an answer/{p=1} p' input/proposal_issue.md | fold -s -w 220 | head -40; cat code_search.md | head -20; sed -n 1,20p runs/weight.log
````

### TOOL RESULT  2026-12-27T22:53:45

````
1:# [New problem] Is the l_inf non-local charge-transfer susceptibility of 3D Gaussian-charge QEq uniformly bounded in system size?
3:### Field
7:### Statement
85:### Best known result
103:### Why it matters
107:### How an answer can be checked
114:### Sources
137:### Materials
141:### Tools used
145:### AI trajectory
149:### Contributors
153:### Confirmation
158:### Credit consent
### How an answer can be checked

A rigorous mathematical-analysis proof is required, matching the exact logical negation between **Yes** and **No**:

- A complete proof of **Yes** must exhibit, for *every* tuple $\theta = (r_{\min}, \sigma_{\min}, \sigma_{\max}, \eta_{\min}, \eta_{\max})$ satisfying $r_{\min} > 0$, $0 < \sigma_{\min} \le \sigma_{\max} < \infty$, and 
$0 < \eta_{\min} \le \eta_{\max} < \infty$, a finite constant $C(\theta) < \infty$ and prove that $\|G\|_{\infty\to\infty} = \max_{1 \le i \le N} \sum_{j=1}^N |G_{ij}| \le C(\theta)$ holds for *every* $N \ge 2$ and 
*every* configuration in $\mathcal{C}_N(\theta)$ (without assuming periodicity, uniform density, bounded surface-to-volume ratio, small $\sigma_{\max}/r_{\min}$, large $\eta_{\min}$, or $\sigma_{\min} = \sigma_{\max}$ 
and $\eta_{\min} = \eta_{\max}$). Proving the bound only for periodic Bravais lattices, only for $\ell_2$ operator norm, only in the continuum limit $\sigma \to 0$, or only for $\|A^{-1}\|_{\infty\to\infty}$ without 
bounding the rank-one neutrality correction $(A^{-1}\mathbf{1})(A^{-1}\mathbf{1})^\top / (\mathbf{1}^\top A^{-1}\mathbf{1})$ is a partial result.
- A complete proof of **No** must fix one explicit tuple $\theta = (r_{\min}, \sigma_{\min}, \sigma_{\max}, \eta_{\min}, \eta_{\max})$ satisfying the strict inequalities above and construct an explicit sequence of 
configurations $\{(\mathbf{r}_i^{(k)}, \sigma_i^{(k)}, \eta_i^{(k)})\}_{i=1}^{N_k} \in \mathcal{C}_{N_k}(\theta)$ (verifying $|\mathbf{r}_i^{(k)} - \mathbf{r}_j^{(k)}| \ge r_{\min}$ for all $i \neq j$, $\sigma_i^{(k)} 
\in [\sigma_{\min}, \sigma_{\max}]$, and $\eta_i^{(k)} \in [\eta_{\min}, \eta_{\max}]$) together with a rigorous proof that $\lim_{k \to \infty} \|G^{(k)}\|_{\infty\to\infty} = \infty$ (equivalently, exhibiting 
sign/bounded vectors $\delta\boldsymbol{\chi}^{(k)} \in [-1, 1]^{N_k}$ with $\|G^{(k)}\delta\boldsymbol{\chi}^{(k)}\|_\infty \to \infty$). Demonstrating only that $\eta_{\min}\|G\|_{\infty\to\infty} > 4$ or that 
$\eta_{\min}\|G\|_{\infty\to\infty} \to \infty$ as $\eta_{\min} \to 0^+$ (varying $\theta$) does *not* prove **No**, nor does showing that the condition number $\kappa(PAP) = \Theta(N^{2/3})$ diverges.

### Sources

- T. W. Ko, J. A. Finkler, S. Goedecker, and J. Behler, *A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer*, Nat. Commun. **12**, 398 (2021), 
https://doi.org/10.1038/s41467-020-20427-2 / https://arxiv.org/abs/2009.06484 (Fig. 1, Sec. II, Eqs. (1)–(8)).
- M. Gubler, J. A. Finkler, M. R. Schäfer, J. Behler, and S. Goedecker, *Accelerating Fourth-Generation Machine Learning Potentials Using Quasi-Linear Scaling Particle Mesh Charge Equilibration*, J. Chem. Theory 
Comput. **20**, 7264–7271 (2024), https://doi.org/10.1021/acs.jctc.4c00334 / https://arxiv.org/abs/2403.02155 (Sec. III.1, Eqs. (16)–(19), Sec. IV).
- E. Kocer, A. Singraber, J. A. Finkler, P. Misof, T. W. Ko, C. Dellago, and J. Behler, *Iterative charge equilibration for fourth-generation high-dimensional neural network potentials*, J. Chem. Phys. **162**, 124106 
(2025), https://doi.org/10.1063/5.0252566 / https://arxiv.org/abs/2502.07907 (Sec. II.2, Eqs. (21)–(25), Sec. III.1).
- T. W. Ko, R. Liu, A. R. Mishra, Z. Yu, J. Qi, and S. P. Ong, *A Linear-Scaling, Charge-Aware Foundation Potential for Atomistic Simulations*, arXiv:2511.07249v3 (15 Aug 2026; preprint), 
https://arxiv.org/abs/2511.07249 (Sec. 2.1, Eqs. (1)–(3)).
- B. Cheng, *Latent Ewald summation for machine learning of long-range interactions*, npj Com
[... 5855 more characters cut ...]
````

### TOOL CALL Write  2026-12-27T22:53:51

````
file_path:
/WORK/PC-9010979/notes.md

content:
# Notes (session of 2026-12-27/28)

Route A, simplified. All constants explicit. Structure:
- H = {u in H1_loc, grad u in L2}. Contains constants. Weight Gamma in H: int grad G grad h + k int V G h = k int s h for all h in H.
  h = 1 gives KEY: int V G = int s. No decomposition Gamma0 + c w is needed.
- v = (1+mu^2 r^2)^-2, s := V* v - (1/k) Lap v = V* v (1+8 h(mu^2 r^2)), h(t) = (1-t)/(1+t)^2 in [-1/8, 1], mu^2 = 2 m^2/3, m^2 = k V*.
  So 0 <= s <= 9 V* v, int s = V* pi^2 / mu^3, Gamma >= v by comparison.
- Gradient: spherical means M(r) <= Gamma(x) sinh(mr)/(mr), plus Green formula for the gradient. L = 9 m sinh(2/3)/(2/3) <= 9.7 m.
- Weighted Poincare with h = sqrt(Gamma) (psi - psibar_i).
- Conclusion from the term i of the energy itself, centre x0 = r_i. No local L2 step.
- C = 1/eta_min + 540 sqrt(sigma_max/eta_min) A^(5/4), A = max(1, 4.05 sigma_max^5/(eta_min sigma_min^3 rho^3)), rho = min(r_min/2, sigma_min).
  No eta_max. Same C bounds A^-1 (add M far atoms, M -> infinity).
- N = 2: ||G|| = 1/(eta + J11 - J12) -> 1/eta as r_min -> 0, so the term 1/eta_min is needed.

````

### TOOL RESULT  2026-12-27T22:53:51

````
File created successfully at: /WORK/PC-9010979/notes.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-27T22:55:21

````
command:
mkdir -p /WORK/PC-9010979/out && cd /WORK/PC-9010979/out && cat > verify.py <<'EOF'
#!/usr/bin/env python3
"""Checks for the uniform sup-norm bound of the Gaussian QEq response matrix.

Run:  python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core, a few minutes)

What is rigorous here: CLAIM 2 (interval arithmetic) and the symbolic part of CLAIM 4.
Everything else is a floating-point TEST of statements whose proofs are in proof.md.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
import sys, time
import numpy as np
import sympy as sp
from mpmath import iv, mp
from scipy.integrate import solve_ivp, quad
from scipy.special import erf

T0 = time.time()
RNG = np.random.default_rng(20261227)
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- model
def coulomb(pos, sig):
    d = np.sqrt(((pos[:, None, :] - pos[None, :, :]) ** 2).sum(-1))
    gam = np.sqrt(sig[:, None] ** 2 + sig[None, :] ** 2)
    np.fill_diagonal(d, 1.0)
    J = erf(d / (np.sqrt(2) * gam)) / d
    np.fill_diagonal(J, 1 / (sig * np.sqrt(np.pi)))
    np.fill_diagonal(d, np.inf)
    return J, d.min()


def response(pos, sig, eta):
    J, dmin = coulomb(pos, sig)
    A = J + np.diag(eta)
    Ai = np.linalg.inv(A)
    Ai = (Ai + Ai.T) / 2
    a = Ai.sum(1)
    G = Ai - np.outer(a, a) / a.sum()
    return A, Ai, G, dmin


def supnorm(M):
    return np.abs(M).sum(1).max()


def A_theta(rmin, smin, smax, emin):
    rho = min(rmin / 2, smin)
    return max(1.0, 4.05 * smax ** 5 / (emin * smin ** 3 * rho ** 3))


def C_theta(rmin, smin, smax, emin):
    return 1 / emin + 540 * np.sqrt(smax / emin) * A_theta(rmin, smin, smax, emin) ** 1.25


# ---------------------------------------------------------------- configurations
def ball(a, m):
    g = np.arange(-m, m + 1)
    p = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T.astype(float)
    return a * p[(p ** 2).sum(1) <= m * m + 1e-9]


def random_hardcore(n, rmin, box):
    pts = []
    while len(pts) < n:
        x = RNG.uniform(0, box, 3)
        if all(((x - y) ** 2).sum() >= rmin ** 2 for y in pts):
            pts.append(x)
    return np.array(pts)


def families():
    one = np.ones
    b = ball(1.5, 4)
    yield "cubic ball a=s=1.5 eta=.05", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(1.5, 6)
    yield "cubic ball a=s=1.5 eta=.05", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(2.5, 6)
    yield "cubic ball a=2.5 s=1 eta=.5", b, one(len(b)), .5 * one(len(b))
    b = ball(1.5, 6)
    r = np.sqrt((b ** 2).sum(1)) / 1.5
    b = b[(np.floor(r) % 3) == 0]
    yield "nested shells", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(1.5, 7)
    b = b[RNG.random(len(b)) < .3]
    yield "random dilution", b, 1.5 * one(len(b)), .05 * one(len(b))
    c = ball(1.5, 2)
    b = np.vstack([c + np.array([12.0 * 2 ** k, 0, 0]) for k in range(12)])
    yield "dyadic clusters", b, 1.5 * one(len(b)), .05 * one(len(b))
    g = np.arange(20)
    b = np.array(np.meshgrid(g, g, [0])).reshape(3, -1).T * 1.2
    yield "square sheet, eta=.01", b, one(len(b)), .01 * one(len(b))
    b = np.zeros((400, 3)); b[:, 0] = np.arange(400)
    yield "chain, s in {.2,3}", b, np.where(np.arange(400) % 2, .2, 3.0), .05 * one(400)
    for t in range(3):
        n = 300
        b = random_hardcore(n, 1.0, 14.0)
        yield f"random mixed {t}", b, RNG.uniform(.5, 1.5, n), 10 ** RNG.uniform(-2, 1, n)
    n = 300
    b = random_hardcore(n, 1.0, 14.0)
    yield "eta from .1 to 1e6", b, RNG.uniform(.5, 1.0, n), 10 ** RNG.uniform(-1, 6, n)
    b = ball(1.0, 3)
    yield "tiny eta 1e-4", b, .7 * one(len(b)), 1e-4 * one(len(b))
    yield "two far atoms", np.array([[0, 0, 0], [1e4, 0, 0.]]), one(2), .1 * one(2)
    yield "two close atoms", np.array([[0, 0, 0], [1e-2, 0, 0.]]), one(2), .1 * one(2)


def claim1_and_6():
    worst = worstA = 0.0
    ok = okA = okp = True
    two_over_eta_violated = False
    for name, p, s, e in families():
        A, Ai, G, dmin = response(p, s, e)
        N = len(p)
        ng, na = supnorm(G), supnorm(Ai)
        C = C_theta(dmin, s.min(), s.max(), e.min())
        ok &= ng <= C
        okA &= na <= C
        worst, worstA = max(worst, ng / C), max(worstA, na / C)
        if ng > 2 / e.min():
            two_over_eta_violated = True
        if N <= 400:
            P = np.eye(N) - 1 / N
            M = P @ A @ P
            # Penrose identities, relative residuals
            r1 = np.abs(M @ G - P).max()
            r2 = np.abs(G.sum(1)).max() / ng
            okp &= r1 < 1e-7 and r2 < 1e-7
        print(f"    {name:28s} N={N:5d}  ||G||={ng:11.4f} ||A^-1||={na:11.4f}  C(theta)={C:.3e}")
    report(1, ok and okp, "TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all "
           f"families, max ratio {worst:.1e}. (PAP)G = P and G1 = 0 hold.")
    print(f"    negative control, bound 2/eta_min instead of C(theta): "
          f"{'violated, as it must be' if two_over_eta_violated else 'NOT violated'}")
    RESULT["nc1"] = two_over_eta_violated
    # A^-1 as a limit of G with far atoms, and the pair formula
    n = 40
    p = random_hardcore(n, 1.2, 8.0); s = RNG.uniform(.6, 1.2, n); e = RNG.uniform(.05, 1, n)
    _, Ai, _, _ = response(p, s, e)
    errs = []
    for M in (20, 80, 320):
        far = np.zeros((M, 3)); far[:, 0] = 1e9 * (1 + np.arange(M))
        _, _, G, _ = response(np.vstack([p, far]), np.r_[s, .6 * np.ones(M)], np.r_[e, .05 * np.ones(M)])
        errs.append(np.abs(G[:n, :n] - Ai).max())
    lim_ok = errs[0] > errs[1] > errs[2] and errs[2] < .2 * errs[0]
    pair_ok, best = True, 0
    for r in (1e-3, .1, 1.0, 5.0):
        _, _, G, _ = response(np.array([[0, 0, 0], [r, 0, 0.]]), np.ones(2), .1 * np.ones(2))
        exact = 1 / (.1 + 1 / np.sqrt(np.pi) - erf(r / 2) / r)
        pair_ok &= abs(supnorm(G) / exact - 1) < 1e-9
        best = max(best, .1 * supnorm(G))
    pair_ok &= best > 1 - 1e-5
    report(6, okA and lim_ok and pair_ok, "TEST of the corollaries: ||A^-1|| <= C(theta) in all families, "
           f"G with M far atoms tends to A^-1 (errors {errs[0]:.1e}, {errs[1]:.1e}, {errs[2]:.1e}). "
           f"The pair formula holds and eta*||G|| reaches {best:.6f}.")


# ---------------------------------------------------------------- claim 2, interval arithmetic
def constants(c_num, c_den, verbose=False):
    """All scalar inequalities of proof.md, Section 7, with outward rounded intervals.
    c = c_num/c_den is the value of L*sigma_max*sqrt(A). Returns (ok, dictionary)."""
    iv.dps = 40
    q = lambda a, b=1: iv.mpf(a) / iv.mpf(b)
    c = q(c_num, c_den)
    out, ok = {}, True
    # gradient constant: 9 sinh(2/3)/(2/3) <= 9.7
    x = q(2, 3)
    Lm = 9 * (iv.exp(x) - iv.exp(-x)) / 2 / x
    out["L/m"] = Lm; ok &= bool(Lm.b <= q(97, 10).a)
    y = c * c                                       # largest value of (L sigma_i)^2
    ech = lambda t: (1 + t) * iv.exp(t / 2)         # E cosh(sqrt(t)|n|), n standard normal in R^3
    tau2 = 2 * ech(y) - 4 * ech(y / 4) + 2
    out["tau^2"] = tau2
    if not tau2.b < 1:
        return False, out
    den = iv.sqrt(1 - tau2) - c / 2
    if not den.a > 0:
        return False, out
    p = 1 / den
    out["p"] = p
    delta = iv.exp(iv.sqrt(3) * c / 2) * iv.sqrt(2 * ech(y) - 2) * p
    out["delta"] = delta; ok &= bool(delta.b <= q(89, 100).a)
    ms2 = (c / q(97, 10)) ** 2                      # (m sigma_max)^2 for A = 1
    small = ms2 * p * p                             # kappa <= ms2 <= ms2 p^2 as p >= 1
    ok &= bool(p.a >= 1)
    out["small"] = small; ok &= bool(small.b <= q(2, 1000).a)
    coer = 1 - q(89, 200) - q(2, 1000)              # 1 - 0.89/2 - 0.002
    ratio = iv.sqrt(1 + q(89, 100) ** 2) / coer
    out["sqrt(E)/(F sqrt(W))"] = ratio; ok &= bool(ratio.b <= q(243, 100).a)
    jens = 1 + 2 * ms2                              # (1+3 mu^2 sigma^2), mu^2 = 2 m^2/3
    ok &= bool(jens.b <= q(1002, 1000).a)
    out["1+3mu^2 sigma^2"] = jens
    mu = iv.sqrt(q(2, 3)) * c / q(97, 10)           # mu sigma_max sqrt(A)
    final = q(243, 100) * q(1002, 1000) * iv.sqrt(iv.pi / 4) / (mu * iv.sqrt(mu))
    out["final"] = final; ok &= bool(final.b <= iv.mpf(540).a)
    # density constant: 3 exp(3/10) <= 4.05
    dens = 3 * iv.exp(q(3, 10))
    out["3 exp(0.3)"] = dens; ok &= bool(dens.b <= q(405, 100).a)
    if verbose:
        for k, v in out.items():
            print(f"    {k:22s} in [{mp.nstr(mp.mpf(v.a), 12)}, {mp.nstr(mp.mpf(v.b), 12)}]")
    return ok, out


def claim2():
    ok, _ = constants(3, 10, True)
    bad, _ = constants(1, 2)
    small, _ = constants(1, 5)
    # series used for E cosh: compare with direct quadrature
    ser = True
    for t in (.01, .09, 1.0, 4.0):
        val = quad(lambda r: np.sqrt(2 / np.pi) * r * r * np.exp(-r * r / 2) * np.cosh(np.sqrt(t) * r), 0, 40)[0]
        ser &= abs(val / ((1 + t) * np.exp(t / 2)) - 1) < 1e-9
    print(f"    negative controls: c = 1/2 {'fails' if not bad else 'PASSES'}, c = 1/5 {'fails' if not small else 'PASSES'}")
    RESULT["nc2"] = (not bad) and (not small)
    report(2, ok and ser, "RIGOROUS (interval arithmetic): all scalar inequalities of Section 7, "
           "L <= 9.7 m, delta <= 0.89, small <= 0.002, ratio <= 2.43, final factor <= 540, 3exp(0.3) <= 4.05.")


# ---------------------------------------------------------------- claim 3
def claim3():
    worst, ok = 0.0, True
    for t in range(60):
        rmin = 10 ** RNG.uniform(-.7, .7)
        smin = 10 ** RNG.uniform(-.5, .5)
        smax = smin * (1 if t % 2 else RNG.uniform(1, 3))
        m = int(min(6, max(2, np.ceil(3 * smax / rmin))))
        g = np.arange(-m, m + 1)
        if t % 3 == 0:                      # fcc, densest packing
            q = np.array(np.meshgrid(*[np.arange(-m, m + 1)] * 3)).reshape(3, -1).T
            p = q[q.sum(1) % 2 == 0] * rmin / np.sqrt(2)
        else:
            p = np.array(np.meshgrid(g, g, g)).reshape(3, -1).T * rmin
        s = np.full(len(p), smax) if t % 2 else RNG.choice([smin, smax], len(p))
        x = np.vstack([p[:50], RNG.uniform(-rmin, rmin, (200, 3)), np.zeros((1, 3))])
        d2 = ((x[:, None] - p[None]) ** 2).sum(-1)
        V = 4 * np.pi * (np.exp(-d2 / (2 * s ** 2)) / (2 * np.pi * s ** 2) ** 1.5).sum(1).max()
        rho = min(rmin / 2, smin)
        bound = 4.05 * (smax / smin) ** 3 / rho ** 3
        worst = max(worst, V / bound)
        ok &= V <= bound
    report(3, ok, f"TEST of Lemma 1: V <= 4.05 (smax/smin)^3/(eta_min rho^3) on 60 lattices, max ratio {worst:.3f}.")


# ---------------------------------------------------------------- claim 4
def claim4():
    # symbolic: s = V* v - Lap v / kappa = V* v (1 + 8 h(mu^2 r^2)), mu^2 = 2 kappa V*/3, and int v
    r, k, Vs, t = sp.symbols("r kappa V t", positive=True)
    mu2 = 2 * k * Vs / 3
    v = (1 + mu2 * r ** 2) ** -2
    lap = sp.diff(r ** 2 * sp.diff(v, r), r) / r ** 2
    h = (1 - mu2 * r ** 2) / (1 + mu2 * r ** 2) ** 2
    sym = sp.simplify(Vs * v - lap / k - Vs * v * (1 + 8 * h)) == 0
    ht = (1 - t) / (1 + t) ** 2
    sym &= sp.simplify(ht + sp.Rational(1, 8) - (t - 3) ** 2 / (8 * (1 + t) ** 2)) == 0
    sym &= sp.simplify(1 - ht - t * (t + 3) / (1 + t) ** 2) == 0
    sym &= sp.integrate(4 * sp.pi * r ** 2 / (1 + r ** 2) ** 2, (r, 0, sp.oo)) == sp.pi ** 2
    # radial weights in all of R^3
    ok, worst_key, worst_grad, nc = True, 0, 0, True
    pots = [lambda r: 8 * np.exp(-r * r / 2), lambda r: 5 * np.exp(-r * r / 2) + 7 * np.exp(-(r - 6) ** 2 / 2),
            lambda r: 6 * np.exp(-(r - 5) ** 2)]
    for V in pots:
        for kap in (.5, .05, .005):
            Vst = 8.0
            m = np.sqrt(kap * Vst); mu = np.sqrt(2 / 3) * m
            vf = lambda r: (1 + (mu * r) ** 2) ** -2
            dv = lambda r: -4 * mu ** 2 * r * (1 + (mu * r) ** 2) ** -3
            sf = lambda r: Vst * vf(r) * (1 + 8 * (1 - (mu * r) ** 2) / (1 + (mu * r) ** 2) ** 2)
            R = 16.0
            rhs = lambda r, y: [y[1], kap * (V(r) * y[0] - sf(r) * r), y[3], kap * V(r) * y[2]]
            sol = solve_ivp(rhs, (0, R), [0, 0, 0, 1.0], method="DOP853", rtol=1e-12, atol=1e-13, dense_output=True)
            part = lambda r: (sol.sol(r)[0] / r, (r * sol.sol(r)[1] - sol.sol(r)[0]) / r ** 2)
            hom = lambda r: (sol.sol(r)[2] / r, (r * sol.sol(r)[3] - sol.sol(r)[2]) / r ** 2)
            tail = Vst * quad(lambda r: vf(r) * r * r, R, np.inf)[0] + R * R * dv(R) / kap   # int_R^oo s r^2 dr
            a = (kap * tail / R ** 2 - part(R)[1]) / hom(R)[1]
            Gam = lambda r: part(r)[0] + a * hom(r)[0]
            dGam = lambda r: part(r)[1] + a * hom(r)[1]
            VG = 4 * np.pi * quad(lambda r: V(r) * Gam(r) * r * r, 1e-9, R, limit=400, epsabs=1e-12)[0]
            S = Vst * np.pi ** 2 / mu ** 3
            rr = np.linspace(1e-3, R, 2000)
            lower = (Gam(rr) - vf(rr)).min()
            grad = (np.abs(dGam(rr)) / Gam(rr)).max() / m
            worst_key = max(worst_key, abs(VG / S - 1)); worst_grad = max(worst_grad, grad)
            ok &= abs(VG / S - 1) < 1e-6 and lower > -1e-8 and grad <= 9.7
            # negative control: decaying weight (Gamma -> 0): beyond R match to B/r + tail of s
            # with zero limit the flux is not zero and the identity fails
            pot = quad(lambda r: sf(r) * r, R, np.inf)[0]     # int_R^oo s r dr
            # Gamma(R) + R Gamma'(R) = kappa int_R^oo s r dr for the decaying solution
            a0 = (kap * pot - part(R)[0] - R * part(R)[1]) / (hom(R)[0] + R * hom(R)[1])
            VG0 = 4 * np.pi * quad(lambda r: V(r) * (part(r)[0] + a0 * hom(r)[0]) * r * r, 1e-9, R, limit=400)[0]
            nc &= VG0 < .999 * S
    RESULT["nc4"] = nc
    print(f"    negative control, decaying weight instead of zero flux: int V Gamma = int s "
          f"{'fails, as it must' if nc else 'HOLDS'}")
    report(4, sym and ok, "symbolic identities for v and s (exact). TEST of the weight lemma on 9 radial cases in R^3: "
           f"|int V Gamma/int s - 1| <= {worst_key:.0e}, Gamma >= v, |grad Gamma|/(m Gamma) <= {worst_grad:.2f} <= 9.7.")


# ---------------------------------------------------------------- claim 5
def lemma_factors(y):
    """p and epsilon/sigma of the weighted Poincare lemma for (L sigma)^2 = y (floating point)."""
    ech = lambda t: (1 + t) * np.exp(t / 2)
    tau2 = 2 * ech(y) - 4 * ech(y / 4) + 2
    den = np.sqrt(1 - tau2) - np.sqrt(y) / 2 if tau2 < 1 else -1
    if den <= 0:
        return None
    p = 1 / den
    return p, np.exp(np.sqrt(3 * y) / 2) * np.sqrt(2 * ech(y) - 2) * p


def lemma_quadrature():
    x, w = np.polynomial.hermite_e.hermegauss(30)
    X = np.array(np.meshgrid(x, x, x, indexing="ij")).reshape(3, -1)
    W = np.einsum("i,j,k->ijk", w, w, w).ravel(); W /= W.sum()
    worst1 = worst2 = 0
    for t in range(200):
        l = RNG.choice([.02, .1, .2, .3])
        d = RNG.normal(size=3); d /= np.linalg.norm(d)
        lip = [X.T @ d, np.sin(X.T @ d), np.sqrt(1 + (X ** 2).sum(0)), -np.sqrt(1 + (X ** 2).sum(0))][t % 4]
        Gam = np.exp(l * lip)
        c1, Q, c3 = RNG.normal(size=3), RNG.normal(size=(3, 3)), RNG.normal() * (t % 3 == 0)
        Q = Q * (t % 5 != 0)
        lin = X.T @ c1
        f = lin + np.einsum("ia,ij,ja->a", X, Q, X) + c3 * lin ** 3
        g = c1[:, None] * (1 + 3 * c3 * lin ** 2) + (Q + Q.T) @ X
        f = f - W @ f
        D = W @ (Gam * (g ** 2).sum(0)); Gb = W @ Gam
        p, eps = lemma_factors(l * l)
        worst1 = max(worst1, (W @ (Gam * f * f)) / (p * p * D))
        worst2 = max(worst2, abs(W @ (Gam * f)) / (eps * np.sqrt(Gb * D)))
    return worst1, worst2


def torus_case(n, box, natom, rmin, kap):
    pos = random_hardcore(natom, rmin, box)       # nonperiodic hard core is enough for the identities
    sig = RNG.uniform(.9, 1.2, natom); eta = 10 ** RNG.uniform(-1, .5, natom)
    k1 = 2 * np.pi * np.fft.fftfreq(n, 1 / n) / box
    K = np.array(np.meshgrid(k1, k1, k1, indexing="ij"))
    k2 = (K ** 2).sum(0); ik2 = np.where(k2 > 0, 1 / np.where(k2 > 0, k2, 1), 0)
    dV = (box / n) ** 3
    F = lambda u: np.fft.fftn(u); Fi = lambda u: np.fft.ifftn(u).real
    g = np.empty((natom, n, n, n))
    for i in range(natom):
        g[i] = Fi(np.exp(-sig[i] ** 2 * k2 / 2 - 1j * np.tensordot(pos[i], K, 1))) / dV
    fl = g.reshape(natom, -1)
    phi = np.array([Fi(4 * np.pi * ik2 * F(gi)) for gi in g]).reshape(natom, -1)
    J = fl @ phi.T * dV
    f = RNG.choice([-1.0, 1.0], natom)
    M = np.block([[J + np.diag(eta), np.ones((natom, 1))], [np.ones((1, natom)), np.zeros((1, 1))]])
    x = np.linalg.solve(M, np.r_[f, 0]); q, lam = x[:-1], x[-1]
    psi = (lam + q @ phi).reshape(n, n, n)
    V = 4 * np.pi * np.tensordot(1 / eta, g, 1)
    ax = 2 * np.pi * np.arange(n) / n
    X = np.array(np.meshgrid(ax, ax, ax, indexing="ij"))
    s = V.max() * np.exp(np.cos(X - 1).sum(0) - 3)
    # conjugate gradients for -Lap Gamma + kap V Gamma = kap s
    op = lambda u: Fi(k2 * F(u)) + kap * V * u
    pre = lambda u: Fi(F(u) / (k2 + kap * V.mean()))
    G = np.full_like(s, s.mean() / V.mean()); r = kap * s - op(G); z = pre(r); d = z.copy(); rz = (r * z).sum()
    for _ in range(400):
        Ad = op(d); al = rz / (d * Ad).sum(); G += al * d; r -= al * Ad
        if np.abs(r).max() < 1e-13 * np.abs(kap * s).max():
            break
        z = pre(r); rn = (r * z).sum(); d = z + rn / rz * d; rz = rn
    grad = lambda u: np.array([Fi(1j * K[a] * F(u)) for a in range(3)])
    gp2 = (grad(psi) ** 2).sum(0); gG = np.sqrt((grad(G) ** 2).sum(0))
    I = lambda u: u.sum() * dV
    pb = fl @ psi.ravel() * dV
    D = I(G * gp2)
    lhs = D + kap / 2 * I(s * psi ** 2) + 4 * np.pi * sum(pb[i] / eta[i] * I(g[i] * G * psi) for i in range(natom))
    rhs = kap / 2 * I(V * G * psi ** 2) + 4 * np.pi * sum(f[i] / eta[i] * I(g[i] * G * psi) for i in range(natom))
    ident = abs(lhs - rhs) / (D + abs(lhs))
    key = abs(I(V * G) / I(s) - 1)
    L = (gG / G).max()
    # gradient lemma with the measured bounds of U = Lap Gamma / Gamma
    U = kap * V - kap * s / G
    up, u0 = max(U.max(), 1e-12), np.abs(U).max()
    best = min(np.sinh(np.sqrt(up) * R) / (np.sqrt(up) * R) * (3 / R + .75 * u0 * R) for R in np.geomspace(.05, 50, 400) if np.sqrt(up) * R < 50)
    grad_ok = G.min() > 0 and L <= best
    w1 = w2 = 0; used = 0
    for i in range(natom):
        fac = lemma_factors((L * sig[i]) ** 2)
        if fac is None:
            continue
        used += 1
        ph = psi - pb[i]; Di = I(g[i] * G * gp2)
        w1 = max(w1, I(g[i] * G * ph ** 2) / (fac[0] ** 2 * sig[i] ** 2 * Di))
        w2 = max(w2, abs(I(g[i] * G * ph)) / (fac[1] * sig[i] * np.sqrt(I(g[i] * G) * Di)))
    return ident, key, grad_ok, w1, w2, used, L


def claim5():
    a, b = lemma_quadrature()
    ok = a <= 1 + 1e-9 and b <= 1 + 1e-9
    print(f"    weighted Poincare lemma by quadrature, 200 cases: largest left/right ratios {a:.4f} and {b:.4f}")
    for natom, kap in ((40, .1), (40, .001), (8, .0003), (90, .0003)):
        ident, key, gok, w1, w2, used, L = torus_case(40, 12.0, natom, 1.3, kap)
        print(f"    torus N={natom:3d} kappa={kap:<7g} identity {ident:.1e}  flux identity {key:.1e}  "
              f"L={L:.3f}  gradient lemma {gok}  lemma ratios {w1:.3f} {w2:.3f} on {used} atoms")
        ok &= ident < 1e-8 and key < 1e-8 and gok and w1 <= 1 + 1e-6 and w2 <= 1 + 1e-6
    report(5, ok, "TEST of the weighted energy identity, the gradient lemma and the weighted Poincare lemma "
           "(periodic analogue in 3D, and Gauss-Hermite quadrature).")


if __name__ == "__main__":
    claim1_and_6()
    claim2()
    claim3()
    claim4()
    claim5()
    good = all(RESULT.values()) and all(n in RESULT for n in range(1, 7))
    print("ALL CLAIMS PASS" if good else "SOME CHECK FAILED")
    print(f"time {time.time() - T0:.0f} s", file=sys.stderr)
    sys.exit(0 if good else 1)
EOF
export OMP_NUM_THREADS=1; time python3 -I verify.py > check_output.txt 2> ../runs/v.err; echo exit $?; cut -c1-230 check_output.txt; tail -5 ../runs/v.err
````

### TOOL RESULT  2026-12-27T22:55:25

````
real	0m3.589s
user	0m3.390s
sys	0m0.192s
exit 0
    cubic ball a=s=1.5 eta=.05   N=  257  ||G||=    62.3032 ||A^-1||=    61.9962  C(theta)=5.825e+06
    cubic ball a=s=1.5 eta=.05   N=  925  ||G||=    68.7109 ||A^-1||=    68.8588  C(theta)=5.825e+06
    cubic ball a=2.5 s=1 eta=.5  N=  925  ||G||=     3.3158 ||A^-1||=     3.3158  C(theta)=1.044e+04
    nested shells                N=  189  ||G||=    46.4195 ||A^-1||=    46.3962  C(theta)=5.825e+06
    random dilution              N=  462  ||G||=    58.6945 ||A^-1||=    58.6980  C(theta)=5.825e+06
    dyadic clusters              N=  396  ||G||=    45.0555 ||A^-1||=    44.0298  C(theta)=5.825e+06
    square sheet, eta=.01        N=  400  ||G||=   224.8468 ||A^-1||=   224.8435  C(theta)=6.663e+07
    chain, s in {.2,3}           N=  400  ||G||=    32.9949 ||A^-1||=    32.7364  C(theta)=1.704e+14
    random mixed 0               N=  300  ||G||=   104.7487 ||A^-1||=   104.7405  C(theta)=2.442e+10
    random mixed 1               N=  300  ||G||=    75.7655 ||A^-1||=    75.7268  C(theta)=2.650e+10
    random mixed 2               N=  300  ||G||=    75.7326 ||A^-1||=    75.7171  C(theta)=2.560e+10
    eta from .1 to 1e6           N=  300  ||G||=     5.0810 ||A^-1||=     4.8248  C(theta)=2.848e+07
    tiny eta 1e-4                N=  123  ||G||= 11029.4448 ||A^-1||= 11052.9650  C(theta)=1.432e+11
    two far atoms                N=    2  ||G||=     1.5058 ||A^-1||=     1.5058  C(theta)=1.745e+05
    two close atoms              N=    2  ||G||=     9.9995 ||A^-1||=     9.9995  C(theta)=7.423e+13
CLAIM 1: PASS  TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all families, max ratio 3.2e-04. (PAP)G = P and G1 = 0 hold.
    negative control, bound 2/eta_min instead of C(theta): violated, as it must be
CLAIM 6: PASS  TEST of the corollaries: ||A^-1|| <= C(theta) in all families, G with M far atoms tends to A^-1 (errors 8.2e-03, 2.4e-03, 6.2e-04). The pair formula holds and eta*||G|| reaches 1.000000.
    L/m                    in [9.68163922365, 9.68163922365]
    tau^2                  in [0.144068440976, 0.144068440976]
    p                      in [1.29004677241, 1.29004677241]
    delta                  in [0.885689663515, 0.885689663515]
    small                  in [0.00159187863481, 0.00159187863481]
    sqrt(E)/(F sqrt(W))    in [2.42078371217, 2.42078371217]
    1+3mu^2 sigma^2        in [1.00191306196, 1.00191306196]
    final                  in [537.728554993, 537.728554993]
    3 exp(0.3)             in [4.04957642273, 4.04957642273]
    negative controls: c = 1/2 fails, c = 1/5 fails
CLAIM 2: PASS  RIGOROUS (interval arithmetic): all scalar inequalities of Section 7, L <= 9.7 m, delta <= 0.89, small <= 0.002, ratio <= 2.43, final factor <= 540, 3exp(0.3) <= 4.05.
CLAIM 3: PASS  TEST of Lemma 1: V <= 4.05 (smax/smin)^3/(eta_min rho^3) on 60 lattices, max ratio 0.546.
    negative control, decaying weight instead of zero flux: int V Gamma = int s fails, as it must
CLAIM 4: PASS  symbolic identities for v and s (exact). TEST of the weight lemma on 9 radial cases in R^3: |int V Gamma/int s - 1| <= 1e-11, Gamma >= v, |grad Gamma|/(m Gamma) <= 1.35 <= 9.7.
    weighted Poincare lemma by quadrature, 200 cases: largest left/right ratios 0.9884 and 0.3128
    torus N= 40 kappa=0.1     identity 0.0e+00  flux identity 0.0e+00  L=0.277  gradient lemma True  lemma ratios 0.618 0.097 on 40 atoms
    torus N= 40 kappa=0.001   identity 7.0e-16  flux identity 0.0e+00  L=0.004  gradient lemma True  lemma ratios 0.824 0.173 on 40 atoms
    torus N=  8 kappa=0.0003  identity 2.9e-16  flux identity 2.2e-16  L=0.000  gradient lemma True  lemma ratios 0.690 0.122 on 8 atoms
    torus N= 90 kappa=0.0003  identity 1.1e-16  flux identity 0.0e+00  L=0.003  gradient lemma True  lemma ratios 0.825 0.236 on 90 atoms
CLAIM 5: PASS  TEST of the weighted energy identity, the gradient lemma and the weighted Poincare lemma (periodic analogue in 3D, and Gauss-Hermite quadrature).
ALL CLAIMS PASS
[... 9 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T22:55:37

````
command:
cd /WORK/PC-9010979 && export OMP_NUM_THREADS=1 && cat > probe_torus.py <<'EOF'
import sys, time, re, inspect
sys.path.insert(0, sys.argv[1])
import numpy as np, verify as v
src = inspect.getsource(v.torus_case)
def run(tag, a=None, b=None, args=(40,12.0,40,1.3,.1)):
    s = src
    if a is not None:
        assert s.count(a) >= 1, a
        s = s.replace(a, b)
    s = s.replace("    return ident, key", "    print('   lhs %.17g rhs %.17g D %.6g S2 %.6g VG %.17g s %.17g res %.1e'%(lhs,rhs,D,kap/2*I(s*psi**2),I(V*G),I(s),np.abs(r).max()/np.abs(kap*s).max()))\n    return ident, key")
    ns = dict(v.__dict__); exec(s, ns); v.RNG = ns['RNG'] = np.random.default_rng(5)
    v.RNG = ns['RNG']
    t=time.time(); out = ns['torus_case'](*args)
    print(tag, 'ident %.2e key %.2e'%out[:2], 'L %.3f'%out[-1], 'time %.2f'%(time.time()-t))
run('base')
run('base k=.001', args=(40,12.0,40,1.3,.001))
run('CG stop 1e-4', "1e-13", "1e-4")
run('q perturbed', "psi = (lam + q @ phi)", "q = q*(1+.01*np.arange(natom)/natom); psi = (lam + q @ phi)")
run('V wrong by 1%% in identity', "rhs = kap / 2 * I(V", "rhs = kap / 2 * I(1.01 * V")
run('n=48', args=(48,12.0,40,1.3,.1))
for f in ('claim1_and_6','claim2','claim3','claim4','claim5'):
    t=time.time(); 
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): getattr(v,f)()
    print(f,'%.2f s'%(time.time()-t))
EOF
python3 -I probe_torus.py "$PWD/out"; rm -rf out/__pycache__
````

### TOOL RESULT  2026-12-27T22:55:43

````
lhs 763.43604731357914 rhs 763.43604731357834 D 312.62 S2 22.0916 VG 1482.0139316402158 s 1482.0139316402158 res 8.2e-15
base ident 7.40e-16 key 0.00e+00 L 0.413 time 0.31
   lhs 732.69362945676676 rhs 732.69362945676596 D 297.168 S2 0.220916 VG 1482.0139316402158 s 1482.0139316402158 res 3.3e-14
base k=.001 ident 7.73e-16 key 0.00e+00 L 0.007 time 0.22
   lhs 763.43589030177259 rhs 763.43586498152433 D 312.62 S2 22.0916 VG 1482.0135976220986 s 1482.0139316402158 res 1.3e-05
CG stop 1e-4 ident 2.35e-08 key 2.25e-07 L 0.413 time 0.22
   lhs 770.3273043679668 rhs 767.03543821697065 D 315.26 S2 22.3075 VG 1482.0139316402158 s 1482.0139316402158 res 8.2e-15
q perturbed ident 3.03e-03 key 0.00e+00 L 0.413 time 0.24
   lhs 763.43604731357914 rhs 763.8003084616297 D 312.62 S2 22.0916 VG 1482.0139316402158 s 1482.0139316402158 res 8.2e-15
V wrong by 1%% in identity ident 3.39e-04 key 0.00e+00 L 0.413 time 0.24
   lhs 771.82307699338367 rhs 771.82307699338401 D 316.054 S2 22.3343 VG 1498.295183847642 s 1498.2951838476422 res 8.3e-15
n=48 ident 3.14e-16 key 1.11e-16 L 0.415 time 0.45
claim1_and_6 0.73 s
claim2 0.00 s
claim3 0.12 s
claim4 0.75 s
claim5 1.46 s
````

### TOOL CALL Bash  2026-12-27T22:56:01

````
command:
cd /WORK/PC-9010979; T=/TOOLS; date -u; python3 -I $T/list_issues.py PC-9010979 | head; python3 -I $T/list_issues.py PC-9010979 --comments 10979 | tail -8 | cut -c1-300
for a in 1603.06750 2009.06484 2406.10915 1509.06753; do echo "== $a"; timeout 200 python3 -I $T/list_citing.py $a --grep screening,equilibration,stability,uniform,locality 2>&1 | cut -c1-170 | head -14; done
````

### TOOL CALL WebSearch  2026-12-27T22:56:02

````
query:
charge equilibration QEq response matrix uniform bound independent of system size l_infinity norm inverse hardness plus Coulomb matrix proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T22:56:03

````
query:
screening estimate nonlocal finite-rank potential sum of averages -Δu + Σ <g_i,u> g_i = f uniform L^infinity bound separated points weighted energy positive supersolution weight

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T22:56:04

````
query:
doctoral thesis charge equilibration electronegativity equalization mathematical analysis locality decay of softness matrix Gaussian charges Coulomb screening theorem

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T22:56:04

````
query:
github.io OR zenodo note uniform sup-norm stability QEq charge response matrix "charge equilibration" hard-core configurations proof 2026

mode:
extended
````

### TOOL RESULT  2026-12-27T22:56:47

````
Sun Dec 27 22:56:01 UTC 2026
0 issue(s) name PC-9010979
0 issue(s) name PC-9010979
== 1603.06750
== public issues that name 1603.06750: 0
== papers that cite 1603.06750: 43, 0 with screening/equilibration/stability/uniform/locality
== 2009.06484
== public issues that name 2009.06484: 1
  #10979 2026-12-27  [New problem] Is the l_inf non-local charge-transfer susceptibility of 3D Gaussian-charge QEq uniformly bounded in system size?  type:problem,needs-r
== papers that cite 2009.06484: 569, 23 with screening/equilibration/stability/uniform/locality
  2026-12-18  Machine learning interatomic potentials for electrochemistry: Merging GRACE with ACKS2 charge equilibration  2612.30432
  2026-10-26  samQEq: universal charge equilibration for molecules and conductors  2611.03687
  2026-10-03  Dielectric Response of Short and Long Range Models of Nonuniform Liquids and Implications for Machine Learned Interatomic Potentia  2610.04224
  2026-09-04  Polarizable Split-Charge Equilibration for Accurate Modeling of Nonbonded Interactions.  10.1021/acs.jpca.6c03021
  2026-06-20  Integrating Charge Equilibration with Equivariant Machine-Learning Interatomic Potentials.  10.1021/acs.jctc.6c00553
  2026-04-30  Fragment-Constrained Charge Equilibration for Charge-Aware Machine Learning Potentials at Electrochemical Interfaces  2604.27910
  2026-02-25  Automated Pipeline for High-Throughput Screening of 2D Electrode Materials for Alkali Metal-Ion Batteries  10.1021/acsmaterialslett.5c01612
  2026-02-16  Improving the Stability and Transferability of Effective ADMET Models by Adding Quantum Mechanical Descriptors  10.1021/acs.jcim.5c02491
  2025-09-16  Pushing charge equilibration-based machine learning potentials to their limits  10.1038/s41524-025-01791-3
  2025-06-03  The bond capacity electronegativity equilibration charge model (EEQBC) for the elements Z = 1-103.  10.1063/5.0268978
  2025-05-02  Efficient treatment of long-range electrostatics in charge equilibration approaches.  10.1063/5.0255823
== 2406.10915
== public issues that name 2406.10915: 0
== papers that cite 2406.10915: 12, 1 with screening/equilibration/stability/uniform/locality
  2026  Atomistic insights into the chemical stability and ionic transport at Li-metal/Li-argyrodite interfaces  10.1039/d6ta00922k
== 1509.06753
== public issues that name 1509.06753: 0
== papers that cite 1509.06753: 11, 3 with screening/equilibration/stability/uniform/locality
  2018-10-06  Screening in the Finite-Temperature Reduced Hartree–Fock Model  1810.03342
  2017-09-08  Geometry equilibration of crystalline defects in quantum and atomistic descriptions  1709.02770
  2015-05-20  QM/MM Methods for Crystalline Defects. Part 1: Locality of the Tight Binding Model  1505.05541
````

### TOOL RESULT  2026-12-27T22:56:53

````
Web search results for query: "charge equilibration QEq response matrix uniform bound independent of system size l_infinity norm inverse hardness plus Coulomb matrix proof"

Links: [{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC2673188"},{"title":"Accelerating fourth-generation machine learning potentials","url":"https://ar5iv.labs.arxiv.org/html/2403.02155"},{"title":"Modeling the dielectric response of atomistic and","url":"https://www.lmp.uni-saarland.de/wp-content/uploads/2017/09/MMM13.pdf"},{"title":"Iterative charge equilibration for fourth-generation high-dimensional neural network potentials","url":"https://arxiv.org/pdf/2502.07907"},{"title":"samQEq: universal charge equilibration for molecules and conductors","url":"https://arxiv.org/pdf/2611.03687"},{"title":"uni-saarland.de","url":"https://www.lmp.uni-saarland.de/wp-content/uploads/2017/09/11HSQE1.pdf"},{"title":"Iterative charge equilibration for fourth-generation high-dimensional neural network potentials","url":"https://arxiv.org/html/2502.07907v1"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2502.07907"},{"title":"174108 1 5.0255823","url":"https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/40473/1/174108_1_5.0255823.pdf"},{"title":"Exact periodic electrostatics for latent-charge machine-learning potentials","url":"https://arxiv.org/pdf/2611.06575"}]

The search did not turn up a paper that proves an l∞ bound on the QEq response matrix that is uniform in system size, so no direct proof is available from these results.

- **Closest match:** A 2026 preprint on samQEq (arXiv 2611.03687) gives a sufficient condition for the QEq matrix's behavior. It states that (12) follows from $J_{ij}(0) < \min_i \eta_i / n_i$, with $n_i$ the number of neighbors of i inside the cutoff. That is a diagonal-dominance-style condition with neighbor counts, which could be the starting point for a uniform bound. The same paper notes that the Gaussian kernel is monotone in distance, so each term is bounded by its contact value. I could not confirm the surrounding argument from the snippet.
- **Matrix form:** In a classic polarizability paper (PMC2673188), the QEq equations are written as a symmetric "atomic hardness matrix" J times the charge vector equal to the electronegativity vector, with a charge-constrained version of J obtained by differencing against the first atom.
- **Indefinite-matrix caveat:** The same samQEq preprint says that Savvidi and co-workers mapped the smallest eigenvalue against hardness and shielding width, and noted that a solve on an indefinite matrix can return a saddle point or fail to converge. That makes an eigenvalue or positive-definiteness condition relevant to any uniform bound.
- **Size scaling:** A 2026 preprint on latent-charge potentials (arXiv 2611.06575) mentions the superlinear size scaling of the polarizability in QEq, which is a physical result rather than a matrix-norm bound, but it suggests that a uniform bound on the charge response may not hold without extra assumptions such as screening or cutoffs.

Searches with terms like "Coulomb matrix l-infinity bound," "diagonally dominant QEq," or "Hadamard product QEq" might find a direct proof.


````

### TOOL RESULT  2026-12-27T22:56:53

````
Web search results for query: "github.io OR zenodo note uniform sup-norm stability QEq charge response matrix "charge equilibration" hard-core configurations proof 2026"

Links: [{"title":"[New problem] Is the l_inf non-local charge-transfer susceptibility of 3D Gaussian-charge QEq uniformly bounded in system size? · Issue #10979 · OpenRSI-Foundation/physics-commons","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/10979"},{"title":"samQEq: universal charge equilibration for molecules and conductors","url":"https://arxiv.org/html/2611.03687v1"},{"title":"Iterative charge equilibration for fourth-generation high-dimensional neural network potentials","url":"https://www.alphaxiv.org/abs/2502.07907"},{"title":"Fragment-Constrained Charge Equilibration for Charge-Aware Machine Learning Potentials at Electrochemical Interfaces","url":"https://www.alphaxiv.org/abs/2604.27910"},{"title":"Exact periodic electrostatics for latent-charge machine-learning potentials","url":"https://arxiv.org/pdf/2611.06575"},{"title":"Observation of dendrite formation at Li metal-electrolyte interface: A machine-learning enhanced constant potential framework","url":"https://arxiv.org/pdf/2406.14025"},{"title":"[2611.03687] samQEq: universal charge equilibration for molecules and conductors","url":"https://arxiv.org/abs/2611.03687"},{"title":"Observing Li Nucleation at Li Metal-Solid Electrolyte Interface in All-Solid-State Batteries","url":"https://arxiv.org/pdf/2412.12611"},{"title":"arXiv:2205.08656v1 [math.OC] 17 May 2022 Stability of Equilibria in","url":"https://arxiv.org/pdf/2205.08656"},{"title":"Learning Non-Local Molecular Interactions via Equivariant Local Representations and Charge Equilibration","url":"https://arxiv.org/pdf/2501.19179"}]

I found no published proof of uniform sup-norm stability for QEq charge response matrices, and no github.io or Zenodo entry matching your query.

- **GitHub issue (most relevant, but not a paper):** An OpenRSI Foundation physics-commons issue asks whether the l-infinity non-local charge-transfer susceptibility of 3D Gaussian-charge QEq stays bounded as system size grows. The issue states that neither the paper nor the other surveyed QEq/MLIP works prove or refute a uniform-in-N ℓ∞ bound on G = (P A P)+ across arbitrary separated 3D configurations. The same issue also claims the question was "proved" to be equivalent to a duality statement. That is an unverified assertion in an issue thread, not a peer-reviewed or archived result, so I would not rely on it.
- **Related QEq work:** The 4G-HDNNP iterative charge equilibration paper discusses convergence and stability in practice, not a sup-norm bound. Direct charge equilibration inverts a linear system and scales cubically with the number of atoms. A 2026 arXiv paper on samQEq covers numerical stability and solver tolerance, not hard-core configuration proofs.
- **Hard-core / exact-operator angle:** A 2026 arXiv paper on latent-charge potentials places full charge equilibration in a hierarchy of approximations, but I did not see a stability theorem in the excerpts returned.

The search did not surface a github.io or Zenodo document with a proof. A more targeted search, such as "charge equilibration sup-norm bound arXiv 2026" or a Zenodo-specific query, may find one. If you have the authors or title, that would narrow it further.


````

### TOOL RESULT  2026-12-27T22:56:53

````
Web search results for query: "screening estimate nonlocal finite-rank potential sum of averages -Δu + Σ <g_i,u> g_i = f uniform L^infinity bound separated points weighted energy positive supersolution weight"

Links: [{"title":"Potentials for non-local Schr\\\"{o}dinger operators with zero eigenvalues","url":"https://arxiv.org/pdf/2005.13881"},{"title":"Local Laws and a Mesoscopic CLT for $\\beta$-ensembles","url":"https://arxiv.org/pdf/2208.14940"},{"title":"Commutator Estimates Uniform in the Screening Parameter and Mean-Field Limits for Yukawa Interactions","url":"https://arxiv.org/pdf/2608.22038"},{"title":"Semiclassical resolvent bounds for short range $L^\\infty$ potentials with singularities at the origin","url":"https://arxiv.org/pdf/2306.00748"},{"title":"Semi-classical resolvent estimates for short-range $L^\\infty$ potentials","url":"https://arxiv.org/pdf/1809.06580"},{"title":"Improved Resolvent Bounds for Radial Potentials","url":"https://arxiv.org/pdf/2004.06946"},{"title":"Concentration phenomena for a mixed local/nonlocal Schr\\\"{o}dinger equation with Dirichlet datum","url":"https://arxiv.org/pdf/2502.14483"},{"title":"On $L^p$ estimates for positivity-preserving Riesz transforms related to Schr\\\"odinger operators","url":"https://arxiv.org/pdf/2203.15530"},{"title":"Nonlinear nonlocal potential theory at the gradient level","url":"https://arxiv.org/pdf/2402.04809"},{"title":"Zero-energy bound state decay for non-local Schr\\\"odinger operators","url":"https://arxiv.org/pdf/1804.04245"}]

The search didn't turn up a paper that treats this exact problem, a nonlocal equation -Δu + Σ⟨g_i,u⟩g_i = f with a finite-rank perturbation, a uniform L^∞ bound for separated points, and a positive weighted supersolution. The results touch on nearby themes.

- **Nonlocal potentials with zero eigenvalues (arXiv 2005.13881):** The paper proves that a nonlocal potential built from a positive function is in L^∞ when the function satisfies a suitable bound, and it gives an explicit estimate for the potential. This is the closest match to the "positive supersolution weight" part of your query, but it is about nonlocal Schrödinger operators, not finite-rank perturbations.
- **Mixed local/nonlocal Schrödinger equation (arXiv 2502.14483):** Lemma A.1 gives a uniform L^∞ estimate for solutions in terms of the L^∞ norm of the right-hand side and the L² norm of the solution. This is relevant to the "uniform L^∞ bound" part, though it is not a finite-rank setting.
- **Screening in Yukawa interactions (arXiv 2608.22038):** This paper bounds a screened potential in L^∞, uniformly in the screening parameter, using Bessel K₀ estimates. The "screening" there is physical screening, not a finite-rank operator estimate, so it is only loosely related.
- **Screenability in β-ensembles (arXiv 2208.14940):** This uses "screening" in a different sense, from electrostatic-type estimates in point configurations, and does not bear directly on the operator problem.

For the actual problem, you may want to search for terms like "rank-one perturbation Laplacian Green's function bound" or "Schrödinger operator finite-rank perturbation positive supersolution," or look in literature on Birman–Schwinger operators for finite-rank perturbations of the fractional or local Laplacian.


````

### TOOL RESULT  2026-12-27T22:56:54

````
Web search results for query: "doctoral thesis charge equilibration electronegativity equalization mathematical analysis locality decay of softness matrix Gaussian charges Coulomb screening theorem"

Links: [{"title":"Theory and Applications of Fluctuating-Charge Models","url":"https://www.ideals.illinois.edu/items/85615"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2406.10915"},{"title":"uni-saarland.de","url":"https://www.lmp.uni-saarland.de/wp-content/uploads/2017/09/11HSQE1.pdf"},{"title":"Interatomic potentials: Achievements and challenges","url":"https://arxiv.org/pdf/2204.09563"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/491487079.pdf"},{"title":"pmc.ncbi.nlm.nih.gov","url":"https://pmc.ncbi.nlm.nih.gov/articles/PMC2673188"},{"title":"Learning Non-Local Molecular Interactions via Equivariant Local Representations and Charge Equilibration","url":"https://arxiv.org/pdf/2501.19179"},{"title":"Modeling the dielectric response of atomistic and","url":"https://www.lmp.uni-saarland.de/wp-content/uploads/2017/09/MMM13.pdf"},{"title":"Electronegativity Equilibration","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9393861/"},{"title":"QTPIE: Charge Transfer with Polarization Current Equalization. A fluctuating charge model with correct asymptotics","url":"https://arxiv.org/pdf/0807.2068"}]

I ran one search and did not find a doctoral thesis that matches the full combination of topics (softness-matrix decay, Gaussian charges, and a Coulomb screening theorem). The results were related but did not confirm those specific results.

- **Closest thesis match:** An Illinois dissertation, *Theory and Applications of Fluctuating-Charge Models*, describes a charge-transfer equilibration model with distance-dependent electronegativities. It also includes a graph-theoretic analysis of charge transfer and a look at the role of charge conservation in electronegativity equalization. The snippet doesn't show whether it covers decay of the softness matrix or a screening theorem, so you'd need to open it to check. (distance-dependent electronegativities)
- **Locality and long-range electrostatics:** A 2024 arXiv paper offers a general mathematical framework for adding long-range electrostatics while still allowing charge equilibration and keeping atom-centred contributions local. This is the most mathematically focused result, though it is machine-learning oriented. (It aims to keep the locality of atom-centred contributions to ensure transferability.)
- **Background on the method:** A review of interatomic potentials attributes the electronegativity equalization principle to Mortier and co-authors, and notes that Rappé and Goddard renamed the approach charge equilibration (QEq). (Mortier and co-workers called this minimization principle the electronegativity equalization principle.)
- **Variants:** A Saarland paper compares regular charge equilibration with atom-atom charge transfer and split-charge equilibration, finding that these schemes respond qualitatively differently to excess charge. (Different charge equilibration methods lead to qualitatively different responses of molecules and solids to an excess charge.)
- **Known limitation:** A QTPIE paper reports that standard QEq tends to overestimate charge flow in polyatomic molecules, which inflates dipoles and polarizabilities. (QEq and similar models overestimate the propensity for charge flow in polyatomic molecules.)

For the specific softness-matrix decay and screening theorem, a targeted search of thesis repositories or the work of Mortier or Rappé and Goddard's follow-up literature may be needed.


````

## ASSISTANT  2026-12-27T22:56:56

No public proof or refutation turned up, so I'm going ahead with the full write-up. First I'll add a perturbation control and a direct test of the final energy inequality to the checker.

### TOOL CALL Bash  2026-12-27T22:57:06

````
command:
cd /WORK/PC-9010979/out && cat > ../patch.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''    b = ball(2.5, 6)
    yield''','''    b = ball(1.5, 8)
    yield "cubic ball a=s=1.5 eta=.05", b, 1.5 * one(len(b)), .05 * one(len(b))
    b = ball(2.5, 6)
    yield''')
r('def torus_case(n, box, natom, rmin, kap):','def torus_case(n, box, natom, rmin, kap=None):')
r('''    ax = 2 * np.pi * np.arange(n) / n
''','''    A = max(1.0, V.max() * sig.max() ** 2)
    if kap is None:                               # the value used in the proof, with V* = A/sigma_max^2
        kap = (.3 / 9.7) ** 2 / A ** 2
    ax = 2 * np.pi * np.arange(n) / n
''')
r('''    ident = abs(lhs - rhs) / (D + abs(lhs))
''','''    ident = abs(lhs - rhs) / (D + abs(lhs))
    # negative control: the same identity with V replaced by 1.01 V must fail visibly
    control = abs(lhs - rhs - .01 * kap / 2 * I(V * G * psi ** 2)) / (D + abs(lhs))
    E = D + 4 * np.pi * sum(pb[i] ** 2 / eta[i] * I(g[i] * G) for i in range(natom))
    energy = np.sqrt(E / I(s))                    # to be compared with 2.43 F, F = 1
''')
r('return ident, key, grad_ok, w1, w2, used, L','return ident, key, grad_ok, w1, w2, used, L, control, energy, L * sig.max() * np.sqrt(A)')
r('''    for natom, kap in ((40, .1), (40, .001), (8, .0003), (90, .0003)):
        ident, key, gok, w1, w2, used, L = torus_case(40, 12.0, natom, 1.3, kap)
''','''    nc = True
    for natom, kap in ((40, .1), (40, .001), (8, None), (40, None), (90, None)):
        ident, key, gok, w1, w2, used, L, control, energy, c = torus_case(40, 12.0, natom, 1.3, kap)
''')
r('''kappa={kap:<7g} identity''','''kappa={'proof' if kap is None else kap}  identity''')
r('''{w1:.3f} {w2:.3f} on {used} atoms")
''','''{w1:.3f} {w2:.3f} on {used} atoms"
              f"  sqrt(E/W)/F={energy:.3f}  control {control:.1e}")
        if kap == .1:
            nc &= control > 1e-5
        if kap is None:                           # hypothesis L sigma_max sqrt(A) <= 0.3 of the energy bound
            ok &= c <= .3 and energy <= 2.43
''')
r('''    report(5, ok, "TEST''','''    RESULT["nc5"] = nc
    print(f"    negative control, identity with 1.01 V (kappa = 0.1): {'fails, as it must' if nc else 'HOLDS'}")
    report(5, ok, "TEST''')
open(p,'w').write(s)
EOF
python3 -I ../patch.py verify.py && time python3 -I verify.py > check_output.txt 2> ../runs/v.err; echo exit $?; grep -A9 "weighted Poincare lemma by" check_output.txt | cut -c1-260; grep -c PASS check_output.txt; tail -3 ../runs/v.err
````

### TOOL RESULT  2026-12-27T22:57:10

````
real	0m4.604s
user	0m4.364s
sys	0m0.236s
exit 0
    weighted Poincare lemma by quadrature, 200 cases: largest left/right ratios 0.9884 and 0.3128
    torus N= 40 kappa=0.1  identity 0.0e+00  flux identity 0.0e+00  L=0.277  gradient lemma True  lemma ratios 0.618 0.097 on 40 atoms  sqrt(E/W)/F=0.687  control 3.2e-04
    torus N= 40 kappa=0.001  identity 7.0e-16  flux identity 0.0e+00  L=0.004  gradient lemma True  lemma ratios 0.824 0.173 on 40 atoms  sqrt(E/W)/F=0.724  control 3.5e-06
    torus N=  8 kappa=proof  identity 0.0e+00  flux identity 0.0e+00  L=0.000  gradient lemma True  lemma ratios 0.691 0.123 on 8 atoms  sqrt(E/W)/F=0.805  control 2.1e-07
    torus N= 40 kappa=proof  identity 5.7e-16  flux identity 2.2e-16  L=0.000  gradient lemma True  lemma ratios 0.742 0.261 on 40 atoms  sqrt(E/W)/F=0.607  control 3.8e-08
    torus N= 90 kappa=proof  identity 4.4e-16  flux identity 0.0e+00  L=0.000  gradient lemma True  lemma ratios 0.786 0.218 on 90 atoms  sqrt(E/W)/F=0.635  control 2.0e-08
    negative control, identity with 1.01 V (kappa = 0.1): fails, as it must
CLAIM 5: PASS  TEST of the weighted energy identity, the gradient lemma and the weighted Poincare lemma (periodic analogue in 3D, and Gauss-Hermite quadrature).
ALL CLAIMS PASS
7
time 4 s
````

### TOOL CALL Bash  2026-12-27T22:58:49

````
command:
cat > proof.md <<'EOF'
# The response matrix of Gaussian charge equilibration is bounded in the sup norm, uniformly in the system size

## 0. Statement

**Setting.** Let $N\ge 2$, $r_i\in\mathbb R^3$ with $|r_i-r_j|\ge r_{\min}>0$ for $i\ne j$, $\sigma_i\in[\sigma_{\min},\sigma_{\max}]$ with $0<\sigma_{\min}\le\sigma_{\max}<\infty$, and $\eta_i\ge\eta_{\min}>0$.
Put $g_i(x)=(2\pi\sigma_i^2)^{-3/2}e^{-|x-r_i|^2/(2\sigma_i^2)}$ and $J_{ij}=\iint g_i(x)g_j(y)|x-y|^{-1}dxdy$. These are the entries $J_{ii}=1/(\sigma_i\sqrt\pi)$ and $J_{ij}=\mathrm{erf}(r_{ij}/(\sqrt2\gamma_{ij}))/r_{ij}$ of the question.
Let $A=\mathrm{diag}(\eta)+J$, $P=I-\frac1N\mathbf 1\mathbf 1^T$ and
$$G=(PAP)^+=A^{-1}-\frac{(A^{-1}\mathbf 1)(A^{-1}\mathbf 1)^T}{\mathbf 1^TA^{-1}\mathbf 1}.$$

**Theorem.** Let $\rho=\min(r_{\min}/2,\sigma_{\min})$ and
$$\mathcal A=\max\Big(1,\ \frac{4.05\,\sigma_{\max}^5}{\eta_{\min}\,\sigma_{\min}^3\,\rho^3}\Big),\qquad
C(\theta)=\frac1{\eta_{\min}}+540\sqrt{\frac{\sigma_{\max}}{\eta_{\min}}}\ \mathcal A^{5/4}.$$
Then $\|G\|_{\infty\to\infty}=\max_i\sum_j|G_{ij}|\le C(\theta)$ for every $N\ge2$ and every configuration as above.

So the answer to the question is **Yes**, for every $\theta$. The constant does not use $\eta_{\max}$. It is not sharp.

**Corollary 1.** Under the same hypotheses (and also for $N=1$), $\|A^{-1}\|_{\infty\to\infty}\le C(\theta)$.

**Corollary 2.** For $N=2$ with equal $\sigma$ and $\eta$, $\|G\|_{\infty\to\infty}=\big(\eta+\frac1{\sigma\sqrt\pi}-\frac{\mathrm{erf}(r/(2\sigma))}{r}\big)^{-1}$. This tends to $1/\eta$ as $r\to0$. So the term $1/\eta_{\min}$ in $C(\theta)$ cannot be replaced by $c/\eta_{\min}$ with $c<1$ in a formula whose other terms stay $o(1/\eta_{\min})$, and no bound that is uniform in $r_{\min}$ can be below $1/\eta_{\min}$.

**Notation.** $\bar u_i=\int g_iu$. $V_*=\mathcal A/\sigma_{\max}^2$. $c=3/10$. The parameters of the proof are
$$L=\frac{c}{\sigma_{\max}\sqrt{\mathcal A}},\qquad m=\frac{L}{9.7},\qquad \kappa=\frac{m^2}{V_*},\qquad \mu^2=\frac{2m^2}{3}.$$
Letters $K,K',\dots$ denote finite numbers that may depend on the configuration and on $N$. They are used only to show that integrals converge and boundary terms vanish. They never enter $C(\theta)$.

**Idea.** The potential solves a Schrödinger equation with a nonlocal positive potential, for which the maximum principle fails. We test this equation with $\Gamma\psi$, where $\Gamma>0$ solves a *local* Schrödinger equation with a small coupling $\kappa$ and zero flux at infinity. The weight varies slowly, so all bad terms are small. Its flux balance gives $4\pi\sum_i\bar\Gamma_i/\eta_i=\int s$ for a fixed source $s$. This bounds the weighted source term independently of $N$, whatever the arrangement of atoms is.

## 1. Lemma 1 (density bound)

**Lemma 1.** $V(x):=4\pi\sum_i g_i(x)/\eta_i$ satisfies $0<V(x)\le V_*$ for all $x\in\mathbb R^3$.

*Proof.* Positivity is clear. Let $B_i=B(r_i,\rho)$. These balls are disjoint up to null sets, because $\rho\le r_{\min}/2$. The mean of $|x-y|^2$ over $y\in B_i$ is $|x-r_i|^2+\frac35\rho^2$. By Jensen's inequality for the exponential,
$$\frac1{|B_i|}\int_{B_i}e^{-|x-y|^2/(2\sigma_i^2)}dy\ \ge\ e^{-|x-r_i|^2/(2\sigma_i^2)}\,e^{-3\rho^2/(10\sigma_i^2)} .$$
Since $\rho\le\sigma_{\min}\le\sigma_i$, the last factor is at least $e^{-3/10}$. Moreover $(2\pi\sigma_i^2)^{-3/2}e^{-|z|^2/(2\sigma_i^2)}\le(\sigma_{\max}/\sigma_{\min})^3\gamma(z)$, where $\gamma$ is the normalised Gaussian of width $\sigma_{\max}$. Hence
$$\sum_ig_i(x)\le e^{3/10}\Big(\frac{\sigma_{\max}}{\sigma_{\min}}\Big)^3\frac{3}{4\pi\rho^3}\sum_i\int_{B_i}\gamma(x-y)dy\le e^{3/10}\Big(\frac{\sigma_{\max}}{\sigma_{\min}}\Big)^3\frac{3}{4\pi\rho^3}.$$
Multiply by $4\pi/\eta_{\min}$ and use $3e^{3/10}\le4.05$. The result is at most $\mathcal A/\sigma_{\max}^2$. $\square$

## 2. The function space

Let $H=\{u\in H^1_{loc}(\mathbb R^3):\nabla u\in L^2\}$ and $\|u\|_*^2=\int|\nabla u|^2+\int_{B(0,1)}u^2$. Constants belong to $H$.

**Lemma 2.** There is an absolute constant $K_0$ with $\int_{B(x,R)}u^2\le K_0R^3\|u\|_*^2$ for all $u\in H$, $x\in\mathbb R^3$, $R\ge1$.

*Proof.* The Poincaré inequality on a ball of radius $R$ is $\int_B|u-u_B|^2\le c_PR^2\int_B|\nabla u|^2$, where $u_B$ is the mean. If $B\subset B'$ are balls with radii $r\le r'\le4r$, then
$$|u_B-u_{B'}|^2\le\frac1{|B|}\int_{B'}|u-u_{B'}|^2\le\frac{c_Pr'^2}{|B|}\|\nabla u\|^2\le\frac{12c_P}{\pi r}\|\nabla u\|^2 .\qquad(2.1)$$
Take $B(x,R)\subset B(x,2R)\subset\dots\subset B(x,2^kR)$ with the smallest $k\ge0$ such that $2^kR\ge|x|+1$. Take also $B(0,1)\subset B(0,2)\subset\dots\subset B(0,2^j)$ with the smallest $j\ge0$ such that $2^j\ge|x|+2^kR$. Then $B(x,2^kR)\subset B(0,2^j)$ and $2^j<2(|x|+2^kR)\le4\cdot2^kR$ (note that $j\ge1$ or $2^j=1\le 2^kR$). So (2.1) applies to every consecutive pair and to the pair $B(x,2^kR)\subset B(0,2^j)$. All radii are at least 1, and in each chain they double. The sum of the differences is therefore at most a geometric series, and $|u_{B(x,R)}|\le|u_{B(0,1)}|+K\|\nabla u\|\le K'\|u\|_*$ with absolute $K,K'$. Finally $\int_{B(x,R)}u^2\le2|B|u_B^2+2c_PR^2\|\nabla u\|^2\le K_0R^3\|u\|_*^2$. $\square$

*Consequences.* Summing over the shells $2^k\le|x|<2^{k+1}$ gives
$$\int(1+|x|)^{-4}u^2\,dx\le K_1\|u\|_*^2\qquad(u\in H).\qquad(2.2)$$
$(H,\|\cdot\|_*)$ is complete. A Cauchy sequence converges in $L^2(B(0,R))$ for each $R\geq 1$ by Lemma 2, its gradients converge in $L^2(\mathbb R^3)$, and the limits fit together. Since $N$ is finite, $V\le K(1+|x|)^{-4}$, and $V$ has a positive lower bound on $B(0,1)$. So $\int|\nabla u|^2+\kappa\int Vu^2$ is the square of an equivalent Hilbert norm on $H$.

**Lemma 3 (cutoff).** Let $w\in C^2(\mathbb R^3)$ with $\nabla w\in L^2$, $|\nabla w(x)|\le K|x|^{-3}$ for $|x|\ge1$, and $|\Delta w|\le K(1+|x|)^{-4}$. Then $\int\nabla w\cdot\nabla h=\int(-\Delta w)h$ for all $h\in H$.

*Proof.* Let $\chi_R$ be a smooth cutoff, equal to 1 on $B(0,R)$ and 0 outside $B(0,2R)$, with $|\nabla\chi_R|\le2/R$. Then $\int\chi_R\nabla w\cdot\nabla h+\int h\nabla w\cdot\nabla\chi_R=\int(-\Delta w)\chi_Rh$. By Lemma 2 the second term is at most $\frac2R\big(\int_{R\le|x|\le2R}|\nabla w|^2\big)^{1/2}\big(\int_{B(0,2R)}h^2\big)^{1/2}\le\frac KRR^{-3/2}R^{3/2}\to0$. The other terms converge by dominated convergence, since $\nabla w\cdot\nabla h\in L^1$, and since $(1+|x|)^{-4}|h|\in L^1$ by (2.2) and Cauchy–Schwarz. $\square$

## 3. The weight

Fix the index $i_0$ of an atom and translate so that $r_{i_0}=0$. Let
$$v(x)=(1+\mu^2|x|^2)^{-2},\qquad s:=V_*v-\kappa^{-1}\Delta v .$$
A direct computation gives $-\Delta v=12\mu^2\,h(\mu^2|x|^2)\,v$ with $h(t)=\frac{1-t}{(1+t)^2}$. With $12\mu^2/\kappa=8m^2/\kappa=8V_*$ this is $s=V_*v\,(1+8h(\mu^2|x|^2))$. For $t\ge0$ we have $h(t)+\frac18=\frac{(t-3)^2}{8(1+t)^2}\ge0$ and $1-h(t)=\frac{t(t+3)}{(1+t)^2}\ge0$. Hence
$$0\le s\le9V_*v .\qquad(3.1)$$
Since $\nabla v=O(|x|^{-5})$, $\int\Delta v=0$, and
$$W:=\int s=V_*\int v=V_*\,\pi^2\mu^{-3}.\qquad(3.2)$$

**Lemma 4.** There is $\Gamma\in H\cap C^\infty$ with
$$\int\nabla\Gamma\cdot\nabla h+\kappa\int V\Gamma h=\kappa\int sh\qquad\text{for all }h\in H .\qquad(3.3)$$
It has these properties.
(a) $\int V\Gamma=\int s$, that is, $4\pi\sum_i\bar\Gamma_i/\eta_i=W$.
(b) $\Gamma\ge v>0$.
(c) $\Delta\Gamma=U\Gamma$ with $-9m^2\le U\le m^2$.
(d) $|\nabla\Gamma|\le L\Gamma$, hence $\Gamma(x)\le\Gamma(y)e^{L|x-y|}$ for all $x,y$.
(e) $\Gamma$ is bounded.

*Proof.* The functional $h\mapsto\kappa\int sh$ is bounded on $H$ by (2.2), because $0\le s\le K(1+|x|)^{-4}$ and $(\int s|h|)^2\le\int s\int sh^2$. The Riesz theorem in the equivalent norm of Section 2 gives $\Gamma$. Since $V$ and $s$ are smooth, interior elliptic regularity gives $\Gamma\in C^\infty$ and $-\Delta\Gamma+\kappa V\Gamma=\kappa s$ pointwise.

(a) Take $h=1\in H$ in (3.3), and use the definition of $V$.

(b) By Lemma 3, $\int\nabla v\cdot\nabla h=\int(\kappa s-\kappa V_*v)h$ for $h\in H$. Subtract (3.3) and take $h=w:=(v-\Gamma)_+$, which is in $H$. This gives $\int|\nabla w|^2+\kappa\int Vw^2=\kappa\int(V-V_*)vw\le0$. As $V>0$, $w=0$.

(c) $U=\kappa V-\kappa s/\Gamma$. By Lemma 1 and $s\ge0$, $U\le\kappa V_*=m^2$. By (3.1) and (b), $\kappa s/\Gamma\le9\kappa V_*v/\Gamma\le9m^2$, and $V>0$.

(d) Fix $x$ and let $M(r)$ be the mean of $\Gamma$ over the sphere of radius $r$ about $x$. By Darboux's formula $n(r)=rM(r)$ satisfies $n''(r)=r\,\langle\Delta\Gamma\rangle_r\le m^2n(r)$, with $n(0)=0$ and $n'(0)=\Gamma(x)$. Put $b(r)=m^2n-n''\ge0$. Then $n(r)=\Gamma(x)\frac{\sinh mr}m-\int_0^r\frac{\sinh m(r-t)}mb(t)dt$, so
$$M(r)\le\Gamma(x)\,S(mr),\qquad S(t)=\frac{\sinh t}t .\qquad(3.4)$$
Let $e$ be a unit vector and $R>0$. Put $k(z)=\frac{e\cdot z}{4\pi}(|z|^{-3}-R^{-3})$. In the sense of distributions $\Delta k=\partial_e\delta$ in $B(0,R)$, since $\frac{e\cdot z}{4\pi|z|^3}=-\partial_e\frac1{4\pi|z|}$ and $-\Delta\frac1{4\pi|z|}=\delta$. Also $k=0$ on $|z|=R$, where the outward normal derivative of $k$ is $-\frac{3}{4\pi R^3}\frac{e\cdot z}{R}$. Green's formula for $k$ and $\Gamma(x+\cdot)$ on $B(0,R)$ (applied outside a small ball about 0, whose radius tends to 0) gives
$$\partial_e\Gamma(x)=\frac{3}{4\pi R^3}\int_{|z|=R}\frac{e\cdot z}R\,\Gamma(x+z)\,dS-\int_{B(0,R)}k(z)\,\Delta\Gamma(x+z)\,dz .$$
Use $|e\cdot z|\le|z|$, $|\Delta\Gamma|\le9m^2\Gamma$, and (3.4) with $S$ increasing. The first term is at most $\frac3RM(R)$. The second is at most $9m^2\int_0^Rr(r^{-3}-R^{-3})M(r)r^2dr\le9m^2S(mR)\Gamma(x)\cdot\frac34R$. Hence
$$|\nabla\Gamma(x)|\le S(mR)\Big(\frac3R+\frac{27}4m^2R\Big)\Gamma(x).$$
For $R=\frac2{3m}$ the right side is $9m\,S(2/3)\,\Gamma(x)\le9.7\,m\,\Gamma(x)=L\Gamma(x)$. Integrate $|\nabla\log\Gamma|\le L$ along segments.

(e) By (c), $n''\ge-9m^2n$. In the same way $n(r)\ge\Gamma(x)\frac{\sin3mr}{3m}$ for $0\le r\le\frac\pi{3m}$, so $M(r)\ge\frac2\pi\Gamma(x)$ for $r\le R_1:=\frac\pi{6m}$. Averaging over $B(x,R_1)$ gives $\Gamma(x)\le\frac{\pi}{2|B(x,R_1)|}\int_{B(x,R_1)}\Gamma$. By Lemma 2 (with radius $\max(1,R_1)$) and Cauchy–Schwarz this is bounded independently of $x$. $\square$

*Remark.* Property (a) is where neutrality enters. The test function 1 is allowed because $H$ contains the constants. The weight that decays at infinity only satisfies $\int V\Gamma\le\int s$, and it cannot be paired with a potential that tends to a nonzero constant.

## 4. A Poincaré inequality with the weight

For a standard normal vector $n\in\mathbb R^3$ and $t\ge0$ put
$$e(t):=\mathbb E\cosh(\sqrt t\,|n|)=\sum_{k\ge0}\frac{t^k}{(2k)!}\,(2k+1)!!=\sum_{k\ge0}\frac{2k+1}{2^kk!}t^k=(1+t)e^{t/2}.$$
For $y\geq 0$ let
$$\tau^2(y)=2e(y)-4e(y/4)+2,\qquad p(y)=\frac1{\sqrt{1-\tau^2(y)}-\sqrt y/2},\qquad \epsilon(y)=e^{\sqrt{3y}/2}\sqrt{2e(y)-2}\;p(y),$$
as long as $\tau^2(y)<1$ and the denominator of $p$ is positive. The coefficients of $t^k$ in $\tau^2$ are $\frac{2k+1}{2^kk!}(2-4^{1-k})\ge0$ for $k\ge1$, and the constant terms cancel. So $\tau^2$ and $p$ are nondecreasing, and so is $\sqrt{(2e(y)-2)/y}$.

**Lemma 5.** Let $\Gamma$ be as in Lemma 4, let $\psi\in C^1$ be bounded with $\nabla\psi\in L^2$, let $y_i=(L\sigma_i)^2$ and $\varphi=\psi-\bar\psi_i$. Then
$$\int g_i\Gamma\varphi^2\le p(y_i)^2\sigma_i^2\int g_i\Gamma|\nabla\psi|^2,\qquad
\Big|\int g_i\Gamma\varphi\Big|\le\epsilon(y_i)\,\sigma_i\,\bar\Gamma_i^{1/2}\Big(\int g_i\Gamma|\nabla\psi|^2\Big)^{1/2}.$$

*Proof.* Let $\|\cdot\|$ be the norm of $L^2(g_idx)$, $h=\sqrt\Gamma\,\varphi$ and $a=\Gamma(r_i)^{1/2}$. Since $\int g_i\varphi=0$, we have $\int g_ih\,\Gamma^{-1/2}=0$.
The Gaussian Poincaré inequality is $\|h\|^2-(\int g_ih)^2\le\sigma_i^2\|\nabla h\|^2$. (In the Hermite basis the left side is $\sum_{\alpha\ne0}c_\alpha^2$ and the right side is $\sum_\alpha|\alpha|c_\alpha^2$.)
By Lemma 4(d), $|\nabla h|\le\sqrt\Gamma|\nabla\psi|+\frac L2|h|$, so $\sigma_i\|\nabla h\|\le\sigma_i\|\sqrt\Gamma\nabla\psi\|+\frac{\sqrt{y_i}}2\|h\|$.
Also $\int g_ih=\int g_ih(1-a\Gamma^{-1/2})$. With $z=x-r_i$ and $u=L|z|/2$, Lemma 4(d) gives $e^{-u}\le a\Gamma(x)^{-1/2}\le e^u$. Hence $(1-a\Gamma^{-1/2})^2\le(e^u-1)^2\le(e^u-1)^2+(e^{-u}-1)^2=2\cosh2u-4\cosh u+2$. The $g_i$-mean of the last expression is $\tau^2(y_i)$, because $z=\sigma_in$ in law. So $|\int g_ih|\le\tau\|h\|$. Together,
$$\sqrt{1-\tau^2}\,\|h\|\le\sigma_i\|\sqrt\Gamma\nabla\psi\|+\tfrac{\sqrt{y_i}}2\|h\| ,$$
which is the first claim. (All norms are finite, since $\Gamma$ and $\psi$ are bounded, and if $\|\sqrt\Gamma\nabla\psi\|=\infty$ there is nothing to prove.)
For the second, $\int g_i\Gamma\varphi=\int g_i(\sqrt\Gamma-a^2\Gamma^{-1/2})h$. Here $|\sqrt\Gamma-a^2\Gamma^{-1/2}|=2a\,|\sinh(\frac12\log(\Gamma/a^2))|\le2a\sinh(L|z|/2)$, and the $g_i$-mean of $4\sinh^2(L|z|/2)=2\cosh(L|z|)-2$ is $2e(y_i)-2$. Finally Jensen's inequality gives $\bar\Gamma_i\ge a^2\int g_ie^{-L|z|}\ge a^2e^{-L\int g_i|z|}\ge a^2e^{-\sqrt{3y_i}}$, so $a\le\bar\Gamma_i^{1/2}e^{\sqrt{3y_i}/2}$. $\square$

## 5. The potential

Let $f\in\mathbb R^N$ with $|f_i|\le F$, and $q=Gf$. Then $\sum q_i=0$ and $PAPq=Pf$, so there is $\lambda\in\mathbb R$ with $\eta_iq_i+(Jq)_i+\lambda=f_i$ for all $i$. Define
$$\psi(x)=\lambda+\sum_jq_j\int\frac{g_j(y)}{|x-y|}dy .$$
$\psi$ is smooth and bounded. By the definition of $J$, $\bar\psi_i=\lambda+(Jq)_i=f_i-\eta_iq_i$, so
$$q_i=\frac{f_i-\bar\psi_i}{\eta_i},\qquad-\Delta\psi=4\pi\sum_jq_jg_j .\qquad(5.1)$$
Each function $\int g_j(y)|x-y|^{-1}dy=\mathrm{erf}(|x-r_j|/(\sqrt2\sigma_j))/|x-r_j|$ equals $|x-r_j|^{-1}$ up to a term with Gaussian decay, with all derivatives. As $\sum q_j=0$, $\nabla\psi=O(|x|^{-3})$, and so $\nabla\psi\in L^2$. By Lemma 3,
$$\int\nabla\psi\cdot\nabla h=4\pi\sum_j\frac{f_j-\bar\psi_j}{\eta_j}\int g_jh\qquad\text{for all }h\in H .\qquad(5.2)$$

**Lemma 6 (weighted identity).** With $\Gamma$ from Lemma 4 and $D:=\int\Gamma|\nabla\psi|^2<\infty$,
$$D+\frac\kappa2\int s\psi^2+4\pi\sum_i\frac{\bar\psi_i}{\eta_i}\int g_i\Gamma\psi=\frac\kappa2\int V\Gamma\psi^2+4\pi\sum_i\frac{f_i}{\eta_i}\int g_i\Gamma\psi .$$

*Proof.* $\Gamma$ and $\psi$ are bounded with gradients in $L^2$. So $\Gamma\psi\in H$ and $\psi^2\in H$. Take $h=\Gamma\psi$ in (5.2). The left side is $D+\int\psi\nabla\psi\cdot\nabla\Gamma=D+\frac12\int\nabla\Gamma\cdot\nabla(\psi^2)$. By (3.3) with $h=\psi^2$ the last term is $\frac\kappa2\int s\psi^2-\frac\kappa2\int V\Gamma\psi^2$. $\square$

## 6. The energy estimate

Put $Q:=4\pi\sum_i\bar\Gamma_i\bar\psi_i^2/\eta_i$, $E:=D+Q$ and $\varphi_i=\psi-\bar\psi_i$, $R_i=\int g_i\Gamma\varphi_i$. So $\int g_i\Gamma\psi=\bar\Gamma_i\bar\psi_i+R_i$. Let $\epsilon_*=\max_i\epsilon(y_i)\sigma_i$, $p_*=\max_ip(y_i)$ and $\delta=\epsilon_*\sqrt{V_*}$. By Lemma 1,
$$4\pi\sum_i\frac1{\eta_i}\int g_i\Gamma|\nabla\psi|^2=\int V\Gamma|\nabla\psi|^2\le V_*D .\qquad(6.1)$$
Drop the term $\frac\kappa2\int s\psi^2\ge0$ in Lemma 6. This leaves
$$E\le-4\pi\sum_i\frac{\bar\psi_iR_i}{\eta_i}+\frac\kappa2\int V\Gamma\psi^2+4\pi\sum_i\frac{f_i}{\eta_i}(\bar\Gamma_i\bar\psi_i+R_i).$$
By Lemma 5, Cauchy–Schwarz and (6.1), the first term is at most $\epsilon_*Q^{1/2}(V_*D)^{1/2}=\delta\sqrt{QD}\le\frac\delta2E$.
For the second, $\psi^2\le2\bar\psi_i^2+2\varphi_i^2$, so it is at most $\kappa Q+\kappa p_*^2\sigma_{\max}^2V_*D=\kappa Q+p_*^2m^2\sigma_{\max}^2D$.
For the third, Lemma 4(a), Lemma 5 and Cauchy–Schwarz give at most $F\sqrt W\sqrt Q+F\sqrt W\,\delta\sqrt D\le F\sqrt W\sqrt{1+\delta^2}\sqrt E$.
With $\beta:=\max(\kappa,p_*^2m^2\sigma_{\max}^2)$ we get
$$\Big(1-\frac\delta2-\beta\Big)\sqrt E\le\sqrt{1+\delta^2}\,F\sqrt W .\qquad(6.2)$$

## 7. The numbers

Each inequality with a decimal in this section is checked in interval arithmetic by `verify.py`, CLAIM 2. The arguments that reduce everything to $\mathcal A=1$ and $y=c^2$ are these.

* $\sigma_{\max}L=c/\sqrt{\mathcal A}$, so $y_i\le c^2/\mathcal A\le c^2=0.09$. There $\tau^2\le0.1441$ and $p_*\le p(0.09)\le1.2901$.
* $\sqrt{(2e(y)-2)/y}$ is nondecreasing, so $\sqrt{2e(y_i)-2}\le\frac{\sqrt{y_i}}c\sqrt{2e(c^2)-2}\le\mathcal A^{-1/2}\sqrt{2e(c^2)-2}$. As $\sigma_i\sqrt{V_*}\le\sqrt{\mathcal A}$, the powers of $\mathcal A$ cancel, and $\delta\le e^{\sqrt3c/2}\sqrt{2e(c^2)-2}\;p(c^2)\le0.89$.
* $(m\sigma_{\max})^2=\frac{(c/9.7)^2}{\mathcal A}\le(c/9.7)^2$ and $\kappa=\frac{m^2\sigma_{\max}^2}{\mathcal A}\le(c/9.7)^2$. As $p_*\le p(c^2)$ and $p(c^2)\ge1$, $\beta\le(c/9.7)^2p(c^2)^2\le0.002$.
* Hence $\sqrt E\le\frac{\sqrt{1+0.89^2}}{1-0.445-0.002}F\sqrt W\le2.43\,F\sqrt W$. (The left factor in (6.2) decreases in $\delta$ and $\beta$, and the right one increases in $\delta$, so upper bounds for $\delta$ and $\beta$ are what is needed.)

**Conclusion.** The atom $i_0$ sits at the origin. By Lemma 4(b) and Jensen's inequality for the convex function $t\mapsto(1+t)^{-2}$,
$$\bar\Gamma_{i_0}\ge\int g_{i_0}v\ge(1+3\mu^2\sigma_{i_0}^2)^{-2}\ge(1+2m^2\sigma_{\max}^2)^{-2}\ge1.002^{-2}.$$
Since $\frac{4\pi}{\eta_{i_0}}\bar\Gamma_{i_0}\bar\psi_{i_0}^2\le Q\le E$ and $W=V_*\pi^2\mu^{-3}$,
$$|\bar\psi_{i_0}|\le1.002\cdot2.43\,F\Big(\frac{\eta_{i_0}V_*\pi}{4\mu^3}\Big)^{1/2}.$$
Insert $V_*=\mathcal A\sigma_{\max}^{-2}$ and $\mu=\sqrt{2/3}\,\frac c{9.7}\,\sigma_{\max}^{-1}\mathcal A^{-1/2}$. The powers combine to $\sqrt{\eta_{i_0}\sigma_{\max}}\,\mathcal A^{1/2+3/4}$, and
$$|\bar\psi_{i_0}|\le F\cdot1.002\cdot2.43\sqrt{\frac\pi4}\Big(\sqrt{\tfrac23}\tfrac c{9.7}\Big)^{-3/2}\sqrt{\eta_{i_0}\sigma_{\max}}\,\mathcal A^{5/4}\le540\,F\sqrt{\eta_{i_0}\sigma_{\max}}\,\mathcal A^{5/4}.$$
By (5.1), $|q_{i_0}|\le\frac F{\eta_{i_0}}+540F\sqrt{\sigma_{\max}/\eta_{i_0}}\,\mathcal A^{5/4}\le C(\theta)F$. The atom $i_0$ was arbitrary, and neither $\mathcal A$ nor the numbers depend on it. The maximum of $|(Gf)_{i_0}|$ over $|f_j|\le1$ is $\sum_j|G_{i_0j}|$. This proves the Theorem. $\blacksquare$

## 8. Proof of the corollaries

**Corollary 1.** Add $M\geq 1$ atoms with $\sigma=\sigma_{\min}$ and $\eta=\eta_{\min}$, with all distances among them and to the given atoms at least $T\ge r_{\min}$. The Theorem holds for the enlarged configuration with the same $\theta$. Extend $f$, $|f_i|\le1$, by zero. As $T\to\infty$ the enlarged matrix converges to the block matrix $\mathrm{diag}(A,\omega I_M)$ with $\omega=\eta_{\min}+1/(\sigma_{\min}\sqrt\pi)$, and $G$ depends continuously on a positive definite matrix. So the bound $C(\theta)$ holds for the limit charges $(q,p)$. They satisfy $Aq+\lambda\mathbf 1=f$, $\omega p_k+\lambda=0$ and $\sum q_i+\sum p_k=0$. Thus $\lambda\,(\mathbf 1^TA^{-1}\mathbf 1+M/\omega)=\mathbf 1^TA^{-1}f$, and $\lambda\to0$ as $M\to\infty$. Therefore $|(A^{-1}f)_i|\le C(\theta)$. $\square$

**Corollary 2.** For $N=2$ with equal parameters, $PAP$ acts on the span of $(1,-1)$ as multiplication by $\nu=\eta+J_{11}-J_{12}$. So $G=\frac1{2\nu}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ and each row sum is $1/\nu$. As $r\to0$, $J_{12}=\mathrm{erf}(r/(2\sigma))/r\to\frac1{\sigma\sqrt\pi}=J_{11}$. $\square$

## 9. Hypotheses and what is not claimed

* Used: dimension 3, the hard core, two-sided bounds on $\sigma_i$, the lower bound on $\eta_i$. Not used: $\eta_{\max}$, periodicity, any lower bound on the density, connectedness, equal parameters.
* The standard facts used without proof are the Riesz theorem, interior elliptic regularity for smooth coefficients, the Poincaré inequality on balls, Darboux's formula for spherical means and Green's formula.
* The constant is far from sharp. Computed norms in the test families are smaller by a factor of more than 3000. The true dependence on $\eta_{\min}$ and $r_{\min}$ is not determined here.
* No decay rate of $|G_{ij}|$ in the distance is claimed.
EOF
grep -n ';' proof.md | head; grep "max ratio" check_output.txt | cut -c1-140
````

### TOOL RESULT  2026-12-27T22:58:49

````
98:$$\tau^2(y)=2e(y)-4e(y/4)+2,\qquad p(y)=\frac1{\sqrt{1-\tau^2(y)}-\sqrt y/2},\qquad \epsilon(y)=e^{\sqrt{3y}/2}\sqrt{2e(y)-2}\;p(y),$$
144:* $\sqrt{(2e(y)-2)/y}$ is nondecreasing, so $\sqrt{2e(y_i)-2}\le\frac{\sqrt{y_i}}c\sqrt{2e(c^2)-2}\le\mathcal A^{-1/2}\sqrt{2e(c^2)-2}$. As $\sigma_i\sqrt{V_*}\le\sqrt{\mathcal A}$, the powers of $\mathcal A$ cancel, and $\delta\le e^{\sqrt3c/2}\sqrt{2e(c^2)-2}\;p(c^2)\le0.89$.
CLAIM 1: PASS  TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all families, max ratio 3.2e-04. (PAP)G = P and G1 = 0 hold.
CLAIM 3: PASS  TEST of Lemma 1: V <= 4.05 (smax/smin)^3/(eta_min rho^3) on 60 lattices, max ratio 0.546.
````

### TOOL CALL Bash  2026-12-27T22:59:15

````
command:
cat > ../patch2.py <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
a=s.index("So the term $1/\\eta_{\\min}$ in $C(\\theta)$ cannot"); b=s.index("no bound that is uniform in $r_{\\min}$")
s=s[:a]+"So "+s[b:]
s=s.replace("no bound that is uniform in $r_{\\min}$ can be below $1/\\eta_{\\min}$","no bound that is uniform in $r_{\\min}$ can be below $1/\\eta_{\\min}$, and the dependence on $\\eta_{\\min}$ is real")
open(p,'w').write(s)
v=sys.argv[2]; s=open(v).read()
a='''    report(1, ok and okp,'''
assert s.count(a)==1
s=s.replace(a,'''    # random instances with extreme parameters, theta taken from the configuration itself
    wr = 0.0
    for t in range(1500):
        n = int(RNG.integers(2, 40))
        p = RNG.normal(size=(n, 3)) * 10 ** RNG.uniform(-1, 2) * (1, 1, RNG.choice([0, 1]))
        s = 10 ** RNG.uniform(-1, 1) * 10 ** (RNG.random(n) * RNG.choice([0, 1]))
        e = 10 ** RNG.uniform(-3, 3) * 10 ** (3 * RNG.random(n) * RNG.choice([0, 1]))
        _, Ai, G, dmin = response(p, s, e)
        C = C_theta(dmin, s.min(), s.max(), e.min())
        ok &= supnorm(G) <= C
        okA &= supnorm(Ai) <= C
        wr = max(wr, supnorm(G) / C)
    print(f"    1500 random instances with extreme parameters: max ||G||/C(theta) = {wr:.1e}")
    report(1, ok and okp,''')
s=s.replace('''families, max ratio {worst:.1e}.''','''families and random instances, max family ratio {worst:.1e}.''')
open(v,'w').write(s)
EOF
python3 -I ../patch2.py proof.md verify.py
python3 -I verify.py > check_output.txt 2> ../runs/v.err; echo exit $?; grep -E "CLAIM|random inst|ALL|control" check_output.txt | cut -c1-200; cat ../runs/v.err; grep -n "Corollary 2\.\*\* For" proof.md | cut -c1-420; date -u; python3 -c "import sympy;print(sympy.__version__)"
````

### TOOL RESULT  2026-12-27T22:59:20

````
exit 0
    1500 random instances with extreme parameters: max ||G||/C(theta) = 1.5e-03
CLAIM 1: PASS  TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all families and random instances, max family ratio 3.2e-04. (PAP)G = P and G1 = 0 hold.
    negative control, bound 2/eta_min instead of C(theta): violated, as it must be
CLAIM 6: PASS  TEST of the corollaries: ||A^-1|| <= C(theta) in all families, G with M far atoms tends to A^-1 (errors 6.4e-03, 1.9e-03, 4.8e-04). The pair formula holds and eta*||G|| reaches 1.000000
    negative controls: c = 1/2 fails, c = 1/5 fails
CLAIM 2: PASS  RIGOROUS (interval arithmetic): all scalar inequalities of Section 7, L <= 9.7 m, delta <= 0.89, small <= 0.002, ratio <= 2.43, final factor <= 540, 3exp(0.3) <= 4.05.
CLAIM 3: PASS  TEST of Lemma 1: V <= 4.05 (smax/smin)^3/(eta_min rho^3) on 60 lattices, max ratio 0.548.
    negative control, decaying weight instead of zero flux: int V Gamma = int s fails, as it must
CLAIM 4: PASS  symbolic identities for v and s (exact). TEST of the weight lemma on 9 radial cases in R^3: |int V Gamma/int s - 1| <= 1e-11, Gamma >= v, |grad Gamma|/(m Gamma) <= 1.35 <= 9.7.
    torus N= 40 kappa=0.1  identity 1.2e-16  flux identity 3.3e-16  L=0.327  gradient lemma True  lemma ratios 0.439 0.132 on 40 atoms  sqrt(E/W)/F=0.725  control 3.4e-04
    torus N= 40 kappa=0.001  identity 4.1e-16  flux identity 0.0e+00  L=0.005  gradient lemma True  lemma ratios 0.807 0.145 on 40 atoms  sqrt(E/W)/F=0.683  control 3.4e-06
    torus N=  8 kappa=proof  identity 6.5e-16  flux identity 0.0e+00  L=0.000  gradient lemma True  lemma ratios 0.740 0.163 on 8 atoms  sqrt(E/W)/F=0.804  control 6.9e-08
    torus N= 40 kappa=proof  identity 3.5e-16  flux identity 0.0e+00  L=0.000  gradient lemma True  lemma ratios 0.786 0.125 on 40 atoms  sqrt(E/W)/F=0.715  control 2.4e-08
    torus N= 90 kappa=proof  identity 1.2e-16  flux identity 1.1e-16  L=0.000  gradient lemma True  lemma ratios 0.771 0.161 on 90 atoms  sqrt(E/W)/F=0.634  control 2.0e-08
    negative control, identity with 1.01 V (kappa = 0.1): fails, as it must
CLAIM 5: PASS  TEST of the weighted energy identity, the gradient lemma and the weighted Poincare lemma (periodic analogue in 3D, and Gauss-Hermite quadrature).
ALL CLAIMS PASS
time 4 s
19:**Corollary 2.** For $N=2$ with equal $\sigma$ and $\eta$, $\|G\|_{\infty\to\infty}=\big(\eta+\frac1{\sigma\sqrt\pi}-\frac{\mathrm{erf}(r/(2\sigma))}{r}\big)^{-1}$. This tends to $1/\eta$ as $r\to0$. So no bound that is uniform in $r_{\min}$ can be below $1/\eta_{\min}$, and the dependence on $\eta_{\min}$ is real.
160:**Corollary 2.** For $N=2$ with equal parameters, $PAP$ acts on the span of $(1,-1)$ as multiplication by $\nu=\eta+J_{11}-J_{12}$. So $G=\frac1{2\nu}\begin{pmatrix}1&-1\\-1&1\end{pmatrix}$ and each row sum is $1/\nu$. As $r\to0$, $J_{12}=\mathrm{erf}(r/(2\sigma))/r\to\frac1{\sigma\sqrt\pi}=J_{11}$. $\square$
Sun Dec 27 22:59:20 UTC 2026
1.14.0
````

### TOOL CALL Bash  2026-12-27T23:00:00

````
command:
cat > ../patch3.py <<'EOF'
import sys
p,v=sys.argv[1:]
s=open(p).read()
a="Computed norms in the test families are smaller by a factor of more than 3000."
assert a in s
s=s.replace(a,"In the tests of `verify.py` the computed norm is at most $0.0004\\,C(\\theta)$ in the structured families and at most $0.002\\,C(\\theta)$ in the random instances.")
open(p,'w').write(s)
s=open(v).read()
a='''    report(1, ok and okp, "TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all '''
assert s.count('    report(1, ok and okp,')==1
s=s.replace('    report(1, ok and okp,','    ok &= worst <= 4e-4 and wr <= 2e-3        # the two ratios quoted in proof.md and README.md\n    report(1, ok and okp,')
s=s.replace('max family ratio {worst:.1e}.','ratios at most 0.0004 (families) and 0.002 (random).')
open(v,'w').write(s)
EOF
python3 -I ../patch3.py proof.md verify.py
cat > README.md <<'EOF'
# Uniform sup-norm stability of Gaussian charge equilibration (QEq) in three dimensions

**Question.** Is the neutral QEq response matrix G = (PAP)^+, A = diag(eta) + J, bounded in the norm max_i sum_j |G_ij| by a constant that depends only on theta = (r_min, sigma_min, sigma_max, eta_min, eta_max), for all N and all hard-core configurations?

**Answer: Yes, for every theta.** With rho = min(r_min/2, sigma_min) and
A_0 = max(1, 4.05 sigma_max^5 / (eta_min sigma_min^3 rho^3)),

    max_i sum_j |G_ij|  <=  C(theta) = 1/eta_min + 540 sqrt(sigma_max/eta_min) A_0^(5/4)

for every N >= 2 and every admissible configuration. The constant does not use eta_max. Voids, surfaces, clusters, isolated atoms and mixed parameters are all covered. The full proof is in `proof.md`.

**Consequence.** A uniform error eps in the electronegativities changes every charge by at most C(theta) eps, whatever the system size is.

## Method in four lines

1. The potential psi (with the Lagrange multiplier added) solves a Schrödinger equation with a nonlocal positive potential. The maximum principle fails for it.
2. Test this equation with Gamma psi. Gamma > 0 solves a local Schrödinger equation with small coupling and zero flux at infinity, centred at the atom of interest.
3. Gamma varies slowly, so the nonlocal error terms are absorbed by a weighted Poincaré inequality.
4. The flux balance of Gamma gives 4 pi sum_i Gamma_i/eta_i = int s exactly. This makes the source term finite independently of N and of the arrangement.

## Claims

1. **Theorem.** The bound above. Proved in `proof.md`, Sections 1 to 7. The program tests it on 16 structured configurations (up to 2109 atoms) and 1500 random instances with extreme parameters. The computed norm is at most 0.0004 C(theta) in the first set and at most 0.002 C(theta) in the second.
2. **Constants.** All scalar inequalities behind the number 540 hold. Checked rigorously in interval arithmetic.
3. **Density bound (Lemma 1).** 4 pi sum_i g_i(x)/eta_i <= 4.05 (sigma_max/sigma_min)^3/(eta_min rho^3). Proved, and tested on 60 lattices.
4. **Weight (Lemma 4).** Gamma >= v, |grad Gamma| <= 9.7 m Gamma, and the flux identity. Proved. The algebraic identities are checked symbolically, and the lemma is tested on 9 radial cases in the whole space.
5. **Weighted energy identity and Poincaré lemma (Lemmas 5 and 6).** Proved. Tested in a periodic three-dimensional analogue and by quadrature.
6. **Corollaries.** The same constant bounds the matrix A^-1. For two equal atoms the norm is 1/(eta + J_11 - J_12), which tends to 1/eta as the distance tends to 0. Proved, and tested.

A line `CLAIM n: PASS` says in words whether it is a rigorous check or a floating-point test. The theorem rests on the written proof, not on the tests.

## Reproduce

    python3 -I verify.py

It takes well under a minute on one core and needs numpy, scipy, sympy and mpmath. The saved output is `check_output.txt`. Negative controls: the bound 2/eta_min is violated, two wrong values of the parameter c fail, a weight that decays at infinity breaks the flux identity, and a potential that is wrong by 1 percent breaks the energy identity.

## Closest earlier results

- B. Niethammer and J. J. L. Velázquez, Screening in Interacting Particle Systems (doi 10.1007/s00205-005-0401-6), Theorem 3.2. Exponential screening for irregular grounded balls. It needs a lower bound on the capacity density in every unit cube, and it uses the maximum principle.
- R. Höfer and J. J. L. Velázquez, arXiv:1603.06750, Lemma 4.13 and Remark 4.14. Exponential screening by an energy argument without the maximum principle, for a periodic lattice of grounded balls.
- F. Nazar and C. Ortner, arXiv:1509.06753. Energy estimates with slowly varying weights for the Thomas-Fermi-von Weizsäcker model, under a lower density condition.

New here: no lower density condition and no periodicity, the smeared (nonlocal) charge equilibration operator for which the maximum principle fails, the neutrality constraint, the weight with its exact flux identity, and an explicit constant. For the QEq matrix the problem statement lists only the bound sqrt(N)/eta_min.

## What stays open

The stated question is settled. The constant is far from sharp. The optimal dependence on eta_min and r_min, and decay rates of G_ij in the distance for general configurations, are not treated.
EOF
cat >> log.md <<'EOF'
- 2026-12-27 22:50 UTC. Started the full proof. Public issue search: no submission on this problem.
- 2026-12-27 22:54 UTC. Simplified the route. The weight is now found directly in a space that contains the constants, so the flux identity is one line. The gradient bound follows from spherical means, without a Harnack inequality. The final step uses the energy term of the central atom only. All constants are explicit, and eta_max is not needed.
- 2026-12-27 22:55 UTC. First full run of the checker passed. The periodic identities held to rounding error, which looked too good. Perturbing the charges, the potential and the solver tolerance made the residuals rise to 3e-3, 3e-4 and 2e-8, so the test does respond to errors. One such perturbation is now a permanent negative control.
- 2026-12-27 22:56 UTC. Repeated the public issue search, the citation search and four web searches (exact claim, general theorem, theses, personal pages and Zenodo). No proof or refutation was found.
- 2026-12-27 22:59 UTC. Checked the written proof line by line. Reworded Corollary 2, which had claimed more than was shown about the form of the constant. Added 1500 random instances with extreme parameters. All pass.
EOF
cat >> sources.md <<'EOF'
- https://github.com/OpenRSI-Foundation/physics-commons/issues/10979 (the problem statement and its one comment). Taken: the exact question, the acceptance criteria and the known bound sqrt(N)/eta_min.
- Final searches of 2026-12-27: four web searches and the citation lists of arXiv 1603.06750, 2009.06484, 2406.10915 and 1509.06753 (titles only). Nothing on the exact claim. An Illinois dissertation (Theory and Applications of Fluctuating-Charge Models) appeared in the results and was not opened.
EOF
cat > ../mk.py <<'EOF'
import json,sys
d=dict(
[setup field], claim="full solution",
title="Yes: the neutral QEq response matrix has an l_inf bound uniform in N, with an explicit constant C(theta)",
open_part="The whole question: whether max_i sum_j |G_ij| is bounded uniformly in N over all hard-core configurations for every theta. The answer is Yes, with an explicit constant and with the neutrality correction included.",
builds_on="None",
result="The answer is Yes for every theta. Let rho = min(r_min/2, sigma_min) and A_0 = max(1, 4.05 sigma_max^5/(eta_min sigma_min^3 rho^3)). Then for every N >= 2 and every admissible configuration the neutral response matrix G = (PAP)^+ satisfies max_i sum_j |G_ij| <= C(theta) = 1/eta_min + 540 sqrt(sigma_max/eta_min) A_0^(5/4). The constant does not depend on eta_max, and no periodicity, density or connectedness condition is used. The proof tests the equation for the potential with a positive weight that solves a local Schrödinger equation with small coupling and zero flux at infinity. The flux balance of this weight bounds the source term independently of N, so no maximum principle is needed. The same constant bounds the matrix A^-1. For two equal atoms the norm tends to 1/eta as their distance tends to 0, so a dependence on eta_min is necessary. The constant is far from sharp.",
checker_note="The scalar constants are verified in interval arithmetic and the algebraic identities symbolically. The theorem rests on the written proof, and the program tests it and each lemma numerically on structured and random configurations with negative controls.",
sources=[
"Physics Commons issue 10979, https://github.com/OpenRSI-Foundation/physics-commons/issues/10979, the question and the known bound sqrt(N)/eta_min",
"Ko, Finkler, Goedecker, Behler, arXiv:2009.06484, https://arxiv.org/abs/2009.06484, Eqs. (2) to (6), the QEq energy and the matrix A",
"Erhard et al., arXiv:2612.30432, https://arxiv.org/abs/2612.30432, abstract and formula for J_ij",
"Gubler et al., arXiv:2403.02155, https://arxiv.org/abs/2403.02155, one passage on conjugate gradient iterations",
"Baldwin et al., arXiv:2603.14700, https://arxiv.org/abs/2603.14700, abstract",
"Niethammer and Velázquez, Screening in Interacting Particle Systems, doi 10.1007/s00205-005-0401-6, preprint copy https://www.wias-berlin.de/people/koenig/www/FG/NV2.pdf, Theorem 3.2 and hypothesis (H4), closest earlier result",
"Höfer and Velázquez, arXiv:1603.06750, https://arxiv.org/abs/1603.06750, Lemma 4.13 and Remark 4.14, screening by an energy argument",
"Nazar and Ortner, arXiv:1509.06753, https://arxiv.org/abs/1509.06753, Theorem 5 and Lemmas 14 to 16, weighted energy estimates for another model",
"Thomas, Baldwin, Csányi, Ortner, arXiv:2406.10915, https://arxiv.org/abs/2406.10915, Theorems 4 and 8 and Remark 11, size dependence of a related sup-norm estimate",
"arXiv:1810.03342, https://arxiv.org/abs/1810.03342, Remarks 1.4 and 1.6, screening for periodic crystals",
"arXiv:2611.03687 (samQEq), https://arxiv.org/abs/2611.03687, Section 6.1, only definiteness and diagonal dominance conditions"],
software=sys.argv[1],
notes=[
"Method: weighted energy estimate for the potential, with a slowly varying positive weight of zero total flux.",
"Hypotheses: dimension 3, minimum distance r_min, two-sided bounds on sigma_i, lower bound on eta_i. No use of eta_max.",
"Open: sharp constant, optimal dependence on eta_min and r_min, decay rates of G_ij for general configurations.",
"Closest earlier results: Niethammer and Velázquez, Theorem 3.2 (grounded balls, density bounded below, maximum principle) and Höfer and Velázquez, arXiv:1603.06750, Lemma 4.13 (periodic lattice, energy argument).",
"New beyond them: arbitrary voids and clusters, the nonlocal smeared-charge operator, the neutrality constraint, the exact flux identity of the weight, an explicit constant.",
"The numerical tests are floating-point tests. They support the proof and do not replace it."],
[setup field])
assert len(d["title"])<=110
json.dump(d,open("summary.json","w"),indent=1,ensure_ascii=False)
EOF
python3 -I ../mk.py "$(python3 -c 'import sys,numpy,scipy,sympy,mpmath;print(f"Python {sys.version.split()[0]}, numpy {numpy.__version__}, scipy {scipy.__version__}, sympy {sympy.__version__}, mpmath {mpmath.__version__}")')"
python3 -I verify.py > check_output.txt 2> ../runs/v.err; echo exit $?; grep -c "CLAIM.*PASS " check_output.txt; grep "CLAIM 1" check_output.txt; grep -c "N= .*C(theta)=" check_output.txt
grep -n ';' README.md log.md sources.md summary.json check_output.txt | cut -c1-160
grep -niE "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" *.md *.json *.py | cut -c1-120; tail -c 700 log.md | head -3; ls; date -u
python3 -I /TOOLS/list_issues.py PC-9010979 --comments 10979 | tail -4 | cut -c1-300
````

### TOOL CALL Bash  2026-12-27T23:00:04

````
command:
cd /WORK/PC-9010979; cat >> notes.md <<'EOF'

## State: proof complete, deliverables written (2026-12-27 23:0x UTC)
## Self-attack list
- Direction of bounds: 9.7, 0.89, 0.002, 2.43, 1.002, 540, 4.05 are all upper bounds and used as upper bounds. (6.2): left factor needs upper bounds of delta, beta. Gamma_i lower bound uses upper bound of m sigma_max. OK. Monotonic in y proved by power series with nonnegative coefficients.
- Printed numbers: outward. Ratios 0.0004 and 0.002 are tested in the PASS condition. Constants tested against the printed decimals.
- PASS wording: RIGOROUS only for claim 2 and the symbolic part of 4, others say TEST.
- Ends of range: A = 1 (small y largest, done), A large (powers cancel), N = 1, 2, far atoms, close atoms, eta to 1e6, eta 1e-4, sigma ratio 15. OK.
- Model: G = (PAP)^+ with neutrality, erf matrix as in the statement. OK.
- Claim type: full solution, all theta, all N.
- Closest earlier: Niethammer-Velazquez Thm 3.2, Hofer-Velazquez Lemma 4.13, in README and summary.json.
- Zero residuals on the torus: checked by perturbation (probe_torus.py), genuine.
EOF
sed -n 60,75p out/proof.md | cut -c1-200
````

### TOOL RESULT  2026-12-27T23:00:06

````
exit 0
6
CLAIM 1: PASS  TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all families and random instances, ratios at most 0.0004 (families) and 0.002 (random). (PAP)G = P and G1 = 0 hold.
16
d. The periodic identities held to rounding error, which looked too good. Perturbing the charges, the potential and the solver tolerance made the residuals rise to 3e-3, 3e-4 and 2e-8, so the test does respond to errors. One such perturbation is now a permanent negative control.
- 2026-12-27 22:56 UTC. Repeated the public issue search, the citation search and four web searches (exact claim, general theorem, theses, personal pages and Zenodo). No proof or refutation was found.
- 2026-12-27 22:59 UTC. Checked the written proof line by line. Reworded Corollary 2, which had claimed more than was shown about the form of the constant. Added 1500 random instances with extreme parameters. All pass.
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Sun Dec 27 23:00:05 UTC 2026
0 issue(s) name PC-9010979
````

### TOOL RESULT  2026-12-27T23:00:06

````
$$0\le s\le9V_*v .\qquad(3.1)$$
Since $\nabla v=O(|x|^{-5})$, $\int\Delta v=0$, and
$$W:=\int s=V_*\int v=V_*\,\pi^2\mu^{-3}.\qquad(3.2)$$

**Lemma 4.** There is $\Gamma\in H\cap C^\infty$ with
$$\int\nabla\Gamma\cdot\nabla h+\kappa\int V\Gamma h=\kappa\int sh\qquad\text{for all }h\in H .\qquad(3.3)$$
It has these properties.
(a) $\int V\Gamma=\int s$, that is, $4\pi\sum_i\bar\Gamma_i/\eta_i=W$.
(b) $\Gamma\ge v>0$.
(c) $\Delta\Gamma=U\Gamma$ with $-9m^2\le U\le m^2$.
(d) $|\nabla\Gamma|\le L\Gamma$, hence $\Gamma(x)\le\Gamma(y)e^{L|x-y|}$ for all $x,y$.
(e) $\Gamma$ is bounded.

*Proof.* The functional $h\mapsto\kappa\int sh$ is bounded on $H$ by (2.2), because $0\le s\le K(1+|x|)^{-4}$ and $(\int s|h|)^2\le\int s\int sh^2$. The Riesz theorem in the equivalent norm of Section

(a) Take $h=1\in H$ in (3.3), and use the definition of $V$.
````

## ASSISTANT  2026-12-27T23:00:09

Done.

## USER  2026-12-27T23:08:51

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T23:08:54

````
command:
cd /WORK/PC-9010979; date -u; ls -la . out | head -50; wc notes_review.md; head -c 16000 notes_review.md
````

### TOOL RESULT  2026-12-27T23:08:54

````
Sun Dec 27 23:08:54 UTC 2026
.:
total 168
drwxrwxr-x   6 user user  4096 Dec 27 23:08 .
drwxrwxr-x 954 user user 36864 Dec 27 23:06 ..
-rw-rw-r--   1 user user  6394 Dec 27 20:46 notes_statement.md
-rw-rw-r--   1 user user  2833 Dec 27 22:43 code_search.md
drwxrwxr-x   3 user user  4096 Dec 27 22:45 dl
drwxrwxr-x   2 user user  4096 Dec 27 20:40 input
-rw-rw-r--   1 user user  4102 Dec 27 23:00 mk.py
-rw-rw-r--   1 user user  2151 Dec 27 23:00 notes.md
drwxrwxr-x   2 user user  4096 Dec 27 23:00 out
-rw-rw-r--   1 user user  2307 Dec 27 22:57 patch.py
-rw-rw-r--   1 user user  1400 Dec 27 22:59 patch2.py
-rw-rw-r--   1 user user   797 Dec 27 23:00 patch3.py
-rw-rw-r--   1 user user  3942 Dec 27 20:46 notes_plan.md
-rw-rw-r--   1 user user  7359 Dec 27 22:50 notes_literature.md
-rw-rw-r--   1 user user  2883 Dec 27 20:44 probe_norms.py
-rw-rw-r--   1 user user  1299 Dec 27 22:55 probe_torus.py
-rw-rw-r--   1 user user  2932 Dec 27 20:44 probe_weight.py
-rw-rw-r--   1 user user  8759 Dec 27 23:08 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 27 22:55 runs

out:
total 84
drwxrwxr-x 2 user user  4096 Dec 27 23:00 .
drwxrwxr-x 6 user user  4096 Dec 27 23:08 ..
-rw-rw-r-- 1 user user  4382 Dec 27 23:00 README.md
-rw-rw-r-- 1 user user  4576 Dec 27 23:00 check_output.txt
-rw-rw-r-- 1 user user  2064 Dec 27 23:00 log.md
-rw-rw-r-- 1 user user 19634 Dec 27 23:00 proof.md
-rw-rw-r-- 1 user user  4121 Dec 27 23:00 summary.json
-rw-rw-r-- 1 user user  3314 Dec 27 23:00 sources.md
-rw-rw-r-- 1 user user 21896 Dec 27 23:00 verify.py
  63 1474 8759 notes_review.md
[setup line removed]
Closest earlier result: Höfer and Velázquez, arXiv:1603.06750, Lemma 4.13 with Remark 4.14 (screening by an energy argument without the maximum principle, periodic lattice of grounded balls, capacity density mu > 0), and Niethammer and Velázquez, ARMA 2006, Theorem 3.2 (maximum principle, density bounded below). For the QEq matrix itself only sqrt(N)/eta_min from the problem statement.
[setup line removed]

Review run 2026-12-27, 23:00 to 23:10 UTC.

## Does it settle the whole question?

Question (input/proposal_issue.md, lines 72 to 76. The `statement` field of problem.json is cut off mid-sentence, so I used the proposal text).

- "For every tuple theta with r_min > 0, 0 < sigma_min <= sigma_max < inf, 0 < eta_min <= eta_max < inf": settled. The Theorem has exactly these hypotheses and does not even use eta_max. No smallness of sigma_max/r_min, no largeness of eta_min.
- "does there exist C(theta) < inf independent of N and the configuration": settled. C(theta) = 1/eta_min + 540 sqrt(sigma_max/eta_min) A0^(5/4), A0 = max(1, 4.05 sigma_max^5/(eta_min sigma_min^3 rho^3)), rho = min(r_min/2, sigma_min).
- "for every N >= 2 and every configuration in C_N(theta)": settled. No periodicity, density, connectedness or equal-parameter condition. Not "for large N".
- "G = (PAP)^+ with max_i sum_j |G_ij| <= C": settled. The proof bounds q = Gf directly, with the Lagrange multiplier inside the potential psi. The neutrality correction is not treated separately, it is built in. Same norm, same matrix, same J_ij (erf form and diagonal 1/(sigma sqrt(pi))).
- Answer Yes or No: Yes. Nothing narrowed. "full solution" is the r
[... 7027 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:09:08

````
command:
cd /WORK/PC-9010979; T=/TOOLS
python3 -I $T/read_paper.py 1603.06750 --lines 2070-2090 | cut -c1-400; echo ----; python3 -I $T/read_paper.py 1603.06750 --lines 2138-2152 | cut -c1-400; echo ----; python3 -I $T/read_paper.py 1603.06750 --lines 3034-3048 | cut -c1-400
echo; grep -niE "saturat|exponential" out/*.md out/summary.json out/verify.py | cut -c1-200
cat out/log.md | cut -c1-60; stat -c '%y %n' out/* *.py runs/v.err runs/norms.log runs/weight.log | cut -c1-19,36- 
python3 -I $T/list_issues.py PC-9010979 | head -3; python3 -I $T/list_issues.py PC-9010979 --comments 10979 | tail -3 | cut -c1-200
````

### TOOL RESULT  2026-12-27T23:09:10

````
2070: is very little affected by particles far away from this region.
 2071: 
 2072: ###### Lemma 4.13 .
 2073: 
 2074: For all $\mu>0$, there exists a nonincreasing function
 2075: $e_{\mu}\colon\mathbb{R}_{+}\to\mathbb{R}_{+}$ with $\lim_{s\to\infty}e_{\mu}(s)=0$ that has the following property.
 2076: For all $0\leq\rho\leq R$, all $w\in\dot{H}_{0}^{1}(\mathbb{R}^{3}\backslash K_{r})^{\perp}$ with $w=0$ in
 2077: $K_{r}\cap B_{R}(0)$ satisfy
 2078: 
 2079: $\|\nabla w\|_{L^{2}(B_{\rho}(0))}\leq e_{\mu}(R-\rho)\|\nabla w\|_{L^{2}(\mathbb{R}^{3})},$
 2080: 
 2081: if $r$ is sufficiently small.
 2082: 
 2083: The proof uses the classical Widman’s hole filling technique (see e.g. [ Gia83 ] ).
 2084: Fix a particle configuration with capacity $\mu$ and $d<1/(2\sqrt{3})$, and fix $R$, $\rho$, and $w$ according to the assumptions.
 2085: For $1\leq s\leq R-1$, we define $\eta_{s}\in C_{c}^{\infty}(B_{1+s}(0))$ such that $\eta_{s}=1$ in $B_{s}(0)$, $|\eta_{s}|\leq 1$,
 2086: and $|\nabla\eta_{s}|\leq C$.
 2087: We use $\eta^{2}w$ as a test function in the weak form of the equation $w$ satisfies, namely,
 2088: 
 2089: $\displaystyle-\Delta w$
 2090: $\displaystyle=0\quad\text{in}\penalty\ \mathbb{R}^{3}\backslash K_{r}$
----
 2138: 
 2139: As the Poincaré inequality for the whole space $\mathbb{R}^{3}$, Corollary 4.2 , the basically follows from
 2140: the estimate
 2141: 
 2142: $\|u\|_{L^{2}(B_{R}(z))}^{2}\leq\frac{R^{3}}{\rho}\|\nabla u\|^{2}_{L^{2}(B_{R}(z))}$
 2143: 
 2144: if $u=0$ in $B_{\rho}(z)$, which is the statement of Lemma 4.1 .
 2145: However, there are certain technical issues due tothe nonconvexity of the annulus.
 2146: 
 2147: Let us denote the annulus $B_{s+1}(0)\backslash B_{s}(0)$ by $A_{s}$.
 2148: First observe that Lemma 4.1 remains true if we replace $B_{R}(z)$ by any $\Omega\subset B_{R}(z)$ that
 2149: is star-shaped with respect to $z$. The reason is that we only integrated over line segments with endpoint $z$.
 2150: Therefore, the assertion follows, once we have shown that there exists a covering
 2151: 
 2152: $A_{s}\subset\cup_{x\in\Gamma_{r}}B_{R_{x}}(x),$
----
 3034: 
 3035: Using this method, we have proven classical homogenization results in unbounded domains for regular
 3036: particle configurations and sources $f\in H^{-1}(\mathbb{R}^{3})$. For the Poisson equation it
 3037: was proven in [ NV04 ] , [ NV06 ] that this result can be extended
 3038: to sources $f\in L^{\infty}\left(\mathbb{R}^{n}\right)$. The proof in [ NV04 ] , [ NV06 ] relies heavily in the
 3039: derivation of the so-called screening estimate, which states that the
 3040: fundamental solution for the Laplace equation in a perforated domain with
 3041: Dirichlet boundary conditions decays exponentially.
 3042: In [ NV04 ] , [ NV06 ] , this decay was proven by means of the Maximum Principle.
 3043: As we have seen in Lemma 4.13 (cf. also Remark 4.14 ),
 3044: it is possible to derive such exponential screening estimates without using Maximum Principles,
 3045: relying instead on Poincaré estimates for perforated domains (cf. Corollary 4.2
 3046: and Lemma 4.15 ). Therefore, the results can hoped to be extended to more general
 3047: elliptic operators.
 3048: 

out/README.md:40:- B. Niethammer and J. J. L. Velázquez, Screening in Interacting Particle Systems (doi 10.1007/s00205-005-0401-6), Theorem 3.2. Exponential screening for irregular grounded balls. It
out/README.md:41:- R. Höfer and J. J. L. Velázquez, arXiv:1603.06750, Lemma 4.13 and Remark 4.14. Exponential screening by an energy argument without the maximum principle, for a periodic lattice of
out/proof.md:31:*Proof.* Positivity is clear. Let $B_i=B(r_i,\rho)$. These balls are disjoint up to null sets, because $\rho\le r_{\min}/2$. The mean of $|x-y|^2$ over $y\in B_i$ is $|x-r_i|^2+\frac35
out/sources.md:9:- https://arxiv.org/abs/1603.06750 (Höfer and Velázquez). Read Section 1.4, Corollary 4.2, Lemma 4.13, Remark 4.14 and Section 6. Taken: exponential screening by a
[... 1397 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T23:09:32

````
command:
cd /WORK/PC-9010979/out && cat > ../revise.py <<'EOF'
import json,re
def sub(path, pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
    open(path,'w').write(s)
sub('proof.md',[
("let $y_i=(L\\sigma_i)^2$ and $\\varphi=\\psi-\\bar\\psi_i$. Then\n",
 "let $y_i=(L\\sigma_i)^2$ and $\\varphi=\\psi-\\bar\\psi_i$. With the parameters fixed in Section 0 we have $y_i\\le c^2/\\mathcal A\\le0.09$. In this range $\\tau^2(y_i)\\le0.1441<1$ and $\\sqrt{1-\\tau^2(y_i)}-\\sqrt{y_i}/2\\ge0.77>0$ (Section 7), so $p(y_i)$ and $\\epsilon(y_i)$ are defined. Then\n"),
("There $\\tau^2\\le0.1441$ and $p_*\\le p(0.09)\\le1.2901$.",
 "There $\\tau^2\\le0.1441$, the denominator of $p$ is at least $0.77$, and $p_*\\le p(0.09)\\le1.2901$. So Lemma 5 applies to every atom."),
("## 9. Hypotheses and what is not claimed\n",
 """**Remark (a smaller constant for dilute systems).** The Theorem and its proof hold with $\\mathcal A$ replaced by $\\mathcal A'=\\max(1,\\sigma_{\\max}^2\\sup_xV(x))$ for the given configuration. Lemma 1 is the only place where the formula for $\\mathcal A$ is used, and it serves only to give $V\\le V_*=\\mathcal A/\\sigma_{\\max}^2$. With $\\mathcal A'$ this inequality holds by definition. All later steps use only $V\\le V_*$ and $\\mathcal A\\ge1$. By Lemma 1, $\\mathcal A'\\le\\mathcal A$. This constant depends on the configuration through $\\sup V$, so the uniform statement is the Theorem.

## 9. Hypotheses and what is not claimed
"""),
("* No decay rate of $|G_{ij}|$",
 "* The numerical tests stay far below $C(\\theta)$, so they cannot probe how good the bound is. They are finite-size data and show nothing about the limit of large $N$. The Theorem rests only on the written argument.\n* No decay rate of $|G_{ij}|$"),
])
sub('verify.py',[
("Run:  python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core, a few minutes)",
 "Run:  python3 -I verify.py      (numpy, scipy, sympy, mpmath, one core, under a minute)"),
("# ---------------------------------------------------------------- configurations\n",
'''def C_local(pos, sig, eta):
    """Constant of the Remark in Section 8, with sup V replaced by the largest V at the atoms.
    That value is at most sup V, so testing against it is stricter than the Remark."""
    d2 = ((pos[:, None, :] - pos[None, :, :]) ** 2).sum(-1)
    V = 4 * np.pi * (np.exp(-d2 / (2 * sig ** 2)) / ((2 * np.pi * sig ** 2) ** 1.5 * eta)).sum(1).max()
    a = max(1.0, sig.max() ** 2 * V)
    return 1 / eta.min() + 540 * np.sqrt(sig.max() / eta.min()) * a ** 1.25


# ---------------------------------------------------------------- configurations
'''),
("    worst = worstA = 0.0\n","    worst = worstA = worstL = 0.0\n"),
("        if ng > 2 / e.min():","        worstL = max(worstL, ng / C_local(p, s, e))\n        if ng > 2 / e.min():"),
("        wr = max(wr, supnorm(G) / C)\n","        wr = max(wr, supnorm(G) / C)\n        worstL = max(worstL, supnorm(G) / C_local(p, s, e))\n"),
("    ok &= worst <= 4e-4","    ok &= worstL <= 1\n    print(f\"    constant of the Remark (sup V in place of Lemma 1), stricter test: max ratio {worstL:.1e}\")\n    ok &= worst <= 4e-4"),
("    p = 1 / den\n","    ok &= bool(tau2.b <= q(1441, 10000).a) and bool(den.a >= q(77, 100).b)\n    out[\"denominator of p\"] = den\n    p = 1 / den\n    ok &= bool(p.b <= q(12901, 10000).a)\n"),
('"L <= 9.7 m, delta','"L <= 9.7 m, tau^2 <= 0.1441, denominator of p >= 0.77, p <= 1.2901, delta'),
])
sub('README.md',[
("**Consequence.**","**What carries the result.** The theorem rests on the written analysis in `proof.md`, Sections 1 to 7, and must be judged by reading it. The numerical tests stay far below C(theta). They can expose a gross error, but they cannot probe the bound or the limit of large N.\n\n**Consequence.**"),
("A line `CLAIM n: PASS` says in words whether it is a rigorous check or a floating-point test. The theorem rests on the written proof, not on the tests.",
 "A line `CLAIM n: PASS` says in words whether it is a rigorous check or a floating-point test.\n\n**Remark.** For a given configuration A_0 may be replaced by max(1, sigma_max^2 sup V) with V = 4 pi sum_i g_i/eta_i. This is never larger, and it is smaller for dilute systems. See the end of Section 8 of `proof.md`."),
("Exponential screening by an energy argument without the maximum principle, for a periodic lattice of grounded balls.",
 "Screening by an energy argument without the maximum principle, for a periodic lattice of grounded balls. The lemma states decay to zero with the distance. The authors describe such estimates as exponential in their closing section."),
])
sub('sources.md',[("Taken: exponential screening by an energy argument for a periodic lattice of grounded balls.",
 "Taken: screening by an energy argument for a periodic lattice of grounded balls. Lemma 4.13 states decay to zero, and Section 6 calls such estimates exponential.")])
L=open('log.md').read().split('\n')
old=[l for l in L if '20:46 UTC' in l]; assert len(old)==3
texts=[l.split('UTC. ',1)[1] for l in old]
L=[l for l in L if l.strip() and l not in old]
L=['# Log','','- 2026-12-27 20:46 UTC. '+' '.join(texts)]+L[1:]
s='\n'.join(L)+'\n'
for a,b in [('- 2026-12-27 22:54 UTC. Simplified','- 2026-12-27, between 22:50 and 22:55 UTC. Simplified'),
            ('- 2026-12-27 22:55 UTC. First full run','- 2026-12-27 22:55 UTC (time of the perturbation test). First full run')]:
    assert s.count(a)==1; s=s.replace(a,b)
open('log.md','w').write(s)
EOF
python3 -I ../revise.py && python3 -I verify.py > check_output.txt 2> ../runs/v.err; echo exit $?; cat ../runs/v.err; grep -E "CLAIM|random inst|Remark|ALL|control:|controls|denom|tau|  p " check_output.txt | cut -c1-230; date -u
````

### TOOL RESULT  2026-12-27T23:09:32

````
Traceback (most recent call last):
  File "/WORK/PC-9010979/out/../revise.py", line 20, in <module>
    sub('verify.py',[
  File "/WORK/PC-9010979/out/../revise.py", line 5, in sub
    assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
           ^^^^^^^^^^^^^
AssertionError: ('verify.py', 2, '    p = 1 / den\n')
exit 1
time 4 s
    1500 random instances with extreme parameters: max ||G||/C(theta) = 1.5e-03
CLAIM 1: PASS  TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all families and random instances, ratios at most 0.0004 (families) and 0.002 (random). (PAP)G = P and G1 = 0 hold.
CLAIM 6: PASS  TEST of the corollaries: ||A^-1|| <= C(theta) in all families, G with M far atoms tends to A^-1 (errors 6.4e-03, 1.9e-03, 4.8e-04). The pair formula holds and eta*||G|| reaches 1.000000.
    tau^2                  in [0.144068440976, 0.144068440976]
    p                      in [1.29004677241, 1.29004677241]
    negative controls: c = 1/2 fails, c = 1/5 fails
CLAIM 2: PASS  RIGOROUS (interval arithmetic): all scalar inequalities of Section 7, L <= 9.7 m, delta <= 0.89, small <= 0.002, ratio <= 2.43, final factor <= 540, 3exp(0.3) <= 4.05.
CLAIM 3: PASS  TEST of Lemma 1: V <= 4.05 (smax/smin)^3/(eta_min rho^3) on 60 lattices, max ratio 0.548.
CLAIM 4: PASS  symbolic identities for v and s (exact). TEST of the weight lemma on 9 radial cases in R^3: |int V Gamma/int s - 1| <= 1e-11, Gamma >= v, |grad Gamma|/(m Gamma) <= 1.35 <= 9.7.
CLAIM 5: PASS  TEST of the weighted energy identity, the gradient lemma and the weighted Poincare lemma (periodic analogue in 3D, and Gauss-Hermite quadrature).
ALL CLAIMS PASS
Sun Dec 27 23:09:32 UTC 2026
````

### TOOL CALL Bash  2026-12-27T23:09:39

````
command:
python3 -I - <<'EOF'
p='../revise.py'; s=open(p).read()
i=s.index("sub('proof.md',["); j=s.index("sub('verify.py',[")
s=s[:i]+s[j:]
a='("    p = 1 / den\\n","    ok &='
assert s.count(a)==1
s=s.replace(a,'("    p = 1 / den\\n    out[\\"p\\"] = p\\n","    ok &=')
b='ok &= bool(p.b <= q(12901, 10000).a)\\n"'
assert s.count(b)==1
s=s.replace(b,'ok &= bool(p.b <= q(12901, 10000).a)\\n    out[\\"p\\"] = p\\n"')
open('../revise2.py','w').write(s)
EOF
python3 -I ../revise2.py && python3 -I verify.py > check_output.txt 2> ../runs/v.err; echo exit $?; tail -3 ../runs/v.err; grep -E "CLAIM|random inst|Remark|ALL|control:|controls|control,|denom|tau|  p " check_output.txt | cut -c1-230; grep -c "Remark (a smaller" proof.md; cat log.md | cut -c1-90; date -u
````

### TOOL RESULT  2026-12-27T23:09:44

````
exit 0
time 5 s
    1500 random instances with extreme parameters: max ||G||/C(theta) = 1.5e-03
    constant of the Remark (sup V in place of Lemma 1), stricter test: max ratio 2.5e-03
CLAIM 1: PASS  TEST of the theorem (proof in proof.md): ||G|| <= C(theta) in all families and random instances, ratios at most 0.0004 (families) and 0.002 (random). (PAP)G = P and G1 = 0 hold.
    negative control, bound 2/eta_min instead of C(theta): violated, as it must be
CLAIM 6: PASS  TEST of the corollaries: ||A^-1|| <= C(theta) in all families, G with M far atoms tends to A^-1 (errors 6.4e-03, 1.9e-03, 4.8e-04). The pair formula holds and eta*||G|| reaches 1.000000.
    tau^2                  in [0.144068440976, 0.144068440976]
    denominator of p       in [0.77516569274, 0.77516569274]
    p                      in [1.29004677241, 1.29004677241]
    negative controls: c = 1/2 fails, c = 1/5 fails
CLAIM 2: PASS  RIGOROUS (interval arithmetic): all scalar inequalities of Section 7, L <= 9.7 m, tau^2 <= 0.1441, denominator of p >= 0.77, p <= 1.2901, delta <= 0.89, small <= 0.002, ratio <= 2.43, final factor <= 540, 3exp(0.3) 
CLAIM 3: PASS  TEST of Lemma 1: V <= 4.05 (smax/smin)^3/(eta_min rho^3) on 60 lattices, max ratio 0.548.
    negative control, decaying weight instead of zero flux: int V Gamma = int s fails, as it must
CLAIM 4: PASS  symbolic identities for v and s (exact). TEST of the weight lemma on 9 radial cases in R^3: |int V Gamma/int s - 1| <= 1e-11, Gamma >= v, |grad Gamma|/(m Gamma) <= 1.35 <= 9.7.
    negative control, identity with 1.01 V (kappa = 0.1): fails, as it must
CLAIM 5: PASS  TEST of the weighted energy identity, the gradient lemma and the weighted Poincare lemma (periodic analogue in 3D, and Gauss-Hermite quadrature).
ALL CLAIMS PASS
1
# Log

- 2026-12-27 20:46 UTC. Read the statement and the source equations. Four public searches 
- 2026-12-27 22:50 UTC. Prior-work search finished. No public proof or refutation of the u
- 2026-12-27 22:50 UTC. Started the full proof. Public issue search: no submission on this
- 2026-12-27, between 22:50 and 22:55 UTC. Simplified the route. The weight is now found d
- 2026-12-27 22:55 UTC (time of the perturbation test). First full run of the checker pass
- 2026-12-27 22:56 UTC. Repeated the public issue search, the citation search and four web
- 2026-12-27 22:59 UTC. Checked the written proof line by line. Reworded Corollary 2, whic
Sun Dec 27 23:09:44 UTC 2026
````

### TOOL CALL Bash  2026-12-27T23:09:55

````
command:
python3 -I - <<'EOF'
import json
d=json.load(open('summary.json'))
d["checker_note"]="The theorem rests on the written proof, which has to be read. The program verifies the scalar constants in interval arithmetic and the algebraic identities symbolically, and it tests the theorem and each lemma numerically with negative controls."
n=d["notes"]
i=[k for k,x in enumerate(n) if x.startswith("Closest earlier")][0]
n[i]="Closest earlier results: Niethammer and Velázquez, Theorem 3.2 (grounded balls, density bounded below, maximum principle) and Höfer and Velázquez, arXiv:1603.06750, Lemma 4.13 (periodic lattice of grounded balls, energy argument, decay to zero with the distance)."
i=[k for k,x in enumerate(n) if x.startswith("The numerical tests")][0]
n[i]="The numerical tests are floating-point tests at finite size. They stay below 0.002 C(theta), so they cannot probe the bound, and they show nothing about the limit of large N."
n.append("Remark: for a given configuration A_0 may be replaced by max(1, sigma_max^2 sup V) with V = 4 pi sum_i g_i/eta_i, which is never larger.")
n.append("The question was a pending proposal (issue 10979) without a permanent problem number when this was written.")
json.dump(d,open('summary.json','w'),indent=1,ensure_ascii=False)
open('log.md','a').write("""- 2026-12-27 23:09 UTC. Revision after an independent report, which found no fatal problem. Lemma 5 now states the range of its parameter and why its constants are defined there, and the checker verifies the two numbers used. Added the remark that the density constant may be replaced by the supremum of V, with a stricter numerical test. Made it plainer that the tests cannot probe the bound or the limit of large N. Corrected the description of the Höfer and Velázquez lemma after reading it again.
- 2026-12-27 23:09 UTC. Corrected this log. Three entries with the same time were merged. One entry had carried the time 22:54, which was not read from a clock, and now gives the interval that is known. Repeated the public issue search: still no submission. The checker passes all six claims.
""")
EOF
python3 -I -c "
import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']),len(d['notes']))"
grep -n ';' README.md log.md sources.md summary.json check_output.txt proof.md | cut -c1-90
grep -niE "notes_plan\.md|brief\.|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|notes\.md" * | cut -c1-120
sed -n 8,18p README.md | cut -c1-250; grep -n "Remark (a sm" -A1 proof.md | cut -c1-200; ls
echo "- Revision 23:09 UTC: all minor points of the report fixed, checker passes. Log time 22:54 had been a guess, corrected." >> ../notes.md
````

### TOOL RESULT  2026-12-27T23:09:55

````
[setup value] full solution 104 8
proof.md:98:$$\tau^2(y)=2e(y)-4e(y/4)+2,\qquad p(y)=\frac1{\sqrt{1-\tau^2(y)}-\sqrt y/2},\
proof.md:144:* $\sqrt{(2e(y)-2)/y}$ is nondecreasing, so $\sqrt{2e(y_i)-2}\le\frac{\sqrt{y
    max_i sum_j |G_ij|  <=  C(theta) = 1/eta_min + 540 sqrt(sigma_max/eta_min) A_0^(5/4)

for every N >= 2 and every admissible configuration. The constant does not use eta_max. Voids, surfaces, clusters, isolated atoms and mixed parameters are all covered. The full proof is in `proof.md`.

**What carries the result.** The theorem rests on the written analysis in `proof.md`, Sections 1 to 7, and must be judged by reading it. The numerical tests stay far below C(theta). They can expose a gross error, but they cannot probe the bound or th

**Consequence.** A uniform error eps in the electronegativities changes every charge by at most C(theta) eps, whatever the system size is.

## Method in four lines

1. The potential psi (with the Lagrange multiplier added) solves a Schrödinger equation with a nonlocal positive potential. The maximum principle fails for it.
162:**Remark (a smaller constant for dilute systems).** The Theorem and its proof hold with $\mathcal A$ replaced by $\mathcal A'=\max(1,\sigma_{\max}^2\sup_xV(x))$ for the given configuration. Lemma 
163-
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-27T23:10:02

The reviewer found no fatal problems, and I've fixed every minor one that can be fixed in `out/`. The checker was rerun and all six claims pass. The result is unchanged: **Yes**, with the same C(θ).

- **Lemma 5:** it now states the parameter range (y ≤ 0.09) in which its constants are defined. The checker verifies the numbers this uses in interval arithmetic.
- **Role of the tests:** the README, `proof.md` and `summary.json` now say plainly that the theorem rests on the written proof. The tests cannot probe the bound or show anything about large N. There was no wording suggesting saturation.
- **Höfer–Velázquez citation:** I reread the lemma. It states decay to zero, and the authors call such estimates exponential only later in the paper. The README and `sources.md` now say this.
- **Smaller constant for dilute systems:** I added the reviewer's optional remark with a short proof and a numerical test, which passes.
- **`log.md`:** the three entries with the same time are merged. I also corrected a mistake of my own: the 22:54 time was a guess, so that entry now gives the known interval, and the log says so.

**Left for the release stage:** the problem is still a pending proposal without a permanent number. I noted this in `summary.json`. A repeat of the public issue search found no competing submission.

Done.
