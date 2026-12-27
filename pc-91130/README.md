# Edge resolution bias of the narrow ring inversion: the second-order law

**Answer: yes.** With $`p=N\delta`$, $`C`$ and $`A`$ as in the problem,

```math
p[S_N(\delta)-C(\delta)]-A(\delta)\log p=B(\delta)+o(1)
```

uniformly over all even $`N`$ and all $`0\lt \delta\le1/2`$ as $`p\to\infty`$, integral $`p`$ or not, with the continuous function

```math
B(\delta)=A(\delta)(\Lambda-\log\delta)-\frac2{\pi^3}\sqrt{1-\delta}\,\log\frac{1-\delta}{\delta},\qquad B(0)=\frac{2\Lambda}{\pi^3},
```

```math
\Lambda=\log(8\pi)+\gamma_E-1+\sum_{k\ge1}\frac{\log(1+1/k)}{2k+1}=3.2792008\ldots
```

Here $`\gamma_E`$ is Euler's constant. $`B(0)=0.2115185\ldots`$ and $`B(1/2)=0.2845984\ldots`$

## Claims

1. **Main theorem.** The limit exists, it is uniform, and it is the function $`B`$ above. The error is $`O(\log^3(2p)/\sqrt p)`$. (Proof: Theorem and Corollary 1. Check: direct solves up to $`N=16384`$.)
2. **The constant.** $`\Lambda`$ is given by the convergent series above. $`B`$ is continuous at 0. Enclosures are $`0.21151851\lt B(0)\lt 0.21151853`$ and $`0.28459846\lt B(1/2)\lt 0.28459847`$. (Lemma 3.2, interval arithmetic.)
3. **Half-line solution.** The edge profile is the coefficient sequence of an explicit function $`W(z)`$. It solves the half-line equation exactly, and its expansion and ramp sums are explicit. (Lemmas 3.1 to 3.5.)
4. **Stability.** For odd $`v`$ the mass functional is at most $`C\sqrt{p\log(2p)\log(eN)/N}`$ times the $`\ell^1`$ norm of $`Hv`$. (Proposition 2.1.)
5. **Trial vector.** An explicit vector solves $`Hu=\mathbf 1`$ up to an $`\ell^1`$ error $`C\log^2(eN)/\sqrt N`$. (Proposition 5.2.)
6. **Refined remainder.** The remainder is $`\mathrm{tri}(p)/\sqrt p+O(\log^2(2p)/p+\sqrt p\log^3(eN)/N)`$, where tri is the triangle wave of period 2 with values $`-1/4`$ at $`1/2`$ and $`+1/4`$ at $`3/2`$. So the visible half-cell oscillation is real, it dies like $`1/(4\sqrt p)`$, and the rate $`p^{-1/2}`$ is sharp when $`\delta\log^3N\to0`$. (Theorem and Corollary 2.)

All claims are proved in `proof.md`. The program tests them numerically and does not replace the proof. In particular the error constants in claims 4 to 6 are not computed, so for these claims the program tests the bounds at finite sizes and `proof.md` proves them.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, one core, under one minute). Output is in `check_output.txt`. The program solves the stated linear system directly, compares a small-size version with exact rational elimination, and includes wrong inputs that must fail. `src/attack.py` checks the exact identities of single lemmas with high-precision quadrature (output in `runs/attack.log`). `src/circle_mean.py` tests the circle-mean bound (3.0) of the proof.

## Physical reading

For thin layers the discrete ring acts as if each edge were longer by about $`(\log p+\Lambda)/\pi^2`$ cells, which is $`0.101\log p+0.332`$. Adding $`(A\log p+B)/p`$ to $`C`$ corrects a coarse grid with no fitted constant.

## What stays open

- For fixed $`\delta`$ the proved error is $`O(p^{-1/2}\log^3p)`$. The numerics suggest $`\mathrm{tri}(p)/\sqrt p+O(\log^2(2p)/p)`$ there too. This is beyond the question and not proved.
- The constants in the error bounds are absolute but not computed.

## Closest earlier result

Zhang and Cui, the note attached to proposal 9978: $`|S_N-C|\le c\sqrt{\log(2p)/p}`$ for all widths, and $`p(S_N-C)=A(1/2)\log p+O(1)`$ only at $`\delta=1/2`$. They introduced the one-solve formula, the polynomial representation and the test-function bound, which are used here with proofs. New here are the existence of the limit, its uniformity, the coefficient $`A(\delta)`$ for $`\delta\lt 1/2`$ as a theorem, the function $`B`$ with its constant, and the oscillation term.
