# Log

- 2026-12-31 08:06 UTC. Read the problem and the sources. The convex case is posed as Question 4.6 of arXiv 2609.23544.
- 2026-12-31 08:07 UTC. Large parameter analysis. The first order term of the ratio cancels on polygons with an incircle, by the Rellich identity.
- 2026-12-31 08:09 UTC. Spectral computation on trapezoids. The ratio increases for large parameters on several convex trapezoids (floating point, not certified).
- 2026-12-31 08:10 UTC. Checked the code on the square, and the key inequality and products in dimensions 3 and 4 numerically. Found a proof sketch with a cut right isosceles triangle.
- 2026-12-31 08:11 UTC. Wrote the plan.

- 2026-12-31 08:23 UTC. Prior-work search finished (papers, citing papers, public issues, theses, GitHub, Zenodo). No answer to the convex question was found. The identity for polygons with an incircle is known (Métras, arXiv 1705.06198). A public manuscript of Colbrook has a related convex domain in three dimensions.

- 2026-12-31 08:29 UTC. Started the full proof. No public issue on the problem yet.
- 2026-12-31 08:31 UTC. Replaced the shape derivative and mean value argument by direct barrier bounds for the flux on the cut side. This gives every cut depth up to 1/100 and all dimensions at once.
- 2026-12-31 08:32 UTC. Tested the lemmas with a new spectral code at cut depths 0.1 to 0.5 (runs/explore.log). At depth 0.1 and 0.2 the fluxes are not well resolved at the corners, so the checker uses 0.3 and 0.5.
- 2026-12-31 08:33 UTC. Wrote verify.py. All five claims pass and the negative controls fail as they must.
- 2026-12-31 08:37 UTC. Final search for prior answers finished. Nothing found for convex domains.
- 2026-12-31 08:39 UTC. Wrote proof.md. Recomputed all stored constants with mpmath at 50 digits, checked the direction of each bound, and compared with an older separate code (agreement to about 2e-6 in the ratio).
- 2026-12-31 08:49 UTC. Read a review of the result. No error was found in the proof. Six minor points.
- 2026-12-31 08:50 UTC. The illustration at depth pi/10 had two wrong last digits, because the first spectral code was not graded to the corners. New graded code: 1.99386, 1.99397, 1.99407, 1.99412, limit 1.99417.
- 2026-12-31 08:51 UTC. Searched for an explicit pair of parameters. Dead end: the trapezoid (+-13,0), (+-6,24) looked best only because the antisymmetric eigenvalue was taken for the second one. There the second eigenvalue is symmetric and the ratio goes down. The scan now takes the minimum over both classes (src/scan.py, runs/scan.log).
- 2026-12-31 08:54 UTC. Certified pair found on the trapezoid (+-25,0), (+-10,36): R(1) < 2.4024 < 2.4029 < R(b) for all b >= 1000. Added as claim 6 and Theorem 3.
- 2026-12-31 08:55 UTC. Compared the element matrices with an independent assembly on a coarse mesh (agreement 4e-15) and all bounds with the graded spectral code. All consistent.
- 2026-12-31 08:57 UTC. Updated the proof (Lemma 3 with the uniform constant, remark on the margins, Section 8), README, result.json and sources. Removed the two files of the old ungraded code.
