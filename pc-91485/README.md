# The first correction to the fastest exact transfer time converges

**Question.** A chain has sites 0 to n and controls |u_j(t)| <= 1 on each bond. T_n is the least time for exact transfer from site 0 to site n. Does (T_n - n/2)/n^{1/3} converge?

**Answer. Yes.** The limit exists for the full sequence and all measurable controls. It equals L*/2, where L* is the least value of an explicit variational problem for probability measures on the line. The complete proof is in `proof.md`.

**The variational problem.** Mass must move from the half line y <= 0 at time s = 0 to the half line y >= -L at time s = 1/2. For every smoothing of the path by a sech^2 kernel, the smoothed density rho and its mass G to the right of y must satisfy dG/ds <= rho''/3 - (rho')^2/(4 rho), in integrated form. L* is the least L for which such a path exists. We do not evaluate L*.

## Claims

1. (Theorem 1, written proof) lim (T_n - n/2)/n^{1/3} exists, is finite and positive, and equals L*/2. The least value L* is attained.
2. (Theorem 2, written proof) The limit is the same for controls restricted to 0 <= u_j <= 1. It is also the double limit for transfer with error eps when first n tends to infinity and then eps tends to 0. The second statement needs that the limit is positive. This is proved here (Lemma 8'), so it does not depend on the lower bound 0.31 of Zhang and Cui, which is not peer reviewed.
3. (Lemma 9) An explicit self-similar packet with compact support satisfies the limiting current inequality with strict slack, and its tail is optimal up to a power.
4. (Lemmas 3, 4, 5, 10) Facts on the lattice: point transfers in time N/2 + 11(N^{1/3}+1), free exchange of a state for one further to the left, the coarse graining inequality, and the current bound near the ends of a packet.
5. (Lemma 14 and inequality (6.2)) The packet emitted from the source dominates the state of the middle phase, and a second, exponentially small packet dominates the tail where it is cut.
6. (Corollary 11 and Proposition 13) The packet and the truncated path respect the bond limits on a fine lattice.

Claims 1 and 2 rest on the written proof. The program cannot test a limit. It reports them as PROOF ONLY, or as FAIL if one of the tested ingredients fails. For claims 3 to 6 it tests samples, except for the edge polynomial, which is checked in exact arithmetic. These claims are also proved in `proof.md`.

## Idea of the proof

* Lower bound: transfers of near-optimal length, rescaled, have a limit path by compactness, and the limit path is admissible in the variational problem.
* Upper bound: take any admissible path. Its smoothed version has tails everywhere, but an exact transfer must start and end with compact support. The first and last short pieces of the path are discarded and replaced by the explicit packet. This works because replacing a state by one that is further to the left costs no time in the moving frame at this order. In the middle, each tail is cut at a front moving with the group speed of the tail, on top of the second packet.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about half a minute on one core). The output is in `check_output.txt`. The program contains four negative controls.

`src/random_lemma10.py` is a separate random test of Lemma 10(b) and 10(c), with its output in `runs/random_lemma10.txt`. `src/coarse_large_lambda.py` is a separate random test of Lemma 5 for lambda up to 12, also with eta > 2/lambda, with its output in `runs/coarse_large_lambda.txt`.

An end-to-end numerical run of the construction is out of reach, because Lemma 14 and inequality (6.2) need very large lambda. A reader who wants to check the new part first should start with Proposition 13 (at the right cut) and Lemma 14, case (4).

## What was known and what is new

The closest earlier result is X. Zhang and Z. Cui, "Shaping a wave at the speed limit". They proved 0.31 <= liminf <= limsup < C_0 = (3/4)(4 pi^2/3)^{1/3} < 1.771 and stated the existence of the limit as open. The current form of the problem, the collection of the tails at the ends (an idea of Haselgrove), the strip protocol, and a cell lemma for smooth packets are theirs. New here are the existence of the limit, the formula L*/2, the compactness argument, the truncation, the explicit packet, and Theorem 2. A related law d/2 + Theta(d^{1/3}) for a sensing task with an operator norm limit (repository andrew-scorchsoft/physics, SENSOR.md) treats a different constraint and leaves convergence open.

The question is new. It was posed by Zhang and Cui together with their bounds, in a repository commit of 2026-12-30. We found no older source that states it, so its open status rests on their note and on our own literature search.

## What stays open

The value of L*, a rate of convergence, and the shape of the minimizers. The best proved bounds on the limit are still 0.31 <= limit < 1.771.
