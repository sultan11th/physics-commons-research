# The one-zero Neumann cell inequality is false, and inf R = 0

**Question.** For a simply connected domain Omega of dA_H-area 1/2 in the Poincare disk and a point a in it, is
R(Omega,a) >= rho_* = 1-144[arctanh(1/sqrt3)-1/sqrt3]^2 = 0.0522117855..., with equality only for the centered disk? (Conjecture 3.3.1 of arXiv:2611.09697.)

**Answer.** No. There are smooth simply connected domains of area exactly 1/2 with R as small as we like. So no positive lower bound holds for all cells.

**Why.** Take a wheel: a small hub that contains the pole, N very thin spokes, and a thin ring at a large hyperbolic radius, cut into N rooms. The flux of the pole reaches the ring through the spokes. The function u varies a lot
only in the spokes, which have almost no area. On the ring u is almost constant. So e^u is almost constant on almost all of Omega.

## Claims
The numbers agree with Theorems 1 to 4 and Proposition 2 in `proof.md`. The brackets say where each claim is proved.
1. **Infimum.** inf R = 0 over domains bounded by C^infinity Jordan curves with area exactly 1/2. It is not attained. [Proved in `proof.md`, Sections 1 and 2. The program gives a floating-point test only.]
2. **Gradient basins.** For every eps > 0 there is a polynomial F with a simple zero at 0 whose gradient basin (area exactly 1/2) has R < eps. So the inequality also fails for the cells that motivated it. [Proved in `proof.md`, Section 3. The program gives a floating-point test only.]
3. **Explicit cell.** For f(z) = z (1+(50z)^12) (1+(4z)^12)^(-97/100) exp(z^12) the gradient cell B of the zero 0 of (1-|z|^2)|f| is simply connected, has dA_H-area exactly 1/2, and R(B,0) < 0.037 < rho_*. [Proved by `verify.py` with interval arithmetic and a polygon certificate, together with Lemma 5 of `proof.md`.]
   No boundary regularity of B is claimed. The answer to the question for regular cells rests on claim 1.
4. **Near the disk.** For every eta > 0 there is a smooth Jordan domain of area 1/2 with R < rho_* whose symmetric difference with the centered disk has area below eta. The slope is g'(0) = -0.88604... [The sign of g'(0) is proved by `verify.py` with interval arithmetic. The rest is proved in `proof.md`, Section 4. The finite-volume example is a floating-point test.]
5. **Quantitative bound.** Let 0 < m0 < m1, 0 < beta < 1/2 and m0 + beta (m1-m0) < 1. Then the wheels satisfy limsup_N R <= L(m0,m1,beta) <= 16/m1^4 + m0 + beta m1. Here 2 pi m0 and 2 pi m1 are the hyperbolic areas (curvature -1) of the disks bounded by the hub and by the inner side of the ring,
   and beta is the angular fraction of the spokes. [Proved in `proof.md`, Section 1. The program gives a floating-point test only.]

## Reproduce
`python3 -I verify.py` (numpy and scipy, about 10 seconds, mpmath is used for a self-test of the interval functions if present). The output is in `check_output.txt`.
- Proved by the program: claim 3 (all numerical parts) and the sign of g'(0) in claim 4.
- Proved in `proof.md`, with floating-point agreement only in the program: claims 1, 2, 5 and the rest of claim 4. A PASS line for these is a test, not a proof.
- Negative controls: the same code on the disk gives 0.0527, which is not below rho_*, and a polygon with one moved vertex is rejected.

`certificate.json` is written by `src/make_certificate.py`. `src/wheel_fv.py` is a finite-volume solver for the wheels. For m0=0.001, m1=10, beta=0.0005 and N=512 it gives R = 0.00596. `src/search_cells.py` found the family of explicit cells.

## Closest earlier result
arXiv:2611.09697, Conjecture 3.3.1 (posed there as open) and Proposition 3.3.2 (positive second variation at the disk for smooth graph perturbations of the rim, pole fixed). There is no conflict with the proposition, because hubs, spokes and rooms are not graph perturbations of the rim.
New here: the disproof, the value 0 of the infimum, the version for gradient basins of polynomials, and the certified explicit cell. The tools (energy estimates in thin domains, Mergelyan approximation, the area law along the gradient flow) are standard.
A wheel with a hub, very thin spokes and a tire also appears in Burdzy and Werner, A counterexample to the "hot spots" conjecture (math/9803030), as the heuristic picture for a different problem, the second Neumann eigenfunction. Their domain has two holes. The wheels here are cut and simply connected.

## What stays open
- The bound rho_H >= rho_* for the hyperbolic discrepancy density is not disproved. The result only removes the cell-by-cell route to it.
- The inequality could still hold in a restricted class, for example for convex cells or cells star-shaped about the zero.
- No boundary regularity is claimed for the basin in claim 3. The smooth examples are those of claims 1 and 4.
