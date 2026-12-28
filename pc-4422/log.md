# Log

- 2026-12-27 07:58 UTC. Started. Read the problem entry and the one earlier public issue, which claims a partial result.
- 2026-12-27 08:03 UTC. Small-ring spectra of the printed operator agree with the earlier issue at N = 5. First DMRG version had an index
  error, fixed and checked against an independent open-chain calculation at N = 6.
- 2026-12-27 08:06 UTC. Fig. 21 of the source matches minus (P_1 + g P_2 + P_3) with g = 3 + sqrt5 at L = 10 and L = 20, not the printed operator.
- 2026-12-27 08:07 UTC. Dead end: DMRG from product states gets stuck for the printed operator. Random starts give lower energies.
- 2026-12-27 08:18 UTC. Printed operator: effective central charge falls from about 1.1 (N = 20) to about 1.04 (N = 40). Not converged at N = 40.
  Sector minima for N = 5 to 9 follow a one-boson form with a drifting offset to about 5 percent of their spread.
- 2026-12-27 08:19 UTC. Decision: attempt the full question.
- 2026-12-28 06:23 UTC. Prior-work search done. No public identification of the continuum limit of the printed chain was found. The earlier issue is now
  accepted. Its relabelled chain covers most of the Fig. 21 operator. The chiral perturbation argument is due to Cardy (hep-th/9210002).
- 2026-12-28 06:24 UTC. Start of the main session. The public issue search shows one earlier issue, partial.
- 2026-12-28 06:27 UTC. Exact diagonalisation by charge, twist and momentum written and checked against dense matrices at N = 5.
- 2026-12-28 06:31 UTC. Dead end: a one-boson fit with the duality (Q,D) to (-D,-Q) failed on the momenta. The correct duality in this twist convention is (Q,D) to (D,Q). It was then proved for all N.
- 2026-12-28 06:35 UTC. One self-dual boson with a drifting offset fits energies and momenta of all 25 sectors for N = 5 to 9.
- 2026-12-28 06:40 UTC. Charge-conserving DMRG for the closed ring written and checked against exact diagonalisation at N = 8.
- 2026-12-28 06:45 UTC. Parameters fitted to N <= 10 predict the N = 15 and N = 20 energies within 0.01 in N E.
- 2026-12-28 06:47 UTC. Entropies of different sectors do not follow one curve in N, because the constant depends on q/N and d/N. Sizes are now compared at q = d = N/5 only.
- 2026-12-28 06:50 UTC. The ferromagnetic control passes the parafermion test level by level. The interpolation to the antiferromagnetic point shows no missing levels.
- 2026-12-28 06:55 UTC. Joint fit for N = 6 to 40: c between 0.99 and 1.01. A fit with c = 8/7 is worse in every window.
- 2026-12-28 07:02 UTC. Energies and momenta at N = 30 and 40 agree with the predictions. Checker, proof and README written.
- 2026-12-28 07:05 UTC. Self-check: the narrow fit windows contain no right-moving descendants, so their velocities rest on the self-dual radius. Added a separate measurement of both velocities from descendant spacings and a value of c that does not assume the radius.
- 2026-12-28 07:09 UTC. Prior-work search repeated (public issues, four web searches, citing papers). Nothing else found on the continuum limit of the printed chain.
- 2026-12-28 07:20 UTC. N = 11 spectrum complete. It was not used in the fit and all 98 levels up to 6.5 match. Final checker run passes all six claims.
- 2026-12-28 07:36 UTC. Independent review received. It confirms the result and lists nine points. The large rings were not recomputed by the checker, the interval for c was too narrow, and several statements were worded too strongly.
- 2026-12-28 07:37 UTC. Fits without terms of order N^-3 give c between 0.985 and 0.992. The interval for c is now [0.98, 1.01] over ten fits. Ratios of level differences test the radius without a fit.
- 2026-12-28 07:43 UTC. The five D = 0 states at N = 40 and one at N = 20 were recomputed with up to 300 bond states, packed (src/pack_state.py) and stored in states/. The checker contracts them. They replace the single N = 20 state stored before.
- 2026-12-28 07:43 UTC. Correction: one sector was present in two result files and was counted twice in the fits and in claim 4. There are 35 distinct sector minima for N >= 15, not 36. The values of c change by at most 0.0006.
- 2026-12-28 07:46 UTC. Wording corrected: assumption (A) now contains the axis q = d and the assignment of the two weights, the offset is called apparently incommensurate, the exclusion in Section 8 is limited to formula (3) on the grid, the common shift of the N = 40 residuals is stated, the circle form is attributed to our data and arXiv:1407.3790, and claim 6 is a supporting remark. Public issue search repeated, still only #8787. Final checker run, all six claims pass.
