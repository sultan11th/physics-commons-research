# The two biased trine families: one is always Bell local, the other is not

**Question.** Alice has three binary qubit measurements with positive effects [(1+b_k) I + eta n_k.s]/2, with coplanar n_k at 120 degrees and either b_k = b (family 1) or b_k = (-1)^k b (family 2).
Every pair is jointly measurable, the triple is not. Can such a set give a bipartite Bell violation?

**Answer.** Yes for family 2, never for family 1.

- *Family 1.* Whenever all pairs are jointly measurable, the correlations are local for every shared state and all POVMs of Bob. The proof is analytic, with an explicit distribution over Alice's deterministic strategies.
- *Family 2.* At b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3 all pairs are jointly measurable, and a two-qubit pure state with four binary measurements of Bob violates the known inequality I^2_3422 by
  [(2 - sqrt3)(2 sqrt6 + sqrt15) + 5 sqrt3 - 11]/6 > 0.00178. A violation implies that the triple is not jointly measurable.

## Claims

1. Three kinds of conditions on one distribution q over Alice's strategies suffice for locality with any POVMs of Bob. (Known from arXiv:2612.17107, derived again here with an exact enumeration of the 74 cones.)
2. Every pairwise jointly measurable member of family 1 is local.
3. The member of family 2 at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3 is pairwise jointly measurable and violates I^2_3422. The check is exact over Q(sqrt3).
4. The same holds for (b, eta) = (9/20, 1093/2000), (23/50, 539/1000) and (58/125, 5359/10000), where |b| + eta < 1.
5. For every b in [0.43, 0.469], family 2 has violating members in the regime, up to the pair boundary. They contain an open set of (b, eta).

Full proofs are in `proof.md`. `verify.py` checks the enumeration, the identities, the exact certificates and the interval bounds. It also tests Theorem A on random states and measurements with linear programs.

## Reproduce

    cd out
    python3 -I verify.py

It needs numpy, scipy, sympy and mpmath, and takes under one minute. The output is in `check_output.txt`. The scan behind the numerical observation is `src/window_scan.py`, with output `runs/window_scan.log`.

## What is new and what is not

- The inequality is not new (Collins and Gisin 2004, quant-ph/0306129, Appendix A, I^2_3422, numbered Eq. 46 in the arXiv HTML text). That it can detect pairwise jointly measurable qubit triples which I3322 misses is not new either (arXiv:1406.6976, Table 1, other measurements, numerical).
- The corner member of family 2 also lies in the third family of arXiv:2008.10100 (diagonal alpha = beta of Eq. 34, up to labels). A triple on another line of that family (beta = 3 alpha/5) was known to violate I^2_3422 numerically (arXiv:1406.6976, Appendix B, parameter above 0.8999).
- That I3322 shows no violation for family 2 in the regime is a numerical statement of arXiv:2008.10100. It is not proved here and nothing here depends on it.
- The locality conditions are those of arXiv:2612.17107, which treats three noisy Pauli measurements.
- New: the answer for both biased trine families, which arXiv:2008.10100 leaves open. Before, locality of a trine with Bob unrestricted was published for b = 0, eta = 0.67 (arXiv:1705.10069). Here it holds for all |b| and up to the pair boundary, for example up to sqrt3 - 1 = 0.7320... at b = 0.

## What stays open

Nothing in the question as stated. The exact extent of the violating window of family 2 is not determined. For states with Bloch vector along n_2 and this one inequality, the violation on the pair boundary runs numerically from b = 0.4276 to b = 0.4698 (rounded). This is an observation, not a claim.
