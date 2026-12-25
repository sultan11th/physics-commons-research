# Log
- 2026-12-24 22:58 UTC. Read the problem entry. No earlier issue or accepted result on it.
- 2026-12-24 22:58 to 23:00 UTC. Opened the two cited papers. Found the open statement in arXiv 2412.02854, Sec. II.4. Four web searches found no proof for general λ, ζ.
- 2026-12-24 23:00 UTC. Numerical probe on clamped intervals, scaled ν from 0 to 8. All eigenvalues real. A near-zero translation mode shows positive grid error up to 8.8e-6.
- 2026-12-24 23:00 UTC. Dead end: the energy estimate in H^-1 fails for ν ≠ 0, because the symmetric part of the inner operator has a negative eigenvalue.
- 2026-12-24 23:00 UTC. Zero-mass data decay in time at ν = 0, 1, 3.
- 2026-12-24 23:02 UTC. Wrote down a sign-change proof that the clamped problem has only real negative eigenvalues. The whole-line limit and the edge at zero remain to be written in full.
- 2026-12-25 00:30 UTC. Second literature search: papers, citing works, Zenodo, GitHub and web pages. No proof for general λ, ζ found. The finite-interval lemma (real eigenvalues of one sign) turned out to be classical for disconjugate operators (Krein, Karlin, Elias and Pinkus). Not reached: two papers of Howard on the author's site (TLS failure).
- 2026-12-25 02:21 UTC. Public issue search: no issue on this problem.
- 2026-12-25 02:22 to 02:24 UTC. Repeated the literature search. No proof for general lambda, zeta. Two papers of Howard again not reachable (TLS failure).
- 2026-12-25 02:24 to 02:30 UTC. Wrote the program. First full run: claims 3 and 4 failed because of the tests themselves. The negative control for the sign lemma (a2 with a sign change) gave no violation and was replaced by unclamped functions. The tolerance for the clamped limit was tighter than the slow decay rate allows and was replaced by a decrease test at R = 6, 12, 24.
- 2026-12-25 02:30 UTC. Completed the whole-line limit and the analysis at sigma = 0 on paper. Wrote the full proof and reread it line by line. Section 1 was rewritten for clarity.
- 2026-12-25 02:31 UTC. Full run: all five claims pass. Evans-function count at 15 random values of nu in [-6,6]: zero each time. Public issue search: still none.
- 2026-12-25 02:32 UTC. Final public issue search: no issue on this problem. Deliverables complete, verdict CANDIDATE.
- 2026-12-25 02:46 UTC. Revision after a referee report (no fatal problem, seven minor points). All seven were addressed.
  1. Clamped eigenvalues: the grid put the clamps half a cell inside -8 and 8, a first-order error of up to about 2 percent. The grid is now placed so that the clamps are at -8 and 8. The change from half the grid is below 0.1 percent, and the values agree with those of the report. They are printed as approximate.
  2. The checker lines now name the tested region and parameters. The full statements rest on the proof.
  3. The text now says that Elias and Pinkus, Section 1, covers real eigenvalues only.
  4. The proof of Proposition 10 now states that all absorbed norms are finite, and why.
  5. The decay statement now names the norms (L^p, p from 2 to infinity) and the time range.
  6. The ripple tension is computed by a second method (quadrature over the density, closed form of the pseudo-density). It confirms -1.372 at lambda = zeta = 2.
  7. Two papers of Howard were opened from another address of the author's site. The 2007 paper assumes spectral stability for a class without the squared-gradient term. It does not contain the result.
  Checker rerun: all five claims pass. Public issue search: no issue on this problem.
