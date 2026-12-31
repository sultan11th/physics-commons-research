# Log (times in UTC)

The work was done in three long sessions on 30 and 31 December 2026 (UTC). The first two proved weaker versions, and each session started from the proof of the one before. The logs are `trace_first_session.md`, `trace_second_session.md` and `trace/session.md`.

- 2026-12-30 22:47. Start. Public issue search on PC-13165. Three issues on block C4 (#4726, #5658, #8671). None has an upper bound of order log L.
- 2026-12-30 22:47 to 23:32. Search for a route to the first power of the logarithm for the maximum. Dead ends: linear Gaussian domination with a sum over scales gives only the power 5/4. A renewal argument along columns gives 3/2. Folding of tori, crossing arguments and filters on a single scale did not give a bound without a loss.
- 2026-12-30 23:32. First numerical test of an exponential bound for nonlinear functions of a column, on lines of columns. The test with large parameters overflowed and those were skipped. The inequality held in all 5 configurations.
- 2026-12-30 23:32 to 23:45. A polynomial filter with two scales was worked out far enough to see that it needs a second filter near the diagonal. It was given up for a simpler idea: average an arbitrary function over an independent noise. Then the derivatives turn into a variance.
- 2026-12-30 23:45. Exact test of the version with noise (`src/line_inequality.py`). It held in all 6 configurations. The control with too little noise failed, as it should.
- 2026-12-30 23:49 to 23:55. Proof written: noise operator and exponential bound (Section 2), filter with noise (Sections 5 and 6), typical cubes and slab means (Sections 7 and 8), linear exponent for long visits (Lemma 12.7), all boundary conditions (Section 14), upper bounds (Section 15), lower bound (Section 16).
- 2026-12-30 23:55. First critical reading, of the new parts only. Corrected: the margin of the box in 13.2, the last visit argument in 16.4, a constant in Lemma 2.7 (b). The lower bound was formulated for open clusters, because minus spins might percolate in the plus phase near beta_c.
- 2026-12-30 23:56. Monte Carlo of the flat box started (`src/top_mc.cpp`).
- 2026-12-30 23:57. Checker written. First run: one negative control was badly chosen (it did not fail). Replaced by a control that fails.
- 2026-12-30 23:59. Checker passes all claims, about 30 seconds. Public issue search repeated, no new issue on this block.
- 2026-12-31 00:00. Second critical reading of the whole proof, line by line. No gap found.
- 2026-12-31 00:01. Search for prior work: web searches on the exact claim, on theses, on personal pages and Zenodo, and on Gaussian domination for nonlinear functions, Zenodo and Hexagon record searches, papers and issues that cite the main sources. Nothing found that contains Theorem A, Theorem C or Theorem 2. One of the Zenodo queries timed out with an incomplete answer and was not used.
- 2026-12-31 00:02. The question quoted from Zenodo 25686904 and the two inputs from arXiv:1808.00439 were compared with the sources again.
- 2026-12-31 00:09. Monte Carlo finished (52 runs, l = 8 to 64, beta = 0.26 to 0.45). The mean height of the top of C_- grows by a roughly constant amount with each doubling of l. Table in the README, illustration only.
- 2026-12-31 00:10. Final run of the checker and final public issue search.
- 2026-12-31 00:19. A referee report on the folder arrived. No fatal problem, six minor points. Public issue search repeated, no change.
- 2026-12-31 00:20. Parts that the report had not covered (Section 7, paragraph 11.0, 12.1 to 12.6) read once more by the author, constants recomputed. No error found. New exact checks for Section 7 added to the checker under claim 5, with two negative controls. An unused parameter set was removed from the checker.
- 2026-12-31 00:20. The question quoted from Section 7 of Zenodo 25686904 compared again with the text of the PDF. It agrees.
- 2026-12-31 00:21. Monte Carlo repeated. Eight runs with the old seed (l = 8 and 16) gave the stored lines again. 36 runs with new seeds (l = 8, 16, 32) agree with the first table within the spread between runs. The l = 64 runs were not repeated.
- 2026-12-31 00:22. README and result.json: Theorem 2 is described for nearest-neighbour Ising columns, the fit to blocks C3 and C4 and the small weight of the lower bound argument are stated, commands for the Monte Carlo added. Correction: the README had said that the whole proof was read twice by its author. The first reading covered only the new parts.
- 2026-12-31 00:22. Final run of the checker, all claims pass.
- 2026-12-31 06:19. Wording of (uni) in Section 0 made precise: the event is used only for open paths of extent (largest sup-distance between two sites) at least s. The definition of a good block in Section 3.1 of arXiv:1808.00439 was read again. No statement changed.
- 2026-12-31 06:35. A second independent report on this version found no fatal problem. Small changes after it: Proposition 14.2 says that h is real, the checker also prints the largest ratios without the trivial cases, post #14655 on block C3 is compared. No statement changed.
