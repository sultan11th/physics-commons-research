# Two shared loss channels: the limit of c_n is b_2 = -0.0583328...

Problem PC-91047 of Physics Commons (proposal issue 9131).

**Result (full solution).** Let $`c_n=\pi/\alpha_{n,2}-\log n`$ for $`n`$ equally spaced levels and two loss channels with arbitrary real couplings. Then $`c_n`$ converges. The limit is the unique real root $`b_2`$ of
$`\int_0^\infty e^{-bu}\frac{u-2}{\Gamma(u)}du=0`$, which is $`b_2=-0.0583328181207064623453\ldots`$

The answer to the "in particular" question is no. The alternating split has the constant $`b_*-\log2=0.72635\ldots`$, which is too large by $`0.784683083\ldots`$. The limit is reached by two separate one-channel blocks of unequal density near the ends of the spectrum. No level has to couple to both channels.

## Claims

1. $`b_2=-0.0583328181207064623453\pm10^{-21}`$, $`b_*=1.4194974462722288437153\pm10^{-21}`$, and $`(b_*-\log2)-b_2`$ lies in $`(0.78468308383298, 0.784683083833)`$. (Interval arithmetic.)
2. Kernel lemma. For $`c\lt b_2`$ the integrals $`\int_{-t}^\infty e^{-cv}\frac{dv}{\Gamma(v)(v+k)}`$ are positive for all $`0\le t\le2`$ and all $`k\ge0`$, also without the denominator. (`proof.md` Lemma 5, one number certified, grid test.)
3. Converse. $`\liminf c_n\ge b_2`$ for arbitrary real couplings, including unbounded ones and coalescing poles. (`proof.md` Part A, ingredients tested on random designs.)
4. Construction. $`\limsup c_n\le b_2`$ on growing spectra. (`proof.md` Part B, two numbers certified, lemmas tested numerically.)
5. A finite example. For $`n=2001`$ an explicit split gives $`\alpha_{n,2}\ge0.39031`$, so $`c_n\le0.44757`$. This is already below $`b_*-\log2`$. It illustrates the gain over the alternating split at a finite size, but it is no evidence for the value of the limit. (`split_certificate.json`, checked in exact rational arithmetic without a search.)

Claims 3 and 4 together are the theorem. Their proof is in `proof.md`, and it has to be read in full. The program certifies the numbers used there (marked PROOF in its output) and tests the lemmas in floating point (marked TEST). For claims 3 and 4 a PASS means that these numbers and tests are right. It does not replace the proof.

## How to reproduce

`python3 -I verify.py` inside this folder (numpy, scipy, mpmath). It takes about one minute on one core and ends with `ALL PASS`. The saved output is `check_output.txt`.

- `src/` holds the search programs that found the finite example. `runs/` holds their raw output. These designs are the best found in a search, not optimal ones.

## Closest earlier result

The proposers' note (Zhang and Cui, commit 2092b5e, Section 13) proves $`\gamma-1\le\liminf c_n\le\limsup c_n\le b_*-\log2`$ and says that the constant is open. The phase count, the crude pole count and the one-channel secant test are taken from that note. New are the limit inequality with the positive kernels, the value $`b_2`$, the matching construction and the proof of convergence.

## What stays open

The rate of convergence of $`c_n`$ to $`b_2`$, the exact optimum at finite $`n`$ (the note settles $`n=4,5`$), and more than two channels. The proof gives no explicit $`n`$ from which a given accuracy holds.

Best values found in a floating-point scan are $`0.4468`$ at $`n=2001`$ and $`0.4380`$ at $`n=6001`$. These two numbers are not certified. The only certified finite value is $`c_{2001}\le0.44757`$ from claim 5. All of them are far from the limit, so convergence appears to be slow.
