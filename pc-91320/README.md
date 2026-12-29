# Two cracks in floating ice: there is exactly one spacing cutoff for perfect reflection

**Answer.** Yes, the count has the form asked for. There is exactly one $`d_*\gt 0`$ with $`N(d)=2`$ for $`0\lt d\lt d_*`$, $`N(d_*)=1`$ and $`N(d)=0`$ for $`d\gt d_*`$. It satisfies $`0.10827090577\le d_*\le0.10827090580`$. This is a full solution, by a computer-assisted proof for all $`m\ge0`$ and all $`d\gt 0`$.

The full argument is in `proof.md`. `verify.py` proves the inequalities it needs, in interval arithmetic with outward rounding.

## Claims

1. The determinant of the four edge conditions equals $`R_+R_-+4c^2L_+L_-`$, and it has a form in which the leading powers of the spacing and the leading logarithm cancel exactly.
2. For $`0\lt d\le0.107`$ there are exactly two perfect reflectors. The rescaled determinant $`Z/d^6`$ is strictly convex in $`m/d`$ on a strip that contains every zero, with second derivative above $`0.0019`$. Both dark tests are nonzero there, so each zero has a nonzero incident wave.
3. On $`[0.107,0.11]`$ the minimum of $`Z/d^6`$ over $`m`$ passes through zero exactly once, from negative to positive. This gives the single cutoff, $`d_*\in[0.10827090577,0.10827090580]`$. The one reflector at $`d_*`$ has $`m\in[0.03597625,0.03597627]`$.
4. There are no other zeros: $`Z\gt 0`$ for $`d\ge0.11`$ and every $`m\ge0`$, and for $`d\le0.11`$ outside the strip. Every perfect reflector has $`0\lt m\lt 0.0394`$.
5. The enclosures agree with an independent high precision evaluation at random points, and six wrong inputs are rejected. This claim is a test of the program, not a part of the proof.

Claims 2 to 4 combine inequalities proved by the program with the written lemmas in `proof.md`. A PASS line refers to the inequalities. The steps from them to the count are Lemmas 2 to 6 and Section 6 of the proof. In particular the series of the kernel (Lemma 3), the contour formula (Lemma 4) and the bound for the omitted series terms (Lemma 6) are hand proofs. The program tests them numerically but does not prove them.

## How it works

The limits $`d\to0`$, $`d\to\infty`$ and $`m\to\infty`$ are not treated by separate estimates. Stretched variables turn each of them into a bounded box on which the determinant is a convergent expression, and the boxes are covered like the others. At large spacing the kernel is an explicit sine, one decaying exponential and a completely monotone integral.

## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy, sympy and mpmath, takes about half a minute on one core and exits with 0 if all claims pass. The saved output is `check_output.txt`. The values printed there are rounded to nearest. The numbers in the claims above are the ones tested. The bounds for $`d_*`$, for its $`m`$ and the bound $`0.0394`$ are tested as exact decimals.

The two values that fix the digits of $`d_*`$ are only about $`5\cdot10^{-15}`$ in size. They exceed the width of their enclosures, and a 100-digit evaluation confirms both signs. After any change of the series code this line must be run again. The existence and uniqueness of $`d_*`$ do not depend on it.

* `certificate.json`: subdivision trees and test points. The checker replays them and does not search.
* `src/build.py`: made the certificate (`python3 -I src/build.py .`, about half a minute).
* `src/count_test.py`: a separate numerical count with other formulas. It agrees with the theorem at 32 of 32 random spacings between 2.3e-6 and 8.9 (`runs/count_*.log`).

## Closest earlier result

X. Zhang and Z. Cui, who posed the question, proved in their note (commit ee73fa7) that there are two reflectors for all sufficiently small $`d`$ and none for sufficiently large $`d`$ or $`m`$, without explicit thresholds. They certified one local fold in a square of half-side $`10^{-12}`$. The determinant, the dark tests, the kernel series and the idea of convexity for small $`d`$ come from that note. Porter and Evans (2006) observed numerically, in finite depth and at fixed material, that zeros of transmission occur only for close cracks.

New here: explicit ranges that cover every $`d`$ and $`m`$, the exclusion of any further branch or tangency, the uniqueness of the cutoff, and the bound $`m\lt 0.0394`$. The digits of the fold agree with the note and are not claimed as new.

## What stays open

Nothing in the question as stated. The theorem concerns deep water, normal incidence, equal plates, free edges and $`m\ge0`$. Finite depth, oblique incidence and $`m\lt 0`$ are not covered.

Limits of the prior-work search: two theses (T. D. C. Williams, Otago 2006, and C. Marangos, Bristol 2022, whose contents list a chapter on cracks in ice sheets) and two closed-access papers (Zhuchkova and Kouzov 2014, and a 2026 paper in Wave Motion on articulated joints) could not be opened. A third thesis (B. Wilks, Otago 2024) was opened and does not treat cracks.
