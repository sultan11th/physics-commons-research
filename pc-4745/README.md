# A degenerate fermionic level that no one-body potential splits at first order

**Result.** The answer to the question is no. For N = 6 spinless fermions and every dimension d >= 15 there are a cube Omega in R^d, a bounded potential v and a bounded even interaction w >= 0
such that the ground energy and the first distinct excited energy both have multiplicity exactly 3, and every real one-body potential u acts as a scalar on each of the two eigenspaces.
So the left and right derivatives of t -> E^(k)(v + t u) at 0 agree for every u and every k = 0,...,5. All states of a level have the same density and all transition densities vanish.
Here "repulsive" is read as w >= 0, as in the posing paper ("even positive interaction potential"). The w of the example is not radial and does not decrease with the distance.
This refutes the conjecture stated after Corollary 1.7 of arXiv:2012.04054 in its stated generality, at both levels.

## Claims
1. **Theorem.** The statement above. Proof in `proof.md`. The finite part is checked by claim 1 of `verify.py`: the low clusters of the blocks are [6]+[2,2,2] and [6]+[4,2], and the sign representation occurs only when all five blocks are excited, exactly 3 times.
2. **Scalar action.** On the sgn-part of [2,2,2]^4 x [4,2] every product of operators that see one particle only is a scalar (proof.md, Lemma 13). Exact check on integral representation matrices, modulo a prime for the tensor product.
3. **Ring puzzle.** Six hard-core particles on two rings that share six home sites return home exactly with a group of order 120 (Lemma 6). Exact enumeration.
4. **Embedding in R^3.** The puzzle can be placed in R^3 such that all unwanted coincidences are isolated and have both particles inside edges (Lemma 5). Exact check of the explicit integer points in `points_R3.json`. The list of coincidences covers all triples of edges, including those with a repeated edge.
5. **Annulus block.** On a thin annulus in R^2 the allowed configurations are two antipodal clusters, and 3-3 splits have the fewest near pairs (Lemma 9, Proposition 10). Rational inequalities and a random test.
6. **Independent test.** Random S_6-symmetric lattice Hamiltonians in every block give 3-fold antisymmetric spaces on which random one-body potentials are scalar to rounding. The control with two non-rectangular blocks fails, as it must.

## Reproduce
`python3 -I verify.py` in this folder (needs numpy, under one minute on one core). Expected output: `check_output.txt`. `src/make_points.py` made the integer points (`python3 -I make_points.py 1 points_R3.json`).

## Closest earlier results
- arXiv:2012.04054, Corollary 1.7: the case w = 0 and the conjecture. New here: a counterexample for w >= 0 not zero.
- arXiv:1010.2717: finite-dimensional fermionic Hamiltonians whose degenerate ground states no 2-body operator can distinguish. New here: a Laplacian with local v(x) and w(x-y). The blindness here is for one-body potentials only.

## What stays open
Physical cases (d = 3, Coulomb or radial w), dimensions 2 to 14, other particle numbers, and generic interactions. Interactions that decrease with the distance are also open. Splitting at second or higher order is not studied.

## What the program does not check
This is an existence proof. The constants (tube width rho, well depth V, cluster energy kappa, penalty U) are shown to exist and are not computed, so no explicit Hamiltonian is given.
`verify.py` checks the finite ingredients only. The analytic steps (Lemmas 2, 3, 4, 7 and Propositions 8, 10, 11, 12 of `proof.md`) rest on the written proof, and a reader must read it to confirm the theorem.
