# The (001) facet of the 3D Ising crystal below the 2D critical inverse temperature

PC-646, block C1. **Partial result.** Zero-field nearest-neighbour Ising model on Z^3, weight exp(beta sum s s'), each bond once. Surface tensions contain the factor beta. beta_c(2) = (1/2) log(1+sqrt 2) = 0.44068...

## Result

A crystal in equilibrium can have perfectly flat faces, and they are expected to vanish at a roughening temperature. The usual definition of this temperature uses the free energy of a step on the face. The proof of 1986 (Bricmont, El Mellouki and Froehlich) shows that the step free energy is positive and that the flat face exists for beta > beta_c(2). We prove both for all beta >= 0.4366, and for beta >= 0.4384 we give an explicit minimum size and shape of the face.

1. **Finite volume (Theorem A(1)).** For all beta, all finite bases B and all boundary heights h, the ratio Z_h/Z_0 is at most a product of partition function ratios of planar Ising models, with coupling K(beta) = beta + eps(beta) in the bulk and beta next to the ring. eps(beta) is a finite minimum over 2^14 patterns on a 4x4 square.
2. **Explicit range (Theorem A(2) to (5)).** K(beta) > beta_c(2) for all beta >= 0.4384. Then tau(n) >= |n_3| tau(e_3) + tau_K(n'), the step free energy along the axes is at least 2K + log tanh K > 0, and the (001) facet contains the full Wulff shape of the square-lattice Ising model at coupling K(beta). At beta_c(2) itself the half-width of the facet is at least 0.00912, where the earlier bound gives 0. This number is in the units of the Wulff shape W = {x : x.n <= tau(n) for all n} with the reduced tension tau, which contains the factor beta. In these units the facet lies at height tau(e_3).
3. **Lower threshold (Theorem B).** For every beta >= 0.4366 the same three statements hold with the surface tension tau_K of a periodic planar Ising model that is strictly inside its ordered phase. So the step free energy is positive and the facet is present for all beta >= 0.4366.

The new tool is a strip lemma (Lemma 5.1). A layer of weaker bonds along the boundary of the base, of any fixed width, does not change the exponential rate. So constants computed in the bulk are enough for free energies.

## Claims checked by `verify.py`

1. The finite-volume bound of Theorem A(1), tested on 36 small boxes by direct evaluation. The general statement rests on the written proof.
2. K(beta) > beta_c(2) on [0.4384, beta_c(2)], K(0.4384) >= 0.4407428, K(beta_c(2)) >= 0.4429715, and 2K + log tanh K >= 0.000224 and >= 0.00912 at these points (reduced tension, factor beta included).
3. Hypothesis (H1) of Proposition 4.3 (hyperedge domination) for all beta in [0.4366, 0.4408], by a complete branch and bound.
4. Hypothesis (H2) (decimation of the diamonds), all second differences.
5. Hypothesis (H3) (the planar comparison model is supercritical).

The analytic steps (reduction to a slab, comparison of ratios, strip lemma, independence of the shape) are proved in `proof.md`.

## How to reproduce

`python3 -I verify.py` in this folder (numpy and mpmath, one core, about 1 minute). It reads `certificate.json`. The output is in `check_output.txt`. `src/` holds two extra numerical tests of the lemmas (`lemma_tests.py`, `duality_test.py`). They are not part of the proof.

## What is new, and the closest earlier results

- Bricmont, El Mellouki and Froehlich 1986 (not opened, read through Miracle-Sole 1994 and 2012): step free energy and facet for beta > beta_c(2). New here: the range below beta_c(2), and a facet of positive size at beta_c(2).
- Issue 8404: positive layer magnetization for beta >= 0.4366. It does not treat free energies, steps or facets. We use its hyperedge reduction, its diamond decimation and its weights for beta >= 0.4366, all re-verified by a new program. New here: the comparison for ratios of partition functions, the strip lemma, the statements on free energies and the crystal shape.
- Issues 4695 and 9108: magnetization for beta >= 0.4395643491 and beta >= 0.4377.
- Known mechanisms used: van Beijeren's duplication, the splitting of a tilted boundary into steps (Bricmont et al.), and the criterion of Cimasoni and Duminil-Copin for doubly periodic planar graphs.

The threshold 0.4366 is the one of issue 8404, because the weights are the same. For the magnetization nothing new is claimed.

*A possible objection.* Next to the boundary of the base the bulk constant eps(beta) is not available, because the pinned ring lowers the second difference there. The finite-volume bound therefore keeps the coupling beta near the ring, and beta can be below beta_c(2). Lemma 5.1 shows that this costs nothing in the limit.

## Conventions and verification status

- The step free energy is normalized by the true length L_1/|m_2| of the step in the box. The printed formula (18) of Miracle-Sole 1994, and (23) of his survey, has the factor cos(phi)/L_1 with m = (cos phi, sin phi) instead. `proof.md`, Section 1, compares the two. The bound per unit of L_1 is the same, and positivity holds in both cases whenever the printed factor is not zero.
- PC-646 lists a Lean statement as its check. The Lean package was not accessed, and no Lean verdict is claimed.

## What stays open

Existence of a rough phase, existence of a sharp roughening point, and the range between beta_c(3) and 0.4366. No explicit number is given for tau_K when beta < 0.4384. We do not prove that a positive step free energy implies rigidity, or the converse.
