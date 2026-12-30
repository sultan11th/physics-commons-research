# The largest hidden dimension in two-band Franck-Condon spectra is asymptotic to n²/2

**Result.** The statement is true: lim d_n/n² = 1/2. For every n ≥ 1

    n²/2 - (2√2/3) n^(3/2) - 10 n  ≤  d_n  ≤  n²/2.

The upper bound holds for all admissible data. This was the missing part. The proof is in `proof.md`.

## Claims

1. **Upper bound.** d_n ≤ n²/2 for all n (Theorem 1). It follows from dim S ≤ n(n-1)/2 + n²/2 for the variety S of pairs (B,C) whose Schur complement B + Σ c_a c_aᵀ/(x-a) is nilpotent for all x (Theorem 3). Proved in Part I. The program counts S exactly over F_5 for n = 2, 3, 4 and over F_13 for n = 2. The counts fit the dimensions 3, 6, 14. They use a residue criterion for nilpotency, which is proved as Lemma 10 and also compared with the definition on 240 points.
2. **Euler characteristic bound.** Each component of S has dimension at most n(n-1)/2 + N r₊ + 2 deg W₁ - deg k₁ - κ (formula (8)), and this is at most n(n-1)/2 + n²/2. The program checks the bookkeeping on all Jordan types with n ≤ 12 and random degrees, and compares five families with nonconstant filtration with a computed tangent rank. It also tests the residue rank bound of Section 5(c) for all Jordan types with 2 ≤ n ≤ 8.
3. **Lattice families.** Self-dual lattices of weight type m that are stable under s·diag(a_j) exist and have complex dimension at least N₁(m) (Lemmas 8 and 9). The program checks the Toeplitz solution in exact arithmetic and the dimension by exact ranks for ten types.
4. **Real models.** Each complex dimension of lattices gives two real dimensions of mixings C with the same D_H (Lemmas 6 and 7). The program builds such C for n = 4, 5, 6 in floating point. The directions built from lattices have real ranks 2, 4, 6 and 4. These are ranks of the constructed directions, so they are lower bounds, not the dimension of the whole fibre. The kernel of the Jacobian of C -> D_H at the same points is larger (4, 10, 14 and 6), so a Jacobian test cannot give the dimension.
5. **Explicit lower bound and the limit.** d_n ≥ n²/2 - (2√2/3) n^(3/2) - 10 n (Theorem 2). With claim 1 the limit is 1/2. The program checks the inequality for the chosen weights for all n ≤ 3000.

The theorems rest on the written proof. A PASS line covers only what the program computes. The checks of claim 4 use floating point and are not part of the proof.

## Reproduce

    python3 -I verify.py

It needs numpy and takes about half a minute on one core. The output is stored in `check_output.txt`. Each claim includes a control with wrong input that must fail.
`src/count4.c` counts S for n = 4 over F_p (`count4 p part nparts`). `runs/count_n4_p7.log` has the count for p = 7, about 2.29·7¹⁴. `src/count.c` does n = 2, 3 from the definition.

## Earlier work and what is new

- The problem, the reduction to D_H, the bounds n²/2 - O(n^(3/2)) ≤ d_n ≤ (n-1)² and the global lattice construction are due to the proposers (X. Zhang and Z. Cui, note pinned in the proposal, offered for review). Their upper bound n(n-1)/2 holds for one special sequence of data only.
- New: the upper bound n²/2 for all data. It is smaller than (n-1)² for n ≥ 4. Also new are the explicit constant in the lower bound and a shorter local count (n lines through a point, a Toeplitz solution, Krull's theorem).
- Related: Hameister's thesis (Chicago, 2024) and arXiv 2407.00961 on Hitchin fibrations for symmetric pairs. The results of the thesis are restricted to the regular locus and to curves of genus at least 2. No bound for a nilpotent fibre was found there.
- Closest method: Su, Wang and Wen, arXiv 1906.04475, Section 6, the dimension of the parabolic global nilpotent cone for GL_r. The case of symmetric matrices is not covered there. The two terms of the complex are then not dual, and the degree estimates of Section 5 of `proof.md` replace the duality.

## Open

The exact value of d_n, and the true order of n²/2 - d_n. For even n the nilpotent fibre S has dimension exactly n(n-1)/2 + n²/2, so this method alone cannot improve the upper bound.

## Status of the checking

The proof was written in one session, then read once line by line in a separate review pass, which found no gap and recomputed the counts with other code. No specialist has refereed it. The steps that deserve an outside look first are Lemma 5 (tangent space into H¹) and Section 5(c) (the degree of gr¹).
