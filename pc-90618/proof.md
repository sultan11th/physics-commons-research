# Proof: the stochastic parameters in [3.57,4] have measure at least 1/100

## 0. Statement and conventions

Let f_λ(x) = λx(1−x), and let Ω⁺ be the set of λ in [3.57,4] such that f_λ has an ergodic invariant probability measure that is absolutely
continuous and has positive Lyapunov exponent.

**Theorem.** |Ω⁺ ∩ [3.92,4]| ≥ 1/100. In particular |Ω⁺ ∩ [3.57,4]| ≥ 1/100 > 10^{-6}.

The proof is computer-assisted. Sections 1 to 8 contain the mathematics. They reduce the theorem to finitely many inequalities, and `verify.py` checks
them with enlarged balls under the rounding model stated in Section 9. Section 9 says which line of the program checks which inequality.

**The family.** We use g_a(z) = z² − a with λ = 1+√(1+4a), which is conjugate to f_λ by an affine map. Here dλ/da = 2/√(1+4a). All real a below lie in
(1.88, 2). The critical point is 0 and x_n(a) = g_a^n(0), so x_1 = −a.

**The one external theorem.** Call a real quadratic map *regular* if it has an attracting cycle.
*Lyubich (Annals of Math. 156 (2002), arXiv math/9707224, Theorem 1.2):* for almost every real c in [−2,1/4] the map z²+c is regular or has an absolutely
continuous invariant measure. The same paper records before and after that theorem that in the second case the measure is unique, is weakly Bernoulli (hence ergodic) and
has a positive characteristic exponent (work of Ledrappier and of Blokh and Lyubich). So almost every nonregular a gives a λ in Ω⁺, and we only have
to bound from below the measure of the set of nonregular parameters. Two facts of classical one-dimensional dynamics are used in Section 7: for an attracting cycle of g_a the
immediate basin contains the critical point 0 (Fatou), and a point whose orbit ends at a repelling fixed point is in no basin of an attracting cycle (trivial).

**Notation.** D is the open unit disc and D(c,R) a round disc. δ(z,w) = |z−w|/|1−w̄z| is the pseudo-hyperbolic distance on D. d = artanh δ is
a hyperbolic metric, so δ(x,z) ≤ (s+t)/(1+st) if s = δ(x,y) and t = δ(y,z), in particular δ(x,z) ≤ s+t. diam_δ is the diameter for δ.
"Real" for a function or a set means symmetric under complex conjugation. All roots √ are principal unless something else is said.
All logarithms Log are principal.

## 1. Four lemmas from complex analysis

**Lemma 1 (contraction).** Let f: D→D be holomorphic with diam_δ f(D) ≤ θ. Then δ(f(z),f(w)) ≤ θ δ(z,w).
*Proof.* Fix w. Let M be the disc automorphism with M(f(w)) = 0 and N the one with N(0) = w. F = M∘f∘N has F(0)=0 and |F| ≤ θ, because
|M(x)| = δ(x,f(w)). By the Schwarz lemma |F(ζ)| ≤ θ|ζ|. Put ζ = N^{-1}(z), so |ζ| = δ(z,w). ∎

**Lemma 2 (strip coordinate).** The map artanh sends D conformally onto the strip |Im ω| < π/4. The metric d becomes |dω|/cos(2 Im ω). Hence:
(a) |artanh z − artanh w| ≤ d(z,w). (b) If ω₁, ω₂ satisfy |Im ω_i| ≤ Y < π/4 and |ω₁−ω₂| ≤ Y, then δ(tanh ω₁, tanh ω₂) ≤ tanh(Y/cos 2Y).
(c) Real translations of the strip are isometries. (d) If m is real and |tanh(ω−m)| ≤ s for all ω in a subset of the strip, then the tanh-image of the subset has diam_δ ≤ 2s/(1+s²).
(e) |tanh ζ| ≤ tan|ζ| for |ζ| < π/2, and |artanh z| ≤ artanh|z|.
*Proof.* z = tanh ω gives dz/(1−|z|²) with |dz| = |dω|/|cosh ω|² and 1−|tanh ω|² = cos(2 Im ω)/|cosh ω|². This is the metric. (a) holds since the density is ≥ 1.
(b) The segment from ω₁ to ω₂ stays in |Im ω| ≤ Y and has metric length ≤ Y/cos 2Y. (c) is clear from the density. (d) By (c) take m = 0. Two points of D(0,s)
have δ ≤ (s+s)/(1+s²). (e) The Taylor coefficients of tan are nonnegative and are the absolute values of those of tanh. Those of artanh are nonnegative. ∎

**Lemma 3 (univalent real maps).** Let A: D(0,R)→C, R ≥ 1, be univalent and real, with A'(0) > 0. There is a probability measure ν on [−1,1] such that, with
F_t(x) = x/(1−2tx+x²), A(q) = A(0) + R A'(0) ∫ F_t(q/R) dν(t). Consequently, for a measurable E ⊂ (−1,1) and a bounded measurable H ≥ 0 on (−1,1),
the mean of H∘A^{-1} over the interval A((−1,1)) is at most
sup_t ∫ H(x) dF_t(x/R) / (F_t(1/R)−F_t(−1/R)), over t in [−1,1] if R > 1 and over t in (−1,1) if R = 1. For R = 1 and 0 ≤ r ≤ 1:

 |{q ∈ (−1,1): |q| < r} transported by A| / |A((−1,1))| ≤ 2r/(1+r²) ≤ 2r,

and for a nonincreasing H = H(|q|) ≥ 0 the mean of H∘A^{-1} is at most ∫ H(x) dP(x) with the distribution function P(x) = 2x/(1+x²) on [0,1].
*Proof.* Rescale to R = 1, A(0) = 0, A'(0) = 1. A is real and univalent, so it is nonreal off the real axis, and Im A(z)·Im z > 0 there since A'(0) > 0. For 0<ρ<1
let A_ρ(z) = A(ρz)/ρ and p_ρ(z) = (1−z²)A_ρ(z)/z. On |z| = 1, z = e^{iφ}, (1−z²)/z = −2i sin φ, so Re p_ρ = 2 sin φ · Im A_ρ(z) ≥ 0. Hence
Re p_ρ ≥ 0 on D, and with ρ→1 Re p ≥ 0 for p = (1−z²)A(z)/z, p(0) = 1. By the Herglotz theorem p(z) = ∫ (e^{iφ}+z)/(e^{iφ}−z) dμ(φ) with a probability measure μ.
p is real, so μ may be taken symmetric under φ→−φ. The mean of the kernels at φ and −φ is (1−z²)/(1−2z cos φ+z²). This gives the formula, with ν the image of μ under cos.
All F_t are increasing on (−1,1), so the interval A((−1,1)) has length proportional to ∫(F_t(1/R)−F_t(−1/R))dν(t), and the mean of H is a quotient of two ν-integrals. It is
at most the supremum of the quotients of the integrands. If R = 1, the denominators are 1/(1−t²), which is infinite at t = ±1. If the interval A((−1,1)) is unbounded the statements are not used, and if it is
bounded then ν({±1}) = 0. For R = 1 the quotient for H = 1_{|x|<r} is
2r(1+r²)(1−t²)/((1+r²)²−4t²r²). It has the form (1−T)(1+r²)2r/(a−bT) with T = t² and a = (1+r²)² ≥ b = 4r², so it is nonincreasing in T, and its value at T = 0 is 2r/(1+r²).
A nonincreasing H is a mixture of indicators 1_{|x|<r} and constants, which gives the last claim. (If A'(0) < 0 apply everything to −A.) ∎

**Lemma 4 (square roots).** Let U ⊂ D be connected and Q = {u²: u∈U} with 0 ∉ Q and diam_δ Q ≤ g < 1. Then diam_δ U ≤ ϑ(g) := 2√g/(1+g). If moreover u ∈ U and
D := 2|u|/(1+|u|²) > ϑ(g), let ρ be the smaller root of x² − D(1+g)x + g = 0. Then diam_δ U ≤ 2ρ/(1+ρ²).
*Proof.* A direct computation gives, for v,u ∈ D, δ(v²,u²) = δ(v,u)·δ(v,−u), because |1−(v̄u)²| = |1−v̄u||1+v̄u|. Put x = δ(v,u), y = δ(v,−u). Then xy ≤ g and
D = δ(u,−u) ≤ (x+y)/(1+xy). The right side is nondecreasing in y. If x > 0, then y ≤ g/x. If also g/x ≤ 1 this gives D ≤ (x+g/x)/(1+g), that is x²−D(1+g)x+g ≥ 0. If g/x > 1 then x < g, and the
polynomial at such x is at least its value for D = 1, which is (1−x)(g−x) > 0. So x is never strictly between the two roots, which are real and different since D(1+g) > 2√g. As v moves in the connected set U
the number x changes continuously and it is 0 at v = u. So x ≤ ρ on U, and diam_δ U ≤ 2ρ/(1+ρ²). Since ρ ≤ √g, this is ≤ ϑ(g).
If no u ∈ U has D > ϑ(g), then 2|u|/(1+|u|²) ≤ 2√g/(1+g), so |u| ≤ √g on U and diam_δ U ≤ 2√g/(1+g). ∎

## 2. Level structures

**Definition.** A *level structure* 𝓛 consists of
1. a real simply connected domain P ⊂ C with P∩R a bounded interval, and a real conformal bijection χ: P→D,
2. a countable family of real holomorphic maps ψ_i: P×D→D, each ψ_i(a,·) univalent, with G_i = ψ_i(P×D) and diam_δ G_i ≤ θ_i, sup θ_i ≤ θ < 1,
3. a real holomorphic κ: P×D→D, each κ_a univalent, with κ_a(χ(a)) = 0 and W_a := {w: w² ∈ κ_a(D)} ⊂ D(0,r), r<1,
4. such that for each a∈P the sets ψ_i(a,D) and W_a are pairwise disjoint.
5. (Dynamics.) For real a∈P there is a homeomorphism h_a of (−1,1) onto an open interval V(a) ∋ 0 with h_a(0) = 0. The first return map R_a of g_a to V(a) satisfies
R_a(h_a(ψ_i(a,v))) = h_a(v) for v∈(−1,1), R_a(h_a(w)) = h_a(κ_a^{-1}(w²)) for real w∈W_a. No other point of V(a) returns to V(a).
In particular R_a(0) = h_a(χ(a)). The end points of V(a) are eventually mapped by g_a to a repelling fixed point.

The numbers θ_i denote the diameters diam_δ G_i themselves, r and θ the suprema. For a word λ = (i₁,…,i_k) let ψ_λ(a,·) = ψ_{i₁}(a,·)∘…∘ψ_{i_k}(a,·), Π_λ = ∏θ_{i_j}, ℓ(λ) = −log Π_λ. The empty word
gives the identity and Π = 1.

**Lemma 5 (parameter pieces).** For each word λ the set P_λ = {a∈P: χ(a) ∈ ψ_λ(a,D)} is a real simply connected domain. There is a real conformal bijection
χ_λ: P_λ→D with ψ_λ(a,χ_λ(a)) = χ(a). We have P_{λi} = {a∈P_λ: χ_λ(a) ∈ ψ_i(a,D)} ⊂ P_λ and diam_δ χ(P_λ) ≤ Π_λ. For fixed λ the sets P_{λi} (i varying) and {a∈P_λ: χ_λ(a)∈W_a} are pairwise disjoint.
*Proof.* Induction on the length. The empty word is clear. Given P_λ and v∈D, consider Φ_v(a) = χ_λ^{-1}(ψ_i(a,v)) on P_λ. In the coordinate χ_λ this is a holomorphic self-map
of D with image in G_i. By Lemma 1 it contracts δ by θ_i < 1, and D with d is complete, so it has exactly one fixed point a(v). The derivative of a contraction at the fixed point has modulus < 1, so a(v) is
holomorphic by the implicit function theorem. It is injective: a(v) = a(v') gives ψ_i(a,v) = ψ_i(a,v'), so v = v'. Uniqueness and symmetry give a(v̄) = conjugate of a(v). So P_{λi} := a(D) is a real simply connected
domain, χ_{λi} := a^{-1} is a conformal bijection, and a∈P_{λi} exactly if a∈P_λ and χ_λ(a) = ψ_i(a,v) for some v∈D. Then ψ_λ(a,ψ_i(a,v)) = χ(a). This also gives the description of
P_{λi} by χ(a)∈ψ_{λi}(a,D), because ψ_λ(a,·) is injective. For the diameter, χ∘χ_λ^{-1}: D→D has image of diameter ≤ Π_λ by induction, and χ_λ(P_{λi}) ⊂ G_i has diameter ≤ θ_i. Lemma 1 gives Π_λθ_i. Disjointness is
item 4. ∎

For real a∈P_λ, h_a(χ_λ(a)) is a point of the orbit of 0, namely R_a^{k+1}(0) with k = |λ|, and R_a^j(0) ∉ h_a(W_a) for 1 ≤ j ≤ k by item 4.

## 3. Changing the level

Let 𝓛 be a level structure, λ a word, Π = Π_λ. Put

ι = artanh Π, ε = 4ι/π, D₀ = 2r/(1+r²), G = D₀+θΠ/(1−θ), Y = (artanh G+ι)/(1−ε), g' = tanh(Y/cos 2Y), Y₁ = artanh(D₀Π)/(1−ε), r' = √(Y₁/cos 2Y₁).

**Condition (C):** Π ≤ 0.3, G < 0.45, Y < 0.6, Y₁ < 0.3. All these quantities are nondecreasing functions of r, θ, Π. So (C) holds for smaller values if it holds for larger ones, and
r', g' are nondecreasing.

A level structure has *type* (r,g) if W_a ⊂ D(0,r) for all a, and each G_i is connected with 0 ∉ G_i and diam_δ{u²: u∈G_i} ≤ g. By Lemma 4, then θ ≤ ϑ(g), and for u∈G_i
θ_i ≤ b_g(|u|), where b_g(|u|) = 2ρ/(1+ρ²) if D = 2|u|/(1+|u|²) > ϑ(g), and b_g = ϑ(g) otherwise. The function b_g(|u|) is nonincreasing in |u|, since ρ decreases in D.

**Proposition 1 (level change).** Assume (C). There is a level structure 𝓛' of type (r',g') on a domain P' ⊂ P_λ with
P'∩R = {a∈P_λ∩R: χ_λ(a)∈W_a}, such that V'(a) = h_a(W_a∩R) for real a∈P'. If λ ≠ ∅ the first return time of 0 to V'(a) is larger than the first return time of 0 to V(a).

*Proof.* *(i) The coordinate on W.* For a∈P_λ and t∈D let S_a(t) = tanh((1−ε)artanh t + artanh χ(a)). The set χ(P_λ) has diam_δ ≤ Π and contains real points x. By Lemma 2(a)
|artanh χ(a) − artanh x| ≤ ι, so |Im artanh χ(a)| ≤ ι. As (1−ε)π/4+ι = π/4, S_a is a univalent map D→D. S_a(0) = χ(a), and for real a it maps (−1,1) increasingly
onto (−1,1). So k_a = κ_a∘S_a is univalent on D with k_a(0) = 0, and k_a'(0) is real and nonzero for real a, with a constant sign σ. Put T_a(u) = u·√(k_a(σu²)/u²), where the root is of a nonvanishing holomorphic
function on the simply connected set P_λ×D and is chosen positive at u = 0 for real a. T_a is holomorphic in (a,u), real and odd, and T_a(u)² = k_a(σu²). It is univalent: T_a(u) = T_a(u') gives u² = u'², so u' = ±u, and
oddness excludes u' = −u ≠ 0. W^♯_a := T_a(D) ⊂ W_a ⊂ D(0,r). For real a, k_a((−1,1)) = κ_a((−1,1)), and therefore T_a((−1,1)) = W_a∩R.

*(ii) P' and χ'.* For u∈D the map a ↦ χ_λ^{-1}(T_a(u)) on P_λ has image in χ_λ^{-1}(D(0,r)), of δ-diameter ≤ D₀ < 1 in the coordinate χ_λ. As in Lemma 5 it has a unique fixed point a(u), and u ↦ a(u) is holomorphic, real and
injective. P' = a(D), χ' = a^{-1}, so χ_λ(a) = T_a(χ'(a)) on P'. By (i) P'∩R is as stated.

*(iii) New branches.* For a word μ (the empty word included) let Z_μ = {ψ_μ(a,T_a(v)): a∈P_λ, v∈D}. Claim: diam_δ Z_μ ≤ G. First, for a,a'∈P_λ and w∈D, δ(ψ_μ(a,w),ψ_μ(a',w)) ≤ θΠ/(1−θ). Change a to a' in one factor after another, from the
outside to the inside. In the j-th factor ψ_i(·,x) is a holomorphic function on P ≅ D (coordinate χ) with image in G_i, and δ(χ(a),χ(a')) ≤ Π, so by Lemma 1 the factor changes by at most θΠ. The j−1 outer factors contract this by θ^{j−1}. The sum over j is at most
θΠ/(1−θ). Second, for fixed a and w,w'∈D(0,r), δ(ψ_μ(a,w),ψ_μ(a,w')) ≤ δ(w,w') ≤ D₀. The triangle inequality proves the claim.

Let z = ψ_μ(a,T_a(v))∈Z_μ and τ = (artanh z − artanh χ(a))/(1−ε), so that S_a(tanh τ) = z as soon as |Im τ| < π/4. For two such points (a₁,v₁), (a₂,v₂), Lemma 2(a) gives |τ₁−τ₂| ≤ (artanh G+ι)/(1−ε) = Y.
For real (a₂,v₂) the number τ₂ is real, so |Im τ| ≤ Y < 0.6 < π/4 always. Lemma 2(b) shows that the set Q_μ of all t = tanh τ has diam_δ Q_μ ≤ g'.

*(iv) The central branch.* Let μ = λ. For fixed a∈P_λ and w = T_a(v), the points z = ψ_λ(a,w) and χ(a) = ψ_λ(a,χ_λ(a)), with a∈P', satisfy δ(z,χ(a)) ≤ Π·δ(w,χ_λ(a)) ≤ ΠD₀ by Lemma 1, because both w and χ_λ(a) = T_a(χ'(a)) lie in D(0,r). So
|τ| ≤ Y₁ and |t| = |tanh τ| ≤ tan Y₁ ≤ Y₁/cos Y₁ ≤ Y₁/cos 2Y₁ = r'². Put κ'_a(v) = σ·S_a^{-1}(ψ_λ(a,T_a(v))). It is univalent, and κ'_a(χ'(a)) = σS_a^{-1}(χ(a)) = 0. W'_a = {u: u²∈κ'_a(D)} ⊂ D(0,r').

*(v) The other branches.* Let μ ≠ λ and a∈P'. The sets ψ_ν(a,W_a) for different words ν are pairwise disjoint: remove the common prefix. If one word is now empty, then one set is W_a and the other lies in some ψ_i(a,D). Otherwise the two sets lie in different
ψ_i(a,D). Item 4 applies. Since χ(a) = ψ_λ(a,χ_λ(a)) with χ_λ(a)∈W_a, χ(a) ∉ ψ_μ(a,W_a), and t ≠ 0 for all t = S_a^{-1}(ψ_μ(a,T_a(v))). On the simply connected set P'×D we can
take the two holomorphic roots ψ'_{μ,±}(a,v) = ±√(σ S_a^{-1}(ψ_μ(a,T_a(v)))). For real (a,v) the radicand has a constant sign. We keep the two branches if the sign is positive. Then they are real. If the sign is negative no real u satisfies u² = σt, and we drop them. Each ψ'_{μ,±}(a,·) is univalent. Its image G'
is connected, does not contain 0, and the squares lie in σQ_μ, so their diam_δ is ≤ g'. For fixed a the images are pairwise disjoint and disjoint from W'_a: for different words this is the disjointness of the sets ψ_ν(a,W_a). For the two signs of one word, u = −u' with
u,u' in the images gives equal squares, so equal v, so u = u' = 0, which is impossible. So items 1 to 4 and the type (r',g') hold, with θ' ≤ ϑ(g') < 1.

*(vi) Dynamics.* Let a∈P' be real and h'_a = h_a∘T_a on (−1,1), with image V'(a) = h_a(W_a∩R). Its end points are mapped by the first return branch to end points of V(a), hence eventually to a repelling fixed point.
A point u∈(−1,1) is mapped by R_a∘h'_a to h_a(z) with z = κ_a^{-1}(T_a(u)²) = S_a(σu²)∈(−1,1). The orbit of h_a(z) under R_a enters h_a(W_a) for the first time after |μ| steps exactly if z∈ψ_μ(a,W_a∩R), and
then the entry point is h_a(T_a(v)) = h'_a(v) with z = ψ_μ(a,T_a(v)). So the first return map to V'(a) is h'_a(u) ↦ h'_a(v) with u² = σS_a^{-1}(ψ_μ(a,T_a(v))). For μ ≠ λ this is a branch ψ'_{μ,±}, for μ = λ it is the central branch with κ'_a.
Points z in no ψ_μ(a,W_a) never return. The first return of 0 to V'(a) is h_a(χ_λ(a)), reached after |λ| more first returns to V(a) than the first one. ∎

## 4. The process and its loss

Let 𝓛 be a level structure and a∈P∩R. The *process* starts with the empty word. In the state (𝓛,λ), a∈P_λ, exactly one of these events happens:
- a∈P_{λi} for some i. The new state is (𝓛,λi).
- χ_λ(a)∈W_a. If (C) holds for (r(𝓛), θ(𝓛), Π_λ), the new state is (𝓛',∅) with 𝓛' from Proposition 1. Otherwise a is *discarded*.
- Neither. The process stops and a is kept.

A parameter that is never discarded is *kept*. Let Λ_N(𝓛) be the fraction of P∩R that is discarded within the first N events, and Λ(𝓛) = lim Λ_N(𝓛).

**The table.** Let r-grid r_0 = e^{−14} < … and g-grid be the grids of `verify.py` (steps 1/20 in the logarithm). T is a table of numbers in (0,1], nondecreasing in both variables. Extend it: τ(r,g) = T at the grid point obtained by rounding both arguments up, times
min(1,r/r_0). Put τ = 1 if an argument exceeds the grid. τ is nondecreasing in r and in g. For ℓ ≥ 0 let Φ_{r,θ}(ℓ) = τ(r',g') if (C) holds for (r,θ,e^{−ℓ}) and Φ = 1 otherwise. Φ is nonincreasing in ℓ and nondecreasing in r and θ.
For a grid point (r,g) let θ = ϑ(g), h = 0.05, and define numbers H_m(r,g), m ≥ 0, that satisfy
(a) H_m = H_∞ := min(1, 2rΦ(30)/(1−√θ)) for m ≥ 600 (and 1 if (C) fails at ℓ = 30),
(b) H_m ≥ min(1, 2rΦ(mh)+Σ_j p_j H_{m+j}) for m < 600, where p_j is the P-probability (P from Lemma 3) of ⌊−log b_g(|u|)/h⌋ = j (values above 159 are counted as 159),
(c) H_m is nonincreasing in m.
F(T)(r,g) := H_0(r,g).

**Proposition 5 (loss at all later levels).** Assume F(T) ≤ T at all grid points where T < 1, H_m(r_0,g) < 1 for all m and g, and r'(r,θ,e^{−30}) ≤ r_0 at each grid point where (C) holds at ℓ = 30. Then Λ(𝓛) ≤ τ(r,g) for every level structure 𝓛 of type (r,g).

*Proof.* We show Λ_N ≤ τ by induction on N. It is true for N = 0. Assume it for all numbers of events up to N. Let first (r,g) be a grid point and 𝓛 of type (r,g). For n ≤ N+1 let q_n(ℓ) be the supremum, over all such 𝓛 and all words λ with ℓ(λ) ≥ ℓ, of the fraction of P_λ∩R that is discarded within n further events from the state (𝓛,λ).
We claim q_n(ℓ) ≤ H_m for ℓ ≥ mh. This is true for n = 0. For the step, χ_λ^{-1}: D→P_λ is univalent and real. By Lemma 3 the set {χ_λ(a)∈W_a} has relative length ≤ 2r. If (C) holds, this set is P'∩R, and the
fraction of it that is discarded within n further events is at most τ(r',g') by the induction hypothesis (as n ≤ N). If (C) fails, it is at most 1. So this contributes at most 2rΦ(ℓ). (The actual r(𝓛), θ(𝓛) are at most r, ϑ(g), and Φ is monotone.)
If a∈P_{λi}, then u = χ_λ(a)∈G_i, −log θ_i ≥ −log b_g(|u|) =: L(|u|), and the word λi has ℓ(λi) = ℓ(λ)−log θ_i ≥ ℓ+L(|u|). So at most the fraction q_n(ℓ+L(|u|)) of P_{λi}∩R is discarded within n further events. The contribution of all i is at most the mean over a∈P_λ∩R of q_n(ℓ+L(|χ_λ(a)|)) ≤ mean of H_{m+⌊L(|u|)/h⌋}. The last function is
nonincreasing in |u|, by (c) and since L is nondecreasing. By Lemma 3 its mean is at most Σ p_jH_{m+j}. For m < 600 this proves q_{n+1}(ℓ) ≤ H_m.
For ℓ ≥ 30 we show the stronger bound q_n(ℓ) ≤ 2rΦ(30)e^{−(ℓ−30)/2}/(1−√θ) if (C) holds at 30. Indeed r'² = Y₁/cos 2Y₁, and artanh(D₀Πs) ≤ s·artanh(D₀Π) for 0≤s≤1 by convexity, while 1/(1−ε) and 1/cos 2Y₁ decrease when Π decreases. So r'(ℓ) ≤ e^{−(ℓ−30)/2}r'(30). As r'(30) ≤ r_0, where τ is linear in r', Φ(ℓ) ≤ e^{−(ℓ−30)/2}Φ(30).
Each step increases ℓ by at least −log θ, so inductively q_{n+1}(ℓ) ≤ 2rΦ(30)e^{−(ℓ−30)/2}(1+√θ/(1−√θ)), which is the claim. So Λ_{N+1}(𝓛) ≤ H_0 = F(T)(r,g) ≤ T(r,g) (trivially if T = 1).
If (r,g) is not on the grid and r ≥ r_0, 𝓛 also has the type with both arguments rounded up. (Beyond the grid τ = 1.) If r < r_0, round g up and compare with r_0: we claim q_n(ℓ) ≤ (r/r_0)H_m(r_0,g). In the recursion the term 2rΦ_{r}(ℓ) is at most (r/r_0)·2r_0Φ_{r_0}(ℓ), the remaining part is linear, and no minimum with 1 is attained in (a), (b) since H_m(r_0,g) < 1. So the
same induction works, and Λ_{N+1}(𝓛) ≤ (r/r_0)T(r_0,g) = τ(r,g). ∎

(In the program (b) is solved for H_m, because p_0 may be positive: H_m = (2rΦ+Σ_{j≥1}p_jH_{m+j})/(1−p_0). In the induction on n the term with j = 0 is p_0 q_n(ℓ) ≤ p_0H_m, so this is what is needed.)

## 5. The base level: real picture

Let a be real, 1.88 < a < 2, α = (1−√(1+4a))/2 < 0 the fixed point with α² = a+α, s(z) = √(a+z), y = √(a−s(−α)), V = (−y,y), M = (α,−α). Since α < −0.95, a+α > 0 and a−α > α² = a+α, we have s(−α) = √(a−α) > −α, so y² < a+α = α² and y < −α. For a ≥ 1.88 also
a > √(a−α), so y is real and positive.

**Lemma 6.** (a) Let x∈M with y < |x|. Then g_a(x) < α, g_a²(x)∈M, and x = σ_±(g_a²(x)) with σ_±(z) = ±√(a−s(z)). The maps σ_± send M onto S_+ = (y,−α) and S_− = (α,−y). σ_+ is decreasing and σ_− is increasing.
(b) Let x∈V. The first return of x to M, if it exists, happens at a time k+2, k ≥ 1, and with z the return point x² = a − s^{k+1}(z).
(c) A point x∈V that returns to V satisfies x² = a − s^{k+1}(σ_u(z)) with the first return point z∈V, a unique k ≥ 1 and a unique finite word u in {+,−}, σ_u = σ_{u₁}∘…∘σ_{u_l}. The return time is k+2+2|u|. Conversely every real x with x² = a−s^{k+1}(σ_u(z)), z∈V, lies in V and has first return point z at this time.
*Proof.* (a) For x∈M, g_a(x) = x²−a∈[−a,α). For m∈[−a,α) with m²−a = z∈M we have m = −s(z). z runs over M increasing from α to −α while s(z) runs from −α to s(−α). So g_a(x) = −s(z) with z∈M iff −s(−α) < x²−a < α, that is y² < x² < α². This gives the claims on σ_±, and monotonicity is clear from the formula.
(b) If x² < y², then m = g_a(x) < −s(−α) and p = g_a²(x) = m²−a > −α. Also p ≤ a²−a < a < β, where β = (1+√(1+4a))/2 is the other fixed point (a < 2 gives a²−a < a, and β > a because β²−β = a > a²−a). The intervals s^k(M), k ≥ 1, are (s^{k−1}(−α), s^k(−α)). They are adjacent and fill (−α,β) up to their end points, whose orbits reach α. If p∈s^k(M) then the
orbit p, g_a(p),… first enters M after k steps, at z with p = s^k(z). Then m = −s(p) = −s^{k+1}(z) and x² = a+m. (c) Iterate (a) starting at the first return to M until the orbit is in V. Between visits to M the orbit is outside M ⊃ V. The word u and k are determined by the orbit. For the converse, s^{k+1}(M) lies above s(−α) for k ≥ 1, so x² < y². ∎

If the orbit of a point hits ∂V or ∂M it ends at α and never returns to V. The end points ±y satisfy g_a³(±y) = α.

**Base pieces.** Let K ≥ 2, w a finite word, n = K+2+2|w|. The base piece I(K,w) is the set of real a with −a = −s^{K+1}(σ_w(x_n(a))) and x_n(a)∈V. By Lemma 6 applied to x = 0, for a∈I(K,w) the number n is the first time ≥ 1 at which the orbit of 0 is in V, and (K,w) is determined by a. So *different base pieces are disjoint*.

**The good side.** For a∈I(K,w) and k < K every pair (k,u) gives real points x, because s^{k+1}(M) lies below s^{K+1}(M) ∋ a. For k > K there are none. For k = K we need s^{K+1}(σ_u(z)) < a = s^{K+1}(σ_w(x_n)), that is σ_u(z) < σ_w(x_n). If u = w this is the central domain W. If u ≠ w, σ_u(V) and σ_w(V) are disjoint, so the pair gives real
points for all z∈V or for none. Let v be the longest common prefix, e = −(−1)^{number of + in v}. Then σ_v is increasing if e = −1 and decreasing if e = +1. So σ_v(S_e) is below σ_v(V), and σ_v(V) is below σ_v(S_{−e}). Hence only words of the following kinds give real points:
(K1) u = v = (w_1..w_i), i < |w|, if w_{i+1} ≠ e, (K2) u beginning with (v,e), if v = (w_1..w_i), i < |w|, w_{i+1} ≠ e, or v = w.

## 6. The base level: complex picture

**The domain V_a.** For complex a near the piece let α, y be given by the same formulas, μ(a) = 4α², c(a) = log μ(a)/log μ(a*) with a real reference parameter a*, and T_c(w) = tanh(c·artanh w). The number μ is the multiplier of g_a² at α.
V_a := y_a·T_{c(a)}(D). So z∈V_a iff z = y_a tanh(cω) for some ω with |Im ω| < π/4. For real a this set is real and its real trace is V.

**Lemma 7.** Let |c−1| ≤ γ ≤ 0.02. T_c is holomorphic and univalent on D, and |T_c| ≤ 1+2.1γ on D. If q∈D(0,ρ₀) with artanh(ρ₀)/(1−γ) < π/4, then q = T_c(w) with w = tanh(artanh(q)/c), and |w| ≤ tan(artanh(ρ₀)/(1−γ)).
*Proof.* Write ω = artanh w = x+iy', |y'| < π/4. Poles of tanh(cω) are at ω = iπ(m+1/2)/c, where |Im ω| ≥ (π/2)Re(1/c) > π/4, since |1/c−1| ≤ γ/(1−γ). tanh(cω) = tanh(cω') means ω−ω' = iπm/c, whose imaginary part has modulus ≥ |m|πRe(1/c) > π/2 if m ≠ 0. So T_c is univalent.
Let cω = x₁+iy₁. Then |tanh(cω)|² = (C−cos 2y₁)/(C+cos 2y₁), C = cosh 2x₁. |y₁| ≤ (π/4)(1+γ)+|x|γ and |x₁| ≥ |x|(1−γ)−γπ/4. So −cos 2y₁ ≤ sin(max(0,2|y₁|−π/2)) ≤ 2γ(π/4+|x|) (if |y₁| ≤ π/4 then −cos 2y₁ ≤ 0. If 2|y₁|−π/2 > π/2 the bound −cos 2y₁ ≤ 1 < 2|y₁|−π/2 does the same). We claim π/4+|x| ≤ C. With t = 2(|x|(1−γ)−γπ/4) ≥ 1.96|x|−0.0315 we have |x| ≤ (t+0.0315)/1.96. If t ≤ 0 then π/4+|x| < 0.81 < 1 ≤ C. If t > 0 then
C ≥ cosh t ≥ 1+t²/2 and 1+t²/2−π/4−(t+0.0315)/1.96 > t²/2−0.5103t+0.198 > 0, since 0.5103²−2·0.198 < 0. So −cos 2y₁ ≤ 2γC and |T_c|² ≤ (1+2γ)/(1−2γ). Hence log|T_c| ≤ artanh(2γ) ≤ 2.0012γ for 2γ ≤ 0.04, and |T_c| ≤ exp(2.0012γ) ≤ 1+2.0012γ+2.0033γ²·1.05 ≤ 1+2.1γ.
The last claim follows from Lemma 2(e) and |1/c| ≤ 1/(1−γ): ω = artanh(q)/c satisfies |ω| < π/4, and |tanh ω| ≤ tan|ω|. ∎

**The hypotheses.** Fix (K,w). B is a round disc with real centre a₀, B₂ ⊃ B a larger concentric disc, γ = sup_B|c−1|, ε₀ = 2.1γ (written eps in the program), V_a⁺ = D(0,(1+ε₀)|y_a|) ⊃ V_a, A = D(0,R_A), R_x∈{1.6,1.4,1.25} the extension radius of the piece, 𝓡 = (1.6,1.4,1.25,1.12,1.04), ω(x) = Log((1+x/y)/(1−x/y))/(2c) for |x| < |y|.
"Passes" for a set E of points x depending on a∈B means: |x/y| < 1, |Im ω| < π/4 for all of them, and the set of all tanh ω(x) has diam_δ ≤ θ_E < 1.

- **(G1)** Real numbers p < q in B with |x_n/y| < 1 at p and q, and p' < p, q' > q in B with |x_n/y| > 1 at p', q'.
- **(G2)** All square roots in the formulas for α, s(−α), y have radicands with positive real part on the closed discs B and B₂. For a∈B̄, 2 ≤ j < n: Re x_j(a) has the sign +1 for j ≤ K+1 and then the signs w_1, −, w_2, −, …. γ < 0.02.
- **(G3)** |x_n/y| > 1+ε₀ on ∂B and |x_n/y| > R_x on ∂B₂, and x_n/y has winding number 1 along both circles.
- **(G4)** σ_±(A) ⊂ A, V_a⁺ ⊂ A, D(0,R_x|y_a|) ⊂ A, Re s(z) > (1+ε₀)|y_a'| for z∈A and a,a'∈B, and Re a > 0, √(Re a) > R_A for a∈B̄. (V_a⁺ ⊂ A means (1+ε₀)|y_a| < R_A.)
- **(G5)** V_a∩σ_u(V_a⁺) = ∅ for every nonempty word u and a∈B.
- **(G6)** For 1 ≤ k < K and all words u, ρ_kσ_u(D(0,R|y|)) and ρ_kσ_u(V_a⁺), a∈B, pass for R = R_x. Here ρ_k(z) = √(a−s^{k+1}(z)), all radicands having positive real part. There is a finite list of items (see below) that covers these branches.
- **(G7)** For the words u of kinds (K1), (K2) the set {x: x² = a−s^{K+1}(σ_u(z)), z∈V_a⁺, a∈B} is contained in |x/y| ≤ ρ₀ with tan(artanh(ρ₀)/(1−γ)) < 0.97. The same for u = w with ρ₀ = r < 0.95 and artanh(r)/(1−γ) < 0.77. For each proper suffix-decomposition w = (w_1..w_i)v, v nonempty: |σ_v(z)| > |y_a| for z∈V_a⁺. There is a finite list of items that covers these branches.

An *item* is a tuple (l₀,l₁,L,R): for the branches x = ±ρ_kσ_u(z) that it covers, |x/y| ∈ [l₀,l₁] for real a∈[p',q'] and z∈V. The δ-diameter of the corresponding set of tanh ω(x), a∈B, z∈V_a⁺, is ≤ e^{−L}. R is either a number in 𝓡 such that ρ_kσ_u(D(0,R|y|)) passes, or R = 1.

**Lemma 8 (itinerary).** For a∈B: −a = −s^{K+1}(σ_w(x_n(a))).
*Proof.* x_j² = a+x_{j+1}, so x_j = ±s(x_{j+1}) with the sign of Re x_j when Re x_j ≠ 0. By (G2) x_j = s(x_{j+1}) for 2 ≤ j ≤ K+1, x_{K+2i} = w_i s(x_{K+2i+1}) and x_{K+2i+1} = −s(x_{K+2i+2}) for 1 ≤ i ≤ |w|. As σ_±(z) = ±√(a−s(z)), x_{K+2i} = σ_{w_i}(x_{K+2i+2}). So x_{K+2} = σ_w(x_n) and x_1 = −a = −s(x_2) = −s^{K+1}(x_{K+2}). (The relation x_1 = −s(x_2) holds as Re(−a) < 0.) ∎

**Lemma 9 (disjointness).** Let a∈B. For (k,u) with 1 ≤ k ≤ K let E(k,u) = {x: x² = a−s^{k+1}(σ_u(z)), z∈V_a}. These sets are pairwise disjoint. (E(K,w) is the central one.)
*Proof.* Let x∈E(k,u)∩E(k',u') with points z,z'∈V_a and times N = k+2+2|u| ≤ N' = k'+2+2|u'|. The points g_a^j(x), 1 ≤ j < N, computed from (k,u) are −s^{k+1}σ_u(z), then s^iσ_u(z) for i = k,…,1, then alternately σ_{u₁…}(z) type points and −s(σ_{…}(z)), and g_a^N(x) = z. Their real parts have the signs −, + (k times), u₁, −, u₂, −, …. They are nonzero because Re s > 0, and Re of a principal root is positive.
If N = N' the two sign sequences for 1 ≤ j < N agree. If k = k' then u = u'. If k < k', then k' ≥ k+2 by parity and |u| ≥ 1. At j = k+3 the first sequence has − and the second has + as k+3 ≤ k'+1. This is a contradiction. If N < N', then z = g_a^N(x)∈V_a is in the second list one of the points s^iσ_{u'}(z') with i ≥ 1, or −s(σ_v(z')) with a suffix v of u' (maybe empty), or σ_v(z') with a nonempty suffix v
(the first point −s^{k'+1}σ_{u'}(z') is excluded since N ≥ 3). We show that the first two kinds have |Re| > (1+ε₀)|y_a|, so that they are not in V_a ⊂ V_a⁺. The points −s(σ_v(z')) and s(σ_{u'}(z')) (the case i = 1) are ± points of s(A), because V_a ⊂ A and σ_±(A) ⊂ A, and the claim is the third condition of (G4).
For i ≥ 2 the point is s(ζ) with ζ = s^{i−1}σ_{u'}(z') and Re ζ > 0. The set s(A) is not contained in A, so this case needs another argument. For a number q with Re q > 0, (Re √q)² = (|q|+Re q)/2 ≥ Re q. With q = a+ζ this gives Re s(ζ) ≥ √(Re a+Re ζ) > √(Re a) > R_A > (1+ε₀)|y_a|, by the last
condition of (G4). The third kind is not in V_a by (G5). Contradiction. ∎

**Proposition 6 (base level).** Assume (G1) to (G7). There is a level structure 𝓛₀ on a domain P ⊂ B with P∩R = I, I the component of I(K,w) with [p,q] ⊂ I ⊂ [p',q'], with V(a) = V, h_a(v) = y_a T_{c(a)}(v), χ(a) = T_{c(a)}^{-1}(x_n(a)/y_a), and W_a ⊂ D(0,r_w), r_w = tan(artanh(r)/(1−γ)).
*Proof.* *Domain.* For v∈D, |T_{c(a)}(v)| ≤ 1+ε₀ < |x_n/y| on ∂B. By Rouché and (G3) x_n(a)/y_a = T_{c(a)}(v) has exactly one solution a(v) in B, and it is simple. So a(v) is holomorphic, and it is injective since T_c is. Uniqueness makes it real. P = a(D), χ = a^{-1}. By Lemma 8 the points of P∩R are in I(K,w). P∩R is an interval, the set of real a∈B with |x_n/y| < 1. It contains p and q and neither p' nor q', which gives the inclusions.
*Branches.* Let 1 ≤ k < K. ψ(a,v) = ±T_c^{-1}(ρ_kσ_u(y_aT_c(v))/y_a) is well defined, univalent in v and real by (G6), and T_c^{-1}(x/y) = tanh ω(x). For k = K and u of kind (K1) or (K2), a−s^{K+1}σ_u(z) = s^{K+1}σ_w(x_n(a))−s^{K+1}σ_u(z) is not 0 for a∈P and z∈V_a, because x_n(a)∈V_a and σ_uV_a∩σ_wV_a = ∅. (This last fact is part of the proof of Lemma 9: a point in the
intersection has two itineraries. If |u| = |w| the signs differ at some place. If |u| < |w| then z = σ_v(z') with a nonempty suffix v of w, against (G5), and in the same way for |u| > |w|.) So on the simply connected set P×D there is a holomorphic root x(a,v) of a−s^{K+1}σ_u(y_aT_c(v)), positive for real (a,v). We put ψ = ±T_c^{-1}(x/y). It is well defined with values in D(0,0.97) by (G7) and Lemma 7, and univalent.
*Central branch.* T_c is odd, so for |t| < r² the function E(t) = (T_c^{-1}(√t))² is well defined, univalent and real. κ_a(v) = E((a−s^{K+1}σ_w(y_aT_c(v)))/y_a²) is univalent, κ_a(χ(a)) = E(0) = 0 by Lemma 8. W_a ⊂ D(0,r_w) by (G7) and Lemma 7.
Item 4 is Lemma 9 together with the remark that x and −x with the same (k,u) and x = ρ(z), −x = ρ(z') give equal squares, so z = z' by injectivity and x = 0, which was excluded. Item 5 is Lemma 6 and the discussion of the good side. sup θ_i < 1 since the items are finitely many. ∎

**Lemma 10 (extension).** Let λ be a word of 𝓛₀. If λ = ∅ let R = R_x, otherwise let R be the extension radius of the item that covers the last letter. There is a univalent real map A: D(0,R)→C with A((−1,1)) = P_λ∩R and, for q∈(−1,1) and a = A(q), y_aT_{c(a)}(χ_λ(a)) = q y_a. That is, q is the coordinate x/y of the current point of the orbit of 0.
*Proof.* λ = ∅: by (G3) x_n(a)/y_a = q has exactly one solution in B₂ if |q| < R_x. It is simple, and A is holomorphic, real and injective. For real q in (−1,1) the solution is in I (same equation with v = T_c^{-1}(q)). λ = λ'i with branch ±ρ_kσ_u: for |q| < R solve χ_{λ'}(a) = ±T_c^{-1}(ρ_kσ_u(qy_a)/y_a), a∈P_{λ'}. The right side is
defined, holomorphic in (a,q), and it stays in a compact subset of D for a∈P. For R > 1 or k < K this is the statement that ρ_kσ_u(D(0,R|y|)) passes. For R = 1, k = K the root of a−s^{K+1}σ_u(z) must exist on |z| < |y_a|. The value is 0 only if σ_u(z) = σ_w(x_n(a)). If u and w differ at some place where both are defined, this is impossible, because the first different letters give points σ_±(·) with real parts of
different sign and the maps σ_± are injective. If u = wv, v nonempty, it says x_n(a) = σ_v(z)∈V_a∩σ_v(V_a⁺), excluded by (G5). If w = uv, v nonempty, it says z = σ_v(x_n(a)), excluded by (G7) as |z| < |y_a|. The bound |x/y| ≤ ρ₀ of (G7) gives compactness. So as in Lemma 5 there is a unique solution a = A(q), holomorphic and real in q. A(q) = A(q') gives equal
values ρ_kσ_u(qy_a) = ρ_kσ_u(q'y_a), so q = q'. For q∈(−1,1) put v = T_{c(a)}^{-1}(q)∈(−1,1). The equation is χ_{λ'}(a) = ψ_i(a,v), that is a∈P_λ, χ_λ(a) = v. ∎

**Proposition 7 (loss at the base level).** Assume (G1) to (G7) and the hypotheses of Proposition 5. Let θ = sup θ_i for 𝓛₀, r as in (G7), Φ = Φ_{r_w,θ}, j₀ = ⌊−log θ/h⌋ ≥ 1. Let states be the radii in 𝓡 and the state 1. Suppose numbers H^R_m satisfy H^R_m = 2rΦ(30)/(1−√θ) for m ≥ 600, where (C) holds at ℓ = 30 and r'(30) ≤ r_0, and for m < 600
- H^1_m ≥ min(1, 2rΦ(mh)+max_R H^R_{m+j₀}),
- for R∈𝓡: H^R_m ≥ min(H^1_m, sup_{t∈[0,1]} S_t), S_t = [ (F_t(r/R)−F_t(−r/R))Φ(mh) + Σ_c m_t(c) H^{R(c)}_{m+j(c)} ]/(F_t(1/R)−F_t(−1/R)),
- H^R_m nonincreasing in m and nonincreasing in R.

Here c runs over the cells of the partition of [0,1] by all l₀, l₁, m_t(c) = F_t-mass of ±c/R, and j(c) = ⌊L/h⌋ with the smallest L, and R(c) the smallest R, of all items whose interval contains c. (If no item contains c, any values may be used.) Then Λ(𝓛₀) ≤ H^{R_x}_0.
*Proof.* As in Proposition 5, by induction on the number of events. Let q^R_n(ℓ) be the supremum of the fractions of P_λ∩R discarded within n events over words λ with ℓ(λ) ≥ ℓ whose last letter is in state R (for λ = ∅, R = R_x, ℓ = 0). Use the map A of Lemma 10 and Lemma 3 with the coordinate q = x/y. If χ_λ(a)∈W_a then |q| < r by (G7). The part of P_λ∩R where this holds is P'∩R or is discarded, so its cost
is at most Φ(ℓ) by Proposition 5, since 𝓛' has type (r',g') with r', g' computed from (r_w,θ,Π). If χ_λ(a)∈ψ_i(a,D) then |q| lies in the interval of the item that covers i, so −log θ_i ≥ L and the new state is at least the smallest R of the items that contain |q|. The cost is at most H^{R(c)}_{m+j(c)} by monotonicity. If no item contains |q| the point never returns to V and costs nothing.
For R∈𝓡 the mean is at most sup_t S_t over t∈[−1,1]. The function of q is even and F_{−t}(−x) = −F_t(x), so t∈[0,1] is enough. For R = 1 the central part has relative length ≤ 2r and the rest is at most the maximum. A map that extends to D(0,R) also extends to D, so the bound for state 1 holds for all states. The part ℓ ≥ 30 is as in Proposition 5. ∎

## 7. Kept parameters are not regular

**Proposition 8.** Let a∈P∩R be kept by the process started at 𝓛₀. Then g_a has no attracting cycle.
*Proof.* Assume there is one, of period m. By Fatou's theorem 0 lies in a component U of its immediate basin in C, and g_a^m(U) ⊂ U. The orbit of 0 is real, so the cycle is real. U is simply connected and real, so J = U∩R is an open interval: if a real point between two points of J were not in U, a path in U that joins the two points, together with its
conjugate, would contain a loop in U around a point outside U. We have 0∈J and g_a^m(J) ⊂ J. Let V^{(0)} = V(a) and V^{(j)} the intervals of the levels that the process of a visits, each containing 0. The end points of V^{(j)}, and of the central domain h(W_a∩R) of each level, are eventually mapped to a repelling fixed point, so they are not in J. Hence J ⊂ V^{(j)} and J is contained in
the central domain of each level. As g_a^m(0)∈J, the first return time N_j of 0 to V^{(j)} is at most m.
If there are infinitely many levels, each change happened under (C), so Π_λ ≤ 0.3 and λ ≠ ∅. By Proposition 1 N_0 < N_1 < N_2 < …, which contradicts N_j ≤ m. If there is a last level, the orbit of 0 enters the central domain of this level at a time in [1,m]. The first return map to V^{(j)} sees every visit to V^{(j)}, so after finitely many events the process reaches χ_λ(a)∈W_a. Then a is discarded or
passes to a new level. Both are impossible. ∎

**Corollary 9.** If (G1) to (G7) and the hypotheses of Propositions 5 and 7 hold for a base piece with P∩R = I, then almost every kept parameter gives a λ∈Ω⁺, and the set of these a∈I has measure ≥ (1−H^{R_x}_0)|I| ≥ (1−H^{R_x}_0)(q−p).
*Proof.* Propositions 7 and 8 and the theorem of Lyubich quoted in Section 0. ∎

## 8. Verification of (G1) to (G7) by finitely many ball computations

**Lemma 11 (torus).** Let f be holomorphic in a neighbourhood of B̄×D̄. Then sup|f| is attained on ∂B×∂D and so is min Re f. *Proof.* Apply the maximum principle in each variable to f and to e^{−f}. ∎

Every set A, V_a⁺, D(0,R|y_a|) is written as {uϱ(a): |u| < 1} with ϱ holomorphic (constant or a multiple of y_a). Then all functions are functions of (a,u). A composition of square roots is treated from the inside: if the radicand has positive real part on the torus, it has positive real part on B̄×D̄ by Lemma 11, so the root is holomorphic there. In the same way the sign conditions (G2) and
the upper bounds of |f|, of |Im ω| and of |tanh(ω−m)| (when |Im ω| < π/4 is known) pass from the torus to the inside. For lower bounds |f| > c with f = ±√(..) nonvanishing use 1/f. The torus is covered by balls (arcs of ∂B times arcs of the unit circle), and each function is evaluated in complex ball arithmetic.

**Points near the corner ±y.** Let ζ = α+η. Since s(ζ)²−α² = ζ−α and s(−α)² = a−α,

 s(ζ)+α = η/(s(ζ)−α) =: d₁(ζ),  σ_−(ζ)−α = −d₁(ζ)/(σ_−(ζ)+α),  y²−ρ_1(ζ)² = d₁/(s(s(ζ))+s(−α)),  (σ_+σ_+(ζ))²−y² = d₁/((σ_+(ζ)−α)(s(σ_+(ζ))+s(−α))).

(Each is one difference of squares. For the second, (σ_−(ζ))²−α² = a−s(ζ)−α² = −α−s(ζ) = −d₁. For the last, σ_+(ζ)+α = −d₁/(σ_+(ζ)−α) and (σ_+σ_+(ζ))²−y² = s(−α)−s(σ_+(ζ)) = −(α+σ_+(ζ))/(s(−α)+s(σ_+(ζ))).) No cancellation occurs in these formulas. Let X be ρ_1 ("in") or σ_+σ_+ ("out") and h_X = ±(y²−X²) with the sign that makes it positive for real points. Then

 (y+X)/(±(y−X)) = (y+X)²/h_X,  and Ω_X(ζ) := (1/2c)Log((y+X(ζ))²/h_X(ζ)).

To use Lemma 11 note that Re(h_X/(y+X)²) > 0 on the torus passes to the inside (the denominator does not vanish because Re y, Re X > 0). There the reciprocal has positive real part too, so Ω_X is holomorphic. In the "in" case Re((1+q)/(1−q)) > 0 also gives |q| < 1, q = X/y, and Ω_X = ω(X).

**Lemma 12 (outside).** Let |c−1| ≤ γ ≤ 0.02 and let x satisfy (x+y)/(x−y) = e^{2cω̂} with |Im ω̂| < π/4−(π/2)|1−1/c|. Then x ∉ V_a.
*Proof.* If x = y tanh(cω), |Im ω| < π/4, then (y+x)/(y−x) = e^{2cω}, so e^{2cω} = −e^{2cω̂} and ω = ω̂+iπ(m+1/2)/c with an integer m. The last term has imaginary part of modulus ≥ (π/2)Re(1/c) ≥ (π/2)(1−|1−1/c|). So |Im ω| ≥ (π/2)(1−|1−1/c|)−|Im ω̂| > π/4, a contradiction. ∎

**Lemma 13 (tails).** Let d = 1/4 and assume the formulas above are defined for |η| ≤ d and a∈B̄. Let q_c = sup{|σ_−(α+η)−α|/d: |η| = d} < 1, e_X(η) = (1/2c)Log[ (h_X(ζ)/(h_X(σ_−ζ)μ))·((y+X(σ_−ζ))/(y+X(ζ)))² ], ζ = α+η, and E_X = sup{|e_X|: |η| = d, a∈∂B}. Let N be a connected set with σ_−^{J}(N) ⊂ D(α,d') for all a, d' < d. Then for z∈N and j ≥ J the point X(σ_−^j z) equals y·tanh(cω_j) ("in")
or satisfies (X+y)/(X−y) = e^{2cω_j} ("out") with ω_j = Ω_X(σ_−^Jz)+(j−J)(log μ(a*))/2+e, |e| ≤ E_X d'/(d(1−q_c)).
*Proof.* By the Schwarz lemma |σ_−(α+η)−α| ≤ q_c|η| for |η| ≤ d. So the points σ_−^jz have η_j with |η_j| ≤ q_c^{j−J}d'. h_X(ζ) is η times a nonvanishing function and so is σ_−(ζ)−α. So the argument of Log in e_X is holomorphic and nonvanishing in |η| ≤ d. Its value at η = 0 is σ_−'(α)^{-1}/μ = 1, because (g_a²)'(α) = μ. Its real part is positive on the boundary, hence inside. So e_X is holomorphic,
e_X(0) = 0, and |e_X(η)| ≤ E_X|η|/d. By definition exp(2c·(ω+(1/2c)log μ+e_X)) is the value of (y+X)²/h_X at σ_−ζ if exp(2cω) is its value at ζ, and (1/2c)log μ(a) = (1/2)log μ(a*). Now add up from J to j−1 and use Σ q_c^i ≤ 1/(1−q_c). ∎

The translation (j−J)(log μ(a*))/2 is real, so by Lemma 2(c),(d) one bound of |Im ω| and of the δ-diameter for Ω_X∘σ_−^J, with radii enlarged by the bound of |e|, holds for all j ≥ J.

**(G4).** The first three conditions are direct evaluations on the torus, the inclusion σ_±(A) ⊂ A with 1500 arcs of the circle. For the last one Re a is bounded from below on the balls that cover ∂B.

**(G5).** By symmetry (V_a = −V_a) let u₁ = +. The words u are: (+), (+,−,…), (+,+,−^j) with j ≥ 0, and (+,+,−^j,+,…) with j ≥ 0. As V_a⁺ ⊂ A and σ_±(A) ⊂ A the sets σ_u(V_a⁺) are contained in σ_+(V_a⁺), σ_+σ_−(A), σ_+σ_+σ_−^j(V_a⁺), σ_+σ_+σ_−^j(σ_+(A)). Lemma 12 is applied to each, for j ≥ 5 by Lemma 13 with X = σ_+σ_+.

**(G6).** For k = 1 and u = (−^j,…) the same with X = ρ_1 and N = V_a⁺, D(0,R_x|y|), σ_+(A). For k ≥ 2 the whole ρ_k(A) passes. Items: every word with |u| ≤ 4 is an item, with the enclosure of the real trace {ρ_kσ_u(±y)/y}. All words that begin with a given word u₅ of length 5 form one item, with the set ρ_kσ_{u₅}(A) for the diameter and the real trace of ρ_kσ_{u₅}((α,−α)). For k = 1 and u₅ = (−,−,−,−,−) the diameter comes from Lemma 13. All
of them have R = R_x. For innermost letters: σ_±(D(0,R_x|y|)) ⊂ σ_±(A).

**(G7).** The words u = v of kind (K1) are items by themselves. The words (v,e,u') of kind (K2) are items by themselves for |u'| ≤ 1 if v ≠ w, and for |u'| ≤ 2 if v = w. All words that begin with a given (v,e,u'), |u'| = 2 (or 3 if v = w), form one item, with the set A in place of V_a⁺ and (α,−α) in place of V, as in (G6). The bound of |x/y| comes from sup|a−s^{K+1}σ_u(z)|/|y|². The diameter is the smaller one of 2ϱ/(1+ϱ²), ϱ = tan(artanh(ρ₀)/(1−γ)), and of the direct value, when the radicand has positive real part. The state R of the item is the largest
element of 𝓡 (not above R_x) for which ρ_Kσ_u(D(0,R|y|)) passes, and R = 1 if there is none. For a grouped item R = R_x if ρ_K(σ(A)) passes for the σ of the prefix or of a shorter prefix, and R = 1 otherwise.

**Cover of all words, with the lines of the program.** Every branch is ±ρ_kσ_u, so it is enough to run through (k,u) with 1 ≤ k ≤ K. The symbol * stands for an arbitrary finite word, possibly empty. J denotes a run of j signs −. "Direct" means one evaluation on the torus. Line numbers refer to `verify.py`.

| Family of (k,u) | Set whose image is bounded | Used for | Lines |
|---|---|---|---|
| (G5): u = (+) | σ_+(V_a⁺), direct | V_a∩σ_u(V_a⁺) = ∅ | 170 |
| (G5): u = (+,−,*) | σ_+σ_−(A), direct | same | 170 |
| (G5): u = (+,+,J), j ≤ 4 and j ≥ 5 | σ_+σ_+σ_−^j(V_a⁺), corner formula, Lemma 13 for j ≥ 5 | same | 172, 173 |
| (G5): u = (+,+,J,+,*), j ≤ 4 and j ≥ 5 | σ_+σ_+σ_−^j(σ_+(A)), as before | same | 172, 173 |
| (G5): u beginning with − | mirror images of the four families | same | none, by V_a = −V_a |
| k < K, \|u\| ≤ 4 | ρ_kσ_u(V_a⁺) | one item per word | 203 |
| k < K, \|u\| ≥ 5, u = (u₅,*), except k = 1 and u₅ = (−,−,−,−,−) | ρ_kσ_{u₅}(A) | one item per u₅ | 199 to 202 |
| k = 1, u = (J) or (J,+,*), j ≥ 5 | ρ_1σ_−^j(V_a⁺) and ρ_1σ_−^j(σ_+(A)), Lemma 13 | two items | 189 to 191 |
| k = 1, extension to R_x: u = (J) and u = (J,+,*) | ρ_1σ_−^j(D(0,R_x\|y\|)) and ρ_1σ_−^j(σ_+(A)) for j ≤ 4, Lemma 13 for j ≥ 5 | the value R = R_x | 186 to 190 |
| 2 ≤ k < K, extension to R_x, all u | ρ_k(A) | the value R = R_x | 192 |
| k = K, u = v of kind (K1) | ρ_Kσ_v(V_a⁺) | one item, own R | 235 |
| k = K, u = (v,e,u'), \|u'\| ≤ 1 (≤ 2 if v = w) | ρ_Kσ_u(V_a⁺) | one item, own R | 229, 235, 236 |
| k = K, u = (v,e,u',*), \|u'\| = 2 (3 if v = w) | ρ_Kσ_{(v,e,u')}(A) | one item | 228, 235, 236 |
| k = K, u = w | {x: x² = a−s^{K+1}σ_w(z)}, z∈V_a⁺ | the radius r of W_a | 239, 240 |
| k = K, all other u | no real point (Section 5) | no item | 233, 234 |

The families are complete. For k < K a word has length ≤ 4 or has a prefix u₅ of length 5. For k = K let v be the longest common prefix of u and w. If u = v ≠ w, u is of kind (K1) or gives no real point. If u = w it is the central branch. Otherwise the letter after v is e or −e, and −e gives no real point. In (G5) a nonempty word with first letter + is (+), or continues with −, or continues with +,
and then the run of minus signs after (+,+) either ends the word or is followed by +.

**Real traces.** For real a∈[p',q'], divided into 16 subintervals, |ρ_kσ_u(z)|/y is monotone in z∈V, so the values at z = ±y (or ±α) with interval a give l₀ and l₁.

**(G1), (G3).** Direct evaluation. The winding number is computed from 256 arcs of the circle. On each arc f = x_n/y is in a ball that does not contain 0 with radius < 0.7|centre|, and the arguments of consecutive centres differ by δ_i with |δ_i| < 1.5. Let f_i be the value of f at the common end point of arcs i and i+1. In ball i the argument has a continuous branch that differs from the argument of the centre by less than arcsin 0.7 < 0.78. So the change of arg f from
centre i to f_i (inside ball i) and from f_i to centre i+1 (inside ball i+1) is less than 1.56 in modulus. It is congruent to δ_i mod 2π, and 1.56+1.5 < 2π, so it is δ_i. The sum of the δ_i is therefore the total change of arg f along the circle.

## 9. The numbers

**Rounding model.** The program works in IEEE double precision. A complex ball has a centre and a radius, and the radius is enlarged after every operation. This is not directed rounding, so we say what the enclosures rest on.
(1) *Basic operations.* A complex sum, product or quotient of doubles is a short sequence of correctly rounded real operations, and its relative error is below 10^{-14}. The program enlarges each radius by at least 4·10^{-13} times the modulus of the result (the number E0), and by the factor 1+4·10^{-13} or more.
(2) *Complex roots, exponentials and logarithms.* The library value c is accepted only after a test at run time that uses basic operations. For a root: |c²−z| ≤ 10^{-12}|z| and Re c > 0, so c has a relative error below 10^{-12}. For exp the value is compared with a Taylor polynomial of degree 16 at z/128, followed by seven squarings. For |z| < 64 the truncation error is below 10^{-19}, and the rounding error of the polynomial
is multiplied by at most 128 in the squarings, which leaves a relative error below 10^{-12}. For a logarithm this exponential of c is compared with z, and |Im c| ≤ 1.5708 selects the principal branch. If a test fails the program stops. The enlargements for these functions are at least 1.6·10^{-12}(1+|c|) for log, 1.6·10^{-12}√|z| for roots and 3.2·10^{-12}|c| for exp.
(3) *Real library functions.* For real exp, expm1, log, log1p, tan, atanh, tanh, sin, cos, sqrt and the modulus of a complex number we assume a relative error below 10^{-12}. (Usual libraries reach about 10^{-15}.) This is an assumption on the software and it is not proved here. The scalar formulas that use them carry outward factors 1+4·10^{-12} in the geometry and 1+10^{-12} in each step of the sums.
(4) *Sums.* The sums in Propositions 5 and 7 have nonnegative terms and fewer than 1000 terms each. They carry a factor 1+10^{-12} on each probability and on each step, and 1+10^{-9} on the result. Floors of −log θ/h are taken after a factor below 1. The constant π is replaced by a double below or above it, on the safe side.
(5) *Tests.* Claim 1 is a test and not a proof: with the enlargement reduced to 4·10^{-16} per operation, 13,500 random balls are compared with 50-digit arithmetic, and no violation occurs. The whole program was also run with other enlargements. With 4·10^{-16} and with 4·10^{-13} (1000 times larger, the default) the 217 pieces and all printed numbers are the same. With 4·10^{-12} only 66 pieces pass, because balls near
the corner become too large, and these 66 pieces alone still give the bound 0.01007 > 1/100.

| Statement | Where it is checked |
|---|---|
| T monotone, F(T) ≤ T with factor 1+10^{-9}, H_m(r_0,g) < 1, r'(e^{−30}) ≤ r_0 (Proposition 5) | functions `step`, `pmass`, Claim 2 |
| (G1) to (G7) for each piece | function `geometry`, Claim 3 |
| the recursion of Proposition 7 | function `loss` |
| the sum | `main`, Claim 4 |

Claim 5 is the statement on local densities at the end of this section. Claims 2 to 5 are rigorous statements under the rounding model above. Claim 1 is a test.

In `loss` the supremum over t∈[0,1] is taken over 300 cells [t₁,t₂]. For 0 ≤ x₁ < x₂ < 1 the difference F_t(x₂)−F_t(x₁) is nondecreasing in t, because ∂_tF_t = 2F_t² and F_t is nonnegative and increasing on [0,1). F_t(−x₁)−F_t(−x₂) is nonincreasing in t, by the same formula and since F_t(−x)² is increasing in x∈[0,1). F_t(x)−F_t(−x) = 2x(1+x²)/((1+x²)²−4t²x²) is nondecreasing in t ≥ 0. So on a cell the numerator is bounded by the
positive parts at t₂ plus the negative parts at t₁, and the denominator is bounded from below by its value at t₁.

*Result.* The hypotheses hold for 217 base pieces with 2 ≤ K ≤ 6 (the list is in `runs/pieces.csv`). Ten more words were tried, one of the containment checks failed for them, and they are not used. By Section 5 the pieces are disjoint. All lie in 3.928 < λ < 4. Since dλ/da = 2/√(1+4a) is decreasing, the λ-measure of the good set of a piece is at least (1−H₀)(q−p)·2/√(1+4q) by Corollary 9.
The sum over the 217 pieces is at least 0.01194 > 1/100. This proves the theorem. ∎

*Local densities (Claim 5).* For one piece let I_λ ⊃ [λ(p),λ(q)] be the λ-image of [p',q']. The good set inside [λ(p),λ(q)] has relative measure at least ((1−H₀)·len − (|I_λ|−len))/|I_λ| with len = 2(q−p)/√(1+4q). The program evaluates this for the piece with the smallest loss and for the longest piece with loss at most 1/4.

## 10. What is new and what is not

- The idea to control the critical recurrence with puzzle pieces in the dynamical plane and in the parameter plane is known (Yoccoz, Lyubich, Buff and Hubbard). Shishikura announced a proof of Jakobson's theorem with puzzles that aims at the measure. We found an abstract and the programme entry of a talk (6 June 2012), both without a number. The slides are not linked there and we have not seen them, so we cannot exclude that they contain a number. New here is a complete argument with explicit constants: the δ-diameters as the only geometric data, the corner coordinate T_c, the level change of Proposition 1 with explicit (r',g'), and the loss recursion.
- Earlier explicit bounds: Luzzatto and Takahasi (Nonlinearity 19 (2006), arXiv math/0508302) prove more than 10^{-5000}. The thesis of Yu-Ru Huang (University of Maryland, 2012) states in Theorem 1, formula (1.1), that |M|/|T₀| ≥ 1.58382·10^{-16} for a set M of parameters with an absolutely continuous invariant measure in T₀ ≈ [3.99512595000, 3.99513000706]. The length of T₀ is about 4.06·10^{-6}, so |M| is at least about 6.4·10^{-22}. We read this theorem in the full text of the thesis. We did not check its proof.
- The proof uses Lyubich's theorem that almost every real quadratic map is regular or stochastic. So the bound depends on this theorem, and the proof does not give an explicit Lyapunov exponent for the kept parameters.
- Not optimal: numerical estimates of the measure of Ω⁺ are near 0.386 (Galias, dated 28 December 2024). The value 1/10 is not reached.
