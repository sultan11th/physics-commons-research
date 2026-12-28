# Log
- 2026-12-27 07:01 UTC. Read the problem entry. No related issues, no earlier solution.
- 2026-12-27 07:03 UTC. Read the sources. Two web searches found no result for d >= 5. Tabulated the scalar constants.
- 2026-12-27 07:05 UTC. Derived a new current for the term a(1-a)-|B|^2. Pointwise signs hold on samples for d = 5 to 10.
- 2026-12-27 07:07 UTC. The volume inequality of the known scheme fails for d >= 8. A convex relaxation with one more identity repairs it numerically.
- 2026-12-27 07:09 UTC. The current agrees with the published d = 3 identity to rounding error.
- 2026-12-27 07:10 UTC. Relaxation passes at d = 100 on a fine grid. At d = 200 it gave 0.989 at the one point tested, which is unresolved.
- 2026-12-27 07:11 UTC. Wrote the plan.
- 2026-12-28 06:25 UTC. Prior-work search (arXiv listings, citing papers, theses, GitHub, Zenodo, web). No result found for any d >= 5. The closest is arXiv:2611.37607, Theorem 1.1, for d = 2, 3, 4. The public issue search shows no issue on this problem.
- 2026-12-28 06:26 UTC. Session start. Public issue search: 0 issues on this problem.
- 2026-12-28 06:26 to 07:22 UTC. Main work, in this order. (a) New divergence identity for the field j P B (Lemma 3), tested on random jets with Clifford matrices. (b) A volume dependent
  weight K gives condition (I) near M = 1. (c) First version of condition (II) reaches d = 64. (d) The family in theta extends it to d = 74. (e) Interval checker. The first version had negative margins for d >= 26,
  because h was a difference of large integrals. Direct recursions and a mean value form for G repaired this. (f) Uniform argument for d >= 75 with the bound 0.27/d^3.
- Dead ends for d >= 75. (1) Another current for the P term gives nothing beyond Lemma 3. (2) Other test functions in the Sobolev inequality gain only at second order. (3) A quadratic field built from X has cubic
  error terms that need a pointwise bound on X, which is not available. (4) The second variation at a minimizer gives no new information near the known solutions. (5) 2026-12-28 07:35 UTC: the conserved stress tensor gives one more
  identity, but it is the same as the one for k(a) X on radial jets, and these are the bad jets.
- 2026-12-28 07:25 UTC. Full checker run. Claim 6 failed only because that Python had no mpmath. With a Python that has numpy and mpmath all six claims pass.
- 2026-12-28 07:27 UTC. Public issue search: 0 issues.
- 2026-12-28 07:36 UTC. Prior-work search repeated (citing papers of 2611.37607 and 2201.03610, three web searches on the claim, theses, personal pages and Zenodo). Nothing on d >= 5.
- 2026-12-28 07:36 UTC. First version of the independent quotient test gave wrong values for d >= 74 because the profile underflows. Rewritten with the logarithm of the profile kept apart. No random spinor is below S_d up to rounding (1e-13).
- 2026-12-28 07:41 UTC. Conditions (I) and (II) were recomputed at 29 points for d = 5, 9, 23, 48, 72, 73, 74 and 75 with separate mpmath code (quadrature for h). They hold up to d = 74. Condition (I) fails at d = 75, as expected.
- 2026-12-28 07:41 UTC. Public issue search: 0 issues. All deliverables written. Exact constant for d >= 75 stays open.
- 2026-12-28 08:02 UTC. Revision after a referee report that found no error in the mathematics. Changes: (1) The bounds inside a cell for the integrals A1, W1, A2, W2 were justified by a wrong sentence (constant slope). The report named the lower bound. The upper bound had the
  same gap. Both now use comparison functions with constant slope, in the program and in Section 5. (2) Lemma 5 allows any c_1 + c_2 <= c_0, which is what the program uses. (3) A remark on the kinks of the Lipschitz functions was added in Lemma 2 and Section 6. (4) The README, the proof
  and the result file say at the start or in the notes that both theorems are conditional on arXiv:2611.37607v1. (5) The program says when mpmath is missing. This was tested with a Python without mpmath: claims 1 to 5 pass, claim 6 is reported as not tested, exit code 1. (6) Lemma 7 states the bound 1.12 that
  it proves. (7) The README says what the quotient test does not show. (8) Double entries in the source list were merged. (9) The thin margins at d = 74 are stated.
- 2026-12-28 08:02 UTC. Checker rerun: all six claims pass, exit code 0. The only changed number is the margin d F at d = 48, now 0.0074537 (before 0.0074538). Public issue search: 0 issues.
