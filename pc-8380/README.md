# Constant width and a circle of 3-periodic orbits do not force a disk

**Question.** A planar billiard table with smooth convex boundary has constant width, and its billiard map preserves a closed curve, winding once around
the phase annulus, on which every point returns after exactly three collisions. Must the table be a disk?

**Answer: no.** This is Theorem 1. For every n >= 5 coprime to 6 there are non-circular, strictly convex C^infinity tables with both properties, arbitrarily close to
the unit disk in C^infinity. Their support functions are h(q) = 1 + eps cos(nq) + O(eps^3), for eps in a set of positive measure with density 1 at 0.

**Status of the proof.** Theorem 1 is proved on paper in `proof.md`. No program verifies it. The constants in the estimates are not computed, so no explicit eps is certified. A reader has to check Sections 5 to 8 by hand. The checker tests the exact algebra that the proof uses, the bookkeeping of exponents in the convergence proof, and approximate tables as an illustration.

**Conflict with a public announcement.** A seminar abstract of E. Koudjinan (joint work with V. Kaloshin and K. Zhang, ISTA, 23 May 2022, https://ista.ac.at/en/news-events/event/?eid=3784) says: "There are no nearly circular domains with two coexisting rational caustics of period two and three."
Theorem 1 contradicts this. Both cannot be true. We found no paper with a proof of the announcement. Two of its three authors wrote arXiv 2107.03499, whose Lemma 11 is false and whose second order condition (21) already admits cos 5t. We do not know whether the announcement used that lemma. See Section 9.2 of `proof.md`.

## Numbered claims (each has a line in the checker)

1. **Illustration, not a proof.** Two approximate tables of exactly constant width close after three bounces up to a direction defect of 3.1e-20 (order 9 series, n = 5, eps = 0.001) and 7.2e-27 (`table_n5_eps0.01.json`, n = 5, eps = 0.01, 40 modes, spread of the critical perimeter at most 2.6e-29 at six random phases).
   The second one is the best found in a search. It is a truncated least squares fit and not a resolved solution. Its coefficients do not decay steadily. Their absolute values stay between 3e-15 and 7e-15 for the modes 115 to 145 and near 1e-20 for most modes from 245 to 325. The plateau depends on the weight in the fit. The coefficient of mode 125 is 4.1e-15 with weight 0.05 (26, 40 and 60 modes) and about 1.0e-13 with weight 0.03 (40 modes), see `runs/plateau_n5.log`.
   The table 1 + 0.001 cos 5q without corrections has the defect 4.6e-7.
2. **Exact reduction of the linearised problem** (Lemmas 2.1 to 2.3). Let sigma be the half turn, g the order 3 map of the triangles and gamma = sigma g. For every even h of constant width near 1, the linearised 3-periodicity condition along width preserving
   directions becomes one weighted cohomological equation over gamma. The logarithm of the weight is odd under a reflection that reverses gamma, so its mean is zero.
3. **Formal solutions to all orders** (Proposition 4.1). The first order term cos(nq) extends to a formal power series solution. For n = 5 the first correction is -5 eps^3 cos 15q.
4. **Twist** (Proposition 4.2). With m = +-n, m = 1 mod 6, gamma is formally conjugate to the rotation by 5 pi/3 + (sqrt3/9) m (m-1)^2 eps^2 + O(eps^3).
   This is -20 sqrt3 eps^2 for n = 5 and 28 sqrt3 eps^2 for n = 7.
5. **Two published arguments fail** (Lemma 3.1, Section 9.1). This does not depend on Theorem 1. The second order obstruction is only |v'| = const, where h = 1 + eps Re(e^{iq} v). Lemma 11 of arXiv 2107.03499 is false for f = e^{ix}. Relation (31) of arXiv 1711.10541 is not a necessary condition, since
   cos 5t - cos t violates it and passes the second order test. By claim 3 no argument with finitely many orders in eps can prove rigidity along deformations of the disk.
6. **Bookkeeping of the Newton step** (Proposition 6.2). The new error is at most C (eps s)^{-22} e^2, the changes are at most C (eps s)^{-14} e, and 74 percent of the strip width s is kept. The checker recomputes these exponents and strip losses from the rules of Section 5. It does not check the rules themselves.

If Theorem 1 holds, the local conjecture stated as Conjecture 3 in arXiv 2107.03499 (attributed there to Tabachnikov) is false in the C^l topology for every l = 2, ..., infinity. The proof of Theorem 9 of that paper is incomplete, because it uses the false Lemma 11. The statement of Theorem 9 fails for l = 1 if Theorem 1 holds and discontinuous families are allowed. For continuous families we do not decide it (Section 9.4).

## Method

The condition is Lambda_h = const, where Lambda_h is the critical perimeter of triangles with a given phase. Claim 2 gives an explicit approximate right inverse of its linearisation. Its small divisors are those of gamma. Claim 4 shows that the rotation number of gamma moves with
eps, so Diophantine values occur and can be kept fixed. Claim 3 gives a start with error of order eps^27. A Newton scheme for the table, the conjugacy of gamma and one free direction then converges on complex strips of width 2^-j. The strips shrink to zero, so the limit is C^infinity.

## Reproduce

    python3 -I verify.py        # standard library only, about 20 s, expected output in check_output.txt

* `proof.md` : statement and complete proof. Sections 5 to 7 contain all estimates of the convergence proof with explicit exponents and strip levels.
* `verify.py` : exact arithmetic in Q(sqrt3, i) for claims 3, 4, 5. Decimal arithmetic with 60 digits for claims 1 and 2 (numerical checks, not proofs). Integer arithmetic for claim 6. Negative controls are included. Printed error sizes are rounded up.
* `table_n5_eps0.01.json` : cosine coefficients of the approximate table of claim 1.
* `src/series.py` : the exact series code. `src/newton.py` : the Newton scheme of the proof in double precision (needs numpy). `src/hp_table.py` : the search for the table file (needs numpy).
* `runs/table_*.log` : output of that search. The off-grid spread is 2.0e-21, 7.1e-28, 4.5e-26, 1.9e-29, 5.2e-25 for 10, 20, 26, 40, 60 modes (n = 5, eps = 0.01). It is not monotone, because the least squares problem is badly conditioned. For n = 7, eps = 0.01 it is 3.8e-24.
* `runs/newton_*.log` : output of the double precision scheme. The file name lists m, eps, steps, order of the starting series, grid points and, if given, the difference step (default 1e-6). The three errors E_1, E_2, E_3 are those of Section 6 of the proof. For eps = 0.01, n = 5, steps 0 to 3: E_1 is 2.6e-5, 4.7e-9, 4.3e-14, 9.8e-15. E_2 is 4.3e-4, 5.7e-7, 3.8e-10, 2.3e-10. E_3 is 7.7e-3, 3.7e-9, 5.6e-10, 4.9e-10.
  So E_2 and E_3 stall. This is the resolution of the script. With the difference step 1e-4 in place of 1e-6, E_2 falls to 1.1e-11 (`newton_-5_0.01_3_1_60_1e-4.log`). With 40, 60, 100 grid points E_3 ends at 1.9e-8, 4.9e-10, 6.8e-11 (`newton_-5_0.01_3_1_40.log`, `newton_-5_0.01_3_1_100.log`). For eps = 0.03 the scheme did not converge from the order 3 start.
  The high modes in these logs are affected by the resolution of the script. They are no evidence for smoothness.

## What stays open

* Analytic tables. The proof gives C^infinity only.
* Families that depend smoothly on eps for all small eps. The proof uses a Cantor-like set of eps.
* Explicit admissible values of eps. The constants C in the proof are not computed.

## Closest earlier results

* The 2022 seminar abstract quoted above announces the opposite for all nearly circular domains.
* arXiv 2107.03499 (Kaloshin, Koudjinan), Theorem 9, and arXiv 1711.10541 (Zhang), Corollary 2.7, claim the opposite along deformations of the disk. See claim 5 and Section 9 of `proof.md`.
* arXiv 2503.07488 (Koudjinan, Ramirez-Ros) treats persistence of one resonant caustic to high finite order and lists the pair 1/2, 1/q as a problem to study.
* arXiv 2106.06956 (Bialy, Tsodikovich): a k-fold symmetric table with a circle of k-periodic orbits is a disk. There is no conflict, since n is coprime to 3.
* N. Innami, Kodai Math. J. 11 (1988), 17-24, constructs C^infinity curves other than ellipses with one family of billiard triangles through every point. Constant width is not claimed there.
* New here: tables other than disks with both properties (none was found in the literature search), the reduction to one circle map, the formal solutions, the twist formula and the convergence proof.
