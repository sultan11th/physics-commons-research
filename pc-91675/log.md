# Log

- 2026-12-28 23:52 UTC. Read the problem statement and its review thread. No earlier results exist.
- 2026-12-28 23:56 UTC. Opened the sources and ran a public literature search. The question is stated as open in arXiv:2609.26742.
- 2026-12-28 23:56 UTC. First numerical probe. The linear test agreed with the expected rigidity. The smooth one-surface example was invalid because its map was not monotone.
- 2026-12-28 23:57 UTC. Second probe with a smaller shift. The example satisfies the bounce condition and is not quasisymmetric, so force balance is needed.
- 2026-12-28 23:58 UTC. Wrote down a proof outline: bounce condition, analyticity along field lines, quasisymmetry, axisymmetry.
- 2026-12-29 00:06 UTC. Prior-work search. The real-analytic case is already public (F. Chiba, Zenodo, uploaded 23 and 24 December 2026). No source was found for the smooth case on a solid torus.
- 2026-12-29 01:02 UTC. Started the proof session. Public issue search: no solution posted.
- 2026-12-29 01:05 UTC. Read the statements of the rigidity theorems in arXiv:2612.38852, 2612.23286 and 2612.27180 again. Only the first is formulated surface by surface. The other two need a symmetry field that is smooth across the axis. That route was not pursued.
- 2026-12-29. Replaced the derivative of the bounce action by a direct inversion of the drift integrals. Found a short proof of analyticity in time by a localized flow.
- 2026-12-29. First version of the smooth one-surface example used a shift that is not periodic on the torus. Replaced it by a shift per well.
- 2026-12-29. Wrote verify.py. All claims passed. One test in claim 3 was zero by construction. Replaced it by a control with closed field lines.
- 2026-12-29. Repeated the prior-work search (public issues, Zenodo, citing papers, web). No result for smooth omnigenous equilibria found. The arXiv listing query returned nothing and was not used.
- 2026-12-29 01:16 UTC. Wrote proof.md, checked it line by line, ran the test on 12 random members of the explicit family, wrote the remaining files.
- 2026-12-29 01:30 UTC. Revision after an independent report, which found no error in the proof and listed seven points. (1) Title, claim lines and Theorem 4 now say "given arXiv:2612.38852, Theorem 1" and "solid torus with a magnetic axis". (2) README names the Lean formalization that the proposal announces. (3) The publication date of the first Chiba record is corrected from its Zenodo metadata. (4) The Fourier amplitude is printed as 0.012451 and tested against 0.0124. (5) Lemma 4.3 (i) now says why the number of points on a level is bounded. (6) The abstract of Cary and Shasharina 1997 was read through Crossref and is cited. The paper itself could not be opened. (7) The threshold of the linear test is raised from 1e-9 to 1e-5.
- 2026-12-29 01:30 UTC. Ran verify.py again. Exit code 0, all five claims pass. check_output.txt is the new output. Public issue 12368 and the proposer's repository were looked at again. No solution or Lean file for this problem was found.
- 2027-01-01 08:51 UTC. The question was revised on 1 January 2027 and now fixes the class: C^infinity data, no zeros, a magnetic axis, nested surfaces, dense irrational surfaces. The theorems are unchanged. The wording of the question and of the answer was adapted, and the comparison of the drift velocity with equation (9) of arXiv:2211.13367 was added.
