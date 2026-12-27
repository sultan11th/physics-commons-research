# Log (times from `date -u`)

## 2026-12-26 08:21 UTC. Reading
Read the entry for PC-4354, block H11, the collection page and the block page. Public issue search: 20 issues name PC-4354, none names H11.
Opened the two cited papers. Both known values are energies of variational states. The first paper also gives a DMRG extrapolation of -0.70449(129).

## 2026-12-26 08:21 to 08:25 UTC. Program and first scan
Wrote a projector determinant Monte Carlo program in C++. It measures the energy of a Trotter-projected free Fermi sea, which is an upper bound.
Checked on 2 x 3 sites against exact projection. On 8 x 8 the average sign is 0.96 at Theta = 1.0, 0.42 at 1.6, 0.14 at 2.0 and zero within error
at 3.0. Staggered trial fields raise the energy at short times. Dead end for now.

## 2026-12-26 08:25 to 08:28 UTC. Energy against projection time
Flat profile, dt = 0.1: -0.68912(21) at 1.0, -0.69183(26) at 1.2, -0.69550(57) at 1.6, -0.69655(88) at 1.8.

## 2026-12-26 08:28 to 08:31 UTC. Interaction profile
Stronger interaction on the outer slices lowers the energy at equal sign. Factor 0.4 is the best of the values tried at Theta = 1.0.
Weaker outer interaction is worse. Factors 0.8 and 1.2 lose too much sign.

## 2026-12-26 08:31 to 08:33 UTC. Repeat with fresh seeds
A four-seed value of -0.70088(78) at Theta = 1.6 was not confirmed. Twenty fresh seeds gave -0.69791(154). Pooled value -0.69836(132).
Theta = 1.4 gives -0.69675(51) from 24 seeds. No point is below -0.69928 with significance so far.

## 2026-12-26 08:36 to 08:39 UTC. Prior-work search
Public issue search repeated: no post names H11. Two December 2026 papers matter. arXiv 2612.39653 reports a D = 40 tensor network energy on the
same lattice that matches the neural value -0.69952. arXiv 2612.03996 publishes a variational projector Monte Carlo method close to ours.
The DMRG scripts and outputs behind -0.69840 and -0.70449(129) are public. No public code found that reaches -0.6992 on this lattice.
A Zenodo record of the same day certifies [-1.008, -0.6478] for the periodic 8 x 8 lattice, which is a different problem.
Result: the number and the method are public in part. Own runnable code and a tighter ground-state estimate would still be new.

## 2026-12-26 08:54 to 09:52 UTC. Variational projector program and dead ends
Wrote `src/vpq.cpp`: layers of site dependent Gutzwiller factors and hopping on a mean-field determinant, optimised after projection. Gradients
agree with finite differences of an exact enumeration. Best optimised states so far: -0.6973(3) at total time 1.0 and -0.6980(4) at 1.2.
Dead ends: second-neighbour hopping, bond singlet layers, Neel or two-wall or random patterns, singlet projection (sign goes to zero with the
rotation angle), charge-channel fields (phase averages to zero). Finding: coarse steps next to the middle slice raise the energy
(-0.6893(3) and -0.6883(6) with steps of 0.2). Steps must become finer towards the middle.

## 2026-12-26 09:52 to 10:08 UTC
- Energy against projection time from the best optimised 6-layer state with extra layers (.1 per layer, .05, .03 at the end): total times 1.46, 1.86, 2.26 gave -0.6993(5), -0.7010(11), -0.7015(28), signs .37, .13, .04.
- Exact tests on 2x4 and 3x3: steps that shrink geometrically towards the middle lose the least energy.
- Dead end: larger hop amplitudes in the outer layers. They help on 2x4 and 3x3 but raise the 8x8 energy by .003 to .009.
- State family F1 to F4 fixed (files in states/). Production with fresh seeds started at 10:08 UTC. No data of these four states existed before.

## 2026-12-26 10:13 to 10:18 UTC
- Attempt at a full natural-gradient optimiser. Its metric estimator lacked the connected part of the second derivative, so the step was wrong and the program was dropped. The gradient part was correct. For F1 the gradient over all 784 symmetric parameters, and over 68 collective directions, is zero within its noise. No further optimisation. The production of F2 to F4 was paused for about two minutes during this test.

## 2026-12-26 10:18 to 10:30 UTC
- Wrote `verify.py`: exact small-lattice checks, analysis of the raw bins, an independent numpy sampler, the E0 estimate and negative controls.
  First full run 6 min 32 s. The numpy sampler gave -0.6988(10) for F1, the C++ sampler -0.6988(2). Eight seeds on a 2x4 lattice agree with the exact value.
- Phase A stopped at 10:29 UTC (all complete bins kept). Energies so far: F1 -0.69878(17), F2 -0.69938(27), F3 -0.69864(45), F4 -0.69965(49).
- Phase B started at 10:29 UTC, detached, 20400 s: F4 with 12 walkers, F2 with 4, F1 with 2, numpy sampler on F1 with 2 processes. New seeds.
  The states and the length of the run were fixed before the start.

## 2026-12-26 18:21 to 18:25 UTC
- Phase B ended at 16:09 UTC. Pooled energies: F1 -0.69867(5), F2 -0.69910(5), F3 -0.69867(43), F4 -0.69967 with errors .00008 (bins) and .00011 (walkers).
- Public issue search: one new post names H11 (issue 9295, partial result). Energy -0.68517(64) from variational Monte Carlo with a Lanczos step, and a certified
  lower bound -0.954529. Its energy is above ours by .0145. The question of the block stays open after it.
- F4 plus two standard errors is level with the published value -0.69952. To see whether the method goes below it, one more state F5 with a last stage of
  length .5 was fixed (13 layers). A 60 s speed test gave the sign .066 (its data are not used). Phase C started at 18:24 UTC: F5, 27 walkers, 18000 s,
  and two independent numpy runs of the same state. F5 is the headline state whatever it gives.

## 2026-12-26 18:25 to 18:28 UTC
- Raw bins of phase B compacted by a factor of 10 with `src/compact.py` (sums are unchanged). `verify.py` extended to F5. The quoted error is now the largest of
  three estimates. The small-lattice ratios for the estimate of E0 now use the last stages of F1 and F5 (range .30 to 4.96).
- Web searches (thesis, personal pages, method) found no other energy for this lattice below -0.69952 and no runnable code for it.
- Phase C keeps running, expected end 23:26 UTC.

## 2026-12-26 23:25 to 23:35 UTC
- Phase C ended at 23:25 UTC. F5: -0.69976 with standard error .00013 (three error estimates .000125, .000129, .000126), sign .067. Two standard errors above: -0.69950.
  First and second half agree. One walker reported a relative update error of 1.1e-4 in one check. Without it the energy is -0.69980(13).
- Independent numpy runs: F1 -0.69855(17), F5 -0.7029(19), F4 -0.7010(38). All agree.
- F5 is level with the best published energy and not clearly below it. The claim is a reproduction, not a new record.
- Estimate of E0: -0.7013, statistical .0004, systematic range -0.7052 to -0.7000.
- Public issue search and web searches repeated. Only issue 9295 names block H11, with a much higher energy. No other runnable code for this value found.
- Constants of `verify.py` set from the raw bins, full check run, output in `check_output.txt`.

## 2026-12-26 23:33 UTC
- Full run of `verify.py`: all five claims pass in 380 s, exit code 0. The production sampler was rebuilt with the command of the README and gave F1 = -0.6990(8) in 40 s.
- Last public issue search: 30 issues name PC-4354, only issue 9295 names H11.

## 2026-12-27 00:00 to 00:12 UTC. Changes after the report
- Rounding of the C++ sampler tested on F5 with a -DCHECK build (the default build is bit-identical to the production program): 215506 update checks, median 7.8e-8,
  99.9 percent point 1.1e-5, largest 3.6e-4. 438 sampled configurations recomputed with 60 digits: all signs right, largest error 6.8e-8 per site, mean 1.9e-10.
  A first dump was lost because the parallel processes mixed their output. The dump now writes whole lines.
- Stress test on 4x3 sites with strong layers: no bias at 6, 10 and 13 layers. At 16 layers the energy is 0.0017 too low (2.8 standard errors) and the update errors
  are of order one. The range of validity is now stated in README and proof.
- `verify.py`: fixed numbers of sweeps and fixed seeds, times to stderr, new claim 6 (rounding). The in-run numpy measurement of F5 was removed. Its error was 0.033, so it had
  no power. The stored numpy run (error 0.0019) stays.
- The walker error is now a delete-one jackknife. F1 changes from .00006 to .00009 (.0000804 rounded up). The other errors do not change.
- Texts: size of the numpy check for F5, error bar 4.3 times the published one, nominal confidence level, published methods and DMRG scripts named, order of the F4 and F5 runs,
  E0 called a rough estimate.
- Two full runs of the new `verify.py`: all six claims pass, 278 s, exit code 0, both outputs identical. Saved as `check_output.txt`.
- Public issue search at 00:11 UTC: 30 issues name PC-4354, only issue 9295 names H11. No change.
