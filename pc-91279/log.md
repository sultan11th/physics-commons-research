# Log

- 2026-12-28 07:17 UTC. Read the problem and the public issue search. No earlier answer found.
- 2026-12-28 07:20 UTC. Compared the exact spectrum with an explicit quantization rule for n up to 128000. The phase and weight errors fall roughly like 1/n.
- 2026-12-28 07:21 UTC. Dead end. The closed-form outer mode without a cutoff has an error of order one, because of an endpoint term.
- 2026-12-28 07:22 UTC. With a smooth cutoff the outer mode agrees with exact eigenvectors, with error about n/k^2.
- 2026-12-28 07:23 UTC. Decided to attempt a proof by explicit approximate modes and Poisson summation. The middle zone and the full gluing are not tested yet.
- 2026-12-28 07:33 UTC. Finished the prior-work search. No public statement or proof of the simultaneous limit was found. The fixed-return limit, the iterated limit and the Poisson step are already in the proposal text. One thesis text could not be opened.
- 2026-12-28 07:36 UTC. Found an exact change of variable that turns the matrix problem into a real Schrodinger equation with two double turning points. This removes the separate middle zone of the plan.
- 2026-12-28 07:45 UTC. Tested the glued approximate modes for n up to 16000 and the sharp mean-square law for log n up to 200000. Both agree with the predictions.
- 2026-12-28 07:51 UTC. First full run of the checker. Claim 2 failed, because its common bound 2.0 was too loose for its own negative control (a coefficient wrong by 10 percent gave 0.99). Replaced it by one bound per energy.
- 2026-12-28 07:53 UTC. Faster evaluation of the exponential sums, same printed digits. All five claims pass in 45 seconds.
- 2026-12-28 07:56 UTC. Wrote the full proof. Reread every step and tested the lemmas at large energies, the main integral and the first correction by direct quadrature.
- 2026-12-28 07:57 UTC. Repeated the public issue search and ran three web searches. Nothing public gives the simultaneous limit. The repository of the proposers still had one commit at 07:51 UTC.
- 2026-12-28 08:12 UTC. Started the revision after a review report. It found no fatal problem and listed seven smaller points.
- 2026-12-28 08:14 UTC. Replaced the thresholds of claims 2 to 5, which had been chosen after a first run, by criteria computed from the proof. Added energies and a phase that were not used before. Added a test of the explicit two-order error formula and interval enclosures for the constants of Theorem C.
- 2026-12-28 08:15 UTC. Compared the live text of proposal issue 11265 with the version answered here. They are identical. The repository of the proposers still has one commit.
- 2026-12-28 08:16 UTC. Two failed runs of the revised checker. A new stopping rule for Newton's method was below the rounding level, and the outward rounding of printed intervals raised an error. Both are fixed. No printed test value changed.
- 2026-12-28 08:17 UTC. Proof: stated the range of Lemma 3(c), wrote out the derivative matching in Lemma 4, and gave the uniform stationary phase argument for (7.2) in full. Added a remark on the small energy window. All five claims pass.
