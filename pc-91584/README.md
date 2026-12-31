# Yes: the limit exists. $`\lim_{u\to0}\sqrt u\,a_d(u)=\frac{\gamma_d}{2}\sqrt{d/\kappa_d}\in(0,\infty)`$ for every $`d\ge5`$

This answers PC-91584 for every dimension $`d\ge5`$. It is Open problem 1 of arXiv 2612.01051 (Section 1.2), which asks: "In particular, does $`\lim_{u\downarrow 0}u^{1/2}\rho_{u}(e_{1})`$ exist and belong to $`(0,\infty)`$?" Here $`\rho_u(e_1)=a_d(u)`$.

The two constants belong to one simple random walk $`S`$ on $`\mathbb Z^d`$.

- $`\gamma_d=\lim E[D_N]/N`$, where $`D_N`$ is the graph distance from $`S_0`$ to $`S_N`$ in the graph traversed by the first $`N`$ steps.
- $`\kappa_d=\lim E[\mathrm{cap}\{S_0,\dots,S_N\}]/N`$, with $`\mathrm{cap}(K)=\sum_{x\in K}P_x(S_k\notin K\ \forall k\ge1)`$.

Both limits exist and lie in $`(0,1]`$ for $`d\ge5`$. The convergence is uniform over all unit directions: $`\sup_{|v|=1}|\sqrt u\,\rho_u(v)-\frac{\gamma_d}2\sqrt{d/\kappa_d}|\to0`$.

## Why this constant

A piece of $`n=1/(\kappa_du)`$ steps of a trajectory meets on average one other trajectory. At each contact two new arms start. In the time unit $`n`$ and the space unit $`\sqrt n`$ this is a branching Brownian motion with covariance $`tI/d`$, in which one particle is replaced by three at rate one. Its speed is $`2/\sqrt d`$. One time unit costs $`\gamma_dn`$ edges. This gives $`\gamma_dn/(\sqrt n\cdot2/\sqrt d)=\frac{\gamma_d}2\sqrt{d/(\kappa_du)}`$. The proof shows that no strategy beats this.

## Claims

1. **Limit.** For every $`d\ge5`$ the limit exists and equals $`\frac{\gamma_d}2\sqrt{d/\kappa_d}`$, uniformly over directions. Proved in `proof.md` (Propositions 10.1 and 18.1). `verify.py` tests the exponent and constant inequalities of the proof exactly for $`d=5,\dots,60`$.
2. **Constants.** $`\gamma_d,\kappa_d\in(0,1]`$. Proved in `proof.md` (Lemmas 2.1 and 3.1). `verify.py` computes exact upper bounds such as $`\gamma_5\le40981/50000`$ and compares two independent simulations of both constants, which agree within 4 combined standard errors for $`d=5,6,7`$. The short-walk estimate of $`\kappa_d`$ in the program uses a combination of capacities in which the leading finite-length term cancels in $`d=5`$.
3. **Short open paths.** In planar site percolation near density one there is, with probability at least $`1/2`$, an open path from $`(0,0)`$ to $`(L,0)`$ with at most $`(1+\eta)L`$ steps. Proved in `proof.md` (Lemma 6.1). `verify.py` tests the boundary fact on all 28197 *-connected sets of at most 7 sites and the path on random samples.
4. **Hitting mass of time blocks.** Proved in `proof.md` (Lemmas 5.1 and 11.2). `verify.py` tests the identity behind it exactly on random sets in $`\mathbb Z^5`$.
5. **Cost along block paths.** Proved in `proof.md` (Lemma 14.1). `verify.py` tests it on random paths in clouds of walks.
6. **Numerical illustration, not part of the proof.** In $`d=5`$ the simulated slopes times $`\sqrt u`$ are 1.248, 1.202, 1.185 and 1.155 at $`u=0.1,\ 0.05,\ 0.025,\ 0.0125`$ (standard errors 0.010 to 0.015). The predicted limit is about 1.13, from the walks of 64000 steps in `runs/walk5.log`. At the smallest $`u`$ the simulated value is still about 2.5 percent above it. So the data are consistent with the theorem, but they are not evidence for the exact constant. The estimated limits for $`d=6`$ and $`d=7`$ are about 1.23 and 1.33, from `runs/walk6.log` and `runs/walk7.log`. All these numbers are estimates, not bounds.

The full theorem rests on the written proof. A PASS line of the program covers only what the line says is tested.

## How to reproduce

`python3 -I verify.py` from inside this folder. It reads the simulation logs in `runs/`, so keep that folder next to it. It needs numpy and scipy, runs in under one minute on one core, and exits 0 only if all claims pass. The expected output is `check_output.txt`. The simulation programs are in `src/` and their raw output is in `runs/`. For example `g++ -O2 -o front5 src/front5.cpp` and `./front5 0.0125 36 240 101` (arguments: $`u`$, width, length, seed).

## Closest earlier results and what is new

- Y. Shmalo, "The low-intensity time constant of four-dimensional random interlacements", Zenodo 25394496 (December 2026), proves $`\sqrt u\,\rho_u(v)\to\gamma/\sqrt\kappa`$ in $`d=4`$, with logarithmically normalised constants. It makes no statement for $`d\ge5`$. The general strategy here (branching comparison, exploration, time blocks, tilt, two-ball coupling, induction over scales) follows that paper. All steps are stated and proved again for $`d\ge5`$, several in a different way. Section 19 of `proof.md` lists what is taken over and what is different.
- arXiv 2112.13390 proves $`c_\epsilon u^{-1/2+\epsilon}|x|\le\rho_u(x)\le Cu^{-1/2}|x|`$ for $`d\ge5`$ and names the limit as the conjectured behaviour.
- arXiv 2612.01051 proves that $`\rho_u(v)/\rho_u(e_1)\to1`$ uniformly for $`d\ge5`$ and leaves the scale open.
- Zenodo 25420146 proves regularity of $`\rho_u`$ in $`u`$ for $`d\ge5`$. It does not give the limit.
- arXiv 2510.14734 uses the same capacity constant for the percolation threshold of finitary interlacements. It does not treat distances.
- arXiv 2602.17076 treats the graph distance along the trace of one walk, sharply in $`d=4`$, and recalls that it grows linearly for $`d\ge5`$. It has no statement on interlacements at low intensity.

New here: the existence of the limit for every $`d\ge5`$, its value, the removal of the loss $`u^\epsilon`$ in the lower bound, and the uniform version.

## What is used and what stays open

Used without proof: the existence of $`\rho_u`$ and the connectedness of the graph (both given in the question), the entrance law of random interlacements, and textbook theorems listed in Section 19 of `proof.md`. No unproved assumption is used. For the question itself ($`v=e_1`$) only the existence of the limit $`a_d(u)`$ is needed. The uniform version also uses the continuous homogeneous extension of $`\rho_u`$ to $`\mathbb R^d`$, which is derived in Section 0 of `proof.md`.

The proof has not been refereed. The steps that carry the most weight, and where a second expert reading is most useful, are Lemma 9.1 (coupling with the residual Poisson process), Lemma 13.2, case B (contacts between blocks that are not neighbours) and Proposition 15.1 (tilted first moment).

Open: a rate of convergence, closed forms or rigorous numerical enclosures of $`\gamma_d`$ and $`\kappa_d`$, and dimension three.
