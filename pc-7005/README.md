# The soft-limit bootstrap of the de Sitter chain symbol is unique for every n

**Answer to the question: yes.** For every n >= 2 the space of weight-n words with (i) integrability, (ii) the first-entry condition, (iii) reversal
invariance and (iv) vanishing in each limit Y_i -> 0 is one-dimensional. Condition (iii) is not needed. Compatibility of neighbouring letters and
absence of the letters -2Y_i/X follow and need not be imposed. The full proof is in `proof.md`.

## Claims

1. Upper bound. For every n >= 2 the space given by (i), (ii), (iv) has dimension at most 1. A solution is fixed by its coefficient at the word
   (z_1-z_0)(z_3-z_2)...(z_{2n-1}-z_{2n-2}).
2. For every weight w < n the space given by (i), (ii), (iv) is zero.
3. Existence (the fact was already public, the proof here is self-contained). An explicit recursive element F_n with integer coefficients satisfies (i), (ii), (iv) and has coefficient 1 at that word.
   So the dimension is exactly 1. The symbol of the physical function is (-1)^{n-1} F_n, by a sign-by-sign match with the recursion (4.2) of arXiv:2605.06542.
4. Reversal invariance, compatibility of all neighbouring letters and absence of the letters -2Y_i/X hold for every solution.
5. Independent linear algebra on words reproduces the published dimensions 5, 3, 1 (n = 2), 102, 54, 1 (n = 3) and 2736, 1385, 1 (n = 4), and gives 1 also without reversal.

Claims 1 to 4 are proved for all n in `proof.md`. The program checks them exactly for small n (ranges are printed) and checks the local identities used for all n.
The computer checks are finite. The statement for all n rests on the written proof.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, a few seconds, one core). The output is in `check_output.txt`. The program

- writes each word of weight n as an integer multiple of the path word plus an explicit list of elements that every solution kills, and checks this identity
  exactly in the free algebra (all words for n = 2, 3, random words for n = 4, 5, 6),
- checks F_n for n = 2 to 5 in exact integer arithmetic,
- compares F_n with the recursion for the physical symbol for n = 2 to 5,
- solves the linear system on words for n = 2, 3 with one program and for n = 2, 3, 4 with a second one, both without using the proof,
- runs negative controls (damaged certificates, a flipped sign, a wrong recursion, one soft limit removed), which must fail.

Longer runs, already done: `runs/full4.log` has the certificates for all 614656 words at n = 4 (`python3 -I verify.py full4 PART PARTS`).
`runs/element6.log` has the exact check of F_6 (1025536 words, `python3 -I verify.py element 6`).
`runs/words_n5.log` has the linear algebra on words at n = 5 (94229, 47246, 1, and 1 without reversal, `python3 -I verify.py words 5`). `runs/words_n234.log` has the same for n = 2, 3, 4.
`runs/dual_n234.log` has the dimensions for n = 2, 3, 4 from a third program in the dual picture, `src/dual.cpp` (`g++ -O2`, usage `dual n maxweight`).

## Earlier work and what is new

- arXiv:2603.08670 (Section 3.5, Table 1) found dimension 1 by computer for n = 2, 3, 4 and left all n open.
- arXiv:2605.06542 (Section 5.3) is the closest earlier uniqueness statement. It assumes a specific last-entry recursion in addition to the soft limits. It also gives the physical function for all n,
  so existence was already public. It is not claimed as new. The existence proof here is self-contained.
- New: the upper bound for all n from (i), (ii), (iv) alone, the vanishing in lower weight, and the fact that reversal is not needed.

## What stays open

Nothing in the stated question. Loop graphs and general trees are not treated.
