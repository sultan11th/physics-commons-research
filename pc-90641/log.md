# Log
- 2026-12-23 07:43 UTC: Selection. Read the problem entry and searched for earlier public results on it (none found).
  Tested the upper-bound side in floating point. One electron and two critical nuclei give negative energy for α > 0.744 (142 Gaussians).
  Closed shells up to 12 electrons in small s-only bases gave nothing at α ≤ 0.6. Nothing is certified yet.
  Two older papers could not be opened. Decision: attempt an upper bound on α_c.
- 2026-12-23 07:47 UTC: Prior-work search. Opened Daubechies-Lieb 1983 in full text. Pages 500-501 already state the instability criterion 4/(απ²) < C
  for one electron and two critical nuclei, without a value of C. No public upper bound on α_c below 128/(15π) was found.
  Dead ends: Lieb-Yau 1988 could not be opened (Project Euclid and Springer return HTML pages). No public issue names this problem.
  A better eigenvalue-sum constant for |p| without magnetic field is public (arXiv:1808.09017, Theorem 2).
- 2026-12-23 07:51 UTC: Start of the main session. Public issue search: 0 issues name PC-90641. Read Daubechies-Lieb Section 2 for the constant 3 pi alpha.
  Found on paper: the Schur test with the function sum_k 1/|x-R_k| gives the same bound with pi alpha in place of 3 pi alpha. Second idea: one positive trial function
  with explicit |p| image encloses the two-centre constant C from both sides through its local energy.
- 2026-12-23 07:53 UTC: Fitted a trial function made of arctan(T/r)/r and axial derivatives of t/(t^2+r^2)^2 (all with explicit |p| image). Floating point: 25 functions give
  local energy in [-0.583, -0.539], 89 functions give [-0.5685, -0.5573]. So C is near 0.563 and the two-nucleus threshold near 0.72. First basis choices (offset P functions only) were a dead end.
  Next: test whether two or more electrons beat this.
- 2026-12-23 07:55 UTC: Found and fixed a rounding error in the exploratory integrals (centre of a product of very narrow Gaussians). With the fix: one electron, two nuclei: C about 0.5655,
  threshold about 0.7167. Two electrons, three critical nuclei in an equilateral triangle: threshold 0.695 (Hartree-Fock) and 0.643 (full CI, 30 functions). Two nuclei with two electrons, and 4 or 5 nuclei
  with 3 to 5 electrons in Hartree-Fock: nothing better. Floating point only.
- 2026-12-23 07:57 UTC: New idea for two nuclei and any number N of electrons. |x-y| <= (s(x)+s(y))/2 with s = r1+r2, and 1/(s+s') is a positive definite kernel, so the
  electron repulsion has a one-body lower bound and stability reduces to |p| - V + G(s) >= 0 for one explicit G. That can be certified by one positive trial function. Testing by linear programming.
- 2026-12-23 07:58 UTC: Two nuclei, any N: the linear program finds a positive trial function up to alpha about 0.259 (one exponential weight, b = 2). Mixing seven exponentials did not help
  (dead end). Plan: certify alpha = 1/4 with interval arithmetic, certify the two-sided bound on C, and certify two electrons with three nuclei at alpha near 0.65.
- 2026-12-23 08:01 UTC: Interval check (first order forward differentiation on two charts) passes: two nuclei and any N at alpha = 1/4 (42 functions, 51359 boxes), and the
  one-electron two-nucleus bound at alpha = 0.70 (41 functions, 23675 boxes). Next: a sharper one-electron bound and the best three-nucleus trial state.
- 2026-12-23 08:06 UTC: Gaussian certificates pass: one electron, two nuclei negative above 0.71794. Two electrons, three nuclei negative at 0.645. A first run of the second one failed because
  two programs used different contraction exponents. Review of the interval checker found a wrong rule for boxes that cross the symmetry plane (some were dropped). Fixed, all certificates rerun.
  Considered and rejected: a full proof of 1/10 for all N and K. The electrostatic route needs a much sharper eigenvalue sum bound at critical charge with a magnetic field, and localization costs too much.
- 2026-12-23 08:08 UTC: Halfway checks. Public issue search: 0 issues, proposal thread unchanged (2 comments). Fresh web search for multipolar Hardy bounds with |p| and for diatomic models.
  Opened arXiv:2605.30586, 2604.27492, 2302.03635, 2610.00652, 1003.2891 and the abstract of mp_arc 98-436. None states the bounds found here. Rerun after the fix: all certificates pass, alpha = 0.3 fails as it should.
- 2026-12-23 08:12 UTC: verify.py written and run: all five claims and all negative controls pass in 51 s. A first negative control (one coefficient times 1.5) was too weak and was replaced by the false statement
  "stable at alpha = 0.72". Added the convexity step that covers all alpha between 0.643 and 0.718. Wrote proof.md, README.md. Final public issue search: 0 issues, proposal thread unchanged.
- 2026-12-23 08:22 UTC: Revision after an independent reading of the report, which found no fatal problem and six minor ones. Changes:
  (1) README, proof and result now say that the bound 128/(15 pi) holds for every Z > 0 with many nuclei, while 0.643 uses critical charges only.
  (2) Tried again to open Lieb and Yau 1988 (Project Euclid, Springer, a web archive, an author page). Not possible. The remaining risk, that it has a constant better than 3 pi, is now stated in the report.
  (3) Read pages 500 and 501 of Daubechies and Lieb again as page images. The factor 3 pi and the words "definitely unstable" are confirmed.
  (4) The line for Claim 1 in the checker now says "proved in proof.md" and "sampling test only".
  (5) The report says that the inequality with constant pi has a short proof and may exist where the searches did not reach.
  (6) New title and order of results: first the bound 0.643 (a factor 4.2 below 2.716), then the enclosure of C. No number, proof step or certificate changed.
  Checker rerun with numpy 2.3.4 and 2.5.5: all claims and controls pass, exit code 0, 52 s. Public issue search: 0 issues.
- 2026-12-23 08:29 UTC: Added the comparison with the 0.77 stability bound of cond-mat/9608060 (small charges only). Result, certificates and checker unchanged.
