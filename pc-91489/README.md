# The least action of a half-turn with zero angular momentum is C^1 in the minimum separation

**Question** (Physics Commons PC-91489, proposed in issue #14414)**.** Is I(d) continuously differentiable throughout sqrt(1-sqrt(3)/2) < d < 1/sqrt(2)?

**Answer: yes.** For every d in the open interval the minimizing shape loop is unique up to symmetry, and I is C^1. It is not C^2: the second derivative jumps at exactly two values of d. This is a computer-assisted proof. Its interval arithmetic assumes that library values of sin, cos, arcsin and arccos have absolute error below 1e-13.

Put R = arccos(1-d^2), so R runs from 30 to 60 degrees. The problem is to find the shortest loop on the unit sphere from the pole P that avoids three caps of radius R centred on the equator and has area 2 pi modulo 4 pi. Its length is F(R), and I = F^2/8.

## Claims

1. Every stationary loop pattern other than three explicit ones is longer than a certified admissible loop or has the wrong area. (Interval search in `verify.py`, under the stated assumption on the library functions. Five patterns are excluded by hand in Lemmas 7 and 9 of `proof.md`.)
2. On the three patterns SS, SL and aba the area condition has exactly one root for each R. So the minimizing loop is unique up to rotation by 120 degrees, reflection and time reversal. (Lemma 10. The program checks the inequalities that the lemma uses.)
3. F is C^1 with F'(R) = alpha (cos R + sin R cot t), where alpha is the total contact angle and t the radius of the free arcs. So I is C^1. (Proved in Lemma 8 and Theorem 1. The program only tests the identities in 50-digit arithmetic.)
4. The contact pattern changes at exactly two radii, R1 in (57.083731, 57.083732) and R2 in (58.085050, 58.085051) degrees. They correspond to d1 in (0.675712, 0.675713) and d2 in (0.686542, 0.686543). (Signs by intervals, uniqueness in Lemma 11.)
5. F'' jumps from a value in (88.12, 88.14) to one in (-558.40, -558.38) at R1, and from one in (-235.81, -235.80) to one in (329.00, 329.01) at R2 (per radian squared). So I is real analytic on the three open pieces and not C^2 at d1 and d2. (Intervals, with the formulas of Lemma 12.)

Values certified for the loops used as upper bounds, which are the minimizers by the theorem:

| R (degrees) | F(R) | pattern |
|---|---|---|
| 35 | [6.308769, 6.308779] | SS |
| 45 | [6.572210, 6.572215] | SS |
| 55 | [7.806748, 7.806756] | SS |
| 58 | [8.940128, 8.940133] | SL |
| 59 | [9.312751, 9.312762] | aba |

## Reproduce

`cd out && python3 -I verify.py` (numpy and mpmath, about one minute on one core). It prints one line per claim and exits with 0 only if all pass. The saved output is `check_output.txt`. The run includes two negative controls: a cut-off that is too long is refused, and the winning pattern is detected when it is not set aside.

`src/independent_test.py` is not part of the proof. It builds 400 random contact patterns as curves in space and compares length and area with the formulas (largest mismatch 1.2e-6, the sampling error). It checks the collision lemmas and tests the signs of Lemmas 9 to 11 at random points.

It also minimizes free polygons with 48 edges from random starts. Vertices and edge midpoints stay outside the caps, the cap radius is raised in steps, and a result is kept only if no edge enters a cap by more than 0.05 degrees.

| R (degrees) | F(R) | best polygon |
|---|---|---|
| 32 | 6.28711 | 6.28707 |
| 40 | 6.39546 | 6.39805 |
| 50 | 6.92174 | 6.93037 |
| 56 | 8.14915 | 8.19739 |
| 57.6 | 8.80047 | 8.85228 |
| 58.6 | 9.15022 | 9.20885 |
| 59.6 | 9.59247 | 9.68011 |

Only the polygon at R = 32 is shorter than F, by 0.00004, and its edges enter a cap by 0.049 degrees. The others are longer by up to 1 percent, as expected for a coarse polygon. This is a consistency test and not a proof. Several starts do not converge, and at 57.6 and 58.6 one of the two seeds gave no result. Logs are in `runs/`.

## What the proof assumes

- Library values of sin, cos, arcsin, arccos have absolute error below 1e-13. The largest error seen in the test against 50-digit values is below 4e-16.
- IEEE double arithmetic with correct rounding of + - * / and square root.

## Closest earlier result

X. Zhang and Z. Cui, "A half-turn with zero angular momentum" (note that poses the question, commit 13e3f92), gives the reduction to the sphere, 2 pi < L(d) <= L(d_0) on the interval, local Lipschitz continuity, and the criterion that I is C^1 if and only if all minimizers at each spacing have the same weighted contact length. It leaves the question open. New here: the minimizers for every R in the open interval, their uniqueness, the C^1 conclusion, the two transition values and the failure of C^2. J. Hu, M. Prandini and S. Sastry (2003) study optimal planar motions with a minimum separation. They do not impose zero angular momentum and do not treat the dependence on the separation.

## What stays open

Nothing of the stated question. The end points of the interval are not part of it and are not treated. The exclusion of the other patterns is by computer, and a proof by hand of that step is not given.
