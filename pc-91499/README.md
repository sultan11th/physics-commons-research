# The regular Halbach coefficient is optimal unless many sectors are extremely thin

Partial result for PC-91499. The question asks whether $`\lim nD_n=-2\log(1-e^{-1})/\log2=1.32345\ldots`$ for all segmented Halbach arrays with at least half the regular centre field.

**Result.** Let designs with $`n\to\infty`$ sectors satisfy $`|F(0)|\ge C_n/2`$. Then $`\liminf nD\ge-2\log(1-e^{-1})/\log2`$ if one of these holds.

* (a) All but $`o(n)`$ sectors have width at least $`n^{-1-\varepsilon_n}`$, with some $`\varepsilon_n\to0`$.
* (b) All but $`o(n)`$ of the jumps $`|M_j-M_{j-1}|`$ are at most $`\phi_n`$, with some $`\phi_n=o(n^{-1/2})`$.
* (c) The total jump $`\sum_j|M_j-M_{j-1}|`$ is $`o(n^{1/2})`$.
* (P) A weaker local condition, stated in `proof.md`, which (a), (b) and (c) imply.

The regular design satisfies (a), (b) and (c) and has this coefficient. Fix the rates $`\varepsilon_n`$, $`\phi_n`$, the bound $`o(n)`$ on the number of exceptions and the bound $`o(n^{1/2})`$ on the total jump, large enough to admit the regular design. Then (a), (b) and (c) each define a class of designs for every $`n`$, and $`n`$ times the infimum of $`D`$ over the class tends to the conjectured value. No bound on the density of cuts and no width floor of order $`1/n`$ is needed.

**Consequence.** If the conjecture is false, a design sequence that beats the coefficient must have, for infinitely many $`n`$, at least $`cn`$ sectors thinner than $`n^{-1-c}`$ and at least $`cn`$ jumps larger than $`c\,n^{-1/2}`$, for some $`c\gt 0`$. Its total jump is then at least $`c^2n^{1/2}`$ for these $`n`$. That both hold for the same $`n`$ follows by passing to nested subsequences, see `proof.md`, Section 0.

## Claims

1. Theorem 1. Condition (P) implies $`\liminf nD\ge-2\log(1-e^{-1})/\log2`$. Proved in `proof.md`, Section 6.
2. Theorem 2. Each of (a), (b), (c) implies (P) when $`nD`$ is bounded. Proved in `proof.md`, Section 7.
3. Lemma 5.1, a global inequality between window density, mean field and outer field. Proved by `verify.py` in outward rounded interval arithmetic, with the reductions written in `proof.md`, Section 5.
4. Lemmas 2.1, 2.2, 2.3 on logarithmic potentials of $`N`$ atoms with a complex factor. Proved in `proof.md`, Section 2.
5. Proposition 4.1, the local inequality on long windows. Proved in `proof.md`, Section 4.

For claims 1, 2, 4 and 5 the program only tests the statements on examples. The proof is the written one.

## How to reproduce

`python3 -I verify.py` from this folder. It needs a Python 3 that has both numpy and mpmath. We used the system `python3`, version 3.12.9, with numpy 2.3.4 and mpmath 1.4.1. Under `-I` a virtual environment without mpmath fails with a message that says so. The run takes under one minute on one core. The output is in `check_output.txt`. It includes negative controls that must fail.

## What stays open

The question for all designs. The missing case is a design in which a positive proportion of the windows of length $`X/n`$ contain extremely thin sectors with large jumps, for example width $`n^{-2}`$ and a jump of size 1. There the local limit has an extra term of a fixed sign that the test in Section 4 does not control. A numerical experiment (`src/pairs.py`, not a proof) shows that evenly spaced thin sectors lose by about 9 percent to the regular design at the regular density of cuts. We found no counterexample.

## Closest earlier results

* Z. Xie, public issue 15300. The sharp coefficient when every width is at least $`6\pi/(5n)`$, and more generally when $`\liminf nh_n\gt \sqrt2`$ for the least width $`h_n`$ together with a cap $`5/3`$ on the density of cuts or asymptotically full centre strength. All these designs satisfy (a).
* J. Ma, public issue 15496. The bound $`2\operatorname{artanh}(e^{-1})/\log2=1.1136\ldots`$ is strict for all designs. Our result does not improve this for designs outside (P).
* X. Zhang and Z. Cui, proposal in public issue 14435. The upper bound, the bound $`1.1136\ldots`$, and the sharp coefficient when the jumps do not cancel. That class is contained in (c).
