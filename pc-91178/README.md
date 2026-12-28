# Two exit rates on a driven Markov ring: C(R) = B(R) for every R > 1

**Result.** Fix R > 1 and b = R^(-1/2). On a ring of n states with affinity 2π per circuit, half of the exit rates are 1 and half are R, in any order and with any split between the two directions. The best quality |Im λ|/(-Re λ) satisfies

    liminf over even n of 6(1 - Q_n(R)) / (2π/n)^2 = B(R),
    B(R) = 4(1+b^3)/(1+b)^3 for 1 < R <= 4,   B(R) = 16(1-b^2)/9 for R > 4.

So the equality asked about holds for every R > 1. Interlacing fast and slow states never beats two long runs at this order. There is no assumption on the ordering, on the number of interfaces, or on how small a directional rate may be.

**Idea.** The leading cost is an average of t^3 + 12 t z^2 over edge widths t and midpoints z. A telescoping potential z h(t), with h quadratic up to t = 1 and constant after that, turns the global problem into one inequality for a slow site and one for a fast site. Each holds for every pair of neighbouring widths and every scale θ. The terms linear in θ - 1 cancel when the two are added.

## Claims

1. C(R) = B(R) for every R > 1. This follows from claims 2 to 5 and the written proof.
2. The slow-site inequality of Proposition 2 holds for all widths and all admissible θ.
3. The fast-site inequality of Proposition 2 holds for all widths and all admissible θ.
4. The reduction and the final average give C(R) >= B(R) from claims 2 and 3. The program checks the algebraic identities exactly. The limits are proved in `proof.md` and are not machine checked.
5. C(R) <= B(R), by explicit cells of k slow and k fast sites that lift to exact generators. The program checks the identities of the cell exactly. The lift is proved in section 9 of `proof.md`, and the program tests it only in floating point. The rings used have sizes n = 2kl with k even, which is enough for a liminf.

## How to check

    python3 -I verify.py

It takes about 15 seconds on one core and needs numpy and sympy. It rebuilds each polynomial from the definition of the site function and replays the subdivision in `certificate.json` in integer arithmetic. It does not repeat the search for the subdivision. The polynomial steps done by hand in the proof are certified too (labels starting with H). The lines marked "numeric" are floating-point tests and are not part of the proof. The line on a four-state cell at R = 9 reproduces the proposers' test cell, which is not the best four-state cell. No claim uses it. The output is in `check_output.txt`.

- `proof.md`: the full proof.
- `certificate.json`: subdivision trees for the polynomial inequalities.
- `src/make_certificate.py`: the search that produced the trees.
- `src/independent_test.py`: numerical attack on the site inequalities and on random cells, with separate code. No violation beyond rounding (about 1e-15).
- `src/finite_search.py`: search over real generators at n = 12 to 80. The best two-run cost approaches B(R). These are best values found in a search.
- `runs/`: outputs of the two tests.

## Relation to earlier work

This work builds on the proposal (issue #10617) and its linked note by Zhang and Cui, which is the closest earlier result. It proves C <= B for all R, C = B for R <= 100/81, and optimality when the fraction of interfaces tends to zero. The lower bound for arbitrary orderings when R > 100/81 is new here. The reduction to widths and midpoints and the upper bound follow their note and are proved again in `proof.md`.
Kolchinsky, Ohga and Ito (arXiv 2605.15884, Theorem 1) give cost 1 when exit rates are not prescribed.

## What stays open

The statement is about the liminf, as in the question. Existence of the ordinary limit over all even n and explicit error terms at finite n are not claimed. At small n the best cost can lie below B(R).
