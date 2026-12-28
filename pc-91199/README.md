# PC-91199: no finite network of the three Fourier conductors attains the maximal rectification ratio

**Answer to the question: no.** For every finite $`m`$, $`R_m\lt R_*=\sup_nR_n`$. Every finite design is strictly beaten by another finite design. The value of $`R_*`$ is not needed and not determined.

**Idea.** Suppose a finite optimizer exists. All rods are tight for a dual potential on the square of temperature pairs. Junctions strictly inside a cell of the knot grid are either removable without changing the currents, or the potential is equal at the junction and at all its neighbours. A strict potential then forbids every rod from a terminal to such a junction. An exact piecewise quadratic certificate shows that all networks with this restriction have $`I_+/I_-\le9/2`$. But a 31-rod design has a ratio above 4.505874. This is a contradiction.

## Claims

1. $`R_*\gt 4.505874`$. An exact design with 31 rods and 15 free junctions has $`4.505874\lt I_+/I_-\lt 4.505875`$. (Computed exactly.)
2. Restricted class: if every rod has both ends in one closed cell of the knot grid and no rod joins a terminal to the interior of a cell, then $`I_+/I_-\le9/2`$. (Lemma 8. The 7938 corner tests and 84 terminal tests are computed exactly. The step from the tests to the bound is written proof.)
3. Reduction: every finite optimizer can be changed, with the same currents, so that each junction inside a cell lies in an off-diagonal cell, has rods of two classes, and one class has two nonparallel fluxes. (Lemmas 3 to 5, written proof. The steps are tested exactly on random stars and networks.)
4. Rigidity: at such a junction every feasible dual potential has the same value at the junction and at all its neighbours. (Lemma 6, written proof. The matrix algebra is computed for all six off-diagonal cells.)
5. Theorem: $`R_m\lt R_*`$ for all $`m\ge1`$. (Written proof from claims 1 to 4 and Lemmas 1, 2, 7 and 9. The program tests only that both numerical inputs hold and fit together and that the checks of claims 1 to 4 passed. To check the theorem, read `proof.md`. The new arguments are in its sections 4 to 6.)

## Reproduce

`python3 -I verify.py` (standard library only, exact arithmetic, a few seconds). It prints one line per claim and exits 0 only if all pass. Expected output: `check_output.txt`. It has negative controls for claims 1 to 4.

## Files

- `proof.md`: complete proof.
- `design.txt`, `certificate.txt`: the exact data.
- `src/`, `runs/`: search code and small logs. They are not needed for the check.

## Relation to earlier work

- Closest public result: issue 11442 on this problem (DavetheSlayer, "Partial progress", posted 2026-12-28 07:24 UTC, proof at commit 0e696ba). It does not answer the question. Its Theorem 4 proves that the potential is equal at a junction and its neighbours if the dual potential is differentiable there with $`DZ=0`$, and that the two classes of rods decouple if $`DZ\ne0`$ and both diagonal derivatives are negative. Its Theorem 3B extends the forbidden triangle to an interior apex. Its Theorem 5 names what is left: "Deciding whether an optimal global dual $`Z`$ at $`s = R_*`$ can support a finite tight-rod network whose mixing vertices are concentrated on non-differentiable kinks, critical plateaus ($`DZ = 0`$), or the knot grid $`\mathcal{K}`$ is the exact remaining obstruction to resolving PC-91199." This work is independent of issue 11442, which appeared the same hour, and uses nothing from it. The result is strictly stronger, since it answers the whole question and closes exactly this obstruction. A detailed comparison is in section 10 of `proof.md`.
- Closest result before that: Zhang and Cui, the proposers' note (fourier-network-limit, commit 32abbcb, `proof.md`). It proves the dual criterion, tightness of rods and the strict dual potential (sections 5 to 8), attainment of each $`R_m`$ (section 3), excludes certain triangles and long rods in an optimizer (10, 11) and improves one family of designs (17). It leaves finite attainment open ("Finite attainment in §1 is our question").
- New beyond both: the removal of junctions (Lemmas 3 to 5), the unconditional form of the rigidity lemma (differentiability with derivative zero is derived from balance and tightness, not assumed), the certificate of level 9/2 for the class in which terminals are joined only to knot lines, and the answer. The 31-rod design is also slightly above the listed lower bound 4.505700091365.
- The corner test for quadratic potentials comes from the review in public issue 8500. The conductivity data are from Lv (Research Square rs-11058050, Appendix C, equation 43 of the PDF). They are also fixed by the problem statement, so nothing in the proof depends on this source.
- A similar effect (no finite optimal structure) is proved for reversible Markov chains in arXiv 2611.27406. That is another problem with linear laws and does not give this result.

## What stays open

The value of $`R_*`$ (listed bracket: $`4.505700091365\lt R_*\lt 4.51598805`$, lower end here 4.505874), the rate of $`R_*-R_m`$, and the limit structure of good designs. Other conductivity libraries are not treated.
