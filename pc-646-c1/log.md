# Log (UTC, 29 December 2026)

- 01:15 Start. Public issue search for PC-646: three issues on block C1 (4695, 8404, 9108), none on the step free energy or the facet.
- 01:17 Read issue 8404 with its proof, and parts of 4695 and 9108.
- 01:21 Downloaded the certificate file of issue 8404. The checksum agrees with the published one.
- 01:24 to 01:35 Wrote a transfer method for the second differences, a branch and bound that needs only the weights, and the diamond decimation. All seven weight families of issue 8404 pass in floating point.
- 01:35 Found the strip lemma. It removes the need for a constant next to the boundary, so the bulk constant is enough for free energies. Proof draft written.
- 01:36 to 02:09 Tried to lower the threshold below 0.4366 with new weights (sequential linear programs with cutting planes and new hyperedge shapes). At beta = 0.4362 the supercriticality margin rose from -0.00041 to -0.00003 but did not become positive, and the feasibility of these weights was tested only by a heuristic search. The complete branch and bound did not close: it was stopped after more than one million nodes for each of five displacements, and after more than 1.9 million nodes for each of them with all weights reduced by 2 percent. Dead end. Nothing from it is used.
- 01:45 First complete run of verify.py, all claims pass.
- 01:48 Tested Lemma 2.1 on 2000 random instances and the strip lemma on narrow strips with a weak boundary layer. No violation. The increments approach the predicted rate.
- 01:49 Reading the proof line by line gave three corrections: the strip lemma now allows a rectangle crossed by a tilted line, the constant for a flipped ring spin is 8 beta (not 6 beta), and the pinning argument for the height of the box is written out.
- 01:52 Repeated the search for prior work (five web searches, citing papers of arXiv:1209.0951, public issues). No earlier result on the step free energy or the facet below beta_c(2) was found.
- 01:55 Tested the duality step of the strip lemma exactly on four small sets. Tested the upper bound of the branch and bound against enumeration on 8000 nodes. No violation.
- 02:10 Public issue search repeated, no new post on this block.
- 02:11 Final run of verify.py, all claims pass in 55 seconds. Deliverables complete.
- 02:23 Read the report of an independent review. It found no fatal problem and listed small edits. Public issue search repeated, no new post on this block.
- 02:24 Edits made. (1) Proposition 4.4 now proves positive magnetization in a neighbourhood of the weights, as Theorem 4.4(ii) of arXiv:1209.0951 requires. (2) The normalization of the step free energy is stated to differ from the printed formula (18) of Miracle-Sole 1994, with the bound in both forms. (3) The units of the facet size are given. (4) The value of 2K + log tanh K at beta = 0.4384 is given as at least 0.000224 in all files, and the checker tests this number. (5) It is stated that the Lean package was not accessed and that no Lean verdict is claimed. The theorems and thresholds are unchanged.
- 02:24 verify.py run again after the edits, all claims pass in 56 seconds. Deliverables updated.
