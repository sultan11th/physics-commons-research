# Certified bounds on the four-point function of a scalar in unitary 3D CFTs, and on the non-Gaussianity ratio Q of the 3D Ising model

**Related result for PC-10886, block N6. It is not a rung of N6, and the two targets of N6 (certified intervals for lambda_sse and lambda_eee) are not touched.**

Let sigma be a real scalar of dimension Delta_sigma in a unitary conformal field theory in three dimensions with a unique vacuum. Q is the four-point function of sigma divided by the sum of its three Wick products (arXiv:1612.02436). G is the reduced four-point function, with <ssss> = G / (x12 x34)^(2 Delta_sigma).

## Claims

R is the rectangle [0.51811, 0.51820] x [1.41205, 1.41315]. "On R" means: (Delta_sigma, Delta_epsilon) is in R and every other scalar in sigma x sigma has dimension at least 3. No gap is assumed for spin 2 or higher.

1. On R, at the square: 1.76801 < G < 1.76926 and 0.71072 < Q < 0.71126.
2. On R, at the regular tetrahedron: 2.04730 < G < 2.04912 and 0.68243 < Q < 0.68304.
3. On R, for every configuration of four distinct points: Q > 0.682. So the minimum of Q lies in (0.682, 0.68304).
4. No assumption on the spectrum, every configuration: Q > 0.68 if Delta_sigma <= 0.5182, Q > 0.675 if Delta_sigma <= 0.5205, Q > 0.65 if Delta_sigma <= 0.5405.
5. No assumption on the spectrum, every configuration: Q > 0.98 if Delta_sigma <= 0.50002, Q > 0.95 if Delta_sigma <= 0.5002, Q > 0.86 if Delta_sigma <= 0.501, Q > 0.80 if Delta_sigma <= 0.502, Q > 0.75 if Delta_sigma <= 0.505, and Q > 0.70 if Delta_sigma <= 0.51.

All statements hold for every Delta_sigma in the stated closed interval (from 1/2 in claims 4 and 5), not only at sampled points.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy and reads `certificates.json`. One core, about 5 minutes. It prints one line per claim and five negative controls, and exits with 0 only if everything passes. The saved output is `check_output.txt`.

- PASS means that the finitely many polynomial inequalities of `proof.md` were proved in midpoint-radius arithmetic with outward rounding, for the functionals in the certificate file. The search is not rerun.
- The reduction to these inequalities (state expansion, duality, tail, cut, domain) rests on `proof.md`, not on the program.
- `src/crosscheck.py` is an independent test that shares no code with the checker (another block recursion, 60 digits). It tested 2400 random samples and found no violation (`runs/crosscheck.txt`). `src/test_balls.py` compares the enclosures with mpmath. Its output is in `runs/test_balls.txt`.
- `src/` also holds the search code, for information.

## What is new, and the closest earlier results

- **Closest: arXiv:2107.01215.** It establishes numerically that every 3D CFT correlator with Delta_phi = 0.518149 is at least the 3D Ising correlator on the whole Euclidean section, without a gap assumption (eq. (1.4)). It also finds that the correlator with the largest scalar gap is the minimum for Delta_phi up to about d/2 (eq. (1.3)). With the numerical minimum 0.6827 of Q from arXiv:2612.29505, this is the uncertified form of claims 2 to 4. So claim 4 for Delta_sigma <= 0.5182 is the certified interval form of a known numerical statement: 0.68 is proved, 0.6827 is the numerical value. Claim 5 is in the same way the certified form of the numerical lower bound near dimension 1/2. New here: proofs, for whole intervals of Delta_sigma and for all configurations at once.
- arXiv:2612.29505, Figure 10, plots Q over the whole z plane from a numerical spectrum and quotes the minimum 0.6827 at z = e^{±i pi/3}. arXiv:1612.02436 has Q_min near 0.683. These are more precise for the Ising model than claims 2 and 3 but have no error bound. New here: proved two-sided bounds, uniform over R.
- arXiv:2012.10454, eq. (1.5), proves an exact lower bound (generalised free fermion) for every Delta_sigma, on the line z = zbar only. At the square it gives Q >= 0.607 for Delta_sigma = 0.518. Claim 4 gives 0.68 there and covers all configurations, but only up to Delta_sigma = 0.5405. Near coinciding points on the line the analytic bound is the stronger one, because it tends to 1.
- Zenodo 25604724 (abstract read) states a conditional upper bound 2.27204 on G at the square. Claim 1 has 1.76926 under the assumptions of R.
- Zenodo 25496546 and arXiv:2610.20701 certify statements about scalar dimensions with related methods (state polynomials, Bernstein tests). They do not bound the correlator.
- hexagonmath.org 2612.02172 (not refereed) reports that on the critical lattice the fourth cumulant is comparable to the smallest Wick product, with an unspecified constant. The bounds here have explicit numbers and concern conformal field theories.

arXiv:1612.02436 ends with the question "Can one find a lower bound on Q which approaches 1 in the large N limit?" Claim 5 is a step towards it: the bound applies to one component of the O(N) vector, depends only on its dimension, and rises as the dimension goes to 1/2. It applies to a given N only if that dimension is known to be below one of the thresholds, and we do not certify the dimension for any N. We do not prove the limit. Numerically, the upper and lower bounds of arXiv:2107.01215 at the square meet at the free value for dimension 1/2.

## What stays open

- The N6 targets themselves.
- That the minimum of Q is exactly at the regular tetrahedron.
- Certified bounds without a spectrum assumption for Delta_sigma > 0.5405, and a proof that inf Q tends to 1 as Delta_sigma goes to 1/2.
- That the scaling limit of the critical Ising model satisfies the hypotheses, in particular the dimensions in R. The rectangle comes from issue #9800. The theorems do not use that issue, because R is part of the hypothesis.
