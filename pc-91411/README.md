# Sharp exponential rate of the largest reverse power through a wide strip

**Result.** The limit exists for every cone $`|u|\le\sin\theta_0`$, $`0\lt \theta_0\lt \pi/2`$. With $`c_0=\cos\theta_0`$ and $`\cos\theta_c=c_0/3`$,

```math
\Lambda=\lim_{L\to\infty}-\frac1L\log B(L)=2\int_{\theta_0}^{\theta_c}\frac{(\cos t-c_0/3)^{3/2}}{(c_0-\cos t)^{1/2}}\,dt .
```

For the cone of the question ($`a=\sqrt3/2`$, $`\theta_0=\pi/3`$):

```math
0.2933631298739432642\lt \Lambda\lt 0.2933631298739432643 .
```

This is a full solution of the question as stated. The proof is in `proof.md`. It is elementary: contour integrals, Hardy space projections and one saddle point.

## Claims

1. Reduction. $`-B(L)`$ is the lowest value of the quadratic form with kernel $`\frac1{2\pi}\cot\frac{t-s}2\sin(L(\sin t-\sin s))`$ on $`[-\theta_0,\theta_0]`$. The form is a difference of two compressed Hardy projections (Section 1 and Lemma 1).
2. Upper bound. For every $`\kappa\lt \Lambda`$ there is $`C`$ with $`B(L)\le Ce^{-\kappa L}`$ for all $`L\ge1`$. An explicit function $`m`$, analytic and bounded by 1 in the disc, is exponentially close to $`e^{2iL\sin t}`$ on the arc (Lemma 2, Proposition A).
3. Lower bound. For every $`\kappa\gt \Lambda`$, $`B(L)\ge e^{-\kappa L}`$ for all large $`L`$. An explicit trial beam is given (Lemma 3, Proposition B).
4. Sign lemmas. The real part of the phase derivative has the needed sign on two vertical lines, for all parameters (Lemmas 5 and 7).
5. Value. $`\Lambda/\pi`$ is a series of positive terms, rational for $`\theta_0=\pi/3`$, with a geometric tail bound. It gives the digits above in exact arithmetic and any further digits. Also $`\frac\pi3c_0^2\lt \Lambda\lt \frac\pi3c_0^2/\sin\theta_0`$ (Section 6).
6. Theorem. Claims 2 and 3 together give the limit.

## Reproduce

`cd out && python3 -I verify.py` (numpy and mpmath, under one minute on one core). The saved output is `check_output.txt`.

A separate program, `src/large_L.py` (needs gmpy2), computes $`B(L)`$ up to $`L=1024`$ with its own discretisation. Its output is `runs/large_L.txt`. For $`\theta_0=\pi/3`$ the slopes of $`-\log B`$ over the doublings from $`L=64`$ to $`1024`$ are $`0.3127`$, $`0.3066`$, $`0.3022`$ and $`0.2978`$. They decrease towards $`\Lambda=0.29336`$. This is a numerical test in multiple precision and not part of the proof.

What PASS means. Claim 5 is an exact rational computation. For claims 1 to 4 the program tests the proved statements numerically on concrete data (floating point or 32 to 60 digits), and the proof is in `proof.md`. For claim 6 it computes $`B(L)`$ by an independent discretisation at $`L=16,64,96,128`$ and checks that the slopes of $`-\log B`$ (0.3143, then 0.3111) decrease towards $`\Lambda`$ and that $`B(16)`$ agrees with the certified value of the proposers. That is a consistency test, not a proof. Each of claims 1 to 5 has a negative control.

Proposition B holds for $`L\ge L_3(\eta)`$ with a constant that is not explicit. In the claim 3 test the row $`\theta_0=\pi/3`$, $`L=128`$, $`\eta=0.12`$ is below that threshold. There the bound of Lemma 3 is negative and the reverse fraction of the trial beam, about $`e^{-52.86}`$, is smaller than $`e^{-\kappa(\eta)L}\approx e^{-49.97}`$. That row tests only that the flux is negative and that Lemma 3 holds. In the other two rows the bound of Lemma 3 is positive and $`e^{-\kappa(\eta)L}`$ is exceeded.

## Closest earlier result and what is new

- X. Zhang and Z. Cui (the proposers' note) prove $`c_1e^{-C_1s}\le B\le C_2e^{-s/100}`$ with $`s=L\delta^2\ge1`$, $`\delta=\pi/2-\theta_0\le\pi/4`$. The two rates differ, and neither the limit nor a value is given. The kernel, the projection formula and the contraction principle (Lemmas 1 and 2) come from that note. New here: Lemma 3, both explicit constructions, the existence of the limit, the formula and the value.
- T. Bothner, P. Deift, A. Its and I. Krasovsky (arXiv:1407.2910) treat the sine kernel determinant with $`\log\frac1{1-\gamma}`$ proportional to the size by a Riemann-Hilbert analysis of genus one. It has a different kernel and no negative eigenvalue. We do not use it, but the phase function here is of the same elliptic type.

## What stays open

- A proved correction term. In the computed data $`-\log B(L)-\Lambda L`$ grows much more slowly than $`L`$. The order of this growth is not determined.
- Explicit constants at finite $`L`$.
- Uniformity as the cone opens together with $`L\to\infty`$, which is the momentum floor problem of quantum backflow.
