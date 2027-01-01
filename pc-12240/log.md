# Log
- 2027-01-01 15:06 UTC. Read the problem entry. No earlier issue names this problem.
- 2027-01-01 15:11 UTC. Sources read and searches done. Found a sharpness remark without proof, and no proof above 1/6.
- 2027-01-01 15:11 UTC. Numerical test of the relative flux near the contact point agrees with the flat-strip constant. First run had NaN rows from a quadrature node, fixed in a second script.
- 2027-01-01 15:11 UTC. First test of the comparison lemma was under-resolved and showed nothing. The second test agrees with the Hopf-Lax value.
- 2027-01-01 15:12 UTC. Wrote the plan. Decision: attempt the full nonexistence proof.
- 2027-01-01 15:15 UTC. Public issue search: no issue on this problem. Worked out the proof. The penalty argument for following the contact was replaced by a minimum over a moving interval. The lag estimate follows from concavity, without asymptotics.
- 2027-01-01 15:18 UTC. First run of the checker failed in claims 3 and 4, because quadrature nodes fell on singular points through rounding. Coordinates relative to the contact point fixed this.
- 2027-01-01 15:19 UTC. Added a 50 digit test of the lag estimate at very small distances, where its main term dominates. It holds with room.
- 2027-01-01 15:20 UTC. The prior-work search reports the answer as asserted without proof in arXiv:2509.01687 and no proof anywhere. Fresh web searches (papers, theses, personal pages, Zenodo) found no proof. The list of citing papers could not be loaded in this repeat.
- 2027-01-01 15:25 UTC. Wrote the proof for general gamma. Checked each lemma at the ends of its parameter range. All claims of the checker pass. Public issue search repeated: still none.
- 2027-01-01 15:26 UTC. Second test of the lag with separate code (mpmath quadrature at 30 digits, datum |x|^b): the lag divided by h^(1-2alpha) is above the constant c in all 12 cases. Public issue search repeated. Deliverables final.
- 2027-01-01 15:38 UTC. Revision after an independent report. It found no error in the proof. It listed five minor points, all addressed.
  (1) Solutions of contour equations: Proposition 9 now proves that they are covered, including tangential terms.
  (2) Hausdorff continuity: the sketch is replaced by a full proof (Lemma 8).
  (3) The sentence of arXiv:2509.01687 that states the answer without proof is quoted at the top of the README and of the proof, and in the result text.
  (4) Inequality (5.1) is stated with its sharper constant. The weaker one is used, so no later constant changes.
  (5) The open part now says that no growth rate of the curvature norm is given.
- 2027-01-01 15:38 UTC. Reran the checker: all six claims pass, output unchanged. The program itself was not changed. Public issue search repeated: no issue on this problem.
