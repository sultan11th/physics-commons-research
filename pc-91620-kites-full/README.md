# Yes: every strictly concave axisymmetric four-body kite is spectrally unstable for every 7/8 < e < 1

**Answer: yes.** This settles the question as stated, for all masses, all shapes and all eccentricities in the open interval (7/8, 1).

## Result

**Theorem.** Let four positive masses form a strictly concave central configuration that is symmetric about the line through the interior body and one vertex. Let 7/8 < e < 1. Then the monodromy matrix of the full planar Newtonian variational equations along the homographic orbit of eccentricity e has a Floquet multiplier of modulus strictly greater than one.

**Corollary.** Together with Theorem C of Hu and Wu (arXiv:2612.05960) for 0 <= e <= 7/8, every such kite is spectrally unstable for every 0 <= e < 1.

Hu and Wu left this case open. They write after their Theorem C: "the intermediate interval (7/8, e_H] remains open for general axisymmetric kites".

## How the proof works

Give the two wings mass 1 and put them at (0, 1) and (0, -1). The kites are then the points of a chart 0 < x < sqrt(3), 0 < t < 1 (Lemma 1 of `proof.md`). The proof has four parts.

1. If det R < 0 for the 4 x 4 shape stiffness R, there is a real multiplier above one. This is a theorem of Hu and Wu (arXiv:2611.40162, Theorem A). It covers x <= 1/4 and x >= 1 by Proposition 7.1 of arXiv:2612.05960.
2. On the main part of the chart a quadratic form grows along the flow. One certificate covers all e in (7/8, 1) at once.
3. Near t = 1 a trace formula gives tr M > 8.
4. A thin exceptional set remains, less than one percent of the chart. Its treatment is new, but the criterion is not. The criterion is the reversible half-period test of Hu and Wu (arXiv:2612.05960, Appendix B.1, with Proposition 3.5 of arXiv:2611.40162). New is its use with analytic interpolation on the whole range up to e = 1. Let N be the solution map over half an orbit. A 4 x 4 matrix G is built from N and its inverse. Its eigenvalues are (mu + 1)^2/(4 mu) for multipliers mu. For a stable kite its symmetric functions satisfy |e1| <= 4, |e2| <= 6, |e3| <= 4 and |e4| <= 1. These functions are analytic in the shape and in log beta, beta = sqrt((1 - e)/(1 + e)). We bound them on a complex neighbourhood, so interpolation has an explicit error bound. On every one of 5610 boxes one of the four bounds fails at each point. A limit form covers beta <= exp(-46.2), that is the limit e -> 1.

All four functions are needed. Near x = 0.4520844118, t = 0.8935955469, beta = 0.0199365606 the first three vanish together, while e4 is about 2.455e17. (This is a numerical remark and not used. The functions change fast there. At the point rounded to five digits they are already large.)

## Claims

| Claim | Statement | Status |
|---|---|---|
| 1 | tr M > 8 or det R < 0 for 0 < 1 - t <= l(x), 1/4 <= x <= 1, all e in (7/8, 1) | `proof.md` Section 5. The finite inequalities are checked completely in every run (5062 boxes) |
| 2 | The growth inequality of Section 4 holds on every box of `certificate.json` | complete check with the argument `full`, log `runs/verify_full.txt`. The default run repeats a sample |
| 3 | The boxes of claim 2 and the region det R < 0 cover the main part of the chart in every eccentricity ring | checked completely in every run |
| 4 | Every kite in the exceptional set is unstable for all 7/8 <= e < 1 | `proof.md` Section 6. The cover of all 66194 cells in all 32 bands is checked with integers in every run. The box test was done completely by `src/check_exceptional.cpp`, log `runs/check_exceptional.txt`. The default run compares the log with the certificate and repeats a sample with a second implementation |
| 5 | The reduced equation, the invariants, the constant of Lemma 12 and the bounds agree with separate computations | numerical test, not a proof |
| 6 | Wrong input is rejected (the form of another kite, a Kepler block in two places, a wrong dominant copy, a cover with one box removed) | negative controls |

The theorem follows from claims 1 to 4 with the written proof and two cited results of Hu and Wu, which are arXiv preprints: Theorem A of arXiv:2611.40162 and Proposition 7.1 of arXiv:2612.05960.

## Reproduce

`python3 -I verify.py` in this folder. It took 501 seconds on one core and prints one line per claim. The saved output is `check_output.txt`.

This default run does **not** repeat everything. It tests 465 of the 2135 boxes of claim 2 and 42 of the 5610 boxes of claim 4. The boxes are the hardest ones and a random choice. The complete checks are these.

- `python3 -I verify.py full` checks claims 1 to 3 completely. It took 514 seconds on one core (`runs/verify_full.txt`).
- `src/check_exceptional.cpp` checks all 5610 boxes of claim 4. The compile command is in its first lines. A box is accepted only if its margin (lower bound of an invariant divided by the allowed size) is above 1. The smallest margin is 1.097. The log is `runs/check_exceptional.txt`. It is one complete run of the program in this folder. It took 118 minutes with 95 threads, that is 165 core hours. A box is tested first with a very generous bound for the rounding errors. If it fails then, or passes with a margin below 1.09, the program repeats the test with a sharper rounding bound, which is proved in Section 6.7, and a higher Taylor order. This happened for 30 boxes. All of them pass the second test with a margin of at least 1.42, and their lines end with the word `second`.
- Every line can be rerun alone with `./check_exceptional exceptional_boxes.txt FIRST LAST`. In the complete run half of the lines took less than 32 seconds on one core, nine of ten took less than 3 minutes, and the slowest took 72 minutes. A line that is run alone uses all threads unless `OMP_NUM_THREADS` is set. For example, line 1648 took 34 seconds with 50 threads and line 5071 took 42 seconds with 36 threads.
- A quick check reruns 100 random lines among those that took less than 30 seconds, here with 50 processes. The first command compiles the program. The last command compares the new lines with the log without the time in column 18, and prints the numbers of compared and of different lines. It took 37 seconds with the compilation and gave `100 0`.

```
g++ -std=gnu++17 -O3 -march=native -ffp-contract=off -fopenmp -o check_exceptional src/check_exceptional.cpp -lquadmath
awk '$7=="ok" && $18<30 {print $1}' runs/check_exceptional.txt | shuf -n 100 > lines.txt
xargs -P 50 -I{} sh -c 'OMP_NUM_THREADS=1 ./check_exceptional exceptional_boxes.txt {} $(({}+1))' < lines.txt | grep '^[0-9]' > rerun.txt
awk '{t=$1; $18=""} NR==FNR {a[t]=$0; next} {n++; d+=($0!=a[t])} END {print n, d+0}' runs/check_exceptional.txt rerun.txt
```

- `python3 -I verify.py lines 0 5610` repeats the test of all 5610 boxes with a second implementation in numpy. It uses the same formulas for the bounds as the C++ program, so it tests the code and not the formulas. All passed (`runs/numpy_all.txt`). It took 14 core hours. This implementation does not bound the rounding at the nodes, so it is a control and not part of the proof. In band 31 the two programs use different ranges of the third variable. There only the second of the compared sizes must agree. The margins of the two implementations differ. The numpy margins contain no rounding bound, and its enclosures are wider than those of the C++ program, so single margins are smaller. The smallest one is 1.008.

**Kind of arithmetic.** Claims 1 and 3 use interval arithmetic and integers. Claim 2 uses floating point with ten times the derived rounding allowance. The program for claim 4 uses double precision for the bounds, double-double precision for the node values, and quadruple precision for the change to Chebyshev coefficients and the bisection, with the error bounds of Section 6.7. It is not interval arithmetic. So claims 2 and 4 rest on derived a priori error bounds for floating point operations and not on outward rounding of each operation. The operation counts in these bounds were made by hand. `src/test_checker.cpp` compares these bounds with quadruple precision on random boxes. The largest quotient of a deviation or an error and its bound was 0.95 (`runs/test_checker.txt`).

**Software.** Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1, g++ 11.4.0.

## Files

- `proof.md`: the full proof. `sources.md`: the sources opened. `log.md`: the course of the work.
- `certificate.json`: boxes and recipes for claims 1 to 3. `exceptional_boxes.txt`: the boxes for claim 4.
- `src/search_main`, `src/search_exceptional`: the programs that found the certificates. They are not needed for the proof.
- `src/deep_test.py`: an independent test of e1 and e2 at small beta (`runs/deep_test.txt`). It shares only the matrix R with the other programs. It uses other variables, another integrator, and a backward integration for the inverse.
- `src/random_test.py`, `src/sample_test.py`: earlier direct tests. The smallest leading modulus found among 200 random kites of the exceptional set was 690, and a single kite at e = 0.8751 gave 540.7 (`runs/random_test.txt`). `src/direct_test.py`: 240 more random kites, smallest found 622.4 (`runs/direct_test.txt`). These are the smallest values in samples and not lower bounds.

## What stays open

- Nothing in the question as stated. At e = 7/8 the theorem of Hu and Wu applies.
- The result is for planar perturbations of axisymmetric kites. General strictly concave configurations without symmetry stay open for intermediate eccentricities.
- The proof is computer-assisted. We give no explicit lower bound for the leading multiplier.

## Relation to earlier results

- **Closest earlier result.** X. Hu and L. Wu, arXiv:2612.05960 (arXiv preprint), Theorem C: instability for e in [0, 7/8] and for e in (e_H, 1) with an e_H < 1 that is not explicit, and for all e on the centered equilateral family with a neighbourhood of unspecified size. New here: the whole interval (7/8, e_H] for all axisymmetric kites. The stability criterion of part 4 is their half-period test (Appendix B.1), which they use for e in [0, 7/8]. Our proof does not use their result near e = 1.
- **Public issue #16159** (same author, partial result): the same theorem outside the exceptional set. Its proof is repeated here as parts 1 to 3, so this folder is complete in itself. New here: part 4, which removes the exceptional set. This makes the bounds on the area and on the masses of that set unnecessary.
- **Correction to #16159.** One negative control of its program was described as a Kepler block, but the matrix used, diag(3, 0, 3, 0), is not one. The Kepler block is diag(3, 3, 0, 0). The control is corrected here, and the program rejects the true Kepler block. The theorem of #16159 is not affected.
- **Public issue #16105** by gitchw (partial result): instability for 7/8 < e < 1 if the inner mass is in [1/24, 1/9] or the outer mass is in (0, 27/100], [23/64, 7/10] or [9/8, 4/3], with wing masses 1. The theorem contains these statements. Its explicit trace bound on two shape rectangles is not implied by our result. Nothing from it is used.
- **Public issue #17211** by DTitovAI (partial result, posted on 2026-12-31 at 23:33 UTC): instability for 7/8 <= e <= 2047/2049 on a set of shapes that contains the exceptional set of #16159, and so with #16159 for all kites in this range. It was public before this result. Its criterion on the half orbit is of the same kind as part 4. It uses two traces and two products of determinants, and it encloses the flow on boxes of parameters. It leaves 2047/2049 < e <= e_H open, as it says itself. Our theorem covers all e in (7/8, 1), so it contains this result. The two were found independently, and nothing from #17211 is used here.
- **Numerical work.** S. Stasevicius (Master thesis, TU Delft 2022) sampled both concave cases for several eccentricities and found no stable case. This agrees with the theorem.
