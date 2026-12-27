# The gap to the many-probe power limit has exponent 4/3

**Result.** For reciprocal single-channel thermoelectric devices with at most $`n`$ floating probes,

```math
c\,n^{-4/3}\le P_\infty-P_n\le C\,n^{-4/3}\quad\text{for all } n\ge1
```

with positive constants $`c,C`$. So the limit in the question exists and equals $`4/3`$. There is no logarithmic correction.
The bounds known before had the exponents $`3/2`$ (lower bound on the gap) and $`1/2`$ (upper bound).

## Claims

1. Lower bound: $`P_\infty-P_n\ge c\,n^{-4/3}`$ for every measurable symmetric unitary scattering matrix and unbounded affine probe responses. Proof: `proof.md`, section 4.
2. Upper bound: $`P_\infty-P_n\le C\,n^{-4/3}`$. An explicit device with both integrated balances of every probe exact. Proof: `proof.md`, section 3.
3. The limit $`\lim_n -\log(P_\infty-P_n)/\log n`$ exists and equals $`4/3`$. The same order holds at every fixed load $`V\gt 0`$, relative to the limit at that load.
4. The order is the same if only real symmetric permutation matrices are allowed, and also if any symmetric nonnegative probabilities with row sums at most 1 are allowed.
5. Two-hub lemma: links between probes act like central forces in a planar truss, and two hub probes resolve every load system with zero force and zero torque (`proof.md`, Lemma 2).
6. $`\sup_V\min_sB(V,s)\gt 0.45\gt \pi^2/24`$, so optimal loads stay in a compact subset of $`(0,\infty)`$ (`proof.md`, Lemma 1).

**What the checker can and cannot show.** Claims 1 to 4 are statements about all devices and all $`n`$. They rest on the written proof in `proof.md`, and a reader has to check sections 3 and 4 there. No program certifies them. For these claims a PASS line of `verify.py` means only that every numerical test of the ingredients passed. Claim 5 is proved in `proof.md` and tested in exact rational arithmetic. Claim 6 contains the only computed step of the proof, one numerical inequality, and `verify.py` proves it with exact rational intervals.

## Idea

Two affine responses agree at one energy only. A link between two probes is free of loss, in the test that limits the power, only near that energy.
*Construction.* Each contact probe is exchanged with the hot lead in one narrow energy tile and with the cold lead in another tile at distance about $`n^{-1/3}`$. Extra probes without contacts serve as hubs. Every contact probe is linked to every hub in a window of width about $`n^{-4/3}`$ at the energy where the two responses cross.
*Lower bound.* A test function of the probe response, with a cutoff at slopes of order $`n\sqrt\varepsilon`$ and with a Lipschitz constant that does not depend on the cutoff, is inserted in the balances. Single crossings then bound its norm.

## Reproduce

`cd out && python3 -I verify.py` (Python 3 with numpy and scipy, one core, a few minutes, exit code 0 if all claims pass). The saved output is `check_output.txt`.
The program tests the lemmas on random data, tests the identities of the lower bound on random devices, builds the explicit device, checks that its scattering matrix is a symmetric permutation at sampled energies, checks the balance of the trial flow, and solves all $`2n`$ balance equations at every size. It requires that the solved gap is positive and below the loss bound of the proof, and that $`n^{4/3}`$ times this bound does not grow with $`n`$ by more than 10 percent. At the smaller sizes the solution is compared with a second solver, up to a computed bound for the rounding error. It has negative controls.
`src/device.py` is the device code alone, `src/two_bank.py` computes the optimized earlier two-bank design, and `src/tune.py` is the random search for its design constants. `runs/` has the device results up to 13368 probes.

| probes $`n`$ | loss bound of the proof (floating point) | times $`n^{4/3}`$ | gap from solved balances | times $`n^{4/3}`$ | gap of the optimized two-bank design |
|---:|---:|---:|---:|---:|---:|
| 1192 | 7.33e-2 | 926 | 2.72e-2 | 344 | 6.40e-3 |
| 2236 | 3.05e-2 | 890 | 1.17e-2 | 341 | 4.70e-3 |
| 4628 | 1.13e-2 | 866 | 4.42e-3 | 341 | 3.28e-3 |
| 9018 | 4.46e-3 | 837 | 1.85e-3 | 348 | 2.36e-3 |
| 13368 | 2.61e-3 | 826 | 1.10e-3 | 347 | 1.94e-3 |

These numbers illustrate the theorem at $`V=1.8654`$. They are not part of the proof. A numerical test cannot confirm a lower bound over all devices. That part rests on the written proof.

## Scope and what stays open

The model is exactly that of the question: linear response, single-channel terminals, symmetric scattering, full energy line. The constants $`c,C`$ are not computed. The constant $`C`$ of our device is large. At moderate $`n`$ the earlier two-bank design has the smaller gap, and in our computations the new device is better only from somewhere between 4628 and 9018 probes on. This does not affect the exponent. The problem is a pending proposal without a permanent number at the time of writing. It is not known here whether $`n^{4/3}(P_\infty-P_n)`$ converges.

## Closest earlier result

Zhang and Cui, note attached to the proposal of this problem: the model reduction, the scalar formula for $`P_\infty`$ and $`cn^{-3/2}\le P_\infty-P_n\le Cn^{-1/2}`$. The reduction and the idea of testing the balances with affine functions come from there and are re-proved in `proof.md`. New here: the device with many crossing energies, the two-hub lemma, the cutoff-independent test function, the single-crossing estimate, and so both matching bounds.
Bertin-Johannet and coauthors (arXiv 2507.13279) fit a $`1/(N+1)`$ approach for a different model, in which each of $`N`$ collectors has its own load.
