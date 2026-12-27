# Two-term gravity-wave count in a prismatic tank: proved for all acute shore angles

**Result.** For every triangular tank with $`L,M\gt 0`$ and $`0\lt \alpha,\beta\lt \pi/2`$,

```math
N(T)=\frac{LM}{4\pi}T^2+\Big[\frac L{2\pi}+\frac M\pi(C(\alpha)+C(\beta))\Big]T+O_{\Sigma,M}(T^{2/3}),\qquad C(\theta)=\frac1{2\pi}\int_0^\infty\frac{p\coth(pu)-\coth u}{\sinh u}du,\quad p=\pi/\theta .
```

This answers the question as stated: the law is true, for the ordinary count. The full proof is in `proof.md`. It also covers right angles and every bounded simply connected Lipschitz cross-section whose walls are straight near the shore.

## Claims
1. **Wedge waves.** At every angle $`a\le\pi/2`$ and every oblique wavenumber there is an explicit bounded solution of the sloping beach problem with far field $`\sin(kx+\psi_a)e^{Ty}`$, an explicit phase $`\psi_a`$, and a remainder $`O(e^{-c\mu r})`$ with polynomial control of the constants (`proof.md`, Sections 1 and 2).
2. **Coefficient.** Edge waves, phase integral and end correction add up to $`C(a)`$ exactly, at every angle (Section 9).
3. **No level is missed.** For fixed large $`T`$ the negative levels $`-\mu^2`$ of the planar Robin operator with $`\mu\ge C\sqrt T`$ are exactly the predicted edge and surface levels, one for one, with error $`O(T^{-3})`$ (Section 6, Proposition 10).
4. **Counting law.** The displayed formula with remainder $`O(T^{2/3})`$ holds for every triangular prism with acute angles (Theorem 1, Section 8).
5. **Other cross-sections.** The same formula holds for angles in $`(0,\pi/2]`$ and general cross-sections with walls straight near the shore (Theorem 1).

## How to reproduce
`python3 -I verify.py` (numpy, scipy, mpmath, about 35 seconds on one core). It prints one line per claim and exits with 0 only if all pass. `python3 -I verify.py 3` runs one claim. The saved output is `check_output.txt`.

The program checks the wedge fields against the wall and surface conditions at 17 angles, compares the coefficient identity with high-precision quadrature at 19 angles, and compares predicted levels and counts with independent Ritz spectra of triangles and trapezoids and with the exact spectrum of a rectangular tank. It asks for exact agreement of all level numbers and counts, compares the number of planar levels at 90 further random values of $`T`$, and tests the explicit bounds of Lemmas 1 and 11. It contains negative controls that must fail. These are numerical tests of the formulas. The asymptotic statements rest on the written proof, not on the program.

`src/random_tanks.py` tests 60 random triangular tanks at three values of $`T`$ each (`runs/random_tanks.log`). The number of planar levels was predicted correctly in all 180 cases. The full count was equal to the predicted count in 179 cases and differed by 1 in one case, where an edge wave is close to its threshold.

## What is used, and what is new
* Used without proof: the planar index theorem of Levitin, Parnovski, Polterovich and Sher (arXiv 1709.01891v5, Theorem 1.1, and Proposition 1.3 for right angles).
* Closest earlier results: Mayrand, Senecal and St-Amant (arXiv 2007.15160v1) proved the law with $`o(T)`$ for $`\alpha=\beta=\pi/4`$ and a lower bound at angles $`\pi/(2q)`$. The proposers' public note claims the full law at angles $`\pi/(2q),\pi/(2r)`$ with $`q,r\ge2`$. It proposes $`C(\theta)`$ at all angles, without a proof of the law there. The plan to fix $`T`$, glue corner waves and use the planar index is also theirs.
* New: the law at all other angles, control of the corner waves uniform in the oblique wavenumber at every angle, a completeness argument that needs no convergence rate in the planar theorem, a proof that the wave count equals the proposed $`C(\theta)`$ at every angle, and the extension to general cross-sections. The function $`C(\theta)`$ itself is not new. It was proposed by the authors of the question, and it agrees numerically with a published wedge trace (arXiv 2611.02733, which does not state it for sloshing).
* Not claimed as new: Claim 1 is classical in substance. Explicit sloping beach solutions at general angle go back to Peters, whose papers we have not opened. Mayrand, Senecal and St-Amant already name this route in their Section 5.2: "Using the ideas of Peters in [18], it should be possible to find similar solutions in three dimensions". The derivation here is self-contained and adds the bounds needed for the count.

## Limits
* The constant in $`O(T^{2/3})`$ depends on the tank. The bounds in the proof contain a factor $`1/|\sin(\pi^2/(2a))|`$ and are not uniform when a non-special angle $`a`$ tends to a special angle $`\pi/(2q)`$. For each fixed tank this plays no role.
* The program gives numerical evidence only. It uses floating point numbers, not interval arithmetic, and its tolerances were chosen after the errors had been seen.
* The proof was read in full by one internal reviewer, who found no gap. No outside expert has read it.

## What stays open
Obtuse angles, walls curved near the shore, the best exponent in the remainder, and uniformity in the angles.
