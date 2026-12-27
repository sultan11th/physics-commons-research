# The slope threshold for charge skipping in a bent Coulomb chain is $`(\sqrt3-1)/\sqrt2`$

**Result.** $`s_c=(\sqrt3-1)/\sqrt2=0.517638\ldots`$, so the answer to the question of the problem is yes. Up to this slope every addition gap satisfies $`\Delta_k\ge1/|P_{M-1}-P_0|\gt 0`$. For every larger slope budget there is an explicit chain with $`\Delta_{M/2}\lt 0`$ and strictly positive hopping. The same method gives the threshold $`\tan(\frac12\arctan\sqrt{1+\alpha})`$ for the repulsion $`r^{-\alpha}`$, for every $`\alpha\gt 0`$.

**The chain.** For $`0\lt \varepsilon\le1/10`$ let $`3p^2+4\varepsilon p=1`$, $`\cos2\theta=p`$. Bonds of length $`1`$ at angle $`+\theta`$ alternate with short bonds of length $`\varepsilon`$ at angle $`-\theta`$. There are $`N`$ periods on each side of one central bond of length $`2`$ at angle $`+\theta`$. The slopes are below $`s_0(1+\varepsilon)`$ with $`s_0=(\sqrt3-1)/\sqrt2`$.

## Claims

1. If $`s(P)\le s_0`$ then $`\Delta_k\ge1/|P_{M-1}-P_0|`$ for all $`k`$, all site energies and all hopping. This is the result of the proposers' note. A full proof is included for completeness.
2. For the chain above the energy of a spin state is a weighted sum of squared height differences. All weights are positive except some between short bonds on opposite sides of the centre, and these have a closed leading form.
3. For all $`0\lt \varepsilon\le1/10`$, $`N+1\ge2\varepsilon^{-4}`$, half-degree gates $`v_i=-\frac12\sum_jw_{ij}`$ and $`\sum t_i\le0.0375\,\varepsilon^4`$, the chain with $`M=4N+2`$ sites has $`\Delta_{M/2}\le-0.2\,\varepsilon^4\lt 0`$.
4. Two explicit chains are certified with integer arithmetic: $`M=80454`$ at slope below $`0.5662`$, and $`M=3202`$ at slope about $`0.6469`$. Neither is below the earlier bound $`0.519355`$. Below it the examples come from claim 3 (for $`\varepsilon=1/302`$ about $`6.7\cdot10^{10}`$ sites suffice), so they rest on the proof and not on a separate numerical certificate.
5. The slopes in claim 3 tend to $`s_0`$. Hence $`s_c=s_0`$, and at most $`0.58\,\delta^{-4}+2`$ sites suffice for slope below $`s_0+\delta`$ when $`\delta\le s_0/10`$. The infimum is not attained.
6. For the repulsion $`r^{-\alpha}`$ with any fixed $`\alpha\gt 0`$ the threshold is $`\tan(\frac12\arctan\sqrt{1+\alpha})`$. This is an asymptotic theorem without explicit constants.

New here: claims 2 to 6, and the equality $`s_c=s_0`$. Known before: claim 1 and $`s_c\lt 0.519355`$ (Zhang and Cui, note in the repository DelicateNorman/bent-coulomb-arrays, commit 3cef8f1).

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy, sympy and mpmath, takes a few seconds, and prints one PASS or FAIL line per claim. The output is saved in `check_output.txt`. The general statements are proved in `proof.md`. A PASS line does not mean that the program proves the general statement. The program checks the identities, the constants, the finite chains and random instances. It includes negative controls (slope above the threshold, a central bond of length $`1`$, too few periods). `src/explore.py` is the numerical exploration and is not part of the proof.

## What stays open

The question itself is settled. We do not claim that the number of sites has the best order in $`\delta`$. Claim 6 does not say how small $`\varepsilon`$ and how large $`N`$ must be for a given $`\alpha`$. The problem was posted on 2026-12-27, so the statement that the result is new rests on searches made on that day.
