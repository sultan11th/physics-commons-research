# Scintillation-minimizing pupils have a bounded number of wide unused annuli

**Answer to the question: no.** The number $`N(L)`$ of maximal gaps of width at least $`1/2`$ in the radial support of the minimizer satisfies $`\sup_{L\gt 0}N(L)\lt \infty`$. The proof is in `proof.md`.

More is true. For every fixed width $`\omega\gt 0`$ there are constants $`R_0,D_0`$ such that, for every $`L`$, every radial interval of length $`\omega`$ inside $`[R_0,L-D_0]`$ carries mass. So wide gaps can only sit within a bounded distance of the center or of the rim.

## Claims

1. **Theorem A and corollary.** Every interval of length $`\omega`$ in $`[R_0,L-D_0]`$ meets the support, and $`N(L)\le 2R_0+2D_0+3`$ for all $`L`$ (with $`\omega=1/2`$).
2. **Theorem B.** In the bulk the mass of the minimizer in every annulus of fixed width is asymptotic to that of the smooth profile $`c_0L^{-1/6}(L^2-r^2)^{1/6}`$, uniformly in $`L`$.
3. **Proposition 9 (new estimate).** With $`u=1+(L^2-|x|^2)/L`$ and $`\eta`$ the difference between the normalized minimizer and the profile, the energy of $`\eta`$ with weight $`u^{9/10}`$ is $`O(L)`$.
4. **Lemma 12.** The waves with wave numbers $`\sqrt{n\pi}`$ have size at most $`C(1+d)^{1/20}`$ at distance $`d`$ from the rim for $`r\ge L/4`$, and at most $`C(r^{-1/2}L^{1/6}+L^{1/20})`$ for $`1\le r\le3L/4`$, with a constant $`C`$ depending on $`n`$ but not on $`L`$. The density grows like $`d^{1/6}`$.
5. **Lemma 8.** The double commutator with a slowly varying weight has the stated leading term, with a third order error.
6. **Lemma 4.** The profile solves the optimality equation up to an error $`C(1+d)^{-3}`$.

All six are proved in `proof.md`. The program does not prove them. It checks exact algebra used in the proof (claims 1 and 5) and tests the estimates numerically (claims 2 to 6). Each output line says which.

**What the numbers do not show.** The numerical tests do not confirm the theorem. The bound compares $`d^{1/20}`$ with $`d^{1/6}`$, which separate only at pupil sizes far beyond reach. On the grids the count of gaps of width at least $`1/2`$ still grows up to $`L=160`$ (6, 9, 14, 19, 21 at $`L=20,40,80,120,160`$). The mass of width 2 annuli in the middle half of the radius is still between 0.49 and 1.54 times the profile mass for $`20\le L\le187.7`$. So the checker must not be read as support for boundedness. The result rests on the written proof alone.

The thresholds of claims 2 to 4 were set after a first run at $`L\le160`$. They were then kept fixed and tested at six further values of $`L`$, and all six passed. The output marks them as held out.

## Idea

The energy does not see waves with wave numbers $`\sqrt{n\pi}`$, so energy bounds alone allow gaps. We test the optimality condition with the difference $`\eta`$ times the concave weight $`u^{9/10}`$, after removing low frequencies with a positive band-limited average. Concavity gives the double commutator the good sign. This bounds the waves by $`d^{1/20}`$, which is too small to cancel the density $`d^{1/6}`$ in a gap.

## Reproduce

`python3 -I verify.py` runs in about 25 seconds on one core (numpy, scipy, sympy) and exits with code 0. The output is in `check_output.txt`. `src/` and `runs/` hold additional grid experiments up to $`L=320`$ and a direct test of inequality (6.3) on random weights. They load `verify.py` as a module and are not part of the proof.

## Closest earlier result

The proposal analysis (issue 11024, Zhang and Cui) proves that each gap has bounded width, that $`N(15/2)\ge2`$, the weak limit profile, and rim estimates. It leaves the count open: "Neither a positive limiting density in the interior nor a uniform bound on individual widths decides the number of gaps of fixed width. We leave that count open." This is a statement of the proposers about their own problem, not of an independent paper, and the proposal was still pending on 2026-12-28. For another class of kernels a bound on gap width that does not depend on the domain is in arXiv 1405.5428, Lemma 2.7. Neither bounds the number of gaps. New here are the uniform bound on the count, the location of all wide gaps, the local density theorem and the weighted energy bound.

## What stays open

- The proof gives no numerical value of $`R_0`$, $`D_0`$ or $`\sup N(L)`$. In grid computations with $`L\le320`$ the count of gaps of width at least $`1/2`$ went up to 25. This is not a certified number.
- The structure of the gaps near the rim and near the center.
- Whether the bulk has gaps whose width tends to zero.
