# Scalar quadrupole radiation of a comparable-mass binary in the quartic Galileon Vainshtein regime

## 0. Setting, scales and the exact status of each step

With the sign branch in which all static terms are positive, the equation is e1 + A e2 + 3B e3 = J. Here e_n is the n-th elementary symmetric function of the
mixed Hessian, A = 2/(3 Λ3³), B = 2/(9 Λ4⁶), and a static point mass M gives y + A y² + B y³ = S/r³ with y = |π'|/r and S = M/(12π M_Pl).

Scales used below:

- E0 = (S/B)^(1/3), so E0³ = 3 M Λ4⁶/(8π M_Pl). This is the constant gradient |π'| of the quartic zone.
- r34 = B E0/A. The quartic and cubic terms are equal at the radius 2^(-1/3) r34.
- r4 = B^(1/2) E0 and r3 = (A S)^(1/3). They satisfy r4² = r3^(3/2) r34^(1/2). The static nonlinear and linear terms become equal near r3, up to a factor of order one.
- v = aΩ. Masses m1 + m2 = M, separation a, positions z1 and z2 in the centre-of-mass frame.

**Stability condition.** With K_rr = 1 + 2Ay + 3By², the quadratic action for perturbations of the monopole has (Section 3)
K_rr K_O = 1 + A y + (A² - 3B) y². For A² < 3B this is negative at small r, which is a gradient instability. We therefore assume A² ≥ 3B, that is 2Λ4⁶ ≥ 3Λ3⁶.
This is the known condition of Nicolis, Rattazzi and Trincherini (arXiv:0811.2197, eq. 69 and 70). It implies r3 ≥ 3^(2/3) r34. So a cubic zone, or at least a cubic term, is always present.

**Normalisation of the energy flux.** The equation alone does not fix it. We use the action of the papers that state the problem (arXiv:1212.5212, eq. 4): the Lagrangian is -(3/4) Σ c_i L_i/Λ^(...) + πT/(2M_Pl) with L2 = (∂π)².
Its quadratic part in a background is (3/4)[K_tt φ_t² - K_rr φ_r² - ...], so the energy flux through a sphere is (3/2) ∫ r² K_rr |φ_t φ_r| dΩ. With this flux the free quadrupole power for equal masses is (2π/5)S²a⁴Ω⁶ = (1/45)(M/a)v⁸, which is eq. 5 of arXiv:2402.05898.

**Radius r_V.** The papers use r_v = (M/(16 M_Pl))^(1/3)/Λ3 (arXiv:2402.05898, eq. 14). In our notation r_v = (9π/8)^(1/3) r3 = 1.523... r3. We write r_V for this radius.

**Main result.** Let a ≪ 1/Ω, a ≪ r34, Ω r_V ≫ 1 and N ≪ 1, with N defined in Section 5. Then

P2 = (15π/64) s² (3M/(8π M_Pl))^(4/3) Λ4² (aΩ)² T(Ω r34, r3/r34),   s = (1 - c0²)²,   (2 - 3c0 + c0³)/4 = m1/M.

T is the transmission factor of one linear radial equation (Section 3). Its limits are

- T → 1 for Ω r34 → ∞,
- T → C2 (Ω r34)^(3/2) for Ω r34 → 0 and Ω r3 → ∞, with C2 = (2π/(3 Γ(5/4)²)) (√3/2)^(5/2) = 1.779...

The relative corrections are estimated as O(a/r34) + O(v²) + O(N).

**Status of the steps.** This is a partial result. N ≪ 1 does not follow from a ≪ 1/Ω ≪ r_V, so the formula covers a part of the stated hierarchy.

- Proved as mathematical statements: Propositions 1, 2, 4 and 5, Lemmas 1 to 3, and Proposition 3 for the obstacle problem defined there.
- Derived and tested numerically, not proved: the use of the obstacle solution as the physical field of two particles when the cubic term is included (Section 1), the O(v²) error of the source and of the far field (Section 2), and all of Section 5 (transport equation, N, R1, F1, crossing of characteristics).
- The composition of near zone, crossover and wave zone into one solution is a matched asymptotic expansion. Each zone solution solves its leading equation exactly and overlaps with the next one. The size of every neglected term is estimated (Section 6), not bounded by a theorem.

We do not prove an existence theorem for the time-dependent equation. None is known, and the equation is not strictly well posed in general (arXiv:2402.05898, Conclusions).

## 1. Near zone: the joint nonlinear field of two bodies

**Proposition 1 (static field, quartic term only).** Let E0 = (S/B)^(1/3), let c0 in (-1,1) solve (2 - 3c0 + c0³)/4 = m1/M, and let k1 - k2 = a E0 c0 . Put
h(p) = max(p·z1 - k1, p·z2 - k2) and π(x) = max over |p| ≤ E0 of [p·x - h(p)]. Then π is convex, its Monge-Ampere measure is (4π/3) E0³ (m1 δ_z1 + m2 δ_z2)/M, and
B·3 e3(D²π) equals the source S·4π(m1 δ_z1 + m2 δ_z2)/M. Equivalently π(x) = min over σ in [0,1] of [E0 |x - z_σ| + k_σ], where z_σ and k_σ interpolate linearly from (z1,k1) to (z2,k2).
For equal masses π = E0 dist(x, segment z1 z2) + const.

*Proof.* π is the Legendre transform of h + (indicator of the ball), so it is convex. The point p belongs to the subdifferential of π at x exactly if x belongs to the subdifferential at p of h + indicator.
For p in the open ball and off the plane p·(z1 - z2) = k1 - k2, this subdifferential is the single point z1 or z2. So the image of z1 under the subdifferential is the closed part of the ball on its side of the plane.
The same holds for z2. The plane itself and the sphere have volume zero, hence the Monge-Ampere measure of every Borel set that misses z1 and z2 is zero. The plane has distance |k1 - k2|/a = E0 |c0| from the origin, and the cap on side 1 is
E0³ ∫_{c0}^{1} π(1 - μ²) dμ = (4π/3) E0³ (2 - 3c0 + c0³)/4. This is the fraction m1/M. In the smooth region det D²π = e3, and 3B (4π/3) E0³ = 4π S. The min formula follows from max_σ (p·z_σ - k_σ) = h(p) and the
minimax theorem for a function linear in p and in σ on compact convex sets. For equal masses c0 = 0, k1 = k2, and max over the ball gives the distance. ∎

This is standard Monge-Ampere theory with Dirac masses. The link between the static quartic Galileon and Monge-Ampere is in arXiv:2405.15035, and cells of prescribed volume in gradient space are used in arXiv:2404.07697.

**Proposition 2 (far moments).** For r ≫ a, π = E0 r - h_E(n) + O(a²/r), with h_E(n) = max(E0 n·z1 - k1, E0 n·z2 - k2). The l = 1 part of h_E is zero in the centre-of-mass frame. The l = 2 part is
(5/16) E0 a s P2(n·â), s = (1 - c0²)², â = (z1 - z2)/a.

*Proof.* The maximiser over the ball lies within O(a/r) of E0 n, and h is Lipschitz with constant max|z_i|. This gives the expansion. Dipole: by the divergence theorem on the ball of radius E0,
∮ h n dA = ∫ ∇h dV = V1 z1 + V2 z2, where V_i is the volume of cell i. By Proposition 1 this is proportional to m1 z1 + m2 z2 = 0. Quadrupole: h_E = (linear function of n) + const + (E0 a/2)|μ - c0| with μ = n·â.
Constants and linear functions have no l = 2 part. With P2 = (1/8) d²(μ² - 1)²/dμ², two integrations by parts give
(5/2)(E0 a/2) ∫|μ - c0| P2 dμ = (5/2)(E0 a/2) · 2 · (1 - c0²)²/8 = (5/16) E0 a s. ∎

**Lemma 1 (quartic and cubic terms together are linear in gradient space).** Let g = A/(3B) = E0/(3 r34). Let π be a static solution of e3 + g e2 = 0 near a point where D²π is invertible, and let
u(p) = p·x - π(x) with p = ∇π. Then 1 + g Δ_p u = 0. Conversely a solution u with invertible D²u gives a solution π.

*Proof.* D²_p u = (D²π)^(-1), and e2(H)/e3(H) = tr H^(-1). ∎

(Legendre duals of Galileons are known: arXiv:1204.1352 and arXiv:1308.2702. The use made of them here, for two bodies, was not found in the literature.)

For the monopole u0(p) = -(2E0³/|p| + |p|² - 3E0²)/(6g). It satisfies Δu0 = -1/g + 4πQ δ(p) with Q = E0³/(3g), and both u0 and its gradient vanish on |p| = E0.
The point p = 0 is spatial infinity, and |p| = E0 is the position of the source.

**The two-body problem with the cubic term.** At a particle, x = ∇u = z_i on a set of p, so there u = p·z_i - k_i. This gives an obstacle problem:
u ≤ h in all of R³, Δu ≥ -1/g + 4πQ δ, with equality where u < h. It has one solution, the largest lower envelope, by the standard theory of variational inequalities.
On the set u < h and where D²u is invertible, Lemma 1 turns it into a static solution of the quartic plus cubic equation. Its sources sit on the image of the contact set, which contains z1 and z2 (see the remark after Proposition 3 for the rest).

**Proposition 3 (sandwich and size of the cubic correction, for the obstacle problem).** Let u be the solution of the obstacle problem above. In the unit ball (units E0 = 1) let H = u - u0 and let P[h] be the harmonic extension of h from the unit sphere. Then

h ≤ H ≤ P[h] in the ball, and u = h outside the ball.

H is harmonic near p = 0. If g a ≤ 0.05 (that is a ≤ 0.15 r34), its l = 2 coefficient c2 satisfies |c2 - (5/16) a s| ≤ 460 g a². So the relative correction of the quadrupole amplitude is O(a/r34), without logarithms.

*Proof.* (Lower bound.) Put w = h + u0 inside the ball and w = h outside. Since h is convex, Δh ≥ 0. Since u0 and ∇u0 vanish on the sphere, no surface term appears, and Δw ≥ -1/g + 4πQδ everywhere. Since u0 ≤ 0, w ≤ h.
The solution u is the largest function with these two properties, so w ≤ u ≤ h. This gives u = h outside the ball and H ≥ h inside.

(Upper bound.) In the ball ΔH = Δu - Δu0 = ν ≥ 0, and H = h on the sphere. So H ≤ P[h].

(Where contact can occur.) Write t = 1 - |p| and ζ = p·â - c0. Then h = linear + (a/2)|ζ|, so P[h] - h = (a/2) D with D(p) = 2 ∫_{ζ(q)=0} G(p,q) dA and G the Green function of the ball,
4πG = 1/R - (R² + (1-|p|²)(1-|q|²))^(-1/2), R = |p - q|. We use 4πG ≤ 1/R and 4πG ≤ (1-|p|²)(1-|q|²)/(2R³). Here 1 - |p|² ≤ 2t and 1 - |q|² ≤ 2t + 2R.
On the plane dA = 2πR dR with R from η = |ζ(p)| to 2. Hence D ≤ ∫_η^2 min(1, 2t²/R² + 2t/R) dR ≤ t (3 + 2 ln(2/max(η, 2t))).
At a contact point u = h, so -u0 = H - h ≤ (a/2) D. Also -u0 = t²(3 - t)/(6g(1 - t)) ≥ t²/(2g). Therefore contact requires
t ≤ g a (3 + 2 ln(2/max(η, 2t))).
The function t/(3 + 2 ln(1/t)) increases on (0,1] and equals 0.114... at t = 1/2. So for g a ≤ 0.05 contact occurs only at t < 1/2.

(The coefficient.) By the Lewy-Stampacchia inequality ν ≤ (Δh + 1/g) restricted to the contact set, with Δh = a δ(ζ). From H = P[h] - ∫G dν and the expansion of G for |p| < |q|,
|c2 - c2(P[h])| ≤ (1/4π) ∫ (|q|^(-3) - |q|²) dν, and |q|^(-3) - |q|² ≤ 5t/|q|³.
Bulk part: with dV = |q| d|q| dφ dq_z and |q| ≥ 1/2, it is at most (5/g) ∫ τ² dq_z with τ = g a (3 + 2 ln(2/|ζ|)). The integral is largest for c0 = 0, and it is then 2 g²a² (α² + 4α + 8) with α = 3 + 2 ln 2. This gives less than 448 g a².
Fold part: with dA = 2π|q| d|q| it is at most 5 a t*², where t* is the largest contact depth. Since t* ≤ g a (3 + 2 ln(1/(3ga))) (if t* ≥ 3ga insert this in the logarithm, and otherwise it is trivial), the fold part is at most
5 g a² · ga (3 + 2 ln(1/(3ga)))², which increases in ga on (0, 0.05] and is below 12 g a² there. The sum is below 460 g a². By Proposition 2, c2(P[h]) = (5/16) a s. ∎

**What Proposition 3 does not prove.** It is a theorem about the obstacle problem. That its solution is the physical field of two particles is an assumption of the modelling, for this reason. The source of the field π is the image of the measure (1 + gΔ_p u) dp under p → ∇u(p), in units where its total is 4π/3.
It vanishes where u < h. The part of the contact set off the plane ζ = 0 is mapped to z1 or z2, as it should be. On the part of the contact set that lies on the plane, Δu may contain a surface measure, at most aδ(ζ). There ∇u jumps from z2 to z1, so this part puts a source on the segment between the two bodies, where there is no matter.
Its share of the total is at most g a · 2πt*/(4π/3) = 1.5 g a t*, with t* ≤ g a (3 + 2 ln(1/(3ga))) from the proof above. This is O((a/r34)² ln(r34/a)). For g a = 0.05 it is below 0.026, and for g a = 0.01 below 0.0016.
It vanishes for a/r34 → 0, where Proposition 1 holds without any such source. We expect that moving this small charge to the end points changes the quadrupole amplitude by the same relative order, which is smaller than the O(a/r34) term of Proposition 3. We have not proved this, and we have not excluded that the source is really there.
So for the physical problem the error O(a/r34) is an estimate.

The constant is not sharp. A numerical solution of the obstacle problem for equal masses gives c2/(5a/16) ≈ 1 + 0.12 a/r34 for a/r34 from 0.03 to 0.5 (`src/obstacle.c`, `runs/obstacle.log`). This number is numerical, not proved.
For unequal masses the cell volumes and hence c0 also move by O(a/r34). The same estimate for l = 1 shows this, since the l = 1 coefficient gives the position of the centre of mass. For equal masses c0 = 0 exactly by symmetry.

**Proposition 4 (static modes through the quartic-cubic crossover).** Let E(r) be the monopole gradient of the quartic plus cubic theory, A E²r + B E³ = S. The static linear l-mode equation has the two exact solutions
(E(r)/E0)^l and (E(r)/E0)^(-l-1). The first is the one that decays at infinity. For r ≫ r34 it tends to (r34/r)^(l/2).

*Proof.* By Lemma 1 a static perturbation is δπ(x) = -δu(p) at p = ∇π, with δu harmonic. The harmonic functions |p|^l Y_l and |p|^(-l-1) Y_l give the claim. A direct check: with x = B y/A the mode equation of Section 3 (without the linear term, ω = 0) becomes
9(1+x) x^(2/3) (1+x)^(1/3) d/dx[ x^(4/3) (1+x)^(2/3) dφ/dx ] = l(l+1) φ, and E/E0 = (x/(1+x))^(1/3). For r ≫ r34, A E² r = S gives (E/E0)² = S/(A r E0²) = r34/r. ∎

Earlier static modes: Andrews, Chu and Trodden (arXiv:1305.2194, Section II.2.2) give the exact static Green's function about a monopole for the "maximally quartic" theory, with hypergeometric radial functions. That theory has A² = 3B, the stability bound h = 1/3 in our notation, and it includes the linear term.
For a generic quartic term they use perturbation theory (Section II.2.3). Proposition 4 covers every ratio of A and B but leaves out the linear term. They also find that the expansion about a monopole breaks down when two light bodies are close together compared with their distance from the central mass (Section III.3).

So for r ≫ a the static two-body field of the quartic plus cubic theory has an l = 2 part -(c2/a) a (E/E0)² E0 P2, with c2 from Proposition 3. It is constant in the quartic zone and falls as r34/r in the cubic zone.

## 2. Orbiting bodies: an exact radiating solution in the quartic zone

**Proposition 5.** Let S(x) be a function on Minkowski space with S_μ S^μ = 0 and S twice differentiable. Then all 3 by 3 minors e3 of the mixed Hessian of E0(t - S) vanish. In particular this holds for
S(t,x) = max over σ in [0,1] of [s_σ(t,x) - k_σ/E0], where s_σ is the retarded time of the moving segment point z_σ: t - s_σ = |x - z_σ(s_σ)|.

*Proof.* Put k_μ = ∂_μ S. Differentiating k_μ k^μ = 0 gives H k = 0 for H = ∂∂S. H is symmetric, so its image lies in the orthogonal complement k^⊥, which contains k. So H acts as zero on the line of k, as zero on the quotient by k^⊥, and its remaining part acts on the
2-dimensional space k^⊥/k. Its characteristic polynomial is that of a 2 by 2 block times λ², so e3 = e4 = 0. Each s_σ - k_σ/E0 is constant on future light cones, so its gradient is null. At an interior maximum the σ-derivative vanishes, so the gradient of the maximum equals the gradient at fixed σ and is null as well.
This uses second derivatives, and the function S of the two-body case is only C¹. It is smooth in the three open regions σ = 0, σ = 1 and 0 < σ < 1. At the two hypersurfaces between them, away from the segment, its second derivatives jump and its first derivatives are continuous, because the gradient at fixed σ depends continuously on (t,x) through the maximiser σ.
The operator e3 is a divergence, e3 = (1/3)∂_μ(C^{μν}∂_νπ), where C is quadratic in second derivatives and is itself divergence free. The weak form of this identity for C¹ functions with bounded second derivatives (C^{1,1}) has no surface term: π is the limit of smooth mollifications with bounded second derivatives that converge almost everywhere, so e3 of them converges boundedly to the pointwise e3.
Hence e3 = 0 holds almost everywhere and also as a distribution off the worldsheet of the segment. ∎

The vanishing of the minors when the gradient depends on two parameters only is known (Fairlie, arXiv:1102.1594, eq. 7 to 20, and arXiv:1212.6972, Section 4). New here is the choice of S and its use:

- For v → 0 the field E0(t - S) is the field of Proposition 1, because S → t - min_σ[|x - z_σ| + k_σ/E0].
- For r ≫ a it is E0 r + φ with φ = -h_E(n, u), u = t - r, where the segment is taken at time u. So the near-zone quadrupole goes over into an outgoing wave with constant amplitude. The effective one-dimensional propagation in the quartic zone was noted in arXiv:1212.5212 (eq. 104).

**The source on the moving bodies and on the worldsheet.** For v = 0 Proposition 1 gives the exact charges. For v > 0 we use a symmetry argument, not a proof. Expand S in the velocities. The term linear in the velocities changes the charge of particle i, and the charge per length on the segment, by a scalar that is linear in the velocity of the segment points and depends otherwise only on â.
The only such scalar is velocity·â, and it is zero for circular orbits. So the charges should be right up to O(v²).

Numerical test (claim 1 of `verify.py`). The charge is the flux of the current J^μ = (1/3)C^{μν}∂_νπ through a sphere of radius 0.3a that moves with particle 1. The sphere cuts the segment. For c0 ≠ 0 the current has a delta part there, because the gradient runs around a loop at the segment.
With A the area of this loop in the plane orthogonal to the worldsheet, this part is -A c0/(3γ). At v = 0 we have A = π(1 - c0²), the regular part gives the fraction (1 - c0)/2 and the delta part gives -c0(1 - c0²)/4. The sum is (2 - 3c0 + c0³)/4, as it must be.
The relative error of the charge, divided by v², is:

| c0 | v = 0.1 | v = 0.2 |
|---|---|---|
| 0 | 0.31 | 0.25 |
| 0.35 | 0.63 | 0.63 |
| 0.7 | 1.87 | 1.80 |

So the error is quadratic in v in these cases, and for c0 = 0.7 its coefficient is almost 2. (Changes of the resolution and of the radius of the sphere to 0.15a move these numbers by up to about 0.4.)

**Error in the far field, O(v²) in the power (symmetry argument).** The first correction to φ at infinity is the time derivative of a quadratic form, E0 (n·z)(n·ż). It is odd under time reversal, while the leading term is even. In the l = 2 Fourier component the two are 90 degrees out of phase, so the power changes only at O(v²).

## 3. Propagation from the quartic zone to infinity

Write π = π0(r) + φ. The linear equation for the (l, ω) part is
(r²K_rr φ')' + ω² r² K_tt φ - l(l+1) K_O φ = 0, with
K_rr = 1 + 2Ay + 3By², K_tt = 1 + r^(-2) (r³(Ay + 3By²))', K_O = (r²K_rr)'/(2r).
(For radial dependence these follow from e2 = p² + 2p(π_rr - π_tt) + π_tr² - π_tt π_rr and e3 = p²(π_rr - π_tt) + 2p(π_tr² - π_tt π_rr), p = π_r/r.) With r y' = -3(y + Ay² + By³)/K_rr one finds
K_rr K_O = 1 + Ay + (A² - 3B)y² and K_rr K_tt = 1 + 2Ay + (3A² - 6B)y² + 6AB y³ + 9B² y⁴. Both are positive for A² ≥ 3B. The energy flux through a sphere is (3/2) ∫ r² K_rr φ_t φ_r dΩ up to sign (Section 0), and it is the same at all radii for each (l, m).

**Definition of T.** At r = 0 the indicial exponents are 0 and 1, so the outgoing solution φ_ω has a finite value φ_ω(0). It is not zero, because a solution with φ(0) = 0 is real up to a factor and carries no flux.
T is the flux r²K_rr Im(φ* φ') divided by its value 3B E0² ω |φ_ω(0)|² for the pure quartic wave φ(0) e^(iωr). We use l = 2, ω = 2Ω.

**Lemma 2 (T → 1).** There is a constant C, the same for all A² ≥ 3B, with |T^(-1/2) - 1| ≤ exp(C/(ω r34)) - 1.

*Proof.* Let c² = K_rr/K_tt, dθ = dr/c, Z² = r²(K_rr K_tt)^(1/2) and ψ = Zφ. Then ψ_θθ + ω²ψ = Vψ with V = Z_θθ/Z + l(l+1)K_O/(r²K_tt). Use units r34 = E0 = B = 1, so A = 1. Let the linear term have coefficient h in (0, 1/3].
All functions are rational in y and h, apart from r = (hy + y² + y³)^(-1/3). For y ≥ 1 they are analytic in 1/y and h up to 1/y = 0, with Z² → 3, so V is bounded there, uniformly in h.
For y ≤ 1 the functions K_rr, K_rr K_O = h² + hy + (1-3h)y² and K_rr K_tt = h² + 2hy + (3-6h)y² + 6y³ + 9y⁴ are polynomials with non-negative coefficients, since h ≤ 1/3. So their first two logarithmic derivatives in ln y, and with r y' also those in ln r, are bounded uniformly in h.
Since 3 - 6h ≥ 1, K_rr²/(K_rr K_tt) and its inverse are bounded, and so is K_O/K_tt. Hence c and 1/c are bounded and |V| ≤ C'/r². Hence ∫|V|dθ ≤ C uniformly.
The Volterra equation for the outgoing solution ψ = e^(iωθ)(1 + ε) gives |ε| ≤ exp(∫|V|dθ/ω) - 1. The flux of ψ is ω, and T = 1/|1 + ε(0)|². ∎

Numerically ∫|V|dθ is 3.39 at h = 1/3 and 1.68 at h = 10^(-6) (`runs/potential.log`, not used in the proof).

**Lemma 3 (T for Ω r34 → 0, Ω r3 → ∞).** T = C2 (Ω r34)^(3/2) (1 + o(1)) with C2 = (2π/(3Γ(5/4)²)) (√3/2)^(5/2).

*Proof.* Let χ be the real solution with χ(0) = 0 and r²K_rr χ' = 1 at r = 0. At large r, Zχ → X^(1/2) sin(ωθ + const). The outgoing wave Zφ = e^(iωθ) has flux ω. The Wronskian r²K_rr(φχ' - φ'χ) is constant. At r = 0 it is φ_ω(0), and at infinity its modulus is ωX^(1/2).
So |φ_ω(0)|² = ω²X and T = 1/(3B E0² ω² X). We evaluate X in three steps. Put ρ = ωr.

Units: r34 = E0 = B = A = 1, and h = (r34/r3)^(3/2) → 0 is the coefficient of the linear term. Write L = r²K_rr and K = 6K_O. C denotes constants that do not depend on h, ω, ρ1 and ρ0. The index h or 0 says whether the linear term is kept.

Step 1, 0 ≤ r ≤ R = ρ1/ω with ρ1 ≤ 1. First let ω = 0, so (L f')' = K f with f(0) = 0 and (L f')(0) = 1. Here L(0) = 3 for every h.

(a) Coefficients. Let y_h and y_0 be the solutions of hy + y² + y³ = r^(-3) for the given h and for h = 0. Then |y_h/y_0 - 1| ≤ C h/y_0, and 1/y_0 ≤ C max(r, r^(3/2)). From the formulas for K_rr and K_rr K_O, L_h/L_0 and K_h/K_0 lie between e^(-δ) and e^δ with δ(r) = C h max(1, r^(3/2)). (The term -3hy² in K_rr K_O gives the constant part of δ.)

(b) r ≤ 1. Here L and K are bounded and L ≥ 1/C. The integral equation f = ∫_0^r (1 + ∫_0^t K f)/L dt and the Gronwall inequality give f_h/f_0 = 1 + O(h) and L_h f_h'/(L_0 f_0') = 1 + O(h).

(c) 1 ≤ r ≤ R. The function q = L f'/f solves q' = K - q²/L. Fix r and put δ = δ(r), which bounds δ on all of (0, r]. The function Q = e^δ q_0 satisfies Q' = e^δ K_0 - Q²/(e^δ L_0) ≥ K_h - Q²/L_h. Near 0 we have q_h ~ 3/r and Q ~ 3e^δ/r, so Q > q_h there. By comparison q_h ≤ e^δ q_0 on (0, r].
In the same way q_h ≥ e^(-δ) q_0. So f'/f = q/L changes by a factor between e^(-2δ(r)) and e^(2δ(r)) at every r. By Proposition 4 f_0'/f_0 ≤ C/r. Integration from 1 to r gives |ln(f_h/f_0)| ≤ C h + C h ∫_1^r t^(1/2) dt ≤ C h (1 + R^(3/2)) as long as δ(R) ≤ 1.
Since h R^(3/2) = (ρ1/(ωr3))^(3/2), this tends to 0, for the function and for its logarithmic derivative.

(d) ω > 0. With χ = f_h m, m solves m' = -(ω²/(L f_h²)) ∫_0^r t²K_tt f_h² m dt, m(0) = 1. While m > 0 it decreases, so 0 < m ≤ 1. Since f_h and L increase (L' = 2rK_O > 0) and K_tt ≤ C K_rr, we get |m'| ≤ ω² C r L f_h²/(L f_h²) = Cω² r. Hence |m - 1| ≤ Cρ1² and |r m'/m| ≤ Cρ1² for small ρ1, so m stays positive.

(e) Without the linear term Proposition 4 gives f_0 = b[(E/E0)^(-3) - (E/E0)²] with b = r34/(5B E0²), because E/E0 = 1 - r/(3r34) + ... and r²K_rr = 3B E0² at r = 0. For r ≫ r34, f_0 = b (r/r34)^(3/2)(1 + o(1)) and r f_0'/f_0 → 3/2.
Together: at r = R, χ = b (R/r34)^(3/2)(1 + O(ρ1²) + o(1)) and r χ'/χ = 3/2 + O(ρ1²) + o(1), where o(1) tends to 0 for ωr34 → 0 and ωr3 → ∞ at fixed ρ1.

Step 2, ρ1 ≤ ρ ≤ ρ0. Fix ρ1 and ρ0. In this range r34/r ≤ ωr34/ρ1 → 0 and r/r3 ≤ ρ0/(ωr3) → 0. So K_rr, K_tt and K_O, divided by 2A(S/A)^(1/2) ω^(3/2), converge uniformly to those of the cubic zone: y = (S/A)^(1/2) r^(-3/2), K_rr = 2Ay, K_tt = (3/4)K_rr, K_O = (1/4)K_rr.
By continuous dependence of a linear first-order system for (χ, Lχ') on its coefficients and its initial values, χ/(b(ωr34)^(-3/2)) converges uniformly, with its derivative, to a solution of the limit equation (ρ^(1/2)φ')' + (3/4)ρ^(1/2)φ - (3/2)ρ^(-3/2)φ = 0.
This equation has the solutions ρ^(1/4) J_{±5/4}(√3ρ/2). Normalise them as F = ρ^(3/2)(1 + O(ρ²)) and G = ρ^(-1)(1 + O(ρ²)). The data at ρ1 are ρ1^(3/2)(1 + O(ρ1²)) and logarithmic derivative 3/2 + O(ρ1²), so the limit is αF + βG with α = 1 + O(ρ1²) and β = O(ρ1^(9/2)).
In terms of r, F is r^(3/2)ω^(3/2) times the normalised Bessel function, so χ ≈ b r34^(-3/2) Γ(9/4) (2/κ)^(5/4) r^(1/4) J_{5/4}(κr) with κ = (√3/2)ω.

Step 3, ρ ≥ ρ0. As in Lemma 2, |V| ≤ C/r², so ∫|V|dθ/ω ≤ C/ρ0 and the amplitude (ψ² + ψ_θ²/ω²)^(1/2) of ψ = Zχ is constant up to the factor 1 + O(1/ρ0). At ρ0 it is the amplitude of the limit solution, which differs from the envelope of αF + βG by O(1/ρ0).
So for fixed ρ1 and ρ0, limsup and liminf of X divided by the value below are both 1 + O(ρ1²) + O(1/ρ0). X does not depend on ρ1 and ρ0. Let ρ1 → 0 and ρ0 → ∞.

The envelope of J_ν(κr)² is 2/(πκr), and Z² = √3 (AS)^(1/2) r^(1/2) in the cubic zone. So X = (4/(πω)) (AS)^(1/2) b² r34^(-3) Γ(9/4)² (2/κ)^(5/2).
Insert (AS)^(1/2) = B E0² r34^(-1/2), b, Γ(9/4) = (5/4)Γ(5/4) and κ/2 = (√3/2)Ω. Then T = (4π/(3Γ(5/4)²)) r34^(3/2) (κ/2)^(5/2)/ω = (2π/(3Γ(5/4)²)) (√3/2)^(5/2) (Ω r34)^(3/2). ∎

## 4. Luminosity

In the quartic zone r²K_rr = 3B E0² = 2E0²/(3Λ4⁶), so the flux (3/2)r²K_rr φ_u² gives P = (E0²/Λ4⁶) ∫ φ_u² dΩ for outgoing waves. For a circular orbit P2(n·â(u)) = const + (3/4) sin²ϑ cos(2Ωu - 2ϕ) + (terms constant in u). Hence
∫<φ_u²>_{l=2} dΩ = ((5/16)E0 a s)² · (3/4)² · (2Ω)² · (1/2) · (32π/15) = (15π/64) s² E0² v². This gives P2 = (15π/64) s² E0⁴ v²/Λ4⁶ for T = 1, and the factor T for the rest of the way. With E0³ = 3MΛ4⁶/(8πM_Pl) this is the main result.

**Independent check.** `verify.py` evaluates E0(t - S) on a sphere of radius 10⁴a from the retarded segment alone, projects it on Y22 and computes the power. For c0 = 0, 0.35 and 0.7 the result agrees with (15π/64)s²E0⁴v²/Λ4⁶ to better than 10⁻³ at v = 0.01 and 3·10⁻³ at v = 0.1. So the O(v²) correction of the far field is small in these cases.

**All multipoles, equal masses, Ω r34 ≫ 1.** φ = -(E0 a/2)|n·â(u)| gives ∫<φ_u²>dΩ = (π/3)E0²v². So P_tot = (π/3)E0⁴v²/Λ4⁶, and the quadrupole carries the fraction 45/64. The sum over l is finite.
In linear theory with point sources every l contributes equally up to a large cutoff (arXiv:1212.5212, Sections 3.2 and 6). The joint nonlinear field removes this: its angular profile is the Lipschitz function |n·â|, whose multipoles decay.

**Ratio to the free field, equal masses.** P2_KG = (2π/5)S²a⁴Ω⁶, which for a Kepler orbit with M = 8πM_Pl²a³Ω² is (1/45)(M/a)v⁸, as in eq. 5 of arXiv:2402.05898. The ratio does not depend on the normalisation of the flux:
P2/P2_KG = (675/256)(a/r4)² v^(-4) T.
For Ω r34 ≫ 1 this is (675/256)(a/r4)² v^(-4). For Ω r34 ≪ 1 ≪ Ω r3 it is 4.69... · r34 a^(1/2) r3^(-3/2) v^(-5/2).

**Small mass ratio, and the overestimate of linear theory at equal masses.** For m1/M = η → 0 one finds s → 16η/3, and the amplitude becomes (5/3)η E0 a. This is the l = 2 amplitude of a single light source of strength ηM at the distance a from a fixed monopole of strength M. So the formula goes over into linear theory with one source.

- If this single-source formula is used at m1 = m2 with ηM replaced by the reduced mass M/4, the amplitude corresponds to s = 4/3 in place of 1, and the power is too large by 16/9.
- If both bodies are put as linear sources on the monopole M at the common centre of mass, each at distance a/2, the amplitude is (5/3)(1/2)E0 a, which corresponds to s = 8/3. The power is then too large by 64/9.
- For small η the second recipe is wrong by a factor 4 in the power for even l. The heavy body sits at the distance ηa from the centre of mass, and its linear source is ηa·M, as large as that of the light body. But the field of a slightly displaced heavy body is E0|x - z2|, whose first-order change is a pure l = 1 term. Its l = 2 part in the linear recipe is spurious.

**Comparison with the coefficients of arXiv:1212.5212.** That paper computes the power by linear theory about the monopole. Its conventions are these. Its static equation (eq. 13) has the cubic term 2E³/Λ4'⁶, so its scale is Λ4'⁶ = 9Λ4⁶, and Λ3 is the same. It uses r*3 = (M/(16M_Pl))^(1/3)/Λ3 and r*4 = (M/(16M_Pl))^(1/3)Λ3³/Λ4'⁴. Hence
r*3 = (9π/8)^(1/3) r3 = 1.523... r3, r34 = (18/π)^(1/3) r*4 = 1.789... r*4, r4² = 0.7115... r*3^(3/2) r*4^(1/2).
Let μ be the reduced mass and m1 ≪ m2. Inserting s = 16μ/(3M) in the main result gives

P2 = (5/(24π)) (μ/M_Pl)² v² T/r4².

- Ordering r34 ≪ 1/Ω ≪ r3. Our result is P2 = 0.3969 (μ/M_Pl)² v² Ω² (Ωr*4)/(Ωr*3)^(3/2). Their eq. 102 has the same scaling and evaluates to the coefficient 0.1248 (printed as 0.1 in eq. 103). The ratio 3.181 is exactly (16/9) r34/r*4. It has one origin: they match φ and φ' at the sharp radius r*4, which gives the factor 4/5 for the growing static mode that goes over from r to r^(3/2) (the function χ of Lemma 3, whose square divides the power).
  The exact static mode of Proposition 4 gives 3/5 in that place and has the radius r34. So both scalings agree, and the coefficient of the smooth crossover is the one given here.
- Ordering 1/Ω ≪ r34. They treat one scale, Λ3 = Λ4' and r* = r*3 = r*4. Our formula evaluated there is P2 = 0.0932 (μ/M_Pl)² v²/r*². Their eq. 57 for l = |m| = 2 gives 0.7958 in the same units, a factor 8.54 more. This factor is 12 r4²/r*². It contains the factor (1 + (-1)^m)² = 4 of their sum over two linear sources (see the third point above), and 3r4²/r*² = 2.13 from the normalisation of the mode, for which the exact value is Z² = 3r4² in the quartic zone.
  Their eq. 83 has the same scaling. Read with the sum of eq. 82, its prefactor gives 1.59, twice the value from eq. 57. We did not find the reason for this factor 2, and we use eq. 57.
- The one-scale case Λ3 = Λ4' violates the stability condition, which reads 2Λ4'⁶ ≥ 27Λ3⁶ in their notation. This is the sign condition in their eq. 31. So the second comparison is one of formulas, not of a stable physical case.

What is new beyond these coefficients is the nonlinear joint field for comparable masses (the factor s and the finite multipole sum), and T, which is exact between and beyond the two orderings.

## 5. Nonlinear propagation outside the quartic zone

**Status: derived and tested numerically, not proved.** The transport equation is a formal leading-order reduction for Ωr ≫ 1. Exact are only its algebra (the closed form of G and the signs of its coefficients) and the solution formulas R1 and F1 of the reduced equation. The reduction was tested against a numerical solution of the full second-order equation for l = 0 (claim 5 of `verify.py`, agreement to 0.11 percent at ω = 10 and 3·10⁻⁶ at ω = 100 in units 1/r34).
Statements about crossing characteristics concern the leading-order equation only.

Proposition 5 is special to the quartic zone. Further out the wave speed c differs from 1 and the quadratic terms in φ accumulate. This was the open risk in the linear theory (arXiv:1212.5212, eq. 80 and 81).

**Transport equation.** Insert φ = φ(t - θ(r), r, n) in the equation and keep, for Ωr ≫ 1, the leading terms at first and second order in φ. The linear terms give -2(K_rr/c)[w_r + (1/2)(ln(r²K_rr/c))' w] with w = φ_u. The quadratic terms give G w w_u with
G = A[-2(1/c² - 1)/(cr) - c'/c²] + 3B[-2y(1/c² - 1)/(cr) - 2y c'/c² + 2(y + r y')/(cr)].
So W = Zφ_u obeys W_r = β W W_u, β = cG/(2K_rr Z). In the quartic zone c = 1 and y + r y' = 0, so G = 0, in agreement with Proposition 5.
In units A = B = 1 (linear coefficient h = (r34/r3)^(3/2)), c r G = y 𝒩(y,h)/((h + 2y + 3y²)² K_rr K_tt) with
𝒩 = (7h³ - 12h⁴) + (36h³ + 10h²)y + (324h³ - 3h² + 13h)y² + (144h² + 30h + 6)y³ + (39 + 81h - 756h²)y⁴ + (144 - 756h)y⁵ + (27 - 324h)y⁶.
For 0 < h ≤ 1/12 all coefficients are non-negative, so β ≥ 0 at every radius if r3 ≥ 12^(2/3) r34 = 5.24... r34.
For 2.08... r34 = 3^(2/3) r34 ≤ r3 < 5.24... r34 the last coefficient is negative, and β < 0 close to the source. Numerically (h = 1/3, 0.2 and 0.12 in `verify.py`) β is negative only for r < 1.1 r34, and the accumulated ∫β dr there is at most 4 percent of τ(∞) in size.
In this range of r3/r34 the fold is compressive in that inner zone, and the fan argument below does not apply there. The size O(N) of the correction is then only an estimate. The quoted constants of N are for r3 ≫ r34 and are not affected.

**Solution.** With τ = ∫β dr, W(u) is carried along u = u0 - τ W0(u0). The flux ∫W²du in each direction is conserved as long as no characteristics cross. At the angles where n lies on the fold, φ_u jumps downwards as u grows. For β ≥ 0 at every radius, that is for r3 ≥ 5.24 r34, such a jump opens into a fan and makes no shock.
The smooth parts steepen, and characteristics first cross when N = τ(∞) max W0_u reaches 1. For equal masses and r3 ≫ r34:

- Ω r34 ≫ 1: N = 0.182... · aΩ² r3 (r3/r34)^(1/4). The quadrupole power is multiplied by R1(N) = [ (1/π) ∫_0^π sin⁴ϑ C(N sinϑ) dϑ ]², C(x) = ∫_{-π/2}^{π/2} cos(2α - 2x sinα) cosα dα + sin(2x)/x. R1 = 1 + (16/15)N + O(N²).
- Ω r34 ≪ 1: N = 0.3419... · T^(1/2) aΩ² r3 (r3/r34)^(1/4) ∝ aΩ(Ωr34)^(1/2)(Ωr3)^(5/4). The wave is a pure sinusoid at the start, and the factor is F1(N) = [ (15/16) ∫_0^π sin⁵ϑ · 2J1(N sin²ϑ)/(N sin²ϑ) dϑ ]² = 1 - (4/21)N² + ...

Derivation of the factors: the 2Ω Fourier coefficient of W at time τ is an integral over u0, c_2 = (1/(4πi))∫ e^(-2iα(α0)) dW, which includes the fan. For W0 = sinα on |α| < π/2 (period π) this gives C. For W0 = sin 2α it gives the Bessel-Fubini coefficient 2J1(N)/N. The projection on Y_22 ∝ sin²ϑ gives the ϑ integrals.
The constants: in the cubic zone c² = 4/3, G = A/(2cr), β = 1/(8 r y Z) with Z² = √3 r²Ay, and ∫_0^∞ β dr = 2.217... · r3^(5/4)/(8·3^(1/4)) in units E0 = B = r34 = 1 for h → 0 (quadrature). For Ωr34 ≫ 1, N = τ Z(0) E0 aΩ²/2, and for Ωr34 ≪ 1, N = 2Ωτ · 2Ω T^(1/2) Z(0)(15/64)E0 a s, with Z(0)² = 3B E0².

**Meaning.** At fixed Ω, r34 and r3 we have N ∝ a, so N → 0 in the limit a → 0 and the main result is the leading term. The chain a ≪ 1/Ω ≪ r_V alone does not make N small. This is an extra condition and we state it openly.
For 0 < N < 1 the two factors above give the correction in the two limits. If N > 1, the characteristics of the leading-order equation cross at a finite radius, where N(r) = (3^(1/4)/20) aΩ² r (r/r34)^(1/4) = 1 (equal masses, Ωr34 ≫ 1, r34 ≪ r ≪ r3). Whether the full equation forms a singularity there is not shown. Within the leading-order equation the total power up to this radius is P_tot, and beyond it the classical expansion used here makes no prediction.

**Relation to arXiv:1611.05038.** That paper finds that pure Galileons have no caustics for simple waves on flat space without a background, where the wave speed is 1. Here the static field makes c depend on φ_r/r, so the waves are not simple waves of that kind, and the two results do not conflict.

**Why folds should not spoil the estimate.** e2(φ,φ) is a double divergence of products of first derivatives, e2 = (1/2)∂_μ∂_ν(η^{μν}(∂φ)² - ∂^μφ ∂^νφ). When it is projected on a smooth function of angle and time, the angular and time derivatives act on that function. Only bounded first derivatives of φ remain, so the delta functions of φ_uu at the fold never appear squared.

## 6. Size of the neglected terms

These are estimates of the order, not proved bounds, except where a proposition is named.

| Neglected effect | Where | Relative size in P2 |
|---|---|---|
| possible source on the segment in the obstacle solution | r ~ a | O((a/r34)² ln(r34/a)) of the charge, effect on P2 expected to be of the same order, not proved |
| cubic term in the two-body zone | r ~ a | O(a/r34). Proposition 3 proves it for the obstacle problem |
| linear term in the two-body zone, end regions | r ~ a | O((a/r4)²), the ratio y/(By³) at r = a |
| linear term in the two-body zone, slab between the bodies | r ~ a | O(h a/r34) = O(a r34/r4²) with h = (r34/r3)^(3/2), see below |
| finite distance, h_E replaced by its limit | a ≪ r | O(a/r), zero in the overlap limit |
| velocities of the bodies | near zone, far field | O(v²), symmetry argument and numerical test, Section 2 |
| quadratic terms at the crossover and beyond | r ≥ min(r34, 1/Ω) | O(N), or O(N²) for Ωr34 ≪ 1, Section 5 |
| quadratic static terms at r ~ r34 for Ωr34 ≪ 1 | r ~ r34 | O((a/r34)²) |
| linear propagation including all angular terms | all r | none, T is exact |

The slab entry. In the slab the leading Hessian has one non-zero eigenvalue, of order E0/a, so e2 and e3 vanish there at leading order. The two other eigenvalues ε come from the cubic term and are of order A/B = E0/r34. In the full equation e1 + A e2 + 3B e3 = 0 all three terms contain the large eigenvalue once.
Divided by it they are of order 1, Aε and Bε². So the linear term changes ε by a relative amount of order 1/(Aε) = B/A² = h, with no factor a/r34. The change of the gradient over the distance a is then of order aεh = E0 h a/r34, and this is the relative change of the amplitude. It is larger than (a/r4)² by the factor r34/a.
Since h ≤ 1/3 for a stable background, it stays inside the total O(a/r34) of Section 0. This is an estimate, not a proof.

Overlap: for a ≪ r ≪ min(1/Ω, r34) the field of Section 1 is E0 r - h_E(n), and the l = 2 solution of Section 3 that is outgoing at infinity equals its value at r = 0 up to O(r/r34) + O(Ωr). Both describe the same function, which fixes the amplitude φ_ω(0) = -(5/16)E0 a s (times the angular factor).

## 7. Comparison with the measured exponent -2.07

The simulation (arXiv:2402.05898) has r_v = 20a by its eq. 14 (r_v = 1.523 r3), v = 0.2 and couplings κ3 = 1.70·10⁵, κ4 = 1.35·10⁹. In the notation above these couplings give r3 = 13.12a and r34 = 1.07a, so h = 0.0234 and Ωr34 = 0.21, Ωr3 = 2.6. (The quartic and cubic terms are then equal at 0.85a. The paper quotes 1.67 for this radius. The value 0.85a is 1.70 in units of a/2. We infer that the quoted number is in such program units. The paper does not say so. The effect of the other reading is given below. The value r3 = 13.12a follows from the rounded κ3. From r_v = 20a one gets 13.13a.)
So neither Ωr34 ≫ 1 nor Ωr3 ≫ 1 holds. The run sits in the crossover between the exponent -5/2 and the unscreened exponent 0, and a/r34 is not small.

The nonlinear parameter is not negligible there either. With the constant of Section 5, N = 0.18 at v = 0.2. If the formula R1 for Ωr34 ≫ 1 is used, P2 rises by 17 to 18 percent. If the formula F1 for Ωr34 ≪ 1 is used (N = 0.13), P2 falls by about 0.3 percent. The run lies between these limits, so an effect of up to about 18 percent is possible. It grows with v and is not included in the exponents below.

The exponent d ln(P2/P2_KG)/d ln v = -4 + d ln T/d ln Ω does not depend on the v-independent amplitude correction of Proposition 3. At fixed r34/a and r3/a the formula gives these least-squares fits over a window of v:

| range of v | outgoing wave | boundary condition of the simulation at 25a |
|---|---|---|
| 0.10 to 0.20 | -1.99 | -2.18 |
| 0.10 to 0.30 | -2.22 | -2.30 |
| 0.143 to 0.286 | -2.45 | -2.39 |

and these slopes between two values of v:

| range of v | outgoing wave | boundary condition of the simulation at 25a |
|---|---|---|
| 0.10 to 0.14 | -1.60 | -2.38 |
| 0.14 to 0.15 | -2.12 | -1.80 |
| 0.15 to 0.20 | -2.37 | -2.08 |
| 0.20 to 0.30 | -2.54 | -2.58 |

The slope is not constant over the range. The fits vary from -1.99 to -2.45 with the window, and the boundary condition changes them by up to 0.19. So the formula does not predict -2.07 to better than about ±0.3. If κ3 and κ4 (or Λ3 and Λ4) are held fixed instead, the range 0.1 to 0.3 gives -2.10 (or -1.90).
If the number 1.67 is instead taken literally as the radius 1.67a (so r34 = 2.10a at the same r3), the three fits of the first table become -2.01, -2.36 and -2.67 for the outgoing wave. The reading changes the exponents by up to 0.22 but not the conclusion.
The text of the paper does not give the range of v or state which parameters were held fixed. This is a consistency statement about parameters outside the regime of the formula, and not a fit.
Our reading is that -2.07 is compatible with a crossover value. It is not the exponent of the quartic zone, which is -4, and not that of the ordering r34 ≪ 1/Ω ≪ r_V, which is -5/2.

Test on a case with known range: the cubic simulations (arXiv:1808.02165) list their values of Ω and r_v. The same T with r34 → 0 gives the exponents -2.44 in Ω and -1.445 in r_v. The measured ones are -2.49 and -1.44. The absolute ratios there are lower than the analytic formula (eq. 7 of that paper times our crossover correction) by a nearly constant factor of about 3.4. We do not explain this factor.

What the formula does not reproduce: with the leading near field it gives P4/P2 = 0.044 at v = 0.2, while the fitted law l^(-9.41) of the paper means 0.0015. The sources there have width a/6 and a/r34 = 0.93, so the leading near field is not accurate for the higher multipoles.
