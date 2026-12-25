# Log (UTC)

- 2026-12-24 22:52 Read the problem entry and the public issue search. No earlier solution.
- 2026-12-24 22:53 to 22:56 Opened the source papers. Derived the dual form of the criterion. The first optimiser failed its isotropic check at p = 0.3 (gave 0.75, exact value 1.2). Its results are discarded.
- 2026-12-24 22:58 Corrected optimiser passes the checks. Search over absolutely PPT states: best ratio 0.7272 (3x3) and 0.559 (3x4). A violation needs more than 1.
- 2026-12-24 23:00 Search on the larger purity ball: 0.806 (3x3), 0.849 (3x4), 0.961 (4x4). The polytope from only two head-tail inequalities is too weak for the proof chain when m >= 4.
- 2026-12-24 23:02 All head-tail inequalities together look sufficient for m >= 4 with maximally mixed marginals (numerical local maxima). Two more literature searches, nothing on this question.
- 2026-12-24 23:04 Uneven dimensions 3x5, 3x6, 3x9: best ratios 0.492, 0.484, 0.387. No violation.

- 2026-12-25 12:28 Prior-work search. The full criterion on absolutely PPT states is still open in all sources found. Public already: the trace-norm version for all dimensions (truth-mines pull request 489) and a claimed proof that absolutely PPT equals absolutely separable for 3x3, which would settle 3x3. Neither was verified here. Public issue search: none.
- 2026-12-25 12:28 to 12:54 (times of single steps not recorded) Main work of the second session, in this order.
  Structure lemmas for one operator family (Gram matrix bound, Haar moments, third moment) and the spectral criterion (Prop. 2).
  Dead end: the first ray enumeration clipped negative values and gave false passes. Discarded and replaced.
  Dead end: the polytope from G_2 and G_m alone is too weak for several pairs, for example (4,4). Other inequalities were added.
  Dead end: the purity bound alone is too weak in small dimensions. The spike lemma (Lemma 4) and splitting closed (3,3) to (5,5).
  Dead end: ray lists for more than three inequalities were incomplete in the C++ program. The checker uses double description with an exact rank test.
  Analytic range (Prop. 7) proved, 152 pairs remain. All of them pass.
- 2026-12-25 12:54 Public issue search: 0 issues. Prior-work search repeated (web, GitHub, Zenodo, arXiv listing): no proof or counterexample for the full criterion.
- 2026-12-25 before 13:00 Checker finished, all six claims pass in 30 s. One loose step in the two-qutrit proof was replaced by the exact case distinction A/B.
- 2026-12-25 13:00 The independent search for a violation failed its own control: it stayed positive on isotropic states that violate the criterion. Its results were discarded.
  Cause: the objective is not smooth and the optimiser stalled after about 12 steps (function value and gradient were correct). More iterations and other starts did not help.
- 2026-12-25 13:01 Search rewritten with a smoothed objective and an exact final value. Controls: violation found in 12 of 12 (3x3) and 8 of 12 (4x4) runs.
  Six spectra that satisfy the inequalities G_k: 72 runs, no violation, smallest normalised value 0.0701. Only this version is kept.
- 2026-12-25 13:02 Final public issue search (0 issues) and final prior-work search (GitHub, Zenodo, two web searches). Nothing on the full criterion. One pull request updated today concerns symmetric extensions of Werner states.
- 2026-12-25 13:03 Checker rerun after the write-up of the proof: all pass. README, sources and result file written.
- 2026-12-25 13:17 Revision after an independent referee report (no fatal problem, eight minor points). All eight are fixed.
  The propositions are now numbered 1 to 4. The entries above use the old numbers: old 2, 3, 7, 8 are now 1, 2, 3, 4.
  Slip corrected in the proof of Proposition 3, step 3: the bound m(1-s) is stated for R(M') and then passed to R(m).
  The checker prints the proved margin of Proposition 2 (0.0002) and calls 0.0032 a value on a coarse grid. The control for isotropic states is described as a test at 0.01 above and below p = 1/(m+1).
  The line for claim 1 says that it is a conjunction. The README names the two-qutrit separability claim and what it would imply. The sources are split into used and search only.
  Addition: for the 124 pairs computed in floating point the 20 closest spectra per pair are recomputed with fractions (agreement within 1e-15). The table has a new column with exact values.
  Dead end: the first scripted edit damaged the checker (a syntax error). It was restored from a copy and edited again. The old columns of the table are unchanged.
  Checker rerun: all six claims pass in 30 s. Public issue search: 0 issues.
