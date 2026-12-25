# Log

- 2026-12-25 03:10 UTC. Read the problem entry. No earlier solution and no public issue on the problem.
- 2026-12-25 03:11 UTC. Read the sources. Scanned both families with the one-sided locality conditions. Family 1 shows no violation. Family 2 shows negative slack near b = 0.46.
- 2026-12-25 03:13 UTC. First exact certificate attempt at b = 23/50, eta = 269/500 failed. The point is just below the violation threshold. The numerics agree with an independent optimisation over Bob's measurements.
- 2026-12-25 03:14 UTC. Exact violations at (9/20, 1093/2000), (23/50, 539/1000) and (58/125, 5359/10000), with exact joint measurements for all pairs. Mapped the violating window. Searches found no earlier answer.
- 2026-12-25 03:15 UTC. Independent test against the full local polytope confirms all three points. A product distribution does not prove locality of family 1 (dead end).
- 2026-12-25 09:00 UTC. Prior-work search. No public answer for the biased trine families was found. The inequality with four binary settings of Bob equals the known I^2_3422 of Collins and Gisin up to relabelling (exact integer check). Quintino, Vertesi and Brunner (2014) already show a different pairwise compatible triple that violates it where I3322 is not violated. A first comparison read the published table as correlators and gave no match. The table lists probability coefficients, and with that reading the stated local maxima and the match both come out.
- 2026-12-25 12:21 UTC. Public issue search: no issue names the problem.
- 2026-12-25 12:22 UTC. Family 1: took the pair marginals of q from the unique pair POVMs on the pair boundary, with q(+,+,+) free. A scan over b and in-plane states shows that a valid q(+,+,+) always exists.
- 2026-12-25 12:25 UTC. Found the proof for family 1. The remaining inequalities follow from a tangent plane bound at a pure state and from two factorisations, 6(1-b^2)(1-9b^2) and 6(3|b|-1)^2.
- 2026-12-25 12:25 UTC. Family 2: with P1 = 0 the value has a closed form for states along n_2. At the corner b = 2 sqrt3 - 3 it is an explicit positive number.
- 2026-12-25 12:28 UTC. First full run of the checker, all five claims pass.
- 2026-12-25 12:28 UTC. Scan of family 2: the threshold of the full set of conditions agrees with the closed form at all tested b (numerical observation only). Fresh searches found no answer to the question.
- 2026-12-25 12:30 UTC. Added the comparison with the published table of I^2_3422 and the operator bounds to the checker. All claims pass.
- 2026-12-25 12:32 UTC. Public issue search again: no issue names the problem.
- 2026-12-25 12:33 UTC. Deliverables written, final run of the checker passes. The times of the entries from 12:22 to 12:30 were set afterwards from file timestamps and are accurate to a few minutes. The entries at 12:21, 12:32 and 12:33 come from the clock.
- 2026-12-25 12:47 UTC. Revision after a referee report (no error found in the results, seven minor points). Public issue search: no issue names the problem.
  Title and theorem now say "known inequality". The table of I^2_3422 is cited by appendix, with the source of its number. Lemma 4 is stated as sufficient conditions, without the unused hypothesis b > 1/3.
  The window ends 0.4276 and 0.4698 are labelled as values for states along n_2 and one inequality, and the scan program now prints them. The link to the third family and the status of the I3322 statement are spelled out.
  The source list has no duplicates, and the web page on the triple threshold was read directly. The third certificate (58/125, 5359/10000) from 03:14 is now part of claim 4.
  The checker prints its tolerances and has a new eigenvalue test of the conditions for family 1 (smallest margin about -4e-16, which is rounding). All five claims pass.
