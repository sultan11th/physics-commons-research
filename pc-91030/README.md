# The static term overtakes sound exactly at dimension 46

**Result.** For the holographic capacity growth problem as stated, $`R_0\lt \Delta R`$ for every integer $`4\le d\le45`$ and $`R_0\gt \Delta R`$ for every integer
$`d\ge46`$. The answer to the question is yes. No comparison is reversed or equal.

## Claims

1. **Exact reformulation.** With $`b=u^2`$ an explicit first order map takes the static equation to $`(pf')'=b\,q\,f`$, which is linear in $`b`$, and the integrand of $`R_0`$
   becomes exactly $`f_U(X)^2+\pi^2f_G(X)^2`$ (Lemma 1).
2. **Explicit quadrature error.** After $`u=\log(1+e^v)`$ the trapezoidal rule with step 0.2 has error at most $`5.46\cdot10^{-5}`$ for the momentum integral, for all $`4\le d\le400`$ (Lemmas 2 to 5).
3. **$`R_0\gt \Delta R`$ for $`46\le d\le400`$.** At $`d=46`$: $`R_0/\Delta R\ge1+7.64\cdot10^{-6}`$. For $`47\le d\le400`$: at least $`1+7.3\cdot10^{-5}`$.
4. **$`R_0\lt \Delta R`$ for $`4\le d\le45`$**, large-momentum tail included. The closest case is $`d=45`$: $`R_0/\Delta R\le1-7.66\cdot10^{-5}`$.
5. **$`R_0\gt \Delta R`$ for all $`d\ge401`$**, with $`R_0/\Delta R\ge1+(2\log2-1)/d-7.6\,d^{-3/2}\gt 1`$.
6. **Enclosures at the crossing.** $`R_0-\Delta R\in[-0.01407,-0.01138]`$ at $`d=45`$ and $`R_0-\Delta R\in[0.00117,0.00386]`$ at $`d=46`$.

Claims 3, 4 and 5 together settle every integer $`d\ge4`$. The proof is in `proof.md`. It is computer assisted: the finite part and one inequality on a compact region are checked in ball arithmetic.

## How to reproduce

```
python3 -I verify.py        # from the folder that contains verify.py, about 30 seconds on one core, needs numpy, scipy, sympy, mpmath
```

The program prints one line per claim and exits with 0 only if all pass. It compares its enclosures with 50-digit values from separate code at $`d=4`$, tests Lemma 4 at 56 complex momenta with the original equation, compares with the 45 published uncertified values for $`d=4,\dots,48`$, and checks that five false statements are refused. Printed bounds are rounded outward, and the claims test the decimals stated here. The saved output is `check_output.txt`.

- `runs/enclosures.csv`: certified bounds of $`R_0/\Delta R`$ for $`d=4,\dots,48`$ (two-sided) and $`d=49,\dots,400`$ (lower), written by `src/table.py`.
- Tests that are not part of the proof. Each script writes `PASS` or a list of comparisons, and the log with the same name is in `runs/`.
  - `src/test_sector_bounds.py`: Lemmas 2, 3, 4 and 7, on four lines of complex $`b`$ and at real $`b`$ (uses `src/float_solver.py`, a solver of the original equation).
  - `src/test_horizon_constants.py`: every constant of Sections 3 and 4, by direct integration at complex $`b`$.
  - `src/test_trial_function.py`: the integrals and bounds of Lemma 6.
  - `src/test_tail_and_corner.py`: Lemmas 7, 9 and 11 in double precision.
  - `src/test_large_d.py`: Lemmas 6, 7 and 11 with 40 digits for $`d`$ from 401 to $`10^6`$.

## Closest earlier result

X. Zhang and Z. Cui, "When does the static term overtake sound?" (github.com/DelicateNorman/sound-crossing), prove $`R_0/\Delta R=1+(2\log2-1)/d+O(d^{-3/2})`$ without an effective cutoff and give an uncertified numerical table for $`4\le d\le48`$. The expansion, its coefficient and the numerical location of
the crossing are theirs. New here: the exact map from the capacity problem, explicit error bounds, certified signs for $`4\le d\le400`$ and an explicit cutoff with an effective inequality. The linear equation that the map leads to is known: it is the scalar graviton equation of the AdS soliton in hep-th/9908175 (for every $`d`$), and for $`d=6`$ the equation $`S_4`$ of hep-th/0003115.

## What stays open

Nothing for integer $`d\ge4`$. A single crossing of the continuous function of real $`d`$ is not shown here. The gravitational prescription is taken as given, as the problem asks.
