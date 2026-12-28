# Answer YES: a finite invariant dictionary is C^1-dense up to and including |m| = n

**Question (proposal 11289).** Is there one finite tuple $`\mathbf f`$ of $`n^{-k}`$-rational $`G_{tot}`$-invariants on the realizable domain
$`\{n\gt 0, |m|\le n\}`$ whose polynomials approximate every $`G_{tot}`$-invariant $`C^1`$ function in $`C^1(K)`$ for every compact $`K`$?

**Answer: yes.** An explicit tuple has $`D = 1305`$ components: $`1/n`$, $`A`$, $`|\nabla n|^2`$, $`\nabla n\cdot d`$ and 1301 polynomials in
the shift-invariant matrices $`\rho`$, $`L_\nu = \rho X_\nu + X_\nu^\dagger\rho`$, $`S = \det(\rho)\tau - \frac12\sum X_\nu \mathrm{adj}(\rho) X_\nu^\dagger`$. Here
$`A = [\mathrm{Tr}(\rho\tau) + \frac12 \mathrm{Re}\sum \mathrm{Tr} X_\nu^2 - \frac14|\nabla n|^2]/n`$ and $`d_\nu = 2\mathrm{Re}\,\mathrm{Tr}(\mathrm{adj}(\rho)X_\nu)`$.
All compact sets are covered, including those with $`m = 0`$ and $`|m| = n`$. No extra hypothesis is needed.

## Why it is true
At $`|m| = n`$ the gauge parameter that acts on the empty spin channel can go to infinity while the densities stay bounded.
Continuity of the gradient along these moves is very restrictive. An invariant that vanishes on the boundary has there the gradient
$`(r_0 + r_1 T_{22})\,\delta\rho_{22} + \beta\cdot \mathrm{Re}\,\delta X_{22}`$, where $`r_0, r_1, \beta`$ depend only on $`n`$, $`\nabla n`$ and $`T_{11}`$ (Theorem B).
All these gradients are matched, to any accuracy, by combinations of $`\det\rho`$, $`\mathrm{Tr} S`$ and $`\nabla n\cdot d`$ with coefficients polynomial in the dictionary. The rest is cut off near the boundary with an
error that does not depend on the cutoff width, and the remaining part is handled by a compact group.

## Claims
1. The listed features are invariant under the full group. (Proved: Lemma 1. Exact test.)
2. The 1301 polynomials generate all invariants of the compact group on $`(\rho, L, S)`$. (Proved: Lemma 10, from Weyl's classical theorem on polynomial $`SO(3)`$-invariants of vectors. Only the number $`D = 1305`$ depends on this claim. The answer YES needs only Hilbert's finiteness theorem. Test: ranks equal the character count in degrees 1 to 6.)
3. Boundary rigidity, Theorem B: values and gradients of $`C^1`$ invariants at $`|m| = n`$ have the form above. (Proved: Sections 3 and 4. Exact test on 261 features: the 257 generators for the two rotation groups, before time reversal is imposed, and the four extra features $`1/n`$, $`A`$, $`|\nabla n|^2`$, $`\nabla n\cdot d`$.)
4. $`\det\rho`$, $`\mathrm{Tr} S`$, $`\nabla n\cdot d`$ match every such gradient to any accuracy, and exactly when its coefficients are polynomials. (Proved: Lemmas 5 and 6. Exact test of the formulas.)
5. Cutoff estimate with a constant independent of the width. (Proved: Lemma 7. Exact test of the slice identities and bounds.)
6. Theorem A, the answer YES. (Proved in `proof.md`. The program only illustrates it: for one invariant that is $`C^1`$ and not $`C^2`$, the largest $`C^1`$ error
   of explicit polynomials on 4000 sampled points falls below 0.04 (at degree 800, a sampled maximum and not a proved bound), and the cutoff error falls below 0.001.)

## Reproduce
`python3 -I verify.py` (numpy, about 20 seconds, one core). It exits 0 only if all six lines say PASS. Saved output: `check_output.txt`.
The program does not check the written proof. It tests its formulas. Negative controls are in claims 1 to 4.

## Closest earlier results
- The proposal itself (item 4) has the answer on compact sets with $`|m| \lt  n`$ and the matrices $`S`$ and $`T_{cov}`$. It calls $`|m| = n`$ open. That status rests on the proposal and on our own search. We found no paper that states this exact question. New here: everything at $`|m| = n`$.
- Tougeron's closure theorem (as stated in arXiv:1101.4623, Theorem 6.1) needs an injective smooth map, so it does not apply to gauge invariants.
- arXiv:2104.12733, Section 7 (Discussion), says of approximation by invariant polynomials that "the case of a general group is yet to be solved". We settle this group and domain, not the general case.

## What stays open
Finite generation of the algebra $`\mathcal A_{poly}`$, the smallest $`D`$, density in $`C^2`$, and approximation rates. None of these is part of the question.
