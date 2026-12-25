# Weak contracted Bianchi identity for static Einstein-BLTP point charges (PC-8119)

**Answer.** For Amorim's static point charges the weak contracted Bianchi identity holds when the bare mass is strictly negative and fails when it is zero.
The second part refers to the excision formulation of the question, where test fields are smooth up to the inner boundary and may have a nonzero radial component there. For test fields smooth through a filled-in center at zero bare mass, the flux
and the integral over {r > eps} do tend to 0, but in general only as a conditionally convergent limit.

- M_bare < 0: the pairing of G with every compactly supported test field smooth up to the center is absolutely integrable, the tube flux is O(r), and the integral is 0.
- M_bare = 0: if the total radial component of the test field on the inner boundary is not zero, the tube flux diverges and the pairing is not integrable. The rate is r^(-delta+o(1)) for a test field smooth in the area radius r (proved for g <= 1/7 and beta <= 2 near the center, which contains Amorim's family), where delta in (0,1)
  solves g = delta(1+delta)^2/(1+delta^2)^2 and g = G Q^2 kappa^2/c^4.
- M_bare = 0, exact class: a test field smooth up to the excised boundary has an absolutely integrable pairing if and only if its radial component vanishes on the whole boundary. For fields smooth through a filled-in center the flux always
  tends to 0, but the pairing is absolutely integrable only if the spatial part of the field vanishes at the center.

## Claims

1. Exact Einstein tensor of the reduced system, and the pairing density is a divergence (symbolic check).
2. Negative bare mass, every g > 0: integrable pairing, vanishing flux, zero integral (Theorem A).
3. Zero bare mass, every g > 0, beta bounded near the center: exp(alpha) and the flux are unbounded, so the identity fails, in the area radius and in the isotropic radius (Theorem B).
4. Zero bare mass, g <= 1/7, beta <= 2 near the center (this contains Amorim's family): every solution converges to the closed-form limits, with beta -> 1 + delta^2 (Theorem C, first part). For the solutions built in Amorim's thesis these limits were known.
5. Zero bare mass: the exact classes of test fields listed above, in the area radius r and in the isotropic radius rho (Theorem C, second part).

Claims 2 to 5 are proved in `proof.md`. The algebra and the constants of the proof are checked exactly in `verify.py`. The same program solves the field equations numerically by a method that does not use the predicted limits,
and tests every claim on these solutions. The numerical part is a floating-point test and not a part of the proof.

**Existence.** Solutions are known to exist only for g below Amorim's threshold g_0, which depends on the bare mass (his explicit value is 2*10^-4 at zero bare mass). Claims 2 to 4 for larger g are conditional: they hold for any solution that exists.
The runs of `verify.py` with g from 0.02 to 2 are numerical solutions, and their existence is not proved.

## Reproduce

`python3 -I verify.py` (Python 3.12 with numpy, scipy, sympy, about 10 seconds). The saved output is `check_output.txt`.

## Closest earlier results and what is new

Negative bare mass is a corollary of Theorem 1.1 of arXiv:1901.00813 with the estimates of arXiv:2508.06270. Added here: a direct proof without smallness of g, and the leading flux.

Zero bare mass. The closest earlier results are:

- É. Amorim, Two Problems in Mathematical Physics, PhD thesis, Rutgers University, 2021, https://doi.org/10.7282/t3-czsg-4t42, Section 1.5. For the zero bare mass solutions built there (0 < g < 1/60) it already gives the exact exponent of exp(alpha) and the limits of beta, chi'/r and (1-chi)/r^2 at the center:
  equation (1.5.22) together with (1.5.2) and (1.5.172). In its notation g is epsilon, and Y = -(1+delta^2)/(1+delta) gives epsilon Y^2 = delta and X = 1 + delta^2, the formulas used here.
  It even shows that r^delta exp(alpha) has a finite positive limit. For these solutions the divergence of the tube flux follows directly from these asymptotics and the flux formula (6) of `proof.md`.
  The thesis does not discuss the weak identity for this spacetime. It names this as a next step.
- Amorim, arXiv:2508.06270. The comments after Theorem 4.1 say that exp(alpha) diverges at r = 0 at zero bare mass and that beta(0) is approximately 1.
- Example 4.1 of arXiv:1901.00813, a boundary criterion for a conical center, used there for a perfect fluid, where the identity holds.

Section 8 of `proof.md` gives the comparison in detail.

What the results here add for zero bare mass:

- the explicit answer to the question on the weak identity,
- the exact classes of test fields (claim 5),
- convergence to the known limits for every solution with g <= 1/7 and beta <= 2 near the center, not only for the solutions built in the thesis (claim 4),
- failure of the identity for every g > 0 if beta is bounded near the center (claim 3).

The exponent delta(g) and the limits themselves are not new.

## What stays open

Nothing in the question as it is worded in the problem entry. Outside its scope: zero bare mass solutions with beta unbounded near the center or with strong coupling (beyond Theorem B), several charges, moving charges.
The article that posed the question (doi 10.1007/s10714-026-03590-7) could not be opened (HTTP 503 on every attempt), so this statement rests on the wording of the problem entry.
