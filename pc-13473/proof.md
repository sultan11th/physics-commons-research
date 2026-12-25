# A completely isolated Liouville torus of a real entire Hamiltonian

## 0. Setting and results

Phase space: T^d x R^d with T = R/Z, coordinates (θ, I), and equations θ' = ∂H/∂I, I' = -∂H/∂θ. The Hamiltonian vector field of H is X_H.
T0 = T^d x {0}. |.| is the Euclidean (or Hermitian) norm. I(x) is the action part of a point x.
"Entire" means: H extends to a holomorphic function on C^d x C^d that is 1-periodic in each θ_j. It is real on real points.
D_N = {(θ,I) in C^d x C^d : |Im θ| <= N, |I| <= N}.

A set S is invariant if for every x in S the maximal orbit of x lies in S. The flow of the limit Hamiltonian may be incomplete. This does no harm:
an orbit that stays in a compact set is defined for all time.

A set is residual if it contains a countable intersection of dense open sets. By Baire's theorem a residual subset of R^d is dense.

**Theorem A.** Let d >= 3. There is a residual set Ω_d in R^d such that every ω in Ω_d is rationally independent and Liouville, and has the following
property. For all R >= 1 and ε > 0 there is a real entire Hamiltonian H with |H - ω·I| < ε on D_R and H = ω·I + O(|I|^2) at T0, uniformly in θ, such that
every nonempty compact invariant set of H contains T0.

**Theorem B.** Let d = 2. The same holds with "real entire" replaced by "C^∞", with |H - ω·I| < ε in the C^R norm on {|I| <= R}, and with
H - ω·I vanishing to infinite order on T0.

**Corollary C.** Let H be as in Theorem A or B.
1. T0 is invariant with motion θ(t) = θ(0) + tω. It is the only invariant torus, of any dimension and anywhere in phase space, whose flow is conjugate to
   a rationally independent translation. In particular T0 is completely isolated. There is no equilibrium and no periodic orbit.
2. If a forward or backward half-orbit is bounded in I, then it accumulates on every point of T0.
3. Every orbit with H ≠ 0 is unbounded in I in forward time and in backward time (within its maximal interval of existence). This holds for Lebesgue almost
   every initial point.

Theorem A answers both parts of the question with yes: part (b), and hence part (a). Theorem B adds part (a) for d = 2.

The proof is an approximation by conjugation. Section 1 gives the building blocks, Section 2 the stability of the escape property,
Section 3 one step, Section 4 the induction, Section 5 the conclusion.

## 1. Building blocks

For a nonzero integer vector k let π_k I = I - (I·k) k / |k|^2.

**Lemma 1 (entire block, d >= 2).** Let C be real and F = C (π_k I · π_k I) sin(2π k·θ). The flow of F is complete, and its time-1 map is

  φ_{k,C}(θ, I) = ( θ + 2C sin(2π k·θ) π_k I ,  I - 2πC (π_k I · π_k I) cos(2π k·θ) k ).

It is symplectic, entire with entire inverse φ_{k,-C}, and it is the identity on T0. If w·k = 0 then w·I o φ_{k,C} = w·I.

*Proof.* The equations are θ' = 2C sin(2π k·θ) π_k I and I' = -2πC (π_k I·π_k I) cos(2π k·θ) k. Since k·π_k I = 0, the phase k·θ is constant along orbits.
Since π_k k = 0, the vector π_k I is constant too. So the right-hand sides are constant along each orbit, and the flow at time t is linear in t. At t = 1 this is
the formula. The formula is entire and commutes with integer translations of θ because k is an integer vector. The time -1 map is the formula with -C. A time-1 map of a
Hamiltonian flow is symplectic. At I = 0 both right-hand sides vanish. If w·k = 0, then (w·I)' = 0. ∎

**Lemma 2 (escape, d >= 3).** Let w in Q^d be nonzero, and let e, M > 0. There are two independent integer vectors k, k' orthogonal to w. For C large enough the map
φ = φ_{k,C} o φ_{k',C} satisfies
- (i) w·I o φ = w·I,
- (ii) for every I* there is θ with I(φ(θ,I*)) = I*,
- (iii) for every I* with |I*| >= e there is θ with |I(φ(θ,I*))| > M.

*Proof.* The orthogonal complement of w is a rational subspace of dimension d - 1 >= 2, so k and k' exist. (i) is Lemma 1.
Let c be the minimum over unit vectors v of max(|π_k v|, |π_{k'} v|). Then c > 0, because π_k v = 0 = π_{k'} v would make v parallel to both k and k'.

Fix I*. Put s = k'·θ. After φ_{k',C} the action is

  J(s) = I* - 2πC |π_{k'} I*|^2 cos(2πs) k',

and the phase of the second map is t = k·θ + 2C sin(2πs) k·π_{k'} I*. After φ_{k,C} the action is

  I(s,t) = J(s) - 2πC |π_k J(s)|^2 cos(2πt) k.

Since k and k' are linearly independent, θ -> (k'·θ, k·θ) maps R^d onto R^2. The map (s, r) -> (s, r + 2C sin(2πs) k·π_{k'} I*) is a bijection of R^2.
So (s,t) takes every value in R^2.

(ii) For s = t = 1/4 we get I = I*.

(iii) Let |I*| >= e. For vectors a, b we have max(|a+b|, |a-b|) >= |b|, since |a+b| + |a-b| >= 2|b|.
If |π_k I*| >= c|I*|, take s = 1/4, so J = I*, and t = 0 or 1/2. One of the two values has |I| >= 2πC c^2 |I*|^2 |k|.
Otherwise |π_{k'} I*| >= c|I*|. Take t = 1/4 and s = 0 or 1/2. One of the two values has |I| >= 2πC c^2 |I*|^2 |k'|.
So (iii) holds as soon as 2πC c^2 e^2 min(|k|,|k'|) > M. ∎

**Lemma 3 (smooth block, d = 2).** Let w in Q^2 be nonzero, and let e, M > 0. There is a C^∞ symplectic diffeomorphism φ of T^2 x R^2 that is the identity in a
neighbourhood of T0 and satisfies (i), (ii) and (iii) of Lemma 2.

*Proof.* We may assume M > e. Let k be a nonzero integer vector orthogonal to w. Let χ: R -> [0,1] be smooth with χ(s) = 0 for s <= 1/2, 0 < χ(s) < 1 for 1/2 < s < 1 and
χ(s) = 1 for s >= 1. Put A(I) = |I| χ(|I|/e). A is smooth, since it is zero near I = 0. Let F = A(I) sin(2π k·θ). The equations are

  θ' = sin(2π k·θ) ∂A/∂I,  I' = -2πA(I) cos(2π k·θ) k.

∂A/∂I is bounded and A(I) <= |I|, so the field grows at most linearly in I and the flow is complete. For |I| < e/2 the field is zero. So every time-τ map φ is a smooth symplectic
diffeomorphism that is the identity near T0. Its inverse is the time -τ map. Since w·k = 0, w·I is conserved, which is (i). As d = 2, the action of an orbit stays on the line I* + Rk.

The sets {k·θ = 0} and {k·θ = 1/2} (mod 1) are invariant, because (k·θ)' = sin(2π k·θ) k·∂A/∂I vanishes there. On the first set I' = -2πA(I)k. On the second I' = +2πA(I)k.

(ii) Write I(φ(θ,I*)) = I* + a(θ) k. The function a is continuous on T^2. It is <= 0 where k·θ = 0 and >= 0 where k·θ = 1/2. Since T^2 is connected, a has a zero.

(iii) Let |I*| >= e and x = I·k/|k|. Choose the phase 0 or 1/2 for which x moves away from 0 in the direction of the sign of x(0). (If x(0) = 0, take either.) By symmetry let x(0) >= 0 and x increasing.
The component of I orthogonal to k is constant, so |I| does not decrease. Hence |I| >= e and A(I) = |I| all the time, and
x' = 2π|k||I| >= 2π|k| max(e, x). So x >= e at time 1/(2π|k|), and x >= M at time τ_0 = (1 + ln(M/e))/(2π|k|). For τ > τ_0 we get |I| > M. This τ does not depend on I*. ∎

**The group G.** For d >= 3 let G be the group generated by all φ_{k,C}. For d = 2 let G be the group generated by the maps of Lemma 3 for all w, e, M. Every Φ in G is a
symplectic diffeomorphism, it is the identity on T0, and

(1) I o Φ^{-1} = I + O(|I|^2) at T0, uniformly in θ.

For a generator or its inverse, (1) is seen from the formula in Lemma 1, and for d = 2 it is trivial near T0. If ψ_1 and ψ_2 satisfy I o ψ_j = I + O(|I|^2), then
I o ψ_1 o ψ_2 = I o ψ_2 + O(|I o ψ_2|^2) = I + O(|I|^2). So (1) holds on G. For d >= 3 each Φ in G is entire with entire inverse. For d = 2 each Φ is the identity near T0.

For Φ in G and v in R^d put H_{Φ,v} = v·I o Φ^{-1}. Since Φ is symplectic, the flow of H_{Φ,v} is Φ o R_v^t o Φ^{-1} with R_v^t(θ,I) = (θ + tv, I). It is complete.

**Norms.** For d >= 3 let ||f||_N = sup over D_N of |f|. For d = 2 let ||f||_N be the sum over all partial derivatives of order <= N of their suprema on {|I| <= N}. All these are finite, by periodicity in θ.
There is a constant κ = κ(d) >= 1 with

(2) |X_f| <= κ ||f||_{r+1} on the real set {|I| <= r}, for every integer r >= 1.

For d = 2 this is clear. For d >= 3 apply Cauchy's estimate in each variable separately, on a disc of radius 1 around the real point. The disc lies in D_{r+1}. So κ = sqrt(2d) works.

## 2. The escape property and its stability

For n >= 1 let A_n = {1/n <= |I| <= n}, and let U_n = {|I| < 1/n} ∪ {|I| > n} be its complement. For a C^2 function H on T^d x R^d consider the property

P_n: there is T > 0 such that for every x with |I(x)| <= n there is t in [0,T] such that the orbit of x under H is defined on [0,t] and is in U_n at time t.

**Lemma 4.** Let G_0 be a C^2 function with complete flow that has P_n. There is δ > 0 such that every C^2 function H with |X_H - X_{G_0}| <= δ on {|I| <= n+1} has P_n.

*Proof.* Let T be the time in P_n for G_0. Let z_x(t) be the orbit of x under G_0. The function m(x) = max over t in [0,T] of dist(z_x(t), A_n) is continuous, and it is positive on the compact set
{|I| <= n}. So it has a lower bound μ there with 0 < μ <= 1. Let L be a Lipschitz constant of X_{G_0} on {|I| <= n+1}. It exists, because this set lifts to a convex set
in R^d x R^d and the derivative of X_{G_0} is bounded on it. Choose δ > 0 with δT e^{LT} < μ.

Let H be as stated and |I(x)| <= n. Suppose the orbit y(t) of x under H is outside U_n at every time in [0,T] at which it is defined. Then y stays in the compact set A_n, so it is
defined on [0,T]. Compare lifts of y and z = z_x with the same start. As long as |y - z| < μ <= 1, z stays in {|I| <= n+1}, and

  |y(t) - z(t)| <= ∫_0^t ( δ + L |y - z| ) ds, hence |y(t) - z(t)| <= δ t e^{Lt} < μ by Gronwall.

By continuity |y - z| < μ on all of [0,T]. But dist(z(t), A_n) = m(x) >= μ for some t in [0,T], while y(t) is in A_n. This is a contradiction. So P_n holds for H with the same T. ∎

## 3. One step

**Lemma 5.** Let Φ in G, let V be a nonempty open subset of R^d, let n, N >= 1 be integers and η > 0. There are Φ' in G, a nonempty open ball V' with closure in V, and δ' > 0 such that
- (a) ||H_{Φ',v} - H_{Φ,v}||_N <= η for all v in V',
- (b) for every v in V', every C^2 function H with |X_H - X_{H_{Φ',v}}| <= δ' on {|I| <= n+1} has P_n.

*Proof.* Choose a nonzero rational vector w in V.

*Choice of M and e.* The set Φ^{-1}({|I| <= n}) is compact. Choose M larger than |I(y)| for all y in it. Then |I(y)| > M implies |I(Φ(y))| > n. Since Φ is continuous, is the identity on T0, and T0 is
compact, there is e > 0 such that |I(y)| < e implies |I(Φ(y))| < 1/n.

*Choice of Φ'.* Take φ from Lemma 2 (d >= 3) or Lemma 3 (d = 2) for w, e, M. Put Φ' = Φ o φ. Every torus Φ'(T^d x {I*}) meets U_n. Indeed, if |I*| >= e, then (iii) gives a point y = φ(θ,I*) with
|I(y)| > M, so |I(Φ(y))| > n. If |I*| < e, then (ii) gives a point y = φ(θ,I*) with |I(y)| = |I*| < e, so |I(Φ(y))| < 1/n.

*Uniform size.* Let W = Φ'^{-1}(U_n), an open set with nonempty complement Φ'^{-1}(A_n). Let Q be the image of Φ'^{-1}({|I| <= n}) under the projection to I. Q is compact.
The function g(I*) = max over θ of dist((θ,I*), complement of W) is continuous and positive on Q. Let r > 0 be a lower bound of g on Q. So for each I* in Q there is θ* such that
(θ, I*) is in W whenever |θ - θ*| < r.

*Choice of v_0.* Rationally independent vectors are dense in R^d. For a rationally independent v_0 the orbit {t v_0 : t >= 0} is dense in T^d. By compactness there is T > 0
such that {t v_0 : 0 <= t <= T} is r-dense in T^d (every open ball of radius r contains a point of it). The same holds for {θ + t v_0 : 0 <= t <= T} for every θ.
So H_{Φ',v_0} has P_n with this T: if |I(x)| <= n and Φ'^{-1}(x) = (θ,I*), then I* is in Q, the point (θ + t v_0, I*) is in W for some t in [0,T], and the orbit of x is in U_n at this t.

*Choice of δ' and V'.* Let δ be the number of Lemma 4 for G_0 = H_{Φ',v_0} and put δ' = δ/2. We have

  H_{Φ',v} - H_{Φ',v_0} = (v - v_0)·I o Φ'^{-1}.

This is linear in v - v_0, so |X_{H_{Φ',v}} - X_{H_{Φ',v_0}}| <= δ/2 on {|I| <= n+1} if v is close to v_0. This gives (b).
By (i), w·I o φ^{-1} = w·I, so H_{Φ',w} = H_{Φ,w}. Hence

(3) H_{Φ',v} - H_{Φ,v} = (v - w)·( I o Φ'^{-1} - I o Φ^{-1} ).

The bracket does not depend on v, and its norm ||.||_N is finite. So there is ρ > 0 such that (a) holds whenever |v - w| < ρ. The map Φ' was fixed before v_0. So we can choose the
rationally independent v_0 in V with |v_0 - w| < ρ, and then a ball V' around v_0 so small that its closure is in V, that |v - w| < ρ on V', and that (b) holds on V'. ∎

## 4. The induction

Fix integers R >= 1 and j >= 1, and put ε = 1/j. We build for n = 0, 1, 2, ... a countable family F_n of pairwise disjoint nonempty open subsets of R^d whose union is dense. Each member V carries a map
Φ_V in G and a number δ_V > 0. Each member of F_n (n >= 1) lies in exactly one member of F_{n-1}, its parent.

F_0 has the single member R^d, with Φ = id and δ = 1. Let F_{n-1} be given and V one of its members. Let δ_0, ..., δ_{n-1} be the numbers of the members of F_0, ..., F_{n-1} that contain V (the last is δ_V). Put

  N_n = max(R, n+2),  η_n = 2^{-n} min(ε, δ_0, ..., δ_{n-1}) / (2κ).

Call an open ball V' admissible if its closure is in V and there are Φ' and δ' such that (a) and (b) of Lemma 5 hold with Φ = Φ_V, n, N_n, η_n. Lemma 5, applied to open subsets of V, shows that every nonempty
open subset of V contains an admissible ball. Take a maximal family of pairwise disjoint admissible balls in V (Zorn's lemma, or greedy choice from a countable base). It is countable, because each
ball contains a rational point. Its union is dense in V, since otherwise some open subset of V would miss the union, it would contain an admissible ball, and the family would not be maximal.
F_n consists of these balls for all V in F_{n-1}, with the corresponding Φ' and δ'. Its union is dense in R^d.

Let Ω(R,j) be the intersection over n of the unions of F_n. It is a countable intersection of dense open sets.

**Definition of Ω_d.** Ω_d is the intersection of all Ω(R,j), of the set of rationally independent vectors, and of the set Λ defined as follows. Λ is the intersection over i >= 1 of
Λ_i = {ω : there is an integer vector k with |k| >= 2 and |k·ω| < |k|^{-i}}.
The set of rationally independent vectors is the intersection of the dense open sets {k·ω ≠ 0}. Λ_i is open. It is dense, because it contains all rational vectors: such a vector is orthogonal
to some nonzero integer vector (d >= 2), and we can take a multiple of it with norm >= 2. So Ω_d is residual.

*Every ω in Ω_d is Liouville.* Let γ, τ > 0. Choose i >= τ with 2^{-(i-τ)} < γ. Since ω is in Λ_i, there is k with |k| >= 2 and |k·ω| < |k|^{-i} <= 2^{-(i-τ)} |k|^{-τ} < γ|k|^{-τ}. So the Diophantine bound with
constants γ, τ fails.

**The Hamiltonian.** Let ω in Ω_d, and let R, ε be given. Increase R to an integer and decrease ε to 1/j. For every n exactly one member V_n of F_n contains ω. The parent of V_n contains ω, so it is V_{n-1}. Let Φ_n and
δ_n belong to V_n, and put

  H_n = H_{Φ_n, ω} = ω·I o Φ_n^{-1},  H_0 = ω·I.

By (a), ||H_n - H_{n-1}||_{N_n} <= η_n. The norms increase with N, N_n tends to infinity, and the η_n are summable. So H_n converges uniformly on every D_N when d >= 3, and in C^N on every {|I| <= N} when d = 2.
The limit H is real entire when d >= 3 and C^∞ when d = 2. Moreover

  ||H - ω·I||_R <= sum of η_n <= ε/2 < ε.

*Behaviour at T0.* Uniform convergence of holomorphic functions on every D_N gives convergence of all derivatives on compact sets. By (1), H_n = 0 and ∂H_n/∂I = ω on T0. So H = 0 and ∂H/∂I = ω on T0, and Taylor's formula with
θ in a compact set gives H = ω·I + O(|I|^2). When d = 2, H_n = ω·I near T0 (in a neighbourhood that depends on n), so all derivatives of H - ω·I vanish on T0.
In both cases X_H = (ω, 0) on T0. So T0 is invariant with θ(t) = θ(0) + tω.

*H has P_n for every n >= 1.* On {|I| <= n+1} we have by (2), since N_m >= n+2 for m > n,

  |X_H - X_{H_n}| <= κ ||H - H_n||_{n+2} <= κ (η_{n+1} + η_{n+2} + ...) <= δ_n (2^{-n-1} + 2^{-n-2} + ...)/2 < δ_n.

Since ω is in V_n, property (b) of the step that produced V_n gives P_n for H.

## 5. Conclusion

*Compact invariant sets.* Let S be a nonempty compact invariant set of H, and let S be inside {|I| <= R_0}. Let n >= max(1, R_0) and x in S. By P_n the orbit of x is in U_n at some time. It stays in S, where |I| <= n. So S contains a
point with |I| < 1/n. This holds for all large n, and S is compact, so S meets T0. The set S ∩ T0 is a nonempty closed invariant subset of T0. The flow on T0 is the translation flow with rationally independent ω, so every orbit in T0 is
dense in T0. Hence T0 is a subset of S. This proves Theorems A and B. ∎

*Corollary C.* (1) An invariant torus S whose flow is conjugate to a rationally independent translation is compact, and each of its orbits is dense in it. It contains T0, and T0 is a nonempty closed invariant
subset, so S = T0. This covers every dimension and every frequency. An equilibrium or a periodic orbit is a compact invariant set that does not contain T0, since d >= 2 and all orbits in T0 are dense and not closed.
(2) If a half-orbit is bounded in I, it is defined for all (forward or backward) time, and its limit set is a nonempty compact invariant set. So the limit set contains T0.
(3) H is constant along orbits, and H = 0 on T0. If H(x) ≠ 0, then the limit sets of x cannot contain T0, so by (2) both half-orbits are unbounded in I. By (1) H has no critical point, so {H = 0} is a smooth
hypersurface, or empty, and has measure zero. ∎

## 6. Remarks

**Where d >= 3 is used.** A step needs a map that preserves w·I and moves every torus with |I*| >= e. The block φ_{k,C} does not move tori with I* parallel to k. For d >= 3 a second resonance k' moves them. For d = 2
all integer vectors orthogonal to w are parallel, and the entire block is the identity on {w·I = 0}. This is the invariant hyperplane of tori in the earlier examples.

**The analytic case d = 2 stays open here.** There is a structural reason why this scheme does not reach it easily. Let w in Q^2 be nonzero, let k_0 be a primitive integer vector orthogonal to w, and let φ be a holomorphic symplectic automorphism of
(C/Z)^2 x C^2 that preserves w·I and the complexified zero section. On {w·I = 0} write I = X k_0. Dividing by the complex flow of w·I leaves C* x C with coordinates u = exp(2πi k_0·θ) and X. (The kernel of k_0 on (C/Z)^2 is connected, since k_0 is primitive.)
φ induces an automorphism f of C* x C that preserves (du/u)∧dX and {X = 0}. So f restricts to an automorphism of C* x C*, and with λ = (du/u)∧(dX/X) we get f*λ = (X/(X o f)) λ. If f preserves λ up to sign, then X o f = X or -X,
and φ does not change |I| on {w·I = 0}. So a useful block would give an automorphism of (C*)^2 that does not preserve λ up to sign. It is conjectured that none exists.
Andrist (arXiv:1906.04131, Section 4) writes, on the open problem of the density property of (C*)^n, that "one expects that all holomorphic automorphisms of (C*)^n, n >= 2 preserve the form" (dz_1/z_1)∧...∧(dz_n/z_n) "up to sign". This is an obstacle for the method, not a proof that isolation fails for d = 2.

**Consistency with known theorems.** Diophantine analytic tori are never isolated (Eliasson, Fayad, Krikorian, arXiv:1311.7334). So Ω_d contains no Diophantine vector, in line with Section 4. Bounemoura (arXiv:1412.0509) proves that Kolmogorov
nondegenerate tori with nonresonant frequency are accumulated by KAM tori for sufficiently smooth H. So the H constructed here are degenerate at T0.

**Closest earlier result.** Farré and Fayad (arXiv:1912.01575, J. Eur. Math. Soc. 2022), Theorem G: for d >= 3 and sufficiently Liouville ω there is a real entire H for which all orbits with r_d ≠ 0 are unbounded. There
r_d is a parameter, and {r_d = 0} is foliated by tori of frequency ω. Their Remark 5 says: "The question of the existence of Liouville QP tori that are completely isolated is still open, even for smooth Hamiltonians."
New here: the block C|π_k I|^2 sin(2π k·θ) keeps T0 and does not single out an action component, two independent resonances are used in each step, and the alternative
"leaves {|I| <= n} or comes within 1/n of T0" passes to the limit. No other torus survives.

**Questions of Bounemoura.** arXiv:1412.0509 asks whether the torus with nonresonant ω is always accumulated by KAM tori, for real-analytic H (Question 1) and for smooth H (Question 3).
Theorem A answers Question 1 with no for every d >= 3. Theorems A and B answer Question 3 with no for every d >= 2.

**The set of frequencies.** Ω_d is residual, but we give no explicit arithmetic condition. In the proof ω is close to rational vectors at distances that depend on the maps of the earlier steps. For their weaker conclusion
Farré and Fayad give an explicit condition, (4.6) in their paper: ln|<ω~,k_j>| / |k_j| tends to minus infinity along a sequence of integer vectors k_j, where ω~ is the vector of the first d - 1 components of ω. We do not know whether this is enough for isolation.

**Size of the stages.** The result is an existence result. H is a limit without closed form, and the finite stages are not numerically tame. In the two-stage test of claim 3 (n = 2, |I*| up to 2.5e6) actions above 1e24 occur.

**Related methods.** The method is not new. Approximation by conjugation goes back to Anosov and Katok, and Theorem B is a short adaptation of Fayad and Saprykina. They (arXiv:1602.02659, Theorem 1) use an alternative of the type "accumulates on the axes or at infinity" for smooth elliptic equilibria. The paper arXiv:2104.05640 uses two
resonance sequences for H = r·ω + h(θ) with d >= 3. There h does not vanish on T0, so T0 is not invariant. The recent paper arXiv:2612.20770
builds analytic examples with d = 12 in which the tori near a Diophantine torus have measure zero. They still fill part of a hyperplane, and by the theorem of Eliasson, Fayad and Krikorian such a torus is never isolated.
Here the torus is Liouville and isolated.

## 7. What the program checks

The limit in Section 4 is covered by the proof only. `verify.py` checks the parts that are finite.
- Claim 1: Lemma 1 (exact rational arithmetic).
- Claim 2: Lemma 2 (exact rational arithmetic, d = 3, 4, 5). The program replaces 2π by a rational number τ just below it inside the map. This is a valid test of the escape inequality. At the special phases of the
  proof the images have the actions I* + a j and I* - a j with j = k or k' and a = τC|π_j I*|^2 >= 0. The larger of the two norms satisfies |I|^2 = |I*|^2 + a^2|j|^2 + 2a|I*·j|, which increases with τ. So the true
  value, with 2π in place of τ, is at least as large. The image with I = I* (phases 1/4 and 1/4) does not depend on τ.
- Claim 3: two consecutive steps of the induction with the constants of Lemma 5 for n = 2, including identity (3) and property (1) (80 digits).
- Claim 4: Lemma 3 (numerical integration).
- Claim 5: property P_2 for a finite stage on sampled real orbits, its stability (Lemma 4) under a small perturbation, and part 3 of Corollary C at that stage.
