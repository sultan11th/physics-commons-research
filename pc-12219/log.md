# Log

- 2027-01-01 07:32 UTC. Read the problem entry. No earlier issue names this problem.
- 2027-01-01 07:35 UTC. Read the main sources and ran the public search. No exact rotational three-dimensional wave with zero surface tension was found.
- 2027-01-01 07:35 UTC. Checked the flat divisor for rational parameters, the orbital period formula, and a model linear operator. The gap is positive in all tested cases and survives variable coefficients when the averaged coefficient is kept rational.
- 2027-01-01 07:36 UTC. Added the half-order term to the model. The gap does not change in a visible way.
- 2027-01-01 07:37 UTC. Wrote the plan. Decision: attempt a full proof.
- 2027-01-01 22:37 UTC. Ran a wider prior-work search (papers, citing papers, theses, public issues, repositories, Zenodo, personal pages). No exact rotational three-dimensional wave with zero surface tension was found.
- 2027-01-01 22:46 UTC. Found a proof structure without pseudodifferential calculus: analytic spaces, the vorticity given in an interior layer, coordinates along surface streamlines as unknowns, and a Schauder fixed point at the end.
- 2027-01-01 22:50 UTC. Tested the derivative formulas and the column estimate numerically. Both hold. With a wrong sign the column error grows with the mode number.
- 2027-01-01 22:54 UTC. Ran the Newton iteration with the inverse of the proof. It converges quadratically, also with a given rotational part. A first version was slow because an inner solver stagnated at round-off. A looser inner tolerance fixed this.
- 2027-01-01 22:56 UTC. First full run of the checker had three failures caused by guessed thresholds. Measured the quantities over a range of eps and replaced the thresholds by tests of the stated laws.
- 2027-01-01 22:57 UTC. Found that nu_0 = 2 needs no exceptional set.
- 2027-01-01 23:01 UTC. Wrote the full proof, then checked it line by line.
- 2027-01-01 23:03 UTC. Repeated the search for earlier results (public issues, citing papers, web, theses). Nothing covers the claim.
- 2027-01-01 23:04 UTC. Final run of the checker passed. Deliverables complete.
- 2027-01-01 23:18 UTC. Revision after a review report with seven minor points and no error in the argument. Public issue search repeated: no other submission on this problem.
- 2027-01-01 23:20 UTC. Stated at the top of the README and in section 0 of the proof that h is found together with the wave (one law per wave), unlike the earlier result with surface tension. Corrected the pages of Plotnikov 1980 from its MathNet record. Replaced an unconfirmed equation number for the survey sentence by its place in the text. Merged double entries in the source list.
- 2027-01-01 23:20 UTC. Wrote out four short places of the proof: holomorphy in the period parameter (2.5 and Lemma 3.1), the loss in the vertical derivatives (9.b), the continuity of the 3x3 matrix (section 9), and the uniform bounds for tau and q (section 13). No statement changed.
- 2027-01-01 23:20 UTC. Printed minima are now rounded down and maxima up. Besides the smallest divisor (0.146) this also changed the printed bed level (0.00302). The thresholds of claims 1, 4 and 5 were set after measuring, and the README now says so. The checker was run again and all five claims pass.
