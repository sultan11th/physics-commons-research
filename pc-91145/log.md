# Log

- 2026-12-27 07:29 UTC. Started. Read the problem entry and the proposal thread. No earlier answers are listed.
- 2026-12-27 07:35 UTC (finish time of the numerical probes). Equal margins, unequal margins and the polar fold were scanned at d = 0.1, 0.07, 0.05 and 0.035. No counterexample was found. These are floating point scans on finite grids and prove nothing.
- 2026-12-27 07:36 UTC. Wrote the plan. The remaining work is a proof near the poles.
- 2026-12-27 09:38 UTC. Prior-work search finished. The constant, the lower bound and the case of margins away from the poles are in the proposers' note. No source was found for the upper bound with margins tending to a pole. Several theses could not be opened.
- 2026-12-27 09:38 UTC. Public issue search: no issue names this problem. Read the note of Zhang and Cui in full except its scripts.
- 2026-12-27 09:44 UTC. Found the route for the general case: Riccati variable for the continuum, a Stieltjes integral for the Legendre polynomials, one summation by parts for all tails, and an oddness argument for nearly equal margins.
- 2026-12-27 09:46 UTC. Tested the lemmas numerically at d = 0.1, 0.07, 0.05 and 0.035. The constants stay bounded.
- 2026-12-27 09:49 UTC. The check of claim 1 failed. Several changes of the test did not help. The cause was a programming error (N passed instead of the degree 2N), found at 09:51 UTC and fixed. A leading order phase model predicts a pair at d = 0.07, N = 50 that the exact model does not have. It is reported for information only.
- 2026-12-27 09:52 UTC. Tail bounds tested for up to three derivatives. Independent random test: 144 cases, one stable equilibrium in each.
- 2026-12-27 09:53 UTC. Repeated the prior-work search (four web searches, citing papers, the proposers' repository, the public issues). Nothing new found. The citation service failed for arXiv 2101.01707.
- 2026-12-27 09:58 UTC. Wrote the full proof, reread it line by line, ran the full checker, wrote the deliverables.
- 2026-12-27 10:16 UTC. Revision after an internal review that found no gap. Proof: more detail in Lemma 3 (induction for the derivatives), Lemma 8(b) (cost of a derivative) and Lemma 8(d) (splitting of the sum), and new remarks on how d_0 depends on kappa. README: the finite d values that exceed the limit constant are now in a table near the top. The note of Zhang and Cui is named under earlier work in the result file. Checker: Lemma 9 is compared with its stated error bound, and the cases with kappa near 0.02 are printed. A ratio of 0.12 in the first run of that comparison came from the grid of the reference curve. It fell to 0.005 on a finer grid, which is now used. The full checker passes. Public issue search: still no issue on this problem.
