# Balancing conditions for biaxial near-horizon geometries of 5D minimal supergravity

## 0. Setting and results

All conventions are those of Alaee, Khuri and Kunduri, arXiv:1812.08285 (called [AKK]). The theory is
`R_ab = F_ac F_b^c/2 - g_ab F^2/12`, `d*F + F^F/sqrt3 = 0`. A biaxial near-horizon geometry with `A_H = 8 pi^2` is

    g = Xi(-r^2 dv^2 + 2 dv dr) + dx^2/tau + lam_ij (dphi^i + b^i r dv)(dphi^j + b^j r dv),   tau = det lam,
    F = d[ a r dv - psi^i (dphi^i + b^i r dv) ],     Xi tau = 1 - x^2,    x in (-1,1).

The potentials `chi`, `zeta^i` are defined by [AKK, (3.18), (3.20)]. With `w = psi^1 dpsi^2 - psi^2 dpsi^1`,

    Ups = dchi + w/sqrt3,        Theta^i = dzeta^i + psi^i (dchi + w/(3 sqrt3)).

Charges [AKK, (3.42) to (3.44)]: `Q = (pi/4)[chi]`, `J_i = (pi/4)[zeta^i]`, `D = a^i(psi^i(-1) - psi^i(1))` for a ring,
where `[f] = f(1) - f(-1)`.

**Definition (solution).** Let `a_+`, `a_-` be nonzero vectors. A solution with rods `a_+`, `a_-` is a smooth set
`(lam > 0, psi, chi, zeta)` on `(-1,1)` that satisfies the field equations in the reduced form of [AKK, Section 3.2]:
the harmonic map equation for the target metric G of [AKK, (3.28)] and `G(X',X') = 1/(1-x^2)^2`. At `x = 1` and `x = -1` the
potentials have finite limits, and `lam` has a finite limit of rank one whose kernel is spanned by `a_+`, respectively `a_-`.
Conical singularities are allowed. The topology is `S^3` for `det(a_+,a_-) = +-1`, the ring `S^1 x S^2` for `a_- = +-a_+`,
and `L(p,q)` for `a_+ = (1,0)`, `a_- = (q,p)`.

The two limits of the problem are `L_+- = lim_{x -> +-1} (1-x^2)^2 / (tau lam_ij a_+-^i a_+-^j)`.

**Gauge.** A constant shift `psi -> psi + c` changes `chi` and `zeta` (Lemma 9). The canonical gauge is

- `S^3` and `L(p,q)`: `a_+.psi(1) = 0` and `a_-.psi(-1) = 0`. This fixes `c` uniquely because `a_+`, `a_-` are independent.
  It is the gauge in which the potential `-psi^i dphi^i` is regular on the whole horizon.
- ring with `a_+ = a_- = (1,0)`: `psi^1(-1) = 0` and `psi^2(1) = 0`. This also fixes `c` uniquely. If `D != 0` no gauge is regular at both poles.

**The function F.** Put `J_+ = a_+.J`, `J_- = a_-.J`, `p = det(a_+,a_-)`. With the charges of the canonical gauge

    S^3 and L(p,q):  F = J_+ J_- + 4 p Q^3/(3 sqrt3 pi)          [ S^3: J_1 J_2 + 4Q^3/(3 sqrt3 pi),  lens: J_1(q J_1 + p J_2) + 4pQ^3/(3 sqrt3 pi) ]
    ring:            F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3)      [ in the gauge psi^1(-1) = 0, psi^2(1) = 0 ].

For the ring `eta_1` rotates the `S^2`. When `D != 0` the charges `Q`, `J_i` depend on the gauge of `psi`, and [AKK] fixes no gauge for the ring. So the gauge is part of the statement. Formula (1) below holds in every gauge. In the mirror gauge `psi^1(1) = 0`, `psi^2(-1) = 0` the term `D Q J_1` changes sign.

**Theorem 1.** Every solution satisfies `L_+ L_- = (pi^2/F)^2`. In particular `F != 0`.

**Theorem 2 (balancing).** The translation `artanh x -> artanh x + s0` maps solutions to solutions with the same rods and charges,
and `L_+ -> e^{4 s0} L_+`, `L_- -> e^{-4 s0} L_-`. Hence, for given charges, both limits equal 1 in the same solution if and only if

    |F| = pi^2,

and the translation is the one that makes `L_+ = 1`. The horizon metric and the Maxwell field are then smooth at both poles.
With the length scale restored the condition reads `A_H = 8 pi sqrt|F|`.

**Theorem 3 (existence, all solutions).** For given rods and canonical charges a solution exists if and only if `F != 0`. All
solutions are given by formula (6) below, with a positive 2x2 matrix `σ`, free for `S^3` and `L(p,q)` and diagonal for the ring, and `L_+ = 16 det σ`.
Thus the existence statement of [AKK, Theorem 2.1] needs the extra hypothesis `F != 0`. Here "solution" has the meaning of the definition above:
the potentials are finite at both poles, and `lam` has a finite limit of rank one there with the prescribed kernel. For example there is no solution on `S^3`
with `Q = 0`, `J_1 = 0`, and none on the ring with `D = 0`, `J_1 = 0`. In the ring example
the gauge `psi^1 = 0` at the poles is regular on the whole horizon, and `J_1` does not change under the remaining shifts of `psi^2`.

**Theorem 4 (constants).** `b^i = 2 d log|F| / dzeta^i(1)` and `a = 2 d log|F| / dchi(1)`, where `F = (pi^2/16) B` is regarded as a function of the end values
of the potentials, with `B` the determinant defined in Section 3 (any gauge).

**Theorem 5 (all gauges, all rods).** Put `y = (psi(1) - psi(-1))/2`, `u_+- = a_+-.y`, and let `Qc`, `Jc_i` be the charges in the centred gauge
`psi(1) = -psi(-1)`. They are invariant under constant shifts of `psi`, and

    F = Jc_+ Jc_- + 4 p Qc^3/(3 sqrt3 pi) + u_+ u_- Qc^2/3 + ( p Qc + 2 pi u_+ u_-/(3 sqrt3) ) ( y^1 Jc_2 - y^2 Jc_1 ).       (1)

**Theorem 6 (classification).** Take `a_+ = (1,0)`. Horizons without conical singularities, of any area, modulo constant shifts of the
potentials, are in bijection with

- `{(Q,J_1,J_2) : F != 0} x {(psi^2(1), lam_22(1)) in R x (0,inf)}` for `S^3` and each `L(p,q)`,
- `{(Q,J_1,J_2,D) : F != 0} x {lam_22(1) in (0,inf)}` for the ring.

So there are exactly five parameters in each topology. The set `{F != 0}` has two connected components for `S^3` and `L(p,q)`, and three for the ring.

### Relation to earlier work

- The polynomial F itself is not new. For `S^3` it is the area law of Alaee, Khuri and Kunduri, arXiv:1712.01764, Theorem 2.1, and also
  Colling and Liu, arXiv:2606.26263, (4.23), (4.27) for explicit families. In vacuum the limits are in Hollands, arXiv:1110.5814, (3.38), (3.39).
  General lenses follow from `S^3` by the universal cover once the `S^3` law is known for all solutions. For `Q = 0` rings the formula is
  proved for the boosted Kerr string in arXiv:1712.01764, Theorem 2.2, (2.11), (2.12) (there `J_1` is the `S^1` spin and `J_2` the `S^2` spin, the opposite of our labels,
  and after the swap both formulas agree with F at `Q = 0`), and conjectured in general in Kunduri and Lucietti,
  arXiv:1104.2260, (127). With all ring charges the entropy appears on heuristic grounds in hep-th/0505152, (11) to (14), and for an explicit family in
  arXiv:0803.1801, (19). In all cases F is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602, (8.8), (8.21).
- For `L(p,1)` a special case is arXiv:1712.01764, Theorem 2.3, whose equality case is the supersymmetric black lens family of its Appendix D. Its formula looks different from ours because
  the spins are normalised differently. Remark 4 in Section 9 gives the comparison, and both formulas give the same area on that family.
- arXiv:1104.2260, Section 4, gives the functional form of the fields with constants that must obey a set of algebraic constraints, left unsolved there
  ("we did not quite achieve an explicit classification"). arXiv:2606.26263, Section 3.4, shows that a spherical family has at most five parameters and
  says that it is "still non-trivial to verify" whether five are attained. For ring topology an explicit five-parameter family is already in arXiv:1104.2260 (Section 4 and Appendix A),
  the near-horizon limit of an extremal boosted black string. That paper calls it "the largest explicitly known family" of this topology. New for the ring is that no solution has more parameters, and which charges occur.
- That two boundary points of a symmetric space are joined by a geodesic exactly when they are opposite is a general fact (see arXiv:1701.09096, Section 2).
  The value of the pairing is also an instance of a known quantity. For two transverse flags the Gromov product is defined by `log( |phi(v)| / (|phi| |v|) )` in suitable representations
  (arXiv:2202.02213, Section 4.7). Proposition 5 is its instance for the plane representation of `G2(2)`, up to normalisation: `B` is the pairing `phi(v)` of the two end planes, and `L_+`, `L_-` carry the two norms.
  The proof below is self-contained and uses neither reference.
- New here: the law and the balancing condition as theorems for all solutions (general lenses, rings with Q, D and both spins, conical defects included),
  the obstruction `F = 0`, the converse with all solutions in closed form, the closed form of `a` and `b^i`, formula (1), and the exact parameter count.

## 1. Algebra

Use the rational variables `psi^i = -sqrt3 nu_i`, `chi = sqrt3 mu`. Let `E_ij` be the 7x7 matrix units and

    T1 = 2E_17 - E_53 + E_62 + E_74,   T2 = 2E_27 + E_43 - E_61 + E_75,   X = -E_15 + E_24 - 2E_67 - E_73,
    Z1 = -E_13 + E_64,                 Z2 = -E_23 + E_65,
    eta: eta_14 = eta_25 = eta_36 = -1 (symmetric), eta_77 = 2, other entries 0,       D0 = diag(1,1,1,1,1,1,1/2),
    phi = e^123 + e^147 + e^257 + e^367 + e^456   (a 3-form).

For `A` in gl(2) let `g(A)` be the block matrix with `A` on slots 1,2, `-A^T` on slots 4,5, `-tr A` on slot 3, `tr A` on slot 6 and 0 on slot 7.
Let **g** be the span of the five matrices above, of their opposites `D0 Y^T D0^-1`, and of all `g(A)`. Let `G` be the connected group generated by `exp(g)`.
The product `x × y` is defined by `eta(x × y, z) = phi(x,y,z)`.

**Lemma 1.** (a) **g** is a Lie algebra of dimension 14, and every `g` in `G` preserves `eta` and `phi`, hence `g(x × y) = gx × gy`.
(b) `4 tr Y^4 = (tr Y^2)^2` for `Y` in **g**. (c) `{Y in g : Y D0 + D0 Y^T = 0}` has dimension 6.
(d) `D0 eta D0 = eta^-1`, and `-D0 eta` preserves `phi` and `eta`. (e) `[T1,T2] = -2X`, `[T_i,X] = 3Z_i`, and `Z_1,Z_2` commute with all five matrices.
(f) `e3 × e4 = 0`.

*Proof.* These are finite exact computations with integer matrices. The program `verify.py` does all of them, (b) as an identity of
polynomials in 14 variables, and (e) by direct multiplication (the line "commutators"). Part (b) is not used in the proofs below. It is kept as a test of the algebra. ∎

Define `N(nu,mu,zeta) = exp(zeta_1 Z1 + zeta_2 Z2) exp(mu X) exp(nu_1 T1 + nu_2 T2)` and, for `lam > 0`,
`Dg(lam) = diag(lam, 1/tau, lam^-1, tau, 1/2)` with `tau = det lam`. Put `M = N Dg(lam) N^T`.

**Lemma 2.** (a) With `U = dmu + nu_1 dnu_2 - nu_2 dnu_1 = Ups/sqrt3`,

    N^-1 dN = dnu_1 T1 + dnu_2 T2 + U X + Theta_1 Z1 + Theta_2 Z2.                                          (2)

(b) `tr (M^-1 dM)^2 = 16 G`, where G is the target metric [AKK, (3.28)].
(c) The third column is `N e3 = (mu nu_1 - zeta_1, mu nu_2 - zeta_2, 1, nu_2, -nu_1, mu^2 - nu_1 zeta_2 + nu_2 zeta_1, -mu)`. So `N` is a polynomial
function of `N e3 = M e3/M_33`, and `1/tau = M_33`.
(d) `(lam,nu,mu,zeta) -> M` is a bijection onto the orbit `O = {g D0 g^T : g in G}`.

*Proof.* (a), (b), (c) are exact symbolic identities (`verify.py`). For (b) note that `Theta_i`, `Ups` are the forms of Section 0. For (d), `Dg(lam) = g D0 g^T` with
`g = exp g(A)`, `lam = exp(2A)`, `A` symmetric. So the image lies in `O`. The map is injective by (c), since `N` and then `Dg = N^-1 M N^-T` are recovered.
Give `O` the topology of `G/K`, `K` the stabilizer of `D0`. By Lemma 1(c) this is a manifold of dimension 14 - 6 = 8, connected because `G` is. The map lifts to `g = N exp g(A)`, so it is a continuous injection
of a set homeomorphic to `R^8` into `O`, and its image is open by invariance of domain.
It is closed in `O`: if `M_k -> M` in `O`, then `M` is positive definite, `1/tau_k = (M_k)_33` converges to `M_33 > 0`, `N_k` converges by (c), and
`Dg_k` converges to the positive definite matrix `N^-1 M N^-T` of the same block form with the same relations. Hence the image is `O`. ∎

**Lemma 3 (equations).** Put `x = tanh s`. The data `(lam,psi,chi,zeta)` satisfy the field equations if and only if
`M(s) = e^{sH} M(0)` with a constant `H` in **g** such that `H M(0)` is symmetric and `tr H^2 = 16`.

*Proof.* `(1-x^2) d/dx = d/ds`, so the harmonic map equation is the geodesic equation of G in the parameter `s`, and the second condition is `G(X_s,X_s) = 1`.
For a curve in `O`, `P = M_s M^-1` lies in **g**: with `M = g D0 g^T` and `Y = g_s g^-1` we get `P = Y + M Y^T M^-1`, and
`M Y^T M^-1 = g D0 (g^-1 Y g)^T D0^-1 g^-1` lies in **g** because **g** is stable under `Y -> D0 Y^T D0^-1`. Vary `M` by `delta M = R M + M R^T`, `R(s)` in **g** with
compact support. All variations in `O` have this form. The energy `(1/2) int tr P^2 ds` changes by `2 int tr(P R_s) ds`. So the equation is `tr(P_s R) = 0` for all `R` in **g**.
The trace form on **g** is nondegenerate: if `tr(YR) = 0` for all `R`, take `R = D0 Y^T D0^-1`, and `tr(Y D0 Y^T D0^-1)` is a positive multiple sum of squares of the entries of `Y`, so `Y = 0`.
Hence `P = H` is constant, and `M(s) = e^{sH} M(0)`. Symmetry of `M_s` gives symmetry of `H M(0)`. By Lemma 2(b), `tr H^2 = 16 G(X_s,X_s) = 16`. The converse is the same
computation backwards. If `H M(0)` is symmetric then `e^{sH} M(0) = e^{sH/2} M(0) e^{sH^T/2}` stays in `O`. ∎

## 2. Behaviour at the poles

For end data `P = (nu,mu,zeta)` and a rod `a` put `W(P,a) = ( N(P)e3 , N(P)(a^1 e4 + a^2 e5) )`, a 7x2 matrix.

**Lemma 4.** For a solution, `H` is diagonalizable with eigenvalues `2,2,0,0,0,-2,-2`. So `M(s) = e^{2s} S_+ + S_0 + e^{-2s} S_-`, and

    S_+ = W_+ diag(t, k) W_+^T,   t, k > 0,   W_+ = W(P_+, a_+),  P_+ = potentials at x = 1,                  (3)
    lam(1) = (k/t) n n^T,  n = (-a_+^2, a_+^1),      L_+ = 16 t k,      Xi(1) = 4t.                             (4)

The same holds at `x = -1` with `S_-`, `W(P_-,a_-)` and constants `t', k' > 0`, `L_- = 16 t' k'`.

*Proof.* `M(0)` is positive definite, and `K = M(0)^{-1/2} H M(0)^{1/2}` is symmetric because `H M(0)` is. So `H` is diagonalizable with real eigenvalues, and
`M(s) = M(0)^{1/2} e^{sK} M(0)^{1/2}`. Since `H` preserves `eta`, the eigenvalues are `+-α, +-β, +-γ, 0` with `α >= β >= γ >= 0`. By min-max the two largest eigenvalues of `M(s)` are
bounded above and below by constants times `e^{αs}`, `e^{βs}` as `s -> inf`, and the third by constants times `e^{γs}`.
On the other side `M = N Dg N^T` with `N`, `N^-1` bounded near `x = 1`. As `x -> 1`, `tau -> 0`, one eigenvalue of `lam` has a positive limit and the other is `tau` divided by it.
So `Dg` has two eigenvalues comparable to `1/tau`, and the others are bounded. By min-max `e^{αs}` and `e^{βs}` are both comparable to `1/tau`, so `α = β`, and the third
eigenvalue of `M(s)` is bounded, so `γ = 0`. Then `tr H^2 = 16` reads `4α^2 = 16`, so `α = 2`.

So `e^{-2s} M -> S_+`, of rank 2, and `N -> N_+ = N(P_+)`. Hence `e^{-2s} Dg -> N_+^-1 S_+ N_+^-T`, which must be `diag(0, t, C, 0, 0)` with `t = lim e^{-2s}/tau`,
`C = lim e^{-2s} lam^-1`. From `lam (e^{-2s} lam^-1) -> 0` we get `lam(1) C = 0`, so `C = k a_+ a_+^T`. Rank 2 and positivity force `t, k > 0`. This is (3), where `k` denotes the factor in `C`.
The adjugate of `lam` is `tau lam^-1 = (e^{2s} tau)(e^{-2s} lam^-1) -> (k/t) a_+ a_+^T`, which gives `lam(1)` in (4).

For `L_+` put `y = e^{-2s}`. By Lemma 2(c) `N` is a rational function of `y`, finite at `y = 0`, so analytic there, and so are `tau/y` and `y lam^-1`, hence also
`lam = (tau/y) adj(y lam^-1)`. Choose `c` with `det(a_+,c) = 1`. Then `lam(1) a_+ = 0` gives `a_+^T lam c = O(y)`, while `c^T lam c -> k/t` since `(n.c)^2 = 1`. From
`(a_+^T lam a_+)(c^T lam c) - (a_+^T lam c)^2 = tau` we get `a_+^T lam a_+ / tau -> t/k`. Finally `1 - x^2 = 4y(1+O(y))` and `tau = y/t (1+O(y))`, so
`L_+ = lim (1-x^2)^2/(tau^2 t/k) = 16 t k` and `Xi(1) = lim (1-x^2)/tau = 4t`. The other end is the same with `s -> -s`. ∎

## 3. Theorem 1

For end data put `B = det( W(P_+,a_+)^T eta W(P_-,a_-) )`.

**Proposition 5.** `L_+ L_- B^2 = 256`. In particular `B != 0`.

*Proof.* Since `M` is in `O`, `M eta M = eta^-1` by Lemma 1(a),(d), so `M eta M eta M = M`. The matrix `eta` pairs the `2`-eigenspace of `H` only with the `-2`-eigenspace and the kernel with
itself, because `H^T eta = -eta H`. The matrices `S_a`, `a = +,0,-`, are symmetric with range in the eigenspace of `H` for `2, 0, -2`. So `S_a eta S_b = 0` unless `b = -a`, and the only products `S_a eta S_b eta S_c`
that do not vanish have `(b,c) = (-a,a)`. Comparison of the coefficients of `e^{2s}` gives `S_+ eta S_- eta S_+ = S_+`. Insert (3) with `Σ = diag(t,k)`, `Σ' = diag(t',k')`,
`Gm = W_+^T eta W_-`: `W_+ Σ Gm Σ' Gm^T Σ W_+^T = W_+ Σ W_+^T`. As `W_+` has rank 2, `Σ Gm Σ' Gm^T Σ = Σ`, and the determinant gives `(tk)(t'k') B^2 = 1`. Use (4). ∎

**Proposition 6.** Let `Q = (sqrt3 pi/4) X`, `J_i = (pi/4) j_i`, `D = sqrt3 d`. In the canonical gauge

    S^3, L(p,q), a_+ = (1,0), a_- = (q,p):   B = j_1 (q j_1 + p j_2) + p X^3,
    ring:                                     B = j_1^2 - 3 d X j_1 + 3 d^2 X^2 - d^3 j_2,

and `F = (pi^2/16) B`. The value of `B` does not depend on the remaining end values of `psi`.

*Proof.* Left multiplication of `N` by `exp(m0 X + z0.Z)` adds the constants `m0`, `z0` to `mu`, `zeta`, and it preserves `eta`. So we may take `chi(-1) = zeta(-1) = 0`. Then
`P_+ = (nu(1), X, j)` and `P_- = (nu(-1),0,0)`. In the canonical gauge `nu(1) = (0,r)`, `nu(-1) = s'(p,-q)` for lenses, and `nu(1) = (d,0)`, `nu(-1) = (0,s')` for the ring.
The two determinants are exact polynomial identities, and `r`, `s'` drop out (`verify.py`). The substitution of units gives `F`. For arbitrary rods with `p != 0` the canonical gauge means `nu(1) = r(-a_+^2, a_+^1)`, `nu(-1) = s'(-a_-^2, a_-^1)`,
and the identity is `B = (a_+.j)(a_-.j) + p X^3` (`verify.py`). ∎

Propositions 5 and 6 give Theorem 1: `L_+ L_- = 256/B^2 = (pi^2/F)^2`. ∎

## 4. Theorem 2

`M(s) -> M(s+s0)` maps `S_+-` to `e^{+-2 s0} S_+-`. It keeps the end values of all potentials, and `tk -> e^{4 s0} tk`, `t'k' -> e^{-4 s0} t'k'`. By (4) the limits scale as stated.
If both limits are 1 then `|F| = pi^2` by Theorem 1. Conversely, if `|F| = pi^2` then `L_+ L_- = 1` in every solution with these charges, and `s0 = -(1/4) log L_+` makes both limits 1.

*Smoothness.* Let `L_+ = 1`. The function `y = (1-x)/(1+x)` is analytic in `x` near 1, so by the proof of Lemma 4 all fields are analytic in `x` up to `x = 1`. Complete the primitive vector
`a_+` to a basis `(a_+, c)` of `Z^2`, with angles `(α, β)` of period `2 pi`, and let `R^2 = 1 - x`. By Lemma 4, `tau = tau_1 R^2 (1+O(R^2))`, `a_+^T lam a_+ = l_1 R^2 (1+O(R^2))`,
`a_+^T lam c = R^2 × (analytic in R^2)` and `c^T lam c > 0`. So the metric is

    4 dR^2/tau_1 (1+O(R^2)) + l_1 R^2 (1+O(R^2)) dα^2 + 2 R^2 (analytic) dα dβ + (positive analytic) dβ^2 .

A metric `f(R^2) dR^2 + h(R^2) R^2 dα^2` with `f, h` smooth and positive is smooth in the Cartesian coordinates `R cos α`, `R sin α` if and only if `f(0) = h(0)`. Also `R^2 dα` is a smooth 1-form there.
So the metric is smooth if and only if `4/tau_1 = l_1`. And `L_+ = 4R^4/(tau_1 l_1 R^4) = 4/(tau_1 l_1)` in the limit. In the general case `f(0)/h(0) = 4/(tau_1 l_1) = L_+`. So `L_+ = 1` is exactly smoothness.
The Maxwell field on the horizon is `-dpsi^i ∧ dphi^i`. Its potential in a gauge with `a_+.psi(1) = 0` is `-(a_+.psi) dα - (c.psi) dβ`, where `a_+.psi = R^2 × (analytic)`, so it is smooth.
`Xi` is analytic with `Xi(1) = 4t > 0`, `a - psi^i b^i` is analytic, and the terms with `b^i` are contractions of the smooth horizon metric with the smooth vector field `b^i ∂_i`. So the full near-horizon geometry is smooth at `x = 1`. The other end is the same.

*Area.* If the lengths are multiplied by `L`, then `lam -> L^2 lam`, `psi -> L psi`, `chi -> L^2 chi`, `zeta -> L^3 zeta`, so `Q, J, D` scale with weights 2, 3, 1 and `F -> L^6 F`, while `A_H -> L^3 A_H`.
A smooth horizon has `A_H = 8 pi^2 L^3` with `|F| = pi^2 L^6`, so `A_H = 8 pi sqrt|F|`. ∎

## 5. Theorem 3

Let rods and end data `P_+`, `P_-` with `B != 0` be given. Put `W_+ = W(P_+,a_+)`, `Wt = W(P_-,a_-)`, `W_- = Wt (W_+^T eta Wt)^-1`, so that `W_+^T eta W_- = 1`.
Let `p_i`, `q_i` be the columns of `W_+`, `W_-`, and `z_ij = p_i × q_j`.

**Lemma 7.** There is `g` in `G` with `g e3 = p_1`, `g e4 = p_2`, `g(-e6) = q_1`, `g(-e1) = q_2`.

*Proof.* Both planes `span W_+` and `span Wt` have the form `h span(e3,e4)` with `h` in `G`: a rod `a` is `A'e_1` for some `A'` in `GL(2)` with positive determinant, and the element `diag(A, 1/det A, A^-T, det A, 1)` of `G` with `A = A'^-T` maps `span(e3,e4)` to `span(e3, a^1 e4 + a^2 e5)`. Apply `h^-1` for the first plane. We may assume that the first plane is
`Π = span(e3,e4)`. Call the second plane `Π'`. It is `eta`-isotropic, `x × y = 0` on it by Lemma 1(f), and `eta` pairs it nondegenerately with `Π`.

Let `E = g(diag(-1,0)) = diag(-1,0,1,1,0,-1,0)`. It lies in **g**. Its eigenspaces are `Π` (value 1), `V0 = span(e2,e5,e7)` (value 0) and `span(e6,e1)` (value -1), and **g** splits into
eigenspaces `g_d` of `ad E`, `d = -2,...,2`, of dimensions 1, 4, 4, 4, 1. Write `f_1 = -e6`, `f_2 = -e1`, so `eta(e3,f_1) = eta(e4,f_2) = 1` and the other two pairings vanish.
Choose the basis `y_1, y_2` of `Π'` dual to `e3, e4`. Then `y_i = f_i + v_i + (element of Π)` with `v_i` in `V0`. The component of `y_1 × y_2 = 0` of `E`-value -1 is
`f_1 × v_2 + v_1 × f_2 = 0`. The solutions `(v_1,v_2)` of this linear equation form a space of dimension 4, equal to `{(Y f_1, Y f_2) : Y in g_1}` (`verify.py`, exact linear algebra).
So there is `Y` in `g_1` with `Y f_i = v_i`, and `e^{-Y} y_i = f_i + r_i` with `r_i` in `Π`, because `Y` raises the value by 1. Isotropy gives `eta(f_i, r_j) + eta(f_j, r_i) = 0`, so
`r_1 = ρ e4`, `r_2 = -ρ e3`. The space `g_2` is spanned by one `Y_2` with `Y_2 f_1 = κ e4`, `Y_2 f_2 = -κ e3`, `κ != 0` (`verify.py`). So `e^{-(ρ/κ) Y_2}` maps `f_i + r_i` to `f_i`.
Both exponentials fix `Π` pointwise. So some `h` in `G` maps `(Π, span(f_1,f_2))` to the two given planes. The algebra `g_0` acts on `Π` as the full `gl(2)` (`verify.py`), so its group reaches every basis
change of `Π` of positive determinant. The element `r = exp(pi g(e_12 - e_21)) = diag(-1,-1,1,-1,-1,1,1)` of `G` fixes `e3`, changes the sign of `e4` and preserves `span(f_1,f_2)`.
So every basis change of `Π` is reached by elements of `G` that preserve both standard planes. Hence `h` can be chosen with `h e3 = p_1`, `h e4 = p_2`. The vectors `h f_i` lie in the
second plane and are dual to `p_1, p_2`, so `h f_i = q_i`. ∎

**Proposition 8.** For every positive definite 2x2 matrix `σ` there is exactly one solution curve `M(s)` in `O` with `S_+ = W_+ σ W_+^T` whose `-2`-eigenspace of `H` is `span W_-`. It is

    M(s) = e^{2s} W_+ σ W_+^T + S_0 + e^{-2s} W_- σ^-1 W_-^T,    S_0 = sum_{ijkl} (σ^-1)_{ki} σ_{lj} z_lk z_ji^T .        (5)

In terms of `x`, with `e^{2s} = (1+x)/(1-x)`,

    M(x) = (1+x)/(1-x) W_+ σ W_+^T + S_0 + (1-x)/(1+x) W_- σ^-1 W_-^T,                                                 (6)

and the fields are read off from `M` by `1/tau = M_33`, `N e3 = M e3/M_33` (Lemma 2(c)) and `lam^-1 = (M_{3+i,3+j}) - (1/tau) m m^T`, `m = (nu_2,-nu_1)`.

*Proof.* Existence. The curve `Dg(s) = diag(e^{-2s},1,e^{2s},e^{2s},1,e^{-2s},1/2) = e^{2sE} D0` satisfies the conditions of Lemma 3, since `tr (2E)^2 = 16`. Choose a real matrix `R` with
`R R^T = σ`. Lemma 7 applied to the pair `W_+ R`, `W_- R^-T` (planes unchanged, still dual, and the proof allows any basis of the first plane) gives `g` in `G`. Then `g Dg(s) g^T` is a solution curve with
`S_+ = W_+ R R^T W_+^T`.

Uniqueness and formula. Let `M` be a curve as in the statement. As in Proposition 5, `S_a = Pr_a S_a Pr_a^T` with the spectral projectors `Pr_a` of `H` (`a = +,0,-` for the eigenvalues 2, 0, -2), and `Pr_a^T eta = eta Pr_{-a}`.
So `S_- = W_- σ' W_-^T`, and `S_+ eta S_- eta S_+ = S_+` gives `σ' = σ^-1`. Hence `S_+ eta q_j = sum_l σ_lj p_l` and `S_- eta p_i = sum_k (σ^-1)_ki q_k`, while
`S_0 eta`, `S_- eta` kill `q_j` and `S_0 eta`, `S_+ eta` kill `p_i`. The map `A = -M eta = g(-D0 eta)g^-1` for some `g` in `G`, so `A(x × y) = Ax × Ay` by Lemma 1. For `z_ij = p_i × q_j` this reads
`-S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj q_k × p_l`, that is `S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj z_lk`. For the standard pair `(e3,e4),(f_1,f_2)` the four products span `V0` and
`sum_{ij} z_ij z_ji^T = eta^-1 - sum_i (p_i q_i^T + q_i p_i^T)`, the inverse form on `V0` (`verify.py`). Both facts are carried to our pair by `g` of Lemma 7. The right side is `Pr_0 eta^-1`, so
`S_0 = S_0 eta Pr_0 eta^-1 = sum_{ij} (S_0 eta z_ij) z_ji^T`, which is (5). ∎

*Proof of Theorem 3.* If `F = 0`, then `B = 0`, and no solution exists by Proposition 5. Let `F != 0`. Take `chi(-1) = zeta(-1) = 0`, as in Proposition 6, and let `P_+`, `P_-` be end data in the canonical gauge
with the given charges, with the components of `psi(+-1)` that the gauge leaves free set to any value. For the ring these are `psi^2(-1)`, and for the others the component of `psi(+-1)` along `(-a_+-^2, a_+-^1)`.
Any of the curves (6) gives fields by Lemma 2(d). We check the behaviour at `x = 1`. Write `y = e^{-2s}`. Row 3 of `N` is `e3^T`, so the third row of `W_+` is `(1,0)` and
`y M_33 -> σ_11 > 0`, `M e3/M_33 -> W_+ (1, σ_12/σ_11)^T = N(P_+)(e3 + κ(a_+^1 e4 + a_+^2 e5))` with `κ = σ_12/σ_11`. Now `e3 + κ(a^1 e4 + a^2 e5) = exp(κ(-a^2 T1 + a^1 T2)) e3` because the vector
`(-a^2,a^1)` is annihilated by `a`, and the same exponential fixes `a^1 e4 + a^2 e5`. So the potentials have finite limits `P_+'` with `N(P_+') = N(P_+) exp(κ(-a_+^2 T1 + a_+^1 T2))`, and `span W(P_+',a_+) = span W_+`.
Then `y Dg(lam) = y N^-1 M N^-T` converges to `diag(0,t,C,0,0)` with `C = k a_+ a_+^T`, `t = σ_11`, `k = det σ/σ_11`, and exactly as in Lemma 4 `lam -> (k/t) n n^T`. So the curve is a solution with rod `a_+` at `x = 1`, and
`L_+ = 16 t k = 16 det σ`. The end `x = -1` is the same. If `σ_12 = 0` then `P_+' = P_+`.

The charges are the given ones. For `S^3` and lenses, `a_+.nu(1) = 0` means that `nu(1)` is parallel to `(-a_+^2,a_+^1)`, so the two exponentials of `T` commute, only `nu(1)` along this direction
changes, and `mu(1)`, `zeta(1)` do not. The same holds at `x = -1`. For the ring we take `σ_12 = 0`, so nothing changes at `x = 1`, and at `x = -1` we have `nu_1(-1) = 0`, `a_- = (1,0)`, and only `nu_2(-1)`
changes. So the canonical gauge and all charges are kept.

All solutions arise in this way. By Lemma 4 every solution has `S_+ = W(P_+,a_+) diag(t,k) W(P_+,a_+)^T` with its own end data, and the `-2`-eigenspace is `span W(P_-,a_-)`. So Proposition 8 applies with
`σ = diag(t,k)`. ∎

## 6. Theorem 4

Let `R` be in **g** and let `δ_R log|B|` be the derivative of `log|B|` when `W_+` is replaced by `e^{εR} W_+` and `Wt` is kept. By Jacobi's formula and `W_+^T eta W_- = 1`,
`δ_R log|B| = tr( (R W_+)^T eta W_- ) = tr(R Pr_+)`, where `Pr_+ = W_+ W_-^T eta` is the projector on the `2`-eigenspace of `H`, and `Pr_- = W_- W_+^T eta`. As `R` preserves `eta`, `tr(R Pr_-) = -tr(R Pr_+)`. Since `H = 2(Pr_+ - Pr_-)`,

    tr(H R) = 4 δ_R log|B| .                                                                                       (7)

Now `d/dzeta_i N = Z_i N` and `d/dmu N = X N`, so for `R = Z_i`, `X` the right side is `4 d log|B|/dzeta_i(1)`, `4 d log|B|/dmu(1)`. For the left side, `H = M_s M^-1 = N( ω + Dg_s Dg^-1 + Dg ω^T Dg^-1 )N^-1` with
`ω = N^-1 N_s` from (2). Also `N^-1 Z_i N = Z_i` and `N^-1 X N = X - 3 nu_1 Z1 - 3 nu_2 Z2`. In the trace only `Dg ω^T Dg^-1` contributes, because the products of `Z_i`, `X` with `ω` and with the block diagonal
`Dg_s Dg^-1` have zero trace. The exact identities `tr(Dg Z_j^T Dg^-1 Z_i) = 2 lam^{ij}/tau`, `tr(Dg X^T Dg^-1 X) = 6/tau`, all other mixed traces being 0 (`verify.py`), give

    tr(H Z_i) = 2 lam^{ij} Theta_j(∂_s)/tau = 2 b^i,      tr(H X) = 6 U(∂_s)/tau - 6 nu_i b^i = 6 a/sqrt3 .

Here we used `b^i = Xi lam^{ij} Theta_j(∂_x)`, `(a - psi.b)/Xi = Ups(∂_x)` [AKK, (3.35), (3.36)], `Xi tau = 1-x^2` and `∂_s = (1-x^2) ∂_x`. So `b^i = 2 d log|B|/dzeta_i(1)` and
`a = (2/sqrt3) d log|B|/dmu(1) = 2 d log|B|/dchi(1)`, because `chi = sqrt3 mu`. ∎

For the canonical gauge on `S^3` this gives `b^1 = 2 (pi/4) J_2/F` and `b^2 = 2 (pi/4) J_1/F`, and in general `b^i` is `pi/2` times `d log|F|/dJ_i`.                          (8)

## 7. Theorem 5

**Lemma 9.** Under `nu -> nu + c`, with `w_c = c_1 nu_2 - c_2 nu_1`, the forms `U`, `Theta_i` are unchanged if

    mu -> mu - w_c,       zeta_i -> zeta_i + 3 c_i mu - (nu_i + 2 c_i) w_c,                                         (9)

and this is left multiplication `N -> exp(c_1 T1 + c_2 T2) N`. So `B` is unchanged.

*Proof.* The identity `exp(c.T) N(nu,mu,zeta) = N(new values)` is checked exactly (`verify.py`). Left multiplication by a constant does not change `N^-1 dN`, so (2) gives the first statement.
`exp(c.T)` preserves `eta`, so `W_+^T eta W_-` is unchanged. ∎

*Proof of Theorem 5.* Shift by `c = -(nu(1)+nu(-1))/2`. By Lemma 1(e), `exp(c.T) exp(c'.T) = exp(m0 X + z0.Z) exp((c+c').T)` for some constants `m0`, `z0`. So two shifts act like their sum followed by the addition of constants to
`mu` and `zeta`, which does not change the charges. Hence the charges after centring do not depend on the gauge we started from (and the same holds for the canonical gauge). With
`δ = (nu(1)-nu(-1))/2`, `α = a_+.δ`, `β = a_-.δ`, `P_+ = (δ, X, j)`, `P_- = (-δ,0,0)`, the exact polynomial identity (`verify.py`) is

    B = p X^3 + 3 α β X^2 + (a_+.j)(a_-.j) - (3 p X + 8 α β)(δ_1 j_2 - δ_2 j_1).

Insert `δ = -y/sqrt3` and the units of Proposition 6. ∎

For a ring `u_+ = u_- = -D/2`, `p = 0`, and (1) reads `F = Jc_1^2 + D^2 Qc^2/12 - pi D^3 Jc_2/(12 sqrt3) - (pi D^2/(6 sqrt3)) y^2 Jc_1`.

## 8. Theorem 6

Let a horizon without conical singularities be given. Scale it to `A_H = 8 pi^2`, shift `psi` to the canonical gauge and set `chi(-1) = zeta(-1) = 0`. By Lemma 4, `S_+ = W(P_+,a_+) diag(t,k) W(P_+,a_+)^T` with
`t k = 1/16` and `k/t = lam_22(1)` since `n = (0,1)`. So `t`, `k` are fixed by `lam_22(1)`. The end data are `P_+ = (0, nu_2(1), X, j)` for `S^3` and lenses, `P_+ = (d, 0, X, j)` for the ring. The plane `span W(P_-,a_-)` does not
depend on the free component of `nu(-1)` by the exponential argument in the proof of Theorem 3. So by Proposition 8 the solution is determined by the listed data. Conversely, for listed data with `|F| = pi^2`,
Theorem 3 with `σ = diag(t,k)`, `t k = 1/16`, gives a solution with `L_+ = 1`, hence `L_- = 1`, with these charges and with the prescribed `psi^2(1)`, `lam_22(1)`. By Theorem 2 it is smooth. Undoing the scaling, where
`|F| = pi^2 L^6` fixes `L`, gives the bijection for all areas.

Every listed number is an invariant of the horizon with its labelled torus action, so different data give different horizons up to relabelling of the torus and orientation, a countable group. So the count of five parameters
has no hidden redundancy. (The check in `verify.py` also shows this numerically: five parameters move the metric at two values of `x` with nonzero Jacobian.)

*Components.* Lens case, `p != 0`: `F = 0` is the graph of a continuous function `Q = f(J_1,J_2)`, so `{F != 0}` has two components. Ring: for `D != 0`, `F = 0` is the graph of a continuous function
`J_2 = f(Q,J_1,D)`. For `D = 0`, `F = J_1^2`. So `{F < 0}` lies in `D != 0` and has two components, `D > 0` and `D < 0`. The set `{F > 0}` has one connected part for each sign of `D`, and both have the points `D = 0`, `J_1 != 0`
in their closure. As `{F > 0}` is open, it is connected. Total three. ∎

## 9. Remarks

1. *Charges and orientation.* For the orientation `(v,r,x,phi^1,phi^2)`, `∂_x chi` is the `x phi^1 phi^2` component of `*F + A∧F/sqrt3`, and `∂_x zeta^i` is the one of
   `*dη_i + A(η_i)(*F + 2A∧F/(3 sqrt3))`, for `A = a r dv - psi^i(dphi^i + b^i r dv)`. This is the orientation in which the second field equation holds with the stated sign. `verify.py` checks both facts from the 5D metric.
   This matters because F contains `Q^3`.
2. *Test of the field equations.* `verify.py` inserts exact solutions (6) into the full 5D equations, with a program that uses only the metric and `F`. For each of 34 solutions all components
   vanish as identities in `x`, by exact arithmetic in the field `Q(x)` at `r = 2/3`. The map `(v,r) -> (v/k, k r)`, `k != 0`, is an isometry that preserves `F` and the orientation, so they vanish for all `r != 0`, and for `r = 0` by continuity.
   A second run with rational numbers at `x = 1/3` and `x = -3/5` agrees.
3. *Published examples.* The three-parameter family (4.21) of arXiv:2606.26263 is recovered from its charges and the two moduli to more than 35 digits.
   This uses our own reading of one printed formula. In the last term of (4.21a) we read `Gamma` instead of `Gamma^2`, as the symmetry between the two angles and the constancy of `gamma_yy det lam` require.
   The source does not state this correction. No theorem above depends on it.
4. *Comparison with the published lens theorem.* arXiv:1712.01764, Theorem 2.3, states for `L(p,1)` with `J_1 = -J_2 = J` that `A >= 8 pi sqrt(4pQ^3/(3 sqrt3 pi) - p^2 J^2)`, with equality
   for the supersymmetric black lens. Our table with `q = 1` and `J_1 = -J_2 = J` gives `F = 4pQ^3/(3 sqrt3 pi) - (p-1) J^2`. The letters mean different things in the two formulas. The family itself decides the comparison.
   - *Family.* Its Appendix D gives the metric (D.3) on `L(n,1)` and the potentials (D.4), (D.5) with parameters `alpha > 0`, `j^2 = 2 alpha^3 - beta^2 > 0`. Put `x = -cos(theta)`. The vectors that vanish at `x = 1` and `x = -1`
     are `a_+ = (n/2, 1)` and `a_- = (n/2, -1)`, so `p = det(a_+,a_-) = -n`. The printed potentials satisfy `a_+.psi(1) = 0 = a_-.psi(-1)`, which is our canonical gauge.
     (For odd `n` these vectors are not integral in the basis `phi^1`, `phi^2`. The matrix C of (D.10) has determinant 1 and leads to an integral basis with rods `(1,0)` and `(1,n)`. F does not change under it.)
   - *Our formula.* The rule `J_i = (pi/4)[zeta^i]`, `Q = (pi/4)[chi]` applied to (D.4), (D.5) gives `Q = 2 sqrt3 pi alpha/n`, `J_1 = -8 pi beta/n^2`, `J_2 = 0`. So `J_+ = J_- = (n/2) J_1 = -4 pi beta/n` and

         F = J_+ J_- + 4 p Q^3/(3 sqrt3 pi) = 16 pi^2 beta^2/n^2 - 32 pi^2 alpha^3/n^2 = -16 pi^2 (2 alpha^3 - beta^2)/n^2.

     Hence `8 pi sqrt|F| = 32 pi^2 sqrt(2 alpha^3 - beta^2)/n`, which is the area of the metric (D.3).
   - *Printed formula.* (D.6) prints the same `Q` and `J_2`, and `J_1 = -4 pi beta/n^2`, half of the value above. With the printed value, (D.7) reads `8 pi sqrt(4nQ^3/(3 sqrt3 pi) - n^2 J_1^2)` and gives the same area.
     The half is the spin along the angle `2 phi^1` of period `4 pi`, which that paper mentions after (D.3). We do not know whether this is the intended normalisation. We only state the two values and that the areas agree.
   - *Dictionary.* On the family `|J_+| = |J_-| = n |J_1 printed|`. So the term `p^2 J^2` of Theorem 2.3 equals `|J_+ J_-|` when its `J` is normalised as in (D.6), and then the two laws coincide.
     In the basis of `phi^1`, `phi^2` the family has `J_2 = 0`, and in the basis with rods `(1,0)`, `(1,n)` its second spin is also 0. The hypothesis `J_1 = -J_2` holds for it in the basis of the two collapsing vectors
     `a_+`, `-a_-`, where the spins are `J_+` and `-J_-`. In our table `J_1 = -J_2` refers to the basis with rods `(1,0)`, `(q,p)`. There it gives `J_+ = J`, `J_- = -(p-1) J`, which is another set of charges.
   `verify.py` checks all of this exactly with symbolic `n`, `alpha`, `beta`, and also that the family is our solution (6) with `σ = diag(alpha n^2/(32 j^2), 1/(8 alpha))`.
5. *What is not claimed.* Which of these horizons belong to asymptotically flat black holes is not addressed. The field equations are used in the reduced form of [AKK, Section 3], which assumes the `U(1)^2` symmetry and
   the near-horizon form of the metric. A cosmological constant is not covered.
