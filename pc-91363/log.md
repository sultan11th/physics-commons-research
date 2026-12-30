# Log

- 2026-12-30 00:55 UTC. Read the problem entry, the proposal and its thread. No earlier issue names the problem.
- 2026-12-30 00:58 UTC. Read the source paper up to its monotonicity and mass transport lemmas. Found a proof idea by induction over time scales.
- 2026-12-30 00:59 UTC. Simulated the one-sided persistence probability, the killed label fraction and the monotone coupling. All agree with the idea.
- 2026-12-30 01:01 UTC. Tested the interval sums used in the induction. They stay bounded. The citing-papers service failed. Web searches found no later answer.
- 2026-12-30 01:02 UTC. Wrote the plan. Decision: attempt a full proof for small trap density.
- 2026-12-30 01:08 UTC. Prior-work search finished. The citing-papers service answered this time. No proof or disproof of the target was found. A 2022 thesis simulates the same rules and suggests that the critical density may be 1.
- 2026-12-30 01:09 UTC. Started the proof session. Public issue search: nobody has posted on the problem.
- 2026-12-30 01:14 UTC. Checked the induction line by line. It closes. Chose the exponent 3/10 and k = 2^25, r = 3^5, so that all constants are exact and no rounding of lengths is needed. Two steps became simpler: any cluster in the middle region can be followed, and traps in the inner region need no case split. Wrote verify.py and proof.md. Repeated the prior-work searches, nothing found.
- 2026-12-30 01:15 UTC. Independent simulation of the box lemma and of the persistence bound, and constants recomputed at 50 digits. All agree with proof.md. No dead ends in this session. Wrote the README and the result file.
- 2026-12-30 01:16 UTC. Final check run passed. Quotations compared with the sources. Verdict: candidate.
- 2026-12-30 01:27 UTC. An independent report found no fatal problem and five minor points. All are handled. (1) The remark on simulations now names p_c and Figure 1 of the source paper. (2) A paragraph in Section 2 of the proof explains why the site-clock construction has the same law as the construction of the source paper. (3) The README and the result file say that no program checks the induction and where to read most closely. The program now also evaluates the sums of Steps 1 and 2 and of Lemma 8 against their bounds, with the exponent 1/5 as a control that must fail. (4) The text says that 10^-27 has no practical size. (5) The README writes h(infinity, t) as the proof does. The theorem and its constants are unchanged. Checker rerun, all claims pass. Public issue search repeated, nobody has posted on the problem.
