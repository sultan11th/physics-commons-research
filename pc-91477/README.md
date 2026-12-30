# The half period survives for every damping and every switching rate

**Question (proposal issue 14367).** For the damped oscillator driven by a symmetric two-state force, is $`\liminf F/H\lt \limsup F/H`$ as $`s\to\infty`$ for every fixed $`a,\lambda\gt 0`$?

**Answer. Yes, for all $`a\gt 0`$ and all $`\lambda\gt 0`$.** There is no exceptional pair. The phase function $`P`$ in $`F(s)/H(s)=P(\log s)+o(1)`$ is never constant.

More is proved. $`P`$ is analytic in the strip $`|\mathrm{Im}\,x|\lt \pi/2`$, and with $`G(\delta)=\max_\xi|P(\xi+i(\pi/2-\delta))|`$ and $`h=\pi a`$,

```math
\lim_{\delta\to0}\frac{\log G(\delta)}{\log^2(1/\delta)}=\frac1{4\pi a}.
```

A constant function would give $`0`$. The limit depends on the damping only, not on the switching rate.

## Claims

1. For every $`a,\lambda\gt 0`$: $`\liminf F/H\lt \limsup F/H`$. (proof.md, sections 3 to 5)
2. The half-period matrices, suitably scaled, converge to a rank-one projection with error $`O(|s|^{-1/2})`$, uniformly for complex $`s`$ with $`\mathrm{Re}\,s\ge(2/M)\log|s|`$. So $`P`$ is analytic in the strip $`|\mathrm{Im}\,x|\lt \pi/2`$, and on the real axis $`F/H=P(\log s)+O(s^{-1/2})`$. (sections 1 to 3)
3. Exact formula: $`4P=Y_2\zeta_1-Y_1\zeta_2`$, where $`Y`$ is the scaled pair of conditional transforms and $`\zeta`$ is a convergent product of adjugate matrices. The ratio $`b=Y_1/(g\zeta_1)`$ satisfies the exact relation (10). (section 3)
4. The growth law above, with the sharp constant $`1/(4\pi a)`$. (sections 4 and 5)
5. The Fourier coefficients $`p_n`$ of $`P`$ satisfy $`\limsup(\log|p_n|+\pi n/a)/\log^2n=1/(4\pi a)`$. Infinitely many harmonics are present. (section 6)
6. The normalized even moments $`\mathbb E(X/X_0)^{2n}/(2H(2n/X_0))`$ equal $`P(\log(2n/X_0))+O(n^{-1/2})`$ and never converge. (section 6)

All six claims are proved in `proof.md` for all $`a,\lambda\gt 0`$. The program tests them at sampled parameters.

## Idea of the proof

If $`P`$ grew more slowly than claimed (for instance if it were constant), then $`b`$ would be almost periodic and free of zeros near the edge of the strip. Its winding number over one period would be a fixed integer. By the Cauchy-Riemann equations the mean of $`\log|b|`$ would be linear in $`\delta`$. But near the imaginary axis the conditional transforms are bounded below by a power of $`|s|`$, while $`|H|`$ is as small as $`\exp(-\log^2|s|/(4h))`$. This forces $`\log|b|\approx-\log^2(1/\delta)/(4h)`$, which is not linear in $`\delta`$.

## Reproduce

`python3 -I verify.py` (numpy, mpmath, one core, about 30 seconds). It exits 0 only if all six lines say PASS. The output is in `check_output.txt`.

What a PASS means:
- Claim 1: sampled values of $`P`$ differ at 8 parameter pairs by more than ten times an error estimate. The estimate is the change over the last level. It is heuristic, so this is a sample test and not a certificate, in particular at $`(a,\lambda)=(0.25,3)`$, where the largest and smallest values differ by a factor of only about 1.000007. The ratio $`P(\log1500)/P(\log100)`$ at $`a=2`$, $`\lambda=1/100`$ comes out as about 3.726, inside the enclosure (3.68, 3.77) of the note. A control with a constant phase function is rejected.
- Claims 2 and 3: the inequalities of Lemmas 1 and 2 and the exact identities hold at sampled complex points. A wrong sign is detected.
- Claim 4: the stored data `runs/growth.csv` (96 phases per period) are recomputed at sampled rows and fitted. A plain quadratic fit in $`L=\log(1/\delta)`$ gives 1.12 to 1.24 times $`1/(4h)`$ because of the $`L\log L`$ term. With $`(L+\log L)^2`$ in place of $`L^2`$ it gives 0.99 to 1.10 at five pairs. This correction is heuristic and was chosen after seeing data for the first pairs. The criterion (rows with $`L\gt 4`$, at least 8 rows, within 15 percent) was then fixed and tested on two new pairs, (0.25, 0.2) and (0.4, 1), which give about 1.00 and 1.09. At finite $`L`$ the ratio $`\log G/(L^2/(4h))`$ itself is still between 0.80 and 1.47 in the last fitted rows. All this is numerical support, not a proof of the limit.
- Accuracy of the growth data: the maximum over 96 phases is below the maximum over 1200 phases by at most 0.13 in $`\log G`$ at 18 test rows (`runs/growth_dense.csv`). In the fitted rows the relative change over the last level is below 0.01. In the rows for $`a=1`$, which are not fitted, it reaches 0.13. An earlier version of the table used 20 phases and a lower top scale. It was off by up to about 1.0 in $`\log G`$ and has been replaced.
- Claim 5: six harmonics computed at two pairs from two lines of the strip.
- Claim 6: moments up to order 300 from a recursion that uses only the equation of motion. It shares no formula with the half-period matrices.

The numerics are double precision with error estimates, not rigorous enclosures. The proof does not use them.

`src/growth.c` made the growth data: `gcc -O3 -ffast-math -march=native growth.c -o growth -lm`, then `./growth a lambda delta 96` for each row (1200 in place of 96 for the dense table).

## Closest earlier results

- X. Zhang and Z. Cui, the note that posed the question (github.com/DelicateNorman/active-oscillator-edge, commit 9daf6b4f). They prove existence of $`P`$, nonconstancy for all sufficiently small $`\lambda`$ at fixed $`a`$, that exceptional rates cannot accumulate in $`(0,\infty)`$, and an explicit interval of rates at $`a=2`$. New here: all $`a,\lambda\gt 0`$, the continuation to the strip, the exact formula, the growth law and the harmonics.
- G. Derfel, P. Grabner and F. Vogl, arXiv:0704.3952, Theorem 2.4 and Remark 2.9. A constancy criterion for the periodic factor of scalar Poincaré functions. The idea that a constant factor continues analytically and then contradicts growth is known from there. It does not cover this linear two-component system, and the winding argument here is different.

- Related background: Hilberdink's theorem on forced oscillation of the maximum modulus, quoted in W. Bergweiler, arXiv:1912.09897, Remark 3.2. It does not apply here, because $`F`$ has exponential type and the question concerns the direction in which $`F`$ decays (proof.md, section 7).

## Remark for numerical tests

The constants in Lemmas 2 to 4 grow at least like $`1/q=e^{\pi a}`$. For large $`a`$ (already for $`a=3`$) the asymptotic regime starts only at very large $`|s|`$. This does not affect the proof.

## What stays open

Nothing of the stated question. The proof gives no numerical lower bound for $`\max P-\min P`$, which can be very small for small $`a`$. It does not say if $`h`$ is the minimal period of $`P`$.
