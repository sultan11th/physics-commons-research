# Opposite Ising coupling signs do not improve the leading squeezing constant at degree N^(2/3)

**Result.** For $`N=m^3`$ spins, one Ising pulse, at most $`d=m^2`$ partners per spin and arbitrary signed angles in $`(-\pi/2,\pi/2)`$,

```math
\lim_{m\to\infty}m^2S_m=C_1=\min_{u\gt 0}\frac{e^u(e^u-u+u^3/6)}u=3.8130396854\ldots
```

So the question "is $`\liminf m^2S_m=C_1`$" has the answer yes. The bound is uniform in the graph and in the angles.

## Claims
1. $`\lim m^2S_m=C_1`$ for arbitrary signs (`proof.md`, Sections 2 to 8).
2. The exact noise decomposition (1.1), (1.2) (known, rederived and checked against state vectors).
3. Lemma 4, the slice expansion (5.3) with slices of rank at most $`d`$, and the expansion (4.4) that controls repeated leaves.
4. Proposition 7: the order-three noise obeys $`6V_3\ge M^8y^6/q^3+(M^2y\rho-3e^{-1/2}\mu)_+^2/q-o(1)`$ for arbitrary signs.
5. The scalar inequality of Section 7. It turns claim 4 into the constant $`C_1`$.
6. Explicit graphs for $`m`$ a power of two reach $`C_1`$ in the limit (known construction, checked with interval arithmetic).

Claims 2, 3, 5 and 6 are checked by the program. Claims 1 and 4 are asymptotic theorems and rest on the proof in `proof.md`. For them the program checks only the finite ingredients and tests claim 4 on signed examples. That test is a consistency check and not a proof.

**Finite sizes.** $`C_1`$ is a limit and not a bound for fixed $`m`$. The explicit graph with $`\tan^2\theta=u_1/m^2`$ gives $`m^2\xi^2=3.5881\ldots`$ at $`m=8`$, which is below $`C_1`$, and $`3.8190\ldots`$ at $`m=64`$, which is above.

## Idea of the proof
Bounded $`d\,\xi^2`$ forces $`\sum_jt_{ij}p_j`$ to be nearly the same positive number for almost every row $`i`$. The order-three amplitude tensor is tested against two nearly orthogonal tensors. The first is $`p\otimes p\otimes p`$. The second is $`\sum_jp_j\,e_j\otimes\Pi_j`$, where $`\Pi_j`$ projects on the span of the rows adjacent to $`j`$, which has dimension at most $`d`$. Each test gives $`u^3/6`$ in units of $`M^2`$ when the rows are flat. Triples with a repeated leaf are negligible by a third test. Large angles cost more polarization than they can gain.

## Reproduce
`python3 -I verify.py` (Python 3 with numpy, about 10 seconds on one core). It exits with 0 only if every claim passes. The output is in `check_output.txt`. `src/v3_test.py` is an extra test on more signed families (eleven families, `python3 -I src/v3_test.py 8,12,16,20`, output in `runs/v3_test.log`).

## Closest earlier result
The note that poses the question (github.com/DelicateNorman/signed-ising-squeezing, commit 082d3e0) proves $`C_1`$ for nonnegative angles and $`C_0=3.7113917307\ldots`$ as a lower bound for arbitrary signs. New here is the lower bound $`C_1`$ for arbitrary signs. The noise decomposition, the treatment of rows by a probability law, and the graphs for the upper bound are from the note.

## What stays open
Nothing in the question as stated. Not treated: rates of convergence, exact optima at fixed $`m`$, other degrees, several pulses.
