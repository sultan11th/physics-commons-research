# Log

- 2027-01-01 11:52 UTC. Read the problem statement and the discussion. No earlier solution is listed.
- 2027-01-01 11:55 UTC. Read the source of the conjecture and the follow-up paper. The bound is proved there only under sum-of-squares hypotheses.
  Three web searches found no counterexample.
- 2027-01-01 11:55 UTC. Exact rational test of a four-dimensional quartic potential at K=2, k=1. All constraints hold, the 45 by 45 moment matrix is
  positive definite at 12 sampled pairs (E,T), and the second momentum moment equals (E+T)/3. The proof for all large T is still to be written.
- 2027-01-01 11:55 UTC. Floating point rank test for the zeros of composed Robinson sextics, as preparation for larger k. Full rank for k=2,3,4.
- 2027-01-01 11:57 UTC. Wrote the plan. Larger k has one open step and was not tested further.
- 2027-01-01 12:02 UTC. Found a proof for every k: duality plus leading symbols, with the Robinson form pulled back by a Chebyshev map and a lower term that vanishes at the same zeros.
- 2027-01-01, between 12:02 and 12:05 UTC. Explicit sextic in d=3 at k=1 tested in floating point. Dead end for eps=0.03 and larger with the product ansatz. eps=0.01 works.
- 2027-01-01 12:05 UTC. Full floating-point construction at k=2 (D=12, K=7, matrix size 1716). Constraints solved, smallest eigenvalue about 1e-6 at unit diagonal, for eps from 1e-12 to 1e-6.
- 2027-01-01, between 12:05 and 12:09 UTC. Simplification: the two kinds of leading symbols never have the same degree, so one planned hypothesis on the lower term was dropped.
- 2027-01-01 12:09 UTC. Exact checker passes all claims and controls. Repeated the search for prior work (citing papers, public issues, theses, web pages). No counterexample found elsewhere.
- 2027-01-01 12:13 UTC. Wrote the proof, README, sources and result. Final public issue search: nothing on this problem.
- 2027-01-01 12:24 UTC. Started a revision after a referee report with seven minor points and no error in the proof.
- 2027-01-01, between 12:24 and 12:27 UTC. Reduced the smallness condition on eps to forms in q alone. Exact certificates then give explicit eps for k=1,2,3,4. Larger values (10^-4 at k=2, 10^-6 at k=3) failed with the same construction, which does not show that they are not admissible.
- 2027-01-01, between 12:24 and 12:27 UTC. Extended the explicit sextic at k=1 from sampled T to all T >= 10+2|E|, by an exact bound over the whole range of (1/T, E/T).
- 2027-01-01 12:27 UTC. Checker extended by claim 5 and the all-T part of claim 4. Printed bounds are now rounded outward (17.1664 instead of 17.1665). All claims pass in about ten seconds.
- 2027-01-01, between 12:27 and 12:30 UTC. Proof: self-adjointness and compact resolvent are now proved instead of quoted. Added the comparison with Keren's remark on deg V = 2K, and the origin of the leading-form method (Netzer, Powers and Scheiderer). README title now says "there is an H".
- 2027-01-01 12:30 UTC. A changed certificate file makes the checker fail, as it should. Public issue search repeated, nothing on this problem.

- 2027-01-02 01:38 UTC. The question was edited on 2027-01-02 at 01:37 UTC after a public review. It now starts at k=2, because the review gives a counterexample for k=1. Theorem 1 covers every k from 2 on, so the answer to the new question is unchanged. The k=1 examples are now marked as side results, and the review is named. No mathematics was changed.
