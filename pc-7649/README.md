# Nonelliptic billiard tables with a 1/2 caustic and a p/q caustic

**Question.** Can a convex billiard table other than an ellipse carry rational caustics for two different rotation numbers? (Question 4.7 of arXiv 1804.03737: "Are there plane billiards, other than ellipses, that possess rational caustics with two different values of the rotation numbers?")

**Answer: yes.** This is Theorem 1. For **every** reduced fraction p/q in (0, 1/2) there are strictly convex C^infinity tables that are not ellipses and carry both a 1/2 caustic and a convex C^infinity p/q caustic.
Their support functions are h(t) = 1 + eps cos(nt) + O(eps^3), for any odd n >= 3 with n = +-1 mod q (and more n, see condition (N)) and for eps in a set of positive measure with density 1 at 0. They converge to the unit disk in C^infinity. Simplest cases: n = 5 for the pair 1/2, 1/3 and n = 3 for the pair 1/2, 1/4.

**Status of the proof.** Theorem 1 is proved on paper in `proof.md`. No program verifies it. The constants in the estimates are not computed, so no explicit eps is certified. A reader has to check Sections 5 to 7 by hand. For general p/q nobody but the author has checked these sections line by line so far. This is the main risk of the result, and a check by an outside expert is welcome. Section 7.1 of `proof.md` lists every place where the rotation number enters them. The checker tests the exact algebra, the bookkeeping of exponents, and approximate tables as an illustration.

**Conflict with a public announcement.** A seminar abstract of E. Koudjinan (joint work with V. Kaloshin and K. Zhang, ISTA, 23 May 2022, https://ista.ac.at/en/news-events/event/?eid=3784) says: "There are no nearly circular domains with two coexisting rational caustics of period two and three."
Theorem 1 for p/q = 1/3 contradicts this. Both cannot be true. We found no paper with a proof of the announcement. See Section 10.2 of `proof.md`.

**Relation to our solution of PC-8380.** That solution, posted at the same time, proves the case p/q = 1/3 in the form "constant width and a circle of 3-periodic points do not force a disk". The convergence proof here is the same scheme. New here are all other rotation numbers p/q, the closed formulas in claims 4 and 5, and the statements on the caustics as curves.

## Numbered claims (each has a line in the checker)

1. **Main theorem** (Theorem 1, proved in `proof.md`, Propositions 6.2 and 8.2). The checker only illustrates it. On approximate tables for 1/3, 1/4, 1/5, 2/5 and 3/8, chords tangent to the p/q caustic stay tangent after each reflection and close after q reflections. The tangency defects are at most 2.7e-27 (coefficient file) and between 1.9e-19 and 1.1e-12 (truncated series).
   The uncorrected tables 1 + eps cos(nt) and a wrong caustic fail by a much larger amount.
2. **The 1/2 caustic, and not an ellipse** (Proposition 8.3, Lemma 8.4). All normals are double normals of length 2. Their envelope lies inside the table and has exactly n cusps. A table of constant width with a mode n >= 3 is not an ellipse. Checked exactly on the coefficient lists.
3. **Exact reduction of the linearised problem** (Lemmas 2.1 to 2.3). Let sigma be the half turn, g the order q map of the polygons and gamma = sigma g. Along width preserving directions the linearised condition becomes one weighted cohomological equation over gamma. The logarithm of the weight is odd under a reflection that reverses gamma, so its mean is zero.
4. **Second order formula and formal solutions** (Lemma 3.1, Proposition 4.1). With mu = pi p/q and D_k = k cot(k mu) - cot(mu), the second order term of the critical perimeter is q sin(mu) times the sum of D_k D_l u_k u_l e^{i(k+l)t} over k + l in qZ. The first order term cos(nt) extends to a formal solution to all orders. Exact arithmetic for ten cases.
5. **Twist** (Proposition 4.2). gamma is formally conjugate to the rotation by pi + 2 mu + a_2 eps^2 + ... with a_2 = n cot(n mu) (n cot(n mu) - cot(mu))^2, which is not zero. Exact arithmetic for ten cases.
6. **Bookkeeping of the Newton step** (Proposition 6.2). The new error is at most C (eps s)^{-22} e^2, the changes are at most C (eps s)^{-14} e, and 74 percent of the strip width s is kept. The checker recomputes these exponents from the rules of Section 5. It does not check the rules themselves.

## Method

Both caustics exist if h has constant width and a function Lambda_h (the critical perimeter of q-gons with a given phase) is constant. Claim 3 gives an explicit approximate right inverse of the linearisation. Its small divisors are those of gamma. By claim 5 the rotation number of gamma moves with eps, so Diophantine values occur and can be kept fixed.
Claim 4 gives a start with error of order eps^27. A Newton scheme on shrinking complex strips converges to a C^infinity table.

## Reproduce

    python3 -I verify.py        # standard library only, about 30 s, expected output in check_output.txt
    python3 -I verify.py 4 5    # selected claims only

* `proof.md` : statement and complete proof.
* `verify.py` : exact arithmetic for claims 2, 4, 5 and 6. Decimal arithmetic with 60 digits for claims 1 and 3 (numerical tests, not proofs). Negative controls are included.
* `table_n5_eps0.01.json` : cosine coefficients of an approximate table for 1/3, taken from our PC-8380 solution. It is the best found in a search. At this eps the envelope of the triangles is not convex yet. The convexity in Theorem 1 needs small eps, and at eps = 0.002 the checker finds a convex caustic.
* `src/cyc.py` : the exact series code. `src/fit.py` : an independent double precision fit (needs numpy).
* `runs/fit.log` : output of that fit. The columns are the spread of Lambda_h on a separate grid of 997 points, step by step. For 1/4 (n = 3, eps = 0.02), 1/5 (n = 3, eps = 0.03), 2/5 (n = 3, eps = 0.02), 1/6 (n = 5, eps = 0.01) and 3/8 (n = 3, eps = 0.02) it falls from between 7e-6 and 9e-5 to between 3e-15 and 3e-14 in the best runs. These are roundoff size values. They are evidence, not a proof.
* `src/newton.py` : the Newton step of Proposition 6.2 in double precision for general p/q (needs numpy and `src/cyc.py`). `runs/newton_*.log` : its output. The file name lists p, q, n, eps, steps, order of the starting series and grid points. The errors E1, E2, E3 are those of Section 6 of the proof.
  For 1/3 (n = 5), 1/4 (n = 3, eps = 0.01), 1/5 (n = 3), 2/5 (n = 3 and 9), 3/8 (n = 3) and 1/6 (n = 5, eps = 0.001 and 0.002) E1 falls to at most 1e-14 in three steps, and E2 and E3 end between 2e-11 and 6e-10, which is the resolution of the script.
  Two cases stall: 1/4 at eps = 0.02 and 1/6 at eps = 0.005. A finer grid lowers the level of E1 there (for 1/4 from 1.3e-9 with 60 points to 4e-13 with 90), so we read this as lack of resolution. These runs test the formulas of the scheme. They prove nothing.

## What stays open

* Two rotation numbers that are both below 1/2, and three or more caustics on one table.
* Analytic tables. The proof gives C^infinity only.
* Families that depend smoothly on eps for all small eps. The proof uses a Cantor-like set of eps.
* Explicit admissible values of eps. No explicit eps is certified.

## Closest earlier results

* arXiv 2107.03499 (Kaloshin, Koudjinan), Theorem 9, claims the opposite for the pairs 1/2, 1/(2l+1) along deformations of the disk. Its proof uses Lemma 11, which fails as printed for f = e^{ix}. Its second order condition (22) agrees with claim 4 and admits cos(nt). For families that are discontinuous in eps the statement fails by Theorem 1. For continuous families we do not decide it (Section 10.4).
  Theorem 1 also disproves Conjecture 3 stated there (attributed to Tabachnikov) in the C^r topology for r = 2, ..., infinity.
* arXiv 1711.10541 (Zhang) proves rigidity of the pair 1/2, 1/3 in a class of symmetric analytic deformations (Section 10.5).
* arXiv 2503.07488 (Koudjinan, Ramirez-Ros) treats persistence of one resonant caustic to finite order and lists the pair 1/2, 1/q as a problem to study.
* arXiv 2610.24848 proves rigidity near noncircular ellipses from infinitely many rational caustics. There is no conflict, since our tables are near a disk and we establish two rational caustics on each.
* Issue 8418 on this problem gives triangle and quadrilateral families near an ellipse with approximate reflection of finite order. It states that it has no exact caustics. Here the caustics are exact.
* New here: the first tables other than ellipses with two exact rational caustics that our literature search could find, for every pair 1/2, p/q.
