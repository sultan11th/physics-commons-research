# Missed boundary events: a uniform bound beyond outer-face planar graphs

Partial result on Flammant's conjecture (Conjecture 2.2 of arXiv:2609.03492). The conjecture for all finite graphs stays open.

Let psi(eps) be the solution d of d+(1-d)log(1-d)=eps, so psi(eps) <= sqrt(2 eps). Let delta be the conditional probability that every boundary vertex reached from o misses its event.

**Main result.** Let Z be a set of k non-boundary vertices that meets every path from o to B. For z in Z let K_z be the part of G that z reaches without using B or the rest of Z. Suppose that K_z, with one new vertex joined to z and to all neighbours of B in K_z, is planar for each z. Then delta <= k psi(eps) <= k sqrt(2 eps), for all increasing events of probability at least 1-eps. The rest of the graph is arbitrary.

## Claims

1. Weighted planar bound (Theorem A). For one planar exit region the sharp bound psi(eps) stays true after weighting by any increasing function g >= 0 of the whole configuration, in particular after conditioning on any increasing event.
2. Theorem B, stated above, in the sharper form delta <= psi(eps) E[N | H], where N <= k counts the vertices of Z that are joined to o and reach B in their own region. For k=1 and Z={o} the bound follows from Badalov's theorem (see below), and his trees show that psi(eps) is then the exact supremum. The new content is k >= 2.
3. Planar graphs with o anywhere and B on faces F_1,...,F_m: delta <= (k_1+...+k_m) psi(eps), where k_i is the number of vertices on a curve from o to F_i that avoids edges and the vertices of B on F_i. For two faces at bounded distance this gives a uniform bound. Shmalo's Open problem 2 (two faces, no distance condition) stays open.
4. A sufficient criterion without planarity (Theorem C). If an exploration from o admits a "monotone weight", then delta <= psi(eps).
5. The criterion holds, with an exact rational certificate, for the K4 core at p=1/2 with one boundary edge at each of the three other vertices. The augmented graph is K5, so claim 1 does not apply to it with Z={o}.

Proofs are in `proof.md`. Claims 1 to 4 are proved there. The program tests them exactly on finite examples. Claim 5 is proved by Theorem C and the certificate, which the program checks without rerunning the search.

## Reproduce

`python3 -I verify.py` (standard library, about 6 seconds, output in `check_output.txt`). It includes three negative controls.

The small examples for k >= 2 stay far below the bound (rho(delta)/eps at most 0.27, where rho(d)=d+(1-d)log(1-d)), so they test correctness and not sharpness. The constant for k=1 is stressed on Badalov's binary trees, where the ratio reaches 0.799 at depth 9.

The certificate `k4_certificate.json` was found by `src/find_k4_certificate.py OUTPUT.json` (numpy and scipy). `src/criterion_random.py` and `src/criterion_pendant.py` run the floating point experiments summarised in `runs/criterion_feasibility.txt`. Their first argument is the path of `src`, then the seed, the sizes, the edge density and (first script only) the time in seconds.

## What stays open

- The conjecture for all finite graphs. Theorem B is only useful while k psi(eps) < 1, so for bounded k. It says nothing about large boxes of Z^d with d >= 3, which motivate the conjecture.
- Whether the factor k is needed.
- Whether every finite graph has a monotone weight. This would prove the conjecture with the sharp function psi. In about 24,850 random small graphs a floating point linear program always found one. This is evidence, not proof.

## Closest earlier results

- Badalov (Figshare 35203975, Theorem 1): exact value psi(eps) when G is planar with o and B on the outer face. The upper bound for k=1 with Z={o} is a short consequence of Badalov's theorem. His events only need an increasing conditional probability, so the edges outside the exit region can be treated as extra randomness on the planar graph K^# with leaves. So arbitrary connections among and behind B are not claimed as new. New are the weighted bound (needed because the event that o is joined to z depends on edges inside K_z), the case k >= 2, the bound for several faces, and the criterion with its certificate. The tools are known ones: Flammant's search, Badalov's thresholds, the Harris inequality and a union bound.
- Flammant (arXiv:2609.03492, Theorem 2.3): 2 sqrt(eps) in the same planar setting.
- Shmalo (Zenodo 25481735) and public issue #5228: arbitrary graphs, but with short open connections. The bounds here have no condition on path length.
