# An Einstein phonon always gives diminishing relative gains in T_c

**Result.** Let $`h(x)`$ be the largest eigenvalue of the Einstein-phonon Eliashberg matrix at $`x=\Omega/(2\pi T)`$, and $`F(X)=\log h(e^X)`$. Then $`F''(X)\lt 0`$ for every real $`X`$. So $`d\log T_c/d\log\lambda`$ is strictly decreasing on the whole range $`0\lt \lambda\lt \infty`$, from $`+\infty`$ to $`1/2`$. The answer to the question is yes.

**Consequence.** For every $`0\lt s\lt 2`$ the function $`h(x)/x^s`$ has exactly one maximizer. The best single phonon line at a fixed spectral moment never switches between two frequencies.

## Claims

1. The exact split $`I+K=uu^T+R`$ and explicit bounds: second eigenvalue of $`K`$ at most 0.2324 for $`x\ge3`$. On the strip $`|\Im X|\le\pi/6`$ with $`|x|\ge177.7`$: $`\|R\|\le1.3352`$ and $`\|Ru\|^2\le0.4684`$.
2. $`F''\lt 0`$ for $`0\lt x\le1`$, by certified closed cells in $`x^2`$ (including the limit $`x=0`$).
3. $`F''\lt 0`$ for $`1\le x\le300`$, by certified closed cells in $`\log x`$.
4. $`F''\lt 0`$ for all $`x\ge300`$, by an analytic argument with explicit constants: $`hh''\le0.7247\lt 0.9366\le h'^2`$.
5. Sample locations of the unique maximizers: $`3.6\lt x_{1/2}\lt 3.7`$, $`1.2\lt x_1\lt 1.21`$, $`0.62\lt x_{3/2}\lt 0.64`$.
6. Together: $`F''\lt 0`$ on the whole line. The cells and the tail leave no gap, and four control runs behave as they must.

The full argument is in `proof.md`.

## Reproduce

`python3 -I verify.py` inside this folder. It needs numpy, takes about one minute on one core and exits 0 only if all claims pass. The cells of claims 2 and 3 are checked in integer and rational arithmetic. The constants that enter them and claim 4 (norm bounds, the second eigenvalue, box sums) are sums and products of positive floating point numbers, multiplied by the safety factor $`1+10^{-9}`$. This is far above the rounding error of these sums, and the smallest margins are 0.002 and 0.21. All printed bounds are rounded outward. The output is stored in `check_output.txt`, the list of cells in `runs/cells.txt`.

`src/independent_test.py` holds floating point tests of the theorem and of the lemmas (parts A to D). Its output is `runs/independent_test.txt`. These tests are not part of the proof.

## What was known and what is new

The question was posed by X. Zhang and Z. Cui (26 December 2026). They proved $`F''\lt 0`$ for $`x\le3`$ by cells, and for all sufficiently large $`x`$ without a starting point. The rank-one split and the cell method are theirs. New here: an explicit tail from $`x=300`$, the certified range from 3 to 300, and so the sign on the whole line. The range $`x\le3`$ is proved again with separate code.

## What stays open

Nothing in the stated question. The proof does not treat a Coulomb pseudopotential, spectra with several frequencies, or finite frequency cutoffs. A proof of the middle range without a computer is not known to us.
