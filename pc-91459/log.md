# Log

Times are UTC. The entries before 01:15 were written in batches at the end of a work step, so several shared one time stamp. They are now given as the interval of the step, or as the time of the file they produced.

- 2026-12-29 23:59 to 2026-12-30 00:04. Read the problem entry, the proposal thread and the public issue search. No earlier answer found.
- 2026-12-29 23:59 to 2026-12-30 00:04. Read parts of the proposer's note. It gives a two-sided error o(K^(-1/2)) and only an upper bound at the scale K^(-2/3).
- 2026-12-29 23:59 to 2026-12-30 00:04. Reduced the endpoint constant to a renormalised quarter-plane problem on paper. Estimates are not written yet.
- 2026-12-29 23:59 to 2026-12-30 00:04. First numerical run. The tail integral was wrong because of discretisation noise at large height. Discarded that column.
- 2026-12-29 23:59 to 2026-12-30 00:04. Second run. The relaxed lower bound for the constant is about 0.036 at cut height 4 (floating point, not certified).
- 2026-12-29 23:59 to 2026-12-30 00:04. Verified symbolically an exact identity that makes a critical pair with u > v a global minimiser of the local problem.
- 2026-12-30 00:35 UTC. Prior-work search finished. No earlier source for the endpoint limit was found. The minimality identity is already in arXiv 2110.00422, Theorem 4, and must be cited.
- 2026-12-30 00:47 UTC. Box certificate tested in floating point (lower bound about 0.03). Independent box energies in two boxes extrapolate near 0.052 (this value was too high, see the entries after 01:15).
- 2026-12-30 00:47 to 00:59. Wrote the exact and interval checker. Certified the layer intercept, the box functional for N = 4 and N = 6, and the lower bound 0.0350.
- 2026-12-30 00:47 to 00:59. First version of the box check lost all digits for N = 6, because the interval for the intercept was multiplied into each moment. Factored it out.
- 2026-12-30, before 00:47 (certificate file). Unweighted residual norms did not converge, because u - v has a weak corner singularity. Replaced them by a Hardy weight and a corner trace weight.
- 2026-12-30, until 00:59 (proof file). Wrote the full proof of existence, universality and sign. Reviewed the edge cases and the direction of every bound.
- 2026-12-30 00:59 to 01:01. Repeated the search (public issues, the proposer's repository, citing papers, web, theses, personal pages). No answer to the question found.
- 2026-12-30 01:15 UTC. Started the revision after an independent report. The report found no fatal problem and listed seven points.
- 2026-12-30, 01:15 to 01:23 UTC. Computed the quarter-plane functional for N up to 24 as a second route to the constant. It gave 0.0513, not 0.052.
- 2026-12-30, 01:15 to 01:23 UTC. Traced the difference to the linear response B, which was wrong by 1.9e-6 because the mesh did not resolve the square root of Z at the corner. With a graded mesh both boxes give 0.0513. Replaced the old run logs.
- 2026-12-30 01:23 UTC. Proof: wrote out the estimates of Lemma 4, proved the uniqueness and minimality of S in Lemma 3(b), added a road map and the statement on ordered critical pairs. Merged double entries in the source list. Corrected the time stamps of this log.
- 2026-12-30 01:23 UTC. Checked the proposal thread, the public issue search and the proposer's repository again. No answer to the question found.
- 2026-12-30 01:24 UTC. Reran the checker after the revision. All claims pass. Stopped two extra box runs at degree 9 before their end. Their finished values were compared with degree 7.
