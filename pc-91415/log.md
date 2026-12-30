# Log

- 2026-12-29 18:15 UTC. Started. Read the problem. No earlier answer in the public issue search.
- 2026-12-29 18:17 UTC. Opened the proposers' analysis and searched for flat polynomials with signs. Found two 2026 preprints that build them from overlapping chirps.
- 2026-12-29, before 18:21 UTC. First run of the multi-chirp test was void. The coefficients reached the program as zero.
- 2026-12-29, before 18:21 UTC. Dead end: random phase search for a better torus polynomial. Best ratio 0.29, one cosine gives 0.5.
- 2026-12-29 18:21 UTC. Corrected multi-chirp test agrees with log(1/T) = 2 b^2 |c|^2 / w on all four arcs. The sum rule holds on 300 random contacts. The recursive polynomial has energy 0.990 after 50 steps.
- 2026-12-29 18:22 UTC. Conclusion: the value sqrt(2 log 2) looks provable. The full proof is not written yet.
- 2026-12-29 18:29 UTC. Prior-work search finished. The value sqrt(2 log 2) was not found in public. The lower bound and the linear flatness lemmas are public. The nonlinear upper bound was not found.
- 2026-12-29 18:30 UTC. New session. No public issue on the problem. Fixed the proof plan: exact bound |F| <= 1, bond pairs, own packing argument at successive scales instead of an edge-coloring theorem.
- 2026-12-29 18:34 UTC. First packing simulation with the same number of blocks at every stage missed the limit law (0.184 against 0.135 after 20 stages). Reason: the new arcs must be much shorter than the old ones. With growing numbers of blocks the simulation follows the law.
- 2026-12-29 18:37 UTC. First run of the checker failed in claims 1 and 4. Claim 1: the threshold of the rescaling test was a guess and too small (observed 5.02, allowed 5, now 10). Claim 4: the packing search was too dense, and the off-arc average included the band edges, where convergence is slow. The test now uses 0.2 < p < pi - 0.2 off the arcs and a larger n.
- 2026-12-29 18:41 UTC. Full proof written.
- 2026-12-29 18:42 UTC. Read the proof line by line against the edge cases. All five claims of the checker pass. A separate program with a backward recurrence gives median T = 0.4993 inside the arcs at n = 262144 for one chirp at the threshold budget.
- 2026-12-29 18:43 UTC. Repeated the prior-work search (public issues, citing papers, three web searches). No statement of the value or of the transfer theorem found. Deliverables finished.
- 2026-12-29 18:57 UTC. Revision after an independent report, which found no gap and listed small points. Credited the method of proof of Lemma 4 to the preprint, not only the statement. Quoted the proposers' open statement. Aligned the final error formula of the checker with Section 7 (at delta = 1e-3 it now prints 0.566965, before 0.566503). Removed a redundant term in Lemma 9. Expanded two steps of Lemma 5 (dominated convergence, one sample for all i). Theorem 6 now says "all but finitely many momenta", which is what its proof shows. Said that the packing test covers three stages only.
- 2026-12-29 18:57 UTC. Made the wording on the packing exact: the part covered exactly once has measure close to the total width, not full measure. Opened arXiv 2608.26633, a related bound for mirrors, no overlap. Checker rerun, all five claims pass. No public issue on the problem.
