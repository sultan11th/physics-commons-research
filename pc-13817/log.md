# Log (UTC)
Times come from the system clock or from the modification times of the files written in that step.
- 2026-12-24 22:29. Read the problem entry and the source paper. No earlier solution was listed in the inputs.
- 2026-12-24 22:31. Reduced real points of an orbit to symmetric stabilizer elements. First enumeration returned an empty group because
  of negative Smith pivots. Fixed. Orders are 16, 64 and 192.
- 2026-12-24 22:35. Ranks and second-order obstructions in floating point: every real point found is isolated. Dead end: covariant maps on
  three copies do not force the block form of the stabilizer. Replaced by a hand proof on product states of maximal overlap.
- 2026-12-24 22:37. Independent random search for real points never exceeds the enumerated counts.
- 2026-12-24 22:38. First assessment written. Exact arithmetic is still to be done.
- 2026-12-24 23:40. Prior-work search finished. The question is still stated as open in arXiv 2610.16673v2 and in its companion repository. No answer was
  found in papers, web pages, Zenodo, GitHub or the public issue search. The principle behind the reduction to symmetric stabilizer elements is
  standard Galois cohomology and will be cited.
- 2026-12-24 23:42 to 23:46 (file times of the first kernel computation and of `certificate.json`). New route: work at the representative with the antiunitary involution. Exact kernels: 11 word-phase directions, and 3 extra lines in six
  classes. Symmetric maps never permute the words. The group action on word phases reproduces 8 and 12 classes. Result extended to the full complex families.
- 2026-12-24 23:52 (file time of the stored checker output). Exact checker finished, all six claims pass in 38 s. Tampered input fails. Independent random test: 4143 starts, 275 real forms, none outside the
  theorem, 101 perturbation trials all return to the orthogonal orbit. Second-order step rewritten with an elementary estimate instead of the curve selection lemma.
- 2026-12-24 23:55. Repeated the search for prior work (three web searches, public issue search with 0 issues). The source paper still lists the question as open. Deliverables written.
- 2026-12-25 00:10 to 00:11. Revision after a referee report that found no fatal problem. The independent random test now prints more digits and was run again. It is limited by time,
  so the counts changed slightly: 4147 starts, 276 real forms, none outside the theorem, 102 perturbation trials, largest misfit 1.044e-06.
- 2026-12-25 00:12. The checker now prints the kernel dimensions of the real forms for all twenty classes. Run again: all six claims pass in 38 s.
- 2026-12-25 00:12. Proof text corrected: a type in Remark 4 of Section 8, the dimension count behind the slice, a sentence on non-unique decompositions, and a note on the real matrix Y. No claim changed.
  Two public issues that were only screened for overlap were removed from the source list. Public issue search: 0 issues on this problem.
