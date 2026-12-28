# The universal strong-field frequency offset of the Brownian hysteresis loss peak exists

**Answer: yes.** For every sequence $`A\to\infty`$, $`\omega\gt 0`$ with $`(\log A)^2[J_*(A)-J(A,\omega)]\to0`$,

```math
2A/\omega-\log A+\tfrac12\log\log A\to c_*=\log(4\sqrt{2/\pi}\,t_*),\qquad 0.10546\lt c_*\lt 0.10559 .
```

Here $`t_*`$ is the unique global minimizer of $`V(t)`$, the stationary mean of $`\log^2R`$ for $`R_{\rm next}=|R^{-1}e_1+\sqrt{2t}Z|`$, and $`0.34818\lt t_*\lt 0.34822`$.

The proposers of the question proved that the question reduces to uniqueness of this minimizer and left uniqueness open. We prove uniqueness. We also rechecked the reduction line by line and give a complete proof of it.

## Claims

1. $`V(t)\gt 0.561`$ for $`0\lt t\le1/2000`$.
2. $`V(t)\gt 0.559`$ on $`[1/2000,1/4]`$ and on $`[9/20,2]`$, and $`V(t)\gt 0.564`$ for $`t\ge2`$.
3. $`V''\gt 0.85`$ on $`[1/4,9/20]`$.
4. $`V`$ has exactly one global minimizer $`t_*`$ on $`(0,\infty)`$, with $`0.34818\lt t_*\lt 0.34822`$, $`0.558749\lt V(t_*)\lt 0.558750`$, $`0.10546\lt \log(4\sqrt{2/\pi}\,t_*)\lt 0.10559`$ and $`2.76243\lt 2(\pi^2/12+V(t_*))\lt 2.76244`$.
5. The constant $`c_*`$ of the question exists and equals $`\log(4\sqrt{2/\pi}\,t_*)`$. Also $`(\log A)^2(1-J_*)\to2(\pi^2/12+V(t_*))`$.

Claims 1 to 4 are proved by the lemmas in `proof.md` together with the finite computation in `verify.py`. Claim 5 follows from claim 4 by the written proof of Theorem A. No program checks that proof. For claim 5 the program only makes a numerical consistency test: it solves the Smoluchowski equation at $`A=10^3`$ and $`10^4`$ and compares the second moment of $`\operatorname{artanh}u`$ at a field zero with $`V(0.35)`$. This is not a test of the value of $`c_*`$: at $`A=10^4`$ and $`t_A=0.35`$ the scaled shortfall $`2\lambda^2(1-J)`$, with $`\lambda=A/\omega`$, is about 1.529, still about 11 percent above its limit of about 1.381.

## Method in short

If $`S=1/R`$ is stationary then $`V(t)=\mathbb E[x^2-H_tf(e^x)+f(e^{-x})]`$ with $`x=\log S`$, for every bounded $`f`$, where $`H_t`$ is the planar heat flow. For $`f`$ a finite sum of Gaussians $`c_je^{-r^2/b_j}`$ this is an explicit sum of exponentials.

- Away from the minimizer we bound this function of $`x`$ from below on 30 cells in $`t`$. For $`t\le1/2000`$ we use polynomials in $`(r^2-1)/(r^2+1)`$ and exact rational arithmetic.
- Near the minimizer the function is constant in $`x`$ up to $`2.61\cdot10^{-8}(e^x+e^{-x})`$. Explicit bounds for the first two $`t`$-derivatives of the stationary law then transfer the convexity of an explicit polynomial to $`V`$.

## How to reproduce

Run `python3 -I verify.py` inside the folder that contains it. It takes under one minute on one core and needs numpy, scipy and mpmath. It exits with 0 only if all claims and all five negative controls pass. The saved output is `check_output.txt`.

- `cert/`: the certificates (`small.json`, `outer.json`, `central.json`).
- `src/gen_*.py`: the floating point programs that found them. The proof does not depend on them.
  `gen_small.py cert/small.json .57 highs-ds .0005 20`, `gen_outer.py cert/outer.json`, `gen_central.py cert/central.json .25 .45 10 .17 -26 24 6`.
- `src/audit.py`, `src/pde_test.py`: independent diagnostics with other formulas. Results are in `runs/`. The count chain values of $`V`$ in `runs/audit.log` come from a chain cut at 1500 states with only the leading tail term added. They are slightly low, by less than $`10^{-6}`$. This is a truncation error of the diagnostic and does not contradict the enclosures.

The checker works in double precision with an a priori rounding bound that is derived in Lemma 12 of `proof.md`. The final constants use interval arithmetic.

## Closest earlier result

X. Zhang and Z. Cui, proposal 11296 and its public repository (commit 2e719970): the limit theorem, the reduction to the minimizers of $`V`$, and certified values of $`V`$ at $`t=1/4,7/20,2/5,1`$. They write that "None of these inequalities alone implies a unique minimum". New here: uniqueness on all of $`(0,\infty)`$, hence the existence of $`c_*`$, and enclosures of $`t_*`$, $`V(t_*)`$ and $`c_*`$. The general technique (dual test functions, cells in a parameter, rigorous linear response) is known, see arXiv:2411.07064, arXiv:1506.08661 and arXiv:2508.03895.

## What stays open

Nothing of the stated question. Not studied: the rate of convergence at finite field (we expect it to be slow, with relative corrections of order $`1/\log^2A`$, but do not prove this), a closed form for $`t_*`$, and whether $`V`$ has other stationary points outside $`[1/4,9/20]`$. The reduction and this proof have not been refereed.
