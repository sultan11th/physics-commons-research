# Explicit limit-cycle bound for even-degree Liénard systems, node included

**Result.** Yes. Let $`n\ge2`$ be even, $`C\ge0`$, and $`F(x)=x^n+a_{n-1}x^{n-1}+\dots+a_1x`$ real with all $`|a_i|\le C`$. The system $`\dot x=-y+F(x)`$, $`\dot y=x`$ has at most

$`B(n,C)=\exp(\exp(\exp((100n^2(C+1))^{3n})))`$

limit cycles in the whole plane. There is no condition on $`a_1`$, so focus, centre and node are covered, and no radius is left unspecified. For $`n\ge4`$, at most $`n/2`$ limit cycles meet the outside of the disc of radius $`R(n,C)=\exp((100n^2(C+1))^{3n})`$.

The question goes back to Ilyashenko. Kolutsky (arXiv:0911.3516, Section 1) writes: "In 2008 Yu. Ilyashenko [I3] suggested to prove a result analogous to the one of Ilyashenko and Panov for Liénard equations of even degree." The reference [I3] is "Some open problems in real and complex dynamical systems", Nonlinearity 21 (2008).

The bound is very large. The question asks for an explicit function, not for a sharp one.

## Claims

1. The bound $`B(n,C)`$ for every even $`n`$ and every $`C\ge0`$. Proved in `proof.md`. `verify.py` checks the chain of constants in interval arithmetic for even $`n`$ from 4 to 40 and eight values of $`C`$ up to $`10^{40}`$. It also checks the last comparison, $`8nW\le(100n^2(C+1))^{3n}`$ of Section 9 (ii), for all even $`n\ge4`$ and all $`C\ge0`$ in exact arithmetic.
2. The radius $`R(n,C)`$ and the count $`n/2`$ outside it. Proved (Sections 3 to 6). `verify.py` checks the constants $`\kappa_j`$ exactly and tests Lemmas 4 to 6 on samples.
3. The node case $`a_1\ge1`$: an explicit threshold $`Y_*`$ with displacement at least $`0.6r_1`$, $`r_1=1/(8(C+1))`$. Proved (Lemma 7), tested on samples.
4. The case $`|a_1|\le1`$: a lower bound for the displacement near the origin that is proportional to the largest odd coefficient. Proved (Lemmas 8 and 12), tested on samples.
5. Two zero-counting lemmas with explicit constants. Proved (Lemmas 10 and 13), tested on samples.

PASS for claims 2 to 5 means that the sampled tests and the exact identity hold. The program does not prove the theorem. To confirm the theorem one has to read `proof.md`.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, one core, about 10 seconds). The output is in `check_output.txt`. Four negative controls must be rejected.

## Method

Closed orbits are zeros of the difference $`\Delta`$ of two half-return functions. Large cycles: by Rolle's theorem they are controlled by $`\Psi`$, the difference of the integrals of $`F'`$ over the two arcs. An invariant sector for complex heights and complex coefficients gives $`\Psi=\sum_{j\,odd}a_js^{n+j-2}(2\kappa_j+O(1/s))`$ with $`s=Y^{1/n}`$ and explicit constants. Cauchy's estimate in the coefficients makes each error proportional to its own $`a_j`$. Division and derivation then leaves at most $`n/2`$ large cycles. The other cycles are counted by a growth-and-zeros lemma.

## Closest earlier results

- Kolutsky (arXiv:0911.3516, Theorem 4): an explicit bound for $`0\lt |a_1|\lt 2`$ and $`C\ge4`$ that depends on $`n`$, $`C`$, $`a_1`$ and on a radius $`R`$ that is not given. New here: no dependence on $`a_1`$ or $`R`$, the node and the centre are covered, and every $`C\ge0`$ is allowed.
- Caubergh and Dumortier (2008, as quoted by Kolutsky): a radius $`R`$ exists for every compact set of coefficients, with at most $`n/2`$ cycles meeting the outside. New here: a formula for $`R`$. Caubergh's survey (2012, Section 4.4) gives the count as at most $`n/2+1`$. Proposition 11 proves $`n/2`$ directly and uses neither statement. The derivation scheme for large cycles is theirs.
- OpenAI, "Uniform bounds for planar polynomial limit cycles" (2026), Theorem 1.1: a finite bound that depends on the degree only exists for all planar polynomial fields. The paper says: "It does not furnish an effective formula for B(d)." So the existence of a bound is not new here. The formula is.
- Françoise (arXiv:math/0110132, Theorems III.3 and III.4): a count of complex limit cycles of Liénard systems in an explicit small disc around the origin. It says nothing about cycles outside that disc.
- For $`n=4`$ the sharp bound 1 is known (Li and Llibre 2012, as stated in the problem entry). Our bound is far weaker there.

Explicit bounds by degree only have been claimed in arXiv:2103.07193 and in two Zenodo records (22049573 with restricted files, and 18330779). If one of them is correct, it is stronger than this result. Each of them conflicts with a publicly claimed lower bound (see `sources.md`), and we did not verify either side. Nothing here uses them.

## Guide to the proof

| Step | Where | Uses | Test in `verify.py` |
|---|---|---|---|
| Arcs, derivative formula, complex extension | Section 2, Lemmas 1 and 2 | nothing | derivative formula on samples |
| Part of an arc above the level $`M`$ | Section 3, Lemmas 3 to 6 | Section 2 | samples with complex data, exact $`\kappa_j`$, real flow |
| Node and focus at small scale | Section 4, Lemmas 7 and 8 | Lemma 1 | samples |
| Part below $`M`$ | Section 5, Lemma 9 | Lemmas 2, 4, 7, 8 | none |
| Large cycles | Section 6, Lemma 10, Proposition 11 | Lemmas 4 to 9 | Lemma 10 on samples |
| Near the centre | Section 7, Lemma 12 | Lemma 2 | parts (b) and (c) on samples |
| Remaining cycles | Section 8, Lemma 13, Proposition 14 | Lemmas 2, 7, 8, 12 | Lemma 13 on samples |
| Size of the bound | Section 9 | Propositions 11 and 14 | interval grid, exact last step |

## What stays open

A realistic size of the bound, and an explicit bound that depends on $`n`$ only.
