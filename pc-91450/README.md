# Which two binary periods hide the largest parallax error: the formula holds for every d>0

**Result.** The conjectured limit is true. For every fixed d>0,

    lim_{T->inf} R_T(d) = 1 - max_{x>=d} max{G(x),H(x)},   G=s^2+3s'^2,   H=2s^2/(1+s(2x)),   s(x)=sin(x)/x.

The key step is a sharp inequality for the two-frequency quotient F(x,y). If |x|<|y| then F(x,y) is strictly less than the maximum of G and H over [|x|,inf). So the worst pair of periods always merges on one side of the year or straddles the year symmetrically.

The maximum M(d) is also given explicitly:

| range of d | M(d) | worst pair of offsets |
|---|---|---|
| 0<d<=a | G(d) | merging at d |
| a<=d<=xi | H(xi), between 0.0911216960 and 0.0911216961 | (xi,-xi) |
| xi<=d<=b | H(d) | (d,-d) |
| d>=b | max of G over [d,inf) | merging |

Here 3.89721530144 < a < 3.89721530145, 4.60159163195 < xi < 4.60159163196 and 4.732537699 < b < 4.732537700.

## Claims

1. Reduction. For T>max(L,4d), L=35 pi/6, alpha=1-L/T: alpha[1-M(alpha d)] <= R_T(d) <= 1-max_{d<=x<=T/4} max{G,H}. This is a written proof (`proof.md`, Section 2), not a computation. The program tests the exact arithmetic facts it uses (window support, sign condition, zeros) in fractions, and illustrates the result in floating point.
2. The inequality for F holds for 0<x<=13/8, both signs of y (Lemmas 4 and 5).
3. It holds for x>=13/8 and y>x of the same sign (Lemmas 6 to 8).
4. It holds for x>=13/8 and y of the opposite sign (Lemmas 6 to 8).
5. The table above (Theorem 2).
6. Together: the limit formula for every d>0, with maximizing pairs only on y=x and y=-x (Theorems 1 and 3).

Claims 2 to 5 combine written arguments with strict inequalities that `verify.py` proves in interval arithmetic with outward rounding and exact fractions.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, one core, about 15 seconds). It exits 0 only if all claims and the negative controls pass. The saved output is `check_output.txt`. The interval arithmetic assumes IEEE double precision with rounding to nearest. mpmath is used only to test the enclosures. The box checks stop if a tested bound is not finite, and in all other comparisons an undefined value counts as a failure.

Further checks, not needed for the proof:

- `src/second.cpp` is a second implementation of the box checks of Lemmas 5, 7 and 8, so that they do not rest on one interval library. It uses hardware directed rounding, automatic differentiation and adaptive bisection, and shares no code with `verify.py`. It closes every box in about 2 seconds (output in `runs/second.log`). It does not repeat Lemma 4 (the series near 0) and Lemma 9 (the regimes). Compile and run: `g++ -O2 -frounding-math -msse2 -mfpmath=sse -o second src/second.cpp && ./second`.
- Two different random tests compare F with the claimed maximum. The one inside `verify.py` (Claim 6) uses 8000 pairs in double precision with a quadrature projection. The one in `src/indep.py` uses 12000 other pairs with 50 digits, up to x=2500 and down to |y|-x=1e-12 (output in `runs/indep.log`).
- `src/scan.py` is the first exploratory scan (output in `runs/scan.log`).

## Method

With m=(x+y)/2 and h=(y-x)/2, m^2F is an analytic function of sin m, cos m, 1/m and h^2. The tail up to infinity becomes a compact box in the phase of m and 1/m. Each box is closed by one of three tools: a value bound, a negative slope in y down to |y|=x, or a negative slope in h^2 at a fixed midpoint. Near x=0 an exact series replaces the boxes.

## Closest earlier result and what is new

The closest earlier result is the research note of the proposers, Zhang and Cui (https://github.com/DelicateNorman/binary-parallax, commit 65a4162). It proves the reduction to F, the formula for all sufficiently small d and all sufficiently large d without explicit thresholds, and M(d)=H(xi) for 3.9<=d<=xi. It says "The general case is open here." New here are the inequality for all pairs, including pairs on the boundary |x|=d, the formula for every d>0, and the explicit regimes with their thresholds. A related extremal question with two exponentials, for the sign function, is in Sharipov, arXiv:1411.2467. It does not give this result.

## What stays open

Nothing in the stated question. The result is for the model of the question: circular observer orbit, target at the ecliptic pole, uniform continuous coverage, squared residual. Other ecliptic latitudes, real scanning laws and noise are not treated.
