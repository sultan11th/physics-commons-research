# The interface of the 3D Ising model stays within C log l of its boundary curve's height range and reaches height c log l, for every beta > beta_c

PC-13165, block C4 (curved interface fluctuations). Partial result.

The block asks for the fluctuation scale of a curved interface imposed by boundary spins. For every beta > beta_c(3) this work confines the whole interface, at all places of the box at once, to the height range of its boundary curve plus C log l. It also proves that the logarithm is needed: the maximal height is at least c log l. For a boundary curve that stays within c log l of a plane this gives the order of the maximal displacement of the whole interface.

**What stays open in the block.** For a boundary curve that is tilted or curved on a macroscopic scale the theorems give only confinement to its height range. They do not give the scale of the fluctuations around the shape inside this range. The roughening transition stays open too. In this respect the result is nearer to the question about the flat interface (block C3) than to the main question of block C4.

## Result

Take the nearest-neighbour Ising model on Z^3 in the box D = [-l,l]^2 x [-l,l-1]. The boundary spins are plus at heights z >= a, minus at heights z < -a, and arbitrary in between. This includes every boundary curve h with |h| <= a. The flat Dobrushin condition is a = 0. Let C_+ and C_- be the sets of sites that are joined to a plus or to a minus boundary site by open edges in the coupling of Edwards and Sokal. These are the parts of the two phases that hang on the walls.

**Upper bound (Theorem A).** For every beta > beta_c(3) there is C such that for all l >= 2, all 0 <= a <= l and all such boundary spins the configuration can be coupled with those of the plus box and of the minus box so that, with probability at least 1 - 1/l,

    it agrees with the plus box  at all sites with z >=  a + C log l       and
    it agrees with the minus box at all sites with z <= -1 - a - C log l.

This holds up to the sides and the top of the box. No cluster attached to the minus boundary, and no other minus cluster of diameter C log l, reaches the upper region.

**Lower bound (Theorem C).** For every beta > beta_c(3), 0 <= a <= l/2 and all such boundary spins, with probability at least 1 - C l^(-c) the set C_- reaches height -a + c log l and C_+ reaches down to a - c log l. If a <= c log l, then C_- reaches height a + c log l and C_+ reaches down to -a - c log l.

**Corollary.** For flat boundary spins the largest height H_l of a site of C_- satisfies c log l <= H_l <= C log l with probability at least 1 - C l^(-c), for every beta > beta_c(3).

**One place (Theorems B, 1 and D).** At height a + u (log l)^(1/2) the mean spin falls short of the mean spin of the plus box by at most the fraction C (exp(-c u^2) + l^(-10)). Beyond height a + C (log l)^(1/2) the mean spin is at least (1 - eps) m(beta), and the law of the spins in a fixed window is close to the pure plus phase.

**The tool (Theorem 2).** For a slab of nearest-neighbour Ising columns S_x (a reflection positive state) and an arbitrary real function F of one column, the exponential moment of sum_b a_b (TF(S_y) - TF(S_x)) over bonds b = (x,y) is at most a product over the bonds of chessboard norms that contain only the change of F when an independent noise in one column is resampled. Here T is an explicit noise operator. The known Gaussian domination bounds are for functions that are linear in the spins. The proof uses reflection positivity and also the product form of the coupling exp(beta S_x . S_y) between neighbouring columns (Lemma 2.4), so it is not a statement about all reflection positive fields.

## Claims

**What the program does not do.** `verify.py` does not verify the infinite-volume statements. All theorems rest on `proof.md`. A line `CLAIM n: PASS (finite checks)` means only that the finite ingredients passed: deterministic lemmas on exhaustive or random instances, constants, and small systems (exact arithmetic where the line says "exact").

1. **Theorem A.** The bound C log l for the whole interface, for all beta > beta_c(3).
2. **Theorems B and 1.** The Gaussian tail at one place on the scale (log l)^(1/2).
3. **Theorem C and the Corollary.** The lower bound c log l, so the maximal height has the order log l at every beta > beta_c(3).
4. **Theorem 2.** The exponential bound for an arbitrary function of one column.
5. **Theorems 3 and 4.** A filtered observable of one column whose exponential moments are bounded by exp(32 C_* sum a_b^2) with C_* independent of its window. Any given set of N cells is entirely bad with probability at most rho^N, where rho tends to 0 with the cell side.
6. **Theorems 5 and D.** The antiperiodic slab with a weak odd field and frozen columns outside has a unique infinite-volume limit with the symmetries of Z^2 and axis reflection positivity, and its magnetization minus a small error is a lower bound for the Dobrushin profile. The local states above and below are close to the two pure phases.

## How the proof goes

Part I gives the Gaussian tail for slab means. A nonlinear function of a column removes the bulk noise of the spins. Gaussian domination does not apply to it directly. The new step is to average the function over an independent noise with a fixed mean. The inverse of the one-bond transfer matrix then turns the derivatives of the averaged function into a variance over the noise, and this variance is small in the chessboard norm. The cost of a coefficient pattern a_b is a constant times sum a_b^2, with no factor for the length of the window. Between the scale log l and the scale l^19 this sum is of order log l.
Part II goes from one place to all places. A Peierls argument with coarse cells shows that a large minus cluster in a cube of side h forces many minus spins there, up to probability exp(-c h). A wall estimate shows that large clusters next to a plus wall are attached to it. With h = C log l a union bound over all sites is possible.
The lower bound uses the upper bound. The region above height a + c log l is attached to the plus wall with high probability. At l^2/(log l)^4 separated places a vertical segment of length c log l can be attached to it from below at a cost of 1/l each.

## Prior work

- Closest for one place at all beta > beta_c: the unrefereed preprint Zenodo 25686904 (height C log l for the mean spin at one place, flat boundary spins). Its Section 7 asks: "Can the logarithmic height in Theorem 1.1 be replaced by a constant times √logℓ throughout the ordered phase?" Theorem D (a) answers this. New beyond it are the Gaussian tail, bent boundaries, the bound for the whole interface and the lower bound. No statement of it is used as an input, but the scheme of Sections 8.2 to 8.6 follows it.
- Closest for the maximum: Gheissari and Lubetzky, arXiv:1901.04980 and arXiv:1907.07173. For large beta and flat boundary spins they have a law of large numbers for the maximal height on the scale log l, and tightness. That is sharper than our result at low temperature. New here are all beta > beta_c, bent boundaries and the walls, without a limit constant.
- Public issues on block C4: #4726 (low temperature), #5658 (conditional statements) and #8671 (all beta > beta_c, partly under a hypothesis on the macroscopic shape). #4726 and #8671 claim lower bounds of order log L for the largest displacement over a patch of a curved interface. Theorem C is similar in spirit to these. New in it are the reference to the plane of the boundary curve itself, the absence of further hypotheses, and the matching upper bound. Its proof is a short finite-energy argument on top of Theorem A, so the weight of this work is in Theorems 2, 3, A and B. None of the issues has an upper bound of order log L. None is used, and their proofs were not checked. On the neighbouring block C3, #14655 classifies minimisers and phases of low surface cost for beta >= 10^5 and gives a conditional statement at all beta > beta_c. It has no bound on the height of an interface in a finite box.

## Status and limits

- The proof is long and the claim is large. Its author read the new parts critically once after writing them and then the whole proof once. Section 7, paragraph 11.0 and 12.1 to 12.6 were then read once more, with the constants recomputed. Two separate AI reviews of this version found no gap. Together they read everything except Section 3 and the proofs of Lemmas 11.2 to 11.4, which only an AI review of the version before and the author have read. No independent expert in the field has read the proof. The steps that most deserve an independent reading are Lemmas 2.4 and 2.5 and Section 2.5 (the new exponential bound), Lemmas 5.1 and 5.2 with 6.4 to 6.6, Lemma 6.1, Lemmas 10.1 and 10.2, Section 12, and 16.3 to 16.5.
- Two properties of the random-cluster model for all p > p_c are cited from arXiv:1808.00439: local uniqueness (equation (3.1) there) and weak mixing (from Corollary 1.4 there).
- C and the size l_0 from which the estimates start are not explicit and are astronomically large. The filter in Part I averages over at least 2^60 levels. The results are about the order of growth in l.

## Reproduce

    python3 -I verify.py        # about half a minute on one core, exit code 0 if all claims pass
    python3 -I verify.py 4      # one claim only

The output is in `check_output.txt`. The programs in `src/` are illustrations and are not part of the proof.

| program | what it does | output |
|---|---|---|
| `src/top_mc.cpp` | Monte Carlo of the flat box, height H of the top of C_- | `runs/top_mc.txt` (seeds 1 to 3, for l = 64 seeds 1 to 4), `runs/top_mc_seeds11to13.txt` |
| `src/line_inequality.py` | the inequality of Lemma 2.5 on one line of columns, with a control | prints to the screen |

    g++ -O2 -o top_mc src/top_mc.cpp
    ./top_mc 32 0.26 3000 1000 1     # l, beta, measured sweeps, discarded sweeps, seed. For l = 64: 500 and 300 sweeps

Mean of H over all runs of `runs/top_mc.txt`, in brackets the largest difference between the means of two runs (3 runs of 3000 sweeps for l up to 32, 4 runs of 500 sweeps for l = 64):

| beta | l = 8 | l = 16 | l = 32 | l = 64 |
|---|---|---|---|---|
| 0.26 | 2.02 (0.03) | 3.44 (0.21) | 4.81 (0.35) | 6.39 (0.84) |
| 0.30 | 1.47 (0.07) | 2.40 (0.16) | 3.27 (0.04) | 4.58 (0.46) |
| 0.35 | 1.03 (0.09) | 1.68 (0.19) | 2.35 (0.10) | 3.16 (0.30) |
| 0.45 | 0.27 (0.02) | 0.77 (0.06) | 1.14 (0.04) | 1.51 (0.05) |

An independent set of runs with seeds 11 to 13 (3000 sweeps each) gives the following means.

| beta | l = 8 | l = 16 | l = 32 |
|---|---|---|---|
| 0.26 | 1.98 (0.09) | 3.51 (0.30) | 4.99 (0.13) |
| 0.30 | 1.48 (0.09) | 2.43 (0.06) | 3.41 (0.34) |
| 0.35 | 1.03 (0.09) | 1.70 (0.08) | 2.31 (0.34) |
| 0.45 | 0.27 (0.01) | 0.77 (0.02) | 1.14 (0.01) |

Each doubling of l adds a roughly constant amount, as expected for the order log l. These sizes are far below the l_0 of the proof, so the table illustrates the Corollary and does not test it.

## Session logs

The work was done in three long sessions on 30 and 31 December 2026 (UTC). The first two proved weaker versions, and each session started from the proof of the one before. The logs are `trace_first_session.md`, `trace_second_session.md` and `trace/session.md`.
