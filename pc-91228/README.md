# Uniform sup-norm stability of Gaussian charge equilibration (QEq) in three dimensions

**Question.** Is the neutral QEq response matrix G = (PAP)^+, A = diag(eta) + J, bounded in the norm max_i sum_j |G_ij| by a constant that depends only on theta = (r_min, sigma_min, sigma_max, eta_min, eta_max), for all N and all hard-core configurations?

**Answer: Yes, for every theta.** With rho = min(r_min/2, sigma_min) and
A_0 = max(1, 4.05 sigma_max^5 / (eta_min sigma_min^3 rho^3)),

    max_i sum_j |G_ij|  <=  C(theta) = 1/eta_min + 540 sqrt(sigma_max/eta_min) A_0^(5/4)

for every N >= 2 and every admissible configuration. The constant does not use eta_max. Voids, surfaces, clusters, isolated atoms and mixed parameters are all covered. The full proof is in `proof.md`.

**What carries the result.** The theorem rests on the written analysis in `proof.md`, Sections 1 to 7, and must be judged by reading it. The numerical tests stay far below C(theta). They can expose a gross error, but they cannot probe the bound or the limit of large N.

**Consequence.** A uniform error eps in the electronegativities changes every charge by at most C(theta) eps, whatever the system size is.

## Method in four lines

1. The potential psi (with the Lagrange multiplier added) solves a Schrödinger equation with a nonlocal positive potential. The maximum principle fails for it.
2. Test this equation with Gamma psi. Gamma > 0 solves a local Schrödinger equation with small coupling and zero flux at infinity, centred at the atom of interest.
3. Gamma varies slowly, so the nonlocal error terms are absorbed by a weighted Poincaré inequality.
4. The flux balance of Gamma gives 4 pi sum_i Gamma_i/eta_i = int s exactly. This makes the source term finite independently of N and of the arrangement.

## Claims

1. **Theorem.** The bound above. Proved in `proof.md`, Sections 1 to 7. The program tests it on 16 structured configurations (up to 2109 atoms) and 1500 random instances with extreme parameters. The computed norm is at most 0.0004 C(theta) in the first set and at most 0.002 C(theta) in the second.
2. **Constants.** All scalar inequalities behind the number 540 hold. Checked rigorously in interval arithmetic.
3. **Density bound (Lemma 1).** 4 pi sum_i g_i(x)/eta_i <= 4.05 (sigma_max/sigma_min)^3/(eta_min rho^3). Proved, and tested on 60 lattices.
4. **Weight (Lemma 4).** Gamma >= v, |grad Gamma| <= 9.7 m Gamma, and the flux identity. Proved. The algebraic identities are checked symbolically, and the lemma is tested on 9 radial cases in the whole space.
5. **Weighted energy identity and Poincaré lemma (Lemmas 5 and 6).** Proved. Tested in a periodic three-dimensional analogue and by quadrature.
6. **Corollaries.** The same constant bounds the matrix A^-1. For two equal atoms the norm is 1/(eta + J_11 - J_12), which tends to 1/eta as the distance tends to 0. Proved, and tested.

A line `CLAIM n: PASS` says in words whether it is a rigorous check or a floating-point test.

**Remark.** For a given configuration A_0 may be replaced by max(1, sigma_max^2 sup V) with V = 4 pi sum_i g_i/eta_i. This is never larger, and it is smaller for dilute systems. See the end of Section 8 of `proof.md`.

## Reproduce

    python3 -I verify.py

It takes well under a minute on one core and needs numpy, scipy, sympy and mpmath. The saved output is `check_output.txt`. Negative controls: the bound 2/eta_min is violated, two wrong values of the parameter c fail, a weight that decays at infinity breaks the flux identity, and a potential that is wrong by 1 percent breaks the energy identity.

## Closest earlier results

- B. Niethammer and J. J. L. Velázquez, Screening in Interacting Particle Systems (doi 10.1007/s00205-005-0401-6), Theorem 3.2. Exponential screening for irregular grounded balls. It needs a lower bound on the capacity density in every unit cube, and it uses the maximum principle.
- R. Höfer and J. J. L. Velázquez, arXiv:1603.06750, Lemma 4.13 and Remark 4.14. Screening by an energy argument without the maximum principle, for a periodic lattice of grounded balls. The lemma states decay to zero with the distance. The authors describe such estimates as exponential in their closing section.
- F. Nazar and C. Ortner, arXiv:1509.06753. Energy estimates with slowly varying weights for the Thomas-Fermi-von Weizsäcker model, under a lower density condition.

New here: no lower density condition and no periodicity, the smeared (nonlocal) charge equilibration operator for which the maximum principle fails, the neutrality constraint, the weight with its exact flux identity, and an explicit constant. For the QEq matrix the problem statement lists only the bound sqrt(N)/eta_min.

## What stays open

The stated question is settled. The constant is far from sharp. The optimal dependence on eta_min and r_min, and decay rates of G_ij in the distance for general configurations, are not treated.
