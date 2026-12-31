# All-orders correction exponent at infinite dimension: the conjectured fraction is wrong, the exact formula is a square root

**Answer: no.** In the leading term as $`d\to\infty`$ the formal series of $`\omega`$ is, to all orders in $`\epsilon`$, the Taylor series of

```math
\omega(\epsilon)=1+\frac{\epsilon}{3}-\frac13\sqrt{9-30\epsilon+13\epsilon^2}
```

which is the root with $`\omega(0)=0`$ of $`3\omega^2-2(3+\epsilon)\omega+4\epsilon(3-\epsilon)=0`$.

| order | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| exact | 2 | 2/3 | 10/9 | 56/27 | 340/81 | **2186/243** | 14650/729 |
| conjecture | 2 | 2/3 | 10/9 | 56/27 | 340/81 | **2168/243** | 14200/729 |

The conjecture was fitted to five orders. It fails at the next one. With $`\omega=2\epsilon+\frac23\epsilon^2f(\epsilon/3)`$ the exact f obeys $`f=1+5xf+3x^2f^2`$. This explains why its coefficients 1, 5, 28, 170, 1093, 7325, ... are integers.

## Why
At $`d=\infty`$ all loop momenta are orthogonal. The pressure terms and all cyclic contractions then vanish in the response function at order $`p^2`$. The remaining diagrams sum to one ordinary differential equation,
$`D''=2\tau\phi(D)`$ with $`\phi(D)=u_0\nu_0^3\int_m^\infty k^{3-2\epsilon}e^{-k^2D}dk`$, $`D(0)=0`$, $`D'(0)=2\nu_0`$, and the effective viscosity is $`D'(\infty)/2`$. The beta function is the flow on an invariant curve of a planar system. $`\omega`$ is an eigenvalue at its fixed point.

## Claims
1. The closed equation is exact at leading order in large d (Theorem 1). Proved in `proof.md`, Sections 1 to 3. The checker compares it with all diagrams with 1, 2, 3 loops, full pressure projectors included, at random orthogonal momenta modulo the prime $`2^{61}-1`$. The run in `runs/enum4.log` does the same for all 835744 diagrams with 4 loops.
2. The exponent is the formula above to all orders, for every coupling related to this one by a regular change (Theorem 2). Proved in Section 4. The checker recomputes the series from the beta function in fractions through order 9.
3. The answer to the question is no. The first difference is at $`\epsilon^6`$, 2186/243 against 2168/243. Follows from claim 2, checked in fractions.
4. The closed equation reproduces the published four-loop $`\gamma_\nu`$ of arXiv 2406.14575 in its own scheme. High precision numerics, not part of the proof. The four-loop number is 0.02581008, published 0.02581007.
5. The power counting behind the limit $`d\to\infty`$ (Lemma 1, uniform bound). Proved in Section 1. The checker tests its combinatorial identity exactly in 276916 cases with up to 3 loops. It also computes the directional averages at finite d for all 216 two-loop cases (floating point, d = 14 and 200). They obey the bound and approach the orthogonal value like 1/d. A larger table is in `runs/finite_d.log`.
6. Illustration in floating point: the flow approaches the fixed point with the exponent of the formula, not of the conjecture (at $`\epsilon=0.34`$ the slopes 0.9268, 0.9284, 0.9292 extrapolate to 0.9299, formula 0.9299, conjecture 0.9038).

## How to reproduce
`python3 -I verify.py` (under one minute on one core, needs mpmath, numpy, scipy). It includes three negative controls. The output is in `check_output.txt`. The longer runs are described in `src/README.txt`.

## Conventions and hypotheses
Formal power series in the coupling. The limit $`d\to\infty`$ is taken first at fixed $`\epsilon\gt 0`$ in each perturbative coefficient, and $`\epsilon`$ is expanded afterwards, as in the papers that computed the first five orders. The infrared cutoff is the sharp one of arXiv 2406.14575.

The papers that pose the question define the leading term in d by the rule of orthogonal loop momenta. With that definition the answer does not depend on Lemma 1. Lemma 1 adds the proof that the rule is the true limit of each coefficient.

Theorem 2 is proved in the scheme of arXiv 2406.14575 and for every regular change of its coupling. The transfer to any other scheme, for example the one of arXiv 2610.01507, uses the standard fact that the model is multiplicatively renormalisable with counterterms independent of the infrared cutoff. This fact is cited, not proved here (`proof.md`, Section 5, Remark 2).

## Closest earlier results
- arXiv 2610.01507 computed $`\omega`$ to five loops and proposed the fraction (eq. 13). It says: "Although it is not a rigorously established result, it continues the integer pattern of the expansion coefficients to higher orders". It has no sixth order and no proof.
- arXiv 2406.14575 has the four-loop result. arXiv 0809.1289 has the three-loop result and says that the exact solution at $`d=\infty`$ was not found but "is not an impossible task". It also guessed a closed form from three loops, $`\omega=2\epsilon(1-4\epsilon/3)/(1-5\epsilon/3)`$ (eq. 3.25). That guess already fails at four loops: its $`\epsilon^4`$ coefficient is 50/27 and the correct one is 56/27.
- New here: the closed equation with proof, the exact $`\omega`$, the sixth and all higher orders, and the refutation of the conjecture.
- Related: Falkovich, Kazakov and Lebedev (Physica A 249, 36, 1998) used large d for tracer dispersion in a given smooth random flow. Fournier, Frisch and Rose (J. Phys. A 11, 187, 1978) state that incompressibility does not drop out at infinite d. Section 2 of the proof explains why this is consistent.

## What stays open
Corrections in 1/d, finite d, and any use of the formula at $`\epsilon=2`$. The series converges only for $`|\epsilon|\lt (15-6\sqrt3)/13`$, about 0.3544. The opposite order of the limits (expand in $`\epsilon`$ at finite d, then $`d\to\infty`$) is not treated.

## Note on diagram counts
The numbers of contributing diagrams, 1, 6, 83, 1692, agree with arXiv 2406.14575. Our totals are 4, 120, 8160, 835744, and a generating function (`src/count.py`) gives the same totals and 112784256 at five loops. The paper prints 4, 120, 4080, 417872. From three loops on this is exactly one half of ours. One half of our five-loop total is 56392128, in line with "more than 56 million diagrams" in arXiv 2610.01507. So the papers seem to count the diagrams in pairs from three loops on. They do not say so, and we do not know the reason. No result here depends on the totals.
