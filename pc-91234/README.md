# One release and one rotation per cycle reaches the speed limit for two modes at frequencies 1 and 2

**Answer: yes.** For two harmonic modes with frequencies 1 and 2 under one common control $`0\le u(t)\le1`$,

```math
\lim_{R\to\infty}\frac{\log R}{T(R)}=B,\qquad 0.24117773292012\lt B\lt 0.24117773292013 .
```

More precisely $`(\log R-0.585)/B\le T(R)\le(\log R)/B+K`$ for all $`R\ge1`$, with a constant $`K`$ that does not depend on $`R`$.
The bound holds for every measurable control. Nothing is assumed about the number or the spacing of switchings or about singular arcs.
The supremum $`B`$ is attained by one release (trap off) of duration $`S`$ with $`3.92539280386\lt S\lt 3.92539280387`$ followed by one rotation (trap on) of duration $`T`$ with $`1.98241738417\lt T\lt 1.98241738418`$.

## Method in short

The state is the pair of directions of a vector in each mode, a point of a torus. We construct one bounded function on this torus such that a weighted sum of the two logarithmic growths plus this function never increases faster than $`B`$. Near the candidate cycle the function is given by exact formulas. Elsewhere it is a cubic spline with rational coefficients (`certificate.json`). The function is not continuous. It has jumps on two short segments, which every trajectory crosses in one direction only, and in that direction the function drops. Such drops only help the bound. A linear program found the spline. The program `verify.py` checks it in outward rounded interval arithmetic and does not rerun the search.

## Claims

1. There is a stationary cycle $`(S,T)`$ in the enclosures above with $`L_1=L_2=B(S+T)`$, and the weight $`w`$ of mode 1 satisfies $`0.94888344274\lt w\lt 0.94888344275`$.
2. The explicit local potentials along this cycle satisfy all inequalities of Lemmas 4 to 7 and the conditions L8 of `proof.md`.
3. The spline lies strictly above the local potentials on the part of the tube boundary where the two are joined (Lemma 8).
4. The whole torus is covered by rectangles on which the required inequality holds, and the oscillation of the function is below 0.585 (Lemma 9). With the written proof this gives $`\log R\le BT(R)+0.585`$.
5. The controls $`u=1`$ and $`u=1/4`$ generate the full six-dimensional Lie algebra. With the written proof this gives $`T(R)\le(\log R)/B+K`$.
6. Negative controls: four wrong inputs are rejected (a smaller $`B`$, a shifted spline in both directions, one changed coefficient).

Claims 1 to 6 are what the program tests. The step from them to the theorem is the written proof in `proof.md` (Lemmas 1, 3, 7, 8a, 10, 11 and the two propositions).

## Reproduce

    cd out
    python3 -I verify.py

It needs numpy and mpmath, runs on one core in about one minute and exits with 0 only if all claims pass. The output is in `check_output.txt`.

- `src/independent_test.py SEED` (needs scipy) shares no code with the checker. It follows the function along random trajectories in ordinary floating point. In 14.4 million steps for each of two seeds the largest increase was about 1e-15. With the option `nogap` the matching functions are left out and the test fails, as it should.
- `src/test_intervals.py` compares every enclosure function with mpmath at 50 digits.
- `src/cut4.py` and its modules are the search. They are not needed for the check. The configuration is `runs/search_config.json`.

## Closest earlier result and what is new

The question comes from Zhang and Cui (proposal #10950 and `proof.md` of the repository DelicateNorman/two-mode-trap-expansion, commit 174bfedf). They found the candidate cycle and its weight, proved that the limit exists, and proved the bound for all words whose off times are at least 1 and whose on times are at least 13/8. They write "We do not resolve the boxed equality." Their Section 17 names a bounded function on the pair of projective angles, satisfying a pointwise inequality for $`u=0`$ and $`u=1`$, as one option to certify a positive answer, and adds "No such certificate is asserted here." The function constructed here is a certificate of this kind. New here is the bound for all measurable controls, hence the equality they ask for. Also new is the sharper form $`T(R)=(\log R)/B+O(1)`$. The proof here does not use their arguments.

## What stays open

The question as stated is settled. Not treated here are an explicit value for the constant $`K`$, the uniqueness of the optimal cycle, and other pairs of frequencies.
