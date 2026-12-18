# PC-90263: Fibonacci braid words with TOTAL_LEN 974 at eps <= 1e-8 and 1708 at eps <= 1e-10

## Result

I give reduced braid words for all 8 targets of the problem at both tiers. They are certified by exact Z[omega] arithmetic and interval bounds.

- eps <= 1e-8: TOTAL_LEN 974 and MAX_LEN 144. The best public set is issue 2715 with 1486 and 250. The proposer's L2 set has 1849 and 317.
- eps <= 1e-10: TOTAL_LEN 1708 and MAX_LEN 278. The best public set is issue 2715 with 1853 and 305. The proposer's L3 set has 2354 and 396.
- Per word, 12 of the 16 words are strictly shorter than every public word for their target and tier. These are the five general targets at both tiers and T at both tiers.
- 4 of the 16 words are not shorter than issue 2715: X at 1e-8 (111 against 110), Rz_pi_3 at 1e-8 (94 against 93), X at 1e-10 (144 against 144, a tie) and Rz_pi_3 at 1e-10 (112 against 110). All 16 are shorter than the proposer's words.
- Issue 2715 is independent concurrent work. It was posted at 2026-12-18T05:17:54Z, while this result was being checked. I used only its published lengths, for comparison.

| Target | 1e-8 (this) | 1e-8 proposer | 1e-8 issue 2715 | 1e-10 (this) | 1e-10 proposer (L3) | 1e-10 issue 2715 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| H | **144** | 306 | 229 | **266** | 392 | 301 |
| T | **90** | 101 | 91 | **113** | 124 | 116 |
| X | 111 | 118 | **110** | 144 (tie) | 154 | 144 (tie) |
| Rz_pi_3 | 94 | 98 (L1) | **93** | 112 | 114 | **110** |
| R_phi | **139** | 288 | 233 | **270** | 388 | 290 |
| Ry_pi_4 | **140** | 317 | 241 | **278** | 396 | 290 |
| H_T | **127** | 308 | 239 | **269** | 396 | 305 |
| U_euler | **129** | 304 (L1) | 250 | **256** | 390 | 297 |
| TOTAL | **974** | 1849 (L2) | 1486 | **1708** | 2354 | 1853 |
| MAX | **144** | 317 (L2) | 250 | **278** | 396 | 305 |

Bold marks the shortest length in each row, per tier. Against issue 2715, the general targets are 37 to 49 percent shorter at 1e-8 and 4 to 14 percent shorter at 1e-10. The totals are about 34 percent and about 7 percent shorter.

The largest certified errors are eps_upper = 8.171068e-09 at the 1e-8 tier and 9.425743e-11 at the 1e-10 tier. Per-word values are in check_output.txt. All printed eps values are upper bounds rounded upward to 7 significant digits. The pass or fail decision compares the exact rational upper end of the interval with the tolerance.

These lengths are the best found in a search. They are upper bounds on L*_i, not optimal values.

## Claims (all checked by verify.py)

1. The five general targets H, R_phi, Ry_pi_4, H_T, U_euler have certified words at eps <= 1e-8 of lengths 144, 139, 140, 127, 129. Each is strictly below the best public length (229, 233, 241, 239, 250, all from issue 2715).
2. All 8 words at eps <= 1e-8 are certified together, with TOTAL_LEN 974 < 1486 and MAX_LEN 144 < 250 (best public set, issue 2715).
3. The single-rotation words are certified: T, X, Rz_pi_3 = 90, 111, 94 at 1e-8 and 113, 144, 112 at 1e-10. All 6 are strictly below the proposer's lengths. Exactly two of them, T at 1e-8 (90 < 91) and T at 1e-10 (113 < 116), are strictly below every public word. The checker computes this set and prints the other four with their numbers.
4. All 8 words at eps <= 1e-10 are certified. The five general targets (266, 270, 278, 269, 256) are strictly below the best public lengths (301, 290, 290, 305, 297, issue 2715). TOTAL_LEN 1708 < 1853 and MAX_LEN 278 < 305.
5. Negative controls are rejected: a truncated word, a word checked against the wrong target, an unreduced word, the empty word, the T word at the tighter tolerance 4.8e-9, and the X word at 1e-8 tested as shorter than issue 2715.

## How the words were found

- **General targets at 1e-8.**
  - Form: U = g Rz(alpha) C. Here g is one of 7 words of length at most 2, and C = A B is an exact braid of length about 52 to 57.
  - The pair (A, B) comes from a meet-in-the-middle search on Bloch-sphere points, with A of length <= 29 and B of length <= 28. The condition is A^{-1} z = B U^{-1} g z, within an angle of 2.7e-8.
  - Only one rotation Rz(alpha) then has to be synthesized. The proposer's route synthesizes three rotations (Rz F Rz F Rz).
- **General targets at 1e-10.**
  - Form: U = Rz(a) C1 Rz(b) C2. The search matches |(C1)_00| to |(U C2^{-1})_00| within 4e-11, with C1 of length <= 28 and C2 of length <= 14.
  - Two rotations are synthesized instead of three.
- **Rotations.** My own implementation of the KBS number-theoretic synthesis (arXiv:1310.4150) handles the rotations: an integer LLL candidate search, a prime-norm filter, an LLL norm-equation solver, and greedy or beam exact synthesis. It runs in one step for T and Rz_pi_3, and in the anti-diagonal form for X.
- **Single-rotation targets, second pass.** After the second review I ran a wider candidate search (src/single_search.py, many lattice weights and box sizes, beams 1, 8 and 32). Then I applied error-preserving target symmetries (src/sym.py, Lemma 5 of proof.md: reversal, conjugation by s1^m for diagonal targets, s1^m W s1^m and inversion for X) and the exact peephole. This gave T 90 and 113, X 111 and 144, and Rz_pi_3 94 at 1e-8.
- **Peephole.** A final exact peephole replaces any window of up to 22 (later 26) letters by the shortest word for the same PSU(2) element, from a table of all elements of length <= 12 (later 14).

## Reproduce

Run this from inside this folder (the submission folder, which holds verify.py):

```
python3 -I verify.py        # prints CLAIM 1..5 and exits 0, runs in under a second
```

- Inputs to the check are `words.json` (the 16 words) and `runs/targets_pinned.json`. The second file is the problem's pinned 50-digit targets, used only as a cross-check against the closed forms.
- `submission_eps1e-8.json` and `submission_eps1e-10.json` hold the same words in the input format of the problem's `check.py`. For the 1e-10 file use `--eps 1e-10`. I did not run the problem's own checker (folder rule). Instead, my checker also passes at its 80-digit setting.

Search code is in `src/`. It is not needed for the check.
- `mitm.c` is the first depth-28 run. `mitm3.c` is the depth-29 run plus the 1-D search.
- `combine.py` and `combine2.py` assemble the words. `kbs.py` does the rotation synthesis, `peep.py` and `repeep.py` the peephole, and `fib.py` the exact arithmetic.
- `sym.py`, `single_search.py`, `single_final.py`, `single_best.py` and `merge_single.py` are the second pass on T, X, Rz_pi_3 (results in `runs/single/`).
- `same_element.py` tests exactly whether a word equals a proposer word as a PSU(2) element (output in `runs/same_element.txt`, it needs the pinned repo).
- Raw matches and logs are in `runs/`. The word set before the second review is in `runs/words_before_review2.json`.

## What stays open

- The exact minimal lengths L*_i, at both tiers. No lower bound is given here.
- X and Rz_pi_3 at both tiers: issue 2715 has shorter or equal words (110 against 111, 93 against 94, 144 against 144, 110 against 112). My wider KBS search saturated at these lengths. For X at 1e-10 the anti-diagonal candidate search found no new candidate up to the largest lattice weight tried.
- The two meet-in-the-middle forms are limited by the number of distinct products. Only about 6 to 20 distinct geometric matches per target were found at 1e-8, so larger searches would likely shorten the general words further.
- Relation to the proposer's words, tested exactly (src/same_element.py, runs/same_element.txt): none of the 16 current words is the same PSU(2) element as any proposer word (baseline, L1, L2, L3). The earlier X word at 1e-8 (116), which was the proposer's element, has been replaced. X at 1e-10 (144) is a symmetry image (Lemma 5) of my earlier 146-letter word. That word's error agrees with the proposer's L3 X word to at least 20 digits. I did not analyse why, so the X saving at 1e-10 should not be read as a better approximation.

## Closest earlier result

- Issue 2715 (independent, concurrent): TOTAL_LEN 1486 and 1853, MAX_LEN 250 and 305. Its general-target words have lengths 229 to 250 at 1e-8 and 290 to 305 at 1e-10. It is shorter than this result for X and Rz_pi_3.
- The proposer's pinned submissions (challenger_l1, challenger_l2, challenger_l3): 3-rotation KBS words of lengths 288 to 317 at 1e-8 and 388 to 396 at 1e-10 for the general targets.
- The KBS paper (arXiv:1310.4150) reports mean costs of about 131 gates per single rotation at 1e-8 and uses the 3-rotation reduction (Lemma 2) for general unitaries.
- New here: certified general-target words that need one rotation (1e-8) or two rotations (1e-10), found by meet-in-the-middle over exact braids. They give TOTAL_LEN 974 and 1708 and MAX_LEN 144 and 278, below every public set, and T words of 90 and 113, below every public word.
