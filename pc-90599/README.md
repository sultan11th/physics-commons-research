# Heisenberg chains and rings are fully separable for 0 <= beta <= 0.41

**Result.** Let H = sum S_i.S_{i+1} with S = sigma/2. The Gibbs state exp(-beta H)/Z is fully separable for every ring of length L >= 4 (even or odd), for every open chain, and for every beta in [0, 0.41]. So beta_1 >= 0.41. The earlier value was 0.25. The first two milestones of the problem on this side were 0.30 and 0.40.

## Claims

1. For runs of m = 2,...,10 bonds the remainder operators (connected term minus a separable base string) have the Pauli 1-norm bounds printed by the program, uniformly for beta in [0, 0.41].
2. For all longer runs and for the closed ring the remainders are bounded by a 2x2 transfer matrix with growth rate below 0.32 per bond.
3. An induction over the chain length closes. So every open chain is fully separable for 0 <= beta <= 0.41.
4. The ring inequality holds for every L >= 4. So every ring is fully separable for 0 <= beta <= 0.41.
5. Consistency check only: the definitions, the ring decomposition (L = 4, 5, 6) and the moment conditions agree with independent floating-point computations, and wrong inputs are rejected.

The proof is in `proof.md`. Claims 1 to 4 use exact integer and rational arithmetic. Claim 5 is a consistency check and not part of the proof.

## Method

The Gibbs operator is expanded around a matrix product operator that is separable by construction. It has one bond channel for the spin correlation and one channel that carries a sign and reproduces the term (s1 x s2).(s3 x s4). What is left over is small. The induction keeps a boundary field on the last site, so a correction only has to be compared with the operator one site shorter.

## How to reproduce

    python3 -I verify.py

It needs numpy, reads `certificate.json`, takes about one minute on one core, and exits with 0 only if all claims pass. The saved output is `check_output.txt`. The certificate was built by `python3 -I src/make_cert.py SRC_DIR 41/100 10 runs 13/20 1/4 39/50 12/25 12/25 17/20 171/200 43/50` (needs scipy, SRC_DIR is the absolute path of `src`). The verifier does not run this search.

## What is new, and the closest earlier results

- Kiani, arXiv:2609.30149, Lemma 3.1 and Proposition 3.2: the connected expansion with a shift by the identity. Applied to whole bonds it gave 0.25 in the review thread of issue #4198. We reuse the lemma and the expansion. New here are the separable base operator, the boundary induction, the tail bound from time ordering, and the value.
- arXiv:2611.26626: positive densities over product states with a cluster expansion, for general Hamiltonians, with a much smaller explicit constant.

## What stays open

- The exact separability temperature. The four-site ring is entangled for beta > ln 2 = 0.6931..., so beta_1 <= ln 2.
- The milestone 0.5. The smallest slack here is 0.0043, so these parameters leave little room above 0.41.
- Non-uniform couplings and other graphs.

## Conditional remark

Issue #5154 claims beta_2 <= 0.69865 on the entangled side. It is not yet reviewed, and nothing here depends on it. If it is correct, then beta_2/beta_1 <= 1.7041.
