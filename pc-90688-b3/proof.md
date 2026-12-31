# Rotation error of order R^-2 for the spin and the energy of the 3D Ising model

Setting: PC-90688, block B3 (rotational invariance). Everything here concerns two-point functions.

**Credit.** The mechanism (two families of mirrors, continuation in the angle, harmonics divisible by 4) is due to Qiu, arXiv:2611.35889, who proved that every subsequential scaling limit of the two-point function is rotation invariant. S. Xu (Zenodo 25711174, 28 December 2026) proved a relative error C s on Fourier circles of radius s (Theorem 1.1). Theorem 1.2 there bounds a different quantity: the inverse correlation length depends on the direction by a relative amount of at most C a² log(e/a), where a is the axial mass, and the power 2 is optimal for it. We do not treat the correlation length. The extension to a tube (Lemma 3), the growing strip and the passage from circles to spheres are in Xu's paper. New here are: the power 2 in place of 1 (it is optimal in the class of kernels), derivative bounds without loss (Theorem B), the real space error R^-2 (Theorem C), its consequences for the Ising spin at all β <= β_c (Theorem D), and the same for the energy (Theorem E). The step that gives the power 2 is to continue log S and not S. Its imaginary part is bounded by π on every slice (Lemma 2), so no growth has to be paid for. Earlier rates in the same real space units were delta < 1/6 (issue #4785) and delta < 3/4 (issue #9042), for spin and energy. Huang (hexagonmath.org/2612.02399v2, Theorem 6.2, unrefereed) states an error C R^{-α} for all spin correlations at β_c, with an unspecified α > 0 that may depend on the number of spins and on the compact set of configurations. Hostetler (hexagonmath.org/2612.06251v1, d = 2) and Wang (hexagonmath.org/2612.02303v2, Theorem D, d = 3) are further unrefereed texts on rotation invariance of limits, without a rate. The power 2 agrees with the exponent ρ ≃ 2 found by non-rigorous methods for the anisotropy of the two-point function in Campostrini, Pelissetto, Rossi and Vicari, arXiv:cond-mat/9705086. The light cone in Section 9 is not new. It is Theorem 1 of Yates, Zenodo 25552313.

## 0. Definitions and results

`d >= 2`. `e_1,...,e_d` is the standard basis. The *normals* are the vectors `±e_i` and `±e_i±e_j` (i ≠ j). For a normal v, `θ_v` is the orthogonal reflection in the hyperplane v^⊥, which contains lattice sites. `θ^b(x) = (1-x_1,x_2,...,x_d)` is the bond mirror. `q >= 0` is an integer.

A real function G on Z^d, summable, not identically 0, invariant under all signed permutations of the coordinates, belongs to the class **K_q** if

- (M_q) for every normal v, all finite families x_i in Z^d with x_i·v >= q and real c_i: `sum c_i c_j G(x_i - θ_v x_j) >= 0`.

For q = 0 this is reflection positivity in all site mirrors. For q >= 1 the points must keep a distance from the mirror. This is the situation of an observable that is spread over several sites. We say that G has property

- (B_q) if `sum c_i c_j G(x_i - θ^b x_j) >= 0` for all finite families with x_{i,1} >= q+1.

Real symmetric forms which are nonnegative on real vectors are nonnegative on complex vectors (with c_i times the conjugate of c_j). We use this freely.

`S(k) = sum_x G(x) e^{ik·x}`. It is continuous, real, 2π-periodic and invariant under signed permutations.

**Layer sums.** Axial chart: u = k_1, transverse momentum p in R^{d-1}, `H_n = sum_y G(n,y) e^{ip·y}`. Diagonal chart: σ = (k_1+k_2)/2, u = τ = (k_1-k_2)/2, other momenta p' in R^{d-2}, `H_n = sum_{x_1-x_2=n} G(x) e^{iσ(x_1+x_2)+ip'·x'}`. Since k_1x_1+k_2x_2 = σ(x_1+x_2)+τ(x_1-x_2), in both charts `S = sum_{n in Z} H_n e^{inu}`. By symmetry H_{-n} = H_n, and H_n is real. The same definitions are used for every other coordinate or pair of coordinates and for the signs ±.

For q >= 1 let A > 0 be a number with

(0.1) `|H_n - H_{n+1}| <= A` for 0 <= n <= 2q, in the axial charts for all real p, in the diagonal charts for |σ| <= 3π/4 and all real p'.

A summable G has such an A. The point is that all constants below depend on G only through A. Put K = 0 if q = 0, and K = C_2 A if q >= 1, where C_2 = C_2(q) is the constant of Lemma 2(b). C and c denote positive constants that depend only on d, q and on the orders of derivatives named, and may change from line to line.

**Theorem A (isotropy with the optimal power).**
(i) Let G be in K_0. Fix all momenta except k_1, k_2 at real values. On the circle k_1 = ρcosθ, k_2 = ρ sinθ with 0 < ρ <= 1/2, max log S - min log S <= 0.384 ρ².
(ii) Let G be in K_0. Then |log S(k) - log S(k')| <= 0.768 (d-1)|k|² for real |k| = |k'| <= 1/2.
(iii) Let G be in K_q. Then |log(S+K)(k) - log(S+K)(k')| <= C|k|² for real |k| = |k'| <= c.
(iv) In (i) and (ii) no power larger than 2 is possible uniformly in the class, and the constant in (i) cannot be smaller than 1/24, and for d = 2 not smaller than 1/12.

**Theorem B (no loss in the derivatives).** Let G be in K_q. There is a function F on (0,c] with D(k) = log(S(k)+K) - F(|k|) satisfying, for 0 < |k| <= c and every multi-index α, |∂^α D(k)| <= C_α |k|^{2-|α|}, and |∂^α F(|k|)| <= C_α |k|^{-|α|} for |α| >= 1.

**Theorem C (real space).** Let G be in K_q with (B_q), G >= 0 and S >= 0. Let X_R = sum of G(x) over max|x_i| <= R, and E_R = X_R + K.
(i) If d >= 3 there is a smooth function g on [1,∞) with |G(x) - g(|x|)| <= C E_R/R^{d+2} for |x| = R >= 1, and |g^{(j)}(r)| <= C_j E_r/r^{d+j} for j >= 0. In particular |G(x)-G(y)| <= C E_R/R^{d+2} for |x| = |y| = R.
(ii) For d >= 2, ψ in C_c^∞(R^d), O in O(d) and R >= 1: |sum_x G(x)[ψ(Ox/R) - ψ(x/R)]| <= C_ψ E_R/R². C_ψ does not depend on O or R.
(iii) The power R^{-2} in (i) is optimal in the class for d = 3.

**Theorem D (3D Ising spin).** Let G_β(x) = <σ_0σ_x>_β be the two-point function of the free state of the nearest-neighbour Ising model on Z^d, d >= 3. For all 0 <= β <= β_c Theorem C holds with K = 0 and E_R = X_R, with constants that depend only on d. For β < β_c Theorem A(i),(ii) and Theorem B hold too, with the same constants for all β, and |S_β(k)-S_β(k')| <= C for |k| = |k'| <= c. If d = 3 and β = β_c, then |G(x)/G(y) - 1| <= C/R for all lattice points |x| = |y| = R >= 1.

**Theorem E (3D Ising energy).** Let d = 3, ε_x = sum_{y~x} σ_xσ_y (six bonds), G^ε_β(x) = <ε_0ε_x>_β - <ε_0>_β². There is a constant K, the same for all β < β_c, with |S^ε(k) - S^ε(k')| <= C|k|²(S^ε(k)+K) for |k| = |k'| <= c. For all 0 <= β <= β_c, with X^ε_R the box sum of G^ε, |G^ε(x)-G^ε(y)| <= C X^ε_R/R^5 for |x| = |y| = R >= 1, and |sum_x G^ε(x)[ψ(Ox/R)-ψ(x/R)]| <= C_ψ X^ε_R/R². Again G^ε(x) = g(|x|)+O(X^ε_R/R^5) with g as in Theorem C.

*What depends on what.* Theorem C(ii), and so the smeared parts of Theorems D and E, use only Theorem A with (7.1) and (7.2). Theorem C(i), and so the pointwise parts of Theorems D and E, use Theorem B as well.

*Scaling limits.* Let μ_R be the measure sum_x G(x)δ_{x/R}/X_R. Theorem C(ii) says that for the Ising spin and the Ising energy |∫ψ∘O dμ_R - ∫ψ dμ_R| <= C_ψ R^{-2} for every rotation O, every R >= 1 and every β <= β_c. So every subsequential limit is rotation invariant (known for the spin, Qiu), and the distance to invariance at scale R is at most of order R^{-2}, before any limit is taken and without knowing that a limit exists.

## 1. Slices

**Lemma 1.** Let G be in K_q. In each chart, for real transverse momenta, there is a finite positive measure ν on (-1,1) with H_n = ∫λ^{n-2q}dν(λ) for all n >= 2q. If (B_q) holds, then ν(-1,0) = 0 in the axial charts.

*Proof.* Axial chart. Take v = e_1 and test vectors a_i(x) = e^{ip·y} on the layer x = (q+i,y), |y|_∞ <= L, i >= 0, with coefficients c_i. For x = (q+i,y), x' = (q+j,y') we have x-θ_vx' = (2q+i+j, y-y'). Divide the form by the number of y' and let L → ∞. By summability of G the form tends to sum c_i c̄_j H_{2q+i+j}, which is therefore >= 0.
Diagonal chart. Take v = e_1-e_2 and the layers x_1-x_2 = q+i with a_i(x) = e^{iσ(x_1+x_2)+ip'·x''}, where x'' are the other coordinates. For x in the layer q+i and y in the layer q+j, z = x-θ_vy = (x_1-y_2, x_2-y_1, x''-y'') has z_1-z_2 = 2q+i+j and z_1+z_2 = (x_1+x_2)-(y_1+y_2). For fixed y the map x → z is a bijection of the layer q+i onto the layer 2q+i+j. The same limit gives sum c_i c̄_j H_{2q+i+j} >= 0.
So the bounded sequence s_n = H_{2q+n} has positive Hankel forms. By Hamburger's theorem it is the moment sequence of a positive measure ν on R. Since s_{2n} is bounded, ν lives on [-1,1]. Since s_{2n} → 0 by summability, ν has no atoms at ±1.
If (B_q) holds, use the layers x_1 = q+1+i. Then x-θ^bx' has first coordinate 2q+1+i+j, so sum c_ic̄_jH_{2q+1+i+j} >= 0. This is ∫λ|f(λ)|²dν >= 0 for all polynomials f. Polynomials are dense in L²(ν) for a measure of compact support, so λdν >= 0. ∎

Write P_λ(u) = (1-λ²)/(1-2λcos u+λ²) = sum_n λ^{|n|}e^{inu}.

For q = 0 we get S = ∫P_λ(u)dν(λ) for every real u. Indeed for 0 < s < 1, sum s^{|n|}H_ne^{inu} = ∫P_{sλ}(u)dν. The left side tends to S as s → 1. For u not in 2πZ and not in π+2πZ, P_{sλ}(u) is bounded in s and λ, so dominated convergence applies. For u in 2πZ the integrand is monotone in s for λ > 0 and bounded for λ <= 0, and for u in π+2πZ the same holds with the signs of λ exchanged.

**Positivity for q = 0.** S(k) > 0 for all real k. If S(k) = 0 at one point, then ν = 0 in the axial chart in direction 1 there, so S vanishes for all k_1. Repeating this in the directions 2,...,d gives S = 0 everywhere and G = 0, which is excluded.

## 2. The logarithm on slices

Put w = cos u.

**Lemma 2.** (a) Let q = 0. For fixed real transverse momenta, S extends to a holomorphic function f of w in C minus ((-∞,-1] ∪ [1,∞)) without zeros, and log f, real on (-1,1), satisfies |Im log f| < π. If ν(-1,0) = 0, the same holds in C minus [1,∞).
(b) Let q >= 1 and c_1 = 1/32. There is C_2 = C_2(q) such that with K = C_2A, for the transverse momenta in (0.1), S+K extends holomorphically to W = {|w-1| < c_1} minus [1,1+c_1), takes no value in (-∞,0] there, and so has a logarithm with |Im log(S+K)| < π which is real for real w. For real w in W one has P+K/2 <= S+K <= P+2K, where P = ∫_{(1/2,1)}P_λ(u)λ^{-2q}dν(λ) >= 0.

*Proof.* (a) f(w) = ∫(1-λ²)/(1+λ²-2λw)dν. The denominator vanishes only for w = (λ+1/λ)/2, which lies on the cuts, so on compact subsets of the domain it is bounded away from 0 uniformly in λ in [-1,1], and f is holomorphic. Let Im w > 0. For λ > 0 the integrand is a positive multiple of 1/(a-w), a = (1+λ²)/(2λ) >= 1, and its argument is π-arg(w-a), in (0, π-arg(w-1)]. For λ < 0 it is a positive multiple of 1/(a+w), a = (1+λ²)/(2|λ|) >= 1, with argument -arg(w+a) in [-arg(w+1),0). For λ = 0 it is positive. So all values lie in the closed sector -arg(w+1) <= arg <= π-arg(w-1). Its opening is π-(arg(w-1)-arg(w+1)) < π, because arg(w-1) > arg(w+1). Hence the sector is a convex cone, the integral of a nonzero positive measure stays in the cone and is not 0. Both ends lie in (-π,π). For Im w < 0 conjugate. For w in (-1,1), f > 0. If ν(-1,0) = 0, the argument is in [0,π-arg(w-1)], the integral is holomorphic off [1,∞), and it is positive on (-∞,1).

(b) Constants C_q depend on q only. From ∫(1-λ)dν = H_{2q}-H_{2q+1} <= A we get ν((-1,1/2]) <= 2A. Let μ = λ^{-2q}ν restricted to (1/2,1). For 0 <= n < 2q and λ in (1/2,1), 0 <= λ^{n-2q}-1 <= C_q(1-λ). So Ã_n = H_n - ∫λ^ndμ = (H_n-H_{2q}) + ν((-1,1/2]) - ∫_{(1/2,1)}(λ^{n-2q}-1)dν satisfies |Ã_n| <= C_qA. As in Section 1 (Abel sums) S = P+R with P = ∫P_λ(u)dμ and

R = Ã_0 + 2 sum_{1<=n<2q} Ã_n cos(nu) + 2∫_{(-1,1/2]} sum_{n>=2q}λ^{n-2q}cos(nu) dν.

The last integrand is (cos 2qu - λcos((2q-1)u))/(1-2λw+λ²). For |w-1| <= 1/16 and λ in (-1,1/2], |1-2λw+λ²| >= (1-λ)²-2|λ|/16 >= 1/4-1/8 = 1/8. The numerators are Chebyshev polynomials in w. So R = H(w) with H holomorphic in |w-1| < 1/16, |H| <= C_qA, and H real for real w. By Cauchy's estimate |H'| <= C_qA for |w-1| < 1/32, and integrating from Re w to w gives |Im H(w)| <= C_3A|Im w|, with C_3 = C_3(q).

Next P = ∫c_λ/(a_λ-w)dμ with a_λ = (1+λ²)/(2λ) > 1, c_λ = (1-λ²)/(2λ), and M = ∫c_λdμ <= (3/2)2^{2q}∫(1-λ)dν <= 2^{2q+1}A. If Im w > 0, then Im P = Im w ∫c_λ|a_λ-w|^{-2}dμ, and by the Cauchy-Schwarz inequality |P|² <= M∫c_λ|a_λ-w|^{-2}dμ. So M Im P >= Im w |P|².

Choose C_2 so large that K = C_2A satisfies |H| <= K/2 and K²/(4·2^{2q+1}A) > C_3A. Suppose S+K = -x with x >= 0 at a point of W with Im w > 0. Then Re P = -x-K-Re H <= -K/2, so |P| >= K/2 and Im P >= Im w K²/(4M) > C_3A Im w >= |Im H|. So Im(S+K) > 0, a contradiction. For Im w < 0 conjugate. For real w in W, w < 1, P >= 0 and K+H is in [K/2,3K/2], so S+K >= P+K/2 > 0. Since S+K avoids (-∞,0] on W, its principal logarithm is holomorphic with |Im| < π. ∎

By continuity, for q >= 1, P+K/2 <= S+K <= P+2K and S+K >= K/2 > 0 also at w = 1 (u = 0), where P is finite because S is.

## 3. Extension to a tube

**Lemma 3** (for m = 2 this is Lemma 2.1 of Xu, Zenodo 25711174). Let Φ be bounded and continuous on R^m. Suppose that for each j and all real values of the other variables Φ extends in z_j to a holomorphic function in |Im z_j| < b, bounded by M. Then Φ extends to a holomorphic function bounded by M in the tube T_b = {|Im z_1|+...+|Im z_m| < b}.

*Proof.* The slice extension in z_j is jointly continuous in z_j and the other real variables x'. Let x'_n → x'. The slice functions z_j → Φ(z_j,x'_n) are holomorphic and bounded by M, so by Montel's theorem every subsequence has a further subsequence that converges locally uniformly in |Im z_j| < b. On the real line the limit is Φ(·,x') by continuity of Φ, so by uniqueness it is the slice function of x' everywhere. So all of them converge locally uniformly to it, which gives joint continuity. In particular the slice extension is measurable in all variables together, and Fubini's theorem applies to the integrals below.
Let Φ_ε be the convolution of Φ on R^m with the Gaussian density of variance ε in every variable. Φ_ε is entire and bounded on {|Im z| <= r} for every r. For v in R^m put h(v) = log sup_{x in R^m}|Φ_ε(x+iv)|. By the three lines theorem, applied to t → Φ_ε(x+i(v+t(v'-v))) on 0 <= Re t <= 1, where the real part of the argument stays real and runs over R^m, h is convex. If v = se_j with |s| < b, move the contour in the j-th integration variable to height s. This is allowed for each fixed value of the other integration variables, because Φ is holomorphic and bounded in the slice and the Gaussian decays. The integral over the other variables is taken afterwards. It gives |Φ_ε(x+ise_j)| <= M, that is h(se_j) <= log M. By convexity h <= log M on the convex hull of these segments, which contains {sum|v_j| < b}. Let ε → 0. By Montel's theorem a subsequence converges locally uniformly in T_b, and on R^m the limit is Φ. ∎

**Corollary.** If ℓ is real and continuous on R^m and in each variable, for real values of the others, has a holomorphic extension to |Im z_j| < b with |Im ℓ| <= π, then ℓ extends to a holomorphic function L on T_b with |Im L| <= π.

*Proof.* Φ_± = e^{±iℓ} have modulus 1 on R^m and at most e^π on the slices. They extend to T_b with bound e^π, and Φ_+Φ_- = 1 on R^m, hence on T_b. So Φ_+ has no zeros on the convex set T_b, and L = -i log Φ_+ is holomorphic there, with the branch equal to ℓ on R^m. |Im L| = |log|Φ_+|| <= π. ∎

By the uniqueness of holomorphic extensions L agrees with the slice extensions.

## 4. The complex circle

**Charts.** Let (u_1,u_2) be (k_1,k_2) (axial) or (σ,τ) (diagonal), the other momenta fixed and real. If one of u_1, u_2 is real, S is in the other one a slice as in Lemma 2. For the diagonal chart and complex σ this is the normal e_1+e_2, by the symmetry k_2 → -k_2, which exchanges σ and τ.

*Exact chart (q = 0).* z_j = log tan(u_j/2) maps 0 < Re u_j < π conformally onto |Im z_j| < π/2. With u = a+ib, tan(u/2) = (sin a+i sinh b)/(cos a+cosh b), so |Im z| = arctan(|sinh b|/sin a). For X, Y >= 0, arctan X+arctan Y < π/2 holds exactly if XY < 1. By Lemma 2(a) and the Corollary with b = π/2, log S extends to L with |Im L| <= π on

(4.1) 0 < a_1, a_2 < π, |sinh b_1 sinh b_2| < sin a_1 sin a_2.

*Local chart (all q).* Put t_j = 8 sin(u_j/2) and v_j = 2t_j/(1-t_j²). Then w_j-1 = -2sin²(u_j/2) = -t_j²/32, so |w_j-1| < c_1 means |t_j| < 1. The map v maps the half disc {|t| < 1, Re t > 0} conformally onto Re v > 0 (it is injective on the unit disc, and on t = iy it is 2iy/(1+y²), on t = e^{iφ} it is i/sin φ, both imaginary). For t in the half disc, t² is not in (-1,0], so w is in W. So z_j = log v_j is a chart with |Im z_j| < π/2, real z_j correspond to real u_j in (0, 2arcsin(1/8)), and log(S+K) extends to L with |Im L| <= π on {|arg v_1|+|arg v_2| < π/2}. Here the transverse momenta are any real numbers in the axial chart, and |σ| < 1 in the diagonal one, so (0.1) applies.

**Lemma 4 (explicit, q = 0).** Let 0 < ρ <= 1/2 and e^{4Y} = 42/ρ². The function θ → log S(ρcosθ,ρ sinθ), θ real, extends to a holomorphic function L(θ) in |Im θ| < Y with |Im L| <= π. It is even and has period π/2.

*Proof.* Let θ = t+iy, 0 < t < π/2, 0 <= |y| < Y. In the axial chart a_1 = ρcos t cosh y, |b_1| = ρ sin t sinh|y|, a_2 = ρ sin t cosh y, |b_2| = ρcos t sinh|y|. Since e^Y = 42^{1/4}ρ^{-1/2}, the quantity ρcosh Y = (42^{1/4}ρ^{1/2}+42^{-1/4}ρ^{3/2})/2 is increasing in ρ and at ρ = 1/2 it is less than 0.97. So 0 < a_j <= 1. We use sinh x <= x e^{x²/6} for x >= 0 (compare coefficients, (2n+1)! >= 6^n n!, by induction since (2n+2)(2n+3) >= 6(n+1)) and sin x >= x e^{-x²/5} for 0 <= x <= 1 (with s = x²/6 <= 1/6, sin x/x >= 1-s and -log(1-s) <= s+s² <= 6s/5). Then

|sinh b_1 sinh b_2| <= ρ² sin t cos t sinh²y exp(ρ² sinh²y/6), sin a_1 sin a_2 >= ρ² sin t cos t cosh²y exp(-ρ²cosh²y/5).

The factor sin t cos t cancels. So (4.1) holds if 2 log coth|y| > ρ²(sinh²y/6+cosh²y/5). The left side decreases and the right side increases with |y|, so it is enough to have >= at |y| = Y. There 2log coth Y = 4 artanh(e^{-2Y}) > 4e^{-2Y}, and the right side is ρ²[(11/120)(e^{2Y}+e^{-2Y})+1/60]. After multiplication by e^{2Y} the claim is (11/120)(42+ρ²)+ρ√42/60 < 4, which holds at ρ = 1/2 (value below 3.93) and hence for smaller ρ.

In the diagonal chart, with φ = π/4-θ, σ = (ρ/√2)cosφ and τ = (ρ/√2)sinφ. This is the same situation with the smaller radius ρ/√2, for which the height with 42/(ρ²/2) is larger than Y. It covers 0 < Re φ < π/2, that is -π/4 < t < π/4.

On the overlap 0 < t < π/4 both extensions are holomorphic and equal log S for real θ, so they agree. This gives L on -π/4 < t < π/2. The real function log S(ρcosθ,ρ sinθ) has period π/2 and is even, by square symmetry. So L(θ+π/2) = L(θ) for -π/4 < t < 0, first for real θ and then by uniqueness, and L extends periodically to the whole strip. ∎

**Lemma 5 (complex radius, all q).** There are c > 0 and α_0 > 0, depending only on q and d, such that the following holds. Let ρ = |ρ|e^{iα}, 0 < |ρ| <= c, |α| <= α_0, and e^{4Y} = c/|ρ|². Then log(S+K) at (ρcosθ,ρ sinθ,p'), p' real with |p'| <= c, extends from real ρ, θ to a function L(ρ,θ), holomorphic in (ρ,θ) for |Im θ| < Y(|ρ|), |α| < α_0, with |Im L| <= π, of period π/2 and even in θ.

*Proof.* Take α_0 = 1/40, θ = t+iy, π/10 < t < 2π/5, and y >= 0 (y < 0 is the mirror image). Since cosθ = cos t cosh y - i sin t sinh y and sinθ = sin t cosh y + i cos t sinh y, arg k_1 = α-a and arg k_2 = α+b with a = arctan(tan t tanh y), b = arctan(cot t tanh y).
If -b <= α <= a, then |arg k_1|+|arg k_2| = a+b. The angle between the complex numbers cosθ and sinθ is a+b. Since Re(cosθ·conj(sinθ)) = sin t cos t (cosh²y - sinh²y) = sin t cos t and |cosθ sinθ| = |sin 2θ|/2 <= cosh(2y)/2, cos(a+b) = sin 2t/|sin 2θ| >= sin(π/5)e^{-2y}. So π/2-(a+b) >= sin(π/2-(a+b)) >= sin(π/5)e^{-2y}.
If α > a, then tanh y < tan α_0 cot t, so tan b < cot²(π/10)tan α_0 < 0.24, and the sum (α-a)+(α+b) is below 2/40+0.24 < π/2-1. If α < -b, then in the same way tan a < tan²(2π/5)tan α_0 < 0.24 and the sum is below π/2-1.
In all cases |arg k_1|+|arg k_2| <= π/2-c_3e^{-2y} with c_3 = sin(π/5) < 1.
v_j/k_j is an even holomorphic function of k_j near 0 with a positive value at 0, so |arg v_j-arg k_j| <= C|k_j|² for |k_j| <= c. And |k_1|²+|k_2|² = |ρ|²cosh 2y <= |ρ|²e^{2y}. This is small, because |ρ|e^{y} <= c^{1/4}|ρ|^{1/2}. So |arg v_1|+|arg v_2| < π/2 as soon as C|ρ|²e^{4y} < c_3, which holds for y < Y if c is small. This gives L for π/10 < t < 2π/5. The diagonal chart with φ = π/4-θ and radius ρ/√2 gives L for -3π/20 < t < 3π/20.
The set of (ρ,θ) with |α| < α_0, |Im θ| < Y(|ρ|), π/10 < t < 3π/20 is connected, and both functions equal log(S+K) for real ρ, θ. So they agree. The strips together cover -3π/20 < t < 2π/5, an interval longer than π/2. The identities L(ρ,θ+π/2) = L(ρ,θ) and L(ρ,-θ) = L(ρ,θ) hold for real arguments and extend by uniqueness. ∎

**Lemma 6.** Let L be holomorphic in |Im θ| < Y with period π/2, even, and |Im L| <= π. Then L = sum_{j in Z} b_je^{4ijθ} with b_{-j} = b_j and |b_j| <= π/sinh(4|j|Y) for j ≠ 0. If L is real for real θ, then |b_j| <= 2/sinh(4|j|Y).

*Proof.* The Fourier coefficient of Im L(t+iy) at e^{4ijt} is (b_je^{-4jy}-b̄_{-j}e^{4jy})/(2i). Its modulus is at most π, and with b_{-j} = b_j it is at least |b_j|sinh(4|j||y|). Let |y| → Y. If the b_j are real, Im L(t+iy) = -2 sum_{j>=1}b_j sin(4jt)sinh(4jy). Multiply by sin(4jt) and integrate over a period: (π/2)|b_j|sinh(4j|y|) <= π∫_0^{π/2}|sin 4jt|dt = π. ∎

## 5. Proof of Theorem A

(i) By Lemmas 4 and 6, log S = b_0+2 sum_{j>=1}b_jcos 4jθ on the circle, and the oscillation is at most 4 sum_{j>=1}|b_j| <= 8 sum_{j>=1}1/sinh(4jY). With q̂ = e^{-4Y} = ρ²/42 <= 1/168 and sinh(4jY) >= e^{4jY}(1-q̂²)/2, this is at most 16q̂/((1-q̂²)(1-q̂)) <= (16/42)·1.0061 ρ² < 0.384ρ².

(ii) Rotations in the planes (d-1,d), (d-2,d-1), ..., (1,2) bring k to |k|e_1. The planar radii are at most |k|. So |log S(k)-log S(|k|e_1)| <= 0.384(d-1)|k|². Apply this to k and k'.

(iii) Take Lemma 5 for real ρ in place of Lemma 4. As e^{-4Y} = ρ²/c, the same sum gives an oscillation of at most Cρ² on every circle of planar radius ρ <= c with other momenta real and at most c. Then use the rotations of (ii).

(iv) It is enough to look at the circle in the plane (1,2) with the other momenta 0. Let G_m be the massive lattice Green function, S = 1/(m²+E), E(k) = sum 4sin²(k_i/2), m > 0. It is in K_0 and has (B_0). To see this note that in the axial chart S = 1/(B-2cos k_1) with B > 2, so H_n = Cλ^{|n|} with C > 0 and λ in (0,1). In the diagonal chart E+m² = B'-4cosσcosτ with B' > 4|cosσ|, so H_n = Cλ^{|n|} with C > 0 and λ in (-1,1) of the sign of cosσ. G is recovered from H_n by integration over the transverse momenta, and the forms in (M_0), (B_0) become integrals of |sum c_iλ^{n_i}e^{-ip·y_i}|² with positive weights (for (B_0) with the factor λ^{-1}). As m → 0, log S(ρ,0)-log S(ρ/√2,ρ/√2) → log(E(ρ/√2,ρ/√2)/E(ρ,0)). Since E = |k|²-(k_1^4+k_2^4)/12+O(|k|^6), this is ρ²/24+O(ρ^4). So the oscillation is of order ρ² uniformly in small m.
For the constant in d = 2 take S = 1/(m²+E'), E' = 4-4cos k_1cos k_2. In the axial chart S = 1/(B-4cos k_2cos k_1), and in the diagonal chart S = 1/(B'-2cos 2σ-2cos 2τ), so H_n = 0 for odd n and H_n = Cλ^{n/2}, C > 0, λ in (0,1), for even n >= 0. In both charts H_n is a moment sequence of a positive measure on (-1,1), so (M_0) holds. Here E' = 2ρ²-[(k_1^4+k_2^4)/6+k_1²k_2²]+O(ρ^6), which is 2ρ²-ρ^4/6 at θ = 0 and 2ρ²-ρ^4/3 at θ = π/4. As m → 0 the oscillation tends to ρ²/12+O(ρ^4). ∎

*Remark.* For ρ → 0 the constant in (i) tends to 1/3. Indeed with sinh x = x e^{x²/6+O(x^4)} and sin x = x e^{-x²/6+O(x^4)} the condition in Lemma 4 becomes ρ²(e^{2Y}/12)(1+o(1)) < 4e^{-2Y}, so every e^{4Y} = K/ρ² with K < 48 is allowed for small ρ, and 16/48 = 1/3. So for d = 2 the best constant for small circles lies between 1/12 and 1/3.

## 6. Proof of Theorem B

All statements are for |k| <= c, with c small. L denotes the extension of log(S+K).

**Step 1 (complex balls).** There is δ > 0, depending on d and q, such that for real k_0 with 0 < |k_0| <= c, L extends holomorphically to the complex ball |k-k_0| < δ|k_0| with |Im L| <= π.
Choose a with |k_{0,a}| = max_i|k_{0,i}| >= |k_0|/√d and n_a = e_a. For b ≠ a take n_b = e_b if |k_{0,b}| >= |k_{0,a}|/2. Otherwise take n_b = e_a+se_b with s = ±1 such that |k_{0,a}+sk_{0,b}| = |k_{0,a}|+|k_{0,b}|. The vectors n_1,...,n_d are a basis, and the inverse of the coordinate map is bounded by a constant depending on d. For real k near k_0, S as a function of the coordinate along n_b, the others real, is a slice (axial u = k_b, or diagonal u = (k_a+sk_b)/2), and |u| is between c|k_0| and |k_0|. So w = cos u stays off the cut [1,∞) for complex shifts smaller than a constant times |k_0|. Write k = k_0+sum s_jn_j with s_j = δ'|k_0|tanh z_j. tanh maps |Im z| < π/4 onto the unit disc and R onto (-1,1). The Corollary in Section 3 with b = π/4 gives L for sum|Im z_j| < π/4, which contains a complex ball around k_0.
These extensions fit together to one function L on the union of the balls. If k lies in the balls around k_0 and k_0', then Re k lies in both, because the centres are real. So the intersection of two balls is convex and contains a real point, hence a real neighbourhood of it, where both extensions equal log(S+K).
By the Borel-Carathéodory inequality |L-L(k_0)| <= C in the ball of half the radius.

**Step 2 (polar form).** Let Ω_η = {ω in C^d : ω·ω = 1, |Im ω| < η}. For small η, depending on d and q, L(e^ζω) is holomorphic for ω in Ω_η, |Im ζ| < η, Re ζ < log c. Let F(ζ) be the average of L(e^ζω) over real unit vectors ω, and D(ω,ζ) = L(e^ζω)-F(ζ). Joining points by a bounded number of balls from Step 1 we get |D| <= C, and |F(ζ)-F(ζ')| <= C for |ζ-ζ'| < η/2. With F(r) := F(log r), Cauchy's estimate gives |(r d/dr)^jF| <= C_j for j >= 1. This is the statement on F.

If d = 2, Lemma 5 and Lemma 6 for complex ρ = e^ζ and |Im θ| <= 1 give |D| = |2 sum_{j>=1}b_j(ρ)cos 4jθ| <= C|ρ|² directly, and we go to Step 6. Let d >= 3.

**Step 3 (harmonics, real radius).** Let r = |k| be real, D_ℓ(r) the projection of D(·,r) to the space H_ℓ of spherical harmonics of degree ℓ on the unit sphere, N = d(d-1)/2 and κ = (2N)^{-1/2}. Then ‖D_ℓ(r)‖_2 <= C(C r²)^{κℓ/4}.
Let J_ab = -i(x_a∂_b-x_b∂_a). Along a circle of rotation in the plane (a,b) the planar radius ρ is at most r, so by Lemma 6 the coefficients of e^{4ijθ}, j ≠ 0, are at most 2/sinh(4|j|Y(r)), and the mean is at most C by Step 2. With Y' = Y(r)-1 (r small) this gives |e^{Y'|J_ab|}D| <= C at every point, since J_ab acts as 4j on the j-th term. So ‖e^{Y'|J_ab|}D‖_2 <= C. J_ab is self-adjoint and preserves H_ℓ, so ‖e^{Y'|J_ab|}D_ℓ‖_2 <= C for all a < b. On H_ℓ we have sum_{a<b}J_ab² = ℓ(ℓ+d-2) and |J_ab| <= ℓ. So for some pair (a,b) <J_ab²> >= (ℓ²/N)‖D_ℓ‖². The part of D_ℓ with |J_ab| < κℓ contributes less than ℓ²/(2N)‖D_ℓ‖² to this. So the part with |J_ab| >= κℓ has squared norm at least ‖D_ℓ‖²/(2N). Hence C >= ‖e^{Y'|J_ab|}D_ℓ‖ >= κe^{κℓY'}‖D_ℓ‖. As e^{-4Y} = r²/c, the claim follows.

**Step 4 (harmonics, complex radius).** There is η_1 > 0 with ‖D_ℓ(ζ)‖_2 <= C(C r²)^{κℓ/8} for |Im ζ| <= η_1, r = e^{Re ζ}, r small.
log‖D_ℓ(ζ)‖_2 is subharmonic and bounded by a constant C. On the real interval of length 2η around Re ζ it is at most log C+(κℓ/4)log(C r²), after enlarging C. In the rectangle |Re(ζ'-ζ)| < η, 0 < Im ζ' < η the harmonic measure of the real side is at least 1/2 at all points at distance at most η_1 from its midpoint, if η_1 is small. The same holds below the real axis. As C r² < 1, the claim follows from the two constants theorem.

**Step 5 (all angles, complex radius).** There are η_2 > 0 and C with |D(ω,ζ)| <= C r² for ω in Ω_{η_2}, |Im ζ| <= η_2, r = e^{Re ζ} <= c.
*Tail.* Let p be in H_ℓ, extended as a homogeneous polynomial, and ω = a+ib with |a|, |b| <= 2. For real t in [-1,1], |p(a+tb)| <= 4^ℓ sup|p|, where sup is over the real unit sphere, and by the Bernstein-Walsh inequality |p(a+ib)| <= (4(1+√2))^ℓ sup|p| <= 10^ℓ sup|p|. Moreover sup|p| <= C(1+ℓ)^{d}‖p‖_2. So by Step 4 the series sum_ℓ D_ℓ(ω,ζ) converges uniformly on Ω_{η_1} for small r. It equals D there, because both sides are holomorphic in ω and agree on the real sphere. If ℓ_0 is the smallest integer >= 8/κ, then the terms with ℓ >= ℓ_0 sum to at most C r².
*Finite part.* Let V be the direct sum of H_ℓ, 1 <= ℓ < ℓ_0, and U = sum_{1<=ℓ<ℓ_0}D_ℓ(·,ζ) in V. (D has no part of degree 0.) Let α = Im ζ. For the plane (1,2) put

W_α = {(√(1-e^{-2iα}|s|²)cosθ, √(1-e^{-2iα}|s|²)sinθ, e^{-iα}s) : θ real, s in R^{d-2}, |s| <= 1/2}, a subset of {ω·ω = 1}.

For ω in W_α, k = e^ζω = (ρcosθ,ρ sinθ,p') with p' = rs real and ρ² = r²(e^{2iα}-|s|²). For small α, |arg ρ| < α_0.
*The two extensions agree.* Here L(e^ζω) is the function of Steps 1 and 2, and Lemma 5 gives a function L_5(ρ,θ) for the same real p'. They are equal at the points above. To see this fix r, s and p' = rs, and let α' run from 0 to α. Put ρ(α') = r(e^{2iα'}-|s|²)^{1/2}. The point (ρ(α')cosθ,ρ(α')sinθ,p') is e^{log r+iα'} times a point of W_{α'}, and W_{α'} lies in Ω_η for small α. So on the connected set {(ρ(α'),θ) : α' between 0 and α, θ real} both L_5(ρ,θ) and L(ρcosθ,ρ sinθ,p') are defined, and both are holomorphic in (ρ,θ) near every point of it. Near α' = 0 and for real ρ, θ both equal log(S+K). By the identity theorem they agree near the whole set.
Let P_12 be the average over real rotations in the plane (1,2). By Lemma 5 and Lemma 6, |(1-P_12)D| = |2 sum_{j>=1}b_j(ρ)cos 4jθ| <= C|ρ|² <= C r² on W_α. With the tail estimate |(1-P_12)U| <= C r² on W_α. The same holds for every pair (a,b), with W_α^{ab}.
For U in V put N_α(U) = max over pairs of the supremum of |(1-P_ab)U| on W_α^{ab}. This is a norm on V: if it vanishes, the polynomial (1-P_12)U vanishes on W_α. The map (s',θ) → (√(1-|s'|²)cosθ, √(1-|s'|²)sinθ, s') with |s'|² = sum s'_i² is holomorphic and locally biholomorphic from C^{d-2}×C to the quadric ω·ω = 1. A holomorphic function of (s',θ) that vanishes for s' in e^{-iα}R^{d-2} (near 0) and real θ vanishes identically. So (1-P_12)U vanishes on an open part of the quadric, and, since the quadric is a connected complex manifold, on all of it, in particular on the real sphere. This holds for all pairs, so U is invariant under all rotations in coordinate planes, hence under SO(d), hence constant, and U = 0 since V contains no constants. N_α(U) is continuous in (α,U). By compactness of the unit sphere of V and of |α| <= η_2, N_α(U) >= c‖U‖_2. So ‖U‖_2 <= C r², and |U(ω)| <= C r² on Ω_{η_2}, because V has finite dimension.

**Step 6.** Every complex k with |k-k_0| < δ''|k_0| has the form e^ζω with ζ = (1/2)log(k·k), |Im ζ| <= η_2 and ω in Ω_{η_2}, if δ'' is small. So D, as a function of k, is holomorphic in this ball and bounded by C|k_0|². Cauchy's estimates give Theorem B. ∎

## 7. Proof of Theorem C

Let s(r) = S(re_1)+K for 0 < r <= c. By Theorem A, C^{-1}s(|k|) <= S(k)+K <= C s(|k|) for 0 < |k| <= c.

**(7.1) Growth.** For 0 < r' <= r <= c: s(r) <= C s(r') and s(r') <= C(r/r')²s(r). By (B_q) the measure in the axial chart lives on [0,1). For λ in [0,1), P_λ(u) = (1-λ²)/((1-λ)²+4λ sin²(u/2)) is decreasing and sin²(u/2)P_λ(u) is increasing on [0,π]. For q = 0, S(ue_1) = ∫P_λdν. For q >= 1 use P+K/2 <= S+K <= P+2K.

**(7.2) Box sums.** s(1/R) <= C E_R for R >= 1/c. Since G >= 0, X_R >= sum_xG(x)∏_i max(0,1-|x_i|/R) for integer R (for real R use the integer part). The right side is (2π)^{-d}∫S(k)∏_iF_R(k_i)dk with the Fejér kernels F_R(u) = R^{-1}(sin(Ru/2)/sin(u/2))² >= 0, and F_R(u) >= cR for |u| <= 1/R. As S >= 0, X_R >= cR^d∫_{|k|<=1/R}S dk >= cR^d∫_{|k|<=1/R}(S+K)dk-C K. On this ball S+K >= C^{-1}s(|k|) >= C^{-1}s(1/R) by (7.1). So X_R >= c s(1/R)-C K.

**(7.3) Away from 0.** For real k in [-π,π]^d with |k| >= c/2 and all α, |∂^αS(k)| <= C_αs(c).
Let q = 0. Choose the basis n_b of Step 1. In the axial directions u = k_b has |u| in [c',π], and by Lemma 2(a) with ν(-1,0) = 0, log S is holomorphic with |Im| <= π near Re u in (0,2π). In the diagonal directions u = (|k_a|+|k_b|)/2 is in [|k_a|/2,3|k_a|/4], inside (0,π). As in Step 1, log S extends to a complex ball of radius c with |Im| <= π, so |∂^αS| <= C_αS(k). By (7.1), decrease on [0,π] in each |k_i|, S(k) <= S(k_ae_a) <= S(c''e_1) <= C s(c), with c'' = c/(2√d).
Let q >= 1. We show |S| <= CA <= CK on the slices, for complex shifts smaller than a constant. Then the local form of Lemma 3 (applied to S itself, with tanh as in Step 1) and Cauchy's estimate give |∂^αS| <= C_αK <= C_αs(c). Write S = P+R as in Lemma 2(b). In the axial directions Re u is in [c',2π-c'], in the diagonal ones Re u is in [c',3π/4+c'] and the real transverse momentum (|k_a|-|k_b|)/2 is at most π/2 up to a small shift, so (0.1) applies. For |Im u| small, |1-2λcos u+λ²| = |1-λe^{iu}||1-λe^{-iu}| >= c for λ in [1/2,1) in both cases, for λ in [0,1/2], and in the diagonal case also for λ in (-1,0), because u stays away from π. In the axial case ν(-1,0) = 0. So |P| <= C∫(1-λ²)dμ <= CA, and |R| <= CA because of |Ã_n| <= CA and ν((-1,1/2]) <= 2A.

**(7.4) Dyadic sums.** Let m >= 0 with d+m > 2, and let a be a smooth function on 0 < |k| <= c, zero near |k| = c, with |∂^αa(k)| <= C_α|k|^{m-|α|}s(|k|). Then |∫a(k)e^{-ik·x}dk| <= C R^{-d-m}s(1/R) for |x| = R >= 1/c. Split a by a smooth partition into pieces a_κ, |k| between κ/2 and 2κ, κ = 2^{-i}. Integration by parts gives |∫a_κe^{-ik·x}dk| <= C_Nκ^{d+m}s(κ)min(1,(κR)^{-N}). For κ <= 1/R use s(κ) <= C(κR)^{-2}s(1/R), and the sum is a geometric series with ratio 2^{-(d+m-2)}. For κ >= 1/R use s(κ) <= C s(1/R) and N = d+m+1.

**Proof of (i).** Let χ be a smooth radial function, 1 for |k| <= c/2 and 0 for |k| >= 3c/4. For x ≠ 0 the integral of e^{-ik·x} over [-π,π]^d is 0. With S+K = e^F e^D = e^F+Q, Q = e^F(e^D-1),

(2π)^dG(x) = ∫χe^{F(|k|)}e^{-ik·x}dk + ∫χQe^{-ik·x}dk + ∫(1-χ)(S+K)e^{-ik·x}dk.

The first term depends only on |x|. It is defined for all x in R^d, and we call it (2π)^dg(|x|). By Theorem B |∂^αe^F| <= C_α|k|^{-|α|}s(|k|) and |∂^αQ| <= C_α|k|^{2-|α|}s(|k|). The j-th derivatives of g(|x|) in x produce factors k^β with |β| = j. So by (7.4) and (7.2) |g^{(j)}(r)| <= C r^{-d-j}s(1/r) <= C E_r r^{-d-j}, where d >= 3 is used for j = 0. The second term is at most C R^{-d-2}s(1/R) by (7.4) with m = 2. The third is at most C_NR^{-N}s(c) by (7.3) and integration by parts on the torus, and s(c) <= C s(1/R). This proves (i) for R >= 1/c. For 1 <= R <= 1/c, G(x) <= X_R, |g| <= C∫_{|k|<=c}s(|k|)dk <= C s(c) <= C E_{R_0} with R_0 = 1/c, and E_{R_0} <= C G(0)+K <= C E_1 because |G| <= G(0) (S >= 0). The derivatives of g are treated in the same way.

**Proof of (ii).** Let ψ_O = ψ∘O and Ψ_R(k) = sum_xψ(x/R)e^{ik·x} = R^d sum_{m in Z^d}ψ̂(R(k+2πm)), and Ψ_R^O for ψ_O. Since ∫Ψ_R = (2π)^dψ(0) = ∫Ψ^O_R, the sum in (ii) is (2π)^{-d}∫(S+K)(Ψ^O_R-Ψ_R)dk. For |k| <= c the terms m ≠ 0, and for |k| > c all terms, are at most C_{ψ,N}R^{-N}, and ∫(S+K)dk = (2π)^d(G(0)+K) <= C E_R. The term m = 0 on |k| <= c gives ∫_{|k|<=c}[(S+K)(O^{-1}k)-(S+K)(k)]R^dψ̂(Rk)dk. By Theorem A and (7.1), for R >= 1/c, it is at most C∫|k|²s(1/R)(1+(R|k|)^{-2})R^d|ψ̂(Rk)|dk = C R^{-2}s(1/R)∫(1+|ξ|²)|ψ̂(ξ)|dξ. Use (7.2). For R < 1/c the sum is at most C_ψG(0) <= C_ψX_R.

**Proof of (iii).** Let d = 3 and let C(x) be the massless lattice Green function, S = 1/E. It is the limit of G_m as m → 0 (Section 5), and the constants do not depend on m, so the theorem holds for it. Near 0, 1/E = |k|^{-2}+(1/12)sum k_i^4/|k|^4+T(k) with |∂^αT| <= C_α|k|^{2-|α|}. The Fourier transform of |k|^{-4} on R^3, (2π)^{-3}∫, is -|x|/(8π) up to a term that fourth derivatives remove, and ∂_i^4|x| = -3/|x|³+18x_i²/|x|^5-15x_i^4/|x|^7. So

C(x) = 1/(4π|x|)·[1+(5 sum x_i^4/|x|^4-3)/(8|x|²)]+O(|x|^{-5}),

where the remainder comes from T by the argument of (7.4) with s = 1 and m = 2, and from the part away from 0, where the integrand is smooth. (The first two terms are cut off smoothly at |k| near c. The removed parts are smooth homogeneous functions of degree -2 and 0 near infinity, and their Fourier transforms decay faster than any power of |x|.) For x = (3n,0,0) and y = (2n,2n,n), |x| = |y| = R = 3n, sum x_i^4/|x|^4 is 1 and 33/81. So R³(C(x)-C(y)) → (1/4π)(10/27) > 0, and X_R/R^5 is of order R^{-3}. ∎

## 8. The Ising model

Inputs from the literature: existence of the free state, its translation invariance and symmetry, and the inequalities of Griffiths. Finite susceptibility and exponential decay for β < β_c, and φ_{β_c}(Λ) >= 1 for every finite Λ containing 0 (Duminil-Copin and Tassion, arXiv:1502.03050, Section 2). The sign U_4 <= 0 of the four-point Ursell function (Lebowitz, here from formula (3.11) of Aizenman and Duminil-Copin, arXiv:1912.07973).

**Reflection positivity.** In a box symmetric under a site mirror θ_v no bond joins the two open sides, because bonds change x·v by at most 1. Given the spins on the mirror, the two sides are independent and mirror images. So <f·θf> = E[(E[f | mirror spins])²] >= 0 for every f that depends on the closed half-space x·v >= 0. For the bond mirror the crossing bonds contribute exp(β sum σ_xσ_{θx}), and the expansion of the exponential gives a sum of products h·θh with positive weights, so <f·θf> >= 0 for f supported on x_1 >= 1. Pass to infinite volume. With f = sum c_iσ_{x_i} this gives (M_0) and (B_0) for G_β. With f = sum c_i(ε_{x_i}-<ε_0>), where ε_x depends on spins at distance at most 1, it gives (M_1) and (B_1) for G^ε_β: for x·v >= 1 all neighbours y of x satisfy y·v >= 0, and for x_1 >= 2 they satisfy y_1 >= 1. S >= 0 because G and G^ε are covariances. G, G^ε >= 0 by Griffiths.

**The limit β ↑ β_c.** <σ_Λ>_β of the free state is the supremum over boxes of continuous functions that increase with β. So it is continuous from the left, and G_β → G_{β_c}, G^ε_β → G^ε_{β_c} pointwise as β ↑ β_c. The bounds of Theorem C for fixed x, y, R, ψ contain finitely many values of the kernel (ψ has compact support), so they pass to the limit. The functions g_β have locally uniformly bounded derivatives, and a subsequence converges with all derivatives.

**Proof of Theorem D.** For 0 <= β < β_c, G_β is in K_0 with (B_0). So Theorems A, B, C hold with K = 0. Moreover by Step 1 of Section 6, S >= c s(c) on a ball of radius c' around ce_1, and ∫S = (2π)^dG(0) = (2π)^d. So s(c) <= C, and by (7.1)

(8.1) S(k) <= C|k|^{-2} for |k| <= c, and s(1/R) <= C R².

With Theorem A, |S(k)-S(k')| <= C|k|²S(k) <= C. The proof of Theorem C(i) gives |G(x)| <= C R^{-d}s(1/R) <= C R^{2-d}, so

(8.2) G_β(x) <= C(1+|x|)^{2-d}, X_R <= C R², for all β <= β_c.

Let d = 3 and β = β_c. Take Λ_n = {max|x_i| <= n}. Then 1 <= φ_{β_c}(Λ_n) <= tanh(β_c) sum over boundary edges (x,y), x in Λ_n, of G(x). In the axial chart H_n(p) = ∫λ^ndν >= 0 for β < β_c, so |G(n,y)| <= G(n,0), and this passes to β_c. So 1 <= C n²G(ne_1), that is G(ne_1) >= c n^{-2}. By Theorem C and (8.2) |G(x)-g(|x|)| <= C|x|^{-3} and |g''(r)| <= C r^{-3}. For real r in [n,n+1], g(r) >= min(g(n),g(n+1))-sup|g''| >= c n^{-2}-C n^{-3}. So G(x) >= c|x|^{-2} for |x| >= R_1, and for the finitely many other x we have G(x) > 0. Then |G(x)-G(y)| <= C X_R/R^5 <= C R^{-3} <= (C/R)G(y). ∎

**Proof of Theorem E.** Let 0 <= β < β_c and d = 3. Write G^ε for G^ε_β. All constants C are independent of β.
*Size.* G^ε(x) = sum over y~0, z~x of <σ_0σ_yσ_xσ_z>-<σ_0σ_y><σ_xσ_z>. By U_4 <= 0 each term is at most <σ_0σ_x><σ_yσ_z>+<σ_0σ_z><σ_yσ_x>. With (8.2)

(8.3) 0 <= G^ε(x) <= C(1+|x|)^{-2}.

*Differences.* For every unit vector f = ±e_i and every x,

(8.4) |G^ε(x+f)-G^ε(x)| <= C(1+|x|)^{-3}.

First let v be a normal and x·v = n >= n_0. We show |G^ε(x+v)-G^ε(x)| <= C/n³. On finitely supported functions on {y·v >= 1} take the form <a,b> = sum a(y)b(y')G^ε(y-θ_vy') >= 0 and T[y] = [y+v]. As θ_vv = -v, T is symmetric, <[y],T[y']> = G^ε(y-θ_vy'+v). The norms m_j = ‖T^ja‖² are bounded in j, because G^ε is bounded, and m_j² <= m_{j-1}m_{j+1}. So m_1 <= m_0 (if m_1 > m_0, then m_j would grow geometrically), and T is a self-adjoint contraction on the completed quotient. T >= 0: for v = ±e_i, <a,Ta> is the form of (B_1) for a shifted by v (up to symmetry). For v = ±e_i±e_j write v = g-θ_vg, where g is one of the two unit vectors in v and g·v = 1. Then y-θ_vy'+v = (y+g)-θ_v(y'+g), so <a,Ta> is the form of (M_1) for a shifted by g. Now let |v|² = h in {1,2}, y' = v, j the integer part of n/(2h), and y = x-(1+j)v. Then y·v = n-h(1+j) >= 1 for n >= n_0, and y-θ_vy'+jv = y+v+jv = x. With j_1 the integer part of j/3,
|G^ε(x)-G^ε(x+v)| = |<T^{j_1}[y],T^{j-2j_1}(1-T)T^{j_1}[y']>| <= ‖T^{j_1}[y]‖‖T^{j_1}[y']‖ sup_{0<=λ<=1}λ^{j-2j_1}(1-λ).
The last factor is at most C/n. ‖T^{j_1}[y]‖² = G^ε(y-θ_vy+2j_1v), and y-θ_vy = 2(y·v)v/h, so the argument is a multiple of v of length at least cn, and the value is at most C/n² by (8.3). The same holds for y'. This proves the case of a normal.
For general x with |x| large let f = te_i, t = ±1. If |x_i| >= |x|/4, apply the normal case with v = ±e_i of the sign of x_i, at x or at x+f. If |x_i| < |x|/4, choose b ≠ i with |x_b| >= |x|/2 (possible because x_b² is at least (|x|²-|x|²/16)/2 for one of the other two coordinates) and let s be the sign of x_b. Then f = (te_i+se_b)-se_b. The step from x to x-se_b is the normal case with v = se_b at x-se_b. The step from x-se_b by v = te_i+se_b is the normal case, because (x-se_b)·v = tx_i+|x_b|-1 >= |x|/4-1. For bounded |x| (8.4) is trivial.
*The constant A.* q = 1, so we need (0.1) for 0 <= n <= 2. In the axial chart |H_n(p)-H_{n+1}(p)| <= sum_{y in Z²}|G^ε(n,y)-G^ε(n+1,y)| <= C sum_{y in Z²}(1+|y|)^{-3} <= C. In the diagonal chart let z run over the layer z_1-z_2 = n. The points z+e_1 and z-e_2 are in the layer n+1, with z_1+z_2 changed by +1 and -1. So
H_n-cosσ·H_{n+1} = sum_z e^{iσ(z_1+z_2)+ip'z_3}[G^ε(z)-G^ε(z+e_1)/2-G^ε(z-e_2)/2], and (1-e^{-2iσ})H_n = sum_z e^{iσ(z_1+z_2)+ip'z_3}[G^ε(z)-G^ε(z+e_1+e_2)].
By (8.4) both right sides are at most C sum over a two-dimensional layer of (1+|z|)^{-3} <= C. So |sinσ||H_{n+1}| <= C, and |H_n-H_{n+1}| <= C+(1-cosσ)|H_{n+1}| <= C+C|tan(σ/2)| <= C for |σ| <= 3π/4 (for σ = 0 the second term is 0).
So (0.1) holds with one A for all β < β_c, and K = C_2A is a constant.
*Conclusion.* G^ε is in K_1 with (B_1), G^ε >= 0, S^ε >= 0, and it is summable by (8.3) for the truncated function and the exponential decay of G_β. Theorem A(iii) gives |S^ε(k)-S^ε(k')| <= C|k|²(S^ε(k)+K), because |e^x-1| <= C|x| for bounded x. Theorem C gives the real space bounds with E_R = X^ε_R+K. Finally X^ε_R >= G^ε(0) >= c > 0 for all β <= β_c: given the spins other than σ_0, ε_0 = σ_0h with h = sum_{y~0}σ_y has conditional variance h²(1-tanh²(βh)), so G^ε(0) >= (1-tanh²(6β_c))<h²> >= 6(1-tanh²(6β_c)), as <σ_yσ_{y'}> >= 0. So E_R <= C X^ε_R. For β = β_c take the limit. ∎

(If G^ε were identically 0 the class K_q would exclude it. This does not happen since G^ε(0) > 0. Summability: by U_4 <= 0, G^ε(x) <= C sup of G_β(x+z)² over |z| <= 2.)

**Other models.** Theorem C of arXiv:2611.35889 states that the two-point function of the free q-state Potts model (integer q >= 2) has (M_0) and (B_0) in d = 3. Exponential decay below β_c is Theorem 1.1 of arXiv:1705.03104. So Theorems A, B and C with K = 0 hold for the Potts models for all β < β_c with the same universal constants.

## 9. Remark: the light cone (known)

The exact condition (4.1) also contains the following fact. *Let G be in K_0 and let ν be the measure of Lemma 1 in the axial chart at transverse momentum p. Then ν has no mass at λ = e^{-E}, E > 0, with sinh(E/2) < max_j|sin(p_j/2)|, and no mass at λ = -e^{-E}, E > 0, with sinh(E/2) < max_j|cos(p_j/2)|.* The first part is Theorem 1 of Yates (Zenodo 25552313, 23 December 2026), proved there with the tube theorem for models with a positive transfer matrix and diagonal reflection positivity. It is an equality for the critical two-dimensional Ising model, as noted there. We give the short derivation from (4.1) only as a check of our charts. Nothing above depends on it.

Let p_1 be the momentum of the coordinate 2, 0 < p_1 <= π, the other momenta real and fixed. Consider k_1 = a+ib with |a| < η and |b| < b_0, where sinh²(b_0/2) < sin²(p_1/2). In the diagonal chart use σ = (p_1+k_1)/2 and τ' = (p_1-k_1)/2 (S is even in τ). Their real parts (p_1±a)/2 are in (0,π) and their imaginary parts are ±b/2. For small η, sinh²(b/2) < sin((p_1+a)/2)sin((p_1-a)/2), so by (4.1) log S extends holomorphically to this rectangle, and S = e^L extends too. The extension is even in k_1, because it is even for real k_1. So it is a holomorphic function of k_1², hence of w = cos k_1, in a neighbourhood of [1,cosh b_0). By uniqueness it agrees there, off the cut, with f(w) = ∫(1-λ²)/(1+λ²-2λw)dν. The part of f with λ <= 0 is analytic near [1,∞). The part with λ > 0 is the Stieltjes transform ∫c_λ/(a_λ-w)dν with a_λ = cosh E for λ = e^{-E}. It has no jump across (1,cosh b_0), so by the Stieltjes inversion formula ν has no mass where 0 < E < b_0. Let b_0 increase to 2arcsinh(sin(p_1/2)). By symmetry the same holds for every component p_j and for negative p_j.

For λ = -e^{-E} let 0 <= p_1 < π and k_1 = π+a+ib. Then σ = (k_1+p_1)/2 and τ = (k_1-p_1)/2 have real parts (π+a±p_1)/2 in (0,π), and imaginary parts b/2. The condition (4.1) at a = 0 is sinh²(b/2) < sin((π+p_1)/2)sin((π-p_1)/2) = cos²(p_1/2). S is even in k_1-π, so it is analytic in w near (-cosh b_0,-1], and the inversion formula on the other cut gives the claim.

For the free field S = 1/(m²+E(k)) and p = (p_1,0,...,0) the measure is a point mass at 4sinh²(E/2) = m²+4sin²(p_1/2), so the first bound cannot be improved for such p. ∎

## 10. What is not proved here

- Correlations of three or more spins or energies. Rotation invariance of all spin correlations in the limit is proved, without a rate, in the preprint arXiv:2612.26587, and with an unspecified power in the unrefereed text of Huang named above.
- Existence or uniqueness of the scaling limit.
- For the energy, the error relative to G^ε(R) itself. The bound is R^{-2} relative to X^ε_R/R³. It is R^{-2} relative to G^ε(Re_1) at every scale R where X^ε_R <= C R³G^ε(Re_1), and we do not prove that all scales have this property. In the same way the bound for the spin at β_c relative to G(y) is C/R at all scales, and C/R² where X_R <= C R³G(Re_1).
- Optimality is proved in the class of kernels, by free fields. It is not proved for the Ising model itself. The physics prediction for the Ising model at β_c is a power close to 2 (arXiv:cond-mat/9705086). At a fixed β < β_c, S is analytic at 0 and the relative error is O_β(|k|^4). The bound C|k|² is uniform in β.
- The best constant in Theorem A(i). It lies between 1/24 and 0.384, and for d = 2 between 1/12 and 0.384.
- Kernels that are not limits of summable kernels of the class with uniform constants.
