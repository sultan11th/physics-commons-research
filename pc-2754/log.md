# Log (UTC)

- 2026-12-25 07:49. Read the problem entry. The public issue search lists no earlier result.
- 2026-12-25 07:50. Read the source paper, the delay time and eigenfunction relation, and ran four literature searches. No answer found.
- 2026-12-25 07:51. Simulated Jmax = 1 and 2 over seven couplings. The scale-mixture law fits at small and moderate coupling, the rescaled form does not. The
  uncorrected law fails at Omega = 4 for small blocks (error falls like 1/N0).
- 2026-12-25 07:52. Put the measured local density into the law. Agreement at noise level in all seven cases. One guessed arXiv id was an
  unrelated paper and was discarded.
- 2026-12-25 07:53. Tested the rank-one lemma at finite K. Passed numerically. It is not proved yet.
- 2026-12-25 07:54. Wrote the plan. Decision: attempt.
- 2026-12-25 17:46. Prior-work search, thirteen queries. The exact law follows from Eq. (61) of cond-mat/0411576 once the block weight is inserted (algebra checked numerically with a toy weight law). No source found that applies it to coupled blocks or answers the rescaling question. One thesis could not be opened (403).
- 2026-12-25 17:46. Start of the main session. Public issue search: no issue on this problem.
- 2026-12-25 18:00. Read the fixed-energy universality theorem of Landon, Sosoe and Yau and the decimation theorem of Forrester and Rains. Found a complete route for the finite-x lemma: exact density of the channel vector in the shifted basis, universality for the rank-one shifted block, and a cutoff estimate that is uniform in the block size.
- 2026-12-25 18:06. Started the simulation sweep (Jmax = 1, 2, 3, coupling 0.05 to 6, several block sizes).
- 2026-12-25 18:11. Wrote the proof: limit law, exact intensity formula and bound for the block weights, simplicity of the limit levels, tail, weak and strong coupling limits.
- 2026-12-25 18:12. First run of the checker. Two subtests of claim 1 failed (independence of the phase at n = 20 and 40, rank correlation about +0.045). Started a test of this correlation against block size.
- 2026-12-25 18:14. Three more literature searches. No source answers the question.
- 2026-12-25 18:18. Sweep finished, limit values extrapolated in the inverse block size.
- 2026-12-25 18:19. The failed subtests are a finite-size effect: the correlation is 0.126, 0.061, 0.033, 0.015 at n = 10, 20, 40, 80 (Omega = 1), so it falls like 1/n. The checker now tests this decay and the extrapolated value instead of one fixed size. The phase uses kappa -> f kappa at finite size.
- 2026-12-25 18:20. Checker passes all claims in about 30 seconds.
- 2026-12-25 18:22. Strong-coupling runs (coupling 2, 3, 4, n up to 240): Omega^2 times the relative variance of the weight extrapolates to 0.29 to 0.30, compatible with the formal value 0.304.
- 2026-12-25 18:22. Read the full proof again. One gap found in the weak-coupling limit: convergence off the real axis alone did not give convergence of the derivative at a fixed real energy. Closed by proving the convergence jointly with the level process of all blocks. No other error found.
- 2026-12-25 18:22. Two more literature searches (general theorem, personal pages and Zenodo). Nothing answers the question. Checker run again, all claims pass. Public issue search: no submission on this problem.
- 2026-12-25 18:37. A report on the submission arrived. It lists eight minor points and no fatal one. Public issue search: no submission on this problem.
- 2026-12-25 18:39. Point on the digits of T: the linear extrapolation in 1/n is rejected by the data. Started runs at additional block sizes (`src/extra.sh`), finished 18:44. The table now uses a quadratic fit, with errors that include the change under a cubic fit. T changed by up to 6 percent (Jmax = 3, Omega = 0.3: 280 became 298). Delta changed by at most 0.0008.
- 2026-12-25 18:43. Proof extended: citations for all facts used, the uniform use of the universality theorem, full proofs of Lemma 6, Proposition 7, Corollary 10(b) and Lemma 11, the order of limits in the tail statement.
- 2026-12-25 18:43. While doing this a gap was found that the report did not list: the proof used without proof that the limit process has at least one level. Statement (C) in Section 2 now proves it.
- 2026-12-25 18:46. Checker: variance factor tolerance 4 percent instead of 12, at two shifts and with more samples. New checks of the distance to the pure limit law. Clear labels in claim 3. All claims pass. Headline and README now say "in the limit of large blocks".
- 2026-12-25 18:46. Window dependence of T measured (`src/window.py`): 1.06, 0.25, 0.12 percent at n = 20, 40, 80. Public issue search again: no submission on this problem. Deliverables final.
