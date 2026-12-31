# The Robin eigenvalue ratio can increase on convex domains

**Answer: no.** Convexity does not make the ratio of the first two Robin eigenvalues decrease in the parameter. This settles Question 4.6 of Dai and Sun (arXiv 2609.23544) in the negative, in every dimension $`d\ge2`$.

**Example in the plane.** Take the right isosceles triangle with legs $`\pi`$ and cut off the corner at the right angle, $`\Omega_e=\{p,q\gt 0,\ e\lt p+q\lt \pi\}`$ with any $`0\lt e\le1/100`$. This is a convex trapezoid. There is $`\alpha_0`$ such that $`R(\alpha)=\lambda_2(\alpha)/\lambda_1(\alpha)`$ is strictly increasing on $`(\alpha_0,\infty)`$. So $`R(a)\lt R(b)`$ for all $`\alpha_0\lt a\lt b`$.

**Explicit numbers.** On the trapezoid $`Q`$ with vertices $`(\pm25,0),(\pm10,36)`$ one has $`R(1)\lt 2.4024\lt 2.4029\lt R(b)`$ for every $`b\ge1000`$. This is a separate, computer assisted proof with certified bounds.

**Why.** For large $`\alpha`$ one has $`\lambda_k(\alpha)=\lambda_k-D_k/\alpha+o(1/\alpha)`$ with $`D_k`$ the boundary integral of the squared normal derivative of the Dirichlet eigenfunction. On a polygon with an inscribed circle of radius $`r`$, $`D_k=2\lambda_k/r`$ for every $`k`$, so the first order term of the ratio cancels. The cut breaks the tie. The first eigenfunction has flux of order at least $`e^3`$ on the cut side and the second one at most of order $`e^5`$. The sign that results makes the ratio increase.

## Claims

1. For $`0\lt e\le1/100`$ the two lowest Dirichlet eigenvalues of $`\Omega_e`$ are simple, the first is symmetric and at most $`5.04`$, the second is antisymmetric and at most $`10.07`$, and all others are at least $`13`$. (Lemmas 1 and 2. Numbers exact in `verify.py`.)
2. The fluxes on the cut side satisfy $`S_1\ge1.42e^3`$ and $`S_2\le6900e^5`$, so $`S_2\le S_1/2`$ for all $`0\lt e\le1/100`$. (Lemmas 3 to 7. Constants by exact interval arithmetic in `verify.py`.)
3. For every $`0\lt e\le1/100`$ the ratio on $`\Omega_e`$ is strictly increasing for all large $`\alpha`$. (Theorem 1 with $`m=0`$, proved in `proof.md`. The checker only tests it in floating point.)
4. The same holds on $`\Omega_e\times(0,2r)^{d-2}`$ in every dimension $`d\ge3`$, with $`r=\pi(1-1/\sqrt2)`$. (Theorem 1, proved in `proof.md`. The gap condition and the limit formula are exact in `verify.py`.)
5. In every dimension $`d\ge2`$ there is also a strictly convex domain with smooth boundary and $`0\lt a\lt b`$ with $`R(a)\lt R(b)`$. (Theorem 2, proved in `proof.md`.)
6. On $`Q`$, $`R(1)\lt 2.4024\lt 2.4029\lt R(b)`$ for all $`b\ge1000`$. (Theorem 3. Upper bounds by exact rational Rayleigh quotients, lower bounds by nonconforming elements with a verified Cholesky factorization. All numbers are certified in `verify.py`, the lemmas behind them are proved in Section 8 of `proof.md`.)

## Reproduce

`python3 -I verify.py` (numpy, scipy and sympy, about 20 seconds on one core). It prints one line per claim and says there what is exact, what is a floating point test and what rests on the written proof. Claims 1, 2 and 6 rest on certified numbers. The increase in claims 3 and 4 and all of claim 5 rest on the written proof. Seven negative controls must fail and do. The output is in `check_output.txt`.

Illustration, floating point and not certified, for the larger cut $`e=\pi/10`$: $`R\approx1.99386,\ 1.99397,\ 1.99407,\ 1.99412`$ at $`\alpha=40,80,160,320`$, and about $`1.99417`$ in the Dirichlet limit.

## Earlier work

- The question: Dai and Sun, arXiv 2609.23544. They prove strict decrease on boxes and give nonconvex counterexamples to Conjecture B of Laugesen (arXiv 1905.07658). They leave the convex case open.
- Known ingredients: the expansion for large $`\alpha`$ (Ognibene, arXiv 2407.19505, Theorem 1.1) and the identity $`D_k=2\lambda_k/r`$ on polytopes with an inscribed ball (Métras, arXiv 1705.06198, proof of Corollary 1).
- Closest construction found: a public manuscript of Colbrook on a convex domain in $`\mathbb R^3`$ with a small Robin gap at $`\alpha=1`$. It says nothing on the ratio as a function of $`\alpha`$.
- Lower eigenvalue bounds from nonconforming elements are known for related problems (You, Xie and Liu, arXiv 1808.08148, Steklov eigenvalues). The Robin version used here is proved in full.
- New here: the flux comparison on the cut triangle, the explicit pair on $`Q`$, and the negative answer for convex domains in all dimensions.

## What stays open

No numerical value of $`\alpha_0`$ in claims 3 and 4 is given. It is also open which convex domains do have a decreasing ratio.
