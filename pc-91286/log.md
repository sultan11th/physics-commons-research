# Log

- 2026-12-28 11:39 UTC. Read the statement and the comment thread. No earlier answer was posted.
- 2026-12-28 11:44 UTC. Beam search over run lengths up to 60 changes. Mean transmission falls with a slope of 14 to 16.6 changes per unit of log(1/T). This is numerical evidence only.
- 2026-12-28 11:48 UTC. Tested the split identity, the tilted measure and the resulting lower bound on 400 words. No violation. The grid means of the density were off by up to 2e-3, attributed to aliasing.
- 2026-12-28 11:49 UTC. Repeated the identity and the vanishing low modes in exact rational arithmetic on 60 words. All exact.
- 2026-12-28 11:50 UTC. Wrote down the full argument for strict inequality with the constant 1/log(9/8) + 1/log 2 = 9.932882.
- Dead end. An argument by energy per dyadic scale and compactness was dropped because clusters of short runs and a rigidity step stayed open.
- 2026-12-28 11:58 UTC. Prior-work search finished: papers, citing papers, public issues, theses, GitHub, Zenodo and web pages. No earlier statement or proof of the strict inequality was found. The density formula and the majorant are known and will be cited.
- 2026-12-28 12:10 UTC. Entry covers the whole second session, which started at 11:58 UTC. Derived every step of the argument again by hand. Replaced the cited majorant by a short direct proof (Lemma 4). Extended the theorem to every impedance ratio.
- 2026-12-28 12:10 UTC. Wrote the exact checker. Its first run failed at claim 1, because the printed interval for the balance point 0.8547556... was wrong. The interval was corrected. The theorem was not affected. An ad hoc padding factor in claim 5 was replaced by outward rounding.
- 2026-12-28 12:10 UTC. Independent transfer matrix test on 1853 prefixes and a numerical attack on Lemmas 4 and 5 with 235 densities (15 more skipped, peaks too sharp for the grid). No violation beyond rounding (1.3e-15).
- 2026-12-28 12:10 UTC. Side probe, not used. Replacing single changes by scaled clusters in the known construction lowers the upper value numerically from 33.71 to about 30.4 (longest clusters, about 100 changes) and then levels off. This was not proved and is not claimed.
- 2026-12-28 12:10 UTC. Repeated the search for earlier answers (public issue search, citing papers, thesis, personal pages, web). None found.
- 2026-12-28 12:28 UTC. Revision after an independent review, which confirmed the result and listed smaller points. All were addressed.
  - Claim 4 contained a comparison of two forms of the same expression, which could not fail. It was replaced by rigorous step sums for the two integrals of the proof, with a control that must fail.
  - Claims 1 and 6 tested constants only. They now also certify N G_N > 10^6 at an explicit length for nine explicit designs below the constant. A design above the constant serves as a control. The limit argument for all designs is still a written proof.
  - Claim 5 now includes words with up to 46 changes (before, at most 13).
  - The numerical test of Lemmas 4 and 5 used a grid on the circle and had skipped 15 words with very sharp peaks. It was rewritten without a grid. All 250 words are tested and none is skipped. The rounding allowance is now stated in its output.
  - Test words are built with integers only. Authors were added to the source list. The row case of Lemma 1 was reworded. proof.md has a new section 6 that derives the error allowances of the checker.
