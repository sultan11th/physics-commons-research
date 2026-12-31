# Four-body kites on orbits of eccentricity above 7/8: unstable outside a thin set of shapes

**This is a partial result.** The question asks about every strictly concave axisymmetric four-body kite and every eccentricity 7/8 < e < 1. We prove instability for all these eccentricities and for all shapes except a set that covers less than one percent of the shape chart. For the shapes in that set the question stays open on the interval (7/8, e_H] of Hu and Wu.

## Result

Give the two wings mass 1 and put them at (0, 1) and (0, -1). Let the inner axial mass m sit at (x, 0) and the outer axial mass n at (b, 0). The strictly concave kites are the shapes b = k + t(x + r - k) with k = sqrt(3), r = sqrt(1 + x^2), 0 < x < sqrt(3) and 0 < t < 1.

**Theorem.** Let 7/8 < e < 1. If the shape (x, t) is not in the exceptional set E, then the monodromy matrix of the full planar variational equations has a multiplier of modulus greater than one.

E is the set of shapes with 1/4 < x < 1, 0.86 < t < 1 - l(x) and det R(x, t) >= 0 that are not in [0.5, 0.65625] x [0.86, 0.92]. Here R is the 4 x 4 shape stiffness, and l(x) is a step function with values between 0.04 and 0.075, given in `proof.md`.

E lies in 0.414 <= x <= 0.768 and 0.86 <= t <= 0.961. Its area is at most 0.0162, which is at most 0.0094 of the area of the shape chart.

**Corollary in terms of the masses.** With wing masses 1, every kite whose inner mass is outside [1.633, 7.382] or whose outer mass is outside [0.849, 1.065] is unstable for every 7/8 < e < 1. With the theorem of Hu and Wu for e <= 7/8 it is unstable for every 0 <= e < 1.

## How the proof works

1. If det R < 0 there is a real multiplier above one. This is a theorem of Hu and Wu (arXiv:2611.40162, Theorem A). It covers x <= 1/4 and x >= 1 by their Proposition 7.1 in arXiv:2612.05960.
2. On the main part of the chart a quadratic form grows along the flow. One certificate covers all e in (7/8, 1) at once, including the limit e -> 1. It has seven eccentricity rings with 312, 224, 307, 299, 301, 304 and 388 boxes.
3. Near t = 1, where the inner mass dominates, a trace formula gives tr M > 8. Then some multiplier has modulus above one, because M has size 8.

## Claims

| Claim | Statement | Status |
|---|---|---|
| 1 | tr M > 8 or det R < 0 for 0 < 1 - t <= l(x), 1/4 <= x <= 1, all e in (7/8, 1) | `proof.md` Section 5, with the finite inequalities checked with rounding allowance on 5062 boxes. Each of the two dominant copies alone is checked to cover its own side of x = 1/sqrt(3), up to and across that point |
| 2 | The growth inequality holds on every box of the certificate | `proof.md` Section 4, with the finite inequalities checked in floating point with ten times the derived rounding allowance (this step is not interval arithmetic) |
| 3 | The boxes and the region det R < 0 cover the main part of the chart in every ring | checked, box arithmetic |
| 4 | The bounds on the area, the location and the mass ranges of E | checked with interval bounds |
| 5 | The reduced equation agrees with the 16-dimensional variational equations, and the enclosures agree with 50 digit values | numerical test, not a proof. It includes the orbit tables of all seven rings and the edge series against an independent 50 digit series |
| 6 | Three kinds of wrong input are rejected (the form of another kite, a Kepler block, a wrong dominant copy). Claims 1 and 3 also show that their covers fail when one box is removed | negative controls |

The theorem follows from claims 1 to 4 together with the written proof and the two cited results of Hu and Wu.

## Reproduce

`python3 -I verify.py` from inside this folder. It reads `certificate.json`. The saved output is `check_output.txt`. The run took 526 seconds on one core of a busy server.

Single claims can be run alone for a fast check, for example `python3 -I verify.py 4` (a few seconds), `python3 -I verify.py 3` (a few seconds) or `python3 -I verify.py 1` (about 80 seconds). Claim 2 takes most of the time.

**Libraries.** The run used Python 3.12.9, numpy 2.3.4, scipy 1.16.3 and mpmath 1.4.1. The certificate stores boxes, recipe parameters and bisection trees. The quadratic forms are explicit floating point numbers, but they are generated again at check time. Another linear algebra library can change their last digits. This cannot produce a false pass, because the inequality is checked for the forms of the current run. It could make a stored tree too coarse. In that case the program bisects the box further, and it reports how many boxes needed this. Claim 2 was also run with another kernel of the linear algebra library and passed without any such box (`runs/portability_test.txt`).

Two further programs are tests and not part of the proof.

- `src/random_test.py` integrates the 16-dimensional equations for 600 random cases. The smallest leading modulus found was about 690 for 200 random shapes inside E with 0.8751 < e < 0.95, about 1526 in a box around E, and about 11000 over all shapes (`runs/random_test.txt`). At the single point x = 0.6806, t = 0.9419, e = 0.8751 inside E it is about 541.
- `src/sample_test.py` evaluates the growth inequality directly at 3600 random points, without the enclosures. It also tests growth over 48 short orbit segments. Both held at every sample (`runs/sample_test.txt`).

## What stays open

- Shapes in E with e in (7/8, e_H]. The random test found strong instability there in every case tried, with a leading modulus above 540. This is floating point evidence and not a proof. The certificate method also works at the hardest points of E, but only on boxes of half width about 0.0002, so covering E this way would need millions of boxes.
- For shapes in E nothing is claimed beyond the results of Hu and Wu. Their theorem settles the line x = 1/sqrt(3) and an unspecified neighbourhood of it, also inside E.

## Closest earlier result

X. Hu and L. Wu, arXiv:2612.05960, Theorem C, proves instability of all axisymmetric kites for e in [0, 7/8] and for e in (e_H, 1), where e_H is not explicit. They state that the interval (7/8, e_H] remains open for general axisymmetric kites. For all eccentricities they treat the centered equilateral family with a neighbourhood |x - 1/sqrt(3)| < delta of unspecified size, the region det R < 0, and in Section 7.3 seven explicit rectangles, which all have t <= 0.645 and so lie inside our main region. New here is an explicit theorem for all e in (7/8, 1) on more than 99 percent of the shape chart. The numerical thesis of S. Stasevicius (TU Delft, 2022) reports Floquet multipliers of kites on eccentric orbits and finds some stable regions. We read only the record page of the thesis. By Theorem C(1) of Hu and Wu no strictly concave axisymmetric kite is stable for e <= 7/8, and by the theorem here none with shape outside E is stable for 7/8 < e < 1. So a stable kite of the thesis is not strictly concave, or its shape is in E and e is in (7/8, e_H].

## Comparison with public issue #16105

Issue #16105 by gitchw was posted at 13:20 UTC on 2026-12-31, while our final check was running. We found it afterwards and used nothing from it. It is also a partial result. It proves instability for all 7/8 < e < 1 if the inner mass is in [1/24, 1/9] or the outer mass is in (0, 27/100], [23/64, 7/10] or [9/8, 4/3], with wing masses 1. All these bands lie in the mass ranges of our corollary, since 1/9 < 1.633, 7/10 < 0.849 and 9/8 > 1.065. Its two shape rectangles, [5/16, 3/8] x (0, 49/256] and [13/16, 59/64] x (0, 9/64], lie in our main region t <= 0.86. So our theorem contains its instability statement and covers many more kites, for example all outer masses between 0.7 and 0.849 and all kites with t <= 0.86. Issue #16105 also proves an explicit upper bound for the trace and an explicit lower bound for the spectral radius on the two rectangles. Our theorem does not give these bounds. The whole question stays open after both results.
