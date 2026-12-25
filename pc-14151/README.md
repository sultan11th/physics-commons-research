# Projected free-fermion graph states are exactly the circle graph states (PC-14151)

**Answer: NO.** If a pure fermionic Gaussian state on 2n modes, projected onto D_j = +1 at every site, is a graph state |G>, then G is a circle graph.
Together with the known forward direction (arXiv:2510.05557, Theorems 5.12 and 5.13), a graph state is a projected Gaussian state if and only if its graph is a circle graph.

**Consequence.** Circle graph states are closed under stochastic local operations and classical communication among graph states. arXiv:2603.08847, Section 1.2.2, states this as unknown.

## Claims

1. Dictionary and reduction. |G> is the normalized projection of a physical pure Gaussian state if and only if a complex antisymmetric 2n x 2n matrix A exists with Pf(A[S]) = (-1)^{e(G[S])} for every set S of sites. The set of such graphs is closed under vertex-minors. (Proved in `proof.md`, Sections 1 and 2. The checker tests the dictionary exactly on up to 3 sites and verifies the local equivalences used.)
2. For the five-cycle every such A is gauge equivalent to one of 97 explicit matrices over Q(i), and these are pairwise gauge-inequivalent. (Complete exact solution of 64 small systems, and exact gauge invariants.)
3. The wheel W5 has no such A.
4. BW3 has no such A.
5. The wheel W7 has no such A.
6. Main theorem and SLOCC closure. (Proved in `proof.md`, Sections 6 and 7, from claims 1 to 5 and Bouchet's obstruction theorem.)

## How to reproduce

`python3 -I verify.py` (standard library only, about 90 seconds on one core, exact arithmetic over Q(i)). It prints one line for each of the claims 1 to 5 and two controls, and exits with 0 only if everything passes. The saved output is `check_output.txt`.
Option `--save DIR` writes `certificates.json` into DIR and creates the folder if needed.

**What rests on what.** The completeness of the three solution lists (97, 129 and 65) is established only by the case analysis in `proof.md` and the exact procedure `solve` in `verify.py`. The programs below check solutions and certificates, or give numerical evidence. None of them is a second proof of completeness.

Further checks, not needed for the proof:
- `python3 -I src/cross_check.py runs/certificates.json runs/fan_gram_numerical.json` (numpy, under a second). It checks all matrices and all infeasibility certificates with separate code modulo a 61-bit prime. It does not check completeness. It also compares with a separate random-start enumeration for the locally equivalent fan K1+P4, which was done with Gram matrices. The 97 inequivalent solutions give 57 different Gram matrices, because a Gram matrix does not see an overall sign of the vectors: 40 Gram matrices belong to two solutions each and 17 to one (2 x 40 + 17 = 97). The 57 are exactly those found numerically.
- `python3 -I src/enumerate_extensions_numerical.py runs/certificates.json 60 25` (numpy, 25 processes, about a minute). Random starts for the two new rows over every parent matrix find exactly the stored 129 and 65 extensions (`runs/enumerate_extensions.txt`). This is evidence, not proof.
- `python3 -I src/sanity_obstructions.py` (numpy, a few seconds). It confirms Bouchet's list for all graphs on at most 7 vertices, including the edge list used for BW3.
- `src/lm.py` fits the conditions by least squares. Circle graphs are solved from many starts. W5, BW3, W7 and the prism are never solved (`runs/least_squares_summary.txt`).

## Method

In a gauge adapted to the five-cycle all non-edges are rank-one 2 x 2 blocks, and the solution set is finite. If one more site is added, all new conditions are linear in the rank-two matrix W = x^T y - y^T x built from the two new rows.
W5, BW3 and W7 are, up to local complementation, the five-cycle plus 1, 2 and 3 sites. In each case the linear system for the last site is inconsistent for every solution of the previous step.

## Closest earlier results

- arXiv:2510.05557 proves that circle graph states arise from matching states (a special class of Gaussian states) and only suggests that other graph states "might necessarily contain non-Gaussianity". New here: the converse for all pure Gaussian states.
- arXiv:1703.05960, Proposition 16, excludes the same three graphs for ordinary matrix representations away from characteristic 2. It does not treat 2 x 2 blocks or Pfaffians.

## What stays open

A proof without a computer. A lower bound on the distance from a non-circle graph state to the projected Gaussian states. The Gaussian rank of W5, BW3 and W7.

Bouchet's theorem (J. Combin. Theory Ser. B 60 (1994) 107-144) is used as a known result. The original paper could not be opened. The statement and the drawings of the three graphs were taken from Geelen and Oum, Circle graph obstructions under pivoting (Theorem 1.1 and Figure 1), and arXiv:1703.05960 (Theorem 15).

Novelty limits. The full text of the Dartmouth dissertation 580 of B. Harrison and a removed Zenodo note (record 24800726) on non-universality of circle graph states could not be read. Neither is known to contain the converse. Non-universality of circle graph states is not claimed as a new result here.
