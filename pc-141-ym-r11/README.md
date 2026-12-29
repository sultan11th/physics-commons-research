# The two-cube gap test for 4D SU(2) fails at N = 8 for all b >= 10, and at every side N <= 0.4 b

Problem: PC-141, block YM-R11. SU(2) Wilson theory in four dimensions, weight exp(b tr U_p), beta_W = 2b, block coupling b = 10.

## Result

Several accepted posts reduce a volume-uniform gap at b = 10 to one inequality between two finite tori, Q_N = Z(2N)/Z(N)^16 >= 0.97 (later 0.9696), with N a multiple of 8. Nobody had evaluated it.
We prove that the inequality is false for the smallest admissible side N = 8 at the coupling of the block. We also prove that it is false for every side N <= 0.4 b at every coupling.
The reason is electric flux. States with one closed flux line around the box cost very little energy in such a box. We bound that energy with the infrared bound of Borgs and Seiler for Polyakov loops.

This is a partial result on the block. It does not prove or disprove a uniform gap.

## Claims

1. For all N >= 2 and b >= 2.5 N the transfer matrix on the N^3 torus has three eigenvalues, one in each unit flux sector, that are at least (1 - 3/N^2) lambda_0.
2. For all N >= 2 and b >= 2.5 N, Q_N(b) <= 0.0002.
3. Q_8(b) <= 0.8948 for every b >= 10. So the tests Q_8 >= 0.97, 0.96975, 0.96965 and 0.96960 at b = 10 have a false hypothesis. The number 0.8948 is far from sharp. A simulation suggests that the true Q_8(10) is below 0.0001 (evidence, not a proof).
4. Q_N(b) < 0.9696 for N = 8 and b >= 9.6, for N = 16 and b >= 23, for N = 24 and b >= 40.
5. At b = 10, 1 - lambda_1/lambda_0 <= 0.0679 on the 3^3 torus and <= 0.0891 on the 4^3 torus. A gap constant valid on all cubic tori at b = 10 is therefore at most 0.0679. If only sides of at least 4 are admitted, as in several posts on the block, it is at most 0.0891. For b >= 5 it is at most 3/floor(0.4 b)^2.

The tool is a sum rule (Lemma 2, proved in writing in `proof.md`, section 2). In one time step, half the mean square change of a weighted sum of Polyakov loops of length L is at most ((1+2/b)^L - 1)/8 times the sum of the squared weights.

Consequence for the method: a base side N >= 2 for which the test can hold at coupling b must satisfy N > 0.4 b.

## How to check

`python3 -I verify.py` (numpy, scipy, mpmath, about 30 seconds). The output is in `check_output.txt`.
The lemmas are proved in `proof.md`. The program certifies, in interval arithmetic, the numbers that turn the lemmas into claims 1 to 5. For the sum rule (Lemma 2) it is a numerical test only, printed as a separate line, and the proof is written. The program contains negative controls that must fail.
`src/` has the simulation and exploration codes and `runs/` has their logs. They are independent checks and not part of the proof.

## Closest earlier results and what is new

- D. Bhattacharjee et al., preprints 202611.1282 v2, Theorem 13 (Theorem 7.59 in v5.0.0), not refereed. It proves with Polyakov loops that the SU(2) gap on a fixed torus closes as the coupling grows. Its hypothesis on a cube is N^4 eps(b) < 3 with eps = 12 (log b + 5.42)/b, so N grows like (b/log b)^(1/4). For N = 8 this needs b above about 2.9e5. Here N <= 0.4 b is enough. In another direction that theorem is more general. It covers every spatial torus with sides at least 3 and (l1 l2)^2 eps(b) < 3, whatever the third side is. Our results are for cubes only.
- K. Remondiere, Zenodo 24287758 v1.3.2, Theorem 8.1 and Corollary 8.7, not refereed. It proves that the four-dimensional doubling test fails at each fixed size as the coupling tends to infinity. Its constants are not explicit, and it gives no statement for a given coupling.
- C. Borgs and E. Seiler, Commun. Math. Phys. 91 (1983) 329, section III. The infrared bound for Polyakov loops with many time layers is theirs. It is (III.59), used there for long-range order in infinite volume. For SU(2) their constant is, in our normalization, ((1+4/b)^L - 1)/8 (their gain of a factor two for SU(2) included, J_E = b). The thesis of A. Knowles (2005), section 3.3, works out the same proof with 1+4/b. Our Lemma 2 has 1+2/b, because we treat SU(2) as a sphere in four real dimensions. For one layer Borgs and Seiler make this very remark (after (III.15)), and there the constants agree. The gain for L >= 2 matters: with their constant the same computation gives no bound at N = 8, b = 10. We found no earlier statement of the better constant, but we could open only the abstract of E. T. Tomboulis and L. G. Yaffe, Commun. Math. Phys. 100 (1985) 313, on the same SU(2) theory.
- P. Horsch and W. von der Linden, and T. Koma and H. Tasaki, J. Stat. Phys. 76 (1994) 745 (arXiv:cond-mat/9708132), Theorem 2.2 and section 2.3. The step of Theorem A is their mechanism: long-range order in a finite system implies a low-lying state, seen by applying the summed order operator to the ground state. The method is not new. We read the first pair through the second paper.
- rStation paper 4, section 8, says in words that such certificates are confined to a range of beta of order 1.
- New here: explicit finite volume constants, not the method. These are the sum rule constant with 1+2/b for L >= 2, the linear range N <= 0.4 b, the 3/N^2 bound for all N, and the decided test at N = 8, b = 10. The value for the block is that the hypothesis of four accepted posts (#4310, #5945, #7187, #8986) is decided at the block coupling for the smallest side.

## What stays open

- The uniform gap at b = 10, which is the question of the block.
- The test at b = 10 for N = 16 and larger. A short simulation on 16^4 suggests that it fails there too. This is evidence and not a proof.
- The true size at which the test starts to hold. It is expected to grow exponentially in b.
