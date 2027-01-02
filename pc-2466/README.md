# Scalar quadrupole radiation of a comparable-mass binary in the quartic Galileon Vainshtein regime

**Partial result.** For a circular binary (masses m1 + m2 = M, separation a, v = aΩ) with a ≪ 1/Ω ≪ r_V, a ≪ r34 and the extra condition N ≪ 1 (N is the steepening parameter below), the leading quadrupole luminosity is

P2 = (15π/64) s² (3M/(8π M_Pl))^(4/3) Λ4² v² · T(Ω r34, r3/r34), with s = (1 - c0²)² and (2 - 3c0 + c0³)/4 = m1/M (s = 1 for equal masses).

- The condition N = 0.18 aΩ² r3 (r3/r34)^(1/4) ≪ 1 does not follow from a ≪ 1/Ω ≪ r_V. So the formula covers a part of the hierarchy in the question.
- Scales: r34 = (Λ3³/(3Λ4⁴)) (3M/(8π M_Pl))^(1/3) is the quartic-cubic crossover scale and r3 = (M/(18π M_Pl))^(1/3)/Λ3 is the cubic-linear one. The Vainshtein radius of arXiv:2402.05898, eq. 14, is r_V = 1.523 r3.
- T is the transmission factor of one linear radial equation. T → 1 for Ω r34 ≫ 1. T → 1.779... (Ω r34)^(3/2) for Ω r34 ≪ 1 ≪ Ω r3, with the closed form (2π/(3Γ(5/4)²))(√3/2)^(5/2).
- Equal masses against the free field: P2/P2_KG = (675/256)(a/r4)² v^(-4) T, with r4² = r3^(3/2) r34^(1/2) and P2_KG = (1/45)(M/a)v⁸. So the exponent in v at fixed radii is -4 for 1/Ω ≪ r34 and -5/2 for r34 ≪ 1/Ω ≪ r_V.
- The near field is the joint nonlinear field of both bodies. It is not a perturbation of a monopole.
- The absolute normalisation is that of the action in arXiv:1212.5212, eq. 4 (energy flux (3/2) r² K_rr |φ_t φ_r|).

**Comparison with the measured exponent -2.07** (arXiv:2402.05898). Its couplings give r34 = 1.07a, r3 = 13.12a and, at v = 0.2, Ω r34 = 0.21, Ω r3 = 2.6 and N = 0.18. So the run is outside the regime of the formula, between the exponent -5/2 and the unscreened value 0.
Evaluated there, the formula gives fitted exponents from -1.99 (v from 0.1 to 0.2) to -2.45 (v from 0.143 to 0.286). The slope changes inside each window (-1.60 from 0.10 to 0.14, -2.54 from 0.20 to 0.30), and the outer boundary condition of the simulation shifts the fits by up to 0.19. The effect of N on P2 may reach 18 percent at v = 0.2 and is not included.
The value of r34 assumes that the crossover radius 1.67 quoted in that paper is in units of a/2. This is our inference. If it is 1.67a, the fits for the three windows of Section 7 become -2.01, -2.36 and -2.67 in place of -1.99, -2.22 and -2.45.
So -2.07 is compatible with a crossover value and is not one of the two asymptotic exponents. The text of that paper does not give the range of v, so this is not a fit.
For the cubic simulations (arXiv:1808.02165), where the scan values are published, the same T gives the exponents -2.44 and -1.445 (measured -2.49 and -1.44). The absolute ratios there are lower than the formula by a factor of about 3.4, which we do not explain.

## Claims

1. The static two-body field of the quartic term is an exact Monge-Ampere solution for every mass ratio. Its dipole vanishes and its quadrupole is (5/16) E0 a s. Its retarded version E0(t - S) solves the time-dependent quartic equation exactly off the segment between the bodies. (Proved.) The moving bodies keep their charges up to O(v²). (Symmetry argument and numerical test.)
2. With the cubic term the static problem is linear in gradient space, and the static l-modes are exactly (E(r)/E0)^l. For the obstacle problem defined in `proof.md` the quadrupole amplitude changes by at most 460 g a² (g = E0/(3r34), a ≤ 0.15 r34, units E0 = 1). (Proved.) That this obstacle solution is the physical two-particle field is an assumption. It may contain a source on the segment with a share of at most O((a/r34)² ln(r34/a)) of the charge.
3. T tends to 1 and to 1.779... (Ω r34)^(3/2) in the two limits. (Proved, and confirmed by two numerical methods.)
4. The luminosity has the coefficients 15π/64 and 675/256. For Ω r34 ≫ 1 and equal masses the sum over all multipoles is finite, (π/3)E0⁴v²/Λ4⁶, and the quadrupole is 45/64 of it. For small mass ratio the coefficients differ from those of arXiv:1212.5212 by the factors stated below. (Integrals proved, given the matched expansion.)
5. Outside the quartic zone the nonlinear correction is governed by W_r = β W W_u. Its size is N = 0.182... aΩ² r3 (r3/r34)^(1/4) for equal masses, Ω r34 ≫ 1 and r3 ≫ r34. The quadrupole power changes by the factor 1 + (16/15)N + O(N²) there. (Derived and tested numerically, not proved.)
6. The exponents quoted above for the two sets of simulations. (Numerical.)

What `verify.py` tests: claims 1 and 2 by exact algebra (sympy), 40-digit evaluation of the retarded field, a flux integral for the moving charge and a numerical solution of the obstacle problem. Claim 3 by two integrations of the radial equation. Claim 4 by quadrature, by a projection of the retarded field itself at r = 10⁴a for three mass ratios, and by conversion of the published coefficients. Some lines of claim 4 (the constants 675/256, 1/45 and the unit conversions) only check arithmetic. Claim 5 against a numerical second-order solution for l = 0.
A PASS line means that these tests hold in floating point or, for the algebra, exactly. The program does not use interval arithmetic and does not replace the proofs.

## Reproduce

`python3 -I verify.py` (about 35 seconds, needs numpy, scipy, sympy and mpmath). Output in `check_output.txt`. Auxiliary scripts are in `src/`, their logs in `runs/`.

## Hypotheses and what stays open

- Stability of the background needs 2Λ4⁶ ≥ 3Λ3⁶ (known condition, arXiv:0811.2197).
- For 2.08 ≤ r3/r34 < 5.24 (2.08 is the stability bound) the coefficient β of the transport equation is negative for r < 1.1 r34. The fold in the wave is compressive there, and the argument that it opens into a fan does not apply. The correction O(N) has less support in this range. For r3 ≥ 5.24 r34 we have β ≥ 0 at every radius.
- N ≪ 1 is needed. It holds in the limit a → 0 with Ω and the radii fixed, but it does not follow from a ≪ 1/Ω ≪ r_V alone. For N > 1 the characteristics of the leading-order equation cross at a finite radius, and the expansion says nothing beyond it. The luminosity for N of order one or larger is open.
- The composition of the zones is a matched asymptotic expansion with estimated, not proved, error orders O(a/r34) + O(v²) + O(N). An existence theorem for the time-dependent equation is not proved.
- The formula does not reproduce the steep multipole law of the simulation (P4/P2 = 0.044 against 0.0015 from the fit). There a/r34 = 0.93 and the sources have finite width.

## Closest earlier results

- de Rham, Matas and Tolley, arXiv:1212.5212. Linear theory about a monopole gives the same scalings in both orderings, with explicit coefficients: eq. 57, 60 and 83 for the quartic zone and eq. 102 and 103 for r34 ≪ 1/Ω ≪ r_V. The paper states that this expansion breaks down when the quartic term dominates the radiation zone.
  In its conventions (Λ4'⁶ = 9Λ4⁶, r*3 = 1.523 r3, r*4 = r34/1.789, small mass ratio) our coefficient for r34 ≪ 1/Ω ≪ r_V is 0.3969 against 0.1248 from eq. 102. The ratio (16/9)(18/π)^(1/3) comes from sharp matching there and the exact crossover here. For the quartic zone at equal scales it is 0.0932 against 0.7958 from eq. 57. The factor is explained in Section 4 of `proof.md`.
  New here: the joint nonlinear two-body field, the coefficient for every mass ratio, the finite multipole sum, the function T that connects both orderings, and the size of the nonlinear propagation effect.
- Andrews, Chu and Trodden, arXiv:1305.2194. Exact static Green's function about a monopole for the maximally quartic theory (A² = 3B in the notation of `proof.md`), and the breakdown of the expansion about a monopole for close pairs of bodies. It treats static forces, not radiation from two comparable masses.
- Known ingredients: the Monge-Ampere form (arXiv:2405.15035), Legendre duals of Galileons (arXiv:1204.1352, arXiv:1308.2702), vanishing minors for gradients that depend on two parameters (arXiv:1102.1594).
