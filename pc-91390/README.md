# The third term of the hypercube bootstrap threshold at $`r=\sqrt n`$

**Result.** Let $`n=m^2`$ and let $`p_c(m)`$ be the median density for percolation on $`Q_n`$ with activation threshold $`m`$. With $`a_m=\sqrt{m(1-m/n)\log(n^2/m)}/n`$ and $`D_m=p_c(m)-m/n+a_m`$,

```math
D_m=C\,b_m+o(b_m),\qquad b_m=\frac1{m^{3/2}\sqrt{3\log m}},\qquad C=-\Bigl(1-\tfrac12\log(2\pi)\Bigr)=-0.08106146\ldots
```

So the first nonzero term of $`D_m`$ is negative. This answers the question as stated, by matching success and failure estimates whose separation is $`o(b_m)`$.

The proof covers all thresholds $`(\log n)^{20}\le r\le(1-a)n`$ for fixed $`0\lt a\lt 1`$. This is most of the range of Question 1 of Zhu (arXiv:2610.26615), who writes "we do not even have a conjecture regarding the form of the third-order term".

## Claims

1. **Third term.** $`D_m=C\,b_m+o(b_m)`$ with the scale and constant above. Proved in `proof.md`, Theorem 1.
2. **General threshold.** Uniformly for $`(\log n)^{20}\le r\le(1-a)n`$, with $`\Lambda'=\log\frac{n(n-r)}r`$, $`p_c=\frac rn-\frac1n\sqrt{r(1-\frac rn)}\bigl(\sqrt{\Lambda'}+\frac{1-\frac12\log(2\pi)+o(1)}{\sqrt{\Lambda'}}\bigr)`$. Proved in Theorem 2.
3. **Sharp criterion.** Let $`\lambda=r-np`$, $`\sigma^2=np(1-p)`$ and $`\delta=n(1-p)P(\mathrm{Bin}(n,p)\ge r)\,\lambda/\sigma^2`$. In the critical window, $`\limsup\delta\lt 1/e`$ gives no percolation and $`\liminf\delta\gt 1/e`$ gives percolation, with high probability. Proved in Theorem 3.
4. **Finite brackets.** Rigorous enclosures of $`p_c`$ at $`m=10^{30},10^{40},10^{60},10^{100},10^{300},10^{1000}`$. They give $`D_m\lt 0`$ in each case. For $`m=10^{60}`$, $`D_m/b_m\in[-0.08046,-0.07923]`$. Propositions F1 and F2 are proved in `proof.md`, and `verify.py` checks their conditions with interval arithmetic.
5. **Majority case.** For $`r=\lceil n/2\rceil`$, $`p_c=\frac12-\frac12\sqrt{\frac{\log n}n}-\frac{2-\log(2\pi)}{4\sqrt{n\log n}}(1+o(1))`$. So there is no $`\log\log n`$ term. This contradicts Conjecture 1 of Balogh, Bollobás and Morris, and it is consistent with the range proved by Collares, Erde, Geisler and Kang. Proved in Corollary 4. For even $`n`$ the absence of the $`\log\log n`$ term already follows from Koval and Peres (see below), and the constant is new.

## Rigorous enclosures

$`\theta_c`$ is defined by $`p_c=\frac rn-\frac{\sqrt{r(1-r/n)}}n\bigl(\sqrt\Lambda+\frac{\theta_c}{\sqrt\Lambda}\bigr)`$ with $`\Lambda=\log(n^2/r)`$. For $`r=\sqrt n=m`$ it equals $`-D_m/(b_m\sqrt{1-1/m})`$. The theorem says $`\theta_c-\theta^*\to0`$ with $`\theta^*=1-\frac12\log(2\pi)+\frac12\log(1-\frac rn)`$. The ends of the intervals are rounded outward.

| $`n`$ | $`r`$ | $`\theta_c`$ lies in | $`\theta^*`$ (rounded) |
|---|---|---|---|
| $`10^{60}`$ | $`10^{30}`$ | $`[0.06669, 0.08380]`$ | $`0.08106`$ |
| $`10^{80}`$ | $`10^{40}`$ | $`[0.07191, 0.07985]`$ | $`0.08106`$ |
| $`10^{120}`$ | $`10^{60}`$ | $`[0.07923, 0.08046]`$ | $`0.08106`$ |
| $`10^{200}`$ | $`10^{100}`$ | $`[0.07971, 0.08094]`$ | $`0.08106`$ |
| $`10^{600}`$ | $`10^{300}`$ | $`[0.08020, 0.08131]`$ | $`0.08106`$ |
| $`10^{2000}`$ | $`10^{1000}`$ | $`[0.08048, 0.08152]`$ | $`0.08106`$ |
| $`5\cdot10^{60}`$ | $`10^{60}`$ | $`[-0.03461, -0.03343]`$ | $`-0.03051`$ |
| $`10^{200}`$ | $`10^{60}`$ | $`[0.07989, 0.08095]`$ | $`0.08106`$ |
| $`2\cdot10^{40}`$ | $`10^{40}`$ | $`[-0.27915, -0.27063]`$ | $`-0.26551`$ |
| $`2\cdot10^{60}`$ | $`10^{60}`$ | $`[-0.26991, -0.26880]`$ | $`-0.26551`$ |
| $`2\cdot10^{200}`$ | $`10^{200}`$ | $`[-0.26723, -0.26612]`$ | $`-0.26551`$ |

## Idea of the proof

Newly active neighbours are counted in units of $`h=\sigma^2/\lambda`$. If $`xh`$ neighbours of a typical vertex are active, the next round gives $`\delta e^xh`$. This map has a fixed point exactly when $`\delta\le1/e`$.

- Failure for $`\delta\lt 1/e`$: a set built from almost infected vertices and a few layers is closed and is not the whole cube.
- Success for $`\delta\gt 1/e`$: an outward recursion on subcubes. A pigeonhole argument over slightly shifted thresholds gives the needed second moment bound with no loss of constants.

## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy and mpmath. It uses up to 4 worker processes and takes about 45 seconds with them, or about 105 seconds on a single core. It reads `certificate.json`. The output is in `check_output.txt`.

The program fully checks the finite brackets of claim 4 (given Propositions F1 and F2), the digits of $`C`$, and the combinatorial lemmas on small cubes. **What PASS means.** For claim 4 the whole statement is checked, given Propositions F1 and F2. For claims 1, 2, 3 and 5, PASS covers only finite checks: the certificates agree with the claim at the listed sizes, and the lemmas hold on small cubes. The limits $`n\to\infty`$ in these four claims are proved in `proof.md` and are not machine checked. Each output line says so. The controls are exchanged densities, a threshold that is not lowered, and a gap that is too small. All of them must fail, and they do.

`src/bracket.py` and `src/find.py` are the search that chose the certificate parameters. `src/meanfield_check.py` is separate floating point code for the tangency point. Its four values lie inside the matching enclosures.

## Closest earlier results

- F. Zhu, arXiv:2610.26615, Theorem 1: the first two terms. New here: the third term, with sign and constant.
- V. Koval and Y. Peres, arXiv:2611.33087, Section 4: the closest method. They prove an error bound of the order of the third term for threshold $`d`$ on tori of degree $`2d`$ at densities bounded away from 0. They give no constant. New here: vanishing density, the sharp value $`1/e`$ on both sides, and the constant.
- J. Balogh, B. Bollobás and R. Morris, arXiv:math/0702373, and M. Collares, J. Erde, A. Geisler and M. Kang, arXiv:2507.06597: bounds at scale $`\log\log n/\sqrt{n\log n}`$ for $`r=n/2`$.

## What stays open

- Thresholds $`\log n\ll r\lt (\log n)^{20}`$.
- The next term and a rate for the $`o(1)`$.
- Moderate and small sizes. The certificates start at $`m=10^{30}`$, and nothing is certified below. A mean field computation (not a proof) suggests $`D_m\gt 0`$ for $`m`$ below a few million, so small simulations do not show the asymptotic sign.
