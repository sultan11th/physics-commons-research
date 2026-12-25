# Large-period residuals of truncated caustic lifts near a circle

## 0. Setting, results, relation to earlier work

**Family.** `h_ε(ψ) = 1 + Σ_{k≥1} ε^k h_k(ψ)` is real-analytic, converges near `(R/2πZ) × {0}`, and `h_k` is a trigonometric polynomial of degree at most `nk`. Write `ω = 2πp/q` with `gcd(p,q) = 1` and `0 < p/q < 1/2`. For a function `f(t)` put `τf(t) = f(t+ω)` and `δf = τf − f`. Let `μ` be the projection of a `2π`-periodic function to its `qZ`-modes. It is the average over the orbit `t, t+ω, …, t+(q−1)ω`. So `μδ = 0`.

For a lift `φ` put `ψ = (τφ+φ)/2`, `θ = (τφ−φ)/2`, `A = h'_ε(ψ) sin θ`, `B = h_ε(ψ) cos θ` and

    E[φ](t) = A(t+ω) + A(t) − B(t+ω) + B(t).

The truncated lift is `φ(t) = t − ω/2 + Σ_{k<χ} ε^k φ_k(t)`. Its coefficients are determined order by order by the conditions that the Taylor coefficients of `E[φ]` of order below `χ` vanish and that `μφ_k = 0`. It exists by Theorem 2 of Koudjinan and Ramírez-Ros (arXiv 2503.07488). Existence and uniqueness are discussed in 1.4. In all cases of the definition, `χ ≥ q/n`.

**Question** (Section 6.3 of that paper). For each fixed small `ε ≠ 0`, is `sup_t |E(t)| = O(exp(−q log(1/|ε|)/n)) = O(|ε|^{q/n})` as `q → ∞`?

**Answer.** No. This concerns the bound as stated, with no constant inside the exponent. The numerics in the source already suggest an additive constant in the exponent (called `ξ` there), so the size of such a constant is the real issue. The main points are these.

- The bound fails without any rescaling of `ε`, for the standard ellipse family `(1 + ε cos 2ψ)^{1/2}` and `p/q` near `1/2` (Theorem 2 (ii)).
- No bound `(C|ε|)^{q/n}` can hold with `C` independent of `p` (Theorem 2 (iii)).
- For fixed `p` the bound `(C|ε|)^{q/n}` holds for every family (Theorem 3).
- For `p = 1` the bound without the constant fails for scaled ellipses at every small `ε` (Theorem 2 (i)) and for typical families (Theorem 1).

We prove three theorems.

**Theorem 1 (failure is typical, every n).** Let `n ≥ 1`, `M > 1`, `p = 1`. Let `h⁰_ε` be any family as above. Let `c_1, c_2, …` be independent random numbers, `c_k` uniform on `[−M^k, M^k]`, and let

    h_ε(ψ) = h⁰_ε(ψ) + Σ_{k≥1} c_k ε^k cos(nkψ).

There is `ε_1 > 0`, which depends only on `h⁰`, `M` and `n`, with the following property. For every fixed `ε` with `0 < |ε| ≤ ε_1`, almost surely

    sup_t |E_ε^{[1/q]}(t)| ≥ 4 q^{−2} M^{q/n} |ε|^{q/n}    for all large q in 2nZ.

By Fubini, almost surely this holds for almost every `ε` in `[−ε_1, ε_1]`. So the proposed bound fails.

**Theorem 2 (ellipses, every small ε).** Let `n ≥ 2` and `0 < η < 1/4`. Let `ρ* = 0.31237…` be the solution of `cos 2πρ* = (√5−3)/2` in `(0,1/2)`. Consider `h = (1 + a cos 2ψ)^{1/2}`, truncate its lift at order `N − 1` in `a` with `N = ⌈q/n⌉`, and call the residual `E`. There are positive `a_1, c, q_0`, which depend only on `n` and `η`, such that for all `0 < |a| ≤ a_1`, all `q ≥ q_0` and all `p` coprime to `q` with `0 < p/q ≤ 1/2 − η` and `|p/q − ρ*| ≥ η`,

    sup_t |E(t)| ≥ c q^{−4} ( |a| / (8 cos²(πp/q)) )^N.

Consequences.

- (i) *`p = 1`, every small `ε`.* For `h_ε = (1 + Mε cos 2ψ)^{1/2}` with `M > 8` and every fixed `ε` with `0 < |ε| ≤ a_1/M`, the quotient `sup|E_ε^{[1/q]}| / |ε|^{q/n}` is at least `c |ε| q^{−4} (M/8)^{q/n}` for `q ≥ q_0`, `q` even. It tends to infinity.
- (ii) *No rescaling.* For `n = 2` and `h_ε = (1 + ε cos 2ψ)^{1/2}` the bound fails for every fixed small `ε ≠ 0` along every sequence `p/q → ρ` with `q` even, `8 cos²(πρ) < 1` and `ρ < 1/2`, that is `0.38497… < ρ < 1/2`.
- (iii) *No constant uniform in `p`.* For every `C` there is `ρ < 1/2` such that for the family in (ii), every small `ε ≠ 0` and `p/q → ρ` with `q` even, `sup|E| / (C|ε|)^{q/2} → ∞`. How small `ε` must be depends on `ρ`, hence on `C`.
- (iv) *No symmetry needed.* The same holds for `h_ε + ε cos ψ`. This family has neither of the two symmetries in the definition of `χ`, so odd `q` are allowed too.
- (v) *`n = 1`.* Use `a = Mε²`. For `q` even, `p = 1`, `M > 8`, the quotient `sup|E|/|ε|^q` tends to infinity for every small `ε ≠ 0`.

**Theorem 3 (the corrected bound, every family).** Let `h_ε` be any family as above and let `p ≥ 1` be fixed. There are `r > 0` and `C_1`, which depend only on `n`, `p` and constants `C_0, M_0` with `‖h_k‖ ≤ C_0 M_0^k`, such that for all `q > 2p` coprime to `p` (and not excluded by symmetry) and all `|ε| ≤ r`

    sup_t |E_ε^{[p/q]}(t)| ≤ C_1 ω² (|ε|/r)^χ ≤ C_1 ω² exp(−q log(r/|ε|)/n).

An explicit admissible `r` is given in (2.6). So the exponent `log(1/|ε|)/n` is correct up to an additive constant that depends on the family and on `p`. Theorems 1 and 2 show that this constant cannot be dropped, and Theorem 2 (iii) shows that it cannot be uniform in `p`.

**Earlier work.** The closest earlier result is arXiv 2503.07488. Its Theorem 2 gives `E = O(ε^χ)` as `ε → 0` for fixed `q`. Section 6.3 asks the question, calls it a hard problem, and reports from numerics the size `q^{−3} exp(−q[|log ε|/n + ξ(Γ_ε)])` for some deformations. The numerics are in arXiv 1504.08243, Numerical Result 6. They concern length differences and already contain an additive constant in the exponent. So the idea that such a constant matters is not new. New here are the proofs that the bound without a constant fails, that this failure is typical, that it occurs without any rescaling for `p/q` near `1/2`, and that the bound with a constant holds for every family at fixed `p`. Theorem 6 of arXiv 1410.1623 is an exponentially small upper bound for length differences. It does not treat the truncated lift. The exact lift in Section 4 is the classical parametrization of Poncelet polygons by the Jacobi amplitude and is not new.

**Remark on ellipses.** All resonant caustics of an ellipse (except the 2-periodic case) exist, so its exact lift has residual zero. The question is about the truncated lift. The truncated lift of an ellipse has a nonzero residual, and Theorem 2 bounds it from below. Theorem 1 does not use ellipses.

## 1. Identities

Let `R_ε = h_ε + h''_ε` (radius of curvature). Put `ζ(t) = φ(t+ω)`, `θ_0 = θ(t)`, `θ_1 = θ(t+ω)`, `ψ_0 = ψ(t) = ζ − θ_0`, `ψ_1 = ψ(t+ω) = ζ + θ_1`.

**Lemma 1.** For every lift `φ`,

    (1.1)  E[φ](t) = ∫_{−θ_0}^{θ_1} R(ζ+s) sin s ds,
    (1.2)  δY = 2E + 2 ∫_{−θ_0}^{θ_1} R'(ζ+s)(1−cos s) ds,   Y = 2R(ψ)(1−cos θ).

*Proof.* The derivative of `h'(ζ+s) sin s − h(ζ+s) cos s` in `s` is `(h''+h)(ζ+s) sin s`. So the integral in (1.1) is `h'(ψ_1) sin θ_1 − h(ψ_1) cos θ_1 + h'(ψ_0) sin θ_0 + h(ψ_0) cos θ_0`, which is `E`. The derivative of `2R(ζ+s)(1−cos s)` in `s` is `2R'(ζ+s)(1−cos s) + 2R(ζ+s) sin s`. Its integral over `[−θ_0, θ_1]` is `Y(t+ω) − Y(t)`. This gives (1.2). ∎

**1.3 Generating function.** Put `S(x,y) = 2h((x+y)/2) sin((y−x)/2)`. Then `∂_2 S = h'(ψ) sin θ + h(ψ) cos θ` and `∂_1 S = h'(ψ) sin θ − h(ψ) cos θ` with `ψ = (x+y)/2`, `θ = (y−x)/2`. So

    E[φ](t) = ∂_2 S(φ(t), φ(t+ω)) + ∂_1 S(φ(t+ω), φ(t+2ω)).

Since `∂_1∂_2 = (∂_ψ² − ∂_θ²)/4`, we get `S_12 = R(ψ) sin θ / 2`.

*Geometric meaning.* Let `X(ψ) = h n(ψ) + h' n'(ψ)` be the boundary point with outward normal `n(ψ) = (cos ψ, sin ψ)`. Then `X(ψ)·n(ψ+θ) = h cos θ + h' sin θ = ∂_2 S` and `X(ψ)·n(ψ−θ) = h cos θ − h' sin θ = −∂_1 S`.

**1.4 The recursion.** For the circle, `E[φ] = −δ cos θ`. Its derivative at the unperturbed lift in the direction `u` is `s δ(δu/2) = (s/2) δ²u` with `s = sin(ω/2) > 0`. So the order-`k` coefficient of `E[φ]` is `(s/2) δ²φ_k` plus a term that depends only on `h_j`, `j ≤ k`, and `φ_j`, `j < k`. The kernel of `δ²` on periodic functions consists of the `qZ`-modes, because the symbol of `δ` on `e^{ilt}` is `e^{ilω} − 1`. Hence `φ_k` with `μφ_k = 0` is unique, and it depends only on `h_j` with `j ≤ k`.

*Solvability.* The equation at order `k` can be solved if and only if its right-hand side has no `qZ`-modes. That this holds at every order `k < χ`, when all earlier `φ_j` are chosen with zero `qZ`-modes, is exactly what Theorem 2 of arXiv 2503.07488 provides, together with the recursion in its Proposition 8. We use this result and do not reprove it. For the ellipses of Theorem 2 it also follows from the explicit lift in Section 4.

**1.5 Translations.** Replace `h` by `h + b cos ψ`. The function `cos ψ` has `R = 0`. By (1.1) the residual `E[φ]` does not change for any `φ`. So the truncated lift does not change either.

## 2. Proof of Theorem 3

**Norms.** For a `2π`-periodic `f` let `‖f‖ = Σ_l |f̂_l|`. This norm is submultiplicative, `|f| ≤ ‖f‖` on the real line, `τ` is an isometry, and `‖μ‖ ≤ 1`, `‖1−μ‖ ≤ 1`. For a polynomial or series `f = Σ ε^k f_k(t)` put `|f|_r = Σ_k r^k ‖f_k‖`. It is submultiplicative too, also after truncation at a fixed order.

**Constants.** Since `h_ε` is bounded for complex `|ε| ≤ ε_*` and `deg h_k ≤ nk`, Cauchy's estimate gives `‖h_k‖ ≤ C_0 M_0^k`. So `‖h_k + h''_k‖ ≤ D_k := (1+n²k²) C_0 M_0^k`. The proof below uses only the inequality `‖h_k + h''_k‖ ≤ D_k`. So for a given family any other upper bounds `D_k` with convergent series may be used, for example the exact norms. For `1 + ε cos 3ψ` the exact norm is `D_1 = 8`, while the formula gives 10. A smaller `D_k` allows a larger `r`.

**Lemma 2.** Let `P = ω δ^{−1}` on functions without `qZ`-modes. Then `‖Pf‖ ≤ (πp/2) ‖f‖`.

*Proof.* On the mode `l` outside `qZ` the symbol has modulus `ω / (2|sin(πpl/q)|)`. Since `pl` is not a multiple of `q`, `|sin(πpl/q)| ≥ sin(π/q) ≥ 2/q`. So the modulus is at most `(2πp/q)(q/4) = πp/2`. ∎

**The equation for the lift.** Write `φ = t − ω/2 + u`, `u = Σ_{1≤k<χ} ε^k u_k`, `μu = 0`, and define `w` by `θ = ω(1/2 + w)`, so `w = δu/(2ω)`. Then `μw = 0`, `u = 2Pw`, `ψ = t + v` with `v = (u+τu)/2`, and `ζ = t + ω/2 + τu`. Put `R = 1 + ρ`, `ρ = Σ ε^k (h_k + h''_k)`, and

    C(w) = 2(1 − cos(ω(1/2+w)))/ω² = κ_0 + κ_1 w + w² C_2(w),   κ_1 = sin(ω/2)/(ω/2).

Since `0 < ω < π`, `2/π ≤ κ_1 ≤ 1`. By (1.2) and `E = O(ε^χ)`, the coefficients of `δY` of order `k < χ` are those of `ω³ G`, where

    (2.1)  G = 2ω^{−3} ∫_{−θ_0}^{θ_1} ρ'(ζ+s)(1−cos s) ds.

Here `ρ' = ∂_ψ ρ`. So for `k < χ` the function `G_k = ω^{−3} δY_k` has no `qZ`-modes, and `(1−μ)Y_k = ω² (PG)_k`. On the other hand `Y = ω² (1+ρ(ψ)) C(w)`. Apply `1−μ` and use `(1−μ)w = w`, `(1−μ)κ_0 = 0`. For all orders `k < χ`

    (2.2)  κ_1 w = PG − (1−μ)[ ρ(ψ) C(w) + w² C_2(w) ].

The unknown `qZ`-part of `Y` has disappeared. No division by a small number is left, since `P` is bounded uniformly in `q`.

**Majorants.** Let `W ≥ 0`, `H = 1/2 + W`, and define

    e_1(r,W) = Σ_k D_k r^k exp(nkπpW),
    e_2(r,W) = Σ_k nk D_k r^k exp(nkπ(p+1)W),
    (2.3)  F(r,W) = (π/2) [ (πp/2) · 2H³ cosh(πH) e_2 + H² cosh(πH) e_1 + W² e^{πW} ].

**Lemma 3.** Let `W_K = Σ_{1≤k≤K} r^k ‖w_k‖`. Then `W_0 = 0` and `W_K ≤ F(r, W_{K−1})` for `1 ≤ K < χ`.

*Proof.* Let `W = W_{K−1}`. All terms on the right of (2.2) at order `k ≤ K` involve only `w_j` with `j ≤ k−1`: `ρ` and `ρ'` start at order 1, and `w²` is quadratic with `w_0 = 0`. The same holds for `u = 2Pw`. By Lemma 2 the partial sum of `u` has norm at most `πpW`, and so has that of `v`.

(a) `ρ(t+v)`: if `h_k + h''_k = Σ_l b_l e^{ilψ}` then `|l| ≤ nk`, and `e^{il(t+v)}` has norm at most `exp(nkπpW)`. So `ρ(ψ)` has norm at most `e_1`.

(b) `C(w)`: `2(1−cos ωx)/ω² = Σ_{j≥1} (−1)^{j+1} 2ω^{2j−2} x^{2j}/(2j)!`. Since `2/(2j)! ≤ 1/(2j−2)!` and `ω < π`, it is majorized by `x² cosh(πx)`. With `x = 1/2 + w` this gives the norm bound `H² cosh(πH)`.

(c) `w² C_2(w)`: for `j ≥ 2` the `j`-th derivative of `C` at 0 is at most `2ω^{j−2}` in modulus. So the norm is at most `Σ_{j≥2} 2π^{j−2} W^j/j! ≤ W² e^{πW}`.

(d) `G`: substitute `s = ωλ(1/2 + τw)`, `0 ≤ λ ≤ 1`, in the part of (2.1) from 0 to `θ_1`. This part equals

    2 ∫_0^1 (1/2+τw) ρ'(ζ + ωλ(1/2+τw)) · (1−cos(ωλ(1/2+τw)))/ω² dλ.

As in (b), the last quotient has norm at most `H² cosh(πH)/2`. The argument of `ρ'` is `t`, plus a real constant, plus `τu + ωλτw`, whose norm is at most `πpW + πW`. A real constant shift changes no norm. So `ρ'` has norm at most `e_2`. The part has norm at most `H³ cosh(πH) e_2`. The part from `−θ_0` to 0 is treated in the same way with `w` in place of `τw`. So `G` has norm at most `2H³ cosh(πH) e_2`, and `PG` at most `πp/2` times that.

Divide (2.2) by `κ_1 ≥ 2/π` and sum the orders up to `K`. ∎

**Choice of r.** `F(0,W) = (π/2) W² e^{πW}`. For `W_* = 1/40` this is below `0.0011 < W_*`. `F` is continuous and increasing in `r` near 0. So there is `r > 0`, which depends only on `n, p, C_0, M_0`, with

    (2.6)  F(r, W_*) ≤ W_* = 1/40.

Any `r` with this property is admissible. The values printed by the checker come from a search with steps of factor 0.9 and are not the largest admissible ones.

`F` is increasing in `W`, so Lemma 3 and induction give `W_K ≤ W_*` for all `K < χ`:

    (2.7)  Σ_{1≤k<χ} r^k ‖w_k‖ ≤ 1/40,    Σ_{1≤k<χ} r^k ‖u_k‖ ≤ πp/40,    for every q.

**End of the proof.** Let `t` be real and `ε` complex, `|ε| ≤ r`. By (2.7), `|w| ≤ W_*` and `|u| ≤ πpW_*`. The series of `R` at the points `ζ + ωλ(1/2+w)` converges, with `|R| ≤ 1 + e_2(r,W_*)` (note `D_k ≤ nkD_k`). So `E(t,ε)` is analytic in `|ε| < r` and continuous on `|ε| ≤ r`. In (1.1) substitute `s = ωσ`. Each of the two parts is at most `ω² H_*² cosh(πH_*)(1+e_2)/2`, where `H_* = 1/2 + W_*`, because `|sin(ωσ)/ω| ≤ |σ| cosh(π|σ|)`. So `|E(t,ε)| ≤ C_1 ω²` with `C_1 = (1+e_2(r,W_*)) H_*² cosh(πH_*)`. The Taylor coefficients of `E` in `ε` of order below `χ` vanish. The maximum principle for `E/ε^χ` gives `|E(t,ε)| ≤ C_1 ω² (|ε|/r)^χ`. Finally `χ ≥ q/n`. ∎

## 3. Proof of Theorem 1

Here `p = 1` and `ω = 2π/q`. All families in the theorem satisfy `‖h_k‖ ≤ (C_0+1) M_1^k` with `M_1 = max(M_0, M)`. So one `r` in (2.6) serves all of them. Let `ε_1 = r`. Fix `ε` with `0 < |ε| ≤ ε_1` and let `q` be in `2nZ`, `q ≥ 4`.

**Order.** `q/n` is an even integer. So `χ = q/n` in each case of the definition: `⌈q/n⌉ = q/n` and `2⌈q/2n⌉ = q/n`. Even `q` is never excluded.

**Dependence on `c_χ`.** By 1.4 the truncated lift `φ` depends only on `h_k` with `k < χ`. So it does not depend on `c_χ`. For a given lift, `E` is linear in `h`. Hence, exactly and at the fixed value `ε`,

    (3.1)  E(t) = E_rest(t) + c_χ ε^χ V(t),

where neither `E_rest` nor `V` depends on `c_χ`, and `V` is the residual expression with `h` replaced by `cos(qψ)`:

    V = −q sin(qψ_0) sin θ_0 − q sin(qψ_1) sin θ_1 + cos(qψ_0) cos θ_0 − cos(qψ_1) cos θ_1.

**Lemma 4.** There is `t_*` which does not depend on `c_χ` with `V(t_*) ≥ 4`.

*Proof.* The function `ζ(t) = t + ω/2 + τu(t)` is real and continuous with `ζ(t+2π) = ζ(t) + 2π`. So there is a smallest `t_* ≥ 0` with `qζ(t_*) ≡ π/2 (mod 2π)`. Write `θ_i = ω(1/2 + w_i)` with `|w_i| ≤ 1/40`, by (2.7). Then `qθ_i = π + 2πw_i`, so modulo `2π`

    qψ_0 = π/2 − π − 2πw_0,   qψ_1 = π/2 + π + 2πw_1.

This gives `sin(qψ_i) = −cos(2πw_i)`, `cos(qψ_0) = −sin(2πw_0)`, `cos(qψ_1) = sin(2πw_1)`. Therefore

    V(t_*) = Σ_{i=0,1} [ q sin θ_i cos(2πw_i) − sin(2πw_i) cos θ_i ].

Since `q ∈ 2nZ` and `q ≥ 4`, `0 < θ_i ≤ (π/2)(0.525) < 1.1`, so `sin θ_i ≥ (sin 1.1/1.1) θ_i ≥ 0.81 θ_i`. Also `qθ_i ≥ 2π(0.475) ≥ 2.98`. So `q sin θ_i ≥ 2.41`. Further `cos(2πw_i) ≥ cos(π/20) ≥ 0.987` and `|sin(2πw_i)| ≤ sin(π/20) ≤ 0.157`. Each summand is at least `2.41 · 0.987 − 0.157 > 2.2`. ∎

**Conclusion.** Condition on all `c_k` with `k ≠ χ`. By (3.1) and Lemma 4, `|E(t_*)| < 4q^{−2} M^χ |ε|^χ` forces `c_χ` into an interval of length at most `2 q^{−2} M^χ`. Since `c_χ` is uniform on an interval of length `2M^χ`, this has probability at most `q^{−2}`. The sum over `q` converges. By the Borel–Cantelli lemma, almost surely `sup|E| ≥ 4q^{−2} M^{q/n} |ε|^{q/n}` for all large `q` in `2nZ`. Since `M > 1`, `sup|E|/|ε|^{q/n}` is unbounded. The set of pairs (coefficients, `ε`) for which the inequality holds for all large `q` is measurable, so Fubini's theorem gives the statement for almost every `ε`. ∎

## 4. The exact lift of an ellipse

Let `x = t − ω/2`. For a nome `Q` define

    (4.1)  Φ(t) = x + Σ_{m≥1} (2Q^m / (m(1+Q^{2m}))) sin 2mx.

**Lemma 5.** Let `k ∈ (0,1)`, `k'² = 1−k²`, let `K` be the complete elliptic integral, `Q` the nome of `k`, `0 < ω < π`, `W = Kω/π`, and `a = (dn²W − k'²)/(dn²W + k'²)`. Then `E[Φ] = 0` for `h = (1 + a cos 2ψ)^{1/2}`.

*Proof.* The classical Fourier series of the amplitude (DLMF 22.16.9) says `Φ(t) = am(2Kx/π, k)`. Let `U` be the value of the argument for which `φ(t) = am(U−W)` and `φ(t+ω) = am(U+W)`. Write `s, c, d` for `sn, cn, dn` at `U` and `s_1, c_1, d_1` at `W`. Let `𝒩² = 1 − k² s² s_1²`. Define angles by

    cos ψ = c/𝒩,  sin ψ = d_1 s/𝒩,  cos θ = c_1/𝒩,  sin θ = s_1 d/𝒩.

This is consistent, since `c² + d_1² s² = 1 − k² s_1² s² = c_1² + s_1² d²`. The addition theorems give `cos(ψ+θ) = (c c_1 − s s_1 d d_1)/𝒩² = cn(U+W)` and `sin(ψ+θ) = (s c_1 d_1 + c d s_1)/𝒩² = sn(U+W)`. With `W` replaced by `−W` they give the same for `ψ−θ` and `U−W`. By continuity from `W = 0`, where `ψ = am U` and `θ = 0`, we get `ψ ± θ = am(U±W)`. So these are the angles `ψ(t)`, `θ(t)` of the lift.

Put `A² = 1+a`, `B² = 1−a`, `A, B > 0`. Then `h² = A² cos²ψ + B² sin²ψ` and, by the choice of `a`, `B²/A² = k'²/d_1²`. So `h² 𝒩² = A²c² + B² d_1² s² = A²(c² + k'² s²) = A² d²`, that is `h = Ad/𝒩`. The boundary point with normal `ψ` is `X = (A² cos ψ, B² sin ψ)/h`. So

    X·n(ψ+θ) = [A² c (c c_1 − s s_1 d d_1) + B² d_1 s (s c_1 d_1 + c d s_1)] / (𝒩³ h)
             = [c_1 A² d² − s c s_1 d d_1 (A²−B²)] / (𝒩² A d)
             = [A c_1 d − s c s_1 d_1 (A²−B²)/A] / 𝒩².

The addition theorem for `dn` is `dn(U+W) = (d d_1 − k² s c s_1 c_1)/𝒩²`. Since `d_1² − k'² = k² c_1²`, we have `(A²−B²) d_1²/A² = d_1² − k'² = k² c_1²`. Therefore `X·n(ψ+θ) = (A c_1/d_1) dn(U+W)`. With `−W` in place of `W` (`s_1` changes sign), `X·n(ψ−θ) = (A c_1/d_1) dn(U−W)`. Put `J(φ) = (A c_1/d_1)(1−k² sin²φ)^{1/2}`. By 1.3, `∂_2 S(φ(t),φ(t+ω)) = J(φ(t+ω))` and `∂_1 S(φ(t+ω),φ(t+2ω)) = −J(φ(t+ω))`. The sum is zero. ∎

**Lemma 6.** Let `0 < η < 1/4` and `I = [0, π − 2πη]`. There are `r > 0` and `C` such that for `ω ∈ I` the relation between `a` and `Q` inverts to an analytic odd function `Q(a) = Q(a,ω)` on `|a| < 2r`, jointly analytic in `(a, ω)`, with `|Q| ≤ C|a|`, `|Q| ≤ 1/2` and

    (4.2)  Q(a) = Q_1 a (1 + βa² + O(a⁴)),   Q_1 = 1/(8cos²(ω/2)),   β = (1+3c+c²)/(4(1+c)²),   c = cos ω,

uniformly in `ω ∈ I`. For `|a| < 2r` real, (4.1) with `Q = Q(a)` satisfies `E[Φ] = 0`.

*Proof.* With `ϑ_3(z) = 1 + 2ΣQ^{j²} cos 2jz` and `ϑ_4(z) = 1 + 2Σ(−1)^j Q^{j²} cos 2jz` one has `k' = ϑ_4(0)²/ϑ_3(0)²` and `dn(2Kz/π) = k'^{1/2} ϑ_3(z)/ϑ_4(z)`. Take `z = ω/2` and put `T(Q) = ϑ_3(0) ϑ_3(z)`. Changing the sign of `Q` exchanges `ϑ_3` and `ϑ_4`. So

    a = (T(Q)² − T(−Q)²)/(T(Q)² + T(−Q)²) = 2T_e T_o/(T_e² + T_o²),

where `T_e = 1 + 4cQ² + O(Q⁴)` and `T_o = 2(1+c)Q + O(Q⁵)` are the even and odd parts of `T`. This is analytic near `Q = 0`, uniformly for `ω ∈ I`, odd in `Q`, and

    a = 4(1+c) Q [1 + 4cQ² − 8cQ² − 4(1+c)²Q² + O(Q⁴)] = 4(1+c) Q [1 − 4(c+(1+c)²)Q² + O(Q⁴)].

On `I`, `4(1+c) = 8cos²(ω/2)` is bounded below by a positive constant. The inverse function theorem with parameters in a compact set gives `Q(a)`. Inversion gives `Q = Q_1 a(1 + 4(1+3c+c²)Q_1² a² + O(a⁴))`, and `Q_1 = 1/(4(1+c))` gives `β`.

For small `a > 0` the number `Q(a)` lies in `(0,1)`, so it is the nome of some `k ∈ (0,1)`, and Lemma 5 applies for `ω > 0`. For fixed `t` the function `a ↦ E[Φ](t)` is real-analytic on `(−2r, 2r)` after decreasing `r`. It vanishes for small `a > 0`. So it vanishes identically. ∎

**The truncated lift.** The coefficient of `a^k` in `Φ` is a combination of `sin 2mx` with `1 ≤ m ≤ k` and `m ≡ k (mod 2)`. For `k ≤ N−1` with `N ≤ ⌈q/2⌉` we have `0 < 2m ≤ 2(N−1) < q`. So these coefficients have no `qZ`-modes. By `E[Φ] = 0` and uniqueness in 1.4, the truncated lift `φ` of order `N−1` is the Taylor polynomial of `Φ` in `a` of degree `N−1`.

## 5. Proof of Theorem 2

`C` and `c_0 > 0` denote constants which depend only on `n` and `η` and may change from line to line. All `a` are real, `0 < |a| ≤ a_1`, with `a_1` small, chosen in terms of `n, η` only. Let `D = Φ − φ`, `d = sup_t|D|`, `s_* = sup_t|E[φ]|`, `N = ⌈q/n⌉ ≤ ⌈q/2⌉` and `m = N − 2`. Take `q_0` so large that `m ≥ 2`.

**Step 1 (size of D).** By Lemma 6, `Φ − x` is bounded by `C` for real `t` and complex `|a| ≤ r`. Cauchy's estimate for the Taylor remainder gives `d ≤ C(|a|/r)^N` for `|a| ≤ r/2`.

**Step 2 (linear equation).** By 1.3, `E` is a function of three values of the lift, and the third derivatives of `S` are bounded on the real line. Since `φ = Φ − D` and `E[Φ] = 0`,

    E[φ] = −L D + O(d²),   LD = S_12(0,1) D_0 + (S_22(0,1) + S_11(1,2)) D_1 + S_12(1,2) D_2,

where `D_j = D(t+jω)` and `(i,j)` means the point `(Φ(t+iω), Φ(t+jω))`. Differentiating `E[Φ] = 0` in `t` gives `LΦ' = 0`. For small `a_1`, `|Φ' − 1| ≤ 1/2`. Put `D = Φ' v`. Eliminate the middle coefficient by `LΦ' = 0`. The result is

    (5.1)  Φ'(t+ω) · LD (t) = δ(b δv)(t),   b(t) = S_12(Φ(t),Φ(t+ω)) Φ'(t) Φ'(t+ω).

So `δ(bδv) = f` with `|f| ≤ C(s_* + d²)`.

*Lower bound of b.* The angle of `Φ` is `θ = ω/2 + δ(Φ−x)/2`. Since `|δ sin 2mx| ≤ 2|sin mω| ≤ 2mω`, we have `|θ − ω/2| ≤ C|a|ω`. For small `a_1` this gives `ω/4 ≤ θ ≤ π/2`, so `sin θ ≥ c_0 ω ≥ c_0/q`. Also `R ≥ 1/2`. So `b ≥ c_0/q`.

**Step 3 (inversion on orbits).** Let `g = bδv`. On an orbit of `q` points, `Σ g/b = Σ δv = 0`. So `g` is not of one strict sign on the orbit. Since `|δg| = |f|`, we get `|g| ≤ q sup|f|`. So `|δv| ≤ Cq² sup|f|`, and `v` differs from its orbit average `v̄ = μv` by at most `Cq³ sup|f|`. Write `v = v̄ + e`. Then

    (5.2)  e_* := sup|e| ≤ Cq³ (s_* + d²),    sup|v̄| ≤ sup|v| ≤ 2d.

**Step 4 (Fourier modes).** Use Fourier coefficients in the variable `x = t − ω/2`. The coefficient of mode `l` in `x` is the one in `t` times `e^{ilω/2}`, which has modulus one. So all moduli are the same in both variables, and `μ`, defined in `t`, is also the projection to the `qZ`-modes in `x`. Let `F_l` be those of `Φ'`. By (4.1), `F_0 = 1`, `F_l = 0` for odd `l`, and `|F_l| ≤ 2|Q|^{|l|/2}` for `l ≠ 0`. The function `v̄` has only modes `qj`, with coefficients `v̂_{qj}`, `|v̂_{qj}| ≤ 2d`. So

    (5.3)  D̂_l = Σ_j v̂_{qj} F_{l−qj} + O*(2e_*),

where `O*(z)` is a quantity of modulus at most `z`. Take `a_1` so small that `|Q| ≤ 1/4`. Then sums of `|F_i|` over indices `i` in one residue class modulo `q` with `|i| ≥ q` are at most `8|Q|^{q/2}`.

*Mode 0.* `D̂_0 = 0`, because `Φ − x` has zero mean and so have its Taylor coefficients. So `|v̂_0| ≤ 2e_* + 16d|Q|^{q/2}`.

*Mode q, for q even.* The truncated lift has no such mode. So `|D̂_q| ≤ (2/q)|Q|^{q/2}` by (4.1) with index `q/2`. The term `j = 1` in (5.3) is `v̂_q`. So `|v̂_q| ≤ (2/q)|Q|^{q/2} + 2e_* + 16d|Q|^{q/2}`.

*Mode l = 2m.* Here `0 < l = 2N−4 ≤ q−3`, and `l ≤ q−4` for `q` even. In (5.3) the term `j = 0` is at most `|v̂_0|`. The term `j = 1` is zero for odd `q` and at most `2|Q|²|v̂_q|` for even `q`. The terms with other `j` have indices of modulus at least `q`, and contribute at most `16d|Q|^{q/2}`. Let `d_m` be the coefficient of `sin 2mx` in `D`. Then `|D̂_l| = |d_m|/2`, and

    (5.4)  |d_m|/2 ≤ 5e_* + 40 d |Q|^{q/2} + [q even] (4/q) |Q|^{q/2+2}.

**Step 5 (lower bound of d_m).** `Q^m/(1+Q^{2m})` has only the orders `m, m+2, …` in `a`, and `N−1 = m+1 < 3m`. So its Taylor polynomial of degree `N−1` is `(Q_1 a)^m`, and

    d_m = (2/m) [ Q^m/(1+Q^{2m}) − (Q_1 a)^m ].

On the set of `ω` in the theorem, `|β|` is bounded below, since `1+3c+c²` vanishes for `|c| ≤ 1` only at `c = (√5−3)/2`, that is at `p/q = ρ*`. Let `β' > 0` be a quarter of this lower bound. Let `y` be the larger and `z` the smaller of `|Q|` and `Q_1|a|`. By (4.2), `z/y ≤ 1 − β'a²` for small `a_1`. So `y^m − z^m ≥ β'a² y^m`. Replacing `Q^m` by `Q^m/(1+Q^{2m})` changes the bracket by at most `y^{3m} ≤ y^m y⁴ ≤ Ca⁴ y^m`. So for small `a_1`

    (5.5)  |d_m| ≥ (β'/m) a² y^m.

**Step 6 (conclusion).** For `q` even, `q/2 ≥ N = m+2` and `4/q ≤ 4/m`. So the last term in (5.4) is at most `(4/m) y^{m+4} ≤ (C/m) a⁴ y^m`. For every `q`, `q/2 ≥ N − 1/2 ≥ m+1`. So by Step 1 the middle term is at most `C(|a|/r)^{m+2} y^{m+1} ≤ C|a|(|a|/r)^{m+2} y^m`. For `m ≥ 2` and small `a_1` both are at most `(β'/8m) a² y^m`, because `m(|a|/r)^{m+1} ≤ C(|a|/r)²` for `|a| ≤ r/2`. With (5.5), (5.4) becomes

    e_* ≥ (c_0/m) a² y^m.

By (5.2), `Cq³(s_* + d²) ≥ (c_0/m) a² y^m`. The term with `d²` is negligible: `d² ≤ C(|a|/r)^{2m+4}` and `y ≥ Q_1|a| ≥ |a|/8`, so

    q³ d² / ((1/m) a² y^m) ≤ C q³ m (8|a|/r²)^m a² / r⁴ ≤ C q³ m 2^{−m}    for |a| ≤ min(r²/16, 1),

with a new `C`. Since `m ≥ q/n − 2`, this tends to zero as `q → ∞`, uniformly in `a` and `p`. So for `q ≥ q_0`

    s_* ≥ (c_0/(m q³)) a² (Q_1|a|)^m ≥ c q^{−4} (Q_1|a|)^N,

because `Q_1` is bounded above on `I`. This is the claim. ∎

**Consequences.** The family `h_ε = (1+Mε cos 2ψ)^{1/2}` has `deg h_k ≤ 2k ≤ nk` for `n ≥ 2`. It is invariant under `ψ → ψ+π`, so `q` must be even. It does not satisfy `h_ε(ψ+π) = h_{−ε}(ψ)`, so `χ = ⌈q/n⌉ = N`. Truncation in `ε` at order `χ−1` is truncation in `a = Mε` at the same order, so the theorem applies.

(i) Here `Q_1 ≥ 1/8`, and `p/q = 1/q` is far from `ρ*` for large `q`. So `sup|E| ≥ c q^{−4} (M|ε|/8)^N`. Since `q/n ≤ N < q/n + 1`, `|ε|^N ≥ |ε|·|ε|^{q/n}` and `(M/8)^N ≥ (M/8)^{q/n}`.

(ii), (iii) Here `M = 1`, `n = 2`, `N = q/2`. Apply the theorem with `η` so small that `ρ < 1/2 − 2η` and `|ρ − ρ*| > 2η`. The quotient by `(C|ε|)^{q/2}` is at least `c q^{−4}(8C cos²(πp/q))^{−q/2}`. It tends to infinity when `8C cos²(πρ) < 1`. For `C = 1` this is `ρ > arccos(8^{−1/2})/π = 0.38497…`. For general `C` it holds for all `ρ` close to `1/2`.

(iv) By 1.5 the residual and the truncated lift do not change. The family `(1+Mε cos 2ψ)^{1/2} + ε cos ψ` still has `deg h_k ≤ 2k`. The term `ε cos ψ` changes sign under `ψ → ψ+π`, so the first symmetry fails. The term `Mε cos(2ψ)/2` in `h_1` is `π`-periodic and nonzero, so the second fails. So `χ = ⌈q/n⌉ = N` for all `q`, and the theorem includes odd `q`.

(v) For `a = Mε²` the coefficient of `ε^k` vanishes for odd `k` and has degree at most `k` for even `k`. For even `q`, `χ = q` in every case of the definition. Truncation at order `q−1` in `ε` is truncation at order `q/2 − 1` in `a`. The theorem with `n = 2` gives `sup|E| ≥ c q^{−4}(Mε²/8)^{q/2} = c q^{−4} (M/8)^{q/2} |ε|^q`. ∎

## 6. What is not claimed

- The constant 8 in (i) is not claimed to be sharp. The proved lower bound grows by the factor `M/8` per order. For `M = 16`, `ε = 0.005` the computed quotient grows by a factor of about 14.3 per order between `q = 64` and `q = 72`, against the proved factor 2. This suggests that `M` slightly above 1 is enough, but we do not prove it. For `M = 1` and `p = 1` the ellipse shows no violation in the computed range `q ≤ 48`. The theorem says nothing about that case.
- For a prescribed single family that is not an ellipse, for example `1 + ε cos 3ψ`, Theorem 3 applies, but no lower bound is proved.
- Theorem 1 gives almost every `ε`. Theorem 2 gives every small `ε`.
- The asymptotic formula suggested by numerics in arXiv 2503.07488 (prefactor `q^{−3}` and a limit constant) is not addressed.
- In Theorem 3 the constant depends on `p`. Theorem 2 (iii) shows that some dependence is unavoidable, but the optimal dependence is not found.
