# Bounded detunings reach the ideal subradiant exponent

**Answer: yes.** For the quarter-wave chain of the question, with $`L=\log(1+\sqrt2)`$,

```math
\lim_{B\to\infty}E(B)=2\log(1+\sqrt2).
```

For every loss in the exponent one finite detuning spread works for all large $`N`$. The rate is
$`2L-E(B)=\exp(-(\pi^3B/2)^{1/3}+O(\log(2+B)))`$.

## Claims

1. **Design (Theorem 1, proved).** For $`n=4r\ge40`$, odd $`K\le n/20`$, $`t\in\{0,1,2,3\}`$ and $`N=n+2K-1+t`$ there are detunings with an eigenlinewidth in $`(0,518400N^5e^{-2Ln}]`$ and spread at most $`\frac2{\pi^3}T^3+2.13T^2+0.87T+9.7`$, where $`T=\log(12.2n/K)`$.
2. **Limit (Theorem 2, proved).** For $`0\lt b\le1/24`$ and $`B(b)`$ the spread bound at $`T=\log(12.2/b)`$, $`E(B(b))\ge2L(1-2b)`$. Every $`N\ge600`$ is covered. With $`E(B)\le2L`$ the limit is $`2L`$.
3. **Rate (Theorem 3, proved).** With $`\tau=(\pi^3B/2)^{1/3}`$, $`c\,e^{-\tau}/(1+\tau)\le2L-E(B)\le48.8\,L\,e^{12}e^{-\tau}`$ for all $`B\ge0`$, $`c\gt 0`$ absolute.
4. **Finite certificates (computed, rigorous).** The stored vectors give a chain of 421 sites with spread below 7.48 and an eigenlinewidth below $`2.81\cdot10^{-302}`$, and a chain of 1000 sites with spread below 7.83 and an eigenlinewidth below $`3.01\cdot10^{-717}`$.
5. **Comparison without the end correction (computed, rigorous, one size).** Let $`a`$ be the coefficient vector of the uncorrected polynomial $`S`$ of degree 800, so $`N=801`$. The detunings $`d_j=-(Ja)_j/a_j`$, which make $`a`$ an exact eigenvector of the coherent part, have spread above 22.4. The corrected design with $`N=810`$ and $`K=5`$ has spread below 14.79. This is a comparison at one size. It does not show growth with $`N`$, and it does not exclude other detunings. Two damaged designs are rejected by the checker.

## Idea

An amplitude vector whose radiation is tiny becomes an exact eigenvector of the coherent part if each detuning cancels the coherent field at its site. The detuning is then a ratio of two sums that may be huge. Two facts keep it bounded.
- If the amplitudes are palindromic and log-concave, and their polynomial is small on the radiating arc and on $`[-1,0]`$, the field at a site can be moved to the negative axis. There it is an alternating sum of monotone terms, so it is at most a constant times the local amplitude. Only the ratio of the first two amplitudes enters, as a cubed logarithm.
- Such a polynomial exists. Start from the arc polynomial $`S=F^n+(z/F)^n`$. Integrate $`z^{K-1}S`$ from $`-1`$. This opens a gap of $`K`$ coefficients at both ends and keeps the polynomial small on the arc. Then divide by $`(1-z/\rho)(1-\rho z)`$ at a zero $`\rho`$. The first amplitudes become (almost) geometric with ratio $`1/\rho`$, where $`\rho\gt K/(12n)`$. A discrete maximum principle proves log-concavity.

The cost is only the $`2K`$ extra sites. This gives the loss $`4LK/N`$ in the exponent.

## Sizes computed (not used in the proof, `runs/sizes.log`)

| N | K/n | spread | certified rate / 2L |
|---|---|---|---|
| 421 | 0.0275 | 7.48 | 0.9356 |
| 1000 | 0.0309 | 7.83 | 0.9359 |
| 2101 | 0.0255 | 8.52 | 0.9483 |
| 2522 | 0.0254 | 8.68 | 0.9490 |
| 2049 | 0.0125 | 12.06 | 0.9724 |
| 2461 | 0.0129 | 11.97 | 0.9721 |

Spreads are rounded up and rates down. The two rows with N=421 and N=1000 are certified by `verify.py`, the other four are high precision numbers.

## Reproduce

`python3 -I verify.py` inside this folder (Python 3 and mpmath, about 10 seconds). It prints one line per claim and exits 0 only if all pass. Claims 4 and 5 are checked with exact integers and intervals. For claims 1 to 3 the program checks the constants and tests the lemmas. The statements for all $`N`$ rest on `proof.md`.
`src/independent.py SEED` tests random chains from the physical matrix with separate code (12 of 12 agree, `runs/independent.log`). `src/design.py r K t` builds one design, and `src/make_certs.py PATH` writes the stored vectors.

## Closest earlier result

The note attached to the question (X. Zhang and Z. Cui, Sections 11, 16 and 18) has $`L-\log\sqrt2\le\lim E(B)\le2L`$, the strict inequality $`E(B)\lt 2L`$ with a deficit of order $`e^{-\tau}/(1+\tau)`$, and the law $`(2/\pi^3)(\log N)^3`$ for loss-free designs. It leaves the limit open. The tuning idea is in arXiv 2006.15623, and the exponent of least radiation follows from arXiv 2502.01554, Corollary 10.4. New here: the polynomial, the bounded-detuning proposition, the value of the limit, and the matching upper bound for the deficit.

## What stays open

The factor $`1+\tau`$ between the two sides of claim 3. The constants are not optimized. The spreads must be tuned with exponential precision, as the question allows, and robustness against errors is not treated.
