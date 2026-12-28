# Log

- 2026-12-27 12:40 UTC. Started. Read the problem and the proposers' proof. Public issue search shows no earlier answer.
- 2026-12-27 12:41 UTC. Searched all balanced cells of length 4 to 12 at 11 values of R with a local optimiser. No cell fell below B(R).
- 2026-12-27 12:43 UTC. Tried a telescoping potential z h(t). A quadratic h passed on a grid for ten values of b.
- 2026-12-27 12:44 UTC. Dead end. A richer fitted h was negative between grid points. An explicit quadratic h, constant beyond t = 1, passed the off-grid test at the optimal scale.
- 2026-12-27 12:45 to 12:46 UTC. Tested all overall scales. Curvature 4.5 passed on the grid for b from 0.01 to 0.99. Dead end: curvature 3 fails for R below 4 at small scale parameter.
- 2026-12-27 12:45 UTC. Two web searches found no result on this ordering question. The two-variable inequality is supported numerically and is not yet proved.
- 2026-12-27 13:01 UTC. Prior-work search finished. Papers, citing papers, theses, public issues, GitHub and Zenodo were searched. No public proof or counterexample for general orderings above R = 100/81 was found.
- 2026-12-27 13:03 to 13:06 UTC. Split the open inequality into a slow-site bound and a fast-site bound with cancelling linear terms. Reduced each to polynomial inequalities in at most three variables. Grid tests passed after the split constant and the curvature bounds were adjusted.
- 2026-12-27 13:07 to 13:16 UTC. All polynomial inequalities passed by exact Bernstein subdivision. One corner (b near 1, both widths near 1) first failed and needed the derivative frozen at θ = 1.
- 2026-12-27 13:20 UTC. Repeated the public issue search, the citing-paper list and web searches (papers, theses, web pages, general inequality). No answer found.
- 2026-12-27 13:20 UTC. Searched real generators at n = 12 to 80. The two-run cost approaches B(R), at small n from below for R = 9 and 50.
- 2026-12-27 13:22 UTC. Found an error while writing the proof. The bound on one second derivative was valid only for b <= 1/2. Replaced it by the exact expression and changed the split constant for b >= 1/2. The certificate was rebuilt and passes.
- 2026-12-27 13:24 UTC. Independent numerical attack with separate code: about 71,000 minimisations of the site terms and about 4,200 of the cell cost. No violation beyond rounding.
- 2026-12-27 13:26 UTC. Wrote the first complete version of all deliverables.
- 2026-12-27 13:36 to 13:38 UTC. Revision after an internal review, which found no error in the claims. The proof now gives the analytic extension in Lemma 6 in full and says why ring sizes 2kl with k even suffice for a liminf. The checker now certifies the polynomial steps that were done by hand, checks the upper-bound cell by exact identities, tests section 1 on random generators, and says in each claim line which part is exact and which is a float test. The certificate was extended. All claims pass.
- 2026-12-27 13:38 UTC. Replaced approximate times in this log by the recorded times of the runs. Repeated the public check. No issue names the problem, the proposal thread has one automatic comment, and the proposers' repository has one commit.
