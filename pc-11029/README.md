# Yes: a smooth vacuum spacetime whose spike makes infinitely many transitions toward a spacelike singularity

**Answer.** Yes. For every periodic orbit of the BKL map there is a smooth vacuum metric on (time) x R^3 with at least one spacelike Killing field, given by a closed formula in terms of a Bianchi VIII
seed, and a fixed comoving surface S such that every timeline in a nonempty relatively open part S° of S makes infinitely many spike transitions, while every nearby timeline off S makes only
finitely many of them and otherwise follows the ordinary BKL epochs. The singular boundary is spacelike and the curvature is unbounded on every timeline.

**Construction.** Take a Bianchi VIII vacuum solution that follows a periodic Kasner cycle. Let lambda be the norm and omega the twist potential of a right-invariant Killing field.
Invert the Ernst potential, lambda + i omega -> 1/(lambda + i omega). In the variables V_i = -(log a_j a_k)' the potential is omega = nu_1^2 V_1 + nu_2^2 V_2 - nu_3^2 V_3.
In a Kasner epoch with exponents p it vanishes to leading order on the surface nu_1^2(1-p_1) + nu_2^2(1-p_2) = nu_3^2(1-p_3). This surface is the same each time the cycle returns to p.

**When the transitions happen.** The spike is transient and recurring. The labelled Kasner states repeat with a least period P >= 3, and the centre makes one spike transition per period, in the epochs n = j, j+P, j+2P, ...
Between two spike transitions it makes P-2 ordinary bounces together with its neighbours. For the cycle u = 1+sqrt2, sqrt2 the period is P = 4.

## Claims

1. **Seed** (Theorem 1). For every periodic orbit of the BKL map there is a type VIII vacuum solution that follows it with |V/Lambda - v(n)| <= C (y_max/Lambda)^2 in every epoch n,
   where v(n)_i = 1 - p(n)_i and y_i = a_i^2.
2. **Image** (Proposition 2, Lemma 4.2). The inverted metric is a smooth vacuum metric on (tau_0, infinity) x R^3, with a closed formula for the second fundamental form of its slices.
3. **Spike** (Theorem 3). At the fixed centre, in every returning epoch n of one class, the Kasner exponents stay p(n-1) through bounce n and then go directly to p(n+1), at a time when the
   neighbours sit quietly in p(n). This happens infinitely often at the same points. A neighbour takes part only finitely often.
4. **Gradients** (Theorem 4). The scale-free slice gradient G of the invariant K_2 = (1/2) eps^{abcd} R_{abef} R_{cd}^{ef} tends to 0 on neighbouring timelines. At the centre it returns to a
   fixed positive value in every transition. Each transition converges, after rescaling, to one explicit exact spike metric. The width of the region in transition tends to 0. The spacetime is not locally spatially homogeneous near the singularity.
5. **Singularity** (Theorem 5). The limit is at finite proper time, light cones shrink to points, distinct timelines decouple, and the Kretschmann scalar is unbounded on every timeline.

All five are proved in `proof.md` for all epochs. The program checks the identities behind them in exact arithmetic, and it shows the statements in a high precision run of finitely many epochs.
A PASS of claims 1, 3, 4, 5 means exactly this. It is not a proof of the statements about infinitely many epochs.

## Reproduce

`python3 -I verify.py` (needs sympy, about 2 minutes on one core). The output is in `check_output.txt`. It contains negative controls: a broken constraint, a point on the wrong surface, and a shifted potential.
Numbers from the run for the cycle u = 1+sqrt2, sqrt2: the constant in claim 1 is below 2 in six epochs, down to y_max/Lambda below 10^-76. At the centre G agrees with the closed formula G_* of Lemma 6.3 to better than 10^-9
in epochs 3 and 5, where the neighbour has G below 10^-15.
`src/two_visits.py` follows one and the same point of S through its two returning epochs 1 and 5 (about 5 minutes, result in `runs/two_visits.txt`). It makes the spike transition in both. G at the centre agrees with G_*
to better than 10^-3 in epoch 1, where the walls are still high, and to better than 10^-12 in epoch 5. In epoch 1 the walls are too high for the test of the neighbour (0 states), in epoch 5 the neighbour is in p(5) to better than 10^-6.
`src/independent.py` is a second test that shares no code with `verify.py`. It uses random type VIII seeds, explicit SL(2,R) matrices and finite differences. In every tested case the exponents at the centre
at the two bounces of the chosen epoch are those of the epoch before and of the epoch after (`runs/independent.txt`).
`src/check_q.py` recomputes Lemma 6.3 from the coordinate metric (6.1) with separate code, in exact arithmetic at 7 rational parameter choices (`runs/check_q.txt`).
`src/other_cycles.py` repeats the test for the golden cycle and for the cycle of 1+sqrt3, with results in `runs/`.

## What was known

- The question is posed in arXiv:1710.02105 (Section 5.2: "are there spikes that undergo infinitely many recurring spike transitions?") and arXiv:1807.08628 (Section 3.8), and goes back to gr-qc/0402051.
- **Closest earlier result:** Berger and Moncrief, gr-qc/0001083. They apply the same transformation to Bianchi IX (Mixmaster) seeds and obtain inhomogeneous vacuum metrics that oscillate forever. They do not discuss spikes, and
  they say that the new solution "bounces only when the seed solution does so". Their sentence is correct for their type IX solutions. For the type VIII image it is also correct at late times at the points near S° that are not on S. It fails on S°, where the centre changes its exponents
  while the seed is quiet. With this potential there is no such surface in type IX.
- Inversion as a source of spikes is known: Rendall and Weaver (gr-qc/0103102) for Gowdy metrics, Lim (arXiv:0710.0628, arXiv:1507.02754) for Bianchi II and Kasner seeds. These spikes have finitely many transitions.
  Rendall and Weaver distinguish false spikes (an effect of the parametrization) from true spikes (seen in curvature invariants). The inversion they use produces false spikes in Gowdy metrics. The inversion here acts on the Ernst potential with the twist,
  and the spike is a true one, because the invariant K_2 has a non-zero scale-free gradient at the centre in every late transition (Theorem 4).
- Infinite chains of spike transitions were known as formal concatenations with numerical support (arXiv:1206.0932, arXiv:0904.1546).
- Homogeneous seeds that follow periodic Kasner cycles were constructed in arXiv:1004.1989. The proof here is independent and gives the quadratic bound that is needed.

New: the zero surface in type VIII, the proof that omega stays far below lambda on it in every returning epoch, and so, to our knowledge, the first proved infinitely recurring spike.
The search behind this statement is recorded in `log.md` and `sources.md`.

## What stays open

The spacetime is constructed with one spatial Killing field. It is not proved that there is no second one. What is proved is that it is not locally spatially homogeneous (Theorem 4(d)). Recurring spikes with two commuting spatial Killing fields (the G2 class), and stability or genericity of recurring spikes, are not treated. The seed is special (positive codimension in type VIII).
