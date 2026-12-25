# The projective and d-outcome thresholds differ in every dimension d >= 4

**Question.** For a Weyl-Heisenberg covariant measurement with seed F in dimension d, must the best depolarizing threshold for projective simulation (t_proj) equal the best threshold for simulation by measurements with at most d outcomes (t_d), for every seed in every dimension?

**Answer: no.** The conjecture of arXiv:1609.06139 (Supplement, after Eq. (70)) fails in every dimension d >= 4.

The two main results are the exact d = 4 seed and one uniform proof for all d >= 5.

- d = 4: F = P_V/8 with V = span{|0>+(1+i)|2>, |1>+(1+i)|3>} has t_4 = 1 and t_proj <= 249/250.
- d >= 5: an explicit rank-2 seed F = G G^dag/d^2 (formula in `proof.md`, Theorem 2) has t_d = 1 and t_proj <= 1 - 1/(10^10 d(d-2)).

Lower dimensions: d = 2 is elementary (the thresholds coincide). For d = 3, arXiv:1609.06139 reports equality of the two thresholds for every qutrit covariant measurement in one sentence, without proof, in a part of the Supplement on exploratory numerical studies. We do not prove or check it, and nothing above depends on it. If it holds, d = 4 is the smallest dimension where the conjecture fails.

## Claims

1. The d = 4 seed is a uniform mixture of 16 four-outcome measurements, so t_4 = 1. (Exact integers.)
2. For that seed t_proj <= 249/250. (Exact dual certificates in `d4_certificate.json` for all 1820 sets of four labels, plus the argument in Section 3 of the proof.)
3. For every d >= 5 the seed of Theorem 2 is a mixture of d measurements with d outcomes, so t_d = 1. (Proved, float test for d = 5..12.)
4. The entries of the first-order overlap matrix used in the exclusion have moduli [[1,c],[4,1]] with c = 1, 1/sqrt 2, 1/2 for d = 5, d = 6, d >= 7. (Proved, recomputed with exact phases for d = 5..40.)
5. All numerical inequalities of the exclusion proof hold for every d >= 5, so t_proj <= 1 - 1/(10^10 d(d-2)). (Exact fractions.)
6. Local searches over orthonormal bases with free labels never beat the proved bounds. (Float test for d = 4..8, supporting evidence only.)

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy, takes about 5 seconds, and exits 0 only if all claims pass. Its output is in `check_output.txt`. The proof is in `proof.md`. The certificate is built by `src/make_cert.py`. The checker does not rerun that computation.

`src/seesaw.py`, `src/d4_dual_explore.py` and `src/test_random.py` are exploration and test programs. Their logs are in `runs/`.

## Closest earlier results

- Lemma 10 of arXiv:1609.06139: non-projective d-outcome measurements for d > 3, not covariant.
- Zenodo 10.5281/zenodo.24744541, release v1.1.0, file `paper/manuscript.md`, Theorem 2, part 1 (lines 102 to 107, an unreviewed manuscript): threshold at most sqrt(3)/2 for (qubit tetrahedron) tensor I_m. For d = 2m, m odd, m >= 3, this gives a covariant counterexample in a few lines (Section 6 of the proof), with a larger gap than ours. It does not cover d = 4, odd d, or d divisible by 4.

New: d = 4, all odd d >= 5, all d divisible by 4, and one uniform construction for all d >= 5.

## What stays open

The exact projective thresholds of these seeds and the largest gap in each dimension. Our upper bounds are explicit but far from sharp. A proof of the reported equality in d = 3 is also open as far as we know.
