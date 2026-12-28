# Exactly one marginal launch parameter for the high-spin tippe top

**Answer: yes.** For the launch problem as stated there is exactly one marginal kappa > 2. It satisfies

5.45663667718 < kappa* < 5.45663667720.

For 2 < kappa < kappa* the normal force reaches zero at a finite shifted time for all large spins. For kappa > kappa* contact persists on every fixed shifted horizon and the limiting velocity U(s) grows at least like a constant times s^2.

The proof is computer assisted. The full argument is in `proof.md`. The interval computation is in `verify.py`.

## Claims

1. The vector equations reduce, in the high-spin limit at fixed shifted time, to a planar system for (a, x) over q, and kappa is marginal exactly when that orbit has p > 0 forever and x < a/2 for all q >= 22. (Proved in `proof.md`, Sections 1 to 4. The program tests the algebraic identities exactly at random rational states, not the limit.)
2. Every kappa in (2, 5.45663658] loses contact. (412 parameter boxes, interval arithmetic, with Lemmas 9 to 11.)
3. Every kappa >= 5.45663678 gives sustained growth. (101 parameter boxes up to 64, then Lemma 8.)
4. For any two parameters r1 < r2 in a window that covers the gap, the differences at q = 17/2 satisfy x2 > x1 and -0.49 < (a2-a1)/(x2-x1) < -0.44, and a > 31.7. (Interval arithmetic, Proposition 13.)
5. From q = 17/2 on, two marginal orbits in the window would separate exponentially, although both have 0 < x <= (1+q)/2. So the window contains at most one marginal parameter. (Lemmas 14 to 17. The program checks the polynomial inequalities used there and in Lemma 6 exactly.)
6. kappa = 5.45663667718 loses contact and kappa = 5.45663667720 grows. With claims 2 to 5 and connectedness this gives the theorem. (Interval arithmetic and Section 7.)

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy, runs about one minute on one core, prints one line per claim and one line for six negative controls (wrong inputs that must be rejected), and exits 0 only if all pass. The output is stored in `check_output.txt`.

Other files:
- `certificate_boxes.txt`: the parameter boxes (hexadecimal end points of r, label). The checker integrates each box again with outward rounding. It does not search.
- `src/search.py`: the bisection that produced the boxes.
- `src/crosscheck.py`: independent floating-point tests. 400 random kappa agree with the threshold, and the full vector equations at spins 1e6 and 1e8 agree with the planar system at five kappa.
- `src/enclosure_test.py`: tests of the interval routines and enclosures against 50-digit arithmetic, with no failure.
- `runs/`: outputs of these programs.

## Closest earlier result

The note attached to the problem (github.com/DelicateNorman/tippe-top-contact, commit 890cd75) proves the reduction, the three possible outcomes, and that the marginal set is nonempty and compact inside (2.01, 64). It says that this proves existence but not uniqueness. New here: uniqueness, the value to about 2e-11, and the resulting sharp order of the two outcomes for all kappa.

For the method, arXiv 0911.4643 (Theorem 2) has a general uniqueness principle based on a growing function of two solutions, and arXiv 2101.08356 proves uniqueness of excited states of another equation by rigorous numerics on solutions and their variation. Neither treats this system.

## What stays open

Nothing in the stated question. Not covered: other offsets, inertias or friction laws, explicit error bounds at finite spin, and the motion after loss of contact. The uniqueness proof uses a computer. A proof without one is not given.

The limit of large spin in `proof.md`, Sections 2 and 3, is proved with constants that exist but are not computed. The definition of a marginal parameter asks for nothing more.

## Limits of the literature search

Two Linkoping theses on the tippe top (2010 and 2013) could not be opened, and the 2005 paper on self-induced jumping by Shimomura, Branicki and Moffatt was read as an abstract only. The launch family studied here is defined in the problem itself, and no search result treats it.

## Status of the problem

At the time of writing the problem is a pending proposal (issue 10695) without a permanent number.
