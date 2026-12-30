# Unit coupling stabilizes every synchronous critical cycle of two aging-law sliders

**Result.** The answer to the question is yes. At $`K=1`$, for every $`a\gt 0`$ and every $`M\gt 1`$, $`|\operatorname{tr}P|\lt 1+e^{-2T}`$. Both transverse multipliers lie strictly inside the unit disk. For $`a\ge2`$ there is a uniform bound:
$`|\operatorname{tr}P-2e^{-T}|\lt \frac9{10}(1-e^{-T})^2`$.

The full proof is in `proof.md`. It covers all amplitudes and all joint limits of the two parameters.

## Idea of the proof

1. The transverse system is a periodic string $`u'=\lambda q/Y`$, $`q'=-XYu`$ at $`\lambda=a+1`$, and $`\operatorname{tr}P=e^{-T}D(a+1)`$ with $`D`$ the discriminant.
2. At $`\lambda=a`$ the string has two explicit solutions, and one is the energy variation of the orbit. This gives $`D(a)=2`$ and $`D'(a)=T'(E)(\int 1/Y-T)`$.
3. The period increases with the energy $`E`$, with an explicit upper bound for $`T'/T`$. So $`a`$ is the first positive zero of $`D-2`$.
4. A convexity argument gives $`T\int 1/Y\lt 4\sinh^2(T/2)`$.
5. The product formula for $`D-2`$ then bounds $`D(a+1)-2`$ on both sides when $`a\ge2`$. For $`a\le2`$ the known energy argument is enough.

## Claims

1. Reduction to the periodic string. $`D(a)=2`$, $`D'(a)=T'(E)(\int_0^T ds/Y-T)\gt 0`$, and $`a`$ is the first positive zero of $`D-2`$. The energy identity settles $`a\le2`$ (this last part is known).
2. $`T\int_0^Tds/Y\lt 4\sinh^2(T/2)`$ on every orbit.
3. For $`F(u)=u-1-\log u`$ and $`W(h)=h\,(d\log(u_+/u_-)/dh)^2`$: $`2+h/2\le W\le2+h`$, $`W`$ increases, and $`(\sqrt W)'\lt \frac{4\sqrt2}{15}`$.
4. For $`a\ge2`$: $`(1+\frac1a)\frac{T'(E)}{T}\bigl(1-\frac{T^2}{4\sinh^2(T/2)}\bigr)\lt \frac9{10}`$.
5. For $`a\ge2`$, $`M\gt 1`$: $`|\operatorname{tr}P-2e^{-T}|\lt \frac9{10}(1-e^{-T})^2`$.
6. For $`a\gt 0`$, $`M\gt 1`$: $`|\operatorname{tr}P|\lt 1+e^{-2T}`$. This is the full question.

All six are proved in `proof.md`. The program supports them in different ways:

| Claim | Proof | What `verify.py` tests |
|---|---|---|
| 1 | Lemmas 1, 2, 3, 7, 10 | identities exactly, slope and position of the eigenvalue sampled |
| 2 | Lemma 4 | sampled only |
| 3 | Lemmas 5, 6 | algebra exactly, inequalities sampled |
| 4 | Lemmas 7, 8, 9 | final polynomial inequality exactly, period bounds sampled |
| 5 | Sections 2 to 8 | sampled only |
| 6 | Lemma 1 and claim 5 | sampled only |

So the program alone proves claims 2, 5 and 6 for no continuous range of parameters. For these `CLAIM n: PASS` means that all sampled tests and controls passed. To check the theorem, read `proof.md`.

## How to reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, about 10 seconds). The output is stored in `check_output.txt`.

What the program shows. Lines marked EXACT check algebraic steps of the proof symbolically or in fractions, including the final polynomial inequality of claim 4. Lines marked SAMPLED test the proved statements in floating point at finitely many orbits. They are not a proof for the continuum. Lines marked CONTROL feed wrong inputs that must be rejected. The direct integration uses nothing from the proof. On 250 orbits with $`a`$ from 2 to 100000, the ratio $`(\operatorname{tr}P-2e^{-T})/(1-e^{-T})^2`$ stayed between $`-0.025`$ and $`0.332`$.

## Closest earlier result

The proposal note that posed the question (https://github.com/DelicateNorman/aging-slider-resonances, version b131c5f7) proves stability at $`K=1`$ for $`a\le2`$, for fixed $`a`$ at small and at large amplitude, and for $`M=aE`$ with fixed $`E`$ as $`a`$ grows. It says: "The universal assertion at K = 1 remains open here." It also has the exact solution $`e^{-s}(a(1-Y),X-1)`$ of the equation with $`b`$ replaced by $`a`$. New here are the second solution and the slope identity, the position of $`a`$ in the spectrum, the bounds of claims 2 to 4, and the uniform statement for all $`a`$ and $`M`$. That the period increases with the energy is a known theorem (Waldvogel 1986 and Rothe 1985, as cited in arXiv 2612.11835). The two papers were not opened and nothing here depends on them. Lemma 7 proves the fact again in the explicit form that is needed.

## What stays open

Nothing of the stated question. The constant $`9/10`$ is not optimal. The uniform bound is proved only for $`a\ge2`$. Nonlinear basins, inertia, other couplings and more than two sliders are not treated.
