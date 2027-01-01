# Log

- 2026-12-31 10:47 UTC. Started. Read the problem entry. The public issue search shows no earlier issue.
- 2026-12-31 10:51 UTC. Read the source paper and four related papers in part. Found two routes to a proof that C is the dual of W_1. Tested the compactified anyon count on the X-cube code (agrees) and a finite Lagrangian model (agrees). Dead end: no counterexample among realizable theories. Plan written.

## 2027-01-01 01:57 UTC: prior-work search
Searched papers, citing papers, public issues, theses, GitHub and Zenodo. No proof of the isomorphism found. Closest: public issue 1620 (half of the duality for shift gaugings) and arXiv 2610.40596 Cor. 7.23 (self-duality). The thesis repository of the University of Colorado did not answer.

## 2027-01-01 01:58 to 02:25 UTC: work session
- Public issue search: no issue names the problem.
- Found that one condition on periodic planon stacks gives the duality at once (Theorem 1). Derived it from the excitation-detector principle (Theorem 2) and proved it for Pauli codes (Theorem 3).
- Wrote the program. First runs failed for the checkerboard code. The cause was the choice of representatives far from the origin and too small boxes. After the change X-cube gives 3, checkerboard 6, Chamon 4 for both groups.
- A first version of the pairing in Section 6 was not symmetric. Replaced by a symmetric one and tested on 2000 random pairs at the level of Laurent polynomials.
- Repeated the prior-work search (issues, citing papers, web, theses). No proof of the isomorphism found.
- An early exploratory checkerboard run (translation with a large torus) reached its time limit and was stopped. The run with a shorter translation replaces it, and no result depends on it.

## 2027-01-01 02:27 UTC: revision after an independent review
- The review found no error in the proof. It asked for a narrower claim and seven smaller corrections.
- Claim changed from full solution to partial result. The theorem is unconditional for Pauli stabilizer Hamiltonians and conditional on the excitation-detector principle for all others. Title, README, result and proof.md say so.
- Claim 2 line of the program reworded. It tests the pairing of Theorem 1 on five codes, and not the implication of Theorem 2 or Lemmas 5 and 6.
- proof.md: added the relation to the exact codes of arXiv 2412.14320 and to the unique ground state, the relation to classical gluing of lattices, and a proof of the change of rings theorem and of the regularity used in Lemma 3. Two Stacks project statements were opened and cited.
- Issue 1620 read again in a saved copy. The sentence about it now says what the formula gives and what is our reading.
- Authors added for all papers, taken from the papers themselves.
- Program run again after the changes. Result in check_output.txt.
- 2027-01-01 03:39 UTC: public issue #17750 appeared, a partial result on the same question. Its proof was read. It covers exact Pauli codes without generator relations. The comparison was added to README.md, proof.md, sources.md and result.json. The theorems are unchanged.
