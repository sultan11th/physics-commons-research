# Coalescing walkers on Z survive a small positive density of consumable traps

**Answer to the question: yes.** Let each site of Z start with a walker (probability p) or a stationary consumable trap (probability q = 1 - p), with merging clusters that keep all labels. For every 0 < q <= 10^-27, the label that starts at 0 is ever annihilated with probability at most 1.6 x 10^14 q, which is at most 1.6 x 10^-13. So it is never annihilated with probability at least 1 - 1.6 x 10^-13. In particular p_c < 1 on Z for lambda_B = 0, M = infinity, N = 0.

This settles the case that the source paper singles out: "Even showing that p_c<1 on Z with lambda_B=0 would be interesting." (arXiv 2305.19333, Section 1.5, after Question 4, symbols transcribed).

## Claims

1. **Survival.** For 0 < q <= 10^-27 the label at 0 (given a walker there) is ever annihilated with probability at most 1.6 x 10^14 q. Hence p_c <= 1 - 10^-27, where p_c is the critical density of Theorem 1 of arXiv 2305.19333. The argument is in `proof.md`. The program checks every numerical condition of the induction in exact rational arithmetic.
2. **Order.** With shared arrows the system is monotone in its starting state, also when sites are replaced by sinks. The program checks all local cases, and `proof.md` gives the argument.
3. **Persistence and separation.** For q <= 10^-27 a point is not reached from one side by time t with probability h(infinity, t) <= 884736 t^(-3/10). A trap is still present at time t with probability h(infinity, t)^2, so every trap is consumed almost surely. Proved in `proof.md`. The program tests the separation identity and the full inductive inequality on all states of a system of 6 sites, numerically.
4. **Walk estimates and sums.** The explicit random walk bounds (Lemmas 4 and 5) and the sums over trap positions (Lemma 8, Steps 1 and 2) used in the induction. Proved in `proof.md`, tested numerically by the program.
5. **Order of the killed fraction.** For every q in (0,1) the annihilation probability is at least 0.116 q. With claim 1 it is of exact order q for q <= 10^-27. Proved in `proof.md`. The program checks the constant and runs a simulation as illustration only.

## Idea of the proof

A trap survives only if it is reached from neither side, which costs h^2. An induction over time scales T_n = k^(2n) shows that h decays faster than t^(-1/4) with constants that do not depend on the scale. Then h^2 is summable over the length scale. So one trap kills a bounded mean number of labels, although it can kill arbitrarily many. Mass transport turns this into a killed fraction of order q.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy and mpmath, under one minute). It prints one line per claim and exits 0 only if all pass. Wrong inputs (q = 10^-26, r = 2430, s = 3, the rule A + A -> 0, and the decay exponent 1/5) must be rejected, and they are. The output is in `check_output.txt`. An independent stress test is `src/independent_test.py`, with its output in `runs/independent_test.log`.

A PASS in claims 3 and 4 is a numerical test of proved lemmas. The induction itself is a written proof that no program checks, so it needs an expert reader. The places to read most closely are the trap losses in Lemma 8 and the double sum in Step 2 of Section 4.

## Closest earlier work and what is new

- Ahn, Junge, Lyu, Reeves, Richey and Sivakoff, arXiv 2305.19333, is the closest earlier result. Theorem 1 gives a transition at an implicitly defined p_c and does not show p_c < 1. Monotonicity (their Lemma 5) and mass transport (their Lemmas 6 and 7) are known tools. Short proofs are included here.
- R. Brune (MSc thesis, Ohio State, 2022) simulated the same collision rules on a cycle and wrote that "perhaps the system will always have excess b particles until the proportion of a particles is 1". Claim 1 excludes this for the model on Z.
- New here: p_c < 1, the linear bound on the killed fraction, and the persistence bound at positive trap density.

## What stays open

The value of p_c. The number 10^-27 comes from the proof, is not optimised and has no practical size. It only shows that some p < 1 works. Simulations in Figure 1 of the source paper suggest p_c between 0.6 and 0.8, far below 1 - 10^-27. The rest of Question 4 of the source paper (dimension d >= 2, moving traps with lambda_B > 0) is not addressed.
