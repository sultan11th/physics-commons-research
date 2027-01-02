# Yes: the three-class majority rule protects one bit on the octahedral sphere for a time e^{n/50}

**Scope.** This is a full answer to part (a) of the problem. Part (b), the icosahedron, is not treated, so for the problem as a whole it is labelled a partial result. The problem says "An answer to either part counts."
On the state of the question it says: "We know no proof that it protects the bit on the sphere, and no rule for (b)." The first half of that sentence is what is settled here.

**Result.** Take the rule of part (a) on the octahedral sphere with 4n^2 + 2 vertices, started from 0 everywhere. Let p_0 = 10^-30 and c = 1/50. For all p <= p_0, all n >= 1, all noise sets with
P(A ⊂ E) <= p^|A|, all adversaries, all vertices and all t <= e^{cn}, the value 1 has probability at most 10^-9, which is below 1/4. This answers part (a) with explicit constants. By the symmetry of the majority rule the other bit is protected too.

**Method.** The method follows the covering argument of Gács for the flat torus (explanation trees on the covering plane). The new step is the branched cover. A walk around a vertex of degree four permutes the three linear functions of Toom's argument cyclically. So they become single valued on the 3-fold cover of the sphere branched at the six special vertices. There a special vertex has degree 12, and each of
its two voters lifts to three voters, one for each direction. This makes Toom's argument in the form of Berman, Simon and Gács valid at the special vertices too. It runs on the universal cover of this surface and produces a connected explanation with N noise events and at most 4(N - 1) edges.
An explanation with fewer than about n/18 edges lies over the neighbourhood of one special vertex, so its noise events project to the sphere at most 3 to 1. Longer explanations contain a part of about n/18 to n/6 edges with many noise events, which costs e^{-const n}.

## Claims

1. On the branched cover every vertex has degree 6 or 12, a regular vertex has voters in the three different directions, each voter of a special vertex lifts to all three directions, and the three functions are locally defined with sum 0. Proved in `proof.md`, Lemmas 1 and 2. `CLAIM 1` tests it for n = 1 to 12.
2. Every wrong value that is not noise has a connected explanation on the universal cover with N different noise events, N - 1 forks and at most 3(N - 1) arrows. Proved in `proof.md`, Lemmas 3 to 6. `CLAIM 2` builds the explanations of the proof on random histories for n = 1, 2, 3, 4, 6, 12 and tests every identity exactly.
3. Explanations with M edges and 2M < n/3 project at most 3 to 1, at most 2 · 96^M sets of noise events occur for one starting point, and large explanations can be cut into parts. Proved in `proof.md`, Lemmas 7 and 8. `CLAIM 3` tests the ingredients for small n and random trees.
4. The theorem holds with p_0 = 10^-30 and c = 1/50, with error probability at most 10^-9. The reduction to four inequalities is in `proof.md`, Section 5. `CLAIM 4` checks the inequalities with exact fractions.

For all n the theorem rests on the written proof. A PASS for claims 1 to 3 is a test in the stated finite range.

## Reproduce

`python3 -I verify.py` from inside this folder (standard library only, under one minute). The line `CONTROL` reports wrong inputs that must be rejected. `src/simulate.py` is a separate simulation (numpy) with results in `runs/simulate.log`. It is an illustration only.

## Closest earlier results, and what is new

- P. Gács, arXiv:2105.05968 (after Toom, Berman and Simon): the explanation tree and the bound on a flat torus, with a failure term exponentially small in its size. The proof here follows this scheme.
- J. Swart, R. Szabó, C. Toninelli, arXiv:2202.10999: Toom contours on any countable set (Theorem 26). The sum over contours is then bounded with linear functions on Z^d.
- FTQCLean, `SweepRule/Explanation.lean`, theorem `System.reg_cluster` (commit a0dbc0d3fdc68e1d83d11368295ddc992b387a0a): a formal version of the explanation lemma for any point set and any functions whose sum is at most 0. It takes the functions as given.
- New here: the functions for the sphere (branched cover, with the lifted voters at the special vertices), the descent from the cover to the sphere, and the theorem. We found no earlier proof for a sphere or for a lattice with a cone point.

## What stays open

Part (b), the icosahedron, is not treated. The value p_0 = 10^-30 is only what the simple count in the proof gives, and no attempt was made to improve it. It is far below what simulations suggest. The proposer reports single runs in which the bit survived 30,000 steps at noise rate 0.05 and was lost at rate 0.06. The problem sets no minimum for p_0. A proof with a realistic p_0 stays open.
