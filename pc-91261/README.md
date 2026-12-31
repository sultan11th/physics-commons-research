# No: breaking axial symmetry gives strictly more static repulsion, at arbitrarily large contrasts

**Question.** An isotropic electric dipole sits at unit height above dielectric designs $`A\subset\{x_3\le0\}`$ with contrast $`\chi`$. $`R(\chi)`$ is the supremum of the normalized upward static force over all bounded measurable designs, and $`R_{ax}(\chi)`$ is the supremum over axially symmetric ones. Is $`R_{ax}(\chi)=R(\chi)`$ for every finite $`\chi\gt 0`$?

**Answer: No.** There are constants $`c\gt 0`$ and $`\chi_*`$ with

```math
R(\chi+1)-R_{ax}(\chi)\ge\frac{c}{\chi\log\chi}\qquad(\chi\ge\chi_*).
```

$`R`$ is bounded and nondecreasing, and $`\sum1/(n\log n)`$ diverges. So $`\sum_n[R(n)-R_{ax}(n)]=\infty`$, and $`R_{ax}(n)\lt R(n)`$ for infinitely many integers $`n`$. No container, material budget or feature size is assumed. The constants $`c,\chi_*`$ are not explicit. The proof shows that contrasts with a strict gap exist, infinitely many of them and arbitrarily large, but it names none.

## Claims

1. (Main theorem, proved in `proof.md`.) The inequality above holds. Hence $`R_{ax}(\chi)\lt R(\chi)`$ at arbitrarily large contrasts, on a set of $`\chi`$ of infinite measure.
2. Meridional slits of vacuum fraction $`1/(\chi+1)`$ in material of contrast $`\chi+1`$ act in the fine limit like contrast $`\chi`$ in the meridional directions and $`\chi/2`$ in the azimuthal direction. Contrast $`\chi`$ itself is a limit of layered designs of any larger contrast. (Proved in Lemmas 2 and 3. The formulas are checked in exact arithmetic.)
3. $`R(1)\gt 0`$, by far tilted layers. (Proved in Lemma 4. The sign is checked exactly.)
4. The constants of the comparison argument: $`\int|s|\lt 2.6`$, $`\|\zeta\|^2=3/2`$, $`|\phi|\le7f`$ below the plane for every axial design and contrast. (Proved in Section 3. The arithmetic is checked exactly.)
5. Exact gain formula: cutting an axial design where $`\phi\lt 0`$ changes the force by $`2\pi\chi\int_A\tilde f\phi^-/\rho\ge\frac{2\pi}7\chi\int_A(\phi^-)^2/\rho`$, where $`\tilde f`$ is the potential profile after the cut. The uniform estimates of Lemmas 5 to 10 hold. (Proved in Sections 3 and 4. Tested numerically on 30 random axial masks with contrasts from 1 to $`10^6`$.)

## How the proof works

Here $`f`$ and $`\phi`$ are the radial profiles of the total potential of a horizontal dipole and of its height derivative. If a nearly optimal axial design leaves a gain of only $`o(1/(\chi\log\chi))`$ for contrast $`\chi+1`$, then the leakage of the $`\phi`$ current in the azimuthal direction is tiny. A logarithmic energy estimate and a decay estimate in hyperbolic distance in the $`(\rho,z)`$ half-plane show that the current cannot escape to the axis or to infinity either. The induced field of $`\phi`$ then vanishes, the design becomes invisible for both dipole orientations, and its force tends to zero. This contradicts $`R\ge R(1)\gt 0`$.

## Reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, about 15 seconds on one core). The output is in `check_output.txt`. The line for claim 1 says only that the ingredients and the comparison sum pass. The theorem itself is not tested by the program and rests on the written proof. Negative controls: a wrong volume fraction, layers at a near point (attraction), cuts where $`\phi\gt 0`$ (they lower the force), and the constant 1 instead of 7 (it fails).

## What stays open

- The constants are not explicit, because one step uses weak compactness. No specific contrast with a strict gap is named.
- It is not shown that the gap is strict for all large $`\chi`$ or at moderate or small $`\chi`$.
- The size of the gap is bounded below only in the summed form above.

## Closest earlier result

Public issue #12539 of the Physics Commons (yuema137) shows that both suprema are $`\pi\chi^7/69672960+O(\chi^8)`$ as $`\chi\to0`$, so $`0\le R-R_{ax}=O(\chi^8)`$. It states neither equality nor a strict gap at a fixed contrast. The problem statement PC-91261 (issue #11291) reports positivity at every contrast and the common small-contrast coefficient. New here is the strict inequality itself, at contrasts tending to infinity. The proof does not use these results. Venkataram, Molesky, Chao and Rodriguez (arXiv:1911.10295) give upper bounds on repulsion. They state that these bounds "do not rule out the existence of other repulsive geometries even for isotropic dipoles". They also expect that optimal structures found by inverse design "will look very different from the high-symmetry geometries proposed thus far". So the answer No agrees with their expectation. They give no theorem and no comparison of axial and general designs.
