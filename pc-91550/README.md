# PC-91550: the rate law for K lighter masses at budget θ/L, and a finite support criterion at a fixed budget

**Status: partial result. The question as asked (total deficit 1/L, that is θ = 1) is not answered.** Two things are proved. First, a rate law for the same chain with total deficit θ/L, for every fixed θ ≥ 1/4. It shows that no single K serves all budgets, which is a different question. Second, at any fixed budget, including θ = 1, a fixed K exists if some optimum of the continuum problem has at most two bound states. Whether an optimum at θ = 1 has this property is not known.

## Result

Let C(m) and C_K(m) be the limits of L·B_L and L·B_{L,K} for the budget θ/L, with m = 4θ. The ideal value is 1/e. Put γ_K = 1 − 3^(1−K). For all m ≥ 1 and all K ≥ 1

    (1/289) m^(−γ_K)  ≤  1 − e·C_K(m)  ≤  160 m^(−γ_K)
    1/(214 m)         ≤  1 − e·C(m)    ≤  160/m

So one mass leaves a deficit of order 1, two masses m^(−2/3), three masses m^(−8/9), four masses m^(−26/27), and any number of masses m^(−1).

Consequences:

- If K masses reach the optimal leading fraction at budget θ/L, then 3^(K−1) ≥ ln(4θ)/10.75. No fixed K works for all budgets θ/L. In numbers this excludes K = 1 for θ ≥ 11,658, K = 2 for θ ≥ 2.6·10^13 and K = 3 for θ ≥ 2.7·10^41. These budgets are very far from θ = 1, where the proposers already excluded K = 1.
- About log₃ ln(4θ) + 2 masses reach the optimal order.
- With the finite support theorem of public issue #15916, the least sufficient K is finite for a set of budgets of positive measure beyond every θ₀, and it tends to infinity with θ.

**At a fixed budget, for example θ = 1.** Let a maximizer of the continuum problem have bound states with decay rates k_n and values ψ_n(−1) at the source. Put S = Σ(1 − 2k_n)ψ_n(−1)². Always S ≥ 0.

- Theorem C: a maximizer with at most two bound states has finite support. So a fixed K exists as soon as one maximizer has at most two bound states. The case S > 0 is due to issue #15916. The case S = 0 is new. `proof.md` proves both cases, so this statement does not depend on #15916.
- Given the full theorem of #15916, which also covers infinitely many bound states: if no fixed K works, then every maximizer has S = 0 and at least three (possibly infinitely many) bound states.

The best design found at θ = 1 has two bound states. It is not proved to be a maximizer.

## Claims

1. The numerical constants in the proof of the lower bound and the upper bound are correct (interval arithmetic).
2. Every inequality of the lower bound proof holds on 1200 random designs (floating point test, the proof is in `proof.md`).
3. The explicit designs of the upper bound respect the budget and reach the stated deficit on a grid of 40 pairs (K, m) (interval arithmetic). With the lower bound they give C_1 < C_2 at m = 10^7, C_2 < C_3 at m = 10^21 and C_3 < C_4 at m = 10^63.
4. C(4) ≥ 0.251827, C(12) ≥ 0.305940, C(16) ≥ 0.317641 and C(40) ≥ 0.344094, by explicit designs (interval arithmetic).
5. The lattice values L·F_L converge to the continuum value for a design at θ = 1 and one at θ = 4, and agree with it on 10 random designs with θ between 0.5 and 5 (floating point test of Lemma 0).
6. The identities behind Theorem C, and the second variation estimate used for S > 0, hold on 12 random designs (floating point test with 30 digits).

Theorem A for all K and m and Theorem C are proved in `proof.md`. The program does not replace these proofs.

## Reproduce

`python3 -I verify.py` in this folder (Python 3.12, numpy, mpmath, under a minute). The output is in `check_output.txt`. `src/best_designs.py` is the search behind the table in section 8 of `proof.md` (its entries are truncated, so they are lower bounds for the values found). It also needs scipy, and its output is `runs/best_designs.txt`.

## Closest earlier results

- Zhang and Cui (proposers' note to issue #15677): the continuum limit for θ = 1, C_1 = 1/(2e) < C_2 ≤ C ≤ 257/(258e), and C_K ↑ C. We use their reduction and their test vector. New here: the size of the gap for every K and every budget.
- Soga (issue #15916, posted 2026-12-31 10:14 UTC, during this work): a maximizer with positive dilation derivative has finite support, and an exponential comparison between budgets. That result concerns finite attainment. It gives no bound on the number of masses and leaves the case of zero derivative open. Theorem C treats that case for at most two bound states. We use the full theorem only where it is named. For S > 0 and finitely many bound states we repeat a proof for completeness and claim no novelty for it.
- Karabash (arXiv:1308.1943, Theorem 5.2): optimal measures of bounded mass for resonances of a Krein string are finite sums of point masses. The functional is different and no rates are given.

## What stays open

The question itself: whether a fixed K suffices at θ = 1. By our results the open scenario is that every maximizer has three or more bound states, and given #15916 also S = 0. The degree count in the proof of Theorem C stops at two states. The constants 1/289 and 160 are not sharp, so the theorem decides nothing for θ of order one. In a numerical search at θ = 0.75, 1, 2.5, 3, 4, 10 and 20 a third mass gave no gain up to θ = 2.5 and a gain from θ = 3 on. By issue #15916 a proof of C(3) ≤ 0.2425 would give a positive answer at θ = 1. The best value found for C(3) is 0.2353.
