# One nuclear forward intensity trace has the resolution order of the complex field

**Answer: yes.** In the centered model with thickness one, spectra on $`[-1,1]`$ and the intensity known on $`[0,1]`$, the worst-case modulus satisfies, for all $`L\ge2`$,

```math
\Omega(e^{-L})\le 2\cdot10^{11}\,\frac{\log L}{L}.
```

With the proposers' lower bound this gives the exact order $`(\log L)/L`$. Losing the phase costs at most a constant factor in the worst case. The proof is written in full in `proof.md`.

## Claims

1. Reduction. On every complex segment $`[0,t]`$, $`|t|\le1`$, the intensity difference determines a bilinear form $`\mathcal B(u,v)(t)`$ of the difference $`u`$ and the sum $`v`$ of the odd parts, with error at most $`174\,|t|^2(\|e\|+\|u\|\|v\|)`$ (Lemmas 1, 2).
2. Data and moments. Error $`e^{-L}`$ on $`[0,1]`$ gives error $`e^{-L/2}`$ on the unit disc for $`L\ge10^9`$. If $`W_1\gt 78/N`$, some moment of order at most $`N`$ differs by at least $`e^{-2N}`$ (Lemmas 3, 4).
3. Slow growth. There is a scale $`|t|\ge N^{-C}`$ at which $`u`$ and $`v`$ both grow almost like powers. On it there is one complex point $`t`$ at which each of them has a record along $`[0,t]`$ or is close to one monomial (Lemmas 5 to 7).
4. No cancellation. At this point $`|\mathcal B(u,v)(t)|\ge\frac1{20}|u(t)v(t)|`$, and so $`|u(t)v(t)|\le62\,e^{-L/2}`$ (Lemmas 8, 9).
5. Main result. $`\Omega(e^{-L})\le2\cdot10^{11}(\log L)/L`$ for all $`L\ge2`$. Also, intensity error $`\exp(-2\cdot10^9N\log N)`$ fixes all moments through order $`N`$ within $`e^{-2N}`$, up to one common reflection, for every $`N\ge2`$ (Theorems 1, 3).
6. Lower bound. $`\liminf\Omega(e^{-L})L/\log L\ge2`$, from the proposers' binomial pairs (Theorem 2).

## What the program does and does not check

`verify.py` tests every numerical constant of the proof with interval arithmetic or exact fractions. It tests the lemmas on random instances, verifies the lower-bound pairs exactly for the listed $`N`$, and runs six negative controls. The upper bound itself is an analytic theorem and rests on `proof.md`. A PASS line for claims 1 to 5 does not replace reading the proof. The explicit ranges $`L\ge2`$ and $`N\ge2`$ follow from inequalities in section 7 of `proof.md` whose constants the program checks. An outside analyst should read Lemmas 6 and 7 first, since they carry the analytic step and some of their constants leave little room.

## Reproduce

`python3 -I verify.py` from inside this folder (numpy and mpmath, one core, well under a minute). `--jobs 7` runs the sections in parallel. Saved output: `check_output.txt`. A separate exploratory test that shares no code with the checker is `src/end_to_end.py`, with output in `runs/end_to_end.log`. In it the largest value of $`d\,L/\log L`$ seen was below $`0.87`$. This is a test on random pairs, not a bound.

## The open statement this answers

The proposal (issue 11110) asks "is $`\Omega(\epsilon)=O((\log L)/L)`$ as $`\epsilon\downarrow0`$?" Section 23 of the proposers' analysis names the missing step: "One sufficient improvement in §§11–12 would be a way to recover low moments through order $`N`$ up to a common reflection from accuracy $`e^{-C N\log N}`$, to within tolerance $`e^{-cN}`$ with $`c`$ large enough for §8." Theorem 3 is this statement, with $`C=2\cdot10^9`$ and $`c=2`$.

## Closest earlier result and what is new

The closest earlier result is the proposers' own analysis (proposal issue 11110, repository `DelicateNorman/nuclear-forward-resolution`, commit b73ce634, not refereed). It proves uniqueness up to reflection, $`c\log L/L\le\Omega\le C/\sqrt L`$, and the order $`\log L/L`$ when the phase is measured. It leaves the upper bound $`O(\log L/L)`$ for intensity alone as the question. The reduction to the bilinear form and the lower-bound pairs are theirs. New here are the pointwise form of the reduction, the slow-growth scale with a common record point, and the resulting upper bound. The closest method in the literature is Appendix B of Gassiat, Le Corff and Lehericy (arXiv 2006.14226), a truncation argument for a quadratic identity in characteristic functions. It has no product of two unknown small factors and no reflection.

## What stays open

The sharp constant, which lies between $`2`$ and $`2\cdot10^{11}`$. The upper bound holds for all $`L\ge2`$, but it is below the trivial value $`2`$ only for $`L`$ above about $`2.86\cdot10^{12}`$. It settles the order and is not a usable bound at laboratory accuracy. Other thicknesses, other time windows and noise statistics are not treated.
