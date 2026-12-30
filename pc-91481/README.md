# One forward cross section does not identify a mixture potential

**Answer: disproved.** Equality of $`\Sigma_E(\theta)`$ at every $`\theta\gt 0`$, with the same known $`E`$, does not force equality of $`\mu`$. Both models lie in the stated class: $`V(r)=A\int d\mu(s)/(r^2+s)`$, $`\mu`$ a probability measure with compact support in $`(0,\infty)`$, $`V(0)\lt E`$.

**Explicit pair.** Let $`\hat\kappa(l)=30(l-1)^2(2-l)^2`$ on $`[1,2]`$, $`\hat f(x)=\frac\pi2\sqrt x\int\hat\kappa(l)(x+l)^{-3/2}dl`$ and $`c=A/E=10^{-5}`$. Model 0 has deflection $`\chi_0(b)=c\hat f(b^2)`$. Model 1 has $`\chi_1(b)=c\hat f(T^{-1}(b^2))`$ with $`T(x)=x-10^{-10}\hat f(x)^2`$. Both come from probability measures with continuous densities on compact intervals near $`[1,2]`$. Their cross sections agree at every angle. Their first two moments agree. Their third moments differ by exactly $`\frac{4\pi^2}{35}10^{-10}`$.

**Family.** The same holds for every $`c\le10^{-5}`$ and every real power series $`h`$ with $`\sum k|h_k|(4\cdot10^6)^{k-1}\le10^{-10}`$ in place of $`10^{-10}w`$, with $`T(x)=x-h(\hat f(x)^2)`$. So one cross section is shared by an infinite dimensional family of mixtures.

## Why it works

The shift of $`b^2`$ depends only on the angle, so it moves both ends of each annulus by the same amount and the area stays. It depends on $`\chi^2`$ through an analytic function, so the new deflection keeps the analytic structure of a mixture. The main step is the proof that the new density is positive up to both edges of the support.

## Claims

1. $`G=\hat f/\sqrt x`$ has an exact closed form, and one real power series describes it at both edges of the cut (`proof.md`, Section 2).
2. The function $`K_h`$ that gives the imaginary part of $`\log D`$ on the cut is at least $`3.8\xi^2\gt 0`$ for every $`h`$ in the family, where $`\xi`$ is the distance to the nearer edge of the cut (Section 5). All constants are checked in exact rational arithmetic.
3. For $`c\le10^{-5}`$ the map from the shear variable to $`r^2`$ is injective and covers the upper half plane, so each $`h`$ gives a true mixture with $`V(0)\lt E`$ (Sections 4, 6, 7). All constants are checked in exact rational arithmetic.
4. $`\Sigma_h(\theta)=\Sigma_0(\theta)`$ for every $`\theta\gt 0`$ (Section 8). The checker confirms this from the original deflection integral at six angles. For the explicit pair and for a random member, $`\Sigma/\pi`$ agrees within $`2\cdot10^{-21}`$, while the inner $`b^2`$ of the explicit pair moves by more than $`1.6\cdot10^{-11}`$.
5. If $`h_n`$ is the first coefficient that differs, the moments agree up to order $`2n`$ and moment $`2n+1`$ differs by $`\frac{h_n-h_n'}\pi(\frac\pi2)^{2n+1}B(2n+2,\frac12)`$ (Section 9). So the measures are distinct.

The Theorem is proved in `proof.md`. In `verify.py`, Part A is exact arithmetic for the constants of claims 2 and 3. Part B is 34 digit floating point evidence for claims 1, 3, 4 and 5 and is not part of the proof.

## Reproduce

`python3 -I verify.py` from this folder. It needs `mpmath`. It takes about 20 seconds on 8 cores and about 2 minutes on one core. The saved output is `check_output.txt`. Four negative controls are included: a larger $`h`$ and a larger $`c`$ must break the inequalities, a reweighted mixture must change the areas, and an odd shear must lose reality on $`(-1,0)`$.

## Closest earlier result and what is new

X. Zhang and Z. Cui, the note that poses the question (commit a0145a58). Its Section 4 already uses the shift of $`b^2`$ by a function of the angle. There the shift has compact support, and the note says that the new potential leaves the mixture class and "supplies no counterexample in the proposed class". The older analogue for equal periods in one dimension is the shear of arXiv:0707.4465. New here is an analytic shift in $`\chi^2`$ that stays in the class, with the proof of positivity, explicit constants and the moment formula. The result is consistent with the theorems of the note (two energies suffice, and one energy suffices for at most two atoms each).

## What stays open

The measures here are absolutely continuous, which the question allows. Whether one energy identifies measures with finitely many atoms, at least three in one of them, is not decided. The constants $`10^{-5}`$ and $`10^{-10}`$ are not sharp.
