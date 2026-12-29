# No pure spin-9/2 state has isotropic moments through third order

**Answer.** A pure spin-9/2 state of order 3 does not exist. The proof is an exact identity with rational coefficients.
Two sharper bounds are proved as well. They use $`\mathcal A_3=\frac43(1-\mathrm{Tr}\,\rho_3^2)`$, which equals 1 exactly for order 3.

- Every state of order 2 has $`\mathcal A_3\le(11623+40\sqrt{42})/11907=0.99791967\ldots`$, and
  $`\Psi_-=\frac1{\sqrt6}(|\tfrac92\rangle+|-\tfrac92\rangle)-\frac1{\sqrt3}(|\tfrac32\rangle+|-\tfrac32\rangle)`$ attains it.
- Every state at all has $`\mathcal A_3\lt 0.99808534`$, and some state has $`\mathcal A_3\gt 0.99808495`$.

## Method in short

Write the state as a binary form $`f`$ of degree 9 with time reverse $`g`$. Order 3 means that three transvectants $`T_1,T_2,T_3`$ of $`f`$ and $`g`$ vanish.
With four copies of the state and four conjugate copies there is a polynomial identity
$`\langle\psi|\psi\rangle^4=-(\text{sum of squares})+(\text{terms containing }T_1,T_2,T_3)`$.
If $`T_1=T_2=T_3=0`$ the right side is at most 0, which is impossible.
Similar identities with sums of squares give the two bounds. The multipliers are in `certificate.json`.

## Claims

1. Order $`t\le3`$ is equivalent to $`T_1=\dots=T_t=0`$, order 3 is equivalent to the 4x4 system of the question, and $`\mathrm{Tr}\,\rho_3^2=\frac14N^2+\frac9{10}t_1+\frac32t_2+t_3`$ (Lemmas 3 and 4).
2. No order-3 state exists (Theorem 1, exact rational identity).
3. Order-2 states satisfy $`\mathcal A_3\le(11623+40\sqrt{42})/11907`$, with equality for $`\Psi_-`$ (Theorem 2, exact identity over $`\mathbb Q(\sqrt{42})`$). Other maximisers are not excluded.
4. All states satisfy $`\mathcal A_3\lt 0.99808534`$, and the value $`0.99808495`$ is exceeded by an explicit rational state (Theorem 3).
5. The states of Eq. (65) in arXiv:1909.08355 have order 2 and $`\mathcal A_3=2347/2352=0.99787414\ldots`$, which is below the maximum in claim 3.

## How to check

`python3 -I verify.py` runs in about 10 seconds with the standard library only. All arithmetic is exact. It does not repeat any search.

What PASS means: the program expands each identity in monomials of 20 variables, checks that the multiplier matrices are definite, and computes the values of the explicit states.
Lemmas 3 and 4 are finished by the program (exact ranks and an exact expansion), not by hand.
The steps from there to the theorems (Lemmas 1 and 2 on positivity, and the short final arguments) are written in `proof.md`.
Negative controls: a changed multiplier is rejected, $`\Psi_-`$ is rejected as an order-3 state, indefinite matrices are rejected, a bound above the true minimum is rejected, and the spin-3 octahedron state is recognised as an order-3 state by the same code.

`src/independent_test.py` (numpy, scipy) tests the final statements in floating point with separate code: angular momentum matrices and partial traces of the full nine-qubit vector. Its output is in `runs/independent_test.log`.
`src/search/` holds the programs that found the certificates.

## Relation to earlier statements

- The answer was expected. Björk, Grassl, de la Hoz, Leuchs and Sánchez-Soto (Stars of the quantum Universe, Phys. Scr. 90, 108008, 2015) wrote for this spin: "we conjecture that no third-order unpolarized constellations exist". This is the closest earlier statement.
- Martin, Weigert and Giraud (arXiv:1909.08355, Sec. 4.4.3) state that no such state exists, and a web page of M. Grassl says that order 2 is maximal. Neither gives a proof.
- Denis and Martin (arXiv:2106.11680, Table 4) list $`\Psi_-`$ with order 3. This is an error. The state has order 2.
- New here, as far as our search shows: a proof, the exact maximum of $`\mathcal A_3`$ for order 2, and the bound for all states. The maximum corrects arXiv:1909.08355, which gives 2347/2352 as the largest value at order 2.
- A related method, positive identities on several copies with spin flips, is used for four and seven qubits in arXiv:2611.05757. That paper does not treat symmetric nine-qubit states.
- A state of order 3 is a one-dimensional code of distance 4 in the spin-9/2 representation. Okada's linear programming bound (arXiv:2502.14165, Table 3.1) gives dimension at most 1 there, so it does not exclude such a state.
- The nonexistence of nine-point spherical 3-designs would not prove the result. The conjectured equivalence of designs and anticoherent states is false in both directions (Bannai and Tagami, J. Phys. A 44, 342002, 2011).
- Two related texts could not be read in full: Crann, Pereira and Kribs (J. Phys. A 43, 255307, 2010) and Zenodo record 25119300 (He, 2026). Only their abstracts were read. They have no statement on spin 9/2 at order 3 without repeated Majorana points.

## What stays open

- Uniqueness of $`\Psi_-`$ as the maximiser in claim 3, up to rotations.
- The exact maximum in claim 4. The numerical value is 0.998084955768.
- A proof of claim 2 without computer algebra.

## The proposer's own solution

The proposer (hmyuuu) published a full solution with the same main answer in their own repository: https://github.com/hmyuuu/OP/tree/966d4308c11d3f9a1a30ac8987b2cab0318060eb/problems/staged-op-0057-spin-9-2-order-3-anticoherent (public since 28 December 2026, 15:04 UTC). We read it on 29 December 2026, for this comparison only. This work was finished before it was public (log entry of 28 December, 11:51 UTC) and does not use it. New beyond it: the maximum of A_3 at order 2 and the bound on A_3 for all states.
