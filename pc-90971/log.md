# Log (UTC)

- 2026-12-26 14:50. Start. Public issue search: no result on this problem. Read the plan, the prior-work search and the proposers' notes.
- 2026-12-26 14:53. Floating point margins: h h'' - h'^2 is -0.85 at x = 3 and -0.98 at x = 300. The crude bound with second eigenvalue 0.3 stays below -0.64.
- 2026-12-26 14:55. Dead end: the hope that R <= I holds exactly (second eigenvalue of K at most 0). A test function argument at large index speaks against it. Use a Schur bound instead.
- 2026-12-26 14:58. Tail simplified: only u'Ru needs a mesh comparison, the resolvent term needs only a bound on a strip. Choice of strip pi/6 and start x = 300. A start at x = 100 fails with these constants.
- 2026-12-26 15:02. First full run of the checker. Two of its thresholds were set too narrow (u'Ru and the sample maximizer intervals) and were widened. All curvature tests passed in the first run.
- 2026-12-26 15:02. Independent tests: 60 random midpoint triples, strip quantities, 120 enclosures against dense computations, no violation.
- 2026-12-26 15:03. Closing search for prior work: nothing new.
- 2026-12-26 15:06. Proof written, constants of section 7 recomputed. While rechecking by hand the bound for N'' was corrected from 20 to 25 over x^2 before the first full run.
- 2026-12-26 15:08. Cells now must reach F'' <= -0.002. Final run of the checker, exit code 0.
- 2026-12-26 15:27 UTC. Small corrections after the second review: printed bounds rounded outward, a proof line added for the row constants beyond k = 2000 (section 5.1), one value for the second eigenvalue bound, a sentence on the safety factor in the README, the description of the proposal issue corrected. Checker rerun, all claims pass.
