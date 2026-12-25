# Log
- 2026-12-24 22:56 UTC. Read the problem entry. The public issue search shows no earlier issue and no accepted result. Read Section 3.3 of arXiv:2611.09697.
- 2026-12-24 22:59 UTC. Searched for counterexamples over conformal images of the disk. A first run crashed on unresolved shapes and was repeated with a guard.
  Overlapping cells go below the bound, but they are not domains. Smooth embedded cells with few coefficients did not go below it.
- 2026-12-24 23:02 UTC. Tested a calibration proof of the inequality. Dead end for a proof, because the needed cost density is larger near the pole than at the rim.
  This suggested removing thin radial holes near the pole.
- 2026-12-24 23:03 UTC. Finite-volume solver on disks with radial holes. 73 of 128 parameter choices fall below the conjectured bound.
- 2026-12-24 23:03 UTC. Checks: grid refinement, open channels instead of slits, a radial ODE for many holes, and the first-variation slope. All agree that the bound fails.
  Two web searches found no earlier disproof. The results are floating point. A proof is still to be written.
- 2026-12-24 23:05 UTC. Wrote the plan. Verdict: attempt, with a counterexample as the target.
- 2026-12-25 00:18 to 00:20 UTC. Prior-work search. Covered the zero-packing papers, Neumann shape optimisation, Zenodo, GitHub and the public issue search. No proof or
  disproof of the inequality was found. Dead ends: one Zenodo record (24701854, by title on another problem) returned HTTP 410, and the KTH home page addresses tried returned 404.
- 2026-12-25 02:20 UTC. Start of the main session. Public issue search: none on this problem.
- 2026-12-25 02:23 to 02:35 UTC. New route: exact cells from u = log|f| + log(1-|z|^2) with zeros and poles of f in the removed region. A search gives R down to 0.0235 (best found in a search). Dead ends: the first run was slow and was
  stopped, and trapping curves with a constant rotation angle ran into the sink. A curve with constant slip speed works.
- 2026-12-25 02:35 UTC. Found that inf R = 0. First idea: many rooms at several radii with tuned channels. Simpler: one thin ring at a large radius (the wheel).
- 2026-12-25 02:44 UTC. Certificate polygon built. Finite volumes for the wheels agree with the limit formula.
- 2026-12-25 02:48 UTC. Checker complete. One test in claim 4 failed at first, because its tolerance was tighter than the enclosure of rho_* and the difference quotient has an O(sqrt mu) error. The tolerances were corrected. The enclosure of g'(0) did not change.
- 2026-12-25 02:48 to 02:49 UTC. Second search for prior work (four web searches, two listing pages, public issue search). No proof or disproof found.
- 2026-12-25 02:50 UTC. Proof written.
- 2026-12-25 02:52 UTC. Attack on the certificate with separate code (Cartesian formula for f, finite differences, point-in-polygon quadrature): the largest normal derivative on the polygon is -0.0012, the integral is 0.03620, below the certified 0.036895.
  The self-test of the checker now also covers the potential, its gradient and the second-derivative bound against 50 digits.
- 2026-12-25 02:53 UTC. Final run of the checker (exit 0, all five claims pass) and final public issue search (none on this problem). Verdict: candidate, negative result.
- 2026-12-25 03:07 to 03:09 UTC. Revision after a report on the first version. The report found no fatal problem and seven minor ones. Changes:
  (1) hypotheses beta < 1/2 and m0 + beta (m1-m0) < 1 added to the quantitative claim. (2) The rounding of the corners is written out with the gluing cutoff and the common Lipschitz constant.
  (3) The uniform extension and trace bounds in Lemma 4 are now proved, and so is the exponential integral bound. Lecture notes of J. Weber were opened for the classical extension theorem.
  (4) Burdzy and Werner (math/9803030) opened and cited as a precedent for the wheel shape. (5) The claims are renumbered so that the infimum over smooth domains comes first and the claims match the theorems. The old claim 1 (explicit cell) is now claim 3, and the old claims 2 and 3 are now 1 and 2.
  (6) The checker tests that the first and last polygon edges are perpendicular to the axes. (7) Every claim line says whether it is proved by the program or in the text with a floating-point test.
- 2026-12-25 03:09 UTC. Checker rerun: exit 0, all five claims pass, numbers unchanged. One more web search and the public issue search: no proof or disproof by others found.
