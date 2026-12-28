# Sharp Dirac-Sobolev inequality in dimensions d >= 5

**Both theorems are conditional on the preprint arXiv:2611.37607v1 (J. Seo, 27 Nov 2026, not refereed as far as we know).** From it we take the existence of minimizers, the
integral identities of its Section 4, the Bessel bounds of its Lemma 5.2 and the classification in its Proposition 6.1. All are stated there for every d >= 3. We did not reprove them.

Let D be the free Dirac operator on R^d, p = 2d/(d+1), q = 2d/(d-1), let C_d be the largest constant in ||D psi||_p >= C_d ||psi||_q, and
let S_d be the scalar value, which is the quotient of psi = (1+|x|^q)^{-(d-1)/2} eta with a constant spinor eta.

**Theorem 1.** C_d = S_d for every integer 5 <= d <= 74. The equality cases are exactly the constant-direction spinors
eta/(s^q+|x-x0|^q)^{(d-1)/2} and their Kelvin transforms (formula in `proof.md`).

**Theorem 2.** (1 - 0.27/d^3) S_d <= C_d <= S_d for every integer d >= 75.

**This is a partial result.** The question asks for the exact constant for every d >= 5. It is answered here for d = 5, ..., 74.
For d >= 75 the exact constant stays open. No counterexample is known to us.

Some values (S_d is a closed formula, so C_d is explicit): 4.87079048 < C_5 < 4.87079049, 5.30106146 < C_6 < 5.30106147,
5.69608754 < C_7 < 5.69608755, 6.06381250 < C_8 < 6.06381251, 17.85763662 < C_74 < 17.85763663.

## Claims

1. omega_d = 2 S_d^d/V_0 with V_0 = (d/2)^d |S^d| equals ((d-1)^2/d) (Gamma((d-1)/2)/Gamma(d/2))^2. Proved in `proof.md` for all d. The program
   checks the identity in exact arithmetic for 5 <= d <= 400, and it checks the printed values of S_d.
2. The one-variable conditions (I0) and (I) of `proof.md` hold for 5 <= d <= 74 (interval arithmetic).
3. The one-variable condition (II) holds for 5 <= d <= 74 (interval arithmetic). With claim 2 and the written proof this gives Theorem 1.
4. The two-variable conditions (U0), (U1), (U2) hold for all d >= 75 at once on 0 <= z <= 40, and the constant is below 0.27 (interval arithmetic). The
   range z >= 40 is done by hand in Section 6. With the written proof this gives Theorem 2.
5. The new divergence identity (Lemma 3) and the pointwise lower bound (Lemma 5) agree with explicit Clifford matrices on random jets
   (d = 5, ..., 9, floating point). The proof is written, this is only a test.
6. The interval functions contain the 50 digit mpmath values, h and G agree with quadrature, and two wrong inputs are rejected:
   d = 75 in condition (I), and d = 8 without the new field.

A PASS of claims 2 to 4 means that the inequalities hold. The step from them to the theorems is the written proof.

## Method

The minimizer is a component of a solution pair (U,V) of a critical first order system. Seo proved for all d >= 3 an identity for the ratio of energies in the
metric lambda^2 |dx|^2 and used it for d = 3 and 4. New here:

- the divergence identity of the field j(a) P B, P = a(1-a)-|B|^2. It repairs the sign of the P term, for which the known argument needs d <= 4,
- a choice of the weight K that depends on the normalized volume M, together with a one-parameter family (theta) of quadratic forms. This treats all M,
- a computer-assisted check of the resulting one-variable inequalities for 70 dimensions, and one uniform check for all d >= 75.

## Closest earlier result

J. Seo, *Sharp Dirac-Sobolev inequalities in low dimensions*, arXiv:2611.37607, Theorem 1.1: C_d = S_d for d = 2, 3, 4. The paper says: "For $`d\geq 5`$, the
sign estimates in this paper do not determine the sharp constant." The existence of minimizers, the identities of its Section 4 and the final classification step (Proposition 6.1), all
stated there for d >= 3, are used here.

## How to reproduce

    cd out
    python3 -I verify.py            (about 70 s on one core, needs numpy and mpmath)
    python3 -I src/quotient_test.py (optional, a floating point test of the inequality itself on random spinors)
    python3 -I src/search_theta.py  (optional, the floating point parameter search)
    python3 -I src/independent_check.py  (optional, conditions (I) and (II) at random points with separate mpmath code)

`check_output.txt` is the saved output. `src/` also has the floating point search for the parameters. That search is not part of the proof.
The interval code adds an allowance of 4e-15 relative to exp, expm1 and log1p of numpy. This accuracy is an assumption on the library, tested in claim 6.
Without mpmath the program says so, claims 1 to 5 still run, claim 6 counts as not tested and the exit code is 1.

The quotient test uses only two-channel radial spinors. It is no evidence for general spinors, and values of size -1e-14 in its log are rounding.

The margins are thin at the top of the range. For d = 74 the smallest value of d F in condition (II) is only about 0.00147, and for d = 75 condition (I) fails.
