# No infinite cluster up to log 2 + delta in every half-plane forest-fire process with regrowth

**Answer: yes.** There is a deterministic $`\delta\gt 0`$ such that for every extended half-plane forest-fire process in the sense of Graf (arXiv:1406.1992, Definition 4), almost surely $`|C_{t-}(v)|\lt \infty`$ for all forest sites $`v`$ and all $`0\lt t\le\log2+\delta`$. One can take $`\delta=-\log(1-d)`$, where $`d`$ is the universal density of Theorem 3 in `proof.md`. No numerical value of $`\delta`$ is given.

The question was stated as open in arXiv:2407.13652, end of Section 1.2: "we believe that the process with recoveries displays an analogous property, namely that no infinite cluster emerges before some universal time". The journal version (doi 10.1007/s00440-025-01407-3) has the same sentence.

**Status of the evidence.** All five claims below are proved in `proof.md`, and the result rests on that written proof. The program `verify.py` tests finite consequences only. It cannot test the probability bounds of Theorem 3 and Proposition 4.

## Idea

At every scale $`n`$, with probability bounded below, a critical occupied semicircuit joins two boundary sites through critical arms in cones that no early fire enters. Soon after $`\log2`$ some fire burns it as a whole. Later it can be crossed only at regrown sites. The new estimate says that, given the two arms, such a crossing up to time $`\log2+\delta`$ has conditional probability bounded away from 1, uniformly in $`n`$, also close to the real line. Independent scales then finish the proof.

## Claims

1. **Theorem 1.** The statement above, for every process with these rules. Translation invariance is not used.
2. **Lemma 2.** Deterministic. Around a passage site of a crossing with the fewest regrown sites there are six arms, up to one dropped ring of width 2, for a burnt cluster rooted at the boundary of a general domain.
3. **Theorem 3.** For a small universal density $`d`$ of regrown sites, the six-arm event with passage sites has probability at most $`C(1+\log(n_2/n_1))\pi_6(n_1,n_2)`$ for all radii $`n_2\ge n_1\ge r_0`$, with a universal $`r_0`$.
4. **Proposition 4 (the new step).** The burnt semicircuit rooted by two cone arms is not crossed, jointly with the arms, with probability at least $`c\,\pi(n)^2`$, where $`\pi(n)^2`$ is the order of the probability of the arms.
5. **Corollary 5.** Almost surely each $`v`$ has one finite $`L`$ with $`C_{t-}(v)\subset B_L(v)`$ for all $`t\le\log2+\delta`$. The infinite-component rule is never used in this interval. The same $`\delta`$ works for every ignition rate $`\zeta\in(0,\infty)`$, which goes beyond the question (details at the end of Section 6).

## Reproduce

`python3 -I verify.py` (standard library, about 90 seconds, exit code 0 if all checks pass). Output in `check_output.txt`. Each claim has a negative control. For claim 1 it tests the pathwise comparison in simulated forest fires. For claim 2 it tests the six-arm conclusion on random crossed clusters with a separate arm-finding routine, and the duality fact (T2) on random sectors. For claim 3 it tests the dyadic inclusions exactly and a model of the recursion. For claim 4 it tests exactly that every site of each ball used lies in the domain, at $`n=256`$ and $`512`$. For claim 5 it runs the burnt frame end to end.

`src/rooted_cone_probe.cpp` with `runs/rooted_cone_probe.log` is an earlier simulation of one burnt cone arm. The crossing frequency given the arm did not grow for $`n`$ from 16 to 256. It is numerical support only.

## What it rests on

Published facts used as stated: Russo-Seymour-Welsh and Harris, quasi-multiplicativity of arm events, six-arm exponent above 2, one-arm bounds in cones (arXiv:2407.13652, Section 2.3), and the bound for early fires (Lemma 3.1 there). They are listed as (F1) to (F5) in `proof.md`.

## Closest earlier results and what is new

- van den Berg and Nolin, arXiv:2407.13652. Theorem 1.4 excludes infinite clusters at all times **without** regrowth. Theorem 1.3 treats regrowth in a finite hexagon. With regrowth the half-plane is stated there as a belief. Sections 4 to 6 of `proof.md` (early fires, second moment over cone sites, one burnt semicircuit per scale, independent scales) follow the proof of its Theorem 1.4 closely and are not claimed as new.
- van den Berg and Nolin, arXiv:2210.05642, Theorems 5.3 and 5.7, and Kiss, Manolescu and Sidoravicius, arXiv:1312.7004, Lemma 16 and Theorem 4. These treat regrowth away from a boundary.
- New: Proposition 4 at the real line, and with it Theorem 1 and Corollary 5.

## What stays open

A numerical value of $`\delta`$, times beyond $`\log2+\delta`$, and uniqueness in law of the process.
