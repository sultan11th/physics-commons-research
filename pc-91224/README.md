# The two-pulse Rydberg echo is the unique fastest common recovery

**Answer: yes.** For $`x=5529/10000`$, frequency ratios $`1`$ and $`4/15`$ and one common measurable intensity $`0\le u(t)\le4`$, the global minimum recovery time is

```math
T_{\min}=T_*=2a+b+x,\qquad 2.39289784625628\lt T_*\lt 2.39289784625629,
```

and the reference sequence $`X(x)Y(a)X(b)Y(a)X(x)`$ is the only control (up to null sets) that reaches it. Singular controls and any number of switches are included in the comparison.

This is a computer-assisted proof. The lemmas are proved by hand in `proof.md`. Their numerical hypotheses are checked by `verify.py`, in exact rational or in outward rounded interval arithmetic.

## Idea

1. A public barrier certificate gives a function $`V`$ that cannot decrease along any trajectory. A minimizer must keep $`V\le0`$ from $`t=0.0009`$ on.
2. On each of three time stages the control is replaced by the bang-bang control of equal mass. The integrated difference has one sign per stage. An exact gauge transformation turns $`V`$ into the value for the bang-bang control plus a term that is at least $`f(\beta)`$, where $`\beta`$ is a weighted $`L^1`$ size of the integrated difference.
3. A sweep in time shows that $`\beta`$ stays small and that the three switch times stay in narrow boxes.
4. So the switching function of a minimizer has three forced zeros. They determine it up to a factor, and it has no fourth zero. Hence the control is exactly $`4,0,4,0`$.
5. An interval Jacobian shows that only one such control recovers both modes in the remaining box. It is the reference.

## Claims

1. The barrier certificate is valid: 288 rational matrices, built from the stored integer matrices and multipliers, are positive definite and the endpoint gap is positive. So $`T_{\min}\gt 2.392`$ (this bound is due to Zhang and Cui, rechecked here).
2. Every minimizer satisfies at $`t=1.9`$: $`\beta\lt 0.0004`$, and its equal-mass switches lie in $`[0.35646,0.35841]\times[1.48085,1.48503]\times[1.83678,1.84410]`$ (sections 4 to 7 of `proof.md`).
3. The switching function of every minimizer has exactly three zeros, all simple. So every minimizer is $`4,0,4,0`$ with three switches (section 8).
4. In the remaining box exactly one such control recovers both modes. It is the reference, so $`T_{\min}=T_*`$ and the minimizer is unique (section 9).
5. Tests that are not part of the proof: the interval arithmetic against 50 digit values, and the inequality of section 5 against random controls integrated by separate code.
6. Six wrong inputs are rejected (negative controls).

A PASS of claims 1 to 4 means that the numerical hypotheses hold. The step from them to the theorem is the written proof.

**Assumptions of the arithmetic.** The interval code uses only $`+,-,\times,/`$ and square roots of double precision numbers and assumes IEEE 754 rounding for them. Sine and cosine are computed by the program itself with an error bound proved in section 10 of `proof.md`. No accuracy of library functions is assumed. The enclosure of $`T_*`$ uses the interval type of mpmath.

## Reproduce

`python3 -I verify.py` in this folder. It needs numpy and mpmath and takes about 75 seconds on one core. The output of our run is `check_output.txt`.

- `barrier.json`: barrier certificate by Zhang and Cui, unchanged.
- `certificate.json`: 539 time cells, boxes and levels of the sweep. The checker does not search for them.
- `src/build_certificate.py OUT_FOLDER`: the program that chose the cells. It takes less than a minute. A rerun in a separate folder gives the shipped file exactly.
- `src/multistart.py SEED STARTS`: independent numerical search. 480 starts with 7 arcs and free intensities found no recovery shorter than $`T_*`$ (`runs/`). This is evidence only.
- `src/lemma_tests.py SEED`: numerical tests of the hand-proved lemmas (`runs/`).

## Closest earlier results

- X. Zhang and Z. Cui, materials of proposal 10960: $`2.392\lt T_{\min}\le T_*`$, optimality of $`T_*`$ among 0/4 controls with at most two full pulses, and an isolation estimate. They leave the interval from 2.392 to $`T_*`$ open.
- Y. Sagi, O. Firstenberg, N. Davidson, G. Raz, arXiv:2608.04812: optimality in the symmetric two-pulse family. Appendix C says "A global multimode minimum-time theorem over all common controls remains open."

New here is the exclusion of every measurable control with $`2.392\lt T\lt T_*`$, the proof that every minimizer has exactly three switches, and uniqueness.

## What stays open

Nothing in the question as stated. The theorem is for these numbers only. Other ratios, gate durations and intensity bounds need a new barrier and a new sweep.
