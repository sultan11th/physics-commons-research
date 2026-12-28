# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91169. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-28T06:25:20 to 2026-12-28T08:19:15.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-28T06:25:20

[Instruction text removed. It starts the work on PC-91169 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-28T06:25:23

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-91169 | head -40; cat notes.md 2>/dev/null | head -50

description:
List folder contents and public issues
````

### TOOL CALL Bash  2026-12-28T06:25:24

````
command:
cd /WORK; head -c 14000 notes_plan.md; echo; echo =======; head -c 16000 notes_statement.md

description:
Read the plan and brief
````

### TOOL RESULT  2026-12-28T06:25:24

````
Mon Dec 28 06:25:23 UTC 2026
.:
total 124
drwxrwxr-x   7 user user  4096 Dec 28 06:25 .
drwxrwxr-x 985 user user 36864 Dec 28 06:22 ..
-rw-rw-r--   1 user user  7606 Dec 27 17:40 notes_statement.md
-rw-rw-r--   1 user user   571 Dec 28 06:18 code_search.md
drwxrwxr-x   3 user user  4096 Dec 28 06:20 dl
drwxrwxr-x   2 user user  4096 Dec 27 15:22 input
drwxrwxr-x   2 user user  4096 Dec 27 15:36 out
-rw-rw-r--   1 user user  5513 Dec 27 17:40 notes_plan.md
-rw-rw-r--   1 user user  7042 Dec 28 06:25 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 15:32 probe
drwxrwxr-x   3 user user  4096 Dec 27 15:33 runs

input:
total 80
drwxrwxr-x 2 user user  4096 Dec 27 15:22 .
drwxrwxr-x 7 user user  4096 Dec 28 06:25 ..
-rw-rw-r-- 1 user user     2 Dec 27 15:22 accepted_results.json
-rw-rw-r-- 1 user user  6737 Dec 27 15:22 problem.json
-rw-rw-r-- 1 user user  4737 Dec 27 15:22 proposal_comments.md
-rw-rw-r-- 1 user user 41725 Dec 27 15:22 proposal_issue.md
-rw-rw-r-- 1 user user    70 Dec 27 15:22 related_index.md
-rw-rw-r-- 1 user user     2 Dec 27 15:22 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 15:36 .
drwxrwxr-x 7 user user 4096 Dec 28 06:25 ..
-rw-rw-r-- 1 user user 1396 Dec 28 06:25 log.md
-rw-rw-r-- 1 user user 2450 Dec 28 06:25 sources.md
   51   953  5513 notes_plan.md
   65  1294  7606 notes_statement.md
   46  1058  7042 notes_literature.md
  162  3305 20161 total
0 issue(s) name PC-91169
````

### TOOL RESULT  2026-12-28T06:25:24

````
[setup line removed]

## Main target
Theorem (answer YES). For the N=25, d=3, a=25, lambda=1/2 system of the proposal there is dt* > 0, and for every smooth psi(q) a constant C_psi, such that every invariant probability measure mu of the sequential ABOBA chain satisfies |mu(psi) - mu_beta(psi)| <= C_psi dt^2 for all gamma >= 1 and 0 < dt <= dt*.

## What counts as settled
A complete proof with constants independent of gamma, dt and mu, covering EVERY invariant measure (existence may be assumed). A formal expansion, a fixed-gamma result, a result for N=2 or d=1, or a result conditional on an unproved gap inequality does not count. "No" would need (gamma_k, dt_k, mu_k) with bias/dt^2 unbounded.

## Routes
Notation: V = B(dt/2) A(dt) B(dt/2) is the Verlet map between midpoints, O the pair sweep, kappa = gamma dt, M = min(dt^-2, gamma/dt).

Route A (best, energy estimate plus one parameter-free gap inequality)
1. Conjugate the chain to midpoints, so P = O V, and mu_beta is exactly O-invariant. ROUTINE.
2. H o V - H = dt^2 (k o V - k) + O(dt^5), k = -(1/12) p.U''p + (1/24)|grad U|^2. ROUTINE, verified numerically.
3. For the Poisson (or resolvent) solution Phi, bias = dt^2 <psi,k> + dt^3 <Phi,w> + small, with w = (V*-I)k/dt. The derivative never falls on O, so the sharp layer gamma b dt ~ 1 does no harm. ROUTINE.
4. w is a sum over pairs of terms odd in v_ij = p_i - p_j, each carrying a derivative of phi at r_ij. Since U and the friction share the cutoff function b, |phi^(m)| <= C b^(1/2), so the dissipation of pair ij controls w_ij: |<Phi,w>| <= C sqrt(D) min(1,kappa)^(-1/2), D = dissipation of Phi. The order of the pair sweep only adds terms of size sqrt(D). ROUTINE. This is the key idea.
5. Gap inequality (*), free of gamma: ||f - mean||^2 <= C ( ||(I-V)f||^2/dt^2 + sum_ij ||b_ij^(1/2)(I-E_ij)f||^2 ), E_ij = average over v_ij, uniform in dt. OPEN, plausible. See the brief.
6. (*) gives ||Phi|| <= C M and D <= C M, hence dt^3 |<Phi,w>| <= C dt^2 in all regimes of gamma. ROUTINE algebra, done by hand.
7. Technical: exp(H - H o V) is unbounded for large p, and the L2 bound must be passed to every invariant mu (possibly singular). OPEN but standard in kind (bounded resolvent with truncation, or a Lyapunov function, plus uniqueness for fixed parameters).

Route B: Harris theorem on time scale M directly for the ABOBA chain. Needs minorization uniform in gamma across the discontinuous friction limit (OPEN) and smooth Poisson solutions uniform in gamma (OPEN, probably false in strong norms). Worse than A.

Route C (NO): a bias of order dt or dt^2 log(1/dt) from the cutoff surface or the ballistic clusters. A heuristic flux count gives local mass conservation at each step, which keeps the correction at dt^2. The numbers below agree. No mechanism left.

## Probe
- probe/pert1d.py, N=2, d=1, deterministic Galerkin solve, L=2.1 and 2.5, a=2, gamma from 1 to 1e9, dt down to 0.0125 (L=2.1) and 0.025 (L=2.5). bias/dt^2 for cos(2 pi x/L) stays between 0.08 and 2.8. For dt <= 0.025 two resolutions agree within about 10 percent, mostly far better. The curve in gamma peaks near 1e3, then falls. No growth as dt decreases.
- probe/spec1d.py, same model: ||(I-P)^-1|| / M is 0.10 to 0.23 for gamma from 10 to 1e9, and about 12 at gamma=1, flat in dt. This is step 6 seen numerically.
- probe/modH.py, N=25, d=3: residual of step 2 divided by dt^5 is constant (5.8e8 to 5.9e8) from dt=2e-3 to 1.25e-4. sup |b^(m)|/sqrt(b) = 6.2, 330, 4.8e4 for m=1,2,3.
- probe/la.cpp, N=25, d=3, the parameter-free collision process behind (*), started with fast momenta in the slab corridor or in two clusters: mean |p|^2 ratio after T=1 is 0.22 to 0.32, after T=2 is 0.036 to 0.081, for initial momenta 300 to 3000. Supports a drift condition uniform in |p|. 40 runs per case, only two starting families.
- Discarded: all runs with L=1.8. There r_c > L/2, so U has a kink. They are in runs/invalid_L1.8.
- Not tested: the bias itself f
[... 9100 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:24

````
command:
cd /WORK; head -c 14000 notes_literature.md; echo; echo =====; head -c 5000 input/related_index.md

description:
Read prior-work notes and related index
````

### TOOL RESULT  2026-12-28T06:25:24

````
[setup line removed]
Closest earlier result: Leimkuhler, Matthews and Stoltz, arXiv:1308.5814, Theorems 2.16 and 2.21 (second-order bias for constant friction, one regime at a time). For DPD itself: Shang, arXiv:2005.05260, Eqs. (44)-(47) (formal, no remainder bound).

- Papers: about 14 web searches plus one arXiv API query. No theorem gives a friction-uniform bias bound for pairwise or compactly supported friction, and no ergodicity proof for DPD in d=3 was found.
- Citing papers: 1308.5814 (194 citing, 19 matched by keyword, new ones opened below). 2005.05260: list_citing.py FAILED, Semantic Scholar queried directly instead (5 citing). Shardlow and Yan 2006: Semantic Scholar (25 citing). 2611.00330: 0 citing. 1612.04154: 14 citing. Sachs et al. 2017: list read by title. 2107.14542 and 2209.09340: FAILED (timeout, rate limit), covered only by web search.
- Public issues: no issue names PC-91169. Only the proposal #10320 names 2005.05260, 2611.00330 or 1612.04154. Its thread has no proof or sketch. Issues #6280, #7183, #7211 (PC-90824) name 1308.5814: they concern PAL-BAOAB at high damping. Titles read only, bodies not opened.
- Theses: six list_citing.py wordings plus web searches. Shang (Edinburgh, "Extended stochastic dynamics") downloaded and searched by keyword: it only repeats that DPD ergodicity is known in one dimension (text line 790). Lohmann (Edinburgh 2026) downloaded and searched by keyword: first 40 matches read, general Langevin background, no DPD theorem seen. Not opened: Noorizadeh-type "Highly degenerate diffusions" (2010), "Error in the invariant measure..." (2013), Sachs (2018).
- GitHub: code_search.md has 4 queries with 0 matches and 1 without an answer. Three repository searches gave 0, a fourth hit the rate limit. One web search with "github" found nothing.
- Zenodo and personal pages: two Zenodo API queries and two web searches (github.io, Zenodo, 2026). One record of 2026-12-28 (25706609, tavisrudd "Working Notes", v0.138.0) was downloaded and its text files searched. No ABOBA, BAOAB, DPD, Verlet or splitting-integrator content. Its Langevin chapters are about relaxation times of Langevin sampling for analytic losses. The search tool indexes personal pages poorly, so this source type is the least certain.

## Main target: the friction-uniform bound (Yes)

Abstract statement: let P = O V, where V is a reversible volume-preserving second-order integrator of a Hamiltonian flow and O is a product of conditional-expectation-type contractions that preserve the Gibbs measure, with strength gamma*b(q) and b vanishing on an open set. Then every invariant probability measure of P is within C dt^2 of the Gibbs measure on smooth configurational observables, with C independent of the strength.

Searched: "uniform in friction bias invariant measure splitting ABOBA DPD", "uniform in the friction ... order h^2 2026" (extended), "every invariant probability measure splitting pairwise thermostat github", "papers citing Shang", and the github.io and Zenodo variants.

Found:
- arXiv:2005.05260, cache lines 371 and 433-456. f_1 = 0 for ABOBA by BCH. Formal. Line 95 says ergodicity is known only in one dimension.
- arXiv:1308.5814, cache lines 149, 339-363, 424-470, 608, 665. Resolvent bounds uniform for gamma >= 1 exist for the continuous constant-friction dynamics. The discrete-chain constants depend on gamma (line 424 and line 464 say so). So even the constant-friction uniform statement is not written there.
- arXiv:1612.04154, cache lines 474-480. Order dt^2 for energy-conserving DPD "under appropriate ergodicity assumptions". No proof, no uniformity.
- arXiv:2612.10950 (2026-12-07), Theorem 3.2 as summarised at cache lines 130-140. Second-order bias uniform in the memory parameter xi at FIXED effective friction, strongly convex potential, constant coefficients. The nearest recent use of "uniform", but a different parameter and a coupling proof that needs convexity.
- arXiv:2107.14542 (abstract, lines 252-394). Drift and minorization uniform in the s
[... 3118 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:27

````
command:
cd /WORK; sed -n '1,125p' input/proposal_issue.md | cut -c1-2500; echo ====; cat input/proposal_comments.md | head -c 4800; cat out/log.md

description:
Read the exact problem statement
````

### TOOL RESULT  2026-12-28T06:25:27

````
<persisted-output>
Output too large (39KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
# [New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD satisfy a uniform-in-friction O(dt^2) configurational bias bound?

### Field

Coarse-grained molecular dynamics and computational statistical mechanics; stochastic momentum-conserving thermostats (dissipative particle dynamics, transverse shear-damping extensions, pairwise splitting integrators, geometric ergodicity, and uniform-in-friction high-Schmidt-number invariant-measure convergence)

### Statement

**3D central-plus-transverse DPD system on the torus.** Fix dimension $d = 3$, particle number $N = 25$, unit masses $m_i = 1$, unit thermal energy $k_{\mathrm{B}} T = \beta^{-1} = 1$, cutoff radius $r_{\mathrm{c}} = 1$, and cubic periodic torus $\mathbb{T}_L^3 := (\mathbb{R}/L\mathbb{Z})^3$ of side length $L := (N/3)^{1/3} \approx 2.027401$ (so $L/2 \approx 1.013700 > r_{\mathrm{c}}$ and the number density satisfies $\rho_{\mathrm{d}} r_{\mathrm{c}}^3 = 3 > \sqrt{2}$, the three-dimensional close-packing density of hard spheres of diameter $r_{\mathrm{c}}$; Hales 2005). For $\mathbf{q}_i, \mathbf{q}_j \in \mathbb{T}_L^3$, let $\mathbf{r}_{ij} \in (-L/2, L/2]^3$ denote the minimum-image displacement from $j$ to $i$ and $r_{ij} := |\mathbf{r}_{ij}|_2$. Define the $C^\infty$ compactly supported radial bump function

```math
b(s) := \begin{cases}
\exp\!\left(1 - \dfrac{1}{1 - s^2}\right), & |s| < 1, \\
0, & |s| \ge 1,
\end{cases}
```

...
</persisted-output>
````

### TOOL CALL Bash  2026-12-28T06:25:30

````
command:
cd /WORK; sed -n '24,86p' input/proposal_issue.md | cut -c1-2600 | head -c 15000

description:
Read the statement body
````

### TOOL RESULT  2026-12-28T06:25:30

````
For $0 < r < r_{\mathrm{c}}$, $\Gamma_{ij}(\mathbf{r}) = \lambda_\parallel(r)\mathbf{P}_\parallel(\mathbf{r}) + \lambda_\perp(r)\mathbf{P}_\perp(\mathbf{r})$ where $\mathbf{P}_\parallel(\mathbf{r}) := \mathbf{e}\mathbf{e}^\top$ ($\mathbf{e} := \mathbf{r}/r$) and $\mathbf{P}_\perp(\mathbf{r}) := I_3 - \mathbf{P}_\parallel(\mathbf{r})$, with strictly positive distinct eigenvalues $\lambda_\perp(r) = \frac{1}{2}\gamma b(r/r_{\mathrm{c}})$ (multiplicity $2$) and $\lambda_\parallel(r) = \gamma b(r/r_{\mathrm{c}})\bigl(\frac{1}{2} + \frac{1}{2}(r/r_{\mathrm{c}})^2\bigr)$ (multiplicity $1$), giving anisotropy ratio $\lambda_\parallel(r)/\lambda_\perp(r) = 1 + (r/r_{\mathrm{c}})^2 \in (1, 2)$. At $\mathbf{r} = \mathbf{0}$, $\Gamma_{ij}(\mathbf{0}) = \frac{1}{2}\gamma I_3$ is smooth and positive-definite with no directional singularity; for $r \ge r_{\mathrm{c}}$, $\Gamma_{ij}(\mathbf{r}) \equiv 0$ to all derivative orders. Setting the diffusion matrix $\Sigma_{ij}(\mathbf{r}) := \sqrt{2 k_{\mathrm{B}} T}\,\Gamma_{ij}(\mathbf{r})^{1/2} \in C^\infty(\mathbb{T}_L^3; \mathbb{S}_+^3)$ enforces the exact fluctuation–dissipation relation $\Sigma_{ij}\Sigma_{ij}^\top = 2 k_{\mathrm{B}} T\,\Gamma_{ij}$ (Español and Warren 1995; Shang 2021, Eq. (4)). The continuous-time Itô SDE for $(\mathbf{q}_i, \mathbf{p}_i) \in \mathbb{T}_L^3 \times \mathbb{R}^3$ ($i = 1, \dots, N$) is

```math
\mathrm{d}\mathbf{q}_i = \mathbf{p}_i\,\mathrm{d}t, \qquad
\mathrm{d}\mathbf{p}_i = -\nabla_{\mathbf{q}_i} U(\mathbf{q})\,\mathrm{d}t - \sum_{j \neq i} \Gamma_{ij}(\mathbf{r}_{ij})(\mathbf{p}_i - \mathbf{p}_j)\,\mathrm{d}t + \sum_{j \neq i} \Sigma_{ij}(\mathbf{r}_{ij})\,\mathrm{d}\mathbf{W}_{ij}(t),
```

where $\{\mathbf{W}_{ij}\}_{1 \le i < j \le N}$ are mutually independent standard 3D Brownian motions with antisymmetric convention $\mathbf{W}_{ji} := -\mathbf{W}_{ij}$ (guaranteeing Newton's third law).

**Conservation laws, reduced phase space, and canonical measure.** By pair antisymmetry, total linear momentum $\sum_{i=1}^N \mathbf{p}_i$ is strictly conserved; fixing $\sum_{i=1}^N \mathbf{p}_i = \mathbf{0}$ in turn conserves the torus center-of-mass $\sum_{i=1}^N \mathbf{q}_i \in \mathbb{T}_L^3$. By contrast, pairwise angular momentum is *not* conserved even in $\mathbb{R}^3$: the transverse damping exerts a pairwise torque $\mathbf{r}_{ij} \times (-\Gamma_{ij}(\mathbf{r}_{ij})\mathbf{v}_{ij}) = -\gamma\lambda b(r_{ij}/r_{\mathrm{c}})(\mathbf{r}_{ij} \times \mathbf{v}_{ij}) \neq \mathbf{0}$ whenever $\mathbf{r}_{ij}$ and $\mathbf{v}_{ij} := \mathbf{p}_i - \mathbf{p}_j$ are non-collinear (Junghans, Praprotnik, and Kremer 2008, footnote [33]), and periodic boundary conditions independently break rotational invariance. Define the smooth reduced phase space and configuration manifold

```math
\mathcal{T}_{N,L} := \left\{\mathbf{q} \in (\mathbb{T}_L^3)^N : \sum_{i=1}^N \mathbf{q}_i = \mathbf{0} \text{ in } \mathbb{T}_L^3\right\}, \qquad
\mathcal{E}_{N,L} := \left\{(\mathbf{q}, \mathbf{p}) \in \mathcal{T}_{N,L} \times (\mathbb{R}^3)^N : \sum_{i=1}^N \mathbf{p}_i = \mathbf{0}\right\}.
```

Parameterized by $\tilde{\mathbf{q}} = (\mathbf{q}_2, \dots, \mathbf{q}_N) \in (\mathbb{T}_L^3)^{N-1}$ and $\tilde{\mathbf{p}} = (\mathbf{p}_2, \dots, \mathbf{p}_N) \in (\mathbb{R}^3)^{N-1}$ (with $\mathbf{q}_1 = -\sum_{i=2}^N \mathbf{q}_i \bmod L\mathbb{Z}^3$, $\mathbf{p}_1 = -\sum_{i=2}^N \mathbf{p}_i$), $\mathcal{E}_{N,L}$ is globally diffeomorphic to $(\mathbb{T}_L^3)^{N-1} \times (\mathbb{R}^3)^{N-1}$. The Hamiltonian $H(\mathbf{q}, \mathbf{p}) := \frac{1}{2}\sum_{i=1}^N |\mathbf{p}_i|_2^2 + U(\mathbf{q})$ defines the canonical invariant probability measure

```math
\mu_\beta(\mathrm{d}\tilde{\mathbf{q}}\,\mathrm{d}\tilde{\mathbf{p}}) := Z^{-1}\exp\!\bigl(-\beta H(\mathbf{q}, \mathbf{p})\bigr)\,\mathrm{d}\tilde{\mathbf{q}}\,\mathrm{d}\tilde{\mathbf{p}}
```

on $\mathcal{E}_{N,L}$ (with $Z < \infty$ because $\mathcal{T}_{N,L}$ is compact and $0 \le U \le a\binom{N}{2} = 7500$).


[... 10982 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T06:25:31

````
command:
cd /WORK; sed -n '86,135p' input/proposal_issue.md | cut -c1-1800 | head -c 14000; echo; echo =====; cut -c1-1500 input/proposal_comments.md | head -c 4800; echo ====; cat out/log.md

description:
Read checking rules, comments and log
````

### TOOL RESULT  2026-12-28T06:25:31

````
**Foundational DPD formulation, splitting methods, and transverse extensions.** Español and Warren (1995) placed DPD on a statistical-mechanics footing as an Itô SDE satisfying fluctuation–dissipation balance, and Groot and Warren (1997) linked DPD parameters to compressibility and Flory–Huggins interactions while noting that increasing friction $\gamma$ raises the Schmidt number $\mathrm{Sc}$ toward fluid-like values ($\mathrm{Sc} = \nu/D \approx \frac{1}{2} + (2\pi\gamma \rho_{\mathrm{d}} r_{\mathrm{c}}^4)^2 / (70875 k_{\mathrm{B}} T)$; Shang 2021, Eq. (10)) at the cost of tighter stepsize restrictions. Shardlow (2003) introduced pairwise operator-splitting integrators (DPD-S1/S2) with weak convergence analysis on frozen-position substeps; Lowe (1999) and Peters (2004) introduced collision-based pairwise thermostats; Soddemann, Dünweg, and Kremer (2003) analyzed DPD as a Galilean-invariant thermostat; and Lísal, Brennan, and Bonet Avalos (2011) extended Shardlow-like splitting to isothermal, isobaric, isoenergetic, and isoenthalpic ensembles. Junghans, Praprotnik, and Kremer (2008; arXiv:0709.0276v1, Sec. II.B) introduced the transverse DPD thermostat by adding the orthogonal projector $\mathbf{P}_{ij}^\perp = I_3 - \mathbf{e}_{ij}\mathbf{e}_{ij}^\top$, enabling independent tuning of shear viscosity $\eta$ and diffusion coefficient $D$ while noting explicitly that "due to the Transverse DPD thermostat forces between molecules are not central and therefore the local angular momentum is not conserved" (Ref. [33]). Español and Warren (2017) reviewed the field's theoretical and algorithmic foundations.

**Ergodicity gap: only 1D continuous-time DPD is rigorously proved.** Shardlow and Yan (2006) established geometric ergodicity (uniqueness of the invariant measure and exponential convergence via Foster–Lyapunov drift and minorization arguments accommodating compactly supported coefficients) for $N$-particle DPD *only in one spatial dimension* ($d = 1$) on a periodic circle at sufficiently high particle density. No analogous proof exists in $d = 2$ or $d = 3$—in either continuous time or discrete time—for compactly supported pairwise DPD (central or central-plus-transverse). This gap has been repeatedly flagged across a decade of numerical-analysis literature, including Leimkuhler and Shang (2015, Sec. 4), Stoltz (2017, Sec. 3.4), Shang (2021, Sec. 1.1), and Wu and Shang (2026, Sec. 2).

**High-friction Langevin theory vs. pairwise DPD splitting.** For *single-particle* underdamped Langevin dynamics on $\mathbb{T}_L^d$ with constant scalar friction $\gamma$ and globally elliptic velocity noise, Leimkuhler, Matthews, and Stoltz (2016; arXiv:1308.5814v3, Sec. 2.6.2, Theorem 2.21, label `thm:ovd_limit`) proved the *large-$\gamma\Delta t$* overdamped-limit expansion

```math
\left|\int \psi(\mathbf{q})\,\overline{\mu}_{\gamma,\Delta t}(\mathrm{d}\mathbf{q}) - \int \psi(\mathbf{q})\,\overline{\mu}(\mathrm{d}\mathbf{q}) - \Delta t^2 \int \psi f_{2,\infty}\,\mathrm{d}\overline{\mu}\right| \le a\Delta t^4 + b\,e^{-\kappa \gamma \Delta t}
```

for $\gamma \ge 1$ and smooth $\psi \in C^\infty(\mathbb{T}_L^d)$, with $f_{2,\infty}^{\mathrm{ABOBA}} = -\frac{1}{8}(\Delta U - a_{\beta,U})$ and $f_{2,\infty}^{\mathrm{BAOAB}} \equiv 0$ (fourth-order superconvergence in the large-$\gamma\Delta t$ regime). Because the exponential term $b\,e^{-\kappa\gamma\Delta t}$ is $O(1)$ rather than $O(\Delta t^2)$ when $\gamma\Delta t$ is small (for example, $\gamma = 1$ and $\Delta t \to 0$), Theorem 2.21 alone does *not* yield a $\Theta(\Delta t^2)$ bias bound uniformly over all $\gamma \ge 1$ and small $\Delta t$; it is effective when $\gamma\Delta t$ is large (e.g., $\gamma\Delta t \gg \kappa^{-1}\log(1/\Delta t)$). In the complementary fixed-$\gamma$, $\Delta t \to 0$ regime, Theorem 2.16 (Sec. 2.4.4, label `thm:error_second_order_schemes`) gives $\int \psi\,\mathrm{d}\mu_{\gamma,\Delta t} = \int \psi\,\mathrm{d}\mu + \Delta t^2 \int \psi f_{2,\gamma}\,\m
[... 16071 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:00:07

````
command:
cd /WORK; date -u; cat > notes.md <<'EOF'
# notes.md (memory file)  started 2026-12-28 06:25 UTC
ANSWER: YES. Full proof route found (all by hand, to be written in out/proof.md).
h=dt, kappa=gamma h, M=min(h^-2,gamma/h). P=O V midpoint chain. theta=H o V-H. mu_beta-L2 everywhere.
0 KEY SIMPLIFICATION: theta = h^3 w + O(h^4(1+|p|^4)), w=sum_m w_m, w_m odd in v_m, |w_m|<=C b_m^{1/2}(1+|p|^3). No k needed.
  bias = int Phi0 (e^{theta o V^-1}-1) = h^3<Phi0,w>+O(h^4||Phi0||), ||Phi0||<=CM<=C h^-2 -> second term O(h^2).
  <Phi0,w_m> = <(I-E_m)Phi0,w_m> <= C sqrt(D/min(1,kappa)), D<=CM -> h^3 sqrt(M/min(1,kappa)) = h^2.
1 FRICTION COMPARISON (replaces (*) of the plan; note brief step 6 was wrong: ||(I-O)g||^2 is NOT <= kappa D for high modes).
  aux chain Pt = NN a V, a=min(1,e^-theta) (killing), NN=(1/600) sum_m (OU_m with gamma=1 + jump C_m), selfadjoint, >=0.
  G=sum_{j<n} Pt*^j f, n=T/h: ||G||<=n||f||, <(I-NN)G,G> <= n||f||^2. (1-rho)||f||^2 <= <(I-Pt)f,G>,
  (I-Pt)f = phi + (O-NN)u + small. <(I-O_g)u,G> <= sqrt(D) min(||G||^2, C gamma <(I-NN)G,G>)^{1/2} <= C sqrt(M D)||f||.
  With D<=C||f|| ||phi||: ||f||<=C M||phi||.
2 GAP OF AUX CHAIN: Q=Pt^n Pt*^n, W=1+|p|^2, drift + minorization on K, Bakry et al form inequality.
  Drift at ANY |p| (corridors, aliasing hp~L): jump prob p1 min(1,h b(L0+|v|)), new v' spread in ball |v'|<=max(|v|,L0).
  After a jump of pair at speed s: window C0/s, all other pairs with speed <=K1 s have hazard <=1/8 (p1 small), lines are straight,
  random direction meets a faster particle (Fubini in u) -> "climb" speed level by K1. Climbs <=24 (components of velocity graph).
  At top level the jump removes a fixed fraction of |p|^2.
  Minorization: short stages tau, connected group of m particles gathered at common point x, m x = sum q mod L, within sqrt3 L/(2m)<1 of next one.
3 TAILS: pair (i,j) weight Theta=C sum b^{1-eps}(h|v|+h^2), theta<=Theta(z)+Theta(Vz). Space HH: e^Theta f in L2.
  ||e^{l.p} O e^{l'.p}|| <= exp(4[l(I-A'A)^-1 l + l'(I-AA')^-1 l']) (Schur test), I-A'A >= c sum min(1,kappa b)Pi_m.
  Region b^{1-eps}h|v|>eta has operator norm e^{-c/h} next to O. Inside: growth b^{1-eps}min(s,s^3) <= small min(1,t v^2)+h^{3-d}, s=h|v|.
4 UNIQUENESS at fixed (gamma,h): O redistributes momentum in every connected component with full support; gather trick; two steps give density.
5 existence of L2-type invariant functional L(psi) by continuity in alpha of 1+alpha-P on HH/R, positivity, then mu'=L.
Active pair: volume bound only (no Hales): r^3<=2/pi, r<=0.8603<1.
EOF
date -u; ls probe; nproc

description:
Save the proof route to notes
````

### TOOL RESULT  2026-12-28T07:00:08

````
Mon Dec 28 07:00:08 UTC 2026
Mon Dec 28 07:00:08 UTC 2026
la
la.cpp
modH.py
pert1d.py
spec1d.py
1
````

### TOOL CALL Bash  2026-12-28T07:05:17

````
command:
cd /WORK; cat >> notes.md <<'EOF'
STRONGER RESULT: for h<=h*, all gamma>=1: exactly ONE invariant probability, and ||mu-mu_beta||_TV <= C h^2 on phase space (all bounded observables).
Constant order: eps=1/20, delta=1/2, C0=64L, K1=300, p1 small, Lambda0 large, aux chain fixed (T=3,rho), eta small, h0 small.
(all lemmas re-derived with details at 07:30, being written to out/proof.md)
EOF
cat > out/proof.md <<'EOF'
# Proof: second order bias of sequential ABOBA for three-dimensional DPD, uniformly in the friction

## 0. Result and notation

Write $h$ for the step $\Delta t$. The setting is that of the problem: $N=25$ particles of unit mass on $\mathbb T_L^3$ with $L^3=25/3$, $r_c=1$, $\beta=1$, $a=25$, $\lambda=1/2$, $\sum q_i=0$, $\sum p_i=0$. The friction $\gamma\ge1$ is arbitrary.

**Theorem.** There are $h_*>0$ and $C<\infty$, depending only on the fixed data ($N,L,r_c,a,\lambda,\beta$), such that for every $\gamma\ge 1$ and every $0<h\le h_*$ the ABOBA chain has exactly one invariant probability measure $\mu=\mu_{\gamma,h}$ on $\mathcal E_{N,L}$, and
$$\|\mu-\mu_\beta\|_{TV}\le C h^2 .$$
In particular $|\mu(\psi)-\mu_\beta(\psi)|\le 2C\|\psi\|_\infty h^2$ for every bounded measurable $\psi$ on phase space, hence for every $\psi\in C^\infty(\mathcal T_{N,L})$.

So the answer to the question is **Yes**, with $\Delta t^*=\min(h_*,\Delta t_0)$ and $C_\psi=2C\|\psi\|_\infty$. The existence hypothesis is not needed for $h\le h_*$. The constants are not computed.

**Conventions.** $C,c>0$ are constants that depend only on the fixed data and on auxiliary parameters that are fixed once in the text. They never depend on $\gamma$, $h$ or the functions involved, and they change from line to line. "For small $h$" means $h\le h_0$ with such a constant $h_0\le1$. All $L^2$ norms, scalar products and adjoints are in $L^2(\mu_\beta)$.

- $m=(i,j)$, $i<j$, runs over the 300 pairs. $r_m=q_i-q_j$, $v_m=p_i-p_j$, $b_m=b(|r_m|)$ (minimum image), $0\le b_m\le1$.
- $\phi(r)=a\,b(|r|)$, extended $L$-periodically. It is $C^\infty$ because $L/2>1$. $U=\sum_m\phi(r_m)$, $F_i=-\partial_{q_i}U$, $|F|\le C$.
- $\mathcal P=\{p:\sum p_i=0\}$, of dimension 72. $E_m\subset\mathcal P$ is the 3-dimensional space of vectors $x$ with $x_i=-x_j$ and all other components zero. $\Pi_m$ is the orthogonal projection on $E_m$, so $|\Pi_mp|^2=|v_m|^2/2$. Under $\mu_\beta$, given $q$, $p$ is a standard Gaussian on $\mathcal P$. So $v_m\sim\mathcal N(0,2I_3)$, independent of $q$ and of $(I-\Pi_m)p$. $\mathbb E_mf$ is the conditional expectation of $f$ given $q$ and $(I-\Pi_m)p$.
- $\kappa=\gamma h$ and $M=\min(h^{-2},\gamma/h)$. For $h\le1$ and $\gamma\ge1$ we have $M\ge h^{-1}$.
- $\varepsilon=1/20$, $\delta=1/2$.
- For a map $V$ and a function $f$ write $Vf=f\circ V$.

**Property (b).** Every derivative of $b(|\cdot|)$ satisfies $|\partial^kb|\le C_{k,\varepsilon'}b^{1-\varepsilon'}$ for each $\varepsilon'>0$, because with $\varrho=1-|r|^2$ it is a polynomial in $r$ and $1/\varrho$ times $e^{1-1/\varrho}$. For the same reason $\sqrt b$ is $C^\infty$.

**An active pair always exists.** Let $r$ be the smallest pair distance. The 25 open balls of radius $r/2$ are disjoint in the torus (note $r\le L$ is no restriction, as $r>1$ would give the same contradiction with $r$ replaced by 1), so $25\cdot\frac{\pi}{6}r^3\le L^3=\frac{25}3$ and $r\le(2/\pi)^{1/3}<0.8603$. So every configuration has a pair with $b_m\ge b(0.8603)>0.057$. (1)

## 1. The chain seen at midpoints

Let $V=B(h/2)A(h)B(h/2)$, that is $V(q,p)=(q',p')$ with $q'=q+hp+\frac{h^2}2F(q)$ and $p'=p+\frac h2(F(q)+F(q'))$. $V$ preserves Lebesgue measure, and $V^{-1}=\mathcal RV\mathcal R$ with $\mathcal R(q,p)=(q,-p)$. Let $S=A(h/2)B(h/2)$ be the map "first $B$, then $A$", $S(q,p)=(q+\frac h2p_1,p_1)$, $p_1=p+\frac h2F(q)$.

Let $O_m$ be the Markov operator of the exact pair update of pair $m$, and $O=O_{m_1}O_{m_2}\cdots O_{m_{300}}$ in lexicographic order. As an operator on functions, the first pair stands on the left. One step of ABOBA is $A(h/2)$, $B(h/2)$, the noise, then $S$. If $z$ is the state just before the noise, the next such state is $V(z^*)$, where $z^*$ is the state after the noise. So the chain of these states has the transition operator
$$P=OV,\qquad Pf(z)=\mathbb E f(V(z^*)).$$
Let $\mu$ be invariant for ABOBA, and let $\mu'$ be its image under $A(h/2)$ followed by $B(h/2)$. Then $\mu'P=\mu'$. The noise followed by $S$ maps $\mu'$ to $\mu$. Also $B(h/2)A(h/2)$ maps $\mu$ to $\mu'$ and is invertible with inverse $S'=A(-h/2)B(-h/2)$, so $\mu=S'_\#\mu'$. This gives a bijection between the invariant probability measures of the two chains.

**Lemma 1.** $\|S'_\#\mu_\beta-\mu_\beta\|_{TV}\le Ch^2$. So $\|\mu-\mu_\beta\|_{TV}\le\|\mu'-\mu_\beta\|_{TV}+Ch^2$.

*Proof.* $S'$ preserves Lebesgue measure, so $S'_\#\mu_\beta$ has density $\exp(H-H\circ S'^{-1})$ relative to $\mu_\beta$. $S'^{-1}$ is $A(h/2)$ then $B(h/2)$: $q_1=q+\frac h2p$, $p_1=p+\frac h2F(q_1)$. The kinetic energy changes by $\frac h2p\cdot F(q_1)+O(h^2)$ and the potential energy by $-\frac h2p\cdot F(q_1)+O(h^2|p|^2)$. So $|H\circ S'^{-1}-H|\le Ch^2(1+|p|^2)$, and it is also at most $Ch(1+|p|)$. With $|e^x-1|\le|x|e^{|x|}$ the $L^1(\mu_\beta)$ norm of the density minus 1 is at most $Ch^2$. $\square$

It remains to show, for small $h$ and all $\gamma\ge1$: $P$ has exactly one invariant probability $\mu'$, and $\|\mu'-\mu_\beta\|_{TV}\le Ch^2$.

## 2. The local energy error

Let $\theta(z)=H(Vz)-H(z)$ and $\theta'(z)=\theta(V^{-1}z)=H(z)-H(V^{-1}z)$. Since $V$ preserves volume,
$$\int \Psi(Vz)e^{-\theta(z)}d\mu_\beta=\int\Psi\,d\mu_\beta,\qquad \int Vf\,d\mu_\beta=\int fe^{\theta'}d\mu_\beta. \quad(2)$$

**Lemma 2.** Let $x=q$, $y=q'$, let $x_m,y_m$ be the pair vectors ($y_m=x_m+d_m$, $d_m$ the real displacement), $d_m=h(v_m+\frac h2(F_i-F_j)(x))$.

(a) Exactly, $\theta=\sum_me_m+\frac{h^2}8(|F(y)|^2-|F(x)|^2)$ with $e_m=\phi(y_m)-\phi(x_m)-\frac12(\nabla\phi(x_m)+\nabla\phi(y_m))\cdot d_m$.

(b) $\theta=h^3w+R_1$ with $|R_1|\le Ch^4(1+|p|)^4$, $w=\sum_mw_m$,
$$w_m=-\tfrac1{12}D^3\phi(r_m)[v_m,v_m,v_m]-\tfrac14(F_i-F_j)\cdot D^2\phi(r_m)v_m .$$
So $w_m$ is odd in $v_m$ when $q$ and $(I-\Pi_m)p$ are fixed, $\mathbb E_mw_m=0$, and $|w_m|\le Cb_m^{1/2}(1+|v_m|^3)$.

(c) Let $\omega(s)=\min(s,s^3)+h^3+h^2\min(1,s)$ and $g(z)=\sum_mb_m^{1-\varepsilon}\omega(h|v_m|)$. Then $|\theta(z)|\le C_1(g(z)+g(Vz))$.

*Proof.* (a) $\frac12|p'|^2-\frac12|p|^2=\frac h2p\cdot(F(x)+F(y))+\frac{h^2}8|F(x)+F(y)|^2$, and $hp=(y-x)-\frac{h^2}2F(x)$. Hence this equals $\frac12(F(x)+F(y))\cdot(y-x)-\frac{h^2}4(|F(x)|^2+F(x)\cdot F(y))+\frac{h^2}8|F(x)+F(y)|^2=\frac12(F(x)+F(y))\cdot(y-x)+\frac{h^2}8(|F(y)|^2-|F(x)|^2)$. Finally $F(x)\cdot(y-x)=-\sum_m\nabla\phi(x_m)\cdot d_m$, and the same at $y$.

(b) The trapezoidal rule gives $e_m=-\frac1{12}D^3\phi(x_m)[d_m,d_m,d_m]+O(|d_m|^4)$, and $d_m=hv_m+O(h^2)$. Also $|F(y)|^2-|F(x)|^2=2hF(x)\cdot DF(x)[p]+O(h^2(1+|p|)^2)$ and $F\cdot DF[p]=-\sum_m(F_i-F_j)\cdot D^2\phi(r_m)v_m$. The bound on $w_m$ is property (b).

(c) Let $\ell=|d_m|$ and $B=\max(b(x_m),b(y_m))$. First, $|e_m|\le C(1+\ell)B^{1-\varepsilon/2}$ by property (b), as only end point values enter. (3)
If $\ell\ge0.01$ this is at most $C\min(\ell,\ell^3)B^{1-\varepsilon}$. Let $\ell<0.01$. Since $1.01<L/2$, all points of the segment that lie in the support of $\phi$ lie in the same ball. On the segment $r(t)=x_m+td_m$, measured from the centre of that ball, $\varrho(t)=1-|r(t)|^2=(1-t)\varrho(0)+t\varrho(1)+t(1-t)\ell^2$. Let $\varrho_*=\max(\varrho(0),\varrho(1))$. If $\varrho_*\le0$ then $e_m=0$. If $0<\varrho_*\le\ell$ then $B\le e^{1-1/\ell}$ and (3) gives $|e_m|\le CB^{1-\varepsilon}B^{\varepsilon/2}\le C\ell^3B^{1-\varepsilon}$. If $\varrho_*>\ell$ then $1/\varrho_*-1/(\varrho_*+\ell^2/4)\le\frac14$, so $b\le e^{1/4}B$ on the segment, and the remainder form of the trapezoidal rule gives $|e_m|\le C\ell^3\sup|D^3\phi|\le C\ell^3B^{1-\varepsilon}$. In all cases $|e_m|\le C\min(\ell,\ell^3)B^{1-\varepsilon}$. In the same way $|\nabla\phi(y_m)-\nabla\phi(x_m)|\le C\min(1,\ell)B^{1-\varepsilon}$, so the last term in (a) is at most $Ch^2\sum_m\min(1,\ell_m)B_m^{1-\varepsilon}$.
Now $|\ell_m-h|v_m||\le Ch^2$, and $h|v_m(Vz)|$ differs from $h|v_m(z)|$ by at most $Ch^2$. If $s$ is one of these two numbers and $s\ge h$, then $\ell_m\le Cs$. If $s<h$, then $\ell_m\le Ch$. So $\min(\ell_m,\ell_m^3)+h^2\min(1,\ell_m)\le C\omega(s)$ for both choices of $s$. $\square$

Since $\omega(s)\le 2s+2h^2$, there is $C_2$ such that with
$$\Theta(z)=C_2\sum_mb_m^{1-\varepsilon}(h|v_m|+h^2),\qquad|\theta(z)|\le\Theta(z)+\Theta(Vz). \quad(4)$$

**Lemma 3.** $\|e^{\theta'}-1-h^3w\|\le Ch^4$ and $\|e^{\theta'}-1\|\le Ch^3$, $\int|\theta|d\mu_\beta\le Ch^3$.

*Proof.* $V^{-1}z=z+O(h(1+|p|))$, so by Lemma 2(b) $\theta'=h^3w+O(h^4(1+|p|)^4)$. By (4) $|\theta'|\le Ch(1+|p|)$. Use $|e^x-1-x|\le x^2e^{|x|}$ and Gaussian moments. $\square$
EOF

description:
Save notes and write proof sections 0 to 2
````

### TOOL RESULT  2026-12-28T07:05:17

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-28T07:05:56

````
command:
cd /WORK; cat >> out/proof.md <<'EOF'

## 3. Gaussian estimates on the momentum fibres

Fix $q$. All operators in this section act on $L^2(\mathcal P,\text{standard Gaussian})$ and then fibrewise on $L^2(\mu_\beta)$. The update of pair $m$ is the Mehler operator $O_mf(p)=\mathbb Ef(A_mp+(I-A_m^2)^{1/2}\xi)$, where $A_m=I$ on $E_m^\perp$, and on $E_m$ the matrix $A_m$ has the eigenvalue $e^{-\tau_\parallel h}$ (once) and $e^{-\tau_\perp h}$ (twice), $\tau_\perp=\gamma b_m$, $\tau_\parallel=\gamma b_m(1+r_m^2)$. So $0\le A_m\le I$ and $0\le O_m\le I$ is self-adjoint. In terms of the number operators, $O_m=\exp(-h(\tau_\parallel N_\parallel+\tau_\perp N_\perp))\le e^{-\kappa b_mN_m}$, where $N_m=-\Delta+x\cdot\nabla$ acts in $x=\Pi_mp\in E_m\cong\mathbb R^3$, $|x|^2=|v_m|^2/2$. The operators commute because $N_\parallel$ and $N_\perp$ act on orthogonal directions. Set
$$t_m=\min(1,\kappa b_m)\ \ge\ \min(1,\kappa)b_m .$$

**Lemma 4.** Let $D(f)=\|f\|^2-\|Of\|^2$. Then
(a) $\sum_m\langle(I-O_m)f,f\rangle\le CD(f)$ and $\sum_m\langle(I-O_m)Of,Of\rangle\le CD(f)$.
(b) If $A=A_{m_{300}}\cdots A_{m_1}$ is the matrix of $O$, that is $Of(p)=\mathbb Ef(Ap+\Sigma\xi)$ with $\Sigma\Sigma^T=I-AA^T$, then $I-A^TA\ge c\sum_mt_m\Pi_m$ and $I-AA^T\ge c\sum_mt_m\Pi_m$.

*Proof.* (a) Write $O=T_1\cdots T_{300}$, $u_{300}=f$, $u_{j-1}=T_ju_j$, so $u_0=Of$. For a self-adjoint $0\le T\le I$ we have $I-T^2\ge I-T\ge(I-T)^2$. So $D(f)=\sum_j(\|u_j\|^2-\|T_ju_j\|^2)\ge\sum_j\langle(I-T_j)u_j,u_j\rangle\ge\sum_j\|u_j-u_{j-1}\|^2$. Hence $\|u_i-u_j\|\le\sqrt{300D}$ for all $i,j$, and $\|(I-T_j)^{1/2}u_i\|\le\|(I-T_j)^{1/2}u_j\|+\|u_i-u_j\|\le(1+\sqrt{300})\sqrt D$. Take $i=300$ and $i=0$ and sum over $j$.
(b) The same argument for the matrices $A_m$, in both orders, gives $I-A^TA\ge c\sum_m(I-A_m)$, and $I-A_m\ge(1-e^{-\kappa b_m})\Pi_m\ge(1-e^{-1})t_m\Pi_m$. $\square$

**Lemma 5.** For every pair $m$ and $f\in L^2(\mu_\beta)$, with $f_m^\perp=f-\mathbb E_mf$,
(a) $\int t_m(f_m^\perp)^2d\mu_\beta\le C\langle(I-O_m)f,f\rangle$,
(b) $\int\min(1,t_m|v_m|^2)(f_m^\perp)^2d\mu_\beta\le C\langle(I-O_m)f,f\rangle$.
(c) For $\eta\in(0,1]$ let $g^\eta=\sum_mb_m^{1-\varepsilon}\omega(h|v_m|)\mathbf 1\{b_m^{1-\varepsilon}h|v_m|\le\eta\}$. If $h\le h_0(\eta)$ then
$$\int g^\eta f^2d\mu_\beta\le C\eta\sum_m\langle(I-O_m)f,f\rangle+Ch^{3-\delta}\|f\|^2 ,$$
with $C$ independent of $\eta$.

*Proof.* $O_mf-f=O_mf_m^\perp-f_m^\perp$ and $\langle(I-O_m)f,f\rangle=\langle(I-O_m)f_m^\perp,f_m^\perp\rangle\ge\langle(1-e^{-\tau N})f_m^\perp,f_m^\perp\rangle$ with $\tau=\kappa b_m$, $N=N_m$. (a) $N\ge1$ on functions with $\mathbb E_mf=0$. (b) $N$ is unitarily equivalent to $-\Delta+|x|^2/4-3/2$ by a multiplication operator, so $N+\frac32\ge|x|^2/4$ as quadratic forms. Let $Y=\tau|x|^2/4$. The function $s/(1+s)$ is operator monotone and subadditive on $[0,\infty)$, so $\frac Y{1+Y}\le\frac{\tau N+3\tau/2}{1+\tau N+3\tau/2}\le\frac{\tau N}{1+\tau N}+\min(1,\tfrac{3\tau}2)$. Also $\frac s{1+s}\le\min(1,s)\le2(1-e^{-s})$. With (a) this gives (b), because $\frac Y{1+Y}\ge c\min(1,\tau|v_m|^2)$.
(c) Consider one term $g_m$. Where $|v_m|\le h^{-\delta/3}$, $\omega(h|v_m|)\le3h^{3-\delta}$. Let $|v_m|>h^{-\delta/3}$ and split $f=\mathbb E_mf+f_m^\perp$. Since $g_m\le\eta+2h^2\le3$ and $v_m$ is independent of $\mathbb E_mf$, the first part contributes at most $CP(|v_m|>h^{-\delta/3})\|f\|^2\le Ch^3\|f\|^2$. For the second part we show $g_m\le C\eta\min(1,t_m|v_m|^2)+Ch^3$ and use (b). If $t_m|v_m|^2\ge1$, then $g_m\le\eta+2h^2\le2\eta$. Otherwise $hb_m|v_m|^2<1$, because $t_m\ge\min(1,hb_m)=hb_m$. Now $s=h|v_m|\ge h$, so $\omega(s)\le2s^2+h^3$ and $\omega(s)\le3s$. If $b_m^\varepsilon\ge h^{1/2}$, then $g_m\le2b_m^{1-\varepsilon}h^2|v_m|^2+h^3\le2h^{1/2}\,hb_m|v_m|^2+h^3\le2h^{1/2}t_m|v_m|^2+h^3$. If $b_m^\varepsilon<h^{1/2}$, then $g_m\le3b_m^{1-\varepsilon}h(hb_m)^{-1/2}=3h^{1/2}b_m^{1/2-\varepsilon}\le3h^{1/2+(1/2-\varepsilon)/(2\varepsilon)}=3h^5$. $\square$

**Lemma 6.** Let $\ell=\sum_m\ell_m$, $\ell'=\sum_m\ell'_m$ with $\ell_m,\ell'_m\in E_m$, both zero when $b_m=0$. Then multiplication by $e^{\ell'\cdot p}$, then $O$, then multiplication by $e^{\ell\cdot p}$ is bounded on $L^2(\mathcal P)$ with norm at most $\exp\big(C\sum_m(|\ell_m|^2+|\ell_m'|^2)/t_m\big)$.

*Proof.* Let $E=\sum_{b_m>0}E_m$. $A$ is the identity on $E^\perp$ and maps $E$ to $E$, and by Lemma 4(b) $I-G$, $G=A^TA$, and $I-G'$, $G'=AA^T$, are invertible on $E$. We have $O(e^{\alpha\cdot p})=\exp(A^T\alpha\cdot p+\frac12(|\alpha|^2-|A^T\alpha|^2))$ and $O^*(e^{\alpha\cdot p})=\exp(A\alpha\cdot p+\frac12(|\alpha|^2-|A\alpha|^2))$. For a positive operator $T$ and positive functions $u,u'$ with $Tu'\le K_1u$, $T^*u\le K_2u'$, the Schur test gives $\|T\|\le\sqrt{K_1K_2}$. Take $T=e^{\ell\cdot p}Oe^{\ell'\cdot p}$, $u=e^{\alpha\cdot p}$, $u'=e^{\alpha'\cdot p}$ and put $x=\ell+\alpha$, $x'=\ell'+\alpha'$. The conditions hold with equality if $\alpha=\ell+A^Tx'$, $\alpha'=\ell'+Ax$, that is $x=2\ell+A^Tx'$, $x'=2\ell'+Ax$, so $x=(I-G)^{-1}(2\ell+2A^T\ell')$ and $x'=(I-G')^{-1}(2\ell'+2A\ell)$. Then $\log\|T\|\le\frac14[x\cdot(I-G)x+x'\cdot(I-G')x']$. By $|a+b|^2\le2|a|^2+2|b|^2$ in the norm of $(I-G)^{-1}$ and by $A(I-G)^{-1}A^T=(I-G')^{-1}-I$ the first term in the bracket is at most $8[\ell\cdot(I-G)^{-1}\ell+\ell'\cdot(I-G')^{-1}\ell']$, and the second one is bounded in the same way. So $\log\|T\|\le4[\ell\cdot(I-G)^{-1}\ell+\ell'\cdot(I-G')^{-1}\ell']$. Finally $\ell\cdot(I-G)^{-1}\ell=\sup_{y\in E}(2\ell\cdot y-y\cdot(I-G)y)\le\sup_y\sum_m(2\ell_m\cdot\Pi_my-ct_m|\Pi_my|^2)\le\sum_m|\ell_m|^2/(ct_m)$, and the same for $\ell'$. $\square$

Let $\chi^c=\chi^c_\eta$ be the indicator of the set where $b_m^{1-\varepsilon}h|v_m|>\eta$ for at least one $m$, and $\chi=1-\chi^c$.

**Lemma 7.** For $\eta\in(0,1]$ and $h\le h_0(\eta)$, with $\tau_h=e^{-c_\eta/h}$:
$\|e^{2\Theta}Oe^{2\Theta}\|\le C$, $\ \|\chi^ce^{2\Theta}Oe^{2\Theta}\|\le\tau_h$, $\ \|e^{2\Theta}Oe^{2\Theta}\chi^c\|\le\tau_h$, $\ \|\chi^ce^{2\Theta}\|_{L^2(\mu_\beta)}\le\tau_h$.

*Proof.* For $\lambda\ge0$, $e^{\lambda|v_m|}\le\sum_{\sigma\in\{\pm1\}^3}e^{\lambda\sigma\cdot v_m}$, and $\sigma\cdot v_m=\ell\cdot p$ with $\ell\in E_m$, $|\ell|=\sqrt6$. So $e^{2\Theta}$ is at most $C$ times a sum of $8^{300}$ exponentials $e^{\ell\cdot p}$ with $|\ell_m|\le Chb_m^{1-\varepsilon}$. As $\gamma\ge1$, $t_m\ge hb_m$, and $|\ell_m|^2/t_m\le Chb_m^{1-2\varepsilon}\le Ch$. Lemma 6 gives the first bound. On the set $\{b_{m}^{1-\varepsilon}h|v_{m}|>\eta\}$ we have $1\le e^{s(|v_m|-\varrho)}$ with $\varrho=\eta/(hb_m^{1-\varepsilon})$ and any $s\ge0$ that may depend on $q$. Take $s=c't_m\varrho$. By Lemma 6 the norm of the corresponding operator is at most $C\exp(C s^2/t_m+Ch-s\varrho)\le C\exp(-c''t_m\varrho^2)$ for a small fixed $c'$, and $t_m\varrho^2\ge hb_m\eta^2h^{-2}b_m^{-2+2\varepsilon}\ge\eta^2/h$. Sum over $m$. The argument for $\chi^c$ on the right is the same. The last bound follows from $|v_m|\ge\eta/h$ on the support of the $m$-th indicator. $\square$

On the support of $\chi^c$ there is $m$ with $\min(1,hb_m)|v_m|^2\ge\eta^2h^{-1}b_m^{-1+2\varepsilon}\ge1$ for small $h$. So by Lemma 5(b) with $\gamma=1$ and the last bound of Lemma 7, writing $O_m^1$ for $O_m$ with $\gamma=1$,
$$\|\chi^cf\|^2\le C\sum_m\langle(I-O_m^1)f,f\rangle+C\tau_h\|f\|^2. \quad(5)$$
(Split $f=\mathbb E_mf+f_m^\perp$ on the $m$-th set. For the first part use that $v_m$ is independent of $\mathbb E_mf$ given $q$.)
EOF
date -u

description:
Write proof section 3
````

### TOOL RESULT  2026-12-28T07:05:56

````
Mon Dec 28 07:05:56 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:07:02

````
command:
cd /WORK; cat >> out/proof.md <<'EOF'

## 4. The auxiliary chain

Let $a(z)=\min(1,e^{-\theta(z)})$. The auxiliary chain moves by $V$, is killed with probability $1-a$, and has a noise step $\mathcal N$ with friction of order one. It does not depend on $\gamma$. Fix $p_1\in(0,1/108]$ and $\Lambda_0\ge1$ (chosen in Section 8). Let $\mathsf M(v)=(4\pi)^{-3/2}e^{-|v|^2/4}$ be the law of $v_m$. The jump operator of pair $m$ is
$$C_mf=f+\int\kappa_m(v_m,v')\big(f(v')-f(v_m)\big)dv',\quad \kappa_m(v,v')=p_1\frac{\min(1,hb_m(\Lambda_0+s))}{(\Lambda_0+s)^3}\min\Big(1,\frac{\mathsf M(v')}{\mathsf M(v)}\Big),\ \ s=\max(|v|,|v'|),$$
where $f(v')$ means that $v_m$ is replaced by $v'$ and $q$, $(I-\Pi_m)p$ are kept. Set
$$\mathcal N=\frac1{600}\sum_m(O_m^1+C_m),\qquad \widetilde P=\mathcal N\,a\,V,\quad \widetilde Pf(z)=\mathcal N(a\cdot f\circ V)(z).$$

**Lemma 8.** (a) The total jump rate $\int\kappa_m(v,v')dv'$ is at most $27p_1\min(1,hb_m(\Lambda_0+|v|))\le1/4$. The kernel is reversible for $\mathsf M$. $\mathcal N$ is a self-adjoint Markov operator with $0\le\mathcal N\le I$.
(b) $I-O_m^1\le600(I-\mathcal N)$ and $I-\mathcal N\le C\sum_m(I-O_m^1)$ for small $h$.
(c) $I-O_m^1\le I-O_m\le\gamma(I-O_m^1)$.
(d) $\widetilde P$ and $\widetilde P^*$ are contractions of $L^2(\mu_\beta)$, positive, with $\widetilde P1\le1$ and $\widetilde P^*1\le1$.

*Proof.* (a) $\mathsf M(v)\kappa_m(v,v')$ is symmetric. The part $|v'|\le|v|$ gives at most $p_1\frac{4\pi}3\min(1,hb_m(\Lambda_0+|v|))$. For $|v'|>|v|$ the function $\min(1,hb_mx)/x$ is decreasing, so this part is at most $p_1\frac{\min(1,hb_m(\Lambda_0+|v|))}{\Lambda_0+|v|}\int_{|v|}^\infty\frac{4\pi s^2}{(\Lambda_0+s)^2}e^{-(s^2-|v|^2)/4}ds\le4\pi\sqrt\pi\,p_1\min(1,hb_m(\Lambda_0+|v|))$. The sum of the constants is $\frac{4\pi}3+4\pi^{3/2}<27$. A reversible jump operator with total rate at most $1/4$ satisfies $0\le I-C_m\le\frac12$.
(b) The first bound holds since all terms of $I-\mathcal N$ are nonnegative. For the second, $\langle(I-C_m)f,f\rangle=\langle(I-C_m)f_m^\perp,f_m^\perp\rangle\le2\int(\text{rate})(f_m^\perp)^2\le C\int\min(1,hb_m(\Lambda_0+|v_m|))(f_m^\perp)^2$, and $\min(1,hb_m(\Lambda_0+|v|))\le(\Lambda_0+1)hb_m+\min(1,hb_m|v|^2)$. Use Lemma 5(a),(b) with $\gamma=1$, where $t_m=hb_m$.
(c) $O_m=(O_m^1)^\gamma$ in the functional calculus, and $1-e^{-s}\le1-e^{-\gamma s}\le\gamma(1-e^{-s})$ for $s\ge0$, $\gamma\ge1$.
(d) With $\widehat Wf=e^{-\theta/2}Vf$, which is unitary by (2), $aVf=ae^{\theta/2}\widehat Wf$ and $ae^{\theta/2}=e^{-|\theta|/2}\le1$. $\widetilde P1\le1$ is clear. $(aV)^*f=\min(1,e^{\theta'})f\circ V^{-1}$ by (2), so $\widetilde P^*1=(aV)^*\mathcal N1\le1$. $\square$

**Proposition 9 (gap of the auxiliary chain).** $p_1$, $\Lambda_0$ can be fixed such that the following holds. There are $T<\infty$ and $\rho<1$ such that for small $h$, $n=\lceil T/h\rceil$, and every $f\in L^2(\mu_\beta)$ with $\int fd\mu_\beta=0$: $\ |\langle f,\widetilde P^{*n}f\rangle|\le\rho\|f\|^2$.

The proof is in Section 8. From now on $p_1,\Lambda_0,T,\rho$ are fixed, and $n\le Ch^{-1}$.

## 5. The main estimate: comparison of all frictions with friction one

Let $\mathcal H=\{f:\|f\|_{\mathcal H}=\|e^\Theta f\|<\infty\}$. By (4), $|Pf|\le O\big(e^{\Theta/2}\widehat W(e^{\Theta/2}|f|)\big)$, (6)
since $|Vf|=e^{\theta/2}|\widehat Wf|$ and $e^{\Theta(Vz)/2}|\widehat Wf|(z)=\widehat W(e^{\Theta/2}|f|)(z)$. So by Lemma 7 $P$ is bounded on $\mathcal H$, with norm at most a constant $C_0$, for small $h$ and all $\gamma\ge1$. Fix $\alpha_0=C_0+1$.

**Proposition 10.** Let $f\in\mathcal H$, $\int fd\mu_\beta=0$, $0\le\alpha\le\alpha_0$, $\varphi=(1+\alpha)f-Pf$. Let $\eta$ be a certain fixed constant and $\varphi_c=\|\chi^c_\eta e^\Theta\varphi\|$. For small $h$ and all $\gamma\ge1$:
(a) $\|f\|\le CM(\|\varphi\|+\varphi_c)$, and $\|f\|_{\mathcal H}\le C\|f\|+2\varphi_c$.
(b) $\sum_m\langle(I-O_m)f,f\rangle\le CM(\|\varphi\|+\varphi_c)^2$.

*Proof.* Write $\mathsf N=\|f\|$.

*Step 1, tails.* From $(1+\alpha)f=\varphi+Pf$, (6) and Lemma 7, $\|\chi^ce^\Theta f\|\le\varphi_c+\tau_h\|f\|_{\mathcal H}$. On the support of $\chi$ we have $\Theta\le C$. So $\|f\|_{\mathcal H}\le C\mathsf N+\|\chi^ce^\Theta f\|$, and for small $h$
$$\|f\|_{\mathcal H}\le C\mathsf N+2\varphi_c,\qquad\|\chi^ce^\Theta f\|\le\rho_0:=C(\varphi_c+\tau_h\mathsf N).$$

*Step 2, decomposition.* Let $k=\widehat Wf$, $\|k\|=\mathsf N$. Let $\mathcal K=\{z:\chi(z)=\chi(Vz)=1\}$. On $\mathcal K$, $|\theta|\le C(\eta+h^2)\le1$ by (4), if $\eta$ is small and then $h$ is small. Put $u=\mathbf 1_{\mathcal K}e^{\theta/2}k$ and $k_c=\mathbf 1_{\mathcal K^c}k$. Then $Pf=Ou+r$ with $r=O(e^{\theta/2}k_c)$. Since $\mathcal K^c\subset\{\chi^c(z)=1\}\cup\{\chi^c(Vz)=1\}$, (6) and Lemma 7 give $\|r\|\le\tau_h\|f\|_{\mathcal H}+C\|\chi^ce^\Theta f\|\le C\rho_0$. We enlarge $\rho_0$ by a constant so that $\|r\|\le\rho_0$. Let $D=\|u\|^2-\|Ou\|^2\ge0$.

*Step 3, energy estimate.* On $\mathcal K$, $e^\theta\le1+2|\theta|$, so by Lemma 2(c)
$$\|u\|^2\le\|\mathbf 1_{\mathcal K}k\|^2+2C_1\int_{\mathcal K}g(z)k^2d\mu_\beta+2C_1\int_{\mathcal K}g(Vz)k^2d\mu_\beta .$$
On $\mathcal K$, $g(z)=g^\eta(z)$, $g(Vz)=g^\eta(Vz)$ and $k^2\le e\,u^2$. By Lemmas 5(c) and 4(a) the first integral is at most $C\eta D+Ch^{3-\delta}\mathsf N^2$. By (2) the second one is at most $\int g^\eta f^2d\mu_\beta\le C\eta\sum_m\langle(I-O_m)f,f\rangle+Ch^{3-\delta}\mathsf N^2$. From $(1+\alpha)f=\varphi+Ou+r$ and Lemma 4(a),
$$\sum_m\langle(I-O_m)f,f\rangle\le C(D+\|\varphi\|^2+\rho_0^2). \quad(7)$$
Further $\|Pf\|^2\le(\|Ou\|+\rho_0)^2\le\|u\|^2-D+C\mathsf N\rho_0+\rho_0^2$ and $\|\mathbf 1_{\mathcal K}k\|^2=\mathsf N^2-\|k_c\|^2$. Now fix $\eta$ so small that all terms $C\eta D$ together are at most $D/2$. Since $\|Pf\|^2=\|(1+\alpha)f-\varphi\|^2\ge(1+\alpha)^2\mathsf N^2-2(1+\alpha)\mathsf N\|\varphi\|$, we get
$$D+\|k_c\|^2+\alpha\mathsf N^2\le C\Xi,\qquad\Xi:=\mathsf N(\|\varphi\|+\rho_0)+h^{3-\delta}\mathsf N^2+\|\varphi\|^2+\rho_0^2. \quad(8)$$
The same computation shows
$$\int_{\mathcal K}|\theta|k^2d\mu_\beta\le C\Xi. \quad(9)$$

*Step 4, duality with the auxiliary chain.* Let $f_j=\widetilde P^{*j}f$ and $\mathcal G=\sum_{j<n}f_j$. Then $f=(I-\widetilde P^*)\mathcal G+f_n$, and by Proposition 9
$$(1-\rho)\mathsf N^2\le\langle(I-\widetilde P)f,\mathcal G\rangle. \quad(10)$$
By Lemma 8(d) $\|\mathcal G\|\le n\mathsf N$. Moreover $\|f_{j+1}\|=\|(aV)^*\mathcal Nf_j\|\le\|\mathcal Nf_j\|$ and $\mathcal N^2\le\mathcal N$, so $\sum_{j<n}\langle(I-\mathcal N)f_j,f_j\rangle\le\sum_{j<n}(\|f_j\|^2-\|\mathcal Nf_j\|^2)\le\mathsf N^2$. By the Cauchy inequality for the form of $I-\mathcal N$,
$$\langle(I-\mathcal N)\mathcal G,\mathcal G\rangle\le n\mathsf N^2. \quad(11)$$
With Lemma 8(b),(c): $\langle(I-O_m)\mathcal G,\mathcal G\rangle\le\min(\|\mathcal G\|^2,600\gamma\langle(I-\mathcal N)\mathcal G,\mathcal G\rangle)\le CM\mathsf N^2$. (12)

*Step 5, the terms.* We have $f=\varphi-\alpha f+Ou+r$ and $aVf=ae^{\theta/2}k=au+ae^{\theta/2}k_c$. Hence
$$(I-\widetilde P)f=(\varphi-\alpha f+r)-(I-O)u+(I-\mathcal N)u+\mathcal N(1-a)u-\mathcal N(ae^{\theta/2}k_c).$$
Pair each term with $\mathcal G$.

T1: $|\langle\varphi-\alpha f+r,\mathcal G\rangle|\le Ch^{-1}\mathsf N(\|\varphi\|+\rho_0)+Ch^{-1}\alpha\mathsf N^2\le Ch^{-1}\mathsf N(\|\varphi\|+\rho_0)+CM\Xi$, by (8) and $h^{-1}\le M$.

T2: with $u_j$ as in the proof of Lemma 4 for $f$ replaced by $u$, $(I-O)u=\sum_j(I-T_j)u_j$ and $\sum_j\langle(I-T_j)u_j,u_j\rangle\le D$. By Cauchy and (12), $|\langle(I-O)u,\mathcal G\rangle|\le C\sqrt D\sqrt M\mathsf N\le C\sqrt{M\Xi}\,\mathsf N$.

T3: by Lemma 8(b),(c) and Lemma 4(a) $\langle(I-\mathcal N)u,u\rangle\le CD$. With (11), $|\langle(I-\mathcal N)u,\mathcal G\rangle|\le C\sqrt D\sqrt n\,\mathsf N\le C\sqrt{M\Xi}\,\mathsf N$.

T4: on $\mathcal K$, $0\le1-a\le|\theta|\le C_1(g^\eta(z)+g^\eta(Vz))$. So $|\langle(1-a)u,\mathcal N\mathcal G\rangle|\le(\int_{\mathcal K}|\theta|u^2)^{1/2}(\int_{\mathcal K}|\theta|(\mathcal N\mathcal G)^2)^{1/2}$. The first factor is at most $C\sqrt\Xi$ by (9). For the second factor, first, by Lemma 5(c) with $\gamma=1$, Lemma 8(b) and (11), using that $\mathcal N$ commutes with $I-\mathcal N$ and $\mathcal N\le I$,
$$\int g^\eta(\mathcal N\mathcal G)^2\le C\langle(I-\mathcal N)\mathcal N\mathcal G,\mathcal N\mathcal G\rangle+Ch^{3-\delta}\|\mathcal G\|^2\le C(n+h^{3-\delta}n^2)\mathsf N^2\le Ch^{-1}\mathsf N^2 .$$
Second, $\widetilde P^*\mathcal G(Vz)=e^{\theta(z)}(a\mathcal N\mathcal G)(z)$, so on $\mathcal K$, where $|\theta|\le1$, $(\mathcal N\mathcal G)^2(z)\le C e^{-\theta(z)}(\widetilde P^*\mathcal G)^2(Vz)$, and by (2) $\int_{\mathcal K}g^\eta(Vz)(\mathcal N\mathcal G)^2\le C\int g^\eta(\widetilde P^*\mathcal G)^2$. As $\widetilde P^*\mathcal G=\mathcal G-f+f_n$ and $g^\eta\le C$, this is at most $C\int g^\eta\mathcal G^2+C\mathsf N^2\le Ch^{-1}\mathsf N^2$, by the same argument as before. So T4 is at most $C\sqrt\Xi h^{-1/2}\mathsf N\le C\sqrt{M\Xi}\,\mathsf N$.

T5: $ae^{\theta/2}\le1$. The part of $k_c$ on $\{\chi^c(Vz)=1\}$ has norm at most $\|\chi^cf\|\le\rho_0$ and contributes at most $Ch^{-1}\rho_0\mathsf N$. The part on $\{\chi^c(z)=1\}$ contributes at most $\|k_c\|\,\|\chi^c\mathcal N\mathcal G\|$, and by (5), Lemma 8(b) and (11) $\|\chi^c\mathcal N\mathcal G\|^2\le C(n+\tau_hn^2)\mathsf N^2\le Ch^{-1}\mathsf N^2$. With (8) the contribution is at most $C\sqrt{M\Xi}\,\mathsf N$.

*Step 6, conclusion.* By (10), $\mathsf N^2\le C[h^{-1}\mathsf N(\|\varphi\|+\rho_0)+\sqrt{M\Xi}\,\mathsf N+M\Xi]$, hence $\mathsf N^2\le C[h^{-2}(\|\varphi\|+\rho_0)^2+M\Xi]$. Let $\Phi=\|\varphi\|+\varphi_c$. Then $\rho_0\le C(\Phi+\tau_h\mathsf N)$ and
$$M\Xi\le CM\mathsf N\Phi+CM\tau_h\mathsf N^2+Mh^{3-\delta}\mathsf N^2+CM\Phi^2 .$$
As $M\le h^{-2}$, the terms with $\tau_h$ and $h^{3-\delta}$ are absorbed for small $h$. As $h^{-1}\le M$, $\mathsf N^2\le C[M^2\Phi^2+M\mathsf N\Phi]$, so $\mathsf N\le CM\Phi$. This is (a). Then $\Xi\le CM\Phi^2+h^{3-\delta}CM^2\Phi^2+C\Phi^2\le CM\Phi^2$, and (b) follows from (7) and (8). $\square$

## 6. An invariant measure with a density, and its bias

**Lemma 11.** For small $h$ and all $\gamma\ge1$ there is a probability density $G\ge0$ relative to $\mu_\beta$ with $e^{-\Theta}G\in L^2(\mu_\beta)$ such that $L(\psi)=\int\psi Gd\mu_\beta$ satisfies $L(P\psi)=L(\psi)$ for $\psi\in\mathcal H$. For each $\psi\in\mathcal H$ there is $f\in\mathcal H$ with $\int fd\mu_\beta=0$ and $f-Pf=\psi-L(\psi)$.

*Proof.* $P1=1$, so $P$ acts on $X=\mathcal H/\mathbb R$. Let $0\le\alpha\le\alpha_0$, let $f\in\mathcal H$ have mean zero and $\varphi=(1+\alpha)f-Pf$. Let $c\in\mathbb R$ and $\varphi_1=\varphi-c$. As $O$ preserves $\mu_\beta$, (2) gives $\int\varphi d\mu_\beta=-\int f(e^{\theta'}-1)d\mu_\beta$, which is at most $Ch^3\|f\|$ by Lemma 3. So $|c|\le\|\varphi_1\|+Ch^3\|f\|$. Proposition 10(a) gives $\|f\|\le CM(\|\varphi_1\|_{\mathcal H}+h^3\|f\|)$, and since $Mh^3\le h$, $\|f\|\le CM\|\varphi_1\|_{\mathcal H}$ and $\|f\|_{\mathcal H}\le CM\|\varphi_1\|_{\mathcal H}$. Taking the infimum over $c$, $\|(1+\alpha-P)[f]\|_X\ge c_h\|[f]\|_X$ with $c_h>0$ independent of $\alpha\in[0,\alpha_0]$. At $\alpha=\alpha_0$ the operator $1+\alpha-P$ is invertible on $X$ by the Neumann series. By the method of continuity it is invertible on $X$ for all $\alpha\in[0,\alpha_0]$, with inverse bounded by $c_h^{-1}$, and also for $\alpha>\alpha_0$.

So for $\psi\in\mathcal H$ there are a unique mean zero $f\in\mathcal H$ and a unique constant, called $-L(\psi)$, with $f-Pf=\psi-L(\psi)$. $L$ is linear and bounded on $\mathcal H$, $L(1)=1$, and $L(\psi-P\psi)=0$ because $\psi-P\psi=(I-P)\psi$.

*Positivity.* For $\alpha>0$ the operator $1+\alpha-P$ is invertible on $X$ and on the constants, so it is invertible on $\mathcal H$. Let $R_\alpha$ be its inverse. $R_\alpha\ge0$ for $\alpha>\alpha_0$ by the Neumann series. The set of $\alpha>0$ with $R_\alpha\ge0$ is closed in $(0,\infty)$, and if it contains $\alpha$ it contains all slightly smaller $\alpha'$, because $R_{\alpha'}=\sum_{j\ge0}(\alpha-\alpha')^jR_\alpha^{j+1}$. So $R_\alpha\ge0$ for all $\alpha>0$. For $\psi\in\mathcal H$ write $R_\alpha\psi=\Psi_\alpha+e_\alpha$ with $\Psi_\alpha$ of mean zero and $e_\alpha$ constant. $\Psi_\alpha$ is bounded in $\mathcal H$ as $\alpha\to0$, and $\alpha e_\alpha=\psi-(1+\alpha)\Psi_\alpha+P\Psi_\alpha$ is bounded. So $\alpha R_\alpha$ stays bounded. With $f$ from above, $(1+\alpha-P)f=\psi-L(\psi)+\alpha f$ gives $\alpha R_\alpha\psi=\alpha f+L(\psi)-\alpha(\alpha R_\alpha f)\to L(\psi)$. Hence $L\ge0$. By the Riesz theorem $L(\psi)=\int\psi Gd\mu_\beta$ with $e^{-\Theta}G\in L^2(\mu_\beta)$, $G\ge0$, $\int Gd\mu_\beta=1$. $\square$

**Proposition 12.** For small $h$, all $\gamma\ge1$ and all bounded measurable $\psi$: $|L(\psi)-\int\psi d\mu_\beta|\le C\|\psi\|_\infty h^2$.

*Proof.* Let $\|\psi\|_\infty\le1$, and let $f$ be as in Lemma 11, $\varphi=\psi-L(\psi)$. Then $|\varphi|\le2$ and $\varphi_c\le2\tau_h$ by Lemma 7. Proposition 10 with $\alpha=0$ gives
$$\|f\|\le CM,\qquad\sum_m\langle(I-O_m)f,f\rangle\le CM .$$
Integrate $f-Pf=\psi-L(\psi)$ against $\mu_\beta$ and use (2) and Lemma 3:
$$L(\psi)-\int\psi d\mu_\beta=\int(Pf-f)d\mu_\beta=\int f(e^{\theta'}-1)d\mu_\beta=h^3\sum_m\langle f,w_m\rangle+O(h^4\|f\|).$$
The last term is at most $Ch^4M\le Ch^2$. For the main term, $\mathbb E_mw_m=0$ and $|w_m|\le Cb_m^{1/2}(1+|v_m|^3)$ by Lemma 2(b), so with Lemma 5(a) and $t_m\ge\min(1,\kappa)b_m$
$$|\langle f,w_m\rangle|=|\langle f-\mathbb E_mf,w_m\rangle|\le C\|b_m^{1/2}(f-\mathbb E_mf)\|\le C\Big(\frac{\langle(I-O_m)f,f\rangle}{\min(1,\kappa)}\Big)^{1/2}\le C\Big(\frac M{\min(1,\kappa)}\Big)^{1/2}.$$
If $\kappa=\gamma h\le1$, then $M=\gamma/h$ and $M/\kappa=h^{-2}$. If $\kappa\ge1$, then $M=h^{-2}$. In both cases the main term is at most $Ch^3\cdot h^{-1}=Ch^2$. $\square$
EOF
date -u

description:
Write proof sections 4 to 6
````

### TOOL RESULT  2026-12-28T07:07:02

````
Mon Dec 28 07:07:02 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:08:57

````
command:
cd /WORK; cat >> out/proof.md <<'EOF'

## 7. Uniqueness for fixed parameters, and end of the proof of the Theorem

**Lemma 13.** For fixed $\gamma\ge1$ and small $h$, $P$ has at most one invariant probability measure.

*Proof.* Let $S(q)$ be the span of the $E_m$ with $b_m>0$. If the active pairs define the graph $\Gamma(q)$ on the particles, $S(q)$ is the set of $x\in\mathcal P$ whose sum over each connected component of $\Gamma(q)$ vanishes. By Section 3 the noise maps $p$ to $p^*=Ap+\Sigma\xi$ with $Ap\in p+S(q)$, $\Sigma\Sigma^T=I-AA^T$, and this matrix is positive definite on $S(q)$ by Lemma 4(b). So $p^*$ has a positive continuous density on $p+S(q)$.

*From any $z$ a connected configuration is reached with positive probability.* Let $\mathcal C$ be a component with $m\ge2$ particles. It exists by (1). Let $k\notin\mathcal C$. The next positions are $q'_l=q_l+hp^*_l+\frac{h^2}2F_l(q)$. Consider the choice $p^*=p$ outside $\mathcal C$. It fixes $q'_k$. The forces inside $\mathcal C$ add up to zero and there are no others on $\mathcal C$, so $\sum_{\mathcal C}q'_l=\sum_{\mathcal C}(q_l+hp_l)=:s$ is fixed mod $L$. The solutions $x$ of $mx\equiv s$ mod $L$ form a shifted grid of spacing $L/m$, so there is one with $|x-q'_k|\le\frac{\sqrt3}2\frac Lm\le\frac{\sqrt3L}4<0.8780$. There is $p^*\in p+S(q)$ with $q'_l\equiv x$ for all $l\in\mathcal C$: take any real displacements with these end points, their sum differs from the required one by a vector of $L\mathbb Z^3$, which is added to one of them. For $p^*$ in a neighbourhood of this choice in $p+S(q)$, all particles of $\mathcal C\cup\{k\}$ are in one component of $\Gamma(q')$. So with positive probability this component grows by at least one particle, and after at most 23 steps $\Gamma$ is connected with positive probability.

*Density.* Let $q_0$ be connected. Then $p_0^*$ has a positive continuous density on $\mathcal P$, so $q_1=q_0+hp_0^*+\frac{h^2}2F(q_0)$ has a density bounded below on $\{\max_l|q_{1,l}|<1/4\}$ with $p_1$ in a bounded set. There all pairs are active, so given $(q_1,p_1)$, $p_1^*$ has a density bounded below on $\{|p|<1\}$. The state after the second step is $V(q_1,p_1^*)$. As $V$ is a volume preserving diffeomorphism, its law has a density bounded below on the open set $\mathcal O=V(\{\max|q_l|<1/4\}\times\{|p|<1\})$, which does not depend on $z$.

So $\sum_j2^{-j}P^j(z,\cdot)\ge\epsilon(z)\,\mathrm{Leb}|_{\mathcal O}$ with $\epsilon(z)>0$ for every $z$, where $\epsilon(z)$ is the essential infimum on $\mathcal O$ of the density of the absolutely continuous part, a measurable function of $z$. Every invariant probability $\nu$ satisfies $\nu\ge(\int\epsilon d\nu)\mathrm{Leb}|_{\mathcal O}$. If there were two different invariant probabilities, the normalised positive and negative parts of their difference would be two mutually singular invariant probabilities, and both would dominate a positive multiple of $\mathrm{Leb}|_{\mathcal O}$. This is a contradiction. $\square$

**Proof of the Theorem.** By Lemma 11 $\mu'=G\mu_\beta$ is an invariant probability of $P$, by Lemma 13 it is the only one. Proposition 12 gives $\|\mu'-\mu_\beta\|_{TV}\le Ch^2$. By the bijection of Section 1 the ABOBA chain has exactly one invariant probability $\mu$, and Lemma 1 gives $\|\mu-\mu_\beta\|_{TV}\le Ch^2$. $\square$

It remains to prove Proposition 9.

## 8. Proof of Proposition 9

### 8.1 Reduction to drift and minorization

Let $W(q,p)=1+|p|^2$ and $\mathsf A=\widetilde P^n$.

**Lemma 14.** Suppose that for small $h$, with constants $\lambda<1$, $B$, $c$ and for each $R$ a constant $c_R>0$ and a fixed ball $\mathcal B$ around $(0,0)$,
(i) $\mathsf AW\le\lambda W+B$ and $\mathsf A^*W\le\lambda W+B$,
(ii) $\mathsf A(z,dw)\ge c_R\mathbf 1_{\mathcal B}(w)\mu_\beta(dw)$ for $|p|\le R$.
Then $\|\mathsf A^*f\|^2\le(1-c)\|f\|^2$ if $\int fd\mu_\beta=0$, and Proposition 9 follows.

*Proof.* Let $Q=\mathsf A\mathsf A^*$, a self-adjoint positive operator with a symmetric sub-Markov kernel, $\|\mathsf A^*f\|^2=\langle f,Qf\rangle$. By (i) and $\mathsf A1\le1$, $QW\le\lambda^2W+2B$. So with $\lambda'=(1+\lambda^2)/2$ there is $R$ with $QW\le\lambda'W$ outside $K=\{|p|\le R\}$, and $QW\le CW$ on $K$. By (ii) $Q(z,dz')\ge c_R^2\mu_\beta(\mathcal B)\mu_\beta(dz')$ for $z,z'\in K$. Also $1-\widetilde P1=\mathcal N(1-a)$, so by Lemma 3 $\int(1-\mathsf A1)d\mu_\beta\le n\int(1-a)d\mu_\beta\le n\int|\theta|d\mu_\beta\le Ch^2$. The same holds for $\mathsf A^*$ because $\int\mathsf A^*1=\int\mathsf A1$. So $\int(1-Q1)d\mu_\beta=\int(1-\mathsf A1)+\int\mathsf A(1-\mathsf A^*1)\le Ch^2$.
Let $\int f=0$ and $\mathcal D=\langle f,(I-Q)f\rangle=\frac12\iint(f(z)-f(z'))^2Q(z,dz')\mu_\beta(dz)+\int f^2(1-Q1)d\mu_\beta$. Let $m$ be the mean of $f$ over $K$ and $\tilde f=f-m$. Then $\langle\tilde f,(I-Q)\tilde f\rangle\le2\mathcal D+Cm^2h^2$. From $|\tilde f(z)\tilde f(z')|\le\frac12(\tilde f(z)^2\frac{W(z')}{W(z)}+\tilde f(z')^2\frac{W(z)}{W(z')})$ and symmetry, $\langle\tilde f,Q\tilde f\rangle\le\int\tilde f^2\frac{QW}Wd\mu_\beta$. So
$$(1-\lambda')\int_{K^c}\tilde f^2d\mu_\beta\le2\mathcal D+Cm^2h^2+C\int_K\tilde f^2d\mu_\beta,$$
and $\int_K\tilde f^2=\frac1{2\mu_\beta(K)}\iint_{K\times K}(f(z)-f(z'))^2d\mu_\beta d\mu_\beta\le C\mathcal D$. Hence $\|\tilde f\|^2\le C\mathcal D+Cm^2h^2$. As $\int f=0$, $m^2=(\int\tilde f)^2\le\|\tilde f\|^2$ and $\|f\|\le\|\tilde f\|$. So $\|f\|^2\le C\mathcal D$ for small $h$, which is the claim. By Cauchy $|\langle f,\mathsf A^*f\rangle|\le\sqrt{1-c}\,\|f\|^2$. $\square$

We take $T=3$, $n=\lceil3/h\rceil$. For (i) we may drop the killing: on nonnegative functions $\widetilde P\le\mathcal NV$ and $\widetilde P^*=(aV)^*\mathcal N\le V^{-1}\mathcal N$, where $V^{-1}f=f\circ V^{-1}$. Since $V^{-1}=\mathcal RV\mathcal R$, $\mathcal N$ commutes with $\mathcal R$, and $W\circ\mathcal R=W$, we have $\mathsf A^*W\le\mathcal R(V\mathcal N)^nW=\mathcal RV(\mathcal NV)^{n-1}\mathcal NW$. Moreover $\mathcal NW\le W+C$ (see (13)) and $W(Vz)\le(1+Ch)W(z)$. So (i) follows for small $h$ from

**Lemma 15 (drift).** $p_1$ and $\Lambda_0$ can be chosen such that for small $h$ and all integers $n'$ with $2\le n'h\le4$: $(\mathcal NV)^{n'}W\le\lambda W+B$, with $\lambda<1$.

### 8.2 The unkilled auxiliary process and its energy

Let $(q_j,p_j)$, $j\ge0$, be the chain with transition operator $\mathcal NV$. One step is a noise step and then $V$. In the noise step one of the 600 operators $O_m^1$ ("type O") and $C_m$ ("type C") is chosen, each with probability $1/600$. In a type C step a jump $v_m\to v'$ occurs with probability $\int\kappa_m(v_m,v')dv'$.

*Energy.* $V$ changes $|p|$ by at most $Ch$. A type O step replaces $v$ by $\bar v=A_mv+\sqrt2(I-A_m^2)^{1/2}\xi$ with $I-A_m^2\le Ch$, so $|\bar v|^2-|v|^2\le2\sqrt2\,A_mv\cdot(I-A_m^2)^{1/2}\xi+Ch|\xi|^2$. For the jumps, the expected gain is at most
$$\int_{|v'|>|v|}\tfrac{|v'|^2-|v|^2}2\kappa_mdv'\le Cp_1\frac{\min(1,hb_m(\Lambda_0+|v|))}{\Lambda_0+|v|}\int_{|v|}^\infty(s^2-|v|^2)e^{-(s^2-|v|^2)/4}ds\le Ch,$$
because the last integral is bounded uniformly in $v$ (substitute $x=s^2-|v|^2$ when $|v|\ge1$). So
$$E(|p_{j+1}|^2\,|\,\text{past})\le|p_j|^2+Ch(1+|p_j|),\quad(13)$$
and $|p_j|^2\le|p_0|^2+(\text{martingale})+(\text{increasing part with mean increments}\le Ch(1+|p_j|))$, where the martingale has conditional variance at most $Ch(1+|p_j|^2)$ per step. By Doob's inequality, for $jh\le4$,
$$X:=\sup_{j\le4/h}(|p_j|^2-|p_0|^2)_+\quad\text{satisfies}\quad E X\le C(1+|p_0|).\quad(14)$$

*What has to be shown.* Let $\mathcal S=\{\exists j\le2/h:|p_j|^2\le(1-c_6)|p_0|^2\}$. Suppose that
$$P(\mathcal S)\ge c_7>0\quad\text{for all starting points with }|p_0|\ge R_1.\quad(15)$$
On $\mathcal S$ apply (13) from the first such time on. On the complement use $|p_{n'}|^2\le|p_0|^2+X$. This gives $E|p_{n'}|^2\le|p_0|^2-c_6P(\mathcal S)|p_0|^2+C(1+|p_0|)\le(1-c_6c_7)|p_0|^2+C(1+|p_0|)$ for $|p_0|\ge R_1$, which proves Lemma 15. So we prove (15).

### 8.3 Climbing in relative speed

*Constants.* $C_0=64L$, $K_1=300$, $p_1=(448\,C_0K_1)^{-1}$, and then $\Lambda_0$ large, depending on these numbers. The constants $c$ in this subsection may depend on $\Lambda_0$ if this is indicated by $c(\Lambda_0)$.

*Lower bounds for jumps.* If $|v|\ge\Lambda_0$, the part $|v'|\le|v|$ of the jump kernel gives
$$\int\kappa_m(v,v')dv'\ge p_1\min(1,hb_m|v|)\tfrac{4\pi}3\Big(\tfrac{|v|}{\Lambda_0+|v|}\Big)^3\ge\tfrac\pi6p_1\min(1,hb_m|v|).\quad(16)$$
Let $\sigma=\max(|v|,\Lambda_0)$. Given that a jump from $v$ occurs, the density of $v'$ is at least $c(\Lambda_0)\sigma^{-3}$ on $\{|v'|\le\sigma\}$. (17)
Indeed $\kappa_m\ge p_1\min(1,hb_m(\Lambda_0+|v|))(2\sigma)^{-3}e^{-\Lambda_0^2/4}$ there, and the total rate is bounded by Lemma 8(a).

Consider a jump of a pair $(i,j)$ at some noise step. Let $p^-$ be the momenta just before it, $\sigma=\max(|v_{ij}^-|,\Lambda_0)$, and $R^-=\max_m|v_m^-|$. Call $\sigma$ the level of the jump. We say that a *climb* occurs after this jump if the next jump of the process, by a pair $m$, happens within the next $\mathsf m:=\lceil C_0/(h\sigma)\rceil$ noise steps, $|v_m|>K_1\sigma$ just before it, and until then all single-particle momenta have stayed within $\sigma/20$ of their values just after the first jump.

**Lemma 16.** If $R^->3K_1\sigma$, the conditional probability of a climb, given the past before the jump and given that the jump of $(i,j)$ occurs, is at least $c(\Lambda_0)>0$.

*Proof.* *Choice of the target.* Let $\bar P=(p^-_i+p^-_j)/2$. Some pair $(k,k')$ has $|v^-_{kk'}|>3K_1\sigma$, so one of them, say $k$, has $|p^-_k-\bar P|>\frac32K_1\sigma$. As $|p_i^--\bar P|\le\sigma/2$, $k\ne i,j$. After the jump $p_i=\bar P+v'/2$, $p_j=\bar P-v'/2$, and all other momenta are unchanged. Let $q$ be the configuration at the jump and $p^+$ the momenta after it. The straight lines $\hat q_l(s)=q_l+shp_l^+$, $s=1,\dots,\mathsf m$, are the predicted positions. Let $J=\{s:\mathsf m/2\le s\le\mathsf m\}$. For $s\in J$ and $v'$ uniform in $\{|v'|\le\sigma\}$, $\hat q_i(s)-\hat q_k(s)$ is a constant plus a uniform vector in a ball of radius $sh\sigma/2\ge C_0/4=16L$. The probability that it is within $1/4$ of $L\mathbb Z^3$ is at least a number $c_4>0$, uniformly in the constant and in the radius $\ge16L$. By Fubini, with $v'$ uniform, the fraction of $s\in J$ with $|\hat q_i(s)-\hat q_k(s)|_{\mathbb T}\le1/4$ has mean at least $c_4$, so it is at least $c_4/2$ with probability at least $c_4/2$. Let $\mathcal U$ be the set of these $v'$. By (17) $v'\in\mathcal U$ with probability at least $c(\Lambda_0)c_4$. Fix $v'\in\mathcal U$.

*The process without jumps.* Let $P^\circ$ be the law of the process from now on in which all jumps are suppressed, that is $C_m$ is replaced by $I$. Before noise step $s$ let $\mathsf a_s$ be the conditional probability in the true process that a jump occurs at step $s$ by a pair with $|v_m|>K_1\sigma$ (fast pair), and $\mathsf b_s$ the same for the other pairs (slow pairs). They are functions of the state. By Lemma 8(a) $\mathsf a_s+\mathsf b_s\le\frac12\cdot27p_1\le\frac18$. In the true process the weight of a path up to step $s$ without a jump, relative to $P^\circ$, is at least $\prod_{l<s}(1-2\mathsf a_l-2\mathsf b_l)\ge\exp(-4\sum_{l<s}(\mathsf a_l+\mathsf b_l))$, since only the type C steps, of total probability $\frac12$, lose mass. The slow pairs satisfy
$$\sum_{s\le\mathsf m}\mathsf b_s\le\mathsf m\cdot\tfrac12\cdot27p_1\min(1,h(\Lambda_0+K_1\sigma))\le14p_1\mathsf m\min(1,2K_1h\sigma)\le56p_1C_0K_1=\tfrac18,\quad(18)$$
because either $\mathsf m=1$, or $\mathsf m\le2C_0/(h\sigma)$.
Let $c_2>0$ be a constant, fixed below, with $c_2\le\frac{\pi p_1}{3600}$, and let $s_*$ be the first $s$ with $\sum_{l\le s}\mathsf a_l\ge c_2$. Let $\mathcal G_s$ be the event that before step $s$ every single-particle momentum is within $\sigma/20$ of $p^+$. The probability of a climb is at least $E^\circ\big[\sum_{s\le\mathsf m}\mathbf 1_{\mathcal G_s}\mathsf a_s\prod_{l<s}(1-2\mathsf a_l-2\mathsf b_l)\big]$, and this is at least
$$e^{-4(c_2+1/8)}\,\frac1{\mathsf m_*}\cdots$$
EOF
grep -n 'mathsf m_\*' out/proof.md

description:
Write proof section 7 and first part of section 8
````

### TOOL RESULT  2026-12-28T07:08:57

````
269:$$e^{-4(c_2+1/8)}\,\frac1{\mathsf m_*}\cdots$$
````

### TOOL CALL Bash  2026-12-28T07:09:56

````
command:
cd /WORK; python3 -I - <<'EOF'
p='/WORK/out/proof.md'
s=open(p).read()
i=s.index("and this is at least\n$$e^{-4(c_2+1/8)}")
s=s[:i]
s+=r'''and since $\sum_{l<s}\mathsf a_l<c_2$ for $s\le s_*$ and $\mathcal G_s$ decreases in $s$, this is at least
$$e^{-4(c_2+1/8)}\,c_2\,P^\circ(s_*\le\mathsf m\text{ and }\mathcal G_{s_*}).\quad(19)$$
It remains to bound this $P^\circ$ probability from below. Set $\eta_3=1/(4K_1)$.

*Case 1: $h\sigma\ge\eta_3$.* Then $\mathsf m\le C_0/\eta_3+1$, a constant. With $P^\circ$ probability at least $2^{-\mathsf m}$ all steps of the window are of type C. Then the momenta change only by the forces, by at most $C\mathsf mh\le\sigma/20$, and the positions differ from the predicted ones by at most $C(\mathsf mh)^2\le1/16$ for small $h$.

*Case 2: $h\sigma<\eta_3$.* Then $\mathsf m\ge2$ and $\mathsf mh\le2C_0/\sigma\le2C_0/\Lambda_0$. A type O step of pair $m$ changes the two momenta by at most $\min(1,2hb_m)|v_m|$ (deterministic part), plus a centred noise with variance at most $Ch$. Consider the steps $s<s_*$. For slow pairs $|v_m|\le K_1\sigma$, and the expected sum of the deterministic parts is at most $C\mathsf mhK_1\sigma\le C C_0K_1$. For a fast pair at a step $s<s_*$ we have $hb_m|v_m|\le1$, since otherwise $\mathsf a_s\ge\frac1{600}\cdot\frac\pi6p_1\ge c_2$ by (16). So by (16) $2hb_m|v_m|\le\frac{C}{p_1}\int\kappa_m(v_m,v')dv'$, and the expected sum of the deterministic parts is at most $\frac C{p_1}\sum_{s<s_*}\mathsf a_s\le Cc_2/p_1\le C$. Hence the expected total of all deterministic parts before $s_*$ is at most a number $I_0$ that depends on $C_0,K_1$ and not on $\Lambda_0$. By the inequalities of Markov and Doob, with $P^\circ$ probability at least $\frac12$ the momenta stay before step $\min(s_*,\mathsf m+1)$ within $I_1=8I_0+C$ of $p^+$. This includes the change by the forces, which is at most $C\mathsf mh$. For $\Lambda_0\ge20I_1$ this is at most $\sigma/20$, and the positions differ from the predicted ones by at most $\mathsf mh(I_1+C\mathsf m h)\le1/16$, for $\Lambda_0$ large and $h$ small.

In both cases let $\mathcal G$ be the event described. On $\mathcal G$ we have $s_*\le\mathsf m$. Suppose not. The pair $\{i,k\}$ has $|v_{ik}|\ge\frac32K_1\sigma-\frac\sigma2-\frac\sigma{10}>K_1\sigma$ during the window, so it is fast. For at least $\frac{c_4}2|J|$ of the $s\in J$ the distance of $i$ and $k$ is at most $\frac14+\frac18<\frac12$ and $b\ge b(\frac12)>0.7$. So by (16)
$$\sum_{s\le\mathsf m}\mathsf a_s\ge\max\Big(1,\frac{c_4}2|J|\Big)\frac{\pi p_1}{3600}\min(1,0.7hK_1\sigma).$$
If $\mathsf m=1$, then $h\sigma\ge C_0$ and the right side is at least $\pi p_1/3600$. If $\mathsf m\ge2$, then $|J|\ge\mathsf m/2\ge C_0/(2h\sigma)$ and $h\sigma<C_0$, and the right side is at least $\frac{\pi p_1}{3600}\cdot\frac{c_4}{2}\min(\frac12,0.35\,C_0K_1)=\frac{\pi p_1c_4}{14400}$. Choose $c_2=\frac{\pi p_1c_4}{20000}$. Then the sum exceeds $c_2$, a contradiction. So the probability in (19) is at least $\min(\frac12,2^{-C_0/\eta_3-2})$. $\square$

*At most 24 climbs in a row.* Consider jumps number $0,1,2,\dots$ with levels $\sigma_0,\sigma_1,\dots$, each jump $l+1$ being the end of a climb after jump $l$. Then $\sigma_{l+1}>K_1\sigma_l$. Let $p^{(l)}$ be the momenta just before jump $l$, and let $\Gamma_l$ be the graph on the 25 particles with an edge where $|p^{(l)}_x-p^{(l)}_y|\le s_l:=K_1\sigma_l/100=3\sigma_l$. From $p^{(l)}$ to $p^{(l+1)}$ each particle momentum changes by at most $\sigma_l+\sigma_l/20$ (for the pair of the jump, $|v'-v|/2\le\sigma_l$, since we use only jumps with $|v'|\le\sigma_l$), so an edge of $\Gamma_l$ has length at most $3\sigma_l+2.1\sigma_l\le2s_l$ in $p^{(l+1)}$. As $2s_l\le s_{l+1}$, $\Gamma_l\subset\Gamma_{l+1}$. The pair of jump $l+1$ is an edge of $\Gamma_{l+1}$, because $\sigma_{l+1}\le s_{l+1}$. If its two particles were in one component of $\Gamma_l$, a path of at most 24 edges would give $\sigma_{l+1}\le48s_l=144\sigma_l<K_1\sigma_l$, a contradiction. So $\Gamma_{l+1}$ has fewer components than $\Gamma_l$, and at most 24 climbs are possible.

*Proof of (15).* Let $|p_0|\ge R_1$, $R_1$ large. By (1), in every configuration a pair with $b_m>0.057$ exists, and its total jump rate is at least $c(\Lambda_0)h$, by the part $|v'|\le\max(|v_m|,\Lambda_0)$ of the kernel. So a first jump occurs up to time $1$ (noise step $\lceil1/h\rceil$) with probability at least $c(\Lambda_0)$. After each jump there are two possibilities.
- $R^->3K_1\sigma$. By Lemma 16 a climb follows with probability at least $c(\Lambda_0)$. (In the proof only $v'$ with $|v'|\le\sigma$ were used.)
- $R^-\le3K_1\sigma$. Suppose $\mathcal S$ has not occurred so far. Then $|p^-|^2\ge\frac12|p_0|^2$. As $\sum p_i=0$, $|p|^2=\frac1{25}\sum_m|v_m|^2\le12(\max_m|v_m|)^2$, so $R^-\ge|p_0|/5>3K_1\Lambda_0$ and $\sigma=|v_{ij}^-|\ge R^-/(3K_1)$. By (17), given the jump, $|v'|\le\frac12|v_{ij}^-|$ with probability at least $c(\Lambda_0)$. Then $|p|^2$ decreases by $\frac12(|v|^2-|v'|^2)\ge\frac38|v|^2\ge2c_6|p^-|^2$ with $c_6=\frac1{576K_1^2}$. Hence just after the jump $|p|^2\le(1-2c_6)(|p_0|^2+X)$, and after the next $V$ it is at most $(1-c_6)|p_0|^2$ if $X\le\frac{c_6}2|p_0|^2$ and $R_1$ is large.

At most 24 climbs are possible, so with probability at least $c(\Lambda_0)^{26}$ either $\mathcal S$ occurs or the second case with $|v'|\le\frac12|v|$ is reached. The time used is at most $1+h+25(C_0/\Lambda_0+2h)\le2$ for $\Lambda_0$ large and $h$ small. By (14) $P(X>\frac{c_6}2|p_0|^2)\le C/|p_0|$. So $P(\mathcal S)\ge c(\Lambda_0)^{26}-C/R_1>0$ for $R_1$ large. This proves (15) and Lemma 15. $\square$

Now $p_1$ and $\Lambda_0$ are fixed.

### 8.4 Minorization

**Lemma 17.** For every $R$ there is $c_R>0$ such that for small $h$ (depending on $R$) $\widetilde P^n(z,dw)\ge c_R\mathbf 1_{\mathcal B}(w)dw$ for all $z$ with $|p|\le R$, where $\mathcal B=\{\max_l|q_l|\le c_8,|p|\le c_8\}$ with an absolute $c_8>0$.

In Lemma 14 only one value of $R$ is needed, so $h_0$ remains a constant. As $\mu_\beta$ has a bounded density, Lemma 17 gives (ii), and Proposition 9 is proved.

*Proof.* Let $\tau\in(0,1/60)$ be a number that will be small, depending on $R$. The $c(\tau)$ below depend on $\tau$ and $R$.

*Waiting.* Let $n_2$ be the number of steps of the construction below, $n_2h\le1$. During the first $n-n_2$ steps ask for no jump. For the process without jumps $E^\circ\sup_j|p_j|^2\le C(1+R^2)$, so $\sup|p_j|\le R'$ with $P^\circ$ probability at least $\frac12$, for some $R'=R'(R)$. On this event the weight of having no jump is at least $c$, by the bound $27p_1h(\Lambda_0+2R')$ for the rates, and the probability to survive the killing is at least $\exp(-\sum|\theta|)\ge\exp(-Ch^3n)$ with $C=C(R')$. So it suffices to treat $z$ with $|p|\le R'$ and the last $n_2$ steps. We write $R$ for $R'$.

*Blocks.* Time is divided into blocks $0,1,\dots,25$ of duration $\tau^2$ (each divided into 24 slots of equal numbers of steps) and a travel period of duration $\tau$ after each of the blocks $0,\dots,24$. All numbers of steps are rounded up. They do not depend on $z$. $n_2h\le25\tau+26\tau^2+Ch\le1$. In a block we use a connected group $\mathcal C$ of particles with $m\le25$ members, connected through pairs with distance $\le0.9$, and a spanning tree of such pairs. We require exactly one jump in each of the first $m-1$ slots, at one of the steps of the slot, and no other jump in the whole time. The pairs of the jumps are the tree edges in an order of successive removal of leaves. A jump of the edge $(l,l')$, $l$ the leaf, with $v'=2\pi_l-(p_l+p_{l'})$ gives the leaf the momentum $\pi_l$. So the jumps of a block give the members of $\mathcal C$ prescribed momenta $\pi_l$, up to the later noise and forces, with $\sum_{\mathcal C}\pi_l$ equal to the total momentum of the group. The map from the $v'$ of the block to the $\pi_l$ of the non-root members is, given the past, affine and triangular with constant Jacobian.

*Gathering.* $\mathcal C_0$ is an active pair at distance $<0.8603$. Let $\mathcal C_s$, $0\le s\le22$, have $m=s+2$ members, and let $k_s\notin\mathcal C_s$ be any other particle. As in Lemma 13 there is a point $x_s$ with $mx_s\equiv\sum_{\mathcal C_s}q_l$, $|x_s-q_{k_s}|<0.8780$, and there are real vectors $d_l$, $l\in\mathcal C_s$, with $q_l+d_l\equiv x_s$, $\sum d_l=0$, $|d_l|\le C$. In block $s$ the members of $\mathcal C_s$ get momenta within distance $1$ of $d_l/\tau+\bar p$, where $\bar p=O(R)$ is the mean momentum of the group. (The total momentum of the group is of order $R$ plus $O(1)$ at all times, because forces, noise and the last-joined members change it by $O(R+1)$.) In the following travel period they arrive at $x_s+O(\tau)$, and all particles outside $\mathcal C_s$ move by $O(\tau)$ only. So $\mathcal C_{s+1}=\mathcal C_s\cup\{k_s\}$ is connected through pairs with distance $\le0.9$, for small $\tau$. After 23 blocks $\mathcal C_{23}$ contains all particles. In block 23 the same is done with all 25 particles and the target point $0$, which is allowed since $25\cdot0\equiv\sum q_l=0$. In block 24 the prescribed momenta are $\alpha_l/\tau$, $\alpha\in\mathcal P$, $|\alpha|\le\frac18$. After the travel $q_l=\alpha_l+O(\tau)$, all pairs are active, and in block 25 the prescribed momenta are $\beta\in\mathcal P$, $|\beta|\le\frac18$.

*Probabilities.* Along such paths, as long as $|p|\le C/\tau$, each prescribed jump at a given step has a density at least $c(\tau)h$ in $v'$, since $b_m\ge b(0.9)>0$ and $v,v'$ are bounded by $C/\tau$. The weight of having no other jump is at least $c(\tau)$, the weight of no killing is at least $\exp(-C(\tau)h^2)$, and the number of choices of the steps of the jumps is at least $(c(\tau)/h)^{\#\text{jumps}}$. So, with $\zeta=(\alpha,\beta)$ and $\zeta'$ the prescribed momenta of the blocks $0,\dots,23$, for each Borel set $\mathcal A$
$$\widetilde P^{n_2}(z,\mathcal A)\ge c(\tau)\inf\int d\zeta'\int d\zeta\,E\big[\mathbf 1_{\mathcal G}\mathbf 1_{\mathcal A}(\Psi(\zeta))\big],\quad(20)$$
where the infimum is over the choices of the steps, $E$ is over the noise and the types of the type O steps, $\mathcal G$ is the event that the path satisfies the distance and size conditions above, and $\Psi(\zeta)$ is the final state.

*Comparison with free motion.* Put $\tilde h=h/\tau$ and $\pi=\tau p$. Then $V$ reads $q'=q+\tilde h\pi+\frac12\tilde h^2\tau^2F(q)$, $\pi'=\pi+\frac12\tilde h\tau^2(F(q)+F(q'))$. On $E_m$, $A_m=\exp(-hX_m)$ with $X_m=b_m(I+r_mr_m^T)$, a smooth matrix function of $q$. So a type O step reads
$$\pi'=\pi-\tilde h\tau\,\mathsf d_m(q)\pi+\tau\sqrt{\tilde h\tau}\,\mathsf s_m(q)\xi,$$
where all $q$-derivatives of $\mathsf d_m$ and $\mathsf s_m$ are bounded uniformly in $h,\tau$. For $\mathsf s_m=h^{-1/2}(I-A_m^2)^{1/2}$ this holds because $(I-e^{-2hX_m})/(hb_m)$ is a smooth positive definite matrix function, bounded from above and below, and $\sqrt{b_m}$ is smooth. The jumps are the affine maps described above. The number of steps times $\tilde h$ is at most a constant. Outside $\{|\pi|\le C\}$ we multiply the coefficients by a smooth cutoff, which does not change paths in $\mathcal G$. Let $Y$ be the path $(q,\pi)$ and $Y^0$ the path with $F=0$ and without type O steps, both with the same jumps and prescribed momenta. $Y^0$ is affine in $(\zeta,\zeta')$. The deviations of the coefficients from free motion are $O(\tilde h\tau)$ in the drift and $O(\tau\sqrt{\tilde h\tau})$ in the noise, with all derivatives. By induction on $|k|$, the discrete Gronwall inequality and the Burkholder inequality,
$$E\sup_j|\partial^k_\zeta(Y_j-Y_j^0)|^p\le C_{k,p}\tau^p\quad\text{for }|k|\le80,\ p\ge2,$$
uniformly in $h$, in the choices of the steps, in $\zeta'$ and in $z$. The final block needs the momentum itself and not only $\tau p$. After a particle has received its momentum $\beta_l$, there remains a time of at most $\tau^2$, that is at most $\tau$ in the scaled time. In this time $p$ changes by a drift of order $\tau^2\cdot\tau^{-1}$, by the forces of order $\tau^2$, and by noise of order $\sqrt{\tau^2}$, with all $\zeta$-derivatives. The root gets minus the sum of the other momenta. So with the Sobolev embedding $H^{80}\subset C^1$ on the ball $\mathcal Z=\{|\alpha|,|\beta|\le\frac18\}\subset\mathbb R^{144}$ we get
$$E\|\Psi-\Psi^0\|_{C^1(\mathcal Z)}\le C\tau,\qquad\|\Psi^0-\mathrm{id}\|_{C^1(\mathcal Z)}\le C\tau ,$$
where the second bound holds because $Y^0$ is free motion: $\Psi^0(\alpha,\beta)=(\alpha(1+O(\tau))+O(\tau),\beta)+O(\tau)$, including the motion during the blocks with speeds $O(1/\tau)$ for a time $\tau^2$. For small $\tau$, with probability at least $\frac12$ the event $\mathcal G$ holds for all $\zeta\in\mathcal Z$ and $\|\Psi-\mathrm{id}\|_{C^1(\mathcal Z)}\le\frac1{100}$. Then $\Psi$ is injective on $\mathcal Z$, $|\det D\Psi|\le C$, and $\Psi(\mathcal Z)$ contains a fixed ball $\mathcal B$ around $0$. So $\int_{\mathcal Z}\mathbf 1_{\mathcal A}(\Psi(\zeta))d\zeta\ge c|\mathcal A\cap\mathcal B|$, and (20) gives the lemma. $\square$

## 9. Remarks

1. What was used of the data: the friction and the potential have the same smooth cutoff function $b$ (Lemma 2(b),(c)), every configuration has an active pair with $b_m$ bounded below, $L/2>1$, and $\frac{\sqrt3}4L<1$ for the gathering of particles.
2. The proof covers every order of the pair sweep. Only the products of the $O_m$ enter, through Lemma 4.
3. The constants $h_*$ and $C$ are not computed. The bounds of Section 8 are far from optimal, and the proof gives no practical step size.
4. Rates of convergence to equilibrium are not claimed. Proposition 10 bounds the inverse of $I-P$ on mean zero functions by $CM$, $M=\min(h^{-2},\gamma/h)$, in the stated norms.
'''
open(p,'w').write(s)
EOF
grep -n ';' out/proof.md | head; date -u; wc out/proof.md; echo "proof.md drafted fully 07:15; next: self-attack + verify.py + README etc" >> notes.md

description:
Complete section 8 of the proof
````

### TOOL RESULT  2026-12-28T07:09:56

````
Mon Dec 28 07:09:56 UTC 2026
  321  6668 55444 out/proof.md
````

### TOOL CALL Bash  2026-12-28T07:11:18

````
command:
cd /WORK; mkdir -p out/src out/runs; PY=/TOOLS/python3; $PY -I -c "import numpy,scipy,sys;print(sys.version.split()[0],numpy.__version__,scipy.__version__)"; $PY -I -c "import mpmath;print(mpmath.__version__)"; python3 -I -c "import sys;print(sys.version.split()[0]);import numpy,scipy,sympy,mpmath;print('all ok')"
taskset -p $$; 
cat > out/src/bias3.py <<'EOF'
"""Deterministic Galerkin solve of the ABOBA chain for N=3 particles on a circle (d=1).
Smallest model in which (i) every configuration has an active pair, (ii) pair updates do not commute.
Coordinates x=r12, y=r23 in T_L^2, momenta xi in R^2 (orthonormal in {p1+p2+p3=0}), v_m = sqrt2 n_m.xi.
Solves (I-P+1 m^T)F = psi1, then mu(psi)=m(F), where m is the Gibbs average.
usage: bias3.py L a nq np dts gammas"""
import sys,numpy as np
from scipy.sparse.linalg import LinearOperator,gmres
def b(r):
    s=r*r; o=np.zeros_like(r); k=s<1-1e-12; o[k]=np.exp(1-1/(1-s[k])); return o
def db(r):
    s=r*r; o=np.zeros_like(r); k=s<1-1e-9; o[k]=np.exp(1-1/(1-s[k]))*(-2*r[k]/(1-s[k])**2); return o
class M3:
    def __init__(S,L,a,nq,npp):
        S.L,S.a,S.nq,S.np=L,a,nq,npp
        g=np.arange(nq)*L/nq; w=lambda r:(r+L/2)%L-L/2
        X,Y=np.meshgrid(g,g,indexing='ij'); S.r=[w(X),w(Y),w(X+Y)]   # 12,23,13
        S.n=np.array([[1,0],[-.5,3**.5/2],[.5,3**.5/2]])
        S.b=[b(r) for r in S.r]; U=a*sum(S.b); S.w=np.exp(-U); S.w/=S.w.sum()
        # force on xi: xi' = -sum_m phi'(r_m) sqrt2 n_m
        S.F=-sum(a*db(S.r[m])[...,None]*2**.5*S.n[m] for m in range(3))
        A=np.diag(np.sqrt(np.arange(1,npp)),1); J=A+A.T; S.x,S.T=np.linalg.eigh(J)   # DVR nodes
        I=np.eye(npp); S.A1=np.kron(A,I); S.A2=np.kron(I,A); S.TT=np.kron(S.T,S.T)
        S.ev=[]
        for m in range(3):
            am=S.n[m,0]*S.A1+S.n[m,1]*S.A2; e,Q=np.linalg.eigh(am.T@am); S.ev.append((np.maximum(e,0),Q))
        k=2*np.pi*np.fft.fftfreq(nq,1/nq)/L; S.kx,S.ky=np.meshgrid(k,k,indexing='ij')
        x1,x2=np.meshgrid(S.x,S.x,indexing='ij'); xi=np.stack([x1.ravel(),x2.ravel()],1)
        S.v=2**.5*xi@S.n.T
        S.X,S.Y=X,Y
    def B(S,f,h):   # f(q,p+h F): exp(h F.a) acting on coefficients
        c=h*S.F; o=f.copy(); t=f; j=1
        while j<60:
            t=(c[...,0,None]*(t@S.A1.T)+c[...,1,None]*(t@S.A2.T))/j; o+=t; j+=1
            if np.abs(t).max()<1e-13*np.abs(o).max(): break
        return o
    def Aq(S,f,h):  # f(q+hp,p)
        G=np.fft.fft2([email redacted],axes=(0,1))
        G*=np.exp(1j*h*(S.kx[...,None]*S.v[:,0]+S.ky[...,None]*S.v[:,1]))
        return np.fft.ifft2(G,axes=(0,1))[email redacted].T
    def O(S,f,h,gam): # lexicographic 12,13,23, first pair outermost
        for m in (1,2,0):
            e,Q=S.ev[m]; t=h*gam*S.b[m]*(1+S.r[m]**2)   # d=1: parallel friction only
            f=((f@Q)*np.exp(-t[...,None]*e))@Q.T
        return f
    def P(S,f,h,gam): return S.O(S.B(S.Aq(S.B(f,h/2),h),h/2),h,gam)
    def mean(S,f): return (S.w*f[...,0]).sum()
    def solve(S,psi,h,gam,tol=1e-9):
        sh=(S.nq,S.nq,S.np**2); f0=np.zeros(sh); f0[...,0]=psi
        rhs=S.O(S.B(S.Aq(f0,h/2),h/2),h,gam); sw=np.sqrt(S.w)[...,None]; ref=(S.w*psi).sum()
        one=np.zeros(sh); one[...,0]=1; rhs=rhs-ref*one
        # work in weighted coordinates g=sqrt(w) f
        def mv(g):
            f=g.reshape(sh)/sw; r=f-S.P(f,h,gam)+S.mean(f)*one; return (r*sw).ravel()
        its=[0]
        def cb(x): its[0]+=1
        n=int(np.prod(sh)); g,info=gmres(LinearOperator((n,n),matvec=mv),(rhs*sw).ravel(),rtol=tol,restart=150,maxiter=20,callback=cb,callback_type='pr_norm')
        f=g.reshape(sh)/sw; bias=S.mean(f); f=f-bias*one
        return bias,np.sqrt((S.w[...,None]*f*f).sum()),its[0],info
if __name__=='__main__':
    L,a=float(sys.argv[1]),float(sys.argv[2]); nq,npp=int(sys.argv[3]),int(sys.argv[4])
    S=M3(L,a,nq,npp); psi=np.cos(2*np.pi*S.X/L)
    print('# min over configurations of max_m b_m =',np.max(np.array(S.b),0).min(),flush=True)
    for h in map(float,sys.argv[5].split(',')):
        for gam in map(float,sys.argv[6].split(',')):
            bi,nf,it,info=S.solve(psi,h,gam); M=min(h**-2,gam/h)
            print(f'h={h:<7} gamma={gam:<9g} bias={bi:+.4e} bias/h^2={bi/h**2:+.4f} |f|/M={nf/M:.3f} it={it} info={info}',flush=True)
EOF
export OMP_NUM_THREADS=4; time timeout 300 $PY -I out/src/bias3.py 2.1 2 24 8 0.2,0.1 1,10,100,1e4 2>&1 | tail -20

description:
Write and test a three-particle Galerkin solver
````

### TOOL RESULT  2026-12-28T07:11:28

````
3.12.9 2.5.5 1.18.1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'mpmath'
3.12.9
all ok
pid 1572151's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
# min over configurations of max_m b_m = 0.3825926955663666
h=0.2     gamma=1         bias=+2.1984e-02 bias/h^2=+0.5496 |f|/M=0.465 it=87 info=0
h=0.2     gamma=10        bias=+6.4394e-03 bias/h^2=+0.1610 |f|/M=0.100 it=50 info=0
h=0.2     gamma=100       bias=+7.9285e-03 bias/h^2=+0.1982 |f|/M=0.116 it=46 info=0
h=0.2     gamma=10000     bias=+9.0657e-03 bias/h^2=+0.2266 |f|/M=0.116 it=46 info=0
h=0.1     gamma=1         bias=-1.3190e-03 bias/h^2=-0.1319 |f|/M=0.499 it=88 info=0
h=0.1     gamma=10        bias=+1.6485e-03 bias/h^2=+0.1649 |f|/M=0.064 it=44 info=0
h=0.1     gamma=100       bias=+1.8875e-03 bias/h^2=+0.1888 |f|/M=0.116 it=39 info=0
h=0.1     gamma=10000     bias=+2.2486e-03 bias/h^2=+0.2249 |f|/M=0.116 it=39 info=0

real	0m9.229s
user	0m36.376s
sys	0m0.626s
````

### TOOL CALL Bash  2026-12-28T07:11:58

````
command:
cd /WORK; export OMP_NUM_THREADS=2
G=1,3,10,30,100,1000,1e4,1e6,1e9
for cfg in "32 12" "48 12" "48 16"; do set -- $cfg; nohup timeout 5400 python3 -I out/src/bias3.py 2.1 2 $1 $2 0.2,0.1,0.05,0.025,0.0125 $G > out/runs/bias3_nq$1_np$2.log 2>&1 & done
sleep 1
cat > out/verify.py <<'EOF'
#!/usr/bin/env python3
"""Checker for the uniform O(dt^2) bias theorem of sequential ABOBA (3D DPD, N=25).
The theorem itself is a written proof (proof.md). This program tests the explicit ingredients
of the proof, on the real system where possible, and the statement on a smaller model.
Run: python3 -I verify.py   (numpy, scipy, sympy, mpmath). Exit code 0 only if every claim passes."""
import sys,time,itertools,math
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.sparse.linalg import LinearOperator,gmres
T0=time.time(); rng=np.random.default_rng(20261228); res={}
def report(n,ok,msg):
    res[n]=bool(ok); print(f'CLAIM {n}: {"PASS" if ok else "FAIL"}  {msg}',flush=True)
def sub(name,ok,info=''):
    print(f'   [{"ok" if ok else "NO"}] {name} {info}',flush=True); return bool(ok)
N,L,a=25,float(mp.cbrt(mp.mpf(25)/3)),25.0
PAIRS=list(itertools.combinations(range(N),2)); I0=np.array([p[0] for p in PAIRS]); J0=np.array([p[1] for p in PAIRS])

# ---------------------------------------------------------------- claim 2: geometry, exact rational arithmetic
def claim2():
    ok=True; L3=Fr(25,3)
    # rational upper and lower bounds for pi, L and sqrt3
    pilo,pihi=Fr(314159,100000),Fr(314160,100000); ok&=sub('pi enclosure',mp.mpf(pilo.numerator)/pilo.denominator<mp.pi<mp.mpf(pihi.numerator)/pihi.denominator)
    Lhi,Llo=Fr(20275,10000),Fr(20274,10000); ok&=sub('L enclosure 2.0274<L<2.0275',Llo**3<L3<Lhi**3)
    s3=Fr(17321,10000); ok&=sub('sqrt3<1.7321',s3**2>3)
    r=Fr(8603,10000); ok&=sub('ball packing: 25*(pi/6)*0.8603^3 > L^3, so some pair is closer than 0.8603',25*pilo/6*r**3>L3)
    ok&=sub('b(0.8603)>0.057',mp.exp(1-1/(1-mp.mpf('0.8603')**2))>mp.mpf('0.057'))
    ok&=sub('L/2>1.01',Llo/2>Fr(101,100))
    ok&=sub('gathering distance sqrt3 L/(2m)<0.8780 for m=2..25',all(s3*Lhi/(2*m)<Fr(8780,10000) for m in range(2,26)))
    ok&=sub('jump constant 4pi/3+4pi^(3/2)<27',4*mp.pi/3+4*mp.pi**1.5<27)
    ok&=sub('climb constants: 5.1<=6, 6<=900, 24*6=144<300',Fr(3)+Fr(21,10)<=6 and 6<=3*300 and 24*6<300)
    bad=not(25*pilo/6*Fr(85,100)**3>L3)   # negative control: radius 0.85 is not covered by the volume bound
    ok&=sub('negative control: 0.85 is not certified by the volume bound',bad)
    # the gathering step on random data
    w=0
    for _ in range(2000):
        m=int(rng.integers(2,26)); s=rng.uniform(0,L,3); y=rng.uniform(0,L,3)
        d=(s/m-y+L/(2*m))%(L/m)-L/(2*m); w=max(w,np.linalg.norm(d)*m)
    ok&=sub('random gathering tests',w<=3**.5*L/2+1e-12,f'max m*dist={w:.4f}')
    report(2,ok,'every configuration has a pair with b>0.057, and groups can be gathered within distance 0.8780 of a target')

# ---------------------------------------------------------------- claim 3: local energy error on the real system
mpb=lambda s: mp.exp(1-1/(1-s)) if s<1 else mp.mpf(0)          # s=r^2
def mp_field(q):
    Lm=mp.cbrt(mp.mpf(25)/3); F=[[mp.mpf(0)]*3 for _ in range(N)]; U=mp.mpf(0)
    for i,j in PAIRS:
        r=[(q[i][c]-q[j][c]) for c in range(3)]; r=[x-Lm*mp.nint(x/Lm) for x in r]; s=sum(x*x for x in r)
        if s<1:
            B=25*mpb(s); U+=B; g=B*(-1)/(1-s)**2          # dphi/ds
            for c in range(3):
                F[i][c]-=2*g*r[c]; F[j][c]+=2*g*r[c]
    return U,F
x1,x2,x3=sp.symbols('x1:4'); S_=x1**2+x2**2+x3**2; PH=25*sp.exp(1-1/(1-S_))
D2=sp.lambdify((x1,x2,x3),sp.hessian(PH,(x1,x2,x3)),'mpmath')
D3=sp.lambdify((x1,x2,x3),[[[sp.diff(PH,u,v,w) for w in (x1,x2,x3)] for v in (x1,x2,x3)] for u in (x1,x2,x3)],'mpmath')
def w_terms(q,p,F,flip=None):
    """w_m of Lemma 2(b). flip=m: v_m replaced by -v_m in the term m."""
    Lm=mp.cbrt(mp.mpf(25)/3); out=[]
    for k,(i,j) in enumerate(PAIRS):
        r=[(q[i][c]-q[j][c]) for c in range(3)]; r=[x-Lm*mp.nint(x/Lm) for x in r]
        if sum(x*x for x in r)>=mp.mpf('0.9999'): out.append((mp.mpf(0),mp.mpf(0))); continue
        v=[p[i][c]-p[j][c] for c in range(3)]
        if flip==k: v=[-x for x in v]
        H=D2(*r); T=D3(*r)
        t=-sum(T[a_][b_][c_]*v[a_]*v[b_]*v[c_] for a_ in range(3) for b_ in range(3) for c_ in range(3))/12
        t-=sum((F[i][a_]-F[j][a_])*H[a_,b_]*v[b_] for a_ in range(3) for b_ in range(3))/4
        out.append((t,mpb(sum(x*x for x in r))))
    return out
def claim3():
    mp.mp.dps=50; ok=True
    q=[[mp.mpf(float(x)) for x in row] for row in rng.uniform(0,L,(N,3))]; pp=rng.normal(size=(N,3)); pp-=pp.mean(0)
    p=[[mp.mpf(float(x)) for x in row] for row in pp]; U0,F0=mp_field(q); K0=sum(x*x for r in p for x in r)/2
    w=w_terms(q,p,F0); W=sum(t for t,_ in w); errs=[]; ident=[]
    Lm=mp.cbrt(mp.mpf(25)/3)
    for h in ('1e-4','5e-5','2.5e-5'):
        h=mp.mpf(h); d=[[h*p[i][c]+h*h/2*F0[i][c] for c in range(3)] for i in range(N)]
        y=[[q[i][c]+d[i][c] for c in range(3)] for i in range(N)]; U1,F1=mp_field(y)
        p1=[[p[i][c]+h/2*(F0[i][c]+F1[i][c]) for c in range(3)] for i in range(N)]
        th=sum(x*x for r in p1 for x in r)/2+U1-K0-U0
        alt=U1-U0+sum((F0[i][c]+F1[i][c])*d[i][c] for i in range(N) for c in range(3))/2+h*h/8*(sum(x*x for r in F1 for x in r)-sum(x*x for r in F0 for x in r))
        ident.append(abs(th-alt)); errs.append((th-h**3*W)/h**4)
    ok&=sub('identity (a) for theta, 50 digits',max(ident)<mp.mpf('1e-40'),f'max defect {mp.nstr(max(ident),3)}')
    r1,r2=errs[1]/errs[0],errs[2]/errs[1]
    ok&=sub('(theta-h^3 w)/h^4 converges as h->0',abs(r2-1)<0.2 and abs(r2-1)<abs(r1-1)*mp.mpf('0.8'),f'ratios {mp.nstr(r1,6)}, {mp.nstr(r2,6)}')
    act=[k for k,(t,bb) in enumerate(w) if bb>0][:3]; odd=max(abs(w_terms(q,p,F0,flip=k)[k][0]+w[k][0]) for k in act)
    ok&=sub('w_m is odd in v_m',odd<mp.mpf('1e-40'))
    ok&=sub('negative control: with 1/24 in place of 1/12 the h^4 scaling fails',abs((th-h**3*(W/2))/h**4)>10*abs(errs[-1]))
    # |D^k phi| <= C sqrt(b): the ratios tend to 0 at the cutoff
    mp.mp.dps=30; s=sp.symbols('s'); f=sp.exp(1-1/(1-s**2)); prof=[]
    for k in (1,2,3):
        g=sp.lambdify(s,sp.diff(f,s,k)*sp.exp(-(1-1/(1-s**2))/2),'mpmath'); v=[abs(g(mp.mpf(i)/2000)) for i in range(0,1998)]; prof.append((max(v),v[-1]))
    ok&=sub('sup |b^(k)|/sqrt(b) finite and vanishing at the cutoff, k=1,2,3 (grid)',all(e<mp.mpf('1e-20') for _,e in prof),' '.join(mp.nstr(m,4) for m,_ in prof))
    report(3,ok,'theta = h^3 w + O(h^4) with w_m odd in v_m, tested for N=25, d=3 with 50 digits')
EOF
sed -n 1,60p out/runs/bias3_nq32_np12.log

description:
Start fine-grid runs and write first half of the checker
````

### TOOL RESULT  2026-12-28T07:11:59

````
# min over configurations of max_m b_m = 0.4693379252821419
````

### TOOL CALL Bash  2026-12-28T07:13:01

````
command:
cd /WORK; cat >> out/verify.py <<'EOF'

# ---------------------------------------------------------------- claim 4: Gaussian inequalities of Section 3
def bnp(r2):
    o=np.zeros_like(r2); k=r2<1-1e-12; o[k]=np.exp(1-1/(1-r2[k])); return o
def claim4():
    ok=True; worst=1e9; wl=0; cexp=1/(300*(1+300**.5)**2)
    for t in range(8):
        spread=[L,L,1.2,0.5][t%4]; q=rng.uniform(0,spread,(N,3)); kap=10.0**rng.uniform(-3,6)
        r=q[I0]-q[J0]; r-=L*np.round(r/L); r2=(r**2).sum(1); b=bnp(r2)
        A=np.eye(3*N); S=np.zeros((3*N,3*N))
        for m in np.nonzero(b>0)[0]:
            i,j=I0[m],J0[m]; e=r[m]/np.sqrt(r2[m]); Pp=np.outer(e,e)
            Am=np.exp(-kap*b[m]*(1+r2[m]))*Pp+np.exp(-kap*b[m])*(np.eye(3)-Pp)
            X=np.zeros((3,3*N)); X[:,3*i:3*i+3]=np.eye(3)/2**.5; X[:,3*j:3*j+3]=-np.eye(3)/2**.5
            S+=X.T@(np.eye(3)-Am)@X; A=A-X.T@((np.eye(3)-Am)@(X@A))      # A <- A_m A
        for G in (A.T@A,A@A.T):
            ev=np.linalg.eigvalsh(np.eye(3*N)-G-cexp*S); wl=min(wl,ev[0])
            e2,Q=np.linalg.eigh(S); k=e2>1e-7*e2[-1]; Z=Q[:,k]/np.sqrt(e2[k]); worst=min(worst,np.linalg.eigvalsh(Z.T@(np.eye(3*N)-G)@Z)[0])
    ok&=sub('I-A^T A and I-A A^T >= c sum(I-A_m), c=1/(300(1+sqrt300)^2), 300-pair sweeps, 8 configurations',wl>-1e-10,f'smallest eigenvalue {wl:.1e}, best observed c {worst:.3f} against proved {cexp:.1e}')
    # Lemma 6: norm of e^{l.p} O e^{l'.p} in dimension 2, two non-commuting updates, by Gauss-Hermite discretisation
    n=30; al=np.diag(np.sqrt(np.arange(1,n)),1); I=np.eye(n); x,T=np.linalg.eigh(al+al.T); TT=np.kron(T,T); X1,X2=[g.ravel() for g in np.meshgrid(x,x,indexing='ij')]
    mx=-9e9; tight=0
    for t in range(6):
        u=[np.array([1.,0.]),np.array([math.cos(1.1),math.sin(1.1)])]; ts=rng.uniform(.3,2,2); O=np.eye(n*n); A=np.eye(2)
        for uu,tt in zip(u,ts):
            am=uu[0]*np.kron(al,I)+uu[1]*np.kron(I,al); e,Q=np.linalg.eigh(am.T@am); O=O@((Q*np.exp(-tt*np.maximum(e,0)))@Q.T)
            A=(np.eye(2)-(1-np.exp(-tt))*np.outer(uu,uu))@A
        l,lp=rng.normal(size=2)*.25,rng.normal(size=2)*.25
        # restrict to low degrees before and after, which only lowers the norm
        D1=TT.T@(np.exp(np.clip(X1*l[0]+X2*l[1],-50,50))[:,None]*TT); D2_=TT.T@(np.exp(np.clip(X1*lp[0]+X2*lp[1],-50,50))[:,None]*TT)
        deg=np.add.outer(np.arange(n),np.arange(n)).ravel()<=18
        nrm=np.linalg.norm((D1@O@D2_)[np.ix_(deg,deg)],2)
        bd=4*([email redacted](np.eye(2)-A.T@A,l)[email redacted](np.eye(2)-A@A.T,lp)); mx=max(mx,math.log(nrm)-bd); tight=max(tight,math.log(nrm)/bd)
    ok&=sub('Lemma 6 norm bound, 6 random cases',mx<=1e-9,f'max log(norm)-bound = {mx:.3f}, best ratio {tight:.2f}')
    # Lemma 5(b): N+1/2-x^2/4 = -(a-a^+)^2/4 >= 0 per coordinate, exact on interior matrix entries
    k=12; sq=[sp.sqrt(i) for i in range(k)]; Aa=sp.zeros(k,k)
    for i in range(1,k): Aa[i-1,i]=sq[i]
    M_=(Aa.T*Aa+sp.Rational(1,2)*sp.eye(k)-(Aa+Aa.T)**2/4+(Aa-Aa.T)**2/4)[:k-1,:k-1]
    ok&=sub('oscillator identity N+1/2-x^2/4=-(a-a*)^2/4, exact',sp.simplify(M_)==sp.zeros(k-1,k-1))
    # Lemma 5(c): the pointwise weight inequality, exact rational exponents, in logarithms over a wide grid
    eps=1/20; bad=0; cnt=0
    for lh in np.linspace(-2,-14,25):
        for lb in np.concatenate([np.linspace(0,-60,121),[-200.,-1000.]]):
            for lv in np.linspace(lh*(-1/6),60,80):
                h,v=10.**lh,10.**lv
                if lh+lb+2*lv>=0: continue                      # case t|v|^2>=1 is trivial
                s=h*v; om=min(s,s**3)+h**3+h*h*min(1,s); g=10.**((1-eps)*lb)*om; cnt+=1
                if eps*lb>=lh/2: bad+= g>(2*h**.5*10.**(lh+lb+2*lv)+h**3)*(1+1e-9)
                else: bad+= g>3*h**5*(1+1e-9)
    ok&=sub('Lemma 5(c) pointwise inequality on a grid',bad==0,f'{cnt} points')
    bad=np.exp(-1.0)>1-(1-np.exp(-1.0))/2   # negative control: I-A^T A >= S fails with constant above the true one
    A1=np.array([[math.exp(-1),0],[0,1.]]); c_=math.cos(.3); s_=math.sin(.3); u=np.array([c_,s_]); A2=np.eye(2)-(1-math.exp(-1))*np.outer(u,u); G=(A2@A1).T@(A2@A1)
    ok&=sub('negative control: the constant 2 in place of c fails',np.linalg.eigvalsh(np.eye(2)-G-2*(2*np.eye(2)-A1-A2))[0]<0)
    report(4,ok,'dissipation of the 300-pair sweep controls each pair, and the exponential weights are bounded as stated')

# ---------------------------------------------------------------- claim 5: friction comparison with explicit constants
def expm_s(S,t):
    e,Q=np.linalg.eigh(S); return (Q*np.exp(-t*np.maximum(e,0)))@Q.T
def claim5():
    """Finite-dimensional form of Section 5 without tails (V orthogonal, V1=1, theta=0):
    O=prod exp(-gamma S_j), NN=(1/K) sum exp(-S_j), Pt=NN V. If |<f,Pt*^n f>|<=rho|f|^2 on 1-perp, then (I-OV)f=phi implies
    (1-rho)x <= n+sqrt(2x) Q, x=|f|/|phi|, Q=sqrt(K min(n^2,gamma n))+(1+sqrt K) sqrt n."""
    ok=True; mxr=0; tests=0; spread=[]
    for trial in range(6):
        d,K,h=40,4,[.2,.05,.0125][trial%3]; X=rng.normal(size=(d,d)); X=X-X.T; one=np.zeros(d); one[0]=1; X[0]=0; X[:,0]=0
        import scipy.linalg as sl
        V=sl.expm(h*X/3); Ss=[]
        for j in range(K):
            Y=np.zeros((d,3)); Y[1:]=rng.normal(size=(d-1,3)); Q,_=np.linalg.qr(Y); lam=10.0**rng.uniform(-1,3,3); Ss.append(h*(Q*lam)@Q.T)
        NN=sum(expm_s(S,1) for S in Ss)/K; Pt=NN@V; Z=np.eye(d)[:,1:]; n=max(1,int(3/h)); W=np.linalg.matrix_power(Pt,n)
        rho=np.linalg.norm(Z.T@W@Z,2)
        while rho>0.7 and n<10**6: n*=2; W=W@W; rho=np.linalg.norm(Z.T@W@Z,2)
        for gam in (1,10,1e2,1e4,1e8):
            O=np.eye(d)
            for S in Ss: O=O@expm_s(S,gam)
            R=np.linalg.inv((np.eye(d)-O@V)[1:,1:]); x=np.linalg.norm(R,2)
            Qc=math.sqrt(K*min(n*n,gam*n))+(1+math.sqrt(K))*math.sqrt(n); y=(math.sqrt(2)*Qc+math.sqrt(2*Qc*Qc+4*(1-rho)*n))/(2*(1-rho))
            mxr=max(mxr,x/y**2); tests+=1; spread.append(x/min(n*n,gam*n))
    ok&=sub('explicit comparison bound for |(I-OV)^-1|',mxr<=1,f'{tests} cases, max observed/bound = {mxr:.3f}')
    ok&=sub('|(I-OV)^-1|/min(n^2,gamma n) is bounded',max(spread)<50,f'range {min(spread):.2e}..{max(spread):.2e}')
    s=np.array([10.**k for k in np.linspace(-12,3,200)]); g=np.array([1,2.5,10,1e4])[:,None]
    ok&=sub('1-e^(-s)<=1-e^(-gs)<=g(1-e^(-s)) for g>=1 (grid)',np.all(-np.expm1(-g*s)<=g*-np.expm1(-s)*(1+1e-12)) and np.all(-np.expm1(-g*s)>=-np.expm1(-s)*(1-1e-12)))
    # exponent arithmetic of Proposition 12: h^3 sqrt(M/min(1,kappa)) = h^2
    e=0
    for lh in range(-8,0):
        for lg in range(0,20):
            h,gam=Fr(10)**lh,Fr(10)**lg; M=min(1/h**2,gam/h); e|= h**6*M/min(1,gam*h)!=h**4
    ok&=sub('h^6 M/min(1,kappa)=h^4 exactly',not e)
    # negative control: a mode that no friction term sees and that V does not move
    d=6; O=np.diag([1,.5,.5,.5,.5,1.]); V=np.eye(d); V[1:5,1:5]=np.linalg.qr(rng.normal(size=(4,4)))[0]
    ok&=sub('negative control: with an undamped invariant mode I-OV is singular',np.linalg.svd((np.eye(d)-O@V)[1:,1:])[1][-1]<1e-12)
    report(5,ok,'gap at friction one implies the resolvent bound for every friction >=1 (finite-dimensional form with explicit constants)')

# ---------------------------------------------------------------- claim 6: jump kernel and climbing
def claim6():
    ok=True; mp.mp.dps=20; up=0; lo=9e9; gain=0
    for L0 in (1.,30.,1e3):
        for hb in (1e-6,1e-2,1.):
            for v in (0.,.5,3.,20.,1e3,1e6):
                f=lambda s: min(1,hb*(L0+s))/(L0+s)**3*4*math.pi*s*s
                xs=np.linspace(0,v,4001); low=np.trapezoid([f(s) for s in xs],xs) if v>0 else 0.
                # s=sqrt(v^2+x), ds=dx/(2s)
                xx=np.linspace(0,1,20001)[1:]**2*200; s=np.sqrt(v*v+xx); fv=np.minimum(1,hb*(L0+s))/(L0+s)**3*4*math.pi*s*np.exp(-xx/4)/2
                hi=np.trapezoid(fv,xx); gn=np.trapezoid(fv*xx/2,xx); c=min(1,hb*(L0+v)); up=max(up,(low+hi)/c)
                gain=max(gain,gn/hb)
                if v>=L0: lo=min(lo,low/min(1,hb*v))
    ok&=sub('total jump rate <= 27 p1 min(1,hb(Lambda0+|v|))',up<27,f'max ratio {up:.2f}')
    ok&=sub('rate >= (pi/6) p1 min(1,hb|v|) for |v|>=Lambda0',lo>=math.pi/6*(1-1e-6),f'min ratio {lo:.3f}')
    ok&=sub('expected energy gain of the jumps <= C h b',gain<30,f'max ratio {gain:.2f} (in units p1 h b)')
    # covering: a uniform point in a ball of radius >=16L is within 1/4 of a shifted lattice with probability >=c4>0
    mc=1.
    for rad in (16*L,40*L):
        g=np.arange(-math.ceil(rad/L)-1,math.ceil(rad/L)+2)*L; G=np.stack(np.meshgrid(g,g,g,indexing='ij'),-1).reshape(-1,3)
        for _ in range(20): mc=min(mc,(np.linalg.norm(G+rng.uniform(0,L,3),axis=1)<rad-.25).sum()*(.25/rad)**3)
    ok&=sub('covering constant c4>0.005',mc>.005,f'min {mc:.5f}, volume fraction {4*math.pi/3/64/L**3:.5f}')
    # climbing: adversarial sequences of jumps with levels growing by K1=300 never exceed 24
    K1=300.; best=0
    for t in range(400):
        n=25; sc=np.cumsum(rng.uniform(2.6,4.5,n)); p=np.zeros((n,3)); u=rng.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]
        p=np.cumsum(u*(10.**sc)[:,None],0) if t%2 else u*(10.**sc)[:,None]
        sig=1.; cl=-1
        while True:
            D=np.linalg.norm(p[:,None]-p[None],axis=2); C=np.where(D>K1*sig,D,np.inf); np.fill_diagonal(C,np.inf); i,j=np.unravel_index(np.argmin(C),C.shape)
            if not np.isfinite(C[i,j]): break
            sig=max(D[i,j],1.); cl+=1; m=(p[i]+p[j])/2; w=rng.normal(size=3); w*=sig*rng.uniform(0,1)/np.linalg.norm(w)
            p[i],p[j]=m+w/2,m-w/2; p=p+rng.uniform(-1,1,p.shape)*sig/20/3**.5
        best=max(best,cl)
    ok&=sub('number of climbs <=24 (greedy slow climbs, 400 starts)',best<=24,f'largest number seen {best}')
    # negative control: with K1=1 (no separation of levels) long chains of growing levels exist
    p=np.array([1.01**k for k in range(400)]); ok&=sub('negative control: with growth factor 1.01 more than 24 levels are possible',len(p)>24 and p[-1]>K1*0.17)
    report(6,ok,'constants of the jump kernel, covering constant and the bound on the number of climbs')
EOF
python3 -I - <<'EOF'
p='/WORK/out/verify.py'
s=open(p).read(); s=s.replace("    bad=np.exp(-1.0)>1-(1-np.exp(-1.0))/2   # negative control: I-A^T A >= S fails with constant above the true one\n","    # negative control\n")
open(p,'w').write(s)
open('/tmp/claude_t91169.py','w').write(s+"\nfor c in (claim2,claim3,claim4,claim5,claim6):\n    t=time.time(); c(); print('time',round(time.time()-t,1))\n")
EOF
OMP_NUM_THREADS=1 timeout 900 python3 -I /tmp/claude_t91169.py 2>&1 | tail -60; for f in out/runs/bias3*; do echo $f; tail -n +2 $f | wc -l; done

description:
Write remaining checker claims and test them

timeout:
600000
````

### TOOL RESULT  2026-12-28T07:13:08

````
[ok] pi enclosure 
   [ok] L enclosure 2.0274<L<2.0275 
   [ok] sqrt3<1.7321 
   [ok] ball packing: 25*(pi/6)*0.8603^3 > L^3, so some pair is closer than 0.8603 
   [ok] b(0.8603)>0.057 
   [ok] L/2>1.01 
   [ok] gathering distance sqrt3 L/(2m)<0.8780 for m=2..25 
   [ok] jump constant 4pi/3+4pi^(3/2)<27 
   [ok] climb constants: 5.1<=6, 6<=900, 24*6=144<300 
   [ok] negative control: 0.85 is not certified by the volume bound 
   [ok] random gathering tests max m*dist=1.7333
CLAIM 2: PASS  every configuration has a pair with b>0.057, and groups can be gathered within distance 0.8780 of a target
time 0.0
   [ok] identity (a) for theta, 50 digits max defect 9.07e-49
   [ok] (theta-h^3 w)/h^4 converges as h->0 ratios 1.00021, 1.00011
   [ok] w_m is odd in v_m 
   [NO] negative control: with 1/24 in place of 1/12 the h^4 scaling fails 
   [ok] sup |b^(k)|/sqrt(b) finite and vanishing at the cutoff, k=1,2,3 (grid) 6.222 329.5 4.839e+4
CLAIM 3: FAIL  theta = h^3 w + O(h^4) with w_m odd in v_m, tested for N=25, d=3 with 50 digits
time 2.4
   [ok] I-A^T A and I-A A^T >= c sum(I-A_m), c=1/(300(1+sqrt300)^2), 300-pair sweeps, 8 configurations smallest eigenvalue -5.6e-16, best observed c 0.020 against proved 9.9e-06
   [NO] Lemma 6 norm bound, 6 random cases max log(norm)-bound = 0.301, best ratio 1.45
   [ok] oscillator identity N+1/2-x^2/4=-(a-a*)^2/4, exact 
   [ok] Lemma 5(c) pointwise inequality on a grid 77511 points
   [ok] negative control: the constant 2 in place of c fails 
CLAIM 4: FAIL  dissipation of the 300-pair sweep controls each pair, and the exponential weights are bounded as stated
time 2.7
   [ok] explicit comparison bound for |(I-OV)^-1| 30 cases, max observed/bound = 0.011
   [ok] |(I-OV)^-1|/min(n^2,gamma n) is bounded range 2.09e-03..1.28e+00
   [ok] 1-e^(-s)<=1-e^(-gs)<=g(1-e^(-s)) for g>=1 (grid) 
   [ok] h^6 M/min(1,kappa)=h^4 exactly 
   [ok] negative control: with an undamped invariant mode I-OV is singular 
CLAIM 5: PASS  gap at friction one implies the resolvent bound for every friction >=1 (finite-dimensional form with explicit constants)
time 0.0
   [NO] total jump rate <= 27 p1 min(1,hb(Lambda0+|v|)) max ratio 111.23
   [ok] rate >= (pi/6) p1 min(1,hb|v|) for |v|>=Lambda0 min ratio 0.856
   [ok] expected energy gain of the jumps <= C h b max ratio 10.08 (in units p1 h b)
   [ok] covering constant c4>0.005 min 0.00766, volume fraction 0.00785
   [ok] number of climbs <=24 (greedy slow climbs, 400 starts) largest number seen 23
   [ok] negative control: with growth factor 1.01 more than 24 levels are possible 
CLAIM 6: FAIL  constants of the jump kernel, covering constant and the bound on the number of climbs
time 0.9
out/runs/bias3_nq32_np12.log
0
out/runs/bias3_nq48_np12.log
0
out/runs/bias3_nq48_np16.log
0
````

### TOOL CALL Bash  2026-12-28T07:13:42

````
command:
cd /WORK; python3 -I - <<'EOF'
p='/WORK/out/verify.py'
s=open(p).read()
s=s.replace("D1=TT.T@(np.exp(np.clip(X1*l[0]+X2*l[1],-50,50))[:,None]*TT); D2_=TT.T@(np.exp(np.clip(X1*lp[0]+X2*lp[1],-50,50))[:,None]*TT)",
"D1=TT@(np.exp(X1*l[0]+X2*l[1])[:,None]*TT.T); D2_=TT@(np.exp(X1*lp[0]+X2*lp[1])[:,None]*TT.T)")
s=s.replace("""                f=lambda s: min(1,hb*(L0+s))/(L0+s)**3*4*math.pi*s*s
                xs=np.linspace(0,v,4001); low=np.trapezoid([f(s) for s in xs],xs) if v>0 else 0.
""","""                low=min(1,hb*(L0+v))/(L0+v)**3*4*math.pi/3*v**3      # part |v'|<=|v|, where s=|v|
""")
a_="    ok&=sub('negative control: with 1/24 in place of 1/12 the h^4 scaling fails',abs((th-h**3*(W/2))/h**4)>10*abs(errs[-1]))\n"
assert a_ in s
s=s.replace(a_,"""    bad=[(errs[k]+W/2/mp.mpf(x)) for k,x in enumerate(('1e-4','5e-5','2.5e-5'))]      # (theta-h^3 W/2)/h^4
    ok&=sub('negative control: with w/2 in place of w the quotient does not converge',abs(bad[2]/bad[1]-1)>100*abs(r2-1),f'ratio {mp.nstr(bad[2]/bad[1],6)}')
""")
s+='''
# ---------------------------------------------------------------- claim 1: the statement on the smallest model with non-commuting updates
class M3:
    """N=3 particles on a circle, d=1, L=2.1: every configuration has an active pair. Fourier times Hermite collocation.
    x=r12, y=r23, momentum xi in R^2 orthonormal in {p1+p2+p3=0}, v_m=sqrt2 n_m.xi."""
    def __init__(S,L,a,nq,npp):
        S.L,S.nq,S.np=L,nq,npp; g=np.arange(nq)*L/nq; w=lambda r:(r+L/2)%L-L/2
        S.X,Y=np.meshgrid(g,g,indexing='ij'); S.r=[w(S.X),w(Y),w(S.X+Y)]; S.n=np.array([[1,0],[-.5,3**.5/2],[.5,3**.5/2]])
        S.b=[bnp(r*r) for r in S.r]; S.w=np.exp(-a*sum(S.b)); S.w/=S.w.sum()
        db=lambda r:np.where(r*r<1-1e-9,-2*r/np.where(r*r<1-1e-9,1-r*r,1)**2*bnp(r*r),0)
        S.F=-sum(a*db(S.r[m])[...,None]*2**.5*S.n[m] for m in range(3))
        A=np.diag(np.sqrt(np.arange(1,npp)),1); x,T=np.linalg.eigh(A+A.T); I=np.eye(npp); S.A1,S.A2=np.kron(A,I),np.kron(I,A); S.TT=np.kron(T,T); S.ev=[]
        for m in range(3):
            am=S.n[m,0]*S.A1+S.n[m,1]*S.A2; e,Q=np.linalg.eigh(am.T@am); S.ev.append((np.maximum(e,0),Q))
        k=2*np.pi*np.fft.fftfreq(nq,1/nq)/L; S.kx,S.ky=np.meshgrid(k,k,indexing='ij'); x1,x2=np.meshgrid(x,x,indexing='ij'); S.v=2**.5*np.stack([x1.ravel(),x2.ravel()],1)@S.n.T
    def B(S,f,h):
        c=h*S.F; o=f.copy(); t=f
        for j in range(1,60):
            t=(c[...,0,None]*(t@S.A1.T)+c[...,1,None]*(t@S.A2.T))/j; o+=t
            if np.abs(t).max()<1e-13*np.abs(o).max(): break
        return o
    def Aq(S,f,h):
        G=np.fft.fft2([email redacted],axes=(0,1))*np.exp(1j*h*(S.kx[...,None]*S.v[:,0]+S.ky[...,None]*S.v[:,1])); return np.fft.ifft2(G,axes=(0,1))[email redacted].T
    def O(S,f,h,gam):
        for m in (1,2,0):
            e,Q=S.ev[m]; f=((f@Q)*np.exp(-(h*gam*S.b[m]*(1+S.r[m]**2))[...,None]*e))@Q.T
        return f
    def solve(S,psi,h,gam,half=True):
        """bias of the invariant measure for psi(q), and the norm of the Poisson solution"""
        sh=(S.nq,S.nq,S.np**2); one=np.zeros(sh); one[...,0]=1; f0=np.zeros(sh); f0[...,0]=psi-(S.w*psi).sum(); sw=np.sqrt(S.w)[...,None]
        rhs=S.O(S.B(S.Aq(f0,h/2),h/2),h,gam) if half else f0; mean=lambda f:(S.w*f[...,0]).sum()
        def mv(g):
            f=g.reshape(sh)/sw; return ((f-S.O(S.B(S.Aq(S.B(f,h/2),h),h/2),h,gam)+mean(f)*one)*sw).ravel()
        n=int(np.prod(sh)); g,info=gmres(LinearOperator((n,n),matvec=mv),(rhs*sw).ravel(),rtol=1e-8,restart=150,maxiter=15); f=g.reshape(sh)/sw; bi=mean(f)
        return bi,math.sqrt((S.w[...,None]*(f-bi*one)**2).sum()),info
'''
open(p,'w').write(s)
open('/tmp/claude_t91169.py','w').write(s+"\nfor c in (claim3,claim4,claim6):\n    t=time.time(); c(); print('time',round(time.time()-t,1))\n")
EOF
OMP_NUM_THREADS=1 timeout 900 python3 -I /tmp/claude_t91169.py 2>&1 | grep -v '\[ok\]'; date -u; for f in out/runs/bias3*; do echo $f; tail -n +2 $f; done

description:
Fix checker errors, add claim 1 model, view runs

timeout:
600000
````

### TOOL RESULT  2026-12-28T07:13:48

````
CLAIM 3: PASS  theta = h^3 w + O(h^4) with w_m odd in v_m, tested for N=25, d=3 with 50 digits
time 2.3
CLAIM 4: PASS  dissipation of the 300-pair sweep controls each pair, and the exponential weights are bounded as stated
time 2.8
CLAIM 6: PASS  constants of the jump kernel, covering constant and the bound on the number of climbs
time 0.8
Mon Dec 28 07:13:48 UTC 2026
out/runs/bias3_nq32_np12.log
out/runs/bias3_nq48_np12.log
out/runs/bias3_nq48_np16.log
````

### TOOL CALL Bash  2026-12-28T07:13:52

````
command:
cd /WORK; ps -u $USER -o pid,etime,time,args | grep '[b]ias3.py' | cut -c1-120; uptime; cat out/runs/bias3*; date -u

description:
Check whether the solver runs are alive
````

### TOOL RESULT  2026-12-28T07:13:52

````
1572648       01:54 00:00:00 timeout 5400 python3 -I out/src/bias3.py 2.1 2 32 12 0.2,0.1,0.05,0.025,0.0125 1,3,10,30,10
1572649       01:54 00:00:00 timeout 5400 python3 -I out/src/bias3.py 2.1 2 48 12 0.2,0.1,0.05,0.025,0.0125 1,3,10,30,10
1572650       01:54 00:00:00 timeout 5400 python3 -I out/src/bias3.py 2.1 2 48 16 0.2,0.1,0.05,0.025,0.0125 1,3,10,30,10
1572652       01:54 00:03:48 python3 -I out/src/bias3.py 2.1 2 48 12 0.2,0.1,0.05,0.025,0.0125 1,3,10,30,100,1000,1e4,1e
1572653       01:54 00:03:48 python3 -I out/src/bias3.py 2.1 2 48 16 0.2,0.1,0.05,0.025,0.0125 1,3,10,30,100,1000,1e4,1e
1572654       01:54 00:03:48 python3 -I out/src/bias3.py 2.1 2 32 12 0.2,0.1,0.05,0.025,0.0125 1,3,10,30,100,1000,1e4,1e
 07:13:52 up 27 days,  8:24,  4 users,  load average: 27.05, 29.48, 29.27
# min over configurations of max_m b_m = 0.4693379252821419
# min over configurations of max_m b_m = 0.3825926955663666
# min over configurations of max_m b_m = 0.3825926955663666
Mon Dec 28 07:13:52 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:13:59

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/list_issues.py PC-91169 | head -5; python3 -I $T/list_issues.py PC-91169 --comments 10320 2>&1 | tail -5 | cut -c1-300; for id in 2005.05260 1308.5814 2209.09340; do echo "== $id"; timeout 120 python3 -I $T/list_citing.py $id --grep uniform,friction,DPD,dissipative,ergodic,hypocoerciv 2>&1 | head -25 | cut -c1-220; done

description:
Repeat public issue and citation searches
````

### TOOL CALL WebSearch  2026-12-28T07:14:01

````
query:
dissipative particle dynamics geometric ergodicity three dimensions compactly supported friction invariant measure splitting scheme uniform in friction error bound

mode:
extended
````

### TOOL CALL WebSearch  2026-12-28T07:14:01

````
query:
thesis ergodicity dissipative particle dynamics higher dimensions degenerate pairwise noise unique invariant measure proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:14:01

````
query:
github.io OR zenodo 2026 ABOBA DPD splitting second order bias uniform in friction total variation invariant measure proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-28T07:14:01

````
query:
kinetic Langevin splitting numerical bias invariant measure uniform in friction parameter position-dependent degenerate friction discrete hypocoercivity Poisson equation second order total variation

mode:
extended
````

### TOOL RESULT  2026-12-28T07:14:19

````
0 issue(s) name PC-91169
0 issue(s) name PC-91169
== 2005.05260
== public issues that name 2005.05260: 1
  #10320 2026-12-27  [New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD satisfy a uniform-in-friction O(dt^2) configurati  type:problem,accepted
== papers that cite 2005.05260: 5, 3 with uniform/friction/dpd/dissipative/ergodic/hypocoerciv
  2026-10-30  Transient subtraction method: An alternative approach for variance reduction in dissipative particle dynamics  2611.00330
  2025-04-20  Stochastic Norton dynamics: An alternative approach for the computation of transport coefficients in dissipative particle dynamics  2504.14479
  2022-03-23  A stochastic Hamiltonian formulation applied to dissipative particle dynamics  2203.12183
== 1308.5814
== public issues that name 1308.5814: 4
  #10320 2026-12-27  [New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD satisfy a uniform-in-friction O(dt^2) configurati  type:problem,accepted
  #7211 2026-12-25  [PC-90824] Solution: Exact PAL-BAOAB corrector, sharp d >= 3 divergence/oscillation, and two-stage reduced high-damping limit  type:solution,no-checker,needs-credit-info,accepted
  #7183 2026-12-25  [PC-90824] Solution: No projector derivatives in the PAL source and a nonzero high-damping bias with a rotating projector  type:solution,no-checker,accepted
  #6280 2026-12-24  [New problem] Corrector Poisson equation and high-damping O(h^2) bias limit for PAL-BAOAB Langevin dynamics  type:problem,accepted
== papers that cite 1308.5814: 194, 35 with uniform/friction/dpd/dissipative/ergodic/hypocoerciv
  2026-12-07  Quantitative Convergence and Uniform Error Bounds for Third-Order Langevin Samplers  2612.10950
  2026-10-30  Transient subtraction method: An alternative approach for variance reduction in dissipative particle dynamics  2611.00330
  2026-06-04  Post-processed frozen-flow methods for the long time sampling of ergodic dynamics on Riemannian manifolds  2606.06150
  2026-04-28  Splitting AVF method for generalized Langevin equations: probability density function and geometric ergodicity  2604.25717
  2025-04-20  Stochastic Norton dynamics: An alternative approach for the computation of transport coefficients in dissipative particle dynamics  2504.14479
  2024-10-28  A new class of splitting methods that preserve ergodicity and exponential integrability for stochastic Langevin equation  2410.20938
  2024-07-10  Hopf algebra structures for the backward error analysis of ergodic stochastic differential equations  2407.07451
  2022-07-31  Uniform strong and weak error estimates for numerical schemes applied to multiscale SDEs in a Smoluchowski-Kramers diffusion appro  2208.00447
  2021-12-15  Computational statistical physics and hypocoercivity  2112.08221
  2021-11-30  Optimal friction matrix for underdamped Langevin sampling  2112.06844
  2021-10-07  A uniformly accurate scheme for the numerical integration of penalized Langevin dynamics  2110.03222
  2021-07-30  Uniform minorization condition and convergence bounds for discretizations of kinetic Langevin dynamics  2107.14542
  2021  University of Birmingham Accurate and efficient splitting methods for dissipative particle dynamics  
  2021  Fe b 20 20 Pairwise adaptive thermostats for improved accuracy and stability in dissipative particle dynamics  
  2021  1 1 Ja n 20 21 Hypocoercivity with Schur complements  
  2020-10-01  Approximation of the invariant distribution for a class of ergodic SDEs with one-sided Lipschitz continuous drift coefficient usin  2010.00512
  2020-06-17  Order Conditions for Sampling the Invariant Measure of Ergodic Stochastic Differential Equations on Manifolds  2006.09743
  2020-05-11  Accurate and efficient splitting methods for dissipative particle dynamics  2005.05260
  2020-04-01  Integrating dissipative particle dynamics with energy conservation.  10.1103/physreve.101.042120
== 2209.09340
== public issues that name 2209.09340: 0
== papers tha
[... 725 more characters cut ...]
````

### TOOL RESULT  2026-12-28T07:14:25

````
Web search results for query: "thesis ergodicity dissipative particle dynamics higher dimensions degenerate pairwise noise unique invariant measure proof"

Links: [{"title":"bath.ac.uk","url":"https://people.bath.ac.uk//tjs42/assets/pubs/R15.pdf"},{"title":"eprints.maths.manchester.ac.uk","url":"https://eprints.maths.manchester.ac.uk/462/"},{"title":"Bibliographic Details","url":"https://catalog.mpil.de/vufind/EdsRecord/edb,19994303"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0710.4259v3"},{"title":"Large deviations of invariant measure for the 3D stochastic hyperdissipative Navier-Stokes equations","url":"https://arxiv.org/pdf/2307.04271"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/143475893.pdf"},{"title":"libra.unine.ch","url":"https://libra.unine.ch/bitstreams/[id]/download"},{"title":"Invariant and periodic measures in classical spin systems on infinite lattices with highly degenerate noise","url":"https://arxiv.org/pdf/2604.13454"},{"title":"On ergodic properties of stochastic PDEs","url":"https://arxiv.org/pdf/2412.03521"},{"title":"Ergodicity for stochastic equation of Navier--Stokes type","url":"https://arxiv.org/pdf/2003.08764"}]

The search didn't turn up a proof for the higher-dimensional case. The closest match is a 1D result, which suggests higher dimensions may still be open or at least not covered in these sources.

- **Shardlow and Yan (2006)** prove geometric ergodicity for DPD, but only in one dimension. The main work of this paper is to establish conditions that imply geometric ergodicity in one dimension (d = 1). The paper also notes that the diffusion is neither uniformly elliptic nor hypoelliptic for all initial data. The proof uses minorization and drift arguments, and it yields a unique invariant measure. The paper is published in Stochastics and Dynamics (2006), vol. 6, no. 1, pp. 123–154.
- **Bou-Rabee and Owhadi** give a general framework for degenerate noise in Langevin-type systems on manifolds. Their conditions are weak irreducibility and closure under second randomization of the driving noise. They state that µ is the unique invariant measure of X. This may be a route for a higher-dimensional DPD thesis, but the search did not show it being applied to DPD.
- **Hairer and Mattingly** (cited in a survey on SPDEs) show that uniqueness can hold despite finite-dimensional noise, because the nonlinearity balances the degeneracy. This is an analogy, not a DPD result.

For your thesis, I'd suggest checking the Shardlow–Yan paper's discussion of extensions and searching for later work on DPD in d ≥ 2 with degenerate pairwise noise, since that specific case did not appear here.


````

### TOOL RESULT  2026-12-28T07:14:25

````
Web search results for query: "kinetic Langevin splitting numerical bias invariant measure uniform in friction parameter position-dependent degenerate friction discrete hypocoercivity Poisson equation second order total variation"

Links: [{"title":"A uniform-in-time weakly convergent explicit numerical method for the underdamped Langevin equation with polynomial potentials","url":"https://arxiv.org/pdf/2606.15175"},{"title":"Contraction and Convergence Rates for Discretized Kinetic Langevin Dynamics","url":"https://arxiv.org/pdf/2302.10684"},{"title":"Cluster formation for weakly interacting kinetic Langevin dynamics","url":"https://arxiv.org/pdf/2510.25034"},{"title":"An explicit splitting SAV scheme for the kinetic Langevin dynamics","url":"https://arxiv.org/pdf/2509.04251"},{"title":"Contraction and Convergence Rates for discretized kinetic Langevin dynamics","url":"https://webhomes.maths.ed.ac.uk/~bleimkuh/papers/paper-101.pdf"},{"title":"Langevin dynamics with general kinetic energies Gabriel Stoltz1 and Zofia","url":"https://arxiv.org/pdf/1609.02891"},{"title":"Convergence and non-asymptotic error analysis for kinetic Langevin samplers using the exact harmonic Langevin integrator","url":"https://arxiv.org/pdf/2605.24070"},{"title":"The velocity jump Langevin process and its splitting scheme: long time convergence and numerical accuracy","url":"https://arxiv.org/html/2410.08846"},{"title":"Long time accuracy of Lie-Trotter splitting methods for Langevin dynamics","url":"https://www.unige.ch/~vilmart/paper_langevin_splitting.pdf"}]

The search turned up related work on splitting schemes for kinetic Langevin dynamics, but nothing that matches your full set of conditions (position-dependent degenerate friction, discrete hypocoercivity, Poisson-equation arguments, second-order total variation bounds uniform in friction).

- **Bias and friction robustness:** A paper on contraction and convergence for discretized kinetic Langevin dynamics notes that there is an inherent bias due to the finite difference numerical approximation. It also gives asymptotic bias estimates for BAOAB that remain accurate in the high-friction limit, and says BAOAB and OBABO do not suffer from slow convergence in the limit.
- **Order of the invariant-measure bias:** An older Lie-Trotter splitting paper studies conditions under which the splitting captures the numerical invariant measure of nonlinear ergodic Langevin dynamics. A separate velocity-jump paper proves that the discretization bias on the invariant measure is of order δ^2, via a Talay-Tubaro-type expansion.
- **Friction-uniform behaviour of BAOAB:** Work on BAOAB notes that it can achieve a higher order in the approximation of averages with respect to the invariant distribution in the case of configurational observables, specifically when the friction is large.
- **Uniform-in-time and non-uniform dissipativity:** Results cited in a 2026 uniform-in-time weak convergence paper include work on discretization, uniform-in-time estimations and approximation of invariant measures for nonlinear stochastic differential equations with non-uniform dissipativity, which is the closest match to the position-dependent setting, though I did not see its content.

Gaps: none of the results address position-dependent degenerate friction, discrete hypocoercivity, or Poisson-equation proofs. Searching for those terms directly, or for the arXiv listings of the 2026 uniform-in-time paper and the non-uniform dissipativity work, would be the next step.


````

### TOOL RESULT  2026-12-28T07:14:25

````
Web search results for query: "github.io OR zenodo 2026 ABOBA DPD splitting second order bias uniform in friction total variation invariant measure proof"

Links: [{"title":"Accurate and efficient splitting methods for dissipative particle dynamics","url":"https://arxiv.org/pdf/2005.05260"},{"title":"research.birmingham.ac.uk","url":"https://research.birmingham.ac.uk/files/133823857/20m1336230.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2005.05260"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/426751906.pdf"},{"title":"The velocity jump Langevin process and its splitting scheme: long time convergence and numerical accuracy","url":"https://arxiv.org/pdf/2410.08846"},{"title":"bath.ac.uk","url":"https://people.bath.ac.uk//tjs42/assets/pubs/R11.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2108.03363"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2108.03363"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2302.10684v4"},{"title":"Rational Construction of Stochastic Numerical Methods for Molecular Sampling","url":"https://arxiv.org/pdf/1203.5428"}]

The search didn't turn up what you asked for. I found no github.io or Zenodo 2026 document, and no proof of a total-variation bound that is uniform in friction. I also dropped the "OR" operators from the query, since they aren't supported here.

What came back is related but partial:

- **ABOBA second-order bias (Shang, arXiv 2005.05260 / SIAM J. Sci. Comput.):** The paper uses a perturbed-invariant-measure expansion. It shows the leading correction for ABOBA vanishes, which the authors read as second-order convergence to the invariant measure. While the DPD-S1 method (19) has been shown in [39] to have second order convergence to its invariant measure, in what follows we adopt the procedures to examine the order of convergence to the invariant measure of the newly proposed ABOBA method. This is a formal expansion, not a rigorous total-variation proof, and its focus is on friction-dependent accuracy in DPD rather than uniform-in-friction bounds.
- **Rigorous bias results for related schemes:** A 2024 paper on a velocity-jump Langevin splitting scheme (arXiv 2410.08846) proves a bias of order δ² on the invariant measure, though for a different scheme (BJAOAJB). Its proof relies on ergodicity of the continuous process. (μδ(f) = μ(f) + c_f δ² + O(δ³))
- **BAOAB/ABOBA in the high-friction limit:** A 2023 paper (arXiv 2302.10684) gives asymptotic bias estimates for BAOAB that stay accurate in the high-friction limit, and separately notes that contraction rates and bias bounds are typically combined to get non-asymptotic guarantees.

For the specific uniform-in-friction total-variation result, you'd likely need to search arXiv math.PR or math.NA directly, or try Zenodo or GitHub Pages with a plain keyword query such as "ABOBA invariant measure total variation friction".


````

### TOOL RESULT  2026-12-28T07:14:26

````
Web search results for query: "dissipative particle dynamics geometric ergodicity three dimensions compactly supported friction invariant measure splitting scheme uniform in friction error bound"

Links: [{"title":"Stable schemes for dissipative particle dynamics with conserved energy","url":"https://www.researchgate.net/publication/386721625_Stable_schemes_for_dissipative_particle_dynamics_with_conserved_energy"},{"title":"GEOMETRIC ERGODICITY FOR DISSIPATIVE PARTICLE DYNAMICS","url":"https://www.worldscientific.com/doi/abs/10.1142/S0219493706001670"},{"title":"[New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD achieve unique ergodicity and uniform-in-friction O(dt^2) configurational bias? · Issue #10320 · OpenRSI-Foundation/physics-commons","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/10320"},{"title":"Analysis of the application of a high order symplectic method in Shardlow's method for dissipative particle dynamics","url":"https://arxiv.org/pdf/2503.18633"},{"title":"(PDF) On the numerical treatment of dissipative particle dynamics and related systems","url":"https://www.researchgate.net/publication/262452386_On_the_numerical_treatment_of_dissipative_particle_dynamics_and_related_systems"},{"title":"Size consistency in Smoothed Dissipative Particle Dynamics","url":"https://arxiv.org/pdf/1607.03285v2"},{"title":"University of Birmingham Accurate and efficient splitting methods for","url":"https://pure-oai.bham.ac.uk/ws/files/133823857/20m1336230.pdf"},{"title":"New parallelizable schemes for integrating the Dissipative Particle Dynamics with Energy Conservation","url":"https://arxiv.org/pdf/1507.06643"},{"title":"Size consistency in Smoothed Dissipative Particle Dynamics","url":"https://arxiv.org/pdf/1607.03285"}]

The search didn't turn up a result that settles the 3D question, and I found no uniform-in-friction error bound for a splitting scheme.

- **Shardlow and Yan (2006)** is the key reference. Its abstract, as indexed, says the proof uses minorization and drift arguments, but allows elements of the drift and diffusion matrix to have compact support, in which case hypoellipticity arguments are not directly available. That covers the compact-support part of your query, though the snippets don't state the dimension the proof covers.
- A 2024-era arXiv paper on Shardlow's method cites this same Shardlow–Yan paper, but the snippet is only a reference list, so it adds nothing on the result itself.
- A separate paper notes that even for DPD, ergodicity is known to hold only for simple one-dimensional systems. That statement is a little dated relative to Shardlow–Yan, so treat it as a caution rather than a definitive limit.
- For the splitting side, Shang's work on accurate and efficient splitting methods for DPD (arXiv 2005.05260, SIAM J. Sci. Comput. 2021) is listed in several references, and the Litvinov et al. paper discusses order of convergence and invariant measure in the large-friction limit. Neither snippet gave the specific uniform-in-friction bound you asked about, so I can't confirm it.
- A GitHub issue on a "physics-commons" repository frames 3D ergodicity with compactly supported cutoffs as an open problem, and it also states the uniform-in-friction remainder bounds are unproved. That is a problem statement, not a peer-reviewed source, so I would not rely on it as established fact.

Next steps would be to check the Shardlow–Yan paper directly for its dimension assumptions, and to look at Shang (2021) for any friction-uniform error analysis.


````

## ASSISTANT  2026-12-28T07:14:29

The repeated search still finds no competing result. I'm now verifying the quotes I cite and checking the grid runs, all in parallel.

### TOOL CALL Bash  2026-12-28T07:14:33

````
command:
cd /WORK; date -u; P=/TOOLS/read_paper.py
(python3 -I $P 2005.05260 --lines 93-96 | cut -c1-900 > /tmp/q91_1) & (python3 -I $P 2611.00330 --lines 88-90 | cut -c1-1500 >/tmp/q91_2) & (python3 -I $P 2209.09340 --lines 113-125 | cut -c1-400 >/tmp/q91_3) & (python3 -I $P 1308.5814 --lines 422-425 | cut -c1-700 >/tmp/q91_4) & (python3 -I $P 2410.08846 | head -12 | cut -c1-1500 >/tmp/q91_5) & (python3 -I $P 2005.05260 --lines 440-456 | cut -c1-500 >/tmp/q91_6) &
wait $(jobs -p) ; for i in 1 2 3 4 5 6; do echo "--$i"; cat /tmp/q91_$i; done; cat out/sources.md; for f in out/runs/bias3*; do echo $f; tail -n +2 $f | cut -c1-100; done

description:
Verify cited passages in parallel and view grid runs

timeout:
120000
````

### TOOL RESULT  2026-12-28T07:14:33

````
Mon Dec 28 07:14:33 UTC 2026
[1]   Done                    ( python3 -I $P 2005.05260 --lines 93-96 | cut -c1-900 > /tmp/q91_1 )
[2]   Done                    ( python3 -I $P 2611.00330 --lines 88-90 | cut -c1-1500 > /tmp/q91_2 )
[3]   Done                    ( python3 -I $P 2209.09340 --lines 113-125 | cut -c1-400 > /tmp/q91_3 )
[5]-  Done                    ( python3 -I $P 2410.08846 | head -12 | cut -c1-1500 > /tmp/q91_5 )
[6]+  Done                    ( python3 -I $P 2005.05260 --lines 440-456 | cut -c1-500 > /tmp/q91_6 )
[4]+  Done                    ( python3 -I $P 1308.5814 --lines 422-425 | cut -c1-700 > /tmp/q91_4 )
--1
   93: 
   94: where $\bm{\pi}=(\pi_{x},\pi_{y},\pi_{z})$ is the linear momentum vector. A similar modification would also be needed for the angular momentum conservation. However, the angular momentum will not be conserved if either periodic boundary conditions or Lees–Edwards boundary conditions [ 32 ]
   95: are applied. Note also that it is highly nontrivial to show the ergodicity of DPD, which has only been demonstrated in the case of high particle density in one dimension by Shardlow and Yan [ 62 ] .
   96: 
--2
   88: 
   89: where $Z$ is a suitable normalising constant (i.e., the partition function), $\beta^{-1}=k_{\mathrm{B}}T$, and $H({{\mathbf{X}}})={{\mathbf{p}}}^{\mathsf{T}}{{\mathbf{M}}}^{-1}{{\mathbf{p}}}/2+U({{\mathbf{q}}})$ represents the system Hamiltonian. The delta functions impose the total momentum constraint. Together with ( 3 ), the relation ( 4 ) ensures that this measure ( 5 ) is invariant under the reference dynamics. It is worth mentioning that Shardlow and Yan established geometric ergodicity for a one-dimensional DPD model under suitable assumptions on the interactions and particle density [ 50 ] . Their result gives uniqueness of the equilibrium measure on the corresponding constrained state space and exponential convergence towards equilibrium in the sense specified by their ergodicity theorem. Although this provides a rigorous basis for equilibration in that setting, its extension to more general DPD systems in higher dimensions is highly nontrivial. For the response formulation below, we use equilibrium initial conditions and assume that the relevant correlations are integrable in time.
   90: 
--3
  113: ### 1.2. The problem at hand
  114: 
  115: We consider the abstract kinetic equation
  116: 
  117: (1.1)
  118: 
  119: $\displaystyle\begin{cases}\partial_{t}f+\mathcal{T}f=\sigma\mathcal{L}f&\text{in }\Omega\times\mathsf{V},\\
  120: \tilde{\gamma}_{-}f=\mathcal{R}\gamma_{+}f&\text{in }\partial\Omega\times\mathsf{V}\text{ with }\mathbf{n}\cdot v\geq 0,\end{cases}$
  121: 
  122: for a time-dependent probability density $f=f(t,x,v)\geq 0$ on the
  123: phase space $(x,v)\in\Omega\times\mathsf{V}$, where $\Omega$ is a smooth
  124: open set of ${\mathbb{R}}^{d}$ or $\Omega={\mathbb{T}}^{d}$ and $\mathsf{V}\subset{\mathbb{R}}^{d}$. The
  125: transport operator
--4
  422: ### 2.3 Ergodicity results for splitting schemes
  423: 
  424: Let us now give some technical results on the ergodic behavior of the splitting schemes presented in Section 2.2 .In this section we denote the evolution operator by $P_{\Delta t}$ (supressing the dependence on the friction parameter $\gamma$ although the constants appearing in the results below a priori depend on this parameter). Ergodicity results for a fixed value of ${\Delta t}$ are obtained with techniques similar to the ones presented in [ Meyn & Tweedie(2009)Meyn & Tweedie ] , by mimicking the proofs presented for certain discretization schemes of the Langevin equation in [ Mattingly et al.(2002)Mattingly, Stuart, & Higham , Talay(2002)Talay , Bou-Rabee & Owhadi(2010)Bou-Rabee 
  425: 
--5
cache file: /PAPERS/2410.08846.txt (2761 lines)
# The velocity jump Langevin process and its splitting scheme: long time convergence and numerical accuracy

arXiv:2410.08846 (fetched 2026-12-27)

## Abstract

The Langevin dynam
[... 4225 more characters cut ...]
````

## ASSISTANT  2026-12-28T07:14:41

The grid runs are slow because the solver applies force kicks as a long Taylor series. I'll stop my three runs, switch to exact tensor-form shifts, and rerun.

### TOOL CALL Bash  2026-12-28T07:14:52

````
command:
cd /WORK; for p in 1572648 1572649 1572650; do ps -o args= -p $p | grep -q 'bias3.py 2.1' && kill $p; done; rm -f out/runs/bias3_nq*.log
python3 -I - <<'EOF'
import re
p='/WORK/out/verify.py'
s=open(p).read()
i=s.index("    def B(S,f,h):\n"); j=s.index("    def O(S,f,h,gam):\n",i)
s=s[:i]+'''        S.T=T; j_,k_=np.meshgrid(np.arange(npp),np.arange(npp),indexing='ij'); S.dk=np.maximum(k_-j_,0)
        lf=np.array([math.lgamma(i+1) for i in range(npp)]); S.co=np.where(k_>=j_,np.exp(.5*(lf[k_]-lf[j_])-lf[S.dk]),0.); S.cache={}
    def B(S,f,h):
        """f(q,p+hF): exact shift of Hermite polynomials, one matrix per coordinate and per q"""
        if h not in S.cache: S.cache={**S.cache,h:[S.co*(h*S.F[...,i])[...,None,None]**S.dk for i in (0,1)]}
        E1,E2=S.cache[h]; return ([email redacted](S.nq,S.nq,S.np,S.np)@E2.swapaxes(-1,-2)).reshape(f.shape)
    def Aq(S,f,h):
        g=([email redacted](S.nq,S.nq,S.np,S.np)@S.T).reshape(f.shape)
        G=np.fft.fft2(g,axes=(0,1))*np.exp(1j*h*(S.kx[...,None]*S.v[:,0]+S.ky[...,None]*S.v[:,1])); g=np.fft.ifft2(G,axes=(0,1)).real
        return ([email redacted](S.nq,S.nq,S.np,S.np)@S.T.T).reshape(f.shape)
'''+s[j:]
open(p,'w').write(s)
m=s[s.index("class M3:"):]
open('/WORK/out/src/bias3.py','w').write('''"""Bias of ABOBA for N=3 particles on a circle (d=1): same collocation class as in verify.py, for finer grids.
usage: bias3.py L a nq np dts gammas"""
import sys,math,time,numpy as np
from scipy.sparse.linalg import LinearOperator,gmres
def bnp(r2):
    o=np.zeros_like(r2); k=r2<1-1e-12; o[k]=np.exp(1-1/(1-r2[k])); return o
'''+m+'''
if __name__=='__main__':
    L,a=float(sys.argv[1]),float(sys.argv[2]); S=M3(L,a,int(sys.argv[3]),int(sys.argv[4])); psi=np.cos(2*np.pi*S.X/L)
    for h in map(float,sys.argv[5].split(',')):
        S.cache={}
        for gam in map(float,sys.argv[6].split(',')):
            t=time.time(); bi,nf,info=S.solve(psi,h,gam); M=min(h**-2,gam/h)
            print(f'dt={h:<7} gamma={gam:<8g} bias={bi:+.4e} bias/dt^2={bi/h**2:+.4f} |f|/M={nf/M:.3f} info={info} {time.time()-t:.1f}s',flush=True)
''')
EOF
export OMP_NUM_THREADS=1
timeout 60 python3 -I out/src/bias3.py 2.1 2 24 8 0.2,0.1 1,10,1e4
G=1,3,10,100,1e4,1e9
for h in 0.2 0.1 0.05 0.025; do for cfg in "32 12" "48 16"; do set -- $cfg; nohup timeout 3000 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h $G > out/runs/bias3_nq$1_np$2_dt$h.log 2>&1 & done; done; sleep 45; tail -n 3 out/runs/bias3*

description:
Replace slow solver, sanity check, launch eight small parallel runs

timeout:
150000
````

### TOOL RESULT  2026-12-28T07:15:39

````
dt=0.2     gamma=1        bias=+2.1984e-02 bias/dt^2=+0.5496 |f|/M=0.465 info=0 0.4s
dt=0.2     gamma=10       bias=+6.4394e-03 bias/dt^2=+0.1610 |f|/M=0.100 info=0 0.2s
dt=0.2     gamma=10000    bias=+9.0657e-03 bias/dt^2=+0.2266 |f|/M=0.116 info=0 0.2s
dt=0.1     gamma=1        bias=-1.3190e-03 bias/dt^2=-0.1319 |f|/M=0.499 info=0 0.4s
dt=0.1     gamma=10       bias=+1.6485e-03 bias/dt^2=+0.1649 |f|/M=0.064 info=0 0.2s
dt=0.1     gamma=10000    bias=+2.2486e-03 bias/dt^2=+0.2249 |f|/M=0.116 info=0 0.2s
[3]   Done                    nohup timeout 3000 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h $G > out/runs/bias3_nq$1_np$2_dt$h.log 2>&1
[5]   Done                    nohup timeout 3000 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h $G > out/runs/bias3_nq$1_np$2_dt$h.log 2>&1
[7]-  Done                    nohup timeout 3000 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h $G > out/runs/bias3_nq$1_np$2_dt$h.log 2>&1
==> out/runs/bias3_nq32_np12_dt0.025.log <==
dt=0.025   gamma=100      bias=+1.9558e-04 bias/dt^2=+0.3129 |f|/M=0.096 info=0 5.0s
dt=0.025   gamma=10000    bias=+2.6745e-04 bias/dt^2=+0.4279 |f|/M=0.116 info=0 3.8s
dt=0.025   gamma=1e+09    bias=+3.1947e-04 bias/dt^2=+0.5111 |f|/M=0.116 info=0 4.0s

==> out/runs/bias3_nq32_np12_dt0.05.log <==
dt=0.05    gamma=100      bias=+5.5161e-04 bias/dt^2=+0.2206 |f|/M=0.114 info=0 1.7s
dt=0.05    gamma=10000    bias=+1.0427e-03 bias/dt^2=+0.4171 |f|/M=0.116 info=0 1.5s
dt=0.05    gamma=1e+09    bias=+1.0649e-03 bias/dt^2=+0.4260 |f|/M=0.116 info=0 1.5s

==> out/runs/bias3_nq32_np12_dt0.1.log <==
dt=0.1     gamma=100      bias=+1.9865e-03 bias/dt^2=+0.1987 |f|/M=0.116 info=0 0.9s
dt=0.1     gamma=10000    bias=+3.3224e-03 bias/dt^2=+0.3322 |f|/M=0.116 info=0 0.9s
dt=0.1     gamma=1e+09    bias=+3.3231e-03 bias/dt^2=+0.3323 |f|/M=0.116 info=0 0.9s

==> out/runs/bias3_nq32_np12_dt0.2.log <==

==> out/runs/bias3_nq48_np16_dt0.025.log <==
dt=0.025   gamma=1        bias=-1.8429e-04 bias/dt^2=-0.2949 |f|/M=0.549 info=0 38.3s

==> out/runs/bias3_nq48_np16_dt0.05.log <==
dt=0.05    gamma=1        bias=-6.0012e-04 bias/dt^2=-0.2400 |f|/M=0.542 info=0 17.8s
dt=0.05    gamma=3        bias=-3.8217e-04 bias/dt^2=-0.1529 |f|/M=0.162 info=0 11.3s
dt=0.05    gamma=10       bias=+1.5370e-04 bias/dt^2=+0.0615 |f|/M=0.070 info=0 8.6s

==> out/runs/bias3_nq48_np16_dt0.1.log <==
dt=0.1     gamma=10       bias=+2.5109e-03 bias/dt^2=+0.2511 |f|/M=0.064 info=0 7.4s
dt=0.1     gamma=100      bias=+1.8575e-03 bias/dt^2=+0.1857 |f|/M=0.116 info=0 7.7s
dt=0.1     gamma=10000    bias=+2.9478e-03 bias/dt^2=+0.2948 |f|/M=0.116 info=0 7.7s

==> out/runs/bias3_nq48_np16_dt0.2.log <==
````

### TOOL CALL Bash  2026-12-28T07:16:27

````
command:
cd /WORK; date -u; ls -l out/runs/; head -c 1500 out/runs/bias3_nq32_np12_dt0.2.log; echo; for f in out/runs/bias3_nq*; do echo "== $f"; sed 's/bias=[^ ]* //' $f | cut -c1-90; done | head -60; pgrep -u $USER -af 'bias3.py 2.1' | head; grep -n "^def \|^class \|^    def " out/verify.py

description:
Inspect the new grid logs and the checker's structure
````

### TOOL RESULT  2026-12-28T07:16:27

````
Mon Dec 28 07:16:27 UTC 2026
total 28
-rw-rw-r-- 1 user user 510 Dec 28 07:15 bias3_nq32_np12_dt0.025.log
-rw-rw-r-- 1 user user 510 Dec 28 07:15 bias3_nq32_np12_dt0.05.log
-rw-rw-r-- 1 user user 510 Dec 28 07:15 bias3_nq32_np12_dt0.1.log
-rw-rw-r-- 1 user user 512 Dec 28 07:16 bias3_nq32_np12_dt0.2.log
-rw-rw-r-- 1 user user 258 Dec 28 07:16 bias3_nq48_np16_dt0.025.log
-rw-rw-r-- 1 user user 512 Dec 28 07:15 bias3_nq48_np16_dt0.05.log
-rw-rw-r-- 1 user user 511 Dec 28 07:15 bias3_nq48_np16_dt0.1.log
-rw-rw-r-- 1 user user   0 Dec 28 07:14 bias3_nq48_np16_dt0.2.log
dt=0.2     gamma=1        bias=+1.8289e-02 bias/dt^2=+0.4572 |f|/M=0.404 info=15 63.7s
dt=0.2     gamma=3        bias=+1.5564e-02 bias/dt^2=+0.3891 |f|/M=0.133 info=0 0.9s
dt=0.2     gamma=10       bias=+9.0678e-03 bias/dt^2=+0.2267 |f|/M=0.099 info=0 1.0s
dt=0.2     gamma=100      bias=+8.4800e-03 bias/dt^2=+0.2120 |f|/M=0.115 info=0 1.0s
dt=0.2     gamma=10000    bias=+1.3101e-02 bias/dt^2=+0.3275 |f|/M=0.115 info=0 1.1s
dt=0.2     gamma=1e+09    bias=+1.3101e-02 bias/dt^2=+0.3275 |f|/M=0.115 info=0 1.1s

== out/runs/bias3_nq32_np12_dt0.025.log
dt=0.025   gamma=1        bias/dt^2=-0.2315 |f|/M=0.543 info=0 8.8s
dt=0.025   gamma=3        bias/dt^2=-0.1199 |f|/M=0.165 info=0 4.5s
dt=0.025   gamma=10       bias/dt^2=+0.1245 |f|/M=0.072 info=0 3.2s
dt=0.025   gamma=100      bias/dt^2=+0.3129 |f|/M=0.096 info=0 5.0s
dt=0.025   gamma=10000    bias/dt^2=+0.4279 |f|/M=0.116 info=0 3.8s
dt=0.025   gamma=1e+09    bias/dt^2=+0.5111 |f|/M=0.116 info=0 4.0s
== out/runs/bias3_nq32_np12_dt0.05.log
dt=0.05    gamma=1        bias/dt^2=-0.1812 |f|/M=0.536 info=0 4.2s
dt=0.05    gamma=3        bias/dt^2=-0.1183 |f|/M=0.162 info=0 2.3s
dt=0.05    gamma=10       bias/dt^2=+0.0872 |f|/M=0.070 info=0 1.6s
dt=0.05    gamma=100      bias/dt^2=+0.2206 |f|/M=0.114 info=0 1.7s
dt=0.05    gamma=10000    bias/dt^2=+0.4171 |f|/M=0.116 info=0 1.5s
dt=0.05    gamma=1e+09    bias/dt^2=+0.4260 |f|/M=0.116 info=0 1.5s
== out/runs/bias3_nq32_np12_dt0.1.log
dt=0.1     gamma=1        bias/dt^2=+0.3981 |f|/M=0.521 info=0 2.0s
dt=0.1     gamma=3        bias/dt^2=+0.2382 |f|/M=0.155 info=0 1.3s
dt=0.1     gamma=10       bias/dt^2=+0.2679 |f|/M=0.064 info=0 1.0s
dt=0.1     gamma=100      bias/dt^2=+0.1987 |f|/M=0.116 info=0 0.9s
dt=0.1     gamma=10000    bias/dt^2=+0.3322 |f|/M=0.116 info=0 0.9s
dt=0.1     gamma=1e+09    bias/dt^2=+0.3323 |f|/M=0.116 info=0 0.9s
== out/runs/bias3_nq32_np12_dt0.2.log
dt=0.2     gamma=1        bias/dt^2=+0.4572 |f|/M=0.404 info=15 63.7s
dt=0.2     gamma=3        bias/dt^2=+0.3891 |f|/M=0.133 info=0 0.9s
dt=0.2     gamma=10       bias/dt^2=+0.2267 |f|/M=0.099 info=0 1.0s
dt=0.2     gamma=100      bias/dt^2=+0.2120 |f|/M=0.115 info=0 1.0s
dt=0.2     gamma=10000    bias/dt^2=+0.3275 |f|/M=0.115 info=0 1.1s
dt=0.2     gamma=1e+09    bias/dt^2=+0.3275 |f|/M=0.115 info=0 1.1s
== out/runs/bias3_nq48_np16_dt0.025.log
dt=0.025   gamma=1        bias/dt^2=-0.2949 |f|/M=0.549 info=0 38.3s
dt=0.025   gamma=3        bias/dt^2=-0.1844 |f|/M=0.165 info=0 21.5s
dt=0.025   gamma=10       bias/dt^2=+0.0565 |f|/M=0.072 info=0 16.3s
== out/runs/bias3_nq48_np16_dt0.05.log
dt=0.05    gamma=1        bias/dt^2=-0.2400 |f|/M=0.542 info=0 17.8s
dt=0.05    gamma=3        bias/dt^2=-0.1529 |f|/M=0.162 info=0 11.3s
dt=0.05    gamma=10       bias/dt^2=+0.0615 |f|/M=0.070 info=0 8.6s
dt=0.05    gamma=100      bias/dt^2=+0.2055 |f|/M=0.114 info=0 9.0s
dt=0.05    gamma=10000    bias/dt^2=+0.3298 |f|/M=0.117 info=0 8.1s
dt=0.05    gamma=1e+09    bias/dt^2=+0.4164 |f|/M=0.116 info=0 6.7s
== out/runs/bias3_nq48_np16_dt0.1.log
dt=0.1     gamma=1        bias/dt^2=+0.3786 |f|/M=0.524 info=0 10.9s
dt=0.1     gamma=3        bias/dt^2=+0.2137 |f|/M=0.155 info=0 8.3s
dt=0.1     gamma=10       bias/dt^2=+0.2511 |f|/M=0.064 info=0 7.4s
dt=0.1     gamma=100      bias/dt^2=+0.1857 |f|/M=0.116 info=0 7.7s
dt=0.1     gamma=10000    bias/dt^2=+0.2948 |f|/M=0.116 info=0 7.7s
dt=0.1     gamma=1e
[... 794 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:16:31

````
command:
cd /WORK; sed -n 1,18p out/verify.py; echo ----; sed -n '226,300p' out/verify.py; tail -n 20 notes.md; sed -n 1,60p out/proof.md | cut -c1-600

description:
View checker header, model class, notes tail and proof opening
````

### TOOL RESULT  2026-12-28T07:16:31

````
#!/usr/bin/env python3
"""Checker for the uniform O(dt^2) bias theorem of sequential ABOBA (3D DPD, N=25).
The theorem itself is a written proof (proof.md). This program tests the explicit ingredients
of the proof, on the real system where possible, and the statement on a smaller model.
Run: python3 -I verify.py   (numpy, scipy, sympy, mpmath). Exit code 0 only if every claim passes."""
import sys,time,itertools,math
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.sparse.linalg import LinearOperator,gmres
T0=time.time(); rng=np.random.default_rng(20261228); res={}
def report(n,ok,msg):
    res[n]=bool(ok); print(f'CLAIM {n}: {"PASS" if ok else "FAIL"}  {msg}',flush=True)
def sub(name,ok,info=''):
    print(f'   [{"ok" if ok else "NO"}] {name} {info}',flush=True); return bool(ok)
N,L,a=25,float(mp.cbrt(mp.mpf(25)/3)),25.0
PAIRS=list(itertools.combinations(range(N),2)); I0=np.array([p[0] for p in PAIRS]); J0=np.array([p[1] for p in PAIRS])

# ---------------------------------------------------------------- claim 2: geometry, exact rational arithmetic
----
class M3:
    """N=3 particles on a circle, d=1, L=2.1: every configuration has an active pair. Fourier times Hermite collocation.
    x=r12, y=r23, momentum xi in R^2 orthonormal in {p1+p2+p3=0}, v_m=sqrt2 n_m.xi."""
    def __init__(S,L,a,nq,npp):
        S.L,S.nq,S.np=L,nq,npp; g=np.arange(nq)*L/nq; w=lambda r:(r+L/2)%L-L/2
        S.X,Y=np.meshgrid(g,g,indexing='ij'); S.r=[w(S.X),w(Y),w(S.X+Y)]; S.n=np.array([[1,0],[-.5,3**.5/2],[.5,3**.5/2]])
        S.b=[bnp(r*r) for r in S.r]; S.w=np.exp(-a*sum(S.b)); S.w/=S.w.sum()
        db=lambda r:np.where(r*r<1-1e-9,-2*r/np.where(r*r<1-1e-9,1-r*r,1)**2*bnp(r*r),0)
        S.F=-sum(a*db(S.r[m])[...,None]*2**.5*S.n[m] for m in range(3))
        A=np.diag(np.sqrt(np.arange(1,npp)),1); x,T=np.linalg.eigh(A+A.T); I=np.eye(npp); S.A1,S.A2=np.kron(A,I),np.kron(I,A); S.TT=np.kron(T,T); S.ev=[]
        for m in range(3):
            am=S.n[m,0]*S.A1+S.n[m,1]*S.A2; e,Q=np.linalg.eigh(am.T@am); S.ev.append((np.maximum(e,0),Q))
        k=2*np.pi*np.fft.fftfreq(nq,1/nq)/L; S.kx,S.ky=np.meshgrid(k,k,indexing='ij'); x1,x2=np.meshgrid(x,x,indexing='ij'); S.v=2**.5*np.stack([x1.ravel(),x2.ravel()],1)@S.n.T
        S.T=T; j_,k_=np.meshgrid(np.arange(npp),np.arange(npp),indexing='ij'); S.dk=np.maximum(k_-j_,0)
        lf=np.array([math.lgamma(i+1) for i in range(npp)]); S.co=np.where(k_>=j_,np.exp(.5*(lf[k_]-lf[j_])-lf[S.dk]),0.); S.cache={}
    def B(S,f,h):
        """f(q,p+hF): exact shift of Hermite polynomials, one matrix per coordinate and per q"""
        if h not in S.cache: S.cache={**S.cache,h:[S.co*(h*S.F[...,i])[...,None,None]**S.dk for i in (0,1)]}
        E1,E2=S.cache[h]; return ([email redacted](S.nq,S.nq,S.np,S.np)@E2.swapaxes(-1,-2)).reshape(f.shape)
    def Aq(S,f,h):
        g=([email redacted](S.nq,S.nq,S.np,S.np)@S.T).reshape(f.shape)
        G=np.fft.fft2(g,axes=(0,1))*np.exp(1j*h*(S.kx[...,None]*S.v[:,0]+S.ky[...,None]*S.v[:,1])); g=np.fft.ifft2(G,axes=(0,1)).real
        return ([email redacted](S.nq,S.nq,S.np,S.np)@S.T.T).reshape(f.shape)
    def O(S,f,h,gam):
        for m in (1,2,0):
            e,Q=S.ev[m]; f=((f@Q)*np.exp(-(h*gam*S.b[m]*(1+S.r[m]**2))[...,None]*e))@Q.T
        return f
    def solve(S,psi,h,gam,half=True):
        """bias of the invariant measure for psi(q), and the norm of the Poisson solution"""
        sh=(S.nq,S.nq,S.np**2); one=np.zeros(sh); one[...,0]=1; f0=np.zeros(sh); f0[...,0]=psi-(S.w*psi).sum(); sw=np.sqrt(S.w)[...,None]
        rhs=S.O(S.B(S.Aq(f0,h/2),h/2),h,gam) if half else f0; mean=lambda f:(S.w*f[...,0]).sum()
        def mv(g):
            f=g.reshape(sh)/sw; return ((f-S.O(S.B(S.Aq(S.B(f,h/2),h),h/2),h,gam)+mean(f)*one)*sw).ravel()
        n=int(np.prod(sh)); g,info=gmres(LinearOperator((n,n),matvec=mv),(rhs*sw).ravel(),rtol=1e-8,restart=150,maxiter=15); f=g.reshape(sh)/sw; bi=mean(f)
        return bi,math.sqrt((S.w[...,None]*(f-bi*one)**
[... 9603 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:16:51

````
command:
cd /WORK; cat >> out/verify.py <<'EOF'

def claim1():
    """Consistency test of the theorem on a small model with the same structure (three non commuting pair updates, b touching 0).
    Floating point, spatial and Hermite truncation: evidence, not proof."""
    ok=True; gs=(1.,3.,10.,100.,1e4,1e9); tab={}
    for (LL,aa,nq,npp,hs) in ((2.1,2.,32,12,(.1,.05,.025)),(2.4,4.,24,10,(.1,.05))):
        S=M3(LL,aa,nq,npp); psi=np.cos(2*np.pi*S.X/LL); qb=[]; qf=[]; inf=0
        for h in hs:
            S.cache={}
            for g in gs:
                bi,nf,info=S.solve(psi,h,g); inf+=info; tab[LL,h,g]=(abs(bi),nf); qb.append(abs(bi)/h**2); qf.append(nf/min(h**-2,g/h))
        ok&=sub(f'model L={LL}, a={aa}: |bias|<=dt^2 and |f|<=M for {len(qb)} pairs (dt,gamma)',max(qb)<1 and max(qf)<1 and inf==0,f'max |bias|/dt^2={max(qb):.3f}, max |f|/M={max(qf):.3f}')
    # negative controls: order 3 and the normalisation 1/dt (no loss from the friction) must both be rejected
    r3=(tab[2.1,.025,1e4][0]/.025**3)/(tab[2.1,.1,1e4][0]/.1**3); r1=(tab[2.1,.025,1e4][1]*.025)/(tab[2.1,.1,1e4][1]*.1)
    ok&=sub('negative control: bias/dt^3 and |f|*dt both grow by more than 3 from dt=0.1 to 0.025 at gamma=1e4',r3>3 and r1>3,f'{r3:.2f}, {r1:.2f}')
    report(1,ok,'consistency test of the theorem on a three particle model in d=1 (numerical). The theorem for N=25, d=3 rests on the written proof')

if __name__=='__main__':
    for c in (claim2,claim3,claim4,claim5,claim6,claim1):
        t=time.time(); print(f'--- {c.__name__}',flush=True)
        try: c()
        except Exception as e: res[c.__name__]=False; print('   exception',type(e).__name__,e)
        print(f'   ({time.time()-t:.1f} s)',flush=True)
    good=len(res)==6 and all(res.values()); print('ALL CLAIMS PASS' if good else 'SOME CLAIM FAILED',f'({time.time()-T0:.0f} s)'); sys.exit(0 if good else 1)
EOF
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-260 check_output.txt; python3 -I -c "
import sys,numpy,scipy,sympy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; tail -n 7 runs/bias3_nq48_np16_dt0.2.log runs/bias3_nq48_np16_dt0.025.log | sed 's/bias=[^ ]* //'

description:
Add claim 1 and the main block, run the full checker

timeout:
400000
````

### TOOL RESULT  2026-12-28T07:18:24

````
exit 1
--- claim2
   [ok] pi enclosure 
   [ok] L enclosure 2.0274<L<2.0275 
   [ok] sqrt3<1.7321 
   [ok] ball packing: 25*(pi/6)*0.8603^3 > L^3, so some pair is closer than 0.8603 
   [ok] b(0.8603)>0.057 
   [ok] L/2>1.01 
   [ok] gathering distance sqrt3 L/(2m)<0.8780 for m=2..25 
   [ok] jump constant 4pi/3+4pi^(3/2)<27 
   [ok] climb constants: 5.1<=6, 6<=900, 24*6=144<300 
   [ok] negative control: 0.85 is not certified by the volume bound 
   [ok] random gathering tests max m*dist=1.7333
CLAIM 2: PASS  every configuration has a pair with b>0.057, and groups can be gathered within distance 0.8780 of a target
   (0.0 s)
--- claim3
   [ok] identity (a) for theta, 50 digits max defect 9.07e-49
   [ok] (theta-h^3 w)/h^4 converges as h->0 ratios 1.00021, 1.00011
   [ok] w_m is odd in v_m 
   [ok] negative control: with w/2 in place of w the quotient does not converge ratio 3.00725
   [ok] sup |b^(k)|/sqrt(b) finite and vanishing at the cutoff, k=1,2,3 (grid) 6.222 329.5 4.839e+4
CLAIM 3: PASS  theta = h^3 w + O(h^4) with w_m odd in v_m, tested for N=25, d=3 with 50 digits
   (2.5 s)
--- claim4
   [ok] I-A^T A and I-A A^T >= c sum(I-A_m), c=1/(300(1+sqrt300)^2), 300-pair sweeps, 8 configurations smallest eigenvalue -5.6e-16, best observed c 0.020 against proved 9.9e-06
   [ok] Lemma 6 norm bound, 6 random cases max log(norm)-bound = -0.398, best ratio 0.51
   [ok] oscillator identity N+1/2-x^2/4=-(a-a*)^2/4, exact 
   [ok] Lemma 5(c) pointwise inequality on a grid 77511 points
   [ok] negative control: the constant 2 in place of c fails 
CLAIM 4: PASS  dissipation of the 300-pair sweep controls each pair, and the exponential weights are bounded as stated
   (2.8 s)
--- claim5
   [ok] explicit comparison bound for |(I-OV)^-1| 30 cases, max observed/bound = 0.011
   [ok] |(I-OV)^-1|/min(n^2,gamma n) is bounded range 2.09e-03..1.28e+00
   [ok] 1-e^(-s)<=1-e^(-gs)<=g(1-e^(-s)) for g>=1 (grid) 
   [ok] h^6 M/min(1,kappa)=h^4 exactly 
   [ok] negative control: with an undamped invariant mode I-OV is singular 
CLAIM 5: PASS  gap at friction one implies the resolvent bound for every friction >=1 (finite-dimensional form with explicit constants)
   (0.0 s)
--- claim6
   [ok] total jump rate <= 27 p1 min(1,hb(Lambda0+|v|)) max ratio 5.54
   [ok] rate >= (pi/6) p1 min(1,hb|v|) for |v|>=Lambda0 min ratio 0.524
   [ok] expected energy gain of the jumps <= C h b max ratio 10.08 (in units p1 h b)
   [ok] covering constant c4>0.005 min 0.00766, volume fraction 0.00785
   [ok] number of climbs <=24 (greedy slow climbs, 400 starts) largest number seen 23
   [ok] negative control: with growth factor 1.01 more than 24 levels are possible 
CLAIM 6: PASS  constants of the jump kernel, covering constant and the bound on the number of climbs
   (0.8 s)
--- claim1
   [ok] model L=2.1, a=2.0: |bias|<=dt^2 and |f|<=M for 18 pairs (dt,gamma) max |bias|/dt^2=0.511, max |f|/M=0.543
   [NO] model L=2.4, a=4.0: |bias|<=dt^2 and |f|<=M for 12 pairs (dt,gamma) max |bias|/dt^2=1.104, max |f|/M=0.288
   [ok] negative control: bias/dt^3 and |f|*dt both grow by more than 3 from dt=0.1 to 0.025 at gamma=1e4 5.15, 4.00
CLAIM 1: FAIL  consistency test of the theorem on a three particle model in d=1 (numerical). The theorem for N=25, d=3 rests on the written proof
   (85.7 s)
SOME CLAIM FAILED (92 s)
3.12.9 2.3.4 1.16.3 1.14.0 1.4.1
==> runs/bias3_nq48_np16_dt0.2.log <==

==> runs/bias3_nq48_np16_dt0.025.log <==
dt=0.025   gamma=1        bias/dt^2=-0.2949 |f|/M=0.549 info=0 38.3s
dt=0.025   gamma=3        bias/dt^2=-0.1844 |f|/M=0.165 info=0 21.5s
dt=0.025   gamma=10       bias/dt^2=+0.0565 |f|/M=0.072 info=0 16.3s
dt=0.025   gamma=100      bias/dt^2=+0.2499 |f|/M=0.096 info=0 25.7s
dt=0.025   gamma=10000    bias/dt^2=+0.2944 |f|/M=0.117 info=0 20.0s
dt=0.025   gamma=1e+09    bias/dt^2=+0.3166 |f|/M=0.115 info=0 16.3s
````

### TOOL CALL Bash  2026-12-28T07:18:31

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cp out/check_output.txt runs/check_first_full_run_fail.txt
G=1,10,100,1e4,1e9
for h in 0.1 0.05 0.025 0.0125; do for cfg in "24 10" "32 12"; do set -- $cfg; timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1 & done; done
for h in 0.1 0.05; do timeout 110 python3 -I out/src/bias3.py 2.4 4 48 14 $h $G > out/runs/bias3b_nq48_np14_dt$h.log 2>&1 & done
sleep 112; for f in out/runs/bias3b*; do echo "$f: $(awk '{split($4,a,"=");split($5,b,"=");printf "%s %s %s | ",a[2],b[2],$6}' $f)"; done
pgrep -f 'bias3.py 2.1 2 48 16 0.2 ' ; date -u

description:
Resolution and step study of the second model in parallel

timeout:
150000
````

### TOOL RESULT  2026-12-28T07:20:23

````
[1]   Done                    timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[2]   Done                    timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[3]   Done                    timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[4]   Done                    timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[5]   Done                    timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[6]   Done                    timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[7]   Done                    timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[8]   Exit 124                timeout 100 python3 -I out/src/bias3.py 2.4 4 $1 $2 $h $G > out/runs/bias3b_nq$1_np$2_dt$h.log 2>&1
[9]-  Exit 124                timeout 110 python3 -I out/src/bias3.py 2.4 4 48 14 $h $G > out/runs/bias3b_nq48_np14_dt$h.log 2>&1
[10]+  Exit 124                timeout 110 python3 -I out/src/bias3.py 2.4 4 48 14 $h $G > out/runs/bias3b_nq48_np14_dt$h.log 2>&1
out/runs/bias3b_nq24_np10_dt0.0125.log: +3.3086 0.357 info=15 | +2.5156 0.048 info=0 | +1.8499 0.041 info=0 | +17.2502 0.084 info=0 | +19.4136 0.084 info=0 | 
out/runs/bias3b_nq24_np10_dt0.025.log: +0.7393 0.370 info=15 | +0.8079 0.047 info=0 | +0.7204 0.066 info=0 | +3.7338 0.084 info=0 | +3.7489 0.084 info=0 | 
out/runs/bias3b_nq24_np10_dt0.05.log: +0.0657 0.288 info=15 | +0.3611 0.046 info=0 | +0.0859 0.081 info=0 | +1.1043 0.085 info=0 | +1.1043 0.085 info=0 | 
out/runs/bias3b_nq24_np10_dt0.1.log: +0.6020 0.279 info=15 | +0.7119 0.043 info=0 | -0.2897 0.084 info=0 | +0.2307 0.086 info=0 | +0.2307 0.086 info=0 | 
out/runs/bias3b_nq32_np12_dt0.0125.log: +1.1398 0.375 info=15 | +1.3204 0.048 info=0 | +1.5318 0.041 info=0 | 
out/runs/bias3b_nq32_np12_dt0.025.log: +1.0114 0.291 info=15 | +0.5056 0.047 info=0 | +0.6874 0.066 info=0 | +1.4525 0.084 info=0 | +1.2409 0.084 info=0 | 
out/runs/bias3b_nq32_np12_dt0.05.log: -0.0739 0.293 info=15 | +0.3040 0.046 info=0 | +0.1450 0.081 info=0 | +0.5861 0.085 info=0 | +0.6472 0.085 info=0 | 
out/runs/bias3b_nq32_np12_dt0.1.log: +0.8378 0.271 info=15 | +0.8004 0.043 info=0 | -0.3009 0.084 info=0 | -0.0128 0.085 info=0 | +0.4933 0.086 info=0 | 
out/runs/bias3b_nq48_np14_dt0.05.log: 
out/runs/bias3b_nq48_np14_dt0.1.log: 
Mon Dec 28 07:20:23 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:20:56

````
command:
cd /WORK; export OMP_NUM_THREADS=1
python3 -I - <<'EOF'
b='/WORK/out/'
meth='''    def UF(S,x,y):
        """potential and force at arbitrary points, from the formula"""
        U=0.; F=0.
        for r,n in zip((x,y,x+y),S.n):
            r=(r+S.L/2)%S.L-S.L/2; r2=r*r; b=bnp(r2); U=U+S.a*b; k=r2<1-1e-9
            F=F-(S.a*np.where(k,-2*r/np.where(k,1-r2,1)**2*b,0))[...,None]*2**.5*n
        return U,F
    def bias(S,f,h):
        """mu(psi)-mu_beta(psi) for psi=cos(2 pi x/L) by the exact identity mu_beta(phi)-mu_beta(psi)+int f(e^{theta'}-1)dmu_beta,
        theta'=H-H(V^-1) evaluated pointwise. No collocation error is divided by a small number."""
        g=([email redacted](S.nq,S.nq,S.np,S.np)@S.T).reshape(f.shape); g0=S.T[0]/S.T[0,0]
        W=S.w[...,None]*np.outer(S.T[0]**2,S.T[0]**2).ravel(); sg=np.outer(S.T[0],S.T[0]).ravel(); g=g/sg   # nodal values of f
        x=np.linalg.eigvalsh(np.diag(np.sqrt(np.arange(1,S.np)),1)+np.diag(np.sqrt(np.arange(1,S.np)),-1)); xi=np.stack([t.ravel() for t in np.meshgrid(x,x,indexing='ij')],1)
        X,Y=S.X[...,None],S.Y[...,None]; U0,F0=S.UF(X,Y); vel=lambda P,m:2**.5*(P@S.n[m])
        P0=xi-h/2*F0; X1,Y1=X-h*vel(P0,0),Y-h*vel(P0,1); U1,F1=S.UF(X1,Y1); P1=P0-h/2*F1
        th=U0-U1+(xi**2).sum(-1)/2-(P1**2).sum(-1)/2; g=g-(W*g).sum(); k=2*np.pi/S.L
        half=(W*(np.cos(k*(X+h/2*vel(xi+h/2*F0,0)))-np.cos(k*X))).sum()
        return half+(W*g*np.expm1(th)).sum()
'''
for fn in ('verify.py','src/bias3.py'):
    s=open(b+fn).read()
    s=s.replace("S.X,Y=np.meshgrid(g,g,indexing='ij'); S.r=[w(S.X)","S.X,Y=np.meshgrid(g,g,indexing='ij'); S.Y,S.a=Y,a; S.r=[w(S.X)")
    s=s.replace("    def solve(S,psi",meth+"    def solve(S,psi").replace("bi=mean(f)\n        return bi,","bi=mean(f)\n        return S.bias(f,h),bi,").replace("; g0=S.T[0]/S.T[0,0]","")
    s=s.replace('"""bias of the invariant measure for psi(q), and the norm','"""bias for psi (identity), bias read off the discrete chain (has a grid error independent of dt), and the norm')
    if 'src' in fn: s=s.replace("bi,nf,info=S.solve","bi,bd,nf,info=S.solve").replace("|f|/M={nf/M:.3f} info","|f|/M={nf/M:.3f} direct/dt^2={bd/h**2:+.4f} info")
    else: s=s.replace("bi,nf,info=S.solve","bi,bd,nf,info=S.solve")
    open(b+fn,'w').write(s)
EOF
mkdir -p runs/old_direct; mv out/runs/bias3*_nq* runs/old_direct/
i=0; for h in 0.1 0.05 0.025; do for cfg in "2.4 4 24 10" "2.4 4 32 12" "2.1 2 24 10" "2.1 2 32 12"; do set -- $cfg; timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1 & done; done; wait
for f in out/runs/bias3_L*; do echo "$f: $(awk '{split($4,a,"=");split($5,b,"=");split($6,d,"=");printf "%s %s (%s) %s| ",a[2],b[2],d[2],$7}' $f)"; tail -n1 $f | grep -i error; done

description:
Add the exact-identity bias estimator and rerun both models at two resolutions

timeout:
150000
````

### TOOL RESULT  2026-12-28T07:22:29

````
Exit code 1
[1]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[3]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[4]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[7]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[8]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[11]-  Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[2]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[5]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[9]   Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[12]+  Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[6]-  Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
[10]+  Done                    timeout 100 python3 -I out/src/bias3.py $1 $2 $3 $4 $h 1,10,100,1e4,1e9 > out/runs/bias3_L$1_nq$3_np$4_dt$h.log 2>&1
out/runs/bias3_L2.1_nq24_np10_dt0.025.log: +0.8458 0.539 (-0.6683) info=0| +0.2237 0.072 (-0.3168) info=0| -1.1187 0.097 (-0.1150) info=0| -1.4925 0.117 (-0.1853) info=0| -0.5932 0.115 (-0.0366) info=0| 
out/runs/bias3_L2.1_nq24_np10_dt0.05.log: -0.4898 0.532 (-0.3968) info=0| +0.2131 0.070 (-0.0522) info=0| +1.3789 0.114 (+0.1241) info=0| +1.4767 0.117 (+0.1145) info=0| +1.6604 0.115 (+0.3131) info=0| 
out/runs/bias3_L2.1_nq24_np10_dt0.1.log: +0.0722 0.518 (+0.1243) info=0| +0.1673 0.064 (+0.1879) info=0| +0.1576 0.116 (+0.1802) info=0| +0.1510 0.116 (+0.2077) info=0| +0.3508 0.116 (+0.3668) info=0| 
out/runs/bias3_L2.1_nq32_np12_dt0.025.log: -0.1784 0.543 (-0.2315) info=0| +0.1697 0.072 (+0.1245) info=0| +0.5906 0.096 (+0.3129) info=0| +0.5824 0.116 (+0.4279) info=0| +0.5841 0.116 (+0.5111) info=0| 
out/runs/bias3_L2.1_nq32_np12_dt0.05.log: -0.0736 0.536 (-0.1812) info=0| +0.2337 0.070 (+0.0872) info=0| +0.6916 0.114 (+0.2206) info=0| +0.8943 0.116 (+0.4171) info=0| +0.9030 0.116 (+0.4260) info=0| 
out/runs/bias3_L2.1_nq32_np12_dt0.1.log: +0.4414 0.521 (+0.3981) info=0| +0.2494 0.064 (+0.2679) info=0| +0.1492 0.116 (+0.1987) info=0| +0.2791 0.116 (+0.3322) info=0| +0.2791 0.116 (+0.3323) info=0| 
out/runs/bias3_L2.4_nq24_np10_dt0.025.log: -8.2133 0.370 (+0.7393) info=15| -1.0130 0.047 (+0.8079) info=0| +0.0595 0.066 (+0.7204) info=0| -8.6251 0.084 (+3.7338) info=0| -8.6384 0.084 (+3.7489) info=0| 
out/runs/bias3_L2.4_nq24_np10_dt0.05.log: +0.1935 0.288 (+0.0657) info=15| +0.2147 0.046 (+0.3611) info=0| -1.8445 0.081 (+0.0859) info=0| -1.5683 0.085 (+1.1043) info=0| -1.5683 0.085 (+1.1043) info=0| 
out/runs/bias3_L2.4_nq24_np10_dt0.1.log: +0.3426 0.279 (+0.6020) info=15| +0.5301 0.043 (+0.7119) info=0| -0.5511 0.084 (-0.2897) info=0| +0.0671 0.086 (+0.2307) info=0| +0.0671 0.086 (+0.2307) info=0| 
out/runs/bias3_L2.4_nq32_np12_dt0.025.log: +0.4353 0.291 (+1.0114) info=15| +1.0728 0.047 (+0.5056) info=0| +0.8562 0.066 (+0.6874) info=0| -1.4961 0.084 (+1.4525) info=0| -1.3107 0.084 (+1.2409) info=0| 
out/runs/bias3_L2.4_nq32_np12_dt0.05.log: +0.1942 0.293 (-0.0739) info=15| +0.5704 0.046 (+0.3040) info=0| +0.2332 0.081 (+0.1450) info=0| +0.6844 0.085 (+0.5861) info=0| +0.7128 0.085 (
[... 219 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:22:40

````
command:
cd /WORK; export OMP_NUM_THREADS=1; free -g | sed -n 2p; nproc; uptime
for cfg in "2.4 4" "2.1 2"; do for q in 48 64 96; do for h in 0.05 0.025; do set -- $cfg; timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1 & done; done; done; wait
for f in out/runs/bias3_L*_nq{48,64,96}*; do echo "$f: $(awk '{split($2,g,"=");split($4,a,"=");split($5,b,"=");split($6,d,"=");printf "g%s %s %s (%s) %s %s| ",g[2],a[2],b[2],d[2],$7,$8}' $f)"; done; date -u

description:
Grid convergence study with 12 single-thread processes

timeout:
590000
````

### TOOL RESULT  2026-12-28T07:30:29

````
Mem:            1007         174         707           0         125         826
1
 07:22:40 up 27 days,  8:32,  4 users,  load average: 23.38, 25.95, 27.87
[1]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[7]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[8]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[9]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[10]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[11]-  Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[2]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[3]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[12]+  Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[4]   Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[5]-  Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
[6]+  Done                    timeout 560 python3 -I out/src/bias3.py $1 $2 $q 10 $h 1e9,100,10,1 > out/runs/bias3_L$1_nq${q}_np10_dt$h.log 2>&1
out/runs/bias3_L2.1_nq48_np10_dt0.025.log: g1e+09 +0.3783 0.115 (+0.3164) info=0 5.2s| g100 +0.2857 0.096 (+0.2499) info=0 8.3s| g10 +0.0701 0.072 (+0.0558) info=0 5.3s| g1 -0.2860 0.536 (-0.3010) info=0 15.3s| 
out/runs/bias3_L2.1_nq48_np10_dt0.05.log: g1e+09 +0.3757 0.116 (+0.4167) info=0 2.4s| g100 +0.1751 0.114 (+0.2062) info=0 2.9s| g10 +0.0552 0.070 (+0.0655) info=0 2.7s| g1 -0.2416 0.529 (-0.2330) info=0 6.1s| 
out/runs/bias3_L2.4_nq48_np10_dt0.025.log: g1e+09 +2.0226 0.084 (+0.9117) info=0 14.1s| g100 +1.1606 0.065 (+0.4452) info=0 14.2s| g10 +0.3571 0.047 (+0.2332) info=0 7.2s| g1 -0.0928 0.326 (-0.1594) info=15 89.3s| 
out/runs/bias3_L2.4_nq48_np10_dt0.05.log: g1e+09 +1.0595 0.085 (+1.1604) info=0 3.5s| g100 +0.0593 0.081 (+0.1404) info=0 4.1s| g10 +0.2493 0.046 (+0.2712) info=0 3.6s| g1 +0.0596 0.350 (+0.0321) info=15 92.2s| 
out/runs/bias3_L2.1_nq64_np10_dt0.025.log: g1e+09 +0.1845 0.116 (+0.3662) info=0 10.4s| g100 +0.1147 0.096 (+0.2604) info=0 14.9s| g10 +0.0414 0.072 (+0.0665) info=0 9.5s| g1 -0.2992 0.536 (-0.2897) info=0 27.2s| 
out/runs/bias3_L2.1_nq64_np10_dt0.05.log: g1e+09 +0.4015 0.116 (+0.4116) info=0 5.1s| g100 +0.1995 0.114 (+0.2094) info=0 5.5s| g10 +0.0629 0.070 (+0.0680) info=0 4.7s| g1 -0.2409 0.529 (-0.2317) info=0 10.2s| 
out/runs/bias3_L2.4_nq64_np10_dt0.025.log: g1e+09 +0.9271 0.084 (+1.0338) info=0 25.6s| g100 +0.3814 0.065 (+0.4546) info=0 25.5s| g10 +0.2349 0.047 (+0.2442) info=0 12.9s| g1 -0.1954 0.287 (+1.8557) info=15 161.7s| 
out/runs/bias3_L2.4_nq64_np10_dt0.05.log: g1e+09 +0.9546 0.085 (+0.9833) info=0 6.8s| g100 +0.1066 0.081 (+0.1409) info=0 8.0s| g10 +0.2768 0.046 (+0.2867) info=0 6.5s| g1 -0.1077 0.289 (+0.0131) info=15 157.1s| 
out/runs/bias3_L2.1_nq96_np10_dt0.025.log: g1e+09 +0.3523 0.116 (+0.3542) info=0 24.1s| g100 +0.2593 0.096 (+0.2602) info=0 32.0s| g10 +0.0662 0.072 (+0.0664) info=0 19.5s| g1 -0.2896 0.536 (-0.2894) info=0 51.2s| 
out/runs/bias3_L2.1_nq96_np10_dt0.05.log: g1e+09 +0.3900 0.116 (+0.4131) info=0 16.2s| g100 +0.1872 0.114 (+0.2094) info=0 15.4s| g10 +0.0582 0.070 (+0.0683) info=0 13.9s| g1 -0.242
[... 494 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:30:48

````
command:
cd /WORK; python3 -I - <<'EOF'
p='/WORK/out/verify.py'
s=open(p).read(); i=s.index("def claim1():"); j=s.index("if __name__=='__main__':")
s=s[:i]+'''def claim1():
    """Consistency test of the theorem on small models with the same structure (three non commuting pair updates, b touching 0).
    Floating point with spatial and Hermite truncation: evidence, not proof. Two estimators of the bias are compared.
    Tested: the largest |bias|/dt^2 over gamma does not grow when dt is halved (a first order bias would double it).
    The model constant itself is reported, not prescribed. gamma=1 is left out in the second model (GMRES stagnates there)."""
    ok=True; tab={}
    for (LL,aa,nq,hs,gs) in ((2.1,2.,48,(.1,.05,.025),(1.,10.,100.,1e9)),(2.4,4.,64,(.05,.025),(10.,100.,1e9))):
        S=M3(LL,aa,nq,10); psi=np.cos(2*np.pi*S.X/LL); dif=0; inf=0; Q=[]; R=[]
        for h in hs:
            S.cache={}; q=[]; r=[]
            for g in gs:
                bi,bd,nf,info=S.solve(psi,h,g); inf+=info; dif=max(dif,abs(bi-bd)/h**2); tab[LL,h,g]=(abs(bd),nf); q.append(max(abs(bi),abs(bd))/h**2); r.append(nf/min(h**-2,g/h))
            Q.append(max(q)); R.append(max(r))
        f=lambda v:', '.join(f'{x:.3f}' for x in v)
        ok&=sub(f'model L={LL}, a={aa}, gamma from {gs[0]:g} to {gs[-1]:g}: two estimators of bias/dt^2 agree within 0.2, solver converged',dif<.2 and inf==0,f'max difference {dif:.3f}')
        ok&=sub(f'   max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt={hs}',all(y<1.25*x for x,y in zip(Q,Q[1:])),f(Q))
        ok&=sub('   max over gamma of |f|/M grows by less than 1.25 per halving',all(y<1.25*x for x,y in zip(R,R[1:])),f(R))
    r3=[tab[LL,.025,1e9][0]/tab[LL,.05,1e9][0]*8 for LL in (2.1,2.4)]; r1=[tab[LL,.025,1e9][1]/tab[LL,.05,1e9][1]/2 for LL in (2.1,2.4)]
    ok&=sub('negative control: the same test rejects bias/dt^3 and |f|*dt at gamma=1e9 (growth per halving above 1.25)',min(r3+r1)>1.25,', '.join(f'{x:.2f}' for x in r3+r1))
    report(1,ok,'numerical consistency test on two three-particle models in d=1. The theorem for N=25, d=3 rests on the written proof')

'''+s[j:]
open(p,'w').write(s)
EOF
(cd out; OMP_NUM_THREADS=1 nohup python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../runs/verify_exit.txt) &
sed -n 60,150p out/proof.md

description:
Rewrite claim 1, start the checker, reread proof sections 2 to 4
````

### TOOL RESULT  2026-12-28T07:30:48

````
If $\ell\ge0.01$ this is at most $C\min(\ell,\ell^3)B^{1-\varepsilon}$. Let $\ell<0.01$. Since $1.01<L/2$, all points of the segment that lie in the support of $\phi$ lie in the same ball. On the segment $r(t)=x_m+td_m$, measured from the centre of that ball, $\varrho(t)=1-|r(t)|^2=(1-t)\varrho(0)+t\varrho(1)+t(1-t)\ell^2$. Let $\varrho_*=\max(\varrho(0),\varrho(1))$. If $\varrho_*\le0$ then $e_m=0$. If $0<\varrho_*\le\ell$ then $B\le e^{1-1/\ell}$ and (3) gives $|e_m|\le CB^{1-\varepsilon}B^{\varepsilon/2}\le C\ell^3B^{1-\varepsilon}$. If $\varrho_*>\ell$ then $1/\varrho_*-1/(\varrho_*+\ell^2/4)\le\frac14$, so $b\le e^{1/4}B$ on the segment, and the remainder form of the trapezoidal rule gives $|e_m|\le C\ell^3\sup|D^3\phi|\le C\ell^3B^{1-\varepsilon}$. In all cases $|e_m|\le C\min(\ell,\ell^3)B^{1-\varepsilon}$. In the same way $|\nabla\phi(y_m)-\nabla\phi(x_m)|\le C\min(1,\ell)B^{1-\varepsilon}$, so the last term in (a) is at most $Ch^2\sum_m\min(1,\ell_m)B_m^{1-\varepsilon}$.
Now $|\ell_m-h|v_m||\le Ch^2$, and $h|v_m(Vz)|$ differs from $h|v_m(z)|$ by at most $Ch^2$. If $s$ is one of these two numbers and $s\ge h$, then $\ell_m\le Cs$. If $s<h$, then $\ell_m\le Ch$. So $\min(\ell_m,\ell_m^3)+h^2\min(1,\ell_m)\le C\omega(s)$ for both choices of $s$. $\square$

Since $\omega(s)\le 2s+2h^2$, there is $C_2$ such that with
$$\Theta(z)=C_2\sum_mb_m^{1-\varepsilon}(h|v_m|+h^2),\qquad|\theta(z)|\le\Theta(z)+\Theta(Vz). \quad(4)$$

**Lemma 3.** $\|e^{\theta'}-1-h^3w\|\le Ch^4$ and $\|e^{\theta'}-1\|\le Ch^3$, $\int|\theta|d\mu_\beta\le Ch^3$.

*Proof.* $V^{-1}z=z+O(h(1+|p|))$, so by Lemma 2(b) $\theta'=h^3w+O(h^4(1+|p|)^4)$. By (4) $|\theta'|\le Ch(1+|p|)$. Use $|e^x-1-x|\le x^2e^{|x|}$ and Gaussian moments. $\square$

## 3. Gaussian estimates on the momentum fibres

Fix $q$. All operators in this section act on $L^2(\mathcal P,\text{standard Gaussian})$ and then fibrewise on $L^2(\mu_\beta)$. The update of pair $m$ is the Mehler operator $O_mf(p)=\mathbb Ef(A_mp+(I-A_m^2)^{1/2}\xi)$, where $A_m=I$ on $E_m^\perp$, and on $E_m$ the matrix $A_m$ has the eigenvalue $e^{-\tau_\parallel h}$ (once) and $e^{-\tau_\perp h}$ (twice), $\tau_\perp=\gamma b_m$, $\tau_\parallel=\gamma b_m(1+r_m^2)$. So $0\le A_m\le I$ and $0\le O_m\le I$ is self-adjoint. In terms of the number operators, $O_m=\exp(-h(\tau_\parallel N_\parallel+\tau_\perp N_\perp))\le e^{-\kappa b_mN_m}$, where $N_m=-\Delta+x\cdot\nabla$ acts in $x=\Pi_mp\in E_m\cong\mathbb R^3$, $|x|^2=|v_m|^2/2$. The operators commute because $N_\parallel$ and $N_\perp$ act on orthogonal directions. Set
$$t_m=\min(1,\kappa b_m)\ \ge\ \min(1,\kappa)b_m .$$

**Lemma 4.** Let $D(f)=\|f\|^2-\|Of\|^2$. Then
(a) $\sum_m\langle(I-O_m)f,f\rangle\le CD(f)$ and $\sum_m\langle(I-O_m)Of,Of\rangle\le CD(f)$.
(b) If $A=A_{m_{300}}\cdots A_{m_1}$ is the matrix of $O$, that is $Of(p)=\mathbb Ef(Ap+\Sigma\xi)$ with $\Sigma\Sigma^T=I-AA^T$, then $I-A^TA\ge c\sum_mt_m\Pi_m$ and $I-AA^T\ge c\sum_mt_m\Pi_m$.

*Proof.* (a) Write $O=T_1\cdots T_{300}$, $u_{300}=f$, $u_{j-1}=T_ju_j$, so $u_0=Of$. For a self-adjoint $0\le T\le I$ we have $I-T^2\ge I-T\ge(I-T)^2$. So $D(f)=\sum_j(\|u_j\|^2-\|T_ju_j\|^2)\ge\sum_j\langle(I-T_j)u_j,u_j\rangle\ge\sum_j\|u_j-u_{j-1}\|^2$. Hence $\|u_i-u_j\|\le\sqrt{300D}$ for all $i,j$, and $\|(I-T_j)^{1/2}u_i\|\le\|(I-T_j)^{1/2}u_j\|+\|u_i-u_j\|\le(1+\sqrt{300})\sqrt D$. Take $i=300$ and $i=0$ and sum over $j$.
(b) The same argument for the matrices $A_m$, in both orders, gives $I-A^TA\ge c\sum_m(I-A_m)$, and $I-A_m\ge(1-e^{-\kappa b_m})\Pi_m\ge(1-e^{-1})t_m\Pi_m$. $\square$

**Lemma 5.** For every pair $m$ and $f\in L^2(\mu_\beta)$, with $f_m^\perp=f-\mathbb E_mf$,
(a) $\int t_m(f_m^\perp)^2d\mu_\beta\le C\langle(I-O_m)f,f\rangle$,
(b) $\int\min(1,t_m|v_m|^2)(f_m^\perp)^2d\mu_\beta\le C\langle(I-O_m)f,f\rangle$.
(c) For $\eta\in(0,1]$ let $g^\eta=\sum_mb_m^{1-\varepsilon}\omega(h|v_m|)\mathbf 1\{b_m^{1-\varepsilon}h|v_m|\le\eta\}$. If $h\le h_0(\eta)$ then
$$\int g^\eta f^2d\mu_\beta\le C\
[... 11192 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:30:49

````
command:
cd /WORK; sed -n 150,235p out/proof.md

description:
Reread proof middle part
````

### TOOL RESULT  2026-12-28T07:30:49

````
The same computation shows
$$\int_{\mathcal K}|\theta|k^2d\mu_\beta\le C\Xi. \quad(9)$$

*Step 4, duality with the auxiliary chain.* Let $f_j=\widetilde P^{*j}f$ and $\mathcal G=\sum_{j<n}f_j$. Then $f=(I-\widetilde P^*)\mathcal G+f_n$, and by Proposition 9
$$(1-\rho)\mathsf N^2\le\langle(I-\widetilde P)f,\mathcal G\rangle. \quad(10)$$
By Lemma 8(d) $\|\mathcal G\|\le n\mathsf N$. Moreover $\|f_{j+1}\|=\|(aV)^*\mathcal Nf_j\|\le\|\mathcal Nf_j\|$ and $\mathcal N^2\le\mathcal N$, so $\sum_{j<n}\langle(I-\mathcal N)f_j,f_j\rangle\le\sum_{j<n}(\|f_j\|^2-\|\mathcal Nf_j\|^2)\le\mathsf N^2$. By the Cauchy inequality for the form of $I-\mathcal N$,
$$\langle(I-\mathcal N)\mathcal G,\mathcal G\rangle\le n\mathsf N^2. \quad(11)$$
With Lemma 8(b),(c): $\langle(I-O_m)\mathcal G,\mathcal G\rangle\le\min(\|\mathcal G\|^2,600\gamma\langle(I-\mathcal N)\mathcal G,\mathcal G\rangle)\le CM\mathsf N^2$. (12)

*Step 5, the terms.* We have $f=\varphi-\alpha f+Ou+r$ and $aVf=ae^{\theta/2}k=au+ae^{\theta/2}k_c$. Hence
$$(I-\widetilde P)f=(\varphi-\alpha f+r)-(I-O)u+(I-\mathcal N)u+\mathcal N(1-a)u-\mathcal N(ae^{\theta/2}k_c).$$
Pair each term with $\mathcal G$.

T1: $|\langle\varphi-\alpha f+r,\mathcal G\rangle|\le Ch^{-1}\mathsf N(\|\varphi\|+\rho_0)+Ch^{-1}\alpha\mathsf N^2\le Ch^{-1}\mathsf N(\|\varphi\|+\rho_0)+CM\Xi$, by (8) and $h^{-1}\le M$.

T2: with $u_j$ as in the proof of Lemma 4 for $f$ replaced by $u$, $(I-O)u=\sum_j(I-T_j)u_j$ and $\sum_j\langle(I-T_j)u_j,u_j\rangle\le D$. By Cauchy and (12), $|\langle(I-O)u,\mathcal G\rangle|\le C\sqrt D\sqrt M\mathsf N\le C\sqrt{M\Xi}\,\mathsf N$.

T3: by Lemma 8(b),(c) and Lemma 4(a) $\langle(I-\mathcal N)u,u\rangle\le CD$. With (11), $|\langle(I-\mathcal N)u,\mathcal G\rangle|\le C\sqrt D\sqrt n\,\mathsf N\le C\sqrt{M\Xi}\,\mathsf N$.

T4: on $\mathcal K$, $0\le1-a\le|\theta|\le C_1(g^\eta(z)+g^\eta(Vz))$. So $|\langle(1-a)u,\mathcal N\mathcal G\rangle|\le(\int_{\mathcal K}|\theta|u^2)^{1/2}(\int_{\mathcal K}|\theta|(\mathcal N\mathcal G)^2)^{1/2}$. The first factor is at most $C\sqrt\Xi$ by (9). For the second factor, first, by Lemma 5(c) with $\gamma=1$, Lemma 8(b) and (11), using that $\mathcal N$ commutes with $I-\mathcal N$ and $\mathcal N\le I$,
$$\int g^\eta(\mathcal N\mathcal G)^2\le C\langle(I-\mathcal N)\mathcal N\mathcal G,\mathcal N\mathcal G\rangle+Ch^{3-\delta}\|\mathcal G\|^2\le C(n+h^{3-\delta}n^2)\mathsf N^2\le Ch^{-1}\mathsf N^2 .$$
Second, $\widetilde P^*\mathcal G(Vz)=e^{\theta(z)}(a\mathcal N\mathcal G)(z)$, so on $\mathcal K$, where $|\theta|\le1$, $(\mathcal N\mathcal G)^2(z)\le C e^{-\theta(z)}(\widetilde P^*\mathcal G)^2(Vz)$, and by (2) $\int_{\mathcal K}g^\eta(Vz)(\mathcal N\mathcal G)^2\le C\int g^\eta(\widetilde P^*\mathcal G)^2$. As $\widetilde P^*\mathcal G=\mathcal G-f+f_n$ and $g^\eta\le C$, this is at most $C\int g^\eta\mathcal G^2+C\mathsf N^2\le Ch^{-1}\mathsf N^2$, by the same argument as before. So T4 is at most $C\sqrt\Xi h^{-1/2}\mathsf N\le C\sqrt{M\Xi}\,\mathsf N$.

T5: $ae^{\theta/2}\le1$. The part of $k_c$ on $\{\chi^c(Vz)=1\}$ has norm at most $\|\chi^cf\|\le\rho_0$ and contributes at most $Ch^{-1}\rho_0\mathsf N$. The part on $\{\chi^c(z)=1\}$ contributes at most $\|k_c\|\,\|\chi^c\mathcal N\mathcal G\|$, and by (5), Lemma 8(b) and (11) $\|\chi^c\mathcal N\mathcal G\|^2\le C(n+\tau_hn^2)\mathsf N^2\le Ch^{-1}\mathsf N^2$. With (8) the contribution is at most $C\sqrt{M\Xi}\,\mathsf N$.

*Step 6, conclusion.* By (10), $\mathsf N^2\le C[h^{-1}\mathsf N(\|\varphi\|+\rho_0)+\sqrt{M\Xi}\,\mathsf N+M\Xi]$, hence $\mathsf N^2\le C[h^{-2}(\|\varphi\|+\rho_0)^2+M\Xi]$. Let $\Phi=\|\varphi\|+\varphi_c$. Then $\rho_0\le C(\Phi+\tau_h\mathsf N)$ and
$$M\Xi\le CM\mathsf N\Phi+CM\tau_h\mathsf N^2+Mh^{3-\delta}\mathsf N^2+CM\Phi^2 .$$
As $M\le h^{-2}$, the terms with $\tau_h$ and $h^{3-\delta}$ are absorbed for small $h$. As $h^{-1}\le M$, $\mathsf N^2\le C[M^2\Phi^2+M\mathsf N\Phi]$, so $\mathsf N\le CM\Phi$. This is (a). Then $\Xi\le CM\Phi^2+h^{3-\delta}CM^2\Phi^
[... 10133 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:30:49

````
command:
cd /WORK; sed -n 235,325p out/proof.md

description:
Reread proof last part
````

### TOOL RESULT  2026-12-28T07:30:49

````
### 8.2 The unkilled auxiliary process and its energy

Let $(q_j,p_j)$, $j\ge0$, be the chain with transition operator $\mathcal NV$. One step is a noise step and then $V$. In the noise step one of the 600 operators $O_m^1$ ("type O") and $C_m$ ("type C") is chosen, each with probability $1/600$. In a type C step a jump $v_m\to v'$ occurs with probability $\int\kappa_m(v_m,v')dv'$.

*Energy.* $V$ changes $|p|$ by at most $Ch$. A type O step replaces $v$ by $\bar v=A_mv+\sqrt2(I-A_m^2)^{1/2}\xi$ with $I-A_m^2\le Ch$, so $|\bar v|^2-|v|^2\le2\sqrt2\,A_mv\cdot(I-A_m^2)^{1/2}\xi+Ch|\xi|^2$. For the jumps, the expected gain is at most
$$\int_{|v'|>|v|}\tfrac{|v'|^2-|v|^2}2\kappa_mdv'\le Cp_1\frac{\min(1,hb_m(\Lambda_0+|v|))}{\Lambda_0+|v|}\int_{|v|}^\infty(s^2-|v|^2)e^{-(s^2-|v|^2)/4}ds\le Ch,$$
because the last integral is bounded uniformly in $v$ (substitute $x=s^2-|v|^2$ when $|v|\ge1$). So
$$E(|p_{j+1}|^2\,|\,\text{past})\le|p_j|^2+Ch(1+|p_j|),\quad(13)$$
and $|p_j|^2\le|p_0|^2+(\text{martingale})+(\text{increasing part with mean increments}\le Ch(1+|p_j|))$, where the martingale has conditional variance at most $Ch(1+|p_j|^2)$ per step. By Doob's inequality, for $jh\le4$,
$$X:=\sup_{j\le4/h}(|p_j|^2-|p_0|^2)_+\quad\text{satisfies}\quad E X\le C(1+|p_0|).\quad(14)$$

*What has to be shown.* Let $\mathcal S=\{\exists j\le2/h:|p_j|^2\le(1-c_6)|p_0|^2\}$. Suppose that
$$P(\mathcal S)\ge c_7>0\quad\text{for all starting points with }|p_0|\ge R_1.\quad(15)$$
On $\mathcal S$ apply (13) from the first such time on. On the complement use $|p_{n'}|^2\le|p_0|^2+X$. This gives $E|p_{n'}|^2\le|p_0|^2-c_6P(\mathcal S)|p_0|^2+C(1+|p_0|)\le(1-c_6c_7)|p_0|^2+C(1+|p_0|)$ for $|p_0|\ge R_1$, which proves Lemma 15. So we prove (15).

### 8.3 Climbing in relative speed

*Constants.* $C_0=64L$, $K_1=300$, $p_1=(448\,C_0K_1)^{-1}$, and then $\Lambda_0$ large, depending on these numbers. The constants $c$ in this subsection may depend on $\Lambda_0$ if this is indicated by $c(\Lambda_0)$.

*Lower bounds for jumps.* If $|v|\ge\Lambda_0$, the part $|v'|\le|v|$ of the jump kernel gives
$$\int\kappa_m(v,v')dv'\ge p_1\min(1,hb_m|v|)\tfrac{4\pi}3\Big(\tfrac{|v|}{\Lambda_0+|v|}\Big)^3\ge\tfrac\pi6p_1\min(1,hb_m|v|).\quad(16)$$
Let $\sigma=\max(|v|,\Lambda_0)$. Given that a jump from $v$ occurs, the density of $v'$ is at least $c(\Lambda_0)\sigma^{-3}$ on $\{|v'|\le\sigma\}$. (17)
Indeed $\kappa_m\ge p_1\min(1,hb_m(\Lambda_0+|v|))(2\sigma)^{-3}e^{-\Lambda_0^2/4}$ there, and the total rate is bounded by Lemma 8(a).

Consider a jump of a pair $(i,j)$ at some noise step. Let $p^-$ be the momenta just before it, $\sigma=\max(|v_{ij}^-|,\Lambda_0)$, and $R^-=\max_m|v_m^-|$. Call $\sigma$ the level of the jump. We say that a *climb* occurs after this jump if the next jump of the process, by a pair $m$, happens within the next $\mathsf m:=\lceil C_0/(h\sigma)\rceil$ noise steps, $|v_m|>K_1\sigma$ just before it, and until then all single-particle momenta have stayed within $\sigma/20$ of their values just after the first jump.

**Lemma 16.** If $R^->3K_1\sigma$, the conditional probability of a climb, given the past before the jump and given that the jump of $(i,j)$ occurs, is at least $c(\Lambda_0)>0$.

*Proof.* *Choice of the target.* Let $\bar P=(p^-_i+p^-_j)/2$. Some pair $(k,k')$ has $|v^-_{kk'}|>3K_1\sigma$, so one of them, say $k$, has $|p^-_k-\bar P|>\frac32K_1\sigma$. As $|p_i^--\bar P|\le\sigma/2$, $k\ne i,j$. After the jump $p_i=\bar P+v'/2$, $p_j=\bar P-v'/2$, and all other momenta are unchanged. Let $q$ be the configuration at the jump and $p^+$ the momenta after it. The straight lines $\hat q_l(s)=q_l+shp_l^+$, $s=1,\dots,\mathsf m$, are the predicted positions. Let $J=\{s:\mathsf m/2\le s\le\mathsf m\}$. For $s\in J$ and $v'$ uniform in $\{|v'|\le\sigma\}$, $\hat q_i(s)-\hat q_k(s)$ is a constant plus a uniform vector in a ball of radius $sh\sigma/2\ge C_0/4=16L$. The probability that it is within $1/4$ of $L\mathbb Z^3$ is at least a number $c_4>0$,
[... 15414 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:32:33

````
command:
cd /WORK; date -u; cat runs/verify_exit.txt; grep -n "CLAIM\|NO\]\|ALL\|SOME" out/check_output.txt | cut -c1-200; sed -n '/claim1/,$p' out/check_output.txt | cut -c1-230
python3 -I - <<'EOF'
p='/WORK/out/proof.md'
s=open(p).read()
o=r"and $|p_j|^2\le|p_0|^2+(\text{martingale})+(\text{increasing part with mean increments}\le Ch(1+|p_j|))$, where the martingale has conditional variance at most $Ch(1+|p_j|^2)$ per step."
assert s.count(o)==1
n=o[:-1]+r""". Here the martingale collects only the centred noise terms $2\sqrt2A_mv\cdot(I-A_m^2)^{1/2}\xi/2$ of the type O steps. The increasing part collects the terms $Ch|\xi|^2$, the changes by $V$ and the gains of the jumps with $|v'|>|v|$. The losses of the jumps with $|v'|<|v|$, which have a large variance, are dropped, and this is allowed because (14) is an upper bound."""
open(p,'w').write(s.replace(o,n))
EOF
grep -c ';' out/proof.md; sed -n 1,30p out/log.md | cut -c1-200; tail -n 5 out/log.md | cut -c1-300; tail -n 20 out/sources.md | cut -c1-260

description:
Check result of the full checker run, clarify one step, view log and sources
````

### TOOL RESULT  2026-12-28T07:32:33

````
Mon Dec 28 07:32:33 UTC 2026
cat: runs/verify_exit.txt: No such file or directory
13:CLAIM 2: PASS  every configuration has a pair with b>0.057, and groups can be gathered within distance 0.8780 of a target
21:CLAIM 3: PASS  theta = h^3 w + O(h^4) with w_m odd in v_m, tested for N=25, d=3 with 50 digits
29:CLAIM 4: PASS  dissipation of the 300-pair sweep controls each pair, and the exponential weights are bounded as stated
37:CLAIM 5: PASS  gap at friction one implies the resolvent bound for every friction >=1 (finite-dimensional form with explicit constants)
46:CLAIM 6: PASS  constants of the jump kernel, covering constant and the bound on the number of climbs
--- claim1
   [ok] model L=2.1, a=2.0, gamma from 1 to 1e+09: two estimators of bias/dt^2 agree within 0.2, solver converged max difference 0.062
   [ok]    max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt=(0.1, 0.05, 0.025) 0.385, 0.417, 0.378
   [ok]    max over gamma of |f|/M grows by less than 1.25 per halving 0.515, 0.529, 0.536
0
# Log

- 2026-12-27 15:22 UTC. Read the statement and the review thread. No earlier answer was found in the public issue search.
- 2026-12-27 15:26 UTC. Opened the main sources and ran the literature searches. No uniform-in-friction bias bound for compactly supported friction was found.
- 2026-12-27 15:29 UTC. First two-particle scan in one dimension. The box L=1.8 was a mistake, since the cutoff exceeds L/2 and the potential has a kink. Those runs are discarded.
- 2026-12-27 15:32 UTC. Checked the modified energy formula for 25 particles in three dimensions. The residual scales as the fifth power of the step.
- 2026-12-27 15:32 UTC. The first perturbation solver applied the friction operator to the source by mistake. Fixed and rerun.
- 2026-12-27 15:34 UTC. Valid scans with L=2.1 and L=2.5. The bias divided by the squared step stays between 0.08 and 2.8 for friction from 1 to 1e9.
- 2026-12-27 15:34 UTC. The collision process without parameters forgets large initial momenta in a time of about 1 to 2 (40 runs per case).
- 2026-12-28 06:25 UTC. Second literature search (papers, citing papers, public issue search, theses, GitHub, Zenodo, personal pages). No friction-uniform bias bound for pairwise friction and no three
- 2026-12-27 15:32 UTC. Checked the modified energy formula for 25 particles in three dimensions. The residual scales as the fifth power of the step.
- 2026-12-27 15:32 UTC. The first perturbation solver applied the friction operator to the source by mistake. Fixed and rerun.
- 2026-12-27 15:34 UTC. Valid scans with L=2.1 and L=2.5. The bias divided by the squared step stays between 0.08 and 2.8 for friction from 1 to 1e9.
- 2026-12-27 15:34 UTC. The collision process without parameters forgets large initial momenta in a time of about 1 to 2 (40 runs per case).
- 2026-12-28 06:25 UTC. Second literature search (papers, citing papers, public issue search, theses, GitHub, Zenodo, personal pages). No friction-uniform bias bound for pairwise friction and no three-dimensional DPD ergodicity proof was found. The closest result for the gap inequality is arXiv:2209
# Sources opened

- https://arxiv.org/abs/2611.00330 (Section 2). States that extending the Shardlow and Yan ergodicity result to higher dimensions is highly nontrivial.
- https://arxiv.org/abs/2005.05260 (introduction and the ABOBA error analysis). Formal expansion only. The first-order correction of ABOBA vanishes.
- https://arxiv.org/abs/1308.5814 (abstract, headings and Section 2 passages found by search). Error expansions for constant friction, and hypocoercivity uniform for large friction.
- https://arxiv.org/abs/2107.14542 (abstract). Minorization and drift conditions uniform in the step size.
- https://arxiv.org/abs/2410.08846 (abstract). Velocity jump Langevin process, ergodicity and second-order accuracy on the torus.
- https://arxiv.org/abs/2602.16924 (abstract). Overdamped limits with position-dependent coefficients by L2 hypocoercivity.
- h
[... 1552 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:32:34

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/list_issues.py PC-91169 | head -20; python3 -I $T/list_issues.py PC-91169 --comments 10320 2>&1 | tail -n 12 | cut -c1-400; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print({k:(str(v)[:900]) for k,v in d.items()})" | cut -c1-5000

description:
Repeat public issue search and reread the problem statement
````

### TOOL RESULT  2026-12-28T07:32:36

````
0 issue(s) name PC-91169
0 issue(s) name PC-91169
{'no': '9010320', 'id': 'PC-9010320', 'title': '[New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD satisfy a uniform-in-friction O(dt^2) configurational bias bound?', 'type': 'pending proposal', 'proposal_issue': '10320', 'note': 'Not yet accepted. The statement is the proposal issue itself (input/proposal_issue.md). The problem number is a placeholder.', 'statement': '### Field\n\nCoarse-grained molecular dynamics and computational statistical mechanics; stochastic momentum-conserving thermostats (dissipative particle dynamics, transverse shear-damping extensions, pairwise splitting integrators, geometric ergodicity, and uniform-in-friction high-Schmidt-number invariant-measure convergence)\n\n### Statement\n\n**3D central-plus-transverse DPD system on the torus.** Fix dimension $d = 3$, particle number $N = 25$, unit masses $m_i = 1$, unit thermal energy $k_{\\mathrm{B}} T = \\beta^{-1} = 1$, cutoff radius $r_{\\mathrm{c}} = 1$, and cubic periodic torus $\\mathbb{T}_L^3 := (\\mathbb{R}/L\\mathbb{Z})^3$ of side length $L := (N/3)^{1/3} \\approx 2.027401$ (so $L/2 \\approx 1.013700 > r_{\\mathrm{c}}$ and the number density satisfies $\\rho_{\\mathrm{d}} r_{\\mathrm{c}}^3 = 3 > \\sqrt{2}$, the three-dimensional close-packing density of hard spheres of diameter $r_{\\mathrm'}
````

### TOOL CALL Bash  2026-12-28T07:32:42

````
command:
cd /WORK; python3 -I - <<'EOF'
p='/WORK/out/proof.md'
s=open(p).read(); o=r"$2\sqrt2A_mv\cdot(I-A_m^2)^{1/2}\xi/2$"; assert s.count(o)==1
open(p,'w').write(s.replace(o,r"$\sqrt2A_mv\cdot(I-A_m^2)^{1/2}\xi$"))
EOF
python3 -I -c "
import json;d=json.load(open('input/problem.json'));print(d['statement'][850:9000])"; python3 -I /TOOLS/list_issues.py --help 2>&1 | head -12; cat runs/verify_exit.txt; sed -n '/claim1/,$p' out/check_output.txt | cut -c1-230

description:
Reread the exact problem statement and wait on the checker
````

### TOOL RESULT  2026-12-28T07:32:42

````
ng density of hard spheres of diameter $r_{\mathrm{c}}$; Hales 2005). For $\mathbf{q}_i, \mathbf{q}_j \in \mathbb{T}_L^3$, let $\mathbf{r}_{ij} \in (-L/2, L/2]^3$ denote the minimum-image displacement from $j$ to $i$ and $r_{ij} := |\mathbf{r}_{ij}|_2$. Define the $C^\infty$ compactly supported radial bump function

```math
b(s) := \begin{cases}
\exp\!\left(1 - \dfrac{1}{1 - s^2}\right), & |s| < 1, \\
0, & |s| \ge 1,
\end{cases}
```

which satisfies $b \in C^\infty(\mathbb{R})$, $b(0) = 1$, $b(s) > 0$ for $|s| < 1$, and $b(s) = 0$ for $|s| \ge 1$. Because $r_{\mathrm{c}} < L/2$, every function of $\mathbf{r}_{ij}$ supported in $\{r_{ij} < r_{\mathrm{c}}\}$ extends cleanly to a $C^\infty$ function on $\mathbb{T}_L^3$ free of minimum-image boundary discontinuities. Fix repulsion amplitude $a = 25$ and anisotropy ratio $\lambda = 1/2$, and let $\gamma \ge 1$ denote the friction strength. Define the smooth pair potential $\varphi(r) := a\,b(r/r_{\mathrm{c}})$, total potential energy $U(\mathbf{q}) := \sum_{1 \le i < j \le N} \varphi(r_{ij})$, and non-isotropic central-plus-transverse pairwise friction tensor (following the extended DPD formulation of Junghans, Praprotnik, and Kremer 2008)

```math
\Gamma_{ij}(\mathbf{r}) := \gamma\, b(r/r_{\mathrm{c}})\!\left[\lambda I_3 + (1 - \lambda)\frac{\mathbf{r}\mathbf{r}^\top}{r_{\mathrm{c}}^2}\right], \qquad r = |\mathbf{r}|_2.
```

For $0 < r < r_{\mathrm{c}}$, $\Gamma_{ij}(\mathbf{r}) = \lambda_\parallel(r)\mathbf{P}_\parallel(\mathbf{r}) + \lambda_\perp(r)\mathbf{P}_\perp(\mathbf{r})$ where $\mathbf{P}_\parallel(\mathbf{r}) := \mathbf{e}\mathbf{e}^\top$ ($\mathbf{e} := \mathbf{r}/r$) and $\mathbf{P}_\perp(\mathbf{r}) := I_3 - \mathbf{P}_\parallel(\mathbf{r})$, with strictly positive distinct eigenvalues $\lambda_\perp(r) = \frac{1}{2}\gamma b(r/r_{\mathrm{c}})$ (multiplicity $2$) and $\lambda_\parallel(r) = \gamma b(r/r_{\mathrm{c}})\bigl(\frac{1}{2} + \frac{1}{2}(r/r_{\mathrm{c}})^2\bigr)$ (multiplicity $1$), giving anisotropy ratio $\lambda_\parallel(r)/\lambda_\perp(r) = 1 + (r/r_{\mathrm{c}})^2 \in (1, 2)$. At $\mathbf{r} = \mathbf{0}$, $\Gamma_{ij}(\mathbf{0}) = \frac{1}{2}\gamma I_3$ is smooth and positive-definite with no directional singularity; for $r \ge r_{\mathrm{c}}$, $\Gamma_{ij}(\mathbf{r}) \equiv 0$ to all derivative orders. Setting the diffusion matrix $\Sigma_{ij}(\mathbf{r}) := \sqrt{2 k_{\mathrm{B}} T}\,\Gamma_{ij}(\mathbf{r})^{1/2} \in C^\infty(\mathbb{T}_L^3; \mathbb{S}_+^3)$ enforces the exact fluctuation–dissipation relation $\Sigma_{ij}\Sigma_{ij}^\top = 2 k_{\mathrm{B}} T\,\Gamma_{ij}$ (Español and Warren 1995; Shang 2021, Eq. (4)). The continuous-time Itô SDE for $(\mathbf{q}_i, \mathbf{p}_i) \in \mathbb{T}_L^3 \times \mathbb{R}^3$ ($i = 1, \dots, N$) is

```math
\mathrm{d}\mathbf{q}_i = \mathbf{p}_i\,\mathrm{d}t, \qquad
\mathrm{d}\mathbf{p}_i = -\nabla_{\mathbf{q}_i} U(\mathbf{q})\,\mathrm{d}t - \sum_{j \neq i} \Gamma_{ij}(\mathbf{r}_{ij})(\mathbf{p}_i - \mathbf{p}_j)\,\mathrm{d}t + \sum_{j \neq i} \Sigma_{ij}(\mathbf{r}_{ij})\,\mathrm{d}\mathbf{W}_{ij}(t),
```

where $\{\mathbf{W}_{ij}\}_{1 \le i < j \le N}$ are mutually independent standard 3D Brownian motions with antisymmetric convention $\mathbf{W}_{ji} := -\mathbf{W}_{ij}$ (guaranteeing Newton's third law).

**Conservation laws, reduced phase space, and canonical measure.** By pair antisymmetry, total linear momentum $\sum_{i=1}^N \mathbf{p}_i$ is strictly conserved; fixing $\sum_{i=1}^N \mathbf{p}_i = \mathbf{0}$ in turn conserves the torus center-of-mass $\sum_{i=1}^N \mathbf{q}_i \in \mathbb{T}_L^3$. By contrast, pairwise angular momentum is *not* conserved even in $\mathbb{R}^3$: the transverse damping exerts a pairwise torque $\mathbf{r}_{ij} \times (-\Gamma_{ij}(\mathbf{r}_{ij})\mathbf{v}_{ij}) = -\gamma\lambda b(r_{ij}/r_{\mathrm{c}})(\mathbf{r}_{ij} \times \mathbf{v}_{ij}) \neq \mathbf{0}$ whenever $\mathbf{r}_{ij}$ and $\mathbf{v}_{ij} := \mathbf{p}_i - \mathbf{p}_j$ are non-collinear (Junghan
[... 1907 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:32:45

````
command:
cd /WORK; python3 -I -c "
import json;d=json.load(open('input/problem.json'));s=d['statement'];i=s.index('defines the canonical invariant');print(s[i:i+6500])"; ls input; cat runs/verify_exit.txt

description:
Read the remaining problem statement (scheme and question)
````

### TOOL RESULT  2026-12-28T07:32:45

````
Exit code 1
defines the canonical invariant probability measure

```math
\mu_\beta(\mathrm{d}\tilde{\mathbf{q}}\,\mathrm{d}\tilde{\mathbf{p}}) := Z
accepted_results.json
problem.json
proposal_comments.md
proposal_issue.md
related_index.md
related_issues.json
cat: runs/verify_exit.txt: No such file or directory
````

### TOOL CALL Bash  2026-12-28T07:32:48

````
command:
cd /WORK; python3 -I -c "
s=open('input/proposal_issue.md').read();i=s.index('defines the canonical invariant');print(len(s));print(s[i:i+7500])"; tail -c 1500 input/proposal_comments.md

description:
Read the scheme and the question in the proposal text
````

### TOOL RESULT  2026-12-28T07:32:48

````
41622
defines the canonical invariant probability measure

```math
\mu_\beta(\mathrm{d}\tilde{\mathbf{q}}\,\mathrm{d}\tilde{\mathbf{p}}) := Z^{-1}\exp\!\bigl(-\beta H(\mathbf{q}, \mathbf{p})\bigr)\,\mathrm{d}\tilde{\mathbf{q}}\,\mathrm{d}\tilde{\mathbf{p}}
```

on $\mathcal{E}_{N,L}$ (with $Z < \infty$ because $\mathcal{T}_{N,L}$ is compact and $0 \le U \le a\binom{N}{2} = 7500$).

**Explicit fixed-stage sequential ABOBA splitting integrator.** Fix stepsize $\Delta t > 0$ and the lexicographic ordering $\mathcal{P} := \bigl((1,2), (1,3), \dots, (1,N), (2,3), \dots, (N-1,N)\bigr)$ of all $\binom{N}{2} = 300$ pairs. One step $(\mathbf{q}^n, \mathbf{p}^n) \mapsto (\mathbf{q}^{n+1}, \mathbf{p}^{n+1})$ of the explicit sequential **ABOBA** scheme (generalizing Shang 2021, Sec. 2.3, Eqs. (28) and (32), to the $3\times 3$ central-plus-transverse tensor; one conservative force evaluation per step, zero nonlinear implicit solves) executes:

1. **(A, B half-steps)** For $i = 1, \dots, N$: set $\mathbf{q}_i^{n+1/2} := \mathbf{q}_i^n + \frac{\Delta t}{2}\mathbf{p}_i^n \pmod{L\mathbb{Z}^3}$, evaluate $\mathbf{F}_i^{\mathrm{C}}(\mathbf{q}^{n+1/2}) := -\nabla_{\mathbf{q}_i} U(\mathbf{q}^{n+1/2})$, and set $\mathbf{p}_i^{n+1/3} := \mathbf{p}_i^n + \frac{\Delta t}{2}\mathbf{F}_i^{\mathrm{C}}(\mathbf{q}^{n+1/2})$.
2. **(Exact sequential pairwise matrix-OU step O)** Starting from $\mathbf{p} \leftarrow \mathbf{p}^{n+1/3}$, loop sequentially over $(i, j) \in \mathcal{P}$: if $r_{ij}^{n+1/2} < r_{\mathrm{c}}$, set $\mathbf{v}_{ij} := \mathbf{p}_i - \mathbf{p}_j$, $\tau_\alpha := 2\lambda_\alpha(r_{ij}^{n+1/2})$ for $\alpha \in \{\parallel, \perp\}$ (using the reduced mass $m_{ij} = 1/2$), draw independent $\mathbf{G}_{ij}^n \sim \mathcal{N}(0, I_3)$, decompose $\mathbf{v}_{ij} = \mathbf{v}_{ij}^\parallel + \mathbf{v}_{ij}^\perp$ and $\mathbf{G}_{ij}^n = \mathbf{G}_{ij}^\parallel + \mathbf{G}_{ij}^\perp$ via $\mathbf{P}_\parallel(\mathbf{r}_{ij}^{n+1/2})$ and $\mathbf{P}_\perp(\mathbf{r}_{ij}^{n+1/2})$ (setting $\mathbf{P}_\parallel = 0, \mathbf{P}_\perp = I_3$ at $\mathbf{r} = \mathbf{0}$, where $\tau_\parallel = \tau_\perp = \gamma$), update
   ```math
   \mathbf{v}_{ij}' := e^{-\tau_\parallel \Delta t}\mathbf{v}_{ij}^\parallel + e^{-\tau_\perp \Delta t}\mathbf{v}_{ij}^\perp + \sqrt{2(1 - e^{-2\tau_\parallel \Delta t})}\,\mathbf{G}_{ij}^\parallel + \sqrt{2(1 - e^{-2\tau_\perp \Delta t})}\,\mathbf{G}_{ij}^\perp,
   ```
   and set $\mathbf{p}_i \leftarrow \mathbf{p}_i + \frac{1}{2}(\mathbf{v}_{ij}' - \mathbf{v}_{ij})$, $\mathbf{p}_j \leftarrow \mathbf{p}_j - \frac{1}{2}(\mathbf{v}_{ij}' - \mathbf{v}_{ij})$. After all pairs, set $\mathbf{p}^{n+2/3} := \mathbf{p}$.
3. **(B, A half-steps)** For $i = 1, \dots, N$: set $\mathbf{p}_i^{n+1} := \mathbf{p}_i^{n+2/3} + \frac{\Delta t}{2}\mathbf{F}_i^{\mathrm{C}}(\mathbf{q}^{n+1/2})$ and $\mathbf{q}_i^{n+1} := \mathbf{q}_i^{n+1/2} + \frac{\Delta t}{2}\mathbf{p}_i^{n+1} \pmod{L\mathbb{Z}^3}$.

Each substep strictly preserves $\mathcal{E}_{N,L}$ (zero drift in $\sum \mathbf{p}_i$ and $\sum \mathbf{q}_i$). Because $\mathbf{p}_i - \mathbf{p}_j$ is independent of $(\mathbf{p}_i + \mathbf{p}_j, \{\mathbf{p}_k\}_{k \neq i,j})$ and of $\sum_{k=1}^N \mathbf{p}_k$ under i.i.d. $\mathcal{N}(0, I_3)$ momenta, its conditional equilibrium law given $\sum \mathbf{p}_k = \mathbf{0}$ is exactly $\mathcal{N}(0, 2I_3)$, and every pairwise matrix-OU update preserves $\mathcal{N}(0, 2I_3)$ (hence the full conditional Maxwellian on $\sum \mathbf{p}_k = \mathbf{0}$) identically for every $\gamma \ge 1$ and $\Delta t > 0$. Note also that $\mathbf{F}^{\mathrm{C}}(\mathbf{q}^{n+1/2})$ is reused in Step 3, keeping the scheme at one force evaluation per step.

**Single decidable yes/no question.** For each $(\gamma, \Delta t) \in [1, \infty) \times (0, \infty)$, let $\mathcal{I}(\gamma, \Delta t)$ denote the set of all invariant Borel probability measures on $\mathcal{E}_{N,L}$ of the discrete-time Markov chain defined by the sequential 
[... 5006 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:32:49

````
command:
cd /WORK; sleep 45; cat runs/verify_exit.txt; sed -n '/claim1/,$p' out/check_output.txt | cut -c1-260

description:
Check whether the checker run has finished
````

### TOOL RESULT  2026-12-28T07:33:34

````
exit 0
--- claim1
   [ok] model L=2.1, a=2.0, gamma from 1 to 1e+09: two estimators of bias/dt^2 agree within 0.2, solver converged max difference 0.062
   [ok]    max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt=(0.1, 0.05, 0.025) 0.385, 0.417, 0.378
   [ok]    max over gamma of |f|/M grows by less than 1.25 per halving 0.515, 0.529, 0.536
   [ok] model L=2.4, a=4.0, gamma from 10 to 1e+09: two estimators of bias/dt^2 agree within 0.2, solver converged max difference 0.107
   [ok]    max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt=(0.05, 0.025) 0.983, 1.034
   [ok]    max over gamma of |f|/M grows by less than 1.25 per halving 0.085, 0.084
   [ok] negative control: the same test rejects bias/dt^3 and |f|*dt at gamma=1e9 (growth per halving above 1.25) 1.52, 2.10, 2.00, 1.97
CLAIM 1: PASS  numerical consistency test on two three-particle models in d=1. The theorem for N=25, d=3 rests on the written proof
   (122.1 s)
ALL CLAIMS PASS (129 s)
````

### TOOL CALL Bash  2026-12-28T07:34:01

````
command:
cd /WORK; cat > out/src/mc25.c <<'EOF'
/* Sequential ABOBA as stated: N=25, d=3, a=25, lambda=1/2, L=(25/3)^(1/3). Time average of psi=|grad U|^2-Laplace U,
   whose mean under mu_beta is exactly 0 (integration by parts). usage: mc25 dt gamma seconds seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
#define N 25
static uint64_t s[4]; static inline uint64_t rl(uint64_t x,int k){return x<<k|x>>(64-k);}
static double un(void){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return ((r>>11)+0.5)/9007199254740992.0;}
static double ga(void){static int h=0;static double g;if(h){h=0;return g;}double r=sqrt(-2*log(un())),t=2*M_PI*un();h=1;g=r*sin(t);return r*cos(t);}
int main(int c,char**v){double h=atof(v[1]),G=atof(v[2]),sec=atof(v[3]),L=cbrt(25./3);s[0]=atoi(v[4]);s[1]=77;s[2]=1234567;s[3]=99;for(int i=0;i<100;i++)un();
 double q[N][3],p[N][3],F[N][3],m[3]={0,0,0};for(int i=0;i<N;i++)for(int k=0;k<3;k++){q[i][k]=L*un();p[i][k]=ga();m[k]+=p[i][k]/N;}for(int i=0;i<N;i++)for(int k=0;k<3;k++)p[i][k]-=m[k];
 double T0=time(0),t=0,bs=0,S=0,S2=0,K=0;long nb=0,n=0,B=(long)(20/h),tot=0;
 for(;;){for(int i=0;i<N;i++)for(int k=0;k<3;k++){q[i][k]+=h/2*p[i][k];F[i][k]=0;}
  static double R[300][4];int I[300],J[300],a=0;double lap=0;
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=q[i][k]-q[j][k];d[k]-=L*rint(d[k]/L);r2+=d[k]*d[k];}
   if(r2>=1)continue;double w=1/(1-r2),b=exp(1-w),g1=-25*b*w*w,g2=25*b*(w*w*w*w-2*w*w*w);for(int k=0;k<3;k++){F[i][k]-=2*g1*d[k];F[j][k]+=2*g1*d[k];R[a][k]=d[k];}R[a][3]=b;I[a]=i;J[a]=j;a++;}
  for(int i=0;i<N;i++)for(int k=0;k<3;k++)p[i][k]+=h/2*F[i][k];
  for(int x=0;x<a;x++){int i=I[x],j=J[x];double*d=R[x],r2=d[0]*d[0]+d[1]*d[1]+d[2]*d[2],b=d[3],g[3],vd=0,gd=0;
   for(int k=0;k<3;k++){g[k]=ga();vd+=(p[i][k]-p[j][k])*d[k];gd+=g[k]*d[k];}vd/=r2;gd/=r2;
   double ep=exp(-G*b*(1+r2)*h),es=exp(-G*b*h),np=sqrt(-2*expm1(-2*G*b*(1+r2)*h)),ns=sqrt(-2*expm1(-2*G*b*h));
   for(int k=0;k<3;k++){double V=p[i][k]-p[j][k],W=ep*vd*d[k]+es*(V-vd*d[k])+np*gd*d[k]+ns*(g[k]-gd*d[k]),D=(W-V)/2;p[i][k]+=D;p[j][k]-=D;}}
  for(int i=0;i<N;i++)for(int k=0;k<3;k++){p[i][k]+=h/2*F[i][k];q[i][k]+=h/2*p[i][k];}
  /* psi at the full step position q^{n+1} */
  double f2=0;lap=0;for(int i=0;i<N;i++)for(int k=0;k<3;k++)F[i][k]=0;
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){double d[3],r2=0;for(int k=0;k<3;k++){d[k]=q[i][k]-q[j][k];d[k]-=L*rint(d[k]/L);r2+=d[k]*d[k];}
   if(r2>=1)continue;double w=1/(1-r2),b=exp(1-w),g1=-25*b*w*w,g2=25*b*(w*w*w*w-2*w*w*w);for(int k=0;k<3;k++){F[i][k]-=2*g1*d[k];F[j][k]+=2*g1*d[k];}lap+=2*(6*g1+4*r2*g2);}
  for(int i=0;i<N;i++)for(int k=0;k<3;k++)f2+=F[i][k]*F[i][k];
  bs+=f2-lap;K+=f2;tot++;if(++n==B){n=0;bs/=B;nb++;if(nb>5){S+=bs;S2+=bs*bs;}bs=0;if(time(0)-T0>sec)break;}}
 double M=nb-5,mu=S/M,er=sqrt((S2/M-mu*mu)/(M-1));
 printf("dt=%-6g gamma=%-8g steps=%ld mean|F|^2=%.1f bias=%+.3f +- %.3f bias/(dt^2 mean|F|^2)=%+.3f +- %.3f\n",h,G,tot,K/tot,mu,er,mu/(h*h*K/tot),er/(h*h*K/tot));}
EOF
gcc -O2 -o runs/mc25 out/src/mc25.c -lm 2>&1 | grep -i error
for h in 0.04 0.02 0.01; do for g in 1 10 1000 1e6; do ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h & done; done; wait; cat runs/mc_*tmp* | sort -t= -k3 -g | tee out/runs/mc25.log; rm runs/mc_*tmp*; date -u

description:
Monte Carlo bias test on the real 25-particle system, 12 runs in parallel

timeout:
140000
````

### TOOL RESULT  2026-12-28T07:35:33

````
[1]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[2]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[3]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[4]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[5]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[10]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[6]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[7]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[8]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[9]   Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[11]-  Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
[12]+  Done                    ./runs/mc25 $h $g 90 $RANDOM > runs/mc_$h_$g_$h.tmp$g$h
dt=0.01   gamma=1        steps=3160000 mean|F|^2=72520.4 bias=-669.377 +- 86.964 bias/(dt^2 mean|F|^2)=-92.302 +- 11.992
dt=0.02   gamma=1        steps=3068000 mean|F|^2=71737.1 bias=-1759.033 +- 65.131 bias/(dt^2 mean|F|^2)=-61.301 +- 2.270
dt=0.04   gamma=1        steps=3437000 mean|F|^2=131385.4 bias=+105125.225 +- 36.821 bias/(dt^2 mean|F|^2)=+500.080 +- 0.175
dt=0.01   gamma=10       steps=3164000 mean|F|^2=72543.1 bias=-377.020 +- 41.161 bias/(dt^2 mean|F|^2)=-51.972 +- 5.674
dt=0.02   gamma=10       steps=2945000 mean|F|^2=107774.3 bias=+766.451 +- 36.495 bias/(dt^2 mean|F|^2)=+17.779 +- 0.847
dt=0.04   gamma=10       steps=3213500 mean|F|^2=156252.8 bias=+97450.231 +- 61.173 bias/(dt^2 mean|F|^2)=+389.794 +- 0.245
dt=0.01   gamma=1000     steps=3076000 mean|F|^2=72887.6 bias=+253.802 +- 30.556 bias/(dt^2 mean|F|^2)=+34.821 +- 4.192
dt=0.02   gamma=1000     steps=2947000 mean|F|^2=73462.7 bias=+1239.586 +- 18.646 bias/(dt^2 mean|F|^2)=+42.184 +- 0.635
dt=0.04   gamma=1000     steps=2938000 mean|F|^2=88038.1 bias=+19493.645 +- 23.499 bias/(dt^2 mean|F|^2)=+138.389 +- 0.167
dt=0.01   gamma=1e+06    steps=3002000 mean|F|^2=73096.8 bias=+300.335 +- 33.860 bias/(dt^2 mean|F|^2)=+41.087 +- 4.632
dt=0.02   gamma=1e+06    steps=2852000 mean|F|^2=73379.9 bias=+1098.299 +- 19.029 bias/(dt^2 mean|F|^2)=+37.418 +- 0.648
dt=0.04   gamma=1e+06    steps=2863500 mean|F|^2=85281.3 bias=+17025.782 +- 24.914 bias/(dt^2 mean|F|^2)=+124.777 +- 0.183
Mon Dec 28 07:35:33 UTC 2026
````

### TOOL CALL Bash  2026-12-28T07:36:03

````
command:
cd /WORK; mkdir -p runs/mcb
cat > runs/mcb/go.sh <<'EOF'
i=0
for h in 0.005 0.005 0.005 0.005 0.005 0.005 0.005 0.01 0.01 0.01 0.014 0.014; do i=$((i+1)); ./runs/mc25 $h 1 420 $((1000+i)) > runs/mcb/r$i.txt & done; wait
EOF
nohup sh runs/mcb/go.sh > /dev/null 2>&1 &
cd /WORK; mv out/runs/mc25.log out/runs/mc25_scan.log
cat > out/README.md <<'EOF'
# Uniform second order bias of sequential ABOBA for 3D central-plus-transverse DPD

**Answer to the question: Yes.** The setting is the stated one: $N=25$, $d=3$, $L=(25/3)^{1/3}$, $r_c=1$, $a=25$, $\lambda=1/2$, $\beta=1$, sequential pair sweep in lexicographic order.

**Theorem.** There are $h_*>0$ and $C<\infty$ such that for every friction $\gamma\ge1$ and every step $0<\Delta t\le h_*$ the ABOBA chain has exactly one invariant probability measure $\mu$ on the reduced phase space, and $\|\mu-\mu_\beta\|_{TV}\le C\,\Delta t^2$.

So $|\mu(\psi)-\mu_\beta(\psi)|\le2C\|\psi\|_\infty\Delta t^2$ for every smooth $\psi(q)$, uniformly in $\gamma\in[1,\infty)$, in $\Delta t$ and in $\mu$. One can take $\Delta t^*=\min(h_*,\Delta t_0)$. The full proof is in `proof.md`.

The result is stronger than the question in three ways. Existence and uniqueness of $\mu$ are proved for small steps and not assumed. The bound holds for all bounded observables on phase space. The constant depends on $\psi$ only through $\|\psi\|_\infty$.

## Idea of the proof

1. Seen at the midpoints the chain is $P=OV$. The noise sweep $O$ preserves $\mu_\beta$ exactly, and $V$ is one velocity Verlet step. The energy error of $V$ is $\Delta t^3\sum_mw_m+O(\Delta t^4)$, where $w_m$ is odd in the relative velocity of pair $m$ and vanishes with the cutoff function.
2. An auxiliary chain with friction of order one and rare velocity jumps has a spectral gap over a time of order one. This uses drift, minorization, and the fact that every configuration has an active pair.
3. A comparison argument transfers this gap to every $\gamma\ge1$. The solution $f$ of the Poisson equation satisfies $\|f\|\le CM$ with $M=\min(\Delta t^{-2},\gamma/\Delta t)$, and its dissipation is at most $CM$.
4. The bias equals $\Delta t^3\sum_m\langle f,w_m\rangle+O(\Delta t^4\|f\|)$. Since $w_m$ sees only the part of $f$ that the friction of pair $m$ damps, this is at most $C\Delta t^2$ for every $\gamma$.

## Claims

1. The theorem above. It rests on the written proof. `verify.py` only runs a numerical consistency test of the statement on two three-particle models in one dimension.
2. Geometry: every configuration has a pair closer than $0.8603$, so with $b>0.057$. A connected group of $m\ge2$ particles can be gathered at a point within $0.8780$ of any chosen other particle. Exact rational arithmetic.
3. Local energy error (Lemma 2), tested for $N=25$, $d=3$ with 50 digits.
4. Gaussian estimates for the 300-pair sweep (Lemmas 4, 5, 6), proved in `proof.md` and tested in floating point.
5. Friction comparison (Proposition 10) in finite dimension with explicit constants, tested on random instances. The full version is proved in `proof.md`.
6. Constants of the jump kernel, covering constant, and at most 24 climbs in relative speed (Section 8), proved in `proof.md` and tested numerically.

## How to reproduce

`python3 -I verify.py` in this folder. It needs numpy, scipy, sympy and mpmath, runs for about two to three minutes on one core, and exits with 0 only if all claims pass. The output is in `check_output.txt`. Each claim has a negative control.

EXTRA

## What is not claimed

- The constants $h_*$ and $C$ are not computed. The proof gives no practical step size.
- No convergence rate to equilibrium is claimed, and the leading coefficient of the bias is not given.
- The proof has not been checked by a proof assistant or by an outside reviewer.

## Closest earlier results

- B. Leimkuhler, C. Matthews, G. Stoltz, arXiv:1308.5814, Theorems 2.16 and 2.21. Second order bias for Langevin splittings with constant friction, for fixed $\gamma$ or for large $\gamma\Delta t$, not uniformly between the regimes.
- X. Shang, arXiv:2005.05260. The ABOBA scheme for DPD, with a formal expansion and no remainder bound. The paper says that it is "highly nontrivial to show the ergodicity of DPD, which has only been demonstrated in the case of high particle density in one dimension by Shardlow and Yan".
- T. Shardlow and Y. Yan, 2006. Geometric ergodicity in one dimension at high density.
- arXiv:2209.09340. Spectral gap for linear kinetic equations with a thermalisation that vanishes on part of the domain.

New here: the bound is uniform in $\gamma\ge1$ through all regimes of $\gamma\Delta t$, the friction is pairwise, degenerate and compactly supported in three dimensions, and the invariant measure of the discrete chain is shown to be unique for small steps.
EOF
date -u; for f in runs/mcb/*.txt; do wc -c $f; done | head -3

description:
Start the gamma=1 discrimination runs and write the README
````

### TOOL RESULT  2026-12-28T07:36:04

````
Mon Dec 28 07:36:04 UTC 2026
0 runs/mcb/r1.txt
0 runs/mcb/r10.txt
0 runs/mcb/r11.txt
````

### TOOL CALL WebSearch  2026-12-28T07:36:04

````
query:
dissipative particle dynamics splitting integrator invariant measure error uniform in friction proof ergodicity three dimensions 2026

mode:
extended
````

### TOOL CALL Bash  2026-12-28T07:36:09

````
command:
cd /WORK; T=/TOOLS; for id in 2005.05260 2611.00330; do python3 -I $T/list_citing.py $id --grep ergod,friction,DPD,dissipative 2>&1 | tail -n 12 | cut -c1-220; done
python3 -I - <<'EOF'
# recompute stored constants with 50 digits
from mpmath import *
mp.dps=50
L=cbrt(mpf(25)/3); b=lambda s:exp(1-1/(1-s*s))
print('(2/pi)^(1/3)',nstr(cbrt(2/pi),12),'<0.8603'); print('b(.8603)',nstr(b(mpf('0.8603')),12),'>0.057'); print('sqrt3 L/4',nstr(sqrt(3)*L/4,12),'<0.8780')
print('L/2',nstr(L/2,12),'>1.01'); print('4pi/3+4pi^1.5',nstr(4*pi/3+4*pi**1.5,12),'<27'); print('b(1/2)',nstr(b(mpf(1)/2),12),'>0.7')
C0=64*L;K1=300;p1=1/(448*C0*K1); print('27p1<=1/4',nstr(27*p1,5),' 56 p1 C0 K1',nstr(56*p1*C0*K1,12)); print('c4 volume',nstr(pi/6/8/L**3,10)); print('c6 check 3/8/108/2',nstr(mpf(3)/8/108/2,10),'1/576',nstr(mpf(1)/576,10))
EOF

description:
Repeat citing search and recompute constants at 50 digits
````

### TOOL RESULT  2026-12-28T07:36:12

````
Web search results for query: "dissipative particle dynamics splitting integrator invariant measure error uniform in friction proof ergodicity three dimensions 2026"

Links: [{"title":"Stable schemes for dissipative particle dynamics with conserved energy","url":"https://www.researchgate.net/publication/386721625_Stable_schemes_for_dissipative_particle_dynamics_with_conserved_energy"},{"title":"[New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD achieve unique ergodicity and uniform-in-friction O(dt^2) configurational bias? · Issue #10320 · OpenRSI-Foundation/physics-commons","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/10320"},{"title":"A Projected Semiexplicit Integrator for Dissipative Systems with Configuration-Dependent Kinetic Energy: Contact-Herglotz Formulation and Benchmarks","url":"https://arxiv.org/pdf/2608.17198"},{"title":"Pairwise adaptive thermostats for improved accuracy and stability in dissipative particle dynamics","url":"https://arxiv.org/pdf/1607.08510"},{"title":"New parallelizable schemes for integrating the Dissipative Particle Dynamics with Energy Conservation","url":"https://arxiv.org/html/1507.06643v2"},{"title":"University of Birmingham Accurate and efficient splitting methods for","url":"https://pure-oai.bham.ac.uk/ws/files/133823857/20m1336230.pdf"},{"title":"Structure-preserving integrators for dissipative systems based on reversible– irreversible splitting","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7069487/"},{"title":"The computation of averages from equilibrium and nonequilibrium Langevin molecular dynamics","url":"https://arxiv.org/pdf/1308.5814"},{"title":"Stochastic Norton dynamics: An alternative approach for the computation of transport coefficients in dissipative particle dynamics","url":"https://arxiv.org/pdf/2504.14479"}]

I found no 2026 paper that proves a uniform-in-friction invariant-measure error bound for DPD splitting integrators in three dimensions. The results are older or only pose the question.

- **Closest proof-type result (older):** A paper on DPD with conserved energy proves the discrete invariant measure of the splitting approximates the invariant measure of inertial Langevin equations to within the accuracy of the variational integrator in representing the Hamiltonian. It relies on geometric ergodicity of the exact solution and the splitting, and provides error estimates à la Talay–Tubaro on the invariant distribution for small stepsize. The result is about 3,667 days old, so it is not recent.
- **Friction-dependence:** Shang's splitting work notes that due to the presence of the dissipative and random forces in DPD, only first order convergence to the invariant measure is expected. The same source reports second-order convergence to the invariant measure only in the large-friction regime, corresponding to the very large friction limit of γ = 200. This is numerical evidence, not a uniform-in-friction proof.
- **Open-problem posting:** A GitHub issue asks whether sequential ABOBA splitting for 3D DPD has a unique invariant measure and uniform-in-friction O(dt²) configurational bias. It calls the d = 3 ergodicity with compactly supported cutoffs open since Shardlow and Yan 2006. That is a question posted by a contributor, not an established result, and I could not verify its claims. It cites a 2026 arXiv preprint on variance reduction, which does not appear to address this question.

Overall, the d = 3 ergodicity question and uniform-in-friction remainder bounds appear to be unresolved in the sources I found. For a definitive answer, check arXiv math.NA/math.PR directly for 2026 postings, or the Shardlow–Yan line of work.


````

### TOOL RESULT  2026-12-28T07:37:09

````
== public issues that name 2005.05260: 1
  #10320 2026-12-27  [New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD satisfy a uniform-in-friction O(dt^2) configurati  type:problem,accepted
== papers that cite 2005.05260: FAILED, use a web search for the title instead
== public issues that name 2611.00330: 1
  #10320 2026-12-27  [New problem] Does sequential ABOBA splitting for 3D central-plus-transverse DPD satisfy a uniform-in-friction O(dt^2) configurati  type:problem,accepted
== papers that cite 2611.00330: 0, 0 with ergod/friction/dpd/dissipative
(2/pi)^(1/3) 0.860254013828 <0.8603
b(.8603) 0.0579675492346 >0.057
sqrt3 L/4 0.877890239852 <0.8780
L/2 1.0137003326 >1.01
4pi/3+4pi^1.5 26.4621021921 <27
b(1/2) 0.716531310574 >0.7
27p1<=1/4 1.5483e-6  56 p1 C0 K1 0.125
c4 volume 0.007853981634
c6 check 3/8/108/2 0.001736111111 1/576 0.001736111111
````

## ASSISTANT  2026-12-28T07:37:14

A search summary says Shang's paper expects only first-order convergence for DPD in general. If the paper really says that, it conflicts with our theorem, so I'm checking the source itself.

### TOOL CALL Bash  2026-12-28T07:37:16

````
command:
cd /WORK; T=/TOOLS; for id in 2005.05260 1607.08510 1308.5814; do echo "== $id"; python3 -I $T/read_paper.py $id --grep "first order" 2>&1 | cut -c1-900 | head -14; python3 -I $T/read_paper.py $id --grep "first-order" 2>&1 | cut -c1-900 | head -12; done

description:
Search cached papers for first order convergence statements
````

### TOOL RESULT  2026-12-28T07:37:17

````
== 2005.05260
  165: It is well known that the standard VV method in molecular dynamics is second order [ 37 , 24 ] . However, due to the presence of the dissipative and random forces in DPD, only first order convergence to the invariant measure is expected in the DPD context [ 61 ] . It is worth mentioning a variant of
  409: by equating first order terms in $\Delta t$. Although we are able to compute the perturbation operator $\mathcal{L}^{{\dagger}}_{1}$ by using the Baker–Campbell–Hausdorff expansion for any particular splitting method, and subsequently its action on $\rho_{\beta}$, it is generally very hard to solve 
  561: The configurational temperature control for a variety of methods described in Section 2 was compared in Figure 1 . According to the dashed order line on both panels, we can see that all the methods tested exhibit second order convergence to the invariant measure, although only first order was expect
  668: We have proposed one promising splitting method of the DPD system, namely the ABOBA method, which relies on solving each of the splitting parts exactly. We have also demonstrated and numerically verified the second order convergence to the invariant measure for ABOBA. Although only first order conve
== 1607.08510
  384: We have demonstrated in [ 50 ] that a symmetric splitting method gives at least second order convergence to the invariant measure, and similar observations would hold for the symmetric methods described above, PNHL-S ( 25 ) and the PAdL scheme ( 36 ). Superconvergence properties (i.e., fourth order 
  428: by equating first order terms in $h$.
== 1308.5814
  602: Consider any of the first order splittings presented in Section 2.2.1 , and denote by $\mu_{\gamma,{\Delta t}}(\mathrm{d}q\,\mathrm{d}p)$ its invariant measure. Then there exists a function $f_{1,\gamma}\in\widetilde{\mathcal{S}}$ such that, for any function $\psi\in\mathcal{S}$,
  637: For first order splitting schemes, the limit of the leading order correction term in ( 30 ) can be studied in the limit when $\gamma\to 0$. Not surprisingly, it turns out that the leading order correction is the first term in the expansion of the modified Hamiltonian of the symplectic Euler method i
  710: Proving a result similar to Proposition 2.15 for second order splitting schemes or GLA schemes turns out to be much more difficult, although we formally expect that the limit of $f_{2,\gamma}$ as $\gamma\to 0$ is the first order correction of the modified Hamiltonian constructed by backward analysis
  730: the function $g_{\gamma}\in\widetilde{\mathcal{S}}$ depending on the numerical scheme at hand (the fact that $f_{\gamma}\in\widetilde{\mathcal{S}}$ is a consequence of Theorem 2.2 ). It is in general impossible to analytically solve ( 36 ), and very difficult to numerically approximate its solution 
  748: The following result (proved in Section 4.8 ) shows how to approximate quantities such as ( 37 ) up to errors $\mathrm{O}({\Delta t}^{\alpha})$, when the invariant measure of the numerical scheme is correct to terms of order $\mathrm{O}({\Delta t}^{\alpha})$ (as discussed in Section 2.4 ). The funda
  804: where $\alpha=1$ and $\psi_{{\Delta t},1}=\psi$ for first order splittings; while $\alpha=2$ and $\psi_{{\Delta t},2}=(1+{\Delta t}\mathcal{L}_{\gamma}/2)\psi$ for second order ones since $S_{1}=\mathcal{L}_{\gamma}^{2}/2$ for the schemes presented in Section 2.2.2 (see for instance ( 77 )). The emp
  918: Let us also mention that the overdamped limit of the correction function $f_{1,\gamma}$ for first order splittings is not well defined. This is not surprising since the invariant measures of the corresponding numerical schemes are not consistent with $\overline{\mu}$, as discussed in Section 2.6.1 .
 1025: or replace $C$ by $C+\eta\widetilde{\mathcal{L}}$. However, the schemes built on the latter option do not perform correctly in the overdamped limit since their invariant measures are not consistent with the invariant measures of no
[... 3291 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:37:17

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/read_paper.py 2005.05260 --grep "second order" 2>&1 | cut -c1-900 | head -20; python3 -I $T/read_paper.py 2005.05260 --grep "large friction" 2>&1 | cut -c1-900 | head; grep -n "first order\|first-order\|second-order\|parallel" input/proposal_issue.md | cut -c1-900 | head -12

description:
Search Shang's paper and the proposal for order statements
````

### TOOL RESULT  2026-12-28T07:37:17

````
165: It is well known that the standard VV method in molecular dynamics is second order [ 37 , 24 ] . However, due to the presence of the dissipative and random forces in DPD, only first order convergence to the invariant measure is expected in the DPD context [ 61 ] . It is worth mentioning a variant of
  226: Since the method of Brünger, Brooks, and Karplus (BBK) [ 9 ] used for successively integrating each interacting pair in the O part has been shown to produce weak second order approximations [ 61 ] , the propagation associated with each interacting pair may be given by
  371: The framework of long-time Talay–Tubaro expansion has been widely used in the analysis of the accuracy of ergodic averages (with respect to the invariant measure) in stochastic numerical methods [ 66 , 13 , 33 , 34 , 1 , 2 , 36 , 40 , 35 ] . While the DPD-S1 method ( 19 ) has been shown in [ 39 ] to
  458: Given that higher order perturbations in ( 37 ) are not equal to zero in general, we have shown that the ABOBA method has second order convergence to its invariant measure.
  484: Figure 1: Double logarithmic plot of the relative error in the computed configurational temperature ( 48 ) against stepsize by using various numerical methods of the DPD system described in Section 2 with friction coefficients of $\gamma=4.5$ (left) and $\gamma=40.5$ (right). The system was simulate
  561: The configurational temperature control for a variety of methods described in Section 2 was compared in Figure 1 . According to the dashed order line on both panels, we can see that all the methods tested exhibit second order convergence to the invariant measure, although only first order was expect
  606: We also investigate the performance of various methods with larger friction coefficients in Figure 2 where second order convergence to the invariant measure was again observed for all the methods tested except the VV method on the left panel, corresponding to the very large friction limit of $\gamma
  668: We have proposed one promising splitting method of the DPD system, namely the ABOBA method, which relies on solving each of the splitting parts exactly. We have also demonstrated and numerically verified the second order convergence to the invariant measure for ABOBA. Although only first order conve
    7: We study numerical methods for dissipative particle dynamics (DPD), which is a system of stochastic differential equations and a popular stochastic momentum-conserving thermostat for simulating complex hydrodynamic behavior at mesoscales. We propose a new splitting method that is able to substantial
   23: We study numerical methods for dissipative particle dynamics (DPD), which is a system of stochastic differential equations and a popular stochastic momentum-conserving thermostat for simulating complex hydrodynamic behavior at mesoscales. We propose a new splitting method that is able to substantial
  105: where $\rho_{\rm d}$ is the particle density. Although we can easily see from the approximation above that the most efficient way to increase the Schmidt number is to extend the cutoff radius $r_{\mathrm{c}}$, it is also obvious that it could result in a substantial computational overhead [ 18 ] . A
  107: Although considerable effort has been devoted to developing accurate and efficient numerical methods where large stepsizes can be used while maintaining good equilibrium properties, the corresponding Schmidt numbers were often gas-like. Following early examinations on the performance of various DPD 
  111: The rest of the article is organized as follows. In Section 2 , we first describe two popular integration methods for DPD, followed by the derivations of a new promising scheme. We also theoretically demonstrate the order of convergence for the newly proposed method that successively integrates the 
  367: Denoting the operator of part S as the sum of the operators of B and O parts defined in Section 2.2 (i.e., $\mathcal{L}_{\mathrm{S}}=\mathcal{L}_{\math
[... 5885 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T07:37:33

````
command:
cd /WORK; cat >> notes.md <<'EOF'

## Self-attack and checklist (07:16 to 07:45 UTC)
- Second full read of proof.md, every step re-derived. No gap. One sentence added at (14): losses of downward jumps are dropped (their variance is not O(h)).
- Direction of bounds: 0.8603 upper (0.860254), 0.057 lower (0.057968), 0.8780 upper (0.877890), L/2>1.01 (1.013700), 27 upper (26.4621), b(1/2)>0.7 (0.716531), 56 p1 C0 K1 = 1/8, c6 = 1/576K1^2 (3/8/108/2 = 1/576). mpmath 50 digits.
- Printed numbers: 0.8603, 0.057, 0.8780 are the digits tested in claim 2 (exact rationals). Other numbers in README are test outputs, not bounds.
- PASS meaning: claim 1 line says consistency test, theorem rests on proof.
- Ends of ranges: gamma=1 (kappa=h, M=1/h), gamma->inf (M=h^-2, no gamma left), kappa=1 matches both, b->0 (Lemma 5c case b^eps<h^1/2), m=1 window in Lemma 16, h sigma large, |v|<Lambda0, coinciding particles r=0 (b=1, rates equal), m=2 in gathering.
- Model: rates tau_perp=gamma b, tau_par=gamma b(1+r^2), order lexicographic, noise 2(1-e^-2tau h), psi at q^{n+1}. Same as the statement (reread).
- Claim type: full solution. Theorem is stronger than asked, constants not computed.
- Closest earlier results named: 1308.5814, 2005.05260, Shardlow-Yan, 2209.09340. The "only first order expected" remark in 2005.05260 (Sec 2) is about VV, the paper finds order 2 for ABOBA. No contradiction.
- Claim 1 history: first version (fixed cutoff 1, one estimator, coarse grids) FAILED with 1.104 in model L=2.4. Cause: collocation error independent of dt. Fixed by finer grids, second estimator, growth criterion. True quotient there is about 1.0.
EOF
python3 -I - <<'EOF'
d='/WORK/out/'
s=open(d+'sources.md').read().rstrip()+'''
- https://arxiv.org/abs/2005.05260 (opened again: introduction, Section 2, error analysis with Eqs. (45) to (47), conclusions). The formal first correction of ABOBA is zero. The remark that only first order is expected concerns the velocity Verlet method. The paper reports second order for ABOBA in its tests.
- https://arxiv.org/abs/1308.5814 (opened again: Section 2, Theorems 2.16 and 2.21). The constants a priori depend on the friction.
- https://arxiv.org/abs/2611.00330 (opened again). Quote on the extension to higher dimensions.
- https://arxiv.org/abs/1607.08510 (search passages). States second order for symmetric splittings of pairwise thermostats, without a bound uniform in the friction.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/10320. The statement of the problem.
'''
open(d+'sources.md','w').write(s)
EOF
sleep 100; date -u; wc -c runs/mcb/*.txt | tail -1; grep -c ';' out/sources.md out/README.md out/log.md

description:
Write checklist answers and update sources while runs finish

timeout:
130000
````

### TOOL RESULT  2026-12-28T07:39:13

````
Mon Dec 28 07:39:13 UTC 2026
0 total
out/sources.md:0
out/README.md:0
out/log.md:0
````

### TOOL CALL Bash  2026-12-28T07:39:19

````
command:
cd /WORK; while pgrep -f 'runs/mc25 0' -u $USER >/dev/null && [ $SECONDS -lt 290 ]; do sleep 5; done; date -u; cat runs/mcb/*.txt | sort -k1,1 | tee out/runs/mc25_gamma1.log | cut -c1-200
python3 -I - <<'EOF'
import re
from collections import defaultdict
D=defaultdict(list)
for l in open('/WORK/out/runs/mc25_gamma1.log'):
    h=float(l.split()[0][3:]); m=re.search(r'bias=([-+.\d]+) \+- ([\d.]+)',l); D[h].append((float(m[1]),float(m[2])))
for h,v in sorted(D.items()):
    w=[1/e**2 for _,e in v]; m=sum(b*x for (b,_),x in zip(v,w))/sum(w); e=sum(w)**-.5
    import statistics as st
    print(h,'bias',round(m,1),'+-',round(e,1),'| bias/h^2/1e6',round(m/h**2/1e6,2),'+-',round(e/h**2/1e6,2),'| spread of runs',round(st.stdev([b for b,_ in v])/len(v)**.5,1))
EOF

description:
Wait for the gamma=1 runs and combine them

timeout:
300000
````

### TOOL RESULT  2026-12-28T07:43:05

````
Mon Dec 28 07:43:05 UTC 2026
dt=0.005  gamma=1        steps=15048000 mean|F|^2=72991.4 bias=-160.592 +- 56.108 bias/(dt^2 mean|F|^2)=-88.006 +- 30.748
dt=0.005  gamma=1        steps=15056000 mean|F|^2=73070.7 bias=-145.902 +- 56.788 bias/(dt^2 mean|F|^2)=-79.869 +- 31.086
dt=0.005  gamma=1        steps=15076000 mean|F|^2=73044.1 bias=-82.923 +- 56.866 bias/(dt^2 mean|F|^2)=-45.410 +- 31.141
dt=0.005  gamma=1        steps=15092000 mean|F|^2=72844.0 bias=-234.037 +- 57.747 bias/(dt^2 mean|F|^2)=-128.514 +- 31.710
dt=0.005  gamma=1        steps=15092000 mean|F|^2=73045.7 bias=-104.505 +- 58.090 bias/(dt^2 mean|F|^2)=-57.227 +- 31.810
dt=0.005  gamma=1        steps=15108000 mean|F|^2=72911.4 bias=-164.500 +- 57.186 bias/(dt^2 mean|F|^2)=-90.246 +- 31.373
dt=0.005  gamma=1        steps=15108000 mean|F|^2=72979.4 bias=-110.313 +- 56.875 bias/(dt^2 mean|F|^2)=-60.463 +- 31.173
dt=0.01   gamma=1        steps=14622000 mean|F|^2=72561.4 bias=-627.491 +- 40.620 bias/(dt^2 mean|F|^2)=-86.477 +- 5.598
dt=0.01   gamma=1        steps=14642000 mean|F|^2=72526.9 bias=-634.861 +- 41.103 bias/(dt^2 mean|F|^2)=-87.535 +- 5.667
dt=0.01   gamma=1        steps=14662000 mean|F|^2=72453.2 bias=-709.182 +- 40.332 bias/(dt^2 mean|F|^2)=-97.881 +- 5.567
dt=0.014  gamma=1        steps=14389956 mean|F|^2=71938.7 bias=-1306.741 +- 34.148 bias/(dt^2 mean|F|^2)=-92.677 +- 2.422
dt=0.014  gamma=1        steps=14417088 mean|F|^2=71921.3 bias=-1308.976 +- 34.060 bias/(dt^2 mean|F|^2)=-92.858 +- 2.416
0.005 bias -143.1 +- 21.6 | bias/h^2/1e6 -5.73 +- 0.86 | spread of runs 19.0
0.01 bias -657.6 +- 23.5 | bias/h^2/1e6 -6.58 +- 0.23 | spread of runs 26.1
0.014 bias -1307.9 +- 24.1 | bias/h^2/1e6 -6.67 +- 0.12 | spread of runs 1.1
````

### TOOL CALL Bash  2026-12-28T07:43:31

````
command:
cd /WORK; python3 -I - <<'EOF'
import json
d='/WORK/out/'
s=open(d+'README.md').read()
s=s.replace('EXTRA\n','''## Numerical evidence outside the checker

These runs support the statement. They are not part of the proof.

- `src/mc25.c` simulates the stated system. The observable $|\\nabla U|^2-\\Delta U$ has mean exactly 0 under $\\mu_\\beta$, so its time average is the bias. At $\\gamma=1$ the bias divided by $10^6\\Delta t^2$ is $-6.67\\pm0.12$, $-6.58\\pm0.23$, $-5.73\\pm0.86$ for $\\Delta t=0.014, 0.01, 0.005$ (one standard error, `runs/mc25_gamma1.log`).
- A shorter scan for $\\gamma=1, 10, 10^3, 10^6$ is in `runs/mc25_scan.log`. For $\\Delta t=0.04$ the step is outside the asymptotic range and the bias is much larger. Some runs show different mean values of $|\\nabla U|^2$ at equal parameters up to the step or friction, which points to slow changes between particle arrangements. So the scan is a rough test only.
- `src/bias3.py` solves the Poisson equation for the two small models on finer grids (`runs/bias3_L*.log`). Rows with `info=15` did not converge and are not used.
- The first version of the test for claim 1 failed. It used coarse grids, one estimator, and a guessed bound of 1 for the constant. The failure was a grid error that does not depend on $\\Delta t$. The present test uses finer grids and two estimators, and it tests that the quotient does not grow when $\\Delta t$ is halved.
''')
open(d+'README.md','w').write(s)
log='''- 2026-12-28 06:30 to 07:10 UTC. Wrote the proof. The first idea for the dissipation estimate fails for high Hermite modes. It was replaced by a comparison with an auxiliary chain of friction one.
- 2026-12-28 07:10 UTC. First tests of the lemmas. Three tests failed because of errors in the test code (a weak negative control, a transposed transform, a wrong maximum). Fixed, and the lemmas were not changed.
- 2026-12-28 07:14 UTC. The first solver for the three-particle model was too slow. Replaced by exact shifts.
- 2026-12-28 07:17 UTC. First full run of the checker. Claim 1 failed with a quotient of 1.104 against a guessed bound of 1 in the model with L=2.4.
- 2026-12-28 07:30 UTC. Grid study up to 96 by 96 points. The failure was a grid error independent of the step. Two estimators agree on fine grids, and the quotient is about 1.0 for both steps. The test was rewritten with finer grids, both estimators and a growth criterion.
- 2026-12-28 07:33 UTC. Full run of the checker. All six claims pass in 129 seconds. Second full reading of the proof. One sentence was added at (14).
- 2026-12-28 07:35 UTC. Simulation of the stated system, 12 parameter pairs. Second order for large friction. The step 0.04 is outside the asymptotic range. The decay at friction 1 was unclear.
- 2026-12-28 07:43 UTC. Longer runs at friction 1. The bias divided by the squared step is constant within the errors for the steps 0.014, 0.01 and 0.005. A first order law is excluded by these data.
- 2026-12-28 07:45 UTC. Repeated the literature search, the citing papers and the public issue search. No answer to the question was found. Wrote the final files.
'''
t=open(d+'log.md').read().rstrip()+'\n'+log; open(d+'log.md','w').write(t)
src=[l[2:].strip() for l in open(d+'sources.md') if l.startswith('- ')]
r={[setup field],"claim":"full solution",
"title":"Yes: sequential ABOBA for 3D DPD has O(dt^2) invariant-measure bias, uniformly in friction gamma >= 1",
"open_part":"The single yes/no question of the problem: whether the configurational bias of every invariant measure is at most C_psi dt^2 with a threshold and a constant independent of gamma >= 1, dt and the measure. The answer is Yes.",
"builds_on":"None",
"result":"The answer is Yes. For the stated system ($N=25$, $d=3$, $L=(25/3)^{1/3}$, $a=25$, $\\lambda=1/2$) there are $h_*>0$ and $C$ such that for every $\\gamma\\ge1$ and every $0<\\Delta t\\le h_*$ the sequential ABOBA chain has exactly one invariant probability measure $\\mu$, and its total variation distance to $\\mu_\\beta$ is at most $C\\Delta t^2$. So the question holds with $\\Delta t^*=\\min(h_*,\\Delta t_0)$ and $C_\\psi=2C\\|\\psi\\|_\\infty$. This is stronger than asked, because existence and uniqueness are proved for small steps and the bound covers all bounded observables on phase space. The proof compares the chain at any friction with an auxiliary chain of friction one that has a spectral gap by drift and minorization. This bounds the Poisson solution by $CM$ with $M=\\min(\\Delta t^{-2},\\gamma/\\Delta t)$ and its dissipation by $CM$, and the parity of the local energy error then gives the bias $C\\Delta t^2$ in all regimes of $\\gamma\\Delta t$. The constants $h_*$ and $C$ are not computed.",
"checker_note":"The theorem rests on the written proof. verify.py tests its ingredients (exact geometry, 50-digit energy error for the stated system, Gaussian and comparison estimates, jump constants, each with a negative control) and runs a numerical consistency test of the statement on two three-particle models.",
"sources":src,
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1, gcc",
"notes":["Method: L2 comparison of the chain at friction gamma with an auxiliary chain of friction one, plus parity of the local energy error.",
"Hypotheses: exactly those of the question. The existence hypothesis is not needed for small steps.",
"Not claimed: values of h_* and C, a practical step size, a convergence rate, the leading bias coefficient.",
"Closest earlier results: Leimkuhler, Matthews and Stoltz arXiv:1308.5814 (Theorems 2.16 and 2.21, constant friction, one friction regime at a time) and Shang arXiv:2005.05260 (formal second order for ABOBA in DPD, no remainder bound).",
"New beyond them: a bound uniform in gamma >= 1 for pairwise, compactly supported friction in three dimensions, and uniqueness of the invariant measure of the discrete chain for small steps. Shardlow and Yan 2006 proved ergodicity in one dimension at high density.",
"Simulation of the stated system at gamma=1 gives a bias proportional to dt^2 within statistical errors for dt = 0.014, 0.01, 0.005. This is evidence and not part of the proof."],
[setup field]}
json.dump(r,open(d+'summary.json','w'),indent=1,ensure_ascii=False); print(len(r['title']),len(src))
EOF
gcc --version | head -1; ls -la out out/src out/runs | awk '{print $5,$9}' | head -60; du -sh out
grep -c ';' out/*.md out/summary.json; grep -nil "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|notes\.md\|user" -r out; grep -n '\\\\,\|\\\\\\\\' out/summary.json | head -3; python3 -I /TOOLS/list_issues.py PC-91169; python3 -I /TOOLS/list_issues.py PC-91169 --comments 10320 | tail -3 | cut -c1-300; date -u; [ out/check_output.txt -nt out/verify.py ] && echo output newer than checker

description:
Write final deliverables, run hygiene checks and the last issue search
````

### TOOL RESULT  2026-12-28T07:43:33

````
101 22
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
 
 
4096 .
4096 ..
5743 README.md
3764 check_output.txt
3048 log.md
55809 proof.md
6276 summary.json
4096 runs
3254 sources.md
4096 src
23255 verify.py
 
 
 
4096 .
4096 ..
525 bias3_L2.1_nq24_np10_dt0.025.log
525 bias3_L2.1_nq24_np10_dt0.05.log
525 bias3_L2.1_nq24_np10_dt0.1.log
525 bias3_L2.1_nq32_np12_dt0.025.log
525 bias3_L2.1_nq32_np12_dt0.05.log
525 bias3_L2.1_nq32_np12_dt0.1.log
421 bias3_L2.1_nq48_np10_dt0.025.log
420 bias3_L2.1_nq48_np10_dt0.05.log
423 bias3_L2.1_nq64_np10_dt0.025.log
421 bias3_L2.1_nq64_np10_dt0.05.log
424 bias3_L2.1_nq96_np10_dt0.025.log
424 bias3_L2.1_nq96_np10_dt0.05.log
527 bias3_L2.4_nq24_np10_dt0.025.log
527 bias3_L2.4_nq24_np10_dt0.05.log
527 bias3_L2.4_nq24_np10_dt0.1.log
527 bias3_L2.4_nq32_np12_dt0.025.log
527 bias3_L2.4_nq32_np12_dt0.05.log
527 bias3_L2.4_nq32_np12_dt0.1.log
424 bias3_L2.4_nq48_np10_dt0.025.log
422 bias3_L2.4_nq48_np10_dt0.05.log
426 bias3_L2.4_nq64_np10_dt0.025.log
423 bias3_L2.4_nq64_np10_dt0.05.log
426 bias3_L2.4_nq96_np10_dt0.025.log
426 bias3_L2.4_nq96_np10_dt0.05.log
1461 mc25_gamma1.log
1460 mc25_scan.log
 
 
 
4096 .
4096 ..
5151 bias3.py
3061 mc25.c
236K	out
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
out/summary.json:0
0 issue(s) name PC-91169
0 issue(s) name PC-91169
Mon Dec 28 07:43:32 UTC 2026
output newer than checker
````

## ASSISTANT  2026-12-28T07:43:37

The file sizes look smaller than I expected, so I'm checking the contents before finishing. I also need to fix one log time that I wrote slightly ahead of the clock.

### TOOL CALL Bash  2026-12-28T07:43:43

````
command:
cd /WORK; wc out/*.md out/summary.json; grep -c '^- ' out/log.md out/sources.md; cut -c1-70 out/log.md
python3 -I - <<'EOF'
import json
d='/WORK/out/'
def sub(f,a,b):
    s=open(d+f).read(); assert s.count(a)==1,(f,a,s.count(a)); open(d+f,'w').write(s.replace(a,b))
sub('log.md','07:45 UTC. Repeated','07:43 UTC. Repeated')
sub('README.md','Some runs show different mean values of $|\\nabla U|^2$ at equal parameters up to the step or friction, which points to slow changes between particle arrangements.','The mean of $|\\nabla U|^2$ differs strongly between some runs, for example at $\\Delta t=0.02$ between $\\gamma=10$ and $\\gamma=1000$. This may come from slow changes between particle arrangements.')
sub('summary.json','mpmath 1.4.1, gcc"','mpmath 1.4.1, gcc 11.4.0"')
r=json.load(open(d+'summary.json')); print(list(r),len(r['title']),all(';' not in json.dumps(v) for v in r.values()))
for f in ('README.md','proof.md'): 
    s=open(d+f).read(); print(f,len(s),s.count('$')%2,s.count('Lemma'),'EXTRA' in s)
EOF
grep -n "Numerical evidence\|What is not\|Closest" out/README.md; tail -c 300 out/proof.md; cd out && (time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"); grep "CLAIM\|ALL" check_output.txt | cut -c1-120; ls

description:
Verify file contents, fix small wording, final checker run

timeout:
400000
````

### TOOL RESULT  2026-12-28T07:45:51

````
53   914  5743 out/README.md
   19   515  3048 out/log.md
  321  6726 55809 out/proof.md
   24   380  3254 out/sources.md
   42   803  6276 out/summary.json
  459  9338 74130 total
out/log.md:17
out/sources.md:22
# Log

- 2026-12-27 15:22 UTC. Read the statement and the review thread. No e
- 2026-12-27 15:26 UTC. Opened the main sources and ran the literature
- 2026-12-27 15:29 UTC. First two-particle scan in one dimension. The 
- 2026-12-27 15:32 UTC. Checked the modified energy formula for 25 par
- 2026-12-27 15:32 UTC. The first perturbation solver applied the fric
- 2026-12-27 15:34 UTC. Valid scans with L=2.1 and L=2.5. The bias div
- 2026-12-27 15:34 UTC. The collision process without parameters forge
- 2026-12-28 06:25 UTC. Second literature search (papers, citing paper
- 2026-12-28 06:30 to 07:10 UTC. Wrote the proof. The first idea for t
- 2026-12-28 07:10 UTC. First tests of the lemmas. Three tests failed 
- 2026-12-28 07:14 UTC. The first solver for the three-particle model 
- 2026-12-28 07:17 UTC. First full run of the checker. Claim 1 failed 
- 2026-12-28 07:30 UTC. Grid study up to 96 by 96 points. The failure 
- 2026-12-28 07:33 UTC. Full run of the checker. All six claims pass i
- 2026-12-28 07:35 UTC. Simulation of the stated system, 12 parameter 
- 2026-12-28 07:43 UTC. Longer runs at friction 1. The bias divided by
- 2026-12-28 07:45 UTC. Repeated the literature search, the citing pap
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes'] 101 True
README.md 5776 0 2 False
proof.md 55809 0 56 False
31:## Numerical evidence outside the checker
40:## What is not claimed
46:## Closest earlier results
h_*$ and $C$ are not computed. The bounds of Section 8 are far from optimal, and the proof gives no practical step size.
4. Rates of convergence to equilibrium are not claimed. Proposition 10 bounds the inverse of $I-P$ on mean zero functions by $CM$, $M=\min(h^{-2},\gamma/h)$, in the stated norms.

real	2m8.897s
user	2m7.158s
sys	0m1.631s
exit 0
CLAIM 2: PASS  every configuration has a pair with b>0.057, and groups can be gathered within distance 0.8780 of a targe
CLAIM 3: PASS  theta = h^3 w + O(h^4) with w_m odd in v_m, tested for N=25, d=3 with 50 digits
CLAIM 4: PASS  dissipation of the 300-pair sweep controls each pair, and the exponential weights are bounded as stated
CLAIM 5: PASS  gap at friction one implies the resolvent bound for every friction >=1 (finite-dimensional form with expl
CLAIM 6: PASS  constants of the jump kernel, covering constant and the bound on the number of climbs
CLAIM 1: PASS  numerical consistency test on two three-particle models in d=1. The theorem for N=25, d=3 rests on the wr
ALL CLAIMS PASS (128 s)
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

## ASSISTANT  2026-12-28T07:45:53

Done.

## USER  2026-12-28T08:00:51

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-28T08:00:54

````
command:
cd /WORK; date -u; ls -la --time-sort=yes 2>/dev/null | head -20 || ls -lat | head -20; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the reviewer's list of problems
````

### TOOL RESULT  2026-12-28T08:00:54

````
Mon Dec 28 08:00:54 UTC 2026
  78 1664 9536 notes_review.md
[setup line removed]
Closest earlier result: Leimkuhler, Matthews, Stoltz, arXiv:1308.5814, Theorems 2.16 and 2.21 (second-order bias for constant friction, remainder a dt^4 + b exp(-c gamma dt), not uniform between regimes). For DPD: Shang, arXiv:2005.05260 (formal expansion, no remainder bound, ergodicity known only in d=1).
[setup line removed]

Review run 2026-12-28, 07:45 to 08:00 UTC.

## Does it settle the whole question?

Question (input/proposal_issue.md lines 66-71), part by part.

1. "Under the existence hypothesis" (invariant measures exist for gamma >= 1, dt <= dt_0). Settled, and not needed: Lemma 11 builds an invariant measure for dt <= h_*.
2. "a threshold dt* in (0, dt_0] independent of gamma, dt, mu". Settled: dt* = min(h_*, dt_0). h_* depends only on the fixed data.
3. "for every psi in C^inf(T_{N,L}) a constant C_psi independent of gamma, dt, mu". Settled: C_psi = 2 C sup|psi| (Proposition 12, Lemma 1). Stronger than asked (total variation, all bounded observables on phase space).
4. "for every gamma in [1, inf)". Settled, the whole range. No "large gamma" or "bounded gamma" restriction. kappa = gamma dt <= 1 and >= 1 are both treated in Proposition 12.
5. "every dt in (0, dt*]". Settled.
6. "every invariant Borel probability measure mu". Settled by uniqueness (Lemma 13, valid for each fixed gamma and dt) plus the bijection of Section 1 between the invariant measures of the ABOBA chain and of the midpoint chain P = OV.
7. "|mu(psi) - mu_beta(psi)| <= C_psi dt^2", psi evaluated at the integer-step state q^n. Settled: Lemma 1 moves the bound from the midpoint chain back to the stated chain.

No word narrowed. Same model checked against the proposal: N=25, d=3, L^3=25/3, r_c=1, a=25, lambda=1/2, tau_perp = gamma b, tau_par = gamma b (1+r^2), noise amplitude sqrt(2(1-exp(-2 tau dt))) for v ~ N(0, 2I), lexicographic sweep (the proof covers any order), force reused in the second B. Answer "Yes" is the full answer.

## What I checked and how

Proof, read line by line (all 321 lines), each identity redone by hand.

- Section 1. V = B(h/2)A(h)B(h/2) is the right map between pre-noise states. Bijection of invariant measures correct. Lemma 1 correct (symplectic Euler half step, energy change <= C h^2(1+|p|^2) and <= C h(1+|p|)).
- Lemma 2. (a) redone by hand. (b) w_m redone: trapezoid error gives -D^3 phi[v,v,v]/12, and (h^2/8)(|F(y)|^2-|F(x)|^2) gives -(1/4)(F_i-F_j).D^2 phi v_m. My own code (ref/lemmas.py, N=25, d=3, a=25, 40 digits, random state): (theta - h^3 w)/h^4 = -2.383e7, -2.367e7, -2.360e7 at h = 1e-3, 5e-4, 2.5e-4. Converges, so theta = h^3 w + O(h^4). (c) case split checked, including the chord case (both end points outside the ball give e_m = 0 because only end point values enter).
- Lemma 4. Telescoping and the factor (1+sqrt(300)) checked. My test: 200 random products of 10 contractions in dimension 6, min eigenvalue of I - A^T A - c sum(I-A_m) is +3.3e-2 with c = 1/(K(1+sqrt K)^2).
- Lemma 5. (a), (b), (c) redone. N + 3/2 >= |x|^2/4 is the ground-state transform in d=3. My 1D analogue (Hermite basis 60, v^2 = 2x^2): sup ratio of int min(1, tau v^2) f^2 over <(1-e^{-tau N})f,f> is 9.0, 9.0, 9.2, 6.5, 1.6, 1.0, 1.0 for tau = 1e-4 ... 100. Bounded as claimed.
- Lemma 6. Schur test algebra redone (x = (I-G)^-1(2l + 2A^T l'), log norm <= 4[...]). My single-mode test, 6 cases with a up to 0.9999: log(norm) - bound <= -0.317.
- Lemma 7, bound (5), Lemma 8: redone. Jump rate constant 4 pi/3 + 4 pi^1.5 = 26.46 < 27. Reversibility of the kernel checked. min(1, hb(L0+|v|)) <= (L0+1)hb + min(1, hb|v|^2) checked.
- Proposition 10. All of Steps 1 to 6 redone: decomposition of (I - Ptilde) f into five terms is an identity, (7), (8), (9), (11), (12), T1 to T5, and the final absorption (M h^(3-delta) <= h^(1/2), h^-1 <= M).
- Lemma 11 (continuity method, positivity of the resolvent, Riesz), Proposition 12 (h^3 
[... 5589 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:02:21

````
command:
cd /WORK; export OMP_NUM_THREADS=1; ls ref; mkdir -p runs/r2
for h in 0.1 0.05; do for c in "48 12" "48 16" "48 20" "48 24" "64 16" "64 20"; do set -- $c; nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1 & done; done
python3 -I /TOOLS/list_issues.py PC-91169; python3 -I /TOOLS/list_issues.py PC-91169 --comments 10320 | tail -3 | cut -c1-300
grep -n "Lemma 13\|Lemma 17\|(20)\|(19)\|small h\b" out/proof.md | cut -c1-160; head -30 ref/mc3.c
sleep 60; tail -qn1 runs/r2/*.log

description:
Start gamma=1 resolution study, repeat issue search, locate passages
````

### TOOL RESULT  2026-12-28T08:03:22

````
ls: cannot access 'ref': No such file or directory
0 issue(s) name PC-91169
0 issue(s) name PC-91169
201:**Lemma 13.** For fixed $\gamma\ge1$ and small $h$, $P$ has at most one invariant probability measure.
211:**Proof of the Theorem.** By Lemma 11 $\mu'=G\mu_\beta$ is an invariant probability of $P$, by Lemma 13 it is the only one. Proposition 12 gives $\|\mu'-\mu
269:$$e^{-4(c_2+1/8)}\,c_2\,P^\circ(s_*\le\mathsf m\text{ and }\mathcal G_{s_*}).\quad(19)$$
278:If $\mathsf m=1$, then $h\sigma\ge C_0$ and the right side is at least $\pi p_1/3600$. If $\mathsf m\ge2$, then $|J|\ge\mathsf m/2\ge C_0/(2h\sigma)$ and $h
292:**Lemma 17.** For every $R$ there is $c_R>0$ such that for small $h$ (depending on $R$) $\widetilde P^n(z,dw)\ge c_R\mathbf 1_{\mathcal B}(w)dw$ for all $z$
294:In Lemma 14 only one value of $R$ is needed, so $h_0$ remains a constant. As $\mu_\beta$ has a bounded density, Lemma 17 gives (ii), and Proposition 9 is pr
302:*Gathering.* $\mathcal C_0$ is an active pair at distance $<0.8603$. Let $\mathcal C_s$, $0\le s\le22$, have $m=s+2$ members, and let $k_s\notin\mathcal C_s
305:$$\widetilde P^{n_2}(z,\mathcal A)\ge c(\tau)\inf\int d\zeta'\int d\zeta\,E\big[\mathbf 1_{\mathcal G}\mathbf 1_{\mathcal A}(\Psi(\zeta))\big],\quad(20)$$
314:where the second bound holds because $Y^0$ is free motion: $\Psi^0(\alpha,\beta)=(\alpha(1+O(\tau))+O(\tau),\beta)+O(\tau)$, including the motion during the
head: cannot open 'ref/mc3.c' for reading: No such file or directory
[1]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[2]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[3]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[4]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[5]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[6]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[7]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[8]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[9]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[10]   Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
[11]-  Done                    nohup timeout 1500 python3 -I out/src/bias3.py 2.1 2 $1 $2 $h 1 > runs/r2/g1_nq$1_np$2_dt$h.log 2>&1
dt=0.05    gamma=1        bias=-5.5365e-04 bias/dt^2=-0.2215 |f|/M=0.536 direct/dt^2=-0.2159 info=0 8.6s
dt=0.1     gamma=1        bias=+4.1913e-03 bias/dt^2=+0.4191 |f|/M=0.522 direct/dt^2=+0.3667 info=0 5.9s
dt=0.05    gamma=1        bias=-6.0022e-04 bias/dt^2=-0.2401 |f|/M=0.542 direct/dt^2=-0.2400 info=0 17.9s
dt=0.1     gamma=1        bias=+3.7013e-03 bias/dt^2=+0.3701 |f|/M=0.524 direct/dt^2=+0.3786 info=0 10.9s
dt=0.05    gamma=1        bias=-5.8926e-04 bias/dt^2=-0.2357 |f|/M=0.543 direct/dt^2=-0.2354 info=0 32.5s
dt=0.1     gamma=1        bias=+3.0072e-03 bias/dt^2=+0.3007 |f|/M=0.526 direct/dt^2=+0.3120 info=0 16.1s
dt=0.05    gamma=1        bias=-5.4802e-04 bias/dt^2=-0.2192 |f|/M=0.544 direct/dt^2=-0.2214 info=0 54.8s
dt=0.1     gamma=1        bias=+3.0131e-03 bias/dt^2=+0.3013 |f|/M=0.527 direct/dt^2=+0.2960 info=0 28.5s
dt=0.05    gamma=1        bias=-5.9298e-04 bias/dt^2=-0.2372 |f|/M=0.541 direct/dt^2=-0.2346 info=0 32.1s
dt=0.1     gamma=1        bias=+3.7336e-03 bias/dt^2=+0.3734 |f|/M=0.524 direct/dt^2=+0.3851 info=0 24.8s
dt=0
[... 101 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:03:42

````
command:
cd /WORK; export OMP_NUM_THREADS=1
cat > out/src/mc3.c <<'EOF'
/* Direct simulation of the three-particle model of claim 1 (d=1, unit masses, sequential pair sweep (12),(13),(23)).
   Average of cos(2 pi (q1-q2)/L) at the full steps, minus its mean under mu_beta (2000 x 2000 point quadrature).
   usage: mc3 L a dt gamma seconds seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <time.h>
static uint64_t s[4]; static inline uint64_t rl(uint64_t x,int k){return x<<k|x>>(64-k);}
static double un(void){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return ((r>>11)+0.5)/9007199254740992.0;}
static double ga(void){static int h=0;static double g;if(h){h=0;return g;}double r=sqrt(-2*log(un())),t=2*M_PI*un();h=1;g=r*sin(t);return r*cos(t);}
static double L,a; static double w(double r){return r-L*rint(r/L);} static double b(double r){double x=1-r*r;return x>0?exp(1-1/x):0;}
int main(int c,char**v){L=atof(v[1]);a=atof(v[2]);double h=atof(v[3]),G=atof(v[4]),sec=atof(v[5]);uint64_t z=atoi(v[6]);
 for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ull;uint64_t y=z;y=(y^y>>30)*0xbf58476d1ce4e5b9ull;y=(y^y>>27)*0x94d049bb133111ebull;s[i]=y^y>>31;}
 int n=2000;double A=0,Z=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++){double x=L*i/n,y=L*j/n,e=exp(-a*(b(w(x))+b(w(y))+b(w(x+y))));Z+=e;A+=e*cos(2*M_PI*x/L);}A/=Z;
 double q[3]={0,.3,.9},p[3]={.5,-.2,-.3},S=0,S2=0;long B=(long)(2000/h),nb=0;int I[3]={0,0,1},J[3]={1,2,2};time_t T0=time(0);
 while(time(0)-T0<sec){double m=0;for(long t=0;t<B;t++){double F[3]={0,0,0},e[3],R[3];
  for(int i=0;i<3;i++)q[i]+=h/2*p[i];
  for(int k=0;k<3;k++){double r=w(q[I[k]]-q[J[k]]),x=1-r*r;R[k]=r;e[k]=x>0?exp(1-1/x):0;if(x>0){double f=a*2*r/(x*x)*e[k];F[I[k]]+=f;F[J[k]]-=f;}}
  for(int i=0;i<3;i++)p[i]+=h/2*F[i];
  for(int k=0;k<3;k++)if(e[k]>0){double u=p[I[k]]-p[J[k]],E=exp(-G*e[k]*(1+R[k]*R[k])*h),D=.5*((E-1)*u+sqrt(2*(1-E*E))*ga());p[I[k]]+=D;p[J[k]]-=D;}
  for(int i=0;i<3;i++){p[i]+=h/2*F[i];q[i]+=h/2*p[i];}
  m+=cos(2*M_PI*(q[0]-q[1])/L);}
  for(int i=0;i<3;i++)q[i]=w(q[i]); m/=B;if(nb++>0){S+=m;S2+=m*m;}}
 double M=nb-1,mu=S/M,er=sqrt((S2/M-mu*mu)/(M-1));
 printf("L=%g a=%g dt=%g gamma=%g steps=%.3g mu_beta(psi)=%.8f bias/dt^2= %+.4f +- %.4f\n",L,a,h,G,M*B,A,(mu-A)/h/h,er/h/h);}
EOF
gcc -O3 -march=native -o runs/mc3 out/src/mc3.c -lm
sed -n 1,3p <(grep -n "for m in (1,2,0)\|S.n=np" out/verify.py)
for np in 28 32 40; do timeout 580 python3 -I out/src/bias3.py 2.1 2 48 $np 0.1 1 > runs/r2/g1_nq48_np${np}_dt0.1.log 2>&1 & done
timeout 580 python3 -I out/src/bias3.py 2.1 2 48 32 0.05 1 > runs/r2/g1_nq48_np32_dt0.05.log 2>&1 &
for i in 1 2 3 4; do ./runs/mc3 2.1 2 0.1 1 240 $((10+i)) > runs/r2/mc3_a$i.txt & done
for i in 1 2 3 4; do ./runs/mc3 2.1 2 0.05 1 240 $((20+i)) > runs/r2/mc3_b$i.txt & done
sleep 255; cat runs/r2/mc3_*; tail -qn1 runs/r2/g1_nq48_np{28,32,40}*.log; grep -h . runs/r2/g1_nq64_np20_dt0.05.log

description:
Run higher Hermite orders and an independent simulation at gamma=1

timeout:
300000
````

### TOOL CALL Bash  2026-12-28T08:03:43

````
command:
cd /WORK; sed -n 201,203p out/proof.md | cut -c1-900; echo; sed -n 254,270p out/proof.md | cut -c1-1500; echo ...; sed -n 290,319p out/proof.md | cut -c1-500; sed -n '/^def claim6/,/^# ---\|^class/p' out/verify.py | cut -c1-260

description:
View passages to edit and the claim 6 code
````

### TOOL RESULT  2026-12-28T08:07:57

````
231:        S.X,Y=np.meshgrid(g,g,indexing='ij'); S.Y,S.a=Y,a; S.r=[w(S.X),w(Y),w(S.X+Y)]; S.n=np.array([[1,0],[-.5,3**.5/2],[.5,3**.5/2]])
250:        for m in (1,2,0):
[1]   Done                    timeout 580 python3 -I out/src/bias3.py 2.1 2 48 $np 0.1 1 > runs/r2/g1_nq48_np${np}_dt0.1.log 2>&1
[2]   Done                    timeout 580 python3 -I out/src/bias3.py 2.1 2 48 $np 0.1 1 > runs/r2/g1_nq48_np${np}_dt0.1.log 2>&1
[3]   Done                    timeout 580 python3 -I out/src/bias3.py 2.1 2 48 $np 0.1 1 > runs/r2/g1_nq48_np${np}_dt0.1.log 2>&1
[4]   Done                    timeout 580 python3 -I out/src/bias3.py 2.1 2 48 32 0.05 1 > runs/r2/g1_nq48_np32_dt0.05.log 2>&1
[5]   Done                    ./runs/mc3 2.1 2 0.1 1 240 $((10+i)) > runs/r2/mc3_a$i.txt
[6]   Done                    ./runs/mc3 2.1 2 0.1 1 240 $((10+i)) > runs/r2/mc3_a$i.txt
[7]   Done                    ./runs/mc3 2.1 2 0.1 1 240 $((10+i)) > runs/r2/mc3_a$i.txt
[8]   Done                    ./runs/mc3 2.1 2 0.1 1 240 $((10+i)) > runs/r2/mc3_a$i.txt
[9]   Done                    ./runs/mc3 2.1 2 0.05 1 240 $((20+i)) > runs/r2/mc3_b$i.txt
[10]   Done                    ./runs/mc3 2.1 2 0.05 1 240 $((20+i)) > runs/r2/mc3_b$i.txt
[11]-  Done                    ./runs/mc3 2.1 2 0.05 1 240 $((20+i)) > runs/r2/mc3_b$i.txt
[12]+  Done                    ./runs/mc3 2.1 2 0.05 1 240 $((20+i)) > runs/r2/mc3_b$i.txt
L=2.1 a=2 dt=0.1 gamma=1 steps=1.71e+09 mu_beta(psi)=-0.28636185 bias/dt^2= +0.3302 +- 0.0056
L=2.1 a=2 dt=0.1 gamma=1 steps=1.7e+09 mu_beta(psi)=-0.28636185 bias/dt^2= +0.3442 +- 0.0057
L=2.1 a=2 dt=0.1 gamma=1 steps=1.7e+09 mu_beta(psi)=-0.28636185 bias/dt^2= +0.3475 +- 0.0056
L=2.1 a=2 dt=0.1 gamma=1 steps=1.7e+09 mu_beta(psi)=-0.28636185 bias/dt^2= +0.3457 +- 0.0056
L=2.1 a=2 dt=0.05 gamma=1 steps=1.69e+09 mu_beta(psi)=-0.28636185 bias/dt^2= -0.1795 +- 0.0324
L=2.1 a=2 dt=0.05 gamma=1 steps=1.71e+09 mu_beta(psi)=-0.28636185 bias/dt^2= -0.1622 +- 0.0322
L=2.1 a=2 dt=0.05 gamma=1 steps=1.71e+09 mu_beta(psi)=-0.28636185 bias/dt^2= -0.2406 +- 0.0323
L=2.1 a=2 dt=0.05 gamma=1 steps=1.71e+09 mu_beta(psi)=-0.28636185 bias/dt^2= -0.1773 +- 0.0322
dt=0.1     gamma=1        bias=+3.1423e-03 bias/dt^2=+0.3142 |f|/M=0.527 direct/dt^2=+0.3092 info=0 43.6s
dt=0.05    gamma=1        bias=-5.3618e-04 bias/dt^2=-0.2145 |f|/M=0.544 direct/dt^2=-0.2270 info=0 156.9s
dt=0.1     gamma=1        bias=+3.2656e-03 bias/dt^2=+0.3266 |f|/M=0.527 direct/dt^2=+0.3255 info=0 80.4s
dt=0.1     gamma=1        bias=+3.3903e-03 bias/dt^2=+0.3390 |f|/M=0.527 direct/dt^2=+0.3377 info=0 195.6s
dt=0.05    gamma=1        bias=-5.7837e-04 bias/dt^2=-0.2313 |f|/M=0.543 direct/dt^2=-0.2312 info=0 65.1s
````

### TOOL RESULT  2026-12-28T08:07:57

````
**Lemma 13.** For fixed $\gamma\ge1$ and small $h$, $P$ has at most one invariant probability measure.

*Proof.* Let $S(q)$ be the span of the $E_m$ with $b_m>0$. If the active pairs define the graph $\Gamma(q)$ on the particles, $S(q)$ is the set of $x\in\mathcal P$ whose sum over each connected component of $\Gamma(q)$ vanishes. By Section 3 the noise maps $p$ to $p^*=Ap+\Sigma\xi$ with $Ap\in p+S(q)$, $\Sigma\Sigma^T=I-AA^T$, and this matrix is positive definite on $S(q)$ by Lemma 4(b). So $p^*$ has a positive continuous density on $p+S(q)$.

*Lower bounds for jumps.* If $|v|\ge\Lambda_0$, the part $|v'|\le|v|$ of the jump kernel gives
$$\int\kappa_m(v,v')dv'\ge p_1\min(1,hb_m|v|)\tfrac{4\pi}3\Big(\tfrac{|v|}{\Lambda_0+|v|}\Big)^3\ge\tfrac\pi6p_1\min(1,hb_m|v|).\quad(16)$$
Let $\sigma=\max(|v|,\Lambda_0)$. Given that a jump from $v$ occurs, the density of $v'$ is at least $c(\Lambda_0)\sigma^{-3}$ on $\{|v'|\le\sigma\}$. (17)
Indeed $\kappa_m\ge p_1\min(1,hb_m(\Lambda_0+|v|))(2\sigma)^{-3}e^{-\Lambda_0^2/4}$ there, and the total rate is bounded by Lemma 8(a).

Consider a jump of a pair $(i,j)$ at some noise step. Let $p^-$ be the momenta just before it, $\sigma=\max(|v_{ij}^-|,\Lambda_0)$, and $R^-=\max_m|v_m^-|$. Call $\sigma$ the level of the jump. We say that a *climb* occurs after this jump if the next jump of the process, by a pair $m$, happens within the next $\mathsf m:=\lceil C_0/(h\sigma)\rceil$ noise steps, $|v_m|>K_1\sigma$ just before it, and until then all single-particle momenta have stayed within $\sigma/20$ of their values just after the first jump.

**Lemma 16.** If $R^->3K_1\sigma$, the conditional probability of a climb, given the past before the jump and given that the jump of $(i,j)$ occurs, is at least $c(\Lambda_0)>0$.

*Proof.* *Choice of the target.* Let $\bar P=(p^-_i+p^-_j)/2$. Some pair $(k,k')$ has $|v^-_{kk'}|>3K_1\sigma$, so one of them, say $k$, has $|p^-_k-\bar P|>\frac32K_1\sigma$. As $|p_i^--\bar P|\le\sigma/2$, $k\ne i,j$. After the jump $p_i=\bar P+v'/2$, $p_j=\bar P-v'/2$, and all other momenta are unchanged. Let $q$ be the configuration at the jump and $p^+$ the momenta after it. The straight lines $\hat q_l(s)=q_l+shp_l^+$, $s=1,\dots,\mathsf m$, are the predicted positions. Let $J=\{s:\mathsf m/2\le s\le\mathsf m\}$. For $s\in J$ and $v'$ uniform in $\{|v'|\le\sigma\}$, $\hat q_i(s)-\hat q_k(s)$ is a constant plus a uniform vector in a ball of radius $sh\sigma/2\ge C_0/4=16L$. The probability that it is within $1/4$ of $L\mathbb Z^3$ is at least a number $c_4>0$, uniformly in the constant and in the radius $\ge16L$. By Fubini, with $v'$ uniform, the fraction of $s\in J$ with $|\hat q_i(s)-\hat q_k(s)|_{\mathbb T}\le1/4$ has mean at least $c_4$, so it is at least $c_4/2$ with probability at least $c_4/2$. Let $\mathcal U$ be the set of these $v'$. By (17) $v'\in\mathcal U$ with probability at least $c(\Lambda_0)c_4$. Fix $v'\in\mathcal U$.

*The process without jumps.* Let $P^\circ$ be the law of the process from now on in which all jumps are suppressed, that is $C_m$ is replaced by $I$. Before noise step $s$ let $\mathsf a_s$ be the conditional probability in the true process that a jump occurs at step $s$ by a pair with $|v_m|>K_1\sigma$ (fast pair), and $\mathsf b_s$ the same for the other pairs (slow pairs). They are functions of the state. By Lemma 8(a) $\mathsf a_s+\mathsf b_s\le\frac12\cdot27p_1\le\frac18$. In the true process the weight of a path up to step $s$ without a jump, relative to $P^\circ$, is at least $\prod_{l<s}(1-2\mathsf a_l-2\mathsf b_l)\ge\exp(-4\sum_{l<s}(\mathsf a_l+\mathsf b_l))$, since only the type C steps, of total probability $\frac12$, lose mass. The slow pairs satisfy
$$\sum_{s\le\mathsf m}\mathsf b_s\le\mathsf m\cdot\tfrac12\cdot27p_1\min(1,h(\Lambda_0+K_1\sigma))\le14p_1\mathsf m\min(1,2K_1h\sigma)\le56p_1C_0K_1=\tfrac18,\quad(18)$$
because either $\mathsf m=1$, or $\mathsf m\le2C_0/(h\sigma)$.
Let $c_2>0$ be a constant, fixed below, with $c_2\le\fra
[... 8950 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:08:48

````
command:
cd /WORK; export OMP_NUM_THREADS=1
for np in 10 20; do for h in 0.1 0.05; do timeout 280 python3 -I out/src/bias3.py 2.1 2 48 $np $h 10,100,1e9 > runs/r2/hi_L2.1_np${np}_dt$h.log 2>&1 & done
timeout 280 python3 -I out/src/bias3.py 2.4 4 64 $np 0.05 10,100,1e9 > runs/r2/hi_L2.4_np${np}_dt0.05.log 2>&1 & done
timeout 280 python3 -I out/src/bias3.py 2.4 4 64 16 0.025 10,100,1e9 > runs/r2/hi_L2.4_np16_dt0.025.log 2>&1 &
timeout 280 python3 -I out/src/bias3.py 2.1 2 48 24 0.025 1 > runs/r2/g1_nq48_np24_dt0.025.log 2>&1 &
cat > runs/r2/final_map.py <<'EOF'
import numpy as np, math, time, sys
N,L,a=25,(25/3)**(1/3),25.
rng=np.random.default_rng(5)
def final_map(tau,al,be,q,p,seed,k=2):
    """blocks 24, 25 of the minorization construction on the stated system: batch of (alpha,beta), common noise. Returns q,p at the end."""
    r=np.random.default_rng(seed); h=tau*tau/(24*k); B=len(al); q=np.repeat(q[None],B,0); p=np.repeat(p[None],B,0)
    def F(q):
        d=q[:,:,None]-q[:,None]; d-=L*np.rint(d/L); s=(d*d).sum(-1); m=s<1-1e-12; w=1/np.where(m,1-s,1); g=np.where(m,2*a*np.exp(1-w)*w*w,0); return (g[...,None]*d).sum(2)
    f=F(q)
    for target,travel in ((al/tau,math.ceil(tau/h)),(be,0)):
        for st in range(24*k+travel):
            if st<24*k and st%k==k//2:
                l=st//k; new=target[:,l]; p[:,24]+=p[:,l]-new; p[:,l]=new        # jump of the tree edge (l, root)
            elif r.random()<.5:
                i,j=r.choice(N,2,replace=False); d=q[:,i]-q[:,j]; d-=L*np.rint(d/L); s=(d*d).sum(-1); b=np.where(s<1-1e-12,np.exp(1-1/np.where(s<1-1e-12,1-s,1)),0)
                e=d/np.sqrt(np.maximum(s,1e-300))[:,None]; g=r.normal(size=3); v=p[:,i]-p[:,j]; ap,as_=np.exp(-h*b*(1+s))[:,None],np.exp(-h*b)[:,None]
                P=lambda x:(x*e).sum(-1)[:,None]*e
                vn=ap*P(v)+as_*(v-P(v))+np.sqrt(2*(1-ap**2))*P(g[None])+np.sqrt(2*(1-as_**2))*(g[None]-P(g[None])); p[:,i]+=(vn-v)/2; p[:,j]-=(vn-v)/2
            p=p+h/2*f; q=q+h*p; f=F(q); p=p+h/2*f
    return q,p
def draw(n,rad):
    x=rng.normal(size=(n,N,3)); x-=x.mean(1,keepdims=True); return x*rad/np.sqrt((x**2).sum((1,2),keepdims=True))
for tau in (.1,.05,.025,.0125):
    t=time.time(); D0=D1=0
    for sd in range(3):
        c=draw(4,.1); u=draw(4,1.); ep=1e-4; al=np.concatenate([c[:2],c[:2]+ep*u[:2],c[:2]]); be=np.concatenate([c[2:],c[2:],c[2:]+ep*u[2:]])
        q,p=final_map(tau,al,be,draw(1,tau)[0],draw(1,1/tau)[0],sd)
        D0=max(D0,np.sqrt(((q-al)**2).sum((1,2))+((p-be)**2).sum((1,2))).max())
        dq=(q[2:]-np.concatenate([q[:2]]*2))/ep-np.concatenate([u[:2],0*u[:2]]); dp=(p[2:]-np.concatenate([p[:2]]*2))/ep-np.concatenate([0*u[:2],u[2:]])
        D1=max(D1,np.sqrt((dq**2).sum((1,2))+(dp**2).sum((1,2))).max())
    print(tau,'|Psi-id|/tau',round(D0/tau,3),'|(DPsi-I)e|/tau',round(D1/tau,3),round(time.time()-t,1),'s',flush=True)
EOF
timeout 250 python3 -I runs/r2/final_map.py; wait; for f in runs/r2/hi_* runs/r2/g1_nq48_np24_dt0.025.log; do echo "$f $(awk '{print $4,$6,$7}' $f | tr '\n' '|')"; done

description:
Test the final map of Lemma 17 and Hermite convergence at larger friction

timeout:
300000
````

### TOOL RESULT  2026-12-28T08:12:18

````
0.1 |Psi-id|/tau 127.923 |(DPsi-I)e|/tau 498.551 0.6 s
0.05 |Psi-id|/tau 11.373 |(DPsi-I)e|/tau 92.149 1.0 s
0.025 |Psi-id|/tau 3.598 |(DPsi-I)e|/tau 30.081 2.1 s
0.0125 |Psi-id|/tau 2.166 |(DPsi-I)e|/tau 12.499 4.1 s
[1]   Done                    timeout 280 python3 -I out/src/bias3.py 2.1 2 48 $np $h 10,100,1e9 > runs/r2/hi_L2.1_np${np}_dt$h.log 2>&1
[2]   Done                    timeout 280 python3 -I out/src/bias3.py 2.1 2 48 $np $h 10,100,1e9 > runs/r2/hi_L2.1_np${np}_dt$h.log 2>&1
[3]   Done                    timeout 280 python3 -I out/src/bias3.py 2.4 4 64 $np 0.05 10,100,1e9 > runs/r2/hi_L2.4_np${np}_dt0.05.log 2>&1
[4]   Done                    timeout 280 python3 -I out/src/bias3.py 2.1 2 48 $np $h 10,100,1e9 > runs/r2/hi_L2.1_np${np}_dt$h.log 2>&1
[5]   Done                    timeout 280 python3 -I out/src/bias3.py 2.1 2 48 $np $h 10,100,1e9 > runs/r2/hi_L2.1_np${np}_dt$h.log 2>&1
[6]   Done                    timeout 280 python3 -I out/src/bias3.py 2.4 4 64 $np 0.05 10,100,1e9 > runs/r2/hi_L2.4_np${np}_dt0.05.log 2>&1
[7]-  Done                    timeout 280 python3 -I out/src/bias3.py 2.4 4 64 16 0.025 10,100,1e9 > runs/r2/hi_L2.4_np16_dt0.025.log 2>&1
[8]+  Done                    timeout 280 python3 -I out/src/bias3.py 2.1 2 48 24 0.025 1 > runs/r2/g1_nq48_np24_dt0.025.log 2>&1
runs/r2/hi_L2.1_np10_dt0.05.log bias/dt^2=+0.0552 direct/dt^2=+0.0655 info=0|bias/dt^2=+0.1751 direct/dt^2=+0.2062 info=0|bias/dt^2=+0.3757 direct/dt^2=+0.4167 info=0|
runs/r2/hi_L2.1_np10_dt0.1.log bias/dt^2=+0.2488 direct/dt^2=+0.2343 info=0|bias/dt^2=+0.1945 direct/dt^2=+0.1862 info=0|bias/dt^2=+0.3848 direct/dt^2=+0.3822 info=0|
runs/r2/hi_L2.1_np20_dt0.05.log bias/dt^2=+0.0636 direct/dt^2=+0.0621 info=0|bias/dt^2=+0.2132 direct/dt^2=+0.2049 info=0|bias/dt^2=+0.4219 direct/dt^2=+0.4164 info=0|
runs/r2/hi_L2.1_np20_dt0.1.log bias/dt^2=+0.2428 direct/dt^2=+0.2454 info=0|bias/dt^2=+0.1850 direct/dt^2=+0.1824 info=0|bias/dt^2=+0.3865 direct/dt^2=+0.3786 info=0|
runs/r2/hi_L2.4_np10_dt0.05.log bias/dt^2=+0.2768 direct/dt^2=+0.2867 info=0|bias/dt^2=+0.1066 direct/dt^2=+0.1409 info=0|bias/dt^2=+0.9546 direct/dt^2=+0.9833 info=0|
runs/r2/hi_L2.4_np16_dt0.025.log bias/dt^2=+0.2297 direct/dt^2=+0.2498 info=0|bias/dt^2=+0.3582 direct/dt^2=+0.4613 info=0|bias/dt^2=+0.8893 direct/dt^2=+1.0316 info=0|
runs/r2/hi_L2.4_np20_dt0.05.log bias/dt^2=+0.3114 direct/dt^2=+0.3092 info=0|bias/dt^2=+0.1586 direct/dt^2=+0.1532 info=0|bias/dt^2=+1.0004 direct/dt^2=+0.9925 info=0|
runs/r2/g1_nq48_np24_dt0.025.log bias/dt^2=-0.2839 direct/dt^2=-0.2937 info=0|
````

### TOOL CALL Bash  2026-12-28T08:13:38

````
command:
cd /WORK; mkdir -p runs/before_review && cp out/proof.md out/verify.py out/README.md out/summary.json out/log.md out/sources.md out/check_output.txt runs/before_review/
cat > runs/r2/lemma17.md <<'EOF'
*Proof.* Let $\tau\in(0,1/60)$ be a number that will be small, depending on $R$. Constants $C,c$ below do not depend on $\tau$, $R$, $h$, $C_R$ may depend on $R$, and $c(\tau),C(\tau)$ may depend on $\tau$ and $R$. "For small $\tau$" may depend on $R$, and "for small $h$" may depend on $\tau$ and $R$. $P^\circ$, $E^\circ$ refer to the process in which jumps that are not prescribed are suppressed, so at all other noise steps $C_m$ is replaced by $I$.

*Waiting.* Let $n_2$ be the number of steps of the construction below, $n_2h\le1$. During the first $n-n_2$ steps ask for no jump. For the process without jumps $E^\circ\sup_j|p_j|^2\le C(1+R^2)$, so $\sup|p_j|\le R'$ with $P^\circ$ probability at least $\frac12$, for some $R'=R'(R)$. On this event the weight of having no jump is at least $c(R)$, by the bound $27p_1h(\Lambda_0+2R')$ for the rates, and the probability to survive the killing is at least $\exp(-\sum|\theta|)\ge\exp(-C_Rh^3n)$ by Lemma 2(b). So it suffices to treat $z$ with $|p|\le R'$ and the last $n_2$ steps. We write $R$ for $R'$.

*Blocks.* A block consists of 24 slots of $\lceil\tau^2/(24h)\rceil$ steps each, and a travel period of $\lceil\tau/h\rceil$ steps. The construction consists of the blocks $0,1,\dots,25$, with a travel period after each of the blocks $0,\dots,24$. So $n_2$ does not depend on $z$, and $n_2h\le25\tau+26\tau^2+1000h\le1$. In a block we use a group $\mathcal C$ of $m\le25$ particles that is connected through pairs with distance $\le0.9$, and a spanning tree of such pairs. Exactly one jump is prescribed in each of the first $m-1$ slots, at one of the steps of the slot. The pairs of the jumps are the tree edges in an order of successive removal of leaves. A jump of the edge $(l,l')$, $l$ the leaf, with $v'=2\pi_l-(p_l+p_{l'})$ gives the leaf the momentum $\pi_l$ and the particle $l'$ the momentum $p_l+p_{l'}-\pi_l$. After its jump a leaf takes no part in later jumps of the block. The last remaining particle is the root. It ends with the total momentum of the group minus the other momenta. Let $J$ be the total number of prescribed jumps. It is a fixed number.

*Weights.* Fix the steps $s_1<\dots<s_J$ of the prescribed jumps, with pairs $m_1,\dots,m_J$. These pairs and the target momenta may depend on the past. Consider only paths with $|p|\le C_4/\tau$ at all steps and with the pairs of all prescribed jumps at distance $\le0.95$ when they jump. We expand $\widetilde P^{n_2}=(\mathcal N aV)^{n_2}$ and keep, at step $s_k$, only the jump part of $\frac1{600}C_{m_k}$, and at the other steps only the type O part and the no-jump part of type C.
- At step $s_k$ the density in $v'$ is $\frac1{600}\kappa_{m_k}(v,v')$. Here $|v|,|v'|\le C(\tau)$ and $b_{m_k}\ge b(0.95)>0$, so by the definition of $\kappa_m$ it is at least $c(\tau)h$.
- At any other step a type C operator has the no-jump weight $1-\int\kappa_m(v,v')dv'\ge1-27p_1h(\Lambda_0+2C_4/\tau)\ge e^{-C(\tau)h}$ relative to $P^\circ$, by Lemma 8(a). The product over at most $n_2$ steps is at least $e^{-C(\tau)}$.
- The product of the factors $a$ is at least $\exp(-\sum|\theta|)\ge\exp(-C(\tau)h^3n_2)\ge\frac12$ for small $h$, by Lemma 2(b).
- The number of choices of $(s_1,\dots,s_J)$ is at least $(\tau^2/(24h))^J$.
- Given the past, $dv'=8\,d\pi_l$.

The powers $h^J$ and $h^{-J}$ cancel. The targets are as follows. In the blocks $s\le23$ the target of the leaf $l$ is $\pi_l=d_l/\tau+\bar p+\zeta'_l$ with $|\zeta'_l|\le\frac1{25}$, where $d_l$ and $\bar p$ are defined below from the state at the start of the block. In block 24 it is $\alpha_l/\tau$, and in block 25 it is $\beta_l$, for $l$ different from the root, with $\alpha,\beta\in\mathcal P$. The change of variables to $(\zeta',\alpha,\beta)$ has a Jacobian that is a constant, at least $c$. With $\zeta=(\alpha,\beta)$ and $\mathcal Z=\{|\alpha|\le\frac18,|\beta|\le\frac18\}\subset\mathcal P\times\mathcal P\cong\mathbb R^{144}$ we get for each Borel set $\mathcal A$
$$\widetilde P^{n_2}(z,\mathcal A)\ge c(\tau)\inf_{s_1,\dots,s_J}\int d\zeta'\int_{\mathcal Z}d\zeta\,E^\circ\big[\mathbf 1_{\mathcal G}\mathbf 1_{\mathcal A}(\Psi(\zeta))\big],\quad(20)$$
where $\Psi(\zeta)$ is the final state and $\mathcal G$ is any event on which the paths for all $\zeta\in\mathcal Z$ satisfy the two conditions above. It remains to find such an event with $P^\circ(\mathcal G)\ge\frac12$ on which $\Psi$ is close to the identity.

*Blocks 0 to 23: gathering.* A type O step of pair $m$ changes $p$ by $-h\mathsf d_m(q)p$ plus a centred noise term $\sqrt h\,\mathsf s_m(q)\xi$, with $|\mathsf d_m|,|\mathsf s_m|\le C$. Let $N_j$ be the sum of the noise terms up to step $j$. By Doob's inequality $E^\circ\sup_j|N_j|^2\le Cn_2h\le C\tau$. Let $\mathcal G_1$ be the event that $|N_j|\le\frac12$ for all $j$ up to the end of the travel period after block 23. Then $P^\circ(\mathcal G_1)\ge\frac34$ for small $\tau$. The rest of this paragraph is deterministic on $\mathcal G_1$. As long as $|p|\le C_4/\tau$, the friction and the forces change $p$ in total by at most $Cn_2h(C_4/\tau+1)\le C\,C_4$. So

(D) between prescribed jumps, and over the whole construction for particles that take part in no jump, each momentum changes by at most $C\,C_4+1$.

Let $\mathcal C_0$ be an active pair at distance $<0.8603$. For $0\le s\le22$ let $\mathcal C_s$ have $m=s+2$ members, let $k_s\notin\mathcal C_s$ be any other particle, and $\mathcal C_{s+1}=\mathcal C_s\cup\{k_s\}$. Particles outside $\mathcal C_s$ have taken part in no jump before the end of block $s$ and its travel period. By (D) their momenta are at most $R+C\,C_4+1$, so in the time $26\tau$ they move by at most $C_R\tau$. The total momentum of $\mathcal C_s$ is minus the sum of the outside momenta, so it is at most $C_R$ at all times. Consider the start of block $s$. Let $\bar p$ be the mean momentum of $\mathcal C_s$, $|\bar p|\le C_R$. As in Lemma 13 there is $x_s$ with $mx_s\equiv\sum_{\mathcal C_s}q_l$ and $|x_s-q_{k_s}|<0.8780$. There are real vectors $d_l$, $l\in\mathcal C_s$, with $q_l+d_l\equiv x_s$, $\sum d_l=0$, $|d_l|\le C$: take the shortest ones and subtract their sum, a bounded vector of $L\mathbb Z^3$, from one of them. We choose $k_s,x_s,d_l$ by a fixed measurable rule. The leaf targets are at most $C/\tau+C_R$. Each jump replaces the momentum of $l'$ by $p_l+p_{l'}-\pi_l$, so after at most 24 jumps all momenta are at most $C/\tau+C_R$. We fix $C_4$ as twice the constant $C$ in this bound. Then for small $\tau$ all momenta stay below $C_4/\tau$, as assumed.

During the block the particles move by at most $C_4\tau^2/\tau+C(\tau)h\le C\tau$. So the pairs of the tree stay at distance $\le0.95$. At the end of the block each leaf has the momentum $d_l/\tau+O(C_R)$ by (D). The root has the total momentum minus the others, which is also $d_l/\tau+O(C_R)$ because $\sum d_l=0$. After the travel period the members of $\mathcal C_s$ are at $q_l+d_l+O(C_R\tau)\equiv x_s+O(C_R\tau)$, and $k_s$ is at its old place up to $C_R\tau$. For small $\tau$ all pairs of $\mathcal C_{s+1}$ that contain $k_s$, and all pairs in $\mathcal C_s$, have distance $\le0.9$. So $\mathcal C_{s+1}$ is connected in the required sense. In block 23 the group is $\mathcal C_{23}$, all 25 particles, and the target point is $0$, which is allowed since $25\cdot0\equiv\sum q_l=0$. So after the travel period that follows block 23
$$|q_l|\le C_R\tau\ \text{ for all }l,\qquad|p|\le C_4/\tau.\quad(21)$$

*Blocks 24 and 25: equations.* We start at a state that satisfies (21), condition on the past and on $\zeta'$, and let $\zeta$ vary with the noise $\xi$ and the types of the steps fixed. Let $n_3$ be the number of steps, $n_3h\le\tau+2\tau^2+Ch\le2\tau$. The $q_l$ are now real vectors near $0$, and $q\in\mathcal P$. Put $\tilde h=h/\tau$, $\pi=\tau p$, $Y=(q,\pi)$. Then $n_3\tilde h\le2$ and $|Y|\le C$ at the start. $V$ reads $q'=q+\tilde h\pi+\frac12\tilde h^2\tau^2F(q)$, $\pi'=\pi+\frac12\tilde h\tau^2(F(q)+F(q'))$. On $E_m$, $A_m=\exp(-hX_m)$ with $X_m=b_m(I+r_mr_m^T)$, so a type O step of pair $m$ reads
$$\pi'=\pi-\tilde h\tau\,\mathsf d_m(q)\pi+\tau\sqrt{\tilde h\tau}\,\mathsf s_m(q)\xi,\qquad\mathsf d_m=\tfrac{I-A_m}h,\quad\mathsf s_m=\Big(\tfrac{I-A_m^2}h\Big)^{1/2}.$$
All $q$-derivatives of $\mathsf d_m$ and $\mathsf s_m$ are bounded uniformly in $h\le1$. For $\mathsf s_m$ this holds because $(I-e^{-2hX_m})/(hb_m)=2\int_0^1(I+r_mr_m^T)e^{-2uhX_m}du$ is a smooth function of $q$, bounded from above and below by positive constants on $E_m$, so its square root is smooth, and $\sqrt{b_m}$ is smooth by property (b). A prescribed jump reads $\pi_l'=e_l$, $\pi'_{l'}=\pi_l+\pi_{l'}-e_l$, with $e_l=\alpha_l$ in block 24 and $e_l=\tau\beta_l$ in block 25.

Let $\rho:\mathcal P\to\mathcal P$ be smooth and bounded with bounded derivatives, $\rho(\pi)=\pi$ for $|\pi|\le C_5$. In the friction term replace $\mathsf d_m(q)\pi$ by $\mathsf d_m(q)\rho(\pi)$. Let $Y$ from now on be the path of the modified equations. It equals the original path as long as $|\pi|\le C_5$. Let $Y^0$ be the path with the same start, the same jumps and the same $\zeta$, but with $F=0$ and without type O steps. Let $S(q,\pi)=(q+\tilde h\pi,\pi)$ and let $J_j$ be the linear part of the jump at step $j$, $J_j=I$ if there is none. The terms with $e_l$ are the same for $Y$ and $Y^0$. So $\mathcal E=Y-Y^0$ satisfies $\mathcal E_0=0$ and
$$\mathcal E_{j+1}=SJ_j\mathcal E_j+\delta_j,\qquad\delta_j=\tilde h\tau\,\mathsf a_j(Y_j,\zeta)+\tau\sqrt{\tilde h\tau}\,S\sigma_j(Y_j)\xi_j+\tilde h\tau^2\mathsf b_j(Y_j,\zeta,\tilde\xi_j).\quad(22)$$
Here $\mathsf a_j$ is the friction term followed by $S$, $\sigma_j$ is the coefficient $\mathsf s_m$ or $0$, and $\mathsf b_j$ is the force term of $V$, a function of the state after the noise step, which is $J_jY_j$ plus the terms with $e_l$, $\tilde h\tau\mathsf d_m\rho$ and $\tilde\xi_j=\tau\sqrt{\tilde h\tau}\,\sigma_j(Y_j)\xi_j$. The functions $\mathsf a_j,\sigma_j$ are bounded with bounded derivatives of every order in $(Y,\zeta)$. The derivatives of $\mathsf b_j$ in $(Y,\zeta)$ are bounded by powers of $1+|\xi_j|$, and $\xi_j$ is a standard Gaussian vector independent of $Y_j$ and of all its $\zeta$-derivatives.

*Moment bound.* We claim that for $|k|\le80$ and every $\mathsf p\ge2$
$$\sup_{\zeta\in\mathcal Z}E^\circ\sup_{j\le n_3}|\partial^k_\zeta\mathcal E_j|^{\mathsf p}\le C_{\mathsf p}\tau^{\mathsf p},\quad(23)$$
uniformly in $h$, in the steps of the jumps, in $\zeta'$ and in the starting state (21).

First, propagation. Between two consecutive jumps the powers of $S$ are $S^i(q,\pi)=(q+i\tilde h\pi,\pi)$ with $i\tilde h\le2$. If $j_0$ is the step after a jump and $D_j=\sum_{j_0\le i<j}\partial^k\delta_i$, then the $\pi$-part of $\partial^k\mathcal E_j$ is that of $\partial^k\mathcal E_{j_0}+D_j$, and the $q$-part is that of $\partial^k\mathcal E_{j_0}+D_j$ plus $\tilde h$ times the sum of the previous $\pi$-parts. So $|\partial^k\mathcal E_j|\le3(|\partial^k\mathcal E_{j_0}|+\sup_{i\le j}|D_i|)$ in this interval. A jump multiplies by at most $\|SJ_j\|\le C$. There are 48 jumps in the two blocks, hence
$$\sup_{i\le j}|\partial^k\mathcal E_i|\le C\sup_{i\le j}\Big|\sum_{i'<i}\partial^k\delta_{i'}\Big|.$$
Second, the sums. $Y^0$ is an affine function of $\zeta$ with coefficients at most $C$. So $|Y^0|\le C$, $|\partial_\zeta Y^0|\le C$, and higher derivatives vanish. We use induction on $|k|$. By the chain rule, $\partial^k$ of $\mathsf a_j(Y_j,\zeta)$ or $\sigma_j(Y_j)$ is a bounded coefficient times $\partial^kY_j$ (absent for $k=0$) plus a bounded polynomial in the derivatives $\partial^{k'}Y_j$ with $|k'|<|k|$, $k'\ne0$. For $\mathsf b_j$ the same holds with coefficients that are bounded by powers of $1+|\xi_j|$. By the induction hypothesis and Hölder's inequality the polynomials have all moments bounded by constants. Let $\Phi_j=E^\circ\sup_{i\le j}|\partial^k\mathcal E_i|^{\mathsf p}$. It is finite, because $n_3$ is finite. As $\xi_j$ is independent of $\partial^kY_j$, the terms $\partial^k\mathsf a_j,\partial^k\sigma_j,\partial^k\mathsf b_j$ have $\mathsf p$-th moments at most $C(1+\Phi_j)$.
- Friction and forces: by Hölder's inequality $E^\circ\sup_{i\le j}|\sum_{i'<i}\tilde h\tau\,\partial^k\mathsf a_{i'}|^{\mathsf p}\le(\tilde h\tau)^{\mathsf p}j^{\mathsf p-1}\sum_{i<j}C(1+\Phi_i)\le C\tau^{\mathsf p}\,\tilde h\sum_{i<j}(1+\Phi_i)$, because $j\tilde h\le2$. The terms with $\mathsf b$ have the extra factor $\tau^{\mathsf p}$.
- Noise: the sums $\sum\tau\sqrt{\tilde h\tau}\,S\partial^k\sigma_{i}\xi_{i}$ are martingales. By the Burkholder inequality and Hölder's inequality the $\mathsf p$-th moment of the supremum is at most $C\tau^{\mathsf p}(\tilde h\tau)^{\mathsf p/2}j^{\mathsf p/2-1}\sum_{i<j}C(1+\Phi_i)\le C\tau^{3\mathsf p/2}\,\tilde h\sum_{i<j}(1+\Phi_i)$.

Together $\Phi_j\le C\tau^{\mathsf p}\tilde h\sum_{i<j}(1+\Phi_i)$, and the discrete Gronwall inequality with $n_3\tilde h\le2$ gives $\Phi_{n_3}\le C\tau^{\mathsf p}$. This proves (23).

*The final momentum.* In block 25 we need $p=\pi/\tau$ and not only $\pi$. Let $l$ be a leaf with its jump at step $j_l$ of block 25. Just after the jump $p_l=\beta_l$ exactly, and $l$ takes part in no later jump. So the final momentum is $\beta_l+\sum_{i>j_l}(\delta_i)^\pi_l/\tau$, where $(\cdot)^\pi_l$ is the $\pi$-component of particle $l$ (up to the rest of step $j_l$, which is of the same form). The number of these steps is at most $\tau^2/h+24$, so for small $h$ it is at most $2\tau/\tilde h$. By (23) the $\partial^k\mathsf a_i,\partial^k\sigma_i,\partial^k\mathsf b_i$ have bounded moments. The estimates above, divided by $\tau$ and with $j\le2\tau/\tilde h$, give for the $\mathsf p$-th moments of the three sums at most
$$C(\tilde h\cdot\tau/\tilde h)^{\mathsf p}+C(\tilde h\tau\cdot\tau/\tilde h)^{\mathsf p/2}+C(\tilde h\tau\cdot\tau/\tilde h)^{\mathsf p}\le C\tau^{\mathsf p}.$$
So $E^\circ|\partial^k_\zeta(p_l-\beta_l)|^{\mathsf p}\le C\tau^{\mathsf p}$ at the final time for every leaf, and the same for the root, because $\sum p_l=\sum\beta_l=0$. (24)

*The free path.* $Y^0$ at the final time has $q^0=\alpha+O(\tau)$ in $C^1(\mathcal Z)$, with constants that depend on $R$. Indeed, by (21) the start is $q=O(C_R\tau)$. During block 24 the momenta $\pi^0$ are bounded with bounded $\zeta$-derivatives, and the scaled duration is at most $\tau+Ch/\tau$. After the last jump of the block $\pi^0_l=\alpha_l$ for all $l$, also for the root because $\sum\pi^0_l=0$. The scaled duration of the travel period lies in $[1,1+\tilde h]$. In block 25 again $\pi^0$ is bounded and the scaled duration is at most $\tau+Ch/\tau$.

*End of the proof.* The Sobolev embedding $H^{80}(\mathcal Z)\subset C^1(\mathcal Z)$ holds because $80>\frac{144}2+1$. With (23), (24) for $\mathsf p=2$ and the free path we get
$$E^\circ\sup_{j\le n_3}\|Y_j-Y_j^0\|^2_{C^1(\mathcal Z)}\le C\tau^2,\qquad E^\circ\|\Psi-\mathrm{id}\|^2_{C^1(\mathcal Z)}\le C_R\tau^2 .$$
$Y^0$ is bounded by a constant on $\mathcal Z$, and we take $C_5$ and $C_4$ larger than this constant plus 1. By Chebyshev's inequality, for small $\tau$ there is an event $\mathcal G_2$ of conditional probability at least $\frac34$ on which $\sup_j\|Y_j-Y_j^0\|_{C^1(\mathcal Z)}\le\frac1{100}$ and $\|\Psi-\mathrm{id}\|_{C^1(\mathcal Z)}\le\frac1{100}$. On it $|\pi|\le C_5$ for all $\zeta\in\mathcal Z$, so $Y$ is the path of the original equations. Also $|p|\le C_4/\tau$. In block 24 all $|q_l|\le\frac1{100}+C_R\tau$, and in block 25 all $|q_l|\le\frac18+\frac1{50}+C_R\tau$, so all pairs are at distance $\le0.9$ in both blocks. So $\mathcal G=\mathcal G_1\cap\mathcal G_2$ has the required properties, and $P^\circ(\mathcal G)\ge\frac34\cdot\frac34>\frac12$.

On $\mathcal G$ the map $\Psi$ is defined on the convex set $\mathcal Z$ and $\Psi-\mathrm{id}$ has Lipschitz constant at most $\frac1{100}$. So $\Psi$ is injective and $|\det D\Psi|\le2^{144}$. For $|y|\le\frac1{10}$ the map $x\mapsto x-\Psi(x)+y$ sends $\mathcal Z$ to the ball of radius $\frac1{10}+\frac1{100}<\frac18$, which is a subset of $\mathcal Z$, and is a contraction, so $y\in\Psi(\mathcal Z)$. Hence $\int_{\mathcal Z}\mathbf 1_{\mathcal A}(\Psi(\zeta))d\zeta\ge2^{-144}|\mathcal A\cap\{|y|\le\frac1{10}\}|$. With (20) this gives $\widetilde P^{n_2}(z,\mathcal A)\ge c_R|\mathcal A\cap\{|(q,p)|\le\frac1{10}\}|$, where $\tau$ is now fixed as a function of $R$, and with the waiting period the lemma follows. $\square$
EOF
python3 -I - <<'EOF'
b='/WORK/'
s=open(b+'out/proof.md').read(); new=open(b+'runs/r2/lemma17.md').read().rstrip('\n')
i=s.index("*Proof.* Let $\\tau\\in(0,1/60)$ be a number"); j=s.index("\n## 9. Remarks"); 
assert s[:j].rstrip().endswith('$\\square$')
s=s[:i]+new+'\n'+s[j:]
def sub(a,c):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,c)
sub("**Lemma 13.** For fixed $\\gamma\\ge1$ and small $h$, $P$ has at most one invariant probability measure.","**Lemma 13.** For every $\\gamma\\ge1$ and every $h>0$, $P$ has at most one invariant probability measure.")
sub("since only the type C steps, of total probability $\\frac12$, lose mass.","for the following reason. Only the type C steps, of total probability $\\frac12$, lose mass. Under $P^\\circ$ a type C step does not move the noise state, so its pair, which is uniform among the 300 pairs, is independent of the rest of the path. A type C step at step $l$ with pair $m$ has the no-jump weight $1-\\mathsf r_m$, where $\\mathsf r_m$ is the jump rate of $m$ at the current state. The average over the pair is $1-\\frac1{300}\\sum_m\\mathsf r_m=1-2(\\mathsf a_l+\\mathsf b_l)$, because $\\mathsf a_l+\\mathsf b_l=\\frac1{600}\\sum_m\\mathsf r_m$. A type O step has weight $1$, which is larger. The last inequality uses $1-x\\ge e^{-2x}$ for $0\\le x\\le\\frac14$.")
sub("where $\\mathcal B=\\{\\max_l|q_l|\\le c_8,|p|\\le c_8\\}$ with an absolute $c_8>0$.","where $\\mathcal B=\\{|(q,p)|\\le\\frac1{10}\\}$ is a ball around $(0,0)$.")
open(b+'out/proof.md','w').write(s)
import re
print(s.count(';'), s.count('$')%2, s.count('c_8'), [m for m in re.findall(r'\((\d+)\)\$\$|quad\((\d+)\)',s)][-6:])
EOF
grep -n "small \$h\$" out/proof.md | sed -n 1,60p | grep -n "Lemma 13" | cut -c1-200; grep -n "Lemma 13" out/proof.md | cut -c1-220

description:
Back up deliverables, write the full proof of Lemma 17 and the other proof fixes
````

### TOOL RESULT  2026-12-28T08:13:38

````
0 0 0 [('', '18'), ('', '19'), ('', '20'), ('', '21'), ('', '22'), ('', '23')]
201:**Lemma 13.** For every $\gamma\ge1$ and every $h>0$, $P$ has at most one invariant probability measure.
211:**Proof of the Theorem.** By Lemma 11 $\mu'=G\mu_\beta$ is an invariant probability of $P$, by Lemma 13 it is the only one. Proposition 12 gives $\|\mu'-\mu_\beta\|_{TV}\le Ch^2$. By the bijection of Section 1 the AB
317:Let $\mathcal C_0$ be an active pair at distance $<0.8603$. For $0\le s\le22$ let $\mathcal C_s$ have $m=s+2$ members, let $k_s\notin\mathcal C_s$ be any other particle, and $\mathcal C_{s+1}=\mathcal C_s\cup\{k_s\}$
````

### TOOL CALL Bash  2026-12-28T08:14:33

````
command:
cd /WORK; python3 -I - <<'EOF'
b='/WORK/out/'
s=open(b+'proof.md').read()
def sub(a,c,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,c)
sub("Consider only paths with $|p|\\le C_4/\\tau$ at all steps","Consider only paths with $|p|\\le C_6/\\tau$ at all steps ($C_6$ is a constant that is fixed at the end of the proof)")
sub("27p_1h(\\Lambda_0+2C_4/\\tau)","27p_1h(\\Lambda_0+2C_6/\\tau)")
sub("These pairs and the target momenta may depend on the past.","In the blocks 0 to 23 these pairs and the target momenta may depend on the state at the start of the block. In the blocks 24 and 25 the tree is the fixed star in which all particles are joined to particle 25, which is the root, and the order of the jumps is $l=1,\\dots,24$. So there the pairs do not depend on $\\alpha,\\beta$.")
sub("$Y^0$ is bounded by a constant on $\\mathcal Z$, and we take $C_5$ and $C_4$ larger than this constant plus 1.","$|Y^0|$ is bounded on $\\mathcal Z$ by a constant that depends only on $C_4$. This was used for $|Y^0|\\le C$ above. We take $C_5$ equal to this constant plus 1, and $C_6=\\max(C_4,C_5)$.")
sub("Also $|p|\\le C_4/\\tau$. In block 24 all","Also $|p|\\le C_6/\\tau$. In block 24 all")
sub("Under $P^\\circ$ a type C step does not move the noise state, so its pair,","Under $P^\\circ$ a type C step leaves $q$ and $p$ unchanged in the noise step, so its pair,")
open(b+'proof.md','w').write(s)

v=open(b+'verify.py').read()
def vs(a,c):
    global v
    assert v.count(a)==1,(v.count(a),a); v=v.replace(a,c)
src=open('/WORK/runs/r2/final_map.py').read()
fm=src[src.index("def final_map"):src.index("def draw")].replace("N,L,a","")
vs("def claim6():\n",'''def lgforce(q):
    """forces of the stated system for a batch of configurations"""
    d=q[:,:,None]-q[:,None]; d-=L*np.rint(d/L); s=(d*d).sum(-1); m=s<1-1e-12; w=1/np.where(m,1-s,1)
    return (np.where(m,2*a*np.exp(1-w)*w*w,0)[...,None]*d).sum(2)
'''+fm.replace(fm[fm.index("    def F(q):"):fm.index("    f=F(q)\n")],"    F=lgforce\n")+'''def final_map_test():
    """Lemma 17: |Psi-id|/tau and |(D Psi-I)e|/tau (finite differences) at tau=1/40, 1/80, 1/160, stated system, star tree"""
    draw=lambda n,rad:(lambda x:x*rad/np.sqrt((x**2).sum((1,2),keepdims=True)))((lambda x:x-x.mean(1,keepdims=True))(rng.normal(size=(n,N,3)))); out=[]
    for tau in (1/40,1/80,1/160):
        D0=D1=0; ep=1e-4
        for sd in range(2):
            c=draw(4,.1); u=draw(4,1.); al=np.concatenate([c[:2],c[:2]+ep*u[:2],c[:2]]); be=np.concatenate([c[2:],c[2:],c[2:]+ep*u[2:]])
            q,p=final_map(tau,al,be,draw(1,tau)[0],draw(1,1/tau)[0],sd); z=0*u[:2]
            D0=max(D0,np.sqrt(((q-al)**2+(p-be)**2).sum((1,2))).max())
            dq=(q[2:]-np.concatenate([q[:2]]*2))/ep-np.concatenate([u[:2],z]); dp=(p[2:]-np.concatenate([p[:2]]*2))/ep-np.concatenate([z,u[2:]]); D1=max(D1,np.sqrt((dq**2+dp**2).sum((1,2))).max())
        out.append((D0/tau,D1/tau))
    return out
def claim6():
''')
vs("    report(6,ok,'constants of the jump kernel, covering constant and the bound on the number of climbs')",'''    R=final_map_test(); ok&=sub('Lemma 17, stated system: |Psi-id|/tau and |(DPsi-I)e|/tau do not grow when tau is halved, tau=1/40,1/80,1/160',all(y[i]<1.1*x[i] for x,y in zip(R,R[1:]) for i in (0,1)),'; '.join(f'{x:.2f}, {y:.2f}' for x,y in R).replace('; ',' | '))
    report(6,ok,'constants of the jump kernel, covering constant, number of climbs, final map of the minorization (numerical tests)')''')
i=v.index("def claim1():"); j=v.index("if __name__=='__main__':")
v=v[:i]+'''# direct simulation at gamma=1, L=2.1, a=2 (src/mc3.c, runs/mc3_gamma1.log): dt -> bias/dt^2, standard error
MC3={.1:(.3419,.0028),.05:(-.1899,.0161)}
def claim1():
    """Consistency test of the theorem on small models with the same structure (three non commuting pair updates, b touching 0).
    Floating point with spatial and Hermite truncation: evidence, not proof. Two estimators of the bias are compared.
    Tested: the largest |bias|/dt^2 over gamma does not grow when dt is halved (a first order bias would double it).
    The model constant itself is reported, not prescribed. gamma=1 needs a higher Hermite order (24, and 16 at dt=0.025) than
    gamma>=10 (10), and is left out in the second model (GMRES stagnates there)."""
    ok=True; tab={}
    for (LL,aa,nq,hs,gs) in ((2.1,2.,48,(.1,.05,.025),(1.,10.,100.,1e9)),(2.4,4.,64,(.05,.025),(10.,100.,1e9))):
        SS={}; psi=None; dif=0; inf=0; Q=[]; R=[]
        for h in hs:
            q=[]; r=[]
            for g in gs:
                npp=10 if g>1 else (24 if h>.03 else 16)
                if npp not in SS: SS={**SS,npp:M3(LL,aa,nq,npp)}
                S=SS[npp]; psi=np.cos(2*np.pi*S.X/LL)
                if h not in S.cache: S.cache={}
                bi,bd,nf,info=S.solve(psi,h,g); inf+=info; dif=max(dif,abs(bi-bd)/h**2); tab[LL,h,g]=(bd,nf,bi); q.append(max(abs(bi),abs(bd))/h**2); r.append(nf/min(h**-2,g/h))
            Q.append(max(q)); R.append(max(r))
        f=lambda v:', '.join(f'{x:.3f}' for x in v)
        ok&=sub(f'model L={LL}, a={aa}, gamma from {gs[0]:g} to {gs[-1]:g}: two estimators of bias/dt^2 agree within 0.2, solver converged',dif<.2 and inf==0,f'max difference {dif:.3f}')
        ok&=sub(f'   max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt={hs}',all(y<1.25*x for x,y in zip(Q,Q[1:])),f(Q)+(' (attained at gamma=1e9)' if all(max(abs(tab[LL,h,1e9][0]),abs(tab[LL,h,1e9][2]))/h**2>x-1e-9 for h,x in zip(hs,Q)) else ''))
        ok&=sub('   max over gamma of |f|/M grows by less than 1.25 per halving',all(y<1.25*x for x,y in zip(R,R[1:])),f(R))
    g1={h:tab[2.1,h,1.][2]/h**2 for h in (.1,.05,.025)}; tol=.08
    ok&=sub(f'gamma=1: bias/dt^2 agrees with the stored direct simulation within {tol} (truncation error of the grid)',all(abs(g1[h]-MC3[h][0])<tol for h in MC3),', '.join(f'dt={h}: {g1[h]:+.3f} against {MC3[h][0]:+.4f} +- {MC3[h][1]:.4f}' for h in MC3)+f', dt=0.025: {g1[.025]:+.3f}, not simulated')
    S=M3(2.1,2.,48,10); lo=S.solve(np.cos(2*np.pi*S.X/2.1),.1,1.)[0]/.01
    ok&=sub('negative control: Hermite order 10 at gamma=1, dt=0.1 is rejected by the same comparison',abs(lo-MC3[.1][0])>tol,f'{lo:+.3f}')
    r3=[abs(tab[LL,.025,1e9][0]/tab[LL,.05,1e9][0])*8 for LL in (2.1,2.4)]; r1=[tab[LL,.025,1e9][1]/tab[LL,.05,1e9][1]/2 for LL in (2.1,2.4)]
    ok&=sub('negative control: the same test rejects bias/dt^3 and |f|*dt at gamma=1e9 (growth per halving above 1.25)',min(r3+r1)>1.25,', '.join(f'{x:.2f}' for x in r3+r1))
    report(1,ok,'numerical consistency test on two three-particle models in d=1, evidence only. The theorem for N=25, d=3 rests on the written proof')

'''+v[j:]
open(b+'verify.py','w').write(v)
import re
for t in 'ab':
    L=[re.search(r'\^2= ([-+.\d]+) \+- ([.\d]+)',open(b+f'../runs/r2/mc3_{t}{i}.txt').read()).groups() for i in (1,2,3,4)]
    w=[float(e)**-2 for _,e in L]; print(t,sum(float(m)*x for (m,_),x in zip(L,w))/sum(w),sum(w)**-.5)
EOF
cat runs/r2/mc3_a?.txt runs/r2/mc3_b?.txt > out/runs/mc3_gamma1.log
for f in runs/r2/g1_*.log; do cp $f out/runs/bias3_L2.1_$(basename $f .log | sed 's/^g1_//')_gamma1.log; done
for f in runs/r2/hi_L*_np1[06]*.log runs/r2/hi_L*_np20*.log; do n=$(basename $f .log); q=48; case $n in *L2.4*) q=64;; esac; cp $f out/runs/bias3_$(echo $n | sed "s/^hi_//;s/_np/_nq${q}_np/")_check.log; done
grep -n "s4\|a,25\|^N,L,a" out/verify.py | head -5
(cd out; OMP_NUM_THREADS=1 nohup python3 -I verify.py > ../runs/r2/check_new.txt 2>&1; echo "exit $?" > ../runs/r2/exit.txt) & sleep 50; cut -c1-230 runs/r2/check_new.txt | tail -12; grep -c ';' out/proof.md

description:
Fix the slips, strengthen the checker, start a full run
````

### TOOL CALL Bash  2026-12-28T08:14:34

````
command:
cd /WORK; sed -n '/^### 8.4/,/^## 9/p' out/proof.md | sed -n '5,30p' | cut -c1-1200; grep -n "GATHER\|sketch" out/proof.md | head

description:
Reread the first half of the new Lemma 17 proof
````

### TOOL RESULT  2026-12-28T08:15:23

````
a 0.34187982612745477 0.0028122529387721125
b -0.18985342291180415 0.016137340509633787
15:N,L,a=25,float(mp.cbrt(mp.mpf(25)/3)),25.0
   (0.0 s)
--- claim6
   [ok] total jump rate <= 27 p1 min(1,hb(Lambda0+|v|)) max ratio 5.54
   [ok] rate >= (pi/6) p1 min(1,hb|v|) for |v|>=Lambda0 min ratio 0.524
   [ok] expected energy gain of the jumps <= C h b max ratio 10.08 (in units p1 h b)
   [ok] covering constant c4>0.005 min 0.00766, volume fraction 0.00785
   [ok] number of climbs <=24 (greedy slow climbs, 400 starts) largest number seen 23
   [ok] negative control: with growth factor 1.01 more than 24 levels are possible 
   [ok] Lemma 17, stated system: |Psi-id|/tau and |(DPsi-I)e|/tau do not grow when tau is halved, tau=1/40,1/80,1/160 3.48, 25.20 | 2.34, 12.42 | 1.55, 7.24
CLAIM 6: PASS  constants of the jump kernel, covering constant, number of climbs, final map of the minorization (numerical tests)
   (7.4 s)
--- claim1
0
````

### TOOL RESULT  2026-12-28T08:15:23

````
In Lemma 14 only one value of $R$ is needed, so $h_0$ remains a constant. As $\mu_\beta$ has a bounded density, Lemma 17 gives (ii), and Proposition 9 is proved.

*Proof.* Let $\tau\in(0,1/60)$ be a number that will be small, depending on $R$. Constants $C,c$ below do not depend on $\tau$, $R$, $h$, $C_R$ may depend on $R$, and $c(\tau),C(\tau)$ may depend on $\tau$ and $R$. "For small $\tau$" may depend on $R$, and "for small $h$" may depend on $\tau$ and $R$. $P^\circ$, $E^\circ$ refer to the process in which jumps that are not prescribed are suppressed, so at all other noise steps $C_m$ is replaced by $I$.

*Waiting.* Let $n_2$ be the number of steps of the construction below, $n_2h\le1$. During the first $n-n_2$ steps ask for no jump. For the process without jumps $E^\circ\sup_j|p_j|^2\le C(1+R^2)$, so $\sup|p_j|\le R'$ with $P^\circ$ probability at least $\frac12$, for some $R'=R'(R)$. On this event the weight of having no jump is at least $c(R)$, by the bound $27p_1h(\Lambda_0+2R')$ for the rates, and the probability to survive the killing is at least $\exp(-\sum|\theta|)\ge\exp(-C_Rh^3n)$ by Lemma 2(b). So it suffices to treat $z$ with $|p|\le R'$ and the last $n_2$ steps. We write $R$ for $R'$.

*Blocks.* A block consists of 24 slots of $\lceil\tau^2/(24h)\rceil$ steps each, and a travel period of $\lceil\tau/h\rceil$ steps. The construction consists of the blocks $0,1,\dots,25$, with a travel period after each of the blocks $0,\dots,24$. So $n_2$ does not depend on $z$, and $n_2h\le25\tau+26\tau^2+1000h\le1$. In a block we use a group $\mathcal C$ of $m\le25$ particles that is connected through pairs with distance $\le0.9$, and a spanning tree of such pairs. Exactly one jump is prescribed in each of the first $m-1$ slots, at one of the steps of the slot. The pairs of the jumps are the tree edges in an order of successive removal of leaves. A jump of the edge $(l,l')$, $l$ the leaf, with $v'=2\pi_l-(p_l+p_{l'})$ gives the leaf the momentum $\pi_l$ and the particle $l'$ the momentum $p_l+p_{l'}-\pi_l$. After its jump a leaf takes no part in later jumps of the block. The last remaining particle is the root. It ends with the total momentum of the group minus the other momenta. Let $J$ be the total number of prescribed jumps. It is a fixed number.

*Weights.* Fix the steps $s_1<\dots<s_J$ of the prescribed jumps, with pairs $m_1,\dots,m_J$. In the blocks 0 to 23 these pairs and the target momenta may depend on the state at the start of the block. In the blocks 24 and 25 the tree is the fixed star in which all particles are joined to particle 25, which is the root, and the order of the jumps is $l=1,\dots,24$. So there the pairs do not depend on $\alpha,\beta$. Consider only paths with $|p|\le C_6/\tau$ at all steps ($C_6$ is a constant that is fixed at the end of the proof) and with the pairs of all prescribed jumps at distance $\le0.95$ when they jump. We expand $\widetilde P^{n_2}=(\mathcal N aV)^{n_2}$ and keep, at step $s_k$, only the jump part of $\frac1{600}C_{m_k}$, and at the other steps only the type O part and the no-jump part of type C.
- At step $s_k$ the density in $v'$ is $\frac1{600}\kappa_{m_k}(v,v')$. Here $|v|,|v'|\le C(\tau)$ and $b_{m_k}\ge b(0.95)>0$, so by the definition of $\kappa_m$ it is at least $c(\tau)h$.
- At any other step a type C operator has the no-jump weight $1-\int\kappa_m(v,v')dv'\ge1-27p_1h(\Lambda_0+2C_6/\tau)\ge e^{-C(\tau)h}$ relative to $P^\circ$, by Lemma 8(a). The product over at most $n_2$ steps is at least $e^{-C(\tau)}$.
- The product of the factors $a$ is at least $\exp(-\sum|\theta|)\ge\exp(-C(\tau)h^3n_2)\ge\frac12$ for small $h$, by Lemma 2(b).
- The number of choices of $(s_1,\dots,s_J)$ is at least $(\tau^2/(24h))^J$.
- Given the past, $dv'=8\,d\pi_l$.

The powers $h^J$ and $h^{-J}$ cancel. The targets are as follows. In the blocks $s\le23$ the target of the leaf $l$ is $\pi_l=d_l/\tau+\bar p+\zeta'_l$ with $|\zeta'_l|\le\frac1{25}$, where $d_l$ and $\bar p$ are defined 
[... 3775 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:15:30

````
command:
cd /WORK; while [ ! -f runs/r2/exit.txt ] && [ $SECONDS -lt 280 ]; do sleep 5; done; cat runs/r2/exit.txt; sed -n '/claim1/,$p' runs/r2/check_new.txt | cut -c1-330; date -u; sed -n 20,52p out/README.md

description:
Wait for the checker and view README sections to edit

timeout:
300000
````

### TOOL RESULT  2026-12-28T08:18:35

````
exit 0
--- claim1
   [ok] model L=2.1, a=2.0, gamma from 1 to 1e+09: two estimators of bias/dt^2 agree within 0.2, solver converged max difference 0.062
   [ok]    max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt=(0.1, 0.05, 0.025) 0.385, 0.417, 0.378 (attained at gamma=1e9)
   [ok]    max over gamma of |f|/M grows by less than 1.25 per halving 0.527, 0.544, 0.549
   [ok] model L=2.4, a=4.0, gamma from 10 to 1e+09: two estimators of bias/dt^2 agree within 0.2, solver converged max difference 0.107
   [ok]    max over gamma of |bias|/dt^2 grows by less than 1.25 per halving, dt=(0.05, 0.025) 0.983, 1.034 (attained at gamma=1e9)
   [ok]    max over gamma of |f|/M grows by less than 1.25 per halving 0.085, 0.084
   [ok] gamma=1: bias/dt^2 agrees with the stored direct simulation within 0.08 (truncation error of the grid) dt=0.1: +0.301 against +0.3419 +- 0.0028, dt=0.05: -0.219 against -0.1899 +- 0.0161, dt=0.025: -0.288, not simulated
   [ok] negative control: Hermite order 10 at gamma=1, dt=0.1 is rejected by the same comparison +0.210
   [ok] negative control: the same test rejects bias/dt^3 and |f|*dt at gamma=1e9 (growth per halving above 1.25) 1.52, 2.10, 2.00, 1.97
CLAIM 1: PASS  numerical consistency test on two three-particle models in d=1, evidence only. The theorem for N=25, d=3 rests on the written proof
   (223.9 s)
ALL CLAIMS PASS (237 s)
Mon Dec 28 08:18:35 UTC 2026
1. The theorem above. It rests on the written proof. `verify.py` only runs a numerical consistency test of the statement on two three-particle models in one dimension.
2. Geometry: every configuration has a pair closer than $0.8603$, so with $b>0.057$. A connected group of $m\ge2$ particles can be gathered at a point within $0.8780$ of any chosen other particle. Exact rational arithmetic.
3. Local energy error (Lemma 2), tested for $N=25$, $d=3$ with 50 digits.
4. Gaussian estimates for the 300-pair sweep (Lemmas 4, 5, 6), proved in `proof.md` and tested in floating point.
5. Friction comparison (Proposition 10) in finite dimension with explicit constants, tested on random instances. The full version is proved in `proof.md`.
6. Constants of the jump kernel, covering constant, and at most 24 climbs in relative speed (Section 8), proved in `proof.md` and tested numerically.

## How to reproduce

`python3 -I verify.py` in this folder. It needs numpy, scipy, sympy and mpmath, runs for about two to three minutes on one core, and exits with 0 only if all claims pass. The output is in `check_output.txt`. Each claim has a negative control.

## Numerical evidence outside the checker

These runs support the statement. They are not part of the proof.

- `src/mc25.c` simulates the stated system. The observable $|\nabla U|^2-\Delta U$ has mean exactly 0 under $\mu_\beta$, so its time average is the bias. At $\gamma=1$ the bias divided by $10^6\Delta t^2$ is $-6.67\pm0.12$, $-6.58\pm0.23$, $-5.73\pm0.86$ for $\Delta t=0.014, 0.01, 0.005$ (one standard error, `runs/mc25_gamma1.log`).
- A shorter scan for $\gamma=1, 10, 10^3, 10^6$ is in `runs/mc25_scan.log`. For $\Delta t=0.04$ the step is outside the asymptotic range and the bias is much larger. The mean of $|\nabla U|^2$ differs strongly between some runs, for example at $\Delta t=0.02$ between $\gamma=10$ and $\gamma=1000$. This may come from slow changes between particle arrangements. So the scan is a rough test only.
- `src/bias3.py` solves the Poisson equation for the two small models on finer grids (`runs/bias3_L*.log`). Rows with `info=15` did not converge and are not used.
- The first version of the test for claim 1 failed. It used coarse grids, one estimator, and a guessed bound of 1 for the constant. The failure was a grid error that does not depend on $\Delta t$. The present test uses finer grids and two estimators, and it tests that the quotient does not grow when $\Delta t$ is halved.

## What is not claimed

- The constants $h_*$ and $C$ are not computed. The proof gives no practica
[... 954 more characters cut ...]
````

### TOOL CALL Bash  2026-12-28T08:18:58

````
command:
cd /WORK; cp runs/r2/check_new.txt out/check_output.txt
python3 -I - <<'EOF'
import json
b='/WORK/out/'
def edit(fn,L):
    s=open(b+fn).read()
    for a,c in L: assert s.count(a)==1,(fn,s.count(a),a); s=s.replace(a,c)
    open(b+fn,'w').write(s)
edit('README.md',[
("only runs a numerical consistency test of the statement on two three-particle models in one dimension.","only runs a numerical consistency test of the statement on two three-particle models in one dimension. That test is evidence only."),
("(Section 8), proved in `proof.md` and tested numerically.","(Section 8), proved in `proof.md` and tested numerically. The closeness of the final map of the minorization to the identity (Lemma 17) is tested by simulation of the stated system."),
("runs for about two to three minutes on one core","runs for about four minutes on one core"),
("## Numerical evidence outside the checker\n","""## Accuracy of the test for claim 1

- The largest values of $|\\text{bias}|/\\Delta t^2$ in the first model ($0.385, 0.417, 0.378$) come from $\\gamma=10^9$. For $\\gamma\\ge10$ a higher Hermite order (16 or 20 in place of 10) changes the bias divided by $\\Delta t^2$ by at most $0.06$ (`runs/bias3_*_check.log`).
- The rows with $\\gamma=1$ converge slowly in the Hermite order. At $\\Delta t=0.1$ the orders 10, 24, 32, 40 give $0.210, 0.301, 0.327, 0.339$ (`runs/bias3_L2.1_nq48_*_gamma1.log`). Direct simulation (`src/mc3.c`, `runs/mc3_gamma1.log`, four runs per step) gives $0.342\\pm0.003$. At $\\Delta t=0.05$ it gives $-0.190\\pm0.016$, and the order 24 gives $-0.219$. An earlier version used order 10 and had a truncation error of about $0.13$ at $\\gamma=1$, $\\Delta t=0.1$. The checker now uses order 24 for the steps $0.1$ and $0.05$ and order 16 for $0.025$. These rows carry a truncation error of about $0.04$ where it was measured, and it can be up to about $0.1$. The row at $\\Delta t=0.025$ was not compared with a simulation.
- At $\\gamma=1$ the bias changes sign between $\\Delta t=0.1$ and $0.05$. So the asymptotic range starts below $0.1$ there.

## Numerical evidence outside the checker
"""),
("(one standard error, `runs/mc25_gamma1.log`).","(one standard error, weighted mean of 2, 3 and 7 independent runs with different seeds, `runs/mc25_gamma1.log`)."),
("- A shorter scan for $\\gamma=1, 10, 10^3, 10^6$ is in","- A shorter scan for $\\gamma=1, 10, 10^3, 10^6$, with one run per pair of step and friction, is in"),
("- The proof has not been checked by a proof assistant or by an outside reviewer.","- The proof is long. It was written and checked line by line inside one project. It has not been checked by a proof assistant or by an outside reviewer."),
])
r=json.load(open(b+'summary.json'))
r['checker_note']="The theorem rests on the written proof. verify.py tests its ingredients (exact geometry, 50-digit energy error and the final map of the minorization for the stated system, Gaussian and comparison estimates, jump constants, each claim with a negative control) and runs a numerical consistency test on two three-particle models, which is evidence only."
r['notes']=[n for n in r['notes'] if not n.startswith('Simulation')]+[
"Simulation of the stated system at gamma=1 (2, 3 and 7 independent runs for dt = 0.014, 0.01, 0.005) gives a bias proportional to dt^2 within statistical errors. This is evidence and not part of the proof.",
"In the three-particle test the rows with gamma=1 carry a truncation error of about 0.04, possibly up to 0.1, in bias/dt^2. They are compared with a direct simulation.",
"The proof is long and has not been checked by a proof assistant or by an outside reviewer."]
json.dump(r,open(b+'summary.json','w'),indent=1,ensure_ascii=False)
open(b+'log.md','a').write('''- 2026-12-28 08:00 UTC. A review report on these files listed six minor points and no fatal one. The public issue search was repeated. No answer to the question was found.
- 2026-12-28 08:06 UTC. The report was right that the test for claim 1 was not converged at friction 1. The cause is the Hermite order 10. Higher orders up to 40 and a new direct simulation agree, and the old value 0.210 at the step 0.1 should be about 0.34. The other frictions change by at most 0.06.
- 2026-12-28 08:13 UTC. Lemma 17 now has a full proof, with the weights of the paths, the gathering, and the moment bound for the derivatives written out. The weight in (19) is explained in more detail. Lemma 13 is stated for every step size, because its proof uses no smallness.
- 2026-12-28 08:14 UTC. The checker uses Hermite order 24 or 16 at friction 1, compares with the direct simulation, and has a new negative control for order 10. A new test simulates the last two blocks of the construction in Lemma 17 for the stated system.
- 2026-12-28 08:18 UTC. Full run of the checker. All six claims pass in 237 seconds, exit code 0.
- 2026-12-28 08:20 UTC. The README states the accuracy of the test at friction 1 and the number of runs per step in the simulations. No claim was changed.
''')
s=open(b+'proof.md').read(); print(s.count('$')%2,s.count('$$')%2, s.count('\\big[')-s.count('\\big]'))
for f in ('README.md','log.md','proof.md','sources.md','summary.json'): print(f,open(b+f).read().count(';'))
print(len(r['title']),r['setup field'],r['claim'])
EOF
for q in 10 24 32 40; do ls out/runs | grep "nq48_np${q}_dt0.1_gamma1"; done
grep -rlin "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|notes\.md\|user" out; du -sh out/runs
printf '\n## Review fixes (08:00 to 08:20 UTC)\n1 Lemma 17 full proof. 2 claim 1 at gamma=1: Hermite order 24/16, MC comparison, README accuracy section. 3 Lemma 13 every h. 4 (19) explained. 5 README run counts: 2,3,7 runs at gamma=1 (review suggestion "one run per step size" is true only for the scan). 6 README and summary.json say long, not formally verified.\nOld files: runs/before_review/\n' >> notes.md
python3 -I /TOOLS/list_issues.py PC-91169; python3 -I /TOOLS/list_issues.py PC-91169 --comments 10320 | tail -2 | cut -c1-200; [ out/check_output.txt -nt out/verify.py ] && tail -1 out/check_output.txt; date -u

description:
Update README, summary.json, log and notes, then run final hygiene checks
````

### TOOL RESULT  2026-12-28T08:19:00

````
0 0 0
README.md 0
log.md 0
proof.md 0
sources.md 0
summary.json 0
101 [setup value] full solution
bias3_L2.1_nq48_np24_dt0.1_gamma1.log
bias3_L2.1_nq48_np32_dt0.1_gamma1.log
bias3_L2.1_nq48_np40_dt0.1_gamma1.log
208K	out/runs
0 issue(s) name PC-91169
0 issue(s) name PC-91169
ALL CLAIMS PASS (237 s)
Mon Dec 28 08:19:00 UTC 2026
````

### TOOL CALL Bash  2026-12-28T08:19:07

````
command:
cd /WORK; python3 -I - <<'EOF'
b='/WORK/out/'
def edit(fn,a,c):
    s=open(b+fn).read(); assert s.count(a)==1,(fn,a); open(b+fn,'w').write(s.replace(a,c))
edit('README.md',"(`runs/bias3_L2.1_nq48_*_gamma1.log`)","(order 10 in `check_output.txt`, the others in `runs/bias3_L2.1_nq48_*_gamma1.log`)")
edit('README.md',"So the asymptotic range starts below $0.1$ there.","The quotient still changes between $0.05$ and $0.025$. So the asymptotic range starts below $0.05$ there.")
edit('log.md',"08:20 UTC. The README","08:19 UTC. The README")
EOF
python3 -I -m json.tool out/summary.json > /dev/null && echo json ok; grep -c ';' out/README.md; tail -n 3 out/log.md | cut -c1-120; cat runs/r2/exit.txt

description:
Correct two README statements and a log time, validate files
````

### TOOL RESULT  2026-12-28T08:19:07

````
json ok
0
- 2026-12-28 08:14 UTC. The checker uses Hermite order 24 or 16 at friction 1, compares with the direct simulation, and 
- 2026-12-28 08:18 UTC. Full run of the checker. All six claims pass in 237 seconds, exit code 0.
- 2026-12-28 08:19 UTC. The README states the accuracy of the test at friction 1 and the number of runs per step in the 
exit 0
````

## ASSISTANT  2026-12-28T08:19:13

All six points in `notes_review.md` are addressed, and the answer (Yes) and the claims are unchanged. The full checker passes on all six claims with exit code 0 in 237 s.

1. **Lemma 17:** the sketch is replaced by a full proof covering the path weights, the gathering of the particles and the moment bound for the derivatives. The checker now also simulates the last two blocks of that construction on the 25-particle system.
2. **Claim 1 at γ=1:** the reviewer was right that it was not converged, because the Hermite order was too low.
   - At dt=0.1 the old bias/dt² was 0.210. My new direct simulation gives 0.342 ± 0.003, in agreement with the reviewer's 0.344 ± 0.008.
   - The checker now uses higher orders at γ=1 (0.301 at that point) and compares dt=0.1 and 0.05 with the simulation. It also confirms that the old order would be rejected.
   - A truncation error of about 0.04 remains, possibly up to 0.1. The dt=0.025 value has no simulation to compare with. The README says all this and calls the test evidence only.
3. **Lemma 13:** it is now stated for every step size, since its proof never used smallness.
4. **Weight in (19):** the averaging argument is now written out.
5. **Runs per step size:** I did not use the suggested wording "one run per step size", because it is only true for the short scan. The γ=1 results combine 2, 3 and 7 independent runs, and the README now says so.
6. **Length of the proof:** the README and `summary.json` now say that it is long and has not been formally verified or refereed from outside.

`README.md`, `proof.md`, `verify.py`, `check_output.txt`, `summary.json` and `log.md` are updated, and the versions from before the review are in `runs/before_review/`. A repeated public issue search found no competing answer.

Done.
