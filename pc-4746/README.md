# Density of non-degenerate binding potentials for interacting fermions: yes, for all d, N, k

**Result.** Let `v` be a potential whose `k`-th energy lies strictly below the essential spectrum. For every `delta > 0` there is a bounded one-body potential `b` with sup norm below `delta`
such that `E_k(v+b)` is a simple eigenvalue strictly below the essential spectrum. This holds for all `d, N >= 1`, all `k >= 0`, all `Omega` and all `w` in the question.
One can also choose `b` equal to zero outside a bounded set (Corollary 4).
So the answer to the question is yes. This proves the density statement in the last sentence of Section 1.4 of arXiv:2012.04054.

## Claims

1. **Theorem 1.** The density statement above, for the whole question. (`proof.md`, Sections 4 to 6.)
2. **Effective kinetic energy (Lemma 5).** For the bounded potentials `u = eps^-2 sum_l q(x_l/eps)`, `q = phi''/phi`, `phi = 1 + lambda cos(2 pi y)`, every min-max level of `T + sum(v+theta g+u) + W`, with `g` a fixed confining function and `theta > 0`, converges as `eps -> 0`
   to that of `tau T + sum(v+theta g) + W`, with `tau = (1-lambda^2)^{3/2}/(1+lambda^2/2)`. (Section 2.)
3. **Transfer to coupling zero.** If a discrete level were exactly `m`-fold (`m >= 2`) for all potentials in an open ball, then for every smooth bounded `u` the non-interacting operator with potential `u+g` would have an eigenvalue of multiplicity at least `m`. (Sections 4 and 5.)
4. **One-body lemma (Lemma 6).** For generic smooth bounded `u`, the one-body levels of `-Laplacian+u+g` are simple and all sums over `N` different levels are different. (Section 3.)
5. **Corollaries.** The perturbation `b` can be chosen to vanish outside a bounded set, so density also holds inside the smaller space `L^p + L^inf_eps` that arXiv:2012.04054 also uses. Generic potentials (a residual set) have only simple eigenvalues below the essential spectrum. Every degenerate discrete level is split completely at some finite order, for an open dense set of directions. (Section 7. Remark 5 there notes that `W` need not be a sum of pair terms.)

## How to reproduce

`python3 -I verify.py` (numpy, scipy, sympy, one core, under one minute). Output: `check_output.txt`.
The program checks the exact identities of the proof symbolically and tests the lemmas on concrete systems. The main test is an interacting pair on an interval with a singular `w` and a tuned potential for which two levels coincide.
The infinite-dimensional statements are proved in `proof.md`. The floating point tests are not part of the proof, and a PASS line is not a machine proof of the theorem. The output says so. A wrong value of `tau` and a repeated Vandermonde node serve as negative controls.

## Closest earlier results

- arXiv:2503.18440, Theorem 2.1: `d = 1`, `k = 0`, the level is always simple. Nothing there on `k >= 1` or `d >= 2`.
- arXiv:2611.15832, Theorem 3: generic simplicity for a confined Coulomb gas in `R^3`, but under general symmetric N-body perturbations. Here only one-body potentials are changed.
- arXiv:2012.04054, Corollary 1.7: criteria for first-order splitting. Density is stated there as a belief.
- Homogenization with a potential of size `eps^-2` is known (for example arXiv:2301.05907). Its use to vary the interaction strength in a genericity proof was not found elsewhere.

## Status of the proof

The only spectral theorem quoted for the continuation step is Rellich's theorem for real analytic symmetric matrices. The passage to operators is proved in Lemma 7.
The proof was checked line by line in one internal review, which found no gap. That review was before Lemma 7, Corollary 4 and Remark 5 were added. It has not been read by an outside expert. A reading of Sections 4 and 5 by a specialist is advisable before any formal claim of priority.

## What stays open

Nothing in the question as stated. The separate conjecture about first-order splitting is not addressed. The proof gives no rate and no explicit `b`.
Particles with spin and a spin-independent Hamiltonian are not covered. There the spin multiplets stay degenerate for every potential.
