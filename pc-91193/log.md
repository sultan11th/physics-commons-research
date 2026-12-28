# Log

- 2026-12-27 15:21 UTC. Read the problem statement and the review thread. No earlier result on this question was listed.
- 2026-12-27 15:26 UTC. Finite scalar rates computed with new code. They reproduce the proposers' scalar table at tau = 1 and extrapolate cleanly in 1/n.
- 2026-12-27 15:26 UTC. First run of the curve solver failed on a complex exponential call. Fixed, then rerun.
- 2026-12-27 15:27 UTC. Explicit genus-0 curve solved for tau from 0.08 to 8. Its rate agrees with the extrapolated finite rates to about 1e-10 at tau = 0.3, 1 and 2. This is numerical evidence, not a proof.
- 2026-12-27 15:27 UTC. Curve parameters eliminated symbolically. The density has one sign and unit mass at tau = 0.5, 1, 2 and 4.
- 2026-12-27 15:29 UTC. Public literature search done (four searches). No determination of the transition function was found. Triage notes written.
- 2026-12-27 20:12 UTC. Wider prior-work search done (papers, citing papers, public issues, thesis listings, GitHub, Zenodo). No source gives the limit or the function. Closest general theorem: Guionnet, arXiv math/0211131, Theorems 3.1 and 3.3.
- 2026-12-27 20:12 to 20:42 UTC. Main session. Public issue search at 20:12 and 20:29: no issue on this problem. Reduction of the proposal checked and proved again. First plan was to cite a general large deviation theorem for the spherical integral. This was dropped, because its hypotheses do not fit the hard edges directly. It was replaced by self-contained upper and lower bounds. Curve algebra, closed form of D, monotone T and both end laws found and certified. Some false alarms in the test program (grid at |q|=1, rounding ties, double precision near B=2) were fixed in the test, and its final run has 0 failures.
- 2026-12-27 20:43 UTC. Full proof written. One step was corrected while writing: the extension of the potential outside the support is capped in |x|-X, since a constant clamp is not Lipschitz at half time.
- 2026-12-27 20:47 UTC. Two checks added to the checker (positive denominator in the T formula, no constant term in T at large B). Prior-work search repeated: public issues, four web searches, papers that cite the two general theorems. Nothing gives the limit.
- 2026-12-27 20:48 UTC. Physical minimum computed up to L = 72 at tau = 1 for inclinations 0.4, pi/3 and 1.3. With D fixed at the proved value, a fit in log(L)/L, 1/L and 1/L^2 leaves residuals below 1e-5.
- 2026-12-27 20:50 UTC. Full checker run saved: all six claims pass, exit code 0. Deliverables written.
- 2026-12-27 21:07 UTC. Revision after an independent read of the report, which found no fatal problem and listed points to fix. Public issue search repeated: no issue on this problem.
- 2026-12-27 21:07 UTC onward. Proof: condition (C4) now asks for locally uniform convergence, and Section 5.4 proves it. The regularity and positivity of the trial densities in Proposition 3.3 are stated as (Q1) to (Q3) and proved. The lower bound for U_j in Lemma 1.2 has a full proof with an explicit constant. Step (v) of Lemma 5.4 is written out.
- Same session. New numerical test of inequality (3.6) with the certificate itself. At cut-off 0.1 the gap per N^2 did not shrink with N. This was checked: it is the cost of the fixed cut-off, which falls only like the power 2/5 of the cut-off. The extrapolated constant agrees with exact determinants within 0.005 at tau^2 = 1/4, 1, 4.
- Same session. Claim 6 sharpened: eight degrees in place of five, tolerance 1e-11 in place of 1e-5, and a direct quadrature of formula (6.1) with tolerance 1e-10. A first try with odd degrees failed, because the quadrature rule in the checker needs an even number of nodes. The checker now asserts this.
- Same session. README: a paragraph on the slow convergence of the physical minimum, and a plain statement of what is not checked by a machine.
- 2026-12-27 21:15 UTC. Full checker run saved after the revision: all six claims pass, exit code 0. README, proof, result file and log updated.
