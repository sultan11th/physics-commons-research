# Uniform gap below 1/2 for the radical-pair contrast: yes, with an explicit bound

**Answer.** Yes. For every number N of nuclear spins, every rate k > 0 and all real 3x3 matrices B_j with h = sum_j tr(B_j B_j^T) > 0,

    1/2 - Delta >= h / (400 (1+h)^2).

So on every band 0 < l <= h <= u one may take eta(l,u) = min( l/(1+l)^2, u/(1+u)^2 ) / 400.

## Claims

1. Lower bound for each yield: Phi(n) >= 1/4 + 1/(4(1+h)) + k^2/(2(k^2+h)). (Known from the proposers' note, proved again.)
2. A hybrid test operator bounds the loss 1 - Phi(n) from below. It joins the sign of the dominant nuclear field component to a multiple of the transverse field. Its cost has an exact formula and simple bounds that do not depend on N.
3. For a normalised sign sum with weights a_j, R = (E|sum a_j eps_j|)^2 >= 1/2 + (1-2r)/36 when r = sum a_j^4 <= 1/2. (Known ingredient, not a contribution. It follows with 1/16 from Lemma 1, eq. (6) of arXiv:2610.07526. A direct proof is included.)
4. The moment test and the hybrid test together cover all couplings, with a margin that depends on h only.
5. The theorem above, for all N, k and B_j.

All five are proved in `proof.md`. `verify.py` checks the operator identities exactly on integer models, proves the polynomial inequalities of the cover in rational arithmetic, tests the remaining bounds in floating point, and runs seven negative controls. The true contrast in random models stays far below 1/2, so it does not test the constant 400. A separate test evaluates the gap that the proof certifies on 15000 tensor sets. It is at least 0.06 h/(1+h)^2 there, against the claimed 0.0025 h/(1+h)^2. For all N the result and its constant rest on the written proof.

## Reproduce

    python3 -I verify.py

It needs numpy, takes about half a minute, and exits 0 only if every claim passes. The output is in `check_output.txt`. A separate random test with full matrices is `src/operator_test.py`, with logs in `runs/`.

## Closest earlier result and what is new

The closest earlier result is the unreviewed note of X. Zhang and Z. Cui (the proposers), https://github.com/DelicateNorman/radical-pair-ceiling. It proves Delta < 0.53249 for all N. It proves the uniform gap only for N <= 3, for tensors of rank at most one, for u < 1, and when all single couplings tend to zero. The lower bound of claim 1, the variational bound, the moment test and the plain sign test are from that note.

New here: the hybrid test and its cost bounds, the cover of all remaining couplings (any N, any rank, any size of single couplings), and the explicit gap.

Stability of Szarek's inequality is not new. See X. Fang and T. Wang, arXiv:2608.27908, and arXiv:2610.07526, whose Theorem 1 has the best slope and whose Lemma 1, eq. (6) implies claim 3.

## What stays open

The constant 400 and the order h/(1+h)^2 are not claimed to be best. It is not decided if the gap stays positive as h tends to infinity. As h tends to 0 the gap must vanish (known one-nucleus example). A second coupled electron, exchange or dipolar terms, unequal rates and relaxation are outside the model.
