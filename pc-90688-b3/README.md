# Rotation error of order R^-2 for the spin and the energy of the 3D Ising model

Setting: PC-90688, block B3 (rotational invariance of the scaling limit). This is a partial result. It settles the size of the rotation error for two-point functions. It does not treat all correlations of the limit.

## Result

Let G be the two-point function of the spin of the nearest-neighbour Ising model on Z^3, or the covariance of the energy field (sum of the six bonds at a site). Let X_R be the sum of G over the box |x_i| <= R. For every β <= β_c, with constants that do not depend on β or R:

- |G(x) - G(y)| <= C X_R / R^5 for all lattice points with |x| = |y| = R. In the units X_R/R^3 of the earlier results the error is R^-2. The earlier exponents were below 1/6 (#4785) and below 3/4 (#9042).
- For a smooth test function ψ of compact support and every rotation O, the sum of G(x)[ψ(Ox/R) - ψ(x/R)] is at most C_ψ X_R / R^2. So every two-point scaling limit is rotation invariant, and the distance to invariance at scale R is of order R^-2 before any limit is taken.
- At β_c the spin satisfies |G(x)/G(y) - 1| <= C/R.

The reason is a bound in Fourier space. For every two-point function that is reflection positive in the coordinate mirrors and the diagonal mirrors, log S varies by at most 0.384 ρ² on a circle of radius ρ <= 1/2 in a coordinate plane. The power 2 is the best possible for this class of kernels.

## Claims

1. Class K_0 (site mirrors only): max log S - min log S <= 0.384 ρ² on circles of radius ρ <= 1/2 in every coordinate plane, and |log S(k) - log S(k')| <= 0.768 (d-1)|k|² for |k| = |k'| <= 1/2, for every d >= 2. No larger power holds uniformly in the class. The constant in the first bound cannot be below 1/24, and for d = 2 not below 1/12.
2. The derivatives lose nothing: log S(k) = F(|k|) + D(k) with |∂^α D(k)| <= C|k|^(2-|α|) for all α.
3. With the bond mirrors in addition and d >= 3: G(x) = g(|x|) + O(X_R/R^(d+2)) at |x| = R with a smooth g. The smeared error is at most C_ψ X_R/R² for d >= 2. The power is optimal in the class for d = 3.
4. Ising spin, d >= 3, all β <= β_c: claim 3 holds with constants that depend only on d. For β < β_c claims 1 and 2 hold too. For d = 3 at β_c the ratio G(x)/G(y) is 1 + O(1/R).
5. Ising energy, d = 3: |S(k) - S(k')| <= C|k|²(S(k) + K) for β < β_c with one constant K for all β, and claim 3 holds for all β <= β_c.

All five are proved in `proof.md`. The pointwise bounds in claims 3, 4 and 5 use claim 2. The smeared bounds, and with them the statement on scaling limits, use only claim 1 and its version for delayed kernels. The bond mirrors are used only for real space.

## Idea of the proof

On every line in momentum space, in the axial and in the diagonal direction, S is an average of Poisson kernels with positive weights. Such an average has no zeros off the cuts, and the imaginary part of its logarithm is at most π. The two families of slices cover a complex circle of radius ρ up to height Y with e^(4Y) = 42/ρ². The harmonics of the angle are multiples of 4, so the first one is at most of order e^(-4Y), which is ρ²/42. Using log S in place of S is what gives the power 2 instead of 1.

## Reproduce

`python3 -I verify.py` (numpy and scipy, one core, a few seconds). The output is stored in `check_output.txt`.

- `[exact]` lines check the explicit constants of claim 1 in rational arithmetic.
- `[numerical]` lines test the statements on kernels that satisfy the hypotheses, and on the 2D Ising model on a cylinder.
- For claim 2 there are also tests of the single steps of its proof: the angle bound of Lemma 5, the decay of the harmonics (Step 3), and the norm equivalence and the bound at complex radii and angles (Step 5).
- `[Monte Carlo]` lines test claim 2 on the structure factor of the 3D Ising model at β = 0.2 (L = 40, `runs/ising_sk.txt`, program `src/ising_sk.cpp`), and claims 4 and 5 on simulation data at β_c (L = 48, `runs/ising_mc.txt`, program `src/ising_mc.cpp`). For the energy at R = 9 the statistical error (0.060) is almost as large as the value (0.070), so that point says little.
- PASS means that these tests passed. The theorems rest on the written proof, not on the tests. The Monte Carlo data are an illustration only.
- `src/lemma_tests.py` tests the two lemmas on slices and on the complex circle at random points (output `runs/lemma_tests.txt`).

## Closest earlier results

- S. Xu, Zenodo 25711174 (28 December 2026): relative error of order s on Fourier circles of radius s, with the tube and the growing strip that we also use (Theorem 1.1). Theorem 1.2 there bounds a different quantity: the inverse correlation length depends on the direction by a relative amount of at most C a² log(e/a), where a is the axial mass, and the power 2 is optimal for it. We do not treat that quantity. New here is not only the power 2. The derivative bounds without loss, the exact order R^-2 in real space, the energy field and the constants uniform up to β_c are not there.
- Issues #4785 and #9042: exponents below 1/6 and below 3/4 in real space, for spin and energy, in the units X_R/R^3.
- Qiu, arXiv:2611.35889 and arXiv:2612.26587: rotation invariance of limits of two-point and of all spin correlations, without a rate.
- Huang, hexagonmath.org/2612.02399v2, Theorem 6.2 (unrefereed): an error R^-α with an unspecified α > 0, which may depend on the number of spins and on the compact set of configurations, for all spin correlations at β_c.
- Campostrini, Pelissetto, Rossi and Vicari, arXiv:cond-mat/9705086: a non-rigorous value close to 2 for the anisotropy exponent. Our bound has the same power.

## What stays open

- A rate for correlations of three or more fields, and mixed correlations. This is the open rest of the block.
- Existence and uniqueness of the scaling limit.
- For the energy, an error relative to G(R) itself at every scale. We have it only at scales where X_R <= C R^3 G(R e_1).
- Optimality of the power 2 for the Ising model itself. It is proved only in the class of kernels.
- The best constant in claim 1.
