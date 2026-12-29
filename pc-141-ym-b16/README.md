# Layered SU(N) lattice Yang-Mills: covariance decay up to interlayer coupling $`1/(400\sqrt N)`$

PC-141, block YM-B16.

**Result.** Take the anisotropic Wilson measure with density $`\exp(N\sum_p\beta_p\mathrm{Re\,Tr}\,U_p)`$ in a free box of $`\mathbb Z^3`$. Let the 12 couplings be arbitrary finite real numbers and let $`|\beta_{13}|,|\beta_{23}|\le 1/(400\sqrt N)`$. Then for every $`N\ge2`$ and all plaquettes $`p,q`$

```math
|\mathrm{Cov}(\mathrm{Tr}U_p,\mathrm{Tr}U_q)|\le4N^2\,2^{-d(p,q)/2}.
```

The earlier results need $`N^2\beta_{13},N^2\beta_{23}\le b_*`$. The best earlier explicit value was $`b_*=0.003072`$ for general $`N`$. The new window is larger than every explicit earlier window at every $`N\ge2`$, and the gain grows like $`N^{3/2}`$.

| $`N`$ | new window for $`N^2\lvert\beta\rvert`$ | Shen | #4786 | #7852 |
|---|---|---|---|---|
| 2 | 0.00707 | 4.2e-9 | 0.002222 | 0.003072 |
| 3 | 0.01299 | 4.2e-9 | 1/375 | 1/260 |
| 4 | 0.02 | 4.2e-9 | 0.002222 | 0.003072 |
| 100 | 2.5 | 4.2e-9 | 0.002222 | 0.003072 |

New values are rounded down. The earlier values are these.

- Shen gives no number. 4.2e-9 is the evaluation of Shen's constant in #4786, rounded up.
- #4786: 0.002222 is the critical value of its method, rounded up. Its clean statement is 1/500. At $`N=3`$ it has 1/375.
- #7852: 0.003072 is quoted as printed there. It is a strict lower bound of the critical value of that method, not a rounded-up value. The interval printed there for its parameter $`z_*`$ puts the critical value below 0.003083, if the conversion $`b=-\frac14\log(1-z/2)`$ of #4786 is used. At $`N=3`$ it has 1/260, and at $`N=5`$ it has 1/315, where the new window is 0.0279.

**In plain words.** A three-dimensional gauge theory is built from flat layers. Inside a layer the coupling may be as strong as one likes. If the coupling between layers is weak, distant parts become independent exponentially fast. We show that the allowed coupling between layers shrinks only like $`N^{-1/2}`$ in the number of colours, not like $`N^{-2}`$.

## Claims

1. Theorem 1 for two horizontal plaquettes: prefactor at most $`1.7823N^2`$ ($`N=2`$), $`3.2179N^2`$ ($`N=3`$), $`3.2249N^2`$ ($`N\ge4`$). The written proof (Sections 1 to 6) reduces this to a chain of numerical inequalities, and the checker certifies the chain.
2. Theorem 1 with vertical plaquettes: at most $`0.4577N^2`$ if exactly one is vertical, at most $`0.0677N^2+4.1166`$ if both are. Same division of work.
3. The Lie-algebra identities behind the bound of order $`\beta^3`$ for the mean of a vertical plaquette (Lemma 2). The written proof covers all $`N`$. The checker only tests random examples in exact arithmetic for $`N=2,\dots,6`$.
4. The geometry of blocks, hulls and enclosed vertices (Lemmas 5 to 7). The written proof covers the general case. The checker only tests examples: all blocks with $`j\le30`$ exactly, and 1500 random clusters.
5. Consistency of the bounds with SU(2) examples that can be computed by series. This is a floating-point test and not part of the proof.
6. In the variable $`N^2|\beta|`$ the new window is at least 0.00707 for every $`N\ge2`$. This is above $`1/250`$, and every explicit earlier value in the table is below $`1/250`$ (exact rational arithmetic).

## Secondary statements, proved in outline only

These are not among the claims above, and the checker does not cover them.

- Theorem 2. The free-boundary infinite-volume limit exists in the window of Theorem 1 and has the same decay (outline in Section 7 of `proof.md`).
- Theorem 3. In every dimension $`n\ge3`$ with one arbitrary plane family the window is $`c_n/\sqrt N`$. The constants $`c_n\gt 0`$ are not explicit (outline in Section 8).

## Reproduce

`python3 -I verify.py` in this folder. Standard library only, about 10 seconds, output in `check_output.txt`. The negative control uses $`c=1/300`$ at $`N=3`$ and must be rejected.

## How the proof works

1. Fix the horizontal links. The vertical links then form a weakly coupled model with curvature $`N/2`$ against a Hessian of size $`N\beta`$. This gives decay of conditional covariances with constants independent of $`N`$ and of the horizontal links.
2. Three integrations by parts show that the traceless part of the mean of a vertical plaquette is $`O(\beta^3)`$, uniformly in $`N`$.
3. So the potential created for the horizontal links splits into local blocks of size $`O(N^2\beta^4)`$ with an exponential tail. This is small when $`\beta\le c/\sqrt N`$ with $`c`$ small.
4. Blocks are marked at random in two replicas, each block is represented by its boundary ring, and the layer integration and replica exchange of Shen apply.

## Closest earlier results and what is new

- H. Shen, arXiv:2611.39042, Theorem 1.1. Window $`N^2\beta\le b_*`$. The replica marks, dual-tree integration and hull exchange are from there.
- Public issue #4786 and public issue #7852. Same power of $`N`$, explicit constants. The link-based hulls are from #4786.
- A. R. Cohen, Zenodo 25644014. SU(2) only, a spectral gap for the Langevin dynamics when the other couplings are below an absolute constant, in dimensions three and four. That absolute constant is not explicit for general boxes, so it cannot be compared with the window here. The record states no covariance bound of the present form.
- Shen, Zhu, Zhu, arXiv:2204.12737. A larger window, uniform in $`N`$, but all couplings must be small.
- New here: the power $`N^{-1/2}`$, a window larger than every explicit earlier one at every $`N\ge2`$, both signs of all couplings, and the method (conditional curvature bound uniform in $`N`$, integration by parts, ring marks).

Shen remarks that large $`N`$ is not the motivation of the paper and points to $`N=2`$ and $`N=3`$. The new window is larger than the explicit earlier ones there too.

**How independent is this?** Only in part. The treatment of the vertical links (Lemmas 1 to 4) is new. The replica marks, the dual-tree integration and the hull exchange follow Shen and #4786 and are proved again here. This is not an audit of Shen's preprint.

## Where to check first

The proof is recent and has not been refereed. The two steps that carry the result are Lemma 2 (the mean of a vertical plaquette is a multiple of the identity up to order $`\beta^3`$) and Lemma 5 (exchange of replicas). A reader who wants to find an error should start there.

## What stays open

Weak coupling in all directions. An audit of Shen's preprint and a formalisation. A window for $`\beta_{13},\beta_{23}`$ independent of $`N`$ with $`\beta_{12}`$ arbitrary. Uniqueness among all DLR measures in the new window. Several strong plane families in the new window. Explicit $`c_n`$ for $`n\ge4`$. No optimality is claimed.
