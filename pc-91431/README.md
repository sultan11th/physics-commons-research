# The limiting prefactor of the minimum worst residual water hammer exists

**Answer to the question: yes.** With $`C(D)=\cosh(\pi D/2)R(D)`$, the limit of $`C(D)`$ as real $`D\to\infty`$ exists and is a finite number $`L`$.
It is the minimum value of an explicit limit problem, and $`1\le L\lt 2.153`$. The lower bound 1 is not new. The proposers' note states the stronger $`L\gt 1.03696`$.

The limit problem lives on functions of the phases $`\tau\sqrt{r^2x^2-1}`$, where $`\tau=\pi D/2`$ and $`r`$ runs over the ratios of odd integers.
The phases of different harmonics may be correlated in it. That is why treating them as independent does not give the limit.

## Claims

1. $`C(D)`$ converges to a finite $`L\ge1`$ as real $`D\to\infty`$, and $`L`$ is the attained minimum $`V`$ of the limit problem. Proved in `proof.md`, Sections 1 to 5. The new part is the convergence and the limit problem. The lower bound $`L\ge1`$ is weaker than the $`1.03696`$ of the proposers' note and is only given because its proof is short.
2. Reduction. An admissible profile can be replaced, at arbitrarily small cost, by a smooth one with finitely many phases. The key step averages Fejér kernels over tiles of the group of odd rationals. Proved in `proof.md`, Section 4.
3. Construction. Every such smooth profile gives a genuine monotone closure (a positive measure) for every large real $`D`$, with the same cost in the limit. Proved in `proof.md`, Section 5.
4. $`L\lt 2.153`$. The certificate `certificate.json` proves, with exact rationals and outward rounding, that the value of the limit problem is below 2.153 (`proof.md`, Section 6). The step from the limit problem to $`L`$ is claim 1.
5. The best uncorrelated profile with nonincreasing amplitude has the closed form value $`\frac4\pi\exp(-\sum p_n\log(np_n))`$ over odd $`n`$, with $`p_n=\frac2\pi(\arcsin\frac1n-\arcsin\frac1{n+2})`$. It lies in $`(2.37550,2.37551)`$, so the limit is strictly smaller. Proved in `proof.md`, Section 7, number certified.

What PASS means. Claims 4 and 5 are rigorous computations about the limit problem. No program can confirm claims 1, 2 and 3 in full. For them the checker tests ingredients of the proof (the model, the recovery of phase coefficients from a schedule, the label rotation including labels with $`rx\lt 1`$, exact tile weights, the repair function, positivity and sampled peaks of real schedules at three durations). Those three claims rest on the written proof and should be judged by reading it.

## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy, scipy and mpmath, takes about 10 seconds, and exits 0 only if all claims pass. The saved output is `check_output.txt`.

- `src/design_cert.py` is the search that produced the certificate. It is not part of the proof.
- `src/independent_check.py` tests claim 4 at random points with separate code. Output in `runs/independent_check.txt`.
- `src/lp_small_d.py` solves grid versions of the original problem for $`D`$ from 2 to 6. Output in `runs/lp_small_d.txt`. The approximate values of $`C(D)`$ lie between 1.30 and 1.52. They are neither upper nor lower bounds and say nothing rigorous about the limit.

## Closest earlier result

The proposers' note (https://github.com/DelicateNorman/water-hammer-ringing, unrefereed) proves $`1.03696\lt \liminf C\le\limsup C\lt 2.69366`$ and states convergence as open.
It already has the Fourier form, the positive kernel, a weak-star limit of the fastest oscillation, and the equidistribution of finitely many phases.
New here: convergence, the exact limit problem with correlated phases, the reduction to finitely many phases, matching schedules for every large $`D`$, and the bound 2.153.
Theorems of the same type for one function without harmonics are Widom's limit for Chebyshev polynomials (quoted in arXiv:1505.02604) and the limit of Eremenko and Yuditskii (arXiv:math/0604324).

## What stays open

The exact value of $`L`$, and a rate of convergence. The proof uses compactness and gives no rate.
