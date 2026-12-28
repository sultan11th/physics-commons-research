# Log

- 2026-12-27 12:38 UTC. Read the problem and its discussion. No answer or partial result was posted.
- 2026-12-27 12:40 UTC. Read the cited papers and the proposer's proof text.
- 2026-12-27 12:41 UTC. Local search from 11,668 random starts. Best value 0.00049336068. No start did better.
- 2026-12-27 12:42 UTC. First branch and bound over shapes with a dual weight per box. It got stuck. The cause was the weight optimiser, which
  could not leave the edge of the weight simplex. Two repairs were needed.
- 2026-12-27 12:44 UTC. Repaired version excludes all shapes at 1.2 times the candidate radius and above.
- 2026-12-27 12:47 UTC. Solved the stationarity system with 50 digits. Candidate value 0.00049336069996607. The reduced Hessian is negative
  definite. An earlier finite difference Hessian had one positive eigenvalue, which was solver noise.
- 2026-12-27 12:48 UTC. Branch and bound closes over all shapes at 0.0004933611536. It uses plain doubles, so this is evidence and not yet a proof.
- 2026-12-27 12:49 UTC. Wrote the plan. Next steps are outward rounding, the local argument at the optimum, and exact designs from below.

- 2026-12-27 13:05 UTC: Prior-work search done. A public repository of 2026-12-24 (Tessera868) already certifies radius 0.00049336 D at ratio 1000. Our evaluation of its design gives 0.000493360697701. No public upper bound was found. The journal version of the monostable tetrahedron paper (403) and a master thesis at BME could not be read.
- 2026-12-27 13:08 UTC. Started the proof work. Derived the second derivatives of Phi. All numerators have positive coefficients.
- 2026-12-27 13:15 UTC. A second order box bound with affine weights replaces the mean value bound. In shape coordinates rotated at the optimum it needs
  about 54,000 boxes for a shell that took 3 million before. Far from the optimum it still needed more than 100 million boxes.
- 2026-12-27 13:18 UTC. New chart for the shapes (arrow slopes, two cotangents, cosine of the azimuth). A first version did not close. The formula for t
  had two missing terms in the denominator, found by comparison with direct geometry and corrected.
- 2026-12-27 13:19 UTC. Far boxes stayed open because the weights were tuned at the box centre. Tuning them against the worst data on the box solved this.
  The estimated size of the whole cover fell to about one million boxes.
- 2026-12-27 13:24 UTC. Wrote the rigorous version with outward rounding. The whole cover closed at 0.00049336069996607 in under one minute.
- 2026-12-27 13:27 UTC. Certified the optimality system with the Krawczyk test. The concavity test failed on a cube of relative half-width 0.01 and passes
  on 0.001. A cover around a cube of half-width 0.0002 did not finish within the time limit. The final cube has half-width 0.001.
- 2026-12-27 13:29 UTC. Added the lower bound at the limit shape, the exact rational design, the chain pattern, tests of all enclosures and controls.
  All six claims pass in about 10 seconds.
- 2026-12-27 13:30 UTC. Attacked the result. Sampled 116,262 values of S in the leaves (none above its bound), compared leaf volume with root volume (equal),
  and mapped random shapes into the root box (all inside). Added a guard for undefined numbers in the moment bounds.
- 2026-12-27 13:32 UTC. Repeated the search for prior work. No new issue, commit or paper answers the question.
- 2026-12-27 13:36 UTC. Rebuilt the certificate from scratch. It is identical in every entry. Wrote the proof and the report.
- 2026-12-27 13:53 UTC. A referee's review found the result correct and complete and listed seven minor points. Started to fix all of them. Looked at the two public
  repositories again. No new commit.
- 2026-12-27 13:57 UTC. Code changes after the review. The rounding allowance for S was raised from 1e-12 to 1e-11 per unit of the sum of |q_i|. The reciprocal now stops
  the program when an interval has a negative lower end. This assertion stopped the first run: for 1-P^2 near P=1 (4 leaves) and for arguments of square roots (26 leaves)
  overestimation gave a negative lower end. The bounds had been valid, because the true values are positive. Both places now cut the interval at 0 explicitly.
- 2026-12-27 13:57 UTC. While recomputing the public design, noticed that the exact design test assumed the sign pattern (+,-,-,+) without checking it. It now rejects any other
  pattern. The checker had only used the right pattern, so no result changed. Compared the exact moments with random sampling for two planes (agreement).
- 2026-12-27 13:57 UTC. Recomputed the tolerance of the public design at ratio 1000 with exact rational tests: 0.00049336069770094, which confirms the earlier figure.
- 2026-12-27 13:57 UTC. Rebuilt the certificate with the new bounds (identical in every entry) and repeated the sampling tests and the derivation of the formulas (no difference).
  The checker passes all six claims. Texts updated: what is proved by hand and what is only sampled, similarity with reflections, why r* is algebraic, earlier work built on.
  Public issue search repeated.
