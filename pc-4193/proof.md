# No positive graviton normalization from the zero-subtraction supergluon kernels

## 0. Setting and notation

All equation numbers refer to Boisvert, Knop and Rastelli, arXiv:2606.09980. Write `mu = m^2` for the exchanged mass squared, `u = -p^2`, `q = p^2` and `x = p^2/mu`. For `mu > M^2` and `0 <= p <= M` we have `0 <= x < 1`. `P_J = P_J(1-2x)` is the Gegenbauer polynomial of `D = 10`, normalized to `P_J(1) = 1`. Channels 1 to 4 carry even `J`, channels 5 and 6 carry odd `J`. `N = 32`. Section 7 treats general `N` and `D`.

**Weights.** `f_D, f_E, f_F, f_G` are finite real signed measures on `[0,M]`. Integrable functions `f(p) dp` are included, and so are point weights such as `delta(p-M)`. We assume that `f_D/p^2` is a finite signed measure, which is what a finite normalization `8 pi G int f_D/p^2` needs. In particular `f_D` has no atom at `p = 0`. `y` is a real number. Remark 1.2 shows that for functions these assumptions follow when `f_D/p^2` is integrable and every smeared entry converges absolutely. Weights whose smearing integrals converge only conditionally are not treated.

**Smeared kernel.**
`K(mu,J) = int f_D DD + int f_E EE + int f_F FF + int f_G GG + y Y00`,
with the diagonal matrices `DD, EE, FF, GG, Y00` of Eqs. (67), (94), (95), (96) and (72). Its low-energy side is
`8 pi G int f_D/p^2 + gamma g0^(1) + delta g0^(2)`, with `gamma = int (f_E + f_F)` and `delta = int f_G`.

**Channel rows.** Inverting Eqs. (48) and (49) writes each colour-stripped amplitude as a combination of the six channels. Let `A_i, B_i, C_i` be the vectors of coefficients of `M^(i)(s,u)`, `M^(i)(t,u)`, `M^(i)(s,t)`, for `i = 1, 2`. For `N = 32`:

| row | channels 1 to 6 | sum |
|---|---|---|
| `A_1` | (0, 1, -1, 0, 1, -1)/15 | 0 |
| `B_1` | (0, 0, 10, -10, 0, 0)/15 | 0 |
| `C_1` | (0, 1, -1, 0, -1, 1)/15 | 0 |
| `A_2` | (0, 0, 1/3, 1/6, 0, -1/2) | 0 |
| `B_2` | (1/496, -1/240, 1/465, 0, 0, 0) | 0 |
| `C_2` | (0, 0, 1/3, 1/6, 0, 1/2) | 1 |

`A_1, B_1, C_1, A_2, B_2` are linearly independent.

**Structural form.** The printed kernels are exactly

- `DD = (2-x)/(1-x) P_J C_2 - A_2/(1-x) - B_2/(1+x)`
- `EE = P_J A_1 + P_J/(1-x) B_1 + x/(1+x) A_1 - x/(1-x) B_1`
- `FF = (2-x)/(1-x) P_J C_1 - x/(1-x) A_1 + x/(1+x) B_1`
- `GG = P_J A_2 + P_J/(1-x) B_2 + x/(1+x) A_2 - x/(1-x) B_2`
- `Y00 = 15 (2 C_1 - A_1 - B_1)`

These are identities of rational functions in `x` and `P_J`, checked entry by entry in exact arithmetic (claim 1 of `verify.py`).

**Two facts on P_J.** For `-1 <= z <= 1`, DLMF 18.10.4 with `alpha = 3` gives, for `z = cos(theta)`,
`P_J(z) = c int_0^pi (cos(theta) + i sin(theta) cos(phi))^J sin(phi)^6 d phi`, with `c > 0` fixed by `P_J(1) = 1`.
The base has squared modulus `1 - sin(theta)^2 sin(phi)^2 <= 1`. Hence

(P1) `|P_J(z)| <= 1` on `[-1,1]`.

(P2) If `-1 < z < 1`, the modulus is below 1 for every `phi` in `(0,pi)`, so `P_J(z) -> 0` as `J -> infinity` by dominated convergence.

## 1. Rigidity: the kernels of the problem admit no positive combination at all

**Theorem 1.** Let `K` be as above. Suppose there is `mu_0 >= M^2` such that for every `mu > mu_0` all diagonal entries of `K(mu,J)` are nonnegative for all sufficiently large allowed `J`. Then `f_D, f_E, f_F, f_G` vanish on `(0,M]`, and `K = 0` identically. In particular `int f_D/p^2 = 0`.

No condition on `gamma` or `delta` is assumed. The hypothesis is weaker than positivity for all `m >= M` and all spins.

*Proof.*

Step 1 (large spin). Fix `mu > mu_0`. Let `e_0, phi_0, g_0` be the atoms of `f_E, f_F, f_G` at `p = 0`. For `0 < p <= M` we have `0 < x < 1`, so `P_J(1-2x) -> 0` by (P2). The coefficients of the structural form are bounded on `[0,M]` for fixed `mu > M^2`, so by (P1) and dominated convergence each entry of `K(mu,J)` converges as `J -> infinity`. At `p = 0` we have `x = 0` and `P_J = 1`. The limit is the vector

`L(mu) = a_1 A_1 + b_1 B_1 + c_1 C_1 + a_2 A_2 + b_2 B_2`,

where, with integrals over `(0,M]`,

- `a_1 = e_0 - 15y + int f_E x/(1+x) - int f_F x/(1-x)`
- `b_1 = e_0 - 15y - int f_E x/(1-x) + int f_F x/(1+x)`
- `c_1 = 2 phi_0 + 30y`
- `a_2 = g_0 - int f_D/(1-x) + int f_G x/(1+x)`
- `b_2 = g_0 - int f_D/(1+x) - int f_G x/(1-x)`

The row `C_2` drops out because it only multiplies `P_J` in `DD`, and `f_D` has no atom at 0.

Step 2 (trace). Every entry of `L(mu)` is a limit of nonnegative numbers, taken along even `J` in channels 1 to 4 and along odd `J` in channels 5 and 6. So `L(mu) >= 0` entrywise. The five rows in `L(mu)` have entry sum 0, so the entries of `L(mu)` sum to 0. Hence `L(mu) = 0`. By linear independence `a_1 = b_1 = c_1 = a_2 = b_2 = 0` for every `mu > mu_0`.

Step 3 (moments). Let `e_n, phi_n, d_n, g_n` be the integrals of `p^(2n)` over `(0,M]` against `f_E, f_F, f_D, f_G`. For `mu > mu_0` the geometric series in `x <= M^2/mu < 1` converge uniformly in `p`, so `a_1, b_1, a_2, b_2` are convergent power series in `1/mu`. All their coefficients vanish.

- Order 0: `e_0 = 15y`, `g_0 = d_0`. Also `c_1 = 0` gives `phi_0 = -15y`.
- Order `n >= 1` of `a_1`: `-(-1)^n e_n - phi_n = 0`. So `e_n = -(-1)^n phi_n`. The coefficient of `b_1` gives the same relation.
- Order `n >= 1` of `a_2`: `-d_n - (-1)^n g_n = 0`. So `d_n = -(-1)^n g_n`. The coefficient of `b_2` gives the same relation.

(Here `d_0` denotes the integral of `f_D` over `(0,M]`.)

Step 4 (reflection). Push the measures to the variable `q = p^2` in `(0,M^2]`. Let `nu` be the sum of `f_E` and of the reflection of `f_F` under `q -> -q`. This is a finite signed measure on `[-M^2,M^2]`, and `int q^n d nu = e_n + (-1)^n phi_n = 0` for all `n >= 1`. So the measure `q nu` annihilates all polynomials. By the Weierstrass theorem `q nu = 0`, so `nu` vanishes away from `q = 0`. The two parts of `nu` live on `q > 0` and on `q < 0`, which are disjoint. So `f_E = 0` and `f_F = 0` on `(0,M]`. The same argument with `d_n + (-1)^n g_n = 0` gives `f_D = 0` and `f_G = 0` on `(0,M]`.

Step 5 (what is left). Now `d_0 = 0`, so `g_0 = 0`. The remaining kernel is `15y EE(p=0) - 15y FF(p=0) + y Y00 = 15y (A_1 + B_1 - 2C_1) + 15y (2C_1 - A_1 - B_1) = 0`. So `K = 0`. QED.

**Corollary 1.1 (answer to the question).** No real weights and no null coefficient `y` give a positive semidefinite kernel with `8 pi int f_D/p^2 > 0`. This holds with the two `g0` conditions, and it also holds without them. So no mixed normalization such as Eq. (74) can be made positive with these kernels by any choice of wavepackets.

**Corollary 1.2 (a visible failure).** Let `f >= 0` be a nonzero measure on `(0,M]` with `f/p^2` finite, and let `a, c, y` be real and `b >= 0`. The singlet entry of `int f (DD + a EE + c FF + b GG) + y Y00` tends, as even `J -> infinity`, to
`-(1/496) int f [1/(1+x) + b x/(1-x)] < 0` for every `m > M`.
Indeed `EE_11 = FF_11 = (Y00)_11 = 0`, and the limits of `DD_11` and `GG_11` are read off from Eqs. (67) and (96). For Eq. (74) with `f = p^(3/2)`, `M = 1`, the entry is already negative at `J = 2` for `m^2 = 1.21` and `m^2 = 4`, and at `J = 6` for `m^2 = 25` (claim 5, floating point, two quadratures). So the failure is not confined to low mass.

**Remark 1.2 (integrability).** Suppose the weights are measurable functions, `f_D/p^2` is integrable, and each smeared diagonal entry converges absolutely for every `m > M`. Then all weights are integrable. Proof. `f_D` is integrable. At `J = 0` the integrand of `K_11` is `(-f_D/(1+x) + f_G)/496`, so `f_G` is integrable. Choose `mu` so large that `x <= 1/10`. After removing integrable `f_D` and `f_G` terms, the entry (2,2) at `J = 0` shows that `g = a f_E + 2 f_F` is integrable, with `a = 1 + x/(1+x)`. The entry (5,5) at `J = 1`, where `P_1 = 1-2x`, shows that `h = a' f_E - b' f_F` is integrable, with `a' = 1 - 2x + x/(1+x) > 0` and `b' = ((2-x)(1-2x) + x)/(1-x) > 0`. The determinant of this linear system has absolute value `a b' + 2a'`, which is bounded below by a positive constant on `0 <= x <= 1/10`, and the coefficients are bounded. So `f_E` and `f_F` are integrable. QED.

**Remark 1.3 (relation to the source).** The source notes that the forward matrices (68) and (72) are traceless, so they have no positive combination. It then says that the graviton sum rule must be added. Theorem 1 shows that adding it does not help. The only row with nonzero trace, `C_2`, enters `DD` multiplied by `P_J`, and this disappears at large spin.

**Remark 1.4 (gluon sum rule).** One may also add the kernel `mu P_J (A_1 - B_1)` of Eq. (65) with a weight `f_A` such that `f_A/p^2` is finite. It has no atom at 0, so it does not change `L(mu)`, and Steps 1 to 5 still give that all other terms vanish. What remains has entries `(1, -11, 10)` in channels 2, 3, 4 and `(1, -1)` in channels 5, 6 times `(mu/15) int f_A P_J`. Positivity forces `int f_A P_J(1-2x) = 0` for all `J`, when it is assumed for all `J`. As `P_J` has exact degree `J` in `x`, all moments of `f_A` vanish and `f_A = 0`.

## 2. An amplitude without gravity that fills all six channels

Theorem 1 uses only the null kernel (72). The problem also speaks of crossing null kernels in general. We now treat all of them by a dual certificate.

Fix `mu > M^2` and put, with `s+t+u = 0`,

`T_mu:  M^(1) = 0,   M^(2)(s,u) = [1/(mu-t)] [1/(mu-s) + 1/(mu-u)]`.

Since `(mu-s) + (mu-u) = 2mu + t`, it can be written as

`M^(2)(s,u) = (2mu + t)/((mu-s)(mu-t)(mu-u))`.

So it is a close relative of the known infinite spin tower amplitude, Eq. (39) of the source, which has the same denominator (at `mu = M^2`) and a constant numerator. A planar version is Eq. (2.15) of arXiv:2310.10729.

**Lemma 2.** (a) `M^(2)` is symmetric in `s <-> u`, has no massless pole, and satisfies the Regge conditions (54). So `G = 0`, `g_YM = 0`, `g0^(1) = 0`, and `g0^(2) = 2/mu^2`.
(b) All its states have mass `m^2 = mu`. Its partial-wave densities are strictly positive in every channel at every allowed spin.
(c) With `<.>` the heavy average (64) on `T_mu`, `<DD> = <EE> = <FF> = <Y00> = 0`, `<GG> = 2/mu^2`, and the gluon kernel (65) also averages to 0, for every `u` in `[-M^2,0]`.

*Proof.* (a) At fixed `u`, as `s -> infinity`, `M^(2)(s,u)`, `M^(2)(t,u) = [1/(mu-s)][1/(mu-t)+1/(mu-u)]` and `M^(2)(s,t) = [1/(mu-u)][1/(mu-s)+1/(mu-t)]` all tend to 0. The value at `s = t = u = 0` is `2/mu^2`.

(b) At `s = mu` put `v = 1/(mu-u)` and `v' = 1/(mu-t) = 1/(2mu+u)`. The residues of `M^(2)(s,u)`, `M^(2)(s,t)`, `M^(2)(t,u)` in the form `r/(mu-s)` are `v'`, `v`, `v+v'`. By Eq. (49) the channel residues are

`(497, 1, 1, 1) (v+v')` in channels 1 to 4, and `(1, 1) (v-v')` in channels 5 and 6,

since `N(N-1)/2 + 1 = 497`. With `u = mu(z-1)/2`,
`v + v' = (4/mu) sum_{n even} z^n/3^(n+1)` and `v - v' = (4/mu) sum_{n odd} z^n/3^(n+1)`.
The recurrence `z P_J = [(J+7) P_{J+1} + J P_{J-1}]/(2J+7)` has nonnegative coefficients. By induction `z^n = sum_J a_{nJ} P_J(z)` with `a_{nJ} >= 0`, `a_{nJ} = 0` unless `J <= n` and `J = n mod 2`, and `a_{JJ} > 0`. At `z = 1` we get `sum_J a_{nJ} = 1`. So `v + v'` has coefficients `c_J = (4/mu) sum_{n even} a_{nJ}/3^(n+1) > 0` for every even `J`, and `v - v'` likewise for every odd `J`. Moreover `sum_J c_J < infinity`, so the expansions converge absolutely and uniformly on `[-1,1]`.

(c) Each printed entry has the form `alpha(mu,u) P_J + beta(mu,u)`. Let `r_R(u)` be the channel residue. Averaging replaces `P_J` by `r_R(u)` and the constant `1 = P_J(1)` by `r_R(0)`, and divides by `mu`. The interchange is justified by absolute convergence. The six statements become identities of rational functions in `mu` and `u`. They are checked symbolically (claim 2). As an example, for `Y00` the sum is proportional to `(1 - 11 + 10)(v+v')(0) + (-3+3)(v-v')(0) = 0`. QED.

## 3. No-go with arbitrary crossing null kernels

**Definition.** A null kernel is a diagonal matrix function `H(mu,J)` with `sum_J c_J |H_RR(mu,J)| < infinity` in every channel and `<H> = 0` on `T_mu`, for every `mu > M^2`. Here `c_J` are the coefficients of Lemma 2. A kernel that is null on all amplitudes obeying the assumptions of the source, with convergent average, has this property because `T_mu` obeys these assumptions.

**Lemma 3.** Every finite linear combination of the kernels `X^(i)_{n,l}`, `Y^(i)_{n,l}` of Eq. (71), within the ranges of Table 1, is a null kernel.

*Proof.* The entries of (71) are polynomials in `J(J+7)` at fixed `mu`. The coefficients satisfy `c_J <= (4/mu) sum_{n >= J} 3^(-n-1)`, which decays like `3^(-J)`. So the sums converge. Put `a = n - l >= 0`. Let `F(s,u)` be `M^(i)(s,u)` in the `X` case and `M^(i)(t,u)` in the `Y` case, and let `F'(s,u) = F(u,s)`. In the `X` case `F' = F`. In the `Y` case `F'(s,u) = M^(i)(s,t)`, by the symmetry (53). On `T_mu`, at fixed small `u`, `F` and `F'` tend to 0 as `s -> infinity`, by Lemma 2(a). So the integral of
`(1/(su)) [F(s,u)/(s^a u^l) - F'(s,u)/(u^a s^l)]`
over a large circle in `s` tends to 0. The poles in `s` are at `s = mu`, at `t = mu` (that is `s = -mu-u`), and at `s = 0`. The sum of the first two residues, followed by the residue at `u = 0`, is minus the averaged kernel (71), up to the common normalization. The residue at `s = 0` followed by that at `u = 0` is `F_{a,l} - F'_{l,a}`, where `F_{j,k}` is the coefficient of `s^j u^k` of `F` at the origin. `F` is regular there. Since `F'_{l,a} = F_{a,l}`, this is 0. Hence the average of (71) vanishes. QED.

Claim 3 repeats this check directly from Eq. (71) for all `n <= 6`, and confirms that (71) gives (72) up to the factor -15.

**Theorem 2.** Let `K = int f_D DD + int f_E EE + int f_F FF + int f_G GG + H` with weights as in Section 0 and `H` a null kernel. One may also add the gluon kernel (65) with a weight `f_A` such that `f_A/p^2` is finite. Suppose `K(mu,J) >= 0` for all `mu > M^2` and all allowed `J`. Then:

1. `delta = int f_G >= 0`.
2. If `delta = 0`, then `K(mu,J) = 0` for all `mu > M^2`, all channels and all allowed `J`.
3. If `delta = 0` and `H` is a finite combination of the kernels (71), then `f_D = 0`.
4. If `delta = 0` and `H` is any null kernel, then the low-energy side of `K` vanishes on every amplitude on which the averaged identity for `K` holds. If `gamma = 0`, the gluon coefficient `int f_A/p^2` is 0, and the identity holds on one amplitude with `G != 0`, then `int f_D/p^2 = 0`.

So normalization by `G` alone is impossible, with or without higher null constraints.

*Proof.* Fix `mu > M^2`. For `p` in `[0,M]` the kernel entries are bounded uniformly in `J` by (P1), the measures are finite, and `sum_J c_J < infinity`. By Fubini the average on `T_mu` may be taken under the smearing integral. Lemma 2(c) and the definition of `H` give `<K> = 2 delta/mu^2`. On the other hand `<K>` is `1/mu` times a sum over channels and spins of `K_RR(mu,J) >= 0` with strictly positive coefficients. This proves 1. If `delta = 0`, every term vanishes, which proves 2.

For 3, take channel 1 and `J = 0`, where `P_0 = 1`. From Eqs. (67) and (94) to (96), `DD_11 = -1/(496(1+x))`, `GG_11 = 1/496`, and `EE_11 = FF_11 = 0`. The gluon kernel has entry 0 in channel 1. The entries of `X^(i)_{n,l}` and `Y^(i)_{n,l}` at `J = 0` are homogeneous in `mu` of degree `-n`, because (71) is a residue at `u = 0` of a function that is homogeneous in `(mu,u)`. Let `n_0` be the largest `n` in `H`. Then for all `mu > M^2`

`0 = 496 K_11(mu,0) = - int f_D/(1 + q/mu) + delta + sum_{n <= n_0} k_n mu^(-n)`

with real constants `k_n`. Expanding in `1/mu`, the order `n > n_0` gives `int q^n f_D = 0`. So the finite measure `q^(n_0+1) f_D` annihilates all polynomials in `q`, and it is 0 by the Weierstrass theorem. Thus `f_D` is supported at `p = 0`, where it has no atom. So `f_D = 0`.

For 4, the low-energy side equals `<K>` on such an amplitude, and `K = 0`. With `gamma = delta = 0` and no gluon term the low-energy side is `8 pi G int f_D/p^2`. QED.

## 4. A window for mixed normalizations with higher null constraints

Theorem 1 excludes mixed normalizations built from (67), (72) and (94) to (96). With higher null constraints this section does not exclude them, but it restricts them. Consider the family

`M^(1) = B a(s,u) + C b(s,u)`, `M^(2) = A a(s,u) + D b(s,u)`, with `a = 1/((mu-s)(mu-u))` and `b = [1/(mu-t)][1/(mu-s)+1/(mu-u)]`.

Again `G = 0`. All colour-stripped functions tend to 0 at large `s` and fixed `u`, so the proof of Lemma 3 applies. The exact averages are `<DD> = <Y00> = 0`, `<EE> = <FF> = (B+2C)/mu^2 = g0^(1)` and `<GG> = (A+2D)/mu^2 = g0^(2)` (claim 4). The densities are, times `v+v'` in channels 1 to 4 and `v-v'` in channels 5 and 6,

- `r_1 = A + 31B/2 + 16C + 497D`
- `r_2 = A + 15B/2 + 8C + D`
- `r_3 = A + C/2 + D`
- `r_4 = A - C + D`
- `r_5 = -A + 15(B-C)/2 + D`
- `r_6 = -A + D`

**Role of this family.** Members with `B != C` do not belong to the setting of the source. For them `s M^(1)(s,u)` tends to `(C-B)/(mu-u)`, not to 0, so the strict Regge condition on the single-trace part in Eq. (54) fails. In line with this, the gluon kernel (65) averages to `(B-C)/(mu-u)` although `g_YM = 0` (claim 4). Both rays used below have `B != C`. They serve only as certificates for functionals built from the kernels (67), (71), (72) and (94) to (96), whose averages they reproduce exactly. They are not claimed to be amplitudes of the stated setting, and Theorem 3 does not apply when the gluon sum rule is added. Theorems 1 and 2 do not use them. The certificate `T_mu` has `B = C = 0` and satisfies Eq. (54).

**Theorem 3.** Let `K` be as in Theorem 2 without the gluon kernel, with `H` null on the whole family (true for finite combinations of (71)). If `K >= 0`, then `0 <= gamma <= (3/4) delta`. If in addition `H` is a finite combination of (71) and `f_D != 0`, then `0 < gamma < (3/4) delta`.

*Proof.* If all `r_R >= 0`, averaging gives `gamma (B+2C) + delta (A+2D) >= 0`. Take `(A,B,C,D) = (0,1,0,0)`. The densities are `(31/2, 15/2, 0, 0, 15/2, 0)`, so `gamma >= 0`. Take `(1,4,-4,1)`. The densities are `(496, 0, 0, 6, 60, 0)`, so `3 delta - 4 gamma >= 0`. If `gamma = 0` or `gamma = (3/4) delta`, the corresponding average is 0. Since `r_1 > 0` in both cases, `K_11(mu,0) = 0` for all `mu > M^2`. The argument for part 3 of Theorem 2 then gives `f_D = 0`. (There `delta` need not vanish, since it only enters at order 0.) QED.

The window is the best that this family gives, because
`3(B+2C) + 4(A+2D) = (2/5) r_2 + (28/5) r_3 + 2 r_6`,
so `3 g0^(1) + 4 g0^(2) >= 0` on the family. Other amplitudes with `G = 0` may shrink it. The ratio `gamma/delta = 1/3` of Eq. (74) lies inside the window, so (74) is not excluded by Theorem 3. It is excluded by Theorem 1 unless higher null constraints are added.

## 5. The short strict version

Two published facts already give a weaker statement. The Type I amplitude has `G = 0`, `g0^(2) = 0`, `g0^(1) = zeta(2)` (source, Eqs. (58) and (59)). So a strictly positive kernel normalized by `G` alone would have a positive average equal to 0. This does not settle the question, because the question asks for a positive semidefinite kernel, and Type I only populates channels 1, 2 and 5. It also needs the exchange of the level sum with the smearing.

## 6. Closest earlier results

- arXiv:2606.09980, Section 3.3. It poses the question, observes that the forward matrices are traceless, reports that no positive smeared combination was found, and says this "does not constitute a proof of impossibility".
- arXiv:2411.04857, Section III and Table 3. Exchange in channels 1, 2 and 5 alone forces `G = 0`, from twice-subtracted sum rules. It does not discuss smeared normalization kernels.
- Infinite spin tower amplitudes are known. The variant with `M^(1) = 0`, `G = 0` and all six densities positive, and its use as a certificate here, were not found in the literature searched.
- That a functional vanishes on a solution with zero normalization is a standard duality idea.

New here: Theorem 1, Theorem 2 with its certificate `T_mu`, and Theorem 3. The proof of Theorem 1 is short, and its starting point (traceless forward matrices) is in the source. The new steps are the large-spin limit of the smeared kernels at every fixed mass, which removes the only row with nonzero trace, and the reflected moment argument, which turns the vanishing limit into vanishing weights.

The program checks the algebra. The analytic steps (dominated convergence, the Weierstrass theorem and the reflection) are proved in this text only.

## 7. General N and D

Define the kernels by the structural form of Section 0 with the rows obtained from Eqs. (48) and (49) at general `N > 2`, and let `P_J` be the Gegenbauer polynomial for spacetime dimension `D >= 4`. This is a definition. Only the case `N = 32`, `D = 10` was compared with printed kernels of the source.

- The sums are again 0 for `A_1, B_1, C_1, A_2, B_2` and 1 for `C_2`, and the five rows are independent for every `N > 2` (claim 6, symbolic in `N`).
- (P1) and (P2) hold for `D >= 4`, by the same formula with `sin(phi)^(D-4)`.
- The recurrence becomes `z P_J = [(J+D-3) P_{J+1} + J P_{J-1}]/(2J+D-3)`, with nonnegative coefficients and a positive leading one.
- On `T_mu` the channel 1 factor is `N(N-1)/2 + 1` and the other five are 1. The averages of Lemma 2(c) are unchanged (claim 6, symbolic in `N`).
- In channel 1 at `J = 0`, only `B_2` has a nonzero first entry, `2/(N(N-1))`, and it multiplies `-1/(1+x)` in `DD` and `1` in `GG`.

So Theorems 1 and 2 hold for all these `N` and `D`. Theorem 3 is stated for `N = 32` only.

## 8. What stays open

Whether a mixed normalization with `f_D != 0` and `0 < gamma < (3/4) delta` becomes positive once higher null constraints from (71) are added is not decided. Infinite sums of null constraints are covered by Theorem 2 only when their average on `T_mu` converges to 0, and part 3 of Theorem 2 is proved for finite combinations only. Neither point is part of the question as posed. The first is a different question from the one posed, which asks for `G` alone.
