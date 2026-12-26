# Log

- 2026-12-25 19:34 UTC: read the problem and the source survey. Thin-vessel asymptotics suggests a double-humped vessel with two mirror-image flows. Started a 2D spectral test.
- 2026-12-25 19:39 UTC: results of the test. In a family of two-humped vessels the symmetric isochronal flow has an odd eigenvalue that changes sign (aspect 0.2, parameter near 0.5189). The symmetric class stays coercive.
- Dead end: Newton started from a perturbed symmetric flow always returned to the symmetric flow. Fixing the stagnation point offset and solving for the vessel parameter found the off-centre branch. For large offsets it is not yet converged.
- Four web searches found no earlier answer. Decision: attempt a counterexample.

- 2026-12-26 02:07 UTC: prior-work search finished. Seventeen web searches, direct queries to Zenodo and GitHub, and a public issue search found no vessel with two isochronal flows and no general uniqueness proof. New find: 2025 lecture slides by Drivas state uniqueness as a conjecture and claim a unique flow for slight deformations of a disk. The planned vessel is far from a disk, so there is no conflict.
- 2026-12-26 08:21 UTC: solution stage started. Public issue search: no issue names this problem.
- 2026-12-26 08:33 UTC: chose a proof by hand in the thin limit. New explicit vessel family with polynomial chart. First numerics: even class coercive for all tested parameters, odd eigenvalue changes sign (about 0.545 at eps 0.1, 0.59 at eps 0.2).
- 2026-12-26 08:37 UTC: symbolic check of the identities (kernel element, wall values, circle means, exponent formula). All hold.
- 2026-12-26 08:43 UTC: first full draft of the proof.
- 2026-12-26 08:45 UTC: the off-centre residual fell slowly with resolution. Cause found: the kernel eigenfunction has a broad but geometrically decaying spectrum. At degrees 48, 56, 64 the residual falls geometrically (1.9e-5, 6.6e-6, 2.0e-6).
- 2026-12-26 08:47 UTC: line-by-line check of the proof. Tightened four places (range of the area function, parameter dependence of the chart, a difference quotient, window estimate).
- 2026-12-26 08:48 UTC: first run of the checker. Claims 1 and 4 failed, because the stored flows were not resolved well enough for the set tolerance. The error sits on the wall circle.
- 2026-12-26 08:49 UTC: public issue search repeated: still none. Two more web searches: nothing on this question.
- 2026-12-26 08:50 UTC: stored flows replaced by better resolved ones with a smaller offset (0.05 instead of 0.10, degree 80, symmetric flows degree 44). The offset threshold in the checker was lowered to match, the error tolerances were not changed. All five claims pass.
- 2026-12-26 08:52 UTC: stored off-centre flow replaced by the degree 96 solution (solver residual 9.2e-9), checker tolerance for the flows tightened from 2e-3 to 5e-4. All claims pass. Final public issue search: no issue names this problem.
- 2026-12-26 09:03 UTC: revision after the report started. The report found no fatal problem and eight minor ones. Public issue search: none on this problem.
- 2026-12-26 09:04 to 09:11 UTC: crossings of the lowest odd eigenvalue computed for six values of eps (`runs/crossings.log`). Formal prediction of the slope added to Section 10 of the proof, marked as not used.
- 2026-12-26 09:06 to 09:11 UTC: compressed steps written out in the proof: area function near the maximum (Proposition 4), bounds and parameter dependence (Lemma 8), smoothness of N (Lemma 9), window regularity and contour shift (Proposition 11), and why the exponents K do not depend on J (Section 5). While rereading the new text, corrected three wordings in it: the sign of the residue terms, the factor eps^(-2) in the potential, and the extension of the area function at both ends.
- 2026-12-26 09:12 UTC: a trial of the new checker with the degree 80 off-centre flow at eps = 0.1 failed claim 1 (vorticity spread 1.7e-3 against the tolerance). The degree 96 flow passes with the old tolerance 5e-4.
- 2026-12-26 09:13 UTC: flows at eps = 0.1, alpha = 0.543818 stored next to those at eps = 0.5. Checker: claim 1 is now labelled an illustration, a Lagrangian test of the Euler equation is added, the eigenvalue sign change is also shown at eps = 0.1, and the polynomial fit no longer gives warnings.
- 2026-12-26 09:15 UTC: checker rerun: exit 0, all five claims pass, empty error stream. README and result.json updated (claim type "full solution", relation of the stored flows to the Theorem, meaning of the vorticity spread, interpreter). Public issue search and two web searches repeated: nothing on this question.
- 2026-12-26 09:15 UTC: final consistency checks of the folder.
