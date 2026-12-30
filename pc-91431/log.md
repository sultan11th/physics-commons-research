# Log

- 2026-12-29 20:54 UTC. Read the problem, the proposal, and the proposers' note. Ran two web searches. They showed no earlier answer.
- 2026-12-29 20:54 UTC. Sketched a proof that the limit exists, through a limit problem with correlated phases. Not yet written in full.
- 2026-12-29 20:54 UTC. Ran scripts/probe.py. The kernel identity and the multiplier test passed. A family of schedules gave an uncertified upper value 2.6728 for the limsup.
- 2026-12-29 20:54 UTC. Dead end: treating the harmonics as independent. Adding a lower frequency reduces the peak in a two-harmonic model, so that approach gives only an upper bound.
- 2026-12-29 21:10 UTC. Prior-work search finished. No public proof of convergence was found. The proposers' note already contains the weak-star limit, the oscillation lemma and the equidistribution of phases, and these must be cited.
- 2026-12-29 21:14 UTC. Public issue search: no issue on this problem. Reworked the whole argument. The order of choices in the reduction was fixed: the finite set of phases comes first, and a second tail cut-off is chosen after it.
- 2026-12-29 21:16 UTC. Convex design of upper profiles. Independent phases with any amplitude reach about 2.274, one correlated third harmonic about 2.152, more correlated harmonics about 2.149 (floating point values).
- 2026-12-29 21:18 UTC. Wrote a rational certificate with 87 cells for the profile with one correlated harmonic.
- 2026-12-29 21:20 UTC. First version of the checker. Two failures: a guessed enclosure of the closed form was wrong because an earlier sum had no tail, and a correction with a steep ramp leaked out of the window at the smallest duration. The enclosure was corrected and the ramp was widened.
- 2026-12-29 21:21 UTC. Linear programs on grids for D from 2 to 6. Approximate values of C(D) between 1.30 and 1.52, consistent with the certified intervals of the note at D = 2, 3, 4.
- 2026-12-29 21:24 UTC. Wrote the full proof and checked it line by line.
- 2026-12-29 21:26 UTC. Repeated the search for prior work (four web searches, citing papers, the proposers' repository). Nothing on this limit. The repository still has one commit.
- 2026-12-29 21:27 UTC. Independent random test of the certified bound passed. Final checker run passed.
- 2026-12-29 21:37 UTC. Revision after the report. No error was found in the proof. Text changes: the README, the proof and the result file now say that the lower bound 1 is weaker than the 1.03696 of the proposers' note and is not new. The index convention in Proposition 3.1 is written out, also for labels with rx < 1. The two unstated facts in Regions II and III of Proposition 5.1 are stated and proved. The dependence of Theorem 2 on Theorem 1 is explicit, also in the output of the checker. The two unopened references and the pending status of the problem are noted.
- 2026-12-29 21:37 UTC. Checker: added a test of the label rotation identity with absent labels and an exact test of the repair function, each with a negative control. The lines of claims 1 to 3 now say that only ingredients are tested. Rerun: all claims pass, exit 0. Public issue search repeated: no issue on this problem.
