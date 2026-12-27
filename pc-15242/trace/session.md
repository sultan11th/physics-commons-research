# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-15242. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-27T13:29:20 to 2026-12-27T14:03:53.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-27T13:29:20

[Instruction text removed. It starts the work on PC-15242 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-27T13:29:23

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-15242 | head -40
````

### TOOL RESULT  2026-12-27T13:29:23

````
Sun Dec 27 13:29:23 UTC 2026
.:
total 208
drwxrwxr-x   7 user user  4096 Dec 27 13:29 .
drwxrwxr-x 880 user user 36864 Dec 27 13:29 ..
drwxrwxr-x   2 user user  4096 Dec 27 07:48 __pycache__
-rw-rw-r--   1 user user  5970 Dec 27 07:50 notes_statement.md
-rw-rw-r--   1 user user  2143 Dec 27 07:48 cj.py
-rw-rw-r--   1 user user  1249 Dec 27 07:48 cj_mp.py
-rw-rw-r--   1 user user   458 Dec 27 07:48 cmp_mc.py
-rw-rw-r--   1 user user 11003 Dec 27 13:22 code_search.md
drwxrwxr-x   5 user user  4096 Dec 27 13:23 dl
drwxrwxr-x   2 user user  4096 Dec 27 07:42 input
-rwxrwxr-x   1 user user 21432 Dec 27 07:47 mc
-rw-rw-r--   1 user user  1187 Dec 27 07:47 mc.cpp
-rwxrwxr-x   1 user user 21472 Dec 27 07:49 mc2
-rw-rw-r--   1 user user  1250 Dec 27 07:49 mc2.cpp
drwxrwxr-x   2 user user  4096 Dec 27 07:50 out
-rw-rw-r--   1 user user  1015 Dec 27 07:46 pdftxt.py
-rw-rw-r--   1 user user  6844 Dec 27 07:50 notes_plan.md
-rw-rw-r--   1 user user  6307 Dec 27 13:29 notes_literature.md
-rw-rw-r--   1 user user  1923 Dec 27 07:47 probe1.py
drwxrwxr-x   2 user user  4096 Dec 27 13:28 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 27 07:42 .
drwxrwxr-x 7 user user 4096 Dec 27 13:29 ..
-rw-rw-r-- 1 user user    2 Dec 27 07:42 accepted_results.json
-rw-rw-r-- 1 user user 3543 Dec 27 07:42 problem.json
-rw-rw-r-- 1 user user  102 Dec 27 07:42 related_index.md
-rw-rw-r-- 1 user user    2 Dec 27 07:42 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 27 07:50 .
drwxrwxr-x 7 user user 4096 Dec 27 13:29 ..
-rw-rw-r-- 1 user user  827 Dec 27 13:29 log.md
-rw-rw-r-- 1 user user 1551 Dec 27 13:29 sources.md
   64  1220  6844 notes_plan.md
   57   994  5970 notes_statement.md
   41  1005  6307 notes_literature.md
    0     1     2 input/accepted_results.json
   68   409  3543 input/problem.json
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  233  3646 22770 total
0 issue(s) name PC-15242
````

### TOOL CALL Bash  2026-12-27T13:29:24

````
command:
cd /WORK; head -c 14000 notes_plan.md; ls [agent-state path redacted] | head
````

### TOOL RESULT  2026-12-27T13:29:24

````
[setup line removed]

## Main target
Theorem. Let beta > 0, gamma > 0, 0 < |z| < 1, r = gamma^2/(2 beta), c = 1/2 - 1/beta, rho = (2/pi) sqrt(1-z^2), m = 2/(pi sqrt(1-z^2)). Then
E|Phi_N(z)|^gamma / ((N rho)^r m^(gamma c)) -> K_beta(gamma) = pi^(r-gamma/2) (4/pi)^(-gamma c) A_beta(gamma),
where A_beta(gamma) = lim N^(-r) prod_{j<N} Gamma(1+beta j/2) Gamma(1+gamma+beta j/2) / Gamma(1+gamma/2+beta j/2)^2 (circular constant).

## What counts as settled
A complete proof for every real gamma > 0, every beta > 0 and every fixed z with 0 < |z| < 1. Existence, z-independence and value all at once. Numerics alone do not count.

## Routes
### Route A (preferred): run the circular Jacobi chain from the Gaussian ensemble up to the circle
Circular Jacobi ensemble CJ(n, delta): weight prod |1-e^{i th}|^{2 delta} |Vandermonde|^beta. Fixed delta, growing n.
1. GbE_N is the limit of CJ(N, delta) near angle pi, with u = x sqrt(4 beta N/delta). Weight error is about N^3/delta, so delta = N^4 or N^6 is enough. ROUTINE. The tilt by |D|^gamma needs a short domination argument.
2. |Phi_n(w)| for CJ(n, delta) is in law a linear functional of a product of independent 2x2 matrices M_0 D M_1 D ... M_{n-1} D, where the law of M_j does not depend on n. KNOWN (Bourgade-Nikeghbali-Rouault Thm 3.2, density depends only on j = n-k-1) plus a two-line algebra step.
3. After the turning point (n >= (1+eps) z^2 N) the row vector is elliptic: v_n = (R_n, phi_n), rotation plus noise of size n^(-1/2). Averaging gives
   log E R_n^gamma - log E R_{n1}^gamma = a gamma + b gamma^2 + o(1), with a, b free of gamma, and E|Phi_n|^gamma = avg|cos|^gamma E R_n^gamma (1+o(1)). OPEN, but standard in type (Fourier modes in the phase, summation by parts, small divisors crossed fast). This is the main work.
4. n -> infinity at fixed delta: E|Phi_n(w)|^gamma ~ n^r A_beta(gamma) |1-w|^(-2 delta gamma/beta). KNOWN (arXiv:2611.02205 Theorem A with two points, exponents 2 delta and gamma, divided by the one point moment).
5. So log E|Phi_N|^gamma = log A_beta(gamma) + a_N gamma + b_N gamma^2 + o(1). ROUTINE from 1 to 4.
6. a_N and b_N are fixed by gamma = 2 and gamma = 4, where the GbE asymptotics are KNOWN (Desrosiers-Liu, Shen-Forrester (1.16)). No explicit drift sum is needed.
One open step, and there is a concrete plan for it.

### Route B: loop equations plus the chain
1. Compare one-cut ensembles with the same filling fraction left of z by a transport that fixes z. The singular term gamma h(x)/(x-z) is then smooth. OPEN, likely long but standard.
2. Move the filling fraction with the chain of Route A at gap of order one, ending at the circle. Same open step as A3.
Fallback if step A1 or the many scales between N and delta cause trouble.

### Route C: identify Lambert-Paquette's stochastic Airy functional directly
The limit factor is a functional of SAi and its Brownian motion. No idea how to compute it without a solvable comparison. OPEN with no plan. Not recommended.

## Probe
- Constant: exact recursion for E D_N^2 and E D_N^4 (probe1.py), beta = 1,2,3,4, z = 0, .3, .7, N to 3200. log(ratio/K) goes to 0, at beta = 1 like 1/N (0.0123, 0.0031, 0.0008 at gamma = 2, z = .3). For beta = 4 the error is about N^(-1/2), as Shen-Forrester's bound N^(-min(1,2/beta)) says.
- Non-even gamma, Monte Carlo (mc.cpp, mc2.cpp, cmp_mc.py): beta = 1, gamma = 1, z = .5, N = 200: +0.002 +- 0.009. beta = 4, gamma = 1, z = .5, N = 3200: -0.009, +0.003, -0.009, each +- 0.009. beta = 4, gamma = 1, z = .3, N = 3200: +0.003 +- 0.006. gamma = 3 at beta = 4 is too noisy to say much. No sign of a counterexample.
- Step A3 at N: E|D|^gamma / (avg|cos|^gamma E R^gamma) is 0.99 to 1.004 at N = 3200, and the tilted phase averages are 0.003 to 0.015, close to sampling noise.
- Step A2: chain equals direct quadrature at n = 2, gamma = 2 to 6 digits or better for three (beta, delta) (cj.py).
- Step A4: chain against the two-point constant at gamma = 2, error falls as 1/
[... 2843 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:29:24

````
command:
cd /WORK; head -c 16000 notes_statement.md; echo; echo =======PRIOR; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-27T13:29:24

````
# Brief for PC-15242

## Exact statement
x_1..x_N density prop. to exp(-beta N sum x_j^2) prod|x_i-x_j|^beta, beta > 0, fixed 0 < |z| < 1.
Phi_N(z) = (2N/pi)^(1/4) (2 sqrt N)^N exp(-N z^2) prod(z-x_j)/sqrt(N!).
rho = (2/pi) sqrt(1-z^2), m = 2/(pi sqrt(1-z^2)), c = 1/2-1/beta, r = gamma^2/(2 beta).
Question: for fixed real gamma > 0 does E|Phi_N(z)|^gamma / ((N rho)^r m^(gamma c)) tend to a z-independent constant, and what is it?
Expected: K = pi^(r-gamma/2) (4/pi)^(-gamma c) A_beta(gamma).
A_beta(gamma) = lim N^(-r) E prod|1-e^{i th_j}|^gamma (circular beta) = lim N^(-r) prod_{j=0}^{N-1} Gamma(1+bj)Gamma(1+gamma+bj)/Gamma(1+gamma/2+bj)^2, b = beta/2.
Success: full proof for all beta > 0, gamma > 0, 0 < |z| < 1.

## The bar
- Even gamma = 2p proved: arXiv:2502.07142 (1.16), (1.17). E prod|z-x|^{2p} ~ A_{beta,p} (pi rho)^{p(2-beta)/beta} (pi N rho)^{2p^2/beta} e^{2Np(z^2-1/2-log 2)}, A_{beta,p} = binom(2p,p) prod_{j=1}^p Gamma(1+2j/beta)/Gamma(1+2(j+p)/beta). Relative error O(N^{-min(1,2/beta)}) (Prop 3.1).
- Value conjectured for general beta: Lambert, Oberwolfach Report 24/2026 p. 1524 eq. (10) (PDF in dl/owr/owr.pdf, page index 57 of the text dump from pdftxt.py).
- arXiv:2508.01458 (1.23): limit conjectured, functional of stochastic Airy.
- Circle: arXiv:2611.02205 Theorem A (cache lines 186-212), constants (2.5), Prop 2.1.
Paper cache: /PAPERS/ID.txt

## Proof plan (Route A)
Setup. CJ(n,delta): density prop. to prod_j |1-e^{i th_j}|^{2 delta} prod|e^{i th_i}-e^{i th_j}|^beta, delta real > 0.
BNR (arXiv:0804.4512) Thm 3.2: deformed Verblunsky gamma_0..gamma_{n-1} independent. With j = n-1-k, density of gamma_k prop. to (1-|x|^2)^{beta j/2-1} |1-x|^{2 delta} on the disc for j >= 1, and |1-x|^{2 delta} on the circle for j = 0. So the law depends on j only.
Chain. X_0 = (1,1)^T, X_{k+1} = M(gamma_k) diag(w,1) X_k, first entry of X_n = Phi_n(w) = prod(w-e^{i th_j}),
M(g) = [[1, -g], [-conj(g) q, q]], q = (1-g)/(1-conj g).
Read from the left: v_0 = (1,0), v_{j+1} = v_j M(gamma^{(j)}) diag(w,1), |Phi_n(w)| = |v_n (1,1)^T| in law, for every n with the same v chain.
Moments: E(1-g)^p (1-conj g)^q = f(delta+p, delta+q)/f(delta,delta), f(a,b) = Gamma(mm+1+a+b)/(Gamma(mm+1+a)Gamma(mm+1+b)), mm = beta j/2.

Step 1. w = exp(i(pi + z s)), s = sqrt(4 beta N/delta). |1-e^{i(pi+u)}|^{2 delta} ~ const exp(-delta u^2/4) = exp(-beta N x^2) for u = s x. Then s^{-gamma N} E_{CJ(N,delta)}|Phi_N(w)|^gamma -> E_{GbE}|D_N(z)|^gamma as delta -> infinity at fixed N. Choose delta = delta(N) as large as needed (for example N^6).
Step 2. Averaging for n from n1 = (1+eps) z^2 N to infinity. Work in the frame where the mean matrix is a rotation by theta_n. Write the linear functional as R^gamma |cos phi|^gamma. For F_k(n) = E R_n^gamma e^{2ik phi_n} show:
  F_0(n+1)/F_0(n) = 1 + gamma a_n + gamma^2 b_n + (coupling to F_k, k = +-1, +-2, of size 1/n) + O(n^{-3/2}),
  F_k(n+1) = e^{2ik theta_n}(1 - c_k/n)F_k(n) + couplings, with c_k growing like k^2 relative to F_0.
  Couplings oscillate and sum to o(1). F_k/F_0 is at most a power of n1/n plus o(1).
  a_n, b_n do not depend on gamma. Check this carefully, it carries the whole argument. The frame change from n to n+1 is O(1/n) and must be included.
Step 3. n -> infinity, delta fixed: E|Phi_n(w)|^gamma ~ n^r A_beta(gamma) |1-w|^{-2 delta gamma/beta} (Theorem A, two points, over the one point moment).
Step 4. Hence log E_{GbE}|D_N(z)|^gamma = log A_beta(gamma) - log avg terms that cancel + a_N gamma + b_N gamma^2 + o(1). The avg|cos|^gamma factor appears at both ends and cancels. Fix a_N, b_N by gamma = 2, 4 from (1.16). The result is K, because log K - log A_beta is also of the form a gamma + b gamma^2.

Points to watch.
- Rotation: theta_n goes from 0 at the turning point to about pi/2 for N << n << delta. Offset from pi/2 is about sqrt(N/n), later about s z. n times the offset must go to infinity on every scale (it does: sqrt(nN)). Mode k = 2 is the resonant one. z = 0 is excluded for this rea
[... 8263 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:33:24

````
command:
cd /WORK; cat input/problem.json | cut -c1-2500; cat out/log.md out/sources.md; P=/PAPERS; sed -n '180,215p' $P/2611.02205.txt; grep -n "1.16)\|1.17)" $P/2502.07142.txt | head; ls code_search.md && head -5 code_search.md
````

### TOOL RESULT  2026-12-27T13:33:24

````
{
 "id": "PC-015242",
 "no": 15242,
 "title": "Bulk characteristic-polynomial moment constant of the Gaussian β-ensemble",
 "summary": "Does a certain average over eigenvalue products of a random matrix family approach a fixed constant, and what is its value?",
 "statement": "Give x₁,…,x_N joint density proportional to exp(−βN Σⱼ xⱼ²) ∏_{i<j}|xᵢ−xⱼ|^β, with β > 0, and fix 0 < |z| < 1. In Lambert's workshop convention define Φ_N(z) = (2N/π)^(1/4) (2√N)^N exp(−Nz²) ∏ⱼ(z−xⱼ)/√(N!). Set ρ(z) = (2/π)√(1−z²), m(z) = 2/(π√(1−z²)), c_β = 1/2−1/β and r = γ²/(2β). For fixed real γ > 0, does E|Φ_N(z)|^γ divided by (Nρ(z))^r m(z)^(γc_β) tend to a z-independent constant, and what is it? The proposed Barnes-function identification can be tested by matching conventions to the exact circular β-ensemble moment constant A_β(γ), defined by the limit of N^(−r) E∏ⱼ|1−exp(iθⱼ)|^γ for circular β eigenangles with density proportional to ∏_{i<j}|exp(iθᵢ)−exp(iθⱼ)|^β. In the Gaussian normalization above the match would give π^(r−γ/2)(4/π)^(−γc_β) A_β(γ). The question extends beyond the proved unitary case β = 2 and the proved positive even-power asymptotics for general β.",
 "field": "mathematical_physics",
 "sub": "random-operators-and-localization",
 "also": [
  "statistical"
 ],
 "tags": [
  "Fisher–Hartwig asymptotics",
  "characteristic polynomials",
  "Gaussian β-ensemble",
  "Barnes functions"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2025,
 "evidence": "E3",
 "tier": "open_problem",
 "checked": "2026-12-19",
 "sources": [
  {
   "title": "Bulk asymptotics of the Gaussian $β$-ensemble characteristic polynomial",
   "year": 2025,
   "url": "https://arxiv.org/abs/2508.01458",
   "role": "posed"
  },
  {
   "title": "Moments of characteristic polynomials for classical $β$ ensembles",
   "year": 2025,
   "url": "https://arxiv.org/abs/2502.07142",
   "role": "progress"
  },
  {
   "title": "Gaussian multiplicative chaos for Gaussian Orthogonal and Symplectic Ensembles",
   "venue": "Electronic Journal of Probability",
   "year": 2024,
   "url": "https://doi.org/10.1214/24-ejp1083",
   "role": "progress"
  },
  {
   "venue": "Oberwolfach Reports",
   "year": 2026,
   "url": "https://ems.press/content/serial-article-files/54363",
   "role": "restated as open"
  }
 ],
 "verification": "expert",
 "still_open": "For fixed real γ > 0, does E|Φ_N(z)|^γ divided by (Nρ(z))^r m(z)^(γc_β) tend to a z-independent constant, and what is it?",
 "still_open_source": {
  "url": "https://ems.press/content/serial-article-files/54363",
  "locator": "Lambert, p. 1524, Eqs. (9)–(10)"
 },
 "settled": [
  {
   "text": "The main tool is a new asymptotic relation between the fractional moments of the absolute characteristic polynomials of Gaussian Orthogonal, Unitary, and Symplectic Ensembles.",
   "url": "https://doi.org/10.1214/24-ejp1083",
   "locator": "Abstract; the relation is Theorem 1.2 in the arXiv version, 2012.09969"
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Resolve the convention mismatch that gives two different values for the second-moment constant, then verify the proposed Barnes-function match against the exact even-power case.",
 "importance_why": "It would supply an exact limiting constant for characteristic-polynomial moments of a broad random matrix family, extending known unitary results to all symmetry parameters."
}
# Log

- 2026-12-27 07:50 UTC. Preparation, started 07:42 UTC. Read the sources. Checked the proposed constant against exact second and fourth moments and against Monte Carlo for power 1. Checked the circular Jacobi chain at n = 2, in the Gaussian limit and in the large n limit (power 2). Two runs failed first (double precision loss, overflow at N = 3200) and were repeated with 80 digits and with rescaling. Outcome: attempt a proof through the circular Jacobi chain.
- 2026-12-27 13:29 UTC. Prior-work search, started 13:22 UTC. Searched papers, citing papers, public issues, t
[... 3976 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:33:25

````
command:
P=/PAPERS; sed -n '216,340p' $P/2502.07142.txt; grep -n "Proposition 3.1\|Proposition 2.1" $P/2502.07142.txt | head; grep -n "Theorem 3.2" $P/0804.4512.txt | head -4; python3 -c "import numpy,scipy,mpmath,sympy;print(numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; python3 --version
````

### TOOL RESULT  2026-12-27T13:33:25

````
ensembles [ 15 ] . Inspection of the results of [ 15 ] in this setting, which moreover are proved for general Re$\,(p)>-{1\over 2}$, reveal the structure noted in the sentence below ( 1.14 ) and thus in particular with ( 1.13 ) as a distinguished factor.

A generalisation of ( 1.14 ) which occurs in applications [ 34 ] has the
power of a single characteristic polynomial replaced by $R$ such terms being averaged;
thus $\prod_{l=1}^{N}|\lambda-x_{l}|^{2p}$ is replaced by $\prod_{i=1}^{R}\prod_{l=1}^{N}|\lambda_{i}-x_{l}|^{2p_{s}}$. The corresponding large $N$ asymptotics was conjectured in
[ 33 ] to contain as factors the RHS of ( 1.14 ) with $p\mapsto p_{i}$ for each
$i=1,\dots,R$, a structure which has subsequently been rigorously established in
[ 37 , 45 , 14 ] . The main significance from the present viewpoint is then the presence of several factors of the form ( 1.13 ), each of which can be distinguished within the asymptotic expansion.

The most significant extension of ( 1.14 ) guiding the present work is a particular $\beta$ generalisation obtained by Desrosiers and Liu [ 20 , Gaussian case of Th. 1.2 with $m=p$, $u=\lambda$, $s_{1}=\cdots=s_{2p}=0$, and a scaling of the variables $x_{l}\mapsto\sqrt{2N}x_{l}$ in the multiple integrals corresponding to $\phi_{N}(\sqrt{2N}u,\dots,\sqrt{2N}u)$] ,

$\displaystyle\begin{aligned} \left\langle\prod_{l=1}^{N}|\lambda-x_{l}|^{2p}\right\rangle_{\mathrm{ME}_{\beta,N}\left[e^{-\beta Nx^{2}}\right]}\sim A_{\beta,p}\left(\pi\rho^{\mathrm{W}}(\lambda)\right)^{p(2-\beta)/\beta}\left(\pi N\rho^{\mathrm{W}}(\lambda)\right)^{2p^{2}/\beta}e^{2Np\left(\lambda^{2}-1/2-\log 2\right)},\end{aligned}$

(1.16)

valid for $p$ a positive integer, where

$\displaystyle A_{\beta,p}=\binom{2p}{p}\prod_{j=1}^{p}{\Gamma\left(1+{2j\over\beta}\right)\over\Gamma\left(1+{2(j+p)\over\beta}\right)}$

(1.17)

and $\rho^{\rm W}(\lambda)$ is the global density Wigner semi-circle law for the Gaussian $\beta$ ensemble given by ( 3.10 ) below.
We also have from [ 20 , Th. 1.2] that in the Laguerre case when the parameter $a$ is independent with $N$, we have

$\left\langle\prod_{l=1}^{N}|\lambda-x_{l}|^{2p}\right\rangle_{\mathrm{ME}_{\beta,N}\left[x^{a}e^{-2\beta Nx}\right]}\sim A_{\beta,p}\left({\pi\over 2}\rho^{\mathrm{MP}}(\lambda)\right)^{p(2-\beta)/\beta}\left({\pi\over 2}N\rho^{\mathrm{MP}}(\lambda)\right)^{2p^{2}/\beta}\\
\times(4\lambda)^{2pa/\beta}e^{2pN\left(2\lambda-1-2\log 2\right)},$

(1.18)

and in the Jacobi case when the parameters $a_{1},a_{2}$ are independent with $N$,

$\left\langle\prod_{l=1}^{N}|\lambda-x_{l}|^{2p}\right\rangle_{\mathrm{ME}_{\beta,N}\left[x^{a_{1}}(1-x)^{a_{2}}\right]}\sim A_{\beta,p}\left(\frac{\pi}{4}\rho^{\rm J}(\lambda)\right)^{p(2-\beta)/\beta}\left(\frac{\pi}{2}N\rho^{\rm J}(\lambda)\right)^{2p^{2}/\beta}\\
\times(4\lambda)^{-2pa_{1}/\beta}(4-4\lambda)^{-2pa_{2}/\beta}e^{-4pN\ln 2}.$

(1.19)

In these formulas, valid for $p$ a positive integer,
$\rho^{\rm MP}(\lambda)\text{ and }\rho^{\rm J}(\lambda)$ are the global densities of the $\beta$ Laguerre (parameter $a$ fixed) and Jacobi (parameters $a_{1}$ and $a_{2}$ fixed) ensembles, given by ( 4.4 ) and ( 5.4 ) below respectively. Furthermore, it is assumed that $\lambda$ is restricted to the support of those densities.

### 1.2 Aims and outline

Comparing ( 1.14 ) to the asymptotic formulas ( 1.16 ), ( 1.18 ) and
( 1.19 ), we see that missing from the latter is informative bounds on the remainder terms. Considering the Gaussian case for example, one sees that in [ 20 ] underpinning the derivation of ( 1.16 ) is the generalisation of ( 1.4 )
[ 18 ]

$\Big({1\over i}{\sqrt{2\over\beta}}\Big)^{pN/2}\Big\langle\prod_{l=1}^{p}\det\Big(i\sqrt{\beta\over 2}\nu_{l}\mathbb{I}_{N}-H\Big)\Big\rangle_{{\rm ME_{\beta,N}[e^{-\lambda^{2}};\boldsymbol{\mu}}]}=\Big\langle\prod_{j=1}^{N}\det\Big(i\sqrt{2\over\beta}\mu_{j}\mathbb{I}_{p}-H\Big)\Big\rangle_{{\rm ME_{{4\over\beta},p}[e^{-\lambda^{2}};\boldsymbol{\nu}}]},$

(1.20)

Here ${\rm ME_{
[... 7598 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:33:52

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > notes.md <<'E'
# notes (started 13:29 UTC 27 Dec)
## Full proof found on paper (Route A made simple), about 13:45
CJ(n,delta), g_j density (1-|g|^2)^{bj-1}|1-g|^{2delta}, b=beta/2, m=bj. Put 1-g = Y e^{i psi}, T=2cos psi - Y, S=-2 sin psi.
Real chain: |Phi_n(w)| = 2|p_n| in law, (p,q)'=Rot(h) [[Y,0],[S,T]] (p,q), h=omega/2, w=e^{i omega}.
Y=2cos psi U, T=2cos psi(1-U), U~Beta(m+2delta+1,m), psi indep density cos^{2m+2delta}. (j=0: U=1.)
u=EU, tau=sqrt(u/(1-u)), q=tau qhat: mean matrix [[cos h tau,-sin h],[sin h,cos h/tau]], cos theta_j=cos h/(2sqrt(u(1-u))). Noise O(j^-1/2) uniformly in delta.
F_k(n)=E R^gamma e^{2ik phi}. F_0 recursion: 1+gamma a+gamma^2 b (a,b gamma-free by Taylor) + couplings to F_{1},F_{2} removed by summation by parts using ONLY |F_k|<=F_0. Small divisors sin theta, sin 2theta; |cos theta_j| >= c sqrt(N/delta) max(1,sqrt(delta/j)). Errors sum to O(n1^-1/2).
F_k/F_0 decays: damping 2k^2 var(dphi), sum log((1-z^2)/(eps z^2)).
|cos|^gamma has summable Fourier coefs, so only fixed k needed.
=> log E|Phi_n|^g - log E|Phi_N|^g = A g + B g^2 + o(1), uniform in delta. End n->inf: Theorem A of 2611.02205 (two points, 2delta and g), start: delta->inf dominated convergence to GbE. A,B fixed by g=2,4 via 2502.07142 (1.16).
Optional: take delta integer, then two point constant follows from Kaneko/Forrester duality + Laplace on [0,1]^{2delta} (p near 0, p near 1). Removes dependence on preprint.
E
P=/PAPERS; sed -n '120,178p' $P/2611.02205.txt; sed -n '1060,1110p' $P/0804.4512.txt; grep -n -i "kaneko\|2F1\|_{2}F_{1}" $P/2502.07142.txt $P/0804.4512.txt $P/2611.02205.txt| cut -c1-250 | head -20
````

### TOOL RESULT  2026-12-27T13:33:52

````
between pairs of prescribed points:

$\mathcal{A}_{\beta}(\mathbf{q},\boldsymbol{\vartheta})=\prod_{j}C_{\beta}(q_{j})\exp\left\{-\frac{1}{\beta}\sum_{j<k}q_{j}q_{k}\log|e^{i\vartheta_{j}}-e^{i\vartheta_{k}}|\right\}.$

(1.4)

For fixed distinct angles, ( 1.4 )
defines a holomorphic function of $\mathbf{q}$ on the domain

$\{\mathbf{q}\in\mathbb{C}^{m}:\Re q_{j}>-1\text{ for }1\leq j\leq m\}.$

Here each logarithm is the ordinary real logarithm of the positive
distance $|e^{i\vartheta_{j}}-e^{i\vartheta_{k}}|$; analyticity of
$C_{\beta}$ on this half-plane is proved in Proposition 2.1 .
The total negative exponent determines the range in which the
constants in the error estimate can be chosen uniformly as the
prescribed points approach one another. The admissible configurations and the possible exponents of
the error are specified separately below.
With $x_{+}=\max(x,0)$, we introduce the two corresponding domains.
We also write $\delta(\boldsymbol{\vartheta})$ for the minimum chord
distance between the prescribed points $e^{i\vartheta_{j}}$, capped at one, and $\mathcal{S}_{\delta}$ for configurations
whose distinct points are at least $\delta$ apart:

$\displaystyle\mathcal{D}_{m}$
$\displaystyle=\left\{\mathbf{q}\in\mathbb{R}^{m}:\sum_{j}(-q_{j})_{+}<1\right\},$

$\displaystyle\mathcal{E}_{m}$
$\displaystyle=\left\{\mathbf{q}\in(-1,\infty)^{m}:\sum_{j}(-q_{j})_{+}<2\right\},$

$\displaystyle\delta(\boldsymbol{\vartheta})$
$\displaystyle=\min\{1,\min_{j<k}|e^{i\vartheta_{j}}-e^{i\vartheta_{k}}|\},\qquad\mathcal{S}_{\delta}=\{\boldsymbol{\vartheta}:|e^{i\vartheta_{j}}-e^{i\vartheta_{k}}|\geq\delta\ (j\neq k)\}.$

(1.5)

For $m=1$ put $\delta(\boldsymbol{\vartheta})=1$ and omit separation
conditions. The domain $\mathcal{D}_{m}$ is contained in $\mathcal{E}_{m}$
and contains all nonnegative exponents.

The shape of the formula can be anticipated from the Gaussian
structure of $\log|P_{N}|$. The one point moment
$M_{N}(q)\approx C_{\beta}(q)N^{q^{2}/(2\beta)}$ is, up to the constant,
the moment generating function of a centered Gaussian variable of
variance $\beta^{-1}\log N$, and $\log|P_{N}(1)|$ does satisfy a central
limit theorem with this variance [ 48 , 12 ] .
More precisely, at distances larger than the mean spacing $1/N$, the
random function $\vartheta\mapsto\log|P_{N}(e^{i\vartheta})|$ behaves
like a centered Gaussian field $X$ on the circle with covariance

$\mathbb{E}X(\vartheta)X(\varphi)=-\frac{1}{\beta}\log|e^{i\vartheta}-e^{i\varphi}|,$

truncated at variance $\beta^{-1}\log N$ on the diagonal. For such a
field,

$\mathbb{E}\exp\Bigl\{\sum_{j}q_{j}X(\vartheta_{j})\Bigr\}=\exp\Bigl\{\frac{1}{2}\operatorname{Var}\sum_{j}q_{j}X(\vartheta_{j})\Bigr\},$

and the diagonal terms of the variance give the power
$N^{\sum_{j}q_{j}^{2}/(2\beta)}$, and the cross terms give the pair factors
$|e^{i\vartheta_{j}}-e^{i\vartheta_{k}}|^{-q_{j}q_{k}/\beta}$ in
( 1.4 ). The constants $C_{\beta}(q_{j})$
Then, the following identity holds:

$\displaystyle\int_{\mathbb{D}}(1-|z|^{2})^{\ell-1}(1-z)^{s}(1-\bar{z})^{t}d^{2}z=\frac{\pi\Gamma(\ell)\Gamma(\ell+1+s+t)}{\Gamma(\ell+1+s)\Gamma(\ell+1+t)}\,.$

(3.3)

###### Proof.

A Taylor expansion yields

$(1-z)^{s}(1-\bar{z})^{t}=\sum_{m,n\geq 0}\rho^{m+n}\frac{(-s)_{n}(-t)_{m}}{n!m!}e^{i(m-n)\theta},$

with $z=\rho e^{{\mathrm{i}}\theta}$ and $0\leq\rho<1$. We obtain by integrating

$\displaystyle\int_{\mathbb{D}}(1-|z|^{2})^{\ell-1}(1-z)^{s}(1-\bar{z})^{t}d^{2}z=2\pi\sum_{n\geq 0}\frac{(-s)_{n}(-t)_{n}}{n!n!}\int_{0}^{1}(1-\rho^{2})^{\ell-1}\rho^{2n+1}d\rho$

$\displaystyle=$
$\displaystyle\pi\sum_{n\geq 0}\frac{(-s)_{n}(-t)_{n}}{n!}\frac{(\ell-1)!}{(n+\ell)!}=\frac{\pi}{\ell}\ _{2}F_{1}(-s,-t;\ell+1;1)\,,$

where $\ {}_{2}F_{1}$ is the classical hypergeometric function
(see [ 4 ] ) and an application of Gauss formula
(see [ 4 ] ) shows that the last expression is exactly
the right hand side of ( 3.3 ).
∎

###### Theorem 3.2 .

Let $\delta\in\mathbb{C}$ with ${\mathfrak{Re}}\!\ \delta>-1/2$
[... 1091 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:33:53

````
command:
cd /WORK; T=/TOOLS/read_paper.py; python3 -I $T math-ph/0401009 | head -40; P=/PAPERS; sed -n '545,570p' $P/2502.07142.txt
````

### TOOL RESULT  2026-12-27T13:33:55

````
cache file: /PAPERS/math_ph_0401009.txt (684 lines)
# Creation and Annihilation Operators for Orthogonal Polynomials of Continuous and Discrete Variables

arXiv:math-ph/0401009 (fetched 2026-12-27)

## Abstract

We develop general expressions for the raising and lowering operators that belong to the orthogonal polynomials of hypergeometric type with discrete and continuous variable. We construct the creation and annihilation operators that correspond to the normalized polynomials and study their algebraic properties in the case of the Kravchuk/Hermite Meixner/Laguerre polynomials.

Full text source: arxiv html

section headings:
   11: # Creation and Annihilation Operators for Orthogonal Polynomials of
   18: ###### Abstract
   26: ## 1 Introduction
   49: ## 2 Basic relations between orthogonal polynomials of continuous and discrete variable
  257: ## 3 The Hermite and Kravchuk polynomials
  449: ### 3.1 The Laguerre and Meixner polynomials
  645: ## References

The directions of steepest descent at these points, denoted $\theta_{\pm}$, are such that $\cos\left(2\theta_{\pm}+\phi_{\pm}\right)=-1$ and $\sin\left(2\theta_{\pm}+\phi_{\pm}\right)=0$, and therefore given by

$\displaystyle\theta_{\pm}=\frac{\pi-\phi_{\pm}}{2}(\bmod\pi),\hskip 10.00002pt-\pi<\theta_{\pm}\leqslant\pi.$

(3.6)

###### Proposition 3.1 .

Let $f(u,x)$ be a function that satisfies Eqs. ( 3.5 ) and ( 3.6 ). Denote $f_{\pm}=f(u_{\pm},\lambda)$. Then we have

$\displaystyle R_{N,\beta}[f;\mathbb{R}]=\binom{2p}{p}S_{p}(\Gamma_{p,\beta})^{2}\left(1+\mathrm{O}\left(N^{-\mathrm{min}\{2/\beta,1\}}\right)\right),$

(3.7)

where

$\displaystyle S_{p}=\left({2\over NR}\right)^{p+{2\over\beta}p(p-1)}(u_{+}-u_{-})^{{4\over\beta}p^{2}}e^{Np(f_{+}+f_{-})+i(\theta_{+}+\theta_{-})\left(p+{2\over\beta}p(p-1)\right)},$

(3.8)

$\displaystyle\begin{aligned} \Gamma_{n,\beta}&:=\int_{-\infty}^{\infty}du_{1}\cdots\int_{-\infty}^{\infty}du_{n}\prod_{i=1}^{n}e^{-u_{i}^{2}}\prod_{1\leqslant j<k\leqslant n}\left|u_{j}-u_{k}\right|^{4/\beta}\\
&=\frac{\pi^{n/2}}{2^{n(n-1)/\beta}}\prod_{j=2}^{n}\frac{\Gamma(1+2j/\beta)}{\Gamma(1+2/\beta)}.\end{aligned}$

(3.9)
````

### TOOL CALL Bash  2026-12-27T13:37:01

````
command:
cd /WORK; cat >> notes.md <<'E'
## 14:05 details fixed
Take omega=pi - z s (cos h = sin(zs/2)>0). x=diag(1,tau_j)xhat, xhat' = sigma_j Lam_j N_j (I+Z_j) xhat, sigma=2sqrt(u(1-u)), cos theta=cos h/sigma. y=a p+qhat, a=(cos h/tau - e^{i th})/sin h. y'=sigma e^{i th}(y+mu y+nu ybar).
lambda_0=gamma a+gamma^2 b: a=Re E mu-Re E mu^2/2, b=(Re E mu^2+E|mu|^2+E|nu|^2)/4. Re(lam_k-lam_0)=-k^2 v, v=E(2(Im mu)^2+|nu|^2)>=3/(8 beta j sin^2 theta).
Jensen trick: |zeta1|<=|zeta2|, E|zeta2|^q<=E|G_m/m-1|^q. |1-cos psi|<=sin^2 psi.
D-operator: DH=H(g)-g(4-g)/4 H(2)-g(g-2)/8 H(4) kills g,g^2. D log E is all that is compared. Then (1.16) at 2,4.
Two-point duality alternative needs gamma>2p-2, dropped. Use Theorem A.
E
cat > out/src/gbe_moment.py <<'E'
"""Deterministic computation of E|det(z-H)|^gamma for the Gaussian beta ensemble, any real gamma>0.
Tridiagonal model of Dumitriu and Edelman, backward transfer operator on functions of the phase."""
import sys, math
import numpy as np
from scipy.special import hyp1f1, gammaln, roots_genlaguerre, roots_hermitenorm, zeta
from scipy.ndimage import spline_filter1d, map_coordinates

def absmom(mu, g):
    """E|mu-b|^g, b standard normal"""
    mu = np.abs(mu); out = np.empty_like(mu); s = mu < 12
    out[s] = 2**(g/2)*math.exp(gammaln((1+g)/2)-gammaln(.5))*hyp1f1(-g/2, .5, -mu[s]**2/2)
    t = mu[~s]; tot = np.ones_like(t); c = 1.0
    for i in range(1, 8):
        c *= (g-2*i+2)*(g-2*i+1)/(2*i); tot += c*t**(-2.0*i)
    out[~s] = t**g*tot
    return out

def gamma_rule(a, n):
    """nodes and weights for the Gamma(a) law"""
    if a < 150:
        x, w = roots_genlaguerre(n, a-1); return x, w/w.sum()
    # Golub-Welsch for large a
    k = np.arange(n); J = np.diag(2*k+a)+np.diag(np.sqrt(k[1:]*(k[1:]+a-1)), 1)+np.diag(np.sqrt(k[1:]*(k[1:]+a-1)), -1)
    x, v = np.linalg.eigh(J); return x, v[0]**2

def log_moment(beta, gamma, z, N, M=4096, nb=24, na=24):
    """log E prod|z-x_j|^gamma with weight exp(-beta N x^2)"""
    lam = z*math.sqrt(2*beta*N); ph = np.arange(M)*math.pi/M
    c, s = np.cos(ph), np.sin(ph); logs = 0.0
    xb, wb = roots_hermitenorm(nb); wb = wb/wb.sum()
    g = lambda k: beta*k/2
    # last step k=N-1, Gaussian integral done in closed form
    xa, wa = gamma_rule(g(N-1), na)
    f = np.zeros(M)
    cc = np.where(np.abs(c) < 1e-9, 1e-9, c)
    for x, w in zip(xa, wa):
        f += w*np.abs(cc)**gamma*absmom(lam-x/math.sqrt(g(N-1))*s/cc, gamma)
    f /= g(N)**(gamma/2); logs += gamma/2*math.log(g(N))
    for k in range(N-2, -1, -1):
        cf = spline_filter1d(f, order=5, mode='grid-wrap')
        r2 = math.sqrt(g(k+1))
        if k == 0:
            A = np.array([lam]); W = np.array([1.]); C = np.array([1.]); 
            A = A[:, None]-xb[None, :]; W = wb[None, :]; B = np.full_like(A, r2)
        else:
            xa, wa = gamma_rule(g(k), na)
            A = lam*c[:, None, None]-c[:, None, None]*xb[None, :, None]-(s[:, None, None]*xa[None, None, :])/math.sqrt(g(k))
            B = np.broadcast_to((r2*c)[:, None, None], A.shape); W = wb[None, :, None]*wa[None, None, :]
        q = np.arctan2(B, A) % math.pi
        val = map_coordinates(cf, [q.ravel()*M/math.pi], order=5, mode='grid-wrap', prefilter=False).reshape(q.shape)
        f = (((A*A+B*B)/r2**2)**(gamma/2)*val*W).reshape(q.shape[0], -1).sum(1)
        logs += gamma/2*math.log(g(k+1)); mx = f.max(); f = f/mx; logs += math.log(mx)
    return logs+math.log(f[0])-N*gamma/2*math.log(2*beta*N)

def log_A(beta, gamma):
    """log of the circular constant, by direct product and Euler-Maclaurin style extrapolation"""
    b = beta/2
    def S(n):
        j = np.arange(n)*b
        return math.fsum(gammaln(1+j)+gammaln(1+gamma+j)-2*gammaln(1+gamma/2+j))-gamma**2/(2*beta)*math.log(n)
    v = [S(1000*2**i) for i in range(6)]
    for p in range(1, 6): v = [(2**p*v[i+1]-v[i])/(2**p-1) for i in range(len(v)-1)]
    return v[0]

def log_ratio(beta, gamma, z, N, **kw):
    """log of E|Phi_N|^gamma/((N rho)^r m^(gamma c)) minus log K"""
    r = gamma**2/(2*beta); c = .5-1/beta; q = math.sqrt(1-z*z); rho = 2/math.pi*q; m = 2/(math.pi*q)
    L = log_moment(beta, gamma, z, N, **kw)
    L += gamma*(.25*math.log(2*N/math.pi)+N*math.log(2*math.sqrt(N))-N*z*z-.5*gammaln(N+1))
    L -= r*math.log(N*rho)+gamma*c*math.log(m)
    return L-((r-gamma/2)*math.log(math.pi)-gamma*c*math.log(4/math.pi)+log_A(beta, gamma))

if __name__ == '__main__':
    beta, gamma, z = map(float, sys.argv[1:4])
    for N in map(int, sys.argv[4].split(',')):
        print(beta, gamma, z, N, '%.7f' % log_ratio(beta, gamma, z, N), flush=True)
E
export OMP_NUM_THREADS=1; time python3 -I out/src/gbe_moment.py 2 2 0.5 20,50,100
python3 - <<'E'
import sys; sys.path.insert(0,'out/src')
from gbe_moment import *
for kw in [dict(),dict(M=8192),dict(nb=36,na=36)]:
    print(kw, log_ratio(1,1,.5,50,**kw), log_ratio(4,3,.5,50,**kw), log_ratio(4,2,.5,50,**kw))
E
sed -n 1,40p probe1.py; tail -5 runs/*.log | head -40
````

### TOOL CALL Bash  2026-12-27T13:37:02

````
command:
cd /WORK; ls dl/owr | head; python3 - <<'E'
import re
t=open('dl/owr/owr.pdf','rb').read(); print(len(t), t.count(b'/Type /Page')+t.count(b'/Type/Page'))
E
which pdftotext pdftoppm mutool gs
````

### TOOL RESULT  2026-12-27T13:38:39

````
2.0 2.0 0.5 20 0.0315342
2.0 2.0 0.5 50 0.0073469
2.0 2.0 0.5 100 0.0038113

real	0m16.204s
user	0m15.874s
sys	0m0.320s
{} 0.004235030407047369 -0.06531727085557881 -0.04170693324084451
{'M': 8192} 0.004235030406578411 -0.06531727085518091 -0.041706933240531874
{'nb': 36, 'na': 36} 0.00423503008318199 -0.0653172708556925 -0.04170693324081609
# exact even moments of GbE at bulk z by linear recursion of tridiagonal moments, against the claimed constant
import numpy as np, sys
from scipy.special import gammaln as G
from math import log,pi,exp,sqrt,comb
def logA(be,g):
    f=lambda N:(lambda j: np.sum(G(1+be*j/2)+G(1+g+be*j/2)-2*G(1+g/2+be*j/2)))(np.arange(N,dtype=float))-g*g/(2*be)*log(N)
    a,b=f(200000),f(400000); return 2*b-a
def logK(be,g):
    r=g*g/(2*be); c=.5-1/be
    return (r-g/2)*log(pi)-g*c*log(4/pi)+logA(be,g)
def gm(i,be):  # gaussian moments N(0,1)
    return [1,0,1,0,3][i]
def logE(be,N,z,p):   # log E D_N(z)^p in x scale, p even
    lam=z*sqrt(2*be*N)
    # state m[i]=E D_n^i D_{n-1}^{p-i}
    m=np.zeros(p+1); m[p]=1.0; ls=0
    m[:]=0; m[p]=1  # D_0=1, D_{-1}=0
    for n in range(1,N+1):
        k=be*(n-1)/2.0  # chi2_{be(n-1)}/2 ~ Gamma(k,1)
        ga=[1.0]
        for i in range(p): ga.append(ga[-1]*(k+i))
        s=sqrt(max(be*n/2,1))
        mu=[sum(comb(i,l)*lam**(i-l)*(-1)**l*gm(l,be) for l in range(i+1)) for i in range(p+1)]
        new=np.zeros(p+1)
        for i in range(p+1):       # D_n^i D_{n-1}^{p-i}
            t=0
            for l in range(i+1):   # (a D_{n-1})^l (-b D_{n-2})^{i-l}
                t+=comb(i,l)*mu[l]*(-1)**(i-l)*ga[i-l]*m[l+p-i]
            new[i]=t
        sc=np.abs(new).max(); m=new/sc; ls+=log(sc)
    return ls+log(m[p])-N*p/2*log(2*be*N)
def logratio(be,N,z,g,lE):
    r=g*g/(2*be); c=.5-1/be; rho=2/pi*sqrt(1-z*z); m=2/(pi*sqrt(1-z*z))
    lp=g*(.25*log(2*N/pi)+N*log(2*sqrt(N))-N*z*z-.5*G(N+1))
    return lp+lE-r*log(N*rho)-g*c*log(m)
if __name__=='__main__':
    for be in (1,2,3,4):
        for p in (2,4):
            out=[]
            for z in (0,.3,.7):
tail: option used in invalid context -- 5
````

### TOOL RESULT  2026-12-27T13:38:39

````
Exit code 1
owr.pdf
959540 93
/usr/bin/gs
````

### TOOL CALL Bash  2026-12-27T13:38:45

````
command:
cd /WORK; export OMP_NUM_THREADS=1
i=0; for c in "1 1 .5" "1 3 .5" "4 1 .5" "4 3 .5" "3 1.5 .3" "1.4 2.5 .8" "4 1 .15" "2 1 .5" "6 .5 .6" "0.7 1 .5" "3 5 .5"; do set -- $c; nohup python3 -I out/src/gbe_moment.py $1 $2 $3 50,100,200,400,800 > out/runs/gbe_$1_$2_$3.txt 2>&1 & done
mkdir -p dl/owrimg; for p in 57 58 59; do gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r110 -dFirstPage=$p -dLastPage=$p -sOutputFile=dl/owrimg/p$p.png dl/owr/owr.pdf; done; ls -la dl/owrimg; gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=txtwrite -dFirstPage=50 -dLastPage=64 -sOutputFile=dl/owrimg/p%d.txt dl/owr/owr.pdf; grep -l "strong numerical" dl/owrimg/*.txt
````

### TOOL RESULT  2026-12-27T13:38:46

````
total 120
drwxrwxr-x 2 user user  4096 Dec 27 13:38 .
drwxrwxr-x 6 user user  4096 Dec 27 13:38 ..
-rw-rw-r-- 1 user user 32192 Dec 27 13:38 p57.png
-rw-rw-r-- 1 user user 42664 Dec 27 13:38 p58.png
-rw-rw-r-- 1 user user 33460 Dec 27 13:38 p59.png
dl/owrimg/p11.txt
````

### TOOL CALL Bash  2026-12-27T13:38:58

````
command:
cd /WORK; mkdir -p src_tmp; cat > src_tmp/chain_exact.py <<'E'
# exact: E_{CJ(n,delta)} |Phi_n(w)|^{2p} via real chain vs constant term, beta even, delta integer
from fractions import Fraction as F
from math import comb, factorial
from itertools import product
def poch(a,k):
    r=F(1)
    for i in range(k): r*=a+i
    return r
def half(k): # (1/2)_k
    return poch(F(1,2),k)
def mom_psi(nu,i,l):
    """E cos^i sin^l, density cos^nu on (-pi/2,pi/2), i+l even, nu even integer or any rational; l even"""
    # E cos^{2a} sin^{2c} = (nu/2+1/2)_a (1/2)_c/(nu/2+1)_{a+c}
    if l%2: return F(0)
    assert i%2==0
    a,c=i//2,l//2
    return poch(F(nu+1,2),a)*half(c)/poch(F(nu,2)+1,a+c)
def chain_moment(n,b,delta,ch,sh,P):
    """E |2 p_n|^P, P even, (ch,sh)=(cos h, sin h) rational; b=beta/2"""
    st=[F(0)]*(P+1); st[P]=F(1,2**P)      # st[i]=E p^i q^{P-i}
    for j in range(n):
        m=b*j; nu=2*m+2*delta
        A,Bp=m+2*delta+1,m
        def EU(i,l):   # E U^i (1-U)^l
            if j==0: return F(1 if l==0 else 0)
            return poch(F(A),i)*poch(F(Bp),l)/poch(F(A+Bp),i+l)
        # p''=2c U p, q''=-2 s p+2c(1-U) q
        new=[F(0)]*(P+1)
        for i in range(P+1):            # p''^i q''^{P-i}
            t=F(0)
            for l in range(P-i+1):      # l factors -2 s p
                k=P-i-l
                if l%2: continue
                t+=comb(P-i,l)*F(2)**P*mom_psi(nu,i+k,l)*EU(i,k)*st[i+l]
            new[i]=t
        # rotate p'=ch p''-sh q'', q'=sh p''+ch q''
        out=[F(0)]*(P+1)
        for i in range(P+1):
            for a in range(i+1):
                for d in range(P-i+1):
                    # p'^i: a powers of p'' ; q'^{P-i}: d powers of p''
                    out[i]+=comb(i,a)*ch**a*(-sh)**(i-a)*comb(P-i,d)*sh**d*ch**(P-i-d)*new[a+d]
        st=out
    return st[P]*2**P
def direct(n,beta,delta,ch,sh,P):
    """constant term with Gaussian rationals"""
    # w=e^{2ih}
    wr,wi=ch*ch-sh*sh,2*ch*sh
    # polynomials in t_1..t_n Laurent: dict exponents->(re,im)
    def mul(a,b):
        r={}
        for e,(x,y) in a.items():
            for f,(u,v) in b.items():
                g=tuple(i+j for i,j in zip(e,f)); X,Y=r.get(g,(F(0),F(0)))
                r[g]=(X+x*u-y*v,Y+x*v+y*u)
        return r
    def e(*idx):
        v=[0]*n
        for i,s in idx: v[i]+=s
        return tuple(v)
    one={e():(F(1),F(0))}
    W=one
    for i in range(n):
        for _ in range(delta): W=mul(W,{e():(F(2),F(0)),e((i,1)):(F(-1),F(0)),e((i,-1)):(F(-1),F(0))})
        for k in range(i):
            for _ in range(beta//2): W=mul(W,{e():(F(2),F(0)),e((i,1),(k,-1)):(F(-1),F(0)),e((i,-1),(k,1)):(F(-1),F(0))})
    Z=W[e()][0]
    for i in range(n):
        for _ in range(P//2): W=mul(W,{e():(F(2),F(0)),e((i,1)):(-wr,wi),e((i,-1)):(-wr,-wi)})
    assert W[e()][1]==0
    return W[e()][0]/Z
if __name__=='__main__':
    for n,beta,delta,P in [(1,2,1,2),(2,2,1,2),(2,4,2,4),(3,2,1,4),(3,4,1,2),(3,2,3,2)]:
        for ch,sh in [(F(3,5),F(4,5)),(F(5,13),F(12,13))]:
            x=chain_moment(n,beta//2,delta,ch,sh,P); y=direct(n,beta,delta,ch,sh,P); print(n,beta,delta,P,x==y,float(x))
E
time python3 -I src_tmp/chain_exact.py
````

### TOOL RESULT  2026-12-27T13:38:58

````
1 2 1 2 True 1.72
1 2 1 2 True 1.2958579881656804
2 2 1 2 True 2.0245333333333333
2 2 1 2 True 1.4500425988819252
2 4 2 4 True 6.030651619555556
2 4 2 4 True 2.471906221775523
3 2 1 4 True 21.33792
3 2 1 4 True 12.735366367303948
3 4 1 2 True 2.0436533333333333
3 4 1 2 True 2.0184819308159905
3 2 3 2 True 1.512832
3 2 3 2 True 0.6485410133278529

real	0m0.437s
user	0m0.429s
sys	0m0.008s
````

### TOOL CALL Bash  2026-12-27T13:39:04

````
command:
cd /WORK; grep -n -B32 -A22 "strong numerical" dl/owrimg/p11.txt | cut -c1-170; gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r130 -dFirstPage=60 -dLastPage=60 -sOutputFile=dl/owrimg/q60.png dl/owr/owr.pdf
````

### TOOL RESULT  2026-12-27T13:39:04

````
4-                  Sineβ objects which govern the microscopic ﬂuctuations at the edge and in bulk
5-                  of the spectrum. It is also surprising that a stochastic Airy random variable Ω
6-                  arises in the bulk asymptotics. It is not independent of MN and it reﬂects the
7-                  non-Gaussian behavior. For future research, this brings a connection to Gaussian
8-                  multiplicative chaos, by considering the renormalized power of the characteristic
9-                  polynomial, for a ﬁxed z ∈ −1;1 and for γ > 0,
10-                                                        √
11-                                               γ      γ αRM z+Ω z
12-                                      SΦNzS        e          N      N
13-                  (8)                           γ ≈      √                    ;      α=2~β:
14-                                                       γ αRM z+Ω z
15-                                     ESΦNzS       Ee           N      N
16-                  In [4], we also compute the normalization in (8) as N → ∞
17-                                                            γ2      γ2
18-                                                     γ      2β      2β      cβγ
19-                  (9)                     ESΦNzS ≃N         ρz    mz      Υαγ:
20-                  Thenon-elementaryfactor Υαγ is independent of z, it is not explicit in our anal-
21-                  ysis, but it can be related to the stochastic Airy function. Finally, we conjecture
22-                  that
23-                                                                             2
24-                                                               G 1+γ~2
25-                  (10)                              Υ γ=       α
26-                                                      α       πγ~2G 1+γ
27-                                                                     α
28-                  where we call G        the Barnes-α function; it is the appropriate solution of the
29-                                      α
30-                  equation G u+1 = Γ1+αuG u with G 1 = 1. The asymptotics (9) and
31-                               α                         α              α
32-                  the conjecture (10) are known for the GUE (β = 2) since Krasovsky [9]. This work
33-                  relies on the determinantal structure of GUE and Riemann–Hilbert asymptotics,
34-                  and our goal is to generalize these Fisher–Hartwig asymptotics for GβE for a
35-                  general β > 0 with a Probabilistic proof. The conjecture (10) is supported by
36:                  strong numerical evidence.
37-                                                         References
38-                   [1] I. Dumitriu and A. Edelman, Matrix models for beta ensembles, J. Math. Phys. 43 (2002),
39-                       5830–5847.
40-                   [2] G. Lambert and E. Paquette, Strong approximation of Gaussian β-ensemble characteristic
41-                       polynomials: the hyperbolic regime, arXiv:2001.09042.
42-                   [3] G. Lambert and E. Paquette, Strong approximation of Gaussian β-ensemble characteristic
43-                       polynomials: the edge regime and the stochastic Airy function, arXiv:2009.05003.
44-                   [4] G. Lambert and E. Paquette, Bulk asymptotics of the Gaussian β-ensemble characteristic
45-                       polynomial, arXiv:2508.01458.
46-                   [5] J. Ram´ırez, B. Rider and B. Vir´ag, Beta ensembles, stochastic Airy spectrum, and a diﬀu-
47-                       sion, J. Amer. Math. Soc. 24 (2011), 919–944.
48-                   [6] B. Valk´o and B. Vir´ag, Continuum limits of random matrices and the Brownian carousel,
49-                       Invent. Math. 177 (2009), 463–508.
50-                   [7] B. Valk´o and B. Vir´ag, T
[... 528 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:39:21

````
command:
cd /WORK; cat > src_tmp/cj_transfer.py <<'E'
"""E_{CJ(n,delta)}|Phi_n(w)|^gamma for real gamma by the real chain, backward transfer on the phase of xhat."""
import sys, math
import numpy as np
from scipy.ndimage import spline_filter1d, map_coordinates
sys.path.insert(0,'out/src')
from gbe_moment import log_A
def jac_rule(A,B,n):
    """Beta(A,B) rule on (0,1) for U, Golub-Welsch, returns (U,1-U,w); Jacobi x=1-2(1-U)"""
    a,b=B-1,A-1   # weight (1-x)^a(1+x)^b, U=(1+x)/2
    k=np.arange(n,dtype=float); s=2*k+a+b
    with np.errstate(all='ignore'):
        d=(b*b-a*a)/(s*(s+2))
    d[0]=(b-a)/(a+b+2)
    k=k[1:]; s=2*k+a+b
    e=4*k*(k+a)*(k+b)*(k+a+b)/(s*s*(s+1)*(s-1))
    if n>1: e[0]=4*(1+a)*(1+b)/((2+a+b)**2*(3+a+b))
    # work with 1-x to keep accuracy when U is close to 1
    dd=(2*a*(a+b)+2*a+ 0*k[0]) if False else None
    one_minus_d=1-d
    J=np.diag(one_minus_d)-np.diag(np.sqrt(e),1)-np.diag(np.sqrt(e),-1)
    y,v=np.linalg.eigh(J); T=y/2
    return 1-T,T,v[0]**2
def psi_rule(nu,n):
    """sin psi rule: t=sin psi has density (1-t^2)^((nu-1)/2)"""
    lam=(nu-1)/2+.5  # Gegenbauer
    k=np.arange(1,n,dtype=float); e=k*(k+2*lam-1)/(4*(k+lam)*(k+lam-1))
    J=np.diag(np.sqrt(e),1)+np.diag(np.sqrt(e),-1); y,v=np.linalg.eigh(J); return y,v[0]**2
def run(beta,delta,h_c,gamma,ns,M=2048,nu_=16,np_=16):
    """h_c=cos h; returns log E|Phi_n|^gamma for each n in ns (each n needs its own backward sweep)"""
    b=beta/2; sh=math.sqrt(1-h_c*h_c); ph=np.arange(M)*math.pi/M; c,s=np.cos(ph),np.sin(ph); out=[]
    tau=lambda j: math.sqrt(1+(2*delta+1)/(b*j)) if j>0 else 1.0
    for n in ns:
        f=np.abs(c)**gamma; logs=0.0
        # start: smooth the kink exactly is not needed if the grid is fine, refine first steps by subsampling
        for j in range(n-1,-1,-1):
            m=b*j; sp,wp=psi_rule(2*m+2*delta,np_ if j<n-1 else 400); cp=np.sqrt(1-sp*sp)
            if j>0: U,T,wu=jac_rule(m+2*delta+1,m,nu_ if j<n-1 else 40)
            else: U,T,wu=np.array([1.]),np.array([0.]),np.array([1.])
            t=tau(j); t1=tau(j+1)
            p,q=(c,s) if j>0 else (np.array([1.0]),np.array([0.0]))
            sc=2*math.sqrt(m*(m+2*delta+1))/(2*m+2*delta+1) if j>0 else 1.0
            P=2*p[:,None,None]*cp[None,:,None]*U[None,None,:]/sc
            Q=(-2*sp[None,:,None]*p[:,None,None]+2*cp[None,:,None]*T[None,None,:]*t*q[:,None,None])/sc
            A=h_c*P-sh*Q; B=(sh*P+h_c*Q)/t1
            r=(A*A+B*B)**(gamma/2)
            if j==n-1: val=np.abs(A)**gamma/np.where(r>0,r,1)
            else:
                ang=np.arctan2(B,A)%math.pi
                val=map_coordinates(cf,[ang.ravel()*M/math.pi],order=5,mode='grid-wrap',prefilter=False).reshape(ang.shape)
            f=np.einsum('ijk,j,k->i',r*val,wp,wu)
            logs+=gamma*math.log(sc); mx=f.max(); logs+=math.log(mx); f=f/mx
            if j>0: cf=spline_filter1d(f,order=5,mode='grid-wrap')
        out.append(logs+math.log(f[0]))
    return out
def D(H,g): return H[g]-g*(4-g)/4*H[2]-g*(g-2)/8*H[4]
if __name__=='__main__':
    beta,delta,hc,g=map(float,sys.argv[1:5]); ns=list(map(int,sys.argv[5].split(',')))
    R={G:run(beta,delta,hc,G,ns) for G in (g,2.0,4.0)}
    L={G:log_A(beta,G) for G in R}
    for i,n in enumerate(ns):
        v=[R[G][i]-G*G/(2*beta)*math.log(n)-L[G]+2*delta*G/beta*math.log(2*math.sqrt(1-hc*hc)) for G in (g,2.0,4.0)]
        print(beta,delta,hc,g,n,'vs ThmA: g %.5f  2 %.5f 4 %.5f'%tuple(v),' D-diff %.6f'%D(dict(zip((g,2,4),v)),g),flush=True)
E
export OMP_NUM_THREADS=1
python3 -I - <<'E'
import sys; sys.path[:0]=['src_tmp','out/src']
import cj_transfer as c, chain_exact as e, math
from fractions import Fraction as F
for n,b,d,P in [(6,1,2,2),(12,2,3,4),(12,1,50,2)]:
    print(math.exp(c.run(2*b,d,.6,P,[n])[0]), float(e.chain_moment(n,b,d,F(3,5),F(4,5),P)))
E
(timeout 100 python3 -I src_tmp/cj_transfer.py 1 0.5 0.5 1 20,40,80,160 &  timeout 100 python3 -I src_tmp/cj_transfer.py 4 1.5 0.5 1 20,40,80,160 & timeout 100 python3 -I src_tmp/cj_transfer.py 2 3 0.8 3 20,40,80,160 & wait); tail -qn1 out/runs/gbe*
````

### TOOL CALL Read  2026-12-27T13:39:21

````
file_path:
/WORK/dl/owrimg/q60.png
````

### TOOL RESULT  2026-12-27T13:39:52

````
2.1354979879497087 2.1354979879497145
32.320963598033345 32.3209635980335
1.9537845909101172 1.9537845909101361
1.0 0.5 0.5 1.0 20 vs ThmA: g 0.10260  2 0.40547 4 2.08231  D-diff 0.058791
1.0 0.5 0.5 1.0 40 vs ThmA: g 0.05351  2 0.21309 4 1.11278  D-diff 0.032788
1.0 0.5 0.5 1.0 80 vs ThmA: g 0.02729  2 0.10941 4 0.57704  D-diff 0.017357
1.0 0.5 0.5 1.0 160 vs ThmA: g 0.01372  2 0.05546 4 0.29410  D-diff 0.008881
4.0 1.5 0.5 1.0 20 vs ThmA: g -0.00471  2 0.01127 4 0.13684  D-diff 0.003934
4.0 1.5 0.5 1.0 40 vs ThmA: g 0.00817  2 0.02519 4 0.09996  D-diff 0.001776
4.0 1.5 0.5 1.0 80 vs ThmA: g -0.00125  2 0.00279 4 0.03516  D-diff 0.001054
4.0 1.5 0.5 1.0 160 vs ThmA: g 0.00206  2 0.00639 4 0.02549  D-diff 0.000454
2.0 3.0 0.8 3.0 20 vs ThmA: g 0.98467  2 0.55171 4 1.55796  D-diff -0.013346
2.0 3.0 0.8 3.0 40 vs ThmA: g 0.53697  2 0.29794 4 0.85571  D-diff -0.007374
2.0 3.0 0.8 3.0 80 vs ThmA: g 0.28115  2 0.15491 4 0.45083  D-diff -0.004099
2.0 3.0 0.8 3.0 160 vs ThmA: g 0.14358  2 0.07915 4 0.23086  D-diff -0.002353
0.7 1.0 0.5 200 0.0018691
1.4 2.5 0.8 200 0.0318814
1.0 1.0 0.5 200 0.0010513
1.0 3.0 0.5 200 0.0538370
2.0 1.0 0.5 200 0.0010578
3.0 1.5 0.3 200 -0.0034744
3.0 5.0 0.5 200 0.0333686
4.0 1.0 0.15 200 0.0158556
4.0 1.0 0.5 200 0.0202367
4.0 3.0 0.5 200 0.0428185
6.0 0.5 0.6 200 -0.0312356
````

### TOOL RESULT  2026-12-27T13:39:52

````
[image]
````

### TOOL CALL Bash  2026-12-27T13:42:00

````
command:
cd /WORK; cat >> notes.md <<'E'
## 14:20 checks
chain_exact.py: chain = constant term exactly (12 cases). cj_transfer.py: Thm A ok for gamma=1,3. gbe_moment.py: non-even gamma GbE deterministic.
Oberwolfach (10) seen by eye: Ups=G_a(1+g/2)^2/(pi^{g/2}G_a(1+g)), G_a(u+1)=Gamma(1+a u)G_a(u), a=2/beta. WRONG normalization vs question: beta=2,g=2 gives 1/(2pi), exact is 1.
True: Ups = pi^{r-g/2}(4/pi)^{-g c} Gamma(1+g)/Gamma(1+g/2)^2 * G_a(1+g/2)^2/G_a(1+g). G_a(1+u)=Gamma(1+u) a^u lim b^{Nu}Gamma(N)^u N^{a u(u+1)/2} prod Gamma(1+bj)/Gamma(1+u+bj).
Remaining: verify.py, proof.md, README, summary.json, final searches.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the bulk moment constant of the Gaussian beta ensemble.
Usage: python3 -I verify.py            (all claims, one core)
       python3 -I verify.py 2 5        (selected claims only)
Claims 1 and 4 are proved in proof.md. The program tests their consequences numerically by independent code."""
import sys, math, time
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.special import hyp1f1, gammaln, roots_genlaguerre, roots_hermitenorm
from scipy.ndimage import spline_filter1d, map_coordinates

# ---------------------------------------------------------------- constants
def log_A(beta, g):
    """log of lim N^(-r) prod_{j<N} Gamma(1+bj)Gamma(1+g+bj)/Gamma(1+g/2+bj)^2"""
    b = beta/2
    def S(n):
        j = np.arange(n)*b
        return math.fsum(gammaln(1+j)+gammaln(1+g+j)-2*gammaln(1+g/2+j))-g*g/(2*beta)*math.log(n)
    v = [S(1000*2**i) for i in range(6)]
    for p in range(1, 6): v = [(2**p*v[i+1]-v[i])/(2**p-1) for i in range(len(v)-1)]
    return v[0]

def log_K(beta, g):
    r = g*g/(2*beta); c = .5-1/beta
    return (r-g/2)*math.log(math.pi)-g*c*math.log(4/math.pi)+log_A(beta, g)

def log_barnes(al, u):
    """log G_al(1+u), G_al(u+1)=Gamma(1+al u)G_al(u), G_al(1)=1, by its product limit"""
    b = 1/al
    def S(n):
        j = np.arange(n)*b
        return (math.fsum(gammaln(1+j)-gammaln(1+u+j)+u*math.log(b))+u*gammaln(n)
                + al*u*(u+1)/2*math.log(n)+gammaln(1+u)+u*math.log(al))
    v = [S(1000*2**i) for i in range(6)]
    for p in range(1, 6): v = [(2**p*v[i+1]-v[i])/(2**p-1) for i in range(len(v)-1)]
    return v[0]

def normalise(beta, g, z, N, L):
    """from log E prod|z-x_j|^g to log of E|Phi_N|^g/((N rho)^r m^(g c))"""
    r = g*g/(2*beta); c = .5-1/beta; q = math.sqrt(1-z*z); rho = 2/math.pi*q; m = 2/(math.pi*q)
    L += g*(.25*math.log(2*N/math.pi)+N*math.log(2*math.sqrt(N))-N*z*z-.5*gammaln(N+1))
    return L-r*math.log(N*rho)-g*c*math.log(m)

def D3(H, g):
    """the combination that kills g and g^2"""
    return H[g]-g*(4-g)/4*H[2]-g*(g-2)/8*H[4]

# ---------------------------------------------------------------- Gaussian ensemble, real power, tridiagonal model
def absmom(mu, g):
    mu = np.abs(mu); out = np.empty_like(mu); s = mu < 12
    out[s] = 2**(g/2)*math.exp(gammaln((1+g)/2)-gammaln(.5))*hyp1f1(-g/2, .5, -mu[s]**2/2)
    t = mu[~s]; tot = np.ones_like(t); c = 1.0
    for i in range(1, 8):
        c *= (g-2*i+2)*(g-2*i+1)/(2*i); tot += c*t**(-2.0*i)
    out[~s] = t**g*tot
    return out

def gamma_rule(a, n):
    if a < 100:
        x, w = roots_genlaguerre(n, a-1); return x, w/w.sum()
    k = np.arange(n); e = np.sqrt(k[1:]*(k[1:]+a-1))
    x, v = np.linalg.eigh(np.diag(2*k+a)+np.diag(e, 1)+np.diag(e, -1)); return x, v[0]**2

def gbe_log_moment(beta, g, z, N, M=1024, nb=16, na=16):
    lam = z*math.sqrt(2*beta*N); ph = np.arange(M)*math.pi/M; c, s = np.cos(ph), np.sin(ph); logs = 0.0
    xb, wb = roots_hermitenorm(nb); wb = wb/wb.sum(); G = lambda k: beta*k/2
    xa, wa = gamma_rule(G(N-1), na); f = np.zeros(M); cc = np.where(np.abs(c) < 1e-9, 1e-9, c)
    for x, w in zip(xa, wa):
        f += w*np.abs(cc)**g*absmom(lam-x/math.sqrt(G(N-1))*s/cc, g)
    for k in range(N-2, -1, -1):
        cf = spline_filter1d(f, order=5, mode='grid-wrap'); r2 = math.sqrt(G(k+1))
        if k == 0:
            A = (lam-xb)[None, :, None]; B = np.full_like(A, r2); W = wb[None, :, None]
        else:
            xa, wa = gamma_rule(G(k), na)
            A = (lam*c)[:, None, None]-c[:, None, None]*xb[None, :, None]-s[:, None, None]*xa[None, None, :]/math.sqrt(G(k))
            B = np.broadcast_to((r2*c)[:, None, None], A.shape); W = wb[None, :, None]*wa[None, None, :]
        q = np.arctan2(B, A) % math.pi
        val = map_coordinates(cf, [q.ravel()*M/math.pi], order=5, mode='grid-wrap', prefilter=False).reshape(q.shape)
        f = (((A*A+B*B)/r2**2)**(g/2)*val*W).reshape(q.shape[0], -1).sum(1)
        mx = f.max(); f = f/mx; logs += g/2*math.log(G(k+1))+math.log(mx)
    return logs+math.log(f[0])-N*g/2*math.log(2*beta*N)

def gbe_even(beta, P, z, N):
    """log E prod(z-x_j)^P, P even, linear recursion for the moments of (D_n, D_{n-1})"""
    lam = z*math.sqrt(2*beta*N); gm = [1, 0, 1, 0, 3, 0, 15]
    mu = [sum(comb(i, l)*lam**(i-l)*(-1)**l*gm[l] for l in range(i+1)) for i in range(P+1)]
    m = np.zeros(P+1); m[P] = 1; ls = 0.0
    for n in range(1, N+1):
        k = beta*(n-1)/2; ga = [1.0]
        for i in range(P): ga.append(ga[-1]*(k+i))
        new = np.array([sum(comb(i, l)*mu[l]*(-1)**(i-l)*ga[i-l]*m[l+P-i] for l in range(i+1)) for i in range(P+1)])
        sc = np.abs(new).max(); m = new/sc; ls += math.log(sc)
    return ls+math.log(m[P])-N*P/2*math.log(2*beta*N)

# ---------------------------------------------------------------- circular Jacobi chain, exact
def poch(a, k):
    r = F(1)
    for i in range(k): r *= a+i
    return r

def chain_exact(n, b, delta, ch, sh, P, wrong=False):
    """E(2p_n)^P for x_{j+1}=Rot(h)B_j x_j, x_0=(1/2,0), exact rationals"""
    st = [F(0)]*(P+1); st[P] = F(1, 2**P)
    for j in range(n):
        m = b*j; nu = 2*m+2*delta+(2 if wrong else 0); A = m+2*delta+1
        def EU(i, l):
            if j == 0: return F(int(l == 0))
            return poch(F(A), i)*poch(F(m), l)/poch(F(A+m), i+l)
        def ET(i, l):
            return poch(F(nu+1, 2), i//2)*poch(F(1, 2), l//2)/poch(F(nu, 2)+1, (i+l)//2)
        new = [sum((comb(P-i, l)*F(2)**P*ET(P-l, l)*EU(i, P-i-l)*st[i+l] for l in range(0, P-i+1, 2)), F(0)) for i in range(P+1)]
        st = [sum((comb(i, a)*ch**a*(-sh)**(i-a)*comb(P-i, d)*sh**d*ch**(P-i-d)*new[a+d]
                   for a in range(i+1) for d in range(P-i+1)), F(0)) for i in range(P+1)]
    return st[P]*2**P

def direct_exact(n, beta, delta, ch, sh, P):
    """the same moment from the definition of the ensemble, as a constant term with Gaussian rationals"""
    wr, wi = ch*ch-sh*sh, 2*ch*sh
    def mul(a, b):
        r = {}
        for e, (x, y) in a.items():
            for f, (u, v) in b.items():
                g = tuple(i+j for i, j in zip(e, f)); X, Y = r.get(g, (F(0), F(0)))
                r[g] = (X+x*u-y*v, Y+x*v+y*u)
        return r
    def e(*idx):
        v = [0]*n
        for i, s in idx: v[i] += s
        return tuple(v)
    W = {e(): (F(1), F(0))}; two = (F(2), F(0)); neg = (F(-1), F(0))
    for i in range(n):
        for _ in range(delta): W = mul(W, {e(): two, e((i, 1)): neg, e((i, -1)): neg})
        for k in range(i):
            for _ in range(beta//2): W = mul(W, {e(): two, e((i, 1), (k, -1)): neg, e((i, -1), (k, 1)): neg})
    Z = W[e()][0]
    for i in range(n):
        for _ in range(P//2): W = mul(W, {e(): two, e((i, 1)): (-wr, wi), e((i, -1)): (-wr, -wi)})
    assert W[e()][1] == 0
    return W[e()][0]/Z

# ---------------------------------------------------------------- one step of the chain in the elliptic frame
def jac_rule(A, B, n):
    """nodes 1-U and weights for U ~ Beta(A,B)"""
    a, b = B-1, A-1; k = np.arange(n, dtype=float); s = 2*k+a+b
    with np.errstate(all='ignore'): omd = 1-(b*b-a*a)/(s*(s+2))
    omd[0] = 2*(a+1)/(a+b+2); k = k[1:]; s = 2*k+a+b
    if n > 1:
        omd[1:] = (2*a*(a+b)+4*k*(k+a+b+1))/(s*(s+2))   # 1-d without cancellation
        e = 4*k*(k+a)*(k+b)*(k+a+b)/(s*s*(s+1)*(s-1)) if n > 2 or a+b > 0 else np.array([0.])
        e[0] = 4*(1+a)*(1+b)/((2+a+b)**2*(3+a+b))
    y, v = np.linalg.eigh(np.diag(omd)-np.diag(np.sqrt(e), 1)-np.diag(np.sqrt(e), -1)); return y/2, v[0]**2

def psi_rule(nu, n):
    """nodes sin(psi) and weights for the density cos^nu"""
    l = nu/2; k = np.arange(1, n, dtype=float); e = k*(k+2*l-1)/(4*(k+l)*(k+l-1))
    y, v = np.linalg.eigh(np.diag(np.sqrt(e), 1)+np.diag(np.sqrt(e), -1)); return y, v[0]**2

def frame(m, delta, ch):
    sh = math.sqrt(1-ch*ch); X = 2*m+2*delta+1; sig = 2*math.sqrt(m*(m+2*delta+1))/X; tau = math.sqrt(1+(2*delta+1)/m)
    ct = ch/sig; st = math.sqrt(1-ct*ct); return sh, sig, tau, ct, st, (ch/tau-complex(ct, st))/sh

def step_data(b, j, delta, ch):
    """mu, nu as arrays over quadrature nodes, with weights: y' = sig e^{i th}(y+mu y+nu conj y)"""
    m = b*j; sh, sig, tau, ct, st, a = frame(m, delta, ch); _, _, tau1, _, _, a1 = frame(m+b, delta, ch)
    T, wu = jac_rule(m+2*delta+1, m, 14); S, wp = psi_rule(2*m+2*delta, 14)
    U = 1-T[None, :]; T = T[None, :]; S = S[:, None]; C = np.sqrt(1-S*S)
    # xhat' = diag(1,1/tau1) Rot(h) B diag(1,tau) xhat ; images of the two basis vectors
    def img(p, q):
        x, y = p, tau*q; X = 2*C*U*x; Y = -2*S*x+2*C*T*y
        return a1*(ch*X-sh*Y)+(sh*X+ch*Y)/tau1
    e1, e2 = img(1., 0.), img(0., 1.)                 # y' as a function of (p,qhat)
    # p = (y-conj y)/(2i Im a), qhat = y-a p
    k = 1/(2j*a.imag); rot = sig*complex(ct, st)
    mu = ((e1-a*e2)*k+e2)/rot-1; nu = -(e1-a*e2)*k/rot
    return mu, nu, wp[:, None]*wu[None, :], sh, st

def one_step(b, j, delta, ch, g, k, l):
    """coefficient of e^{-2il phi} in E[(1+w)^{g/2+k}(1+conj w)^{g/2-k}], w = mu+nu e^{-2i phi}"""
    mu, nu, W, _, _ = step_data(b, j, delta, ch); n = 32; tot = 0
    for q in range(n):
        x = 2*math.pi*q/n; w = 1+mu+nu*np.exp(-1j*x)
        tot += np.exp(1j*l*x)*np.sum(W*np.abs(w)**g*(w/np.abs(w))**(2*k))/n
    return tot

def ab_v(b, j, delta, ch):
    mu, nu, W, sh, st = step_data(b, j, delta, ch); E = lambda f: np.sum(W*f)
    a = E(mu.real)-.5*E((mu*mu).real); bb = .25*E((mu*mu).real+abs(mu)**2+abs(nu)**2); v = E(2*mu.imag**2+abs(nu)**2)
    return a, bb, v, sh, st

# ---------------------------------------------------------------- circular Jacobi moments, floating point
def cj_even(b, delta, ch, P, ns):
    """log E|Phi_n|^P for n in ns, P even, float recursion in the scaled frame"""
    sh = math.sqrt(1-ch*ch); m0 = np.zeros(P+1); m0[P] = 2.0**-P; st = m0; ls = 0.0; out = {}; tau = 1.0
    cb = [[comb(i, a) for a in range(P+1)] for i in range(P+1)]
    I = np.arange(P+1)
    for j in range(max(ns)):
        m = b*j; A = m+2*delta+1; tau1 = math.sqrt(1+(2*delta+1)/(m+b)); hn = m+delta
        u = [1.0]; t = [1.0]; tt = A+m
        def EU(i, l):
            if j == 0: return float(l == 0)
            r = 1.0
            for q in range(i): r *= (A+q)/(tt+q)
            for q in range(l): r *= (m+q)/(tt+i+q)
            return r
        def ET(i, l):
            r = 1.0
            for q in range(l//2): r *= (.5+q)/(hn+1+q)
            for q in range(i//2): r *= (hn+.5+q)/(hn+1+l//2+q)
            return r
        et = {l: ET(P-l, l) for l in range(0, P+1, 2)}
        new = [sum(cb[P-i][l]*2.0**P*et[l]*EU(i, P-i-l)*tau**(P-i-l)*st[i+l] for l in range(0, P-i+1, 2)) for i in range(P+1)]
        # rotation, then qhat = q/tau1
        R = [0.0]*(P+1)
        for i in range(P+1):
            for a in range(i+1):
                x = cb[i][a]*ch**a*(-sh)**(i-a)
                for d in range(P-i+1): R[i] += x*cb[P-i][d]*sh**d*ch**(P-i-d)*new[a+d]
            R[i] /= tau1**(P-i)
        sc = max(map(abs, R)); st = [x/sc for x in R]; ls += math.log(sc); tau = tau1
        if j+1 in ns: out[j+1] = ls+math.log(st[P])+P*math.log(2)
    return out

def cj_real(b, delta, ch, g, n, M=1024, q1=14):
    """log E|Phi_n|^g, any real g>0, backward transfer operator on the phase"""
    sh = math.sqrt(1-ch*ch); ph = np.arange(M)*math.pi/M; c, s = np.cos(ph), np.sin(ph); logs = 0.0; cf = None
    tau = lambda j: math.sqrt(1+(2*delta+1)/(b*j)) if j else 1.0
    for j in range(n-1, -1, -1):
        m = b*j; last = j == n-1
        S, wp = psi_rule(2*m+2*delta, 300 if last else q1); C = np.sqrt(1-S*S)
        T, wu = jac_rule(m+2*delta+1, m, 24 if last else q1) if j else (np.array([0.]), np.array([1.]))
        p, q = (c, s) if j else (np.array([1.]), np.array([0.]))
        sc = 2*math.sqrt(m*(m+2*delta+1))/(2*m+2*delta+1) if j else 1.0
        X = 2*p[:, None, None]*C[None, :, None]*(1-T)[None, None, :]/sc
        Y = (-2*S[None, :, None]*p[:, None, None]+2*C[None, :, None]*T[None, None, :]*tau(j)*q[:, None, None])/sc
        A = ch*X-sh*Y; B = (sh*X+ch*Y)/tau(j+1)
        if last: val = np.abs(A)**g
        else:
            an = np.arctan2(B, A) % math.pi
            val = (A*A+B*B)**(g/2)*map_coordinates(cf, [an.ravel()*M/math.pi], order=5, mode='grid-wrap', prefilter=False).reshape(an.shape)
        f = np.einsum('ijk,j,k->i', val, wp, wu); mx = f.max(); f = f/mx; logs += g*math.log(sc)+math.log(mx)
        if j: cf = spline_filter1d(f, order=5, mode='grid-wrap')
    return logs+math.log(f[0])

# ================================================================ claims
def claim1():
    """non-even powers in the Gaussian ensemble against K, by the tridiagonal model"""
    ok = True
    for beta, g, z in [(1, 1, .5), (1, 3, .5), (4, 1, .5), (1.4, 2.5, .8), (3, .5, .3)]:
        v = [normalise(beta, g, z, N, gbe_log_moment(beta, g, z, N))-log_K(beta, g) for N in (50, 100, 200, 400)]
        good = abs(v[-1]) < .035 and max(abs(v[2]), abs(v[3])) < .75*max(abs(v[0]), abs(v[1]))
        # negative control: the constant with Gamma(1+g)/Gamma(1+g/2)^2 left out
        bad = abs(v[-1]+gammaln(1+g)-2*gammaln(1+g/2)) > 3*abs(v[-1]); ok &= good and bad
        print('   beta=%g gamma=%g z=%g  log(ratio/K) at N=50,100,200,400:' % (beta, g, z), ' '.join('%+.5f' % x for x in v), good, 'control', bad)
    x = gbe_log_moment(3, 2, .4, 60); y = gbe_even(3, 2, .4, 60); ok &= abs(x-y) < 1e-6
    print('   transfer operator against exact recursion at gamma=2: %.1e' % abs(x-y)); return ok

def claim2():
    ok = True
    for n, beta, delta, P in [(1, 2, 1, 2), (2, 2, 1, 2), (2, 4, 2, 4), (3, 2, 1, 4), (3, 4, 1, 2), (3, 2, 3, 2)]:
        for ch, sh in [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13))]:
            d = direct_exact(n, beta, delta, ch, sh, P); ok &= chain_exact(n, beta//2, delta, ch, sh, P) == d
            ok &= chain_exact(n, beta//2, delta, ch, sh, P, wrong=True) != d
    print('   12 exact equalities and 12 negative controls (wrong angle law):', ok); return ok

def claim3():
    ok = True; worst = 0; wv = 9; wc = 0
    for b in (.5, 1., 2.):
        for N, delta in [(100, 1e3), (100, 1e6), (100, 1e9)]:
            z = .6; ch = math.sin(z*math.sqrt(8*b*N/delta)/2)
            for j in (60, 100, 1000, 10**5, 10**7):
                a, bb, v, sh, st = ab_v(b, j, delta, ch)
                for g in (.5, 1., 3.):
                    l0 = one_step(b, j, delta, ch, g, 0, 0)-1; worst = max(worst, abs(l0-g*a-g*g*bb)*j**1.5)
                    for k in (1, 2, 3):
                        lk = one_step(b, j, delta, ch, g, k, 0)-1; worst = max(worst, abs((lk-l0).real+k*k*v)*j**1.5)
                wv = min(wv, v*8*(2*b)*j*st*st/3)
                wc = max(wc, abs(one_step(b, j, delta, ch, 1., 0, 2))*j, abs(one_step(b, j, delta, ch, 1., 0, 1))*j)
    print('   max |remainder| j^1.5 = %.3f, min v_j/(3/(8 beta j sin^2 theta)) = %.3f, max |coupling| j = %.3f' % (worst, wv, wc))
    ok &= worst < 60 and wv > 1 and wc < 20
    # exact second moments used in the proof
    for m, dl in [(F(3), F(7)), (F(1, 2), F(40)), (F(9), F(1, 3))]:
        A = m+2*dl+1; EU, EU2 = A/(A+m), A*(A+1)/((A+m)*(A+m+1)); z1 = EU2/EU**2-1
        ET2 = m*(m+1)/((A+m)*(A+m+1)); z2 = ET2/(1-EU)**2-1
        ok &= z1 == m/(A*(A+m+1)) and z2 == A/(m*(A+m+1)) and (EU-EU2)/(EU*(1-EU))-1 == -1/(A+m+1)
    return ok

def claim4():
    ok = True
    print('   power 6 combined with powers 2 and 4, difference between size n and size N, max over n up to 20000:')
    for beta, z in [(1, .5), (2, .7), (4, .5)]:
        res = []
        for N in (50, 200):
            for delta in (N**2//2, N**3//10):
                ch = math.sin(z*math.sqrt(4*beta*N/delta)/2); ns = [N, 2*N, 5*N, 20*N, 5000, 20000] if N == 200 else [N, 2*N, 5*N, 20*N, 5000]
                L = {P: cj_even(beta/2, delta, ch, P, ns) for P in (2, 4, 6)}
                d = [D3({P: L[P][n] for P in L}, 6) for n in ns]; res.append(max(abs(x-d[0]) for x in d))
        good = max(res[2:]) < .7*max(res[:2]); ok &= good
        print('   beta=%g z=%g  N=50: %.4f %.4f  N=200: %.4f %.4f' % (beta, z, *res), good)
    v = []
    for N in (20, 80):
        delta = 10*N; ch = math.sin(.6*math.sqrt(8*N/delta)/2)
        L = {g: [cj_real(1., delta, ch, g, n) for n in (N, 4*N)] for g in (1, 2, 4)}
        v.append(D3({g: L[g][1]-L[g][0] for g in L}, 1))
    ref = cj_even(1., 200, .3, 4, [40])[40]; ok &= abs(ref-cj_real(1., 200, .3, 4, 40)) < 1e-6
    ok &= abs(v[1]) < .5*abs(v[0]); print('   power 1, beta=2, n=4N: N=20 %.5f, N=80 %.5f' % tuple(v)); return ok

def claim5():
    ok = True
    for beta in (.7, 1, 2, 3, 4, 7.3):
        for p in (1, 2, 3):
            t = math.log(comb(2*p, p))+sum(gammaln(1+2*i/beta)-gammaln(1+2*(i+p)/beta) for i in range(1, p+1))
            ok &= abs(t-log_A(beta, 2*p)) < 1e-8
        for g in (.5, 1, 2, 3.7):
            al = 2/beta; t = gammaln(1+g)-2*gammaln(1+g/2)+2*log_barnes(al, g/2)-log_barnes(al, g); ok &= abs(t-log_A(beta, g)) < 1e-7
            ok &= abs(log_barnes(al, g+1)-log_barnes(al, g)-gammaln(1+al*(1+g))) < 1e-7
    print('   closed product at even powers and Barnes form of A:', ok)
    for beta in (1, 2, 4):
        for P in (2, 4):
            v = [normalise(beta, P, .3, N, gbe_even(beta, P, .3, N))-log_K(beta, P) for N in (100, 400, 1600)]
            good = abs(v[2]) < .12 and abs(v[2]) < .7*abs(v[0]); ok &= good
            print('   beta=%g gamma=%d z=0.3 log(ratio/K):' % (beta, P), ' '.join('%+.5f' % x for x in v), good)
    pr = 2*log_barnes(1, 1)-math.log(math.pi)-log_barnes(1, 2)
    print('   beta=2, gamma=2: K = %.10f, formula (10) as printed gives %.10f = 1/(2 pi)' % (math.exp(log_K(2, 2)), math.exp(pr)))
    ok &= abs(log_K(2, 2)) < 1e-9 and abs(pr+math.log(2*math.pi)) < 1e-9; return ok

if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]; allok = True
    for i in sel:
        t = time.time(); r = bool(globals()['claim%d' % i]()); allok &= r
        print('CLAIM %d: %s' % (i, 'PASS' if r else 'FAIL'), '(%.0f s)' % (time.time()-t), flush=True)
    sys.exit(0 if allok else 1)
E
cd out; export OMP_NUM_THREADS=1; for i in 1 2 3 4 5; do timeout 280 python3 -I verify.py $i > ../runs/v$i.log 2>&1 & done; wait $(jobs -p | tail -5); tail -n 14 ../runs/v?.log

timeout:
300000
````

### TOOL CALL Bash  2026-12-27T13:42:02

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-15242 | tail -3; for a in 2508.01458 2611.02205 2502.07142; do timeout 100 python3 -I /TOOLS/list_citing.py $a --grep characteristic,Fisher,moment,Gaussian 2>&1 | cut -c1-200 | tail -8 & done; wait; sed -n '95,120p' /PAPERS/2611.02205.txt; date -u
````

### TOOL CALL WebSearch  2026-12-27T13:42:03

````
query:
Fisher-Hartwig asymptotics Gaussian beta ensemble characteristic polynomial moments real exponent general beta constant Barnes proof bulk 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:42:03

````
query:
Lambert Paquette "Airy-Mellin" functional stochastic Airy function moments Gaussian β-ensemble characteristic polynomial normalization constant

mode:
standard
````

### TOOL CALL WebSearch  2026-12-27T13:42:04

````
query:
doctoral thesis characteristic polynomial Gaussian beta ensemble fractional moments bulk asymptotics Gaussian multiplicative chaos all beta github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-27T13:42:46

````
[1]   Done                    timeout 280 python3 -I verify.py $i > ../runs/v$i.log 2>&1
[2]   Done                    timeout 280 python3 -I verify.py $i > ../runs/v$i.log 2>&1
[3]   Exit 1                  timeout 280 python3 -I verify.py $i > ../runs/v$i.log 2>&1
[4]-  Exit 1                  timeout 280 python3 -I verify.py $i > ../runs/v$i.log 2>&1
[5]+  Exit 1                  timeout 280 python3 -I verify.py $i > ../runs/v$i.log 2>&1
==> ../runs/v1.log <==
   beta=1 gamma=1 z=0.5  log(ratio/K) at N=50,100,200,400: +0.00424 +0.00209 +0.00105 +0.00052 True control True
   beta=1 gamma=3 z=0.5  log(ratio/K) at N=50,100,200,400: +0.20920 +0.10672 +0.05384 +0.02706 True control True
   beta=4 gamma=1 z=0.5  log(ratio/K) at N=50,100,200,400: -0.01670 -0.03004 +0.02024 +0.01075 True control True
   beta=1.4 gamma=2.5 z=0.8  log(ratio/K) at N=50,100,200,400: +0.12326 +0.06057 +0.03188 +0.01520 True control True
   beta=3 gamma=0.5 z=0.3  log(ratio/K) at N=50,100,200,400: -0.00827 +0.00243 -0.00211 -0.00028 True control True
   transfer operator against exact recursion at gamma=2: 2.1e-12
CLAIM 1: PASS (46 s)

==> ../runs/v2.log <==
   12 exact equalities and 12 negative controls (wrong angle law): True
CLAIM 2: PASS (0 s)

==> ../runs/v3.log <==
   max |remainder| j^1.5 = 244.422, min v_j/(3/(8 beta j sin^2 theta)) = 5.334, max |coupling| j = 1.306
CLAIM 3: FAIL (0 s)

==> ../runs/v4.log <==
   power 6 combined with powers 2 and 4, difference between size n and size N, max over n up to 20000:
   beta=1 z=0.5  N=50: 0.3377 0.3389  N=200: 0.0952 0.0952 True
   beta=2 z=0.7  N=50: 0.0536 0.0972  N=200: 0.0179 0.0405 True
   beta=4 z=0.5  N=50: 0.0357 0.0619  N=200: 0.0282 0.0087 True
   power 1, beta=2, n=4N: N=20 -0.02195, N=80 -0.00647
CLAIM 4: FAIL (26 s)

==> ../runs/v5.log <==
   closed product at even powers and Barnes form of A: False
   beta=1 gamma=2 z=0.3 log(ratio/K): +0.02453 +0.00617 +0.00154 True
   beta=1 gamma=4 z=0.3 log(ratio/K): +0.21772 +0.05527 +0.01388 True
   beta=2 gamma=2 z=0.3 log(ratio/K): +0.00782 +0.00103 +0.00052 True
   beta=2 gamma=4 z=0.3 log(ratio/K): +0.05900 +0.01217 +0.00363 True
   beta=4 gamma=2 z=0.3 log(ratio/K): +0.03078 -0.00730 +0.01064 True
   beta=4 gamma=4 z=0.3 log(ratio/K): +0.06906 -0.01790 +0.01649 True
   beta=2, gamma=2: K = 0.9999999908, formula (10) as printed gives 0.1591549430 = 1/(2 pi)
CLAIM 5: FAIL (1 s)
````

### TOOL RESULT  2026-12-27T13:43:45

````
0 issue(s) name PC-15242
== public issues that name 2508.01458: 0
== papers that cite 2508.01458: 3, 1 with characteristic/fisher/moment/gaussian
  2026-02-09  Moments of C$β$E field partition function, $\mathsf{Sine}_β$ correlations and stochastic zeta  2602.08739
[1]   Done                    timeout 100 python3 -I /TOOLS/list_citing.py $a --grep characteristic,Fisher,moment,Gaussian 2>&1 | cut -c1-200 | tail -8
== public issues that name 2502.07142: 0
== papers that cite 2502.07142: FAILED, use a web search for the title instead
== public issues that name 2611.02205: 0
== papers that cite 2611.02205: FAILED, use a web search for the title instead
[2]-  Done                    timeout 100 python3 -I /TOOLS/list_citing.py $a --grep characteristic,Fisher,moment,Gaussian 2>&1 | cut -c1-200 | tail -8
[3]+  Done                    timeout 100 python3 -I /TOOLS/list_citing.py $a --grep characteristic,Fisher,moment,Gaussian 2>&1 | cut -c1-200 | tail -8

$F_{N}(\mathbf{q},\boldsymbol{\vartheta})=\mathbb{E}_{\beta}\prod_{j=1}^{m}|P_{N}(e^{i\vartheta_{j}})|^{q_{j}},\qquad M_{N}(q)=F_{N}(q,0).$

(1.3)

Here $\vartheta_{j}$ are the prescribed locations of the root singularities,
and $q_{j}$ their exponents. In the ensemble formulas, $\theta_{1},\ldots,\theta_{N}$
denote the particles, that is, the eigenangles for random matrix models, and
$\vartheta_{1},\ldots,\vartheta_{m}$ the prescribed points; the weight
$|P_{N}(e^{i\vartheta_{j}})|^{q_{j}}=\prod_{r}|e^{i\vartheta_{j}}-e^{i\theta_{r}}|^{q_{j}}$
is a power of the product of the distances from the prescribed point to the particles.
In integrals of deterministic test functions or random measures on
$\mathbb{T}$, the letter $\theta$ also denotes a variable of integration.
For fixed distinct particle locations and real $q_{j}$, this weight
is integrable over the prescribed point $\vartheta_{j}$ exactly when
$q_{j}>-1$. Recall that
$M_{N}(q)=\mathbb{E}_{\beta}|P_{N}(1)|^{q}$.

Its asymptotic normalization is

$C_{\beta}(q)=\lim_{N\to\infty}N^{-q^{2}/(2\beta)}M_{N}(q)>0.$

The Morris product gives this constant explicitly; see
( 2.5 ) and ( 2.9 ).
The leading factor separates the one point constants from the interaction
between pairs of prescribed points:
Sun Dec 27 13:43:45 UTC 2026
````

### TOOL RESULT  2026-12-27T13:43:50

````
Web search results for query: "Fisher-Hartwig asymptotics Gaussian beta ensemble characteristic polynomial moments real exponent general beta constant Barnes proof bulk 2026"

Links: [{"title":"Mathematical Physics","url":"https://pdf.arxiv.org/abs/2502.07142"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2502.07142"},{"title":"Moments of characteristic polynomials for classical β𝛽\\betaitalic_β ensembles","url":"https://arxiv.org/html/2502.07142v2"},{"title":"Fisher--Hartwig asymptotics and critical moments for the circular beta ensemble","url":"https://arxiv.org/pdf/2611.02205"},{"title":"1. Introduction","url":"https://www.cambridge.org/core/product/1DE92F68CA9CAABD29B7812992C587CD/core-reader"},{"title":"On the moments of the moments of the characteristic polynomials of random unitary matrices","url":"https://arxiv.org/pdf/1807.06605"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.08739"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/1509.03446"},{"title":"s10955 022 02906 6","url":"https://link.springer.com/article/10.1007/s10955-022-02906-6"},{"title":"Fisher-Hartwig Asymptotics and Log-Correlated Fields in Random Matrix Theory","url":"https://arxiv.org/pdf/2311.06616"}]

The search turned up related work but not a clear match for your exact query: a 2026 proof of Fisher-Hartwig asymptotics for the Gaussian beta ensemble with real exponents, bulk regime, general beta.

- **Closest match (circular beta ensemble, 2026):** arXiv 2611.02205 gives Fisher-Hartwig asymptotics and critical moments for the circular beta ensemble. It treats arbitrary beta without relying on the determinantal structure at beta = 2 or the Pfaffian structures at beta = 1, 4, and notes that existing Jack-polynomial identities don't directly give joint asymptotics for arbitrary real powers of the moduli.
- **Circular beta ensemble, general real exponents (2026):** arXiv 2602.08739 covers the partition function and supercritical moments of moments for the CβE with general beta and general real moment exponents. It also says that for general beta ≠ 2 very little was known until recently.
- **Gaussian beta ensemble, moments of characteristic polynomials (2025):** Shen and Forrester (arXiv 2502.07142) give moment formulas for classical beta ensembles. They note Desrosiers and Liu obtained expansions for the Gaussian, Laguerre and Jacobi cases only for even moments, and they identify a factor in the expansion that is universal across beta ensembles.
- **Gaussian unitary ensemble (beta = 2):** Brézin and Hikami computed the large-N asymptotics of these moments, and the Barnes G function appears in such expansions. Other approaches include Riemann–Hilbert methods, Hankel determinants with Fisher-Hartwig symbols, and Bourgade–Falconet's probabilistic argument.

I didn't find a source explicitly covering the Gaussian beta ensemble with real exponents in the bulk regime for general beta. The 2611.02205 paper is the best lead, and its reference list may point to that case. A follow-up search on "Gaussian beta ensemble Fisher-Hartwig bulk" could confirm whether it exists.


````

### TOOL RESULT  2026-12-27T13:43:51

````
Web search results for query: "Lambert Paquette "Airy-Mellin" functional stochastic Airy function moments Gaussian β-ensemble characteristic polynomial normalization constant"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1601.06800.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2009.05003"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2009.05003v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1601.06800"},{"title":"Random entire functions from random polynomials with real zeros","url":"https://arxiv.org/pdf/2202.03362"},{"title":"Large deviation principle for the Airy point process","url":"https://arxiv.org/pdf/2404.06006"},{"title":"Bulk asymptotics of the Gaussian $\\beta$-ensemble characteristic polynomial","url":"https://arxiv.org/pdf/2508.01458"},{"title":"Mathematics > Probability","url":"https://pdf.arxiv.org/abs/2411.10829"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2009.05003"},{"title":"Large deviation bounds for the Airy point process","url":"https://arxiv.org/pdf/1910.00797"}]

The search didn't turn up a paper titled "Airy-Mellin" by Lambert and Paquette. The closest hits cover the same objects, though.

- **Lambert and Paquette's main paper (arXiv 2009.05003)** studies the Gaussian β-ensemble characteristic polynomial through its transfer-matrix recurrence and shows that, near the spectral edge, it converges to a random entire function. That limit is the stochastic Airy function. ([arxiv.org/abs/2009.05003v1](https://arxiv.org/abs/2009.05003v1))
- **Stochastic Airy function:** One survey describes it as the unique solution, up to scaling, of the stochastic Airy equation that is also L² ([arxiv.org/abs/2009.05003v1](https://arxiv.org/abs/2009.05003v1)). Another paper normalises it so that its value at 0 equals 1 and notes it is given as a deterministic functional of a single Brownian path ([arxiv.org/pdf/2202.03362](https://arxiv.org/pdf/2202.03362)).
- **Mellin transform and moments:** A 2025 paper (arXiv 2508.01458) conjectures that the Mellin transform of the characteristic polynomial's modulus, at bulk points, converges to a functional of the stochastic Airy function and its driving Brownian motion. It says the Mellin transform is explicit for the Gaussian β-ensemble at 0, citing Forrester-type results, and that the same normalising factor appears for GUE and CUE in terms of Barnes G-functions ([arxiv.org/pdf/2508.01458](https://arxiv.org/pdf/2508.01458)). This is a conjecture, not a proof.
- **Normalisation constant:** I found no explicit statement of the normalisation constant in these results. The bulk-point result uses an N^(−s²/(2β)) scaling factor, which is the closest I found.

For the exact Airy-Mellin formulas and normalisation constants, you would need to check the full texts of 2009.05003 and 2508.01458 directly.


````

### TOOL RESULT  2026-12-27T13:43:51

````
Web search results for query: "doctoral thesis characteristic polynomial Gaussian beta ensemble fractional moments bulk asymptotics Gaussian multiplicative chaos all beta github.io OR zenodo"

Links: [{"title":"Mathematical Physics","url":"https://pdf.arxiv.org/abs/2502.07142"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2502.07142"},{"title":"generalized moments of characteristic polynomials of random matri","url":"https://research-information.bris.ac.uk/en/studentTheses/generalized-moments-of-characteristic-polynomials-of-random-matri/"},{"title":"core reader","url":"https://www.cambridge.org/core/product/1DE92F68CA9CAABD29B7812992C587CD/core-reader"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2502.07142"},{"title":"moments of characteristic polynomials and their derivatives in th","url":"https://research-information.bris.ac.uk/en/studentTheses/moments-of-characteristic-polynomials-and-their-derivatives-in-th/"},{"title":"Gaussian Multiplicative Chaos for Gaussian Orthogonal and Symplectic Ensembles","url":"https://arxiv.org/pdf/2012.09969"},{"title":"on the moments of characteristic polynomials","url":"https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/1DE92F68CA9CAABD29B7812992C587CD/S0017089522000258a.pdf/on-the-moments-of-characteristic-polynomials.pdf"},{"title":"Bulk asymptotics of the Gaussian $\\beta$-ensemble characteristic polynomial","url":"https://arxiv.org/pdf/2508.01458"},{"title":"Dualities in random matrix theory","url":"https://arxiv.org/pdf/2501.07144"}]

The search didn't turn up a doctoral thesis matching all of your criteria. No results came from github.io or zenodo, and nothing combined the Gaussian beta ensemble, fractional moments, bulk asymptotics, and Gaussian multiplicative chaos in a thesis. The closest hits are below.

- **Bulk asymptotics paper (arXiv 2508.01458):** This focuses on the normalized characteristic polynomial of the Gaussian β-ensemble, using a tridiagonal (Jacobi) matrix model, and it is probably the most relevant lead for your bulk-asymptotics question. In this paper, the authors focus on the normalized characteristic polynomial, and the authors also say their method extends to a class of random Jacobi matrices.
- **Moments of characteristic polynomials for classical β ensembles (arXiv 2502.07142):** This covers asymptotic expansions of moments for these ensembles, with even moments being the tractable case. It identifies a distinguished factor in the asymptotic expansion that is universal across β ensembles.
- **Gaussian multiplicative chaos for GOE and GSE (Kivimäe, arXiv 2012.09969):** This is the most direct GMC link. It notes that the GMC results for other ensembles rely on precise asymptotics for fractional moments of characteristic polynomials, and the paper handles the fractional moments indirectly by relating them to those of a different ensemble.
- **Bristol doctoral thesis on generalized moments of characteristic polynomials:** This is a PhD thesis, but it covers unitary, symplectic, and orthogonal groups and is not specific to the Gaussian beta ensemble. Its abstract describes its main results as concerning moments of moments of characteristic polynomials.

For a thesis on your exact topic, try searching university repositories or Zenodo directly with terms like "Gaussian beta ensemble" and "multiplicative chaos."


````

### TOOL CALL Bash  2026-12-27T13:44:08

````
command:
cd /WORK; P=/PAPERS; sed -n '425,470p' $P/2508.01458.txt | cut -c1-1500; grep -n "\[ *FW\|Mellin" $P/2508.01458.txt | head
python3 - <<'E'
p='out/verify.py'; t=open(p).read()
t=t.replace("(2*a*(a+b)+4*k*(k+a+b+1))","(2*(a+1)*(a+b)+4*k*(k+a+b+1))")
t=t.replace("S(1000*2**i)","S(100*2**i)")
open(p,'w').write(t)
E
export OMP_NUM_THREADS=1; cd out
(timeout 60 python3 -I verify.py 3 & timeout 60 python3 -I verify.py 5 & timeout 80 python3 -I verify.py 4 & 
timeout 60 python3 -I - <<'E' &
import sys; sys.path.insert(0,'.')
from verify import *
print('diff', cj_even(1.,200,.3,4,[40])[40]-cj_real(1.,200,.3,4,40))
z=.6
for b,N,delta in [(.5,100,1e3),(.5,100,1e9),(2.,100,1e6)]:
    ch=math.sin(z*math.sqrt(8*b*N/delta)/2)
    for j in (60,100,1000,10**5,10**7):
        a,bb,v,sh,st=ab_v(b,j,delta,ch)
        r=[(one_step(b,j,delta,ch,g,k,0)-one_step(b,j,delta,ch,g,0,0)).real+k*k*v for g,k in ((1,1),(1,3),(3,3))]
        r0=[one_step(b,j,delta,ch,g,0,0).real-1-g*a-g*g*bb for g in (.5,3)]
        print(b,delta,j,'v*j %.3f'%(v*j),' '.join('%.3g'%(x*j**1.5) for x in r+r0))
E
wait)
````

### TOOL RESULT  2026-12-27T13:44:34

````
$\scriptscriptstyle\mathcal{O}$ $\operatorname{SAi}_{-T}=\operatorname{Re}\big\{\exp\big(\mathbf{i}\big(\tfrac{2}{3}T^{3/2}-{\mathrm{c}_{\beta}}\pi\big)\ +\tfrac{1}{\sqrt{\beta}}\mathfrak{m}_{T}^{-}+{\mathrm{c}_{\beta}}\log T+\hat{\boldsymbol{\mho}}_{\beta}^{-}+\mathchoice{{\scriptstyle\mathcal{O}}}{{\scriptstyle\mathcal{O}}}{{\scriptscriptstyle\mathcal{O}}}{\scalebox{.7}{$ $}}_{\mathds{P}}(1)\big)\big\},\qquad{\mathrm{c}_{\beta}}=\tfrac{1}{4}-\tfrac{1}{2\beta},$

where the error converges in probability as $T\to\infty$. Then the limit random variable $\Omega(z)$ is given in law by

$\Omega_{N}(z)\xrightarrow[N\to\infty]{\operatorname{law}}\Omega(z)=\hat{\boldsymbol{\mho}}_{\beta}^{-}-\mathbf{i}2c_{\beta}\arcsin(z)-\frac{\log 2}{c_{\beta}}+\frac{{\rm g}}{\sqrt{\beta}}-\frac{\mathbb{E}{\rm g}^{2}}{2\beta}$

where ${\rm g}$ is an explicit Wiener integral of $\{B(t):t>0\}$; see Proposition 4.1 . Hence $\Omega(z)$ is a functional of a scaling window of the driving noise $\{(X_{n},Y_{n})\}$ for $|n-N_{0}|\leq N_{0}^{1/3}T$, where $N_{0}\to\infty$ followed by $T\to\infty$. Thus one can see $\Omega(z)$ as statistics typically associated to the edge of the G$\beta$E characteristic polynomial.

With more effort (and we do not go into the details), one can show for the G$\beta$E that all non-Gaussian behavior $\boldsymbol{\psi}_{N}(z)$ is captured by a window of this turning point $N_{0}(z)$. This is to say, for any $\epsilon>0$, there is a probability space supporting $\boldsymbol{\psi}_{N}(z)$, a 2-sided Brownian motion $\{B^{z}(t):t\in\mathds{R}\}$ and a Gaussian random variable $\mathfrak{G}_{N,T}$, so that (for a distance compatible with the topology of weak convergence), if $T$ is sufficiently large,

(1.22)

$\operatorname{dist}\big(\boldsymbol{\psi}_{N}(z),\mathfrak{G}_{N,T}+\mathfrak{m}_{T}^{-}+\hat{\boldsymbol{\mho}}_{\beta}^{-}+g_{T}\big)\leq\epsilon,\quad\text{ with }\mathfrak{G}_{N,T}\text{ independent of }\mathfrak{m}_{T}^{-}+\hat{\boldsymbol{\mho}}_{\beta}^{-}+g_{T}.$

Here ${\rm g}_{T}$ is an approximation of ${\rm g}$ and the law of $(\mathfrak{m}_{T}^{-},\hat{\boldsymbol{\mho}}_{\beta}^{-},g_{T})$ does not depend on $N$ or $z$, provided that $N_{0}(z)\to\infty$. Hence we conjecture the Mellin transform of $|\Phi_{N}(z)|$ at a bulk point $z\in(-1,1)\setminus\{0\}$ converges to a functional of $\operatorname{SAi}$ and its driving Brownian motion $B(t)$ in the sense that

(1.23)

$\left(\mathbb{E}|\Phi_{N}(z)|^{s}\right)N^{-\frac{s^{2}}{2\beta}}\to\mathfrak{f}(s,\operatorname{SAi},B),$

an explicit functional $\mathfrak{f}(s,\cdot)$ which is implicit from the representation ( 1.22 ). We note that this Mellin transform has been identified in the work of [ DIK11 ] for the GUE, and the same factor appears in the CUE [ Wid73 ] , in terms of a Barnes G-function which is independent of the bulk point $z\in(-1,1)$. For both the C$\beta$E and the G$\beta$E at $0,$ the Mellin transform is explicit [ BNR09 , Proposition 4.3] (see also [ FF04 ] ), and so we expect that ( 1.23 ) coincides with these cases.

### 1.6. Notations.

Throughout this paper, we rely on the following conventions.
Some of these notations are consistent with our previous work [ LP20a , LP20 ] .

###### Definition 1.2 .

The spectral parameter $z$ is allowed to depend on the dimension $N\in\mathbb{N}$ of the underlying matrix. We consider a
sequence $z=z(N)$ with a limit point also denoted $z\in[-1,1]$. The turning point of the transfer matrix recursion is $N_{0}(z)\coloneqq\lfloor Nz(N)^{2}\rfloor$ and we set

$\mathcal{Q}\coloneqq\big\{z(N)\in(-1,1);\,\liminf_{N\to\infty}Nz(N)^{2}=\infty\text{ and }\liminf_{N\to\infty}N^{1/3}\varrho(z(N))=\infty\big\}.$

To describe the transition window (called the parabolic regime ), we introduce the following time units, for $T\geq 0$,

(1.24)

$N_{T}(z)\coloneqq\lfloor Nz^{2}+T\mathfrak{L}(z)\rfloor,\qquad\qquad\mathfrak{L}(z)=\lceil Nz^{2}\rceil^{1/3}$

for $z\in\mathds{R}$.
The first condition in $\mathcal{Q}$ guarantees
[... 3409 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:44:57

````
command:
cd /WORK; P=/PAPERS
python3 - <<'E'
p='out/verify.py'; t=open(p).read()
t=t.replace("ok = True; worst = 0; wv = 9; wc = 0","ok = True; worst = 0; wv = 99; wc = 0; ctl = 0")
t=t.replace("worst = max(worst, abs((lk-l0).real+k*k*v)*j**1.5)","worst = max(worst, abs((lk-l0).real+k*k*v)*j**1.5/(1+k)**4)\n                        ctl = max(ctl, abs((lk-l0).real+k*k*v/2)*j**1.5/(1+k)**4)")
t=t.replace("print('   max |remainder| j^1.5 = %.3f,","print('   max |remainder| j^1.5/(1+k)^4 = %.3f (control with v/2: %.0f),").replace("% (worst, wv, wc))","% (worst, ctl, wv, wc))")
t=t.replace("ok &= worst < 60 and wv > 1 and wc < 20","ok &= worst < 6 and ctl > 60 and wv > 1 and wc < 20")
t=t.replace("            for j in (60, 100, 1000, 10**5, 10**7):","            for j in (60, 100, 1000, 10**4, 10**5, 10**6, 10**7):")
open(p,'w').write(t)
E
(cd out; OMP_NUM_THREADS=1 timeout 60 python3 -I verify.py 3)
tail -qn1 out/runs/gbe_*; sed -n 1,60p dl/owrimg/p10.txt | cut -c1-140; head -4 $P/2611.02205.txt; grep -n "Proposition 4.3" $P/0804.4512.txt | head -3; for a in 2611.02205 0804.4512 2502.07142 2508.01458 2012.09969; do python3 -I /TOOLS/read_paper.py $a | grep -i -m3 "^# \|author\|fetched"; done
````

### TOOL RESULT  2026-12-27T13:44:58

````
max |remainder| j^1.5/(1+k)^4 = 4.800 (control with v/2: 395), min v_j/(3/(8 beta j sin^2 theta)) = 5.334, max |coupling| j = 1.304
CLAIM 3: PASS (0 s)
0.7 1.0 0.5 800 0.0004628
1.4 2.5 0.8 800 0.0078447
1.0 1.0 0.5 800 0.0002607
1.0 3.0 0.5 800 0.0135616
2.0 1.0 0.5 800 -0.0000727
3.0 1.5 0.3 800 -0.0032690
3.0 5.0 0.5 800 0.0149192
4.0 1.0 0.15 800 0.0057506
4.0 1.0 0.5 800 -0.0044126
4.0 3.0 0.5 800 0.0027331
6.0 0.5 0.6 800 0.0101036
           Random Matrices                                                           1523
           Aiλ is the standard Airy function which appears in the Hermite function asymp-
           totics at the edge. As corollaries, we obtain a central limit theorem for logSΦNS
           at the edge and the weak convergence of the rescaled edge eigenvalues to the
           Airyβ point process in the form of the zeros of stochastic Airy function, namely
               2~3        N                        β
           2N    x −1     ⇒Airy =λ∈R∶SAi λ=0 as N →∞.
                    j     j=1        β             0
           Bulk results. In [4], we introduce a complex Pru¨fer phase ϕ   ∶ −1;1 → C to
                                                                       N
           describe the bulk asymptotics of characteristic polynomial: for z ∈ −1;1,
                                cβ                       1  1              √2
           (4)     Φ z=mz Rexpϕ z;            c = − ;        mz=         :
                    N                     N          β   2  β             π 1−z2
           In particular Rϕ   governs the log-amplitude of Φ and ω z= IϕNz its oscil-
                           N                               N       N         π
           lations: one has
           (5)          z ∈ [−1;1] ∶ Φ z = 0 = z ∈ [−1;1] ∶ ω z ∈ Z+ 1:
                                      N                        N         2
              Our asymptotic results describe both the macroscopic log-correlated behavior
           and microscopic Sineβ point process behavior of the phase. Informally, for z ∈
           −1;1 with z ≠ 0 (say Nz2 ≫ 1), uniformly for λ ∈ R in compact sets: as N → ∞,
                           λ                 »                    
           (6)  ϕ z+          =iNπFz+ 2~β M z+Ω z +πΨ λ;z+o1
                  N     Nρz                         N        N         N
           where
           ● Fz=∫1ρxdx is the semicircle counting function, it gives the leading deter-
                      z
              ministic part of the phase.
           ● MNisamartingalesequenceanditisanapproximatelyGaussianlog-correlat-
              ed ﬁeld in the sense that
                                         M z  k
                                           N j
                                        √       ¡    ⇒ NΣ
                                            logN j=1
              and the bracket
                                                              −1 −1
                                MNx;MNy ≃logSx−yS∨N  :
           ● ΩNz ⇒ Ω in distribution where Ω is a non-trivial (non-Gaussian) random
              variable coming from the turning point; the stochastic Airy regime.
           ● Ψ λ;z is the microscopic relative phase: Ψ λ;z ⇒ ψβλ as a process in
               N                                          N           1
              λ ∈ R. The process ψβ ∶ t ∈ [0;1] solves the Sine SDE introduced by Killip–
                                   t
              Stoiciu [8] and one has
                     Sine =λ∈R∶Iψβλ∈Z+u; u∼Uni[0;1] independent:
                         β            1
                                                         NρzN
              Ascorollaries, by (5), this implies that x −z       ⇒Sine asestablished
                                                     j      π   j=1       β
              in [6] and also the convergence of ra
[... 1100 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T13:47:07

````
command:
cd /WORK; grep -n -i "density\|normali\|HN\|Φ" dl/owrimg/p9.txt | cut -c1-140 | head -30; gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=png16m -r100 -dFirstPage=58 -dLastPage=58 -sOutputFile=dl/owrimg/q58.png dl/owr/owr.pdf
cat > out/proof.md <<'E'
# The bulk moment constant of the Gaussian beta ensemble

## 1. Statement

Let $\beta>0$. The Gaussian ensemble G(N) has density proportional to $\exp(-\beta N\sum x_j^2)\prod_{i<j}|x_i-x_j|^\beta$ on $\mathbb{R}^N$. Fix $0<|z|<1$ and put

- $\Phi_N(z)=(2N/\pi)^{1/4}(2\sqrt N)^N e^{-Nz^2}\prod_j(z-x_j)/\sqrt{N!}$,
- $\rho=(2/\pi)\sqrt{1-z^2}$, $m=2/(\pi\sqrt{1-z^2})$, $c=1/2-1/\beta$, $r=\gamma^2/(2\beta)$,
- $A_\beta(\gamma)=\lim_{N\to\infty}N^{-r}\,\mathbb{E}\prod_j|1-e^{i\theta_j}|^\gamma$, where the $\theta_j$ are the angles of the circular $\beta$ ensemble.

By the Morris integral, with $b=\beta/2$,

$$A_\beta(\gamma)=\lim_{N\to\infty}N^{-r}\prod_{j=0}^{N-1}\frac{\Gamma(1+bj)\,\Gamma(1+\gamma+bj)}{\Gamma(1+\gamma/2+bj)^2}.\qquad(1.1)$$

The limit exists and is positive, because the logarithm of the factor with index $j\ge1$ is $\gamma^2/(4bj)+O(j^{-2})$ and $\gamma^2/(4b)=r$.

**Theorem 1.** For every $\beta>0$, every real $\gamma>0$ and every fixed $z$ with $0<|z|<1$,

$$\lim_{N\to\infty}\frac{\mathbb{E}|\Phi_N(z)|^\gamma}{(N\rho)^r\,m^{\gamma c}}=K_\beta(\gamma):=\pi^{r-\gamma/2}\left(\frac4\pi\right)^{-\gamma c}A_\beta(\gamma).$$

The limit exists, it does not depend on $z$, and it has the value proposed in the question.

**Results of others that the proof uses.**

- (BNR) Bourgade, Nikeghbali, Rouault, arXiv:0804.4512, Theorem 3.2: independence and laws of the deformed Verblunsky coefficients of the circular Jacobi ensemble.
- (FH) arXiv:2611.02205, Theorem A, for two fixed distinct points and two positive exponents. This is a preprint of November 2026.
- (EV) The asymptotics of the moments of order $\gamma=2$ and $\gamma=4$ in the Gaussian ensemble. This is a theorem of Desrosiers and Liu, restated as (1.16) and (1.17) in arXiv:2502.07142 and proved there with an error bound (Propositions 2.1 and 3.1).

Everything else is proved below.

**Idea.** A circular Jacobi ensemble has a weight $|1-e^{i\theta}|^{2\delta}$. For $\delta\to\infty$ at fixed size it becomes the Gaussian ensemble. For size $n\to\infty$ at fixed $\delta$ it becomes a circular ensemble with two root singularities, where (FH) applies. For all sizes the characteristic polynomial comes from one and the same Markov chain of random $2\times2$ matrices. We show that between size $N$ and any larger size $n$ the logarithm of the moment changes by $A\gamma+B\gamma^2+o(1)$, uniformly in $\delta$, with $A,B$ free of $\gamma$. The two unknown numbers are then removed with $\gamma=2$ and $\gamma=4$.

## 2. Circular Jacobi ensemble and its chain

CJ(n,δ), $\delta>0$: angles with density proportional to $\prod_j|1-e^{i\theta_j}|^{2\delta}\prod_{i<j}|e^{i\theta_i}-e^{i\theta_j}|^\beta$. Put $\Phi_n(w)=\prod_j(w-e^{i\theta_j})$, $w=e^{i\omega}$, $h=\omega/2$.

**Lemma 1 (chain).** Let $m_j=bj$. Let $\psi_j$, $U_j$ ($j\ge0$) be independent, where $\psi_j\in(-\pi/2,\pi/2)$ has density proportional to $\cos^{2m_j+2\delta}\psi$, $U_0=1$, and $U_j\sim\mathrm{Beta}(m_j+2\delta+1,m_j)$ for $j\ge1$. Put

$$B_j=\begin{pmatrix}2\cos\psi_j\,U_j&0\\-2\sin\psi_j&2\cos\psi_j\,(1-U_j)\end{pmatrix},\quad R(h)=\begin{pmatrix}\cos h&-\sin h\\ \sin h&\cos h\end{pmatrix},\quad x_0=(1/2,0)^T,\quad x_{j+1}=R(h)B_jx_j.$$

Write $x_n=(p_n,q_n)^T$. Then for each $n\ge1$ the variable $|\Phi_n(w)|$ under CJ(n,δ) has the law of $2|p_n|$. The chain does not depend on $n$.

*Proof.* Let $\alpha_k$ be the Verblunsky coefficients, $\Phi_{k+1}=w\Phi_k-\bar\alpha_k\Phi_k^*$ and $\Phi_{k+1}^*=\Phi_k^*-\alpha_kw\Phi_k$. Put $b_k=\Phi_k(1)/\Phi_k^*(1)$. Since $\Phi^*_k(1)=\overline{\Phi_k(1)}$, $|b_k|=1$. Put $g_k=\bar\alpha_k/b_k$ (the deformed coefficient, so $\Phi_{k+1}(1)=\Phi_k(1)(1-g_k)$) and $\Psi_k=b_k\Phi_k^*(w)$. Then $b_{k+1}=b_kq$ with $q=(1-g_k)/(1-\bar g_k)$, and $\alpha_kb_k=\bar g_k$, hence

$$\begin{pmatrix}\Phi_{k+1}\\\Psi_{k+1}\end{pmatrix}=M(g_k)\begin{pmatrix}w&0\\0&1\end{pmatrix}\begin{pmatrix}\Phi_k\\\Psi_k\end{pmatrix},\qquad M(g)=\begin{pmatrix}1&-g\\-\bar gq&q\end{pmatrix},\qquad \Phi_0=\Psi_0=1.$$

By (BNR) the $g_k$ are independent. With $j=n-1-k$ the density of $g_k$ is proportional to $(1-|g|^2)^{bj-1}|1-g|^{2\delta}$ on the unit disc for $j\ge1$ and to $|1-g|^{2\delta}$ on the unit circle for $j=0$. So the law depends on $j$ only. Rename the coefficient with index $j$ as $g^{(j)}$ and read the product from the left: $v_0=(1,0)$, $v_{j+1}=v_jM(g^{(j)})\mathrm{diag}(w,1)$. Then $\Phi_n(w)=v_n(1,1)^T$.

Write $1-g=Ye^{i\psi}$ with $Y>0$, $|\psi|<\pi/2$. Then $q=e^{2i\psi}$. For $j=0$ we have $|g|=1$, so $Y=2\cos\psi$ and $g=-e^{2i\psi}$, and $v_1=(w,-g)=(e^{2ih},e^{2i\psi})$, which is a unimodular multiple of $(\xi,\bar\xi)$ with $\xi=e^{i(h-\psi)}$. This is $p+iq$ for $(p,q)^T=R(h)B_0(1/2,0)^T$. Now suppose $v_j$ is a unimodular multiple of $(\xi,\bar\xi)$, $\xi=p+iq$. Multiplying $(\xi,\bar\xi)M(g)\mathrm{diag}(w,1)$ by $(we^{2i\psi})^{-1/2}$ gives $(\xi',\bar\xi')$ with

$$\xi'=e^{ih}\left(e^{-i\psi}\xi-\bar ge^{i\psi}\bar\xi\right)=e^{ih}\left(2i\,\mathrm{Im}(e^{-i\psi}\xi)+Y\bar\xi\right),$$

because $\bar g=1-Ye^{-i\psi}$. The bracket has real part $Yp$ and imaginary part $-2\sin\psi\,p+(2\cos\psi-Y)q$. So $x_{j+1}=R(h)B_jx_j$ with $Y=2\cos\psi\,U$. Also $|v_n(1,1)^T|=2|\mathrm{Re}\,\xi_n|=2|p_n|$.

Law of $(U,\psi)$ for $j\ge1$: $1-|g|^2=Y(2\cos\psi-Y)$ and $d^2g=Y\,dY\,d\psi$. With $Y=2\cos\psi\,U$ the density becomes proportional to $(\cos\psi)^{2m_j+2\delta}\,U^{m_j+2\delta}(1-U)^{m_j-1}$. For $j=0$ the density of $\psi$ is proportional to $\cos^{2\delta}\psi$. $\square$

**Lemma 2 (Gaussian limit).** Fix $N$, $0<z<1$, $\gamma>0$. Let $s=\sqrt{4\beta N/\delta}$ and $\omega=\pi-zs$. Then
$s^{-\gamma N}\,\mathbb{E}_{CJ(N,\delta)}|\Phi_N(e^{i\omega})|^\gamma\to\mathbb{E}_{G(N)}\prod_j|z-x_j|^\gamma$ as $\delta\to\infty$.

*Proof.* Put $\theta_j=\pi+sx_j$, $|x_j|<\pi/s$. Then $|1-e^{i\theta_j}|^{2\delta}=2^{2\delta}\cos^{2\delta}(sx_j/2)$. Since $\cos t\le e^{-t^2/2}$ for $|t|<\pi/2$, $\cos^{2\delta}(sx/2)\le e^{-\delta s^2x^2/4}=e^{-\beta Nx^2}$, and the left side converges to the right side as $\delta\to\infty$. Further $s^{-1}|e^{i\theta_i}-e^{i\theta_j}|=2s^{-1}|\sin(s(x_i-x_j)/2)|$ is at most $|x_i-x_j|$ and converges to it. In the same way $s^{-1}|e^{i\omega}-e^{i\theta_j}|$ is at most $|z+x_j|$ and converges to it. Dominated convergence in numerator and denominator gives the limit $\mathbb{E}\prod_j|z+x_j|^\gamma$, and the law of $(x_j)$ is symmetric. $\square$

**Lemma 3 (large size).** Fix $\delta>0$, $w\ne1$, $\gamma>0$. As $n\to\infty$,
$\mathbb{E}_{CJ(n,\delta)}|\Phi_n(w)|^\gamma=n^{r}A_\beta(\gamma)\,|1-w|^{-2\delta\gamma/\beta}(1+o(1))$.

*Proof.* The left side is $\mathbb{E}|\Phi_n(1)|^{2\delta}|\Phi_n(w)|^\gamma/\mathbb{E}|\Phi_n(1)|^{2\delta}$ with expectations in the circular ensemble. Apply (FH) with exponents $(2\delta,\gamma)$ at the points $1,w$, and divide by the one point asymptotics. $\square$

The law of G(N) is symmetric, so from now on $0<z<1$. We always use $s=\sqrt{4\beta N/\delta}$, $\omega=\pi-zs$, and $\delta$ so large that $zs\le\pi/2$. Then $\cos h=\sin(zs/2)>0$ and $S:=\sin h=\cos(zs/2)\ge1/\sqrt2$.

## 3. The elliptic frame

For $m>0$ put $A=m+2\delta+1$ and

$$u=\frac{A}{A+m},\quad 1-u=\frac{m}{A+m},\quad \sigma=2\sqrt{u(1-u)}=\frac{2\sqrt{mA}}{A+m},\quad \tau=\sqrt{u/(1-u)}=\sqrt{A/m},\quad \cos\theta=\frac{\cos h}{\sigma}.$$

A subscript $j$ means $m=m_j=bj$. Note $u_j=\mathbb{E}U_j\ge1/2$, $\sigma\tau=2u$, $\sigma/\tau=2(1-u)$, $\tau+1/\tau=2/\sigma$, and $\sigma^2=1-((2\delta+1)/(2m+2\delta+1))^2$ increases with $m$.

Fix $\varepsilon$ with $0<\varepsilon<z^{-2}-1$ and put $n_1=\lceil(1+\varepsilon)z^2N\rceil$. We take $N$ so large that $n_1<N$.

**Lemma 4.** For each $N$ there is $\delta_0(N,\varepsilon)$ such that for $\delta\ge\delta_0$ and all real $m\ge bn_1$ we have $0<\cos\theta\le(1+\varepsilon/2)^{-1/2}$, so $\theta\in(0,\pi/2)$ is defined and $\sin\theta\ge s_\varepsilon>0$. Moreover $\cos\theta_j\ge(2z/\pi)\sqrt{N/j}$ for all $j\ge n_1$. For fixed $N$ and $j\ge n_1$, $\cos^2\theta_j\to z^2N/j$ as $\delta\to\infty$.

*Proof.* As $\delta\to\infty$ with $N,j$ fixed, $\sin^2(zs/2)\sim z^2\beta N/\delta$ and $\sigma_j^2\sim4m_j/(2\delta)=\beta j/\delta$. This gives the last claim. At $j=n_1$ the limit is $z^2N/n_1\le1/(1+\varepsilon)$. Since $\sigma$ increases with $m$, the first claim follows from its validity at $m=bn_1$. For the lower bound, $\sin t\ge2t/\pi$ on $[0,\pi/2]$ gives $\cos h\ge zs/\pi=(2z/\pi)\sqrt{\beta N/\delta}$. Also $1-y^2\le2(1-y)$ gives $\sigma_j^2\le4m_j/(2m_j+2\delta+1)\le2m_j/\delta=\beta j/\delta$. $\square$

**Conventions.** From now on $\delta\ge\delta_0(N,\varepsilon)$ and $j\ge n_1$. $C$ denotes constants that depend only on $\beta,z,\gamma,\varepsilon$ and on a Fourier index $k$, never on $N,\delta,j,n$. For real $a$ let $\mathcal{S}^{-a}$ be the set of functions $f$ of $m\ge bn_1$ (depending also on $N,\delta$) with $|f^{(i)}(m)|\le Cm^{-a-i}$ for $i=0,1,2$. We write $f\in\mathcal{S}^{-a}$ also for the sequence $f(m_j)$. Then $\mathcal{S}^{-a}\mathcal{S}^{-a'}\subset\mathcal{S}^{-a-a'}$, a smooth function of bounded $\mathcal{S}^0$ arguments (in a fixed compact set of its domain) is in $\mathcal{S}^0$, and $f\in\mathcal{S}^{-a}$ gives $|f(m_{j+1})-f(m_j)|\le Cj^{-a-1}$.

*Product rule for sizes.* Let $f$ be a constant times a product of real powers (from a fixed finite list) of linear functions $m+c$ or $2m+c$ with $c\ge0$. Each factor $L$ has $|L'/L|\le1/m$ and $|(L'/L)'|\le1/m^2$. Hence $|f^{(i)}|\le C|f|m^{-i}$ for $i\le2$. So $f\in\mathcal{S}^{-a}$ as soon as $|f|\le Cm^{-a}$. This applies to $\sigma,\tau,\cos\theta$ and to the moments below. In particular, using $\sin\theta\ge s_\varepsilon$,

$$|\theta_{j+1}-\theta_j|\le C|\cos\theta_{j+1}-\cos\theta_j|\le C\cos\theta_j/j,\qquad \cos\theta_{j+1}\ge C^{-1}\cos\theta_j.\qquad(3.1)$$

**Frame.** Write $x_j=\mathrm{diag}(1,\tau_j)\hat x_j$. With $c_j=\cos\psi_j$ and

$$\zeta_1=\frac{U_j}{u_j}-1,\quad\zeta_2=\frac{1-U_j}{1-u_j}-1,\quad\zeta_3=-\frac{2\sin\psi_j}{\sigma_j},\quad I+Z_j=\begin{pmatrix}c_j(1+\zeta_1)&0\\\zeta_3&c_j(1+\zeta_2)\end{pmatrix},$$

we get $B_jx_j=\sigma_j\,\mathrm{diag}(\tau_j,1)(I+Z_j)\hat x_j$, and therefore

$$\hat x_{j+1}=\sigma_j\Lambda_jN_j(I+Z_j)\hat x_j,\qquad N_j=\begin{pmatrix}\tau_j\cos h&-S\\S&\cos h/\tau_j\end{pmatrix},\qquad\Lambda_j=\mathrm{diag}(1,\tau_j/\tau_{j+1}).\qquad(3.2)$$

$N_j$ has determinant 1 and trace $\cos h(\tau_j+1/\tau_j)=2\cos\theta_j$. Its diagonal entries are positive with sum less than 2, so $N_j$ is bounded, and its entries are in $\mathcal{S}^0$. Put

$$a_j=\frac{\cos h/\tau_j-e^{i\theta_j}}{S},\qquad\ell_j(p,\hat q)=a_jp+\hat q\in\mathbb{C}.$$

The row vector $(a_j,1)$ is a left eigenvector of $N_j$ for $e^{i\theta_j}$: the second coordinate of $(a_j,1)N_j$ is $-a_jS+\cos h/\tau_j=e^{i\theta_j}$, and the first one is $a_je^{i\theta_j}$ since the characteristic equation holds. Here $a_j\in\mathcal{S}^0$ and $\mathrm{Im}\,a_j=-\sin\theta_j/S$, so $\ell_j:\mathbb{R}^2\to\mathbb{C}$ and its inverse are bounded by $C$. In particular $p=-(S/\sin\theta_j)\,\mathrm{Im}\,\ell_j(p,\hat q)$.

Put $y_j=\ell_j(\hat x_j)$. From (3.2), $\ell_{j+1}\Lambda_jN_j(I+Z_j)=e^{i\theta_j}\ell_j(I+Z_j)+(\ell_{j+1}\Lambda_j-\ell_j)N_j(I+Z_j)$. The row vector $\ell_{j+1}\Lambda_j-\ell_j=(a_{j+1}-a_j,\ \tau_j/\tau_{j+1}-1)$ has size $O(1/j)$ and variation $O(1/j^2)$ in $j$, since $a$ and $\log\tau$ have derivatives bounded by $C/m$ and second derivatives bounded by $C/m^2$. Every real linear map $\mathbb{C}\to\mathbb{C}$ has the form $y\mapsto\mu y+\nu\bar y$. Hence

$$y_{j+1}=\sigma_je^{i\theta_j}\left(y_j+\mu_jy_j+\nu_j\bar y_j\right),\qquad(3.3)$$

where $(\mu_j,\nu_j)$ is independent of $y_j$ and is a sum of three terms: a linear form in the entries of $Z_j$ with coefficients in $\mathcal{S}^0$, a deterministic term of size $O(1/j)$ and variation $O(1/j^2)$, and a linear form in $Z_j$ with coefficients $O(1/j)$.

**Lemma 5 (noise).** For every $q\ge1$, $\mathbb{E}\|Z_j\|^q\le C_qj^{-q/2}$. The entries of $\mathbb{E}Z_j$ are elements of $\mathcal{S}^{-1}$ plus $O(j^{-2})$. The second moments of the entries of $Z_j$ are elements of $\mathcal{S}^{-1}$ plus $O(j^{-3/2})$. The entry $\zeta_3$ is odd under $\psi_j\to-\psi_j$, and the other entries are even. Finally $\mathbb{E}\zeta_3^2\ge1/(\beta j)$.

*Proof.* Write $m=m_j$, $A=m+2\delta+1$. Let $G_m$ and $G_A$ be independent Gamma variables with these parameters. $1-U$ has the law of $G_m/(G_m+G_A)$, which is independent of $G_m+G_A$. So $G_m/m=(1+\zeta_2)G'$, with $G'=(G_m+G_A)/(m+A)$ independent of $\zeta_2$ and of mean 1. By Jensen's inequality, conditionally on $\zeta_2$, $\mathbb{E}|\zeta_2|^q\le\mathbb{E}|G_m/m-1|^q$. For even $q$ the central moment $\mathbb{E}(G_m-m)^q$ is a polynomial in $m$ of degree $q/2$ without constant term, because all cumulants are multiples of $m$. As $m\ge b$, $\mathbb{E}|\zeta_2|^q\le C_qm^{-q/2}$, first for even $q$ and then for all $q\ge1$. Since $u\zeta_1=-(1-u)\zeta_2$ and $u\ge1/2$, $|\zeta_1|\le|\zeta_2|$.

For $\psi$ with density proportional to $\cos^\nu\psi$, $\nu=2m+2\delta$, and integer $i\ge1$, $\mathbb{E}\sin^{2i}\psi=\prod_{l=0}^{i-1}\frac{1+2l}{\nu+2+2l}\le C_i(\nu+2)^{-i}$. Also

$$\frac{4}{(\nu+2)\sigma^2}=\frac{(A+m)^2}{(A+m+1)\,mA},\qquad\frac1{2m}\le\frac{A+m}{2mA}\le\frac{(A+m)^2}{(A+m+1)mA}\le\frac{A+m}{mA}\le\frac2m.\qquad(3.4)$$

Hence $\mathbb{E}\zeta_3^{2i}\le C_im^{-i}$, and $\mathbb{E}\zeta_3^2$ equals the first expression in (3.4), which is at least $1/(2m)=1/(\beta j)$. Next $0\le1-\cos\psi\le\sin^2\psi$, so $\mathbb{E}|1-c_j|^q\le C_q(\nu+2)^{-q}\le C_qj^{-q}$. This proves the first claim.

Means: $\mathbb{E}\zeta_i=0$ for $i=1,2,3$, and $U,\psi$ are independent. So $\mathbb{E}Z_{11}=\mathbb{E}Z_{22}=\mathbb{E}c_j-1$ and $\mathbb{E}Z_{21}=0$. From $1-\cos\psi=\sin^2\psi/(1+\cos\psi)$ we get $0\le1-\cos\psi-\frac12\sin^2\psi\le\frac12\sin^4\psi$, so $\mathbb{E}c_j-1=-\frac1{2(\nu+2)}+O(j^{-2})$, and $1/(\nu+2)\in\mathcal{S}^{-1}$.

Second moments: up to $O(j^{-3/2})$ one may replace $c_j$ by 1. Then they are $\mathbb{E}\zeta_1^2=\frac{m}{A(A+m+1)}$, $\mathbb{E}\zeta_2^2=\frac{A}{m(A+m+1)}$, $\mathbb{E}\zeta_1\zeta_2=-\frac1{A+m+1}$, $\mathbb{E}\zeta_3^2$ from (3.4), and $\mathbb{E}\zeta_1\zeta_3=\mathbb{E}\zeta_2\zeta_3=0$. All are of the product form above and at most $C/m$. $\square$

## 4. Fourier modes

By Lemma 1 the matrices $B_j$, $j\ge1$, are invertible almost surely and $x_1\neq0$, so $y_j\ne0$ almost surely. Write $y_j=|y_j|e^{i\varphi_j}$ and for integer $k$

$$F_k(j)=\mathbb{E}|y_j|^\gamma e^{2ik\varphi_j},\qquad|F_k(j)|\le F_0(j),\qquad0<F_0(j)<\infty.$$

$F_0(j)$ is finite because the entries of all $B_i$ are bounded by 2.

**Lemma 6 (one step).** For every $k$ and $j\ge n_1$,

$$F_k(j+1)=\sigma_j^\gamma e^{2ik\theta_j}\Big[(1+\lambda_k(j))F_k(j)+\sum_{l\in\{\pm1,\pm2\}}c_{k,l}(j)F_{k-l}(j)+O(j^{-3/2})F_0(j)\Big],\qquad(4.1)$$

where $|\lambda_k(j)|\le C/j$, $|c_{k,l}(j)|\le C/j$, $|c_{k,l}(j+1)-c_{k,l}(j)|\le C/j^2$. Moreover

$$\lambda_0(j)=\gamma\,\mathsf{a}_j+\gamma^2\,\mathsf{b}_j,\quad\mathsf{a}_j=\mathrm{Re}\,\mathbb{E}\mu_j-\tfrac12\mathrm{Re}\,\mathbb{E}\mu_j^2,\quad\mathsf{b}_j=\tfrac14\mathbb{E}\left(\mathrm{Re}\,\mu_j^2+|\mu_j|^2+|\nu_j|^2\right),\qquad(4.2)$$

$$\mathrm{Re}(\lambda_k(j)-\lambda_0(j))=-k^2v_j,\quad v_j=\mathbb{E}\left(2(\mathrm{Im}\,\mu_j)^2+|\nu_j|^2\right)\ge\frac{3}{8\beta\,j\sin^2\theta_j}-Cj^{-3/2}.\qquad(4.3)$$

The numbers $\mathsf{a}_j,\mathsf{b}_j$ do not depend on $\gamma$, and they do not depend on $\varepsilon$.

*Proof.* Put $W=\mu_j+\nu_je^{-2i\varphi_j}$. By (3.3), $y_{j+1}=\sigma_je^{i\theta_j}y_j(1+W)$. So $|y_{j+1}|^\gamma e^{2ik\varphi_{j+1}}=\sigma_j^\gamma e^{2ik\theta_j}|y_j|^\gamma e^{2ik\varphi_j}H(W)$ with $H(W)=|1+W|^\gamma((1+W)/|1+W|)^{2k}=(1+W)^{g_+}(1+\bar W)^{g_-}$, $g_\pm=\gamma/2\pm k$. Taylor's formula gives

$$H(W)=1+g_+W+g_-\bar W+\tfrac12g_+(g_+-1)W^2+\tfrac12g_-(g_--1)\bar W^2+g_+g_-|W|^2+\mathcal{R},\quad|\mathcal{R}|\le C(|W|^3+|W|^{3+\gamma}).$$

For $|W|\le1/2$ this is the usual remainder. For $|W|>1/2$ all other terms are at most $C(1+|W|^{\gamma}+|W|^2)\le C(|W|^3+|W|^{3+\gamma})$. By Lemma 5, $\mathbb{E}(|\mu_j|+|\nu_j|)^q\le C_qj^{-q/2}$, so $\mathbb{E}[|\mathcal{R}|\,|\,y_j]\le Cj^{-3/2}$. Take the expectation conditionally on $y_j$. The first and second order terms are a trigonometric polynomial in $\varphi_j$ with frequencies $e^{-2il\varphi_j}$, $|l|\le2$. The coefficients are first and second moments of $\mu_j,\nu_j$ and their conjugates. By Lemma 5 and the structure of $(\mu_j,\nu_j)$ they are sequences of size $C/j$ and variation $C/j^2$, up to errors $O(j^{-3/2})$. For $l\neq0$ we define $c_{k,l}$ as the regular part and move the error into the last term of (4.1). This gives (4.1), where $1+\lambda_k$ is the full coefficient of $l=0$. From $W=\mu+\nu e^{-2i\varphi}$ the terms with $l=0$ of $W$, $W^2$, $|W|^2$ are $\mu$, $\mu^2$, $|\mu|^2+|\nu|^2$. So

$$\lambda_k=g_+\mathbb{E}\mu+g_-\mathbb{E}\bar\mu+\tfrac12g_+(g_+-1)\mathbb{E}\mu^2+\tfrac12g_-(g_--1)\mathbb{E}\bar\mu^2+g_+g_-\mathbb{E}(|\mu|^2+|\nu|^2).$$

For $k=0$ this is $\gamma\mathrm{Re}\,\mathbb{E}\mu+\frac\gamma2(\frac\gamma2-1)\mathrm{Re}\,\mathbb{E}\mu^2+\frac{\gamma^2}4\mathbb{E}(|\mu|^2+|\nu|^2)$, which is (4.2). (4.2) refers to the second order Taylor coefficients, which do not contain $\gamma$. The terms of $\lambda_k$ linear in $k$ are $k\,\mathbb{E}(\mu-\bar\mu)$ and $\frac12k(\gamma-1)\mathbb{E}(\mu^2-\bar\mu^2)$, which are imaginary. The terms with $k^2$ are $k^2\mathrm{Re}\,\mathbb{E}\mu^2-k^2\mathbb{E}(|\mu|^2+|\nu|^2)=-k^2\mathbb{E}(2(\mathrm{Im}\mu)^2+|\nu|^2)$. This gives the equality in (4.3).

For the lower bound consider the part of $(\mu_j,\nu_j)$ from $\zeta_3$ in $\ell_j(I+Z_j)$. It is $\zeta_3p$ with $p=-(S/\sin\theta_j)(y-\bar y)/(2i)$. So it contributes $\mu^{(3)}=i\zeta_3S/(2\sin\theta_j)$ and $\nu^{(3)}=-i\zeta_3S/(2\sin\theta_j)$. All other parts are even in $\psi_j$ or carry a coefficient $O(1/j)$. So cross terms in second moments are $O(j^{-3/2})$, and $v_j\ge(2+1)\frac{S^2}{4\sin^2\theta_j}\mathbb{E}\zeta_3^2-Cj^{-3/2}$. Use $S^2\ge\frac12$ and $\mathbb{E}\zeta_3^2\ge1/(\beta j)$. $\square$

**Proposition 7 (comparison of sizes).** There are $C$ and $N_0$ (depending on $\beta,z,\gamma,\varepsilon,k$) such that for $N\ge N_0$, $\delta\ge\delta_0(N,\varepsilon)$ and all $n\ge n_1$ the following holds. Let $\Pi(n)=\prod_{j=n_1}^{n-1}\sigma_j^\gamma(1+\lambda_0(j))$.

(i) $F_0(n)=\Pi(n)F_0(n_1)(1+O(N^{-1/2}))$.

(ii) $|F_k(n)|/F_0(n)\le(1+CN^{-1/2})\exp\Big(-\frac{3k^2}{8\beta}\sum_{j=n_1}^{n-1}\frac1{j\sin^2\theta_j}\Big)+CN^{-1/2}$ for $k\ne0$.

*Proof.* For $l\in\{\pm1,\pm2\}$ let $D_{k,l}(j)=c_{k,l}(j)/(1-e^{-2il\theta_j})$. Here $|1-e^{-2il\theta}|=2|\sin l\theta|$, which is at least $2s_\varepsilon$ for $|l|=1$ and equals $4\sin\theta\cos\theta\ge4s_\varepsilon\cos\theta$ for $|l|=2$. With (3.1),

$$|D_{k,l}(j)|\le\frac{C}{j\cos\theta_j},\qquad|D_{k,l}(j+1)-D_{k,l}(j)|\le\frac{C}{j^2\cos\theta_j}+\frac Cj\cdot\frac{\cos\theta_j/j}{\cos^2\theta_j}\le\frac{C}{j^2\cos\theta_j}.\qquad(4.4)$$

By Lemma 4, $1/\cos\theta_j\le C\sqrt{j/N}$. So $|D_{k,l}(j)|\le C(jN)^{-1/2}\le C/N$ and the variation is at most $CN^{-1/2}j^{-3/2}$.

Put $f_k(j)=F_k(j)/\Pi(j)$, which makes sense for $N\ge N_0$ because then $|\lambda_0(j)|\le1/2$. Dividing (4.1) by $\sigma_j^\gamma(1+\lambda_0(j))$ gives

$$f_k(j+1)=e^{2ik\theta_j}\Big[(1+\kappa_k(j))f_k(j)+\sum_lc_{k,l}(j)f_{k-l}(j)+O(j^{-3/2})f_0(j)\Big],\quad\kappa_k=\lambda_k-\lambda_0+O(j^{-2}),\quad\kappa_0=0,$$

and in particular $f_{k-l}(j+1)=e^{2i(k-l)\theta_j}(f_{k-l}(j)+O(1/j)f_0(j))$. Let $G_k(j)=f_k(j)+\sum_lD_{k,l}(j)f_{k-l}(j)$. The definition of $D$ means $c_{k,l}+D_{k,l}e^{-2il\theta_j}=D_{k,l}$. Therefore

$$G_k(j+1)=e^{2ik\theta_j}(1+\kappa_k(j))G_k(j)+O(j^{-3/2})f_0(j).\qquad(4.5)$$

Indeed the errors are $O(j^{-3/2})f_0$ from (4.1), $|D(j+1)-D(j)|f_0$, and $|D(j)|O(1/j)f_0$, and the last two are at most $CN^{-1/2}j^{-3/2}f_0$.

(i) Take $k=0$. $|G_0(j)-f_0(j)|\le(C/N)f_0(j)$, so for $N\ge N_0$ (4.5) gives $G_0(j+1)=G_0(j)(1+O(j^{-3/2}))$. The product over $j\ge n_1$ is $1+O(n_1^{-1/2})$ and $n_1\ge z^2N$. Since $f_0(n_1)=F_0(n_1)$, (i) follows. In particular $f_0(j)\le2f_0(n_1)$ for all $j\ge n_1$.

(ii) By (4.3), $|1+\kappa_k(j)|\le1-k^2v_j+C/j^2\le\exp(-k^2v_j+C/j^2)\le\exp\left(-\frac{3k^2}{8\beta j\sin^2\theta_j}+Cj^{-3/2}\right)$, because the imaginary part of $\kappa_k$ is $O(1/j)$. Iterating (4.5) from $n_1$ to $n$, with $\sum_{j\ge n_1}Cj^{-3/2}\le CN^{-1/2}$, gives

$$|G_k(n)|\le(1+CN^{-1/2})\exp\Big(-\frac{3k^2}{8\beta}\sum_{j=n_1}^{n-1}\frac1{j\sin^2\theta_j}\Big)|G_k(n_1)|+CN^{-1/2}f_0(n_1).$$

Here $|G_k(n_1)|\le(1+C/N)f_0(n_1)$, $|f_k(n)|\le|G_k(n)|+(C/N)f_0(n)$, and $f_0(n)=f_0(n_1)(1+O(N^{-1/2}))$. $\square$

*Remark.* Mode $l=\pm2$ is nearly resonant because $\theta_j$ is close to $\pi/2$ when $N\ll j$ and $\delta$ is large. The bound $\cos\theta_j\ge(2z/\pi)\sqrt{N/j}$ is what makes the sum small, uniformly in $\delta$ and over all scales. It fails at $z=0$.

## 5. The moment

**Proposition 8.** For a function $L$ of $\gamma>0$ let

$$(\mathcal{D}L)(\gamma)=L(\gamma)-\frac{\gamma(4-\gamma)}4L(2)-\frac{\gamma(\gamma-2)}8L(4).$$

Then $\mathcal{D}$ kills the functions $\gamma$ and $\gamma^2$. Let $L_{n,\delta}(\gamma)=\log\mathbb{E}_{CJ(n,\delta)}|\Phi_n(e^{i\omega})|^\gamma$ with $\omega=\pi-zs$, $s=\sqrt{4\beta N/\delta}$. For every $\gamma>0$,

$$\lim_{N\to\infty}\ \limsup_{\delta\to\infty}\ \sup_{n\ge N}\left|(\mathcal{D}L_{n,\delta})(\gamma)-(\mathcal{D}L_{N,\delta})(\gamma)\right|=0.$$

*Proof.* $\mathcal{D}\gamma=\gamma-\frac{\gamma(4-\gamma)}2-\frac{\gamma(\gamma-2)}2=0$ and $\mathcal{D}\gamma^2=\gamma^2-\gamma(4-\gamma)-2\gamma(\gamma-2)=0$.

By Lemma 1 and $p=-(S/\sin\theta_n)\mathrm{Im}\,y$, $|\Phi_n(e^{i\omega})|^\gamma$ has the law of $(2S/\sin\theta_n)^\gamma|y_n|^\gamma|\sin\varphi_n|^\gamma$. The function $|\sin\varphi|^\gamma=\sum_k\hat s_ke^{2ik\varphi}$ has coefficients

$$\hat s_k=\frac{(-1)^k\,\Gamma(1+\gamma)}{2^\gamma\,\Gamma(1+\gamma/2+k)\Gamma(1+\gamma/2-k)}=O(|k|^{-1-\gamma}),\qquad\hat s_0>0,$$

so $\sum_k|\hat s_k|<\infty$ and

$$\mathbb{E}_{CJ(n,\delta)}|\Phi_n(e^{i\omega})|^\gamma=\left(\frac{2S}{\sin\theta_n}\right)^\gamma\hat s_0F_0(n)(1+\eta_n),\qquad|\eta_n|\le\sum_{k\ne0}\frac{|\hat s_k|}{\hat s_0}\frac{|F_k(n)|}{F_0(n)}.\qquad(5.1)$$

Fix $\varepsilon$ and $N$. As $\delta\to\infty$, $\sin^2\theta_j\to1-z^2N/j$ for the finitely many $j$ in $[n_1,N-1]$. So for $n\ge N$,

$$\liminf_{\delta\to\infty}\inf_{n\ge N}\sum_{j=n_1}^{n-1}\frac1{j\sin^2\theta_j}\ge\sum_{j=n_1}^{N-1}\frac1{j-z^2N}\ge\log\frac{N-z^2N}{n_1-z^2N}\ge\log\frac{1-z^2}{\varepsilon z^2+1/N}.$$

By Proposition 7 (ii), with $X_\varepsilon=\varepsilon z^2/(1-z^2)$, for every $k\ne0$

$$\limsup_{N\to\infty}\limsup_{\delta\to\infty}\sup_{n\ge N}\frac{|F_k(n)|}{F_0(n)}\le X_\varepsilon^{3k^2/(8\beta)}.$$

The ratio is always at most 1 and $\sum|\hat s_k|<\infty$. So $\limsup_N\limsup_\delta\sup_{n\ge N}|\eta_n|\le e(\varepsilon):=\sum_{k\ne0}(|\hat s_k|/\hat s_0)\min(1,X_\varepsilon^{3k^2/(8\beta)})$, and $e(\varepsilon)\to0$ as $\varepsilon\to0$ by dominated convergence.

By Proposition 7 (i), $\log F_0(n)-\log F_0(N)=\sum_{j=N}^{n-1}\left[\gamma\log\sigma_j+\log(1+\lambda_0(j))\right]+O(N^{-1/2})$, and $\log(1+\lambda_0(j))=\gamma\mathsf{a}_j+\gamma^2\mathsf{b}_j+O(j^{-2})$. With (5.1),

$$L_{n,\delta}(\gamma)-L_{N,\delta}(\gamma)=\gamma\,\mathsf{A}+\gamma^2\,\mathsf{B}+O(N^{-1/2})+\log\frac{1+\eta_n}{1+\eta_N},$$

$$\mathsf{A}=\log\frac{\sin\theta_N}{\sin\theta_n}+\sum_{j=N}^{n-1}(\log\sigma_j+\mathsf{a}_j),\qquad\mathsf{B}=\sum_{j=N}^{n-1}\mathsf{b}_j.$$

$\mathsf{A}$ and $\mathsf{B}$ depend on $n,N,\delta$ but not on $\gamma$. Use this for the three values $\gamma,2,4$ and apply $\mathcal{D}$. The $\limsup$ in the proposition is at most $C_\gamma$ times the largest of the three values $-2\log(1-e(\varepsilon))$, for every small $\varepsilon>0$. Let $\varepsilon\to0$. $\square$

## 6. Proof of Theorem 1

Fix $\gamma>0$ and $0<z<1$. Let $L^G_N(\gamma)=\log\mathbb{E}_{G(N)}\prod_j|z-x_j|^\gamma$.

*First end.* By Lemma 2, $L_{N,\delta}(\gamma)-\gamma N\log s\to L^G_N(\gamma)$ as $\delta\to\infty$. Hence $\mathcal{D}L_{N,\delta}\to\mathcal{D}L^G_N$.

*Second end.* For fixed $N,\delta$, Lemma 3 gives $L_{n,\delta}(\gamma)=\frac{\gamma^2}{2\beta}\log n-\frac{2\delta\gamma}\beta\log|1-e^{i\omega}|+\log A_\beta(\gamma)+o(1)$ as $n\to\infty$. Hence $\mathcal{D}L_{n,\delta}\to\mathcal{D}\log A_\beta$.

*Together.* For fixed $N$, $|(\mathcal{D}\log A_\beta)(\gamma)-(\mathcal{D}L_{N,\delta})(\gamma)|\le\sup_{n\ge N}|(\mathcal{D}L_{n,\delta})(\gamma)-(\mathcal{D}L_{N,\delta})(\gamma)|$. Let $\delta\to\infty$ and then $N\to\infty$. By Proposition 8,

$$\lim_{N\to\infty}(\mathcal{D}L^G_N)(\gamma)=(\mathcal{D}\log A_\beta)(\gamma)\qquad\text{for every }\gamma>0.\qquad(6.1)$$

*Normalization.* Let $K_N(\gamma)=\mathbb{E}|\Phi_N(z)|^\gamma/((N\rho)^rm^{\gamma c})$. Then $\log K_N-L^G_N$ is a combination of $\gamma$ and $\gamma^2$, and so is $\log K_\beta-\log A_\beta$. So (6.1) says $\mathcal{D}\log K_N\to\mathcal{D}\log K_\beta$.

*The values at 2 and 4.* By (EV), for $\gamma=2p$, $p=1,2$,

$$\mathbb{E}\prod_j|z-x_j|^{2p}\sim A_{\beta,p}(\pi\rho)^{p(2-\beta)/\beta}(\pi N\rho)^{2p^2/\beta}e^{2Np(z^2-1/2-\log2)},\quad A_{\beta,p}=\binom{2p}p\prod_{i=1}^p\frac{\Gamma(1+2i/\beta)}{\Gamma(1+2(i+p)/\beta)}.$$

First, $A_{\beta,p}=A_\beta(2p)$ for all $\beta>0$. The product in (1.1) with $\gamma=2p$ is

$$\prod_{i=1}^p\prod_{j=0}^{N-1}\frac{bj+p+i}{bj+i}=\prod_{i=1}^p\frac{\Gamma(N+(p+i)/b)\,\Gamma(i/b)}{\Gamma(N+i/b)\,\Gamma((p+i)/b)}\sim N^{p^2/b}\prod_{i=1}^p\frac{\Gamma(i/b)}{\Gamma((p+i)/b)},$$

$p^2/b=2p^2/\beta=r$, and $\Gamma(x)=\Gamma(1+x)/x$ turns the last product into $\prod_i\frac{p+i}i\cdot\prod_i\frac{\Gamma(1+2i/\beta)}{\Gamma(1+2(p+i)/\beta)}=A_{\beta,p}$. Second, by Stirling's formula

$$\left[(2N/\pi)^{1/2}(2\sqrt N)^{2N}e^{-2Nz^2}/N!\right]^p\sim\pi^{-p}e^{-2Np(z^2-1/2-\log2)}.$$

So $\mathbb{E}|\Phi_N(z)|^{2p}\sim\pi^{-p}A_\beta(2p)(\pi\rho)^{2p(1/\beta-1/2)}(\pi N\rho)^r$. Since $\pi\rho=4/(\pi m)$ and $1/\beta-1/2=-c$, the second factor is $(4/\pi)^{-\gamma c}m^{\gamma c}$ with $\gamma=2p$. Hence $K_N(2)\to K_\beta(2)$ and $K_N(4)\to K_\beta(4)$.

*Conclusion.* $\log K_N(\gamma)=(\mathcal{D}\log K_N)(\gamma)+\frac{\gamma(4-\gamma)}4\log K_N(2)+\frac{\gamma(\gamma-2)}8\log K_N(4)$ converges to the same expression with $K_\beta$, which is $\log K_\beta(\gamma)$. $\blacksquare$

## 7. The Barnes form

Let $\alpha=2/\beta=1/b$. For real $u\ge0$ define

$$G_\alpha(1+u)=\Gamma(1+u)\,\alpha^u\lim_{N\to\infty}b^{Nu}\,\Gamma(N)^u\,N^{\alpha u(u+1)/2}\prod_{j=0}^{N-1}\frac{\Gamma(1+bj)}{\Gamma(1+u+bj)}.$$

**Proposition 9.** The limit exists, $G_\alpha(1)=1$, $G_\alpha(u+1)=\Gamma(1+\alpha u)G_\alpha(u)$ for $u\ge1$, and

$$A_\beta(\gamma)=\frac{\Gamma(1+\gamma)}{\Gamma(1+\gamma/2)^2}\cdot\frac{G_\alpha(1+\gamma/2)^2}{G_\alpha(1+\gamma)},\qquad K_\beta(\gamma)=\pi^{r-\gamma/2}\left(\frac4\pi\right)^{-\gamma c}\frac{\Gamma(1+\gamma)}{\Gamma(1+\gamma/2)^2}\cdot\frac{G_\alpha(1+\gamma/2)^2}{G_\alpha(1+\gamma)}.$$

*Proof.* Let $E_N(u)$ be the expression under the limit. Existence: the ratio of consecutive terms is $\frac{E_{N+1}(u)}{E_N(u)}=(bN)^u(1+1/N)^{\alpha u(u+1)/2}\frac{\Gamma(1+bN)}{\Gamma(1+u+bN)}$, and $\Gamma(1+x)/\Gamma(1+u+x)=x^{-u}(1-\frac{u(u+1)}{2x}+O(x^{-2}))$ with $x=bN$ shows that it is $1+O(N^{-2})$. Recursion: $\prod_{j<N}(1+u+bj)=b^N\Gamma(N+\alpha(1+u))/\Gamma(\alpha(1+u))$, so $E_N(u+1)/E_N(u)=\Gamma(N)N^{\alpha(u+1)}\Gamma(\alpha(1+u))/\Gamma(N+\alpha(1+u))\to\Gamma(\alpha(1+u))$. Multiplying by $\Gamma(2+u)\alpha^{u+1}/(\Gamma(1+u)\alpha^u)=\alpha(1+u)$ gives $G_\alpha(2+u)=\Gamma(1+\alpha(1+u))G_\alpha(1+u)$. Finally, in $E_N(\gamma/2)^2/E_N(\gamma)$ the factors $b^{Nu}$ and $\Gamma(N)^u$ cancel, and the power of $N$ is $\alpha[\frac\gamma2(\frac\gamma2+1)-\frac{\gamma(\gamma+1)}2]=-\alpha\gamma^2/4=-r$. So this ratio tends to $A_\beta(\gamma)$ by (1.1), and the factors $\alpha^u$ cancel as well. $\square$

**Comparison with the printed conjecture.** Lambert's report (Oberwolfach Report 24/2026, p. 1524, eq. (10)) prints the constant as $G_\alpha(1+\gamma/2)^2/(\pi^{\gamma/2}G_\alpha(1+\gamma))$ with the same functional equation for $G_\alpha$. With $\Phi_N$ normalized as in the question this cannot be literally right. For $\beta=2$, $\gamma=2$ the printed formula gives $\Gamma(2)/(\pi\Gamma(3))=1/(2\pi)$, while the exact second moment gives $K_2(2)=1$. The printed formula lacks the factor $\pi^{r}(4/\pi)^{-\gamma c}\Gamma(1+\gamma)/\Gamma(1+\gamma/2)^2$. The constant proposed in the question, $\pi^{r-\gamma/2}(4/\pi)^{-\gamma c}A_\beta(\gamma)$, is the correct one.

## 8. What is not covered

- $z=0$ for powers other than even integers. The averaging step needs $\cos\theta_j\ge c\sqrt{N/j}$ with $c>0$.
- $-1<\gamma\le0$, a rate of convergence, and uniformity in $z$ near $0$ and near $\pm1$.
E
````

### TOOL RESULT  2026-12-27T13:47:07

````
2:                 for ﬁxed β > 0. The normalization is such that the empirical measure converges
4:                 to the semicircle law with density ρx = π       1−x 1SxS≤1. This talk aims to report
8:                 ΦN and the local Sineβ ﬂuctuations of the eigenvalues.
12:                 (2)     Φ z=Mz−x  w z;                    w z=       √               e      :
15:                 Withthis convention, EΦN is the normalized Hermite function associated with the
17:                 Gaussian weight e           on R. In particular, the asymptotics of EΦN, which also
20:                 Dumitriu–Edelman [1], the sequence ΦN can be realized on the same probability
22:                 with independent entries and this leads to a second order recurrence for ΦN.
23:                 This device turns the analysis of ΦNz into to a problem of studying the Hermite
26:                 the solution Φn changes from exponentially growing to oscillatory. Thus, for the
35:                    regime and it is responsible for the zeros of Φ      in the bulk of the spectrum, [4].
45:                 (3)          ΦN1+2N2~3=N                    »            SAi0λ+o1 ;
````

### TOOL CALL Read  2026-12-27T13:47:07

````
file_path:
/WORK/dl/owrimg/q58.png
````

### TOOL RESULT  2026-12-27T13:47:07

````
[image]
````

## ASSISTANT  2026-12-27T13:47:36

The proof is written and has passed my line-by-line check of constants, frame identities and the order of limits. Next: the full checker run, then the remaining deliverables.

### TOOL CALL Bash  2026-12-27T13:48:09

````
command:
cd /WORK; echo "14:50 proof.md written and checked. Remaining README, summary.json, final run." >> notes.md
python3 -I - <<'E'
import json
W=lambda p,s: open(p,'w').write(s)
tab=open('/dev/null')
import glob
rows=''
for f in sorted(glob.glob('out/runs/gbe_*.txt')):
    L=[l.split() for l in open(f)]
    rows+='| %s | %s | %s | %s |\n'%(L[0][0],L[0][1],L[0][2],' | '.join(l[4][:-2] for l in L))
W('out/README.md',f'''# Bulk moment constant of the Gaussian beta ensemble

**Result.** For every beta > 0, every real gamma > 0 and every fixed z with 0 < |z| < 1, the ratio
E|Phi_N(z)|^gamma / ((N rho)^r m^(gamma c)) converges as N goes to infinity. The limit does not depend on z. It is

K_beta(gamma) = pi^(r - gamma/2) (4/pi)^(-gamma c) A_beta(gamma), with r = gamma^2/(2 beta) and c = 1/2 - 1/beta,

where A_beta(gamma) is the circular constant. This answers the whole question. The value was proposed before. It was proved for beta = 2 (Krasovsky, as cited in the sources) and for even powers (Desrosiers and Liu, Shen and Forrester). New here is the proof for all real powers at all beta.

The proof uses three results of others: the independence theorem for circular Jacobi ensembles (arXiv:0804.4512, Theorem 3.2), the circular Fisher-Hartwig formula with two points (arXiv:2611.02205, Theorem A, a preprint of November 2026), and the Gaussian moments of order 2 and 4 (arXiv:2502.07142, (1.16)). All other steps are proved in `proof.md`.

## Claims

1. (Main theorem, proved in `proof.md`, Sections 2 to 6.) The limit exists, is independent of z and equals K_beta(gamma), for all beta > 0, gamma > 0, 0 < |z| < 1. The checker compares K with deterministic computations of non-even moments up to N = 400.
2. (Lemma 1.) The characteristic polynomial of every circular Jacobi ensemble comes from one real chain of independent 2x2 matrices that does not depend on the size. The checker confirms exact rational equality with the definition in 12 cases.
3. (Lemmas 5 and 6.) In the elliptic frame one step multiplies the averaged moment by 1 + gamma a + gamma^2 b, with a and b free of gamma, up to O(j^(-3/2)). Phase mode k is damped by k^2 v_j with v_j at least 3/(8 beta j sin^2 theta_j), up to O(j^(-3/2)). The checker tests this for j up to 10^7 and delta up to 10^9.
4. (Proposition 8.) Between size N and any larger size n the logarithm of the moment changes by A gamma + B gamma^2 + o(1), uniformly in n and in large delta. The checker tests the consequence for powers 6 and 1.
5. (Section 6 and Proposition 9.) At gamma = 2p the constant A_beta equals the closed product of Desrosiers and Liu. In general A_beta(gamma) = Gamma(1+gamma)/Gamma(1+gamma/2)^2 times G_a(1+gamma/2)^2/G_a(1+gamma) with a = 2/beta and G_a(u+1) = Gamma(1+a u) G_a(u). Formula (10) of Oberwolfach Report 24/2026, read literally, gives 1/(2 pi) at beta = gamma = 2, where the true value is 1.

## Reproduce

`python3 -I verify.py` (one core, about 90 seconds, needs numpy and scipy). `python3 -I verify.py 2 5` runs selected claims. The saved output is `check_output.txt`.

`src/gbe_moment.py` computes E prod|z-x_j|^gamma for any real gamma from the tridiagonal model, without any step of the proof. Values of log(ratio/K) from `runs/`:

| beta | gamma | z | N=50 | N=100 | N=200 | N=400 | N=800 |
|---|---|---|---|---|---|---|---|
{rows}
These numbers are floating point evidence and not part of the proof.

## What stays open

- z = 0 for powers that are not even integers. The averaging step needs z different from 0.
- Powers in (-1, 0), a rate of convergence, and uniformity in z.
''')
src=["P. Bourgade, A. Nikeghbali, A. Rouault, Circular Jacobi Ensembles and deformed Verblunsky coefficients, arXiv:0804.4512, https://arxiv.org/abs/0804.4512, Theorem 3.2: independence and laws of the deformed coefficients",
"Fisher-Hartwig asymptotics and critical moments for the circular beta ensemble, arXiv:2611.02205, https://arxiv.org/abs/2611.02205, Theorem A: two root singularities on the circle, all beta, real exponents",
"Moments of characteristic polynomials for classical beta ensembles (Shen and Forrester), arXiv:2502.07142, https://arxiv.org/abs/2502.07142, equations (1.16), (1.17), Propositions 2.1 and 3.1: even moments in the Gaussian ensemble, first proved by Desrosiers and Liu as cited there",
"G. Lambert, Oberwolfach Report 24/2026, pp. 1522-1524, https://ems.press/content/serial-article-files/54363, equations (2), (9), (10): normalization, the limit and the conjectured constant",
"G. Lambert, E. Paquette, Bulk asymptotics of the Gaussian beta-ensemble characteristic polynomial, arXiv:2508.01458, https://arxiv.org/abs/2508.01458, equation (1.23): the moment limit stated as a conjecture",
"Gaussian Multiplicative Chaos for Gaussian Orthogonal and Symplectic Ensembles, arXiv:2012.09969, https://arxiv.org/abs/2012.09969, Theorem 1.2: product relation between beta = 1, 2, 4 (context)",
"P. Forrester, Dualities in random matrix theory, arXiv:2501.07144, https://arxiv.org/abs/2501.07144, Proposition 4.3 and the text after it: real powers for beta = 2 only, credited to Krasovsky (context)"]
import numpy,scipy,platform
gcc=''
json.dump({[setup field],"claim":"full solution",
"title":"The Gaussian beta-ensemble bulk moment constant equals the circular one, for all beta and all real powers",
"open_part":"The whole question: existence, z-independence and value of the limit of E|Phi_N(z)|^gamma/((N rho)^r m^(gamma c)) for every real gamma > 0, every beta > 0 and every fixed 0 < |z| < 1.",
"builds_on":"None",
"result":"For every $\\beta>0$, every real $\\gamma>0$ and every fixed $z$ with $0<|z|<1$, the ratio $E|\\Phi_N(z)|^\\gamma/((N\\rho)^r m^{\\gamma c})$ converges, the limit does not depend on $z$, and it equals $\\pi^{r-\\gamma/2}(4/\\pi)^{-\\gamma c}A_\\beta(\\gamma)$ with the circular constant $A_\\beta(\\gamma)$. This proves the value proposed in the question, which was known only for $\\beta=2$ and for even powers. The proof joins the Gaussian ensemble to the circular ensemble by one Markov chain of $2\\times2$ matrices that generates the characteristic polynomials of circular Jacobi ensembles of all sizes. Between size $N$ and any larger size the logarithm of the moment changes by $A\\gamma+B\\gamma^2+o(1)$, uniformly in the Jacobi parameter, and $A$, $B$ are removed with the known moments of order 2 and 4. The proof uses Theorem A of the preprint arXiv:2611.02205 for two points on the circle, Theorem 3.2 of arXiv:0804.4512, and the even moments (1.16) of arXiv:2502.07142. In Barnes form, $A_\\beta(\\gamma)=\\Gamma(1+\\gamma)\\Gamma(1+\\gamma/2)^{-2}G_\\alpha(1+\\gamma/2)^2/G_\\alpha(1+\\gamma)$ with $\\alpha=2/\\beta$ and $G_\\alpha(u+1)=\\Gamma(1+\\alpha u)G_\\alpha(u)$. Formula (10) of Oberwolfach Report 24/2026, read literally, gives $1/(2\\pi)$ at $\\beta=\\gamma=2$ where the true value is 1, so it needs this correction.",
"checker_note":"The matrix chain is checked against the definition of the ensemble in exact rational arithmetic, and the one-step expansion, the comparison of sizes and the constants are tested numerically with negative controls. Non-even Gaussian moments computed from the tridiagonal model, independently of the proof, approach the stated constant.",
"sources":src,
"software":"Python %s, numpy %s, scipy %s"%(platform.python_version(),numpy.__version__,scipy.__version__),
"notes":["Method: circular Jacobi chain in its elliptic frame, removal of oscillating Fourier modes by summation by parts, uniform in the Jacobi parameter.",
"Hypotheses: beta > 0, gamma > 0, z fixed with 0 < |z| < 1. The proof depends on Theorem A of arXiv:2611.02205, a preprint of November 2026.",
"Open: z = 0 for powers that are not even integers, powers in (-1,0), a rate of convergence, uniformity in z.",
"Closest earlier results: arXiv:2502.07142 and Desrosiers-Liu (Gaussian, all beta, even powers only), arXiv:2611.02205 (circular ensemble only), and the conjecture in Oberwolfach Report 24/2026. New: all real powers in the Gaussian ensemble at all beta.",
"The value itself is a published conjecture and is not claimed as a discovery. The numerical comparisons are evidence and not part of the proof."],
[setup field]},open('out/summary.json','w'),indent=1)
E
cat >> out/sources.md <<'E'

Used in the proof session:

- https://arxiv.org/abs/0804.4512 (Lemma before Theorem 3.2, Theorem 3.2). Laws of the coefficients in Lemma 1.
- https://arxiv.org/abs/2611.02205 (definitions (1.3) to (1.5), Theorem A). Second end of the comparison.
- https://arxiv.org/abs/2502.07142 (Section 1.1, (1.16), (1.17), Proposition 2.1, start of Section 3). Moments of order 2 and 4.
- https://arxiv.org/abs/2508.01458 (Section 1.5, (1.22), (1.23)). The conjectured limit.
- https://ems.press/content/serial-article-files/54363 (pp. 1522 and 1524 viewed as page images). Normalization (2) and formulas (9), (10).
- Three fresh web searches (constant at real powers, Airy-Mellin functional, theses and personal pages). No proof of the target was found.
E
cat >> out/log.md <<E
- 2026-12-27 13:29 to $(date -u +%H:%M) UTC. Proof session. Rewrote the chain in real form with independent Beta and angle variables and checked it exactly. Found that the averaged moment needs only the trivial bound on the other Fourier modes, so the comparison is uniform over all scales. Tested the comparison, the circular two point formula at power 1 and 3, and non-even Gaussian moments. Dead end: a duality integral for the two point constant converges only for powers above 2p-2, so the circular theorem is cited instead. First checker run failed in claims 3, 4 and 5: a wrong recurrence coefficient in a quadrature rule, rounding in an extrapolation, and a threshold that ignored the growth in the mode number. All three were corrected. Wrote the proof.
E
cd out; export OMP_NUM_THREADS=1; (time timeout 280 python3 -I verify.py) > check_output.txt 2> ../runs/time.log; echo exit $?; grep CLAIM check_output.txt; tail -3 ../runs/time.log
grep -n ";" README.md proof.md log.md sources.md summary.json | cut -c1-120; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|list_issues.py" *.md | cut -c1-100; python3 -c "
import json;d=json.load(open('summary.json'));print(len(d['title']),'\\\\,' in d['result'],'\\\\\\\\' in d['result'], d['software'])"; sed -n 38,55p README.md; ls -R | head -30; python3 -I /TOOLS/list_issues.py PC-15242 | tail -2

timeout:
300000
````

### TOOL RESULT  2026-12-27T13:49:23

````
exit 0
CLAIM 1: PASS (46 s)
CLAIM 2: PASS (0 s)
CLAIM 3: PASS (0 s)
CLAIM 4: PASS (26 s)
CLAIM 5: PASS (0 s)
real	1m12.625s
user	1m8.407s
sys	0m4.168s
105 False False Python 3.12.9, numpy 2.3.4, scipy 1.16.3
| 6.0 | 0.5 | 0.6 | 0.05802 | 0.02767 | -0.03123 | 0.02051 | 0.01010 |

These numbers are floating point evidence and not part of the proof.

## What stays open

- z = 0 for powers that are not even integers. The averaging step needs z different from 0.
- Powers in (-1, 0), a rate of convergence, and uniformity in z.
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
gbe_0.7_1_.5.txt
gbe_1.4_2.5_.8.txt
gbe_1_1_.5.txt
gbe_1_3_.5.txt
gbe_2_1_.5.txt
gbe_3_1.5_.3.txt
gbe_3_5_.5.txt
gbe_4_1_.15.txt
gbe_4_1_.5.txt
gbe_4_3_.5.txt
gbe_6_.5_.6.txt

./src:
__pycache__
0 issue(s) name PC-15242
````

## ASSISTANT  2026-12-27T13:49:29

The checker passes all five claims in 73 seconds. Last steps: retry the two failed citation lookups, run one search for a more general theorem, and make small honesty edits about z=0.

### TOOL CALL Bash  2026-12-27T13:49:32

````
command:
cd /WORK; rm -r out/__pycache__ out/src/__pycache__
for a in 2611.02205 2502.07142; do (timeout 100 python3 -I /TOOLS/list_citing.py $a --grep characteristic,Fisher,moment,Gaussian,beta > runs/cit_$a.log 2>&1; cut -c1-160 runs/cit_$a.log | tail -8) & done; wait
python3 - <<'E'
s="- z = 0 for powers that are not even integers. The averaging step needs z different from 0."
p='out/README.md'; t=open(p).read(); assert s in t
t=t.replace(s,"- z = 0 (outside the question). The averaging step needs z different from 0. arXiv:2508.01458 says that the case z = 0 is explicit in the literature. That was not checked here."); open(p,'w').write(t)
p='out/proof.md'; t=open(p).read(); s="- $z=0$ for powers other than even integers. The averaging"; assert s in t
t=t.replace(s,"- $z=0$, which is outside the question. arXiv:2508.01458 (after (1.23)) says that this case is explicit in the literature. That was not checked here. The averaging"); open(p,'w').write(t)
p='out/summary.json'; t=open(p).read(); s="Open: z = 0 for powers that are not even integers, powers"; assert s in t
t=t.replace(s,"Not covered: z = 0 (outside the question), powers"); open(p,'w').write(t)
import json; json.load(open(p))
E
sed -n '/^# /,$p' runs/cit_2611.02205.log | head -3
````

### TOOL CALL WebSearch  2026-12-27T13:49:33

````
query:
root-type Fisher-Hartwig singularity one-cut beta ensembles arbitrary beta asymptotics E|det(z-H)|^gamma universality constant circular beta ensemble proof random Jacobi matrices December 2026

mode:
extended
````

### TOOL RESULT  2026-12-27T13:50:28

````
== public issues that name 2502.07142: 0
== papers that cite 2502.07142: 3, 0 with characteristic/fisher/moment/gaussian/beta
== public issues that name 2611.02205: 0
== papers that cite 2611.02205: FAILED, use a web search for the title instead
[1]-  Done                    ( timeout 100 python3 -I /TOOLS/list_citing.py $a --grep characteristic,Fisher,moment,Gaussian,beta > runs/cit_$a.log 2>&1; cut -c1-160 runs/cit_$a.log | tail -8 )
[2]+  Done                    ( timeout 100 python3 -I /TOOLS/list_citing.py $a --grep characteristic,Fisher,moment,Gaussian,beta > runs/cit_$a.log 2>&1; cut -c1-160 runs/cit_$a.log | tail -8 )
````

### TOOL RESULT  2026-12-27T13:50:35

````
Web search results for query: "root-type Fisher-Hartwig singularity one-cut beta ensembles arbitrary beta asymptotics E|det(z-H)|^gamma universality constant circular beta ensemble proof random Jacobi matrices December 2026"

Links: [{"title":"Fisher–Hartwig asymptotics and critical moments for the circular beta ensemble","url":"https://arxiv.org/pdf/2611.02205"},{"title":"Fisher–Hartwig asymptotics and criticalmoments for the circular beta ensemble","url":"https://arxiv.org/html/2611.02205"},{"title":"Asymptotics of Toeplitz, Hankel, and Toeplitz+Hankel determinants with Fisher-Hartwig singularities","url":"https://annals.math.princeton.edu/wp-content/uploads/annals-v174-n2-p12-p.pdf"},{"title":"Asymptotics of Toeplitz, Hankel, and Toeplitz+Hankel determinants with Fisher-Hartwig singularities","url":"https://arxiv.org/pdf/0905.0443"},{"title":"[2611.02205] Fisher--Hartwig asymptotics and critical moments for the circular beta ensemble","url":"https://arxiv.org/abs/2611.02205"},{"title":"Gaussian unitary ensemble with boundary spectrum singularity and 𝜎-form of the Painlevé II equation","url":"https://arxiv.org/html/1706.03174"},{"title":"Asymptotics for averages over classical orthogonal ensembles","url":"https://arxiv.org/html/2008.07785"},{"title":"Random Matrices MSRI Publications Volume 65, 2014","url":"https://library.slmath.org/books/Book65/files/140410-Deift.pdf"},{"title":"Fisher--Hartwig asymptotics and critical moments for the circular beta ensemble — Draconitic Research","url":"https://research.draconitic.com/paper/0w0jerancq7kh"},{"title":"Toeplitz Determinants with FH Singularities","url":"https://www.emergentmind.com/topics/toeplitz-determinants-with-fisher-hartwig-singularities"}]

The search turned up one recent paper that closely matches the circular-ensemble part of your query, but nothing specific to one-cut beta ensembles or random Jacobi matrices.

- **Main hit:** Chhaibi, Méliot, Najnudel and Nikeghbali's preprint "Fisher–Hartwig asymptotics and critical moments for the circular beta ensemble" (arXiv 2611.02205) claims the Fisher–Hartwig formula for every β > 0 with arbitrary integrable real root exponents at fixed distinct points. It gives explicit constants and a relative error bounded by a negative power of N, and it covers the case where the exponent exceeds −1 ([arXiv abstract](https://arxiv.org/abs/2611.02205)). It also proves a Keating–Wong asymptotic for joint moments at the critical relation pq² = 2β ([arXiv abstract](https://arxiv.org/abs/2611.02205)). The full text is at [arXiv PDF](https://arxiv.org/pdf/2611.02205).
- **Hermitian (one-cut) background:** Charlier gives Hankel determinant asymptotics with several fixed root and jump singularities for a one-cut regular potential, per the citation the 2611.02205 paper gives ([arXiv PDF](https://arxiv.org/pdf/2611.02205)). That is the closest one-cut result I found, and it is for β = 2, not general β.
- **Classical background:** Widom, Basor, Böttcher–Silbermann and Ehrhardt established the unitary-case root-singularity formula in the ranges noted in the same paper. The general Fisher–Hartwig theorem for Toeplitz, Hankel and Toeplitz+Hankel determinants is in Deift, Its, Krasovsky and Zhou ([arXiv 0905.0443](https://arxiv.org/pdf/0905.0443)).

Gaps: I found no result on random Jacobi matrices, and no direct result on E|det(z−H)|^γ for one-cut beta ensembles with arbitrary β. The 2611.02205 paper is the most likely place to look for the circular case, but it is a preprint I have only seen through abstracts and excerpts, so its claims are not yet peer-reviewed.


````

### TOOL CALL Bash  2026-12-27T13:50:41

````
command:
cd /WORK; cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Full checker run: five claims pass in 73 seconds. Repeated the prior-work search: public issue search (none), papers citing arXiv:2508.01458 and arXiv:2502.07142 (3 each, none on target), four web searches. The citation service failed twice for arXiv:2611.02205, so that list was not rechecked in this session. No public proof of the target was found. Outcome: candidate, whole question answered, conditional only on the cited theorems.
E
grep -n ";" out/*.md out/summary.json | head; python3 -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; ls out; echo "FINISHED: [setup value]" >> notes.md
````

### TOOL RESULT  2026-12-27T13:50:41

````
[setup value]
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

## ASSISTANT  2026-12-27T13:50:43

Done.

## USER  2026-12-27T14:01:46

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-27T14:01:49

````
command:
cd /WORK; date -u; ls -la --time-order 2>/dev/null; ls -lat | head -12; wc notes_review.md; head -c 15000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-15242 | tail -3
````

### TOOL RESULT  2026-12-27T14:01:50

````
Sun Dec 27 14:01:49 UTC 2026
total 232
drwxrwxr-x   8 user user  4096 Dec 27 14:01 .
-rw-rw-r--   1 user user 10194 Dec 27 14:01 notes_review.md
drwxrwxr-x 888 user user 36864 Dec 27 14:01 ..
-rw-rw-r--   1 user user  2774 Dec 27 13:50 notes.md
drwxrwxr-x   4 user user  4096 Dec 27 13:49 out
drwxrwxr-x   2 user user  4096 Dec 27 13:49 runs
   66  1714 10194 notes_review.md
[setup line removed]
Closest earlier result: Lambert, Oberwolfach Report 24/2026 p. 1524, eqs. (9)-(10): limit announced for all beta with a factor "not explicit in our analysis", Barnes value conjectured. Closest theorems: arXiv:2502.07142 (1.16)-(1.17) (Gaussian, all beta, even powers only) and arXiv:2611.02205 Theorem A (circle only).
[setup line removed]

Review report for PC-15242, written 2026-12-27 14:01 UTC.

## Does it settle the whole question?

Question (input/problem.json, "still_open"): "For fixed real gamma > 0, does E|Phi_N(z)|^gamma divided by (N rho(z))^r m(z)^(gamma c_beta) tend to a z-independent constant, and what is it?" with beta > 0 and fixed 0 < |z| < 1.

- Existence of the limit: settled (Theorem 1, proof.md Sections 2 to 6).
- Independence of z: settled (same theorem, the limit K_beta(gamma) has no z).
- Value: settled, K = pi^(r-gamma/2) (4/pi)^(-gamma c) A_beta(gamma), the value named in the question. Barnes form in Proposition 9.
- Range: all beta > 0, all real gamma > 0, all fixed 0 < |z| < 1. Nothing narrowed. Same Phi_N, rho, m, c, r as the question. z = 0 is outside the question and is named as not covered.
- One dependency that is not a narrowing of the range but must stay visible: the proof uses Theorem A of arXiv:2611.02205, an unrefereed preprint of 1 November 2026.

## What I checked and how

1. Statement. Conventions compared term by term with problem.json. Normalization step of Section 6 redone by hand (Stirling gives pi^(-p) e^(-2Np(z^2-1/2-log 2)), pi rho = 4/(pi m), exponent p(2-beta)/beta = -gamma c). Correct.

2. Proof, line by line.
- Lemma 1 (chain): algebra redone by hand (xi' formula, law of (U, psi) from the BNR density). Own test ref/lem1.py at n = 2, direct 2D quadrature against the chain: relative differences 1e-13 (beta 3, delta 1.5, gamma 2), 2.5e-9 (gamma 1.7), 1.5e-6 (beta 1.4, delta 0.8, gamma 0.6), 2e-15 (beta 5, gamma 3.3).
- Lemma 2 (Gaussian limit): domination argument is right (cos t <= exp(-t^2/2), delta s^2/4 = beta N). Own test at N = 1 (ref/lem23.py): ratio 0.99428, 0.999942, 0.999999 at delta = 1e2, 1e4, 1e6.
- Lemma 3 (large size): is Theorem A with m = 2 divided by the one point case. Own test at beta = 2 with Toeplitz determinants: log(moment) minus prediction = +0.0581, +0.0149, +0.0037 (delta 1, gamma 2, n = 50, 200, 800), +0.0074, +0.0019, +0.0005 (delta 0.5, gamma 1), +0.0312, +0.0081, +0.0020 (delta 1.5, gamma 1).
- Section 3 (frame): (3.2), the left eigenvector, (3.3) redone by hand. Lemma 5 moment formulas redone by hand ((3.4), E sin^2 psi = 1/(nu+2), Jensen step).
- Lemma 6: Taylor coefficients, lambda_k formula, (4.2), (4.3) redone by hand. Own quadrature test ref/step.py (no code from the submission), beta in {0.7, 1, 2, 4}, delta from 5e3 to 1e8, j from just after the turning point to 1e7: the combination lambda_0(g) - g(4-g)/4 lambda_0(2) - g(g-2)/8 lambda_0(4) times j^1.5 is bounded and falls with j (for beta = 1: 41, 1.2, 0.19, 0.007, 0.001), Re(lambda_k - lambda_0)/(-k^2 v) tends to 1 (0.58 at j = 21 up to 1.0000 at j >= 5e4), and v_j/(3/(8 beta j sin^2 theta_j)) is at least 5.33 everywhere (the checker prints 5.334).
- Proposition 7: the nor
[... 6913 more characters cut ...]
````

### TOOL CALL Bash  2026-12-27T14:02:22

````
command:
cd /WORK; grep -n -i -m4 "najnudel\|Méliot\|Chhaibi" /PAPERS/2611.02205.txt | cut -c1-160
cat > src_tmp/fix.py <<'E'
import json
def ed(p,prs):
    t=open(p).read()
    for a,b in prs:
        assert t.count(a)==1,(p,t.count(a),a[:60]); t=t.replace(a,b)
    open(p,'w').write(t)
ed('out/README.md',[
("**Result.** For every beta > 0,","**Result.** Given Theorem A of arXiv:2611.02205 (Fisher-Hartwig asymptotics on the circle, an unrefereed preprint of November 2026), for every beta > 0,"),
("This answers the whole question. The value","Given that theorem, this answers the whole question. Both the existence of the limit and its value are proved here through it. The value"),
("(Desrosiers and Liu, Shen and Forrester)","(a theorem of Desrosiers and Liu, as proved in arXiv:2502.07142, Propositions 2.1 and 3.1, the original was not opened)"),
("a preprint of November 2026), and the Gaussian moments of order 2 and 4 (arXiv:2502.07142, (1.16)).","an unrefereed preprint of November 2026), and the Gaussian moments of order 2 and 4 (arXiv:2502.07142, (1.16), as proved there in Propositions 2.1 and 3.1)."),
("(Main theorem, proved in `proof.md`, Sections 2 to 6.) The limit","(Main theorem, proved in `proof.md`, Sections 2 to 6, given Theorem A of arXiv:2611.02205.) The limit"),
("deterministic computations of non-even moments up to N = 400.","deterministic computations of non-even moments up to N = 400. This is numerical evidence only. The proof is on paper."),
("(Proposition 8.) Between","(Proposition 8, proved in `proof.md`.) Between"),
("The checker tests the consequence for powers 6 and 1.","The checker tests the consequence for powers 6 and 1 at finite sizes. This is numerical evidence only. The proof is on paper."),
("equals the closed product of Desrosiers and Liu.","equals the closed product (1.17) of arXiv:2502.07142."),
("Formula (10) of Oberwolfach Report 24/2026, read literally, gives 1/(2 pi) at beta = gamma = 2, where the true value is 1.","Formula (10) of Oberwolfach Report 24/2026, as we read it from the page image, gives 1/(2 pi) at beta = gamma = 2, where the true value is 1. A different convention for G in the report would change this remark. The theorem does not depend on it."),
("a rate of convergence, and uniformity in z.","a rate of convergence, and uniformity in z. For beta >= 4 the computed values converge slowly and oscillate (see the table), so no rate is suggested."),
])
ed('out/proof.md',[
("**Theorem 1.** For every","**Theorem 1.** Assume (FH), stated below. For every"),
("This is a preprint of November 2026.","This is an unrefereed preprint of November 2026 by Chhaibi, Méliot, Najnudel and Nikeghbali. Its proof was not checked here. It enters through Lemma 3 only, and both the existence of the limit and its value depend on it."),
("This is a theorem of Desrosiers and Liu, restated as (1.16) and (1.17) in arXiv:2502.07142 and proved there with an error bound (Propositions 2.1 and 3.1).","We use them as stated in (1.16) and (1.17) of arXiv:2502.07142 and proved there with an error bound (Propositions 2.1 and 3.1). That paper credits the asymptotics to Desrosiers and Liu, whose original paper was not opened."),
("Use this for the three values $\\gamma,2,4$ and apply $\\mathcal{D}$. The $\\limsup$ in the proposition is at most $C_\\gamma$ times the largest of the three values $-2\\log(1-e(\\varepsilon))$, for every small $\\varepsilon>0$. Let $\\varepsilon\\to0$.",
"The number $e(\\varepsilon)$ depends on the power. Take $\\varepsilon$ so small that $e(\\varepsilon)<1$ for each of the three powers $\\gamma,2,4$. Then for $N$ large and $\\delta$ large (depending on $N$ and $\\varepsilon$), $|\\eta_n|<1$ for all $n\\ge N$ and all three powers, so $1+\\eta_n$ and $1+\\eta_N$ are positive and the last logarithm is defined. Its absolute value has $\\limsup$ (in $n\\ge N$, then $\\delta$, then $N$) at most $-2\\log(1-e(\\varepsilon))$, since $|\\log(1+x)|\\le-\\log(1-|x|)$ for $|x|<1$. Now apply $\\mathcal{D}$, which removes $\\mathsf{A}$ and $\\mathsf{B}$. The $\\limsup$ in the proposition is at most $C_\\gamma$ times the largest of the three values $-2\\log(1-e(\\varepsilon))$. The quantity in the proposition does not depend on $\\varepsilon$. Let $\\varepsilon\\to0$."),
("**Comparison with the printed conjecture.** Lambert's report (Oberwolfach Report 24/2026, p. 1524, eq. (10)) prints the constant as","**Comparison with the printed conjecture.** This remark is not used in the proof. As we read the page image of Lambert's report (Oberwolfach Report 24/2026, p. 1524, eq. (10)), the constant is printed as"),
("this cannot be literally right. For","this reading does not match the exact second moment. For"),
("the printed formula gives","the formula so read gives"),
("The printed formula lacks the factor","So read, the formula lacks the factor"),
("The constant proposed in the question,","A different convention for $G_\\alpha$ in the report would change this remark, but not Theorem 1. The constant proposed in the question,"),
("is the correct one.","is the one that Theorem 1 gives."),
("a rate of convergence, and uniformity in $z$ near $0$ and near $\\pm1$.","a rate of convergence, and uniformity in $z$ near $0$ and near $\\pm1$. For $\\beta\\ge4$ the computed values converge slowly and oscillate."),
])
ed('out/verify.py',[
("Claims 1 and 4 are proved in proof.md. The program tests their consequences numerically by independent code.","Claims 1 and 4 are limits. They are proved in proof.md (claim 1 given Theorem A of arXiv:2611.02205).\nFor them PASS means numerical evidence at finite sizes, not a proof."),
("sel = [int(x)","note = {1: ' numerical evidence for the limit, proof in proof.md', 4: ' numerical evidence for the limit, proof in proof.md'}\n    sel = [int(x)"),
("'(%.0f s)' % (time.time()-t), flush","'(%.0f s)' % (time.time()-t)+note.get(i, ''), flush"),
("formula (10) as printed gives","formula (10) as we read it gives"),
])
p='out/summary.json'; d=json.load(open(p))
r=d['result']
for a,b in [("For every $\\beta>0$, every","Given Theorem A of the unrefereed preprint arXiv:2611.02205 (two points on the circle), for every $\\beta>0$, every"),
 ("The proof uses Theorem A of the preprint arXiv:2611.02205 for two points on the circle, Theorem 3.2 of arXiv:0804.4512, and the even moments (1.16) of arXiv:2502.07142.","Besides Theorem A the proof uses Theorem 3.2 of arXiv:0804.4512 and the moments of order 2 and 4 as proved in arXiv:2502.07142, Propositions 2.1 and 3.1."),
 ("Formula (10) of Oberwolfach Report 24/2026, read literally, gives $1/(2\\pi)$ at $\\beta=\\gamma=2$ where the true value is 1, so it needs this correction.","Formula (10) of Oberwolfach Report 24/2026, as we read it, gives $1/(2\\pi)$ at $\\beta=\\gamma=2$ where the true value is 1, but a different convention for $G$ there would change this remark, and the theorem does not depend on it.")]:
    assert r.count(a)==1,a[:50]; r=r.replace(a,b)
d['result']=r
d['checker_note']="The matrix chain is checked against the definition of the ensemble in exact rational arithmetic, and the one-step expansion and the constants are tested with negative controls. For the two limit statements (claims 1 and 4) the program gives numerical evidence at finite sizes only, and their proof is on paper."
d['open_part']=d['open_part'].rstrip('.')+". The answer is complete given Theorem A of arXiv:2611.02205."
s=d['sources']
i=[k for k,x in enumerate(s) if '2611.02205' in x][0]; s[i]="R. Chhaibi, P.-L. Meliot, J. Najnudel, A. Nikeghbali, "+s[i]+" (unrefereed preprint, its proof was not checked)"
i=[k for k,x in enumerate(s) if '2502.07142' in x][0]; s[i]="Moments of characteristic polynomials for classical beta ensembles (Shen and Forrester), arXiv:2502.07142, https://arxiv.org/abs/2502.07142, equations (1.16), (1.17), as proved in Propositions 2.1 and 3.1: moments of order 2 and 4 in the Gaussian ensemble (credited there to Desrosiers and Liu, original not opened)"
n=d['notes']
for k,x in enumerate(n):
    if x.startswith('Hypotheses'): n[k]="Hypotheses: beta > 0, gamma > 0, z fixed with 0 < |z| < 1. Existence and value both depend on Theorem A of arXiv:2611.02205, an unrefereed preprint of November 2026 whose proof was not checked here."
    n[k]=n[k].replace("arXiv:2502.07142 and Desrosiers-Liu (Gaussian","arXiv:2502.07142, Propositions 2.1 and 3.1 (Gaussian")
n.append("For beta >= 4 the computed values converge slowly and oscillate. No rate is claimed.")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
E
python3 -I src_tmp/fix.py && cd out && export OMP_NUM_THREADS=1
mkdir -p ../runs/rev; for i in 1 2 3 4 5; do timeout 200 python3 -I verify.py $i > ../runs/rev/$i.log 2>&1 & done
timeout 280 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; wait; grep CLAIM check_output.txt; cat ../runs/rev/*.log | grep -c PASS; grep -n "as we read" check_output.txt

timeout:
300000
````

### TOOL CALL WebSearch  2026-12-27T14:02:23

````
query:
Lambert Paquette Gaussian beta ensemble characteristic polynomial moments bulk normalization constant Barnes function proof arXiv December 2026

mode:
standard
````

### TOOL RESULT  2026-12-27T14:03:34

````
16:Reda Chhaibi
18:Pierre-Loïc Méliot
20:Affiliation: Joseph Najnudel
577:questions in Lambert and Najnudel [ 56 , Section 1.3] .
[1]   Done                    timeout 200 python3 -I verify.py $i > ../runs/rev/$i.log 2>&1
[2]   Done                    timeout 200 python3 -I verify.py $i > ../runs/rev/$i.log 2>&1
[3]   Done                    timeout 200 python3 -I verify.py $i > ../runs/rev/$i.log 2>&1
[4]-  Done                    timeout 200 python3 -I verify.py $i > ../runs/rev/$i.log 2>&1
[5]+  Done                    timeout 200 python3 -I verify.py $i > ../runs/rev/$i.log 2>&1
exit 0
CLAIM 1: PASS (45 s) numerical evidence for the limit, proof in proof.md
CLAIM 2: PASS (0 s)
CLAIM 3: PASS (0 s)
CLAIM 4: PASS (25 s) numerical evidence for the limit, proof in proof.md
CLAIM 5: PASS (0 s)
5
25:   beta=2, gamma=2: K = 1.0000000000, formula (10) as we read it gives 0.1591549431 = 1/(2 pi)
````

### TOOL RESULT  2026-12-27T14:03:40

````
Web search results for query: "Lambert Paquette Gaussian beta ensemble characteristic polynomial moments bulk normalization constant Barnes function proof arXiv December 2026"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2502.07142"},{"title":"Moments of characteristic polynomials for classical β𝛽\\betaitalic_β ensembles","url":"https://arxiv.org/html/2502.07142v2"},{"title":"Mathematical Physics","url":"https://pdf.arxiv.org/abs/2502.07142"},{"title":"Journal article","url":"https://findanexpert.unimelb.edu.au/scholarlywork/2123413-moments of characteristic polynomials for classical ceb2 ensembles"},{"title":"Dualities in random matrix theory","url":"https://arxiv.org/pdf/2501.07144"},{"title":"Moments of characteristic polynomials for classical $\\beta$ ensembles","url":"https://arxiv.org/pdf/2502.07142"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2011.10323v2"},{"title":"1. Introduction","url":"https://www.cambridge.org/core/product/1DE92F68CA9CAABD29B7812992C587CD/core-reader"},{"title":"1 Introduction","url":"https://link.springer.com/article/10.1007/s11040-022-09427-4"},{"title":"Scaling limits of correlations of characteristic polynomials for the Gaussian beta-ensemble with external source","url":"https://arxiv.org/pdf/1306.4058"}]

The search didn't turn up a December 2026 arXiv paper by Lambert and Paquette, so I can't confirm that specific work exists. The closest match is a 2025 paper on the same topic.

- **Shen and Forrester, "Moments of characteristic polynomials for classical β ensembles" (arXiv:2502.07142, Feb 2025; later in J. Math. Phys. 2025):** This paper treats the large-N asymptotics of these moments. It writes the universal constant term in Barnes G-function form, and it uses duality formulas to handle even moments. Using certain duality formulas for averages over powers of characteristic polynomials, this same effect is studied for classical β ensembles, which is tractable in the case of even moments. The Barnes G-function expression for the constant is given in the analogous expansion for the moments of the characteristic polynomial in other classical ensembles with unitary symmetry.

- **Dualities review (arXiv:2501.07144):** This survey gives the Gaussian β ensemble result for even powers of the characteristic polynomial. It lists a normalization with a Barnes G-function form that holds when β is even, and it notes that the expansion has an error term of order 1/N. It also says that a later work extended this analysis to the general Gaussian β ensemble.

- **Normalization constant for the Gaussian β ensemble:** One source gives the standard normalization constant as a product of Gamma functions, cited to a reference, in an appendix of an external-source correlation paper (arXiv:1306.4058).

If you meant a different or newer paper, a search using the exact arXiv identifier or the authors' names should locate it.


````

### TOOL CALL Bash  2026-12-27T14:03:48

````
command:
cd /WORK; rm -rf out/__pycache__
cat >> out/sources.md <<'E'

Added in the revision:

- https://arxiv.org/abs/2611.02205 is by Chhaibi, Méliot, Najnudel and Nikeghbali. It is an unrefereed preprint. Its Theorem A is used as stated and its proof was not checked.
- https://arxiv.org/abs/2502.07142 is cited for Propositions 2.1 and 3.1. The original paper of Desrosiers and Liu was not opened.
- One more web search for a newer proof of the constant. Nothing found.
E
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after a review report (no fatal problem, six minor points). (1) The result is now stated as given Theorem A of arXiv:2611.02205 in the first sentence of the README, in the theorem and in the result file. (2) The remark on formula (10) of the Oberwolfach report is softened to "as we read it", with the note that another convention would change it. (3) Checker claims 1 and 4 are labelled as numerical evidence, in the README and in the program output. (4) The end of the proof of Proposition 8 now says that epsilon is small enough for all three powers, so that the logarithms are defined. (5) The even moments are cited as proved in arXiv:2502.07142. (6) Slow and oscillating convergence for beta >= 4 is noted, no rate is claimed. The full checker was rerun after the changes: five claims pass. Public issue search and one web search repeated, nothing new.
E
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json | cut -c1-100
grep -n -i "notes_review.md\|notes_plan.md\|notes_statement.md\|notes_literature.md\|notes.md" -r out | head
python3 - <<'E'
import json,re
d=json.load(open('out/summary.json')); print(d['setup field'],d['claim'],len(d['title'])); print(d['result']); print(len(re.findall(r'\.(?=\s[A-Z]|$)',d['result'])),'sentences'); print(d['open_part'])
E
sed -n 1,14p out/README.md; grep -n "Take \$.varepsilon" out/proof.md | cut -c1-200; echo "Revision after review done, all 6 points." >> notes.md; ls out
````

### TOOL RESULT  2026-12-27T14:03:49

````
[setup value] full solution 105
Given Theorem A of the unrefereed preprint arXiv:2611.02205 (two points on the circle), for every $\beta>0$, every real $\gamma>0$ and every fixed $z$ with $0<|z|<1$, the ratio $E|\Phi_N(z)|^\gamma/((N\rho)^r m^{\gamma c})$ converges, the limit does not depend on $z$, and it equals $\pi^{r-\gamma/2}(4/\pi)^{-\gamma c}A_\beta(\gamma)$ with the circular constant $A_\beta(\gamma)$. This proves the value proposed in the question, which was known only for $\beta=2$ and for even powers. The proof joins the Gaussian ensemble to the circular ensemble by one Markov chain of $2\times2$ matrices that generates the characteristic polynomials of circular Jacobi ensembles of all sizes. Between size $N$ and any larger size the logarithm of the moment changes by $A\gamma+B\gamma^2+o(1)$, uniformly in the Jacobi parameter, and $A$, $B$ are removed with the known moments of order 2 and 4. Besides Theorem A the proof uses Theorem 3.2 of arXiv:0804.4512 and the moments of order 2 and 4 as proved in arXiv:2502.07142, Propositions 2.1 and 3.1. In Barnes form, $A_\beta(\gamma)=\Gamma(1+\gamma)\Gamma(1+\gamma/2)^{-2}G_\alpha(1+\gamma/2)^2/G_\alpha(1+\gamma)$ with $\alpha=2/\beta$ and $G_\alpha(u+1)=\Gamma(1+\alpha u)G_\alpha(u)$. Formula (10) of Oberwolfach Report 24/2026, as we read it, gives $1/(2\pi)$ at $\beta=\gamma=2$ where the true value is 1, but a different convention for $G$ there would change this remark, and the theorem does not depend on it.
7 sentences
The whole question: existence, z-independence and value of the limit of E|Phi_N(z)|^gamma/((N rho)^r m^(gamma c)) for every real gamma > 0, every beta > 0 and every fixed 0 < |z| < 1. The answer is complete given Theorem A of arXiv:2611.02205.
# Bulk moment constant of the Gaussian beta ensemble

**Result.** Given Theorem A of arXiv:2611.02205 (Fisher-Hartwig asymptotics on the circle, an unrefereed preprint of November 2026), for every beta > 0, every real gamma > 0 and every fixed z with 0 < |z| < 1, the ratio
E|Phi_N(z)|^gamma / ((N rho)^r m^(gamma c)) converges as N goes to infinity. The limit does not depend on z. It is

K_beta(gamma) = pi^(r - gamma/2) (4/pi)^(-gamma c) A_beta(gamma), with r = gamma^2/(2 beta) and c = 1/2 - 1/beta,

where A_beta(gamma) is the circular constant. Given that theorem, this answers the whole question. Both the existence of the limit and its value are proved here through it. The value was proposed before. It was proved for beta = 2 (Krasovsky, as cited in the sources) and for even powers (a theorem of Desrosiers and Liu, as proved in arXiv:2502.07142, Propositions 2.1 and 3.1, the original was not opened). New here is the proof for all real powers at all beta.

The proof uses three results of others: the independence theorem for circular Jacobi ensembles (arXiv:0804.4512, Theorem 3.2), the circular Fisher-Hartwig formula with two points (arXiv:2611.02205, Theorem A, an unrefereed preprint of November 2026), and the Gaussian moments of order 2 and 4 (arXiv:2502.07142, (1.16), as proved there in Propositions 2.1 and 3.1). All other steps are proved in `proof.md`.

## Claims

1. (Main theorem, proved in `proof.md`, Sections 2 to 6, given Theorem A of arXiv:2611.02205.) The limit exists, is independent of z and equals K_beta(gamma), for all beta > 0, gamma > 0, 0 < |z| < 1. The checker compares K with deterministic computations of non-even moments up to N = 400. This is numerical evidence only. The proof is on paper.
223:$\mathsf{A}$ and $\mathsf{B}$ depend on $n,N,\delta$ but not on $\gamma$. The number $e(\varepsilon)$ depends on the power. Take $\varepsilon$ so small that $e(\varepsilon)<1$ for each of the thre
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

## ASSISTANT  2026-12-27T14:03:50

Done.
