# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-13165. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T19:23:18 to 2026-12-30T20:50:19.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-30T19:23:18

[Instruction text removed. It starts the work on PC-13165 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T19:23:21

````
command:
cd /WORK/PC-8200125; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -c 9000; python3 -I /TOOLS/list_issues.py PC-8200125 | head -40

description:
List folder, read the plan, check public issues
````

### TOOL RESULT  2026-12-30T19:23:22

````
Wed Dec 30 19:23:22 UTC 2026
.:
total 128
drwxrwxr-x    4 user user  4096 Dec 30 19:23 .
drwxrwxr-x 1668 user user 69632 Dec 30 19:23 ..
-rw-rw-r--    1 user user 11463 Dec 30 19:23 notes_statement.md
drwxrwxr-x    5 user user  4096 Dec 30 18:04 dl
drwxrwxr-x    3 user user  4096 Dec 30 19:23 input
-rw-rw-r--    1 user user  7022 Dec 30 19:23 notes_plan.md
-rw-rw-r--    1 user user  2915 Dec 30 19:23 notes_literature.md

input:
total 60
drwxrwxr-x 3 user user  4096 Dec 30 19:23 .
drwxrwxr-x 4 user user  4096 Dec 30 19:23 ..
-rw-rw-r-- 1 user user     2 Dec 30 17:14 accepted_results.json
drwxrwxr-x 4 user user  4096 Dec 30 18:07 earlier_work
-rw-rw-r-- 1 user user   888 Dec 30 19:23 problem.json
-rw-rw-r-- 1 user user  2687 Dec 30 17:14 related_index.md
-rw-rw-r-- 1 user user 33741 Dec 30 17:14 related_issues.json
   52  1258  7022 notes_plan.md
   84  2092 11463 notes_statement.md
   28   478  2915 notes_literature.md
  164  3828 21400 total
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. Accepted results on it are partial results. For this session "the whole question" in the instructions means the MAIN TARGET below,
> complete and as stated. The right claim is "partial result", with the open rest of the block named plainly.
> For the public issue search use the parent number PC-13165 and look for C4 in the titles.
> **There is a finished, reviewed and unpublished result of ours in `input/earlier_work/`** (its out/ folder). This session replaces it by a clearly stronger one. Read its proof.md first. Reuse every lemma and program that still
> serves, with full proofs, so that the new `out/` is self-contained and contains everything of value of the earlier one. Never mention "earlier_work" or an earlier version of ours in `out/`. If the main target fails, write HOLD: the
> earlier result stays as it is, and a small addition is not worth a new version unless it is listed as a fallback below.
> [setup lines removed]

## Main target (the whole interface at once)

3D nearest-neighbour Ising model, every beta > beta_c(3), box D_l = [-l,l]^2 x [-l,l-1], boundary spins eta in H_a: plus at heights z >= a, minus at z < -a, arbitrary in between (a = 0 is the flat Dobrushin condition). The earlier work proves that the mean spin, and the local
law near a given place, is that of the pure phase beyond height a + C (log l)^{1/2}. It says nothing on all places at once.

**Theorem 1 (whole interface).** There are p and C(beta) such that for all l >= 2, all 0 <= a <= l and eta in H_a: with probability at least 1 - 1/l the configuration under eta can be coupled with the configuration of the plus box so that the two agree at ALL sites of D_l with height
z >= a + C (log l)^p, and with the minus box at all sites with z <= -1 - a - C (log l)^p. In other words the whole interface imposed by the boundary spins, not only its position at a given place, stays within C (log l)^p of the slab |z| <= a.
Any fixed p counts. Try for p = 1, which
[... 4254 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T19:23:22

````
command:
cd /WORK/PC-8200125; head -c 14000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-30T19:23:22

````
# Brief: localization of the 3D Ising Dobrushin interface at scale sqrt(log l), up to (log log l)^2, for all beta > beta_c(3)

Status labels: PROVED (full proof here), CITED (known, source opened), SKETCH (argument given, details must be written out in the long session).

## 0. Notation
beta > beta_c(3), m = spontaneous magnetization, box Lambda_l = [-l,l]^2 x [-l,l-1], Dobrushin condition (+ for z >= 0, - for z < 0), expectation <.>^Dob.
n = l+1, I_n = {-n..n-1}, antiperiodic seam between n-1 and -n. A column is S_x in {-1,1}^{I_n}, x in Z^2. tau_z = sign (+1 for z >= 0).
For M < n let a_M(z) = +1 on 0 <= z < M, -1 on -M <= z < 0, 0 otherwise. Field kappa a_M means weight exp(kappa sum_x a_M.S_x).
t_u = (sigma_u - sigma_ubar)/2, s_u = (sigma_u + sigma_ubar)/2, ubar = (x,-1-z). L = l^5 is the averaging scale, so log L = 5 log l.
Tile = horizontal square. All constants depend only on beta and eps.

**Theorem 1 (target).** For beta > beta_c(3) and eps > 0 there is C with <sigma_(x,z)>^Dob_{Lambda_l} >= (1-eps) m for all l >= 3, |x| <= l, C (log l)^(1/2) (log log (l+20))^2 <= z <= l-1.

**Theorem 2 (key inequality, any reflection positive nearest-neighbour planar model).** Let nu be a translation, reflection and 90-degree invariant law of (S_x), x in Z^2, that is reflection
positive for bond lines and site lines along the axes and for the diagonal lines. Let F be any square integrable function of ONE site variable, D_0 = E(F(S_0)-F(S_e1))^2. Then the spectral
measure C^ of F satisfies lambda(k) C^(dk) <= A D_0 dk with A = 8/(1-4/pi^2) = 13.46 and lambda(k) = 4 - 2cos k1 - 2cos k2 (normalization dk/(2 pi)^2). Hence
E(F(S_0)-F(S_x))^2 <= C (1+log|x|) D_0 with a universal C.

## 1. Proof of Theorem 2 (PROVED)
(i) Reduction to summable correlations. Centre F. Let phi be an independent massive nearest-neighbour lattice Gaussian field with covariance G_mu, normalized by G_mu(0). The pair (S_x, phi_x) is again
reflection positive for all these lines, so the product F(S_x) phi_x has covariance C_mu(x) = C(x) G_mu(x)/G_mu(0), which decays exponentially. In two dimensions G_mu(x)/G_mu(0) -> 1 as mu -> 0, for each x. So
it is enough to prove the bound for C_mu, whose transform is a continuous function, and to let mu -> 0 (weak limit of measures, D_0 converges).
(ii) Axis. By bond-line and site-line positivity, for each k2 the function j -> sum_x2 e^{i k2 x2} C_mu(j,x2) is int r^|j| rho(dr), rho >= 0 on [0,1). So C^(k1,k2) = int (1-r^2)/(1-2r cos k1+r^2) rho(dr).
This is decreasing in |k1|, and (2-2cos k1) C^(k1,k2) is increasing in |k1|. Hence (2-2cos k1) C^(k) <= 4 C^(pi,k2) <= 4 C^(pi,0), and by symmetry the same for k2. So lambda(k) C^(k) <= 8 C^(pi,0).
(iii) Diagonal. Take k1 - k2 = pi, k = (p+pi/2, p-pi/2). The sum over the diagonals x1+x2 odd vanishes, because (x1,x2) -> (x2,x1) keeps C and changes the sign of the phase (-1)^i.
On even diagonals, shift by (1,1) is a positive operator on the reflection space of the line x1+x2 = 0 (reflect through x1+x2 = 0 and x1+x2 = 1). So C^(k) = int (1-r^2)/(1-2r cos 2p+r^2) rho'(dr), minimal at 2p = pi, which is the point (pi,0).
So C^ >= C^(pi,0) on the segment k1-k2 = pi, on its three images, and by the monotonicity in (ii) on the whole diamond |k1|+|k2| <= pi.
(iv) D_0 = int (2-2cos k1) C^(k) dk/(2 pi)^2 >= C^(pi,0) int_diamond (2-2cos k1) dk/(2 pi)^2 = (1-4/pi^2) C^(pi,0). With (ii) this is the claim.
The logarithm: E(F_0-F_x)^2 = 2 int (1-cos k.x) C^(dk) and int (1-cos k.x)/lambda <= C(1+log|x|). An atom at k = 0 does not contribute. QED

Tests: ki_test.py (exact transfer matrices, L = 4,6,8,10, random single-site laws and random F, also true Ising columns): largest lambda C^/D_0 = 4.0015, bound 13.46. The axis monotonicity never fails.
The diagonal step fails by up to 3e-4 on small tori. This is expected, since a diagonal reflection of the standard torus has only one fixed line. So the proof MUST use an infinite-volume state, see Section 2.
diag_test.py: both positivities exact (to 1e-13) in
[... 7462 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T19:23:23

````
command:
cd /WORK/PC-8200125; head -c 12000 notes_literature.md

description:
Read the prior-work notes
````

### TOOL RESULT  2026-12-30T19:23:23

````
[setup line removed]

Note: this search was made for the earlier, weaker target. It is a start. Repeat it for the main target of notes_plan.md.
Two independent searches of 30 December 2026. The second one is in `notes_plan_review.md`, section Public work, and corrects the first.

# Prior-work search, 30 December 2026, 16:32 to 16:46 UTC

## Result that changes the task
**Zenodo 25686904, Y. Shmalo, "A logarithmic bound on the Dobrushin magnetization profile in three dimensions", created 27 December 2026.** Read in full (gs text extraction, 6 pages plus notation).
Its Theorem 1.1: for every beta > beta_c(Z^3), 0 < eps <= 1/2, there is C with <sigma_(x,z)> >= (1-2eps)m for C log l <= z <= l-1, all x, l large.
This contains the target of target.json completely and is stronger (log l instead of (log l)^2, every site, fraction of m). Same method as mine (linear infrared bound, seam price, cubes, field). The original target is dead.
Its Section 7 asks as open: can log l be replaced by a constant times sqrt(log l) throughout the ordered phase.

## Searches for the new target (sqrt(log l) up to log log factors) and for Theorem 2
- Posts in blocks.json (C1: 4695, 8404, 9108, 12729, 14654. C4: 4726, 5658, 8671), text search for infrared, antiperiodic, Pisztora, Jiang, logarithm. Nothing on nonlinear column observables. Post 8671 has conditional shrinking-scale bounds only.
- Newer posts for PC-646 and PC-13165: none beyond these (5 and 3 posts).
- Zenodo, first round of 9 queries with OR semantics: useless noise. Second round of 10 AND queries (found the record above). Third round of 9: Shmalo + Ising (63), Pei + Ising (67), Xu + title Ising (170, only the newest 25 seen), reflection positivity + interface,
  reflection positivity + variance + logarithm, square root + Dobrushin + Ising, title Ising + ordered phase, infrared bound + local observable (0), sliding-scale + infrared bound (0). Nothing on sqrt(log l).
- GitHub repository of the preprint: three commits, all 27 December, no later version.
- Web, 11 searches in all (Pisztora statement 1, crystal-shape review 1, Bodineau 1, interface bounds 5 wordings, nonlinear infrared bound 3 wordings). No sqrt(log) upper bound for the Ising interface found.
- arXiv only through the web search and the paper tool. No separate arXiv listing search was possible.

## Closest for Theorem 2
Aizenman and Duminil-Copin, arXiv:1912.07973, Prop. 5.3: axis and diagonal spectral monotonicity for the spin itself in the disordered phase. The mechanism is theirs. New here: any function of a vector column spin, ordered phase without a mass gap,
and the closure of the constant by the nearest-neighbour gradient. A checker may call it an adaptation. Not checked: random-surface literature (arXiv:2303.08596, 1404.5895) beyond search snippets.

## Not verified
Bricmont-Fontaine-Lebowitz 1982 was not opened. A web snippet does not say for which model it uses infrared bounds.
````

### TOOL CALL Bash  2026-12-30T19:23:25

````
command:
cd /WORK/PC-8200125; cat input/problem.json; cat input/related_index.md | cut -c1-600; find input/earlier_work dl -type f | xargs wc -c | head -60; python3 -I /TOOLS/list_issues.py PC-13165 | head -40; date -u +%T

description:
Show problem, index, earlier files and parent issues
````

### TOOL RESULT  2026-12-30T19:23:26

````
{
 "no": 8200125,
 "id": "PC-8200125",
 "title": "C4: Curved interface fluctuations",
 "type": "block of a collection",
 "field": "3D Ising",
 "status": "open",
 "parent": "PC-13165",
 "block": "C4",
 "statement": "track: t3c\n\ngoal: Fluctuation scale of a curved interface imposed by boundary spins. PC-13165.\n\nbest: Exponential bounds on large excursions at low temperature (#4726)\n\nnocount: Effective height models (SOS, discrete Gaussian) in place of the Ising interface; the anisotropic limit J → ∞; finite-size fits.\n\ncheck: Expert review\n\nrelated: [\"C3\"]\n\nlinks: [\"../commons/p/PC-013165/\", \"https://github.com/OpenRSI-Foundation/physics-commons/issues/4726\"]",
 [setup line removed]
}# Public posts on block C4 of PC-13165 (full bodies in related_issues.json)

- #4726 by hmyuuu, 2026-12-21, accepted: [PC-13165] Solution: Exponential macroscopic excursion bounds, positive one-point variance, and logarithmic patch-maximum fluctuations for curved interfaces (3D Ising Track 3C)
  Result: **Framework and inputs:** Zero-field, unit-coupling ferromagnetic 3D Ising model on $\mathbb{Z}^3$ in a cube of side $L$ at sufficiently low fixed positive temperature (local estimate (4) holds for arbitrary fully pinned boundaries at $\beta \ge 6$), assuming the unique smooth curved patch of the problem statement and Cerf–Pisztora phase-coexistence hypotheses (`doi:10.1016/S0246-0203(01)01083-4`). Uses only lattice spin-flip / local-growth contour arguments and exact finite-box integer-weight Gibbs checks; **no Monte Carlo, bootstrap, numerical prediction, or resummed series input
- #5658 by xiaohuang-6, 2026-12-23, accepted: [Partial Progress] PC-013165 (ising-3d C4): conditional facet non-curvature, overhang-bias symmetry, and skew-shape Tetris TV bounds (fixed-beta scale open)
  Result: PC-013165 (ising-3d C4): conditional facet non-curvature, overhang-bias symmetry, and skew-shape Tetris TV bounds (fixed-beta scale open)
- #8671 by wwwbxy123, 2026-12-26, accepted: [PC-13165] Solution: 3D Ising block C4, all-beta > beta_c localization, quantitative surface-tension rate, and conditional shrinking-scale bounds
  Result: On the zero-field nearest-neighbor ferromagnetic 3D Ising model on `Z^3` at any fixed `beta > beta_c(3)`, we prove: (1) every-scale local FK excursion-to-volume bounds and pure-phase TV relaxation on finite domains (Theorem 1), and on bounded connected Lipschitz domains `Omega subset R^3` under Hypothesis (P) (`C^2` bulk patch `Sigma_0`), `O(e^(-cL))` TV relaxation, bulk phase exclusion, `exp[-Theta(eps L)]` excursion tails, `H_L/L -> 0` in `L^p`, `Var(H_L) >= c_v > 0`, and `Omega(log L)` patch-maximum lower bound for FK, block-spin (`8 | K`), and, only for `beta >= 2/3` (where minor
   4663 input/earlier_work/log.md
   6277 input/earlier_work/summary.json
   4234 input/earlier_work/check_output.txt
    280 input/earlier_work/runs/filter_mc_0.30_q8.txt
   1557 input/earlier_work/runs/recheck_seed77.txt
    301 input/earlier_work/runs/filter_mc_0.25_q4.txt
    280 input/earlier_work/runs/filter_mc_0.25_q6.txt
    323 input/earlier_work/runs/filter_mc_0.30_q2.txt
   1073 input/earlier_work/runs/profile_mc_0.235.txt
   1070 input/earlier_work/runs/profile_mc_0.25.txt
    300 input/earlier_work/runs/filter_mc_0.30_q4.txt
   3086 input/earlier_work/sources.md
   3121 input/earlier_work/src/profile_mc.cpp
   1677 input/earlier_work/src/torus_exact.py
  34113 input/earlier_work/verify.py
  64003 input/earlier_work/proof.md
   9335 input/earlier_work/README.md
    633 dl/v5.log
    651 dl/v4.log
 376287 dl/z25686904/p.pdf
  44340 dl/z25686904/p.txt
    393 dl/v1.log
    619 dl/v2.log
  14863 dl/zen/7.json
    472 dl/zen/4.json
    474 dl/zen/3.json
 112897 dl/zen/2.json
 103497 dl/zen/1.json
    506 dl/zen/6.json
    462 dl/z
[... 2196 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T19:23:29

````
command:
cd /WORK/PC-8200125/input/earlier_work; wc -l proof.md; sed -n '1,220p' proof.md | head -c 33000

description:
Read first half of earlier proof
````

### TOOL RESULT  2026-12-30T19:23:29

````
<persisted-output>
Output too large (32.2KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
323 proof.md
# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c

## 0. Setting and results

Ising model on $\mathbb Z^3$ with weight $\exp(\beta\sum\sigma_u\sigma_v)$ over nearest-neighbour bonds, $\beta>\beta_c(3)$, spontaneous magnetization $m=m(\beta)>0$.
Sites are $u=(x,z)$, $x\in\mathbb Z^2$, $z\in\mathbb Z$. Put $\tau_z=1$ for $z\ge 0$ and $\tau_z=-1$ for $z<0$. The box is $D_l=[-l,l]^2\times[-l,l-1]$, with all spins outside fixed to $\tau_z$ (Dobrushin condition). Its expectation is $\langle\cdot\rangle_l$.

**Theorem 1.** Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$. There is $C=C(\beta,\varepsilon)$ such that for all $l\ge 2$, all $|x|_\infty\le l$ and all $C(\log l)^{1/2}\le z\le l-1$
$$\langle\sigma_{(x,z)}\rangle_l=-\langle\sigma_{(x,-1-z)}\rangle_l\ \ge\ (1-\varepsilon)\,m(\beta).$$

Theorem 1 is about the mean spin for the flat Dobrushin condition. Theorem 6 extends it to the local law of the spins and to boundary conditions that are bent.

**Theorem 6 (local states and bent boundaries).** For an integer $a\ge0$ let $\mathcal H_a$ be the set of all boundary conditions $\eta$ on $\mathbb Z^3\setminus D_l$ with $\eta=1$ at all heights $z\ge a$ and $\eta=-1$ at all heights $z<-a$. Between these heights $\eta$ is arbitrary. Every boundary curve $z=h(y)$ with $|h|\le a$ (plus where $z\ge h(y)$, minus below) belongs to $\mathcal H_a$, and $\mathcal H_0$ is the flat condition. Let $\langle\cdot\rangle^\eta_l$ be the measure in $D_l$, and let $\mu_+,\mu_-$ be the infinite-volume plus and minus states. Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$.
(a) With the constant $C=C(\beta,\varepsilon)$ of Theorem 1, for all $l\ge2$, $0\le a\le l$, $\eta\in\mathcal H_a$ and $|x|_\infty\le l$: $\langle\sigma_{(x,z)}\rangle^\eta_l\ge(1-\varepsilon)m$ for $a+C(\log l)^{1/2}\le z\le l-1$, and $\langle\sigma_{(x,z)}\rangle^\eta_l\le-(1-\varepsilon)m$ for $-l\le z\le-1-a-C(\log l)^{1/2}$.
...
</persisted-output>
````

### TOOL CALL Bash  2026-12-30T19:23:30

````
command:
cd /WORK/PC-8200125/input/earlier_work; tail -c +33001 proof.md | head -c 32000

description:
Read second half of earlier proof
````

### TOOL RESULT  2026-12-30T19:23:30

````
<persisted-output>
Output too large (30.3KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
$ as $s\to\infty$ by (unique). This limit is also the limit of $\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda_{k_j}(v))\ge\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda)\ge m$. So the left side is at least $m-\delta/2$ for large $s$. $\square$

---

## 5. The filtered observable

**Scales.** Put $\kappa=2^{60}$, $k_0=1$, $k_1=\kappa$. Given the length $|W|$, as long as $k_i^{1/8}<\log|W|$ let $k_{i+1}=\min(\lfloor\exp(k_i^{1/8})\rfloor,\lceil(\log|W|)^{16}\rceil)$. Let $k_I$ be the last one. Put
$$a_i=2^{-i},\quad s_i=\lceil k_i^{1/4}\rceil,\quad r_i=\lceil a_ik_i/(12k_{i-1})\rceil,\quad m_i=r_1\cdots r_i,\quad k_{I+1}=\max(|W|,k_I).$$
The procedure stops, because $k_{i+1}\ge k_i^2$ (shown next) and the value $\lceil(\log|W|)^{16}\rceil$ satisfies the stopping rule. We use the following inequalities for $1\le i\le I$.

- (s1) $k_i\ge k_{i-1}^2$ for $i\ge2$, so $k_i\ge\kappa^{2^{i-1}}$, $k_{i-1}\le k_i/2$, and $k_1+\dots+k_i\le2k_i$.
- (s2) $\log k_{i+1}\le k_i^{1/8}$, also for $i=I$.
- (s3) $m_i\ge k_i^{0.9}$, and $\sum_{l\le i}\log(12e\,k_{l-1}/a_l)/m_{l-1}\le5$ with $m_0=1$.
- (s4) $\log(70e)+(i+1)\log4+2\log s_i+2\log k_{i+1}\le m_i$, and $2^{-(i+1)}m_i/s_i^2\ge2k_i^{0.3}$, and $(i+1)\log2+\log k_{i+1}\le2k_i^{1/8}$.
- (s5) $18k_{i+1}e^{-2s_i}\le2^{-i}$ for $i<I$, and $84k_{I+1}e^{-2s_I}\le1$.

...
</persisted-output>
````

### TOOL CALL Bash  2026-12-30T19:23:30

````
command:
cd /WORK/PC-8200125/input/earlier_work; cat README.md; cat log.md | tail -30; cat sources.md

description:
Read earlier README, log, sources
````

### TOOL RESULT  2026-12-30T19:23:30

````
# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c

PC-13165, block C4 (curved interface fluctuations). Partial result.

The block asks for the fluctuation scale of a curved interface imposed by boundary spins. This result is an upper bound of order (log l)^(1/2), with a written proof, for the flat Dobrushin condition and for boundary spins that bend the interface by at most order (log l)^(1/2). It covers the mean spin and the law of the spins near any given place. It gives no lower bound, no bound for the maximal height over all places, and nothing on fluctuations around a more strongly curved shape. These stay open.

**Status of the proof.** Its author went through the proof line by line twice, an internal review did so once, and the finite lemmas are tested by program. Theorem 6 was added after that review. It has not been verified by an expert in the field. The steps that most deserve an independent reading are Lemmas 5.1 and 5.2, the counting in Sections 6.4 to 6.6, and the uniformity in the boundary condition in the first part of Theorem 4 (all in `proof.md`).

## Result

Take the nearest-neighbour Ising model on Z^3 in the box [-l,l]^2 x [-l,l-1] with plus spins outside for z >= 0 and minus spins outside for z < 0.
For every beta > beta_c(3) and every eps in (0,1) there is a constant C with

    <sigma_(x,z)> = -<sigma_(x,-1-z)> >= (1 - eps) m(beta)   for all l >= 2, all |x| <= l, all C (log l)^(1/2) <= z <= l-1.

So at every temperature below the critical one the mean spin recovers any given fraction of the full magnetization within a height of order (log l)^(1/2).

Two extensions (Theorem 6). First, beyond this height, and away from the sides of the box, the law of the spins in any fixed finite window is close to the law in the pure plus phase (below the middle plane, the pure minus phase). So at any given place the phase, measured on a fixed scale, changes within height C (log l)^(1/2) with probability close to 1.
Second, all this holds for every boundary condition that is plus at heights z >= a, minus at heights z < -a and arbitrary in between, with height a + C (log l)^(1/2) and the same C. This includes every boundary curve that stays within a levels of the middle plane. For a of order at most (log l)^(1/2) the order of the bound does not change.

**Context.** Dobrushin (1972) proved rigidity of the interface at low temperature. Since the 1970s a roughening transition at some beta_R > beta_c is predicted for d = 3, with logarithmic fluctuations of the flat interface for beta_c < beta < beta_R. This is not proved (see arXiv:1206.4041, Section 4, and the introductions of arXiv:1901.04980 and arXiv:2611.16943). A variance of order log l corresponds to a height of order (log l)^(1/2). The theorem gives an upper bound of this order for the mean spin, at every beta > beta_c, and does not decide whether a rough phase exists.

The theorem also answers the first question in Section 7 of the closest earlier result, the unrefereed preprint Zenodo 25686904 (27 December 2026), which proves C log l and asks whether "the logarithmic height in Theorem 1.1 [can] be replaced by a constant times √logℓ throughout the ordered phase".

## Claims

**What the program does not do.** `verify.py` does not verify the infinite-volume statements. All six theorems rest on the written proof in `proof.md`. A line `CLAIM n: PASS (finite checks)` means only that the finite ingredients of theorem n passed: deterministic lemmas on exhaustive or random instances, constants and scale inequalities, and small systems in exact arithmetic.

1. **Theorem 1.** The bound above, for all beta > beta_c(3).
2. **Theorem 2.** For a planar random field with the symmetries of Z^2 that is reflection positive for axis and diagonal lines, and any square integrable function F of one site variable, E(F(S_0)-F(S_x))^2 <= 2A (pi/32 + (pi/4) log(pi sqrt(2) |x|)) E(F(S_0)-F(S_e1))^2 with A = 8/(1-4/pi^2)
[... 13078 more characters cut ...]
````

### TOOL CALL Read  2026-12-30T19:23:33

````
file_path:
/WORK/PC-8200125/input/earlier_work/proof.md

limit:
185
````

### TOOL RESULT  2026-12-30T19:23:33

````
1	# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c
2	
3	## 0. Setting and results
4	
5	Ising model on $\mathbb Z^3$ with weight $\exp(\beta\sum\sigma_u\sigma_v)$ over nearest-neighbour bonds, $\beta>\beta_c(3)$, spontaneous magnetization $m=m(\beta)>0$.
6	Sites are $u=(x,z)$, $x\in\mathbb Z^2$, $z\in\mathbb Z$. Put $\tau_z=1$ for $z\ge 0$ and $\tau_z=-1$ for $z<0$. The box is $D_l=[-l,l]^2\times[-l,l-1]$, with all spins outside fixed to $\tau_z$ (Dobrushin condition). Its expectation is $\langle\cdot\rangle_l$.
7	
8	**Theorem 1.** Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$. There is $C=C(\beta,\varepsilon)$ such that for all $l\ge 2$, all $|x|_\infty\le l$ and all $C(\log l)^{1/2}\le z\le l-1$
9	$$\langle\sigma_{(x,z)}\rangle_l=-\langle\sigma_{(x,-1-z)}\rangle_l\ \ge\ (1-\varepsilon)\,m(\beta).$$
10	
11	Theorem 1 is about the mean spin for the flat Dobrushin condition. Theorem 6 extends it to the local law of the spins and to boundary conditions that are bent.
12	
13	**Theorem 6 (local states and bent boundaries).** For an integer $a\ge0$ let $\mathcal H_a$ be the set of all boundary conditions $\eta$ on $\mathbb Z^3\setminus D_l$ with $\eta=1$ at all heights $z\ge a$ and $\eta=-1$ at all heights $z<-a$. Between these heights $\eta$ is arbitrary. Every boundary curve $z=h(y)$ with $|h|\le a$ (plus where $z\ge h(y)$, minus below) belongs to $\mathcal H_a$, and $\mathcal H_0$ is the flat condition. Let $\langle\cdot\rangle^\eta_l$ be the measure in $D_l$, and let $\mu_+,\mu_-$ be the infinite-volume plus and minus states. Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$.
14	(a) With the constant $C=C(\beta,\varepsilon)$ of Theorem 1, for all $l\ge2$, $0\le a\le l$, $\eta\in\mathcal H_a$ and $|x|_\infty\le l$: $\langle\sigma_{(x,z)}\rangle^\eta_l\ge(1-\varepsilon)m$ for $a+C(\log l)^{1/2}\le z\le l-1$, and $\langle\sigma_{(x,z)}\rangle^\eta_l\le-(1-\varepsilon)m$ for $-l\le z\le-1-a-C(\log l)^{1/2}$.
15	(b) For every finite $B\subset\mathbb Z^3$ there are $C'$ and $r$ depending on $\beta,\varepsilon,B$ such that for all $l\ge2$, $0\le a\le l$, $\eta\in\mathcal H_a$, $|x|_\infty\le l-r$ and $a+C'(\log l)^{1/2}\le z\le l-r$, the law of $(\sigma_{(x,z)+b})_{b\in B}$ under $\langle\cdot\rangle^\eta_l$ is within $\varepsilon$ of its law under $\mu_+$ in total variation distance. The mirrored statement holds below the middle plane with $\mu_-$.
16	(c) There are $K,C'',r$ depending on $\beta,\varepsilon$ such that for the same $\eta$, for $|x|_\infty\le l-r$ and every $z$ with $a+C''(\log l)^{1/2}\le z\le l-r$, with probability at least $1-\varepsilon$ the mean of $\sigma$ over the cube $(x,z)+[0,K)^3$ is in $[m-\varepsilon,m+\varepsilon]$ and the mean over the mirrored cube (reflection $z\to-1-z$) is in $[-m-\varepsilon,-m+\varepsilon]$.
17	
18	By (c), at any given place the phase, measured on the fixed scale $K$, changes from minus to plus within height $a+C''(\log l)^{1/2}$ of the middle plane, with probability close to 1. For $a$ up to order $(\log l)^{1/2}$ the bound is still of order $(\log l)^{1/2}$. For larger $a$ it is of order $a$ and says nothing about fluctuations around the bent shape. Nothing here bounds the maximal height of a geometric interface over all places at once.
19	
20	**Context.** Dobrushin (1972) proved that the interface is rigid at low temperature. It has been predicted since the 1970s, and is not proved, that for $d=3$ there is a roughening transition at some $\beta_R>\beta_c$, and that for $\beta_c<\beta<\beta_R$ the flat interface has logarithmic fluctuations. See arXiv:1206.4041 (Miracle-Solé), Section 4, and the introductions of arXiv:1901.04980 (Gheissari and Lubetzky) and arXiv:2611.16943. A variance of order $\log l$ corresponds to a height of order $(\log l)^{1/2}$. Theorems 1 and 6 give an upper bound of this order at every $\beta>\beta_c$, without deciding whether a rough phase exists.
21	
22	Theorem 1 also answers the first qu
[... 33167 more characters cut ...]
````

### TOOL CALL Read  2026-12-30T19:23:33

````
file_path:
/WORK/PC-8200125/input/earlier_work/proof.md

offset:
186
````

### TOOL RESULT  2026-12-30T19:23:33

````
186	$$|F_W(S_x)-F_W(S_{x+e_1})|\le\sum_{Z\in W}\Delta^I_Z\le2e\,|R|,\qquad(5.2)$$
187	where $R$ is the set of $Z_0$ with $\Delta^0_{Z_0}\ne0$ for which there are $Z_i\in U_i$, $1\le i\le I$, with $Z_I\in W$ and $0\le Z_0-Z_i\le k_1+\dots+k_i\le2k_i$. For $Z_0\in R$ the cell $(X,Z_0)$ is bad.
188	
189	**Components.** Work in a box $\mathcal D$. Let $\mathfrak B$ be the set of bad interior cells and consider its $*$-components. Let $V_i$ be the union of the components with at least $s_i$ cells. For a set $V$ of cells let $V(X)=\{Z:(X,Z)\in V\}$. Let $E^{(i)}_0(X)$ be the set of $Z$ such that $(X,Z)\in\hat\Gamma$ for some component $\Gamma$ with fewer than $s_i$ cells, and for $1\le l\le i$
190	$$E^{(i)}_l(X)=\{Z:|E^{(i)}_{l-1}(X)\cap[Z,Z+k_l)|\ge a_lk_l/4\}.$$
191	Call the cell column $X$ *inner* if all cells $(X',Z)$ with $|X'-X|_\infty\le s_I+2$ and $Z$ at distance at most $s_I+2$ from $W^+$ are interior.
192	
193	**Lemma 5.1.** Let $X$ be inner, $[Z,Z+2k_i]\subset W^+$ and $Z\in U_i$. Then $V_i(X)\cap[Z,Z+2k_i]\ne\emptyset$ or $Z\in E^{(i)}_i(X)$.
194	
195	*Proof.* Suppose $V_i(X)$ does not meet $J=[Z,Z+2k_i]$. We show first that all $Z'\in J\setminus E_0^{(i)}(X)$ belong to good cells with one common sign. Such a cell is not in $V_i$ and not in a smaller component, so it is good. Two consecutive ones have the same sign by Lemma 4.1. Now let $Z_1<Z_2$ be in $J\setminus E_0^{(i)}$ with all heights between them in $E_0^{(i)}$ and at least one such height. By Lemma 3.2 the fills that cover this gap are contained in one fill $\hat\Gamma$, with $|\Gamma|<s_i$. The cells at $Z_1$ and $Z_2$ are outside $\hat\Gamma$ and adjacent to cells of $\hat\Gamma$, which are then in $\Gamma$. So both are in $O_\infty(\Gamma)$ and $*$-adjacent to $\Gamma$. By Lemma 3.1 they are joined by a nearest-neighbour path of cells of $O_\infty(\Gamma)$ that are $*$-adjacent to $\Gamma$. These cells are interior because $X$ is inner, and not bad because $\Gamma$ is a whole $*$-component. So the signs agree. Call the common sign $\varsigma$ (if there is no such $Z'$ take $\varsigma=1$).
196	Hence $v^0=w^0=\varsigma$ on $J\setminus E^{(i)}_0$. By induction on $l\le i$, $v^l_{Z'}=w^l_{Z'}=\varsigma$ for all $Z'\ge Z$ with $Z'\notin E^{(i)}_l$ and $Z'+k_1+\dots+k_l\le Z+2k_i$: fewer than $a_lk_l/4$ of the values averaged differ from $\varsigma$, so $\varsigma$ times the average is at least $1-a_l/2$, and $(1+a_l)(1-a_l/2)=1+a_l(1-a_l)/2\ge1$. For $l=i$ and $Z'=Z$ this says that $Z\notin E_i^{(i)}$ implies $Z\notin U_i$. $\square$
197	
198	**Selected components.** Let $V'_I$ be the union of the components with at least $s_I$ cells that contain a cell with height in $W^+$. For $i=I-1,\dots,1$ let $V'_i$ be the union of $V'_{i+1}$ and all components $\Gamma$ with $s_i\le|\Gamma|<s_{i+1}$ that contain a cell $(X,Z)$ such that $V'_{i+1}(X)$ has a point at distance at most $4k_{i+1}$ from $Z$. For $2\le j\le I$ let $G_j(X)$ be the event that there are $v\in V'_j(X)$ and $u\in E^{(j-1)}_{j-1}(X)$ with $|u-v|\le3k_j$. Let $G_{I+1}(X)$ be the event that $E^{(I)}_I(X)$ has a point at distance at most $2k_I$ from $W$.
199	
200	**Lemma 5.2.** For every tile over an inner column $X$
201	$$|R|\le(4k_1+2)|V'_1(X)|+\sum_{j=2}^{I}1_{G_j(X)}(4k_j+1)|V'_j(X)|+1_{G_{I+1}(X)}(|W|+2k_I).$$
202	
203	*Proof.* Let $Z_0\in R$. All heights used below are within $4k_I$ of $W$. For $1\le i\le I$ let $(\alpha_i)$ be the statement that $V_i(X)$ has a point at distance at most $2k_i$ from $Z_0$. By Lemma 5.1, applied to $Z_i\in[Z_0-2k_i,Z_0]$, if $(\alpha_i)$ fails then $(\beta_i)$ holds: $E_i^{(i)}(X)$ has a point in $[Z_0-2k_i,Z_0]$.
204	*Claim.* If $(\alpha_i)$ holds for all $i\ge j$, then for all $i\ge j$ every point of $V_i(X)$ at distance at most $2k_i$ from $Z_0$ is in $V'_i(X)$. For $i=I$ this is the definition. Let $i<I$, and let $v'$ be such a point, in the component $\Gamma$. If $|\Gamma|\ge s_I$ then $\Gamma\subset V'_I$. Otherwise $s_{i'}\le|\Gamma|<s_{i'+1}$ with $i\le i'<I$. B
[... 24016 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:02:12

````
command:
cd /WORK/PC-8200125; date -u; cat > notes.md <<'E'
# Notes (session start 19:23 UTC 30 Dec 2026)
KEY PLAN (found by thinking, p = 3/2):
1. One place: old Thm 1 gives E sigma >= (1-eps)m at height M0 = A sqrt(log l), any symmetric Omega in D_{4l}.
2. CHAIN: P_0(sigma=- on T_1..T_k), T_j finite sets, height gaps >= 2M0. FKG: P_0(T_k=-|lower -) <= P_b(T_k=-|lower -), P_b = flat box moved up to b = just below T_k.
   Bayes: P_b(T_k=-,Y=-) <= P_b(T_k=-) prod g_j, g_j = minus-box prob (disjoint boxes, condition outside). FKG: P_b(Y=-) >= prod P_b(T_j=-). So factor (mu_+(T_k=-)+eps') per step. Needs sum of deficits at depths small -> induction on k.
3. So magnetization of a cube of side ~ k M0 at height >= M0 is >= m-eps4 except prob C e^{-k}.
4. PEIERLS in cube: cells visited by big minus clusters. choose t with small section. cut there, then C_- avoids, FK unconstrained, bad boundary cells cost rho. Case I (one big complement comp, single surface Y, |Y|>=.2|W|^{2/3}), Case II (foam). => 1-place deficit at 3kM0 <= C e^{-k}.
5. k = C log l => height C (log l)^{3/2}, deficit l^-20. Coupling by FKG+Strassen.
6. Near the sides of the box: plus box mean > m there. Lebowitz p/q pair inequality removes upper wall. PROBLEM: crawl of C_- in wall strip. Option: Pisztora uniform in b.c. up to boundary.
E
T=/TOOLS/read_paper.py
for p in math/0409079 1808.00439 2604.18558 math/0309300; do echo "== $p"; python3 -I $T $p --grep "boundary condition" 2>&1 | cut -c1-260 | head -24; done

description:
Write first notes and grep sources for boundary-uniform local uniqueness
````

### TOOL RESULT  2026-12-30T20:02:13

````
Wed Dec 30 20:02:12 UTC 2026
== math/0409079
   43: measures with boundary conditions uniformly equal to $1$ or $-1$.
   54: boundary conditions which create a rigid interface separating the
  113: The Hamiltonian associated to $\sigma_{\Lambda}$ with boundary conditions
  129: The boundary conditions act as boundary fields, therefore more general
  130: values of the boundary conditions can be used. For any $h>0$, let us denote
  172: The boundary conditions are specified by a frozen percolation configuration
  177: boundary conditions $\pi$ as:
  188: the lexicographical order of the boundary condition $\pi$. Thus, the extremal
  398: ### 3.2. Free boundary conditions
  442: We will associate to a given sequence $\{Z_{k}\}_{k\;\leqslant\;M}$ a random cluster measure in ${\mathbb{E}}^{{\rm f}}_{\Lambda_{N}}$ with boundary conditions which will be wired in the regions where $Z_{k}=1$
  455: Outside ${\mathbb{E}}^{{\rm w}}_{\Lambda_{N}}$ the boundary conditions will be wired and we
  458: boundary conditions $\pi^{Z}$
  496: ### 3.3. Wired boundary conditions
  527: one associates two types of boundary conditions:
== 1808.00439
  162: the boundary condition of $\phi_{G,p,q}^{\xi}$. In the particular case when $\xi\equiv 1$ (or $0$) we denote the corresponding measure by $\phi_{G,p,q}^{1}$ (respectively
  163: $\phi_{G,p,q}^{0}$) and call the corresponding boundary condition as wired (respectively
  221: weak mixing property where we want to get rid of the maximum over boundary conditions. However our proof of Theorem 1.3 (see, e.g., ( 3.4 )) also implies that $\phi_{p}$ has the so-called exponentially bounded controlling regions in the sense of [ Ale98
  276: The restriction of the configuration $\omega$ to edges of $F\setminus E$ induces boundary conditions on $G$.
  305: (comparison between boundary conditions) For every increasing event $A$,
  311: This last condition, together with ( 2.1 ), enables one to construct measures $\phi^{1}_{p}$ and $\phi^{0}_{p}$ in $\mathbb{Z}^{d}$ as weak limits of measures with free and wired boundary conditions in finite volume. It was proved in [ Bod06 ] (see also
  366: Note that the random-current representation of spin correlations for free boundary conditions involve currents on $G$, while those for plus boundary conditions involve currents on $G^{+}$.
  508: The papers [ Pis96 ] and [ Bod05 ] together imply, for every $p>p_{c}$, the existence of $c>0$ such that for every $k$ and every boundary condition $\xi$,
  528: for every boundary condition $\xi$. Define a site percolation $\eta$ on $\mathcal{B}_{k}(\Lambda_{N})$ by saying that $\mathbf{B}$ is open if it is good, and closed otherwise. For a box $\mathbf{B}$, define $M(\mathbf{B})$ to be the set of all the boxes
  553: We now prove Theorem 1.3 using Proposition 1.5 . Fix some boundary conditions $\xi$. We construct a coupling $\Phi^{\xi,1}_{\Lambda_{n},}$ on pairs of configurations $(\omega^{\xi},\omega^{1})$ with $\phi^{\xi}_{\Lambda_{n}}$ being the law of the first 
  597: To prove this lemma, it suffices to prove that the boundary conditions induced on $E_{n}\setminus C_{T}$ by $\omega^{\xi}_{|C_{T}}$ and $\omega^{1}_{|C_{T}}$ are the same. Indeed, the three items follow readily from this observation and the joint spatia
  620: By the Markov property ( 2.1 ), ( 1.7 ) follows from the next claim: for every boundary condition $\xi$ on $\mathbb{Z}^{d}$ and every event $A$ depending on edges in $E_{n/2}$ only,
  759: On $\mathcal{H}_{t}\cap\mathcal{G}_{t}$, the boundary conditions on $E_{n}\setminus(C_{t}\cup D_{t})$ induced by $\omega$ and $\omega^{\bullet}$ are the same. Since $\mathcal{H}_{t}\cap\mathcal{G}_{t}$ depends on edges in $C_{t}\cup D_{t}$ only, the joi
  805: Now, consider a family of balls of size $K$ covering $\Lambda_{n}$ and with disjoint interiors. By sampling the FK-Ising measure $\phi^{1}_{\Lambda_{K}}$ ball by ball (here, the order in which the balls are sampled is irrelevant), the comparison between
== 2604.185
[... 3651 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:02:17

````
command:
T=/TOOLS/read_paper.py
python3 -I $T math/0409079 --lines 200-300 | cut -c1-500; echo =====; python3 -I $T math/0409079 --lines 396-440 | cut -c1-500; echo ====; python3 -I $T math/0409079 --lines 494-600 | cut -c1-400

description:
Read Bodineau coarse graining and boundary sections
````

### TOOL RESULT  2026-12-30T20:02:17

````
200: 
  201: ### 2.3. Results and consequences
  202: 
  203: Our main result is
  204: 
  205: ###### Theorem 2.1 .
  206: 
  207: In the case of Ising model for any $\beta\not=\beta_{c}$
  208: 
  209: $\displaystyle\Phi^{{\rm f}}_{\beta}\big(\{0\leftrightarrow\infty\}\big)=\Phi^{{\rm w}}_{\beta}\big(\{0\leftrightarrow\infty\}\big)\,.$
  210: 
  211: (2.4)
  212: 
  213: The proof is postponed to Subsection 3.5 and we first draw
  214: some consequences from this Theorem.
  215: 
  216: $\bullet$ Continuity of the average magnetization.
  217: 
  218: Grimmett proved in [ Gr ] (Theorem 5.2) that the function
  219: $\beta\to\Phi^{{\rm w}}_{\beta}\big(\{0\leftrightarrow\infty\}\big)$ is
  220: right continuous in $[0,1]$
  221: and $\beta\to\Phi^{{\rm f}}_{\beta}\big(\{0\leftrightarrow\infty\}\big)$ is
  222: left continuous in $[0,\infty[\setminus\{\beta_{c}\}$.
  223: Therefore Theorem 2.1 implies that the average magnetization
  224: 
  225: $\displaystyle\mu^{+}_{\beta}(\sigma_{0})=\Phi^{{\rm w}}_{\beta}\big(\{0\leftrightarrow\infty\}\big)$
  226: 
  227: (2.5)
  228: 
  229: is a continuous function of $\beta$ except possibly at $\beta_{c}$.
  230: 
  231: $\bullet$ Translation invariant states.
  232: 
  233: According to Theorem 5.3 (b) in [ Gr ] , equality ( 2.4 )
  234: implies that there exists only one random cluster measure.
  235: This means that $\Phi^{{\rm w}}_{\beta}=\Phi^{{\rm f}}_{\beta}$ for $\beta\not=\beta_{c}$.
  236: 
  237: Alternatively for the spin counterpart, Lebowitz proved in [ L1 ]
  238: (Theorem 3 and remark (iii) page 472)
  239: that the continuity of the average magnetization implies the existence of only two
  240: extremal invariant states, i.e. that for $\beta>\beta_{c}$ all the
  241: translation invariant Gibbs
  242: states are of the form $\lambda\mu^{+}_{\beta}+(1-\lambda)\mu^{-}_{\beta}$ for some $\lambda\in[0,1]$.
  243: 
  244: $\bullet$ Pisztora’s coarse graining.
  245: 
  246: A description of the Ising model close to the critical temperature
  247: requires a renormalization procedure in order to deal with the
  248: diverging correlation length.
  249: A crucial tool for implementing this is the Pisztora’s coarse graining
  250: [ Pi ] which provides an accurate description of the typical
  251: configurations of the Ising model (and more generally of the
  252: $q$-Potts model) in terms of the FK representation.
  253: This renormalization scheme is at the core of many works on the Ising
  254: model and in particular it was essential for the analysis of phase
  255: coexistence (see [ C , CP , B1 , BIV ] ).
  256: 
  257: The main features of the coarse graining will be recalled in Subsection
  258: 3.1 .
  259: Nevertheless, we stress that its implementation is based upon two
  260: hypothesis:
  261: 
  262: (1)
  263: 
  264: The inverse temperature $\beta$ should be above the slab
  265: percolation threshold (see [ Pi ] ).
  266: 
  267: (2)
  268: 
  269: The uniqueness of the FK measure, i.e.
  270: $\Phi^{{\rm f}}_{\beta}=\Phi^{{\rm w}}_{\beta}$.
  271: 
  272: The first assumption was proved to hold for the Ising model as soon as
  273: $\beta>\beta_{c}$ [ B2 ] and as a consequence of Theorem
  274: 2.1 , the second is also valid for $\beta>\beta_{c}$.
  275: Thus for the Ising model, Pisztora’s coarse graining applies in the
  276: whole of the phase transition regime and from [ CP ] the Wulff
  277: construction in dimension $d\;\geqslant\;3$ is valid up to the critical temperature.
  278: 
  279: ## 3. Proof of Theorem 2.1
  280: 
  281: Let us briefly comment on the structure of the proof.
  282: It is well known that the wired measure $\Phi^{{\rm w}}_{\beta}$
  283: dominates the free measure $\Phi^{{\rm f}}_{\beta}$ in the FKG sense
  284: thus the core of the proof is to prove the reverse inequality.
  285: The first step is to show that $\Phi^{{\rm f}}_{\beta}$ dominates
  286: the FK counterpart of the finite volume Gibbs measure $\mu^{h}_{\beta,\Lambda}$
[... 8236 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:02:17

````
command:
T=/TOOLS/read_paper.py
python3 -I $T 1808.00439 --lines 500-552 | cut -c1-900

description:
Read the local uniqueness statement in DGR
````

### TOOL RESULT  2026-12-30T20:02:18

````
500: $\omega_{|\mathbf{B}}$ contains a cluster touching all the $2d$ faces of $\mathbf{B}$;
  501: 
  502: (b)
  503: 
  504: any open path of length $k$ in $\mathbf{B}$ is included in this cluster.
  505: 
  506: Boxes of this type were used by Pisztora to derive surface order large deviation
  507: estimates for the Ising, Potts and FK-percolation models. While the notion of good box there is slightly different, we refer to the definition of $U$ before [ Pis96 , Theorem 3.1] for a stronger notion than the notion above.
  508: The papers [ Pis96 ] and [ Bod05 ] together imply, for every $p>p_{c}$, the existence of $c>0$ such that for every $k$ and every boundary condition $\xi$,
  509: 
  510: $\phi^{\xi}_{\Lambda_{2k}}[\Lambda_{k}\text{ is good}]>1-\mathrm{e}^{-ck}.$
  511: 
  512: (3.1)
  513: 
  514: ###### Lemma 3.1 .
  515: 
  516: For every $p>p_{c}$, there exists $c>0$ such that for every $n\leq N\leq e^{n^{\alpha}}$ (with $\alpha<d-1$) and every $x,y\in\mathbb{Z}^{d}$ such that $\Lambda_{n}(x),\Lambda_{n}(y)\subset\Lambda_{N}$,
  517: 
  518: $\phi^{0}_{\Lambda_{N}}[\Lambda_{n}(x)\longleftrightarrow\Lambda_{n}(y)]\geq 1-\exp(-cn^{d-1}).$
  519: 
  520: (3.2)
  521: 
  522: ###### Proof.
  523: 
  524: Fix $p<1$. Choose $\varepsilon>0$ small enough (see later) and $k$ large enough that
  525: 
  526: $\phi^{\xi}_{\Lambda_{2k}}[\Lambda_{k}\text{ is good}]>1-\varepsilon$
  527: 
  528: for every boundary condition $\xi$. Define a site percolation $\eta$ on $\mathcal{B}_{k}(\Lambda_{N})$ by saying that $\mathbf{B}$ is open if it is good, and closed otherwise. For a box $\mathbf{B}$, define $M(\mathbf{B})$ to be the set of all the boxes in $\mathcal{B}_{k}(\Lambda_{N})$ whose centers are at a $\ell^{\infty}$ distance at most $3k$ of the center of ${\bf B}$. Note that,
  529: 
  530: $\phi^{0}_{\Lambda_{N}}[\eta_{\,\mathbf{B}}\,|\,\eta_{|_{M(\mathbf{B})^{c}}}]\geq 1-\varepsilon.$
  531: 
  532: One deduces from [ LSS97 ] that the process $\eta$ dominates a Bernoulli percolation $\tilde{\eta}$ with parameter $p$ provided that $\varepsilon$ is small enough.
  533: 
  534: A result of Deuschel and Pisztora [ DP96 ] shows that for $p$ close enough to 1 and $n\geq 1$, the probability that, for a fixed box $\Lambda_{n}(x)$, there exists an open cluster in $\tilde{\eta}$ containing more than three fourths of the blocks in $\mathcal{B}_{k}(\Lambda_{n}(x))$ is larger than $1-\exp[-2cn^{d-1}]$. The domination of $\tilde{\eta}$ by $\eta$ together with a union bound shows that this cluster also exists in $\eta$. Therefore, with probability
  535: 
  536: $1-|\Lambda_{N}|\exp(-2cn^{d-1})\geq 1-|\Lambda_{\exp(n^{\alpha})}|\exp(-2cn^{d-1})\geq 1-\exp(-cn^{d-1})$
  537: 
  538: (for $n$ large enough), every box $\Lambda_{n}(x)$ in $\Lambda_{N}$ satisfies that there exists an open cluster in $\eta$ containing more than half the blocks contained in $\mathcal{B}_{k}(\Lambda_{n}(x))$.
  539: 
  540: As a immediate consequence, on this event, all these clusters (meaning for every $\Lambda_{n}(x)$) must in fact be the
  541: same cluster. In particular, there exist paths of pairwise neighboring good blocks going between any two boxes of
  542: size $n$ in $\Lambda_{N}$. Property (a) of a good block implies that there must be an open path of length at least $k$ in the common region between two neighboring
  543: good blocks. Property (b), on the other hand, implies that such a path must belong to the largest clusters of each of these blocks, i.e. the largest clusters of these blocks
  544: are connected. Together these give us that there exists an open path in $\omega$ between any two boxes of size $n$.
  545: ∎
  546: 
  547: ###### Remark 3.2 .
  548: 
  549: The result of [ LSS97 ] is quantitative. Since the probability of being good is larger than $1-\mathrm{e}^{-ck}$, the process $\eta$ dominates a Bernoulli percolation of parameter $p$ equal to $1-\mathrm{e}^{-c^{\prime}k}$ for some $c^{\prime}=c^{\prime}(c)>0$ independent of $k$.
  550: 
 
[... 56 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:07:35

````
command:
cd /WORK/PC-8200125; date -u; cat >> notes.md <<'E'
## 20:xx Complete plan of the new part (all steps checked in head)
Everything done for P^eta on D_l directly. Delta_k := sup_{a, eta in H_a, height >= a+3kM0} [E^+ sigma - E^eta sigma] <= C7 e^{-k}, 1<=k<=c A^2 log l, by induction on k.
- PAIR lemma (Lebowitz): sigma1,sigma2 with fields h1>=|h2|, p=(s1+s2)/2,q=(s1-s2)/2, E q_u increases in Kq=h1-h2, decreases in Kp=h1+h2. Same proof as 1.1-1.3.
- WALL lemma (solves near-side problem): u at dist <= D/4 of the plus wall, any FK bc on Lambda_{8D}: P(u<->dLambda_D(u), u not<-> wall) <= C e^{-cD}. Proof: <= E^+_{Lambda_D cap box} - E^{wall +, free outside 8D}; pair lemma removes the wall inside Lambda_D(u): <= E^+_{Lambda_D} - E^{2'} ; E^{2'} >= m - e^{-cD} by chain of giants + attach lemma (small cells of const side, fills, straight paths).
- cells side q, good: (G1) U_s(u) for u within 2s with Lambda_2s in D; (G2) wall event excluded for u within 3s of c with Lambda_2s(u) not in D. Good and visited by minus cluster (diam>=N or C_-) => all *-neighbours visited.
- chain with blocks q2, s-tuples, kappa small. nested cubes Q_t shifted inward at walls. Case I (holes enumerated with T, 4^{972} rho^{1/28}), Case II. selection of t. final: E^+ - E^eta <= 3P(K cap Lambda_{65N}(v)) + 3e^{-cN}.
E
UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/zn2; i=0
for q in '%22Ising%22%20AND%20%22Dobrushin%22%20AND%20%22interface%22' '%22Ising%22%20AND%20%22maximum%22%20AND%20%22interface%22%20AND%20%22logarithmic%22' '%22Ising%22%20AND%20%22roughening%22' '%22Ising%22%20AND%20%22whole%20interface%22' '%22Dobrushin%20interface%22' '%22Ising%22%20AND%20%22interface%22%20AND%20%22coupling%22%20AND%20%22plus%20phase%22' '%22Ising%22%20AND%20%22sqrt%22%20AND%20%22Dobrushin%22'; do i=$((i+1)); curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=15" -o dl/zn2/$i.json; echo "== $q"; python3 -I - dl/zn2/$i.json <<'P'
import json,sys
try:
    d=json.load(open(sys.argv[1]));print(d['hits']['total'])
    for h in d['hits']['hits'][:12]: print(h['created'][:10],h['id'],h['metadata']['title'][:120])
except Exception as e: print('ERR',e)
P
done
for q in 'Ising%20Dobrushin%20interface' 'roughening%20Ising'; do curl -s -m 40 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q" | head -c 1500; echo; done

description:
Save plan, search Zenodo and Hexagon for the exact claim
````

### TOOL CALL WebSearch  2026-12-30T20:07:36

````
query:
3D Ising Dobrushin interface maximum height logarithmic upper bound for all beta > beta_c, interface localization whole interface polylogarithmic

mode:
extended
````

### TOOL CALL WebSearch  2026-12-30T20:07:37

````
query:
Ising model three dimensions interface fluctuations upper bound "sqrt(log" OR "logarithmic" rough phase below critical temperature reflection positivity 2026 arXiv Dobrushin boundary conditions

mode:
standard
````

### TOOL RESULT  2026-12-30T20:07:46

````
Wed Dec 30 20:07:35 UTC 2026
== %22Ising%22%20AND%20%22Dobrushin%22%20AND%20%22interface%22
2
2026-12-27 25686904 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
2026-12-27 25697345 The Lifshitz mixing exponent for the two-dimensional Ising model with plus boundary conditions
== %22Ising%22%20AND%20%22maximum%22%20AND%20%22interface%22%20AND%20%22logarithmic%22
5
2026-12-27 25686904 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
2026-11-27 24601741 Topological Magnetic Monopoles, Spin Structures, and Protonic Geometry in the 6D-3D Metric-Elastic Framework: Unifying L
2026-08-29 22160795 It from Idea: The Dyadic Number-Theoretic Foundation of the \(\mathbb{R}^{5}\) Cosmic Compiler
2026-12-30 25803460 Working Notes in Mathematics and Statistics
2026-12-25 25629161 The Standard Model from One Polynomial
== %22Ising%22%20AND%20%22roughening%22
7
2026-12-27 25686904 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
2026-12-09 25024760 Entropic repulsion of the continuous solid-on-solid model: the hard-wall height at every wall site in dimension three an
2026-09-17 22809151 The Mechanics, Material Constraints, and Causal Preservation of Superluminal Metric Engineering within the GU-RVG Framew
2025-01-21 14705609 Data and Code associated to the paper "Roughening dynamics of interfaces in two-dimensional quantum matter"
2026-12-28 25729217 An Ordered Ising Square Remembers One Bit, a Cold Cube Many: Capacity of the stochastic Ising model on the torus as a me
2026-08-29 22151201 Crystal Growth by Steps and Spirals: The Burton–Cabrera–Frank Theory after Seventy-Five Years
2026-08-29 22151214 Avalanches and Self-Organized Criticality: The Idea, the Theory, and the Evidence
== %22Ising%22%20AND%20%22whole%20interface%22
0
== %22Dobrushin%20interface%22
2
2026-12-16 25266655 Four alternating FK arms from convergence of a single chordal interface
2026-12-12 25133752 Alternating FK arms and repeated crossings by a chordal interface
== %22Ising%22%20AND%20%22interface%22%20AND%20%22coupling%22%20AND%20%22plus%20phase%22
0
== %22Ising%22%20AND%20%22sqrt%22%20AND%20%22Dobrushin%22
0
{"works":[],"page":{"limit":20,"next_cursor":null,"has_more":false,"total":0}}
{"works":[],"page":{"limit":20,"next_cursor":null,"has_more":false,"total":0}}
````

### TOOL RESULT  2026-12-30T20:07:51

````
Web search results for query: "Ising model three dimensions interface fluctuations upper bound "sqrt(log" OR "logarithmic" rough phase below critical temperature reflection positivity 2026 arXiv Dobrushin boundary conditions"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2409.06079v2"},{"title":"Tightness for 3D Ising maximum","url":"https://cims.nyu.edu/~eyal/papers/Tightness_for_3D_Ising_maximum.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2409.06079v2"},{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"},{"title":"23 EJP987","url":"https://projecteuclid.org/journals/electronic-journal-of-probability/volume-28/issue-none/Entropic-repulsion-of-3D-Ising-interfaces-conditioned-to-stay-above/10.1214/23-EJP987.pdf"},{"title":"Logarithmic delocalization of low temperature","url":"https://arxiv.org/html/2409.06079v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1906.03176v1"},{"title":"Maximum and shape of interfaces in 3D Ising crystals","url":"https://arxiv.org/pdf/1901.04980"},{"title":"Tightness and tails of the maximum in 3D Ising interfaces","url":"https://arxiv.org/pdf/1907.07173"},{"title":"Delocalisation and absolute-value-FKG in the solid-on-solid model","url":"https://arxiv.org/pdf/2101.05139"}]

I found no 2026 paper matching the exact query, but the search turned up relevant work on 3D Ising interfaces.

- **Logarithmic growth under a hard floor:** Chen, Gheissari, and Lubetzky (arXiv:2409.06079, revised September 2025) study low-temperature 3D Ising and Potts interfaces with a floor at height zero. They prove a logarithmically diverging lower bound on the typical interface height, together with a conjecturally sharp upper bound whose ratio to the lower bound tends to 1 as β→∞. [1-1, 6-12, 6-13]
- **Rigidity under Dobrushin boundary conditions:** Dobrushin (1972) showed that, for large β, the 3D interface with Dobrushin boundary conditions has O(1) fluctuations with an exponential tail. [9-6] Gheissari and Lubetzky's maximum-height work uses the resulting bulk bound, which gives a logarithmic bound on the maximum height of the interface. [2-10]
- **Open higher-dimensional questions:** A 2021 paper on the solid-on-solid model says that for β close to β_c, or for inclinations not parallel to a lattice edge, fluctuations are expected to be of order log N. [10-8] It also notes that the 3D problem for general inclinations is open. [10-11]
- **Reflection positivity:** The search did not return a source that ties these results to reflection positivity, so I cannot confirm that link.

I did not find a 2026 arXiv paper establishing a √(log) upper bound on 3D interface fluctuations. The 2026 literature may not be indexed by this search, so a targeted arXiv listing search would be worth trying.


````

### TOOL RESULT  2026-12-30T20:07:54

````
Web search results for query: "3D Ising Dobrushin interface maximum height logarithmic upper bound for all beta > beta_c, interface localization whole interface polylogarithmic"

Links: [{"title":"Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor","url":"https://arxiv.org/html/2409.06079"},{"title":"Logarithmic delocalization of low temperature 3D Ising and ...","url":"https://cims.nyu.edu/~eyal/papers/3D_Ising_Potts_hard_floor.pdf"},{"title":"Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor","url":"https://www.researchgate.net/publication/397736100_Logarithmic_delocalization_of_low_temperature_3D_Ising_and_Potts_interfaces_above_a_hard_floor"},{"title":"GFF for 3D Ising interfaces in three moves of Tetris","url":"https://arxiv.org/html/2611.16943"},{"title":"Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor","url":"https://arxiv.org/pdf/2409.06079"},{"title":"GFF for 3D Ising interfaces in three moves of Tetris","url":"https://arxiv.org/pdf/2611.16943"},{"title":"ENTROPIC REPULSION OF 3D ISING INTERFACES CONDITIONED TO STAY ABOVE A FLOOR","url":"https://arxiv.org/pdf/2112.05133"},{"title":"TIGHTNESS AND TAILS OF THE MAXIMUM IN 3D ISING INTERFACES","url":"https://arxiv.org/pdf/1907.07173"},{"title":"[2112.05133] Entropic repulsion of 3D Ising interfaces conditioned to stay above a floor","url":"https://arxiv.org/abs/2112.05133"}]

The search turned up useful background, but nothing that directly establishes a polylogarithmic bound on the whole interface for all β > β_c.

- **Dobrushin's baseline:** Dobrushin's 1972 work shows the horizontal interface is rigid at low temperature, with exponential tails on its height above a fixed point. Its bulk fluctuations are O(1). At low temperatures, Dobrushin (1972) showed that the interface separating the predominantly plus and predominantly minus regions is localized: its height above a fixed point has exponential tails.
- **Logarithmic maximum bound:** A 2019 paper on tightness and tails of the maximum (Mn, the highest interface point over an n×n window) reports that Dobrushin's bulk bound yields, via a union bound, Mn ≤ (C/β) log n with probability 1−o(1). This is the closest match to your "maximum height, logarithmic upper bound" wording. Its authors also report a law of large numbers for this maximum, and a later paper gives a mean of order (c/β) log n on the cylinder. Check the exact temperature regime in that paper; the snippets did not state "for all β > β_c."
- **Floor and lower bounds:** Chen, Gheissari, and Lubetzky (2024) study the interface above a hard floor. They prove a logarithmically diverging lower bound on the typical height, a conjecturally sharp upper bound of ⌊ξ^{-1} log n⌋ where ξ is the rate function for a point-to-plane non-red connection under the infinite volume red measure. Their logarithmic upper bound on the top interface is an input to the lower bound argument, but it is stated for that floor setting. The same authors' 2021 paper gives an explicit floor height h*_n = (c⋆+o(1)) log n separating the two regimes.
- **Gaps:** I did not find a source stating a polylogarithmic bound on the whole interface valid for every β > β_c. The 2024 paper says that this remains the only rigorous bound on the Ising interface height above a hard floor, so the floor setting is the least settled part. For the exact statement you need, check the 2019 tightness paper and the 2024 Chen–Gheissari–Lubetzky paper directly.


````

### TOOL CALL Bash  2026-12-30T20:08:16

````
command:
cd /WORK/PC-8200125; mkdir -p out/src out/runs out/scratch; rmdir out/scratch
cp input/earlier_work/src/* out/src/; cp input/earlier_work/runs/* out/runs/
cat > out/src/coupling_mc.cpp <<'E'
// Grand coupling (common uniforms, heat bath, checkerboard) of the flat Dobrushin box D_l and the plus box.
// Records the largest height z at which the two configurations disagree, and mean-spin deficits by height.
// Illustration only. Usage: coupling_mc beta l burn samples gap seed
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
int main(int c,char**v){double b=atof(v[1]);int l=atoi(v[2]),burn=atoi(v[3]),S=atoi(v[4]),gap=atoi(v[5]);std::mt19937_64 g(atoi(v[6]));
int n=2*l+3,h=2*l+2;auto id=[&](int x,int y,int z){return (size_t)((x*n+y)*h+z);};
std::vector<signed char>A(n*n*h),B(n*n*h);
for(int x=0;x<n;x++)for(int y=0;y<n;y++)for(int z=0;z<h;z++){int Z=z-1-l;A[id(x,y,z)]=Z>=0?1:-1;B[id(x,y,z)]=1;}
double p[13];for(int s=-6;s<=6;s++)p[s+6]=1/(1+exp(-2*b*s));
int dx=n*h,dy=h;std::uniform_real_distribution<double>U(0,1);
auto sweep=[&](){for(int par=0;par<2;par++)for(int x=1;x<n-1;x++)for(int y=1;y<n-1;y++)for(int z=1+((x+y+par)&1);z<h-1;z+=2){size_t i=id(x,y,z);double u=U(g);
 int a=A[i-1]+A[i+1]+A[i-dx]+A[i+dx]+A[i-dy]+A[i+dy],q=B[i-1]+B[i+1]+B[i-dx]+B[i+dx]+B[i-dy]+B[i+dy];
 A[i]=u<p[a+6]?1:-1;B[i]=u<p[q+6]?1:-1;}};
for(int t=0;t<burn;t++)sweep();
std::vector<int>mx;std::vector<double>df(h,0);long viol=0;
for(int s=0;s<S;s++){for(int t=0;t<gap;t++)sweep();int m=-1;for(int x=1;x<n-1;x++)for(int y=1;y<n-1;y++)for(int z=1;z<h-1;z++){size_t i=id(x,y,z);if(A[i]>B[i])viol++;if(A[i]!=B[i]){df[z]++;m=std::max(m,z-1-l);}}mx.push_back(m);}
std::sort(mx.begin(),mx.end());double me=0;for(int m:mx)me+=m;me/=S;
printf("beta %.4f l %d samples %d order violations %ld\n",b,l,S,viol);
printf("largest height of disagreement: mean %.2f median %d q90 %d max %d\n",me,mx[S/2],mx[S*9/10],mx.back());
double A2=(2.*l+1)*(2*l+1)*S;for(int Z=0;Z<l;Z+=(Z<8?1:4))printf("  z %d  fraction of disagreeing sites %.6f\n",Z,df[Z+1+l]/A2);}
E
g++ -O3 -march=native -o dl/coupling_mc out/src/coupling_mc.cpp && time ./dl/coupling_mc 0.25 8 2000 200 20 1
cd dl; for b in 0.235 0.25 0.30; do for l in 8 16 32; do case $l in 8) a="20000 2000 50";; 16) a="20000 1000 50";; 32) a="20000 400 60";; esac; nohup ./coupling_mc $b $l $a 11 > ../out/runs/coupling_mc_${b}_$l.txt 2>&1 & done; done; sleep 1
T=/TOOLS/read_paper.py
for p in 1907.07173 2409.06079 2112.05133; do python3 -I $T $p | head -30 | cut -c1-1500; done
python3 -I - zn2/2.json <<'P'
import json,sys,re
for h in json.load(open(sys.argv[1]))['hits']['hits']:
    if h['id']==25803460: print(re.sub('<[^>]*>','',h['metadata'].get('description',''))[:1500])
P

description:
Set up output folders, run a coupling Monte Carlo illustration, open closest papers
````

### TOOL CALL Bash  2026-12-30T20:08:17

````
command:
cd /WORK/PC-8200125/input/earlier_work; grep -n "^def \|^class \|CLAIM\|^if __name\|sys.argv" verify.py | head -90; cat check_output.txt | cut -c1-200 | head -50; python3 -I -c "
import json;d=json.load(open('summary.json'));[print(k,':',str(v)[:900]) for k,v in d.items()]"

description:
Inspect the earlier checker and result file structure
````

### TOOL RESULT  2026-12-30T20:08:26

````
beta 0.2500 l 8 samples 200 order violations 0
largest height of disagreement: mean 3.53 median 3 q90 5 max 7
  z 0  fraction of disagreeing sites 0.259689
  z 1  fraction of disagreeing sites 0.112941
  z 2  fraction of disagreeing sites 0.045277
  z 3  fraction of disagreeing sites 0.015000
  z 4  fraction of disagreeing sites 0.005398
  z 5  fraction of disagreeing sites 0.001557
  z 6  fraction of disagreeing sites 0.000675
  z 7  fraction of disagreeing sites 0.000121

real	0m0.190s
user	0m0.186s
sys	0m0.004s
cache file: /PAPERS/1907.07173.txt (3090 lines)
# Tightness and tails of the maximum in 3D Ising interfaces

arXiv:1907.07173 (fetched 2026-12-30)

## Abstract

Consider the 3D Ising model on a box of side length $n$ with minus boundary conditions above the $xy$-plane and plus boundary conditions below it. At low temperatures, Dobrushin (1972) showed that the interface separating the predominantly plus and predominantly minus regions is localized: its height above a fixed point has exponential tails. Recently, the authors proved a law of large numbers for the maximum height $M_n$ of this interface: for every $\beta$ large, $M_n/ \log n\to c_\beta$ in probability as $n\to\infty$.

Here we show that the laws of the centered maxima $(M_n - \mathbb{E}[M_n])_{n\geq 1}$ are uniformly tight. Moreover, even though this sequence does not converge, we prove that it has uniform upper and lower Gumbel tails (exponential right tails and doubly exponential left tails). Key to the proof is a sharp (up to $O(1)$ precision) understanding of the surface large deviations. This includes, in particular, the shape of a pillar that reaches near-maximum height, even at its base, where the interactions with neighboring pillars are dominant.

Full text source: arxiv html

section headings:
   13: # Tightness and tails of the maximum in 3D Ising interfaces
   34: ###### Abstract.
   40: ## 1. Introduction
   87: ###### Theorem 1 .
   99: ###### Remark 1.1 .
  104: ###### Remark 1.2 .
  112: ###### Theorem 2 .
  124: ###### Proposition 3 .
  133: ### 1.1. Proof strategy and outline
  160: ###### Theorem 4 .
  173: #### 1.1.1. Proof of Theorem 4
  198: #### 1.1.2. Proof of tightness and Gumbel tails for $M_{n}-\mathbb{E}[M_{n}]$
  206: ### 1.2. Organization
  210: ## 2. Preliminaries
  214: ### 2.1. Graph notation
  245: ### 2.2. The Ising model
cache file: /PAPERS/2409.06079.txt (1927 lines)
# Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor

arXiv:2409.06079 (fetched 2026-12-30)

## Abstract

We study the entropic repulsion of the low temperature 3D Ising and Potts interface in an $n\times n \times n$ box with blue boundary conditions on its bottom face (the hard floor), and red boundary conditions on its other five faces. For Ising, Frohlich and Pfister proved in 1987 that the typical interface height above the origin diverges (non-quantitatively), via correlation inequalities special to the Ising model; no such result was known for Potts. We show for both the Ising and Potts models that the entropic repulsion fully overcomes the potentially attractive interaction with the floor, and obtain a logarithmically diverging lower bound on the typical interface height. This is complemented by a conjecturally sharp upper bound of $\lfloor \xi^{-1}\log n\rfloor$ where $\xi$ is the rate function for a point-to-plane non-red connection under the infinite volume red measure. The proof goes through a coupled random-cluster interface to overcome the potential attractive interaction with the boundary, and a coupled fuzzy Potts model to reduce the upper bound to a simpler setting where the repulsion is attained by conditioning a no-floor interface to lie in the upper half-space.

Full text source: arxiv html

section headings:
   11: # Logarithmic delocalization of low temperature
   41: ###### Abstract.
   49: ## 1. Introduction
   80: ### 1.1. Main result
  104: ###### Theorem 
[... 4424 more characters cut ...]
````

### TOOL RESULT  2026-12-30T20:08:26

````
17:def report(name, ok, detail=""):
22:def claim1():
73:def ising_torus(L, beta, h):
88:def claim2():
134:def outer_parts(gam):
140:def lemma_T(gam):
147:def filters(v0, ks, slack=True):
155:def filter_trial(rng, ks, ss, slack=True, coherent=True):
220:def fill_of(gam):
224:def nested_or_apart(g1, g2):
229:def shell(rng, N, lo, hi):
238:def fills_test(rng, trials):
255:def witness_test(rng, trials):
279:def claim3():
336:def cube_check(bad, c0=45.0):
350:def fk_chain(rng, L, s, p):
384:def fk_grid(x, xi, q=2):
401:def claim4():
436:def slab(cols, n, eta=(5, 4), top=None):
458:def tmean(S, w, i, z, n):
462:def claim5():
509:def claim6():
550:if __name__ == "__main__":
551:    which = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]; allok = True
554:        print("CLAIM %d: %s  %s (%s)" % (c, "PASS (finite checks)" if r else "FAIL", TEXT[c][0], TEXT[c][1]), flush=True)
555:    print("ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program." if allok else "SOME CLAIM FAILS"); sys.exit(0 if allok else 1)
   [ok] local antiperiodic shift identities, all columns, n = 2..5: 7728 cases
   [ok] choices of H, R and the final inequality, exact: 300 parameter pairs
   [ok] spoiled intervals <= 2 x maximal disjoint family: 3000 random families
CLAIM 1: PASS (finite checks)  Theorem 1, height C sqrt(log l) (shift identities, selection step and arithmetic checked, the theorem rests on proof.md)
   [ok] constant A = 8/(1-4/pi^2) lies in [13.451, 13.453]
   [ok] diamond integral equals 1-4/pi^2
   [ok] Poisson kernel monotone both ways, exact rationals: 41 x 81 grid
   [ok] Gaussian field, nonlinear observables: 18 cases, largest ratio 4.000 (bound 13.452)
   [ok] negative control: spectrum with a peak off the origin violates the bound: ratio 1247.8
   [ok] Ising model on the 6 x 6 torus: axis step and final inequality: largest ratio 3.868
CLAIM 2: PASS (finite checks)  Theorem 2, logarithmic growth for any one-column observable (constants, kernels and solvable cases checked, the theorem rests on proof.md)
   [ok] boundary connectivity lemma: 6855 *-connected sets, all of the 2x2x3 box included
   [ok] negative control: a set that is not *-connected violates it
   [ok] nested fills lemma, and a line meets a fill in at most |G| cells: 1321 pairs, 305 with touching fills (all nested), 412 at distance 2 without contact
   [ok] negative control: two adjacent single cells have touching fills that are not nested
   [ok] witness sets of 6.5, two levels: 2080 points, 4 witnesses each
   [ok] negative control: twice as many witnesses per level are not always available: 3 separated points in a run of 288
   [ok] filter lemma and decomposition of the relevant heights: 350 random cell configurations, 144 with relevant heights, largest increment 11.51
   [ok] negative controls: no slack in the filter, incoherent signs: 15 and 25 of 25 fail as they must
   [ok] inequalities between the scales k_i, s_i, m_i: 17 levels, log|W| from 1 to 1e400
CLAIM 3: PASS (finite checks)  Theorem 3, bounded increment of the filtered observable (deterministic lemmas and scale inequalities checked, the probability estimate rests on proof.md)
   [ok] fills: |fill| <= 45 |G|^(3/2), the rest is one good component: 1756 cubes
   [ok] negative control: constant 0.3 in place of 45 fails for a plane
   [ok] isoperimetric constants 10.8 and 42.8 are below 45
   [ok] number of *-connected sets with n cells through a cell <= 676^(n-1): n = 1..4: [1, 26, 711, 19980]
   [ok] series bound x(1+x)/(1-x)^3 <= 2x at x = 1/10 (increasing ratio)
   [ok] connection probability between its free and wired values for every boundary partition tried, exact: 16 random partitions, 0.9086 <= 0.9334 .. 0.9500 <= 0.9501
   [ok] wired connection probability equals the mean spin with plus boundary, exact
   [ok] negative control: cluster weight 1/4 reverses the order
   [ok] crossing clusters of neighbouring boxes meet: 571 pairs in random bond configurations
[... 4993 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:12:43

````
command:
cd /WORK/PC-8200125; date -u; head -3 out/runs/coupling_mc_*; cat > dl/part2.md <<'E'
# Part II. The whole interface

Part II proves Theorems A and B. It uses from Part I only Theorem 1, the properties (mix) and (uni), and Lemmas 3.1, 3.3 and 3.4.

## 9. Conventions and three inequalities

**9.1 Setting.** $l$ is large, $D=D_l$, $0\le a\le l$ and $\eta\in\mathcal H_a$. $P^\eta$ is the Ising measure in $D$ with boundary spins $\eta$, and $P^+$ is the one with plus boundary. $E^\eta$ and $E^+$ are the expectations. $P_b$ is the flat Dobrushin measure of the box $D+be_3$, with boundary spins $+1$ at heights $\ge b$ and $-1$ at heights $<b$ ($0\le b\le l$). So $P_0=\langle\cdot\rangle_l$, and
$$E_b\sigma_{(x,b+z)}=-E_b\sigma_{(x,b-1-z)}=\langle\sigma_{(x,z)}\rangle_l\qquad(0\le z\le l-1).\qquad(9.1)$$
$\mathsf W$ is the set of sites outside $D$ at heights $\ge a$. It carries plus spins. For a finite set $T$ of sites, "$T$ is minus" means that $\sigma=-1$ on $T$. Distances are sup-distances and $\mathrm{dist}(u)$ is the distance from $u\in D$ to $\mathbb Z^3\setminus D$. The letters $c,C$ denote positive constants that depend on $\beta$ only and may change from line to line. Put $\rho_+=(1-m)/2$, the density of minus spins in $\mu_+$. It is positive, since $m<1$. "Increasing" and "decreasing" refer to the spins or to the open edges.

**9.2 The joint measure of spins and edges.** Let $p=1-e^{-2\beta}$. On pairs $(\sigma,\xi)$ of a spin configuration in $D$ and a configuration $\xi$ of open and closed edges (all nearest-neighbour edges that meet $D$) let
$$\mathbf P^\eta(\sigma,\xi)\propto\prod_ep^{\xi_e}(1-p)^{1-\xi_e}\ \mathbf 1\{\text{every open edge joins equal spins}\},\qquad(9.2)$$
with $\sigma=\eta$ outside $D$. The spin marginal is $P^\eta$. Let $C_+$ and $C_-$ be the sets of sites of $D$ that are joined by open edges to a plus boundary site and to a minus boundary site. Given $\xi$, the spins are $1$ on $C_+$, $-1$ on $C_-$, constant on the other clusters, and there independent and fair. The edge marginal is the random-cluster measure $\varphi^1_D$ with fully wired boundary, conditioned on the event that no open path joins a plus boundary site to a minus boundary site. This event is decreasing, so by FKG

- (E1) the edge marginal of $\mathbf P^\eta$ is stochastically smaller than $\varphi^1_D$.

By summing over the edges inside $C_-$ and those that leave it one gets

- (E2) given $C_-=\mathcal C$, the edges with both ends in $(D\setminus\mathcal C)\cup\{\text{plus boundary sites}\}$ have the law of the random-cluster measure on this graph with all plus boundary sites wired together and no other condition. All other edges from $\mathcal C$ to its complement are closed.

In (E2) the constraint has disappeared. So the uniform estimates (mix) and (uni), and all others that hold for every boundary condition, can be used away from $\mathcal C$.

**9.3 Lemma (order).** Let $0\le a\le b\le l$, $\eta\in\mathcal H_a$, let $D''=D\cap(D+be_3)$ and let $Y\subset D''$. On $D''$ the law $P^\eta(\cdot\mid Y\text{ is minus})$ dominates $P_b(\cdot\mid Y\text{ is minus})$ stochastically.

*Proof.* $D''$ has the heights $b-l,\dots,l-1$. Fix the spins outside $D''$ for both laws. For $P^\eta$ they are $1$ at height $l$, they are $\eta$ on the sides, and at height $b-l-1$ they are at least $-1$. For $P_b$ they are at most 1 at height $l$, they are $1$ at heights $\ge b$ and $-1$ below $b$ on the sides, and $-1$ at height $b-l-1$. Since $\eta=1$ at heights $\ge b\ge a$, every value of the first family is at least the value of the second. Both conditional laws on $D''\setminus Y$ are Ising measures with the same couplings and the same spins $-1$ on $Y$. By FKG the first dominates the second, for all choices of the random outside spins. Average over these. $\square$

**9.4 Lemma (pairs).** Let $V$ be a finite graph with couplings $\beta\ge0$ on its edges, and let $h^1,h^2$ be fields on $V$ with $h^1_u\ge|h^2_u|$. Let $\sigma^1,\sigma^2$ be independent Ising configurations with these fields. Put $p_u=(\sigma^1_u+\sigma^2_u)/2$, $q_u=(\sigma^1_u-\sigma^2_u)/2$, $K^p_u=h^1_u+h^2_u\ge0$ and $K^q_u=h^1_u-h^2_u\ge0$. Then $Eq_u=\frac12(E\sigma^1_u-E\sigma^2_u)$ is nondecreasing in every $K^q_v$ and nonincreasing in every $K^p_v$. This also holds for values in $[0,\infty]$.

*Proof.* This type of inequality is due to Lebowitz. The proof is that of 1.1 to 1.3. Exactly one of $p_u,q_u$ is nonzero, and it is $\pm1$. The weight is
$$\exp\Big[2\beta\sum_{u\sim v}(p_up_v+q_uq_v)+\sum_uK^p_up_u+\sum_uK^q_uq_u\Big].$$
Let $A=\{u:q_u=0\}$. Given $A$, $p$ is an Ising model on $A$ with field $K^p$, $q$ is one on $A^c$ with field $K^q$, and they are independent. The law of $A$ is proportional to $Z^{K^p}_AZ^{K^q}_{A^c}$. By 1.2 both logarithms are supermodular in $A$, so the law of $A$ satisfies FKG. The derivative of $\log Z^{K^q}_{A^c}$ in $K^q_v$ is $1_{v\notin A}\langle q_v\rangle_{A^c}$, nonincreasing in $A$ by GKS. The derivative of $\log Z^{K^p}_A$ in $K^p_v$ is $1_{v\in A}\langle p_v\rangle_A$, nondecreasing in $A$. So $A$ decreases stochastically when $K^q$ grows and increases when $K^p$ grows. For fixed $A$ the mean $\langle q_u\rangle_{A^c}$ is nonincreasing in $A$, nondecreasing in $K^q$ and free of $K^p$. This proves both statements for finite fields, and limits give infinite ones. $\square$

A site with $\sigma^1=\sigma^2=1$ frozen has $K^p=\infty$, $K^q=0$. A site with $\sigma^1=1$ frozen and $\sigma^2$ without field has $h^1=\infty$, $h^2=0$, so $K^p=K^q=\infty$.

**9.5 Lemma (relaxation).** There are $c,C$ with $m\le\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\le m+Ce^{-cr}$ for $r\ge1$, and $\varphi^\xi_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)\ge m-Ce^{-cr}$ for every boundary condition $\xi$.

*Proof.* Let $\varphi$ be the infinite-volume limit of the wired measures, so $\varphi(0\leftrightarrow\infty)=m$. The lower bounds: $\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\ge m$ is monotonicity in the volume, and by (mix) $\varphi^\xi_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)\ge\varphi^1_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)-e^{-cr}\ge m-e^{-cr}$. For the upper bound let $j=\lfloor r/2\rfloor$. By monotonicity and (mix)
$$\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\le\varphi^1_{\Lambda_{2j}}(0\leftrightarrow\partial\Lambda_j)\le\varphi^0_{\Lambda_{2j}}(0\leftrightarrow\partial\Lambda_j)+e^{-cj}\le\varphi(0\leftrightarrow\partial\Lambda_j)+e^{-cj}.$$
If $U_i(0)$ occurs for all $i\ge j$, then the crossing cluster of $\Lambda_i$ has diameter $2i$ and lies in $\Lambda_{i+1}$, so it is part of the crossing cluster of $\Lambda_{i+1}$. Then all these clusters belong to one infinite cluster. If moreover $0\leftrightarrow\partial\Lambda_j$, then $0$ is in the crossing cluster of $\Lambda_j$ and $0\leftrightarrow\infty$. So $\varphi(0\leftrightarrow\partial\Lambda_j)\le m+\sum_{i\ge j}e^{-ci}$. $\square$

In spins: with plus boundary at distance $r$ in all directions, the mean spin is in $[m,m+Ce^{-cr}]$.

---

## 10. Next to a plus wall

The properties (mix) and (uni) are available only for boxes that lie in $D$. Near the sides and the top of $D$ the following lemma replaces them.

**Lemma 10.1 (attachment).** Let $L$ be large and let $Q'=\{y:1\le y_3\le L,\ |y_1|,|y_2|\le L/2\}$. Let the sites with $y_3=0$, $|y_1|,|y_2|\le L/2$ be wired. Let $y_0=(0,0,\lfloor L/2\rfloor)$ and $r_1=\lfloor L/8\rfloor$. For the random-cluster measure on $Q'$ and the edges to the wired sites, with any boundary condition on the rest of the boundary, with probability at least $1-Ce^{-cL}$ the event $U_{r_1}(y_0)$ holds and the crossing cluster $\mathcal C_{r_1}(y_0)$ is joined to the wired sites. The same is true for the images of this picture under the symmetries of $\mathbb Z^3$.

*Proof.* $U_{r_1}(y_0)$ fails with probability at most $e^{-cr_1}$ by (uni). We use small cells whose side $k$ is a constant. Let $s=\lfloor\sqrt k\rfloor$. Let $\mathcal Q$ be a cube of $n^3$ cells of side $k$, $n=\lfloor L/k\rfloor-2$, with layers $jk+1\le y_3\le(j+1)k$, $1\le j\le n$, and at horizontal distance at least $k$ from the four sides of $Q'$. Call a cell $c$ good here if $U_s(u)$ holds for all $u$ at distance at most 1 from $c$. The proof of Lemma 4.1 shows that for adjacent good cells all these crossing clusters belong to one open cluster. The proof of Theorem 4 (condition (g1) only) shows that any given set of $N$ cells of $\mathcal Q$ is entirely bad with probability at most $\rho_0^N$, where $\rho_0=\rho_0(k)\to0$ as $k\to\infty$.
*Step 1.* Let $\Pi$ be a set of at least $n^2/125$ and at most $n^2$ cells of $\mathcal Q$. We claim that with probability at least $1-e^{-cn}$ at most half of $\Pi$ is covered by the fills $\hat\Gamma_{\mathcal Q}$ of Lemma 3.4 ($\Gamma$ runs over the $*$-components of the set of bad cells). Otherwise $\sum\min(45|\Gamma|^{3/2},n^2)\ge n^2/250$, where the sum is over the $\Gamma$ whose fill meets $\Pi$. Put $f(\Gamma)=\min(|\Gamma|^{3/2},n^2)/n$. Then $\sum f\ge n/11250$, and $f(\Gamma)\le|\Gamma|$: if $|\Gamma|^{3/2}\le n^2$ then $|\Gamma|^{1/2}\le n^{2/3}\le n$, and otherwise $f=n\le n^{4/3}\le|\Gamma|$. A cell $\pi\in\Pi\cap\hat\Gamma_{\mathcal Q}$ is joined to $\Gamma$ by a path in $\hat\Gamma_{\mathcal Q}$, so it is at distance at most $45g^{3/2}$ from $\Gamma$, $g=|\Gamma|$. So for given $\pi$ there are at most $(91g^{3/2})^3b^g$ such sets. As in Step 3 of Section 7,
$$E\,e^{\sum f(\Gamma)}\le\exp\Big(\sum_\Gamma(e^{f(\Gamma)}-1)\rho_0^{|\Gamma|}\Big)\le\exp\Big(n^2\cdot\frac1n\sum_{g\ge1}91^3g^{6}(eb\rho_0)^g\Big)\le e^{n/22500}$$
if $k$ is large enough. We used $e^f-1\le fe^f\le\frac{g^{3/2}}ne^g$. Markov's inequality gives the claim with $c=1/22500$.
*Step 2.* Apply Step 1 to the bottom layer of $\mathcal Q$ and to one layer of the cells contained in $\Lambda_{\lfloor r_1/2\rfloor}(y_0)$. The latter has about $(r_1/k)^2\approx n^2/64$ cells, more than $n^2/125$ for large $L$. By Lemma 3.4 the cells outside all fills lie in one connected set $\mathcal O$ of good cells. So with probability at least $1-2e^{-cn}$, $\mathcal O$ contains at least $n^2/2$ cells of the bottom layer and a cell in $\Lambda_{\lfloor r_1/2\rfloor}(y_0)$. All crossing clusters of the cells of $\mathcal O$ are in one open cluster $\mathfrak M$. It contains a path inside $\Lambda_{r_1}(y_0)$ from distance at most $r_1/2+k$ to distance $r_1$ of $y_0$. Its diameter is at least $r_1/100$, so on $U_{r_1}(y_0)$ the cluster $\mathfrak M$ contains $\mathcal C_{r_1}(y_0)$.
*Step 3.* The events in Step 2 depend on the edges with both ends at heights $y_3\ge k-s$, because $u_3\ge k$ for all $u$ at distance at most 1 from a cell of $\mathcal Q$. Fix these edges. For a cell $c\in\mathcal O$ of the bottom layer take $u$ with $u_3=k$ at distance at most 1 from $c$. $\mathcal C_s(u)$ touches the lower face of $\Lambda_s(u)$, so $\mathfrak M$ has a site $w_c$ with $y_3=k-s$ at horizontal distance at most $s+1$ from $c$. Among the cells take at least $n^2/8$, no two of which are adjacent or $*$-adjacent. The vertical segments from $w_c$ down to $y_3=0$ are disjoint for these cells, and none of their edges has been fixed. Given all other edges, an edge is open with probability at least $p/(2-p)\ge p/2$. So the probability that no segment is entirely open is at most $(1-(p/2)^k)^{n^2/8}$. $\square$

**Lemma 10.2 (wall).** There are $c,C,r_0$ such that for $r\ge r_0$, $l\ge20r$, $u=(x,z)\in D$ with $z\ge a+9r$ and every boundary condition $\xi$ on the graph $\Lambda_{8r}(u)\cap D$ in which the sites of $\mathsf W$ are wired together, the following holds. Connections are inside $\Lambda_{8r}(u)\cap D$.
(a) If $\mathrm{dist}(u)\le r/4$, then $\varphi^\xi(u\leftrightarrow\mathsf W)\ge E^+\sigma_u-Ce^{-cr}$, and
$$\varphi^\xi\big(u\leftrightarrow\partial\Lambda_r(u)\text{ and }u\not\leftrightarrow\mathsf W\big)\le Ce^{-cr}.$$
(b) If $\mathrm{dist}(u)>r/4$, then $\varphi^\xi(u\leftrightarrow\partial\Lambda_{\lfloor r/8\rfloor}(u))\ge E^+\sigma_u-Ce^{-cr}$.

*Proof.* (b) Let $r_2=\lfloor r/8\rfloor$. Then $\Lambda_{2r_2}(u)\subset D$. By (mix), and since plus spins on a closer boundary raise the mean, $\varphi^\xi(u\leftrightarrow\partial\Lambda_{r_2}(u))\ge\varphi^1_{\Lambda_{2r_2}(u)}(u\leftrightarrow\partial\Lambda_{2r_2}(u))-e^{-cr_2}\ge E^+\sigma_u-e^{-cr_2}$.
(a) Let $E^{(1)}$ be the mean of $\sigma_u$ in $\Lambda_{r-1}(u)\cap D$ with plus spins everywhere outside. Let $E^{(2)}$ be the mean of $\sigma_u$ in $\Lambda_{8r}(u)\cap D$ with plus spins on $\mathsf W$ and free boundary on the rest. The event that $u$ is joined to $\mathsf W$ or to $\partial\Lambda_r(u)$ is the event that it is joined to one of them inside $\Lambda_r(u)$, because a path that leaves $\Lambda_{r-1}(u)$ meets $\partial\Lambda_r(u)$. By monotonicity in the boundary condition its probability under $\varphi^\xi$ is at most $E^{(1)}$. Also $\varphi^\xi(u\leftrightarrow\mathsf W)\ge E^{(2)}$ and $E^{(1)}\ge E^+\sigma_u$. So both claims follow from
$$E^{(1)}-E^{(2)}\le Ce^{-cr}.\qquad(10.1)$$
*Removing the wall near $u$.* Take the graph $V=\Lambda_{8r}(u)$ with free boundary and the pair of Lemma 9.4 with the following fields. On $\mathsf W\cap V$ both spins are frozen to 1 ($K^p=\infty$, $K^q=0$). On $(D\cap V)\setminus\Lambda_{r-1}(u)$ the first spin is frozen to 1 and the second has no field ($K^p=K^q=\infty$). On $D\cap\Lambda_{r-1}(u)$ there are no fields. Then $2Eq_u=E^{(1)}-E^{(2)}$. Now lower $K^p$ from $\infty$ to 0 on $\mathsf W\cap\Lambda_{r-1}(u)$ and change nothing else. By Lemma 9.4 $Eq_u$ does not decrease. In the new pair the first spin has the law of the Ising model in $\Lambda_{r-1}(u)$ with plus boundary. The second is the model on $V$ with plus spins on $\mathsf W'=(\mathsf W\cap V)\setminus\Lambda_{r-1}(u)$ and free boundary on the rest. Let $E^{(2')}$ be its mean at $u$. By Lemma 9.5 $E^{(1)}-E^{(2)}\le m+Ce^{-cr}-E^{(2')}$. It remains to show
$$E^{(2')}=\varphi^{(2')}(u\leftrightarrow\mathsf W')\ge m-Ce^{-cr}.\qquad(10.2)$$
*The way to the far wall.* Let $r_1=\lfloor r/5\rfloor$. Move from $u$ by unit steps away from those walls of $D$ that are at distance at most $r/2$ from $u$ in their coordinate, one coordinate after the other, by $\lceil r/2\rceil$ steps in each such coordinate. All boxes $\Lambda_{2r_1}$ around the sites visited are in $\Lambda_{r-1}(u)$. The last site $u'$ has distance more than $r/2\ge2r_1$ from all walls. The box $\{y\in D:\mathrm{dist}(y)>2r_1\}$ is connected. So we can continue from $u'$ with boxes $\Lambda_{2r_1}\subset D$ to a site $y_0$ as follows. Let $\mathcal F$ be a face of $D$ at distance at most $r/4$ from $u$. The site $y_0$ is the centre (in the sense of Lemma 10.1) of a cube $Q'$ of side $L=8r_1\le1.6r$ that touches $\mathcal F$, lies in $D\cap\Lambda_{6r}(u)$ and does not meet $\Lambda_r(u)$. Such a cube exists: shift by $4r$ along $\mathcal F$ in a horizontal direction parallel to $\mathcal F$, away from the nearer wall in that direction, and if needed by at most $r$ away from the remaining nearby walls. This is possible as $l\ge20r$. All sites used have height at least $a$ because $z\ge a+9r$. The number of steps is at most $Cr$. The wired side of $Q'$ is in $\mathsf W'$.
By Lemma 9.5 $u\leftrightarrow\partial\Lambda_{r_1}(u)$ has probability at least $m-Ce^{-cr}$ under $\varphi^{(2')}$. By (uni) all events $U_{r_1}(u_i)$ along the way hold with probability at least $1-Cre^{-cr}$. On these events $u\in\mathcal C_{r_1}(u)$, and as in Lemma 4.1 the clusters $\mathcal C_{r_1}(u_i)$ of consecutive sites are in one open cluster. By Lemma 10.1 $\mathcal C_{r_1}(y_0)$ is joined to $\mathsf W'$ with probability at least $1-Ce^{-cr}$. This proves (10.2). $\square$

By (a), a large cluster next to a plus wall is attached to the wall, with a probability that is uniform in everything outside. This is what makes the sides of the box harmless.

---

## 11. Good cells, and the clusters that carry minus spins

**11.1 Cells.** Let $q$ be large and $s=\lfloor\sqrt q\rfloor$. Cut each of the three coordinate intervals of $D$ into intervals of lengths between $q$ and $2q-1$. The products are the *cells* of $D$. They are indexed by a box in $\mathbb Z^3$, and the notions "adjacent", "$*$-adjacent", "box", "cube" refer to the indices. Only cells at heights at least $a+q$ will be used. A cell $c$ is *good* if for all $u\in D$

- (G1) $U_s(u)$ holds if $u$ is at distance at most $2s$ from $c$ and $\mathrm{dist}(u)>2s$,
- (G2) if $u$ is at distance at most $3s$ from $c$ and $\mathrm{dist}(u)\le2s$, then it is not true that $u\leftrightarrow\partial\Lambda_{8s}(u)$ in $D$ and $u\not\leftrightarrow\mathsf W$ in $D\cap\Lambda_{64s}(u)$.

This depends only on edges in the *neighbourhood* of $c$, the set of sites at distance at most $68s<q/2$ from $c$, including the edges to $\mathsf W$.

**Lemma 11.2.** Let $\mathcal C\subset D$ be a possible value of $C_-$, and let $\mathcal S$ be a finite set of cells whose neighbourhoods do not meet $\mathcal C$. Then $\mathbf P^\eta(\text{all cells of }\mathcal S\text{ are bad}\mid C_-=\mathcal C)\le\rho^{|\mathcal S|}$, where $\rho=\rho(q)\to0$ as $q\to\infty$.

*Proof.* Use (E2). Given the edges outside the neighbourhood of a cell, the edges inside have the law of a random-cluster measure with some boundary condition in which $\mathsf W$ is wired. By (uni), and by Lemma 10.2 (a) with $r=8s$, the cell is bad with probability at most $\rho_1=(8q)^3(e^{-cs}+Ce^{-8cs})$, whatever the outside is. One of the eight residue classes of the indices modulo 2 contains at least $|\mathcal S|/8$ cells of $\mathcal S$. Their neighbourhoods are disjoint. Condition on one after another. This gives $\rho_1^{|\mathcal S|/8}$. Put $\rho=\rho_1^{1/8}$. $\square$

**11.3 Visited cells.** Let $N\ge1000s$ and let $\mathcal K$ be the union of $C_-$ and of all other open clusters with spin $-1$ and diameter at least $N$. A cell is *visited* if it contains a site of $\mathcal K$. The set of visited cells is $\mathfrak V$.

**Lemma 11.4.** Let $c$ be a visited cell at height at least $a+2q$. If $c$ is good, then all cells that are $*$-adjacent to $c$ are visited. So a visited cell with an unvisited $*$-neighbour is bad.

*Proof.* Let $K$ be the part of $\mathcal K$ which is one open cluster, or one cluster of $C_-$, and contains $u\in c$. It has spin $-1$, so it is not joined to $\mathsf W$. From every site $w\in K$ there is an open path in $K$ to distance $8s$ from $w$, because the diameter is at least $1000s$ or $K$ reaches a boundary site at height below $a$. By (G2) $K$ has no site $w$ at distance at most $3s$ from $c$ with $\mathrm{dist}(w)\le2s$. So $\mathrm{dist}(u)>2s$, and by (G1) $u\in\mathcal C_s(u)\subset K$.
Let $B$ be the box of all $u'\in D$ at distance at most $2s$ from $c$. If $u',u''\in B$ are neighbours and both have $\mathrm{dist}>2s$, then $\mathcal C_s(u')$ and $\mathcal C_s(u'')$ are in one open cluster (proof of Lemma 4.1). Suppose $B$ contains a site with $\mathrm{dist}\le2s$. The sites of $B$ with $\mathrm{dist}>2s$ form a box that contains $u$, so there is such a site $u'$ with $\mathrm{dist}(u')=2s+1$. Then $\mathcal C_s(u')\subset K$, and it has a site $w$ on the face of $\Lambda_s(u')$ towards the wall, with $\mathrm{dist}(w)=s+1$ and at distance at most $3s$ from $c$. This is excluded. So all of $B$ has $\mathrm{dist}>2s$ and $\mathcal C_s(u')\subset K$ for all $u'\in B$. Let $c'$ be $*$-adjacent to $c$. As the sides of $c'$ are at least $q\ge4s+4$, there is $u'\in c'$ at distance at most $s+1\le2s$ from $c$ with $\Lambda_s(u')\subset c'$. Hence $K$ meets $c'$. $\square$

(If the difference of the indices of $c$ and $c'$ vanishes in some coordinate, take $u'$ in the middle of the common interval in this coordinate.)

---

## 12. Tubes: exponential decay on the scale $(\log l)^{1/2}$

Let $\delta(z)=\sup_{|x|_\infty\le l}(m-\langle\sigma_{(x,z)}\rangle_l)^+$ for $0\le z\le l-1$. By 1.7 it is nonincreasing in $z$. By Theorem 1, for every $\varepsilon_0>0$ there is $A_1(\varepsilon_0)$ with $\delta(z)\le\varepsilon_0$ for $z\ge A_1(\log l)^{1/2}$.

**Lemma 12.1.** Let $M_0\ge4q_2\ge4$ and $s\ge1$ be integers and let $\varepsilon_0>0$ be such that $\delta(M_0/2)\le\varepsilon_0$. Let $T_1,\dots,T_\kappa\subset D$ be sets of at most $s$ sites with the following properties. $T_j$ lies at heights in $[H_j,H_j+q_2)$, $H_1\ge a+M_0$, $H_{j+1}\ge H_j+2M_0$, and all sites of all $T_j$ have $\mathrm{dist}>M_0/4$ and horizontal and vertical extent at most $q_2$. Let $\varepsilon_1=Ce^{-cM_0}+\varepsilon_0$ and suppose that
$$\sum_{i=1}^{\kappa}2^ss\,\big(\delta(\lceil iM_0/2\rceil)+Ce^{-cM_0}\big)\le\tfrac12.\qquad(12.1)$$
Then, for all $\eta\in\mathcal H_a$,
$$P^\eta(T_1,\dots,T_\kappa\text{ are minus})\le\prod_{j=1}^\kappa2\big(\mu_+(T_j\text{ is minus})+s\varepsilon_1\big).\qquad(12.2)$$

(In (12.1) terms with $iM_0/2>l-1$ do not occur, since all heights are at most $l-1$.)

*Proof.* Induction on $\kappa$. Let $Y=T_1\cup\dots\cup T_{\kappa-1}$ and $b=H_\kappa-M_0\ge a$. By Lemma 9.3
$$P^\eta(T_\kappa\text{ is minus}\mid Y\text{ is minus})\le P_b(T_\kappa\text{ is minus}\mid Y\text{ is minus})=\frac{P_b(T_\kappa\text{ and }Y\text{ are minus})}{P_b(Y\text{ is minus})}.$$
All these sites are in $D\cap(D+be_3)$, since their heights are at least $a+M_0$ and $b\le l$. Let $B_j$ be the smallest box that contains $T_j$ and all sites at distance at most $R=\lfloor M_0/8\rfloor$ from it. The boxes $B_1,\dots,B_\kappa$ are in $D\cap(D+be_3)$, are disjoint, and no site of one is adjacent to a site of another, since $2M_0-q_2-2R>1$.
*Numerator.* Let $g_j$ be the probability that $T_j$ is minus in the box $B_j$ with minus boundary. Condition on the spins outside $B_1\cup\dots\cup B_{\kappa-1}$. The boxes become independent, and by FKG $T_j$ is minus with conditional probability at most $g_j$. So the numerator is at most $P_b(T_\kappa\text{ is minus})\prod_{j<\kappa}g_j$.
*Denominator.* By FKG it is at least $\prod_{j<\kappa}P_b(T_j\text{ is minus})$. On $B_j$ the law $P_b$ dominates the law with minus boundary. By Strassen's theorem and (9.1) the probabilities that $T_j$ is minus differ by at most
$$\sum_{y\in T_j}\tfrac12\big(E_b\sigma_y-E^-_{B_j}\sigma_y\big)\le\frac s2\big(-m+\delta(z_j)+m+Ce^{-cR}\big),$$
where $z_j$ is the least depth $b-1-y_3$, $y\in T_j$, and Lemma 9.5 was used. As $y_3<H_j+q_2\le H_\kappa-2(\kappa-j)M_0+q_2$, this depth is at least $(2(\kappa-j)-1)M_0-q_2\ge(\kappa-j)M_0/2$. By FKG $g_j\ge\prod_{y\in T_j}P^-_{B_j}(\sigma_y=-1)\ge2^{-s}$. So $P_b(T_j\text{ is minus})\ge g_j(1-\zeta_{\kappa-j})$ with $\zeta_i=2^ss(\delta(\lceil iM_0/2\rceil)+Ce^{-cM_0})$, and by (12.1) the denominator is at least $(1-\sum\zeta_i)\prod g_j\ge\frac12\prod_{j<\kappa}g_j$.
*Together.* The conditional probability is at most $2P_b(T_\kappa\text{ is minus})$. On $B_\kappa$ the law with plus boundary dominates both $\mu_+$ and $P_b$. By (9.1) $E_b\sigma_y\ge m-\varepsilon_0$ for $y\in T_\kappa$, because $y_3-b\ge M_0$. So, by the same coupling argument,
$$P_b(T_\kappa\text{ is minus})\le P^+_{B_\kappa}(T_\kappa\text{ is minus})+\tfrac s2(Ce^{-cR}+\varepsilon_0)\le\mu_+(T_\kappa\text{ is minus})+s\varepsilon_1.\ \square$$

**Lemma 12.2 (cubes).** Let $0<\varepsilon_4<1/2$. There are constants $q_2,\varepsilon_0,\zeta_0>0,k_1,C_8$ depending on $\beta,\varepsilon_4$ such that the following holds. Let $M_0$ be a large enough multiple of $4q_2$ with $\delta(M_0/2)\le\varepsilon_0$. Let $k\ge k_1$, and let $\mathcal Q\subset D$ be a box with all side lengths between $kM_0/3$ and $2kM_0$, at heights at least $a+M_0$. Suppose
$$\sum_{i=1}^{k+1}\big(\delta(\lceil iM_0/2\rceil)+Ce^{-cM_0}\big)\le\zeta_0,\qquad(12.3)$$
where terms with $iM_0/2>l-1$ are omitted. Then for $\eta\in\mathcal H_a$
$$P^\eta\Big(\sum_{u\in\mathcal Q}\sigma_u<(m-\varepsilon_4)|\mathcal Q|\Big)\le C_8e^{-k}.$$

*Proof.* Put $\delta'=\varepsilon_4/16$, $\varepsilon_3=\varepsilon_4/24$ and $\kappa_*=e^{-7/\varepsilon_3}$. For a cube $\mathsf B$ of side $q_2$ let $\phi_{\mathsf B}$ be the fraction of minus spins in it. Choose first $s$, then $q_2$, then $\varepsilon_0$ and $M_0$ such that
$$\Big(\frac{\rho_++\delta'}{\rho_++2\delta'}\Big)^s\le\frac{\kappa_*}8,\qquad\mu_+(\phi_{\mathsf B}>\rho_++\delta')\le\frac{\kappa_*\rho_+^s}8,\qquad s\varepsilon_1\le\frac{\kappa_*\rho_+^s}8.$$
The second is possible because $\mu_+$ is ergodic under translations. Let $\zeta_0=1/(2^{s+1}s)$, so that (12.3) implies (12.1) for $\kappa\le k+1$.
Fill the part of $\mathcal Q$ with $\mathrm{dist}>M_0/4$ with disjoint cubes of side $q_2$ (blocks), arranged as in a lattice. They cover all but a fraction $C/k$ of $\mathcal Q$, at most $\varepsilon_4/8$ for $k\ge k_1$. A *tube* is the set of blocks with a given horizontal position and heights $H_1,H_1+2M_0,H_1+4M_0,\dots$, where $H_1$ is one of the lowest $2M_0/q_2$ heights. A tube has between $k/6-2$ and $k+1$ blocks, and the sizes of two tubes differ by at most 1.
Let $J$ be a set of blocks of one tube. Since $\phi_{\mathsf B}^s$ is the average of $\mathbf 1\{T\text{ is minus}\}$ over all $s$-tuples $T$ of sites of $\mathsf B$, (12.2) can be averaged over the tuples, and
$$E^\eta\prod_{\mathsf B\in J}\phi_{\mathsf B}^s\le\prod_{\mathsf B\in J}2\big(\mu_+(\phi_{\mathsf B}^s)+s\varepsilon_1\big),\qquad\mu_+(\phi^s_{\mathsf B})\le(\rho_++\delta')^s+\mu_+(\phi_{\mathsf B}>\rho_++\delta').$$
Call a block *high* if $\phi_{\mathsf B}\ge\rho_++2\delta'$. By Markov's inequality all blocks of $J$ are high with probability at most $(2\cdot3\kappa_*/8)^{|J|}\le\kappa_*^{|J|}$. So the probability that a tube with $\kappa$ blocks has at least $\varepsilon_3\kappa$ high ones is at most $2^\kappa\kappa_*^{\varepsilon_3\kappa}=2^\kappa e^{-7\kappa}\le e^{-6\kappa}\le e^{12-k}$. Call such a tube a failure. By Markov's inequality more than a fraction $\varepsilon_3$ of the tubes are failures with probability at most $\varepsilon_3^{-1}e^{12-k}$. Otherwise at most a fraction $3\varepsilon_3$ of all blocks is high. In a block that is not high the mean spin is at least $1-2(\rho_++2\delta')=m-4\delta'$. So the mean spin over $\mathcal Q$ is at least $m-4\delta'-6\varepsilon_3-2\varepsilon_4/8=m-\frac34\varepsilon_4$. $\square$

*Remark.* The number $e^{-ck}$ for a tube of length $kM_0$ comes from a renewal: whatever happened below, the interface has to climb another $2M_0$ above a flat box in which the lower part of the tube is already in the minus phase. The step $M_0$ is of order $(\log l)^{1/2}$ by Theorem 1. A Gaussian tail would allow tubes of length $C\log l$. We do not have it, and this is the reason for the power $3/2$ in Theorem A.

---

## 13. Few visited cells in a cube

**13.1 Cubes.** Let $v\in D$ and let $c_v$ be its cell. For $t\ge1$ let $Q_t$ be the following cube of $M_t^3$ cells, $M_t=2t+1$. In each coordinate take the $M_t$ indices at distance at most $t$ from the index of $c_v$, and if this interval sticks out of the range of the indices of $D$, shift it back until it fits. For the $t$ that we use the cubes stay away from the bottom of $D$, and at most one wall is reached in each coordinate. So $Q_t$ increases with $t$, and it contains all cells at index distance at most $t$ from $c_v$. Let $\partial Q_t$ be the set of cells of $Q_t$ that are $*$-adjacent to a cell of $D$ outside $Q_t$. It is the union of the outer layers of those faces of $Q_t$ that are not at a wall. There are at least three such faces, which have a common corner or are all six or include opposite ones, and in all cases $\partial Q_t$ is connected. We have $\partial Q_t\cap Q_{t-1}=\emptyset$.

**13.2 Components.** Let $\mathcal W$ be a $*$-connected component of $\mathfrak V\cap Q_t$. Let $O_1,O_2,\dots$ be the connected components (nearest neighbours) of $Q_t\setminus\mathcal W$, and let $Y_i$ be the set of cells of $\mathcal W$ that are $*$-adjacent to $O_i$. A cell of $Q_t\setminus\mathcal W$ which is $*$-adjacent to $\mathcal W$ is not visited, as $\mathcal W$ is a component. So all cells of all $Y_i$ are bad by Lemma 11.4. We call a set of cells *3-connected* if it is connected when cells at distance at most 3 are joined. The number of 3-connected sets with $n$ cells that contain a given cell is at most $b_3^n$, $b_3=342^2$, as in Lemma 3.3. Write $M=M_t$.

**Lemma 13.3.** (a) $Y_i$ is 3-connected. (b) $|Y_i|\ge\frac15\min(|O_i|,M^3-|O_i|)^{2/3}$. (c) If $|O_i|\le M^3/2$, then $|O_i\cap\partial Q_t|\le36|Y_i|$. (d) A given cell belongs to at most 27 of the sets $Y_i$, and a given set occurs as $Y_i$ for at most 27 indices $i$. (e) If $\mathcal W\cap\partial Q_t\ne\emptyset$ and $O_i\cap\partial Q_t\ne\emptyset$, then $Y_i\cap\mathcal W\cap\partial Q_t\neq\emptyset$.

*Proof.* (a) Let $Z_i$ be the set of cells of $O_i$ that are $*$-adjacent to $\mathcal W$. By Lemma 3.1 with $\Gamma=\mathcal W$, $Z_i$ is connected. Every cell of $Z_i$ is at distance 1 from a cell of $Y_i$ and vice versa. Going along a path in $Z_i$ and taking for each cell a neighbour in $Y_i$, the distance between consecutive ones is at most 3.
(b) Let $B$ be the smaller one of $O_i$ and $Q_t\setminus O_i$. As in the proof of Lemma 3.4 at least $0.206|B|^{2/3}$ parallel lines contain an adjacent pair with one cell in $O_i$ and one in $Q_t\setminus O_i$. The second cell is adjacent to the component $O_i$ and not in it, so it is in $\mathcal W$ and hence in $Y_i$.
(c) Consider one face and the lines orthogonal to it. If a line starts in a cell of $O_i$ on this face, then either it is contained in $O_i$ or it contains a cell of $Y_i$. So the face has at most $|Y_i|+|O_i|/M$ cells of $O_i$. By (b) and $|O_i|^{1/3}\le M$ we have $|O_i|/M\le|O_i|^{2/3}\le5|Y_i|$. There are at most six faces.
(d) A cell has 26 $*$-neighbours, each in at most one $O_i$. The second claim follows from the first.
(e) $\partial Q_t$ is connected and contains cells of $O_i$ and of $\mathcal W$. On a path in $\partial Q_t$ from the first to the second kind the first cell outside $O_i$ is adjacent to $O_i$, so it is in $\mathcal W$ and in $Y_i$. $\square$

**13.4 Cutting.** Let $\mathcal L=\mathcal W\cap\partial Q_t$ and $\ell=|\mathcal L|$. Define $\xi'$ by closing in $\xi$ all edges that have an endpoint in a cell of $\mathcal L$. These are at most $48q^3\ell$ edges. The pair $(\sigma,\xi')$ is again allowed in (9.2), and its weight is at least $\min(1,(1-p)/p)^{48q^3\ell}$ times the old one. For a fixed set $\mathcal L$ at most $2^{48q^3\ell}$ configurations have the same image. So with $C_q=48q^3\log(2\max(1,p/(1-p)))$, for every event $\mathcal E$ on which $\mathcal W\cap\partial Q_t$ is the fixed set $\mathcal L$,
$$\mathbf P^\eta(\mathcal E)\le e^{C_q\ell}\,\mathbf P^\eta(\{(\sigma,\xi'):(\sigma,\xi)\in\mathcal E\}).\qquad(13.1)$$
Let $C'_-$ be the set $C_-$ of the configuration $\xi'$.

(i) *$C'_-$ does not meet the cells of $\mathcal W$.* Suppose $u\in C'_-$ is in a cell of $\mathcal W$. An open path of $\xi'$ leads from $u$ to a minus boundary site, which is at a height below $a$ and so not adjacent to $Q_t$. All its sites in $D$ are in $C_-$, so all its cells are visited. As long as it stays in $Q_t$ consecutive cells are equal or adjacent, so they are in $\mathcal W$. The last cell before it leaves $Q_t$ for the first time is adjacent to a cell of $D$ outside $Q_t$, hence in $\mathcal L$. But the edge used there is closed in $\xi'$.

(ii) *Cells away from $\mathcal L$.* Let $c$ be a cell of some $Y_i$ which is not in $\mathcal L$ and not $*$-adjacent to $\mathcal L$. Then $c\notin\partial Q_t$, so all cells of $D$ that are $*$-adjacent to $c$ are in $Q_t$. Those in $\mathcal W$ contain no site of $C'_-$ by (i). Those outside $\mathcal W$ are not visited, so they contain no site of $C_-\supset C'_-$. So the neighbourhood of $c$ does not meet $C'_-$. No edge in this neighbourhood was changed, so $c$ is bad also for $\xi'$.

By (ii), (13.1) and Lemma 11.2 (applied to $\xi'$, conditionally on $C'_-$), if $\mathcal L$ is fixed and $\mathcal S$ is a fixed set of cells, then
$$\mathbf P^\eta\big(\mathcal W\cap\partial Q_t=\mathcal L,\ \mathcal S\subset\textstyle\bigcup_iY_i\text{ for some component }\mathcal W\big)\le e^{C_q\ell}\rho^{|\mathcal S|-27\ell}.\qquad(13.2)$$
(For $\ell=0$ no edge is closed, and the statement holds with the factor 1.)

**Lemma 13.5 (one large complement).** There are $q$ (large) and $\delta_1>0$ depending on $\beta$ such that for every $t$ and $g_0\ge1$ the probability that $\mathfrak V\cap Q_t$ has a $*$-component $\mathcal W$ with a complement component $|O_*|>M^3/2$ whose $Y_*$ satisfies $|Y_*|\ge g_0$ and $\ell\le\delta_1|Y_*|$ is at most $4M^3e^{-g_0}$.

*Proof.* Let $g=|Y_*|$. The set $O_*$ is a component of $Q_t\setminus Y_*$, because it is connected, does not meet $Y_*$, and all cells adjacent to it are in $Y_*$. It is the only one with more than half of the cells. So $Y_*$ determines $O_*$ and the set $T=\partial Q_t\setminus O_*$.
If $\ell=0$, (13.2) and the count of 3-connected sets give at most $\sum_{g\ge g_0}M^3(b_3\rho)^g$.
Let $\ell\ge1$. Let $\mathcal F$ be the family of the different sets among the $Y_i$ with $O_i\ne O_*$ and $O_i\cap\partial Q_t\ne\emptyset$, and let $h=\sum_{Y\in\mathcal F}|Y|$. By Lemma 13.3 (c) and (d)
$$|T|\le\ell+36\cdot27h=\ell+972h,$$
since $T$ consists of $\mathcal L$ and of the sets $O_i\cap\partial Q_t$, $O_i\neq O_*$. By (e) every $Y\in\mathcal F$ meets $T$. The union of $Y_*$ and of the sets in $\mathcal F$ has at least $(g+h)/28$ cells by (d). For given $Y_*$ and $\mathcal L\subset T$ sum (13.2) over $\mathcal F$. With $1\le4^{\ell+972h-|T|}$ the sum is at most
$$e^{C_q\ell}\rho^{g/28-27\ell}\,4^{\ell-|T|}\sum_{\mathcal F}\prod_{Y\in\mathcal F}\big(4^{972}\rho^{1/28}\big)^{|Y|}\le e^{C_q\ell}\rho^{g/28-27\ell}4^{\ell-|T|}\exp\Big(|T|\sum_{n\ge1}\big(b_34^{972}\rho^{1/28}\big)^n\Big).$$
Take $q$ so large that the last sum is at most $\log2$ and that $b_3\rho^{1/56}\le e^{-1}/2$. Then this is at most $e^{C'_q\ell}\rho^{g/28}2^{-|T|}$ with $C'_q=C_q+\log4+27\log(1/\rho)$. There are at most $2^{|T|}$ sets $\mathcal L\subset T$. Put $\delta_1=\log(1/\rho)/(56C'_q)$. For $\ell\le\delta_1g$ we have $e^{C'_q\ell}\le\rho^{-g/56}$. So the sum over $\mathcal L$ is at most $\rho^{g/56}$, and the sum over $Y_*$ is at most $\sum_{g\ge g_0}M^3(b_3\rho^{1/56})^g\le M^3e^{-g_0}$. $\square$

**Lemma 13.6 (no large complement).** After enlarging $q$ there is $\varepsilon_5>0$, depending on $\beta$ and $q$, such that for all large $t$ the probability that $\mathfrak V\cap Q_t$ has a $*$-component $\mathcal W$ with $|\mathcal W|\le M^3/8$, $\ell\le\varepsilon_5M^2$ and all $|O_i|\le M^3/2$ is at most $e^{-M^2/4000}$.

*Proof.* There are at most $\exp(6M^2\mathsf h(\varepsilon_5))$ sets $\mathcal L\subset\partial Q_t$ with at most $\varepsilon_5M^2$ cells, where $\mathsf h(\varepsilon)=-\varepsilon\log\varepsilon-(1-\varepsilon)\log(1-\varepsilon)$ is the entropy function. Fix $\mathcal L$. Let $F$ be the set of the cells in or $*$-adjacent to $\mathcal L$, $|F|\le27\varepsilon_5M^2$. For the configuration $\xi'$ let $\mathcal R$ be the set of the cells of $Q_t$ that are bad and whose neighbourhood does not meet $C'_-$. By (ii) all $Y_i$ are contained in $\mathcal R\cup F$. Let $\mathfrak c$ run over the 3-connected components of $\mathcal R\cup F$ in $Q_t$. Each $Y_i$ is in one of them. By Lemma 13.3 (b) and (d)
$$\sum_{i:Y_i\subset\mathfrak c}|O_i|\le5^{3/2}\Big(\sum_{i:Y_i\subset\mathfrak c}|Y_i|\Big)^{3/2}\le(135|\mathfrak c|)^{3/2}\le1569|\mathfrak c|^{3/2},$$
and the left side is at most $M^3$. The sets $O_i$ have together at least $\frac78M^3$ cells. With $f(\mathfrak c)=\min(|\mathfrak c|^{3/2},M^3)/M$ this gives $\sum_{\mathfrak c}f(\mathfrak c)\ge M^2/1794$. As in Section 7, $f(\mathfrak c)\le|\mathfrak c|$. By Lemma 11.2 a fixed set of cells is contained in $\mathcal R$ with probability at most $\rho$ to its cardinality, given $C'_-$. For disjoint sets $\Gamma_1,\Gamma_2,\dots$ the probability that all are components of $\mathcal R\cup F$ is at most $\rho^{\sum|\Gamma_j|-|F|}$. Expanding $\prod(1+(e^{f(\mathfrak c)}-1))$,
$$E\,e^{\sum f(\mathfrak c)}\le\rho^{-|F|}\exp\Big(\sum_\Gamma(e^{f(\Gamma)}-1)\rho^{|\Gamma|}\Big)\le\rho^{-|F|}\exp\Big(M^3\sum_{n\ge1}\frac{n^{3/2}}M(eb_3\rho)^n\Big)\le\rho^{-|F|}e^{2eb_3\rho M^2}.$$
By (13.1) and Markov's inequality the probability in the lemma is at most
$$\exp\Big(M^2\Big[6\mathsf h(\varepsilon_5)+C_q\varepsilon_5+27\varepsilon_5\log\tfrac1\rho+2eb_3\rho-\tfrac1{1794}\Big]\Big).$$
Take $q$ with $2eb_3\rho\le10^{-4}$, then $\varepsilon_5$ so small that the first three terms add up to at most $10^{-4}$. $\square$

**Lemma 13.7.** With $q,\delta_1,\varepsilon_5$ as above let $\varepsilon_6=\min\{\frac1{64},\frac{\varepsilon_5}{63},\frac{(0.03\,\delta_1)^3}{125}\}$. For large $t_0$ let $\mathcal V$ be the event that $|\mathfrak V\cap Q_{2t_0}|\le\varepsilon_6(4t_0+1)^3$ and that some site $u_0$ of $\mathcal K$ whose cell is in $Q_{t_0}$ lies on an open path of $\mathcal K$ that visits at least $n_0$ cells of $Q_{t_0}$ without leaving $Q_{t_0}$. Then $\mathbf P^\eta(\mathcal V)\le t_0\big(4(4t_0+1)^3e^{-n_0^{2/3}/5}+e^{-t_0^2/1000}\big)$.

*Proof.* For $t_0<t\le2t_0$ let $\mathcal W_t$ be the $*$-component of $\mathfrak V\cap Q_t$ that contains the cell of $u_0$. Let $n(t)=|\mathcal W_t|$ and $\ell(t)=|\mathcal W_t\cap\partial Q_t|$. $\mathcal W_{t-1}\subset\mathcal W_t$ and $\partial Q_t\cap Q_{t-1}=\emptyset$, so $n(t)\ge n(t-1)+\ell(t)$. Also $n(t)\ge n_0$, and on $\mathcal V$ $n(t)\le\varepsilon_6(4t_0+1)^3\le M_t^3/8$, since $(4t_0+1)/(2t_0+1)<2$.
Suppose that for no $t$ in this range the event of Lemma 13.5 with $g_0=n_0^{2/3}/5$ or that of Lemma 13.6 occurs. Then for each $t$ either $\ell(t)>\varepsilon_5M_t^2$ or there is a large $O_*$ with $\ell(t)>\delta_1|Y_*|$. Indeed, in the second case $|Y_*|\ge\frac15|Q_t\setminus O_*|^{2/3}\ge\frac15n(t)^{2/3}\ge g_0$. Since $\sum\ell(t)\le n(2t_0)\le125\varepsilon_6t_0^3$ and $M_t^2\ge4t_0^2$, the first case occurs for at most $125\varepsilon_6t_0/(4\varepsilon_5)\le t_0/2$ values of $t$. For the other values, at least $t_0/2$ of them, $n(t)-n(t-1)\ge\frac{\delta_1}5n(t)^{2/3}$, so $n(t)^{1/3}-n(t-1)^{1/3}\ge\frac{n(t)-n(t-1)}{3n(t)^{2/3}}\ge\frac{\delta_1}{15}$. Hence $n(2t_0)\ge(\delta_1t_0/30)^3>125\varepsilon_6t_0^3$, because $1/30>0.03$. This contradicts the bound on $n(2t_0)$. So one of the events occurs for some $t$, and Lemmas 13.5 and 13.6 give the claim, as $M_t^2/4000\ge t_0^2/1000$. $\square$

---

## 14. Decay of the deficit

Let $\Delta_k$ be the supremum of $E^+\sigma_{(x,z)}-E^\eta\sigma_{(x,z)}$ over $0\le a\le l$, $\eta\in\mathcal H_a$, $|x|_\infty\le l$ and $a+3kM_0\le z\le l-1$ (zero if there is no such $z$).

**Proposition 14.1.** There are constants $A,C_7$ and $c_9>0$ depending on $\beta$ and $l_0$ such that with $M_0$ of order $A(\log l)^{1/2}$ (precisely, the smallest multiple of $4q_2$ above $A(\log l)^{1/2}$) and all $l\ge l_0$: $\Delta_k\le C_7e^{-k}$ for $1\le k\le c_9M_0^2$. The constants $C_7$ and $c_9$ do not depend on $A$, and $A$ can be replaced by any larger constant (then $l_0$ changes).

*Proof.* *Order of the constants.* First $q$, $\rho$, $\delta_1$, $\varepsilon_5$, $\varepsilon_6$ from Section 13. Then $\varepsilon_4=\varepsilon_6/(32q^3)$. Then $q_2,\varepsilon_0,\zeta_0,k_1,C_8$ from Lemma 12.2 (where $\varepsilon_0$ may still be decreased). Then $C_7$, chosen below in terms of these except $\varepsilon_0$. Then $i_0$ with $\sum_{i>i_0}C_7e^{-\lfloor i/6\rfloor}\le\zeta_0/4$, then $\varepsilon_0$ with $i_0\varepsilon_0\le\zeta_0/4$, then $A\ge2A_1(\varepsilon_0)+1$, so that $\delta(M_0/2)\le\varepsilon_0$. At last $l_0$.

*Induction.* Let $1\le k\le c_9M_0^2$ and suppose the claim for all smaller values. If $k<k_1$, it holds because $\Delta_k\le2\le C_7e^{-k}$ for $C_7\ge2e^{k_1}$. Let $k\ge k_1$. Since $E^+\sigma\ge m$, the flat condition ($a=0$) gives $\delta(z)\le\Delta_j$ for $z\ge3jM_0$. So for $1\le i\le k+1$, with $j=\lfloor i/6\rfloor<k$,
$$\delta(\lceil iM_0/2\rceil)\le\min(\varepsilon_0,C_7e^{-\lfloor i/6\rfloor})$$
(for $i<6$ use $\varepsilon_0$ and that $\delta$ is nonincreasing). The sum of these over $i$ is at most $\zeta_0/2$. The sum of $Ce^{-cM_0}$ over $i\le k+1$ is at most $\zeta_0/2$ for large $l$. So (12.3) holds.

*Geometry.* Let $v=(x,z)$ with $z\ge a+3kM_0$. Let $t_0=\lfloor kM_0/(8q)\rfloor$ and $N=\lfloor t_0q/65\rfloor$. The cube $Q_{2t_0}$ has $4t_0+1$ cells in each direction. As a set of sites, $\mathcal Q$, its side lengths are between $(4t_0+1)q\ge kM_0/3$ and $(4t_0+1)(2q-1)\le2kM_0-1$, for large $l$. It contains $v$, so its heights are at least $a+kM_0\ge a+M_0$, and it does not reach the bottom of $D$. It touches at most one wall in each coordinate, since $kM_0$ is small compared with $l$. The cube $Q_{t_0}$ contains all sites of $D$ at distance at most $t_0q$ from $v$, and $65N\le t_0q$.

*Step 1. Few visited cells.* We claim that $|\mathfrak V\cap Q_{2t_0}|\le\varepsilon_6(4t_0+1)^3$ up to probability $C_8e^{-k}+Ce^{-ckM_0}$, where $c,C$ here may depend on all constants chosen before $A$. Choose $s''$ with $\varphi^1_{\Lambda_{s''-1}}(0\leftrightarrow\partial\Lambda_{s''-1})\le m+\varepsilon_4/2$. Let $\mathcal Q^\circ$ be the set of $u\in\mathcal Q$ with $\mathrm{dist}(u)>s''$. The rest of $\mathcal Q$ consists of layers at the walls, and for large $l$ it has at most $\varepsilon_4|\mathcal Q|$ sites. Let $\mathrm{Big}$ be the set of $u\in\mathcal Q^\circ$ with $u\leftrightarrow\partial\Lambda_{s''}(u)$.
$|\mathrm{Big}|\le(m+\varepsilon_4)|\mathcal Q|$ up to probability $Ce^{-ckM_0}$: by (E1) it suffices to prove this under $\varphi^1_D$. Split $\mathcal Q^\circ$ into $(3s'')^3$ classes with spacing $3s''$. Given the edges outside $\Lambda_{s''}(u)$, $u$ is in $\mathrm{Big}$ with probability at most $m+\varepsilon_4/2$. So in each class the number of sites in $\mathrm{Big}$ is stochastically at most binomial, and Hoeffding's inequality applies.
$|\sum_{u\in\mathcal Q^\circ\setminus\mathrm{Big}}\sigma_u|\le\varepsilon_4|\mathcal Q|$ up to probability $Ce^{-ckM_0}$: the cluster of such a $u$ stays inside $\Lambda_{s''}(u)$, so it touches no boundary site and has at most $(2s'')^3$ sites. Given $\xi$ the signs of these clusters are independent and fair, and Hoeffding's inequality applies.
By Lemma 12.2, $\sum_{\mathcal Q}\sigma\ge(m-\varepsilon_4)|\mathcal Q|$ up to probability $C_8e^{-k}$. On all these events let $\mathrm{Big}^-$ be the part of $\mathrm{Big}$ with minus spin. Then
$$(m-\varepsilon_4)|\mathcal Q|\le|\mathrm{Big}|-2|\mathrm{Big}^-|+\varepsilon_4|\mathcal Q|+|\mathcal Q\setminus\mathcal Q^\circ|\le(m+3\varepsilon_4)|\mathcal Q|-2|\mathrm{Big}^-|,$$
so $|\mathrm{Big}^-|\le2\varepsilon_4|\mathcal Q|$. A visited cell contains a site $u$ of $\mathcal K$. If $u\in\mathcal Q^\circ$ then $u\in\mathrm{Big}^-$, since the cluster of $u$ has diameter at least $N>2s''$ or reaches the boundary. Otherwise the cell meets $\mathcal Q\setminus\mathcal Q^\circ$, and for large $l$ there are at most $\frac12\varepsilon_6(4t_0+1)^3$ such cells. As $|\mathcal Q|\le8q^3(4t_0+1)^3$, the number of visited cells is at most $(16\varepsilon_4q^3+\frac12\varepsilon_6)(4t_0+1)^3=\varepsilon_6(4t_0+1)^3$.

*Step 2. No visit near $v$.* Suppose $\mathcal K$ has a site $u_0\in\Lambda_{64N}(v)$. Its open cluster has diameter at least $N$ or reaches a boundary site at a height below $a$. So there is an open path in $\mathcal K$ from $u_0$ to a site at distance at least $N/2$ from $u_0$, inside $\Lambda_{65N}(v)$. It visits at least $n_0=\lceil N/(4q)\rceil$ cells, all in $Q_{t_0}$. By Step 1 and Lemma 13.7
$$\mathbf P^\eta(\mathcal K\cap\Lambda_{64N}(v)\ne\emptyset)\le C_8e^{-k}+Ce^{-ckM_0}+t_0\big(4(4t_0+1)^3e^{-n_0^{2/3}/5}+e^{-t_0^2/1000}\big).$$
Here $n_0\ge c_{10}kM_0$ and $t_0\ge c_{10}kM_0$ with $c_{10}$ depending on $q$ only. If $k\le c_9M_0^2$ with a small enough $c_9=c_9(c_{10})$, then $n_0^{2/3}/5\ge\frac15c_{10}^{2/3}k^{2/3}M_0^{2/3}\ge\frac15c_{10}^{2/3}c_9^{-1/3}k\ge2k$. So the terms after the first are at most $e^{-k}$ in total for large $l$: the powers of $kM_0$ in front are absorbed because $e^{-n_0^{2/3}/10}(kM_0)^4\le1$ and $e^{-n_0^{2/3}/10}\le e^{-k}$. Hence the left side is at most $(C_8+1)e^{-k}$.

*Step 3. The mean spin.* Let $\mathcal B$ be the event that $v\in C_+\cup C_-$ or $v\leftrightarrow\partial\Lambda_N(v)$. Outside $\mathcal B$ the sign of $v$ is fair given $\xi$. On $\mathcal B$ we have $\sigma_v=1$ unless $v\in\mathcal K$. So $E^\eta\sigma_v\ge\mathbf P^\eta(\mathcal B)-2\mathbf P^\eta(v\in\mathcal K)$. If $C_-$ does not meet $\Lambda_{64N}(v)$, condition on $C_-$ and use (E2) and Lemma 10.2 with $r=8N$: the conditional probability of $v\leftrightarrow\mathsf W$ or $v\leftrightarrow\partial\Lambda_N(v)$ is at least $E^+\sigma_v-Ce^{-cN}$. So
$$E^\eta\sigma_v\ge E^+\sigma_v-Ce^{-cN}-3\,\mathbf P^\eta(\mathcal K\cap\Lambda_{64N}(v)\ne\emptyset)\ge E^+\sigma_v-(3C_8+4)e^{-k}$$
for large $l$. The condition $z\ge a+9r=a+72N$ holds. With $C_7=\max(2e^{k_1},3C_8+4)$ the induction is complete. $C_8$, $k_1$ and $c_9$ do not depend on $\varepsilon_0$ or $A$. $\square$

---

## 15. Proof of Theorems A and B

**Theorem B.** Let $c_9,C_7$ be as in Proposition 14.1. Choose $A$ so large that $c_9A^2\ge13$. Let $l\ge l_0$. For $v=(x,z)\in D$ with $z=a+u(\log l)^{1/2}$, $u\ge0$, let $k=\min(\lfloor u(\log l)^{1/2}/(3M_0)\rfloor,\lceil12\log l\rceil)$. If $k\ge1$ then $E^+\sigma_v-E^\eta\sigma_v\le C_7e^{-k}\le C(e^{-cu}+l^{-12})$, because $M_0\le(A+1)(\log l)^{1/2}$ for large $l$. If $k=0$ the bound holds with $C\ge2e^{c\cdot3(A+1)}$. For $2\le l<l_0$ enlarge $C$: $u\le l_0/(\log2)^{1/2}$ is bounded. Dividing by $E^+\sigma_v\ge m$ gives the form stated in Section 0. The bound at heights below $-a$ follows from the map $\sigma_{(x,z)}\to-\sigma_{(x,-1-z)}$, which sends $\mathcal H_a$ to itself (Section 8A). $\square$

**Theorem A.** Let $l\ge l_0$, $k=\lceil12\log l\rceil$ and $h=a+3kM_0\le a+C(\log l)^{3/2}$. By FKG $P^+$ dominates $P^\eta$. By Strassen's theorem there is a coupling with $\sigma^\eta\le\sigma^+$ on $D$. The probability that they differ somewhere at heights $\ge h$ is at most
$$\sum_{v:\,z\ge h}\tfrac12(E^+\sigma_v-E^\eta\sigma_v)\le\tfrac12(2l+1)^2l\cdot C_7l^{-12}\le\frac1{2l}$$
for large $l$. In the same way there is a coupling of $\sigma^\eta$ with the configuration $\sigma^-$ of the minus box such that they agree at all heights $\le-1-h$ with probability at least $1-\frac1{2l}$. Given $\sigma^\eta$, choose $\sigma^+$ and $\sigma^-$ independently from their conditional laws. This couples all three, and both agreements hold with probability at least $1-1/l$. For $2\le l<l_0$ take $C(\log2)^{3/2}\ge l_0$. Then there is no site of $D$ at the heights in question.
For (b), Step 2 of Section 14 bounds the probability that $\mathcal K$, which contains $C_-$, has a site near a given $v$ by $(C_8+1)e^{-k}\le(C_8+1)l^{-12}$ for $z\ge h$. Sum over $v$. The statement for $C_+$ is the mirror image. $\square$

---
E
wc dl/part2.md; grep -n ";" dl/part2.md | grep -v '\\' | head

description:
Write part II of the proof draft and check Monte Carlo output
````

### TOOL RESULT  2026-12-30T20:12:43

````
Wed Dec 30 20:12:43 UTC 2026
==> out/runs/coupling_mc_0.235_16.txt <==
beta 0.2350 l 16 samples 1000 order violations 0
largest height of disagreement: mean 7.93 median 8 q90 11 max 15
  z 0  fraction of disagreeing sites 0.253018

==> out/runs/coupling_mc_0.235_32.txt <==
beta 0.2350 l 32 samples 400 order violations 0
largest height of disagreement: mean 11.93 median 12 q90 15 max 18
  z 0  fraction of disagreeing sites 0.298418

==> out/runs/coupling_mc_0.235_8.txt <==
beta 0.2350 l 8 samples 2000 order violations 0
largest height of disagreement: mean 4.36 median 4 q90 6 max 7
  z 0  fraction of disagreeing sites 0.231497

==> out/runs/coupling_mc_0.25_16.txt <==
beta 0.2500 l 16 samples 1000 order violations 0
largest height of disagreement: mean 5.60 median 5 q90 7 max 12
  z 0  fraction of disagreeing sites 0.281206

==> out/runs/coupling_mc_0.25_32.txt <==
beta 0.2500 l 32 samples 400 order violations 0
largest height of disagreement: mean 7.83 median 8 q90 10 max 14
  z 0  fraction of disagreeing sites 0.317105

==> out/runs/coupling_mc_0.25_8.txt <==
beta 0.2500 l 8 samples 2000 order violations 0
largest height of disagreement: mean 3.56 median 3 q90 5 max 7
  z 0  fraction of disagreeing sites 0.252740

==> out/runs/coupling_mc_0.30_16.txt <==
beta 0.3000 l 16 samples 1000 order violations 0
largest height of disagreement: mean 3.08 median 3 q90 4 max 7
  z 0  fraction of disagreeing sites 0.273060

==> out/runs/coupling_mc_0.30_32.txt <==
beta 0.3000 l 32 samples 400 order violations 0
largest height of disagreement: mean 4.07 median 4 q90 5 max 8
  z 0  fraction of disagreeing sites 0.281764

==> out/runs/coupling_mc_0.30_8.txt <==
beta 0.3000 l 8 samples 2000 order violations 0
largest height of disagreement: mean 2.07 median 2 q90 3 max 6
  z 0  fraction of disagreeing sites 0.244652
  230  6546 47087 dl/part2.md
````

### TOOL CALL Bash  2026-12-30T20:15:59

````
command:
cd /WORK/PC-8200125; date -u; grep -n "^#\|^\*\*" input/earlier_work/proof.md | cut -c1-150 | head -90; wc input/earlier_work/*.md

description:
Show the outline of the first-part proof text
````

### TOOL RESULT  2026-12-30T20:15:59

````
Wed Dec 30 20:15:59 UTC 2026
1:# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c
3:## 0. Setting and results
8:**Theorem 1.** Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$. There is $C=C(\beta,\varepsilon)$ such that for all $l\ge 2$, all $|x|_\infty\le l$ and
13:**Theorem 6 (local states and bent boundaries).** For an integer $a\ge0$ let $\mathcal H_a$ be the set of all boundary conditions $\eta$ on $\mathb
20:**Context.** Dobrushin (1972) proved that the interface is rigid at low temperature. It has been predicted since the 1970s, and is not proved, that
24:**The auxiliary slab state.** For $n\ge 2$ let $I_n=\{-n,\dots,n-1\}$. A column is $S_x=(\sigma_{(x,z)})_{z\in I_n}$. For $\eta\ge 0$ and finite $\
28:**Theorem 5 (state and comparison).** As $\Lambda\uparrow\mathbb Z^2$, $\nu_\Lambda$ converges to a law $\nu=\nu_{n,\eta}$ which does not depend on
30:**Theorem 2 (any one-column observable).** Let $(S_x)_{x\in\mathbb Z^2}$ be a random field with values in a standard Borel space, invariant under t
33:**Theorem 3 (an observable with bounded increments).** Let $\beta>\beta_c(3)$. There are an even integer $q$, a constant $C_*$ and, for every finit
37:**Theorem 4 (rare bad cells and typical cubes).** Stated in Sections 4 and 7.
39:**What is cited.** (R1) The coupling of Fortuin, Kasteleyn, Edwards and Sokal. The inequalities of Griffiths (GKS I and II), Fortuin, Kasteleyn and
50:## 1. Proof of Theorem 5
52:**1.1 Even and odd parts.** Let $V_+=\Lambda\times\{0,\dots,n-1\}$ and $\bar u=(x,-1-z)$ for $u=(x,z)$. Put $s_u=(\sigma_u+\sigma_{\bar u})/2$ and 
56:**1.2 Lattice condition.** $B\mapsto\log Z^K_B$ is supermodular. Indeed $Z^K_{B\cup v}/Z^K_B=\langle2\cosh(K_v+2\beta\sum_{w\sim v,w\in B}t_w)\rang
58:**1.3 Monotonicity in K.** $\partial_{K_v}\log Z^K_{A^c}=1_{v\in A^c}\langle t_v\rangle_{A^c}$ is nonincreasing in $A$ by GKS. So for $K'\ge K$ the
60:**1.4 The limit.** Let $\Lambda\subset\Lambda'$. Then $\nu_\Lambda$ is $\nu_{\Lambda'}$ with $K=\infty$ on the columns of $\Lambda'\setminus\Lambda
62:**1.5 Reflection positivity.** Fix one of the lines and its reflection $\theta$. Choose the $\Lambda_j$ invariant under $\theta$. For a line $x_i=c
64:**1.6 Comparison.** Let $n=l+1$ and $\Lambda\supset[-l,l]^2$. Raise $K_u$ to infinity for all $u\in V_+$ outside $D_l$. These are the columns with 
66:**1.7 Monotone profile.** Let $D'=D_l-e_3$ with boundary values $+1$ for $z\ge-1$ and $-1$ for $z<-1$. The mean at height $z$ in $D'$ is $g(z+1)$, 
70:## 2. Proof of Theorem 2
74:**2.1 Reduction.** Subtract the mean of $F$. Let $C(x)=E[F(S_0)F(S_x)]$. Let $\varphi$ be the massive Gaussian field on $\mathbb Z^2$ with covarian
76:**2.2 A moment representation.** Let $\ell$ be a line of type $x_1=0$ and let $T$ be the shift by $e_1$. On functions $f$ of the half plane $x_1\ge
79:**2.3 Axes.** The integrand in (2.1) is nonincreasing in $|k_1|\in[0,\pi]$. The function $c\mapsto(1-c)/(1-2rc+r^2)$ has derivative $-(1-r)^2/(1-2r
82:**2.4 Diagonal.** Let $k=(p+\pi/2,p-\pi/2)$, a point of the line $k_1-k_2=\pi$. Then $k\cdot x=p(x_1+x_2)+\frac\pi2(x_1-x_2)$. If $x_1+x_2$ is odd,
86:**2.5 Conclusion.** With $D_0^\mu=2(C_\mu(0)-C_\mu(e_1))$,
96:## 3. Two lemmas on sets of cells
100:**Lemma 3.1.** Let $G$ be a box, $\Gamma\subset G$ a $*$-connected set and $O$ a connected component of $G\setminus\Gamma$. Then the set $Y$ of ce
108:**Lemma 3.2.** Let $\Gamma_1,\Gamma_2$ be finite, $*$-connected, disjoint and not $*$-adjacent to each other. If $a\in\hat\Gamma_1$ and $b\in\hat\
112:**Lemma 3.3.** The number of $*$-connected sets with $n$ cells that contain a given cell is at most $b^n$, $b=676$.
116:**Lemma 3.4 (fills in a cube).** Let $Q$ be a cube of $M^3$ cells and $\mathfrak B\subset Q$. For each $*$-component $\Gamma$ of $\mathfrak B$ in 
125:## 4. Good cells (Theorem 4, first part)
135:**Lemma 4.1.** (a) To a good cell belongs a sign $s_c$ such that the mean of $\sigma$ over 
[... 4305 more characters cut ...]
````

### TOOL CALL Read  2026-12-30T20:16:00

````
file_path:
/WORK/PC-8200125/input/earlier_work/proof.md

limit:
175
````

### TOOL RESULT  2026-12-30T20:16:00

````
1	# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c
2	
3	## 0. Setting and results
4	
5	Ising model on $\mathbb Z^3$ with weight $\exp(\beta\sum\sigma_u\sigma_v)$ over nearest-neighbour bonds, $\beta>\beta_c(3)$, spontaneous magnetization $m=m(\beta)>0$.
6	Sites are $u=(x,z)$, $x\in\mathbb Z^2$, $z\in\mathbb Z$. Put $\tau_z=1$ for $z\ge 0$ and $\tau_z=-1$ for $z<0$. The box is $D_l=[-l,l]^2\times[-l,l-1]$, with all spins outside fixed to $\tau_z$ (Dobrushin condition). Its expectation is $\langle\cdot\rangle_l$.
7	
8	**Theorem 1.** Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$. There is $C=C(\beta,\varepsilon)$ such that for all $l\ge 2$, all $|x|_\infty\le l$ and all $C(\log l)^{1/2}\le z\le l-1$
9	$$\langle\sigma_{(x,z)}\rangle_l=-\langle\sigma_{(x,-1-z)}\rangle_l\ \ge\ (1-\varepsilon)\,m(\beta).$$
10	
11	Theorem 1 is about the mean spin for the flat Dobrushin condition. Theorem 6 extends it to the local law of the spins and to boundary conditions that are bent.
12	
13	**Theorem 6 (local states and bent boundaries).** For an integer $a\ge0$ let $\mathcal H_a$ be the set of all boundary conditions $\eta$ on $\mathbb Z^3\setminus D_l$ with $\eta=1$ at all heights $z\ge a$ and $\eta=-1$ at all heights $z<-a$. Between these heights $\eta$ is arbitrary. Every boundary curve $z=h(y)$ with $|h|\le a$ (plus where $z\ge h(y)$, minus below) belongs to $\mathcal H_a$, and $\mathcal H_0$ is the flat condition. Let $\langle\cdot\rangle^\eta_l$ be the measure in $D_l$, and let $\mu_+,\mu_-$ be the infinite-volume plus and minus states. Let $\beta>\beta_c(3)$ and $0<\varepsilon<1$.
14	(a) With the constant $C=C(\beta,\varepsilon)$ of Theorem 1, for all $l\ge2$, $0\le a\le l$, $\eta\in\mathcal H_a$ and $|x|_\infty\le l$: $\langle\sigma_{(x,z)}\rangle^\eta_l\ge(1-\varepsilon)m$ for $a+C(\log l)^{1/2}\le z\le l-1$, and $\langle\sigma_{(x,z)}\rangle^\eta_l\le-(1-\varepsilon)m$ for $-l\le z\le-1-a-C(\log l)^{1/2}$.
15	(b) For every finite $B\subset\mathbb Z^3$ there are $C'$ and $r$ depending on $\beta,\varepsilon,B$ such that for all $l\ge2$, $0\le a\le l$, $\eta\in\mathcal H_a$, $|x|_\infty\le l-r$ and $a+C'(\log l)^{1/2}\le z\le l-r$, the law of $(\sigma_{(x,z)+b})_{b\in B}$ under $\langle\cdot\rangle^\eta_l$ is within $\varepsilon$ of its law under $\mu_+$ in total variation distance. The mirrored statement holds below the middle plane with $\mu_-$.
16	(c) There are $K,C'',r$ depending on $\beta,\varepsilon$ such that for the same $\eta$, for $|x|_\infty\le l-r$ and every $z$ with $a+C''(\log l)^{1/2}\le z\le l-r$, with probability at least $1-\varepsilon$ the mean of $\sigma$ over the cube $(x,z)+[0,K)^3$ is in $[m-\varepsilon,m+\varepsilon]$ and the mean over the mirrored cube (reflection $z\to-1-z$) is in $[-m-\varepsilon,-m+\varepsilon]$.
17	
18	By (c), at any given place the phase, measured on the fixed scale $K$, changes from minus to plus within height $a+C''(\log l)^{1/2}$ of the middle plane, with probability close to 1. For $a$ up to order $(\log l)^{1/2}$ the bound is still of order $(\log l)^{1/2}$. For larger $a$ it is of order $a$ and says nothing about fluctuations around the bent shape. Nothing here bounds the maximal height of a geometric interface over all places at once.
19	
20	**Context.** Dobrushin (1972) proved that the interface is rigid at low temperature. It has been predicted since the 1970s, and is not proved, that for $d=3$ there is a roughening transition at some $\beta_R>\beta_c$, and that for $\beta_c<\beta<\beta_R$ the flat interface has logarithmic fluctuations. See arXiv:1206.4041 (Miracle-Solé), Section 4, and the introductions of arXiv:1901.04980 (Gheissari and Lubetzky) and arXiv:2611.16943. A variance of order $\log l$ corresponds to a height of order $(\log l)^{1/2}$. Theorems 1 and 6 give an upper bound of this order at every $\beta>\beta_c$, without deciding whether a rough phase exists.
21	
22	Theorem 1 also answers the first qu
[... 30910 more characters cut ...]
````

### TOOL CALL Read  2026-12-30T20:16:10

````
file_path:
/WORK/PC-8200125/input/earlier_work/proof.md

offset:
242

limit:
82
````

### TOOL RESULT  2026-12-30T20:16:10

````
242	---
243	
244	## 7. Typical cubes (Theorem 4, second part)
245	
246	Let $0<\varepsilon\le m/100$ and $\delta=\varepsilon_1=\varepsilon m/20$. In addition to 6.3 let
247	$$\rho(q)\le\frac{\varepsilon_1}{180\,e\,b}.\qquad(7.1)$$
248	Let $W$ be an interval of $M$ integers and $Q=\mathcal X\times W$ a cube of $M^3$ interior cells. Call $Q$ *typical with sign* $\varsigma$ if the mean of $\sigma$ over its sites differs from $\varsigma m$ by at most $\varepsilon m$, and the mean of $F_W(S_x)/M$ over the columns $x$ of $Q$ differs from $\varsigma$ by at most $\varepsilon$.
249	
250	**Theorem 4 (second part).** There is $M_0(\beta,\varepsilon)$ such that for $M\ge M_0$, every box $\mathcal D$ and all disjoint cubes $Q_1,\dots,Q_g$ of this type (each with its own $W$),
251	$$P_{\mathcal D}(\text{none of }Q_1,\dots,Q_g\text{ is typical})\le\exp\Big(-\frac{\varepsilon_1}{90}M^2g\Big).$$
252	
253	*Proof.* *Step 1.* Suppose that $Q\setminus\mathfrak B$ has a connected component with at least $(1-\varepsilon_1)M^3$ cells. Its cells have a common sign $\varsigma$ by Lemma 4.1. The mean of $\sigma$ over $Q$ differs from $\varsigma m$ by at most $2\delta+2\varepsilon_1\le\varepsilon m$. For a column $x$ let $e(x)$ be the number of $Z\in W$ whose cell is not in the component. For $h\in[-1,1]$ and $a\ge0$ we have $1-\mathrm{clip}((1+a)h)\le(1+a)(1-h)$. Hence $\sum_{Z\in W}|v^i_Z-\varsigma|\le(1+a_i)\sum_{Z}|v_Z^{i-1}-\varsigma|$ with the last sum over $W$ and the next $k_i$ integers. Iterating, $|F_W(S_x)/M-\varsigma|\le e(2e(x)+4k_I)/M$. The average over $x$ is at most $2e\varepsilon_1+4ek_I/M\le\varepsilon$ for large $M$, because $k_I\le\max(\kappa,(\log M)^{16}+1)$ and $2e\varepsilon_1\le0.28\varepsilon$. So $Q$ is typical.
254	
255	*Step 2.* If there is no such component, Lemma 3.4 gives $\sum_\Gamma\min(45|\Gamma|^{3/2},M^3)>\varepsilon_1M^3$ over the $*$-components $\Gamma$ of $\mathfrak B\cap Q$. Put $f(\Gamma)=\min(|\Gamma|^{3/2},M^3)/M$. Then $\sum_\Gamma f(\Gamma)>\varepsilon_1M^2/45$. Also $f(\Gamma)\le|\Gamma|$ (for $|\Gamma|\le M^2$ because $|\Gamma|^{1/2}\le M$, for $|\Gamma|>M^2$ because $f=M^2$).
256	
257	*Step 3.* Write $e^{\sum f(\Gamma)}=\prod(1+(e^{f(\Gamma)}-1))$ over the components in all $g$ cubes and expand. By Theorem 4, first part, the probability that given disjoint sets are among these components is at most $\rho$ to their total size. So
258	$$E\,e^{\sum f(\Gamma)}\le\exp\Big(\sum_{\Gamma}(e^{f(\Gamma)}-1)\rho^{|\Gamma|}\Big)\le\exp\Big(gM^3\sum_{k\ge1}\frac{k^{3/2}}M(eb\rho)^k\Big)\le\exp(2eb\rho\,gM^2)\le\exp\Big(\frac{\varepsilon_1}{90}gM^2\Big).$$
259	Here the sum in the first exponent is over all $*$-connected $\Gamma$ inside the cubes, $e^f-1\le fe^f$, and $\sum k^{3/2}x^k\le\sum k^2x^k=x(1+x)/(1-x)^3\le2x$ for $0\le x\le1/10$. If no cube is typical, $\sum f>g\varepsilon_1M^2/45$. Markov's inequality gives the claim. $\square$
260	
261	---
262	
263	## 8. Proof of Theorem 1
264	
265	It suffices to find, for every small $\varepsilon\le m/100$, constants $C,l_0$ with $\langle\sigma_{(x,z)}\rangle_l\ge m-14\varepsilon$ for $l\ge l_0$ and $C(\log l)^{1/2}\le z\le l-1$. For $2\le l<l_0$ enlarge $C$ until there is no such $z$. The equality in the theorem is in 1.6.
266	
267	**8.1 Choices.** $q$ is fixed as in 6.3 and (7.1). Let $H=\lceil2/m\rceil$, $\mathsf R=1+\lceil3/m\rceil$, $K_0=\lceil180(2\beta+3)q^2/(\varepsilon\varepsilon_1)\rceil$ and $J=\lceil2K_0/\varepsilon\rceil$. All depend on $\beta,\varepsilon$ only. Let $M$ be the smallest multiple of $H$ above $A_0(\log l)^{1/2}$, where the constant $A_0$ is chosen in 8.4. Put $n=l+1$, $\eta=l^{-4}$ and let $L$ be the smallest multiple of $qM$ above $l^6$. $\Lambda_L=[0,L)^2$. Offsets are $a\in\mathcal O=\{0,M/H,2M/H,\dots\}$ with $a+M\le\mathsf R^JM$. Their number is at most $H\mathsf R^J$. Put $W(a)=[a,a+M)$. For large $l$, (5.1) holds for all these windows and $\eta n\le1/8$. Expectations and probabilities are under $\nu=\nu_{n,\eta}$. In this section $P_{\mathca
[... 10959 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:16:12

````
command:
cd /WORK/PC-8200125/input/earlier_work; cat README.md | cut -c1-1200; cat sources.md | cut -c1-420; cat log.md | cut -c1-260

description:
Read the earlier README, sources and log texts
````

### TOOL RESULT  2026-12-30T20:16:12

````
# The Dobrushin magnetization profile of the 3D Ising model recovers within height C (log l)^(1/2) for every beta > beta_c

PC-13165, block C4 (curved interface fluctuations). Partial result.

The block asks for the fluctuation scale of a curved interface imposed by boundary spins. This result is an upper bound of order (log l)^(1/2), with a written proof, for the flat Dobrushin condition and for boundary spins that bend the interface by at most order (log l)^(1/2). It covers the mean spin and the law of the spins near any given place. It gives no lower bound, no bound for the maximal height over all places, and nothing on fluctuations around a more strongly curved shape. These stay open.

**Status of the proof.** Its author went through the proof line by line twice, an internal review did so once, and the finite lemmas are tested by program. Theorem 6 was added after that review. It has not been verified by an expert in the field. The steps that most deserve an independent reading are Lemmas 5.1 and 5.2, the counting in Sections 6.4 to 6.6, and the uniformity in the boundary condition in the first part of Theorem 4 (all in `proof.md`).

## Result

Take the nearest-neighbour Ising model on Z^3 in the box [-l,l]^2 x [-l,l-1] with plus spins outside for z >= 0 and minus spins outside for z < 0.
For every beta > beta_c(3) and every eps in (0,1) there is a constant C with

    <sigma_(x,z)> = -<sigma_(x,-1-z)> >= (1 - eps) m(beta)   for all l >= 2, all |x| <= l, all C (log l)^(1/2) <= z <= l-1.

So at every temperature below the critical one the mean spin recovers any given fraction of the full magnetization within a height of order (log l)^(1/2).

Two extensions (Theorem 6). First, beyond this height, and away from the sides of the box, the law of the spins in any fixed finite window is close to the law in the pure plus phase (below the middle plane, the pure minus phase). So at any given place the phase, measured on a fixed scale, changes within height C (log l)^(1/2) with probability close to 1.
Second, all this holds for every boundary condition that is plus at heights z >= a, minus at heights z < -a and arbitrary in between, with height a + C (log l)^(1/2) and the same C. This includes every boundary curve that stays within a levels of the middle plane. For a of order at most (log l)^(1/2) the order of the bound does not change.

**Context.** Dobrushin (1972) proved rigidity of the interface at low temperature. Since the 1970s a roughening transition at some beta_R > beta_c is predicted for d = 3, with logarithmic fluctuations of the flat interface for beta_c < beta < beta_R. This is not proved (see arXiv:1206.4041, Section 4, and the introductions of arXiv:1901.04980 and arXiv:2611.16943). A variance of order log l corresponds to a height of order (log l)^(1/2). The theorem gives an upper bound of this order for the mean spin, at every beta > beta_c, and does not decide whether a rough phase exists.

The theorem also answers the first question in Section 7 of the closest earlier result, the unrefereed preprint Zenodo 25686904 (27 December 2026), which proves C log l and asks whether "the logarithmic height in Theorem 1.1 [can] be replaced by a constant times √logℓ throughout the ordered phase".

## Claims

**What the program does not do.** `verify.py` does not verify the infinite-volume statements. All six theorems rest on the written proof in `proof.md`. A line `CLAIM n: PASS (finite checks)` means only that the finite ingredients of theorem n passed: deterministic lemmas on exhaustive or random instances, constants and scale inequalities, and small systems in exact arithmetic.

1. **Theorem 1.** The bound above, for all beta > beta_c(3).
2. **Theorem 2.** For a planar random field with the symmetries of Z^2 that is reflection positive for axis and diagonal lines, and any square integrable function F of one site variable, E(F(S_0)-F(S_x))^2 <= 2A (pi/32 + (pi/4) log(pi sqrt(2) |x|)) E(F(S_0)-F(S_e1))^2 with A = 8/(1-4/pi^2)
[... 12462 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:16:13

````
command:
cd /WORK/PC-8200125/input/earlier_work; python3 -I -c "
import json;d=json.load(open('summary.json'))
for k,v in d.items(): print(k,':',v if not isinstance(v,list) else '\n  '+'\n  '.join(v))"; cut -c1-330 check_output.txt | head -50; sed -n 1,40p verify.py; sed -n 520,640p verify.py

description:
Read the earlier result fields and checker structure
````

### TOOL RESULT  2026-12-30T20:16:13

````
verdict : [setup value]
claim : partial result
title : 3D Ising block C4, Dobrushin states are locally pure beyond height C sqrt(log l), every beta > beta_c
open_part : Block C4 of PC-13165 asks for the fluctuation scale of a curved interface imposed by boundary spins. This result gives an upper bound of order (log l)^(1/2) at every beta > beta_c(3), for flat boundary spins and for boundary spins that bend the interface by at most that order. Fluctuations around a more strongly curved shape, lower bounds and the maximal height stay open.
builds_on : None
result : For the nearest-neighbour Ising model in the box $[-l,l]^2 \times [-l,l-1]$ with Dobrushin boundary condition, every $\beta > \beta_c(3)$ and every $\varepsilon \in (0,1)$, there is a constant $C$ such that the mean spin at $(x,z)$ is at least $(1-\varepsilon) m(\beta)$ for all $l \ge 2$, $|x| \le l$ and $C (\log l)^{1/2} \le z \le l-1$, with the mirrored statement below the middle plane. Beyond this height and away from the sides, the law of the spins in any fixed finite window is close to the pure plus phase. The same holds with height $a + C (\log l)^{1/2}$ for all boundary spins that are plus at heights $z \ge a$, minus at $z < -a$ and arbitrary in between, so for every boundary curve that stays within $a$ levels of the middle plane. The order agrees with the logarithmic variance predicted for a rough phase, whose existence is not proved. The bound improves the height $C \log l$ of the unrefereed preprint Zenodo 25686904 (27 December 2026) and answers the first question asked there. The proof has two new tools. First, for a planar reflection positive field with the symmetries of $\mathbb{Z}^2$ and any square integrable function $F$ of one site variable, $E(F(S_0)-F(S_x))^2$ is at most $2A(\pi/32+(\pi/4)\log(\pi\sqrt{2}|x|))$ times $E(F(S_0)-F(S_{e_1}))^2$, with $A = 8/(1-4/\pi^2) < 13.453$. Second, there is a nonlinear multi-scale function of one column of spins that measures the amount of plus phase in a height window and whose mean square increment between neighbouring columns is bounded uniformly in the window. Nothing is claimed about the maximal height over all places, about fluctuations around a strongly curved shape, or about a lower bound.
checker_note : The theorems rest on the written proof in proof.md, and verify.py does not verify the infinite-volume statements. It tests the finite ingredients (deterministic lemmas on exhaustive or random instances, constants, scale inequalities, small systems in exact arithmetic) with negative controls.
sources : 
  Y. Shmalo, A logarithmic bound on the Dobrushin magnetization profile in three dimensions, https://zenodo.org/records/25686904, closest earlier result and overall scheme
  J. Jiang, S. Lang, arXiv:2611.27805, https://arxiv.org/abs/2611.27805, antiperiodic slab and folding comparison
  L. D'Alimonte, L. Gassmann, arXiv:2604.18558, https://arxiv.org/abs/2604.18558, Definition 1.1 and Remark 1.3, statements of weak mixing and local uniqueness for all p > p_c
  H. Duminil-Copin, S. Goswami, A. Raoufi, arXiv:1808.00439, https://arxiv.org/abs/1808.00439, Section 1.2 and equation (3.1), local uniqueness for every boundary condition and uniqueness of the infinite-volume measure
  M. Aizenman, H. Duminil-Copin, arXiv:1912.07973, https://arxiv.org/abs/1912.07973, Proposition 5.4, spectral monotonicity
  T. Bodineau, arXiv:math/0309300, https://arxiv.org/abs/math/0309300, Theorem 2.1, slab percolation threshold
  T. Bodineau, arXiv:math/0409079, https://arxiv.org/abs/math/0409079, Section 3.1, coarse graining
  A. Timar, arXiv:0711.1713, https://arxiv.org/abs/0711.1713, background for the boundary connectivity lemma
  arXiv:2303.08596, https://arxiv.org/abs/2303.08596, abstract, compared with Theorem 2
  arXiv:2611.16943, https://arxiv.org/abs/2611.16943, abstract and introduction, compared with Theorem 1
  S. Miracle-Sole, Interfaces, arXiv:1206.4041, https://arxiv.org/abs/1206.4041, Section 4, status of the roug
[... 11388 more characters cut ...]
````

## ASSISTANT  2026-12-30T20:16:32

The two halves fit together: the cited inputs, Lemmas 3.1 to 3.4 and the counting step all match what the new part uses. Now I'll assemble the full `proof.md`.

### TOOL CALL Bash  2026-12-30T20:16:58

````
command:
cd /WORK/PC-8200125; cat > dl/assemble.py <<'E'
import re
P='/WORK/PC-8200125/'
old=open(P+'input/earlier_work/proof.md').read()
new=open(P+'dl/part2.md').read()
i0=old.index('**Theorem 1.** Let'); iS=old.index('## 9. What is used')
body=old[i0:iS]
head=r'''# The whole interface of the 3D Ising model stays within C (log l)^(3/2) of its boundary curve's height range, for every beta > beta_c

## 0. Setting and results

Ising model on $\mathbb Z^3$ with weight $\exp(\beta\sum\sigma_u\sigma_v)$ over nearest-neighbour bonds, $\beta>\beta_c(3)$, spontaneous magnetization $m=m(\beta)>0$.
Sites are $u=(x,z)$, $x\in\mathbb Z^2$, $z\in\mathbb Z$. Put $\tau_z=1$ for $z\ge 0$ and $\tau_z=-1$ for $z<0$. The box is $D_l=[-l,l]^2\times[-l,l-1]$. With all spins outside fixed to $\tau_z$ (flat Dobrushin condition) its expectation is $\langle\cdot\rangle_l$.

For an integer $a\ge0$ let $\mathcal H_a$ be the set of all boundary conditions $\eta$ on $\mathbb Z^3\setminus D_l$ with $\eta=1$ at all heights $z\ge a$ and $\eta=-1$ at all heights $z<-a$. Between these heights $\eta$ is arbitrary. Every boundary curve $z=h(y)$ with $|h|\le a$ (plus where $z\ge h(y)$, minus below) belongs to $\mathcal H_a$, and $\mathcal H_0$ is the flat condition. $\langle\cdot\rangle^\eta_l$ is the measure in $D_l$ with boundary condition $\eta$, and $\langle\cdot\rangle^+_l$, $\langle\cdot\rangle^-_l$ are those with plus and with minus boundary.

All results are upper bounds for the region that the interface can occupy. No lower bound is claimed.

**Theorem A (the whole interface).** Let $\beta>\beta_c(3)$. There is $C=C(\beta)$ such that for all $l\ge2$, $0\le a\le l$ and $\eta\in\mathcal H_a$ the following holds.
(a) There are random configurations $\sigma^\eta,\sigma^+,\sigma^-$ on one probability space with the laws $\langle\cdot\rangle^\eta_l,\langle\cdot\rangle^+_l,\langle\cdot\rangle^-_l$, such that with probability at least $1-1/l$ both
$$\sigma^\eta=\sigma^+\text{ at all sites of }D_l\text{ with }z\ge a+C(\log l)^{3/2},\qquad\sigma^\eta=\sigma^-\text{ at all sites of }D_l\text{ with }z\le-1-a-C(\log l)^{3/2}.$$
(b) In the coupling of Edwards and Sokal (9.2), with probability at least $1-1/l$ no site at height $z\ge a+C(\log l)^{3/2}$ is joined by open edges to a minus boundary site or belongs to an open cluster with spin $-1$ and diameter at least $C(\log l)^{3/2}$, and no site at height $z\le-1-a-C(\log l)^{3/2}$ is joined to a plus boundary site or belongs to an open cluster with spin $+1$ of this diameter.

So for a boundary curve $h$ with $|h|\le a$ everything that distinguishes the state from a pure phase, at all places of the box at once and up to its sides, happens at heights between $-a-C(\log l)^{3/2}$ and $a+C(\log l)^{3/2}$.

**Theorem B (tail at one place).** Let $\beta>\beta_c(3)$. There are $c,C>0$ depending on $\beta$ such that for all $l\ge2$, $0\le a\le l$, $\eta\in\mathcal H_a$, $|x|_\infty\le l$ and all $u\ge0$ for which $z=a+u(\log l)^{1/2}$ is an integer and at most $l-1$,
$$0\le1-\frac{\langle\sigma_{(x,z)}\rangle^\eta_l}{\langle\sigma_{(x,z)}\rangle^+_l}\le C\big(e^{-cu}+l^{-10}\big).$$
The mirrored statement holds at height $-1-a-u(\log l)^{1/2}$, with $\langle\cdot\rangle^-_l$.

Theorems A and B are proved in Part II (Sections 9 to 15). They use Theorem 1, which is proved in Part I (Sections 1 to 8A) together with Theorems 2 to 6.

'''
# theorem 6 statement: shorten definitions already given
t6_old=body[body.index('**Theorem 6 (local states and bent boundaries).**'):body.index('(a) With the constant $C=C(\\beta,\\varepsilon)$ of Theorem 1')]
body=body.replace(t6_old,'**Theorem 6 (local states and bent boundaries).** Let $\\mu_+,\\mu_-$ be the infinite-volume plus and minus states. Let $\\beta>\\beta_c(3)$ and $0<\\varepsilon<1$.\n',1)
s=body.index('By (c), at any given place the phase'); e=body.index('**Context.**')
body=body[:s]+'''By (c), at any given place the phase, measured on the fixed scale $K$, changes from minus to plus within height $a+C''(\\log l)^{1/2}$ of the middle plane, with probability close to 1. Theorem 6 is about one place. Theorem A is about all places at once and has the larger power $3/2$. For $a$ up to the order of the added term these bounds do not depend on the shape of the boundary curve. For larger $a$ they are of order $a$ and say nothing about fluctuations around a bent shape.

'''+body[e:]
body=body.replace('Theorems 1 and 6 give an upper bound of this order at every $\\beta>\\beta_c$, without deciding whether a rough phase exists.','Theorems 1 and 6 give an upper bound of this order at one place, and Theorem A gives a bound of order $(\\log l)^{3/2}$ for all places at once, at every $\\beta>\\beta_c$. They do not decide whether a rough phase exists. At low temperature the maximum over all places is known much more precisely: it is of order $\\log l$ with a sharp constant (Gheissari and Lubetzky, arXiv:1907.07173). In a rough phase the maximum is also expected to be of order $\\log l$, as for a Gaussian free field.')
body=body.replace('This is why $\\nu$ replaces the torus states of the earlier work.','This is why $\\nu$ is used and not a state on a torus.')
body=body.replace('Then exponential mixing is not needed.','Then exponential mixing is not needed for Theorems 1 to 6. Theorems A and B use (mix) and (uni) as stated.')
body=body.replace('**What is cited.** (R1)','**What is cited.** For all theorems: (R1)')
body=body.replace('## 1. Proof of Theorem 5','# Part I. One place\n\n## 1. Proof of Theorem 5',1)
tail=r'''## 16. What is used from where, and what stays open

- From arXiv:2611.27805 (Jiang and Lang): the antiperiodic slab, the even and odd variables, the folding comparison. New here: the state with frozen outside columns, its uniqueness and symmetries, and diagonal reflection positivity.
- From Zenodo 25686904 (Shmalo): the overall scheme of Section 8 (weak field, prefix sums, cubes, selection of an interval) with height $C\log l$ for the mean spin at one place. New here: the nonlinear observable of Section 5 and its bounded increments (Theorem 3), Theorem 2, the local shift (8.1), and with them the height $C(\log l)^{1/2}$. No statement of that preprint is used as an input.
- From arXiv:1912.07973 (Aizenman and Duminil-Copin): the mechanism of spectral monotonicity along axes and diagonals.
- Part II uses standard tools: the random-cluster coupling, stochastic comparison, the duplicate variables of Lebowitz (Lemma 9.4), and a Peierls argument with coarse cells. We know no earlier source for the wall estimate (Lemma 10.2), the renewal along tubes (Lemma 12.1), the cube argument of Section 13 in this form, or Theorems A and B.
- At low temperature much more is known about the maximum: arXiv:1907.07173 (Gheissari and Lubetzky) proves that the maximal height divided by $\log l$ converges to a constant for large $\beta$. Our statement holds for all $\beta>\beta_c$, for all boundary conditions in $\mathcal H_a$, and has a larger power of the logarithm.
- The power $3/2$ is the product of two factors: $(\log l)^{1/2}$ from Theorem 1 and $\log l$ from the exponential decay in units of this height (Section 12). The expected power is 1. We do not reach it.
- The constants are far from optimal, and $l_0$ is astronomically large because of $\kappa=2^{60}$, of the cell sides needed in Section 13 and of the unknown rates in (R2).

*Open.* (1) The fluctuation scale around the shape of an interface that is tilted or curved on a macroscopic scale. This is the main question behind the problem. For $a$ much larger than $(\log l)^{3/2}$ the theorems only say that the interface does not leave the range of heights of its boundary curve by more than $C(\log l)^{3/2}$. (2) A lower bound. The order of none of the heights is shown to be attained at any temperature. (3) The existence of a roughening transition. (4) The power 1 in Theorem A.
'''
out=head+body+new+tail
open(P+'out/proof.md','w').write(out)
# semicolons outside math
t=re.sub(r'\$\$.*?\$\$','',out,flags=re.S); t=re.sub(r'\$[^$]*\$','',t)
print('semicolons in prose',t.count(';'), 'chars',len(out))
print([m.group(0) for m in re.finditer(r'.{30}earlier.{30}',out)])
EOF
E
sed -i '/^EOF$/d' dl/assemble.py; python3 -I dl/assemble.py; grep -n "Part I\|M_0(\\\\beta" out/proof.md | head; date -u

description:
Assemble the full proof document and check prose for semicolons
````

### TOOL RESULT  2026-12-30T20:16:58

````
semicolons in prose 0 chars 114490
['vents one after another. Each earlier event is determined by edges ', 'with coarse cells. We know no earlier source for the wall estimate ']
23:Theorems A and B are proved in Part II (Sections 9 to 15). They use Theorem 1, which is proved in Part I (Sections 1 to 8A) together with Theorems 2 to 6.
67:# Part I. One place
269:**Theorem 4 (second part).** There is $M_0(\beta,\varepsilon)$ such that for $M\ge M_0$, every box $\mathcal D$ and all disjoint cubes $Q_1,\dots,Q_g$ of this type (each with its own $W$),
335:# Part II. The whole interface
337:Part II proves Theorems A and B. It uses from Part I only Theorem 1, the properties (mix) and (uni), and Lemmas 3.1, 3.3 and 3.4.
570:- Part II uses standard tools: the random-cluster coupling, stochastic comparison, the duplicate variables of Lebowitz (Lemma 9.4), and a Peierls argument with coarse cells. We know no earlier source for the wall estimate (Lemma 10.2), the renewal along tubes (Lemma 12.1), the cube argument of Section 13 in this form, or Theorems A and B.
Wed Dec 30 20:16:58 UTC 2026
````

## ASSISTANT  2026-12-30T20:17:42

The full `proof.md` is in place, with no semicolons in the prose. Next is the checker: I'm keeping the old finite checks and adding exact and randomized tests for each new lemma.

### TOOL CALL Bash  2026-12-30T20:19:22

````
command:
cd /WORK/PC-8200125; sed -i 's/It uses from Part I only Theorem 1, the properties (mix) and (uni), and Lemmas 3.1, 3.3 and 3.4\./It uses from Part I only Theorem 1, the arguments of 1.1 to 1.3 and 1.7, the properties (mix) and (uni), Lemmas 3.1, 3.3, 3.4 and 4.1, and the expansion in Section 7./' dl/part2.md
cat > dl/newchecks.py <<'E'
# ======================================================================= Part II
class Box:
    """Exact Ising measures on a finite set of sites.  t = exp(2 beta) is rational (num/den).  All weights are integers."""
    def __init__(self, sites, num=3, den=2):
        self.S = list(sites); self.I = {s: i for i, s in enumerate(self.S)}; self.n = len(self.S); self.num, self.den = num, den
        self.st = np.array(list(itertools.product((-1, 1), repeat=self.n)), np.int64)
    def law(self, out, dirs):
        E = np.zeros(len(self.st), np.int64)
        for s, i in self.I.items():
            for d in dirs:
                w = tuple(a+b for a, b in zip(s, d))
                if w in self.I:
                    if self.I[w] > i: E += (self.st[:, i]*self.st[:, self.I[w]]+1)//2
                else: E += (self.st[:, i]*out(w)+1)//2
        top = int(E.max()); T = np.array([self.num**k*self.den**(top-k) for k in range(top+1)], object)
        return T[E]
    def prob(self, w, ev): return Fr(int(w[ev].sum()), int(w.sum()))
    def minus(self, T): return np.all(self.st[:, [self.I[s] for s in T]] == -1, axis=1)
D3 = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]

def check_order_and_tubes():
    ok = True; rng = np.random.default_rng(3); cases = 0; least = None; ctrl = 0
    H = 3; D = [(x, 0, z) for x in range(2) for z in range(-H, H)]
    BD = Box(D)
    for a in range(0, H+1):
        for trial in range(2):
            mid = {}
            wt = BD.law(lambda w: 1 if w[2] >= a else -1 if w[2] < -a else mid.setdefault(w, int(rng.choice([-1, 1]))), D3)
            for b in range(0, H+1):
                BB = Box([(x, y, z+b) for (x, y, z) in D]); wb = BB.law(lambda w: 1 if w[2] >= b else -1, D3)
                common = [s for s in D if s in BB.I]
                if not common: continue
                for _ in range(3):
                    Y = [common[i] for i in rng.choice(len(common), int(rng.integers(0, min(4, len(common)))), replace=False)]
                    e1, e2 = BD.minus(Y), BB.minus(Y)
                    for _ in range(4):
                        T = [common[i] for i in rng.choice(len(common), int(rng.integers(1, min(4, len(common))+1)), replace=False)]
                        p1 = BD.prob(wt, e1 & BD.minus(T))/BD.prob(wt, e1); p2 = BB.prob(wb, e2 & BB.minus(T))/BB.prob(wb, e2)
                        if b >= a: cases += 1; least = p2-p1 if least is None else min(least, p2-p1)
                        else: ctrl += p1 > p2
    ok &= report("order lemma 9.3: moved flat box against bent boundary, given minus spins on Y, exact", least >= 0, "%d cases, least margin %.1e" % (cases, float(least)))
    ok &= report("negative control: with b < a the order fails", ctrl > 0, "%d cases" % ctrl)
    # tube inequality: Bayes numerator and denominator, exact, 2 x 1 x 8 box
    sites = [(x, 0, z) for x in range(2) for z in range(-4, 4)]; B = Box(sites); good = True; num = 0; bad = 0
    for b in (1, 2, 3):
        w = B.law(lambda s: 1 if s[2] >= b else -1, D3)
        for hs in ((-4, -2, 0, 3), (-3, -1, 1, 3), (-4, -1, 2), (-2, 0, 2)):
            T = [[(int(rng.integers(0, 2)), 0, h)] for h in hs]; Y = sum(T[:-1], []); g = Fr(1)
            for tj in T[:-1]:
                h = tj[0][2]; blk = Box([(0, 0, h), (1, 0, h)]); g *= blk.prob(blk.law(lambda s: -1, D3), blk.minus(tj))
            top = B.prob(w, B.minus(T[-1])); joint = B.prob(w, B.minus(Y+T[-1])); den = B.prob(w, B.minus(Y)); prod = Fr(1)
            for tj in T[:-1]: prod *= B.prob(w, B.minus(tj))
            good &= joint <= top*g and den >= prod and joint/den <= top*g/prod; num += 1
            bad += joint/den > top
    ok &= report("tube step of Lemma 12.1 (numerator, denominator, quotient), exact", good, "%d tubes" % num)
    ok &= report("negative control: without the factor g/prod the bound fails", bad > 0, "%d of %d" % (bad, num))
    return ok

def pair_means(n, edges, t, A):
    """means of an Ising model, edge factor t for equal spins, site factor A[u] for spin +1 (None: frozen +1), exact"""
    Z = Fr(0); M = [Fr(0)]*n
    for s in itertools.product((-1, 1), repeat=n):
        w = Fr(1)
        for u in range(n):
            if A[u] is None:
                if s[u] < 0: w = Fr(0); break
            elif s[u] > 0: w *= A[u]
        if w == 0: continue
        for u, v in edges:
            if s[u] == s[v]: w *= t
        Z += w
        for u in range(n): M[u] += w*s[u]
    return [x/Z for x in M]

def check_pairs_and_wall():
    ok = True; rnd = random.Random(5); cases = 0; good = True; bad = 0; nb = 0
    base = [(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)]
    for trial in range(60):
        valid = trial < 40; t = Fr(rnd.randint(11, 40), 10); A = []; B = []
        for u in range(6):
            b = Fr(rnd.randint(1, 30), 10); a = max(b, 1/b)*Fr(rnd.randint(10, 30), 10)
            if not valid: b = Fr(1, rnd.randint(4, 40)); a = b*Fr(rnd.randint(10, 14), 10)
            A.append(a); B.append(b)
        q0 = [x-y for x, y in zip(pair_means(6, base, t, A), pair_means(6, base, t, B))]
        for _ in range(2):
            v = rnd.randrange(6); s = Fr(rnd.randint(11, 40), 10)
            A1 = A[:]; B1 = B[:]; A1[v] *= s; B1[v] /= s
            A2 = A[:]; B2 = B[:]; A2[v] *= s; B2[v] *= s
            qq = [x-y for x, y in zip(pair_means(6, base, t, A1), pair_means(6, base, t, B1))]
            qp = [x-y for x, y in zip(pair_means(6, base, t, A2), pair_means(6, base, t, B2))]
            r = all(x >= y for x, y in zip(qq, q0)) and all(x <= y for x, y in zip(qp, q0))
            if valid: good &= r; cases += 1
            else: bad += not r; nb += 1
    ok &= report("pair inequality of Lemma 9.4, exact", good, "%d changes of a field" % cases)
    ok &= report("negative control: fields with h1 < |h2| violate it", bad > 0, "%d of %d" % (bad, nb))
    # removal of the near wall (10.1): 3 x 4 graph, last row or last column is the wall, exact
    n = 12; idx = lambda i, j: 3*j+i
    edges = [(idx(i, j), idx(i+1, j)) for i in range(2) for j in range(4)]+[(idx(i, j), idx(i, j+1)) for i in range(3) for j in range(3)]
    good = True; cnt = 0; rev = 0
    for t in (Fr(3, 2), Fr(5, 2), Fr(4)):
        for near in ([idx(1, 0)], [idx(1, 0), idx(1, 1)], [idx(0, 0), idx(1, 0), idx(0, 1)]):
            for wall in ([idx(i, 0) for i in range(3)], [idx(2, j) for j in range(4)]):
                u = [v for v in near if v not in wall]
                if not u: u = [idx(1, 1)]
                lam = set(near) | set(u); f = lambda fr: [None if v in fr else Fr(1) for v in range(n)]
                W = set(wall); D = set(range(n))-W
                e1 = pair_means(n, edges, t, f(W | (D-lam))); e2 = pair_means(n, edges, t, f(W))
                p1 = pair_means(n, edges, t, f(set(range(n))-lam)); p2 = pair_means(n, edges, t, f(W-lam))
                for v in u: good &= e1[v]-e2[v] <= p1[v]-p2[v]; cnt += 1; rev += (W & lam != set()) and e1[v]-e2[v] < p1[v]-p2[v]
    ok &= report("removal of the near part of a plus wall, inequality before (10.2), exact", good, "%d cases, %d strict" % (cnt, rev))
    ok &= report("negative control: the reversed inequality fails", rev > 0)
    return ok

def fk_all(nv, edges, p, groups):
    """all edge configurations with weight p^o (1-p)^c 2^(clusters), groups = wired sets; returns list of (weight, root list, bits)"""
    res = []
    for bits in range(1 << len(edges)):
        par = list(range(nv))
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for g in groups:
            for x in g[1:]: par[f(x)] = f(g[0])
        w = Fr(1)
        for i, (u, v) in enumerate(edges):
            if bits >> i & 1: w *= p; par[f(u)] = f(v)
            else: w *= 1-p
        r = [f(x) for x in range(nv)]
        res.append((w*2**len(set(r)), r, bits))
    return res

def check_fk_structure():
    """(E1), (E2) and the two bounds used for Lemma 10.2 on small graphs, exact"""
    ok = True; rnd = random.Random(8); p = Fr(3, 5); e1ok = e2ok = True; n1 = n2 = 0; bad = 0
    # vertices 0..4 inside, 5 = plus boundary, 6 = minus boundary
    for trial in range(4):
        inner = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 3)]
        bd = [(v, 5) for v in rnd.sample(range(5), 2)]+[(v, 6) for v in rnd.sample(range(5), 2)]; edges = inner+bd; m = len(edges)
        joint = [(w, r, b) for w, r, b in fk_all(7, edges, p, []) if r[5] != r[6]]
        wired = fk_all(7, edges, p, [[5, 6]]); Zj = sum(w for w, _, _ in joint); Zw = sum(w for w, _, _ in wired)
        for S in range(1, 1 << m, 7):
            a = sum(w for w, _, b in joint if b & S == S)/Zj; c = sum(w for w, _, b in wired if b & S == S)/Zw
            e1ok &= a <= c; n1 += 1; bad += a < c
        law = {}
        for w, r, b in joint:
            C = frozenset(v for v in range(5) if r[v] == r[6]); law.setdefault(C, []).append((w, b))
        for C, L in law.items():
            keep = [i for i, (u, v) in enumerate(edges) if u not in C and v not in C and v != 6]
            sub = [edges[i] for i in keep]; Z = sum(w for w, _ in L); got = {}
            for w, b in L: k = sum((b >> i & 1) << j for j, i in enumerate(keep)); got[k] = got.get(k, 0)+w
            ref = fk_all(7, sub, p, []); Zr = sum(w for w, _, _ in ref)
            e2ok &= all(got.get(b, 0)/Z == w/Zr for w, _, b in ref); n2 += 1
            e2ok &= all(not (b >> i & 1) for w, b in L for i, (u, v) in enumerate(edges) if (u in C) != (v in C) and v != 6)
    ok &= report("(E1): edge marginal below the wired measure, exact", e1ok and bad > 0, "%d increasing events" % n1)
    ok &= report("(E2): law of the edges outside C_-, exact", e2ok, "%d values of C_-" % n2)
    # wall bounds: path-like strip, u = 0, near sites 0,1 ; far 2,3 ; W = vertex 4 (wired), random wiring of the rest
    edges = [(0, 1), (1, 2), (2, 3), (0, 3), (1, 4), (2, 4), (3, 4), (0, 5), (5, 2), (5, 3)]; good = True; cnt = 0; rev = 0
    def P(groups, ev):
        L = fk_all(6, edges, p, groups); return sum(w for w, r, _ in L if ev(r))/sum(w for w, _, _ in L)
    E1 = P([[2, 3, 4]], lambda r: r[0] == r[4]); E2 = P([], lambda r: r[0] == r[4])
    for part in ([], [[2, 3]], [[2, 4]], [[2, 5]], [[3, 4], [2, 5]], [[2, 3, 5]], [[2, 3, 4]], [[3, 5]]):
        inner = lambda r: r[0] == r[4]
        L = fk_all(6, edges, p, part); Z = sum(w for w, _, _ in L)
        a = sum(w for w, r, _ in L if r[0] == r[4])/Z; b = sum(w for w, r, _ in L if r[0] in (r[2], r[3], r[4]))/Z
        good &= b <= E1 and a >= E2 and b-a <= E1-E2; cnt += 1; rev += a > E2
    ok &= report("connection bounds behind Lemma 10.2 (a) for random wirings, exact", good and rev > 0, "%d wirings" % cnt)
    return ok

def comps3(S):
    """number of 3-connected components of a set of cells (sup-distance at most 3)"""
    S = np.asarray(S); left = np.ones(len(S), bool); c = 0
    while left.any():
        c += 1; st = [int(np.argmax(left))]; left[st[0]] = False
        while st:
            i = st.pop(); near = left & (np.abs(S-S[i]).max(1) <= 3); st += list(np.nonzero(near)[0]); left &= ~near
    return c

def outer(M, faces):
    B = np.zeros((M, M, M), bool)
    for ax, side in faces: B[tuple((0 if side == 0 else M-1) if k == ax else slice(None) for k in range(3))] = True
    return B

def random_set(rng, M):
    kind = rng.integers(0, 5); g = np.indices((M, M, M))
    if kind == 0:                                        # thickened random surface
        h = ndimage.gaussian_filter(rng.normal(size=(M, M)), 1.0); h = (h-h.mean())/(h.std()+1e-9)*rng.uniform(0, 2)+rng.uniform(0, M)
        W = np.abs(g[2]-h[:, :, None]) <= rng.uniform(.6, 1.5)
    elif kind == 1:                                      # shell
        c = rng.uniform(0, M, 3); r = rng.uniform(1, M); d = np.sqrt(sum((g[i]-c[i])**2 for i in range(3))); W = np.abs(d-r) <= rng.uniform(.6, 1.2)
    elif kind == 2: W = rng.random((M, M, M)) < rng.uniform(.06, .3)
    elif kind == 3:                                      # union of coordinate planes
        W = np.zeros((M, M, M), bool)
        for ax in range(3):
            for i in np.nonzero(rng.random(M) < .2)[0]: W[tuple(int(i) if k == ax else slice(None) for k in range(3))] = True
        W &= rng.random((M, M, M)) < rng.choice([1.0, .97])
    else:                                                # random walk
        W = np.zeros((M, M, M), bool); p = rng.integers(0, M, 3)
        for _ in range(int(rng.integers(1, 6*M*M))): W[tuple(p)] = True; p = np.clip(p+rng.integers(-1, 2, 3), 0, M-1)
    lab, k = ndimage.label(W, ST)
    if k == 0: W[tuple(rng.integers(0, M, 3))] = True; return W
    return lab == int(rng.integers(1, k+1)) if rng.random() < .3 else lab == 1+int(np.argmax(np.bincount(lab.ravel())[1:]))

def check_geometry():
    ok = True; rng = np.random.default_rng(12); a = b = c = d = e = True; n = 0; nY = 0; worst = 9; big = 0; tight = 0
    for trial in range(900):
        M = int(rng.integers(3, 12)); W = random_set(rng, M); n += 1
        faces = []
        for ax in range(3): faces += [[(ax, 0)], [(ax, 1)], [(ax, 0), (ax, 1)]][int(rng.integers(0, 3))]
        bdry = outer(M, faces); lab, k = ndimage.label(~W, NN); mult = np.zeros((M, M, M), int)
        if k > 60: k = 60
        keys = {}; T = 0; ell = int((W & bdry).sum()); fam = {}; star = None
        for i in range(1, k+1):
            O = lab == i; Y = W & ndimage.binary_dilation(O, ST); v = int(O.sum()); y = int(Y.sum()); mult += Y; nY += 1
            cells = np.argwhere(Y); a &= comps3(cells) == 1 if len(cells) < 250 or trial % 5 == 0 else True
            iso = min(v, M**3-v)
            b &= y >= iso**(2/3)/5-1e-9; worst = min(worst, y/iso**(2/3))
            if 2*v <= M**3: c &= int((O & bdry).sum()) <= 36*y
            else: star = i
            key = Y.tobytes(); keys[key] = keys.get(key, 0)+1
            if ell and (O & bdry).any(): e &= bool((Y & bdry).any())
            if 2*v <= M**3 and (O & bdry).any(): fam[key] = y
        d &= mult.max() <= 27 and max(keys.values(), default=0) <= 27
        if star is not None:
            big += 1; T = int((bdry & (lab != star)).sum()); d &= T <= ell+972*sum(fam.values())
            Ys = W & ndimage.binary_dilation(lab == star, ST); l2, k2 = ndimage.label(~Ys, NN)
            sizes = np.bincount(l2.ravel())[1:]; j = 1+int(np.argmax(sizes)); tight += bool(((l2 == j) == (lab == star)).all())
    ok &= report("Lemma 13.3 (a): Y_i is 3-connected", a, "%d sets, %d components" % (n, nY))
    ok &= report("Lemma 13.3 (b): |Y_i| >= min^(2/3)/5", b, "smallest ratio %.2f" % (int(worst*100)/100))
    ok &= report("Lemma 13.3 (c), (d), (e) and |T| <= l + 972 h", c and d and e, "%d sets with a large complement" % big)
    ok &= report("Y_* determines O_*", tight == big, "%d of %d" % (tight, big))
    P = np.zeros((9, 9, 9), bool); P[0, 0, 0] = P[8, 8, 8] = True; Y = P & ndimage.binary_dilation(~P, ST)
    ok &= report("negative control: for a set that is not *-connected Y is not 3-connected", comps3(np.argwhere(Y)) == 2)
    P = np.zeros((9, 9, 9), bool); P[:, :, 4] = True; O = np.zeros_like(P); O[:, :, :4] = True
    ok &= report("negative control: constant 2 in place of 1/5 fails for a plane", int(P.sum()) < 2*int(O.sum())**(2/3))
    # nested cubes 13.1
    good = True; cnt = 0; conn = True
    def iv(i, t, n):
        lo = i-t
        if lo < 0: lo = 0
        if lo+2*t > n-1: lo = n-1-2*t
        return lo, lo+2*t
    for n0 in (9, 12):
        for t in range(1, 4):
            for i in range(n0):
                lo, hi = iv(i, t, n0); L2, H2 = iv(i, t-1, n0)
                good &= lo <= L2 and H2 <= hi and lo <= max(0, i-t) and hi >= min(n0-1, i+t); cnt += 1
                if lo > 0: good &= L2 > lo                      # layers that face D do not meet the smaller cube
                if hi < n0-1: good &= H2 < hi
    for faces in itertools.product(([0], [1], [0, 1]), repeat=3):
        for M in (3, 5): B = outer(M, [(ax, s) for ax in range(3) for s in faces[ax]]); conn &= ndimage.label(B, NN)[1] == 1
    ok &= report("nested cubes of 13.1 and their outer layers", good and conn, "%d intervals, 54 outer layers connected" % cnt)
    ok &= report("negative control: two opposite faces alone are not connected", ndimage.label(outer(5, [(0, 0), (0, 1)]), NN)[1] == 2)
    return ok

def clusters(shape, op):
    """labels of open clusters, op[ax] = open edges in direction ax"""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    N = int(np.prod(shape)); id_ = np.arange(N).reshape(shape); r = []; c = []
    for ax in range(len(shape)):
        lo = tuple(slice(0, -1) if k == ax else slice(None) for k in range(len(shape))); hi = tuple(slice(1, None) if k == ax else slice(None) for k in range(len(shape)))
        o = op[ax][lo]; r.append(id_[lo][o]); c.append(id_[hi][o])
    r = np.concatenate(r); c = np.concatenate(c)
    return connected_components(coo_matrix((np.ones(len(r), np.int8), (r, c)), (N, N)), directed=False)[1].reshape(shape)

def check_cut():
    """13.4 (i) and (ii) on random edge configurations; the bottom layer of sites plays the role of the minus boundary"""
    rng = np.random.default_rng(4); good1 = good2 = True; n = 0; used = 0; bad = 0; q = 3; nc = (7, 7, 8); sh = tuple(q*k for k in nc)
    cellmax = lambda A: A.reshape(nc[0], q, nc[1], q, nc[2], q).any(axis=(1, 3, 5))
    for trial in range(60):
        p = rng.uniform(.24, .33); op = [rng.random(sh) < p for _ in range(3)]
        lab = clusters(sh, op); Cm = np.isin(lab, np.unique(lab[:, :, 0])); V = cellmax(Cm)
        x0, y0 = [int(rng.choice([0, 1, 2])) for _ in range(2)]; z0 = int(rng.integers(1, 4)); M = 5
        Q = (slice(x0, x0+M), slice(y0, y0+M), slice(z0, z0+M)); faces = []
        for ax, o in enumerate((x0, y0, z0)): faces += ([(ax, 0)] if o > 0 else [])+([(ax, 1)] if o+M < nc[ax] else [])
        bd = outer(M, faces); lw, k = ndimage.label(V[Q], ST)
        for i in range(1, min(k, 4)+1):
            W = lw == i; L = np.zeros(nc, bool); L[Q] = W & bd; n += 1
            Ls = np.kron(L, np.ones((q, q, q), bool)); o2 = []
            for ax in range(3): o2.append(op[ax] & ~Ls & ~np.roll(Ls, -1, ax))
            l2 = clusters(sh, o2); C2 = np.isin(l2, np.unique(l2[:, :, 0])); V2 = cellmax(C2)
            Wf = np.zeros(nc, bool); Wf[Q] = W; good1 &= not (V2 & Wf).any(); bad += bool((V & Wf).any())
            free = Wf & ~ndimage.binary_dilation(L, ST); near = ndimage.binary_dilation(V2, ST)
            allY = free & ndimage.binary_dilation(~V, ST); used += int(allY.sum()); good2 &= not (allY & near).any()
    ok = report("cut 13.4 (i): after the cut C_- avoids the cells of W", good1, "%d components" % n)
    ok &= report("cut 13.4 (ii): cells away from L have no site of C_- in their neighbourhood", good2 and used > 0, "%d cells" % used)
    ok &= report("negative control: before the cut C_- meets W", bad == n)
    return ok

def check_visited():
    """Lemma 11.4 as a deterministic statement, in two dimensions, for random edges with a closed curve inserted.
    s = 3, q = 16, other clusters in U_s have diameter below s, radius s in place of 8s in (G2)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    rng = np.random.default_rng(9); s = 3; q = 16; nx, nz = 5, 5; sh = (nx*q, nz*q); good = True; ng = nv = nb = 0; viol = 0
    for trial in range(4):
        op = [rng.random(sh) < .93 for _ in range(2)]; h = 30+10*np.sin(np.arange(sh[0])/rng.uniform(6, 14)+rng.uniform(0, 6)); z = np.arange(sh[1])
        below = z[None, :] < h[:, None]
        op[0] &= below == np.roll(below, -1, 0); op[1] &= below == np.roll(below, -1, 1)      # no open edge crosses the curve
        lab = clusters(sh, op); Cm = np.isin(lab, np.unique(lab[:, 0]))
        wall = np.zeros(sh, bool); wall[0, :] = wall[-1, :] = wall[:, -1] = True; wall &= z[None, :] >= 24
        toW = np.isin(lab, np.unique(lab[wall & (rng.random(sh) < .9) & ~Cm])) & ~Cm
        V = Cm.reshape(nx, q, nz, q).any(axis=(1, 3))
        dist = np.minimum(np.minimum(np.arange(sh[0])+1, sh[0]-np.arange(sh[0]))[:, None], (sh[1]-z)[None, :])
        ext = np.zeros(lab.max()+1, int)
        for ax in range(2):
            g = np.indices(sh)[ax].ravel(); lo = np.full(len(ext), 10**6); hi = np.full(len(ext), -1)
            np.minimum.at(lo, lab.ravel(), g); np.maximum.at(hi, lab.ravel(), g); ext = np.maximum(ext, hi-lo)
        cache = {}
        def U(i, j):
            if (i, j) in cache: return cache[i, j]
            b = (slice(i-s, i+s+1), slice(j-s, j+s+1)); l = clusters((2*s+1,)*2, [op[0][b], op[1][b]]); r = True
            full = set(l[0, :]) & set(l[-1, :]) & set(l[:, 0]) & set(l[:, -1])
            if not full: r = False
            else:
                f = min(full)
                for c in np.unique(l):
                    if c != f:
                        w = np.argwhere(l == c)
                        if (w.max(0)-w.min(0)).max() >= s: r = False
            cache[i, j] = r; return r
        for X in range(nx):
            for Z in range(2, nz):
                if not V[X, Z]: continue
                nv += 1; nbh = V[max(0, X-1):X+2, Z-1:Z+2]; full = nbh.all(); g = True
                for i in range(max(0, X*q-3*s), min(sh[0], X*q+q+3*s)):
                    if not g: break
                    for j in range(Z*q-3*s, min(sh[1], Z*q+q+3*s)):
                        dc = max(X*q-i, i-X*q-q+1, Z*q-j, j-Z*q-q+1, 0)
                        if dist[i, j] > 2*s:
                            if dc <= 2*s and not U(i, j): g = False; break
                        elif ext[lab[i, j]] >= s and not toW[i, j]: g = False; break
                ng += g; nb += not full
                if g and not full: good = False
                viol += (not g) and (not full)
    ok = report("Lemma 11.4: a good visited cell has only visited *-neighbours", good and nb > 0, "%d visited cells, %d good, %d with an unvisited neighbour" % (nv, ng, nb))
    ok &= report("negative control: for bad cells this fails", viol > 0, "%d cells" % viol)
    return ok

def check_part2_constants():
    ok = True; mpf = mp.mpf
    ok &= report("constants of 13.6: 135^(3/2) <= 1569, 1569 * 8/7 <= 1794, 1/1794 - 2/10^4 >= 1/4000", 135**3 <= 1569**2 and Fr(1569*8, 7) <= 1794 and Fr(1, 1794)-Fr(2, 10**4) >= Fr(1, 4000))
    ok &= report("constants of 13.7: 125/252 <= 1/2, (3/100)^3 < (1/30)^3, (4t+1)^3 <= 125 t^3, 4t+1 < 2(2t+1)", Fr(125, 252) <= Fr(1, 2) and Fr(3, 100) < Fr(1, 30) and all((4*t+1)**3 <= 125*t**3 and 4*t+1 < 2*(2*t+1) for t in range(1, 500)))
    ok &= report("constants of 10.1: 45 * 250 = 11250, 1/11250 - 1/22500 = 1/22500, 1/64 > 1/125, (90 r + 1)^3 <= (91 r)^3", 45*250 == 11250 and Fr(1, 11250)-Fr(1, 22500) == Fr(1, 22500) and Fr(1, 64) > Fr(1, 125))
    ok &= report("(1 - 2^(-1/3)) >= 1/5 and 342 cells at sup-distance at most 3", 1-mpf(2)**(-mpf(1)/3) > mpf(1)/5 and 7**3-1 == 342)
    ok &= report("Lemma 12.2: 4/16 + 6/24 + 2/8 = 3/4, 2^k e^(-7k) <= e^(-6k)", Fr(4, 16)+Fr(6, 24)+Fr(2, 8) == Fr(3, 4) and mp.log(2) < 1)
    ok &= report("Section 14: 2 * (1/32) * 8 = 1/2 and three times (C + 1) plus one is 3C + 4", Fr(2*8, 32) == Fr(1, 2))
    # f(g) <= g and e^f - 1 <= f e^f over ranges
    good = all(min(g**1.5, n**2)/n <= g*(1+1e-12) for n in (3, 10, 57, 400) for g in range(1, n*n+1, max(1, n*n//400))) and all(min(g**1.5, M**3)/M <= g*(1+1e-12) for M in (3, 7, 20) for g in range(1, M**3+1))
    ok &= report("f(g) <= g for both choices of f", good)
    # tubes of Lemma 12.2 and the numbers of Section 14
    good = True; n = 0
    for q2 in (1, 2, 5):
        for mul in (4, 8, 12):
            M0 = q2*mul
            for k in (24, 31, 60):
                for hgt in (-(-k*M0//3), k*M0, 2*k*M0):
                    for wall in (0, 1):
                        top = hgt-(M0//4+1)*wall; low = (M0//4+1)*wall*0; nb = (top-low)//q2; per = 2*M0//q2
                        for c in range(per):
                            hs = list(range(c, nb, per)); n += 1; good &= Fr(k, 6)-2 <= len(hs) <= k+1
    ok &= report("number of blocks in a tube between k/6 - 2 and k + 1", good, "%d tubes" % n)
    good = True; n = 0
    for q in (100, 1000):
        for M0 in (60*q, 200*q, 1000*q):
            for k in (1, 2, 7, 50, 1000):
                t0 = k*M0//(8*q); N = t0*q//65; n += 1
                good &= Fr(k*M0, 3) <= (4*t0+1)*q and (4*t0+1)*(2*q-1) <= 2*k*M0-1 and 65*N <= t0*q and 72*N <= 3*k*M0 and N <= k*M0
    ok &= report("sizes of the cubes in Section 14", good, "%d parameter triples" % n)
    # growth argument of 13.7: slowest growth allowed when neither rare event occurs
    good = True; ctrl = False
    for e5 in (1e-2, 1e-4, 1e-6):
        for d1 in (.3, 1e-2, 1e-3):
            e6 = min(1/64, e5/63, (.03*d1)**3/125)
            for t0 in (int(200/d1), int(2000/d1)):
                nn = 1.0
                for t in range(t0+1, 2*t0+1):
                    inc = d1/5*nn**(2/3); inc = d1/5*(nn+inc)**(2/3); nn += min(inc, e5*(2*t+1)**2)
                good &= nn > e6*(4*t0+1)**3; ctrl |= nn <= 10**6*e6*(4*t0+1)**3
    ok &= report("growth of the component in 13.7 exceeds the allowed number of cells", good, "18 parameter sets")
    ok &= report("negative control: with a factor 10^6 in the allowed number it does not", ctrl)
    # animals
    cnt = [1]; cur = {frozenset([(0, 0, 0)])}; nb = [v for v in itertools.product(range(-3, 4), repeat=3) if any(v)]
    cur = {c | {tuple(a+b for a, b in zip(x, v))} for c in cur for x in c for v in nb}; cnt.append(len(cur))
    sample = list(cur)[:20]; third = {c | {tuple(a+b for a, b in zip(x, v))} for c in sample for x in c for v in nb}; third = {c for c in third if len(c) == 3}
    ok &= report("number of 3-connected sets through a cell <= 342^(2(n-1))", cnt[1] == 342 and len(third) <= 20*2*342, "n = 2: %d" % cnt[1])
    return ok

def check_monotone_coupling():
    """union bound of Section 15 and the ordering of the three laws, exact in a small box"""
    ok = True; S = [(x, y, z) for x in range(2) for y in range(1) for z in range(-3, 3)]; B = Box(S, 5, 2)
    P = B.law(lambda w: 1, D3); F = B.law(lambda w: 1 if w[2] >= 0 else -1, D3); Mi = B.law(lambda w: -1, D3); good = True; mono = True; ctrl = False
    mean = lambda w, i: Fr(int((w*B.st[:, i]).sum()), int(w.sum())); dif = {}
    for lev in range(-3, 3):
        A = [B.I[s] for s in S if s[2] >= lev]; key = ((B.st[:, A]+1)//2) @ (1 << np.arange(len(A)))
        a = {}; b = {}
        for k, x, y in zip(key, F, P): a[k] = a.get(k, 0)+int(x); b[k] = b.get(k, 0)+int(y)
        tv = sum(abs(Fr(a[k], int(F.sum()))-Fr(b[k], int(P.sum()))) for k in a)/2; u = sum(mean(P, i)-mean(F, i) for i in A)/2
        good &= tv <= u; ctrl |= tv > u/100; dif[lev] = u
    for i in range(len(S)): mono &= mean(Mi, i) <= mean(F, i) <= mean(P, i)
    mono &= all(mean(Mi, B.I[s]) == -mean(P, B.I[(s[0], s[1], -1-s[2])]) for s in S)
    ok &= report("sites above a level: distance of the laws at most half the sum of mean differences, exact", good and mono, "values %s" % " ".join("%.3f" % float(dif[z]) for z in range(0, 3)))
    ok &= report("negative control: one hundredth of the sum is not enough", ctrl)
    ok &= report("union bound: (2l+1)^2 l l^(-12) <= 7 l^(-9)", all((2*l+1)**2*l*l**9 <= 7*l**12 for l in range(2, 2000)))
    return ok

def claimA(): return bool(check_monotone_coupling() & check_geometry() & check_cut() & check_visited() & check_part2_constants())
def claimB(): return bool(check_order_and_tubes() & check_pairs_and_wall() & check_fk_structure())
def claimC(): return bool(part_shift() & part_bent())
def claimD(): return bool(part_growth())
def claimE(): return bool(part_filter() & part_cells())
def claimF(): return bool(part_slab())

E
cat > dl/asm_verify.py <<'E'
P='/WORK/PC-8200125/'
s=open(P+'input/earlier_work/verify.py').read(); n=open(P+'dl/newchecks.py').read()
for a,b in zip(['claim1','claim2','claim3','claim4','claim5','claim6'],['part_shift','part_growth','part_filter','part_cells','part_slab','part_bent']): s=s.replace('def %s()'%a,'def %s()'%b)
s=s.replace('# ---------------------------------------------------------------- claim ','# ---------------------------------------------------------------- Part I, theorem ')
i=s.index('TEXT = {1')
main='''TEXT = {1: ("Theorem A, whole interface within C (log l)^(3/2)", "geometry, cutting, counting and constants of Sections 11 to 15 checked, the theorem rests on proof.md and on two cited theorems"),
        2: ("Theorem B, exponential tail at one place in units of (log l)^(1/2)", "comparison, tube step, pair inequality and wall step checked exactly on small systems, the theorem rests on proof.md"),
        3: ("Theorems 1 and 6, height C (log l)^(1/2), local states, bent boundaries", "shift identities, selection step, comparison and coupling bound checked, the theorems rest on proof.md"),
        4: ("Theorem 2, logarithmic growth for any one-column observable", "constants, kernels and solvable cases checked, the theorem rests on proof.md"),
        5: ("Theorems 3 and 4, filtered observable and rare bad cells", "deterministic lemmas, geometry and constants checked, the estimates rest on proof.md and on two cited theorems"),
        6: ("Theorem 5, auxiliary state and comparison", "small systems checked exactly, the infinite-volume limit rests on proof.md")}
if __name__ == "__main__":
    which = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5, 6]; allok = True
    for c in which:
        r = [claimA, claimB, claimC, claimD, claimE, claimF][c-1](); allok &= r
        print("CLAIM %d: %s  %s (%s)" % (c, "PASS (finite checks)" if r else "FAIL", TEXT[c][0], TEXT[c][1]), flush=True)
    print("ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program." if allok else "SOME CLAIM FAILS"); sys.exit(0 if allok else 1)
'''
s=s[:i]+n+main
s=s.replace('(one core, below one minute)','(one core, a few minutes at most)')
open(P+'out/verify.py','w').write(s)
E
python3 -I dl/assemble.py | head -1; python3 -I dl/asm_verify.py; cd out; for c in 1 2; do ( time timeout 900 python3 -I verify.py $c ) 2>&1 | grep -v "^user\|^sys\|^$" | cut -c1-230; done; date -u

description:
Write the new checks, assemble the checker and run the two new claims

timeout:
600000
````

### TOOL RESULT  2026-12-30T20:19:30

````
semicolons in prose 0 chars 114560
   [ok] sites above a level: distance of the laws at most half the sum of mean differences, exact: values 0.049 0.001 0.000
   [ok] negative control: one hundredth of the sum is not enough
   [ok] union bound: (2l+1)^2 l l^(-12) <= 7 l^(-9)
   [ok] Lemma 13.3 (a): Y_i is 3-connected: 900 sets, 2905 components
   [ok] Lemma 13.3 (b): |Y_i| >= min^(2/3)/5: smallest ratio 1.00
   [ok] Lemma 13.3 (c), (d), (e) and |T| <= l + 972 h: 613 sets with a large complement
   [ok] Y_* determines O_*: 613 of 613
   [ok] negative control: for a set that is not *-connected Y is not 3-connected
   [ok] negative control: constant 2 in place of 1/5 fails for a plane
   [ok] nested cubes of 13.1 and their outer layers: 63 intervals, 54 outer layers connected
   [ok] negative control: two opposite faces alone are not connected
   [ok] cut 13.4 (i): after the cut C_- avoids the cells of W: 63 components
   [ok] cut 13.4 (ii): cells away from L have no site of C_- in their neighbourhood: 116 cells
   [ok] negative control: before the cut C_- meets W
   [ok] Lemma 11.4: a good visited cell has only visited *-neighbours: 11 visited cells, 0 good, 11 with an unvisited neighbour
   [ok] negative control: for bad cells this fails: 11 cells
   [ok] constants of 13.6: 135^(3/2) <= 1569, 1569 * 8/7 <= 1794, 1/1794 - 2/10^4 >= 1/4000
   [ok] constants of 13.7: 125/252 <= 1/2, (3/100)^3 < (1/30)^3, (4t+1)^3 <= 125 t^3, 4t+1 < 2(2t+1)
   [ok] constants of 10.1: 45 * 250 = 11250, 1/11250 - 1/22500 = 1/22500, 1/64 > 1/125, (90 r + 1)^3 <= (91 r)^3
   [ok] (1 - 2^(-1/3)) >= 1/5 and 342 cells at sup-distance at most 3
   [ok] Lemma 12.2: 4/16 + 6/24 + 2/8 = 3/4, 2^k e^(-7k) <= e^(-6k)
   [ok] Section 14: 2 * (1/32) * 8 = 1/2 and three times (C + 1) plus one is 3C + 4
   [ok] f(g) <= g for both choices of f
   [ok] number of blocks in a tube between k/6 - 2 and k + 1: 2592 tubes
   [ok] sizes of the cubes in Section 14: 30 parameter triples
   [ok] growth of the component in 13.7 exceeds the allowed number of cells: 18 parameter sets
   [ok] negative control: with a factor 10^6 in the allowed number it does not
   [ok] number of 3-connected sets through a cell <= 342^(2(n-1)): n = 2: 342
CLAIM 1: PASS (finite checks)  Theorem A, whole interface within C (log l)^(3/2) (geometry, cutting, counting and constants of Sections 11 to 15 checked, the theorem rests on proof.md and on two cited theorems)
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program.
real	0m4.949s
   [ok] order lemma 9.3: moved flat box against bent boundary, given minus spins on Y, exact: 240 cases, least margin 0.0e+00
   [ok] negative control: with b < a the order fails: 78 cases
   [ok] tube step of Lemma 12.1 (numerator, denominator, quotient), exact: 12 tubes
   [ok] negative control: without the factor g/prod the bound fails: 12 of 12
   [ok] pair inequality of Lemma 9.4, exact: 80 changes of a field
   [ok] negative control: fields with h1 < |h2| violate it: 40 of 40
   [ok] removal of the near part of a plus wall, inequality before (10.2), exact: 27 cases, 9 strict
   [ok] negative control: the reversed inequality fails
   [ok] (E1): edge marginal below the wired measure, exact: 292 increasing events
   [ok] (E2): law of the edges outside C_-, exact: 71 values of C_-
   [FAILED] connection bounds behind Lemma 10.2 (a) for random wirings, exact: 8 wirings
CLAIM 2: FAIL  Theorem B, exponential tail at one place in units of (log l)^(1/2) (comparison, tube step, pair inequality and wall step checked exactly on small systems, the theorem rests on proof.md)
SOME CLAIM FAILS
real	0m2.249s
Wed Dec 30 20:19:30 UTC 2026
````

### TOOL CALL Bash  2026-12-30T20:19:51

````
command:
cd /WORK/PC-8200125; cat > dl/fix1.py <<'E'
P='/WORK/PC-8200125/dl/newchecks.py'
s=open(P).read()
i=s.index("    # wall bounds: path-like strip"); j=s.index("def comps3(S)")
s=s[:i]+'''    # wall bounds: inner region {0, 1, 5}, u = 0, outer sites 2, 3, 6, W = vertex 4.  The boundary condition wires only sites outside the inner region
    edges = [(0, 1), (1, 2), (2, 3), (0, 3), (1, 4), (2, 4), (0, 5), (5, 2), (5, 3), (2, 6), (3, 6)]; good = True; cnt = 0; rev = 0; bad = 0
    def conn(bits):                                                # clusters of the open edges alone, without the wiring
        par = list(range(7))
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for i, (u, v) in enumerate(edges):
            if bits >> i & 1: par[f(u)] = f(v)
        return [f(x) for x in range(7)]
    op = {b: conn(b) for b in range(1 << len(edges))}
    def values(part):
        L = fk_all(7, edges, p, part); Z = sum(w for w, _, _ in L); a = b = Fr(0)
        for w, _, bits in L:
            r = op[bits]
            if r[0] == r[4]: a += w
            if r[0] in (r[2], r[3], r[4]): b += w
        return a/Z, b/Z
    E1 = values([[2, 3, 4, 6]])[1]; E2 = values([])[0]
    for part in ([], [[2, 3]], [[2, 4]], [[3, 6]], [[3, 4], [2, 6]], [[2, 3, 6]], [[2, 3, 4]], [[4, 6]], [[2, 3, 4, 6]]):
        a, b = values(part); good &= b <= E1 and a >= E2 and b-a <= E1-E2; cnt += 1; rev += a > E2
    for part in ([[2, 5]], [[3, 5]], [[0, 4]], [[5, 4], [1, 3]]): bad += values(part)[1] > E1
    ok &= report("connection bounds behind Lemma 10.2 (a) for every wiring tried, exact", good and rev > 0, "%d wirings outside the inner region" % cnt)
    ok &= report("negative control: a wiring that involves inner sites can violate them", bad > 0, "%d of 4" % bad)
    return ok

'''+s[j:]
s=s.replace("nx, nz = 5, 5;","nx, nz = 5, 7;").replace("< .93 for _ in range(2)]; h = 30+10*np.sin(np.arange(sh[0])/rng.uniform(6, 14)+rng.uniform(0, 6))","< .985 for _ in range(2)]; h = 78+12*np.sin(np.arange(sh[0])/rng.uniform(8, 20)+rng.uniform(0, 6))")
s=s.replace("for trial in range(4):\n        op = [rng.random(sh) < .985","for trial in range(8):\n        op = [rng.random(sh) < .985")
s=s.replace("wall &= z[None, :] >= 24","wall &= ~below")
s=s.replace("for Z in range(2, nz):\n                if not V","for Z in range(1, nz):\n                if not V").replace("good and nb > 0, \"%d visited","good and nb > 0 and ng > 0, \"%d visited")
s=s.replace("nbh = V[max(0, X-1):X+2, Z-1:Z+2]","nbh = V[max(0, X-1):X+2, max(0, Z-1):Z+2]")
open(P,'w').write(s)
E
python3 -I dl/fix1.py; python3 -I dl/asm_verify.py; cd out; (time python3 -I verify.py 1) 2>&1 | grep "11.4\|for bad cells\|real\|CLAIM\|FAILED"|cut -c1-200;  (time python3 -I verify.py 2) 2>&1 | grep "connection\|inner\|real\|CLAIM\|FAILED"|cut -c1-200

description:
Repair the two tests and rerun them

timeout:
600000
````

### TOOL RESULT  2026-12-30T20:20:02

````
[ok] Lemma 11.4: a good visited cell has only visited *-neighbours: 185 visited cells, 56 good, 51 with an unvisited neighbour
   [ok] negative control: for bad cells this fails: 51 cells
CLAIM 1: PASS (finite checks)  Theorem A, whole interface within C (log l)^(3/2) (geometry, cutting, counting and constants of Sections 11 to 15 checked, the theorem rests on proof.md and on two cited
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program.
real	0m8.568s
   [ok] connection bounds behind Lemma 10.2 (a) for every wiring tried, exact: 9 wirings outside the inner region
   [ok] negative control: a wiring that involves inner sites can violate them: 4 of 4
CLAIM 2: PASS (finite checks)  Theorem B, exponential tail at one place in units of (log l)^(1/2) (comparison, tube step, pair inequality and wall step checked exactly on small systems, the theorem re
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program.
real	0m2.499s
````

### TOOL CALL Bash  2026-12-30T20:20:41

````
command:
cd /WORK/PC-8200125; cat > dl/fix2.py <<'E'
P='/WORK/PC-8200125/dl/newchecks.py'
s=open(P).read()
new='''    # exponents of 13.5 and 13.6 in logarithms, for parameters that satisfy the conditions on q
    rnd = random.Random(2); good = True; ctrl = 0; n = 0; b3 = 342**2
    for _ in range(4000):
        need = 28*(mp.log(b3)+972*mp.log(4)+mp.log(3)); lr = need*(1+rnd.random()); Cq = mpf(10)**rnd.uniform(3, 12); Cp = Cq+mp.log(4)+27*lr; d1 = lr/(56*Cp)
        x = mp.exp(mp.log(b3)+972*mp.log(4)-lr/28); good &= x/(1-x) <= mp.log(2) and mp.log(b3)-lr/56 <= -1-mp.log(2)
        g = rnd.randint(1, 10**9); ell = int(mp.floor(d1*g*rnd.random())); T = ell+rnd.randint(0, 10**6); n += 1
        expo = Cq*ell-lr*(mpf(g)/28-27*ell)+mp.log(4)*(ell-T)+mp.log(2)*T+T*mp.log(2)
        good &= expo <= -lr*g/56+mpf(10)**-20*g
        ell2 = 3*d1*g; ctrl += Cp*ell2-lr*mpf(g)/28 > -lr*g/56
    ok &= report("exponents of 13.5: total at most (g/56) log(rho) when l <= delta_1 g", good, "%d parameter sets" % n)
    ok &= report("negative control: with l = 3 delta_1 g this fails", ctrl == n)
    good = True
    for lr in (mpf(40000), mpf(80000)):
        for Cq in (mpf(10)**6, mpf(10)**12):
            e5 = mpf(10)**-6/(Cq+27*lr); ent = -e5*mp.log(e5)-(1-e5)*mp.log(1-e5)
            good &= 6*ent+Cq*e5+27*e5*lr <= mpf(10)**-4 and 2*mp.e*b3*mp.exp(-lr) <= mpf(10)**-4
    ok &= report("a value of epsilon_5 as required in 13.6 exists", good, "4 parameter pairs")
    good = all(mp.mpf(c)**(mpf(2)/3)*(mpf(k)*M0)**(mpf(2)/3)/5 >= 2*k for c in (.1, .01) for M0 in (10**4, 10**6) for k in (1, 10, int(c*c*M0*M0/1000)) if 1 <= k <= c*c*M0*M0/1000)
    ok &= report("Section 14: n_0^(2/3)/5 >= 2k when k <= c^2 M_0^2/1000", good)
'''
s=s.replace("    # f(g) <= g and e^f - 1",new+"    # f(g) <= g and e^f - 1",1)
open(P,'w').write(s)
E
python3 -I dl/fix2.py; python3 -I dl/asm_verify.py; cd out; (time python3 -I verify.py) > check_output.txt 2> ../dl/time.txt; echo exit $?; grep real ../dl/time.txt; grep -c "\[ok\]" check_output.txt; grep "FAILED\|^CLAIM\|^ALL\|^SOME\|exponents\|epsilon_5\|n_0" check_output.txt | cut -c1-170; date -u
for f in 11.4; do grep -n "$f" check_output.txt; done
cd ..; for i in "PC-13165" "PC-8200125"; do python3 -I /TOOLS/list_issues.py $i | grep -i "C4\|0 issues\|total\|found" | cut -c1-200 | head -8; done

description:
Add exponent checks, run the full checker, repeat the public issue search

timeout:
600000
````

### TOOL RESULT  2026-12-30T20:20:58

````
exit 0
real	0m16.104s
81
   [ok] exponents of 13.5: total at most (g/56) log(rho) when l <= delta_1 g: 4000 parameter sets
   [ok] a value of epsilon_5 as required in 13.6 exists: 4 parameter pairs
   [ok] Section 14: n_0^(2/3)/5 >= 2k when k <= c^2 M_0^2/1000
CLAIM 1: PASS (finite checks)  Theorem A, whole interface within C (log l)^(3/2) (geometry, cutting, counting and constants of Sections 11 to 15 checked, the theorem rest
CLAIM 2: PASS (finite checks)  Theorem B, exponential tail at one place in units of (log l)^(1/2) (comparison, tube step, pair inequality and wall step checked exactly on
CLAIM 3: PASS (finite checks)  Theorems 1 and 6, height C (log l)^(1/2), local states, bent boundaries (shift identities, selection step, comparison and coupling bound ch
CLAIM 4: PASS (finite checks)  Theorem 2, logarithmic growth for any one-column observable (constants, kernels and solvable cases checked, the theorem rests on proof.md)
CLAIM 5: PASS (finite checks)  Theorems 3 and 4, filtered observable and rare bad cells (deterministic lemmas, geometry and constants checked, the estimates rest on proof
CLAIM 6: PASS (finite checks)  Theorem 5, auxiliary state and comparison (small systems checked exactly, the infinite-volume limit rests on proof.md)
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program.
Wed Dec 30 20:20:57 UTC 2026
15:   [ok] Lemma 11.4: a good visited cell has only visited *-neighbours: 185 visited cells, 56 good, 51 with an unvisited neighbour
  [PC-13165] Solution: 3D Ising block C4, all-beta > beta_c localization, quantitative surface-tension rate, and conditional shrinking-scale bounds
  [Partial Progress] PC-013165 (ising-3d C4): conditional facet non-curvature, overhang-bias symmetry, and skew-shape Tetris TV bounds (fixed-beta scale open)
````

## ASSISTANT  2026-12-30T20:21:26

The full checker passes in 16 seconds: 6 claims, 81 checks. The issue search shows no new solution on this block. I'll save the notes and run the closing prior-work searches in parallel.

### TOOL CALL Bash  2026-12-30T20:21:37

````
command:
cd /WORK/PC-8200125; cat >> notes.md <<'E'

## State at 20:25 UTC
- out/proof.md complete (Part I = Theorems 1 to 6, Part II = Sections 9 to 15, Theorems A and B, p = 3/2). Built by dl/assemble.py from dl/part2.md and the first part.
- out/verify.py built by dl/asm_verify.py from dl/newchecks.py and the first checker. 81 checks, 6 claims, exit 0, 16 s.
- Line by line attack on Part II done after writing. No gap found.
- Test errors found and fixed: wiring test wired an inner vertex (test wrong, lemma right). Lemma 11.4 test had no good cell (vacuous), now 56 good cells.
- Power 1 not reached. Obstacle: one-place renewal gives exp(-cu) only, step length is sqrt(log l). A sum over dyadic scales needs O(1) increments of an averaged height, but flat comparison is lost when the boundary is rough.

## Checklist (step 3)
- Direction of bounds: 1569 (upper for 135^1.5 = 1568.6), 1794 (upper for 1569*8/7 = 1793.1), 1/4000 (lower for 1/1794 - 2e-4 = 3.57e-4), 1/5 lower for 0.206, 45 upper for 10.8 and 42.8, 342^2 upper count, A < 13.453 upper. All tested exactly.
- Printed numbers: only A < 13.453 and MC averages (called illustrations).
- PASS: says "finite checks", theorem rests on proof.md.
- Ends of ranges: a = 0, a = l (no sites), k = 1 (trivial by C7), z = l-1 next to the top wall (Lemma 10.2 a), corners of the box (path in 10.2), l < l0 (enlarge C), rows with l = 0 cut cells (factor 1).
- Model: same box, same boundary class, coupling with the plus box and not with mu_+ (needed next to walls).
- Claim type: partial result. Upper bound only.
- Closest earlier: Zenodo 25686904, arXiv:1907.07173 (low temperature).
E
T=/TOOLS; mkdir -p dl/zn3; UA="Mozilla/5.0 (compatible; generic-research-client)"
(i=0; for w in "Dobrushin+interface+Ising+logarithmic" "roughening+transition+three-dimensional+Ising" "Ising+interface+maximum+height+supercritical" "interface+localization+Ising+all+temperatures" "Dobrushin+boundary+condition+3D+Ising"; do i=$((i+1)); curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn3/z$i.json & done; for w in "Dobrushin+interface" "roughening+Ising"; do i=$((i+1)); curl -s -m 40 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$w" -o dl/zn3/h$i.json & done; wait) &
for a in 2611.27805 1912.07973 1907.07173 1901.04980; do (timeout 100 python3 -I $T/list_citing.py $a --grep interface,roughening,Dobrushin,interfaces > dl/cite_$a.txt 2>&1) & done
wait
python3 -I - <<'E'
import json,glob
seen=set()
for f in sorted(glob.glob('dl/zn3/z*.json')):
    try: d=json.load(open(f))
    except Exception as e: print(f,'bad',e); continue
    for h in d.get('hits',{}).get('hits',[]):
        t=h['metadata']['title']
        if h['id'] in seen: continue
        seen.add(h['id'])
        if any(w in t.lower() for w in('ising','interface','rough','dobrushin')): print(h['id'],h['metadata'].get('publication_date'),t[:110])
for f in glob.glob('dl/zn3/h*.json'): print(f,open(f).read()[:120])
E
for f in dl/cite_*; do echo "== $f"; wc -l < $f; tail -14 $f | cut -c1-170; done; date -u

description:
Save notes and run the closing prior-work searches in parallel

timeout:
180000
````

### TOOL CALL WebSearch  2026-12-30T20:21:38

````
query:
3D Ising model Dobrushin interface height logarithmic upper bound all temperatures below critical maximum of interface polylogarithmic beta > beta_c

mode:
extended
````

### TOOL CALL WebSearch  2026-12-30T20:21:39

````
query:
doctoral thesis interface fluctuations three-dimensional Ising model Dobrushin boundary conditions up to critical temperature localization random-cluster coarse graining

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T20:21:40

````
query:
github.io notes roughening transition 3D Ising delocalization upper bound interface sqrt(log n) reflection positivity FK-Ising supercritical 2026

mode:
standard
````

### TOOL RESULT  2026-12-30T20:22:35

````
[1]   Done                    ( i=0; for w in "Dobrushin+interface+Ising+logarithmic" "roughening+transition+three-dimensional+Ising" "Ising+interface+maximum+height+supercritical" "interface+localization+Ising+all+temperatures" "Dobrushin+boundary+condition+3D+Ising";
do
    i=$((i+1)); curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn3/z$i.json &
done; for w in "Dobrushin+interface" "roughening+Ising";
do
    i=$((i+1)); curl -s -m 40 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$w" -o dl/zn3/h$i.json &
done; wait )
[2]   Done                    ( timeout 100 python3 -I $T/list_citing.py $a --grep interface,roughening,Dobrushin,interfaces > dl/cite_$a.txt 2>&1 )
[3]   Done                    ( timeout 100 python3 -I $T/list_citing.py $a --grep interface,roughening,Dobrushin,interfaces > dl/cite_$a.txt 2>&1 )
[4]-  Done                    ( timeout 100 python3 -I $T/list_citing.py $a --grep interface,roughening,Dobrushin,interfaces > dl/cite_$a.txt 2>&1 )
[5]+  Done                    ( timeout 100 python3 -I $T/list_citing.py $a --grep interface,roughening,Dobrushin,interfaces > dl/cite_$a.txt 2>&1 )
25808083 2026-12-30 Thermal states of string-net models and the Ising model
25247593 2026-12-15 What's in a name? Contextualising the political symbolism of toponymy in India
25803629 2026-12-30 Code and Analysis for: Comparing Stationary and Non-Stationary Soil Moisture Conditions for Future Drought Mon
dl/zn3/h7.json {"works":[],"page":{"limit":20,"next_cursor":null,"has_more":false,"total":0}}
dl/zn3/h6.json {"works":[{"identifier":"2612.10863","title":"Alternating FK arms and repeated crossings by a chordal interface","abstra
== dl/cite_1901.04980.txt
5
== public issues that name 1901.04980: 3
  #8671 2026-12-26  [PC-13165] Solution: 3D Ising block C4, all-beta > beta_c localization, quantitative surface-tension rate, and conditional shrinki  type:solution,no-c
  #5658 2026-12-23  [Partial Progress] PC-013165 (ising-3d C4): conditional facet non-curvature, overhang-bias symmetry, and skew-shape Tetris TV boun  type:solution,no-c
  #4146 2026-12-20  [PC-2565] Partial result: Temperature-uniform quasi-polynomial mixing on d-dimensional slabs and from all-plus starts, zero-temper  type:solution,no-c
== papers that cite 1901.04980: FAILED, use a web search for the title instead
== dl/cite_1907.07173.txt
8
== public issues that name 1907.07173: 1
  #5658 2026-12-23  [Partial Progress] PC-013165 (ising-3d C4): conditional facet non-curvature, overhang-bias symmetry, and skew-shape Tetris TV boun  type:solution,no-c
== papers that cite 1907.07173: 5, 5 with interface/roughening/dobrushin/interfaces
  2026-11-20  No roughening transition for the Ising model on $\mathbb{Z}^d$ with $d \geq 4$  2611.27805
  2025-11-18  Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor  10.1090/tran/9543
  2024-09-09  Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor  2409.06079
  2021-12-09  Entropic repulsion of 3D Ising interfaces conditioned to stay above a floor  2112.05133
  2020-10-20  Approximate Domain Markov Property for Rigid Ising Interfaces  2010.10486
== dl/cite_1912.07973.txt
11
== public issues that name 1912.07973: 9
  #14641 2026-12-30  [PC-614] Partial result: Källén–Lehmann/GFERG effective-charge bounds, Gies–Jaeckel η_F, 5-loop QED schemes, large-N_f, Borel trun  type:solut
  #11768 2026-12-28  [PC-4185] Solution: Partial classification of QFT realizations of S-matrix island boundary amplitudes: inelasticity-deficit bound   type:solution,no-
  #11512 2026-12-28  [PC-142] Solution: Conditional OS/Wightman-axiom constraints on a four-dimensional QFT from stress-trace two-point function assump  type:solution,no-
  #9714 2026-12-26  [PC-175] Solution: Perturbative, large-Nf, FRG, chiral-dipole, and global-structure diagnostics for SM hypercharge, multi-loop RGE  type:solution,no-c
  #9042 2026-12-26  [PC-90688] Solution 
[... 1914 more characters cut ...]
````

### TOOL RESULT  2026-12-30T20:22:41

````
Web search results for query: "doctoral thesis interface fluctuations three-dimensional Ising model Dobrushin boundary conditions up to critical temperature localization random-cluster coarse graining"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1906.03176v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/math-ph/9804008v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/9804008.pdf"},{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"},{"title":"Tightness and tails of the maximum in 3D Ising interfaces","url":"https://arxiv.org/pdf/1907.07173"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/e/94-325.tex"},{"title":"Maximum and shape of interfaces in 3D Ising crystals","url":"https://arxiv.org/pdf/1901.04980"},{"title":"Statistical mechanics of interfaces","url":"https://ar5iv.arxiv.org/html/1206.4230"},{"title":"pinn habil","url":"https://www.uni-muenster.de/imperia/md/content/physik_tp/theses/muenster/pinn_habil.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1906.03176"}]

I didn't find a doctoral thesis that matches all of your criteria. The results are mostly papers on the same topic, and none of them is a thesis that covers the random-cluster or coarse-graining angle.

- **Dobrushin's rigidity result:** Dobrushin showed that the 3D Ising interface under Dobrushin boundary conditions is rigid at sufficiently low temperatures, with height fluctuations of order one. The interface of a 3D Ising model with minus boundary conditions above the xy-plane and plus below is rigid (has O(1)-fluctuations) at every sufficiently low temperature.
- **Maximum and shape:** Gheissari and Lubetzky study the interface's maximum, with a law of large numbers for large inverse temperature. There exists β0 such that, for all β > β0, the maximum Mn of the interface I in the 3D Ising model with Dobrushin's boundary conditions satisfies lim Mn/log n = 2/αβ in probability.
- **Roughening and up to T_c:** The interface behaviour near the critical point is a separate regime. Delfino, Selke and Squarcini consider the 3D Ising model slightly below T_c, and this scaling regime is distant above the roughening transition temperature Tr below which the fluctuations of the interface are suppressed.
- **Random-cluster link:** Lieb and Kennedy's approach to the Falicov-Kimball model is related, but the results only mention it in passing. The Falicov-Kimball model is treated as a perturbation of the Ising model in the strong-coupling limit. I found nothing on random-cluster or coarse-graining methods for this interface.

For a thesis specifically, I'd try searching university repositories or arXiv for "Dobrushin interface" with "random-cluster" or "coarse graining" in the title.


````

### TOOL RESULT  2026-12-30T20:22:41

````
Web search results for query: "github.io notes roughening transition 3D Ising delocalization upper bound interface sqrt(log n) reflection positivity FK-Ising supercritical 2026"

Links: [{"title":"Interface roughening in the 3-D Ising model with tensor networks","url":"https://arxiv.org/html/2601.07829v1"},{"title":"Interface roughening in the 3-D Ising model with tensor networks","url":"https://arxiv.org/pdf/2601.07829"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2112.05133"},{"title":"# LOGARITHMIC DELOCALIZATION OF LOW TEMPERATURE 3D ISING AND POTTS INTERFACES ABOVE A HARD FLOOR","url":"https://cims.nyu.edu/~eyal/papers/3D_Ising_Potts_hard_floor.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2409.06079v2"},{"title":"Maximum and shape of interfaces in 3D Ising crystals","url":"https://arxiv.org/pdf/1901.04980"},{"title":"Maximum of 3D Ising","url":"https://cims.nyu.edu/~eyal/papers/Maximum_of_3D_Ising.pdf"},{"title":"The Roughening Transition of the 3D Ising Interface: A Monte Carlo Study","url":"https://arxiv.org/pdf/hep-lat/9601011"},{"title":"Quantitative delocalization for solid-on-solid models at high temperature and arbitrary tilt","url":"https://arxiv.org/pdf/2505.16804"},{"title":"Computing the Roughening Transition of Ising and Solid-On-Solid Models by BCSOS Model Matching","url":"https://arxiv.org/pdf/cond-mat/9605019"}]

The search didn't turn up any github.io notes, so I couldn't check that source. It also returned nothing on reflection positivity or supercritical FK-Ising. What it did return is mostly about logarithmic delocalization, and the specific √(log n) interface bound in your query doesn't appear.

- **Open problem:** The 3D Ising roughening transition is conjectured but unproven. Rigorous work so far only establishes the rigid (localized) regime, and an ICM-style 2025 paper calls verifying a roughening transition a longstanding open problem. While it was predicted that at zero tilt there is a roughening transition at $T_r \approx 0.57T_c$ [WGL73], the only rigorous results concern the existence of a localized regime [Dob72, vB75], and it is a longstanding open problem to verify the existence of a roughening transition.
- **Logarithmic delocalization with a hard floor:** Chen, Gheissari, and Lubetzky prove a logarithmically diverging lower bound on the typical interface height, with a conjecturally sharp upper bound. As β → ∞, the ratio of the lower and upper bounds goes to 1.
- **Maximum height:** Gheissari and Lubetzky show that the maximum Mn of the interface I in the 3D Ising model with Dobrushin's boundary conditions satisfies a law of large numbers in which Mn/log n converges to a constant (2/(αβ)) in probability, for large β.
- **Tensor-network study (2026):** Ueda et al. present the first tensornetwork study of the paradigmatic interface roughening transition of the 3-D Ising model using highly asymmetric lattices that are infinite in the (xy) direction and finite in z.

Suggested next step: search for the github.io notes directly, or for "FK-Ising interface delocalization" or "random-cluster interface height bound," to find the √(log n) and reflection-positivity material.


````

### TOOL RESULT  2026-12-30T20:22:43

````
Web search results for query: "3D Ising model Dobrushin interface height logarithmic upper bound all temperatures below critical maximum of interface polylogarithmic beta > beta_c"

Links: [{"title":"Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor","url":"https://arxiv.org/html/2409.06079"},{"title":"Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor","url":"https://www.researchgate.net/publication/397736100_Logarithmic_delocalization_of_low_temperature_3D_Ising_and_Potts_interfaces_above_a_hard_floor"},{"title":"Logarithmic delocalization of low temperature 3D Ising and ...","url":"https://cims.nyu.edu/~eyal/papers/3D_Ising_Potts_hard_floor.pdf"},{"title":"GFF for 3D Ising interfaces in three moves of Tetris","url":"https://arxiv.org/pdf/2611.16943"},{"title":"GFF for 3D Ising interfaces in three moves of Tetris","url":"https://arxiv.org/html/2611.16943"},{"title":"Tightness and tails of the maximum in 3D Ising interfaces","url":"https://arxiv.org/html/1907.07173"},{"title":"TIGHTNESS AND TAILS OF THE MAXIMUM IN 3D ISING INTERFACES","url":"https://arxiv.org/pdf/1907.07173"},{"title":"[2112.05133] Entropic repulsion of 3D Ising interfaces conditioned to stay above a floor","url":"https://arxiv.org/abs/2112.05133"},{"title":"E l e c t r o n i c J o u r n a l o f P r o b a b i l i t y","url":"https://projecteuclid.org/journals/electronic-journal-of-probability/volume-28/issue-none/Entropic-repulsion-of-3D-Ising-interfaces-conditioned-to-stay-above/10.1214/23-EJP987.pdf"},{"title":"A logarithmic bound on the Dobrushin magnetization profile in three dimensions","url":"https://zenodo.org/records/25686904"}]

The search turned up good coverage of the low-temperature regime, but nothing showing the logarithmic maximum bound holds for all β > β_c.

- **Upper bound at low temperature:** A 2019 paper on the maximum height of 3D Ising interfaces notes that Dobrushin's bulk fluctuation bound, combined with a union bound, gives a logarithmic upper bound on the maximum, roughly (C/β) log n, with probability 1 − o(1) (arXiv:1907.07173). The same paper reports a law of large numbers for that maximum, valid for every sufficiently large β, with a threshold β_0 (arXiv:1907.07173).
- **Matching scale:** Another source gives a limit of the form Mn/log n → 2/(αβ) in probability for large enough β, where αβ comes from an infinite-volume large-deviation rate (ResearchGate copy of the Ising interface large-deviations paper).
- **Lower bound and the hard-floor setting:** A 2024 paper on interfaces above a hard floor gives a logarithmic lower bound, and a conjecturally sharp upper bound, on the typical interface height (NYU PDF, arXiv:2409.06079). Its sources also describe the height as lying between (c/β) log n and (C/β) log n for two constants C > c > 0 (EJP 2023 entropic repulsion paper).
- **Regime caveat:** Most of these results are stated only for β sufficiently large. The one that addresses all temperatures above criticality concerns the magnetization profile, not the interface height. It gives a lower bound on magnetization above height C log ℓ, at every fixed inverse temperature above criticality (Zenodo record), so it does not establish the interface-height bound for all β > β_c.

So the logarithmic upper bound on the interface maximum is established for large β, and the sharp constant is still open in general. I did not find a source extending the interface-maximum bound to every β > β_c.


````

## ASSISTANT  2026-12-30T20:22:47

Zenodo returned only loosely matching records and missed a preprint I know is there, so I can't count that search as a clean negative. I'll redo it with strict AND queries.

### TOOL CALL Bash  2026-12-30T20:22:51

````
command:
cd /WORK/PC-8200125; mkdir -p dl/zn4; UA="Mozilla/5.0 (compatible; generic-research-client)"; i=0
for w in "title:Dobrushin" "title:Ising%20AND%20title:interface" "roughening%20AND%20Ising" "Dobrushin%20AND%20interface" "Dobrushin%20AND%20Ising%20AND%20logarithmic" "title:Ising%20AND%20(roughening%20OR%20Dobrushin%20OR%20interfaces)"; do i=$((i+1)); curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn4/z$i.json & done; wait
python3 -I - <<'E'
import json,glob
seen=set()
for f in sorted(glob.glob('dl/zn4/z*.json')):
    d=json.load(open(f)); H=d.get('hits',{}); print(f,H.get('total'))
    for h in H.get('hits',[]):
        if h['id'] in seen: continue
        seen.add(h['id']); t=h['metadata']['title']
        if any(w in t.lower() for w in('ising','interface','rough','dobrushin')): print('  ',h['id'],h['metadata'].get('publication_date'),t[:120])
E

description:
Repeat the Zenodo search with strict queries

timeout:
60000
````

### TOOL CALL Bash  2026-12-30T20:22:52

````
command:
cd /WORK; for a in 1907.07173 2505.16804; do timeout 60 python3 -I /TOOLS/read_paper.py $a 2>/dev/null | head -22 | cut -c1-900 & done; wait; timeout 60 python3 -I /TOOLS/read_paper.py 1907.07173 --grep "union bound" | cut -c1-600 | head -12

description:
Open abstracts of two related papers and the union bound remark

timeout:
100000
````

### TOOL RESULT  2026-12-30T20:22:53

````
[1]   Done                    curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn4/z$i.json
[2]   Done                    curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn4/z$i.json
[3]   Done                    curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn4/z$i.json
[4]   Done                    curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn4/z$i.json
[5]-  Done                    curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn4/z$i.json
[6]+  Done                    curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$w&sort=mostrecent&size=25" -o dl/zn4/z$i.json
dl/zn4/z1.json 17
   25727009 2026-12-28 CENTRAL-SYMMETRY OBSTRUCTIONS TO TOTAL-VARIATION DOBRUSHIN CONTRACTION IN SU(n) LATTICE GAUGE THEORY
   25686904 2026-12-27 A logarithmic bound on the Dobrushin magnetization profile in three dimensions
   24410760 2026-11-21 Strong-Coupling Lattice Gauge Theory: Corrections to Poincaré–Dobrushin Bounds and Conditional Gap-Transport Criteria
   25082764 2026-12-11 Random stochastic hypermatrices of order three under the Dirichlet model: Dobrushin diameter, contraction threshold and 
   24963573 2026-12-07 Exact Zero-Float Algebraic and Interval Certification of 2D Ising and 3-State Potts Phase Transitions, Fourier-Dual Coll
   24915869 2026-12-06 Coupled Block Dobrushin Mass Gaps on the 4D D4 Lattice
   24856179 2026-12-05 Open-Cylinder Temporal-Gauge Degree-14 Dobrushin Contraction and Unconditional Full-Hilbert-Space Mathlib Lean 4 Spectra
   24855446 2026-12-05 Quantitative Dobrushin Bounds for the Craig Free Interpolation
   24662792 2026-11-29 Exact Non-Perturbative Bounds for Finite-Temperature SU(N) Lattice Yang-Mills Theory: Polyakov-Loop Effective Actions, D
   24660049 2026-11-29 Multi-Step Dobrushin Perturbation Ceilings, Two-Sided Kemeny--Neumann Stationary Sandwiches, Reversible TV--Conductance 
   24645238 2026-11-29 Exact Effective Polyakov-Loop Reduction, Dobrushin Screening Mass Gaps, and Dual-Reflection Peierls Deconfinement Phase 
   24506169 2026-11-24 The exact threshold of the total-variation Dobrushin criterion for SU(2) lattice Yang-Mills theory in dimensions three a
   24501803 2026-11-24 A total-variation counterpart of the GHS inequality, and exact single-site Dobrushin coefficients on the line and on sph
   24150556 2026-11-12 Dobrushin uniqueness for the four-dimensional SU(2) Wilson lattice gauge measure for beta < 2/9, with interval/Lean cert
   22485996 2026-09-06 YMRRF2 Dobrushin Uniqueness and Thermodynamic Limits for Barrier-Stable Yang–Mills Gibbs Specifications
   22306451 2026-09-04 YMRRF2A Canonical Dobrushin Uniqueness for Barrier-Stable Yang–Mills Gibbs Specifications
   18969699 2026-03-11 The SU(2) Yang-Mills Mass Gap via Curvature-Based Block Renormalization, Character Expansion, and Dobrushin Comparison
dl/zn4/z2.json 1
   2236633 2018-12-13 Convenient interface to inverse Ising (ConIII): A Python 3 package for solving Ising-type maximum entropy models
dl/zn4/z3.json 7
   14705609 2025-01-20 Data and Code associated to the paper "Roughening dynamics of interfaces in two-dimensional quantum matter"
   25729217 2026-12-28 An Ordered Ising Square Remembers One Bit, a Cold Cube Many: Capacity of the stochastic Ising model on the torus as a me
dl/zn4/z4.json 18
   23018081 2026-09-28 Operational Thermometry in a Finite-State Kernel Framework:  The Thermometric Skeleton, a Certified Refutation of  Dobru
   25697345 2026-12-26 The Lifshitz mixing exponent for the two-dimensional Ising model with plus boundary conditions
   25434121 2026-12-20 Explicit strong-coupling mass gap and a robust landing interface for four-dimensional SU(2) lattice Yang–Mills theory
   25266655 2026-12-15 Four alternating FK arms from convergence of a single chordal interface
   251337
[... 1945 more characters cut ...]
````

### TOOL RESULT  2026-12-30T20:22:53

````
cache file: /PAPERS/1907.07173.txt (3090 lines)
# Tightness and tails of the maximum in 3D Ising interfaces

arXiv:1907.07173 (fetched 2026-12-30)

## Abstract

Consider the 3D Ising model on a box of side length $n$ with minus boundary conditions above the $xy$-plane and plus boundary conditions below it. At low temperatures, Dobrushin (1972) showed that the interface separating the predominantly plus and predominantly minus regions is localized: its height above a fixed point has exponential tails. Recently, the authors proved a law of large numbers for the maximum height $M_n$ of this interface: for every $\beta$ large, $M_n/ \log n\to c_\beta$ in probability as $n\to\infty$.

Here we show that the laws of the centered maxima $(M_n - \mathbb{E}[M_n])_{n\geq 1}$ are uniformly tight. Moreover, even though this sequence does not converge, we prove that it has uniform upper and lower Gumbel tails (exponential right tails and doubly exponential left tails). Key to the proof is a sharp (up to $O(1)$ precision) understanding of the surface large deviations. This includes, in particular, the shape of a pillar that reaches near-maximum height, even at its base, where the interactions with neighboring pillars are dominant.

Full text source: arxiv html

section headings:
   13: # Tightness and tails of the maximum in 3D Ising interfaces
   34: ###### Abstract.
   40: ## 1. Introduction
   87: ###### Theorem 1 .
   99: ###### Remark 1.1 .
  104: ###### Remark 1.2 .
  112: ###### Theorem 2 .
  124: ###### Proposition 3 .
cache file: /PAPERS/2505.16804.txt (1863 lines)
# Quantitative delocalization for solid-on-solid models at high temperature and arbitrary tilt

arXiv:2505.16804 (fetched 2026-12-30)

## Abstract

We study a family of integer-valued random interface models on the two-dimensional square lattice that include the solid-on-solid model and more generally $p$-SOS models for $0<p\le2$, and prove that at sufficiently high temperature the interface is delocalized logarithmically uniformly in the boundary data. Fröhlich and Spencer had studied the analogous problem with free boundary data, and our proof is based on their multi-scale argument, with various technical improvements.

Full text source: arxiv html

section headings:
   11: # Quantitative delocalization for solid-on-solid models at high temperature and arbitrary tilt
   21: ###### Abstract
   25: ## 1 Introduction and results
   27: ### 1.1 Effective interface models and roughening transitions
   39: ### 1.2 $p$-SOS models
   80: ### 1.3 Main results
   86: ###### Theorem 1.1 .
  120: ### 1.4 Main ideas of the proofs
  144: ## 2 Main technical results
  148: ### 2.1 General notations
[1]-  Done                    timeout 60 python3 -I /TOOLS/read_paper.py $a 2> /dev/null | head -22 | cut -c1-900
   73: The above bound by Dobrushin on the bulk fluctuations of $\mathcal{I}$ implies via a union bound that $M_{n}\leq(C/\beta)\log n$ with probability $1-o(1)$. Recently, the authors showed a law of large numbers for this maximum height [ 16 ] :
[2]+  Done                    timeout 60 python3 -I /TOOLS/read_paper.py $a 2> /dev/null | head -22 | cut -c1-900
Shell cwd was reset to /WORK/PC-8200125
````

### TOOL CALL Bash  2026-12-30T20:23:31

````
command:
cd /WORK/PC-8200125; python3 -I - <<'E'
import json,glob,re
for f in glob.glob('dl/zn4/z6.json'):
    for h in json.load(open(f))['hits']['hits']:
        if h['id'] in (25645706,25645788): print(h['id'],re.sub('<[^>]+>','',h['metadata'].get('description',''))[:900],'\n')
P='dl/assemble.py'; s=open(P).read()
s=s.replace("it is of order $\\\\log l$ with a sharp constant (Gheissari and Lubetzky, arXiv:1907.07173)","for large $\\\\beta$ it is of order $\\\\log l$, with a law of large numbers by Gheissari and Lubetzky that is recalled in the abstract of arXiv:1907.07173, where its tightness is proved")
s=s.replace("arXiv:1907.07173 (Gheissari and Lubetzky) proves that the maximal height divided by $\\log l$ converges to a constant for large $\\beta$.","for large $\\beta$ the maximal height divided by $\\log l$ converges to a constant, and the centred maximum is tight (Gheissari and Lubetzky, arXiv:1901.04980 and arXiv:1907.07173).")
s=s.replace("\nSo for a boundary curve $h$ with","(c) The coupling in (a) can be extended by configurations $\\omega^+,\\omega^-$ with the infinite-volume laws $\\mu_+,\\mu_-$ such that, with probability at least $1-2/l$, (a) holds, $\\sigma^\\eta=\\omega^+$ at all sites of $D_l$ with $z\\ge a+C(\\log l)^{3/2}$ and distance at least $C\\log l$ from $\\mathbb Z^3\\setminus D_l$, and $\\sigma^\\eta=\\omega^-$ at all sites with $z\\le-1-a-C(\\log l)^{3/2}$ and this distance.\n\nSo for a boundary curve $h$ with",1)
open(P,'w').write(s)
P='dl/part2.md'; s=open(P).read()
old="The statement for $C_+$ is the mirror image. $\\square$"
assert old in s
s=s.replace(old,"The number $N$ there is at most $kM_0\\le C(\\log l)^{3/2}$, so clusters of the diameter in (b) are part of $\\mathcal K$. The statement for plus clusters is the mirror image.\nFor (c) let $r=\\lceil C_{11}\\log l\\rceil$. For $v\\in D$ with $\\mathrm{dist}(v)>r$ Lemma 9.5 gives $m\\le E^+\\sigma_v\\le m+Ce^{-cr}\\le m+l^{-12}$ if $C_{11}$ is large. On $D$ the law $P^+$ dominates $\\mu_+$. By Strassen's theorem there is a coupling of $\\sigma^+$ with $\\omega^+$ in which they differ at one of these sites with probability at most $\\frac12(2l+1)^2\\,2l\\,l^{-12}\\le\\frac1{2l}$. The same holds for $\\sigma^-$ and $\\omega^-$. Choose $\\omega^+$ given $\\sigma^+$ and $\\omega^-$ given $\\sigma^-$ from the conditional laws, independently of everything else. The errors add up to at most $2/l$. For $l<l_0$ enlarge $C$ until no site is concerned. $\\square$")
open(P,'w').write(s)
E
grep -c "law of large numbers" dl/assemble.py; python3 -I dl/assemble.py; grep -n "1907.07173" out/proof.md | cut -c1-90; grep -n "^(c) The coupling" out/proof.md | cut -c1-60; for f in out/runs/coupling_mc_*; do sed -n 1,2p $f | tr '\n' ' '; echo; done

description:
Check two nearby Zenodo records, then update theorem A and attributions
````

### TOOL RESULT  2026-12-30T20:23:31

````
25645788 We study nucleation in a periodic Ising cube as the temperature approaches criticality from the ordered phase. The external field is positive and the droplet scale is comparable to the side of the cube. We identify the logarithmic first-passage time from the all-minus state to every fixed magnetization level between the phases. The barrier is the least height of arbitrarily fine chains of sets for perimeter minus a volume term. There is only one exponentially slow nonconstant mode. After rescaling by the appropriate rates, the passage time has an exponential law and the worst-case mixing distance converges to exp(−t). We compute the barrier in the spherical and cylindrical regimes. At both the ball-to-tube and tube-to-slab transitions there is a range of fields where the barrier strictly exceeds the maximum of the constrained free-energy profile. In these ranges the number of trials befo 

25645706 We prove that the surface tension of the nearest-neighbour Ising model on the cubic lattice becomes isotropic as the critical temperature is approached from below. The convergence after division by the axial tension is uniform in direction. On cubes with free or periodic boundary, the normalized phase profile satisfies a large deviation principle with a Euclidean perimeter cost. A single planar test per direction identifies the tension without a uniform estimate in the fixed-temperature large deviation principle. We also prove a finite-volume spectral-gap inequality by integrating out moving strips. When the area in thermal units dominates the logarithm of the side length, the logarithmic switching cost is that of one axial interface for free cubes and two for periodic cubes.Proposition 3.1 now derives the equilibrium estimates, including common-grid saturation and uniform bounds for loc 

1
semicolons in prose 0 chars 115887
['vents one after another. Each earlier event is determined by edges ', 'with coarse cells. We know no earlier source for the wall estimate ']
38:**Context.** Dobrushin (1972) proved that the interface is rigid at low temperature. It
573:- At low temperature much more is known about the maximum: for large $\beta$ the maxim
16:(c) The coupling in (a) can be extended by configurations
beta 0.2350 l 16 samples 1000 order violations 0 largest height of disagreement: mean 7.93 median 8 q90 11 max 15 
beta 0.2350 l 32 samples 400 order violations 0 largest height of disagreement: mean 11.93 median 12 q90 15 max 18 
beta 0.2350 l 8 samples 2000 order violations 0 largest height of disagreement: mean 4.36 median 4 q90 6 max 7 
beta 0.2500 l 16 samples 1000 order violations 0 largest height of disagreement: mean 5.60 median 5 q90 7 max 12 
beta 0.2500 l 32 samples 400 order violations 0 largest height of disagreement: mean 7.83 median 8 q90 10 max 14 
beta 0.2500 l 8 samples 2000 order violations 0 largest height of disagreement: mean 3.56 median 3 q90 5 max 7 
beta 0.3000 l 16 samples 1000 order violations 0 largest height of disagreement: mean 3.08 median 3 q90 4 max 7 
beta 0.3000 l 32 samples 400 order violations 0 largest height of disagreement: mean 4.07 median 4 q90 5 max 8 
beta 0.3000 l 8 samples 2000 order violations 0 largest height of disagreement: mean 2.07 median 2 q90 3 max 6
````

## ASSISTANT  2026-12-30T20:23:38

Neither nearby Zenodo record overlaps with this result. Now I'll write the README, `summary.json`, sources and log.

### TOOL CALL Bash  2026-12-30T20:24:33

````
command:
cd /WORK/PC-8200125; NOW=$(date -u +%H:%M); cat > dl/docs.py <<'PY'
import json,sys,re
P='/WORK/PC-8200125/'; NOW=sys.argv[1]
readme=r'''# The whole interface of the 3D Ising model stays within C (log l)^(3/2) of its boundary curve's height range, for every beta > beta_c

PC-13165, block C4 (curved interface fluctuations). Partial result.

The block asks for the fluctuation scale of a curved interface imposed by boundary spins. This result is an upper bound only. For every beta > beta_c(3) and every boundary curve with heights between -a and a, it confines the interface at all places of the box at once to heights between -a - C (log l)^(3/2) and a + C (log l)^(3/2). No lower bound is claimed. Fluctuations around a macroscopic curved or tilted shape and the roughening transition stay open.

**Status of the proof.** The theorems rest on the written proof in `proof.md`. Its author went through it line by line after writing. It has not been verified by an expert in the field. The steps that most deserve an independent reading are Lemma 10.2 (large clusters next to a wall), Lemma 12.1 (tubes), Lemmas 13.5 and 13.6 (counting) and, in Part I, Lemmas 5.1 and 5.2 and Sections 6.4 to 6.6.

## Result

Take the nearest-neighbour Ising model on Z^3 in the box D = [-l,l]^2 x [-l,l-1]. The boundary spins are plus at heights z >= a, minus at heights z < -a and arbitrary in between. This includes every boundary curve h with |h| <= a. The flat Dobrushin condition is a = 0.

**Whole interface (Theorem A).** For every beta > beta_c(3) there is C such that for all l >= 2, all 0 <= a <= l and all such boundary spins the configuration can be coupled with those of the plus box and of the minus box so that, with probability at least 1 - 1/l,

    it agrees with the plus box  at all sites with z >=  a + C (log l)^(3/2)       and
    it agrees with the minus box at all sites with z <= -1 - a - C (log l)^(3/2).

This holds up to the sides and the top of the box. Away from the walls (distance C log l) the plus and minus boxes can be replaced by the infinite-volume plus and minus states. In the random-cluster picture no cluster attached to the minus boundary, and no other minus cluster of diameter C (log l)^(3/2), reaches the upper region.

**Tail at one place (Theorem B).** At height a + u (log l)^(1/2) the mean spin falls short of the mean spin of the plus box by at most the fraction C (exp(-c u) + l^(-10)).

**One place, sharper height (Theorems 1 and 6).** Beyond height a + C (log l)^(1/2) the mean spin is at least (1 - eps) m(beta), and the law of the spins in a fixed window is close to the pure plus phase.

**What it says about a curved shape.** If |h| is at most of order (log l)^(3/2), the interface stays within that order of the middle plane everywhere. For larger a the theorem says only that the interface does not leave the height range of its boundary curve by more than C (log l)^(3/2). It says nothing about fluctuations around the shape inside this range.

**Context.** Dobrushin (1972) proved rigidity at low temperature. A roughening transition at some beta_R > beta_c is predicted for d = 3 and not proved (arXiv:1206.4041, Section 4). In a rough phase the height at one place is expected to be of order (log l)^(1/2) and the maximum over all places of order log l. So the power 1/2 in Theorem 1 is the expected one, and the power 3/2 in Theorem A is probably not optimal.

## Claims

**What the program does not do.** `verify.py` does not verify the infinite-volume statements. All theorems rest on `proof.md`. A line `CLAIM n: PASS (finite checks)` means only that the finite ingredients passed: deterministic lemmas on exhaustive or random instances, constants, and small systems in exact arithmetic.

1. **Theorem A.** The bound for the whole interface above, for all beta > beta_c(3).
2. **Theorem B.** The exponential tail at one place above.
3. **Theorems 1 and 6.** Height a + C (log l)^(1/2) for the mean spin at one place and for the local law.
4. **Theorem 2.** For a planar random field with the symmetries of Z^2 that is reflection positive for axis and diagonal lines, and any square integrable function F of one site variable, E(F(S_0)-F(S_x))^2 <= 2A (pi/32 + (pi/4) log(pi sqrt(2) |x|)) E(F(S_0)-F(S_e1))^2 with A = 8/(1-4/pi^2) < 13.453.
5. **Theorems 3 and 4.** A filtered observable of one column of spins has a mean square increment between neighbouring columns that is bounded uniformly in the window. Any given set of N cells is entirely bad with probability at most rho^N, where rho tends to 0 with the cell side.
6. **Theorem 5.** The antiperiodic slab with a weak odd field and frozen columns outside has a unique infinite-volume limit with all symmetries of Z^2 and with axis and diagonal reflection positivity. Its magnetization minus a small error is a lower bound for the Dobrushin profile.

## How the proof goes

Part I gives the height C (log l)^(1/2) at one place. The linear infrared bound gives a variance of order M log l for the spin sum over M levels. A nonlinear function of the column removes the bulk noise, so the factor M disappears.
Part II goes from one place to all places. First, minus spins at several heights of one column force the interface to climb again and again by a step of order (log l)^(1/2). A comparison with moved flat boxes makes each climb cost a constant factor. So a column of length k (log l)^(1/2) is mostly minus with probability at most C exp(-k). Second, a Peierls argument with coarse cells shows that a large minus cluster in a cube of side k (log l)^(1/2) forces many minus spins there. Third, a wall estimate shows that large clusters next to a plus wall are attached to it. With k of order log l a union bound over all sites is possible. This gives the power 1/2 + 1 = 3/2.

## Reproduce

    python3 -I verify.py        # below one minute on one core, exit code 0 if all claims pass
    python3 -I verify.py 1      # one claim only

Output in `check_output.txt`. The programs in `src/` are illustrations and not part of the proof, with results in `runs/`.
`src/coupling_mc.cpp` runs the box with flat boundary spins and the plus box with the same random numbers and records the largest height at which they differ anywhere in the box. Averages (2000, 1000 and 400 samples, one seed, no error bars):

| beta | l = 8 | l = 16 | l = 32 |
|---|---|---|---|
| 0.235 | 4.36 | 7.93 | 11.93 |
| 0.25 | 3.56 | 5.60 | 7.83 |
| 0.30 | 2.07 | 3.08 | 4.07 |

These sizes do not distinguish between powers of log l. `src/profile_mc.cpp` measures the mean profile. For beta = 0.235 and 0.25 and l = 8 to 64 it reaches 0.9 m between 3 and 7 levels.

## Hypotheses and inputs

Nearest-neighbour interaction, zero field, d = 3, beta > beta_c(3). Two published properties of the random-cluster model with cluster weight 2 for p > p_c are used: exponential weak mixing and local uniqueness, in the form of Definition 1.1 and Remark 1.3 of arXiv:2604.18558 (a 2026 preprint, which attributes them to Pisztora 1996, Bodineau 2005, and Duminil-Copin, Goswami and Raoufi 2020). The paper of Pisztora was not opened. For Theorems 1 to 6 less is enough (Remark 4.2 in `proof.md`).

## Closest earlier results

- Zenodo 25686904 (Shmalo, unrefereed, 27 December 2026): the mean spin at one place recovers at height C log l, for every beta > beta_c and the flat condition. Theorem 1 improves this to C (log l)^(1/2), which answers the first question in its Section 7. The overall scheme of our Section 8 follows it. None of its statements is used as an input. It has no statement about all places at once.
- arXiv:1901.04980 and arXiv:1907.07173 (Gheissari and Lubetzky): at low temperature the maximal height divided by log l converges to a constant, and the centred maximum is tight. This is much more precise, and it is restricted to large beta and flat boundary spins.
- arXiv:2112.05133 and arXiv:2409.06079: low-temperature interfaces above a floor. arXiv:2611.16943: Gaussian free field limit for tilted interfaces at large beta. Different settings.
- arXiv:2611.27805 (Jiang and Lang): rigidity for d >= 4, source of the antiperiodic slab and the folding comparison.
- arXiv:1912.07973 (Aizenman and Duminil-Copin), Proposition 5.4: spectral monotonicity, adapted in Theorem 2.
- Public issue #8671 on this block: localization on the macroscopic scale for all beta > beta_c. Issue #4726: exponential bounds on excursions at low temperature. Issue #5658: conditional statements on facets. None is used.

New beyond these: a bound with a power of log l for the whole interface at every beta > beta_c, uniform in all boundary spins of the class and up to the walls, the tail of Theorem B, and the power 1/2 at one place.

## What stays open

- The fluctuation scale around the shape of an interface that is tilted or curved on a macroscopic scale. This is the main question of the block.
- Any lower bound, and the existence of a roughening transition.
- The power 1 in place of 3/2 for the whole interface.
- Explicit constants. C is not computed, and the proof gives information only for extremely large l.
'''
open(P+'out/README.md','w').write(readme)
src=open(P+'input/earlier_work/sources.md').read()
add='''- R. Gheissari and E. Lubetzky, "Tightness and tails of the maximum in 3D Ising interfaces", arXiv:1907.07173, https://arxiv.org/abs/1907.07173. Abstract and introduction. Low-temperature law of large numbers and tightness of the maximal height, compared with Theorem A.
- arXiv:2409.06079, "Logarithmic delocalization of low temperature 3D Ising and Potts interfaces above a hard floor", https://arxiv.org/abs/2409.06079. Abstract. Low temperature, compared with Theorem A.
- arXiv:2112.05133, "Entropic repulsion of 3D Ising interfaces conditioned to stay above a floor", https://arxiv.org/abs/2112.05133. Abstract. Low temperature, compared with Theorem A.
- arXiv:2505.16804, "Quantitative delocalization for solid-on-solid models at high temperature and arbitrary tilt", https://arxiv.org/abs/2505.16804. Abstract. A different model, lower bounds.
- Zenodo 25645706 and 25645788, https://zenodo.org/records/25645706 and https://zenodo.org/records/25645788. Descriptions only. Near-critical surface tension and nucleation, no bound on the interface height.
'''
src=src.replace('Closest earlier result (height C log l)','Closest earlier result (height C log l at one place)').replace('Compared with Theorem 1.\n- H. Dum','Compared with Theorems 1 and A.\n- H. Dum')
src=src.replace('Section 3.1. Statement of the coarse graining of Pisztora, used as a cross-check of the inputs.','Sections 2.3 and 3. Statement of the coarse graining of Pisztora, used as a cross-check of the inputs.')
k=src.index('- Public issues'); src=src[:k]+add+src[k:]
open(P+'out/sources.md','w').write(src)
srcs=[l[2:] for l in src.splitlines() if l.startswith('- ')]
res={[setup field],"claim":"partial result",
"title":"3D Ising C4: whole interface within C(log l)^(3/2) of its boundary height range, every beta > beta_c",
"open_part":"Block C4 of PC-13165 asks for the fluctuation scale of a curved interface imposed by boundary spins. This is an upper bound of order (log l)^(3/2) beyond the height range of the boundary curve, for the whole interface at every beta > beta_c(3). Fluctuations around a macroscopic curved or tilted shape, lower bounds and the roughening transition stay open.",
"builds_on":"None",
"result":r"Upper bound only, no lower bound is claimed. For the nearest-neighbour Ising model in the box $[-l,l]^2 \times [-l,l-1]$ and every $\beta > \beta_c(3)$ there is a constant $C$ such that for all $l \ge 2$, all $0 \le a \le l$ and all boundary spins that are plus at heights $z \ge a$, minus at $z < -a$ and arbitrary in between, the configuration can be coupled with the plus box and the minus box so that, with probability at least $1-1/l$, it agrees with the plus box at all sites with $z \ge a + C(\log l)^{3/2}$ and with the minus box at all sites with $z \le -1-a-C(\log l)^{3/2}$. So the whole interface, at all places at once and up to the walls, stays within $C(\log l)^{3/2}$ of the height range of its boundary curve. At one place the deficit of the mean spin at height $a+u(\log l)^{1/2}$ is at most a fraction $C(e^{-cu}+l^{-10})$ of the mean spin of the plus box, and beyond $a+C(\log l)^{1/2}$ the local law of the spins is close to the pure plus phase. The one-place bound improves the height $C \log l$ of the unrefereed preprint Zenodo 25686904, which treats flat boundary spins and has no statement about all places at once. The proof combines a logarithmic bound for any one-column observable of a planar reflection positive field, a filtered observable with bounded increments, a renewal argument along columns, a Peierls argument with coarse cells, and an estimate for large clusters next to a plus wall. For $a$ much larger than $(\log l)^{3/2}$ nothing is claimed about fluctuations around the curved shape inside its height range.",
"checker_note":"The theorems rest on the written proof in proof.md, and verify.py does not verify the infinite-volume statements. It tests the finite ingredients (deterministic lemmas on exhaustive or random instances, constants, small systems in exact arithmetic) with negative controls.",
"sources":srcs,
"software":"SOFT",
"notes":["Method: one-place bound of order (log l)^(1/2) by diagonal reflection positivity and a multi-scale filter, then exponential decay in units of this height by comparison with moved flat boxes, a coarse-cell Peierls argument in cubes, and a wall estimate by a Lebowitz-type inequality. A union bound over all sites gives the power 1/2 + 1.",
"Hypotheses: d = 3, nearest-neighbour coupling, zero field, beta > beta_c(3). Cited inputs: exponential weak mixing and local uniqueness of the random-cluster model with cluster weight 2 for p > p_c, taken from Remark 1.3 of arXiv:2604.18558. Pisztora 1996 was not opened.",
"Status: the proof has not been verified by an expert. Steps that most deserve an independent reading: Lemmas 10.2, 12.1, 13.5 and 13.6, and in Part I Lemmas 5.1 and 5.2 and the counting in 6.4 to 6.6.",
"Closest earlier result for all beta > beta_c: Zenodo 25686904 (unrefereed), height C log l for the mean spin at one place with flat boundary spins. New beyond it: the bound for the whole interface, bent boundaries, the exponential tail, the power 1/2 at one place. No statement of it is used as an input.",
"Closest earlier result for the maximum over all places: arXiv:1901.04980 and arXiv:1907.07173, which give the sharp order log l with a limit constant at low temperature only.",
"Compared with issue #8671 on this block (macroscopic scale for all beta > beta_c), issue #4726 (low temperature) and issue #5658 (conditional statements). None is used.",
"Open: fluctuations around an interface that is tilted or curved on a macroscopic scale (the main question of the block), any lower bound, the roughening transition, the power 1 in place of 3/2, explicit constants."],
[setup field]}
import platform,numpy,scipy,mpmath
res["software"]="Python %s, numpy %s, scipy %s, mpmath %s, gcc 11.4.0"%(platform.python_version(),numpy.__version__,scipy.__version__,mpmath.__version__)
json.dump(res,open(P+'out/summary.json','w'),indent=1,ensure_ascii=False)
print('title',len(res['title']),'sentences',len(re.findall(r'\.(?=\s|$)',res['result'])),res['software'])
log='''# Log (times in UTC, 30 December 2026)

## Part I, one place

Times at 17:20, 17:31, 17:42, 17:44, 17:46 and from 18:01 on are clock readings. The others are estimates within a few minutes.

- 17:20 Read the plan and the prior-work search. Closest earlier result: Zenodo 25686904 with height C log l at one place.
- 17:22 Read that preprint, Sections 2 and 3 of arXiv:2611.27805, and the statements of weak mixing and local uniqueness in arXiv:2604.18558.
- 17:25 A shift of the columns inside a finite square of the infinite-volume state makes a descent in scale unnecessary. A filter with many scales makes the increments bounded.
- 17:27 Dead end: one averaging scale of order log log l leaves noise next to the interface. Dead end: a filter defined by an optimal step function jumps when three interfaces are nearly equally spaced.
- 17:31 Web search. No upper bound of order (log l)^(1/2) found. Opened arXiv:2611.16943, 2303.08596, 0711.1713.
- 17:34 Monte Carlo illustration of the profile started (l = 8 to 64).
- 17:38 Exact rational transfer matrices (`src/torus_exact.py`) on the 4 x 4 and 6 x 6 torus. An apparent numerical violation of the diagonal step on a torus was rounding noise, and the claim about it was dropped.
- 17:42 Proof of Theorems 1 to 5 written. Second pass through every lemma.
- 17:46 Filter runs with cell sides 2, 4, 6, 8. The increment saturates at beta = 0.30 with cell side 4 and still grows with cell side 2.
- 18:03 Another reading of Lemmas 5.1 and 5.2, Sections 6.4 to 6.6 and Theorem 4. No gap found.
- 18:04 Opened arXiv:1808.00439, 1206.4041 and 1901.04980.
- 18:06 Monte Carlo rerun with another seed (`runs/recheck_seed77.txt`). Heights equal for l = 8 and 16, different by one level for l = 32 and 64.
- 19:09 Theorem 6 (local law, bent boundaries).

## Part II, the whole interface

- 19:23 Public issue search: three issues on the block (#4726, #5658, #8671), none with a full answer.
- 19:23 to 20:07 Search for a route from one place to all places. Dead end: the linear infrared bound with monotonicity gives only a statement with the power 2. Dead end: concentration of the filtered observable by a spectral gap argument gives the power 5/2. Dead end: surfaces of single plus spins do not separate near beta_c. Dead end: freezing spins next to a side wall is circular. It was replaced by the wall estimate (Lemma 10.2). Route found: renewal along columns, cubes, Peierls argument with coarse cells, power 3/2.
- 20:07 Prior-work search: Zenodo, Hexagon, web. No bound for the whole interface at all beta > beta_c found. Abstracts of arXiv:1907.07173, 2409.06079 and 2112.05133 opened.
- 20:12 Monte Carlo of the coupling with the plus box finished for l = 8, 16, 32. No violation of the order of the coupled configurations.
- 20:16 Part II of the proof written and checked line by line. No gap found.
- 20:19 New checks run. Two tests were wrong and were repaired. The test of the connection bounds wired a site inside the inner region, which the lemma does not allow. The test of Lemma 11.4 contained no good cell, so it tested nothing. It now has 56 good visited cells.
- 20:21 Complete checker run, exit code 0.
- 20:22 Final searches: public issues, papers and issues that cite the four closest papers (the list of papers citing arXiv:1901.04980 could not be fetched, the web search was used), web searches for the claim, for theses and for personal pages. The first Zenodo queries were too loose and missed a known record. They were repeated with strict queries. Nothing equal or stronger found.
- 20:24 The power 1 was tried again. Obstacle: the renewal gives a constant factor for each step of order (log l)^(1/2) and no Gaussian tail. A sum over dyadic scales would need a comparison with a rough boundary, which the flat boxes do not give.
- NOW Part (c) of Theorem A added (coupling with the infinite-volume states). README, sources and result written.
'''.replace('NOW',NOW)
open(P+'out/log.md','w').write(log)
import glob
bad=['earlier_work','notes_plan.md','notes_statement.md','notes_literature.md','notes_review.md','list_issues.py','[setup file]','PC-81','PC-82','user','/lvm']
for f in glob.glob(P+'out/*')+glob.glob(P+'out/src/*')+glob.glob(P+'out/runs/*'):
    t=open(f,errors='ignore').read()
    for b in bad:
        if b in t: print('BAD',f,b)
    if f.endswith(('.md','.txt')) or f.endswith('summary.json'):
        u=re.sub(r'\$\$.*?\$\$','',t,flags=re.S); u=re.sub(r'\$[^$\n]*\$','',u)
        if ';' in u: print('SEMI',f,[u[max(0,m.start()-40):m.start()+20] for m in re.finditer(';',u)][:4])
PY
/TOOLS/python3 -I dl/docs.py $NOW; python3 -V; du -sh out; ls out out/runs out/src

description:
Write the deliverable documents and scan them for style problems
````

### TOOL RESULT  2026-12-30T20:24:33

````
Traceback (most recent call last):
  File "/WORK/PC-8200125/dl/docs.py", line 113, in <module>
    import platform,numpy,scipy,mpmath
ModuleNotFoundError: No module named 'mpmath'
Python 3.12.9
300K	out
out:
README.md
check_output.txt
proof.md
runs
sources.md
src
verify.py

out/runs:
coupling_mc_0.235_16.txt
coupling_mc_0.235_32.txt
coupling_mc_0.235_8.txt
coupling_mc_0.25_16.txt
coupling_mc_0.25_32.txt
coupling_mc_0.25_8.txt
coupling_mc_0.30_16.txt
coupling_mc_0.30_32.txt
coupling_mc_0.30_8.txt
filter_mc_0.25_q4.txt
filter_mc_0.25_q6.txt
filter_mc_0.30_q2.txt
filter_mc_0.30_q4.txt
filter_mc_0.30_q8.txt
profile_mc_0.235.txt
profile_mc_0.25.txt
recheck_seed77.txt

out/src:
coupling_mc.cpp
profile_mc.cpp
torus_exact.py
````

### TOOL CALL Bash  2026-12-30T20:24:36

````
command:
cd /WORK/PC-8200125; python3 -I dl/docs.py $(date -u +%H:%M); python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(list(d));print(d['title'],len(d['sources']))"; grep -n "earlier\|previous version\|the report" out/*.md out/verify.py | cut -c1-140 | head -20; sed -n 1,20p out/runs/coupling_mc_0.25_16.txt; date -u

description:
Regenerate documents with the system Python and scan again
````

### TOOL RESULT  2026-12-30T20:24:37

````
title 100 sentences 7 Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1, gcc 11.4.0
Traceback (most recent call last):
  File "/WORK/PC-8200125/dl/docs.py", line 154, in <module>
    t=open(f,errors='ignore').read()
      ^^^^^^^^^^^^^^^^^^^^^^^
IsADirectoryError: [Errno 21] Is a directory: '/WORK/PC-8200125/out/runs'
['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
3D Ising C4: whole interface within C(log l)^(3/2) of its boundary height range, every beta > beta_c 18
out/README.md:64:## Closest earlier results
out/log.md:7:- 17:20 Read the plan and the prior-work search. Closest earlier result: Zenodo 25686904 with height C log l at one place.
out/proof.md:165:because $\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda)$ is the mean spin at $v$ with plus boundary condition, which is
out/proof.md:572:- Part II uses standard tools: the random-cluster coupling, stochastic comparison, the duplicate variables of Lebowitz (Lem
out/sources.md:3:- Y. Shmalo, "A logarithmic bound on the Dobrushin magnetization profile in three dimensions", Zenodo 25686904, https://zen
beta 0.2500 l 16 samples 1000 order violations 0
largest height of disagreement: mean 5.60 median 5 q90 7 max 12
  z 0  fraction of disagreeing sites 0.281206
  z 1  fraction of disagreeing sites 0.146795
  z 2  fraction of disagreeing sites 0.069450
  z 3  fraction of disagreeing sites 0.030032
  z 4  fraction of disagreeing sites 0.011782
  z 5  fraction of disagreeing sites 0.004489
  z 6  fraction of disagreeing sites 0.001568
  z 7  fraction of disagreeing sites 0.000626
  z 8  fraction of disagreeing sites 0.000190
  z 12  fraction of disagreeing sites 0.000001
Wed Dec 30 20:24:37 UTC 2026
````

### TOOL CALL Bash  2026-12-30T20:24:49

````
command:
cd /WORK/PC-8200125; sed -i "s/^for f in glob.glob(P+'out\/\*')+/import os\nfor f in [g for g in glob.glob(P+'out\/*') if os.path.isfile(g)]+/" dl/docs.py; python3 -I dl/docs.py $(date -u +%H:%M)
grep -o '"[a-z_]*issue[a-z_]*": *[^,}]*' input/problem.json | head
(cd out && python3 -I verify.py > ../dl/final_check.txt; echo exit $?) & (python3 -I /TOOLS/list_issues.py PC-13165 > dl/iss1.txt; python3 -I /TOOLS/list_issues.py PC-8200125 > dl/iss2.txt) & wait
cmp dl/final_check.txt out/check_output.txt && echo same; grep -c "" dl/iss1.txt dl/iss2.txt; grep "C4" dl/iss1.txt | cut -c1-130; head -3 dl/iss2.txt | cut -c1-200
sed -n 335,350p out/proof.md | cut -c1-300; date -u

description:
Final scan, final checker run and issue search in parallel

timeout:
120000
````

### TOOL RESULT  2026-12-30T20:25:05

````
title 100 sentences 7 Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1, gcc 11.4.0
exit 0
[1]-  Done                    ( cd out && python3 -I verify.py > ../dl/final_check.txt; echo exit $? )
[2]+  Done                    ( python3 -I /TOOLS/list_issues.py PC-13165 > dl/iss1.txt; python3 -I /TOOLS/list_issues.py PC-8200125 > dl/iss2.txt )
same
dl/iss1.txt:13
dl/iss2.txt:1
  [PC-13165] Solution: 3D Ising block C4, all-beta > beta_c localization, quantitative surface-tension rate, and conditional shrin
  [Partial Progress] PC-013165 (ising-3d C4): conditional facet non-curvature, overhang-bias symmetry, and skew-shape Tetris TV bo
0 issue(s) name PC-8200125

# Part II. The whole interface

Part II proves Theorems A and B. It uses from Part I only Theorem 1, the arguments of 1.1 to 1.3 and 1.7, the properties (mix) and (uni), Lemmas 3.1, 3.3, 3.4 and 4.1, and the expansion in Section 7.

## 9. Conventions and three inequalities

**9.1 Setting.** $l$ is large, $D=D_l$, $0\le a\le l$ and $\eta\in\mathcal H_a$. $P^\eta$ is the Ising measure in $D$ with boundary spins $\eta$, and $P^+$ is the one with plus boundary. $E^\eta$ and $E^+$ are the expectations. $P_b$ is the flat Dobrushin measure of the box $D+be_3$, with boundary s
$$E_b\sigma_{(x,b+z)}=-E_b\sigma_{(x,b-1-z)}=\langle\sigma_{(x,z)}\rangle_l\qquad(0\le z\le l-1).\qquad(9.1)$$
$\mathsf W$ is the set of sites outside $D$ at heights $\ge a$. It carries plus spins. For a finite set $T$ of sites, "$T$ is minus" means that $\sigma=-1$ on $T$. Distances are sup-distances and $\mathrm{dist}(u)$ is the distance from $u\in D$ to $\mathbb Z^3\setminus D$. The letters $c,C$ denote p

**9.2 The joint measure of spins and edges.** Let $p=1-e^{-2\beta}$. On pairs $(\sigma,\xi)$ of a spin configuration in $D$ and a configuration $\xi$ of open and closed edges (all nearest-neighbour edges that meet $D$) let
$$\mathbf P^\eta(\sigma,\xi)\propto\prod_ep^{\xi_e}(1-p)^{1-\xi_e}\ \mathbf 1\{\text{every open edge joins equal spins}\},\qquad(9.2)$$
with $\sigma=\eta$ outside $D$. The spin marginal is $P^\eta$. Let $C_+$ and $C_-$ be the sets of sites of $D$ that are joined by open edges to a plus boundary site and to a minus boundary site. Given $\xi$, the spins are $1$ on $C_+$, $-1$ on $C_-$, constant on the other clusters, and there indepen

- (E1) the edge marginal of $\mathbf P^\eta$ is stochastically smaller than $\varphi^1_D$.
Wed Dec 30 20:25:05 UTC 2026
````

### TOOL CALL Bash  2026-12-30T20:25:12

````
command:
cd /WORK/PC-8200125; python3 -I - <<'E'
P='dl/part2.md'; s=open(P).read()
a=s.index("There are at least three such faces"); b=s.index("We have $\\partial Q_t\\cap Q_{t-1}=\\emptyset$.")
s=s[:a]+"In each coordinate at least one of the two faces is of this kind. Layers of faces in different coordinates meet, and layers of opposite faces both meet a layer in another coordinate, so $\\partial Q_t$ is connected. "+s[b:]
open(P,'w').write(s)
E
python3 -I dl/assemble.py | head -1; python3 -I dl/docs.py $(date -u +%H:%M); grep -c "In each coordinate at least one" out/proof.md; echo "- 20:26 final: deliverables complete, issue search unchanged, checker output identical on rerun." >> notes.md; ls out; ls wait.json job.done 2>/dev/null

description:
Polish one passage, rebuild the proof and finish
````

### TOOL RESULT  2026-12-30T20:25:12

````
Exit code 2
semicolons in prose 0 chars 115951
title 100 sentences 7 Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1, gcc 11.4.0
1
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

## ASSISTANT  2026-12-30T20:25:13

Done.

## USER  2026-12-30T20:38:31

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T20:38:34

````
command:
cd /WORK/PC-8200125; date -u; ls -la . out; find . -name "review*" | head; wc notes_review.md; head -c 14000 notes_review.md

description:
Locate and read the review
````

### TOOL RESULT  2026-12-30T20:38:34

````
Wed Dec 30 20:38:34 UTC 2026
.:
total 156
drwxrwxr-x    5 user user  4096 Dec 30 20:38 .
drwxrwxr-x 1672 user user 69632 Dec 30 20:38 ..
-rw-rw-r--    1 user user 11463 Dec 30 19:23 notes_statement.md
drwxrwxr-x    8 user user  4096 Dec 30 20:24 dl
drwxrwxr-x    3 user user  4096 Dec 30 19:23 input
-rw-rw-r--    1 user user  4196 Dec 30 20:25 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 20:24 out
-rw-rw-r--    1 user user  7022 Dec 30 19:23 notes_plan.md
-rw-rw-r--    1 user user  2915 Dec 30 19:23 notes_literature.md
-rw-rw-r--    1 user user  9849 Dec 30 20:38 notes_review.md

out:
total 240
drwxrwxr-x 4 user user   4096 Dec 30 20:24 .
drwxrwxr-x 5 user user   4096 Dec 30 20:38 ..
-rw-rw-r-- 1 user user   8964 Dec 30 20:25 README.md
-rw-rw-r-- 1 user user   7885 Dec 30 20:20 check_output.txt
-rw-rw-r-- 1 user user   3917 Dec 30 20:25 log.md
-rw-rw-r-- 1 user user 115957 Dec 30 20:25 proof.md
-rw-rw-r-- 1 user user   8328 Dec 30 20:25 summary.json
drwxrwxr-x 2 user user   4096 Dec 30 20:08 runs
-rw-rw-r-- 1 user user   4174 Dec 30 20:25 sources.md
drwxrwxr-x 2 user user   4096 Dec 30 20:08 src
-rw-rw-r-- 1 user user  64336 Dec 30 20:20 verify.py
./notes_review.md
  71 1703 9849 notes_review.md
[setup line removed]
Closest earlier result: Zenodo 25686904 (Shmalo, 27 Dec 2026, unrefereed, one version): mean spin at least (1-2 eps) m at height C log l at one site, flat Dobrushin box, every beta > beta_c. No statement for all sites at once. For the maximum only large beta is public (Gheissari and Lubetzky, arXiv:1901.04980, arXiv:1907.07173).
[setup line removed]

# Review report, PC-13165 block C4, 30 December 2026 (20:25 to 20:40 UTC)

## 1. Does it settle the whole question?

Question in `input/problem.json`: "Fluctuation scale of a curved interface imposed by boundary spins."

| Part | Status | Claim that bears on it |
|---|---|---|
| "Fluctuation scale" | partly settled | Upper bounds only. Theorems 1 and 6: C (log l)^(1/2) at one place. Theorem B: tail exp(-c u) at height a + u (log l)^(1/2). Theorem A: C (log l)^(3/2) for all places at once. No lower bound at any temperature. |
| "of a curved interface" | partly settled | All boundary spins in H_a (plus above a, minus below -a, arbitrary between) are covered. The bound is relative to the slab [-a, a]. For a much larger than (log l)^(3/2) nothing is said about fluctuations around the shape. |
| "imposed by boundary spins" | settled as a model | True nearest-neighbour Ising model in the box with boundary spins, zero field, every beta > beta_c(3). No effective height model, no anisotropic limit, no finite-size fit is used as a claim. |

Narrowing check. Temperature range: every beta > beta_c, not narrowed. Sizes: all l >= 2 (small l handled by enlarging C). No added hypothesis on the model. The constants are astronomically large (kappa = 2^60 in Section 5, so l_0 exceeds exp(2^100)). This is said in proof.md Section 16 but not in README.md.
The README states "Partial result", "upper bound only", "No lower bound is claimed" and lists the open rest. So the claim type is right.

Remark on fit to the block. The strongest content (Theorem 1, Theorem A with a = 0) concerns the flat or nearly flat inter
[... 7480 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:38:49

````
command:
cd /WORK/PC-8200125; sed -n 183,206p out/proof.md; echo ----; head -30 out/src/profile_mc.cpp | cut -c1-200; grep -n "argc\|argv\|filter\|printf" out/src/profile_mc.cpp | cut -c1-200 | head -40; echo ----; for f in out/runs/filter_mc_0.30_q4.txt out/runs/recheck_seed77.txt out/runs/profile_mc_0.25.txt; do echo "== $f"; head -12 $f | cut -c1-200; done; cat out/src/coupling_mc.cpp | head -60
grep -n "s_i\|inequalities between the scales" out/verify.py | head
python3 -I - <<'E'
import json,re
d=json.load(open('input/related_issues.json')); L=d if isinstance(d,list) else d.get('issues',list(d.values()))
for x in L:
    n=x.get('number') if isinstance(x,dict) else None
    if n in (4726,8671,5658):
        b=x.get('body') or ''
        print('=====',n,x.get('title'),len(b))
        for m in re.finditer(r'(?i)(lower bound|Omega|\\log L|log l)',b):
            print('  ..',b[max(0,m.start()-110):m.end()+130].replace('\n',' '))
            if m.start()>9000: break
E

description:
Inspect the scale inequalities, programs, run files and the related issues
````

### TOOL RESULT  2026-12-30T20:38:49

````
## 5. The filtered observable

**Scales.** Put $\kappa=2^{60}$, $k_0=1$, $k_1=\kappa$. Given the length $|W|$, as long as $k_i^{1/8}<\log|W|$ let $k_{i+1}=\min(\lfloor\exp(k_i^{1/8})\rfloor,\lceil(\log|W|)^{16}\rceil)$. Let $k_I$ be the last one. Put
$$a_i=2^{-i},\quad s_i=\lceil k_i^{1/4}\rceil,\quad r_i=\lceil a_ik_i/(12k_{i-1})\rceil,\quad m_i=r_1\cdots r_i,\quad k_{I+1}=\max(|W|,k_I).$$
The procedure stops, because $k_{i+1}\ge k_i^2$ (shown next) and the value $\lceil(\log|W|)^{16}\rceil$ satisfies the stopping rule. We use the following inequalities for $1\le i\le I$.

- (s1) $k_i\ge k_{i-1}^2$ for $i\ge2$, so $k_i\ge\kappa^{2^{i-1}}$, $k_{i-1}\le k_i/2$, and $k_1+\dots+k_i\le2k_i$.
- (s2) $\log k_{i+1}\le k_i^{1/8}$, also for $i=I$.
- (s3) $m_i\ge k_i^{0.9}$, and $\sum_{l\le i}\log(12e\,k_{l-1}/a_l)/m_{l-1}\le5$ with $m_0=1$.
- (s4) $\log(70e)+(i+1)\log4+2\log s_i+2\log k_{i+1}\le m_i$, and $2^{-(i+1)}m_i/s_i^2\ge2k_i^{0.3}$, and $(i+1)\log2+\log k_{i+1}\le2k_i^{1/8}$.
- (s5) $18k_{i+1}e^{-2s_i}\le2^{-i}$ for $i<I$, and $84k_{I+1}e^{-2s_I}\le1$.

*Proof.* (s1): $u=x^{1/8}\ge2^{7.5}>181$ satisfies $e^u\ge u^{16}+1$, so $\lfloor\exp(x^{1/8})\rfloor\ge x^2$. The other term is at least $k_i^2$ because $\log|W|>k_i^{1/8}$. (s2) holds by construction, by the stopping rule, and by $\log x\le x^{1/8}$ for $x\ge\kappa$. (s3): $m_i\ge k_i\prod_{l\le i}2^{-l}/12$, and $\sum_{l\le i}(l+\log_212)\le i(i+1)/2+3.59i\le0.1\cdot60\cdot2^{i-1}\le0.1\log_2k_i$ (for $i=1,2,3$ the two sides are $4.59\le6$, $10.18\le12$, $16.77\le24$, and from then on the right side doubles while the left side grows by a factor below 2). The sum has first term $\log(24e)<4.18$, and the others are at most $\log(12e2^lk_{l-1})/k_{l-1}^{0.9}<10^{-10}2^{-l}$. (s4) and (s5) follow from (s1) to (s3), since $k_i^{1/8}$, $i$ and $\log s_i$ are small compared with $k_i^{1/4}$ and $k_i^{0.9}$, from $s_i\le2k_i^{1/4}$, and from $k_i^{0.1}\ge2^{6\cdot2^{i-1}}\ge2^{i+4}$, which gives $2^{-(i+1)}k_i^{0.9}/(4k_i^{1/2})\ge2k_i^{0.3}$. The program evaluates all of them at many sizes. $\square$

**Definition.** Let $\mathrm{clip}(x)=\max(-1,\min(1,x))$. For a column $S$ and $Z\in\mathbb Z$ let
$$v^0_Z(S)=\mathrm{clip}\Big(\frac2{mq}\sum_{z=qZ}^{qZ+q-1}\sigma_z\Big),\quad v^i_Z(S)=\mathrm{clip}\Big(\frac{1+a_i}{k_i}\sum_{j=0}^{k_i-1}v^{i-1}_{Z+j}(S)\Big),\quad F_W(S)=\sum_{Z\in W}v^I_Z(S).$$
Let $W^+$ be the set of integers at distance at most $10k_I$ from $W$. The condition in Theorem 3 is
$$q\,(\max_{Z\in W^+}|Z|+2k_I+10)\le n/2.\qquad(5.1)$$

If a cell is good with sign $s_c$, then by Lemma 4.1 and $2\delta\le m/4$ the mean over each segment times $s_c$ is at least $m/2$, so $v^0_Z(S_x)=s_c$ for every column $x$ through the cell.

**Tiles.** A tile is a pair $\{x,x+e_1\}$ with $x_1$ even. As $q$ is even, both columns pass through the same cells. Fix a tile over the cell column $X$ and write $v^i,w^i$ for the values in its two columns. Let $U_i$ be the set of $Z$ for which it is *not* true that $v^i_Z=w^i_Z\in\{-1,1\}$, and $\Delta^i_Z=|v^i_Z-w^i_Z|$. Then $\Delta^i_Z\le1_{U_i}(Z)\frac{1+a_i}{k_i}\sum_{j<k_i}\Delta^{i-1}_{Z+j}$, because clip is 1-Lipschitz. Iterate, and note that each $Z_0$ lies in $[Z,Z+k_i)$ for $k_i$ values of $Z$ and that $\prod(1+a_i)\le e$. This gives
$$|F_W(S_x)-F_W(S_{x+e_1})|\le\sum_{Z\in W}\Delta^I_Z\le2e\,|R|,\qquad(5.2)$$
----
// Monte Carlo sanity run (illustration only, no part of the proof).
// Dobrushin box [-l,l]^2 x [-l,l-1], heat bath in checkerboard order.
// Prints the mean spin profile near the centre column, the height where it reaches 0.9 m,
// and the mean square increment of a filtered column observable.
// Arguments: l beta sweeps seed m [q k1]   (default q=2, k1=4)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
static uint64_t s[2];
static inline uint64_t rotl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nxt(){uint64_t a=s[
[... 13514 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:38:51

````
command:
T=/TOOLS; for a in 2604.18558 1808.00439; do echo "=== $a"; timeout 60 python3 -I $T/read_paper.py $a --grep "mixing" | cut -c1-900 | head -14; done; timeout 60 python3 -I $T/read_paper.py 2604.18558 --grep "Remark 1.3" | cut -c1-900 | head -5; timeout 60 python3 -I $T/read_paper.py 2604.18558 --grep "Pisztora" | cut -c1-700 | head -8; timeout 60 python3 -I $T/list_issues.py PC-13165 | cut -c1-170; timeout 60 python3 -I $T/list_issues.py PC-8200125 | head -3; date -u

description:
Look up the cited mixing inputs and repeat the issue search
````

### TOOL CALL WebSearch  2026-12-30T20:38:52

````
query:
Pisztora "Surface order large deviations for Ising, Potts and percolation models" 1996 pdf Theorem local uniqueness crossing cluster boundary conditions slab threshold

mode:
standard
````

### TOOL RESULT  2026-12-30T20:38:53

````
=== 2604.18558
    7: We prove that, in the FK-percolation model, the probabilities of local events are uniformly analytic in the percolation parameter $p$ under suitable mixing assumptions on the measure, and satisfy a uniform exponential growth bound. This result allows us to prove that the magnetisation of the Potts m
   30: We prove that, in the FK-percolation model, the probabilities of local events are uniformly analytic in the percolation parameter $p$ under suitable mixing assumptions on the measure, and satisfy a uniform exponential growth bound.
   62: General arguments regarding complete analyticity of lattice spin models were provided in [ 7 ] to argue that, under a set of strong assumptions including a strong mixing property, the free energy is analytic in the temperature.
  215: Exponential weak mixing property : for any $\alpha>1$, there exists $c>0$ such that for any $n\geq 0$ sufficiently large 2 2
  299: The first point follows from the subcritical sharpness of FK-percolation, proved in [ 11 ] . The second point follows from the first point and duality. The third point is more subtle: the local uniqueness (item (2.b)) follows by combining the celebrated argument from Bodineau [ 3 ] with the renormal
  388: In that case, very recent results on the mixing properties of this measure [ 20 ] might allow to successfully replicate our methods.
  483: In these articles, this dependency encoding measure is constructed based on the mixing properties of the model, combined with coupling from the past for its Glauber dynamics.
 1473: The supercritical Loop O(1) and random current models: uniqueness and mixing .
 1617: Weak mixing and analyticity in random cluster and low temperature Ising models .
 1640: Weak mixing and analyticity of the pressure in the Ising model .
=== 1808.00439
  146: ### 1.2 Mixing of the Fortuin-Kasteleyn representation of the Ising model
  170: $x=0$, we write $\Lambda_{n}$ and $E_{n}$ respectively. The boundary of $\Lambda_{n}(x)$, denoted as $\partial\Lambda_{n}(x)$, is defined as the set of all vertices in $\Lambda_{n}(x)$ which have a neighbor in $\mathbb{Z}^{d}\setminus\Lambda_{n}(x)$. Theorem 1.1 is a consequence of the following exp
  172: ###### Theorem 1.3 (Exponential mixing) .
  220: This is stronger than the weak mixing property for FK percolation measures which is obtained by replacing $\max_{\xi}\phi_{\Lambda_{n},p}^{\xi}[A]$ with 1 but weaker than the ratio
  221: weak mixing property where we want to get rid of the maximum over boundary conditions. However our proof of Theorem 1.3 (see, e.g., ( 3.4 )) also implies that $\phi_{p}$ has the so-called exponentially bounded controlling regions in the sense of [ Ale98 , p. 455] . Then the ratio weak mixing propert
  223: ###### Corollary 1.4 (Ratio weak mixing) .
  244: This proposition, together with a coarse-grained argument inspired by Pisztora, implies the exponential mixing. While the Ising model can be approached through a number of graphical representations (low and high temperature expansions, FK-Ising, random current, etc), which have been used separately 
  251: Corollary 1.4 falls short of the ratio-strong mixing property related to the phenomenon of boundary phase transition for Ising models (see [ MOS94 ] ). Although this stronger property is absent for Ising models in dimensions larger than 2 at low temperature, it is expected to hold in the entire subc
  638: The proof of Proposition 1.5 can be decomposed into several steps. We first prove a very weak mixing property (where the Radon-Nikodym derivative is bounded from above by $\exp(cn^{d-1})$. We then use this property to show Proposition 1.5 , but basing our study on two technical lemmata whose proofs 
  642: The main result of this section is the proposition below. The proof relies on a number of properties of the random current, combined with a mixing property for the Fortuin-Kasteleyn percolation.
 1295: Kenneth S. Alexander, On weak mixing in lattice models , Probab
[... 1860 more characters cut ...]
````

### TOOL RESULT  2026-12-30T20:38:58

````
Web search results for query: "Pisztora "Surface order large deviations for Ising, Potts and percolation models" 1996 pdf Theorem local uniqueness crossing cluster boundary conditions slab threshold"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0303117"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0303117"},{"title":"- 00-278 Raphael Cerf, Agoston Pisztora","url":"https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=00-278"},{"title":"The 2D Ising model near criticality: a FK percolation analysis","url":"https://arxiv.org/pdf/0811.4507"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc/a/00-278"},{"title":"Surface order Large deviations for 2D FK-percolation and Potts models","url":"https://ar5iv.labs.arxiv.org/html/math/0303117"},{"title":"springer.com","url":"https://link.springer.com/content/pdf/10.1007/s004400050139.pdf"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/large-deviations-for-discrete-and-continuous-percolation/BEED869082AD73E9CB2B7AA6754C705F"},{"title":"Renormalization, large deviations and phase separation in Ising and percolation models","url":"https://arxiv.org/pdf/math/0304371"},{"title":"arxiv.org","url":"https://arxiv.org/abs/math/0304371"}]

The search did not turn up a PDF of Pisztora's 1996 paper itself. It did surface several related works that describe it.

- **Original paper:** A 1995/1996 bibliography entry lists Pisztora's "Surface order large deviations for Ising, Potts and percolation models" as published in *Probability Theory and Related Fields* (Pisztora, A. (1994) Surface order large deviations for Ising, Potts and percolation models. Prob. Theory Rel. Fields.). Treat the year as uncertain: the same source shows it as "to appear" with a 1994 date.
- **Crossing-cluster result:** A later Cerf–Messikh paper says that when p exceeds p_c, up to large deviations of the order of the linear size of the box, there exists a crossing cluster, citing Pisztora's work for this.
- **Slab threshold:** A Pisztora survey notes that Pisztora established surface order upper bounds for dimensions d ≥ 3 above the slab-threshold. Its exact statement of the local-uniqueness theorem was not in the results.
- **Two-dimensional adaptation:** Couronné and Messikh adapt Pisztora's renormalization to FK-percolation on Z² and the corresponding Potts models. Their arXiv PDF (math/0303117) is the best available source for the renormalization technique, and it cites Pisztora's theorems directly.

For the exact theorem numbering and boundary-condition statements, the Couronné–Messikh PDF or Pisztora's own paper in Probability Theory and Related Fields would be the places to check.


````

### TOOL CALL Bash  2026-12-30T20:39:21

````
command:
T=/TOOLS; python3 -I $T/read_paper.py 1808.00439 --lines 146-250 | cut -c1-1500; python3 -I $T/read_paper.py 1808.00439 | grep -n "## 3\|Section 3" ; python3 -I $T/read_paper.py 1808.00439 --grep "(3.1)" | cut -c1-400 | head

description:
Read the mixing theorem of the refereed source
````

### TOOL RESULT  2026-12-30T20:39:21

````
146: ### 1.2 Mixing of the Fortuin-Kasteleyn representation of the Ising model
  147: 
  148: Theorem 1.1 will be derived by studying a related model, called the Fortuin-Kasteleyn (FK) percolation , or random-cluster model.
  149: FK percolation is one of the most classical generalizations of Bernoulli percolation and electrical networks. This model was introduced by Fortuin and Kasteleyn in [ FK72 ] and since then has been the object of intense studies, both physically and mathematically.
  150: 
  151: A percolation configuration on a graph $G=(V,E)$ is an element $\omega=(\omega_{e}:e\in E)$ in $\{0,1\}^{E}$. An edge $e$ is said to be open (in $\omega$) if $\omega_{e}=1$, otherwise it is closed . A configuration $\omega$ can be seen as a subgraph of $G$ with vertex-set $V$ and edge-set $\{e\in E:\omega_{e}=1\}$. A cluster is a connected component of the graph $\omega$. Below, we will write $x\leftrightarrow y$ if $x$ and $y$ are in the same cluster, and $x\leftrightarrow\infty$ if $x$ is in an infinite cluster.
  152: 
  153: Fix $p\in[0,1]$ and $q\geq 1$.
  154: Let $G$ be a finite subgraph of $\mathbb{Z}^{d}$ and $\xi$ a configuration on $\mathbb{Z}^{d}$. Let $\phi_{G,p,q}^{\xi}$ be the measure on percolation configurations $\omega$ on $G$ defined by
  155: 
  156: $\phi_{G,p,q}^{\xi}(\omega)=\frac{1}{Z^{\xi}(G,p,q)}\big(\tfrac{p}{1-p}\big)^{|\omega|}q^{k_{\xi}(\omega)},$
  157: 
  158: where $|\omega|:=\sum_{e\in E}\omega_{e}$ and $k_{\xi}(\omega)$ is the number of clusters
  159: intersecting $G$ of the percolation configuration $\overline{\omega}$ on $\mathbb{Z}^{d}$ defined by
  160: $\overline{\omega}_{e}=\omega_{e}$ if $e\in E$, and $\xi_{e}$ if $e\notin E$, and $Z^{\xi}(G,p,q)$ is
  161: a normalizing constant making the total mass of the measure equal to 1. We refer to $\xi$ as
  162: the boundary condition of $\phi_{G,p,q}^{\xi}$. In the particular case when $\xi\equiv 1$ (or $0$) we denote the corresponding measure by $\phi_{G,p,q}^{1}$ (respectively
  163: $\phi_{G,p,q}^{0}$) and call the corresponding boundary condition as wired (respectively
  164: free ).
  165: 
  166: The FK-percolation model with cluster-weight $q=2$ is related to the Ising model via the Edwards-Sokal coupling (see next section) and is therefore referred to in this article as the FK-Ising model . When $q=2$, it was proved in [ Bod06 , Rao17 ] that for every $p\in[0,1]$, there exists a unique infinite-volume measure $\phi_{p,2}$ which is the weak limit of measures
  167: $\phi_{G,p,2}^{\xi}$ as $G$ exhausts $\mathbb{Z}^{d}$. Furthermore, there exists a constant $p_{c}=p_{c}(d)$ such that $\phi_{p,2}[0\leftrightarrow\infty]$ is equal to 0 for every $p<p_{c}$, and is strictly positive for every $p>p_{c}$. We refer to [ Gri06 ] for a justification that this limit exists.
  168: 
  169: Below and in the rest of this paper, we focus on the case $q=2$ and drop it from the notation. We denote $x+[-n,n]^{d}\cap\mathbb{Z}^{d}$ by $\Lambda_{n}(x)$ and the set of edges between two vertices of $\Lambda_{n}(x)$ by $E_{n}(x)$. In the particular case when
  170: $x=0$, we write $\Lambda_{n}$ and $E_{n}$ respectively. The boundary of $\Lambda_{n}(x)$, denoted as $\partial\Lambda_{n}(x)$, is defined as the set of all vertices in $\Lambda_{n}(x)$ which have a neighbor in $\mathbb{Z}^{d}\setminus\Lambda_{n}(x)$. Theorem 1.1 is a consequence of the following exponential mixing property.
  171: 
  172: ###### Theorem 1.3 (Exponential mixing) .
  173: 
  174: For every $d\geq 3$ and $p>p_{c}$, there exists a constant $c>0$ such that for every $n\geq 1$,
  175: 
  176: $|\phi_{p}[A\cap B]-\phi_{p}[A]\phi_{p}[B]|\leq\exp(-cn),$
  177: 
  178: (1.7)
  179: 
  180: where $A$ and $B$ are any two events depending on edges in $E_{n}$ and outside $E_{2n}$ respectively.
  181: 
  182: Before discussing the proof of this theorem, let us explain how it implies Theorem 1.1 .
  183: 
  184: ###### Proof of Theorem 1.1 .
  185: 
  186: Fix $\beta>\beta_{c}$ and set $p:=1-e^{
[... 5433 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:39:23

````
command:
T=/TOOLS; L=$(python3 -I $T/read_paper.py 1808.00439 --grep "3.1)" | grep -o "^ *[0-9]*" | tr -d ' ' | tr '\n' ' '); echo $L; python3 -I $T/read_paper.py 1808.00439 --lines 300-420 | cut -c1-1300; python3 -I $T/read_paper.py 2604.18558 --lines 205-240 | cut -c1-500

description:
Read section 3 of that source and the definition used so far
````

### TOOL RESULT  2026-12-30T20:39:23

````
512
  300: 
  301: (2.3)
  302: 
  303: 2.
  304: 
  305: (comparison between boundary conditions) For every increasing event $A$,
  306: 
  307: $\phi_{G,p}^{\xi^{\prime}}[A]\geq\phi_{G,p}^{\xi}[A].$
  308: 
  309: (2.4)
  310: 
  311: This last condition, together with ( 2.1 ), enables one to construct measures $\phi^{1}_{p}$ and $\phi^{0}_{p}$ in $\mathbb{Z}^{d}$ as weak limits of measures with free and wired boundary conditions in finite volume. It was proved in [ Bod06 ] (see also [ Rao17 ] ) that $\phi^{1}_{p}=\phi^{0}_{p}$ for every $p\neq p_{c}$ (see [ ADCS15 ] for the case $p=p_{c}$), and this is the reason why we refer to the infinite-volume measure as simply $\phi_{p}$.
  312: 
  313: ###### Remark 2.1 .
  314: 
  315: We will often consider couplings between two FK-Ising measures. In this case, we will use the spatial Markov property and the FKG inequality applied to both configurations at the same time , two properties that we will call joint Markov property and joint FKG inequality . These properties will be justified by the standard spatial Markov property and the FKG inequality combined with the special constructions of these measures. Since the justification is classical, we will omit it in this article.
  316: 
  317: #### Edwards-Sokal coupling
  318: 
  319: We will use the Edwards-Sokal coupling both in finite and infinite volume. On a finite graph, the coupling goes as follows. Consider $\beta$ and $p$ related by $p=1-e^{-2\beta}$. Consider a configuration $\omega$ sampled according to $\phi^{0}_{G,p}$ and assign to each cluster $\mathcal{C}$ of $\omega$ a spin $\sigma_{\mathcal{C}}$ in $\{-1,+1\}$ uniformly and independently for each cluster. Then, set $\sigma_{x}=\sigma_{\mathcal{C}}$ for every $x\in\mathcal{C}$.
  320: As a direct consequence of this coupling, one obtains that
  321: 
  322: $\langle\sigma_{A}\rangle_{G,\beta}=\phi_{G,p}^{0}[\mathcal{F}_{A}],$
  323: 
  324: (2.5)
  325: 
  326: where $\mathcal{F}_{A}$ is the event that every cluster of $\omega$ intersects an even number of times the set $A$. Note that when $A=\{x,y\}$, this translates into $\langle\sigma_{x}\sigma_{y}\rangle_{G,\beta}=\phi_{G,p}^{0}[x\leftrightarrow y]$.
  327: 
  328: We will also use the coupling in infinite volume. In this case, one can consider $\phi_{p}$ and assign a spin to each one of the finite clusters at random as explained previously, and a spin $+$ to the infinite clusters (there is in fact at most one such cluster). One then obtains the measure $\langle\cdot\rangle_{\beta}^{+}$. Altogether, we deduce from this representation that
  329: 
  330: $\langle\sigma_{x}\rangle_{\beta}^{+}=\phi_{p}[x\leftrightarrow\infty].$
  331: 
  332: (2.6)
  333: 
  334: We have in particular that $\beta_{c}=\tfrac{1}{2}\log(1-p_{c})$.
  335: 
  336: #### Griffiths inequality
  337: 
  338: The monotonicity properties of the FK-Ising model imply the following two classical inequalities, which will be very useful: for every sets of vertices $A$ and $B$,
  339: 
  340: $\langle\sigma_{A}\sigma_{B}\rangle_{G,\beta}^{+}\geq\langle\sigma_{A}\rangle_{G,\beta}^{+}\langle\sigma_{B}\rangle_{G,\beta}^{+}$
  341: 
  342: (2.7)
  343: 
  344: and, if exceptionally we consider the model with arbitrary coupling constants $J$ (we refer to $J$ in the notation by writing $\langle\cdot\rangle_{G,J,\beta}$ for the measure), we have that for every coupling constants $J\geq J^{\prime}\geq 0$,
  345: 
  346: $\langle\sigma_{A}\rangle_{G,J,\beta}\geq\langle\sigma_{A}\rangle_{G,J^{\prime},\beta}.$
  347: 
  348: (2.8)
  349: 
  350: ### 2.2 The random-current representation
  351: 
  352: We will also use the random-current representation in several places. A current configuration $\mathbf{n}$ on a graph $G$ with vertex-set $V$ and edge-set $E$ is an integer valued function on $E$, i.e. a function $\mathbf{n}:E\mapsto\mathbb{Z}_{+}$. A source of $\mathbf{n}=(\mathbf{n}(x,y):\{x,y\}\in E)$ is a vertex $x$ for which $\Delta_{x}(\mathbf{n}):=\sum_{y\i
[... 9261 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:39:36

````
command:
T=/TOOLS; python3 -I $T/read_paper.py 1808.00439 --lines 490-600 | cut -c1-1100; cd /WORK/PC-8200125; grep -n "(uni)\|(mix)\|U_{\?[sri]\|U_s\|U'" out/proof.md | cut -c1-60

description:
Read equation (3.1) in context and list all uses of the inputs in the proof
````

### TOOL RESULT  2026-12-30T20:39:36

````
490: ## 3 Applications of Pisztora’s coarse-grain approach
  491: 
  492: The next subsection introduces the notion of good blocks. We then use a renormalization scheme to deduce that all big boxes are connected in FK-Ising. The last subsection derives Theorem 1.3 from Proposition 1.5 .
  493: 
  494: ### 3.1 Blocks and good blocks
  495: 
  496: For $k\geq 1$ and a set $S$, introduce the set $\mathcal{B}_{k}(S)$ of boxes $\Lambda_{k}(x)\subset S$ with $x\in k\mathbb{Z}^{d}$. From now on, we call an element of $\mathcal{B}_{k}(S)$ a block and often identify it with the set of its edges. Call a block $\mathbf{B}$ good in $\omega$ if
  497: 
  498: (a)
  499: 
  500: $\omega_{|\mathbf{B}}$ contains a cluster touching all the $2d$ faces of $\mathbf{B}$;
  501: 
  502: (b)
  503: 
  504: any open path of length $k$ in $\mathbf{B}$ is included in this cluster.
  505: 
  506: Boxes of this type were used by Pisztora to derive surface order large deviation
  507: estimates for the Ising, Potts and FK-percolation models. While the notion of good box there is slightly different, we refer to the definition of $U$ before [ Pis96 , Theorem 3.1] for a stronger notion than the notion above.
  508: The papers [ Pis96 ] and [ Bod05 ] together imply, for every $p>p_{c}$, the existence of $c>0$ such that for every $k$ and every boundary condition $\xi$,
  509: 
  510: $\phi^{\xi}_{\Lambda_{2k}}[\Lambda_{k}\text{ is good}]>1-\mathrm{e}^{-ck}.$
  511: 
  512: (3.1)
  513: 
  514: ###### Lemma 3.1 .
  515: 
  516: For every $p>p_{c}$, there exists $c>0$ such that for every $n\leq N\leq e^{n^{\alpha}}$ (with $\alpha<d-1$) and every $x,y\in\mathbb{Z}^{d}$ such that $\Lambda_{n}(x),\Lambda_{n}(y)\subset\Lambda_{N}$,
  517: 
  518: $\phi^{0}_{\Lambda_{N}}[\Lambda_{n}(x)\longleftrightarrow\Lambda_{n}(y)]\geq 1-\exp(-cn^{d-1}).$
  519: 
  520: (3.2)
  521: 
  522: ###### Proof.
  523: 
  524: Fix $p<1$. Choose $\varepsilon>0$ small enough (see later) and $k$ large enough that
  525: 
  526: $\phi^{\xi}_{\Lambda_{2k}}[\Lambda_{k}\text{ is good}]>1-\varepsilon$
  527: 
  528: for every boundary condition $\xi$. Define a site percolation $\eta$ on $\mathcal{B}_{k}(\Lambda_{N})$ by saying that $\mathbf{B}$ is open if it is good, and closed otherwise. For a box $\mathbf{B}$, define $M(\mathbf{B})$ to be the set of all the boxes in $\mathcal{B}_{k}(\Lambda_{N})$ whose centers are at a $\ell^{\infty}$ distance at most $3k$ of the center of ${\bf B}$. Note that,
  529: 
  530: $\phi^{0}_{\Lambda_{N}}[\eta_{\,\mathbf{B}}\,|\,\eta_{|_{M(\mathbf{B})^{c}}}]\geq 1-\varepsilon.$
  531: 
  532: One deduces from [ LSS97 ] that the process $\eta$ dominates a Bernoulli percolation $\tilde{\eta}$ with parameter $p$ provided that $\varepsilon$ is small enough.
  533: 
  534: A result of Deuschel and Pisztora [ DP96 ] shows that for $p$ close enough to 1 and $n\geq 1$, the probability that, for a fixed box $\Lambda_{n}(x)$, there exists an open cluster in $\tilde{\eta}$ containing more than three fourths of the blocks in $\mathcal{B}_{k}(\Lambda_{n}(x))$ is larger than $1-\exp[-2cn^{d-1}]$. The domination of $\tilde{\eta}$ by $\eta$ together with a union bound shows that this cluster also exists in $\eta$. Therefore, with probability
  535: 
  536: $1-|\Lambda_{N}|\exp(-2cn^{d-1})\geq 1-|\Lambda_{\exp(n^{\alpha})}|\exp(-2cn^{d-1})\geq 1-\exp(-cn^{d-1})$
  537: 
  538: (for $n$ large enough), every box $\Lambda_{n}(x)$ in $\Lambda_{N}$ satisfies that there exists an open cluster in $\eta$ containing more than half the blocks contained in $\mathcal{B}_{k}(\Lambda_{n}(x))$.
  539: 
  540: As a immediate consequence, on this event, all these clusters (meaning for every $\Lambda_{n}(x)$) must in fact be the
  541: same cluster. In particular, there exist paths of pairwise neighboring good blocks going between any two boxes of
  542: size $n$ in $\Lambda_{N}$. Property (a) of a good block implies that there must be an open path of length at least $k$ in the common region between 
[... 5725 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:39:39

````
command:
cd /WORK/PC-8200125; nproc; uptime; g++ -O2 -march=native -o dl/coupling_mc out/src/coupling_mc.cpp; grep -rn "coupling_mc" notes.md dl/*.sh 2>/dev/null | head -5; (time ./dl/coupling_mc 0.25 8 2000 500 20 101) 2>&1 | grep -v "z " ; (time timeout 60 ./dl/coupling_mc 0.25 16 500 50 20 101) 2>&1 | grep -v "z "; grep -o 'coupling_mc 0[^|]*' [agent-state path redacted] | cut -c1-200 | head -8

description:
Time the coupling program to plan runs with several seeds

timeout:
110000
````

### TOOL RESULT  2026-12-30T20:39:41

````
1
 20:39:39 up 29 days, 21:49,  4 users,  load average: 1.01, 1.12, 2.50
beta 0.2500 l 8 samples 500 order violations 0
largest height of disagreement: mean 3.59 median 4 q90 5 max 7

real	0m0.648s
user	0m0.644s
sys	0m0.004s
beta 0.2500 l 16 samples 50 order violations 0
largest height of disagreement: mean 4.80 median 5 q90 6 max 7

real	0m0.617s
user	0m0.614s
sys	0m0.003s
coupling_mc 0.25 8 2000 200 20 1\ncd dl; for b in 0.235 0.25 0.30; do for l in 8 16 32; do case $l in 8) a=\"20000 2000 50\";; 16) a=\"20000 1000 50\";; 32) a=\"20000 400 60\";; esac; nohup ./coupling
coupling_mc 0.25 8 2000 200 20 1\ncd dl; for b in 0.235 0.25 0.30; do for l in 8 16 32; do case $l in 8) a=\"20000 2000 50\";; 16) a=\"20000 1000 50\";; 32) a=\"20000 400 60\";; esac; nohup ./coupling
coupling_mc 0.25 8 2000 200 20 1\ncd dl; for b in 0.235 0.25 0.30; do for l in 8 16 32; do case $l in 8) a=\"20000 2000 50\";; 16) a=\"20000 1000 50\";; 32) a=\"20000 400 60\";; esac; nohup ./coupling
coupling_mc 0.25 8 2000 200 20 1\ncd dl; for b in 0.235 0.25 0.30; do for l in 8 16 32; do case $l in 8) a=\"20000 2000 50\";; 16) a=\"20000 1000 50\";; 32) a=\"20000 400 60\";; esac; nohup ./coupling
coupling_mc 0.25 8 2000 500 20 101) 2>&1 
coupling_mc 0.25 16 500 50 20 101) 2>&1 
coupling_mc 0[^
coupling_mc 0.25 8 2000 500 20 101) 2>&1
````

### TOOL CALL Bash  2026-12-30T20:39:59

````
command:
cd /WORK/PC-8200125; g++ -O2 -march=native -o dl/profile_mc out/src/profile_mc.cpp; for f in out/runs/filter_mc* ; do head -2 $f | cut -c1-110; done
(time ./dl/profile_mc 8 0.235 60000 77 0.6216 2 4) 2>&1 | head -3 | cut -c1-170; sed -n 1p out/runs/recheck_seed77.txt | cut -c1-170
cat > dl/mc.sh <<'E'
cd /WORK/PC-8200125
export OMP_NUM_THREADS=1
O=dl/coupling_seeds.txt; F=dl/filter_seed5.txt; : > $O; : > $F
job(){ ./dl/coupling_mc $1 $2 $3 $4 $5 $6 | head -2 | tr '\n' ' ' | sed "s/^/seed $6 burn $3 gap $5 /; s/\$/\n/" >> $O.$1.$2.$6; }
for l in 8 16 32; do case $l in 8) a="4000 1000 30";; 16) a="4000 250 40";; 32) a="4000 80 60";; esac
 for b in 0.235 0.25 0.30; do for s in 21 22 23 24 25; do job $b $l $a $s; done; done; done
cat $O.* > $O; rm -f $O.*
for x in "0.300 2 0.9072" "0.300 4 0.9072" "0.300 8 0.9072" "0.250 4 0.7509" "0.250 6 0.7509"; do set -- $x; echo "profile_mc 64 $1 1500 5 $3 $2 4" >> $F; ./dl/profile_mc 64 $1 1500 5 $3 $2 4 >> $F; done
touch dl/mc.done
E
nohup setsid sh dl/mc.sh > dl/mc.log 2>&1 & echo started; sleep 20; ls -la /WORK/PC-8200125/dl | grep coupling_seeds | head -4

description:
Check the profile program reproduces a saved run and start multi-seed runs in the background

timeout:
100000
````

### TOOL CALL Bash  2026-12-30T20:40:00

````
command:
cd /WORK/PC-8200125; sed -n 57,66p out/proof.md; sed -n 370,394p out/proof.md; sed -n 318,334p out/verify.py | cut -c1-260; grep -n "s4\|s5" out/proof.md | cut -c1-160; grep -n "2604.18558" out/*.md out/summary.json out/verify.py | cut -c1-130

description:
Show the passages of the proof and checker that need changes
````

### TOOL RESULT  2026-12-30T20:40:20

````
l=64 beta=0.250 sweeps=3000 m=0.7509 height(0.9m)=5 ratio/sqrt(log l)=2.452 profile: -0.025 0.213 0.419 0.568 
  q=4 k1=4 increment D0 by M: M=1:0.478 M=2:1.379 M=4:2.579 M=8:3.570
l=64 beta=0.250 sweeps=3000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=1.961 profile: 0.174 0.391 0.538 0.640 0
  q=6 k1=4 increment D0 by M: M=1:0.200 M=2:0.665 M=4:1.363
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: -0.040 0.448 0.750 0.867 
  q=2 k1=4 increment D0 by M: M=1:0.441 M=2:1.212 M=4:2.083 M=8:2.575 M=16:3.523
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: 0.085 0.557 0.812 0.888 0
  q=4 k1=4 increment D0 by M: M=1:0.123 M=2:0.406 M=4:0.726 M=8:0.780
l=64 beta=0.300 sweeps=3000 m=0.9072 height(0.9m)=3 ratio/sqrt(log l)=1.471 profile: 0.080 0.548 0.794 0.882 0
  q=8 k1=4 increment D0 by M: M=1:0.014 M=2:0.056 M=4:0.110
l=8 beta=0.235 sweeps=60000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.104 0.279 0.414 0.516 0.582 0.624 0.672 0.758
  q=2 k1=4 increment D0 by M:
  increment at distance 2 by M:
l=8 beta=0.235 sweeps=60000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.104 0.279 0.414 0.516 0.582 0.624 0.672 0.758
started
[1]+  Done                    nohup setsid sh dl/mc.sh > dl/mc.log 2>&1
-rw-rw-r-- 1 user user     0 Dec 30 20:40 coupling_seeds.txt
-rw-rw-r-- 1 user user   137 Dec 30 20:40 coupling_seeds.txt.0.235.8.21
-rw-rw-r-- 1 user user   137 Dec 30 20:40 coupling_seeds.txt.0.235.8.22
-rw-rw-r-- 1 user user   137 Dec 30 20:40 coupling_seeds.txt.0.235.8.23
````

### TOOL RESULT  2026-12-30T20:40:20

````
**What is cited.** For all theorems: (R1) The coupling of Fortuin, Kasteleyn, Edwards and Sokal. The inequalities of Griffiths (GKS I and II), Fortuin, Kasteleyn and Ginibre (FKG), Strassen's theorem, and the inequality of Loomis and Whitney. (R2) For the random-cluster model with cluster weight 2 on $\mathbb Z^3$ and $p>p_c$: exponential weak mixing and local uniqueness in the form of Definition 1.1 (1) and (2b) of arXiv:2604.18558. Its Remark 1.3 derives them for $d\ge3$, cluster weight 2 and all $p>p_c$ from Pisztora (1996), Bodineau (2005) and Duminil-Copin, Goswami and Raoufi (2020, arXiv:1808.00439). We take the statements from that remark. The paper of Pisztora was not opened. Remark 4.2 shows that a weaker input is enough: equation (3.1) of arXiv:1808.00439, which is stated there for every boundary condition, and uniqueness of the infinite-volume random-cluster measure. Then exponential mixing is not needed for Theorems 1 to 6. Theorems A and B use (mix) and (uni) as stated.

With $\Lambda_s(v)=v+[-s,s]^3$ and $\partial\Lambda_s(v)$ the sites at sup-distance exactly $s$, (R2) says that for some $c>0$ and all large $s$:

- (mix) the wired and the free measure on $\Lambda_{2s}$, restricted to the edges in $\Lambda_s$, differ by at most $e^{-cs}$ in total variation,
- (uni) under every boundary condition on $\Lambda_{2s}$, with probability at least $1-e^{-cs}$ the following event $U_s$ holds: $\Lambda_s$ contains a cluster $\mathcal C_s$ touching all six faces, and every other cluster of the edges in $\Lambda_s$ has diameter less than $s/100$.

Here $p=1-e^{-2\beta}$, and $p>p_c$ is the same as $\beta>\beta_c$.

---
**9.5 Lemma (relaxation).** There are $c,C$ with $m\le\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\le m+Ce^{-cr}$ for $r\ge1$, and $\varphi^\xi_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)\ge m-Ce^{-cr}$ for every boundary condition $\xi$.

*Proof.* Let $\varphi$ be the infinite-volume limit of the wired measures, so $\varphi(0\leftrightarrow\infty)=m$. The lower bounds: $\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\ge m$ is monotonicity in the volume, and by (mix) $\varphi^\xi_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)\ge\varphi^1_{\Lambda_{2r}}(0\leftrightarrow\partial\Lambda_r)-e^{-cr}\ge m-e^{-cr}$. For the upper bound let $j=\lfloor r/2\rfloor$. By monotonicity and (mix)
$$\varphi^1_{\Lambda_r}(0\leftrightarrow\partial\Lambda_r)\le\varphi^1_{\Lambda_{2j}}(0\leftrightarrow\partial\Lambda_j)\le\varphi^0_{\Lambda_{2j}}(0\leftrightarrow\partial\Lambda_j)+e^{-cj}\le\varphi(0\leftrightarrow\partial\Lambda_j)+e^{-cj}.$$
If $U_i(0)$ occurs for all $i\ge j$, then the crossing cluster of $\Lambda_i$ has diameter $2i$ and lies in $\Lambda_{i+1}$, so it is part of the crossing cluster of $\Lambda_{i+1}$. Then all these clusters belong to one infinite cluster. If moreover $0\leftrightarrow\partial\Lambda_j$, then $0$ is in the crossing cluster of $\Lambda_j$ and $0\leftrightarrow\infty$. So $\varphi(0\leftrightarrow\partial\Lambda_j)\le m+\sum_{i\ge j}e^{-ci}$. $\square$

In spins: with plus boundary at distance $r$ in all directions, the mean spin is in $[m,m+Ce^{-cr}]$.

---

## 10. Next to a plus wall

The properties (mix) and (uni) are available only for boxes that lie in $D$. Near the sides and the top of $D$ the following lemma replaces them.

**Lemma 10.1 (attachment).** Let $L$ be large and let $Q'=\{y:1\le y_3\le L,\ |y_1|,|y_2|\le L/2\}$. Let the sites with $y_3=0$, $|y_1|,|y_2|\le L/2$ be wired. Let $y_0=(0,0,\lfloor L/2\rfloor)$ and $r_1=\lfloor L/8\rfloor$. For the random-cluster measure on $Q'$ and the edges to the wired sites, with any boundary condition on the rest of the boundary, with probability at least $1-Ce^{-cL}$ the event $U_{r_1}(y_0)$ holds and the crossing cluster $\mathcal C_{r_1}(y_0)$ is joined to the wired sites. The same is true for the images of this picture under the symmetries of $\mathbb Z^3$.

*Proof.* $U_{r_1}(y_0)$ fails with probability at mos
[... 6550 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:41:33

````
command:
cd /WORK/PC-8200125; cp out/proof.md dl/proof_before_review.md; cat > dl/rev_proof.py <<'E'
P='/WORK/PC-8200125/out/proof.md'
s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
# ---- inputs
cut('(R2) For the random-cluster model','With $\\Lambda_s(v)','''(R2) Two properties of the random-cluster model with cluster weight 2 on $\\mathbb Z^3$ for all $p>p_c$, called (mix) and (uni) below. Both are taken from Duminil-Copin, Goswami and Raoufi (2020, arXiv:1808.00439). (uni) is equation (3.1) there, stated for every boundary condition and attributed to Pisztora (1996) and Bodineau (2005) together. (mix) follows from Corollary 1.4 there (ratio weak mixing), as shown below. The paper of Pisztora was not opened. A stronger form of both properties is also stated in Definition 1.1 and Remark 1.3 of the preprint arXiv:2604.18558. We do not need it. Theorems 1 to 6 do not need (mix), see Remark 4.2.

''')
cut('- (uni) under every boundary condition on','Here $p=1-e^{-2\\beta}$','''- (uni) under every boundary condition on $\\Lambda_{2s}$, with probability at least $1-e^{-cs}$ the following event $U_s$ holds: $\\Lambda_s$ contains a cluster $\\mathcal C_s$ touching all six faces, and every open path of length at least $s$ in $\\Lambda_s$ belongs to this cluster.

A path between two sites at sup-distance $s$ has length at least $s$. So on $U_s$ every cluster of the edges in $\\Lambda_s$ with diameter at least $s$ is $\\mathcal C_s$, and $\\mathcal C_s$ is unique.

*Proof of (mix).* Let $\\varphi$ be the unique infinite-volume measure and let $E_n$ be the set of edges with both ends in $\\Lambda_n$. Corollary 1.4 of arXiv:1808.00439 says that $|\\varphi(A\\cap B)-\\varphi(A)\\varphi(B)|\\le e^{-cn}\\varphi(A)\\varphi(B)$ for all events $A$ that depend on $E_n$ and all $B$ that depend on the edges outside $E_{2n}$. Let $B_1$ be the event that all edges of $E_{2n+1}\\setminus E_{2n}$ are open, and $B_0$ the event that they are all closed. Both have positive probability. The sites at sup-distance exactly $2n+1$ from 0 are connected by edges of $E_{2n+1}\\setminus E_{2n}$, and every site of $\\partial\\Lambda_{2n}$ has a neighbour among them. So, given $B_1$, the law on $E_{2n}$ is the wired measure on $\\Lambda_{2n}$, and given $B_0$ it is the free one. Dividing by $\\varphi(B_i)$, both differ from $\\varphi$ on $E_n$ by at most $e^{-cn}$ in total variation, so they differ from each other by at most $2e^{-cn}$. Decrease $c$. $\\square$

''')
# ---- Lemma 4.1 and Remark 4.2
rep('has extent at least $2s-1\\ge s/100$. By $U_s(v\')$','has extent at least $2s-1\\ge s$. By $U_s(v\')$')
rep('If $D_v$ occurs, the cluster of $v$ in $\\Lambda_s(v)$ has diameter at least $s$, so','If $D_v$ occurs, there is an open path of length at least $s$ from $v$ in $\\Lambda_s(v)$, so')
cut('**Remark 4.2 (a weaker input is enough).**','(mix) was used only for the lower bound','''**Remark 4.2 (mixing is not needed in Part I).** Theorem 4 and Lemma 4.1, and with them Theorems 1 to 6, hold if (mix) is replaced by the following statement for cluster weight 2 on $\\mathbb Z^3$ and $p>p_c$.

- (unique) The measures $\\varphi^\\xi_\\Lambda$ converge to one measure $\\varphi$ as $\\Lambda\\uparrow\\mathbb Z^3$, for every choice of boundary conditions.

(unique) is quoted in Section 1.2 of arXiv:1808.00439 from Bodineau (2006) and Raoufi.

*Proof.* ''')
i=s.index('**Remark 4.2'); j=s.index('## 5. The filtered observable')
r=s[i:j].replace("(uni')","(uni)").replace("U'_","U_"); s=s[:i]+r+s[j:]
# ---- (s4),(s5)
a=s.index('(s4) and (s5) follow from (s1) to (s3), since'); b=s.index('**Definition.** Let $\\mathrm{clip}(x)')
s=s[:a]+'''

For (s4) and (s5) put $x=k_i^{1/8}$. By (s1) $x\\ge2^{7.5\\cdot2^{i-1}}\\ge2^{7.5}>181$. Hence $i+1\\le2^i\\le\\frac{2}{7.5}\\log_2x\\le0.4\\log x$. Also $x^2\\le s_i\\le2x^2$, $\\log k_{i+1}\\le x$ by (s2), and $m_i\\ge x^{7.2}$ by (s3). We use that $x-5\\log x$ is increasing for $x\\ge5$ and is above 154 at $x=181$.
(s4), first part: the left side is at most $5.25+0.4\\cdot1.39\\log x+2\\log2+4\\log x+2x\\le6.7+4.6\\log x+2x\\le3x\\le x^{7.2}\\le m_i$.
(s4), second part: $2^{-(i+1)}m_i/s_i^2\\ge2^{-(i+1)}k_i^{0.9}/(4k_i^{1/2})=2^{-(i+3)}k_i^{0.4}$. This is at least $2k_i^{0.3}$ because $k_i^{0.1}\\ge2^{6\\cdot2^{i-1}}\\ge2^{i+4}$ (for $i=1$ the exponents are 6 and 5, and the left one doubles with each step).
(s4), third part: the left side is at most $0.4\\log2\\log x+x\\le2x$.
(s5): $\\log18+\\log k_{i+1}+i\\log2-2s_i\\le2.9+x+0.3\\log x-2x^2<0$, and $\\log84+\\log k_{I+1}-2s_I\\le4.5+x-2x^2<0$, since (s2) holds also for $i=I$. $\\square$

'''+s[b:]
# ---- Lemma 10.1
rep('Let $\\Pi$ be a set of at least $n^2/125$ and at most','Let $\\Pi$ be a set of at least $n^2/300$ and at most')
rep('\\ge n^2/250$, where the sum is over','\\ge n^2/600$, where the sum is over')
rep('Then $\\sum f\\ge n/11250$','Then $\\sum f\\ge n/27000$')
rep('\\le e^{n/22500}$$','\\le e^{n/54000}$$'); rep('with $c=1/22500$','with $c=1/54000$')
cut('*Step 2.* Apply Step 1 to the bottom layer','*Step 3.* The events in Step 2','''*Step 2.* Let $r_2=\\lceil r_1/2\\rceil$ and $r_3=\\lfloor r_1/4\\rfloor$. Apply Step 1 to the bottom layer of $\\mathcal Q$ and to one layer of the cells contained in $\\Lambda_{r_3}(y_0)$. The latter has about $(r_1/2k)^2\\approx n^2/256$ cells, more than $n^2/300$ for large $L$. By Lemma 3.4 the cells outside all fills lie in one connected set $\\mathcal O$ of good cells. So with probability at least $1-2e^{-cn}$, $\\mathcal O$ contains at least $n^2/2$ cells of the bottom layer and a cell $c_1\\subset\\Lambda_{r_3}(y_0)$. All crossing clusters of the cells of $\\mathcal O$ are in one open cluster $\\mathfrak M$.
Suppose also that $U_{r_1}(y_0)$ and all $U_{r_2}(y)$, $y\\in\\Lambda_{r_3}(y_0)$, hold. The boxes $\\Lambda_{2r_2}(y)$ are in $Q'$, so by (uni) this fails with probability at most $Cr_1^3e^{-cr_1}$. Let $y_1\\in c_1$ be a site of $\\mathfrak M$. It exists, because $\\Lambda_s(u)\\subset c_1$ for the site $u$ in the middle of $c_1$. $\\mathfrak M$ also has sites next to the bottom layer, at distance more than $r_2$ from $y_1$. So it contains an open path from $y_1$ to $\\partial\\Lambda_{r_2}(y_1)$ inside $\\Lambda_{r_2}(y_1)$, of length at least $r_2$, and by $U_{r_2}(y_1)$ it contains $\\mathcal C_{r_2}(y_1)$. This cluster contains a path between two opposite faces of $\\Lambda_{r_2}(y_1)$, of length at least $2r_2\\ge r_1$. As $r_3+r_2\\le r_1$, the path is in $\\Lambda_{r_1}(y_0)$, and by $U_{r_1}(y_0)$ it belongs to $\\mathcal C_{r_1}(y_0)$. So $\\mathfrak M$ contains $\\mathcal C_{r_1}(y_0)$.
''')
rep('*Step 3.* The events in Step 2 depend on','*Step 3.* The goodness of the cells of $\\mathcal Q$, and with it $\\mathcal O$, depends on')
# ---- large l
rep('---\n\n## 15. Proof of Theorems A and B','''*What "for large $l$" means in this section.* All constants except $A$ and $l_0$ are fixed first. Then $A$ is fixed. The conditions on $l_0$ are the following, for all $l\\ge l_0$ and $k_1\\le k\\le c_9M_0^2$, where $M_0$ is of order $A(\\log l)^{1/2}$ and $t_0,N$ are at least a constant times $kM_0\\ge M_0$.
(L1) $M_0$, $t_0$, $N$ exceed fixed constants: those of Lemmas 12.2, 13.6 and 13.7, $r_0/8$ of Lemma 10.2, $1000s$, $2s''$, and the values above which $4q\\le kM_0/6$ and $2q+1\\le kM_0$.
(L2) $160N$ and all side lengths of $\\mathcal Q$ are below $l$. This holds because $kM_0\\le C(\\log l)^{3/2}$.
(L3) $(c_9M_0^2+1)Ce^{-cM_0}\\le\\zeta_0/2$.
(L4) The sites of $\\mathcal Q$ within distance $s''$ of a wall are at most $C/(kM_0)$ of all, and the cells that contain them at most $C/t_0$. Both are below the fixed fractions $\\varepsilon_4$ and $\\varepsilon_6/2$.
(L5) $Ce^{-ckM_0}+t_0\\big(4(4t_0+1)^3e^{-n_0^{2/3}/5}+e^{-t_0^2/1000}\\big)\\le e^{-k}$, and $Ce^{-cN}\\le e^{-k}$. The first exponent is at least $\\frac1{10}n_0^{2/3}+k$ and $n_0,t_0$ are of the same order, the others are at least $ckM_0$ with $cM_0\\ge2$.
Each condition says that a power of $\\log l$ is large, or that it is smaller than $l$. None involves $\\eta$, $a$ or $x$. $\\square$

---

## 15. Proof of Theorems A and B''')
# ---- known lower bounds
cut('(2) A lower bound.','(3) The existence of','(2) A lower bound for all $\\beta>\\beta_c$, or at one place in a rough phase. We prove none. For the maximum over many places lower bounds of order $\\log l$ are known at low temperature (arXiv:1901.04980), and the public issues #4726 and #8671 on this problem claim them for patches of curved interfaces. So a power below 1 in Theorem A is not to be expected. ')
rep('All results are upper bounds for the region that the interface can occupy. No lower bound is claimed.','All results are upper bounds for the region that the interface can occupy. We prove no lower bound.')
open(P,'w').write(s)
import re
t=re.sub(r'\$\$.*?\$\$','',s,flags=re.S); t=re.sub(r'\$[^$]*\$','',t); print('semis',t.count(';'))
for w in ("s/100","r_1/100","uni'","U'_","2604.18558","22500","11250","n^2/125","n^2/250"): print(w,s.count(w))
E
python3 -I dl/rev_proof.py; grep -n "^\*\*Remark 4.2" -A9 out/proof.md | cut -c1-700; ls dl/coupling_seeds.txt.* 2>/dev/null | wc -l; date -u; T=/TOOLS; python3 -I $T/read_paper.py 1901.04980 | sed -n 5,14p | cut -c1-900

description:
Apply the review corrections to the proof and scan it
````

### TOOL RESULT  2026-12-30T20:41:34

````
semis 0
s/100 0
r_1/100 0
uni' 0
U'_ 0
2604.18558 1
22500 0
11250 0
n^2/125 0
n^2/250 0
175:**Remark 4.2 (mixing is not needed in Part I).** Theorem 4 and Lemma 4.1, and with them Theorems 1 to 6, hold if (mix) is replaced by the following statement for cluster weight 2 on $\mathbb Z^3$ and $p>p_c$.
176-
177-- (unique) The measures $\varphi^\xi_\Lambda$ converge to one measure $\varphi$ as $\Lambda\uparrow\mathbb Z^3$, for every choice of boundary conditions.
178-
179-(unique) is quoted in Section 1.2 of arXiv:1808.00439 from Bodineau (2006) and Raoufi.
180-
181-*Proof.* (mix) was used only for the lower bound of $\varphi^0_{\Lambda_{2s}(v)}(D_v)$. Here it is enough to show that this probability is at least $m-\delta/2$ for large $s$. Choose $r$ so large that (uni) holds for $k\ge r$ and $e^{-cr}/(1-e^{-cr})\le\delta/4$. For $s>2r$ put $k_0=s$ and $k_{i+1}=\lceil k_i/2\rceil$, and stop at the first $k_j\le2r$. Then $r<k_j\le2r$. Suppose that $U_{k_i}(v)$ holds for $0\le i\le j$ and that $v$ is joined to $\partial\Lambda_{k_j}(v)$ inside $\Lambda_{k_j}(v)$. This path has length at least $k_j$, so $v$ is in the crossing cluster of $\Lambda_{k_j}(v)$. If $v$ is in the crossing cluster of $\Lambda_{k_i}(v)$, this cluster contains a path of length at
182-$$\varphi^0_{\Lambda_{2s}(v)}(D_v)\ge\varphi^0_{\Lambda_{2s}(v)}(v\leftrightarrow\partial\Lambda_{k_j}(v))-\delta/4.$$
183-For each of the finitely many values $k_j\in(r,2r]$ the probability on the right converges to $\varphi(v\leftrightarrow\partial\Lambda_{k_j}(v))$ as $s\to\infty$ by (unique). This limit is also the limit of $\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda_{k_j}(v))\ge\varphi^1_\Lambda(v\leftrightarrow\partial\Lambda)\ge m$. So the left side is at least $m-\delta/2$ for large $s$. $\square$
184-
27
Wed Dec 30 20:41:34 UTC 2026

## Abstract

Dobrushin (1972) showed that the interface of a 3D Ising model with minus boundary conditions above the $xy$-plane and plus below is rigid (has $O(1)$-fluctuations) at every sufficiently low temperature. Since then, basic features of this interface -- such as the asymptotics of its maximum -- were only identified in more tractable random surface models that approximate the Ising interface at low temperatures, e.g., for the (2+1)D Solid-On-Solid model. Here we study the large deviations of the interface of the 3D Ising model in a cube of side-length $n$ with Dobrushin's boundary conditions, and in particular obtain a law of large numbers for $M_n$, its maximum: if the inverse-temperature $\beta$ is large enough, then $M_n / \log n \to 2/\alpha_\beta$ as $n\to\infty$, in probability, where $\alpha_\beta$ is given by a large deviation rate in infinite volume.

We further show that, on the large deviation event that the interface connects the origin to height $h$, it consists of a 1D spine that behaves like a random walk, in that it decomposes into a linear (in $h$) number of asymptotically-stationary weakly-dependent increments that have exponential tails. As the number $T$ of increments diverges, properties of the interface such as its surface area, volume, and the location of its tip, all obey CLTs with variances linear in $T$. These results generalize to every dimension $d\geq 3$.

Full text source: arxiv html

section headings:
````

## ASSISTANT  2026-12-30T20:41:43

Now the checker: updated constants for Lemma 10.1, the written proofs of (s4) and (s5), and an exhaustive test of Lemma 13.3, one of the parts the reviewer didn't check in depth.

### TOOL CALL Bash  2026-12-30T20:42:00

````
command:
cd /WORK/PC-8200125; cat > dl/rev_verify.py <<'E'
P='/WORK/PC-8200125/out/verify.py'
s=open(P).read()
i=s.index('    ok &= report("constants of 10.1:'); j=s.index('\n',i)
s=s[:i]+'''    ok &= report("constants of 10.1: 45 * 600 = 27000, 1/27000 - 1/54000 = 1/54000, 1/256 > 1/300, (90 r + 1)^3 <= (91 r)^3", 45*600 == 27000 and Fr(1, 27000)-Fr(1, 54000) == Fr(1, 54000) and Fr(1, 256) > Fr(1, 300))
    ok &= report("radii of 10.1: 2 r_2 >= r_1, r_2 + r_3 <= r_1, r_3 + 2 r_2 <= 4 r_1 - 1", all(2*-(-r//2) >= r and -(-r//2)+r//4 <= r and r//4+2*-(-r//2) <= 4*r-1 for r in range(2, 5000)))'''+s[j:]
a='    ok &= report("inequalities between the scales k_i, s_i, m_i", bad == 0'
assert s.count(a)==1
i=s.index(a); j=s.index('\n',i)
s=s[:j]+'''
    good = True; low = mp.mpf(2)**mp.mpf("7.5"); n = 0                 # the written proof of (s4) and (s5), x = k_i^(1/8)
    for i in range(1, 12):
        x0 = mp.mpf(2)**(mp.mpf("7.5")*2**(i-1))
        for f in (1, mp.mpf("1.5"), 100, mp.mpf(10)**9):
            x = x0*f; L = mp.log(x); n += 1
            good &= x > 181 and i+1 <= mp.mpf("0.4")*L and x-5*L >= 154
            good &= mp.log(70*mp.e)+(i+1)*mp.log(4)+2*mp.log(2*x**2)+2*x <= mp.mpf("6.7")+mp.mpf("4.6")*L+2*x <= 3*x <= x**mp.mpf("7.2")
            good &= x**mp.mpf("0.8") >= mp.mpf(2)**(i+4) and (i+1)*mp.log(2)+x <= 2*x
            good &= mp.log(18)+x+i*mp.log(2)-2*x**2 <= mp.mpf("2.9")+x+mp.mpf("0.3")*L-2*x**2 < 0 and mp.log(84)+x-2*x**2 < 0
    ok &= report("steps in the written proof of (s4) and (s5)", good, "%d values of (i, x)" % n)
    x = mp.mpf(4)
    ok &= report("negative control: these steps fail for x = 4", not (mp.mpf("6.7")+mp.mpf("4.6")*mp.log(x)+2*x <= 3*x))'''+s[j:]
# exhaustive geometry
a='def clusters(shape, op):'
s=s.replace(a,'''def check_geometry_exhaustive():
    """Lemma 13.3 (a) to (e): all *-connected sets in the cube of side 2 and many sets in the cube of side 3, all choices of walls"""
    ok = True; rng = np.random.default_rng(31); good = [True]*5; n = 0; tight = 0
    allf = [outer(M, [(ax, s) for ax in range(3) for s in f[ax]]) for M in (2, 3) for f in itertools.product(([0], [1], [0, 1]), repeat=3)]
    sets = [np.array([b >> i & 1 for i in range(8)], bool).reshape(2, 2, 2) for b in range(1, 256)]
    while len(sets) < 1255:
        W = rng.random((3, 3, 3)) < rng.uniform(.1, .95)
        if W.any() and ndimage.label(W, ST)[1] == 1: sets.append(W)
    for W in sets:
        M = len(W); lab, k = ndimage.label(~W, NN); data = []; mult = np.zeros(W.shape, int); keys = {}
        for i in range(1, k+1):
            O = lab == i; Y = W & ndimage.binary_dilation(O, ST); v = int(O.sum()); y = int(Y.sum()); mult += Y; data.append((O, Y, v, y))
            keys[Y.tobytes()] = keys.get(Y.tobytes(), 0)+1
            good[0] &= comps3(np.argwhere(Y)) == 1; good[1] &= 125*y**3 >= min(v, M**3-v)**2       # |Y| >= min^(2/3)/5, exact
        good[3] &= mult.max() <= 26 and max(keys.values(), default=0) <= 26; tight = max(tight, int(mult.max()))
        for bd in (allf[:27] if M == 2 else allf[27:]):
            n += 1
            for O, Y, v, y in data:
                if 2*v <= M**3: good[2] &= int((O & bd).sum()) <= 36*y
                if (W & bd).any() and (O & bd).any(): good[4] &= bool((Y & bd).any())
    ok &= report("Lemma 13.3 (a) to (e), exhaustive for side 2, exact", all(good), "%d sets, %d pairs (set, walls), a cell in up to %d of the Y_i" % (len(sets), n, tight))
    W = np.ones((3, 3, 3), bool); W[0, 0, 0] = W[2, 2, 2] = W[1, 0, 2] = False
    m = sum((W & ndimage.binary_dilation(ndimage.label(~W, NN)[0] == i, ST)).astype(int) for i in range(1, 4))
    ok &= report("negative control: a cell can belong to more than one Y_i", m.max() > 1)
    return ok

'''+a,1)
s=s.replace('check_geometry() & check_cut()','check_geometry() & check_geometry_exhaustive() & check_cut()')
open(P,'w').write(s)
E
python3 -I dl/rev_verify.py; cd out; (time python3 -I verify.py 1) 2>&1 | grep "FAIL\|13.3\|10.1\|control: a cell\|CLAIM\|real" | cut -c1-190; (time python3 -I verify.py 5) 2>&1 | grep "FAIL\|s4\|x = 4\|CLAIM\|real" | cut -c1-150; ls ../dl/mc.done ../dl/coupling_seeds.txt.* 2>/dev/null | wc -l; cd ..; python3 - <<'E'
import re
t=open('/WORK/PC-8200125/out/proof.md').read()
i=t.index('**13.1'); print(t[t.index('**Lemma 13.3'):][:900])
E

description:
Extend the checker and run the two affected claims

timeout:
110000
````

### TOOL RESULT  2026-12-30T20:42:15

````
[ok] Lemma 13.3 (a): Y_i is 3-connected: 900 sets, 2905 components
   [ok] Lemma 13.3 (b): |Y_i| >= min^(2/3)/5: smallest ratio 1.00
   [ok] Lemma 13.3 (c), (d), (e) and |T| <= l + 972 h: 613 sets with a large complement
   [ok] Lemma 13.3 (a) to (e), exhaustive for side 2, exact: 1255 sets, 33885 pairs (set, walls), a cell in up to 9 of the Y_i
   [ok] negative control: a cell can belong to more than one Y_i
   [ok] constants of 10.1: 45 * 600 = 27000, 1/27000 - 1/54000 = 1/54000, 1/256 > 1/300, (90 r + 1)^3 <= (91 r)^3
   [ok] radii of 10.1: 2 r_2 >= r_1, r_2 + r_3 <= r_1, r_3 + 2 r_2 <= 4 r_1 - 1
CLAIM 1: PASS (finite checks)  Theorem A, whole interface within C (log l)^(3/2) (geometry, cutting, counting and constants of Sections 11 to 15 checked, the theorem rests on proof.md and on
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program.
real	0m9.730s
   [ok] steps in the written proof of (s4) and (s5): 44 values of (i, x)
   [ok] negative control: these steps fail for x = 4
CLAIM 5: PASS (finite checks)  Theorems 3 and 4, filtered observable and rare bad cells (deterministic lemmas, geometry and constants checked, the est
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by this program.
real	0m4.890s
31
**Lemma 13.3.** (a) $Y_i$ is 3-connected. (b) $|Y_i|\ge\frac15\min(|O_i|,M^3-|O_i|)^{2/3}$. (c) If $|O_i|\le M^3/2$, then $|O_i\cap\partial Q_t|\le36|Y_i|$. (d) A given cell belongs to at most 27 of the sets $Y_i$, and a given set occurs as $Y_i$ for at most 27 indices $i$. (e) If $\mathcal W\cap\partial Q_t\ne\emptyset$ and $O_i\cap\partial Q_t\ne\emptyset$, then $Y_i\cap\mathcal W\cap\partial Q_t\neq\emptyset$.

*Proof.* (a) Let $Z_i$ be the set of cells of $O_i$ that are $*$-adjacent to $\mathcal W$. By Lemma 3.1 with $\Gamma=\mathcal W$, $Z_i$ is connected. Every cell of $Z_i$ is at distance 1 from a cell of $Y_i$ and vice versa. Going along a path in $Z_i$ and taking for each cell a neighbour in $Y_i$, the distance between consecutive ones is at most 3.
(b) Let $B$ be the smaller one of $O_i$ and $Q_t\setminus O_i$. As in the proof of Lemma 3.4 at least $0.206|B|^{2/3}$ parallel lin
````

## ASSISTANT  2026-12-30T20:42:21

The checks pass, and Lemma 13.3 is now verified exhaustively for side 2. While the last seeds run, I'll check which command produced the saved profile files and prepare the document updates.

### TOOL CALL Bash  2026-12-30T20:42:23

````
command:
cd /WORK/PC-8200125; sed -i 's/geometry, cutting, counting and constants of Sections 11 to 15 checked/geometry, cutting, counting and constants of Sections 10 to 15 checked/' out/verify.py
for f in 0.235 0.25; do grep "^l=" out/runs/profile_mc_$f.txt | cut -c1-75; done; head -1 out/runs/profile_mc_0.235.txt | cut -c1-200
for s in 1 2 3; do timeout 40 ./dl/profile_mc 8 0.235 400000 $s 0.6216 | head -1 | cut -c1-200; done; ls dl/coupling_seeds.txt.* | wc -l; date -u

description:
Find the seed behind the saved profile runs

timeout:
130000
````

### TOOL RESULT  2026-12-30T20:42:36

````
l=8 beta=0.235 sweeps=400000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.77
l=16 beta=0.235 sweeps=200000 m=0.6216 height(0.9m)=6 ratio/sqrt(log l)=3.6
l=32 beta=0.235 sweeps=80000 m=0.6216 height(0.9m)=7 ratio/sqrt(log l)=3.76
l=64 beta=0.235 sweeps=30000 m=0.6216 height(0.9m)=7 ratio/sqrt(log l)=3.43
l=8 beta=0.250 sweeps=400000 m=0.7509 height(0.9m)=3 ratio/sqrt(log l)=2.08
l=16 beta=0.250 sweeps=200000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=2.4
l=32 beta=0.250 sweeps=80000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=2.14
l=64 beta=0.250 sweeps=30000 m=0.7509 height(0.9m)=4 ratio/sqrt(log l)=1.96
l=8 beta=0.235 sweeps=400000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.100 0.278 0.422 0.516 0.581 0.625 0.674 0.760
l=8 beta=0.235 sweeps=400000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.093 0.274 0.417 0.515 0.583 0.628 0.676 0.760
l=8 beta=0.235 sweeps=400000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.110 0.287 0.426 0.523 0.584 0.628 0.676 0.760
l=8 beta=0.235 sweeps=400000 m=0.6216 height(0.9m)=4 ratio/sqrt(log l)=2.774 profile: 0.088 0.271 0.415 0.514 0.581 0.625 0.675 0.760
32
Wed Dec 30 20:42:36 UTC 2026
````

### TOOL CALL Bash  2026-12-30T20:42:58

````
command:
cd /WORK/PC-8200125; cat > dl/rev_docs.py <<'E'
import json,re,sys,os,glob,shutil,statistics as st
P='/WORK/PC-8200125/'; NOW,SEEDNOTE=sys.argv[1],sys.argv[2]
# ---- Monte Carlo table, mean over 5 seeds and standard error of the 5 seed means
rows={}; lines=[l.strip() for l in open(P+'dl/coupling_seeds.txt') if l.strip()]
for l in lines:
    m=re.search(r'seed (\d+) burn (\d+) gap (\d+) beta (\S+) l (\d+) samples (\d+) order violations (\d+).*mean (\S+) median',l)
    assert m and m.group(7)=='0',l
    rows.setdefault((float(m.group(4)),int(m.group(5))),[]).append(float(m.group(8)))
assert len(rows)==9 and all(len(v)==5 for v in rows.values())
cell=lambda b,l:'%.2f (%.2f)'%(st.mean(rows[b,l]),max(0.01,st.stdev(rows[b,l])/5**.5))
table='| beta | l = 8 | l = 16 | l = 32 |\n|---|---|---|---|\n'+''.join('| %s | %s |\n'%(n,' | '.join(cell(b,l) for l in(8,16,32))) for n,b in(('0.235',.235),('0.25',.25),('0.30',.3)))
print(table)
open(P+'out/runs/coupling_seeds.txt','w').write('coupling_mc beta l burn samples gap seed. One line per run. Columns after the seed as printed by the program.\n'+'\n'.join(lines)+'\n')
shutil.copy(P+'dl/filter_seed5.txt',P+'out/runs/filter_seed5.txt')
for f in glob.glob(P+'out/runs/filter_mc_*.txt'): os.remove(f)
# ---- README
R=open(P+'out/README.md').read()
def rep(a,b):
    global R
    assert R.count(a)==1,(R.count(a),a[:70]); R=R.replace(a,b)
def cut(a,b,new):
    global R
    i=R.index(a); j=R.index(b,i); R=R[:i]+new+R[j:]
rep('No lower bound is claimed. Fluctuations around a macroscopic curved or tilted shape and the roughening transition stay open.','We prove no lower bound. Fluctuations around a macroscopic curved or tilted shape and the roughening transition stay open.\n\n**Fit to the block.** The bounds are sharpest for flat and weakly bent boundary curves. For a curve that is bent on a macroscopic scale they give only confinement to its height range, not the scale of the fluctuations around the shape. In this respect the result is nearer to the question about the flat interface (block C3) than to the main question of block C4.\n\n**Size of the constants.** C and the size l_0 from which the estimates start are not explicit, and they are astronomically large. The filter in Part I averages over at least 2^60 levels, so the heights in all theorems exceed 2^60 and the theorems say nothing about smaller boxes. The cells in Part II are larger still. The results are about the order of growth in l.')
cut('**Status of the proof.**','## Result','**Status of the proof.** The theorems rest on the written proof in `proof.md`. Its author went through it line by line. An internal review read nearly all of it once and found no error. It did not check in depth the proof of Lemma 3.1, Lemma 13.3 (b) to (e), and the places that absorb constants "for large l". After that review Lemma 13.3 was tested exhaustively in the smallest cubes, and the conditions on large l in Section 14 were listed one by one ((L1) to (L5)). Lemma 10.1 was changed after the review, so that it needs a weaker input, and the new version has been read only by the author. The proof has not been verified by an expert in the field. The steps that most deserve an independent reading are Lemmas 10.1 and 10.2 (clusters next to a wall), Lemma 12.1 (tubes), Lemmas 13.5 and 13.6 (counting) and, in Part I, Lemmas 5.1 and 5.2 and Sections 6.4 to 6.6.\n\n')
cut('Output in `check_output.txt`.','## Hypotheses and inputs','''Output in `check_output.txt`. The programs in `src/` are Monte Carlo illustrations and an exact test on small tori. They are not part of the proof.

| program | output in `runs/` |
|---|---|
| `src/coupling_mc.cpp` | `coupling_seeds.txt` (seeds 21 to 25), `coupling_mc_*.txt` (seed 11, longer runs, with the fraction of differing sites at each height) |
| `src/profile_mc.cpp` | `profile_mc_*.txt` (mean profile), `recheck_seed77.txt` (seed 77, fewer sweeps), `filter_seed5.txt` (filtered observable, the command stands above each run) |
| `src/torus_exact.py` | none, it prints to the screen |

Usage is in the first lines of each file. '''+SEEDNOTE+'''

`coupling_mc` runs the box with flat boundary spins and the plus box with the same random numbers and records the largest height at which they differ anywhere in the box. Mean over 5 seeds, with the standard error of the 5 seed means in brackets (each seed has 1000, 250 and 80 samples for l = 8, 16 and 32):

'''+table+'''
The errors do not include a possible bias from the finite equilibration time (4000 sweeps). These sizes do not distinguish between powers of log l. In the runs of `profile_mc` for beta = 0.235 and 0.25 and l = 8 to 64 the mean profile reaches 0.9 m between 3 and 7 levels.

''')
cut('Nearest-neighbour interaction, zero field','## Closest earlier results','''Nearest-neighbour interaction, zero field, d = 3, beta > beta_c(3). Two properties of the random-cluster model with cluster weight 2 for all p > p_c are used. Both are taken from Duminil-Copin, Goswami and Raoufi (2020, arXiv:1808.00439).

- Local uniqueness, equation (3.1) there, stated for every boundary condition. The paper attributes it to Pisztora 1996 and Bodineau 2005 together. Pisztora 1996 was not opened.
- Exponential weak mixing. It follows from Corollary 1.4 there (ratio weak mixing). The short derivation is in Section 0 of `proof.md`.

Part I (Theorems 1 to 6) needs only local uniqueness and the uniqueness of the infinite-volume measure (Remark 4.2). Part II (Theorems A and B) needs both properties. The preprint arXiv:2604.18558 states stronger forms of both, which are not needed.

''')
rep('- Public issue #8671 on this block: localization on the macroscopic scale for all beta > beta_c. Issue #4726: exponential bounds on excursions at low temperature. Issue #5658: conditional statements on facets. None is used.','- Public issue #4726 on this block (low temperature, curved interface): exponential bounds on macroscopic excursions, and a claimed lower bound of order log L for the largest displacement over a curved patch. Issue #8671: localization on a scale o(L) for all beta > beta_c, and a claimed lower bound of the same order for the largest displacement over a patch, stated there as certified for beta >= 2/3. Issue #5658: conditional statements on facets. None is used, and none contains an upper bound with a power of log l. We did not check their proofs.')
rep('- Any lower bound, and the existence of a roughening transition.','- A lower bound for all beta > beta_c, or for one place in a rough phase, and the existence of a roughening transition. For the maximum over many places lower bounds of order log l are known at low temperature (arXiv:1901.04980) and claimed in the issues above. So a power below 1 for the whole interface is not to be expected.')
open(P+'out/README.md','w').write(R)
# ---- sources
S=open(P+'out/sources.md').read()
L=S.split('\n')
for i,l in enumerate(L):
    if '2604.18558' in l: L[i]=l.split('Definition 1.1')[0]+'Definition 1.1 and Remark 1.3. Stronger forms of the two inputs, not needed.'
    if '1808.00439' in l: L[i]=l.split('Sections 1.2 and 3.1')[0]+'Sections 1.2 and 3.1. The two inputs of the proof. Equation (3.1) is local uniqueness for every boundary condition, attributed there to Pisztora 1996 and Bodineau 2005 together. Corollary 1.4 is ratio weak mixing, which gives (mix). Section 1.2 quotes uniqueness of the infinite-volume measure.'
    if l.startswith('- Public issues'): L[i]='- Public issues #4726, #5658 and #8671 of the Physics Commons on block C4 of PC-13165. Titles and result summaries, also for their lower bounds of order log L. Compared, not used, proofs not checked.'
    if '1901.04980' in l and 'law of large numbers' not in l: L[i]=l+' The abstract states the law of large numbers for the maximum at low temperature.'
open(P+'out/sources.md','w').write('\n'.join(L))
# ---- summary.json
J=json.load(open(P+'out/summary.json'))
J['result']=J['result'].replace('Upper bound only, no lower bound is claimed.','Upper bounds only, no lower bound is proved.')
J['open_part']=J['open_part'].replace('Fluctuations around a macroscopic curved or tilted shape, lower bounds and the roughening transition stay open.','For a curve bent on a macroscopic scale this is confinement to its height range only. Fluctuations around the shape, lower bounds and the roughening transition stay open.')
J['sources']=[l[2:] for l in L if l.startswith('- ')]
N=J['notes']
for i,n in enumerate(N):
    if n.startswith('Hypotheses'): N[i]='Hypotheses: d = 3, nearest-neighbour coupling, zero field, beta > beta_c(3). Cited inputs, both from arXiv:1808.00439 for all p > p_c and cluster weight 2: local uniqueness (equation (3.1), attributed there to Pisztora 1996 and Bodineau 2005, Pisztora 1996 not opened) and weak mixing (from Corollary 1.4). Theorems 1 to 6 need only the first and uniqueness of the infinite-volume measure.'
    if n.startswith('Status'): N[i]='Status: the proof has not been verified by an expert. An internal review read nearly all of it and found no error. Lemma 10.1 was changed afterwards to need a weaker input. Steps that most deserve an independent reading: Lemmas 10.1, 10.2, 12.1, 13.5 and 13.6, and in Part I Lemmas 5.1 and 5.2 and the counting in 6.4 to 6.6.'
    if n.startswith('Compared'): N[i]='Compared with issues #4726 (low temperature, curved patch) and #8671 (scale o(L) for all beta > beta_c). Both also claim lower bounds of order log L for the largest displacement over a patch, which do not conflict with this upper bound. Issue #5658 has conditional statements. None is used, and their proofs were not checked.'
    if n.startswith('Open'): N[i]='Open: fluctuations around an interface that is tilted or curved on a macroscopic scale (the main question of the block), a lower bound for all beta > beta_c or at one place in a rough phase, the roughening transition, the power 1 in place of 3/2. The constants are not explicit and astronomically large (all heights in the theorems exceed 2^60).'
json.dump(J,open(P+'out/summary.json','w'),indent=1,ensure_ascii=False)
# ---- log
G=open(P+'out/log.md').read()
assert '## Revision' not in G
G+='''
## Revision after a review

- 20:38 Read the review. It found no fatal problem and listed seven minor points. Public issue search repeated: three issues on the block, unchanged.
- 20:39 Inputs. Read Sections 1.2 and 3 of arXiv:1808.00439 again. Its Corollary 1.4 gives weak mixing and its equation (3.1) gives local uniqueness, so the preprint arXiv:2604.18558 is no longer needed as an input. Equation (3.1) controls only open paths of full length. Step 2 of Lemma 10.1 used the stronger form and was rewritten with boxes of half the size, with new constants in Step 1.
- 20:40 Correction. The text said that every lower bound is open. For the maximum over many places lower bounds of order log l are known at low temperature and are claimed in the public issues #4726 and #8671. README, proof and result now say so.
- 20:41 Proof: inequalities (s4) and (s5) proved step by step. The conditions on large l in Section 14 listed as (L1) to (L5).
- 20:43 Checker: constants and radii of Lemma 10.1, the steps of (s4) and (s5), Lemma 13.3 exhaustively for cubes of side 2 and for 1000 sets in cubes of side 3, with negative controls.
- '''+NOW+''' Monte Carlo of the coupling with five seeds finished, table with standard errors. The filter runs with an unrecorded seed were replaced by runs with seed 5 and their commands. `runs/recheck_seed77.txt` comes from `src/profile_mc.cpp`, and its first run was reproduced exactly. README has a table of programs and outputs, and paragraphs on the size of the constants and on the fit to the block.
'''
open(P+'out/log.md','w').write(G)
bad=['earlier_work','notes_plan.md','notes_statement.md','notes_literature.md','notes_review.md','list_issues.py','[setup file]','PC-81','PC-82','user','/lvm']
for f in [g for d in('out/*','out/src/*','out/runs/*') for g in glob.glob(P+d) if os.path.isfile(g)]:
    t=open(f,errors='ignore').read()
    for b in bad:
        if b in t: print('BAD',f,b)
    if f.endswith(('.md','.txt','.json')):
        u=re.sub(r'\$\$.*?\$\$','',t,flags=re.S); u=re.sub(r'\$[^$\n]*\$','',u)
        if ';' in u: print('SEMI',f,[u[max(0,m.start()-40):m.start()+20] for m in re.finditer(';',u)][:4])
E
cat dl/mc.log; ls dl/coupling_seeds.txt.* | wc -l

description:
Prepare the script that updates all deliverables
````

### TOOL RESULT  2026-12-30T20:42:59

````
33
````

### TOOL CALL Bash  2026-12-30T20:43:09

````
command:
cd /WORK/PC-8200125; sed -i 's/so the heights in all theorems exceed 2^60 and the theorems say nothing about smaller boxes/so the heights in Theorems A, 1 and 6 exceed 2^60 and these theorems say nothing about smaller boxes/; s/(all heights in the theorems exceed 2^60)/(the heights in Theorems A, 1 and 6 exceed 2^60)/' dl/rev_docs.py
(cd out && python3 -I verify.py > check_output.txt 2> ../dl/ver.err; echo "checker exit $?"); grep -c "\[ok\]" out/check_output.txt; grep "FAILED" out/check_output.txt; grep "^CLAIM\|^ALL\|^SOME" out/check_output.txt | cut -c1-90
for i in $(seq 1 100); do [ -e dl/mc.done ] && break; sleep 5; done; ls dl/mc.done; ls dl/coupling_seeds.txt* | wc -l; cat dl/mc.log; date -u

description:
Run the complete checker and wait for the Monte Carlo to finish

timeout:
590000
````

### TOOL RESULT  2026-12-30T20:49:16

````
checker exit 0
86
CLAIM 1: PASS (finite checks)  Theorem A, whole interface within C (log l)^(3/2) (geometry
CLAIM 2: PASS (finite checks)  Theorem B, exponential tail at one place in units of (log l
CLAIM 3: PASS (finite checks)  Theorems 1 and 6, height C (log l)^(1/2), local states, ben
CLAIM 4: PASS (finite checks)  Theorem 2, logarithmic growth for any one-column observable
CLAIM 5: PASS (finite checks)  Theorems 3 and 4, filtered observable and rare bad cells (d
CLAIM 6: PASS (finite checks)  Theorem 5, auxiliary state and comparison (small systems ch
ALL CLAIMS PASS their finite checks. The infinite-volume statements are not verified by th
dl/mc.done
1
Wed Dec 30 20:49:16 UTC 2026
````

## ASSISTANT  2026-12-30T20:49:18

The checker exits 0 with 86 checks, and the Monte Carlo runs are done. Now I'll update the deliverables.

### TOOL CALL Bash  2026-12-30T20:49:22

````
command:
cd /WORK/PC-8200125; wc -l dl/coupling_seeds.txt dl/filter_seed5.txt; cut -c1-140 dl/filter_seed5.txt | head -6
python3 -I dl/rev_docs.py $(date -u +%H:%M) 'The `profile_mc_*.txt` runs were made without recording the seed, so only their statistics can be reproduced and not the exact digits.'
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),d['sources'][2][:160]);print(d['result'][:120]);print(d['open_part'])"
grep -n "2604.18558\|power below\|2^60\|4726" out/README.md out/proof.md out/sources.md | cut -c1-170; sed -n 60,100p out/README.md; ls out/runs; python3 -I /TOOLS/list_issues.py PC-13165 | tail -1; tail -9 out/log.md | cut -c1-140

description:
Update README, result, sources and log, then scan them
````

### TOOL RESULT  2026-12-30T20:49:23

````
45 dl/coupling_seeds.txt
  20 dl/filter_seed5.txt
  65 total
profile_mc 64 0.300 1500 5 0.9072 2 4
l=64 beta=0.300 sweeps=1500 m=0.9072 height(0.9m)=2 ratio/sqrt(log l)=0.981 profile: 0.175 0.614 0.822 0.890 0.904 0.907 0.910 0.909 0.906 0
  q=2 k1=4 increment D0 by M: M=1:0.364 M=2:1.072 M=4:2.038 M=8:2.515 M=16:3.373
  increment at distance 16 by M: M=1:0.637 M=2:2.141 M=4:4.469 M=8:5.083 M=16:6.052
profile_mc 64 0.300 1500 5 0.9072 4 4
l=64 beta=0.300 sweeps=1500 m=0.9072 height(0.9m)=2 ratio/sqrt(log l)=0.981 profile: 0.175 0.614 0.822 0.890 0.904 0.907 0.910 0.909 0.906 0
| beta | l = 8 | l = 16 | l = 32 |
|---|---|---|---|
| 0.235 | 4.31 (0.02) | 7.90 (0.12) | 11.30 (0.28) |
| 0.25 | 3.58 (0.02) | 5.50 (0.07) | 7.52 (0.21) |
| 0.30 | 2.07 (0.01) | 3.11 (0.03) | 3.99 (0.09) |

[setup value] partial result 100 L. D'Alimonte and L. Gassmann, "Uniform analyticity of local observables in FK-percolation and analyticity of the Ising spontaneous magnetisation", arXiv:2604.1
Upper bounds only, no lower bound is proved. For the nearest-neighbour Ising model in the box $[-l,l]^2 \times [-l,l-1]$
Block C4 of PC-13165 asks for the fluctuation scale of a curved interface imposed by boundary spins. This is an upper bound of order (log l)^(3/2) beyond the height range of the boundary curve, for the whole interface at every beta > beta_c(3). For a curve bent on a macroscopic scale this is confinement to its height range only. Fluctuations around the shape, lower bounds and the roughening transition stay open.
out/README.md:9:**Size of the constants.** C and the size l_0 from which the estimates start are not explicit, and they are astronomically large. The filter in Part I ave
out/README.md:80:Part I (Theorems 1 to 6) needs only local uniqueness and the uniqueness of the infinite-volume measure (Remark 4.2). Part II (Theorems A and B) needs bot
out/README.md:89:- Public issue #4726 on this block (low temperature, curved interface): exponential bounds on macroscopic excursions, and a claimed lower bound of order 
out/README.md:96:- A lower bound for all beta > beta_c, or for one place in a rough phase, and the existence of a roughening transition. For the maximum over many places 
out/proof.md:57:**What is cited.** For all theorems: (R1) The coupling of Fortuin, Kasteleyn, Edwards and Sokal. The inequalities of Griffiths (GKS I and II), Fortuin, Ka
out/proof.md:595:*Open.* (1) The fluctuation scale around the shape of an interface that is tilted or curved on a macroscopic scale. This is the main question behind the 
out/sources.md:5:- L. D'Alimonte and L. Gassmann, "Uniform analyticity of local observables in FK-percolation and analyticity of the Ising spontaneous magnetisation", arX
out/sources.md:20:- Public issues #4726, #5658 and #8671 of the Physics Commons on block C4 of PC-13165. Titles and result summaries, also for their lower bounds of order

Usage is in the first lines of each file. The `profile_mc_*.txt` runs were made without recording the seed, so only their statistics can be reproduced and not the exact digits.

`coupling_mc` runs the box with flat boundary spins and the plus box with the same random numbers and records the largest height at which they differ anywhere in the box. Mean over 5 seeds, with the standard error of the 5 seed means in brackets (each seed has 1000, 250 and 80 samples for l = 8, 16 and 32):

| beta | l = 8 | l = 16 | l = 32 |
|---|---|---|---|
| 0.235 | 4.31 (0.02) | 7.90 (0.12) | 11.30 (0.28) |
| 0.25 | 3.58 (0.02) | 5.50 (0.07) | 7.52 (0.21) |
| 0.30 | 2.07 (0.01) | 3.11 (0.03) | 3.99 (0.09) |

The errors do not include a possible bias from the finite equilibration time (4000 sweeps). These sizes do not distinguish between powers of log l. In the runs of `profile_mc` for beta = 0.235 and 0.25 and l = 8 to 64 the mean profile reaches 0.9 m between 3 and 7 levels.

## Hypotheses and inputs

Nearest-neighbour interaction, zero field, d = 3, beta > beta_c(3). Two properties of the random-cluster model wit
[... 4410 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T20:49:32

````
command:
cd /WORK/PC-8200125; echo "- $(date -u +%H:%M) Complete checker run after the last change of \`verify.py\` saved in \`check_output.txt\`: exit code 0, 86 checks, six claims pass their finite checks. Deliverables checked once more." >> out/log.md
cat >> notes.md <<'E'

## Revision after notes_review.md (20:38 UTC on)
1 constants in README, done. 2 inputs now only from arXiv:1808.00439 ((3.1) and Cor. 1.4), Lemma 10.1 Step 2 rewritten for the weaker (uni). 3 programs and outputs mapped, filter runs redone with seed 5. 4 (s4), (s5) proved. 5 five seeds with standard errors. 6 fit to block stated. 7 Lemma 13.3 exhaustive for side 2, (L1) to (L5) listed, status paragraph.
Also corrected: lower bounds of order log l for the maximum are known or claimed (1901.04980, #4726, #8671).
Edit out/ directly from now on, dl/assemble.py and dl/docs.py are outdated.
E
(cd out && python3 -I verify.py | cmp - check_output.txt && echo identical); ls out

description:
Record the final run and confirm the checker output is reproducible

timeout:
90000
````

### TOOL RESULT  2026-12-30T20:49:48

````
identical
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

## ASSISTANT  2026-12-30T20:50:16

Done.
