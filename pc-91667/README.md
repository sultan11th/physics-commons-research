# Yes: infalling dust turns a Schwarzschild hole into an exactly extremal Kerr hole in finite time

## Result

Matter model: dust with density at least 0. It satisfies the dominant energy condition (and the weak, null and strong ones). No charge, no cosmological constant, four dimensions. The data are C^infinity and axisymmetric, and the metric of the maximal development is of class C^j for any prescribed j.

For every M_1 with 0 < M_1 <= M_2/5 there are complete asymptotically flat Einstein-dust data on R^3 without trapped surfaces whose maximal globally hyperbolic development does the following.

- First a region forms that is exactly Schwarzschild of mass M_1. It contains a part of the horizon R = 2M_1 and trapped spheres just inside.
- Then dust falls in from outside with the missing mass and the whole angular momentum J = M_2^2.
- From a sphere S on, the event horizon is exactly the horizon of extremal Kerr of mass M_2, and everything outside it is exactly extremal Kerr.

Two facts about the event horizon belong to the result. The initial slice has no trapped surface, but it already meets the black hole region. And when the first hole forms, the event horizon is already close to S, with the first hole deep inside it. So it is the outermost apparent horizon that jumps from the first hole to the extremal one. The event horizon is not shown to grow from a small one.

The four properties asked for (wording of issue #17722 after its edit of 2027-01-01 04:49 UTC, details in `proof.md` Section 10):

1. Regular beginning. The initial slice is a complete asymptotically flat Cauchy surface diffeomorphic to R^3 without closed trapped surface.
2. First a subextremal black hole. On a later complete slice the outermost marginally outer trapped surface is a section of the horizon of an exact Schwarzschild solution of mass M_1, with vacuum near it.
3. After a finite time an extremal one. From a finite advanced time v_2 on, the region r >= M_2 is exactly extremal Kerr, and r = M_2 is the event horizon.
4. The matter brings the angular momentum. The solution is axisymmetric, so this condition holds by itself. All of J = M_2^2 is carried by the dust.

Do the data determine the solution? Yes, in the class of the existence theorem that is used (smooth data, metric of class C^j with j as large as wanted). All four properties hold in the unique maximal development in this class. They also hold in every larger globally hyperbolic C^{1,1} solution that contains it. We do not prove uniqueness among all C^{1,1} metrics with measurable velocity.

Idea: take a slice of extremal Kerr that crosses the horizon at a sphere S. Keep the outside. Fill the inside with dust at rest around a Schwarzschild annulus. Spread the corner at S over a thin collar, which becomes dust that moves inward and carries the angular momentum. Go back in time a little. Then there is no trapped surface, and a dust core in the annulus can close the first hole before the collar reaches the horizon.

## Claims

1. The horizon sphere of extremal Kerr bounds a ball with scalar curvature at least 0 that contains a Schwarzschild annulus of mass above M_2/5 and has the mean curvature needed in claim 2. (`proof.md` Section 2. `verify.py` proves the curvature inequality for the piecewise functions with interval arithmetic. The smoothing is a written argument.)
2. At S the jump of mean curvature exceeds the jump of the momentum part, with exactly extremal Kerr outside. (Section 3, checked exactly.)
3. The corner can be smoothed inside S into Einstein-dust data with |v| <= 0.97. (Section 4, Lemma 5. `verify.py` tests one explicit collar in floating point.)
4. A dust core in the annulus forms a Schwarzschild hole of any mass M_1 up to M_2/5 in arbitrarily short time. (Section 7, Lemma 9. `verify.py` checks the equations exactly and three numerical examples.)
5. Theorem 1, the full statement above. (Sections 5 to 8, written proof. `verify.py` tests only some algebra used in it.)
6. Theorem 2: the data can be chosen so that all dust with angular momentum is still outside the event horizon when the first hole is present, and the energy of the dust that falls in with it is at least 0.96 M_2. (Section 9, written proof. `verify.py` tests the limit flow and the constants.)

## Reproduce

`python3 -I verify.py` in this folder. It needs numpy, sympy and mpmath, takes about 10 seconds and exits with 0 if all its tests pass. This is not a machine proof of Theorems 1 and 2. For claims 5 and 6 it tests only algebra and constants that the written proof uses. For claims 3 and 4 it tests examples. The theorems rest on `proof.md`. The output is in `check_output.txt`. The scripts in `src/` are independent tests and the search that gave the parameters of the filling. Their output is in `runs/`.

## What is not claimed

- Nothing is claimed for M_1 above M_2/5 or for a first hole that rotates. The factor 1/5 is not optimal.
- The initial slice is not contained in the past of null infinity. In the papers of Kehle and Unger and of Czimek cited in `proof.md` it is.
- Uniqueness among all C^{1,1} solutions with measurable density and velocity is not proved. In that class dust data need not determine the solution (example in the preprint of S. Drazsky cited in the problem).
- Collisionless matter with a smooth velocity distribution is not treated.
- The proof uses published theorems: local existence and uniqueness for Einstein-dust data (Choquet-Bruhat and Friedrich), and energy estimates, smoothness and uniqueness for symmetric hyperbolic systems and the reduced dust equations (Friedrich and Rendall). The two stability arguments built on them, Lemma 10 and Lemma 12, are written out in full.

## Closest earlier results

- The proposer of this problem (S. Drazsky, public issue #17722) announces there an own manuscript in preparation that addresses the same question with a computer-assisted proof. It was not public when this text was written, so it could not be compared. Nothing from it was available or used here.
- Czimek, arXiv 2610.35836, Theorem B: a vacuum counterexample that ends in extremal Kerr, without axial symmetry. New here: matter brings the angular momentum, and the data are axisymmetric and smooth. We did not check that proof and do not use it.
- arXiv 2612.47328, Theorem 1.4: charged dust in spherical symmetry, ending in extremal Reissner-Nordström.
- Tapia del Moral, arXiv 2611.34542: no charge, but with positive cosmological constant and spherical symmetry. So this is not the first counterexample without charge.
- arXiv 2109.11070 already has the corner condition used at S, including a jump of the trace of k, for a positive mass theorem. arXiv 2607.19320 has a version with equal traces. New here is the one-sided smoothing that keeps the Kerr side exact and gives dust.
