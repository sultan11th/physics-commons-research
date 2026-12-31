# Four-centre Ricci-flat metrics and six-solitons with two positive phantoms (PC-91568)

**Answer: yes for $`\beta/k_1\gt 0`$, that is on the asymptotically locally flat branch with a positive definite end.** There the two constructions give the same real family. For $`\beta/k_1\lt 0`$, which the formulas also allow, the four-centre metric equals a soliton metric only up to an overall sign. For positive weights ($`\alpha_k\gt 0`$, $`\beta\gt 0`$) the parameter map below already follows from arXiv:2610.41875 (Andersson, Dahl, Nilsson, Theorems 7.3(b) and 8.5 at degree index 1), once the metric there is recognised as the $`n`$-centre metric. That paper does not make this identification.

The map is explicit. With $`C_5=C_6=1`$, $`p_k=z_k`$ for $`k\le4`$, $`h_k=(z_k-p_5)(z_k-p_6)`$ and $`D'_k=\prod_{l\ne k}(z_k-z_l)`$,

```math
\alpha_k=-\beta\,\frac{h_k}{D'_k}\,\frac{1+C_k}{1-C_k},\qquad C_k=\frac{\alpha_kD'_k+\beta h_k}{\alpha_kD'_k-\beta h_k}.
```

The coordinates $`(\rho,z)`$ are the same on both sides. With $`\kappa=\sqrt{\beta/k_1}`$ and $`s_0=p_5+p_6-\sum z_k`$ the Killing coordinates are $`\tau_4=\kappa(\tau-s_0\phi)`$ and $`\phi_4=-\phi/\kappa`$. The base factors agree with $`k_2^2=2^{10}k_0k_1\beta^{-3}\prod_k(1-C_k)^2\prod_{k\lt l}(z_k-z_l)^2(p_5-p_6)^2`$.

The same proof covers every number of centres and the case $`\beta=0`$. So the conjecture in section 5.2 of arXiv:2608.14410 holds in both parts, with $`\beta/k_1\gt 0`$ in the first part. In the range that paper considers ($`\alpha_k\ge0`$, $`\beta\ge0`$, $`k_1\gt 0`$) this is close to a corollary of arXiv:2610.41875. The steps beyond it are listed below.

## Claims

1. **Killing part.** The matrix $`G`$ of the soliton metric with $`n`$ free real $`C_k\ne1`$ and $`n-2`$ positive phantoms equals that of the $`n`$-centre metric under the map above, for all $`n\ge2`$ and all real signs. It is defined exactly where $`L\ne0`$ and $`W\ne0`$. (Theorem 1. A negative phantom $`C_k=-1`$ is a centre with $`\alpha_k=0`$, which gives the case $`n=1`$.)
2. **Base factor.** $`f`$ agrees with an explicit constant. For $`n`$ centres the power of 2 is $`2(n^2-3n+1)`$. (Theorem 1)
3. **Real domains and redundancy.** Every real four-centre metric with $`\alpha_k\ne0`$, $`\sum\alpha_k\ne0`$, $`\beta/k_1\gt 0`$ is reached. The phantom positions $`p_5,p_6`$ are two redundant parameters. They can be any distinct points off the $`z_k`$ with $`\beta h_k\ne\alpha_kD'_k`$. (Theorem 2, parts 1 and 2)
4. **Signs.** Positive definite patches have $`k_0\gt 0`$. The metric is positive definite on the whole half-plane if and only if $`h_kD'_k(1+C_k)/(1-C_k)\lt 0`$ for all $`k`$, when all $`z_k`$ are genuine turning points. For $`\beta/k_1\lt 0`$ the four-centre metric is minus a soliton metric, its end is negative definite, and it is not equivalent to a soliton metric of the class. Such data can still have positive definite patches, near a centre with $`\alpha_k/\beta\lt 0`$. (Theorem 2, parts 3 to 5)
5. **The case $`\beta=0`$.** The $`n`$-centre metric with $`\beta=0`$ is the soliton metric with $`2n-3`$ solitons and $`n-3`$ positive phantoms, with explicit map and constant. (Theorem 3 and Corollary 4)
6. **Orientation.** The changes of Killing basis have determinant $`-1`$. For positive phantoms and positive definite patches the type D side belongs to the orientation $`-d\tau\wedge d\phi\wedge d\rho\wedge dz`$ of the soliton coordinates. This is also the side on which the Weyl tensor vanishes for the classes $`(n,0)`$ and $`(n,1)`$. So the identification agrees with the orientations of Table 1 of arXiv:2608.14410. (Proposition 10. That the $`n`$-centre metric is of type D on the side of its two-form is quoted from arXiv:2608.14410.)

All claims are proved in `proof.md` for all parameters, apart from the quoted fact named in claim 6. The proof is algebraic and has no numerical step. `verify.py` tests instances of each claim from the published formulas.

## How to reproduce

`python3 -I verify.py` (needs mpmath, about 2 seconds). The output is in `check_output.txt`. Claims 1, 2 and 5 are tested in exact rational arithmetic, and for $`n=4`$ also at random points modulo $`2^{61}-1`$. Claim 3 is tested with 80 digits. Claim 6 is tested by computing the curvature tensor of soliton metrics with up to four free solitons, which also confirms that they are Ricci-flat. Three negative controls (wrong phantom sign, missing shift, wrong constant) must fail and do.
`python3 -I src/lemma_checks.py verify.py` tests the displayed formulas inside the proofs of Theorems 1 and 3, exactly, including the determinants. Its output is in `runs/lemma_checks.txt`.

## Closest earlier results

- arXiv:2610.41875 (Andersson, Dahl, Nilsson), Theorem 7.3, Theorem 8.5, Proposition 8.7 and Proposition 10.2. For positive weights and degree index 1 these results contain the parameter map, the count of phantoms and the freedom to move them. So for $`\alpha_k\gt 0`$, $`\beta\gt 0`$ the identification follows from that paper, once its metric is recognised as the $`n`$-centre metric. It does not mention the conjecture. Its Proposition 11.3 gives the multi-centre Gibbons-Hawking and Taub-NUT metrics as solitons, which are the classes $`(n,1)`$ and $`(n,0)`$ of claim 6.
- arXiv:2507.15284 (Li, Sun), Theorems 7.4 and 7.9, characterises the same positive family by its rod structure.
- arXiv:2608.14410 (Chen) poses the question and settles $`n\le3`$.

New here are the statement for Chen's metrics, all real signs, the exact parameter domains, the case $`\beta/k_1\lt 0`$, the constants and coordinate changes, the check of the orientation, and a short direct proof.

## What stays open

Nothing in the question as stated. Both signs of $`\beta/k_1`$ are settled. The result is about local metrics. Periods of the Killing coordinates and conical singularities are not discussed, as in the question. Data with $`\sum\alpha_k=0`$ satisfy the same identity but do not belong to the branch of the question.
