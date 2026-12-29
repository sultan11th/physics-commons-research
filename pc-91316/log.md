# Log

- 2026-12-28 13:58 UTC. Started. Read the problem statement and its sources.
- 2026-12-28 14:00 UTC. Local minimisation reproduced the known minimum 2.3795273174 nats. A second-order lower bound on balls failed at the known minimiser.
- 2026-12-28 14:01 UTC. Adding the sphere constraint as a multiplier repaired this. A floating-point branch and bound over the reduced domain then closed with no cells left (681,143 cells). This is not yet rigorous.
- 2026-12-28 14:03 UTC. Stress tests of the bound passed. Runs with a raised threshold did not close within 25 s. The public literature search found no proof in dimension 4.
- 2026-12-28 14:04 UTC. Triage finished. Next step is a rigorous version with outward rounding.
- 2026-12-28 14:13 UTC. Prior-work search finished. No proof in dimension 4 was found. One 2015 thesis on the topic is restricted and was not read. A December 2026 preprint claims that all SICs in dimension 4 are equivalent.
- 2026-12-28 14:16 UTC. Rewrote the second-order bound without case distinctions (exact tangential term and Jensen's inequality). The floating-point search closed faster and also for the stronger target H >= H_min + c T^2 with c up to 0.05.
- 2026-12-28 14:17 UTC. Local minimisation of (H - H_min)/T^2 gave about 0.06165 as the best possible c. Chose c = 1/20.
- 2026-12-28 14:19 UTC. Polished the minimizer to 45 digits. Wrote the certificate (718,624 bound cells, 4,586 local cells, 6,058 outside cells).
- 2026-12-28 14:22 UTC. First version of the checker with outward rounding. All cells passed. Claim 4 failed only because its printed digits were still placeholders. The digits were then filled in from the enclosure.
- 2026-12-28 14:24 UTC. Checker passed on one core in 33 seconds. Random tests of the lemmas with separate code passed for three seeds.
- 2026-12-28 14:26 UTC. Second search for prior work (papers, theses, web pages, citing papers, public issue search). No proof in dimension 4 was found.
- 2026-12-28 14:27 UTC. Wrote the proof and the README. Made every printed bound in the checker a tested or outward-rounded number, then ran the checker again.
- 2026-12-28 14:28 UTC. Final run of the checker passed. The search program reproduced the certificate exactly. Public issue search repeated, no result on this problem. Wrote the result file. Verdict: candidate.
- 2026-12-28 14:44 UTC. Revision after an independent read of the report. No claim, number or lemma changed. The checker now rejects certificate data of a wrong type or range. Before this, an array of signed codes with a negative entry could drop a cell without notice (the published certificate never had such entries). Three negative controls were added for this. The first of them was confirmed to be accepted by the old version and rejected by the new one.
- 2026-12-28 14:44 UTC. Opened the seminar slides of A. Szymusiak from October 2015 and added them as a source. Quoted the open statement of arXiv:1402.0602 and explained how it relates to the question. Stated the rounding assumption explicitly.
- 2026-12-28 14:44 UTC. Full checker run passed on one core in 33 seconds. Apart from the new controls its output equals the earlier one. The proposal thread has only the automatic reply, and no public issue names this problem.
- 2026-12-29 02:02 UTC. The proposer's repository holds a solution with the same main answer, public since 28 December, 20:24 UTC. Added the comparison to the README, the report and the sources. No claim, number or proof changed.
