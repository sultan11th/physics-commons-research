# The daily modulation factor 7/10 persists in every joint limit

**Result.** The answer to the question is yes. Along every sequence $`m\to\infty`$, $`\epsilon\to0`$, with no relation between the rates, $`S_m(\epsilon)^{1/m}/\epsilon\to7/10`$. More generally, if the sine $`2/5`$ of the obliquity is replaced by any fixed $`s\in(0,1]`$ (and $`c=\sqrt{1-s^2}`$), the limit is $`(1+s)/2`$.

The missing direction was a joint upper bound. We prove an explicit one. For $`m\ge4`$, $`0\lt \epsilon\le e^{-24}`$ and $`\ell=\log(1/\epsilon)`$,

```math
S_m(\epsilon)\le840\sqrt m\ \epsilon^m\Big(\frac{1+s}2+\epsilon^{1/4}\Big)^m e^{m\mathcal H(6/\ell)},\qquad \mathcal H(x)=-x\log x-(1-x)\log(1-x).
```

**Idea.** A contour integral over plane waves in complex null directions gives exact harmonic functions attached to one null cone of the annual circle. Their size on the surface is controlled by a segment integral with total weight close to 1, so the estimate loses nothing with $`m`$. We start from the polynomial that vanishes to order $`m`$ on the circle. We remove only the part of its daily pattern that carries at least $`r_0=\lceil6m/\ell\rceil`$ powers of the product of the two daily amplitudes. Cutting the total degree to $`2m-1`$ then costs $`C^m\epsilon^{r_0}`$, which is negligible at every relation between $`m`$ and $`\epsilon`$.

## Claims

1. **Exact transform.** The integral $`T`$ of `proof.md`, Section 2, is harmonic, has the segment formula (2.2), and $`\operatorname{Im}T[\mu^m]`$ is a multiple of the extremal polynomial $`\mathcal O[(\rho^2-1)^{m-1}]`$. Proved. The program compares three independent formulas for $`T`$ in 60-digit arithmetic (agreement to $`10^{-30}`$).
2. **Removal step.** The kept part has rate at most $`(1+s)/2+\epsilon^{1/4}`$. The removed part has degree at most $`m-2r_0`$, frequency at most $`m-j`$ at order $`j`$, and coefficient sum at most $`2\cdot2^m`$. Proved. The program checks the identity exactly for $`m\le40`$ and the root bound on random data.
3. **Explicit upper bound (Theorem 1)** for all $`m\ge4`$, $`\epsilon\le e^{-24}`$, $`0\lt s\le1`$. Proved. The program checks the 13 main constants with outward-rounded intervals and builds 8 of the polynomials.
4. **Lower bound (Theorem 2).** $`\liminf S_m(\epsilon)^{1/m}/\epsilon\ge(1+s)/2`$ along every joint sequence. Proved in full in Section 5. The program checks the two exact identities and the tube inclusion.
5. **The limit is exactly 7/10** at $`s=2/5`$. It follows from claims 3 and 4. The program evaluates the upper bound in outward-rounded intervals in four regimes of $`m`$ against $`\log(1/\epsilon)`$ and gets at most 0.700820, 0.700073, 0.700452 and 0.700001.
6. **Finite instances.** $`S_8(10^{-22})\le(0.65\epsilon)^8`$, $`S_{12}(10^{-32})\le(0.66\epsilon)^{12}`$, $`S_{16}(10^{-40})\le(0.67\epsilon)^{16}`$, $`S_{20}(10^{-50})\le(0.68\epsilon)^{20}`$, from constructed polynomials with exact rational coefficients. The grid maximum is enclosed in midpoint-radius arithmetic, a grid inequality of M. Riesz passes from the grid to the whole surface, and the final comparison is exact (`proof.md`, Section 6).

A PASS line covers only what it names as tested. The uniform statements rest on `proof.md`.

## Reproduce

`python3 -I verify.py` inside this folder (about 25 seconds, one core, needs numpy and mpmath). The output is in `check_output.txt`. Negative controls: the wrong null cone, a wrong amplitude bound, an enlarged tube, the pattern without the removal step, and finite bounds with a constant smaller by 0.02.

`src/lp_test.py EPS m1,m2,...` is a separate test (needs scipy). It finds the best polynomial by a linear program on a grid, without the construction. For $`m\le6`$ and $`\epsilon=0.1,\,0.01,\,0.0001`$ the smallest sampled ratio at the pole is between 0.937 and 1.000 times the fixed-order value $`C_m\epsilon^m`$. See `runs/`. This is floating-point evidence and not part of the proof.

## Earlier work and what is new

The closest earlier result is the note of X. Zhang and Z. Cui that poses the question (https://github.com/DelicateNorman/daily-speed-moments, commit 65cc8cde, proposal issue #14127). It proves the reduction to harmonic polynomials, the fixed-$`m`$ equivalent, the joint lower limit $`7/10`$ and a joint upper bound $`6^{-1/8}\lt 0.7994`$. It says: "The unresolved direction is a matching joint upper bound or a sequence forcing a larger value." New here are the matching joint upper bound with an explicit form, the exact transform behind it, and the general value $`(1+s)/2`$. Our Section 5 follows the structure of their Section 9. It is written out in full with explicit index ranges, so that this answer does not depend on the note. At $`s=2/5`$ the lower bound therefore has two written proofs.

Not read: J. Siciak, Asymptotic behaviour of harmonic polynomials bounded on a compact set, Ann. Polon. Math. 20 (1968) 267-278. The publisher refused the download, and the library pages we tried gave no full text. By its title it treats a fixed compact set. A theorem of that kind would give at most the limit $`m\to\infty`$ at fixed $`\epsilon`$, not the joint limit. This is an inference from the title. Nothing here uses the paper.

## What stays open

The speed of convergence. The upper bound has a relative error of order $`\log m/m+\log\ell/\ell`$. We do not know if the second term is needed when $`m\gg\ell`$. No rate is given for the lower bound. The model is the idealized scan of the question, without noise.
