# A universal positive energy for the ends of a condensate interface at a hard wall

**Result.** The answer to the question is yes. For every fixed rectangle with $`(\pi/L)^2+(\pi/H)^2\lt 1`$,

```math
\lim_{K\to\infty}\frac{E_K-E_\infty+K^{-1/4}A-K^{-1/2}B}{K^{-2/3}(c_0^{2/3}+c_H^{2/3})}=\Xi ,
```

with one number $`\Xi`$ for all rectangles, and $`\Xi\ge0.0350\gt 0`$. $`\Xi`$ is the infimum of an explicit renormalised energy on the quarter plane, in which $`L`$, $`H`$ and $`K`$ do not appear.

## Claims

1. The limit exists and is the same number $`\Xi`$ for all admissible rectangles. Proved in `proof.md`, sections 1 to 8. The program does not prove this claim. It checks the algebraic identities and scalings exactly, and it tests in floating point that the quotients in two boxes extrapolate to the value obtained from the quarter-plane problem alone.
2. $`0.64844062769985\le\ell\le0.64844062770006`$. Certified by an exact trial pair and a residual bound (section 10).
3. The part of the quarter-plane energy above height $`6`$ is at least $`-0.013928`$. The slice inequality is proved in section 9. The number is an interval evaluation.
4. The box functional $`F_6`$ of section 9 has infimum in $`[0.0489,0.04943]`$, and $`F_4`$ in $`[0.0478,0.04845]`$. Certified with exact polynomials, closed boundary integrals and the residual bound of section 11.
5. $`\Xi\ge0.035005`$, so $`\Xi\ge0.0350\gt 0`$. This follows from claims 2 to 4 and inequality (9.4) of `proof.md`. The smaller box alone gives $`\Xi\ge0.030745`$.

## Idea of the proof

An exact algebraic identity writes the energy of any competitor as the energy of an explicit base pair, plus a linear residual, plus a form that is coercive uniformly in $`K`$. The residual has size $`K^{-1/3}`$ in the dual norm, and up to small errors it lives at the two ends. Blowing up at the ends gives the quarter-plane problem and both bounds. For the sign, the quarter plane is cut at a height $`N`$. Above $`N`$ a one-dimensional comparison with the layer gives an explicit bound. Below $`N`$ the singular terms cancel, and a polynomial trial pair with an exact residual bound gives the rest.

## Reproduce

`python3 -I verify.py` in this folder (Python 3.12, numpy, scipy, sympy, mpmath, about 70 seconds on one core). It reads `certificate.json`, prints one line per claim and four negative controls, and exits with 0 only if all pass. The output is in `check_output.txt`.
`src/make_certificate.py` and `src/explore.py` produced the certificate in floating point. The checker does not use them. `src/box_energy.py` computes box energies and `src/tip_energy.py` the quarter-plane functional for larger $`N`$. Their logs are in `runs/`.

## Closest earlier result

The proposer's note (github DelicateNorman/condensate-wall-endpoints, commit 6050b7d, unreviewed) proves $`E_K=E_\infty-K^{-1/4}A+K^{-1/2}B+o(K^{-1/2})`$ and bounds the numerator from above by $`C K^{-2/3}`$. It has no lower bound at that scale, no limit and no sign. These three are new here. The splitting identity is known in one dimension from arXiv 2110.00422, Theorem 4.

## What stays open

The exact value of $`\Xi`$, a proved upper bound near the numerical value, a convergence rate, and uniformity in $`L,H`$.

**Numerical value (not proved).** $`\Xi\approx0.0513`$. The quarter-plane problem alone gives $`0.0513`$. The energies $`E_K`$ in the boxes $`6\times6`$ and $`5\times9`$ extrapolate to $`0.0513`$ and $`0.0513`$ to $`0.0514`$. The convergence is slow. In the $`5\times9`$ box the quotient is still negative at $`K=10^{10}`$. An earlier version of this folder gave about $`0.052`$, which came from a mesh that was too coarse at the corners.
