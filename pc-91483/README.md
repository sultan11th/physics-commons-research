# How long can a barely overloaded fiber bundle last? The full range

**Result.** For every positive sequence b_n with b_n/n^(1/3) -> infinity and b_n/n -> 0,

    lim sqrt(n) b_n^(-3/2) log P(T_n > b_n) = -2 sqrt(2)/3.

The answer to the question is yes. The upper and lower bounds match on the logarithmic scale for every such sequence, also when b_n/n^(1/3) grows arbitrarily slowly or b_n/n decreases arbitrarily slowly. The proof is in `proof.md`.

## Claims

1. The theorem above. It is proved in `proof.md`, Sections 1 to 8. The program checks only the constants that enter it: N/6, N/3, N/(2 lambda) = b, with lambda = sqrt(2b/n) and N = lambda^3 n.
2. An exact finite formula for the law of T_n as a sum of rational numbers (Section 9). Checked exactly against the published table for n = 3 to 6, for total mass 1 up to n = 12, and by simulation at n = 12.
3. Pathwise lemmas on round counts (Lemma 1): interlacing of orbits up to one round, the upward chain, the landing bounds, monotonicity in the load. Proved, and tested on 400 random samples in exact arithmetic.
4. One step inequalities for the downward Poisson chain and the upward Gamma chain (Lemmas 5 and 6), and the density bound of Lemma 4. Proved for all states of the chains once lambda is below a threshold that depends on delta and eta (the threshold is very small, and it plays no role in the limit). Tested numerically on grids at lambda from 0.001 to 0.000001 for the downward chain and at lambda = 0.001 for the upward chain, there with a smaller correction constant than in the proof.
5. The tilted diffusion of the lower bound (Lemma 7): one round per unit of scaled rank at entropy cost (1+e^2)/2. The identities are checked symbolically, and the crossing bounds of Section 8 numerically.

## Idea

- Uniform thresholds are replaced by partial sums of exponentials. At a fixed load c the failures per round then form a Poisson chain, with mean D c/(pk) after a round from p to k = p - D survivors.
- Outside |k - n/2| < 4 lambda n the gaps are at least (k-n/2)^2/(4n), except on an event of probability at most exp(-(64/70+o(1))N). So the early and late rounds number only O(1/lambda), which is o(b).
- Inside, the process is split at the maximizing rank. Explicit test functions bound E exp(lambda T) by a constant times N exp((1/6+o(1))N). The prefactor depends on N only. No power of n is lost, and this is what a slowly growing b_n/n^(1/3) needs.
- The lower bound chooses the load from the lower thresholds and uses blocks of M/lambda^2 ranks with a change of measure.

## Closest earlier result

X. Zhang and Z. Cui, the note attached to the problem (Theorems A and B). They prove the limit law of T_n/n^(1/3) and the tail constant -2 sqrt(2)/3 of the limit variable, one limit at a time. They write that they know no proof or counterexample for the full range. The constant is theirs, and the problem statement predicts the law proved here. New here are the matching bounds at finite n for every sequence in the full range, the exponential control of rounds with small gaps, and the exact finite formula. A. Nachmias and Y. Peres (math/0701316, Proposition 1.4) prove for critical random graphs that some component has diameter above A n^(1/3) with probability at most exp(-c A^(3/2)). The exponent 3/2 is the same. Their c > 0 depends on the position in the critical window and is not given explicitly, and there is no matching lower bound in that statement.

## Reproduce

    python3 -I verify.py

It takes a few seconds and needs numpy, scipy, sympy and mpmath. The output is in `check_output.txt`. The run includes six negative controls.

Extra material, not part of the proof: `src/tail.cpp` computes exact tails in floating point (`runs/tail_500.txt`, `runs/tail_1000.txt`, `runs/tail_2000.txt`, columns b and log P(T_n > b)). `src/simulate.py` compares them with a simulation at n = 1000. `src/theta.py` compares local slopes at b = theta n with a heuristic rate for fixed theta.

At these sizes the ratio of log P to the law is not yet close to 1. At n = 2000 it is about 0.46 at b = 80 and 0.96 at b = 240. Small b suffers from the prefactor. Large b suffers from corrections in b/n.

## What stays open

Prefactor and rate of convergence. The rate for b_n = theta n with fixed theta > 0 is not proved here. The heuristic rate in `src/theta.py` agrees with extrapolated slopes within about 1 percent for theta from 0.08 to 0.18, and it is not equal to the law of the theorem.
