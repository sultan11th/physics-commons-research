# The critical limit of the finite-branch beta-spectrum conversion problem

Problem PC-91150 (proposal issue 10222).

**Result.** For $`\epsilon=cN^{-9/2}`$ the limit $`\Phi(c)`$ exists for every $`c\gt 0`$ and $`\Phi(c)=\rho(c)K`$ with $`K=0.0401402544\ldots`$. Here $`\rho(c)`$ is the largest $`\rho`$ for which there are $`s\in[\sqrt2,3]`$ and $`n_1,n_2\in(0,1]`$ with

```math
\rho^{3/2}\big(n_1^{-3/2}+G(s)n_2^{-3/2}\big)\le2,\qquad 2\,(3k_0\rho)^{1/4}c^{-1/6}(3-s)\le\psi(1-n_1,1-n_2).
```

$`k_0=729K/1024`$, $`x=s^2-1`$, $`G(s)=\frac{D(x)/(1+x)^3}{D(8)/729}`$, $`D(x)=x^4(11x^3+77x^2+217x+175)/210`$. The function $`\psi(r_1,r_2)=r_{\min}[\sqrt2+\hat a(r_{\max}/r_{\min}-1)]`$ is the exact price of transport. $`\hat a`$ is the least concave majorant of an explicit recursive sequence $`a(0)=\sqrt2`$, $`a(1)=2.506433\ldots`$, $`a(2)=3.460182\ldots`$ (`proof.md`, Section 2). The problem has three free variables and does not depend on $`N`$.

| $`c`$ | $`\le c_*`$ | 0.01 | 0.1 | 1 | 10 | 100 | $`\to\infty`$ |
|---|---|---|---|---|---|---|---|
| $`\Phi(c)/K`$ | 1 | 1.0019 to 1.0022 | 1.0488 to 1.0491 | 1.1602 to 1.1605 | 1.3075 to 1.3078 | 1.4435 to 1.4438 | 1.586495 to 1.586496 |

The threshold is $`c_*=0.00573307\ldots`$. The coefficient equals $`K`$ up to $`c_*`$ and is larger beyond it.

## Claims

1. The spectral identities behind the proof hold: $`F'''=12T`$, the bin formula $`Y-\tilde Y=2[9^3J(9)-8^3J(8)]+o(L)`$ and $`d_B+Pd_A=D`$. The four-point functional has the stated constant.
2. The longest interval on which a piecewise quartic with $`f''''=48`$, $`m_1`$ downward and $`m_2`$ upward jumps of $`f''`$ stays in $`[-1,1]`$ has length exactly $`a(m_1)+a(m_2)`$. The program encloses $`a(m)`$ and checks that its increments decrease up to $`m=110`$.
3. Every configuration of the limit problem is dominated by one with two sites, one at 8 and one at $`x\le8`$. With the proof in Sections 3 to 5 this gives the formula for $`\Phi(c)`$.
4. $`\Phi(c)=K`$ exactly for $`c\le c_*`$, $`\Phi(c)\gt K`$ for $`c\gt c_*`$, $`0.00573307\lt c_*\lt 0.00573308`$, and the limit of $`\Phi/K`$ at infinity is $`(2/(1+G(\sqrt2)))^{2/3}`$.
5. The enclosures in the table.
6. An explicit pair of fits with $`N=987`$ made by the recipe of the proof is nonnegative, has yield exactly 1, electron discrepancy at most $`3.401421\cdot10^{-13}`$ and bin difference at least $`1.959380\cdot10^{-3}`$. This is an illustration and not part of the proof.

The proof itself (existence of the limit, upper bound for arbitrary pairs, matching nonnegative unit-yield sequences) is in `proof.md`. The program checks the finite inequalities that the proof uses, not the limit argument.

## Reproduce

`python3 -I verify.py` (about 35 seconds, one core, needs numpy and mpmath). `python3 -I verify.py 2 5` runs selected claims. Every claim contains a negative control. `check_output.txt` is the saved output.

- `table.json`, `pair.json`: certificates read by the program.
- `src/construct.py`, `src/gen_pair.py`, `src/gen_table.py`: how the certificates were found.
- `src/attack.py`: an independent random search with seven sites. It reproduces the two-site values and found nothing larger. Search output is in `runs/`.
- `runs/pair_N*.log`: larger pairs in 60-digit arithmetic. The ratio to $`K`$ is 0.914, 1.061, 1.156 and 1.198 for $`N=3000`$, 10000, 40000 and 160000. It is evaluated at the effective $`c`$ (between 10.3 and 10.7), because the discrepancy exceeds its target by a factor of about 1.073. The yields are 0.966 to 0.980, without a top-up to 1.

The observed convergence is slow, and no rate is proved. The limit at $`c=10`$ is about $`1.31K`$, and no finite example computed here exceeds $`1.199K`$. The finite examples illustrate the recipe. They do not confirm the limit value numerically. The lower bound rests on the written proof (`proof.md`, Section 5).

## Earlier work and what is new

The closest earlier result is the proposers' note (github.com/DelicateNorman/beta-bin-resolution, commit a161477). It has the identities, the plateau estimate, the value $`K`$ when $`N^{9/2}\epsilon\to0`$, a lower limit of at least $`K`$ for each fixed $`c`$ and at least $`1.3K`$ for large $`c`$. It says "The critical function is unknown to us." New here are the exact transport cost, the matching upper bound at fixed $`c`$, existence and value of $`\Phi(c)`$, the threshold $`c_*`$ and the limit at infinity.

Least-deviation problems for monosplines are classical (Johnson 1960, Barrar and Loeb 1978 and 1980, Zhensykbaev 1981 to 1988). Those papers were not opened and are known to us only from titles, bibliographic records and search summaries. `sources.md` lists them. Lemma 4 is proved from scratch, and no novelty is claimed for the general idea of equioscillation.

## What stays open

Nothing in the question as stated. The result is for the model of the problem: the two given shapes, the surrogate weight, the bin $`[8,9]`$ and endpoints in $`[1,12]`$. The rate of convergence in $`N`$ is not determined.
