# Evidence against 10/81 for the Gaussian density: a conditional trajectory formula for order-zeta exchange

**Partial result.** Conditional on three unproved semiclassical hypotheses, (H0) to (H2) in `proof.md`, the order-zeta correction to the LDA exchange is

E_x - E_LDA = -(zeta/(8 pi^4)) int d^3x k int dOmega fp int_0^inf dt/(t^2 |X(t)-x|) + o(zeta), k = (3 pi^2 rho)^(1/3),

where X(t) is the classical orbit at the Fermi level in the potential -k^2/2 and the time integral is cut at t = 1/k^2. Under the hypotheses, for u = 0, this equals the gradient term with coefficient 16.4/81 (estimated error 0.06/81), not 10/81. If the hypotheses hold, the 10/81 expansion fails for u = 0. (H2) is the sharp form of an open conjecture (arXiv:2109.02121). The question of the problem is therefore not settled.

Independent of the hypotheses, orbital sums at the exact Gaussian density up to N = 8648 per spin show no sign of 10/81.

## Claims

1. **Proved.** Kinetic minimizers exist for every member, the selected exchange energy is finite, a gapped closed-shell projector is the unique minimizer, and every admissible u satisfies |u| <= 2.5e-5. The first three parts are standard (Harriman 1981, Lieb 1983 as reviewed in arXiv:1912.10424).
2. **Constant of the formula.** The local constant is fixed from the Wigner expansion. With a Yukawa interaction the formula gives 7/81.
3. **Linear response of the formula.** The trajectory integral gives exactly 10/81 for a weak modulation of the uniform gas.
4. **Consistency check, heuristic counting.** The formula matches the logarithmic terms of the harmonic trap and of the Bohr atom, including the ratio 27/10 stated in arXiv:2204.01030. One tension is unresolved: the same counting suggests 21/10 for neutral atoms, while the published conjecture and fit support 27/10. The formula or the counting may be incomplete.
5. **Value of the formula for u = 0 (conditional).** T/L = -8.20 +- 0.03 (estimated error), where 10/81 would be -5. No interval bound exists. The estimated shift for other members of the class is about 1e-4.
6. **Numerical evidence, not a certified enclosure.** The states are eigenprojectors of a discretized operator in a ball of radius 6.8. Their density equals the Gaussian to 1e-9 N at the grid points and to 4.1e-5 N in L1 between them. For the 34 cases the coefficients are between -7.72 and -6.06 for the particle numbers computed (13 to 8648 per spin), none near -5. They do not visibly approach -8.20. A fit to them alone gives -7.8 to -8.0 with standard errors 0.09 to 0.20.

## Reproduce

`python3 -I verify.py` from this folder (numpy, scipy, sympy, mpmath, about half a minute on one core). Claim 6 is checked for all 34 particle numbers from the potentials stored in `cert/`, without rerunning the search. Only the window averages above c = 34 come from the run logs alone. Five wrong inputs are rejected. Output: `check_output.txt`. The program does not test the hypotheses. Raw results are in `runs/`, made by `src/invert.py` (exact density), `src/window.py` (a nearby well) and `src/gauss_traj.py` (orbit integral).

## What stays open

The problem itself. In particular a proof of the hypotheses, a rigorous bound for T/L, orbital sums for u not 0, and the neutral-atom coefficient.
