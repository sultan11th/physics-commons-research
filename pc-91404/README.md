# The rate for reversing a fermionic domain wall in one chain traversal

**Result (full solution).** The limit exists and

```math
\lim_{n\to\infty}I_n=I^*=\frac1{k^2}-\frac{8E(k)}{\pi k}-2\log k+4\log 2-\sum_{j\ge1}\frac{e_jk^{2j}}j\in[0.28812401713852986365,\ 0.28812401713852986366],
```

where $`k\in[0.7927262347097804443,0.7927262347097804444]`$ is the root of $`\frac2\pi kK(k)=1`$, $`K,E`$ are complete elliptic integrals of modulus $`k`$, and $`(\frac2\pi K)^2=\sum e_jk^{2j}`$.
So the best probability of complete transfer within one traversal time is $`\exp(-n^2(I^*+o(1)))`$.

More generally, for the window $`0\le t\le 2nT`$ with any fixed $`T\lt T_c`$, $`T_c\in[1.2156411370,1.2156411371]`$, the rate is $`-2F(T)`$ with $`F`$ explicit (formula (0.1) in `proof.md`).
The lower bound for $`I_n`$ has error $`O(\log n/n)`$ and the upper bound has error $`O(\sqrt{\log n/n})`$.

## Claims

1. The amplitude is a Hankel determinant of the contour weight $`e^{-itx}/U_{2n}(x)`$ (Lemma 1). Proved. The identity is also checked in exact rational arithmetic for $`n\le6`$.
2. $`k(1)`$ and $`I^*=-2F(1)`$ lie in the intervals above. Rigorous outward rounded integer arithmetic.
3. $`B(1)\in[-0.2580748071,-0.2580748069]`$ is negative, so the equilibrium arc never meets $`[-1,1]`$ for $`t\le2n`$. Also the enclosure of $`T_c`$ and the sign that makes $`F`$ increasing. Rigorous outward rounded integer arithmetic.
4. The equilibrium arcs at all times are the images of one explicit curve under a holomorphic flow, and the energy is $`F(\tau)-\log 2\tau`$ (Lemmas 3, 4, 6). Proved. The program tests it in floating point.
5. Theorem: $`I_n(T)\to-2F(T)`$ for $`T\lt T_c`$, in particular $`I_n\to I^*`$. The time averaged probability has the same rate. Proved in `proof.md`. The program tests it on determinants up to $`n=64`$, evaluated at high precision, and by a fit in $`1/n`$, $`\log n/n^2`$, $`1/n^2`$. The form of the fit is an assumption, so this is a consistency test only.

## Idea of the proof

The $`n`$-fold contour integral gives an upper bound with the exact constant, for real and for slightly complex time, once the right contour is known. The contour is found by a flow that is regular at the ends of the arc, which reduces its existence to the sign of one number (claim 3).
At $`\tau=0`$ the rescaled determinant is known exactly and equals the upper bound to leading order. The logarithm of the modulus of an analytic function is subharmonic, so by Harnack's inequality and a Green function estimate the upper bound is attained, in the mean, along the whole time window. This gives the matching lower bound. No Riemann-Hilbert analysis is used.

## Reproduce

`python3 -I verify.py` (needs numpy, scipy, mpmath, about 20 seconds). Output in `check_output.txt`. Every claim has one line. The controls (shifted moments, infinite chain value, $`k=0.9`$, reversed flow) fail as they must.

## Closest earlier results

- The proposers' note proves $`0.018\lt \liminf I_n\le\limsup I_n\lt 1.96`$ and states that existence of the limit is not proved. Their endpoint rate at $`n=256`$ (0.28714177118) differs from $`I^*`$ by about $`0.2515/n`$, in line with our determinants.
- Moriya, Nagao, Sasamoto (arXiv 1901.07228, Section 5) have the elliptic rate for the current on the infinite chain. For $`n`$ particles crossing at $`t=2n`$ the scaled current is $`a=n/t=1/2`$ and the rate $`-n^{-2}\log`$ of the probability is $`4\Psi(1/2)\approx0.256805`$ (our evaluation of their Eqs. (5.17) to (5.19)), against 0.288124 here. That event allows any final positions and has no walls. It is a different function, equal to ours only as $`t/n\to0`$.
- Bezzaz et al. (arXiv 2609.18208) treat the return amplitude on the infinite chain by a complex Coulomb gas. The Coulomb gas and S-curve method is known. New here are the existence of the limit, its value, the finite chain function $`F`$, the transport of the contour by a flow, and the lower bound by subharmonicity.

## What stays open

Whether $`t=2n`$ is the exact maximiser for every $`n`$. Convergence of the rate at each single fixed scaled time (we prove convergence of its integral over the window). The $`1/n`$ correction. Windows with $`T\ge T_c`$, where the sign condition of claim 3 fails and the construction ends.
