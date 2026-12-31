# Log (UTC)
- 2026-12-31 08:41 Read the problem, proposal and thread. No earlier answers listed.
- 2026-12-31 08:44 Optimized the limiting problem for 2 to 5 atoms. Best value 0.2518279929 each time, reached with two atoms.
- 2026-12-31 08:46 Tested the second variation, threshold resonances and the multiplier numerically. Read the proposers' note.
- 2026-12-31 08:47 First resonance check in double precision had 8 mismatches in 333 designs. Opened the cited papers.
- 2026-12-31 08:48 A smaller step made it worse (150 mismatches, rounding). Repeated in 50 digits: 332 designs, no mismatch, worst relative error 5e-11.
- 2026-12-31 08:49 Wrote the plan. Proof of finite support is sketched, two steps are still open.
- 2026-12-31 09:11 Prior-work search in papers, citing papers, public issues, theses, GitHub and Zenodo. No source answers the question. Nearest precedent is Theorem 5.2 of arXiv:1308.1943, for another functional.
- 2026-12-31 09:11 Start of the main session. Public issue search: no submission on this problem.
- 2026-12-31 09:50 Tested positivity of the dilation derivative S at budget 1/L with closed identities, relaxations, critical points with 2 to 4 atoms and deformations. No proof. The largest value found with S <= 0 is 0.2437 against 0.2518.
- 2026-12-31 09:56 Computed the best designs for larger budgets. A third mass helps from about theta = 3. This led to the rate law for budget theta/L.
- 2026-12-31 10:00 Tested every step of the lower bound on 1500 random designs. No violation.
- 2026-12-31 10:07 Wrote the proof of the rate law with explicit constants, and a finite support criterion for maximizers with finitely many bound states.
- 2026-12-31 10:13 Tried to bound the maximum at budget 3/(4L) by a relaxation with three moments of the projected test vector. Values e*J: 0.712, then 0.690 and 0.684 with extra constraints. Needed 0.659. Dead end.
- 2026-12-31 10:15 First runs of the checker. Fixed two bugs in it. A target taken from the search code was too large by 4e-6. The interval value and the lattice formula agree with each other, so the search values were recomputed.
- 2026-12-31 10:18 Repeated the prior-work search (citing papers, theses, web pages, general theorem). Found public issue #15916, posted at 10:14 UTC. It proves a stronger finite support criterion than ours and the comparison between budgets that we had also derived. Both were removed from our claims and are cited.
- 2026-12-31 10:24 Relaxations that couple the ground state and the other states at budget 1/L. Values e*J with S <= 0: 0.677 in one run, but 0.688 with three atoms and 0.690 with three states. Needed 0.6845. Dead end.
- 2026-12-31 10:28 Added the exact conditions for S = 0. One run used a wrong cap and was discarded. With the correct cap the search gave J = 0.2448 for two states and 0.2601 for three. Needed below 0.2518. Dead end. The case theta = 1 stays open.
- 2026-12-31 10:29 Final public issue search and deliverables.

- 2026-12-31 10:40 UTC: Looked again at the case S = 0 that the finite support criterion of #15916 leaves out. Proved Theorem C: S = 0 and at most two bound states imply finite support. Added section 6 of proof.md and claim 6 of verify.py. For three or more bound states the degree count gives no contradiction, and no other argument was found. The question at θ = 1 stays open in that scenario.

- 2026-12-31 10:41 UTC: Compared the margin of the inequality of section 7 over other budgets. It is largest near m = 3 (about 3 percent, from search values), so a smaller budget does not make it easier. Repeated the web search for the finite support theorem and the public issue search. No public result gives Theorem A or Theorem C. Only issue #15916 is posted on this problem. Final state: partial result.

- 2026-12-31 10:57 UTC: Revision after a report that found no fatal problem and five minor ones. (1) Title, README and result now lead with the rate law and say in the first line that the question at θ = 1 is not answered. (2) The statement at a fixed budget no longer depends on #15916: section 6 now also proves the case S > 0 for finitely many bound states (a result of #15916, credited there). What needs #15916 in full is named, and the condition S = 0 is stated. (3) The budgets at which Corollary A excludes K = 1, 2, 3 are given in numbers. (4) Lemma 0 is written out in full for general θ. (5) The truncation of the table in section 8 is explained.
- 2026-12-31 10:57 UTC: Checker extended. Claim 5 also compares lattice and continuum on 10 random designs. Claim 6 also tests the second variation estimate (6.2). The first version of both new tests failed. The first used an evaluator for designs that start at 0 on designs that do not (fixed by rescaling), the second asked for an error ratio that is wrong when the leading error coefficient is small (replaced by a test of the coefficient). All six claims pass. Public issue search: only #15916, now accepted as a partial result.
