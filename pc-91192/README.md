# The tail coefficient of a Hertz pulse always depends on the lattice phase

**Result.** Let $`p=3/2`$. For every even continuous $`u\gt 0`$ with $`\log u`$ concave, $`u\to0`$ at both infinities and $`u(x)=\int_{-1}^{1}(1-|s|)u(x-s)^p\,ds`$, the limit of $`p^{-x}\log(1/u(x))`$ as $`x\to+\infty`$ does not exist. This answers the question on the side of universal nonconvergence. No uniqueness of pulses is used and no pulse profile is computed. The same holds for every rational $`p\ge5/2`$, integers included.

**How it works.** Suppose the limit $`c`$ exists. Then $`u`$ equals a universal analytic function of $`w=c\,p^x`$ in the tail. Read as a backward shift, the wave equation continues $`u`$ and $`F=u^p`$ analytically to the strip $`|\mathrm{Im}\,z|\lt \pi/(2\log p)`$, because a branch point could never disappear before the left tail, which is analytic by evenness. At large height $`F`$ approaches an explicit limit function $`G`$. For $`p=3/2`$ this $`G`$ has a simple zero near $`w_0=4.07958+3.82242i`$. But $`F^2=u^3`$ allows only zeros of order divisible by three. This is a contradiction.

## Claims

1. **Main theorem, $`p=3/2`$.** The limit fails to exist for every pulse of the class. Written proof in `proof.md`, with claim 4 as its only computed ingredient. The program does not verify the theorem itself. Its line for claim 1 only says that the computer part is complete.
2. **Rigidity, every $`p\gt 1`$.** If the limit exists, it is a number $`c\in(0,\infty)`$ and $`u(x)=C_pw^\alpha e^{-w}h(w)`$ for large $`x`$, with $`w=c\,p^x`$, $`\alpha=2/(p-1)`$ and an analytic $`h`$ that depends on $`p`$ only. Written proof (Sections 2 to 6). The program checks the algebra of the tail equation (7) and the phases.
3. **No singularity can end.** Under the same assumption and for rational $`p`$, $`u`$ and $`F`$ are analytic in the whole strip. Written proof (Lemma 7). The program checks the exponent rule on exact examples.
4. **Certified zero.** The limit function $`G`$ for $`p=3/2`$ has exactly one zero in $`|w-w_0|\lt 0.05`$, $`w_0=4.0795753826+3.8224233671i`$, and it is simple. Computed bounds: $`|G(w_0)|\le0.00063`$, $`|G'(w_0)|\ge0.6095`$, $`|G''|\le3.993`$ on the disc. The first bound is mostly the bound for omitted terms. The floating point value of $`|G(w_0)|`$ is about $`4\cdot10^{-12}`$. Exact rational coefficients and ball arithmetic.
5. **Other exponents.** The limit also fails to exist for every pulse if $`p\ge5/2`$ is rational. Written proof (Section 10). The program checks its constants exactly.

A line `CLAIM n: PASS` covers only what the program tests. What rests on the written proof is named in the line.

## Reproduce

`python3 -I verify.py` from this folder (standard library, about 3 seconds, mpmath is used only for an extra self-test if present). The output is in `check_output.txt`. The program contains negative controls: a shifted centre, a majorant point that is too small, a harmless zero of order three, and a height that is too small for the phases.

Not part of the proof, floating point only:
- `src/tail_test.py` solves the pulse equation numerically and compares it with the universal tail. They agree to about 2e-9 in $`\log u`$ for $`4\le x\le7.2`$, with $`c\approx6.69627`$. The rest, divided by $`p^x`$, has a peak-to-trough size of 1.382e-10, 1.385e-10 and 1.388e-10 at three resolutions (24, 18 and 30 nodes per unit), so about 1.4e-10. This is exploratory only. It agrees with the size 1.4e-10 reported by the proposers.
- `src/lemma_test.py` tests inequality (ii) of Lemma 3 and inequality (9) of Lemma 6 on random oscillating tails for $`6\le x\le20`$. The constants needed stay bounded, and a wrong recursion factor makes the needed constant grow.
- `src/finite_T.py` finds zeros of $`F`$ at finite height. They approach $`w_0`$ like $`1/T`$.
- `src/audit.py` recomputes the constants with mpmath at 50 digits. `src/explore_zero.py` looks for zeros at other exponents.

## Closest earlier result and what is new

The closest earlier result is the proposers' note (https://github.com/DelicateNorman/hertz-tail-phase, commit f6008b3). It proves for all $`p\gt 1`$ that $`p^{-x}\log(1/u(x))=L(x)+O((1+x)p^{-x})`$ with a positive periodic $`L`$, and that $`L`$ is not constant for real $`p\ge48`$. At $`p=3/2`$ it has uncertified numerics only. New here: nonconstancy at $`p=3/2`$ and at all rational $`p\ge5/2`$, the rigidity theorem, and the argument with branch points and the zero of $`G`$. The general strategy (a constant coefficient forces an analytic continuation, which leads to a contradiction) is known for iterated polynomials, see Derfel, Grabner and Vogl, arXiv:0704.3952, Theorem 2.4. The equation here is an advance-delay equation with a non-integer power and is not covered by that theorem.

The full text of English and Pego (2005) on double-exponential decay could not be opened, only its abstract. The proof does not use it.

## Where it belongs

The question is the pending proposal issue #10723 of Physics Commons, which has no problem number yet.

## What stays open

Nothing for the question as stated, given the written proof. Sections 3 to 6 of it are a long hand argument that is not machine checked, so a careful human reading of Lemma 3 (ii) and Lemma 6 is welcome. Not treated: irrational $`p`$ and rational $`p\lt 5/2`$ other than $`3/2`$. No lower bound for the size of the modulation is proved.
