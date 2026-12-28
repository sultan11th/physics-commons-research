# No perfect quantum protractor exists for spin 4

**Question.** Can one spin-4 state, without an ancilla, identify each of the angles 2 pi l/9 with certainty for all three rotation axes x, y, z, when the axis is told only at the readout?

**Answer.** No. No unit vector in C^9 has all 27 probabilities |<m|_a psi>|^2 (a = x, y, z) equal to 1/9.
There are two independent proofs. One is a short proof by hand. The other is an exact sum-of-squares certificate, which also bounds the unavoidable error.

## Claims

1. **Nonexistence, by hand.** No spin-4 vector is uniform in the eigenbases of J_x, J_y and J_z. (`proof.md`, Section 2. The checker tests the algebra exactly. The logic of the cases rests on the written proof.)
2. **Nonexistence, by certificate.** Let F(u) be the sum of (9p-1)^2 over the 18 probabilities on x and y, for a vector that is uniform on z with phases u. Then F(u) >= 0.7494 for all phases. A solution needs F = 0. (Section 3, integer and rational arithmetic.)
3. **The gap is sharp.** The minimum of F lies in [0.7494, 0.749481]. An explicit point gives the upper end (interval arithmetic).
4. **Unavoidable error.** For every spin-4 probe, pure or mixed, without an ancilla, and all measurements chosen after the axis is known, the error averaged over axes and angles is at least 0.0024.
   One listed probe has error at most 0.006114 for every axis and angle, and another has average error at most 0.005865. (Both in interval arithmetic. They come from searches and are not proved optimal. Section 4. The checker evaluates the constants. The chain of inequalities rests on the written proof.)
5. **Further spins.** Certificates of the same kind exclude perfect protractors for the spins 9/2, 5, 11/2 and 6. (Section 5.)
6. **Controls.** The checker finds F = 0 for the published spin-3 protractor, F > 0 when one phase is moved, and gets no bound from a damaged certificate.

## Reproduce

    python3 -I verify.py

Run it inside this folder. It needs numpy, sympy and mpmath, one core and well under a minute. The saved output is `check_output.txt`.

## Files

- `proof.md`: statements and full proofs.
- `verify.py`: the checker. `cert_*.json.gz`: integer certificates. `points.json`: explicit vectors and the list of further certificates.
- `src/`: the programs that found the certificates and the listed vectors. No proof depends on them. `sos2.py` is the semidefinite solver, `make_cert.py` rounds its result, `best_probe.py`, `best_average_probe.py` and `multistart*.py` are direct searches,
  `random_test.py` tests the inequalities of Theorem 3 on random vectors, `derive.py` and `lin.py` are exploratory algebra, `sos.py` is the smaller relaxation that failed.
- `log.md`, `sources.md`, `result.json`.

## Closest earlier result

Piotrak, Kopciuch, Dezhang Fard, Smolis, Pustelny and Korzekwa, "Perfect quantum protractors", Quantum 8, 1459 (2024), arXiv:2310.13045.
They prove existence for spins 1, 3/2, 3 and nonexistence for 1/2, 2, 5/2, and give numerical evidence for 7/2. Their search above 7/2 was inconclusive.
They write that "the main open problem is the existence of perfect quantum protractors for all values of j >= 4".
Their proof for spin 2 already uses sums and then differences of the probabilities of opposite outcomes, and the first proof here follows that idea.
New here: the spin-4 decision, the determinant argument, the exact certificates, the sharp gap, the error bound and the further spins.
Semidefinite programming was used before for nonexistence questions about mutually unbiased bases (arXiv:1006.0093, arXiv:2111.05698). Those results do not cover this question.

## What stays open

- Spins above 6, and an exact construction for spin 7/2.
- The exact best errors for spin 4. The average error lies between 0.0024 and 0.005865, the worst-case error between 0.0024 and 0.006114. The lower bound is probably not sharp.
