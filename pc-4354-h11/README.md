# PC-4354, block H11: energy of the open 8 x 8 Hubbard lattice, with error bar and code

Hubbard model, 8 x 8 sites with open edges, t = 1, U = 8, 28 electrons of each spin, zero temperature. Energies are per site.

**Result.** A fully stored variational state (F5, one text file with 13 layers) has the energy

    E = -0.69976 +- 0.00013   (one standard error, 3.1e8 correlated measurements, 27 independent walkers)

This is a sampled energy of an exactly defined state, so it is an upper bound on the ground-state energy up to the statistical error. The headline
bound is E0 <= -0.69950 at two standard errors. Our error bar is 4.3 times the published 0.00003 of the tensor network value. The confidence level is
nominal, because 27 walkers fix the error itself only to about 14 percent.

**Comparison.** Published energies of the same lattice are -0.69928(3) (tensor network states, arXiv 2502.13454), -0.69952 without an error bar
(neural state, arXiv 2507.02644) and -0.69840 (DMRG, arXiv 2502.13454). F5 lies 3.6 combined standard errors below the tensor network
value. It agrees with the neural value: F5 is lower by 0.00024, which is 1.9 standard errors. So this is a reproduction at the level of the best
published energy. We do not claim a new record. The DMRG extrapolation -0.70449(129) is an estimate and not a bound. A public post on this block
(issue 9295, partial result) has -0.68517(64) and a certified lower bound -0.954529. Our energy is 0.0145 lower. Its lower bound is a different result.

**The method is not new.** Variational projector Monte Carlo (arXiv 2612.03996) and variational auxiliary field Monte Carlo (arXiv 2101.07045) are
published. Public DMRG scripts for this lattice reach -0.69840 (github.com/hczhai/2d-hubbard-dmrg-2024). A tensor network paper with D = 40 (arXiv 2612.39653)
says that its energy matches the neural value, with the digits only in a figure. New here are the stored state, its error bar and the runnable code.

| state | layers | last stage | sign | samples | energy per site | standard error | two standard errors above |
|---|---|---|---|---|---|---|---|
| F1 | 9 | 0.09 | 0.525 | 4e+07 | -0.69867 | 0.00009 | -0.69851 |
| F2 | 10 | 0.18 | 0.369 | 6.8e+07 | -0.69910 | 0.00005 | -0.69900 |
| F3 | 11 | 0.28 | 0.231 | 2.3e+06 | -0.69867 | 0.00044 | -0.69780 |
| F4 | 12 | 0.38 | 0.136 | 1.7e+08 | -0.69967 | 0.00011 | -0.69944 |
| F5 | 13 | 0.50 | 0.067 | 3.1e+08 | -0.69976 | 0.00013 | -0.69950 |

Rough estimate of the true ground-state energy (not a theorem): -0.7013, with a statistical error of 0.0004 and a systematic range from -0.7052 to -0.7000. The DMRG extrapolation -0.70449(129)
lies inside this range.

## Claims

1. The sampled quantity is the exact energy of the stored state, with no time-step error (`proof.md`, Lemmas 1 to 5). On five small lattices the sum over all
   fields equals the full many-body result to 1e-9, and the numpy sampler reproduces the exact energies of two more.
2. The raw bins give the energies of the table, and F5 plus two standard errors is at most -0.69950.
3. A second sampler, written in numpy with a different estimator, agrees within its own errors: F1 -0.69855(17), F4 -0.7010(38), F5 -0.7029(19). For F5 this
   is a check at the level of 0.002 only. At the level of 0.0001 the F5 value rests on the C++ sampler alone.
4. The estimate of E0 follows from F1, F5 and exact small-lattice ratios, with statistical and systematic errors stated apart.
5. Wrong inputs are rejected (a field strength that is off by 2 percent, and a damaged state).
6. Rounding errors of the C++ sampler on F5 are harmless. In 438 sampled configurations, recomputed with 60 digits, all signs are right and the local energy
   per site is off by at most 6.8e-8. The checker recomputes 11 of them.

F5 was added after the data of F4 had been seen, and it was named the headline state before its own run. F4 = -0.69967(11) supports the same conclusion on
its own.

## Reproduce

    python3 -I verify.py                       # all claims, one core, about 5 minutes, numpy and mpmath, same output on every run
    python3 -I verify.py remeasure states/F1.par 3600 1 out.txt     # longer independent run of a stored state

The production sampler:

    g++ -O3 -march=native -mprefer-vector-width=512 -ffast-math -DLX=8 -DLY=8 -DNE=28 -o fast src/fast.cpp -lopenblas
    ./fast states/F5.par NPROC SECONDS SEED 100 OUT 4000

It is written for processors with AVX-512 and is slower on others.
**Range of validity.** The sampler multiplies the layers without stabilisation. This is safe for F1 to F5. It is not safe for much deeper or stronger layers: on a 4 x 3
test with 16 layers of g between .8 and 1.6 the energy came out 0.0017 too low, which would break the upper bound. The program prints a warning when an update
error exceeds 1e-4. Compile with -DCHECK to see all update errors. Do not trust runs in which they reach 1e-2. The output columns are: walker, bin, number of measurements, sum of the denominators, sum of the numerators (total energy),
sum for the double occupancy, sum of the signs, 0, mean square, maximum, seconds. The energy per site is (sum of column 5)/(sum of column 4)/64.
Cost on our machine: an error of 0.001 per site needs about 140 core seconds for F1 and about 2.3 core hours for F5. The quoted F5 error used 135 core hours, so a rerun
confirms F5 to 0.001 in about two core hours and to 0.00013 only at the full cost.

## Files

- `states/`: the five states and `base.par`, the optimised first six layers. `src/add_tail.py` makes F1 to F5 from it.
- `runs/`: raw bins. A, B and C are three production phases with different seeds. Files of phase B and C were compacted with `src/compact.py`.
- `runs/F5_configs.txt`, `runs/rounding_F5.txt`, `runs/update_error_F5.txt`, `runs/stress/`: the rounding tests. `src/stress.py` makes the stress states.
- `src/fast.cpp` (production), `src/vpq.cpp` (optimiser), `proof.md`, `sources.md`, `log.md`, `check_output.txt`.

## What stays open

- The bound carries a statistical error. It is not a certified inequality.
- The exact E0 is not known. Our estimate rests on 18 small-lattice ratios that spread by a factor of 16, so it is a rough guide.
- We make no statement on the thermodynamic limit, on pairing or on stripes.
