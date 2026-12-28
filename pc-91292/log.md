# Log
## 2026-12-28 08:04 to 08:08 UTC, triage
- Read the statement and the proposers' reduction. The question becomes uniqueness of the global minimizer of V.
- Computed V on a grid in floating point. One minimum near t = 0.3482, no second well seen.
- Tested lower bounds by duality on parameter cells. The compact range needs few cells.
- Dead end: the uncapped test function fails for small t near the pole.
- A capped reward repairs the small t range in floating point.
- Three web searches found no earlier result.
## 2026-12-28 08:09 UTC
- Triage finished. Nothing is certified yet. Next step is the interval proof and a full check of the reduction.
## 2026-12-28 08:18 UTC, prior-work search (started 08:14)
- Searched papers, citing papers, public issues, theses, public repositories and preprint pages for the uniqueness statement.
- Found no earlier proof or statement of uniqueness. The reduction is public in the proposers' repository, which leaves uniqueness open.
- The archive search service returned unrelated records and two repository searches gave no answer. Web searches covered these places instead.
## 2026-12-28 08:18 to 08:40 UTC, proof session
- Public issue search at 08:18 and 08:33 UTC: no submission on this problem, no new comment on the proposal.
- Rechecked the reduction line by line. No gap found. It is restated in Part I of proof.md.
- Changed the method: finite sums of Gaussians as test functions have an explicit heat flow, so no Bessel functions and no count chain are needed.
- Least squares fits show that the residual can be made about 1e-8 in the weight e^x + e^(-x) near the minimizer. This makes crude perturbation constants sufficient for convexity on all of [1/4, 9/20].
- Linear programs gave test functions on wide cells in t outside that interval.
- Dead end: the small t linear program with separate two-sided remainder bounds reached only 0.536 at t0 = 1/1000. A one-sided remainder and t0 = 1/2000 repaired it.
- Dead end: fixed cells in x were too coarse on several cells (bounds down to 0.44). Adaptive refinement and two extra cells in t repaired it.
- The checker first rejected the covering of [9/20, 2], because the double nearest to 0.45 is slightly larger than 9/20. Cells are now proved slightly beyond their ends.
- Independent audit passed: count chain values of V, random points in 40 digits, rounding errors, perturbation constants by simulation, small t residual by quadrature, Smoluchowski equation at A = 1000 and 10000.
- Repeated the search for prior work. Nothing found that proves uniqueness. The proposers' repository was unchanged.
- Wrote proof.md, README.md, result.json. Final run of verify.py: all claims and all negative controls pass in 16 s.
## 2026-12-28 08:53 to 08:55 UTC, corrections after an independent review
- The review found no fatal problem and listed eight points. No certificate, bound or claim changed.
- Count chain in the audit: its values of V were 3e-6 to 7e-6 low, and at t = 0.35 the printed value fell below the certified minimum. Cause: the reward tail was summed only up to count 4000000. The rest is now added in closed form. The differences are now below 4e-7 in size, and the README explains the remaining bias.
- Checker: the allowance for y > 200 is now rounded up, the instructions no longer assume a folder name, and the line of claim 5 says that it does not test the value of c_*.
- Proof: removed the unused continuity hypothesis from Theorem A. Wrote out the existence, uniqueness and smoothness of the periodic solution (R1), the bounds for translated tests on the sphere (R4), and the differentiability in operator norm (Lemma 9 ii). Checked the new formulas numerically and symbolically.
- Remark 2 now says that the finite-field rate is expected and not proved. README and proof.md state that the scaled shortfall at A = 10000 is still about 11 percent above its limit.
- Public issue search and the proposers' repository checked again: no submission on this problem, repository unchanged.
- Reran the checker (16 s) and the audit. All claims, negative controls and audit tests pass.
