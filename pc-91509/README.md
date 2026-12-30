# One velocity resolution constant for the annual and daily scan

**Answer: yes.** There is one number $`L`$ with $`0\lt L\lt \infty`$ such that $`B\,\Omega(\epsilon,B)\to L`$ along every joint limit $`\epsilon\to0`$, $`B\to\infty`$. No relation between $`\epsilon`$ and $`B`$ is needed. Moreover $`L=\lim_{m\to\infty}mA_m`$, where $`A_m`$ is the exact hierarchy of the question. The value of $`L`$ is not determined.

**What the result depends on.** The full proof is in `proof.md`. It is a written proof and has not been formally verified. Its one deep external input is Hörmander's $`L^2`$ theorem for the $`\bar\partial`$ equation. The proposers' note is unrefereed. Its two theorems (two-sided bounds in the joint limit, and the limit at fixed $`B`$) are not used as inputs. Finiteness and positivity of $`L`$ and the equality $`L=\lim mA_m`$ are proved in `proof.md`, with several methods taken from that note and credited there. Only the additional explicit bound $`L\le\sqrt2\pi R`$ rests on the note, and it is not part of the claim.

## Claims

1. **Main theorem.** $`B\,\Omega(\epsilon,B)`$ converges to one finite positive constant along every joint limit, and the constant is $`\lim mA_m`$. (Proved in `proof.md`, Sections 1 to 9. A program cannot check it.)
2. **Algebra.** The test space of order $`m`$ equals $`\{u_0(t)+zu_1(t):\Box^mu_0=0,\ \Box^{m-1}u_1=0\}`$. Multiplication by a coordinate, a derivative and the Euler field each raise the order by at most one. Radial smoothing does not raise it. (Lemma 1.)
3. **Exact moves.** Near the plane $`z=0`$ there are explicit maps of the ball into a smaller ball that keep the order exactly. They are Lorentz maps with a dilation in the variables $`t=(2v_1,2v_2,|v|^2-4)`$. (Section 4, formulas (4.1) and (4.2).)
4. **From bounded degree to all degrees.** A measure that nearly annihilates the polynomials of order $`n`$ up to degree $`\Lambda n`$ becomes, after smoothing at scale $`1/n`$ and an exponentially small change, an exact annihilator in all degrees. (Lemmas 7 and 8, Proposition 9.)
5. **Transfer.** A frequency that is present in the localized limit at one place is available there at every larger order, with exponentially small error. (Proposition 10.)
6. **Noise and exact pairs.** Data error $`\epsilon^B`$ forces near annihilation of order $`(1-\gamma)B`$ with an error smaller than every $`e^{-cB}`$. Conversely the rebuilt pairs of order $`m`$ have data at most $`(C\epsilon)^m`$ with $`C`$ independent of $`m`$ and $`\epsilon`$. Exact pairs of order $`m`$ with $`W_2\ge c/m`$ exist for every $`m`$. (Lemmas 2, 13 and 14.)

## Reproduce

`python3 -I verify.py` (about 15 seconds on several cores, about one minute on one core, needs numpy, scipy and mpmath). The output is in `check_output.txt`.

What the program tests: claims 2 and 3 and the finite identities behind claim 6 in exact arithmetic on finitely many cases. The other tests are numerical and are not part of the proof:

- Claim 4: the kernel bounds, and one test of the approximation lemma on the real cone in three dimensions. A function of degree 49 in the kernel of the squared wave operator is fitted by such functions of degree at most 12. The error on 180 sample points is about 4e-5 after smoothing and about 0.08 without smoothing. The smoothing kernel in this test has no band-limited factor. The $`\bar\partial`$ step itself is not tested.
- Claim 5: the transfer kernel on the real cone in three dimensions for an explicit base measure of order $`n=8,12,16`$ and powers $`k=2,4,8`$, sampled at 40 points per case, and a one-dimensional model at $`n=40`$. The kernel decays in each case. The proposition needs the base transform to be large on the whole frequency ball. The checker has a control where this fails ($`n=16`$ with a larger ball), and there the kernel grows, as the size of the transform at the edge predicts. The decay rates 0.095, 0.075, 0.054 fall with $`n`$. The proposition allows this, since its rate depends on the base order. The localization at scale $`1/m`$ is not tested.
- Claim 6: the gradient ratio in Lemma 14 for $`m=1,2,4,8`$.

The line for claim 1 only says that these finite checks passed. A limit theorem cannot be confirmed by a finite computation, so claim 1 rests on the written proof. No numerical value of $`mA_m`$ was computed. `src/transfer1d.py` is the stand-alone version of the one-dimensional model.

## Closest earlier results and what is new

- Zhang and Cui, the note that poses the question. It proves the two-sided bounds and $`\Omega\to A_m`$ at fixed nonintegral $`B`$. It states "We do not know whether a different sequence of pairs, or the same pairs measured in a different joint regime, changes the leading constant." This is what is settled here. The statement that the question is open is the proposers' own. The searches made for this work found no independent paper that poses it, and no answer.
- Zhang and Cui, the note on ballistic velocity distributions. It proves a limit of the same kind on a torus by copying a pair under $`x\mapsto kx`$, with localization and transfer to noisy data. That is the closest method. Here the constraints are divisibility by powers of a quadratic form on a cone and there is no covering map. Copying is replaced by convolution powers and an approximation lemma for iterated wave operators.
- Ganzburg (arXiv:2002.10512, arXiv:1902.10215) has general limit theorems for sharp constants in approximation. The parts read do not treat these constraints or $`W_2`$.
- Issue 14650 (PC-91429) treats the same scan and joint regime for an extremal norm of polynomials, not for $`W_2`$.

## What stays open

The value of $`L`$, a rate of convergence, and explicit constants. The question calls the value optional.
