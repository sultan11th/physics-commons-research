# Log (UTC)

- 2026-12-24 22:18. Read the problem entry. No earlier issue names the problem. Opened the posing paper.
- 2026-12-24 22:20. Reduced the question to three graph states (W5, BW3, W7) by closure under local Cliffords and Pauli measurements and
  Bouchet's theorem. Wrote the Z-basis amplitudes as principal Pfaffians. Least-squares fits solve every circle graph tried
  (P4, W4, C5, C6, C7) and never solve W5, BW3, W7 or the prism.
- 2026-12-24 22:21. Checked the Pfaffian lift in the full Fock space for three sites (deviation 2.4e-16). Fixed a hub gauge.
  The fan K1+P4 has no freedom left modulo gauge.
- 2026-12-24 22:22 to 22:26. Dead end: Groebner bases on Gram minors with too many quartic generators did not finish.
- 2026-12-24 22:27. Enumerated the fan solutions from 8446 converged starts: 57 Gram matrices, all with Gaussian-integer entries.
- 2026-12-24 22:28. Glued five copies around the rim of W5. Ten candidates of rank at most 3 remain. All ten break the
  amplitude on the five rim vertices, so W5 is excluded if the list of 57 is complete.
- 2026-12-24 22:29. BW3 has no locally equivalent form with a dominating vertex. All 14 local classes of its one-vertex deletions
  that have such a form are rigid. Two newer papers on circle graph states do not address the question.
- 2026-12-24 22:30. Found a sign error in the branch formula for triples with one edge. The first Groebner runs in null coordinates used it
  and are void. The enumeration and the gluing did not use the formula.
- 2026-12-24 22:31. Reran with the corrected sign, modulo 32003. 149 of 160 branches finished, each empty or zero-dimensional.
- 2026-12-24 22:35. Three more branches finished, all zero-dimensional (152 of 160). Stopped the last 8 after about 3 minutes without a result.

- 2026-12-24 23:43. Prior-work search. No public source found for the converse. The forward direction and the matching-state case are known (arXiv:2510.05557). The three papers listed as citing it do not address the converse. The public issue search returned no issue.
- 2026-12-24 23:44. Found an open question in arXiv:2603.08847, Section 1.2.2 (SLOCC closure of circle graph states) that the converse would likely answer. A Zenodo note on LOCC preparation from circle graph states (record 24800726) appears in a search index but was removed from Zenodo on 2026-12-18. Its text was not read.
- 2026-12-25 02:21. Public issue search: no issue on this problem. Session start.
- 2026-12-25 02:23 to 02:34. New gauge for the five-cycle (locally equivalent to the fan). Non-edges are rank-one blocks, so few branches remain. Groebner bases over Q finished for 15 of 16 branches (84 solutions, all over Q(i)). One branch was slow and was stopped later.
- 2026-12-25 02:38 to 02:40. One-site extension is linear in the rank-two matrix of the new rows. W5 and BW3 are excluded for the 84 solutions.
- 2026-12-25 02:41. A pendant or twin site leaves free parameters, so those orders cannot be used for W7. Several rigid orders exclude W7.
- 2026-12-25 02:42. Hand reduction of the five-cycle to 64 small systems. All are solved in seconds and give 97 solutions, including the slow branch. The 84 earlier solutions are among them.
- 2026-12-25 02:43. Bouchet's list confirmed for all graphs on at most 7 vertices by an exhaustive table.
- 2026-12-25 02:45. First full run of verify.py: all claims pass.
- 2026-12-25 02:47. Separate cross-check passes. The 97 solutions reproduce exactly the 57 numerical Gram matrices of the fan. Trace identities added to the checker and full rerun: all claims pass.
- 2026-12-25 02:50. Fresh search for prior work, including a TQC 2026 extended abstract. No converse found.
- 2026-12-25 03:04 to 03:07. Revision after a referee report, which found no fatal problem.
  Changes: `--save DIR` now creates the folder. Bouchet's paper is cited directly with a note that it could not be opened, and the three graphs are now backed by Figure 1 of Geelen and Oum and by the Fano remark in arXiv:1504.04299. The proof now shows that a Gaussian vector is always a physical Gaussian state.
  README and proof say that completeness of the lists rests on the exact solver only. New exact test: the 97, 129 and 65 solutions are pairwise gauge-inequivalent. The relation of 97 solutions to 57 Gram matrices is explained (2 x 40 + 17) and printed by the cross-check.
  New numerical evidence: random starts over every parent matrix find exactly the stored 129 and 65 extensions. Non-universality is explicitly not claimed as new.
- 2026-12-25 03:07. Full rerun of verify.py: exit code 0, all claims and controls pass, 95 seconds, and the certificates are identical to the stored file. The cross-check passes too.
