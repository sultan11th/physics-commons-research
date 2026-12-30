# Log

- 2026-12-29 17:40 UTC. Read the problem entry, the review thread and the public issue search. No earlier solution exists.
- 2026-12-29 17:42 UTC. Wrote the amplitude as a Hankel determinant with weight exp(-itx)/U_2n(x). Solved the one-cut equilibrium problem. Candidate limit 0.2881240171.
- 2026-12-29 17:42 UTC. Compared the candidate with determinants up to n=48. The difference scales as 1/n.
- 2026-12-29 17:44 UTC. Checked the support arc for scaled times up to 1.2. It avoids [-1,1] for all tested times in the window and reaches it near 1.2. The script stops with an error at 1.34 because the arc no longer exists.
- 2026-12-29 17:44 UTC. Checked the growth at complex times up to n=32. It agrees with the candidate up to order 1/n.
- 2026-12-29 17:45 UTC. Compared the candidate with the published intervals up to n=256. The difference scales as 1/n.
- 2026-12-29 17:45 UTC. Checked the Hankel identity for n = 1, 2, 3, 5. Wrote the plan. The proof is not written yet.
- 2026-12-29 17:53 UTC. Finished the prior-work search. No public source gives the limit. The infinite-chain rate of arXiv 1901.07228 gives 0.256805 at t=2n, against the candidate 0.288124, so it is a different function. The two agree as t/n tends to 0.
- 2026-12-29 17:54 to 18:01 UTC. Found that the one-form of the equilibrium problem is transported by a holomorphic flow that is regular at the ends of the arc. Tested it numerically at real and complex times. A first mismatch of the energy at complex times came from a wrong branch of the square root in the test program and disappeared after the correction.
- 2026-12-29 17:59 UTC. The condition that the arc avoids the spectrum reduces to one explicit number, B(1) = -0.25807... < 0. The sign holds up to the scaled time 1.21564...
- 2026-12-29 18:01 to 18:07 UTC. Wrote the proof and the checker. A first run of the checker stopped with an index error in the determinant routine. Fixed. All claims pass. Tested the interval functions against mpmath with 115 digits, no violation.
- 2026-12-29 18:07 UTC. Repeated the prior-work search (public issue search, citing papers, web searches for the exact claim, for theses and personal pages, and for the general theorem). Nothing gives the limit.
- 2026-12-29 18:21 to 18:24 UTC. Revision after the report, which found no fatal problem and six minor ones. Proof: wrote out the joint continuity near the spectrum, the minimum principle on the unbounded region, the ends of the closing arc, the uniform constants for complex time, the gluing of the energy over discs, and zeros on the boundary in Lemma 8. The statement that the arc reaches the spectrum at T_c is now marked as numerical. Checker: the two point extrapolation in claim 5 (0.287735, off by 3.9e-4) was a weak test. It is replaced by two fits with the terms 1/n, log(n)/n^2 and 1/n^2, which agree with the limit within 3e-6 and also predict the published rate at n=256. Added digits for the infinite chain comparison, merged repeated sources, and replaced three approximate times in this log by the times of the saved files.
- 2026-12-29 18:24 UTC. Reran the checker, all claims pass. Repeated the public issue search, no other solution.
