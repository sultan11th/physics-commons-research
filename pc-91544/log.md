# Log

- 2026-12-30 22:51 UTC. Read the statement and its review thread. No earlier result on the problem is listed.
- 2026-12-30 22:59 UTC. Checked a variational lower bound for D against the exact resolvent on a period-2 cover. No violation in 200 random trials per rate.
- 2026-12-30 23:00 UTC. Tested an adiabatic test operator on a period-3 cover. Cost over rate tends to 2 as predicted. The gain is 0.4558 with 12 momentum points, against the predicted 0.4775.
- 2026-12-30 23:01 UTC. With 48 momentum points the gain is 0.4751, so the shortfall comes from the momentum grid.
- 2026-12-30 23:02 UTC. Dead end noted: following levels in time leaves unbounded correctors that small adiabatic errors do not control. The static test operator avoids this.
- 2026-12-30 23:15 UTC. Prior-work search finished. No proof of the limit found. The 1995 abstract predicts divergence (exponent 2/3). A 2018 paper with nearly the same model gives a finite limit from nearest-neighbour crossings. Three sources could not be opened: a 2020 thesis, a 1988 article and the full 1995 article.
- 2026-12-30 23:15 UTC. Started the proof. No public issue on the problem.
- 2026-12-30, about 23:20 UTC (time estimated afterwards). Proof closed on paper. Three simplifications: parity removes the mean of the residual, the flow is an exact product, and the gap follows from a Schur complement.
- 2026-12-30, about 23:25 UTC (time estimated afterwards). First run of the checker: claims 4 and 5 failed. Claim 5: the quadrature did not resolve the narrow crossing. After locating the crossing by bisection the gain agrees to 1.1e-6. Claim 4: the grid for the finite differences was too coarse, and then the normalizing integrals were too inaccurate for a tolerance that had been tightened. Both integrations were refined and no tolerance was loosened.
- 2026-12-30, about 23:29 UTC (time estimated afterwards). Found that the proof covers every damping, hence also the noise of arXiv:1812.04166. Added as a corollary.
- 2026-12-30, about 23:31 UTC (time estimated afterwards). Added a test of the full residual formula (6.4) with all five flow pieces. The first version had a tolerance above the size of the residual, so it could not detect an error. Tied to the size of the residual. It agrees to 4.7e-11 against a size of 5e-7.
- 2026-12-30 23:32 UTC. Full run: all six claims pass. Final search for prior work: nothing that proves the limit. Two theses could not be opened.
- 2026-12-30 23:45 UTC. An independent review found no error in the theorem and listed minor points. Public issue search repeated: nothing new on the problem.
- 2026-12-30 23:48 UTC. Revision finished, full run of the checker passes. Milestone 2 is now listed as not addressed. Tcheremchantsev (1998) and arXiv:1009.3212 were opened and cited. The bounds for the bump function now have an analytic proof, checked with intervals. The derivative bounds have explicit powers of the gap (4.2), with a numerical test. Lemma 8 has a table of all terms. Wilkinson's earlier work is listed as not read. The Theorem and its constants are unchanged.
