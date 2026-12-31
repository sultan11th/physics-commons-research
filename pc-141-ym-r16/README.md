# The continuum limit of the 2D O(3) lattice model does not depend on the boundary, with explicit lengths

This is a partial result on PC-141, block YM-R16 (the massive continuum limit of the two-dimensional O(3) model). It settles none of the parts that the block lists. It answers a question next to the block: the limit, if it exists, is the same for all boundary spins, all shapes of regions and all infinite-volume states. It does not prove that the limit exists, and it does not verify the published construction.

## Result

Take the nearest-neighbour O(3) model on the square lattice at inverse temperature beta >= 1. Let m(beta) be the mass (decay rate of the two-point function) of the periodic state, xi = 1/m, and X = 2 + xi. The only hypothesis is m(beta) > 0. It follows from any one of three public but unrefereed theorems (claim 4). All constants below are absolute. They do not depend on beta, and their values are not computed. They are very large. With the constants as written in the proof, ell(beta) carries a factor of order 10^21 or larger, so the results are about growth in beta and not about practical box sizes.

- **Continuum statement.** Let beta go to infinity and take boxes of side L with L / (X^2 (log X)^5) going to infinity. Then the canonically normalised spin field in the box has the same n-point functions and the same joint laws as in the periodic state, for all outside spins, up to errors smaller than any power of 1/X. So if the continuum limit exists for one choice, it exists for all choices and is the same.
- **Lattice statement.** Every boundary condition is forgotten beyond the length ell(beta) <= C X^2 (log X)^4, in total variation and in regions of any shape. So there is one Gibbs measure.
- **Sharper for many boundaries.** If the outside spins lie in one octant (for instance in a cap of angular radius 35 degrees), or for free and periodic boundaries, the length is xi itself.
- **With the O(3) manuscript of OpenAI (4 October 2026).** If its theorems are correct, the limit exists for every boundary condition, and it is the field constructed there. We did not check that manuscript.

At fixed temperature, for N = 3 and 4, the pressure and all local means are analytic in beta, and rectangles have strong mixing, given the free-decay theorem of OpenAI (23 September 2026).

## Claims

Each claim is proved in `proof.md`. The program `verify.py` tests the inequalities and the bookkeeping behind the proofs on finite systems. It is no proof of the theorems.

1. **Theorem 1 (all boundaries, explicit length, N = 3).** For all finite U, all A in U and all outside spins, the law on A changes by at most C ell^k times the sum over a in A of exp(-c dist(a, complement of U)/ell), with ell = ell(beta) <= C X^2 (log X)^4.
2. **Theorem 2 (one continuum limit, N = 3).** The continuum statement above, for all n-point functions as distributions on (R^2)^n, uniformly on bounded sets of Schwartz test functions, and for joint laws in total variation with compactly supported test functions.
3. **Theorem 3 (octant, free and periodic boundaries, N = 3).** The distance to the infinite-volume state on A is at most C X^k times the sum over a in A of exp(-c dist(a, complement of U)/xi).
4. **Theorem 4 (three inputs, N = 3).** m(beta) > 0 follows from the free-decay theorem of OpenAI, or from formula (1.3) of Ding, Huang and Yang (arXiv:2611.04908), or for large beta from Proposition 2.1 of the O(3) manuscript. In return the mean of s_0.e in the box B_n with constant boundary e is at most (4 beta/3)(2n+1) exp(-m n), and the rate m is exact. Also beta <= C log X.
5. **Theorems A, B, C (fixed temperature, N = 3 and 4).** Weak mixing in regions of any shape, strong mixing in rectangles up to the boundary, and a spectral gap of the heat bath and Langevin dynamics that is uniform in the rectangle and the outside spins. Edge strengths are arbitrary in [0, beta]. The constants depend on N and beta.
6. **Theorems D, E, F (fixed temperature, N = 3 and 4).** Zero-free regions uniform in the volume and the outside spins, analyticity of the pressure and of all local means at every temperature, stability under small perturbations of finite range, and an explicit bound for constant boundaries.

Claims 5 and 6 use the free-decay theorem for N = 3 and N = 4. The new step in them is weak mixing for all boundary spins. Once this is known, the known theory leads one to expect strong mixing, the spectral gap and analyticity (see the last item of the comparison below).

## How to reproduce

`python3 -I verify.py` (needs numpy, about half a minute, exit code 0 only if all claims pass). The saved output is `check_output.txt`. Most groups contain a control that must fail.
`src/strip_independent.py SEED` is a separate test of strong mixing on strips, with output in `runs/strip_independent.txt`.
`src/influence_mc.cpp` is the Monte Carlo program behind `runs/influence.txt`. No claim rests on it.

## What stays open

- Existence of the limit, the four-point function, the axioms, the gap of the limit, and an independent check of the published construction.
- The length xi, up to logarithms, for all boundary spins. We have its square. Section 21 of `proof.md` names the obstacles.
- The same statements with explicit lengths for N = 4, and all results for N >= 5.
- Values of the constants, and constants of a practical size.
- A reading by a specialist. The proof is not refereed. Lemma 7 and Propositions 20 and 21 carry the most weight.

## Closest earlier results

- OpenAI, *The canonical massive continuum limit of the two-dimensional O(3) model*: the limit for the periodic state. It has mixing for free and periodic boundaries with the length C exp((4 pi - eta) beta) (Proposition 2.1). It makes no statement on the limit for other boundary conditions.
- Liu (Zenodo 23849842): decay for every boundary condition, for observables with mean zero under rotations only, with a length that is explicit in beta. Its Theorem 2.1 "says nothing about correlations of K-invariant observables". New here: all observables, a length in terms of the true correlation length, and the continuum limit.
- Zhang (Zenodo 25665905): the exact asymptotics of m(beta) for the periodic state, with the sentence "We make no assertion of uniqueness among all DLR states." Given this theorem, our lengths are at most C beta^2 exp(4 pi beta) for all boundary spins and C beta^(-1) exp(2 pi beta) for octant, free and periodic boundaries.
- Ding, Huang and Yang (arXiv:2611.04908): decay of the spin for free and constant boundaries. Their Remark 1.3 leaves other boundaries open.
- Barez (Hexagon 2612.07648): one translation-invariant Gibbs state, and a pressure with one continuous derivative.
- D'Alimonte and Lammers (arXiv:2603.28734), Ott (arXiv:1905.12928, arXiv:2003.05879): analyticity for the XY model below its critical point and for Ising and random-cluster models. N = 3 is not treated there.
- Martinelli, Olivieri and Schonmann (1994), Stroock and Zegarlinski (1992), Dobrushin and Shlosman: the known chain from weak to strong mixing, spectral gaps and analyticity, for finite or compact spins under conditions on all finite sets.

A longer comparison is in Section 22, item 8, of `proof.md`.

## Session logs

The work was done in three long sessions on 30 and 31 December 2026 (UTC). The first two proved weaker versions, and each session started from the proof of the one before. The logs are `trace_first_session.md`, `trace_second_session.md` and `trace/session.md`.
