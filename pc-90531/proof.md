# A faithful model whose MI-NH gap closes at two copies

## 1. Setting

All spaces are finite dimensional. A model at a point is a density matrix `S > 0` with two linearly independent traceless Hermitian tangents `D_1, D_2`. The cost matrix is `W = I`. For `M` copies put `rho = S^{⊗M}` and let `D_j^{(M)}` be the sum over positions of `D_j` in one factor and `S` in the others. No extra factor `M` is included anywhere.

- `C_MI(M)`: infimum of the trace of the covariance matrix over all joint POVMs and all locally unbiased estimators. With outcomes `x` in `R^2` centred at the reference point, the POVM `E(dx)` satisfies `∫ x_i Tr(E(dx) rho) = 0` and `∫ x_i Tr(E(dx) D_j^{(M)}) = δ_ij`. The cost is `∫ |x|^2 Tr(E(dx) rho)`.
- `C_NH(M)`: infimum of `Tr rho(L_11 + L_22)` over Hermitian `X_1, X_2` with `Tr rho X_i = 0`, `Tr D_j^{(M)} X_i = δ_ij`, and blocks `L_ij = L_ji = L_ij^†` with `[L_ij] - [X_i X_j] >= 0`.

Always `C_NH(M) <= C_MI(M)`: take `X_i = ∫ x_i E(dx)` and `L_ij = ∫ x_i x_j E(dx)`.

**The model.** Dimension six, `S = 0.99 S_B ⊕ 0.01 S_A` and `D_j = 0.99 B_j ⊕ 0.01 A_j`, where

- `S_B = (I + 0.8 σ_x)/2`, `B_1 = σ_z/2`, `B_2 = 6 σ_x` (a qubit),
- `S_A = I_4/4`, `A_1 = (U - 2V)/40`, `A_2 = (2U + V)/2` (four levels),

```
      [ -6  -8 -12 -16 ]          [ -12   8   4 -12 ]
U  =  [ -8  10   0  12 ]     V =  [   8  -4   4   4 ]
      [-12   0  10   4 ]          [   4   4 -12   8 ]
      [-16  12   4 -14 ]          [ -12   4   8  28 ]
```

`S_θ = S + θ_1 D_1 + θ_2 D_2` is a state for small `θ`, since `S > 0`. All entries are real and rational.

**Theorem.** For this model and `W = I`:

1. `S > 0`, `Tr S = 1`, and `D_1, D_2` are traceless, Hermitian and linearly independent.
2. `C_NH(1) <= 0.8754526`.
3. `C_MI(1) >= 0.8767146`. So `C_MI(1) - C_NH(1) >= 0.0012621 > 0`. The gap is small (about 0.14 percent of the bound) but it is proved in exact arithmetic.
4. `C_MI(2) = C_NH(2)`, exactly. The common value lies in `[0.4127385700, 0.4127385702]`, and a projective measurement on the two copies attains it.
5. The same two facts (strict gap at one copy, equality at two copies) hold for every real symmetric model `(S', D_1', D_2')` in a neighbourhood of this one, and for every real cost matrix `W'` close to `I`.

So `C_MI(1) > C_NH(1)` does not imply `C_MI(M) > C_NH(M)` for all `M >= 2`, even for faithful `S`.

Claim 1 is a direct exact check (`verify.py`). The other claims are reduced below to finite checks, which `verify.py` carries out.

## 2. One copy, upper bound on NH (claim 2)

**Lemma 1.** Let `X_1, X_2` be real symmetric with `Tr S X_i = 0` and `Tr D_j X_i = δ_ij`. Let `C = X_1X_2 - X_2X_1`, and let `Δ` be real symmetric with `[[Δ, -C/2], [C/2, Δ]] >= 0`. Then `C_NH(1) <= Tr S(X_1^2 + X_2^2 + 2Δ)`.

*Proof.* Put `L_ii = X_i^2 + Δ` and `L_12 = L_21 = (X_1X_2 + X_2X_1)/2`. These are Hermitian. The `(1,2)` block of `[L_ij] - [X_iX_j]` is `(X_1X_2 + X_2X_1)/2 - X_1X_2 = -C/2`, and the `(2,1)` block is `C/2`. The diagonal blocks are `Δ`. So the point is feasible and has the stated value. ∎

`cert_one_copy.json` stores rational `X_1, X_2, Δ`. The program checks all hypotheses with fractions (positive definiteness by Gaussian elimination with positive pivots) and evaluates the bound.

## 3. One copy, lower bound on MI (claim 3)

**Lemma 2.** Let `a` be a real `2x2` matrix, `T_i = a_i1 D_1 + a_i2 D_2`, and let `Y` be Hermitian with `P(x) = Y - 2x_1T_1 - 2x_2T_2 + |x|^2 S >= 0` for every `x` in `R^2`. Then `C_MI(1) >= 2(a_11 + a_22) - Tr Y`.

*Proof.* Take a locally unbiased POVM with finite cost (otherwise there is nothing to prove). Since `S > 0`, finite cost makes all first and second operator moments finite. Integrate `Tr(E(dx)P(x)) >= 0`. The terms are `Tr Y`, then `-2 Σ_i Σ_j a_ij ∫ x_i Tr(E(dx)D_j) = -2(a_11 + a_22)`, then the cost. ∎

**Block form.** `S, D_1, D_2` are block diagonal. With `Y = 0.99 Y_B ⊕ 0.01 Y_A`, `P(x)` is the direct sum of `0.99 P_B(x)` and `0.01 P_A(x)`, built from `(S_B, B_j, Y_B)` and `(S_A, A_j, Y_A)`. So it suffices to show `P_B(x) > 0` and `P_A(x) > 0` for all `x`.

**Lemma 3 (finite check).** Let `R > λI` with `λ > 0`, let `Y > 0`, and let `t^2 = ||T_1||_F^2 + ||T_2||_F^2`.

- (a) If `|x| >= 2t/λ` then `Y - 2x_1T_1 - 2x_2T_2 + |x|^2R > 0`.
- (b) Let `x` be in the square with centre `c` and half side `h`. If `P(c) - 2u_1(T_1 - c_1R) - 2u_2(T_2 - c_2R) > 0` at the four points `u = (±h, ±h)`, then `P(x) > 0`.

*Proof.* (a) By Cauchy-Schwarz `||x_1T_1 + x_2T_2|| <= |x| t`. So the matrix is at least `Y + (|x|^2 λ - 2|x|t) I`, which is positive definite. (b) With `x = c + u`, `P(x) = P(c) - 2u_1(T_1 - c_1R) - 2u_2(T_2 - c_2R) + |u|^2R`. The part without `|u|^2R` is affine in `u`. It is positive definite at the corners, hence on their convex hull, and `|u|^2R >= 0`. ∎

The program starts from a square that contains the disc of (a) and subdivides until (b) holds, with exact fractions (809 squares for the qubit block and 833 for the four-level block). Since `P(x)` is a real symmetric matrix, its positivity on real vectors gives positivity on complex vectors. So complex POVMs are covered. The values used for `λ` are `1/10 - 10^-9` and `1/4 - 10^-9`.

## 4. Two copies: exact equality (claim 4)

Lemma 4 below is the standard optimality (complementary slackness) argument for the NH program, applied at a point where `X_1` and `X_2` commute. It is written out in full because the certificate relies on its exact form.

**Sectors.** `R = S⊗S` and `G_j = D_j⊗S + S⊗D_j` commute with the swap. They split into the symmetric sector (dimension 21) and the antisymmetric sector (dimension 15). Write `R_s, G_{j,s}` for the restrictions, `s` in `{+, -}`.

**Lemma 4 (exactness criterion).** Suppose there are a real `2x2` matrix `a` and, for each sector, real symmetric `X_{1,s}, X_{2,s}` and a real antisymmetric `N_s` with

```
(E1)  (R X_1 + X_1 R)/2 + (N X_2 - X_2 N)/2 = a_11 G_1 + a_12 G_2
(E2)  (R X_2 + X_2 R)/2 - (N X_1 - X_1 N)/2 = a_21 G_1 + a_22 G_2
(E3)  X_1 X_2 = X_2 X_1
(E4)  Σ_s Tr G_{j,s} X_{i,s} = δ_ij
(E5)  K_s = [[R, N], [-N, R]] >= 0
```

(sector index suppressed in E1, E2, E3 and E5). Then `C_MI(2) = C_NH(2) = a_11 + a_22`, attained by the joint spectral measurement of `X_1 = ⊕X_{1,s}` and `X_2 = ⊕X_{2,s}`.

*Proof.* **Upper bound.** The trace of (E1), summed over sectors, gives `Tr R X_1 = 0`, since commutators and `G_j` have trace zero (`Tr G_j = 0` on the full space). The same holds for `X_2`. By (E3) there is a joint spectral measurement with projectors `E_k` and real outcomes `x_k`, with `X_i = Σ_k x_{k,i}E_k`. By (E4) it is locally unbiased. Its cost is `v = Tr R(X_1^2 + X_2^2)`. Multiply (E1) by `X_1` and (E2) by `X_2`, take traces, and add over sectors. The right sides give `a_11 + a_22` by (E4). On the left the commutator terms are `½Tr(NX_2X_1 - X_2NX_1) - ½Tr(NX_1X_2 - X_1NX_2)`, which equals `Tr N(X_2X_1 - X_1X_2) = 0`. So `v = a_11 + a_22` and `C_MI(2) <= v`.

**Lower bound.** Let `(X', L')` be any NH-feasible point for two copies, possibly complex. In each sector compress `X_i'` and `L_ij'` by the sector projector. The matrix `Γ' = [[1, X_1', X_2'], [X_1', L_11', L_12'], [X_2', L_12', L_22']]` is positive semidefinite by the Schur complement, and stays so after compression. Hermiticity and `L_12' = L_21'` also survive. All traces against `R` and `G_j` are sums over the sectors. In a sector let `Z = (X_1, X_2)^T` be the block column with entries `X_1, X_2`, and set

`Q = B^T K_s B` with `B = [ -Z , I ]`, that is `Q = [[Z^T K_s Z, -Z^T K_s], [-K_s Z, K_s]] >= 0`.

Then `Tr QΓ' >= 0`. Evaluate its three parts.

- `Z^T K_s Z = X_1RX_1 + X_1NX_2 - X_2NX_1 + X_2RX_2`. Its trace is `Tr R(X_1^2 + X_2^2) + Tr N(X_2X_1 - X_1X_2) = Tr R(X_1^2 + X_2^2)` by (E3).
- `Tr K_s[L'] = Tr R(L_11' + L_22') + Tr(N L_12') - Tr(N L_12') = Tr R(L_11' + L_22')`. This uses `L_12' = L_21'`.
- `K_sZ` has blocks `RX_1 + NX_2` and `RX_2 - NX_1`. Their contribution is `-2 Re Tr[(RX_1 + NX_2)X_1' + (RX_2 - NX_1)X_2']`. Since `X_i'` is Hermitian, only the Hermitian parts of `RX_1 + NX_2` and `RX_2 - NX_1` count. The transpose of `NX_2` is `-X_2N`, so these parts are exactly the left sides of (E1) and (E2). The contribution is `-2 Σ_i Σ_j a_ij Tr G_jX_i'`.

Sum over the sectors and use `Tr G_jX_i' = δ_ij` on the full space. The result is `Tr R(L_11' + L_22') >= 2(a_11 + a_22) - v = a_11 + a_22`. So `C_NH(2) >= a_11 + a_22 >= C_MI(2) >= C_NH(2)`. ∎

**Existence of an exact solution.** The unknowns are the four entries of `a`, the upper triangles of `X_{1,s}, X_{2,s}` and the strict upper triangles of `N_s`. That is `4 + (231 + 231 + 210) + (120 + 120 + 105) = 1021` unknowns. The equations (E1), (E2) (symmetric), (E3) (antisymmetric) and (E4) are also `4 + 672 + 345 = 1021` in number. So `F(z) = 0` is a square quadratic system.

**Lemma 5 (Newton-Kantorovich).** Let `F: R^n -> R^n` be quadratic, `F(z_0 + h) = F(z_0) + Jh + q(h,h)`. Let `A` be an `n x n` matrix and `||h|| = max_j |h_j|/d_j` with `d_j > 0`. Suppose `||AF(z_0)|| <= η`, `||I - AJ|| <= α`, `||Aq(h,h)|| <= κ||h||^2`, and `||A(q(h,k) + q(k,h))|| <= 2κ||h|| ||k||`. If `r > 0` satisfies `η + αr + κr^2 <= r` and `α + 2κr < 1`, then `F` has exactly one zero with `||z - z_0|| <= r`, and the Jacobian of `F` is invertible at that zero.

*Proof.* The map `T(h) = h - AF(z_0 + h) = -AF(z_0) + (I - AJ)h - Aq(h,h)` sends the ball of radius `r` to itself by the first inequality. Its derivative has norm at most `α + 2κr < 1` on the ball, so `T` is a contraction with one fixed point. Since `α < 1`, `AJ` is invertible, so the square matrix `A` is invertible, and fixed points of `T` are zeros of `F`. At the zero, `I - A F'(z)` has norm below 1, so `F'(z)` is invertible. ∎

`cert_two_copies.json` stores `z_0`. The program encloses `F(z_0)`, `J` and all matrix products with standard rounding bounds (`|fl(XY) - XY| <= γ_n|X||Y|`, valid for any summation order). The irrational entries of `R_s, G_{j,s}` (multiples of `√2`) are enclosed in the same way. The scale is `d = 1` for `a` and `X`, and `d = (R_kkR_ll)^{1/2}` for `N_kl`. The bound for `q` is entrywise: for `||h|| <= 1` the commutator terms in (E1) and (E2) are at most `(d_NO + Od_N)/2` with `O` the all-ones matrix, and (E3) gives at most `2n`. The polar form has twice these bounds. The approximate inverse `A` is computed in floating point, and only the test of `||I - AJ||` matters. The run gives `α < 10^-8`, `η < 4·10^-12`, `κ < 2.4·10^5`, `r < 1.7·10^-11`.

**Dual inequality (E5).** The program subtracts from the diagonal of the stored `K_s` the row sums of all entry radii (rounding radii of `R`, and `r d` for `N`), and proves by exact elimination that the result is positive definite. By diagonal dominance `K_s > 0` for the exact solution. So Lemma 4 applies and the equality is exact. The interval for the common value is `a_11 + a_22 ± 2r`. ∎

**Margins.** The rounding constants are not critical. The program repeats the whole test of claim 4 with the unit roundoff `2^-53` replaced by a value 1000 times larger, which multiplies the rounding allowances by at least about 1000. The test still passes, with `α < 10^-5` and `η < 4·10^-9`.

**Position relative to the Holevo and SLD bounds.** The model is real, so its SLD operators are real symmetric and `Tr S[L_1, L_2] = 0`. Hence the Holevo and SLD bounds coincide for this model at every copy number. Numerically they are `0.82130` at one copy and `0.41065` at two copies. The two-copy value `0.41274` lies strictly above, as full-rank persistence for the MI-SLD pair requires (arXiv:2208.07386v4, Theorem 19).

## 5. An open set of examples (claim 5)

Let `(S', D_1', D_2')` be real symmetric, with traces 1, 0 and 0, close to `(S, D_1, D_2)`.

- *NH at one copy.* Correct `X_i` by a small combination of `S', D_1', D_2'` so that the constraints hold again. This is possible because the Gram matrix of `S, D_1, D_2` is invertible (`D_1, D_2` are independent and `Tr S = 1` separates `S` from them). The matrix inequality of Lemma 1 was checked as strict, so it survives. The bound changes continuously.
- *MI at one copy.* Keep `a` and `Y`. By `S > 0`, by `P(x) > 0` for all `x`, and by compactness of the plane with its circle at infinity, `P(x) >= c(1 + |x|^2)I` with some `c > 0`. A small change of `(S, D_j)` changes `P(x)` by at most `ε(1 + |x|^2)`. So `P'(x) > 0` for all `x` and the bound of Lemma 2 is unchanged.
- *Two copies.* The swap still splits the model into sectors of dimension 21 and 15. The Jacobian at the solution is invertible (Lemma 5). By the implicit function theorem the system has a solution near the old one, and `K_s > 0` survives. Lemma 4 gives equality.

For a cost matrix `W'` near `I`, pass to the parameters `W'^{1/2}θ`. The new tangents are `Σ_k (W'^{-1/2})_{kj}D_k`, both bounds are unchanged, and the cost becomes `I`. So the previous case applies. ∎

**A certified nearby model that is not a direct sum.** The proof above is an argument, not a computation. As a concrete instance the program adds `10^-8` times full integer matrices (made traceless) to `S, D_1, D_2` and certifies the new model from scratch with Lemmas 1 to 5. It obtains `C_NH(1) <= 0.8754539 < 0.8767146 <= C_MI(1)` and exact equality at two copies, with common value in `[0.4127392659, 0.4127392660]`. An exact rank computation shows that only multiples of the identity commute with the new `S, D_1, D_2`. So this model is irreducible, and the closure of the gap does not need a direct sum.

## 6. Why it works (explanation, not used in the proof)

Both bounds are maxima over a multiplier `a`. In a direct sum the MI-NH deficit at a fixed `a` is a sum of nonnegative sector deficits, so only the deficit at the optimal `a` matters, and this `a` depends on the copy number.

- At one copy a qubit alone forces `a^T a` to be proportional to the inverse of its SLD Fisher matrix, whatever the cost. In normalised units (`D_2` divided by 20) the qubit alone would give a ratio of the two diagonal entries of `1 : 1`. With the four-level block included the ratio is about `1 : 0.86` numerically. The four-level block has a gap at such multipliers (about 0.7 percent at `1 : 1`), and this shows up as a strict gap of the full model.
- At two copies the qubit part has more freedom, because `S_B` is not diagonal in the eigenbasis of the first score. The very unequal precision scales of the two parameters now push `a` to about `1 : 0.15`. Close to a single-parameter multiplier the system (E1) to (E3) has a solution with small `N`, so no sector has a deficit.

## 7. What stays open

- The copy numbers `M >= 3` for this model. Nothing is claimed about whether the gap comes back.
- The smallest dimension of a faithful counterexample. Six is not claimed to be minimal.
- Openness under complex perturbations (claim 5 is stated for real symmetric models).
