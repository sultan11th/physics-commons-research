# Condensation of 3D hard-core lattice bosons at every filling and low temperature

**Result.** For the hard-core Bose gas with nearest-neighbour hopping on the periodic cubic lattice (the spin-1/2 XY model in a longitudinal field), for every $\mu\in(-6,6)$ and every $\beta\ge 6000/(6-|\mu|)^2$ (including the ground state),

$$\liminf_{L\to\infty} n_0(L,\beta,\mu)\ \ge\ \frac{6-|\mu|}{1250}>0 .$$

The bound is uniform in $\beta$ and in $\mu$ on compact subsets of $(-6,6)$, and it holds along odd and even $L$. This is the whole Task, with explicit $\beta_0(\mu)$ and $c(\mu)$. It contains all four milestones. A density form: if $\nu=\min(\rho,1-\rho)$ stays away from 0 and $\beta\nu^2\ge10$, then $\liminf(n_0-\nu/50)\ge0$. At half filling this covers $\beta\ge40$.

The full proof is in `proof.md`. It is self-contained. One finite-dimensional inequality in two parameters is proved with a certificate (`certificate.json`) and outward-rounded arithmetic.

## Idea
The plan follows Misaki's proof for ground states in two dimensions (Hexagon 2612.04243v2): folding, opposite phases, an infrared bound in momentum space, sum rules, a trial state, and a scalar inequality closed with computer help. The steps for positive temperature and three dimensions are new.

1. Two copies of the system, written in a folded basis, have a hopping term that splits into two channels with nonnegative entries, for every $\mu$ (Misaki). Opposite phases on the channels cannot raise the partition function. This gives an infrared bound for the Gibbs state without reflection positivity.
2. Log-convexity in imaginary time turns it into a bound on the momentum distribution at positive temperature.
3. Sum rules, a two-copy correlation bound and a product trial state remove $\mu$ from the inequality. Only the density and one more parameter remain.
4. In three dimensions the remaining inequality forces a condensate at every density. Small density is done by hand, density between 1/200 and 1/2 by the certificate.

## Claims
1. Folding identities and entrywise signs (Lemmas 1 and 5). Proved, and checked exactly.
2. Thermal infrared bound and its occupation form (Lemmas 2 and 3). Proved, and tested on 48 small Gibbs states by exact diagonalization, on dilute states of the 3 by 3 by 3 torus, and by a direct comparison of the twisted and untwisted traces for two copies of small rings.
3. Sum rules, correlation bound, trial-state bound and the main finite-volume inequality (Lemmas 4 to 7). Proved, and tested on the same states with random multipliers.
4. Limiting inequality for $\rho\le1/200$ (Lemma 8). Proved, constants checked in exact arithmetic.
5. Limiting inequality for $1/200\le\rho\le1/2$ (Lemma 9). Proved by the certificate, 83 cells.
6. Conclusion with $\beta_0=6000/(6-|\mu|)^2$ and $c=(6-|\mu|)/1250$ (Theorems 1 and 2). Proved, constants checked exactly.

## Reproduce
`python3 -I verify.py` from inside this folder (numpy and mpmath, about 25 seconds, exit code 0 only if everything passes). It includes six negative controls. Printed bounds are rounded outward. The checker does not run the search, imports nothing from it, and bounds the supremum in a different way. `src/make_certificate.py` and `src/enclose.py` are the search. `src/refine_certificate.py` then refined the momentum grid of the 11 tightest cells. The smallest certified value of $(1-F/\rho)/\Theta$ is above 0.0235, and 0.02 is needed. `src/crosscheck.py` is a floating-point test at random points with a brute-force supremum.

The 48 states in claims 2 and 3 are on one- and two-dimensional tori, with the dimension as a parameter in the formulas. The smallest three-dimensional torus has 27 sites, and its full space is too large to diagonalize. There the test uses all sectors with at most 3 particles, at five dilute states where the 3-particle sector has weight below 1e-6. Lemmas 2 to 5 and the form of Lemma 7 with $M$ itself are tested in this way. The infrared bound reaches the fraction 0.926 of its upper limit in three dimensions. Dense three-dimensional states are covered by the proof only.

## Advice for a reader
The proof has not been read by an independent expert. The steps to read first are Lemma 2 (trace comparison and the constant $G/2$) and Lemma 3 (log-convexity). Both are short and use no numerical input.

## Closest earlier results
- Dyson, Lieb and Simon 1978: positive temperature, half filling only, by reflection positivity. The paper is closed access and was not opened. Its scope is taken from Fernandez, Froehlich and Ueltschi (arXiv math-ph/0509060, Section 1).
- Misaki, Hexagon 2612.04243v2 (unrefereed): ground states on the square lattice at every filling. Source of the folding method, of the zero-temperature forms of Lemmas 2 and 3, and of the overall plan. No positive temperature and no three-dimensional statement.
- D'Ambrosio, Hexagon 2612.05908v2 (unrefereed): the same trace comparison for Gibbs states, with its second variation in Duhamel form, used to deduce superfluidity from condensation. Condensation is a hypothesis there.
- Goel, Zenodo 25550277 (unrefereed): three dimensions, low temperature, only near saturation (small unspecified range of $6-|\mu|$).
- Mishra and Senthilkumar, Zenodo 25267560 (unrefereed, record description only): hard-core bosons on the cubic lattice at small fixed density, ground state and low temperature.
- Sankovich, arXiv 1806.01241: positive temperature by an infrared bound without reflection positivity, for weak repulsion and small chemical potential. No hard core.
- Aizenman, Lieb, Seiringer, Solovej and Yngvason, arXiv cond-mat/0403240: hard core at half filling with a staggered potential.
- Ginibre 1970 (not opened) and Benassi, Lees and Ueltschi, arXiv 1510.03215, Section 3: positivity in the doubled system and correlation inequalities for the quantum XY model. This is the origin of the two-copy positivity in Lemmas 1 and 5. No infrared bound and no long-range order.

New here: condensation at positive temperature in three dimensions at every filling, with explicit constants. The new steps are log-convexity in imaginary time (Lemma 3), the elimination of $\mu$ (Lemma 6), the thermal splitting (Lemma 7) and the three-dimensional estimates (Lemmas 8 to 10).

## What stays open
Nothing in the stated Task. The constants are far from optimal, no explicit minimal $L$ is given, and the critical temperature is not determined.
