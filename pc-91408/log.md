# Log

Note on times: the entries before the review revision were written in batches. Their stamps give the time of writing, not the time of each step, and several share one stamp.

- Tue Dec 29 13:37:08 UTC 2026. Read the problem and the source paper. Ran three literature searches. No counterexample under the dominant energy condition was found.
- Tue Dec 29 13:37:08 UTC 2026. Computed the exact Einstein tensor of a static black hole with a null beam term on its photon ring. An independent numerical computation agrees.
- Tue Dec 29 13:37:08 UTC 2026. Dead ends: early scans were invalid because of overflow and a lost derivative. A flat-topped core violates the energy condition.
- Tue Dec 29 13:37:08 UTC 2026. A superharmonic logarithmic core passes the grid test of the energy condition in pieces, with alpha + omega sqrt(C) up to 1.14. This is not yet a proof.
- Tue Dec 29 13:37:26 UTC 2026. A derivative check found a wrong factor in the core source of the grid test. Fixed and rerun.
- Tue Dec 29 13:44:14 UTC 2026. Prior-work search. Searched arXiv, citing papers, theses, public issues, GitHub and Zenodo. Found two public counterexample families without a global energy condition (Zenodo 25165003 and 25117553). Found no counterexample and no proof under the dominant energy condition.
- Tue Dec 29 13:56:33 UTC 2026. Rewrote the ansatz in conformal coordinates. The Einstein tensor becomes short, and the h^2 terms cancel in the energy inequality. One beam strength then works for every core radius.
- Tue Dec 29 13:56:33 UTC 2026. Scanned the slope and strength of the profile, fixed slope 3/2 and strength 1/100. Proved the energy condition by hand with explicit constants. Added a variant with a rotating horizon.
- Tue Dec 29 13:56:33 UTC 2026. Wrote the checker. All six claims pass. Direct tests from the metric agree, also at d = exp(-4200). The negative controls fail as they must.
- Tue Dec 29 13:56:33 UTC 2026. Repeated the search for prior work. No example and no proof under the dominant energy condition found.
- Tue Dec 29 14:16:58 UTC 2026. Review revision. Found that the direct test in the shell could fail for some random seeds. Cause: at r = 0.48017 the density is 1.3e-50, below the rounding noise of 50 digits. The same point passes with 100, 200 and 400 digits. It is a fault of the test, not of the metric. The precision now follows the density.
- Tue Dec 29 14:18:24 UTC 2026. Checker extended: 1010 beam points for six values of d, 90 shell points, 90 points with dragging, the strong energy condition in every direct test, smallest margins printed, and the threshold in d. All claims pass. The new tests also pass for 12 other random seeds, and the negative controls fail for all of them.
- Tue Dec 29 14:18:24 UTC 2026. Updated the proof (converse in the null form lemma, strong energy condition with dragging, threshold in d), the README, the sources and the result file. Repeated the search for prior work at 14:14 UTC and found nothing new.
- Tue Dec 29 14:18:33 UTC 2026. Added the script and the output of the runs with other seeds. Final check of the deliverables.
- 2026-12-29 14:21 UTC. Named the result a full solution (the answer is no) and shortened the line on the source of the question in README.md.
