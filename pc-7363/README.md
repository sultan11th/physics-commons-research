# PC-7363: the cluster complexity has no maximizer, and large complexity does not force a large clustering threshold

**No maximizer of $`\Sigma_d`$ exists, so the answer is no (with a proof).** In the rotationally invariant cavity description of continuous coloring at $`\theta=\pi/10`$, the supremum of $`\Sigma_d`$ over the admissible weights is infinite, already over those with $`\alpha_d(f)\lt 2.5748`$. Other admissible weights have $`\alpha_d\gt 3.398`$, and the flat weight has $`\alpha_d\ge4.5`$. So weights along which $`\Sigma_d`$ tends to its supremum can have thresholds far below those of other weights. Two maximizers are not compared here, because one of them does not exist.

**Theorem.** Let $`k\in\{3,4,5\}`$ and $`\theta\lt \pi/6.1495`$, $`\pi/7.7993`$, $`\pi/9.3654`$ respectively. Cut the circle into $`Q`$ cells. Let $`f_Q`$ be uniform on a suitable symmetric set of about $`Q^{1-1/k}/\log Q`$ cells outside the gap, with an optional flat part of weight at most $`1/\log Q`$ that makes it positive at every allowed distance. Then for $`Q\to\infty`$ the transition of $`f_Q`$ is discontinuous, $`\alpha_d(f_Q)\to a_k`$, and $`\liminf\Sigma_d(f_Q)/\log Q\ge\Phi_k`$.

| k | $`a_k=\min_c c/(2P(\mathrm{Poisson}(c)\ge k))`$ | $`\Phi_k`$ |
|---|---|---|
| 3 | 2.57470 to 2.57471 | 0.06750 to 0.06751 |
| 4 | 3.39963 to 3.39964 | 0.10039 to 0.10040 |
| 5 | 4.18267 to 4.18268 | 0.12678 to 0.12679 |

Taking $`k=4`$ and then $`k=3`$ with a much larger $`Q`$ gives two weights with $`\Sigma_d(f)\gt \Sigma_d(g)`$ and $`\alpha_d(f)\lt \alpha_d(g)`$, both with proved discontinuous transitions.

## Claims
The theorem is proved in `proof.md`. `verify.py` checks the numbers and the computable parts. Its PASS lines mean only the following.

1. The enclosures of $`a_k`$, $`p_k`$, $`\Phi_k`$ in the table (interval arithmetic, rigorous).
2. The hypotheses of the theorem at $`\theta=\pi/10`$, the order of the thresholds and the printed rounding (exact fractions, rigorous).
3. The one-step inequality that excludes an early weak transition (Lemma 6) on 60 random small groups, in floating point with the sum over good children cut at 3. The proof is written.
4. The two properties of the cell sets (Lemma 1) for three explicit sets. Their existence for all large $`Q`$ is proved in writing.
5. A simulation of the estimator of Lemma 7 at $`Q=1000003`$. It survives at $`\alpha=3.0`$ and dies at $`\alpha=2.2`$. This is an illustration.

Claims 1 to 5 have negative controls: a wrong bracket, $`k=6`$, a dropped term, an interval as a set, and $`k=2`$.

## Reproduce
`python3 -I verify.py` (about 10 seconds, needs numpy and mpmath). Output in `check_output.txt`. `src/` has four illustration programs (population dynamics, the estimator, one vertex step, finite sizes), `runs/` their output.

## Idea of the proof
Measure the information about an angle in units of $`\log Q`$. An edge passes at most $`1/k`$ of a unit, and only from a child known to more than $`1-1/k`$ units, so a vertex is located only if $`k`$ children are. This is the rule "at least $`k`$ located children", and $`a_k`$ is its threshold. (In graph language it is the threshold of the $`(k+1)`$-core, not of the $`k`$-core: a vertex of the core needs $`k`$ children and its parent.) A limit argument shows that at the first transition the located vertices are located fully, which gives $`\Sigma_d`$. An early weak branch is excluded by comparing the tail observation with simple channels (reveal with probability $`p`$, otherwise a small edge energy $`y`$) whose parameters contract to zero.

## Relation to earlier work
* The question is posed in Sec. IV.1 of arXiv:2109.13645: "we lack a physical intuition (not to mention a rigorous proof) supporting the fact that the interaction $`f`$ (not to be confused with a free energy) for which $`\alpha_{d}(f)`$ has its maximum should coincide with the function $`f`$ for which also $`\Sigma(\alpha_{d}(f);f)`$ has its maximum."
* Closest earlier result: public issue #18018 (a partial result). It gives the answer "no" numerically, on clock grids with 200 to 3200 states and in one four-parameter family. It uses randomly diluted weights and states, as a conjecture, that $`\Sigma_d`$ is unbounded over bounded weights. New here: a proof that the supremum of $`\Sigma_d`$ over all admissible weights on the circle is infinite. This is a statement about the supremum, not about every weight. Also new are the sparse regime with threshold near 2.5747, proved discontinuity, the growth constants, and proved pairs of weights in opposite order. Not covered here: the setting of the source paper, a fixed clock grid ($`p=200`$), where a maximizer exists. Issue #18018 treats that setting numerically, and this result does not replace it.
* Theorem 2.1 of arXiv:0903.2962 is a non-reconstruction criterion for finite alphabets of the same type as the simple bound for the flat weight.

## What stays open
* Classes with a bound $`f\le K`$, or a fixed clock grid as in the source paper. There the supremum of $`\Sigma_d`$ can be attained, and this proof does not compare the maximizers. For fixed grids only the numerical answer of issue #18018 is available.
* The theorem is asymptotic in $`Q`$, without an explicit $`Q`$. The sizes are given in the next section.
* A large $`\Sigma_d`$ can also occur together with a larger threshold ($`k=4,5`$). Sequences with $`\Sigma_d\to\infty`$ and $`\alpha_d`$ close to its supremum are not ruled out. Only the implication "$`\Sigma_d`$ tends to its supremum, so $`\alpha_d`$ tends to its supremum" is refuted.
* The result is about the cavity (tree) definition used in the question, not about clusters on finite graphs.

## How far away the asymptotic regime is
Floating point numbers for $`k=3`$, $`\theta=\pi/10`$, no part of the proof (`runs/sizes.log`, `runs/dec_*.log`, `runs/pd_k3_*.log`).

| $`Q`$ | $`\vert S\vert`$ | largest Fourier coefficient $`\lambda_*`$ of $`f_S`$, 3 random sets | $`4a_3\lambda_*^2`$ (the proof needs less than 1) |
|---|---|---|---|
| 100003 | 186 | 0.277 to 0.327 | 0.79 to 1.10 |
| 400009 | 420 | 0.205 to 0.214 | 0.43 to 0.47 |
| 1000003 | 722 | 0.162 to 0.169 | 0.27 to 0.30 |
| 16000057 | 3826 | 0.113 to 0.134 | 0.13 to 0.18 |

* In the limit $`\lambda_*`$ is at most $`1/9`$. At $`Q`$ near $`10^5`$ the condition of the extinction step can still fail.
* The estimator at $`Q=1000003`$, $`|S|=800`$ still dies at $`\alpha=2.6`$, above $`a_3=2.5747`$. It survives at 2.75.
* Population dynamics at $`Q\le16001`$ (with larger sets, $`|S|`$ about $`0.95\,Q^{2/3}`$) put the threshold between 2.7 and 3.0.
* At $`\alpha=3.0`$ and $`Q=16001`$ the measured complexity is 0.35(7), while the large-$`Q`$ formula gives $`-0.033\log Q=-0.32`$. So corrections of order 1 still dominate there. The large-$`Q`$ formula is positive only up to between 2.8 and 2.9, close to the threshold.
* The growth of $`\Sigma_d`$ with $`\log Q`$ is therefore not visible at these sizes. It rests on the proof. These runs neither confirm nor contradict it.
