# The limit of C_n exists and equals 1.192910782747...

Problem PC-91417. Put $`a=\operatorname{arcosh}2`$, $`L=\pi/3`$, let $`M(r)`$ be the minimum over probability measures on $`[-r,r]`$ of the largest modulus of the transform on $`[L,2L]`$, and $`C(r)=\cosh(ar)M(r)`$. The question asks for the limit of $`C_n=C(n-1/2)`$, or a proof that it does not exist.

**Answer.** The limit exists, and

```math
\lim C_n=\exp\Big(\frac2\pi\int_0^\infty\frac{K(\eta)}{\cosh 2\eta}d\eta\Big)\in(1.19291078274722350512582,\ 1.19291078274722350512583),
```

where $`K(\eta)=0`$ if $`\sqrt3\sinh\eta\le1`$, and otherwise $`K(\eta)=\operatorname{artanh}(\frac{\sqrt3}2\tanh\sigma)`$ with $`\cosh\sigma=\sqrt3\sinh\eta`$.

**More generally**, for all real $`r\to\infty`$, $`C(r)-\exp\varphi(\pi\{r\}/2)\to0`$, where $`\{r\}`$ is the fractional part and $`\varphi(\theta)=\frac1\pi\int_{\mathbb R}\frac{\sin2\theta}{\cosh2\eta+\cos2\theta}K(|\eta|)d\eta`$. The function $`\varphi`$ is concave, positive inside $`(0,\pi/2)`$ and zero at both ends. So $`C(r)`$ has no limit over all real $`r`$, but it has one along every sequence with a fixed fractional part.

## Claims

1. The value. $`e^{\varphi(\pi/4)}`$ lies in the interval above, $`e^{\varphi(\pi/8)}`$ in $`(1.11296712147655, 1.11296712147656)`$ and $`e^{\varphi(3\pi/8)}`$ in $`(1.16705044949488, 1.16705044949489)`$. Checked by interval arithmetic.
2. Lower bound. $`\liminf(C(r)-e^{\varphi(\pi\{r\}/2)})\ge0`$. Proved in `proof.md`, sections 2 to 4. The program tests its inequalities at random points, and the signs and structure of the two exact identities on one explicit measure. This is a floating point test with tolerance $`2\cdot10^{-3}`$, not a precision check.
3. Upper bound. $`\limsup(C(r)-e^{\varphi(\pi\{r\}/2)})\le0`$. Proved in `proof.md`, sections 5 and 6. The program tests Lemma 8 in floating point and some coefficient signs exactly.
4. One explicit family of screens gives $`\limsup C_n\le1.21`$. Its hypotheses (exact positivity of 16 functions, sup bound on the band) are checked rigorously, and Lemma 9 of `proof.md` covers all sufficiently large radii. The threshold is not explicit. It lies above $`N=3000`$ for this family (radius $`N+4.5`$). At $`N=12,60,250,1000,3000`$ some weights are negative, so those members are not measures. A high precision computation finds only positive weights at $`N=10000,20000,30000`$ (`runs/big_n.txt`). One member of a smaller family, with 501 exactly positive weights, is a genuine measure and gives $`C(62.5)\le1.2456`$.
5. Two-sided certificates enclose $`C(r)`$ in intervals of width $`10^{-8}`$ for ten radii, $`r=3.5, 6.5, 9.5, 10.5, 13.5, 15.5, 6.25, 10.25, 6.75, 10.75`$. For example $`C(15.5)\in[1.20263469,1.20263470]`$. They are consistent with the limits for $`\rho=1/2,1/4,3/4`$, but they are not part of the proof of convergence.

## Reproduce

`python3 -I verify.py` inside this folder (Python 3, numpy, mpmath). It takes about 10 seconds and exits with 0 if all claims pass. The output is in `check_output.txt`.

## Idea of the proof

Multiply the normalised transform by $`e^{-r\chi}`$, where $`\operatorname{Re}\chi`$ is the Green function of the cut strip. Positivity of the measure gives $`|F(\pi+iv)|\le F(iv)`$. Every zero of the transform in the strip carries a charge and a cost. The total charge is $`r`$ modulo 1, and the cost of charge $`E`$ is at least $`\varphi(\pi\{E\}/2)`$. Concavity makes one single zero the cheapest choice. For the upper bound the extremal function is approximated on a compact Riemann surface (Bishop-Mergelyan and Runge theorems) such that all weights of the resulting discrete screens are positive.

## Closest earlier results

- Zhang and Cui, faraday-screen-bound (the note that poses the question). It proves $`M(n)=1/\cosh(an)`$, $`C_n\gt 1`$ and $`\limsup C_n\le e^{(2L-a)/2}\lt 1.476`$, and certifies $`C_n`$ at sixteen indices. It states that its estimates do not determine the limiting prefactor. New here: convergence, the value, and all fractional parts. Our certificate at $`r=9.5`$ proves $`C(9.5)\in[1.20872992,1.20872993]`$, which contains its value $`1.208729927870391`$ for $`n=10`$. The uncertified high precision value behind our certificate (`runs/pol_9.5.json`) agrees with all its printed digits.
- J. J. Fuchs and B. Fuchs, PIER B 25 (2010). It treats the equivalent antenna array problem and leaves these lengths to numerical linear programming.
- Szegő-Widom asymptotics (arXiv:2008.09669, arXiv:1607.07305, review arXiv:2112.06450). It covers polynomials of integer degree without positivity. The method of a multivalued limit function comes from there.

## What stays open

The rate of convergence is not proved. The certified values suggest $`C_n-\lim C_n\approx0.151/r_n`$. No simpler closed form of the integral is claimed. The proof is written for the band $`[\pi/3,2\pi/3]`$ only.
