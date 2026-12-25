# The time-reversal commutant of dual-unitary circuits is the dihedral group algebra

**Answer to the question: yes.** On a ring of 2t temporal qubits, every matrix that commutes with the total Pauli magnetizations and the reflected-and-added
nearest-neighbour Pauli pair sums on both sublattices is a linear combination of the two-site shifts and their products with the reflection. The dimension is exactly 2t for every t >= 1.
This proves Conjecture 1 of Bertini, Kos and Prosen (arXiv:2012.12254, Eq. (79)).

**The form factor needs one correction.** The reduction from the circuit to this commutant in arXiv:2012.12254v3 (Lemma 3 there) uses an identity for odd t, Eq. (145), that is false.
With a repaired proof, for all gate parameters J, J' in (0, pi] and all t >= 1, the limit of the averaged form factor is 2t, except at t = 3 with J = J' = pi, where it is 7.
So the circular orthogonal ensemble ramp holds in the generic case at all times, and Corollary 2 of arXiv:2012.12254v3 fails at exactly one point.
All numbers of equations and lemmas refer to version 3 on arXiv. The journal article could not be opened (error 503), so no statement is made about its content.

## Claims

1. For every t >= 1 the commutant is the span of the 2t operators R^s Pi^{2k}, and its dimension is 2t (Theorem A).
2. The one-magnon space generates the whole Hilbert space under the algebra. The proof is an induction on arc length (Proposition 3).
3. If only the traceless pair sums are used, which is what the circuit conditions give directly, the commutant is the same for every t other than 3. At t = 3 it has dimension 7, with one extra projector on an explicit singlet (Theorem B).
4. The exclusion of further exceptions for odd t >= 5 follows from a sum over all pairings of the ring, which is a two-mode free-fermion equation. It forces t + 1 = 4 (Lemmas 5 and 8).
5. The large-L form factor limit is 2t for all t and all J, J' in (0, pi], except the value 7 at (t, J, J') = (3, pi, pi) (Theorem C).
6. Eq. (145) of arXiv:2012.12254v3 fails as printed at t = 1, 3 and 5, and the corrected identity holds there. (At t = 1 the two bond types coincide, so t = 3 and 5 are the meaningful cases.)

## Files and reproduction

- `proof.md`: complete proof of all statements.
- `verify.py`: run `python3 -I verify.py` (numpy only, about 1 minute on one core). It prints one line per claim and exits 0 only if all pass. It works with integers or modulo a prime and has negative controls in claims 1, 3 and 5. Saved output: `check_output.txt`.

## What the checker covers and what rests on the proof

- The statements for all t rest on the written proof. The machine checks cover t up to 6 or 7.
- Claim 1 mostly works with the operators S+, S-, H_c, N_c. By Lemma 1 they generate the same algebra as the raw Pauli sums. The checker confirms the identities of Lemma 1 entry by entry for t = 1, 2, 3 and also computes the commutant of the raw sums for t = 1, 2.
- Claim 5 represents a generic J by a random residue modulo a prime. This is evidence for generic J only. The statement for every pair (J, J') other than (pi, pi) rests on Section 7 of the proof.
- If t + 1 is an even square (first t = 15 after t = 3), the fermion equation alone does not exclude an extra singlet. The singlet weight argument in Lemma 8 does. The checker tests that argument for t = 3, 5, 7.
- The space-transfer formula K_T(t, L) = tr T^L is proved in Lemma 10 and tested exactly for L, t = 1, 2, 3.

## Exploration programs

- `src/simulate_circuit.py`: Monte Carlo of the real circuit on 2L = 2 to 8 qubits against tr T^L. Output in `runs/simulate_circuit.txt`. This is numerical evidence, not part of the proof.
- `src/direct_conditions.py` and `src/singlet_scan.py`: floating-point exploration (solutions of the circuit conditions for t = 1 to 3, exceptional singlets for t = 1 to 9). Outputs in `runs/`. Also evidence only.

## Closest earlier results

- arXiv:2012.12254: Theorem 3.1 (no time reversal, dimension t), Lemma 3 (reduction with time reversal), Lemma 4 (independence, so dimension at least 2t), Conjecture 1 (stated without proof).
- arXiv:1805.00931: dihedral commutant for the self-dual kicked Ising model at odd times.
- New here: the proof of Conjecture 1 for all t, the repaired reduction, and the exceptional point with the value 7. The space-transfer formula is known, and Lemma 10 only makes the text self-contained.

## What stays open

Time-reversal-symmetric qudit circuits (d > 2), higher moments, singular disorder distributions, and the speed of convergence in L.

The authors announced a proof of the conjecture in 2020. None was found. The 2021 doctoral thesis of P. Kos could not be opened (the repository returned error 403), so it was not checked. A review from 2025 and lecture notes from 2026 by authors of the conjecture still call this step open.
