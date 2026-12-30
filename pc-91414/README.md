# Descents do not count the critical couplings of a gyroscopic chain

**Question** (Physics Commons proposal 14026). For n = 2m and a fixed order a_1,...,a_n > 0 of product 1, are there always exactly A_m(S) profiles u > 0 with p_n = (t-1)^n, all with nonsingular Jacobian? Here S records which even prefix products exceed one, and A_m(S) counts permutations of 1..m with descent set S.

**Answer: no.** Both parts of the claim are false, for every m >= 4.

## Claims

1. For n = 8 and a = (2,4,1/4,1,2,2,1/4,1/2) we have S = {1,2,3} and A_4(S) = 1, but there are at least three critical profiles u > 0. Their Jacobian signs are +, +, -. (Exact certificate.)
2. Some admissible order with n = 8 and S = {1,2,3} has a critical profile u > 0 with singular Jacobian. (Exact sign change on a rational segment. That the segment stays admissible and positive is proved twice, with sympy's exact root count and with Bernstein coefficients in our own arithmetic.)
3. Splitting theorem. Join two blocks of even sizes 2i and n-2i, each of product 1 and with a regular critical profile, and move the prefix product P slightly away from 1. On each side of P = 1 there are at least N(m,i) regular critical profiles. N(m,i) is the number of i-subsets of the m numbers cos((2j-1)pi/(2m)) with negative sum. (Proof.)
4. For every m >= 4 there is a nonempty open set of orders with S empty, so A_m(S) = 1, and at least N(m,i) regular critical profiles. N(m,1) = floor(m/2) >= 2. For i = floor(m/2) the number is also at least 2^(m-2)/(2(m-1)), so it grows exponentially for large m. For m <= 6 that bound is below 2, and the exact values N(4,2) = 2, N(5,2) = 4, N(6,3) = 9 are the useful ones. (Proof.)
5. For every m >= 4 there is an admissible order with S empty that has a singular critical profile u > 0. (Proof.)
6. Explicit orders with S empty and A_m(S) = 1: at least 4 critical profiles for n = 10 and at least 9 for n = 12. (Exact certificate.)

Claim 1 alone settles the question.

## Reproduce

    python3 -I verify.py

It needs the Python packages mpmath and sympy (tested with Python 3.12.9, mpmath 1.4.1, sympy 1.14.0) and runs in about 15 seconds on one core. It exits with 0 only if every claim line and the four negative controls pass. Claims 1, 2 and 6 are complete computer checks in exact or outward rounded arithmetic. Claims 3, 4 and 5 are theorems. Their proofs are in `proof.md`, and the checker tests only the ingredients named in each line. The decimal values it prints are rounded for reading and are not enclosures.

## Files

`proof.md` (statements and proofs), `verify.py`, `check_output.txt`, `certificate.json` (200-digit centres), `log.md`, `sources.md`, `src/` (search programs), `runs/` (their output).

## Closest earlier result

The proposal note by DelicateNorman (commit 88fe475, not refereed) proves that the Brouwer degree is (-1)^(1+|S|) A_m(S) and that the claim holds for m = 1 and 2. It leaves the count and the regularity open and warns that profiles of opposite sign could cancel. New here: they do cancel, the count and the regularity fail for every m >= 4, and the excess is exponential in m. Our solvable block and the splitting at a zero link are also in that note. Our proofs are complete without it.

## What stays open

The case m = 3 (n = 6). Numerical searches found no violation there, which is not a proof. For m >= 4 the exact number of critical profiles for a given order is not determined.
