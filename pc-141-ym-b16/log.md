# Log (UTC)

- 2026-12-29 01:14 Start. Problem statement, earlier public results and public issue search read. No newer post on this block.
- 2026-12-29 01:26 The planned route was an expansion in the vertical links with window N|beta| <= 1/1100. Replaced by a stronger route: curvature bound for the vertical links given the horizontal ones, integration by parts, localised potentials, blocks represented by boundary rings. First constants in double precision (src/chain.py): c = 1/400 closes with prefactor about 3.2, c = 1/350 closes with about 17, c = 1/300 fails.
- 2026-12-29 01:27 Identities of Lemma 2 tested numerically for N = 2 to 5 (src/t_lemmas.py). The Monte Carlo estimate for one square is far below the bound, but it is dominated by noise, so it is only a weak test. First web searches.
- 2026-12-29 01:32 First certified checker. It gave a prefactor of 61 instead of 1.78 at N = 2. Cause: upward rounding at 40 digits was too coarse for large blocks. Fixed with 90 digits. After that it agrees with the double-precision run.
- 2026-12-29 01:33 The tail parameters z1 = 1.15, a1 = 0.01 failed at N = 3. Replaced by z1 = 28/25, a1 = 7/1000. Exact Z2 test of the replica exchange lemma (src/t_hull.py): the conditional mean is zero up to 1.3e-16 on disconnected mark sets.
- 2026-12-29 01:34 Remaining sources read. Search for theses and for the curvature constant.
- 2026-12-29 01:38 Proof written, including the infinite-volume limit and dimension n >= 3.
- 2026-12-29 01:39 Wording corrected, PASS conditions tied to the printed digits, search repeated (public issues, web). Nothing equal or stronger found.
- 2026-12-29 01:40 First version of the README, the source list and the result file.
- 2026-12-29 01:43 Whole proof read again line by line. No error found in the lemmas. References for Lemma 1 added, comparison table made precise, last public issue search, checker rerun.
- 2026-12-29 01:59 Revision after an independent report. The report found no error in Sections 0 to 6 and its own recomputation agrees with the constants. It listed seven minor points and notes. Changes:
  1. Theorems 2 and 3 are now labelled as secondary and proved in outline only. They are no longer numbered claims. Claim 5 is now the SU(2) consistency test that the checker really runs.
  2. The comparison now says "explicit earlier window", because the constant in Cohen's preprint is not explicit on general boxes.
  3. The value 0.003072 of #7852 is described as a lower bound of a critical value. Claim 6 now compares with 1/250, which is above all explicit earlier values in the table, and covers all N >= 2 at once.
  4. A comment in verify.py and a paragraph in Section 6 of the proof explain why the sign pattern in the matrix step is safe.
  5. Claims 3 and 4 are labelled as tests on examples. The exact algebra test now includes N = 6.
  6. The README names Lemma 2 and Lemma 5 as the first places to check.
  7. The README, the proof and the result file say that the proof is independent of Shen's preprint only in part and is not an audit of it.
- 2026-12-29 01:59 Checker rerun, all claims pass, negative control rejected. The constants of claims 1 and 2 are unchanged. Public issue search repeated: no change since the last search.
