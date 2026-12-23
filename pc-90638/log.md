# Log
- 2026-12-23 07:41 UTC: read the problem entry and its review thread. No earlier issue on this problem.
- 2026-12-23 07:42 UTC: read the form and the main theorem in arXiv:1609.08342 and ran the prior-work search. Nothing stronger than m >= 2/9 found.
- 2026-12-23 07:43 UTC: floating-point test of a partition of the diagonal for N = 3. Top eigenvalue 0.856 at m = 0.1, 1.022 at m = 0.08 with the simplest partition. A cubic term in the partition was a dead end (it breaks at large momentum ratio).
- 2026-12-23 07:44 UTC: version with only the odd part kept gives 0.875 at m = 0.1. An optimised partition gives 0.987 at m = 0.08 for the full operator. None of these numbers is certified.
- 2026-12-23 07:45 UTC: wrote the plan. Decision: attempt.
- 2026-12-23 08:16 UTC: prior-work search. No proof at m = 0.1 found. Correction: arXiv:1201.5740 at N = 3 already gives m > 0.18897 (ratio 5.291), stronger than 2/9. A sentence in J. Phys. A 49, 105301 claims more, and its source must be checked before release.
- 2026-12-23 08:20 UTC: public issue #5338 (posted 08:13 UTC) claims stability for all m >= 1/10. Milestone 1 is therefore taken. New aim: stability at m = 0.08 (milestone 2) and a proof that the 3+1 critical mass exceeds the 2+1 one (milestone 3, second alternative).
- 2026-12-23 08:20 UTC: floating-point sector 1+ with a sharp positive kernel: value 0.9500 at m = 0.08, 0.9972 at 0.075, 1.0124 at 0.0735. One shared partition for all sectors: 0.982 at 0.08, 1.031 at 0.075 (fails there).
- 2026-12-23 08:22 UTC: dead end: keeping only the odd part for azimuthal number 0 gives 1.004 at m = 0.08 after optimising the partition. The full operator gives 0.981. New idea: keep a rank-one lower bound of the even part.
- 2026-12-23 08:25 UTC: the rank-one term was too weak under a provable sign condition (1.008). Better: add the positive-type kernel P = 1/(A(s)+A(t)+lambda s_perp.t_perp). Then -G_0+P has the sign of (z-alpha)(z'-alpha). Value 0.9856 at m = 0.08 with a 6-parameter partition, alpha = 0.05.
- 2026-12-23 08:30 UTC: Schur functions from a closed-form dictionary reach only 0.997 (k=1) and 1.011 (k=0): dead end. New certificate: divide out the signs, kernels lambda/(Q Q') are smooth and positive, use piecewise polynomials and Gauss quadrature with proven error bounds.
- 2026-12-23 08:34 UTC: prototype: core r < 25 solved against a tail r^(-2.2) gives a positive supersolution with ratio 0.99 for both sectors at m = 0.08, alpha = 0.06, 6-parameter partition. Writing the certified checker.
- 2026-12-23 08:40 UTC: certified checker passes on a 1/13 sample of the core cells at m = 0.08, nu = 0.998. Full run started. Next: instability above the 2+1 threshold by a trial charge in sector 1+.
- 2026-12-23 08:46 UTC: certified trial charge at m = 0.0744 (ratio at least 1.0028) and certified scaling tail for the supersolution at m = 0.08. Halfway public issue search.

## 2026-12-23 08:57 UTC
- Full run of verify.py: claims 1 to 6 pass, exit 0, 123 seconds on one core. Two earlier runs stopped in the negative controls because of errors in the control code. These were fixed. Claims 1 to 5 passed in those runs too.
- Spot check with the original unshifted formulas (src/spot_check.py, output in runs/spot_check.txt): T g / g is at most 0.9908 at five points, below 0.998.
- Final public issue search: only #5338 (stability for m >= 1/10) on this problem. No new comments in thread #5054. A fresh web search found no 3+1 result that covers m = 0.08 or the instability at 0.0744.
- Corrected the stated degree of the majorant polynomials in the proof (5, as in the certificate).

## 2026-12-23 09:17 UTC: revision after a review
- Rounding: the large sums in claims 2 and 4 now use directed rounding, tested against exact rational values. The weights are computed twice (double and extended precision, difference below 4e-13 of the size of the terms). The results did not change in the printed digits.
- While testing the new kernel bounds, one was found to be valid but up to 3 percent loose, because of a missing term. Fixed. The bounds are now within 3e-14 of the plain values.
- Audit: every error bound in the code was compared with its derivation. One gap was found and closed: the error bound for the trial charge needs h > 0 between the quadrature nodes, not only at the nodes. The program now proves this. The stated ratio does not change.
- Audit program src/audit.py: all bounds hold against true errors from finer rules (runs/audit_stability.txt, runs/audit_trial.txt).
- J. Phys. A 49 (2016) 105301: tried the open copy in the SISSA repository. The server certificate had expired, so the text was not read. The disclosure stays.
- The title now leads with the new part. The root m*(3) = 0.18897 is recomputed from Eq. (2.16) of arXiv:1201.5740.
- Full run of verify.py: claims 1 to 6 pass, exit 0. Public issue search: still only #5338, thread #5054 unchanged.
