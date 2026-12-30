# The first narrowing of a drying elastic array follows the Gumbel law at every fixed width fraction

**Result.** For the periodic spring-block array of the question ($`N=2m^3`$, $`E=m^{-4}`$, $`T=1/(2E)`$, random widths scaled with $`A_*`$ and $`u_m`$), for every fixed real $`z`$ and every fixed $`\kappa\in(0,1)`$,

```math
\Pr\{\text{some } h_j(t)\le 1-\kappa \text{ at some } 0\le t\le T \text{ while the solution exists}\}\to 1-\exp(-e^{-z}).
```

The case $`\kappa=1/4`$ is the question as posed. The answer is: the limit is **proved**. The probability that a width reaches $`1-(\log m)/m`$ but no width reaches $`1-\kappa`$ tends to zero.

**Closest earlier result.** The proposal note of Zhang and Cui (https://github.com/DelicateNorman/evaporating-gap-onset, version f6b2b28, proof.md, eq. (5)) states the limit with $`1-\kappa`$ replaced by $`1-(\log m)/m`$. This gives the upper bound for the limit in the question. Page 19 of the note names the missing step, the growth of a localized peak from that small departure to a fixed one. This step is what is new here. The scaling, the entry stage and the form of the energy inequality follow the note and are proved again in `proof.md`. No other submission exists on the problem.

**Method.** The array is compared with an approximate solution of arbitrarily high order in $`1/m^2`$. It is built by iteration on complex strips in the slow space variable whose width shrinks like the inverse of the peak amplitude, with one restart shortly before the peak becomes large. The energy estimate loses a fixed power of $`m`$ that does not depend on the order, so a high enough order closes the argument.

## Claims

1. **Limit theorem** as above, for every fixed $`\kappa\in(0,1)`$ and real $`z`$. Proved in `proof.md` (Sections 1 to 10). The program tests the predicted behaviour in two ways. (a) Direct integration of the original equations on the full ring at $`m=6`$, $`N=432`$: one random envelope reaches departure 1/4 at $`5A_*`$ and does not at $`0.8A_*`$. (b) Larger arrays are computed with the iterated path of order 3 of claim 2, not with the original equations: single peaks at $`m=20`$, a departure 0.6 at $`m=16`$, and random envelopes on the full ring at $`m=12`$. See the warning on finite size below.
2. **High-order path** (Propositions 5.1, 8.1, Lemmas 5.2, 6.2). The correction of order $`n`$ is at most $`m^{-2n}`$ times the cubed amplitude, up to powers of $`\log m`$, and the residual is smaller than any given power of $`1/m`$. The program checks the exact splitting identities in rational arithmetic, the orders at $`m=14,20,28`$, and the convergence of the path to a direct integration of the original equations at departure 1/4 ($`m=10`$, a ring of 400 sites, which is shorter than the full ring of 2000).
3. **Energy inequality** (Lemma 7.1) for departures up to any fixed size below one. The program tests it on random arrays with constant 30.
4. **Entry into the final window** (Lemmas 2.1, 2.3). The program compares the transfer formulas with numerical solutions.
5. **Profile and margins** (Lemmas 3.0, 3.1, 4.1 to 4.3). The number $`A_*`$ exists and is unique. Near-critical shots have linear margins, and the leading profile extends to complex strips with uniform bounds. The program tests this up to scaled amplitude 1000.
6. **Extreme value law** for the envelope (Proposition 9.1). The crossing formulas that are used are proved in Lemma 9.2. The program checks the normalization, simulates the supremum at $`m=2000`$ and evaluates the second factorial moment bound.

All six are proved in `proof.md`. The program is a finite-size, floating-point test of the ingredients (only the splitting identities are checked exactly). It does not replace the proof.

## Warning on finite size

The theorem is a limit statement. At small $`m`$ the effective threshold lies far above $`A_*`$. For exactly alternating data prescribed at $`s=-1.2`$ the program finds the threshold at $`4.60A_*`$, $`1.82A_*`$, $`1.17A_*`$, $`1.04A_*`$ and $`1.01A_*`$ (within 0.005) for $`m=6,10,20,40,80`$. The relative excess is between $`60/m^2`$ and $`100/m^2`$ for $`m=10`$ to $`160`$. So an array with $`m=10`$ and amplitude $`1.1A_*`$ or $`1.3A_*`$ is expected not to reach 3/4, and this does not contradict the theorem. The amplitudes above $`A_*`$ in the tests of claim 1 were chosen above this shift. They illustrate the mechanism and do not measure the limit law of the array.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 2 to 3 minutes on one core). It prints one line per claim, runs two negative controls and exits with 0 only if everything passes. Single claims: `python3 -I verify.py 2`. The stored output is `check_output.txt`.

## What stays open

- No rate of convergence is given. The proof suggests slow corrections of the size of a power of $`1/\log m`$.
- Nothing is said about contact ($`h_j\to0`$), about the evolution after the first narrowing, or about $`\kappa`$ tending to one with $`m`$.
- The proof has not been refereed.
