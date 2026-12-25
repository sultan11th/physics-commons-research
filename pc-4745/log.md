# Log

- 2026-12-25 07:21 UTC. Read the problem entry. No earlier solution is listed.
- 2026-12-25 07:28 UTC. Read the posing paper and the progress paper. The conjecture is stated after Corollary 1.7 of arXiv:2012.04054. Two web searches found no answer.
- 2026-12-25 07:28 UTC. Finite checks for a counterexample with N = 6 and the group PGL(2,5): induced representation, sign multiplicities, ring puzzle,
  lattice energies and generic embedding in R^4. All passed. A hand count of the multiplicity (7) was wrong. The computed value is 10.
- 2026-12-25 07:29 UTC. Lattice check at large penalty and of the one-body matrices. The splitting falls like 1/U and the matrices are scalar to rounding.
- 2026-12-25 07:29 UTC. Wrote the plan. Verdict: attempt, by counterexample.
- 2026-12-25 13:41 UTC. Prior-work search: web, arXiv papers, citation lists, Zenodo, GitHub and a personal page. No proof and no counterexample for operators with a Laplacian and local potentials.
  The closest result is arXiv:1010.2717 (finite-dimensional fermionic Hamiltonians blind to 2-body operators). It leaves the Laplacian case open. Public issue search: no entry.
- 2026-12-25 13:41 UTC. Dead ends: the citation list of arXiv:1010.2717 could not be loaded (rate limit). OpenAlex gave no usable result.
- 2026-12-25 17:21 UTC. Session start. Public issue search: 0 issues.
- 2026-12-25 17:23 UTC. Dead end: for N = 6 with [2,2,2] blocks only, sgn first occurs for five excited blocks and then only once, so the ground level is not of the wanted kind. One [4,2] block avoids this.
- 2026-12-25 17:28 UTC. Better construction than planned: four [2,2,2] blocks and one [4,2] block give a 3-fold ground level. An extra two-well block gives a 3-fold first excited level in the same operator. Dimension 15 instead of 24.
  Deep wells at the home sites remove the need to prove that the allowed region has no extra components, and allow R^3 per puzzle block instead of R^4.
- 2026-12-25 17:29 UTC. First run of the checker: two claims failed because of the check itself. The annulus check asked for a stronger inequality than the proof uses (corrected to "not far").
  The negative control had a one-dimensional space, where every operator is scalar (replaced by a control with multiplicity 2). After that all six claims pass.
- 2026-12-25 17:30 UTC. Repeated prior-work search (three web searches, one of them for personal pages and Zenodo, one for the representation argument, and the citation list of arXiv:1010.2717). No proof and no counterexample found.
- 2026-12-25 17:34 UTC. Proof written and re-read line by line. Final checker run passes. Public issue search repeated: 0 issues.
- 2026-12-25 17:46 UTC. Read a referee report on this folder. It found no gap in the proof and listed six points of text and checking. Public issue search: 0 issues.
- 2026-12-25 17:47 UTC. Extended claim 4 of the checker. The list of coincidences skipped the 33600 singular systems (a repeated edge). They are now solved exactly: 1536 have solutions, and all of these lie in the allowed set. All six claims pass.
- 2026-12-25 17:48 UTC. Text corrections. The reading of "repulsive" as w >= 0 is stated, and that the example is not decreasing in the distance. The title now says "at first order". The scope of the program and the existence-only nature are stated.
  Three log entries that carried a time range, and one that had no time, now carry single times taken from the time stamps of the files made in those steps.
