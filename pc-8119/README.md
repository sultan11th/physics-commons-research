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
4. Zero bare mass, g <= 1/7, beta <= 2 near the center (this contains Amorim's family): all fields converge to closed-form limits, with beta -> 1 + delta^2 (Theorem C, first part).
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

- Amorim, arXiv:2508.06270. The divergence of exp(alpha) at zero bare mass is already stated there. Estimate (4.19) bounds |exp(alpha) - 1| by a multiple of r^(-d) times a logarithm near the center, with d = g W_4^2/4 (1.5625 g for his W_4 = 2.50).
  Two comments after Theorem 4.1 say that exp(alpha) diverges at r = 0 in this case and that beta(0) is approximately 1.
- Example 4.1 of arXiv:1901.00813, a boundary criterion for a conical center, used there for a perfect fluid, where the identity holds.

For Amorim's explicit range of g, a lower bound for the divergence follows quickly from his (4.103) and (4.104), and the criterion then gives the failure of the identity. This consequence was not found stated in any public source.
Section 8 of `proof.md` gives the comparison in detail.

New here for zero bare mass:

- the answer to the question, stated and proved,
- the exact exponent delta(g), with bounds from both sides. It satisfies delta < g, while the published upper exponent is g W_4^2/4 = 1.5625 g,
- the exact limits at the center, for example beta -> 1 + delta^2,
- proofs without a perturbation argument (claim 3 for every g > 0, claim 4 for g <= 1/7, under the stated bounds on beta),
- the exact classes of test fields.

## What stays open

Nothing in the question as it is worded in the problem entry. Outside its scope: zero bare mass solutions with beta unbounded near the center or with strong coupling (beyond Theorem B), several charges, moving charges.
The article that posed the question (doi 10.1007/s10714-026-03590-7) could not be opened (HTTP 503 on every attempt), so this statement rests on the wording of the problem entry.
