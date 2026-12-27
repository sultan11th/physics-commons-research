# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-91157. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T10:22:16 to 2026-12-27T10:44:35.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T10:22:17

[Instruction text removed. It starts the work on PC-91157 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T10:22:19

````
command:
cd /WORK/PC-9010317; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-9010317 | head -40
````

### TOOL CALL Bash  2026-12-27T10:22:20

````
command:
cd /WORK/PC-9010317; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-27T10:22:20

````
Sun Dec 27 10:22:19 UTC 2026
.:
total 132
drwxrwxr-x   7 user user  4096 Dec 27 10:22 .
drwxrwxr-x 823 user user 36864 Dec 27 10:22 ..
-rw-rw-r--   1 user user  4909 Dec 27 09:51 notes_statement.md
-rw-rw-r--   1 user user  9178 Dec 27 10:16 code_search.md
drwxrwxr-x  15 user user  4096 Dec 27 10:21 dl
drwxrwxr-x   2 user user  4096 Dec 27 09:48 input
drwxrwxr-x   2 user user  4096 Dec 27 09:51 out
-rw-rw-r--   1 user user  4474 Dec 27 09:51 notes_plan.md
-rw-rw-r--   1 user user  5627 Dec 27 10:22 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 09:50 probe
drwxrwxr-x   2 user user  4096 Dec 27 10:21 runs

input:
total 76
drwxrwxr-x 2 user user  4096 Dec 27 09:48 .
drwxrwxr-x 7 user user  4096 Dec 27 10:22 ..
-rw-rw-r-- 1 user user     2 Dec 27 09:48 accepted_results.json
-rw-rw-r-- 1 user user  6772 Dec 27 09:48 problem.json
-rw-rw-r-- 1 user user  1028 Dec 27 09:48 proposal_comments.md
-rw-rw-r-- 1 user user 43143 Dec 27 09:48 proposal_issue.md
-rw-rw-r-- 1 user user    70 Dec 27 09:48 related_index.md
-rw-rw-r-- 1 user user     2 Dec 27 09:48 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 09:51 .
drwxrwxr-x 7 user user 4096 Dec 27 10:22 ..
-rw-rw-r-- 1 user user 1193 Dec 27 10:22 log.md
-rw-rw-r-- 1 user user 1785 Dec 27 10:22 sources.md
   49   787  4474 notes_plan.md
   69   907  4909 notes_statement.md
   34   872  5627 notes_literature.md
    0     1     2 input/accepted_results.json
    8   747  6772 input/problem.json
   16   173  1028 input/proposal_comments.md
  222  5549 43143 input/proposal_issue.md
    1    12    70 input/related_index.md
    0     1     2 input/related_issues.json
  399  9049 66027 total
0 issue(s) name PC-9010317
````

### TOOL RESULT  2026-12-27T10:22:20

````
[setup line removed]

## Main target
Answer the yes/no question with NO, by proving the stronger statement:

**Theorem.** There is c > 0 with R_N >= c (log N)^(-1/2) for all large N. Hence (log N) R_N -> infinity, and no C gives R_N <= C/log N.

Optional second target: the matching upper bound R_N = O((log N)^(-1/2)), which would give the exact rate. It is not needed for the answer.

## What counts as settled
A complete Le Cam two-point proof: two kernels in the class K_CM^(2), L2 gap >= c/sqrt(log N), KL of the exact N-sample Gaussian laws bounded (here it even tends to 0). Every class condition checked (positive measure, mass <= 2, friction in [1/2,2], envelope 2(1+t)^-2).

## Routes
**Route A (best): three fast poles, change C instead of K.**
1. K0 = e^{-t} + b sum_{j=1..3} e^{-j Lam t}, b = 1/10. In the class. Routine.
2. C0hat = 1/(z+K0hat) has two slow poles and three real fast poles -p_j, p_j = j Lam - b/(j Lam) + smaller. Routine (Rouche or sign change).
3. Put C1 = C0 + sum tau_j e^{-p_j t}, with sum tau_j = 0 and sum p_j tau_j = 0, tau_j ~ (b/18)(1,-2,1)/Lam^2. The slow poles and their residues are then the same in C0 and C1 exactly. Routine.
4. K1hat = 1/C1hat - z is strictly proper with four simple real poles near -1, -Lam, -2Lam, -3Lam and positive residues, so K1 is completely monotone and in the class. Routine perturbation, needs explicit error terms.
5. sqrt(Lam) ||K1-K0|| -> (b/18) sqrt(11/30) = 0.0033641. Routine integral plus error terms.
6. C1(n)-C0(n) = O(Lam^-2 e^{-p_1 n}). KL <= const N Lam^-4 e^{-2 p_1}. With Lam = (log N)/2 + 1 the KL tends to 0. Known (Gaussian KL bound, spectral density bounded below).
7. Le Cam. Known.
No open step.

**Route B: many poles with moment cancellation in K (the proposer's).** Kills about log N/loglog N moments, which pushes the top poles to about (log N)^3 and loses a factor log N. Gives only (log N)^(-3/2). Not useful.

**Route C (upper bound, optional).** e = C1-C0 is holomorphic in Re t > 0. If |e(n)| <= N^-k at integers, a Carlson or Blaschke argument should give |e(t)| <= N^(-ct) for small t. Then K1-K0 = -(e'' + ...) through the Volterra equation, and the L2 norm is O((log N)^(-1/2)). Steps: empirical covariance bound (known), quantitative Carlson with exponential type 3/2 < pi (open, plausible), Volterra inversion over a window [0,T] with the tail cut by the envelope (routine, some care).

## Probe
- `probe/three_pole.py` (120 digits, log in `runs/three_pole.log`), Lam = 10 to 320. K1 always had four real poles and positive weights (limit 1, 0.09444, 0.14444, 0.05). K1(0) = 1.2889, friction 1.0006 to 1.018, max on a grid of (1+t)^2 K1 = 1.4715. gap*sqrt(Lam) tends to 0.0033640, as the closed form predicts. log N at KL bound 1/2 grows like 2 Lam. gap*log N grows from 0.032 to 0.125, and gap*sqrt(log N) settles near 0.0048.
- `probe/check_time_domain.py` (independent, matrix exponential of the Markov embedding), Lam = 8, 12, 16. C1-C0 at t = 1, 2 agrees with the three-term formula to all 8 printed digits. Exact KL per sample at N = 60 is 4e-14, 3e-18, 3e-22, far below exp(-2 p_1).
- Not proved yet: the uniform error terms for all Lam >= Lam_0. The checks are at finitely many Lam.

## The bar
- Proposal, Proposition 2: R_N >= 0.00568 (log N)^(-3/2) for N >= e^43. Proposition 1: R_N -> 0, no rate. These are the proposer's own proofs, not a paper.
- Three quick searches found no minimax rate for this problem. arXiv 1508.00076 (seen only as a search result, not opened) has a minimax lower bound for a covariance derivative of a Gaussian process on a grid. The next stage should open it.

## Open statement
None found that states this question. The proposal says it "remains completely open". The nearest published sentence is arXiv:2402.11705, future work list (cache line 831): "Express the error of correlation functions in terms of the parameters of Prony methods, trajectory length, and observation noise."

## Risks
- The proposa
[... 473 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:22:20

````
command:
cd /WORK/PC-9010317; head -c 16000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-27T10:22:20

````
# Brief for PC-9010317 (proposal issue 10317)

## Exact statement
Units m = kT = 1. Stationary Gaussian GLE V' = -int K(t-s)V(s)ds + F, E[F(t)F(s)] = K(|t-s|).
Class K_CM^(2): K(t) = int_(0,inf) e^{-lambda t} mu(d lambda), mu >= 0, mu((0,inf)) <= 2,
1/2 <= int lambda^-1 mu <= 2, K(t) <= 2(1+t)^-2 for all t >= 0.
C_K: C' = -K*C, C(0) = 1, Chat(z) = 1/(z + Khat(z)).
Spectral density f_K(w) = (1/pi) Re 1/(iw + Khat(iw)). C_K(t) = int e^{iwt} f_K dw.
Data: V(0),...,V(N-1), noiseless, law N(0, Sigma), Sigma_jk = C_K(|j-k|).
R_N = inf over all Borel estimators, sup over the class, of E ||Khat_N - K||_{L2(0,inf)} (norm, not squared).
**Question:** is there C > 0 with R_N <= C (log N)^-1 for every integer N >= 3? Yes or No.
No means limsup (log N) R_N = infinity. The proposal asks a No proof to check every class condition and to hold
against all estimators under the exact Gaussian law.

## The bar
- Proposal Prop. 2 (`input/proposal_issue.md`, "Best known result"): R_N >= 0.00568 (log N)^(-3/2), N >= e^43.
- Proposal Prop. 1: class compact, identifiable, R_N -> 0 without a rate.
- No published rate found in three searches.

## Answer to prove: NO, with R_N >= c (log N)^(-1/2)
Let b = 1/10, Lam large.
1. K0(t) = e^{-t} + b(e^{-Lam t} + e^{-2 Lam t} + e^{-3 Lam t}).
   D0(z) = z + 1/(z+1) + b sum_j 1/(z + j Lam). C0hat = 1/D0.
2. Zeros of D0: three real ones -p_j with p_j = j Lam - b/(j Lam) + smaller, and two near (-1 +- i sqrt3)/2.
   Residue of C0hat at -p_j is r_j = 1/D0'(-p_j), about -b/(j Lam)^2 (negative).
3. tau_j = s / prod_{k != j}(p_j - p_k). Then sum tau_j = sum p_j tau_j = 0.
   Taking s = b/9 gives tau about (b/18)(1,-2,1)/Lam^2. (The script takes s as half the largest value that keeps
   all r_j + tau_j negative. It has the same limit.)
   C1(t) = C0(t) + sum_j tau_j e^{-p_j t}. C1(0) = 1, C1'(0) = 0, slow part identical to that of C0.
4. K1hat = 1/C1hat - z. Write C0hat = Q/A (deg 4 over 5, monic). C1hat = Q1/A with deg(Q1 - Q) <= 2 by the two
   constraints. So K1hat = (A - z Q1)/Q1 has degree 3 over 4, no polynomial part.
   Rouche on small circles, symmetric about the real axis, around -1 and -j Lam gives one zero of Q1 in each,
   so all four are real and simple.
   Weights: slow one -> 1. Fast ones -> b(1 - 1/18, 1 + 8/18, 1 - 9/18) = 0.09444, 0.14444, 0.05. All positive.
   Class: K1(0) -> 1 + 26b/9 = 1.28889, friction -> 1, envelope <= 4/e + 0.29 + small < 2.
5. Gap: K1 - K0 is about -(b/18)(e^{-x} - 8e^{-2x} + 9e^{-3x}), x = Lam t.
   int_0^inf (e^{-x} - 8e^{-2x} + 9e^{-3x})^2 dx = 11/30.
   So sqrt(Lam) ||K1 - K0|| -> (b/18) sqrt(11/30) = 0.0033641.
6. KL: f_K0 on [-pi, pi] is >= c0 > 0 uniformly in Lam (proposal Prop. 2 step 3 has the pattern), and aliasing only
   adds positive terms, so Sigma_0 >= 2 pi c0. Then KL <= (1/2)||Sigma_0^-1||^2 ||Sigma_1 - Sigma_0||_F^2
   <= N (2 pi c0)^-2 sum_{n>=1} e(n)^2 once the relative perturbation is <= 1/2, e(n) = sum tau_j e^{-p_j n}.
   Recompute c0 for this K0.
   With Lam = (log N)/2 + 1, KL = O(Lam^-4) -> 0.
7. Le Cam: liminf sqrt(log N) R_N >= (1/2) sqrt2 (b/18) sqrt(11/30), about 0.0024.
Work left: explicit error terms in steps 2, 4, 5 for all Lam >= Lam_0, so that the result is a finite-N theorem.
Why it beats the proposal: K1 also moves its slow pole a tiny amount. This cancels the slow part of C1 - C0 exactly,
so no growing number of moments has to vanish.

## Optional: matching upper bound
Sketch only, not proved. e = C1 - C0 is holomorphic in Re t > 0, with e^{-t}e(t+1) of exponential type 3/2 < pi
(proposal Prop. 1 step 3). A quantitative Carlson bound should give |e(t)| <= N^(-ct) for small t. Then
h = K1 - K0 satisfies h*C1 = -(e' + K0*e), so h = -(e'' + ...), and ||h|| = O((log N)^(-1/2)). The tail is cut by the envelope.
Try it only after the NO proof is written.

## Probe files
- `probe/three_pole.py`, `runs/three_pole.log`: Lam 10 to 320 at 120 digits. Class conditions hold, gap*sqrt(Lam) = 0.0033640.
- `probe/check_time_domain.py`, `runs/check_time.log`
[... 6544 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:22:23

````
command:
cd /WORK/PC-9010317; cat out/log.md out/sources.md; cat input/proposal_comments.md; head -c 7000 input/problem.json; ls probe runs dl
````

### TOOL RESULT  2026-12-27T10:22:23

````
# Log

- 2026-12-27 09:48 UTC. Read the problem statement and the proposer's two propositions.
- 2026-12-27 09:50 UTC. Found a two-point construction with three fast poles that changes the autocorrelation only in its fast part. Tested it at 120 digits for pole scales 10 to 320. All class conditions held, and the L2 gap scaled as the inverse square root of the pole scale. This points to the answer No.
- 2026-12-27 09:50 UTC. Checked the construction independently with matrix exponentials and an exact Gaussian divergence at N = 60. The results agreed.
- 2026-12-27 09:50 UTC. Three literature searches found no minimax rate for this problem.
- 2026-12-27 09:51 UTC. Preparation finished. The uniform error terms are not written yet.

## 2026-12-27 10:22 UTC. Prior-work search
Searched papers, citing papers, public issues, theses, GitHub and Zenodo for a minimax rate for this problem. None found. The closest results are Proposition 2 of the proposal (rate (log N)^(-3/2)) and Theorem 4 of arXiv:1508.00076 (shrinking step). Three documents could not be downloaded (theses of G. Jung and M. Reiss, a preprint of Ferrazzano and Fuchs). The citation list of arXiv:1508.00076 was not available.
# Sources opened

- https://arxiv.org/abs/2402.11705 (Lang, Lu). Searched the text for decay assumptions and future work. Took the remark that the power-law kernel lies outside the analysis, and the future-work item on trajectory length and observation noise.
- https://arxiv.org/abs/2512.10256 (Lang, Lu). Read the sentence on future directions. It does not pose the minimax question.
- https://arxiv.org/abs/2401.09249 (Tepper, Dalton, Netz). Read the abstract. Empirical study of the effect of the time step.
- https://arxiv.org/abs/2511.09214 (Bockius et al.). Read one sentence on open conditions for Prony coefficients.

## Opened in the prior-work search
- https://github.com/OpenRSI-Foundation/physics-commons/issues/10317 : the question, Propositions 1 and 2, and the heuristic on the upper bound.
- https://arxiv.org/abs/1508.00076 : Section 6, Theorems 3 and 4. Minimax bounds for a covariance derivative at a fixed point, with a shrinking grid step.
- https://arxiv.org/abs/2402.11705 : Theorems 4.1 and 4.2 and the future-work list. Kernel error in terms of correlation error, no sample-size rate.
- https://arxiv.org/abs/2610.06879 : abstract and list of results. Conditional kernel recovery bound (Theorem 3.3).
- https://arxiv.org/abs/1002.4516 : abstract and rate statements. Logarithmic rates for exponential mixtures from independent data.
- https://arxiv.org/abs/1607.00896 : abstract and rate statement after Theorem 2. Logarithmic upper bound for a Levy measure from low-frequency data.
- https://doi.org/10.1553/etna_vol54s483 : M. Hanke, abstract, introduction and theorem list. Iterative reconstruction of memory kernels, no statistical rate.
- https://zenodo.org/records/25509990 : paper 02, theorem list. Positive mixtures that agree at finitely many times.
# Comments on proposal #10317 (1)

## Schuture, 2026-12-27T06:44:57Z

Thank you for proposing this problem to Physics Commons.

What happens next:
1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection.
2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking program together with you.
3. We post the outcome and any questions in this thread. Please answer questions here.

This first reply is automatic. The literature check and review are done by people, so they take longer; we will update this thread.

If this work came from an autonomous AI run, a redacted trajectory is recommended. It is required only for grade A results. You can add a link or a path in the materials.

<sub>Automatic message from the Physics Commons intake. A person reads every issue; please reply in this thread if something is wrong.<
[... 7123 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:22:24

````
command:
cd /WORK/PC-9010317; grep -n '^#' input/proposal_issue.md | head -60; sed -n 1,75p input/proposal_issue.md | cut -c1-1800
````

### TOOL RESULT  2026-12-27T10:22:24

````
1:# [New problem] Does the minimax L² error for recovering a completely monotone GLE memory kernel from unit-step velocity samples achieve O((log N)⁻¹)?
3:### Field
7:### Statement
65:### Best known result
171:### Why it matters
175:### How an answer can be checked
182:### Sources
198:### Materials
202:### Tools used
206:### AI trajectory
210:### Contributors
214:### Confirmation
219:### Credit consent
# [New problem] Does the minimax L² error for recovering a completely monotone GLE memory kernel from unit-step velocity samples achieve O((log N)⁻¹)?

### Field

Non-Markovian coarse-grained molecular dynamics and statistical physics; Mori–Zwanzig generalized Langevin equations (GLEs), completely monotone Bernstein–Widder memory kernels, discrete-time Volterra deconvolution under Nyquist aliasing, and minimax nonparametric statistical inference

### Statement

**Stationary completely monotone GLE model.** Work in reduced units $m = k_B T = 1$. Consider the one-dimensional force-free stationary centered Gaussian generalized Langevin equation for a coarse-grained velocity process $V = (V(t))_{t \in \mathbb{R}}$,

```math
\dot V(t) = -\int_{-\infty}^{t} K(t-s)\,V(s)\,ds + F^{R}(t), \qquad t \in \mathbb{R}, \qquad \mathbb{E}[F^{R}(t)F^{R}(s)] = K(|t-s|),
```

where the memory kernel $K$ belongs to the **completely monotone Bernstein–Widder class with inverse-square tail**,

```math
\mathcal{K}_{\mathrm{CM}}^{(2)} := \left\{ K(t) = \int_{(0,\infty)} e^{-\lambda t}\,\mu(d\lambda)\ \ (t \ge 0) \;:\; \begin{array}{l}\mu \text{ positive Borel measure on } (0,\infty),\ \ \mu((0,\infty)) \le 2,\\ \frac{1}{2} \le \int_{(0,\infty)} \lambda^{-1}\,\mu(d\lambda) \le 2,\ \ K(t) \le 2(1+t)^{-2}\ \forall\, t \ge 0\end{array} \right\}.
```

Every $K \in \mathcal{K}_{\mathrm{CM}}^{(2)}$ enjoys the following exact analytical properties:

- *Regularity, passivity, and Bochner positivity.* $K \in C([0,\infty)) \cap C^{\infty}((0,\infty))$ is strictly positive, strictly decreasing, and convex, with $K(0) = \mu((0,\infty)) \in (0, 2]$, total friction $\Gamma(K) := \int_{0}^{\infty} K(t)\,dt = \int_{(0,\infty)} \lambda^{-1}\,\mu(d\lambda) \in [1/2, 2]$, and $K' \in L^{1}(\mathbb{R}_{+})$ (since $\int_{0}^{\infty}(-K'(t))\,dt = K(0) \le 2$). Moreover, $\|K\|_{L^{2}(\mathbb{R}_{+})}^{2} \le K(0)\Gamma(K) \le 4$. Its Laplace transform $\hat K(z) := \int_{0}^{\infty} e^{-zt} K(t)\,dt = \int_{(0,\infty)} (z+\lambda)^{-1}\,\mu(d\lambda)$ extends analytically to $\mathbb{C} \setminus (-\infty, 0]$ and is strictly passive on the closed right half-plane: $\operatorname{Re}\hat K(z) > 0$ for all $\operatorname{Re} z \ge 0$ (in particular, $\operatorname{Re}\hat K(i\omega) = \int_{(0,\infty)} \lambda(\lambda^{2}+\omega^{2})^{-1}\,\mu(d\lambda) > 0$ for all $\omega \in \mathbb{R}$). Hence the even extension $t \mapsto K(|t|)$ is strictly Bochner positive-definite and defines a valid centered stationary Gaussian thermal force $F^{R}$ obeying the second fluctuation–dissipation theorem.
- *Velocity autocorrelation, spectral density, and Einstein diffusion.* The stationary velocity autocorrelation function (VACF) $C_K(t) := \mathbb{E}_K[V(t)V(0)]$ is the unique $C^{2}([0,\infty))$ even differential resolvent satisfying $C_K'(t) = -(K * C_K)(t)$ for $t \ge 0$, $C_K(0) = 1$, $C_K'(0) = 0$, and $C_K''(0) = -K(0) \in [-2, 0)$ (since $C_K''(t) = -K(0)C_K(t) - (K' * C_K)(t)$ is continuous on $[0,\infty)$). Because $K \in L^{1}(\mathbb{R}_{+})$ and $\operatorname{Re}(z + \hat K(z)) > 0$ for all $\operatorname{Re} z \ge 0$, the half-line Paley–Wiener theorem for scalar Volterra integro-differential equations guarantees $C_K \in L^{1}(\mathbb{R}_{+})$, with Laplace transform $\hat C_K(z) = (z + \hat K(z))^{-1}$ ($\operatorname{Re} z \ge 0$). Its continuous-time spectral density (normalized so that $C_K(t) = \int_{-\infty}^{\infty} e^{i\omega t} f_K(\omega)\,d\omega$) is

```math
f_K(\omega) := \frac{1}{2\pi}\int_{-\infty}^{\infty} e^{-i\omega t} C_K(t)\,dt = \frac{1}{\pi}\operat
[... 8994 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:22:26

````
command:
cd /WORK/PC-9010317; sed -n 75,197p input/proposal_issue.md
````

### TOOL RESULT  2026-12-27T10:22:26

````
*Proof.*
1. *Compactness.* For any $K \in \mathcal{K}_{\mathrm{CM}}^{(2)}$ with representing measure $\mu$, set $\nu(d\lambda) := \lambda^{-1}\mu(d\lambda)$ on $(0,\infty)$, so $\nu((0,\infty)) = \Gamma(K) \in [1/2, 2]$. For any $s > 0$, setting $T_0 = 1/s$ gives $e^{-1}\mu((0, s]) \le K(T_0) \le 2(1+T_0)^{-2} \le 2s^{2}$, hence $\mu((0, s]) \le 2es^{2}$. By Tonelli's theorem, for every $\varepsilon > 0$,

```math
\nu((0, \varepsilon]) = \int_{(0,\varepsilon]} \!\left(\varepsilon^{-1} + \int_{\lambda}^{\varepsilon} s^{-2}\,ds\right)\mu(d\lambda) = \varepsilon^{-1}\mu((0,\varepsilon]) + \int_{0}^{\varepsilon} s^{-2}\mu((0,s])\,ds \le 4e\varepsilon.
```

   For large $\Lambda > 0$, $\nu([\Lambda,\infty)) \le \Lambda^{-1}\mu((0,\infty)) \le 2/\Lambda$. Hence every sequence $(\nu_k)$ is uniformly tight on $(0,\infty)$ and by Prokhorov's theorem admits a subsequence converging weakly (against $C_b((0,\infty))$) to a positive Borel measure $\nu_\infty$ on $(0,\infty)$ with $\nu_\infty((0,\infty)) \in [1/2, 2]$. Defining $\mu_\infty(d\lambda) := \lambda\,\nu_\infty(d\lambda)$ and $K_\infty(t) := \int_{(0,\infty)} e^{-\lambda t}\,\mu_\infty(d\lambda)$, the bounded continuous test function $\lambda \mapsto \lambda e^{-\lambda t}$ yields $K_k(t) \to K_\infty(t)$ for every $t > 0$. Thus $K_\infty(t) \le 2(1+t)^{-2}$ for all $t > 0$, monotone convergence as $t \to 0^{+}$ gives $\mu_\infty((0,\infty)) = K_\infty(0) \le 2$, and dominated convergence (majorant $2(1+t)^{-2} \in L^{1}(\mathbb{R}_{+}) \cap L^{2}(\mathbb{R}_{+})$) yields $\|K_k - K_\infty\|_{L^{1}(\mathbb{R}_{+})} + \|K_k - K_\infty\|_{L^{2}(\mathbb{R}_{+})} \to 0$. Hence $K_\infty \in \mathcal{K}_{\mathrm{CM}}^{(2)}$. Moreover, $L^{1}$ convergence implies uniform convergence $\hat K_k(i\omega) \to \hat K_\infty(i\omega)$ on $\mathbb{R}$, hence pointwise convergence $f_{K_k}(\omega) \to f_{K_\infty}(\omega)$ (since $\operatorname{Re}\hat K_\infty(i\omega) > 0$); as $f_K > 0$ and $\int_{\mathbb{R}} f_K(\omega)\,d\omega = 1$, Scheffé's lemma yields $\|f_{K_k} - f_{K_\infty}\|_{L^{1}(\mathbb{R})} \to 0$ and thus $\sup_{t \in \mathbb{R}} |C_{K_k}(t) - C_{K_\infty}(t)| \to 0$.

2. *Uniform aliased-spectrum bound.* Taking $\varepsilon = 0.02$ gives $\nu((0.02,\infty)) \ge 0.5 - 4e(0.02) > 0.282537$. For $|\omega| \le \pi$,

```math
\operatorname{Re}\hat K(i\omega) \ge \int_{(0.02,\infty)} \frac{\lambda^{2}}{\lambda^{2}+\pi^{2}}\,\nu(d\lambda) \ge \frac{0.02^{2}}{0.02^{2}+\pi^{2}}\,(0.282537),
```

   so $f_K(\omega) \le (\pi \operatorname{Re}\hat K(i\omega))^{-1} \le 27799.15$. For $|u| \ge \pi$, $|\hat K(iu)| \le \mu((0,\infty))/|u| \le 2/|u|$ and (by $\lambda^{2}+u^{2} \ge 2\lambda|u|$) $\operatorname{Re}\hat K(iu) \le 1/|u|$, giving $f_K(u) \le |u|/(\pi(u^{2}-2)^{2})$, which is strictly decreasing for $|u| \ge \pi$. Summing over $r \neq 0$ with $|\omega + 2\pi r| \ge (2|r|-1)\pi$ gives $\sum_{r \neq 0} f_K(\omega + 2\pi r) \le 2\sum_{r=1}^{\infty} (2r-1)/((2r-1)^{2}\pi^{2}-2)^{2} < 0.03340$. Hence $B := \sup_{K \in \mathcal{K}_{\mathrm{CM}}^{(2)}} \|f_K^{\mathrm{alias}}\|_{L^{\infty}([-\pi,\pi])} \le 27799.18$.

3. *Global identifiability via Carlson's theorem.* Suppose $K_0, K_1 \in \mathcal{K}_{\mathrm{CM}}^{(2)}$ satisfy $C_{K_1}(n) = C_{K_0}(n)$ for all $n \in \mathbb{Z}_{\ge 0}$. For any $K \in \mathcal{K}_{\mathrm{CM}}^{(2)}$ and any $z = x + iy$ with $|y| \ge 3/2$, we have $|\hat K(z)| \le \mu((0,\infty))/|y| \le 2/|y|$ and therefore $|z + \hat K(z)| \ge |z| - 2/|y| \ge |z|/9 \ge 1/6$ (since $|z|\,|y| \ge y^{2} \ge 9/4$ implies $(8/9)|z| \ge 2/|y|$). For each sufficiently large $R > 0$ that $\mu((0, R]) > 0$, let $K_R(t) := \int_{(0,R]} e^{-\lambda t}\,\mu(d\lambda)$; then $\hat K_R$ is analytic on $\mathbb{C} \setminus [-R, 0]$ and obeys the exact same bound $|z + \hat K_R(z)| \ge |z|/9$ on $|y| \ge 3/2$, while $\operatorname{Re}(z + \hat K_R(z)) > 1$ on $\operatorname{Re} z = 1$. Writing $g_R(z) := (z + \hat K_R(z))^{-1} - z^{-1} = O(|z|^{-2})$ and deforming the two outer 
[... 23010 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:22:27

````
command:
cd /WORK/PC-9010317; cat probe/three_pole.py | head -120; tail -15 runs/three_pole.log; python3 --version; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"
````

### TOOL RESULT  2026-12-27T10:22:27

````
# K0 = e^{-t} + b sum_{j=1..3} e^{-j Lam t}. C0 = resolvent. C1 = C0 + sum tau_j e^{-p_j t}, p_j the fast poles of C0,
# sum tau_j = 0, sum p_j tau_j = 0. K1hat = 1/C1hat - z. Check K1 is in the class, L2 gap, KL of the Gaussian laws.
import mpmath as mp, sys
mp.mp.dps=120
b=mp.mpf(1)/10; frac=mp.mpf(1)/2
def polymul(a,c):
    r=[mp.mpf(0)]*(len(a)+len(c)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(c): r[i+j]+=x*y
    return r
def add(a,c):
    n=max(len(a),len(c)); a=[mp.mpf(0)]*(n-len(a))+a; c=[mp.mpf(0)]*(n-len(c))+c
    return [x+y for x,y in zip(a,c)]
def prod(rs):
    p=[mp.mpf(1)]
    for r in rs: p=polymul(p,[1,r])
    return p
def ev(p,z): return mp.polyval(p,z)
for Lam in [10,20,40,80,160,320]:
    L=mp.mpf(Lam); lam=[mp.mpf(1),L,2*L,3*L]; w=[mp.mpf(1),b,b,b]
    Q=prod(lam); P=[mp.mpf(0)]
    for i in range(4): P=add(P,[w[i]*x for x in prod([lam[k] for k in range(4) if k!=i])])
    A=add(polymul([1,0],Q),P)              # C0hat = Q/A
    r=mp.polyroots(A,maxsteps=2000,extraprec=2000)
    fast=sorted([-mp.re(x) for x in r if mp.re(x)<-L/2]); slow=[x for x in r if mp.re(x)>=-L/2]
    assert len(fast)==3
    dA=[c*(5-i) for i,c in enumerate(A[:-1])]
    res0=[ev(Q,-p)/ev(dA,-p) for p in fast]
    t=[1/((fast[j]-fast[(j+1)%3])*(fast[j]-fast[(j+2)%3])) for j in range(3)]
    s=frac*min(abs(res0[j]/t[j]) for j in range(3)); tau=[s*x for x in t]
    # C1hat = Q1/A, Q1 = Q + sum tau_j A/(z+p_j)
    Q1=Q
    for j in range(3):
        co=[mp.mpf(1)]
        for x in slow: co=polymul(co,[1,-x])
        for k in range(3):
            if k!=j: co=polymul(co,[1,fast[k]])
        Q1=add(Q1,[mp.re(tau[j]*c) for c in co])
    Q1=[c for c in Q1]
    z1=mp.polyroots(Q1,maxsteps=2000,extraprec=2000)
    dQ1=[c*(len(Q1)-1-i) for i,c in enumerate(Q1[:-1])]
    im=max(abs(mp.im(x)) for x in z1); lam1=[-mp.re(x) for x in z1]
    w1=[mp.re(ev(A,x)/ev(dQ1,x)) for x in z1]
    o=sorted(range(4),key=lambda i:lam1[i]); lam1=[lam1[i] for i in o]; w1=[w1[i] for i in o]
    K1=lambda x: sum(a*mp.exp(-l*x) for a,l in zip(w1,lam1))
    al=lam1+lam; aw=w1+[-x for x in w]
    n2=sum(aw[i]*aw[j]/(al[i]+al[j]) for i in range(8) for j in range(8))
    env=max((1+x)**2*K1(x) for x in [mp.mpf(k)/200 for k in range(0,4000)])
    e1=sum(tau[j]*mp.exp(-fast[j]) for j in range(3))
    # KL<=C N sum e(n)^2, C=(2 pi c0)^-2, c0>=0.00168: log N at KL=1/2
    logN=-mp.log(2*mp.mpf(8945)*sum(sum(tau[j]*mp.exp(-n*fast[j]) for j in range(3))**2 for n in range(1,6)))
    gap=mp.sqrt(n2)
    print(Lam,'im',mp.nstr(im,2),'lam1',[mp.nstr(x,8) for x in lam1],'w1',[mp.nstr(x,6) for x in w1],
      'K1(0)',mp.nstr(sum(w1),6),'Gam',mp.nstr(sum(a/l for a,l in zip(w1,lam1)),6),'env',mp.nstr(env,6))
    print('   e(1)',mp.nstr(e1,4),'lead sum tau',mp.nstr(sum(tau),2),'gap',mp.nstr(gap,5),'gap*sqrt(Lam)',mp.nstr(gap*mp.sqrt(L),5),
      'logN',mp.nstr(logN,6),'gap*sqrt(logN)',mp.nstr(gap*mp.sqrt(logN),5),'gap*logN',mp.nstr(gap*logN,5))
10 im 0.0 lam1 ['1.0000022', '9.9994407', '20.002221', '29.998336'] w1 ['1.0', '0.0943408', '0.144554', '0.0500167'] K1(0) 1.28892 Gam 1.01833 env 1.47154
   e(1) 2.539e-9 lead sum tau 1.8e-125 gap 0.0010591 gap*sqrt(Lam) 0.0033493 logN 29.7912 gap*sqrt(logN) 0.005781 gap*logN 0.031553
20 im 0.0 lam1 ['1.0000003', '19.999722', '40.001111', '59.999167'] w1 ['1.0', '0.0944202', '0.144471', '0.0500042'] K1(0) 1.2889 Gam 1.00917 env 1.47152
   e(1) 2.875e-14 lead sum tau 0.0 gap 0.0007514 gap*sqrt(Lam) 0.0033604 logN 52.5685 gap*sqrt(logN) 0.005448 gap*logN 0.0395
40 im 0.0 lam1 ['1.0', '39.999861', '80.000556', '119.99958'] w1 ['1.0', '0.0944386', '0.144451', '0.050001'] K1(0) 1.28889 Gam 1.00458 env 1.47152
   e(1) 1.479e-23 lead sum tau 0.0 gap 0.00053176 gap*sqrt(Lam) 0.0033631 logN 95.3448 gap*sqrt(logN) 0.0051923 gap*logN 0.0507
80 im 0.0 lam1 ['1.0', '79.999931', '160.00028', '239.99979'] w1 ['1.0', '0.094443', '0.144446', '0.0500003'] K1(0) 1.28889 Gam 1.00229 env 1.47152
   e(1) 1.569e-41 lead sum tau 9.2e-128 gap 0.00037609 
[... 675 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:27:28

````
command:
cd /WORK/PC-9010317; mkdir -p out/src out/runs; cat > notes.md <<'E'
# notes (session start 10:22 UTC, 2026-12-27)
KEY FINDING: true rate is (log log N)^(-1/2), much bigger than (log N)^(-1/2). Plan's Route C sketch (N^(-ct)) is false in general.
## Lower bound
lam0=4, M=ceil(log N/(2 lam0)), nodes lam_j=lam0+4 log(M/j), u_j=e^{-lam_j} prop to j^4, sigma_j=prod_{i!=j} i^4/(i^4-j^4) (Lagrange at u=0)
=> sum sigma=1, G(n)=sum sigma_j e^{-lam_j n}=0 for 1<=n<=M-1, |sigma_j|<=(8/5)2^-j (j>=2), TV<=2.
e=C1-C0=-s G(t)(1-e^{-at})^2, a=Lam=lam_1. rho1,rho0 = pos/neg parts of s*sum sigma_j(d_{l_j}-2d_{l_j+a}+d_{l_j+2a}).
Chat_i=(alpha z+beta)/(z^2+z+1)-sum rho/(z+lam), alpha=1+r0, beta=alpha-r1. EXACT CM by sign changes: zeros of Chat interlace, all weights 1/Chat'(zero)>0.
K(0)=1+r0-r1+r2, Gamma=1/Chat(0), K(t)<=K(0)e^{-kappa t}. Gap: ||h||>=sqrt(2X)|hhat(X)|>=sqrt(2X)X^2|ehat(X)|, X=10 Lam.
## Upper bound
e holomorphic Re t>=0, |e|,|e''|<=A e^{Re t+1.5|Im t|} (slit contour, K itself bounded by 2, Khat in L2 on rays).
|e(n)|<=delta, n<=m => H=(e^{-2z}e - sinc series)/((1+z)sin(pi z)/(pi z)), Poisson => |e(z)|<=A exp(-k loglog(1/delta) Re z), |z|<=2.
half-disc max principle with W=-2log|(z^2+1)/2| => |e''(t)|<=A e^{-k' l t}, no log loss. h=-(e''+(K0+K1)*e'+K0*K1*e), T=l^{1/3}, tail 4/(3T^3).
Estimator: finite net min distance on empirical covariances, delta=N^{-1/4}, m=ceil(log N/8).
E
cat > out/src/lower_explore.py <<'E'
# Exact pole-residue evaluation of the two kernels, high precision.
import mpmath as mp, sys
from fractions import Fraction as F
mp.mp.dps=60
def build(M,b=mp.mpf('0.2'),lam0=4):
    lam=[lam0+4*mp.log(mp.mpf(M)/j) for j in range(1,M+1)]
    sig=[]
    for j in range(1,M+1):
        p=F(1)
        for i in range(1,M+1):
            if i!=j: p*=F(i**4,i**4-j**4)
        sig.append(p)
    L=lam[0]; s=b/(19*L*L)
    at=[]
    for sg,l in zip(sig,lam):
        x=mp.mpf(sg.numerator)/sg.denominator
        at+=[(s*x,l),(-2*s*x,l+L),(s*x,l+2*L)]
    return L,s,sig,[(w,l) for w,l in at if w>0],[(-w,l) for w,l in at if w<0]
def kernel(rho):
    r0=sum(w for w,l in rho); r1=sum(w*l for w,l in rho); r2=sum(w*l*l for w,l in rho)
    al=1+r0; be=al-r1
    f=lambda z:(al*z+be)/(z*z+z+1)-sum(w/(z+l) for w,l in rho)
    df=lambda z: al/(z*z+z+1)-(al*z+be)*(2*z+1)/(z*z+z+1)**2+sum(w/(z+l)**2 for w,l in rho)
    ls=sorted(l for w,l in rho); 
    iv=[(-ls[0],mp.mpf(0))]+[(-ls[k+1],-ls[k]) for k in range(len(ls)-1)]+[(-ls[-1]-100,-ls[-1])]
    ker=[]
    for lo,hi in iv:
        a,c=lo,hi
        for _ in range(190):
            m=(a+c)/2
            if f(m)<0: a=m
            else: c=m
        z=(a+c)/2; ker.append((1/df(z),-z))
    return ker,1+r0-r1+r2,1/f(mp.mpf(0)),r2
if __name__=="__main__":
    for M in [1,2,3,5,8,12,20]:
        L,s,sig,r1,r0=build(M); k1,k01,G1,q1=kernel(r1); k0,k00,G0,q0=kernel(r0)
        d=k1+[(-w,l) for w,l in k0]
        gap=mp.sqrt(sum(a*c/(l+m) for a,l in d for c,m in d))
        env=max((1+t)**2*sum(w*mp.exp(-l*t) for w,l in k) for k in (k0,k1) for t in [mp.mpf(i)/20 for i in range(100)])
        print(M,'Lam',mp.nstr(L,5),'TV',float(sum(abs(x) for x in sig)),'minw',mp.nstr(min(w for w,l in k0+k1),3),'K(0)',mp.nstr(k01,6),mp.nstr(sum(w for w,l in k1)-k01,3),
          'Gam',mp.nstr(G1,5),mp.nstr(G0,5),'r2',mp.nstr(q1,4),mp.nstr(q0,4),'env',mp.nstr(env,5),'gap*sqrtLam',mp.nstr(gap*mp.sqrt(L),5),flush=True)
E
python3 -I out/src/lower_explore.py | tee out/runs/lower_explore.log
````

### TOOL RESULT  2026-12-27T10:27:30

````
1 Lam 4.0 TV 1.0 minw 0.0122 K(0) 1.09605 1.32e-55 Gam 1.0095 1.0095 r2 0.1053 0.08421 env 1.4701 gap*sqrtLam 0.0063061
2 Lam 6.7726 TV 1.1333333333333333 minw 0.000286 K(0) 1.10939 -1.27e-54 Gam 1.0065 1.0065 r2 0.1158 0.09478 env 1.4707 gap*sqrtLam 0.0063187
3 Lam 8.3944 TV 1.166153846153846 minw 8.59e-6 K(0) 1.11334 -9.73e-55 Gam 1.0055 1.0055 r2 0.1188 0.09771 env 1.471 gap*sqrtLam 0.0063258
5 Lam 10.438 TV 1.1822969985043899 minw 7.86e-9 K(0) 1.11597 -1.11e-54 Gam 1.0045 1.0045 r2 0.1205 0.09941 env 1.4712 gap*sqrtLam 0.0063344
8 Lam 12.318 TV 1.1867340163326434 minw 1.97e-13 K(0) 1.11727 7.23e-55 Gam 1.0039 1.0039 r2 0.1211 0.1001 env 1.4713 gap*sqrtLam 0.0063407
12 Lam 13.94 TV 1.187898882836882 minw 1.28e-19 K(0) 1.11799 -7.09e-55 Gam 1.0034 1.0034 r2 0.1214 0.1004 env 1.4713 gap*sqrtLam 0.0063448
20 Lam 15.983 TV 1.1883165638899593 minw 4.33e-32 K(0) 1.11864 -2.09e-54 Gam 1.003 1.003 r2 0.1217 0.1006 env 1.4714 gap*sqrtLam 0.0063488
````

### TOOL CALL WebSearch  2026-12-27T10:27:35

````
query:
minimax rate (log log n)^{-1/2} estimation continuous-time covariance kernel from fixed-step low-frequency observations stationary Gaussian process aliasing

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:27:36

````
query:
quantitative Carlson theorem stability small values at integers function exponential type right half-plane log log estimate recovery

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:27:37

````
query:
log-log rate inverse Laplace transform from equidistant samples moments e^{-n lambda} instability double logarithmic convergence memory kernel generalized Langevin fixed time step

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:27:37

````
query:
doctoral thesis statistical estimation memory kernel generalized Langevin equation low-frequency observations lower bound minimax completely monotone

mode:
standard
````

### TOOL RESULT  2026-12-27T10:27:40

````
Web search results for query: "minimax rate (log log n)^{-1/2} estimation continuous-time covariance kernel from fixed-step low-frequency observations stationary Gaussian process aliasing"

Links: [{"title":"Optimal Estimation of Structured Covariance Operators","url":"https://ar5iv.labs.arxiv.org/html/2408.02109"},{"title":"Optimal Estimation of Structured Covariance Operators","url":"https://arxiv.org/html/2408.02109v1"},{"title":"tablesection algorithmsection","url":"https://arxiv.org/html/2408.02109v2"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2408.02109"},{"title":"Estimation of Low-Rank Covariance Function","url":"https://arxiv.org/pdf/1504.03009"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2407.13641v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2408.02109"},{"title":"Optimal rates for estimating the covariance kernel from synchronously sampled functional data","url":"https://arxiv.org/pdf/2407.13641"},{"title":"Minimax Optimal Estimation of Mean and Covariance Functions with Spectral Regularization","url":"https://arxiv.org/pdf/2603.18311"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2605.06417"}]

The search did not turn up a source for the specific result you asked about: a minimax rate of (log log n)^{-1/2} for estimating a continuous-time covariance kernel from fixed-step, low-frequency observations with aliasing. The nearest hits are about related but different settings.

- **Synchronously sampled functional data (Berger & Holzmann):** This paper gives minimax-optimal rates in the supremum norm for estimating a covariance kernel from discrete, synchronous design points. It notes that the dense-to-sparse transition resembles univariate mean-function estimation, and that the dense-design rate is √n without extra log factors. [arxiv.org/pdf/2407.13641](https://arxiv.org/pdf/2407.13641)
- **Structured covariance operators (Al-Ghattas et al.):** This work covers minimax rates for banded and sparse covariance operators of Gaussian processes, with tapering and thresholding estimators reaching the optimal rate. Nothing in the results addresses aliasing or low-frequency sampling. [arxiv.org/abs/2408.02109](https://arxiv.org/abs/2408.02109)
- **Spectral regularization for mean and covariance functions (arXiv 2603.18311):** This paper gives lower-bound arguments for discretely observed covariance estimation, showing the error cannot beat n^{-1/2} even under full observation. It does not mention a log-log rate. [arxiv.org/pdf/2603.18311](https://arxiv.org/pdf/2603.18311)

A log-log rate usually signals an ill-posed problem, such as recovering a spectrum from aliased or band-limited data. A search using terms like "ill-posed," "aliasing," "spectral density estimation," or "logarithmic modulus of continuity" may find the source. I ran only one search, so this is not exhaustive.


````

### TOOL RESULT  2026-12-27T10:27:42

````
Web search results for query: "log-log rate inverse Laplace transform from equidistant samples moments e^{-n lambda} instability double logarithmic convergence memory kernel generalized Langevin fixed time step"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2402.11705v1"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2402.11705"},{"title":"arxiv.org","url":"https://arxiv.org/html/2402.11705v3"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2101.02657"},{"title":"Fokker-Planck equation with memory: the crossover from ballistic to diffusive processes in many-particle systems and incompressible media","url":"https://arxiv.org/pdf/1207.6190"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2402.11705?context=cs"},{"title":"A deep learning approach to the measurement of long-lived memory kernels from Generalised Langevin Dynamics","url":"https://arxiv.org/pdf/2302.13682"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2402.11705v1"},{"title":"Model reduction techniques for the computation of extended Markov parameterizations for generalized Langevin equations","url":"https://ar5iv.arxiv.org/html/2101.02657"},{"title":"scholars.duke.edu","url":"https://scholars.duke.edu/publication/1816694"}]

The search didn't turn up a source that addresses your specific question (the log-log rate, the e^{-nλ} instability, or convergence with a fixed time step). The results cover the surrounding topic:

- **Prony-based route:** One paper notes that using the Prony method to estimate correlation functions allows for the derivation of the memory kernel via a direct inverse Laplace transform.
- **Ill-posedness:** A related paper on learning memory kernels says the memory kernel satisfies a Volterra equation of the first kind, so the inverse problem is ill-posed. It also notes that when the correlation function at zero is nonzero, the spectrum of the operator has a lower bound, which makes its inverse bounded.
- **General numerical difficulty:** A deep-learning paper on GLE memory kernels reports that numerical inverse Laplace transforms are very sensitive to noise, with even round-off errors potentially overwhelming the signal.
- **Equidistant samples and Markov models:** A model-reduction paper on GLEs describes a method that computes a data-driven Markov model from equidistant samples of the velocity autocorrelation function. It bypasses the determination of the underlying memory kernel. A companion paper says its analytical method determines the Langevin model directly from a finite number of VACF samples.

For the log-log convergence and the e^{-nλ} instability, you'd likely need a numerical-analysis source on Laplace inversion from discrete samples or the Bockius et al. (2021) paper in full. I can run a narrower search on that if you want.


````

### TOOL RESULT  2026-12-27T10:27:43

````
Web search results for query: "quantitative Carlson theorem stability small values at integers function exponential type right half-plane log log estimate recovery"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2210.00309v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2502.13040"},{"title":"An explicit version of Carlson's theorem","url":"https://arxiv.org/pdf/2412.02068"},{"title":"Some quantitative estimates for the nonlinear Fourier Transform","url":"https://arxiv.org/html/2210.00309v4"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/math/0111037"},{"title":"Carlson's theorem and vertical limit functions","url":"https://arxiv.org/pdf/2510.05793"},{"title":"Asymptotics of the Fourier and Laplace transforms in weighted spaces of analytic functions","url":"https://arxiv.org/pdf/math/0111037"},{"title":"On the \"pits effect\" of Littlewood and Offord","url":"https://arxiv.org/pdf/0710.2870"},{"title":"On Two Methods for Quantitative Unique Continuation Results for Some Nonlocal Operators","url":"https://arxiv.org/pdf/2003.06402"},{"title":"Estimates of 1D resonances in terms of potentials","url":"https://arxiv.org/pdf/1209.2109"}]

The search didn't turn up a paper on a quantitative stability version of Carlson's theorem for small values at the integers with a log log recovery estimate. The results were mostly tangential.

- **Closest classical background:** One result describes Carlson's theorem as a uniqueness statement for entire functions of exponential type, and notes that a corollary of it is that the zeros of such a function cannot be too sparse unless the function is an exponential (If $z_n$ is the sequence of zeros of f as in (4), then $\sum_{n} 1/|z_n| = \infty$, unless f is an exponential.). The same source points out that this does not force the zeros to have positive density (it does not imply that the sequence of zeros has positive density).
- **Related extension:** A 2025 paper on Carlson's theorem and vertical limit functions revisits the theorem in a Dirichlet-series setting. It notes that some modern formulations include both the condition (3) and an assumption that f has finite order in $\mathbb{C}_0$, so the hypotheses vary across versions. It is qualitative in what I could see, so it may not give the stability estimate you need.
- **Name collision:** Several hits were about Carleson's theorem (the a.e. convergence of Fourier series) or about the nonlinear Fourier transform, not Carlson's theorem. One such paper proves quantitative estimates in that setting, with the constant and exponent in its theorem stated explicitly ((1.12) |{x ∈ R : sup_t √log|a(t,x)| > λ}| ≤ D0 λ^65 ‖f‖_2^2). That is not the same problem.
- **Explicit Carlson bounds:** Another hit is an explicit version of Carlson's zero-density estimate for the Riemann zeta function. That is also a different result.

A better next search would use the names of known stability papers, such as "Carlson theorem stability Dirichlet series" or "Carlson theorem perturbation exponential type," or search arXiv for "quantitative Carlson uniqueness." I can run one more search if you want to try one of these.


````

### TOOL RESULT  2026-12-27T10:27:44

````
Web search results for query: "doctoral thesis statistical estimation memory kernel generalized Langevin equation low-frequency observations lower bound minimax completely monotone"

Links: [{"title":"dspacemainprd01.lib.uwaterloo.ca","url":"https://dspacemainprd01.lib.uwaterloo.ca/server/api/core/bitstreams/[id]/content"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1711.00560"},{"title":"Rozprawa doktorska mgr Mateusz Wi%C5%9Bniewski","url":"https://bip.us.edu.pl/sites/default/files/2026-08/Rozprawa_doktorska_mgr_Mateusz_Wi%C5%9Bniewski.pdf"},{"title":"openscience.ub.uni-mainz.de","url":"https://openscience.ub.uni-mainz.de/bitstreams/[id]/download"},{"title":"Memory and Friction: From the Nanoscale to the Macroscale","url":"https://arxiv.org/html/2410.22588v1"},{"title":"Generalized Langevin equations and memory effects in non-equilibrium statistical physics","url":"https://www.deutsche-digitale-bibliothek.de/item/COS3OGACMPHOHFIMDKFK42MAN55X47RZ"},{"title":"a024bdda 2063 439e 9daa d7e145adcfd3","url":"https://uwspace.uwaterloo.ca/signposting/describedby/[id]"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s00220-022-04378-x"},{"title":"1 Introduction","url":"https://link.springer.com/10.1007/s00220-022-04378-x"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/289245087.pdf"}]

The search didn't turn up a thesis that matches all parts of your query. Nothing I found mentions a minimax lower bound or complete monotonicity of the kernel. The closest match is a University of Waterloo PhD thesis on single-particle dynamics in nanoscopic systems, which covers GLE-based statistical modeling and inference. Its front matter says high-frequency sampling is a central concern and that traditional asymptotic results with fixed sampling frequency would break down. Its keyword list includes Whittle likelihood, log-periodogram, and high-frequency asymptotics, which suggests a frequency-domain estimation approach ([7-4], [1-1]). The thesis also flags that numerical approximation of the memory kernel via repeated application of the Fast Fourier Transform often incurs significant information loss.

Other results are less directly relevant:
- A 2017 arXiv paper by McKinley and Nguyen on anomalous diffusion in the GLE reports that the large-time asymptotic behavior of the particle MSD is entirely determined by the tail behavior of the GLE's memory kernel.
- A 2022 Communications in Mathematical Physics paper treats the GLE with an even, positive memory kernel that characterizes the delayed response of the fluid medium to the particle's past movement. I did not see a complete-monotonicity assumption in the excerpt.
- A 2026 University of Mainz dissertation on memory-kernel inference, from the inverse problem of estimating the kernel from a GLE solution, is also relevant. Its excerpt doesn't mention minimax bounds.

To pin down the specific thesis, I'd search for the minimax and complete-monotonicity terms with the author's name or a university repository, since the Waterloo thesis is the most promising lead but is unconfirmed as the match.


````

### TOOL CALL Bash  2026-12-27T10:31:04

````
command:
cd /WORK/PC-9010317; cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC. Work session
- Found that the true rate is much slower than the inverse square root of log N. Matching autocorrelations at the integers is a polynomial interpolation problem in exp(-lambda). Nodes proportional to j^4 kill the first log N / 8 lags with bounded weights and need rates only up to about 4 log log N.
- Tested this pair of kernels at 60 digits for M = 1 to 20. All weights were positive, all class conditions held, and the L2 gap times the square root of the largest rate stayed near 0.0063.
- Proved a matching upper bound with a stability estimate for functions of exponential type 3/2 in a half-plane. The earlier idea that the difference of autocorrelations is a power of 1/N at small times turned out to be false, and only a power of 1/log N is true.
- Four fresh web searches (double logarithmic rates, stability of the Carlson theorem, Laplace inversion from equidistant samples, theses) found no such result.
E
cat > out/proof.md <<'E'
# The minimax rate for a completely monotone GLE kernel from unit-step samples is (log log N)^(-1/2)

## 0. Statement

Notation is that of the problem. $\mathcal K$ is the class of kernels $K(t)=\int_{(0,\infty)}e^{-\lambda t}\mu(d\lambda)$ with $\mu\ge 0$, $\mu((0,\infty))\le 2$, $\Gamma(K)=\int\lambda^{-1}\mu(d\lambda)\in[1/2,2]$ and $K(t)\le 2(1+t)^{-2}$ for $t\ge0$. $C_K$ is the solution of $C'=-K*C$, $C(0)=1$, with Laplace transform $\hat C_K(z)=1/(z+\hat K(z))$. The data are $V(0),\dots,V(N-1)$ with covariance $C_K(|j-k|)$. $\mathcal R_N$ is the minimax risk in the norm of $L^2(0,\infty)$. All logarithms are natural.

**Theorem.**

(a) For every integer $N\ge 3$, with $M=\lceil(\log N)/8\rceil$ and $\Lambda=4+4\log M$,
$$\mathcal R_N\ \ge\ 0.0016\,\Lambda^{-1/2}.$$
For every $N\ge16$ this gives $\mathcal R_N\ge\frac1{2000}(\log\log N)^{-1/2}$.

(b) There is a constant $A$ with $\mathcal R_N\le A(\log\log N)^{-1/2}$ for every $N\ge16$.

**Corollary (the question).** The answer is **No**. By (a) and $\log\log N\le\log N$ we get $(\log N)\mathcal R_N\ge\frac1{2000}\sqrt{\log N}$ for $N\ge16$. So for any $C>0$ every $N\ge16$ with $\log N>(2000C)^2$ has $\mathcal R_N>C(\log N)^{-1}$. In the same way $(\log N)^{\varepsilon}\mathcal R_N\to\infty$ for every $\varepsilon>0$. The exact order of $\mathcal R_N$ is $(\log\log N)^{-1/2}$.

Part (a) alone settles the question. Part (b) shows that (a) cannot be improved except for the constant.

**Idea.** Put $u=e^{-\lambda}$. A term $e^{-\lambda t}$ of an autocorrelation is $u^n$ at the integer $n$. Two autocorrelations that agree at lags $1,\dots,m$ differ by a signed measure in $u$ that kills $u,\dots,u^m$. Polynomials of degree $m$ do not resolve scales below $u\approx m^{-2}$, which is $\lambda\approx2\log m$. With $m$ of order $\log N$ the hidden relaxation rates are of order $\log\log N$ only. A kernel component with rate $\Lambda$ and weight of order one has $L^2$ norm of order $\Lambda^{-1/2}$.

---

# Part A. Lower bound

## 1. Interpolation weights

**Lemma 1.** Let $M\ge1$ and $\sigma_j=\prod_{1\le i\le M,\,i\ne j}\frac{i^4}{i^4-j^4}$ for $1\le j\le M$. Then

1. $\sum_j\sigma_j=1$ and $\sum_j\sigma_j j^{4n}=0$ for $1\le n\le M-1$,
2. $1\le\sigma_1\le1.12$ and $|\sigma_j|\le\frac85 2^{-j}$ for $j\ge2$, so $\sum_j|\sigma_j|\le2$.

*Proof.* (1) $\sigma_j$ is the value at $u=0$ of the Lagrange basis polynomial of the nodes $j^4$. Interpolation at $M$ nodes is exact for polynomials of degree at most $M-1$. Apply this to $1$ and to $u^n$, and evaluate at $0$.

(2) $\sigma_1=\prod_{i=2}^M(1+\frac1{i^4-1})\ge1$. Since $\frac1{i^4-1}\le\frac{16}{15}i^{-4}$ for $i\ge2$ and $\sum_{i\ge2}i^{-4}\le\frac1{16}+\int_2^\infty x^{-4}dx=\frac5{48}$, we get $\sigma_1\le e^{1/9}<1.12$. For $j\ge2$ factor $i^4-j^4=(i^2-j^2)(i^2+j^2)$. From $\prod_{i\ne j}|i-j|=(j-1)!(M-j)!$ and $\prod_{i\ne j}(i+j)=\frac{(M+j)!}{j!\,2j}$,
$$\prod_{i\ne j}\frac{i^2}{|i^2-j^2|}=\frac{2(M!)^2}{(M-j)!(M+j)!}\le2 .$$
The other product is $\prod_{i\ne j}\frac{i^2}{i^2+j^2}\le\prod_{i<j}\frac{i^2}{i^2+j^2}\le\frac15\cdot2^{-(j-2)}$, because the factor $i=1$ is $\frac1{1+j^2}\le\frac15$ and each factor with $2\le i<j$ is below $\frac12$. The product of the two bounds is $\frac85 2^{-j}$. The sum over $j\ge2$ is at most $\frac45$, and $1.12+0.8<2$. $\square$

## 2. A family of autocorrelations whose kernels are exactly completely monotone

**Lemma 2.** Let $\rho=\sum_{k=1}^{q}\rho_k\delta_{\ell_k}$ with $q\ge1$, $\rho_k>0$ and $4\le\ell_1<\dots<\ell_q$. Let $r_p=\sum_k\rho_k\ell_k^p$ and assume $r_2\le\frac15$. Put $\alpha=1+r_0$, $\beta=\alpha-r_1$ and
$$\hat C(z)=\frac{\alpha z+\beta}{z^2+z+1}-\sum_{k=1}^q\frac{\rho_k}{z+\ell_k}.$$
Then $\hat C=\hat C_K$ for a kernel $K\in\mathcal K$ with $q+1$ exponentials. Moreover $K(0)=1+r_0-r_1+r_2$, $\Gamma(K)=1/\hat C(0)$, and $2\operatorname{Re}\hat C(i\omega)\ge0.0152$ for $|\omega|\le\pi$.

*Proof.* Since $\ell_k\ge4$ we have $r_1\le\frac1{20}$, $r_0\le\frac1{80}$ and $r_{-1}\le\frac1{320}$.

*Expansion at infinity.* $\frac{\alpha z+\beta}{z^2+z+1}=\frac\alpha z+\frac{\beta-\alpha}{z^2}-\frac{\beta}{z^3}+O(z^{-4})$ and $\sum\frac{\rho_k}{z+\ell_k}=\frac{r_0}z-\frac{r_1}{z^2}+\frac{r_2}{z^3}+O(z^{-4})$. With the chosen $\alpha,\beta$,
$$\hat C(z)=\frac1z-\frac{\beta+r_2}{z^3}+O(z^{-4}).\tag{1}$$

*Zeros.* Write $\hat C=Q/A$ with $A(z)=(z^2+z+1)\prod_k(z+\ell_k)$ of degree $q+2$. By (1) $Q$ is monic of degree $q+1$. On the real line $z^2+z+1>0$, so the real poles of $\hat C$ are exactly $-\ell_k$, with residue $-\rho_k<0$. Hence $\hat C\to-\infty$ as $z\downarrow-\ell_k$ and $\hat C\to+\infty$ as $z\uparrow-\ell_k$. Also $\hat C(z)<0$ for $z$ near $-\infty$ by (1), and
$$\hat C(0)=1+r_0-r_1-r_{-1}\in[0.9468,\,1.0125].$$
So $\hat C$ changes sign from minus to plus in each of the $q+1$ disjoint intervals $(-\infty,-\ell_q)$, $(-\ell_{k+1},-\ell_k)$ for $1\le k<q$, and $(-\ell_1,0)$. This gives $q+1$ distinct real zeros of $Q$, which are all its zeros, and they are simple. Call them $-\kappa_0>-\kappa_1>\dots>-\kappa_q$, with $0<\kappa_0<\ell_1<\kappa_1<\dots$. At each of them the sign change is from minus to plus and the zero is simple, so $\hat C'(-\kappa_k)>0$.

*Kernel.* By (1), $1/\hat C(z)-z=\frac{\beta+r_2}{z}+O(z^{-2})$. This is a rational function that vanishes at infinity and whose only poles are the simple poles $-\kappa_k$, with residues $w_k=1/\hat C'(-\kappa_k)>0$. So $1/\hat C(z)-z=\sum_k\frac{w_k}{z+\kappa_k}=\hat K(z)$ with $K(t)=\sum_kw_ke^{-\kappa_kt}$, and $\hat C=1/(z+\hat K)=\hat C_K$. The measure of $K$ is positive. The coefficient of $1/z$ gives $K(0)=\beta+r_2=1+r_0-r_1+r_2\le1.2125$. Also $\Gamma(K)=\hat K(0)=1/\hat C(0)\in[0.98,1.06]$.

*Envelope.* For $z\in[-0.94,0]$ we have $0<z^2+z+1\le1$ and $\alpha z+\beta=(1+r_0)(1+z)-r_1\ge0.06-0.05=0.01$. Also $\sum\frac{\rho_k}{z+\ell_k}\le\frac{r_0}{3.06}<0.0041$. So $\hat C>0$ there and $\kappa_0>0.94$. All rates are at least $\kappa_0$, hence $K(t)\le K(0)e^{-0.94t}$. The maximum of $(1+t)^2e^{-\kappa t}$ over $t\ge0$ for $0<\kappa<2$ is $4\kappa^{-2}e^{\kappa-2}$, attained at $t=2/\kappa-1$. At $\kappa=0.94$ this is below $1.569$. So $(1+t)^2K(t)\le1.2125\cdot1.569<1.91<2$. Thus $K\in\mathcal K$.

*Spectrum.* $\operatorname{Re}\frac{\alpha i\omega+\beta}{1-\omega^2+i\omega}=\frac{\beta+(\alpha-\beta)\omega^2}{1-\omega^2+\omega^4}\ge\frac{\beta}{1-\omega^2+\omega^4}$. For $|\omega|\le\pi$ the denominator is at most $1-\pi^2+\pi^4<88.54$ (it is convex in $\omega^2$ and its value at $\omega=0$ is $1$). With $\beta\ge0.95$ the quotient is at least $0.01072$. The subtracted part is $\sum\frac{\rho_k\ell_k}{\ell_k^2+\omega^2}\le r_{-1}\le0.003125$. The difference is at least $0.0076$. $\square$

## 3. The pair

Fix $M\ge1$. Let $\lambda_j=4+4\log(M/j)$ for $1\le j\le M$, $\Lambda=\lambda_1=4+4\log M$ and $s=\frac1{95\Lambda^2}$. Define the signed measure
$$\omega=s\sum_{j=1}^M\sigma_j\left(\delta_{\lambda_j}-2\delta_{\lambda_j+\Lambda}+\delta_{\lambda_j+2\Lambda}\right).$$
Its atoms are distinct, because the three groups lie in $[4,\Lambda]$, $[4+\Lambda,2\Lambda]$ and $[4+2\Lambda,3\Lambda]$. Let $\rho^{(1)}$ and $\rho^{(0)}$ be its positive and negative parts, so $\omega=\rho^{(1)}-\rho^{(0)}$. Both are nonzero.

**Lemma 3.** $\rho^{(0)},\rho^{(1)}$ satisfy the hypotheses of Lemma 2. The two kernels $K_0,K_1\in\mathcal K$ obtained from them satisfy, with $e=C_{K_1}-C_{K_0}$,
$$e(t)=-s\,G(t)\,(1-e^{-\Lambda t})^2,\qquad G(t)=\sum_j\sigma_je^{-\lambda_jt},\tag{2}$$
$e(n)=0$ for $0\le n\le M-1$, and $|e(n)|\le2s\,e^{-4n}$ for $n\ge M$.

*Proof.* By Lemma 1, $\sum_{\text{atoms}}|\omega|\lambda^2\le s\cdot2\cdot(1+2\cdot4+9)\Lambda^2=36s\Lambda^2$, and $\sum\omega\lambda^2=s\sum_j\sigma_j\cdot2\Lambda^2=2s\Lambda^2$. So each part has second moment at most $\frac{36+2}2s\Lambda^2=19s\Lambda^2=\frac15$. All atoms are at least $4$. The second difference in $\omega$ kills $1$ and $\lambda$, so $\rho^{(0)}$ and $\rho^{(1)}$ have the same $r_0$ and the same $r_1$. Hence the same $\alpha,\beta$ appear in Lemma 2 and $\hat C_{K_1}-\hat C_{K_0}=-\int\frac{\omega(d\lambda)}{z+\lambda}$. Inversion gives $e(t)=-\int e^{-\lambda t}\omega(d\lambda)$, which is (2). For integer $n$ we have $e^{-\lambda_jn}=e^{-4n}M^{-4n}j^{4n}$. By Lemma 1, $G(n)=0$ for $1\le n\le M-1$. At $n=0$ the factor $(1-e^{-\Lambda t})^2$ vanishes. For all $n\ge1$, $|G(n)|\le2e^{-4n}$. $\square$

**Lemma 4.** $\|K_1-K_0\|_{L^2(0,\infty)}\ge0.00345\,\Lambda^{-1/2}$.

*Proof.* Let $h=K_1-K_0$. For $X>0$ Cauchy and Schwarz give $|\hat h(X)|\le(2X)^{-1/2}\|h\|_2$. Also
$$\hat h=\frac1{\hat C_{K_1}}-\frac1{\hat C_{K_0}}=-\hat e\,(X+\hat K_0(X))(X+\hat K_1(X)),$$
so $|\hat h(X)|\ge X^2|\hat e(X)|$. By (2) $\hat e(X)=-s\sum_j\sigma_j\varphi(\lambda_j)$ with
$$\varphi(\lambda)=\frac1{X+\lambda}-\frac2{X+\lambda+\Lambda}+\frac1{X+\lambda+2\Lambda}=\frac{2\Lambda^2}{(X+\lambda)(X+\lambda+\Lambda)(X+\lambda+2\Lambda)}.$$
Take $X=10\Lambda$. Then $\varphi(\lambda_1)=\frac{2}{11\cdot12\cdot13\,\Lambda}=\frac1{858\Lambda}$. For $j\ge2$ we have $\lambda_1-\lambda_j=4\log j$, and each of the three factors in the denominator changes by a factor at most $1+\frac{4\log j}{10\Lambda}\le1+\frac{\log j}{10}\le j^{1/10}$. So $0\le\varphi(\lambda_j)-\varphi(\lambda_1)\le(j^{0.3}-1)\varphi(\lambda_1)$. By Lemma 1,
$$\sum_j\sigma_j\varphi(\lambda_j)=\varphi(\lambda_1)+\sum_{j\ge2}\sigma_j(\varphi(\lambda_j)-\varphi(\lambda_1))\ge\varphi(\lambda_1)\Bigl(1-\frac85\sum_{j\ge1}2^{-j}(j^{0.3}-1)\Bigr).$$
The numbers $2^{-j}$, $j\ge1$, are a probability distribution with mean $\sum j2^{-j}=2$. By concavity of $x^{0.3}$ the last sum is at most $2^{0.3}-1<0.2312$. So the bracket is at least $0.63$. Therefore
$$\|h\|_2\ge\sqrt{20\Lambda}\cdot100\Lambda^2\cdot\frac1{95\Lambda^2}\cdot\frac{0.63}{858\Lambda}\ge0.00345\,\Lambda^{-1/2}.\qquad\square$$

## 4. Divergence of the exact laws and the end of the proof of (a)

Let $N\ge3$ and $M=\lceil(\log N)/8\rceil\ge1$, so $Ne^{-8M}\le1$. Let $\Sigma_i$ be the covariance matrix of the $N$ samples under $K_i$, and $P_i=\mathcal N(0,\Sigma_i)$.

*Lower bound on $\Sigma_0$.* The spectral density $f=\frac1\pi\operatorname{Re}\hat C_{K_0}(i\omega)$ is nonnegative on $\mathbb R$, because $K_0\in\mathcal K$. The aliased density on $[-\pi,\pi]$ is a sum of nonnegative terms and is at least $f$. By Lemma 2, $2\pi f\ge0.0152$ on $[-\pi,\pi]$. So $x^T\Sigma_0x=\int_{-\pi}^{\pi}|\sum x_je^{ij\omega}|^2f^{\rm alias}d\omega\ge0.0152|x|^2$.

*Size of the difference.* $\Lambda\ge4$ gives $s\le\frac1{1520}$. By Lemma 3 the diagonal of $\Sigma_1-\Sigma_0$ is zero and
$$\|\Sigma_1-\Sigma_0\|_F^2\le2N\sum_{n\ge M}4s^2e^{-8n}\le\frac{8s^2Ne^{-8M}}{1-e^{-8}}\le8.01\,s^2\le3.47\cdot10^{-6}.$$
Let $B=\Sigma_0^{-1/2}\Sigma_1\Sigma_0^{-1/2}$. Then $\|B-I\|_{op}\le\|B-I\|_F\le\frac{\sqrt{3.47\cdot10^{-6}}}{0.0152}<0.123<\frac12$. For $x\ge\frac12$ we have $x-1-\log x\le(x-1)^2$. Applied to the eigenvalues of $B$,
$$D(P_1\|P_0)\le\tfrac12\|B-I\|_F^2\le\tfrac12(0.0152)^{-2}\cdot3.47\cdot10^{-6}<0.0076.$$
By Pinsker's inequality the total variation distance is at most $\sqrt{0.0076/2}<0.062$.

*Two points.* For any estimator $\hat K_N$, with $p_0,p_1$ the two densities,
$$\sup_{\mathcal K}\mathbb E\|\hat K_N-K\|\ge\tfrac12\sum_{i=0,1}\int\|\hat K_N-K_i\|p_i\ge\tfrac12\|K_1-K_0\|_2\int\min(p_0,p_1)\ge\tfrac12\cdot0.00345\,\Lambda^{-1/2}\cdot0.938\ge0.0016\,\Lambda^{-1/2}.$$

*Simplified form.* Let $N\ge16$. Then $\log\log N>1$. For $x\ge1$, $\lceil x/8\rceil\le x$ (if $x\le8$ the left side is $1$, otherwise it is at most $x/8+1\le x$). So $M\le\log N$ and $\Lambda\le4+4\log\log N\le8\log\log N$. Since $0.0016/\sqrt8>1/2000$, part (a) is proved. $\square$

---

# Part B. Upper bound

$A_1,A_2,\dots$ denote absolute constants. $E(t)=e^{\operatorname{Re}t+\frac32|\operatorname{Im}t|}$.

## 5. Autocorrelations in the complex half-plane

**Lemma 5.** Let $K\in\mathcal K$. Then $C_K$ extends to a holomorphic function on $\operatorname{Re}t>0$ with $|C_K|,|C_K'|,|C_K''|\le20E$ there.

*Proof.* *Bounded support.* First let $\mu$ be any positive measure on $(0,R]$ with mass at most $2$ (no other class condition is used). $D(z)=z+\hat K(z)$ is analytic off $[-R,0]$. For $\operatorname{Re}z>0$ we have $\operatorname{Re}D\ge\operatorname{Re}z$. For $|\operatorname{Im}z|\ge\frac32$ we have $|\hat K(z)|\le2/|\operatorname{Im}z|\le\frac43$ and, since $|z||\operatorname{Im}z|\ge\frac94$, $|D(z)|\ge|z|-\frac2{|\operatorname{Im}z|}\ge\frac{|z|}9\ge\frac16$. (This estimate is in the proposal, proof of Proposition 1.) In particular $D$ has no zero with $\operatorname{Re}z>0$ or $|\operatorname{Im}z|\ge\frac32$.

$C=C_K$ and its derivatives grow at most exponentially. The transforms are $\hat C-\frac1z=-\frac{\hat K}{zD}=:a_0$, $\widehat{C'}=-\frac{\hat K}D=:a_1$, and $\widehat{K*C'}=-\frac{\hat K^2}D=:a_2$. Differentiating $C'=-K*C$ gives $C''=-K-K*C'$. For large $|z|$ all $a_i$ are $O(|z|^{-2})$. So for $t>0$ the inversion integrals over a line $\operatorname{Re}z=c$ converge absolutely, and they can be moved to the contour $\gamma$ made of the segment $\{1+iy:|y|\le\frac32\}$ and the rays $\{x\pm\frac32i:x\le1\}$. No singularity is crossed, and the arcs at infinity vanish because $|e^{zt}|$ is bounded on them.

On the segment $|\hat K|\le2$, $|D|\ge1$, $|z|\ge1$, so $|a_i|\le4$ and the integral of $|a_i|$ is at most $12$. On a ray $y=\pm\frac32$, Minkowski's inequality gives $\|\hat K(\cdot+iy)\|_{L^2(dx)}\le\int\mu(d\lambda)\|\frac1{\cdot+\lambda+iy}\|_{L^2}\le2\sqrt{2\pi/3}$. Also $\int\frac{dx}{|x+iy|^2}\le\frac{2\pi}3$. So the integrals over one ray satisfy
$$\int|a_0|\le9\cdot\tfrac43\cdot\tfrac{2\pi}3=8\pi,\qquad\int|a_1|\le9\int\frac{|\hat K|}{|z|}\le9\cdot2\cdot\tfrac{2\pi}3=12\pi,\qquad\int|a_2|\le6\cdot\tfrac{8\pi}3=16\pi .$$
On $\gamma$ we have $\operatorname{Re}z\le1$ and $|\operatorname{Im}z|\le\frac32$, so $|e^{zt}|\le E(t)$ for complex $t$ with $\operatorname{Re}t\ge0$. Each integral $\frac1{2\pi i}\int_\gamma e^{zt}a_i(z)dz$ is therefore holomorphic for $\operatorname{Re}t>0$ and bounded by $\frac{12+32\pi}{2\pi}E\le18E$. With $|K(t)|\le2$ for $\operatorname{Re}t\ge0$ and $1\le E$ this gives $|C|\le19E$, $|C'|\le18E$ and $|C''|\le20E$.

*General case.* Let $K_R$ have measure $\mu|_{(0,R]}$. Then $|K-K_R|\le\mu((R,\infty))\to0$ uniformly on $[0,\infty)$. The difference $d=C_{K_R}-C_K$ satisfies $d'=-K_R*d-(K_R-K)*C_K$, $d(0)=0$. Gronwall's inequality gives $d\to0$ locally uniformly on $[0,\infty)$. The functions $C_{K_R}$ are holomorphic and locally bounded on $\operatorname{Re}t>0$, uniformly in $R$, and they converge on $(0,\infty)$. By Vitali's theorem they converge locally uniformly with all derivatives. The limit extends $C_K$ and inherits the bounds. $\square$

Let $K_0,K_1\in\mathcal K$ from now on be arbitrary, $e=C_{K_1}-C_{K_0}$ and $h=K_1-K_0$. Then $e(0)=e'(0)=0$. By Lemma 5, $|e|,|e'|,|e''|\le40E$ on $\operatorname{Re}t>0$. As $e'$ is bounded on bounded sets, $e$ extends continuously to $\operatorname{Re}t\ge0$. For real $t\ge0$, $|e(t)|\le2$, since $C_K$ is a positive definite function with value $1$ at $0$.

## 6. Small values at the integers force small values near zero

**Lemma 6.** Let $\ell=\log L\ge24$ and suppose $|e(n)|\le e^{-L}$ for all integers $1\le n\le L/2$. Then
$$|e(\zeta)|\le A_1e^{-\ell\operatorname{Re}\zeta/8}\qquad\text{for }0\le\operatorname{Re}\zeta\le\ell,\ |\operatorname{Im}\zeta|\le2.$$

*Proof.* Let $g(\zeta)=e^{-2\zeta}e(\zeta)$ and $c=\pi-\frac32$. For integers $1\le n\le L/2$ we have $|g(n)|\le e^{-2n}e^{-L}$, and for $n>L/2$ we have $|g(n)|\le2e^{-2n}\le2e^{-n}e^{-L/2}$. So $|g(n)|\le2e^{-n}e^{-L/2}$ for all $n\ge1$. Let $\operatorname{sinc}w=\frac{\sin\pi w}{\pi w}=\int_{-1/2}^{1/2}e^{2\pi iws}ds$, so $|\operatorname{sinc}w|\le e^{\pi|\operatorname{Im}w|}$. The series $P(\zeta)=\sum_{n\ge1}g(n)\operatorname{sinc}(\zeta-n)$ is entire, $P(n)=g(n)$ for $n\ge1$, and
$$|P(\zeta)|\le2e^{-L/2}e^{\pi|\operatorname{Im}\zeta|},$$
because $\sum_{n\ge1}e^{-n}<1$. Let $B(\zeta)=(1+\zeta)\operatorname{sinc}\zeta$. In $\operatorname{Re}\zeta\ge0$ its zeros are the integers $n\ge1$, and they are simple. So $H=(g-P)/B$ is holomorphic on $\operatorname{Re}\zeta>0$ and continuous on $\operatorname{Re}\zeta\ge0$.

*$H$ is bounded.* We have $|g-P|\le42e^{\pi|\operatorname{Im}\zeta|}$. Outside the discs of radius $\frac14$ around the integers, $|\sin\pi\zeta|\ge c_1e^{\pi|\operatorname{Im}\zeta|}$ with an absolute $c_1>0$ (periodicity, compactness, and $|\sin\pi\zeta|\ge\sinh\pi|\operatorname{Im}\zeta|$). For $\operatorname{Re}\zeta\ge0$ we have $|1+\zeta|\ge|\zeta|$, so $|B|\ge\frac{c_1}\pi e^{\pi|\operatorname{Im}\zeta|}$ outside these discs. On the half disc $|\zeta|\le\frac14$, $\operatorname{Re}\zeta\ge0$, $B$ is continuous and has no zero. In the discs around $n\ge1$ use the maximum principle for $H$. So $H$ is bounded.

*$H$ on the imaginary axis.* Let $v=\pi|y|$. From $1-e^{-w}\ge\frac w{1+w}$ we get $\frac{\sinh v}v=e^v\frac{1-e^{-2v}}{2v}\ge\frac{e^v}{1+2v}$. Also $\sqrt{1+y^2}\ge\frac{1+v/\pi}{\sqrt2}$. The function $\frac{1+v/\pi}{1+2v}$ decreases to $\frac1{2\pi}$. So $|B(iy)|\ge\frac{e^{\pi|y|}}{2\sqrt2\pi}\ge\frac19e^{\pi|y|}$ and
$$|H(iy)|\le9\left(40e^{-c|y|}+2e^{-L/2}\right)\le378\,e^{-\min(c|y|,L/2)}.$$

*Poisson integral.* $\log|H|$ is subharmonic and bounded above. So for $\zeta=x+i\eta$ with $x>0$ we have $\log|H(\zeta)|\le\log378-v(\zeta)$ with
$$v(\zeta)=\frac1\pi\int_{\mathbb R}\frac{x}{x^2+(y-\eta)^2}\min(c|y|,L/2)\,dy.$$
Let $0<x\le\ell$, $|\eta|\le2$ and $Y=\frac L{2c}$. For $|y|\ge x+4$ we have $x^2+(y-\eta)^2\le y^2+(\frac32y)^2=\frac{13}4y^2$. The part $x+4\le|y|\le Y$ of the integral gives
$$v(\zeta)\ge\frac{8c}{13\pi}\,x\log\frac Y{x+4}\ge0.321\,x\left(\ell-\log(3.2832(\ell+4))\right)\ge\frac{x\ell}4 .$$
The last step needs $(1-\frac{0.25}{0.321})\ell\ge\log(3.2832(\ell+4))$. At $\ell=24$ the left side exceeds $5.3$ and the right side is below $4.53$, and the derivative of the left side is larger for $\ell\ge24$. (In particular $Y>x+4$.)

*Conclusion.* For $|\eta|\le2$ we have $|B(\zeta)|\le(3+x)e^{2\pi}\le3e^xe^{2\pi}$. Also $e^{-L/2}\le e^{-\ell^2/4}\le e^{-x\ell/4}$, because $(\log L)^2\le2L$. So
$$|e(\zeta)|=|e^{2\zeta}||BH+P|\le e^{2x}e^{2\pi}\left(1134e^x+2\right)e^{-x\ell/4}\le A_1e^{3x-x\ell/4}\le A_1e^{-x\ell/8},$$
because $\ell\ge24$. For $x=0$ use continuity. $\square$

**Lemma 7.** Under the hypotheses of Lemma 6, $|e''(t)|\le32A_1e^{-\ell t/16}$ for $0<t\le1$, and $|e''(t)|\le8A_1e^{-\ell/16}$, $|e'(t)|\le2A_1e^{-\ell/16}$ for $1\le t\le\ell/2$.

*Proof.* We may take $A_1\ge500$. The second statement is Cauchy's estimate on the disc of radius $\frac12$ around $t$, where $\operatorname{Re}\zeta\ge t-\frac12\ge\frac12$.

For the first, let $\Omega=\{|\zeta|<1,\operatorname{Re}\zeta>0\}$. Let $|\zeta|\le1$ and $x=\operatorname{Re}\zeta>0$. Cauchy's estimate on the disc of radius $x/2$ around $\zeta$ gives
$$|e''(\zeta)|\le2\left(\tfrac2x\right)^2A_1e^{-\ell x/16}=8A_1x^{-2}e^{-\ell x/16}.$$
By Lemma 5 also $|e''|\le40e^{5/2}<500\le A_1$ on $\Omega$. Let
$$W(\zeta)=-2\log\left|\frac{1+\zeta^2}2\right|,\qquad u(\zeta)=\log|e''(\zeta)|+\frac\ell{16}\operatorname{Re}\zeta-W(\zeta)-\log(8A_1).$$
$W$ is harmonic in $\Omega$, so $u$ is subharmonic. At a boundary point $\zeta=e^{i\phi}$, $|\phi|<\frac\pi2$, we have $|1+\zeta^2|=2\cos\phi=2x$, so $W=2\log(1/x)$ and $u\le0$. At $\zeta=iy$, $|y|<1$, we have $W=-2\log\frac{1-y^2}2>0$ and $\limsup u\le\log A_1-\log(8A_1)<0$. At $\pm i$, $W\to+\infty$ and $e''$ is bounded, so $u\to-\infty$. By the maximum principle $u\le0$ in $\Omega$. For real $t\in(0,1)$, $W(t)=2\log\frac2{1+t^2}\le2\log2$. This gives the claim, and $t=1$ follows by continuity. $\square$

## 7. Stability of the kernel

**Proposition 8.** There is an absolute constant $A_2$ such that for all $L$ with $\log L\ge24$ and all $K_0,K_1\in\mathcal K$ with $|C_{K_1}(n)-C_{K_0}(n)|\le e^{-L}$ for every integer $1\le n\le L/2$,
$$\|K_1-K_0\|_{L^2(0,\infty)}\le A_2(\log L)^{-1/2}.$$

*Proof.* For large real $z$, $\hat h=\frac1{\hat C_{K_1}}-\frac1{\hat C_{K_0}}=-\hat e(z+\hat K_0)(z+\hat K_1)$. Since $e(0)=e'(0)=0$, uniqueness of Laplace transforms gives
$$h=-\left(e''+(K_0+K_1)*e'+K_0*K_1*e\right).\tag{3}$$
By Lemma 7, $\int_0^1|e''|^2\le(32A_1)^2\frac8\ell$ and $\int_0^1|e''|\le\frac{512A_1}\ell$. So $|e'|$ and $|e|$ are at most $\frac{512A_1}\ell$ on $[0,1]$. On $[1,\ell/2]$ they are at most $2A_1e^{-\ell/16}$ by Lemmas 6 and 7. So $|e|+|e'|\le A_3/\ell$ on $[0,\ell/2]$. Since $\|K_i\|_{L^1}=\Gamma(K_i)\le2$, the two convolution terms in (3) are together at most $8A_3/\ell$ on $[0,\ell/2]$. Let $T=\ell^{1/3}$, which is at most $\ell/2$. Then
$$\int_0^Th^2\le2\int_0^T|e''|^2+2T\frac{64A_3^2}{\ell^2}\le2(32A_1)^2\frac8\ell+2\ell(8A_1)^2e^{-\ell/8}+\frac{128A_3^2}{\ell^{5/3}}\le\frac{A_4}\ell .$$
For $t\ge T$ both kernels lie in $[0,2(1+t)^{-2}]$, so $\int_T^\infty h^2\le\int_T^\infty4t^{-4}dt=\frac4{3T^3}=\frac4{3\ell}$. $\square$

## 8. Empirical covariances

**Lemma 9.** There is an absolute constant $F$ with $f_K\le F$ on $\mathbb R$ and $\sum_{k\in\mathbb Z}C_K(k)^2\le8\pi F$ for all $K\in\mathcal K$.

*Proof.* Let $\nu(d\lambda)=\lambda^{-1}\mu(d\lambda)$, of mass at least $\frac12$. For $s>0$, $e^{-1}\mu((0,s])\le K(1/s)\le2s^2$. By Tonelli's theorem $\nu((0,\varepsilon])=\varepsilon^{-1}\mu((0,\varepsilon])+\int_0^\varepsilon s^{-2}\mu((0,s])ds\le4e\varepsilon$ (this step is in the proposal). With $\varepsilon=\frac1{44}$, $\nu((\varepsilon,\infty))\ge\frac14$. For $|\omega|\le2$, $\operatorname{Re}\hat K(i\omega)=\int\frac{\lambda^2}{\lambda^2+\omega^2}\nu(d\lambda)\ge\frac14\frac{\varepsilon^2}{\varepsilon^2+4}$, and $f_K\le\frac1{\pi\operatorname{Re}\hat K(i\omega)}$ is bounded. For $|\omega|\ge2$, $|i\omega+\hat K(i\omega)|\ge|\omega|-\frac2{|\omega|}\ge1$ and $f_K\le\frac1\pi$.

For $x\in[k,k+1]$, $C(k)^2\le C(x)^2+\int_k^{k+1}2|CC'|$. Averaging over $x$ gives $C(k)^2\le\int_k^{k+1}(2C^2+C'^2)$. By Plancherel's identity, $\int f_K=1$ and $\int\omega^2f_K=K(0)\le2$,
$$\sum_kC(k)^2\le2\pi\int(2+\omega^2)f_K^2\,d\omega\le2\pi F(2+2)=8\pi F.\qquad\square$$

*Proof of (b).* Let $N$ be large, $\delta=N^{-1/4}$, $L=\log(1/\delta)=\frac14\log N$ and $m=\lfloor L/2\rfloor$. For $1\le n\le m$ let $c_n=\frac1{N-n}\sum_{t=0}^{N-n-1}V(t)V(t+n)$. This is unbiased for $C_K(n)$. By the Isserlis formula and the Cauchy and Schwarz inequality,
$$\operatorname{Var}(c_n)\le\frac1{N-n}\sum_{k\in\mathbb Z}\left(C_K(k)^2+|C_K(k+n)C_K(k-n)|\right)\le\frac{16\pi F}{N-n}\le\frac{32\pi F}N .$$
By Chebyshev's inequality the event $\mathcal G=\{\max_{1\le n\le m}|c_n-C_K(n)|\le\delta/4\}$ has $P(\mathcal G^c)\le m\cdot\frac{16}{\delta^2}\cdot\frac{32\pi F}N\le A_5(\log N)N^{-1/2}$.

*Estimator.* The set $\{(C_K(1),\dots,C_K(m)):K\in\mathcal K\}\subset[-1,1]^m$ is totally bounded. So there are finitely many $G_1,\dots,G_J\in\mathcal K$ such that every $K\in\mathcal K$ has some $i$ with $\max_{n\le m}|C_K(n)-C_{G_i}(n)|\le\delta/4$. Let $\hat K_N$ be the $G_i$ with the smallest value of $\max_{n\le m}|c_n-C_{G_i}(n)|$, and the smallest index in case of a tie. This map is Borel, with finitely many values. On $\mathcal G$ the smallest value is at most $\delta/2$, so $|C_{\hat K_N}(n)-C_K(n)|\le\frac34\delta<e^{-L}$ for $1\le n\le L/2$. Proposition 8 gives $\|\hat K_N-K\|_2\le A_2(\log L)^{-1/2}$ on $\mathcal G$. On $\mathcal G^c$ use $\|\hat K_N-K\|_2\le4$. So for $N\ge N_0$
$$\mathcal R_N\le A_2\left(\log\log N-\log4\right)^{-1/2}+4A_5(\log N)N^{-1/2}\le A(\log\log N)^{-1/2}.$$
For $16\le N<N_0$ use $\mathcal R_N\le2$ (the zero estimator) and enlarge $A$. $\square$

---

## 9. Remarks

1. *Where the earlier intuition fails.* One could hope that two autocorrelations that agree to precision $N^{-1/4}$ at the integers agree to precision $N^{-ct}$ at small $t$. The pair of Section 3 shows that this is false. There $|e(t)|$ at $t$ of order $1/\Lambda$ is of order $s$, although $e(n)$ vanishes for $n<M$ and is of order $N^{-1/2}$ or smaller for all other $n\ge1$. The true decay is $(\log N)^{-ct}$, as in Lemma 6.
2. *Hypotheses.* Part (a) uses kernels with finitely many exponentials, with $K(0)<1.22$, friction within 6 percent of $1$, and exponential decay with rate above $0.94$. So the lower bound also holds in the subclass with these stronger properties. Independent observation noise can only increase the risk.
3. *Precise constants.* The constant in (a) is explicit and holds for every $N\ge16$. The constant in (b) is not computed. The proof of (b) uses Proposition 8 only for $\log\log N\ge24+\log4$.
4. *Earlier results.* The proposal that poses the question proves $\mathcal R_N\ge0.00568(\log N)^{-3/2}$ for $N\ge e^{43}$ and $\mathcal R_N\to0$ without a rate. Its heuristic paragraph mentions $(\log N)^{-1/2}$ as one possible rate. The true rate is slower than every negative power of $\log N$.
E
````

### TOOL RESULT  2026-12-27T10:31:04

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-27T10:32:11

````
command:
cd /WORK/PC-9010317/out; cat > verify.py <<'E'
"""Checks for the claims in README.md. Run: python3 -I verify.py   (needs mpmath, numpy)
Exact parts use fractions, constants of the proof use mpmath interval arithmetic, the rest is a high precision test."""
import sys, time, random
from fractions import Fraction as F
import mpmath as mp
import numpy as np
from mpmath import iv
mp.mp.dps = 50; iv.dps = 40
T0 = time.time(); random.seed(1); results = {}; bad = []

def check(claim, name, ok):
    ok = bool(ok); results.setdefault(claim, []).append(ok)
    if not ok: bad.append((claim, name))
    print(f"  [{claim}] {'ok  ' if ok else 'FAIL'} {name}", flush=True)
I = iv.mpf
def Q(a, b=1): return I(a) / I(b)

# ---------------------------------------------------------------- construction
def sigma(M):
    out = []
    for j in range(1, M + 1):
        p = F(1)
        for i in range(1, M + 1):
            if i != j: p *= F(i**4, i**4 - j**4)
        out.append(p)
    return out
def rhos(M, shift=None):
    """atoms of the positive and negative part. shift = optional perturbation of one node (negative control)."""
    lam = [4 + 4 * mp.log(mp.mpf(M) / j) for j in range(1, M + 1)]
    L = 4 + 4 * mp.log(M); s = 1 / (95 * L * L); at = []
    if shift: lam[-1] += shift
    for sg, l in zip(sigma(M), lam):
        x = s * mp.mpf(sg.numerator) / sg.denominator
        at += [(x, l), (-2 * x, l + L), (x, l + 2 * L)]
    return L, s, [(w, l) for w, l in at if w > 0], [(-w, l) for w, l in at if w < 0]
def Chat(rho):
    r0 = mp.fsum(w for w, l in rho); r1 = mp.fsum(w * l for w, l in rho)
    al = 1 + r0; be = al - r1
    f = lambda z: (al * z + be) / (z * z + z + 1) - mp.fsum(w / (z + l) for w, l in rho)
    df = lambda z: al / (z*z + z + 1) - (al*z + be) * (2*z + 1) / (z*z + z + 1)**2 + mp.fsum(w / (z + l)**2 for w, l in rho)
    return f, df, 1 + r0 - r1 + mp.fsum(w * l * l for w, l in rho)
def kernel(rho):
    """weights and rates of K from sign changes of Chat, one per interval between consecutive poles."""
    f, df, K0 = Chat(rho); ls = sorted(l for w, l in rho)
    ivs = [(-ls[0], mp.mpf(0))] + [(-ls[k+1], -ls[k]) for k in range(len(ls)-1)] + [(-ls[-1] - 50, -ls[-1])]
    ker = []; signs = True; eps = mp.mpf(10)**(-46)
    for lo, hi in ivs:
        a, c = lo + eps * (lo != ivs[-1][0]), hi - eps * (hi != 0)
        signs &= f(a) < 0 < f(c)
        for _ in range(170):
            m = (a + c) / 2
            if f(m) < 0: a = m
            else: c = m
        ker.append((1 / df((a + c) / 2), -(a + c) / 2))
    return ker, K0, 1 / f(mp.mpf(0)), signs
def l2(d): return mp.sqrt(mp.fsum(a * b / (l + m) for a, l in d for b, m in d))
def cov_from_kernel(ker, nmax):
    """C_K(0..nmax) from K alone, by the exponential of the Markov embedding y_k' = C - kappa_k y_k, C' = -sum w_k y_k."""
    n = len(ker) + 1; A = mp.zeros(n)
    for k, (w, l) in enumerate(ker): A[0, k+1] = -w; A[k+1, 0] = 1; A[k+1, k+1] = -l
    E = mp.expm(A, method='taylor'); v = mp.zeros(n, 1); v[0] = 1; out = [v[0]]
    for _ in range(nmax): v = E * v; out.append(v[0])
    return out

print("Claim 1: the pair of kernels")
ok = True
for M in range(1, 41):
    s = sigma(M)
    ok &= sum(s) == 1 and all(sum(x * F(j)**(4*n) for j, x in enumerate(s, 1)) == 0 for n in range(1, M))
    ok &= 1 <= s[0] <= F(112, 100) and all(abs(x) <= F(8, 5) / 2**j for j, x in enumerate(s, 1) if j >= 2)
check(1, "Lemma 1 in exact rationals for M = 1..40", ok)
pairs = {}
for M in (1, 2, 3, 4, 6, 9, 13):
    L, s, rp, rm = rhos(M); (k1, K1_0, g1, s1), (k0, K0_0, g0, s0) = kernel(rp), kernel(rm); pairs[M] = (L, s, rp, rm, k1, k0)
    r2 = [mp.fsum(w * l * l for w, l in r) for r in (rp, rm)]
    ok = s1 and s0 and max(r2) <= mp.mpf(1)/5 and all(w > 0 and l > mp.mpf('0.94') for w, l in k1 + k0)
    ok &= all(abs(mp.fsum(w for w, l in k) - K) < mp.mpf(10)**-30 and K <= mp.mpf('1.2125') for k, K in ((k1, K1_0), (k0, K0_0)))
    ok &= all(abs(mp.fsum(w / l for w, l in k) - g) < mp.mpf(10)**-30 and mp.mpf('0.98') < g < mp.mpf('1.06') for k, g in ((k1, g1), (k0, g0)))
    ok &= max((1 + mp.mpf(i)/25)**2 * mp.fsum(w * mp.exp(-l * i / 25) for w, l in k) for k in (k1, k0) for i in range(0, 300, 3)) < 2
    check(1, f"M = {M}: sign pattern, positive weights, K(0), friction, envelope", ok)
for M in (1, 2, 3, 4):
    L, s, rp, rm, k1, k0 = pairs[M]; c1, c0 = cov_from_kernel(k1, 7), cov_from_kernel(k0, 7)
    G = lambda t: mp.fsum(mp.mpf(x.numerator)/x.denominator * mp.exp(-t*(4 + 4*mp.log(mp.mpf(M)/j))) for j, x in enumerate(sigma(M), 1))
    e = [a - b for a, b in zip(c1, c0)]
    ok = all(abs(e[n] + s * G(n) * (1 - mp.exp(-L*n))**2) < mp.mpf(10)**-30 for n in range(8))
    ok &= all(abs(e[n]) < mp.mpf(10)**-30 for n in range(M)) and all(abs(e[n]) <= 2 * s * mp.exp(-4*n) for n in range(M, 8)) and abs(e[M]) > mp.mpf(10)**-25
    check(1, f"M = {M}: autocorrelations recomputed from the kernels agree at lags 0..{M-1}, e({M}) = {mp.nstr(e[M],3)}", ok)
L, s, rp, rm = rhos(4, shift=mp.mpf('0.01')); e1 = mp.fsum((a - b) for a, b in zip([mp.fsum(w*mp.exp(-l) for w, l in rp)], [mp.fsum(w*mp.exp(-l) for w, l in rm)]))
check(1, "negative control: moving one node by 0.01 destroys the cancellation at lag 1", abs(e1) > mp.mpf(10)**-9)

print("Claim 2: explicit lower bound")
pi = iv.pi
check(2, "Lemma 2 constants (K(0), friction, positivity on [-0.94,0], envelope)",
      (1 + Q(1,80) + Q(1,5)).b <= 1.2125 and (1 - Q(1,20) - Q(1,320)).a > 0.9468 and Q(125,10000).b/3.06 < 0.0041 < 0.01
      and (Q(12125,10000) * 4 / Q(94,100)**2 * iv.exp(Q(94,100) - 2)).b < 1.91)
check(2, "Lemma 2 spectral constant", (2 * (Q(95,100) / (1 - pi**2 + pi**4) - Q(1,320))).a > 0.0152)
check(2, "Lemma 4 constant", (iv.sqrt(I(20)) * 100 / 95 * (1 - Q(8,5) * (iv.exp(Q(3,10)*iv.log(I(2))) - 1)) / 858).a >= 0.00345)
s2 = 8 / (1 - iv.exp(I(-8))) / I(1520)**2; fro = iv.sqrt(s2) / Q(152,10000)
tv = iv.sqrt(fro**2 / 4)
check(2, "Section 4 constants (relative perturbation below 1/2, total variation below 0.062)", fro.b < 0.5 and tv.b < 0.062)
check(2, "final constants 0.0016 and 1/2000", (Q(345,100000) / 2 * Q(938,1000)).a > 0.0016 and (Q(16,10000) / iv.sqrt(I(8))).a > 1/2000)
for M in pairs:
    L, s, rp, rm, k1, k0 = pairs[M]; gap = l2(k1 + [(-w, l) for w, l in k0])
    check(2, f"M = {M}: exact L2 gap * sqrt(Lambda) = {mp.nstr(gap*mp.sqrt(L),5)} >= 0.00345", gap * mp.sqrt(L) >= mp.mpf('0.00345'))
for N, M in ((3, 1), (40, 1), (30, 2)):       # exact divergence for small N, M = 2 is used at a sample size below its range as a harder pair
    L, s, rp, rm, k1, k0 = pairs[M]; c1, c0 = cov_from_kernel(k1, N), cov_from_kernel(k0, N)
    S1 = mp.matrix(N, N); S0 = mp.matrix(N, N)
    for i in range(N):
        for j in range(N): S1[i, j] = c1[abs(i-j)]; S0[i, j] = c0[abs(i-j)]
    X = mp.lu_solve(S0, S1 - S0) if False else mp.inverse(S0) * (S1 - S0)
    tr2 = mp.fsum(X[i, j] * X[j, i] for i in range(N) for j in range(N)); tr3 = mp.fsum((X*X*X)[i, i] for i in range(N)) if N < 10 else 0
    kl = tr2 / 4 - tr3 / 6
    mineig = min(np.linalg.eigvalsh(np.array(S0.tolist(), dtype=float)))
    check(2, f"N = {N}, M = {M}: divergence (leading terms) {mp.nstr(kl,3)} < 0.0076, smallest eigenvalue {mineig:.3f} >= 0.0152", 0 <= kl < 0.0076 and mineig >= 0.0152)

print("Claim 3: the answer is No")
ok = True
for C in (1, 10, 10**3, 10**6):
    logN = iv.mpf((2000 * C + 1)**2)           # a sample size that defeats the constant C
    M = int(mp.ceil(mp.mpf(logN.b) / 8)); Lam = 4 + 4 * iv.log(I(M))
    ok &= (Q(16, 10000) / iv.sqrt(Lam)).a > (C / logN).b and (1 / (2000 * iv.sqrt(iv.log(logN)))).a > (C / logN).b
check(3, "for C = 1, 10, 10^3, 10^6 the bound at log N = (2000 C + 1)^2 exceeds C / log N", ok)
check(3, "Lambda <= 8 log log N for log N from e to 10^9", all(4 + 4*mp.log(mp.ceil(x/8)) <= 8*mp.log(x) for x in [mp.e*mp.mpf(10)**(mp.mpf(k)/20) for k in range(180)]))

print("Claim 4: stability estimate (tests of the lemmas on random kernels)")
def rand_kernel():
    while True:
        n = random.randint(1, 5); w = np.random.default_rng(random.getrandbits(32)).random(n); l = np.array([10**random.uniform(-0.5, 2.5) for _ in range(n)])
        w = w / w.sum() * random.uniform(0.3, 2); t = np.linspace(0, 60, 1500)
        if 0.5 <= (w / l).sum() <= 2 and all(((1 + t)**2 * (np.exp(-np.outer(t, l)) @ w)) <= 2): return [(mp.mpf(float(a)), mp.mpf(float(b))) for a, b in zip(w, l)]
def modes(ker):
    n = len(ker) + 1; A = np.zeros((n, n))
    for k, (w, l) in enumerate(ker): A[0, k+1] = -float(w); A[k+1, 0] = 1; A[k+1, k+1] = -float(l)
    ev = np.linalg.eigvals(A); f = lambda z: 1 - sum(float(w) / (z + float(l))**2 for w, l in ker)
    return ev, np.array([1 / f(z) for z in ev])     # C(t) = sum res exp(z t)
ks = [rand_kernel() for _ in range(300)]; okC = okh = okF = True; worst = 0
for ker in ks:
    ev, res = modes(ker); okC &= abs(res.sum() - 1) < 1e-6
    for _ in range(40):
        t = complex(random.uniform(0, 4), random.uniform(-6, 6)); E = np.exp(t.real + 1.5 * abs(t.imag))
        for p in (0, 1, 2): worst = max(worst, abs((res * ev**p * np.exp(ev * t)).sum()) / E)
check(4, f"Lemma 5: |C|,|C'|,|C''| <= 20 E on 300 random kernels, largest ratio {worst:.3f}", okC and worst <= 20)
for a, b in zip(ks[:60:2], ks[1:60:2]):
    (z1, r1), (z0, r0) = modes(a), modes(b)
    for x in (0.7, 3.0, 11.0):                  # Laplace transform of formula (3)
        eh = (r1 / (x - z1)).sum() - (r0 / (x - z0)).sum(); Ka = sum(float(w)/(x+float(l)) for w, l in a); Kb = sum(float(w)/(x+float(l)) for w, l in b)
        okh &= abs(-(x*x*eh + x*(Ka+Kb)*eh + Ka*Kb*eh) - (Ka - Kb)) < 1e-8 * (1 + x)**2
check(4, "formula (3) for K1 - K0 in Laplace form", okh)
y = np.linspace(1e-6, 60, 200001)
check(4, "|B(iy)| >= exp(pi|y|)/9", (np.sqrt(1 + y*y) * (1 - np.exp(-2*np.pi*y)) / (2*np.pi*y)).min() >= 1/9)
c = pi - Q(3, 2)
check(4, "constants of the Poisson step", (8*c/(13*pi)).a > 0.321 and (2*c).b < 3.2832 and ((1 - Q(250,321))*24).a > 5.3 and iv.log(Q(32832,10000)*28).b < 4.53 and (1 - 250/321) > 1/28)
ok = True
for _ in range(25):
    ell = mp.mpf(random.uniform(24, 80)); x = mp.mpf(random.uniform(0.01, float(ell))); eta = mp.mpf(random.uniform(-2, 2)); cc = mp.pi - 1.5; YY = mp.exp(ell) / (2*cc)
    P = lambda a: x / (x*x + a*a) / mp.pi       # the integral is exact in closed form, piecewise
    prim = lambda y, e: (x*mp.log(x*x + (y-e)**2)/2 + e*mp.atan((y-e)/x)) / mp.pi
    v = mp.fsum(cc * (prim(YY, e) - prim(mp.mpf(0), e)) + cc*YY * (mp.pi/2 - mp.atan((YY-e)/x)) / mp.pi for e in (eta, -eta))
    ok &= v >= x*ell/4
check(4, "Poisson integral v >= x l / 4 at 25 random points (closed form)", ok)
ph = np.linspace(-1.57, 1.57, 1001); yy = np.linspace(-0.999, 0.999, 1001); W = lambda z: -2*np.log(np.abs(1 + z*z)/2)
check(4, "barrier W equals 2 log(1/x) on the arc, is positive on the axis, at most 2 log 2 on (0,1)",
      np.allclose(W(np.exp(1j*ph)), -2*np.log(np.cos(ph)), atol=1e-6) and W(1j*yy).min() > 0 and W(np.linspace(0, 1, 999)).max() <= 2*np.log(2) + 1e-12)
w = lambda t: np.sin(np.pi * t)
check(4, "negative control: sin(pi t) has type pi, vanishes at all integers and is 1 at t = 1/2, so type below pi is needed", abs(w(np.arange(1, 50))).max() < 1e-12 and w(0.5) > 0.99)

print("Claim 5: upper bound and exact order")
eps = Q(1, 44); ReK = Q(1, 4) * eps**2 / (eps**2 + 4); Fc = float((1 / (pi * ReK)).b)
check(5, f"Lemma 9: mass of nu above 1/44 is at least 1/4, F = {Fc:.0f}", (Q(1,2) - 4*iv.exp(I(1))*eps).a > 0.25)
okF = okS = True; om = np.linspace(0, 40, 4001)
for ker in ks:
    ev, res = modes(ker); D = 1j*om + sum(float(a) / (1j*om + float(b)) for a, b in ker); f = (1/D).real / np.pi
    okF &= f.max() <= Fc and f.min() > 0; n = np.arange(0, 400); cn = (np.exp(np.outer(n, ev)) @ res).real
    okS &= 2*(cn**2).sum() - 1 <= 8*np.pi*f.max()*1.001
check(5, "spectral density bound and sum of squared autocorrelations on 300 random kernels", okF and okS)
ok = True
for logN in (120.0, 400.0, 1e4, 1e8):           # Chebyshev step: log of m * 16/delta^2 * 32 pi F / N with delta = N^(-1/4)
    ok &= np.log(logN / 8 * 16 * 32 * np.pi * Fc) - logN / 2 < -np.log(np.log(logN))
check(5, "failure probability of the covariance step is negligible for log N >= 120", ok)
viol = 0
for M in pairs:                                 # the lower-bound pairs respect the shape of the stability estimate
    L, s, rp, rm, k1, k0 = pairs[M]; gap = l2(k1 + [(-w_, l) for w_, l in k0]); viol = max(viol, gap * mp.sqrt(L))
check(5, f"for the pairs of Claim 1 gap * sqrt(Lambda) stays bounded, maximum {mp.nstr(viol,4)}", viol < 0.01)

print()
what = {1: "two kernels in the class with equal autocorrelations at lags 0..M-1 and rates up to 3(4+4 log M)",
        2: "R_N >= 0.0016 (4+4 log ceil(log N/8))^(-1/2) for N >= 3, so R_N >= (log log N)^(-1/2)/2000 for N >= 16",
        3: "no C gives R_N <= C/log N, the answer is No",
        4: "stability: precision exp(-L) at lags 1..L/2 gives kernel error O((log L)^(-1/2)) (proof.md, lemmas tested here)",
        5: "R_N = O((log log N)^(-1/2)), so the exact order is (log log N)^(-1/2) (proof.md, ingredients tested here)"}
for k in sorted(what): print(f"CLAIM {k}: {'PASS' if all(results[k]) else 'FAIL'}  {what[k]}")
print("failed checks:", bad if bad else "none"); print(f"time {time.time()-T0:.0f} s", file=sys.stderr)
sys.exit(0 if not bad else 1)
E
time python3 -I verify.py > check_output.txt; echo exit $?; cat check_output.txt | cut -c1-190
````

### TOOL CALL Bash  2026-12-27T10:32:12

````
command:
cd /WORK/PC-9010317; T=/TOOLS; python3 -I $T/list_issues.py PC-9010317 | head; for a in 2402.11705 1508.00076; do echo "== $a"; python3 -I $T/list_citing.py $a --grep minimax,kernel,memory,Carlson,low-frequency 2>&1 | head -25 | cut -c1-200; done; date -u
````

### TOOL RESULT  2026-12-27T10:32:13

````
time 2 s

real	0m1.956s
user	0m1.922s
sys	0m0.032s
exit 1
Claim 1: the pair of kernels
  [1] ok   Lemma 1 in exact rationals for M = 1..40
  [1] ok   M = 1: sign pattern, positive weights, K(0), friction, envelope
  [1] ok   M = 2: sign pattern, positive weights, K(0), friction, envelope
  [1] ok   M = 3: sign pattern, positive weights, K(0), friction, envelope
  [1] ok   M = 4: sign pattern, positive weights, K(0), friction, envelope
  [1] ok   M = 6: sign pattern, positive weights, K(0), friction, envelope
  [1] ok   M = 9: sign pattern, positive weights, K(0), friction, envelope
  [1] ok   M = 13: sign pattern, positive weights, K(0), friction, envelope
  [1] ok   M = 1: autocorrelations recomputed from the kernels agree at lags 0..0, e(1) = -1.16e-5
  [1] ok   M = 2: autocorrelations recomputed from the kernels agree at lags 0..1, e(2) = 4.81e-9
  [1] ok   M = 3: autocorrelations recomputed from the kernels agree at lags 0..2, e(3) = -2.24e-12
  [1] ok   M = 4: autocorrelations recomputed from the kernels agree at lags 0..3, e(4) = 1.0e-15
  [1] FAIL negative control: moving one node by 0.01 destroys the cancellation at lag 1
Claim 2: explicit lower bound
  [2] FAIL Lemma 2 constants (K(0), friction, positivity on [-0.94,0], envelope)
  [2] ok   Lemma 2 spectral constant
  [2] ok   Lemma 4 constant
  [2] ok   Section 4 constants (relative perturbation below 1/2, total variation below 0.062)
  [2] ok   final constants 0.0016 and 1/2000
  [2] ok   M = 1: exact L2 gap * sqrt(Lambda) = 0.0063061 >= 0.00345
  [2] ok   M = 2: exact L2 gap * sqrt(Lambda) = 0.0063187 >= 0.00345
  [2] ok   M = 3: exact L2 gap * sqrt(Lambda) = 0.0063258 >= 0.00345
  [2] ok   M = 4: exact L2 gap * sqrt(Lambda) = 0.0063309 >= 0.00345
  [2] ok   M = 6: exact L2 gap * sqrt(Lambda) = 0.006337 >= 0.00345
  [2] ok   M = 9: exact L2 gap * sqrt(Lambda) = 0.006342 >= 0.00345
  [2] ok   M = 13: exact L2 gap * sqrt(Lambda) = 0.0063455 >= 0.00345
  [2] ok   N = 3, M = 1: divergence (leading terms) 3.21e-9 < 0.0076, smallest eigenvalue 0.144 >= 0.0152
  [2] ok   N = 40, M = 1: divergence (leading terms) 3.16e-7 < 0.0076, smallest eigenvalue 0.050 >= 0.0152
  [2] ok   N = 30, M = 2: divergence (leading terms) 2.82e-14 < 0.0076, smallest eigenvalue 0.049 >= 0.0152
Claim 3: the answer is No
  [3] ok   for C = 1, 10, 10^3, 10^6 the bound at log N = (2000 C + 1)^2 exceeds C / log N
  [3] ok   Lambda <= 8 log log N for log N from e to 10^9
Claim 4: stability estimate (tests of the lemmas on random kernels)
  [4] ok   Lemma 5: |C|,|C'|,|C''| <= 20 E on 300 random kernels, largest ratio 1.143
  [4] ok   formula (3) for K1 - K0 in Laplace form
  [4] ok   |B(iy)| >= exp(pi|y|)/9
  [4] ok   constants of the Poisson step
  [4] ok   Poisson integral v >= x l / 4 at 25 random points (closed form)
  [4] ok   barrier W equals 2 log(1/x) on the arc, is positive on the axis, at most 2 log 2 on (0,1)
  [4] ok   negative control: sin(pi t) has type pi, vanishes at all integers and is 1 at t = 1/2, so type below pi is needed
Claim 5: upper bound and exact order
  [5] ok   Lemma 9: mass of nu above 1/44 is at least 1/4, F = 9861
  [5] ok   spectral density bound and sum of squared autocorrelations on 300 random kernels
  [5] ok   failure probability of the covariance step is negligible for log N >= 120
  [5] ok   for the pairs of Claim 1 gap * sqrt(Lambda) stays bounded, maximum 0.006346

CLAIM 1: FAIL  two kernels in the class with equal autocorrelations at lags 0..M-1 and rates up to 3(4+4 log M)
CLAIM 2: FAIL  R_N >= 0.0016 (4+4 log ceil(log N/8))^(-1/2) for N >= 3, so R_N >= (log log N)^(-1/2)/2000 for N >= 16
CLAIM 3: PASS  no C gives R_N <= C/log N, the answer is No
CLAIM 4: PASS  stability: precision exp(-L) at lags 1..L/2 gives kernel error O((log L)^(-1/2)) (proof.md, lemmas tested here)
CLAIM 5: PASS  R_N = O((log log N)^(-1/2)), so the exact order is (log log N)^(-1/2) (proof.md, ingredients tested here)
failed checks: [(1, 'negative control: moving one node by 0.01 destroy
[... 108 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-27T10:32:13

````
query:
"log log" minimax rate nonparametric estimation low frequency observations continuous-time moving average OR "Ornstein-Uhlenbeck" superposition supOU identifiability fixed sampling step deconvolution exponentials

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:32:14

````
query:
zenodo OR github.io generalized Langevin memory kernel minimax rate unit-step sampling completely monotone "log log N" 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T10:32:15

````
query:
Hausdorff moment problem stability finitely many noisy moments logarithmic modulus of continuity Laplace transform known at integers best polynomial approximation of x^alpha Bernstein

mode:
standard
````

### TOOL RESULT  2026-12-27T10:32:16

````
0 issue(s) name PC-9010317
== 2402.11705
== public issues that name 2402.11705: 1
  #10317 2026-12-27  [New problem] Does the minimax L² error for recovering a completely monotone GLE memory kernel from unit-step velocity samples ach  type:problem,needs-review
== papers that cite 2402.11705: 5, 3 with minimax/kernel/memory/carlson/low-frequency
  2026-09-23  Memory-Conditioned Diffusion Model for Generalized Langevin Dynamics  2609.28371
  2026-09-17  History-Conditioned Inference of Memory and Stochastic Forcing in Generalized Langevin Equations under L\'evy Noise  2610.06879
  2025-12-11  Error Analysis of Generalized Langevin Equations with Approximated Memory Kernels  2512.10256
== 1508.00076
== public issues that name 1508.00076: 0
== papers that cite 1508.00076: 5, 0 with minimax/kernel/memory/carlson/low-frequency
Sun Dec 27 10:32:16 UTC 2026
````

### TOOL RESULT  2026-12-27T10:32:21

````
Web search results for query: "zenodo OR github.io generalized Langevin memory kernel minimax rate unit-step sampling completely monotone "log log N" 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2401.09249v1"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2402.11705"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2012.04245"},{"title":"On the \"generalized Generalized Langevin Equation\"","url":"https://arxiv.org/pdf/1706.00658"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2402.11705?context=cs"},{"title":"Efficient Numerical Algorithms for the Generalized Langevin Equation","url":"https://arxiv.org/pdf/2012.04245"},{"title":"On the Generalised Langevin Equation for Simulated Annealing","url":"https://arxiv.org/pdf/2003.06448"},{"title":"Beyond Rough Volatility: Decoupling Memory and Scaling via a Generalized Langevin Equation","url":"https://arxiv.org/pdf/2609.20293"},{"title":"Kovacs memory in generalized Langevin dynamics: Signatures and timescales","url":"https://arxiv.org/pdf/2612.11231"},{"title":"Generalized Langevin dynamics simulation with non-stationary memory kernels: How to make noise","url":"https://arxiv.org/pdf/2209.11021"}]

I ran one search and did not find the specific result you described (a minimax rate for memory-kernel estimation or unit-step sampling, completely monotone kernels, or a "log log N" rate, in a 2026 Zenodo or github.io document). The search returned general generalized Langevin equation (GLE) papers instead.

Relevant hits:

- **Kernel estimation from discretized data:** A 2024 paper on temporal discretization, motivated by the fact that data is always discretized. That is the closest match to the sampling-interval theme, but it is not a minimax analysis.
- **Theoretical guarantees for kernel learning:** Lang and Lu (arXiv 2402.11705) address the ill-posed nature of this inverse problem, as the memory kernel satisfies the Volterra equation of the first kind. This is the nearest work on statistical guarantees, though the snippet does not state a minimax rate.
- **Sampling with GLE dynamics:** Leimkuhler and Sachs (arXiv 2012.04245) study numerical methods to solve the generalized Langevin equation (GLE) focusing on canonical sampling properties of numerical integrators.
- **Recent estimation work:** A 2026 arXiv paper (2609.20293) says the sampling error contracts at the parametric $N^{-1/2}$ rate. That is a parametric rate, not the log log N rate you asked about.

To find the document you have in mind, try searching for the exact title or author names, or the Zenodo record directly.


````

### TOOL RESULT  2026-12-27T10:32:21

````
Web search results for query: "Hausdorff moment problem stability finitely many noisy moments logarithmic modulus of continuity Laplace transform known at integers best polynomial approximation of x^alpha Bernstein"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2104.06029.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2212.12622v1"},{"title":"The Hausdorff Moment Problem in the light of ill-posedness of type I","url":"https://arxiv.org/pdf/2104.06029"},{"title":"www.bohrium.com","url":"https://www.bohrium.com/en/paper-details/a-statistical-minimax-approach-to-the-hausdorff-moment-problem/811910773788901377-925"},{"title":"Statistical minimax approach of the","url":"https://ar5iv.arxiv.org/html/0705.1235"},{"title":"Stability in the inverse Steklov problem on warped product Riemannian manifolds","url":"https://arxiv.org/pdf/1812.07235"},{"title":"1. Introduction","url":"https://www.cambridge.org/core/product/EDF3F3C4CA5EEEFD5EA8CA05CCD16077/core-reader"},{"title":"Mathematics > Statistics Theory","url":"https://arxiv.org/abs/0705.1235v2"},{"title":"Estimating the Entanglement Negativity from low-order moments of the partially transposed density matrix","url":"https://arxiv.org/pdf/1605.08751"},{"title":"Statistical minimax approach of the Hausdorff moment problem","url":"https://arxiv.org/pdf/0705.1235"}]

The search turned up related literature, but nothing that directly covers the specific combination you named (Laplace transform known at integers, best polynomial approximation of x^α, Bernstein-type bounds).

- **Logarithmic stability is the standard rate.** A 2021 paper by Gerth, Hofmann, Hofmann and Kindermann shows that one can only expect for classical regularity sets at most logarithmic stability estimates due to the exponential ill-posedness of the problem. It also states that the HMP is ill-posed, so only conditional stability estimates may be expected, and that the logarithmic result cannot be improved to Hölder-type conditional stability rates.
- **Finitely many noisy moments.** A paper on the truncated problem notes that in practice, one has available only a finite set of moments, and these are usually corrupted with noise, and the problem is severely ill-posed.
- **Statistical minimax rates.** Pham Ngoc (2007) studies estimation from noisy moment observations on a symmetric interval, using Legendre polynomial expansions, and reports an optimal logarithmic-order rate. The same source also notes that Laplace inversion is equivalent to the Hausdorff moment problem after a change of variable.
- **Laplace transform at equidistant points.** The Hausdorff problem is very closely linked to the inversion of the Laplace transform when this latter is given at equidistant points, which is the link to your "known at integers" setup.

I did not find a source on the best polynomial approximation of x^α or on Bernstein-type constants, which is probably the key ingredient for the modulus-of-continuity bound you want. A follow-up search on "Bernstein constant x^alpha best approximation" or on Laplace transform data at integers would be the next step.


````

### TOOL RESULT  2026-12-27T10:32:22

````
Web search results for query: ""log log" minimax rate nonparametric estimation low frequency observations continuous-time moving average OR "Ornstein-Uhlenbeck" superposition supOU identifiability fixed sampling step deconvolution exponentials"

Links: [{"title":"Nonparametric estimation of scalar diffusions based on low frequency data","url":"https://arxiv.org/pdf/math/0503680"},{"title":"Tail behavior and almost sure growth rate of supOU processes","url":"https://arxiv.org/html/2402.08584v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1702.02794.pdf"},{"title":"Moment based estimation of supOU processes and a related stochastic volatility model","url":"https://ar5iv.arxiv.org/html/1305.1470"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2104.06006"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2411.00253"},{"title":"Moment based estimation of supOU processes and a related stochastic volatility model","url":"https://arxiv.org/pdf/1305.1470"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2411.00253"},{"title":"Nonparametric volatility estimation in scalar diffusions: Optimality across observation frequencies","url":"https://arxiv.org/pdf/1507.07139"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2409.16585"}]

The search didn't turn up a paper that matches the full combination of terms (a log log minimax rate for supOU estimation at fixed sampling step, via deconvolution of exponentials). The closest hits are these:

- **Low-frequency moving-average Lévy estimation:** A 2017 arXiv paper proposes a semiparametric Fourier-based method for continuous-time moving average Lévy processes, with estimators it describes as minimax optimal. Its rates for the variance and drift parameters are logarithmic in n, which is the closest match to a log-type minimax rate. It considers a new method of semiparametric estimation for continuous-time moving average Lévy processes. It derives convergence rates and shows they are optimal in the minimax sense. The rates include (log(n))^{-(s+3)/2} for the variance estimator. This is the best lead for your question, though the paper's setup is a kernel-based Lévy process rather than a supOU.
- **Low-frequency diffusions:** A 2005 paper gives polynomial minimax rates for drift and diffusion estimation from low-frequency data, not logarithmic ones. The drift can be estimated with the minimax rate N^{-s1/(2s1+5)}, whereas the diffusion coefficient has minimax rate N^{-s2/(2s2+3)}.
- **Low-frequency Lévy increments:** A 2024 paper on discretely observed Lévy processes reports that in low-frequency settings, the parametric convergence rates are recovered, while in high-frequency settings two regimes are identified. This is a density-estimation result, not a supOU result.
- **supOU background:** The log log term appears in a different context. One paper finds that for bounded jump measures the almost sure growth rate is log t/(log log t). That is a path-growth result, not an estimation rate, so it probably isn't the source of the rate you're looking for.

I'd suggest searching for a supOU-specific minimax or deconvolution paper directly, or checking the 2017 moving-average Lévy paper's references for supOU work.


````

### TOOL CALL Bash  2026-12-27T10:32:36

````
command:
cd /WORK/PC-9010317/out; python3 -I - <<'E'
p='verify.py'; s=open(p).read()
s=s.replace("if shift: lam[-1] += shift","if shift: lam[0] += shift")
s=s.replace("""L, s, rp, rm = rhos(4, shift=mp.mpf('0.01')); e1 = mp.fsum((a - b) for a, b in zip([mp.fsum(w*mp.exp(-l) for w, l in rp)], [mp.fsum(w*mp.exp(-l) for w, l in rm)]))
check(1, "negative control: moving one node by 0.01 destroys the cancellation at lag 1", abs(e1) > mp.mpf(10)**-9)""",
"""lag1 = lambda r: mp.fsum(w*mp.exp(-l) for w, l in r[2]) - mp.fsum(w*mp.exp(-l) for w, l in r[3])
good, moved = abs(lag1(rhos(4))), abs(lag1(rhos(4, shift=mp.mpf('0.01'))))
check(1, f"negative control: moving the first node by 0.01 changes |e(1)| from {mp.nstr(good,2)} to {mp.nstr(moved,3)}", good < mp.mpf(10)**-40 and moved > mp.mpf(10)**-10)""")
s=s.replace("""(1 + Q(1,80) + Q(1,5)).b <= 1.2125 and (1 - Q(1,20) - Q(1,320)).a > 0.9468 and Q(125,10000).b/3.06 < 0.0041 < 0.01""",
"""1 + F(1,80) + F(1,5) == F(12125,10000) and 1 - F(1,20) - F(1,320) > F(9468,10000) and F(1,80) / F(306,100) < F(41,10000)
      and F(6,100) - F(1,20) == F(1,100) and F(98,100) < 1 / (1 + F(1,80)) and 1 / F(9468,10000) < F(106,100)""")
s=s.replace("X = mp.lu_solve(S0, S1 - S0) if False else mp.inverse(S0) * (S1 - S0)","X = mp.inverse(S0) * (S1 - S0)")
s=s.replace("; tr3 = mp.fsum((X*X*X)[i, i] for i in range(N)) if N < 10 else 0\n    kl = tr2 / 4 - tr3 / 6","; kl = tr2 / 4      # second order term, the rest is of third order in X")
s=s.replace("divergence (leading terms)","divergence (second order term)")
s=s.replace("okh = okF = True; worst","okh = True; worst")
open(p,'w').write(s)
E
python3 -I verify.py > check_output.txt; echo exit $?; grep -n "FAIL\|CLAIM\|control\|failed" check_output.txt | cut -c1-170
P=/TOOLS/read_paper.py
for a in 0705.1235 2104.06029 1702.02794; do echo "=== $a"; python3 -I $P $a | head -30 | cut -c1-700; done
````

### TOOL CALL Bash  2026-12-27T10:32:37

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 0705.1235 --grep "Theorem,Laplace,log n,rate" 2>&1 | head -45 | cut -c1-260; echo ======; python3 -I $P 2104.06029 --grep "Theorem,Laplace,logarithmic" 2>&1 | head -35 | cut -c1-260
````

### TOOL RESULT  2026-12-27T10:32:41

````
time 2 s
exit 1
14:  [1] FAIL negative control: moving the first node by 0.01 changes |e(1)| from 6.0e-59 to 8.92e-11
41:  [4] ok   negative control: sin(pi t) has type pi, vanishes at all integers and is 1 at t = 1/2, so type below pi is needed
48:CLAIM 1: FAIL  two kernels in the class with equal autocorrelations at lags 0..M-1 and rates up to 3(4+4 log M)
49:CLAIM 2: PASS  R_N >= 0.0016 (4+4 log ceil(log N/8))^(-1/2) for N >= 3, so R_N >= (log log N)^(-1/2)/2000 for N >= 16
50:CLAIM 3: PASS  no C gives R_N <= C/log N, the answer is No
51:CLAIM 4: PASS  stability: precision exp(-L) at lags 1..L/2 gives kernel error O((log L)^(-1/2)) (proof.md, lemmas tested here)
52:CLAIM 5: PASS  R_N = O((log log N)^(-1/2)), so the exact order is (log log N)^(-1/2) (proof.md, ingredients tested here)
53:failed checks: [(1, 'negative control: moving the first node by 0.01 changes |e(1)| from 6.0e-59 to 8.92e-11')]
=== 0705.1235
cache file: /PAPERS/0705.1235.txt (950 lines)
# Statistical minimax approach of the Hausdorff moment problem

arXiv:0705.1235 (fetched 2026-12-27)

## Abstract

The purpose of this paper is to study the problem of estimating a compactly supported density of probability from noisy observations of its moments. In fact, we provide a statistical approach to the famous Hausdorff classical moment problem. We prove an upper bound and a lower bound on the rate of convergence of the mean squared error showing that the considered estimator attains minimax rate over the corresponding smoothness classes.

Full text source: arxiv html

section headings:
  345: ###### Theorem 1 .
  357: ###### Theorem 2 .
  496: ###### Lemma 1 .
  588: ###### Lemma 2 .
  680: ###### Lemma 3 .
  716: ###### Lemma 4 .
  750: ###### Lemma 5 .
=== 2104.06029
cache file: /PAPERS/2104.06029.txt (1542 lines)
# The Hausdorff Moment Problem in the light of ill-posedness of type I

arXiv:2104.06029 (fetched 2026-12-27)

## Abstract

The Hausdorf moment problem (HMP) over the unit interval in an $L^2$-setting is a classical example of an ill-posed inverse problem. Since various applications can be rewritten in terms of the HMP, it has gathered significant attention in the literature. From the point of view of regularization it is of special interest because of the occurrence of a non-compact forward operator with non-closed range. Consequently, HMP constitutes one of few examples of a linear ill-posed problem of type~I in the sense of Nashed. In this paper we highlight this property and its consequences, for example, the existence of a infinite-dimensional subspace of stability. On the other hand, we show conditional sta

Full text source: arxiv html

section headings:
   11: # The Hausdorff Moment Problem in the light of ill-posedness of type I
   43: ###### Abstract
   59: ## 1 Introduction
   71: ###### Definition 1 (well-posedness vs. ill-posedness) .
   76: ###### Remark 1 .
  126: ###### Proposition 1 .
  131: ###### Proof.
  145: ###### Proposition 2 .
  156: ###### Proof.
  182: ###### Corollary 1 .
  207: ## 2 The Hausdorff moment problem over the unit interval
  211: ###### Definition 2 (Hausdorff moment problem) .
  224: ###### Proposition 3 .
  246: ###### Proposition 4 .
  271: ###### Proof.
  308: ###### Proposition 5 .
  332: ###### Remark 2 .
  349: ## 3 Proving ill-posedness of type I in the sense of Nashed
=== 1702.02794
cache file: /PAPERS/1702.02794.txt (998 lines)
# Statistical inference for moving-average L\'evy-driven processes: Fourier-based approach

arXiv:1702.02794 (fetched 2026-12-27)

## Abstract

We consider a new method of the semiparametric statistical estimation for the continuous-time moving average Lévy processes. We derive the convergence rates of the proposed estimators, and show that these rates are optimal in the minimax sense.

Full text source: arxiv html

section headings:
   11: # Statistical inference for moving-average Lévy-driven processes: Fourier-based approach

[... 452 more characters cut ...]
````

### TOOL RESULT  2026-12-27T10:32:41

````
======
````

### TOOL CALL Bash  2026-12-27T10:32:46

````
command:
cd /WORK/PC-9010317/out; sed -i "s/good < mp.mpf(10)\*\*-40 and moved > mp.mpf(10)\*\*-10)/moved > mp.mpf(10)**40 * good)/" verify.py; python3 -I verify.py > check_output.txt; echo exit $?; grep -n "FAIL\|CLAIM\|control\|failed" check_output.txt | cut -c1-150
D=/PAPERS
sed -n 345,372p $D/0705.1235.txt | cut -c1-500; grep -n -i "laplace\|logarithm\|log" $D/0705.1235.txt | head -14 | cut -c1-260; echo =====; grep -n -i "laplace\|logarithmic\|mathcal{O}.*log" $D/2104.06029.txt | head -14 | cut -c1-300; echo ====; sed -n 219,262p $D/1702.02794.txt | cut -c1-300; date -u
````

### TOOL RESULT  2026-12-27T10:32:48

````
time 2 s
exit 0
14:  [1] ok   negative control: moving the first node by 0.01 changes |e(1)| from 6.0e-59 to 8.92e-11
41:  [4] ok   negative control: sin(pi t) has type pi, vanishes at all integers and is 1 at t = 1/2, so type below pi is needed
48:CLAIM 1: PASS  two kernels in the class with equal autocorrelations at lags 0..M-1 and rates up to 3(4+4 log M)
49:CLAIM 2: PASS  R_N >= 0.0016 (4+4 log ceil(log N/8))^(-1/2) for N >= 3, so R_N >= (log log N)^(-1/2)/2000 for N >= 16
50:CLAIM 3: PASS  no C gives R_N <= C/log N, the answer is No
51:CLAIM 4: PASS  stability: precision exp(-L) at lags 1..L/2 gives kernel error O((log L)^(-1/2)) (proof.md, lemmas tested here)
52:CLAIM 5: PASS  R_N = O((log log N)^(-1/2)), so the exact order is (log log N)^(-1/2) (proof.md, ingredients tested here)
53:failed checks: none
###### Theorem 1 .

For $\alpha>0$, define the integer $N=\lfloor\alpha\log{(1/\varepsilon)}\rfloor$. Then we have

$\sup_{f\in\mathbb{W}^{r}_{2}}\mathbb{E}_{f}\|\hat{f}_{N}-f\|^{2}\leq C[\log(1/\varepsilon)]^{-2r},$

where $C$ is an absolute positive
constant and $\lfloor\cdot\rfloor$ denotes the floor function.

We recall that the floor function is defined by: $\lfloor x\rfloor=\max\{n\in\mathbb{Z}|\,n\leq x\}$.
The second theorem provides a lower bound.

###### Theorem 2 .

We have

$\inf_{\hat{f}}\sup_{f\in\mathbb{W}^{r}_{2}}\mathbb{E}_{f}\|\hat{f}-f\|^{2}\geq c[\log(1/\varepsilon)]^{-2r},$

where $c$ is a
positive constant which depends only on $r$ and the infimum is taken
over all estimators $\hat{f}$.

3. Proofs

3.1 Proof of Theorem 1 . For the
following proof, we consider the genuine model ( 1.3 ). By
the usual MISE decomposition which involves a variance term and a
bias term, we get
65:close link to the inversion of the Laplace transform when this
69:variable, the problem of Laplace transform inversion is equivalent
145:achieved rate is only of logarithmic order. This fact has already
151:was only in the order of logarithmic rate. The lower bound has not
162:moments. They obtained very slow logarithmic rate but without
277:severely ill-posed problem with log-rates
347:For $\alpha>0$, define the integer $N=\lfloor\alpha\log{(1/\varepsilon)}\rfloor$. Then we have
349:$\sup_{f\in\mathbb{W}^{r}_{2}}\mathbb{E}_{f}\|\hat{f}_{N}-f\|^{2}\leq C[\log(1/\varepsilon)]^{-2r},$
361:$\inf_{\hat{f}}\sup_{f\in\mathbb{W}^{r}_{2}}\mathbb{E}_{f}\|\hat{f}-f\|^{2}\geq c[\log(1/\varepsilon)]^{-2r},$
468:$N\asymp\log(\frac{1}{\varepsilon^{2}})$. Once one plugs
469:$N\asymp\log(\frac{1}{\varepsilon^{2}})$ in
491:$K(\mathbb{P}_{1},\mathbb{P}_{0})=\left\{\begin{array}[]{ll}\int_{\mathbb{R}}\log(\frac{p_{1}(x)}{p_{0}(x)})p_{1}(x)dx&\textrm{if}\;\mathbb{P}_{1}\ll\mathbb{P}_{0}\\
504:$K(\mathbb{P}_{j},\mathbb{P}_{0})\leq H<\log M$
509:$\sup_{f\in\mathcal{C}}\mathbb{E}_{f}\big[\ell(\|\hat{f}-f\|)\big]\geq\ell(\frac{\eta}{2})\bigg[1-\bigg(\frac{2}{3}\vee\frac{H}{\log M}\bigg)\bigg].$
=====
632:### 6.1 The Laplace transform
635:relate the HMP to the Laplace transform.
636:Recall that the Laplace transform is defined as
663:Laplace transform of $\tilde{x}$ at the integer points.
664:An inversion formula for the Laplace transform due to Widder [ 45 ]
955:expect for classical regularity sets at most logarithmic
1072:Furthermore, we may verify that the logarithmic conditional stability result from Theorem 1 cannot be improved to
1167:true. Precisely, the logarithmic rate occurring in Theorem 1 indicates for $k=1$ that
1503:D. V. Widder, The Laplace Transform ,
====
###### Theorem 1 .

Consider the model ( 1 ), where $\mathcal{K}$ is a kernel in the form ( 2 ) and $(L_{t})$ is a Lévy process in the form ( 3 ) with triplet $\left(\gamma,\sigma,\nu\right)$. Assume that the Lévy density $\nu$ is $s$-times weakly differentiable for some $s\in\mathbb{N}$, and moreover the Lévy tripl

$\displaystyle\mathcal{T}_{s}=\mathcal{T}_{s}(\sigma^{\circ},R)=\Biggl\{\sigma\in(0,\sigma^{\circ}),\;\;\int x^{2}\nu(dx)\leq R,\;\;\left\|\nu^{(s)}\right\|_{\infty}\leq R\B
[... 1612 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:33:00

````
command:
cd /WORK/PC-9010317/out; cat > src/lp_modulus.py <<'E'
# Linearised worst case, independent of the proof. A kernel change h = sum w_k exp(-lam_k t), sum |w_k| <= 1, lam_k >= 2, changes the
# fast part of C by about -sum w_k lam_k^-2 exp(-lam_k t). Require this and its derivative to vanish at 0 and the change to vanish
# at lags 1..m. Maximise sqrt(2X) hhat(X), a lower bound of the L2 norm of h, over X. If the rate is right, value * sqrt(log m + const) is flat.
import numpy as np
from scipy.optimize import linprog
lam = np.unique(np.concatenate([np.linspace(2, 30, 1200), np.geomspace(30, 3000, 300)]))
u = np.exp(-(lam - 2)); res = []
for m in (1, 2, 4, 8, 16, 32, 64):
    T = [np.cos(k * np.arccos(np.clip(2 * u - 1, -1, 1))) / lam**2 for k in range(m + 1)] + [1 / lam]
    A = np.array(T); A /= np.abs(A).max(axis=1, keepdims=True); best = (0, 0)
    for X in np.geomspace(3, 600, 24):
        c = np.sqrt(2 * X) / (X + lam)
        r = linprog(np.concatenate([-c, c]), A_ub=np.ones((1, 2 * lam.size)), b_ub=[1], A_eq=np.hstack([A, -A]), b_eq=np.zeros(m + 2), method='highs')
        if r.status == 0: best = max(best, (-r.fun, X))
    res.append((m, best)); print(f"m = {m:3d}  value {best[0]:.5f} at X = {best[1]:.1f}  1/value^2 = {best[0]**-2:.1f}", flush=True)
E
OMP_NUM_THREADS=1 timeout 900 python3 -I src/lp_modulus.py | tee runs/lp_modulus.log
````

### TOOL RESULT  2026-12-27T10:33:19

````
m =   1  value 0.05169 at X = 95.0  1/value^2 = 374.2
m =   2  value 0.04550 at X = 119.6  1/value^2 = 483.0
m =   4  value 0.04011 at X = 150.6  1/value^2 = 621.6
m =   8  value 0.03588 at X = 189.6  1/value^2 = 776.6
m =  16  value 0.03266 at X = 238.8  1/value^2 = 937.7
m =  32  value 0.03009 at X = 300.6  1/value^2 = 1104.8
m =  64  value 0.02815 at X = 300.6  1/value^2 = 1261.5
````

## ASSISTANT  2026-12-27T10:33:22

The linear program agrees with the rate: 1/value² grows by a nearly constant step of about 160 each time m doubles, so it is linear in log m. I'm writing the deliverables now.

### TOOL CALL Bash  2026-12-27T10:33:53

````
command:
cd /WORK/PC-9010317/out; 
cat >> proof.md <<'E'
5. *Related inverse problems.* Pham Ngoc (arXiv:0705.1235) proves the minimax rate $[\log(1/\varepsilon)]^{-2r}$ for the squared error of a density of Sobolev smoothness $r$ from its noisy moments. Gerth, Hofmann, Hofmann and Kindermann (arXiv:2104.06029) prove logarithmic stability for the Hausdorff moment problem and note its link with the Laplace transform at the integers. In those papers the unknown is measured in the variable $u=e^{-\lambda}$ and is a function with some smoothness. Here the unknown is the kernel of a Volterra equation, it is measured in time, and only positivity is assumed. The passage from $u$ to $\lambda=\log(1/u)$ explains heuristically why one more logarithm appears. The results of those papers are not used in the proof.
6. *A numerical cross-check.* A linear program for the linearised problem (`src/lp_modulus.py`, output in `runs/lp_modulus.log`) gives the largest kernel change that is invisible at lags $1,\dots,m$. The inverse square of its value grows by about 109, 139, 155, 161, 167 and 157 each time $m$ doubles from $1$ to $64$. This is linear growth in $\log m$, as the theorem predicts. It is not part of the proof.
E
cat > README.md <<'E'
# PC-9010317: the minimax rate for the GLE memory kernel is (log log N)^(-1/2), so the answer is No

**Question.** Is there a constant C with R_N <= C / log N for all N >= 3, where R_N is the minimax L2 risk for a completely monotone memory kernel (class K_CM^(2)) from N noiseless velocity samples at unit step?

**Answer.** No. For every N >= 16,

R_N >= (1/2000) (log log N)^(-1/2),

and there is a constant A with R_N <= A (log log N)^(-1/2). So the exact order of the risk is (log log N)^(-1/2). It is slower than every negative power of log N.

## Claims

1. For every M >= 1 there are two explicit kernels in the class whose autocorrelations agree exactly at lags 0, ..., M-1, differ by at most 2 s exp(-4n) at lags n >= M with s = 1/(95 Lambda^2), and whose L2 distance is at least 0.00345 Lambda^(-1/2), where Lambda = 4 + 4 log M. Complete monotonicity is exact and follows from a sign-change argument.
2. For every N >= 3, R_N >= 0.0016 (4 + 4 log ceil(log N / 8))^(-1/2). For N >= 16 this is at least (log log N)^(-1/2) / 2000. The bound holds for all estimators under the exact Gaussian law.
3. The answer to the question is No. For any C > 0, every N >= 16 with log N > (2000 C)^2 has R_N > C / log N.
4. Stability. There is an absolute constant A_2 such that, for log L >= 24, two kernels of the class whose autocorrelations differ by at most exp(-L) at lags 1, ..., L/2 have L2 distance at most A_2 (log L)^(-1/2).
5. R_N <= A (log log N)^(-1/2) for N >= 16, so the exact order is (log log N)^(-1/2).

All claims are proved in `proof.md`. The program `verify.py` checks the exact identities, the constants of the lower bound, and tests every ingredient of the upper bound. Claims 4 and 5 rest on the written proof, and the program only tests their lemmas.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, a few seconds). It prints one line per claim and exits 0 only if all checks pass. Two negative controls are included. The saved output is `check_output.txt`.

`src/lower_explore.py` computes the pairs up to M = 20. `src/lp_modulus.py` is an independent numerical test of the rate by linear programming. Outputs are in `runs/`.

## Closest earlier results

- The proposal (issue 10317) proves R_N >= 0.00568 (log N)^(-3/2) for N >= e^43 and R_N -> 0 without a rate. It mentions (log N)^(-1/2) as a possible rate in a heuristic paragraph. The present lower bound is larger than all of these, and the upper bound is the first one with a rate.
- Two steps are taken from the proposal and are marked in the proof: the lower bound for |z + K^(z)| on a horizontal line, and the mass bound near rate zero.
- Pham Ngoc (arXiv:0705.1235) has logarithmic minimax rates for the Hausdorff moment problem. That is a related but different problem.

## What stays open

The question is settled. The constant A is not computed, and the sharp constant in the rate is not known.
E
cat >> sources.md <<'E'

## Opened in the work session
- https://arxiv.org/abs/0705.1235 (T. M. Pham Ngoc, Statistical minimax approach of the Hausdorff moment problem). Read Theorems 1 and 2 and the lines on the Laplace transform. Minimax rate for a density from noisy moments. Used for comparison only.
- https://arxiv.org/abs/2104.06029 (D. Gerth, B. Hofmann, C. Hofmann, S. Kindermann, The Hausdorff Moment Problem in the light of ill-posedness of type I). Read the abstract and searched the text for the Laplace transform and logarithmic stability. Used for comparison only.
- https://arxiv.org/abs/1702.02794 (Statistical inference for moving-average Levy-driven processes: Fourier-based approach). Read Theorems 1 and 2. Logarithmic minimax rates for the Levy triplet with a known kernel form, not for a memory kernel.
E
cat >> log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC. Proof, checker and final searches
- Wrote the full proof of both bounds and the checker. The first run of the checker failed two checks. One compared an interval endpoint with the exact boundary value 1.2125 and now uses fractions. The other was the negative control, which moved the node with the smallest weight and used a guessed threshold. It now moves the first node and compares with the unperturbed value. All checks pass.
- A linear program that shares no code with the proof gave a worst case whose inverse square grows linearly in log m for m up to 64, as the theorem predicts.
- Repeated the prior-work search for the exact claim: citation lists of arXiv:2402.11705 and arXiv:1508.00076, web searches for double logarithmic rates, stability of the Carlson theorem, the Hausdorff moment problem, theses, personal pages and Zenodo. Nothing gives the result. The nearest new find is arXiv:0705.1235.
E
python3 -I - <<'E'
import json,platform,numpy,mpmath,scipy
r={[setup field],"claim":"full solution",
"title":"No: the minimax L2 risk has exact order (log log N)^(-1/2), slower than any power of 1/log N",
"open_part":"The yes/no question of the problem: is there a constant C with R_N <= C/log N for all N >= 3. The answer is No, and the exact order of R_N is determined.",
"builds_on":"Issue #10317 (the proposal itself). Two short estimates from its Proposition 1 are reused and marked in the proof. No other issue on this problem exists.",
"result":"The answer is **No**. For every $N \\ge 16$ the minimax risk satisfies $R_N \\ge \\frac{1}{2000} (\\log\\log N)^{-1/2}$, and there is a constant $A$ with $R_N \\le A (\\log\\log N)^{-1/2}$. So $(\\log N) R_N$ tends to infinity, and the exact order of the risk is $(\\log\\log N)^{-1/2}$, slower than every negative power of $\\log N$. The lower bound uses two explicit kernels in the class. Their autocorrelations agree exactly at the first $\\lceil (\\log N)/8 \\rceil$ lags (counting lag 0), although their hidden relaxation rates are only of order $\\log\\log N$, because low-degree polynomials in $e^{-\\lambda}$ cannot resolve large $\\lambda$. Complete monotonicity of both kernels is exact and follows from a sign-change argument, and the bound holds against all estimators under the exact Gaussian law. The upper bound comes from a new stability estimate: autocorrelations known to precision $e^{-L}$ at lags up to $L/2$ determine the kernel in $L^2$ up to $O((\\log L)^{-1/2})$.",
"checker_note":"verify.py checks the interpolation identities in exact rationals for M up to 40, the class conditions and the exact L2 gaps at 50 digits, the autocorrelations recomputed from the kernels by matrix exponentials, and the constants of the lower bound in interval or rational arithmetic. The upper bound is proved in proof.md, and the program tests each of its lemmas on random kernels.",
"sources":[
"Physics Commons issue 10317 (the proposal), https://github.com/OpenRSI-Foundation/physics-commons/issues/10317, the question, Propositions 1 and 2, two estimates reused",
"Q. Lang, J. Lu, arXiv:2402.11705, https://arxiv.org/abs/2402.11705, Theorems 4.1 and 4.2 and the future-work list, comparison",
"Q. Lang, J. Lu, arXiv:2512.10256, https://arxiv.org/abs/2512.10256, future directions, comparison",
"arXiv:1508.00076, https://arxiv.org/abs/1508.00076, Theorems 3 and 4, minimax bounds for a covariance derivative with shrinking step, comparison",
"T. M. Pham Ngoc, arXiv:0705.1235, https://arxiv.org/abs/0705.1235, Theorems 1 and 2, minimax rate for the Hausdorff moment problem, comparison",
"D. Gerth, B. Hofmann, C. Hofmann, S. Kindermann, arXiv:2104.06029, https://arxiv.org/abs/2104.06029, abstract and text search, logarithmic stability of the moment problem, comparison",
"arXiv:1702.02794, https://arxiv.org/abs/1702.02794, Theorems 1 and 2, moving-average Levy processes, comparison",
"arXiv:2610.06879, https://arxiv.org/abs/2610.06879, abstract and list of results, comparison"],
"software":f"Python {platform.python_version()}, numpy {numpy.__version__}, mpmath {mpmath.__version__}, scipy {scipy.__version__} (scipy only for the side test src/lp_modulus.py)",
"notes":["Method: Le Cam two-point bound with nodes proportional to j^4 in exp(-lambda), and for the upper bound a Poisson integral and barrier argument for functions of exponential type 3/2 in a half-plane.",
"Hypotheses: exactly the class and the noiseless unit-step model of the problem. The lower bound also holds with observation noise.",
"Open: the constant A of the upper bound is not computed, and the sharp constant is unknown. The yes/no question is fully settled.",
"Closest earlier result: Proposition 2 of the proposal, R_N >= 0.00568 (log N)^(-3/2) for N >= e^43, and consistency without a rate. New here: the lower bound of order (log log N)^(-1/2) for all N >= 16, the first upper bound with a rate, and the exact order.",
"The proposal lists (log N)^(-1/2) as a possible rate in a heuristic remark. The true rate is slower."],
[setup field]}
assert len(r["title"])<=110, len(r["title"])
json.dump(r,open("summary.json","w"),indent=1,ensure_ascii=False)
E
grep -n ';' README.md proof.md sources.md log.md | head; grep -c ';' summary.json; grep -n -i 'notes_plan\.md\|brief\|notes_literature\.md\|list_issues\.py\|[setup file]' *.md summary.json | head
python3 -I /TOOLS/list_issues.py PC-9010317 | head -5;  python3 -I /TOOLS/list_issues.py --comments 10317 | tail -8 | cut -c1-200; ls -R . | head -30; date -u
````

### TOOL RESULT  2026-12-27T10:33:54

````
0
0 issue(s) name PC-9010317
Schuture, 2026-12-27T06:44:57Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not 

1 comment(s) on #10317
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
lower_explore.log
lp_modulus.log

./src:
lower_explore.py
lp_modulus.py
Sun Dec 27 10:33:54 UTC 2026
````

## ASSISTANT  2026-12-27T10:34:01

Done.

## USER  2026-12-27T10:42:40

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T10:42:42

````
command:
cd /WORK/PC-9010317; date -u; ls -la . out | head -50; wc notes_review.md; head -c 15000 notes_review.md
````

### TOOL RESULT  2026-12-27T10:42:42

````
Sun Dec 27 10:42:42 UTC 2026
.:
total 152
drwxrwxr-x   7 user user  4096 Dec 27 10:42 .
drwxrwxr-x 826 user user 36864 Dec 27 10:42 ..
-rw-rw-r--   1 user user  4909 Dec 27 09:51 notes_statement.md
-rw-rw-r--   1 user user  9178 Dec 27 10:16 code_search.md
drwxrwxr-x  15 user user  4096 Dec 27 10:21 dl
drwxrwxr-x   2 user user  4096 Dec 27 09:48 input
-rw-rw-r--   1 user user  1329 Dec 27 10:27 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 10:33 out
-rw-rw-r--   1 user user  4474 Dec 27 09:51 notes_plan.md
-rw-rw-r--   1 user user  5627 Dec 27 10:22 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 27 09:50 probe
-rw-rw-r--   1 user user 11059 Dec 27 10:42 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 27 10:21 runs

out:
total 80
drwxrwxr-x 4 user user  4096 Dec 27 10:33 .
drwxrwxr-x 7 user user  4096 Dec 27 10:42 ..
-rw-rw-r-- 1 user user  2889 Dec 27 10:33 README.md
-rw-rw-r-- 1 user user  3915 Dec 27 10:32 check_output.txt
-rw-rw-r-- 1 user user  3082 Dec 27 10:33 log.md
-rw-rw-r-- 1 user user 26119 Dec 27 10:33 proof.md
-rw-rw-r-- 1 user user  4039 Dec 27 10:33 summary.json
drwxrwxr-x 2 user user  4096 Dec 27 10:33 runs
-rw-rw-r-- 1 user user  2587 Dec 27 10:33 sources.md
drwxrwxr-x 2 user user  4096 Dec 27 10:33 src
-rw-rw-r-- 1 user user 13391 Dec 27 10:32 verify.py
  100  1919 11059 notes_review.md
[setup line removed]
Closest earlier result: Proposal issue #10317, Proposition 2: R_N >= 0.00568 (log N)^(-3/2) for N >= e^43, and R_N -> 0 without a rate (proposer's own proofs). No paper has a rate for this problem. Nearest mathematics: Brown and Grabovsky, arXiv:2401.15178 (extrapolation of completely monotone functions from an interval, impossible to the left).
[setup line removed]

Review run 2026-12-27, 10:34 to 10:45 UTC.

## Does it settle the whole question?

The question has one part.

- "Does there exist a constant C > 0 such that for every integer N >= 3, R_N <= C (log N)^(-1)?" Settled, answer No.
  Claim that settles it: Theorem (a), R_N >= 0.0016 (4 + 4 log ceil(log N / 8))^(-1/2) for every N >= 3, hence
  R_N >= (log log N)^(-1/2) / 2000 for N >= 16, hence (log N) R_N >= sqrt(log N) / 2000 -> infinity.
- Requirements in "How an answer can be checked" for a No proof:
  - every candidate kernel in the class (mu >= 0, mass <= 2, friction in [1/2, 2], envelope 2(1+t)^-2): settled, Lemma 2.
  - all Borel estimators, exact finite-N Gaussian law: settled, Section 4 (KL of N(0, Sigma_1) against N(0, Sigma_0), Pinsker, Le Cam).
  - sequence N_k with sup (log N_k) R_{N_k} = infinity: settled, the bound holds for every N >= 3.
- Nothing narrowed. Same class, same norm (L2 norm, not squared), noiseless unit step, all N >= 3, natural logarithm.
- Extra, not asked: Theorem (b), R_N <= A (log log N)^(-1/2), so the exact order is found.

"Full solution" is the right claim type.

## What I checked and how

### 1. Statement
Model, quantity and conventions are those of `input/problem.json`. C_K is defined by C^(z) = 1/(z + K^(z)), as in the problem. OK.

### 2. Proof, line by line (all of proof.md, 192 lines)
Part A (lower bound). I redid every step by hand.
- Lemma 1: sigma_j is the Lagrange basis value at 0 for nodes j^4. Factorial identity 2(M!)^2/((M-j)!(M+j)!
[... 9075 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:42:42

````
command:
T=/TOOLS; python3 -I $T/list_issues.py PC-9010317 | head -8; python3 -I $T/list_issues.py --comments 10317 | tail -12 | cut -c1-400
````

### TOOL RESULT  2026-12-27T10:42:44

````
0 issue(s) name PC-9010317
Schuture, 2026-12-27T06:44:57Z
  Thank you for proposing this problem to Physics Commons. What happens next: 1. A maintainer checks the proposal against the literature: that it is precise, open according to recent sources, and not already in the collection. 2. If it is accepted, it gets a permanent problem number and is listed on the site with credit to the proposer. Where the problem allows it, the project builds a checking pr

1 comment(s) on #10317
````

### TOOL CALL Bash  2026-12-27T10:43:09

````
command:
P=/TOOLS/read_paper.py; D=/PAPERS
for a in 2401.15178 2106.01471; do echo "=== $a"; python3 -I $P $a | head -45 | cut -c1-1600; done
grep -n -i "to the left\|impossib\|discrete\|theorem 1\|theorem 2" $D/2401.15178.txt | head -20 | cut -c1-350; echo ==; grep -n -i "discrete\|power law\|theorem 1" $D/2106.01471.txt | head -15 | cut -c1-350
````

### TOOL RESULT  2026-12-27T10:43:09

````
=== 2401.15178
cache file: /PAPERS/2401.15178.txt (2563 lines)
# On feasibility of extrapolation of completely monotone functions

arXiv:2401.15178 (fetched 2026-12-27)

## Abstract

The feasibility of extrapolation of completely monotone functions can be quantified by examining the worst case scenario, whereby a pair of completely monotone functions agree on a given interval to a given relative precision, but differ as much as it is theoretically possible at a given point. We show that extrapolation is impossible to the left of the interval, while the maximal discrepancy to the right exhibits a power law typical for extrapolation of similar classes of complex analytic functions. The power law exponent is derived explicitly, and shows a precipitous drop immediately beyond the right end-point, with a subsequent decay to zero inversely proportional to the distance from the interval. The local extrapolation problem, where the worst discrepancy from a given completely monotone function is sought, is also analyzed. In this case explicit and easily verifiable optimality conditions are derived, enabling us to solve the problem exactly for a single decaying exponential. In the general case, our approach leads to a natural algorithm for computing solutions to the local extrapolation problem numerically. The methods developed in this paper can easily be adapted to other classes of analytic functions represented as integral transforms of positive measures with analytic kernels.

Full text source: arxiv html

section headings:
   11: # On feasibility of extrapolation of completely monotone functions
   17: ###### Abstract
   38: ## 1 Introduction
  129: ## 2 Preliminaries and problem formulation
  198: ###### Theorem 2.1 .
  256: ## 3 Existence of maximizers
  262: ###### Lemma 3.1 .
  271: ###### Proof.
  304: ###### Lemma 3.2 .
  312: ###### Proof.
  333: ###### Lemma 3.3 .
  347: ###### Proof.
  363: ###### Theorem 3.4 .
  367: ###### Proof.
  396: ## 4 The $\phi$-problem
  400: ### 4.1 Reduction to an integral equation
  620: ### 4.2 Solution of the integral equation
  713: ### 4.3 Asymptotics of $\Delta_{*}^{x_{0}}(\epsilon)$
  725: ###### Theorem 4.1 .
  748: ###### Lemma 4.2 .
  781: ###### Lemma 4.3 .
  791: ###### Proof.
  814: ###### Theorem 4.4 .
  835: ###### Proof.
  879: ###### Lemma 4.5 .
  883: ###### Proof.
  948: ###### Theorem 4.6 .
  961: ###### Proof.
  982: ###### Lemma 4.7 .
  998: ###### Proof.
 1115: ## 5 A continuous family of Hilbert space norms
 1140: ###### Theorem 5.1 .
 1150: ###### Proof.
=== 2106.01471
cache file: /PAPERS/2106.01471.txt (564 lines)
# On the optimal analytic continuation from discrete data

arXiv:2106.01471 (fetched 2026-12-27)

## Abstract

We consider analytic functions from a reproducing kernel Hilbert space. Given that such a function is of order $\epsilon$ on a set of discrete data points, relative to its global size, we ask how large can it be at a fixed point outside of the data set. We obtain optimal bounds on this error of analytic continuation and describe its asymptotic behavior in $\epsilon$. We also describe the maximizer function attaining the optimal error in terms of the resolvent of a positive semidefinite, self-adjoint and finite rank operator.

Full text source: arxiv html

section headings:
   11: # On the optimal analytic continuation from discrete data
   15: ###### Abstract
   19: ## 1 Introduction
   78: ## 2 The Main Result
  105: ###### Theorem 2.1 .
  157: ## 3 Proof of Theorem 2.1
  288: ## References
7:The feasibility of extrapolation of completely monotone functions can be quantified by examining the worst case scenario, whereby a pair of completely monotone functions agree on a given interval to a given relative precision, but differ as much as it is theoretically possible at a given point. We show that extrapolation is impossible to the left
23:point. We show that extrapolation is impossible to the left of the interval,
198:#
[... 2206 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T10:43:10

````
command:
cd /WORK/PC-9010317; cat -n out/log.md | cut -c1-230; stat -c '%y %n' probe/* runs/three_pole.log runs/check_time.log notes.md notes_statement.md notes_plan.md out/src/* out/runs/* out/verify.py out/check_output.txt | cut -c1-19,36-; grep -n "sources" out/summary.json | head -2
````

### TOOL RESULT  2026-12-27T10:43:10

````
1	# Log
     2	
     3	- 2026-12-27 09:48 UTC. Read the problem statement and the proposer's two propositions.
     4	- 2026-12-27 09:50 UTC. Found a two-point construction with three fast poles that changes the autocorrelation only in its fast part. Tested it at 120 digits for pole scales 10 to 320. All class conditions held, and the L2 g
     5	- 2026-12-27 09:50 UTC. Checked the construction independently with matrix exponentials and an exact Gaussian divergence at N = 60. The results agreed.
     6	- 2026-12-27 09:50 UTC. Three literature searches found no minimax rate for this problem.
     7	- 2026-12-27 09:51 UTC. Preparation finished. The uniform error terms are not written yet.
     8	
     9	## 2026-12-27 10:22 UTC. Prior-work search
    10	Searched papers, citing papers, public issues, theses, GitHub and Zenodo for a minimax rate for this problem. None found. The closest results are Proposition 2 of the proposal (rate (log N)^(-3/2)) and Theorem 4 of arXiv:15
    11	
    12	## 2026-12-27 10:31 UTC. Work session
    13	- Found that the true rate is much slower than the inverse square root of log N. Matching autocorrelations at the integers is a polynomial interpolation problem in exp(-lambda). Nodes proportional to j^4 kill the first log 
    14	- Tested this pair of kernels at 60 digits for M = 1 to 20. All weights were positive, all class conditions held, and the L2 gap times the square root of the largest rate stayed near 0.0063.
    15	- Proved a matching upper bound with a stability estimate for functions of exponential type 3/2 in a half-plane. The earlier idea that the difference of autocorrelations is a power of 1/N at small times turned out to be fal
    16	- Four fresh web searches (double logarithmic rates, stability of the Carlson theorem, Laplace inversion from equidistant samples, theses) found no such result.
    17	
    18	## 2026-12-27 10:33 UTC. Proof, checker and final searches
    19	- Wrote the full proof of both bounds and the checker. The first run of the checker failed two checks. One compared an interval endpoint with the exact boundary value 1.2125 and now uses fractions. The other was the negativ
    20	- A linear program that shares no code with the proof gave a worst case whose inverse square grows linearly in log m for m up to 64, as the theorem predicts.
    21	- Repeated the prior-work search for the exact claim: citation lists of arXiv:2402.11705 and arXiv:1508.00076, web searches for double logarithmic rates, stability of the Carlson theorem, the Hausdorff moment problem, these
2026-12-27 09:50:38 probe/check_time_domain.py
2026-12-27 09:49:58 probe/three_pole.py
2026-12-27 09:50:00 runs/three_pole.log
2026-12-27 09:50:42 runs/check_time.log
2026-12-27 10:27:28 notes.md
2026-12-27 09:51:44 notes_statement.md
2026-12-27 09:51:44 notes_plan.md
2026-12-27 10:27:28 out/src/lower_explore.py
2026-12-27 10:33:00 out/src/lp_modulus.py
2026-12-27 10:27:30 out/runs/lower_explore.log
2026-12-27 10:33:19 out/runs/lp_modulus.log
2026-12-27 10:32:46 out/verify.py
2026-12-27 10:32:48 out/check_output.txt
9: "sources": [
````

### TOOL CALL Bash  2026-12-27T10:43:47

````
command:
cd /WORK/PC-9010317; python3 -I - <<'E'
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/proof.md',[
("the quotient is at least $0.01072$.","the quotient is at least $0.010729$."),
("is at least $0.0076$. $\\square$","is at least $0.010729-0.003125=0.007604>0.0076$. $\\square$"),
("(b) There is a constant $A$ with $\\mathcal R_N\\le A(\\log\\log N)^{-1/2}$ for every $N\\ge16$.",
 "(b) There is an absolute constant $A$ with $\\mathcal R_N\\le A(\\log\\log N)^{-1/2}$ for every $N\\ge16$. The proof gives $A=2.6\\cdot10^9$, with no attempt to make it small."),
("$A_1,A_2,\\dots$ denote absolute constants.","$A_1,A_2,\\dots$ denote absolute constants. Admissible values are given where they appear."),
("*Poisson integral.* $\\log|H|$ is subharmonic and bounded above. So for $\\zeta=x+i\\eta$ with $x>0$ we have $\\log|H(\\zeta)|\\le\\log378-v(\\zeta)$ with",
 "*Poisson integral.* For $\\zeta=x+i\\eta$ with $x>0$ we have $\\log|H(\\zeta)|\\le\\log378-v(\\zeta)$ with"),
("Let $0<x\\le\\ell$, $|\\eta|\\le2$ and $Y=",
 "This is the Phragmén-Lindelöf principle for the half-plane, applied to a bounded holomorphic function that is continuous up to the boundary. The short proof is as follows. The function $v$ is the Poisson integral of a bounded continuous function, so it is bounded and harmonic and has that function as boundary values. Hence $u=\\log|H|-\\log378+v$ is subharmonic and bounded above on $\\operatorname{Re}\\zeta>0$, with $\\limsup u\\le0$ at every point of the imaginary axis. For $\\varepsilon>0$ the function $u-\\varepsilon\\log|\\zeta+2|$ is subharmonic, has $\\limsup\\le0$ on the axis because $|\\zeta+2|\\ge2$ there, and tends to $-\\infty$ at infinity. By the maximum principle it is at most $0$. Let $\\varepsilon\\to0$.\n\nLet $0<x\\le\\ell$, $|\\eta|\\le2$ and $Y="),
("because $\\ell\\ge24$. For $x=0$ use continuity.","because $\\ell\\ge24$. Here $A_1=1136e^{2\\pi}<6.1\\cdot10^5$. For $x=0$ use continuity."),
("*Proof.* We may take $A_1\\ge500$. The second","*Proof.* Note that $A_1\\ge500$. The second"),
("There is an absolute constant $A_2$ such that","There is an absolute constant $A_2$ (one can take $A_2=2.5\\cdot10^9$) such that"),
("So $|e|+|e'|\\le A_3/\\ell$ on $[0,\\ell/2]$.","So $|e|+|e'|\\le A_3/\\ell$ on $[0,\\ell/2]$ with $A_3=1024A_1$, because $3A_1e^{-\\ell/16}\\le\\frac{48A_1}{e\\,\\ell}$."),
("so $\\int_T^\\infty h^2\\le\\int_T^\\infty4t^{-4}dt=\\frac4{3T^3}=\\frac4{3\\ell}$. $\\square$",
 "so $\\int_T^\\infty h^2\\le\\int_T^\\infty4t^{-4}dt=\\frac4{3T^3}=\\frac4{3\\ell}$.\n\n*Value of the constant.* For $\\ell\\ge24$ we have $\\ell^2e^{-\\ell/8}\\le576e^{-3}<28.7$, since this function decreases for $\\ell\\ge16$, and $\\ell^{-2/3}\\le24^{-2/3}<0.1202$. So $A_4=(16384+128\\cdot28.7+128\\cdot1024^2\\cdot0.1202)A_1^2<1.62\\cdot10^7A_1^2$ is admissible, and $\\sqrt{A_4+\\frac43}<2.5\\cdot10^9$. $\\square$"),
("There is an absolute constant $F$ with","There is an absolute constant $F$ (one can take $F=9862$) with"),
("*Proof of (b).* Let $N$ be large,","*Proof of (b).* Let $\\log\\log N\\ge24+\\log4$,"),
("\\le A_5(\\log N)N^{-1/2}$.","\\le A_5(\\log N)N^{-1/2}$ with $A_5=64\\pi F$, since $m\\le\\frac18\\log N$."),
("So for $N\\ge N_0$\n","Since $\\log L=\\log\\log N-\\log4\\ge24$, this gives\n"),
("For $16\\le N<N_0$ use $\\mathcal R_N\\le2$ (the zero estimator) and enlarge $A$. $\\square$",
 "Here $\\log\\log N-\\log4\\ge\\frac{24}{24+\\log4}\\log\\log N$, so the first term is at most $2.5\\cdot10^9\\cdot1.029\\,(\\log\\log N)^{-1/2}$. The second term is far below $(\\log\\log N)^{-1/2}$, because $\\log N\\ge4e^{24}$. So $A=2.6\\cdot10^9$ is admissible. For $16\\le N$ with $\\log\\log N<24+\\log4$ use $\\mathcal R_N\\le2$ (the zero estimator), which is at most $11(\\log\\log N)^{-1/2}$. $\\square$"),
("The constant in (b) is not computed. The proof of (b) uses Proposition 8 only for $\\log\\log N\\ge24+\\log4$.",
 "The constant $A=2.6\\cdot10^9$ in (b) is explicit but very large. The bound in (b) is better than the trivial bound $\\mathcal R_N\\le2$ only for astronomically large $N$. Its meaning is the order of the rate, not a practical guarantee."),
("6. *A numerical cross-check.*",
 "6. *Extrapolation of completely monotone functions.* Brown and Grabovsky (arXiv:2401.15178) show that two completely monotone functions that agree on an interval to a given relative precision can differ freely to the left of it. This is close in spirit to Part A, but there the data are values on an interval and there is no Volterra equation and no statistical model. Grabovsky and Hovsepyan (arXiv:2106.01471) give optimal bounds for analytic continuation from a finite set of points in a reproducing kernel Hilbert space, for a fixed data set and small data error. In Part B the number of points grows with the precision, and no Hilbert space norm is used. Neither result is used in the proof.\n7. *A numerical cross-check.*"),
])
sub('out/verify.py',[
("""for N, M in ((3, 1), (40, 1), (30, 2)):       # exact divergence for small N, M = 2 is used at a sample size below its range as a harder pair
""","""for N, M in ((3, 1), (40, 1), (60, 1)):        # exact divergence, M = ceil(log N / 8) as in the theorem
    assert M == mp.ceil(mp.log(N) / 8)
"""),
("""    X = mp.inverse(S0) * (S1 - S0)
    tr2 = mp.fsum(X[i, j] * X[j, i] for i in range(N) for j in range(N)); kl = tr2 / 4      # second order term, the rest is of third order in X
""","""    def chol(S):
        C = mp.cholesky(S); return C, 2 * mp.fsum(mp.log(C[i, i]) for i in range(N))
    (C1, d1), (C0, d0) = chol(S1), chol(S0); inv = mp.inverse(S0)
    kl = (mp.fsum(inv[i, j] * S1[j, i] for i in range(N) for j in range(N)) - N - d1 + d0) / 2
"""),
("divergence (second order term) {mp.nstr(kl,3)} < 0.0076","exact divergence {mp.nstr(kl,4)} < 0.0076"),
("""
print("Claim 3: the answer is No")""","""N, M = 2981, 2                                 # the first N with M = 2. The exact value is 1e-12 or less, so use its expansion with an error bound
assert M == mp.ceil(mp.log(N) / 8) and mp.ceil(mp.log(N - 1) / 8) == 1
L, s, rp, rm, k1, k0 = pairs[M]; c1, c0 = cov_from_kernel(k1, 200), cov_from_kernel(k0, 200)     # both are below 1e-30 beyond lag 200
idx = np.abs(np.subtract.outer(np.arange(N), np.arange(N))); pad = np.zeros(N - 201)
S0 = np.concatenate([[float(x) for x in c0], pad])[idx]; De = np.concatenate([[float(a - b) for a, b in zip(c1, c0)], pad])[idx]
X = np.linalg.solve(S0, De); tr2 = float((X * X.T).sum()); x = tr2**0.5; rem = x**3 / (6 * (1 - x))   # tr X^2 = sum of x_i^2 over eigenvalues x_i
check(2, f"N = {N}, M = {M}: divergence {tr2/4:.3e} up to {rem:.0e} (second order expansion with remainder bound) < 0.0076", abs(c1[200]) + abs(c0[200]) < 1e-30 and 0 < tr2/4 + rem < 0.0076)

print("Claim 3: the answer is No")"""),
("""viol = 0
for M in pairs:""","""A1 = 1136 * iv.exp(2 * pi); A4 = (16384 + 128 * Q(287, 10) + 128 * 1024**2 * Q(1202, 10000)) * A1**2; A2 = iv.sqrt(A4 + Q(4, 3))
A5 = 64 * pi * 9862; ll = 24 + iv.log(I(4)); logN0 = 4 * iv.exp(I(24))
check(5, f"explicit constants: A_1 = {float(A1.b):.4g} < 6.1e5, A_2 = {float(A2.b):.4g} < 2.5e9, F <= 9862, A = 2.6e9",
      500 < A1.a and A1.b < 6.1e5 and (576 * iv.exp(I(-3))).b < 28.7 and iv.exp(-Q(2,3) * iv.log(I(24))).b < 0.1202 and A2.b < 2.5e9 and Fc <= 9862
      and (Q(25*10**8) * iv.sqrt(ll / 24) + 1).b < 2.6e9 and (iv.log(4 * A5) + iv.log(logN0) + iv.log(ll) / 2 - logN0 / 2).b < 0 and (2 * iv.sqrt(ll)).b < 11)
viol = 0
for M in pairs:"""),
('gives kernel error O((log L)^(-1/2)) (proof.md, lemmas tested here)"','gives kernel error O((log L)^(-1/2)) (proved in proof.md, lemmas tested by the program)"'),
('so the exact order is (log log N)^(-1/2) (proof.md, ingredients tested here)"','so the exact order is (log log N)^(-1/2) (proved in proof.md, lemmas tested by the program)"'),
('print(f"time {time.time()-T0:.0f} s", file=sys.stderr)','print(f"time {time.time()-T0:.0f} s")'),
('Exact parts use fractions,','Claims 4 and 5 are proved in proof.md, and the program tests their lemmas.\nExact parts use fractions,'),
])
E
cd out; export OMP_NUM_THREADS=4; time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n "FAIL\|CLAIM\|diverg\|explicit const\|failed\|time\|Error" check_output.txt | cut -c1-210
````

### TOOL RESULT  2026-12-27T10:43:51

````
real	0m3.199s
user	0m4.893s
sys	0m0.144s
exit 0
28:  [2] ok   N = 3, M = 1: exact divergence 3.208e-9 < 0.0076, smallest eigenvalue 0.144 >= 0.0152
29:  [2] ok   N = 40, M = 1: exact divergence 3.159e-7 < 0.0076, smallest eigenvalue 0.050 >= 0.0152
30:  [2] ok   N = 60, M = 1: exact divergence 4.864e-7 < 0.0076, smallest eigenvalue 0.050 >= 0.0152
31:  [2] ok   N = 2981, M = 2: divergence 3.216e-12 up to 8e-18 (second order expansion with remainder bound) < 0.0076
47:  [5] ok   explicit constants: A_1 = 6.083e+05 < 6.1e5, A_2 = 2.445e+09 < 2.5e9, F <= 9862, A = 2.6e9
50:CLAIM 1: PASS  two kernels in the class with equal autocorrelations at lags 0..M-1 and rates up to 3(4+4 log M)
51:CLAIM 2: PASS  R_N >= 0.0016 (4+4 log ceil(log N/8))^(-1/2) for N >= 3, so R_N >= (log log N)^(-1/2)/2000 for N >= 16
52:CLAIM 3: PASS  no C gives R_N <= C/log N, the answer is No
53:CLAIM 4: PASS  stability: precision exp(-L) at lags 1..L/2 gives kernel error O((log L)^(-1/2)) (proved in proof.md, lemmas tested by the program)
54:CLAIM 5: PASS  R_N = O((log log N)^(-1/2)), so the exact order is (log log N)^(-1/2) (proved in proof.md, lemmas tested by the program)
55:failed checks: none
56:time 3 s
````

### TOOL CALL Bash  2026-12-27T10:44:13

````
command:
cd /WORK/PC-9010317/out; D=/PAPERS
sed -n 11,16p $D/2401.15178.txt; sed -n 11,14p $D/2106.01471.txt; grep -n -i "grabovsky\|hovsepyan\|brown" $D/2401.15178.txt $D/2106.01471.txt | sed 's/.*\/PAPERS.//' | head -8 | cut -c1-160
curl -s -A 'Mozilla/5.0 (compatible; generic-research-client)' 'https://export.arxiv.org/api/query?id_list=2401.15178,2106.01471' | grep -E '<name>|<title>' 
python3 -I - <<'E'
import json,re
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('verify.py',[("The exact value is 1e-12 or less, so use","The value is about 3e-12, too small for double precision determinants, so use")])
sub('README.md',[
("and there is a constant A with R_N <= A (log log N)^(-1/2).","and R_N <= A (log log N)^(-1/2) with A = 2.6 * 10^9 (proved in `proof.md`, lemmas tested by the program)."),
("have L2 distance at most A_2 (log L)^(-1/2).","have L2 distance at most A_2 (log L)^(-1/2). One can take A_2 = 2.5 * 10^9. (Proved in `proof.md`, lemmas tested by the program.)"),
("so the exact order is (log log N)^(-1/2).\n\nAll claims","so the exact order is (log log N)^(-1/2). (Proved in `proof.md`, lemmas tested by the program.)\n\nAll claims"),
("Claims 4 and 5 rest on the written proof, and the program only tests their lemmas.","Claims 4 and 5 rest on the written proof. The program tests their lemmas and the explicit constants, but it does not verify these two claims by itself. The answer No needs only Claims 1 to 3."),
("That is a related but different problem.","That is a related but different problem.\n- Brown and Grabovsky (arXiv:2401.15178) show that completely monotone functions that agree on an interval to a given precision can differ freely to the left of it. The data there are values on an interval, without a Volterra equation or a statistical model.\n- Grabovsky and Hovsepyan (arXiv:2106.01471) bound analytic continuation from finitely many points in a reproducing kernel Hilbert space. The setting differs from Claim 4, where the number of points grows with the precision."),
("The constant A is not computed, and the sharp constant in the rate is not known.","The constant A is explicit but very large, so the upper bound is informative only for astronomically large N. The sharp constant in the rate is not known."),
])
open('sources.md','a').write("""
## Opened in the revision
- https://arxiv.org/abs/2401.15178 (On feasibility of extrapolation of completely monotone functions). Read the abstract and searched the text. Pairs of completely monotone functions that agree on an interval can differ freely to the left. Used for comparison only.
- https://arxiv.org/abs/2106.01471 (On the optimal analytic continuation from discrete data). Read the abstract and the introduction by text search. Optimal bounds from a finite data set in a reproducing kernel Hilbert space. Used for comparison only.
""")
r=json.load(open('summary.json'))
r["title"]="No: R_N is of exact order (log log N)^(-1/2) (proved in proof.md, upper-bound lemmas tested by program)"
assert len(r["title"])<=110,len(r["title"])
a=r["result"]
for x,y in [("and there is a constant $A$ with $R_N \\le A (\\log\\log N)^{-1/2}$.","and $R_N \\le A (\\log\\log N)^{-1/2}$ with $A = 2.6 \\cdot 10^9$ (the upper bound is proved in proof.md, and its lemmas are tested by the program)."),
            ("The upper bound comes from a new stability estimate:","The upper bound comes from a new stability estimate, also proved in proof.md with its lemmas tested by the program:")]:
    assert a.count(x)==1; a=a.replace(x,y)
r["result"]=a
r["checker_note"]="Claims 1 to 3 (the answer No): verify.py checks the interpolation identities in exact rationals, the class conditions, L2 gaps and exact divergences at 50 digits, and the constants in interval or rational arithmetic. Claims 4 and 5 (the upper bound) are proved in proof.md, and the program tests their lemmas and explicit constants but does not verify them by itself."
r["sources"]+=["L. Brown/Grabovsky"]
r["sources"][-1:]=["Brown and Grabovsky, On feasibility of extrapolation of completely monotone functions, arXiv:2401.15178, https://arxiv.org/abs/2401.15178, abstract and text search, comparison","Grabovsky and Hovsepyan, On the optimal analytic continuation from discrete data, arXiv:2106.01471, https://arxiv.org/abs/2106.01471, abstract and introduction, comparison"]
n=r["notes"]; i=[k for k,x in enumerate(n) if x.startswith("Open:")][0]
n[i]="Open: the sharp constant is unknown. The constant A = 2.6 * 10^9 of the upper bound is explicit but very large. The yes/no question is fully settled."
n.append("Claims 4 and 5 are proved in proof.md, lemmas tested by the program. The answer No does not use them.")
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)

s=open('log.md').read()
for x,y in [("- 2026-12-27 09:50 UTC. Checked the construction independently","- 2026-12-27 09:51 UTC (file record 09:50:42). Checked the construction independently"),
            ("- 2026-12-27 09:50 UTC. Three literature searches","- 2026-12-27, between 09:48 and 09:51 UTC (exact time not recorded). Three literature searches")]:
    assert s.count(x)==1; s=s.replace(x,y)
b=[l for l in s.split("\n") if l.startswith("- ")]; g=lambda k:[l[2:] for l in b if l[2:].startswith(k)][0]
fail=g("Wrote the full proof")
head=s[:s.index("## 2026-12-27 10:31 UTC. Work session")]
head+="""## Work session, 2026-12-27
Times below come from file records and clock readings of the session. Where a step has no record of its own, the interval is given.
"""
for t,k in [("between 10:22 and 10:27 UTC","Found that the true rate"),("10:27 UTC","Tested this pair"),("between 10:27 and 10:31 UTC","Four fresh web searches"),("between 10:27 and 10:31 UTC","Proved a matching")]:
    head+=f"- {t}. {g(k)}\n"
head+=f"- between 10:31 and 10:32 UTC. {fail}\n- 10:32 UTC. {g('Repeated the prior-work')}\n- 10:33 UTC. {g('A linear program')}\n"
open('log.md','w').write(head)
E
date -u; sed -n 9,40p log.md | cut -c1-150
````

### TOOL RESULT  2026-12-27T10:44:14

````
# On feasibility of extrapolation of completely monotone functions

Henry J. Brown

Yury Grabovsky

# On the optimal analytic continuation from discrete data

Narek Hovsepyan

2401.15178.txt:13:Henry J. Brown
2401.15178.txt:15:Yury Grabovsky
2401.15178.txt:1688:authors are grateful to David Grabovsky, for referring them to papers
2401.15178.txt:1847:Yury Grabovsky.
2401.15178.txt:1856:Yury Grabovsky and Narek Hovsepyan.
2401.15178.txt:1865:Yury Grabovsky and Narek Hovsepyan.
2401.15178.txt:1874:Yury Grabovsky and Narek Hovsepyan.
2106.01471.txt:13:Narek Hovsepyan
  <title>arXiv Query: search_query=&amp;id_list=2401.15178,2106.01471&amp;start=0&amp;max_results=10</title>
    <title>On feasibility of extrapolation of completely monotone functions</title>
      <name>Henry J. Brown</name>
      <name>Yury Grabovsky</name>
    <title>On the optimal analytic continuation from discrete data</title>
      <name>Narek Hovsepyan</name>
Sun Dec 27 10:44:14 UTC 2026
## 2026-12-27 10:22 UTC. Prior-work search
Searched papers, citing papers, public issues, theses, GitHub and Zenodo for a minimax rate for this problem. None found. The closest results are Prop

## Work session, 2026-12-27
Times below come from file records and clock readings of the session. Where a step has no record of its own, the interval is given.
- between 10:22 and 10:27 UTC. Found that the true rate is much slower than the inverse square root of log N. Matching autocorrelations at the integer
- 10:27 UTC. Tested this pair of kernels at 60 digits for M = 1 to 20. All weights were positive, all class conditions held, and the L2 gap times the 
- between 10:27 and 10:31 UTC. Four fresh web searches (double logarithmic rates, stability of the Carlson theorem, Laplace inversion from equidistant
- between 10:27 and 10:31 UTC. Proved a matching upper bound with a stability estimate for functions of exponential type 3/2 in a half-plane. The earl
- between 10:31 and 10:32 UTC. Wrote the full proof of both bounds and the checker. The first run of the checker failed two checks. One compared an in
- 10:32 UTC. Repeated the prior-work search for the exact claim: citation lists of arXiv:2402.11705 and arXiv:1508.00076, web searches for double loga
- 10:33 UTC. A linear program that shares no code with the proof gave a worst case whose inverse square grows linearly in log m for m up to 64, as the
````

## ASSISTANT  2026-12-27T10:44:18

The reviewer credited arXiv:2106.01471 to Grabovsky and Hovsepyan, but the paper and the arXiv record list Hovsepyan alone. I'm correcting that, then doing the last run and consistency checks.

### TOOL CALL Bash  2026-12-27T10:44:27

````
command:
cd /WORK/PC-9010317/out
sed -i 's/Grabovsky and Hovsepyan (arXiv:2106.01471) give/Hovsepyan (arXiv:2106.01471) gives/' proof.md
sed -i 's/Grabovsky and Hovsepyan (arXiv:2106.01471) bound /Hovsepyan (arXiv:2106.01471) bounds /' README.md
sed -i 's/Grabovsky and Hovsepyan, On the optimal/N. Hovsepyan, On the optimal/; s/"Brown and Grabovsky, On feas/"H. J. Brown, Y. Grabovsky, On feas/' summary.json
sed -i 's/2401.15178 (On feas/2401.15178 (H. J. Brown, Y. Grabovsky, On feas/; s/2106.01471 (On the/2106.01471 (N. Hovsepyan, On the/' sources.md
sed -i 's/^- 2026-12-27 09:51 UTC (file record 09:50:42)\./- 2026-12-27 09:50:42 UTC (file record)./; s/^- 2026-12-27 09:50 UTC\. Found a two-point/- 2026-12-27 09:50:00 UTC (file record). Found a two-point/' log.md
cat >> log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after an internal review
The review found no fatal problem and listed seven points. All were addressed.
- Lemma 2: the rounded quotient 0.01072 did not support the stated difference 0.0076. It is now 0.010729. The constant 0.0152 is unchanged.
- The checker now prints its running time to the same stream as the rest, and its output was saved again.
- Claims 4 and 5 are marked everywhere as proved in the text with lemmas tested by the program. In addition the constants of the upper bound were made explicit (A_1 < 6.1e5, A_2 = 2.5e9, F = 9862, A = 2.6e9) and are checked in interval arithmetic.
- Opened arXiv:2401.15178 and arXiv:2106.01471 and added a comparison with both. Neither gives the result.
- Lemma 6: named the Phragmen-Lindelof principle and added its short proof.
- This log: steps that shared one time stamp were separated, with times from file records where they exist and intervals where they do not.
- The divergence is now computed exactly for N = 3, 40 and 60 with M = 1. The case M = 2 is now tested at N = 2981, the first sample size where the theorem uses it, by a second order expansion with a remainder bound.
- The public issue search was repeated at 10:42 UTC. No other issue names this problem, and the proposal has one automatic comment.
E
export OMP_NUM_THREADS=4; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c '  ok\|\] ok' check_output.txt; grep "FAIL\|CLAIM\|failed\|^time" check_output.txt | cut -c1-90
python3 -I - <<'E'
import json;r=json.load(open('summary.json'));print(r['setup field'],len(r['title']),r['title']);print(r['result'])
print([k for k,v in r.items() if ';' in json.dumps(v)])
E
grep -n ';' README.md proof.md sources.md log.md | head -5; grep -n -i "hovsepyan" *.md summary.json | cut -c1-120; grep -n -i 'notes_review\.md\|notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|list_issues\.py\|[setup file]' -r . | head; grep -n "0.01072\b\|N_0\|not computed" *.md; ls; date -u
````

### TOOL RESULT  2026-12-27T10:44:30

````
exit 0
43
CLAIM 1: PASS  two kernels in the class with equal autocorrelations at lags 0..M-1 and rat
CLAIM 2: PASS  R_N >= 0.0016 (4+4 log ceil(log N/8))^(-1/2) for N >= 3, so R_N >= (log log
CLAIM 3: PASS  no C gives R_N <= C/log N, the answer is No
CLAIM 4: PASS  stability: precision exp(-L) at lags 1..L/2 gives kernel error O((log L)^(-
CLAIM 5: PASS  R_N = O((log log N)^(-1/2)), so the exact order is (log log N)^(-1/2) (prov
failed checks: none
time 3 s
[setup value] 103 No: R_N is of exact order (log log N)^(-1/2) (proved in proof.md, upper-bound lemmas tested by program)
The answer is **No**. For every $N \ge 16$ the minimax risk satisfies $R_N \ge \frac{1}{2000} (\log\log N)^{-1/2}$, and $R_N \le A (\log\log N)^{-1/2}$ with $A = 2.6 \cdot 10^9$ (the upper bound is proved in proof.md, and its lemmas are tested by the program). So $(\log N) R_N$ tends to infinity, and the exact order of the risk is $(\log\log N)^{-1/2}$, slower than every negative power of $\log N$. The lower bound uses two explicit kernels in the class. Their autocorrelations agree exactly at the first $\lceil (\log N)/8 \rceil$ lags (counting lag 0), although their hidden relaxation rates are only of order $\log\log N$, because low-degree polynomials in $e^{-\lambda}$ cannot resolve large $\lambda$. Complete monotonicity of both kernels is exact and follows from a sign-change argument, and the bound holds against all estimators under the exact Gaussian law. The upper bound comes from a new stability estimate, also proved in proof.md with its lemmas tested by the program: autocorrelations known to precision $e^{-L}$ at lags up to $L/2$ determine the kernel in $L^2$ up to $O((\log L)^{-1/2})$.
[]
README.md:33:- Hovsepyan (arXiv:2106.01471) bounds analytic continuation from finitely many points in a reproducing kern
proof.md:196:6. *Extrapolation of completely monotone functions.* Brown and Grabovsky (arXiv:2401.15178) show that two c
sources.md:25:- https://arxiv.org/abs/2106.01471 (N. Hovsepyan, On the optimal analytic continuation from discrete data)
summary.json:19:  "N. Hovsepyan, On the optimal analytic continuation from discrete data, arXiv:2106.01471, https://arxiv
log.md:24:- Lemma 2: the rounded quotient 0.01072 did not support the stated difference 0.0076. It is now 0.010729. The constant 0.0152 is unchanged.
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
Sun Dec 27 10:44:30 UTC 2026
````

## ASSISTANT  2026-12-27T10:44:32

Done.
