# One-step corrected state on the periodic 16x16 Hubbard lattice: a new sampling run with the published mean energy as input

PC-4354, block H10. Partial result. t = 1, t' = 0, U = 8, 112 up and 112 down electrons, N = 256.

**Result.** With the published mean energy of the base state psi as input, the fixed wave function phi(x) = (1 - 0.03 f(e(x))) psi(x) has E/N = -0.760602 +- 0.000053, so E + 3 sigma = -0.760444, below the target -0.7603. Here psi is the published network `proj16x16-t0-nv4` (arXiv:2611.26604) with E(psi)/N = -0.7601152(107), e(x) is its local energy minus Eref = -0.760115 N, and f(e) = e/sqrt(1+(e/8)^2).

**What this run measures by itself.** It measures the gain of phi over psi: -0.000490 +- 0.000052 per site. Adding it to the published E(psi) gives the same level without any fitted coefficient (-0.760605 +- 0.000053). Without the published energy the same samples give -0.760713 +- 0.000171 and E + 3 sigma = -0.760202, which does not reach the target.

**Limits of the word independent.** The evaluator, the Markov moves and the random numbers are our own. The chains start from the last configurations of the authors of psi and move by 3 and 4 own sweeps before the two measurements (about 93 accepted hops in the first pass). The level uses the authors' mean energy. The state is not the one of #9755.

## Claims

1. The energy identity, the zero-mean controls and the bound on the second moment hold (Lemmas 1 to 3 in `proof.md`). The bound is uniform in psi, but it is very large on this lattice and gives no certified error bar. The checker tests the first two in exact arithmetic on a small cluster.
2. The published series of psi gives the outside inputs. The public chains are its last sweep, which has a variance per site of 0.0116. The mean over the 64 sweeps is 0.0129.
3. The new run is consistent: 1266 chains, two measurements each, own Metropolis moves before each measurement. The stored data pass the count and weight tests. Three zero-mean controls stay within the limit of 4 sigma. Others are larger and are discussed below. That discussion is not part of this claim. Twelve local energies, among them the three largest of the second pass, agree with a full double precision evaluation by a second program.
4. Primary result, with the published mean energy as input: E + 3 sigma = -0.760444. The published samples include the start configurations of our chains, so the two errors may be correlated. Even for full correlation (errors added linearly) the bound is -0.760415.
5. Second estimator, which also uses the published second moment: -0.760534 +- 0.000036, E + 3 sigma = -0.760428, below -0.7604. This claim is thin. The margin is 2.8e-5, the tail is on the high side, no variance bound uniform in psi exists, and the first pass alone gives only -0.760335. If the run and the published numbers were fully correlated, the bound would be -0.760395 and would miss -0.7604. The two estimators differ by 6.8e-5, because our own second moment lies 1.27 sigma above the published one.
6. The linear state of #9755 (a = -0.04), computed from the new samples, is -0.760532 +- 0.000276. It agrees with -0.7607196 +- 0.0001250 within 0.7 sigma. This check is coarse. Its E + 3 sigma is -0.759705, so the state of #9755 is not confirmed at 3 sigma here. Two other estimators of the same state on the same samples give -0.760852 +- 0.000180 (published E(psi) plus gain, E + 3 sigma = -0.760312) and -0.760961 +- 0.000200 (raw, no outside input, E + 3 sigma = -0.760363). Both would be below the target. We do not claim them, because they were not tests fixed before the run and the three values spread by 4.3e-4 on the same samples.

## Protocol

State, chains, seeds, number of samples, estimators and thresholds were fixed before the run in `protocol.md` (hash in `log.md`). Passes A and B were run in full before any energy was read. The starting points are public chains 6926 to 8191. No energy of these chains had been computed before for this work. For chains 6926 to 7295 amplitudes had been computed in an earlier test of the activation function. The coefficients of the estimators were fitted on the public archive of #9755.

## The zero-mean controls

Lemma 2 gives quantities with exact mean zero. Three of them, with a limit of 4 sigma, were in the checker when it was tested on used chains before the run. They and their limit were not written into `protocol.md`, so a reader has only our word for it. They deviate by 2.54, 0.12 and -0.39 sigma. After the result was known we looked at more functions. For sign(e) and f_1(e) the deviation is 2.86 sigma. It is not caused by outliers. Both passes contribute about 2 sigma each, and it comes from the chains with one drawn neighbour.

Two diagnostic runs on other chains tested whether this is an error of the sampler. Their criteria were written into `log.md` before each run.

- Run 1: 1266 chains, 1 own sweep. Deviations -0.58, 0.74 and 0.81 sigma for sign(e), f_1(e) and f_4(e). Criterion met. This run could miss an effect that grows with the number of own sweeps.
- Run 2: 1266 further chains, 3 own sweeps as in the first pass. Deviations 0.72, 1.87 and 2.13 sigma. The criterion asked for all three below 2 sigma, so it was not met. By the rule fixed before the run the question counts as unresolved.

All runs together give 2.09, 3.32 and 3.27 sigma. The functions were partly chosen after the first result, so these numbers overstate the evidence, but the two diagnostic runs alone still give about 2 sigma for f_1(e) and f_4(e).

We then looked for a cause and found none.

- **Sampling code.** The controls have mean zero for every wave function. We ran the same program with a cheap artificial wave function in place of the network (`src/sampler_test/`, results in `runs/sampler_test.txt`). With 196608 samples the deviations are 1.05, 0.29 and 0.09 sigma for three functions of e of the same kind. In relative size this is 0.4 +- 0.4 percent or less, against 9 to 16 percent in the main run. A deliberate error of 5 percent in the acceptance exponent gives about 2 percent and is seen at 3 sigma. So an error in the moves, in the acceptance or in the draw of neighbours is very unlikely.
- **Evaluator.** It is a function of the configuration alone. Repeated evaluations are identical, and 12 local energies agree with the second program.
- **Start configurations.** The archived samples of #9755, which start from the same public file, give 0.51, 0.03 and 0.15 sigma for the same three controls (6912 chains).

A statistical fluctuation is the most plausible reading. It is not proved, and a longer run would settle it.

The sigma of such a control is itself uncertain, because its values have a heavy tail. The deviations in units of sigma are therefore soft numbers.

The effect on the result is small in any case. Adding the control for f_8(e) to the primary estimator by regression moves the energy by about 3e-6 per site, against a margin of 1.4e-4. As a second test, the neighbour term can be written in a symmetric form with the same mean (`proof.md`, Section 8). It gives -0.760626 +- 0.000063 and E + 3 sigma = -0.760438 for the primary estimator. This was computed after the run. The mean of log|psi| and the energy of psi show no drift with the number of own sweeps (1, 3, 3 and 4 in total for the two diagnostic runs, pass A and pass B, printed by the checker).

## Closest earlier result and what is new

The closest earlier result is #9755: linear Lanczos step with a = -0.04 on the same network, E/N = -0.7607196(1250), E + 3 sigma = -0.7603447. The Lanczos step in variational Monte Carlo is due to Sorella (arXiv:cond-mat/0009149). New here:

- a new sampling run with a separately written evaluator and own Markov moves, on starting points that are not in the certified result of #9755 (its README names chains from 8050 on for replays by readers),
- a state with a bounded correction, for which the second moment of the energy estimator is bounded uniformly in psi (no earlier use was found). Public remedies for the same heavy tails act on the estimator (Pathak and Wagner, arXiv:2002.01434) or on the sampler (blurred sampling, arXiv:2603.18148), not on the state,
- a value E + 3 sigma = -0.760444 with an outside input. The one of #9755, -0.7603447, comes from its own samples alone. On that footing ours is -0.760202, which is weaker. Our central value is also higher. A paired comparison on our samples gives E(phi) - E(linear, a = -0.04) = +0.000247 +- 0.000160, so phi is not shown to be lower than the state of #9755,
- two remarks on the code of #9755 (`proof.md`, Section 7): it uses the erf form of the activation instead of the published tanh form, and its burn-in lacks a proposal factor. Neither overturns its result.

## What stays open

- The origin of the deviation in the zero-mean controls.
- An energy below the target from one new run without the published mean energy.
- A confirmation at 3 sigma of the state of #9755 itself. Claim 6 lists the values our samples give for it.
- A clearly better state. This one is one step from a published network.
- The infinite lattice and the comparison of competing orders (blocks H2, H9).

## Reproduce

`python3 -I verify.py` recomputes all numbers from the stored data in well under a minute. `python3 -I verify.py PATH/proj16x16-t0-nv4.eqx` also re-evaluates 18 stored amplitudes with an independent double precision program (`src/ref_amp.py`), in a few minutes. The double precision local energies come from `src/full_eloc.py`. The network file is public (github.com/Chi-RZ/neural_gpeps).

The sampling: `src/prep.py` converts the network, `src/run.cpp` samples (`g++ -O3 -march=native -fopenmp -funroll-loops`, a CPU with AVX-512 is needed). `src/run_passAB.cpp` is the exact source of passes A and B, with the hash logged before the run. `src/run.cpp` only adds a compile switch for the number of drawn neighbours, used in the diagnostic runs. The result does not depend on the number of threads.

Files: `runs/passA.txt`, `runs/passB.txt` (main run), `runs/diag.txt` and `runs/diag2.txt` (diagnostic runs), `data/` (published series, activation test, 7780 double precision amplitudes for 12 local energies). Line types in the run files: C = configuration (hexadecimal, up then down), X = chain, log|psi|, e, V, Z, hops, positive hops, K, tried moves, accepted moves, log mismatch, N = drawn neighbour (spin, from, to, w, e, V, Z, log|psi|), E = end of chain.
