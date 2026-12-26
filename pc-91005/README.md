# PC-91005: perfect cradles with all intermediate masses above 1/3

Problem PC-91005 of Physics Commons, "Perfect transfer in a generalized Newton's cradle", proposed in issue #8994 (https://github.com/OpenRSI-Foundation/physics-commons/issues/8994).

**Question.** Can one-dimensional elastic collisions move the full velocity of a unit-mass projectile to a unit-mass last particle, leaving everything else at rest, when every intermediate mass is strictly between 1/3 and 1?

**Answer.** Yes. The conjectural threshold 1/3 is false. Three exact examples are given.

| Record | Particles | Collisions | Intermediate masses in | Least mass minus 1/3 |
|---|---|---|---|---|
| `counterexample_n79.json` | 80 | 205 | [0.3343050767, 0.6657044287] | above 0.0009717 |
| `counterexample_n40.json` | 41 | 116 | [0.3336797035, 0.6663215087] | above 0.0003463 |
| `counterexample_n37.json` | 38 | 117 | [0.3333473943, 0.6666526077] | above 0.0000140 |

The first line has the widest margin. The last line has the fewest particles, with a small margin that is certified exactly. The supremum of the least intermediate mass is larger than 0.3343050.

## Claims

1. For each of the three records there is an exact mirror-symmetric mass list next to the stored decimals (within 10^-70), with all intermediate masses in (1/3, 1).
2. For these exact masses the mirrored collision word takes velocities (1, 0, ..., 0) to exactly (0, ..., 0, 1).
3. The stored positive rational gaps produce this word as a real motion, with all collision times distinct.
4. The supremum of the least intermediate mass is larger than 0.3343050 (from the example with 80 particles).
5. A separate decimal simulation that is given only masses and gaps finds the same collision order and the same final velocities. It covers even and odd n and has no speed cutoff.
6. The checker rejects 15 altered records and 2 altered words, each at the test where it must fail. It also handles the known three-particle chain with middle mass sqrt(5) - 2 correctly.

Claims 1 to 4 are proved in `proof.md` together with the interval computation in `verify.py`. Claims 5 and 6 are tests. Claims 1, 2 and 3 have separate tests with separate results, printed for each record. Tests 2 and 3 use the exact masses that test 1 provides, so they are reported as not run if test 1 finds no exact masses.

## Reproduce

    python3 -I verify.py

It needs only the Python standard library and takes a few seconds. The expected output is in `check_output.txt`.

## Files

- `proof.md`: statement, lemmas and proof.
- `verify.py`: the checker, with integer interval arithmetic.
- `counterexample_n79.json`, `counterexample_n40.json`, `counterexample_n37.json`: the records. `half_masses` are m_1, ..., m_d with d = floor(n/2), and m_(n-i) = m_i. `gaps_times_1e6` are the initial gaps times 10^6. `prefix` is the first half of the symmetric word (contact i joins particles i and i+1). `order` is the full chronological order.
- `src/evo3.cpp`, `src/filt.py`, `src/make_record.py`: search, timing test and record builder. `src/evo2.cpp` is the earlier search that gave the first examples.
- `src/cert_mpmath.py`: an earlier interval check written separately (needs mpmath). It also accepts all three records.
- `src/small_polynomial.py`: search for a small polynomial with the root m_1 (needs mpmath, numpy and scipy). Its results are in `runs/small_polynomial.txt`.
- `runs/`: the solutions found by the search and the search log.

## What is new

The closest earlier result is the note of the proposers (repository DelicateNorman/perfect-cradle-masses, commit a7f074d). It gives a family with least mass tending to 1/3 from below, proves that nothing better exists with two contacts per pair or with at most eight particles, and states "We have no general proof or such example." It also contains the idea of completing a mirror-symmetric velocity state by its mirrored reverse, and this work builds on that idea. New here are chains above 1/3, positive gaps that realize them, and the exact certificate.

One other answer to this question was posted shortly before this one, issue #9758 (https://github.com/OpenRSI-Foundation/physics-commons/issues/9758, a partial result). It states that no perfect transfer with all intermediate masses in [1/3, 1) exists with up to eleven particles, and that the threshold for arbitrary numbers of particles remains open. We did not check its proof and do not use it. It is compatible with the examples here, which have 38, 41 and 80 particles. The examples answer the question that it leaves open.

## What stays open

- The value of the supremum. The bound 0.3343050 is the best found in a search. No upper bound below 1 is proved.
- The smallest number of particles. It is at least nine by the note, and at least twelve if issue #9758 is correct. The example with 38 particles is the shortest found in a search restricted to symmetric chains.
- An explicit minimal polynomial. The masses are real algebraic numbers, given as the unique solution of an explicit rational system in a certified box. This determines them exactly and the proof is complete in this form. They are not written in one number field with a printed minimal polynomial, which is the format of the proposers' own examples. A numerical search (PSLQ) for the example with 38 particles found no integer polynomial for m_1 of degree up to 20 with coefficients up to 10^12, so such a polynomial would be large. See the end of Step 1 in `proof.md`.
