# Four mutually unbiased qutrit bases are maximally incompatible under arbitrary noise

**Result.** Every quadruple of qutrit POVMs, with any finite outcome numbers and also nonprojective, has a parent measurement at the value c = (3+√5)/8 (between 0.654508 and 0.654509). The four mutually unbiased bases of the question reach exactly this value. So

inf_E η_g(E) = H_4^g(3) = (3+√5)/8,

and the infimum is a minimum. The question is answered completely, in the affirmative.

**Method in short.** One function F of four rank-one projectors gives the parent for all quadruples at once: G_j = (product of the four weights)·F(Q_{j1},Q_{j2},Q_{j3},Q_{j4}). F is a finite sum of squares with coefficients in Q(√5). Two exact identities show that Σ G_j = I and that each marginal minus c times the effect is again a sum of squares. The identities use only Σ_a w_a Q_a = I, Σ_a w_a = 3 and the vanishing of 4×4 determinants of vectors in C³. The full argument is in `proof.md`, the data are in `certificate.json`.

## Claims

1. The five Gram matrices of the certificate (total size 299, entries in Q(√5)) are positive definite. Checked with integers and outward rounding.
2. Identity N: F − I/81 has zero sum over every quadruple of rank-one POVMs. Checked exactly, modulo the rules proved in `proof.md`, Section 3.
3. Identity M: F − c Q_1/27 − (sum of squares) has zero sum over the POVMs in the places 2, 3, 4. Checked exactly in the same way.
4. For the four bases, 72 of the 81 selected sums have the characteristic polynomial (x−1)(x²−3x+1) and 9 have x(x−2)². Checked exactly. The bound η_g ≤ c for the bases follows (`proof.md`, Section 6).
5. Test, not proof: the parent, evaluated in floating-point arithmetic from the definition of F, satisfies all conditions on 37 quadruples up to 1e-9. They include both orientations of the bases, nonprojective POVMs with up to nine outcomes, and equal or nearly equal settings.
6. Negative controls: c + 10^−6 in place of c, one changed coefficient, the identities without the determinant relations, a damaged Gram matrix and a rescaled block are all rejected.

The theorem follows from Claims 1 to 4 and the written proof.

## Reproduce

    python3 -I verify.py

Run it inside this folder. It needs numpy only, takes about one minute on one core, and exits with 0 only if all claims pass. The output of the last run is `check_output.txt`. The search programs are in `src/`. They are not needed for the check.

## What was known, and what is new

- S. Designolle, arXiv:2509.10381, Eq. (47), proved H_4^g(3) ≥ (5+√7)/12 (at least 0.637145), the previous proved lower bound. The paper asks in its conclusion: "The central question opened by this work is simple: can the general hierarchy be tight?" It names complete sets of mutually unbiased bases, "starting in dimension $`d=3`$", as the most natural candidates. This is the closest earlier result.
- S. Designolle, P. Skrzypczyk, F. Fröwis and N. Brunner, arXiv:1805.09609, study mutually unbiased bases under depolarising noise and write: "An interesting open question is whether complete sets of $`d+1`$ MUB are the most robust among all sets of $`d+1`$ measurements". That is a question about a different noise model. Our result concerns the arbitrary noise of the present question and does not settle the depolarising case.
- S. Designolle, arXiv:2509.10381, Table 1b, also gives numerical bounds at level 3 of its hierarchy. The entry for four settings in dimension three is a steering robustness of 0.5589, that is η of about 0.6414. The rows of the table are the numbers of settings. We fixed this by recomputing Table 1a from Eq. (47). The value lies below c.
- S. Designolle and M. Farkas, arXiv:2609.20728, Table 1, list 0.64656 for four measurements with three outcomes, without a constraint on the dimension. The paper states below Eq. (24) that "a universal parent for projective measurements with a fixed number of outcomes yields a parent for rank-one measurements in the corresponding fixed dimension". So this numerical value also applies to the present question, and it was the best numerical lower bound that we found. It lies below c. That computation does not use the determinant relations of dimension three.
- D. Ganz (Hexagon 2612.00398v1) gives an exact certificate of (1+cos(π/9))/3 for three measurements with four outcomes in any dimension. This is a different number of settings.
- The upper bound η_g ≤ c for the four bases was known and is only repeated.

New is the lower bound c for all quadruples of qutrit POVMs, hence the exact value. The method follows the sum-of-squares approach to universal parents of arXiv:2509.10381. Added here are the determinant relations of dimension three and an exact certificate. The proof is computer assisted. The exact identities of Claims 2 and 3 hold modulo the rules proved in `proof.md`, Section 3, and use the product rule of Lemma 6.

## What stays open

- Whether the four bases are the only minimisers, up to unitaries, complex conjugation and relabelling.
- The same question for complete sets of mutually unbiased bases in dimensions d ≥ 4.
- The same question for depolarising noise in dimension three.
- A short proof by hand. The present one needs a certificate of about 1.5 MB.
