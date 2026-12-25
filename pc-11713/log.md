# Log

- 2026-12-25 07:23 UTC. Read the problem entry. No proposal thread, no earlier issue, no accepted result.
- 2026-12-25 07:24 UTC. Read the source papers. The recursion is an empirical proposal, and its proof is named as a challenge.
- 2026-12-25 07:26 UTC. Direct loop count equals the recursion for 737 pairs (m <= 60). Pixel count agrees for 47 pairs (m <= 15).
  Dead end: the first cancellation rule overcounted at the end laps (301 of 737 pairs wrong).
- 2026-12-25 07:27 UTC. Corrected end rule. Agreement for 1153 pairs (m <= 75). Each recursion step holds separately. The structure of the
  three steps holds in all 899 pairs tested (m <= 70). Case 3 algebra checked symbolically.
- 2026-12-25 07:28 UTC. Wrote the plan: attempt a full proof by lap cancellation. Two lemmas and the order-type match still need full proofs.
- 2026-12-25 08:00 UTC. Prior-work search. Searched physics and mathematics literature, citing works, Zenodo, GitHub and personal pages. No public
  proof of the recursion found. Public issue search: 0 issues. Read the full 2021 Theor. Math. Phys. paper: it uses the fitted formula and
  proves no recursion. Dead end: the Springer link gave a web page, so the text was taken from mathnet.ru.
- 2026-12-25 08:00 UTC. Proof session started. Public issue search: 0 issues.
- 2026-12-25 08:08 UTC. Found the rotation code for the turning points (residues of -r+2ns mod 2r). It makes the comparison with the smaller pair automatic
  in all three cases, and only laps shorter than one turn have to be cancelled. Wrote the checker. All claims passed at the first full run. Public issue search: 0 issues.
  Three web searches: no public proof.
- 2026-12-25 08:12 UTC. Wrote the full proof, read it again line by line, and rewrote two unclear passages (level of the deleted segments, band crossings in S3).
  No mathematical error found. Full checker run saved.
- 2026-12-25 08:13 UTC. Final prior-work search (web, Zenodo phrases, GitHub) and public issue search: no public proof, 0 issues. Wrote the result file. Verdict: candidate, full solution.
- 2026-12-25 08:25 UTC. Revision after an independent report, which found no error in the proof and listed four minor points. All four are done.
  (1) README, result file and checker output now say that the exact count for m <= 70 is on the model zigzag Z(m-n,n). README adds that this uses the rotation code.
  (2) Lemma 6 now gives the reason why an open end of an arc component converges to a corner (t_s,t_s).
  (3) The source list has one entry for each source. (4) README says that the general statement rests on the written proof.
  Full checker run repeated, all claims pass, output saved. Public issue search: 0 issues. Verdict unchanged: candidate, full solution.
