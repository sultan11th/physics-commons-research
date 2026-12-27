# PC-91158: hard partitions lose at most a factor of order ln k per mode against PCA

**Result.** The answer to the question is Yes. For every $`k\ge2`$, every $`n\ge2k`$ and every connected graph on $`n`$ vertices with positive weights,

```math
\rho(G,k)\ \ge\ \frac{c}{\ln k},\qquad c=2^{-6000000}.
```

With the known upper bound $`R(k)\lt 13/\ln k`$ from the problem statement, $`R(k)=\Theta(1/\ln k)`$. The constant is explicit and universal. It was not optimized and is very small.

## Claims

1. **Theorem.** $`\rho(G,k)\ge2^{-6000000}/\ln k`$ for all $`k\ge2`$, $`n\ge2k`$ and all positive weights. No assumption on degrees or weight ratios.
2. **Rounding lemma.** If $`p_1,\dots,p_q\ge0`$ and $`\sum_ip_i\le1`$ pointwise, there are disjoint sets $`A_i`$ with $`\det(\langle1_{A_i},L^+1_{A_j}\rangle)/\prod|A_i|\ge\det(\langle p_i,L^+p_j\rangle)/\prod\|p_i\|_1`$. So two different families of disjoint sets merge into one partition with a loss of 2 per mode. The technique is standard in determinant maximization (arXiv:1412.0036, arXiv:2004.07886). It is adapted here to disjoint vertex sets.
3. **One scale.** With $`m=4096k\le n`$ there are $`k`$ disjoint sets on which $`L^+`$ has $`k-1`$ eigenvalues at least $`1/(62400\,\lambda_m\ln k)`$.
4. **Star maps.** At each scale $`2^{-s}\lambda_m`$ the spectral embedding is approximated by disjointly supported functions with low energy. The loss is polynomial in $`s`$ and does not depend on $`k`$ or $`n`$.
5. **One clustering for all scales.** One partition into at most $`16.4m`$ cells has total $`k`$-means cost at most $`362m`$, summed over all dyadic scales below $`\lambda_m`$.
6. **Counting and merger.** Claims 2 to 5 give claim 1 by an eigenvalue count at every scale, Cauchy-Binet and the principal minor identity.

All claims are proved in `proof.md`. Sections 3 to 5 there carry the result. They are long and new, and they are not machine-checked in a proof assistant.

## How to reproduce

`python3 -I verify.py` from inside this folder (one core, well under one minute). It needs numpy, scipy and mpmath. If a virtual environment lacks mpmath, use the system Python or any other Python that has all three. It checks every constant of the proof in interval arithmetic, checks the rounding lemma in exact rational arithmetic by full enumeration on small graphs, and runs all constructions on concrete graphs with a test of each stated inequality. The graph tests use smaller scale parameters than the proof: at most 128 vertices, $`m\le64`$ and first clustered scale $`s_0=2`$ or $`4`$, where the proof has $`m=4096k`$ and $`s_0=100`$. They test the inequalities that hold for all parameters. Each claim has a negative control. The output is in `check_output.txt`. The numerical tests support the proof. They do not replace it.

## Closest earlier results

- $`k=2`$: $`R(2)\ge1/8`$ (problem statement, from arXiv:1812.02841, Theorem 6.5).
- One eigenvalue: loss $`\ln k`$ against $`\lambda_{(1+\delta)k}`$ for buffered expansion (arXiv:2308.10160, Theorem 1.3). It does not control the product of all $`k-1`$ eigenvalues.
- For $`k\ge3`$ the problem statement knows no positive lower bound that is independent of $`n`$.

## What stays open

The best constant, the behaviour of $`R(k)\ln k`$ for large $`k`$, and the exact value of $`R(k)`$ for any fixed $`k`$.
