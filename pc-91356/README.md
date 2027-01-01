# Yes: the standard triple bubble is the unique perimeter minimizer in hyperbolic three-space, for all volumes

**Theorem 1.** For every triple of positive finite volumes `v1,v2,v3` the standard triple bubble minimizes `P=(1/2) sum Per(E_i)` among all measurable partitions `E0,E1,E2,E3` of `H^3` (curvature -1) with finite perimeters and `|E_i|=v_i`. Every minimizer is the image of the standard triple bubble under an isometry of `H^3`, up to null sets, with the labels kept. Cells may be disconnected or unbounded.

This is the case of three finite cells in dimension three of the hyperbolic part of Conjecture 3.2 in Milman, arXiv 2510.07078. The proof is in `proof.md`. It is complete, and one lemma on a seven parameter family is proved by exact computer algebra. The analytic lemmas have not had an outside expert reading yet.

## Idea of the proof

1. Keep the partition fixed on the sphere at infinity of `R^{4,1}` and move the ball that is removed. Volumes and perimeter become functions on de Sitter space. They satisfy linear wave equations. The excess `P-I(V)` satisfies a wave inequality with initial data equal to the Euclidean deficit, which is nonnegative by the theorem of Milman and Neeman. Kirchhoff's formula in 3+1 dimensions has a positive kernel, so the excess is nonnegative.
2. The inequality needed is a sharp bound for the first moments of a partition in `R^{3,1}` (Theorem M). Its maximizers are partitions by affine scores with a consistency condition (critical clusters).
3. With the time moments fixed, the support function of the moments is concave in the Gram matrix of the spatial parts of the sites (Theorem A). This needs a convexity lemma for optimal transport with the weight `z^{-4}` and a correction by rotations that removes circulations between the cells.
4. For small volumes every critical cluster is standard. A continuation in the volumes carries this to all volumes. The one degenerate type is a ring cluster with coplanar sites, and there the second variation has the right signature (Theorem R, exact computation).

## Claims

1. (exact, checked) The kernels of volume and perimeter satisfy the two wave equations, and the excess satisfies the flat wave equation with the stated source.
2. (exact, checked) The determinant of the ring form is positive for all rings and all `0<=mu<=min D_k`. Three integer polynomials in seven variables have no negative coefficient. The polynomial arithmetic is tested against elimination at 3 random points of a field with `2^61-1` elements.
3. (exact, checked at one point) The ring form has 6 positive, 2 negative and 1 zero eigenvalue at one ring. By Claim 2 and connectedness this holds for all rings. A second construction of the form in other variables gives the same inertia in 360 further exact cases.
4. (numerical test only) The planar ring form and the facet weight identity agree with direct integration in `H^3` on 40 random rings, with relative error below `1e-6` and `1e-9`.
5. (numerical test only) Theorem A and Theorem M hold on random clusters. Both are proved in `proof.md`.

Theorem 1 itself rests on the written proof, which uses Claims 1 to 3. A PASS of Claims 4 and 5 is a test and not a part of the proof.

## How to reproduce

`python3 -I verify.py` (about two minutes on one core, needs sympy, numpy, scipy). The output is in `check_output.txt`. The negative controls are a wrong wave identity, a wrong sign in the identity test of Claim 2, the combination of Claim 2 with the wrong index (it has negative coefficients), and a thin ring far outside the allowed range of `mu` (it has another signature). `src/iterate_sites.py` (run from this folder with a seed and a number of starts) iterates the consistency condition from random starts. In `runs/iterate_sites.txt` all 27 runs end at the standard bubble within the error of the quadrature. `runs/concavity_750.txt` has 750 more tests of Theorem A.

## What is used from the literature

- Milman and Neeman, arXiv 2205.09102: the triple bubble theorem in `R^3`.
- Wang, arXiv 2611.01367, Theorem 3.2: the standard family in hyperbolic space is parametrized by the volumes.
- Resende de Oliveira, arXiv 2006.14929, Theorem 3: minimizing clusters are bounded. It is used only for uniqueness among unbounded competitors.

## Closest earlier results and what is new

- Public issue #14664 (gitchw) proves uniqueness in `H^3` for small total volume with volume ratios in a compact set, and a local quadratic gap at every volume. It is not used here. New here is the global statement for all volumes.
- Wang, arXiv 2611.00252, proves the double bubble theorem in `H^n`, `n>=3`, and states that the method does not give a hyperbolic three-bubble theorem. Wang, arXiv 2611.01367, proves the triple bubble theorem in the hyperbolic plane.
- arXiv 2612.38858, 2612.10723 and 2612.13811 have moment inequalities for partitions of the sphere and concavity in the Gram matrix of the sites for the spherical and Euclidean problems. They are the model for step 3. New here are the moment inequality for partitions of `H^3` in Lorentz signature, where plain Gram concavity fails, the version with fixed time moments, the continuation argument, the analysis of rings and the wave comparison.

## What stays open

Nothing of the stated question. The method is written for three finite cells in dimension three. Other dimensions and more cells are not claimed.
