# liminf nu >= 3/(d+2) for the Ising model and for lattice phi^4 at every coupling

Here liminf nu means the lower limit of log xi / log(1/distance to the critical point). It is defined whether or not nu exists.

PC-10886, block B1. This is a partial result. It does not prove that the critical exponents exist. It proves a lower bound on the growth of the correlation length that holds at every point below criticality, whether or not the exponents exist. Only the Ising statements concern the model of block B1. The phi^4 statements are for a different model.

**Closest earlier result.** #10056, thermal.md, (D1), states a larger number for 3D Ising, nu >= 3/(6-p) with p > 1.029, about 0.6035. It works at criticality and uses the existence of the exponents, which rests there on a large unrefereed archive. The bound here is smaller and needs no such input.

**Result.** Let xi be the correlation length and chi the susceptibility on Z^d, d >= 2, nearest neighbours.
- Ising, all 0 < beta < beta_c: `(log(beta_c/beta))^3 * chi * (1+xi)^d >= 2 c_d` and `chi <= (1+xi)^2/beta`.
- phi^4 with weight exp(-sum(lambda phi^4/24 + r phi^2/2) + sum_edges phi_x phi_y), all lambda > 0 and r > r_c(lambda), where r_c(lambda) is finite (Lemma 4.0): `(r-r_c)^3 * chi * (1+xi)^d >= c_d * lambda` and `chi <= (1+xi)^2`.
- So liminf nu >= 3/(d+2). This is 3/5 in d=3 and 3/4 in d=2. The constant is explicit: c_d = 1/(48 (4 d d! 20^d + 1)), with c_3 >= 3.6e-8 and c_2 >= 3.2e-6.
- No existence of exponents, no scaling limit and no numerical input is used.

Earlier bounds in d=3 that do not assume that nu exists: the classical nu >= 1/2 (from gamma >= 1 and gamma <= 2 nu), and nu >= 1/(2 - 10^-11), about 0.5000000000025, in #8921 (block P4, accepted, unrefereed). The expected value is about 0.630.

## Claims

1. (Theorem 1) Cubic inequality for finite Ising ferromagnets in local form. Known, proved again here.
2. (Theorem 2) Cubic inequality for phi^4 on every finite graph: -U4(Y,Y,Y,Y) >= sum_x lambda_x D_x^3 / <phi_x Y>^2 with D_x = -d<Y^2>/dr_x. The constant 1 is optimal (tree level).
3. (Theorem 3) Plane sums: q(n+m) <= 2 q(n) q(m) below criticality, for Ising (known) and phi^4.
4. (Theorem 4) The main bounds above. Corollary 5.5: for phi^4 on a lattice of spacing eps the bound reads (m^2 - m_c^2(eps))^3 chi (eps+xi)^d >= c_d lambda, with the same constant for every eps.
5. (Theorem 5) For phi^4 at every lambda, r and t > 0: m_+(r-t) <= e m(r, 1.0607 t^(3/2)/sqrt(lambda)), exact constant 3/(2 sqrt(2)). The same proof gives m_+(beta') <= e m(beta, (3/4) t^(3/2)) for Ising with t = log(beta'/beta) > 0. The Ising case is known (Wang, (9.6)). With the critical isotherm of #8921 it gives m_+ <= C (beta-beta_c)^(3/10) just above beta_c for 3D Ising.

All theorems are proved in `proof.md`. `verify.py` checks the algebra and the constants exactly and tests the inequalities on examples.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about 5 seconds, output in `check_output.txt`). Every claim has a negative control.

## What was known, and what is new

- The cubic inequality, the deletion lemma and the remainders of Section 1 are due to Yunkang Wang (hexagon 2612.07776, Section 9, Theorem 9.1). The local form with weights is (D2) in #10056 (thermal.md).
- **Claim 5 for Ising is not new.** Lemma 6.1 for Ising is the first part of Wang's (9.1). His (9.6) is the comparison m(K2,h) <= exp(h^(-2/3) log(K2/K1)) m(K1,h), which gives the field t^(3/2). His proof gives the constant 3/4 used here. Corollary 6.4 is (9.6) together with the isotherm of #8921. An unconditional bound with a much smaller exponent, m_+(beta_c+t) <= C t^g for g < 1/176257, is in Demin (Zenodo 25154316). The plane-sum bound is due to Shuyang Xu (Zenodo 25594436) and is (W1) in #10056. The deletion lemma behind it is (F4) in #10056.
- If the exponents exist, gamma + d nu >= 3 follows in two lines from the cubic inequality and Schrader's relation 2 Delta_4 <= d nu + gamma (Phys. Rev. B 14, 172, 1976).
- The weaker statement limsup nu >= 3/(d+2) follows in a few lines from the cubic inequality (Wang, (10.2)) and the classical bounds -u4 <= C xi^d chi^2 and chi <= C xi^2 (Remark 5.6). The step to the liminf needs a control of the growth of xi, and this comes from the plane-sum bound of Xu and #10056 (W1).
- #10056 (D1) also has a magnetization exponent above 3/10 for 3D Ising, under the existence of the exponents.
- New here: the step from the differential inequality to a pointwise bound (and so to the liminf) for every temperature below criticality, for all d >= 2, with explicit constants and without critical input. The phi^4 inequality with its optimal constant, and nu >= 3/(d+2) for phi^4 at every coupling, uniformly in the lattice spacing. The phi^4 case of claim 5, and a proof of the comparison without the Lee-Yang theorem (Remark 6.3, weaker constant). A short proof of chi <= (1+xi)^2/J.

## What stays open

- Existence of eta, nu and the magnetization exponent as limits (the goal of block B1).
- Any value above 3/5 without further input. In d=3 the argument combines chi <= C xi^(2-eta) with chi xi^3 >= c t^(-3), and we do not see how it could give more than 3/(5-eta). This is a remark, not a theorem.
- For phi^4 the critical point is approached in r at fixed lambda. Other paths are not treated. Convergence to a continuum limit is not proved.
- In d >= 4 the value nu = 1/2 was known (arXiv 2404.05700), and in d = 2 Ising has nu = 1.
