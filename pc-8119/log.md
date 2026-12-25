# Log

- 2026-12-24T23:05:23Z Started. Read the problem entry. The public issue search lists no earlier solution.
- Between start and 2026-12-24T23:09:29Z (individual times not recorded):
  - Read the relevant parts of the two arXiv papers. The posing article was unavailable (HTTP 503 on each try).
  - Verified the Einstein tensor formulas symbolically.
  - Shot solutions for zero and negative bare mass. The tube flux diverges for zero bare mass and vanishes for negative bare mass.
  - Dead end: the run with g = 0.1, h = 0.05 hit its shooting bracket. Repeated with a wide bracket, and it then agreed.
  - Tested a constant Cartesian field at zero bare mass. Its density is not absolutely integrable.
- 2026-12-24T23:09:29Z Wrote the plan. Decision: attempt.
- 2026-12-25T02:52:45Z Finished the prior-work search. The negative bare mass case follows quickly from Theorem 1.1 of arXiv:1901.00813.
  No public source found for the zero bare mass case. New related item: an October 2026 Zenodo note with a counterexample outside BLTP.
  Dead end: the posing article is still unavailable (HTTP 503).
- Between 2026-12-25T02:52:57Z and 2026-12-25T03:01:01Z (individual times not recorded):
  - Public issue search at the start and again at 02:58Z: no issue on this problem. The posing article again returned HTTP 503.
  - Negative bare mass: found a proof for every g > 0 from one monotonicity bound (Lemma 1), without smallness.
  - Zero bare mass: replaced the planned unstable-manifold argument by a limsup and liminf contraction, valid for g <= 1/7. Closed-form limits follow.
  - Wrote verify.py. The first run (runs/v1.log) failed claims 3 and 4. Causes: the stopping value was below the rounding floor of the iteration, and the inner boundary of the grid was too close to the radii that are read.
    Moved the inner boundary to 1e-13 and set the stopping value to 5e-11. The tolerances on the predicted limits were not changed. All claims then passed (runs/v2.log).
  - Four web searches for prior work on the exact claim, on unpublished notes and on the general statement. Nothing public gives the zero bare mass result.
  - Wrote proof.md, README.md and result.json.
- 2026-12-25T03:01:15Z Final public issue search (no issue on this problem), final rerun of verify.py (identical output). Finished.
- 2026-12-25T03:13:16Z Revision after a referee report. The report found no error in the proof. It found that the divergence of e^alpha at zero bare mass was presented as new, although Amorim's paper states it with an upper bound for the rate.
  - Read estimate (4.19), its proof and the comments after Theorem 4.1 of arXiv:2508.06270, and confirmed the point.
  - README.md, proof.md (Section 8), sources.md and result.json now cite these passages as the closest earlier result and state what is new beyond them, with a comparison of the exponents.
  - The rate is written as r^(-delta+o(1)). The existence caveat for g above the threshold and the test-field reading were added, the latter also in the title.
  - verify.py has one new exact check of the constants used in this comparison (claim 4). Rerun: exit 0, all claims pass.
  - Posing article tried again: HTTP 503. Public issue search: no issue on this problem.
- 2026-12-25T07:21:57Z Second revision after a referee report that listed no fatal problem and six minor points.
  - Theorem B now also covers fields smooth in the isotropic radius, for every g > 0 with beta bounded near the center. New step: logarithmic averages of the equations for the mass and for chi show that r/rho is bounded below.
  - verify.py tests this inequality and the divergence of the isotropic flux on the solutions of claim 3. Rerun: exit 0, all claims pass. A trial run at g = 0.8, outside the checker, failed because the iteration overflowed. It is not used.
  - README.md states the hypotheses next to the rate. The proof cites footnote 7 of arXiv:1901.00813 for the test class and gives the exact place of inequality (4.49).
  - The statement that nothing stays open is now tied to the wording of the problem entry. The posing article again returned HTTP 503.
  - The sixth point (one half is a corollary of a published theorem) was already stated and needed no change.
  - Public issue search: no issue on this problem.
- 2026-12-25T12:52:43Z Revision after the review of the posted issue. The reviewer pointed to Amorim's PhD thesis (Rutgers, 2021), Section 1.5. It was opened and checked. It already gives the exponent delta(g) and the limits of beta, chi'/r and (1-chi)/r^2 at the center for the
  zero bare mass solutions built there. README.md and proof.md (Section 8) no longer list them as new, say what the theorems add, and say that for these solutions the divergence of the tube flux follows directly. The comparison with the exponent 1.5625 g was removed.
  verify.py checks exactly that the formulas of the thesis and of Theorem C agree (claim 4). No theorem and no proof was changed.
