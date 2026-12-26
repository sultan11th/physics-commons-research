# The proposed qutrit pair is the most incompatible pair of projective measurements under probabilistic noise

**Result.** Yes. For every pair of orthonormal bases of C^3, eta_p(A,B) >= eta* = 0.681271432149559..., and the pair in the question reaches this value. eta* is the only root in (0,1) of 52x^4 + 43x^3 - 41x^2 - 7x - 1. The minimiser is unique up to a common unitary or antiunitary map, relabelling of outcomes and exchange of the two measurements. This proves the d = 3 conjecture of Designolle, Farkas and Kaniewski (arXiv:1906.00448, Sec. IV.3.2). The conjecture is worded for projective measurements. Every projective measurement on C^3 is a coarse-graining of a rank-one one, and coarse-graining cannot lower eta_p, so the bound eta_p >= eta* holds for all pairs of projective measurements (Corollary in Section 0 of `proof.md`). Uniqueness is claimed for pairs of bases only.

The proof is computer-assisted. `proof.md` reduces the statement to finitely many inequalities, and `verify.py` checks them. Notation: R = 1/eta_p - 1 and R* = 1/eta* - 1 = 0.46784372984... Digits followed by dots are truncated. So eta* > 0.681271432149559 and R* < 0.46784372985.

## Claims

1. The pair has R = R* exactly. Explicit primal and dual solutions are given in closed form. With y the positive root of 2y^4+4y^3+10y^2-y-1, R* = (4y^3-2y+1)/(3y).
2. In the chart U = R23(c) diag(1,1,e^{id}) R13(b) R12(a) the pair is a = b = pi/4, c = 0. In the region |a-pi/4|, |b-pi/4|, c <= 0.06 every other pair has R < R*.
3. The boxes in `tree.txt` cover the symmetry-reduced parameter domain: 8694 leaves, 888 boxes without relevant points, 232 boxes inside the region of claim 2.
4. On every leaf R < R*. The bound uses explicit parent measurements at the 16 corners and a second order remainder. The margins are small by construction: boxes are cut only until the bound falls below R*, and the checker stops solving when the margin exceeds 10^-7. With accurately solved corner programs the smallest margin is 8.8*10^-6 (`runs/leaf_margins.txt`).
5. Consistency tests of the lemmas and bounds on random data (not needed for the proof).
6. Negative controls: wrong inputs are rejected.

Claims 1 to 4 and the lemmas in `proof.md` give the theorem.

## How to reproduce

`python3 -I verify.py` in this folder. One core, about 2.5 minutes, numpy needed, mpmath used for one test only. The output is in `check_output.txt`.

The parent measurements are integer matrices G = L L^dagger, so their positivity and their marginal sums are exact. Numerical solvers only propose L. `src/make_tree.py` made the tree (`python3 -I src/make_tree.py $PWD $PWD/tree_new.txt 28`, about 20 seconds on 28 cores). `src/independent_test.py` is a separate floating point test with its own solver. It evaluated 11,700 random pairs, 11,700 pairs near the optimum and 78 local searches, and found no value below eta* (`runs/independent_test.txt`, columns: random, near, local search, the pair itself).

## Closest earlier results

- arXiv:1906.00448 gives the pair, the numerical value 0.6813 and the conjecture. Its best proved lower bound for d = 3 that applies to eta_p is 0.6404 (Eq. (28)).
- arXiv:1312.3499 introduced the same quantity as the joint measurability degree. It proves the lower bound (2+d)/(2(1+d)) for all pairs of observables, which is 0.625 for d = 3, and says that the smallest value in a fixed dimension remains an open question.
- github.com/mxym/math, pull request 111, proves the analogous statement for the measure eta_jm, where unbiased bases are optimal. It does not treat eta_p.

New here: the proof for eta_p in dimension 3, the exact value, and uniqueness.

## What a reader should check by hand

The program checks the inequalities. The lemmas in `proof.md` are ordinary mathematics and have not been checked by a proof assistant. Two arguments deserve special attention: Lemma 7 (boxes discarded by the symmetry a <-> c) and Lemma 8 (exact correction of the first order terms). Both are written out in full, and claim 5 contains a numerical test of each.

## What stays open

The question itself is settled. Not treated: pairs of general (not projective) qutrit measurements, and the minimum of eta_p in other odd dimensions.
