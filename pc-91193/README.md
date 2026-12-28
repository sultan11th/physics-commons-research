# The limit exists for every tau > 0, with an explicit function D(tau)

**Question.** An axisymmetric potential field with spin axis at inclination $`\pi/3`$ gives the longitudinal profile $`g_a`$. The weakest smoothed signal is $`s_L(\sigma)=\min_a\|G_\sigma*g_a\|_2`$ under $`\sum(\ell+1)a_\ell^2=1`$. Does $`\lim_{L\to\infty}-L^{-1}\log s_L(\tau/\sqrt L)`$ exist for each fixed $`\tau\gt 0`$, and what is it?

**Answer.** It exists for every $`\tau\gt 0`$. There is no exceptional $`\tau`$. The value is the same for every fixed inclination strictly between 0 and $`\pi/2`$. For $`B\gt 2`$ let $`A\gt B`$ be the only real root of

```math
B(B^2+6)A^3+(-3B^4-2B^3+14B^2-32B+32)A^2+(6B^4-30B^3-80B^2+80B-96)A-6B^4+16B^3-16B^2-224B=0.
```

Then, with $`B`$ fixed by $`T(B)=\tau^2`$,

```math
T(B)=\frac{\sqrt{B^2-4}(B-2)(3B^2-4)[-(B^2+B+4)A^2+(3B^3+4B^2-8B+16)A-3B(B^2-4B-16)]}{64\sqrt{A^2-4}\,[A^2B^2-A^2B-A^2-AB^2+6AB-4A-B^2-4B+16]},
```

```math
D(\tau)=\operatorname{arcosh}\frac A2-\frac{B(B-4)A^2-4(B^2-6B+4)A+8(B^2-2B+6)}{B(3B^2-4)\sqrt{A^2-4}}.
```

$`T`$ is a strictly increasing bijection from $`(2,\infty)`$ onto $`(0,\infty)`$, so $`D`$ is defined for every $`\tau\gt 0`$.

| tau | D(tau) lies in |
|---|---|
| 1/2 | [2.835828818008, 2.835828818009] |
| 1 | [3.828443764346, 3.828443764347] |
| 2 | [5.105373831240, 5.105373831241] |

As $`\tau\to0`$, $`D-\log(3+\sqrt8)\sim\frac{7\sqrt2}{40}(80\sqrt2)^{2/7}\tau^{4/7}`$. As $`\tau\to\infty`$, $`D=2\log\tau+\log108-1+\frac4{27}\tau^{-2}+O(\tau^{-4})`$.

## Claims

The limit theorem itself is proved in `proof.md`. The program checks the exact algebra that the proof uses, and tests the theorem against finite minima.

1. The explicit rational curve $`x(q)`$ has a unique real branch, triple contact at the limb, and a factorised reciprocal difference $`x(1/q)-x(q)`$. Exact check, all parameters $`B\gt 2`$.
2. The imaginary part of $`x`$ has a fixed strict sign on each of three circles, for all $`B\gt 2`$. Exact check. Together with 1 this gives the certificate of Theorem 4.2 (written proof), and so the limit (Theorem 3.4 and Proposition 1.5, written proof).
3. The closed forms of $`T`$ and $`D`$ follow from the curve, and $`T`$ is positive and strictly monotone. Exact check.
4. The laws at $`\tau\to0`$ and $`\tau\to\infty`$. Exact series check.
5. The three enclosures in the table. Interval arithmetic.
6. Finite minima agree with the theorem. This is a numerical test only. At $`\tau=1/2,1,2`$ the scalar rates for degrees 10 to 40, extrapolated in $`1/n`$, agree with $`D`$ within $`10^{-11}`$. The variational formula (6.1), evaluated by quadrature along the curve without the closed form, agrees with $`D`$ within $`10^{-10}`$, and the boundary density has mass 1 to the same accuracy. The physical minimum at $`L=32`$ lies in the interval published with the question.

**What a machine has checked and what not.** The program certifies the algebra and the numbers (claims 1 to 5). The analysis (Sections 1 to 3 and 5 of `proof.md`: reduction, upper and lower bounds, construction of the certificate) rests on the written proof alone. A reader who wants to referee the theorem should read those sections, first of all Proposition 3.3 and Lemma 5.4.

## Slow convergence of the physical minimum

The physical rates $`-L^{-1}\log s_L`$ lie well below the limit at moderate $`L`$. At $`\tau=1`$ and inclination $`\pi/3`$ the rate is 3.5200 at $`L=32`$ and 3.6701 at $`L=72`$, and the limit is 3.8284. This is not a contradiction. Proposition 1.5 compares the physical and the scalar minimum only up to powers of $`L`$, and a power of $`L`$ changes the rate by a multiple of $`\log(L)/L`$. The gap times $`L`$ is 8.24, 9.23, 10.27 and 11.40 at $`L=12,22,40,72`$, which is the slow growth expected from $`\log L`$. The scalar rates have no visible logarithm and converge like $`1/n`$.

## Reproduce

`python3 -I verify.py` from this folder (Python 3 with sympy, mpmath, numpy). It takes about one minute, prints one line per claim, contains negative controls, and exits 0 only if all claims pass. The saved output is `check_output.txt`.

* `curve.json`: the coefficients of the curve and of the primitive in Section 6. `src/make_curve.py` made it. The checker does not rerun that program.
* `src/attack.py`, `runs/attack.txt`: independent numerical tests of the lemmas.
* `src/lower_bound_test.py`, `src/log_z.py`, `src/fit_leading.py`, `runs/lower_bound_test.txt`: numerical test of the lower bound. Inequality (3.6) holds in 12 cases with $`N\le3`$, and the leading constant of Proposition 3.3 agrees with determinants up to $`n=40`$ within $`5\cdot10^{-3}`$.
* `src/physical_inclinations.py`, `runs/physical_inclinations.txt`: the physical minimum up to $`L=72`$ at $`\tau=1`$ for inclinations 0.4, $`\pi/3`$ and 1.3. All are consistent with the same limit.

## How the proof works

The physical minimum equals a scalar polynomial minimum up to powers of $`L`$. The scalar minimum is a ratio of determinants, and these are integrals of positive functions. A solution of a free boundary problem for the complex Burgers equation bounds these integrals from both sides at order $`n^2`$. The upper bound uses a trace estimate with coherent states and the lower bound uses an entropy inequality. The solution is given explicitly by a rational curve with $`\hat x(q)=x(1/q)`$.

## Closest earlier results

* The proposal of this question (issue #10728) proves $`\log(3+\sqrt8)\lt \liminf\le\limsup\lt \infty`$, the common limit $`\log(3+\sqrt8)`$ of both as $`\tau\to0`$, and $`2\log\tau+O(1)`$ for both as $`\tau\to\infty`$. It leaves the existence of the limit open. Its reduction to a scalar problem is used here and proved again.
* A. Guionnet, arXiv:math/0211131, Theorems 3.1 and 3.3, gives existence and a variational description of the free energy of coupled matrix models. A. Guionnet and J. Huang, arXiv:2106.07146, treat rectangular spherical integrals. These general theorems are not used in the proof. They do not state the present problem, and they give no explicit solution of it.
* Explicit solutions of such variational problems are known in few cases, for example for two Wigner semicircles (Bun, Bouchaud, Majumdar, Potters, arXiv:1403.7763).

New here: existence of the limit for every $`\tau\gt 0`$, its closed form, and both end laws with constants.

## What stays open

Nothing in the stated question. The speed of convergence is not proved. A $`\tau`$ that depends on $`L`$ is not treated.
