# Balancing conditions for biaxial near-horizon geometries of 5D minimal supergravity

**Answer.** Fix the rod vectors `a_+`, `a_-` and put `J_+ = a_+.J`, `J_- = a_-.J`, `p = det(a_+,a_-)`. Both axis limits equal 1 in the same solution if and only if

    |F| = pi^2     (with A_H = 8 pi^2),    that is   A_H = 8 pi sqrt|F|   in general units,

together with the translation of `artanh(x)` that makes the limit at `x = 1` equal to 1. This translation does not change the charges. Here

| horizon | F |
|---|---|
| `S^3` | `J_1 J_2 + 4 Q^3/(3 sqrt3 pi)` |
| `L(p,q)`, `a_+ = (1,0)`, `a_- = (q,p)` | `J_1 (q J_1 + p J_2) + 4 p Q^3/(3 sqrt3 pi)` |
| ring, `a_+ = a_- = (1,0)`, charges in the gauge `psi^1(-1) = 0`, `psi^2(1) = 0` | `J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3)` |

The charges are those of arXiv:1812.08285, (3.42) to (3.44), in the gauge `a_+.psi(1) = 0`, `a_-.psi(-1) = 0` for `S^3` and `L(p,q)`, and `psi^1(-1) = 0`, `psi^2(1) = 0` for the ring.
For a ring with `D != 0` the charges `Q`, `J_i` change with the gauge, and the posing paper fixes none, so the gauge is part of the condition.
Formula (1) in `proof.md` covers every gauge and all rod vectors at once. The condition `|F| = pi^2` alone gives product 1 of the two limits. The translation is needed to make each of them 1.

## Claims

1. Every solution, with or without conical defects, satisfies `L_+ L_- = (pi^2/F)^2`.
2. For given charges both limits are 1 in the same solution if and only if `|F| = pi^2`, after the translation above. The geometry is then smooth at both poles. In general units `A_H = 8 pi sqrt|F|`.
3. Solutions exist if and only if `F != 0`, and all of them are given by one explicit formula, rational in `x`. So the existence statement in Theorem 2.1 of arXiv:1812.08285 needs the hypothesis `F != 0`.
   A solution means here: the reduced field equations hold on `(-1,1)`, the potentials are finite at both poles, and the metric on the torus has a finite limit of rank one there with the prescribed kernel.
   Example without solution: `S^3` with `Q = 0`, `J_1 = 0`.
4. The explicit solutions satisfy the full 5D field equations, and the constants are `b^i = 2 d log|F|/dzeta^i(1)`, `a = 2 d log|F|/dchi(1)`.
5. One formula for F, invariant under constant shifts of the gauge potential, covers all rod vectors.
6. Smooth horizons form exactly five-parameter families in each topology. They are labelled by the charges with `F != 0` and by the moduli `(psi^2(1), lam_22(1))` for `S^3` and `L(p,q)`, or `lam_22(1)` for the ring.

## Reproduce

    python3 -I verify.py

It needs sympy and mpmath, takes about two and a half minutes on one core (`python3 -I verify.py 12` uses 12 processes for one part, with the same output), and prints one line `CLAIM n: PASS` per claim. The output of a run is in `check_output.txt`. The proof is in `proof.md`.
The program checks the finite algebra of the proof exactly, evaluates both limits exactly on 38 rational solutions, and inserts 34 of them into the 5D Einstein and Maxwell-Chern-Simons
equations with separate code. There all components vanish as identities in `x`, for all `r`. The other four are the unbalanced negative controls of claim 2 (two sets of charges, each with two values of `lam_22(1)`). Only their limits are used.
It also checks the published black lens family of arXiv:1712.01764, (D.3) to (D.7), with symbolic `n`, `alpha`, `beta`. It has negative controls for claims 2, 3, 4 and 6. The logical steps (Lemma 4, Lemma 7, uniqueness in Proposition 8, smoothness, bijection) are proved in `proof.md`, not by the program. They have not yet been confirmed by an outside expert.

## What is known and what is new

- F itself is known case by case, and so is the necessity of `|F| = pi^2` for smooth `S^3` horizons and in vacuum. `S^3`: arXiv:1712.01764, Theorem 2.1, and explicit families in arXiv:2606.26263. Vacuum: arXiv:1110.5814. Rings with `Q = 0`: arXiv:1712.01764, Theorem 2.2, for one family (there `J_1` is the `S^1` spin and `J_2` the `S^2` spin, the opposite of our labels), and a conjecture in
  arXiv:1104.2260, (127). Rings with all charges: heuristic in hep-th/0505152. It is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602. For smooth lenses necessity follows from the `S^3` law by the universal cover.
- The closest earlier result is arXiv:1712.01764, Theorems 2.1 to 2.3.
- Comparison with its Theorem 2.3 for `L(p,1)`, `A >= 8 pi sqrt(4pQ^3/(3 sqrt3 pi) - p^2 J^2)` for `J_1 = -J_2 = J`. This looks different from our table because the spins are normalised in another way.
  On its equality case, the black lens family of its Appendix D, the rods are `(n/2, 1)` and `(n/2, -1)`. The printed potentials (D.5) with `J = (pi/4)[zeta]` give `J_1 = -8 pi beta/n^2`, `J_2 = 0`, so `J_+ = J_- = (n/2) J_1`
  and `F = -16 pi^2 (2 alpha^3 - beta^2)/n^2`. The printed charge (D.6) is `J_1 = -4 pi beta/n^2`, half of that. Our formula with the first value and the printed formula with the second give the same area
  `32 pi^2 sqrt(2 alpha^3 - beta^2)/n`, which is the area of the metric. Details are in Remark 4 of Section 9 of `proof.md`.
- General principle behind claim 1: the pairing of two transverse flags (Gromov product, arXiv:2202.02213, Section 4.7, and arXiv:1701.09096 for opposite boundary points). Proposition 5 is its instance for the plane representation of `G2(2)`.
- New: the condition as a theorem for all solutions in all topologies, including rings with `Q`, `D` and both spins, its sufficiency and the role of the translation, the obstruction `F = 0`, all solutions in closed form,
  the constants `a`, `b^i`, the formula for all gauges, and the exact count of five parameters. arXiv:2606.26263 proves "at most five" for spherical horizons and calls it "still non-trivial to verify" that five are attained.
  arXiv:1104.2260 gives an explicit five-parameter family with ring topology (the near-horizon limit of a boosted black string) and says of the general ring case "we did not quite achieve an explicit classification".
  So for the ring the new part of the count is that there is nothing beyond five parameters, with the exact set of charges.

## What stays open

Nothing in the question as stated. Not addressed: which of these horizons occur in asymptotically flat black holes, and horizons with a cosmological constant.
The reduction of the field equations to a harmonic map is taken from arXiv:1812.08285, Section 3, and tested on the exact solutions.
