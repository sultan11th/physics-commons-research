# Log

- Sun Dec 27 09:43:48 UTC 2026: Read the problem, the proposal and the public partial result (issue 10033). It leaves a strip of c just above one half.
- Sun Dec 27 09:43:48 UTC 2026: Found a three-lane schedule with a positive exponent gap at c = 0.5001, a = 0.8537. Checked the exponents on the integer recursion up to n = 2e8 and the inequalities with interval arithmetic. The switching cycle was checked in log time only. The proof is still a sketch.
- Dead end: a first cycle script started from separations that were too small and gave no useful bound. Replaced by a version that keeps all quantities as logarithms.
- Sun Dec 27 10:26:29 UTC 2026: Prior-work search on papers, citing papers, public issues, theses, GitHub and Zenodo. No source gives returns for c above one half. The closest is the two-lane construction of Zhang and Cui (sections 8 and 9) below one half. The citing list of 2607.28614 and the PDF of the Laulin thesis could not be retrieved.
- Sun Dec 27 10:31 UTC 2026: Main session. Repeated the public issue search. Only issue 10033, no change.
- Sun Dec 27 10:42:57 UTC 2026: Full proof written. The condition on the parameters was simplified to one explicit inequality, which gives a hand-checkable pair (c=0.5001, a=0.86) and a region that covers every a close to c = 1/2. The dust limit is proved directly by a ratio identity, without the escape theorem of the notes.
- Failed first version of the block model: T was smaller than the proof asks for, and the sign of S never changed. A second setting had R too small, so the dust exceeded H at the ends of B and the signs were right for the wrong reason. The final setting uses T and R as in the proof and checks Z/W at the ends of B. The small T is kept as a negative control.
- The first kernel check summed truncated columns. Replaced by full columns.
- Repeated the prior-work search (public issues, citing lists, four web searches, both public repositories). Nothing on returns for c above one half. The citing list of 2607.28614 failed again.
- Sun Dec 27 10:43:26 UTC 2026: Final public issue check, no new result. Deliverables complete.
- Sun Dec 27 11:03 UTC 2026: Revision after a referee report with eight minor points and no gap in the proof. Public issue search repeated, no new result.
- Changes: the open statement is quoted. The array constants are stated to be computable, with the reason (Remark 4). The long transient of the dust rate is explained (Remark 5). Issue 10033 is described as giving a proof, not yet reviewed. The label "negative result" is kept, because a counterexample settles the question, and the files now say that the whole question is answered.
- Checker: the explicit corollary is now tested at the extreme value of c. Claim 6 now checks the sign margins exactly and simulates the first phase at c = 0.5001, a = 0.86. The block model at c = 0.2 is an illustration outside the claims.
- In the first run of the revised checker claim 4 failed. The cause was a guessed cutoff in the new transient test (rate below g before ordinal 500000, observed 534674). It was replaced by the test that the rate lies between theta and g on the last quarter of the run. The claim was not changed.
- Sun Dec 27 11:05:03 UTC 2026: Revised checker run, all claims pass. Deliverables updated.
