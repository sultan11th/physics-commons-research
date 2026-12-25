# Absolutely PPT states always satisfy the covariance matrix criterion

**Question.** Do all absolutely PPT (APPT) states on C^m x C^n with m, n >= 3 satisfy the covariance matrix criterion (CMC) of Gittsovich, Gühne, Hyllus and Eisert,
or can the criterion detect entanglement in such a state?

**Answer.** They all satisfy it, in every dimension. The CMC, and equivalently every local uncertainty relation, never detects entanglement in an APPT state.
The proof is computer assisted. All but 152 pairs (m,n) are done by hand with a short check of rational inequalities. The 152 pairs are a finite exact computation.

## Claims

1. **Theorem.** Every APPT state on C^m x C^n, m, n >= 3, satisfies the CMC (full block matrix form, all operator families). It follows from `proof.md` with the inputs of claims 3, 4 and 5.
   The line for claim 1 in the checker is only the conjunction of the other claims. It is not a separate test.
2. **Spectral criterion.** Let 3 <= m <= n and Delta = mn Tr rho^2 - 1. If (m+1) Delta <= (1-x)(1-y) + x^2 + (m-1)/(n-1) y^2 on the box 0 <= x <= 1-L_A, 0 <= y <= 1-L_B, then rho satisfies the CMC.
   L_A and L_B are the averages of the n and of the m smallest eigenvalues of mn rho. Example: m = n and (m+1)(m^2 Tr rho^2 - 1) <= 2/3. Proved in `proof.md`, tested here on random and adversarial states.
3. **Two qutrits.** 9 Tr rho^2 - 1 <= 199/1000 implies the CMC. The numerical inequalities of the proof are checked with fractions. The proved margin is small (at least 0.0002). The grid value 0.0032 printed by the checker is not the true minimum.
4. **Large range.** For m = 3,...,15 and n >= N_0(m) = 41, 28, 24, 19, 19, 19, 18, 17, 17, 17, 17, 17, 16, and for m >= 16 and all n >= m, APPT spectra meet the criterion of claim 2.
5. **Finite list.** For the remaining 152 pairs all 798249 extreme spectra of explicit polytopes that contain the APPT spectra pass. The largest ratio is 63138/63265 = 0.99799... (it must be below 1), at (3,4).
   28 pairs are done with fractions throughout. For the other 124 pairs all ratios are computed from exact integers in floating point with a required margin of 10^-6, and the 20 largest
   per pair are computed again with fractions. The closest of these pairs is (8,10) with the exact value 6399/6416 = 0.99735...
6. **Ingredients and controls.** The APPT inequalities, the completeness of the ray lists (200 linear programs) and the spike lemma are tested. Wrong inputs are rejected: isotropic states at p = 1/(m+1) + 0.01 for m = 3, 4, 5
   (at p = 1/(m+1) - 0.01 the same observables show no violation),
   the spectrum (5,1^8), and a polytope with too few inequalities.

## Reproduce

`cd out && python3 -I verify.py` (numpy and scipy, about 30 s on one core, exit code 0 only if all claims pass). The saved output is `check_output.txt`.

## Files

- `proof.md`: the full proof. `verify.py`: the checker. `runs/finite_pairs.csv`: the table for the 152 pairs.
- `src/extreme_rays.cpp`: independent floating point enumeration of extreme rays (cross-check, not part of the proof).
- `src/attack.py`, `runs/attack.log`: independent search for a violation over operators and global unitaries (evidence, not part of the proof). It finds the violation of the two
  isotropic control spectra in 20 of 24 runs, and no violation for six spectra that satisfy the inequalities G_k in 72 runs.

## What is new and what stays open

The closest earlier result is the trace norm version of the CMC for APPT states in all dimensions (truth-mines pull request 489). That is one weaker consequence of the CMC. Its text says that the full block matrix criterion remains open.
Before that, arXiv:1405.5853 proved the statement for the realignment criterion and named covariance matrix criteria as an unanswered case. Here the full criterion is settled.

A public repository (github.com/a22886/low-dim-ASEP-APPT) claims that absolutely PPT two-qutrit states are separable. If that proof is right, the case (3,3) of the theorem follows from it.
The other pairs (m,n) do not follow from it. We did not check that claim and do not use it.

Open: whether APPT states are separable, the CMC after local filtering, and symmetric extensions. The 152 pairs have no proof by hand.
